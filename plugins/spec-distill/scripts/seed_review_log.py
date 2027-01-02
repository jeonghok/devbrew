#!/usr/bin/env python3
"""seed_review_log.py — 끝난 옛 기록(seed 옆 audit · framing 기록)을 읽는 함수. 명령은 없다.

이 기록을 새로 쓰는 곳은 없다. 읽는 쪽(`raw_source` · `record_source` · `user_words_model` 등)이 절 제목 · 절 본문 ·
풀이 줄 · 결정 줄의 모양을 여기서 가져간다. `one_line` 은 여러 줄 글을 한 줄에 싣는 쪽이 함께 쓴다.

`## 6. 리뷰 결정` 의 줄은 세 가지다 — 엔진(`docreview_state.py`)이 적은 결정 줄(`ENGINE_LINE_RE`)과 계수 줄
(`COUNT_LINE_RE`), 옛 seed 리뷰가 적은 줄(`HOST_LINE_RE`). 결정 줄은 사용자 문구를 큰따옴표 한 쌍 안에 싣고 그 뒤에
« — » 와 요약이 온다. 엔진 줄 모양이 바뀌면 tests/test_seed_review_log.sh 의 엔진 왕복이 실패한다.

절 구조는 `heading_structure` 하나가 판정한다 — 일곱 제목은 각각 많아야 한 번, 틀의 순서대로 나와야 한다(없는 제목은
«절 없음»). 비신뢰 본문 안에 심긴 제목은 펜스 안이든 밖이든, 진짜 제목과 겹치거나 있는 제목들의 차례가
틀과 어긋날 때만 걸린다. 진짜 제목이 없는데 심긴 자리가 차례에 맞으면 걸리지 않는다 — 그 가운데 `## 6` 이 닫힌 코드 블록
안일 수 있는 것은 `raw_source` 가 결정 줄을 읽기 전에 따로 확인해 거절한다(`_refuse_fenced_decision_heading`). 펜스는 여기서 보지 않는다 —
원문의 닫히지 않은 펜스(잘린 붙여 넣기)가 뒤 절의 펜스와 짝지어져 진짜 제목을 삼키면 정직한 기록이 막힌다. 어긋난 기록을
거절하는 것은 부르는 쪽이다(`raw_source`).

**줄은 `\n` 으로만 나눈다.** 마크다운은 U+2028 · U+2029 · NEL · FF · VT · FS/GS/RS 같은 글자에서 줄을 나누지 않는데
`str.splitlines` 는 나눠, 한 줄 안의 «사용자가 적은 말» 이 새 풀이 줄이나 기록 줄로 읽힌다. 그런 글자가 든 줄은
`separator_lines` 가 낸다.
"""
from __future__ import annotations

import pathlib
import re
import sys

_SCRIPTS_DIR = str(pathlib.Path(__file__).resolve().parent)
if _SCRIPTS_DIR not in sys.path:
    sys.path.insert(0, _SCRIPTS_DIR)
import section6  # noqa: E402 — 제목 모양 판정은 이 리포에서 한 곳이다(§6-단일화 락)
import docreview_advice  # noqa: E402 — 엔진 계수 줄의 모양은 엔진이 정한다

DECISION_HEADING = "## 6. 리뷰 결정"
ENGINE_LINE_RE = re.compile(
    r'^- (?P<did>D\d+\.\d+) · r(?P<round>\d+) · (?P<choice>[a-z]+) · (?P<ids>[^"]+?) · '
    r'"(?P<quote>.*?)"(?: · supersedes D\d+\.\d+)? —')
HOST_LINE_RE = re.compile(
    r'^- (?P<kind>편집|답|거부) · r(?P<round>\d+) · (?P<target>[^"]*?) · "(?P<quote>.*?)" —')

# `interview-seed-audit-template.md` 의 일곱 절 제목 — 절 경계의 유일한 근거다. 이 밖의 `## ` 로
# 시작하는 줄(사용자가 붙여 넣은 마크다운 안의 `## 배경` 같은 줄)은 절을 끊지 않는다 —
# `section_body` 가 임의의 `## ` 줄에서 멈추면 비신뢰 본문 안의 heading-모양 줄 하나가 진짜 절 뒤
# 내용을 조용히 잘라낸다.
AUDIT_HEADINGS = (
    "## 1. 원문",
    "## 2. 질문 전체",
    "## 3. 긴 초안",
    "## seed 에서 덜어 낸 것",
    "## 4. 비평과 냉독",
    "## 5. degrade",
    "## 6. 리뷰 결정",
)


