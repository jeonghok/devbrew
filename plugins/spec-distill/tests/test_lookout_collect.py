#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_collect.py — 명령줄과 조립(Lookout AC1 · AC3 · AC5, AC2 의 끝에서 끝, AC4 의 「그 레포 안인 세션」).

수집기는 하위 프로세스(`[sys.executable, lookout_collect.py, …]`)로 부른다. 가짜 `claude` · 가짜 `gh` 는 임시 `bin/` 에 두고
`PATH` 앞에 끼우며, `CLAUDE_CONFIG_DIR` 는 임시 폴더다 — 진짜 `gh` · `claude` 는 부르지 않는다. 임시 폴더가 어느 git 레포
안에 있어도(리더 TMPDIR 이 레포 안이다) 「git 레포가 아닌 폴더」 가 성립하게 하위 프로세스에 `GIT_CEILING_DIRECTORIES` 를
임시 폴더로 준다.

`Collect` 의 시험 이름과 단언은 계획이 정한 테스트다(Lookout 수집기 계획 Task 7). 도우미 · 가짜 명령 · 짝 단언과
`InProcess`(한 레포 · 한 로드맵의 예외가 나머지를 비우지 않는다)는 구현이 더했다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_collect.py
"""
from __future__ import annotations

import contextlib
import importlib
import io
import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from conductor_branch_fixture import ALPHA, BETA, ENV, StateRepo, rm, roadmap_text  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import control_plane as cp  # noqa: E402

SCRIPT = str(Path(__file__).resolve().parent.parent / "scripts" / "lookout_collect.py")
ORIGIN = "https://github.com/o/r.git"   # gh 를 부르려면 origin 이 GitHub 꼴이어야 한다(file:// 은 gh 앞에서 멈춘다)
SID_IN, SID_LINK, SID_OUT, SID_PREFIX = ("11111111-in", "22222222-link", "33333333-out", "44444444-prefix")
FAKE_GH = """#!/bin/sh
printf '%s\\n' "$*" >> "$FAKE_GH_LOG"
if [ "${FAKE_GH_RC:-0}" != 0 ]; then
  echo "fake gh failed" >&2
  exit "$FAKE_GH_RC"
