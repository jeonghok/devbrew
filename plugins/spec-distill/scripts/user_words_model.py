# -*- coding: utf-8 -*-
"""user_words_model.py — 하신 말 항목 · 열쇠 · 하신 말 파일의 꼴(에픽 맥락 이어받기 설계 §2)과 원문을 줄로 가르기 · 쓴 자리 표(§3).

순수 함수만 둔다 — 파일과 git 을 건드리지 않는다. 파일을 읽고 쓰는 쪽은 줄 끝을 바꾸지 않게 `newline=""` 로 연다
(글 안의 `\\r` 이 바뀌면 열쇠가 맞지 않는다).
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, replace
from typing import List, NamedTuple, Tuple

import brief_body  # 같은 scripts 폴더
import check_bundle_coverage as cbc
import raw_source
import record_source
import roadmap_model
import roadmap_render
import section6
import team_check
import team_files
from seed_review_log import AUDIT_HEADINGS, one_line, parse_reading_line

KINDS = ("직접", "고름", "알림")
SECTION = "사용자 말"
FILE_TYPE = "user-said"
BAD_HEAD = "머리말이 type: %s · epic · roadmap 꼴이 아니다" % FILE_TYPE

_KEY = r"U-[0-9a-f]{8}"
_WHEN_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2}")
_CELL_RE = re.compile(r"(%s) (\{.*\})" % _KEY)
_HEADER_RE = re.compile(r"### (%s) · (.+?) · (.+?) · (.+)" % _KEY)
_FENCE_RE = re.compile(r"~{4,}")
# 칸(JSON)의 이름 → Item 의 속성. 이 순서가 칸의 글자를 정하고, 그 글자가 열쇠를 정한다.
_FIELDS = (("때", "when"), ("종류", "kind"), ("어디서", "where"), ("질문", "question"), ("몇째", "nth"), ("글", "text"),
           ("뒤집음", "overrides"), ("답함", "answers"))
# json.dumps 가 글자 그대로 두지만 str.splitlines 는 줄 가름으로 보는 글자.
_BREAKS = ("\x85", "\u2028", "\u2029")


class WordsError(ValueError):
    pass


@dataclass(frozen=True)
class Item:
    when: str
    kind: str
    where: str
    text: str
    question: str = ""
    nth: int = 1
    overrides: Tuple[str, ...] = ()
    answers: Tuple[str, ...] = ()
    to: str = ""   # `받을 에픽:` — 옮기면 달라져 칸과 열쇠에 넣지 않는다

    def __post_init__(self):
        if isinstance(self.question, str):   # 질문은 파일에서 한 줄이다 — 열쇠를 계산하기 전에 바꾼다
            object.__setattr__(self, "question", " ".join(self.question.splitlines()))
        for name in ("overrides", "answers"):
            value = getattr(self, name)
            if isinstance(value, list):
                object.__setattr__(self, name, tuple(value))


class ParsedFile(NamedTuple):
    epic: str
    roadmap: str
    moved_to: str
    items: List[Tuple[str, Item]]   # (파일에 적힌 열쇠, 항목)
    problems: List[str]
    spans: List[Tuple[int, int]] = []   # `items` 와 같은 차례 — 항목이 놓인 줄(처음, 끝 다음)


def _one_line(value) -> bool:
    return isinstance(value, str) and value.splitlines() == [value]


def _payload(item: Item) -> str:
    data = {name: getattr(item, attr) for name, attr in _FIELDS}
    out = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    for ch in _BREAKS:
        out = out.replace(ch, "\\u%04x" % ord(ch))
    return out


def item_digest(item: Item) -> str:
    """내용 전체의 해시. 하신 말로 믿을지는 이것으로 가른다 — 여덟 글자 열쇠는 다른 글과 겹치게 만들 수 있다."""
    return hashlib.sha256(_payload(item).encode("utf-8")).hexdigest()


def item_key(item: Item) -> str:
    return "U-" + item_digest(item)[:8]


def _check(item: Item) -> None:
    """파일과 칸에 적었다가 그대로 되읽을 수 있는 항목인지. 아니면 WordsError."""
    if item.kind not in KINDS:
        raise WordsError("종류는 %s 중 하나다: %r" % (" · ".join(KINDS), item.kind))
    if not isinstance(item.when, str) or not _WHEN_RE.fullmatch(item.when):
        raise WordsError("때는 YYYY-MM-DD HH:MM 이다: %r" % (item.when,))
    if not _one_line(item.where):
        raise WordsError("어디서는 비지 않은 한 줄이다: %r" % (item.where,))
    if not isinstance(item.text, str) or not isinstance(item.question, str):
        raise WordsError("글과 질문은 글자다")
    if item.kind == "고름" and not item.question.strip():
        raise WordsError("「고름」 은 질문이 있어야 한다: %r" % (item.text,))
    if type(item.nth) is not int or item.nth < 1:
        raise WordsError("몇째 질문은 1 이상의 수다: %r" % (item.nth,))
    for name in ("overrides", "answers"):
        value = getattr(item, name)
        if not isinstance(value, tuple) or not all(_one_line(v) for v in value):
            raise WordsError("%s 는 한 줄짜리 값의 묶음이다: %r" % (name, value))
    if item.to != "" and not _one_line(item.to):
        raise WordsError("받을 에픽은 한 줄이다: %r" % (item.to,))
    try:
        _payload(item).encode("utf-8")
    except UnicodeEncodeError as e:
        raise WordsError("UTF-8 로 적을 수 없는 글자가 있다: %s" % e.reason)


def to_cell(item: Item) -> str:
    _check(item)
    return "%s %s" % (item_key(item), _payload(item))


def from_cell(cell: str) -> Tuple[str, Item]:
    """(적힌 열쇠, 항목). 열쇠가 내용과 맞는지는 부르는 쪽이 `item_key` 로 견준다."""
    m = _CELL_RE.fullmatch(cell)
    if not m:
        raise WordsError("하신 말 칸이 아니다: %r" % cell)
    try:
        data = json.loads(m.group(2))
    except ValueError as e:
        raise WordsError("%s: 칸의 JSON 을 읽지 못했다: %s" % (m.group(1), e))
    if set(data) != {name for name, _ in _FIELDS}:
        raise WordsError("%s: 칸의 항목이 다르다: %r" % (m.group(1), cell))
    item = Item(**{attr: data[name] for name, attr in _FIELDS})
    _check(item)
    return m.group(1), item


def _fence(text: str) -> str:
    runs = [len(line) - len(line.lstrip("~")) for line in (l.lstrip() for l in text.splitlines())]
    return "~" * max([4] + [n + 1 for n in runs])


def _block(item: Item) -> str:
    _check(item)
    lines = ["### %s · %s · %s · %s" % (item_key(item), item.when, item.kind, item.where)]
    if item.question:
        lines.append("질문: 「%s」" % item.question)
    if item.nth != 1:
        lines.append("몇째 질문: %d" % item.nth)
    lines += ["뒤집음: %s" % v for v in item.overrides]
    lines += ["답함: %s" % v for v in item.answers]
    if item.to:
        lines.append("받을 에픽: %s" % item.to)
    fence = _fence(item.text)
    return "\n".join(lines + [fence, item.text, fence]) + "\n"


def render_file(epic: str, roadmap: str, items: list, moved_to: str = "") -> str:
    head = [("type", FILE_TYPE), ("epic", epic), ("roadmap", roadmap)]
    if moved_to:
        head.append(("moved_to", moved_to))
    for name, value in head:
        if not _one_line(value):
            raise WordsError("머리의 %s 는 비지 않은 한 줄이다: %r" % (name, value))
    return ("---\n" + "".join("%s: %s\n" % pair for pair in head) + "---\n"
            + "".join("\n" + _block(i) for i in items))


def append_items(text: str, items: list) -> str:
    """`text` 뒤에 없는 항목만 덧붙인다. 하신 말 파일이 아니거나 덧붙인 것이 항목으로 읽히지 않으면 WordsError.
    같은 말도 받을 에픽이 다르면 다른 항목이다 — 하나만 두면 다른 에픽이 그 말을 받지 못한다."""
    old = parse_file(text)
    if BAD_HEAD in old.problems:
        raise WordsError(BAD_HEAD)
    have, added = {item for _, item in old.items}, []
    for item in items:
        _check(item)
        if item not in have:
            have.add(item)
            added.append((item_key(item), item))
    if not added:
        return text
    out = text + ("" if text.endswith("\n") else "\n") + "".join("\n" + _block(i) for _, i in added)
    read = parse_file(out).items
    if not all(pair in read for pair in added):
        raise WordsError("덧붙인 항목이 읽히지 않는다 — 파일에 닫히지 않은 펜스가 있는지 본다")
    return out


def post_items(text: str, epic: str, items: list) -> str:
    """`epic` 의 하신 말 파일에 그 에픽의 말을 모은다 — 열쇠 · 내용 · 받을 에픽이 같은 항목은 첫째만 두고, 없는 말은 `받을 에픽:` 없이
    덧붙인다. 나머지 글은 읽지 못한 줄까지 그대로 둔다. 고칠 수 없으면 `append_items` 의 WordsError."""
    def own(item):
        return replace(item, to="") if item.to == epic else item
    old, lines, seen, twice = parse_file(text), text.split("\n"), set(), []
    for (key, item), span in zip(old.items, old.spans):
        if (key, own(item)) in seen:
            twice.append(span)
        seen.add((key, own(item)))
    for start, end in reversed(twice):
        del lines[start - (lines[start - 1] == ""):end]   # 항목 앞의 빈 줄 하나도 함께
    have = {item for _key, item in seen}
    return append_items("\n".join(lines), [i for i in (replace(item, to="") for item in items) if i not in have])


def mark_moved(text: str, epics: list) -> str:
    """하신 말 파일의 머리에 말을 받은 에픽을 적는다. 앞서 적힌 에픽은 두고, 나머지 글은 그대로다."""
    old, lines = parse_file(text), text.split("\n")
    if BAD_HEAD in old.problems:
        raise WordsError(BAD_HEAD)
    end = lines.index("---", 1)
    names = dict.fromkeys([e for e in old.moved_to.split(", ") if e] + list(epics))
    head = [line for line in lines[:end] if not line.startswith("moved_to: ")]
    return "\n".join(head + ["moved_to: " + ", ".join(names)] + lines[end:])


def _meta(line: str, meta: dict) -> bool:
    """머리 줄과 펜스 사이의 한 줄을 `meta` 에 담는다. 모르는 줄 · 되풀이된 줄이면 False."""
    name, sep, value = line.partition(": ")
    if not sep:
        return False
    if name in ("뒤집음", "답함"):
        meta.setdefault("overrides" if name == "뒤집음" else "answers", []).append(value)
        return True
    if name == "질문" and value.startswith("「") and value.endswith("」"):
        attr, value = "question", value[1:-1]
    elif name == "몇째 질문" and re.fullmatch(r"[1-9][0-9]*", value):
        attr, value = "nth", int(value)
    elif name == "받을 에픽":
        attr = "to"
    else:
        return False
    if attr in meta:
        return False
    meta[attr] = value
    return True


def _close(lines: list, start: int) -> int:
    """`lines[start]` 펜스를 닫는 줄의 자리. 없으면 -1."""
    for i in range(start + 1, len(lines)):
        if lines[i] == lines[start]:
            return i
    return -1


def parse_file(text: str) -> ParsedFile:
    """읽지 못한 자리는 `problems` 에 줄 번호와 함께 낸다. 열쇠가 맞지 않는 항목은 알리되 `items` 에 둔다."""
    lines = text.split("\n")   # splitlines 는 글 안의 U+2028 같은 글자에서도 가른다
    head, items, problems, seen, spans = {}, [], [], {}, []
    i = 0
    if lines[0] == "---" and "---" in lines[1:]:
        end = lines.index("---", 1)
        head = dict(l.split(": ", 1) for l in lines[1:end] if ": " in l)
        i = end + 1
    if head.get("type") != FILE_TYPE or not head.get("epic") or not head.get("roadmap"):
        problems.append(BAD_HEAD)
    while i < len(lines):
        line, at = lines[i], i + 1
        i += 1
        if not line.strip():
            continue
        m = _HEADER_RE.fullmatch(line)
        if not m:
            problems.append("%d줄: 읽지 못한 줄 %r" % (at, line))
            if _FENCE_RE.fullmatch(line):   # 주인 없는 펜스 — 그 안은 항목으로 읽지 않는다
                end = _close(lines, i - 1)
                i = len(lines) if end < 0 else end + 1
            continue
        key, meta = m.group(1), {}
        while i < len(lines) and not _FENCE_RE.fullmatch(lines[i]) and _meta(lines[i], meta):
            i += 1
        if i >= len(lines) or not _FENCE_RE.fullmatch(lines[i]):
            problems.append("%d줄: %s 의 글 펜스를 찾지 못했다" % (at, key))
            continue
        end = _close(lines, i)
        if end < 0:
            problems.append("%d줄: %s 의 펜스가 닫히지 않았다" % (at, key))
            break
        item = Item(m.group(2), m.group(3), m.group(4), "\n".join(lines[i + 1:end]), **meta)
        i = end + 1
        try:
            _check(item)
        except WordsError as e:
            problems.append("%d줄: %s — %s" % (at, key, e))
            continue
        if item_key(item) != key:
            problems.append("%d줄: %s — 내용이 열쇠와 맞지 않는다" % (at, key))
        if key in seen and seen[key] != replace(item, to=""):
            problems.append("%d줄: %s — 같은 열쇠에 다른 내용이 있다" % (at, key))
        seen.setdefault(key, replace(item, to=""))
        items.append((key, item))
        spans.append((at - 1, i))
    return ParsedFile(head.get("epic", ""), head.get("roadmap", ""), head.get("moved_to", ""), items, problems, spans)


# ── 원문을 줄로 가르기 ─────────────────────────────────────────────────────────

MODEL_SHORTENED = "모델이 줄인 글"
WHO_UNKNOWN = "누구의 글인지 가르지 못함"

_QUOTE_RE = re.compile(r"^\s*> ?")
# 첫 번호 항목 앞에 틀이 두는 안내 줄
_NOTICES = ("> **출처 표기**", record_source.NOTE_HEAD)
# framing 기록(`templates/interview-seed-audit-template.md`)
_RECEIVED = "### 받은 글 — "
_TYPED = "직접 친 글"
_ANSWER_RE = re.compile(r"- 당신이 답한 것(?: \((라벨|적음|라벨 · 적음)\))?: (.+)")
_NO_ANSWER = (None, "(답 없음)")
# 의도 맞추기 기록(`skills/intent-sync/SKILL.md` 걸음 2)
_RECORD_TYPE = "type: intent-record"
_SUMMARY = "## 요약"   # 맨 앞에만 온다. 옛 기록에는 없다
_ORIGINAL, _ROUNDS = "## 원문", "## 문답"
_AFTER = ("## 뒤 단계로 넘김", "## 모델의 메모")
_BY_MODEL = (_SUMMARY,) + _AFTER
_SECTIONS = (_ORIGINAL, _ROUNDS) + _AFTER
_ASKED_RE = re.compile(r"- Q[0-9]+ 물은 것: (.+)")
_ADVICE = "- 추천: "
_ADVICE_END_RE = re.compile(r" · (?:근거|내줌):")
_TAG_RE = re.compile(r"- 답: \[(추천 수락|직접 말함|추천 수락 · 직접 말함|답 없음)\]")
_ACCEPTED = "추천 수락"
_DECIDED_RE = re.compile(r"[CD][1-9][0-9]*")


class Row(NamedTuple):
    rid: str      # `S10#3` · `U-7c1e40ab#2`
    source: str
    text: str     # 한 줄. 앞뒤 빈칸은 없다
    mark: str = ""


def _texts(lines) -> List[str]:
    return [t for t in map(one_line, lines) if t]


def _marked(lines, mark: str) -> list:
    return [(t, mark) for t in _texts(lines)]


def _parts(lines: list):
    """펜스 밖의 줄은 글자로, 펜스는 안의 줄 목록으로 차례대로 낸다. 닫히지 않은 펜스가 있으면 None."""
    text = "\n".join(lines) + "\n"
    out, pos = [], 0
    for a, b in section6.fence_spans_in(text):
        if b == len(text):   # 닫힌 펜스는 마지막 줄바꿈 앞에서 끝난다
            return None
        out += text[pos:a].split("\n")[:-1]
        out.append(text[a:b].split("\n")[1:-1])
        pos = b + 1
    return out + text[pos:].split("\n")[:-1]


def _unload(lines: list) -> list:
    pad = raw_source.LOAD_INDENT
    return [line[len(pad):] if line.startswith(pad) else line for line in lines]


def _received_rows(lines: list) -> list:
    """framing 기록의 원문 절 — `### ` 로 시작하는 줄은 저자가 쓴 구분 줄이다. 직접 친 글이 아닌 구분 줄이 한 번 나오면
    그 뒤는 모두 표시한다 — 받은 글 속에 든 구분 줄은 진짜와 글자로 가를 수 없다."""
    out, mark, pasted = [], WHO_UNKNOWN, False
    for line in lines:
        if line.startswith(_RECEIVED):
            pasted = pasted or line[len(_RECEIVED):].split(" · ")[0].strip() != _TYPED
            mark = WHO_UNKNOWN if pasted else ""
        else:
            out += _marked([line], WHO_UNKNOWN if line.startswith("### ") else mark)
    return out


def _answer(question: str, text: str, tag=None) -> str:
    return "질문: 「%s」 · 답%s: %s" % (question, "(%s)" % tag if tag else "", text)


def _asked_rows(lines: list) -> list:
    """framing 기록의 질문 전체 절 — 답과 고른 풀이만 하신 말이다. 고르지 않은 풀이는 사용자가 적은 말만 싣는다."""
    out, question = [], ""
    for line in _texts(lines):
        answer, reading = _ANSWER_RE.fullmatch(line), parse_reading_line(line)
        if line.startswith(("- 물은 것:", "- 확인 질문:")):
            question = line.partition(":")[2].strip()
        elif answer:
            if answer.groups() != _NO_ANSWER:
                out.append((_answer(question, answer.group(2), answer.group(1)), ""))
        elif reading:
            _, verdict, said = reading
            if verdict == "고름":
                out.append((line[2:], ""))
            elif said:
                out.append(("확인 질문: %s — %s — 사용자가 적은 말: 「%s」" % (question, verdict, said), ""))
        elif not line.startswith(("### 라운드 ", "- 선택지:")):
            out.append((line, WHO_UNKNOWN))
    return out


def _framing_rows(parts: list) -> list:
    out = []
    for part in parts:
        if isinstance(part, str):
            out += _marked([part], WHO_UNKNOWN)
            continue
        lines = _unload(part)
        read = {AUDIT_HEADINGS[0]: _received_rows, AUDIT_HEADINGS[1]: _asked_rows}.get(lines[0] if lines else "")
        out += read(lines[1:]) if read else _marked(lines, WHO_UNKNOWN)
    return out


def _record_body(lines: list):
    """의도 맞추기 기록이면 머리 뒤의 줄, 아니면 None."""
    head = [i for i, line in enumerate(lines) if line.strip() == "---"][:2]
    if len(head) == 2 and not _texts(lines[:head[0]]) and _RECORD_TYPE in _texts(lines[head[0]:head[1]]):
        return lines[head[1] + 1:]
    return None


def _round_rows(asked: list, said: list) -> list:
    """한 라운드의 줄 — 받아들인 추천은 질문마다 하나. 받은 답은 그 줄들에 다 들어 있을 때만 따로 싣지 않는다."""
    out = []
    for q in asked:
        if q["tag"].startswith(_ACCEPTED):
            out.append(("질문: 「%s」 · 추천(모델이 쓴 글): %s · 받은 답: %s" % (q["question"], q["advice"], " ".join(said) or "찾지 못함"),
                        "" if said else WHO_UNKNOWN))
    if asked and all(q["tag"] == _ACCEPTED for q in asked) and len(said) == 1:
        return out
    return out + [(t, "") for t in said]


def _record_rows(lines: list) -> tuple:
    """의도 맞추기 기록의 머리 뒤 — 원문 절의 펜스와 `받은 답:` 펜스만 하신 말이다. (줄, 읽지 못한 까닭)."""
    parts = _parts(lines)
    if parts is None:   # 어느 펜스가 어긋났는지 알 수 없어, 모델의 글이 원문 펜스 안에 들었을 수 있다
        return _marked(lines, WHO_UNKNOWN), ["기록 안에 닫히지 않은 펜스가 있다"]
    heads = [part.rstrip() for part in parts if isinstance(part, str) and part.rstrip() in (_SUMMARY,) + _SECTIONS]
    if heads[:1] == [_SUMMARY]:
        heads = heads[1:]
    if heads != list(_SECTIONS):   # 받은 글이나 메모 속의 제목이 절을 바꿨거나, 어긋난 펜스가 제목을 삼켰을 수 있다
        return _marked(lines, WHO_UNKNOWN), ["기록의 절 제목 넷이 빠졌거나 겹치거나 차례가 다르다. 또는 `## 요약` 이 둘 이상이거나 맨 앞에 있지 않다"]
    out, problems, section, asked, waiting = [], [], "", [], False

    def close_round():
        left = _round_rows(asked, [])
        if left:
            problems.append("추천을 받아들인 질문 %d개의 받은 답을 찾지 못했다" % len(left))
        out.extend(left)
        asked.clear()

    for part in parts:
        if isinstance(part, list):
            if section == _ROUNDS and waiting and _texts(part):
                out += _round_rows(asked, _texts(part))
                asked.clear()
            elif section not in _BY_MODEL:
                out += _marked(part, "" if section == _ORIGINAL else WHO_UNKNOWN)
            waiting = False
            continue
        line = one_line(part)
        if not line:
            continue
        waiting = section == _ROUNDS and line == "받은 답:"
        question, tag = _ASKED_RE.fullmatch(line), _TAG_RE.fullmatch(line)
        if part.startswith("## "):
            close_round()
            section = line
        elif section in _BY_MODEL or waiting:
            pass
        elif section == _ROUNDS and line.startswith("### 라운드 "):
            close_round()
        elif section == _ROUNDS and question:
            asked.append({"question": question.group(1), "advice": "", "tag": ""})
        elif asked and line.startswith(_ADVICE):
            asked[-1]["advice"] = _ADVICE_END_RE.split(line[len(_ADVICE):])[0]
        elif asked and tag:
            asked[-1]["tag"] = tag.group(1)
        else:
            out.append((line, WHO_UNKNOWN))
    close_round()
    return out, problems


def _item_rows(sid: str, rest: str, following: list) -> tuple:
    """§6 의 번호 항목 하나 → ([(글, 표시)], [읽지 못한 까닭])."""
    parts = _parts(following)
    if parts is None:
        return _marked(following, WHO_UNKNOWN), ["닫히지 않은 펜스가 있다"]
    kind = raw_source.label_kind(rest) if sid == "S1" else None
    if kind == "raw":
        return _framing_rows(parts), []
    mark, _, label = rest.partition(" ")
    mark = mark.replace("\ufe0f", "")
    lines = []
    for part in parts:
        lines += _unload(part) if isinstance(part, list) else [_QUOTE_RE.sub("", part)]
    if sid != "S1" and mark == "☑":
        said = _texts(lines)
        return ([(" ".join([one_line(label)] + said), "")] if said or not label.endswith(":") else []), []
    lead = [] if rest.endswith(":") else _marked([label], WHO_UNKNOWN)   # 라벨과 말이 한 줄에 섞였다
    if sid != "S1":
        return lead + _marked(lines, "" if mark == raw_source.ANCHOR_MARK else WHO_UNKNOWN), []
    record = _record_body(lines)
    if record is not None:
        rows, problems = _record_rows(record)
        return lead + rows, problems
    shortened = kind in ("lost", "unloadable") or "seed 전문" in rest
    return lead + _marked(lines, MODEL_SHORTENED if shortened else WHO_UNKNOWN), []


def statement_rows(section6_text: str, source: str) -> Tuple[List[Row], List[str]]:
    """`## 6. 사용자 원문` 절이 든 글(제목 줄부터의 절이나 묶음 전체) → (줄, 읽지 못한 까닭)."""
    section6_text = section6_text.replace("\r\n", "\n")
    body = section6.body(section6_text)
    if body is None:
        return [], section6.ambiguities(section6_text) or ["`## 6. 사용자 원문` 절이 없다"]
    items, refused = brief_body.anchor_items(body)
    problems = ["§6 본문 %d째 줄: %s" % (n, brief_body.ANCHOR_REASON_TEXT[why]) for n, why in refused]
    if not items and not refused:
        problems.append("§6 에 번호 항목이 없다")
    starts = [n for n, _, _ in brief_body.anchor_lines(body)[0]]   # `items` 와 같은 차례
    refused_at = {n for n, _ in refused}
    stray = [str(n) for n, line in enumerate(brief_body.split_lines(body), 1)
             if n < min(starts, default=n + 1) and line.strip() and n not in refused_at and not line.startswith(_NOTICES)]
    if stray:
        problems.append("§6 본문 %s째 줄: 첫 번호 항목 앞의 글이라 어느 항목의 글인지 가르지 못한다" % " · ".join(stray))
    rows = []
    for start, (sid, rest, following) in zip(starts, items):
        cut = min((n - start for n in refused_at if start <= n <= start + len(following)), default=None)
        if cut is None:
            found, why = _item_rows(sid, rest, following)
            problems += ["%s: %s" % (sid, w) for w in why or ([] if found else ["실린 글이 없다"])]
        else:   # 거부된 줄이 다른 항목의 머리일 수 있어, 거기부터는 이 항목의 글로 치지 않는다
            found = _item_rows(sid, rest, following[:cut - 1])[0] if cut else _marked([rest], WHO_UNKNOWN)
            found += _marked([_QUOTE_RE.sub("", line) for line in following[max(cut - 1, 0):]], WHO_UNKNOWN)
        if any(row.rid.partition("#")[0] == sid for row in rows):   # 줄 번호가 겹치면 처리를 어느 글에 적었는지 알 수 없다
            problems.append("%s: 번호가 두 번 있다 — 뒤의 것은 줄로 싣지 않았다" % sid)
            continue
        rows += [Row("%s#%d" % (sid, n), source, text, mark) for n, (text, mark) in enumerate(found, 1)]
    return rows, problems


def current_original(data: bytes) -> list:
    """새 형식의 원자료 사본에서 지금 판의 구간들 — 출처와 라벨마다 마지막으로 통째로 다시 옮긴 구간부터다
    (`team_files.extend_original` 이 견주는 구간과 같다). 읽지 못하면 `roadmap_model.FormatError`."""
    groups = {}
    for section in team_files.parse_original(data):
        group = groups.setdefault((section.source, section.label), [])
        if team_files.REAPPENDED in section.note.split(" · "):
            group.clear()
        group.append(section)
    return [section for group in groups.values() for section in group]


def original_rows(data: bytes, name: str) -> Tuple[List[Row], List[Tuple[str, str]]]:
    """원자료 사본의 지금 판 → (줄, [(출처, 해시가 붙은 읽지 못한 까닭)]). `name` 은 사본의 파일 이름.

    번호는 출처마다 따로 매긴 것이라 겹친다. 같은 말을 옮긴 항목은 한 번만 싣고(framing 기록과 그것을 실은 S1 · 결과물과 그 감사
    기록), 그 밖에는 뒤 출처의 항목이 같은 번호의 줄 번호를 잇는다."""
    try:
        sections = current_original(data)
    except roadmap_model.FormatError as e:
        return [], [("", stamp(str(e), data))]
    raw, asked, said = team_files.LABELS
    texts, items, framed, rows, problems, count = {}, {}, set(), [], [], {}
    for s in sections:
        parts = texts.setdefault(s.source, {})
        parts[s.label] = parts.get(s.label, "") + s.body.decode("utf-8").replace("\r\n", "\n")
    for source, parts in texts.items():
        found = {}
        if said in parts:
            numbered, why = statement_rows(parts[said], source)
            for row in numbered:
                found.setdefault(row.rid.partition("#")[0], []).append((row.text, row.mark))
        else:
            framed.add(source)
            found["S1"] = _framing_rows([parts[label].split("\n") for label in (raw, asked) if label in parts])
            why = [] if found["S1"] else ["실린 글이 없다"]
        problems += [(source, stamp(w, "".join(parts.values()).encode("utf-8"))) for w in why]
        for sid, cells in found.items():
            if not any(cells == items[other].get(sid) for other in items
                       if source in framed or other in framed or team_check.audit_of(other) == source or team_check.audit_of(source) == other):
                at = count.get(sid, 0)
                count[sid] = at + len(cells)
                rows += [Row("%s#%d" % (sid, at + n), "%s · %s" % (name, source.rpartition("/")[2]), text, mark)
                         for n, (text, mark) in enumerate(cells, 1)]
        items[source] = found
    return rows, problems


def item_rows(key: str, item: Item, source: str) -> List[Row]:
    if item.kind == "알림":
        texts = []
    elif item.kind == "고름":
        texts = [_answer(item.question, one_line(item.text))]
    else:
        texts = _texts(item.text.split("\n"))
        if texts and item.question:   # 「그래」 같은 답은 질문 없이 읽을 수 없다
            texts[0] = _answer(item.question, texts[0])
    decided = [t for t in item.overrides if _DECIDED_RE.fullmatch(t)]
    if texts and decided:   # 확정 항목은 표에 줄이 없어, 뒤집은 말의 줄에 함께 싣는다
        texts[0] += " · 바꾼 확정: " + ", ".join(decided)
    return [Row("%s#%d" % (key, n), source, text) for n, text in enumerate(texts, 1)]


def unnumbered_lines(brief: str) -> Tuple[List[str], List[str]]:
    """원본 결과물 §2–§5 에서 에픽 묶음에 실리지 않는 줄(제목은 뺀다) → (`§3 OQ5 · 글` 꼴의 줄, 읽지 못한 까닭)."""
    out, problems = [], []
    for num in "2345":
        try:
            body = roadmap_model.brief_section(brief, num)
        except roadmap_model.FormatError as e:
            problems.append(str(e))
            continue
        carried, question = set(), ""
        if num == "4":
            for head, more in brief_body.section4_items(body):
                if roadmap_model.KEY_RE.search("\n".join([head] + more)) or roadmap_model.RC_RE.search(head):
                    carried.update([head] + more)
        elif num == "5":
            carried.update(l.strip() for found in roadmap_model.section5_lines(body).values() for l in found)
        for line in brief_body.split_lines(body):
            text = one_line(line)
            oq = brief_body.leading_oq(line) if num == "3" else None
            if oq or line[:1].strip():
                question = oq or ""
            if (not text or oq or line.strip() in carried or section6.ATX_HEADING_RE.match(line)
                    or num == "2" and roadmap_render.C_LINE_RE.match(line)
                    or num == "5" and roadmap_model.RISK_LINE_RE.match(line)):
                continue
            out.append("§%s%s · %s" % (num, " " + question if question else "", re.sub(r"^[-*] ", "", text)))
    return out, problems


# ── 쓴 자리 표 ─────────────────────────────────────────────────────────────────

TABLE_TYPE = "user-said-table"
COLUMNS = ("줄", "출처", "하신 말", "처리", "자리 또는 이유")
UNREAD_HEADING, REFERENCE_HEADING = "## 읽지 못한 출처", "## 참고"
VERDICTS = USED, TO_ASK, CHANGED, ELSEWHERE, UNRELATED = ("반영", "물을 것", "바뀜", "다른 에픽", "무관")
OUTSIDE_SPEC = ("첫 메시지", "일하는 방식")   # 설계문서에 자리가 없는 「반영」
NO_WORDS = "없음"
HELD_HEADING = "### 표에 있던, 확인되지 않은 말"
READ_MARK = "직접 읽음:"

_RID_RE = re.compile(r"(?:S[1-9][0-9]*|%s)#[1-9][0-9]*" % _KEY)
_PIPE_RE = re.compile(r"(?<!\\)\|")
_RANGE_RE = re.compile(r"%s\s*~\s*(\S+)" % UNRELATED)
_READ_MARK_RE = re.compile(r"직접 읽음(?:\s*:)+")
_STAMP_RE = re.compile(r" · 내용 [0-9a-f]{12}$")
_UNREAD_RE = re.compile(r"- (.+?) — (.+?)(?:[\s·—(]*%s\s*(.*))?" % READ_MARK)


class Entry(NamedTuple):
    row: Row
    verdict: str = ""
    where: str = ""


class ParsedTable(NamedTuple):
    entries: List[Entry]
    unread: List[Tuple[str, str, str]]   # (자리, 이유, 직접 읽은 기록)
    problems: List[str]
    held: List[Entry] = []   # `## 참고` 에 옮겨 둔, 하신 말인지 확인되지 않은 줄


def stamp(why: str, data: bytes) -> str:
    """읽지 못한 까닭에 그 내용의 짧은 해시를 붙인다 — 「직접 읽음」 기록은 내용이 그대로일 때만 이어진다."""
    return "%s · 내용 %s" % (why, hashlib.sha256(data).hexdigest()[:12])


def _cell(text: str) -> str:
    return text.strip().replace("|", "\\|").replace("\n", "<br>")


def _same(row: Row) -> tuple:
    """같은 줄인지 견주는 값 — 묶음의 원문은 글까지 본다. 항목의 열쇠는 이미 글에서 나온다."""
    return row.rid, _cell(row.text) if row.rid.startswith("S") else ""


def _parse_row(line: str):
    """표의 한 줄 → Entry, 머리와 구분 줄이면 None, 읽지 못하면 까닭."""
    cells = [c.strip().replace("\\|", "|").replace("<br>", "\n") for c in _PIPE_RE.split(line)]
    if cells[0] or cells[-1] or len(cells) < 3:
        return "표의 줄이 | 로 시작하고 끝나지 않는다"
    cells = cells[1:-1]
    if len(cells) != len(COLUMNS):
        return "칸이 %d개다(%d개여야 한다)" % (len(cells), len(COLUMNS))
    if tuple(cells) == COLUMNS or all(roadmap_model.SEP_CELL_RE.fullmatch(c) for c in cells):
        return None
    rid, source, text, verdict, where = cells
    if not _RID_RE.fullmatch(rid):
        return "줄 번호가 `S1#1` · `U-1234abcd#1` 꼴이 아니다: %r" % rid
    mark = next((m for m in (MODEL_SHORTENED, WHO_UNKNOWN) if source.endswith(" (%s)" % m)), "")
    return Entry(Row(rid, source[:-len(mark) - 3] if mark else source, text, mark), verdict, where)


def parse_table(text: str) -> ParsedTable:
    """`## 참고` 앞의 모든 줄과 `## 참고` 에 옮겨 둔 줄을 읽는다 — 읽지 못한 줄은 `problems` 에 줄 번호와 함께 낸다."""
    entries, unread, problems, held, in_unread, in_reference = [], [], [], [], False, False
    rows = entries
    if roadmap_model.frontmatter(text).get("type") != TABLE_TYPE:
        return ParsedTable([], [], ["머리말이 type: %s 꼴이 아니다" % TABLE_TYPE])
    lines = [line.strip() for line in text.split("\n")]
    start = lines.index("---", 1) + 1
    for n, line in enumerate(lines[start:], start + 1):
        if line == REFERENCE_HEADING or in_reference and line.startswith("### "):
            in_unread, in_reference = False, True
            rows = held if line == HELD_HEADING else None
        elif rows is None:   # `## 참고` 의 나머지는 `list` 가 매번 새로 쓴다
            continue
        elif line == UNREAD_HEADING:
            in_unread = True
        elif in_unread and line.lstrip("- ").startswith(READ_MARK) and unread:   # 기록을 다음 줄에 적었다
            unread[-1] = unread[-1][:2] + (line.partition(READ_MARK)[2].strip(),)
        elif in_unread and line:
            m = _UNREAD_RE.fullmatch(line)
            if m:
                unread.append((m.group(1), m.group(2), (m.group(3) or "").strip()))
            else:
                problems.append("%d줄: `- 자리 — 이유` 꼴이 아니다" % n)
        elif line:
            got = _parse_row(line)
            if isinstance(got, Entry) and any(e.row.rid == got.row.rid for e in entries + held):
                problems.append("%d줄: 줄 번호 %s 이 두 번 있다" % (n, got.row.rid))
            elif isinstance(got, Entry):
                rows.append(got)
            elif got:
                problems.append("%d줄: %s" % (n, got))
    return ParsedTable(entries, unread, problems, held)


def expand_ranges(entries: List[Entry]) -> List[Entry]:
    """`무관 ~S1#9` 를 그 줄까지의 빈 줄마다 같은 이유의 `무관` 으로 푼다. 끝 줄을 찾지 못한 범위는 그대로 둔다."""
    out, at = list(entries), {e.row.rid: i for i, e in enumerate(entries)}
    for i, e in enumerate(entries):
        m = _RANGE_RE.fullmatch(e.verdict)
        end = at.get(m.group(1), -1) if m else -1
        if end >= i:
            out[i] = e._replace(verdict=UNRELATED)
            for j in range(i + 1, end + 1):
                if not out[j].verdict:
                    out[j] = out[j]._replace(verdict=UNRELATED, where=e.where)
    return out


def settled(table: ParsedTable, key: str, item: Item) -> bool:
    """이 말의 줄이 모두 처리와 함께 표에 있나. 표의 줄이 되지 않는 말(알림)은 아니다."""
    done = {(e.row.rid, _cell(e.row.text)) for e in expand_ranges(table.entries) if e.verdict in VERDICTS}
    rows = item_rows(key, item, "")
    return bool(rows) and all((row.rid, _cell(row.text)) in done for row in rows)


def merge_table(old: ParsedTable, rows: List[Row]) -> List[Entry]:
    """지금 줄마다 적어 둔 처리를 물려준다. 번호가 지금 출처에 없는 옛 줄은 뒤에 남긴다 — 출처를 읽지 못한 것일 수 있다."""
    kept = expand_ranges(old.entries)
    said = {_same(e.row): e for e in kept + old.held}
    here = {row.rid for row in rows}
    return ([said[_same(row)]._replace(row=row) if _same(row) in said else Entry(row) for row in rows]
            + [e for e in kept if e.row.rid not in here])


def hold_unconfirmed(old: ParsedTable, entries: List[Entry], keys) -> Tuple[List[Entry], List[Entry]]:
    """하신 말인지 확인되지 않은 열쇠의 줄을 표에서 뺀다 → (표의 줄, `## 참고` 에 둘 줄).
    빈 줄도 둔다 — 확인되어 돌아올 때 새 줄로 치면 `뒤집음:` 이 지휘자가 고친 처리를 다시 덮는다."""
    out = [e for e in entries if e.row.rid.partition("#")[0] in keys]
    here = {e.row.rid for e in entries}
    return [e for e in entries if e not in out], out + [e for e in old.held if e.row.rid not in here]


def fresh_rows(old: ParsedTable, entries: List[Entry]) -> List[str]:
    """옛 표에 없던 줄과 글이 달라진 줄의 번호."""
    said = {_same(e.row) for e in old.entries + old.held}
    return [e.row.rid for e in entries if _same(e.row) not in said]


def apply_overrides(old: ParsedTable, entries: List[Entry], items: dict) -> Tuple[List[Entry], List[str]]:
    """`뒤집음:` 이 가리킨 줄을 「바뀜」 으로 채운다 → (줄, 알릴 것). 전에 채웠던 줄은 지휘자가 고쳤을 수 있어 다시 채우지 않는다."""
    out, notices = list(entries), []
    before, fresh = {e.row.rid for e in old.entries + old.held}, set(fresh_rows(old, entries))
    for key, item in items.items():
        for target in item.overrides if item.kind != "알림" else ():
            if _DECIDED_RE.fullmatch(target):
                continue
            hit = [i for i, e in enumerate(out) if e.row.rid == target or e.row.rid.startswith(target + "#")]
            said, winner = "%s 의 `뒤집음: %s`" % (key, target), key + "#1"
            if len(hit) != 1:
                notices.append("%s — %s" % (said, "줄이 여럿이라 어느 줄인지 모른다" if hit else "이 표에 그 줄이 없다"))
            elif out[hit[0]].row.rid in before & fresh:
                notices.append("%s — 가리킨 줄의 글이 달라져 「%s」 으로 채우지 않았다" % (said, CHANGED))
            elif winner not in before or out[hit[0]].row.rid not in before:
                out[hit[0]] = out[hit[0]]._replace(verdict=CHANGED, where=winner)
            elif out[hit[0]].verdict != CHANGED:
                notices.append("%s — 가리킨 줄의 처리가 「%s」 이 아니다" % (said, CHANGED))
    return out, notices


def override_problem(target: str, rows: List[Row], ids, counted: bool = True) -> str:
    """`뒤집음:` 에 적을 수 없는 값인 까닭 — 없으면 빈 글. `ids` 는 로드맵이 아는 결과물 번호, `counted` 는 그것이 전부인지다."""
    if _DECIDED_RE.fullmatch(target):
        return "" if target in ids else "로드맵이 아는 번호가 아니다" if counted else (
            "에픽에 배정된 번호에는 없다. 로드맵의 번호를 다 세지 못해 있는 번호인지는 확인하지 못했다")
    hit = [r.rid for r in rows if r.rid == target or r.rid.startswith(target + "#")]
    if len(hit) == 1:
        return ""
    return "줄이 %d개라 하나를 골라 적어야 한다(%s … %s)" % (len(hit), hit[0], hit[-1]) if hit else "이 에픽의 줄에서 찾지 못했다"


def merge_unread(old: List[Tuple[str, str, str]], unread: List[Tuple[str, str]]) -> List[Tuple[str, str, str]]:
    """읽지 못한 자리에 앞서 적은 「직접 읽음」 기록을 붙인다 — 그때와 같은 내용임을 해시로 알 때만(`stamp`).
    이유에 든 남의 글이 기록이나 칸 구분으로 읽히지 않게 바꾼다."""
    read = {(place, why): record for place, why, record in old if _STAMP_RE.search(why)}
    out = []
    for pair in unread:
        place, why = (_READ_MARK_RE.sub(READ_MARK[:-1], one_line(s)) for s in pair)
        place = place.replace(" — ", " - ")
        out.append((place, why, read.get((place, why), "")))
    return list(dict.fromkeys(out))


def _verdict_problem(entry: Entry, rids: set, epics: List[str]) -> str:
    """한 줄의 처리가 잘못된 까닭 — 없으면 빈 글. 범위는 푼 뒤라, 남아 있으면 잘못된 범위다."""
    _row, verdict, where = entry
    if not verdict:
        return "처리가 비었다"
    if verdict not in VERDICTS:
        name, tilde, _end = verdict.partition("~")
        if tilde and name.strip() == UNRELATED:
            return "범위의 끝 줄을 이 줄 뒤에서 찾지 못했다: %r" % verdict
        return ("범위로 적을 수 있는 처리는 「%s」 뿐이다: %r" % (UNRELATED, verdict) if tilde and name.strip() in VERDICTS
                else "모르는 처리다: %r" % verdict)
    if not where:
        return "「%s」 의 다섯째 칸이 비었다" % verdict
    if verdict == CHANGED and where not in rids - {entry.row.rid}:
        return "「%s」 의 다섯째 칸은 표에 있는 다른 줄의 번호 하나여야 한다: %r" % (verdict, where)
    if verdict == ELSEWHERE and where not in epics:
        return "「%s」 의 다섯째 칸은 로드맵에 있는 다른 에픽의 번호 하나여야 한다: %r" % (verdict, where)
    return ""


def table_problems(entries: List[Entry], rows: List[Row], epics: List[str]) -> List[str]:
    """지금 출처의 줄 가운데 표에 없는 것과, 표에서 비었거나 틀린 줄 — `줄 번호 — 까닭`. `epics` 는 로드맵의 다른 에픽이다."""
    entries = expand_ranges(entries)
    said, rids = {_same(e.row) for e in entries}, {e.row.rid for e in entries}
    why = {r.rid: "지금 원문의 글이 표에 적힌 글과 다르다" if r.rid in rids else "표에 없는 줄이다" for r in rows if _same(r) not in said}
    for e in entries:
        why.setdefault(e.row.rid, _verdict_problem(e, rids, epics))
    return ["%s — %s" % pair for pair in why.items() if pair[1]]


def spec_problems(entries: List[Entry], spec: str, said: str, table: str) -> Tuple[List[str], List[Tuple[str, int]]]:
    """설계문서와 맞지 않는 것 → (까닭, 설계문서에 자리가 없는 「반영」 의 이름마다 수).
    `said` · `table` 은 머리의 두 칸에 있어야 할 값이다."""
    head = roadmap_model.frontmatter(spec)
    out = []
    for key, want in (("user_words", said), ("user_words_table", table)):
        got = roadmap_model.unquote(head.get(key, ""))
        if got != want:
            out.append("설계문서 머리의 `%s` — %s" % (key, "%r 인데 %r 여야 한다" % (got, want) if got else "값이 없다. %r 여야 한다" % want))
    places = cbc.design_sections(spec), cbc.acceptance_ids(spec) or [], cbc.heading_parts(spec) | set(OUTSIDE_SPEC)
    used = [e for e in entries if e.verdict == USED and e.where]
    for e in entries:
        why = "「%s」 이 남았다" % TO_ASK if e.verdict == TO_ASK else cbc.location_problem(e.where, *places) if e in used else None
        if why and e in used and not (cbc.SECTION_TOKEN_RE.search(e.where) or cbc.AC_TOKEN_RE.search(e.where)):
            why += " — 받는 꼴: `§1` · `§1-2` · `AC1` · 설계문서의 `## ` 제목 · %s(뒤에 글자를 붙이지 않는다)" % " · ".join(
                "「%s」" % name for name in OUTSIDE_SPEC)
        if why:
            out.append("%s — %s" % (e.row.rid, why))
    return out, [(name, sum(1 for e in used if cbc.has_word(e.where, name))) for name in OUTSIDE_SPEC]


def _render_rows(entries: List[Entry]) -> List[str]:
    out = ["| %s |" % " | ".join(COLUMNS), "|" + "---|" * len(COLUMNS)]
    for row, verdict, where in entries:
        source = "%s (%s)" % (row.source, row.mark) if row.mark else row.source
        out.append("| %s |" % " | ".join(map(_cell, (row.rid, source, row.text, verdict, where))))
    return out


def render_table(epic: str, roadmap: str, entries: List[Entry], reference: List[str], unread: List[Tuple[str, str, str]],
                 held: List[Entry] = ()) -> str:
    out = ["---", "type: " + TABLE_TYPE, "epic: " + epic, "roadmap: " + roadmap, "---", ""] + _render_rows(entries)
    if unread:
        out += ["", UNREAD_HEADING, ""]
        out += ["- %s — %s%s" % (place, why, " · %s %s" % (READ_MARK, read) if read else "") for place, why, read in unread]
    if reference or held:
        out += ["", REFERENCE_HEADING, ""] + ([HELD_HEADING, ""] + _render_rows(held) + [""] if held else []) + list(reference)
    return "\n".join(out) + "\n"
