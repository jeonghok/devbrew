#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""job_guard.py — 결과 대조의 지킬 파일 셋: 과제 브랜치가 담당자가 고치면 안 되는 파일을 고쳤는지 본다.

지키는 것은 그 과제가 속한 팀의 규칙 파일 · 공통 규칙 파일 사본과 레포 안의 그 틀(`<플러그인 이름>/<틀 폴더>/<공통
규칙 파일 이름>` 꼴) · 같은 팀의 다른 과제 폴더 · 자기 과제 파일(INTENT.md)의 결정 기록
밖 칸(머리 · 목표 · 지시 원문 · 하지 않을 것)과 결정 기록 앞 줄이다. 남은 변경은 과제 브랜치가 기본 브랜치와 마지막으로
합친 자리(merge-base)의 판과 끝 판을 견준다 — 기본 브랜치를 합쳐 들어온 변경은 세지 않는다. 건드린 커밋 · merge 안 손
고침은 받음 뒤 변경과 같은 `roadmap_status.Git` 의 함수(`touched` · `changed_by` · `diff_names`)로 센다. 다른 팀 폴더는
보지 않는다. 읽기만 한다 — 받은 `git` 객체만 쓴다.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from pathlib import Path
from typing import NamedTuple, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import team_check  # noqa: E402
import team_files  # noqa: E402
import team_layout  # noqa: E402

RULES_CHANGED = ("지킬 파일 %s 를 과제 브랜치에서 고쳤다(커밋 %s) — 규칙 파일은 리더가 상태 브랜치 · 기본 브랜치에서 쓰고, "
                 "공통 규칙 파일 틀 고침은 과제 브랜치 밖에서 한다. 그 변경을 되돌리는 커밋을 더한 뒤 다시 대조한다")
OTHER_JOB_CHANGED = ("다른 과제 폴더의 %s 를 과제 브랜치에서 바꿨다(커밋 %s) — 재분해(update)는 과제 브랜치 밖(로드맵 수정 브랜치)에서 한다. "
                     "그 변경을 되돌리는 커밋을 더한 뒤 다시 대조한다")
FIELD_CHANGED = ("과제 파일 %s 의 %s 칸을 커밋 %s 가 `결정` 줄 없이 고쳤다 — 재분해 뒤 손 고침이면 같은 커밋에 결정 기록 끝 "
                 "`- 결정 · <날짜> · 「…」` 줄을 함께 커밋하고, 아니면 그 변경을 되돌리는 커밋을 더한다")
RECORD_CHANGED = "과제 파일 %s 의 결정 기록 앞 줄을 바꾸거나 지웠다 — 결정 기록은 끝에 덧붙이기만 받는다. 그 변경을 되돌리는 커밋을 더한다"
MERGE_INTENT = ("과제 파일 %s 의 %s 칸을 merge 커밋 %s 안에서 손으로 고쳤다 — `결정` 줄이 있어도 받지 않는다. "
                "merge 가 아닌 커밋으로 고치거나 그 변경을 되돌리는 커밋을 더한다")
MERGE_RULES = "(merge 커밋 안의 손 고침 포함)"
REVERTED = ("지킬 파일 %s 를 커밋 %s 가 건드렸으나 끝에 남은 변경이 없다(마지막으로 건드린 커밋 %s) — 받았다")
FIELD_REVERTED = ("과제 파일 %s 의 %s 칸을 커밋 %s 가 고쳤으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 %s) — 받았다")
FIELD_DECIDED = "과제 파일 %s 의 %s 칸을 커밋 %s 가 같은 커밋의 `결정` 줄과 함께 고쳤다(재분해 뒤 손 고침) — 받았다"
RECORD_REVERTED = ("과제 파일 %s 의 결정 기록 앞 줄을 커밋 %s 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 %s) — 받았다")

