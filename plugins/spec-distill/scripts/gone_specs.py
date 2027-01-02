#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gone_specs.py — 에픽의 설계문서였다가 지금은 그렇게 읽히지 않는 문서를 기본 브랜치의 이력에서 찾는다. 옛 형식 로드맵에만 쓴다.

상태 계산은 지금 읽히는 설계문서만 싣고 원래 몇이었는지는 세지 않는다. 끝내기 관문(`deferral.finish`)이 그 보고를 넘기면, 사라졌거나
머리말이 깨진 문서의 미룸 항목 가운데 지금 세어지지 않는 것만 사유로 돌려준다 — 이름을 바꾼 문서 · 항목이 없던 문서 · 항목을 남은 문서로 옮기고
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
from roadmap_model import RECEIVED, FormatError, frontmatter, unquote  # noqa: E402
from roadmap_status import find_specs  # noqa: E402
from team_layout import LAYOUT_TEAM  # noqa: E402

STATUS_RE = re.compile(r"\n?([A-Z])\d*")
# 바뀐 파일 하나 — before · after 는 견준 두 커밋, old · new 는 그 안의 경로(더했거나 지웠으면 한쪽이 None)
Change = collections.namedtuple("Change", "before after old new")


TOP = ":(top,literal)"   # 레포 뿌리 기준 · 글자 그대로의 경로
UNSURE = "일부러 뺐는지는 확인하지 못했다"


class Unread(Exception):
    """이력을 읽지 못했다 — 사유 글을 싣는다."""


def _git(git, *args) -> str:
    rc, out, err = git.run_err(*args, env=git.pathspec_env())
    if rc != 0:
        git.fail(args[0], rc, err)
        raise Unread(git.failures[-1])
    return out


def _changes(tokens: list, before=None, after=None) -> list:
    """`--name-status -z` 가 낸 조각들을 바뀐 파일로. log 면 파일 앞에 커밋 줄(--format=%H)이 있고, 견준 것은 그 커밋과 첫 부모다."""
    out, rest = [], iter(tokens)
    for token in rest:
        status = STATUS_RE.fullmatch(token)
        if status is None:
            if token:   # 커밋 줄. 빈 것은 출력의 끝이다
                before, after = token + "^1", token
            continue
        old = new = next(rest)
        if status.group(1) == "R":
            new = next(rest)
        elif status.group(1) == "A":
            old = None
        elif status.group(1) == "D":
            new = None
        out.append(Change(before, after, old, new))
    return out


def _log(git, folder: str, main: str, *more) -> list:
    """기본 브랜치의 첫 부모 이력에서 folder 안의 바뀐 파일들 — 새것부터. 머지 전 브랜치 안에서만 있던 것은 나오지 않는다."""
    out = _git(git, "log", "--no-show-signature", "--first-parent", "--diff-merges=first-parent", "--format=%H", "-M",
               "--text", "--name-status", "-z", *more, main, "--", TOP + folder)
    return _changes(out.split("\0"))


class _Docs:
    """커밋과 경로로 문서를 읽는다 — 같은 판은 한 번만."""

    def __init__(self, git):
        self.git, self.seen = git, {}

    def text(self, rev: str, path) -> str:
        if path is None:
            return ""
        if (rev, path) not in self.seen:
            text = self.git.blob(rev, path)
            if text is None:
                raise Unread("%s 의 %s 를 읽지 못했다" % (rev[:8], path))
            self.seen[rev, path] = text
        return self.seen[rev, path]

    def of(self, rev: str, path, bundle: str) -> bool:
        """그 판이 그 묶음의 설계문서인가 — `find_specs` 와 같은 규칙이다."""
        return unquote(legacy_names.source_of(frontmatter(self.text(rev, path)))) == bundle


def _trail(steps: list, c: Change) -> tuple:
    """(c 부터 지금까지 그 문서를 바꾼 것들 — 오래된 것부터, 지금 경로 — 지워졌으면 None)."""
    trail, path = [c], c.new
    for s in reversed(steps[:steps.index(c)]):
        if path is not None and s.old == path and s.after != trail[-1].after:
            trail.append(s)
            path = s.new
    return trail, path


def _exit(docs, trail: list, bundle: str):
    """그 문서가 마지막으로 그 묶음의 설계문서가 아니게 된 변경. 지금도 설계문서거나 그랬던 적이 없으면 None."""
    for s in reversed(trail):
        if docs.of(s.after, s.new, bundle):
            return None
        if docs.of(s.before, s.old, bundle):
            return s
    return None


def _left(docs, hits: list, steps: list, bundle: str, read: set) -> list:
    """기본 브랜치에서 그 묶음의 설계문서가 아니게 된 문서들 — [(그렇게 된 변경, 지금 경로)]. 지금 읽히는 문서(read)와, 지워졌다가 같은
    경로로 돌아온 문서는 뺀다. hits 는 묶음을 가리키는 줄이 바뀐 것들이다. 머리말이 깨질 때는 그 줄이 바뀌지 않으므로, 빠진 자리는
    그 문서를 바꾼 것 모두(steps)에서 찾는다."""
    back, out = set(read), []
    for c in hits:
        if c.new in back or bundle not in docs.text(c.before, c.old) + docs.text(c.after, c.new):
            continue
        trail, path = _trail(steps, c)
        gone = None if path in back else _exit(docs, trail, bundle)
        if gone and gone.old not in back and (gone, path) not in out:
            out.append((gone, path))
        if path in back or docs.of(c.after, c.new, bundle):
            back.add(c.new)
    return out


