#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""human_lines.py — 사람 줄(spec 승인 · 계획 검토 · 흐름 승인 · 걸음 건너뜀)의 꼴 · 통과 라벨 표 · 관문 이름 · 본문 · 판 ·
꼴 판정 · 대조 판정 · 관문 표가 사는 한 곳.

읽기만 한다 — 파일을 쓰지 않는다. 세션 기록은 대조 판정(`match`)만 `session_record` 로 읽고, 꼴 판정(`shape`)은 읽지 않는다.
git 은 부르는 쪽이 넘긴 객체(`roadmap_status.Git`)로만 읽는다. 관문 표는 이 파일의 상수다 — 설정 · 걸음표 · 환경에서 읽지 않는다.
표지 세션 이력도 부르는 쪽이 `Sessions` 로 넘긴다(`holder_history.sessions`) — 기계 상태를 여기서 읽지 않는다.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import Callable, NamedTuple, Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import roadmap_model  # noqa: E402
import section6  # noqa: E402
import session_record  # noqa: E402
import team_files  # noqa: E402
import team_layout  # noqa: E402

KIND_SPEC, KIND_PLAN, KIND_FLOW, KIND_SKIP = "spec 승인", "계획 검토", "흐름 승인", "걸음 건너뜀"
KINDS = (KIND_SPEC, KIND_PLAN, KIND_FLOW, KIND_SKIP)
SKIP_LABEL, RETRY_LABEL = "건너뛴다", "다시 시도한다"
PASS_LABELS = {KIND_SPEC: ("승인 — 계획 담당자에게",), KIND_PLAN: ("계획대로 구현한다",),
               KIND_FLOW: ("설계 없이 진행",), KIND_SKIP: (SKIP_LABEL, RETRY_LABEL)}
RECOMMENDED = "(권장)"
RECOMMENDED_TAILS = ("(권장)", "(Recommended)")

PASS, NO_EVIDENCE, MISMATCH, UNCHECKED, STALE = "지남", "근거 없음", "어긋남", "확인 못 함", "낡음"

GATES = {"design": (), "plan": (KIND_SPEC,), "implement": (KIND_SPEC, KIND_PLAN), "review": (KIND_SPEC, KIND_PLAN)}
PLAIN_GATES = (KIND_FLOW,)
RETRY_STOP = 2
GATE_OFF = "사람 줄 대조가 꺼져 있다"
NO_LINE = "줄이 없다"
_HAD, _GOT = "%s 가 있다", "%s 의 받음 줄이 있다"
_AGAIN = "질문 창으로 다시 승인받는다"
_OPEN = "기록의 꼴이 바뀐 것이면 레포 설정 human_gate: 끔 으로 연다"
LATER_ANSWER = "그 머리로 더 뒤에 고른 답이 있다"
NOT_TOUCHED = "은 그 파일을 고친 커밋이 아니다"

RECORD_HEADS = ("## 결정 기록", "## 지휘 기록", "## 미룸", "## 판정", "## 구현 대조")
DEFERRED_HEAD = "### Deferred to plan"

_NUM = r"[1-9][0-9]*"
_LINE_RE = re.compile(
    r"- (?P<kind>%s) · (?P<date>[0-9]{4}-[0-9]{2}-[0-9]{2}) · 「(?P<label>[^」]+)」(?: · (?P<gate>[^·]+?))?"
    r" · (?P<file>[^ ·@]+)@(?P<rev>[0-9a-f]{8})"
    r" · 근거 (?P<session>[A-Za-z0-9_-]{8,}):(?P<entry>[0-9a-f-]{36})#(?P<index>%s)"
    % ("|".join(re.escape(k) for k in KINDS), _NUM))
# 관문 이름 표 — (종류, 정규식 조각). `{plan}` · `{attempt}` 자리는 이름이 담은 수다. 찾기 · 이름 전체 맞추기 · 수 읽기가 모두 이 표에서 선다.
GATE_RETRY = "다시 시도"
_GATE_TABLE = ((KIND_SPEC, re.escape(KIND_SPEC)),
               (KIND_PLAN, re.escape(KIND_PLAN) + " plan {plan}"),
               (GATE_RETRY, re.escape(GATE_RETRY) + " plan {plan} 시도 {attempt}"),
               (GATE_RETRY, re.escape(GATE_RETRY) + " 구현 시도 {attempt}"))
_GATE_FULL = tuple((kind, re.compile(frag.format(plan="(?P<plan>%s)" % _NUM, attempt="(?P<attempt>%s)" % _NUM)))
                   for kind, frag in _GATE_TABLE)
