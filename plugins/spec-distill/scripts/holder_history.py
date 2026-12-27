#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""holder_history.py — 기계 상태의 표지 세션 이력(`## 표지 세션`)을 대조 판정이 받는 `human_lines.Sessions` 로 바꾼다.

읽기만 한다. 기계 상태 파일이 없으면 빈 이력이고, 읽지 못하면 `human_lines.HistoryUnreadable` 이다(막는 쪽).
표지 세션 밖의 절은 줄 검사 없이 건너뛴다 — 다른 절이 깨져도 이력은 읽는다.
상태 계산이 가져오는 잠긴 파일이다 — 잠긴 파일 밖에서는 읽기 함수만 이름으로 가져오고, git 은 `GIT_ALLOWED` 만 부른다.
"""
from __future__ import annotations

import datetime
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import human_lines  # noqa: E402
from conductor_state import HOLDERS, MachineError, empty, load, machine_path  # noqa: E402 — 기계 상태 읽기만
from state_path import state_root_for_common  # noqa: E402

GIT_ALLOWED = frozenset({"rev-parse"})
SKIP = tuple(name for name in empty() if name != HOLDERS)
_STAMP = "%Y-%m-%d %H:%M %z"


def state_root(root) -> Path:
    """`state_path.state_root` 와 같은 자리 — 공용 git 디렉토리에서 얻고, git 이 실패하면 root 의 `.claude/spec-distill`."""
    try:
        cp = subprocess.run(["git", "rev-parse", "--git-common-dir"], cwd=str(root), capture_output=True,
                            timeout=5, check=False)
    except (subprocess.TimeoutExpired, OSError):
        cp = None
    said = "" if cp is None else os.fsdecode(cp.stdout).strip()   # 로캘의 글자표로 풀지 않는다 — `state_path._common_dir` 와 같게
    if cp is None or cp.returncode != 0 or not said:
        print("[spec-distill] state root fallback: cwd (%s) — main repo 미해석" % root, file=sys.stderr)
        return Path(root) / ".claude" / "spec-distill"
    common = Path(said)
    return state_root_for_common(common if common.is_absolute() else (Path(root) / common).resolve())


def taken_epoch(text):
    """`YYYY-MM-DD HH:MM ±HHMM` 의 epoch 초. `-` 이거나 읽지 못하면 None — 그 세션은 알림에 센다."""
    try:
        return datetime.datetime.strptime(text, _STAMP).timestamp()
    except (TypeError, ValueError, OverflowError):
        return None


def holders(root, roadmap_rel: str) -> list:
    """`roadmap_rel` 은 기계 상태 머리의 `roadmap` 과 글자가 같아야 한다 — 다르면 HistoryUnreadable."""
    try:
        path = machine_path(state_root(root), roadmap_rel)
        data = load(path, roadmap_rel, skip=SKIP)
    except (MachineError, OSError) as exc:
        raise human_lines.HistoryUnreadable(str(exc))
    return [human_lines.Holder(r["세션"], taken_epoch(r["잡은 때"])) for r in data.get(HOLDERS, [])]


def sessions(root, roadmap_rel: str) -> human_lines.Sessions:
    return human_lines.Sessions(lambda: holders(root, roadmap_rel))
