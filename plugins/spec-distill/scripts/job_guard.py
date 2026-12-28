#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""job_guard.py — 결과 대조의 지킬 파일 셋: 과제 브랜치가 담당자가 고치면 안 되는 파일을 고쳤는지 본다.

지키는 것은 그 과제가 속한 팀의 규칙 파일 · 공통 규칙 파일 사본과 레포 안의 그 틀(`<플러그인 이름>/<틀 폴더>/<공통
규칙 파일 이름>` 꼴) · 같은 팀의 다른 과제 폴더 · 자기 과제 파일(INTENT.md)의 결정 기록 밖 칸(머리 · 목표 · 지시 원문 ·
하지 않을 것)과 결정 기록이다. 결정 기록을 받을지는 끝 판으로 정한다 — 갈라진 자리의 기록(기본 브랜치가 스스로 고친 줄
앞까지)이 맨 앞에 그대로 있고, 기본 브랜치 쪽 판의 줄이 글자 그대로 서로의 차례대로 있어야 한다. 기본 브랜치 쪽 판이 여럿이고
그 기록이 서로 다르면 판정하지 않고 검사 불가로 낸다. 그 밖의 남은 변경은 과제 브랜치가 기본 브랜치와 마지막으로 합친
자리(merge-base)의 판과 끝 판을 견준다 — 기본 브랜치를 합쳐 들어온 변경은 세지 않는다.
지킬 파일을 건드린 커밋 · merge 안 손 고침 · 남은 변경은 받음 뒤 변경과 같은 `roadmap_status.Git` 의 함수(`touched` ·
`diff_names`)로 세고, 자기 커밋과 그 경로는 `log` · `show` 로 읽는다. 다른 팀 폴더는 보지 않는다. 읽기만 한다 — 받은 `git` 객체만 쓴다.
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
RECORD_UNSURE = ("과제 파일 %s 의 결정 기록을 판정하지 못했다 — 과제 브랜치와 기본 브랜치의 합친 자리(merge-base) 가운데 과제 파일이 있는 %d곳의 결정 기록이 "
                 "서로 같지 않다(커밋 %s). 기본 브랜치의 지금 끝을 과제 브랜치에 한 번 더 합친 뒤 다시 돌린다")
AT_FORK = "과제 브랜치가 갈라진 자리(커밋 %s)"
AT_CREATOR = "과제 파일을 처음 더한 커밋 %s"
NO_PARENT = "과제 브랜치가 갈라진 자리 — 이 레포에서 커밋 %s 에 부모가 없어 정하지 못했다"
MERGE_INTENT = ("과제 파일 %s 의 %s 칸을 merge 커밋 %s 안에서 손으로 고쳤다 — `결정` 줄이 있어도 받지 않는다. "
                "merge 가 아닌 커밋으로 고치거나 그 변경을 되돌리는 커밋을 더한다")
MERGE_RULES = "(merge 커밋 안의 손 고침 포함)"
REVERTED = ("지킬 파일 %s 를 커밋 %s 가 건드렸으나 끝에 남은 변경이 없다(마지막으로 건드린 커밋 %s) — 받았다")
FIELD_REVERTED = ("과제 파일 %s 의 %s 칸을 커밋 %s 가 고쳤으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 %s) — 받았다")
FIELD_UNPLACED = "과제 파일 %s 의 %s 칸을 고친 커밋이 있었으나 끝에 남은 변경이 없다(어느 커밋인지는 정하지 못했다 — %s) — 받았다"
FIELD_DECIDED = "과제 파일 %s 의 %s 칸을 커밋 %s 가 같은 커밋의 `결정` 줄과 함께 고쳤다(재분해 뒤 손 고침) — 받았다"
RECORD_REVERTED = ("과제 파일 %s 의 결정 기록 앞 줄을 커밋 %s 가 바꾸거나 지웠으나 끝에 남은 변경이 없다(마지막으로 고친 커밋 %s) — 받았다")
RECORD_UNPLACED = ("과제 파일 %s 의 결정 기록 앞 줄을 바꾸거나 지운 커밋이 있었으나 끝에 남은 변경이 없다(어느 커밋인지는 정하지 못했다 — %s) — 받았다")
PAST_MANY = "합친 자리(merge-base)가 여럿인 커밋을 지났다"   # RECORD_UNPLACED 의 까닭 둘
PAST_UNREAD = "과제 파일을 읽지 못한 커밋을 지났다"   # FIELD_UNPLACED 의 까닭이기도 하다
UNSEEN = "과제 파일 %s 를 커밋 %s 에서 읽지 못했다 — 그 사이 칸이나 결정 기록이 바뀌었는지는 확인하지 못했다"
UNSEEN_SPLIT, UNSEEN_GIT = "칸으로 가르지 못함", "git 이 파일 내용을 읽지 못함"   # UNSEEN 의 커밋마다 붙는 까닭 둘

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


