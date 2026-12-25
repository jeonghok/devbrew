#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_sessions.py — 세션 목록 · 세션 기록의 칸(Lookout AC4 의 수집기 몫).

픽스처: 임시 폴더를 `CLAUDE_CONFIG_DIR` 로 주는 환경 dict(test_session_record.py 의 꼴) 아래
`projects/<아무 이름>/<세션 번호>.jsonl` 을 테스트가 지어 쓴다. 가짜 `claude` 는 임시 `bin/` 의 실행 파일이다(PATH 앞).
`~/.claude` 와 작업 트리는 건드리지 않는다.

시험 이름과 단언은 계획이 정한 테스트다(Lookout 수집기 계획 Task 4). 기록 항목을 짓는 도우미는 구현이 정했다.

Run (리포 루트에서): python3 -m unittest plugins/spec-distill/tests/test_lookout_sessions.py
"""
from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPTS = Path(__file__).resolve().parent.parent / "scripts"
sys.path.insert(0, str(SCRIPTS))
import lookout_sessions as ls  # noqa: E402

SID = "00000000-0000-4000-8000-00000000aaaa"
FIELDS = ("model", "effort", "context_tokens", "last_line", "last_activity_at", "question")
FAKE_CLAUDE = """#!/bin/sh
cat "$FAKE_CLAUDE_OUT"
exit "${FAKE_CLAUDE_RC:-0}"
"""


def usage(inp=10, out=1, read=0, create=0):
    u = {"input_tokens": inp, "output_tokens": out, "cache_read_input_tokens": read,
         "cache_creation_input_tokens": create}
    return u


def assistant(mid, model, use=None, text=None, side=False, when="2026-12-12T01:00:00.000Z", blocks=None):
    content = list(blocks or [])
    if text is not None:
        content.append({"type": "text", "text": text})
    return {"type": "assistant", "isSidechain": side, "timestamp": when,
            "message": {"id": mid, "model": model, "role": "assistant", "content": content,
                        "usage": use if use is not None else usage()}}


def api_request(effort, when="2026-12-12T01:00:00.000Z"):
    return {"type": "api-request", "timestamp": when, "params": {"output_config": {"effort": effort}}}


def ask(tool_id, options, multi=False, question="무엇을 고를까요", when="2026-12-12T02:00:00.000Z"):
    q = {"question": question, "header": "머리", "multiSelect": multi,
         "options": [{"label": l, "description": d} for l, d in options]}
    return assistant("msg_" + tool_id, "m-a", when=when,
                     blocks=[{"type": "tool_use", "id": tool_id, "name": "AskUserQuestion", "input": {"questions": [q]}}])


def answer(tool_id, when="2026-12-12T02:30:00.000Z"):
    return {"type": "user", "isSidechain": False, "timestamp": when,
            "message": {"role": "user", "content": [{"type": "tool_result", "tool_use_id": tool_id, "content": "골랐다"}]}}


class Base(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.d = Path(tmp.name)
        self.env = {"CLAUDE_CONFIG_DIR": str(self.d)}

    def record(self, sid=SID):
        return self.d / "projects" / "p" / (sid + ".jsonl")

    def write(self, sid, rows, tail=""):
        path = self.record(sid)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(str(path), "a", encoding="utf-8") as f:
            for row in rows:
                f.write(json.dumps(row, ensure_ascii=False) + "\n")
            f.write(tail)


class Listing(Base):
    def fake_claude(self, payload, rc=0):
        bin_dir = self.d / "bin"
        bin_dir.mkdir(exist_ok=True)
        exe = bin_dir / "claude"
        exe.write_text(FAKE_CLAUDE, encoding="utf-8")
        exe.chmod(0o755)
        out = self.d / "out.json"
        out.write_text(payload, encoding="utf-8")
        env = {"PATH": str(bin_dir) + os.pathsep + os.environ.get("PATH", ""),
               "FAKE_CLAUDE_OUT": str(out), "FAKE_CLAUDE_RC": str(rc)}
        patcher = mock.patch.dict(os.environ, env)
        patcher.start()
        self.addCleanup(patcher.stop)

    def test_list_sessions(self):                                   # AC4
        rows = [{"pid": 7, "sessionId": SID, "cwd": "/x", "kind": "interactive", "name": "n", "status": "busy",
                 "startedAt": 1},
                {"pid": "8", "sessionId": SID, "cwd": "/x", "kind": "interactive"},
                {"pid": 9, "sessionId": "a b", "cwd": "/x", "kind": "interactive"}]
        self.fake_claude(json.dumps(rows))
        self.assertEqual(ls.list_sessions(), [{"pid": 7, "session_id": SID, "cwd": "/x", "kind": "interactive",
                                             "waiting_for": None}])
        self.fake_claude(json.dumps(rows), rc=1)
        with self.assertRaises(ls.SessionsStop):
            ls.list_sessions()

    def test_waiting_for_is_carried_as_given(self):           # 결정 B32
        rows = [{"pid": 1, "sessionId": SID, "cwd": "/w", "kind": "interactive", "status": "waiting",
                 "waitingFor": "input needed"},
                {"pid": 2, "sessionId": SID, "cwd": "/w", "kind": "interactive", "status": "busy"},
                {"pid": 3, "sessionId": SID, "cwd": "/w", "kind": "interactive", "waitingFor": 7}]
        self.fake_claude(json.dumps(rows))
        got = ls.list_sessions()
        self.assertEqual([r["waiting_for"] for r in got], ["input needed", None, None])
        self.assertEqual(set(got[0]), {"pid", "session_id", "cwd", "kind", "waiting_for"})

    def test_not_an_array_stops(self):
        self.fake_claude('{"pid": 7}')
        with self.assertRaises(ls.SessionsStop):
            ls.list_sessions()
        self.fake_claude("[1, 2")
        with self.assertRaises(ls.SessionsStop):
            ls.list_sessions()


class Record(Base):
    def test_missing_record(self):
        got, why = ls.read_record(SID, self.env)
        self.assertEqual(got, {k: None for k in FIELDS})
        self.assertEqual(len(why), 1)
        self.write(SID, [assistant("msg_1", "m-a", text="가")])          # 짝: 있으면 채워진다
        got, why = ls.read_record(SID, self.env)
        self.assertEqual((got["model"], why), ("m-a", []))

    def test_latest_values(self):
        self.write(SID, [api_request("low"), assistant("msg_1", "m-a", usage(inp=1, read=2, create=3), text="가"),
                         api_request("high", when="2026-12-12T03:00:00.000Z"),
                         assistant("msg_2", "m-b", usage(inp=10, read=200, create=3000), text="나",
                                   when="2026-12-12T04:00:00.000Z")])
        got, _ = ls.read_record(SID, self.env)
        self.assertEqual(got["model"], "m-b")
        self.assertEqual(got["effort"], "high")
        self.assertEqual(got["context_tokens"], 10 + 200 + 3000)
        self.assertEqual(got["last_activity_at"], "2026-12-12T04:00:00.000Z")

    def test_sidechain_is_not_the_main_answer(self):
        self.write(SID, [assistant("msg_1", "m-a", text="주 대화의 답"),
                         assistant("msg_2", "m-b", text="곁가지의 답", side=True, when="2026-12-12T05:00:00.000Z")])
        got, _ = ls.read_record(SID, self.env)
        self.assertEqual((got["model"], got["last_line"]), ("m-a", "주 대화의 답"))

    def test_last_line_is_first_line_cut(self):
        self.write(SID, [assistant("msg_1", "m-a", text="\n첫 줄\n둘째 줄")])
        got, _ = ls.read_record(SID, self.env)
        self.assertEqual(got["last_line"], "첫 줄")
        self.assertNotIn("둘째", json.dumps(got, ensure_ascii=False))

        self.write(SID, [assistant("msg_2", "m-a", text="가" * 300)])
        got, _ = ls.read_record(SID, self.env)
        self.assertEqual(len(got["last_line"]), ls.LAST_LINE_MAX + 1)
        self.assertTrue(got["last_line"].endswith("…"))

    def test_last_line_drops_control_characters(self):
        self.write(SID, [assistant("msg_1", "m-a", text="\x1b[31m빨\x07강\t\n다음")])
        got, _ = ls.read_record(SID, self.env)
        self.assertEqual(got["last_line"], "[31m빨강")

    def test_last_line_skips_answers_without_text(self):
        tool = {"type": "tool_use", "id": "toolu_1", "name": "Bash", "input": {"command": "ls"}}
        self.write(SID, [assistant("msg_1", "m-a", text="말한 것"),
                         assistant("msg_2", "m-a", blocks=[tool], when="2026-12-12T06:00:00.000Z")])
        got, _ = ls.read_record(SID, self.env)
        self.assertEqual(got["last_line"], "말한 것")

    def test_open_question_only(self):
        self.write(SID, [ask("toolu_old", [("지난 선택지", "지난 설명")]), answer("toolu_old"),
                         ask("toolu_new", [("가", "나")], when="2026-12-12T03:00:00.000Z")])
        got, why = ls.read_record(SID, self.env)
        q = got["question"]
        self.assertEqual(q["asked_at"], "2026-12-12T03:00:00.000Z")
        self.assertEqual(q["questions"][0]["options"], [{"label": "가", "description": "나"}])
        self.assertIs(q["questions"][0]["multi_select"], False)
        dumped = json.dumps(got, ensure_ascii=False)
        for gone in ("무엇을 고를까요", "머리", "지난 선택지", "지난 설명"):
            self.assertNotIn(gone, dumped)
        self.assertEqual(why, [])

        self.write(SID, [answer("toolu_new")])                         # 짝: 모두 답이 달렸으면 None
        got, _ = ls.read_record(SID, self.env)
        self.assertIsNone(got["question"])

    def test_open_question_multi_select(self):
        self.write(SID, [ask("toolu_1", [("가", "나"), ("다", "라")], multi=True)])
        got, _ = ls.read_record(SID, self.env)
        self.assertIs(got["question"]["questions"][0]["multi_select"], True)
        self.assertEqual([o["label"] for o in got["question"]["questions"][0]["options"]], ["가", "다"])

    def test_unreadable_open_question_is_a_reason(self):
        bad = assistant("msg_q", "m-a", blocks=[{"type": "tool_use", "id": "toolu_1", "name": "AskUserQuestion",
                                                 "input": {"questions": "꼴이 다름"}}])
        self.write(SID, [bad])
        got, why = ls.read_record(SID, self.env)
        self.assertIsNone(got["question"])
        self.assertEqual([k for k, _ in why], ["question"])
        self.assertNotIn("꼴이 다름", json.dumps(why, ensure_ascii=False))

    def test_response_without_tokens_keeps_model_and_context(self):
        self.write(SID, [assistant("msg_1", "m-a", usage(inp=7, out=1), text="가"),
                         assistant("msg_2", "m-zz", usage(inp=0, out=0), text="오류 알림")])
        got, why = ls.read_record(SID, self.env)
        self.assertEqual((got["model"], got["context_tokens"], got["last_line"]), ("m-a", 7, "오류 알림"))
        self.assertEqual(why, [])

    def test_unreadable_usage_gives_context_reason(self):
        self.write(SID, [assistant("msg_1", "m-a", usage(inp="많이"), text="가")])
        got, why = ls.read_record(SID, self.env)
        self.assertEqual((got["model"], got["context_tokens"]), ("m-a", None))
        self.assertEqual(why, [("context_tokens", "응답의 토큰 사용량을 읽지 못했다")])
        self.write(SID, [assistant("msg_2", "m-a", usage(inp=3), text="나")])      # 짝: 뒤 응답이 읽히면 사유가 없다
        got, why = ls.read_record(SID, self.env)
        self.assertEqual((got["context_tokens"], why), (3, []))

    def test_no_response_yet_has_no_context_reason(self):
        self.write(SID, [api_request("high")])
        got, why = ls.read_record(SID, self.env)
        self.assertEqual((got["context_tokens"], why), (None, []))

    def test_broken_line_is_skipped(self):                      # Review Focus 2
        self.write(SID, [api_request("high"), assistant("msg_1", "m-a", usage(inp=5), text="가")],
                   tail='{"type":"assistant","timestamp":"2026-12-12T09:00:00.000Z","message":{"model":"m-zz",'
                        '"usage":{"input_tok')
        got, why = ls.read_record(SID, self.env)
        self.assertEqual((got["model"], got["effort"], got["context_tokens"], got["last_line"]),
                         ("m-a", "high", 5, "가"))
        self.assertEqual(got["last_activity_at"], "2026-12-12T01:00:00.000Z")
        self.assertEqual(why, [])


if __name__ == "__main__":
    unittest.main()
