#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_sessions.py — Lookout 수집기의 세션 몫. 읽기만 하고 표준 라이브러리만 쓴다.

- list_sessions: `claude agents --json` 이 낸 세션 목록(프로세스 번호 · 세션 번호 · 작업 폴더 · 종류 · 입력 대기 사유).
- read_record: 세션 기록에서 모델 · effort · 컨텍스트 토큰 · 마지막 답의 첫 줄 · 마지막 활동 · 열린 질문 창.

세션 기록에서 옮기는 글은 둘뿐이다 — 마지막 답의 첫 줄(제어 문자를 지우고 `LAST_LINE_MAX` 자로 자름)과 열려 있는 질문 창의
선택지 이름 · 설명. 질문 글 · 지난 질문 · 나머지 대화는 싣지 않는다. 기록은 한 줄씩 읽고 필요한 종류의 줄만 JSON 으로 푼다.
"""
from __future__ import annotations

import collections
import json
import re
import subprocess
import unicodedata
from pathlib import Path

import session_record

LAST_LINE_MAX = 200
ASK_TOOL = session_record.TOOL
FIELDS = ("model", "effort", "context_tokens", "last_line", "last_activity_at", "question")
STAMP_LOOKBACK = 64   # 마지막 활동 시각을 찾을 때 뒤에서부터 풀어 보는 줄 수


class SessionsStop(RuntimeError):
    """세션 목록을 받지 못했다 — str(exc) 가 사유 한 줄이다."""


def list_sessions(timeout: float = 10.0) -> list:
    try:
        done = subprocess.run(["claude", "agents", "--json"], stdin=subprocess.DEVNULL, capture_output=True,
                              text=True, encoding="utf-8", errors="replace", timeout=timeout)
    except FileNotFoundError:
        raise SessionsStop("claude 명령을 찾지 못했다")
    except subprocess.TimeoutExpired:
        raise SessionsStop("claude agents --json 이 %s초 안에 끝나지 않았다" % timeout)
    except OSError as exc:
        raise SessionsStop("claude agents --json 을 부르지 못했다: %s" % exc.__class__.__name__)
    if done.returncode != 0:
        raise SessionsStop("claude agents --json 이 종료 코드 %d 로 끝났다" % done.returncode)
    try:
        rows = json.loads(done.stdout)
    except ValueError:
        raise SessionsStop("claude agents --json 의 출력이 JSON 이 아니다")
    if not isinstance(rows, list):
        raise SessionsStop("claude agents --json 의 출력이 JSON 배열이 아니다")
    out = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        pid, sid, cwd, kind = row.get("pid"), row.get("sessionId"), row.get("cwd"), row.get("kind")
        if not _is_int(pid) or not isinstance(sid, str) or re.fullmatch(session_record.SESSION_PATTERN, sid) is None:
            continue
        if not isinstance(cwd, str):
            continue
        waiting = row.get("waitingFor")
        out.append({"pid": pid, "session_id": sid, "cwd": cwd, "kind": kind if isinstance(kind, str) else None,
                    "waiting_for": waiting if isinstance(waiting, str) else None})
    return out


def read_record(session_id: str, environ=None) -> tuple:
    """(칸 dict, [(칸 이름, 사유)]). 기록 파일을 찾지 못하거나 열지 못하면 여섯 칸이 모두 None 이고 사유가 하나다."""
    got = {k: None for k in FIELDS}
    try:
        path = session_record.locate(session_id, environ)
        state = _scan(path)
    except session_record.Unreadable as exc:
        return got, [("record", str(exc))]
    for key in ("model", "effort", "context_tokens", "last_line"):
        got[key] = state[key]
    got["last_activity_at"] = _last_stamp(state["stamps"])
    why = []
    if got["context_tokens"] is None and state["model"] is not None:
        why.append(("context_tokens", "응답의 토큰 사용량을 읽지 못했다"))
    if state["calls"]:
        asked_at, questions = list(state["calls"].values())[-1]
        if questions is None:
            why.append(("question", "열린 질문 창 호출의 입력을 읽지 못했다"))
        else:
            got["question"] = {"asked_at": asked_at, "questions": questions}
    return got, why


def _is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def _main(row):
    return row.get("isSidechain") is not True


def _tokens(use, key):
    """사용량 칸의 정수. 칸이 없으면 0, 정수가 아니면 None."""
    value = use.get(key, 0)
    return value if _is_int(value) and value >= 0 else None


def _context(use):
    parts = [_tokens(use, k) for k in ("input_tokens", "cache_creation_input_tokens", "cache_read_input_tokens")]
    return None if None in parts else sum(parts)


def _spent(use):
    """응답이 토큰을 썼는가. 사용량이 모두 0 인 항목(Claude Code 가 오류 알림 등으로 지어 넣은 응답)은 모델 칸을 바꾸지
    않는다."""
    return any(_tokens(use, k) for k in ("input_tokens", "output_tokens", "cache_creation_input_tokens",
                                          "cache_read_input_tokens"))


def _first_line(content):
    """text 블록 글에서 비지 않은 첫 줄 — 제어 문자를 지우고 `LAST_LINE_MAX` 글자로 자른다. 없으면 None."""
    if not isinstance(content, list):
        return None
    for block in content:
        if not isinstance(block, dict) or block.get("type") != "text" or not isinstance(block.get("text"), str):
            continue
        for line in block["text"].splitlines():
            line = "".join(ch for ch in line if unicodedata.category(ch) != "Cc").strip()
            if line:
                return line if len(line) <= LAST_LINE_MAX else line[:LAST_LINE_MAX] + "…"
    return None


def _unwrap(inp):
    """질문 창 호출 입력의 질문 목록. `__unparsedToolInput.raw` · 글자로 담긴 목록은 JSON 으로 풀어 읽는다."""
    if isinstance(inp, dict) and "questions" not in inp and isinstance(inp.get("__unparsedToolInput"), dict):
        try:
            inp = json.loads(inp["__unparsedToolInput"].get("raw"))
        except (TypeError, ValueError):
            return None
    qs = inp.get("questions") if isinstance(inp, dict) else None
    if isinstance(qs, str):
        try:
            qs = json.loads(qs)
        except ValueError:
            return None
    return qs if isinstance(qs, list) and qs else None


def _question_shape(inp):
    """질문마다 여럿 고르기 여부와 선택지의 이름 · 설명만. 질문 글은 싣지 않는다. 읽지 못하면 None."""
    qs = _unwrap(inp)
    if qs is None:
        return None
    out = []
    for q in qs:
        opts = q.get("options") if isinstance(q, dict) else None
        if not isinstance(opts, list):
            return None
        options = []
        for o in opts:
            if not isinstance(o, dict) or not isinstance(o.get("label"), str):
                return None
            desc = o.get("description")
            options.append({"label": o["label"], "description": desc if isinstance(desc, str) else None})
        out.append({"multi_select": q.get("multiSelect") is True, "options": options})
    return out


def _calls(row, msg, state):
    for block in msg.get("content") or []:
        if isinstance(block, dict) and block.get("type") == "tool_use" and block.get("name") == ASK_TOOL \
                and isinstance(block.get("id"), str):
            when = row.get("timestamp") if isinstance(row.get("timestamp"), str) else None
            state["calls"].setdefault(block["id"], (when, _question_shape(block.get("input"))))


def _results(line, state):
    """결과가 달린 질문 창 호출을 지운다. 열린 호출의 번호가 든 줄만 JSON 으로 푼다."""
    if not any(tool_id in line for tool_id in state["calls"]):
        return
    try:
        row = json.loads(line)
    except ValueError:
        return
    msg = row.get("message") if isinstance(row, dict) else None
    content = msg.get("content") if isinstance(msg, dict) else None
    for block in content if isinstance(content, list) else []:
        if isinstance(block, dict) and block.get("type") == "tool_result":
            state["calls"].pop(block.get("tool_use_id"), None)


def _assistant(row, state):
    msg = row.get("message")
    if not isinstance(msg, dict) or not _main(row):
        return
    if isinstance(msg.get("content"), list):
        _calls(row, msg, state)
    use = msg.get("usage")
    if isinstance(use, dict) and _spent(use) and isinstance(msg.get("model"), str):
        state["model"] = msg["model"]
        state["context_tokens"] = _context(use)
    line = _first_line(msg.get("content"))
    if line is not None:
        state["last_line"] = line


def _api_request(row, state):
    params = row.get("params")
    config = params.get("output_config") if isinstance(params, dict) else None
    effort = config.get("effort") if isinstance(config, dict) else None
    state["effort"] = effort if isinstance(effort, str) else None


def _last_stamp(lines):
    """`timestamp` 가 있는 마지막 항목의 값 — 뒤에서부터 풀어 본다(깨진 줄은 건너뛴다)."""
    for line in reversed(lines):
        try:
            row = json.loads(line)
        except ValueError:
            continue
        if isinstance(row, dict) and isinstance(row.get("timestamp"), str):
            return row["timestamp"]
    return None


def _scan(path):
    """기록을 한 줄씩 읽는다. 필요한 종류의 줄만 JSON 으로 풀고, JSON 이 아닌 줄은 건너뛴다."""
    state = {"model": None, "effort": None, "context_tokens": None, "last_line": None,
             "stamps": collections.deque(maxlen=STAMP_LOOKBACK), "calls": {}}
    try:
        with open(str(path), encoding="utf-8", errors="replace") as f:
            for line in f:
                if '"timestamp"' in line:
                    state["stamps"].append(line)
                if state["calls"] and "tool_result" in line:
                    _results(line, state)
                if '"assistant"' not in line and '"api-request"' not in line:
                    continue
                try:
                    row = json.loads(line)
                except ValueError:
                    continue
                if not isinstance(row, dict):
                    continue
                if row.get("type") == "assistant":
                    _assistant(row, state)
                elif row.get("type") == "api-request":
                    _api_request(row, state)
    except OSError as exc:
        raise session_record.Unreadable("세션 기록을 읽지 못했다: %s — %s" % (Path(path).name, exc.__class__.__name__))
    return state