NO_BASE = "기본 브랜치와 합친 자리(merge-base)를 읽지 못해 지킬 파일 셋을 세지 못했다"
UNREAD = "지킬 파일 셋을 세지 못했다 — 읽지 못한 것: %s"
INTENT_BROKEN = "과제 파일 %s 를 칸으로 가르지 못했다(%s) — %s"
NO_CHANGER = "과제 파일 %s 의 %s 칸을 바꾼 커밋을 찾지 못했다"
NOT_FOUND = "(찾지 못함)"
HEAD_FIELD = "머리"
FIELDS = (HEAD_FIELD,) + tuple(team_files.SECTIONS[:3])
DECISION_HEAD = "- %s · " % team_files.DECISION_KINDS[6]


class Guard(NamedTuple):
    problems: list   # 거절 사유(결과 대조의 extra 로 들어간다)
    unknown: list    # 검사 불가 사유
    notes: list      # 알림 글(「알림: 」 없이 — 부르는 쪽이 붙인다)


def template_tail() -> str:
    """공통 규칙 파일 틀의 꼬리 — `<플러그인 이름>/<틀 폴더>/<공통 규칙 파일 이름>`. 이름은 플러그인 `plugin.json` 의 `name` 이다."""
    root = team_files.TEMPLATES.parent.parent
    with open(root / ".claude-plugin" / "plugin.json", encoding="utf-8") as fh:
        name = json.load(fh)["name"]
    return "%s/%s/%s" % (name, team_files.TEMPLATES.relative_to(root).as_posix(), team_layout.HANDBOOK_FILE)


def _short(commit: str) -> str:
    return commit[:8]


def _templates(git, revs: list) -> Optional[list]:
    """revs 의 추적 파일 가운데 공통 규칙 파일 틀 꼴의 경로(정렬). 못 읽으면 None(failures 에 남는다)."""
    tail = template_tail()
    found = set()
    for rev in revs:
        rc, out, err = git.run_err("ls-tree", "-r", "--name-only", "-z", rev)
        if rc != 0:
            git.fail("ls-tree", rc, err)
            return None
        found.update(p for p in out.split("\0") if p == tail or p.endswith("/" + tail))
    return sorted(found)


def _commits(git, main: str, tip: str) -> Optional[list]:
    """[(커밋, 바꾼 경로 집합, 부모들), …] 새 것부터 — `main..tip` 의 자기 커밋 전부. 커밋 목록은 경로 없이 받고(경로 한정
    log 는 한쪽 부모와 같은 merge 너머의 커밋을 숨긴다) merge 가 아닌 커밋의 경로는 커밋마다 따로 읽는다 — 경로 글자가 커밋
    경계로 읽히지 않는다. merge 의 경로 집합은 비어 있다. 못 읽으면 None(failures 에 남는다)."""
    rc, out, err = git.run_err("log", "--format=%H %P", "%s..%s" % (main, tip))
    if rc != 0:
        git.fail("log", rc, err)
        return None
    rows = []
    for line in out.splitlines():
        words = line.split()
        if not words:
            continue
        names = set()
        if len(words) < 3:
            rc, got, err = git.run_err("show", "--no-renames", "--format=", "--name-only", "-z", words[0])
            if rc != 0:
                git.fail("show", rc, err)
                return None
            names = {p.lstrip("\n") for p in got.split("\0") if p.lstrip("\n")}
        rows.append((words[0], names, words[1:]))
    return rows


def _hand_merge(git, commit: str, parents: list, path: str) -> Optional[bool]:
    """merge 커밋이 path 를 자동 merge 결과와 다르게 손으로 고쳤나. 못 읽으면 None."""
    got = git.touched(commit, parents, [path])
    return None if got is None else path in got


