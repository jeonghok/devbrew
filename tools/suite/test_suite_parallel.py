"""run-all.sh 가 테스트 파일을 나눠 동시에 돌려도 빠뜨리거나 섞지 않는가 (#405)."""
import os
import resource
import shutil
import signal
import subprocess
import sys
import tempfile
import time
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from test_suite_timing import (  # noqa: E402
    RepoMixin, BASE_WITHOUT_FAIL, BASH, PASS_PY, clean_env, read_pid, wait_for_files)

NO_RESULT = "결과를 남기지 못했다"
ALARM = "알림: 동시에 돌 때 실패했고 혼자 다시 돌 때는 나지 않았다 — %s: %s\n"
OK_SH = {"shared/tests/test_zz.sh": "exit 0\n"}   # 하나만 돌면 다시 돌지 않는다 — 곁에 둘 통과하는 파일
# 이 테스트를 돌리는 run_one.sh 를 죽인다 — 하위 셸도 명령줄이 같으므로 가장 바깥 것까지 올라간다
KILL_RUN_ONE = (
    'p=$PPID; top=""\n'
    'while [ "${p:-1}" -gt 1 ]; do\n'
    '  case "$(ps -o command= -p "$p")" in xargs*) break ;; *run_one.sh*) top="$p" ;; *) break ;; esac\n'
    '  p="$(ps -o ppid= -p "$p" | tr -d " ")"\n'
    'done\n'
    '[ -n "$top" ] && kill -9 "$top"\n')
# run_one.sh 들을 띄운 xargs 를 죽인다
KILL_XARGS = (
    'p=$PPID\n'
    'while [ "${p:-1}" -gt 1 ]; do\n'
    '  case "$(ps -o command= -p "$p")" in xargs*) kill -9 "$p"; break ;; *run_one.sh*) ;; *) break ;; esac\n'
    '  p="$(ps -o ppid= -p "$p" | tr -d " ")"\n'
    'done\n')


