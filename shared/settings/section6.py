#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""section6.py — brief 문서의 `## 6. 사용자 원문` 절 경계. **이 리포에서 한 곳.**

## 왜 별도 모듈인가

`## 6.` 이 어디서 시작해 어디서 끝나는지를 세 소비자가 각자 계산했고, 셋의 규칙이 달랐다:

| 소비자 | 시작 | 종결 |
|---|---|---|
| `check_brief.py` (게이트) | 펜스 **밖** `^##\\s+6\\.\\s+사용자 원문` | 펜스 **밖** `^##\\s+\\d+\\.` |
| `build_brief_bundle.py` | 원문 `^##\\s+6\\.\\s+사용자 원문` | 원문 `^##\\s+\\d+\\.` |
| `check_verbatim_coverage.py` | 원문 `^##\\s*6\\.` | 원문 `^##\\s` |

규칙이 다르면 **같은 문서가 소비자마다 다른 §6 을 갖는다**. 그 어긋남 하나하나가 통로였다 —
게이트가 보는 §6 과 번들이 싣는 §6 이 다르면, 게이트를 통과한 바이트가 아닌 것이 충실도
리뷰어에게 ground truth 로 나간다. 실측 두 형태(v0.47.0): audit §6 안에 **펜스로 감싼**
`## 7.` 을 두면 ① 번들의 `<<<AUDIT-VERBATIM>>>` 블록이 **비고**(원문 전량 소실) ② 그 자리에
위조 `S2` 를 심으면 **위조본이 실리고 진짜는 사라진다**. 게이트는 둘 다 rc 0 이었다.

그래서 규칙을 셋에서 **하나**로 줄인다. 소비자가 각자 계산하지 않으면 어긋남이 생길 자리가
없다 — 「지금은 안 어긋난다」가 아니라 **어긋날 수 없다**. 새 소비자가 자기 정규식을 들고
나타나는 것은 `test_check_brief.sh` 의 §6-경계 파생 락이 막는다(패턴을 손으로 열거하지 않고,
`## 6. 사용자 원문` 을 매치하는 모듈 수준 `re.compile` 리터럴을 `ast` 로 전수 수집해 이
파일 밖에 있으면 red).

## 판정 규칙 — 「유일하게 해석되는가」

경계를 **고르지 않는다.** 고르는 순간 그 선택이 저자가 옮길 수 있는 좌표가 된다(v0.46.0 이
시작 좌표에서 배운 것). 대신 **가장 관대한 읽기와 가장 엄격한 읽기가 일치하는지**를 묻고,
어긋나면 red 다. 두 극단은 위 표의 실제 소비자 규칙에서 뽑았다 — 손으로 고른 값이 아니다.

- **시작**: 후보는 `^##\\s*6\\.` 의 **전체**(펜스 안도 센다 — 소비자 셋 중 둘이 펜스를 무시한다).
  둘 이상이면 「어느 것이 §6 인가」가 정해지지 않는다.
- **종결**: 관대한 읽기는 `^##\\s`(원문, 펜스 무시), 엄격한 읽기는 `^##\\s+\\d+\\.`(펜스 밖).
  둘이 다른 자리를 가리키면 「어디까지가 §6 인가」가 정해지지 않는다.

