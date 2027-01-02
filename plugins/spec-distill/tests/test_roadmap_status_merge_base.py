#!/usr/bin/env python3
# guards: plugins/spec-distill/scripts/roadmap_status.py
"""roadmap_status — 갈라진 곳(merge-base)을 못 읽은 것은 「설계 중」 이 아니라 셀 수 없음이다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_roadmap_status_merge_base.py
"""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import roadmap_status as rs  # noqa: E402


class FakeGit(rs.Git):
    """merge-base 와 얕은 클론 질의만 흉내 낸다 — 그 밖의 호출은 테스트가 모르는 길이라 실패로 드러낸다."""

    def __init__(self, rc: int, shallow: bool = False, err: str = "fatal: Not a valid commit name deadbeef"):
        super().__init__(tempfile.gettempdir())
        self._rc, self._shallow, self._err = rc, shallow, err

    def run_err(self, *args):
        if args[0] == "merge-base":
            return (self._rc, "abc123\n" if self._rc == 0 else "", "" if self._rc in (0, 1) else self._err)
        if args[:2] == ("rev-parse", "--is-shallow-repository"):
            return (0, "true\n" if self._shallow else "false\n", "")
        raise AssertionError("예상 밖 git 호출: %r" % (args,))


class MergeBase(unittest.TestCase):
    def test_found(self):
        g = FakeGit(0)
        self.assertEqual(g.merge_base("main", "tip"), "abc123")
        self.assertEqual(g.failures, [])

    def test_git_error_is_counted(self):
        g = FakeGit(128)
        self.assertIsNone(g.merge_base("main", "tip"))
        self.assertEqual(len(g.failures), 1)
        self.assertIn("merge-base", g.failures[0])
        self.assertIn("rc 128", g.failures[0])

    def test_no_common_ancestor_is_not_a_failure(self):
        g = FakeGit(1)
        self.assertIsNone(g.merge_base("main", "tip"))
        self.assertEqual(g.failures, [])

    def test_no_common_ancestor_in_shallow_clone_is_counted(self):
        g = FakeGit(1, shallow=True)
        self.assertIsNone(g.merge_base("main", "tip"))
        self.assertEqual(len(g.failures), 1)
        self.assertIn("얕은 클론", g.failures[0])


class IsAncestor(unittest.TestCase):
    """커밋 셋이 이어진 레포 — 가운데 커밋의 객체를 지우거나 깨뜨린다."""

    def setUp(self):
        self.repo = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.repo)
        env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}

        def git(*args):
            return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "-c", "commit.gpgsign=false", *args],
                                  cwd=self.repo, env=env, check=True, stdout=subprocess.PIPE).stdout.decode("utf-8").strip()
        git("init", "-q")
        self.commits = []
        for n in range(3):
            git("commit", "-q", "--allow-empty", "-m", "c%d" % n)
            self.commits.append(git("rev-parse", "HEAD"))
        self.middle = Path(self.repo, ".git", "objects", self.commits[1][:2], self.commits[1][2:])
        self.git = rs.Git(self.repo)

    def ask(self, a, b, failed: int):
        self.assertIs(self.git.is_ancestor(a, b), False)
        self.assertEqual(len(self.git.failures), failed, self.git.failures)
        self.git.failures.clear()

    def test_answers(self):
        old, _mid, new = self.commits
        self.assertIs(self.git.is_ancestor(old, new), True)
        self.ask(new, old, 0)

    def test_commit_not_here_is_not_a_failure(self):
        """다른 곳에서 머지된 커밋을 아직 받지 않았다."""
        self.ask("e" * 40, self.commits[2], 0)
        self.ask(self.commits[2], "e" * 40, 0)

    def test_history_that_cannot_be_read_is_a_failure(self):
        old, mid, new = self.commits
        self.middle.unlink()
        self.ask(old, new, 1)
        self.ask(mid, new, 0)   # 물은 커밋이 없는 것은 받지 않은 것과 같다
        self.middle.write_bytes(b"broken")
        self.ask(old, new, 1)
        self.ask(mid, new, 1)   # 물은 커밋이 깨졌다 — 없는 것이 아니다

    def test_old_git_says_no_with_an_error(self):
        """git 2.43 은 이력을 읽지 못해도 1 로 끝난다."""
        real = self.git.run_err
        with mock.patch.object(self.git, "run_err", lambda *args, **kw: (
                (1, "", "error: Could not read deadbeef\n") if args[0] == "merge-base" else real(*args, **kw))):
            self.ask(self.commits[0], self.commits[2], 1)


class Progress(unittest.TestCase):
    def setUp(self):
        self._find = rs.find_specs
        rs.find_specs = lambda *_a, **_k: ["docs/s-design.md"]

    def tearDown(self):
        rs.find_specs = self._find

    def run_progress(self, g):
        return rs.progress(g, "main", "tip", {"id": "R1"}, None, {"specs_dir": "docs/", "plans_dir": "docs/p/"})

    def test_git_error_is_not_designing(self):
        stage, why, _specs, _plans = self.run_progress(FakeGit(128))
        self.assertEqual(stage, "알 수 없음", why)
        self.assertIn("갈라진 곳", why)

    def test_shallow_clone_is_not_designing(self):
        stage, _why, _specs, _plans = self.run_progress(FakeGit(1, shallow=True))
        self.assertEqual(stage, "알 수 없음")

    def test_no_common_ancestor_stays_designing(self):
        stage, _why, _specs, _plans = self.run_progress(FakeGit(1))
        self.assertEqual(stage, "설계 중")

    def test_exit_code_is_unknown_when_merge_base_failed(self):
        g = FakeGit(128)
        self.run_progress(g)
        report = {"format_errors": [], "unknown_reasons": ["git 읽기 실패 — %s" % f for f in g.failures],
                  "blocks": [], "unassigned": [], "orphans": [], "unknown_ids": []}
        self.assertEqual(rs.exit_code(report), 3)


if __name__ == "__main__":
    unittest.main()
