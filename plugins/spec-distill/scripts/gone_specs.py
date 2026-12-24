#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gone_specs.py — 에픽의 설계문서였다가 지금은 그렇게 읽히지 않는 문서를 기본 브랜치의 이력에서 찾는다. 옛 형식 로드맵에만 쓴다.

상태 계산은 지금 읽히는 설계문서만 싣고 원래 몇이었는지는 세지 않는다. 끝내기 관문(`deferral.finish`)이 그 보고를 넘기면, 사라진
문서의 미룸 항목 가운데 지금 세어지지 않는 것만 사유로 돌려준다 — 이름을 바꾼 문서 · 항목이 없던 문서 · 항목을 남은 문서로 옮기고
지운 문서는 사유가 아니다. 왜 없는지는 git 이 말해 주지 않으므로 잃었다고도 지웠다고도 하지 않는다. 읽기만 한다.
"""
from __future__ import annotations

import collections
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import legacy_names  # noqa: E402
from check_bundle_coverage import deferred_rows  # noqa: E402
from roadmap_model import FormatError, frontmatter, unquote  # noqa: E402
from roadmap_status import find_specs  # noqa: E402
from team_layout import LAYOUT_TEAM  # noqa: E402

STATUS_RE = re.compile(r"\n?([A-Z])\d*")
# 바뀐 파일 하나 — before · after 는 견준 두 커밋, old · new 는 그 안의 경로(더했거나 지웠으면 한쪽이 None)
Change = collections.namedtuple("Change", "before after old new")


class Unread(Exception):
    """이력을 읽지 못했다 — 사유 글을 싣는다."""


def _git(git, *args) -> str:
    rc, out, err = git.run_err(*args, env=git.pathspec_env())
    if rc != 0:
        git.fail(args[0], rc, err)
        raise Unread(git.failures[-1])
    return out


def _changes(git, args: list, folder: str, before=None, after=None) -> list:
    """args(git log 나 diff)가 낸 바뀐 파일들. 두 커밋을 주지 않으면 출력의 커밋과 그 첫 부모다."""
    tokens = iter(_git(git, *args, "-M", "--name-status", "-z", *(before and [before, after] or []), "--",
                       ":(top,literal)" + folder).split("\0"))
    out = []
    for token in tokens:
        status = STATUS_RE.fullmatch(token)
        if status is None:   # 커밋 줄(log 의 --format=%H)이나 끝의 빈 조각
            after, before = (token, token + "^1") if token else (after, before)
            continue
        path = next(tokens)
        new = next(tokens) if status.group(1) == "R" else path
        out.append(Change(before, after, None if status.group(1) == "A" else path, None if status.group(1) == "D" else new))
    return out


class _Docs:
    """커밋과 경로로 문서를 읽는다 — 같은 판은 한 번만."""

    def __init__(self, git):
        self.git, self.seen = git, {}

    def text(self, rev: str, path: str) -> str:
        if (rev, path) not in self.seen:
            text = self.git.blob(rev, path)
            if text is None:
                raise Unread("%s 의 %s 를 읽지 못했다" % (rev[:8], path))
            self.seen[rev, path] = text
        return self.seen[rev, path]

    def of(self, rev: str, path, bundle: str) -> bool:
        """그 판이 그 묶음의 설계문서인가 — `find_specs` 와 같은 규칙이다."""
        return path is not None and unquote(legacy_names.source_of(frontmatter(self.text(rev, path)))) == bundle


def _left(docs, changes: list, b: dict, read: set) -> list:
    """새것부터 늘어놓은 변경 가운데 그 에픽의 설계문서가 마지막으로 빠진 자리들. 지금 읽히는 문서(read)와 뒤에 돌아온 문서는 뺀다."""
    back, out = set(read), []
    for c in changes:
        was, now = docs.of(c.before, c.old, b["bundle"]), docs.of(c.after, c.new, b["bundle"])
        if now and not was:
            back.add(c.new)
        elif was and not now and c.old not in back:
            out.append(c)
    return out


def _renamed(git, folder: str, before: str, after: str) -> dict:
    return {c.old: c.new for c in _changes(git, ["diff", "--diff-filter=R"], folder, before, after)}


def _moved_to(git, folder: str, c: Change, main: str, blocks: list) -> bool:
    """출처를 바꾼 문서가 지금 다른 에픽의 설계문서로 읽히는가 — 그 뒤 이름이 바뀌었으면 따라간다."""
    if c.new is None:
        return False
    now = _renamed(git, folder, c.after, main).get(c.new, c.new)
    return any(now in b["specs"] for b in blocks)


def _behind(git, folder: str, main: str, b: dict) -> tuple:
    """남은 브랜치 끝에서 읽은 에픽 — (기본 브랜치에는 있는데 그 끝에서 읽히지 않는 문서들, 지금 읽히는 문서들). 브랜치가 이름을
    바꾼 문서는 옛 이름도 읽히는 것이다 — 기본 브랜치와 바로 견주지 않고 갈라진 곳부터 본다(서로 닮은 문서가 잘못 짝지어진다)."""
    if not b.get("tip"):
        return [], set(b["specs"])
    told = len(git.failures)
    base = git.merge_base(main, b["tip"])
    there = find_specs(git, main, {"fields": {}, "kind": b["kind"]}, b["bundle"], folder)
    if len(git.failures) > told:
        raise Unread(git.failures[told])
    renamed = _renamed(git, folder, base, b["tip"]) if base else {}
    read = set(b["specs"]) | {old for old, new in renamed.items() if new in b["specs"]}
    return [Change(main, b["tip"], path, None) for path in there if path not in read], read


def _target(b: dict) -> bool:
    """이력을 볼 에픽 — 설계문서가 모두 없는 에픽과 산출물을 적은 에픽은 `deferral` 이 상태 계산의 보고만으로 가른다."""
    return (b["kind"] == "bundle" and "산출물" not in b["extras"] and bool(b["specs"])
            and (b["stage"] in ("머지됨", "끝남") or b["stage"].startswith("일부 머지")))


def _reasons(git, main: str, report: dict, targets: list, looked_at) -> list:
    folder, docs, blocks = report["settings"]["specs_dir"], _Docs(git), report["blocks"]
    # 개수를 세는 -S 는 출처를 바꾸며 같은 경로를 글에 적은 것을 놓친다. 묶음은 모두 로드맵 폴더에 있다 — 묶음마다 `|` 로 잇지 않고
    # 그 폴더 하나로 찾는다(이으면 열다섯 묶음에 8초가 넘었다). -G 는 확장 정규식이라 특수 글자를 피한다
    lines = "-G" + re.sub(r"([][\\.(){}*+?^$|])", r"\\\1", targets[0]["bundle"].rpartition("/")[0] + "/")
    history = _changes(git, ["log", "--no-show-signature", "--first-parent", "--diff-merges=first-parent", "--format=%H", lines, main], folder)
    out = []
    for b in targets:
        behind, read = _behind(git, folder, main, b)
        counted = {h["item"] for h in report["handoffs"] or [] if h["giver"] == b["id"]}
        for c in behind + _left(docs, history, b, read):
            try:
                what = [item for item, _why, _recv in deferred_rows(docs.text(c.before, c.old)) if item not in counted]
                what = what and "지금 세지 못한 미룸 항목: " + " · ".join("「%s」" % item for item in what)
            except FormatError as exc:
                what = "그 미룸 표도 읽지 못했다(%s)" % exc
            if not what or _moved_to(git, folder, c, main, [x for x in blocks if x is not b]):
                continue
            here = c in behind
            out.append("%s 의 설계문서였던 %s 를 %s그 에픽의 설계문서로 읽지 못했다(%s) — %s. %s" % (
                b["id"], c.old, looked_at(b), "기본 브랜치에는 있다" if here else "기본 브랜치 커밋 %s 에서 빠졌다" % c.after[:8], what,
                "그 브랜치가 뺐는지 아직 받지 않았는지는 확인하지 못했다" if here else "일부러 뺐는지는 확인하지 못했다"))
    return out


def unread(git, report: dict, looked_at) -> tuple:
    """(끝났는지 말할 수 없는 사유들, 종료 코드를 바꾸지 않는 알림들). git 은 roadmap_status.Git, looked_at(블록)은 그 에픽의 문서를
    찾은 자리를 사유에 넣는 말이다."""
    targets = [b for b in report["blocks"] if _target(b)]
    if report.get("layout") == LAYOUT_TEAM or not targets:
        return [], []
    try:
        main = git.default_branch()[0]
        if main is None:
            raise Unread(git.default_reason)
        reasons = _reasons(git, main, report, targets, looked_at)
        shallow = _git(git, "rev-parse", "--is-shallow-repository").strip() != "false"
    except Unread as exc:
        return ["설계문서가 사라졌는지 기본 브랜치의 이력에서 읽지 못했다 — %s" % exc], []
    return reasons, ["확인하지 못함 · 얕은 클론이라 앞 이력이 없다 — 받은 이력 앞에서 사라진 설계문서가 있는지 모른다: %s"
                     % " · ".join(b["id"] for b in targets)] if shallow else []