_GATE_NAME_RE = re.compile("|".join(frag.format(plan=_NUM, attempt=_NUM) for _, frag in _GATE_TABLE))


class Gate(NamedTuple):
    kind: str                 # KIND_SPEC · KIND_PLAN · GATE_RETRY
    plan: Optional[int]
    attempt: Optional[int]


def parse_gate(name) -> Optional[Gate]:
    """이름 전체가 관문 이름 넷 가운데 하나일 때만 Gate, 아니면 None."""
    if not isinstance(name, str):
        return None
    for kind, rx in _GATE_FULL:
        m = rx.fullmatch(name)
        if m:
            g = m.groupdict()
            return Gate(kind, int(g["plan"]) if g.get("plan") else None, int(g["attempt"]) if g.get("attempt") else None)
    return None


class Line(NamedTuple):
    kind: str
    date: str
    label: str
    gate: Optional[str]
    file: str
    rev: str
    session: str
    entry: str
    index: int
    raw: str

    @property
    def key(self):
        return "%s#%d" % (self.entry, self.index)

    @property
    def plan(self):
        n = team_layout.plan_number(self.file)
        if n is not None:
            return n
        g = parse_gate(self.gate)
        return g.plan if g else None


class Verdict(NamedTuple):
    verdict: str
    why: str
    line: Optional[Line]
    raw: str


class HistoryUnreadable(Exception):
    """표지 세션 이력을 읽지 못했다 — str(exc) 가 한 줄 사유다."""


class Holder(NamedTuple):
    session: str
    taken: Optional[float]   # 표지를 마지막으로 잡은 때(epoch 초) — 모르면 None. 목록의 차례가 이력의 차례다


MISSING_NOTE = "이 세션의 기록이 없어 보지 못했다 — 세션 %d개 · 닿는 승인 줄 %d개 — 그 줄을 다시 승인받으면 그친다(%s / %s)"
UNLISTED_NOTE = "이 줄을 적은 세션이 표지 세션 이력에 없다 — 보지 못한 세션이 있을 수 있다(%s)"
HELD_SLACK = 60   # 이력의 잡은 때는 분 단위다 — 넘긴 때에 60초를 더해 막는 쪽으로 둔다


class Sessions:
    """한 출력의 표지 세션 이력과 알림. `load` 는 Holder 목록을 내거나 HistoryUnreadable 을 낸다 — 처음 부를 때 한 번만 부른다."""

    def __init__(self, load: Callable[[], list]):
        self._load, self._got = load, None
        self._missing, self._touched, self._unlisted = [], [], []

    def holders(self) -> list:
        if self._got is None:
            try:
                self._got = (list(self._load()), None)
            except HistoryUnreadable as exc:
                self._got = (None, str(exc))
        if self._got[1] is not None:
            raise HistoryUnreadable(self._got[1])
        return list(self._got[0])

    @staticmethod
    def _add(seq: list, item: str) -> None:
        if item not in seq:
            seq.append(item)

    def missing(self, session: str, line: str) -> None:
        self._add(self._missing, session)
        self._add(self._touched, line)

    def unlisted(self, line: str) -> None:
        self._add(self._unlisted, line)

    def notes(self) -> list:
        """그 출력의 알림 글들(`알림:` 머리 없이) — 「기록 없음」 한 줄 · 「이력에 없다」 한 줄, 해당이 없으면 없음."""
        out = []
        if self._missing:
            out.append(MISSING_NOTE % (len(self._missing), len(self._touched), " · ".join(s[:8] for s in self._missing),
                                       ", ".join(self._touched)))
        if self._unlisted:
            out.append(UNLISTED_NOTE % ", ".join(self._unlisted))
        return out


class Scope(NamedTuple):
    git: object
    team: object
    job: str
    tip: str
    lines: tuple = ()
    gate_on: bool = True
    sessions: Optional[Sessions] = None   # None 이면 줄의 세션 기록만 본다


def is_human(raw: str) -> Optional[str]:
    if not isinstance(raw, str):
        return None
    for kind in KINDS:
        if raw.startswith("- " + kind + " · "):
            return kind
    return None


def _file_ok(kind: str, file: str) -> bool:
    if kind == KIND_SPEC:
        return file == team_layout.DESIGN_FILE
    if kind == KIND_PLAN:
        return team_layout.plan_number(file) is not None
    return file == team_layout.INTENT_FILE


