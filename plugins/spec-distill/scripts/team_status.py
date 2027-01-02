#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""team_status.py — team 형식 로드맵의 읽기 쪽 모듈. 읽기만 한다.

git 은 받은 `roadmap_status.Git` 으로 읽고, 브랜치 끝 고르기만 `branch_tip.tip` 이 자기 git 호출로 읽는다(`rev-parse` · `merge-base`).
`roadmap_status` 는 이 모듈에서 import 하지 않는다.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import branch_tip  # noqa: E402
import holder_history  # noqa: E402
import human_lines  # noqa: E402
import job_results  # noqa: E402
import repo_defaults  # noqa: E402
import team_files  # noqa: E402
import team_layout  # noqa: E402
from roadmap_model import FormatError, approval_in, field_list, field_text  # noqa: E402

UNPUSHED = "아직 안 올라옴"
SPLIT = "갈라짐"
UNMEASURED = "조상 판정 불가"   # 로컬 · origin 끝의 조상 관계를 재지 못했다 — 갈라졌는지 모른다
DESIGN_FLOW, PLAIN_FLOW = "설계 흐름", "설계 없는 흐름"
UNKNOWN = "알 수 없음"
IMPLEMENT, REVIEW = team_layout.STAGES[2], team_layout.STAGES[3]
SHALLOW = "얕은 클론이라 받음 · 진행을 셀 이력이 없다 — `git fetch --unshallow` 뒤 다시 계산한다"
RESULT_UNREAD, RULINGS_UNREAD = "결과 파일을 다 읽지 못했다", "판정 줄을 다 읽지 못했다"
RESERVE_UNSCANNED = "바꾼 파일의 예약도 재지 않았다"
RECORD_UNREAD = "결정 기록 읽기 불가 — "
NO_RECEIPT, UNREAD_END = "결과 있음 · 받음 없음", "읽지 못함 — 끝 줄이 있는지 모른다"
UNCOUNTED_SHAPE = "세지 않은 결과 파일"
STALE = "묶음 낡음"
STALE_UNMEASURED = STALE + "을 재지 못했다"
FOREIGN = "확인되지 않은 남의 고침 %d"
FOREIGN_UNMEASURED = "남의 고침을 재지 못했다"
TRUST_WHY = ("확인", "씀")   # 기계 상태 `확인한 끝` 절의 까닭 · 칸 — conductor_state 의 것과 같아야 한다(M30)
TRUST_COLUMNS = ("끝", "까닭", "때", "세션")
RULES_BASE_FILE = "rules-base.md"   # 규칙 사본이 출발한 기본 브랜치 커밋을 적는 파일(상태 브랜치의 로드맵 폴더)
PENDING_FILE = "pending.md"   # 상태 브랜치의 대기 줄 파일 — conductor_branch.PENDING_FILE 과 같다
READ_DEFAULT_RULES = " — 규칙은 기본 브랜치의 글을 읽는다"
_OID_RE = re.compile(r"[0-9a-f]{40}")


class ResultGone(FormatError):
    """판정을 읽을 결과 파일이나 결과 폴더가 가리키는 파일이 없는 링크다."""


def read_tip(git, branch: str) -> tuple:
    """(읽을 커밋 | None, 알림 줄 | None, 읽지 않은 사유 | None) — 사유는 「갈라짐 — 」 또는 조상 관계를 재지 못했으면
    「조상 판정 불가 — 」 로 시작한다.

    끝 고르기는 branch_tip.tip 하나가 한다. 고른 커밋이 로컬 끝이고 origin 끝과 다르면 올라오지 않은 것이다."""
    try:
        commit, _note = branch_tip.tip(git.cwd, branch)
    except branch_tip.Unmeasured as exc:
        return None, None, "%s — %s" % (UNMEASURED, exc)
    except branch_tip.TipError as exc:
        return None, None, "%s — %s" % (SPLIT, exc)
    if commit is None:
        return None, None, None
    local = git.commit("refs/heads/" + branch)
    remote = git.commit("refs/remotes/origin/" + branch)
    if commit == local and commit != remote:
        return commit, ("%s — %s 의 로컬 끝 %s 이 origin 에 없다(로컬을 읽었다)" % (UNPUSHED, branch, commit[:8])), None
    return commit, None, None


def rules_paths(team) -> list:
    """규칙 쪽 남의 고침을 재는 경로 — 규칙 사본과 그 사본이 출발한 커밋 파일(남이 갈라짐 판정을 뒤집지 못하게)."""
    return [team.rules, team.path(RULES_BASE_FILE)]


def pending_paths(team) -> list:
    """대기 줄 쪽 남의 고침을 재는 경로."""
    return [team.path(PENDING_FILE)]


def trust_of(rows):
    """기계 상태 `확인한 끝` 절의 줄들 → (확인 끝 | None, 씀 커밋들의 frozenset).
    기계 상태를 읽지 못함(None) · `확인` 줄이 둘 이상 · 꼴 밖의 줄이면 None(재지 못함)."""
    if rows is None:
        return None
    confirmed, own = [], set()
    for row in rows:
        end, why = row.get(TRUST_COLUMNS[0]), row.get(TRUST_COLUMNS[1])
        if not isinstance(end, str) or not _OID_RE.fullmatch(end):
            return None
        if why == TRUST_WHY[0]:
            confirmed.append(end)
        elif why == TRUST_WHY[1]:
            own.add(end)
        else:
            return None
    if len(confirmed) > 1:
        return None
    return (confirmed[0] if confirmed else None), frozenset(own)


