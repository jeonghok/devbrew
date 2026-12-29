#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""roadmap_render.py — 분해안 표 · 로드맵 블록 · 에픽 묶음 · 로드맵의 글을 만든다. 파일을 쓰지 않는다.

`roadmap_write.py` 가 부른다. 로드맵 블록과 묶음의 칸이 무엇이고 누가 쓰는지는 `references/roadmap-ontology.md`, team 형식의
파일 꼴은 `references/team-files.md` 에 있다. 블록의 종류(묶음 · 브랜치 · 결정)마다의 필수 · 금지 칸과 로드맵 해석 · 번호 문법 · 절 읽기는 `roadmap_model.py`,
§6 경계는 `section6.py` 의 것을 쓴다.
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import section6  # noqa: E402
import brief_body  # noqa: E402
import team_files  # noqa: E402
import team_layout  # noqa: E402
from brief_body import section4_items  # noqa: E402
from roadmap_model import (  # noqa: E402
    BLOCK_ID_RE, EXTRA_FIELDS, KEY_RE, RC_RE, RISK_LINE_RE, FormatError, brief_risk_numbers, brief_section, brief_universe, bundle_ids, section5_lines,
    field_text, id_sort_key, is_quote, is_team, parse_ids, parse_roadmap, section_body)

TABLE_HEADING = "## 분해안"
COLUMNS = ("번호", "이름", "종류", "의도", "범위", "의존", "브랜치", "경로 예약", "배정 번호", "받는 것", "넘기는 것")
EXTRA_COLUMNS = EXTRA_FIELDS
TEAM_COLUMN = "지시 원문 범위"   # team 형식 표의 마지막 칸 — 묶음 행은 원자료 줄 범위, 결정 행은 「없음」
SCOPE_RE = team_files.SCOPE_RE
KIND_BUNDLE, KIND_BRANCH, KIND_DECISION = "bundle", "branch", "decision"
TEMPLATE = Path(__file__).resolve().parent.parent / "templates" / "roadmap-template.md"
C_LINE_RE = re.compile(r"- \S+ (?:confirmed|provisional) \*\*([CD]\d+)\*\* — ")
PLACEHOLDER_RE = re.compile(r"\{\{([A-Z_]+)\}\}")


class TableError(ValueError):
    """분해안 표 · 묶음을 만들 수 없다 — 사유를 그대로 사용자에게 보인다."""


@dataclass
class Row:
    id: str
    title: str
    kind: str          # bundle · branch · decision
    spec: str          # branch 일 때 설계문서 경로, 아니면 ""
    intent: str
    scope: str
    deps: str          # 로드맵 `의존:` 값 그대로
    branch: str        # decision 이면 "없음"
    reserved: str      # 로드맵 `경로 예약:` 값 그대로
    ids: list = field(default_factory=list)   # 칸에 적힌 순서 그대로
    receives: str = "없음"
    gives: str = "없음"
    extras: dict = field(default_factory=dict)   # 선택 칸 — 크기 · 병렬 · 순서 이유 · 근거 · 흐름 · 산출물
    ranges: list = field(default_factory=list)   # team 형식의 지시 원문 범위 [(첫 줄, 끝 줄)]

    def kind_cell(self) -> str:
        if self.kind == KIND_BUNDLE:
            return "묶음"
        if self.kind == KIND_DECISION:
            return "결정"
        return "브랜치 " + self.spec


def _is_s(token: str) -> bool:
    return token.startswith("S") and token[1:].isdigit()


# ── 분해안 표 ────────────────────────────────────────────────────────────────

def _split_row(line: str) -> list:
    line = line.strip()
    if not (line.startswith("|") and line.endswith("|")):
        raise TableError("표 행이 | 로 시작하고 끝나지 않는다: %r" % line)
    body, cells, cur, i = line[1:-1], [], [], 0
    while i < len(body):
        if body[i] == "\\" and body[i + 1:i + 2] == "|":
            cur.append("|")
            i += 2
            continue
        if body[i] == "|":
            cells.append("".join(cur).strip())
            cur = []
        else:
            cur.append(body[i])
        i += 1
    cells.append("".join(cur).strip())
    return cells