TASK_FILES = (team_layout.INTENT_FILE, team_layout.SOURCES_FILE, team_layout.DESIGN_FILE)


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


def _task_file(team, path: str) -> bool:
    """과제 폴더들 아래의 그 경로가 스크립트가 읽는 과제 파일이거나 그것이 든 폴더인가."""
    parts = path[len(team.jobs) + 1:].split("/")[1:]   # 과제 이름 뒤
    return (not parts or parts[0] == team_layout.RESULTS_DIR
            or len(parts) == 1 and (parts[0] in TASK_FILES or team_layout.plan_number(parts[0]) is not None))


def _behind(git, revs: list, paths: list, team, own: str) -> Optional[dict]:
    """{지킬 파일의 링크가 가리키는 경로: 그 지킬 파일} — 다른 과제 폴더에서는 과제 파일의 링크만 본다(그 밖의 링크는 읽는 글을
    바꾸지 않는다). 가리키는 폴더 안의 링크도 새 경로가 없을 때까지 잇는다. 그 과제 폴더(own) 안을 가리키는 것은 뺀다.
    못 읽으면 None."""
    found = {}
    for rev in revs:
        asked = {p: p for p in paths + [team.jobs]}   # 실제 경로 -> 그것으로 읽는 지킬 경로
        folders, seen = {team.jobs: team.jobs}, set()
        while asked or folders:
            under = git.links_under(rev, [f + "/" for f in folders])
            if under is None:
                return None
            for p in under:
                as_read = _read_as(folders, p)
                if not as_read.startswith(own) and (not as_read.startswith(team.jobs + "/") or _task_file(team, as_read)):
                    asked[p] = as_read
            asked = {p: as_read for p, as_read in asked.items() if p not in seen}
            seen.update(asked)
            got = git.behind(rev, list(asked)) if asked else {}
            if got is None:
                return None
            folders = {p: asked[via] for p, via in got.items() if p and p not in seen and not p.startswith(own)}
            seen.update(folders)
            for p, as_read in folders.items():
                found.setdefault(p, as_read)
            asked = {}
    return found


def _read_as(links: dict, path: str) -> str:
    """path 의 글이 어느 지킬 경로로 읽히나 — 링크가 가리키는 자리가 아니면 그 경로 그대로."""
    for real in sorted(links, key=len, reverse=True):
        if path == real:
            return links[real]
        if path.startswith(real + "/") and not links[real].startswith(real + "/"):   # 뒤의 것은 지킬 경로로 가는 길의 링크다
            return links[real] + path[len(real):]
    return path


