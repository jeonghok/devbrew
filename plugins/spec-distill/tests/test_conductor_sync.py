#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conductor_sync.py — 걸음 1 의 맞추기를 명령 하나로 돈다(설계 §2 · AC10 · AC11 · AC12).

픽스처: 버릴 레포 하나(origin 은 git@github.com:me/r.git — 가짜 ssh 가 로컬 bare 레포로 잇는다) · PATH 앞의 가짜 gh · hc.
명령은 실제 하위 프로세스로 부른다 — 이 레포의 스크립트는 가짜로 바꾸지 않는다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_conductor_sync.py
"""
from __future__ import annotations

import contextlib
import io
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
import unittest.mock
from pathlib import Path

PLUGIN = Path(__file__).resolve().parent.parent
SCRIPTS = PLUGIN / "scripts"
SYNC = SCRIPTS / "conductor_sync.py"
FX = PLUGIN / "tests" / "fixtures" / "conductor-e2e"   # 버릴 brief(C1 · S1 · OQ1)
sys.path.insert(0, str(SCRIPTS))
import conductor_note as NOTE  # noqa: E402
import conductor_state as cs  # noqa: E402
import conductor_sync as SY  # noqa: E402
import conductor_toc as TOC  # noqa: E402
import control_plane as CP  # noqa: E402

SID, OTHER = "session-sync0001", "session-sync0002"
RD = "docs/superpowers/roadmaps/"
RM = RD + "rm/roadmap.md"
TM = RD + "tm/roadmap.md"
ME = "t9a"
SEGMENTS = ("자리", "원격 받기", "작업 목록", "표지", "기본 브랜치", "앞 세션의 질문 창", "PR 캐시", "상태 브랜치", "세션 담당자",
            "스위트 잠금", "실행 원장", "거두기", "주인 모를 worktree", "판 차이", "지난 시간", "자리 글")
FIRST_ONLY = ("거두기", "주인 모를 worktree", "판 차이")
WAITING_HEAD_TEXT = "사용자를 기다리는 질문 (오래된 순)"
ROLE_DOC = "리더 역할 문서의 고유 글 7f3a"   # 리더 묶음 본문에만 있는 줄
NOTE_BODY = ("## 지금 자리\n\n- E1 — 걸음 3 · 계획 담당자를 보낸다\n\n## 아직 문서에 없는 것\n\n- 없음\n\n"
             "## 열어 둔 질문\n\n- 없음\n\n## 들고 있는 것\n\n- 없음\n")
TIME_LINE = re.compile(r"맞추기 — [0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2} 기준")
RESUME_TAIL = " · 지시서: " + str(SCRIPTS.parent / "references" / "conducting-resume.md")
ELAPSED_LINE = re.compile(r"지난 시간 — 기계 상태를 마지막으로 쓴 때부터 .+")   # 둘째 시각 줄 — 벽시계로 바뀐다

GH = """#!/bin/sh
[ -z "${FAKE_GH_LOG:-}" ] || printf '%s\\n' "$*" >> "$FAKE_GH_LOG"
case "$1 $2" in
  "pr list") case " $* " in
               *" --head feature/e1 "*) cat "${FAKE_GH_E1:-/dev/null}" 2>/dev/null | grep . || echo '[]' ;;
               *) echo '[]' ;;
             esac ;;
  *) echo "fake gh: $*" >&2; exit 1 ;;