def _behind(git, folder: str, main: str, b: dict) -> tuple:
    """남은 브랜치 끝에서 읽은 에픽 — (기본 브랜치에는 있는데 그 끝에서 읽히지 않는 [(문서, 어느 쪽인지 아는 말)], 지금 읽히는 문서들).
    브랜치가 이름을 바꾼 문서는 옛 이름도 읽히는 것이다. 기본 브랜치와 바로 견주면 서로 닮은 문서가 잘못 짝지어져 갈라진 곳부터 본다."""
    if not b.get("tip"):
        return [], set(b["specs"])
    told = len(git.failures)
    base = git.merge_base(main, b["tip"])
    block = {"fields": {}, "kind": b["kind"]}
    there = find_specs(git, main, block, b["bundle"], folder)
    then = find_specs(git, base, block, b["bundle"], folder) if base else []
    if len(git.failures) > told:
        raise Unread(git.failures[told])
    read = set(b["specs"])
    if base:
        renamed = _git(git, "diff", "-M", "--diff-filter=R", "--name-status", "-z", base, b["tip"], "--", TOP + folder)
        read |= {c.old for c in _changes(renamed.split("\0"), base, b["tip"]) if c.new in b["specs"]}
    out = []
    for path in there:
        if path in read:
            continue
        if not base:
            side = "그 브랜치와 갈라진 곳은 찾지 못했다"
        elif path in then:
            side = "갈라진 곳 %s 에서도 설계문서였으니 그 브랜치에서 빠졌다. %s" % (base[:8], UNSURE)
        else:
            # squash 머지 · 공통 조상 여럿 · 이름 바꿈이면 받았다가 뺀 문서도 여기로 온다
            side = "갈라진 곳 %s 에서는 설계문서가 아니었다. 그 브랜치가 아직 받지 않았는지, 받았다가 뺐는지는 확인하지 못했다" % base[:8]
        out.append((path, side))
    return out, read


def _now(git, docs, tree: str, paths: list) -> str:
    """지금 읽는 트리에 그 파일이 있는지 — 읽히지 않는 것과 없는 것은 할 일이 다르다."""
    there = [path for path in paths if not git.absent(tree, path)]
    for path in there:
        docs.text(tree, path)   # 없다고도 있다고도 확인하지 못하면 Unread
    if there:
        return "읽은 자리에는 지금 %s 에 파일이 있지만 그 에픽의 설계문서로 읽히지 않는다" % " · ".join(there)
    return "읽은 자리에는 지금 그 파일이 없다"


def _target(b: dict) -> bool:
    """이력을 볼 에픽 — 설계문서가 모두 없는 에픽과 산출물을 적은 에픽은 `deferral` 이 상태 계산의 보고만으로 가른다."""
    return (b["kind"] == "bundle" and "산출물" not in b["extras"] and bool(b["specs"])
            and (b["stage"] in RECEIVED or b["stage"].startswith("일부 머지")))


def _uncounted(text: str, counted: set):
    """그 글의 미룸 표에서 지금 세지 못한 것을 말하는 글. 없으면 None."""
    try:
        items = [item for item, _why, _recv in deferred_rows(text) if item not in counted]
    except FormatError as exc:
        return "그 미룸 표도 읽지 못했다(%s)" % exc
    return "지금 세지 못한 미룸 항목: " + " · ".join("「%s」" % item for item in items) if items else None


def _reasons(git, main: str, report: dict, targets: list, looked_at) -> list:
    folder, docs = report["settings"]["specs_dir"], _Docs(git)
    # 개수를 세는 -S 는 출처를 다른 묶음으로 바꾼 커밋을 놓친다(폴더 경로의 수는 같다). 묶음은 모두 로드맵 폴더에 있다 — 묶음마다 `|` 로 잇지 않고
    # 그 폴더 하나로 찾는다(이으면 열다섯 묶음에 8초가 넘었다). -G 는 확장 정규식이라 특수 글자를 피하고, `-diff` 를 건 파일은 --text
    # 가 없으면 건너뛴다
    place = re.sub(r"([][\\.(){}*+?^$|])", r"\\\1", targets[0]["bundle"].rpartition("/")[0] + "/")
    hits, steps = _log(git, folder, main, "-G" + place), _log(git, folder, main)
    out = []
    for b in targets:
        behind, read = _behind(git, folder, main, b)
        counted = {h["item"] for h in report["handoffs"] or [] if h["giver"] == b["id"]}
        found = [(path, _uncounted(docs.text(main, path), counted), "기본 브랜치에는 있고 " + side) for path, side in behind]
        for c, path in _left(docs, hits, steps, b["bundle"], read):
            if any(path in x["specs"] for x in report["blocks"] if x is not b):
                continue   # 출처를 바꿔 다른 에픽의 설계문서로 읽힌다 — 그 표는 그 에픽의 것으로 센다
            what = _uncounted(docs.text(c.before, c.old), counted)
            if what:   # 알릴 것이 있을 때만 지금 파일을 본다 — 읽을 수 없는 자리여도 다 센 문서는 막지 않는다
                now = _now(git, docs, b.get("tip") or main, [p for p in dict.fromkeys((path, c.old)) if p])
                found.append((c.old, what, "기본 브랜치 커밋 %s 부터 · %s. %s" % (c.after[:8], now, UNSURE)))
        out += ["%s 의 설계문서였던 %s 를 %s그 에픽의 설계문서로 읽지 못했다. %s — %s" % (b["id"], path, looked_at(b), what, known)
                for path, what, known in found if what]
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
    if not shallow:
        return reasons, []
    return reasons, ["확인하지 못함 · 얕은 클론이라 앞 이력이 없다 — 받은 이력 앞에서 사라진 설계문서가 있는지 모른다: %s"
                     % " · ".join(b["id"] for b in targets)]