def _row(c: list, line: str) -> Row:
    rid, title, kind_cell, intent, scope, deps, branch, reserved, ids_cell, recv, give = c[:len(COLUMNS)]
    extras = dict((k, v) for k, v in zip(EXTRA_COLUMNS, c[len(COLUMNS):]) if v != "없음")
    if any(not v for v in c):
        raise TableError("빈 칸이 있다 — 없으면 「없음」이라 쓴다: %r" % line)
    if not BLOCK_ID_RE.fullmatch(rid):
        raise TableError("에픽 번호 %r 가 `<대문자><숫자>[소문자]` 가 아니다" % rid)
    if kind_cell == "묶음":
        kind, spec = KIND_BUNDLE, ""
    elif kind_cell == "결정":
        kind, spec = KIND_DECISION, ""
    elif kind_cell.startswith("브랜치 ") and kind_cell[len("브랜치 "):].strip():
        kind, spec = KIND_BRANCH, kind_cell[len("브랜치 "):].strip()
    else:
        raise TableError("%s: 종류는 「묶음」 · 「브랜치 <설계문서 경로>」 · 「결정」 중 하나다: %r" % (rid, kind_cell))
    if (kind == KIND_DECISION) != (branch == "없음"):
        raise TableError("%s: 브랜치 칸은 결정 블록만 「없음」이다" % rid)
    try:
        ids = parse_ids(ids_cell)
    except FormatError as exc:
        raise TableError("%s: 배정 번호 — %s" % (rid, exc))
    if kind != KIND_BUNDLE:
        n_s = sum(1 for t in ids if _is_s(t))
        if n_s == 0 or n_s == len(ids):
            raise TableError("%s: 묶음 없는 블록은 발화(S) 번호와 그 밖의 번호가 하나 이상씩 있어야 한다" % rid)
    return Row(rid, title, kind, spec, intent, scope, deps, branch, reserved, ids, recv, give, extras)


def _team_ranges(row: Row, cell: str) -> list:
    """team 표의 지시 원문 범위 칸 — 묶음 행은 줄 범위, 결정 행은 「없음」, 브랜치 행은 받지 않는다."""
    if row.kind == KIND_BRANCH:
        raise TableError("%s: team 형식에서는 브랜치 블록을 쓰지 않는다" % row.id)
    if row.kind == KIND_DECISION:
        if cell != "없음":
            raise TableError("%s: 지시 원문 범위 — 결정 행은 「없음」이다: %r" % (row.id, cell))
        return []
    try:
        return team_files.parse_ranges(cell)
    except ValueError as exc:
        raise TableError("%s: 지시 원문 범위 — %s" % (row.id, exc))


def parse_table(text: str, layout=None) -> list:
    team = layout == team_layout.LAYOUT_TEAM
    tail = (TEAM_COLUMN,) if team else ()
    try:
        body = section_body(text, TABLE_HEADING)
    except FormatError as exc:
        raise TableError(str(exc))
    if body is None:
        raise TableError("`%s` 절이 없다" % TABLE_HEADING)
    lines = [l for l in body.splitlines() if l.strip().startswith("|")]
    if len(lines) < 3:
        raise TableError("분해안 표가 없거나 에픽 행이 없다")
    head = _split_row(lines[0])
    if head == list(COLUMNS + tail):
        width = len(COLUMNS) + len(tail)
    elif head == list(COLUMNS + EXTRA_COLUMNS + tail):
        width = len(COLUMNS) + len(EXTRA_COLUMNS) + len(tail)
    elif team:
        raise TableError("team 형식 분해안 표 머리가 칸 열하나(%s) 또는 그 뒤에 선택 칸 여섯(%s)을 더한 열일곱의 끝에 「%s」 칸을 "
                         "더한 것이 아니다" % (" · ".join(COLUMNS), " · ".join(EXTRA_COLUMNS), TEAM_COLUMN))
    else:
        raise TableError("분해안 표 머리가 칸 열하나(%s) 또는 그 뒤에 선택 칸 여섯(%s)을 더한 열일곱이 아니다"
                         % (" · ".join(COLUMNS), " · ".join(EXTRA_COLUMNS)))
    sep = _split_row(lines[1])
    if len(sep) != width or not all(c.count("-") >= 3 and set(c) <= set("-:") for c in sep):
        raise TableError("분해안 표 구분 행의 칸 수가 머리와 다르다")
    rows, seen = [], set()
    for line in lines[2:]:
        cells = _split_row(line)
        if len(cells) != width:
            raise TableError("분해안 표 행의 칸 수가 머리와 다르다: %r" % line)
        row = _row(cells[:width - len(tail)], line)
        if team:
            row.ranges = _team_ranges(row, cells[-1])
        if row.id in seen:
            raise TableError("에픽 번호 %s 가 두 번 있다" % row.id)
        seen.add(row.id)
        rows.append(row)
    return rows