def _gate_ok(kind: str, label: str, gate: Optional[str]) -> bool:
    if kind != KIND_SKIP:
        return gate is None
    if gate is None:
        return False
    g = parse_gate(gate)
    if g is None:
        return False
    return g.kind != GATE_RETRY if label == SKIP_LABEL else g.kind == GATE_RETRY


def parse(raw: str) -> Optional[Line]:
    if not isinstance(raw, str) or team_files.decision_problem(raw) is not None:
        return None
    m = _LINE_RE.fullmatch(raw)
    if m is None:
        return None
    kind, label, gate, file = m.group("kind"), m.group("label"), m.group("gate"), m.group("file")
    if label not in PASS_LABELS[kind] or not _file_ok(kind, file) or not _gate_ok(kind, label, gate):
        return None
    return Line(kind, m.group("date"), label, gate, file, m.group("rev"), m.group("session"), m.group("entry"),
                int(m.group("index")), raw)


def render(kind, date, label, file, rev, session, key, gate=None) -> str:
    mid = "" if gate is None else " · " + gate
    return "- %s · %s · 「%s」%s · %s@%s · 근거 %s:%s" % (kind, date, label, mid, file, rev, session, key)


def clean_label(text: str) -> str:
    out = text.strip()
    for tail in RECOMMENDED_TAILS:
        if out.endswith(tail):
            return out[:-len(tail)].rstrip()
    return out


def head(job: str, rev: str, plan: Optional[int] = None) -> str:
    if plan is None:
        return "%s @%s" % (job, rev)
    return "%s plan %d @%s" % (job, plan, rev)


def starts_with_head(question: str, job: str, rev: str, plan: Optional[int] = None) -> bool:
    want = head(job, rev, plan)
    if not isinstance(question, str) or not question.startswith(want):
        return False
    rest = question[len(want):len(want) + 1]
    return rest == "" or rest not in "0123456789abcdef"


def bound_name(kind: str, plan: Optional[int] = None) -> str:
    if kind == KIND_SPEC:
        return team_layout.DESIGN_FILE
    if kind == KIND_PLAN:
        return team_layout.plan_name(plan)
    if kind in (KIND_FLOW, KIND_SKIP):
        return team_layout.INTENT_FILE
    raise ValueError("사람 줄 종류가 아니다: %r" % (kind,))


def gate_name(kind: str, plan: Optional[int] = None) -> str:
    if kind == KIND_SPEC:
        return KIND_SPEC
    if kind == KIND_PLAN:
        return "%s plan %d" % (KIND_PLAN, plan)
    raise ValueError("관문 이름이 있는 종류가 아니다: %r" % (kind,))


def retry_name(plan: Optional[int], attempt: int) -> str:
    if plan is None:
        return "다시 시도 구현 시도 %d" % attempt
    return "다시 시도 plan %d 시도 %d" % (plan, attempt)


def names_gate(text: str, name: str) -> bool:
    if not text or not name:
        return False
    at = text.find(name)
    while at >= 0:
        end = at + len(name)
        if end >= len(text) or not "0" <= text[end] <= "9":
            return True
        at = text.find(name, at + 1)
    return False


def gate_names_in(text: str) -> list:
    """글에 든 건너뜀 · 다시 시도 관문 이름들(처음 나온 차례 · 겹침 없이). 이름 바로 뒤에 숫자가 이어지면 그 이름이 아니다."""
    out = []
    for m in _GATE_NAME_RE.finditer(text if isinstance(text, str) else ""):
        if m.end() < len(text) and "0" <= text[m.end()] <= "9":
            continue
        if m.group(0) not in out:
            out.append(m.group(0))
    return out


def _heading_level(line: str) -> int:
    if line.startswith("### "):
        return 3
    if line.startswith("## "):
        return 2
    if line.startswith("# "):
        return 1
    return 0


def _is_head(line: str, title: str) -> bool:
    """제목이 정확히 title 이다. `## 구현 대조` 만 `## 구현 대조 — <계획 파일 경로>` 꼴도 받는다(설계 §2 「본문」)."""
    if line == title:
        return True
    if not line.startswith(roadmap_model.IMPL_PREFIX) or title != roadmap_model.IMPL_PREFIX[:-3]:
        return False
    path = line[len(roadmap_model.IMPL_PREFIX):]
    return path.endswith(".md") and len(path) > 3 and path.split() == [path]


def _trim_blank_tail(lines: list) -> str:
    end = len(lines)
    while end > 0 and lines[end - 1] == "":
        end -= 1
    return "\n".join(lines[:end])


