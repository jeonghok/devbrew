#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""job_guard.py — 결과 대조의 지킬 파일 셋: 과제 브랜치가 담당자가 고치면 안 되는 파일을 고쳤는지 본다.

지키는 것은 그 과제가 속한 팀의 규칙 파일 · 공통 규칙 파일 사본과 레포 안의 그 틀(`<플러그인 이름>/<틀 폴더>/<공통
규칙 파일 이름>` 꼴) · 같은 팀의 다른 과제 폴더 · 자기 과제 파일(INTENT.md)의 결정 기록
밖 칸(머리 · 목표 · 지시 원문 · 하지 않을 것)과 결정 기록 앞 줄이다. 남은 변경은 과제 브랜치가 기본 브랜치와 마지막으로
합친 자리(merge-base)의 판과 끝 판을 견준다 — 기본 브랜치를 합쳐 들어온 변경은 세지 않는다. 지킬 파일을 건드린 커밋 ·
merge 안 손 고침 · 남은 변경은 받음 뒤 변경과 같은 `roadmap_status.Git` 의 함수(`touched` · `diff_names`)로 세고, 자기 커밋과
그 경로는 `log` · `show` 로 읽는다. 다른 팀 폴더는 보지 않는다. 읽기만 한다 — 받은 `git` 객체만 쓴다.
"""
from __future__ import annotations

import json
import sys
from collections import Counter
from difflib import SequenceMatcher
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
RECORD_FORK = ("과제 파일 %s 의 결정 기록에서 %s 의 %d번째 줄 「%s」 이 끝 판의 같은 자리에 없다 — 그 판의 기록은 끝 판 맨 앞에 "
               "글자 그대로 있어야 한다. 그 줄을 바꾸거나 지웠거나 그 앞에 줄을 끼웠으면 그 변경을 되돌리는 커밋을 더한다")
RECORD_MAIN = ("과제 파일 %s 의 결정 기록에서 기본 브랜치 쪽 판(커밋 %s)의 줄 「%s」 이 끝 판에 그 차례로 없다 — 기본 브랜치 쪽 판의 줄은 "
               "끝 판에 글자 그대로, 서로의 차례대로 있어야 한다. 그 줄을 바꾸거나 지웠거나 차례를 바꿨으면 그 변경을 되돌리는 커밋을 더한다")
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
    """(칸 이름 → 글, 결정 기록 줄들). 결정 기록 줄은 `- ` 줄만이 아니라 칸 본문의 모든 줄이다 — 앞 줄 사이에 끼운 맨 글도
    앞 줄 고침으로 센다. 가르지 못하면 ValueError(FormatError)."""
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


def _kept(old: list, new: list) -> bool:
    """old 의 줄이 모두 같은 차례로 new 에 있다(사이에 다른 줄이 끼어도 된다)."""
    rest = iter(new)
    return all(line in rest for line in old)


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


def _record_break(forks: list, mains: list, tip: list) -> Optional[tuple]:
    """끝 판의 결정 기록 tip 이 §8.1 을 어긴 자리 — (문구 틀, 인자들), 어긴 것이 없으면 None.
    forks 는 [(자리 이름, 그 판의 기록)], mains 는 과제 브랜치에 들어와 있는 기본 브랜치 쪽 판마다 (커밋, 그 판에서 끝
    판에 있어야 하는 줄) — 서로 합친 이력에서는 둘 이상이다."""
    for where, rec in forks:
        # 기본 브랜치가 스스로 고친 줄부터는 기본 브랜치 쪽 판의 줄로 본다 — 어느 한 판이라도 달라지는 줄 앞까지만 자리의 줄이다
        keep = next((i for i, line in enumerate(rec) if any(i >= len(m) or m[i] != line for _at, m in mains)), len(rec))
        for i, line in enumerate(rec[:keep]):
            if i >= len(tip) or tip[i] != line:
                return RECORD_FORK, (where, i + 1, line)
    for at, record in mains:
        rest = iter(tip)
        for line in record:
            if line not in rest:
                return RECORD_MAIN, (_short(at), line)
    return None


def _dropped_own(before: list, now: list, start: list, tip: list) -> Optional[Counter]:
    """커밋이 줄을 지우기만 했고(before 에서 now) 지운 줄이 모두 기준에 없던 자기 줄이면 지운 줄들(Counter), 아니면 None —
    덧붙였다 지운 것이다. 정당한 기록에서는 그 안에 있는 만큼만 빠진다(`_without`).
    `- ` 줄은 글자가 정체다 — 기준에 없고 끝에도 없어야 한다(끝에 다시 있으면 지운 줄을 다른 자리에 다시 덧붙인 것이다).
    빈 줄 · 맨 글은 정체가 없는 구분 글이라 같은 글자가 기준 · 끝 판에 있어도 된다 — 지운 수가 부모 판의 수에서 기준 판의
    수를 뺀 것(자기가 덧붙인 수)을 넘지 않으면 된다."""
    if not _kept(now, before):
        return None
    gone, have, base = Counter(before) - Counter(now), Counter(before), Counter(start)
    if all((line not in start and line not in tip) if line.startswith("- ") else k <= have[line] - base[line]
           for line, k in gone.items()):
        return gone
    return None


def _without(lines: list, gone: Counter) -> list:
    """lines 에서 gone 의 줄을 그 수만큼 뒤에서부터 뺀 것."""
    left, kept = Counter(gone), []
    for line in reversed(lines):
        if left[line] > 0:
            left[line] -= 1
        else:
            kept.append(line)
    return kept[::-1]


def _embed(old: list, new: list) -> list:
    """old 의 줄마다 new 안의 자리 — 앞에서부터 차례대로 맞추고, 맞출 자리가 없는 줄은 None."""
    pos, at = [], 0
    for line in old:
        k = next((i for i in range(at, len(new)) if new[i] == line), None)
        pos.append(k)
        if k is not None:
            at = k + 1
    return pos


def _legit_merge(now: list, sides: list) -> list:
    """merge 의 정당한 기록. sides 는 정당한 기록이 있는 부모마다 (그 판의 결정 기록 — 없거나 깨졌으면 None, 그 부모의 L).
    1) 부모마다 그 판이 L 과 다른 줄(위반이 들인 줄) 가운데 merge 판에 놓인 것을 빼고 그 자리에 대신 L 줄을 둔다 — 위반이
       지운 L 줄은 그 앞 줄이 놓인 자리 뒤에 둔다. 자리는 merge 판의 자리라 부모 차례에 기대지 않는다. merge 판에 이미 남은
       줄 · 이미 둔 줄은 다시 두지 않는다(여러 부모가 같은 줄을 두면 한 번). 어느 부모의 L 에도 없는 줄(merge 가 새로 쓴 줄 ·
       정당한 기록이 없는 부모에게서 온 줄)도 뺀다 — 기본 브랜치에서 들어온 줄은 그 부모의 L 에 있다.
    2) 부모마다 그 L 이 같은 차례로 들어 있게 아직 빠진 줄을 채운다 — 다음 L 줄이 놓인 자리 앞, 없으면 끝. 이미 든 줄은 다시
       넣지 않는다(두 부모가 함께 가진 조상 줄은 한 번). 판이 없거나 깨진 부모의 L 은 여기서만 채운다.
    정당한 기록이 없는 부모는 줄을 내지 않는다."""
    instead, after = {}, {}   # instead: merge 판의 자리 → 그 줄 대신 둘 L 줄들 · after: 자리(-1 = 맨 앞) → 그 뒤에 둘 L 줄들
    for record, legit in sides:
        if record is None:
            continue
        pos = _embed(record, now)
        for tag, i1, i2, j1, j2 in SequenceMatcher(None, record, legit, autojunk=False).get_opcodes():
            if tag == "equal":
                continue
            here = [p for p in pos[i1:i2] if p is not None]
            for p in here:
                instead.setdefault(p, [])
            if here:
                instead[here[0]].extend(legit[j1:j2])
            else:
                after.setdefault(max([p for p in pos[:i1] if p is not None], default=-1), []).extend(legit[j1:j2])
    known = {line for _record, legit in sides for line in legit}
    left = [line if k not in instead and line in known else None for k, line in enumerate(now)]
    placed = set(line for line in left if line is not None)
    out = []

    def put(lines: list):
        for line in lines:
            if line not in placed:
                placed.add(line)
                out.append(line)

    put(after.get(-1, []))
    for k, line in enumerate(left):
        put(instead.get(k, []))
        if line is not None:
            out.append(line)
        put(after.get(k, []))
    for _record, legit in sides:
        out = _fill(out, legit)
    return out


def _fill(lines: list, legit: list) -> list:
    """legit 이 같은 차례로 lines 에 들게 빠진 줄을 채운 것 — 빠진 줄은 legit 의 다음 줄이 놓인 자리 앞, 없으면 끝에."""
    out, at = list(lines), 0
    for j, line in enumerate(legit):
        k = next((i for i in range(at, len(out)) if out[i] == line), None)
        if k is None:
            rest = legit[j + 1:]
            k = next((i for i in range(at, len(out)) if out[i] in rest), len(out))
            out = out[:k] + [line] + out[k:]
        at = k + 1
    return out


def _record_problem(versions, path: str, rows: list, creator: Optional[str], start: list, tip: list,
                    out: Guard):
    """결정 기록을 정당한 기록 L 로 본다 — 커밋마다 부모의 L 에서 센다(조상 관계로 · rows 는 위상 차례). 자기 커밋이 아닌
    판(기준 쪽)과 과제 파일을 처음 더한 커밋(creator)의 L 은 그 판의 결정 기록이다. 그 밖에 결정 기록이 없던 줄기에서 생긴
    기록의 L 은 비어 있고 위반이다. merge 아닌 커밋은: 판이 부모의 L 과 같으면 L 그대로
    (되돌림) · 덧붙이기만이면 덧붙인 줄을 L 에 잇는다 · 덧붙였던 자기 줄을 지우기만 했으면 그 줄을 L 에서 뺀다 · 그 밖은
    위반이고 L 을 바꾸지 않는다(부모 판이 없거나 깨졌어도). merge 는 부모들의 L 을 merge 의 판 위에 잇고(`_legit_merge`), 부모
    줄을 버렸으면 위반이다.
    끝 판 == 끝의 L 이면 받고(덧붙이기만이 아닌 커밋이 있었으면 알린다), 다르면 거절."""
    if not _appended(start, tip):
        out.problems.append(RECORD_CHANGED % path)
        return
    own = {commit for commit, _names, _ps in rows}
    legit, bad = {}, []   # legit: 커밋 → L(None = 그 줄기에 과제 파일이 없다) · bad: 덧붙이기만이 아닌 커밋, 오래된 것부터

    def record(rev: str):
        got = versions.at(rev)
        return None if got is None else got[1]

    for commit, names, ps in reversed(rows):
        if any(p in own and p not in legit for p in ps):
            out.unknown.append(UNREAD % ("%s 의 부모 차례" % _short(commit)))
            return
        lps = [legit[p] if p in own else record(p) for p in ps]
        if len(ps) < 2 and ps and path not in names:
            versions.cache[commit] = versions.at(ps[0])   # 과제 파일을 건드리지 않은 커밋 — 판은 부모 그대로
            legit[commit] = lps[0]
            continue
        cur = record(commit)
        known = [(p, lp) for p, lp in zip(ps, lps) if lp is not None]
        if not known:   # 부모 줄기에 결정 기록이 없다 — 과제 파일을 처음 더한 커밋만 그 판이 L 이고, 그 밖에 생긴 기록은 정당하지 않다
            fresh = cur is None or commit == creator
            legit[commit] = cur if fresh else []
            if not fresh:
                bad.append(commit)
            continue
        if len(ps) >= 2:
            sides = [(record(p), lp) for p, lp in known]
            if cur is None:
                legit[commit] = sides[0][1]
                bad.append(commit)
                continue
            legit[commit] = _legit_merge(cur, sides)
            anyone = {line for _r, lg in sides for line in lg}
            if not all(_kept(r, cur) for r, _l in sides if r is not None) or any(line not in anyone for line in cur):
                bad.append(commit)
            continue
        before, was = record(ps[0]), lps[0]
        if cur is not None and cur == was:
            legit[commit] = was
            if before is None or not _appended(before, cur):
                bad.append(commit)
        elif cur is not None and before is not None and _appended(before, cur):
            legit[commit] = was + cur[len(before):]
        else:
            gone = None if cur is None or before is None else _dropped_own(before, cur, start, tip)
            legit[commit] = was if gone is None else _without(was, gone)
            bad.append(commit)
    last = rows[0][0] if rows else None
    if last is not None and legit.get(last) is not None and legit[last] != tip:
        out.problems.append(RECORD_CHANGED % path)
    elif bad:
        out.notes.append(RECORD_REVERTED % (path, _short(bad[0]), _short(bad[-1])))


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

    def sides(bases: list) -> Optional[list]:
        """기본 브랜치 쪽 판마다 (커밋, 끝 판에 있어야 하는 줄) — 판이 둘 이상이면, 두 판의 공통 조상에 있던 줄 가운데 다른 판에도
        기본 브랜치의 지금 판에도 없는 것은 기본 브랜치가 고치거나 지운 줄이라 뺀다(같은 글자의 줄은 둘 다에서 줄어든 수만큼).
        공통 조상이나 지금 판을 읽지 못하면 None 이고 사유는 out.unknown 이나 git.failures 에 있다."""
        read = [(b, versions.at(b)[1]) for b in bases if versions.at(b) is not None]
        if len(read) < 2:
            return read
        latest = versions.at(main)
        if latest is None and not git.absent(main, path):
            out.unknown.append(UNREAD % ("기본 브랜치의 지금 판 %s 의 %s" % (_short(main), path)))
            return None
        held = Counter([] if latest is None else latest[1])
        kept = []
        for a, record in read:
            gone = Counter()
            for b, other in read:
                if b == a:
                    continue
                ups = git.merge_bases(a, b)
                if ups is None:
                    return None
                for up in ups:
                    got = versions.at(up)
                    if got is not None:
                        was = Counter(got[1])
                        gone |= (was - Counter(other)) & (was - held)
                    elif not git.absent(up, path):
                        out.unknown.append(UNREAD % ("기본 브랜치 쪽 판 %s 의 %s" % (_short(up), path)))
                        return None
            left = []
            for line in record:
                if gone[line] > 0:
                    gone[line] -= 1
                else:
                    left.append(line)
            kept.append((a, left))
        return kept

    def broke(commit: str, record: list, mains: list) -> Optional[tuple]:
        if creator is not None:
            return _record_break([(AT_CREATOR % _short(creator), start)], [], record)
        up = _ancestors(commit, parents) | {commit}
        at = sorted({p for r in fork_roots if r in up for p in parents[r]})
        return _record_break([(AT_FORK % _short(f), forks[f]) for f in at if f in forks], mains, record)

    mains = sides(bases)
    if mains is None:
        return
    got = broke(tip, versions.at(tip)[1], mains)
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
        mains = None if bases is None else sides(bases)
        if mains is None:
            return
        got = versions.at(c)   # 과제 파일이 없거나 읽지 못한 판은 기록이 빈 것으로 센다(지금 알림과 같다)
        bad[c] = broke(c, [] if got is None else got[1], mains) is not None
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
            _own_intent(git, main, tip, team, job, base, rows, out)
    out.unknown.extend(why for why in git.failures[failed_before:] if why not in out.unknown)
    return out
