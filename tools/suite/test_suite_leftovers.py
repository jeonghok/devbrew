"""run-all.sh 가 대상마다 빈 TMPDIR 를 주고, 남긴 것을 실패로 알린 뒤 지우는가 (#392).

스위트 한 번에 시스템 임시 폴더에 폴더 1,100여 개가 남았다(2026-12-09 측정). 대상마다
빈 폴더를 TMPDIR 로 주면 테스트와 그 테스트가 부른 스크립트가 만든 것이 그 안에 모인다 —
끝나고 비지 않았으면 그 대상이 남긴 것이다. 남긴 줄과 깨끗한 대상의 무소식을 짝으로 잰다.
"""
import os
import shutil
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from test_suite_timing import RepoMixin, NODE  # noqa: E402

# FAILED 줄은 대상마다 늘 같은 글이다 — 남긴 이름(무작위 꼬리)은 stderr 의 DETAIL 줄에 둔다. 스위트 대조가
# FAILED 줄을 글자로 견주므로, 이름이 그 줄에 있으면 base 와 브랜치의 같은 누수가 「새 실패」 로 잡힌다.
FAILED_LEFT = "FAILED %s: 임시 파일을 남겼다\n"
DETAIL = "run-all: %s 이 남긴 것 %s\n"

KEEP_PY = (
    "import tempfile\nimport unittest\n\n"
    "class T(unittest.TestCase):\n"
    "    def test_1(self):\n"
    "        tempfile.mkstemp(prefix='keep-')\n"
)
CLEAN_PY = (
    "import shutil\nimport tempfile\nimport unittest\n\n"
    "class T(unittest.TestCase):\n"
    "    def test_1(self):\n"
    "        d = tempfile.mkdtemp()\n"
        "        shutil.rmtree(d)\n"
)
NODE_LEFT = (
    'import test from "node:test";\nimport fs from "node:fs";\n'
    'import os from "node:os";\nimport path from "node:path";\n'
    'test("left", () => { fs.writeFileSync(path.join(os.tmpdir(), "n-left"), ""); });\n'
)