def _design_body(text: str) -> str:
    spans = section6.fence_spans_in(text)
    out, pos, cut = [], 0, None   # cut: "record"(다음 2단계 제목까지) · "deferred"(다음 1–3단계 제목까지) · None
    for line in text.split("\n"):
        here, pos = pos, pos + len(line) + 1
        fenced = any(a <= here < b for a, b in spans)
        level = 0 if fenced else _heading_level(line)
        # 기록 절은 수준 2 제목에서만 끝난다 — 수준 1 제목은 기록 절 안의 글로 둔다(지금 동작)
        if cut == "record" and level == 2:
            cut = None
        elif cut == "deferred" and 1 <= level <= 3:
            cut = None
        if cut is None and level == 2 and any(_is_head(line, h) for h in RECORD_HEADS):
            cut = "record"
        elif cut is None and level == 3 and _is_head(line, DEFERRED_HEAD):
            cut = "deferred"
        if cut is None:
            out.append(line)
    return _trim_blank_tail(out)


def _intent_body(text: str) -> str:
    lines = text.split("\n")
    last = None
    for i, line in enumerate(lines):
        if line == RECORD_HEADS[0]:
            last = i
    return _trim_blank_tail(lines if last is None else lines[:last])


def body_of(name: str, text: str) -> str:
    if name == team_layout.DESIGN_FILE:
        return _design_body(text)
    if name == team_layout.INTENT_FILE:
        return _intent_body(text)
    return _trim_blank_tail(text.split("\n"))


def _changers(git, tip: str, path: str, *more) -> tuple:
    """(rc, 커밋들 — 새것부터, 표준 오류) — tip 에서 닿는 커밋 가운데 path 나 path 가 링크로 지나는 파일을 고친 것."""
    behind = git.behind(tip, [path])
    if behind is None:
        return 1, [], ""
    rc, out, err = git.run_err("log", *more, "--format=%H", tip, "--", *[":(top,literal)" + p for p in [path, *behind]])
    return rc, [c for c in out.split("\n") if c], err


def version(git, tip: str, path: str) -> Optional[str]:
    name = path.rsplit("/", 1)[-1]
    now = git.blob(tip, path)
    if now is None:
        return None
    rc, commits, err = _changers(git, tip, path)
    if rc != 0:
        if err:   # 빈 글이면 링크를 읽지 못한 것이고 까닭은 이미 남았다
            git.fail("log", rc, err)
        return None
    if not commits:
        return None
    linked = bool(git.behind(tip, [path]))
    want, found = body_of(name, now), commits[0]
    for commit in commits[1:]:
        text = git.blob(commit, path)
        if text is None or body_of(name, text) != want:
            break
        if linked and _changers(git, commit, path, "-1")[1] != [commit]:   # 링크가 되기 전에 가리키는 파일만 고친 커밋은 이 문서의 판이 아니다
            continue
        found = commit
    return found[:8]


def _path_of(scope: Scope, line: Line) -> str:
    if line.kind == KIND_SPEC:
        return scope.team.design(scope.job)
    if line.kind == KIND_PLAN:
        return scope.team.plan(scope.job, line.plan)
    return scope.team.intent(scope.job)


def shape(scope: Scope, raw: str) -> Verdict:
    line = parse(raw)
    if line is None:
        return Verdict(NO_EVIDENCE, "근거 칸이 없거나 줄 꼴이 아니다(옛 줄 · 손으로 쓴 줄)", None, raw)
    path = _path_of(scope, line)
    now = scope.git.blob(scope.tip, path)
    if now is None:
        why = scope.git.why(scope.tip, path)
        return Verdict(UNCHECKED, "%s 을 %s 에서 읽지 못했다%s" % (line.file, scope.tip[:8], " — " + why if why else ""), line, raw)
    commit = scope.git.commit(line.rev)
    then = scope.git.blob(commit, path) if commit else None
    if then is None:
        return Verdict(UNCHECKED, "줄의 판 %s 을 이 레포에서 읽지 못한다 — 질문 창으로 다시 승인받는다" % line.rev, line, raw)
    if body_of(line.file, then) != body_of(line.file, now):
        return Verdict(STALE, "%s 의 본문이 승인한 판 %s 뒤에 바뀌었다 — 달라진 곳을 보이고 다시 승인받는다" % (line.file, line.rev),
                       line, raw)
    return Verdict(PASS, "승인한 판 %s 의 본문과 같다" % line.rev, line, raw)


class Passed(NamedTuple):
    date: str
    skipped: bool   # 건너뜀 줄로 지났다