def edits_since(git, tip: str, trust, paths: list):
    """`<확인 끝>..<tip>`(확인 끝이 없으면 tip 의 이력 전부)에서 `paths` 를 바꾼 커밋(`씀` 이든 아니든) —
    [(커밋 40자, (바꾼 경로…)), …] 오래된 차례. 재지 못하면 None: trust 가 None · 확인 끝이 이 레포에 없음 ·
    tip 이 확인 끝을 품지 않음(원격 이력이 다시 쓰여 확인 끝의 조상 · 곁가지로 갔다 — 빈 범위가 「없음」 으로 읽히지 않게) · git 실패 ·
    남의 머지 커밋(경로 한정 log 의 이력 단순화가 그 머지를 숨길 수 있다 — 스크립트는 머지를 만들지 않는다).
    `씀` 에 든 병합은 부모마다 `diff` 로 견줘 경로를 낸다(경로 한정 log 는 그 병합을 숨기거나 경로를 내지 않는다)."""
    if trust is None or not isinstance(tip, str) or not _OID_RE.fullmatch(tip):
        return None
    base, own = trust
    if base is not None and git.commit(base) is None:
        return None
    if base is not None:
        rc, out, _err = git.run_err("log", "--format=%H", "-1", "%s..%s" % (tip, base))
        if rc != 0 or out.strip():
            return None
    rng = "%s..%s" % (base, tip) if base is not None else tip
    rc, out, _err = git.run_err("log", "--format=%H %P", rng)
    if rc != 0:
        return None
    order, merges = [], {}   # order: 범위의 커밋(새 것부터) · merges: `씀` 병합 → 부모들
    for line in out.splitlines():
        words = line.split()
        if not words or not _OID_RE.fullmatch(words[0]):
            return None
        order.append(words[0])
        if len(words) > 2:
            if words[0] not in own:
                return None
            merges[words[0]] = words[1:]
    rc, out = git.changed_by(rng, paths)   # 경로는 레포 뿌리 기준(cwd 가 하위 폴더여도 같다)
    if rc != 0:
        return None
    found = {}
    last = None
    for line in out.splitlines():
        if _OID_RE.fullmatch(line):
            last = found.setdefault(line, [])
        elif not line:
            continue
        elif last is not None:
            last.append(line)
        else:
            return None
    for commit, parents in merges.items():   # `씀` 병합 — 경로 한정 log 가 숨기거나 경로를 못 내므로 부모마다 따로 견준다
        changed = set()
        for parent in parents:
            rc, names = git.diff_names(parent, commit, paths)
            if rc != 0:
                return None
            changed.update(names)
        if changed:
            found[commit] = sorted(changed)
        else:
            found.pop(commit, None)
    return [(commit, tuple(found[commit])) for commit in reversed(order) if commit in found]


def split_edits(git, tip: str, trust, paths: list):
    """`edits_since` 를 한 번 재서 `씀` 으로 가른 (남의 고침, 이 기계가 쓴 것으로 적힌 고침). 재지 못하면 None.
    `씀` 에 든 커밋이 범위에 없어도(버려진 커밋) 그냥 범위 밖이다."""
    found = edits_since(git, tip, trust, paths)
    if found is None:
        return None
    return [e for e in found if e[0] not in trust[1]], [e for e in found if e[0] in trust[1]]


def foreign_commits(git, tip: str, trust, paths: list):
    """`split_edits` 의 앞쪽 — 확인되지 않은 남의 고침. 재지 못하면 None."""
    got = split_edits(git, tip, trust, paths)
    return None if got is None else got[0]


def own_commits(git, tip: str, trust, paths: list):
    """`split_edits` 의 뒤쪽 — 이 기계가 쓴 것으로 적힌 고침. 재지 못하면 None."""
    got = split_edits(git, tip, trust, paths)
    return None if got is None else got[1]


def rules_tip(git, team, on: bool, rows) -> tuple:
    """(규칙을 읽을 상태 브랜치 끝 | None, 알림들). 꺼짐 · 상태 브랜치 없음 · 사본 없음이면 (None, []).
    갈라졌거나 조상 관계를 잴 수 없거나 확인되지 않은 남의 고침이 있거나 재지 못하면 끝 없이 알림 한 줄 — 규칙은 기본 브랜치의 글을 읽는다."""
    if not on:
        return None, []
    git = git.without_links()   # 이 끝을 읽는 시작 묶음과 같이 읽는다
    try:
        tip, _note = branch_tip.tip(git.cwd, team_layout.STATE_BRANCH_PREFIX + team.name)
    except branch_tip.Unmeasured as exc:
        return None, ["상태 브랜치의 조상 관계를 잴 수 없어 규칙은 기본 브랜치의 글을 읽는다 — %s" % exc]
    except branch_tip.TipError as exc:
        return None, ["상태 브랜치가 갈라져 규칙은 기본 브랜치의 글을 읽는다 — %s" % exc]
    if tip is None or (git.blob(tip, team.rules) is None and not git.why(tip, team.rules)):   # 링크면 그 끝에서 읽다가 까닭을 낸다
        return None, []
    found = foreign_commits(git, tip, trust_of(rows), rules_paths(team))
    if found is None:
        return None, [FOREIGN_UNMEASURED + READ_DEFAULT_RULES]
    if found:
        return None, [FOREIGN % len(found) + READ_DEFAULT_RULES]
    return tip, []


def outside(team, block: dict, blocks: list, changed: list, shared, reserves) -> list:
    """「예약 밖 변경」 파일들(정렬) — changed 가운데 공유 파일 · 그 과제 폴더 아래 · 어느 블록(그 블록 포함)이 예약한 파일을
    뺀 것(Q13). shared(경로) · reserves(예약, 경로)는 부르는 쪽의 규칙을 받는다 — 같은 규칙을 여기 두 번 쓰지 않는다."""
    job_dir = team.job(block["id"]) + "/"
    owners = [block] + list(blocks)
    return sorted(p for p in changed
                  if not shared(p) and not p.startswith(job_dir)
                  and not any(reserves(e, p) for o in owners for e in o["reserved"]))


