#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""rules_copy.py — 상태 브랜치의 규칙 사본과 그 출발 기록(`rules-base.md`)을 읽고, 다시 얹을 때의 글을 정하는 계산.

어느 커밋에 규칙 파일이 있는지를 셋으로 가르고(있음 · 없음 · 읽지 못함), 출발 기록의 글에서 커밋을 읽는다.
올리지 못한 규칙 고침을 남의 끝 위에 다시 얹을 때 두 파일에 둘 글은 `replayed` 가 정한다. 쓰지 않는다.

`conductor_branch` 는 함수 안에서 가져온다 — 그쪽이 이 모듈을 맨 위에서 가져와도 서로 물리지 않게.
"""
from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path
from typing import NamedTuple, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
from team_status import UNKNOWN, rules_paths  # noqa: E402

BASE_HEAD = "기본 브랜치 커밋: "
RESET_WHAT = "규칙 되돌림"   # `rules-reset` 이 만드는 커밋의 글 — 다시 얹을 때 이 글로 되돌리기를 알아본다
UNREAD = ("규칙 파일을 읽지 못해 규칙 고침을 다시 얹지 않았다(%s %s) — 이 기계의 커밋은 로컬에 남아 있다. "
          "읽을 수 있게 된 뒤 conductor_status.py sync 로 올린다")
MINE = "이 기계의 올리지 못한 커밋"
PARENT = "이 기계의 올리지 못한 커밋의 부모"
ONTO = "다시 얹을 자리의 커밋"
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


def starts(text: Optional[str]) -> list:
    """출발 기록의 줄마다 적힌 커밋(40자) — 꼴 밖인 줄은 None. 그 커밋이 이 레포에 있는지는 보지 않는다."""
    found = [_BASE_RE.fullmatch(line) for line in (text or "").splitlines()]
    return [m.group(1) if m else None for m in found]


def at(root, commit: str, path: str) -> At:
    """그 커밋의 그 경로(레포 뿌리 기준). `conductor_branch.read` 는 없는 것과 읽지 못한 것을 모두 None 으로 내므로,
    `ls-tree` 가 0 으로 끝나고 아무것도 내지 않을 때만 「없음」 이다. 나머지(git 실패 · 파일이 아닌 것)는 「읽지 못함」."""
    import conductor_branch as CB
    text = CB.read(root, commit, path)
    if text is not None:
        return At(STATES[0], text)
    rc, out, _e = CB.git(root, "ls-tree", "--full-tree", commit, "--", path)
    return At(STATES[1] if rc == 0 and not out else STATES[2], None)


def copy_text(root, commit: str, team, which: str) -> Optional[str]:
    """다시 얹을 때 읽는 그 커밋(`which` — 어느 쪽인지)의 규칙 사본 — 없으면 None, 읽지 못하면 BranchError(3). 읽지 못한 것을 없는 것으로 보면
    되돌리기가 되거나 있는 사본을 덮어 규칙을 지운다."""
    import conductor_branch as CB
    got = at(root, commit, team.rules)
    if got.state == STATES[2]:
        raise CB.BranchError(3, UNREAD % (which, commit[:8]), told=True)
    return got.text


def older(root, a: str, b: str) -> Optional[str]:
    """두 커밋 가운데 오래된 쪽 — 같으면 그 커밋, 한쪽이 다른 쪽의 조상이면 조상. 조상이 아니거나 알 수 없으면 None."""
    import conductor_branch as CB
    for inner, outer in ((a, b), (b, a)):
        rc, out, _e = CB.git(root, "rev-list", "-1", "%s..%s" % (outer, inner))
        if rc == 0 and not out.strip():   # inner 의 이력이 모두 outer 에 들어 있다
            return inner
    return None


def _named(record: Optional[str]) -> list:
    """출발 기록의 줄들 — 기록이 없으면 「알 수 없음」 한 줄."""
    return (record or "").splitlines() or [BASE_HEAD + UNKNOWN]


def _both(a: Optional[str], b: Optional[str]) -> str:
    """하나로 정하지 못한 두 출발 기록 — 줄을 차례로 모두 둔다(같은 줄도 합치지 않는다). 늘 두 줄 이상이라 `base_commit` 이 None 이고
    판정은 「갈라짐」 이다."""
    return "".join(line + "\n" for text in (a, b) for line in _named(text))


def _start(root, onto_base: Optional[str], my_base: Optional[str]) -> str:
    """다시 얹은 사본의 출발 기록 — 한쪽이 다른 쪽을 담았으면(같은 줄의 수까지) 담은 쪽, 아니면 오래된 쪽 하나, 하나로 정하지 못하면 둘 다."""
    for record, other in ((onto_base, my_base), (my_base, onto_base)):
        if record and not Counter(_named(other)) - Counter(_named(record)):
            return record
    mine, theirs = base_commit(root, my_base), base_commit(root, onto_base)
    kept = older(root, theirs, mine) if mine and theirs else None
    return BASE_HEAD + kept + "\n" if kept else _both(onto_base, my_base)


def replayed(root, team, parent: Optional[str], commit: str, onto_copy: Optional[str], onto_base: Optional[str],
             message: str = "") -> tuple:
    """올리지 못한 `commit` 의 규칙 고침을 `onto_copy` · `onto_base` 가 있는 자리에 다시 얹은 (사본 글, 출발 기록 글) — None 은 파일 없음.
    사본을 처음 만든 커밋은 빈 글이 아니라 그 사본이 출발한 기본 브랜치 커밋의 규칙 글과 견준다 — 빈 글과 견주면 사본 전체가
    더한 줄이 되어 저쪽이 뺀 규칙이 되살아난다. 출발이 서로 다르면 오래된 쪽을 남긴다 — 새 쪽을 남기면 그 사이 기본 브랜치에서
    바뀐 규칙이 드러나지 않는다. 있던 사본의 고침인데 얹을 자리의 사본이 없어졌으면 이쪽 사본을 통째로 두고 「갈라짐」 으로 남긴다 —
    저쪽이 뺀 규칙이 그 안에 있을 수 있다. 사본을 지운 커밋은 그 커밋의 글(`message`)이 되돌리기일 때만 저쪽 고침까지 지운다."""
    import conductor_branch as CB
    rules, base = rules_paths(team)
    mine, my_base = copy_text(root, commit, team, MINE), CB.read(root, commit, base)
    if mine is None and message.startswith(CB.MESSAGE % (RESET_WHAT, "")):   # 되돌리기 — 저쪽 고침까지 물린다
        return None, None
    before = copy_text(root, parent, team, PARENT) if parent else None
    if mine is not None and onto_copy is None:   # 얹을 자리에 사본이 없다 — 더한 줄만 두면 나머지 규칙이 빠지므로 통째로 옮긴다
        return mine, my_base if before is None else _both(None, my_base)
    if mine is None:
        # `sync` 가 지웠다 — 기본 브랜치와 같아진 사본만 지우므로, 저쪽이 그 사이 고쳤으면 두고 다음 `sync` 가 다시 판정한다.
        # 되돌리기와는 커밋의 글로 가른다. `STATUS.md` 도 바꿨는지로는 못 가른다 — 현황이 그대로면 `sync` 도 두 파일만 바꾼다.
        return (None, None) if onto_copy == before else (onto_copy, onto_base)
    if before is not None:   # 있던 사본의 고침
        return CB._line_edit(before, mine, onto_copy, once=True), _start(root, onto_base, my_base)
    start = base_commit(root, my_base)
    text = at(root, start, rules) if start else None
    if text is None or text.state == STATES[2]:   # 무엇을 뺐는지 모른다 — 두 사본의 줄을 모두 남기고 갈라짐으로 둔다
        return CB._line_edit(None, mine, onto_copy, once=True), _both(onto_base, my_base)
    return CB._line_edit(text.text, mine, onto_copy, once=True), _start(root, onto_base, my_base)