def _unchecked(line: Line, raw: str, why: str, shape_changed: bool = False) -> Verdict:
    tail = "%s. %s" % (_AGAIN, _OPEN) if shape_changed else _AGAIN
    return Verdict(UNCHECKED, "%s — %s" % (why, tail), line, raw)


def _no_answer(path, line: Line, raw: str) -> Verdict:
    """근거의 `uuid#n` 답이 없을 때 — 그 항목에 질문을 읽지 못한 호출의 결과가 있으면 가를 수 없다(확인 못 함)."""
    try:
        lost = [c for c in session_record.unreadable(path) if c.entry == line.entry]
    except session_record.Unreadable as exc:
        return _unchecked(line, raw, str(exc))
    if lost:
        return _unchecked(line, raw, "근거가 가리키는 질문 창 호출의 질문을 읽지 못했다", True)
    return Verdict(MISMATCH, "근거가 가리키는 질문 창 답이 세션 기록에 없다", line, raw)


def _touched(scope: Scope, line: Line, raw: str) -> Optional[Verdict]:
    """줄의 판 커밋이 그 파일을 고친 커밋인가(K10). 아니면 어긋남, git 이 읽지 못하면 확인 못 함, 맞으면 None."""
    path = _path_of(scope, line)
    commit = scope.git.commit(line.rev)
    rc, got, _err = _changers(scope.git, commit, path, "-1") if commit else (1, [], "")
    if rc != 0:
        return _unchecked(line, raw, "줄의 판 %s 이 %s 을 고쳤는지 git 이 읽지 못했다" % (line.rev, line.file))
    if got != [commit]:
        return Verdict(MISMATCH, "줄의 판 %s %s" % (line.rev, NOT_TOUCHED), line, raw)
    return None


def is_skip_question(ans) -> bool:
    """건너뛰기 · 다시 시도 질문인가 — 꼬리를 뗀 선택지에 통과 라벨(건너뛴다 · 다시 시도한다)이 있는 질문. 선택지를 읽지 못했으면 아니다."""
    options = getattr(ans, "options", None)
    if options is None:
        return False
    return any(clean_label(o) in (SKIP_LABEL, RETRY_LABEL) for o in options)


def _same_question(ans, job: str, line: Line, plan: Optional[int]) -> bool:
    """줄이 가리키는 답과 같은 물음의 답인가(K9). spec 승인 · 계획 검토 줄은 건너뜀 · 다시 시도 라벨을 고른 답과, 그 줄의 관문이 아닌
    관문 이름만 든 건너뛰기 · 다시 시도 질문의 답을 뺀다. 흐름 승인 줄은 든 관문 이름이 다시 시도 구현 시도 뿐인 질문만 뺀다."""
    if not starts_with_head(ans.question, job, line.rev, plan):
        return False
    if line.kind == KIND_SKIP:
        return names_gate(ans.question, line.gate)
    names = gate_names_in(ans.question)
    if line.kind == KIND_FLOW:
        parsed = [parse_gate(n) for n in names]
        return not (names and all(g is not None and g.kind == GATE_RETRY and g.plan is None for g in parsed))
    if clean_label(ans.label) in PASS_LABELS[KIND_SKIP]:
        return False
    return not (names and gate_name(line.kind, plan) not in names and is_skip_question(ans))


def _later(scope: Scope, line: Line, raw: str, after: list, plan: Optional[int]) -> Optional[Verdict]:
    """근거보다 뒤에 같은 물음의 사람 답이 라벨을 바꿨으면 어긋남, 사람인지 모르면 확인 못 함, 아니면 None(K9)."""
    for ans in after:
        if ans.who == session_record.NOT_HUMAN or not _same_question(ans, scope.job, line, plan):
            continue
        if ans.who == session_record.UNKNOWN:
            return _unchecked(line, raw, ans.why, True)
        picked = clean_label(ans.label)
        if picked != line.label:
            return Verdict(MISMATCH, "%s(「%s」) — 다시 묻고 가장 뒤 답으로 적는다" % (LATER_ANSWER, picked), line, raw)
    return None


def _ended(holders: list, session: str, when: Optional[int]) -> bool:
    """그 줄에 대해 끝난 세션인가 — 그 세션의 잡은 때가 있고, 이력에서 바로 다음 줄의 잡은 때 + 60초가 줄의 답 시각 이하다.
    같은 세션이 여러 줄이면 마지막 줄로 본다(다시 잡았으면 끝나지 않았다)."""
    at = max((i for i, h in enumerate(holders) if h.session == session), default=None)
    if at is None or when is None or at + 1 >= len(holders):
        return False
    mine, after = holders[at].taken, holders[at + 1].taken
    return mine is not None and after is not None and after + HELD_SLACK <= when