def _linked_rows(git, rows: list, path: str, ends: list) -> Optional[list]:
    """rows 에서 과제 파일이 링크였던 동안 가리키는 파일을 고친 커밋도 과제 파일(path)을 고친 것으로 센 것. 못 읽으면 None."""
    parts = path.split("/")
    ways = {"/".join(parts[:n]) for n in range(1, len(parts) + 1)}
    for commit in ends + [c for c, names, ps in rows if len(ps) >= 2 or names & ways]:   # 링크가 생길 수 있는 커밋들
        got = git.behind(commit, [path])
        if got is None:
            return None
        if got:
            break
    else:
        return rows
    out = []
    for commit, names, ps in rows:
        got = git.behind(commit, [path])
        if got is None:
            return None
        out.append((commit, names | {path} if names.intersection(got) else names, ps))
    return out


def _protected(git, main: str, tip: str, team, job: str, base: str, rows: list, out: Guard):
    own = team.job(job) + "/"
    jobs = team.jobs + "/"
    tpl = _templates(git, [base, tip])
    if tpl is None:
        out.unknown.append(UNREAD % "공통 규칙 파일 틀의 자리")
        return
    paths = [team.rules, team_layout.handbook(team.roadmaps_dir)] + [p for p in tpl if not p.startswith(own)]
    links = _behind(git, [base, tip], paths, team, own)
    if links is None:
        out.unknown.append(UNREAD % "지킬 파일이 가리키는 자리")
        return
    paths += [team.jobs] + list(links)
    rc, left = git.diff_names(base, tip, paths)
    if rc != 0:
        out.unknown.append(UNREAD % "지킬 파일의 남은 변경")
        return
    touched = git.touched(tip, [main], paths)
    if touched is None:
        out.unknown.append(UNREAD % "지킬 파일을 건드린 커밋")
        return
    left = sorted(p for p in left if not _read_as(links, p).startswith(own))
    for path in left + sorted(p for p in touched if not _read_as(links, p).startswith(own) and p not in left):
        got = _touchers(git, rows, path, out.unknown)
        if got is None:
            return
        commits, merged = got
        if path in left:
            text = " · ".join(_short(c) for c in commits)
            if merged or not commits:
                text = (text + " " + MERGE_RULES) if text else MERGE_RULES
            via = _read_as(links, path)
            shown = path if via == path else "%s(링크가 가리키는 %s)" % (via, path)
            out.problems.append((OTHER_JOB_CHANGED if (via + "/").startswith(jobs) else RULES_CHANGED) % (shown, text))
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
        self.unsplit = set()   # 글은 읽혔으나 칸으로 가르지 못한 판

    def at(self, rev: str):
        if rev not in self.cache:
            text = self.git.blob(rev, self.path)
            try:
                self.cache[rev] = None if text is None else _split(text)
            except ValueError:
                self.cache[rev] = None
                self.unsplit.add(rev)
        return self.cache[rev]

    def field(self, rev: str, name: str):
        got = self.at(rev)
        return None if got is None else got[0][name]

    def lacks(self, rev: str) -> bool:
        """그 판에 과제 파일이 없다고 확인됐나 — 읽지 못한 것은 없는 것이 아니다."""
        if rev not in self.gone:
            self.gone[rev] = self.at(rev) is None and self.git.absent(rev, self.path)
        return self.gone[rev]

    def missing(self, rev: str) -> bool:
        """lacks 와 같은 물음 — 판정이 정해진 뒤 알림만 가르는 자리에서 쓴다. 못 읽은 것을 판정(검사 불가)으로 옮기지 않게
        이 물음이 남긴 git 실패를 걷는다. lacks 는 답을 남겨 두어 뒤의 물음이 실패를 남기지 못하게 하므로 쓰지 않는다."""
        known = len(self.git.failures)
        gone = self.at(rev) is None and self.git.absent(rev, self.path)
        del self.git.failures[known:]
        return gone

    def unseen(self, mine: list, parents: dict) -> list:
        """mine(새 것부터) 가운데 과제 파일을 읽지 못한 커밋 — 「<커밋>(<까닭>)」, 오래된 것부터. 없다고 확인된 판은 들지 않는다.
        어느 부모의 파일을 그대로 가진 merge 는 과제 파일을 건드리지 않은 것이라 들지 않는다(견주지 못하면 든다)."""
        out = []
        for c in reversed(mine):
            if self.at(c) is not None or self.missing(c):
                continue
            if len(parents[c]) >= 2 and any(self.git.diff_names(p, c, [self.path]) == (0, []) for p in parents[c]):
                continue
            why = UNSEEN_SPLIT if c in self.unsplit else self.git.why(c, self.path) or UNSEEN_GIT
            out.append("%s(%s)" % (_short(c), why))
        return out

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

    def inherited(self, rows: list) -> dict:
        """과제 파일을 건드렸고 읽힌(없다고 확인된 것도 읽힌 것이다) 자기 커밋 → 부모마다 이어받은 것 — (견줄 판들, 읽지
        못한 판을 지났나). 읽지 못한 커밋은 싣지 않고, 과제 파일을 건드리지 않은 커밋처럼 부모들의 판을 자식에게 그대로 잇는다.
        자기 커밋 밖의 읽지 못한 판은 이을 판을 모른다."""
        got, left = {}, {}   # 커밋이 부모마다 이어받은 것 · 커밋이 자식에게 잇는 것
        for c, names, ps in reversed(rows):   # 부모가 늘 앞이다
            for p in ps:
                if p not in left:   # 자기 커밋 밖
                    left[p] = ({p}, False) if self.at(p) is not None or self.missing(p) else (set(), True)
            sides = [left[p] for p in ps]
            if len(ps) == 1 and self.path not in names:
                left[c] = sides[0]
            elif self.at(c) is not None or self.missing(c):
                got[c], left[c] = sides, ({c}, False)
            else:
                left[c] = set().union(*(past for past, _unread in sides)), True
        return got

    def changed(self, commit: str, name: str, sides: list) -> Optional[bool]:
        """그 커밋이 그 칸을 고쳤나 — 부모마다(inherited 의 한 값) 따로 견준다. 한 부모 쪽과 같으면 고치지 않았고(merge 가 그 판을
        골랐다), 모든 부모 쪽과 다르면 고쳤다. 읽지 못한 판을 지난 값이 갈리거나 하나도 없어 어느 쪽도 아니면 None(정하지 못함)."""
        now, sure = self.field(commit, name), True
        for past, unread in sides:
            differ = [self.field(p, name) != now for p in past]
            if past and not any(differ):
                return False
            if unread and self.at(commit) is None:
                continue   # 읽지 못한 판에는 과제 파일이 있다 — 지운 커밋은 스스로 지운 것이라 분명하다
            sure = sure and bool(past) and all(differ)
        return sure or None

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


