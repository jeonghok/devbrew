# -*- coding: utf-8 -*-
"""resume_notice.py — 끊기 좋은 자리에서 「끊고 잇기」 지시서의 경로를 알리는 줄을 짓는다(설계 §7). 명령줄은 없다 — 부르는 쪽이 낸다.

줄에는 확인한 사실만 싣는다: 어느 자리인지 · 장부의 agent 가운데 세션 담당자로 확인되지 않은 줄 수 · 읽을 지시서 경로. 끊기를 권할지는
리더가 그 지시서의 조건으로 정한다. 장부의 이름이 `hc ls` 의 터미널 이름에 있거나(끝난 터미널이면 끝난 담당자다) worktree 칸이
`<서버>:<경로>` 면 세션 담당자다. 나머지는 하위 agent 이거나 터미널이 지워진 담당자다 — 장부만으로는 가르지 못한다.
지시서가 그 자리에 없으면 `sent_line` · `merged_line` 은 `FileNotFoundError` 를 낸다 — 부르는 쪽이 접는다.
"""
from __future__ import annotations

import json
import re
import shutil
import subprocess
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import owner_record

RESUME_AFTER_S = 3600   # 본 세션의 캐시 수명에서 온 기본값 — 지난 시간 줄에만 쓴다
HC_TIMEOUT_S = 5.0      # 장부 명령이 안내 하나 때문에 붙잡히지 않을 시간
PREFIX = "[spec-distill] 자리 — "
NO_HC = "hc 가 없다"


def resume_doc() -> str:
    path = Path(__file__).resolve().parent.parent / "references" / "conducting-resume.md"
    if not path.is_file():
        raise FileNotFoundError(str(path))
    return str(path)


class Unread(Exception):
    """`hc` 는 있는데 터미널 목록을 읽지 못했다 — 글이 까닭이다."""


def terminals() -> Tuple[Optional[Dict[str, bool]], str]:
    """(`hc ls` 의 터미널 이름 → 그 이름의 살아 있는 터미널이 있는지, 빈 글). 목록을 얻지 못했으면 (None, 까닭)."""
    hc = shutil.which("hc")
    if hc is None:
        return None, NO_HC
    try:
        p = subprocess.run([hc, "ls", "--json", "--all"], stdin=subprocess.DEVNULL, capture_output=True,
                           timeout=HC_TIMEOUT_S)
        if p.returncode != 0:
            return None, "hc ls 종료 코드 %d" % p.returncode
        out: Dict[str, bool] = {}
        for t in json.loads(p.stdout.decode("utf-8"))["terminals"]:
            if t.get("name"):
                out[t["name"]] = out.get(t["name"], False) or t.get("state") == "live"
        return out, ""
    except subprocess.TimeoutExpired:
        return None, "hc ls 가 %g초 안에 답하지 않았다" % HC_TIMEOUT_S
    except OSError as exc:
        return None, "hc ls 를 돌리지 못했다(%s)" % type(exc).__name__
    except (ValueError, KeyError, TypeError, AttributeError) as exc:
        return None, "hc ls 의 출력을 읽지 못했다(%s)" % type(exc).__name__


def _on_server(row: dict) -> bool:
    """다른 서버에 띄운 담당자의 줄인가 — 이 컴퓨터의 `hc ls` 에는 없고 worktree 칸이 `<서버>:<경로>` 다."""
    return re.match(r"[^\s:/]+:\S", row["worktree"]) is not None


def _unconfirmed(rows: List[dict], terms: Optional[Dict[str, bool]], why: str) -> str:
    here = [r["이름"] for r in rows if not _on_server(r)]
    count = "모름(%s)" % why if here and terms is None else sum(name not in (terms or {}) for name in here)
    return "장부의 agent 가운데 세션 담당자로 확인되지 않은 것 %s" % count


def sent_line(row: dict, rows: List[dict]) -> Optional[str]:
    """방금 등록한 줄 row 가 계획 · 구현 · 머지 준비 세션 담당자의 것이면 그 자리의 줄. rows 는 장부의 살아 있는 agent 줄 전체다.
    일 칸에는 「구현 담당자 세션(계획 3)」 처럼 덧붙인 글이 흔해, 임시 폴더를 남기는 일과 같이 첫 낱말로만 가른다. `hc` 가 없으면
    이 컴퓨터에 세션 담당자도 없다. 있는데 읽지 못해 가르지 못하면 `Unread` 를 낸다."""
    if not owner_record.work_text(row["일"]).startswith(owner_record.KEEP_TMP_WORKS):
        return None
    terms, why = terminals()
    if not _on_server(row):
        if terms is None and why != NO_HC:
            raise Unread(why)
        if not (terms or {}).get(row["이름"]):
            return None
    return "%s세션 담당자(%s, %s)를 보낸 직후 · %s · 지시서: %s" % (PREFIX, row["에픽"], row["일"], _unconfirmed(rows, terms, why), resume_doc())


def merged_line(epic: str, rows: List[dict]) -> str:
    """에픽 epic 의 정리 명령이 종료 코드 0 으로 끝난 자리의 줄. 무엇을 지웠는지는 그 명령의 표준 출력이 말한다."""
    return "%s%s 의 정리 명령이 끝났다 · %s · 걸음 6 의 남은 일을 끝낸 뒤 읽을 지시서: %s" % (
        PREFIX, epic, _unconfirmed(rows, *terminals()), resume_doc())


def elapsed_tail(elapsed: Optional[float]) -> str:
    """지난 시간 줄의 끝에 붙일 글 — RESUME_AFTER_S 를 넘었을 때만 있다. 지시서가 없으면 그 사실을 붙인다."""
    if elapsed is None or elapsed <= RESUME_AFTER_S:
        return ""
    try:
        return " · 지시서: " + resume_doc()
    except FileNotFoundError as exc:
        return " · 지시서를 찾지 못했다: %s" % exc