esac
"""
HC = """#!/bin/sh
[ -z "${FAKE_HC_LOG:-}" ] || printf '%s\\n' "$*" >> "$FAKE_HC_LOG"
cat "$FAKE_HC_JSON"
"""
SSH = """#!/bin/sh
c=""
for a in "$@"; do c="$a"; done
cd "$FAKE_REMOTES" && eval "exec git ${c#git-}"
"""


def block(eid, title, deps="없음", branch=None):
    return ("### %s — %s\n- 의도: %s\n- 범위:\n  - 한다: x\n  - 안 한다: y\n- 의존: %s\n- 브랜치: %s\n- 묶음: %s.md\n"
            "- 경로 예약: 없음\n\n" % (eid, title, title, deps, branch or "feature/" + eid.lower(), eid))


def roadmap_text(blocks, team=False):
    head = "---\ntype: roadmap\n%ssource_brief: docs/b.md\n---\n\n# 버릴 로드맵\n\n## 에픽\n\n" % ("layout: team\n" if team else "")
    return head + blocks + "## 결정 기록\n\n## 재분해 이력\n\n- 없음\n\n## 위험 번호표\n\n- K1 — 위험 — 숨은 가정: 버릴 가정 — 근거 없음\n"


def bundle(eid, roadmap, ids):
    return ("---\ntype: epic-bundle\nepic: %s\nroadmap: %s\nsource_brief: docs/b.md\nids: [%s]\n---\n\n# %s\n"
            % (eid, roadmap, ids, eid))


class SyncRepo(unittest.TestCase):
    """버릴 레포 하나를 클래스마다 한 번 세운다. 케이스가 바꾼 표지 · 기계 상태는 그 케이스가 되돌린다."""

    @classmethod
    def setUpClass(cls):
        cls.t = Path(os.path.realpath(tempfile.mkdtemp(prefix="sync-")))
        t = cls.t
        cls.bin, cls.bin_nohc = t / "bin", t / "bin-nohc"   # 둘째는 hc 가 없는 PATH
        for d, names in ((cls.bin, ("gh", "hc", "fakessh")), (cls.bin_nohc, ("gh",))):
            d.mkdir()
            for name in names:
                p = d / name
                p.write_text({"gh": GH, "hc": HC, "fakessh": SSH}[name], encoding="utf-8")
                p.chmod(0o755)
        cls.hc_json = t / "hc.json"
        cls.hc_json.write_text(json.dumps({"terminals": []}), encoding="utf-8")
        remote = t / "remotes" / "me" / "r.git"
        remote.parent.mkdir(parents=True)
        cls.env = {k: v for k, v in os.environ.items()
                   if k not in ("GIT_CONFIG_COUNT", "CLAUDE_CODE_SESSION_ID", "HC_TERMINAL_ID", "GH_REPO", "GH_HOST", "DEVBREW_SKIP_HOOKS",
                                "CLAUDE_PLUGIN_ROOT")}
        cls.env.update(PATH="%s:/usr/bin:/bin" % cls.bin, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1",
                       GIT_SSH_COMMAND=str(cls.bin / "fakessh"), GIT_SSH_VARIANT="simple", FAKE_REMOTES=str(t / "remotes"),
                       FAKE_HC_JSON=str(cls.hc_json), DEVBREW_SPEC_DISTILL_SESSION_ID=SID, PYTHONDONTWRITEBYTECODE="1",
                       GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid", GIT_COMMITTER_NAME="t",
                       GIT_COMMITTER_EMAIL="t@example.invalid")
        cls.git(t, "init", "-q", "--bare", "-b", "trunk", str(remote))
        cls.w = t / "w"
        cls.git(t, "clone", "-q", "git@github.com:me/r.git", str(cls.w))
        cls.git(cls.w, "symbolic-ref", "HEAD", "refs/heads/trunk")
        files = {
            "docs/b.md": (FX / "b.md").read_text(encoding="utf-8"), "docs/b.audit.md": (FX / "b.audit.md").read_text(encoding="utf-8"),
            RM: roadmap_text(block("E1", "가") + block("E2", "나", deps="E1") + block("E3", "다")),
            RD + "rm/E1.md": bundle("E1", RM, "C1"), RD + "rm/E2.md": bundle("E2", RM, "S1"),
            RD + "rm/E3.md": bundle("E3", RM, "OQ1, K1, «e2e-k»"),
            TM: roadmap_text(block("T1", "팀 일").replace("- 묶음: T1.md", "- 묶음: jobs/T1/sources.md"), team=True),
            RD + "tm/jobs/T1/sources.md": ("---\ntype: job-sources\njob: T1\nsource_brief: docs/b.md\n"
                                          "ids: [C1, S1, OQ1, K1, «e2e-k»]\n---\n\n# T1\n"),
            RD + "leader/CLAUDE.md": "# 리더\n\n" + ROLE_DOC + "\n",
        }
        cls.put(files)
        cls.git(cls.w, "add", "-A")
        cls.git(cls.w, "commit", "-qm", "base")
        cls.git(cls.w, "push", "-q", "origin", "trunk")
        cls.git(cls.w, "remote", "set-head", "origin", "--auto")
        # E3 — 기능 브랜치를 기본 브랜치에 머지해 단계를 「머지됨」 으로
        cls.git(cls.w, "switch", "-q", "-c", "feature/e3")
        cls.put({"src/e3.txt": "e3\n"})
        cls.git(cls.w, "add", "-A")
        cls.git(cls.w, "commit", "-qm", "e3")
        cls.git(cls.w, "push", "-q", "origin", "feature/e3")
        cls.git(cls.w, "switch", "-q", "trunk")
        cls.git(cls.w, "merge", "-q", "--no-ff", "feature/e3", "-m", "Merge pull request #3 from me/feature/e3")
        cls.git(cls.w, "push", "-q", "origin", "trunk")
        cls.git(cls.w, "fetch", "-q", "origin")

    @classmethod
    def tearDownClass(cls):
        shutil.rmtree(str(cls.t), ignore_errors=True)

    @classmethod
    def git(cls, cwd, *args):
        return subprocess.run(["git", *args], cwd=str(cwd), env=cls.env, capture_output=True, encoding="utf-8",
                              check=True).stdout

    @classmethod
    def put(cls, files):
        for rel, text in files.items():
            p = cls.w / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(text, encoding="utf-8")

    def setUp(self):
        self.addCleanup(self.forget)

    def forget(self):
        """케이스가 잡은 표지를 푼다 — 다음 케이스가 「처음」 을 다시 본다."""
        for road in (RM, TM):
            for sid in (SID, OTHER):
                self.ledger("release", "--roadmap", road, "--session", sid)

    def run_py(self, script, *args, env=None):
        p = subprocess.run([sys.executable, str(script), *args], cwd=str(self.w), env=env or self.env,
                           capture_output=True, encoding="utf-8")
        return p.returncode, p.stdout, p.stderr

    def ledger(self, *args):
        rc, out, err = self.run_py(SCRIPTS / "conductor_ledger.py", *args)
        return rc, out + err

    def sync(self, *args, env=None, script=SYNC):
        rc, out, err = self.run_py(script, "--roadmap", RM, *args, env=env)
        return rc, out, err

    def machine(self, road=RM):
        return cs.load(cs.machine_path(self.w / ".claude" / "spec-distill", road), road)


def heads(out):
    """구간 줄의 이름(「<이름> — 」 앞) 차례 — 들여 쓴 원문 줄은 빼고."""
    names = []
    for line in out.splitlines():
        if line.startswith(" ") or " — " not in line:
            continue
        names.append(line.split(" — ", 1)[0])
    return names


def without_time(out):
    return "\n".join(l for l in out.splitlines() if not (TIME_LINE.fullmatch(l) or ELAPSED_LINE.fullmatch(l)))


class Segments(SyncRepo):
    def test_segments_in_order(self):
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        got = [h for h in heads(out) if h in SEGMENTS]
        self.assertEqual(got, list(SEGMENTS), out)
        self.assertIn("\n규모 — ", out)
        self.assertIn("\n끝나지 않은 일:", out)
        last = out.rstrip("\n").split("\n")[-1]
        self.assertTrue(last.startswith("맞추기 — ") and last.endswith(" 기준"), last)
        self.assertTrue(TIME_LINE.fullmatch(last), last)
        self.assertFalse([l for l in out.splitlines() if " — 이상:" in l], out)   # 깨끗한 상태 — 거짓 이상이 없다
        for line in ("상태 브랜치 — 기다리는 질문 0", "PR 캐시 — 달라진 것 없음", "거두기 — 거둘 것 없음",
                     "주인 모를 worktree — 없음", "판 차이 — 없음",
                     "앞 세션의 질문 창 — 없음", "자리 글 — 없음"):
            self.assertIn(line, out.splitlines(), line)


class Repeat(SyncRepo):
    def test_first_only_segments(self):
        self.sync()
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n표지 — 이 세션이 쥐고 있다\n", out)
        for name in FIRST_ONLY:
            self.assertNotIn(name, heads(out), out)
        self.assertEqual([h for h in heads(out) if h in SEGMENTS], [h for h in SEGMENTS if h not in FIRST_ONLY])

    def test_same_state_same_output(self):   # AC11
        self.sync()
        second, third = self.sync()[1], self.sync()[1]
        self.assertTrue(TIME_LINE.fullmatch(second.rstrip("\n").split("\n")[-1]), second)
        self.assertEqual(without_time(second), without_time(third))

    def mdir(self):
        return cs.machine_dir(self.w / ".claude" / "spec-distill", RM)

    def test_note_segment_and_elapsed(self):   # AC15 — 자리 글 구간은 차례 뒤 · 끝 묶음 앞
        self.assertEqual(self.sync()[0], 0)   # SID 가 표지를 쥔다
        src = self.t / "note-in.md"
        src.write_text(NOTE_BODY, encoding="utf-8")
        note = self.mdir() / NOTE.NOTE_FILE
        self.addCleanup(lambda: note.unlink() if note.exists() else None)
        rc, out, err = self.run_py(SCRIPTS / "conductor_note.py", "write", "--roadmap", RM, "--from", str(src))
        self.assertEqual(rc, 0, out + err)
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        lines = out.splitlines()
        at = [i for i, l in enumerate(lines) if l.startswith("자리 글 — ")]
        self.assertEqual(len(at), 1, out)
        at = at[0]
        self.assertRegex(lines[at], r"^자리 글 — [0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2} [+-][0-9]{4} · 세션 %s — "
                                    r"원천과 견줄 주장이다$" % re.escape(SID[:8]))
        self.assertEqual(lines[at + 1:at + 3], ["    ## 지금 자리", "    - E1 — 걸음 3 · 계획 담당자를 보낸다"])
        self.assertIn("    ## 들고 있는 것", lines[at:])
        elapsed = [i for i, l in enumerate(lines) if l.startswith("지난 시간 — ")]
        self.assertEqual(len(elapsed), 1, out)
        self.assertTrue(ELAPSED_LINE.fullmatch(lines[elapsed[0]]), lines[elapsed[0]])
        scale = next(i for i, l in enumerate(lines) if l.startswith("규모 — "))
        self.assertLess(elapsed[0], at)
        self.assertLess(at, scale)

    def test_elapsed_is_read_before_the_first_write(self):   # AC15 — 자기 첫 쓰기를 하기 전에 읽은 값
        self.assertEqual(self.sync()[0], 0)   # SID 가 표지를 잡아 둔다
        mdir = self.mdir()
        names = sorted(e.name for e in mdir.iterdir() if e.is_file() and not e.is_symlink() and not e.name.startswith("."))
        self.assertIn(cs.MARKER, names)
        self.assertIn(cs.machine_path(self.w / ".claude" / "spec-distill", RM).name, names)
        then = time.time() - 2 * 3600
        for name in names:
            os.utime(str(mdir / name), (then, then))
        self.assertEqual(self.ledger("release", "--roadmap", RM, "--session", SID)[0], 0)   # 표지를 지운다 — 기계 상태 시각은 남는다
        machine = cs.machine_path(self.w / ".claude" / "spec-distill", RM)
        self.assertLess(machine.stat().st_mtime, then + 60)
        self.assertFalse((mdir / cs.MARKER).exists())
        rc, out, err = self.sync()   # 이 실행이 표지를 잡고 캐시를 쓴다
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n표지 — 새로 잡았다\n", out)
        self.assertIn("지난 시간 — 기계 상태를 마지막으로 쓴 때부터 2시간 0분" + RESUME_TAIL, out.splitlines())
        self.assertGreater(machine.stat().st_mtime, then + 3600)   # 이 실행이 기계 상태를 썼다 — 끝에서 쟀다면 0분이다

    def test_long_rest_shows_doc_without_anomaly(self):   # 설계 §7 · AC20
        self.sync()
        fresh = self.sync()[1]
        then = time.time() - 2 * 3600 - 5
        for e in self.mdir().iterdir():
            if e.is_file() and not e.is_symlink():
                os.utime(str(e), (then, then))
        rc, rested, err = self.sync()
        self.assertEqual((rc, err), (0, ""), rested)
        said = [[l for l in out.splitlines() if l.startswith("지난 시간 — ")] for out in (fresh, rested)]
        self.assertEqual([l.count(RESUME_TAIL) for ls in said for l in ls], [0, 1], said)
        self.assertEqual(rested.count("이상:"), fresh.count("이상:"))


class Stops(SyncRepo):
    def marker(self, road=RM):
        return cs.machine_dir(self.w / ".claude" / "spec-distill", road) / cs.MARKER

    def test_stop_other_session_holds(self):   # AC10
        self.assertEqual(self.ledger("claim", "--roadmap", RM, "--session", OTHER)[0], 0)
        rc, out, err = self.sync()
        self.assertEqual(rc, 5, out + err)
        self.assertIn("\n멈춤 — 표지: 다른 세션(%s)" % OTHER, out)
        self.assertNotIn("기본 브랜치", heads(out))   # 뒤 구간은 돌지 않는다
        self.assertFalse(TIME_LINE.search(out), out)
        rc, out, err = self.sync("--takeover")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n표지 — 넘겨받았다(이전 주인 %s)\n" % OTHER, out)
        self.assertIn("기본 브랜치", heads(out))   # 양성 짝 — 멈추지 않으면 그 줄이 있다
        for name in FIRST_ONLY:
            self.assertIn(name, heads(out), out)

    def test_stop_default_branch_differs(self):   # 리뷰 I3 — 기본 브랜치 구간이 멈추면 잡은 표지를 풀고 repo_defaults 의 코드로 끝난다
        remote = self.t / "remotes" / "me" / "r.git"
        self.git(remote, "symbolic-ref", "HEAD", "refs/heads/feature/e3")   # 원격 HEAD 만 로컬 기본 브랜치(trunk)와 다르게
        self.addCleanup(self.git, remote, "symbolic-ref", "HEAD", "refs/heads/trunk")
        want, _o, _e = self.run_py(SCRIPTS / "repo_defaults.py", "default-branch", "--check-remote")
        self.assertEqual(want, 5)
        rc, out, err = self.sync()
        self.assertEqual(rc, want, out + err)
        self.assertIn("\n멈춤 — 기본 브랜치: ", out)
        self.assertNotIn("PR 캐시", heads(out))   # 뒤 구간은 돌지 않는다
        got, text = self.ledger("claim", "--roadmap", RM, "--session", OTHER)   # 풀렸으면 다른 세션이 새로 잡는다
        self.assertEqual(got, 0, text)
        self.assertIn("acquired", text)

    def test_stop_no_session(self):   # AC12
        env = {k: v for k, v in self.env.items() if k not in ("DEVBREW_SPEC_DISTILL_SESSION_ID", "CLAUDE_CODE_SESSION_ID")}
        self.assertFalse(self.marker().exists())
        rc, out, err = self.sync(env=env)
        self.assertEqual(rc, 3, out + err)
        self.assertIn("작업 목록", heads(out))
        self.assertIn("\n멈춤 — 표지: 세션 번호를 얻지 못했다", out)
        skill = (PLUGIN / "skills" / "epic-conductor" / "SKILL.md").read_text(encoding="utf-8")
        step3 = skill.split("\n### 3. ", 1)[1].split("\n### ", 1)[0]   # 종료 코드 표가 든 절
        said = re.findall(r"`(멈춤 — 표지: 세션 번호[^`]*)`", step3)
        self.assertEqual(len(said), 1, step3)
        stop = [l for l in out.splitlines() if l.startswith("멈춤 — ")]
        self.assertEqual(len(stop), 1, out)
        self.assertTrue(stop[0].startswith(said[0]), (stop[0], said[0]))   # SKILL 이 읽는 글자로 시작한다
        self.assertNotIn("session_id", out + err)   # 해결자의 영어 줄은 이 명령의 꼴이 아니다
        self.assertFalse(self.marker().exists())   # 표지 파일이 생기지 않았다
        self.assertEqual(self.sync()[0], 0)
        self.assertTrue(self.marker().exists())   # 양성 짝 — 세션 번호가 있으면 표지가 생긴다

    def asking_row(self, via):
        """SID 가 표지를 쥔 채 E1 의 질문 줄 하나를 건다 — 맞추기를 먼저 돌려 상태 브랜치를 만든다."""
        self.assertEqual(self.sync()[0], 0)
        rc, _o, err = self.run_py(SCRIPTS / "conductor_status.py", "waiting", "add", "--roadmap", RM, "--session", SID,
                                  "--epic", "E1", "--kind", "spec 승인", "--via", via)
        self.assertEqual(rc, 0, err)
        for sid in (OTHER, SID):   # 표지를 쥔 쪽이 지운다 — 쥐지 않은 쪽은 5 로 아무것도 하지 않는다
            self.addCleanup(self.run_py, SCRIPTS / "conductor_status.py", "waiting", "clear", "--roadmap", RM,
                            "--session", sid, "--epic", "E1")
        self.assertEqual([(r["세션"], r["건 길"]) for r in self.machine()[cs.ASKING]], [(SID, via)])   # 양성 짝 — 줄이 걸렸다

    def assert_lowered(self, out):
        lines = out.splitlines()
        head = "앞 세션의 질문 창 — 이상: 내렸다 1 — 자리 글의 「열어 둔 질문」 을 보고 다시 묻는다"
        self.assertIn(head, lines)
        at = lines.index(head)
        self.assertTrue(lines[at + 1].startswith("    - E1 · spec 승인 · ") and lines[at + 1].endswith(" · 세션 " + SID[:8]),
                        out)
        self.assertEqual(lines[at + 2], "    [spec-distill] 내린 줄 1")
        self.assertEqual(self.machine()[cs.ASKING], [])
        self.assertIn("상태 브랜치 — 기다리는 질문 0", lines)

    def test_window_rows_lowered_after_new_claim(self):   # AC17 — 새로 잡기
        self.asking_row(cs.ASK_WINDOW)
        self.assertEqual(self.ledger("release", "--roadmap", RM, "--session", SID)[0], 0)
        rc, out, err = self.sync("--session", OTHER)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n표지 — 새로 잡았다\n", out)
        self.assert_lowered(out)

    def test_window_rows_lowered_after_takeover(self):   # AC17 — 넘겨받기
        self.asking_row(cs.ASK_WINDOW)
        rc, out, err = self.sync("--session", OTHER, "--takeover")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n표지 — 넘겨받았다(이전 주인 %s)\n" % SID, out)
        self.assert_lowered(out)

    def test_turn_end_rows_stay(self):   # 짝 — 턴 끝 줄은 넘겨받아도 남는다
        self.asking_row(cs.ASK_VIA[1])
        rc, out, err = self.sync("--session", OTHER, "--takeover")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n표지 — 넘겨받았다(이전 주인 %s)\n" % SID, out)
        self.assertIn("앞 세션의 질문 창 — 없음", out.splitlines())
        self.assertEqual([(r["세션"], r["건 길"]) for r in self.machine()[cs.ASKING]], [(SID, cs.ASK_VIA[1])])
        self.assertIn("상태 브랜치 — 이상: 기다리는 질문 1", out.splitlines())

    def keep_machine(self):
        path = cs.machine_path(self.w / ".claude" / "spec-distill", RM)
        before = path.read_text(encoding="utf-8") if path.exists() else None
        self.addCleanup(lambda: path.write_text(before, encoding="utf-8") if before is not None else path.unlink())
        return path, before

    def test_stop_unreadable_state(self):
        self.sync()
        self.forget()
        path, _before = self.keep_machine()
        path.write_text("깨진 기계 상태\n", encoding="utf-8")
        rc, out, err = self.sync()
        self.assertEqual(rc, 3, out + err)
        self.assertIn("\n멈춤 — 표지: ", out)
        self.assertTrue(any(l.startswith("    [spec-distill] ") for l in out.splitlines()), out)   # 원문을 들여 낸다
        self.assertNotIn("기본 브랜치", heads(out))

    def test_stop_old_pr_rows_carries_reset(self):   # 옛 판의 PR 캐시 줄 — 원문에 --reset 명령이 실린다
        self.sync()
        self.forget()
        path, before = self.keep_machine()
        self.assertIn("\n## PR\n", before)
        path.write_text(before.replace("\n## PR\n", "\n## PR\n\n- feature/e1 · #1 · 열림 · 2026-10-18 10:00\n", 1), encoding="utf-8")
        rc, out, err = self.sync()
        self.assertEqual(rc, 3, out + err)
        self.assertIn("\n멈춤 — 표지: ", out)
        self.assertTrue(any(l.startswith("    ") and "--reset" in l for l in out.splitlines()), out)


class MarkerNotice(SyncRepo):
    def test_claim_notice_is_not_swallowed(self):   # 리뷰 I2 — 원장이 claim 에서 한 번 내는 알림을 표지 구간이 원문으로 낸다
        self.sync()
        self.forget()
        path = cs.machine_path(self.w / ".claude" / "spec-distill", RM)
        before = path.read_text(encoding="utf-8")
        self.addCleanup(path.write_text, before, encoding="utf-8")
        path.write_text(before.rstrip("\n") + "\n\n## 레포 설정\n\n- test_command · bash -c \"exit 0\"\n", encoding="utf-8")
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        lines = out.splitlines()
        self.assertIn("표지 — 이상: 새로 잡았다 · 알림이 있다", lines)   # 새로 잡음 판정은 그대로 · 알림이 있다
        at = lines.index("표지 — 이상: 새로 잡았다 · 알림이 있다")
        self.assertEqual(lines[at + 1], "    [spec-distill] " + cs.OLD_REPO_SETTINGS_DROPPED)   # 원장 알림 원문 그대로
        self.assertEqual(lines[at + 2], "    acquired")
        self.assertIn("기본 브랜치", heads(out))   # 멈추지 않는다
        self.assertNotIn("## 레포 설정", path.read_text(encoding="utf-8"))
        rc, out, err = self.sync()   # 양성 짝 — 알림이 없는 claim 은 한 줄
        self.assertIn("\n표지 — 이 세션이 쥐고 있다\n", out)
        self.assertNotIn("표지 — 이상", out)


class PrCache(SyncRepo):
    def test_cache_change_is_shown(self):   # 고침 알림 — 캐시가 바뀐 줄을 낸다, 다음 번은 달라진 것 없음
        e1 = self.t / "gh-e1.json"
        e1.write_text(json.dumps([{"number": 5, "state": "OPEN", "headRefName": "feature/e1", "headRefOid": "a" * 40,
                                   "isCrossRepository": False, "baseRefName": "trunk", "mergeCommit": None}]), encoding="utf-8")
        self.addCleanup(e1.unlink)
        env = dict(self.env, FAKE_GH_E1=str(e1))
        rc, out, err = self.sync(env=env)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\nPR 캐시 — 이상: 고쳤다 — feature/e1 #5 없음 → 열림\n", out)
        self.assertIn("\n    PR 캐시: 브랜치 ", out)   # pr-refresh 원문을 들여 낸다
        rc, out, err = self.sync(env=env)
        self.assertIn("\nPR 캐시 — 달라진 것 없음\n", out)
        rc, out, err = self.sync()   # 그 PR 이 목록에서 사라지면 다시 고침
        self.assertIn("\nPR 캐시 — 이상: 고쳤다 — feature/e1 #5 열림 → 없음\n", out)
        # 머지 앞 리뷰 지적 3 — squash 머지: 머지됨은 캐시로만 판정된다. 같은 실행이 캐시를 고치면 끝 묶음은 고친 캐시로 센다
        self.git(self.w, "switch", "-q", "-c", "feature/e1")
        self.put({"src/e1.txt": "e1\n"})
        self.git(self.w, "add", "-A")
        self.git(self.w, "commit", "-qm", "e1")
        self.git(self.w, "push", "-q", "origin", "feature/e1")
        tip = self.git(self.w, "rev-parse", "HEAD").strip()
        self.git(self.w, "switch", "-q", "trunk")
        self.put({"src/e1.txt": "e1\n"})
        self.git(self.w, "add", "-A")
        self.git(self.w, "commit", "-qm", "가 (#6)")
        self.git(self.w, "push", "-q", "origin", "trunk")
        squash = self.git(self.w, "rev-parse", "HEAD").strip()
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        self.assertEqual([l for l in out.splitlines() if l.startswith("- E1 ")], ["- E1 가 — 설계 중 → 걸음 3 다음 일 고르기와 보내기 · "
                         + str(PLUGIN / "references" / "conducting-step-3.md")], out)   # 캐시가 머지를 모르는 동안
        e1.write_text(json.dumps([{"number": 6, "state": "MERGED", "headRefName": "feature/e1", "headRefOid": tip,
                                   "isCrossRepository": False, "baseRefName": "trunk", "mergeCommit": {"oid": squash}}]),
                      encoding="utf-8")
        rc, out, err = self.sync(env=env)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\nPR 캐시 — 이상: 고쳤다 — feature/e1 #6 없음 → 머지됨\n", out)
        self.assertIn("\n작업 목록 — 에픽 3 · 끝나지 않은 일 2\n", out)   # 구간 줄은 캐시를 고치기 전 계산 그대로
        self.assertFalse([l for l in out.splitlines() if l.startswith("- E1 ")], out)   # 끝 묶음은 고친 캐시로 — E1 은 끝났다
        scale = next(l for l in out.splitlines() if l.startswith("규모 — "))
        self.assertTrue(scale.startswith("규모 — 남은 에픽 1(E2) · "), scale)
        self.assertIn(" · agent 약 9 · ", scale)
        self.assertEqual([l for l in out.splitlines() if l.startswith("- E2 ")],
                         ["- E2 나 — 준비 → 걸음 3 다음 일 고르기와 보내기 · "
                          + str(PLUGIN / "references" / "conducting-step-3.md")], out)


class PrCacheFacts(SyncRepo):
    """머지 앞 리뷰 고침 2 — 다시 셀지는 단계 계산이 읽는 PR 캐시 칸(상태 · headRefOid · 교차 레포 · baseRefName ·
    mergeCommit)으로 판정한다. 상태 칸이 그대로여도 다른 칸이 바뀐 갱신은 끝 묶음을 고친 캐시로 다시 센다."""

    SPEC, PLAN = "docs/superpowers/specs/e1-design.md", "docs/superpowers/plans/e1-plan.md"

    def stage_e1_impl_done(self):
        """feature/e1 — 설계문서 · 계획 · 구현 대조 절이 있어 단계가 「구현 끝」. 끝 커밋을 낸다."""
        if self.git(self.w, "branch", "--list", "feature/e1").strip():   # 앞 케이스가 세운 브랜치를 쓴다
            return self.git(self.w, "rev-parse", "feature/e1").strip()
        self.git(self.w, "switch", "-q", "-c", "feature/e1")
        table = "## 번호 대조\n\n| 번호 | 반영/기각 | 자리 |\n|---|---|---|\n| C1 | 반영 | §1 |\n"
        self.put({self.SPEC: "---\nsource_intent: %s\n---\n\n# E1\n\n%s\n## 구현 대조 — %s\n\n- 됨\n"
                  % (RD + "rm/E1.md", table, self.PLAN),
                  self.PLAN: "# 계획\n\n**Spec:** %s\n" % self.SPEC, "src/e1.txt": "e1\n"})
        self.git(self.w, "add", "-A")
        self.git(self.w, "commit", "-qm", "e1")
        self.git(self.w, "push", "-q", "origin", "feature/e1")
        tip = self.git(self.w, "rev-parse", "HEAD").strip()
        self.git(self.w, "switch", "-q", "trunk")
        return tip

    def gh_e1(self, number, state, tip, base, merge=None):
        p = self.t / "gh-e1.json"
        p.write_text(json.dumps([{"number": number, "state": state, "headRefName": "feature/e1", "headRefOid": tip,
                                  "isCrossRepository": False, "baseRefName": base,
                                  "mergeCommit": {"oid": merge} if merge else None}]), encoding="utf-8")
        self.addCleanup(p.unlink, missing_ok=True)
        return dict(self.env, FAKE_GH_E1=str(p))

    def e1_line(self, out):
        return [l for l in out.splitlines() if l.startswith("- E1 ")]

    def test_base_only_change_recounts_the_tail(self):   # 지적 1 — 같은 열린 PR 의 바탕만 바뀌어도 끝 묶음은 고친 캐시로 센다
        tip = self.stage_e1_impl_done()
        rc, out, err = self.sync(env=self.gh_e1(5, "OPEN", tip, "feature/other"))
        self.assertEqual(rc, 0, out + err)
        self.assertTrue(self.e1_line(out)[0].startswith("- E1 가 — 구현 끝 → 걸음 4 "), out)   # 바탕이 기본 브랜치가 아니면 PR 로 세지 않는다
        rc, out, err = self.sync(env=self.gh_e1(5, "OPEN", tip, "trunk"))   # 바탕만 바뀜 — 상태 칸은 열림 그대로
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\nPR 캐시 — 달라진 것 없음\n", out)   # 보이는 줄은 그대로
        self.assertTrue(self.e1_line(out)[0].startswith("- E1 가 — PR → 걸음 5 "), out)

    def test_merge_commit_fill_recounts_the_tail(self):   # 지적 2 — 머지됨 줄의 mergeCommit 이 채워진 실행의 끝 묶음은 머지로 센다
        tip = self.stage_e1_impl_done()
        self.put({"src/e1.txt": "e1\n"})
        self.git(self.w, "add", "-A")
        self.git(self.w, "commit", "-qm", "가 (#6)")
        self.git(self.w, "push", "-q", "origin", "trunk")
        squash = self.git(self.w, "rev-parse", "HEAD").strip()
        rc, out, err = self.sync(env=self.gh_e1(6, "MERGED", tip, "trunk"))   # mergeCommit 을 아직 모르는 캐시
        self.assertEqual(rc, 0, out + err)
        self.assertEqual(len(self.e1_line(out)), 1, out)   # 머지됨으로 세지 않았다
        rc, out, err = self.sync(env=self.gh_e1(6, "MERGED", tip, "trunk", merge=squash))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\nPR 캐시 — 달라진 것 없음\n", out)
        self.assertEqual(self.e1_line(out), [], out)   # 끝 묶음은 고친 캐시로 — E1 은 끝났다

    def test_run_columns_do_not_reach_the_tail(self):   # 지휘 기록 2026-11-27 — 견줄 때 빼는 칸은 끝 묶음에 닿지 않는다
        tip = self.stage_e1_impl_done()
        env = self.gh_e1(5, "OPEN", tip, "trunk")
        self.assertEqual(self.sync(env=env)[0], 0)   # SID 가 표지를 쥐고 기계 상태가 있다
        path = cs.machine_path(self.w / ".claude" / "spec-distill", RM)
        data = cs.load(path, RM)
        tails = []
        for when, who in (("2026-11-27 10:00", SID), ("2026-11-28 23:59", OTHER)):   # PR_RUN_COLUMNS 의 두 칸만 다르다
            data["PR"] = [{"브랜치": "feature/e1", "번호": "#5", "상태": "열림", "확인한 때": when, "headRefOid": tip,
                           "교차 레포": "아니오", "baseRefName": "trunk", "mergeCommit": "-", "쓴 세션": who},
                          cs.no_pr_row("feature/e2", when, who)]   # 열린 PR 줄 하나 · 「PR 0개」 줄 하나 — 앞 케이스가 남긴 캐시와 상관없이
            path.write_text(cs.render_machine(RM, data), encoding="utf-8")
            rc, out, err = self.sync(env=env)
            self.assertEqual(rc, 0, out + err)
            self.assertIn("\nPR 캐시 — 달라진 것 없음\n", out)
            lines = out.splitlines()
            start = next(i for i, l in enumerate(lines) if l.startswith("규모 — "))
            tails.append([l for l in lines[start:] if not TIME_LINE.fullmatch(l)])
        self.assertTrue([l for l in tails[0] if l.startswith("- E1 ")], tails[0])
        self.assertEqual(tails[0], tails[1])


class Closing(unittest.TestCase):   # 레포를 세우지 않는다 — 끝 묶음 함수만 부른다
    def closing(self, **kw):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf):
            SY.closing(RM, None, [], None, None, None, **kw)
        return buf.getvalue().splitlines()

    def test_recount_failure_says_why(self):   # 미룸 — 캐시를 고친 뒤 다시 센 작업 목록이 실패하면
        lines = self.closing(recount=(3, "검사 불가 — 시간 초과(x, 60초)"))
        at = lines.index("끝나지 않은 일: 셀 수 없음 — 다시 센 작업 목록을 읽지 못했다(종료 코드 3)")
        self.assertEqual(lines[at + 1], "    검사 불가 — 시간 초과(x, 60초)")
        self.assertNotIn("끝나지 않은 일: 셀 수 없음 — 작업 목록을 읽지 못했다", lines)
        self.assertIn("끝나지 않은 일: 셀 수 없음 — 작업 목록을 읽지 못했다", self.closing())   # 짝 — 다시 세지 않았으면 옛 줄


class PrFactsColumns(unittest.TestCase):
    """머지 앞 리뷰 고침 3 — 다시 셀지의 견줄 칸은 열거하지 않는다. 캐시 줄의 칸 전부에서 매 실행 바뀌는 칸
    (확인한 때 · 쓴 세션)만 빼고 견준다 — 단계 계산이 나중에 다른 칸을 읽어도 다시 세기가 새지 않는다."""

    ROW = {"브랜치": "feature/e1", "번호": "#5", "상태": "열림", "확인한 때": "2026-11-27 10:00",
           "headRefOid": "abc", "교차 레포": "아니오", "baseRefName": "trunk", "mergeCommit": "-", "쓴 세션": "s1"}

    def facts(self, **change):
        row = dict(self.ROW, **change)
        with unittest.mock.patch.object(SY.L, "load", return_value={"PR": [row]}):
            return SY.pr_facts(Path("."), "rm")

    def test_per_run_columns_alone_do_not_recount(self):   # ① 매 실행 바뀌는 칸만 다른 실행
        self.assertEqual(self.facts(), self.facts(**{"확인한 때": "2026-11-27 11:30", "쓴 세션": "s2"}))

    def test_unlisted_column_change_recounts(self):   # ② 지금 목록에 없는 칸이 하나 더 있고 그 값만 바뀐다
        self.assertNotEqual(self.facts(새칸="a"), self.facts(새칸="b"))


class StatusView(SyncRepo):
    def test_status_line_outside_benign_is_shown(self):   # Review Focus 2
        self.sync()
        rc, _o, err = self.run_py(SCRIPTS / "conductor_status.py", "waiting", "add", "--roadmap", RM, "--session", SID,
                                  "--epic", "E1", "--kind", "spec 승인", "--via", cs.ASK_VIA[1])
        self.assertEqual(rc, 0, err)
        self.addCleanup(self.run_py, SCRIPTS / "conductor_status.py", "waiting", "clear", "--roadmap", RM, "--session", SID,
                        "--epic", "E1")
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n상태 브랜치 — 이상: 기다리는 질문 1\n", out)
        shown = [l for l in out.splitlines() if l.startswith("    - 이 로드맵 · E1 · spec 승인 · ")]   # 현황 화면의 그 질문 줄 그대로
        self.assertEqual(len(shown), 1, out)
        self.assertTrue(shown[0].endswith("부터"), shown[0])

    def test_old_status_with_a_letters_section_is_rewritten_once(self):   # AC18 — 옛 판이 쓴 현황판
        self.assertEqual(self.sync()[0], 0)
        code = ("import sys; sys.path.insert(0, %r); import conductor_branch as CB; "
                "team = CB.team_of(%r, %r); new = CB.read(%r, CB.seen_tip(%r, team.name)[0], team.status); "
                "old = new.replace('## 작업\\n- 없음\\n\\n', '## 작업\\n- 없음\\n\\n## 편지\\n- 받은 글 0\\n\\n'); assert old != new; "
                "CB.write(%r, %r, %r, lambda base: {team.status: old}, '옛 현황판')") % (
                    str(SCRIPTS), str(self.w), RM, str(self.w), str(self.w), str(self.w), RM, SID)
        rc, out, err = self.run_py("-c", code)
        self.assertEqual(rc, 0, out + err)
        note = "앞의 STATUS 를 읽지 못해 새로 쓴다"
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        self.assertIn(note, out)
        rc, view, err = self.run_py(SCRIPTS / "conductor_status.py", "show", "--roadmap", RM)
        self.assertEqual(rc, 0, view + err)
        self.assertNotIn("## 편지", view)
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn(note, out)

    def test_unknown_view_lines_are_kept(self):   # 목록에 없는 줄을 버리는 갈래가 없다 — 어느 자리의 모르는 줄도 이상
        import conductor_status as CS
        import conductor_sync as SY
        sections = dict((name, [CS.NONE_LINE]) for name in CS.STATUS_SECTIONS)
        sections[CS.STATUS_SECTIONS[-1]] = ["0줄"]
        head = CS.render_status(CS.Status("r", RM, "2026-11-25 09:00 +0900", "0123abcd", "session-", sections)).split("\n")
        tail = ["다른 로드맵과 닿는 것 (계산 09:00)", "- 닿는 것 없음", "사용자를 기다리는 질문 (오래된 순)", "- 없음"]
        self.assertEqual(SY.read_view(head + tail), (0, 0, [], []))   # 양성 짝 — 아는 꼴만이면 이상이 없다
        for at in range(len(tail) + 1):
            lines = head + tail[:at] + ["처음 보는 줄 %d" % at] + tail[at:]
            self.assertIn("처음 보는 줄 %d" % at, SY.read_view(lines)[2], at)
        got = SY.read_view(head + tail[:2] + ["- 예약 겹침: a — b"] + tail[2:])
        self.assertEqual((got[1], got[2]), (1, []))   # 정보 줄은 개수로 센다
        rules = head[:-2] + ["- 3줄", ""]
        self.assertEqual(SY.read_view(rules + tail)[2], ["## 안 올린 규칙 고침: 3줄"])   # STATUS 안의 0 이 아닌 고침

    def test_missing_view_lines_are_anomaly(self):   # 비거나 빠진 현황 화면은 이상 없음이 아니다
        import conductor_status as CS
        import conductor_sync as SY
        sections = dict((name, [CS.NONE_LINE]) for name in CS.STATUS_SECTIONS)
        sections[CS.STATUS_SECTIONS[-1]] = ["0줄"]
        head = CS.render_status(CS.Status("r", RM, "2026-11-25 09:00 +0900", "0123abcd", "session-", sections)).split("\n")
        tail = ["다른 로드맵과 닿는 것 (계산 09:00)", "- 닿는 것 없음", "사용자를 기다리는 질문 (오래된 순)", "- 없음"]
        self.assertEqual(SY.read_view(head + tail)[3], [])   # 양성 짝
        self.assertEqual(len(SY.read_view([])[3]), 3)   # 빈 출력 — STATUS · 닿는 것 · 기다리는 질문 줄이 다 빠졌다
        for i in range(len(tail)):
            if tail[i].startswith("- "):
                continue
            got = SY.read_view(head + tail[:i] + tail[i + 1:])
            self.assertEqual(len(got[3]), 1, (tail[i], got))
        self.assertIn("STATUS", SY.read_view(tail)[3])   # STATUS 가 빠졌다


class OtherRoadmap(SyncRepo):   # 다른 로드맵의 상태 브랜치를 바꾼다 — 이 클래스의 레포에만 남는다
    def test_other_roadmap_waiting_shows_full_raw(self):   # 이상이면 구간 원문을 정보 줄 밖은 다 들여 낸다
        self.assertEqual(self.sync("--roadmap", TM)[0], 0)
        rc, _o, err = self.run_py(SCRIPTS / "conductor_status.py", "waiting", "add", "--roadmap", TM, "--session", SID,
                                  "--epic", "T1", "--kind", "spec 승인", "--via", cs.ASK_VIA[1])
        self.assertEqual(rc, 0, err)
        self.assertEqual(self.run_py(SCRIPTS / "conductor_status.py", "sync", "--roadmap", TM, "--session", SID)[0], 0)
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        lines = out.splitlines()
        self.assertIn("상태 브랜치 — 이상: 기다리는 질문 1", lines)
        at = lines.index("상태 브랜치 — 이상: 기다리는 질문 1")
        raw = []
        for l in lines[at + 1:]:
            if not l.startswith("    ") and l:
                break
            raw.append(l[4:])
        self.assertTrue(raw[0].startswith("[spec-distill] ") and "conductor/rm(" in raw[0], raw)   # ensure 원문부터
        for want in ("# STATUS — 버릴 로드맵", "## 에픽", "- E1 가 · 준비 · 의존 완료 · 브랜치 없음", WAITING_HEAD_TEXT):
            self.assertIn(want, raw, want)
        self.assertTrue([l for l in raw if l.startswith("다른 로드맵과 닿는 것 (계산 ")], raw)
        self.assertTrue([l for l in raw if l.startswith("- tm · T1 · spec 승인 · ") and "부터" in l], raw)


class InfoLines(SyncRepo):   # 두 로드맵이 같은 경로를 예약한다 — 기본 브랜치를 바꾸므로 이 클래스의 레포에만 남는다
    def test_anomaly_raw_keeps_info_lines_as_count(self):   # 설계 §2 · AC11 — 이상 원문에서도 정보 줄은 개수와 다시 볼 명령으로
        reserve = "- 경로 예약: 없음\n"
        rm, tm = (self.w / RM).read_text(encoding="utf-8"), (self.w / TM).read_text(encoding="utf-8")
        self.assertIn(reserve, rm)
        self.put({RM: rm.replace(reserve, "- 경로 예약: src/shared/\n", 1), TM: tm.replace(reserve, "- 경로 예약: src/shared/\n", 1)})
        self.git(self.w, "commit", "-qam", "reserve")
        self.git(self.w, "push", "-q", "origin", "trunk")
        self.assertEqual(self.sync("--roadmap", TM)[0], 0)
        self.assertEqual(self.sync()[0], 0)
        rc, view, err = self.run_py(SCRIPTS / "conductor_status.py", "show", "--roadmap", RM)
        info = [l for l in view.splitlines() if l.startswith("- 예약 겹침: ")]
        self.assertTrue(info, view)   # 양성 짝 — 현황 화면에는 정보 줄이 있다
        rc, _o, err = self.run_py(SCRIPTS / "conductor_status.py", "waiting", "add", "--roadmap", RM, "--session", SID,
                                  "--epic", "E1", "--kind", "spec 승인", "--via", cs.ASK_VIA[1])
        self.assertEqual(rc, 0, err)
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        lines = out.splitlines()
        self.assertIn("상태 브랜치 — 이상: 기다리는 질문 1", lines)
        self.assertTrue([l for l in lines if l.startswith("    - 이 로드맵 · E1 · spec 승인 · ") and l.endswith("부터")], out)
        self.assertTrue([l for l in lines if l.startswith("    다른 로드맵과 닿는 것 (계산 ")], out)   # 정보 줄 밖은 원문 그대로
        self.assertFalse([l for l in lines if "- 예약 겹침: " in l], out)   # 정보 줄은 원문에 싣지 않는다
        self.assertIn("다른 로드맵과 닿는 것 %d개 — 다시 보기: %s" % (len(info), 'python3 "%s"/scripts/conductor_status.py show '
                                                                          "--roadmap %s" % (PLUGIN, RM)), lines)


class StateBranchOff(SyncRepo):   # 레포 설정 state_branch: 끔 — 기본 브랜치를 바꾸므로 이 클래스의 레포에만 남는다
    def test_off_is_one_line(self):   # 리뷰 I3 — 꺼 둔 레포는 거짓 이상 없이 한 줄, 같은 상태에서 같은 출력
        import conductor_branch as CB
        self.put({".devbrew.md": "---\nstate_branch: 끔\n---\n"})
        self.git(self.w, "add", "-A")
        self.git(self.w, "commit", "-qm", "off")
        self.git(self.w, "push", "-q", "origin", "trunk")
        rc, first, err = self.sync()
        self.assertEqual(rc, 0, first + err)
        lines = first.splitlines()
        self.assertIn("상태 브랜치 — 꺼져 있다", lines)
        self.assertFalse([l for l in lines if " — 이상:" in l], first)
        self.assertNotIn(CB.OFF_NOTE, first.replace("상태 브랜치 — 꺼져 있다", ""))   # 세 명령의 꺼짐 줄은 원문으로 내지 않는다
        self.assertTrue([l for l in lines if l.startswith("다른 로드맵과 닿는 것 0개 — 다시 보기: ")], first)
        second, third = self.sync()[1], self.sync()[1]
        self.assertIn("상태 브랜치 — 꺼져 있다", second.splitlines())
        self.assertEqual(without_time(second), without_time(third))   # AC11 — 꺼짐 원문의 시계가 출력에 실리지 않는다

    def test_off_view_reads_only_known_forms(self):   # 꺼짐 꼴 밖의 줄은 그대로 이상 — 아는 꼴 하나를 넓혔을 뿐이다
        import conductor_branch as CB
        import conductor_sync as SY
        said = [SY.PREFIX + CB.OFF_NOTE]
        view = [CB.OFF_NOTE, "", "다른 로드맵과 닿는 것 (계산 09:00)", "- 닿는 것 없음"]
        self.assertEqual(SY._off_view([said, said], view), (0, [], [], []))   # 양성 짝
        self.assertIsNone(SY._off_view([said, said + ["다른 줄"]], view))   # 꺼짐 줄 하나가 아니면 꺼진 꼴이 아니다
        self.assertIsNone(SY._off_view([said, said], ["STATUS 머리"] + view[1:]))
        self.assertEqual(SY._off_view([said, said], view + ["처음 보는 줄"])[1], ["처음 보는 줄"])
        self.assertEqual(SY._off_view([said, said], view[:2])[2], ["다른 로드맵과 닿는 것"])   # 닿는 것 절이 빠지면 빠진 줄
        got = SY._off_view([said, said], view[:3] + ["- 예약 겹침: a — b"])
        self.assertEqual((got[0], got[1], got[3]), (1, [], [3]))   # 정보 줄은 세고 그 자리를 낸다


class SettingWarnings(SyncRepo):   # 기본 브랜치의 레포 설정을 바꾸므로 이 클래스의 레포에만 남는다
    def test_setting_warning_is_shown_once_in_the_tasks_segment(self):   # 34-RC2
        self.put({".devbrew.md": "---\nparallel_default: 영개\n---\n"})
        self.git(self.w, "add", "-A")
        self.git(self.w, "commit", "-qm", "settings")
        self.git(self.w, "push", "-q", "origin", "trunk")
        self.git(self.w, "push", "-q", "origin", "trunk:refs/heads/feature/e1")
        e1 = self.t / "gh-warn.json"
        e1.write_text(json.dumps([{"number": 5, "state": "OPEN", "headRefName": "feature/e1", "headRefOid": "a" * 40,
                                   "isCrossRepository": False, "baseRefName": "trunk", "mergeCommit": None}]), encoding="utf-8")
        rc, out, err = self.sync(env=dict(self.env, FAKE_GH_E1=str(e1)))   # PR 캐시가 바뀌어 작업 목록을 한 번 더 센다
        self.assertEqual(rc, 0, out + err)
        lines = out.splitlines()
        self.assertTrue(any(l.startswith("PR 캐시 — 이상: 고쳤다") for l in lines), out)
        hits = [i for i, l in enumerate(lines) if "영개" in l]
        self.assertEqual(len(hits), 1, out)
        head = next(l for l in reversed(lines[:hits[0]]) if not l.startswith(" "))
        self.assertTrue(head.startswith("작업 목록 — ") and "에픽 3" in head, out)   # 센 수도 그대로 보인다


class OldLetters(SyncRepo):   # 옛 편지 파일이 상태 브랜치에 남는다 — 이 클래스의 레포에만 남는다
    def test_letter_files_left_on_the_state_branch_are_no_anomaly(self):   # AC4
        self.assertEqual(self.sync("--roadmap", TM)[0], 0)
        self.assertEqual(self.sync()[0], 0)
        code = ("import sys; sys.path.insert(0, %r); import conductor_branch as CB; "
                "team = CB.team_of(%r, %r); "
                "CB.write(%r, %r, %r, lambda base: {team.inbox + '/tm/2026-11-19-01.md': "
                "'---\\ntype: conductor-letter\\nfrom: %s\\nto: tm\\nkind: 예고\\nsent_at: 2026-11-19 02:40 +0900\\n---\\n본문\\n', "
                "team.path('received.md'): '- 아무 줄\\n'}, '옛 편지')") % (str(SCRIPTS), str(self.w), RM, str(self.w), RM, SID, RM)
        rc, out, err = self.run_py("-c", code)
        self.assertEqual(rc, 0, out + err)
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        self.assertIn("상태 브랜치 — 기다리는 질문 0", out.splitlines())
        self.assertFalse([l for l in out.splitlines() if " — 이상:" in l], out)


class RemoteRows(SyncRepo):   # E3 계획 2 AC10 — 경로 칸이 `<서버>:<경로>` 인 줄이 있는 기계 상태
    FAR = "srv1:/home/u/r/wt/e1"

    def test_views_and_sync_read_remote_rows(self):
        cp0 = self.run_py(SCRIPTS / "control_plane.py", "show", RM, "E1")
        rs0 = self.run_py(SCRIPTS / "roadmap_status.py", RM)
        self.assertEqual(self.ledger("claim", "--roadmap", RM, "--session", SID)[0], 0)
        for sec, cells, where in (("자원", "worktree · %s · E1 · 계획 · t" % self.FAR, "경로=" + self.FAR),
                                  ("살아 있는 agent", "plan-e1 · E1 · 계획 · %s · t" % self.FAR, "이름=plan-e1")):
            self.assertEqual(self.ledger("add", "--roadmap", RM, "--session", SID, "--section", sec, "--cells", cells)[0], 0)
            self.addCleanup(self.ledger, "drop", "--roadmap", RM, "--session", SID, "--section", sec, "--where", where)
        self.ledger("release", "--roadmap", RM, "--session", SID)   # 다음 맞추기가 표지를 새로 잡아 주인 모를 worktree 구간을 돈다
        # hc 가 없는 PATH — hc 가 있으면 세션 담당자 구간이 hc ls 와 견줘 이 줄을 「견줄 줄」 이상으로 낸다(Workers 가 잰다)
        rc, out, err = self.sync(env=dict(self.env, PATH="%s:/usr/bin:/bin" % self.bin_nohc))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("주인 모를 worktree — 없음", out.splitlines())
        self.assertNotIn("Traceback", out + err)
        self.assertIn("세션 담당자 — hc 없음 — 표의 줄 1 은 하니스 agent 목록과 견줄 줄", out.splitlines())   # 맞추기 자신이 원격 줄을 읽었다
        self.assertFalse([l for l in out.splitlines() if " — 이상:" in l], out)
        m = self.machine()   # 맞추기를 지난 뒤에도 두 줄이 그대로 읽힌다 — roadmap_status 의 read_machine 과 같은 파서
        self.assertEqual([r["경로"] for r in m["자원"]], [self.FAR])
        self.assertEqual([r["worktree"] for r in m["살아 있는 agent"]], [self.FAR])
        rc, out, err = self.run_py(SCRIPTS / "control_plane.py", "show", RM, "E1")
        self.assertEqual(rc, cp0[0], out + err)
        self.assertIn(self.FAR, out)
        self.assertNotIn("Traceback", out + err)
        rc, out, err = self.run_py(SCRIPTS / "roadmap_status.py", RM)
        self.assertEqual(rc, rs0[0], out + err)
        self.assertNotIn("Traceback", out + err)
        for why in ("기계 상태를 읽지 못했다", "PR 캐시를 읽지 못했다"):   # 원격 줄이 든 기계 상태를 읽었다
            self.assertNotIn(why, out + err)
            self.assertNotIn(why, rs0[1] + rs0[2])


class Reclaim(SyncRepo):
    """세션의 첫 맞추기가 끊겨 남은 자리를 거둔다(AC9 · AC10 · AC11 의 임시 폴더). 케이스마다 다른 번호의 자리를 쓰고, 자기 줄만 본다."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        done = subprocess.Popen(["/usr/bin/true"])
        done.wait()
        cls.dead = str(done.pid)
        cls.env.update(PATH="%s:/usr/bin:/bin:/usr/sbin:/sbin" % cls.bin, LC_ALL="en_US.UTF-8")   # 거두기는 lsof 도 본다

    def as_leader(self, *args, pid=None):
        """표지를 쥔 앞 세션의 장부 명령 — (표준 출력, 표준 오류). 끝나면 표지를 풀어 다음 맞추기가 「처음」 이다."""
        env = dict(self.env, CLAUDE_PID=pid or self.dead, CLAUDE_CODE_SESSION_ID=SID)
        self.assertEqual(self.ledger("claim", "--roadmap", RM, "--session", SID)[0], 0)
        rc, out, err = self.run_py(SCRIPTS / "conductor_ledger.py", args[0], "--roadmap", RM, "--session", SID, *args[1:], env=env)
        self.assertEqual(rc, 0, out + err)
        self.ledger("release", "--roadmap", RM, "--session", SID)
        return out, err

    def worktree(self, num, *how):
        wt = self.w / ".claude" / "worktrees" / ("agent-" + num)
        self.git(self.w, "worktree", "add", "-q", *(how or ("-b", "worktree-agent-" + num)), str(wt))
        return wt

    def add(self, section, cells, *extra, pid=None):
        return self.as_leader("add", "--section", section, "--cells", cells, *extra, pid=pid)

    def tmp(self, name, epic="E1"):
        folder = Path(self.as_leader("resource-dir", "--kind", "tmp", "--name", name, *(("--epic", epic) if epic else ()))[0].strip())
        (folder / "자료.txt").write_text("x", encoding="utf-8")
        return folder

    def owner(self, name):
        """git 설정에 적힌 주인 기록 — 없으면 빈 것."""
        p = subprocess.run(["git", "config", "--local", "--get-regexp", r"^devbrew\.worktree\.%s\." % re.escape(name)], cwd=str(self.w),
                           env=self.env, capture_output=True, encoding="utf-8")
        return {k.rsplit(".", 1)[-1]: v for k, _sep, v in (ln.partition(" ") for ln in p.stdout.splitlines())}

    def paths(self):
        return [r["경로"] for r in self.machine()["자원"]]

    def start(self, *args, **kw):
        """첫 맞추기 — (구간 줄, 그 원문 줄들). 다른 구간과 종료 코드는 그대로다."""
        rc, out, err = self.sync(*args, **kw)
        self.assertEqual((rc, err), (0, ""), out)
        self.assertEqual([h for h in heads(out) if h in SEGMENTS], list(SEGMENTS), out)
        self.assertTrue(TIME_LINE.fullmatch(out.rstrip("\n").split("\n")[-1]), out)
        self.forget()
        lines = out.splitlines()
        at = next(i for i, ln in enumerate(lines) if ln.startswith("거두기 — "))
        end = next(i for i in range(at + 1, len(lines)) if not lines[i].startswith("    "))
        return lines[at], [ln[4:] for ln in lines[at + 1:end]]

    def test_start_reclaims_and_drops_rows(self):   # AC9 · AC10
        wt, tmp = self.worktree("a1"), self.tmp("a1")
        self.add("살아 있는 agent", "a1 · E1 · qg 리뷰 · - · t", "--tmp", str(tmp))
        self.assertEqual(self.owner("agent-a1")["pid"], self.dead)
        self.assertLessEqual({str(wt), str(tmp)}, set(self.paths()))
        head, said = self.start()
        self.assertTrue(head.startswith("거두기 — 이상: "), head)
        self.assertIn("지움 — %s" % wt, said)
        self.assertIn("지움 — 임시 폴더 %s" % tmp, said)
        self.assertEqual((wt.exists(), tmp.exists(), self.owner("agent-a1")), (False, False, {}))
        self.assertFalse({str(wt), str(tmp)} & set(self.paths()))

    def test_start_adopts_late_worktree(self):   # 등록할 때는 워크트리가 아직 없었다
        self.add("살아 있는 agent", "b1 · E1 · qg 리뷰 · - · t")
        self.assertEqual(self.owner("agent-b1"), {})
        wt = self.worktree("b1")
        self.assertNotIn(str(wt), self.paths())
        _head, said = self.start()
        self.assertEqual(self.paths().count(str(wt)), 1)
        owner = self.owner("agent-b1")
        self.assertEqual((owner["epic"], owner["purpose"], owner.get("pid"), owner.get("tmp")), ("rm/E1", "qg 리뷰", None, None))
        self.assertTrue(wt.exists() and any(ln.startswith("남김") and "주인 기록이 없다" in ln and str(wt) in ln for ln in said), said)

    def test_late_worktree_is_judged_from_the_next_start(self):   # AC11 — 기록이 없던 자리는 장부에 줄이 있어도 그 시작에서 지우지 않는다
        """늦게 적은 기록에는 번호가 없다 — 다음 시작은 agent 잠금의 번호로 만든 세션을 가린다. 죽었으면 거두고 살아 있으면 남긴다."""
        seats = {}
        for num, pid in (("f1", self.dead), ("f2", str(os.getpid()))):
            self.add("살아 있는 agent", "%s · E1 · qg 리뷰 · - · t" % num)
            seats[num] = self.worktree(num)
            self.git(self.w, "worktree", "lock", "--reason", "claude agent agent-%s (pid %s start x)" % (num, pid), str(seats[num]))
        both = {str(wt) for wt in seats.values()}
        _head, said = self.start("--session", SID)
        self.assertEqual((seats["f1"].exists(), seats["f2"].exists()), (True, True), said)
        self.assertEqual({p for p in both if any(ln.startswith("남김") and "주인 기록이 없다" in ln and p in ln for ln in said)}, both, said)
        self.assertLessEqual(both, set(self.paths()))
        self.assertEqual([self.owner("agent-" + num).get("purpose") for num in seats], ["qg 리뷰"] * 2)
        _head, said = self.start("--session", OTHER)
        self.assertEqual((seats["f1"].exists(), seats["f2"].exists()), (False, True), said)
        self.assertEqual((both & set(self.paths()), self.owner("agent-f1")), ({str(seats["f2"])}, {}))

    def test_start_does_not_adopt_what_it_removed(self):
        """거둔 자리에 살아 있는 agent 줄만 남아 있어도 자원 줄이나 주인 기록을 다시 적지 않는다."""
        wt = self.worktree("a7")
        self.add("살아 있는 agent", "a7 · E1 · qg 리뷰 · - · t")
        self.as_leader("drop", "--section", "자원", "--where", "경로=%s" % wt)
        _head, said = self.start()
        self.assertIn("지움 — %s" % wt, said)
        self.assertEqual((wt.exists(), str(wt) in self.paths(), self.owner("agent-a7")), (False, False, {}))
        self.assertIn("a7", [r["이름"] for r in self.machine()["살아 있는 agent"]])

    def test_start_lists_epicless_tmp(self):   # AC11
        loose, own = self.tmp("c1", epic=None), self.tmp("c2")
        _head, said = self.start()
        self.assertIn("남김 — 에픽이 적히지 않은 임시 폴더: %s" % loose, said)
        self.assertNotIn(str(own), "\n".join(said))
        self.assertTrue((loose / "자료.txt").exists() and (own / "자료.txt").exists())
        self.assertLessEqual({str(loose), str(own)}, set(self.paths()))

    def test_rows_outside_known_places_stay(self):
        for cells in ("worktree · /x/e3 · E3 · 설계 · t", "worktree · srv:/x · E1 · 계획 · t", "tmp · /x/t · E1 · - · t"):
            self.add("자원", cells)
        self.start()
        self.assertLessEqual({"/x/e3", "srv:/x", "/x/t"}, set(self.paths()))

    def test_only_the_first_sync_reclaims(self):
        wt = self.worktree("d1")
        self.add("살아 있는 agent", "d1 · E1 · qg 리뷰 · - · t")
        self.assertEqual(self.ledger("claim", "--roadmap", RM, "--session", SID)[0], 0)
        rc, out, err = self.sync()
        self.assertEqual((rc, wt.exists()), (0, True), out + err)
        self.assertNotIn("거두기", out)
        self.forget()
        self.start()
        self.assertFalse(wt.exists())

    def broken_copy(self, end, **constants):
        """`reclaim.py` 의 명령줄만 end 로 바꾼 플러그인 사본 — 다른 스크립트가 불러 쓰는 함수는 그대로다."""
        copy = Path(tempfile.mkdtemp(dir=str(self.t))) / "plugin"
        shutil.copytree(str(PLUGIN), str(copy), symlinks=False, ignore=shutil.ignore_patterns("tests", "__pycache__"))
        self.addCleanup(shutil.rmtree, str(copy.parent), True)
        path = copy / "scripts" / "reclaim.py"
        text, last = path.read_text(encoding="utf-8"), "    sys.exit(main())\n"
        self.assertEqual(text.count(last), 1)
        text = text.replace(last, "    %s\n" % end)
        for name, value in constants.items():
            text, n = re.subn(r"(?m)^%s = [\d.]+" % name, "%s = %r" % (name, value), text)
            self.assertEqual(n, 1, name)
        path.write_text(text, encoding="utf-8")
        return copy / "scripts" / "conductor_sync.py"

    def test_reclaim_failure_does_not_stop_sync(self):   # AC9
        wt = self.worktree("e1")
        self.add("살아 있는 agent", "e1 · E1 · qg 리뷰 · - · t")
        head, said = self.start(script=self.broken_copy("print('거두지 않았다 — 까닭', file=sys.stderr); sys.exit(4)"))
        self.assertTrue(head.startswith("거두기 — 이상: ") and "종료 코드 4" in head, head)
        self.assertIn("거두지 않았다 — 까닭", said)
        self.assertTrue(wt.exists())
        fail = self.t / "hc-fail"
        fail.mkdir()
        (fail / "hc").write_text("#!/bin/sh\nexit 1\n", encoding="utf-8")
        (fail / "hc").chmod(0o755)
        _head, said = self.start(env=dict(self.env, PATH="%s:%s" % (fail, self.env["PATH"])))
        self.assertTrue(wt.exists() and any(ln.startswith("남김") and "세션을 확인하지 못했다" in ln and str(wt) in ln for ln in said), said)
        self.start()   # 양성 짝 — 읽을 수 있으면 거둔다
        self.assertFalse(wt.exists())

    def test_slow_reclaim_is_cut_off(self):
        """스스로 정한 시간을 넘겨도 끝나지 않으면 끊고 이어 간다 — 한 줄이다. 그때까지 낸 줄은 보이고, 그 뒤는 모른다고 한다."""
        head, said = self.start(script=self.broken_copy(
            "print('지움 — /x/가', flush=True); import time; time.sleep(600)", BUDGET_S=1.0, REMOVE_S=0.5, COMMAND_S=0.1))
        self.assertTrue(head.startswith("거두기 — 이상: ") and "모른다" in head and "못했다" not in head, head)
        self.assertNotIn("종료 코드", head)   # 끊은 것에는 종료 코드가 없다
        self.assertIn("지움 — /x/가", said)
        self.assertEqual(len([ln for ln in said if "1.8초 안에 끝나지 않아" in ln]), 1, said)

    def test_headline_says_no_more_than_is_known(self):
        """아무 줄도 없이 끝났거나 도중에 죽었으면 거둔 것이 있는지 모른다."""
        for end in ("sys.exit(0)", "os.kill(os.getpid(), 9)", "print('지움 — /x/가'); sys.exit(4)"):
            with self.subTest(end=end):
                head, _said = self.start(script=self.broken_copy(end))
                self.assertTrue(head.startswith("거두기 — 이상: ") and "모른다" in head, head)

    def test_unreadable_ledger_after_reclaim_does_not_stop_sync(self):
        """거두는 사이에 장부가 읽히지 않게 됐다 — 자원 줄을 맞추지 못한 까닭 한 줄이고, 장부는 그대로다."""
        path = cs.machine_path(self.w / ".claude" / "spec-distill", RM)
        self.as_leader("claim")   # 장부가 있게 한다
        self.assertTrue(path.is_file(), path)
        good, bad = path.read_bytes(), b"\xff\xfe not a ledger"
        self.addCleanup(path.write_bytes, good)
        head, said = self.start(script=self.broken_copy("print('거둘 것 없음'); open(%r, 'wb').write(%r); sys.exit(0)" % (str(path), bad)))
        self.assertTrue(head.startswith("거두기 — 이상: 거둘 것 없음"), head)
        self.assertEqual(len([ln for ln in said if "자원 줄을 맞추지 못했다" in ln]), 1, said)
        self.assertEqual(path.read_bytes(), bad)