def _touchers(git, rows: list, path: str, unknown: list) -> Optional[tuple]:
    """(path 를 건드린 자기 커밋들 — 오래된 것부터, merge 안 손 고침이 있나). merge 는 손 고침일 때만 든다. 못 읽으면 None."""
    commits, merged = [], False
    for commit, names, parents in rows:
        if path in names:
            commits.append(commit)
        elif len(parents) >= 2:
            hand = _hand_merge(git, commit, parents, path)
            if hand is None:
                unknown.append(UNREAD % ("merge 커밋 %s 의 손 고침" % _short(commit)))
                return None
            if hand:
                commits.append(commit)
                merged = True
    return list(reversed(commits)), merged


def _protected(git, main: str, tip: str, team, job: str, base: str, rows: list, out: Guard):
    own = team.job(job) + "/"
    jobs = team.jobs + "/"
    tpl = _templates(git, [base, tip])
    if tpl is None:
        out.unknown.append(UNREAD % "공통 규칙 파일 틀의 자리")
        return
    paths = [team.rules, team_layout.handbook(team.roadmaps_dir), jobs] + tpl
    rc, left = git.diff_names(base, tip, paths)
    if rc != 0:
        out.unknown.append(UNREAD % "지킬 파일의 남은 변경")
        return
    touched = git.touched(tip, [main], paths)
    if touched is None:
        out.unknown.append(UNREAD % "지킬 파일을 건드린 커밋")
        return
    left = sorted(p for p in left if not p.startswith(own))
    for path in left + sorted(p for p in touched if not p.startswith(own) and p not in left):
        got = _touchers(git, rows, path, out.unknown)
        if got is None:
            return
        commits, merged = got
        if path in left:
            text = " · ".join(_short(c) for c in commits)
            if merged or not commits:
                text = (text + " " + MERGE_RULES) if text else MERGE_RULES
            out.problems.append((OTHER_JOB_CHANGED if path.startswith(jobs) else RULES_CHANGED) % (path, text))
        else:
            first, last = (_short(commits[0]), _short(commits[-1])) if commits else (NOT_FOUND, NOT_FOUND)
            out.notes.append(REVERTED % (path, first, last))


def _split(text: str) -> tuple:
    """(칸 이름 → 글, 결정 기록 줄들). 가르지 못하면 ValueError(FormatError)."""
    sections = team_files.intent_sections(text)
    lines = text.split("\n")
    goal = lines.index("## " + FIELDS[1], lines.index("---", 1) + 1)   # 머리 = 첫 목표 칸 머리 앞 전부(머리말 뒤 글도 든다)
    values = {HEAD_FIELD: "\n".join(lines[:goal])}
    for name in FIELDS[1:]:
        values[name] = sections[name]
    return values, team_files.decision_lines(text)


def _record(lines: list) -> bytes:
    """결정 기록 줄들의 바이트 — 줄마다 줄바꿈으로 끝난다(앞 줄 끝에 글자를 붙인 것도 덧붙이기가 아니다)."""
    return "".join(line + "\n" for line in lines).encode("utf-8")


def _appended(old: list, new: list) -> bool:
    return team_check.appended_only(_record(old), _record(new))


def _kept(old: list, new: list) -> bool:
    """old 의 줄이 모두 같은 차례로 new 에 있다(사이에 다른 줄이 끼어도 된다)."""
    rest = iter(new)
    return all(line in rest for line in old)


def _dropped_own(before: list, now: list, start: list, tip: list) -> bool:
    """커밋이 줄을 지우기만 했고(before 에서 now), 지운 줄이 기준에 없던 자기 줄이며 끝에도 없다 — 덧붙였다 지운 것이다."""
    if not _kept(now, before):
        return False
    gone = Counter(before) - Counter(now)
    return all(line not in start and line not in tip for line in gone)


