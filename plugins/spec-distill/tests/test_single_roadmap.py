#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""single_roadmap.py — 에픽 하나짜리 로드맵(하나짜리 로드맵 설계 AC1 · AC2 · AC5 · AC6 · AC7 · AC16).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_single_roadmap.py
"""
from __future__ import annotations

import json
import os
import resource
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import test_roadmap_write_check as F  # noqa: E402 — brief · audit 견본
from conductor_branch_fixture import init_bare  # noqa: E402

SR = F.SCRIPTS / "single_roadmap.py"
sys.path.insert(0, str(F.SCRIPTS))
import single_roadmap as S  # noqa: E402
INTENT = "docs/superpowers/intent/"
ROADMAPS = "docs/superpowers/roadmaps/"
RM = ROADMAPS + "2026-01-02-topic/roadmap.md"
BRIEF_BYTES = F.brief().encode("utf-8")
STATE = "---\ntype: context-state\n---\n\n# 상태\n\n## 메모\n\n앞 단계의 글\n"
ENV = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1")


def git(cwd, *args):
    """임시 레포에서 git 을 돌리고 표준 출력을 돌려준다."""
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", *args], cwd=str(cwd),
                          env=ENV, capture_output=True, encoding="utf-8", check=True).stdout


def run(root, *args, env=ENV):
    return subprocess.run([sys.executable, str(SR), "--root", str(root), *args], cwd=str(root),
                          capture_output=True, encoding="utf-8", env=env)


class Make(unittest.TestCase):
    SAY = ("--name", "한 에픽", "--intent", "뜻", "--scope", "한다 x / 안 한다 y")
    SPEC = "docs/superpowers/specs/s-design.md"

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(os.path.realpath(tmp.name)) / "repo"
        subprocess.run(["git", "init", "-q", "-b", "feature/topic", str(cls.root)], check=True, env=ENV)

    def setUp(self):
        # 레포는 한 번 세우고 문서 폴더만 새로 쓴다.
        shutil.rmtree(str(self.root / "docs"), ignore_errors=True)
        self.place("2026-01-02-topic-context")

    def place(self, stem):
        folder = self.root / INTENT
        folder.mkdir(parents=True, exist_ok=True)
        self.brief = folder / (stem + ".md")
        self.state = folder / (stem + ".state.md")
        self.brief.write_bytes(BRIEF_BYTES)
        (folder / (stem + ".audit.md")).write_text(F.AUDIT, encoding="utf-8")
        self.state.write_text(STATE, encoding="utf-8")

    def make(self, *extra):
        cmd = [sys.executable, str(SR), "--root", str(self.root), "make", "--brief", str(self.brief),
               "--approval", "확정하고 이어서 리더 — 로드맵 PR 머지까지", "--date", "2026-01-03"] + list(extra)
        p = subprocess.run(cmd, capture_output=True, encoding="utf-8", env=ENV)
        self.err = p.stderr
        return p.returncode, p.stdout

    def status(self, roadmap):
        p = subprocess.run([sys.executable, str(F.RS), "--roadmap-file", roadmap, "--json"],
                           cwd=str(self.root), capture_output=True, encoding="utf-8", env=ENV)
        return json.loads(p.stdout)

    def block(self):
        text = (self.root / RM).read_text(encoding="utf-8")
        return text.split("### E1 — ", 1)[1].split("\n## ", 1)[0].splitlines()

    def refused(self, *extra, rc=1):
        """만들지 않았고 상태 파일도 로드맵 폴더도 부르기 전 그대로다. 사유를 돌려준다."""
        before = F.digest(self.root / "docs")
        got, out = self.make(*self.SAY, *extra)
        self.assertEqual(got, rc, out + self.err)
        self.assertEqual(out[:len("single-roadmap: REFUSED ")], "single-roadmap: REFUSED ", self.err)
        self.assertEqual(len(out.splitlines()), 1, out)
        self.assertEqual(F.digest(self.root / "docs"), before)
        return out

    def test_bundle_kind_from_a_single_brief(self):
        rc, out = self.make(*self.SAY)
        self.assertEqual((rc, out.splitlines()[:1]), (0, ["single-roadmap: CREATED " + RM]), out + self.err)
        rep = self.status(RM)
        self.assertEqual([b["id"] for b in rep["blocks"]], ["E1"])
        self.assertEqual((rep["unassigned"], rep["orphans"], rep["format_errors"]), ([], [], []))
        self.assertEqual(rep["blocks"][0]["branch"], "feature/topic-e1")
        self.assertTrue((self.root / RM).parent.joinpath("E1.md").is_file())
        self.assertEqual(self.brief.read_bytes(), BRIEF_BYTES)      # brief 를 고치지 않는다
        self.assertIn(F.W.RISK_ORDER_NOTICE, out)   # 생성기의 알림을 삼키지 않는다

    def test_branch_kind_points_at_the_spec(self):
        # 설계문서는 작업 브랜치에만 있다 — 이 worktree 에 없어도 만든다.
        self.on_branch("feature/work", self.SPEC)
        rc, out = self.make(*self.SAY, "--spec", self.SPEC, "--branch", "feature/work")
        self.assertEqual(rc, 0, out + self.err)
        self.assertIn("- spec: " + self.SPEC, self.block())
        self.assertIn("기본 브랜치인지 확인하지 못했다", self.err)   # origin 이 없는 레포 — 모른다고 막지 않고 그 사실을 말한다
        self.assertEqual(self.status(RM)["blocks"][0]["branch"], "feature/work")
        self.assertFalse((self.root / RM).parent.joinpath("E1.md").exists())

    def on_branch(self, branch, path):
        """그 파일 하나를 담은 커밋으로 로컬 브랜치를 만든다. 작업 트리는 건드리지 않는다."""
        blob = git(self.root, "hash-object", "-t", "blob", "-w", "/dev/null").strip()
        index = dict(ENV, GIT_INDEX_FILE=str(self.root.parent / "index"))
        for args in (("read-tree", "--empty"), ("update-index", "--add", "--cacheinfo", "100644,%s,%s" % (blob, path))):
            subprocess.run(["git", *args], cwd=str(self.root), env=index, check=True)
        tree = subprocess.run(["git", "write-tree"], cwd=str(self.root), env=index, check=True, capture_output=True,
                              encoding="utf-8").stdout.strip()
        git(self.root, "update-ref", "refs/heads/" + branch, git(self.root, "commit-tree", "-m", "x", tree).strip())
        self.addCleanup(git, self.root, "update-ref", "-d", "refs/heads/" + branch)

    def test_a_spec_that_is_not_on_the_branch_is_refused(self):
        # 깨지면: 로드맵이 설계문서가 없는 브랜치를 가리켜, 리더가 승인된 설계를 보지 못하고 처음부터 다시 설계한다
        self.on_branch("feature/other", "docs/superpowers/specs/t-design.md")
        out = self.refused("--spec", self.SPEC, "--branch", "feature/other")
        self.assertEqual(("feature/other" in out, self.SPEC in out), (True, True), out)
        self.assertIn("feature/none", self.refused("--spec", self.SPEC, "--branch", "feature/none", rc=3))

    def test_path_names_where_make_puts_the_roadmap(self):
        got = run(self.root, "path", "--brief", str(self.brief))
        self.assertEqual((got.returncode, got.stdout, got.stderr), (0, "roadmap-path: NAMED %s\n" % RM, ""))
        self.brief.write_bytes(BRIEF_BYTES + "\n## 7. Next Action\n\n분해됨 — \n".encode("utf-8"))   # 경로가 빈 줄도 나눈 일이다
        got = run(self.root, "path", "--brief", str(self.brief))
        self.assertEqual((got.returncode, got.stdout), (1, "roadmap-path: SPLIT\n"))
        self.brief.unlink()
        got = run(self.root, "path", "--brief", str(self.brief))
        self.assertEqual((got.returncode, got.stdout[:len("roadmap-path: REFUSED ")]), (3, "roadmap-path: REFUSED "))

    def test_malformed_split_line_is_neither_single_nor_split(self):
        for bad in ("분해됨 —", "분해됨 - %s" % RM, "* 분해됨 — %s" % RM):
            with self.subTest(bad):
                self.brief.write_bytes(BRIEF_BYTES + ("\n## 7. Next Action\n\n%s\n" % bad).encode("utf-8"))
                self.assertIn("「%s」" % bad, self.refused(rc=3))
                got = run(self.root, "path", "--brief", str(self.brief))
                self.assertEqual((got.returncode, got.stdout[:len("roadmap-path: REFUSED ")]), (3, "roadmap-path: REFUSED "))
                self.assertIn("「%s」" % bad, got.stdout)

    def test_spec_without_branch_is_usage(self):
        rc, out = self.make(*self.SAY, "--spec", self.SPEC)
        self.assertEqual((rc, out), (2, ""))
        self.assertFalse((self.root / ROADMAPS).exists())

    def test_bad_arguments_are_usage(self):
        for extra in (("--intent", "두\n줄"), ("--name", " "), ("--flow", "조사"), ("--output", "docs/x.md"),
                      ("--date", "2026-1-3"), ("--spec", "/abs/s-design.md", "--branch", "feature/work"),
                      ("--brief", str(self.root / "docs")), ("--brief", str(self.root.parent / "x.md"))):
            with self.subTest(extra):
                self.assertEqual(self.make(*self.SAY, *extra)[0], 2)
        self.assertEqual(self.state.read_text(encoding="utf-8"), STATE)

    def test_flow_and_output_reach_the_block(self):
        rc, out = self.make(*self.SAY, "--flow", "조사", "--output", "docs/research/x.md", "--paths", "src/a.py, docs/b/")
        self.assertEqual(rc, 0, out + self.err)
        for line in ("- 흐름: 조사", "- 산출물: docs/research/x.md", "- 경로 예약: src/a.py, docs/b/", "- 의도: 뜻",
                     "  - 한다: x", "  - 안 한다: y"):
            self.assertIn(line, self.block())

    def test_split_brief_is_refused(self):
        split = F.brief().replace("## 7. Next Action\n\n", "## 7. Next Action\n\n분해됨 — %s\n\n" % RM)
        self.brief.write_text(split, encoding="utf-8")
        self.refused()
        self.assertFalse((self.root / ROADMAPS).exists())

    def test_bundle_epic_cannot_use_the_current_branch(self):
        self.refused("--branch", "feature/topic")

    def test_the_default_branch_cannot_be_the_epic_branch(self):
        # 설계문서가 기본 브랜치에 커밋된 일 — 만들면 리더가 그 checkout 에서 기본 브랜치를 놓는다.
        tree = git(self.root, "hash-object", "-t", "tree", "-w", "/dev/null").strip()
        git(self.root, "update-ref", "refs/remotes/origin/trunk", git(self.root, "commit-tree", "-m", "x", tree).strip())
        self.addCleanup(git, self.root, "update-ref", "-d", "refs/remotes/origin/trunk")
        git(self.root, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/trunk")
        self.addCleanup(git, self.root, "symbolic-ref", "-d", "refs/remotes/origin/HEAD")
        self.assertIn("trunk", self.refused("--spec", self.SPEC, "--branch", "trunk"))
        self.assertEqual(self.make(*self.SAY)[0], 0, self.err)      # 지금 브랜치에서 지은 이름은 걸리지 않는다

    def test_unreadable_inputs(self):
        for name in ("brief", "audit", "state"):
            with self.subTest(name):
                self.setUp()
                {"brief": self.brief, "state": self.state,
                 "audit": self.brief.with_suffix(".audit.md")}[name].unlink()
                self.refused(rc=3)

    def test_brief_without_a_title_is_unreadable(self):
        self.brief.write_text(F.brief().replace("# 검사용 brief\n", ""), encoding="utf-8")
        self.refused(rc=3)

    def test_old_tail_names_the_same_folder(self):
        shutil.rmtree(str(self.root / INTENT))
        self.place("2026-01-02-topic-interview")
        rc, out = self.make(*self.SAY)
        self.assertEqual((rc, out.splitlines()[:1]), (0, ["single-roadmap: CREATED " + RM]), out + self.err)

    def test_detached_head_needs_a_branch(self):
        subprocess.run(["git", "-C", str(self.root), "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                        "commit", "-q", "--allow-empty", "-m", "x"], check=True, env=ENV)
        self.addCleanup(subprocess.run, ["git", "-C", str(self.root), "checkout", "-q", "feature/topic"], env=ENV)
        subprocess.run(["git", "-C", str(self.root), "checkout", "-q", "--detach"], check=True, env=ENV)
        self.refused(rc=3)
        self.assertEqual(self.make(*self.SAY, "--branch", "feature/work")[0], 0, self.err)

    # 앞서 에픽 둘로 나눴다가 되돌아온 상태 파일 — 표와 생성 기록이 남아 있고 뒤에 다른 절이 있다.
    OLD_STATE = STATE + "\n" + F.table(F.E1, F.E2).split("\n", 2)[2] + (
        "\n승인: 「옛 승인」\n\n## 생성 기록\n\n- %s\n- docs/old/E2.md\n\n## 뒤 절\n\n뒤의 글\n" % RM)

    def test_old_table_without_files_is_replaced(self):
        self.state.write_text(self.OLD_STATE, encoding="utf-8")
        rc, out = self.make(*self.SAY)
        self.assertEqual(rc, 0, out + self.err)
        text = self.state.read_text(encoding="utf-8")
        rows = [ln for ln in text.splitlines() if ln.startswith("| E")]
        self.assertEqual([r.split(" | ")[1] for r in rows], ["한 에픽"])
        self.assertIn("\n승인: 「확정하고 이어서 리더 — 로드맵 PR 머지까지」\n", text)
        self.assertNotIn("옛 승인", text)
        self.assertTrue(text.startswith(STATE))
        self.assertIn("## 뒤 절\n\n뒤의 글\n", text)

    def test_a_recorded_file_left_behind_is_refused(self):
        self.state.write_text(self.OLD_STATE, encoding="utf-8")
        left = self.root / "docs/old/E2.md"
        left.parent.mkdir()
        left.write_text("옛 묶음\n", encoding="utf-8")
        self.assertIn("docs/old/E2.md", self.refused())

    def test_making_twice_is_refused(self):
        self.assertEqual(self.make(*self.SAY)[0], 0, self.err)
        self.refused()

    def test_generator_refusal_leaves_nothing(self):
        # 앞의 것은 쓰기 전에, 뒤의 것은 로드맵을 쓴 뒤 검증에서 실패한다.
        for extra, why in ((("--approval", "짝 없는 「"), "짝이 맞아야"), (("--branch", "a · a"), "브랜치가 두 번 있다")):
            with self.subTest(why):
                self.assertIn(why, self.refused(*extra))
                self.assertFalse((self.root / ROADMAPS).exists())

    def test_foreign_roadmap_is_not_overwritten(self):
        foreign = self.root / RM
        foreign.parent.mkdir(parents=True)
        foreign.write_text("남의 글\n", encoding="utf-8")
        self.assertIn(RM, self.refused())

    def test_unread_settings_are_said_on_stderr(self):
        # 기본 브랜치(origin/HEAD)가 없어 레포 설정을 읽지 못하고 기본 폴더에 만든다 — 그 사실을 삼키지 않는다.
        settings = self.root / ".devbrew.md"
        settings.write_text("---\nroadmaps_dir: docs/rm/\n---\n", encoding="utf-8")
        self.addCleanup(settings.unlink)
        rc, out = self.make(*self.SAY)
        self.assertEqual((rc, out.splitlines()[:1]), (0, ["single-roadmap: CREATED " + RM]), out + self.err)
        self.assertIn("origin/HEAD", self.err)


class MakeTeam(unittest.TestCase):
    """새 형식(`--layout team`) — 원자료 사본이 커밋된 출처만 받고 생성기가 기본 브랜치를 읽으므로, 사례마다 원격이 있는 레포에
    brief · audit · 상태 파일을 커밋해 둔다."""
    SAY, SPEC = Make.SAY, Make.SPEC
    place, make, refused, on_branch, block = Make.place, Make.make, Make.refused, Make.on_branch, Make.block

    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        t = Path(os.path.realpath(tmp.name))
        self.root = t / "repo"
        init_bare(t / "origin.git")
        git(t, "init", "-q", "-b", "trunk", "repo")
        git(self.root, "remote", "add", "origin", str(t / "origin.git"))
        git(self.root, "commit", "-q", "--allow-empty", "-m", "처음")
        git(self.root, "push", "-q", "origin", "trunk")
        git(self.root, "remote", "set-head", "origin", "trunk")
        git(self.root, "switch", "-q", "-c", "feature/topic")
        self.place("2026-01-02-topic-context")
        git(self.root, "add", "docs")
        git(self.root, "commit", "-q", "-m", "brief")
        self.team = (self.root / RM).parent

    def folders(self):
        """docs 아래의 폴더들 — `refused` 는 파일만 견주므로 빈 폴더는 여기서 본다."""
        return sorted(str(p.relative_to(self.root)) for p in (self.root / "docs").rglob("*") if p.is_dir())

    def test_make_team(self):
        rc, out = self.make(*self.SAY, "--layout", "team")
        self.assertEqual((rc, out.splitlines()[:1]), (0, ["single-roadmap: CREATED " + RM]), out + self.err)
        self.assertIn("\nlayout: team\n", (self.root / RM).read_text(encoding="utf-8"))
        total = (self.team / "intent/original.md").read_bytes().count(b"\n")
        self.assertIn("- 범위: intent/original.md 1–%d행" % total,
                      (self.team / "jobs/E1/INTENT.md").read_text(encoding="utf-8"))
        self.assertFalse((self.team / "E1.md").exists())
        self.assertIn("원자료 사본을 썼다", out)              # 앞 명령의 글도 삼키지 않는다
        self.assertEqual(self.brief.read_bytes(), BRIEF_BYTES)

    def test_make_team_with_a_spec_is_a_bundle_row(self):   # 새 형식의 생성기는 「브랜치」 행을 거절한다
        self.on_branch("feature/work", self.SPEC)
        rc, out = self.make(*self.SAY, "--layout", "team", "--spec", self.SPEC, "--branch", "feature/work")
        self.assertEqual(rc, 0, out + self.err)
        self.assertIn("- 브랜치: feature/work", self.block())
        self.assertIn("- 묶음: jobs/E1/sources.md", self.block())
        self.assertNotIn("- spec: " + self.SPEC, self.block())

    def test_make_team_with_a_flow(self):   # 선택 칸 여섯과 범위 칸이 함께 있는 표
        rc, out = self.make(*self.SAY, "--layout", "team", "--flow", "조사", "--output", "docs/research/x.md")
        self.assertEqual(rc, 0, out + self.err)
        self.assertIn("- 산출물: docs/research/x.md", self.block())

    def test_make_team_failure_leaves_nothing(self):   # 원자료는 써지고 생성에서 멈춘다
        git(self.root, "remote", "remove", "origin")
        before = self.folders()
        self.assertIn("생성기가 실패했다", self.refused("--layout", "team"))
        self.assertEqual(self.folders(), before)
        self.assertEqual(git(self.root, "status", "--porcelain", "--ignored"), "")

    def killed_generator(self, *before_kill: str) -> str:
        """생성기가 파일을 다 쓴 뒤 되돌리지 못하고 죽는다 — 공통 문서가 생긴 다음 처음 부르는 git 이 셸 줄 before_kill 을 돌고 그 프로세스를
        죽인다. 값은 `make` 의 출력."""
        fake = self.root.parent / "bin/git"
        fake.parent.mkdir()
        fake.write_text("#!/bin/sh\nif [ -e '%s' ] && ps -o command= -p $PPID | grep -q 'roadmap_write.py create'; then\n%s"
                        "  kill -9 $PPID; exit 1\nfi\nexec '%s' \"$@\"\n"
                        % (self.root / ROADMAPS / "HANDBOOK.md", "".join("  %s\n" % line for line in before_kill), shutil.which("git")),
                        encoding="utf-8")
        fake.chmod(0o755)
        with mock.patch.dict(ENV, PATH="%s%s%s" % (fake.parent, os.pathsep, os.environ["PATH"])):
            rc, out = self.make(*self.SAY, "--layout", "team")
        self.assertIn("생성기가 실패했다(rc -9)", out)
        self.assertNotEqual(rc, 0)
        return out

    def test_a_killed_generator_leaves_nothing(self):
        before = self.folders()
        self.killed_generator()
        self.assertEqual(self.folders(), before)

    # 생성기(create)가 os 의 함수 하나를 부르는 자리에서 일을 낸다. HURT 는 `<함수> <몇 번째> <일>`
    HURTS = """import os, signal, sys