class Reader:
    """team 로드맵 블록의 과제 폴더를 읽어 단계를 센다. tree 는 커밋이고, None 이면 로드맵을 읽은 사본(read_default)이다.
    absent_default(경로) 는 그 사본에 그 경로가 없다고 확인됐는가(git 실패는 거짓) — 주지 않으면 사본에서의 없음을
    확인하지 못한 것으로 본다. why_default(경로) 는 그 사본에서 그 경로를 읽지 못한 까닭(모르면 빈 글)이다."""

    def __init__(self, git, main, team, read_default, absent_default=None, lead_tip=None, why_default=None):
        self.git, self.main, self.team, self.read_default = git.without_links(), main, team, read_default
        self.absent_default = absent_default
        self.why_default = why_default
        self.lead_tip = lead_tip   # 규칙을 읽을 상태 브랜치 끝(rules_tip 이 준 것) — None 이면 기본 브랜치
        self._shallow = []
        self._gate = []
        self._notes = []        # 모인 알림 글(`알림:` 머리 없이) — take_notes 가 내고 비운다
        self._sessions = None   # 표지 세션 이력 — 처음 sessions() 를 부를 때 짓는다(읽기는 대조 판정이 처음 필요할 때)
        self._told = []         # 이미 낸 이력 알림
        self.tip_names = {}     # 마지막 job_tips 가 고른 끝마다 그 브랜치 이름(같은 커밋이면 먼저 나온 이름) — 기본 브랜치 커밋은 없다

    def shallow(self):
        """얕은 클론이면 사유 한 줄, 아니면 None — 한 번만 묻는다. 묻지 못해도 셀 수 없음으로 본다."""
        if not self._shallow:
            rc, out, err = self.git.run_err("rev-parse", "--is-shallow-repository")
            word = out.strip()
            if rc != 0 or word not in ("true", "false"):   # 묻지 못한 것은 git 읽기 실패로 남긴다(검사 불가 3)
                self.git.fail("rev-parse", rc if rc != 0 else 1, err if rc != 0 else "예상 밖 출력: %s" % (word or "(빈 출력)"))
            self._shallow.append(None if word == "false" and rc == 0 else
                                 SHALLOW if word == "true" and rc == 0 else "얕은 클론인지 읽지 못했다")
        return self._shallow[0]

    def gate_on(self) -> bool:
        """사람 줄 관문이 켜져 있는가 — 처음 불릴 때 레포 설정을 읽어 둔다. 설정을 읽지 못하면 켜진 것이다(J19)."""
        if not self._gate:
            self._gate.append(repo_defaults.human_gate_on(self.git.cwd))
        return self._gate[0]

    def sessions(self) -> human_lines.Sessions:
        """이 Reader 의 출력 하나가 함께 쓰는 표지 세션 이력 — 처음 부를 때 짓고, 기계 상태는 대조 판정이 처음 필요할 때 읽는다."""
        if self._sessions is None:
            self._sessions = holder_history.sessions(self.git.cwd, self.team.roadmap)
        return self._sessions

    def _note(self, text: str) -> None:
        if text not in self._notes:
            self._notes.append(text)

    def take_notes(self) -> list:
        """그때까지 모인 알림 글(겹침 없이 · `알림:` 머리 없이)을 내고 비운다 — 갈라져 뺀 브랜치 · 결정 기록을 읽지 못한 끝 · 이력 알림."""
        out = list(self._notes)
        if self._sessions is not None:
            for text in self._sessions.notes():
                if text not in self._told and text not in out:
                    self._told.append(text)
                    out.append(text)
        self._notes = []
        return out

    def job_tips(self, branches: list) -> list:
        """그 과제 블록 브랜치들의 끝(read_tip 이 고른 것 — 끝이 없거나 갈라졌거나 조상 관계를 잴 수 없는 브랜치는 뺀다) 뒤에 기본 브랜치 커밋, 겹침 없이.
        갈라져 뺀 브랜치는 알림으로 모은다(take_notes). 고른 끝마다 브랜치 이름을 tip_names 에 둔다(부를 때마다 새로)."""
        out, self.tip_names = [], {}
        for name in branches:
            commit, _note, split = read_tip(self.git, name)
            if split:
                self._note("%s 의 줄을 읽지 않았다 — %s" % (name, split))
            if commit and commit not in out:
                out.append(commit)
                self.tip_names[commit] = name
        if self.main and self.main not in out:
            out.append(self.main)
        return out

    def scope(self, tip: str, job: str, branches: list, tip_name: Optional[str] = None) -> human_lines.Scope:
        """tip_name 은 블록 브랜치 칸 밖에서 고른 끝(결과 대조의 `--branch`)의 브랜치 이름 — 읽지 못한 끝의 알림이 그 이름을
        싣는다. 블록 브랜치가 같은 커밋을 가리키면 그 이름이 앞선다. tip_names(job_tips 가 고른 끝)는 바꾸지 않는다."""
        tips = self.job_tips(branches)
        names = dict(self.tip_names)
        if tip_name and tip not in names:
            names[tip] = tip_name
        lines, notes = human_lines.collect(self.git, self.team, job, [tip] + tips, names=names)
        for text in notes:
            self._note(text)
        return human_lines.Scope(self.git, self.team, job, tip, lines, self.gate_on(), self.sessions())

    def read(self, tree, path: str):
        return self.read_default(path) if tree is None else self.git.blob(tree, path)

    def _has(self, tree, path: str) -> bool:
        return self.read_default(path) is not None if tree is None else self.git.exists(tree, path) or bool(self.git.link(tree, path))

    def _absent(self, tree, path: str) -> bool:
        """확인된 없음만 참이다(가리키는 파일이 없는 링크도 없음이다) — 있는데 못 읽음 · git 실패 · 사본을 물을 길 없음은 거짓."""
        if tree is None:
            return self.absent_default is not None and self.absent_default(path)
        return self.git.gone(tree, path)

    def _why(self, tree, path: str) -> str:
        """그 경로를 읽지 못한 까닭 — 모르면 빈 글."""
        if tree is not None:
            return self.git.why(tree, path)
        return self.why_default(path) if self.why_default is not None else ""

    def _unread(self, tree, path: str) -> str:
        """「<경로> 를 읽지 못했다」 — 까닭을 알면 끝에 붙인다."""
        why = self._why(tree, path)
        return "%s 를 읽지 못했다" % path + (" — %s" % why if why else "")

    def flow(self, block: dict) -> str:
        """산출물 칸이 있는 블록과 로드맵 밖 과제(kind: task)는 설계 없는 흐름이다(Q5)."""
        return PLAIN_FLOW if "산출물" in block["fields"] or block["kind"] == team_files.KIND_TASK else DESIGN_FLOW

    def _outputs(self, block: dict) -> list:
        return field_list(block["fields"]["산출물"]) if "산출물" in block["fields"] else []

    def specs(self, tree, block: dict) -> list:
        """설계 없는 흐름은 산출물 칸의 경로 가운데 그 트리에 있는 것, 설계 흐름은 과제의 design.md 가 있으면 그 하나."""
        if block["kind"] == "decision":
            return []
        if self.flow(block) == PLAIN_FLOW:
            return [p for p in self._outputs(block) if self._has(tree, p)]
        design = self.team.design(block["id"])
        return [design] if self._has(tree, design) else []

    def _approval(self, intent_text: str) -> tuple:
        try:
            return approval_in(team_files.decision_lines(intent_text)), None
        except FormatError as exc:
            return None, str(exc)

    def approved(self, tree, block: dict) -> tuple:
        """(spec 승인 날짜 | None, 읽기 불가 사유 | None) — 그 트리의 INTENT.md 결정 기록."""
        path = self.team.intent(block["id"])
        text = self.read(tree, path)
        if text is None:
            return None, self._unread(tree, path)
        return self._approval(text)

    def planned(self, tree, block: dict) -> bool:
        """그 트리의 과제 폴더에 계획 파일이 하나라도 있다."""
        if tree is None:
            return False
        names = self.git.names(tree, self.team.job(block["id"]))
        return any(team_layout.plan_number(n) is not None for n in names or [])

    def notices(self, tree, block: dict) -> list:
        """막힘 파일의 알림 줄들 — 단계는 바꾸지 않는다."""
        path = self.team.blocked(block["id"])
        text = self.read(tree, path)
        if text is None:
            why = self._why(tree, path)
            there = self._has(tree, path) if tree is None else self.git.exists(tree, path)   # 폴더가 링크면 있는지 모른다 — 폴더의 까닭은 따로 나온다
            return ["막힘 파일을 읽지 못했다: %s — %s" % (path, why or "글을 읽지 못했다")] if there else []
        b = team_files.parse_blocked(text)
        if b.problems:
            return ["막힘 파일을 읽지 못했다: %s — %s" % (path, b.problems[0])]
        return ["막힘: %s%s 시도 %d — %s" % (b.stage, " plan %d" % b.plan if b.plan else "", b.attempt, path)]

    def drift(self, tree, block: dict) -> list:
        """그 트리의 INTENT.md 목표 · 하지 않을 것 칸이 로드맵 블록의 의도 · 범위와 다른가 — 알림 줄들(AC28)."""
        path = self.team.intent(block["id"])
        text = self.read(tree, path)
        if text is None:
            return [self._unread(tree, path)]
        fields = block["fields"]
        try:
            lines = team_files.intent_drift(text, field_text(fields.get("의도", "")), team_files.scope_line(fields.get("범위", "")))
        except FormatError as exc:
            return ["%s 를 로드맵 블록과 견주지 못했다: %s — %s" % (team_layout.INTENT_FILE, block["id"], exc)]
        return ["%s 가 로드맵 블록과 다르다: %s — %s" % (team_layout.INTENT_FILE, block["id"], line) for line in lines]

    def record_text(self, tree, block: dict) -> str:
        """그 트리의 INTENT.md 결정 기록 칸의 줄들 — 미룸 답 줄 · 넘김 확인 줄을 읽는 글. INTENT.md 가 없으면(확인된 없음) 빈 글 —
        옛 형식에서 설계문서가 없는 블록과 같다(없음은 drift 의 알림이 알린다). 있는데 읽지 못하면 FormatError."""
        path = self.team.intent(block["id"])
        text = self.read(tree, path)
        if text is None:
            if self._absent(tree, path):
                return ""
            raise FormatError(self._unread(tree, path))
        return "\n".join(team_files.decision_lines(text))

    def rulings(self, tree, block: dict) -> list:
        """그 과제 결과 파일들(이름 순)의 `Ruling:` 줄에 `- ` 를 붙인 것. tree 가 None 이면 기본 브랜치에서 읽는다.
        결과 파일이 없으면 []. 결과 폴더나 결과 파일을 읽지 못하면 FormatError(가리키는 파일이 없는 링크면 ResultGone) — 셀 수 없는
        것을 [] 로 내지 않는다.
        기계 줄을 빠뜨린 결과 파일(lost_lines)은 읽힌 판정 줄을 싣고 block 의 notes 에 알림 한 줄을 더한다 — 같은 파일 ·
        같은 사유를 이미 알렸으면 덧내지 않는다(종료 코드는 그대로)."""
        rev, job = tree or self.main, block["id"]
        if rev is None:
            raise FormatError("기본 브랜치를 몰라 결과 파일을 읽지 못했다")
        names, gone = job_results.names_or_gone(self.git, rev, self.team, job)
        if names is None:
            raise (ResultGone if gone else FormatError)(self.git.unread(rev, self.team.results(job)))
        out, missing = [], None
        for name in names:
            stage, plan, attempt = team_layout.parse_result_name(name)
            path = self.team.result(job, stage, attempt, plan)
            text = self.git.blob(rev, path)
            if text is None:
                if not self.git.dangling(rev, path):
                    raise FormatError(self.git.unread(rev, path))
                missing = missing or path   # 뒤의 파일도 본다 — 읽지 못한 다른 것이 있으면 그것이 검사 불가다
                continue
            result = team_files.parse_result(text)
            lost, notes = team_files.lost_lines(result), block.setdefault("notes", [])
            if lost and not any(job_results.same_fact(n, name, lost[0]) for n in notes if not n.startswith(STALE_UNMEASURED)):
                notes.append(job_results.file_note(RULINGS_UNREAD, name, lost[0]))
            out += ["- " + line for line in result.rulings]
        if missing:
            raise ResultGone(self.git.unread(rev, missing))
        return out

    def stale(self, tip: str, block: dict) -> list:
        """도는 일꾼(단계 · 계획마다 가장 새 시도이고 끝 줄이 없는 결과 파일)의 묶음이 낡았는가 — 알림 줄들(AC23).
        머리 bundle_at 의 글과 지금 글이 다르면 낡았다(I4). 팀 규칙 파일은 리더가 읽는 ref 에서, 공통 규칙 파일과 그 일꾼의
        역할 문서는 기본 브랜치에서 읽는다. 팀 규칙 파일의 그때 글은 머리 rules_at(상태 브랜치에서 읽은 묶음)에서, 없으면
        bundle_at 에서 읽고, rules_at 커밋이 이 레포에 없으면 재지 못했다고 알린다(R3 AC15).
        머리 bundle_at 이 없거나 꼴이 아니면 재지 못했다고 알리고, 다른 사유로 읽지 못한 파일은 재지 않는다(받음 · 읽지 못함 알림이 따로 있다 — Q13).
        git.blob · git.commit 만 쓴다 — 알림이 종료 코드를 바꾸지 않는다."""
        team, job = self.team, block["id"]
        if self.main is None:
            return []
        names, _gone = job_results.names_or_gone(self.git, tip, team, job)
        if not names:
            return []
        parsed = [team_layout.parse_result_name(n) for n in names]
        latest = sorted(job_results.newest(names, stage, plan) for stage, plan in set((p[0], p[1]) for p in parsed))
        out, lead = [], None
        for name in latest:
            stage, plan, attempt = team_layout.parse_result_name(name)
            if team_layout.default_role(stage) is None:   # 검수 결과 파일은 리더가 쓴다 — 받은 묶음이 없다
                continue
            text = self.git.blob(tip, team.result(job, stage, attempt, plan))
            result = team_files.parse_result(text) if text is not None else None
            if result is None:
                if stage != "implement":   # implement 는 받음 · 읽지 못함 알림이 따로 있다(Q13)
                    why = self.git.why(tip, team.result(job, stage, attempt, plan))
                    out.append("%s: %s — %s" % (STALE_UNMEASURED, name, why or "글을 읽지 못했다"))
                continue
            if result.bundle_at is None:   # 머리 값이 없거나 꼴이 아니다 — 잴 묶음이 없다
                if not result.end:
                    why = next((q for q in result.problems if "bundle_at" in q), None)
                    if why is None:   # 머리를 가르지 못한 파일 — 자세한 사유는 받음 · 읽지 못함 알림이 한 번 낸다(Q13)
                        why = "머리를 읽지 못했다" if result.problems else "머리에 bundle_at 이 없다"
                    out.append("%s: %s — %s" % (STALE_UNMEASURED, name, why))
                continue
            if result.problems or team_files.lost_lines(result) or result.end:
                if stage != "implement" and not result.end:   # implement 는 받음 · 읽지 못함 알림이 따로 있다 — 한 사실에 알림 하나(Q13)
                    out.append("%s: %s — %s" % (STALE_UNMEASURED, name, (result.problems + team_files.lost_lines(result))[0]))
                continue
            at = self.git.commit(result.bundle_at)
            if at is None:
                out.append("%s: %s — 묶은 커밋 %s 가 이 레포에 없다" % (STALE_UNMEASURED, name, result.bundle_at[:8]))
                continue
            rules_from = self.git.commit(result.rules_at) if result.rules_at else at
            if rules_from is None:   # 다른 클론이 쓴, 아직 받아 오지 않은 상태 브랜치 커밋 — 지어내지 않는다
                out.append("%s: %s — 규칙을 읽은 커밋 %s 가 이 레포에 없다" % (STALE_UNMEASURED, name, result.rules_at[:8]))
                continue
            if lead is None:
                lead = self.git.commit(team_layout.leader_ref(self.main, self.lead_tip)) or ""
            if not lead:
                out.append("%s: %s — 팀 규칙을 읽을 커밋이 없다" % (STALE_UNMEASURED, name))
                continue
            roadmaps_dir = team.roadmaps_dir
            checks = [(team.rules, rules_from, lead), (team_layout.handbook(roadmaps_dir), at, self.main),
                      (team_layout.role_doc(roadmaps_dir, result.role), at, self.main)]
            changed = [path for path, then, rev in checks if self.git.blob(then, path) != self.git.blob(rev, path)]
            if changed:
                out.append("%s: %s — 묶은 커밋 %s 뒤에 바뀜: %s" % (STALE, name, at[:8], " · ".join(changed)))
        return out

    def _fill_progress(self, tip: str, block: dict, name: str, path: str, result) -> None:
        if result is None:
            block["progress"] = {"done": None, "total": None, "why": self._unread(tip, path)}
            return
        lost = team_files.lost_lines(result)
        if lost:   # 빠뜨린 기계 줄이 있으면 남은 줄로 센 수는 수가 아니다
            block["progress"] = {"done": None, "total": None, "why": "결과 파일을 다 읽지 못했다 — %s" % lost[0]}
            return
        done, total, why = team_files.progress_of(result)
        if why is None:
            block["progress"] = {"done": done, "total": total}
            return
        block["progress"] = {"done": None, "total": None, "why": why}
        broken = team_files.PROGRESS_BROKEN + " — "
        if why.startswith(broken):
            block["notes"].append("진행 줄을 믿지 않았다: %s — %s" % (name, why[len(broken):]))

    def shape_notes(self, tip: str, block: dict, number, plain: bool) -> list:
        """implement · review 결과 파일 이름의 계획 번호가 흐름과 다르면 세지 않았다고 알린다 — 단계 · 근거는 그대로다."""
        names = job_results.names_or_gone(self.git, tip, self.team, block["id"])[0] or []
        flow = PLAIN_FLOW if plain else DESIGN_FLOW
        out = []
        for name in names:
            stage, named, attempt = team_layout.parse_result_name(name)
            if stage in (IMPLEMENT, REVIEW) and (named is None) != plain:
                out.append("%s: %s — %s 의 %s 결과 파일은 %s 이다" % (
                    UNCOUNTED_SHAPE, name, flow, stage, team_layout.result_name(stage, attempt, number)))
        return out

    def progress(self, tip: str, block: dict, plan: int) -> tuple:
        """(단계, 근거, 설계문서들, 계획들) — 브랜치 하나의 끝(tip)에서 그 과제의 단계(설계 §10). plan 은 그 브랜치가
        블록 `브랜치:` 의 몇 번째인가(1 부터). block 의 approved · progress · job 을 채우고 알림을 notes 에 더한다."""
        team, job = self.team, block["id"]
        if not self.gate_on():   # 도는 과제마다 첫 알림 줄(J10) — 흐름을 가르기 전에
            notes = block.setdefault("notes", [])
            if human_lines.GATE_OFF not in notes:
                notes.insert(0, human_lines.GATE_OFF)
        plain = self.flow(block) == PLAIN_FLOW
        number = None if plain else plan
        intent_path = team.intent(job)
        block.update(approved=None, progress=None, job={"intent": intent_path, "plan": number, "result": None})
        specs = self.specs(tip, block)
        plans = [] if plain or not self._has(tip, team.plan(job, plan)) else [team.plan(job, plan)]
        block["notes"].extend(self.notices(tip, block))   # 막힘은 단계를 셀 수 없을 때도 알린다
        shallow = self.shallow()
        if shallow:
            return UNKNOWN, shallow, specs, plans
        intent = self.read(tip, intent_path)
        if intent is None:
            return UNKNOWN, self._unread(tip, intent_path), specs, plans
        block["notes"].extend(self.stale(tip, block))
        block["notes"].extend(self.shape_notes(tip, block, number, plain))
        try:
            state, notes, latest = job_results.receipt(self.git, self.main, tip, team, job, intent, IMPLEMENT, number,
                                                       block["reserved"], self._outputs(block))
            unread = None
        except FormatError as exc:   # 결정 기록 칸을 찾지 못했다 — 받음 줄을 셀 수 없다(결과 파일 이름은 따로 구한다)
            state, notes, unread = None, [], str(exc)
            latest = job_results.newest(job_results.result_names(self.git, tip, team, job) or [], IMPLEMENT, number)
        block["job"]["result"] = latest
        block["notes"].extend(notes)
        result = path = None
        if latest:
            parsed = team_layout.parse_result_name(latest)
            path = team.result(job, parsed[0], parsed[2], parsed[1])
            text = self.read(tip, path)
            result = team_files.parse_result(text) if text is not None else None
            lost = team_files.lost_lines(result) if result is not None else []
            # 받음 줄의 대조(receipt)가 이 파일의 같은 사유를 이미 알렸으면 한 번만 낸다(Q13 — 한 사실에 알림 하나)
            if result is not None and result.problems and \
                    not any(job_results.same_fact(n, latest, result.problems[0]) for n in notes):
                block["notes"].append(job_results.file_note(RESULT_UNREAD, latest, result.problems[0]))
            if state == job_results.NOT_RECEIVED:
                block["notes"].append("%s: %s(%s)" % (
                    NO_RECEIPT, latest, UNREAD_END if result is None or lost
                    else "대조를 기다린다" if result.end else "도는 중 — 끝 줄 없음"))
        if plain:
            running, received = team_layout.PLAIN_FLOW_STAGES
            if unread:
                return running, RECORD_UNREAD + unread, specs, plans
            if state == job_results.RECEIVED:
                return received, "결과 받음 줄 있음: %s" % latest, specs, plans
            return running, "브랜치 있음", specs, plans
        _when, why = self._approval(intent)
        if why:
            block["approved"] = None
            return "설계 중", RECORD_UNREAD + why, specs, plans
        got, no = human_lines.passed(self.scope(tip, job, block.get("branches") or []), human_lines.KIND_SPEC, None, deep=False)
        block["notes"].extend(self.take_notes())
        when = got.date if got else None
        block["approved"] = when
        if got is None:
            design = team_layout.DESIGN_FILE
            has = "%s 있음" % design
            if specs and self._why(tip, specs[0]):
                has = "%s 를 읽지 못했다 — %s" % (design, self._why(tip, specs[0]))
            if no != human_lines.NO_LINE:
                return "설계 중", "%s · spec 승인 줄이 지나지 못했다 — %s" % (has, no), specs, plans
            return "설계 중", ("%s · spec 승인 줄 없음" % has if specs else "브랜치 있음 · %s 없음" % design), specs, plans
        word = "승인 건너뜀" if got.skipped else "승인됨"   # 건너뜀 줄로 지났으면 근거의 앞머리가 다르다
        if latest is None:
            if state == job_results.NOT_COUNTED:   # 결과 폴더를 읽지 못했다 — 「결과 파일 없음」 이라고 하지 않는다
                return UNKNOWN, self._unread(tip, team.results(job)), specs, plans
            return "계획", "spec %s(%s) · %s %s · %s 결과 파일 없음" % (
                word, when, team_layout.plan_name(plan), "있음" if plans else "없음", IMPLEMENT), specs, plans
        if state == job_results.RECEIVED:
            return "구현 끝", "결과 받음 줄 있음: %s" % latest, specs, plans
        self._fill_progress(tip, block, latest, path, result)
        return "구현 중", "%s 결과 파일 있음: %s" % (IMPLEMENT, latest), specs, plans