class _Versions:
    """판마다 과제 파일을 한 번 읽어 가른다 — 없거나 가르지 못하면 None."""

    def __init__(self, git, path: str):
        self.git, self.path, self.cache = git, path, {}

    def at(self, rev: str):
        if rev not in self.cache:
            text = self.git.blob(rev, self.path)
            try:
                self.cache[rev] = None if text is None else _split(text)
            except ValueError:
                self.cache[rev] = None
        return self.cache[rev]

    def field(self, rev: str, name: str):
        got = self.at(rev)
        return None if got is None else got[0][name]

    def changed(self, commit: str, name: str, parents: list) -> bool:
        """그 커밋이 그 칸을 고쳤나 — merge 는 부모 어느 쪽과도 다를 때만 고친 것이다."""
        now = self.field(commit, name)
        return not parents or all(now != self.field(p, name) for p in parents)

    def decided(self, commit: str, parents: list, tip_record: list) -> bool:
        """그 커밋이 결정 기록 끝에 받을 수 있는 `- 결정 · ` 줄을 덧붙였고 그 줄이 끝 판에도 있나."""
        before, now = (self.at(parents[0]) if parents else None), self.at(commit)
        if before is None or now is None or not _appended(before[1], now[1]):
            return False
        return any(line.startswith(DECISION_HEAD) and team_files.decision_problem(line) is None and line in tip_record
                   for line in now[1][len(before[1]):])

    def producers(self, tip: str, name: str, own: set, parents: dict) -> tuple:
        """(손 고친 merge 들, 끝 값을 낸 merge 아닌 커밋들, 자기 커밋 밖에 닿았나) — 끝에서 조상 쪽으로 그 칸의 값이 같은
        부모만 따라간다. merge 의 값이 어느 부모와도 다르면 그 merge 가 손으로 고친 것이다."""
        hand, made, lost, stack, seen = [], [], False, [tip], set()
        while stack:
            commit = stack.pop()
            if commit in seen:
                continue
            seen.add(commit)
            if commit not in own:
                lost = True
                continue
            value, ps = self.field(commit, name), parents[commit]
            same = [p for p in ps if self.field(p, name) == value]
            if len(ps) >= 2 and not same:
                hand.append(commit)
            elif same:
                stack.extend(same)
            else:
                made.append(commit)
        return hand, made, lost


def _closes(anchor: list, before: list, now: list) -> bool:
    """열린 위반을 닫는 판인가 — now 가 닻(위반 전 판)에서 덧붙이기만이고, 닻 뒤에 덧붙인 줄들도 앞 판(before)의 닻 뒤
    줄들에서 덧붙이기만이다(되돌리는 커밋에 다른 줄 고침을 얹으면 닫지 않는다)."""
    return _appended(anchor, now) and _appended(before[len(anchor):], now[len(anchor):])


def _record_problem(versions, path: str, mine: list, parents: dict, start: list, tip: list, out: Guard):
    """결정 기록을 과제 브랜치의 커밋마다, 오래된 것부터 본다(앞 판 → 이 커밋의 판). merge 는 부모들의 줄을 차례 그대로
    두면 덧붙임으로 친다. 열린 위반이 없을 때 덧붙이기가 아니면 위반을 연다 — 닻은 그 앞 판이다. 열린 위반은 닻에서
    덧붙이기만인 판이 오면 닫힌다(되돌림). 덧붙였던 자기 줄을 지우기만 한 커밋은 그 자리에서 열고 닫는다. 끝에 열린 위반이
    남으면 거절, 닫힌 것만 있으면 받고 알린다."""
    if not _appended(start, tip):
        out.problems.append(RECORD_CHANGED % path)
        return
    anchor, opened, closed = None, None, []   # closed: [(연 커밋, 닫은 커밋)] 오래된 것부터
    for commit in reversed(mine):
        now = versions.at(commit)
        olds = [versions.at(p) for p in parents[commit]]
        olds = [o[1] for o in olds if o is not None]
        if not olds:
            continue
        before, cur = olds[0], (None if now is None else now[1])
        if len(parents[commit]) >= 2:
            fine = cur is not None and all(_kept(o, cur) for o in olds)
        else:
            fine = cur is not None and _appended(before, cur)
        if anchor is not None:
            if cur is not None and _closes(anchor, before, cur):
                closed.append((opened, commit))
                anchor = opened = None
            continue
        if fine:
            continue
        if cur is not None and len(parents[commit]) < 2 and _dropped_own(before, cur, start, tip):
            closed.append((commit, commit))
            continue
        anchor, opened = before, commit
    if anchor is not None:
        out.problems.append(RECORD_CHANGED % path)
    elif closed:
        out.notes.append(RECORD_REVERTED % (path, _short(closed[0][0]), _short(closed[-1][1])))


