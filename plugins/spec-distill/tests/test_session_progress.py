#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""session_progress.py — 압축 직후 이 세션의 끝나지 않은 진행 파일을 찾아 알리는 글.

임시 git 레포 하나를 나눠 쓴다. 테스트마다 `.git` 만 남기고 비운 뒤 필요한 파일을 놓는다.
Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_session_progress.py
"""
from __future__ import annotations

import contextlib
import io
import os
import shutil
import subprocess
import sys
import tempfile
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import session_progress as sp  # noqa: E402

SID = "aaaaaaaa-1111-2222-3333-444444444444"
OTHER = "bbbbbbbb-1111-2222-3333-444444444444"
NEW_DIR = "docs/superpowers/intent"
OLD_DIR = "docs/superpowers/interview"


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return path


def head(session, kind="context-state"):
    return "---\ntype: {0}\nsession_id: {1}\n---\n\n본문\n".format(kind, session)


class SessionProgress(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = Path(os.path.realpath(tempfile.mkdtemp()))
        cls.addClassCleanup(shutil.rmtree, str(cls.tmp), True)
        conf = cls.tmp / "conf"
        conf.mkdir()
        clean = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
        clean.update(CLAUDE_CONFIG_DIR=str(conf), GIT_CONFIG_GLOBAL=os.devnull, GIT_CONFIG_NOSYSTEM="1")
        env = mock.patch.dict(os.environ, clean, clear=True)   # 개발자의 사용자 설정과 git 환경이 새지 않게
        env.start()
        cls.addClassCleanup(env.stop)
        cls.repo = cls.tmp / "작업 폴더" / "repo"
        cls.repo.mkdir(parents=True)
        cls.git("init", "-q", "-b", "trunk")
        cls.git("commit", "-q", "--allow-empty", "-m", "init")
        cls.git("update-ref", "refs/remotes/origin/trunk", "HEAD")
        cls.git("symbolic-ref", "refs/remotes/origin/HEAD", "refs/remotes/origin/trunk")
        cls.base = cls.git("rev-parse", "HEAD").strip()

    @classmethod
    def git(cls, *args):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid",
                               "-c", "commit.gpgsign=false", *args],
                              cwd=str(cls.repo), check=True, capture_output=True, text=True).stdout

    def setUp(self):
        for entry in self.repo.iterdir():
            if entry.name == ".git":
                continue
            if entry.is_dir() and not entry.is_symlink():
                shutil.rmtree(str(entry))
            else:
                entry.unlink()
        self.root = self.repo / ".claude" / "spec-distill"

    def review(self, name, session):
        write(self.root / ".docreview" / name / "reviewing-by", session + "\n")
        return write(self.root / ".docreview" / name / "docreview-state.md", "---\nround: 1\n---\n")

    def conducting(self, name, session):
        write(self.root / "conductor" / name / "conducting-by", session + "\n")
        return write(self.root / "conductor" / name / "machine.md", "기계 상태\n")

    def put_three_kinds(self):
        self.own_state = write(self.repo / NEW_DIR / "2026-12-23-t-context.state.md", head(SID))
        self.own_ledger = self.review("t-design", SID)
        self.own_machine = self.conducting("t-roadmap", SID)

    def notice(self, **extra):
        return sp.notice(dict({"session_id": SID, "cwd": str(self.repo)}, **extra))

    def test_reports_three_kinds_with_absolute_paths(self):
        self.put_three_kinds()
        text = sp.notice({"session_id": SID, "cwd": str(self.repo)})
        for label, path in (("컨텍스트 쌓기", self.own_state), ("문서 리뷰", self.own_ledger),
                            ("로드맵 지휘", self.own_machine)):
            self.assertIn("- {0}: {1}".format(label, path), text)
            self.assertTrue(os.path.isabs(str(path)))
        self.assertIn("확인하지 못했다", text)

    def test_silent_when_finished_or_foreign(self):
        write(self.repo / NEW_DIR / "2026-12-22-done-context.state.md", head(SID))
        write(self.repo / NEW_DIR / "2026-12-22-done-context.md", "---\ntype: context-brief\n---\n")
        write(self.repo / NEW_DIR / "2026-12-23-theirs-context.state.md", head(OTHER))
        self.review("theirs-design", OTHER)
        self.conducting("theirs-roadmap", OTHER)
        write(self.root / ".docreview" / "closed-design" / "docreview-state.md", "---\nround: 1\n---\n")
        self.assertIsNone(self.notice())

    def test_finished_field_wins_over_the_brief(self):
        """머리의 `finished` 가 `no` 면 결과 문서가 있어도 알리고, `yes` 면 결과 문서가 없어도 알리지 않는다."""
        folder = self.repo / NEW_DIR
        going = write(folder / "2026-12-29-going-context.state.md", head(SID).replace("\n---\n", "\nfinished: no\n---\n", 1))
        write(folder / "2026-12-29-going-context.md", "---\ntype: context-brief\n---\n")
        write(folder / "2026-12-29-done-context.state.md", head(SID).replace("\n---\n", "\nfinished: yes\n---\n", 1))
        self.assertEqual(self.lines_for(self.notice() or "", "컨텍스트 쌓기"), ["- 컨텍스트 쌓기: {0}".format(going)])

    def test_silent_for_subagent(self):
        self.put_three_kinds()
        self.assertIsNone(self.notice(agent_id="ad4aa916d694a8f4c"))

    def test_links_not_reported(self):
        """`put_three_kinds` 와 같은 내용을 링크로 놓는다 — 보통 파일이면 알린다는 짝은 첫 테스트다."""
        away = self.repo / "away"
        state = write(away / "s.md", head(SID))
        (self.repo / NEW_DIR).mkdir(parents=True)
        (self.repo / NEW_DIR / "2026-12-23-t-context.state.md").symlink_to(state)
        write(away / "intent" / "2026-12-23-u-interview.state.md", head(SID, "interview-state"))
        (self.repo / OLD_DIR).symlink_to(away / "intent")
        ledger = self.review("linked-ledger", SID)
        ledger.unlink()
        ledger.symlink_to(write(away / "ledger.md", "---\nround: 1\n---\n"))
        write(away / "folder" / "reviewing-by", SID + "\n")
        write(away / "folder" / "docreview-state.md", "---\nround: 1\n---\n")
        (self.root / ".docreview" / "linked-folder").symlink_to(away / "folder")
        machine = self.conducting("linked-machine", SID)
        machine.unlink()
        machine.symlink_to(write(away / "machine.md", "기계 상태\n"))
        marker = self.review("linked-marker", SID).with_name("reviewing-by")
        marker.unlink()
        marker.symlink_to(write(away / "marker", SID + "\n"))
        self.assertIsNone(self.notice())

    def test_linked_state_root_not_reported(self):
        self.put_three_kinds()
        self.own_state.unlink()
        self.root.rename(self.repo / "away")
        self.root.symlink_to(self.repo / "away")
        self.assertIsNone(self.notice())

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한에 막히지 않는다")
    def test_linked_places_are_not_opened(self):
        """찾는 자리 자체가 링크면 열지 않는다 — 열었다면 읽지 못한 자리로 알렸을 폴더를 가리키게 둔다."""
        closed = self.repo / "away"
        closed.mkdir()
        closed.chmod(0)
        self.addCleanup(closed.chmod, 0o755)
        for place in (self.repo / OLD_DIR, self.root / ".docreview", self.root / "conductor"):
            place.parent.mkdir(parents=True, exist_ok=True)
            place.symlink_to(closed)
        self.assertIsNone(self.notice())

    def test_wrong_kind_or_unreadable_session(self):
        folder = self.repo / NEW_DIR
        write(folder / "2026-12-23-seed-context.state.md", head(SID, "intent-seed"))
        write(folder / "2026-12-23-bare-context.state.md", "session_id: {0}\n".format(SID))
        write(folder / "2026-12-23-nosession-context.state.md", "---\ntype: context-state\n---\n")
        (folder / "2026-12-23-bytes-context.state.md").write_bytes(head(SID).encode("utf-8") + b"\xff\xfe")
        self.assertIsNone(self.notice())

    def test_marker_without_file(self):
        self.review("t-design", SID).unlink()
        self.conducting("t-roadmap", SID).unlink()
        self.assertIsNone(self.notice())

    def test_old_names(self):
        old = write(self.repo / OLD_DIR / "2026-12-01-t-interview.state.md", head(SID, "interview-state"))
        self.assertIn("- 컨텍스트 쌓기: {0}".format(old), self.notice() or "")

    def test_payload_session_wins_over_env(self):
        self.put_three_kinds()
        theirs = write(self.repo / NEW_DIR / "2026-12-23-theirs-context.state.md", head(OTHER))
        ledger = self.review("theirs-design", OTHER)
        with mock.patch.dict(os.environ, {"CLAUDE_CODE_SESSION_ID": OTHER, "DEVBREW_SPEC_DISTILL_SESSION_ID": OTHER}):
            text = self.notice()
        for path in (self.own_state, self.own_ledger, self.own_machine):
            self.assertIn(str(path), text)
        for path in (theirs, ledger):
            self.assertNotIn(str(path), text)

    def test_missing_or_bad_session(self):
        self.put_three_kinds()
        env = {"CLAUDE_CODE_SESSION_ID": SID, "DEVBREW_SPEC_DISTILL_SESSION_ID": SID}   # 환경변수로 대신하지 않는다
        for bad in ({}, {"session_id": "bad id!"}, {"session_id": 12345678}, {"session_id": SID + "\n"}):
            with self.subTest(bad=bad), mock.patch.dict(os.environ, env):
                text = sp.notice(dict(bad, cwd=str(self.repo)))
                self.assertEqual(len(text.splitlines()), 1)
                self.assertIn("세션 번호", text)
                self.assertIn("확인하지 못했다", text)
                self.assertNotIn(str(self.repo), text)
                self.assertIsNone(sp.notice(dict(bad, cwd=str(self.repo), agent_id="ad4aa916d694a8f4c")))

    def test_missing_cwd(self):
        for bad in ({}, {"cwd": None}, {"cwd": str(self.repo / "없는 폴더")}):
            with self.subTest(bad=bad):
                text = sp.notice(dict(bad, session_id=SID))
                self.assertEqual(len(text.splitlines()), 1)
                self.assertIn("작업 폴더", text)
                self.assertIn("확인하지 못했다", text)

    def lines_for(self, text, label):
        return [line for line in text.splitlines() if line.startswith("- {0}: ".format(label))]

    def put_repo_settings(self, text):
        """기본 브랜치의 `.devbrew.md` 를 text 로 둔다. 끝나면 되돌린다."""
        self.addCleanup(self.git, "update-ref", "refs/remotes/origin/trunk", self.base)
        self.addCleanup(self.git, "reset", "-q", "--hard", self.base)
        write(self.repo / ".devbrew.md", text)
        self.git("add", ".devbrew.md")
        self.git("commit", "-q", "-m", "settings")
        self.git("update-ref", "refs/remotes/origin/trunk", "HEAD")

    def break_repo_settings(self):
        self.put_repo_settings("---\nSECRETNAME\n---\n")   # `키: 값` 꼴이 아닌 줄 — 해결자의 사유 글이 그 줄을 옮긴다

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한에 막히지 않는다")
    def test_unreadable_place(self):
        machine = self.conducting("t-roadmap", SID)
        self.review("SECRETNAME-0000", SID)
        place = self.root / ".docreview"
        place.chmod(0)
        self.addCleanup(place.chmod, 0o755)
        text = self.notice()
        self.assertEqual(self.lines_for(text, "로드맵 지휘"), ["- 로드맵 지휘: {0}".format(machine)])
        [line] = self.lines_for(text, "문서 리뷰")
        self.assertIn("확인하지 못했다", line)
        self.assertIn("EACCES", line)
        self.assertNotIn("SECRETNAME", text)

    def test_broken_repo_settings(self):
        self.break_repo_settings()
        write(self.repo / NEW_DIR / "2026-12-23-SECRETNAME-context.state.md", head(SID))
        ledger, machine = self.review("t-design", SID), self.conducting("t-roadmap", SID)
        text = self.notice()
        [line] = self.lines_for(text, "컨텍스트 쌓기")
        self.assertIn("확인하지 못했다", line)
        self.assertIn("레포 설정", line)
        self.assertNotIn("SECRETNAME", text)
        self.assertEqual(self.lines_for(text, "문서 리뷰"), ["- 문서 리뷰: {0}".format(ledger)])
        self.assertEqual(self.lines_for(text, "로드맵 지휘"), ["- 로드맵 지휘: {0}".format(machine)])

    def test_only_unread_has_no_unfinished_claim(self):
        self.break_repo_settings()
        text = self.notice()
        self.assertEqual(len(self.lines_for(text, "컨텍스트 쌓기")), 1)
        self.assertNotIn("끝났다는 표시가 없는", text)

    def test_git_gives_no_answer(self):
        """레포 안인데 git 이 실패하면 하위 폴더를 레포 자리로 여겨 조용히 넘기지 않는다."""
        self.put_three_kinds()
        self.review("SECRETNAME-design", SID)
        fake = self.repo / "bin" / "git"
        calls = self.repo / "calls"
        write(fake, "#!/bin/sh\necho x >> '{0}'\nexit 128\n".format(calls)).chmod(0o755)
        with mock.patch.dict(os.environ, {"PATH": str(fake.parent) + os.pathsep + os.environ["PATH"]}):
            text = self.notice(cwd=str(self.repo / "docs" / "superpowers"))
        self.assertIsNotNone(text)
        for label in ("컨텍스트 쌓기", "문서 리뷰", "로드맵 지휘"):
            [line] = self.lines_for(text, label)
            self.assertIn("확인하지 못했다", line)
            self.assertIn("git", line)
        self.assertNotIn("끝났다는 표시가 없는", text)
        self.assertNotIn("SECRETNAME", text)
        self.assertNotIn(str(self.repo), text)
        self.assertEqual(calls.read_text(encoding="utf-8").count("x"), 1)   # 멈춘 git 을 거듭 기다리지 않는다

    def test_plain_folder_outside_git(self):
        # TMPDIR 이 레포 안일 수 있어 `/tmp` 아래에 이름이 겹치지 않는 폴더를 만든다.
        plain = Path(os.path.realpath(tempfile.mkdtemp(dir="/tmp")))
        self.addCleanup(shutil.rmtree, str(plain), True)
        self.assertFalse([d for d in (plain, *plain.parents) if (d / ".git").exists()], "준비물이 git 안이다")
        self.root = plain / ".claude" / "spec-distill"
        state = write(plain / NEW_DIR / "2026-12-23-t-context.state.md", head(SID))
        ledger, machine = self.review("t-design", SID), self.conducting("t-roadmap", SID)
        with contextlib.redirect_stderr(io.StringIO()):
            text = self.notice(cwd=str(plain))
        self.assertEqual(text.splitlines()[1:], ["- 로드맵 지휘: {0}".format(machine), "- 문서 리뷰: {0}".format(ledger),
                                                 "- 컨텍스트 쌓기: {0}".format(state)])

    def test_same_folder_reported_once(self):
        """레포 설정이 새 의도 폴더를 옛 기본 폴더로 정하면 두 자리가 한 폴더다."""
        self.put_repo_settings("---\nintent_dir: {0}/\n---\n".format(OLD_DIR))
        state = write(self.repo / OLD_DIR / "2026-12-23-t-context.state.md", head(SID))
        self.assertEqual(self.lines_for(self.notice(), "컨텍스트 쌓기"), ["- 컨텍스트 쌓기: {0}".format(state)])

    def test_path_characters(self):
        self.put_three_kinds()   # 레포 경로에 공백과 한글이 있다
        write(self.repo / NEW_DIR / "a\nb-context.state.md", head(SID))
        self.review("it's-design", SID)
        text = self.notice()
        self.assertIn("작업 폴더", str(self.own_state))
        for path in (self.own_state, self.own_ledger, self.own_machine):
            self.assertIn(str(path), text)
        self.assertNotIn("it's", text)
        self.assertEqual(len(text.splitlines()), 4)

    def test_many_of_one_kind(self):
        ledgers = [self.review(name, SID) for name in ("c-design", "a-design", "b-design")]
        for name in ("z", "m", "q", "b"):
            write(self.repo / NEW_DIR / (name + "-context.state.md"), head(SID))
        text = self.notice()
        self.assertEqual(self.lines_for(text, "문서 리뷰"), ["- 문서 리뷰: {0}".format(p) for p in sorted(ledgers)])
        self.assertEqual(self.lines_for(text, "컨텍스트 쌓기"),
                         ["- 컨텍스트 쌓기: {0}/{1}/{2}-context.state.md".format(self.repo, NEW_DIR, n) for n in "bmqz"])
        self.assertEqual(self.notice(), text)

    def test_subdir_and_linked_worktree(self):
        self.put_three_kinds()
        tree = self.tmp / "linked tree"
        self.git("worktree", "add", "-q", "--detach", str(tree))
        self.addCleanup(self.git, "worktree", "remove", "--force", str(tree))
        state = write(tree / NEW_DIR / "2026-12-23-w-context.state.md", head(SID))
        text = self.notice(cwd=str(tree / "docs" / "superpowers"))
        for path in (state, self.own_ledger, self.own_machine):
            self.assertIn(str(path), text)
        self.assertNotIn(str(self.own_state), text)

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한에 막히지 않는다")
    def test_same_reason_said_once(self):
        for rel in (NEW_DIR, OLD_DIR):
            (self.repo / rel).mkdir(parents=True)
            (self.repo / rel).chmod(0)
            self.addCleanup((self.repo / rel).chmod, 0o755)
        [line] = self.lines_for(self.notice(), "컨텍스트 쌓기")
        self.assertIn("EACCES", line)

    def test_many_review_folders(self):
        for i in range(800):
            (self.root / ".docreview" / "closed-{0}".format(i)).mkdir(parents=True)
        ledger = self.review("t-design", SID)
        began = time.monotonic()
        text = self.notice()
        self.assertLess(time.monotonic() - began, 5)
        self.assertEqual(self.lines_for(text, "문서 리뷰"), ["- 문서 리뷰: {0}".format(ledger)])

    def test_writes_nothing(self):
        def snapshot():
            stats = [(p, p.lstat()) for p in self.repo.rglob("*")]
            return {(str(p), st.st_size, st.st_mtime_ns) for p, st in stats}
        self.put_three_kinds()
        before = snapshot()
        self.assertIsNotNone(self.notice())
        self.assertEqual(snapshot(), before)

    def test_names_match_sources(self):
        import conductor_state
        import docreview_state
        import ledger_marker
        import repo_defaults
        self.assertEqual(
            (sp.REVIEW_DIR, sp.REVIEW_MARKER, sp.REVIEW_LEDGER, sp.CONDUCT_DIR, sp.CONDUCT_MARKER, sp.CONDUCT_MACHINE),
            (docreview_state.STATE_SUBDIR, ledger_marker.MARKER, docreview_state.STATE_FILE,
             repo_defaults.CONDUCTOR_DIR, conductor_state.MARKER, conductor_state.MACHINE_FILE))


if __name__ == "__main__":
    unittest.main()