# ── 머지된 계획(J11) ─────────────────────────────────────────────────────────

NOT_COUNTED_AS_MERGED = "상태 보기는 이 브랜치를 머지로 세지 못한다"


def plan_merged(reader, block: dict, n: int) -> tuple:
    """(머지 근거 | None, 셀 수 없는 사유 | None) — 블록의 n 번째 계획(설계 없는 흐름은 첫째 브랜치)의 브랜치가 머지됐는가.

    상태 보고의 branch_states 를 쓰고, 끝이 로컬에도 origin 에도 없는데 기본 브랜치에 그 계획의 자취(설계 흐름은 계획 파일,
    설계 없는 흐름은 implement 결과 파일)가 있으면 머지돼 지워진 것으로 읽는다 — 이 갈래는 상태 보기가 머지로 세지 못한다.

    block 은 상태 보고의 블록에 로드맵 블록의 `fields` 를 더한 것이다(흐름을 가르는 데 Reader.flow 가 쓴다)."""
    states = block.get("branch_states") or []
    if n < 1 or n > len(states):
        return None, None
    state = states[n - 1]
    if state.get("uncountable"):
        return None, state["uncountable"]
    if state.get("merged"):
        return state["merged"], None
    if state.get("tip") is not None or not reader.main:
        return None, None
    job, team, git = block["id"], reader.team, reader.git
    if reader.flow(block) == PLAIN_FLOW:
        names = job_results.result_names(git, reader.main, team, job)
        if names is None:
            return None, "기본 브랜치의 결과 폴더를 읽지 못했다 — %s" % git.unread(reader.main, team.results(job))
        trace = [team.job(job, team_layout.RESULTS_DIR, x) for x in names
                 if team_layout.parse_result_name(x)[0] == IMPLEMENT]
        path = trace[0] if trace else None
    else:
        path = team.plan(job, n)
        if not git.exists(reader.main, path):
            if not git.absent(reader.main, path):
                return None, "기본 브랜치의 %s" % git.unread(reader.main, path)
            path = None
    if path is None:
        return None, None
    return "브랜치는 없고 기본 브랜치에 %s 가 있다 — %s" % (path, NOT_COUNTED_AS_MERGED), None