def _count_line_re() -> re.Pattern:
    """엔진 계수 줄 모양 — 엔진의 `count_line` 이 자리표 값으로 만든 줄에서 도출한다(손으로 다시 적지 않는다)."""
    marks = {"IDENTSENTINEL": r"\S+", "98765": r"\d+", "11111": r"\d+", "22222": r"\d+", "33333": r"\d+"}
    pat = re.escape(docreview_advice.count_line(
        "IDENTSENTINEL", 98765, {"advice_new": 11111, "advice_repeat": 22222, "mc_preexisting_new": 33333}))
    for k, v in marks.items():
        assert pat.count(k) == 1, k
        pat = pat.replace(k, v)
    return re.compile("^" + pat + "$")


COUNT_LINE_RE = _count_line_re()

# `\n` 밖에서 `str.splitlines` 가 줄을 끊는 글자 전부(파일을 읽을 때 `\r\n` 만 `\n` 으로 바뀌고 홀로 선 `\r` 은 남는다).
LINE_BREAK_CHARS = "\r\x0b\x0c\x1c\x1d\x1e\x85\u2028\u2029"
_TO_NEWLINE = {ord(c): "\n" for c in LINE_BREAK_CHARS}


def read_audit_text(path, errors: str = "strict") -> str:
    """audit 을 읽는다 — `\r\n` 만 `\n` 으로 바꾸고 홀로 선 `\r` 은 남긴다. `read_text` 의 범용 줄바꿈은 홀로 선 `\r` 을 조용히
    `\n` 으로 바꿔 한 줄 안의 «사용자가 적은 말» 이 새 풀이 줄로 읽히게 한다. 남은 `\r` 은 `separator_lines` 가 잡는다."""
    data = pathlib.Path(path).read_bytes().decode("utf-8", errors)
    return data.replace("\r\n", "\n")


def to_newlines(s: str) -> str:
    """다른 줄 나눔 글자를 `\n` 으로 — 한 줄로 쓰는 `one_line` 과, 코드 블록을 닫는 줄을 찾는 `raw_source` 가 쓴다."""
    return s.translate(_TO_NEWLINE)


def separator_lines(text: str) -> list[int]:
    """다른 줄 나눔 글자가 든 줄의 번호(`\n` 기준 1-based). 비어 있으면 줄 구분이 하나로 정해진다."""
    return [n for n, line in enumerate(text.split("\n"), 1) if any(c in LINE_BREAK_CHARS for c in line)]


def heading_lines(text: str, heading: str) -> list[tuple[int, bool]]:
    """줄 전체(앞뒤 공백 제외)가 `heading` 인 줄마다 `(줄 번호 0-based, 절 시작으로 인정되는가)`. 줄은 `\n`
    으로만 나눈다. 인정 조건은 제목 모양(`section6.HEADING_SHAPED_RE` — 들여쓰기 0–3칸. 4칸이면 코드
    블록이다) 하나다. 펜스는 보지 않는다(까닭과 심긴 제목을 잡는 자리는 모듈 docstring)."""
    return [(i, section6.HEADING_SHAPED_RE.match(line) is not None)
            for i, line in enumerate(text.split("\n")) if line.strip() == heading]


def section_body(text: str, heading: str) -> str | None:
    """`heading` 절 시작으로 인정되는 첫 줄(`heading_lines`) 다음부터, `AUDIT_HEADINGS` 일곱 제목 중
    하나와 줄 전체가 같은 다음 줄 전까지(임의의 `## ` 줄이 아니다 — 비신뢰 본문 안에 `## ` 로 시작하는
    줄이 있어도 그 줄에서 절이 끊기지 않는다). 끝은 들여 쓴 제목 줄에서도 끊는다 — 끊는 쪽으로 틀리면
    덜 읽을 뿐이다. 인정되는 시작 줄이 없으면 None. 겹침 · 순서는 `heading_structure` 가 따로 본다."""
    starts = [i for i, ok in heading_lines(text, heading) if ok]
    if not starts:
        return None
    lines = text.split("\n")
    body = []
    for nxt in lines[starts[0] + 1:]:
        if nxt.strip() in AUDIT_HEADINGS:
            break
        body.append(nxt)
    return "\n".join(body)


