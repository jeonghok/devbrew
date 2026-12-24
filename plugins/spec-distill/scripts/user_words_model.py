# -*- coding: utf-8 -*-
"""user_words_model.py — 하신 말 항목 · 열쇠 · 하신 말 파일의 꼴(에픽 맥락 이어받기 설계 §2)과 원문을 줄로 가르기(§3).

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
import raw_source
import record_source
import section6
import seed_provenance
from seed_review_log import AUDIT_HEADINGS, one_line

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


# ── 원문을 줄로 가르기 ─────────────────────────────────────────────────────────

MODEL_SHORTENED = "모델이 줄인 글"
WHO_UNKNOWN = "누구의 글인지 가르지 못함"

_QUOTE_RE = re.compile(r"^\s*> ?")
# 첫 번호 항목 앞에 틀이 두는 안내 줄
_NOTICES = ("> **출처 표기**", record_source.READ_NOTE.partition(" — ")[0])
# framing 기록(`templates/interview-seed-audit-template.md`)
_RECEIVED = "### 받은 글 — "
_TYPED = "직접 친 글"
_ANSWER_RE = re.compile(r"- 당신이 답한 것(?: \((라벨|적음|라벨 · 적음)\))?: (.+)")
_NO_ANSWER = (None, "(답 없음)")
# 의도 맞추기 기록(`skills/intent-sync/SKILL.md` 걸음 2)
_RECORD_TYPE = "type: intent-record"
_ORIGINAL, _ROUNDS = "## 원문", "## 문답"
_BY_MODEL = ("## 뒤 단계로 넘김", "## 모델의 메모")
_SECTIONS = (_ORIGINAL, _ROUNDS) + _BY_MODEL
_ASKED_RE = re.compile(r"- Q[0-9]+ 물은 것: (.+)")
_ADVICE = "- 추천: "
_ADVICE_END_RE = re.compile(r" · (?:근거|내줌):")
_TAG_RE = re.compile(r"- 답: \[(추천 수락|직접 말함|추천 수락 · 직접 말함|답 없음)\]")
_ACCEPTED = "추천 수락"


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
        answer, reading = _ANSWER_RE.fullmatch(line), seed_provenance.parse_reading_line(line)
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
    heads = [part.rstrip() for part in parts if isinstance(part, str) and part.rstrip() in _SECTIONS]
    if heads != list(_SECTIONS):   # 받은 글이나 메모 속의 제목이 절을 바꿨거나, 어긋난 펜스가 제목을 삼켰을 수 있다
        return _marked(lines, WHO_UNKNOWN), ["기록의 절 제목 넷이 빠졌거나 겹치거나 차례가 다르다"]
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
        rows += [Row("%s#%d" % (sid, n), source, text, mark) for n, (text, mark) in enumerate(found, 1)]
    return rows, problems


def item_rows(key: str, item: Item, source: str) -> List[Row]:
    if item.kind == "알림":
        texts = []
    elif item.kind == "고름":
        texts = [_answer(item.question, one_line(item.text))]
    else:
        texts = _texts(item.text.split("\n"))
    return [Row("%s#%d" % (key, n), source, text) for n, text in enumerate(texts, 1)]