# ── 로드맵 밖 과제(kind: task) ───────────────────────────────────────────────

OUTSIDE = "로드맵 밖 과제"
MERGED, ON_DEFAULT = "머지됨", "기본 브랜치에 있음"
TASKS_UNCOUNTED, TASKS_PARTLY = OUTSIDE + "를 세지 못했다", OUTSIDE + "를 다 세지 못했다"   # 하나도 못 셈 · 읽은 것만 셈
MAIN_JOBS_UNREAD = "기본 브랜치의 %s 를 읽지 못했다"


def _intent_head(git, rev: str, path: str) -> tuple:
    """(글 | None, 머리 | None, 세지 못한 사유 | None) — 그 커밋의 INTENT.md. 확인된 없음은 (None, None, None)이고
    있는데 못 읽음 · git 실패 · 머리 깨짐은 사유를 낸다."""
    text = git.blob(rev, path)
    if text is None:
        return None, None, None if git.absent(rev, path) else git.unread(rev, path)
    try:
        return text, team_files.intent_meta(text), None
    except FormatError as exc:
        return None, None, "%s 머리를 읽지 못했다 — %s" % (path, exc)


def _head_paths(value: str) -> list:
    """머리 `paths: [a, b]` 의 값 → 경로들."""
    value = value.strip()
    if value.startswith("[") and value.endswith("]"):
        value = value[1:-1]
    return [p.strip() for p in value.split(",") if p.strip()]


