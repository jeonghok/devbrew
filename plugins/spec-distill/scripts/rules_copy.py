#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""rules_copy.py — 상태 브랜치의 규칙 사본과 그 출발 기록(`rules-base.md`)을 읽는 계산.

어느 커밋에 규칙 파일이 있는지를 셋으로 가르고(있음 · 없음 · 읽지 못함), 출발 기록의 글에서 커밋을 읽는다. 쓰지 않는다.

`conductor_branch` 는 함수 안에서 가져온다 — 그쪽이 이 모듈을 맨 위에서 가져와도 서로 물리지 않게.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import NamedTuple, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))

BASE_HEAD = "기본 브랜치 커밋: "
STATES = ("있음", "없음", "읽지 못함")
_BASE_RE = re.compile(re.escape(BASE_HEAD) + "([0-9a-f]{40})\n?")


class At(NamedTuple):
    state: str            # STATES 가운데 하나
    text: Optional[str]   # 「있음」 일 때의 글, 아니면 None


def base_commit(root, text: Optional[str]) -> Optional[str]:
    """`rules-base.md` 의 글 → 그 커밋(40자). 한 줄이 `BASE_HEAD + 40자` 와 맞고 그 커밋이 이 레포에 있을 때만 — 아니면 None."""
    import conductor_branch as CB
    m = _BASE_RE.fullmatch(text or "")
    if m is None:
        return None
    rc, _o, _e = CB.git(root, "cat-file", "-e", m.group(1) + "^{commit}")
    return m.group(1) if rc == 0 else None


def at(root, commit: str, path: str) -> At:
    """그 커밋의 그 경로(레포 뿌리 기준). `conductor_branch.read` 는 없는 것과 읽지 못한 것을 모두 None 으로 내므로,
    `ls-tree` 가 0 으로 끝나고 아무것도 내지 않을 때만 「없음」 이다. 나머지(git 실패 · 파일이 아닌 것)는 「읽지 못함」."""
    import conductor_branch as CB
    text = CB.read(root, commit, path)
    if text is not None:
        return At(STATES[0], text)
    rc, out, _e = CB.git(root, "ls-tree", "--full-tree", commit, "--", path)
    return At(STATES[1] if rc == 0 and not out else STATES[2], None)