def format_table(rows: list, layout=None) -> str:
    team = layout == team_layout.LAYOUT_TEAM
    wide = any(r.extras for r in rows)
    cols = COLUMNS + (EXTRA_COLUMNS if wide else ()) + ((TEAM_COLUMN,) if team else ())
    out = [TABLE_HEADING, "", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for r in rows:
        cells = [r.id, r.title, r.kind_cell(), r.intent, r.scope, r.deps, r.branch, r.reserved,
                 " · ".join(r.ids), r.receives, r.gives]
        if wide:
            cells += [r.extras.get(k, "없음") for k in EXTRA_COLUMNS]
        if team:
            cells.append(team_files.format_ranges(r.ranges) or "없음")
        out.append("| " + " | ".join(c.replace("|", "\\|") for c in cells) + " |")
    return "\n".join(out) + "\n"


def _team_bundle_row(b: dict, read_bundle) -> tuple:
    """team 묶음 블록 → (ids, 받는 것, 넘기는 것, 범위). 번호 파일은 블록의 묶음 값, 범위는 그 과제의 INTENT.md 에서 읽는다."""
    text = read_bundle(b["fields"]["묶음"])
    if text is None:
        raise TableError("%s 번호 파일을 읽지 못했다: %s" % (b["id"], b["fields"]["묶음"]))
    try:
        ids = bundle_ids(text)
        receives, gives = team_files.sources_interface(text)
    except FormatError as exc:
        raise TableError("%s 번호 파일 — %s" % (b["id"], exc))
    intent_rel = team_layout.intent_rel(b["id"])
    intent = read_bundle(intent_rel)
    if intent is None:
        raise TableError("%s 의 INTENT.md 를 읽지 못했다: %s" % (b["id"], intent_rel))
    try:
        ranges = team_files.intent_ranges(intent)
    except FormatError as exc:
        raise TableError("%s 의 INTENT.md — %s" % (b["id"], exc))
    return ids, receives, gives, ranges


def extract_rows(roadmap_text: str, read_bundle) -> list:
    """로드맵 블록과 묶음(frontmatter ids · §7)에서 분해안 표를 거꾸로 뽑는다. team 형식이면 묶음 블록의 번호 ·
    인터페이스는 번호 파일에서, 지시 원문 범위는 그 과제의 INTENT.md 에서 읽는다."""
    meta, blocks, _records, _risks, errors = parse_roadmap(roadmap_text)
    if errors:
        raise TableError("로드맵 형식 깨짐 — " + " · ".join(errors))
    team = is_team(meta)
    rows = []
    for b in blocks:
        f = b["fields"]

        def t(key, f=f):
            return field_text(f[key])
        extras = dict((k, v) for k in EXTRA_COLUMNS if k in f for v in [field_text(f[k])] if v != "없음")
        if b["kind"] == "bundle" and team:
            ids, receives, gives, ranges = _team_bundle_row(b, read_bundle)
            rows.append(Row(b["id"], b["title"], KIND_BUNDLE, "", t("의도"), scope_text(f["범위"]), t("의존"),
                            t("브랜치"), t("경로 예약"), ids, receives, gives, extras, ranges))
            continue
        if b["kind"] == "bundle":
            if f["묶음"] != b["id"] + ".md":
                raise TableError("%s: 묶음 이름이 `%s.md` 가 아니다" % (b["id"], b["id"]))
            text = read_bundle(f["묶음"])
            if text is None:
                raise TableError("%s 묶음을 읽지 못했다: %s" % (b["id"], f["묶음"]))
            try:
                ids = bundle_ids(text)
                s7 = section_body(text, "## 7.") or ""
            except FormatError as exc:
                raise TableError("%s 묶음 — %s" % (b["id"], exc))
            got = {}
            for line in s7.splitlines():
                for key in ("받는 것", "넘기는 것"):
                    if line.startswith("- %s: " % key):
                        got[key] = line[len("- %s: " % key):]
            if len(got) != 2:
                raise TableError("%s 묶음 §7 에 받는 것 · 넘기는 것 줄이 없다" % b["id"])
            rows.append(Row(b["id"], b["title"], KIND_BUNDLE, "", t("의도"), scope_text(f["범위"]), t("의존"),
                            t("브랜치"), t("경로 예약"), ids, got["받는 것"], got["넘기는 것"], extras))
            continue
        try:
            ids = parse_ids(f["발화"]) + parse_ids(f["항목"])
        except FormatError as exc:
            raise TableError("%s: %s" % (b["id"], exc))
        kind = KIND_BRANCH if b["kind"] == "branch" else KIND_DECISION
        rows.append(Row(b["id"], b["title"], kind, f.get("spec", ""), t("의도"), scope_text(f["범위"]), t("의존"),
                        t("브랜치") if "브랜치" in f else "없음", t("경로 예약"), extras=extras, ids=ids))
    return rows


# ── brief 색인 ───────────────────────────────────────────────────────────────

@dataclass
class BriefIndex:
    lines: dict      # 번호 → brief 줄(§2 C · D · §0 OQ(해결된 것은 §3) · §4 «key» · RC) — RC · ST 의 §5 줄들은 `s5`
    k_lines: dict    # K<n> → "- K<n> — <brief §5 위험 줄 원문>"
    goal: str        # brief §1 본문
    s6: str          # brief §6 본문 + 빈 줄 + audit §6 중 brief §6 에 없는 S<n> 항목
    k_by_order: bool = False   # brief §5 위험 줄에 K 번호가 없어 줄 순서로 매겼다
    s5: dict = field(default_factory=dict)   # RC · ST 번호 → 그 번호가 나오는 brief §5 줄들(`roadmap_model.section5_lines`)


def _body(text: str, heading: str) -> str:
    """brief 절 본문 — `## <n>.` 머리 문자열에서 번호를 받아 `roadmap_model.brief_section`(게이트와 같은 경계)으로 읽는다."""
    return brief_section(text, heading[3:].rstrip("."))


def _s6_ids(body: str) -> set:
    return {sid for _n, sid, _r in brief_body.anchor_lines(body)[0]}


def _merge_s6(b6: str, a6: str) -> str:
    """payload §6 을 먼저 싣고, audit §6 항목(앵커 줄부터 다음 앵커 줄 앞까지)은 그 S<n> 이 payload §6 에 없는
    것만 더한다 — payload §6 이 S1~Sn 전량인 brief 에서 audit 의 같은 글 사본을 두 번 싣지 않는다. 겹치는
    앵커가 없으면(payload §6 = S1 인 brief) 두 본문을 그대로 잇는다."""
    have = _s6_ids(b6)
    ok6, bad6 = brief_body.anchor_lines(a6)
    if bad6:
        raise FormatError("audit §6 에 문법 밖 앵커 줄이 있어 합칠 수 없다(%s)" % ", ".join("%d번째 줄 %s" % t for t in bad6[:5]))
    starts = {n: sid for n, sid, _r in ok6}
    head, entries, cur = [], [], None
    for n, line in enumerate(brief_body.split_lines(a6, keepends=True), 1):
        if n in starts:
            cur = (starts[n], [line])
            entries.append(cur)
        elif cur is None:
            head.append(line)
        else:
            cur[1].append(line)
    kept = [e for e in entries if e[0] not in have]
    if len(kept) == len(entries):
        return b6.rstrip("\n") + "\n\n" + a6
    extra = "".join(head) + "".join("".join(lines) for _sid, lines in kept) if kept else ""
    return b6.rstrip("\n") + "\n\n" + extra


def _section4_index(brief: str) -> dict:
    """§4 «key» → 그 key 가 머리 줄에 있는 항목(머리 줄 + 들여쓴 본문 줄). 항목 규칙은 게이트의
    `brief_body.section4_items` 하나다. 본문 줄에만 있는 key 는 그 항목으로 간다. 항목 밖 줄의 key 는 세지 않는다.
    머리 줄과 본문 줄은 원문의 들여쓰기 그대로 싣는다 — `section4_items` 는 앞뒤 공백을 걷어 내므로 원래 줄을 차례로 찾는다."""
    out = {}
    s4 = _body(brief, "## 4.")
    raw = iter(brief_body.split_lines(brief_body.FENCE_RE.sub("", s4)))   # `section4_items` 가 읽는 줄과 같다

    def original(stripped):
        return next(line for line in raw if line.strip() == stripped).rstrip()

    items = []
    for head, body in section4_items(s4):
        first = original(head)   # 머리 줄을 지나야 항목 밖의 같은 글 줄을 본문으로 잡지 않는다
        items.append((head, "\n".join([first] + [original(b) for b in body]), body))
    for head, text, _body_lines in items:
        for key in KEY_RE.findall(head) + RC_RE.findall(head):
            out[key] = text
    for _head, text, body in items:
        for key in KEY_RE.findall("\n".join(body)):
            out.setdefault(key, text)
    return out


def index_brief(brief: str, audit: str) -> BriefIndex:
    _non_s, _s_ids, k_expected = brief_universe(brief, audit)
    lines = {}
    for line in brief_body.split_lines(_body(brief, "## 2.")):
        m = C_LINE_RE.match(line)
        if m:
            lines[m.group(1)] = line
    for oq, line in brief_body.decision_entries(_body(brief, "## 0."))[0]:   # brief_universe 와 같은 판독
        if oq:
            lines[oq] = line
    for oq, line in brief_body.decision_entries(_body(brief, "## 3."))[0]:
        if oq and "[해결" in line:   # 해결된 질문의 답은 §3 의 줄에만 있다
            lines[oq] = line
    lines.update(_section4_index(brief))
    found = brief_body.audit_subset_problems(audit)   # 방어층 — brief_universe 가 먼저 같은 검사를 하지만 이 함수가 따로 불려도 막는다
    if found:
        raise FormatError("audit 에 읽는 쪽마다 다르게 읽히는 글이 있어 합칠 수 없다(%s)" % found[0][1])
    b6, a6 = section6.body(brief), section6.body(audit)
    if b6 is None or a6 is None:
        raise FormatError("brief 또는 audit 의 §6 을 하나로 읽을 수 없다")
    return BriefIndex(lines, {k: "- %s — %s" % (k, text) for k, text in k_expected},
                      _body(brief, "## 1."), _merge_s6(b6, a6), k_by_order=brief_risk_numbers(_body(brief, "## 5."))[1],
                      s5=section5_lines(_body(brief, "## 5.")))


# ── 블록 · 묶음 · 로드맵 ─────────────────────────────────────────────────────

def scope_lines(scope: str) -> list:
    """표 칸 「한다 X / 안 한다 Y」 → `- 범위:` 와 하위 항목 둘. 그 꼴이 아니면 한 줄 그대로."""
    m = SCOPE_RE.fullmatch(scope)
    if not m:
        return ["- 범위: " + scope]
    return ["- 범위:", "  - 한다: " + m.group(1), "  - 안 한다: " + m.group(2)]


def scope_text(value) -> str:
    """로드맵 범위 칸 → 표 칸. 하위 항목은 「한다: …」 · 「안 한다: …」 만이고 둘 다 있어야 한다."""
    if isinstance(value, str):
        return value
    do = [i[len("한다: "):] for i in value if i.startswith("한다: ")]
    dont = [i[len("안 한다: "):] for i in value if i.startswith("안 한다: ")]
    if len(do) + len(dont) != len(value) or not do or not dont:
        raise TableError("범위 하위 항목은 「한다: …」 · 「안 한다: …」 뿐이고 둘 다 있어야 한다: %r" % value)
    return "한다 %s / 안 한다 %s" % (" · ".join(do), " · ".join(dont))


def render_block(r: Row, layout=None) -> str:
    bundle = team_layout.sources_rel(r.id) if layout == team_layout.LAYOUT_TEAM else r.id + ".md"
    lines = ["### %s — %s" % (r.id, r.title), "- 의도: " + r.intent] + scope_lines(r.scope) + [
        "- 의존: " + r.deps,
        "- 완료: 결정 기록" if r.kind == KIND_DECISION else "- 브랜치: " + r.branch,
        "- 묶음: " + (bundle if r.kind == KIND_BUNDLE else "없음"),
        "- 경로 예약: " + r.reserved]
    if r.kind == KIND_BRANCH:
        lines.append("- spec: " + r.spec)
    if r.kind != KIND_BUNDLE:
        lines.append("- 발화: " + " · ".join(t for t in r.ids if _is_s(t)))
        lines.append("- 항목: " + " · ".join(t for t in r.ids if not _is_s(t)))
    lines += ["- %s: %s" % (k, r.extras[k]) for k in EXTRA_COLUMNS if k in r.extras]
    return "\n".join(lines) + "\n"


BUNDLE_FORMAT = (
    "---\ntype: epic-bundle\nepic: %s\nroadmap: %s\nsource_brief: %s\nids: [%s]\n---\n\n"
    "# %s — %s · 에픽 묶음\n\n"
    "## 0. 역참조\n\n"
    "- 원본 brief: `%s` (audit `%s`)\n"
    "- 로드맵: `%s` 의 `### %s` 블록\n"
    "- 이 에픽의 설계문서는 frontmatter `source_intent:` 에 이 묶음 경로를, `roadmap:` 에 로드맵 경로를 적고, "
    "본문 `## 번호 대조` 표(칸: 번호 · 반영/기각 · 자리 또는 이유)에 위 `ids` 전부를 싣는다.\n\n"
    "## 1. Goal · Non-goal\n\n### 이 에픽의 Goal · Non-goal\n\n- 의도: %s\n- 범위: %s\n\n### 공통 목표\n%s"
    "## 2. 제약\n\n%s\n\n"
    "## 3. 열린 질문\n\n%s\n\n"
    "## 4. 웹 근거\n\n%s\n\n"
    "## 5. 기각 · 위험\n\n%s\n\n"
    "## 6. 사용자 원문\n%s"
    "## 7. 인터페이스\n\n- 받는 것: %s\n- 넘기는 것: %s\n")


def bundle_parts(r: Row, idx: BriefIndex) -> tuple:
    """(정렬된 ids, {칸 이름: brief 줄 목록}) — 행의 번호마다 brief 줄을 고른다. 칸 이름과 순서는 번호 파일의 칸
    (`team_files.SOURCE_PARTS` — 제약 · 열린 질문 · 웹 근거 · 기각 · 위험)이다. brief 에서 줄을 찾지 못한 번호가 있으면 TableError,
    칸 이름 수가 고른 줄 묶음 수와 다르면 ValueError."""
    ids = sorted(set(r.ids), key=id_sort_key)
    missing = [t for t in ids if not _is_s(t) and t not in idx.lines and t not in idx.k_lines and t not in idx.s5]
    if missing:
        raise TableError("%s: brief 에서 줄을 찾지 못한 번호 — %s" % (r.id, " · ".join(missing)))

    def pick(prefix_ok):
        return [idx.lines[t] for t in ids if prefix_ok(t)]

    keys = []
    for t in ids:
        if t.startswith("«") and idx.lines[t] not in keys:
            keys.append(idx.lines[t])
    c_d = pick(lambda t: t[:1] in ("C", "D") and t[1:].isdigit())
    oq = pick(lambda t: t.startswith("OQ"))
    def carried_by_k(line):   # 배정된 K 줄이 이 §5 위험 줄의 글을 싣는다 — 번호를 박지 않은 옛 brief 의 줄도 글로 맞춘다
        m = RISK_LINE_RE.match(line)
        return bool(m) and any(idx.k_lines.get(t) == "- %s — 위험 — %s" % (t, line[m.end():]) for t in ids)

    def cited(prefix):   # §4 머리의 항목 · §5 의 줄들 — brief 에 나온 차례(§4 가 §5 앞)
        return [line for t in ids if t.startswith(prefix) for line in ([idx.lines[t]] if t in idx.lines else [])
                + [s for s in idx.s5.get(t, []) if not carried_by_k(s)]]
    rest = cited("RC") + cited("ST") + [idx.k_lines[t] for t in ids if t.startswith("K")]
    groups = tuple(list(dict.fromkeys(g)) for g in (c_d, oq, keys, rest))   # 한 줄에 번호 둘이어도 그 줄은 한 번만
    if len(team_files.SOURCE_PARTS) != len(groups):
        raise ValueError("번호 파일 칸 이름 %d개와 고른 줄 묶음 %d개가 다르다" % (len(team_files.SOURCE_PARTS), len(groups)))
    return ids, dict(zip(team_files.SOURCE_PARTS, groups))


def render_bundle(r: Row, idx: BriefIndex, roadmap_rel: str, brief_rel: str, audit_rel: str) -> str:
    ids, parts = bundle_parts(r, idx)
    c_d, oq, keys, rest = ("\n".join(lines) or "- 없음" for lines in parts.values())
    return BUNDLE_FORMAT % (
        r.id, roadmap_rel, brief_rel, ", ".join(ids), r.id, r.title, brief_rel, audit_rel, roadmap_rel, r.id,
        r.intent, r.scope, idx.goal, c_d, oq, keys, rest, idx.s6, r.receives, r.gives)


def render_roadmap(template: str, rows: list, idx: BriefIndex, title: str, brief_rel: str,
                   roadmap_rel: str, history: str, layout=None) -> str:
    values = {"TITLE": title, "SOURCE_BRIEF": brief_rel, "ROADMAP": roadmap_rel,
              "EPICS": "\n".join(render_block(r, layout) for r in rows), "HISTORY": history,
              "RISKS": "\n".join(idx.k_lines.values()) or "- 없음"}

    def sub(m):
        if m.group(1) not in values:
            raise TableError("로드맵 틀에 모르는 자리표 %s" % m.group(0))
        return values[m.group(1)]
    return PLACEHOLDER_RE.sub(sub, template)


# ── 로드맵 고쳐 쓰기(update) ─────────────────────────────────────────────────

def _span(lines: list, heading: str):
    start = next((i for i, l in enumerate(lines) if l.rstrip("\r\n") == heading), None)
    if start is None:
        raise TableError("로드맵에 `%s` 절이 없다" % heading)
    end = next((j for j in range(start + 1, len(lines)) if lines[j].startswith("## ")), len(lines))
    return start, end


def epic_block_texts(roadmap_text: str) -> dict:
    lines = roadmap_text.splitlines(keepends=True)
    start, end = _span(lines, "## 에픽")
    out, cur, buf = {}, None, []
    for line in lines[start + 1:end] + ["### \n"]:
        if line.startswith("### "):
            if cur is not None:
                out[cur] = "".join(buf).rstrip("\n") + "\n"
            cur, buf = line[4:].split(" — ", 1)[0].strip(), [line]
        elif cur is not None:
            buf.append(line)
    return out


def replace_epics(roadmap_text: str, blocks: list) -> str:
    lines = roadmap_text.splitlines(keepends=True)
    start, end = _span(lines, "## 에픽")
    return "".join(lines[:start + 1]) + "\n" + "\n".join(blocks) + "\n" + "".join(lines[end:])


def history_entry(date: str, reason: str, changes: list, quotes: list, no_words: str = "") -> str:
    """새 재분해 이력 항목 하나 — `### <날짜> · <사유>` · `- 바뀜:`(끝에 승인 인용 「…」) · `- 원문:` + 줄마다 「…」.

    사용자 말이 없으면 quotes 를 비우고 no_words 에 사유를 준다 — `- 원문: 없음 — <사유>` 한 줄이 된다."""
    if no_words and quotes:
        raise TableError("원문 줄과 `원문: 없음` 은 함께 적지 않는다")
    if no_words and (len(no_words.splitlines()) != 1 or not no_words.strip()):
        raise TableError("원문 없음 사유는 한 줄이다: %r" % no_words)
    for q in quotes:
        if len(q.splitlines()) != 1 or not is_quote("「%s」" % q):
            raise TableError("원문은 한 줄이고 「 」 가 짝이 맞아야 한다: %r" % q)
    if not quotes and not no_words:
        raise TableError("재분해 이력에 원문이 없다")
    if len(reason.splitlines()) != 1 or not reason.strip():
        raise TableError("재분해 이력 사유는 한 줄이다: %r" % reason)
    out = ["### %s · %s" % (date, reason.strip())]
    if changes:
        out.append("- 바뀜: " + " · ".join(changes) + "".join(" 「%s」" % q if i == 0 else " · 「%s」" % q
                                                              for i, q in enumerate(quotes)))
    if no_words:
        out.append("- 원문: 없음 — " + no_words.strip())
        return "\n".join(out) + "\n"
    out.append("- 원문:")
    out += ["  - 「%s」" % q for q in quotes]
    return "\n".join(out) + "\n"


def append_history(roadmap_text: str, entry: str) -> str:
    lines = roadmap_text.splitlines(keepends=True)
    start, end = _span(lines, "## 재분해 이력")
    body = "".join(lines[start + 1:end]).rstrip("\n")
    tail = "".join(lines[end:])
    sep = "\n\n" if entry.startswith("### ") else "\n"
    return ("".join(lines[:start + 1]) + body + sep + entry.rstrip("\n") + "\n"
            + ("\n" + tail if tail else ""))