fi
cat "$FAKE_GH_OUT"
"""
FAKE_CLAUDE = """#!/bin/sh
cat "$FAKE_CLAUDE_OUT"
exit "${FAKE_CLAUDE_RC:-0}"
"""
FAKE_GIT_REFUSES = """#!/bin/sh
echo "fatal: detected dubious ownership in repository at '$PWD'" >&2
exit 128
"""
# 사용자의 ~/.ssh/config 와 무관하게 `ssh -G … -- <호스트>` 에 답한다(test_gh_repo.sh 의 방식) — gh-work 만 풀린다.
FAKE_SSH = """#!/bin/sh
printf '%s\\n' "$*" >> "$FAKE_SSH_LOG"
for a in "$@"; do h="$a"; done
[ "$h" = gh-work ] || exit 255
printf 'user git\\nhostname github.com\\nport 22\\n'
"""
GH_DATA = {"data": {"viewer": {"login": "me"},
                    "repository": {"issues": {"totalCount": 3},
                                   "pullRequests": {"pageInfo": {"hasNextPage": False}, "nodes": []}}}}


def fake_ssh(root: Path) -> dict:
    """root 아래에 가짜 ssh 를 두고, 그것을 쓰게 하는 환경 — PATH 앞에 끼울 폴더는 `bin`. gh 가 아는 호스트(hosts.yml)는
    ssh 로 풀지 않으므로 사용자의 gh 설정도 읽지 않게 한다."""
    (root / "bin").mkdir(exist_ok=True)
    (root / "bin" / "ssh").write_text(FAKE_SSH, encoding="utf-8")
    (root / "bin" / "ssh").chmod(0o755)
    (root / "ssh.log").write_text("", encoding="utf-8")
    return {"FAKE_SSH_LOG": str(root / "ssh.log"), "GH_CONFIG_DIR": str(root / "ghcfg")}


class Collect(StateRepo):
    def setUp(self):
        super().setUp()
        self.g("remote", "set-url", "origin", ORIGIN)   # 뒤로는 push 하지 않는다 — 수집기는 원격을 부르지 않는다
        self.bin = self.t / "bin"
        self.bin.mkdir()
        for name, text in (("gh", FAKE_GH), ("claude", FAKE_CLAUDE)):
            (self.bin / name).write_text(text, encoding="utf-8")
            (self.bin / name).chmod(0o755)
        self.gh_log, self.gh_out, self.claude_out = self.t / "gh.log", self.t / "gh.json", self.t / "claude.json"
        self.gh_log.write_text("", encoding="utf-8")
        self.gh_out.write_text(json.dumps(GH_DATA), encoding="utf-8")
        self.claude_out.write_text("[]", encoding="utf-8")
        self.cfg = self.t / "cfg"
        self.cfg.mkdir()
        self.env = dict(os.environ, PATH=str(self.bin) + os.pathsep + os.environ.get("PATH", ""),
                        CLAUDE_CONFIG_DIR=str(self.cfg), FAKE_GH_LOG=str(self.gh_log), FAKE_GH_OUT=str(self.gh_out),
                        FAKE_CLAUDE_OUT=str(self.claude_out), GIT_CEILING_DIRECTORIES=str(self.t.resolve()))

    def run_collector(self, *args, **extra):
        return subprocess.run([sys.executable, SCRIPT, *args], cwd=str(self.t), env=dict(self.env, **extra),
                              capture_output=True, encoding="utf-8")

    def out(self, *args, **extra):
        p = self.run_collector(*args, **extra)
        try:
            return p.returncode, json.loads(p.stdout)
        except ValueError:
            raise AssertionError("JSON 이 아니다(rc %d): %r / %r" % (p.returncode, p.stdout[:300], p.stderr[-800:]))

    def status(self, *folders, github=True, **extra):
        rc, got = self.out("status", *([] if github else ["--no-github"]), *[str(f) for f in folders], **extra)
        self.assertEqual(rc, 0, got)
        return got

    @contextlib.contextmanager
    def file_origin(self):
        """올리는(push) 동안만 원래 원격 주소로 — 수집기에게는 GitHub 꼴 주소를 보인다."""
        self.g("remote", "set-url", "origin", "file://%s" % self.o)
        try:
            yield
        finally:
            self.g("remote", "set-url", "origin", ORIGIN)

    @staticmethod
    def parts(got, part):
        return [p for p in got["problems"] if p["part"] == part]

    def sessions(self, rows):
        self.claude_out.write_text(json.dumps(rows), encoding="utf-8")

    # ── 계획이 정한 테스트 ──

    def test_groups_worktrees_and_skips_non_git(self):    # AC1
        wt = self.t / "wt"
        self.g("worktree", "add", "-q", "-b", "side", str(wt), "trunk")
        two = self.t / "two"
        subprocess.run(["git", "init", "-q", str(two)], env=ENV, check=True)
        plain = self.t / "plain"
        plain.mkdir()
        probe = subprocess.run(["git", "rev-parse", "--git-dir"], cwd=str(plain), env=self.env, capture_output=True)
        self.assertNotEqual(probe.returncode, 0, "양성 대조: plain 이 정말 git 레포 밖이어야 한다")
        gone = self.t / "gone"
        got = self.status(self.w, wt, two, plain, gone, github=False)
        self.assertEqual(got["schema"], 2)
        self.assertEqual(len(got["repos"]), 2)
        first, second = got["repos"]
        self.assertEqual(first["folders"], [str(self.w), str(wt)])
        self.assertEqual(second["folders"], [str(two)])
        self.assertEqual(got["skipped"], [str(plain), str(gone)])
        self.assertEqual(Path(first["top"]).resolve(), self.w.resolve())
        self.assertEqual(first["name"], self.w.name)
        self.assertEqual(Path(first["common"]).resolve(), (self.w / ".git").resolve())
        self.assertEqual(first["github_url"], "https://github.com/o/r")
        self.assertIsNone(second["github_url"])
        self.assertTrue(got["collected_at"].endswith("Z"), got["collected_at"])

    def test_same_repo_through_a_link(self):              # Review Focus 3
        link = self.t / "link"
        os.symlink(str(self.w), str(link))
        self.assertNotEqual(str(link), str(link.resolve()))   # 양성 대조: 받은 글자가 실제 경로와 다르다
        got = self.status(link, self.w, github=False)
        self.assertEqual(len(got["repos"]), 1)
        self.assertEqual(got["repos"][0]["folders"], [str(link), str(self.w)])

    def test_unconfirmed_folder_is_a_problem_not_skipped(self):   # 판정 R14
        plain = self.t / "plain"
        plain.mkdir()
        got = self.status(self.w, plain, github=False)    # 짝: git 이 「레포가 아니다」 라고 한 폴더만 skipped
        self.assertEqual(got["skipped"], [str(plain)])
        self.assertEqual([p for p in got["problems"] if p["repo"] == str(plain)], [])
        self.assertEqual(len(got["repos"]), 1)
        rc, got = self.out("status", "--no-github", str(self.w), str(plain), PATH=str(self.bin))   # git 이 없다
        self.assertEqual(rc, 0)
        self.assertEqual((got["skipped"], got["repos"]), ([], []))
        lines = [p for p in got["problems"] if p["part"] == "roadmap" and p["ref"] == ""]
        self.assertEqual([p["repo"] for p in lines], [str(self.w), str(plain)], got["problems"])
        self.assertTrue(all("git" in p["reason"] for p in lines), lines)
        refuses = self.t / "refuses"                      # git 이 레포를 거절한다(safe.directory 꼴)
        refuses.mkdir()
        (refuses / "git").write_text(FAKE_GIT_REFUSES, encoding="utf-8")
        (refuses / "git").chmod(0o755)
        rc, got = self.out("status", "--no-github", str(self.w),
                           PATH=str(refuses) + os.pathsep + self.env["PATH"])
        self.assertEqual(rc, 0)
        self.assertEqual((got["skipped"], got["repos"]), ([], []))
        self.assertEqual([(p["repo"], p["part"], p["ref"]) for p in got["problems"]], [(str(self.w), "roadmap", "")])
        self.assertIn("dubious ownership", got["problems"][0]["reason"])

    def test_stages_equal_control_plane(self):            # AC2
        with self.file_origin():                          # 단계 낱말이 한 가지가 아니게 — 에픽 하나는 머지, 하나는 브랜치만
            self.epic_branch("feature/a1", {"a1.txt": "x"})
            self.merge_epic("feature/a1")
            self.epic_branch("feature/b1", {"b1.txt": "x"})
        got = self.status(self.w)
        want = {p: [(b["id"], b["stage"]) for b in r["blocks"]]
                for p, r in cp.gather(str(self.w), None, cp.Deadline(cp.SHOW_BUDGET), {}, detail=False)["items"]}
        roadmaps = got["repos"][0]["roadmaps"]
        self.assertEqual(sorted(r["path"] for r in roadmaps), [rm(ALPHA), rm(BETA)])
        self.assertEqual(sorted(want), [rm(ALPHA), rm(BETA)])
        for r in roadmaps:
            self.assertTrue(want[r["path"]])
            self.assertEqual([(e["id"], e["stage"]) for e in r["epics"]], want[r["path"]])
        self.assertGreaterEqual(len({stage for blocks in want.values() for _i, stage in blocks}), 3)   # 양성 대조: 낱말이 여럿

    def test_repo_untouched(self):                        # AC3
        cache = Path(cp.cache_file(cp.open_repo(str(self.w), cp.Deadline(cp.SHOW_BUDGET))))
        self.assertFalse(cache.exists())
        before = (self.snap(), self.refs())
        self.status(self.w)
        self.assertEqual((self.snap(), self.refs()), before)
        self.assertFalse(cache.exists())

    def test_broken_roadmap_does_not_empty_the_rest(self):    # AC5
        broken = "---\ntype: roadmap\nsource_brief: b.md\n---\n\n# 알파\n\n## 에픽\n\n### A1 가\n- 의도 가\n"
        def alpha_lines(got):
            return [p for p in self.parts(got, "roadmap") if p["ref"] == rm(ALPHA)]

        before = self.status(self.w)   # 픽스처의 ALPHA 는 깨기 전에도 검사 불가(brief 없음) 줄이 있다 — 그 줄과 갈라 본다
        self.assertEqual([e["id"] for e in {r["path"]: r for r in before["repos"][0]["roadmaps"]}[rm(ALPHA)]["epics"]],
                         ["A1", "A2"])
        with self.file_origin():
            self.put({rm(ALPHA): broken})
        got = self.status(self.w)
        roadmaps = {r["path"]: r for r in got["repos"][0]["roadmaps"]}
        self.assertEqual([e["id"] for e in roadmaps[rm(BETA)]["epics"]], ["B1"])
        alpha = alpha_lines(got)
        self.assertTrue(alpha, got["problems"])
        self.assertTrue(all(p["repo"] == got["repos"][0]["top"] for p in alpha))
        self.assertNotEqual([p["reason"] for p in alpha], [p["reason"] for p in alpha_lines(before)])   # 깬 사유가 실렸다
        self.assertEqual(roadmaps[rm(ALPHA)]["epics"], [])

    def test_gh_failure_keeps_the_rest(self):             # AC5
        quiet = self.status(self.w, github=False)
        got = self.status(self.w, FAKE_GH_RC="1")
        repo = got["repos"][0]
        self.assertIn("graphql", self.gh_log.read_text(encoding="utf-8"))   # 양성 대조: 정말 gh 를 불러 실패했다
        self.assertIsNone(repo["github"])
        self.assertEqual(repo["github_state"], "failed")
        self.assertEqual(len(self.parts(got, "github")), 1, got["problems"])
        self.assertEqual(self.parts(got, "github")[0]["repo"], repo["top"])
        self.assertEqual(repo["roadmaps"], quiet["repos"][0]["roadmaps"])

    def test_no_github_flag_does_not_call_gh(self):
        got = self.status(self.w, github=False)
        self.assertEqual(self.gh_log.read_text(encoding="utf-8"), "")
        self.assertEqual(got["repos"][0]["github_state"], "skipped")
        self.assertIsNone(got["repos"][0]["github"])
        self.assertEqual(self.parts(got, "github"), [])
        got = self.status(self.w)                         # 짝: 인자 없이 부르면 gh 를 부른다
        self.assertIn("graphql", self.gh_log.read_text(encoding="utf-8"))
        self.assertEqual(got["repos"][0]["github_state"], "ok")
        self.assertEqual(got["repos"][0]["github"], {"login": "me", "open_issues": 3, "prs": [], "prs_more": False})
        self.assertEqual(self.parts(got, "github"), [])

    def test_sessions_are_filtered_by_repo(self):         # AC4
        link = self.t / "link"
        os.symlink(str(self.w), str(link))
        prefix = self.t / (self.w.name + "-other")        # 글자 앞부분만 같은 이웃 폴더 — 그 레포 안이 아니다
        prefix.mkdir()
        record = self.cfg / "projects" / "p" / (SID_IN + ".jsonl")
        record.parent.mkdir(parents=True)
        record.write_text(json.dumps({"type": "assistant", "isSidechain": False, "timestamp": "2026-12-12T01:00:00.000Z",
                                      "message": {"id": "msg_1", "model": "m-x", "role": "assistant",
                                                  "content": [{"type": "text", "text": "끝났다"}],
                                                  "usage": {"input_tokens": "많이", "output_tokens": 1}}}) + "\n",
                          encoding="utf-8")
        self.sessions([{"pid": 4242, "sessionId": SID_IN, "cwd": str(self.w / "docs"), "kind": "interactive"},
                       {"pid": 4343, "sessionId": SID_LINK, "cwd": str(link), "kind": "bg"},
                       {"pid": 5151, "sessionId": SID_OUT, "cwd": str(self.t / "elsewhere"), "kind": "interactive"},
                       {"pid": 6161, "sessionId": SID_PREFIX, "cwd": str(prefix), "kind": "interactive"}])
        got = self.status(self.w, github=False)
        rows = got["repos"][0]["sessions"]
        self.assertEqual([(s["pid"], s["session_id"]) for s in rows], [(4242, SID_IN), (4343, SID_LINK)])
        self.assertEqual(rows[0]["cwd"], str(self.w / "docs"))
        self.assertEqual((rows[0]["model"], rows[0]["last_line"]), ("m-x", "끝났다"))
        self.assertIsNone(rows[1]["model"])
        refs = {p["ref"] for p in self.parts(got, "session")}
        self.assertIn(SID_IN + " context_tokens", refs)    # 읽지 못한 사용량 — 그 칸만 비고 사유
        self.assertIn(SID_LINK + " record", refs)          # 기록이 없다 — 칸이 모두 비고 사유
        self.assertEqual(self.parts(got, "sessions"), [])
        got = self.status(self.w, github=False, FAKE_CLAUDE_RC="1")
        self.assertEqual(got["repos"][0]["sessions"], [])
        lines = self.parts(got, "sessions")
        self.assertEqual(len(lines), 1, got["problems"])
        self.assertIsNone(lines[0]["repo"])

    def test_leader_outside_every_repo_is_attached_by_the_roadmap(self):
        away = self.t / "elsewhere"
        away.mkdir()
        self.claim(ALPHA, session=SID_OUT)
        self.claim(BETA, session=SID_OUT)                 # 로드맵 둘이 같은 리더를 적었다
        self.sessions([{"pid": 5151, "sessionId": SID_OUT, "cwd": str(away), "kind": "interactive"},
                       {"pid": 6161, "sessionId": SID_PREFIX, "cwd": str(away), "kind": "interactive"}])
        got = self.status(self.w, github=False)
        self.assertEqual([r["conductor_session"] for r in got["repos"][0]["roadmaps"]], [SID_OUT, SID_OUT])
        self.assertEqual([s["pid"] for s in got["repos"][0]["sessions"]], [5151])

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한에 막히지 않는다")
    def test_folder_that_cannot_be_looked_at_says_why(self):
        shut = self.t / "shut"
        (shut / "in").mkdir(parents=True)
        plain = self.t / "plain.txt"
        plain.write_text("x", encoding="utf-8")
        gone = self.t / "gone"
        self.addCleanup(shut.chmod, 0o755)
        shut.chmod(0o000)
        got = self.status(shut / "in", plain, gone, github=False)
        self.assertEqual(got["skipped"], [str(plain), str(gone)])
        self.assertEqual([(p["repo"], p["part"]) for p in got["problems"]], [(str(shut / "in"), "roadmap")])
        self.assertIn("PermissionError", got["problems"][0]["reason"])

    def test_session_entry_has_exactly_the_remaining_fields(self):    # B27 — 비용 칸 없음, 남은 칸은 그대로
        record = self.cfg / "projects" / "p" / (SID_IN + ".jsonl")
        record.parent.mkdir(parents=True)
        rows = [{"type": "api-request", "timestamp": "2026-12-12T01:00:00.000Z",
                 "params": {"output_config": {"effort": "high"}}},
                {"type": "assistant", "isSidechain": False, "timestamp": "2026-12-12T01:05:00.000Z",
                 "message": {"id": "msg_1", "model": "m-x", "role": "assistant",
                             "content": [{"type": "text", "text": "첫 줄이다\n둘째 줄"}],
                             "usage": {"input_tokens": 5, "output_tokens": 70, "cache_read_input_tokens": 100,
                                       "cache_creation_input_tokens": 20,
                                       "cache_creation": {"ephemeral_5m_input_tokens": 20,
                                                          "ephemeral_1h_input_tokens": 0}, "speed": "standard"}}}]
        record.write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
        self.sessions([{"pid": 4242, "sessionId": SID_IN, "cwd": str(self.w), "kind": "interactive",
                        "waitingFor": "permission prompt"}])
        got = self.status(self.w, github=False)
        entry = got["repos"][0]["sessions"][0]
        self.assertEqual(set(entry), {"pid", "session_id", "cwd", "kind", "waiting_for", "model", "effort",
                                      "context_tokens", "last_line", "last_activity_at", "question"})
        self.assertEqual(entry["waiting_for"], "permission prompt")
        self.assertEqual((entry["model"], entry["effort"], entry["context_tokens"], entry["last_line"],
                          entry["last_activity_at"], entry["question"]),
                         ("m-x", "high", 125, "첫 줄이다", "2026-12-12T01:05:00.000Z", None))
        self.assertEqual(self.parts(got, "session"), [])
        self.assertEqual(got["schema"], 2)

    def test_unknown_default_branch(self):                # Review Focus 5
        self.g("remote", "set-head", "origin", "--delete")
        got = self.status(self.w)
        repo = got["repos"][0]
        self.assertTrue(self.parts(got, "roadmap"), got["problems"])
        self.assertIsNone(repo["default_branch"])
        self.assertEqual(repo["roadmaps"], [])
        self.assertTrue(all(e["prs"] == [] for r in repo["roadmaps"] for e in r["epics"]))

    # ── 마지막 리뷰의 고침 ──

    def test_ssh_alias_origin_gives_the_real_address(self):
        extra = fake_ssh(self.t)
        for origin, url in (("git@gh-work:O/r.git", "https://github.com/O/r"), ("git@nowhere:O/r.git", None)):
            with self.subTest(origin):
                self.g("remote", "set-url", "origin", origin)
                (self.t / "ssh.log").write_text("", encoding="utf-8")
                got = self.status(self.w, github=False, **extra)
                self.assertEqual(got["repos"][0]["github_url"], url)
                self.assertEqual(len((self.t / "ssh.log").read_text(encoding="utf-8").splitlines()), 1)   # 정말 가짜 ssh 로 풀었다

    def test_folder_without_a_work_tree_says_why(self):
        bare = self.t / "bare.git"
        subprocess.run(["git", "init", "-q", "--bare", str(bare)], env=ENV, check=True)
        for folder in (self.w / ".git", bare):
            with self.subTest(str(folder)):
                got = self.status(folder, github=False)
                self.assertEqual((len(got["repos"]), got["skipped"], got["repos"][0]["roadmaps"]), (1, [], []))
                self.assertEqual([(p["repo"], p["ref"]) for p in self.parts(got, "roadmap")], [(got["repos"][0]["top"], "")],
                                 got["problems"])
                self.assertIn(str(folder), self.parts(got, "roadmap")[0]["reason"])
        got = self.status(self.w, github=False)           # 짝: 작업 폴더를 넘기면 그 줄이 없다
        self.assertEqual([p for p in self.parts(got, "roadmap") if p["ref"] == ""], [])

    def test_usage(self):
        self.assertEqual(self.run_collector("status").returncode, 2)
        self.assertEqual(self.run_collector("status", "--no-github").returncode, 2)
        self.assertEqual(self.run_collector("doc", "--folder", str(self.w), "--branch", "trunk").returncode, 2)
        self.assertEqual(self.run_collector().returncode, 2)
        self.assertEqual(self.gh_log.read_text(encoding="utf-8"), "")

    def test_doc_cli(self):
        rc, got = self.out("doc", "--folder", str(self.w), "--branch", "trunk", "--path", rm(ALPHA))
        self.assertEqual(rc, 0)
        self.assertIs(got["ok"], True, got)
        self.assertEqual(got["schema"], 2)
        self.assertIn("# 알파 — 로드맵", got["text"])
        rc, got = self.out("doc", "--folder", str(self.w), "--branch", "trunk", "--path", "../x")
        self.assertEqual(rc, 0)
        self.assertIs(got["ok"], False)
        self.assertEqual(got["schema"], 2)
        self.assertTrue(got["reason"])


class InProcessRepo(StateRepo):
    """수집기를 이 프로세스에서 부르는 시험의 바탕 — 진짜 `claude` 와 `~/.claude` 를 쓰지 않는다."""

    def setUp(self):
        super().setUp()
        self.lc = lc = importlib.import_module("lookout_collect")
        self.cfg = self.t / "cfg"                         # 진짜 ~/.claude 의 세션 기록을 읽지 않는다(판정 R15)
        self.cfg.mkdir()
        for patcher in (mock.patch.object(lc.ls, "list_sessions", return_value=[]),   # 진짜 claude 를 부르지 않는다
                        mock.patch.dict(os.environ, {"CLAUDE_CONFIG_DIR": str(self.cfg)})):
            patcher.start()
            self.addCleanup(patcher.stop)


class InProcess(InProcessRepo):
    """한 레포 · 한 로드맵을 읽다가 예외가 나도 다른 레포 · 다른 로드맵의 자료는 그대로다(브리프 규칙)."""

    def setUp(self):
        super().setUp()
        self.w2 = self.clone("w2")        # 같은 원격의 다른 클론 — 공용 폴더가 달라 다른 레포다

    def test_one_repo_exception_keeps_other_repos(self):
        real = cp.atlas
        first = str(self.w.resolve())

        def atlas(cwd, deadline):
            if str(Path(cwd).resolve()) == first:
                raise RuntimeError("터짐")
            return real(cwd, deadline)

        ok_gh = {"login": "me", "open_issues": 0, "prs": [], "prs_more": False, "by_branch": {}, "by_number": {},
                 "issues": {}, "missing": [], "cut": 0}
        with mock.patch.object(self.lc.cp, "atlas", atlas), mock.patch.object(self.lc.lg, "read", return_value=ok_gh):
            got = self.lc.collect([str(self.w), str(self.w2)], github=True)
        broken, fine = got["repos"]
        self.assertEqual(broken["roadmaps"], [])
        self.assertEqual(len([p for p in got["problems"] if (p["repo"], p["part"]) == (broken["top"], "roadmap")]), 1,
                         got["problems"])                 # 지도가 빈 사유는 한 번만 실린다
        self.assertEqual(broken["github_state"], "ok")    # 지도만 비고 그 레포의 다음 칸(GitHub)은 계속 읽는다
        self.assertEqual(Path(broken["top"]).resolve(), self.w.resolve())   # 읽힌 칸은 남는다
        self.assertTrue([p for p in got["problems"] if p["repo"] == broken["top"] and "터짐" in p["reason"]],
                        got["problems"])
        self.assertEqual(sorted(r["path"] for r in fine["roadmaps"]), [rm(ALPHA), rm(BETA)])

    def test_unexpected_repo_exception_keeps_other_repos(self):
        real = self.lc.github_url
        first = str(self.w.resolve())

        def url(folder):                                  # 몫마다의 울타리 밖에서 터진다
            if str(Path(folder).resolve()) == first:
                raise RuntimeError("터짐")
            return real(folder)

        rows = [{"pid": 1, "session_id": "99999999-w", "cwd": str(self.w), "kind": None}]
        with mock.patch.object(self.lc, "github_url", url), \
                mock.patch.object(self.lc.ls, "list_sessions", return_value=rows):
            got = self.lc.collect([str(self.w), str(self.w2)], github=False)
        broken, fine = got["repos"]
        self.assertEqual((broken["roadmaps"], broken["folders"]), ([], [str(self.w)]))
        self.assertEqual(Path(broken["top"]).resolve(), self.w.resolve())   # 앞서 읽힌 칸과 세션은 남는다
        self.assertEqual([s["pid"] for s in broken["sessions"]], [1])
        self.assertEqual([p["repo"] for p in got["problems"] if "터짐" in p["reason"]], [broken["top"]], got["problems"])
        self.assertEqual(sorted(r["path"] for r in fine["roadmaps"]), [rm(ALPHA), rm(BETA)])
        with mock.patch.object(self.lc, "github_url", url), \
                mock.patch.object(self.lc, "worktrees", side_effect=RuntimeError("목록")):   # top 도 모르면 받은 폴더
            got = self.lc.collect([str(self.w)], github=False)
        self.assertEqual([p["repo"] for p in got["problems"] if "터짐" in p["reason"]], [str(self.w)], got["problems"])

    def test_worktree_list_failure_empties_only_sessions(self):    # 판정 R26
        real = self.lc.worktrees
        folders = [str(self.w), str(self.w2)]
        rows = [{"pid": i, "session_id": "99999999-%d" % i, "cwd": f, "kind": None} for i, f in enumerate(folders)]
        ok_gh = {"login": "me", "open_issues": 0, "prs": [], "prs_more": False, "by_branch": {}, "by_number": {},
                 "issues": {}, "missing": [7], "cut": 0}
        for bad, folder in enumerate(folders):
            def trees(cwd, deadline, folder=folder):
                if cwd == folder:
                    raise RuntimeError("터짐")
                return real(cwd, deadline)

            with self.subTest(folder), mock.patch.object(self.lc, "worktrees", trees), \
                    mock.patch.object(self.lc.ls, "list_sessions", return_value=rows), \
                    mock.patch.object(self.lc.lg, "read", return_value=ok_gh):
                got = self.lc.collect(folders, github=True)
                broken, fine = got["repos"][bad], got["repos"][1 - bad]
                self.assertEqual((broken["top"], broken["name"], broken["sessions"]), (None, None, []))
                self.assertEqual([s["pid"] for s in fine["sessions"]], [1 - bad])
                for repo in (broken, fine):
                    self.assertEqual(sorted(r["path"] for r in repo["roadmaps"]), [rm(ALPHA), rm(BETA)])
                    self.assertEqual((repo["github_state"], repo["default_branch"]), ("ok", "trunk"))
                self.assertEqual([p for p in got["problems"] if p["part"] == "sessions"],
                                 [{"repo": folder, "part": "sessions", "ref": "",
                                   "reason": "worktree 목록을 읽지 못해 이 레포의 세션을 싣지 못했다 — RuntimeError: 터짐"}])
                self.assertEqual({p["repo"] for p in got["problems"] if p["part"] == "github"}, {folder, fine["top"]})
                self.assertEqual({p["repo"] for p in got["problems"]}, {folder, fine["top"]})   # 어느 레포인지 늘 보인다

    def test_session_goes_to_the_deepest_repo(self):
        inner = self.w / "inner"                         # 다른 레포가 이 레포 폴더 안에 있다
        subprocess.run(["git", "init", "-q", str(inner)], env=ENV, check=True)
        rows = [{"pid": 1, "session_id": "55555555-inner", "cwd": str(inner), "kind": None},
                {"pid": 2, "session_id": "66666666-outer", "cwd": str(self.w), "kind": None}]
        with mock.patch.object(self.lc.ls, "list_sessions", return_value=rows):
            got = self.lc.collect([str(self.w), str(inner)], github=False)
        outer_repo, inner_repo = got["repos"]
        self.assertEqual([s["pid"] for s in outer_repo["sessions"]], [2])
        self.assertEqual([s["pid"] for s in inner_repo["sessions"]], [1])
        record_lines = [p["reason"] for p in got["problems"] if p["part"] == "session"]
        self.assertEqual(len(record_lines), 2, got["problems"])
        self.assertTrue(all(str(self.cfg) in r for r in record_lines), record_lines)   # 임시 설정 폴더만 읽었다

    def test_session_exception_still_gives_output(self):    # 판정 R18
        rows = [{"pid": 1, "session_id": "77777777-a", "cwd": str(self.w), "kind": None},
                {"pid": 2, "session_id": "88888888-b", "cwd": str(self.w), "kind": None}]
        real = self.lc.ls.read_record
        calls = []

        def record(sid, environ=None):
            calls.append(sid)
            return real(sid, environ)

        def boom(path, top):                              # 둘째 세션을 가르다가 터진다 — 읽힌 첫 세션은 남는다
            if len(calls) == 1:
                raise RuntimeError("터짐")
            return os.path.commonpath([path, top]) == top

        buf = io.StringIO()
        with mock.patch.object(self.lc.ls, "list_sessions", return_value=rows), \
                mock.patch.object(self.lc.ls, "read_record", record), mock.patch.object(self.lc, "_inside", boom), \
                contextlib.redirect_stdout(buf):
            rc = self.lc.main(["status", "--no-github", str(self.w)])
        self.assertEqual(rc, 0)
        got = json.loads(buf.getvalue())
        self.assertEqual([s["pid"] for s in got["repos"][0]["sessions"]], [1])
        self.assertEqual(sorted(r["path"] for r in got["repos"][0]["roadmaps"]), [rm(ALPHA), rm(BETA)])
        lines = [p for p in got["problems"] if p["part"] == "sessions"]
        self.assertEqual([(p["repo"], "터짐" in p["reason"]) for p in lines], [(None, True)], got["problems"])

    def test_one_roadmap_exception_keeps_other_roadmaps(self):
        real = self.lc.le.roadmap_entry

        def entry(cwd, rel, *rest):
            if rel == rm(ALPHA):
                raise RuntimeError("터짐")
            return real(cwd, rel, *rest)

        with mock.patch.object(self.lc.le, "roadmap_entry", entry):
            got = self.lc.collect([str(self.w)], github=False)
        self.assertEqual([r["path"] for r in got["repos"][0]["roadmaps"]], [rm(BETA)])
        hit = [p for p in got["problems"] if p["ref"] == rm(ALPHA) and "터짐" in p["reason"]]
        self.assertEqual([p["part"] for p in hit], ["roadmap"], got["problems"])

    def test_ssh_alias_is_resolved_once_per_repo(self):   # 로드맵이 둘이어도 ssh 는 한 번
        link = "\n관련 https://github.com/O/r/issues/41\n"
        self.put({rm(name): (self.w / rm(name)).read_text(encoding="utf-8") + link for name in (ALPHA, BETA)})
        self.g("remote", "set-url", "origin", "git@gh-work:O/r.git")
        issue = {"number": 41, "title": "t", "state": "OPEN", "url": "https://github.com/O/r/issues/41"}
        ok_gh = {"login": "me", "open_issues": 0, "prs": [], "prs_more": False, "by_branch": {}, "by_number": {},
                 "issues": {41: issue}, "missing": [], "cut": 0}
        env = dict(fake_ssh(self.t), PATH=str(self.t / "bin") + os.pathsep + os.environ["PATH"])
        with mock.patch.dict(os.environ, env), mock.patch.object(self.lc.lg, "read", return_value=ok_gh) as read, \
                contextlib.redirect_stderr(io.StringIO()):
            repo = self.lc.collect([str(self.w)], github=True)["repos"][0]
        self.assertEqual(read.call_args.args[3], [41])    # 별칭을 풀어 이 레포의 이슈 주소로 알아본다
        self.assertEqual([(r["path"], r["issues"]) for r in repo["roadmaps"]], [(rm(ALPHA), [issue]), (rm(BETA), [issue])])
        self.assertEqual(repo["github_url"], "https://github.com/O/r")
        self.assertEqual(len((self.t / "ssh.log").read_text(encoding="utf-8").splitlines()), 1)

    def test_missing_and_cut_are_reported_but_github_is_ok(self):   # 인터페이스 R6 · R2
        got_gh = {"login": "me", "open_issues": 0, "prs": [], "prs_more": False, "by_branch": {}, "by_number": {},
                  "issues": {}, "missing": [7, 9], "cut": 2, "cut_reason": "둘째 질의가 멈췄다"}
        with mock.patch.object(self.lc.lg, "read", return_value=got_gh) as read:
            got = self.lc.collect([str(self.w)], github=True)
        self.assertTrue(read.called)
        repo = got["repos"][0]
        self.assertEqual((repo["github_state"], repo["github"]["login"]), ("ok", "me"))
        lines = [p["reason"] for p in got["problems"] if p["part"] == "github"]
        self.assertEqual(len(lines), 2, got["problems"])
        self.assertTrue(any("#7" in r and "#9" in r for r in lines), lines)
        cut = [p for p in got["problems"] if p["part"] == "github" and "#7" not in p["reason"]]
        self.assertEqual([(p["ref"], "둘째 질의가 멈췄다" in p["reason"], "2개" in p["reason"]) for p in cut],
                         [("", True, True)], cut)
        got_gh.update(missing=[], cut=0, cut_reason=None)                 # 짝: 없으면 줄도 없다
        with mock.patch.object(self.lc.lg, "read", return_value=got_gh):
            got = self.lc.collect([str(self.w)], github=True)
        self.assertEqual([p for p in got["problems"] if p["part"] == "github"], [])

    def test_prs_read_table(self):   # 결정 B49 — 표의 행. 화면 몫은 lookout_store.test.mjs 의 같은 이름 행이다
        """gh 의 답만 가짜이고 질의를 나누는 일부터 출력까지는 진짜다. 별칭을 하나씩 물어 뒤 질의가 끊기게 한다."""
        lc, stop = self.lc, self.lc.gh_repo.GhStop("gh 가 멈췄다")
        self.g("remote", "set-url", "origin", ORIGIN)
        real_atlas = cp.atlas

        def graphql(fail_at):
            asked = []

            def answer(_cwd, _query, variables, _timeout, missing_ok=()):
                asked.append(variables)
                if fail_at is not None and len(asked) > fail_at:
                    raise stop
                repo = {k: {"nodes": []} for k in variables if k.startswith("b")}
                if len(asked) == 1:
                    repo.update(issues={"totalCount": 0}, pullRequests={"pageInfo": {"hasNextPage": False}, "nodes": []})
                return {"viewer": {"login": "me"}, "repository": repo}
            return answer

        def broken(cwd, deadline):                          # BETA 의 리더 기록만 읽지 못한다
            atlas = real_atlas(cwd, deadline)
            for rel, report in atlas["items"]:
                if rel == rm(BETA):
                    report["machine"], report["machine_error"] = None, "읽지 못한 줄"
            return atlas

        def read(github=True, fail_at=None, atlas=real_atlas, holder=None):
            with mock.patch.object(lc.lg, "ALIAS_MAX", 1), mock.patch.object(lc.cp, "atlas", atlas), \
                    mock.patch.object(lc.lg.gh_repo, "gh_graphql", side_effect=graphql(fail_at)), \
                    mock.patch.object(lc.le.cs, "holder", side_effect=holder, return_value=None):
                got = lc.collect([str(self.w)], github=github)
            repo = got["repos"][0]
            return repo["github_state"], {e["id"]: e["prs_read"] for r in repo["roadmaps"] for e in r["epics"]}, got["problems"]

        rows = [
            ("GitHub 묻지 않음", {"github": False}, "skipped", {"A1": False, "A2": False, "B1": False}),
            ("첫 질의 실패", {"fail_at": 0}, "failed", {"A1": False, "A2": False, "B1": False}),
            ("뒤 질의 끊김", {"fail_at": 1}, "ok", {"A1": True, "A2": False, "B1": False}),
            ("성공", {}, "ok", {"A1": True, "A2": True, "B1": True}),
            ("machine_error", {"atlas": broken}, "ok", {"A1": True, "A2": True, "B1": False}),
            ("지휘 표지만 못 읽음", {"holder": lc.le.cs.MachineError("표지가 깨졌다")}, "ok", {"A1": True, "A2": True, "B1": True}),
        ]
        for name, how, state, want in rows:
            with self.subTest(name):
                got_state, got, problems = read(**how)
                self.assertEqual((got_state, got), (state, want), problems)

    def test_a_branch_with_more_prs_than_one_page_is_a_github_reason(self):   # 설계 §8(B34 를 넓힌 것) · 결정 B49 — 화면 몫은 lookout_store.test.mjs 의 같은 이름 행이다
        """gh 의 답만 가짜다. 한 쪽에 다 들어오지 않은 브랜치는 `prs_read` 가 거짓이고 사유가 github 줄로 실린다 — 화면은 그 줄로
        「이상」 과 까닭을 보인다. 온 PR 은 그대로 싣는다."""
        lc = self.lc
        self.g("remote", "set-url", "origin", ORIGIN)

        def read(cut, github=True, recorded=None, stop=False):
            """recorded: 에픽 PR 절에 (에픽, 브랜치)의 번호를 적어 둔다. stop: 첫 질의 뒤에 끊긴다."""
            asked = []

            def answer(_cwd, _query, variables, _timeout, missing_ok=()):
                asked.append(variables)
                if stop and len(asked) > 1:
                    raise lc.gh_repo.GhStop("끊김")
                repo = {"issues": {"totalCount": 0}, "pullRequests": {"pageInfo": {"hasNextPage": False}, "nodes": []}}
                for alias, branch in variables.items():
                    if alias.startswith("b"):
                        state = "CLOSED" if branch == "feature/a2" else "MERGED"
                        repo[alias] = {"pageInfo": {"hasNextPage": branch in cut}, "nodes": [
                            {"number": n, "state": state, "createdAt": "A", "mergedAt": None, "url": "u", "headRefName": branch,
                             "baseRefName": "trunk", "isCrossRepository": False} for n in range(1, 11)]}
                    elif alias.startswith("n"):
                        repo[alias] = {"__typename": "PullRequest", "number": branch, "state": "MERGED", "createdAt": "A", "mergedAt": "B",
                                       "url": "u", "headRefName": recorded[1], "baseRefName": "trunk", "isCrossRepository": False}
                return {"viewer": {"login": "me"}, "repository": repo}

            def atlas(cwd, deadline):
                out = real(cwd, deadline)
                for _rel, report in out["items"]:
                    if recorded and any(b["id"] == recorded[0] for b in report["blocks"]):
                        report["machine"] = {"PR": [], lc.le.cs.EPIC_PR: [{"에픽": recorded[0], "브랜치": recorded[1], "번호": "#20"}]}
                return out

            real = cp.atlas
            with mock.patch.object(lc.lg.gh_repo, "gh_graphql", side_effect=answer), mock.patch.object(lc.cp, "atlas", atlas), \
                    mock.patch.object(lc.lg, "ALIAS_MAX", 1 if stop else lc.lg.ALIAS_MAX):
                got = lc.collect([str(self.w)], github=github)
            repo = got["repos"][0]
            return (repo["github_state"], {e["id"]: (e["prs_read"], len(e["prs"]), e["merged"]) for r in repo["roadmaps"] for e in r["epics"]},
                    [(p["repo"], p["ref"], p["reason"]) for p in got["problems"] if p["part"] == "github"], repo["top"])

        state, epics, reasons, top = read({"feature/a1", "feature/a2"})
        self.assertEqual((state, epics), ("ok", {"A1": (False, 10, 10), "A2": (False, 10, 0), "B1": (True, 10, 10)}))
        self.assertEqual([(repo, ref) for repo, ref, _why in reasons], [(top, "")], reasons)
        self.assertEqual([b in reasons[0][2] for b in ("feature/a1", "feature/a2", "feature/b1")], [True, True, False], reasons)
        _state, epics, reasons, _top = read(set())                        # 짝 — 다 들어오면 줄도 없다
        self.assertEqual((epics["A1"], reasons), ((True, 10, 10), []))
        state, epics, reasons, _top = read({"feature/a1"}, github=False)   # 묻지 않은 수집은 사유를 내지 않는다 — 앞 사유는 화면이 간직한다
        self.assertEqual((state, epics["A1"], reasons), ("skipped", (False, 0, 0), []))
        # 적힌 번호로 읽는 에픽은 그 목록에 기대지 않는다 — 잘려도 다 읽은 것이라 사유가 없다. 기대는 브랜치의 이름만 실린다
        _state, epics, reasons, _top = read({"feature/a1"}, recorded=("A1", "feature/a1"))
        self.assertEqual((epics["A1"], reasons), ((True, 1, 1), []))
        _state, epics, reasons, _top = read({"feature/a1", "feature/a2"}, recorded=("A1", "feature/a1"))
        self.assertEqual(([b in reasons[0][2] for b in ("feature/a1", "feature/a2")], len(reasons)), ([False, True], 1), reasons)
        _state, _epics, reasons, _top = read({"feature/a1"}, stop=True)    # 뒤 질의까지 끊기면 사유가 둘 다 실린다
        self.assertEqual((len(reasons), "끊김" in reasons[0][2], "feature/a1" in reasons[1][2]), (2, True, True), reasons)

    def test_prs_read_when_the_roadmap_cannot_be_read(self):   # 결정 B49 — 위 표의 이어지는 행. gh 의 답만 가짜다
        """브랜치를 모르는 블록은 빈 목록으로 온다. 그 블록을 손으로 만들지 않고 로드맵 · 설정을 깨뜨려 진짜 상태 계산이
        내게 한다. 깨진 동안 거짓이고, 고친 뒤 묻지 않은 수집에서도 거짓이다. 정말 브랜치가 없는 블록(확인 · 결정)은 참이다."""
        lc = self.lc
        ok_gh = {"login": "me", "open_issues": 0, "prs": [], "prs_more": False, "by_number": {}, "issues": {},
                 "missing": [], "cut": 0,
                 "by_branch": {b: [{"number": n, "state": "merged", "opened_at": "A", "merged_at": "B", "url": None, "branch": b,
                                    "base": "trunk", "cross_repo": False}]
                               for n, b in ((1, "feature/a1"), (2, "feature/a2"), (3, "feature/b1"))}}
        decision = ("### A3 — 정하기\n- 의도: 가\n- 범위:\n  - 한다: x\n  - 안 한다: y\n- 의존: 없음\n- 완료: 결정 기록\n"
                    "- 묶음: 없음\n- 경로 예약: 없음\n- 발화: S1\n- 항목: K1\n\n")
        good = roadmap_text("알파 — 로드맵", self.ALPHA_BLOCKS + decision)

        def put(files):                                     # 원격은 file:// 일 때만 받는다
            self.g("remote", "set-url", "origin", "file://%s" % self.o)
            self.put(files)
            self.g("remote", "set-url", "origin", ORIGIN)

        def read(github=True):
            """{에픽: (단계가 「알 수 없음」 인가, prs_read, 머지된 수, 전체 수)}"""
            with mock.patch.object(lc.lg, "read", return_value=ok_gh):
                got = lc.collect([str(self.w)], github=github)
            return {e["id"]: (e["stage"] == "알 수 없음", e["prs_read"], e["merged"], e["total"])
                    for r in got["repos"][0]["roadmaps"] for e in r["epics"]}, got["problems"]

        put({rm(ALPHA): good})
        answered = {"A1": (False, True, 1, 1), "A2": (False, True, 1, 1), "A3": (False, True, 0, 0), "B1": (False, True, 1, 1)}
        quiet = {"A1": (False, False, 0, 1), "A2": (False, False, 0, 1), "A3": (False, False, 0, 0), "B1": (False, False, 0, 1)}
        lost = (True, False, 0, 0)
        only_alpha = {"A1": lost, "A2": lost, "A3": lost, "B1": answered["B1"]}
        rows = [
            ("로드맵 형식 깨짐", {rm(ALPHA): good.replace("- 의존: 없음", "- 의존: 없는것", 1)}, only_alpha),
            ("로드맵 형식 깨짐 — 브랜치 칸이 비었다", {rm(ALPHA): good.replace("- 브랜치: feature/a1", "- 브랜치:", 1)}, only_alpha),
            ("로드맵 형식 깨짐 — 브랜치 칸이 없다", {rm(ALPHA): good.replace("- 브랜치: feature/a1\n", "", 1)}, only_alpha),
            # 제목이 깨지면 그 에픽이 실리지 않는다 — 앞 값은 화면이 간직한다(lookout_store.test.mjs 의 같은 이름 행)
            ("에픽 제목 깨짐", {rm(ALPHA): good.replace("### A1 — ", "### A1 ", 1)}, {k: v for k, v in only_alpha.items() if k != "A1"}),
            ("모르는 형식", {rm(ALPHA): good.replace("type: roadmap\n", "type: roadmap\nlayout: 처음보는것\n", 1)}, only_alpha),
            ("설정 오류 — 로드맵 머리말", {rm(ALPHA): good.replace("type: roadmap\n", "type: roadmap\nhuman_gate: 아무거나\n", 1)},
             only_alpha),
            # 레포 설정이 깨지면 지도가 없다 — 로드맵을 하나도 싣지 않으므로 참이 나갈 에픽도 없다(결정 B52)
            ("설정 오류 — 레포 설정", {".devbrew.md": "---\nstate_branch: 아무거나\n---\n"}, {}),
        ]
        fixed = {rm(ALPHA): good, ".devbrew.md": "---\nparallel_default: 3\n---\n"}
        for name, files, want in rows:
            with self.subTest(name):
                put(dict(fixed, **{"note.md": name}))
                got, problems = read()
                self.assertEqual(got, answered, problems)   # 양성 대조 — 깨지기 전에는 모두 받았다
                put(files)
                got, problems = read()
                self.assertEqual(got, want, problems)
                put(fixed)
                got, problems = read(github=False)
                self.assertEqual(got, quiet, problems)


class Budgets(InProcessRepo):
    """지도 · GitHub · 로드맵 문서가 시간 예산을 따로 받는다. 시계는 멈춘 대역이고 몫마다 쓴 시간을 시험이 더한다."""

    def setUp(self):
        super().setUp()
        self.now = 1000.0
        patcher = mock.patch("time.monotonic", lambda: self.now)
        patcher.start()
        self.addCleanup(patcher.stop)

    def collect(self, **spend):
        """몫의 걸음마다 spend 초를 쓰고 진짜를 부른다(read 만 대역이다). (결과, 걸음마다 시작할 때 남은 시간)."""
        lc, left = self.lc, {}
        ok_gh = {"login": "me", "open_issues": 0, "prs": [], "prs_more": False, "by_branch": {}, "by_number": {},
                 "issues": {}, "missing": [], "cut": 0}

        def step(name, real):
            def run(*args):
                left.setdefault(name, args[-1].left(name))
                self.now += spend.get(name, 0)
                return real(*args)
            return run

        def read(*_args, timeout, budget):
            left["read"] = (timeout, budget)
            self.now += spend.get("read", 0)
            return ok_gh

        with mock.patch.object(lc, "worktrees", step("worktrees", lc.worktrees)), \
                mock.patch.object(lc.cp, "atlas", step("atlas", lc.cp.atlas)), \
                mock.patch.object(lc.le, "wanted", step("wanted", lc.le.wanted)), \
                mock.patch.object(lc.le, "roadmap_entry", step("roadmap_entry", lc.le.roadmap_entry)), \
                mock.patch.object(lc.lg, "read", read):
            got = lc.collect([str(self.w)], github=True)
        return got, left

    def timeouts(self, got):
        return [(p["part"], p["ref"]) for p in got["problems"] if "TimedOut" in p["reason"]]

    def paths(self, got):
        return sorted(r["path"] for r in got["repos"][0]["roadmaps"])

    def test_each_part_starts_with_its_own_budget(self):
        got, left = self.collect(worktrees=10, atlas=30, wanted=5, read=25, roadmap_entry=10)
        self.assertEqual(left, {"worktrees": 60, "atlas": 50, "wanted": 30, "read": (20, 25), "roadmap_entry": 30})
        self.assertEqual(self.timeouts(got), [])
        self.assertEqual(got["repos"][0]["github_state"], "ok")
        self.assertEqual(self.paths(got), [rm(ALPHA), rm(BETA)])

    def test_map_out_of_time_empties_only_the_map(self):
        for name, empty in (("worktrees", [("sessions", ""), ("roadmap", "")]), ("atlas", [("roadmap", "")])):
            with self.subTest(name):
                got, left = self.collect(**{name: 60})
                self.assertEqual(self.timeouts(got), empty)
                self.assertEqual((got["repos"][0]["github_state"], self.paths(got)), ("ok", []))
                self.assertEqual(left["wanted"], 30)

    def test_github_out_of_time_empties_only_github(self):
        got, left = self.collect(wanted=30)
        self.assertEqual(self.timeouts(got), [("github", "")])
        self.assertEqual((got["repos"][0]["github_state"], got["repos"][0]["github"]), ("failed", None))
        self.assertEqual(left["roadmap_entry"], 30)
        self.assertEqual(self.paths(got), [rm(ALPHA), rm(BETA)])

    def test_documents_out_of_time_keep_the_rest(self):
        got, _left = self.collect(roadmap_entry=15)      # 첫 문서는 15초에 읽히고, 둘째를 읽을 때 30초가 찬다
        self.assertEqual(self.timeouts(got), [("roadmap", rm(BETA))])
        self.assertEqual(self.paths(got), [rm(ALPHA)])
        self.assertEqual((got["repos"][0]["github_state"], got["repos"][0]["default_branch"]), ("ok", "trunk"))

    def slow_trees(self, spend, seen):
        """worktree 목록을 읽을 때마다 남은 시간을 seen 에 적고 spend 초를 쓴다."""
        real = self.lc.worktrees

        def trees(*args):
            seen.append(args[-1].left("worktrees"))
            self.now += spend
            return real(*args)
        return mock.patch.object(self.lc, "worktrees", trees)

    def test_a_later_repo_gets_only_what_is_left_of_the_total(self):
        self.assertEqual(self.lc.TOTAL_BUDGET, 150)
        w2, seen = self.clone("w2"), []
        with self.slow_trees(130, seen):                       # 첫 레포가 130초를 쓴다
            self.lc.collect([str(self.w), str(w2)], github=False)
        self.assertEqual(seen, [60, 20])                       # 둘째 레포의 지도 몫은 60초가 아니라 남은 20초다

    def test_a_repo_after_the_total_budget_is_blank_with_a_reason(self):
        w2, seen = self.clone("w2"), []
        with self.slow_trees(150, seen):                       # 첫 레포가 전체 시간을 다 쓴다
            got = self.lc.collect([str(self.w), str(w2)], github=False)
        self.assertEqual(len(seen), 1)                         # 둘째 레포는 읽기를 시작하지 않는다
        second = got["repos"][1]
        self.assertEqual((second["roadmaps"], second["top"], second["sessions"]), ([], None, []))
        self.assertEqual({(p["part"], p["ref"]) for p in got["problems"] if p["repo"] == str(w2)},
                         {("roadmap", ""), ("sessions", "")})   # 로드맵도 세션도 읽지 못했다고 싣는다

    def test_a_repo_after_the_total_budget_says_github_was_not_read(self):
        w2, seen = self.clone("w2"), []
        ok_gh = {"login": "me", "open_issues": 0, "prs": [], "prs_more": False, "by_branch": {}, "by_number": {},
                 "issues": {}, "missing": [], "cut": 0}
        with self.slow_trees(150, seen), mock.patch.object(self.lc.lg, "read", return_value=ok_gh):
            got = self.lc.collect([str(self.w), str(w2)], github=True)
        self.assertEqual(len(seen), 1)
        second = got["repos"][1]
        self.assertEqual((second["github_state"], second["github"]), ("failed", None))
        mine = [p for p in got["problems"] if p["repo"] == str(w2)]
        self.assertEqual({(p["part"], p["ref"]) for p in mine},
                         {("roadmap", ""), ("sessions", ""), ("github", "")})   # GitHub 도 묻지 못했다고 싣는다
        self.assertEqual(len({p["reason"] for p in mine}), 1, mine)            # 세 줄 모두 같은 「전체 시간」 사유다

    def test_github_gets_only_what_is_left_of_the_total(self):
        _got, left = self.collect(worktrees=130)              # 지도 몫에서 130초를 쓴다 — 전체에서 20초가 남는다
        self.assertEqual(left["wanted"], 20)                  # GitHub 몫은 30초가 아니라 남은 20초다
        self.assertEqual(left["read"], (20, 20))

    def test_documents_get_only_what_is_left_of_the_total(self):
        got, left = self.collect(worktrees=55, read=80)       # 지도 55초 · GitHub 80초 — 전체에서 15초가 남는다
        self.assertEqual(got["repos"][0]["github_state"], "ok")
        self.assertEqual(left["roadmap_entry"], 15)           # 문서 몫은 30초가 아니라 남은 15초다
        self.assertEqual(self.paths(got), [rm(ALPHA), rm(BETA)])

    def test_session_records_stop_at_the_total_budget(self):
        rows = [{"pid": i, "session_id": "s-%d" % i, "cwd": str(self.w), "kind": None, "waiting_for": "input needed"}
                for i in (1, 2)]

        def slow_record(sid, *rest):
            self.now += 150
            return dict(dict.fromkeys(self.lc.ls.FIELDS), model="m-x"), []
        with mock.patch.object(self.lc.ls, "list_sessions", return_value=rows), \
                mock.patch.object(self.lc.ls, "read_record", slow_record):
            got = self.lc.collect([str(self.w)], github=False)
        sessions = got["repos"][0]["sessions"]
        self.assertEqual([(s["pid"], s["model"], s["waiting_for"]) for s in sessions],
                         [(1, "m-x", "input needed"), (2, None, "input needed")])   # 둘째는 목록의 칸만 실린다
        self.assertEqual([p["ref"].split()[0] for p in got["problems"] if p["part"] == "session"], ["s-2"])


if __name__ == "__main__":
    unittest.main()
