# -*- coding: utf-8 -*-
"""resume_notice.py — 끊기 좋은 자리에서 「끊고 잇기」 지시서의 경로를 알리는 줄을 짓는다(설계 §7). 명령줄은 없다 — 부르는 쪽이 낸다.

줄에는 확인한 사실만 싣는다: 어느 자리인지 · 장부의 살아 있는 하위 agent 수 · 읽을 지시서 경로. 끊기를 권할지는 리더가 그 지시서의
조건으로 정한다. 장부의 이름이 `hc ls` 의 터미널 이름에 있으면 세션 담당자이고(끝난 터미널이면 끝난 담당자다), 나머지 줄이 하위 agent 다.
지시서가 그 자리에 없으면 `sent_line` · `merged_line` 은 `FileNotFoundError` 를 낸다 — 부르는 쪽이 접는다.
"""
from __future__ import annotations

import json
import shutil
import subprocess
from pathlib import Path
from typing import Dict, List, Optional

import owner_record

RESUME_AFTER_S = 3600   # 본 세션의 캐시 수명에서 온 기본값 — 지난 시간 줄에만 쓴다
HC_TIMEOUT_S = 5.0      # 장부 명령이 안내 하나 때문에 붙잡히지 않을 시간
PREFIX = "[spec-distill] 자리 — "


def resume_doc() -> str:
    path = Path(__file__).resolve().parent.parent / "references" / "conducting-resume.md"
    if not path.is_file():
        raise FileNotFoundError(str(path))
    return str(path)


def terminals() -> Optional[Dict[str, bool]]:
    """`hc ls` 의 터미널 이름 → 그 이름의 살아 있는 터미널이 있는지. hc 가 없으면 빈 것, 읽지 못했거나 HC_TIMEOUT_S 를 넘기면 None."""
    hc = shutil.which("hc")
    if hc is None:
        return {}
    try:
        p = subprocess.run([hc, "ls", "--json", "--all"], stdin=subprocess.DEVNULL, capture_output=True,
                           timeout=HC_TIMEOUT_S)
        if p.returncode != 0:
            return None
        out: Dict[str, bool] = {}
        for t in json.loads(p.stdout.decode("utf-8"))["terminals"]:
            if t.get("name"):
                out[t["name"]] = out.get(t["name"], False) or t.get("state") == "live"
        return out
    except (OSError, subprocess.TimeoutExpired, ValueError, KeyError, TypeError, AttributeError):
        return None


def _subagents(rows: List[dict], terms: Optional[Dict[str, bool]]) -> str:
    count = "모름" if terms is None else sum(r["이름"] not in terms for r in rows)
    return "장부의 살아 있는 하위 agent %s" % count


def sent_line(row: dict, rows: List[dict]) -> Optional[str]:
    """방금 등록한 줄 row 가 계획 · 구현 · 머지 준비 세션 담당자의 것이면 그 자리의 줄. rows 는 장부의 살아 있는 agent 줄 전체다."""
    if owner_record.work_text(row["일"]).partition(owner_record.JOIN)[0] not in owner_record.KEEP_TMP_WORKS:
        return None
    terms = terminals()
    if not terms or not terms.get(row["이름"]):
        return None
    return "%s%s 담당자를 보낸 직후(%s) · %s · 지시서: %s" % (PREFIX, row["일"], row["에픽"], _subagents(rows, terms), resume_doc())


def merged_line(epic: str, rows: List[dict], removed: bool) -> str:
    """에픽 epic 의 정리가 남긴 것 없이 끝난 자리의 줄. removed 는 지운 것이 있는지다."""
    did = "의 임시 폴더 정리를 마쳤다" if removed else "에서 지울 임시 폴더를 찾지 못했다"
    return "%s%s %s · %s · 걸음 6 의 남은 일을 끝낸 뒤 읽을 지시서: %s" % (
        PREFIX, epic, did, _subagents(rows, terminals()), resume_doc())


def elapsed_tail(elapsed: Optional[float]) -> str:
    """지난 시간 줄의 끝에 붙일 글 — RESUME_AFTER_S 를 넘었을 때만 있다. 지시서가 없으면 빈 글이다."""
    if elapsed is None or elapsed <= RESUME_AFTER_S:
        return ""
    try:
        return " · 지시서: " + resume_doc()
    except FileNotFoundError:
        return ""