def _same_head(old: list, new: list) -> int:
    """old 의 맨 앞에서 new 와 같은 자리에 같은 글자로 있는 줄 수."""
    return next((i for i, line in enumerate(old) if i >= len(new) or new[i] != line), len(old))


def _record_break(forks: list, main: Optional[tuple], tip: list) -> Optional[tuple]:
    """끝 판의 결정 기록 tip 이 §8.1 을 어긴 자리 — (문구 틀, 인자들), 어긴 것이 없으면 None. forks 는 [(자리 이름, 그 판의
    기록)], main 은 과제 브랜치에 들어와 있는 기본 브랜치 쪽 판의 (커밋, 기록)이고 그 판에 과제 파일이 없으면 None 이다."""
    for where, rec in forks:
        # 기본 브랜치가 스스로 고친 줄부터는 기본 브랜치 쪽 판의 줄로 본다 — 달라지는 줄 앞까지만 자리의 줄이다
        keep = len(rec) if main is None else _same_head(rec, main[1])
        i = _same_head(rec[:keep], tip)
        if i < keep:
            return RECORD_FORK, (where, i + 1, rec[i])
    if main is not None:
        rest = iter(tip)
        for line in main[1]:
            if line not in rest:
                return RECORD_MAIN, (_short(main[0]), line)
    return None


