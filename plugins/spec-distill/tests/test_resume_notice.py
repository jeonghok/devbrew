#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""resume_notice.py — 끊기 좋은 자리에서 이을 지시서의 경로를 알리는 줄(설계 §7 · AC19).

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_resume_notice.py
"""
from __future__ import annotations

import json
import os
import shutil
import sys
import tempfile
import time
import unicodedata
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import resume_notice as R  # noqa: E402

DOC = str(SCRIPTS.parent / "references" / "conducting-resume.md")


def row(name, work="구현", epic="A1", seat="-"):
    return {"이름": name, "에픽": epic, "일": work, "브랜치": "-", "worktree": seat, "보고 경로": "-", "띄운 때": "-"}


class Notice(unittest.TestCase):
    """PATH 앞에 가짜 `hc` 하나를 둔다 — 레포 함수는 바꾸지 않는다."""

    def setUp(self):
        self.box = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, str(self.box), True)
        patch = mock.patch.dict(os.environ, {"PATH": "%s:/usr/bin:/bin" % self.box})
        patch.start()
        self.addCleanup(patch.stop)

    def hc(self, script):
        path = self.box / "hc"
        path.write_text("#!/bin/sh\n" + script + "\n", encoding="utf-8")
        path.chmod(0o755)

    def terminals(self, *terms):
        """(이름, state) 마다 터미널 하나. 이름이 None 이면 이름 칸이 없는 터미널이다."""
        rows = [dict({"address": "t%d" % i, "state": s}, **({} if n is None else {"name": n}))
                for i, (n, s) in enumerate(terms)]
        data = self.box / "terms.json"
        data.write_text(json.dumps({"terminals": rows}), encoding="utf-8")
        self.hc('[ "$*" = "ls --json --all" ] || exit 9\ncat "%s"' % data)

    def test_session_worker_gets_a_line(self):
        self.terminals((None, "live"), ("w1", "live"))
        self.assertTrue(os.path.isfile(DOC))
        for work in ("계획", "구현", "머지 준비"):
            with self.subTest(work):
                me = row("w1", work)
                self.assertEqual(R.sent_line(me, [me]), "[spec-distill] 자리 — 세션 담당자(A1, %s)를 보낸 직후 · "
                                 "장부의 agent 가운데 세션 담당자로 확인되지 않은 것 0 · 지시서: %s" % (work, DOC))

    def test_subagent_gets_none(self):
        self.terminals(("w1", "live"))
        me = row("a0123456789abcdef")
        self.assertIsNone(R.sent_line(me, [me]))

    def test_finished_terminal_gets_none(self):
        self.terminals(("w1", "finished"))
        self.assertIsNone(R.sent_line(row("w1"), [row("w1")]))

    def test_long_work_with_a_note_gets_a_line(self):
        self.terminals(("w1", "live"))
        for work in ("구현 — 계획 2", "구현 담당자 세션(계획 3 — 로드맵 · 에픽 화면)", "계획(hc 세션 · opus)", "계획 2 구현(hc 세션 · opus)",
                     "머지 준비 담당자 세션(PR #1, 다시 대조)", unicodedata.normalize("NFD", "구현")):
            with self.subTest(work):
                self.assertIn("세션 담당자(A1, ", R.sent_line(row("w1", work), [row("w1", work)]) or "")

    def test_other_work_gets_none(self):
        self.terminals(("w1", "live"))
        for work in ("qg 리뷰", "조사", "조사 — 구현", "", "-"):
            with self.subTest(work):
                self.assertIsNone(R.sent_line(row("w1", work), [row("w1", work)]))

    def test_worker_on_another_server_gets_a_line(self):
        """다른 서버의 담당자는 이 컴퓨터의 hc 에 없지만 장부의 worktree 칸이 `<서버>:<경로>` 다."""
        me = row("w9", seat="server1:/home/u/wt")
        self.assertIsNotNone(R.sent_line(me, [me]), "hc 가 없다")
        self.terminals()
        self.assertIn("세션 담당자(A1, 구현)를 보낸 직후 · 장부의 agent 가운데 세션 담당자로 확인되지 않은 것 0 · ", R.sent_line(me, [me]) or "")
        self.assertIsNone(R.sent_line(row("w9", "조사", seat="server1:/home/u/wt"), [me]))

    def test_same_name_counts_as_live_if_any_is(self):
        for states in (("live", "finished"), ("finished", "live")):
            with self.subTest(states):
                self.terminals(*(("w1", s) for s in states))
                self.assertIsNotNone(R.sent_line(row("w1"), [row("w1")]))

    def test_missing_hc_gets_none_and_unreadable_hc_says_why(self):
        me = row("w1")
        self.assertIsNone(R.sent_line(me, [me]), "hc 가 없으면 세션 담당자도 없다")
        listed = "echo '{\"terminals\": [{\"name\": \"w1\", \"state\": \"live\"}]}'"
        self.hc(listed)
        self.assertIsNotNone(R.sent_line(me, [me]))
        for script in ("exit 1", listed + "; exit 1", "echo '{'", "echo '[]'", "echo '{\"terminals\": 3}'", "echo '{\"terminals\": [3]}'"):
            with self.subTest(script):
                self.hc(script)
                with self.assertRaisesRegex(R.Unread, "^hc ls "):
                    R.sent_line(me, [me])
                self.assertIsNone(R.sent_line(row("a1", "조사"), [me]), "hc 를 볼 일이 없는 등록이다")

    def test_hanging_hc_is_cut(self):
        self.hc("sleep 30; echo")   # 셸이 아니라 그 자식이 출력 관을 쥔다
        began = time.monotonic()
        with self.assertRaisesRegex(R.Unread, "5초"):
            R.sent_line(row("w1"), [row("w1")])
        self.assertLess(time.monotonic() - began, 10)

    def test_count_excludes_session_workers(self):
        self.terminals(("w1", "live"), ("w2", "finished"))
        rows = [row("w1"), row("w2"), row("a1", "qg 리뷰"), row("a2", "조사", "B2", "/w/a2"),   # w2 는 끝났는데 줄이 남은 세션 담당자다
                row("w3", seat="server1:/home/u/wt")]
        self.assertIn(" · 장부의 agent 가운데 세션 담당자로 확인되지 않은 것 2 · ", R.sent_line(rows[0], rows))
        self.assertIn(" · 장부의 agent 가운데 세션 담당자로 확인되지 않은 것 2 · ", R.merged_line("A1", rows))

    def test_merged_line(self):
        self.terminals()
        self.assertEqual(R.merged_line("A1", [row("a1")]), "[spec-distill] 자리 — A1 의 정리 명령이 끝났다 · "
                         "장부의 agent 가운데 세션 담당자로 확인되지 않은 것 1 · 걸음 6 의 남은 일을 끝낸 뒤 읽을 지시서: " + DOC)

    def test_merged_line_says_unknown(self):
        self.assertIn(" · 장부의 agent 가운데 세션 담당자로 확인되지 않은 것 모름(hc 가 없다) · ", R.merged_line("A1", [row("a1")]))
        self.hc("exit 1")
        self.assertIn(" · 장부의 agent 가운데 세션 담당자로 확인되지 않은 것 모름(hc ls 종료 코드 1) · ", R.merged_line("A1", [row("a1")]))
        self.assertIn(" 확인되지 않은 것 0 · ", R.merged_line("A1", [row("w9", seat="server1:/home/u/wt")]), "hc 없이도 안다")

    def test_elapsed_tail_boundary(self):
        for elapsed in (None, -5, 0, 3600):
            with self.subTest(elapsed):
                self.assertEqual(R.elapsed_tail(elapsed), "")
        self.assertEqual(R.elapsed_tail(3601), " · 지시서: " + DOC)
        with mock.patch.object(R, "__file__", str(self.box / "scripts" / "x.py")):
            self.assertIn(" · 지시서를 찾지 못했다: ", R.elapsed_tail(3601))
            self.assertEqual(R.elapsed_tail(3600), "")


if __name__ == "__main__":
    unittest.main()
