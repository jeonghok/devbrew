#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conductor_ledger.py — 기계 상태 쓰기 · 표지 · 로드맵 찾기.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py
"""
from __future__ import annotations

import fcntl
import io
import json
import os
import re
import shlex
import shutil
import signal
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unicodedata
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
sys.path.insert(0, str(Path(__file__).resolve().parent))   # team 형식 · 상태 브랜치 픽스처(test_leader_seat.TeamRepo)
import conductor_ledger as L  # noqa: E402
import conductor_state as cs  # noqa: E402
import conductor_toc as TOC  # noqa: E402
import repo_defaults  # noqa: E402
import suite_lock  # noqa: E402
import team_files as TF  # noqa: E402
import team_layout as TL  # noqa: E402
import test_leader_seat as TLS  # noqa: E402
from conductor_branch_fixture import BETA, copy_repo, init_bare  # noqa: E402
import leader_seat as LS  # noqa: E402

SID, OTHER = "session-aaaa1111", "session-bbbb2222"
RM = "plan/rm/roadmap.md"
# PATH 에 진짜 `hc` 를 두지 않는다 — 등록이 이 컴퓨터에 떠 있는 터미널 이름을 읽는다.
ENV = dict(os.environ, GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_NOSYSTEM="1", PATH="/usr/bin:/bin:/usr/sbin:/sbin")

# 시작 승인 절을 쓰던 판이 실제로 쓴 기계 상태 글(그 판의 render_machine 출력 그대로).
OLD_MACHINE = (
    "---\ntype: conductor-machine\nroadmap: docs/superpowers/roadmaps/rm/roadmap.md\nwriter: spec-distill 8.9.1\n---\n\n"
    "## PR\n\n\n## 실행 원장\n\n\n## 자원\n\n\n## 살아 있는 agent\n\n\n## 기다리는 질문\n\n\n"
    "## 쌓인 기록\n\n\n## 레포 설정\n\n\n## 시작 승인\n\n"
    "- session-aaaa1111 · 2026-10-18 10:00 · 남은 에픽 2 · agent 약 6\n"
)


def sh(cwd, *args):
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@x", "-c", "commit.gpgsign=false", *args],
                          cwd=str(cwd), env=ENV, capture_output=True, encoding="utf-8", check=True).stdout


def roadmap(blocks):
    head = "---\ntype: roadmap\nsource_brief: b.md\n---\n\n# r\n\n## 에픽\n\n"
    tail = "## 결정 기록\n\n## 재분해 이력\n\n- 없음\n\n## 위험 번호표\n"
    return head + blocks + tail


BLOCK = ("### A1 — 가\n- 의도: 가\n- 범위:\n  - 한다: x\n  - 안 한다: y\n- 의존: 없음\n- 브랜치: feature/a1\n"
         "- 묶음: A1.md\n- 경로 예약: 없음\n\n"
         "### A2 — 나\n- 의도: 나\n- 범위:\n  - 한다: z\n  - 안 한다: w\n- 의존: 없음\n- 브랜치: feature/a2\n"
         "- 묶음: A2.md\n- 경로 예약: 없음\n\n")


class Repo(unittest.TestCase):
    """원격(bare, 기본 브랜치 trunk)과 클론 하나. self.w 가 작업 레포.
    클래스마다 한 번 견본을 짓고 케이스마다 그 사본(copy_repo)을 받는다 — 견본은 읽기만 한다."""
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls._tpl = Path(tempfile.mkdtemp())
        cls.addClassCleanup(shutil.rmtree, str(cls._tpl), True)
        o, w = cls._tpl / "o.git", cls._tpl / "w"
        init_bare(o)
        subprocess.run(["git", "clone", "-q", str(o), str(w)], env=ENV, capture_output=True, check=True)
        sh(w, "checkout", "-q", "-B", "trunk")
        (w / "plan/rm").mkdir(parents=True)
        (w / RM).write_text(roadmap(BLOCK), encoding="utf-8")
        (w / "notes.md").write_text("---\ntype: note\n---\n", encoding="utf-8")
        sh(w, "add", "-A")
        sh(w, "commit", "-qm", "base")
        sh(w, "push", "-q", "origin", "trunk")
        sh(w, "remote", "set-head", "origin", "--auto")

    def setUp(self):
        self.t = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, str(self.t), True)   # 가장 먼저 건다 — 가장 늦게(chmod 되돌리기 뒤) 돈다
        copy_repo(self._tpl, self.t)
        self.o, self.w = self.t / "o.git", self.t / "w"
        path = mock.patch.dict(os.environ, {"PATH": ENV["PATH"]})   # `cli` 는 이 프로세스에서 돈다
        path.start()
        self.addCleanup(path.stop)

    def cli(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = L.main(["--root", str(self.w), *args])
        return rc, buf.getvalue()

    def gh_origin(self):
        """가짜 gh 를 부르는 사례 — 픽스처의 origin 은 로컬 경로라 gh_repo 가 슬러그를 뽑지 못한다. 슬러그만 바꾼다 — gh 에 넘기는
        `gh_slug` 와 owner 를 읽는 `origin_slug` 둘 다(같은 origin 의 두 얼굴)."""
        from unittest import mock
        for name in ("origin_slug", "gh_slug"):
            patch = mock.patch.object(L.gh_repo, name, return_value=("github.com", "me", "r"))
            patch.start()
            self.addCleanup(patch.stop)

    def stop(self, p):
        """띄운 자식을 정리한다 — 테스트가 도중에 실패해도 남지 않게 addCleanup 에 건다."""
        if p.poll() is None:
            p.kill()
            p.wait()
        for f in (p.stdin, p.stdout, p.stderr):
            if f is not None and not f.closed:
                f.close()


class Fixture(unittest.TestCase):
    def test_roadmap_fixture_parses(self):
        import roadmap_model as M
        _m, blocks, _r, _k, errors = M.parse_roadmap(roadmap(BLOCK))
        self.assertEqual(errors, [])
        self.assertEqual([b["id"] for b in blocks], ["A1", "A2"])


class Marker(Repo):
    def test_claim_held_other(self):
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID)[0], 0)
        rc, out = self.cli("claim", "--roadmap", RM, "--session", SID)
        self.assertEqual((rc, out.strip()), (0, "held"))
        rc, out = self.cli("claim", "--roadmap", RM, "--session", OTHER)
        self.assertEqual(rc, 5)
        self.assertIn(SID, out)
        self.assertIn("읽기 전용", out)

    def test_write_needs_marker(self):
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                           "--cells", "worktree · /x · A1 · 설계 · 2026-10-18")
        self.assertEqual(rc, 5)
        self.assertIn("읽기 전용", out)

    def test_add_drop_round_trip(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, _o = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                          "--cells", "worktree · /x · A1 · 설계 · 가 · 나")
        self.assertEqual(rc, 0)
        data = cs.load(L.mpath(self.w, RM), RM)
        self.assertEqual(data["자원"][0]["만든 때"], "가 · 나")
        self.assertEqual(self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "자원",
                                  "--where", "경로=/x")[0], 0)
        self.assertEqual(cs.load(L.mpath(self.w, RM), RM)["자원"], [])
        self.assertEqual(self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "자원",
                                  "--where", "경로=/x")[0], 1)

    def rows(self, section):
        return [" · ".join(r.values()) for r in cs.load(L.mpath(self.w, RM), RM)[section]]

    def test_drop_narrows_to_one_epic_with_a_second_condition(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        drop = ("drop", "--roadmap", RM, "--session", SID, "--section")
        for epic in ("A1", "A2"):
            self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원", "--cells", "worktree · /x · %s · 설계 · 때" % epic)
        before = L.mpath(self.w, RM).read_bytes()
        rc, out = self.cli(*drop, "자원", "--where", "경로=/x")
        self.assertEqual((rc, L.mpath(self.w, RM).read_bytes()), (2, before), out)
        for row in self.rows("자원"):
            self.assertIn(row, out)
        for bad in (("경로=/x", "에픽=A1", "종류=worktree"), ("경로=/x", "에픽"), ("경로=/x", "없는 칸=A1")):
            rc, out = self.cli(*drop, "자원", *(w for cell in bad for w in ("--where", cell)))
            self.assertEqual((rc, L.mpath(self.w, RM).read_bytes()), (2, before), out)
        for where in (("경로=/x", "에픽=A3"), ("에픽=A1", "에픽=A2")):   # 모두 맞는 줄만 고른다
            self.assertEqual(self.cli(*drop, "자원", "--where", where[0], "--where", where[1])[0], 1)
        self.assertEqual(self.cli(*drop, "자원", "--where", "경로=/x", "--where", "에픽=A1")[0], 0)
        self.assertEqual(self.rows("자원"), ["worktree · /x · A2 · 설계 · 때"])

    def test_drop_in_a_section_without_an_epic_column_does_not_stop(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        L.update(self.w, RM, SID, lambda d: d["PR"].extend(
            dict.fromkeys(cs.COLUMNS["PR"], "-") | {"브랜치": b, "상태": "PR 0개"} for b in ("feature/a1", "feature/a2")))
        rc, out = self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "PR", "--where", "상태=PR 0개")
        self.assertEqual((rc, self.rows("PR")), (0, []), out)

    def test_wrong_cell_count(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "PR", "--cells", "feature/a1 · #3")
        self.assertEqual(rc, 2)
        self.assertIn("칸 9개", out)

    def test_broken_machine_state_is_not_overwritten(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        path = L.mpath(self.w, RM)
        path.write_text("깨진 글\n", encoding="utf-8")
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                           "--cells", "worktree · /x · A1 · 설계 · t")
        self.assertEqual(rc, 3)
        self.assertEqual(path.read_text(encoding="utf-8"), "깨진 글\n")


# 진짜 프로세스로 장부 명령을 부른다. argv: <scripts> <잠금을 기다리는 초 | -> <flock 을 못 쓰는 자리면 1 | 기다림을 알리면 say | 0> <명령 …>
# `ready` 를 낸 뒤 표준 입력의 한 줄을 받고 시작한다 — 여럿을 같은 때에 출발시키려는 것이다. say 면 남이 쥔
# 잠금을 처음 만났을 때 `waiting` 을 낸다.
LEDGER_CHILD = '''
import errno, fcntl, sys
sys.path.insert(0, sys.argv[1])
import conductor_ledger as L
if sys.argv[2] != "-":
    import ledger_lock
    ledger_lock.WAIT_SECONDS = float(sys.argv[2])
real, met = fcntl.flock, []
def flock(*a):
    if sys.argv[3] == "1":
        raise OSError(errno.ENOTSUP, "unsupported")
    try:
        return real(*a)
    except BlockingIOError:
        if sys.argv[3] == "say" and not met:
            met.append(1)
            print("waiting", file=sys.__stderr__, flush=True)
        raise
fcntl.flock = flock
print("ready", file=sys.__stderr__, flush=True)
sys.stdin.readline()
sys.exit(L.main(sys.argv[4:]))
'''
LOCK_HOLDER = '''
import fcntl, os, sys
fd = os.open(sys.argv[1], os.O_RDONLY)
fcntl.flock(fd, fcntl.LOCK_EX)
print("held", flush=True)
sys.stdin.readline()
'''


class LedgerLock(Repo):
    """`update` 의 읽기 ~ 쓰기는 기계 상태 폴더의 잠금 안이다 — 겹쳐 부른 명령이 서로의 줄을 지우지 않는다."""

    def setUp(self):
        super().setUp()
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.path = L.mpath(self.w, RM)
        self.mdir = self.path.parent

    def start(self, *args, wait="-", no_flock=False, say=False):
        mode = "1" if no_flock else "say" if say else "0"
        p = subprocess.Popen([sys.executable, "-c", LEDGER_CHILD, str(SCRIPTS), wait, mode,
                              "--root", str(self.w), *args], env=dict(ENV, PYTHONDONTWRITEBYTECODE="1"),
                             stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8")
        self.addCleanup(self.stop, p)
        self.assertEqual(p.stderr.readline(), "ready\n")
        return p

    def finish(self, p):
        out, err = p.communicate(timeout=900)
        return p.returncode, out, err

    def call(self, *args, **kw):
        p = self.start(*args, **kw)
        p.stdin.write("\n")
        return self.finish(p)

    def add_args(self, path, session=SID):
        return ("add", "--roadmap", RM, "--session", session, "--section", "자원",
                "--cells", "tmp · %s · A1 · 일 · t" % path)

    def tmp_args(self, name):
        return ("resource-dir", "--roadmap", RM, "--session", SID, "--kind", "tmp", "--name", name)

    def hold(self):
        """다른 프로세스가 잠금을 쥔다 — 표준 입력을 닫거나 죽이면 풀린다."""
        p = subprocess.Popen([sys.executable, "-c", LOCK_HOLDER, str(self.mdir)], stdin=subprocess.PIPE,
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, encoding="utf-8")
        self.addCleanup(self.stop, p)
        self.assertEqual(p.stdout.readline(), "held\n")
        return p

    def rows(self):
        return [r["경로"] for r in cs.load(self.path, RM)["자원"]]

    def test_calls_started_together_keep_every_row(self):
        seed = ["/seed/%d" % i for i in range(1500)]   # 장부가 크면 읽기 ~ 쓰기가 길어 겹침이 드러난다
        L.update(self.w, RM, SID, lambda d: d["자원"].extend(
            {"종류": "tmp", "경로": p, "에픽": "-", "용도": "-", "만든 때": "t"} for p in seed))
        want = list(seed)
        for round_ in range(3):
            adds = ["/add/%d-%d" % (round_, i) for i in range(4)]
            ps = [self.start(*self.add_args(path), wait="600") for path in adds]   # 컴퓨터가 느려도 한도를 넘지 않게
            ps += [self.start(*self.tmp_args("r%d-%d" % (round_, i)), wait="600") for i in range(4)]
            for p in ps:
                p.stdin.write("\n")
                p.stdin.flush()
            done = [self.finish(p) for p in ps]
            self.assertEqual([(rc, err) for rc, _out, err in done], [(0, "")] * len(ps))
            want += adds + [out[:-1] for _rc, out, _err in done[len(adds):]]
            self.assertEqual(sorted(self.rows()), sorted(want), "round %d" % round_)

    def test_lock_held_past_the_wait(self):
        self.hold()
        before = self.path.read_bytes()
        rc, out, _err = self.call(*self.add_args("/x"), wait="0.3")
        self.assertEqual(rc, 3, out)
        self.assertNotIn("내부 오류", out)   # 부르는 쪽이 다루는 실패(Fail)로 낸다
        self.assertIn("다시 부른다", out)
        rc, out, err = self.call(*self.tmp_args("A1"), wait="0.3")
        self.assertEqual(rc, 0, out + err)
        self.assertTrue(Path(out[:-1]).is_dir())
        self.assertEqual(out.count("\n"), 1, out)
        self.assertEqual(len(err.splitlines()), 1, err)
        self.assertIn("적지 못했다", err)
        self.assertNotIn("다시 부른다", err)   # 폴더는 이미 있다 — 다시 부르면 앞의 것이 적히지 않은 채 남는다
        rc, out, _err = self.call(*self.add_args("/x", session=OTHER), wait="0.3")
        self.assertEqual(rc, 5, out)   # 표지를 쥐지 않은 쪽은 잠금을 기다리지 않고 전처럼 거절된다
        self.assertEqual(self.path.read_bytes(), before)

    def test_cleanup_that_removed_the_worktree_but_not_its_row_says_so(self):
        """다시 부르면 「폴더가 없다」 로 거절된다 — 남은 일은 그 줄을 빼는 것뿐이다."""
        p = self.t / "wt"
        sh(self.w, "worktree", "add", "-q", "-b", "feature/a1", str(p))
        self.assertEqual(self.call(*self.add_args(p))[0], 0)
        holder = self.hold()
        rc, out, _err = self.call("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p), wait="0.3")
        self.assertEqual((rc, p.exists(), self.rows()), (3, False, [str(p)]), out)
        self.assertNotIn("다시 부른다", out)
        self.assertIn("경로=%s" % p, out)
        holder.stdin.close()
        holder.wait()
        rc, out, _err = self.call("drop", "--roadmap", RM, "--session", SID, "--section", "자원", "--where", "경로=%s" % p)
        self.assertEqual((rc, self.rows()), (0, []), out)

    def test_killed_holder_does_not_block(self):
        holder = self.hold()
        self.assertEqual(self.call(*self.add_args("/x"), wait="0.3")[0], 3)
        holder.kill()
        holder.wait()
        rc, out, err = self.call(*self.add_args("/x"), wait="0.3")
        self.assertEqual((rc, err), (0, ""), out)
        self.assertEqual(self.rows(), ["/x"])

    def test_marker_taken_while_waiting_writes_nothing(self):
        holder = self.hold()
        p = self.start(*self.add_args("/x"), wait="600", say=True)
        p.stdin.write("\n")
        p.stdin.flush()
        self.assertEqual(p.stderr.readline(), "waiting\n")   # 잠금 앞의 표지 확인을 이미 지났다
        cs.takeover(self.mdir, OTHER)
        holder.stdin.close()
        rc, out, _err = self.finish(p)
        self.assertEqual(rc, 5, out)
        self.assertEqual(self.rows(), [])

    def test_interrupt_while_opening_the_lock_stays_an_interrupt(self):
        real = os.open

        def interrupted(path, *args, **kwargs):
            if str(path) == str(self.mdir):
                raise KeyboardInterrupt()
            return real(path, *args, **kwargs)
        with mock.patch("os.open", interrupted), self.assertRaises(KeyboardInterrupt):
            self.cli(*self.add_args("/x"))
        self.assertEqual(self.rows(), [])

    def test_lock_that_cannot_be_taken_is_said_and_the_write_goes_on(self):
        rc, out, err = self.call(*self.add_args("/no-flock"), no_flock=True)
        self.assertEqual((rc, len(err.splitlines())), (0, 1), out + err)
        os.chmod(str(self.mdir), 0o300)   # 폴더를 읽기로 열 수 없다 — 안의 파일은 읽고 쓸 수 있다
        try:
            rc, out, err = self.call(*self.add_args("/no-open"))
        finally:
            os.chmod(str(self.mdir), 0o755)
        self.assertEqual((rc, len(err.splitlines())), (0, 1), out + err)
        self.assertEqual(self.rows(), ["/no-flock", "/no-open"])


class Together(TLS.TeamRepo):
    """여러 명령이 같은 때에 기계 상태를 쓴다 — 어느 쪽의 줄도 사라지지 않는다. 잠금을 쥔 앞 명령의 자리는 테스트가 맡는다."""
    ROW = "worktree · %s · A1 · 설계 · t"

    def setUp(self):
        super().setUp()
        self.rm, self.path = TLS.rm(TLS.ALPHA), L.mpath(self.w, TLS.rm(TLS.ALPHA))

    def load(self):
        return cs.load(self.path, self.rm)

    def cmd(self, name, *args):
        return [sys.executable, str(SCRIPTS / "conductor_ledger.py"), "--root", str(self.w), name, "--roadmap", self.rm, *args]

    def add(self, path):
        return self.cmd("add", "--session", TLS.SID, "--section", "자원", "--cells", self.ROW % path)

    def paths(self):
        return sorted(r["경로"] for r in self.load()["자원"])

    def write_first(self, start, wait):
        """앞 명령이 읽은 뒤 저장하기 전에 `start` 로 뒤 명령을 띄운다. `wait(None 또는 초)` 는 그것이 끝나기를 기다린다."""
        with cs.locked(self.path.parent):
            data = self.load()
            start()
            wait(1)   # 잠금을 보지 않는 명령이면 이 사이에 쓴다
            data["자원"].append(L.split_cells("자원", self.ROW % "/first"))
            cs.save(self.path, self.rm, data, TLS.SID)
        wait(None)

    def test_commands_started_together_keep_every_row(self):
        procs = []

        def wait(limit):
            end = None if limit is None else time.monotonic() + limit   # 모두 합쳐 limit 초 — 잠금을 원장 명령의 한도보다 짧게 쥔다
            for p in procs:
                try:
                    p.wait(None if end is None else max(0, end - time.monotonic()))
                except subprocess.TimeoutExpired:
                    pass
        self.write_first(lambda: procs.extend(subprocess.Popen(self.add("/%d" % i), stdout=subprocess.DEVNULL) for i in range(4)), wait)
        self.assertEqual([p.returncode for p in procs], [0] * 4)
        self.assertEqual(self.paths(), ["/0", "/1", "/2", "/3", "/first"])

    def test_every_other_writer_of_the_trust_rows(self):
        """원장 명령을 거치지 않고 `확인한 끝` 절을 고쳐 쓰는 자리들."""
        w, tip, ends = str(self.w), self.tip(), lambda: [r["끝"] for r in self.load()[cs.TRUST]]
        made = "a" * 40
        record = ("record_own", lambda: LS.CB.record_own(w, self.rm, TLS.SID, [made]), lambda: made in ends())
        for name, run, want in (record,
                                ("settle", lambda: LS.settle(w, self.rm, TLS.SID, tip), lambda: made not in ends()),
                                record,   # `confirm_at` 이 지울 줄을 다시 둔다
                                ("confirm_at", lambda: LS.confirm_at(w, self.rm, TLS.SID, tip), lambda: ends() == [tip]),
                                ("_clear_trust", lambda: LS.CB._clear_trust(w, self.rm, TLS.SID), lambda: ends() == [])):
            with self.subTest(name):
                self.assertFalse(want())
                other = threading.Thread(target=run)
                self.write_first(other.start, other.join)
                self.assertTrue(want())
                self.assertEqual(self.paths(), ["/first"])
                L.update(self.w, self.rm, TLS.SID, lambda d: d["자원"].clear())

    def test_settle_that_only_narrows_waits_too(self):
        """남의 고침이 있어 확인한 끝을 옮기지 못하고 버려진 「씀」 줄만 지울 때도 앞 명령의 저장을 기다린다."""
        w, made, why = str(self.w), "a" * 40, lambda: [r["까닭"] for r in self.load()[cs.TRUST]]
        LS.confirm_at(w, self.rm, TLS.SID, self.tip())
        LS.CB.record_own(w, self.rm, TLS.SID, [made])
        self.assertEqual(why(), list(cs.TRUST_WHY))
        tip, found = self.foreign_edit(), []
        other = threading.Thread(target=lambda: found.append(LS.settle(w, self.rm, TLS.SID, tip)))
        self.write_first(other.start, other.join)
        self.assertEqual((found, why(), self.paths()), ([1], [cs.TRUST_WHY[0]], ["/first"]))

    def test_settle_measured_before_another_write(self):
        """재는 동안 다른 명령이 `확인한 끝` 에 더한 줄은 잰 적이 없으므로 줄이지 않는다."""
        LS.CB.record_own(str(self.w), self.rm, TLS.SID, ["a" * 40])   # 이 줄 때문에 줄일 것이 있다
        row = {"끝": "b" * 40, "까닭": cs.TRUST_WHY[1], "때": "2026-12-25 03:00 +0900", "세션": TLS.SID}
        measure = LS.TS.split_edits

        def then_write(*args):   # settle 이 절을 읽은 뒤에만 불린다
            data = self.load()
            if row not in data[cs.TRUST]:
                data[cs.TRUST].append(row)
                cs.save(self.path, self.rm, data, TLS.SID)
            return measure(*args)
        with mock.patch.object(LS.TS, "split_edits", then_write):
            LS.settle(str(self.w), self.rm, TLS.SID, self.tip())
        self.assertIn(row, self.load()[cs.TRUST])

    def test_lock_not_taken_in_time(self):
        """쓰지 않고 까닭을 낸다. 읽기만 하는 명령은 기다리지 않는다."""
        before = self.path.read_bytes()
        with cs.locked(self.path.parent), mock.patch.object(L.ledger_lock, "WAIT_SECONDS", 0.2):
            rc, out = self.cli("add", "--roadmap", self.rm, "--session", TLS.SID, "--section", "자원", "--cells", self.ROW % "/x")
            self.assertEqual(rc, 3, out)
            self.assertIn("기계 상태", out)
            self.assertEqual(self.cli("pending", "--roadmap", self.rm)[0], 0)
        self.assertEqual(self.path.read_bytes(), before)

    def test_file_system_without_locks(self):
        """파일 잠금이 안 되는 파일 시스템 — 한 줄을 알리고 잠금 없이 쓴다."""
        with mock.patch.object(cs.fcntl, "flock", side_effect=OSError("unsupported")), redirect_stderr(io.StringIO()) as err:
            LS.CB.record_own(str(self.w), self.rm, TLS.SID, ["a" * 40])
        self.assertEqual(len(err.getvalue().splitlines()), 1, err.getvalue())
        self.assertIn("a" * 40, [r["끝"] for r in self.load()[cs.TRUST]])

    def test_a_killed_command_leaves_no_lock(self):
        code = "import sys, time; sys.path.insert(0, sys.argv[1]); import conductor_state as cs\nwith cs.locked(sys.argv[2]): print('ok', flush=True); time.sleep(60)"
        with subprocess.Popen([sys.executable, "-c", code, str(SCRIPTS), str(self.path.parent)], stdout=subprocess.PIPE) as p:
            self.assertEqual(p.stdout.readline(), b"ok\n")
            p.kill()
        with mock.patch.object(L.ledger_lock, "WAIT_SECONDS", 0.2):
            self.assertEqual(self.cli("add", "--roadmap", self.rm, "--session", TLS.SID, "--section", "자원", "--cells", self.ROW % "/x")[0], 0)

    def cli(self, *args):
        with redirect_stdout(io.StringIO()) as out:
            return L.main(["--root", str(self.w), *args]), out.getvalue()


class SessionDefault(Repo):
    """--session 을 안 주면 환경의 세션 번호를 쓰고, 그것도 없으면 아무것도 쓰지 않는다(E2 설계 §2)."""
    ENV_KEYS = ("DEVBREW_SPEC_DISTILL_SESSION_ID", "CLAUDE_CODE_SESSION_ID")

    def env(self, **kw):
        clean = {k: v for k, v in os.environ.items() if k not in self.ENV_KEYS}
        clean.update(kw)
        p = mock.patch.dict(os.environ, clean, clear=True)
        p.start()
        self.addCleanup(p.stop)

    def cli(self, *args):
        with redirect_stderr(io.StringIO()):   # 세션을 못 찾았다는 해결자의 stderr 줄은 이 클래스가 일부러 부른 길이다
            return super().cli(*args)

    def marker(self):
        return L.mpath(self.w, RM).parent / cs.MARKER

    def test_session_defaults_to_env(self):
        self.env(DEVBREW_SPEC_DISTILL_SESSION_ID="session-plan1-a")
        rc, _out = self.cli("claim", "--roadmap", RM)
        self.assertEqual(rc, 0)
        self.assertEqual(self.marker().read_text(encoding="utf-8"), "session-plan1-a\n")

    def test_missing_session_writes_nothing(self):
        self.env()
        rc, out = self.cli("claim", "--roadmap", RM)
        self.assertEqual(rc, 3)
        self.assertIn("[spec-distill] 세션 번호를 얻지 못했다", out)
        self.assertFalse(self.marker().exists())
        self.assertFalse(L.mpath(self.w, RM).exists())

    def test_missing_session_leaves_existing_state_byte_identical(self):
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID)[0], 0)
        before = (self.marker().read_bytes(), L.mpath(self.w, RM).read_bytes())
        self.env()
        for cmd in (("claim",), ("takeover",), ("release",)):
            rc, out = self.cli(*cmd, "--roadmap", RM)
            self.assertEqual(rc, 3, cmd)
            self.assertIn("세션 번호를 얻지 못했다", out)
        self.assertEqual((self.marker().read_bytes(), L.mpath(self.w, RM).read_bytes()), before)

    def test_empty_session_is_like_missing(self):
        self.env()
        rc, out = self.cli("claim", "--roadmap", RM, "--session", "")
        self.assertEqual(rc, 3)
        self.assertIn("세션 번호를 얻지 못했다", out)
        self.assertFalse(self.marker().exists())
        self.assertFalse(L.mpath(self.w, RM).exists())

    def writer_calls(self):
        return (
            ("add", "--section", "자원", "--cells", "worktree · /x · A1 · 설계 · t"),
            ("drop", "--section", "자원", "--where", "경로=/x"),
            ("cleanup", "--path", str(self.w / "nothing")),
            ("flush", "--epic", "A1", "--spec", str(self.w / "nothing.md")),
            ("pr-refresh",),
            ("pr-record", "--epic", "A1", "--pr", "1"),
        )

    def test_missing_session_covers_every_writer(self):
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID)[0], 0)
        before = (self.marker().read_bytes(), L.mpath(self.w, RM).read_bytes())
        self.env()
        for cmd, *rest in self.writer_calls():
            rc, out = self.cli(cmd, "--roadmap", RM, *rest)
            self.assertEqual(rc, 3, cmd)
            self.assertIn("세션 번호를 얻지 못했다", out, cmd)
        self.assertEqual((self.marker().read_bytes(), L.mpath(self.w, RM).read_bytes()), before)

    def test_resolver_line_is_not_shown(self):
        self.env()
        script = str(Path(L.__file__).resolve())
        clean = {k: v for k, v in os.environ.items() if k not in self.ENV_KEYS}
        for given in (None, ""):
            args = [sys.executable, script, "--root", str(self.w), "claim", "--roadmap", RM]
            if given is not None:
                args += ["--session", given]
            p = subprocess.run(args, capture_output=True, encoding="utf-8", env=clean)
            self.assertEqual(p.returncode, 3, p.stderr)
            self.assertIn("세션 번호를 얻지 못했다", p.stdout)
            self.assertNotIn("세션 id 를 환경 변수에서 찾지 못했다", p.stdout + p.stderr, repr(given))

    def test_explicit_session_wins(self):
        self.env(DEVBREW_SPEC_DISTILL_SESSION_ID="session-plan1-a")
        rc, _out = self.cli("claim", "--roadmap", RM, "--session", OTHER)
        self.assertEqual(rc, 0)
        self.assertEqual(self.marker().read_text(encoding="utf-8"), OTHER + "\n")


class ReleaseThenClaim(Repo):
    def marker(self):
        return L.mpath(self.w, RM).parent / cs.MARKER

    def test_released_marker_is_taken_without_question(self):
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID)[0], 0)
        self.assertEqual(self.cli("release", "--roadmap", RM, "--session", SID)[0], 0)
        rc, out = self.cli("claim", "--roadmap", RM, "--session", OTHER)
        self.assertEqual(rc, 0)
        self.assertEqual(out.strip().splitlines()[-1], "acquired")
        self.assertEqual(self.marker().read_bytes(), (OTHER + "\n").encode("utf-8"))

    def test_unreleased_marker_is_five(self):
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID)[0], 0)
        rc, out = self.cli("claim", "--roadmap", RM, "--session", OTHER)
        self.assertEqual(rc, 5)
        self.assertIn("다른 세션(session-aaaa1111)이 이 로드맵을 지휘하고 있다", out)
        self.assertEqual(self.marker().read_bytes(), (SID + "\n").encode("utf-8"))


class RetiredApproval(Repo):
    def test_retired_subcommands_are_unknown(self):
        script = str(Path(L.__file__).resolve())
        for cmd in ("approval", "approve"):
            p = subprocess.run([sys.executable, script, "--root", str(self.w), cmd, "--roadmap", RM,
                                "--session", SID, "--scale", "x"], capture_output=True, encoding="utf-8")
            self.assertEqual(p.returncode, 2, p.stderr)
            self.assertIn("invalid choice", p.stderr)
            self.assertIn("'%s'" % cmd, p.stderr)

    def test_claim_takeover_release_still_work(self):
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID), (0, "acquired\n"))
        self.assertTrue(L.mpath(self.w, RM).is_file())
        self.assertEqual(self.cli("takeover", "--roadmap", RM, "--session", OTHER)[0], 0)
        rc, out = self.cli("release", "--roadmap", RM, "--session", OTHER)
        self.assertEqual(rc, 0)
        self.assertIn("표지를 풀었다", out)


class MarkerWrites(Repo):
    def holders(self):
        return [(r["세션"], r["잡은 때"]) for r in L.load(self.w, RM)[cs.HOLDERS]]

    def test_claim_and_takeover_note_holders(self):
        import datetime
        stamp = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2} [+-][0-9]{4}")

        def epoch(when):
            return datetime.datetime.strptime(when, "%Y-%m-%d %H:%M %z").timestamp()

        before = datetime.datetime.now().timestamp() // 60 * 60
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID)[0], 0)
        self.assertEqual(self.cli("release", "--roadmap", RM, "--session", SID)[0], 0)
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", OTHER)[0], 0)
        self.assertEqual(self.cli("takeover", "--roadmap", RM, "--session", SID)[0], 0)
        after = datetime.datetime.now().timestamp()
        rows = self.holders()
        self.assertEqual([s for s, _w in rows], [OTHER, SID])
        for _s, when in rows:
            self.assertTrue(stamp.fullmatch(when), when)
            self.assertTrue(before <= epoch(when) <= after, (when, before, after))   # 절대 시각 — 시간대가 틀리면 어긋난다
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID), (0, "held\n"))   # 쥔 채로 — 이력은 그대로
        self.assertEqual(self.holders(), rows)

    def test_held_claim_leaves_a_recorded_holder_untouched(self):
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID)[0], 0)
        path = L.mpath(self.w, RM)
        text = path.read_text(encoding="utf-8")
        old = "2020-01-02 03:04 +0900"                                   # 표지 파일의 바뀐 때와 다른 값
        row = [r for r in L.load(self.w, RM)[cs.HOLDERS] if r["세션"] == SID][0]["잡은 때"]
        self.assertNotEqual(row, old)
        path.write_text(text.replace(row, old), encoding="utf-8")
        before = path.read_bytes()
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID), (0, "held\n"))
        self.assertEqual(self.holders(), [(SID, old)])
        self.assertEqual(path.read_bytes(), before)

    def test_held_claim_adds_a_missing_holder(self):   # 이 고침 전에 표지를 잡은 세션
        cs.acquire(L.mdir_for_write(self.w, RM), SID)   # 표지 파일만 — 기계 상태에는 이력이 없다
        os.utime(str(L.mpath(self.w, RM).parent / cs.MARKER), (1_700_000_000, 1_700_000_000))
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID), (0, "held\n"))
        (who, when), = self.holders()
        self.assertEqual(who, SID)
        import datetime
        self.assertEqual(datetime.datetime.strptime(when, "%Y-%m-%d %H:%M %z").timestamp(), 1_700_000_000 // 60 * 60)

    def test_held_claim_adds_a_holder_to_an_old_machine_state(self):   # 표지 세션 절이 없는 옛 기계 상태 — Review Focus 3
        cs.acquire(L.mdir_for_write(self.w, RM), SID)
        data = cs.empty()
        data["자원"].append({"종류": "worktree", "경로": "/w", "에픽": "A1", "용도": "구현", "만든 때": "2026-10-17"})
        path = L.mpath(self.w, RM)
        path.write_text(cs.render_machine(RM, data), encoding="utf-8")
        self.assertNotIn("## " + cs.HOLDERS, path.read_text(encoding="utf-8"))
        self.assertEqual(self.cli("claim", "--roadmap", RM, "--session", SID), (0, "held\n"))
        after = L.load(self.w, RM)
        self.assertEqual([r["세션"] for r in after[cs.HOLDERS]], [SID])
        self.assertEqual(after["자원"], data["자원"])

    def test_other_cannot_add(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, out = self.cli("add", "--roadmap", RM, "--session", OTHER, "--section", "자원",
                           "--cells", "worktree · /x · A1 · 설계 · t")
        self.assertEqual(rc, 5)
        self.assertIn(SID, out)

    def test_drop_where_needs_equals(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, _o = self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "자원", "--where", "경로")
        self.assertEqual(rc, 2)


class Roadmaps(Repo):
    """설정 폴더가 plan/roadmaps/ 인 레포(R8 AC6 · AC29) — 로드맵 = 그 폴더 바로 아래 폴더의 .md ∧ type: roadmap."""
    IN = "plan/roadmaps/rm/roadmap.md"

    def setUp(self):
        super().setUp()
        self.put({".devbrew.md": "---\nroadmaps_dir: plan/roadmaps/\n---\n",
                  self.IN: roadmap(BLOCK),
                  "plan/roadmaps/rm/A1.md": "---\ntype: epic-bundle\n---\n",
                  "plan/roadmaps/rm/notes.md": "# 메모\n",
                  "plan/roadmaps/rm/deep/roadmap.md": roadmap(BLOCK),
                  "docs/superpowers/roadmaps/z/roadmap.md": roadmap(BLOCK),
                  "templates/roadmap-template.md": roadmap(BLOCK)})

    def put(self, files):
        for rel, text in files.items():
            (self.w / rel).parent.mkdir(parents=True, exist_ok=True)
            (self.w / rel).write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))
        sh(self.w, "add", "-A")
        sh(self.w, "commit", "-qm", "files")
        sh(self.w, "push", "-q", "origin", "trunk")

    def rows(self):
        rc, out = self.cli("roadmaps")
        self.assertEqual(rc, 0, out)
        return dict(l.split("\t") for l in out.strip().splitlines())

    def cli_err(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with redirect_stdout(out), redirect_stderr(err):
            rc = L.main(["--root", str(self.w), *args])
        return rc, out.getvalue(), err.getvalue()

    def test_role_folder_roadmap_is_noted_on_stderr_only(self):   # b14 · Review Focus 4
        rc0, out0, err0 = self.cli_err("roadmaps")
        self.assertNotIn("역할 이름 폴더", err0)
        self.put({"plan/roadmaps/leader/roadmap.md": roadmap(BLOCK)})
        rc1, out1, err1 = self.cli_err("roadmaps")
        self.assertEqual((rc1, out1), (rc0, out0))   # 표준 출력 · 종료 코드는 그 파일이 없을 때와 같다
        self.assertIn("알림: 역할 이름 폴더(leader)의 로드맵은 목록에 싣지 않는다", err1)

    def assertUnchecked(self, row, why=None):
        """검사 불가 줄의 둘째 칸 = 「검사 불가 — <사유>」, 사유는 비지 않는다(why 를 주면 그 사유 그대로)."""
        self.assertIsNotNone(row)
        self.assertTrue(row.startswith("검사 불가 — "), row)
        self.assertTrue(row[len("검사 불가 — "):].strip(), row)
        if why is not None:
            self.assertEqual(row, "검사 불가 — " + why)

    def test_unreadable_roadmap_is_listed_unchecked(self):
        self.put({"plan/roadmaps/rm/bad.md": "---\ntype: roadmap\n---\n\n# x\n",
                  "plan/roadmaps/q/quoted.md": b'---\r\ntype: "roadmap"\r\n---\r\n\r\n# x\r\n',
                  "plan/roadmaps/rm/broken.md": "---\ntype: roadmap\n# 머리말이 닫히지 않았다\n"})
        rows = self.rows()
        self.assertUnchecked(rows.get("plan/roadmaps/rm/bad.md"))
        self.assertUnchecked(rows.get("plan/roadmaps/q/quoted.md"))
        self.assertUnchecked(rows.get("plan/roadmaps/rm/broken.md"), "머리말이 닫히지 않았다")

    def test_finds_in_configured_folder_only(self):
        self.assertEqual(list(self.rows()), [self.IN])

    def test_two_entries_same_list(self):
        import control_plane as cp
        (self.w / "plan/roadmaps/ln").mkdir(parents=True)
        os.symlink("../rm/roadmap.md", str(self.w / "plan/roadmaps/ln/roadmap.md"))
        exe = self.w / "plan/roadmaps/ex/roadmap.md"
        exe.parent.mkdir(parents=True)
        exe.write_text(roadmap(BLOCK), encoding="utf-8")
        exe.chmod(0o755)
        self.put({"plan/roadmaps/rm/broken.md": "---\ntype: roadmap\n# 머리말이 닫히지 않았다\n",
                  "plan/roadmaps/r2/plan.md": roadmap(BLOCK),
                  "plan/roadmaps/lfs/roadmap.md": "version https://git-lfs.github.com/spec/v1\noid sha256:00\nsize 1\n"})
        self.assertIn("100755", sh(self.w, "ls-tree", "HEAD", "--", "plan/roadmaps/ex/roadmap.md"))
        self.assertIn("120000", sh(self.w, "ls-tree", "HEAD", "--", "plan/roadmaps/ln/roadmap.md"))
        repo = cp.Repo(str(self.w), cp.Deadline(60))
        tree, folder, why = cp.listing_full(repo, cp.default_ref(repo)[0])[:3]
        self.assertIsNone(why)
        paths, unchecked, failed = cp.candidates(repo, tree, folder)
        self.assertEqual(sorted(unchecked), ["plan/roadmaps/lfs/roadmap.md", "plan/roadmaps/ln/roadmap.md",
                                             "plan/roadmaps/rm/broken.md"])
        self.assertEqual(failed, set())
        shas = sorted(set(e[2] for e in tree.values() if e[1] == "blob")) + ["0" * 40]
        got, rc = cp.cat_batch(repo, shas)
        self.assertEqual(rc, 0)   # 없는 blob 은 `<blob> missing` 줄일 뿐 git 은 0 으로 끝난다
        self.assertNotIn("0" * 40, got)   # 없는 blob 은 빠진다(읽는 쪽이 읽기 실패로 센다)
        for sha in shas[:-1]:
            want = subprocess.run(["git", "cat-file", "blob", sha], cwd=str(self.w), env=ENV, capture_output=True).stdout
            self.assertEqual(got.get(sha), want, sha)
        self.assertNotIn("plan/roadmaps/ex/roadmap.md", unchecked)   # 실행 비트(100755)도 일반 파일
        rows = self.rows()
        listed = sorted(rows)
        self.assertEqual(listed, ["plan/roadmaps/ex/roadmap.md", "plan/roadmaps/lfs/roadmap.md", "plan/roadmaps/ln/roadmap.md",
                                  "plan/roadmaps/r2/plan.md", "plan/roadmaps/rm/broken.md", self.IN])
        self.assertEqual(paths, listed)
        for p, why in (("plan/roadmaps/lfs/roadmap.md", "LFS 포인터다"),
                       ("plan/roadmaps/ln/roadmap.md", "일반 파일이 아니다(링크 · 서브모듈 등)"),
                       ("plan/roadmaps/rm/broken.md", "머리말이 닫히지 않았다")):
            self.assertUnchecked(rows[p], why)

    def test_broken_settings_stop(self):
        self.put({".devbrew.md": "---\nroadmaps_dir: plan/roadmaps/\ntypo_key: x\n---\n"})
        rc, out = self.cli("roadmaps")
        self.assertEqual(rc, 3, out)
        self.assertIn("typo_key", out)

    def test_top_says_why_git_refused(self):
        """git 이 거부한 레포를 레포 밖이라고 하지 않는다 — git 이 낸 첫 줄을 댄다."""
        with tempfile.TemporaryDirectory() as outside, self.assertRaises(L.Fail) as plain:
            L.top(outside)
        with mock.patch.dict(os.environ, {"GIT_TEST_ASSUME_DIFFERENT_OWNER": "1"}), self.assertRaises(L.Fail) as refused:
            L.top(self.w)
        self.assertEqual((plain.exception.rc, refused.exception.rc), (3, 3))
        self.assertEqual(str(plain.exception), "git 레포 안이 아니다")
        self.assertRegex(str(refused.exception), r"fatal: detected dubious ownership[^\n]*$")

    def test_no_default_branch(self):
        sh(self.w, "remote", "set-head", "origin", "-d")
        rc, out = self.cli("roadmaps")
        self.assertEqual(rc, 3)
        self.assertIn("origin/HEAD", out)


class Resources(Repo):
    def add_wt(self, name, branch=None):
        p = self.t / name
        if branch:
            sh(self.w, "worktree", "add", "-q", "-b", branch, str(p), "trunk")
        else:
            sh(self.w, "worktree", "add", "-q", "--detach", str(p), "trunk")
        return p

    def test_cleanup_check_lists_dirty_and_outside_records(self):
        p = self.add_wt("wt1", "feature/a1")
        self.assertEqual(self.cli("cleanup-check", "--path", str(p))[0], 0)
        (p / "new.txt").write_text("x", encoding="utf-8")
        (p / ".superpowers" / "sdd" / "plan").mkdir(parents=True)
        (p / ".superpowers" / "sdd" / "plan" / "progress.md").write_text("Ruling: a", encoding="utf-8")
        rc, out = self.cli("cleanup-check", "--path", str(p))
        self.assertEqual(rc, 1)
        self.assertIn("new.txt", out)
        self.assertIn("실행 방식 작업 폴더", out)
        self.assertEqual(self.cli("cleanup-check", "--path", str(self.t / "nope"))[0], 2)

    def test_cleanup_check_lists_unreachable_detached_commit(self):
        p = self.add_wt("wt-d")
        sh(p, "commit", "-q", "--allow-empty", "-m", "orphan")
        short = sh(p, "rev-parse", "--short", "HEAD").strip()
        rc, out = self.cli("cleanup-check", "--path", str(p))
        self.assertEqual(rc, 1, out)
        self.assertIn(short, out)

    def test_cleanup_check_commit_held_by_other_worktree_head_is_clean(self):
        a = self.add_wt("wt-a")
        sh(a, "commit", "-q", "--allow-empty", "-m", "orphan")
        head = sh(a, "rev-parse", "HEAD").strip()
        self.assertEqual(self.cli("cleanup-check", "--path", str(a))[0], 1)
        b = self.t / "wt-b2"
        sh(self.w, "worktree", "add", "-q", "--detach", str(b), head)
        self.assertEqual(self.cli("cleanup-check", "--path", str(a))[0], 0)

    def test_cleanup_check_tag_on_blob_does_not_break_check(self):
        blob = subprocess.run(["git", "hash-object", "-w", "--stdin"], cwd=str(self.w), env=ENV, input="x",
                              capture_output=True, encoding="utf-8", check=True).stdout.strip()
        sh(self.w, "update-ref", "refs/tags/blobtag", blob)
        p = self.add_wt("wt-t")
        self.assertEqual(self.cli("cleanup-check", "--path", str(p))[0], 0)
        sh(p, "commit", "-q", "--allow-empty", "-m", "orphan")
        self.assertEqual(self.cli("cleanup-check", "--path", str(p))[0], 1)

    def test_cleanup_check_git_failure_is_rc2_not_clean(self):
        p = self.add_wt("wt-f")
        gd = Path(sh(p, "rev-parse", "--git-common-dir").strip())
        gd = gd if gd.is_absolute() else p / gd
        (gd / "refs" / "heads" / "broken").write_text("1" * 40 + "\n", encoding="utf-8")
        self.assertEqual(self.cli("cleanup-check", "--path", str(p))[0], 2)

    def test_cleanup_check_detached_on_known_commit_is_clean(self):
        p = self.add_wt("wt-d")
        self.assertEqual(self.cli("cleanup-check", "--path", str(p))[0], 0)

    def test_cleanup_check_branch_commit_is_clean(self):
        p = self.add_wt("wt-b", "feature/b1")
        sh(p, "commit", "-q", "--allow-empty", "-m", "on branch")
        self.assertEqual(self.cli("cleanup-check", "--path", str(p))[0], 0)

    def test_cleanup_refuses_dirty_and_keeps_branch(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        p = self.add_wt("wt2", "feature/a1")
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                 "--cells", "worktree · %s · A1 · 구현 · t" % p)
        (p / "x.txt").write_text("x", encoding="utf-8")
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
        self.assertEqual(rc, 1)
        self.assertTrue(p.exists())
        (p / "x.txt").unlink()
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
        self.assertEqual(rc, 0, out)
        self.assertFalse(p.exists())
        self.assertIn("feature/a1", sh(self.w, "branch", "--list", "feature/a1"))
        self.assertEqual(cs.load(L.mpath(self.w, RM), RM)["자원"], [])

    def _owned_wt(self, name, branch):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        p = self.add_wt(name, branch)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                 "--cells", "worktree · %s · A1 · 구현 · t" % p)
        return p

    def _cleanup(self, p, *extra):
        return self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p), *extra)

    def _lock(self, p, pid):
        sh(self.w, "worktree", "lock", "--reason", "claude agent agent-x (pid %d start Thu Dec  3 10:33:06 2026)" % pid, str(p))

    def _dead_pid(self):
        proc = subprocess.Popen(["true"])
        proc.wait()
        return proc.pid

    def _live_pid(self):
        proc = subprocess.Popen(["sleep", "60"])
        self.addCleanup(proc.wait)
        self.addCleanup(proc.kill)
        return proc.pid

    def test_cleanup_unlocks_dead_agent_lock(self):
        p = self._owned_wt("wt-lk", "feature/lk")
        self._lock(p, self._dead_pid())
        rc, out = self._cleanup(p)
        self.assertEqual(rc, 0, out)
        self.assertFalse(p.exists())
        self.assertIn("feature/lk", sh(self.w, "branch", "--list", "feature/lk"))

    def test_cleanup_live_agent_lock_needs_unlock_flag(self):
        p = self._owned_wt("wt-live", "feature/live")
        self._lock(p, self._live_pid())
        rc, out = self._cleanup(p)
        self.assertEqual(rc, 1, out)
        self.assertTrue(p.exists())
        self.assertEqual(len(self._rows()), 1)
        rc, out = self._cleanup(p, "--unlock")
        self.assertEqual(rc, 0, out)
        self.assertFalse(p.exists())
        self.assertEqual(self._rows(), [])

    def test_cleanup_keeps_non_agent_lock_even_with_unlock(self):
        p = self._owned_wt("wt-man", "feature/man")
        sh(self.w, "worktree", "lock", "--reason", "manual hold", str(p))
        for extra in ((), ("--unlock",)):
            rc, out = self._cleanup(p, *extra)
            self.assertEqual(rc, 1, out)
            self.assertTrue(p.exists())

    def _nested(self, outer, name="qg-base-z"):
        inner = outer / ".claude" / "worktrees" / name
        sh(self.w, "worktree", "add", "-q", "--detach", str(inner), "trunk")
        return inner

    def test_cleanup_held_outer_keeps_clean_nested(self):
        outer = self._owned_wt("wt-h1", "feature/h1")
        inner = self._nested(outer)
        (outer / "mine.txt").write_text("x", encoding="utf-8")
        rc, out = self._cleanup(outer)
        self.assertEqual(rc, 1, out)
        self.assertTrue(outer.exists() and inner.exists())

    def test_cleanup_locked_outer_keeps_clean_nested(self):
        outer = self._owned_wt("wt-h2", "feature/h2")
        inner = self._nested(outer)
        sh(self.w, "worktree", "lock", "--reason", "manual hold", str(outer))
        rc, out = self._cleanup(outer, "--unlock")
        self.assertEqual(rc, 1, out)
        self.assertTrue(outer.exists() and inner.exists())

    def test_cleanup_unlock_flag_does_not_reach_nested_lock(self):
        outer = self._owned_wt("wt-h3", "feature/h3")
        inner = self._nested(outer, "agent-q")
        self._lock(inner, self._live_pid())
        rc, out = self._cleanup(outer, "--unlock")
        self.assertEqual(rc, 1, out)
        self.assertTrue(outer.exists() and inner.exists())

    def _listed(self):
        return sh(self.w, "worktree", "list", "--porcelain")

    def test_cleanup_unlock_reaches_nested_lock_of_same_owner(self):
        outer = self._owned_wt("wt-s1", "feature/s1")
        inner = self._nested(outer, "agent-s")
        pid = self._live_pid()
        self._lock(outer, pid)
        self._lock(inner, pid)
        rc, out = self._cleanup(outer, "--unlock")
        self.assertEqual(rc, 0, out)
        self.assertFalse(outer.exists() or inner.exists())
        listed = self._listed()
        self.assertNotIn(str(outer.resolve()), listed)
        self.assertNotIn(str(inner.resolve()), listed)

    def test_cleanup_same_owner_nested_lock_without_unlock_stays(self):
        outer = self._owned_wt("wt-s2", "feature/s2")
        inner = self._nested(outer, "agent-s")
        pid = self._live_pid()
        self._lock(outer, pid)
        self._lock(inner, pid)
        rc, out = self._cleanup(outer)
        self.assertEqual(rc, 1, out)
        self.assertTrue(outer.exists() and inner.exists())

    def test_cleanup_unlock_does_not_reach_nested_lock_of_other_owner(self):
        outer = self._owned_wt("wt-s3", "feature/s3")
        inner = self._nested(outer, "agent-s")
        self._lock(outer, self._live_pid())
        self._lock(inner, self._live_pid())
        rc, out = self._cleanup(outer, "--unlock")
        self.assertEqual(rc, 1, out)
        self.assertTrue(outer.exists() and inner.exists())

    def test_cleanup_success_lists_removed_nested_and_released_lock(self):
        outer = self._owned_wt("wt-h4", "feature/h4")
        inner = self._nested(outer, "agent-r")
        self._lock(inner, self._dead_pid())
        rc, out = self._cleanup(outer)
        self.assertEqual(rc, 0, out)
        self.assertEqual(out.count(str(inner)), 2, out)   # 푼 잠금 · 지운 중첩 — 둘 다 알린다

    def test_cleanup_partial_failure_reports_and_drops_removed_rows(self):
        outer = self._owned_wt("wt-h5", "feature/h5")
        inner = self._nested(outer)
        self._row(inner)
        real = L.git

        def fake(root, *args):
            if args[:2] == ("worktree", "remove") and args[2] == str(outer.resolve()):
                return 1, "", "forced failure"
            return real(root, *args)
        buf = io.StringIO()
        with mock.patch.object(L, "git", fake), redirect_stdout(buf):
            rc = L.main(["--root", str(self.w), "cleanup", "--roadmap", RM, "--session", SID, "--path", str(outer)])
        self.assertEqual(rc, 3, buf.getvalue())
        self.assertIn(str(inner.resolve()), buf.getvalue())
        self.assertFalse(inner.exists())
        self.assertTrue(outer.exists())
        self.assertEqual([r["경로"] for r in self._rows()], [str(outer)])

    def test_cleanup_says_the_lock_it_took_off_stays_off_when_the_removal_fails(self):
        p = self._owned_wt("wt-h9", "feature/h9")
        real = L.git
        for how in ((1, "", "forced failure"), OSError("시험")):   # git 이 실패를 냈다 · git 을 돌리지도 못했다
            with self.subTest(how=how):
                self._lock(p, self._dead_pid())

                def fake(root, *args):
                    if args[:2] != ("worktree", "remove"):
                        return real(root, *args)
                    if isinstance(how, OSError):
                        raise how
                    return how
                with mock.patch.object(L, "git", fake), redirect_stderr(io.StringIO()):
                    rc, out = self._cleanup(p)
                self.assertEqual((rc, p.exists(), "\nlocked" in self._listed()), (3, True, False), out)
                self.assertEqual([str(p.resolve()) in l for l in out.splitlines() if "다시 잠그지 않" in l], [True], out)
        self._lock(p, self._dead_pid())
        rc, out = self._cleanup(p)
        self.assertEqual((rc, "다시 잠그지 않" in out), (0, False), out)   # 지웠으면 그 말이 없다

    def test_cleanup_check_says_it_could_not_look_at_the_lock_owner(self):
        p = self._owned_wt("wt-h10", "feature/h10")
        self._lock(p, 4242)
        with mock.patch.object(L, "pid_alive", side_effect=OSError("시험")):
            rc, out = self.cli("cleanup-check", "--path", str(p))
        self.assertEqual((rc, "4242" in out, "확인하지 못" in out), (1, True, True), out)

    def test_cleanup_says_both_the_failed_removal_and_the_rows_left(self):
        """안쪽만 지우고 바깥을 못 지운 뒤 장부까지 바쁘다 — 바깥의 까닭이 남은 줄의 안내에 가려지지 않는다."""
        outer = self._owned_wt("wt-h6", "feature/h6")
        inner = self._nested(outer)
        self._row(inner)
        real, before = L.git, self._rows()

        def fake(root, *args):
            if args[:2] == ("worktree", "remove") and args[2] == str(outer.resolve()):
                return 1, "", "forced failure"
            return real(root, *args)
        fd = os.open(str(self._mdir()), os.O_RDONLY)
        self.addCleanup(os.close, fd)
        fcntl.flock(fd, fcntl.LOCK_EX)
        with mock.patch.object(L, "git", fake), mock.patch.object(L.ledger_lock, "WAIT_SECONDS", 0.1):
            rc, out = self._cleanup(outer)
        self.assertEqual((rc, inner.exists(), outer.exists(), self._rows()), (3, False, True, before), out)
        self.assertIn("forced failure", out)
        self.assertIn("경로=%s" % inner, out)
        fcntl.flock(fd, fcntl.LOCK_UN)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원", "--cells", "worktree · %s · A2 · 구현 · t" % inner)   # 그사이 다른 에픽이 같은 자리를 적었다 — 낸 명령은 그 줄을 지우지 않는다
        rc, said = run_told_drop(out)
        self.assertEqual((rc, [(r["경로"], r["에픽"]) for r in self._rows()]), (0, [(str(outer), "A1"), (str(inner), "A2")]), said)

    def test_an_unexpected_error_keeps_its_traceback_when_the_rows_stay_too(self):
        """뜻밖의 오류 뒤에 자원 줄까지 빼지 못해도, 표준 오류에 처음 오류의 자취가 남는다. 예상한 실패면 남지 않는다."""
        for n, first in enumerate((KeyError("시험"), L.Fail(3, "예상한 실패"))):
            with self.subTest(first=first):
                outer = self._owned_wt("wt-k%d" % n, "feature/k%d" % n)
                inner = self._nested(outer)
                self._row(inner)
                real, err = L.git, io.StringIO()

                def fake(root, *args):
                    if args[:2] == ("worktree", "remove") and args[2] == str(outer.resolve()):
                        raise first
                    return real(root, *args)
                with mock.patch.object(L, "git", fake), redirect_stderr(err), \
                        mock.patch.object(L, "update", side_effect=L.Fail(3, "쓰지 못했다")):
                    rc, out = self._cleanup(outer)
                self.assertEqual((rc, inner.exists(), outer.exists(), "Traceback" in out), (3, False, True, False), out)
                self.assertIn("경로=%s" % inner, out)
                said = err.getvalue()
                self.assertEqual(("Traceback" in said, "KeyError: " in said), (n == 0, n == 0), said)

    def test_rows_that_could_not_be_read_are_not_called_left(self):   # 읽지 못한 장부의 줄을 있다고 하지 않는다
        gone = self._owned_wt("wt-h8", "feature/h8").resolve()
        args = mock.Mock(roadmap=RM, session=SID)
        with mock.patch.object(L, "update", side_effect=L.Fail(3, "쓰지 못했다")), \
                mock.patch.object(L, "load", side_effect=L.Fail(2, "장부를 읽지 못했다")), self.assertRaises(L.Fail) as failed:
            L._drop_resource_rows(str(self.w), args, {gone})
        self.assertIn("남은 줄은 확인하지 못했다(장부를 읽지 못했다)", str(failed.exception))
        self.assertIn(str(gone), str(failed.exception))

    def test_cleanup_that_cannot_write_says_the_folder_is_gone(self):   # 장부가 바쁜 때만의 일이 아니다
        p = self._owned_wt("wt-h7", "feature/h7")
        os.chmod(str(self._mdir()), 0o500)
        self.addCleanup(os.chmod, str(self._mdir()), 0o755)
        rc, out = self._cleanup(p)
        self.assertEqual((rc, p.exists(), len(self._rows())), (3, False, 1), out)
        self.assertIn("경로=%s" % p, out)
        self.assertIn("Permission denied", out)

    def test_cleanup_planned_worktree_head_is_not_a_safe_root(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        outer = self.add_wt("wt-i2")
        self._row(outer)
        sh(outer, "commit", "-q", "--allow-empty", "-m", "orphan")
        head = sh(outer, "rev-parse", "HEAD").strip()
        inner = outer / ".claude" / "worktrees" / "n-i2"
        sh(self.w, "worktree", "add", "-q", "--detach", str(inner), head)
        rc, out = self._cleanup(outer)
        self.assertEqual(rc, 1, out)
        self.assertTrue(outer.exists() and inner.exists())

    def test_cleanup_planned_worktree_head_held_by_unplanned_still_clean(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        outer = self.add_wt("wt-i2b")
        self._row(outer)
        sh(outer, "commit", "-q", "--allow-empty", "-m", "kept")
        head = sh(outer, "rev-parse", "HEAD").strip()
        sh(self.w, "worktree", "add", "-q", "--detach", str(self.t / "wt-keeper"), head)
        rc, out = self._cleanup(outer)
        self.assertEqual(rc, 0, out)
        self.assertFalse(outer.exists())

    def _ignore(self, *patterns):
        exclude = self.w / ".git" / "info" / "exclude"
        exclude.parent.mkdir(exist_ok=True)
        exclude.write_text("".join(p + "\n" for p in patterns), encoding="utf-8")

    def test_cleanup_check_shows_ignored_files_and_does_not_call_it_clean(self):
        self._ignore("*.env")
        p = self.add_wt("wt-ig1", "feature/ig1")
        rc, out = self.cli("cleanup-check", "--path", str(p))
        self.assertEqual((rc, "깨끗하다" in out), (0, True), out)
        (p / ".env").write_text("x", encoding="utf-8")
        self._lock(p, self._live_pid())
        rc, out = self.cli("cleanup-check", "--path", str(p))
        self.assertEqual((rc, ".env" in out, "깨끗하다" in out), (0, True, False), out)
        self.assertIn("--unlock", out)   # 무시된 파일이 있어도 바깥 잠금은 알린다

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한 없는 폴더도 읽는다")
    def test_cleanup_check_does_not_call_a_folder_git_could_not_open_clean(self):
        self._ignore("*.env")
        p = self.add_wt("wt-ig4", "feature/ig4")
        locked = p / "locked"
        locked.mkdir()
        (locked / "s.env").write_text("x", encoding="utf-8")
        self.addCleanup(locked.chmod, 0o755)
        locked.chmod(0)
        rc, out = self.cli("cleanup-check", "--path", str(p))
        self.assertEqual((rc, "locked/" in out, "깨끗하다" in out), (0, True, False), out)

    def test_cleanup_shows_ignored_files_before_removing(self):
        self._ignore("*.env")
        p = self._owned_wt("wt-ig2", "feature/ig2")
        (p / ".env").write_text("x", encoding="utf-8")
        seen = []
        real = L._remove_worktree

        def removing(*args, **kw):
            seen.append(sys.stdout.getvalue())
            return real(*args, **kw)
        with mock.patch.object(L, "_remove_worktree", removing):
            rc, out = self._cleanup(p)
        self.assertEqual((rc, p.exists()), (0, False), out)
        self.assertEqual((len(seen), ".env" in seen[0]), (1, True), out)

    def test_ignored_files_of_a_nested_worktree_name_that_worktree(self):
        self._ignore("*.env")
        outer = self._owned_wt("wt-ig3", "feature/ig3")
        inner = self._nested(outer, "agent-ig3")
        (inner / "비밀 값.env").write_text("x", encoding="utf-8")
        (outer / "바깥.env").write_text("x", encoding="utf-8")
        for call in (lambda: self.cli("cleanup-check", "--path", str(outer)), lambda: self._cleanup(outer)):
            rc, out = call()
            self.assertEqual(rc, 0, out)
            self.assertEqual([str(inner.resolve()) in l for l in out.splitlines() if "비밀 값.env" in l], [True], out)
            self.assertEqual([str(inner.resolve()) in l for l in out.splitlines() if "바깥.env" in l], [False], out)
        self.assertFalse(outer.exists())

    def test_may_unlock_live_reason_hints_unlock_only_for_own_lock(self):
        reason = "claude agent agent-x (pid 4242 start Thu Dec  3 10:33:06 2026)"
        _ok, own = L.may_unlock(reason, lambda pid: True)
        _ok, nested = L.may_unlock(reason, lambda pid: True, own=False)
        self.assertIn("--unlock", own)
        self.assertNotIn("--unlock", nested)
        self.assertIn("4242", nested)

    def test_cleanup_check_outer_ignores_registered_nested_worktree_folder(self):
        outer = self._owned_wt("wt-m3", "feature/m3")
        inner = self._nested(outer, "agent-m3")
        self.assertEqual(self.cli("cleanup-check", "--path", str(outer))[0], 0)
        (outer / "mine.txt").write_text("x", encoding="utf-8")
        self.assertEqual(self.cli("cleanup-check", "--path", str(outer))[0], 1)
        self.assertTrue(inner.exists())

    def test_cleanup_check_dirty_nested_worktree_is_held(self):
        outer = self._owned_wt("wt-m4", "feature/m4")
        inner = self._nested(outer, "agent-m4")
        self.assertEqual(self.cli("cleanup-check", "--path", str(outer))[0], 0)
        (inner / "stray.txt").write_text("x", encoding="utf-8")
        self.assertEqual(self.cli("cleanup-check", "--path", str(outer))[0], 1)
        self.assertTrue(inner.exists() and outer.exists())

    def test_cleanup_check_shared_unreachable_head_is_held(self):
        outer = self._owned_wt("wt-m5", "feature/m5")
        sh(outer, "switch", "-q", "--detach")
        sh(outer, "commit", "-q", "--allow-empty", "-m", "orphan")
        head = sh(outer, "rev-parse", "HEAD").strip()
        inner = outer / ".claude" / "worktrees" / "n-m5"
        sh(self.w, "worktree", "add", "-q", "--detach", str(inner), head)
        self.assertEqual(self.cli("cleanup-check", "--path", str(outer))[0], 1)
        self.assertTrue(outer.exists() and inner.exists())

    def test_cleanup_check_live_locked_nested_worktree_is_held(self):
        outer = self._owned_wt("wt-m6", "feature/m6")
        inner = self._nested(outer, "agent-m6")
        sh(self.w, "worktree", "lock", "--reason",
           "claude agent agent-x (pid %d start Thu Dec  3 10:33:06 2026)" % os.getpid(), str(inner))
        self.assertEqual(self.cli("cleanup-check", "--path", str(outer))[0], 1)

    def test_cleanup_check_notes_unlock_only_for_outer_live_lock(self):
        outer = self._owned_wt("wt-m7", "feature/m7")
        rc, out = self.cli("cleanup-check", "--path", str(outer))
        self.assertEqual(rc, 0)
        self.assertNotIn("--unlock", out)
        sh(self.w, "worktree", "lock", "--reason",
           "claude agent agent-x (pid %d start Thu Dec  3 10:33:06 2026)" % os.getpid(), str(outer))
        rc, out = self.cli("cleanup-check", "--path", str(outer))
        self.assertEqual(rc, 0)
        self.assertIn("--unlock", out)
        self.assertEqual(self._cleanup(outer)[0], 1)
        self.assertEqual(self._cleanup(outer, "--unlock")[0], 0)

    def test_cleanup_check_no_unlock_note_for_dead_owner_lock(self):
        outer = self._owned_wt("wt-m8", "feature/m8")
        proc = subprocess.Popen([sys.executable, "-c", "pass"])
        proc.wait()
        sh(self.w, "worktree", "lock", "--reason",
           "claude agent agent-x (pid %d start Thu Dec  3 10:33:06 2026)" % proc.pid, str(outer))
        rc, out = self.cli("cleanup-check", "--path", str(outer))
        self.assertEqual(rc, 0)
        self.assertNotIn("--unlock", out)

    def test_cleanup_nested_blocks_outer(self):
        outer = self._owned_wt("wt-out", "feature/out")
        inner = outer / ".claude" / "worktrees" / "qg-base-x"
        sh(self.w, "worktree", "add", "-q", "--detach", str(inner), "trunk")
        (inner / "stray.txt").write_text("x", encoding="utf-8")
        rc, out = self._cleanup(outer)
        self.assertEqual(rc, 1, out)
        self.assertTrue(outer.exists())
        self.assertTrue(inner.exists())
        (inner / "stray.txt").unlink()
        rc, out = self._cleanup(outer)
        self.assertEqual(rc, 0, out)
        self.assertFalse(outer.exists())
        self.assertFalse(inner.exists())
        self.assertEqual(self._rows(), [])

    def _three_deep(self, tag):
        outer = self._owned_wt("wt-%s" % tag, "feature/%s" % tag)
        mid = self._nested(outer, "agent-%s" % tag)
        deep = self._nested(mid, "qg-base-%s" % tag)
        return outer, mid, deep

    def _listed(self):
        return sh(self.w, "worktree", "list", "--porcelain")

    def test_cleanup_three_levels_clean_removes_all(self):
        outer, mid, deep = self._three_deep("t3a")
        rc, out = self._cleanup(outer)
        self.assertEqual(rc, 0, out)
        for d in (outer, mid, deep):
            self.assertFalse(d.exists())
            self.assertNotIn(str(d.resolve()), self._listed())

    def test_cleanup_check_three_levels_clean_is_ok(self):
        outer, mid, deep = self._three_deep("t3b")
        self.assertEqual(self.cli("cleanup-check", "--path", str(outer))[0], 0)
        self.assertTrue(outer.exists() and mid.exists() and deep.exists())

    def test_cleanup_three_levels_dirty_deep_keeps_all(self):
        outer, mid, deep = self._three_deep("t3c")
        (deep / "stray.txt").write_text("x", encoding="utf-8")
        rc, out = self._cleanup(outer)
        self.assertEqual(rc, 1, out)
        self.assertTrue(outer.exists() and mid.exists() and deep.exists())

    def test_cleanup_three_levels_dirty_mid_keeps_all(self):
        outer, mid, deep = self._three_deep("t3d")
        (mid / "stray.txt").write_text("x", encoding="utf-8")
        rc, out = self._cleanup(outer)
        self.assertEqual(rc, 1, out)
        self.assertTrue(outer.exists() and mid.exists() and deep.exists())

    def _owner_keys(self):
        """레포 설정에 남은 worktree 주인 기록 키(devbrew.worktree.*) — 없으면 빈 글."""
        r = subprocess.run(["git", "-C", str(self.w), "config", "--local", "--name-only", "--get-regexp", r"^devbrew\.worktree\."],
                           env=ENV, capture_output=True, encoding="utf-8")
        return r.stdout.strip()

    def test_cleanup_disowns_removed_epic_worktree(self):   # AC4a
        import workspace
        self.cli("claim", "--roadmap", RM, "--session", SID)
        p = self.add_wt("wt-own", "feature/a1")
        self._row(p)
        err = io.StringIO()
        with mock.patch.dict(os.environ, ENV):
            self.assertEqual(workspace.own(str(p), SID, "A1", None)[0], 0)
            self.assertIn("wt-own", self._owner_keys())
            # 숫자 꼬리 고아 키가 있어도 지우기 전에 잡아 둔 관리 이름으로 그 기록만 지운다
            sh(self.w, "config", "devbrew.worktree.wt-own1.purpose", "orphan")
            with redirect_stderr(err):
                rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
        self.assertEqual(rc, 0, out)
        self.assertFalse(p.exists())
        self.assertEqual(err.getvalue(), "", "후보가 여럿이라는 경고가 없다")
        self.assertEqual(self._owner_keys(), "devbrew.worktree.wt-own1.purpose",
                         "지운 worktree 의 주인 기록 키는 없고 고아 키는 그대로다")

    def test_cleanup_disown_failure_only_warns(self):   # AC5
        import workspace
        self.cli("claim", "--roadmap", RM, "--session", SID)
        p = self.add_wt("wt-own2", "feature/a2")
        self._row(p)
        err = io.StringIO()
        with mock.patch.dict(os.environ, ENV), mock.patch.object(workspace, "disown_name", side_effect=RuntimeError("boom")), \
                redirect_stderr(err):
            rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
        self.assertEqual(rc, 0, out)
        self.assertFalse(p.exists())
        self.assertEqual(self._rows(), [], "자원 줄은 그대로 빠진다")
        lines = err.getvalue().splitlines()
        self.assertEqual(len(lines), 1, err.getvalue())
        self.assertIn("boom", lines[0], "그 한 줄에 실패 사유가 든다")

    def test_cleanup_disown_rc4_or_missing_module_only_warns(self):   # AC5 — 예외 없는 실패 · import 실패
        import workspace
        self.cli("claim", "--roadmap", RM, "--session", SID)
        cases = (
            ("wt-own3", "feature/a3", mock.patch.object(workspace, "disown_name", return_value=(4, "잠금")), "잠금"),
            ("wt-own4", "feature/a4", mock.patch.dict(sys.modules, {"workspace": None}), "workspace"),
        )
        for name, branch, patch, why in cases:
            p = self.add_wt(name, branch)
            self._row(p)
            err = io.StringIO()
            with mock.patch.dict(os.environ, ENV), patch, redirect_stderr(err):
                rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
            self.assertEqual(rc, 0, out)
            self.assertFalse(p.exists(), name)
            lines = err.getvalue().splitlines()
            self.assertEqual(len(lines), 1, err.getvalue())
            self.assertIn(why, lines[0], "그 한 줄에 실패 사유가 든다")
        self.assertEqual(self._rows(), [], "자원 줄은 그대로 빠진다")

    def test_cleanup_admin_name_crash_warns_once_and_guesses(self):   # 관리 이름 잡기가 터져도 경고 한 줄 · 짐작으로 지운다
        import workspace
        self.cli("claim", "--roadmap", RM, "--session", SID)
        p = self.add_wt("wt-own5", "feature/a5")
        self._row(p)
        err = io.StringIO()
        with mock.patch.dict(os.environ, ENV):
            self.assertEqual(workspace.own(str(p), SID, "A1", None)[0], 0)
            with mock.patch.object(workspace, "admin_name", side_effect=TypeError("boom")), redirect_stderr(err):
                rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
        self.assertEqual(rc, 0, out)
        self.assertIn("정리했다", out)
        self.assertFalse(p.exists())
        self.assertEqual(len(err.getvalue().splitlines()), 1, err.getvalue())
        self.assertIn("boom", err.getvalue(), "그 한 줄에 실패 사유가 든다")
        self.assertNotIn("지우지 못했다", err.getvalue(), "지우기 전이라 지우지 못했다고 하지 않는다")
        self.assertEqual(self._owner_keys(), "", "짐작으로 지운다")

    def test_cleanup_disowns_removed_merge_copy(self):
        import workspace
        self.cli("claim", "--roadmap", RM, "--session", SID)
        copy = self._mdir() / "merge-check" / "run-z" / "merged"
        copy.parent.mkdir(parents=True)
        sh(self.w, "worktree", "add", "-q", "--detach", str(copy), "trunk")
        self._row(copy)
        err = io.StringIO()
        with mock.patch.dict(os.environ, ENV):
            self.assertEqual(workspace.own(str(copy), SID, None, "merge-check")[0], 0)
            self.assertIn("merged", self._owner_keys())
            # 숫자 꼬리 고아 키가 있어도 지우기 전에 잡아 둔 관리 이름으로 그 기록만 지운다
            sh(self.w, "config", "devbrew.worktree.merged1.purpose", "orphan")
            with redirect_stderr(err):
                rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(copy))
        self.assertEqual(rc, 0, out)
        self.assertEqual(err.getvalue(), "", "후보가 여럿이라는 경고가 없다")
        self.assertEqual(self._owner_keys(), "devbrew.worktree.merged1.purpose", "지운 사본의 키만 없고 고아 키는 그대로다")

    def test_cleanup_disowns_nested_worktrees_too(self):   # AC18 — 함께 지운 중첩 worktree 의 주인 기록도 지운다
        import workspace
        outer, mid, deep = self._three_deep("t3own")
        with mock.patch.dict(os.environ, ENV):
            for d in (outer, mid, deep):
                self.assertEqual(workspace.own(str(d), SID, "A1", None)[0], 0)
            self.assertGreaterEqual(len(self._owner_keys().splitlines()), 3, self._owner_keys())
            rc, out = self._cleanup(outer)
        self.assertEqual(rc, 0, out)
        self.assertEqual(self._owner_keys(), "", "지운 세 worktree 의 주인 기록이 모두 없다")

    def _mdir(self):
        return L.mpath(self.w, RM).parent

    def _row(self, p):
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                 "--cells", "worktree · %s · A1 · 구현 · t" % p)

    def _rows(self):
        return cs.load(L.mpath(self.w, RM), RM)["자원"]

    def test_cleanup_refuses_lock_and_live_lock_copy(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        mc = self._mdir() / "merge-check"
        lock = suite_lock.lock_path(self._mdir())  # 담당자 스위트와 같은 공유 잠금(리더 수리 2)
        lock.mkdir(parents=True)
        mc.mkdir(parents=True)
        (lock / "owner").write_text("%d t\n" % os.getpid(), encoding="utf-8")
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(lock))
        self.assertNotEqual(rc, 0)
        self.assertTrue((lock / "owner").exists())
        (mc / "run-x").mkdir()
        copy = mc / "run-x" / "merged"
        sh(self.w, "worktree", "add", "-q", "--detach", str(copy), "trunk")
        self._row(copy)
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(copy))
        self.assertEqual(rc, 3, out)
        self.assertTrue(copy.exists())
        self.assertEqual(len(self._rows()), 1)

    def test_cleanup_removes_merge_copy_and_review_pack(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        mc = self._mdir() / "merge-check"
        (mc / "run-x").mkdir(parents=True)
        (mc / "run-x" / "tmp-merged").mkdir()   # 옛 판이 남긴 실행 폴더의 찌꺼기 — 사본과 함께 지운다
        (mc / "run-x" / "units.assign").write_text("x", encoding="utf-8")
        (mc / "run-y").mkdir()                  # 다른 실행 폴더는 건드리지 않는다
        copy = mc / "run-x" / "merged"
        sh(self.w, "worktree", "add", "-q", "--detach", str(copy), "trunk")
        (copy / "dirty.txt").write_text("x", encoding="utf-8")
        pack = self._mdir() / "review" / "pack1"
        pack.mkdir(parents=True)
        (pack / "a.md").write_text("x", encoding="utf-8")
        self._row(copy)
        self._row(pack)
        for p in (copy, pack):
            rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
            self.assertEqual(rc, 0, out)
            self.assertFalse(p.exists())
        self.assertEqual(self._rows(), [])
        self.assertFalse((mc / "run-x").exists(), "합친 사본을 지우면 그 실행 폴더(임시 폴더 · 결과)도 지운다")
        self.assertTrue((mc / "run-y").is_dir(), "다른 실행 폴더는 그대로다")

    def test_cleanup_keeps_run_folder_with_another_copy(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        run = self._mdir() / "merge-check" / "run-x"
        run.mkdir(parents=True)
        copy, other = run / "merged", run / "base"
        for p in (copy, other):
            sh(self.w, "worktree", "add", "-q", "--detach", str(p), "trunk")
        self._row(copy)
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(copy))
        self.assertEqual(rc, 0, out)
        self.assertFalse(copy.exists())
        self.assertTrue(other.is_dir(), "남은 사본(등록된 worktree)이 있으면 실행 폴더를 지우지 않는다")

    def test_cleanup_refuses_symlink_and_non_worktrees(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        real = self.add_wt("real", "feature/r")
        link = self.t / "link"
        link.symlink_to(real)
        self._row(link)
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(link))
        self.assertNotEqual(rc, 0)
        self.assertTrue(real.exists())
        self.assertEqual(len(self._rows()), 1)
        self.assertEqual(self.cli("cleanup-check", "--path", str(link))[0], 2)
        for p in (self.w / "plan", self.w, self.t / "nope"):
            self.assertEqual(self.cli("cleanup-check", "--path", str(p))[0], 2, p)
            rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
            self.assertEqual(rc, 2, (p, out))
        self.assertTrue((self.w / "plan").exists())

    def test_orphans_unreadable_folder(self):
        bad = self.add_wt("bad", "feature/bad")
        os.chmod(str(bad), 0)
        try:
            rc, out = self.cli("orphans", "--roadmap", RM)
        finally:
            os.chmod(str(bad), 0o755)
        self.assertEqual(rc, 0)
        self.assertIn("feature/bad", out)

    def test_resource_dir_creates_and_cleanup_removes(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        made = {}
        for kind in ("tmp", "relay", "report"):
            rc, out = self.cli("resource-dir", "--roadmap", RM, "--session", SID, "--kind", kind, "--name", "A1-plan")
            self.assertEqual(rc, 0, out)
            p = Path(out.strip())
            self.assertEqual(p.parent, self._mdir() / "files" / kind)
            if kind == "tmp":
                self.assertTrue(p.name.startswith("A1-plan-"), p.name)
            else:
                self.assertEqual(p.name, "A1-plan")
            self.assertTrue(p.is_dir())
            self.assertEqual(L.disposable_kind(self.w, RM, p), "file")
            (p / "sub").mkdir()
            (p / "sub" / "x.md").write_text("x", encoding="utf-8")
            if kind != "tmp":   # tmp 는 명령이 스스로 적는다
                self._row(p)
            made[kind] = p
        loose = self._mdir() / "files" / "relay" / "relay-A1-1.md"
        loose.write_text("x", encoding="utf-8")
        self._row(loose)
        self.assertEqual(self.cli("cleanup-check", "--roadmap", RM, "--path", str(made["tmp"]))[0], 0)
        for p in list(made.values()) + [loose]:
            rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
            self.assertEqual(rc, 0, out)
            self.assertFalse(p.exists())
        self.assertEqual(self._rows(), [])

    def tmp_dir(self, name, *extra, session=SID):
        """`resource-dir --kind tmp` 가 낸 폴더 — 표준 출력은 경로 한 줄이다."""
        err = io.StringIO()
        who = () if session is None else ("--session", session)
        with redirect_stderr(err):
            rc, out = self.cli("resource-dir", "--roadmap", RM, *who, "--kind", "tmp", "--name", name, *extra)
        self.assertEqual(rc, 0, out + err.getvalue())
        self.assertEqual(out.count("\n"), 1, out)
        self.err = err.getvalue()
        return Path(out[:-1])

    def test_tmp_dir_is_recorded_and_never_reused(self):   # AC1
        self.cli("claim", "--roadmap", RM, "--session", SID)
        a = self.tmp_dir("A1-plan", "--epic", "A1", "--purpose", "계획")
        b = self.tmp_dir("A1-plan", "--epic", "A1", "--purpose", "계획")
        self.assertNotEqual(a, b)
        for p in (a, b):
            self.assertEqual(p.parent, self._mdir() / "files" / "tmp")
            self.assertRegex(p.name, r"\AA1-plan-[0-9a-f]{16}\Z")
            self.assertTrue(p.is_dir())
        self.assertEqual([(r["종류"], r["경로"], r["에픽"], r["용도"]) for r in self._rows()],
                         [("tmp", str(a), "A1", "계획"), ("tmp", str(b), "A1", "계획")])
        self.assertEqual(self.err, "")
        shutil.rmtree(a)
        self.assertNotIn(self.tmp_dir("A1-plan"), (a, b))

    def test_tmp_dir_without_epic_uses_dash(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        a = self.tmp_dir("A1-plan")
        self.assertEqual([(r["종류"], r["경로"], r["에픽"], r["용도"]) for r in self._rows()], [("tmp", str(a), "-", "-")])

    def unrecorded(self, *extra, session=SID):
        """적지 못하는 자리에서 부른 `resource-dir` — 폴더는 있고 장부는 그대로다. 적지 못했다는 오류 줄을 낸다."""
        path = L.mpath(self.w, RM)
        before = path.read_bytes()
        folder = self.tmp_dir("A1-plan", *extra, session=session)
        self.assertTrue(folder.is_dir())
        self.assertEqual(path.read_bytes(), before)
        said = [l for l in self.err.splitlines() if "적지 못했다" in l]
        self.assertEqual(len(said), 1, self.err)
        return said[0]

    def test_tmp_dir_by_non_holder_still_works(self):   # AC2
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.assertIn(SID, self.unrecorded(session=OTHER))
        clean = {k: v for k, v in os.environ.items() if k not in SessionDefault.ENV_KEYS}
        with mock.patch.dict(os.environ, clean, clear=True):
            self.assertIn("세션 번호를 얻지 못했다", self.unrecorded(session=None))
        L.mpath(self.w, RM).write_text("깨진 글\n", encoding="utf-8")
        self.assertIn("기계 상태를 읽지 못했다", self.unrecorded())

    def test_tmp_dir_with_cell_the_ledger_cannot_hold(self):   # 칸이 밀리거나 줄이 갈라진 채로는 적지 않는다
        self.cli("claim", "--roadmap", RM, "--session", SID)
        for extra in (("--purpose", "계획 · 구현"), ("--epic", "A1 · A2"), ("--purpose", "계획\n구현"),
                      ("--purpose", "계획\r구현"), ("--epic", "A1\u2028A2")):
            with self.subTest(extra=extra):
                self.unrecorded(*extra)
        self.assertEqual(self._rows(), [])

    def test_tmp_dir_survives_unexpected_write_error(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        (self._mdir() / "files" / "tmp").mkdir(parents=True)
        os.chmod(str(self._mdir()), 0o500)   # 폴더는 만들 수 있고 장부 파일만 새로 쓸 수 없다
        try:
            said = self.unrecorded()
        finally:
            os.chmod(str(self._mdir()), 0o755)
        self.assertIn("PermissionError", said)

    def test_tmp_dir_stdout_is_only_the_path_when_the_write_says_more(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        path = L.mpath(self.w, RM)
        path.write_text(path.read_text(encoding="utf-8") + "\n## 레포 설정\n\n- test_command · x\n", encoding="utf-8")
        a = self.tmp_dir("A1-plan")   # 표준 출력이 한 줄인지는 tmp_dir 이 본다
        self.assertEqual([r["경로"] for r in self._rows()], [str(a)])
        self.assertIn("## 레포 설정", self.err)

    def test_report_and_relay_dirs_are_not_recorded(self):   # AC1 — 명령도 함수도 같은 폴더를 다시 낸다
        self.cli("claim", "--roadmap", RM, "--session", SID)
        for kind in ("report", "relay"):
            for _again in range(2):
                rc, out = self.cli("resource-dir", "--roadmap", RM, "--session", SID, "--kind", kind, "--name", "A1",
                                   "--epic", "A1")
                self.assertEqual((rc, out), (0, "%s\n" % (self._mdir() / "files" / kind / "A1")))
        for kind in ("tmp", "report", "relay"):
            made = L.resource_dir(self.w, RM, kind, "A2")
            self.assertEqual(made, self._mdir() / "files" / kind / "A2")
            self.assertEqual(L.resource_dir(self.w, RM, kind, "A2"), made)
        self.assertEqual(self._rows(), [])

    def test_tmp_dir_that_cannot_be_made_leaves_no_row(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        kept = self.tmp_dir("A0")
        base = self._mdir() / "files" / "tmp"
        os.chmod(str(base), 0o500)
        try:
            rc, out = self.cli("resource-dir", "--roadmap", RM, "--session", SID, "--kind", "tmp", "--name", "A1")
        finally:
            os.chmod(str(base), 0o755)
        self.assertEqual(rc, 3, out)
        self.assertIn("PermissionError", out)
        self.assertEqual([r["경로"] for r in self._rows()], [str(kept)])
        self.assertEqual(list(base.iterdir()), [kept])

    def test_tmp_dir_made_but_not_confirmed_keeps_its_row(self):   # 폴더가 생겼으면 줄이 그 폴더의 하나뿐인 실마리다
        self.cli("claim", "--roadmap", RM, "--session", SID)
        base, real = self._mdir() / "files" / "tmp", Path.mkdir
        for n, target in enumerate((self.t, base)):   # 다른 자리로 · 제자리를 맴도는 링크로(확인이 예외를 낸다)
            base.mkdir(parents=True)

            def swapped(path, *args, **kwargs):   # 만든 바로 뒤에 다른 쪽이 그 자리를 링크로 바꾼다
                real(path, *args, **kwargs)
                if path.name.startswith("A1-"):
                    base.rename(base.with_name("moved%d" % n))
                    base.symlink_to(target)
            with self.subTest(target=target):
                with mock.patch.object(Path, "mkdir", swapped):
                    rc, out = self.cli("resource-dir", "--roadmap", RM, "--session", SID, "--kind", "tmp", "--name", "A1")
                self.assertEqual(rc, 3, out)
                self.assertEqual(len(self._rows()), n + 1)
                self.assertIn(self._rows()[-1]["경로"], out)
            base.unlink()

    def test_tmp_dir_row_that_cannot_be_taken_back_is_said(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        mdir, real = self._mdir(), Path.mkdir

        def shut(path, *args, **kwargs):   # 줄을 적은 뒤 디스크가 막힌다 — 폴더도 못 만들고 장부도 다시 못 쓴다
            if path.name.startswith("A1-"):
                os.chmod(str(mdir), 0o500)
                raise PermissionError(13, "denied")
            return real(path, *args, **kwargs)
        err = io.StringIO()
        try:
            with mock.patch.object(Path, "mkdir", shut), redirect_stderr(err):
                rc, out = self.cli("resource-dir", "--roadmap", RM, "--session", SID, "--kind", "tmp", "--name", "A1")
        finally:
            os.chmod(str(mdir), 0o755)
        self.assertEqual(rc, 3, out)
        left = self._rows()[0]["경로"]
        self.assertEqual(len([l for l in err.getvalue().splitlines() if left in l]), 1, err.getvalue())

    def test_tmp_dir_name_already_there_is_drawn_again(self):   # 남의 폴더도 남의 줄도 그대로다
        self.cli("claim", "--roadmap", RM, "--session", SID)
        with mock.patch("secrets.token_hex", side_effect=["a" * 16]):
            first = self.tmp_dir("A1", "--purpose", "앞")
        with mock.patch("secrets.token_hex", side_effect=["a" * 16, "b" * 16]):
            second = self.tmp_dir("A1", "--purpose", "뒤")
        self.assertEqual(second.name, "A1-" + "b" * 16)
        self.assertEqual([(r["경로"], r["용도"]) for r in self._rows()], [(str(first), "앞"), (str(second), "뒤")])
        with mock.patch("secrets.token_hex", side_effect=["a" * 16, "c" * 16]):
            self.tmp_dir("A1", "--purpose", "앞 · 뒤")   # 적지 않은 줄은 빼지도 않는다
        self.assertEqual([r["경로"] for r in self._rows()], [str(first), str(second)])
        with mock.patch("secrets.token_hex", return_value="a" * 16):
            rc, out = self.cli("resource-dir", "--roadmap", RM, "--session", SID, "--kind", "tmp", "--name", "A1")
        self.assertEqual(rc, 3, out)
        self.assertEqual([r["경로"] for r in self._rows()], [str(first), str(second)])

    def test_resource_dir_refuses_bad_name_kind_and_symlink(self):
        for name in ("", ".", "..", "a/b", "a b", "가"):
            rc, out = self.cli("resource-dir", "--roadmap", RM, "--kind", "tmp", "--name", name)
            self.assertEqual(rc, 2, (name, out))
        with self.assertRaises(SystemExit):
            self.cli("resource-dir", "--roadmap", RM, "--kind", "other", "--name", "x")
        (self._mdir() / "files").mkdir(parents=True)
        elsewhere = self.t / "elsewhere"
        elsewhere.mkdir()
        (self._mdir() / "files" / "tmp").symlink_to(elsewhere)
        rc, out = self.cli("resource-dir", "--roadmap", RM, "--kind", "tmp", "--name", "x")
        self.assertEqual(rc, 3, out)
        self.assertEqual(list(elsewhere.iterdir()), [])

    def test_resource_dir_refusal_writes_no_row(self):   # 이름 · 링크 검사는 무엇을 적기 전이다
        self.cli("claim", "--roadmap", RM, "--session", SID)
        (self._mdir() / "files").mkdir()
        (self._mdir() / "files" / "tmp").symlink_to(self.t)
        before = L.mpath(self.w, RM).read_bytes()
        for name, want in (("..", 2), ("", 2), ("x", 3)):
            rc, out = self.cli("resource-dir", "--roadmap", RM, "--session", SID, "--kind", "tmp", "--name", name)
            self.assertEqual(rc, want, (name, out))
        self.assertEqual(L.mpath(self.w, RM).read_bytes(), before)

    def test_resource_kind_only_direct_children(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        files = self._mdir() / "files"
        (files / "tmp" / "a" / "deep").mkdir(parents=True)
        (files / "other" / "b").mkdir(parents=True)
        self.assertIsNone(L.disposable_kind(self.w, RM, files / "tmp" / "a" / "deep"))
        self.assertIsNone(L.disposable_kind(self.w, RM, files / "other" / "b"))
        self.assertIsNone(L.disposable_kind(self.w, RM, files / "tmp"))
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(files / "tmp" / "a" / "deep"))
        self.assertEqual(rc, 2, out)
        self.assertTrue((files / "tmp" / "a" / "deep").exists())
        target = self.t / "keep"
        target.mkdir()
        link = files / "tmp" / "link"
        link.symlink_to(target)
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(link))
        self.assertEqual(rc, 3, out)
        self.assertTrue(target.exists())

    def test_cleanup_failed_resource_delete_keeps_row(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, out = self.cli("resource-dir", "--roadmap", RM, "--kind", "report", "--name", "stuck")
        p = Path(out.strip())
        (p / "sub").mkdir()
        (p / "sub" / "f.md").write_text("x", encoding="utf-8")
        self._row(p)
        os.chmod(str(p / "sub"), 0o500)
        try:
            rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
        finally:
            os.chmod(str(p / "sub"), 0o755)
        self.assertEqual(rc, 3, out)
        self.assertTrue(p.exists())
        self.assertEqual(len(self._rows()), 1)

    def test_cleanup_gone_review_pack_drops_row(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        pack = self._mdir() / "review" / "gone"
        self._row(pack)
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(pack))
        self.assertEqual(rc, 0, out)
        self.assertEqual(self._rows(), [])

    def test_cleanup_refuses_own_seat(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        seat = self.add_wt("seat", "feature/seat")
        inner = self.add_wt("inner", "feature/inner")
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = L.main(["--root", str(seat), "cleanup-check", "--path", str(seat)])
        self.assertEqual(rc, 2)
        with redirect_stdout(buf):
            rc = L.main(["--root", str(seat), "cleanup", "--roadmap", RM, "--session", SID, "--path", str(seat)])
        self.assertEqual(rc, 2)
        self.assertTrue(seat.exists())
        old = os.getcwd()
        os.chdir(str(inner))
        try:
            rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(inner))
        finally:
            os.chdir(old)
        self.assertEqual(rc, 2)
        self.assertTrue(inner.exists())

    def test_cleanup_failed_delete_keeps_row_and_folder(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        pack = self._mdir() / "review" / "stuck"
        (pack / "sub").mkdir(parents=True)
        (pack / "sub" / "f.md").write_text("x", encoding="utf-8")
        self._row(pack)
        os.chmod(str(pack / "sub"), 0o500)
        try:
            rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(pack))
        finally:
            os.chmod(str(pack / "sub"), 0o755)
        self.assertEqual(rc, 3, out)
        self.assertTrue(pack.exists())
        self.assertEqual(len(self._rows()), 1)

    def test_young_lock_without_owner_is_live(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        mc = self._mdir() / "merge-check"
        suite_lock.lock_path(self._mdir()).mkdir(parents=True)
        (mc / "run-y").mkdir(parents=True)
        copy = mc / "run-y" / "base"
        sh(self.w, "worktree", "add", "-q", "--detach", str(copy), "trunk")
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(copy))
        self.assertEqual(rc, 3, out)
        self.assertTrue(copy.exists())

    def test_orphans_missing_folder(self):
        gone = self.add_wt("gone", "feature/g")
        shutil.rmtree(str(gone))
        rc, out = self.cli("orphans", "--roadmap", RM)
        self.assertEqual(rc, 0)
        self.assertIn("폴더 없음(prunable)", out)
        self.assertNotIn("깨끗", out)

    def test_orphans(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        known = self.add_wt("known")
        stray = self.add_wt("stray", "feature/stray")
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                 "--cells", "worktree · %s · A1 · 설계 · t" % known)
        rc, out = self.cli("orphans", "--roadmap", RM)
        self.assertEqual(rc, 0)
        self.assertIn(str(stray.resolve()), out)
        self.assertNotIn(str(known.resolve()), out)
        self.assertNotIn(str(self.w.resolve()) + "\t", out)
        self.assertIn("feature/stray", out)

    def test_orphans_symlink_loop_skips_only_its_row(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        known, stray = self.add_wt("known"), self.add_wt("stray", "feature/stray")
        spin = self.t / "spin"
        spin.symlink_to(spin)
        for p in (spin / "x", known):
            self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원", "--cells", "worktree · %s · A1 · 설계 · t" % p)
        rc, out = self.cli("orphans", "--roadmap", RM)
        self.assertEqual(rc, 0, out)
        self.assertEqual([ln.split("\t")[0] for ln in out.splitlines() if "\t" in ln], [str(stray.resolve())])
        self.assertEqual(len([ln for ln in out.splitlines() if str(spin / "x") in ln]), 1, out)

    @unittest.skipIf(os.geteuid() == 0, "root 는 권한 없는 폴더도 읽는다")
    def test_orphans_tells_ignored_files_from_changes_and_from_unread(self):   # AC8
        self._ignore("*.env")
        trees = {name: self.add_wt("wt-" + name, "feature/" + name) for name in ("clean", "env", "changed", "both", "unread")}
        for name in ("env", "both"):
            (trees[name] / ".env").write_text("x", encoding="utf-8")
        for name in ("changed", "both"):
            (trees[name] / "new.txt").write_text("x", encoding="utf-8")
        locked = trees["unread"] / "locked"
        locked.mkdir()
        self.addCleanup(locked.chmod, 0o755)
        locked.chmod(0)
        rc, out = self.cli("orphans", "--roadmap", RM)
        self.assertEqual(rc, 0, out)
        rows = [ln.split("\t") for ln in out.splitlines()]
        self.assertEqual({len(r) for r in rows}, {3}, out)
        cell = {name: next(r[2] for r in rows if r[0] == str(p.resolve())) for name, p in trees.items()}
        self.assertEqual({name: "깨끗" in c for name, c in cell.items()},
                         {"clean": True, "env": False, "changed": False, "both": False, "unread": False}, out)
        self.assertEqual(len(set(cell.values())), 5, out)   # 있는 것과 확인하지 못한 것을 다르게 말한다
        self.assertEqual({name: "무시" in c for name, c in cell.items() if name != "clean"},
                         {"env": True, "changed": False, "both": True, "unread": True}, out)
        self.assertTrue(cell["both"].startswith(cell["changed"]), out)   # 바뀐 것의 수에 무시된 파일을 더하지 않는다
        self.assertEqual({name: "못" in c for name, c in cell.items()}, {n: n == "unread" for n in cell}, out)

    def test_orphans_skips_merge_check_copies(self):   # AC38 — 스위트 대조가 남긴 사본은 주인 모를 것이 아니다
        self.cli("claim", "--roadmap", RM, "--session", SID)
        run = self._mdir() / "merge-check" / "run-z"
        run.mkdir(parents=True)
        for name in ("base", "merged", "extra"):
            sh(self.w, "worktree", "add", "-q", "--detach", str(run / name), "trunk")
        stray = self.add_wt("stray", "feature/stray")
        rc, out = self.cli("orphans", "--roadmap", RM)
        self.assertEqual(rc, 0)
        listed = [ln.split("\t")[0] for ln in out.splitlines() if "\t" in ln]
        self.assertEqual(sorted(listed), sorted([str(stray.resolve()), str((run / "extra").resolve())]))

    def test_orphans_skips_other_roadmaps_merge_copies(self):   # AC38 — 사본 빼기는 로드맵을 가르지 않는다
        self.cli("claim", "--roadmap", RM, "--session", SID)
        other = self._mdir().parent / "other" / "merge-check" / "run-y"
        outside = self.t / "merge-check" / "run-x"
        for run in (other, outside):
            run.mkdir(parents=True)
        for p in (other / "base", other / "merged", other / "extra", outside / "base"):
            sh(self.w, "worktree", "add", "-q", "--detach", str(p), "trunk")
        rc, out = self.cli("orphans", "--roadmap", RM)
        self.assertEqual(rc, 0)
        listed = [ln.split("\t")[0] for ln in out.splitlines() if "\t" in ln]
        self.assertEqual(sorted(listed), sorted([str((other / "extra").resolve()), str((outside / "base").resolve())]))


SPEC_DOC = "---\nroadmap: plan/rm/roadmap.md\n---\n\n# 설계\n\n## Acceptance Criteria\n\n- AC1 가\n"


class Records(unittest.TestCase):
    def test_insert_record_creates_and_appends(self):
        t = L.insert_record(SPEC_DOC, "흐름: 설계 흐름(기본)")
        self.assertTrue(t.endswith("## 지휘 기록\n\n- 흐름: 설계 흐름(기본)\n"), t)
        t2 = L.insert_record(t + "\n## 판정\n\n- Ruling: x\n", "- 건너뜀: 통합 리뷰 — 테스트 없음")
        self.assertIn("- 흐름: 설계 흐름(기본)\n- 건너뜀: 통합 리뷰 — 테스트 없음\n\n## 판정", t2)

    def test_insert_record_refuses_duplicate_heading(self):
        with self.assertRaises(L.Fail) as cm:
            L.insert_record(SPEC_DOC + "\n## 지휘 기록\n\n- a\n\n## 지휘 기록\n\n- b\n", "c")
        self.assertEqual(cm.exception.rc, 3)

    def test_insert_record_refuses_newline_and_unreadable_approval(self):
        with self.assertRaises(L.Fail) as cm:
            L.insert_record(SPEC_DOC, "a\n## 판정")
        self.assertEqual(cm.exception.rc, 2)
        with self.assertRaises(L.Fail) as cm:
            L.insert_record(SPEC_DOC, "- spec 승인 · 날짜없음 · 「예」")
        self.assertEqual(cm.exception.rc, 2)

    def test_harvest_keeps_bold_marker(self):
        self.assertEqual(L.harvest("**Ruling:** a", [])["lines"], ["- **Ruling:** a"])

    def test_insert_sections_real_shape_and_duplicate_sub(self):
        doc = (SPEC_DOC + "\n## 판정\n\n### plans/p1.md\n\n- Ruling: a\n\n### plans/p2.md\n\n- Ruling: b\n"
               "\n## 구현 대조 — plans/p1.md\n\n- 구현 대조: x\n\n## 구현 대조 — plans/p2.md\n\n- 구현 대조: y\n")
        t = L.insert_sections(doc, "plans/p3.md", ["- Ruling: c"], "z", "w")
        self.assertLess(t.index("### plans/p3.md"), t.index("## 구현 대조 — plans/p1.md"))
        self.assertEqual(t.count("## 판정"), 1)
        with self.assertRaises(L.Fail) as cm:
            L.insert_sections(doc, "plans/p2.md", ["- Ruling: c"], "z", "w")
        self.assertEqual(cm.exception.rc, 2)
        only = SPEC_DOC + "\n## 판정\n\n### plans/p2.md\n\n- Ruling: b\n"
        with self.assertRaises(L.Fail) as cm:
            L.insert_sections(only, "plans/p2.md", ["- Ruling: c"], "z", "w")
        self.assertEqual(cm.exception.rc, 2)
        self.assertIn("판정 절 안", str(cm.exception))

    def test_line_break_chars_refused_everywhere(self):
        for bad in ("a\u2028b", "a\x0bb", "a\x85b", "a\rb"):
            with self.assertRaises(L.Fail, msg=repr(bad)):
                L.insert_record(SPEC_DOC, bad)
            for args in ((bad, ["- r"], "i", "c"), ("p", [bad], "i", "c"), ("p", ["- r"], bad, "c"), ("p", ["- r"], "i", bad)):
                with self.assertRaises(L.Fail, msg=repr(args)):
                    L.insert_sections(SPEC_DOC, *args)

    def test_approval_line_round_trips_with_status_reader(self):
        import roadmap_model as M
        t = L.insert_record(SPEC_DOC, L.approval_line("2026-10-18", "① /compact 후 다음 세션 줄 (권장)"))
        self.assertEqual(M.approval_date(t), "2026-10-18")
        self.assertIn("- spec 승인 · 2026-10-18 · 「① /compact 후 다음 세션 줄 (권장)」", t)

    def test_insert_sections_new_and_continue(self):
        t = L.insert_sections(SPEC_DOC, "plans/p1.md", ["- Ruling: a"], "경고 없음 (AC 1개)", "AC 1개 중 구현됨 1")
        self.assertIn("## 판정\n\n### plans/p1.md\n\n- Ruling: a\n", t)
        self.assertIn("## 구현 대조 — plans/p1.md\n\n- 구현 대조: 경고 없음 (AC 1개)\n- 보고: AC 1개 중 구현됨 1\n", t)
        t2 = L.insert_sections(t, "plans/p2.md", ["- Ruling: b"], "경고 없음", "AC 1개 중 구현됨 1")
        self.assertEqual(t2.count("## 판정"), 1)
        self.assertLess(t2.index("### plans/p2.md"), t2.index("## 구현 대조 — plans/p1.md"))
        with self.assertRaises(L.Fail) as cm:
            L.insert_sections(t2, "plans/p2.md", [], "x", "y")
        self.assertEqual(cm.exception.rc, 2)

    def test_insert_record_finds_the_section_after_a_nested_block(self):   # E7 AC12 — 블록 뒤의 절을 못 찾아 절을 또 만들지 않는다
        doc = SPEC_DOC + "\n````md\n```bash\necho hi\n````\n\n## 지휘 기록\n\n- 흐름: 가\n"
        t = L.insert_record(doc, L.approval_line("2026-10-18", "①"))
        self.assertEqual(t, doc + "- spec 승인 · 2026-10-18 · 「①」\n")

    def test_insert_sections_ignores_headings_in_code_blocks(self):   # E7 AC12
        for block in ("````md\n```\n## 판정\n\n## 구현 대조 — plans/p1.md\n```\n````\n", "~~~\n## 판정\n\n## 구현 대조 — plans/p1.md\n~~~\n"):
            t = L.insert_sections(SPEC_DOC + "\n" + block, "plans/p1.md", ["- Ruling: a"], "x", "y")
            self.assertTrue(t.startswith(SPEC_DOC + "\n" + block), t)
            self.assertIn("\n## 판정\n\n### plans/p1.md\n\n- Ruling: a\n", t[len(SPEC_DOC + "\n" + block):])

    def test_insert_sections_refuses_headless_rulings(self):
        doc = SPEC_DOC + "\n## 판정\n\n- Ruling: 옛 줄\n"
        with self.assertRaises(L.Fail) as cm:
            L.insert_sections(doc, "plans/p2.md", ["- Ruling: b"], "x", "y")
        self.assertEqual(cm.exception.rc, 3)

    def test_harvest(self):
        got = L.harvest("끝\n- Ruling: b — 왜 — 값\nRuling: c — 왜 — 값\n", ["- Ruling: a — 왜 — 값\n- Ruling: b — 왜 — 값\n"])
        self.assertEqual(got["lines"], ["- Ruling: a — 왜 — 값", "- Ruling: b — 왜 — 값", "- Ruling: c — 왜 — 값"])
        self.assertEqual((len(got["only_report"]), len(got["only_ledger"])), (1, 1))
        self.assertEqual(L.harvest("없음", [])["lines"], [])

    def test_write_atomic_keeps_file_on_bad_text(self):
        d = Path(tempfile.mkdtemp())
        try:
            p = d / "x.md"
            p.write_text("원래", encoding="utf-8")
            with self.assertRaises(L.Fail):
                L.write_atomic(p, "깨진 \udc80 글")
            self.assertEqual(p.read_text(encoding="utf-8"), "원래")
            os.chmod(str(p), 0o644)
            L.write_atomic(p, "새로")
            self.assertEqual(p.stat().st_mode & 0o777, 0o644)
        finally:
            shutil.rmtree(str(d))


class Pending(Repo):
    def test_flush_moves_rows_into_spec(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "쌓인 기록",
                 "--cells", "A1 · 지휘 기록 · 건너뜀: 통합 리뷰 — 이유 · 둘")
        spec = self.w / "s.md"
        spec.write_text(SPEC_DOC, encoding="utf-8")
        rc, out = self.cli("pending", "--roadmap", RM)
        self.assertIn("건너뜀: 통합 리뷰 — 이유 · 둘", out)
        rc, _o = self.cli("flush", "--roadmap", RM, "--session", SID, "--epic", "A1", "--spec", str(spec))
        self.assertEqual(rc, 0)
        self.assertIn("## 지휘 기록\n\n- 건너뜀: 통합 리뷰 — 이유 · 둘\n", spec.read_text(encoding="utf-8"))
        self.assertEqual(cs.load(L.mpath(self.w, RM), RM)["쌓인 기록"], [])

    def test_flush_keeps_a_row_added_meanwhile(self):
        """설계문서에 옮긴 뒤 빼기 전에 다른 명령이 더한 줄은 옮기지 않았으므로 남는다."""
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "쌓인 기록", "--cells", "A1 · 지휘 기록 · 앞의 줄")
        spec, path, late = self.w / "s.md", L.mpath(self.w, RM), {"에픽": "A1", "절": "지휘 기록", "글": "늦게 온 줄"}
        spec.write_text(SPEC_DOC, encoding="utf-8")
        flush = subprocess.Popen([sys.executable, str(SCRIPTS / "conductor_ledger.py"), "--root", str(self.w), "flush", "--roadmap", RM,
                                  "--session", SID, "--epic", "A1", "--spec", str(spec)], stdout=subprocess.DEVNULL)
        with cs.locked(path.parent):
            while "앞의 줄" not in spec.read_text(encoding="utf-8") and flush.poll() is None:
                time.sleep(0.01)
            data = cs.load(path, RM)
            data["쌓인 기록"].append(late)
            cs.save(path, RM, data, SID)
        self.assertEqual(flush.wait(), 0)
        self.assertEqual(cs.load(path, RM)["쌓인 기록"], [late])

    def test_flush_non_holder_leaves_spec_and_twice_is_idempotent(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "쌓인 기록",
                 "--cells", "A1 · 지휘 기록 · 건너뜀: 통합 리뷰")
        spec = self.w / "s.md"
        spec.write_text(SPEC_DOC, encoding="utf-8")
        rc, _o = self.cli("flush", "--roadmap", RM, "--session", OTHER, "--epic", "A1", "--spec", str(spec))
        self.assertEqual(rc, 5)
        self.assertEqual(spec.read_text(encoding="utf-8"), SPEC_DOC)
        self.cli("flush", "--roadmap", RM, "--session", SID, "--epic", "A1", "--spec", str(spec))
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "쌓인 기록",
                 "--cells", "A1 · 지휘 기록 · 건너뜀: 통합 리뷰")
        self.cli("flush", "--roadmap", RM, "--session", SID, "--epic", "A1", "--spec", str(spec))
        self.assertEqual(spec.read_text(encoding="utf-8").count("- 건너뜀: 통합 리뷰"), 1)

    def test_flush_double_heading_rc3_and_dash_text_not_doubled(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "쌓인 기록",
                 "--cells", "A1 · 지휘 기록 · - 대시 시작")
        spec = self.w / "s.md"
        two = SPEC_DOC + "\n## 지휘 기록\n\n- a\n\n## 지휘 기록\n\n- b\n"
        spec.write_text(two, encoding="utf-8")
        rc, _o = self.cli("flush", "--roadmap", RM, "--session", SID, "--epic", "A1", "--spec", str(spec))
        self.assertEqual(rc, 3)
        self.assertEqual(spec.read_text(encoding="utf-8"), two)
        spec.write_text(SPEC_DOC, encoding="utf-8")
        self.cli("flush", "--roadmap", RM, "--session", SID, "--epic", "A1", "--spec", str(spec))
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "쌓인 기록",
                 "--cells", "A1 · 지휘 기록 · - 대시 시작")
        rc, out = self.cli("flush", "--roadmap", RM, "--session", SID, "--epic", "A1", "--spec", str(spec))
        self.assertEqual(spec.read_text(encoding="utf-8").count("- 대시 시작"), 1)
        self.assertIn("건너뛰었다", out)

    def test_write_sections_refuses_empty_or_stray_rulings(self):
        spec = self.w / "s.md"
        spec.write_text(SPEC_DOC, encoding="utf-8")
        r = self.w / "r.md"
        for body, want in (("", 3), ("\n\n", 3), ("- Ruling: a\n그냥 글\n", 2), ("그냥 글\n", 2), ("- \n", 3), ("-\n", 2)):
            r.write_text(body, encoding="utf-8")
            rc, _o = self.cli("write-sections", "--spec", str(spec), "--plan", "plans/p1.md", "--rulings", str(r),
                              "--impl-line", "x", "--counts", "y")
            self.assertEqual(rc, want, body)
            self.assertEqual(spec.read_text(encoding="utf-8"), SPEC_DOC)

    def test_ruling_with_a_line_separator_reaches_the_spec_whole(self):
        spec, led, rep, out = (self.w / n for n in ("s.md", "progress.md", "report.md", "r.md"))
        rep.write_text("끝\n", encoding="utf-8")
        for sep, shown in (("\u2028", "\\u2028"), ("\r", "\\r")):   # `\r` 는 원장을 읽을 때 개행으로 바꾸면 사라진다
            with self.subTest(sep=repr(sep)):
                spec.write_text(SPEC_DOC, encoding="utf-8")
                led.write_bytes(("Ruling 3: 앞%s뒤쪽 글\n" % sep).encode("utf-8"))
                rc, _o = self.cli("rulings", "--report", str(rep), "--ledger", str(led), "--out", str(out))
                self.assertEqual(rc, 0)
                rc, _o = self.cli("write-sections", "--spec", str(spec), "--plan", "plans/p1.md", "--rulings", str(out),
                                  "--impl-line", "x", "--counts", "y")
                self.assertEqual(rc, 0)
                got = L.section_lines(spec.read_text(encoding="utf-8"), "## 판정")
                self.assertEqual([l for l in got if l.startswith("- ")], ["- Ruling 3: 앞%s뒤쪽 글" % shown])

    def test_record_rejects_bad_date_and_writes_good_one(self):
        spec = self.w / "s.md"
        spec.write_text(SPEC_DOC, encoding="utf-8")
        for bad in ("2026-1-8", "26-10-18", "2026-13-40x", "2026-10-18 "):
            rc, _o = self.cli("record", "--spec", str(spec), "--approval", "--date", bad, "--choice", "예")
            self.assertEqual(rc, 2, bad)
        self.assertEqual(spec.read_text(encoding="utf-8"), SPEC_DOC)
        rc, _o = self.cli("record", "--spec", str(spec), "--approval", "--date", "2026-10-18", "--choice", "예")
        self.assertEqual(rc, 0)
        self.assertIn("- spec 승인 · 2026-10-18 · 「예」", spec.read_text(encoding="utf-8"))


class LiveAgent(Repo):
    def _add(self, cells):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.assertEqual(self.cli("add", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                                  "--cells", cells)[0], 0)

    def _ask(self, epic, work):
        return self.cli("live-agent", "--roadmap", RM, "--epic", epic, "--work", work)

    def test_no_row_is_rc1(self):
        self.assertEqual(self._ask("A1", "계획")[0], 1)

    def test_matching_row_is_rc0_and_printed(self):
        self._add("plan-a1 · A1 · 계획 · /w/a1 · 2026-10-18")
        rc, out = self._ask("A1", "계획")
        self.assertEqual(rc, 0)
        self.assertIn("plan-a1 · A1 · 계획 · /w/a1", out)

    def test_other_epic_or_other_work_is_rc1(self):
        self._add("plan-a1 · A1 · 계획 · /w/a1 · 2026-10-18")
        self.assertEqual(self._ask("A2", "계획")[0], 1)
        self.assertEqual(self._ask("A1", "구현")[0], 1)

    def test_broken_machine_state_is_rc3_not_none(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        path = L.mpath(self.w, RM)
        path.write_text("깨진 글\n", encoding="utf-8")
        rc, out = self._ask("A1", "계획")
        self.assertEqual(rc, 3)
        self.assertNotIn("agent 없음", out)
        self.assertEqual(path.read_text(encoding="utf-8"), "깨진 글\n")

    def test_unexpected_error_is_rc3_not_none(self):
        """예상 밖 예외(여기서는 기계 상태 폴더를 못 여는 PermissionError)는 파이썬 기본 rc 1(「없음」)이 아니라 rc 3 이다 —
        rc 1 이면 리더가 같은 계획 agent 를 한 번 더 보낸다."""
        self._add("plan-a1 · A1 · 계획 · /w/a1 · 2026-10-18")
        d = L.mpath(self.w, RM).parent
        os.chmod(str(d), 0)
        self.addCleanup(os.chmod, str(d), 0o755)
        p = subprocess.run([sys.executable, str(Path(L.__file__)), "--root", str(self.w), "live-agent", "--roadmap", RM,
                            "--epic", "A1", "--work", "계획"], capture_output=True, encoding="utf-8", env=ENV)
        self.assertEqual(p.returncode, 3, p.stdout + p.stderr)
        self.assertIn("내부 오류", p.stdout)
        self.assertNotIn("agent 없음", p.stdout)


class Seats(Repo):
    """담당자의 자리를 만드는 준비물 — 워크트리 · 등록 · 주인 기록 · 짝 임시 폴더."""
    HOME = ".claude/worktrees"

    def setUp(self):
        super().setUp()
        self.w = self.w.resolve()   # git 이 등록하는 표기
        self.dead = self.dead_pid()
        self.env(CLAUDE_PID="4242", CLAUDE_CODE_SESSION_ID=SID)
        self.cli("claim", "--roadmap", RM, "--session", SID)

    def env(self, **kw):
        """git 설정은 임시 레포의 것만 쓰고, 이 셸의 세션 · 프로세스 번호는 물려받지 않는다. 값이 None 이면 뺀다."""
        clean = {k: v for k, v in ENV.items() if k not in SessionDefault.ENV_KEYS + ("CLAUDE_PID",)}
        clean.update({k: v for k, v in kw.items() if v is not None})
        p = mock.patch.dict(os.environ, clean, clear=True)
        p.start()
        self.addCleanup(p.stop)

    def dead_pid(self):
        p = subprocess.Popen(["true"])
        p.wait()
        return str(p.pid)

    def wt(self, rel, *how):
        p = self.w / rel
        sh(self.w, "worktree", "add", "-q", *(how or ("--detach",)), str(p))
        return p

    def register(self, cells, *extra, rc=0):
        """등록 명령 — (표준 출력, 표준 오류). 칸은 `이름 · 에픽 · 일 · worktree · 보낸 때` 이다."""
        err = io.StringIO()
        with redirect_stderr(err):
            got, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent", "--cells", cells,
                                *extra)
        self.assertEqual(got, rc, out + err.getvalue())
        return out, err.getvalue()

    def agents(self):
        return [tuple(r.values()) for r in L.load(self.w, RM)["살아 있는 agent"]]

    def resources(self):
        return [(r["종류"], r["경로"], r["에픽"], r["용도"]) for r in L.load(self.w, RM)["자원"]]

    def owners(self):
        """공유 설정에 적힌 주인 기록 {관리 이름: {칸: 값}}."""
        got = {}
        text = subprocess.run(["git", "config", "--local", "-z", "--get-regexp", r"^devbrew\.worktree\."], cwd=str(self.w),
                              env=ENV, capture_output=True, encoding="utf-8").stdout
        for item in text.split("\0")[:-1]:
            key, value = item.split("\n", 1)
            name, field = key[len("devbrew.worktree."):].rsplit(".", 1)
            got.setdefault(name, {})[field] = value
        return got

    def own(self, wt, **fields):
        """지금의 등록 전에 있던 주인 기록."""
        name = Path(sh(wt, "rev-parse", "--absolute-git-dir").strip()).name
        fields = dict({"created": "2100-01-01T00:00:00Z"}, **fields)
        for field, value in fields.items():
            if value is not None:
                sh(self.w, "config", "devbrew.worktree.%s.%s" % (name, field), value)
        return self.owners()[name]

    def sweep(self, *how):
        """이 레포의 거두기가 지금 지울 것(지우지는 않는다). how 에 빈 글을 주면 정말 지운다."""
        flags = [f for f in how or ("--dry-run",) if f]
        p = subprocess.run([sys.executable, str(SCRIPTS / "reclaim.py"), "sweep", *flags, "--repo", str(self.w)],
                           env=dict(ENV, PATH="/usr/bin:/bin:/usr/sbin:/sbin", LC_ALL="en_US.UTF-8"),
                           capture_output=True, encoding="utf-8")
        self.assertEqual(p.returncode, 0, p.stderr)
        return p.stdout

    def pair(self, name):
        """담당자의 짝 임시 폴더 — 명령이 만든 진짜 폴더의 경로."""
        rc, out = self.cli("resource-dir", "--roadmap", RM, "--session", SID, "--kind", "tmp", "--name", name, "--epic", "A1")
        self.assertEqual(rc, 0, out)
        return out.strip()


class RegisterWorktree(Seats):
    """`add --section "살아 있는 agent"` 가 담당자의 워크트리를 worktree 칸 · 자원 줄 · 주인 기록에 함께 적는다(AC3 · AC24)."""

    def test_add_agent_by_number_records_worktree(self):   # AC3
        wt = self.wt(self.HOME + "/agent-a1")
        tmp = str(self.t / "짝 폴더")
        out, err = self.register("a1 · A1 · qg 리뷰 · agent 격리 worktree · t", "--tmp", tmp)
        self.assertEqual((out.count("\n"), err), (1, ""), out)
        self.assertEqual(self.agents(), [("a1", "A1", "qg 리뷰", str(wt), "t")])
        self.assertEqual(self.resources(), [("worktree", str(wt), "A1", "qg 리뷰")])
        owner = self.owners()["agent-a1"]
        self.assertRegex(owner.pop("created"), r"\A\d{4}-\d\d-\d\dT\d\d:\d\d:\d\dZ\Z")
        self.assertEqual(owner, {"session": SID, "epic": "rm/A1", "purpose": "qg 리뷰", "pid": "4242", "tmp": tmp})


    def only_registered(self, cells, notes=0):
        """등록만 되고 워크트리로는 아무것도 적히지 않는다. notes 는 표준 오류에 나오는 안내의 줄 수다."""
        before = (self.resources(), self.owners(), self.agents())
        out, err = self.register(cells)
        self.assertEqual((out, len(err.splitlines())), ("적었다 — 살아 있는 agent: %s\n" % cells, notes), err)
        self.assertEqual((self.resources(), self.owners(), self.agents()),
                         before[:2] + (before[2] + [tuple(cells.split(" · "))],))

    def test_add_agent_without_worktree_registers_as_given(self):   # AC3
        self.wt(self.HOME + "/agent-b2")
        self.only_registered("a1 · A1 · qg 리뷰 · agent 격리 worktree · t")
        self.only_registered("b · A1 · 구현 · - · t")   # 번호의 앞부분만 같다

    def test_add_session_worker_records_epic_worktree(self):   # AC24
        wt = self.wt("../에픽 자리", "-b", "feature/a1").resolve()
        self.register("impl-a1 · A1 · 구현 · %s · t" % wt)
        self.assertEqual(self.agents(), [("impl-a1", "A1", "구현", str(wt), "t")])
        self.assertEqual(self.resources(), [("worktree", str(wt), "A1", "구현")])
        (name, owner), = self.owners().items()
        self.assertEqual(Path(sh(wt, "rev-parse", "--absolute-git-dir").strip()).name, name)
        self.assertEqual((owner["epic"], owner["purpose"], owner["pid"], "tmp" in owner), ("rm/A1", "구현", "4242", False))

    def test_add_main_or_plain_folder_only_registers(self):   # AC24
        wt = self.wt("../wt", "-b", "feature/a1").resolve()
        (wt / "sub").mkdir()
        (self.t / "plain").mkdir()
        (self.w / self.HOME / "agent-d4").mkdir(parents=True)   # 이름만 agent 워크트리인 폴더
        gone = self.wt("../gone").resolve()
        sh(self.w, "worktree", "remove", str(gone))
        stale = self.wt("../stale").resolve()
        shutil.rmtree(str(stale))   # 등록은 남았고 폴더가 없다
        self.addCleanup(os.chdir, os.getcwd())
        os.chdir(str(self.w))   # 상대경로가 진짜 워크트리에 닿는 자리다
        for i, cell in enumerate((self.w, self.t / "plain", wt / "sub", self.t / "nope", gone, stale, "../wt", "wt")):
            with self.subTest(cell=str(cell)):
                self.only_registered("s%d · A1 · 구현 · %s · t" % (i, cell))
        self.only_registered("d4 · A1 · 구현 · - · t")

    def test_add_remote_cell_only_registers(self):   # AC24
        wt = self.wt("../wt", "-b", "feature/a1").resolve()
        self.only_registered("far-a · A1 · 구현 · srv:/x/y · t", notes=1)
        self.only_registered("far-b · A1 · 구현 · srv:%s · t" % wt, notes=1)   # 이 기계에 같은 글자의 워크트리가 있다

    def test_add_number_wins_over_the_cell(self):
        by_number, by_cell = self.wt(self.HOME + "/agent-a1"), self.wt("../other").resolve()
        self.register("agent-a1 · A1 · 구현 · %s · t" % by_cell)   # 이름이 이미 agent- 로 시작한다
        self.assertEqual([r[1] for r in self.resources()], [str(by_number)])
        self.assertEqual(list(self.owners()), ["agent-a1"])
        self.assertEqual(self.agents()[0][3], str(by_number))

    def test_add_number_that_is_not_a_plain_name_points_nowhere(self):
        other, home = self.wt("other"), self.w / self.HOME
        home.mkdir(parents=True)
        self.only_registered("agent-x/../../../other · A1 · 구현 · - · t")
        (home / "agent-x").mkdir()
        self.only_registered("agent-x/../../../other · A2 · 구현 · - · t")
        (home / "agent-c3").symlink_to(other)   # 그 번호의 워크트리가 아니라 다른 워크트리를 가리키는 링크
        self.only_registered("c3 · A1 · 구현 · - · t")

    def test_add_finds_the_folder_under_another_spelling(self):   # 표기가 달라도 같은 폴더면 git 이 등록한 표기로 적는다
        wt = self.wt("../" + unicodedata.normalize("NFC", "가나 Wt")).resolve()
        listed = [i["listed"] for i in L.worktrees(self.w)][1]
        for n, cell in enumerate((unicodedata.normalize("NFD", listed), listed.replace("Wt", "wT"), listed + "/")):
            if not os.path.isdir(cell):
                continue   # 표기를 가리는 파일 시스템이면 다른 폴더다
            with self.subTest(cell=cell):
                self.register("s%d · A1 · 구현 · %s · t" % (n, cell))
                self.assertEqual(self.agents()[-1][3], listed)
                self.assertEqual([r[1] for r in self.resources()], [listed])
                (owner,) = self.owners().values()
                self.assertEqual(owner["epic"], "rm/A1")
        self.assertTrue(self.agents())

    def test_add_twice_keeps_one_resource_row(self):
        wt = self.wt(self.HOME + "/agent-a1")
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                 "--cells", "worktree · %s/ · A1 · 리더가 적은 줄 · t" % wt)
        for work in ("qg 리뷰", "구현"):
            self.register("a1 · A1 · %s · - · t" % work)
        self.assertEqual([(p, why) for _k, p, _e, why in self.resources()], [("%s/" % wt, "리더가 적은 줄")])


    AGAIN = "a1 · A1 · 구현 · - · t"

    def test_add_again_keeps_matching_record(self):   # AC24
        wt = self.wt(self.HOME + "/agent-a1")
        for purpose in ("구현", "에픽"):
            with self.subTest(purpose=purpose):
                before = self.own(wt, epic="rm/A1", purpose=purpose, session="s-old", pid="4242", tmp="/t/a")
                for extra in ((), ("--tmp", "/t/a")):
                    self.assertEqual(self.register(self.AGAIN, *extra)[1], "")
                self.assertEqual(self.owners(), {"agent-a1": before})

    def test_add_again_updates_only_pid(self):   # AC24 — 담당자를 이어 부르기 전에 등록을 다시 부른다
        self.wt(self.HOME + "/agent-a1")
        self.env(CLAUDE_PID=self.dead, CLAUDE_CODE_SESSION_ID="s-first")
        self.register(self.AGAIN, "--tmp", "/t/a")
        sh(self.w, "config", "devbrew.worktree.agent-a1.created", "2100-01-01T00:00:00Z")   # 다시 적으면 바뀐다
        before = self.owners()["agent-a1"]
        self.assertEqual(before["pid"], self.dead)
        self.env(CLAUDE_PID="4242", CLAUDE_CODE_SESSION_ID="s-second")
        self.assertEqual(self.register(self.AGAIN + "2")[1], "")
        self.assertEqual(self.owners(), {"agent-a1": dict(before, pid="4242")})
        self.assertEqual([a[:3] + a[4:] for a in self.agents()], [("a1", "A1", "구현", "t2")])
        self.assertEqual(len(self.resources()), 1)

    def test_add_with_unknown_pid_does_not_leave_the_old_one(self):   # 끝난 번호가 남으면 일하는 자리가 끝난 것으로 읽힌다
        wt = self.wt(self.HOME + "/agent-a1")
        for value in (None, "", "12x", "-1", "٣"):
            with self.subTest(pid=value):
                before = self.own(wt, epic="rm/A1", purpose="구현", pid=self.dead)
                self.env(CLAUDE_PID=value)
                self.register(self.AGAIN)
                self.assertEqual(self.owners(), {"agent-a1": dict(before, pid="")})
                sh(self.w, "config", "--remove-section", "devbrew.worktree.agent-a1")
                self.register(self.AGAIN)
                self.assertNotIn("pid", self.owners()["agent-a1"])

    def test_add_again_fills_only_an_empty_tmp(self):
        wt = self.wt(self.HOME + "/agent-a1")
        before = self.own(wt, epic="rm/A1", purpose="구현", pid="4242")
        self.assertEqual(self.register(self.AGAIN, "--tmp", "/t/a")[1], "")
        self.assertEqual(self.owners(), {"agent-a1": dict(before, tmp="/t/a")})
        _out, err = self.register(self.AGAIN, "--tmp", "/t/b")
        self.assertEqual(self.owners(), {"agent-a1": dict(before, tmp="/t/a")})
        self.assertEqual(len(err.splitlines()), 1, err)   # 받은 폴더를 적지 않은 것은 말한다
        self.assertIn("/t/a", err)

    def test_add_new_work_on_same_agent_rewrites_purpose(self):
        wt = self.wt(self.HOME + "/agent-a1", "-b", "worktree-agent-a1")
        self.env(CLAUDE_PID=self.dead)
        self.register("a1 · A1 · qg 리뷰 · - · t", "--tmp", "/t/a")
        self.assertIn("지울 것 — %s\n" % wt, self.sweep())   # 양성 대조 — 끝난 qg 담당자의 것으로 읽힌다
        self.register("a1 · A1 · 구현 · - · t")
        owner = self.owners()["agent-a1"]
        self.assertEqual((owner["purpose"], owner["tmp"], owner["pid"]), ("구현", "/t/a", self.dead))
        self.assertNotIn("지울 것", self.sweep())
        self.register("a1 · A2 · 구현 · - · t", "--tmp", "/t/b")   # 에픽이 다르면 맞지 않는 기록이다
        owner = self.owners()["agent-a1"]
        self.assertEqual((owner["epic"], owner["tmp"]), ("rm/A2", "/t/b"))

    def test_add_over_a_record_of_an_earlier_worktree(self):   # 관리 이름이 다시 쓰였다 — 옛 주인의 폴더를 물려받지 않는다
        wt = self.wt(self.HOME + "/agent-a1")
        self.own(wt, epic="rm/A1", purpose="구현", pid="4242", tmp="/t/old", created="2000-01-01T00:00:00Z")
        self.register(self.AGAIN)
        owner = self.owners()["agent-a1"]
        self.assertNotIn("tmp", owner)
        self.assertGreater(owner["created"], "2001")

    def test_add_leaves_a_record_it_cannot_judge(self):
        wt = self.wt(self.HOME + "/agent-a1")
        for created in ("어제", None):
            with self.subTest(created=created):
                sh(self.w, "config", "devbrew.worktree.agent-a1.epic", "rm/A1")
                sh(self.w, "config", "--remove-section", "devbrew.worktree.agent-a1")
                before = self.own(wt, epic="rm/A1", purpose="구현", pid=self.dead, created=created)
                _out, err = self.register(self.AGAIN, "--tmp", "/t/a")
                self.assertEqual(self.owners(), {"agent-a1": before})
                self.assertEqual(len(err.splitlines()), 1, err)
        self.assertEqual(len(self.resources()), 1)

    def test_review_of_another_agents_seat_keeps_its_record(self):   # 구현 담당자의 자리와 폴더가 끝난 qg 의 것으로 읽힌다
        wt = self.wt(self.HOME + "/agent-a1", "-b", "worktree-agent-a1")
        tmp = self.pair("agent-a1")
        (wt / "f.txt").write_text("x", encoding="utf-8")
        sh(wt, "add", "f.txt")
        sh(wt, "commit", "-q", "-m", "일")
        sh(self.w, "merge", "-q", "worktree-agent-a1")
        self.env(CLAUDE_PID=self.dead)
        self.register("a1 · A1 · 구현 · - · t", "--tmp", tmp)
        before = self.owners()
        self.assertNotIn("지울 것", self.sweep())
        for epic in ("A1", "A2"):
            with self.subTest(epic=epic):
                _out, err = self.register("b2 · %s · qg 리뷰 · %s · t" % (epic, wt), "--tmp", "/t/b")
                self.assertNotIn("지울 것", self.sweep())
                self.assertEqual(self.owners(), before)
                self.assertEqual(len(err.splitlines()), 1, err)
                self.assertIn(str(wt), err)
                self.assertIn("구현", err)
                self.assertIn("/t/b", err)   # 받은 폴더를 적지 않은 것도 같은 줄이 말한다
        self.assertEqual([r[1] for r in self.resources() if r[0] == "worktree"], [str(wt)])

    def test_review_of_another_agents_seat_leaves_any_other_record(self):
        for n, (fields, shown) in enumerate((
                (dict(purpose="에픽", epic="rm/A1"), "에픽"),   # 자기 자리라면 맞는 기록이다
                (dict(purpose="", epic="rm/A1"), "없음"),
                (dict(purpose=None, epic="rm/A1"), "없음"),
                (dict(purpose="구현", epic="rm/A1", created="어제"), "구현"),
                (dict(purpose="qg-base"), "qg-base"))):
            with self.subTest(fields=fields):
                wt = self.wt("%s/agent-c%d" % (self.HOME, n))
                self.own(wt, pid=self.dead, **fields)
                before = self.owners()
                _out, err = self.register("b2 · A1 · qg 리뷰 · %s · t" % wt, "--tmp", "/t/b")
                self.assertEqual(self.owners(), before)
                self.assertEqual(len(err.splitlines()), 1, err)
                self.assertIn(str(wt), err)
                self.assertIn(shown, err)
                self.assertIn(("worktree", str(wt), "A1", "qg 리뷰"), self.resources())   # 자원 줄은 적는다

    def test_review_of_another_agents_seat_with_unread_records(self):   # 있는 기록을 읽을 수 없다
        wt = self.wt(self.HOME + "/agent-a1")
        self.own(wt, epic="rm/A1", purpose="구현", pid=self.dead)
        before = self.owners()
        with self.broken_git("true", "bad config", reads=True):
            _out, err = self.register("b2 · A1 · qg 리뷰 · %s · t" % wt, "--tmp", "/t/b")
        self.assertEqual(self.owners(), before)
        self.assertEqual(len(err.splitlines()), 1, err)
        self.assertIn(str(wt), err)
        self.assertIn("/t/b", err)
        self.assertIn("bad config", err)   # 까닭까지 — 정말 읽지 못한 길이다
        self.assertEqual(len(self.resources()), 1)

    def test_own_seat_with_unread_records_says_the_folder_is_not_recorded(self):
        wt = self.wt(self.HOME + "/agent-a1")
        before = self.own(wt, epic="rm/A1", purpose="구현", pid=self.dead)
        with self.broken_git("true", "bad config", reads=True):
            _out, err = self.register(self.AGAIN, "--tmp", "/t/a")
        self.assertEqual(self.owners(), {"agent-a1": before})
        self.assertEqual(len(err.splitlines()), 1, err)
        self.assertIn("받은 임시 폴더도 적지 않았다: /t/a", err)

    def test_review_is_recorded_where_no_other_work_is(self):
        """기록이 없는 자리 · 지난 워크트리의 기록 · qg 리뷰의 기록 · agent 폴더가 아닌 자리 · 자기 자리에는 전처럼 적는다."""
        old = dict(purpose="구현", epic="rm/A1", pid="7")
        for rel, fields, name in (("agent-d1", None, "b2"), ("agent-d2", dict(old, created="2000-01-01T00:00:00Z"), "b2"),
                                  ("agent-d3", dict(old, purpose="qg 리뷰", epic="rm/A2"), "b2"), ("epic-a1", old, "b2"),
                                  ("agent-d4", old, "d4"), ("agent-d5", old, "agent-d5"),
                                  ("../../far/agent-d6", old, "d6")):   # 번호가 같은 자기 자리를 칸으로 찾는다
            with self.subTest(rel=rel, name=name):
                wt = self.wt("%s/%s" % (self.HOME, rel)).resolve()
                if fields:
                    self.own(wt, **fields)
                _out, err = self.register("%s · A1 · qg 리뷰 · %s · t" % (name, wt))
                self.assertEqual(err, "")
                owner = self.owners()[wt.name]
                self.assertEqual((owner["epic"], owner["purpose"], owner["pid"]), ("rm/A1", "qg 리뷰", "4242"))

    def test_other_work_replaces_a_review_of_another_agents_seat(self):   # 이쪽은 지우기 어렵게만 한다
        wt = self.wt(self.HOME + "/agent-a1")
        self.own(wt, epic="rm/A1", purpose="qg 리뷰", pid=self.dead)
        self.assertEqual(self.register("b2 · A1 · 구현 · %s · t" % wt)[1], "")
        owner = self.owners()["agent-a1"]
        self.assertEqual((owner["purpose"], owner["pid"]), ("구현", "4242"))
        self.register("b3 · A1 · 계획 · %s · t" % wt)   # 다른 일끼리도 전처럼 다시 쓴다
        self.assertEqual(self.owners()["agent-a1"]["purpose"], "계획")

    def test_review_does_not_inherit_the_folder_of_other_work(self):   # 이으면 거두기가 구현 담당자의 폴더를 지운다
        self.env(CLAUDE_PID=self.dead)
        for n, (impl, purpose) in enumerate((("impl-a1", "구현"), ("impl-a1", "에픽"), ("impl-a1", ""), ("impl-a1", None))):
            for given in ("새 폴더", "같은 폴더", None):   # 앞의 것은 양성 대조 — 등록과 함께 받은 새 폴더는 qg 의 것으로 읽힌다
                with self.subTest(purpose=purpose, given=given):
                    name = "epic-%d%d" % (n, len(given or ""))
                    wt, tmp = self.wt("%s/%s" % (self.HOME, name)), self.pair(name)
                    if purpose == "구현":
                        self.register("%s · A1 · 구현 · %s · t" % (impl, wt), "--tmp", tmp)
                    else:
                        self.own(wt, epic="rm/A9", purpose=purpose, pid=self.dead, tmp=tmp)
                    new = self.pair(name + "-qg") if given == "새 폴더" else None
                    _out, err = self.register("ab12 · A1 · qg 리뷰 · %s · t" % wt, *(("--tmp", new or tmp) if given else ()))
                    owner = self.owners()[name]
                    sh(self.w, "worktree", "remove", str(wt))
                    got = self.sweep()
                    self.assertNotIn("지울 것 — 임시 폴더 %s\n" % tmp, got)
                    if new:
                        self.assertIn("지울 것 — 임시 폴더 %s\n" % new, got)
                    self.assertEqual((owner["purpose"], owner.get("tmp")), ("qg 리뷰", new))
                    self.assertEqual((len(err.splitlines()), tmp in err), (1, True), err)

    def test_review_does_not_inherit_the_folder_of_a_search(self):   # 남기는 일이 아니어도 qg 리뷰로 바꿀 때는 잇지 않는다
        wt, tmp = self.wt(self.HOME + "/agent-a1"), self.pair("agent-a1")
        self.env(CLAUDE_PID=self.dead)
        self.register("a1 · A1 · 조사 · - · t", "--tmp", tmp)
        self.register("a1 · A2 · 조사 · - · t")
        self.assertEqual(self.owners()["agent-a1"]["tmp"], tmp)   # 대조 — 조사끼리는 잇는다
        _out, err = self.register("a1 · A1 · qg 리뷰 · - · t")
        self.assertNotIn("tmp", self.owners()["agent-a1"])
        self.assertEqual((len(err.splitlines()), tmp in err), (1, True), err)

    def test_review_in_its_own_seat_does_not_take_the_old_folder(self):
        wt, tmp = self.wt(self.HOME + "/agent-a1", "-b", "worktree-agent-a1"), self.pair("agent-a1")
        self.env(CLAUDE_PID=self.dead)
        self.register("a1 · A1 · 구현 · - · t", "--tmp", tmp)
        self.assertNotIn("지울 것", self.sweep())
        _out, err = self.register("a1 · A1 · qg 리뷰 · - · t")
        got = self.sweep()
        self.assertIn("지울 것 — %s\n" % wt, got)   # 워크트리는 끝난 qg 담당자의 것이다
        self.assertNotIn(tmp, got)
        self.assertEqual((len(err.splitlines()), tmp in err), (1, True), err)
        self.register("a1 · A1 · 구현 · - · t")
        new = self.pair("agent-a1-qg")
        _out, err = self.register("a1 · A2 · qg 리뷰 · - · t", "--tmp", new)   # 받은 것은 받은 대로 적는다
        self.assertEqual((self.owners()["agent-a1"]["tmp"], err), (new, ""))
        self.assertIn(new, self.sweep())
        self.own(wt, epic="rm/A1", purpose="구현")
        _out, err = self.register("a1 · A3 · qg 리뷰 · - · t", "--tmp", "/t/b")   # 있던 폴더가 기록에서 빠진 것은 말한다
        self.assertEqual((self.owners()["agent-a1"]["tmp"], len(err.splitlines()), new in err), ("/t/b", 1, True), err)

    def test_folder_of_a_review_is_carried_on(self):
        wt = self.wt(self.HOME + "/agent-a1")
        self.own(wt, epic="rm/A1", purpose="qg 리뷰", pid="7", tmp="/t/a")
        for cells in ("a1 · A2 · qg 리뷰 · - · t", "a1 · A2 · 구현 · - · t", "a1 · A2 · 계획 · - · t"):
            with self.subTest(cells=cells):
                self.assertEqual(self.register(cells)[1], "")
                owner = self.owners()["agent-a1"]
                self.assertEqual((owner["epic"], owner["purpose"], owner["tmp"]), ("rm/A2", cells.split(" · ")[2], "/t/a"))

    def test_failed_review_registration_names_the_folder(self):   # 기록이 지워진 채 끝나면 폴더를 가리키는 것이 이 줄뿐이다
        wt = self.wt(self.HOME + "/agent-a1")
        self.own(wt, epic="rm/A1", purpose="구현", pid="7", tmp="/t/a")
        with self.broken_git('[ "$n" -ge 2 ]', "could not write config file"):
            _out, err = self.register("a1 · A1 · qg 리뷰 · - · t")
        self.assertEqual((len(err.splitlines()), "/t/a" in err), (1, True), err)

    def test_epic_record_written_with_the_roadmap_path_matches(self):
        """문서의 `own` 명령은 에픽을 `<로드맵>/<에픽>` 으로 적고 리더는 로드맵의 경로를 넣는다."""
        other = self.wt("../copy").resolve()
        forms = ("rm/A1", RM + "/A1", "./%s/A1" % RM, "%s/%s/A1" % (self.w, RM), "%s/%s/A1" % (other, RM))
        for i, form in enumerate(forms):
            for j, work in enumerate(("구현", "qg 리뷰")):
                with self.subTest(form=form, work=work):
                    wt = self.wt("%s/epic-%d%d" % (self.HOME, i, j))
                    p = subprocess.run([sys.executable, str(SCRIPTS / "workspace.py"), "own", "--worktree", str(wt), "--epic",
                                        form, "--purpose", "에픽"], capture_output=True, encoding="utf-8",
                                       env=dict(os.environ, CLAUDE_PID=self.dead, CLAUDE_CODE_SESSION_ID="s-old"))
                    self.assertEqual(p.returncode, 0, p.stderr)
                    sh(self.w, "config", "devbrew.worktree.%s.created" % wt.name, "2100-01-01T00:00:00Z")   # 다시 적으면 바뀐다
                    before = self.owners()[wt.name]
                    self.assertEqual((before["epic"], before["pid"]), (form, self.dead))
                    _out, err = self.register("s%d%d · A1 · %s · %s · t" % (i, j, work, wt), "--tmp", "/t/a")
                    self.assertEqual(err, "")
                    self.assertEqual(self.owners()[wt.name], dict(before, pid="4242", tmp="/t/a"))

    def test_epic_record_of_another_roadmap_does_not_match(self):
        wt = self.wt(self.HOME + "/epic-a1")
        for form in ("old/rm/roadmap.md/A1", "/else/%s/A1" % RM, "%s/old/%s/A1" % (self.w, RM), "plan/rm/old.md/A1", RM + "/A2",
                     RM + "/xA1", "plan/rm/A1", "rm", ""):
            with self.subTest(form=form):
                self.own(wt, epic=form, purpose="에픽", pid="7")
                self.register("s1 · A1 · 구현 · %s · t" % wt)
                owner = self.owners()["epic-a1"]
                self.assertEqual((owner["epic"], owner["purpose"], owner["pid"]), ("rm/A1", "구현", "4242"))

    def test_epic_paths_in_decomposed_korean_match(self):
        road = "plan/가나/roadmap.md"
        rc, out = self.cli("claim", "--roadmap", road, "--session", SID)
        self.assertEqual(rc, 0, out)
        wt = self.wt(self.HOME + "/epic-a1")
        before = self.own(wt, epic=road + "/A1", purpose="에픽", pid="7")
        for form in (unicodedata.normalize("NFD", road), "%s/%s" % (self.w, road)):
            with self.subTest(form=form):
                L.record_worktree(self.w, form, SID, dict(zip(cs.COLUMNS["살아 있는 agent"], ("s1", "A1", "구현", "-", "t"))), wt, None)
                self.assertEqual(self.owners()["epic-a1"], dict(before, pid="4242"))

    def test_add_again_without_a_path_uses_the_replaced_row(self):   # 이어 부른 담당자의 끝난 번호가 남으면 거두기가 고른다
        wt = self.wt(self.HOME + "/agent-ab12", "-b", "worktree-agent-ab12")
        self.env(CLAUDE_PID=self.dead)
        self.register("qg-a1 · A1 · qg 리뷰 · %s · t" % wt)
        self.assertIn("지울 것 — %s\n" % wt, self.sweep())
        self.env(CLAUDE_PID=str(os.getpid()))
        _out, err = self.register("qg-a1 · A1 · qg 리뷰 · agent 격리 worktree · t2")
        self.assertEqual((len(err.splitlines()), str(wt) in err), (1, True), err)   # 이름을 다시 쓴 새 담당자면 리더가 알아챈다
        self.assertNotIn("지울 것", self.sweep())
        self.assertEqual(self.agents(), [("qg-a1", "A1", "qg 리뷰", str(wt), "t2")])
        self.assertEqual(self.owners()["agent-ab12"]["pid"], str(os.getpid()))
        self.assertEqual(len(self.resources()), 1)
        new = self.wt("../new").resolve()
        self.register("qg-a1 · A1 · qg 리뷰 · %s · t3" % new)   # 새 칸이 워크트리를 대면 그것이다
        self.assertEqual([a[3] for a in self.agents()], [str(new)])

    def test_add_again_when_the_replaced_path_is_gone(self):
        wt = self.wt("../gone").resolve()
        cells = "s1 · A1 · 구현 · %s · t"
        self.register(cells % wt)
        sh(self.w, "worktree", "remove", str(wt))
        before = self.owners()
        _out, err = self.register(cells % "-", "--tmp", "/t/a")
        self.assertEqual((len(err.splitlines()), str(wt) in err, "/t/a" in err), (1, True, True), err)
        self.assertEqual((self.owners(), self.agents()[0][3]), (before, "-"))
        self.assertEqual(self.register(cells % "-")[1], "")   # 바꾼 줄에 경로가 없다
        self.register(cells % wt)
        self.assertEqual(self.register(cells % wt)[1], "")   # 새 칸이 스스로 자리를 댄다

    def test_add_again_elsewhere_leaves_the_old_seat(self):   # 담당자가 옮겼다 — 떠난 자리에 새 폴더의 짝을 적지 않는다
        plain = self.t / "plain"
        plain.mkdir()
        self.env(CLAUDE_PID=self.dead)
        for n, cell in enumerate((None, plain, self.w, "srv:/x/y")):   # 맨 앞은 양성 대조 — 그 자리에 다시 등록하면 짝이 적힌다
            with self.subTest(cell=cell):
                name = "agent-ab%d" % n
                wt, tmp = self.wt("%s/%s" % (self.HOME, name), "-b", "worktree-" + name), self.pair(name)
                self.register("qg-%d · A1 · qg 리뷰 · %s · t" % (n, wt))
                owners, resources = self.owners(), self.resources()
                _out, err = self.register("qg-%d · A1 · qg 리뷰 · %s · t2" % (n, cell or wt), "--tmp", tmp)
                got = self.sweep()
                if cell is None:
                    self.assertIn("지울 것 — 임시 폴더 %s\n" % tmp, got)
                    continue
                self.assertNotIn(tmp, got)
                self.assertEqual((len(err.splitlines()), tmp in err), (1, True), err)
                self.assertEqual((self.owners(), self.resources()), (owners, resources))
                self.assertEqual(self.agents()[-1][3], str(cell))

    def test_add_again_elsewhere_in_another_form(self):   # 물결표 · 상대경로도 자리를 댄 것이다
        self.env(CLAUDE_PID=self.dead)
        for n, cell in enumerate(("-", "~/plain", "~", "../plain", "docs/x")):   # 맨 앞은 양성 대조 — 자리를 대지 않으면 앞 줄의 자리다
            with self.subTest(cell=cell):
                name = "agent-ac%d" % n
                wt, tmp = self.wt("%s/%s" % (self.HOME, name), "-b", "worktree-" + name), self.pair(name)
                self.register("qg-%d · A1 · qg 리뷰 · %s · t" % (n, wt))
                before = self.owners()
                self.register("qg-%d · A1 · qg 리뷰 · %s · t2" % (n, cell), "--tmp", tmp)
                (self.assertIn if cell == "-" else self.assertNotIn)("지울 것 — 임시 폴더 %s\n" % tmp, self.sweep())
                if cell != "-":
                    self.assertEqual((self.owners(), self.agents()[-1][3]), (before, cell))

    def test_add_again_inside_the_same_worktree_refreshes_it(self):   # 같은 워크트리의 하위 폴더 — 담당자는 떠나지 않았다
        for n, sub in enumerate(("plan", "아직 없는 폴더/b", "~")):
            with self.subTest(sub=sub):
                name = "agent-ad%d" % n
                wt = self.wt("%s/%s" % (self.HOME, name), "-b", "worktree-" + name)
                cell = str(wt / sub)
                if sub == "~":
                    cell = "~/%s/plan" % name
                elif sub == "plan":
                    cell = os.path.join(os.path.realpath(str(self.t)).replace("/private/", "/", 1), os.path.relpath(cell, str(self.t.resolve())))
                self.env(CLAUDE_PID=self.dead, HOME=str(wt.parent))
                self.register("qg-%d · A1 · qg 리뷰 · %s · t" % (n, wt))
                self.assertIn("지울 것 — %s\n" % wt, self.sweep())
                self.env(CLAUDE_PID=str(os.getpid()), HOME=str(wt.parent))
                self.assertEqual(self.register("qg-%d · A1 · qg 리뷰 · %s · t2" % (n, cell))[1], "")
                self.assertNotIn("지울 것 — %s\n" % wt, self.sweep())
                self.assertEqual(self.agents()[-1][3:], (str(wt), "t2"))

    def test_add_again_elsewhere_leaves_the_next_workers_record(self):
        self.env(CLAUDE_PID=self.dead)
        for n, taken in enumerate((False, True)):   # 앞의 것은 양성 대조 — 떠난 qg 의 기록만 남았으면 거둔다
            with self.subTest(taken=taken):
                name = "epic-a%d" % n
                wt, tmp = self.wt("%s/%s" % (self.HOME, name)), self.pair(name)
                self.register("q%d · A1 · qg 리뷰 · %s · t" % (n, wt))
                if taken:
                    self.register("impl · A1 · 구현 · %s · t" % wt, "--tmp", tmp)
                before = self.owners()
                _out, err = self.register("q%d · A1 · qg 리뷰 · srv:/x/y · t2" % n)
                after = self.owners()
                sh(self.w, "worktree", "remove", str(wt))
                (self.assertNotIn if taken else self.assertIn)("뺄 기록 — %s\n" % name, self.sweep())
                self.assertEqual((after, err), (before, ""))

    def test_add_again_without_a_path_after_a_place_that_was_no_worktree(self):   # 새로 고칠 주인 기록이 처음부터 없다
        plain = self.t / "plain"
        plain.mkdir()
        for n, cell in enumerate((plain, self.w, self.t / "nope")):
            for again in (cell, "-"):
                with self.subTest(cell=str(cell), again=str(again)):
                    self.register("s%d · A1 · 구현 · %s · t" % (n, cell))
                    self.assertEqual(self.register("s%d · A1 · 구현 · %s · t2" % (n, again))[1], "")
        self.assertEqual((self.resources(), self.owners()), ([], {}))

    def test_add_same_agent_with_other_work_keeps_both_rows(self):
        for cells in ("a1 · A1 · 계획 · - · t", "a1 · A1 · 구현 · - · t", "a1 · A2 · 구현 · - · t", "a2 · A1 · 구현 · - · t"):
            self.register(cells)
        self.assertEqual(len(self.agents()), 4)

    def test_add_survives_record_failure(self):
        wt = self.wt(self.HOME + "/agent-a1")
        lock = self.w / ".git" / "config.lock"   # 다른 프로세스가 쥔 채 끝났다
        lock.write_text("", encoding="utf-8")
        out, err = self.register(self.AGAIN, "--tmp", "/t/a")
        self.assertEqual((out.count("\n"), len(err.splitlines())), (1, 1), out + err)
        self.assertIn("config", err)
        self.assertTrue(lock.exists())
        self.assertEqual(self.agents(), [("a1", "A1", "구현", str(wt), "t")])
        self.assertEqual((len(self.resources()), self.owners()), (1, {}))

    def broken_git(self, when, message, reads=False):
        """PATH 맨 앞의 git — 설정 쓰기 가운데 when(셸 조건)에 드는 것만 message 를 내며 실패하고 나머지는 진짜 git 이다.
        `$n` 은 몇 번째 설정 쓰기인지, `$key` 는 쓰는 키(절을 지우는 것이면 `--remove-section`)다. reads 면 쓰기가 아니라 주인 기록 읽기가 그 대상이다."""
        box = self.t / "fake-git"
        shutil.rmtree(str(box), True)
        box.mkdir()
        fake = box / "git"
        fake.write_text("""#!/bin/bash
key=
if %s; then case "$*" in *"--get-regexp ^devbrew"*) key=read;; esac
elif [ "${1-}" = -C ] && [ "${3-}" = config ]; then key="${5-}"; fi
if [ -n "$key" ]; then
  echo x >> "%s/count"
  n=$(wc -l < "%s/count" | tr -d ' ')
  if %s; then echo "error: %s" >&2; exit 255; fi
fi
exec "%s" "$@"
""" % ("true" if reads else "false", box, box, when, message, shutil.which("git")), encoding="utf-8")
        fake.chmod(0o755)
        return mock.patch.dict(os.environ, {"PATH": "%s:%s" % (box, os.environ["PATH"])})

    def test_add_with_no_number_fixed_adds_no_tmp(self):   # 끝난 번호가 남은 기록에 지울 폴더를 더하지 않는다
        wt = self.wt(self.HOME + "/agent-a1")
        before = self.own(wt, epic="rm/A1", purpose="구현", pid=self.dead)
        with self.broken_git('[[ "$key" = *.pid ]]', "could not write config file"):
            _out, err = self.register(self.AGAIN, "--tmp", "/t/a")
        self.assertEqual(len(err.splitlines()), 1, err)
        self.assertIn(self.dead, err)   # 끝난 번호가 그대로라는 사실을 말한다
        self.assertIn("받은 임시 폴더도 적지 않았다: /t/a", err)
        self.assertEqual(self.owners(), {"agent-a1": before})

    def test_folder_already_recorded_is_not_called_unrecorded(self):
        wt = self.wt(self.HOME + "/agent-a1")
        before = self.own(wt, epic="rm/A1", purpose="구현", pid=self.dead, tmp="/t/a")
        with self.broken_git('[[ "$key" = *.pid ]]', "could not write config file"):
            _out, err = self.register(self.AGAIN, "--tmp", "/t/a")
        self.assertIn(self.dead, err)
        self.assertNotIn("적지 않았다", err)
        self.assertEqual(self.owners(), {"agent-a1": before})

    def test_rewriting_never_reads_as_a_finished_review(self):   # 쓰는 도중 어디서 끊겨도
        wt = self.wt(self.HOME + "/agent-a1", "-b", "worktree-agent-a1")
        self.env(CLAUDE_PID=self.dead, CLAUDE_CODE_SESSION_ID=SID)
        for n in range(1, 8):   # 절 지우기 하나와 칸 여섯 가운데 n 번째부터 쓰기가 모두 실패한다 — 되돌리기도
            with self.subTest(n=n):
                self.register("a1 · A1 · qg 리뷰 · - · t", "--tmp", "/t/a")
                before = self.owners()["agent-a1"]
                self.assertIn("지울 것 — %s\n" % wt, self.sweep())
                with self.broken_git('[ "$n" -ge %d ]' % n, "could not write config file"):
                    _out, err = self.register("a1 · A1 · 구현 · - · t")
                self.assertEqual(len(err.splitlines()), 1, err)
                if n == 1:   # 아무것도 쓰지 못했다 — 옛 기록이 그대로이고 그 사실을 말한다
                    self.assertEqual(self.owners()["agent-a1"], before)
                    self.assertIn("qg 리뷰", err)
                else:
                    self.assertNotIn("지울 것 — %s\n" % wt, self.sweep())
                    self.assertNotEqual(self.owners().get("agent-a1", {}).get("purpose"), "qg 리뷰")
                sh(self.w, "config", "devbrew.worktree.agent-a1.epic", "x")
                sh(self.w, "config", "--remove-section", "devbrew.worktree.agent-a1")

    def test_add_survives_a_lookup_that_fails(self):   # 폴더를 볼 수 없으면 워크트리인지 모른다
        home, far = self.w / self.HOME, self.t / "far"
        self.wt(self.HOME + "/agent-a1")
        self.wt("../far/wt")
        for folder, cells in ((home, "a1 · A1 · 구현 · - · t"), (far, "s1 · A1 · 구현 · %s · t" % (far.resolve() / "wt"))):
            with self.subTest(cells=cells):
                os.chmod(str(folder), 0)
                try:
                    out, err = self.register(cells)
                finally:
                    os.chmod(str(folder), 0o755)
                self.assertEqual((out.count("\n"), len(err.splitlines())), (1, 1), out + err)
                self.assertEqual(self.agents()[-1], tuple(cells.split(" · ")))
        self.assertEqual((self.resources(), self.owners()), ([], {}))

    def test_add_path_the_ledger_cannot_hold(self):   # 구분자가 든 경로는 칸에 넣을 수 없다 — 주인 기록은 남는다
        self.w = self.w.rename(self.w.with_name("w · x"))
        self.wt(self.HOME + "/agent-a1")
        _out, err = self.register(self.AGAIN)
        self.assertEqual(len(err.splitlines()), 1, err)
        self.assertEqual((self.agents(), self.resources()), ([("a1", "A1", "구현", "-", "t")], []))
        self.assertEqual(self.owners()["agent-a1"]["purpose"], "구현")

    def test_add_folder_that_is_another_worktree_inside(self):   # 등록된 자리에 다른 워크트리의 사본이 놓였다
        wt, other = self.wt(self.HOME + "/agent-a1"), self.wt("../other").resolve()
        shutil.rmtree(str(wt))
        shutil.copytree(str(other), str(wt))
        _out, err = self.register(self.AGAIN)
        self.assertEqual(len(err.splitlines()), 1, err)
        self.assertEqual((self.owners(), self.resources(), self.agents()[0][3]), ({}, [], "-"))

    def test_tmp_must_be_absolute_and_only_for_agents(self):
        self.wt(self.HOME + "/agent-a1")
        path = L.mpath(self.w, RM)
        before = path.read_bytes()
        for tmp in ("", "t/a", "~/a", "srv:/t/a"):
            self.register(self.AGAIN, "--tmp", tmp, rc=2)
        for section, cells in (("자원", "tmp · /x · A1 · 일 · t"), ("작업", "구현 · 가 · A1 · 중 · a1 · /x")):
            rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", section, "--cells", cells,
                               "--tmp", "/t/a")
            self.assertEqual(rc, 2, out)
        self.assertEqual((path.read_bytes(), self.owners()), (before, {}))

    def test_tmp_without_a_worktree_is_said(self):
        _out, err = self.register(self.AGAIN, "--tmp", "/t/a")
        self.assertEqual(len(err.splitlines()), 1, err)
        self.assertIn("/t/a", err)

    def test_adds_started_together_keep_every_record(self):   # 리더는 담당자 여럿을 나란히 등록한다
        names = ["a%x" % i for i in range(1, 13)]
        for name in names:
            self.wt("%s/agent-%s" % (self.HOME, name))
        env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
        ps = []
        for i, name in enumerate(names):
            ps.append(subprocess.Popen(
                [sys.executable, "-c", LEDGER_CHILD, str(SCRIPTS), "600", "0", "--root", str(self.w), "add", "--roadmap", RM,
                 "--session", SID, "--section", "살아 있는 agent", "--cells", "%s · A1 · 일%d · - · t" % (name, i),
                 "--tmp", "/t/%s" % name], env=env, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                encoding="utf-8"))
            self.addCleanup(self.stop, ps[-1])
        for p in ps:
            self.assertEqual(p.stderr.readline(), "ready\n")
        for p in ps:
            p.stdin.write("\n")
            p.stdin.flush()
        done = [p.communicate(timeout=900) for p in ps]
        self.assertEqual([(p.returncode, err) for p, (_out, err) in zip(ps, done)], [(0, "")] * len(ps))
        self.assertEqual({n: (o["purpose"], o["tmp"], o["pid"]) for n, o in self.owners().items()},
                         {"agent-" + n: ("일%d" % i, "/t/" + n, "4242") for i, n in enumerate(names)})
        seats = {str(self.w / self.HOME / ("agent-" + n)) for n in names}
        self.assertEqual({a[3] for a in self.agents()}, seats)
        self.assertEqual(sorted(r[1] for r in self.resources()), sorted(seats))

    def test_add_again_with_decomposed_text_keeps_the_record(self):   # git 은 macOS 에서 한글을 합쳐 적는다
        self.wt(self.HOME + "/agent-a1")
        cells, tmp = (unicodedata.normalize("NFD", t) for t in ("a1 · A1 · 구현 · - · t", "/t/가"))
        self.register(cells, "--tmp", tmp)
        sh(self.w, "config", "devbrew.worktree.agent-a1.created", "2100-01-01T00:00:00Z")
        before = self.owners()
        self.assertEqual(self.register(cells, "--tmp", tmp)[1], "")
        self.assertEqual(self.owners(), before)

    def test_unknown_creator_leaves_the_number_of_a_matching_record(self):   # pid="" — 뒤늦게 찾은 쪽은 만든 세션을 모른다
        wt = self.wt(self.HOME + "/agent-a1")
        row = dict(zip(cs.COLUMNS["살아 있는 agent"], ("a1", "A1", "구현", "-", "t")))
        L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].append(dict(row)))
        L.record_worktree(self.w, RM, SID, row, wt, None, pid="")
        self.assertEqual([a[3] for a in self.agents()], [str(wt)])
        self.assertNotIn("pid", self.owners()["agent-a1"])
        sh(self.w, "config", "devbrew.worktree.agent-a1.pid", self.dead)
        L.record_worktree(self.w, RM, SID, row, wt, None, pid="")
        self.assertEqual(self.owners()["agent-a1"]["pid"], self.dead)
        self.assertEqual(len(self.resources()), 1)


FAKE_HC = """#!/bin/bash
[ "$1" = ls ] || exit 64
echo x >> "%(state)s.calls"
step="%(state)s.$(wc -l < "%(state)s.calls" | tr -d ' ')"
[ ! -f "$step" ] || bash "$step" || exit 1
cat "%(state)s"
"""


class CleanupAgent(Seats):
    """`cleanup --agent <이름>` — 돌아온 담당자의 워크트리 · 짝 임시 폴더 · 주인 기록 · 자원 줄 · agent 줄(AC5)."""
    ME = str(os.getpid())   # 부르는 리더의 번호 — 살아 있다

    def setUp(self):
        super().setUp()
        self.env(CLAUDE_PID=self.ME, CLAUDE_CODE_SESSION_ID=SID, PATH="/usr/bin:/bin:/usr/sbin:/sbin", LC_ALL="en_US.UTF-8")

    def worker(self, num="a1", work="qg 리뷰", tmp=True, how=(), cell="-"):
        """등록까지 마친 담당자 하나 — (워크트리, 짝 임시 폴더). tmp 가 거짓이면 짝을 적지 않는다."""
        folder = "agent-" + num
        wt = self.wt("%s/%s" % (self.HOME, folder), *(how or ("-b", "worktree-" + folder)))
        pair = Path(self.pair(num))
        (pair / "자료.txt").write_text("x", encoding="utf-8")
        self.register("%s · A1 · %s · %s · t" % (num, work, cell), *(("--tmp", str(pair)) if tmp else ()))
        return wt, pair

    def lock(self, wt, pid, num="a1"):
        sh(self.w, "worktree", "lock", "--reason", "claude agent agent-%s (pid %s start x)" % (num, pid), str(wt))

    def put_away(self, name="a1", *extra, session=SID):
        return self.cli("cleanup", "--roadmap", RM, "--session", session, "--agent", name, *extra)

    def all_five(self):
        """담당자의 것 다섯 — 디스크의 폴더 둘 · 주인 기록 · 자원 줄 · agent 줄. 잠금도 본다."""
        disk = sorted(str(p) for home in (self.w / self.HOME, L.mpath(self.w, RM).parent / "files") for p in home.rglob("*"))
        return disk, self.owners(), self.resources(), self.agents(), sh(self.w, "worktree", "list", "--porcelain")

    def ignore(self, *lines):
        """이 레포의 git 이 보지 않는 것."""
        with open(self.w / ".git" / "info" / "exclude", "a", encoding="utf-8") as fh:
            fh.write("".join(l + "\n" for l in lines))

    def sessions(self, *folders, at=None, script=None):
        """hc 가 내는 live 터미널의 작업 폴더. at 을 주면 script(셸 글)가 at 번째 부름 때 돈다 — 판정하는 사이에 바뀐 것이다."""
        box, state = self.t / "hc-bin", self.t / "hc-state"
        for old in self.t.glob("hc-state*"):
            old.unlink()
        box.mkdir(exist_ok=True)
        (box / "hc").write_text(FAKE_HC % {"state": state}, encoding="utf-8")
        (box / "hc").chmod(0o755)
        text = json.dumps({"terminals": [{"address": "t9", "cwd": str(f), "state": "live"} for f in folders]})
        state.write_text(text, encoding="utf-8")
        if at is not None:
            Path("%s.%d" % (state, at)).write_text(script, encoding="utf-8")
        self.env(CLAUDE_PID=self.ME, CLAUDE_CODE_SESSION_ID=SID, PATH="%s:/usr/bin:/bin:/usr/sbin:/sbin" % box, LC_ALL="en_US.UTF-8")
        return state

    def record(self, name, **fields):
        for field, value in fields.items():
            sh(self.w, "config", "devbrew.worktree.%s.%s" % (name, field), str(value))

    def assertKept(self, before, got, *words, rc=1):
        self.assertEqual(got[0], rc, got[1])
        for word in words:
            self.assertIn(word, got[1])
        self.assertEqual(self.all_five(), before)

    def test_cleanup_agent_removes_everything_of_a_qg_worker(self):
        other, other_pair = self.worker("b2")
        rest = (self.owners(), self.resources(), self.agents())
        wt, pair = self.worker()
        self.lock(wt, self.ME)
        self.assertEqual((len(self.resources()), len(self.agents())), (4, 2))
        rc, out = self.put_away()
        self.assertEqual(rc, 0, out)
        self.assertFalse(wt.exists() or pair.exists(), out)
        self.assertEqual((self.owners(), self.resources(), self.agents()), rest)
        self.assertTrue(other.exists() and other_pair.exists())
        self.assertIn("worktree-agent-a1", sh(self.w, "branch", "--list", "worktree-agent-a1"))


    def test_cleanup_agent_symlink_loop_row_of_another_does_not_hold_it(self):
        wt, pair = self.worker()
        spin = self.t / "spin"
        spin.symlink_to(spin)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원", "--cells", "tmp · %s · A2 · 일회용 · t" % (spin / "x"))
        rc, out = self.put_away()
        self.assertEqual(rc, 0, out)
        self.assertFalse(wt.exists() or pair.exists(), out)
        self.assertEqual([r[1] for r in self.resources()], [str(spin / "x")])
        self.assertIn(str(spin / "x"), out)

    def assertBuilderKept(self, num, wt, pair, got):
        """워크트리만 없다 — 임시 폴더와 그 자원 줄은 남고, 그 폴더를 가리키는 주인 기록도 남는다."""
        self.assertEqual(got[0], 0, got[1])
        self.assertFalse(wt.exists())
        self.assertTrue((pair / "자료.txt").exists())
        self.assertEqual([r[:2] for r in self.resources()], [("tmp", str(pair))])
        self.assertEqual(self.agents(), [])
        self.assertEqual(self.owners()["agent-" + num]["tmp"], str(pair))

    def start_over(self):
        L.update(self.w, RM, SID, lambda d: d.update({"자원": [], "살아 있는 agent": []}))

    def test_cleanup_agent_shows_ignored_files_before_removing(self):
        self.ignore("*.env")
        wt, _pair = self.worker()
        inner = self.inside(wt, "qg-base-x1")
        for folder, name in ((wt, "바깥.env"), (inner, "안쪽.env")):
            (folder / name).write_text("x", encoding="utf-8")
        seen, real = [], L.remove

        def removing(*args, **kw):
            seen.append(sys.stderr.getvalue())
            return real(*args, **kw)
        with mock.patch.object(L, "remove", removing), redirect_stderr(io.StringIO()):
            rc, out = self.put_away()
        self.assertEqual((rc, wt.exists(), len(seen)), (0, False, 1), out)
        for name in ("바깥.env", "안쪽.env"):
            self.assertIn(name, seen[0])

    def test_cleanup_agent_keeps_tmp_of_builders(self):
        works = ("계획", "구현", "머지 준비", "구현 — 계획 2", unicodedata.normalize("NFD", "구현"), "-", "에픽")
        for n, work in enumerate(works):
            with self.subTest(work=work):
                num = "a%d" % n
                wt, pair = self.worker(num, work)
                self.assertBuilderKept(num, wt, pair, self.put_away(num))
                self.start_over()

    def test_cleanup_agent_keeps_tmp_when_rows_and_record_disagree(self):   # 남기라는 쪽이 이긴다
        for n, how in enumerate(("다른 일의 줄이 또 있다", "기록이 구현이다", "기록의 목적이 비었다", "줄이 없고 기록이 계획이다",
                                 "줄이 없고 기록의 목적이 비었다")):
            with self.subTest(how=how):
                num = "b%d" % n
                wt, pair = self.worker(num, "조사")
                if n == 0:
                    other = unicodedata.normalize("NFD", "구현")
                    L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].insert(0, dict(d["살아 있는 agent"][0], 일=other)))
                else:
                    self.record("agent-" + num, purpose=("구현", "", "계획", "")[n - 1])
                if n >= 3:
                    L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].clear())
                purpose = self.owners()["agent-" + num]["purpose"]
                self.assertBuilderKept(num, wt, pair, self.put_away(num))
                self.assertEqual(self.owners()["agent-" + num]["purpose"], purpose if n else "구현 — 조사")   # 스스로 남기는 기록은 고치지 않는다
                self.start_over()

    def reviewer_who_built(self, num="a1", work="구현", tmp=True):
        """주인 기록은 끝난 세션의 「qg 리뷰」 인데 장부에는 work 의 줄도 있는 담당자 — (워크트리, 짝 임시 폴더)."""
        wt, pair = self.worker(num, tmp=tmp)
        self.record("agent-" + num, pid=self.dead)
        L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].append(dict(d["살아 있는 agent"][-1], 일=work)))
        return wt, pair

    def purpose_at(self, step, more=""):
        """판정하는 도중(step 번째 hc 부름)에 기록의 목적을 적어 둘 파일 — 그때 셸 글 more 도 돈다."""
        seen = self.t / "purpose-seen"
        self.sessions(at=step, script="git -C '%s' config devbrew.worktree.agent-a1.purpose > '%s'\n%s" % (self.w, seen, more))
        return seen

    def test_cleanup_agent_kept_tmp_outlives_the_sweep(self):   # 거두기는 장부를 읽지 않고 주인 기록만 본다
        nfd = unicodedata.normalize("NFD", "구현")
        works = (("구현", "구현 — qg 리뷰"), ("구현 — 계획 2", "구현 — 계획 2 — qg 리뷰"), (nfd, "구현 — qg 리뷰"),
                 ("머지 준비", "머지 준비 — qg 리뷰"), ("에픽", "에픽 — qg 리뷰"), ("-", ""))
        n = 0
        for gone in (False, True):
            for work, purpose in works:
                with self.subTest(work=work, gone=gone):
                    n += 1
                    num, plain = "a%d" % n, "c%d" % n
                    wt, pair = self.reviewer_who_built(num, work)
                    was = self.owners()["agent-" + num]
                    if gone:
                        sh(self.w, "worktree", "remove", str(wt))
                    self.assertBuilderKept(num, wt, pair, self.put_away(num))
                    self.assertEqual(self.owners()["agent-" + num], dict(was, purpose=purpose))
                    review, review_pair = self.worker(plain)   # 대조 — qg 리뷰뿐인 담당자의 것은 거두기가 지운다
                    self.record("agent-" + plain, pid=self.dead)
                    said = self.sweep()
                    self.assertNotIn(str(pair), [l.split("임시 폴더 ")[-1] for l in said.splitlines() if l.startswith("지울 것")])
                    self.assertIn("지울 것 — 임시 폴더 %s" % review_pair, said)
                    self.sweep("")
                    self.assertEqual(((pair / "자료.txt").exists(), review.exists(), review_pair.exists()), (True, False, False))
                    self.assertEqual(self.owners()["agent-" + num]["purpose"], purpose)
                    self.start_over()

    def test_cleanup_agent_kept_tmp_outlives_a_second_call(self):   # 줄은 첫 부름에 빠져, 다음에는 주인 기록만 말해 준다
        plain, plain_pair = self.worker("c1", "조사")   # 대조 — 조사만 한 담당자의 폴더는 첫 부름에 지운다
        self.assertEqual((self.put_away("c1")[0], plain.exists(), plain_pair.exists()), (0, False, False))
        for num, work in (("a1", "구현"), ("a2", "에픽")):
            with self.subTest(work=work):
                wt, pair = self.worker(num, "조사")
                self.record("agent-" + num, pid=self.dead)
                L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].append(dict(d["살아 있는 agent"][-1], 일=work)))
                for _ in range(2):
                    self.assertBuilderKept(num, wt, pair, self.put_away(num))
                self.sweep("")
                self.assertBuilderKept(num, wt, pair, (0, ""))
                self.start_over()

    def test_cleanup_agent_after_a_held_attempt_judges_the_same(self):
        """구현하던 자리를 넘겨받은 담당자 — 한 번 남긴 뒤에도 다음 부름은 그의 자리로 본다. 워크트리가 그새 없어졌어도 같다."""
        for n, (work, gone, again) in enumerate((("조사", False, False), ("조사", True, False), ("qg 리뷰", False, False),
                                                 ("qg 리뷰", True, False), ("조사", False, True), ("qg 리뷰", False, True))):
            with self.subTest(work=work, gone=gone, again=again):
                num = "b%d" % n
                wt, _built = self.worker(num, "구현", tmp=False)
                self.start_rows_only()
                self.register("%s · A1 · %s · %s · t" % (num, work, wt))   # qg 리뷰는 자기 번호로만 넘겨받는다
                self.start_rows_only()
                pair = Path(self.pair("cc"))
                (pair / "자료.txt").write_text("x", encoding="utf-8")
                self.register("cc · A1 · %s · %s · t" % (work, wt), "--tmp", str(pair))
                self.sessions(at=2, script="echo x > '%s/new.txt'" % wt)
                rc, out = self.put_away("cc")
                self.assertEqual((rc, wt.exists()), (1, True), out)
                self.sessions()
                before = self.all_five()
                self.assertKept(before, self.put_away("cc"), "new.txt")
                (wt / "new.txt").unlink()
                if again:   # 이어 부르기로 했다 — 등록도 그의 자리로 본다
                    self.assertEqual(self.register("cc · A1 · %s · %s · t" % (work, wt), "--tmp", str(pair))[1], "")
                    self.assertEqual(self.owners(), before[1])
                if gone:
                    sh(self.w, "worktree", "remove", str(wt))
                rc, out = self.put_away("cc")
                self.assertEqual((rc, wt.exists(), (pair / "자료.txt").exists(), self.agents()), (0, False, True, []), out)
                self.sweep("")
                self.assertTrue((pair / "자료.txt").exists())
                self.start_over()

    def test_cleanup_agent_after_a_held_attempt_of_another_worker(self):   # 남긴 것은 cc 의 자리다 — 등록이 거절한 dd 의 것이 되지 않는다
        wt, _built = self.worker("b1", "구현", tmp=False)
        self.start_rows_only()
        self.register("cc · A1 · 조사 · %s · t" % wt, "--tmp", self.pair("cc"))
        self.sessions(at=2, script="echo x > '%s/new.txt'" % wt)
        self.assertEqual(self.put_away("cc")[0], 1)
        self.sessions()
        (wt / "new.txt").unlink()
        self.start_rows_only()
        self.assertIn("다른 agent 의 자리", self.register("dd · A1 · qg 리뷰 · %s · t" % wt)[1])
        self.assertKept(self.all_five(), self.put_away("dd"), "agent-b1")

    def test_builders_own_words_are_not_read_as_the_mark(self):
        """리더가 일 칸에 `구현 — qg 리뷰` 로 적은 구현 담당자의 자리 — 정리가 붙이는 표시와 꼴이 같아도 qg 담당자 cc 의 것이 아니다."""
        n = 0
        cases = [(before, built, given, True) for before in ((), ("구현",)) for built in (False, True) for given in (False, True)]
        cases.append(((), True, False, False))   # 구현 담당자의 폴더에 용도를 적지 못했다
        for before, built, given, noted in cases:   # before 가 있으면 장부의 자원 줄이 「구현」 이라 표시를 붙인 것과 글자가 똑같다
            with self.subTest(before=before, built=built, given=given, noted=noted):
                n += 1
                num = "b%d" % n
                wt = self.wt("%s/agent-%s" % (self.HOME, num), "-b", "worktree-agent-" + num)
                mine = ("--tmp", self.pair(num)) if built else ()
                for work in before + ("구현 — qg 리뷰",):
                    self.register("%s · A1 · %s · - · t" % (num, work), *mine)
                self.start_rows_only()
                if not noted:
                    L.update(self.w, RM, SID, lambda d: [r.update({"용도": "-"}) for r in d["자원"] if r["종류"] == "tmp"])
                record = self.owners()["agent-" + num]
                said = self.register("cc · A1 · qg 리뷰 · %s · t" % wt, *(("--tmp", self.pair("cc")) if given else ()))[1]
                self.assertIn("다른 agent 의 자리", said)
                self.assertEqual(self.owners()["agent-" + num], record)
                self.assertKept(self.all_five(), self.put_away("cc"), "구현 — qg 리뷰")
                self.start_over()

    def uses(self):
        return {r[1]: r[3] for r in self.resources() if r[0] == "tmp"}

    def test_registering_a_builder_keeps_the_text_of_the_folder(self):   # 리더가 적은 용도
        text = "로그 모음 — #512 재현 자료"
        for num, work in (("a1", "구현"), ("a2", "에픽")):
            with self.subTest(work=work):
                rc, out = self.cli("resource-dir", "--roadmap", RM, "--session", SID, "--kind", "tmp", "--name", "logs", "--epic", "A1",
                                   "--purpose", text)
                folder = Path(out.strip())
                (folder / "자료.txt").write_text("x", encoding="utf-8")
                wt = self.wt("%s/agent-%s" % (self.HOME, num), "-b", "worktree-agent-" + num)
                for _ in range(2):
                    self.register("%s · A1 · %s · - · t" % (num, work), "--tmp", str(folder))
                    use = self.uses()[str(folder)]
                    self.assertIn(text, use)
                    self.assertEqual(use.count(work), 1, use)
                self.start_rows_only()
                self.record("agent-" + num, purpose="조사")
                sh(self.w, "config", "--unset", "devbrew.worktree.agent-%s.tmp" % num)
                self.register("%s · A1 · 조사 · - · t" % num, "--tmp", str(folder))   # 그 글에서 앞 일을 여전히 찾는다
                self.assertNotIn("tmp", self.owners()["agent-" + num])
                self.assertFolderSafe(num, num, wt, folder)

    def test_folder_of_a_builder_the_record_refused_stays(self):
        """구현 담당자가 다른 로드맵의 자리에 와 기록이 폴더를 받지 않았다 — 뒤에 조사 담당자에게 준 그 폴더를 정리가 지우지 않는다."""
        text = "로그 모음 — #512 재현 자료"
        for n, (work, kept) in enumerate((("구현", True), ("조사", False))):   # 뒤의 것은 양성 대조 — 조사만 쓴 폴더는 지운다
            with self.subTest(work=work):
                seat, _pair = self.worker("b%d" % n, "조사")
                self.start_over()
                self.record("agent-b%d" % n, epic="other/A1")
                rc, out = self.cli("resource-dir", "--roadmap", RM, "--session", SID, "--kind", "tmp", "--name", "logs", "--epic", "A1",
                                   "--purpose", text)
                folder = Path(out.strip())
                (folder / "자료.txt").write_text("x", encoding="utf-8")
                for _ in range(2):   # 두 번 등록해도 일은 한 번만 붙는다
                    self.assertIn("다른 agent 의 자리", self.register("cc · A1 · %s · %s · t" % (work, seat), "--tmp", str(folder))[1])
                    self.assertEqual(self.uses(), {str(folder): "구현 — " + text if kept else text})
                self.start_rows_only()
                num = "d%d" % n
                wt = self.wt("%s/agent-%s" % (self.HOME, num), "-b", "worktree-agent-" + num)
                self.register("%s · A1 · 조사 · - · t" % num, "--tmp", str(folder))
                rc, out = self.put_away(num)
                self.assertEqual((rc, wt.exists(), (folder / "자료.txt").exists()), (0, False, kept), out)
                self.assertEqual(self.uses(), {str(folder): "구현 — " + text} if kept else {})
                self.start_over()

    def test_builder_without_a_worktree_marks_its_folder(self):
        """등록할 때 워크트리를 찾지 못한 구현 담당자 — 뒤에 같은 폴더를 받은 조사 담당자를 정리해도 그 폴더가 남는다."""
        for n, (work, kept) in enumerate((("구현", True), ("조사", False))):   # 뒤의 것은 양성 대조
            for before in ("없음", "앞 자리가 사라졌다"):
                with self.subTest(work=work, before=before):
                    num, folder = "d%d%d" % (n, before == "없음"), Path(self.pair("logs"))
                    (folder / "자료.txt").write_text("x", encoding="utf-8")
                    if before != "없음":
                        sh(self.w, "worktree", "remove", str(self.worker("cc", work, tmp=False)[0]))
                    said = self.register("cc · A1 · %s · - · t" % work, "--tmp", str(folder))[1]
                    self.assertEqual((len(said.splitlines()), str(folder) in said), (1, True), said)
                    self.assertEqual(self.uses()[str(folder)], work if kept else "-")
                    self.start_rows_only()
                    wt = self.wt("%s/agent-%s" % (self.HOME, num), "-b", "worktree-agent-" + num)
                    self.register("%s · A1 · 조사 · - · t" % num, "--tmp", str(folder))
                    rc, out = self.put_away(num)
                    self.assertEqual((rc, wt.exists(), (folder / "자료.txt").exists()), (0, False, kept), out)
                    self.start_over()
                    sh(self.w, "branch", "-D", *sh(self.w, "branch", "--format=%(refname:short)", "--list", "worktree-*").split())

    def test_registering_a_builder_marks_the_folder_it_inherits(self):
        taken = self.pair("a2")   # 앞 일의 폴더를 이어받은 구현 — 기록에 있으니 짝이다
        self.wt("%s/agent-a2" % self.HOME)
        self.register("a2 · A1 · 조사 · - · t", "--tmp", taken)
        self.assertEqual(self.uses()[taken], "-")
        self.start_rows_only()
        self.register("a2 · A1 · 구현 · - · t")
        self.assertEqual((self.owners()["agent-a2"]["tmp"], self.uses()[taken]), (taken, "구현"))

    def test_cleanup_agent_leaves_a_record_that_keeps_by_itself(self):
        for num, purpose in (("a1", ""), ("a2", "계획 — 1")):
            with self.subTest(purpose=purpose):
                wt, pair = self.reviewer_who_built(num)
                self.record("agent-" + num, purpose=purpose)
                self.assertBuilderKept(num, wt, pair, self.put_away(num))
                self.assertEqual(self.owners()["agent-" + num]["purpose"], purpose)
                self.start_over()

    def assertFolderSafe(self, name, num, wt, pair):
        """cleanup --agent 를 두 번 부르고 진짜 거두기까지 돌려도 만든 담당자의 폴더와 그 자원 줄이 남는다."""
        for _ in range(2):
            rc, out = self.put_away(name)
            self.assertEqual((rc, wt.exists(), (pair / "자료.txt").exists()), (0, False, True), out)
        self.assertNotIn("지울 것 — 임시 폴더 %s\n" % pair, self.sweep())
        self.sweep("")
        self.assertTrue((pair / "자료.txt").exists())
        self.assertIn(str(pair), [r[1] for r in self.resources()])

    def test_cleanup_agent_keeps_a_builders_folder_after_other_work(self):   # 구현 담당자의 줄을 뺀 뒤 그 자리에 다른 일을 등록했다
        n = 0
        for built in ("구현", "계획 — 1"):
            for name, gone, given in (("cc", False, None), ("자기", False, None), ("cc", True, None),
                                      ("cc", False, "%s"), ("자기", True, "%s"), ("cc", False, "%s/../{0}/"),
                                      ("cc", False, "%s/link")):   # 이름이 다른 같은 폴더
                with self.subTest(built=built, name=name, gone=gone, given=given):
                    n += 1
                    num = "b%d" % n
                    who = num if name == "자기" else name
                    wt, pair = self.worker(num, built)
                    self.assertEqual(self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                                              "--where", "이름=" + num)[0], 0)
                    extra = ("--tmp", (given % pair).format(pair.name)) if given else ()
                    if given == "%s/link":
                        (pair / "link").symlink_to(pair)
                    for _ in range(2):   # 이어 부르기 전에 등록을 다시 부른다
                        _out, err = self.register("%s · A1 · 조사 · %s · t" % (who, wt), *extra)
                        self.assertNotIn("tmp", self.owners()["agent-" + num])
                    self.record("agent-" + num, pid=self.dead)
                    if gone:
                        sh(self.w, "worktree", "remove", str(wt))
                    self.assertFolderSafe(who, num, wt, pair)
                    self.start_over()

    def test_registering_other_work_names_the_builders_folder(self):   # 기록에서 빠진 폴더를 한 줄로 말한다
        wt, pair = self.worker("b1", "구현")
        for extra in ((), ("--tmp", str(pair))):
            _out, err = self.register("cc · A1 · 구현 · %s · t" % wt, "--tmp", str(pair))
            self.assertEqual((self.owners()["agent-b1"]["tmp"], err), (str(pair), ""))
            _out, err = self.register("cc · A1 · 조사 · %s · t" % wt, *extra)
            self.assertEqual((len(err.splitlines()), str(pair) in err), (1, True), err)
        self.register("cc · A1 · 구현 · %s · t" % wt, "--tmp", str(pair))
        second = self.pair("second")   # 기록에 다른 폴더가 있어 적지 못했어도 구현에 쓴 폴더다
        self.assertIn(second, self.register("cc · A1 · 구현 · %s · t" % wt, "--tmp", second)[1])
        self.register("cc · A1 · 조사 · %s · t" % wt, "--tmp", second)
        self.assertNotIn("tmp", self.owners()["agent-b1"])
        new = Path(self.pair("new"))   # 이 일의 새 폴더는 적는다
        self.register("cc · A2 · 조사 · %s · t" % wt, "--tmp", str(new))
        self.assertEqual(self.owners()["agent-b1"]["tmp"], str(new))
        for work in ("조사", "qg 리뷰"):   # 그사이 다른 폴더를 썼어도 만든 담당자의 폴더는 여전히 짝이 되지 않는다
            self.register("b1 · A3 · %s · - · t" % work, "--tmp", str(pair))
            self.assertNotEqual(self.owners()["agent-b1"].get("tmp"), str(pair))

    def test_folder_that_a_builder_took_over_stays_his(self):   # qg 의 폴더를 이어받아 구현했다
        wt, pair = self.worker("b1", "qg 리뷰")
        self.start_rows_only()
        self.register("b1 · A1 · 구현 · - · t")
        self.assertEqual(self.owners()["agent-b1"]["tmp"], str(pair))
        for _ in range(2):
            self.register("b1 · A1 · 조사 · - · t", "--tmp", str(pair))
            self.assertNotIn("tmp", self.owners()["agent-b1"])
        self.start_rows_only()
        self.register("b1 · A1 · 조사 · - · t")
        self.assertFolderSafe("b1", "b1", wt, pair)

    def start_rows_only(self):
        """agent 줄만 뺀다 — 자원 줄은 그대로다."""
        L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].clear())

    def test_cleanup_agent_reads_the_resource_rows_of_older_ledgers(self):
        """앞 판은 기록의 목적만 바꾸고 폴더를 이었다 — 자원 줄의 용도가 남길 일을 말한다. 빈 용도는 말하지 않는다."""
        for n, (kind, use, kept) in enumerate((("worktree", "구현", True), ("tmp", "계획 — 2", True), ("worktree", "-", False),
                                               ("tmp", "-", False), ("tmp", "조사", False))):
            for gone in (False, True):
                with self.subTest(kind=kind, use=use, gone=gone):
                    num = "d%d%d" % (n, gone)
                    wt, pair = self.worker(num, "조사")
                    self.record("agent-" + num, pid=self.dead)

                    def older(d):
                        for r in d["자원"]:
                            r["용도"] = use if r["종류"] == kind else "-"
                    L.update(self.w, RM, SID, older)
                    others = [{"종류": k, "경로": str(self.t / k), "에픽": "A1", "용도": "구현", "만든 때": "t"} for k in ("worktree", "tmp")]
                    L.update(self.w, RM, SID, lambda d: d["자원"].extend(others))   # 다른 담당자의 것은 이 폴더에 대해 말하지 않는다
                    if gone:
                        sh(self.w, "worktree", "remove", str(wt))
                    if kept:
                        self.assertFolderSafe(num, num, wt, pair)
                    else:
                        rc, out = self.put_away(num)
                        self.assertEqual((rc, wt.exists(), pair.exists(), len(self.resources())), (0, False, False, 2), out)
                    self.start_over()

    def test_cleanup_agent_leaves_a_seat_that_was_not_handed_over(self):   # 등록이 남의 자리라며 기록을 그대로 뒀다
        n = 0
        for epic, purpose, work, word in (("other/A1", "구현", "qg 리뷰", "이 로드맵"), ("other/A1", "qg 리뷰", "조사", "이 로드맵"),
                                          ("rm/A2", "구현", "qg 리뷰", "agent-"), ("rm/A1", "에픽", "qg 리뷰", "agent-"),
                                          ("rm/A1", "조사", "qg 리뷰", "agent-"), ("rm/A1", "구현", "조사", "agent-"),
                                          ("rm/A2", "조사", "조사", "agent-"), ("rm/A1", "검토 — 조사", "조사", "agent-")):
            for gone in (False, True):
                with self.subTest(epic=epic, purpose=purpose, work=work, gone=gone):
                    n += 1
                    num = "e%d" % n
                    wt, pair = self.worker(num)
                    self.start_over()
                    if work == "qg 리뷰":
                        self.record("agent-" + num, epic=epic, purpose=purpose, pid=self.dead)
                        _out, err = self.register("cc · A1 · %s · %s · t" % (work, wt))
                        self.assertIn("다른 agent 의 자리", err)
                    else:   # 적는 데 실패해 앞 기록이 남았다
                        self.register("cc · A1 · %s · %s · t" % (work, wt))
                        self.record("agent-" + num, epic=epic, purpose=purpose, pid=self.dead, tmp=pair)
                    if gone:
                        sh(self.w, "worktree", "remove", str(wt))
                    self.assertKept(self.all_five(), self.put_away("cc"), word)
                    self.start_over()

    def test_seat_of_another_roadmaps_agent_is_never_handed_over(self):   # 마지막 보고는 그 리더에게 간다
        n = 0
        for epic, was in (("other/A1", "조사"), ("plan/other/roadmap.md/A1", "구현"), ("other/A1", "qg 리뷰"), ("other/A1", "에픽"),
                          ("rm-2/A1", "조사"), ("rm-2/A1/B", "조사"), (RM + "-2/A1", "조사")):   # 끝의 셋은 앞 글자가 같은 다른 로드맵이다
            for work in ("조사", "구현", "qg 리뷰"):
                with self.subTest(epic=epic, was=was, work=work):
                    n += 1
                    num = "e%d" % n
                    wt, pair = self.worker(num)
                    self.start_over()
                    self.record("agent-" + num, epic=epic, purpose=was, pid=self.dead)
                    before, new = self.owners(), self.pair("a1-new")   # 이름으로는 누구의 것인지 모른다
                    _out, err = self.register("cc · A1 · %s · %s · t" % (work, wt), "--tmp", new)
                    self.assertEqual(self.owners(), before)
                    self.assertEqual((len(err.splitlines()), "다른 agent 의 자리" in err, new in err), (1, True, True), err)
                    self.assertEqual([a[:4] for a in self.agents()], [("cc", "A1", work, str(wt))])
                    self.assertEqual([r[:2] for r in self.resources()], [("tmp", new), ("worktree", str(wt))])
                    self.assertKept(self.all_five(), self.put_away("cc"), "이 로드맵")
                    self.assertTrue((pair / "자료.txt").exists())
                    self.start_over()
        for rel, epic, name in (("agent-d1", "", "cc"), ("agent-d2", "A1", "cc"), ("agent-d3", "other/A1", "d3"), ("epic-d4", "other/A1", "cc")):
            with self.subTest(rel=rel, epic=epic, name=name):   # 다른 로드맵을 대지 않는 기록 · 자기 번호 · agent 자리가 아닌 곳은 전처럼 고쳐 쓴다
                wt = self.wt("%s/%s" % (self.HOME, rel))
                self.own(wt, epic=epic, purpose="조사 — 앞", pid=self.dead)
                self.assertEqual(self.register("%s · A1 · 조사 · %s · t" % (name, wt))[1], "")
                self.assertEqual((self.owners()[rel]["epic"], self.owners()[rel]["purpose"]), ("rm/A1", "조사"))

    def clean_epic(self, epic="A1"):
        return self.cli("cleanup", "--roadmap", RM, "--session", SID, "--epic", epic)

    def test_cleanup_epic_keeps_every_folder_while_a_worker_is_live(self):
        """그 에픽에 살아 있는 줄이 있으면 임시 폴더를 모두 남긴다 — 주인 기록과 폴더 이름은 지금 쓰는 폴더가 아닌 것을 대기도 한다."""
        for n, (how, seat, first, name) in enumerate((("앞 담당자의 자리", "agent-%s", "bb · A1 · 조사", "cc"),
                                                      ("앞 담당자의 에픽 워크트리", "epic-%s", "bb · A1 · 조사", "cc"),
                                                      ("새 폴더로 다시 등록", "agent-%s", "%s · A1 · 조사", "%s"),
                                                      ("폴더를 대는 「에픽」 기록", "epic-%s", "bb · A1 · 계획", "cc"),
                                                      ("이름이 맞는 옛 폴더", None, None, "cc"), ("자리 없음", None, None, "dd"))):
            with self.subTest(how=how):
                num = "b%d" % n
                name = name.replace("%s", num)
                one, two, done = (self.pair(x) for x in ("cc" if "옛" in how else "a1-one", "a1-two", "a1-done"))
                cell = str(self.wt("%s/%s" % (self.HOME, seat % num))) if seat else "-"
                if "에픽」" in how:
                    self.own(Path(cell), epic="rm/A1", purpose="에픽", pid="4242")
                if first:
                    self.register("%s · %s · t" % (first.replace("%s", num), cell), "--tmp", one)
                    self.start_rows_only()
                self.register("%s · A1 · 조사 · %s · t" % (name, cell), "--tmp", two)
                rows = self.resources()
                rc, out = self.clean_epic()
                self.assertEqual((rc, [os.path.isdir(p) for p in (two, one, done)], self.resources()), (1, [True] * 3, rows), out)
                for p in (one, two, done):
                    said, = [l for l in out.splitlines() if p in l]
                    self.assertTrue(said.startswith("건너뜀") and name in said.replace(p, ""), out)
                self.start_rows_only()
                self.register("z9 · A2 · 조사 · - · t")   # 다른 에픽의 agent 는 막지 않는다
                rc, out = self.clean_epic()
                self.assertEqual((rc, [r for r in self.resources() if r[0] == "tmp"], [os.path.exists(p) for p in (one, two, done)]),
                                 (0, [], [False] * 3), out)
                self.start_over()

    def test_epic_name_with_a_slash_is_this_roadmaps(self):
        """에픽 이름에 `/` 가 있어도 이 로드맵의 기록이다 — 리더가 세션을 다시 열고 등록하면 번호가 새로 적힌다."""
        for n, form in enumerate(("rm", RM)):
            with self.subTest(form=form):
                num = "b%d" % n
                wt = self.wt("%s/agent-%s" % (self.HOME, num), "-b", "worktree-agent-" + num)
                row = "qg-x · E3/E4 · qg 리뷰 · %s · t" % wt
                with mock.patch.dict(os.environ, CLAUDE_PID=self.dead):
                    self.register(row)
                self.record("agent-" + num, epic=form + "/E3/E4")
                before = self.owners()["agent-" + num]
                self.assertIn("지울 것 — %s\n" % wt, self.sweep())   # 양성 대조 — 끝난 번호다
                self.assertEqual(self.register(row)[1], "")
                self.assertEqual(self.owners()["agent-" + num], dict(before, pid=self.ME))
                self.assertNotIn("지울 것", self.sweep())
                rc, out = self.put_away("qg-x")
                self.assertEqual((rc, wt.exists(), self.agents(), self.resources()), (0, False, [], []), out)

    def other_shape(self, roadmap):
        """로드맵 파일이 다른 자리에 있는 장부 하나 — 이 세션이 표지를 쥔다. 등록을 부르는 함수를 낸다."""
        self.assertEqual(self.cli("claim", "--roadmap", roadmap, "--session", SID)[0], 0)

        def register(cells):
            err = io.StringIO()
            with redirect_stderr(err):
                self.assertEqual(self.cli("add", "--roadmap", roadmap, "--session", SID, "--section", "살아 있는 agent",
                                          "--cells", cells)[0], 0)
            return err.getvalue()
        return register

    def test_path_of_another_roadmap_under_our_folder_name(self):   # 이 로드맵의 폴더가 `plan` 이고 기록이 그 아래 다른 로드맵을 댄다
        register = self.other_shape("plan/roadmap.md")
        for n, epic in enumerate(("plan/other/roadmap.md/A1", "plan/old.md/A1", "plan/other/roadmap.md/E3/E4")):
            with self.subTest(epic=epic):
                wt = self.wt("%s/agent-c%d" % (self.HOME, n))
                self.own(wt, epic=epic, purpose="조사", pid=self.dead)
                before = self.owners()
                self.assertIn("다른 agent 의 자리", register("cc · A1 · 조사 · %s · t" % wt))
                self.assertEqual(self.owners(), before)
        for n, epic in enumerate(("plan/A1", "plan/roadmap.md/A1")):   # 양성 대조 — 이 로드맵의 기록은 번호만 고친다
            with self.subTest(epic=epic):
                wt = self.wt("%s/agent-d%d" % (self.HOME, n))
                was = self.own(wt, epic=epic, purpose="조사", pid=self.dead)
                self.assertEqual(register("cc · A1 · 조사 · %s · t" % wt), "")
                self.assertEqual(self.owners()["agent-d%d" % n], dict(was, pid=self.ME))

    def test_empty_folder_name_matches_nothing(self):   # 폴더 이름이 없는 로드맵은 명령이 먼저 거절해 함수로만 볼 수 있다
        scan = L.Scan(self.w)
        self.assertEqual([L.owner_record.of_roadmap(scan, epic, "roadmap.md") for epic in ("/x/other/A1", "/A1", "roadmap.md/A1")],
                         [False, False, True])

    def test_cleanup_agent_collects_a_seat_that_was_handed_over(self):   # 등록이 기록을 이 담당자의 일로 고쳐 썼다
        for n, (epic, was, work) in enumerate((("rm/A2", "qg 리뷰", "qg 리뷰"), ("rm/A2", "조사", "조사 — 둘째"), ("rm/A1", "에픽", "조사"),
                                               ("rm/A1", "qg 리뷰", "-"), ("rm/A1", "", "-"))):   # 끝의 것 — 빈 목적과 `-` 는 같은 일이다
            for gone in (False, True):
                with self.subTest(epic=epic, was=was, work=work, gone=gone):
                    num = "f%d%d" % (n, gone)
                    wt = self.wt("%s/agent-%s" % (self.HOME, num), "-b", "worktree-agent-" + num)
                    self.own(wt, epic=epic, purpose=was, pid=self.dead)
                    self.register("cc · A1 · %s · %s · t" % (work, wt))
                    if not was:
                        self.record("agent-" + num, purpose="")
                    if gone:
                        sh(self.w, "worktree", "remove", str(wt))
                    rc, out = self.put_away("cc")
                    self.assertEqual((rc, wt.exists(), self.owners(), self.resources(), self.agents()), (0, False, {}, [], []), out)

    def test_cleanup_agent_record_is_changed_before_the_worktree_goes(self):
        wt, pair = self.reviewer_who_built()
        seen = self.purpose_at(2, "echo x > '%s/new.txt'" % wt)   # 지우기 직전의 판정에서 새 파일이 보인다
        before = self.all_five()
        rc, out = self.put_away()
        self.assertEqual((rc, wt.exists(), pair.exists(), seen.read_text(encoding="utf-8").strip()), (1, True, True, "구현 — qg 리뷰"), out)
        self.assertEqual(self.all_five()[2:], before[2:])
        self.assertEqual(self.owners()["agent-a1"], dict(before[1]["agent-a1"], purpose="구현 — qg 리뷰"))
        self.assertTrue(any("목적" in l and "구현" in l and "agent-a1" in l for l in out.splitlines()), out)
        (wt / "new.txt").unlink()
        self.sweep("")
        self.assertTrue(wt.exists() and pair.exists())

    def test_cleanup_agent_keeps_all_when_the_record_cannot_be_changed(self):
        for num, gone in (("a1", False), ("a2", True)):
            with self.subTest(gone=gone):
                wt, _pair = self.reviewer_who_built(num)
                if gone:
                    sh(self.w, "worktree", "remove", str(wt))
                before = self.all_five()
                held = self.w / ".git" / "config.lock"
                held.write_text("", encoding="utf-8")
                got = self.put_away(num)
                held.unlink()
                self.assertKept(before, got, "주인 기록", "agent-" + num)

    def test_cleanup_agent_leaves_records_alone_when_no_row_keeps_the_folder(self):
        wt, _pair = self.reviewer_who_built()
        (wt / "new.txt").write_text("x", encoding="utf-8")
        self.assertKept(self.all_five(), self.put_away(), "new.txt")   # 판정에서 남긴 것은 기록도 그대로다
        (wt / "new.txt").unlink()
        self.start_over()
        self.register("a1 · A1 · qg 리뷰 · - · t")
        seen = self.purpose_at(2)
        self.assertEqual(self.put_away()[0], 0)
        self.assertEqual(seen.read_text(encoding="utf-8").strip(), "qg 리뷰")

    def test_cleanup_agent_leaves_the_record_alone_without_a_folder(self):   # 남길 폴더가 없다
        for how in ("적지 않았다", "이미 없다"):
            with self.subTest(how=how):
                wt, pair = self.reviewer_who_built(tmp=how != "적지 않았다")
                if how == "이미 없다":
                    shutil.rmtree(str(pair))
                seen = self.purpose_at(2)
                rc, out = self.put_away()
                self.assertEqual((rc, wt.exists(), seen.read_text(encoding="utf-8").strip()), (0, False, "qg 리뷰"), out)
                self.assertEqual(self.owners(), {})
                self.start_over()
                sh(self.w, "branch", "-D", "worktree-agent-a1")
                shutil.rmtree(str(pair), ignore_errors=True)

    def test_cleanup_agent_changed_after_judging_is_kept_not_failed(self):   # 아무것도 지우지 않았으면 1 이다
        for num, script in (("a1", "echo x > '{wt}/new.txt'"), ("a2", "git -C '{wt}' switch -q -c other"),
                            ("a3", "git -C '{w}' worktree lock --reason hold '{wt}'")):
            with self.subTest(script=script):
                wt, _pair = self.worker(num)
                before = self.all_five()
                self.sessions(at=2, script=script.format(wt=wt, w=self.w))
                rc, out = self.put_away(num)
                self.assertEqual((rc, self.all_five()[1:4]), (1, before[1:4]), out)
                self.assertTrue(wt.exists(), out)
        wt, pair = self.worker("a4")   # 워크트리가 이미 없을 때는 짝 폴더에서 세션이 열린다
        sh(self.w, "worktree", "remove", str(wt))
        before = self.all_five()
        text = json.dumps({"terminals": [{"address": "t9", "cwd": str(pair), "state": "live"}]})
        self.sessions(at=2, script="printf '%%s' '%s' > '%s'" % (text, self.t / "hc-state"))
        self.assertKept(before, self.put_away("a4"), "hc t9")

    def test_cleanup_agent_whose_lock_cannot_be_opened_is_kept(self):   # 지우기 앞의 첫 걸음에서 막혔다 — 바뀐 것이 없다
        wt, _pair = self.worker()
        self.lock(wt, self.ME)
        admin = self.w / ".git" / "worktrees" / "agent-a1"
        admin.chmod(0o555)
        self.addCleanup(lambda: admin.exists() and admin.chmod(0o755))
        self.assertKept(self.all_five(), self.put_away(), "잠금")

    def test_cleanup_agent_without_worktree_failing_midway_is_a_failure(self):
        wt, pair = self.worker("a1")
        sh(self.w, "worktree", "remove", str(wt))
        stuck = pair / "stuck"
        stuck.mkdir()
        (stuck / "x").write_text("x", encoding="utf-8")
        stuck.chmod(0o555)
        self.addCleanup(lambda: stuck.exists() and stuck.chmod(0o755))
        rc, out = self.put_away("a1")   # 폴더를 일부만 지웠다
        self.assertEqual((rc, (stuck / "x").exists(), len(self.agents()), "agent-a1" in self.owners()), (3, True, 1, True), out)
        wt, _pair = self.worker("a2", tmp=False)
        sh(self.w, "worktree", "remove", str(wt))
        held = self.w / ".git" / "config.lock"
        held.write_text("", encoding="utf-8")
        rc, out = self.put_away("a2")   # 기록을 지우지 못했다
        held.unlink()
        self.assertEqual((rc, len(self.agents()), "agent-a2" in self.owners()), (3, 2, True), out)

    def test_cleanup_agent_that_lost_an_inner_worktree_is_a_failure(self):   # 안쪽을 지운 뒤에 바깥이 바뀌었다
        self.ignore(".claude/")
        wt, _pair = self.worker()
        inner = self.inside(wt, "qg-base-x1")
        self.sessions()
        for step in range(2, 9):
            (self.t / ("hc-state.%d" % step)).write_text("[ -d '%s' ] || echo x > '%s/new.txt'" % (inner, wt), encoding="utf-8")
        rc, out = self.put_away()
        self.assertEqual((rc, wt.exists(), inner.exists(), len(self.agents())), (3, True, False, 1), out)

    def test_cleanup_agent_removes_tmp_of_other_workers(self):
        wt, pair = self.worker("a1", "조사")
        rc, out = self.put_away()
        self.assertEqual((rc, wt.exists(), pair.exists()), (0, False, False), out)
        self.assertEqual((self.owners(), self.resources(), self.agents()), ({}, [], []))


    def live_pid(self):
        p = subprocess.Popen(["/bin/sleep", "300"])
        self.addCleanup(p.wait)
        self.addCleanup(p.kill)
        return p.pid

    def result(self, wt, archived=False):
        folder = wt / ".claude" / "quality-gates" / "s1"
        folder.mkdir(parents=True)
        (folder / "findings-pre-merge.yaml").write_text("findings: []\n", encoding="utf-8")
        if archived:
            (folder / "archived").write_text("", encoding="utf-8")

    def inside(self, wt, name, pid=None, purpose="qg-base"):
        """담당자의 워크트리 안쪽에 다른 워크트리 — pid 를 주면 그 번호의 agent 잠금을 건다."""
        inner = wt / ".claude" / "worktrees" / name
        sh(self.w, "worktree", "add", "-q", "--detach", str(inner), "trunk")
        self.record(name, created="2100-01-01T00:00:00Z", purpose=purpose, pid=self.dead)
        if pid:
            self.lock(inner, pid)
        return inner

    def test_cleanup_agent_keeps_all_when_one_condition_fails(self):
        self.ignore(".claude/", ".superpowers/")
        far = self.t / "far"
        far.mkdir()

        def changed(wt, pair, num):
            (wt / "notes.md").write_text("고쳤다\n", encoding="utf-8")

        def untracked(wt, pair, num):
            (wt / "new.txt").write_text("x", encoding="utf-8")

        def unread_result(wt, pair, num):
            self.result(wt)

        def execution_folder(wt, pair, num):
            (wt / ".superpowers" / "sdd").mkdir(parents=True)
            (wt / ".superpowers" / "sdd" / "progress.md").write_text("x", encoding="utf-8")

        def other_lock(wt, pair, num):
            self.lock(wt, self.live_pid(), num)

        def foreign_lock(wt, pair, num):
            sh(self.w, "worktree", "lock", "--reason", "manual hold", str(wt))

        def lock_inside(wt, pair, num):
            self.inside(wt, "qg-base-" + num, self.live_pid())

        def own_lock_inside(wt, pair, num):   # 이 리더의 잠금이라도 안쪽의 것은 풀지 않는다
            self.inside(wt, "qg-base-" + num, self.ME)

        def agent_inside(wt, pair, num):
            self.inside(wt, "agent-%sff" % num, purpose="구현")

        def lost_commit(wt, pair, num):
            sh(wt, "commit", "-q", "--allow-empty", "-m", "여기에만 있다")

        def no_record(wt, pair, num):
            sh(self.w, "config", "--remove-section", "devbrew.worktree.agent-" + num)

        def session_in_worktree(wt, pair, num):
            self.sessions(wt)

        def session_in_pair(wt, pair, num):
            self.sessions(pair)

        def hc_unread(wt, pair, num):
            self.sessions().write_text("{", encoding="utf-8")

        def shared_pair(wt, pair, num):
            self.record("agent-%sfe" % num, purpose="구현", tmp=pair)

        def link_to_pair(wt, pair, num):
            pair.rename(far / pair.name)
            pair.symlink_to(far / pair.name)

        def other_worker_here(wt, pair, num):
            L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].append(
                {"이름": "다른 담당자", "에픽": "A2", "일": "구현", "worktree": str(wt / "sub"), "보낸 때": "t"}))

        def other_server(wt, pair, num):
            L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].append(dict(d["살아 있는 agent"][-1], 일="구현", worktree="srv:/x/y")))

        def two_seats(wt, pair, num):
            other = self.wt("%s/agent-%sfd" % (self.HOME, num))
            L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].append(dict(d["살아 있는 agent"][-1], 일="구현", worktree=str(other))))

        def other_repo(wt, pair, num):   # git 이 무시하는 자리라 worktree remove 가 묻지 않고 지운다
            clone = wt / ".claude" / "scratch" / "clone"
            sh(self.w, "clone", "-q", str(self.w), str(clone))
            sh(clone, "commit", "-q", "--allow-empty", "-m", "여기에만 있다")

        def unfinished(wt, pair, num):
            Path(sh(wt, "rev-parse", "--absolute-git-dir").strip(), "rebase-merge").mkdir()

        def stray(wt, pair, num):
            (wt / self.HOME / "x").mkdir(parents=True)
            (wt / self.HOME / "x" / "f").write_text("x", encoding="utf-8")

        def old_record(wt, pair, num):
            self.record("agent-" + num, created="2000-01-01T00:00:00Z")
        cases = ((other_repo, "다른 레포가 있다(.claude/scratch/clone)"), (unfinished, "끝나지 않은 git 작업"), (stray, "등록되지 않은"),
                 (old_record, "오래됐다"), (changed, "notes.md"), (untracked, "new.txt"), (unread_result, "qg 결과"), (execution_folder, "실행 방식 작업 폴더"),
                 (other_lock, "인 프로세스가 있다"), (foreign_lock, "manual hold"), (lock_inside, "안쪽 워크트리"), (own_lock_inside, "안쪽 워크트리"),
                 (agent_inside, "안쪽 워크트리"), (lost_commit, "다른 브랜치에 없는 커밋"), (no_record, "주인 기록"),
                 (session_in_worktree, "hc t9"), (session_in_pair, "hc t9"), (hc_unread, "hc"), (shared_pair, "주인 기록이 또"),
                 (link_to_pair, "링크"), (other_worker_here, "다른 담당자"), (other_server, "srv:/x/y"), (two_seats, "둘"))
        for n, (spoil, word) in enumerate(cases):
            with self.subTest(case=spoil.__name__):
                self.sessions()
                num = "c%d" % n
                wt, pair = self.worker(num)
                self.lock(wt, self.ME, num) if "lock" not in spoil.__name__ or "inside" in spoil.__name__ else None
                spoil(wt, pair, num)
                before = self.all_five()
                for extra in ((), ("--abandon",)):
                    self.assertKept(before, self.put_away(num, *extra), "남김", word)

    def test_cleanup_agent_keeps_a_builder_with_a_session_in_its_folder(self):   # 폴더는 남길 것이어도 거기서 아직 일한다
        wt, pair = self.worker("a1", "구현")
        (pair / "sub").mkdir()
        self.sessions(pair / "sub")
        self.assertKept(self.all_five(), self.put_away(), "hc t9")
        self.sessions()
        self.assertBuilderKept("a1", wt, pair, self.put_away())

    KEEP = "devbrew-keep.txt"

    def marked(self, num="a1", text="질문을 남겼다\n둘째 줄", ignored=False):
        wt, pair = self.worker(num)
        self.lock(wt, self.dead, num)   # 멈춘 담당자의 세션은 끝났다
        (wt / self.KEEP).write_bytes(text.encode("utf-8"))
        (wt / self.KEEP).chmod(0o640)
        if ignored:
            self.ignore(self.KEEP)
        return wt, pair

    def marker(self, wt):
        st = os.lstat(str(wt / self.KEEP))
        return stat.S_IMODE(st.st_mode), (wt / self.KEEP).read_bytes()

    def test_cleanup_agent_keep_file_needs_abandon(self):
        for num, ignored in (("a1", False), ("a2", True)):
            with self.subTest(ignored=ignored):
                wt, pair = self.marked(num, ignored=ignored)
                self.assertKept(self.all_five(), self.put_away(num), self.KEEP)
                rc, out = self.put_away(num, "--abandon")
                self.assertEqual((rc, wt.exists(), pair.exists()), (0, False, False), out)
                self.assertEqual((self.owners(), self.resources(), self.agents()), ({}, [], []))

    def test_cleanup_agent_abandon_skips_only_the_keep_file(self):
        self.ignore(".claude/")
        for num, spoil, word in (("a1", lambda wt: (wt / "notes.md").write_text("고쳤다", encoding="utf-8"), "notes.md"),
                                 ("a2", self.result, "qg 결과")):
            with self.subTest(word=word):
                wt, _pair = self.marked(num)
                spoil(wt)
                before, mark = self.all_five(), self.marker(wt)
                self.assertKept(before, self.put_away(num, "--abandon"), word)
                self.assertEqual(self.marker(wt), mark)

    def test_cleanup_agent_abandon_takes_only_a_plain_marker(self):   # 이름만 같은 링크나 폴더는 그 표시가 아니다
        self.ignore(self.KEEP)
        target = self.t / "남의 글"
        target.write_text("x", encoding="utf-8")
        for num, make in (("a1", lambda p: p.symlink_to(target)), ("a2", lambda p: p.mkdir()),
                          ("a3", lambda p: (p.mkdir(), (p / "x").write_text("x", encoding="utf-8")))):
            with self.subTest(num=num):
                wt, _pair = self.worker(num)
                make(wt / self.KEEP)
                self.assertKept(self.all_five(), self.put_away(num, "--abandon"), self.KEEP)
        self.assertEqual(target.read_text(encoding="utf-8"), "x")


    def test_cleanup_agent_whose_marker_cannot_be_taken_is_kept(self):   # 표시를 읽거나 치우지 못했다 — 바뀐 것이 없다
        for num, spoil in (("a1", lambda wt: (wt / self.KEEP).chmod(0)), ("a2", lambda wt: wt.chmod(0o555))):
            with self.subTest(num=num):
                wt, _pair = self.marked(num)
                self.addCleanup(wt.chmod, 0o755)
                spoil(wt)
                self.assertKept(self.all_five(), self.put_away(num, "--abandon"), "남김")
                self.assertTrue((wt / self.KEEP).exists())

    def test_cleanup_agent_without_worktree_drops_the_rest(self):   # Claude Code 가 워크트리를 스스로 지웠다
        for num, name, work, kept in (("a1", "a1", "qg 리뷰", False), ("a2", "agent-a2", "조사", False), ("a3", "qg-x", "qg 리뷰", False),
                                      ("a4", "a4", "구현", True)):
            with self.subTest(name=name, work=work):
                wt, pair = self.worker(num, work)
                if name == "qg-x":   # 이름이 번호가 아니면 worktree 칸이 자리를 댄다
                    L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"][0].update({"이름": name}))
                sh(self.w, "worktree", "remove", str(wt))
                self.assertIn("agent-" + num, self.owners())
                got = self.put_away(name)
                if kept:
                    self.assertBuilderKept(num, wt, pair, got)
                    continue
                self.assertEqual((got[0], pair.exists()), (0, False), got[1])
                self.assertEqual((self.owners(), self.resources(), self.agents()), ({}, [], []))
                self.assertEqual(self.put_away(name)[0], 0)   # 다시 불러도 된다

    def test_cleanup_agent_without_worktree_keeps_what_it_cannot_tell(self):
        far = self.t / "far"
        far.mkdir()

        def folder_left(wt, pair, num):   # git 이 지우다 만 폴더
            sh(self.w, "worktree", "remove", str(wt))
            (wt / "남은 것").mkdir(parents=True)

        def link_left(wt, pair, num):
            sh(self.w, "worktree", "remove", str(wt))
            wt.symlink_to(far)

        def only_registered(wt, pair, num):   # 떨어진 디스크의 워크트리일 수 있다
            shutil.rmtree(str(wt))

        def only_registered_without_record(wt, pair, num):
            sh(self.w, "config", "--remove-section", "devbrew.worktree.agent-" + num)
            shutil.rmtree(str(wt))

        def moved(wt, pair, num):
            sh(self.w, "worktree", "move", str(wt), str(self.t / ("옮긴 " + num)))

        def session_in_pair(wt, pair, num):
            sh(self.w, "worktree", "remove", str(wt))
            self.sessions(pair)

        def text_cell(wt, pair, num):   # 이름이 번호가 아니고 칸에 자리가 없다
            sh(self.w, "worktree", "remove", str(wt))
            L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"][-1].update({"이름": "qg-" + num, "worktree": "agent 격리 worktree"}))

        def two_epics(wt, pair, num):   # 지어 준 이름은 다른 에픽의 산 담당자와 겹칠 수 있다
            sh(self.w, "worktree", "remove", str(wt))
            L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"][-1].update({"이름": "qg-" + num}))
            self.register("qg-%s · A2 · 구현 · - · t" % num)

        def others_seat(wt, pair, num):   # 남의 자리에서 일한 담당자가 돌아왔다 — 그 자리의 기록과 폴더는 아직 일하는 쪽의 것이다
            sh(self.w, "worktree", "remove", str(wt))
            L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].append(
                dict(d["살아 있는 agent"][-1], 이름="qg-" + num, 일="qg 리뷰", worktree=str(wt))))
            L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"][-2].update({"worktree": "-"}))
        by_name = (text_cell, two_epics, others_seat)
        for n, spoil in enumerate((folder_left, link_left, only_registered, only_registered_without_record, moved,
                                    session_in_pair) + by_name):
            with self.subTest(case=spoil.__name__):
                self.sessions()
                num = "d%d" % n
                spoil(*self.worker(num), num)
                self.assertKept(self.all_five(), self.put_away("qg-" + num if spoil in by_name else num), "남김")

    def test_cleanup_agent_name_of_hex_letters_is_not_a_number(self):   # 지어 준 이름일 수 있다 — 그 번호의 워크트리도 기록도 없다
        for name in ("be", "agent-be"):
            for how in ("두 에픽", "글뿐인 칸"):
                with self.subTest(name=name, how=how):
                    self.register("%s · A1 · 조사 · %s · t" % (name, "-" if how == "두 에픽" else "agent 격리 worktree"))
                    if how == "두 에픽":
                        self.register("%s · A2 · 구현 · - · t" % name)
                    self.assertKept(self.all_five(), self.put_away(name), "남김")
                    self.start_over()

    def test_cleanup_agent_number_is_known_by_its_worktree_or_record(self):   # 양성 대조 — 번호는 겹치지 않아 두 줄을 함께 거둔다
        for num, gone in (("be", False), ("ce", True)):
            with self.subTest(gone=gone):
                wt, pair = self.worker(num)
                L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].append(
                    dict(d["살아 있는 agent"][-1], 에픽="A2", worktree="agent 격리 worktree")))
                if gone:
                    sh(self.w, "worktree", "remove", str(wt))
                rc, out = self.put_away(num)
                self.assertEqual((rc, wt.exists(), pair.exists(), self.owners(), self.agents()), (0, False, False, {}, []), out)

    def test_cleanup_agent_with_no_worktree_of_its_own(self):   # 조사만 한 담당자 — 뺄 것은 agent 줄뿐이다
        plain = self.t / "plain"
        plain.mkdir()
        pair = Path(self.pair("a1"))   # 이름만 비슷한 자원 줄은 건드리지 않는다
        resources = self.resources()
        for cell in ("-", plain, self.w):
            with self.subTest(cell=cell):
                self.register("a1 · A1 · 조사 · %s · t" % cell)
                rc, out = self.put_away()
                self.assertEqual((rc, self.agents(), self.resources()), (0, [], resources), out)
        self.assertTrue(pair.exists() and plain.exists())

    def test_cleanup_agent_that_is_nowhere(self):
        wt, pair = self.worker()
        before = self.all_five()
        rc, out = self.put_away("a9")
        self.assertEqual((rc, self.all_five()), (0, before), out)
        self.assertIn("거둘 것 없음", out)

    def test_cleanup_agent_of_another_roadmap_is_kept(self):   # 이 장부에 줄이 없는 번호 — 다른 리더의 담당자다
        for gone in (False, True):
            with self.subTest(gone=gone):
                num = "a%d" % gone
                wt, _pair = self.worker(num)
                self.start_over()
                for epic in ("other/A1", "", "plan/rm/old.md/A1"):
                    self.record("agent-" + num, epic=epic)
                    if gone and wt.exists():
                        sh(self.w, "worktree", "remove", str(wt))
                    self.assertKept(self.all_five(), self.put_away(num), "이 로드맵")
                self.record("agent-" + num, epic=RM + "/A1")
                rc, out = self.put_away(num)
                self.assertEqual((rc, self.owners()), (0, {}), out)

    def test_cleanup_agent_leaves_a_session_worker_on_epic_branch(self):
        for num, rel in (("a1", self.HOME + "/agent-a1"), ("impl-a1", "../epic-a1")):
            with self.subTest(rel=rel):
                wt = self.wt(rel, "-b", "feature/" + num).resolve()
                pair = self.pair(num)
                self.register("%s · A1 · 구현 · %s · t" % (num, wt), "--tmp", pair)
                self.assertKept(self.all_five(), self.put_away(num), "feature/" + num)
        named = self.wt("../named").resolve()   # 이름을 붙인 워크트리는 브랜치를 쥐지 않았어도 이 명령이 지우지 않는다
        self.register("s1 · A1 · 조사 · %s · t" % named)
        self.assertKept(self.all_five(), self.put_away("s1"), "agent 워크트리가 아니다")

    def test_cleanup_agent_takes_copies_inside(self):   # 담당자가 만든 qg 사본과 그 자원 줄도 함께 없어진다
        self.ignore(".claude/")
        wt, pair = self.worker()
        copy = self.inside(wt, "qg-base-x1")
        self.record("qg-base-x1", pid=self.ME)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원", "--cells", "worktree · %s · A1 · qg · t" % copy)
        rc, out = self.put_away()
        self.assertEqual((rc, wt.exists(), pair.exists()), (0, False, False), out)
        self.assertEqual((self.owners(), self.resources(), self.agents()), ({}, [], []))

    def test_cleanup_agent_needs_the_ledger(self):
        self.worker()
        before = self.all_five()
        self.assertKept(before, self.put_away("a1", session=OTHER), rc=5)
        state = self.t / "hc-state"
        marker = L.mpath(self.w, RM).parent / cs.MARKER
        self.sessions(at=1, script="echo %s > '%s'" % (OTHER, marker))   # 판정하는 사이에 다른 세션이 넘겨받았다
        self.assertKept(before, self.put_away(), rc=5)
        self.assertTrue(Path(str(state) + ".calls").exists())

    def test_cleanup_agent_registered_again_meanwhile_is_kept(self):   # 판정하는 사이에 이어 부르기로 했다
        wt, pair = self.worker()
        before = self.all_five()
        again = "'%s' '%s' --root '%s' add --roadmap %s --session %s --section '살아 있는 agent' --cells 'a1 · A1 · qg 리뷰 · - · t2'" % (
            sys.executable, SCRIPTS / "conductor_ledger.py", self.w, RM, SID)
        self.sessions(at=1, script="PYTHONDONTWRITEBYTECODE=1 %s >/dev/null" % again)
        rc, out = self.put_away()
        self.assertEqual((rc, wt.exists(), pair.exists(), [a[4] for a in self.agents()]), (1, True, True, ["t2"]), out)
        self.assertEqual(self.all_five()[1:3], before[1:3])

    def test_cleanup_agent_arguments(self):
        self.worker()
        wt = str(self.w / self.HOME / "agent-a1")
        before = self.all_five()
        for args in (("--agent", ""), ("--agent", " "), ("--agent", "a1", "--unlock"), ("--epic", "A1", "--abandon"), ("--path", wt, "--abandon")):
            with self.subTest(args=args):
                self.assertKept(before, self.cli("cleanup", "--roadmap", RM, "--session", SID, *args), rc=2)
        with redirect_stderr(io.StringIO()):
            for args in (("--agent", "a1", "--path", wt), ("--agent", "a1", "--epic", "A1"), ()):
                with self.assertRaises(SystemExit) as got:
                    self.cli("cleanup", "--roadmap", RM, "--session", SID, *args)
                self.assertEqual(got.exception.code, 2)
        self.assertEqual(self.all_five(), before)

    def test_cleanup_agent_function_returns_its_lines(self):   # 다른 명령이 부른다 — 화면에 내지 않고 예외도 내지 않는다
        wt, _pair = self.worker()
        ledger = L.mpath(self.w, RM)
        good = ledger.read_text(encoding="utf-8")
        for session, spoil, want in ((OTHER, None, 5), (SID, "깨진 글", 3)):
            ledger.write_text(spoil or good, encoding="utf-8")
            out = io.StringIO()
            with redirect_stdout(out):
                rc, lines = L.cleanup_agent(self.w, RM, session, "a1")
            self.assertEqual((rc, len(lines), out.getvalue(), wt.exists()), (want, 1, "", True), lines)
        ledger.write_text(good, encoding="utf-8")
        self.assertEqual(L.cleanup_agent(self.w, RM, SID, "")[0], 2)
        with redirect_stdout(out):
            rc, lines = L.cleanup_agent(self.w, RM, SID, "a1")
        self.assertEqual((rc, out.getvalue(), wt.exists()), (0, "", False))
        self.assertIn(str(wt), lines[0])


    def test_cleanup_agent_puts_the_marker_back_when_git_refuses(self):   # 커밋된 표시 파일은 치우면 바뀐 파일이 된다
        wt, _pair = self.worker()
        (wt / self.KEEP).write_bytes(b"\xff \xea\xb0\x80\r\n")
        (wt / self.KEEP).chmod(0o600)
        sh(wt, "add", "-f", self.KEEP)
        sh(wt, "commit", "-qm", "표시")
        sh(wt, "branch", "marked")
        before, mark = self.all_five(), self.marker(wt)
        self.assertKept(before, self.put_away("a1", "--abandon"), "남김", rc=3)
        self.assertEqual(self.marker(wt), mark)

    def test_cleanup_agent_puts_the_marker_back_when_interrupted(self):
        """git 이 지우는 도중에 끊는다 — git 은 지우기 전에 상태를 보며 fsmonitor 를 부른다. 거기서 멈춰 세운다."""
        wt, _pair = self.marked()
        hook, flag = self.t / "fsmonitor", self.t / "git 이 지우는 중"
        hook.write_text("#!/bin/bash\n[ ! -e '%s' ] || exit 0\ntouch '%s'\nsleep 60\n" % (wt / self.KEEP, flag), encoding="utf-8")
        hook.chmod(0o755)
        before, mark = self.all_five(), self.marker(wt)
        sh(self.w, "config", "core.fsmonitor", str(hook))
        p = subprocess.Popen([sys.executable, str(SCRIPTS / "conductor_ledger.py"), "--root", str(self.w), "cleanup", "--roadmap", RM,
                              "--session", SID, "--agent", "a1", "--abandon"], env=dict(os.environ, PYTHONDONTWRITEBYTECODE="1"),
                             stdout=subprocess.PIPE, stderr=subprocess.STDOUT, encoding="utf-8",
                             # 셸의 `&` 로 띄운 스위트는 SIGINT 를 무시하는 채로 물려준다
                             preexec_fn=lambda: signal.signal(signal.SIGINT, signal.SIG_DFL))
        self.addCleanup(self.stop, p)
        end = time.monotonic() + 120
        while not flag.exists():
            self.assertTrue(p.poll() is None and time.monotonic() < end, "지우기에 닿지 않았다")
            time.sleep(0.02)
        self.assertFalse((wt / self.KEEP).exists())   # 양성 대조 — 지금은 치워져 있다
        p.send_signal(signal.SIGINT)
        self.assertNotEqual(p.wait(60), 0)
        sh(self.w, "config", "--unset", "core.fsmonitor")
        self.assertEqual(self.marker(wt), mark)
        self.assertEqual(self.all_five()[:4], before[:4])

    def test_cleanup_agent_half_removed_keeps_the_rows(self):
        self.ignore(".claude/")
        wt, pair = self.marked()
        stuck = wt / ".claude" / "stuck"
        stuck.mkdir(parents=True)
        (stuck / "x").write_text("x", encoding="utf-8")
        stuck.chmod(0o555)
        self.addCleanup(stuck.chmod, 0o755)
        before, mark = self.all_five(), self.marker(wt)
        rc, out = self.put_away("a1", "--abandon")
        self.assertEqual((rc, (stuck / "x").exists(), pair.exists()), (3, True, True), out)
        self.assertEqual(self.all_five()[1:4], before[1:4])
        self.assertEqual(self.marker(wt), mark)
        half = self.all_five()
        self.assertKept(half, self.put_away("a1", "--abandon"), str(wt))   # 남은 폴더를 두고 줄만 빼지 않는다

    def test_cleanup_agent_whose_folder_got_busy_can_be_called_again(self):
        """워크트리를 지우는 사이에 짝 폴더에서 세션이 열렸다 — 남은 폴더의 줄과 agent 줄이 남고, 다시 부르면 마저 거둔다."""
        wt, pair = self.worker()
        text = json.dumps({"terminals": [{"address": "t9", "cwd": str(pair), "state": "live"}]})
        self.sessions(at=3, script="printf '%%s' '%s' > '%s'" % (text, self.t / "hc-state"))
        rc, out = self.put_away()
        self.assertEqual((rc, wt.exists(), pair.exists()), (3, False, True), out)
        self.assertEqual(([r[1] for r in self.resources()], len(self.agents()), "agent-a1" in self.owners()), ([str(pair)], 1, True))
        self.assertKept(self.all_five(), self.put_away(), "hc t9")
        self.sessions()
        rc, out = self.put_away()
        self.assertEqual((rc, pair.exists(), self.owners(), self.resources(), self.agents()), (0, False, {}, [], []), out)

    def test_cleanup_agent_says_when_the_ledger_cannot_be_written(self):
        wt, _pair = self.worker()
        machine = L.mpath(self.w, RM)
        self.sessions(at=3, script="chmod 555 '%s'" % machine.parent)
        self.addCleanup(machine.parent.chmod, 0o755)
        before = machine.read_bytes()
        rc, out = self.put_away()
        machine.parent.chmod(0o755)
        self.assertEqual((rc, wt.exists(), machine.read_bytes()), (3, False, before), out)
        self.assertIn("장부", out)
        rc, out = self.put_away()   # 다시 부르면 agent 줄과 워크트리 줄을 뺀다
        self.assertEqual((rc, [r[0] for r in self.resources()], self.agents()), (0, ["tmp"], []), out)
        self.cli("cleanup", "--roadmap", RM, "--session", SID, "--epic", "A1")   # 없는 폴더의 줄은 에픽 정리가 뺀다
        self.assertEqual(self.resources(), [])

    def test_cleanup_path_keeps_agent_worktree_with_leftovers(self):
        self.ignore(".claude/", self.KEEP)
        spoils = ((lambda wt: (wt / self.KEEP).write_text("x", encoding="utf-8"), self.KEEP), (self.result, "qg 결과"))
        for n, (spoil, word) in enumerate(spoils):
            for nested in (False, True):
                with self.subTest(word=word, nested=nested):
                    outer = wt = self.worker("a%d%d" % (n, nested))[0]
                    if nested:
                        outer = self.wt("%s/epic-%d" % (self.HOME, n))
                        wt = self.inside(outer, "agent-ff%d" % n)
                    self.lock(wt, self.dead if nested else self.ME)   # 바깥 것의 산 잠금은 --unlock 이 푼다
                    spoil(wt)
                    before = self.all_five()
                    for extra in ((), ("--unlock",)):   # 앞의 것은 잠금 때문에도 남는다
                        self.assertKept(before, self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(outer), *extra), word)
                    self.assertKept(before, self.cli("cleanup-check", "--path", str(outer)), word)
        wt = self.wt(self.HOME + "/agent-ee", "-b", "feature/a1")   # 거둔 결과는 남기지 않는다
        self.result(wt, archived=True)
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(wt))
        self.assertEqual((rc, wt.exists()), (0, False), out)

    def test_cleanup_epic_keeps_live_agents_folder(self):
        self.sessions()
        base = Path(self.pair("a1-plan")).parent
        (base / "a1-plan").mkdir()
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원", "--cells", "tmp · %s · A1 · 계획 · t" % (base / "a1-plan"))
        planner, by_record, by_gone, finished = (Path(self.pair(n)) for n in ("a1-planner", "넷".encode("utf-8").hex(), "w5", "w6"))
        wt = self.wt("../epic-a1", "-b", "feature/a1").resolve()
        self.register("a1-plan · A1 · 계획 · %s · t" % wt, "--tmp", str(by_record))
        gone = self.wt(self.HOME + "/agent-c1")
        self.register("c1 · A2 · 구현 · - · t", "--tmp", str(by_gone))   # 다른 에픽의 담당자이고 워크트리는 먼저 사라졌다
        sh(self.w, "worktree", "remove", str(gone))
        done = self.wt(self.HOME + "/agent-c2")
        self.record("agent-c2", created="2100-01-01T00:00:00Z", purpose="구현", tmp=finished)   # agent 줄이 없다 — 돌아왔다
        kept = sorted(base.iterdir())
        self.assertEqual((len(kept), {planner, by_record, by_gone, finished} - set(kept)), (6, set()))
        for live, left in (("a1-plan", kept), ("c1", [by_gone])):   # 산 줄이 다른 에픽의 것뿐이면 그의 기록이 대는 폴더만 남는다
            rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--epic", "A1")
            self.assertEqual((rc, sorted(base.iterdir())), (1, left), out)
            self.assertEqual(sorted(r[1] for r in self.resources() if r[0] == "tmp"), sorted(map(str, left)))
            self.assertTrue(all(live in l.replace(str(base), "") for l in out.splitlines() if l.startswith("건너뜀")), out)
            L.update(self.w, RM, SID, lambda d: d.update({"살아 있는 agent": [r for r in d["살아 있는 agent"] if r["이름"] == "c1"]}))
        self.assertTrue(done.exists())
        L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].clear())
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--epic", "A1")
        self.assertEqual((rc, list(base.iterdir())), (0, []), out)

    def test_cleanup_epic_keeps_folders_when_records_cannot_be_read(self):
        pair = Path(self.pair("w1"))
        config = self.w / ".git" / "config"
        good = config.read_text(encoding="utf-8")
        self.register("a1 · A2 · 구현 · - · t")   # 다른 에픽의 담당자 — 그의 기록이 어느 폴더를 대는지 봐야 한다
        for text in (good + "\n[devbrew \"worktree.agent-a1\"]\n\ttmp = w1\n", good + "\n[깨진\n"):
            config.write_text(text, encoding="utf-8")
            rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--epic", "A1")
            self.assertEqual((rc, pair.exists()), (1, True), out)
            self.assertTrue(any(l.startswith("건너뜀") and str(pair) in l for l in out.splitlines()), out)
        config.write_text(good, encoding="utf-8")
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--epic", "A1")
        self.assertEqual((rc, pair.exists()), (0, False), out)


class AtStart(Seats):
    """세션의 첫 맞추기가 부르는 둘 — `adopt_worktrees` 는 없는 것만 더하고, `settle_resources` 는 없어진 것이 확인된 줄만 뺀다."""

    def rows_only(self, *cells):
        """워크트리를 찾지 않던 때에 적힌 agent 줄들."""
        L.update(self.w, RM, SID, lambda d: d["살아 있는 agent"].extend(L.split_cells("살아 있는 agent", c) for c in cells))

    def adopt(self):
        return L.adopt_worktrees(self.w, RM, SID)

    def settle(self):
        return L.settle_resources(self.w, RM, SID)

    def test_adopt_writes_what_registering_would(self):
        wt, far = self.wt(self.HOME + "/agent-a1"), self.wt("../에픽 자리", "-b", "feature/a1").resolve()
        self.rows_only("a1 · A1 · qg 리뷰 · - · t", "impl · A2 · 구현 · %s · t" % far)
        self.assertEqual(self.adopt(), [])
        self.assertEqual(self.resources(), [("worktree", str(wt), "A1", "qg 리뷰"), ("worktree", str(far), "A2", "구현")])
        self.assertEqual([r[3] for r in self.agents()], [str(wt), str(far)])
        self.assertEqual({(o["epic"], o["purpose"], o.get("pid"), o.get("tmp")) for o in self.owners().values()},
                         {("rm/A1", "qg 리뷰", None, None), ("rm/A2", "구현", None, None)})
        before = (self.resources(), self.agents(), self.owners())
        self.assertEqual(self.adopt(), [])
        self.assertEqual((self.resources(), self.agents(), self.owners()), before)

    def test_adopt_leaves_a_record_as_it_is(self):
        """기록이 이미 있으면 어느 칸도 고치지 않는다 — 남기는 일도, 산 번호도, 짝 폴더도."""
        for n, (purpose, work, pid) in enumerate((("구현", "qg 리뷰", self.dead), ("에픽", "qg 리뷰", self.dead), ("qg 리뷰", "qg 리뷰", "4242"),
                                                  ("qg 리뷰", "구현", "4242"), ("", "qg 리뷰", self.dead))):
            with self.subTest(purpose=purpose, work=work):
                num = "a%d" % n
                wt = self.wt("%s/agent-%s" % (self.HOME, num))
                before = self.own(wt, epic="rm/A1", purpose=purpose, session="s-old", pid=pid, tmp="/t/a")
                self.rows_only("%s · A1 · %s · - · t" % (num, work))
                self.assertEqual(self.adopt(), [])
                self.assertEqual(self.owners()["agent-" + num], before)
                self.assertEqual(self.resources()[-1], ("worktree", str(wt), "A1", work))

    def test_adopt_does_not_take_what_is_not_this_roadmaps(self):
        """다른 로드맵의 기록 · 다른 담당자의 번호 · 오래된 기록 · 이미 줄이 있는 자리 — 줄도 기록도 더하지 않는다."""
        other, nobody, old, known = (self.wt("%s/agent-%s" % (self.HOME, n)) for n in ("a1", "a2", "a3", "a4"))
        self.own(other, epic="other/A1", purpose="qg 리뷰", pid="4242")
        self.own(old, epic="rm/A1", purpose="구현", created="2001-01-01T00:00:00Z")
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원", "--cells", "worktree · %s/ · A1 · 리더의 줄 · t" % known)
        self.rows_only("a1 · A1 · qg 리뷰 · - · t", "cc · A1 · qg 리뷰 · %s · t" % nobody, "a3 · A1 · qg 리뷰 · - · t", "a4 · A1 · qg 리뷰 · - · t",
                       "far · A1 · 구현 · srv:%s · t" % nobody, "words · A1 · 구현 · agent 격리 worktree · t")
        before = (self.resources(), self.agents(), self.owners())
        self.assertEqual(self.adopt(), [])
        self.assertEqual((self.resources(), self.agents(), self.owners()), before)

    def test_adopt_says_when_it_cannot_tell(self):
        wt = self.wt(self.HOME + "/agent-a1")
        self.own(wt, epic="rm/A1", purpose="qg 리뷰", created="언제인지 모름")
        self.rows_only("a1 · A1 · qg 리뷰 · - · t")
        before = (self.resources(), self.agents(), self.owners())
        said = self.adopt()
        self.assertEqual((len(said), str(wt) in said[0]), (1, True), said)
        self.assertEqual((self.resources(), self.agents(), self.owners()), before)

    def test_adopt_goes_on_after_a_seat_it_cannot_read(self):
        """한 자리에서 오류가 나도 앞서 모은 까닭과 뒤의 자리를 잃지 않는다."""
        first, second, third, hidden = (self.wt("%s/agent-%s" % (self.HOME, n)) for n in ("a1", "a2", "a3", "a4"))
        self.own(first, epic="rm/A1", purpose="qg 리뷰", created="언제인지 모름")
        link = self.t / "링크"
        link.symlink_to(self.w)
        listed = str(link / self.HOME / "agent-a2")
        (self.w / ".git" / "worktrees" / "agent-a2" / "gitdir").write_text(listed + "/.git\n", encoding="utf-8")   # 링크를 지나는 표기
        box = self.t / "닫힌 폴더"
        box.mkdir()
        sh(self.w, "worktree", "move", str(hidden), str(box / "agent-a4"))
        self.rows_only(*("a%d · A1 · 구현 · - · t" % n for n in (1, 2, 3)))
        box.chmod(0)   # 다른 워크트리의 자리를 확인할 수 없다
        self.addCleanup(box.chmod, 0o755)
        said = self.adopt()
        self.assertEqual([str(first) in said[0], listed in said[1], len(said)], [True, True, 2], said)
        self.assertEqual([r[1] for r in self.resources()], [str(third)])
        self.assertEqual(self.owners()["agent-a3"]["purpose"], "구현")
        self.assertNotIn("agent-a2", self.owners())

    def test_adopt_names_the_work_that_keeps_the_seat(self):
        """한 자리를 여러 줄이 가리키면 거두기가 지우지 않을 일로 적는다."""
        for n, works in enumerate((("qg 리뷰", "구현"), ("구현", "qg 리뷰"), ("qg 리뷰", "조사"), ("조사", "계획 2"))):
            with self.subTest(works=works):
                num = "a%d" % n
                wt = self.wt("%s/agent-%s" % (self.HOME, num))
                self.rows_only("%s · A1 · %s · - · t" % (num, works[0]), "w%d · A1 · %s · %s · t" % (n, works[1], wt))
                self.assertEqual(self.adopt(), [])
                self.assertEqual(self.owners()["agent-" + num]["purpose"], works[1] if works[0] in ("qg 리뷰", "조사") else works[0])
                self.assertEqual(sum(r[1] == str(wt) for r in self.resources()), 1)

    def test_settle_drops_only_what_is_gone_from_our_places(self):
        home, files = self.w / self.HOME, L.mpath(self.w, RM).parent / "files"
        gone = self.pair("a1")
        shutil.rmtree(gone)
        listed, recorded = self.wt(self.HOME + "/agent-b1"), self.wt(self.HOME + "/agent-b2")
        shutil.rmtree(str(listed))   # 등록은 남았다
        self.own(recorded, epic="rm/A1", purpose="qg 리뷰", tmp=self.pair("b2"))
        sh(self.w, "worktree", "remove", str(recorded))   # 기록은 남았다
        stands, empty = self.wt(self.HOME + "/agent-b3"), Path(self.pair("b3"))
        plain = home / "agent-b4"   # 등록이 없는 폴더
        plain.mkdir()
        (home / "agent-b5").symlink_to(self.t / "떨어진 디스크" / "b5")
        drop = ["worktree · %s/agent-c1 · A1 · qg 리뷰 · t" % home, "worktree · %s/agent-c1/%s/qg-base-x · A1 · 사본 · t" % (home, self.HOME)]
        keep = ["worktree · %s · A1 · - · t" % p for p in (
            listed, recorded, stands, plain, home / "agent-b5", home / "e1", home / "agent-리뷰", self.t / "agent-c1", "srv:%s/agent-c1" % home,
            "~/agent-c1", "%s/x/../agent-c1" % home, self.HOME + "/agent-c1")]
        keep += ["%s · %s · A1 · - · t" % row for row in (
            ("tmp", files / "relay" / "x"), ("tmp", files / "tmp" / "x" / "y"), ("tmp", files.parent.parent / "other" / "files" / "tmp" / "x"),
            ("tmp", "/x/t"), ("report", files / "tmp" / "x"), ("relay", "%s/agent-c1" % home))]
        keep.append("tmp · /x/loose · - · - · t")   # 에픽이 없지만 폴더도 없다 — 치울 것이 없다
        for cells in drop + keep:
            self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원", "--cells", cells)
        before = self.resources()
        self.assertEqual(self.settle(), [])
        self.assertEqual(set(before) - set(self.resources()), {("tmp", gone, "A1", "-")} | {tuple(c.split(" · ")[:4]) for c in drop})
        self.assertTrue(empty.is_dir() and stands.is_dir() and plain.is_dir())

    def test_settle_keeps_what_it_cannot_look_at(self):
        """볼 수 없는 폴더 안의 자리는 없어졌는지 모른다 — 줄을 두고 말한다."""
        home = self.w / self.HOME
        home.mkdir(parents=True)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원", "--cells", "worktree · %s/agent-c1/x · A1 · - · t" % home)
        (home / "agent-c1").mkdir()
        (home / "agent-c1").chmod(0)
        self.addCleanup((home / "agent-c1").chmod, 0o755)
        before = self.resources()
        said = self.settle()
        self.assertEqual((len(said), "%s/agent-c1/x" % home in said[0], self.resources()), (1, True, before), said)
        (home / "agent-c1").chmod(0o755)
        self.assertEqual((self.settle(), self.resources()), ([], []))

    def test_settle_lists_the_folders_without_an_epic(self):
        rc, out = self.cli("resource-dir", "--roadmap", RM, "--session", SID, "--kind", "tmp", "--name", "x")
        self.assertEqual(rc, 0, out)
        loose, _own = out.strip(), self.pair("a1")
        before = self.resources()
        for _ in range(2):
            self.assertEqual(self.settle(), ["남김 — 에픽이 적히지 않은 임시 폴더: %s" % loose])
        self.assertEqual(self.resources(), before)
        shutil.rmtree(loose)
        self.assertEqual((self.settle(), self.resources()), ([], before[1:]))

    def test_settle_looks_again_before_it_writes(self):
        """판정한 뒤 장부를 고치기 전에 생긴 폴더의 줄은 남는다 — 명령은 줄을 먼저 적고 폴더를 만든다."""
        folder = Path(self.pair("a1"))
        folder.rmdir()
        before = self.resources()
        last = "sys.exit(L.main(sys.argv[4:]))"
        self.assertEqual(LEDGER_CHILD.count(last), 1)
        code = LEDGER_CHILD.replace(last, "print(L.settle_resources(*sys.argv[4:]))")
        fd = os.open(str(L.mpath(self.w, RM).parent), os.O_RDONLY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            p = subprocess.Popen([sys.executable, "-c", code, str(SCRIPTS), "600", "say", str(self.w), RM, SID], encoding="utf-8",
                                 stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
            self.addCleanup(self.stop, p)
            self.assertEqual(p.stderr.readline(), "ready\n")
            p.stdin.write("\n")
            p.stdin.flush()
            self.assertEqual(p.stderr.readline(), "waiting\n")   # 판정을 마치고 장부를 고치려 한다
            folder.mkdir()
        finally:
            os.close(fd)
        self.assertEqual(p.communicate() + (p.returncode,), ("[]\n", "", 0))
        self.assertEqual(self.resources(), before)

    def test_only_the_holder_writes(self):
        self.wt(self.HOME + "/agent-a1")
        self.rows_only("a1 · A1 · qg 리뷰 · - · t")
        shutil.rmtree(self.pair("z"))
        before = (self.resources(), self.agents())
        said = L.adopt_worktrees(self.w, RM, "s-other")
        self.assertTrue(said and "장부에 적지 못했다" in said[0], said)
        with self.assertRaises(L.Fail):
            L.settle_resources(self.w, RM, "s-other")
        self.assertEqual((self.resources(), self.agents()), before)


class RemoteRows(Repo):   # E3 계획 2 AC10 · AC14 — 경로 칸이 `<서버>:<경로>` 인 줄(설계 §2.4)
    FAR = "srv1:/home/u/r/wt/a1"
    add_wt = Resources.add_wt

    def test_remote_rows_are_added_and_dropped(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                           "--cells", "worktree · %s · A1 · 계획 · t" % self.FAR)
        self.assertEqual(rc, 0, out)
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                           "--cells", "plan-a1 · A1 · 계획 · %s · t" % self.FAR)
        self.assertEqual(rc, 0, out)
        m = L.load(self.w, RM)
        self.assertEqual([r["경로"] for r in m["자원"]], [self.FAR])
        self.assertEqual([r["worktree"] for r in m["살아 있는 agent"]], [self.FAR])
        self.assertIn(self.FAR, self.cli("resources", "--roadmap", RM)[1])
        self.assertEqual(self.cli("live-agent", "--roadmap", RM, "--epic", "A1", "--work", "계획")[0], 0)
        self.assertEqual(self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "자원",
                                  "--where", "경로=" + self.FAR)[0], 0)
        self.assertEqual(self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                                  "--where", "이름=plan-a1")[0], 0)
        m = L.load(self.w, RM)
        self.assertEqual((m["자원"], m["살아 있는 agent"]), ([], []))

    def test_cleanup_never_touches_this_machine_for_a_remote_row(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        p = self.add_wt("wt-far", "feature/a1")   # 이 기계의 진짜 worktree — 원격 줄의 경로 부분과 같은 글자
        far = "srv1:%s" % p
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                 "--cells", "worktree · %s · A1 · 계획 · t" % far)
        for extra in ((), ("--roadmap", RM)):
            rc, out = self.cli("cleanup-check", *extra, "--path", far)
            self.assertEqual(rc, 2, out)
            self.assertIn("worktree 가 아니다", out)
            self.assertNotIn("지워도 된다", out)
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", far)
        self.assertEqual(rc, 2, out)
        self.assertTrue(p.is_dir())
        self.assertIn(str(p.resolve()), sh(self.w, "worktree", "list", "--porcelain"))
        self.assertEqual([r["경로"] for r in L.load(self.w, RM)["자원"]], [far])   # 줄은 drop 이 뺀다
        # 양성 대조 — 같은 worktree 를 이 기계의 경로로 주면 지운다(위 단언이 「아무것도 안 지우는 명령」 을 잰 것이 아니다)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                 "--cells", "worktree · %s · A1 · 계획 · t" % p)
        rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(p))
        self.assertEqual(rc, 0, out)
        self.assertFalse(p.exists())
        self.assertEqual([r["경로"] for r in L.load(self.w, RM)["자원"]], [far])   # 원격 줄은 이 기계의 같은 경로 worktree 를 거둬도 남는다


class Audit(unittest.TestCase):
    def test_handoff_section_and_after_review(self):
        body = ("## 요약\n\n가\n\n## 통합 리뷰 인계\n\n- 이 PR 이 고침: x\n- R3 이 고침: y\n\n## 기타\n\n"
                "- 리뷰 뒤 반영(리뷰 라운드를 거치지 않았다): 오타\n")
        self.assertEqual(L.handoff_section(body), ["- 이 PR 이 고침: x", "- R3 이 고침: y"])
        self.assertEqual(L.after_review_lines(body), ["- 리뷰 뒤 반영(리뷰 라운드를 거치지 않았다): 오타"])
        self.assertEqual(L.handoff_section("본문만"), [])

    def test_carried(self):
        recv = ("# r\n\n## 번호 대조\n\n| 번호 | 반영/기각 | 자리 |\n|---|---|---|\n| C1 | 반영 | §1 |\n\n"
                "## Acceptance Criteria\n\n- AC1 qg 범위 입력(로드맵 시작 커밋부터)을 받는다\n\n## 미룸\n\n없음\n")
        self.assertTrue(L.carried("qg 범위 입력(로드맵 시작 커밋부터) · 「문서 경로」 정의", recv))
        self.assertFalse(L.carried("전혀 다른 넘김 항목이 여기 있다 길게", recv))

    def test_version_gap(self):
        d = Path(tempfile.mkdtemp())
        try:
            (d / "p").mkdir()
            subprocess.run(["git", "init", "-q", str(d)], env=ENV, check=True)
            (d / "p" / "plugin.json").write_text('{"name": "spec-distill", "version": "7.3.0"}', encoding="utf-8")
            sh(d, "add", "-A")
            sh(d, "commit", "-qm", "x")
            inst = d / "installed.json"
            inst.write_text('{"name": "spec-distill", "version": "5.3.0"}', encoding="utf-8")
            self.assertIn("옛 판", L.version_gap(d, inst))
            inst.write_text('{"name": "spec-distill", "version": "7.3.0"}', encoding="utf-8")
            self.assertIsNone(L.version_gap(d, inst))
        finally:
            shutil.rmtree(str(d))


class PrHandoffs(Repo):
    def test_no_gh_stops_without_fallback(self):
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = str(self.t)  # gh 없는 PATH — git 은 절대경로로 부른다
        try:
            rc, out = self.cli("pr-handoffs", "--roadmap", RM, "--epic", "A1")
        finally:
            os.environ["PATH"] = old
        self.assertEqual(rc, 3, out)
        self.assertIn("PR 인계를 읽지 못했다 — " + L.gh_repo.STOP_NO_GH, out)
        self.assertNotIn("설계문서 `## 미룸`", out)

    def test_gh_stub(self):
        self.gh_origin()
        stub = self.t / "bin"
        stub.mkdir()
        (stub / "pr.json").write_text(json.dumps([{"number": 5, "state": "OPEN",
                                                   "body": "## 통합 리뷰 인계\n\n- R2 가 고침: z\n"}]), encoding="utf-8")
        (stub / "gh").write_text("#!/bin/sh\nprintf '%%s\\n' \"$@\" > '%s'\ncat '%s'\n" % (stub / "args", stub / "pr.json"),
                                 encoding="utf-8")
        (stub / "gh").chmod(0o755)
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = str(stub) + os.pathsep + old
        try:
            rc, out = self.cli("pr-handoffs", "--roadmap", RM, "--epic", "A1")
        finally:
            os.environ["PATH"] = old
        self.assertEqual(rc, 0, out)
        self.assertIn("#5", out)
        self.assertIn("- R2 가 고침: z", out)
        args = (stub / "args").read_text(encoding="utf-8").splitlines()
        self.assertEqual(args[-2:], ["-R", "github.com/me/r"], args)
        self.assertEqual(args[:6], ["pr", "list", "--state", "all", "--head", "feature/a1"], args)

    def test_gh_stop_is_fail_3_with_its_sentence(self):
        from unittest import mock
        stop = "gh 인증이 안 됐다 — gh auth login --hostname github.com 를 돈다"
        with mock.patch.object(L.gh_repo, "gh_json", side_effect=L.gh_repo.GhStop(stop)), \
                mock.patch.object(L.gh_repo, "gh_exe", return_value="/x/gh"):
            rc, out = self.cli("pr-handoffs", "--roadmap", RM, "--epic", "A1")
        self.assertEqual(rc, 3, out)
        self.assertIn("PR 인계를 읽지 못했다 — " + stop, out)

    def _audit_with_gh(self, prs):
        self.gh_origin()
        stub = self.t / "bin"
        stub.mkdir()
        (stub / "pr.json").write_text(json.dumps(prs), encoding="utf-8")
        (stub / "gh").write_text("#!/bin/sh\ncat '%s'\n" % (stub / "pr.json"), encoding="utf-8")
        (stub / "gh").chmod(0o755)
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = str(stub) + os.pathsep + old
        try:
            return self.cli("audit", "--roadmap", RM, "--epic", "A1")
        finally:
            os.environ["PATH"] = old

    def test_audit_with_unreadable_status_is_not_all_clear(self):
        rc, out = self._audit_with_gh([])  # 이 fixture 는 brief 가 없어 상태 계산에 셀 수 없는 것이 있다
        self.assertEqual(rc, 0, out)
        self.assertIn("셀 수 없음", out)
        self.assertNotIn("감사 후보 없음", out)

    def test_audit_lists_after_review_lines(self):
        rc, out = self._audit_with_gh([{"number": 7, "state": "OPEN", "body": "- 리뷰 뒤 반영(리뷰 라운드를 거치지 않았다): 오타\n"}])
        self.assertEqual(rc, 0, out)
        self.assertIn("리뷰 뒤 반영 1개", out)


TABLE = "## 번호 대조\n\n| 번호 | 반영/기각 | 자리 |\n|---|---|---|\n%s\n"


class AuditReadFailures(unittest.TestCase):
    """읽지 못한 것은 「없음」이 아니라 「셀 수 없음」이다."""
    def run_audit(self, docs, report=None, prs=None):
        from unittest import mock
        block = {"id": "A1", "stage": "설계 중", "tip": "abc", "specs": list(docs), "branches": ["b1"]}
        rep = report or {"blocks": [block], "handoffs": []}
        buf = io.StringIO()
        with mock.patch.object(L, "_status", return_value=rep), \
                mock.patch.object(L, "_doc", side_effect=lambda r, b, p: docs.get(p)), \
                mock.patch.object(L, "_prs", return_value=prs if prs is not None else []), \
                mock.patch.object(L, "_epic_rows", return_value=[]), \
                redirect_stdout(buf):
            rc = L.main(["--root", ".", "audit", "--roadmap", "r.md", "--epic", "A1"])
        return rc, buf.getvalue()

    def test_unreadable_spec_is_not_none(self):
        rc, out = self.run_audit({"s.md": None})
        self.assertEqual(rc, 0)
        self.assertIn("셀 수 없음", out)
        self.assertNotIn("감사 후보 없음", out)

    def test_nothing_found_when_all_read(self):
        rc, out = self.run_audit({"s.md": "# 설계\n"})
        self.assertIn("감사 후보 없음", out)

    def test_unknown_stage_is_unreadable(self):
        rep = {"blocks": [{"id": "A1", "stage": "알 수 없음", "reason": "기본 브랜치를 못 읽었다", "specs": []}],
               "handoffs": []}
        rc, out = self.run_audit({}, report=rep)
        self.assertIn("셀 수 없음", out)
        self.assertNotIn("감사 후보 없음", out)

    def test_rejected_count_is_exact(self):
        two = TABLE % "| C1 | 기각 | 이유 가 |\n| C2 | 기각 | 이유 나 |"
        _rc, out = self.run_audit({"s.md": two})
        self.assertIn("기각한 번호(s.md) 2개", out)
        self.assertNotIn("받지 않기로 한", out)
        multi = TABLE % "| C1 · C2 | 기각 | 이유 |"
        _rc, out = self.run_audit({"s.md": multi})
        self.assertIn("기각한 번호(s.md) 2개", out)
        zero = TABLE % "| C1 | 반영 | §1 |"
        _rc, out = self.run_audit({"s.md": zero})
        self.assertNotIn("기각한 번호", out)
        self.assertIn("감사 후보 없음", out)

    def test_unreadable_handoff_state_and_unreadable_receiver_doc_are_reported(self):
        hs = [{"giver": "A2", "spec": "g.md", "item": "넘긴 항목입니다 길게 길게", "receiver": "A1",
               "state": "셀 수 없음", "basis": "A1 지휘 기록 읽기 불가"}]
        block = {"id": "A1", "stage": "설계 중", "tip": "abc", "specs": ["s.md"], "branches": []}
        _rc, out = self.run_audit({"s.md": "# 설계\n"}, report={"blocks": [block], "handoffs": hs})
        self.assertIn("줄어든 넘김 의심(셀 수 없음)", out)
        hs[0]["state"] = "열림"
        _rc, out = self.run_audit({"s.md": None}, report={"blocks": [block], "handoffs": hs})
        self.assertIn("받는 쪽 설계문서를 읽지 못했다", out)

    def test_unreadable_handoff_shown_even_without_receiver_specs(self):
        hs = [{"giver": "A2", "spec": "g.md", "item": "항목", "receiver": "A1", "state": "셀 수 없음", "basis": "읽기 불가"}]
        block = {"id": "A1", "stage": "준비", "specs": [], "branches": []}
        _rc, out = self.run_audit({}, report={"blocks": [block], "handoffs": hs})
        self.assertIn("줄어든 넘김 의심(셀 수 없음)", out)
        self.assertNotIn("감사 후보 없음", out)

    def test_unknown_reasons_block_the_all_clear(self):
        block = {"id": "A1", "stage": "설계 중", "tip": "abc", "specs": ["s.md"], "branches": []}
        _rc, out = self.run_audit({"s.md": "# 설계\n"}, report={"blocks": [block], "handoffs": [],
                                                                "unknown_reasons": ["A2 미룸 표 셀 수 없음"]})
        self.assertIn("A2 미룸 표 셀 수 없음", out)
        self.assertNotIn("감사 후보 없음", out)

    def test_shrunk_handoff_is_listed(self):
        hs = [{"giver": "A2", "spec": "g.md", "item": "전혀 다른 넘김 항목이 여기 있다 길게", "receiver": "A1",
               "state": "열림", "basis": ""}]
        block = {"id": "A1", "stage": "설계 중", "tip": "abc", "specs": ["s.md"], "branches": []}
        _rc, out = self.run_audit({"s.md": "# 설계\n"}, report={"blocks": [block], "handoffs": hs})
        self.assertIn("줄어든 넘김 의심 1개", out)

    def test_status_failure_is_rc3_not_missing_epic(self):
        from unittest import mock
        buf = io.StringIO()
        rep = {"blocks": [], "exit": 3, "unknown_reasons": ["기본 브랜치를 못 읽었다"], "format_errors": []}
        with mock.patch.object(L.subprocess, "run") as run, redirect_stdout(buf):
            run.return_value = mock.Mock(stdout=json.dumps(rep), stderr="", returncode=3)
            rc = L.main(["--root", ".", "audit", "--roadmap", "r.md", "--epic", "A1"])
        self.assertEqual(rc, 3)
        self.assertIn("기본 브랜치를 못 읽었다", buf.getvalue())
        self.assertNotIn("로드맵에 없다", buf.getvalue())


class VersionReport(unittest.TestCase):
    def check(self, inst, repo):
        d = Path(tempfile.mkdtemp())
        try:
            subprocess.run(["git", "init", "-q", str(d)], env=ENV, check=True)
            if repo is not None:
                (d / "plugin.json").write_text(repo, encoding="utf-8")
            sh(d, "add", "-A")
            (d / "installed.json").write_text(inst, encoding="utf-8")
            return L.version_report(d, d / "installed.json")
        finally:
            shutil.rmtree(str(d))

    def test_forms(self):
        def mk(v):
            return json.dumps({"name": "p", "version": v})
        self.assertEqual(self.check(mk("7.3.1-rc1"), mk("7.3.1"))[0], 0)
        self.assertEqual(self.check(mk("v7.3.0"), mk("7.3.0"))[0], 0)
        for inst, repo in [("7.3", "7.3.0"), ("7.3.0", "7.3")]:  # 숫자 셋을 못 뽑으면 비교하지 않는다
            rc, msg = self.check(mk(inst), mk(repo))
            self.assertEqual(rc, 1, (inst, repo))
            self.assertIn("판을 비교하지 못했다", msg)
        rc, msg = self.check(mk("7.3.0"), mk("7.3.1"))
        self.assertEqual(rc, 1)
        self.assertIn("옛 판", msg)
        rc, msg = self.check(mk("7.9.0"), mk("7.10.0"))  # 정수로 비교한다
        self.assertEqual(rc, 1)
        self.assertIn("옛 판", msg)
        rc, msg = self.check(mk("8.0.0"), mk("7.3.1"))
        self.assertEqual(rc, 0)
        self.assertIn("새 판", msg)

    def test_plugin_json_under_non_ascii_folder(self):
        # git 의 core.quotePath 를 켠 레포 — 영어가 아닌 글자가 든 폴더의 plugin.json 도 읽어 판을 견준다.
        d = Path(tempfile.mkdtemp())
        try:
            subprocess.run(["git", "init", "-q", str(d)], env=ENV, check=True)
            sh(d, "config", "core.quotePath", "true")
            (d / "플러그인").mkdir()
            (d / "플러그인" / "plugin.json").write_text(json.dumps({"name": "p", "version": "7.3.1"}), encoding="utf-8")
            sh(d, "add", "-A")
            (d / "installed.json").write_text(json.dumps({"name": "p", "version": "7.3.0"}), encoding="utf-8")
            rc, msg = L.version_report(d, d / "installed.json")
        finally:
            shutil.rmtree(str(d))
        self.assertEqual(rc, 1, msg)
        self.assertIn("옛 판", msg)

    def test_uncomparable_is_never_ok(self):
        ok = json.dumps({"name": "p", "version": "1.0.0"})
        for inst, repo in [(json.dumps({"version": "1.0.0"}), ok), ("[]", ok),
                           (json.dumps({"name": "p", "version": "dev"}), ok),
                           (ok, json.dumps({"name": "p", "version": "x"})), (ok, "{깨짐")]:
            rc, msg = self.check(inst, repo)
            self.assertEqual(rc, 1, (inst, repo, msg))
            self.assertIn("판을 비교하지 못했다", msg)

    def test_no_tracked_source_is_ok_line(self):
        rc, msg = self.check(json.dumps({"name": "p", "version": "1.0.0"}), None)
        self.assertEqual(rc, 0)
        self.assertIn("플러그인 소스가 없다", msg)


OID1, OID2, OID3, MOID = "1" * 40, "2" * 40, "3" * 40, "abcdef0123456789abcdef0123456789abcdef01"


def gh_pr(number, state, oid, cross, merge=None, head="feature/a1", base="trunk"):
    return {"number": number, "state": state, "headRefName": head, "headRefOid": oid, "isCrossRepository": cross,
            "baseRefName": base, "mergeCommit": {"oid": merge} if merge else None}


class PrRefresh(Repo):
    """ledger pr-refresh — head 이름의 PR 을 모두 받아 그 브랜치의 PR 캐시 줄을 통째로 바꾼다(AC17 · §4)."""
    THREE = [gh_pr(7, "MERGED", OID1, False, MOID), gh_pr(8, "MERGED", OID2, True, MOID.replace("a", "b"), base="dev"),
             gh_pr(9, "OPEN", OID3, False)]

    def setUp(self):
        super().setUp()
        self.calls = []
        self.answers = {}
        self.stop = None
        self.views = {}
        self.viewed = []

    def fake_pr_list(self, cwd, branch, limit=100):
        self.calls.append((cwd, branch, limit))
        if self.stop:
            raise L.gh_repo.GhStop(self.stop)
        items = list(self.answers.get(branch, []))[:limit]
        return items, len(items) >= limit

    def fake_pr_view(self, cwd, number):
        self.viewed.append(number)
        return dict(self.views[number])

    def refresh(self, *extra, session=SID):
        from unittest import mock
        with mock.patch.object(L.gh_repo, "pr_list", self.fake_pr_list), \
                mock.patch.object(L.gh_repo, "pr_view", self.fake_pr_view):
            return self.cli("pr-refresh", "--roadmap", RM, "--session", session, *extra)

    def rows(self):
        return cs.load(L.mpath(self.w, RM), RM)["PR"]

    def test_pr_commands_carry_exit_3_reason(self):   # b1 1g — 상태 보고 3 의 사유를 pr-* 출력에 싣는다
        from unittest import mock
        notice = "[spec-distill] 알림: 상태 보고가 검사 불가(3)로 끝났다 — 번호 대조 검사 불가 — x · 형식 오류 y"
        block = {"id": "A1", "kind": "bundle", "stage": "준비", "branch": "feature/a1", "branches": ["feature/a1"],
                 "branch_states": []}
        three = {"exit": 3, "blocks": [block], "unknown_reasons": ["번호 대조 검사 불가 — x"], "format_errors": ["형식 오류 y"]}
        self.assertEqual(L.status_notice(three), [notice.split("알림: ", 1)[1]])
        self.assertEqual(L.status_notice(dict(three, exit=0)), [])
        self.assertEqual(L.status_notice({"exit": 3, "blocks": [block]}), ["상태 보고가 검사 불가(3)로 끝났다 — 이유 없음"])
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.answers["feature/a1"] = []
        self.views[7] = gh_pr(7, "OPEN", OID1, False)
        with mock.patch.object(L, "_status", return_value=three):
            rc, out = self.refresh("--epic", "A1")
            self.assertIn(notice, out)
        with mock.patch.object(L, "_status", return_value=three), mock.patch.object(L, "_gh"), \
                mock.patch.object(L, "_prs", return_value=[]):
            rc, out = self.cli("pr-handoffs", "--roadmap", RM, "--epic", "A1")
            self.assertIn(notice, out)
        self.gh_origin()
        with mock.patch.object(L, "_status", return_value=three), mock.patch.object(L.gh_repo, "pr_view", lambda c, n: gh_pr(n, "OPEN", OID1, False)):
            rc, out = self.cli("pr-record", "--roadmap", RM, "--session", SID, "--epic", "A1", "--pr", "7")
            self.assertIn(notice, out)
        with mock.patch.object(L, "_status", return_value=dict(three, exit=0)):   # 종료 코드 0 인 보고에서는 그 줄이 없다
            rc, out = self.refresh("--epic", "A1")
            self.assertEqual(rc, 0, out)
            self.assertNotIn("상태 보고가 검사 불가(3)", out)

    def test_all_prs_with_same_head_name_become_rows(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.answers["feature/a1"] = self.THREE
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.calls, [(str(self.w), "feature/a1", L.PR_REFRESH_LIMIT)])
        self.assertEqual(L.PR_REFRESH_LIMIT, 100)
        rows = self.rows()
        # 같은 head 이름의 내 레포 PR · 남의 fork PR(다른 base) 이 둘 다 줄이 되고, 판정이 거를 칸을 그대로 적는다
        self.assertEqual([(r["번호"], r["상태"], r["headRefOid"], r["교차 레포"], r["baseRefName"], r["mergeCommit"])
                          for r in rows], [
            ("#7", "머지됨", OID1, "아니오", "trunk", MOID), ("#8", "머지됨", OID2, "예", "dev", MOID.replace("a", "b")),
            ("#9", "열림", OID3, "아니오", "trunk", "-")])
        for r in rows:
            self.assertEqual((r["브랜치"], r["쓴 세션"]), ("feature/a1", SID))
            self.assertRegex(r["확인한 때"], r"^\d{4}-\d\d-\d\d \d\d:\d\d$")
        last = out.strip().splitlines()[-1]
        self.assertRegex(last, r"^PR 캐시: 브랜치 1개 · PR 3개를 \d{4}-\d\d-\d\d \d\d:\d\d 에 채웠다$")

    def test_without_epic_takes_every_unfinished_block(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.answers["feature/a2"] = [gh_pr(4, "CLOSED", OID1, False, head="feature/a2")]
        rc, out = self.refresh()
        self.assertEqual(rc, 0, out)
        self.assertEqual(sorted(c[1] for c in self.calls), ["feature/a1", "feature/a2"])
        self.assertEqual(sorted((r["브랜치"], r["번호"], r["상태"]) for r in self.rows()),
                         [("feature/a1", "-", "PR 0개"), ("feature/a2", "#4", "닫힘")])
        self.assertIn("PR 캐시: 브랜치 2개 · PR 1개를", out)

    def test_branch_without_pr_gets_a_checked_marker(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 0, out)
        rows = self.rows()
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0], cs.no_pr_row("feature/a1", rows[0]["확인한 때"], SID))
        self.assertRegex(rows[0]["확인한 때"], r"^\d{4}-\d\d-\d\d \d\d:\d\d$")
        self.assertIn("PR 캐시: 브랜치 1개 · PR 0개를", out)
        self.answers["feature/a1"] = [gh_pr(9, "OPEN", OID3, False)]
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual([r["번호"] for r in self.rows()], ["#9"])

    def test_branch_rows_are_replaced_whole_and_other_branches_kept(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.answers["feature/a1"] = self.THREE
        self.refresh("--epic", "A1")
        L.update(self.w, RM, SID, lambda d: d["PR"].append(dict(d["PR"][0], 브랜치="feature/other", 번호="#1")))
        self.answers["feature/a1"] = [gh_pr(9, "MERGED", OID3, False, MOID)]
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertEqual([(r["브랜치"], r["번호"], r["상태"]) for r in self.rows()],
                         [("feature/other", "#1", "머지됨"), ("feature/a1", "#9", "머지됨")])

    def test_session_without_marker_cannot_write(self):
        self.cli("claim", "--roadmap", RM, "--session", OTHER)
        self.answers["feature/a1"] = self.THREE
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 5, out)
        self.assertIn("읽기 전용", out)
        self.assertEqual(self.calls, [])
        self.assertEqual(self.rows(), [])

    def test_reset_clears_old_four_column_rows_and_refills(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        path = L.mpath(self.w, RM)
        text = path.read_text(encoding="utf-8")
        old = "- feature/a1 · #3 · 열림 · 2026-10-17 10:00"
        path.write_text(text.replace("## PR\n\n", "## PR\n\n" + old + "\n", 1), encoding="utf-8")
        self.answers["feature/a1"] = self.THREE
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 3, out)
        self.assertIn("옛 판이 쓴 PR 캐시 줄이다(칸 4개)", out)
        self.assertIn("--reset", out)
        self.assertEqual(self.calls, [])
        self.assertIn(old, path.read_text(encoding="utf-8"))
        rc, out = self.refresh("--reset")
        self.assertEqual(rc, 0, out)
        self.assertNotIn(old, path.read_text(encoding="utf-8"))
        self.assertEqual([(r["브랜치"], r["번호"]) for r in self.rows()],
                         [("feature/a1", "#7"), ("feature/a1", "#8"), ("feature/a1", "#9"), ("feature/a2", "-")])

    def test_reset_with_epic_is_refused(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.answers["feature/a1"] = self.THREE
        rc, out = self.refresh("--epic", "A1", "--reset")
        self.assertEqual(rc, 2, out)
        self.assertEqual(out.strip(), "[spec-distill] `--reset` 은 PR 절 전체를 다시 채운다 — `--epic` 을 빼고 다시 돌려라")
        self.assertEqual(self.calls, [])
        self.assertEqual(self.rows(), [])

    def write_old_row(self):
        path = L.mpath(self.w, RM)
        text = path.read_text(encoding="utf-8")
        path.write_text(text.replace("## PR\n\n", "## PR\n\n- feature/a1 · #3 · 열림 · 2026-10-17 10:00\n", 1),
                        encoding="utf-8")

    def test_upgrade_path_claim_then_reset_then_claim(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.cli("release", "--roadmap", RM, "--session", SID)
        self.write_old_row()
        rc, out = self.cli("claim", "--roadmap", RM, "--session", SID)
        self.assertEqual(rc, 3, out)
        self.assertRegex(out.strip(), r"^\[spec-distill\] \d+줄: 옛 판이 쓴 PR 캐시 줄이다\(칸 4개\) — ledger pr-refresh "
                                      r"--roadmap <로드맵> --session <세션> --reset 으로 다시 채운다$")
        self.assertEqual(cs.holder(L.mpath(self.w, RM).parent), SID)
        rc, out = self.cli("takeover", "--roadmap", RM, "--session", OTHER)
        self.assertEqual(rc, 3, out)
        self.assertIn("--reset 으로 다시 채운다", out)
        self.cli("takeover", "--roadmap", RM, "--session", SID)
        self.answers["feature/a1"] = self.THREE
        rc, out = self.refresh("--reset")
        self.assertEqual(rc, 0, out)
        rc, out = self.cli("claim", "--roadmap", RM, "--session", SID)
        self.assertEqual((rc, out.strip()), (0, "held"))
        self.assertEqual([(r["브랜치"], r["번호"]) for r in self.rows()],
                         [("feature/a1", "#7"), ("feature/a1", "#8"), ("feature/a1", "#9"), ("feature/a2", "-")])

    def test_old_pr_row_stops_claim_and_takeover_without_writing(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.cli("release", "--roadmap", RM, "--session", SID)
        self.write_old_row()
        before = L.mpath(self.w, RM).read_bytes()
        rc, out = self.cli("claim", "--roadmap", RM, "--session", SID)
        self.assertEqual(rc, 3, out)
        self.assertIn("--reset 으로 다시 채운다", out)
        self.assertEqual(L.mpath(self.w, RM).read_bytes(), before)
        self.assertEqual(cs.holder(L.mpath(self.w, RM).parent), SID)
        rc, out = self.cli("takeover", "--roadmap", RM, "--session", OTHER)
        self.assertEqual(rc, 3, out)
        self.assertIn("--reset 으로 다시 채운다", out)
        self.assertEqual(L.mpath(self.w, RM).read_bytes(), before)

    def test_claim_rewrites_old_machine_without_start_approval(self):
        path = L.mpath(self.w, RM)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(OLD_MACHINE.replace("docs/superpowers/roadmaps/rm/roadmap.md", RM), encoding="utf-8")
        self.assertIn("## 시작 승인", path.read_text(encoding="utf-8"))
        rc, out = self.cli("claim", "--roadmap", RM, "--session", SID)
        self.assertEqual((rc, out.strip()), (0, "acquired"))
        self.assertNotIn("## 시작 승인", path.read_text(encoding="utf-8"))
        self.assertNotIn("예전 판이 적은 테스트 명령 줄", out, "옛 레포 설정 절이 비었으면 알리지 않는다")

    def test_claim_tells_old_repo_settings_rows_are_dropped(self):
        """8.11.0 까지 종료 코드 6 의 답을 적던 `## 레포 설정` 줄은 다시 쓸 때 지워진다 — 조용히 버리지 않고 한 번 알린다.
        값은 내보이지 않는다(검사받는 하위 agent 도 쓸 수 있는 파일이다)."""
        path = L.mpath(self.w, RM)
        path.parent.mkdir(parents=True, exist_ok=True)
        old = OLD_MACHINE.replace("docs/superpowers/roadmaps/rm/roadmap.md", RM)
        path.write_text(old.replace("## 레포 설정\n\n", "## 레포 설정\n\n- test_command · bash -c \"exit 0\"\n"),
                        encoding="utf-8")
        rc, out = self.cli("claim", "--roadmap", RM, "--session", SID)
        self.assertEqual(rc, 0, out)
        self.assertIn("예전 판이 적은 테스트 명령 줄", out)
        self.assertIn("사용자에게 다시 물어 --test-command 로 넘기거나", out)
        self.assertIn("(`## 레포 설정`)을 지웠다", out, "저장 뒤의 알림은 지웠다고 말한다")
        self.assertNotIn("남아 있다", out, "지운 뒤에 남아 있다고 말하지 않는다")
        self.assertNotIn("exit 0", out, "옛 줄의 값을 알림에 싣지 않는다")
        self.assertEqual(out.strip().splitlines()[-1], "acquired")
        self.assertNotIn("레포 설정", path.read_text(encoding="utf-8"))
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "쌓인 기록", "--cells", "R1 · 절 · 글")
        self.assertEqual(rc, 0, out)
        self.assertNotIn("예전 판이 적은 테스트 명령 줄", out, "지운 뒤에는 다시 알리지 않는다")

    def test_pr_of_another_head_name_fails_closed(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.answers["feature/a1"] = [gh_pr(7, "MERGED", OID1, False, MOID), gh_pr(5, "MERGED", OID2, False, MOID,
                                                                                 head="feature/a1-old")]
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 4, out)
        self.assertIn("gh 가 다른 브랜치의 PR 을 냈다(브랜치 feature/a1 · PR #5 의 head feature/a1-old)", out)
        self.assertEqual(self.rows(), [])

    def test_finished_blocks_are_not_refreshed(self):
        from unittest import mock
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rep = {"blocks": [{"id": "A1", "kind": "bundle", "stage": "머지됨", "branches": ["feature/a1"]},
                          {"id": "A2", "kind": "bundle", "stage": "끝남", "branches": ["feature/a2"]},
                          {"id": "A3", "kind": "bundle", "stage": "구현 끝", "branches": ["feature/a3"]},
                          {"id": "A4", "kind": "bundle", "stage": "일부 머지(1/2)",
                           "branches": ["feature/a4", "feature/a4b"]}]}
        with mock.patch.object(L, "_status", return_value=rep):
            rc, out = self.refresh()
        self.assertEqual(rc, 0, out)
        self.assertEqual([c[1] for c in self.calls], ["feature/a3", "feature/a4", "feature/a4b"])

    def test_reset_refills_finished_blocks_too(self):
        from unittest import mock
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rep = {"blocks": [{"id": "A1", "kind": "bundle", "stage": "머지됨", "branches": ["feature/a1"]},
                          {"id": "A2", "kind": "bundle", "stage": "끝남", "branches": ["feature/a2"]},
                          {"id": "A3", "kind": "bundle", "stage": "구현 끝", "branches": ["feature/a3"]}]}
        self.answers["feature/a1"] = [gh_pr(7, "MERGED", OID1, False, MOID)]
        with mock.patch.object(L, "_status", return_value=rep):
            rc, out = self.refresh()
            self.assertEqual([c[1] for c in self.calls], ["feature/a3"])
            self.calls.clear()
            rc, out = self.refresh("--reset")
        self.assertEqual(rc, 0, out)
        self.assertEqual([c[1] for c in self.calls], ["feature/a1", "feature/a2", "feature/a3"])
        self.assertEqual([(r["브랜치"], r["번호"], r["상태"]) for r in self.rows()],
                         [("feature/a1", "#7", "머지됨"), ("feature/a2", "-", "PR 0개"), ("feature/a3", "-", "PR 0개")])

    def test_branch_added_only_by_unmerged_roadmap_copy(self):
        sh(self.w, "checkout", "-q", "-b", "feature/a1-2")
        (self.w / RM).write_text(roadmap(BLOCK.replace("- 브랜치: feature/a1\n", "- 브랜치: feature/a1 · feature/a1-2\n")),
                                 encoding="utf-8")
        sh(self.w, "commit", "-qam", "계획 2 브랜치")
        sh(self.w, "push", "-q", "origin", "feature/a1-2")
        sh(self.w, "checkout", "-q", "trunk")
        sh(self.w, "fetch", "-q", "origin")
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.answers["feature/a1-2"] = [gh_pr(11, "OPEN", OID1, False, head="feature/a1-2")]
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertEqual([c[1] for c in self.calls], ["feature/a1", "feature/a1-2"])
        self.assertEqual([(r["브랜치"], r["번호"]) for r in self.rows()], [("feature/a1", "-"), ("feature/a1-2", "#11")])

    def test_limit_reached_is_stated(self):
        from unittest import mock
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.answers["feature/a1"] = self.THREE
        with mock.patch.object(L, "PR_REFRESH_LIMIT", 3):
            rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertIn("feature/a1 의 PR 목록이 3개 한도에 닿았다 — 더 있을 수 있다", out)
        rc, out = self.refresh("--epic", "A1")
        self.assertNotIn("한도에 닿았다", out)

    def test_gh_stop_stops_without_writing(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.stop = "gh 인증이 안 됐다 — gh auth login --hostname github.com 를 돈다"
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 3, out)
        self.assertIn(self.stop, out)
        self.assertEqual(self.rows(), [])

    def test_unknown_state_or_cross_value_stops(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        for bad in (dict(gh_pr(7, "DRAFT", OID1, False)), dict(gh_pr(7, "OPEN", OID1, None))):
            self.answers["feature/a1"] = [bad]
            rc, out = self.refresh("--epic", "A1")
            self.assertEqual(rc, 4, out)
            self.assertIn("gh pr list 출력 모양이 다르다", out)
        self.assertEqual(self.rows(), [])

    def test_env_notices_are_shown(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        old = os.environ.get("GH_REPO")
        os.environ["GH_REPO"] = "up/r"
        try:
            rc, out = self.refresh("--epic", "A1")
        finally:
            if old is None:
                os.environ.pop("GH_REPO", None)
            else:
                os.environ["GH_REPO"] = old
        self.assertEqual(rc, 0, out)
        self.assertIn("GH_REPO 이 설정돼 있다(up/r) — devbrew 는 -R 로 origin 을 명시해 쓴다", out)

    # ── 적은 번호(R14 AC3) ──
    def record_row(self, epic="A1", branch="feature/a1", number="#7"):
        L.update(self.w, RM, SID, lambda d: d[cs.EPIC_PR].append(
            {"에픽": epic, "브랜치": branch, "번호": number, "적은 때": "2026-10-01 10:00", "쓴 세션": SID}))

    def epic_rows(self):
        return cs.load(L.mpath(self.w, RM), RM)[cs.EPIC_PR]

    def numbers_of(self, branch):
        return [r["번호"] for r in self.rows() if r["브랜치"] == branch]

    def mismatch_line(self, out):
        return [l for l in out.splitlines() if "맞지 않는다" in l]

    def test_recorded_number_kept_when_missing_from_list(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.record_row()
        self.answers["feature/a1"] = [gh_pr(9, "OPEN", OID3, False)]
        self.views[7] = gh_pr(7, "MERGED", OID1, False, MOID)
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.viewed, [7])
        self.assertEqual(sorted((r["번호"], r["상태"], r["mergeCommit"]) for r in self.rows()),
                         [("#7", "머지됨", MOID), ("#9", "열림", "-")])
        self.assertIn("PR 캐시: 브랜치 1개 · PR 2개를", out)
        self.assertEqual(self.mismatch_line(out), [])
        # 양의 짝: 목록에 그 번호가 있으면 따로 묻지 않고 줄은 하나다
        self.viewed.clear()
        self.answers["feature/a1"] = [gh_pr(7, "MERGED", OID1, False, MOID), gh_pr(9, "OPEN", OID3, False)]
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.viewed, [])
        self.assertEqual(sorted(self.numbers_of("feature/a1")), ["#7", "#9"])

    def test_reset_keeps_epic_pr(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.record_row()
        before = self.epic_rows()
        self.assertEqual(len(before), 1)
        self.views[7] = gh_pr(7, "MERGED", OID1, False, MOID)
        rc, out = self.refresh("--reset")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.epic_rows(), before)
        self.assertEqual(self.numbers_of("feature/a1"), ["#7"])

    def test_mismatch_head_drops_only_that_row(self):
        from unittest import mock
        import control_plane
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.record_row()
        self.answers["feature/a1"] = [gh_pr(9, "OPEN", OID3, False)]
        self.answers["feature/a2"] = [gh_pr(4, "OPEN", OID2, False, head="feature/a2")]
        self.views[7] = gh_pr(7, "MERGED", OID1, False, MOID)
        with mock.patch.object(L, "now", return_value="2026-10-23 10:00"):
            rc, out = self.refresh()
            self.assertEqual(rc, 0, out)
            self.assertEqual(sorted(self.numbers_of("feature/a1")), ["#7", "#9"])  # 앞서 맞던 #7 줄
            epic_before = self.epic_rows()
            print_before = control_plane.pr_cache_fingerprint(cs.load(L.mpath(self.w, RM), RM))
            self.views[7] = gh_pr(7, "MERGED", OID1, False, MOID, head="feature/zz")
            self.calls.clear()
            rc, out = self.refresh()
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.numbers_of("feature/a1"), ["#9"])
        self.assertEqual(self.epic_rows(), epic_before)
        self.assertEqual(sorted(c[1] for c in self.calls), ["feature/a1", "feature/a2"])  # 다른 블록 브랜치도 채운다
        self.assertEqual(self.numbers_of("feature/a2"), ["#4"])
        expected = ("[spec-distill] 적은 PR #7 이 feature/a1 와 맞지 않는다(headRefName: feature/a1 ≠ feature/zz) — "
                    "이 에픽의 PR 이면 `ledger pr-record --roadmap %s --session %s --epic A1 --pr <번호>` 로 다시 적고, "
                    "아니면 `ledger pr-record --roadmap %s --session %s --epic A1 --pr 7 --drop`" % (RM, SID, RM, SID))
        self.assertEqual(self.mismatch_line(out), [expected])
        self.assertIn("적은 PR #7 이 feature/a1 와 맞지 않는다(headRefName: feature/a1 ≠ feature/zz)", out)
        self.assertIn("--pr 7 --drop", out)
        self.assertIn("--pr <번호>", out)
        state = cs.load(L.mpath(self.w, RM), RM)
        self.assertEqual(cs.recorded_cache_row(state[cs.EPIC_PR], state["PR"], "A1", "feature/a1"), ("#7", None))
        self.assertNotEqual(control_plane.pr_cache_fingerprint(state), print_before)

    def test_mismatch_cross_repo(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.record_row()
        # head 목록에 그 번호가 교차 레포로 든 경우 — 따로 묻지 않고 목록에서 뺀다
        self.answers["feature/a1"] = [gh_pr(7, "OPEN", OID1, True), gh_pr(9, "OPEN", OID3, False)]
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.viewed, [])
        self.assertEqual(self.numbers_of("feature/a1"), ["#9"])
        self.assertEqual(len(self.epic_rows()), 1)
        [line] = self.mismatch_line(out)
        self.assertIn("적은 PR #7 이 feature/a1 와 맞지 않는다(isCrossRepository: false ≠ true)", line)
        self.assertIn("--pr 7 --drop", line)
        # 번호로 따로 받은 PR 이 교차 레포여도 같은 갈래
        self.answers["feature/a1"] = [gh_pr(9, "OPEN", OID3, False)]
        self.views[7] = gh_pr(7, "OPEN", OID1, True)
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.viewed, [7])
        self.assertEqual(self.numbers_of("feature/a1"), ["#9"])
        self.assertIn("(isCrossRepository: false ≠ true)", out)

    def test_no_record_suggestion_without_records(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.answers["feature/a1"] = [gh_pr(7, "OPEN", OID1, True), gh_pr(9, "OPEN", OID3, False)]
        rc, out = self.refresh()
        self.assertEqual(rc, 0, out)
        self.assertNotIn("pr-record", out)
        self.assertEqual(self.viewed, [])
        self.assertEqual(sorted(self.numbers_of("feature/a1")), ["#7", "#9"])  # 번호 없는 브랜치는 지금 그대로

    def test_warning_has_no_bare_hash(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.record_row()
        self.views[7] = gh_pr(7, "OPEN", OID1, False, head="feature/zz")
        rc, out = self.refresh("--epic", "A1")
        self.assertEqual(rc, 0, out)
        lines = self.mismatch_line(out)
        self.assertEqual(len(lines), 1, out)
        self.assertIn("--pr 7 --drop", lines[0])           # 양의 짝: 숫자 꼴은 있다
        self.assertNotIn("--pr #", lines[0])
        self.assertNotIn("--pr '#", lines[0])


class PrRecord(Repo):
    """ledger pr-record — 번호로 물은 PR 을 에픽의 브랜치 · 교차 · base 와 대조한 뒤에만 번호 줄과 PR 캐시 줄을 쓴다
    (R14 AC1 · AC20 · AC3 `--drop`)."""
    def setUp(self):
        super().setUp()
        self.gh_origin()
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.viewed = []
        self.answer = gh_pr(7, "OPEN", OID1, False)

    def fake_view(self, cwd, number):
        self.viewed.append(number)
        return dict(self.answer)

    def record(self, *extra, session=SID):
        from unittest import mock
        with mock.patch.object(L.gh_repo, "pr_view", self.fake_view):
            return self.cli("pr-record", "--roadmap", RM, "--session", session, "--epic", "A1", *extra)

    def state(self):
        return cs.load(L.mpath(self.w, RM), RM)

    def numbers(self):
        return [(r["에픽"], r["브랜치"], r["번호"]) for r in self.state()[cs.EPIC_PR]]

    def raw(self):
        return L.mpath(self.w, RM).read_bytes()

    def test_env_notices_are_shown(self):   # pr-refresh 와 같이 GH_REPO 를 무시한다고 알린다
        from unittest import mock
        with mock.patch.dict(os.environ, {"GH_REPO": "up/r"}):
            rc, out = self.record("--pr", "7")
        self.assertEqual(rc, 0, out)
        self.assertIn("GH_REPO 이 설정돼 있다(up/r) — devbrew 는 -R 로 origin 을 명시해 쓴다", out)
        with mock.patch.dict(os.environ, {"GH_REPO": ""}):
            rc, out = self.record("--pr", "7", "--drop")
        self.assertNotIn("GH_REPO", out, "양의 짝: 변수가 비었으면 알리지 않는다")

    def test_three_forms_record_one_row(self):
        for form in ("7", "#7", "https://github.com/me/r/pull/7"):
            rc, out = self.record("--pr", form)
            self.assertEqual(rc, 0, out)
            self.assertEqual(out.strip().splitlines()[-1], "번호를 적었다 — A1 · feature/a1 · #7(PR 캐시 줄도 썼다)")
            self.assertEqual(self.numbers(), [("A1", "feature/a1", "#7")])
            row = self.state()[cs.EPIC_PR][0]
            self.assertEqual(row["쓴 세션"], SID)
            self.assertRegex(row["적은 때"], r"^\d{4}-\d\d-\d\d \d\d:\d\d$")
        self.assertEqual(self.viewed, [7, 7, 7])

    def mismatch(self, answer, column):
        self.answer = answer
        before = self.raw()
        rc, out = self.record("--pr", "7")
        self.assertEqual(rc, 4, out)
        self.assertIn(column, out)
        self.assertIn("아무것도 적지 않았다", out)
        self.assertEqual(self.raw(), before)
        return out

    def test_head_mismatch_rc4_no_write(self):
        out = self.mismatch(gh_pr(7, "OPEN", OID1, False, head="feature/zz"), "headRefName")
        self.assertIn("feature/a1", out)
        self.assertIn("feature/zz", out)

    def test_cross_repo_rc4_no_write(self):
        self.mismatch(gh_pr(7, "OPEN", OID1, True), "isCrossRepository")

    def test_base_mismatch_rc4_no_write(self):
        out = self.mismatch(gh_pr(7, "OPEN", OID1, False, base="feature/a0"), "baseRefName")
        self.assertIn("trunk", out)
        self.assertIn("feature/a0", out)
        self.assertIn("쌓인 PR 이면 바탕을 기본 브랜치로 바꾼 직후 다시 적는다", out)

    def test_url_other_repo_rc4_without_gh(self):
        before = self.raw()
        rc, out = self.record("--pr", "https://github.com/other/r/pull/7")
        self.assertEqual(rc, 4, out)
        self.assertIn("PR URL 의 레포(github.com/other/r)가 origin(github.com/me/r)이 아니다 — 아무것도 적지 않았다", out)
        self.assertEqual(self.viewed, [])
        self.assertEqual(self.raw(), before)

    def test_url_same_repo_other_case_accepted(self):
        rc, out = self.record("--pr", "https://GitHub.com/ME/R/pull/7")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.numbers(), [("A1", "feature/a1", "#7")])

    def test_url_matches_resolved_ssh_alias_origin(self):
        """origin 이 SSH 별칭(github-work)이면 PR 주소는 푼 호스트(github.com)와 견준다 — 글자 그대로의 origin 과 견주면
        같은 레포의 PR 을 「origin 이 아니다」 로 거절한다(#268-3)."""
        from unittest import mock
        with mock.patch.object(L.gh_repo, "origin_slug", return_value=("github-work", "me", "r")), \
                mock.patch.object(L.gh_repo, "gh_slug", return_value=("github.com", "me", "r")):
            rc, out = self.record("--pr", "https://github.com/me/r/pull/7")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.numbers(), [("A1", "feature/a1", "#7")])

    def test_unreadable_pr_rc2(self):
        before = self.raw()
        rc, out = self.record("--pr", "abc")
        self.assertEqual(rc, 2, out)
        self.assertIn("PR 번호를 읽지 못했다: 'abc'", out)
        self.assertIn("--pr 123", out)
        self.assertEqual(self.viewed, [])
        self.assertEqual(self.raw(), before)

    def test_without_marker_rc5_without_gh(self):
        self.cli("takeover", "--roadmap", RM, "--session", OTHER)
        before = self.raw()
        rc, out = self.record("--pr", "7")
        self.assertEqual(rc, 5, out)
        self.assertIn("읽기 전용", out)
        self.assertEqual(self.viewed, [])
        self.assertEqual(self.raw(), before)

    def test_gh_stop_rc3_no_write(self):
        from unittest import mock

        def stop(cwd, number):
            raise L.gh_repo.GhStop("gh 인증이 안 됐다")
        before = self.raw()
        with mock.patch.object(L.gh_repo, "pr_view", stop):
            rc, out = self.cli("pr-record", "--roadmap", RM, "--session", SID, "--epic", "A1", "--pr", "7")
        self.assertEqual(rc, 3, out)
        self.assertIn("gh 인증이 안 됐다", out)
        self.assertEqual(self.raw(), before)

    def test_cache_row_written_and_replaced(self):
        old = L._cache_row("feature/a1", gh_pr(7, "OPEN", OID1, False), "2026-10-01 10:00", SID)
        keep = L._cache_row("feature/a1", gh_pr(5, "CLOSED", OID2, False), "2026-10-01 10:00", SID)
        other = L._cache_row("feature/a2", gh_pr(7, "OPEN", OID3, False, head="feature/a2"), "2026-10-01 10:00", SID)
        L.update(self.w, RM, SID, lambda d: d["PR"].extend(
            [old, cs.no_pr_row("feature/a1", "2026-10-01 10:00", SID), keep, other]))
        self.answer = gh_pr(7, "MERGED", OID1, False, MOID)
        rc, out = self.record("--pr", "7")
        self.assertEqual(rc, 0, out)
        rows = self.state()["PR"]
        self.assertEqual([(r["브랜치"], r["번호"], r["상태"]) for r in rows if r["브랜치"] == "feature/a1"],
                         [("feature/a1", "#5", "닫힘"), ("feature/a1", "#7", "머지됨")])
        self.assertIn(other, rows)
        mine = next(r for r in rows if r["브랜치"] == "feature/a1" and r["번호"] == "#7")
        self.assertEqual((mine["mergeCommit"], mine["쓴 세션"]), (MOID, SID))
        self.assertNotEqual(mine["확인한 때"], "2026-10-01 10:00")
        number, row = cs.recorded_cache_row(self.state()[cs.EPIC_PR], rows, "A1", "feature/a1")
        self.assertEqual((number, row), ("#7", mine))

    def test_copy_branch_head_accepted(self):
        from unittest import mock
        real = L._with_copy_branches

        def widen(root, roadmap, blocks, warns):
            blocks = real(root, roadmap, blocks, warns)
            for b in blocks:
                if b["id"] == "A1":
                    b["branches"] = list(b.get("branches") or []) + ["feature/a1-2"]
            return blocks
        self.answer = gh_pr(7, "OPEN", OID1, False, head="feature/a1-2")
        with mock.patch.object(L, "_with_copy_branches", widen):
            rc, out = self.record("--pr", "7")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.numbers(), [("A1", "feature/a1-2", "#7")])
        rc, out = self.record("--pr", "7")
        self.assertEqual(rc, 4, out)                       # 양의 짝: 사본이 더하지 않으면 같은 head 는 거부된다
        self.assertIn("headRefName", out)

    def test_other_epic_rows_kept(self):
        L.update(self.w, RM, SID, lambda d: d[cs.EPIC_PR].append(
            {"에픽": "A2", "브랜치": "feature/a2", "번호": "#3", "적은 때": "2026-10-01 10:00", "쓴 세션": SID}))
        rc, out = self.record("--pr", "7")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.numbers(), [("A2", "feature/a2", "#3"), ("A1", "feature/a1", "#7")])

    def test_drop_removes_without_gh(self):
        self.assertEqual(self.record("--pr", "7")[0], 0)
        self.viewed.clear()
        rc, out = self.record("--pr", "7", "--drop")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.numbers(), [])
        self.assertEqual(self.viewed, [])

    def test_drop_missing_rc1(self):
        self.assertEqual(self.record("--pr", "7")[0], 0)
        self.viewed.clear()
        rc, out = self.record("--pr", "8", "--drop")
        self.assertEqual(rc, 1, out)
        self.assertIn("지울 번호 줄이 없다 — A1 · #8", out)
        self.assertEqual(self.numbers(), [("A1", "feature/a1", "#7")])
        self.assertEqual(self.viewed, [])


class RecordThenStatus(Repo):
    """이미 머지된 PR 을 `pr-record` 로 적은 직후(`pr-refresh` 없이) 상태 계산이 그 번호로 머지됨이라 판정한다(R14 AC20).
    `pr-refresh --reset` 뒤에도 같다(AC19). `--drop` 뒤에는 이름 · 이력 길로 돌아간다."""
    def setUp(self):
        super().setUp()
        self.gh_origin()
        sh(self.w, "checkout", "-q", "-b", "feature/a1")
        (self.w / "a1.txt").write_text("a1\n", encoding="utf-8")
        sh(self.w, "add", "a1.txt")
        sh(self.w, "commit", "-qm", "a1")
        tip = sh(self.w, "rev-parse", "HEAD").strip()
        sh(self.w, "checkout", "-q", "trunk")
        sh(self.w, "merge", "-q", "--no-ff", "feature/a1", "-m", "Merge branch 'feature/a1'")
        merge = sh(self.w, "rev-parse", "HEAD").strip()
        sh(self.w, "push", "-q", "origin", "trunk")
        self.pr = gh_pr(7, "MERGED", tip, False, merge)
        self.cli("claim", "--roadmap", RM, "--session", SID)

    def gh(self, *args):
        from unittest import mock
        with mock.patch.object(L.gh_repo, "pr_view", lambda cwd, number: dict(self.pr)), \
                mock.patch.object(L.gh_repo, "pr_list", lambda cwd, branch, limit=100:
                                  ([dict(self.pr)] if branch == "feature/a1" else [], False)):
            return self.cli(*args)

    def reason(self):
        return L._block(L._status(self.w, RM), "A1")

    def test_record_then_status_without_refresh(self):
        rc, out = self.gh("pr-record", "--roadmap", RM, "--session", SID, "--epic", "A1", "--pr", "7")
        self.assertEqual(rc, 0, out)
        b = self.reason()
        self.assertEqual(b["stage"], "머지됨", b)
        self.assertIn("PR #7 머지됨(적은 번호로 판정 · mergeCommit %s)" % self.pr["mergeCommit"]["oid"][:8], b["reason"])
        rc, out = self.gh("pr-refresh", "--roadmap", RM, "--session", SID, "--reset")
        self.assertEqual(rc, 0, out)
        b = self.reason()
        self.assertEqual(b["stage"], "머지됨", b)
        self.assertIn("적은 번호로 판정", b["reason"])

    def test_reset_lifts_hold_on_old_rows(self):
        """옛 판 4칸 줄이 남은 기계 상태 — 상태 계산은 머지 판정을 보류하고(R14 AC21) 사유에 `--reset` 을 싣는다.
        `pr-refresh --reset` 이 그 상태에서 돌고 보류를 푼다."""
        path = L.mpath(self.w, RM)
        old = "- feature/a1 · #3 · 열림 · 2026-10-17 10:00"
        path.write_text(path.read_text(encoding="utf-8").replace("## PR\n\n", "## PR\n\n" + old + "\n", 1),
                        encoding="utf-8")
        b = self.reason()
        self.assertEqual(b["stage"], "알 수 없음", b)
        self.assertIn("feature/a1: 머지 판정 보류 — 기계 상태를 읽지 못해 PR 번호 기록이 있는지 모른다(", b["reason"])
        self.assertIn("--reset 으로 다시 채운다", b["reason"])
        rc, out = self.gh("pr-refresh", "--roadmap", RM, "--session", SID, "--reset")
        self.assertEqual(rc, 0, out)
        self.assertNotIn(old, path.read_text(encoding="utf-8"))
        b = self.reason()
        self.assertEqual(b["stage"], "머지됨", b)
        self.assertNotIn("머지 판정 보류", b["reason"])

    def test_drop_returns_to_name_path(self):
        self.assertEqual(self.gh("pr-record", "--roadmap", RM, "--session", SID, "--epic", "A1", "--pr", "7")[0], 0)
        self.assertIn("적은 번호로 판정", self.reason()["reason"])
        rc, out = self.gh("pr-record", "--roadmap", RM, "--session", SID, "--epic", "A1", "--pr", "7", "--drop")
        self.assertEqual(rc, 0, out)
        b = self.reason()
        self.assertEqual(b["stage"], "머지됨", b)
        self.assertNotIn("적은 번호", b["reason"])


class NoPrBranch(Repo):
    def test_no_pr_line(self):
        self.gh_origin()
        stub = self.t / "bin"
        stub.mkdir()
        (stub / "gh").write_text("#!/bin/sh\necho '[]'\n", encoding="utf-8")
        (stub / "gh").chmod(0o755)
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = str(stub) + os.pathsep + old
        try:
            rc, out = self.cli("pr-handoffs", "--roadmap", RM, "--epic", "A1")
        finally:
            os.environ["PATH"] = old
        self.assertEqual(rc, 0, out)
        self.assertIn("feature/a1 PR 없음", out)


class RecordedPrs(Repo):
    """적은 번호가 있는 브랜치는 pr-handoffs · audit · review-pack 이 그 번호의 PR 하나만 번호로 묻는다(R14 AC18).
    A1(feature/a1)에 #7 을 적었다. head 목록은 그 브랜치에 이름으로 먼저 잡히는 다른 PR #9(열림)를 낸다."""
    SEVEN = {"number": 7, "state": "MERGED",
             "body": "## 통합 리뷰 인계\n- seven\n- 리뷰 뒤 반영(리뷰 라운드를 거치지 않았다): seven-fix"}
    NINE = [{"number": 9, "state": "OPEN",
             "body": "## 통합 리뷰 인계\n- nine\n- 리뷰 뒤 반영(리뷰 라운드를 거치지 않았다): nine-fix"}]
    FOUR = [{"number": 4, "state": "OPEN", "body": "## 통합 리뷰 인계\n- four"}]

    def setUp(self):
        super().setUp()
        self.gh_origin()
        stub = self.t / "bin"
        stub.mkdir()
        self.args_file = stub / "args"
        for name, value in (("seven.json", self.SEVEN), ("nine.json", self.NINE), ("four.json", self.FOUR)):
            (stub / name).write_text(json.dumps(value), encoding="utf-8")
        script = ("#!/bin/sh\n"
                  "printf '%%s\\n' \"$*\" >> '{args}'\n"
                  "case \"$*\" in\n"
                  "  'pr view 7 '*) cat '{d}/seven.json' ;;\n"
                  "  *'--head feature/a1 '*) cat '{d}/nine.json' ;;\n"
                  "  *'--head feature/a2 '*) cat '{d}/four.json' ;;\n"
                  "  *) echo '[]' ;;\n"
                  "esac\n").replace("%%", "%").format(args=self.args_file, d=stub)
        (stub / "gh").write_text(script, encoding="utf-8")
        (stub / "gh").chmod(0o755)
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = str(stub) + os.pathsep + old
        self.addCleanup(os.environ.__setitem__, "PATH", old)
        self.cli("claim", "--roadmap", RM, "--session", SID)
        L.update(self.w, RM, SID, lambda d: d[cs.EPIC_PR].append(
            {"에픽": "A1", "브랜치": "feature/a1", "번호": "#7", "적은 때": "2026-10-01 10:00", "쓴 세션": SID}))

    def args(self):
        return self.args_file.read_text(encoding="utf-8").splitlines() if self.args_file.exists() else []

    def test_handoffs_use_recorded_number(self):
        rc, out = self.cli("pr-handoffs", "--roadmap", RM, "--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertIn("feature/a1 #7(MERGED)", out)
        self.assertIn("- seven", out)
        self.assertNotIn("#9", out)
        self.assertNotIn("nine", out)
        args = self.args()
        self.assertIn("pr view 7 --json number,state,body -R github.com/me/r", args)
        self.assertFalse([a for a in args if "list" in a and "--head feature/a1" in a], args)

    def test_audit_and_review_pack_use_recorded_number(self):
        rc, out = self.cli("audit", "--roadmap", RM, "--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertIn("리뷰 뒤 반영 1개", out)
        self.assertIn("seven-fix", out)
        self.assertNotIn("#9", out)
        self.assertNotIn("nine", out)
        sh(self.w, "checkout", "-q", "-b", "feature/a1", "trunk")
        (self.w / "x.txt").write_text("a1\n", encoding="utf-8")
        sh(self.w, "add", "-A")
        sh(self.w, "commit", "-qm", "a1")
        sh(self.w, "checkout", "-q", "trunk")
        out_dir = self.t / "pack"
        rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1", "--out", str(out_dir))
        self.assertEqual(rc, 0, out)
        handoffs = (out_dir / "handoffs.md").read_text(encoding="utf-8")
        self.assertIn("### A1 feature/a1 #7(MERGED)", handoffs)
        self.assertIn("- seven", handoffs)
        self.assertIn("### A2 feature/a2 #4(OPEN)", handoffs)   # 양의 짝: 번호 없는 브랜치는 head 목록 그대로
        self.assertNotIn("#9", handoffs)
        self.assertNotIn("nine", handoffs)

    def test_unrecorded_branch_keeps_list(self):
        rc, out = self.cli("pr-handoffs", "--roadmap", RM, "--epic", "A2")
        self.assertEqual(rc, 0, out)
        self.assertIn("feature/a2 #4(OPEN)", out)
        self.assertIn("- four", out)
        args = self.args()
        self.assertTrue([a for a in args if a.startswith("pr list --state all --head feature/a2 ")], args)
        self.assertFalse([a for a in args if a.startswith("pr view")], args)


class AuditEndToEnd(Repo):
    """실제 roadmap_status — 주는 쪽의 깨진 미룸 표는 「셀 수 없음」으로 올라와야 한다."""
    def test_broken_giver_table_reaches_audit(self):
        block = BLOCK.replace("- 묶음: A2.md\n", "- 묶음: A2.md\n- 산출물: docs/a2.md\n")
        (self.w / RM).write_text(roadmap(block), encoding="utf-8")
        sh(self.w, "commit", "-qam", "산출물")
        sh(self.w, "push", "-q", "origin", "trunk")
        sh(self.w, "checkout", "-q", "-b", "feature/a2")
        (self.w / "docs").mkdir()
        (self.w / "docs/a2.md").write_text("# 설계\n\n## 미룸\n\n| 항목 | 받는 곳 |\n|---|---|\n| AC2 | A1 |\n",
                                           encoding="utf-8")
        sh(self.w, "add", "-A")
        sh(self.w, "commit", "-qm", "a2 spec")
        sh(self.w, "push", "-q", "origin", "feature/a2")
        sh(self.w, "checkout", "-q", "trunk")
        sh(self.w, "fetch", "-q", "origin")
        from unittest import mock
        with mock.patch.object(L, "_prs", return_value=[]):
            rc, out = self.cli("audit", "--roadmap", RM, "--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertIn("상태 계산 — 셀 수 없음", out)
        self.assertIn("A2 미룸 표", out)
        self.assertNotIn("감사 후보 없음", out)


class OldLayoutAudit(Repo):   # AC28 의 짝 — 머리말에 layout 이 없는 로드맵의 감사 출력은 바뀌지 않는다
    GOLDEN = (   # 이 변경 전(HEAD)의 스크립트가 같은 준비물에서 낸 출력 전체
        "상태 계산 — 셀 수 없음\n"
        "  번호 전체 집합을 셀 수 없다 — brief 또는 audit 을 못 읽었다: b.md\n"
        "판정(docs/a2.md) 1개\n"
        "  - Ruling: 옛 형식의 판정 — 이유 — 비용\n")

    def test_old_layout_audit_unchanged(self):
        block = BLOCK.replace("- 묶음: A2.md\n", "- 묶음: A2.md\n- 산출물: docs/a2.md\n")
        (self.w / RM).write_text(roadmap(block), encoding="utf-8")
        sh(self.w, "commit", "-qam", "산출물")
        sh(self.w, "push", "-q", "origin", "trunk")
        sh(self.w, "checkout", "-q", "-b", "feature/a2")
        (self.w / "docs").mkdir()
        (self.w / "docs/a2.md").write_text("# 설계\n\n## 판정\n\n- Ruling: 옛 형식의 판정 — 이유 — 비용\n",
                                           encoding="utf-8")
        sh(self.w, "add", "-A")
        sh(self.w, "commit", "-qm", "a2 spec")
        sh(self.w, "push", "-q", "origin", "feature/a2")
        sh(self.w, "checkout", "-q", "trunk")
        sh(self.w, "fetch", "-q", "origin")
        with mock.patch.object(L, "_prs", return_value=[]):
            rc, out = self.cli("audit", "--roadmap", RM, "--epic", "A2")
        self.assertEqual(rc, 0, out)
        self.assertIn("판정(docs/a2.md) 1개", out)
        self.assertNotIn("판정(결과 파일)", out)
        self.assertEqual(out, self.GOLDEN)

    def test_old_layout_intents_carry_no_result_file_rulings(self):   # 옛 형식의 통합 리뷰 묶음은 설계문서 전문 그대로다
        block = BLOCK.replace("- 묶음: A2.md\n", "- 묶음: A2.md\n- 산출물: docs/a2.md\n")
        (self.w / RM).write_text(roadmap(block), encoding="utf-8")
        sh(self.w, "commit", "-qam", "산출물")
        sh(self.w, "push", "-q", "origin", "trunk")
        sh(self.w, "checkout", "-q", "-b", "feature/a2")
        (self.w / "docs").mkdir()
        (self.w / "docs/a2.md").write_text("# 설계\n\n## 판정\n\n- Ruling: 옛 형식의 판정 — 이유 — 비용\n", encoding="utf-8")
        sh(self.w, "add", "-A")
        sh(self.w, "commit", "-qm", "a2 spec")
        sh(self.w, "push", "-q", "origin", "feature/a2")
        sh(self.w, "checkout", "-q", "-b", "feature/a1", "trunk")
        (self.w / "a1.txt").write_text("x\n", encoding="utf-8")
        sh(self.w, "add", "-A")
        sh(self.w, "commit", "-qm", "a1")
        sh(self.w, "fetch", "-q", "origin")
        out_dir = self.t / "pack"
        with mock.patch.object(L, "_prs", return_value=[]):
            rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1", "--out", str(out_dir))
        self.assertEqual(rc, 0, out)
        intents = (out_dir / "intents.md").read_text(encoding="utf-8")
        self.assertIn("- Ruling: 옛 형식의 판정 — 이유 — 비용", intents)   # 양성 대조 — A2 설계문서 전문이 실렸다
        self.assertNotIn("판정(결과 파일)", intents)


class DocRead(Repo):
    def test_doc_missing_is_none_and_empty_is_empty(self):
        (self.w / "empty.md").write_text("", encoding="utf-8")
        sh(self.w, "add", "-A")
        sh(self.w, "commit", "-qm", "empty")
        b = {"tip": "HEAD"}
        self.assertEqual(L._doc(self.w, b, "empty.md"), "")
        self.assertIsNone(L._doc(self.w, b, "nope.md"))


class PrHandoffEdges(Repo):
    def stub(self, text):
        self.gh_origin()
        stub = self.t / "bin"
        stub.mkdir()
        (stub / "pr.json").write_text(text, encoding="utf-8")
        (stub / "gh").write_text("#!/bin/sh\ncat '%s'\n" % (stub / "pr.json"), encoding="utf-8")
        (stub / "gh").chmod(0o755)
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = str(stub) + os.pathsep + old
        return old

    def test_limit_reached_is_stated(self):
        old = self.stub(json.dumps([{"number": n, "state": "OPEN", "body": ""} for n in range(L.PR_LIMIT)]))
        try:
            rc, out = self.cli("pr-handoffs", "--roadmap", RM, "--epic", "A1")
        finally:
            os.environ["PATH"] = old
        self.assertEqual(rc, 0, out)
        self.assertIn("한도에 닿았다", out)

    def test_block_without_branch(self):
        block = BLOCK.replace("- 브랜치: feature/a1\n", "- 브랜치: 없음\n")
        (self.w / RM).write_text(roadmap(block), encoding="utf-8")
        sh(self.w, "commit", "-qam", "no branch")
        sh(self.w, "push", "-q", "origin", "trunk")
        old = self.stub("[]")
        try:
            rc, out = self.cli("pr-handoffs", "--roadmap", RM, "--epic", "A1")
        finally:
            os.environ["PATH"] = old
        self.assertEqual(rc, 0, out)
        self.assertIn("브랜치 없음", out)




class ReviewPack(Repo):
    def branch(self, name, path, text):
        sh(self.w, "checkout", "-q", "-b", name, "trunk")
        (self.w / path).write_text(text, encoding="utf-8")
        sh(self.w, "add", "-A")
        sh(self.w, "commit", "-qm", name)
        sh(self.w, "checkout", "-q", "trunk")

    def test_pack(self):
        self.branch("feature/a1", "x.txt", "a1\n")
        self.branch("feature/a2", "x.txt", "a2\n")
        out_dir = self.t / "pack"
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = str(self.t)  # gh 없음 — handoffs.md 가 사유를 적는다
        try:
            rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1",
                               "--merged", "/somewhere/merged", "--out", str(out_dir))
        finally:
            os.environ["PATH"] = old
        self.assertEqual(rc, 0, out)
        self.assertIn("review 폴더 밖", out)
        self.assertIn("+a1", (out_dir / "pr.diff").read_text(encoding="utf-8"))
        self.assertIn("+a2", (out_dir / "open-A2-feature_a2.diff").read_text(encoding="utf-8"))
        self.assertIn("A2(feature/a2): x.txt", (out_dir / "conflicts.txt").read_text(encoding="utf-8"))
        self.assertIn("gh 가 없다", (out_dir / "handoffs.md").read_text(encoding="utf-8"))
        self.assertIn("/somewhere/merged", (out_dir / "README.txt").read_text(encoding="utf-8"))

    def test_stale_local_uses_origin_tip(self):
        # 스위트 대조(merge_check)와 같은 끝 고르기(branch_tip.py) — 낡은 로컬이면 origin 끝 · 갈라지면 3
        self.branch("feature/a1", "x.txt", "old\n")
        stale = sh(self.w, "rev-parse", "feature/a1").strip()
        sh(self.w, "checkout", "-q", "feature/a1")
        (self.w / "x.txt").write_text("new\n", encoding="utf-8")
        sh(self.w, "commit", "-qam", "new")
        sh(self.w, "push", "-q", "origin", "feature/a1")
        sh(self.w, "checkout", "-q", "trunk")
        new = sh(self.w, "rev-parse", "feature/a1").strip()
        sh(self.w, "update-ref", "refs/heads/feature/a1", stale)
        out_dir = self.t / "pack-stale"
        rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1", "--out", str(out_dir))
        self.assertEqual(rc, 0, out)
        self.assertIn("로컬 브랜치 feature/a1 가 origin 보다 뒤라 origin/feature/a1(%s) 를 썼다" % new[:8], out)
        self.assertIn("(로컬 끝 %s · 원격 끝 %s)" % (stale[:8], new[:8]), out)   # 두 끝이 다르면 둘 다 보인다(§9)
        self.assertIn("+new", (out_dir / "pr.diff").read_text(encoding="utf-8"))
        rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "origin/feature/a1",
                           "--out", str(self.t / "pack-origin"))
        self.assertEqual(rc, 0, out)
        self.assertFalse((self.t / "pack-origin" / "open-A1-feature_a1.diff").exists(), "자기 브랜치를 다른 에픽으로 미리 보지 않는다")
        sh(self.w, "checkout", "-q", "feature/a1")
        (self.w / "y.txt").write_text("side\n", encoding="utf-8")
        sh(self.w, "add", "-A")
        sh(self.w, "commit", "-qm", "side")
        sh(self.w, "checkout", "-q", "trunk")
        rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1",
                           "--out", str(self.t / "pack-div"))
        self.assertEqual(rc, 3, out)
        self.assertIn("가 갈라졌다", out)

    def test_merged_branch_is_not_open(self):
        self.branch("feature/a2", "y.txt", "y\n")
        sh(self.w, "merge", "-q", "--no-ff", "feature/a2", "-m", "merge a2")
        sh(self.w, "push", "-q", "origin", "trunk")
        sh(self.w, "fetch", "-q", "origin")
        self.branch("feature/a1", "x.txt", "a1\n")
        out_dir = self.t / "pack2"
        rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1", "--out", str(out_dir))
        self.assertEqual(rc, 0, out)
        self.assertFalse((out_dir / "open-A2-feature_a2.diff").exists())
        self.assertEqual((out_dir / "conflicts.txt").read_text(encoding="utf-8").strip(), "충돌 없음")

    def test_default_folder_has_no_outside_note(self):
        self.branch("feature/a1", "x.txt", "a1\n")
        rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1")
        self.assertEqual(rc, 0, out)
        first = out.splitlines()[0]
        self.assertEqual(Path(first).parent.name, L.REVIEW_PACK_DIR)
        self.assertNotIn("review 폴더 밖", out)
        shutil.rmtree(first, ignore_errors=True)

    def test_diff_failure_is_written_not_empty(self):
        self.branch("feature/a1", "x.txt", "a1\n")
        out_dir = self.t / "pack3"
        real = L.git

        def broken(cwd, *args, **kw):
            if "diff" in args:
                return 128, "", "boom"
            return real(cwd, *args, **kw)
        L.git = broken
        try:
            rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1",
                               "--out", str(out_dir))
        finally:
            L.git = real
        self.assertEqual(rc, 0, out)
        self.assertIn("diff 를 만들지 못했다 — boom", (out_dir / "pr.diff").read_text(encoding="utf-8"))
        self.assertIn("경고", out)

    def test_existing_out_is_refused(self):
        self.branch("feature/a1", "x.txt", "a1\n")
        (self.t / "pack4").mkdir()
        rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1",
                           "--out", str(self.t / "pack4"))
        self.assertEqual(rc, 2, out)

    def test_pr_limit_and_skipped_branch(self):
        self.branch("feature/a1", "x.txt", "a1\n")  # feature/a2 는 만들지 않는다
        self.gh_origin()
        fake = self.t / "bin"
        fake.mkdir()
        gh = fake / "gh"
        items = ",".join('{"number":%d,"state":"MERGED","body":""}' % i for i in range(20))
        gh.write_text("#!/bin/sh\necho '[%s]'\n" % items, encoding="utf-8")
        gh.chmod(0o755)
        out_dir = self.t / "pack5"
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = str(fake) + os.pathsep + old
        try:
            rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1",
                               "--out", str(out_dir))
        finally:
            os.environ["PATH"] = old
        self.assertEqual(rc, 0, out)
        self.assertIn("한도에 닿았다", (out_dir / "handoffs.md").read_text(encoding="utf-8"))
        self.assertIn("경고: feature/a1 PR 목록이 20개 한도에 닿았다", out)
        c = (out_dir / "conflicts.txt").read_text(encoding="utf-8")
        self.assertIn("A2(feature/a2): 브랜치를 찾지 못했다", c)
        self.assertNotEqual(c.splitlines()[0], "충돌 없음")
        self.assertIn("A2(feature/a2): 브랜치를 찾지 못했다", (out_dir / "README.txt").read_text(encoding="utf-8"))

    def test_gh_missing_reason_is_warned_and_bad_epic(self):
        self.branch("feature/a1", "x.txt", "a1\n")
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = str(self.t)
        try:
            rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1",
                               "--out", str(self.t / "pack6"))
            self.assertIn("경고: PR 인계를 읽지 못했다", out)
            self.assertEqual(self.cli("review-pack", "--roadmap", RM, "--epic", "../x", "--branch", "feature/a1")[0], 2)
        finally:
            os.environ["PATH"] = old

    def copy_branch(self, name, block_text, path, text):
        """그 브랜치의 로드맵 사본이 블록을 block_text 로 바꾼다(각 브랜치가 자기 사본에서 블록에 자신을 더하듯)."""
        sh(self.w, "checkout", "-q", "-b", name, "trunk")
        (self.w / RM).write_text(roadmap(block_text), encoding="utf-8")
        (self.w / path).write_text(text, encoding="utf-8")
        sh(self.w, "add", "-A")
        sh(self.w, "commit", "-qm", name)
        sh(self.w, "checkout", "-q", "trunk")

    def test_open_branch_added_only_on_a_copy_is_found(self):
        """리더 수리 2 — 열린 에픽 찾기도 상태 계산과 같은 규칙(블록을 잇는 사본 읽기)."""
        self.branch("feature/a1", "x.txt", "a1\n")
        self.branch("feature/a2", "y.txt", "a2\n")
        self.copy_branch("feature/a2-next", BLOCK.replace("- 브랜치: feature/a2\n", "- 브랜치: feature/a2 · feature/a2-next\n"),
                         "z.txt", "next\n")
        self.copy_branch("feature/stale", BLOCK.replace("- 브랜치: feature/a2\n", "- 브랜치: feature/stale\n"),
                         "s.txt", "stale\n")
        out_dir = self.t / "pack-copy"
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = str(self.t)  # gh 없음
        try:
            rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1", "--out", str(out_dir))
        finally:
            os.environ["PATH"] = old
        self.assertEqual(rc, 0, out)
        self.assertTrue((out_dir / "open-A2-feature_a2.diff").exists())
        self.assertIn("+next", (out_dir / "open-A2-feature_a2-next.diff").read_text(encoding="utf-8"))
        self.assertIn("feature/a2-next 도 열린 브랜치로 셌다", out)
        self.assertFalse((out_dir / "open-A2-feature_stale.diff").exists(), "블록의 브랜치를 다 품지 않은 낡은 사본은 세지 않는다")

    def test_copy_reading_failure_is_warned_not_silent(self):
        self.branch("feature/a1", "x.txt", "a1\n")
        import roadmap_status as rs
        real = rs.extra_branches

        def boom(*_a, **_k):
            raise RuntimeError("git 을 실행하지 못했다: x")
        rs.extra_branches = boom
        try:
            rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1",
                               "--out", str(self.t / "pack-boom"))
        finally:
            rs.extra_branches = real
        self.assertEqual(rc, 0, out)
        self.assertIn("경고: 로드맵 사본을 읽지 못했다", out)

    def test_worktree_path(self):
        rc, out = self.cli("worktree-path", "--name", "a1")
        self.assertEqual(rc, 0)
        self.assertTrue(out.strip().endswith("/a1"), out)
        self.assertTrue(out.strip().startswith(str(self.w.resolve())), out)
        self.assertEqual(self.cli("worktree-path", "--name", "../x")[0], 2)
        self.assertEqual(self.cli("worktree-path", "--name", "..")[0], 2)


class ParallelTruth(Repo):
    """리더 수리 2 — 공유 스위트 잠금 경로 · 원장 진행 · 「작업」 표(로드맵 밖 일 포함)."""
    def test_suite_lock_path_and_state(self):
        rc, out = self.cli("suite-lock", "--roadmap", RM)
        self.assertEqual(rc, 0, out)
        path, line = out.splitlines()[:2]
        self.assertEqual(Path(path), suite_lock.lock_path(L.mpath(self.w, RM).parent))
        self.assertEqual(line, "스위트 잠금: 비어 있음")
        Path(path).mkdir(parents=True)
        (Path(path) / "owner").write_text("%d impl t\n" % os.getppid(), encoding="utf-8")
        _rc, out = self.cli("suite-lock", "--roadmap", RM)
        self.assertIn("주인 %d impl t" % os.getppid(), out)
        self.assertIn("잡은 시각", out)

    def test_progress_shows_last_line_and_age(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        led = self.t / "progress.md"
        led.write_text("# 진행\n\n- Task 1 끝\n- Task 2 스위트 잠금 대기\n", encoding="utf-8")
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "실행 원장",
                 "--cells", "A1 · plan.md · %s · 0" % led)
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "실행 원장",
                 "--cells", "A2 · plan2.md · %s · 0" % (self.t / "none.md"))
        rc, out = self.cli("progress", "--roadmap", RM)
        self.assertEqual(rc, 0, out)
        self.assertTrue(out.startswith("기준 "), out)
        self.assertIn("A1 · plan.md · 마지막 고침", out)
        self.assertIn("분 전) · - Task 2 스위트 잠금 대기", out)
        self.assertIn("A2 · plan2.md · 원장을 읽지 못했다", out)

    def test_progress_empty(self):
        rc, out = self.cli("progress", "--roadmap", RM)
        self.assertEqual(rc, 0)
        self.assertIn("실행 원장 없음", out)

    def test_works_table_holds_outside_roadmap_rows(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "작업",
                           "--cells", "수리 PR · fix/conductor-parallel-truth · 로드맵 밖 · 구현 · conductor-fix2 · ~/x/design.md")
        self.assertEqual(rc, 0, out)
        rows = cs.load(L.mpath(self.w, RM), RM)["작업"]
        self.assertEqual(rows, [{"종류": "수리 PR", "이름": "fix/conductor-parallel-truth", "에픽": "로드맵 밖",
                                 "단계": "구현", "담당": "conductor-fix2", "근거": "~/x/design.md"}])
        rc, _out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "작업", "--cells", "a · b · c")
        self.assertEqual(rc, 2)


class RepoSettingsAdd(Repo):
    """기계 상태 `## 레포 설정` 은 옛 절이다 — 검사받는 하위 agent 도 쓸 수 있는 파일이라 스위트 대조가 읽지 않는다.
    `ledger add` 는 그 절(과 다른 옛 절)에 쓰지 않고, 사용자 답은 `merge_check.py run --test-command` 로 그 호출에만
    넘기라고 알린다(rc 2, 아무것도 쓰지 않는다)."""
    def setUp(self):
        super().setUp()
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "쌓인 기록", "--cells", "R1 · 절 · 글")
        self.assertEqual(rc, 0, out)
        self.before = L.mpath(self.w, RM).read_bytes()

    def refused(self, section, cells):
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", section, "--cells", cells)
        self.assertEqual(rc, 2, out)
        self.assertEqual(L.mpath(self.w, RM).read_bytes(), self.before, "거부면 기계 상태가 바이트까지 그대로다")
        return out

    def test_repo_settings_section_is_refused(self):
        for cells in ("test_command · make test", "test_failure_pattern · ^FAIL: (.+)$"):
            out = self.refused("레포 설정", cells)
            self.assertIn("merge_check.py run", out, cells)
            self.assertIn("--test-command", out, cells)
            self.assertIn(".devbrew.md", out, cells)

    def test_other_retired_section_is_refused(self):   # 옛 절은 쓰고 나서 버린다 — 「적었다」 고 말하지 않는다
        out = self.refused("시작 승인", "%s · 2026-10-18 10:00 · 남은 에픽 2" % SID)
        self.assertNotIn("적었다", out)

    def test_live_section_is_written(self):   # 양의 짝
        rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "쌓인 기록", "--cells", "R2 · 절 · 글")
        self.assertEqual(rc, 0, out)
        self.assertNotEqual(L.mpath(self.w, RM).read_bytes(), self.before)


ANSWER = "- 미룸 답 · 2026-12-23 · 2e6f29cc · 버림 · 「버린다」"


def run_told_drop(out):
    """멈춤 글 끝에 적힌 drop 명령을 bash 로 그대로 돌린다 — (종료 코드, 출력)."""
    told = out[out.index("conductor_ledger.py "):].strip()
    p = subprocess.run(["bash", "-c", "%s %s/%s" % (shlex.quote(sys.executable), shlex.quote(str(SCRIPTS)), told)],
                       capture_output=True, encoding="utf-8")
    return p.returncode, p.stdout + p.stderr


def team_tree(case, layout="team"):
    """작업 폴더에 해결자의 roadmaps_dir 아래 팀 tq 의 로드맵(머리말 `layout: <값>`, None 이면 그 줄 없음)과 과제 E1 의
    INTENT.md(틀을 render_intent 로 채운 것) · 빈 design.md 를 쓴다 — (INTENT.md, design.md) 경로."""
    rd = repo_defaults.resolve(str(case.w))["values"]["roadmaps_dir"]
    team = TL.team_from_roadmap(rd, rd + "tq/" + TL.ROADMAP_FILE)
    (case.w / team.job("E1")).mkdir(parents=True)
    head = "---\ntype: roadmap\nsource_brief: b.md\n" + ("layout: %s\n" % layout if layout else "") + "---\n\n# tq\n"
    (case.w / team.roadmap).write_text(head, encoding="utf-8")
    tmpl = (TF.TEMPLATES / TL.INTENT_FILE).read_text(encoding="utf-8")
    intent = case.w / team.intent("E1")
    intent.write_text(TF.render_intent(tmpl, "E1", TF.KIND_EPIC, team.roadmap, "목표 한 줄", "원문 한 줄", "- 없음"),
                      encoding="utf-8")
    design = case.w / team.design("E1")
    design.write_text("", encoding="utf-8")
    return intent, design


class TeamRecords(Repo):   # R1 AC16
    def test_record_goes_to_the_job_file(self):
        intent, design = team_tree(self)
        before = design.read_bytes()
        rc, out = self.cli("record", "--spec", str(design), "--line", "결정 · 2026-11-20 · 이대로 간다")
        self.assertEqual(rc, 0, out)
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")), ["- 결정 · 2026-11-20 · 이대로 간다"])
        self.assertEqual(design.read_bytes(), before)                    # 설계문서에는 쓰지 않는다
        self.assertIn(str(intent), out); self.assertIn("결정 기록", out)   # 쓴 자리를 낸다
        self.assertIn("적었다(커밋은 리더가)", out)
        rc, out = self.cli("record", "--spec", str(intent), "--line", "- 결정 · 2026-11-21 · 막힘을 풀었다")
        self.assertEqual((rc, len(TF.decision_lines(intent.read_text(encoding="utf-8")))), (0, 2), out)

    def test_approval_by_arguments_is_refused_while_the_gate_is_on(self):   # AC3 — 사람 줄은 record --human 으로만
        intent, design = team_tree(self)
        before = intent.read_bytes()
        rc, out = self.cli("record", "--spec", str(design), "--approval", "--date", "2026-11-20", "--choice", "이대로 승인 (권장)")
        self.assertEqual(rc, 2, out)
        self.assertIn("record --human", out)
        self.assertEqual(intent.read_bytes(), before)

    def test_old_args_open_while_the_gate_is_off(self):   # 붉어지는 변이: 옛 인자 막기가 관문이 꺼져도 늘 적용된다
        intent, _design = team_tree(self)
        (self.w / ".devbrew.md").write_text("---\nhuman_gate: 끔\n---\n", encoding="utf-8")
        sh(self.w, "add", ".devbrew.md")
        sh(self.w, "commit", "-qm", "관문 끔")
        sh(self.w, "push", "-q", "origin", "trunk")
        sh(self.w, "fetch", "-q", "origin")
        self.assertFalse(L._gate_on(self.w))   # 양성 대조 — 기본 브랜치의 설정을 읽었다
        rc, out = self.cli("record", "--spec", str(intent), "--approval", "--date", "2026-11-20", "--choice", "승인 — 계획 담당자에게")
        self.assertEqual(rc, 0, out)
        self.assertIn("- spec 승인 · 2026-11-20 · 「승인 — 계획 담당자에게」", intent.read_text(encoding="utf-8"))

    def _human_state(self):
        """record --human 이 쓸 답을 찾는 상태 — 아래 협력자들은 막고 쓰기 전 자가 검사(HL.match)만 바꿔 본다."""
        from unittest import mock
        intent, _design = team_tree(self)
        rd = repo_defaults.resolve(str(self.w))["values"]["roadmaps_dir"]
        team = TL.team_from_roadmap(rd, rd + "tq/" + TL.ROADMAP_FILE)
        rev = "abc12345"
        target = L.Target(team, "E1", L.HL.KIND_SPEC, None, team.design("E1"), L.HL.head("E1", rev), None, rev, "t" * 40, (), None)
        ans = L.session_record.Answer(SID, "00000000-0000-4000-8000-000000000001", 1, L.HL.head("E1", rev) + " — 질문",
                                      "승인 — 계획 담당자에게", L.session_record.HUMAN, "", "2026-11-20T12:00:00.000Z")
        for patch in (mock.patch.object(L, "_human_target", return_value=target),
                      mock.patch.object(L.cs, "holder", return_value=SID),
                      mock.patch.object(L.session_record, "locate", return_value=Path("x")),
                      mock.patch.object(L.session_record, "answers", return_value=[ans]),
                      mock.patch.object(L, "_job_lines", return_value=([], []))):
            patch.start()
            self.addCleanup(patch.stop)
        return intent, ["record", "--human", "spec 승인", "--roadmap", team.roadmap, "--job", "E1"]

    def test_record_human_checks_itself_before_writing(self):   # 쓰기 전에 쓰려는 줄을 대조 판정에 한 번 더 건다(설계 §2)
        from unittest import mock
        intent, args = self._human_state()
        before = intent.read_bytes()
        with mock.patch.object(L.HL, "match", return_value=L.HL.Verdict(L.HL.MISMATCH, "x", None, "")):
            rc, out = self.cli(*args)
        self.assertEqual(rc, 1, out)
        self.assertIn(L.HL.MISMATCH, out)
        self.assertEqual(intent.read_bytes(), before)
        with mock.patch.object(L.HL, "match", return_value=L.HL.Verdict(L.HL.UNCHECKED, "x", None, "")):
            rc, out = self.cli(*args)
        self.assertEqual(rc, 3, out)
        self.assertEqual(intent.read_bytes(), before)
        with mock.patch.object(L.HL, "match", return_value=L.HL.Verdict(L.HL.PASS, "x", None, "")):   # 양성 대조
            rc, out = self.cli(*args)
        self.assertEqual(rc, 0, out)
        self.assertNotEqual(intent.read_bytes(), before)

    def test_record_human_self_check_gets_the_whole_scope(self):   # a12.7b — 쓰기 전 자가 검사가 받는 Scope: 과제 · 끝 · 이미 있는 줄 · 이력 · 쓰려던 줄
        from unittest import mock
        intent, args = self._human_state()
        seen = []

        def spy(scope, raw):
            seen.append((scope, raw))
            return L.HL.Verdict(L.HL.PASS, "x", None, "")
        existing = "- 결정 · 2026-11-19 · 앞에 있던 줄"
        with mock.patch.object(L.HL, "match", side_effect=spy), \
                mock.patch.object(L, "_job_lines", return_value=([existing], [])):
            rc, out = self.cli(*args)
        self.assertEqual(rc, 0, out)
        self.assertEqual(len(seen), 1, seen)
        scope, raw = seen[0]
        self.assertEqual(scope.job, "E1")
        self.assertEqual(scope.tip, "t" * 40)
        self.assertEqual(scope.lines, (existing,))
        self.assertIsNotNone(scope.sessions)
        self.assertTrue(raw.startswith("- spec 승인 · 2026-11-20 · 「승인 — 계획 담당자에게」"), raw)
        self.assertIn(raw, intent.read_text(encoding="utf-8"))   # 판정에 건 줄이 곧 쓴 줄이다

    def test_human_commands_refuse_a_roadmap_the_team_layout_rejects(self):   # a12.7c — team 형식 머리말이지만 team_from_roadmap 이 거절하는 자리
        rd = repo_defaults.resolve(str(self.w))["values"]["roadmaps_dir"]
        try:
            TL.team_from_roadmap(rd, RM)
            self.fail("이 자리는 team_from_roadmap 이 거절해야 한다: %s" % RM)
        except ValueError as exc:
            reason = str(exc)
        (self.w / RM).write_text("---\ntype: roadmap\nsource_brief: b.md\nlayout: team\n---\n\n# tq\n", encoding="utf-8")
        rc, out = self.cli("ask-head", "--human", "spec 승인", "--roadmap", RM, "--job", "E1")
        self.assertEqual(rc, 2, out)
        self.assertIn(reason, out)
        self.assertNotIn("team 형식 로드맵이 아니다", out)   # 옛 형식 거절과 다른 길이다

    def test_plan_and_retry_names_round_trip(self):   # 걸음 건너뜀의 관문 이름 ↔ 묶음 차례
        self.assertEqual(L._retry_of(L.HL.retry_name(2, 3)), (2, 3))
        self.assertEqual(L._retry_of(L.HL.retry_name(None, 3)), (None, 3))
        raw = L.HL.render(L.HL.KIND_PLAN, "2026-11-20", "계획대로 구현한다", "plan-12.md", "abc12345", SID,
                          "00000000-0000-4000-8000-000000000001#1")
        parsed = L.HL.parse(raw)
        self.assertIsNotNone(parsed, raw)
        self.assertEqual(parsed.plan, 12)

    def test_human_commands_refuse_the_old_format(self):   # 옛 형식 로드맵에서는 사용법 어긋남
        for cmd in (("ask-head",), ("record",)):
            rc, out = self.cli(*cmd, "--human", "spec 승인", "--roadmap", RM, "--job", "A1")
            self.assertEqual(rc, 2, (cmd, out))
            self.assertIn("team 형식", out)

    def test_same_line_again_is_not_written_twice(self):
        intent, _design = team_tree(self)
        rc, _o = self.cli("record", "--spec", str(intent), "--line", "결정 · 2026-11-21 · 한 번")   # `- ` 없이도 받는다
        self.assertEqual(rc, 0, _o)
        before = intent.read_bytes()
        rc, out = self.cli("record", "--spec", str(intent), "--line", "- 결정 · 2026-11-21 · 한 번")
        self.assertEqual(rc, 0, out)
        self.assertEqual(intent.read_bytes(), before)
        self.assertIn("이미 있어 쓰지 않았다", out)
        self.assertNotIn("적었다", out)

    def test_receipt_line_from_job_results_chains(self):   # job_results check 가 내는 줄 → record → received
        intent, _design = team_tree(self)
        line = TF.received_line("2026-11-22", "implement-plan-1-1.md", "a" * 40, "대조 통과 — AC 3개")
        rc, out = self.cli("record", "--spec", str(intent), "--line", line)
        self.assertEqual(rc, 0, out)
        good, broken = TF.received(intent.read_text(encoding="utf-8"))
        self.assertEqual(([g.raw for g in good], broken), ([line], []))
        self.assertEqual((good[0].name, good[0].commit), ("implement-plan-1-1.md", "a" * 40))

    def test_record_refuses_lines_outside_the_seven_kinds(self):
        intent, _design = team_tree(self)
        before = intent.read_bytes()
        for line in ("- 메모 · 2026-11-20 · 글", "- 결정 · 11/20 · 글", "- 결과 받음 · 2026-11-20 · 받았다"):
            rc, out = self.cli("record", "--spec", str(intent), "--line", line)
            self.assertEqual(rc, 2, (line, out))
            self.assertNotIn("적었다", out)
            if line.startswith("- 메모"):   # 종류 밖 줄 — 사유가 결정 기록의 종류 이름을 담는다(argparse 사용법 오류와 가른다)
                self.assertIn(TF.DECISION_KINDS[0], out, line)
        self.assertEqual(intent.read_bytes(), before)

    def test_confirm_line_without_a_date_cell_is_accepted(self):   # 넘김 확인 줄은 날짜 칸이 없는 꼴이다
        intent, design = team_tree(self)
        line = cs.confirm_line("E1", design.relative_to(self.w).as_posix(), "넘길 일", "받았다")
        rc, out = self.cli("record", "--spec", str(intent), "--line", line)
        self.assertEqual(rc, 0, out)
        self.assertIn(line, intent.read_text(encoding="utf-8").split("\n"))

    def test_guide_example_lines_are_accepted(self):   # 설계 AC9 · §1.8 — 걸음 3 지시서의 보기 줄을 그대로 record · flush 에 준다
        plugin = SCRIPTS.parent
        toc = TOC.load(plugin)
        guide = TOC.resolve(plugin, next(s.guide for s in toc.steps if s.number == 3)).read_text(encoding="utf-8")
        want = "- 병렬 답 · 2026-11-25 · 09:30 · 「병렬 (권장)」 · 준비 에픽 E4"   # 형식 정본의 꼴 `- <종류> · <YYYY-MM-DD> · …` — 시각은 날짜 다음 칸(§1.8)

        def fill(s):   # 꺾쇠 자리를 아는 값으로 — 날짜 칸에 시각 자리가 붙어 있으면 그 칸에도 시각을 채운다(그 꼴은 record 가 거절한다)
            s = re.sub(r"<YYYY-MM-DD( HH:MM)?>", lambda m: "2026-11-25" + (" 09:30" if m.group(1) else ""), s)
            s = s.replace("<HH:MM>", "09:30")
            s = re.sub(r"<(?:B…|A|에픽)>", "E4", s.replace("<고른 선택지>", "병렬 (권장)"))
            self.assertNotIn("<", s, s)   # 모든 꺾쇠 자리를 채웠다
            return s
        intent, design = team_tree(self)
        fresh = intent.read_text(encoding="utf-8")
        spec = self.w / "s.md"
        cases = ((spec, "옛 형식 설계문서의 지휘 기록", lambda: L.section_lines(spec.read_text(encoding="utf-8"), L.RECORD_HEADING) or []),
                 (design, "team 형식 과제 파일의 결정 기록", lambda: TF.decision_lines(intent.read_text(encoding="utf-8"))))
        with self.subTest("병렬 답 보기 줄 → record --line"):
            par = re.search(r'--line "((?:- )?병렬 답 · [^"]*)"', guide)
            self.assertIsNotNone(par, "걸음 3 지시서에 병렬 답 보기 줄(record --line)이 없다")
            line = fill(par.group(1))
            for target, where, lines_of in cases:
                spec.write_text(SPEC_DOC, encoding="utf-8")
                intent.write_text(fresh, encoding="utf-8")
                rc, out = self.cli("record", "--spec", str(target), "--line", line)
                self.assertEqual(rc, 0, (where, out))
                self.assertIn(L._bullet(line), [l.strip() for l in lines_of()], where)
            self.assertEqual(L._bullet(line), want)
        with self.subTest("쌓인 기록 줄 보기 → add --section 쌓인 기록 → flush"):
            pend = re.search(r'--section "쌓인 기록" --cells "([^"]*)"', guide)
            self.assertIsNotNone(pend, "걸음 3 지시서에 쌓인 기록 줄 보기(add --cells)가 없다")
            cells = fill(pend.group(1))
            epic, section, text = cells.split(" · ", 2)
            self.assertEqual((epic, section, text), ("E4", "지휘 기록", want))
            self.cli("claim", "--roadmap", RM, "--session", SID)
            for target, where, lines_of in cases:
                spec.write_text(SPEC_DOC, encoding="utf-8")
                intent.write_text(fresh, encoding="utf-8")
                self.assertNotIn(want, [l.strip() for l in lines_of()], where)   # 양성 짝 — 옮기기 전에는 없다
                rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "쌓인 기록", "--cells", cells)
                self.assertEqual(rc, 0, (where, out))
                rc, out = self.cli("flush", "--roadmap", RM, "--session", SID, "--epic", epic, "--spec", str(target))
                self.assertEqual(rc, 0, (where, out))
                self.assertIn("1줄을 옮겼고", out, where)
                self.assertIn(want, [l.strip() for l in lines_of()], where)

    def test_old_layout_and_other_paths_behave_as_before(self):
        intent, design = team_tree(self, layout=None)           # 머리말에 layout 이 없는 로드맵의 같은 자리
        before = intent.read_bytes()
        rc, out = self.cli("record", "--spec", str(design), "--line", "- 메모 한 줄")
        self.assertEqual(rc, 0, out)
        self.assertIn("## 지휘 기록\n\n- 메모 한 줄\n", design.read_text(encoding="utf-8"))
        self.assertTrue(out.startswith("적었다(커밋은 리더가) — "), out)   # 옛 글 그대로
        self.assertEqual(intent.read_bytes(), before)
        notes = self.w / "notes.md"                                 # 로드맵 폴더 밖의 문서
        rc, out = self.cli("record", "--spec", str(notes), "--line", "- 메모 한 줄")
        self.assertEqual(rc, 0, out)
        self.assertEqual(notes.read_text(encoding="utf-8"), "---\ntype: note\n---\n\n## 지휘 기록\n\n- 메모 한 줄\n")
        self.assertTrue(out.startswith("적었다(커밋은 리더가) — %s: - 메모 한 줄" % notes), out)

    def test_team_job_path_without_roadmap_stops(self):   # 로드맵 파일이 없으면 team 인지 모르지만 설계문서에 쓰지도 않는다 — 옛 형식 로드맵(RM)만 있는 레포에서도 같다
        intent, design = team_tree(self)
        (self.w / str(intent.parent.parent.parent / TL.ROADMAP_FILE)).unlink()
        self.assertTrue((self.w / RM).is_file())   # 양성 대조 — 옛 형식 로드맵은 있다
        design.write_text("# 설계\n", encoding="utf-8")
        before, before_intent = design.read_bytes(), intent.read_bytes()
        rc, out = self.cli("record", "--spec", str(design), "--line", "- 메모 한 줄")
        self.assertEqual(rc, 3, out)
        self.assertIn("team 과제 폴더 꼴의 경로인데 그 팀의 로드맵", out)
        self.assertEqual(design.read_bytes(), before)
        self.assertEqual(intent.read_bytes(), before_intent)

    def test_intent_without_decision_section_is_uncheckable(self):
        intent, design = team_tree(self)
        broken = intent.read_text(encoding="utf-8").replace("## 결정 기록", "## 다른 칸")
        intent.write_text(broken, encoding="utf-8")
        rc, out = self.cli("record", "--spec", str(design), "--line", "- 결정 · 2026-11-20 · 글")
        self.assertEqual(rc, 3, out)
        self.assertIn("결정 기록 칸을 읽지 못했다", out)
        self.assertEqual((intent.read_text(encoding="utf-8"), design.read_text(encoding="utf-8")), (broken, ""))

    def test_unknown_layout_is_uncheckable(self):
        intent, design = team_tree(self, layout="no-such")
        before = (intent.read_bytes(), design.read_bytes())
        rc, out = self.cli("record", "--spec", str(design), "--line", "- 결정 · 2026-11-20 · 글")
        self.assertEqual(rc, 3, out)
        self.assertIn("모르는 형식", out)
        self.assertIn("no-such", out)
        self.assertEqual((intent.read_bytes(), design.read_bytes()), before)

    def pend(self, *texts):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        for text in texts:
            rc, out = self.cli("add", "--roadmap", RM, "--session", SID, "--section", "쌓인 기록", "--cells", "E1 · 지휘 기록 · " + text)
            self.assertEqual(rc, 0, out)

    def test_flush_and_write_sections(self):
        intent, design = team_tree(self)
        self.pend("- 결정 · 2026-11-20 · 하나", "- 결정 · 2026-11-20 · 하나")
        before = design.read_bytes()
        rc, out = self.cli("flush", "--roadmap", RM, "--session", SID, "--epic", "E1", "--spec", str(design))
        self.assertEqual(rc, 0, out)
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")), ["- 결정 · 2026-11-20 · 하나"])
        self.assertIn("1줄을 옮겼고 1줄은 이미 있어", out)
        self.assertIn(str(intent), out)
        self.assertIn("(커밋은 리더가)", out)
        self.assertEqual(design.read_bytes(), before)
        rc, out = self.cli("pending", "--roadmap", RM, "--epic", "E1")
        self.assertIn("쌓인 기록 없음", out)
        r = self.w / "r.md"
        r.write_text("- Ruling: a\n", encoding="utf-8")
        rc, out = self.cli("write-sections", "--spec", str(design), "--plan", "p.md", "--rulings", str(r),
                           "--impl-line", "x", "--counts", "y")
        self.assertEqual(rc, 0, out)
        self.assertEqual(design.read_bytes(), before)
        self.assertIn("team 형식 — 설계문서를 고치지 않았다", out)
        self.assertIn(str(intent), out)

    def test_answer_lines_are_written_only_by_defer_answer(self):   # 표와 맞춰 보지 않은 답 줄은 상태 계산이 답으로 읽는다
        intent, design = team_tree(self)
        before = intent.read_bytes()
        line = "- 미룸 답 · 2026-12-23 · 2e6f29cc · 버림 · 「버린다」"
        for text in (line, line[2:]):
            rc, out = self.cli("record", "--spec", str(design), "--line", text)
            self.assertEqual((rc, intent.read_bytes()), (2, before), out)
            self.assertIn("defer-answer", out)
        self.pend("- 결정 · 2026-11-20 · 하나")
        path = L.mpath(self.w, RM)   # add 는 답 줄을 받지 않는다 — 다른 길로 든 줄을 흉내 낸다
        path.write_text(path.read_text(encoding="utf-8").replace("결정 · 2026-11-20 · 하나", line[2:]), encoding="utf-8")
        self.assertIn(line[2:], self.cli("pending", "--roadmap", RM, "--epic", "E1")[1])   # 양성 대조
        rc, out = self.cli("flush", "--roadmap", RM, "--session", SID, "--epic", "E1", "--spec", str(design))
        self.assertEqual((rc, intent.read_bytes()), (2, before), out)
        self.assertIn("defer-answer", out)
        self.assertIn(line[2:], self.cli("pending", "--roadmap", RM, "--epic", "E1")[1])   # 쌓인 줄은 그대로 남는다

    def test_flush_names_the_answer_line_and_the_drop_that_removes_it(self):   # 붉어지는 변이: c_flush 가 drop 길을 넘기지 않는다
        intent, design = team_tree(self)
        flush = ("flush", "--roadmap", RM, "--session", SID, "--epic", "E1", "--spec", str(design))
        for line in (ANSWER, ANSWER[2:]):
            with self.subTest(line):
                before = intent.read_bytes()
                rest = "결정 · 2026-11-20 · 나머지 %d" % len(line)
                self.pend(rest)
                L.update(self.w, RM, SID, lambda d: d["쌓인 기록"].insert(0, {"에픽": "E1", "절": "지휘 기록", "글": line}))   # 옛 판이 쌓은 줄
                rc, out = self.cli(*flush)
                self.assertEqual((rc, intent.read_bytes()), (2, before), out)
                self.assertIn(line, out)
                self.assertIn("defer-answer", out)
                rc, said = run_told_drop(out)
                self.assertEqual(rc, 0, said)
                self.assertEqual([r["글"] for r in cs.load(L.mpath(self.w, RM), RM)["쌓인 기록"]], [rest])
                rc, out = self.cli(*flush)
                self.assertEqual(rc, 0, out)
                self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8"))[-1], "- " + rest)
        rc, out = self.cli("record", "--spec", str(design), "--line", ANSWER)
        self.assertEqual(rc, 2, out)
        self.assertNotIn("drop", out)   # 쌓인 줄이 아니다

    def test_told_answer_line_word_has_no_escaped_quote(self):   # 대화형 bash 3.2 의 `!` 확장은 `$'…'` 안의 `\'` 를 따옴표의 끝으로 본다
        for text in ("\u200d' !?drop? ' ; touch CANARY #", "it's \\ !x 👩\u200d💻"):
            with self.subTest(text):
                word = L._shell_word("글=" + text)
                self.assertTrue(word.startswith("$'") and word.endswith("'"), word)   # 양성 대조 — 바이트 꼴이다
                self.assertNotIn("'", word[2:-1])
                p = subprocess.run(["bash", "-c", "printf %s " + word], capture_output=True, encoding="utf-8")
                self.assertEqual(p.stdout, "글=" + text)

    def test_flush_refuses_a_line_outside_the_kinds_and_keeps_pending(self):
        intent, design = team_tree(self)
        self.pend("- 결정 · 2026-11-20 · 하나", "메모 한 줄")
        before = intent.read_bytes()
        rc, out = self.cli("flush", "--roadmap", RM, "--session", SID, "--epic", "E1", "--spec", str(design))
        self.assertEqual(rc, 2, out)
        self.assertIn(TF.DECISION_KINDS[0], out)   # 종류 밖 줄 — 사유가 결정 기록의 종류 이름을 담는다
        self.assertEqual(intent.read_bytes(), before)
        rc, out = self.cli("pending", "--roadmap", RM, "--epic", "E1")
        self.assertIn("- 메모 한 줄", out)
        self.assertIn("- - 결정 · 2026-11-20 · 하나", out)


class UncountedBlock(Repo):   # Q18 — 「브랜치 없음」 과 「브랜치를 읽지 못함」 은 다르다
    STOP_A1 = "A1 의 단계를 세지 못해 브랜치를 읽지 못했다 — 모르는 형식"

    def setUp(self):
        super().setUp()
        text = (self.w / RM).read_text(encoding="utf-8").replace("type: roadmap\n", "type: roadmap\nlayout: no-such\n", 1)
        (self.w / RM).write_text(text, encoding="utf-8")
        sh(self.w, "commit", "-qam", "unknown layout")
        sh(self.w, "push", "-q", "origin", "trunk")
        self.gh_origin()
        self.calls, self.viewed = [], []

    def fake_pr_list(self, cwd, branch, limit=100):
        self.calls.append(branch)
        return ([gh_pr(7, "OPEN", OID1, False)] if branch == "feature/a1" else []), False

    def fake_pr_view(self, cwd, number):
        self.viewed.append(number)
        return gh_pr(number, "OPEN", OID1, False)

    def gh(self, *args):
        from unittest import mock
        with mock.patch.object(L.gh_repo, "pr_list", self.fake_pr_list), \
                mock.patch.object(L.gh_repo, "pr_view", self.fake_pr_view):
            return self.cli(*args)

    def test_handoffs_stop_instead_of_saying_no_branch(self):
        stub = self.t / "bin"
        stub.mkdir()
        (stub / "gh").write_text("#!/bin/sh\necho '[]'\n", encoding="utf-8")
        (stub / "gh").chmod(0o755)
        old = os.environ.get("PATH", "")
        os.environ["PATH"] = str(stub) + os.pathsep + old
        try:
            rc, out = self.cli("pr-handoffs", "--roadmap", RM, "--epic", "A1")
        finally:
            os.environ["PATH"] = old
        self.assertEqual(rc, 3, out)
        self.assertIn(self.STOP_A1, out)
        self.assertNotIn("브랜치 없음", out)

    def test_refresh_skips_uncounted_blocks_and_ends_3(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, out = self.gh("pr-refresh", "--roadmap", RM, "--session", SID)
        self.assertEqual(rc, 3, out)
        self.assertIn(self.STOP_A1, out)
        self.assertIn("A2 의 단계를 세지 못해 브랜치를 읽지 못했다", out)
        self.assertEqual(self.calls, [])
        self.assertEqual(cs.load(L.mpath(self.w, RM), RM)["PR"], [])   # PR 캐시에 줄이 생기지 않았다

    def test_reset_with_uncounted_blocks_keeps_cache(self):   # 비우지 않음이 정답인 관문 — gh 도 update 도 부르기 전에 멈춘다
        self.cli("claim", "--roadmap", RM, "--session", SID)
        L.update(self.w, RM, SID, lambda d: d["PR"].append(cs.no_pr_row("feature/a1", "2026-10-01 10:00", SID)))
        before = L.mpath(self.w, RM).read_bytes()
        rc, out = self.gh("pr-refresh", "--roadmap", RM, "--session", SID, "--reset")
        self.assertEqual(rc, 3, out)
        self.assertIn("세지 못한 블록이 있어 PR 캐시를 비우지 않았다", out)
        self.assertIn(self.STOP_A1, out)
        self.assertEqual(self.calls, [])
        self.assertEqual(L.mpath(self.w, RM).read_bytes(), before)   # 캐시 줄이 그대로
        self.assertEqual([r["브랜치"] for r in cs.load(L.mpath(self.w, RM), RM)["PR"]], ["feature/a1"])

    def test_refresh_epic_stops_before_gh(self):
        self.cli("claim", "--roadmap", RM, "--session", SID)
        before = L.mpath(self.w, RM).read_bytes()
        rc, out = self.gh("pr-refresh", "--roadmap", RM, "--session", SID, "--epic", "A1")
        self.assertEqual(rc, 3, out)
        self.assertIn(self.STOP_A1, out)
        self.assertEqual(self.calls, [])
        self.assertNotIn("PR 캐시:", out)                               # 채우는 고리까지 가지 않고 멈춘다
        self.assertEqual(L.mpath(self.w, RM).read_bytes(), before)

    def test_refresh_fills_countable_blocks_first(self):
        from unittest import mock
        report = {"exit": 3, "blocks": [
            {"id": "A1", "kind": "bundle", "stage": "준비", "branch": "feature/a1", "branches": ["feature/a1"],
             "branch_states": []},
            {"id": "A2", "kind": "bundle", "stage": "알 수 없음", "reason": "모르는 형식", "branch": "feature/a2",
             "branches": [], "branch_states": []}]}
        self.cli("claim", "--roadmap", RM, "--session", SID)
        with mock.patch.object(L, "_status", return_value=report):
            rc, out = self.gh("pr-refresh", "--roadmap", RM, "--session", SID)
        self.assertEqual(rc, 3, out)
        self.assertIn("A2 의 단계를 세지 못해 브랜치를 읽지 못했다 — 모르는 형식", out)
        self.assertEqual(self.calls, ["feature/a1"])
        self.assertEqual([(r["브랜치"], r["번호"]) for r in cs.load(L.mpath(self.w, RM), RM)["PR"]], [("feature/a1", "#7")])

    def test_record_stops_instead_of_saying_mismatch(self):   # pr-record 도 같은 자리에서 멈춘다
        self.cli("claim", "--roadmap", RM, "--session", SID)
        rc, out = self.gh("pr-record", "--roadmap", RM, "--session", SID, "--epic", "A1", "--pr", "7")
        self.assertEqual(rc, 3, out)
        self.assertIn(self.STOP_A1, out)
        self.assertNotIn("맞지 않는다", out)
        self.assertEqual(self.viewed, [])
        self.assertEqual(cs.load(L.mpath(self.w, RM), RM)[cs.EPIC_PR], [])

    def test_predicate_corners(self):
        base = {"id": "X", "stage": "알 수 없음", "reason": "r", "branch": "feature/x", "branches": [], "branch_states": []}
        self.assertEqual(L.uncounted_reason(base), "X 의 단계를 세지 못해 브랜치를 읽지 못했다 — r")
        self.assertIsNone(L.uncounted_reason(dict(base, stage="준비")))           # 브랜치 칸에 이름이 있어도 단계가 준비면 아직 읽을 브랜치가 없다
        self.assertIsNone(L.uncounted_reason(dict(base, branch="")))              # 브랜치 칸에 글이 없다
        self.assertIsNone(L.uncounted_reason(dict(base, branch="없음")))          # 이름을 적지 않았다 — 「브랜치 없음」 이 사실이다
        self.assertIsNotNone(L.uncounted_reason(dict(base, branch="feature/x · feature/y")))
        self.assertIsNone(L.uncounted_reason(dict(base, branches=["feature/x"])))  # 센 브랜치가 있다
        self.assertIsNone(L.uncounted_reason({"id": "Y", "fields": {}, "branches": []}))   # 단계가 없는 로드맵 블록(review-pack)

    def test_copies_do_not_add_branches_to_an_uncounted_block(self):
        from unittest import mock
        blocks = [{"id": "A1", "kind": "bundle", "stage": "알 수 없음", "reason": "r", "branch": "feature/a1", "branches": [],
                   "branch_states": []},
                  {"id": "A2", "kind": "bundle", "stage": "준비", "branch": "feature/a2", "branches": ["feature/a2"],
                   "branch_states": []}]
        warns = []
        with mock.patch("roadmap_status.extra_branches", return_value=({"A1": ["feature/c"], "A2": ["feature/c"]}, 0)):
            got = L._with_copy_branches(self.w, RM, blocks, warns)
        self.assertEqual([b["branches"] for b in got], [[], ["feature/a2", "feature/c"]])

    def test_review_pack_refuses_unknown_layout(self):   # 모르는 형식을 옛 형식 규칙으로 읽지 않는다
        out_dir = self.t / "pack"
        rc, out = self.cli("review-pack", "--roadmap", RM, "--epic", "A1", "--branch", "feature/a1", "--out", str(out_dir))
        self.assertEqual(rc, 3, out)
        self.assertIn("모르는 형식", out)
        self.assertIn("layout: no-such", out)
        self.assertFalse(out_dir.exists())

    def test_team_layout_blocks_are_still_read(self):   # 양의 짝 — 막는 것은 모르는 값뿐이다
        text = (self.w / RM).read_text(encoding="utf-8").replace("layout: no-such\n", "layout: team\n", 1)
        for job in ("A1", "A2"):   # team 형식의 묶음 칸 값
            text = text.replace("- 묶음: %s.md\n" % job, "- 묶음: %s\n" % TL.sources_rel(job))
        (self.w / RM).write_text(text, encoding="utf-8")
        sh(self.w, "commit", "-qam", "team layout")
        sh(self.w, "push", "-q", "origin", "trunk")
        self.assertEqual([b["id"] for b in L._roadmap_blocks(self.w, RM)], ["A1", "A2"])


class PendingSeat(TLS.TeamRepo):   # R3 AC16 · AC21 — 대기 줄의 자리(M14 · M15 · M16). 상태 브랜치는 TeamRepo 가 세운다
    NO_BRANCH = "상태 브랜치가 없어 기계 상태에 쌓았다 — ensure 뒤의 줄부터 상태 브랜치에 쌓는다"
    FOREIGN_LINES = "확인되지 않은 남의 고침이 더한 대기 줄 %d — 옮기지 않았다"
    TAIL = "   (확인되지 않은 남의 고침)"
    UNMEASURED = "남의 고침을 재지 못했다"

    def cli(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = L.main(["--root", str(self.w), *args])
        return rc, buf.getvalue()

    def add(self, cells, session=TLS.SID, name=TLS.ALPHA):
        return self.cli("add", "--roadmap", TLS.rm(name), "--session", session, "--section", "쌓인 기록", "--cells", cells)

    def pending_text(self):
        tip = self.tip()
        return LS.CB.read(str(self.w), tip, self.team.path(LS.CB.PENDING_FILE)) if tip else None

    def machine(self, name=TLS.ALPHA):
        return cs.load(cs.machine_path(TLS.state_root(str(self.w)), TLS.rm(name)), TLS.rm(name))["쌓인 기록"]

    def no_branch(self):
        """상태 브랜치를 만들기 전의 team 로드맵 흉내 — 로컬 · 원격 추적 ref 와 원격의 브랜치를 지운다(F13 · TeamRepo 는 그대로)."""
        for ref in ("refs/heads/conductor/", "refs/remotes/origin/conductor/"):
            self.g("update-ref", "-d", ref + TLS.ALPHA)
        self.g("update-ref", "-d", "refs/heads/conductor/" + TLS.ALPHA, repo=self.o)
        self.assertIsNone(self.tip())   # 양성 대조 — 읽을 끝이 없다

    def plant(self, *lines, label="other"):
        """둘째 클론이 지금 대기 줄 뒤에 줄들을 붙여 올리고 첫 클론이 받아 온다 — 남의 고침."""
        text = (self.pending_text() or "") + "".join(line + "\n" for line in lines)
        return self.foreign_edit(label, {self.team.path(LS.CB.PENDING_FILE): text})

    def intent(self):
        """A1 과제의 INTENT.md(틀을 채운 것)와 설계문서 경로 — flush 가 받는 과제 폴더."""
        (self.w / self.team.job("A1")).mkdir(parents=True, exist_ok=True)
        tmpl = (TF.TEMPLATES / TL.INTENT_FILE).read_text(encoding="utf-8")
        intent = self.w / self.team.intent("A1")
        intent.write_text(TF.render_intent(tmpl, "A1", TF.KIND_EPIC, self.team.roadmap, "목표 한 줄", "원문 한 줄", "- 없음"),
                          encoding="utf-8")
        design = self.w / self.team.design("A1")
        design.write_text("", encoding="utf-8")
        return intent, design

    def flush(self, design):
        return self.cli("flush", "--roadmap", TLS.rm(TLS.ALPHA), "--session", TLS.SID, "--epic", "A1", "--spec", str(design))

    def test_add_goes_to_the_state_branch(self):   # 붉어지는 변이: c_add 의 갈래를 지운다
        rc, out = self.add("A1 · 지휘 기록 · 가")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.pending_text(), "- A1 · 지휘 기록 · 가\n")
        self.assertEqual(self.machine(), [])

    def test_no_branch_yet_goes_to_the_machine_state_and_says_so(self):   # 붉어지는 변이: 알림을 지운다
        self.no_branch()
        rc, out = self.add("A1 · 지휘 기록 · 가")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.machine(), [{"에픽": "A1", "절": "지휘 기록", "글": "가"}])
        self.assertEqual(out, "적었다 — 쌓인 기록: A1 · 지휘 기록 · 가\n[spec-distill] %s\n" % self.NO_BRANCH)

    def test_off_goes_to_the_machine_state_without_a_notice(self):   # AC20 — 붉어지는 변이: availability 검사를 지운다
        self.put({".devbrew.md": "---\nstate_branch: 끔\n---\n"})
        rc, out = self.add("A1 · 지휘 기록 · 가")
        self.assertEqual((rc, out), (0, "적었다 — 쌓인 기록: A1 · 지휘 기록 · 가\n"))
        self.assertEqual(self.machine(), [{"에픽": "A1", "절": "지휘 기록", "글": "가"}])
        self.assertIsNone(self.pending_text())

    def test_old_format_goes_to_the_machine_state_without_a_notice(self):   # AC20 — 붉어지는 변이: 형식 검사를 지운다
        self.claim(BETA)
        rc, out = self.add("B1 · 지휘 기록 · 가", name=BETA)
        self.assertEqual((rc, out), (0, "적었다 — 쌓인 기록: B1 · 지휘 기록 · 가\n"))
        self.assertEqual(self.machine(BETA), [{"에픽": "B1", "절": "지휘 기록", "글": "가"}])

    def test_answer_line_is_refused_on_the_branch(self):   # 붉어지는 변이: c_add 의 _refuse_answer 를 지운다
        self.assertEqual(self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 먼저")[0], 0)   # 양성 대조
        before, tip = self.pending_text(), self.tip()
        self.assertEqual(before, "- A1 · 지휘 기록 · 결정 · 2026-11-20 · 먼저\n")
        for line in (ANSWER, ANSWER[2:]):
            with self.subTest(line):
                rc, out = self.add("A1 · 지휘 기록 · " + line)
                self.assertEqual(rc, 2, out)
                self.assertIn("defer-answer", out)
                self.assertEqual((self.pending_text(), self.tip(), self.machine()), (before, tip, []))

    def test_answer_line_is_refused_before_the_branch_exists(self):   # 붉어지는 변이: c_add 의 _refuse_answer 를 지운다
        self.no_branch()
        self.assertEqual(self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 먼저")[0], 0)   # 양성 대조
        before = self.machine()
        self.assertEqual([r["글"] for r in before], ["결정 · 2026-11-20 · 먼저"])
        for line in (ANSWER, ANSWER[2:]):
            with self.subTest(line):
                rc, out = self.add("A1 · 지휘 기록 · " + line)
                self.assertEqual(rc, 2, out)
                self.assertIn("defer-answer", out)
                self.assertEqual((self.machine(), self.pending_text()), (before, None))

    def test_flush_names_the_answer_line_and_the_drop_that_removes_it(self):   # 붉어지는 변이: _flush_seat 가 drop 길을 넘기지 않는다
        intent, design = self.intent()
        before = intent.read_bytes()
        for line in (ANSWER, "미룸 답 · 2026-12-23 · 2e6f29cc · 버림 · 「it's `x` $y \\ 👩\u200d💻」"):   # 셸이 달리 읽는 글자 · visible 이 바꾸는 글자
            row = {"에픽": "A1", "절": "지휘 기록", "글": line}
            for seat in ("기계 상태", "상태 브랜치"):
                with self.subTest(line=line, seat=seat):
                    if seat == "기계 상태":
                        L.update(self.w, TLS.rm(TLS.ALPHA), TLS.SID, lambda d: d["쌓인 기록"].append(row))
                    else:
                        LS.pending_add(str(self.w), TLS.rm(TLS.ALPHA), TLS.SID, row)
                    rest = "- A1 · 지휘 기록 · 결정 · 2026-11-20 · 나머지\n"
                    self.assertEqual(self.add(rest[2:].strip())[0], 0)
                    rc, out = self.flush(design)
                    self.assertEqual((rc, intent.read_bytes()), (2, before), out)
                    self.assertIn(line[:36], out)
                    self.assertIn("defer-answer", out)
                    self.assertEqual(LS.CB.visible(out.rstrip("\n")), out.rstrip("\n"))
                    rc, said = run_told_drop(out)
                    self.assertEqual(rc, 0, said)
                    self.assertEqual((self.machine(), self.pending_text()), ([], rest))
                    rc, out = self.flush(design)
                    self.assertEqual(rc, 0, out)
                    self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")), ["- 결정 · 2026-11-20 · 나머지"])
                    self.assertFalse(self.pending_text())
                    intent.write_bytes(before)

    def test_human_line_is_refused_on_the_branch(self):   # M15 — 붉어지는 변이: is_human 검사를 지운다
        self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 먼저")
        before = self.pending_text()
        rc, out = self.add("A1 · 지휘 기록 · spec 승인 · 2026-11-20 · 이대로 승인")
        self.assertEqual(rc, 2, out)
        self.assertIn("record --human", out)
        self.assertEqual(self.pending_text(), before)
        self.assertEqual(self.machine(), [])

    def test_human_line_is_taken_when_the_gate_is_off(self):   # F19 — 관문이 꺼져 있으면 다른 줄과 같다
        self.put({".devbrew.md": "---\nhuman_gate: 끔\n---\n"})
        rc, out = self.add("A1 · 지휘 기록 · spec 승인 · 2026-11-20 · 이대로 승인")
        self.assertEqual(rc, 0, out)
        self.assertEqual(self.pending_text(), "- A1 · 지휘 기록 · spec 승인 · 2026-11-20 · 이대로 승인\n")

    def test_other_session_is_five(self):   # I7 — 붉어지는 변이: BranchError → Fail 바꾸기를 지운다(3 이 된다)
        rc, out = self.add("A1 · 지휘 기록 · 가", session=TLS.OTHER)
        self.assertEqual(rc, 5, out)
        self.assertIsNone(self.pending_text())

    def test_notice_with_rc_zero_is_not_a_failure(self):   # I7 — leader_seat 의 BranchError(0) 은 알리고 0
        with mock.patch.object(LS, "pending_add", side_effect=LS.CB.BranchError(0, "쓸 수 없어 알린다")):
            rc, out = self.add("A1 · 지휘 기록 · 가")
        self.assertEqual((rc, out), (0, "[spec-distill] 쓸 수 없어 알린다\n"))

    def test_both_seats_are_shown_machine_first(self):   # M14 — 붉어지는 변이: 한 자리만 읽는다
        self.no_branch()
        self.assertEqual(self.add("A1 · 지휘 기록 · 먼저")[0], 0)
        LS.CB.ensure(str(self.w), TLS.rm(TLS.ALPHA), TLS.SID)
        self.assertEqual(self.add("A2 · 지휘 기록 · 나중")[0], 0)
        self.assertEqual(self.pending_text(), "- A2 · 지휘 기록 · 나중\n")   # 양성 대조 — 둘째 줄은 상태 브랜치에
        rc, out = self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA))
        self.assertEqual((rc, out), (0, "- A1 · 먼저\n- A2 · 나중\n"))
        rc, out = self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA), "--epic", "A2")
        self.assertEqual((rc, out), (0, "- 나중\n"))

    def test_foreign_line_is_shown_visibly_and_marked(self):   # S7 — 붉어지는 변이: visible 을 뗀다
        self.add("A1 · 지휘 기록 · 내 줄")
        self.plant("- A1 · 지휘 기록 · 빨강\x1b[31m글")
        rc, out = self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA))
        self.assertEqual(rc, 0, out)
        self.assertNotIn("\x1b", out)
        self.assertEqual(out, "- A1 · 내 줄\n- A1 · 빨강\\x1b[31m글%s\n" % self.TAIL)

    def test_a_large_pending_list_goes_to_a_file(self):
        self.plant(*["- A1 · 지휘 기록 · 줄 %d" % n for n in range(3000)])
        rc, out = self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA))
        self.assertEqual(rc, 0)
        self.assertLess(len(out.encode("utf-8")), 4000)
        self.assertNotIn("확인할 끝", out)
        found = [w for w in out.split() if w.endswith("report.txt")]
        self.assertIn("줄 2999", Path(found[0]).read_text(encoding="utf-8"))

    def test_a_large_pending_list_still_tells_the_malformed_lines(self):
        self.plant("- 칸이 하나뿐인 줄", *["- A1 · 지휘 기록 · 줄 %d" % n for n in range(3000)])
        rc, out = self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA))
        self.assertEqual(rc, 0, out)
        self.assertIn(LS.PENDING_ODD % 1, out)
        self.assertIn(LS.FOREIGN % 3000, out)   # 꼴 틀린 줄의 알림이 있어도 남의 고침 수를 낸다
        found = [w for w in out.split() if w.endswith("report.txt")]
        self.assertIn("줄 2999", Path(found[0]).read_text(encoding="utf-8"))   # 목록은 파일로 갔다

    def test_large_pending_lists_of_different_epics_do_not_share_a_file(self):
        epics = ("A1", "A2", "로드맵 밖", "로드맵/밖")
        self.plant(*["- %s · 지휘 기록 · 줄 %d" % (epic, n) for n in range(2000) for epic in epics])
        seen = {}
        for epic in (None,) + epics:
            rc, out = self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA), *(["--epic", epic] if epic else []))
            self.assertEqual(rc, 0, out[:2000])
            path = Path([w for w in out.split() if w.endswith("report.txt")][0])
            self.assertNotIn(path, seen)
            seen[path] = path.read_bytes()
            if epic:
                self.assertIn(epic, path.read_text(encoding="utf-8").splitlines()[0])
        self.assertEqual({path: path.read_bytes() for path in seen}, seen)   # 뒤의 부름이 앞의 파일을 바꾸지 않았다

    def test_same_line_twice_stays_twice(self):   # 다중집합 — 붉어지는 변이: 이미 있는 줄을 거른다
        for _ in range(2):
            self.assertEqual(self.add("A1 · 지휘 기록 · 같은 줄")[0], 0)
        self.assertEqual(self.pending_text(), "- A1 · 지휘 기록 · 같은 줄\n" * 2)

    def test_drop_removes_a_foreign_human_line(self):   # S8 — 붉어지는 변이: c_drop 의 갈래를 지운다
        self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 남길 줄")
        self.plant("- A1 · 지휘 기록 · spec 승인 · 2026-11-20 · 남이 넣음")
        rc, out = self.cli("drop", "--roadmap", TLS.rm(TLS.ALPHA), "--session", TLS.SID, "--section", "쌓인 기록",
                           "--where", "글=spec 승인 · 2026-11-20 · 남이 넣음")
        self.assertEqual(rc, 0, out)
        self.assertTrue(out.startswith("지웠다 1줄 — 쌓인 기록: 글=spec 승인 · 2026-11-20 · 남이 넣음\n"), out)
        self.assertEqual(self.pending_text(), "- A1 · 지휘 기록 · 결정 · 2026-11-20 · 남길 줄\n")

    def test_drop_stops_when_the_rows_belong_to_several_epics(self):   # AC9
        def on_machine(epic, text):
            L.update(self.w, TLS.rm(TLS.ALPHA), TLS.SID, lambda d: d["쌓인 기록"].append({"에픽": epic, "절": "지휘 기록", "글": text}))
        drop = ("drop", "--roadmap", TLS.rm(TLS.ALPHA), "--session", TLS.SID, "--section", "쌓인 기록")
        for n, seats in enumerate(("상태 상태", "기계 기계", "기계 상태", "상태 기계")):
            with self.subTest(seats):
                text = "같은 글 %d" % n
                for epic, seat in zip(("A1", "A2"), seats.split()):
                    on_machine(epic, text) if seat == "기계" else self.add("%s · 지휘 기록 · %s" % (epic, text))
                before = self.machine(), self.tip()
                rc, out = self.cli(*drop, "--where", "글=" + text)
                self.assertEqual((rc, self.machine(), self.tip()), (2, *before), out)
                for epic in ("A1", "A2"):
                    self.assertIn("%s · 지휘 기록 · %s" % (epic, text), out)
                rc, out = self.cli(*drop, "--where", "글=" + text, "--where", "에픽=A1")
                left = ["- %s · %s · %s" % tuple(r.values()) for r in self.machine()] + (self.pending_text() or "").splitlines()
                self.assertEqual((rc, [l for l in left if text in l]), (0, ["- A2 · 지휘 기록 · " + text]), out)

    def test_flush_moves_own_duplicates_once_each_and_leaves_the_foreign_line(self):   # AC21
        intent, design = self.intent()
        for _ in range(2):
            self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 내 줄")
        self.plant("- A1 · 지휘 기록 · 결정 · 2026-11-20 · 남의 줄")
        rc, out = self.flush(design)
        self.assertEqual(rc, 0, out)
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")), ["- 결정 · 2026-11-20 · 내 줄"])
        self.assertIn("쌓인 기록 1줄을 옮겼고 1줄은 이미 있어 건너뛰었다(커밋은 리더가)", out)
        self.assertIn("[spec-distill] " + self.FOREIGN_LINES % 1, out)
        self.assertEqual(self.pending_text(), "- A1 · 지휘 기록 · 결정 · 2026-11-20 · 남의 줄\n")   # 내 줄 둘이 하나씩 빠졌다

    def test_flush_leaves_the_foreign_copy_of_an_own_line(self):   # 다중집합 — 남이 내 줄과 같은 줄을 더하면 그 하나는 남는다
        intent, design = self.intent()
        self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 같은 줄")
        self.plant("- A1 · 지휘 기록 · 결정 · 2026-11-20 · 같은 줄")
        self.assertEqual(self.pending_text(), "- A1 · 지휘 기록 · 결정 · 2026-11-20 · 같은 줄\n" * 2)   # 양성 대조
        rc, out = self.flush(design)
        self.assertEqual(rc, 0, out)
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")), ["- 결정 · 2026-11-20 · 같은 줄"])
        self.assertIn("[spec-distill] " + self.FOREIGN_LINES % 1, out)
        self.assertEqual(self.pending_text(), "- A1 · 지휘 기록 · 결정 · 2026-11-20 · 같은 줄\n")   # 하나만 옮기고 하나만 뺐다

    def test_flush_counts_a_malformed_line_as_unconfirmed(self):   # 꼴이 틀린 남의 줄 — 세어 확인 안 된 쪽에 두고 옮기지 않는다
        intent, design = self.intent()
        self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 내 줄")
        self.plant("- 칸이 하나뿐인 줄")
        rc, out = self.flush(design)
        self.assertEqual(rc, 0, out)
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")), ["- 결정 · 2026-11-20 · 내 줄"])
        self.assertIn("[spec-distill] " + self.FOREIGN_LINES % 1, out)
        self.assertEqual(self.pending_text(), "- 칸이 하나뿐인 줄\n")
        tip = self.tip()
        self.assertEqual(LS.confirm(str(self.w), TLS.rm(TLS.ALPHA), TLS.SID, tip)[0], tip)   # 확인한 글의 꼴 틀린 줄은 남의 줄로 세지 않는다
        self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 둘째 줄")
        rc, out = self.flush(design)
        self.assertEqual(rc, 0, out)
        self.assertIn("쌓인 기록 1줄을 옮겼고", out)   # 양성 대조 — flush 가 돌았다
        self.assertNotIn("확인되지 않은 남의 고침이 더한", out)
        self.assertEqual(self.pending_text(), "- 칸이 하나뿐인 줄\n")   # 옮기지도 않는다

    def test_flush_does_not_count_a_malformed_line_that_is_gone(self):   # 남이 더했다가 남이 뺀 꼴 틀린 줄은 지금 없다 — 세지 않는다
        intent, design = self.intent()
        self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 내 줄")
        mine = self.pending_text()
        self.plant("- 칸이 하나뿐인 줄", label="o1")
        self.assertEqual(self.pending_text(), mine + "- 칸이 하나뿐인 줄\n")   # 양성 대조 — 심었다
        self.foreign_edit("o2", {self.team.path(LS.CB.PENDING_FILE): mine})
        rc, out = self.flush(design)
        self.assertEqual(rc, 0, out)
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")), ["- 결정 · 2026-11-20 · 내 줄"])
        self.assertNotIn("확인되지 않은 남의 고침이 더한", out)

    def test_malformed_lines_stay_counted_after_confirm(self):
        _intent, design = self.intent()
        self.plant("- 칸이 하나뿐인 줄")
        LS.confirm(str(self.w), TLS.rm(TLS.ALPHA), TLS.SID, self.tip())
        self.add("A1 · 지휘 기록 · 지울 줄")
        told = LS.PENDING_ODD % 1
        self.assertIn(told, self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA))[1])
        self.assertIn(told, self.cli("drop", "--roadmap", TLS.rm(TLS.ALPHA), "--session", TLS.SID,
                                     "--section", "쌓인 기록", "--where", "글=지울 줄")[1])
        self.assertIn(told, self.flush(design)[1])

    def test_flush_moves_no_pending_line_when_unmeasured(self):   # I11 — 대기 줄 쪽 판정이 None 이면 pending.md 줄은 하나도 옮기지 않는다
        intent, design = self.intent()
        self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 브랜치 줄")
        L.update(self.w, TLS.rm(TLS.ALPHA), TLS.SID, lambda d: (
            d["쌓인 기록"].append({"에픽": "A1", "절": "지휘 기록", "글": "결정 · 2026-11-20 · 기계 줄"}),
            d[cs.TRUST].__setitem__(slice(None), [{"끝": "e" * 40, "까닭": cs.TRUST_WHY[0], "때": LS.CB.stamp(),
                                                    "세션": TLS.SID}])))   # 이 레포에 없는 확인 끝 — 재지 못함
        before = self.pending_text()
        rc, out = self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA), "--epic", "A1")   # 줄은 보이되 남의 줄로 잘못 적지 않는다
        self.assertEqual((rc, out), (0, "- 결정 · 2026-11-20 · 기계 줄\n- 결정 · 2026-11-20 · 브랜치 줄\n"
                                        "[spec-distill] %s\n" % self.UNMEASURED))
        rc, out = self.flush(design)
        self.assertEqual(rc, 0, out)
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")), ["- 결정 · 2026-11-20 · 기계 줄"])
        self.assertIn("[spec-distill] %s\n" % self.UNMEASURED, out)
        self.assertNotIn("확인되지 않은 남의 고침이 더한", out)
        self.assertEqual(self.pending_text(), before)
        self.assertEqual(self.machine(), [])

    def test_flush_moves_no_pending_line_when_a_foreign_blob_is_unreadable(self):   # 닫는 쪽 — 남의 커밋의 글을 못 읽으면 0줄 더함이 아니다
        intent, design = self.intent()
        self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 내 줄")
        planted = self.plant("- A1 · 지휘 기록 · 결정 · 2026-11-20 · 남의 줄")
        self.add("A1 · 지휘 기록 · 결정 · 2026-11-20 · 뒤의 내 줄")   # 내 커밋이 남의 줄을 끝까지 실어 나른다 — 끝의 글은 읽힌다
        blob = self.g("rev-parse", "%s:%s" % (planted, self.team.path(LS.CB.PENDING_FILE)))
        loose = Path(self.g("rev-parse", "--git-path", "objects/%s/%s" % (blob[:2], blob[2:])))
        loose = loose if loose.is_absolute() else self.w / loose
        self.assertTrue(loose.is_file(), loose)   # 양성 대조 — 낱개 객체로 받아 왔다
        loose.chmod(0o644)
        loose.unlink()
        self.assertNotEqual(self.rc("cat-file", "-e", blob), 0)   # 양성 대조 — 정말 못 읽는다
        rc, out = self.flush(design)
        self.assertEqual(rc, 0, out)
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")), [])
        self.assertIn("[spec-distill] %s\n" % self.UNMEASURED, out)
        self.assertEqual(self.pending_text().count("\n"), 3)   # 하나도 빠지지 않았다

    def test_drop_on_a_diverged_branch_changes_nothing(self):   # 남의 끝을 못 읽으면 기계 상태도 건드리지 않고 1
        L.update(self.w, TLS.rm(TLS.ALPHA), TLS.SID, lambda d: d["쌓인 기록"].append({"에픽": "A1", "절": "지휘 기록", "글": "지울 줄"}))
        self.foreign_edit("o1", {self.team.status: "x\n"})
        local = self.g("rev-parse", "refs/heads/conductor/" + TLS.ALPHA)
        mine = self.g("commit-tree", self.g("rev-parse", local + "^{tree}"), "-p", local, "-m", "올리지 못한 내 커밋")
        self.g("update-ref", "refs/heads/conductor/" + TLS.ALPHA, mine, local)
        self.assertEqual(LS.CB.seen_tip(str(self.w), TLS.ALPHA)[0], None)   # 양성 대조 — 정말 갈라졌다
        rc, out = self.cli("drop", "--roadmap", TLS.rm(TLS.ALPHA), "--session", TLS.SID, "--section", "쌓인 기록", "--where", "글=지울 줄")
        self.assertEqual(rc, 1, out)
        self.assertIn(self.UNMEASURED, out)
        self.assertEqual(self.machine(), [{"에픽": "A1", "절": "지휘 기록", "글": "지울 줄"}])

    def fresh(self, tracked=True):
        """로컬 상태 브랜치가 없는 새 클론 흉내. tracked 가 거짓이면 추적 ref 도 없다. 원격에는 그대로 있다."""
        self.g("update-ref", "-d", "refs/heads/conductor/" + TLS.ALPHA)
        if not tracked:
            self.g("update-ref", "-d", "refs/remotes/origin/conductor/" + TLS.ALPHA)

    def cut(self):
        self.g("remote", "set-url", "origin", "file://" + str(self.t / "gone.git"))

    def remote_pending(self):
        return self.g("show", "refs/heads/conductor/%s:%s" % (TLS.ALPHA, self.team.path(LS.CB.PENDING_FILE)), repo=self.o)

    def on_machine(self, text):
        L.update(self.w, TLS.rm(TLS.ALPHA), TLS.SID,
                 lambda d: d["쌓인 기록"].append({"에픽": "A1", "절": "지휘 기록", "글": text}))

    def drop(self, text, session=TLS.SID):
        return self.cli("drop", "--roadmap", TLS.rm(TLS.ALPHA), "--session", session, "--section", "쌓인 기록", "--where", "글=" + text)

    def test_add_in_a_fresh_clone_reaches_the_remote_branch(self):
        for tracked in (True, False):
            with self.subTest(tracked):
                self.fresh(tracked)
                self.assertEqual(self.add("A1 · 지휘 기록 · 줄 %s" % tracked)[0], 0)
                self.assertIn("줄 %s" % tracked, self.remote_pending())
        self.assertEqual(self.machine(), [])

    def test_drop_and_flush_in_a_fresh_clone_work_on_both_seats(self):
        intent, design = self.intent()
        for text in ("지울 줄", "결정 · 2026-12-25 · 옮길 줄"):
            self.add("A1 · 지휘 기록 · " + text)
            self.on_machine(text)
        self.fresh()
        rc, out = self.drop("지울 줄")
        self.assertEqual((rc, out.startswith("지웠다 2줄")), (0, True), out)
        self.fresh()
        self.assertEqual(self.flush(design)[0], 0)
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")), ["- 결정 · 2026-12-25 · 옮길 줄"])
        self.assertEqual((self.machine(), self.remote_pending()), ([], ""))

    def test_a_known_branch_that_cannot_be_fetched_stops_drop_and_flush_untouched(self):
        intent, design = self.intent()
        self.on_machine("지울 줄")
        before, text = self.machine(), intent.read_text(encoding="utf-8")
        self.fresh()
        self.cut()
        self.assertEqual((self.drop("지울 줄")[0], self.flush(design)[0]), (3, 3))
        self.assertEqual((self.machine(), intent.read_text(encoding="utf-8")), (before, text))
        self.assertEqual(self.add("A1 · 지휘 기록 · 새 줄")[0], 0)
        self.assertEqual([r["글"] for r in self.machine()], ["지울 줄", "새 줄"])

    def test_a_tracked_branch_stops_drop_and_flush_even_when_origin_cannot_be_read(self):   # 추적 ref 가 있으면 있는 것을 아는 때다
        intent, design = self.intent()
        self.on_machine("지울 줄")
        before, text = self.machine(), intent.read_text(encoding="utf-8")
        self.fresh()
        real = LS.CB.git

        def broken(root, *a, **k):
            return (128, "", "fatal: 시험\n") if a == ("config", "--get", "remote.origin.url") else real(root, *a, **k)
        with mock.patch.object(LS.CB, "git", side_effect=broken):
            self.assertEqual((self.drop("지울 줄")[0], self.flush(design)[0]), (3, 3))
            self.assertEqual((self.machine(), intent.read_text(encoding="utf-8")), (before, text))
            self.fresh(tracked=False)
            self.assertEqual(self.drop("지울 줄")[0], 0)   # 추적 ref 도 없으면 있는지 모르는 때다
        self.assertEqual(self.machine(), [])

    def test_an_unreachable_unknown_remote_uses_the_machine_seat_and_says_so(self):
        self.on_machine("지울 줄")
        self.fresh(tracked=False)
        self.cut()
        rc, out = self.add("A1 · 지휘 기록 · 새 줄")
        self.assertEqual((rc, "확인하지 못" in out), (0, True), out)
        rc, out = self.drop("지울 줄")
        self.assertEqual((rc, "확인하지 못" in out), (0, True), out)
        self.assertEqual([r["글"] for r in self.machine()], ["새 줄"])

    def test_a_branch_deleted_on_the_remote_is_missing_even_with_an_old_tracking_ref(self):   # 62d33b33#r3.3
        self.on_machine("지울 줄")
        self.fresh()
        self.g("update-ref", "-d", "refs/heads/conductor/" + TLS.ALPHA, repo=self.o)
        self.assertEqual(self.drop("지울 줄")[0], 0)
        self.assertEqual(self.machine(), [])
        self.assertNotEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/conductor/" + TLS.ALPHA), 0)

    def test_a_failure_after_the_first_write_leaves_the_rest_for_the_next_call(self):
        self.add("A1 · 지휘 기록 · 지울 줄")
        self.on_machine("지울 줄")
        with mock.patch.object(LS, "pending_drop", side_effect=LS.CB.BranchError(3, "시험")):
            rc, out = self.drop("지울 줄")
        self.assertEqual((rc, "다시" in out), (3, True), out)
        self.assertEqual((self.machine(), "지울 줄" in self.pending_text()), ([], True))
        self.assertEqual(self.drop("지울 줄")[0], 0)
        self.assertNotIn("지울 줄", self.pending_text())

    def test_a_failure_after_the_branch_lines_are_gone_does_not_say_they_are_left(self):
        """줄을 지운 커밋을 올린 뒤 그 커밋을 기계 상태에 적지 못한 때 — 남은 줄 수는 다시 읽어 센다."""
        _intent, design = self.intent()
        for call in (lambda: self.drop("결정 · 2026-12-25 · 줄"), lambda: self.flush(design)):
            with self.subTest():
                for _ in range(2):   # 같은 줄 둘
                    self.add("A1 · 지휘 기록 · 결정 · 2026-12-25 · 줄")
                self.on_machine("결정 · 2026-12-25 · 줄")
                with mock.patch.object(LS.CB, "record_own", side_effect=cs.MachineError("시험")):
                    rc, out = call()
                self.assertEqual((rc, self.machine(), self.pending_text(), self.remote_pending()), (3, [], "", ""), out)
                self.assertNotIn("상태 브랜치의 2줄", out)
                self.assertIn(L.BRANCH_GONE % 2, out)

    def each_branch_only(self, check):
        """줄이 상태 브랜치에만 있어 그 커밋이 첫 쓰기인 두 명령마다 `check(부르는 함수)` — `flush` 의 줄은 INTENT.md 에 이미 있다."""
        intent, design = self.intent()
        text = "결정 · 2026-12-25 · 줄"
        self.add("A1 · 지휘 기록 · " + text)
        self.assertEqual(self.flush(design)[0], 0)
        self.assertIn(text, intent.read_text(encoding="utf-8"))
        for call in (lambda: self.drop(text), lambda: self.flush(design)):
            with self.subTest():
                self.add("A1 · 지휘 기록 · " + text)
                self.assertEqual((self.machine(), text in self.pending_text()), ([], True))   # 양성 대조 — 상태 브랜치에만 있다
                check(call)

    def test_a_failure_after_the_only_write_on_the_branch_says_the_lines_are_gone(self):
        def check(call):
            with mock.patch.object(LS.CB, "record_own", side_effect=cs.MachineError("시험")):
                rc, out = call()
            self.assertEqual((rc, self.pending_text(), self.remote_pending()), (3, "", ""), out)
            self.assertIn(L.BRANCH_GONE % 1, out)
        self.each_branch_only(check)

    def test_a_failure_before_anything_changed_is_told_as_it_is(self):
        def check(call):
            with mock.patch.object(LS, "pending_drop", side_effect=LS.CB.BranchError(3, "시험")):
                rc, out = call()
            self.assertEqual((rc, out.strip().endswith("시험")), (3, True), out)
            self.assertEqual(self.drop("결정 · 2026-12-25 · 줄")[0], 0)
        self.each_branch_only(check)

    RERUN = re.compile(r"다시 (?:돈|돌|부르|부른|불러|시도|실행)|되풀이")   # 이 명령을 다시 돌리라는 말 — 어느 글에서 왔든

    def assert_unseen(self, out):
        """지웠는지 확인하지 못했다고 끝난 출력 — 앞에 붙은 사유까지 통틀어 다시 돌리라는 말이 없다."""
        self.assertIn(L.BRANCH_UNSEEN % 1, out)
        self.assertRegex(L.CALL_AGAIN, self.RERUN)   # 양성 대조 — 찾는 꼴이 산 글을 알아본다
        self.assertNotRegex(out, self.RERUN)

    def unseen_after(self, broken):
        """`broken`(mock patch)이 상태 브랜치를 읽지 못하게 한 뒤의 실패 — 사유와 앞서 바꾼 자리는 남고 지운 수는 말하지 않는다."""
        for on_machine, text in ((False, "지울 줄"), (True, "지울 다른 줄")):
            with self.subTest(on_machine=on_machine):
                self.add("A1 · 지휘 기록 · " + text)
                if on_machine:
                    self.on_machine(text)

                def fail(*_a, **_k):   # 지우는 걸음부터 읽지 못한다
                    broken.start()
                    raise LS.CB.BranchError(3, "시험")
                try:
                    with mock.patch.object(LS, "pending_drop", side_effect=fail):
                        rc, out = self.drop(text)
                finally:
                    broken.stop()
                self.assertEqual((rc, "시험" in out), (3, True), out)
                self.assert_unseen(out)
                self.assertEqual("기계 상태에서 1줄을 지웠다" in out, on_machine, out)
                self.assertNotIn(L.BRANCH_GONE % 1, out)

    def test_an_error_while_counting_again_keeps_the_first_reason(self):
        self.unseen_after(mock.patch.object(LS.CB, "team_of", side_effect=LS.CB.BranchError(3, "설정")))

    def test_a_tip_that_cannot_be_compared_is_not_counted(self):
        self.unseen_after(mock.patch.object(LS.CB, "seen_tip", return_value=(None, "잴 수 없다")))

    def test_lines_on_a_tracked_tip_that_diverged_meanwhile_are_not_told_as_gone(self):
        text, behind = "지울 줄", self.tip()
        self.add("A1 · 지휘 기록 · " + text)
        self.g("update-ref", LS.CB.ref_of(TLS.ALPHA), behind)   # 줄은 받아 둔 끝에만 있다
        self.on_machine(text)
        real = LS.pending_drop

        def diverge(*args, **kwargs):   # 읽은 뒤 지우기 직전에 로컬이 갈라졌다
            other = self.g("commit-tree", behind + "^{tree}", "-p", behind, "-m", "갈라짐")
            self.g("update-ref", LS.CB.ref_of(TLS.ALPHA), other)
            return real(*args, **kwargs)
        with mock.patch.object(LS, "pending_drop", side_effect=diverge):
            rc, out = self.drop(text)
        self.assertEqual((rc, text in self.remote_pending()), (1, True), out)
        self.assert_unseen(out)
        self.assertEqual(("갈라졌다" in out, LS.SYNC_FIRST in out), (True, True), out)   # 까닭과 맞추는 길은 남는다
        self.assertNotIn(L.BRANCH_GONE % 1, out)
        rc, out = self.drop(text)   # 아무것도 바꾸지 않은 거절은 전처럼 다시 돌리라고 한다
        self.assertEqual((rc, "갈라졌다" in out, LS.SYNC_FIRST in out), (1, True, True), out)
        self.assertRegex(out, self.RERUN)

    def keeps_moving(self, theirs):
        """커밋을 만드는 사이 같은 레포의 다른 쓰기가 끝을 옮긴다 — `theirs` 면 다른 프로세스의 커밋, 아니면 이 프로세스가 만든 커밋으로."""
        real, ref = LS.CB._build_commit, LS.CB.ref_of(TLS.ALPHA)

        def moved(*args, **kwargs):
            made, tip = real(*args, **kwargs), self.g("rev-parse", ref)
            text = LS.CB.MESSAGE % ("시험", (TLS.OTHER if theirs else TLS.SID)[:8])
            self.g("update-ref", ref, self.g("commit-tree", tip + "^{tree}", "-p", tip, "-m", text) if theirs
                   else real(str(self.w), tip, {}, text, True))
            return made
        return mock.patch.object(LS.CB, "_build_commit", side_effect=moved)

    def test_a_branch_that_keeps_moving_does_not_say_to_run_again_once_lines_may_be_gone(self):
        text = "지울 줄"
        for theirs in (True, False):   # 남의 커밋이 끼어 끝이 움직였다 · 내 커밋만으로 움직였다(남은 수를 안다)
            with self.subTest(theirs=theirs):
                self.add("A1 · 지휘 기록 · " + text)
                self.on_machine(text)
                with self.keeps_moving(theirs):
                    rc, out = self.drop(text)
                self.assertEqual((rc, "계속 바뀌어" in out, text in self.pending_text()), (3, True, True), out)
                if theirs:
                    self.assert_unseen(out)
                else:
                    self.assertIn(L.CALL_AGAIN, out)
                self.assertEqual(self.drop(text)[0], 0)

    def test_a_failure_that_changed_nothing_keeps_the_advice_to_run_again(self):
        self.add("A1 · 지휘 기록 · 지울 줄")   # 상태 브랜치에만 있다
        with self.keeps_moving(theirs=False):
            rc, out = self.drop("지울 줄")
        self.assertEqual((rc, "지울 줄" in self.pending_text()), (3, True), out)
        self.assertNotIn(L.CALL_AGAIN, out)   # 일부만 바꿨을 때의 안내가 아니다
        self.assertRegex(out, self.RERUN)   # 사유에 붙어 온 안내

    def others_meanwhile(self, change, broken, left, fetch=False, message=LS.CB.MESSAGE):
        """`drop` · `flush` 가 읽은 뒤 다른 기계가 대기 줄을 `change(줄들)` 로 바꿔 올렸고 이쪽 걸음은 `broken`(mock patch) 으로 실패한다.
        남의 커밋이 끼었으니 지운 수도, 다시 부르라는 말도 없다 — 다시 부르면 남의 줄을 지운다. `left` 는 그 뒤 원격에 남은 줄 수,
        `message` 는 다른 기계의 커밋 글 꼴이다."""
        _intent, design = self.intent()
        path, real = self.team.path(LS.CB.PENDING_FILE), LS.pending_drop
        for n, (command, on_machine) in enumerate((c, m) for c in ("drop", "flush") for m in (False, True)):
            with self.subTest(command, on_machine=on_machine):
                LS.CB.push_local(str(self.w), TLS.rm(TLS.ALPHA), TLS.SID)   # 앞 차례가 남긴 갈라짐을 맞춘다
                text = "결정 · 2026-12-25 · 줄 %d" % n
                self.add("A1 · 지휘 기록 · " + text)
                if on_machine:
                    self.on_machine(text)

                def meanwhile(*args, **kwargs):
                    lines = change(self.pending_text().splitlines(True))
                    with mock.patch.object(LS.CB, "MESSAGE", message):
                        self.foreign_edit("o%d" % n, {path: "".join(lines)}, fetch=fetch)
                    with broken:
                        return real(*args, **kwargs)
                with mock.patch.object(LS, "pending_drop", side_effect=meanwhile):
                    rc, out = self.drop(text) if command == "drop" else self.flush(design)
                self.assertEqual((rc, self.remote_pending().count("· " + text)), (3, left), out)   # 양성 대조 — 남의 쓰기가 끼었다
                self.assert_unseen(out)
                self.assertEqual("기계 상태에서 1줄을 지웠다" in out, on_machine, out)
                self.assertNotIn(L.BRANCH_GONE % 1, out)

    def test_the_same_line_added_by_another_machine_meanwhile_is_not_counted_as_ours(self):
        self.others_meanwhile(lambda lines: lines + lines[-1:],
                              mock.patch.object(LS.CB, "record_own", side_effect=cs.MachineError("시험")), 1)

    def test_a_line_removed_by_another_machine_meanwhile_is_not_counted_as_ours(self):
        self.others_meanwhile(lambda lines: lines[:-1],
                              mock.patch.object(LS, "catch_up", side_effect=LS.CB.BranchError(3, "앞당기지 못했다")), 0, fetch=True)

    def test_a_replay_that_fails_after_another_machine_wrote_does_not_say_to_call_again(self):   # 갈라진 채 끝난다
        self.others_meanwhile(lambda lines: lines + lines[-1:],
                              mock.patch.object(LS.CB, "_remake", side_effect=OSError(28, "시험")), 2)

    def test_a_revert_that_quotes_our_commit_is_not_ours(self):
        self.others_meanwhile(lambda lines: lines + lines[-1:],
                              mock.patch.object(LS.CB, "record_own", side_effect=cs.MachineError("시험")), 1,
                              message='Revert "' + LS.CB.MESSAGE % ("%s", TLS.SID[:8]) + '" %s')

    def test_lines_on_a_newer_tracked_tip_are_still_left_when_the_local_branch_cannot_move(self):
        _intent, design = self.intent()
        text = "결정 · 2026-12-25 · 줄"
        behind = self.tip()
        self.add("A1 · 지휘 기록 · " + text)
        self.g("update-ref", LS.CB.ref_of(TLS.ALPHA), behind)   # 로컬만 뒤처졌다 — 줄은 받아 둔 끝에 있다
        lock = Path(self.g("rev-parse", "--path-format=absolute", "--git-common-dir")) / (LS.CB.ref_of(TLS.ALPHA) + ".lock")
        for call in (lambda: self.drop(text), lambda: self.flush(design)):
            with self.subTest():
                self.on_machine(text)
                lock.write_text("", encoding="utf-8")
                try:
                    rc, out = call()
                finally:
                    lock.unlink()
                self.assertEqual((rc, self.machine(), text in self.remote_pending()), (3, [], True), out)
                self.assertIn(L.BRANCH_LINES % 1, out)
                self.assertNotIn(L.BRANCH_GONE % 1, out)

    def test_a_failure_on_the_branch_says_how_many_lines_are_left(self):
        for _ in range(2):
            self.add("A1 · 지휘 기록 · 지울 줄")
        self.on_machine("지울 줄")
        path = self.team.path(LS.CB.PENDING_FILE)

        def one_gone(*_a, **_k):   # 하나만 빠진 채 실패했다
            self.write({path: "- A1 · 지휘 기록 · 지울 줄\n"})
            raise LS.CB.BranchError(3, "시험")
        with mock.patch.object(LS, "pending_drop", side_effect=one_gone):
            rc, out = self.drop("지울 줄")
        self.assertEqual((rc, "상태 브랜치의 1줄" in out, L.BRANCH_GONE % 1 in out), (3, True, True), out)
        self.on_machine("지울 줄")
        with mock.patch.object(LS, "pending_drop", side_effect=LS.CB.BranchError(3, "시험")), \
                mock.patch.object(LS, "pending_left", return_value=None):
            rc, out = self.drop("지울 줄")
        self.assertEqual((rc, L.BRANCH_UNSEEN % 1 in out), (3, True), out)

    def test_another_session_in_a_fresh_clone_gets_five_and_no_branch(self):
        self.fresh()
        self.assertEqual((self.add("A1 · 지휘 기록 · 가", session=TLS.OTHER)[0], self.drop("가", session=TLS.OTHER)[0]), (5, 5))
        self.assertNotEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/conductor/" + TLS.ALPHA), 0)

    def test_reading_pending_from_an_old_tracking_ref_uses_no_network(self):
        self.add("A1 · 지휘 기록 · 가")
        self.fresh()
        self.cut()
        rc, out = self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA))
        self.assertEqual((rc, out.splitlines()[0]), (0, "- A1 · 가"))
        self.assertGreater(len(out.splitlines()), 1)   # 받아 둔 끝에서 읽었다는 알림

    def test_reading_pending_with_no_ref_says_the_remote_was_not_looked_at(self):   # `--single-branch` 클론처럼 두 ref 가 다 없다
        self.add("A1 · 지휘 기록 · 가")
        pending = ("pending", "--roadmap", TLS.rm(TLS.ALPHA))
        self.assertEqual(self.cli(*pending), (0, "- A1 · 가\n"))   # 로컬 브랜치가 있으면 알림이 없다
        self.fresh()
        self.assertNotIn(LS.PENDING_NOT_LOOKED, self.cli(*pending)[1])   # 받아 둔 끝이 있으면 그쪽 알림만
        self.fresh(tracked=False)
        real, asked = LS.CB.git, []
        with mock.patch.object(LS.CB, "git", side_effect=lambda root, *a, **k: (asked.append(a[0]), real(root, *a, **k))[1]):
            rc, out = self.cli(*pending)
        self.assertEqual((rc, LS.PENDING_NOT_LOOKED in out), (0, True), out)
        self.assertEqual((bool(asked), {"ls-remote", "fetch"} & set(asked)), (True, set()))   # 네트워크를 쓰지 않는다
        with redirect_stdout(io.StringIO()):
            rc = LS.CB.main(["--root", str(self.w), "ensure", "--roadmap", TLS.rm(TLS.ALPHA), "--session", TLS.SID])
        self.assertEqual(rc, 0)
        self.assertEqual(self.cli(*pending), (0, "- A1 · 가\n"))   # 권한 명령이 그 상태를 푼다

    def test_reading_pending_without_a_state_branch_seat_stays_quiet(self):
        quiet = (0, "쌓인 기록 없음\n")
        self.fresh(tracked=False)
        with self.subTest("origin 없음"):
            self.g("remote", "rename", "origin", "elsewhere")
            self.assertEqual(self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA)), quiet)
            self.g("remote", "rename", "elsewhere", "origin")
        with self.subTest("꺼짐"):
            self.put({".devbrew.md": "---\nstate_branch: 끔\n---\n"})
            self.assertEqual(self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA)), quiet)

    def test_a_branch_the_remote_has_but_does_not_send_stops_drop_untouched(self):   # ls-remote 는 답하고 fetch 만 실패한다
        self.on_machine("지울 줄")
        self.fresh(tracked=False)
        real = LS.CB.git
        with mock.patch.object(LS.CB, "git", side_effect=lambda root, *a, **k: (128, "", "fatal: 시험\n") if a[:1] == ("fetch",) else real(root, *a, **k)):
            self.assertEqual((self.drop("지울 줄")[0], self.add("A1 · 지휘 기록 · 새 줄")[0]), (3, 0))
        self.assertEqual([r["글"] for r in self.machine()], ["지울 줄", "새 줄"])
        self.assertNotEqual(self.rc("rev-parse", "--verify", "-q", "refs/heads/conductor/" + TLS.ALPHA), 0)

    def test_a_flush_that_fails_on_the_branch_finishes_on_the_next_call(self):
        intent, design = self.intent()
        self.add("A1 · 지휘 기록 · 결정 · 2026-12-25 · 브랜치 줄")
        self.on_machine("결정 · 2026-12-25 · 기계 줄")
        with mock.patch.object(LS, "pending_drop", side_effect=LS.CB.BranchError(3, "시험")):
            rc, out = self.flush(design)
        self.assertEqual((rc, "다시" in out), (3, True), out)
        self.assertEqual((self.machine(), "브랜치 줄" in self.pending_text()), ([], True))
        self.assertEqual(self.flush(design)[0], 0)
        self.assertEqual(self.pending_text(), "")
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")),
                         ["- 결정 · 2026-12-25 · 기계 줄", "- 결정 · 2026-12-25 · 브랜치 줄"])

    def test_a_large_list_read_from_a_tracking_ref_still_tells_both_notices(self):
        self.plant("- 칸이 하나뿐인 줄", *["- A1 · 지휘 기록 · 줄 %d" % n for n in range(3000)])
        seen = self.tip()
        self.fresh()
        rc, out = self.cli("pending", "--roadmap", TLS.rm(TLS.ALPHA))
        self.assertEqual(rc, 0, out[:2000])
        self.assertTrue(any(w.endswith("report.txt") for w in out.split()), out[:2000])
        self.assertIn(LS.PENDING_ODD % 1, out)
        self.assertIn(LS.PENDING_FROM_TRACKED % seen[:8], out)

    def test_a_flush_that_cannot_write_the_machine_state_says_what_is_left(self):
        intent, design = self.intent()
        self.on_machine("결정 · 2026-12-25 · 옮길 줄")
        real = tempfile.mkstemp

        def full_disk(*a, **k):
            if k.get("prefix") == ".machine.":
                raise OSError(28, "시험")
            return real(*a, **k)
        with mock.patch.object(tempfile, "mkstemp", side_effect=full_disk):
            rc, out = self.flush(design)
        self.assertEqual((rc, "INTENT.md" in out, "기계 상태의 1줄" in out, "다시" in out), (3, True, True, True), out)
        self.assertEqual(len(self.machine()), 1)
        self.assertEqual(self.flush(design)[0], 0)
        self.assertEqual((self.machine(), TF.decision_lines(intent.read_text(encoding="utf-8"))),
                         ([], ["- 결정 · 2026-12-25 · 옮길 줄"]))

    def test_a_flush_that_meets_a_held_ledger_lock_finishes_on_the_next_call(self):   # INTENT.md 를 쓴 뒤 장부 잠금을 얻지 못한 때
        intent, design = self.intent()
        self.on_machine("결정 · 2026-12-25 · 옮길 줄")
        fd = os.open(str(L.mpath(self.w, TLS.rm(TLS.ALPHA)).parent), os.O_RDONLY)
        try:
            fcntl.flock(fd, fcntl.LOCK_EX)
            with mock.patch.object(L.ledger_lock, "WAIT_SECONDS", 0.1):
                rc, out = self.flush(design)
        finally:
            os.close(fd)
        self.assertEqual((rc, "INTENT.md" in out, "기계 상태의 1줄" in out), (3, True, True), out)
        self.assertEqual(len(self.machine()), 1)
        self.assertEqual(self.flush(design)[0], 0)
        self.assertEqual((self.machine(), TF.decision_lines(intent.read_text(encoding="utf-8"))),
                         ([], ["- 결정 · 2026-12-25 · 옮길 줄"]))

    def test_a_flush_keeps_lines_added_while_it_waits_for_the_remote(self):
        intent, design = self.intent()
        self.on_machine("결정 · 2026-12-25 · 먼저")
        self.fresh(tracked=False)
        self.cut()
        git, append = LS.CB.git, L._append_decisions

        def slow_remote(root, *a, **k):
            if a[:1] == ("ls-remote",):
                self.on_machine("결정 · 2026-12-25 · 기다리는 동안")
            return git(root, *a, **k)

        def after_reading(*a, **k):
            self.on_machine("결정 · 2026-12-25 · 읽은 뒤")
            return append(*a, **k)
        with mock.patch.object(LS.CB, "git", side_effect=slow_remote), mock.patch.object(L, "_append_decisions", side_effect=after_reading):
            self.assertEqual(self.flush(design)[0], 0)
        self.assertEqual(TF.decision_lines(intent.read_text(encoding="utf-8")),
                         ["- 결정 · 2026-12-25 · 먼저", "- 결정 · 2026-12-25 · 기다리는 동안"])
        self.assertEqual([r["글"] for r in self.machine()], ["결정 · 2026-12-25 · 읽은 뒤"])

    def test_a_refused_add_still_tells_what_happened_with_the_remote(self):
        human = "spec 승인 · 2026-12-25 · 이대로 승인"
        self.fresh(tracked=False)
        rc, out = self.add("A1 · 지휘 기록 · " + human)
        self.assertEqual((rc, LS.CB.branch_of(TLS.ALPHA) in out), (2, True), out)   # 로컬 브랜치가 생겼다고 말한다
        self.assertIsNotNone(self.tip())
        _intent, design = self.intent()
        self.on_machine(human)
        self.fresh(tracked=False)
        self.cut()
        rc, out = self.flush(design)
        self.assertEqual((rc, "확인하지 못" in out), (2, True), out)


class TeamRulingsInReports(TLS.TeamRepo):   # AC28 — team 형식의 audit · review-pack 은 판정을 결과 파일에서 싣는다
    RULING = "Ruling: R-A — 하나로 간다 — 둘이 비싸다 — 셋은 미룬다"

    def build(self):
        super().build()
        text = (self.w / TLS.rm(TLS.ALPHA)).read_text(encoding="utf-8")
        for job in ("A1", "A2"):   # team 형식의 묶음 칸 값
            text = text.replace("- 묶음: %s.md\n" % job, "- 묶음: %s\n" % TL.sources_rel(job))
        files = {TLS.rm(TLS.ALPHA): text}
        for job in ("A1", "A2"):
            files[self.team.job(job, TL.SOURCES_FILE)] = (
                "---\ntype: job-sources\njob: %s\nids: [%s]\n---\n" % (job, "C1" if job == "A1" else "C2"))
        self.put(files)
        head = ("---\ntype: job-result\nstage: implement\nplan: \"1\"\nattempt: 1\nrole: worker\n"
                "head: %s\nbundle_at: %s\njob_at: %s\n---\n\n" % ("a" * 40, "b" * 40, "c" * 64))
        self.put({self.team.result("A1", "implement", 1, 1): head + "Task 1/1: 끝 — abc1234\n" + self.RULING + "\n"})

    def cli(self, *args):
        buf = io.StringIO()
        with redirect_stdout(buf):
            rc = L.main(["--root", str(self.w), *args])
        return rc, buf.getvalue()

    def test_team_audit_reads_rulings_from_result_files(self):
        rc, out = self.cli("audit", "--roadmap", TLS.rm(TLS.ALPHA), "--epic", "A1")
        self.assertEqual(rc, 0, out)
        self.assertIn("판정(결과 파일) 1개", out)
        self.assertIn(self.RULING, out)

    def test_unreadable_rulings_say_uncountable_not_zero(self):   # 침묵과 0 은 다른 사실이다 — 읽지 못한 판정은 「셀 수 없음」
        report = L._status(self.w, TLS.rm(TLS.ALPHA))   # 진짜 상태 보고에서 A1 의 판정만 읽지 못한 모양(None)으로 둔다
        a1 = next(b for b in report["blocks"] if b["id"] == "A1")
        self.assertEqual(len(a1["rulings_archived"]), 1)   # 양성 대조 — 바꾸기 전에는 읽혔다
        a1.update(rulings_archived=None, stage="구현 중")
        with mock.patch.object(L, "_status", return_value=report):
            rc, out = self.cli("audit", "--roadmap", TLS.rm(TLS.ALPHA), "--epic", "A1")
            self.assertEqual(rc, 0, out)
            self.assertIn("판정(결과 파일) — 셀 수 없음", out)
            self.assertNotIn("판정(결과 파일) 0개", out)
            self.epic_branch("feature/a2", {"src/a2.py": "x\n"})
            out_dir = self.t / "pack"
            rc, out = self.cli("review-pack", "--roadmap", TLS.rm(TLS.ALPHA), "--epic", "A2", "--branch", "feature/a2",
                               "--out", str(out_dir))
        self.assertEqual(rc, 0, out)
        self.assertIn("#### 판정(결과 파일)\n\n셀 수 없음", (out_dir / "intents.md").read_text(encoding="utf-8"))

    def test_team_review_pack_intents_carry_rulings(self):
        self.epic_branch("feature/a2", {"src/a2.py": "x\n"})
        out_dir = self.t / "pack"
        report = L._status(self.w, TLS.rm(TLS.ALPHA))   # 진짜 상태 보고 — 단계만 「구현 중」 으로 둔다(승인 줄 · 브랜치까지 세우지 않는다)
        self.assertEqual(report["layout"], TL.LAYOUT_TEAM)
        next(b for b in report["blocks"] if b["id"] == "A1")["stage"] = "구현 중"
        with mock.patch.object(L, "_status", return_value=report):
            rc, out = self.cli("review-pack", "--roadmap", TLS.rm(TLS.ALPHA), "--epic", "A2", "--branch", "feature/a2",
                               "--out", str(out_dir))
        self.assertEqual(rc, 0, out)
        intents = (out_dir / "intents.md").read_text(encoding="utf-8")
        self.assertIn("### A1", intents)   # 양성 대조 — A1 절이 실렸다
        self.assertIn("#### 판정(결과 파일)\n\n- " + self.RULING, intents)


class AgentLock(Repo):
    REASON = "claude agent agent-a23273d12d80f8676 (pid 7311 start Thu Dec  3 10:33:06 2026)"

    def unlock(self, reason, alive=lambda pid: False, explicit=False):
        return L.may_unlock(reason, alive, explicit)

    def test_owner_reads_the_pid(self):
        self.assertEqual(L.agent_lock_owner(self.REASON), 7311)

    def test_owner_rejects_other_shapes(self):
        for reason in ("", "manual hold", "claude agent a (pid x start Thu Dec  3 10:33:06 2026)",
                       "claude agent a (pid 12345678901 start t)", self.REASON + "\n"):
            self.assertIsNone(L.agent_lock_owner(reason), reason)

    def test_not_locked_unlocks(self):
        self.assertTrue(self.unlock(None)[0])

    def test_foreign_shape_stays_locked_even_explicit(self):
        for reason in ("manual hold", ""):
            for alive in (lambda pid: True, lambda pid: False):
                self.assertFalse(self.unlock(reason, alive, True)[0], reason)

    def test_dead_owner_unlocks(self):
        self.assertTrue(self.unlock(self.REASON, lambda pid: False)[0])

    def test_live_owner_needs_explicit(self):
        ok, why = self.unlock(self.REASON, lambda pid: True)
        self.assertFalse(ok)
        self.assertIn("7311", why)
        self.assertTrue(self.unlock(self.REASON, lambda pid: True, True)[0])

    def test_alive_failure_stays_locked(self):
        def boom(pid):
            raise OSError("no")
        self.assertFalse(self.unlock(self.REASON, boom)[0])
        self.assertFalse(self.unlock(self.REASON, boom, True)[0])

    def test_pid_alive_reads_the_process_table(self):
        proc = subprocess.Popen(["sleep", "30"])
        self.addCleanup(proc.wait)
        self.addCleanup(proc.kill)
        self.assertTrue(L.pid_alive(proc.pid))
        proc.kill()
        proc.wait()
        self.assertFalse(L.pid_alive(proc.pid))

    def test_pid_alive_permission_denied_is_alive_other_errors_raise(self):
        with mock.patch.object(L.os, "kill", side_effect=PermissionError):
            self.assertTrue(L.pid_alive(1))
        with mock.patch.object(L.os, "kill", side_effect=OSError(22, "x")):
            with self.assertRaises(OSError):
                L.pid_alive(1)

    def test_worktrees_reads_lock_reason(self):
        wt, wt2, wt3 = (self.t / n for n in ("wt-a", "wt-b", "wt-c"))
        sh(self.w, "worktree", "add", "-q", "-b", "x/a", str(wt))
        sh(self.w, "worktree", "add", "-q", "-b", "x/b", str(wt2))
        sh(self.w, "worktree", "add", "-q", "-b", "x/c", str(wt3))
        sh(self.w, "worktree", "lock", "--reason", self.REASON, str(wt))
        sh(self.w, "worktree", "lock", str(wt2))
        by = {i["path"]: i["locked"] for i in L.worktrees(self.w)}
        self.assertEqual(by[str(wt.resolve())], self.REASON)
        self.assertEqual(by[str(wt2.resolve())], "")
        self.assertIsNone(by[str(wt3.resolve())])


class EpicFolders(Repo):
    """두 에픽의 일회용과 남길 것을 놓은 기계 상태 폴더."""

    def setUp(self):
        super().setUp()
        self.cli("claim", "--roadmap", RM, "--session", SID)
        self.mdir = L.mpath(self.w, RM).parent
        self.paths = {}
        for key, epic, rel in (("tmp", "A1", "files/tmp/a1-impl"), ("pack", "A1", "review/pack1"),
                               ("relay", "A1", "files/relay/A1"), ("report", "A1", "files/report/A1"),
                               ("other", "A2", "files/tmp/a2-impl"), ("misc", "-", "files/tmp/misc"),
                               ("live", "A1", "files/tmp/a1-fix"), ("a10", "A10", "files/tmp/a10-impl")):
            p = self.mdir / rel
            p.mkdir(parents=True)
            (p / "x.md").write_text("x", encoding="utf-8")
            self.paths[key] = p
            self._row(p, epic)
        run = self.mdir / "merge-check" / "run-x"
        run.mkdir(parents=True)
        copy = run / "merged"
        sh(self.w, "worktree", "add", "-q", "--detach", str(copy), "trunk")
        (copy / "dirty.txt").write_text("x", encoding="utf-8")   # 추적 안 된 파일이 있어도 대조 사본은 지운다
        self.paths["copy"] = copy
        self._row(copy, "A1")
        self.run_dir = run
        self.targets = ("tmp", "pack", "copy")
        self.kept = ("relay", "report", "other", "misc", "a10")

    def _row(self, p, epic):
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                 "--cells", "tmp · %s · %s · 일회용 · t" % (p, epic))


class EpicCleanup(EpicFolders):
    """cleanup --epic — 그 에픽 몫 일회용(대조 사본 · 리뷰 묶음 · files/tmp 항목)만 한 번에 지운다."""

    def _live(self):
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                 "--cells", "a1-fix · A1 · 구현 · %s · t" % self.paths["live"])

    def _epic(self, epic="A1", session=SID):
        return self.cli("cleanup", "--roadmap", RM, "--session", session, "--epic", epic)

    def _row_paths(self):
        return {r["경로"] for r in cs.load(L.mpath(self.w, RM), RM)["자원"]}

    def test_epic_cleanup_still_removes_copies_and_packs_while_agents_are_live(self):
        self._live()
        self.cli("add", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent", "--cells", "b1 · A1 · 조사 · - · t")
        rc, out = self._epic()
        self.assertEqual((rc, [self.paths[k].exists() for k in ("tmp", "live", "pack", "copy")]), (1, [True, True, False, False]), out)
        said, = [l for l in out.splitlines() if str(self.paths["tmp"]) in l]
        self.assertTrue("a1-fix" in said and "b1" in said.replace(str(self.paths["tmp"]), ""), out)

    def test_epic_cleanup_targets_only_its_disposables(self):
        # 다른 에픽의 agent 가 같은 이름이어도 이 에픽의 폴더를 막지 못한다
        self.assertEqual(self.cli("add", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                                  "--cells", "a1-impl · A2 · 구현 · %s · t" % self.paths["other"])[0], 0)
        rc, out = self._epic()
        self.assertEqual(rc, 0, out)
        rows = self._row_paths()
        for k in self.targets + ("live",):
            self.assertFalse(self.paths[k].exists(), k)
            self.assertNotIn(str(self.paths[k]), rows, k)
        for k in self.kept:
            self.assertTrue(self.paths[k].exists(), k)
            self.assertIn(str(self.paths[k]), rows, k)

    def test_epic_cleanup_unknown_epic_is_zero_and_names_it(self):
        rc, out = self._epic("NOPE9")
        self.assertEqual(rc, 0, out)
        self.assertIn("NOPE9", out)
        for k in self.targets + self.kept:
            self.assertTrue(self.paths[k].exists(), k)
        rc, out = self._epic("A1")
        self.assertNotIn("NOPE9", out)

    def test_epic_cleanup_all_gone_is_zero(self):
        self._live()
        self.assertEqual(self._epic()[0], 1)
        self.assertTrue(self.paths["live"].exists())
        self.assertEqual(self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                                  "--where", "이름=a1-fix")[0], 0)
        rc, out = self._epic()
        self.assertEqual(rc, 0, out)
        for k in self.targets + ("live",):
            self.assertFalse(self.paths[k].exists(), k)
        for k in self.kept:
            self.assertTrue(self.paths[k].exists(), k)
        self.assertFalse(self.run_dir.exists())
        self.assertEqual(self._epic()[0], 0)   # 이제 대상 0개 — 그래도 0

    def test_epic_cleanup_removes_plain_file_under_tmp(self):
        f = self.mdir / "files" / "tmp" / "note.md"
        f.write_text("x", encoding="utf-8")
        self._row(f, "A1")
        self.assertEqual(self._epic()[0], 0)
        self.assertFalse(f.exists())
        self.assertNotIn(str(f), self._row_paths())

    def test_epic_cleanup_unexpected_error_in_one_target_does_not_stop_others(self):
        real = L._cleanup_one

        def flaky(root, a, path):
            if path == self.paths["tmp"]:
                raise RuntimeError("boom")
            return real(root, a, path)
        with mock.patch.object(L, "_cleanup_one", flaky):
            rc, out = self._epic()
        self.assertEqual(rc, 3, out)
        self.assertTrue(self.paths["tmp"].exists())
        self.assertIn(str(self.paths["tmp"]), self._row_paths())
        for k in ("pack", "copy"):
            self.assertFalse(self.paths[k].exists(), k)
            self.assertNotIn(str(self.paths[k]), self._row_paths(), k)

    def test_epic_cleanup_rejects_empty_epic_and_unlock(self):
        for extra in (("--epic", ""), ("--epic", "A1", "--unlock")):
            rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, *extra)
            self.assertEqual(rc, 2, extra)
        for p in self.paths.values():
            self.assertTrue(p.exists())

    def test_unlock_on_a_disposable_is_refused_and_nothing_is_removed(self):
        before = self._row_paths()
        for key in self.targets:
            with self.subTest(key):
                rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(self.paths[key]), "--unlock")
                self.assertEqual((rc, self.paths[key].exists(), self._row_paths()), (2, True, before), out)
                rc, out = self.cli("cleanup", "--roadmap", RM, "--session", SID, "--path", str(self.paths[key]))
                self.assertEqual((rc, self.paths[key].exists()), (0, False), out)   # 짝 — 빼고 부르면 지운다
                before = self._row_paths()

    def test_unexpected_errors_leave_a_traceback_on_stderr_only(self):
        for target, args, rc_want in (("load", ("resources", "--roadmap", RM), 3),
                                      ("_cleanup_one", ("cleanup", "--roadmap", RM, "--session", SID, "--epic", "A1"), 3),
                                      ("_cleanup_agent", ("cleanup", "--roadmap", RM, "--session", SID, "--agent", "a1"), 3)):
            with self.subTest(target):
                err = io.StringIO()
                with mock.patch.object(L, target, side_effect=KeyError("시험")), redirect_stderr(err):
                    rc, out = self.cli(*args)
                self.assertEqual((rc, "KeyError" in out, "Traceback" in out), (rc_want, True, False), out)
                self.assertIn("Traceback", err.getvalue())
        err = io.StringIO()
        with redirect_stderr(err):   # 예상한 거절에는 자취를 내지 않는다
            self.assertEqual(self.cli("cleanup", "--roadmap", RM, "--session", OTHER, "--epic", "A1")[0], 5)
        self.assertNotIn("Traceback", err.getvalue())

    def test_epic_cleanup_no_targets_is_zero(self):
        self.assertEqual(self._epic("A9")[0], 0)
        for p in self.paths.values():
            self.assertTrue(p.exists())

    def test_epic_cleanup_missing_path_drops_row(self):
        shutil.rmtree(str(self.paths["tmp"]))
        rc, out = self._epic()
        self.assertEqual(rc, 0, out)
        self.assertNotIn(str(self.paths["tmp"]), self._row_paths())

    def test_epic_cleanup_suite_lock_skips_copy(self):
        lock = suite_lock.lock_path(self.mdir)
        lock.mkdir(parents=True)
        (lock / "owner").write_text("%d t\n" % os.getpid(), encoding="utf-8")
        rc, out = self._epic()
        self.assertEqual(rc, 1, out)
        self.assertTrue(self.paths["copy"].exists())
        self.assertIn(str(self.paths["copy"]), self._row_paths())
        for k in ("tmp", "pack"):   # 한 대상이 막혀도 다른 대상은 지운다
            self.assertFalse(self.paths[k].exists(), k)
        self.assertIn("스위트가 끝난 뒤", out)

    def test_cleanup_does_not_call_an_unknown_lock_owner_a_running_suite(self):
        """주인이 살았는지 모르는 잠금이면 사본은 두되, 스위트가 돌고 있다거나 끝나기를 기다리라고 하지 않는다."""
        lock = suite_lock.lock_path(self.mdir)
        lock.mkdir(parents=True)
        for raw, shown in ((b"\xff\xfe t\n", "UnicodeDecodeError"), (b"human suite\n", "human suite")):
            with self.subTest(shown):
                (lock / "owner").write_bytes(raw)
                rc, out = self._epic()
                self.assertEqual(rc, 1, out)
                self.assertTrue(self.paths["copy"].exists())
                self.assertIn(str(self.paths["copy"]), self._row_paths())
                self.assertNotIn("스위트가 끝난 뒤", out)
                self.assertNotIn("쥐고 있다", out)
                self.assertIn(shown, out)
                self.assertIn(str(lock), out)

    def test_epic_cleanup_symlink_is_not_removed_rc3(self):
        shutil.rmtree(str(self.paths["tmp"]))
        outside = self.t / "outside"
        outside.mkdir()
        self.paths["tmp"].symlink_to(outside)
        rc, out = self._epic()
        self.assertEqual(rc, 3, out)
        self.assertTrue(outside.is_dir())
        self.assertIn(str(self.paths["tmp"]), self._row_paths())
        self.assertFalse(self.paths["pack"].exists())

    def test_epic_cleanup_symlink_loop_keeps_only_its_row(self):
        # 맴도는 링크 아래의 대상은 일회용인지도 정하지 못한다 — 그 줄만 남고, 앞에서 지운 것의 줄 정리와 뒤의 대상은 끝까지 간다
        review = self.paths["pack"].parent
        shutil.rmtree(str(review))
        review.symlink_to(review)
        rc, out = self._epic()
        self.assertEqual(rc, 3, out)
        said, = [l for l in out.splitlines() if str(self.paths["pack"]) in l]
        self.assertTrue(said.startswith("못 지움"), out)
        self.assertIn("못 지움 1", out)
        rows = self._row_paths()
        self.assertIn(str(self.paths["pack"]), rows)
        for k in ("tmp", "live", "copy"):
            self.assertFalse(self.paths[k].exists(), k)
            self.assertNotIn(str(self.paths[k]), rows, k)

    def test_epic_cleanup_needs_seat(self):
        self.cli("release", "--roadmap", RM, "--session", SID)
        rc, out = self._epic()
        self.assertEqual(rc, 5, out)
        for p in self.paths.values():
            self.assertTrue(p.exists())

    def test_cleanup_needs_path_or_epic(self):
        for extra in ((), ("--path", str(self.paths["tmp"]), "--epic", "A1")):
            buf = io.StringIO()
            with redirect_stderr(buf), self.assertRaises(SystemExit) as cm:
                self.cli("cleanup", "--roadmap", RM, "--session", SID, *extra)
            self.assertEqual(cm.exception.code, 2)
        self.assertTrue(self.paths["tmp"].exists())


class ResumeNotice(EpicFolders):
    """끊기 좋은 자리의 안내 줄(설계 §7) — 표준 오류로만 나오고, 명령이 하는 일 · 표준 출력 · 종료 코드는 그대로다(AC19 · AC20)."""
    DOC = str(SCRIPTS.parent / "references" / "conducting-resume.md")

    def setUp(self):
        super().setUp()
        self.bin = self.t / "notice-bin"
        self.bin.mkdir()
        self.hc("w1")

    def hc(self, *names, rc=0):
        """살아 있는 터미널 names 를 내는 가짜 hc. rc 가 0 이 아니면 읽지 못하는 hc 다."""
        text = json.dumps({"terminals": [{"address": "t-" + n, "name": n, "cwd": "/", "state": "live"} for n in names]})
        (self.bin / "hc").write_text("#!/bin/sh\n[ %d = 0 ] || exit %d\ncat <<'EOF'\n%s\nEOF\n" % (rc, rc, text), encoding="utf-8")
        (self.bin / "hc").chmod(0o755)

    def call(self, *args, script=L.__file__):
        """(종료 코드, 표준 출력, 표준 오류). 명령은 딴 프로세스로 돈다 — 두 출력이 섞이지 않는 것을 본다."""
        p = subprocess.run([sys.executable, str(script), "--root", str(self.w), *args], capture_output=True, encoding="utf-8",
                           env=dict(ENV, PATH="%s:/usr/bin:/bin:/usr/sbin:/sbin" % self.bin))
        return p.returncode, p.stdout, p.stderr

    def register(self, name="w1", work="구현", epic="A1", **kw):
        return self.call("add", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent",
                         "--cells", "%s · %s · %s · - · t" % (name, epic, work), **kw)

    def clean(self, epic="A1", **kw):
        return self.call("cleanup", "--roadmap", RM, "--session", SID, "--epic", epic, **kw)

    def machine(self):
        return L.mpath(self.w, RM).read_text(encoding="utf-8")

    def assertNoted(self, got, rc, count):
        self.assertEqual((got[0], got[2].count(self.DOC), got[1].count("conducting-resume")), (rc, count, 0), got)

    def test_add_session_worker_notes_on_stderr(self):
        got = self.register()
        self.assertNoted(got, 0, 1)
        self.assertEqual(len(got[2].splitlines()), 1, got[2])

    def test_add_subagent_has_no_note(self):
        self.assertNoted(self.register("a0123456789abcdef"), 0, 0)

    def test_add_to_another_section_has_no_note(self):
        self.assertNoted(self.call("add", "--roadmap", RM, "--session", SID, "--section", "자원",
                                   "--cells", "w1 · /x/w1 · A1 · 구현 · t"), 0, 0)

    def test_note_counts_rows_of_the_whole_ledger(self):
        self.register("a0123456789abcdef", "조사", "A2")
        self.assertIn("확인되지 않은 것 1 · ", self.register()[2])
        self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent", "--where", "이름=w1")
        self.assertIn("확인되지 않은 것 1 · ", self.clean()[2])

    def test_add_stdout_is_unchanged_by_note(self):
        noted = self.register()
        (self.bin / "hc").unlink()
        plain = self.register()
        self.assertNoted(noted, 0, 1)
        self.assertNoted(plain, 0, 0)
        self.assertEqual(noted[:2], plain[:2])

    def test_cleanup_epic_notes_only_on_success(self):
        self.register("w1")
        self.assertNoted(self.clean(), 1, 0)
        self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent", "--where", "이름=w1")
        home = self.paths["tmp"].parent
        home.chmod(0o555)
        try:
            self.assertNoted(self.clean(), 3, 0)
        finally:
            home.chmod(0o755)
        self.assertNoted(self.clean(), 0, 1)

    def test_cleanup_note_does_not_claim_a_removal(self):
        """폴더가 이미 모두 없거나 줄이 없는 에픽이다 — 지운 것이 없으니 안내는 명령이 끝났다고만 한다."""
        for p in self.paths.values():
            shutil.rmtree(str(p), ignore_errors=True)
        for epic in ("A1", "NOPE9"):
            with self.subTest(epic):
                got = self.clean(epic)
                self.assertNoted(got, 0, 1)
                self.assertIn("%s 의 정리 명령이 끝났다 · " % epic, got[2])

    def test_note_ignores_last_write_time(self):
        for age in (0, 7200):
            with self.subTest(age):
                def written(ago):
                    then = time.time() - ago
                    for p in L.mpath(self.w, RM).parent.iterdir():
                        os.utime(str(p), (then, then))
                written(age)
                self.assertNoted(self.register(), 0, 1)
                self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent", "--where", "이름=w1")
                written(age)
                self.assertNoted(self.clean(), 0, 1)

    def test_unwritable_stderr_changes_nothing(self):
        """표준 오류의 읽는 쪽이 끊겼거나 표준 오류가 닫혔다 — 안내를 쓰지 못해도 종료 코드 · 표준 출력 · 장부는 같다."""
        def deaf(shut, *args):
            argv = [sys.executable, L.__file__, "--root", str(self.w), *args]
            env = dict(ENV, PATH="%s:/usr/bin:/bin:/usr/sbin:/sbin" % self.bin)
            if shut:
                p = subprocess.run(["/bin/sh", "-c", 'exec "$@" 2>&-', "sh", *argv], stdout=subprocess.PIPE, encoding="utf-8", env=env)
            else:
                reader, writer = os.pipe()
                os.close(reader)
                try:
                    p = subprocess.run(argv, stdout=subprocess.PIPE, stderr=writer, encoding="utf-8", env=env)
                finally:
                    os.close(writer)
            return p.returncode, p.stdout
        add = ("add", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent", "--cells", "w1 · A1 · 구현 · - · t")
        clean = ("cleanup", "--roadmap", RM, "--session", SID, "--epic", "NOPE9")
        for shut in (False, True):
            for args in (add, clean):
                with self.subTest(shut=shut, command=args[0]):
                    want = self.call(*args)
                    self.assertNoted(want, 0, 1)
                    self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent", "--where", "이름=w1")
                    self.assertEqual(deaf(shut, *args), want[:2])
                    self.assertEqual("- w1 · " in self.machine(), args is add)

    def test_note_failure_changes_nothing(self):
        """지시서가 없는 플러그인과 읽지 못하는 hc — 안내만 빠지고 나머지는 같다."""
        box = self.t / "plugin"
        for part in ("scripts", ".claude-plugin"):   # references 는 두지 않는다
            shutil.copytree(str(SCRIPTS.parent / part), str(box / part))
        bare = box / "scripts" / "conductor_ledger.py"

        def both(**kw):
            self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent", "--where", "이름=w1")
            added = self.register(**kw)
            row = self.machine()
            self.cli("drop", "--roadmap", RM, "--session", SID, "--section", "살아 있는 agent", "--where", "이름=w1")
            return added, row, self.clean("NOPE9", **kw), self.machine()
        want = both()
        self.assertNoted(want[0], 0, 1)
        self.assertNoted(want[2], 0, 1)
        without_doc = both(script=bare)
        self.hc(rc=1)
        unread = both()
        self.assertIn("짓지 못했다 — ", unread[0][2])
        for name, got in (("지시서 없음", without_doc), ("hc 실패", unread)):
            with self.subTest(name):
                self.assertEqual((got[0][:2], got[1], got[2][:2], got[3]), (want[0][:2], want[1], want[2][:2], want[3]))
                self.assertNoted(got[0], 0, 0)
        for got in (without_doc[0], without_doc[2]):
            self.assertRegex(got[2], r"\A\[spec-distill\] 이을 지시서 안내를 짓지 못했다 — .+\n\Z")
        self.register("a0123456789abcdef", "조사")
        self.assertIn("확인되지 않은 것 모름(hc ls 종료 코드 1) · ", self.clean("NOPE9")[2])


if __name__ == "__main__":
    unittest.main()