class LeftoverTests(RepoMixin, unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp(prefix="suite-left-"))
        self.addCleanup(self._rm, self.tmp)
        self.count = 0

    @staticmethod
    def _rm(path):
        for root, dirs, _ in os.walk(path):
            for d in dirs:
                try:
                    os.chmod(os.path.join(root, d), 0o700)
                except OSError:
                    pass
        shutil.rmtree(path, True)

    def outer_target_dirs(self):
        return [n for n in os.listdir(self.tmp) if n.startswith("run-all.")]

    def test_sh_leftover_fails(self):
        repo = self.make_repo({"shared/tests/test_left.sh": 'touch "$TMPDIR/left"\n', "shared/tests/test_ok.sh": "exit 0\n"})
        for jobs in ("4", "1"):   # 1 이면 다시 돌지 않은 첫 결과를 낸다
            rc, out, err = self.run_all(repo, {"SUITE_JOBS": jobs})
            self.assertEqual((rc, out), (1, FAILED_LEFT % "shared/tests/test_left.sh"))
            self.assertEqual(err.count(DETAIL % ("shared/tests/test_left.sh", "1개: left")), 1)

    def test_clean_targets_pass(self):
        repo = self.make_repo({
            "shared/tests/test_clean.sh": 'd="$(mktemp -d "$TMPDIR/x.XXXXXX")" || exit 1; rm -rf "$d"\n',
            "plugins/p/tests/test_u.py": CLEAN_PY,
        })
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (0, ""))

    def test_py_dir_leftover_fails(self):
        repo = self.make_repo({"plugins/p/tests/test_u.py": KEEP_PY})
        rc, out, err = self.run_all(repo)
        self.assertEqual(rc, 1)
        self.assertEqual(out, "FAILED plugins/p/tests: test_u.py 임시 파일을 남겼다\n")
        self.assertIn(DETAIL[:-1] % ("plugins/p/tests/test_u.py", "1개: keep-"), err)

    @unittest.skipUnless(NODE, "node 가 없다")
    def test_node_leftover_fails(self):
        repo = self.make_repo({"plugins/p/tests/n.test.mjs": NODE_LEFT})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (1, FAILED_LEFT % "plugins/p/tests/n.test.mjs"))
        self.assertIn(DETAIL % ("plugins/p/tests/n.test.mjs", "1개: n-left"), err)

    def test_each_target_gets_own_empty_tmpdir(self):
        body = ('[ -z "$(ls -A "$TMPDIR")" ] || { echo "  ✗ dirty"; exit 1; }\n'
                '[ "$TMPDIR" != "%s" ] || { echo "  ✗ outer"; exit 1; }\n'
                'touch "$TMPDIR/a"\n') % self.tmp
        repo = self.make_repo({"shared/tests/test_a.sh": body, "shared/tests/test_b.sh": body})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (1, FAILED_LEFT % "shared/tests/test_a.sh"
                                     + FAILED_LEFT % "shared/tests/test_b.sh"))
        self.assertIn(DETAIL % ("shared/tests/test_a.sh", "1개: a"), err)
        self.assertIn(DETAIL % ("shared/tests/test_b.sh", "1개: a"), err)

    def test_failure_and_leftover_both_reported(self):
        repo = self.make_repo({"shared/tests/test_z.sh": 'touch "$TMPDIR/z"; echo "  ✗ broke"; exit 1\n'})
        rc, out, err = self.run_all(repo)
        # 실패 이름 줄 뒤에 그 대상의 출력이 `    | ` 를 붙여 실리고, 남은 임시 파일 줄은 그 뒤에 온다.
        self.assertEqual((rc, out), (1, "FAILED shared/tests/test_z.sh: broke\n"
                                     "    |   ✗ broke\n"
                                     + FAILED_LEFT % "shared/tests/test_z.sh"))
        self.assertIn(DETAIL % ("shared/tests/test_z.sh", "1개: z"), err)

    def test_target_tmpdir_ends_with_slash(self):
        """macOS 기본 TMPDIR 처럼 끝이 / 다 — `"${TMPDIR:-/tmp}/x"` 가 // 를 만드는 조건을 스위트에서도 본다."""
        repo = self.make_repo({"shared/tests/test_s.sh":
                               'case "$TMPDIR" in */) ;; *) echo "  ✗ noslash"; exit 1 ;; esac\n'
                               'case "$TMPDIR" in *//*) echo "  ✗ double"; exit 1 ;; esac\n'})
        rc, out, _ = self.run_all(repo, {"TMPDIR": self.tmp + "/"})
        self.assertEqual((rc, out), (0, ""))

    def test_failed_line_same_across_random_names(self):
        """같은 누수를 두 번 돌리면 FAILED 줄이 글자까지 같다 — 무작위 이름은 FAILED 줄 밖에 있다."""
        repo = self.make_repo({"shared/tests/test_r.sh":
                               'mktemp "${TMPDIR:-/tmp}/r.XXXXXX" >/dev/null\n'})
        runs = [self.run_all(repo) for _ in range(2)]
        self.assertEqual([r[1] for r in runs], [FAILED_LEFT % "shared/tests/test_r.sh"] * 2)
        details = [[l for l in r[2].splitlines() if " 이 남긴 것 " in l] for r in runs]
        self.assertNotEqual(details[0], details[1], "전제: 남긴 이름은 실행마다 다르다(stderr 에 보인다)")

    def test_pythondontwritebytecode_exported(self):
        repo = self.make_repo({"shared/tests/test_pyc.sh":
                               '[ "${PYTHONDONTWRITEBYTECODE:-}" = 1 ] || { echo "  ✗ pyc"; exit 1; }\n'})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (0, ""))

    def test_target_tmpdirs_removed(self):
        repo = self.make_repo({
            "shared/tests/test_left.sh": 'mkdir "$TMPDIR/d"; touch "$TMPDIR/d/f" "$TMPDIR/g"\n',
            "shared/tests/test_clean.sh": "true\n",
            "plugins/p/tests/test_u.py": KEEP_PY,
        })
        rc, out, err = self.run_all(repo)
        self.assertEqual(rc, 1)
        self.assertIn(FAILED_LEFT % "shared/tests/test_left.sh", out)
        self.assertIn(DETAIL % ("shared/tests/test_left.sh", "2개: d · g"), err)
        self.assertEqual(self.outer_target_dirs(), [])

    def test_leftover_names_capped_at_three(self):
        repo = self.make_repo({"shared/tests/test_m.sh": 'touch "$TMPDIR/a" "$TMPDIR/b" "$TMPDIR/c" "$TMPDIR/d"\n'})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (1, FAILED_LEFT % "shared/tests/test_m.sh"))
        self.assertIn(DETAIL % ("shared/tests/test_m.sh", "4개: a · b · c"), err)

    def test_leftover_name_with_newline_stays_one_line(self):
        repo = self.make_repo({"shared/tests/test_nl.sh": 'touch "$TMPDIR/$(printf \'a\\nb\')"\n'})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (1, FAILED_LEFT % "shared/tests/test_nl.sh"))
        self.assertIn(DETAIL % ("shared/tests/test_nl.sh", "1개: a?b"), err)

    def test_readonly_leftover_still_removed(self):
        repo = self.make_repo({"shared/tests/test_ro.sh":
                               'mkdir "$TMPDIR/ro"; touch "$TMPDIR/ro/f"; chmod 500 "$TMPDIR/ro"\n'})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (1, FAILED_LEFT % "shared/tests/test_ro.sh"))
        self.assertIn(DETAIL % ("shared/tests/test_ro.sh", "1개: ro"), err)
        self.assertEqual(self.outer_target_dirs(), [])

    def test_python_that_removes_its_tmpdir_names_the_file(self):
        repo = self.make_repo({"plugins/p/tests/test_rm.py": "import os\nos.rmdir(os.environ['TMPDIR'])\n" + CLEAN_PY.replace(
            "        d = tempfile.mkdtemp()\n        shutil.rmtree(d)\n", "        pass\n")})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (1, "FAILED plugins/p/tests: test_rm.py 대상 임시 폴더를 읽지 못했다(지웠거나 잠갔다)\n"), err)

    def _unreadable_tmpdir(self, name, body):
        repo = self.make_repo({"shared/tests/%s" % name: body})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (1, "FAILED shared/tests/%s: 대상 임시 폴더를 읽지 못했다(지웠거나 잠갔다)\n" % name))
        self.assertEqual(self.outer_target_dirs(), [])

    def test_removed_target_tmpdir_fails(self):
        self._unreadable_tmpdir("test_gone.sh", 'rm -rf "${TMPDIR%/}"\n')

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한에 막히지 않는다")
    def test_locked_target_tmpdir_fails(self):
        self._unreadable_tmpdir("test_lock.sh", 'touch "$TMPDIR/x"; chmod 000 "${TMPDIR%/}"\n')

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한에 막히지 않는다")
    def test_unreadable_python_tests_dir_fails(self):
        """읽지 못한 테스트 폴더는 「파이썬 테스트가 없는 폴더」 가 아니다 — 다른 대상이 통과해도 실패다."""
        only = os.path.join(self.tmp, "only.txt")
        with open(only, "w", encoding="utf-8") as fh:
            fh.write("plugins/p/tests: x\n")
        for locked in ("plugins/p/tests", "plugins/p/tests/sub"):
            repo = self.make_repo({"shared/tests/test_ok.sh": "true\n",
                                   "plugins/p/tests/test_u.py": CLEAN_PY,
                                   "plugins/p/tests/sub/test_v.py": CLEAN_PY})
            path = os.path.join(repo, locked)
            os.chmod(path, 0)
            self.addCleanup(os.chmod, path, 0o700)
            for env in ({}, {"SUITE_ONLY_FAILED_FILE": only}):
                rc, out, err = self.run_all(repo, env)
                self.assertEqual((rc, out), (1, "FAILED plugins/p/tests: 테스트 폴더를 읽지 못했다\n"), (locked, env))

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한에 막히지 않는다")
    def test_unreadable_folder_of_a_listed_file_fails(self):
        """폴더를 읽지 못해 목록의 파일이 있는지 모른다 — 없는 파일처럼 빼지 않는다."""
        repo = self.make_repo({"shared/tests/test_ok.sh": "true\n", "plugins/p/tests/test_u.py": CLEAN_PY})
        only, folder = os.path.join(self.tmp, "only.txt"), os.path.join(repo, "plugins/p/tests")
        with open(only, "w", encoding="utf-8") as fh:
            fh.write("plugins/p/tests/test_u.py: x\n")
        os.chmod(folder, 0)
        self.addCleanup(os.chmod, folder, 0o700)
        rc, out, err = self.run_all(repo, {"SUITE_ONLY_FAILED_FILE": only})
        self.assertEqual((rc, out), (1, "FAILED plugins/p/tests: 테스트 폴더를 읽지 못했다\n"), err)

    def test_no_targets_fails_full_run_only(self):
        only = os.path.join(self.tmp, "only.txt")
        with open(only, "w", encoding="utf-8") as fh:
            fh.write("shared/tests/test_gone.sh: x\n")
        for files in ({}, {"plugins/p/tests/readme.txt": "x\n", "shared/tests/readme.txt": "x\n"},
                      {"plugins/p/tests/test_dir.py/readme.txt": "x\n"},
                      {"plugins/p/tests/fixtures/test_x.py": "", "shared/tests/spike/test_y.py": ""}):
            repo = self.make_repo(files)
            rc, out, err = self.run_all(repo)
            self.assertEqual((rc, out), (1, "FAILED tools/suite/run-all.sh: 돌릴 테스트를 하나도 찾지 못했다\n"))
            rc, out, err = self.run_all(repo, {"SUITE_ONLY_FAILED_FILE": only})
            self.assertEqual((rc, out), (0, ""))

    def test_python_tests_only_in_subpackage_still_run(self):
        repo = self.make_repo({
            "plugins/p/tests/sub/__init__.py": "",
            "plugins/p/tests/sub/test_deep.py":
                "import unittest\n\n\nclass D(unittest.TestCase):\n    def test_1(self): self.fail('deep')\n",
        })
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out.count("FAILED plugins/p/tests")), (1, 1), out)

    def test_no_tests_run_is_a_failure(self):
        """`__init__.py` 없는 하위 폴더의 파일은 러너가 고르지 못해 rc 2 로 실패한다 — 0개를 돌고 성공하지 않는다."""
        repo = self.make_repo({"plugins/p/tests/sub/test_deep.py":
                               "import unittest\n\n\nclass D(unittest.TestCase):\n    def test_1(self): pass\n"})
        skipped = self.make_repo({"plugins/p/tests/test_s.py":
                                  "import unittest\n\n\nclass S(unittest.TestCase):\n"
                                  "    @classmethod\n    def setUpClass(cls): raise unittest.SkipTest('x')\n\n"
                                  "    def test_1(self): pass\n"})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out.count("FAILED plugins/p/tests")), (1, 1), out)
        # setUpClass 에서 건너뛴 클래스는 돈 수가 0 이고 건너뛴 수만 1 이다 — 실패가 아니다
        rc, out, err = self.run_all(skipped)
        self.assertEqual((rc, out), (0, ""))

    def test_korean_patterns_same_in_any_caller_locale(self):
        """awk 는 한글 제목을 가르고, grep 은 한글을 바이트가 아니라 글자로 센다 — 부른 셸의 로캘과 상관없이."""
        repo = self.make_repo({"shared/tests/test_ko.sh":
                               'n="$(printf "## 가나\\n## 다라\\n" | awk \'$0 == "## 가나"\' | wc -l | tr -d " ")"\n'
                               '[ "$n" = 1 ] || echo "  ✗ awk $n"\n'
                               'echo "「이어서 계획」" | grep -qE "「[^」]*이어서 [^」]*」" || echo "  ✗ grep class"\n'
                               'echo "차단하지 않는다" | grep -qE "차단.{0,4}않는다" || echo "  ✗ grep count"\n'})
        for caller in ({"LC_ALL": "en_US.UTF-8"}, {"LC_ALL": "ko_KR.UTF-8"}, {"LC_ALL": "C"},
                       {"LC_ALL": "", "LANG": "en_US.UTF-8", "LC_COLLATE": "en_US.UTF-8"}):
            rc, out, err = self.run_all(repo, caller)
            self.assertEqual((rc, out), (0, ""), caller)


if __name__ == "__main__":
    unittest.main()