def _by_time(ans) -> tuple:
    when = session_record.epoch(ans.when)
    return (when is None, when or 0)


def _shown(job: str, line: Line) -> str:
    """알림에 싣는 줄의 꼴 — 계획 승인 줄은 계획 번호와 함께(판이 같은 두 계획의 줄을 가른다), 번호를 읽지 못한 줄과 그 밖은 `<종류> <과제>@<판>`."""
    n = line.plan if line.kind == KIND_PLAN else None
    return "%s %s%s@%s" % (line.kind, job, " 계획 %d" % n if n is not None else "", line.rev)


def _other_sessions(scope: Scope, line: Line, raw: str, found: list, at: int, plan: Optional[int]) -> Optional[Verdict]:
    """표지 세션 이력의 다른 세션 기록에서 줄의 답보다 시각이 뒤인 같은 물음의 답을 함께 센다(설계 §2.2)."""
    box = scope.sessions
    try:
        holders = box.holders()
    except HistoryUnreadable as exc:
        return Verdict(UNCHECKED, "표지 세션 이력을 읽지 못했다 — %s" % exc, line, raw)
    shown = _shown(scope.job, line)
    if all(h.session != line.session for h in holders):
        box.unlisted(shown)
    when = session_record.epoch(found[at].when)
    keys, done, more = {a.key for a in found}, {line.session}, []
    for h in holders:
        if h.session in done:
            continue
        done.add(h.session)
        try:
            got = session_record.answers(session_record.locate(h.session))
        except session_record.Missing:
            if not _ended(holders, h.session, when):
                box.missing(h.session, shown)
            continue
        except session_record.Unreadable as exc:
            return Verdict(UNCHECKED, "표지 세션 %s 의 기록을 읽지 못했다 — %s" % (h.session[:8], exc), line, raw)
        for ans in got:
            if ans.key in keys:   # 이어받은 세션이 복사한 항목 — 한 번만 센다
                continue
            keys.add(ans.key)
            t = session_record.epoch(ans.when)
            if t is None or when is None or t >= when:   # 같은 초는 뒤로 센다 · 시각을 읽지 못한 답은 남긴다
                more.append(ans)
    return _later(scope, line, raw, sorted(found[at + 1:] + more, key=_by_time), plan)


def match(scope: Scope, raw: str) -> Verdict:
    """대조 판정 — 꼴 판정을 지난 줄을 근거 칸이 가리키는 질문 창 답과 견준다. 날짜는 견주지 않는다(J28)."""
    first = shape(scope, raw)
    if first.verdict != PASS:
        return first
    line = first.line
    touched = _touched(scope, line, raw)
    if touched is not None:
        return touched
    try:
        path = session_record.locate(line.session)
        found = session_record.answers(path)
    except session_record.Unreadable as exc:
        return _unchecked(line, raw, str(exc))
    at = next((i for i, a in enumerate(found) if a.key == line.key), None)
    if at is None:
        return _no_answer(path, line, raw)
    ans = found[at]
    if ans.who == session_record.UNKNOWN:
        return _unchecked(line, raw, ans.why, True)
    if ans.who != session_record.HUMAN:
        return Verdict(MISMATCH, ans.why or "사람이 질문 창에서 고른 답이 아니다", line, raw)
    plan = line.plan if line.kind == KIND_PLAN else None
    if not starts_with_head(ans.question, scope.job, line.rev, plan):
        return Verdict(MISMATCH, "그 질문은 머리 %s 로 시작하지 않는다" % head(scope.job, line.rev, plan), line, raw)
    picked = clean_label(ans.label)
    if picked != line.label:
        return Verdict(MISMATCH, "사람이 고른 라벨은 「%s」 이다" % picked, line, raw)
    if line.kind == KIND_SKIP and not names_gate(ans.question, line.gate):
        return Verdict(MISMATCH, "그 질문에 관문 이름 %s 이 없다" % line.gate, line, raw)
    named = gate_names_in(ans.question) if line.kind == KIND_SKIP else []
    if len(named) > 1:   # 질문 하나가 관문 하나만 가리킨다 — 한 번의 답으로 묻지 않은 관문의 줄을 지어내지 못하게
        return Verdict(MISMATCH, "그 질문에 관문 이름이 둘 이상 있다(%s) — 관문마다 따로 묻는다" % " · ".join(named), line, raw)
    later = _later(scope, line, raw, found[at + 1:], plan)
    if later is None and scope.sessions is not None:
        later = _other_sessions(scope, line, raw, found, at, plan)
    if later is not None:
        return later
    for other in scope.lines:
        twin = parse(other) if other != raw else None
        if twin is not None and twin.key == line.key:   # 세션이 달라도 같은 답이다(J3)
            return Verdict(MISMATCH, "같은 답을 근거로 쓴 줄이 또 있다", line, raw)
    return Verdict(PASS, "질문 창 답 %s:%s 과 맞는다" % (line.session, line.key), line, raw)