def _own_intent(git, tip: str, team, job: str, base: str, rows: list, out: Guard):
    path = team.intent(job)
    parents = {commit: ps for commit, _names, ps in rows}
    mine = [commit for commit, names, ps in rows if len(ps) >= 2 or path in names]   # 새 것부터
    versions = _Versions(git, path)
    start = base
    if git.blob(base, path) is None:
        if not git.absent(base, path):
            out.unknown.append(UNREAD % ("기준 판 %s 의 %s" % (_short(base), path)))
            return
        creator = next((c for c, names, ps in reversed(rows) if path in names and len(ps) < 2
                        and (not ps or git.absent(ps[0], path))), None)
        if creator is None:
            if git.absent(tip, path):
                return
            out.unknown.append(UNREAD % ("%s 를 처음 더한 커밋" % path))
            return
        start, mine = creator, mine[:mine.index(creator)]
    text = git.blob(tip, path)
    if text is None:
        if git.absent(tip, path):
            out.problems.append(INTENT_BROKEN % (path, "끝 판에 없다", "그 변경을 되돌리는 커밋을 더한다"))
        else:
            out.unknown.append(UNREAD % ("끝 판의 %s" % path))
        return
    try:
        now = _split(text)
    except ValueError as exc:
        out.problems.append(INTENT_BROKEN % (path, "끝 판 — %s" % exc, "그 변경을 되돌리는 커밋을 더한다"))
        return
    versions.cache[tip] = now
    was = versions.at(start)
    if was is None:
        out.unknown.append(INTENT_BROKEN % (path, "기준 판 %s" % _short(start), "기준을 읽지 못했다"))
        return
    _record_problem(versions, path, mine, parents, was[1], now[1], out)
    own = {commit for commit, _names, _ps in rows} - {start}
    for name in FIELDS:
        if now[0][name] == was[0][name]:
            hits = [c for c in mine if versions.changed(c, name, parents[c])]
            if hits:
                out.notes.append(FIELD_REVERTED % (path, name, _short(hits[-1]), _short(hits[0])))
            continue
        hand, made, lost = versions.producers(tip, name, own, parents)
        order = {c: i for i, c in enumerate(mine)}
        made.sort(key=order.get)
        loose = [c for c in made if not versions.decided(c, parents[c], now[1])]
        if hand:
            out.problems.append(MERGE_INTENT % (path, name, _short(sorted(hand, key=order.get)[0])))
        elif loose:
            out.problems.append(FIELD_CHANGED % (path, name, _short(loose[0])))
        elif made and not lost:
            out.notes.append(FIELD_DECIDED % (path, name, " · ".join(_short(c) for c in made)))
        else:
            out.unknown.append(NO_CHANGER % (path, name))


def guard(git, main: str, tip: str, team, job: str) -> Guard:
    """과제 브랜치 끝 tip 이 지킬 파일 셋을 고쳤는지 본다. git 실패는 unknown 으로 옮긴다."""
    failed_before = len(git.failures)
    out = Guard([], [], [])
    base = git.merge_base(tip, main)
    if base is None:
        out.unknown.append(NO_BASE)
    else:
        rows = _commits(git, main, tip)
        if rows is None:
            out.unknown.append(UNREAD % ("%s..%s 의 커밋" % (_short(main), _short(tip))))
        else:
            _protected(git, main, tip, team, job, base, rows, out)
            _own_intent(git, tip, team, job, base, rows, out)
    out.unknown.extend(why for why in git.failures[failed_before:] if why not in out.unknown)
    return out
