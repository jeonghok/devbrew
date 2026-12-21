#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""control_plane.roadmap_reports 가 로드맵 상태 계산을 동시에 돌린다 — 순서 · 겹침 · 한도 · 시간 예산 · 중단.

걸린 시간을 재지 않는다: 겹침은 서로를 기다리는 장벽으로, 중단은 자식이 다 뜬 것을 본 뒤에 일으켜 본다. 아래의 초는
고장 났을 때 시험이 멈추지 않게 하는 상한이다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_control_plane_parallel.py
"""
from __future__ import annotations

import json
import os
import signal
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from pathlib import Path
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
from conductor_branch_fixture import StateRepo  # noqa: E402
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import control_plane as cp  # noqa: E402

LIMIT = 60.0   # 고장 났을 때만 닿는 상한(초)
# roadmap_status.py 대역 — 옆의 plan.json 이 경로마다 할 일을 정한다(없으면 "*"). 뜨면 손자까지 띄운 뒤 pid 를 남긴다.
STUB = '''import json, os, subprocess, sys, time
here = os.path.dirname(os.path.abspath(__file__))
path = sys.argv[1]
with open(os.path.join(here, "plan.json"), encoding="utf-8") as fh:
    plan = json.load(fh)
kind = plan["kinds"].get(path) or plan["kinds"]["*"]
pids = [os.getpid()]
if kind == "hang":
    pids.append(subprocess.Popen([sys.executable, "-c", "import time; time.sleep(600)"]).pid)
name = os.path.join(here, path.replace("/", "_"))
with open(name + ".tmp", "w", encoding="utf-8") as fh:
    json.dump(pids, fh)
os.rename(name + ".tmp", name + ".pids")
if kind == "hang":
    time.sleep(600)
end = time.monotonic() + plan["limit"]
while len([n for n in os.listdir(here) if n.endswith(".pids")]) < plan["meet"]:
    if time.monotonic() > end:
        sys.exit("다른 상태 계산이 함께 뜨지 않았다")
    time.sleep(0.02)
if kind == "garbage":
    print("JSON 아님")
    sys.exit(2)
if kind == "silent":
    sys.exit(7)
print(json.dumps({"roadmap": path, "blocks": [], "exit": 0}))
'''
# 멈춘 상태 계산 앞의 control_plane 명령줄. 배경으로 띄운 셸은 SIGINT 를 무시로 물려주므로 파이썬의 기본 처리로 되돌린다.
DRIVER = '''import signal, sys
from pathlib import Path
sys.path.insert(0, sys.argv[1])
import control_plane as cp
signal.signal(signal.SIGINT, signal.default_int_handler)
cp.SCRIPTS = Path(sys.argv[2])
cp.SHOW_BUDGET = cp.STATUSLINE_BUDGET = 300.0
sys.exit(cp.main(sys.argv[3:]))
'''


def wait_until(check) -> bool:
    end = time.monotonic() + LIMIT
    while time.monotonic() < end:
        if check():
            return True
        time.sleep(0.02)
    return False


def alive(pid: int) -> bool:
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    return True


class Stubs:
    """임시 폴더의 roadmap_status.py 대역. meet 는 함께 떠 있어야 끝나는 수다."""

    def __init__(self, folder: Path, kinds: dict, meet: int = 0):
        self.folder = folder
        folder.mkdir()
        (folder / "roadmap_status.py").write_text(STUB, encoding="utf-8")
        (folder / "plan.json").write_text(json.dumps({"kinds": kinds, "meet": meet, "limit": LIMIT / 4}), encoding="utf-8")

    def pids(self) -> list:
        return [pid for f in sorted(self.folder.glob("*.pids")) for pid in json.loads(f.read_text(encoding="utf-8"))]

    def started(self) -> int:
        return len(list(self.folder.glob("*.pids")))

    def kill_left(self) -> None:
        for pid in self.pids():
            try:
                os.kill(pid, signal.SIGKILL)
            except ProcessLookupError:
                pass


class Reports(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.t = Path(tmp.name)
        self.repo = cp.Repo(str(self.t), cp.Deadline(300))
        self.cpus(4)

    def patch(self, *args, **kw):
        p = mock.patch.object(*args, **kw)
        self.addCleanup(p.stop)
        return p.start()

    def cpus(self, n):
        self.patch(os, "cpu_count", return_value=n)

    def reports(self, paths, unchecked=None, failed=(), repo=None):
        with mock.patch.object(cp, "candidates", return_value=(list(paths), unchecked or {}, set(failed))):
            return cp.roadmap_reports(repo or self.repo, {}, None)

    def stubs(self, kinds: dict, meet: int = 0) -> Stubs:
        s = Stubs(self.t / "stub", kinds, meet)
        self.addCleanup(s.kill_left)
        self.patch(cp, "SCRIPTS", s.folder)
        return s

    def spawned(self) -> list:
        """이 뒤로 띄운 자식 프로세스들."""
        procs, real = [], subprocess.Popen

        def popen(*args, **kw):
            procs.append(real(*args, **kw))
            return procs[-1]
        self.patch(cp.subprocess, "Popen", side_effect=popen)
        return procs

    # ── 순서 · 겹침 · 한도 ──

    def test_order_is_the_candidates_not_the_finish(self):
        last_done, finished = threading.Event(), []

        def fake(_repo, path):
            if path == "a":
                self.assertTrue(last_done.wait(LIMIT / 4), "첫 후보가 도는 동안 마지막 후보가 끝나지 않았다")
            finished.append(path)
            if path == "c":
                last_done.set()
            return {"path": path}

        self.patch(cp, "run_status", fake)
        self.assertEqual(self.reports(["a", "b", "c"]), [(p, {"path": p}) for p in ("a", "b", "c")])
        self.assertGreater(finished.index("a"), finished.index("c"))     # 양성 대조: 먼저 온 후보가 더 늦게 끝났다

    def test_status_processes_overlap_and_one_failure_stays_its_own(self):
        self.stubs({"*": "ok", "b": "garbage", "d": "silent"}, meet=4)    # 넷이 다 떠야 하나라도 끝난다
        got = self.reports(["a", "b", "c", "d"])
        self.assertEqual([p for p, _r in got], ["a", "b", "c", "d"])
        got = dict(got)
        for p in ("a", "c"):
            self.assertEqual(got[p], {"roadmap": p, "blocks": [], "exit": 0})
        self.assertEqual(got["b"], cp.failed_report("b", "상태 계산 출력을 읽지 못했다(rc 2)"))
        self.assertEqual(got["d"], cp.failed_report("d", "상태 계산 출력을 읽지 못했다(rc 7)"))

    def test_no_more_than_cpu_count_at_once(self):
        self.cpus(2)
        lock, third, pair, running = threading.Lock(), threading.Event(), threading.Barrier(2), []

        def fake(_repo, path):
            with lock:
                running.append(path)
                if len(running) > 2:
                    third.set()
            pair.wait(LIMIT / 4)                                          # 양성 대조: 둘은 함께 돈다
            third.wait(0.3)                                               # 한도가 없으면 셋째가 이 사이에 온다
            with lock:
                running.remove(path)
            return {}

        self.patch(cp, "run_status", fake)
        self.assertEqual(len(self.reports(list("abcd"))), 4)
        self.assertFalse(third.is_set(), "한도를 넘겨 셋이 함께 돌았다")

    def test_unknown_cpu_count_still_runs(self):
        self.cpus(None)
        self.patch(cp, "run_status", lambda _repo, path: {"path": path})
        self.assertEqual(self.reports(["a", "b"]), [("a", {"path": "a"}), ("b", {"path": "b"})])

    def test_unreadable_candidates_do_not_run_status(self):
        calls = []
        self.patch(cp, "run_status", lambda _repo, path: calls.append(path) or {"path": path})
        got = self.reports(["a", "b", "c"], {"a": "못 읽음", "c": "머리말"}, {"a"})
        self.assertEqual(got, [("a", cp.failed_report("a", "못 읽음")), ("b", {"path": "b"}),
                               ("c", cp.unreadable_report("c", "머리말"))])
        self.assertEqual(calls, ["b"])
        self.assertEqual(self.reports([]), [])

    # ── 시간 예산 · 남은 자식 ──

    def assert_all_gone(self, procs, stubs):
        self.assertEqual([p.pid for p in procs if p.returncode is None], [], "거두지 않은 자식이 있다")
        self.assertTrue(wait_until(lambda: not any(alive(p) for p in stubs.pids())), "자식 · 손자가 살아남았다")

    def test_budget_is_shared_and_leaves_no_child(self):
        stubs, procs = self.stubs({"*": "hang"}), self.spawned()
        self.cpus(2)                                                      # 다섯 가운데 셋은 줄을 선다
        start = time.monotonic()
        with self.assertRaises(cp.TimedOut):
            self.reports(list("abcde"), repo=cp.Repo(str(self.t), cp.Deadline(1.0)))
        self.assertLess(time.monotonic() - start, LIMIT)                  # 자식은 600초를 잔다
        self.assertTrue(procs)
        self.assert_all_gone(procs, stubs)

    def test_one_over_budget_stops_the_running_others(self):
        stubs, procs, real = self.stubs({"*": "hang"}), self.spawned(), cp.run_status

        def fake(repo, path):
            if path != "c":
                return real(repo, path)
            self.assertTrue(wait_until(lambda: stubs.started() == 2), "다른 둘이 함께 뜨지 않았다")
            raise cp.TimedOut("상태 계산 c")

        self.patch(cp, "run_status", fake)
        start = time.monotonic()
        with self.assertRaisesRegex(cp.TimedOut, "상태 계산 c"):
            self.reports(["a", "b", "c"])
        self.assertLess(time.monotonic() - start, 2 * LIMIT)              # 예산은 300초다 — 끝까지 기다리지 않았다
        self.assertEqual((len(procs), len(stubs.pids())), (2, 4))         # 양성 대조: 자식 둘 · 손자 둘이 떠 있었다
        self.assert_all_gone(procs, stubs)

    def test_child_started_while_stopping_is_killed(self):
        stubs, deadline, procs, real = self.stubs({"*": "hang"}), cp.Deadline(300), [], subprocess.Popen

        def popen(*args, **kw):
            procs.append(real(*args, **kw))
            deadline.stop()                                               # 띄운 뒤 · 적기 전에 멈춤이 온 경우
            return procs[-1]

        with mock.patch.object(cp.subprocess, "Popen", side_effect=popen), self.assertRaises(cp.TimedOut):
            cp.run_status(cp.Repo(str(self.t), deadline), "a")
        self.assertGreater(deadline.end, time.monotonic(), "멈춤을 보지 못하고 예산을 다 기다렸다")
        self.assertEqual(len(procs), 1)
        self.assert_all_gone(procs, stubs)

    def test_failure_does_not_spend_the_callers_budget(self):
        seen = []

        def fake(repo, path):
            seen.append(repo.deadline.end)
            raise RuntimeError("터짐")

        self.patch(cp, "run_status", fake)
        with self.assertRaisesRegex(RuntimeError, "터짐"):
            self.reports(["a"])
        self.assertGreater(self.repo.deadline.left("다음 일"), 0)         # 수집기는 같은 예산으로 다음 칸을 읽는다
        self.assertAlmostEqual(seen[0], self.repo.deadline.end, delta=LIMIT)   # 새 예산이 아니라 남은 예산이다


class Cancelled(StateRepo):
    """진짜 명령줄에 신호를 보낸다 — 로드맵 둘의 상태 계산이 함께 멈춰 있을 때."""

    def cancel(self, sig, *args, started=2):
        stubs = Stubs(self.t / "stub", {"*": "hang"})
        try:
            return self.cancel_with(stubs, sig, args, started)
        finally:
            stubs.kill_left()                                             # tearDown 이 pid 파일을 지우기 전에

    def cancel_with(self, stubs, sig, args, started):
        with open(str(self.t / "out"), "w+", encoding="utf-8") as out:
            proc = subprocess.Popen([sys.executable, "-c", DRIVER, str(Path(cp.__file__).resolve().parent), str(stubs.folder), *args],
                                    cwd=str(self.w), stdin=subprocess.DEVNULL, stdout=out, stderr=subprocess.DEVNULL)
            try:
                self.assertTrue(wait_until(lambda: stubs.started() == started), "상태 계산이 뜨지 않았다")
                proc.send_signal(sig)
                rc = proc.wait(LIMIT)                                     # 예산은 300초다
            finally:
                proc.kill()
                proc.wait()
            out.seek(0)
            text = out.read()
        self.assertEqual(len(stubs.pids()), 2 * started)
        self.assertTrue(wait_until(lambda: not any(alive(p) for p in stubs.pids())), "자식 · 손자가 살아남았다")
        return rc, text

    @unittest.skipIf((os.cpu_count() or 1) < 2, "프로세서가 하나면 둘이 함께 뜨지 않는다")
    def test_sigterm_show_json(self):
        rc, text = self.cancel(signal.SIGTERM, "show", "--json")
        self.assertEqual(rc, 0)
        self.assertIn("취소 신호 %d" % signal.SIGTERM, json.loads(text)["select_error"])

    def test_sigterm_statusline(self):                                    # 상태줄은 하나씩 돈다 — 하나가 멈춰 있는 동안 둘째는 뜨지 않는다
        self.assertEqual(self.cancel(signal.SIGTERM, "statusline", started=1), (0, cp.TIMED_OUT_LINE + "\n"))

    @unittest.skipIf((os.cpu_count() or 1) < 2, "프로세서가 하나면 둘이 함께 뜨지 않는다")
    def test_ctrl_c_show(self):
        rc, text = self.cancel(signal.SIGINT, "show")
        self.assertNotEqual(rc, 0)
        self.assertEqual(text, "")


class SurfaceConcurrency(StateRepo):
    """상태줄은 로드맵을 하나씩, show · show --json 은 동시에 — 진짜 명령 함수를 프로세스 안에서 부른다(상태 계산만 대역).
    고정 틀(StateRepo)의 로드맵은 둘(알파 · 베타)이다 — 명령이 시간 초과 · 실패로 일찍 끝나 아무것도 못 쟀을 때 통과하지 않게
    상태 계산을 정확히 ROADMAPS_IN_FIXTURE 번 불렀는지도 본다."""
    ROADMAPS_IN_FIXTURE = 2

    def setUp(self):
        super().setUp()
        self.patch_(os, "cpu_count", return_value=4)
        self.patch_(os, "getcwd", return_value=str(self.w))
        self.patch_(cp, "stdin_dir", return_value=str(self.w))
        self.patch_(cp, "STATUSLINE_BUDGET", 300.0)                       # 부하가 큰 기계에서 3초 예산에 걸리지 않게 — 명령이 호출 때 모듈 값을 읽는다
        self.patch_(cp, "SHOW_BUDGET", 300.0)
        self.patch_(sys, "stdout", new=mock.Mock())                       # 명령이 찍는 글은 이 시험의 관심 밖이다

    def patch_(self, *args, **kw):
        p = mock.patch.object(*args, **kw)
        self.addCleanup(p.stop)
        return p.start()

    def run_all(self, command, wait):
        """명령을 한 번 돌리고 (상태 계산을 부른 횟수, 둘이 한꺼번에 돈 적이 있는가) 를 돌려준다.
        wait 는 먼저 온 계산이 다른 계산을 기다리는 상한(초)이다 — 둘째가 오는 순간 풀린다."""
        lock, state, both = threading.Lock(), {"now": 0, "calls": 0}, threading.Event()

        def fake(_repo, path):
            with lock:
                state["calls"] += 1
                state["now"] += 1
                if state["now"] > 1:
                    both.set()
            both.wait(wait)
            with lock:
                state["now"] -= 1
            return {"roadmap": path, "blocks": [], "exit": 0}

        self.patch_(cp, "run_status", fake)
        command()
        return state["calls"], both.is_set()

    def test_statusline_computes_one_roadmap_at_a_time(self):
        # 겹치지 않음은 창 안에서만 볼 수 있다 — 짧은 창(0.3초)을 둔다. 고장 난 쪽(동시)은 둘째가 오는 즉시 잡힌다.
        calls, overlapped = self.run_all(cp.cmd_statusline, 0.3)
        self.assertEqual(calls, self.ROADMAPS_IN_FIXTURE, "상태줄이 로드맵마다 상태를 계산하지 않았다")
        self.assertFalse(overlapped, "상태줄이 상태 계산을 겹쳐 돌렸다")

    def test_show_and_show_json_still_overlap(self):
        for name, command in (("show", lambda: cp.cmd_show(False, None)), ("show --json", cp.cmd_show_json)):
            with self.subTest(name):
                calls, overlapped = self.run_all(command, LIMIT / 4)      # 상한이다 — 둘째가 오면 곧바로 풀린다
                self.assertEqual(calls, self.ROADMAPS_IN_FIXTURE)
                self.assertTrue(overlapped, "%s 가 상태 계산을 겹쳐 돌리지 않았다" % name)


if __name__ == "__main__":
    unittest.main()
