# -*- coding: utf-8 -*-
"""user_words_model.py — 하신 말 항목 · 열쇠 · 하신 말 파일의 꼴(에픽 맥락 이어받기 설계 §2).

순수 함수만 둔다 — 파일과 git 을 건드리지 않는다. 파일을 읽고 쓰는 쪽은 줄 끝을 바꾸지 않게 `newline=""` 로 연다
(글 안의 `\\r` 이 바뀌면 열쇠가 맞지 않는다).
"""
from __future__ import annotations

import hashlib
import json
import re
from dataclasses import dataclass, replace
from typing import List, NamedTuple, Tuple

KINDS = ("직접", "고름", "알림")
SECTION = "사용자 말"
FILE_TYPE = "user-said"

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


def _one_line(value) -> bool:
    return isinstance(value, str) and value.splitlines() == [value]


def _payload(item: Item) -> str:
    data = {name: getattr(item, attr) for name, attr in _FIELDS}
    out = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    for ch in _BREAKS:
        out = out.replace(ch, "\\u%04x" % ord(ch))
    return out


def item_key(item: Item) -> str:
    return "U-" + hashlib.sha256(_payload(item).encode("utf-8")).hexdigest()[:8]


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
    """`text` 뒤에 없는 열쇠의 항목만 덧붙인다. 덧붙인 것이 항목으로 읽히지 않으면 WordsError."""
    have = {key for key, _ in parse_file(text).items}
    added = []
    for item in items:
        _check(item)
        key = item_key(item)
        if key not in have:
            have.add(key)
            added.append((key, item))
    if not added:
        return text
    out = text + ("" if text.endswith("\n") else "\n") + "".join("\n" + _block(i) for _, i in added)
    read = parse_file(out).items
    if not all(pair in read for pair in added):
        raise WordsError("덧붙인 항목이 읽히지 않는다 — 파일에 닫히지 않은 펜스가 있는지 본다")
    return out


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
    head, items, problems, seen = {}, [], [], {}
    i = 0
    if lines[0] == "---" and "---" in lines[1:]:
        end = lines.index("---", 1)
        head = dict(l.split(": ", 1) for l in lines[1:end] if ": " in l)
        i = end + 1
    if head.get("type") != FILE_TYPE or not head.get("epic") or not head.get("roadmap"):
        problems.append("머리말이 type: %s · epic · roadmap 꼴이 아니다" % FILE_TYPE)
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
    return ParsedFile(head.get("epic", ""), head.get("roadmap", ""), head.get("moved_to", ""), items, problems)