def _ancestors(commit: str, parents: dict) -> set:
    """자기 커밋(parents 의 열쇠) 가운데 commit 의 조상들 — commit 은 빼고, 자기 커밋 밖은 따라가지 않는다."""
    seen, stack = set(), list(parents.get(commit, []))
    while stack:
        c = stack.pop()
        if c in parents and c not in seen:
            seen.add(c)
            stack.extend(parents[c])
    return seen


def _sides(versions, bases: list) -> list:
    """기본 브랜치 쪽 판의 (커밋, 기록) — 과제 파일이 있는 판만. 기록이 모두 같으면 견줄 글이 하나라 하나만 준다. 둘 이상이면
    기록이 서로 다른 것이고, 어느 줄이 기본 브랜치의 것인지 정하지 못한다."""
    read = [(b, versions.at(b)[1]) for b in bases if versions.at(b) is not None]
    return read if any(rec != read[0][1] for _b, rec in read) else read[:1]


def _own_record(git, main: str, tip: str, versions, rows: list, parents: dict, creator: Optional[str], start: list, out: Guard):
    """자기 과제 파일의 결정 기록을 §8.1 로 본다 — 갈라진 자리들 · 기본 브랜치 쪽 판 · 끝 판을 견준다. creator(과제
    파일을 처음 더한 커밋)는 기본 브랜치 쪽 판 모두에 그 파일이 없을 때만 갈라진 자리를 대신한다(그 기록이 start). 어겼으면
    거절, 끝 판은 어기지 않았는데 어긴 커밋이 있었으면 알림, 견줄 판을 정하지 못하면 검사 불가다. 끝 판과 합친 자리들의 기록이
    서로 다른 이력은 부르는 쪽이 먼저 걸러 여기에 오지 않는다."""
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

    def broke(commit: str, record: list, mains: list) -> Optional[tuple]:
        if creator is not None:
            return _record_break([(AT_CREATOR % _short(creator), start)], None, record)
        up = _ancestors(commit, parents) | {commit}
        at = sorted({p for r in fork_roots if r in up for p in parents[r]})
        return _record_break([(AT_FORK % _short(f), forks[f]) for f in at if f in forks], mains[0] if mains else None, record)

    got = broke(tip, versions.at(tip)[1], _sides(versions, bases))
    if got:
        out.problems.append(got[0] % ((path,) + got[1]))
        return
    skipped = False   # 판정하지 않고 이은 커밋이 있었나 — 있었으면 어느 커밋이 바꾸고 되돌렸는지 말하지 않는다
    unread, across = set(), False   # 읽지 못한 커밋과 그것을 그대로 이은 커밋 · 그 바로 뒤에서 판정이 달라졌나 — 그러면 바꾼 커밋을 모른다
    bad, first, last = {}, None, None   # 본 커밋 → 어겼나 · 처음 어긴 커밋 · 어긴 부모를 두고 어기지 않은 마지막 커밋(오래된 것부터 본다)
    for c, names, ps in reversed(rows):
        if creator is not None and c != creator and not any(p in bad for p in ps):
            continue   # 처음 더한 커밋의 자손이 아니다 — 견줄 기록이 없던 갈래다
        was_bad, after_unread = any(bad.get(p, False) for p in ps), any(p in unread for p in ps)
        if len(ps) < 2 and path not in names:
            bad[c] = was_bad   # 과제 파일을 건드리지 않은 커밋은 부모 그대로다
            if after_unread:
                unread.add(c)
            continue
        bases = git.merge_bases(c, main)
        if bases is None:
            return
        mains = _sides(versions, bases)
        if len(mains) > 1:   # 판정하지 못한다 — 기본 브랜치를 한 번 더 합쳐도 이 커밋의 합친 자리는 그대로라, 세지 않고 부모를 잇는다
            bad[c], skipped = was_bad, True
            continue
        got = versions.at(c)   # 과제 파일이 없는 판은 기록이 빈 것으로 센다
        if got is None and not versions.missing(c):
            bad[c] = was_bad   # 칸으로 가르지 못했거나 읽지 못한 판은 세지 않고 부모를 잇는다
            unread.add(c)
            continue
        bad[c] = broke(c, [] if got is None else got[1], mains) is not None
        across = across or (after_unread and got is not None and bad[c] != was_bad)   # 과제 파일을 지운 커밋은 분명하다
        if bad[c] and first is None:
            first = c
        elif was_bad and not bad[c]:
            last = c
    if first is not None:
        if skipped or across:
            out.notes.append(RECORD_UNPLACED % (path, PAST_MANY if skipped else PAST_UNREAD))
        else:
            out.notes.append(RECORD_REVERTED % (path, _short(first), _short(last)))