class ParallelTests(RepoMixin, unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp(prefix="suite-par-"))
        self.addCleanup(shutil.rmtree, self.tmp, True)
        self.count = 0
        self.marks = os.path.join(self.tmp, "marks")
        os.makedirs(self.marks)

    def mark(self, name):
        return os.path.join(self.marks, name)

    def outer_dirs(self):
        return [n for n in os.listdir(self.tmp) if n.startswith("run-all.")]

    def start(self, repo, **extra):
        """실행기를 새 세션에서 띄운다 — 묶음을 죽이는 테스트가 이 시험까지 죽이지 않게."""
        proc = subprocess.Popen(
            [BASH, "tools/suite/run-all.sh"], cwd=repo, env=clean_env(TMPDIR=self.tmp, **extra),
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True, start_new_session=True,
            preexec_fn=lambda: [signal.signal(s, signal.SIG_DFL) for s in (signal.SIGINT, signal.SIGHUP)])
        self.addCleanup(self._end, proc)
        return proc

    @staticmethod
    def _end(proc):
        if proc.poll() is None:
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except ProcessLookupError:
                pass
            proc.wait(timeout=30)
        proc.stdout.close()
        proc.stderr.close()

    def test_four_run_at_once(self):
        body = ('touch "%s/${0##*/}"; i=0\n'
                'while [ "$(ls "%s" | wc -l)" -lt 4 ]; do\n'
                '  [ "$i" -lt 100 ] || { echo "  ✗ alone"; exit 1; }\n'
                '  sleep 0.1; i=$((i+1))\n'
                'done\n') % (self.marks, self.marks)
        repo = self.make_repo({"shared/tests/test_%s.sh" % n: body for n in "abcd"})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (0, ""), err)
        self.assertNotIn("알림: ", err)   # 모이지 못해 실패한 파일은 혼자 다시 돌 때 통과한다

    def once(self, name, fail='echo "  ✗ once"; exit 1'):
        """처음 돌 때만 fail 을 하는 셸 본문. 돈 횟수만큼 runs 에 줄이 는다."""
        return 'echo %s >> "%s"\n[ -e "%s" ] || { touch "%s"; %s; }\n' % (
            name, self.mark("runs"), self.mark(name), self.mark(name), fail)

    def runs(self):
        return len(self.lines(self.mark("runs")))

    def order_repo(self):
        body = 'echo %s+ >> "%s"; sleep 0.2; echo %s- >> "%s"\n'
        log = self.mark("log")
        return self.make_repo({"shared/tests/test_%s.sh" % n: body % (n, log, n, log) for n in "abc"}), log

    def test_jobs_one_runs_in_order(self):
        repo, log = self.order_repo()
        rc, out, err = self.run_all(repo, {"SUITE_JOBS": "1"})
        self.assertEqual((rc, out), (0, ""), err)
        self.assertEqual(self.lines(log), ["a+", "a-", "b+", "b-", "c+", "c-"])

    def start_line_jobs(self, repo, value):
        path = self.out_file("jobs-%d.tsv" % len(os.listdir(self.tmp)))
        extra = {"SUITE_TIMING_FILE": path, "SUITE_PEERS_PS_FILE": self.ps_file("")}
        if value is not None:
            extra["SUITE_JOBS"] = value
        rc, out, err = self.run_all(repo, extra)
        self.assertEqual((rc, out), (0, ""), value)
        return err, self.lines(path)[0].split("\t")[4]

    def test_bad_jobs_value_notes_and_uses_four(self):
        repo = self.make_repo(BASE_WITHOUT_FAIL)
        for value in ("0", "abc", "-1", "2.5"):
            self.assertEqual(self.start_line_jobs(repo, value),
                             ("run-all: SUITE_JOBS 는 1 이상의 정수여야 한다 — 4 로 돈다: %s\n" % value, "4"))
        self.assertEqual(self.start_line_jobs(repo, ""), ("", "4"))
        self.assertEqual(self.start_line_jobs(repo, None), ("", "4"))
        self.assertEqual(self.start_line_jobs(repo, "2"), ("", "2"))

    def test_jobs_not_inherited(self):
        repo = self.make_repo({"shared/tests/test_env.sh":
                               '[ "${SUITE_JOBS-없음}" = 없음 ] || { echo "  ✗ inherited"; exit 1; }\n'})
        self.assertEqual(self.run_all(repo, {"SUITE_JOBS": "2"})[:2], (0, ""))

    def test_output_grouped_in_same_order(self):
        repo = self.make_repo({
            "plugins/p/tests/test_slow.sh": 'echo "  ✗ s1"; sleep 1; echo "  ✗ s2"; exit 1\n',
            "shared/tests/test_quick.sh": 'echo "  ✗ q1"; echo "  ✗ q2"; exit 1\n',
            "shared/tests/test_zlast.sh": "exit 3\n",
        })
        expected = ("FAILED plugins/p/tests/test_slow.sh: s1\nFAILED plugins/p/tests/test_slow.sh: s2\n"
                    "    |   ✗ s1\n    |   ✗ s2\n"
                    "FAILED shared/tests/test_quick.sh: q1\nFAILED shared/tests/test_quick.sh: q2\n"
                    "    |   ✗ q1\n    |   ✗ q2\n"
                    "FAILED shared/tests/test_zlast.sh: rc 3(실패 표시 줄 없음)\n")
        for _ in range(2):
            self.assertEqual(self.run_all(repo)[:2], (1, expected))

    def test_python_files_each_once(self):
        log = self.mark("names")
        body = ("import unittest\n\n\nclass T(unittest.TestCase):\n    def test_1(self):\n"
                "        with open(%r, 'a', encoding='utf-8') as fh:\n            fh.write(%r)\n")
        names = ["test_a.py", "test_b.py", "test_c.py", "sub1/test_same.py", "sub2/test_same.py"]
        files = {"plugins/p/tests/" + n: body % (log, n + "\n") for n in names}
        files.update({"plugins/p/tests/sub1/__init__.py": "", "plugins/p/tests/sub2/__init__.py": ""})
        rc, out, err = self.run_all(self.make_repo(files))
        self.assertEqual((rc, out), (0, ""), err)
        self.assertEqual(sorted(self.lines(log)), sorted(names))

    def test_nameless_python_failure_names_file(self):
        repo = self.make_repo({"plugins/p/tests/test_dead.py": "import os\nos._exit(3)\n",
                               "plugins/p/tests/test_ok.py": PASS_PY})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (1, "FAILED plugins/p/tests: test_dead.py rc 3(실패 표시 줄 없음)\n"))

    def test_same_name_in_subfolders_stays_apart(self):
        path = self.out_file()
        repo = self.make_repo({"plugins/p/tests/sub1/__init__.py": "", "plugins/p/tests/sub2/__init__.py": "",
                               "plugins/p/tests/sub1/test_same.py": "import os\nos._exit(3)\n",
                               "plugins/p/tests/sub2/test_same.py": PASS_PY})
        rc, out, err = self.run_all(repo, {"SUITE_JOBS": "1", "SUITE_TIMING_FILE": path,
                                           "SUITE_PEERS_PS_FILE": self.ps_file("")})
        self.assertEqual((rc, out), (1, "FAILED plugins/p/tests: sub1/test_same.py rc 3(실패 표시 줄 없음)\n"), err)
        self.assertEqual([l.split("\t")[1:3] for l in self.lines(path)[1:-1]],
                         [["py", "plugins/p/tests/sub%d/test_same.py" % n] for n in (1, 2)])

    def test_python_file_that_is_not_loaded_fails(self):
        """unittest 가 찾지 못하는 자리 · 이름의 파일은 돌지 않는다 — 통과로 세지 않는다."""
        repo = self.make_repo({"plugins/p/tests/sub/test_noinit.py": PASS_PY, "plugins/p/tests/test_a-b.py": PASS_PY})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, [l for l in out.split("\n") if l.startswith("FAILED")]),
                         (1, ["FAILED plugins/p/tests: %s rc 2(실패 표시 줄 없음)" % n for n in ("sub/test_noinit.py", "test_a-b.py")]))

    def test_python_file_without_tests_fails(self):
        """불러왔지만 테스트가 하나도 없는 파일은 통과가 아니다 — 곁에서 함께 돈 파일과 모두 건너뛴 파일은 통과다."""
        skipped = PASS_PY.replace("class T", "@unittest.skip('x')\nclass T")
        repo = self.make_repo({"plugins/p/tests/test_empty.py": "import unittest\n", "plugins/p/tests/test_ok.py": PASS_PY,
                               "plugins/q/tests/test_ok.py": PASS_PY, "plugins/q/tests/test_skipped.py": skipped})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, [l for l in out.split("\n") if l.startswith("FAILED")]),
                         (1, ["FAILED plugins/p/tests: test_empty.py rc 1(실패 표시 줄 없음)"]), err)
        self.assertIn("    | run_unittest_dir: 돌린 테스트가 없다: plugins/p/tests/test_empty.py\n", out)

    def test_broken_package_keeps_its_import_error(self):
        """패키지를 불러오다 난 오류는 그 오류로 나온다 — 파일을 찾지 못했다는 말로 덮지 않는다."""
        repo = self.make_repo({"plugins/p/tests/sub/__init__.py": "import nope_missing\n",
                               "plugins/p/tests/sub/test_a.py": PASS_PY})
        rc, out, err = self.run_all(repo, {"SUITE_JOBS": "1"})
        self.assertEqual(rc, 1, err)
        self.assertRegex(out, r"^FAILED plugins/p/tests: ERROR: sub ")
        self.assertIn("No module named 'nope_missing'", out)

    def test_filename_with_space(self):
        repo = self.make_repo({"shared/tests/test_a b.sh":
                               'echo x >> "%s"; echo "  ✗ broke"; exit 1\n' % self.mark("runs")})
        rc, out, err = self.run_all(repo, {"SUITE_JOBS": "1"})
        self.assertEqual((rc, out), (1, "FAILED shared/tests/test_a b.sh: broke\n    |   ✗ broke\n"))
        self.assertEqual(self.lines(self.mark("runs")), ["x"])

    def test_each_file_gets_own_empty_config_dir(self):
        body = ('[ -z "$(ls -A "$CLAUDE_CONFIG_DIR")" ] || { echo "  ✗ shared"; exit 1; }\n'
                'touch "$CLAUDE_CONFIG_DIR/x"\n')
        repo = self.make_repo({"shared/tests/test_a.sh": body, "shared/tests/test_b.sh": body})
        self.assertEqual(self.run_all(repo, {"SUITE_JOBS": "1"})[:2], (0, ""))

    def test_killed_unit_drops_only_what_did_not_start(self):
        """run_one.sh 하나가 죽으면 xargs 가 새로 띄우지 않는다 — 곁에서 돌던 것은 끝까지 돌고, 돌지 못한 것은 통과로 보이지 않는다."""
        started = self.mark("started")
        repo = self.make_repo({
            "shared/tests/test_a.sh": 'while [ ! -e "%s" ]; do sleep 0.1; done\n%s' % (started, KILL_RUN_ONE),
            "shared/tests/test_b.sh": 'touch "%s"; sleep 2; echo "  ✗ b"; exit 1\n' % started,
            "shared/tests/test_c.sh": "exit 0\n"})
        proc = self.start(repo, SUITE_JOBS="2")
        out, err = proc.communicate(timeout=30)
        self.assertEqual((proc.returncode, self.split_tail(out)),
                         (1, "FAILED shared/tests/test_a.sh: %s\nFAILED shared/tests/test_b.sh: b\n    |   ✗ b\n"
                             "FAILED shared/tests/test_c.sh: %s\n" % (NO_RESULT, NO_RESULT)), err)

    def test_killed_xargs_leaves_no_process(self):
        """xargs 가 죽으면 돌던 테스트가 남는다 — 남기지 않고 끝내고, 통과로 보이지 않는다."""
        pid = self.mark("neighbour")
        repo = self.make_repo({
            "shared/tests/test_kill.sh": 'while [ ! -s "%s" ]; do sleep 0.1; done\n%ssleep 40\n' % (pid, KILL_XARGS),
            "shared/tests/test_long.sh": 'echo $$ > "%s"; sleep 40\n' % pid})
        proc = self.start(repo)
        out, err = proc.communicate(timeout=30)
        self.assertEqual((proc.returncode, self.split_tail(out)),
                         (1, "FAILED shared/tests/test_kill.sh: %s\nFAILED shared/tests/test_long.sh: %s\n"
                             % (NO_RESULT, NO_RESULT)), err)
        self.assertEqual(self.alive([read_pid(pid)]), [])
        self.assertEqual(self.outer_dirs(), [])

    def test_kill_zero_does_not_hang_or_pass(self):
        repo = self.make_repo({"shared/tests/test_a.sh": "kill 0; sleep 5\n",
                               "shared/tests/test_b.sh": "sleep 5\n",
                               "plugins/p/tests/test_u.py": "import time\ntime.sleep(5)\n" + PASS_PY})
        proc = self.start(repo)
        out, err = proc.communicate(timeout=60)
        self.assertEqual(proc.returncode, 1, err)
        self.assertEqual(self.split_tail(out), "FAILED shared/tests/test_a.sh: %s\nFAILED shared/tests/test_b.sh: %s\n"
                              "FAILED plugins/p/tests: test_u.py %s\n" % ((NO_RESULT,) * 3))

    def alive(self, pids, limit=5.0):
        """limit 초가 지나도 살아 있는 pid."""
        end = time.monotonic() + limit
        while True:
            left = []
            for pid in pids:
                try:
                    os.kill(pid, 0)
                    left.append(pid)
                except ProcessLookupError:
                    pass
            if not left or time.monotonic() > end:
                return left
            time.sleep(0.05)

    def check_stop(self, repo, files, sig, code, **extra):
        """files 의 pid 파일이 모두 생기면 실행기 하나에만 sig 를 보내고, 종료 코드와 남은 프로세스를 본다."""
        proc = self.start(repo, **extra)
        self.assertTrue(wait_for_files(files, 30), "테스트가 뜨지 않았다")
        pids = [read_pid(f) for f in files]
        proc.send_signal(sig)
        try:
            out, _err = proc.communicate(timeout=30)
            self.assertEqual((proc.returncode, self.alive(pids)), (code, []))
            self.assertEqual([l for l in out.split("\n") if l.startswith("SUITE ")], [])   # 끊긴 실행은 끝난 것으로 읽히지 않는다
        finally:
            for pid in pids:
                try:
                    os.kill(pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
        self.assertEqual(self.outer_dirs(), [])

    def test_stop_leaves_no_process(self):
        for sig, code in ((signal.SIGHUP, 129), (signal.SIGINT, 130), (signal.SIGTERM, 143)):
            names = [self.mark("%d-%s" % (code, n)) for n in ("main", "stubborn", "py")]
            repo = self.make_repo({
                "shared/tests/test_long.sh":
                    "( trap '' TERM; while :; do sleep 0.2; done ) & echo $! > '%s'\n"
                    "echo $$ > '%s'; sleep 40\n" % (names[1], names[0]),
                "plugins/p/tests/test_u.py":
                    "import os, time\nwith open(%r, 'w') as fh:\n    fh.write(str(os.getpid()))\n"
                    "time.sleep(40)\n" % names[2],
            })
            self.check_stop(repo, names, sig, code)

    def test_stop_reaches_child_in_new_session(self):
        """테스트가 새 세션으로 띄운 자식은 묶음 밖이다 — 그것도 남기지 않는다. TERM 을 무시해도 같다."""
        for sig, code in ((signal.SIGINT, 130), (signal.SIGTERM, 143)):
            pids = [self.mark("%d-new-%s" % (code, n)) for n in ("plain", "stubborn")]
            repo = self.make_repo({"plugins/p/tests/test_u.py": (
                "import subprocess, time\nfor body, path in ((%r, %r), (%r, %r)):\n"
                "    subprocess.Popen(['/bin/sh', '-c', body, 'x', path], start_new_session=True)\ntime.sleep(40)\n"
                % ('echo $$ > "$1"; sleep 40', pids[0],
                   'trap "" TERM; echo $$ > "$1"; while :; do sleep 0.2; done', pids[1]))})
            self.check_stop(repo, pids, sig, code)

    def test_background_child_ends_with_its_round(self):
        """테스트가 끝나며 남긴 배경 자식 — 그 바퀴가 끝나면 끝낸다. 다시 도는 중에 멈춰도 남지 않는다."""
        old, now = self.mark("old"), self.mark("now")
        repo = self.make_repo({"shared/tests/test_a.sh":
                               self.once("a", 'sleep 40 > /dev/null 2>&1 & echo $! > "%s"; exit 1' % old)
                               + 'echo $$ > "%s"; sleep 40\n' % now, **OK_SH})
        self.check_stop(repo, [old, now], signal.SIGTERM, 143)

    def test_only_concurrent_failure_is_notice(self):
        repo = self.make_repo({"shared/tests/test_once.sh": self.once("a"), "shared/tests/test_ok.sh": "true\n"})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (0, ""), err)
        self.assertIn(ALARM % ("shared/tests/test_once.sh", "once") + "    |   ✗ once\n", err)
        self.assertEqual(self.runs(), 2)

    def test_leftover_only_when_concurrent_is_notice(self):
        repo = self.make_repo({"shared/tests/test_left.sh": self.once("a", 'touch "$TMPDIR/x"'), **OK_SH})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (0, ""), err)
        self.assertIn(ALARM % ("shared/tests/test_left.sh", "임시 파일을 남겼다")
                      + "    | run-all: shared/tests/test_left.sh 이 남긴 것 1개: x\n", err)

    def test_leftover_notice_carries_test_output(self):
        """남긴 파일만으로 실패했어도 그때 테스트가 낸 출력이 단서다 — 알림 아래에 싣는다."""
        repo = self.make_repo({"shared/tests/test_left.sh": self.once("a", 'echo clue; touch "$TMPDIR/x"'), **OK_SH})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (0, ""), err)
        self.assertIn(ALARM % ("shared/tests/test_left.sh", "임시 파일을 남겼다") + "    | clue\n", err)

    def test_real_failure_stays_failed(self):
        repo = self.make_repo({"shared/tests/test_bad.sh": 'echo "  ✗ bad"; exit 1\n', **OK_SH})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (1, "FAILED shared/tests/test_bad.sh: bad\n    |   ✗ bad\n"))
        self.assertNotIn("알림: ", err)

    def test_mixed_names_in_one_file(self):
        """처음 a · b, 혼자 돌 때 b · c — 혼자 돌 때의 이름이 실패이고, 처음에만 난 이름은 알림이다."""
        body = self.once("m", 'echo "  ✗ a"; echo "  ✗ b"; exit 1') + 'echo "  ✗ b"; echo "  ✗ c"; exit 1\n'
        rc, out, err = self.run_all(self.make_repo({"shared/tests/test_mix.sh": body, **OK_SH}))
        self.assertEqual((rc, out), (1, "FAILED shared/tests/test_mix.sh: b\nFAILED shared/tests/test_mix.sh: c\n"
                                        "    |   ✗ b\n    |   ✗ c\n"))
        self.assertIn(ALARM % ("shared/tests/test_mix.sh", "a") + "    |   ✗ a\n    |   ✗ b\n", err)
        self.assertEqual(err.count("알림: "), 1)

    def test_notice_output_cannot_look_like_failure(self):
        body = ("import os\nimport unittest\n\n\nclass T(unittest.TestCase):\n    def test_1(self):\n"
                "        if not os.path.exists(%r):\n            open(%r, 'w').close()\n"
                "            self.fail('boom')\n") % (self.mark("py"), self.mark("py"))
        rc, out, err = self.run_all(self.make_repo({"tools/x/test_t.py": body, **OK_SH}))
        self.assertEqual((rc, out), (0, ""), err)
        self.assertIn((ALARM % ("tools/x/test_t.py", "FAIL: test_1 (test_t.T")).rstrip("\n"), err)
        self.assertIn("    | FAILED (failures=1)\n", err)
        self.assertEqual([l for l in err.split("\n") if l.startswith("FAILED")], [])

    def test_missing_result_is_not_retried(self):
        repo = self.make_repo({"shared/tests/test_kill.sh": self.once("k", KILL_RUN_ONE.rstrip("\n")),
                               "shared/tests/test_aa.sh": "exit 0\n"})
        out, err = self.start(repo).communicate(timeout=60)
        self.assertEqual(self.split_tail(out), "FAILED shared/tests/test_kill.sh: %s\n" % NO_RESULT)
        self.assertEqual(self.runs(), 1)

    def test_result_that_cannot_be_written_fails(self):
        """결과 파일을 쓰지 못한 테스트는 결과를 남기지 못한 것이다 — 통과로 세지 않는다."""
        repo = self.make_repo({"shared/tests/test_a.sh": 'mkdir "${TMPDIR%.t.*}.s/0002.out"\n',
                               "shared/tests/test_b.sh": 'echo "  ✗ b"; exit 1\n'})
        rc, out, err = self.run_all(repo, {"SUITE_JOBS": "1"})
        self.assertEqual((rc, out), (1, "FAILED shared/tests/test_b.sh: %s\n" % NO_RESULT), err)

    def test_skip_file_that_cannot_be_written_fails(self):
        repo = self.make_repo({"shared/tests/test_a.sh": 'mkdir "${TMPDIR%.t.*}.s/0002.skip"\n',
                               "shared/tests/test_b.sh": 'echo "  SKIP: b — no tool"\n'})
        rc, out, err = self.run_all(repo, {"SUITE_JOBS": "1"})
        self.assertEqual((rc, out), (1, "FAILED shared/tests/test_b.sh: %s\n" % NO_RESULT), err)

    def test_lost_unit_list_does_not_pass(self):
        """도는 중에 상태 폴더가 지워지면 모은 결과가 없다 — 통과로 끝내지 않는다."""
        repo = self.make_repo({"shared/tests/test_a.sh": 'rm -rf "${TMPDIR%.t.*}.s"\n',
                               "shared/tests/test_b.sh": 'echo "  ✗ b"; exit 1\n'})
        rc, _out, err = self.run_all(repo)
        self.assertEqual(rc, 2, err)

    def run_limited(self, repo, size, **extra):
        """파일 하나에 size 바이트까지만 쓸 수 있게 하고 돌린다 — 넘는 쓰기는 디스크가 찬 것처럼 실패한다."""
        def limit():
            signal.signal(signal.SIGXFSZ, signal.SIG_IGN)
            resource.setrlimit(resource.RLIMIT_FSIZE, (size, size))
        p = subprocess.run([BASH, "tools/suite/run-all.sh"], cwd=repo, env=clean_env(TMPDIR=self.tmp, **extra),
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True, preexec_fn=limit)
        return p.returncode, self.split_tail(p.stdout), p.stderr

    def test_half_written_result_fails(self):
        repo = self.make_repo({"shared/tests/test_a.sh": "printf '  ✗ %01000d\\n' 1; exit 1\n"})
        rc, out, err = self.run_limited(repo, 600)
        self.assertEqual((rc, out), (1, "FAILED shared/tests/test_a.sh: %s\n" % NO_RESULT), err)

    def test_unit_list_that_cannot_be_written_stops(self):
        repo = self.make_repo({"shared/tests/test_%s.sh" % ("a" * 100): "exit 1\n",
                               "shared/tests/test_b.sh": "touch '%s'\n" % self.mark("ran")})
        rc, out, err = self.run_limited(repo, 100)
        self.assertEqual((rc, out, os.path.exists(self.mark("ran"))), (2, "", False), err)   # 돌기 전에 멈춘다

    def test_python_names_do_not_need_a_temp_file(self):
        """bash 3.2 의 `<<<` 는 임시 파일을 만든다 — 만들지 못하면 폴더의 파일이 말없이 빠진다."""
        files = {"tools/x/test_%02d_%s.py" % (i, "a" * 30): "import nothing_here\n" for i in range(12)}
        files["shared/tests/test_ok.sh"] = "exit 0\n"   # 하나도 못 찾은 것과 가른다
        rc, out, err = self.run_limited(self.make_repo(files), 400)
        self.assertNotEqual(rc, 0, err)

    def test_final_list_that_cannot_be_written_stops(self):
        files = {"shared/tests/test_%d.sh" % i: "printf '  ✗ %0100d\\n' 1; exit 1\n" for i in range(5)}
        repo = self.make_repo(files)
        for jobs in ("4", "1"):   # 4 는 다시 돈 결과를, 1 은 처음 결과를 옮긴다
            rc, _out, err = self.run_limited(repo, 600, SUITE_JOBS=jobs)
            self.assertEqual(rc, 2, err)

    def test_result_folder_is_private(self):
        out = self.mark("mode")
        repo = self.make_repo({"shared/tests/test_a.sh": 'ls -ld "${TMPDIR%%.t.*}.s" | cut -c1-10 > "%s"\n' % out})
        self.assertEqual(self.run_all(repo)[0], 0)
        self.assertEqual(self.lines(out), ["drwx------"])

    def test_retry_runs_one_at_a_time(self):
        log = self.mark("log")
        body = '%secho %s+ >> "%s"; sleep 0.3; echo %s- >> "%s"\n'
        repo = self.make_repo({"shared/tests/test_%s.sh" % n: body % (self.once(n), n, log, n, log) for n in "abc"})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (0, ""), err)
        self.assertEqual(self.lines(log), ["a+", "a-", "b+", "b-", "c+", "c-"])

    def test_retry_without_result_keeps_first_failure(self):
        repo = self.make_repo({"shared/tests/test_a.sh": self.once("a") + KILL_RUN_ONE,
                               "shared/tests/test_b.sh": self.once("b")})
        out, err = self.start(repo).communicate(timeout=60)
        self.assertEqual(self.split_tail(out), "".join("FAILED shared/tests/test_%s.sh: once\n    |   ✗ once\n" % n for n in "ab"), err)
        self.assertEqual([l for l in err.split("\n") if l.startswith("알림: ")],
                         ["알림: 다시 돌 때 결과를 남기지 못한 파일이 2개다 — 동시에 돌아서 난 실패인지는 가리지 못했다"])

    def test_folder_path_in_name_is_not_a_notice(self):
        """실패 이름에 우리가 준 폴더 경로가 들어도, 늘 나는 실패를 알림으로 내지 않는다."""
        repo = self.make_repo({"shared/tests/test_a.sh":
                               'echo "  ✗ got ${TMPDIR}x"; echo "  ✗ cfg $CLAUDE_CONFIG_DIR"; exit 1\n', **OK_SH})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out.count("FAILED ")), (1, 2))
        self.assertNotIn("알림: ", err)

    def test_similar_names_stay_apart(self):
        repo = self.make_repo({"shared/tests/test_a.sh":
                               self.once("a", 'echo "  ✗ api.t.create"; exit 1') + 'echo "  ✗ api.t.delete"; exit 1\n', **OK_SH})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out), (1, "FAILED shared/tests/test_a.sh: api.t.delete\n    |   ✗ api.t.delete\n"))
        self.assertIn(ALARM % ("shared/tests/test_a.sh", "api.t.create"), err)

    def test_retry_gets_empty_folders(self):
        log = self.mark("log")
        repo = self.make_repo({"shared/tests/test_a.sh":
                               '(ls -A "$TMPDIR"; ls -A "$CLAUDE_CONFIG_DIR"; echo end) >> "%s"\n'
                               'touch "$TMPDIR/t" "$CLAUDE_CONFIG_DIR/c"\n' % log + self.once("a") + 'rm "$TMPDIR/t"\n', **OK_SH})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out, self.lines(log)), (0, "", ["end", "end"]), err)

    def test_late_child_of_first_run_does_not_fail_retry(self):
        """처음 돈 테스트의 자식이 뒤늦게 임시 폴더를 다시 만들어도, 다시 도는 테스트는 빈 폴더를 받는다."""
        repo = self.make_repo({
            "shared/tests/test_a.sh": self.once("a", '( sleep 1; mkdir -p "$TMPDIR/late" ) > /dev/null 2>&1 & exit 1'),
            "shared/tests/test_b.sh": "sleep 3\n"})
        rc, out, err = self.run_all(repo)
        self.assertEqual((rc, out, self.runs()), (0, "", 2), err)

    def once_repo(self, n):
        return self.make_repo({"shared/tests/test_%02d.sh" % i: self.once("n%d" % i) for i in range(n)})

    def test_over_ten_failures_not_retried(self):
        rc, out, err = self.run_all(self.once_repo(11))
        self.assertEqual((rc, out.count("FAILED "), self.runs()), (1, 11, 11))
        self.assertEqual([l for l in err.split("\n") if l.startswith("알림: ")],
                         ["알림: 실패했거나 결과를 남기지 못한 파일이 11개라 다시 돌리지 않았다(한도 10개) — "
                          "동시에 돌아서 난 실패인지는 가리지 못했다"])

    def test_missing_result_counts_toward_limit(self):
        files = {"shared/tests/test_%02d.sh" % i: self.once("n%d" % i) for i in range(10)}
        files["shared/tests/test_kill.sh"] = KILL_RUN_ONE
        out, err = self.start(self.make_repo(files)).communicate(timeout=60)
        self.assertEqual((out.count("FAILED "), self.runs()), (11, 10), err)
        self.assertIn("파일이 11개라 다시 돌리지 않았다", err)

    def test_ten_failures_are_retried(self):
        rc, out, err = self.run_all(self.once_repo(10))
        self.assertEqual((rc, out, self.runs(), err.count("알림: ")), (0, "", 20, 10))

    def test_jobs_one_does_not_retry(self):
        rc, out, err = self.run_all(self.once_repo(2), {"SUITE_JOBS": "1"})
        self.assertEqual((rc, out.count("FAILED "), self.runs()), (1, 2, 2))
        self.assertNotIn("알림: ", err)

    def test_single_file_is_not_retried(self):
        """하나만 돌았으면 동시에 돈 것이 없다 — 그 실패는 동시에 돌아서 난 것이 아니다."""
        rc, out, err = self.run_all(self.once_repo(1))
        self.assertEqual((rc, out, self.runs()), (1, "FAILED shared/tests/test_00.sh: once\n    |   ✗ once\n", 1))
        self.assertNotIn("알림: ", err)

    def test_retry_timing_line(self):
        path = self.out_file()
        repo = self.make_repo({"shared/tests/test_00.sh": self.once("a"), **OK_SH})
        self.run_all(repo, {"SUITE_TIMING_FILE": path, "SUITE_PEERS_PS_FILE": self.ps_file("")})
        rows = [l.split("\t") for l in self.lines(path)]
        self.assertEqual((rows[0][0], rows[-1][0], len(rows)), ("start", "end", 5))
        self.assertEqual(sorted(r[1:3] for r in rows[1:3]),
                         [["sh", "shared/tests/test_00.sh"], ["sh", "shared/tests/test_zz.sh"]])
        self.assertEqual(rows[3][1:3], ["retry", "shared/tests/test_00.sh"])

    def test_timing_note_from_retried_file_is_kept(self):
        """시간 기록 알림은 바퀴에 한 번뿐이다 — 다시 돌 파일이 처음 돌 때 냈어도 사라지지 않는다."""
        tdir = os.path.join(self.tmp, "tdir")
        os.makedirs(tdir)
        path = os.path.join(tdir, "t.tsv")
        repo = self.make_repo({"shared/tests/test_bad.sh": "rm -rf '%s'; echo '  ✗ bad'; exit 1\n" % tdir,
                               "shared/tests/test_zz.sh": 'while [ -e "%s" ]; do sleep 0.1; done; sleep 0.5\n' % tdir})
        rc, out, err = self.run_all(repo, {"SUITE_TIMING_FILE": path, "SUITE_PEERS_PS_FILE": self.ps_file("")})
        self.assertEqual(rc, 1)
        self.assertEqual([l for l in err.split("\n") if l.startswith("run-all: ")],
                         ["run-all: 시간 기록 파일에 쓸 수 없다 — 기록하지 않는다: " + path])

    def test_stop_during_retry_leaves_no_process(self):
        pid = self.mark("pid")
        repo = self.make_repo({"shared/tests/test_long.sh":
                               self.once("a") + 'echo $$ > "%s"; sleep 40\n' % pid, **OK_SH})
        self.check_stop(repo, [pid], signal.SIGTERM, 143)


if __name__ == "__main__":
    unittest.main()