def _title(text: str):
    """목표 칸의 첫 줄 — 칸을 찾지 못하면 None."""
    try:
        return team_files.intent_sections(text)["목표"].split("\n")[0]
    except FormatError:
        return None


def _job(team, name: str, text: str, meta: dict, stage: str, reason: str, tip, block=None) -> dict:
    """과제 하나. task_status 는 부르는 쪽이 단계 글자 표로 채운다(그 표는 roadmap_status 에 하나 있다)."""
    return {"id": name, "kind": team_files.KIND_TASK, "title": _title(text), "stage": stage, "reason": reason,
            "task_status": None, "branch": meta.get("branch", ""), "tip": tip, "intent": team.intent(name),
            "progress": block.get("progress") if block else None, "notes": block["notes"] if block else []}


def task_jobs(reader, blocks: list, scan=None) -> tuple:
    """(과제 목록, 알림 줄 목록) — 로드맵 블록이 아닌 과제 폴더 가운데 INTENT.md 머리의 kind 가 task 인 것(AC14).
    scan(과제) 은 브랜치 끝에서 센 과제(`id` · `tip` · 머리 paths 인 `reserved`)의 예약 알림 줄들을 내고 그 과제의 notes 에
    붙는다 — 판정은 부르는 쪽이 블록과 같은 것을 준다. 기본 브랜치에 있는 과제(머지됨)는 잴 브랜치가 없어 부르지 않는다.

    기본 브랜치에 있으면 「머지됨」. 기본 브랜치에 들어가지 않은 브랜치 끝(Git.unmerged_tips)에서 찾은 과제는 머리
    `branch` 가 가리키는 브랜치의 끝(read_tip)에서 다시 읽어, 같은 폴더가 있고 머리가 그 이름일 때만 센다 — 다른 브랜치의
    사본은 같은 짝이라 한 번만 세어진다(Q2). 단계 · 알림 · 진행 칸은 블록과 같은 Reader.progress 가 채운다(설계 없는 흐름 —
    진행 중 · 결과 받음, Q12). 갈라진 브랜치는 싣지 않고 알림만(Q10). 세지 못한 것도 알림으로 — 없음으로 내지 않는다. git 이 읽지 못한 것은
    git.failures 에도 남아 부르는 쪽(build)이 검사 불가로 올린다."""
    git, main, team = reader.git, reader.main, reader.team
    if main is None:
        return [], ["%s — 기본 브랜치를 모른다" % TASKS_UNCOUNTED]
    on_main = git.names(main, team.jobs)
    if on_main is None:
        return [], ["%s — %s" % (TASKS_UNCOUNTED, MAIN_JOBS_UNREAD % team.jobs)]
    taken = set(str(b["id"]).casefold() for b in blocks)
    jobs, notes = [], []

    def note(line):
        if line not in notes:
            notes.append(line)

    def uncounted(name, why):
        note("%s %s 을 세지 못했다 — %s" % (OUTSIDE, name, why))

    known = set()
    for name in on_main:
        if name.casefold() in taken:
            continue
        known.add(name)
        text, meta, why = _intent_head(git, main, team.intent(name))
        if why:
            uncounted(name, why)
        elif meta is not None and meta.get("kind") == team_files.KIND_TASK:
            jobs.append(_job(team, name, text, meta, MERGED, ON_DEFAULT, None))
    pairs = set()
    failed_before = len(git.failures)
    tips = git.unmerged_tips(main)
    if len(git.failures) > failed_before:
        note("%s — 기본 브랜치에 들어가지 않은 브랜치 끝을 읽지 못했다" % TASKS_PARTLY)
    for tip in tips:
        names = git.names(tip, team.jobs)
        if names is None:
            note("%s — 브랜치 끝 %s 의 %s 를 읽지 못했다" % (TASKS_PARTLY, tip[:8], team.jobs))
            continue
        for name in names:
            if name.casefold() in taken or name in known:
                continue
            _text, meta, why = _intent_head(git, tip, team.intent(name))
            if why:
                uncounted(name, why)
            elif meta is not None and meta.get("kind") == team_files.KIND_TASK:
                pairs.add((name, meta.get("branch", "")))
    for name, branch in sorted(pairs):
        if not branch:
            note("%s %s 을 세지 않았다 — 머리에 branch 가 없다" % (OUTSIDE, name))
            continue
        tip, tip_note, split = read_tip(git, branch)
        if split:
            note("%s %s: %s" % (OUTSIDE, name, split))
            continue
        text, meta, why = _intent_head(git, tip, team.intent(name)) if tip else (None, None, None)
        if why:   # 폴더는 있는데 INTENT.md 를 읽지 못했다 — 「폴더가 없다」 가 아니라 그 사유를 낸다
            uncounted(name, why)
            continue
        if meta is None or meta.get("branch") != branch:
            note("%s %s 을 세지 않았다 — 머리의 branch(%s) 와 이름이 맞는 브랜치에 이 과제 폴더가 없다" % (OUTSIDE, name, branch))
            continue
        block = {"id": name, "kind": team_files.KIND_TASK, "fields": {}, "reserved": _head_paths(meta.get("paths", "")),
                 "notes": [tip_note] if tip_note else []}
        stage, reason, _specs, _plans = reader.progress(tip, block, 1)
        if scan is not None:
            if reader.shallow() == SHALLOW:   # 얕은 클론은 merge base 도 잘려 diff 가 실패한다 — 예약을 재지 않는다
                reason = "%s · %s" % (reason, RESERVE_UNSCANNED)
            else:
                block["notes"].extend(scan(dict(block, tip=tip)))
        if reason.startswith(RECORD_UNREAD):   # 단계는 블록과 같게 두되 결과 받음일 수 있음을 알린다
            note("%s %s: %s 의 결정 기록을 읽지 못해 결과 받음인지 셀 수 없다 — %s"
                 % (OUTSIDE, name, team.intent(name), reason[len(RECORD_UNREAD):]))
        jobs.append(_job(team, name, text, meta, stage, reason, tip, block))
    branches = {}
    for j in jobs:
        branches.setdefault(j["id"], []).append(j["branch"])
    for name in sorted(branches):
        if len(branches[name]) > 1:
            note("%s 이름이 겹친다: %s — %s" % (OUTSIDE, name, " · ".join(sorted(branches[name]))))
    return sorted(jobs, key=lambda j: (j["id"], j["branch"])), notes