def _own_intent(git, main: str, tip: str, team, job: str, base: str, rows: list, out: Guard):
    path = team.intent(job)
    rows = _linked_rows(git, rows, path, [tip, base])
    if rows is None:
        out.unknown.append(UNREAD % "과제 파일이 가리키는 자리")
        return
    parents = {commit: ps for commit, _names, ps in rows}
    mine = [commit for commit, names, ps in rows if len(ps) >= 2 or path in names]   # 새 것부터
    versions = _Versions(git, path)
    unseen = versions.unseen(mine, parents)
    if unseen:   # 읽지 못한 커밋이 고친 것은 되돌림 알림이 말하지 못한다 — 읽지 못했다는 사실만 알린다
        out.notes.append(UNSEEN % (path, " · ".join(unseen)))
    mains = _sides(versions, git.merge_bases(tip, main) or [])
    if len(mains) > 1:   # 끝 판과 기준보다 먼저 본다 — 뒤에 보면 과제 파일을 지운 끝 판의 답이 git 이 고른 합친 자리에 따라 갈린다
        out.unknown.append(RECORD_UNSURE % (path, len(mains), " · ".join(_short(b) for b, _rec in mains)))
        if versions.at(tip) is None:
            return   # 읽을 끝 판이 있으면 결정 기록 밖 칸은 이어서 본다
    start, creator = base, None
    if git.blob(base, path) is None:
        if not git.absent(base, path):
            why = git.why(base, path)
            out.unknown.append(UNREAD % ("기준 판 %s 의 %s" % (_short(base), path) + (" — " + why if why else "")))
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
        why = git.why(tip, path)
        if git.gone(tip, path):
            out.problems.append(INTENT_BROKEN % (path, "끝 판 — " + why if why else "끝 판에 없다", "그 변경을 되돌리는 커밋을 더한다"))
        else:
            out.unknown.append(UNREAD % ("끝 판의 %s" % path + (" — " + why if why else "")))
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
    if len(mains) < 2:
        _own_record(git, main, tip, versions, rows, parents, creator, was[1], out)
    own = {commit for commit, _names, _ps in rows} - {start}
    came = versions.inherited(rows)
    for name in FIELDS:
        if now[0][name] == was[0][name]:
            seen = [(c, versions.changed(c, name, came[c])) for c in mine if c in came]
            hits = [c for c, did in seen if did]
            # 읽지 못한 판 바로 뒤에서 달라졌으면 그 판과 이 커밋 가운데 어느 쪽이 고쳤는지 모른다 — 과제 파일을 지운 커밋은 분명하다
            blur = any(unread for c in hits if versions.at(c) is not None for _past, unread in came[c])
            # 고쳤는지 정하지 못한 커밋이 고친 커밋들의 앞이나 뒤에 있으면 처음이나 마지막을 모른다 — 사이에만 있으면 두 번호는 참이다
            ends = [did for _c, did in seen if did is not False]
            if hits and (blur or not (ends[0] and ends[-1])):
                out.notes.append(FIELD_UNPLACED % (path, name, PAST_UNREAD))
            elif hits:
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