class Steps(SyncRepo):
    def test_unmapped_stage_line(self):   # Review Focus 4
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        lines = out.splitlines()
        e2 = [l for l in lines if l.startswith("- E2 ")]
        self.assertEqual(len(e2), 1, out)
        self.assertIn(" — 대기", e2[0])
        self.assertTrue(e2[0].endswith("→ 걸음 없음 — 차례 표에 이 단계가 없다"), e2[0])
        e1 = [l for l in lines if l.startswith("- E1 ")]
        self.assertEqual(len(e1), 1, out)
        self.assertIn(" — 준비 → 걸음 3 다음 일 고르기와 보내기 · ", e1[0])
        self.assertTrue(e1[0].endswith(str(PLUGIN / "references" / "conducting-step-3.md")), e1[0])

    def test_merged_epic_rows_bring_step6(self):   # Review Focus 4 — 머지된 에픽의 줄이 남은 동안 걸음 6
        self.assertEqual(self.ledger("claim", "--roadmap", RM, "--session", SID)[0], 0)
        for kind, path in (("tmp", "/x/e3-tmp"), ("report", "/x/qg-e3"), ("relay", "/x/relay-e3")):   # 걸음 6 이 치우지 않는 자원(§2)
            self.assertEqual(self.ledger("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                                         "--cells", "%s · %s · E3 · 보관 · t" % (kind, path))[0], 0)
            self.addCleanup(self.ledger, "drop", "--roadmap", RM, "--session", SID, "--section", "자원", "--where", "경로=" + path)
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("머지 뒤 일이 남은 에픽", out)   # 보관 · 임시 · 옮김 자원 줄만 남은 에픽은 뜨지 않는다
        self.assertFalse([l for l in out.splitlines() if l.startswith("- E3 ")], out)
        self.assertEqual(self.ledger("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                                     "--cells", "worktree · /x/e3 · E3 · 설계 · t")[0], 0)
        self.addCleanup(self.ledger, "drop", "--roadmap", RM, "--session", SID, "--section", "자원", "--where", "경로=/x/e3")
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        lines = out.splitlines()
        self.assertIn("머지 뒤 일이 남은 에픽:", lines)
        left, after = lines.index("끝나지 않은 일:"), lines.index("머지 뒤 일이 남은 에픽:")
        self.assertFalse([l for l in lines[left:after] if l.startswith("- E3 ")], out)   # 끝나지 않은 일 밑에 없다
        e3 = [l for l in lines[after:] if l.startswith("- E3 ")]
        self.assertEqual(len(e3), 1, out)
        self.assertIn(" → 걸음 6 머지 뒤 · ", e3[0])
        self.assertIn(str(PLUGIN / "references" / "conducting-step-6.md"), e3[0])
        self.assertTrue(e3[0].endswith(" · 남은 줄: 작업 0 · worktree 자원 1 · 살아 있는 agent 0"), e3[0])   # 세는 줄만 — 보관 · 임시 셋은 빠진다
        self.assertEqual(without_time(out), without_time(self.sync()[1]))   # AC11 — 줄이 남은 같은 상태
        self.assertEqual(self.ledger("drop", "--roadmap", RM, "--session", SID, "--section", "자원",
                                     "--where", "경로=/x/e3")[0], 0)
        rc, out, err = self.sync()
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("머지 뒤 일이 남은 에픽", out)
        self.assertFalse([l for l in out.splitlines() if l.startswith("- E3 ")], out)
        cases = (("작업", "구현 · e3-impl · E3 · 끝남 · 리더 · t", "이름=e3-impl", None),   # 끝 낱말 작업 줄은 세지 않는다
                 ("작업", "구현 · e3-impl · E3 · 구현 · 리더 · t", "이름=e3-impl", "작업 1 · worktree 자원 0 · 살아 있는 agent 0"),
                 ("살아 있는 agent", "e3-agent · E3 · 구현 · /wt/e3 · t", "이름=e3-agent", "작업 0 · worktree 자원 0 · 살아 있는 agent 1"))
        for sec, cells, where, tail in cases:
            self.assertEqual(self.ledger("add", "--roadmap", RM, "--session", SID, "--section", sec, "--cells", cells)[0], 0)
            self.addCleanup(self.ledger, "drop", "--roadmap", RM, "--session", SID, "--section", sec, "--where", where)
            rc, out, err = self.sync()
            self.assertEqual(rc, 0, out + err)
            e3 = [l for l in out.splitlines() if l.startswith("- E3 ")]
            self.assertEqual(len(e3), 0 if tail is None else 1, (cells, out))
            if tail is not None:
                self.assertTrue(e3[0].endswith(" · 남은 줄: " + tail), e3[0])
            self.assertEqual(self.ledger("drop", "--roadmap", RM, "--session", SID, "--section", sec, "--where", where)[0], 0)

    def partial_tail(self, reason, tip="abcdef12", pr=None):
        """일부 머지 블록 하나(첫 브랜치 머지 · 둘째 브랜치 끝 tip)를 PR 캐시와 함께 덧씌우고, 끝 묶음이 그 일에 낼 걸음 꼬리."""
        b = {"id": "E4", "title": "라", "kind": "bundle", "stage": "일부 머지 1/2", "reason": reason,
             "task_status": "in_progress", "deps": [], "warnings": [], "notes": [],
             "branch_states": [{"branch": "feature/e4a", "tip": None, "merged": "머지 커밋 #4"},
                               {"branch": "feature/e4b", "tip": tip, "merged": None}]}
        report = {"roadmap": RM, "blocks": [b], "exit": 0}
        machine = cs.empty()
        if pr:
            machine["PR"].append({"브랜치": "feature/e4b", "번호": "#7", "상태": pr, "확인한 때": "2026-11-26 10:00",
                                  "headRefOid": "a" * 40, "교차 레포": "아니오", "baseRefName": "trunk", "mergeCommit": "-",
                                  "쓴 세션": SID})
        CP.overlay([(RM, report)], lambda _p: (machine, None), True, default_short="trunk")
        lines, err, rc = CP.tasks_output([(RM, report)])
        self.assertEqual(rc, 0, err)
        items = SY.work_items(report, lines)
        self.assertEqual([it[0] for it in items], ["E4 라 — 일부 머지 1/2"], lines)
        return SY.step_tail(TOC.load(PLUGIN), items[0][1])

    def test_partial_merge_steps_by_the_active_branch(self):   # 머지 앞 리뷰 지적 1 — 일부 머지는 지금 브랜치의 단계로 걸음을 고른다
        guide = lambda n: str(PLUGIN / "references" / ("conducting-step-%d.md" % n))
        tail = self.partial_tail("feature/e4b — 구현 중 · Spec: 트레일러 커밋 있음: docs/p2.md")
        self.assertTrue(tail.startswith(" → 걸음 4 돌아오기 · ") and tail.endswith(guide(4)), tail)
        tail = self.partial_tail("feature/e4b — 계획 · 계획 있음")
        self.assertTrue(tail.startswith(" → 걸음 4 ") and tail.endswith(guide(4)), tail)
        tail = self.partial_tail("feature/e4b — 구현 끝 · 구현 대조 절 있음: docs/p2.md", pr="열림")   # 열린 PR → 걸음 5
        self.assertTrue(tail.startswith(" → 걸음 5 머지 전 확인 · ") and tail.endswith(guide(5)), tail)
        tail = self.partial_tail("feature/e4b — 구현 끝 · 구현 대조 절 있음: docs/p2.md", pr="닫힘")   # 열리지 않은 PR → 구현 끝 그대로
        self.assertTrue(tail.startswith(" → 걸음 4 ") and tail.endswith(guide(4)), tail)
        tail = self.partial_tail("feature/e4b — 설계 중 · 브랜치 있음 · spec 없음")
        self.assertTrue(tail.startswith(" → 걸음 3 ") and tail.endswith(guide(3)), tail)
        tail = self.partial_tail("다음 브랜치 없음: feature/e4b", tip=None)   # 양성 짝 — 다음 브랜치가 없으면 표의 「일부 머지」 행
        self.assertTrue(tail.startswith(" → 걸음 3 다음 일 고르기와 보내기 · ") and tail.endswith(guide(3)), tail)
        tail = self.partial_tail("지금 feature/e4b — 계획 · 계획 있음")   # 지금 브랜치가 있는데 이유 꼴을 못 읽으면 걸음 3 이 아니다
        self.assertEqual(tail, " → 걸음 없음 — 차례 표에 이 단계가 없다")

    def test_toc_broken_does_not_stop(self):   # Review Focus 1
        copy = self.t / "plugin-copy"
        shutil.copytree(str(PLUGIN), str(copy), symlinks=False, ignore=shutil.ignore_patterns("tests", "__pycache__"))
        self.addCleanup(shutil.rmtree, str(copy), True)
        toc = copy / "references" / "conducting.md"
        text = toc.read_text(encoding="utf-8")
        row = next(l for l in text.split("\n") if l.startswith("| 4 "))
        toc.write_text(text.replace(row + "\n", "", 1), encoding="utf-8")
        rc, out, err = self.sync(script=copy / "scripts" / "conductor_sync.py")
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n차례 — 이상: 표를 읽지 못했다 — 걸음 4 행의 첫 칸이 ", out)   # 차례 파서의 사유 그대로
        self.assertEqual([h for h in heads(out) if h in SEGMENTS], list(SEGMENTS), out)
        self.assertTrue(TIME_LINE.fullmatch(out.rstrip("\n").split("\n")[-1]), out)
        work = [l for l in out.splitlines() if l.startswith("- E")]
        self.assertTrue(work and not [l for l in work if "→ 걸음" in l], out)   # 일마다의 걸음 칸 없이
        rc, out, err = self.sync()
        self.assertNotIn("차례 —", out)   # 양성 짝 — 표가 맞으면 차례 줄이 없다


class Workers(SyncRepo):
    def put_rows(self, *cells_list):
        """SID 로 표지를 잡고 「살아 있는 agent」 줄을 둔다 — 케이스 끝에 SID 로 지운다."""
        self.assertEqual(self.ledger("claim", "--roadmap", RM, "--session", SID)[0], 0)
        for cells in cells_list:
            self.assertEqual(self.ledger("add", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                                         "--cells", cells)[0], 0)
            self.addCleanup(self.ledger, "drop", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                            "--where", "이름=" + cells.split(" · ")[0])

    def put_terms(self, terms):
        self.hc_json.write_text(json.dumps({"hidden_finished": 0, "terminals": terms}), encoding="utf-8")
        self.addCleanup(self.hc_json.write_text, json.dumps({"terminals": []}), encoding="utf-8")

    def test_session_workers(self):
        self.put_rows("plan-e1 · E1 · 계획 · /wt/e1 · t", "sub-x · E1 · 구현 · /wt/x · t", "done-w · E1 · 구현 · /wt/d · t")
        terms = [{"address": "t9b", "name": "plan-e1", "parent": ME, "state": "live", "status": "working"},
                 {"address": "t9c", "name": "stray", "parent": ME, "state": "live", "status": "idle"},
                 {"address": "t8z", "name": "sub-x", "parent": "t1a", "state": "live", "status": "working"},
                 {"address": "t9d", "name": "done-w", "parent": ME, "state": "finished", "status": None,
                  "exit_code": 0},   # 머지 앞 리뷰 지적 2 — 끝난 내 자식은 살아 있는 자식이 아니다
                 {"address": "t9e", "name": "gone-x", "parent": ME, "state": "finished", "status": None, "exit_code": 1},
                 {"address": ME, "name": "leader", "state": "live", "status": "working"}]
        self.put_terms(terms)
        log = self.t / "hc.log"
        env = dict(self.env, HC_TERMINAL_ID=ME, FAKE_HC_LOG=str(log))
        rc, out, err = self.sync(env=env)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n세션 담당자 — 이상: 표 3 · 내 자식 2 · 어긋남 4\n", out)
        self.assertIn("\n    다른 터미널의 리더가 띄운 담당자 — 이 세션은 지시하거나 닫지 못한다: sub-x · E1 · 구현 · 부모 t1a\n", out)
        self.assertIn("\n    지울 줄(터미널 끝남): done-w · E1 · 구현 · 결과: 에픽 보고 폴더 없음\n", out)   # 터미널이 끝난 담당자의 표 줄
        self.assertNotIn("견줄 줄", out)   # 목록에 이름이 있는 줄은 견줄 줄이 아니다
        self.assertIn("\n    표에 없는 끝난 내 자식: t9e gone-x\n", out)   # 걸음 1 지시서 — 보고 닫거나 표에 올린다
        self.assertIn("\n    표에 없는 내 자식: t9c stray idle\n", out)
        self.assertNotIn("plan-e1", out)
        self.assertEqual(log.read_text(encoding="utf-8").split("\n")[0], "ls --json --all")
        self.assertEqual(sorted(r["이름"] for r in self.machine()["살아 있는 agent"]), ["done-w", "plan-e1", "sub-x"])   # 표의 줄은 그대로
        nohc = dict(env, PATH="%s:/usr/bin:/bin" % self.bin_nohc)
        rc, out, err = self.sync(env=nohc)
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n세션 담당자 — hc 없음 — 표의 줄 3 은 하니스 agent 목록과 견줄 줄\n", out)

    def test_hc_without_terminal_address(self):   # 머지 앞 리뷰(PR #367) 막는 지적 — hc 는 있고 HC_TERMINAL_ID 만 빈 환경에서도 hc ls 와 견준다(AC19)
        self.put_rows("sub-x · E1 · 구현 · /wt/x · t", "sub-a · E1 · 구현 · /wt/a · t")
        self.put_terms([{"address": "t8z", "name": "sub-x", "parent": "t1a", "state": "live", "status": "working"},
                        {"address": "t8y", "name": "parentless", "state": "live", "status": "idle"},
                        {"address": "t8w", "name": "empty-parent", "parent": "", "state": "live", "status": "idle"}])
        log = self.t / "hc.log"
        rc, out, err = self.sync(env=dict(self.env, FAKE_HC_LOG=str(log)))   # self.env 에는 HC_TERMINAL_ID 가 없다
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("hc 없음", out)
        self.assertEqual(log.read_text(encoding="utf-8").split("\n")[0], "ls --json --all")
        self.assertIn("\n세션 담당자 — 이상: 표 2 · 내 자식 0 · 어긋남 2\n", out)
        self.assertIn("\n    다른 터미널의 리더가 띄운 담당자 — 이 세션은 지시하거나 닫지 못한다: sub-x · E1 · 구현 · 부모 t1a\n", out)
        self.assertIn("\n    견줄 줄: sub-a · E1 · 구현 · 결과: 에픽 보고 폴더 없음\n", out)
        self.assertNotIn("표에 없는 내 자식", out)   # 주소가 없으면 부모가 빈 터미널도 내 자식이 아니다

    def test_finished_worker_shows_report_files(self):   # 설계 §3.7 — 결과 파일이 있는지 보인다
        self.put_rows("done-w · E1 · 구현 · /wt/d · t")
        self.put_terms([{"address": "t9d", "name": "done-w", "parent": ME, "state": "finished", "status": None}])
        rc, out, err = self.run_py(SCRIPTS / "conductor_ledger.py", "resource-dir", "--roadmap", RM, "--kind", "report",
                                   "--name", "E1")
        self.assertEqual(rc, 0, out + err)
        rep = Path(out.strip().splitlines()[-1])
        self.addCleanup(shutil.rmtree, str(rep), True)
        for name in ("plan-e1.md", "done-w.md"):
            (rep / name).write_text("보고\n", encoding="utf-8")
        (rep / "old").mkdir()   # 바로 아래 일반 파일만 센다 — 폴더와 링크는 세지 않는다
        (rep / "link.md").symlink_to(rep / "done-w.md")
        rc, out, err = self.sync(env=dict(self.env, HC_TERMINAL_ID=ME))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n    지울 줄(터미널 끝남): done-w · E1 · 구현 · 결과: 에픽 보고 폴더의 파일 2개"
                      "(같은 에픽의 앞 담당자 보고 포함 — 이 담당자 것인지는 이름으로 본다)\n", out)

    def test_absent_name_is_compare_row(self):   # 설계 §3.6 — 하니스 하위 agent 줄은 이 대화의 목록과 견줄 줄
        self.put_rows("sub-a · E1 · 구현 · /wt/a · t")
        self.put_terms([{"address": ME, "name": "leader", "state": "live", "status": "working"}])
        rc, out, err = self.sync(env=dict(self.env, HC_TERMINAL_ID=ME))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n세션 담당자 — 이상: 표 1 · 내 자식 0 · 어긋남 1\n    견줄 줄: sub-a · E1 · 구현 · 결과: 에픽 보고 폴더 없음\n",
                      out)   # 머지 앞 리뷰(PR #367) 지적 3 — 설계 AC19 의 「결과 파일이 있는지 보인다」 를 이 줄에도

    def test_my_finished_does_not_hide_other_live(self):   # 좁은 재리뷰 1(PR #367) 막는 지적 둘 — 내 끝난 터미널이 같은 이름의 남의 산 터미널을 가리지 않는다(AC19)
        self.put_rows("plan-e1 · E1 · 계획 · /wt/e1 · t")
        self.put_terms([{"address": "t9b", "name": "plan-e1", "parent": ME, "state": "finished", "status": None},
                        {"address": "t7y", "name": "plan-e1", "parent": "t7x", "state": "live", "status": "working"}])
        rc, out, err = self.sync(env=dict(self.env, HC_TERMINAL_ID=ME))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n    다른 터미널의 리더가 띄운 담당자 — 이 세션은 지시하거나 닫지 못한다: plan-e1 · E1 · 계획 · 부모 t7x\n",
                      out)
        self.assertNotIn("지울 줄", out)

    WORKER_CELLS = {   # 경우 표 — (내 것, 남의 것) → 낼 줄. None 은 없음 · "paused" · "stopped" 는 상태 모름. 줄을 지워도 된다는 칸은 「지울 줄」 둘뿐
        (None, None): "견줄 줄: plan-e1 · E1 · 계획 · {r}",
        (None, "live"): "다른 터미널의 리더가 띄운 담당자 — 이 세션은 지시하거나 닫지 못한다: plan-e1 · E1 · 계획 · 부모 t7x",
        (None, "finished"): "견줄 줄: plan-e1 · E1 · 계획 · {r} · 같은 이름의 끝난 터미널은 부모 t7x — 내 자식이 아니다",
        (None, "stopped"): "모르는 터미널 상태: plan-e1 · stopped",
        ("live", None): None,
        ("live", "live"): None,
        ("live", "finished"): None,
        ("live", "stopped"): None,
        ("finished", None): "지울 줄(터미널 끝남): plan-e1 · E1 · 계획 · {r}",
        ("finished", "live"): "다른 터미널의 리더가 띄운 담당자 — 이 세션은 지시하거나 닫지 못한다: plan-e1 · E1 · 계획 · 부모 t7x",
        ("finished", "finished"): "지울 줄(터미널 끝남): plan-e1 · E1 · 계획 · {r}",
        ("finished", "stopped"): "모르는 터미널 상태: plan-e1 · stopped",
        ("paused", None): "모르는 터미널 상태: plan-e1 · paused",
        ("paused", "live"): "모르는 터미널 상태: plan-e1 · paused · 같은 이름의 살아 있는 터미널은 부모 t7x",
        ("paused", "finished"): "모르는 터미널 상태: plan-e1 · paused",
        ("paused", "stopped"): "모르는 터미널 상태: plan-e1 · paused, stopped",
    }

    def test_worker_line_cells(self):   # 좁은 재리뷰 1(PR #367) — 내 것 넷 × 남의 것 넷의 칸마다 낼 줄
        row = {"이름": "plan-e1", "에픽": "E1", "일": "계획"}
        for (mine, other), want in self.WORKER_CELLS.items():
            same = ([{"address": "t9b", "name": "plan-e1", "parent": ME, "state": mine}] if mine else []) + \
                   ([{"address": "t7y", "name": "plan-e1", "parent": "t7x", "state": other}] if other else [])
            with self.subTest(mine=mine, other=other):
                self.assertEqual(SY.worker_line(row, same, ME, self.w, RM, None),
                                 want and want.format(r=SY.REPORT_UNREAD))

    def test_other_parents_absent_or_many(self):   # 좁은 재리뷰 1 제안 12 — 같은 이름의 남의 터미널에 부모가 없거나 여럿일 때
        row = {"이름": "sub-b", "에픽": "E1", "일": "구현"}
        r = SY.REPORT_UNREAD
        fin = [{"address": "t7y", "name": "sub-b", "state": "finished"},
               {"address": "t8y", "name": "sub-b", "parent": "t8x", "state": "finished"},
               {"address": "t6y", "name": "sub-b", "parent": "t6x", "state": "finished"}]
        self.assertEqual(SY.worker_line(row, fin, ME, self.w, RM, None),
                         "견줄 줄: sub-b · E1 · 구현 · %s · 같은 이름의 끝난 터미널은 부모 (없음), t6x, t8x — 내 자식이 아니다" % r)
        self.assertEqual(SY.worker_line(row, fin[:1], ME, self.w, RM, None),
                         "견줄 줄: sub-b · E1 · 구현 · %s · 같은 이름의 끝난 터미널은 부모 (없음) — 내 자식이 아니다" % r)
        live = [dict(t, state="live") for t in fin]
        mine = [{"address": "t9b", "name": "sub-b", "parent": ME, "state": "finished"}]
        self.assertEqual(SY.worker_line(row, mine + live, ME, self.w, RM, None),
                         "다른 터미널의 리더가 띄운 담당자 — 이 세션은 지시하거나 닫지 못한다: sub-b · E1 · 구현 · 부모 (없음), t6x, t8x")
        self.assertEqual(SY.worker_line(row, [dict(mine[0], state="paused")] + live, ME, self.w, RM, None),
                         "모르는 터미널 상태: sub-b · paused · 같은 이름의 살아 있는 터미널은 부모 (없음), t6x, t8x")

    def test_other_finished_is_not_a_confirmed_delete(self):   # 머지 앞 리뷰(PR #367) 지적 2 갈래 B — 남의 끝난 터미널로 지울 줄을 확정하지 않는다
        self.put_rows("sub-b · E1 · 구현 · /wt/b · t")
        self.put_terms([{"address": "t7y", "name": "sub-b", "parent": "t7x", "state": "finished", "status": None},
                        {"address": ME, "name": "leader", "state": "live", "status": "working"}])
        rc, out, err = self.sync(env=dict(self.env, HC_TERMINAL_ID=ME))
        self.assertEqual(rc, 0, out + err)
        self.assertNotIn("지울 줄", out)
        self.assertIn("\n    견줄 줄: sub-b · E1 · 구현 · 결과: 에픽 보고 폴더 없음 · 같은 이름의 끝난 터미널은 부모 t7x"
                      " — 내 자식이 아니다\n", out)

    def test_team_finished_worker_points_to_results(self):   # 머지 앞 리뷰(PR #367) 지적 1 — team 형식의 결과 파일은 과제 폴더 results/
        self.assertEqual(self.ledger("claim", "--roadmap", TM, "--session", SID)[0], 0)
        self.assertEqual(self.ledger("add", "--roadmap", TM, "--session", SID, "--section", "살아 있는 agent",
                                     "--cells", "done-t · T1 · 구현 · /wt/t · t")[0], 0)
        self.addCleanup(self.ledger, "drop", "--roadmap", TM, "--session", SID, "--section", "살아 있는 agent",
                        "--where", "이름=done-t")
        rc, out, err = self.run_py(SCRIPTS / "conductor_ledger.py", "resource-dir", "--roadmap", TM, "--kind", "report",
                                   "--name", "T1")
        self.assertEqual(rc, 0, out + err)
        rep = Path(out.strip().splitlines()[-1])
        self.addCleanup(shutil.rmtree, str(rep), True)
        (rep / "old.md").write_text("보고\n", encoding="utf-8")   # 보고 폴더에 파일이 있어도 team 형식의 결과 자리가 아니다
        self.put_terms([{"address": "t9d", "name": "done-t", "parent": ME, "state": "finished", "status": None}])
        rc, out, err = self.sync("--roadmap", TM, env=dict(self.env, HC_TERMINAL_ID=ME))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n    지울 줄(터미널 끝남): done-t · T1 · 구현 · 결과: team 형식 — 과제 폴더 results/ 에서 본다"
                      "(이 명령은 과제 브랜치를 읽지 않는다)\n", out)
        self.assertNotIn("에픽 보고 폴더", out)

    def test_unread_layout_says_so(self):   # 지적 1 의 짝 — 작업 목록을 읽지 못해 형식을 모르면 보고 폴더를 세지 않는다
        row = {"이름": "done-w", "에픽": "E1", "일": "구현"}
        same = [{"address": "t9d", "name": "done-w", "parent": ME, "state": "finished"}]
        line = SY.worker_line(row, same, ME, self.w, RM, None)
        self.assertEqual(line, "지울 줄(터미널 끝남): done-w · E1 · 구현 · 결과: 로드맵 형식을 읽지 못했다"
                               " — 작업 목록을 읽지 못해 결과 자리를 모른다")

    def test_same_name_live_wins(self):   # Review Focus 3 — 같은 이름이 여럿이면 live 를 먼저 본다
        self.put_rows("plan-e1 · E1 · 계획 · /wt/e1 · t")
        self.put_terms([{"address": "t9b", "name": "plan-e1", "parent": ME, "state": "finished", "status": None},
                        {"address": "t9f", "name": "plan-e1", "parent": ME, "state": "live", "status": "working"}])
        rc, out, err = self.sync(env=dict(self.env, HC_TERMINAL_ID=ME))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n세션 담당자 — 표 1 · 내 자식 1 · 어긋남 0\n", out)

    def test_unknown_state_is_shown(self):   # Review Focus 4 — 모르는 상태를 끝남이나 살아 있음으로 읽지 않는다
        self.put_rows("plan-e1 · E1 · 계획 · /wt/e1 · t")
        self.put_terms([{"address": "t9b", "name": "plan-e1", "parent": ME, "state": "paused", "status": None}])
        rc, out, err = self.sync(env=dict(self.env, HC_TERMINAL_ID=ME))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n세션 담당자 — 이상: 표 1 · 내 자식 0 · 어긋남 1\n    모르는 터미널 상태: plan-e1 · paused\n", out)

    def test_same_terminal_after_clear_keeps_my_children(self):   # AC18 명령 쪽 — 세션 번호가 바뀌어도 터미널 주소가 같으면 내 자식
        self.put_rows("plan-e1 · E1 · 계획 · /wt/e1 · t")
        self.addCleanup(self.ledger, "claim", "--roadmap", RM, "--session", SID)   # 줄을 SID 로 지우기 전에 표지를 되찾는다
        self.addCleanup(self.ledger, "release", "--roadmap", RM, "--session", OTHER)
        self.put_terms([{"address": "t9b", "name": "plan-e1", "parent": ME, "state": "live", "status": "working"},
                        {"address": ME, "name": "leader", "state": "live", "status": "working"}])
        self.assertEqual(self.ledger("release", "--roadmap", RM, "--session", SID)[0], 0)
        rc, out, err = self.sync(env=dict(self.env, HC_TERMINAL_ID=ME, DEVBREW_SPEC_DISTILL_SESSION_ID=OTHER))
        self.assertEqual(rc, 0, out + err)
        self.assertIn("\n표지 — 새로 잡았다\n", out)   # 넘겨받기 질문 없이 OTHER 가 빈 표지를 잡았다
        self.assertIn("\n세션 담당자 — 표 1 · 내 자식 1 · 어긋남 0\n", out)


class Team(SyncRepo):
    def test_team_bundle_line(self):
        rc, out, err = self.sync("--roadmap", TM)   # 뒤의 --roadmap 이 앞의 것을 덮는다
        self.assertEqual(rc, 0, out + err)
        lines = [l for l in out.splitlines() if l.startswith("리더 묶음 — ")]
        self.assertEqual(len(lines), 1, out)
        self.assertIn("start_bundle.py", lines[0])
        self.assertTrue(lines[0].endswith("--roadmap %s --role leader" % TM), lines[0])
        rc, bundle_out, err = self.run_py(SCRIPTS / "start_bundle.py", "--roadmap", TM, "--role", "leader")
        self.assertEqual(rc, 0, err)
        self.assertIn(ROLE_DOC, bundle_out)   # 양성 짝 — 묶음 본문에는 그 글이 있다
        self.assertNotIn(ROLE_DOC, out)
        self.assertNotIn("리더 묶음", self.sync()[1])   # team 형식이 아니면 그 줄이 없다


if __name__ == "__main__":
    unittest.main()
