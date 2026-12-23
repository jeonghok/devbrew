#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""job_guard.py — 결과 대조의 지킬 파일 셋: 과제 브랜치가 담당자가 고치면 안 되는 파일을 고쳤는지 본다.

지키는 것은 그 과제가 속한 팀의 규칙 파일 · 공통 규칙 파일 사본과 레포 안의 그 틀(`<플러그인 이름>/<틀 폴더>/<공통
규칙 파일 이름>` 꼴) · 같은 팀의 다른 과제 폴더 · 자기 과제 파일(INTENT.md)의 결정 기록 밖 칸(머리 · 목표 · 지시 원문 ·
하지 않을 것)과 결정 기록이다. 결정 기록을 받을지는 끝 판으로 정한다 — 갈라진 자리의 기록(기본 브랜치가 스스로 고친 줄
앞까지)이 맨 앞에 그대로 있고, 기본 브랜치 쪽 판의 줄이 글자 그대로 서로의 차례대로 있어야 한다. 그 밖의 남은 변경은 과제
브랜치가 기본 브랜치와 마지막으로 합친 자리(merge-base)의 판과 끝 판을 견준다 — 기본 브랜치를 합쳐 들어온 변경은 세지 않는다.
지킬 파일을 건드린 커밋 · merge 안 손 고침 · 남은 변경은 받음 뒤 변경과 같은 `roadmap_status.Git` 의 함수(`touched` ·
`diff_names`)로 세고, 자기 커밋과 그 경로는 `log` · `show` 로 읽는다. 다른 팀 폴더는 보지 않는다. 읽기만 한다 — 받은 `git` 객체만 쓴다.
"""
from __future__ import annotations

import functools
import itertools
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
FIELD_REWROTE = ("과제 파일 %s 의 %s 칸을 커밋 %s 가 고치면서 결정 기록의 앞 줄도 바꾸거나 지웠거나 그 앞에 줄을 끼웠다 — 칸을 고친 커밋은 앞 줄을 그대로 두고 "
                 "끝에 `결정` 줄을 덧붙여야 받는다. 그 칸을 기준 판의 글로 되돌리는 커밋을 더하고, 재분해 뒤 손 고침이면 이어서 칸을 다시 고치며 결정 기록 끝에 "
                 "`- 결정 · <날짜> · 「…」` 줄을 덧붙이는 커밋을 더한다")
FIELD_UNBACKED = ("과제 파일 %s 의 %s 칸을 커밋 %s 가 고치며 덧붙인 `결정` 줄 「%s」 이 끝 판에 글자 그대로 없다 — 재분해 뒤 손 고침이면 그 줄을 "
                  "글자 그대로 되살리는 커밋을 더하고, 아니면 그 칸을 기준 판의 글로 되돌리는 커밋을 더한다")
FIELD_UNPAIRED = ("과제 파일 %s 의 %s 칸을 커밋 %s 의 앞 판과 견주지 못했다(앞 판에 과제 파일이 없거나 그 판을 읽지 못했거나 정하지 못했다) — 그 커밋이 `결정` 줄을 "
                  "덧붙였는지 알 수 없어 받지 않는다. 그 칸을 기준 판의 글로 되돌리는 커밋을 더한다")
RECORD_FORK = ("과제 파일 %s 의 결정 기록에서 %s 의 %d번째 줄 「%s」 이 끝 판의 같은 자리에 없다 — 그 판의 기록은 기본 브랜치가 스스로 고친 줄 앞까지 끝 판 맨 앞에 "
               "글자 그대로 있어야 한다. 그 줄을 바꾸거나 지웠거나 그 앞에 줄을 끼웠으면 그 변경을 되돌리는 커밋을 더한다")
RECORD_MAIN = ("과제 파일 %s 의 결정 기록에서 기본 브랜치 쪽 판(커밋 %s)의 줄 「%s」 이 끝 판에 그 차례로 없다 — 기본 브랜치 쪽 판의 줄은 "
               "끝 판에 글자 그대로, 서로의 차례대로 있어야 한다. 그 줄을 바꾸거나 지웠거나 차례를 바꿨으면 그 변경을 되돌리는 커밋을 더한다")
RECORD_BETWEEN = ("과제 파일 %s 의 결정 기록에서 %s 의 %d번째 줄 「%s」 앞에 과제 브랜치에 들어와 있는 기본 브랜치 쪽 판의 줄로 맞춰지지 않는 줄이 있다 — "
                  "끝 판 결정 기록의 %d번째 줄 「%s」 이다. 그 줄을 갈라진 자리의 기록 뒤로 옮기거나 그 변경을 되돌리는 커밋을 더한다")
AT_FORK = "과제 브랜치가 갈라진 자리(커밋 %s)"
AT_CREATOR = "과제 파일을 처음 더한 커밋 %s"
NO_PARENT = "과제 브랜치가 갈라진 자리 — 이 레포에서 커밋 %s 에 부모가 없어 정하지 못했다"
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
        rc, out, err = git.run_err("ls-tree", "--full-tree", "-r", "--name-only", "-z", rev)   # 부르는 작업 폴더와 무관하게 레포 뿌리 기준 경로
        if rc != 0:
            git.fail("ls-tree", rc, err)
            return None
        found.update(p for p in out.split("\0") if p == tail or p.endswith("/" + tail))
    return sorted(found)


def _commits(git, main: str, tip: str) -> Optional[list]:
    """[(커밋, 바꾼 경로 집합, 부모들), …] 새 것부터 위상 차례(자식이 늘 부모 앞 — 커밋 시각에 기대지 않는다) — `main..tip`
    의 자기 커밋 전부. 커밋 목록은 경로 없이 받고(경로 한정 log 는 한쪽 부모와 같은 merge 너머의 커밋을 숨긴다) merge 가 아닌
    커밋의 경로는 커밋마다 따로 읽는다 — 경로 글자가 커밋 경계로 읽히지 않는다. merge 의 경로 집합은 비어 있다. git 출력은
    믿지 않는다 — 서명 줄이 섞이지 않게 하고(--no-show-signature), 낱말이 모두 커밋 번호 꼴인 줄만 읽는다. 못 읽으면(그
    밖의 줄이 있어도) None(git 실패는 failures 에 남는다)."""
    rc, out, err = git.run_err("log", "--topo-order", "--no-show-signature", "--format=%H %P", "%s..%s" % (main, tip))
    if rc != 0:
        git.fail("log", rc, err)
        return None
    rows = []
    for line in out.splitlines():
        words = line.split()
        if not words:
            continue
        if not all(team_check.COMMIT_RE.fullmatch(w) for w in words):
            return None
        names = set()
        if len(words) < 3:
            rc, got, err = git.run_err("show", "--no-show-signature", "--no-renames", "--format=", "--name-only", "-z", words[0])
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
    """(칸 이름 → 글, 결정 기록 줄들). 결정 기록 줄은 `- ` 줄만이 아니라 칸 본문의 모든 줄이다 — 빈 줄 · 맨 글도
    한 줄로 센다. 가르지 못하면 ValueError(FormatError)."""
    sections = team_files.intent_sections(text)
    lines = text.split("\n")
    goal = lines.index("## " + FIELDS[1], lines.index("---", 1) + 1)   # 머리 = 첫 목표 칸 머리 앞 전부(머리말 뒤 글도 든다)
    values = {HEAD_FIELD: "\n".join(lines[:goal])}
    for name in FIELDS[1:]:
        values[name] = sections[name]
    record = sections[team_files.SECTIONS[3]]
    return values, (record.split("\n") if record else [])


def _record(lines: list) -> bytes:
    """결정 기록 줄들의 바이트 — 줄마다 줄바꿈으로 끝난다(앞 줄 끝에 글자를 붙인 것도 덧붙이기가 아니다)."""
    return "".join(line + "\n" for line in lines).encode("utf-8")


def _appended(old: list, new: list) -> bool:
    return team_check.appended_only(_record(old), _record(new))


def _decisions(lines: list) -> list:
    """결정 기록 줄 가운데 받을 수 있는 `- 결정 · ` 줄."""
    return [line for line in lines if line.startswith(DECISION_HEAD) and team_files.decision_problem(line) is None]


class _Versions:
    """판마다 과제 파일을 한 번 읽어 가른다 — 없거나 가르지 못하면 None."""

    NEVER = object()   # carried 의 갈래가 자기 커밋 밖이나 부모 없는 커밋까지 과제 파일 없이 나갔다 — 있던 적 없는 갈래

    def __init__(self, git, path: str):
        self.git, self.path, self.cache = git, path, {}
        self.gone, self.kept = {}, {}   # 판마다 한 번 — 과제 파일이 없다고 확인됐나 · 이어받은 판(carried)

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

    def lacks(self, rev: str) -> bool:
        """그 판에 과제 파일이 없다고 확인됐나 — 읽지 못한 것은 없는 것이 아니다."""
        if rev not in self.gone:
            self.gone[rev] = self.at(rev) is None and self.git.absent(rev, self.path)
        return self.gone[rev]

    def carried(self, rev: str, parents: dict):
        """그 커밋의 판 — 과제 파일이 없는 자기 커밋이면 지우기 직전 판(§8.2), 정하지 못하면 None. merge 는 파일이 없는
        부모들로만 거슬러 가고, 파일이 있던 적 없는 갈래를 뺀 나머지가 모두 같은 판에 닿을 때만 그 판이다 — merge 자신이
        지운 것과 읽지 못한 갈래는 정하지 못한 것이다."""
        stack = [rev]
        while stack:   # 재귀를 쓰지 않는다 — 지움과 되살림 사이의 이력이 길 수 있다
            commit = stack[-1]
            ps, back = parents.get(commit, []), []   # 자기 커밋 밖은 부모를 보지 않는다
            if commit not in self.kept and ps and self.lacks(commit):
                back = ps if len(ps) == 1 else [p for p in ps if self.lacks(p)]
            todo = [p for p in back if p not in self.kept]
            if todo:
                stack.extend(todo)
                continue
            if commit not in self.kept:
                found = [self.kept[p] for p in back if self.kept[p] is not self.NEVER]
                if found:
                    self.kept[commit] = found[0] if all(v == found[0] for v in found) else None
                elif len(back) == len(ps) and self.lacks(commit):   # 부모가 없거나, 부모가 모두 파일이 있던 적 없는 갈래다
                    self.kept[commit] = self.NEVER
                else:   # 파일이 있는 커밋 · 읽지 못한 판 · merge 자신이 지움
                    self.kept[commit] = self.at(commit)
            stack.pop()
        got = self.kept[rev]
        return None if got is self.NEVER else got

    def fieldc(self, rev: str, name: str, parents: dict):
        got = self.carried(rev, parents)
        return None if got is None else got[0][name]

    def changed(self, commit: str, name: str, parents: list) -> bool:
        """그 커밋이 그 칸을 고쳤나 — merge 는 부모 어느 쪽과도 다를 때만 고친 것이다."""
        now = self.field(commit, name)
        return not parents or all(now != self.field(p, name) for p in parents)

    def undecided(self, commit: str, parents: list, tip_record: list, pmap: dict) -> Optional[tuple]:
        """그 커밋이 결정 기록 끝에 받을 수 있는 `- 결정 · ` 줄을 덧붙였고 그 줄이 끝 판에도 있으면 None, 아니면 어긋난 까닭 —
        (문구 틀, 경로 · 칸 · 커밋 뒤에 넣을 인자들). 가르지 못하는 까닭은 하나로 말하지 않는다."""
        before, now = (self.carried(parents[0], pmap) if parents else None), self.at(commit)
        if before is None or now is None:
            return (FIELD_CHANGED if now is not None and not _decisions(now[1]) else FIELD_UNPAIRED), ()
        if not _appended(before[1], now[1]):   # 새로 생긴 `결정` 줄이 있으면 덧붙인 것인지 앞 줄을 고쳐 쓴 것인지 가르지 않는다
            return (FIELD_REWROTE if Counter(_decisions(now[1])) - Counter(before[1]) else FIELD_CHANGED), ()
        added = _decisions(now[1][len(before[1]):])
        if any(line in tip_record for line in added):
            return None
        return (FIELD_UNBACKED, (added[0],)) if added else (FIELD_CHANGED, ())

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
            value, ps = self.fieldc(commit, name, parents), parents[commit]
            same = [p for p in ps if self.fieldc(p, name, parents) == value]
            if len(ps) >= 2 and not same:
                hand.append(commit)
            elif same:
                stack.extend(same)
            else:
                made.append(commit)
        return hand, made, lost


def _common(old: list, new: list) -> list:
    """best[i][j] — old[i:] 와 new[j:] 의 가장 긴 공통 부분 차례의 길이."""
    return _table(tuple(old), tuple(new))


@functools.lru_cache(maxsize=64)
def _table(old: tuple, new: tuple) -> list:
    best = [[0] * (len(new) + 1) for _ in range(len(old) + 1)]
    for i in range(len(old) - 1, -1, -1):
        for j in range(len(new) - 1, -1, -1):
            best[i][j] = best[i + 1][j + 1] + 1 if old[i] == new[j] else max(best[i + 1][j], best[i][j + 1])
    return best


def _missing(old: list, new: list) -> tuple:
    """(new 에 남지 않았을 수 있는 old 의 자리, 글자마다 많으면 몇 줄이 남지 않았나, 남지 않은 줄 수, 서로 맞춰질 수 있는 자리의
    짝을 내는 함수) — 가장 길게 맞추는 길이 여럿이면 그 모두를 본다."""
    after = _common(old, new)
    most = after[0][0]
    before = [row[::-1] for row in _common(old[::-1], new[::-1])[::-1]]   # before[i][j] — old[:i] 와 new[:j]
    lost = {i for i in range(len(old)) if any(b + a == most for b, a in zip(before[i], after[i + 1]))} if most < len(old) else set()
    counts = Counter(old[i] for i in lost)
    for line in [line for line, n in counts.items() if n > 1]:
        counts[line] = old.count(line) - _fewest(old, new, line)
    return lost, counts, len(old) - most, lambda: {(i, j) for i, line in enumerate(old) for j, other in enumerate(new)
                                                   if line == other and before[i][j] + 1 + after[i + 1][j + 1] == most}


def _fewest(old: list, new: list, line: str) -> int:
    """가장 길게 맞추는 길 가운데 글자가 line 인 줄을 가장 적게 쓰는 길에서 그 줄의 수."""
    row = [(0, 0)] * (len(new) + 1)   # (맞춘 줄 수, 그 가운데 line 이 아닌 것) — 큰 것이 앞선다
    for mine in reversed(old):
        last, row = row, [(0, 0)] * (len(new) + 1)
        for j in range(len(new) - 1, -1, -1):
            row[j] = max(last[j], row[j + 1])
            if mine == new[j]:
                row[j] = max(row[j], (last[j + 1][0] + 1, last[j + 1][1] + (mine != line)))
    return row[0][0] - row[0][1]


def _kept(old: list, new: list) -> dict:
    """old 의 줄 가운데 new 에 남은 것 — {old 의 자리: new 의 자리}. 가장 길게 맞추는 길 가운데 앞에서부터 맞추는 하나다."""
    best = _common(old, new)
    out, i, j = {}, 0, 0
    while i < len(old) and j < len(new):
        if old[i] == new[j]:
            out[i] = j
            i, j = i + 1, j + 1
        elif best[i][j + 1] > best[i + 1][j]:
            j += 1
        else:
            i += 1
    return out


def _same_head(old: list, new: list) -> int:
    """old 의 맨 앞에서 new 와 같은 자리에 같은 글자로 있는 줄 수."""
    return next((i for i, line in enumerate(old) if i >= len(new) or new[i] != line), len(old))


def _latest(record: list, loose: set, tip: list) -> list:
    """record 의 자리마다, 거기서부터의 줄(loose 에 든 자리는 빼고)이 tip 에 차례대로 다 있으려면 늦어도 tip 의 어느 자리부터
    보아야 하나 — 처음부터 보아도 다 있지 않으면 -1."""
    out = [len(tip)]
    for i in range(len(record) - 1, -1, -1):
        out.append(out[-1] if i in loose else next((n for n in range(out[-1] - 1, -1, -1) if tip[n] == record[i]), -1))
    return out[::-1]


def _stuck(mains: list, twins: dict, fork: int, upto: int, tip: list, free: int = 0) -> Optional[tuple]:
    """갈라진 자리의 줄(판 fork 의 앞 upto 줄)을 다 지날 때까지 tip 의 줄마다 아직 쓰지 않은 기본 브랜치 쪽 판의 줄이 하나는
    맞춰지나 — 맞추는 길이 하나라도 있으면 None, 없으면 막힌 자리(tip 의 자리, 그때 기다리던 갈라진 자리의 줄). 같은 글자의
    줄이 여럿이면 어느 것인지 고르지 않고 길을 모두 본다. 판의 줄 가운데 건너뛸 수 있는 것은 끝 판에 없어도 되는 줄뿐이고,
    갈라진 자리의 줄이 그런 줄이면 그 앞까지만 갈라진 자리의 줄이다. free 를 주면 tip 의 앞 free 줄은 맞춰지지 않아도 되고,
    갈라진 자리의 줄을 그 안에서 다 지나야 한다. 부르는 쪽이 판마다의 줄이 tip 에 차례대로 있는 것을 먼저 본다."""
    latest = [_latest(rec, loose, tip) for _at, rec, loose, _spare in mains]
    states = {(0,) * len(mains)}   # 판마다 다음에 맞출 줄의 자리
    for n, line in enumerate(tip):
        if any(ptrs[fork] >= upto or ptrs[fork] in mains[fork][2] for ptrs in states):
            return None
        new = set()
        for ptrs in states if not free or n < free else ():
            ways = []
            for (_at, rec, loose, _spare), at in zip(mains, ptrs):
                ways.append([None])   # 이 판의 줄로는 쓰지 않는다
                while at < len(rec):
                    if rec[at] == line:
                        ways[-1].append(at)
                    if at not in loose:
                        break
                    at += 1
            for way in itertools.product(*ways):
                # 다른 판에도 함께 남은 줄을 그 판이 이미 지났으면 같은 줄을 두 번 쓰는 것이다
                if free or any(at is not None and all(ptrs[j] <= k for j, k in twins.get((i, at), ())) for i, at in enumerate(way)):
                    then = tuple(p if at is None else at + 1 for p, at in zip(ptrs, way))
                    if all(n < late[p] for late, p in zip(latest, then)):
                        new.add(then)
        if not new:
            return n, max(ptrs[fork] for ptrs in states)
        states = new
    return None


def _record_break(forks: list, mains: list, twins: dict, now: list, tip: list) -> Optional[tuple]:
    """끝 판의 결정 기록 tip 이 §8.1 을 어긴 자리 — (문구 틀, 인자들), 어긴 것이 없으면 None. forks 는 [(자리 이름, 그 판의
    기록, mains 가운데 그 자리의 후손인 판의 차례)], mains 는 과제 브랜치에 들어와 있는 기본 브랜치 쪽 판마다 (커밋, 기록, 끝 판에
    없어도 되는 줄일 수 있는 자리, (글자마다 없어도 되는 개수, 모두 합쳐 없어도 되는 개수)) — 서로 합친 이력에서는 둘 이상이다. twins 는 두 판에
    함께 남은 줄의 짝, now 는 견줄 기본 브랜치의 지금 기록이다."""
    lost = None
    for at, record, loose, (spare, most) in mains:
        rest, short = iter(tip), Counter(record) - Counter(tip)
        bad = next((i for i, line in enumerate(record) if (short[line] > spare[line] if i in loose else line not in rest)), None)
        if bad is None and sum(short.values()) > most:   # 글자마다는 없어도 되는 수 안이어도 함께 없을 수 있는 수를 넘었다
            away = Counter(record) - Counter(now)   # 기본 브랜치에도 없는 줄보다 아직 있는 줄을 먼저 댄다
            bad = min((i for i, line in enumerate(record) if short[line]), key=lambda i: short[record[i]] <= away[record[i]])
        if bad is not None:
            lost = lost or (RECORD_MAIN, (_short(at), record[bad]))
    for where, rec, kids in forks:
        # 기본 브랜치가 스스로 고친 줄부터는 기본 브랜치 쪽 판의 줄로 본다 — 어느 한 판이라도 달라지는 줄 앞까지만 이 자리에서 본다
        keep = min([len(rec)] + [_same_head(rec, m[1]) for m in mains])
        i = _same_head(rec[:keep], tip)
        stuck = None
        if len(mains) > 1 and kids and not lost:   # 다른 갈래의 판에 없을 뿐인 줄도 지킨다 — 그 사이에는 기본 브랜치의 줄만 온다
            upto, free = min(_same_head(rec, mains[k][1]) for k in kids), _same_head(tip, now)
            # 자리의 후손인 판이 여럿이면 어느 판으로 보아도 되는 길이 하나는 있나 — 판을 읽는 차례에 기대지 않는다
            tries = [_stuck(mains, twins, k, upto, tip) for k in kids]
            if None in tries or (free and any(not _stuck(mains, twins, k, upto, tip, free) for k in kids)):
                continue   # 기본 브랜치의 지금 기록과 글자까지 같은 머리 안에 끼운 줄은 묻지 않는다
            stuck = max(tries)
        if i < keep:
            return RECORD_FORK, (where, i + 1, rec[i])
        if stuck:
            n, i = stuck
            return RECORD_BETWEEN, (where, i + 1, rec[i], n + 1, tip[n])
    return lost


def _ancestors(commit: str, parents: dict) -> set:
    """자기 커밋(parents 의 열쇠) 가운데 commit 의 조상들 — commit 은 빼고, 자기 커밋 밖은 따라가지 않는다."""
    seen, stack = set(), list(parents.get(commit, []))
    while stack:
        c = stack.pop()
        if c in parents and c not in seen:
            seen.add(c)
            stack.extend(parents[c])
    return seen


def _own_record(git, main: str, tip: str, versions, rows: list, parents: dict, creator: Optional[str], start: list, out: Guard):
    """자기 과제 파일의 결정 기록을 §8.1 로 본다 — 갈라진 자리들 · 기본 브랜치 쪽 판들 · 끝 판을 견준다. creator(과제
    파일을 처음 더한 커밋)는 기본 브랜치 쪽 판 모두에 그 파일이 없을 때만 갈라진 자리를 대신한다(그 기록이 start). 어겼으면
    거절, 끝 판은 어기지 않았는데 어긴 커밋이 있었으면 알림, 견줄 판을 정하지 못하면 검사 불가다."""
    path = versions.path
    bases = git.merge_bases(tip, main)
    if bases is None:
        return   # 사유는 git.failures 에 있다 — guard 가 검사 불가로 옮긴다
    unread = next((b for b in bases if versions.at(b) is None and not git.absent(b, path)), None)
    if unread is not None:
        out.unknown.append(UNREAD % ("기본 브랜치 쪽 판 %s 의 %s" % (_short(unread), path)))
        return
    if any(versions.at(b) is not None for b in bases):
        creator = None   # 기본 브랜치 쪽 판 가운데 과제 파일이 있는 것이 있다 — 처음 더한 커밋을 기준으로 삼지 않는다
    rootless = [c for c, _names, ps in reversed(rows) if not ps]   # 고아 뿌리이거나 얕은 복제의 끝 — 여기서는 가르지 않는다
    if rootless:   # 잘린 커밋이 과제 파일을 처음 더한 커밋으로 보일 수 있어 creator 가 있어도 견줄 판을 정하지 못한다
        out.unknown.append(UNREAD % (NO_PARENT % " · ".join(_short(c) for c in rootless)))
        return
    fork_roots, forks = [], {}   # 부모가 모두 자기 커밋 밖인 자기 커밋 · 갈라진 자리 → 그 판의 기록(과제 파일이 없던 자리는 들지 않는다)
    if creator is None:
        fork_roots = [c for c, _names, ps in rows if all(p not in parents for p in ps)]
        for f in sorted({p for r in fork_roots for p in parents[r]}):
            got = versions.at(f)
            if got is not None:
                forks[f] = got[1]
            elif not git.absent(f, path):
                out.unknown.append(UNREAD % ("갈라진 자리 %s 의 %s" % (_short(f), path)))
                return

    @functools.lru_cache(maxsize=None)
    def met(a: str, b: str) -> Optional[list]:
        """두 판 a · b 의 공통 조상마다 그 판의 기록 — 과제 파일이 없던 판은 빈 기록이다. 읽지 못하면 None 이고 사유는
        out.unknown 이나 git.failures 에 있다."""
        ups = git.merge_bases(a, b)
        if ups is None:
            return None
        found = []
        for up in ups:
            got = versions.at(up)
            if got is None and not git.absent(up, path):
                out.unknown.append(UNREAD % ("기본 브랜치 쪽 판 %s 의 %s" % (_short(up), path)))
                return None
            found.append([] if got is None else got[1])
        return found

    @functools.lru_cache(maxsize=None)
    def sides(bases: tuple) -> Optional[tuple]:
        """_record_break 의 (mains, twins, now) — 끝 판에 없어도 되는 줄은 공통 조상에 있었는데 다른 판이 고치거나 지웠고 기본
        브랜치의 지금 기록에도 남지 않은 것이다. 같은 글자의 줄이 여럿이면 없어진 것이 어느 것인지 이력에서 하나로 정해지지 않아
        그럴 수 있는 자리를 모두 두고, 몇 개까지 없어도 되는지는 개수로 본다. 공통 조상이나 지금 판을 읽지 못하면
        None 이고 사유는 met 과 같은 자리에 있다."""
        read = [(b, versions.at(b)[1]) for b in bases if versions.at(b) is not None]
        if len(read) < 2:
            return [(b, rec, set(), (Counter(), 0)) for b, rec in read], {}, []
        latest = versions.at(main)
        if latest is None and not git.absent(main, path):
            out.unknown.append(UNREAD % ("기본 브랜치의 지금 판 %s 의 %s" % (_short(main), path)))
            return None
        now, mains, twins = [] if latest is None else latest[1], [], {}
        for i, (a, rec) in enumerate(read):
            gone, loose, most = Counter(), set(), 0
            for j, (b, other) in enumerate(read):
                ups = [] if i == j else met(a, b)
                if ups is None:
                    return None
                cut, some = Counter(), 0
                for was in ups:
                    lost, counts, n, _pairs = _missing(was, other)
                    if lost:
                        cut, some = cut | counts, max(some, n)
                        loose |= {p for k, p in _missing(was, rec)[3]() if k in lost}
                    here, there = _kept(was, rec), _kept(was, other)
                    for k in here.keys() & there.keys():
                        twins.setdefault((i, here[k]), []).append((j, there[k]))
                gone, most = gone + cut, most + some   # 판마다 지운 것이 서로 다른 줄일 수 있다
            lost, counts, n, _pairs = _missing(rec, now) if loose else (set(), Counter(), 0, None)
            loose &= lost
            mains.append((a, rec, loose, (gone & counts, min(most, n))))
        return mains, twins, now

    def against(commit: str, bases: list) -> Optional[tuple]:
        """그 커밋의 기록과 견줄 것 — _record_break 의 tip 앞 인자들. 읽지 못하면 None."""
        if creator is not None:
            return [(AT_CREATOR % _short(creator), start, [])], [], {}, []
        got = sides(tuple(bases))
        if got is None:
            return None
        up, at = _ancestors(commit, parents) | {commit}, []
        for f in sorted({p for r in fork_roots if r in up for p in parents[r]} & set(forks)):
            kids = []
            for i, (b, _rec, _loose, _spare) in enumerate(got[0]):
                ups = git.merge_bases(f, b) if len(got[0]) > 1 else []
                if ups is None:
                    return None
                if f in ups:
                    kids.append(i)
            at.append((AT_FORK % _short(f), forks[f], kids))
        return (at,) + got

    seen = against(tip, bases)
    if seen is None:
        return
    got = _record_break(*seen, versions.at(tip)[1])
    if got:
        out.problems.append(got[0] % ((path,) + got[1]))
        return
    bad, first, last = {}, None, None   # 본 커밋 → 어겼나 · 처음 어긴 커밋 · 어긴 부모를 두고 어기지 않은 마지막 커밋(오래된 것부터 본다)
    for c, names, ps in reversed(rows):
        if creator is not None and c != creator and not any(p in bad for p in ps):
            continue   # 처음 더한 커밋의 자손이 아니다 — 견줄 기록이 없던 갈래다
        was_bad = any(bad.get(p, False) for p in ps)
        if len(ps) < 2 and path not in names:
            bad[c] = was_bad   # 과제 파일을 건드리지 않은 커밋은 부모 그대로다
            continue
        bases = [] if creator is not None else git.merge_bases(c, main)
        seen = None if bases is None else against(c, bases)
        if seen is None:
            return
        got = versions.at(c)   # 과제 파일이 없거나 읽지 못한 판은 기록이 빈 것으로 센다
        bad[c] = _record_break(*seen, [] if got is None else got[1]) is not None
        if bad[c] and first is None:
            first = c
        elif was_bad and not bad[c]:
            last = c
    if first is not None:
        out.notes.append(RECORD_REVERTED % (path, _short(first), _short(last)))


def _own_intent(git, main: str, tip: str, team, job: str, base: str, rows: list, out: Guard):
    path = team.intent(job)
    parents = {commit: ps for commit, _names, ps in rows}
    mine = [commit for commit, names, ps in rows if len(ps) >= 2 or path in names]   # 새 것부터
    versions = _Versions(git, path)
    start, creator = base, None
    if git.blob(base, path) is None:
        if not git.absent(base, path):
            out.unknown.append(UNREAD % ("기준 판 %s 의 %s" % (_short(base), path)))
            return
        roots = [c for c, names, ps in reversed(rows) if path in names and len(ps) < 2
                 and (not ps or git.absent(ps[0], path))]   # 오래된 것부터(조상이 늘 앞)
        # 처음 더한 커밋은 나머지 모두의 조상인 하나다 — 뒤의 것은 지웠다가 다시 더한 커밋이고 처음 더한 판을 기준으로 견준다.
        # 서로 조상이 아닌 것이 있으면 기준을 고르지 않는다 — 검사받는 브랜치가 merge 부모 차례로 기준을 고를 수 있다
        creator = roots[0] if roots and all(roots[0] in _ancestors(r, parents) for r in roots[1:]) else None
        if creator is None:
            if not roots and git.absent(tip, path):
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
    _own_record(git, main, tip, versions, rows, parents, creator, was[1], out)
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
        why = {c: versions.undecided(c, parents[c], now[1], parents) for c in made}
        loose = [c for c in made if why[c] is not None]
        if hand:
            out.problems.append(MERGE_INTENT % (path, name, _short(sorted(hand, key=order.get)[0])))
        elif loose:
            say, more = why[loose[0]]
            out.problems.append(say % ((path, name, _short(loose[0])) + more))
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
            _own_intent(git, main, tip, team, job, base, rows, out)
    out.unknown.extend(why for why in git.failures[failed_before:] if why not in out.unknown)
    return out