def needed(stage: str, plan: Optional[int], plain: bool) -> list:
    """관문 표 — [(종류, 계획 | None), …]. 설계 없는 흐름이면 어느 단계든 흐름 승인 하나."""
    if plain:
        return [(k, None) for k in PLAIN_GATES]
    return [(k, plan if k == KIND_PLAN else None) for k in GATES[stage]]


def _skip_gate(kind: str, plan: Optional[int]) -> Optional[str]:
    if kind == KIND_SPEC or (kind == KIND_PLAN and plan is not None):
        return gate_name(kind, plan)
    return None


def _dated(raw, kind: str) -> Optional[str]:
    """`- <종류> · <YYYY-MM-DD> · ` 로 시작하는 줄이면 그 날짜, 아니면 None."""
    prefix = "- %s · " % kind
    if not isinstance(raw, str) or not raw.startswith(prefix):
        return None
    rest = raw[len(prefix):]
    if re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", rest[:10]) is None or not rest[10:].startswith(" · "):
        return None
    return rest[:10]


def _names_skip(raw, name: str) -> bool:
    return isinstance(raw, str) and raw.startswith("- %s · " % KIND_SKIP) and names_gate(raw, name)


def _passed_off(scope: Scope, kind: str, plan: Optional[int]) -> tuple:
    """관문이 꺼졌을 때(J9) — 줄이 있는지만 본다. 세션 기록도 판도 보지 않는다."""
    why = NO_LINE
    if kind == KIND_SPEC:
        try:
            date = roadmap_model.approval_in(list(scope.lines))
        except roadmap_model.FormatError as exc:
            date, why = None, "%s — %s" % (MISMATCH, exc)
        if date:
            return Passed(date, False), None
    else:
        for raw in scope.lines:
            date = _dated(raw, kind)
            if date:
                return Passed(date, False), None
    name = _skip_gate(kind, plan)
    for raw in scope.lines if name is not None else ():
        if _names_skip(raw, name):
            return Passed(_dated(raw, KIND_SKIP) or "", True), None
    return None, why


def passed(scope: Scope, kind: str, plan: Optional[int], deep: bool) -> tuple:
    """관문 하나 — (Passed | None, 사유 | None). deep 이 참이면 대조 판정, 거짓이면 꼴 판정으로 본다."""
    if not scope.gate_on:
        return _passed_off(scope, kind, plan)
    judge = match if deep else shape
    last = None
    for raw in scope.lines:
        if is_human(raw) != kind:
            continue
        line = parse(raw)
        if kind == KIND_PLAN and line is not None and line.plan != plan:
            continue
        got = judge(scope, raw)
        if got.verdict == PASS:
            return Passed(got.line.date, False), None
        last = got
    name, last_skip = _skip_gate(kind, plan), None
    for raw in scope.lines if name is not None else ():
        skip = parse(raw) if is_human(raw) == KIND_SKIP else None
        if skip is None or skip.gate != name:
            continue
        got = judge(scope, raw)
        if got.verdict == PASS:
            return Passed(skip.date, True), None
        last_skip = got
    last = last or last_skip   # 그 관문의 건너뜀 줄만 있고 지나지 못했으면 그 판정을 낸다 — 「줄이 없다」 로 감추지 않는다
    if last is None:
        return None, NO_LINE
    return None, "%s — %s" % (last.verdict, last.why)


def missing(scope: Scope, stage: str, plan: Optional[int], plain: bool, deep: bool) -> list:
    """지나지 못한 관문마다 사유 한 줄 — 관문 표의 차례."""
    out = []
    for kind, n in needed(stage, plan, plain):
        got, why = passed(scope, kind, n, deep)
        if got is not None:
            continue
        where = "" if n is None else "(계획 %d)" % n
        if why == NO_LINE:
            out.append("`%s` 줄이 없다%s — %s" % (kind, where, _write_hint(scope, kind, False)))
            continue
        text = "`%s` 줄이 지나지 못했다%s: %s" % (kind, where, why)
        if why.startswith(NO_EVIDENCE + " — ") or why.startswith(MISMATCH + " — "):
            text += " — " + _write_hint(scope, kind, True)
        out.append(text)
    return out


