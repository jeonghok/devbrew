#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""holder_history.py — 기계 상태의 표지 세션 이력(`## 표지 세션`)을 대조 판정이 받는 `human_lines.Sessions` 로 바꾼다.

읽기만 한다. 기계 상태 파일이 없으면 빈 이력이고, 읽지 못하면 `human_lines.HistoryUnreadable` 이다(막는 쪽).
표지 세션 밖의 절은 줄 검사 없이 건너뛴다 — 다른 절이 깨져도 이력은 읽는다.
"""
from __future__ import annotations

import datetime
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conductor_state  # noqa: E402
import human_lines  # noqa: E402
from state_path import state_root  # noqa: E402

SKIP = tuple(name for name, _cols in conductor_state.SECTIONS if name != conductor_state.HOLDERS)
_STAMP = "%Y-%m-%d %H:%M %z"


def taken_epoch(text):
    """`YYYY-MM-DD HH:MM ±HHMM` 의 epoch 초. `-` 이거나 읽지 못하면 None — 그 세션은 알림에 센다."""
    try:
        return datetime.datetime.strptime(text, _STAMP).timestamp()
    except (TypeError, ValueError, OverflowError):
        return None


def holders(root, roadmap_rel: str) -> list:
    """`roadmap_rel` 은 기계 상태 머리의 `roadmap` 과 글자가 같아야 한다 — 다르면 HistoryUnreadable."""
    try:
        path = conductor_state.machine_path(state_root(str(root)), roadmap_rel)
        data = conductor_state.load(path, roadmap_rel, skip=SKIP)
    except (conductor_state.MachineError, OSError) as exc:
        raise human_lines.HistoryUnreadable(str(exc))
    return [human_lines.Holder(r["세션"], taken_epoch(r["잡은 때"])) for r in data.get(conductor_state.HOLDERS, [])]


def sessions(root, roadmap_rel: str) -> human_lines.Sessions:
    return human_lines.Sessions(lambda: holders(root, roadmap_rel))
