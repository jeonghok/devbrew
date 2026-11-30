#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""job_guard.py — 결과 대조의 지킬 파일 셋: 과제 브랜치가 담당자가 고치면 안 되는 파일을 고쳤는지 본다.

지키는 것은 그 과제가 속한 팀의 규칙 파일(`RULES.md`) · 공통 규칙 파일 사본(`HANDBOOK.md`)과 레포 안의 그 틀
(`<플러그인 이름>/templates/team/HANDBOOK.md` 꼴) · 같은 팀의 다른 과제 폴더 · 자기 과제 파일(INTENT.md)의 결정 기록
밖 칸(머리 · 목표 · 지시 원문 · 하지 않을 것)과 결정 기록 앞 줄이다. 남은 변경은 과제 브랜치가 기본 브랜치와 마지막으로
합친 자리(merge-base)의 판과 끝 판을 견준다 — 기본 브랜치를 합쳐 들어온 변경은 세지 않는다. 건드린 커밋 · merge 안 손
고침은 받음 뒤 변경과 같은 `roadmap_status.Git` 의 함수(`touched` · `changed_by` · `diff_names`)로 센다. 다른 팀 폴더는
보지 않는다. 읽기만 한다 — 받은 `git` 객체만 쓴다.
"""
from __future__ import annotations

import json
import re
import sys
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

NO_BASE = "기본 브랜치와 합친 자리(merge-base)를 읽지 못해 지킬 파일 셋을 세지 못했다"
UNREAD = "지킬 파일 셋을 세지 못했다 — 읽지 못한 것: %s"
INTENT_BROKEN = "과제 파일 %s 를 칸으로 가르지 못했다(%s) — %s"
NO_CHANGER = "과제 파일 %s 의 %s 칸을 바꾼 커밋을 찾지 못했다"
NOT_FOUND = "(찾지 못함)"
HEAD_FIELD = "머리"
FIELDS = (HEAD_FIELD,) + tuple(team_files.SECTIONS[:3])
DECISION_HEAD = "- %s · " % team_files.DECISION_KINDS[6]
_OID_RE = re.compile(r"[0-9a-f]{40}(?:[0-9a-f]{24})?")


class Guard(NamedTuple):
    problems: list   # 거절 사유(결과 대조의 extra 로 들어간다)
    unknown: list    # 검사 불가 사유
    notes: list      # 알림 글(「알림: 」 없이 — 부르는 쪽이 붙인다)


def template_tail() -> str:
    """공통 규칙 파일 틀의 꼬리 — `<플러그인 이름>/<틀 폴더>/HANDBOOK.md`. 이름은 플러그인 `plugin.json` 의 `name` 이다."""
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


def _is_merge(git, commit: str) -> bool:
    return git.commit(commit + "^2") is not None


def _commits(git, main: str, tip: str) -> Optional[list]:
    """[(커밋, 바꾼 경로 집합, merge 인가), …] 새 것부터 — `main..tip` 의 자기 커밋 전부. 경로로 거르지 않는다 — 경로 한정
    log 는 한쪽 부모와 같은 merge 너머의 커밋을 숨긴다. merge 는 경로 없이 나온다. 못 읽으면 None."""
    rc, out = git.changed_by("%s..%s" % (main, tip), [])
    if rc != 0:
        return None
    rows = []
    for line in out.splitlines():
        if _OID_RE.fullmatch(line):
            rows.append((line, set()))
        elif line and rows:
            rows[-1][1].add(line)
    return [(commit, names, not names and _is_merge(git, commit)) for commit, names in rows]


def _hand_merge(git, commit: str, path: str) -> Optional[bool]:
    """merge 커밋이 path 를 자동 merge 결과와 다르게 손으로 고쳤나. 못 읽으면 None."""
    got = git.touched(commit, [commit + "^1", commit + "^2"], [path])
    return None if got is None else path in got


def _touchers(git, rows: list, path: str, unknown: list) -> Optional[tuple]:
    """(path 를 건드린 자기 커밋들 — 오래된 것부터, merge 안 손 고침이 있나). merge 는 손 고침일 때만 든다. 못 읽으면 None."""
    commits, merged = [], False
    for commit, names, merge in rows:
        if path in names:
            commits.append(commit)
        elif merge:
            hand = _hand_merge(git, commit, path)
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
    values = {HEAD_FIELD: "\n".join(lines[:lines.index("---", 1) + 1])}
    for name in FIELDS[1:]:
        values[name] = sections[name]
    return values, team_files.decision_lines(text)


def _record(lines: list) -> bytes:
    """결정 기록 줄들의 바이트 — 줄마다 줄바꿈으로 끝난다(앞 줄 끝에 글자를 붙인 것도 덧붙이기가 아니다)."""
    return "".join(line + "\n" for line in lines).encode("utf-8")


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

    def changed(self, commit: str, name: str, merge: bool) -> bool:
        """그 커밋이 그 칸을 고쳤나 — merge 는 두 부모 어느 쪽과도 다를 때만 고친 것이다."""
        now = self.field(commit, name)
        if merge:
            return now != self.field(commit + "^1", name) and now != self.field(commit + "^2", name)
        return now != self.field(commit + "^1", name)

    def decided(self, commit: str) -> bool:
        """그 커밋이 결정 기록 끝에 받을 수 있는 `- 결정 · ` 줄을 덧붙였나."""
        before, now = self.at(commit + "^1"), self.at(commit)
        if before is None or now is None or not team_check.appended_only(_record(before[1]), _record(now[1])):
            return False
        return any(line.startswith(DECISION_HEAD) and team_files.decision_problem(line) is None
                   for line in now[1][len(before[1]):])


def _own_intent(git, tip: str, team, job: str, base: str, rows: list, out: Guard):
    path = team.intent(job)
    mine = [(commit, merge) for commit, names, merge in rows if merge or path in names]   # 새 것부터
    versions = _Versions(git, path)
    start = base
    if git.blob(base, path) is None:
        if not git.absent(base, path):
            out.unknown.append(UNREAD % ("기준 판 %s 의 %s" % (_short(base), path)))
            return
        creator = next((c for c, names, _merge in reversed(rows) if path in names and git.absent(c + "^1", path)), None)
        if creator is None:
            if git.absent(tip, path):
                return
            out.unknown.append(UNREAD % ("%s 를 처음 더한 커밋" % path))
            return
        start, mine = creator, mine[:mine.index((creator, False))]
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
    was = versions.at(start)
    if was is None:
        out.unknown.append(INTENT_BROKEN % (path, "기준 판 %s" % _short(start), "기준을 읽지 못했다"))
        return
    if not team_check.appended_only(_record(was[1]), _record(now[1])):
        out.problems.append(RECORD_CHANGED % path)
    for name in FIELDS:
        if now[0][name] == was[0][name]:
            hits = [c for c, merge in mine if versions.changed(c, name, merge)]
            if hits:
                out.notes.append(FIELD_REVERTED % (path, name, _short(hits[-1]), _short(hits[0])))
            continue
        for commit, merge in mine:
            if not versions.changed(commit, name, merge):
                continue
            if merge:
                out.problems.append(MERGE_INTENT % (path, name, _short(commit)))
            elif versions.decided(commit):
                out.notes.append(FIELD_DECIDED % (path, name, _short(commit)))
            else:
                out.problems.append(FIELD_CHANGED % (path, name, _short(commit)))
            break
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