name, at, how = os.environ["HURT"].split()
real, seen = getattr(os, name), []

class Hurt:   # 함수가 아니라 객체다 — pathlib 이 클래스 속성으로 들고 있어도 메서드로 묶이지 않는다
    def __call__(self, *args, **kw):
        if os.path.basename(sys.argv[0]) != "roadmap_write.py" or sys.argv[1] != "create":
            return real(*args, **kw)
        seen.append(args)
        if len(seen) != int(at):
            return real(*args, **kw)
        if how == "taken":          # 다른 세션이 바로 앞에서 같은 이름으로 만들었다
            real(*args, **kw)
            return real(*args, **kw)
        if how == "after":
            real(*args, **kw)
        if how == "cut":            # 기록의 마지막 줄을 쓰다 말았다
            journal = sys.argv[sys.argv.index("--journal") + 1]
            os.truncate(journal, len(open(journal, "rb").read().rstrip()) - 3)
        os.kill(os.getpid(), signal.SIGKILL)

setattr(os, name, Hurt())
"""

    def hurt(self, name: str, at: int, how: str) -> tuple:
        """`make` 가 부른 create 가 os.<name> 을 at 번째로 부를 때 일을 낸다. (종료 코드, 출력)."""
        lib = self.root.parent / "lib"
        lib.mkdir(exist_ok=True)
        (lib / "sitecustomize.py").write_text(self.HURTS, encoding="utf-8")
        with mock.patch.dict(ENV, PYTHONPATH=str(lib), HURT="%s %d %s" % (name, at, how)):
            return self.make(*self.SAY, "--layout", "team")

    def undone(self, before, name: str, at: int, how: str) -> bool:
        """그 자리에서 죽은 생성기가 남긴 것이 없다. 부르는 횟수가 모자라 죽지 않았으면 거짓."""
        rc, out = self.hurt(name, at, how)
        if rc == 0:
            return False
        left = (self.folders(), git(self.root, "status", "--porcelain", "--ignored"))
        shutil.rmtree(str(self.root / ROADMAPS), ignore_errors=True)   # 남은 것이 다음 자리의 결과를 흐리지 않게
        self.assertEqual((rc, "생성기가 실패했다(rc -9)" in out), (1, True), out + self.err)
        self.assertEqual(left, before)
        return True

    def test_a_generator_killed_while_writing_leaves_nothing(self):   # 임시 파일 · 폴더를 만든 바로 뒤에 죽어도 기록에 있다
        before = (self.folders(), git(self.root, "status", "--porcelain", "--ignored"))
        for name, spots in (("fsync", (1, 2, 5, 8)), ("mkdir", (1, 2, 3)), ("replace", (1, 4))):
            for at in spots:
                for how in ("before", "after"):
                    with self.subTest(name=name, at=at, how=how):
                        self.assertTrue(self.undone(before, name, at, how))

    def test_a_cut_journal_line_keeps_the_reason(self):
        before = (self.folders(), git(self.root, "status", "--porcelain", "--ignored"))
        for name in ("mkdir", "replace"):
            with self.subTest(name=name):
                self.assertTrue(self.undone(before, name, 2, "cut"))

    def test_undo_keeps_a_folder_someone_else_made_first(self):   # 적고 만들다가 이름이 겹쳤다 — 그 폴더는 남의 것이다
        before = self.folders()
        rc, out = self.hurt("mkdir", 1, "taken")
        self.assertNotEqual(rc, 0, out)
        self.assertIn("생성기가 실패했다(rc 1)", out)
        left = [f for f in self.folders() if f not in before]
        jobs = str((self.team / "jobs").relative_to(self.root))   # create 가 처음 만드는 폴더
        self.assertEqual(left, [ROADMAPS.rstrip("/"), os.path.dirname(jobs), jobs])

    def test_undo_keeps_files_someone_else_made_meanwhile(self):   # 되돌리는 것은 생성기가 만든 것뿐이다
        before = F.digest(self.root / "docs")
        notes, kept = self.team / "notes.md", self.root / ROADMAPS / "leader/memo.md"
        out = self.killed_generator("echo mine > '%s'" % notes, "echo mine > '%s'" % kept)
        self.assertEqual([p.read_text(encoding="utf-8") for p in (notes, kept)], ["mine\n"] * 2)
        self.assertIn("%s 폴더를 지우지 못했다" % notes.parent.resolve(), out)   # 남의 파일이 든 폴더는 남고, 남았다고 말한다
        for path in (notes, kept):
            path.unlink()
        self.assertEqual(F.digest(self.root / "docs"), before)

    def test_make_team_failure_keeps_what_was_there(self):
        # 앞서 만든 원자료 사본에는 이번 brief 의 말이 덧붙었다가, 생성이 실패하면 원래 바이트로 돌아온다
        git(self.root, "remote", "remove", "origin")
        roadmaps = self.root / ROADMAPS
        for path, text in ((roadmaps / "leader/CLAUDE.md", "우리 리더 글\n"), (self.team / "메모.md", "남의 글\n")):
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
        (self.team / "jobs").mkdir()   # 부르기 전부터 있던 빈 폴더
        made = subprocess.run([sys.executable, str(F.SCRIPTS / "roadmap_write.py"), "original", "--brief", str(self.brief),
                               "--out", str(self.team)], cwd=str(self.root), env=ENV, capture_output=True, encoding="utf-8")
        self.assertEqual(made.returncode, 0, made.stdout + made.stderr)
        self.brief.write_bytes(BRIEF_BYTES.replace(b"## 7. ", "  > 뒤에 더한 말\n\n## 7. ".encode("utf-8")))
        git(self.root, "commit", "-q", "-m", "brief 고침", "--", str(self.brief))
        before = self.folders()
        self.assertIn("생성기가 실패했다", self.refused("--layout", "team"))
        self.assertEqual(self.folders(), before)

    def test_make_team_refuses_an_uncommitted_brief(self):
        self.brief.write_bytes(BRIEF_BYTES + b"\n")
        before = self.folders()
        self.assertIn("커밋되지 않은 변경이 있다", self.refused("--layout", "team"))
        self.assertEqual(self.folders(), before)


class Usable(unittest.TestCase):
    """리더로 갈 수 있는 레포인가 — git 만 있는 PATH 에 가짜 gh 를 더하거나 뺀다. gh 의 로그인 목록은 임시 설정 폴더의
    hosts.yml 이고, SSH 별칭을 푸는 ssh 도 가짜다. 진짜 gh · ssh · 네트워크는 부르지 않는다."""

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        t = Path(os.path.realpath(tmp.name))
        cls.root, cls.bare_path, cls.gh_path = t / "repo", t / "bin", t / "ghbin"
        git(t, "init", "-q", "-b", "trunk", "repo")
        (cls.root / "s-design.md").write_text("# 일\n", encoding="utf-8")
        git(cls.root, "add", "s-design.md")
        git(cls.root, "commit", "-q", "-m", "설계")
        cls.work = t / "work"
        git(cls.root, "worktree", "add", "-q", "-b", "feature/work", str(cls.work))
        cls.bare_path.mkdir()
        (cls.bare_path / "git").symlink_to(shutil.which("git"))
        cls.gh_path.mkdir()
        cls.config = t / "ghconfig"
        cls.config.mkdir()
        # `ssh -G -l git -- <호스트>` — 별칭 work-gh 만 github.com 으로 풀고 나머지는 그대로 답한다.
        for name, body in (("gh", "exit 1"), ("ssh", 'for h; do :; done; [ "$h" = work-gh ] && h=github.com; echo "hostname $h"')):
            (cls.gh_path / name).write_text("#!/bin/sh\n%s\n" % body, encoding="utf-8")
            (cls.gh_path / name).chmod(0o755)

    def setUp(self):
        subprocess.run(["git", "remote", "remove", "origin"], cwd=str(self.root), env=ENV, capture_output=True)
        (self.config / "hosts.yml").write_text("github.com:\n    user: t\n", encoding="utf-8")

    def usable(self, *folders, root=None, spec=None):
        p = run(root or self.root, "usable", *(() if spec is None else ("--spec", str(spec))),
                env=dict(ENV, PATH=os.pathsep.join(str(f) for f in folders), GH_CONFIG_DIR=str(self.config),
                         GIT_CEILING_DIRECTORIES=str(self.root.parent.parent)))   # 임시 폴더가 어느 레포 안에 있어도 그 위를 찾지 않는다
        self.out, self.err = p.stdout, p.stderr
        return p.returncode, p.stdout.splitlines()[0] if p.stdout else p.stderr

    def of_spec(self, spec, root=None):
        """root 를 주지 않으면 설계문서가 있는 폴더에서 부른다."""
        return self.usable(self.gh_path, self.bare_path, root=root or spec.parent, spec=spec)

    def github_origin(self, default=True):
        git(self.root, "remote", "add", "origin", "https://github.com/o/r.git")
        if default:
            git(self.root, "update-ref", "refs/remotes/origin/trunk", "trunk")
            git(self.root, "symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/trunk")

    def test_needs_a_github_origin_and_gh(self):
        rc, line = self.usable(self.gh_path, self.bare_path)
        self.assertEqual((rc, line[:len("leader-usable: NO ")]), (1, "leader-usable: NO "), line)
        self.assertIn("origin", line)
        git(self.root, "remote", "add", "origin", "git@github.com:o/r.git")
        rc, line = self.usable(self.bare_path)
        self.assertEqual((rc, line[:len("leader-usable: NO ")]), (1, "leader-usable: NO "), line)
        self.assertIn("gh", line)
        self.assertEqual(self.usable(self.gh_path, self.bare_path), (0, "leader-usable: YES"))

    def test_another_host_needs_a_gh_login(self):
        for url, host in (("https://gitlab.com/o/r.git", "gitlab.com"), ("git@code.example.com:o/r.git", "code.example.com")):
            with self.subTest(url):
                self.setUp()
                git(self.root, "remote", "add", "origin", url)
                rc, line = self.usable(self.gh_path, self.bare_path)
                self.assertEqual((rc, line[:len("leader-usable: NO ")], host in line), (1, "leader-usable: NO ", True), line)
                (self.config / "hosts.yml").write_text("%s:\n    user: t\n" % host, encoding="utf-8")
                self.assertEqual(self.usable(self.gh_path, self.bare_path), (0, "leader-usable: YES"))

    def test_github_itself_needs_no_login_list(self):
        (self.config / "hosts.yml").unlink()        # 토큰을 환경변수로 준 사용자
        git(self.root, "remote", "add", "origin", "https://github.com/o/r.git")
        self.assertEqual(self.usable(self.gh_path, self.bare_path), (0, "leader-usable: YES"))

    def test_an_ssh_alias_of_github_is_usable(self):
        git(self.root, "remote", "add", "origin", "git@work-gh:o/r.git")
        self.assertEqual(self.usable(self.gh_path, self.bare_path), (0, "leader-usable: YES"))

    def test_a_design_on_the_default_branch_does_not_go_to_the_leader(self):
        self.github_origin()
        rc, line = self.of_spec(self.root / "s-design.md")
        self.assertEqual((rc, line[:len("leader-usable: NO ")]), (1, "leader-usable: NO "), line)
        self.assertIn("trunk", line)
        self.assertEqual(self.of_spec(self.work / "s-design.md"), (0, "leader-usable: YES"))
        self.assertEqual(self.usable(self.gh_path, self.bare_path), (0, "leader-usable: YES"))    # 설계문서가 없는 두 자리

    def test_a_design_in_another_work_tree_does_not_go_to_the_leader(self):
        # 깨지면: 고르면 첫 걸음에서 반드시 멈출 「이어서 리더」 가 게이트에 뜬다
        self.github_origin()
        rc, line = self.of_spec(self.work / "s-design.md", root=self.root)
        self.assertEqual((rc, line[:len("leader-usable: NO ")]), (1, "leader-usable: NO "), line)
        self.assertIn(str(self.work), line)
        (self.work / "sub").mkdir(exist_ok=True)
        self.assertEqual(self.of_spec(self.work / "s-design.md", root=self.work / "sub"), (0, "leader-usable: YES"))    # 같은 트리의 안쪽 폴더

    def test_a_design_reached_through_a_link_does_not_go_to_the_leader(self):
        # 깨지면: 링크가 가리키는 다른 작업 트리의 설계문서에 로드맵 줄이 적힌다
        self.github_origin()
        for name, target in (("to-other-tree.md", self.root / "s-design.md"), ("to-same-tree.md", self.work / "s-design.md")):
            with self.subTest(name):
                link = self.work / name
                link.symlink_to(target)
                self.addCleanup(link.unlink)
                rc, line = self.of_spec(link)
                self.assertEqual((rc, line[:len("leader-usable: NO ")], name in line), (1, "leader-usable: NO ", True), line)

    def test_a_session_outside_any_work_tree_still_gets_a_verdict(self):
        # 깨지면: bare 저장소에서 부른 리뷰가 판결 줄 없이 사용법 오류만 받는다
        self.github_origin()
        bare = self.root.parent / "b.git"
        git(self.root, "clone", "-q", "--bare", str(self.root), str(bare))
        git(bare, "remote", "set-url", "origin", "https://github.com/o/r.git")
        rc, line = self.of_spec(self.work / "s-design.md", root=bare)
        self.assertEqual((rc, line[:len("leader-usable: NO ")], str(bare) in line), (3, "leader-usable: NO ", True), line)

    def refused_and_plain(self):
        """(git 이 거부하는 레포, 저장소가 아닌 폴더) — 저마다 설계문서가 하나 있다."""
        tmp = tempfile.TemporaryDirectory(dir=str(self.root.parent))
        self.addCleanup(tmp.cleanup)
        v99, plain = Path(tmp.name) / "v99", Path(tmp.name) / "plain"
        for d in (v99, plain):
            d.mkdir()
            (d / "s-design.md").write_text("# 일\n", encoding="utf-8")
        git(v99, "init", "-q")
        git(v99, "config", "core.repositoryformatversion", "99")
        self.assertNotEqual(subprocess.run(["git", "rev-parse", "--show-toplevel"], cwd=str(v99), env=ENV,
                                           capture_output=True).returncode, 0)     # git 이 정말 거부한다
        return v99, plain

    def assertSaysWhy(self, text, refused):
        """git 이 거부했으면 확인하지 못했다는 말과 git 의 말이, 저장소가 아니면 작업 트리 밖이라는 말이 있다."""
        self.assertEqual(("작업 트리를 확인하지 못했다" in text, "found 99" in text, "작업 트리 밖이다" in text),
                         (refused, refused, not refused), text)

    def test_a_design_whose_work_tree_is_unknown_says_why(self):
        # 깨지면: git 이 거부한 까닭을 고칠 사용자에게 「찾지 못했다」 만 보인다
        self.github_origin()
        for d, refused in zip(self.refused_and_plain(), (True, False)):
            with self.subTest(d.name):
                rc, line = self.of_spec(d / "s-design.md", root=self.root)
                self.assertEqual((rc, line[:len("leader-usable: NO ")], str(d / "s-design.md") in line, len(self.out.splitlines())),
                                 (3, "leader-usable: NO ", True, 1), self.out)
                self.assertSaysWhy(line, refused)

    def test_a_session_whose_work_tree_is_unknown_says_why(self):
        # 이런 폴더에서 `usable` 을 부르면 origin 을 읽는 앞 걸음이 먼저 멈춘다 — 작업 트리를 견주는 걸음을 바로 부른다.
        env = dict(ENV, GIT_CEILING_DIRECTORIES=str(self.root.parent.parent))
        for d, refused in zip(self.refused_and_plain(), (True, False)):
            with self.subTest(d.name), mock.patch.dict(os.environ, env):
                with self.assertRaises(S.Stop) as got:
                    S._check_spec_tree(d, self.work / "s-design.md")
                text = str(got.exception)
                self.assertEqual((got.exception.rc, str(d) in text, len(text.splitlines())), (3, True, 1), text)
                self.assertSaysWhy(text, refused)

    def test_a_design_without_a_branch_is_not_called_the_default_branch(self):
        self.github_origin()
        git(self.work, "switch", "-q", "--detach", "trunk")
        self.addCleanup(git, self.work, "switch", "-q", "feature/work")
        self.assertEqual(self.of_spec(self.work / "s-design.md"), (0, "leader-usable: YES"))

    def test_an_unknown_default_branch_does_not_go_to_the_leader(self):
        # `git init` 뒤 push 만 한 레포에는 origin/HEAD 가 없다 — YES 면 기본 브랜치 위의 일이 고른 뒤에 막힌다.
        self.github_origin(default=False)
        rc, line = self.of_spec(self.root / "s-design.md")
        self.assertEqual((rc, line[:len("leader-usable: NO ")]), (3, "leader-usable: NO "), line)
        self.assertIn("git remote set-head origin --auto", line)
        self.assertEqual(self.usable(self.gh_path, self.bare_path), (0, "leader-usable: YES"))    # 설계문서가 없는 두 자리
        git(self.work, "switch", "-q", "--detach", "trunk")     # 브랜치가 없으면 기본 브랜치일 수 없다
        self.addCleanup(git, self.work, "switch", "-q", "feature/work")
        self.assertEqual(self.of_spec(self.work / "s-design.md"), (0, "leader-usable: YES"))

    def test_a_tag_named_like_the_default_branch_does_not_hide_it(self):
        self.github_origin()
        git(self.root, "tag", "trunk", "refs/heads/trunk")
        self.addCleanup(git, self.root, "tag", "-d", "trunk")
        self.assertEqual(self.of_spec(self.root / "s-design.md")[0], 1)

    def test_a_design_that_cannot_be_placed_is_not_usable(self):
        self.github_origin()
        outside = self.root.parent / "outside-design.md"
        outside.write_text("# 일\n", encoding="utf-8")
        for spec in (outside, self.root / "none-design.md"):
            with self.subTest(spec.name):
                rc, line = self.of_spec(spec, root=self.root)
                self.assertEqual((rc, line[:len("leader-usable: NO ")]), (3, "leader-usable: NO "), line)
                self.assertIn(str(spec), line)
                self.assertNotIn("기본 브랜치", line)
        self.assertEqual(self.of_spec("", root=self.root)[0], 2)      # 펜스에 경로를 대입하지 않았다 — 레포의 사정이 아니다


class ShortBrief(unittest.TestCase):
    """작업 브랜치의 worktree 에 설계문서가 있고, 기본 브랜치에서 만든 로드맵용 worktree(--root)에 쓴다."""
    SPEC = "docs/superpowers/specs/2026-01-02-topic-design.md"
    BRIEF = INTENT + "2026-01-02-topic-context.md"
    FULL = INTENT + "2026-01-01-full-context.md"      # feature/work 에만 커밋된 온전한 brief
    RECORD = INTENT + "2026-01-02-topic-intent.md"
    RECORD_TEXT = ("---\ntype: intent-record\n---\n\n## 원문\n~~~~\n첫 요청 글\n\n~~~\n## 요청 속 제목\n~~~\n끝 줄\n~~~~\n\n"
                   "## 문답\n\n### 라운드 1\n- Q1 물은 것: 모델의 질문\n")

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        t = Path(os.path.realpath(tmp.name))
        cls.work, cls.root = t / "work", t / "rm"
        git(t, "init", "-q", "-b", "main", "work")
        git(cls.work, "commit", "-q", "--allow-empty", "-m", "base")
        git(cls.work, "worktree", "add", "-q", "-b", "feature/roadmap-x", str(cls.root))
        git(cls.work, "checkout", "-q", "-b", "feature/work")
        for tail, text in ((".md", F.brief()), (".audit.md", F.AUDIT), (".state.md", STATE)):
            cls.put(cls.work, cls.FULL[:-len(".md")] + tail, text)
        cls.put(cls.work, cls.RECORD, cls.RECORD_TEXT)
        git(cls.work, "add", "-A")
        git(cls.work, "commit", "-q", "-m", "brief")

    @staticmethod
    def put(top, rel, text):
        path = Path(top) / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def setUp(self):
        shutil.rmtree(str(self.root / "docs"), ignore_errors=True)

    def spec(self, source=None):
        head = "---\ntitle: x\n%s---\n" % ("source_intent: %s\n" % source if source else "")
        return self.put(self.work, self.SPEC, head + "\n# 주제 — 설계\n\n## 목표\n")

    def short(self, *extra):
        p = run(self.root, "short-brief", "--spec", str(self.work / self.SPEC), *extra)
        self.err = p.stderr
        return p.returncode, p.stdout

    def files(self):
        return sorted(p.relative_to(self.root).as_posix() for p in (self.root / "docs").rglob("*") if p.is_file())

    def text(self, rel):
        return (self.root / rel).read_text(encoding="utf-8")

    def test_from_an_intent_record(self):
        spec = self.spec(self.RECORD)
        git(self.work, "add", "--", str(spec))
        git(self.work, "commit", "-q", "--allow-empty", "-m", "설계", "--", str(spec))
        self.put(self.root, self.RECORD, self.RECORD_TEXT)
        self.assertEqual(self.short(), (0, "short-brief: CREATED %s\n" % self.BRIEF), self.err)
        stem = self.BRIEF[:-len(".md")]
        self.assertEqual(self.files(), [stem + ".audit.md", self.BRIEF, stem + ".state.md", self.RECORD])
        text = self.text(self.BRIEF)
        for want in ("첫 요청 글", "## 요청 속 제목", "끝 줄", "설계문서 %s 대로 한다" % self.SPEC):
            self.assertIn(want, text)
        self.assertNotIn("모델의 질문", text)    # 기록의 다른 절은 사용자의 말로 싣지 않는다
        p = run(self.root, "make", "--brief", self.BRIEF, "--spec", self.SPEC, "--branch", "feature/work", *Make.SAY,
                "--approval", "승인 — 이어서 리더, 로드맵 PR 머지까지", "--date", "2026-01-03")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        block = self.text(RM).splitlines()
        self.assertEqual(("- 항목: C1" in block, "- 발화: S1" in block), (True, True), block)   # 배정 번호 전부다

    def test_the_intent_record_is_read_from_the_work_branch(self):
        # 의도 기록은 작업 브랜치에만 있다 — 글만 싣고 기록 파일은 옮기지 않는다.
        self.spec(self.RECORD)
        self.assertEqual(self.short("--from", "feature/work")[0], 0, self.err)
        self.assertIn("첫 요청 글", self.text(self.BRIEF))
        self.assertNotIn(self.RECORD, self.files())

    def test_from_the_origin_file(self):
        self.spec()
        origin = self.put(self.root.parent, "origin.txt", "다른 요청\n")
        self.assertEqual(self.short("--origin", str(origin))[0], 0, self.err)
        self.assertIn("다른 요청", self.text(self.BRIEF))

    def test_the_intent_record_comes_before_the_origin_file(self):
        # 깨지면: 이 대화의 글이 의도 기록의 원문을 덮는다
        self.spec(self.RECORD)
        origin = self.put(self.root.parent, "origin.txt", "다른 요청\n")
        self.assertEqual(self.short("--from", "feature/work", "--origin", str(origin))[0], 0, self.err)
        text = self.text(self.BRIEF)
        self.assertEqual(("첫 요청 글" in text, "다른 요청" in text), (True, False), text)

    def test_a_record_without_an_original_falls_back_to_the_origin_file(self):
        bare = INTENT + "2026-01-01-bare-intent.md"
        self.put(self.root, bare, "---\ntype: intent-record\n---\n\n## 문답\n\n모델의 질문\n")
        self.spec(bare)
        origin = self.put(self.root.parent, "origin.txt", "다른 요청\n")
        self.assertEqual(self.short("--origin", str(origin))[0], 0, self.err)
        self.assertIn("다른 요청", self.text(self.BRIEF))
        self.assertIn("`## 원문` 절이 없거나 비었다", self.err)

    def test_an_empty_origin_file_is_refused(self):
        # 깨지면: 옮겨 적다 실패한 원문이 말없이 「원문을 찾지 못함」 이 된다
        self.spec()
        origin = self.put(self.root.parent, "origin.txt", " \n\n")
        rc, out = self.short("--origin", str(origin))
        self.assertEqual((rc, out[:len("short-brief: REFUSED ")], str(origin) in out), (3, "short-brief: REFUSED ", True), self.err)
        self.assertFalse((self.root / "docs").exists())

    def test_an_unclosed_head_is_refused(self):
        # 깨지면: `source_intent` 가 말없이 사라져, 있는 온전한 brief 대신 짧은 brief 가 생긴다
        self.put(self.work, self.SPEC, "---\nsource_intent: %s\n\n# 주제 — 설계\n" % self.FULL)
        rc, out = self.short("--from", "feature/work")
        self.assertEqual((rc, out[:len("short-brief: REFUSED ")]), (3, "short-brief: REFUSED "), self.err)
        self.assertFalse((self.root / "docs").exists())

    def test_without_an_original_says_so(self):
        self.spec()
        self.assertEqual(self.short()[0], 0, self.err)
        self.assertIn("원문을 찾지 못함", self.text(self.BRIEF))

    def test_an_original_the_brief_cannot_hold_is_refused(self):
        # 사용자의 글이 원문 번호 줄로 읽히면 번호가 늘어난다 — 고쳐 싣지 않고 멈춘다.
        self.spec()
        origin = self.put(self.root.parent, "origin.txt", "요청\n- **S2** 끼어든 줄\n")
        rc, out = self.short("--origin", str(origin))
        self.assertEqual((rc, out[:len("short-brief: REFUSED ")]), (1, "short-brief: REFUSED "), self.err)
        self.assertIn("원문 2째 줄", out)      # 어느 줄을 고칠지 사용자의 글 기준으로 말한다
        self.assertFalse((self.root / "docs").exists())

    def full_stem(self):
        return self.FULL[:-len(".md")]

    def test_a_full_brief_here_is_used(self):
        self.spec(self.FULL)
        for tail, text in ((".md", F.brief()), (".audit.md", F.AUDIT), (".state.md", STATE)):
            self.put(self.root, self.full_stem() + tail, text)
        before = F.digest(self.root / "docs")
        self.assertEqual(self.short(), (0, "short-brief: EXISTING %s\n" % self.FULL), self.err)
        self.assertEqual(F.digest(self.root / "docs"), before)

    def test_a_full_brief_on_the_work_branch_is_brought_here(self):
        self.spec(self.FULL)
        self.assertEqual(self.short("--from", "feature/work"), (0, "short-brief: EXISTING %s\n" % self.FULL), self.err)
        self.assertEqual(self.files(), [self.full_stem() + t for t in (".audit.md", ".md", ".state.md")])
        self.assertEqual([self.text(self.full_stem() + t) for t in (".md", ".audit.md", ".state.md")],
                         [F.brief(), F.AUDIT, STATE])
        p = self.make_from(self.FULL)
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        roadmap = p.stdout.splitlines()[0][len("single-roadmap: CREATED "):]
        p = subprocess.run([sys.executable, str(F.RS), "--roadmap-file", roadmap, "--json"], cwd=str(self.root),
                           capture_output=True, encoding="utf-8", env=ENV)
        rep = json.loads(p.stdout)
        self.assertEqual((rep["unassigned"], rep["orphans"], rep["format_errors"]), ([], [], []))   # brief 의 번호를 모두 배정했다
        self.assertEqual([b["branch"] for b in rep["blocks"]], ["feature/work"])

    def make_from(self, brief):
        """지금 설계문서를 작업 브랜치에 커밋하고 그 brief 로 로드맵을 만든다."""
        git(self.work, "add", "--", self.SPEC)
        git(self.work, "commit", "-q", "--allow-empty", "-m", "설계", "--", self.SPEC)
        return run(self.root, "make", "--brief", brief, "--spec", self.SPEC, "--branch", "feature/work", *Make.SAY,
                   "--approval", "승인 — 이어서 리더, 로드맵 PR 머지까지", "--date", "2026-01-03")

    def commit_work(self, files):
        for rel, text in files.items():
            self.put(self.work, rel, text)
        git(self.work, "add", "--", *files)
        git(self.work, "commit", "-q", "-m", "문서")

    def test_a_full_brief_without_a_state_file_gets_one(self):
        # 상태 파일보다 먼저 생긴 옛 이름의 brief — 깨지면: 사용자가 리더를 고른 뒤에 막힌다
        old = "docs/superpowers/interview/2026-01-01-old-interview"
        self.commit_work({old + ".md": F.brief().replace("type: context-brief", "type: interview-brief"),
                          old + ".audit.md": F.AUDIT})
        self.spec(old + ".md")
        self.assertEqual(self.short("--from", "feature/work"), (0, "short-brief: EXISTING %s.md\n" % old), self.err)
        self.assertIn(old + ".state.md", self.err)
        self.assertEqual(self.files(), [old + t for t in (".audit.md", ".md", ".state.md")])
        self.assertIn("type: context-state", self.text(old + ".state.md"))
        p = self.make_from(old + ".md")
        self.assertEqual(p.returncode, 0, p.stdout + p.stderr)

    def test_a_brief_that_already_made_a_roadmap_is_refused(self):
        # 깨지면: 설계문서에 `roadmap:` 줄과 승인을 커밋한 뒤에야 make 가 거절한다
        used = INTENT + "2026-01-01-used-context"
        self.commit_work({used + ".md": F.brief(), used + ".audit.md": F.AUDIT,
                          used + ".state.md": STATE + "\n## 생성 기록\n\n- %s\n" % RM})
        self.spec(used + ".md")
        self.put(self.root, RM, "앞선 로드맵\n")
        rc, out = self.short("--from", "feature/work")
        self.assertEqual((rc, out[:len("short-brief: REFUSED ")], RM in out), (1, "short-brief: REFUSED ", True), out + self.err)
        self.assertEqual(self.files(), [RM])

    def test_a_source_outside_the_repo_is_not_read(self):
        # 깨지면: 레포 밖 파일의 글이 짧은 brief 에 실려 PR 로 올라간다
        outside = self.put(self.root.parent, "x-context.md", self.RECORD_TEXT)
        for source in ("../x-context.md", str(outside)):
            with self.subTest(source):
                self.spec(source)
                rc, out = self.short("--from", "feature/work")
                self.assertEqual((rc, out[:len("short-brief: REFUSED ")]), (3, "short-brief: REFUSED "), self.err)
                self.assertFalse((self.root / "docs").exists())

    def test_a_link_committed_as_the_brief_is_not_read(self):
        link = INTENT + "2026-01-01-link-context.md"
        (self.work / link).symlink_to(self.work / self.FULL)
        git(self.work, "add", "--", link)
        git(self.work, "commit", "-q", "-m", "링크")
        self.spec(link)
        rc, out = self.short("--from", "feature/work")
        self.assertEqual((rc, "일반 파일이 아니다" in out), (3, True), out + self.err)
        self.assertFalse((self.root / "docs").exists())

    def test_a_brief_nowhere_is_unreadable(self):
        self.spec(INTENT + "2026-01-01-gone-context.md")
        for extra in ((), ("--from", "feature/work"), ("--from", "feature/none")):
            with self.subTest(extra):
                rc, out = self.short(*extra)
                self.assertEqual((rc, out[:len("short-brief: REFUSED ")]), (3, "short-brief: REFUSED "), self.err)
                self.assertFalse((self.root / "docs").exists())

    def test_a_missing_sibling_brings_nothing(self):
        # brief 는 있는데 audit 가 어디에도 없으면 나머지도 옮기지 않는다.
        lone = INTENT + "2026-01-01-lone-context.md"
        self.put(self.work, lone, F.brief())
        git(self.work, "add", "--", lone)
        git(self.work, "commit", "-q", "-m", "lone")
        self.spec(lone)
        self.assertEqual(self.short("--from", "feature/work")[0], 3, self.err)
        self.assertFalse((self.root / "docs").exists())

    def test_a_taken_name_is_left_alone(self):
        self.spec()
        self.put(self.root, self.BRIEF, "남의 글\n")
        rc, out = self.short()
        self.assertEqual((rc, self.BRIEF in out), (1, True), out + self.err)
        self.assertEqual((self.files(), self.text(self.BRIEF)), ([self.BRIEF], "남의 글\n"))

    def test_a_failed_write_leaves_nothing(self):
        # 파일 크기 상한을 걸어 셋 가운데 가장 큰 brief 를 쓰다 실패하게 한다.
        self.spec()
        origin = self.put(self.root.parent, "origin.txt", "긴 요청 " * 2000)
        p = subprocess.run([sys.executable, str(SR), "--root", str(self.root), "short-brief", "--spec",
                            str(self.work / self.SPEC), "--origin", str(origin)], capture_output=True, encoding="utf-8",
                           env=ENV, preexec_fn=lambda: resource.setrlimit(resource.RLIMIT_FSIZE, (4096, 4096)))
        self.assertEqual((p.returncode, p.stdout[:len("short-brief: REFUSED ")]), (1, "short-brief: REFUSED "), p.stderr)
        self.assertFalse((self.root / "docs").exists())


class LinkSpec(unittest.TestCase):
    HEAD = "---\ntitle: x\nsource_intent: docs/a-intent.md\n"
    BODY = "---\n\n# 주제\n\nroadmap: 본문의 줄\n"
    LINE = "roadmap: %s\n" % RM

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.root = Path(os.path.realpath(tmp.name))
        git(cls.root, "init", "-q")

    def link(self, text, roadmap=RM):
        """그 글의 설계문서에 줄을 더하고 (종료 코드, 첫 줄, 그 뒤의 글)."""
        spec = self.root / "s-design.md"
        spec.write_bytes(text.encode("utf-8"))
        p = run(self.root, "link-spec", "--spec", "s-design.md", "--roadmap", roadmap)
        return p.returncode, (p.stdout.splitlines() or [p.stderr])[0], spec.read_bytes().decode("utf-8")

    def test_adds_one_line_to_the_head(self):
        self.assertEqual(self.link(self.HEAD + self.BODY),
                         (0, "spec-link: ADDED", self.HEAD + self.LINE + self.BODY))

    def test_a_document_without_a_head_gets_one(self):
        self.assertEqual(self.link("# 주제\n"), (0, "spec-link: ADDED", "---\n" + self.LINE + "---\n\n# 주제\n"))

    def test_the_same_value_is_present(self):
        text = self.HEAD + self.LINE + self.BODY
        self.assertEqual(self.link(text), (0, "spec-link: PRESENT", text))

    def test_another_value_is_refused(self):
        text = self.HEAD + "roadmap: docs/other/roadmap.md\n" + self.BODY
        rc, line, after = self.link(text)
        self.assertEqual((rc, line[:len("spec-link: REFUSED ")], after), (1, "spec-link: REFUSED ", text))
        self.assertIn("docs/other/roadmap.md", line)

    def test_an_unclosed_head_is_unreadable(self):
        rc, line, after = self.link(self.HEAD)
        self.assertEqual((rc, line[:len("spec-link: REFUSED ")], after), (3, "spec-link: REFUSED ", self.HEAD))

    def test_a_roadmap_outside_the_repo_is_usage(self):
        for bad in ("/abs/roadmap.md", "../x/roadmap.md"):
            with self.subTest(bad):
                self.assertEqual(self.link(self.HEAD + self.BODY, bad)[0::2], (2, self.HEAD + self.BODY))


class Release(unittest.TestCase):
    """임시 원격(bare)과 클론 하나. 원격과 클론은 한 번 세우고, 작업 worktree 와 로드맵용 worktree 는 케이스마다 새로 단다."""
    STATE_FILE = INTENT + "2026-01-02-topic-context.state.md"
    NEW_STATE = STATE + "\n## 분해안\n\n표\n"
    ENV = dict(ENV, GIT_AUTHOR_NAME="t", GIT_AUTHOR_EMAIL="t@example.invalid", GIT_COMMITTER_NAME="t",
               GIT_COMMITTER_EMAIL="t@example.invalid", CLAUDE_CODE_SESSION_ID="session-aaaa1111")

    @classmethod
    def setUpClass(cls):
        tmp = tempfile.TemporaryDirectory()
        cls.addClassCleanup(tmp.cleanup)
        cls.t = Path(os.path.realpath(tmp.name))
        cls.main, cls.work, cls.rm = cls.t / "main", cls.t / "work", cls.t / "rm"
        init_bare(cls.t / "o.git")
        git(cls.t, "clone", "-q", str(cls.t / "o.git"), "main")
        git(cls.main, "checkout", "-q", "-B", "trunk")
        cls.commit(cls.main, cls.STATE_FILE, STATE)
        git(cls.main, "branch", "feature/work")
        cls.commit(cls.main, cls.STATE_FILE, cls.NEW_STATE)
        cls.commit(cls.main, "only-default.md", "x\n")
        git(cls.main, "push", "-q", "origin", "trunk")
        git(cls.main, "remote", "set-head", "origin", "--auto")
        cls.start = git(cls.main, "rev-parse", "feature/work").strip()

    @staticmethod
    def commit(top, rel, text):
        ShortBrief.put(top, rel, text)
        git(top, "add", "--", rel)
        git(top, "commit", "-q", "-m", rel)

    def setUp(self):
        git(self.main, "branch", "-f", "feature/work", self.start)
        git(self.main, "worktree", "add", "-q", str(self.work), "feature/work")
        self.addCleanup(self.drop, self.work)
        git(self.main, "worktree", "add", "-q", "-B", "feature/roadmap-x", str(self.rm), "trunk")
        self.addCleanup(self.drop, self.rm)

    def drop(self, path):
        if path.exists():
            git(self.main, "worktree", "remove", "--force", str(path))

    def release(self, *extra):
        p = run(self.work, "release", "--branch", "feature/work", *extra, env=self.ENV)
        self.err = p.stderr
        return p.returncode, p.stdout.rstrip("\n")

    def head(self):
        """작업 worktree 가 쥔 브랜치의 전체 이름. 떨어진 HEAD 면 빈 글자."""
        p = subprocess.run(["git", "symbolic-ref", "-q", "HEAD"], cwd=str(self.work), env=ENV, capture_output=True,
                           encoding="utf-8")
        return p.stdout.strip()

    def tip(self):
        return git(self.main, "rev-parse", "refs/heads/feature/work").strip()

    def test_lets_go_and_the_branch_can_move_to_a_new_worktree(self):
        self.assertEqual(self.release(), (0, "release: DONE"), self.err)
        self.assertEqual((self.head(), self.tip()), ("", self.start))
        self.assertEqual(self.release(), (0, "release: DONE"), self.err)      # 다시 불러도 같다
        new = self.t / "epic"
        git(self.work, "worktree", "add", "-q", str(new), "feature/work")
        self.addCleanup(self.drop, new)
        ledger = [sys.executable, str(F.SCRIPTS / "conductor_ledger.py"), "--root", str(self.work)]
        for args in (("claim",), ("cleanup", "--path", str(new))):
            p = subprocess.run(ledger + [args[0], "--roadmap", RM, "--session", "session-aaaa1111", *args[1:]],
                               cwd=str(self.work), env=self.ENV, capture_output=True, encoding="utf-8")
            self.assertEqual(p.returncode, 0, p.stdout + p.stderr)
        self.assertFalse(new.exists())

    def test_uncommitted_files_keep_the_branch(self):
        (self.work / self.STATE_FILE).write_text("고침\n", encoding="utf-8")
        (self.work / "새 파일.txt").write_text("x\n", encoding="utf-8")
        rc, out = self.release("--roadmap-worktree", str(self.rm))
        self.assertEqual((rc, out[:len("release: KEPT ")]), (1, "release: KEPT "), self.err)
        self.assertEqual((self.STATE_FILE in out, "새 파일.txt" in out, len(out.splitlines())), (True, True, 1), out)
        self.assertEqual((self.head(), self.rm.exists()), ("refs/heads/feature/work", True))

    def test_state_file_follows_the_default_branch(self):
        self.assertEqual(self.release("--state", self.STATE_FILE), (0, "release: DONE"), self.err)
        self.assertEqual(self.head(), "")
        self.assertEqual(git(self.main, "show", "feature/work:" + self.STATE_FILE), self.NEW_STATE)
        self.assertEqual(git(self.main, "diff", "--name-only", self.start, "feature/work").split(), [self.STATE_FILE])
        self.assertEqual(git(self.main, "rev-parse", "feature/work^").strip(), self.start)
        self.assertEqual(git(self.work, "status", "--porcelain"), "")

    def test_a_tag_with_the_same_name_does_not_keep_the_branch(self):
        # 깨지면: 놓지 않았는데 DONE 을 내어 리더가 에픽 worktree 를 만들지 못한다
        git(self.main, "tag", "feature/work", "refs/heads/feature/work")
        self.addCleanup(git, self.main, "tag", "-d", "feature/work")
        self.assertEqual(self.release(), (0, "release: DONE"), self.err)
        self.assertEqual(self.head(), "")

    def test_nothing_to_align_makes_no_commit(self):
        # 기본 브랜치에 없는 것 · 작업 브랜치에 없는 것
        for state in ("docs/none.state.md", "only-default.md"):
            with self.subTest(state):
                self.assertEqual(self.release("--state", state), (0, "release: DONE"), self.err)
                self.assertEqual((self.head(), self.tip()), ("", self.start))
                git(self.work, "switch", "-q", "feature/work")

    def test_unknown_default_branch_keeps_the_branch(self):
        git(self.main, "remote", "set-head", "origin", "--delete")
        self.addCleanup(git, self.main, "remote", "set-head", "origin", "--auto")
        rc, out = self.release("--state", self.STATE_FILE)
        self.assertEqual((rc, out[:len("release: KEPT ")]), (3, "release: KEPT "), self.err)
        self.assertEqual((self.head(), self.tip()), ("refs/heads/feature/work", self.start))

    def test_a_failed_align_commit_keeps_the_branch(self):
        hook = self.main / ".git/hooks/pre-commit"
        hook.parent.mkdir(exist_ok=True)
        hook.write_text("#!/bin/sh\necho 막음 >&2\nexit 1\n", encoding="utf-8")
        hook.chmod(0o755)
        self.addCleanup(hook.unlink)
        rc, out = self.release("--state", self.STATE_FILE)
        self.assertEqual((rc, out[:len("release: KEPT ")], "막음" in out), (1, "release: KEPT ", True), out + self.err)
        self.assertEqual((self.head(), self.tip()), ("refs/heads/feature/work", self.start))
        self.assertEqual(git(self.work, "status", "--porcelain"), "")

    def test_a_clean_roadmap_worktree_is_removed(self):
        self.assertEqual(self.release("--roadmap-worktree", str(self.rm)), (0, "release: DONE"), self.err)
        self.assertNotIn("worktree %s\n" % self.rm, git(self.main, "worktree", "list", "--porcelain"))
        self.assertIn("feature/roadmap-x", git(self.main, "branch"))

    def test_ignored_files_of_the_roadmap_worktree_are_named_before_it_goes(self):
        exclude = self.main / ".git/info/exclude"
        exclude.parent.mkdir(exist_ok=True)
        self.addCleanup(exclude.write_text, exclude.read_text(encoding="utf-8") if exclude.exists() else "", encoding="utf-8")
        exclude.write_text("*.env\n", encoding="utf-8")
        (self.rm / ".env").write_text("x\n", encoding="utf-8")
        p = run(self.work, "release", "--branch", "feature/work", "--roadmap-worktree", str(self.rm),
                env=self.failing_git("worktree remove", "remove broken"))
        self.assertEqual((p.returncode, self.rm.exists(), ".env" in p.stderr), (0, True, True), p.stdout + p.stderr)   # 지우기 앞에 보인다
        self.assertEqual(self.release("--roadmap-worktree", str(self.rm)), (0, "release: DONE"), self.err)
        self.assertEqual((self.rm.exists(), ".env" in self.err), (False, True), self.err)

    def test_nothing_at_the_roadmap_worktree_path_is_said_in_the_verdict(self):
        # 깨지면: 경로를 잘못 적어 진짜 로드맵 worktree 가 남았는데 다 치운 것으로 읽힌다
        gone = self.t / "typo"
        rc, out = self.release("--roadmap-worktree", str(gone))
        self.assertEqual((rc, out[:len("release: DONE ")], len(out.splitlines())), (0, "release: DONE ", 1), out)
        self.assertEqual(("지운 것이 없다" in out, str(gone) in out), (True, True), out)
        self.assertEqual((self.head(), self.rm.exists()), ("", True))

    def inside(self):
        """작업 worktree 안쪽에 단 로드맵용 worktree. 이 레포는 `.claude/` 를 무시하지 않는다."""
        path = self.work / ".claude/worktrees/roadmap y"
        git(self.main, "worktree", "add", "-q", "-B", "feature/roadmap-y", str(path), "trunk")
        self.addCleanup(self.drop, path)
        return path

    def test_a_roadmap_worktree_inside_this_one_is_not_a_change(self):
        path = self.inside()
        self.assertEqual(self.release("--roadmap-worktree", str(path)), (0, "release: DONE"), self.err)
        self.assertEqual((self.head(), path.exists()), ("", False))

    def test_what_lies_beside_an_inner_worktree_is_still_a_change(self):
        path = self.inside()
        beside = path.parent
        (beside / "left.txt").write_text("x\n", encoding="utf-8")
        git(beside, "init", "-q", "other")                       # 등록되지 않은 안쪽 저장소
        git(beside / "other", "commit", "-q", "--allow-empty", "-m", "x")
        rc, out = self.release("--roadmap-worktree", str(path))
        self.assertEqual((rc, out[:len("release: KEPT ")]), (1, "release: KEPT "), self.err)
        self.assertEqual(("worktrees/left.txt" in out, "worktrees/other/" in out, path.name in out), (True, True, False), out)
        self.assertEqual((self.head(), path.exists()), ("refs/heads/feature/work", True))

    @unittest.skipIf(os.geteuid() == 0, "root 는 폴더 권한에 막히지 않는다")
    def test_a_roadmap_worktree_that_cannot_be_looked_at_is_not_called_missing(self):
        # 깨지면: 있는 worktree 를 없다고 말해, 남은 자리를 아무도 치우지 않는다
        shut = self.t / "shut"
        shut.mkdir()
        shut.chmod(0)
        self.addCleanup(shut.chmod, 0o700)
        rc, out = self.release("--roadmap-worktree", str(shut / "rm"))
        self.assertEqual((rc, out[:len("release: DONE ")]), (0, "release: DONE "), out)
        self.assertEqual((str(shut / "rm") in out, "아무것도 없" in out), (True, False), out)

    def failing_git(self, words, said):
        """그 낱말이 든 git 명령만 실패하는 환경."""
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        fake = Path(tmp.name) / "git"
        fake.write_text('#!/bin/sh\ncase " $* " in *" %s "*) echo "%s" >&2; exit 1 ;; esac\nexec "%s" "$@"\n'
                        % (words, said, shutil.which("git")), encoding="utf-8")
        fake.chmod(0o755)
        return dict(self.ENV, PATH="%s%s%s" % (tmp.name, os.pathsep, self.ENV["PATH"]))

    def test_a_lock_taken_off_before_a_failed_removal_is_told(self):
        # 깨지면: 잠겨 있던 worktree 가 잠금 없이 남았는데 그 사실을 아무도 모른다
        done = subprocess.Popen([sys.executable, "-c", ""])     # 끝난 프로세스의 pid — 죽은 주인의 잠금
        done.wait()
        git(self.main, "worktree", "lock", "--reason",
            "claude agent agent-x (pid %d start Thu Jan  1 00:00:00 2026)" % done.pid, str(self.rm))
        p = run(self.work, "release", "--branch", "feature/work", "--roadmap-worktree", str(self.rm),
                env=self.failing_git("worktree remove", "remove broken"))
        self.assertEqual((p.returncode, p.stdout[:len("release: DONE ")]), (0, "release: DONE "), p.stdout + p.stderr)
        self.assertEqual(("remove broken" in p.stdout, "잠금은 풀" in p.stdout), (True, True), p.stdout)
        self.assertNotIn("\nlocked", git(self.main, "worktree", "list", "--porcelain"))
        p = run(self.work, "release", "--branch", "feature/work", "--roadmap-worktree", str(self.rm),
                env=self.failing_git("worktree remove", "remove broken"))
        self.assertEqual(("remove broken" in p.stdout, "잠금은 풀" in p.stdout), (True, False), p.stdout)     # 풀 잠금이 없었다

    def test_an_unreadable_worktree_list_is_told_and_nothing_is_let_go(self):
        path = self.inside()
        p = run(self.work, "release", "--branch", "feature/work", env=self.failing_git("worktree list", "list broken"))
        self.assertEqual((p.returncode, p.stdout[:len("release: KEPT ")]), (1, "release: KEPT "), p.stderr)
        self.assertIn(path.name, p.stdout)
        self.assertIn("list broken", p.stderr)       # 깨지면: 안쪽 worktree 때문에 놓지 못한 까닭이 보이지 않는다
        self.assertEqual(self.head(), "refs/heads/feature/work")

    def test_a_roadmap_worktree_holding_another_worktree_stays(self):
        exclude = self.main / ".git/info/exclude"
        exclude.parent.mkdir(exist_ok=True)
        self.addCleanup(exclude.write_text, exclude.read_text(encoding="utf-8") if exclude.exists() else "", encoding="utf-8")
        exclude.write_text("inner/\n*.keep\n", encoding="utf-8")     # 두 worktree 모두 git 이 보기에 깨끗하다
        inner = self.rm / "inner"
        git(self.main, "worktree", "add", "-q", "--detach", str(inner), "trunk")
        self.addCleanup(self.drop, inner)
        (inner / "log.keep").write_text("x\n", encoding="utf-8")
        rc, out = self.release("--roadmap-worktree", str(self.rm))
        self.assertEqual((rc, out[:len("release: DONE ")], str(inner) in out), (0, "release: DONE ", True), out)
        self.assertEqual((self.head(), (inner / "log.keep").exists()), ("", True))
        self.assertIn("worktree %s\n" % self.rm, git(self.main, "worktree", "list", "--porcelain"))

    def test_a_roadmap_worktree_that_cannot_go_is_named(self):
        (self.rm / "left.txt").write_text("x\n", encoding="utf-8")
        for path in (self.rm, self.work, self.main):     # 남은 변경 · 지금 선 자리 · 본 checkout
            with self.subTest(path):
                rc, out = self.release("--roadmap-worktree", str(path))
                self.assertEqual((rc, out[:len("release: DONE ")], str(path) in out), (0, "release: DONE ", True), out)
                self.assertEqual((self.head(), path.exists()), ("", True))


if __name__ == "__main__":
    unittest.main()