def duplicate_headings(text: str) -> list[tuple[str, list[int]]]:
    """`AUDIT_HEADINGS` 중 텍스트에 줄 전체 일치로 두 번 이상(펜스 안팎 가리지 않고) 나오는 것과
    그 1-based 줄 번호들. `section_body` 는 첫 occurrence 를 고르므로, 비신뢰 본문 안에 같은
    제목 줄이 심겨 있으면 그 occurrence 가 진짜 절 시작을 가릴 수 있다. 비어 있으면 모호함이
    없다는 뜻이다."""
    lines = text.split("\n")
    out: list[tuple[str, list[int]]] = []
    for heading in AUDIT_HEADINGS:
        nums = [i + 1 for i, line in enumerate(lines) if line.strip() == heading]
        if len(nums) > 1:
            out.append((heading, nums))
    return out


def heading_structure(text: str) -> list[str]:
    """일곱 템플릿 제목(`AUDIT_HEADINGS`)이 각각 많아야 한 번, 템플릿 순서대로 나오는가 — 어긋난 사유들
    (제목과 1-based 줄 번호). 비어 있으면 구조가 하나로 정해진다. 줄은 `duplicate_headings` 와 같이 센다
    (줄 전체 일치 · 펜스 · 들여쓰기를 가리지 않는다). 없는 제목은 사유가 아니다 — «절 없음» 은 소비자가 판단한다.
    다른 줄 나눔 글자가 있으면 그것이 먼저다(줄 구분부터 정해지지 않는다)."""
    sep = separator_lines(text)
    if sep:
        return ["line_separator 줄 %s" % "·".join(map(str, sep))]
    out = ["duplicate_heading `%s` 줄 %s" % (h, "·".join(map(str, nums)))
           for h, nums in duplicate_headings(text)]
    if out:
        return out
    lines = text.split("\n")
    at = {}
    for h in AUDIT_HEADINGS:
        nums = [i + 1 for i, line in enumerate(lines) if line.strip() == h]
        if nums:
            at[h] = nums[0]
    present = [h for h in AUDIT_HEADINGS if h in at]
    return ["heading_order `%s`(줄 %d) 가 `%s`(줄 %d) 보다 앞에 있다 — 템플릿에서는 뒤에 온다"
            % (b, at[b], a, at[a]) for a, b in zip(present, present[1:]) if at[a] > at[b]]


# 풀이 줄 — `parse_reading_line` 이 읽는다. 끝의 선택 꼬리는 사용자가 «기타» 로 적은 말 · 「아니다」 뒤에
# 덧붙인 말(N19)이다. 꼬리 안의 글자는 비신뢰 요청문이라 판정에 쓰지 않는다 — 줄 모양만 받는다.
READING_HEAD = "- 내가 읽은 것: 「"
VERDICT_SEPS = ("」 — 고름", "」 — 고르지 않음")
SAID_HEAD = " — 사용자가 적은 말: 「"


def parse_reading_line(line: str) -> tuple[str, str, str | None] | None:
    """풀이 줄 하나 → `(풀이 글자, 고름|고르지 않음, 적은 말 또는 None)`. 모양이 아니면 None.
    판정은 왼쪽에서 처음 나오는 판정 구분자 하나다(풀이 글자는 그 앞까지 — 비탐욕)."""
    s = line.strip()
    if not s.startswith(READING_HEAD):
        return None
    rest = s[len(READING_HEAD):]
    hits = [(rest.find(v), v) for v in VERDICT_SEPS if v in rest]
    if not hits:
        return None
    at, sep = min(hits)
    after = rest[at + len(sep):]
    if after == "":
        said = None
    elif after.startswith(SAID_HEAD) and after.endswith("」") and len(after) > len(SAID_HEAD):
        said = after[len(SAID_HEAD):-1]
    else:
        return None
    return rest[:at], sep[len("」 — "):], said


def one_line(s: str) -> str:
    """줄 나눔 글자(`\\n` 과 `LINE_BREAK_CHARS`)를 한 칸으로 — 줄마다 앞뒤 공백을 걷고 빈 줄은 뺀다."""
    return " ".join(part.strip() for part in to_newlines(s).split("\n") if part.strip())