def _write_hint(scope: Scope, kind: str, again: bool) -> str:
    """줄을 (다시) 적는 길. 켜져 있으면 질문 창 답에서만(`record --human`), 꺼져 있으면 글로(§8 — 설계 승인은 옛 방식,
    나머지 종류는 `record --line`)."""
    verb = "다시 적는다" if again else "적는다"
    at = scope.team.intent(scope.job)   # 과제 폴더 안 경로면 record 가 그 과제의 INTENT.md 에 쓴다
    if scope.gate_on:
        return "질문 창으로 승인받고 `conductor_ledger.py record --human \"%s\"` 로 %s" % (kind, verb)
    if kind == KIND_SPEC:
        how = "`conductor_ledger.py record --spec %s --approval --date <YYYY-MM-DD> --choice \"<고른 글>\"`" % at
    else:
        how = "`conductor_ledger.py record --spec %s --line \"%s · <YYYY-MM-DD> · 「<고른 글>」\"`" % (at, kind)
    return "%s — 글로 %s: %s" % (GATE_OFF, verb, how)


def retry_open(scope: Scope, plan: Optional[int], attempt: int, deep: bool) -> bool:
    """그 시도를 푸는 산 `걸음 건너뜀` 줄(다시 시도)이 있는가."""
    name = retry_name(plan, attempt)
    if not scope.gate_on:
        return any(_names_skip(raw, name) for raw in scope.lines)
    judge = match if deep else shape
    for raw in scope.lines:
        skip = parse(raw) if is_human(raw) == KIND_SKIP else None
        if skip is not None and skip.gate == name and judge(scope, raw).verdict == PASS:
            return True
    return False


def collect(git, team, job: str, tips, names: Optional[dict] = None) -> tuple:
    """(겹침 없는 결정 기록 줄들 — 처음 나온 차례, 알림 줄들). 끝마다 그 과제 INTENT.md 의 결정 기록 줄을 한 번씩 읽는다.
    names 는 {커밋: 브랜치 이름} — 이름을 아는 끝의 알림은 `<브랜치 이름>(<커밋 앞 여덟 자>)` 로, 모르는 끝은 커밋 앞 여덟 자로 가리킨다."""
    path = team.intent(job)
    lines, seen, notes, done = [], set(), [], set()
    for tip in tips:
        if tip in done:
            continue
        done.add(tip)
        name = (names or {}).get(tip)
        where = "%s(%s)" % (name, tip[:8]) if name else tip[:8]
        text = git.blob(tip, path)
        if text is None:
            if not git.absent(tip, path):
                why = git.why(tip, path)
                notes.append("%s 의 결정 기록을 읽지 못했다 — %s" % (where, "%s: %s" % (team_layout.INTENT_FILE, why) if why else
                                                          "git 이 %s 를 읽지 못했다" % team_layout.INTENT_FILE))
            continue
        try:
            found = team_files.decision_lines(text)
        except roadmap_model.FormatError as exc:
            notes.append("%s 의 결정 기록을 읽지 못했다 — %s" % (where, exc))
            continue
        for one in found:
            if one not in seen:
                seen.add(one)
                lines.append(one)
    return tuple(lines), notes


def expected(plain: bool, plan_files: list, result_names: list, received_names: list) -> list:
    """자취로 볼 때 있어야 하는 사람 줄(J24) — [(종류, 계획 | None, 자취 글), …]. 차례는 spec 승인 · 계획 검토(계획 번호 차례).

    받음 줄은 그 결과 파일과 같이 단계로 가른다 — 관문 표(§3)로 볼 때 그 결과가 지나야 했던 관문만 있어야 한다.
    """
    named = [(_HAD % n, team_layout.parse_result_name(n)) for n in sorted(result_names)] \
        + [(_GOT % n, team_layout.parse_result_name(n)) for n in received_names]
    traces = [(text, r) for text, r in named if r is not None]
    if plain:
        return [(KIND_FLOW, None, traces[0][0])] if traces else []
    out = []
    spec = [_HAD % n for n in sorted(plan_files)] + [text for text, r in traces if r[0] in team_layout.PLANNED_STAGES]
    if spec:
        out.append((KIND_SPEC, None, spec[0]))
    built = team_layout.PLANNED_STAGES[1:]
    for n in sorted({r[1] for _, r in traces if r[0] in built and r[1] is not None}):
        out.append((KIND_PLAN, n, next(text for text, r in traces if r[0] in built and r[1] == n)))
    return out
