"""run-all.sh 가 건너뛴 테스트를 이름과 까닭으로 내고, 끝에 요약 한 줄을 내는가."""
import os
import shutil
import subprocess
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from test_suite_timing import RepoMixin, NODE  # noqa: E402

SKIP_SH = 'echo "  ✓ fine"\necho "  SKIP: case_a — no tool"\n'
SKIP_PY = ("import unittest\n\nclass T(unittest.TestCase):\n    @unittest.skip('no x')\n    def test_1(self): pass\n"
           "    def test_2(self): pass\n")
SKIP_NODE = ('import test from "node:test";\ntest("n1", {skip: "no n"}, () => {});\n'
             'test("n2", {skip: true}, () => {});\n')


def summary(n_files, failed, skipped, sha="없음"):
    return "SUITE 커밋 %s · %s · 파일 %d · 실패 %d · 건너뜀 %d" % (sha, os.uname().sysname, n_files, failed, skipped)


class SkippedTests(RepoMixin, unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp(prefix="suite-skip-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.count = 0

    def test_every_kind_is_listed_and_counted(self):
        repo = self.make_repo({"shared/tests/test_s.sh": SKIP_SH, "plugins/p/tests/test_u.py": SKIP_PY,
                               **({"plugins/p/tests/n.test.mjs": SKIP_NODE} if NODE else {})})
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "x"],
                       cwd=repo, check=True)
        sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, universal_newlines=True).strip()
        self.assertEqual(self.run_all(repo), (0, "", ""))
        node = ["SKIPPED plugins/p/tests/n.test.mjs: n1 — no n", "SKIPPED plugins/p/tests/n.test.mjs: n2 — 까닭 없음"] * NODE
        self.assertEqual(self.tail, ["SKIPPED shared/tests/test_s.sh: case_a — no tool",
                                     "SKIPPED plugins/p/tests/test_u.py: test_u.T.test_1 — no x"] + node
                         + [summary(2 + NODE, 0, 2 + 2 * NODE, sha)])

    def test_failed_file_keeps_its_skips(self):
        repo = self.make_repo({"shared/tests/test_s.sh": SKIP_SH + 'echo "  ✗ broke"\nexit 1\n'})
        rc, out, err = self.run_all(repo)
        self.assertEqual(rc, 1)
        self.assertEqual(self.tail, ["SKIPPED shared/tests/test_s.sh: case_a — no tool", summary(1, 1, 1)])

    def test_whole_file_skip_has_only_the_reason(self):
        repo = self.make_repo({"plugins/p/tests/test_m.py": "import unittest\nraise unittest.SkipTest('no y')\n"})
        self.assertEqual(self.run_all(repo)[0], 0)
        self.assertEqual(self.tail, ["SKIPPED plugins/p/tests/test_m.py: no y", summary(1, 0, 1)])

    def test_reason_with_newline_stays_one_line(self):
        repo = self.make_repo({"plugins/p/tests/test_u.py": SKIP_PY.replace("'no x'", "'a\\nb'")})
        self.run_all(repo)
        self.assertEqual(self.tail, ["SKIPPED plugins/p/tests/test_u.py: test_u.T.test_1 — a b", summary(1, 0, 1)])

    def test_retried_file_lists_its_skips_once(self):
        mark = os.path.join(self.tmp, "ran")
        once = '[ -e "%s" ] || { touch "%s"; echo "  ✗ once"; exit 1; }\n' % (mark, mark)
        repo = self.make_repo({"shared/tests/test_s.sh": SKIP_SH + once, "shared/tests/test_z.sh": "exit 0\n"})
        self.assertEqual(self.run_all(repo)[:2], (0, ""))
        self.assertEqual(self.tail, ["SKIPPED shared/tests/test_s.sh: case_a — no tool", summary(2, 0, 1)])

    def test_output_that_looks_like_our_lines_is_not_passed_on(self):
        repo = self.make_repo({"shared/tests/test_s.sh": 'echo "SKIPPED a: b"\necho "SUITE 커밋 x"\n'})
        self.assertEqual(self.run_all(repo)[:2], (0, ""))
        self.assertEqual(self.tail, [summary(1, 0, 0)])


if __name__ == "__main__":
    unittest.main()
