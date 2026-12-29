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
SKIP_NODE = ('import test, { describe, it } from "node:test";\ntest("n1", {skip: "no n"}, () => {});\n'
             'test("n2", {skip: true}, () => {});\n'
             'describe("grp", () => { it("inner", {skip: "no z"}, () => {}); });\n')


def summary(n_files, failed, skipped, sha="없음"):
    return "SUITE 커밋 %s · %s · 파일 %d · 실패 %d · 건너뜀 %d" % (sha, os.uname().sysname, n_files, failed, skipped)


class SkippedTests(RepoMixin, unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp(prefix="suite-skip-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.count = 0

    def test_every_kind_is_listed_and_counted(self):
        repo = self.make_repo({"shared/tests/test_s.sh": SKIP_SH, "plugins/p/tests/test_u.py": SKIP_PY})
        subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@example.invalid", "commit", "-qm", "x"],
                       cwd=repo, check=True)
        sha = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo, universal_newlines=True).strip()
        self.assertEqual(self.run_all(repo), (0, "", ""))
        self.assertEqual(self.tail, ["SKIPPED shared/tests/test_s.sh: case_a — no tool",
                                     "SKIPPED plugins/p/tests/test_u.py: test_u.T.test_1 — no x", summary(2, 0, 2, sha)])

    @unittest.skipUnless(NODE, "node 가 없다")
    def test_node_skips_are_listed(self):
        name = "plugins/p/tests/n.test.mjs"
        listed = ["SKIPPED %s: %s" % (name, s) for s in ("n1 — no n", "n2 — 까닭 없음", "inner — no z")]
        self.assertEqual(self.run_all(self.make_repo({name: SKIP_NODE}))[:2], (0, ""))
        self.assertEqual(self.tail, listed + [summary(1, 0, 3)])
        # 건너뛴다고 한 뒤에 실패한 테스트는 node 가 `not ok … # SKIP` 으로 낸다. 이름에 든 `# SKIP` 은 건너뜀이 아니다
        body = SKIP_NODE + ('test("n3", (t) => { t.skip("why"); throw new Error("x"); });\n'
                            'test("a # SKIP b", () => { throw new Error("y"); });\n')
        rc, out, err = self.run_all(self.make_repo({name: body}))
        failed = [l for l in out.splitlines() if l.startswith("FAILED ")]
        self.assertEqual((rc, len(failed)), (1, 1), out)
        self.assertIn("SKIP b", failed[0])
        self.assertEqual(self.tail, listed + ["SKIPPED %s: n3 — why" % name, summary(1, 1, 4)])

    @unittest.skipUnless(NODE, "node 가 없다")
    def test_what_node_does_not_count_as_failed_is_not_failed(self):
        name = "plugins/p/tests/n.test.mjs"
        body = ('import test, { describe, it } from "node:test";\n'
                'describe("grp", () => { it("in", (t) => { t.skip("why"); throw new Error("x"); }); });\n'
                'test("later", {todo: true}, () => { throw new Error("y"); });\n')
        self.assertEqual(self.run_all(self.make_repo({name: body}))[:2], (0, ""))      # 묶음 줄에는 표시가 없다
        self.assertEqual(self.tail, ["SKIPPED %s: in — why" % name, summary(1, 0, 1)])
        rc, out, _ = self.run_all(self.make_repo({name: body +
            'test("real", () => { throw new Error("z"); });\ndescribe("grp2", () => { it("bad", () => { throw new Error("q"); }); });\n'}))
        self.assertEqual((rc, [l for l in out.splitlines() if l.startswith("FAILED ")]),
                         (1, ["FAILED %s: %s" % (name, t) for t in ("bad", "real")]), out)

    @unittest.skipUnless(NODE, "node 가 없다")
    def test_aborted_node_test_is_listed_next_to_another_failure(self):
        """node 는 AbortSignal 로 중단된 테스트를 failureType 줄 없이 낸다."""
        name = "plugins/p/tests/n.test.mjs"
        body = ('import test from "node:test";\n'
                'test("abort", {signal: AbortSignal.timeout(20)}, async () => { await new Promise(r => setTimeout(r, 200)); });\n'
                'test("real", () => { throw new Error("z"); });\n')
        rc, out, _ = self.run_all(self.make_repo({name: body}))
        self.assertEqual((rc, [l for l in out.splitlines() if l.startswith("FAILED ")]),
                         (1, ["FAILED %s: %s" % (name, t) for t in ("abort", "real")]), out)

    def test_skip_list_that_cannot_be_read_fails(self):
        folder = os.path.join(self.tmp, "bin")
        os.makedirs(folder)
        with open(os.path.join(folder, "awk"), "w", encoding="utf-8") as fh:
            fh.write('#!/bin/sh\ncase "$*" in *"SKIPPED "*) exit 1 ;; esac\nexec "%s" "$@"\n' % shutil.which("awk"))
        os.chmod(fh.name, 0o755)
        repo = self.make_repo({"shared/tests/test_s.sh": SKIP_SH})
        rc, out, err = self.run_all(repo, {"PATH": folder + os.pathsep + os.environ["PATH"]})
        self.assertEqual((rc, out), (1, "FAILED shared/tests/test_s.sh: 결과를 남기지 못했다\n"), err)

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