두 축은 같은 술어의 두 좌표다. 한쪽만 못 박으면 다른 쪽으로 같은 공격이 그대로 들어온다.
"""
from __future__ import annotations

import re

# 펜스 인식은 이 모듈의 `FENCE_RE` 하나다 — 다르면 「펜스 안」의 정의가 둘이 되어 이 모듈이 없애려는 바로 그 어긋남이
# 재발한다. 문법은 CommonMark 의 코드 펜스를 따른다: 여는 줄은 들여쓰기 0–3칸 + 같은 글자(`` ` `` 또는 `~`) 셋 이상이고
# 백틱 펜스의 정보 문자열(여는 줄의 나머지)에는 백틱이 없다. 닫는 줄은 들여쓰기 0–3칸 + 같은 글자 + 여는 줄 이상의 길이 +
# 공백뿐이다. 닫히지 않은 펜스는 글 끝까지다.
_FENCE_OPEN_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$", re.DOTALL)
_FENCE_CLOSE_RE = re.compile(r"^ {0,3}(`{3,}|~{3,})[ \t]*$")


# frontmatter — 모든 판독기가 같은 좌표(frontmatter 뒤)에서 펜스를 센다. 이 정규식도 여기가 소유한다.
FRONTMATTER_RE = re.compile(r"^---\n(.*?)\n---\n", re.DOTALL)


def body_start(text: str) -> int:
    m = FRONTMATTER_RE.match(text)
    return m.end() if m else 0


def _scan_fences_full(text: str):
    """-> 펜스 [(시작, 끝, 열 0 에서 열었나, 여는 줄 번호 0-based)]. 구간은 text 안의 좌표다."""
    out, pos, opener, start, col0, at = [], 0, None, 0, True, 0
    for idx, line in enumerate(text.split("\n")):
        here, pos = pos, pos + len(line) + 1
        end = min(pos - 1, len(text))
        if opener is None:
            m = _FENCE_OPEN_RE.match(line)
            if m and not (m.group(1)[0] == "`" and "`" in m.group(2)):
                opener, start, col0, at = m.group(1), here, not line.startswith(" "), idx
        else:
            m = _FENCE_CLOSE_RE.match(line)
            if m and m.group(1)[0] == opener[0] and len(m.group(1)) >= len(opener):
                out.append((start, end, col0, at))
                opener = None
    if opener is not None:
        out.append((start, len(text), col0, at))
    return out


def _scan_fences(text: str):
    """-> (펜스 구간 [(시작, 끝)], 들여 쓴 여는 줄 [줄 글자]). 구간은 text 안의 좌표다."""
    full = _scan_fences_full(text)
    lines = text.split("\n")
    return [(a, b) for a, b, _c, _i in full], [lines[i] for _a, _b, c, i in full if not c]


def _fence_spans(text: str) -> list:
    return _scan_fences(text)[0]


def fence_spans_in(text: str) -> list:
    """주어진 글 안의 펜스 구간(글 자기 좌표) — §6 조각처럼 frontmatter 가 없는 글을 읽는 판독기가 쓴다."""
    return _fence_spans(text)


def _long_blocks(lines) -> dict:
    """백틱 넷 이상이나 물결표로 연 닫힌 코드 블록 — {여는 줄 번호: 닫는 줄 번호}, 0부터. 여는 줄보다 덜 들여 쓴 줄이 든 블록은
    뺀다 — 목록 안의 블록이면 그 줄에서 목록과 함께 끝난다."""
    text = "\n".join(lines) + "\n"
    out = {}
    for start, end in fence_spans_in(text):
        block = text[start:end].split("\n")
        opener = block[0].lstrip(" ")
        indent = block[0][:len(block[0]) - len(opener)]
        closed = end < len(text)   # 닫히지 않은 구간은 글 끝까지다
        if closed and opener.startswith(("````", "~~~")) and all(ln.startswith(indent) for ln in block if ln.strip()):
            first = text.count("\n", 0, start)
            out[first] = first + len(block) - 1
    return out


def _fence_mark(line: str) -> bool:
    return line.lstrip().startswith("```")


def fenced_lines(lines, opens=_fence_mark, closes=_fence_mark):
    """(줄, 펜스 안 · 펜스 줄 자신이면 True) 짝들. 펜스는 `opens` 인 줄에서 열고 `closes` 인 줄에서 닫는다. 그 밖에서 여는
    `_long_blocks` 의 블록은 통째로 펜스다 — 안의 ``` 줄은 열지도 닫지도 않는다. 계획 · 지휘 기록을 줄 단위로 읽는 판독기가 쓴다.
    기본 표시는 들여쓰기를 가리지 않고 닫는 길이도 보지 않아 위의 펜스 구간과 다를 수 있다 — §6 경계는 이것으로 재지 않는다."""
    long_blocks = _long_blocks(lines)
    inside, until = False, -1
    for i, line in enumerate(lines):
        if not inside:
            until = long_blocks.get(i, until)
        if i <= until:
            yield line, True
        elif inside:
            inside = not closes(line)
            yield line, True
        else:
            inside = opens(line)
            yield line, inside


def closed_block_lines(lines):
    """(줄, 닫힌 코드 블록의 줄이면 True) 짝들. 블록은 `fenced_lines` 로 읽는다. 끝까지 닫히지 않은 블록의 줄은 False 다 — 줄 머리의
    ``` 하나(닫는 줄을 빠뜨림 · 한 줄 코드) 때문에 뒤의 기록이나 표를 모두 예시로 읽지 않는다."""
    flags = [fenced for _line, fenced in fenced_lines([x for line in lines for x in (line, "")])]
    # 줄마다 뒤에 끼운 빈 줄이 블록 밖이면 그 줄까지의 블록은 모두 닫혔다
    closed = next((i for i in range(len(lines), 0, -1) if not flags[2 * i - 1]), 0)
    return [(line, flags[2 * i] and i < closed) for i, line in enumerate(lines)]


def col0_fence_spans_in(text: str) -> list:
    """주어진 글 안에서 **열 0 에서 연** 펜스 구간 — 줄의 «코드라서 읽지 않는다» 면제는 이것만 받는다. 들여 쓴 여는 줄이 연
    펜스는 컨테이너마다 다르게 읽혀 면제하지 않는다."""
    return [(a, b) for a, b, c, _i in _scan_fences_full(text) if c]


def indented_fence_opener_numbers_in(text: str) -> list:
    """주어진 글 안에서 들여쓰기 1–3칸으로 여는 펜스 줄의 번호(1부터)."""
    return [i + 1 for _a, _b, c, i in _scan_fences_full(text) if not c]


def indented_fence_openers(text: str) -> list:
    """들여쓰기 1–3칸으로 여는 펜스 줄(frontmatter 뒤) — 부분집합은 열 0 의 펜스만 받는다(목록 항목 안의 펜스는 컨테이너마다
    다르게 읽혀 최상위 줄을 가릴 수 있다)."""
    return _scan_fences(text[body_start(text):])[1]


class _Span:
    def __init__(self, a: int, b: int):
        self._ab = (a, b)

    def span(self):
        return self._ab

    def start(self):
        return self._ab[0]

    def end(self):
        return self._ab[1]


class _FenceScanner:
    """`re.Pattern` 의 `finditer` · `sub` 두 얼굴만 가진 펜스 판독기 — 부르는 쪽이 정규식처럼 쓴다."""

    def finditer(self, text: str):
        return iter([_Span(a, b) for a, b in _fence_spans(text)])

    def sub(self, repl: str, text: str) -> str:
        out, last = [], 0
        for a, b in _fence_spans(text):
            out += [text[last:a], repl]
            last = b
        return "".join(out) + text[last:]


FENCE_RE = _FenceScanner()

# HTML 요소 이름 — WHATWG 요소 색인 + 옛 요소 · 원문 텍스트 요소 + CommonMark HTML 블록 6종 이름. 속성 없는 여는 태그라도 이 이름이면
# 진짜 요소라 브라우저가 뒤 글을 가리거나 가짜 앵커를 그리므로 자리 표시 낱말로 두지 않는다(`<file>` · `<date>` 는 요소가 아니다).
HTML_ELEMENT_NAMES = frozenset("""
a abbr address area article aside audio b base bdi bdo blockquote body br button canvas caption cite code col colgroup data
datalist dd del details dfn dialog div dl dt em embed fieldset figcaption figure footer form h1 h2 h3 h4 h5 h6 head header
hgroup hr html i iframe img input ins kbd label legend li link main map mark math menu meta meter nav noscript object ol
optgroup option output p param picture pre progress q rp rt ruby s samp script search section select selectedcontent slot
small source span strong style sub summary sup svg table tbody td template textarea tfoot th thead time title tr track u ul
var video wbr
acronym applet basefont bgsound big blink center command content dir font frame frameset image isindex keygen listing
marquee menuitem multicol nextid nobr noembed noframes plaintext rb rtc shadow spacer strike tt xmp
fencedframe portal geolocation model
""".split())

# 머리 정규식은 전부 한 줄만 읽는다 — `##` · 번호 · 제목 사이는 `[ \t]` 다(`\s` 는 줄 나눔을 건너 `##` 다음 줄의
# `6. …` 을 머리로 읽는다). 빈 `##` 줄은 머리 후보(`BRIEF_HEADLIKE_RE`)라 brief 게이트가 막는다.
# 시작 후보 — 제목을 요구하지 않는다. 제목을 요구하면 `## 6. 참고 자료` 같은 줄이 후보에서
# 빠지는데, 그 줄은 사람에게도 소비자에게도 「6번 절」로 읽힌다. 넓은 쪽으로 틀리면 red 가
# 하나 더 날 뿐이고, 좁은 쪽으로 틀리면 통로가 열린다.
START_RE = re.compile(r"(?m)^##[ \t]*6\.")
# 종결 후보 — 관대(원문·펜스 무시) / 엄격(펜스 밖·번호 요구).
END_LOOSE_RE = re.compile(r"(?m)^##[ \t]")
END_STRICT_RE = re.compile(r"(?m)^##[ \t]+\d+\.")
# brief 절 머리 판독 — `brief_body` 가 **정규형 위에서** 쓴다(절의 끝 · 같은 번호 머리 수 · 절 밖 결정 판독). ASCII 숫자만,
# `## <n>.` 뒤가 숫자가 아니다(`## 0.1` 은 절 머리가 아니다). 위 §6 종결 규칙과 갈리는 줄(`## 6.1` · 다른 문자 체계 숫자 ·
# 보이지 않는 글자를 끼운 머리)은 아래 머리 후보 규칙에 걸려 게이트가 `section_head_unknown` 으로 막는다.
BRIEF_SECTION_HEAD_RE = re.compile(r"^##[ \t]+([0-9]+)\.(?![0-9])")
BRIEF_HEADLIKE_RE = re.compile(r"^[ \t]{0,3}##(?:[ \t]*\d|\s*$)")

# 제목-모양 줄 판정 — markdown ATX 헤딩처럼 보이는 줄(들여쓰기 0–3칸 + `#`×1–6 + 공백)을
# 분류할 뿐, 어떤 절 경계도 계산하지 않는다. 헤딩 마커를 소비하는 정규식이라 §6-단일화 락의
# 수집 대상이 되므로(§6 경계 계산과 무관해도), 이 파일이 그 유일한 자리다.
HEADING_SHAPED_RE = re.compile(r"^\s{0,3}#{1,6}\s")
# ATX 제목 줄(CommonMark) — 들여쓰기 0–3칸 + `#`×1–6 + 공백 또는 줄 끝. setext 판독이 «제목 줄은 문단 줄이 아니다» 를 가를 때 쓴다.
ATX_HEADING_RE = re.compile(r"^ {0,3}#{1,6}(?:[ \t]|$)")


def fence_spans(text: str) -> list:
    """원문 좌표의 펜스 구간 — frontmatter 는 펜스를 세지 않는다(`brief_body.body_text` 와 같은 좌표)."""
    off = body_start(text)
    return [(a + off, b + off) for a, b in _fence_spans(text[off:])]


def _outside(m, spans) -> bool:
    return not any(s <= m.start() < e for s, e in spans)


def start_candidates(text: str) -> list:
    """§6 시작으로 읽힐 수 있는 매치 전부 (펜스 안 포함)."""
    return list(START_RE.finditer(text))


def line_of(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def ambiguities(text: str) -> list:
    """§6 이 **모든 소비자에게 같은 영역**으로 해석되지 않는 이유들. 없으면 빈 목록.

    절이 아예 없는 것은 여기서 다루지 않는다 — 그것은 모호가 아니라 부재이고,
    `find_missing_sections`(#1/#9)와 N1b 의 S1 부재가 각자 자기 이름으로 red 를 낸다.
    """
    reasons = []
    starts = start_candidates(text)
    if len(starts) > 1:
        reasons.append(
            "§6 시작 헤딩이 %d개다 (줄 %s) — 어느 것이 §6 인지 정해지지 않는다"
            % (len(starts), [line_of(text, m.start()) for m in starts]))
        return reasons
    if not starts:
        return reasons
    pos = starts[0].end()
    spans = fence_spans(text)
    loose = END_LOOSE_RE.search(text, pos)
    strict = next((m for m in END_STRICT_RE.finditer(text, pos) if _outside(m, spans)), None)
    loose_at = loose.start() if loose else len(text)
    strict_at = strict.start() if strict else len(text)
    if loose_at != strict_at:
        reasons.append(
            "§6 종결 위치가 읽는 규칙마다 다르다 (관대: 줄 %s · 엄격: 줄 %s) — "
            "게이트가 보는 §6 과 번들·완전성 검사가 싣는 §6 이 갈린다"
            % (line_of(text, loose_at), line_of(text, strict_at)))
    return reasons


def span(text: str):
    """`(start, body_start, end)` — 유일하게 해석될 때만. 부재·모호면 None.

    `start`는 헤딩 줄 머리, `body_start`는 그 줄 다음, `end`는 다음 절 머리(없으면 EOF).
    None 을 **fail-closed 로 읽는 것은 호출자의 책임**이다 — 이 모듈은 「모르겠다」를
    「비었다」로 바꾸지 않는다.
    """
    if ambiguities(text):
        return None
    starts = start_candidates(text)
    if not starts:
        return None
    m = starts[0]
    nl = text.find("\n", m.end())
    body_start = len(text) if nl < 0 else nl + 1
    end = END_LOOSE_RE.search(text, m.end())
    return (m.start(), body_start, end.start() if end else len(text))


def body(text: str):
    """§6 의 **항목 본문**(헤딩 줄 제외). 부재·모호면 None."""
    sp = span(text)
    return None if sp is None else text[sp[1]:sp[2]]
