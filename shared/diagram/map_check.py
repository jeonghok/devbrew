#!/usr/bin/env python3
"""지도(`map.md` · `modules/<id>.md`)의 목록을 읽고, 그림이 그 목록과 같은지 본다.

코드는 보지 않는다. 「같음」 은 그림과 목록이 같다는 뜻이고, 지도가 코드와 맞다는 뜻이 아니다.
지도의 꼴은 north-star 의 `references/map-format.md` 에 있다.

종료 코드: 0 · 1(목록 「어긋남」, 그림 「견주지 못함」, 찍지 않음) · 2(사용법, 지도를 읽지 못함, 지문을 쓰지 못함)
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
import tempfile
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

from drawing_match import (
    CAUSE_DRAWING, CAUSE_LISTING, Box, Link, Listing, Unreadable, differences, fingerprint, read_drawing, read_listing, read_stamp,
    with_stamp)

STATES = {"있음": "built", "앞으로": "planned", "안 정함": "open"}
STATE_NAMES = {value: name for name, value in STATES.items()}
CLASS_LINES = ("classDef planned stroke-dasharray: 8 4", "classDef open stroke-dasharray: 2 3")
# 앞의 둘은 파일 이름과 겹치고, 나머지는 연결이 빠지거나 Mermaid 가 그리지 못한다.
RESERVED = frozenset((
    "map", "project",
    "click", "call", "href", "style", "class", "classdef", "linkstyle", "subgraph", "direction", "end", "graph",
    "flowchart", "interpolate"))
SEPARATOR = " · "

_ID = r"[a-z][a-z0-9_]*"
_TEXT = r'"([^"|`]+)"'
HEADER_RE = re.compile(r"flowchart (?:TB|TD|BT|LR|RL)")
BOX_RE = re.compile(rf"({_ID})\[{_TEXT}\](?::::(planned|open))?")
LINK_RE = re.compile(rf"({_ID}) (-->|-\.->)(?:\|{_TEXT}\|)? ({_ID})")
ITEM_RE = re.compile(r"\s*([-*+]|\d+[.)])\s")

Lines = List[Tuple[int, str]]  # (파일에서의 줄 번호, 글)


class MapError(Exception):
    """목록이 지도의 문법에 맞지 않는다. `reasons` 는 어긋난 줄마다 하나다."""

    def __init__(self, reasons: List[str]) -> None:
        super().__init__("\n".join(reasons))
        self.reasons = reasons


@dataclass(frozen=True)
class MapDoc:
    listing: Listing
    block: str
    fingerprint: str


def _sections(text: str) -> Dict[str, List[Lines]]:
    """`## ` 제목마다 그 아래 줄들. 코드 펜스 안의 `## ` 는 제목이 아니다."""
    found: Dict[str, List[Lines]] = {}
    current: Lines = []
    fence = ""
    for number, raw in enumerate(text.split("\n"), 1):
        line = raw.rstrip()
        mark = re.match(r"(`{3,}|~{3,})", line)
        if mark:
            if not fence:
                fence = mark.group(1)
            elif line.startswith(fence) and not line.strip(fence[0]):
                fence = ""
        elif not fence and line.startswith("## "):
            current = []
            found.setdefault(line[3:].strip(), []).append(current)
            continue
        current.append((number, line))
    return found


def _one_section(sections: Dict[str, List[Lines]], title: str, reasons: List[str]) -> Lines:
    bodies = sections.get(title, [])
    if len(bodies) != 1:
        reasons.append(f"`## {title}` 절이 하나여야 하는데 {len(bodies)}개다")
    return bodies[0] if len(bodies) == 1 else []


def _block(lines: Lines, reasons: List[str]) -> Lines:
    """`## 구조` 의 mermaid 블록 하나."""
    blocks: List[Lines] = []
    inside = False
    for number, line in lines:
        if not inside and line == "```mermaid":
            inside = True
            blocks.append([])
        elif inside and line == "```":
            inside = False
        elif inside:
            blocks[-1].append((number, line))
    if lines and (len(blocks) != 1 or inside):
        reasons.append(f"`## 구조` 에 닫힌 ```mermaid 블록이 하나여야 한다(찾은 것 {len(blocks)}개)")
        return []
    return blocks[0] if blocks else []


def _read_block(lines: Lines, reasons: List[str]) -> Tuple[Dict[str, Tuple[str, str]], List[Link]]:
    """블록의 상자(id → 이름 · 상태)와 연결. 지도의 좁은 문법만 받는다."""
    boxes: Dict[str, Tuple[str, str]] = {}
    links: List[Tuple[int, str, Link]] = []
    classes = Counter()
    header = False

    def fault(number: int, why: str, line: str) -> None:
        reasons.append(f"{number}줄: {why}: {line}")

    for number, raw in lines:
        line = raw.strip()
        if not line:
            continue
        if not header:
            header = True
            if not HEADER_RE.fullmatch(line):
                fault(number, "블록의 첫 줄은 `flowchart <방향>` 이다", line)
            continue
        if line in CLASS_LINES:
            classes[line] += 1
            continue
        box, link = BOX_RE.fullmatch(line), LINK_RE.fullmatch(line)
        written = [box.group(2)] if box else [link.group(3) or ""] if link else []
        if any(SEPARATOR in text for text in written):
            fault(number, "이름과 연결의 글에는 ` · ` 를 쓰지 않는다", line)
        if box:
            if box.group(1) in RESERVED:
                fault(number, f"쓰지 않는 id `{box.group(1)}`", line)
            if box.group(1) in boxes:
                fault(number, f"id `{box.group(1)}` 의 상자 줄이 이미 있다", line)
            boxes.setdefault(box.group(1), (box.group(2), box.group(3) or "built"))
        elif link:
            state = "built" if link.group(2) == "-->" else "planned"
            links.append((number, line, Link(link.group(1), link.group(4), link.group(3) or "", state)))
        else:
            fault(number, "상자 하나나 연결 하나로 읽히지 않는다", line)
    if lines:
        reasons.extend(f"블록에 `{line}` 줄이 하나여야 한다" for line in CLASS_LINES if classes[line] != 1)
    for number, line, link in links:
        ends = list(dict.fromkeys((link.source, link.target)))
        for end in ends:
            if end not in boxes:
                fault(number, f"`{end}` 의 상자 줄이 없다", line)
        if link.state == "built" and any(boxes.get(end, ("", "built"))[1] != "built" for end in ends):
            fault(number, "앞으로 만들거나 안 정한 상자에 닿는 연결은 점선이다", line)
    return boxes, [link for _, _, link in links]


def _read_modules(lines: Lines, boxes: Dict[str, Tuple[str, str]], reasons: List[str]) -> Dict[str, str]:
    """`## 모듈` 줄마다 id → 스택. 블록의 상자와 id · 이름 · 상태가 같은지 함께 본다.

    목록의 줄이거나 칸을 나눈 줄이면 모듈 줄로 보고, 꼴이 다르면 어긋난 줄로 낸다.
    """
    stacks: Dict[str, str] = {}
    for number, line in lines:
        if not ITEM_RE.match(line) and SEPARATOR not in line:
            continue
        cells = line.split(SEPARATOR, 4)
        folder, _, role = cells[-1].partition(" — ")
        if (len(cells) != 5 or not re.fullmatch(r"- \*\*.+\*\*", cells[0]) or not all(cells) or not folder or not role
                or SEPARATOR in folder):
            reasons.append(f"{number}줄: `- **<이름>** · <id> · <상태> · <스택> · <폴더> — <역할>` 로 읽히지 않는다: {line}")
            continue
        name, box_id, state, stack = cells[0][4:-2], *cells[1:4]
        if state not in STATES:
            reasons.append(f"{number}줄: 모르는 상태 `{state}`: {line}")
        if box_id in stacks:
            reasons.append(f"{number}줄: `{box_id}` 의 줄이 이미 있다: {line}")
        elif box_id not in boxes:
            reasons.append(f"{number}줄: `## 구조` 에 상자 `{box_id}` 가 없다: {line}")
        else:
            box_name, box_state = boxes[box_id]
            if name != box_name:
                reasons.append(f"{number}줄: 이름이 `## 구조` 의 `{box_name}` 과 다르다: {line}")
            if state in STATES and STATES[state] != box_state:
                reasons.append(f"{number}줄: 상태가 `## 구조` 의 `{STATE_NAMES[box_state]}` 과 다르다: {line}")
        stacks[box_id] = "" if stack == "—" else stack
    reasons.extend(f"`## 모듈` 에 `{box_id}` 의 줄이 없다" for box_id in boxes if box_id not in stacks)
    return stacks


def parse_map(text: str) -> MapDoc:
    """지도의 목록을 읽는다. 어긋난 것이 하나라도 있으면 MapError."""
    reasons: List[str] = []
    sections = _sections(text)
    block = _block(_one_section(sections, "구조", reasons), reasons)
    modules = _one_section(sections, "모듈", reasons)
    boxes, links = _read_block(block, reasons)
    stacks = _read_modules(modules, boxes, reasons)
    if reasons:
        raise MapError(reasons)
    listing = Listing(tuple(Box(i, name, stacks[i], state) for i, (name, state) in boxes.items()), tuple(links))
    source = "\n".join(line for _, line in block)
    rows = "\n".join(line for _, line in modules if line.startswith("- "))
    return MapDoc(listing, source, fingerprint(source + "\n" + rows))


def extracted(doc: MapDoc, tools: Path) -> Listing:
    """추출기가 읽은 목록. 우리가 읽은 상자나 연결과 다르면 Unreadable.

    이름과 글은 추출기가 다듬으므로(`<T>` · `_x_`) 여기서 견주지 않는다. 그림과는 우리가 읽은 글자로 견준다.
    """
    theirs = read_listing(doc.block, tools)
    reasons = []
    for what, ours, read in (
            ("상자", [b.id for b in doc.listing.boxes], [b.id for b in theirs.boxes]),
            ("연결", [f"{k.source} → {k.target}({k.state})" for k in doc.listing.links],
             [f"{k.source} → {k.target}({k.state})" for k in theirs.links])):
        reasons += [f"추출기가 읽지 않은 {what}: {one}" for one in (Counter(ours) - Counter(read)).elements()]
        reasons += [f"추출기만 읽은 {what}: {one}" for one in (Counter(read) - Counter(ours)).elements()]
    if reasons:
        raise Unreadable(CAUSE_LISTING, reasons)
    return theirs


def drawing_paths(md: Path) -> Tuple[Path, Path]:
    """그 지도의 그림 두 파일(HTML, SVG)."""
    folder = md.absolute().parent
    if md.stem != "map":
        folder = folder.parent
    return folder / "diagrams" / f"{md.stem}.html", folder / "diagrams" / f"{md.stem}.svg"


def compare(doc: MapDoc, sources: Dict[Path, str], unread: List[str], tools: Path) -> Tuple[str, List[str], Sequence[str]]:
    """(그림의 값, 짚은 것, 한도를 넘은 것). `sources` 는 파일마다 그림의 글, `unread` 는 읽지 못한 파일의 까닭이다."""
    try:
        over_budget = extracted(doc, tools).over_budget
    except Unreadable as error:
        return "견주지 못함", [f"{error.cause}: {reason}" for reason in error.reasons], ()
    unread, different = list(unread), []
    for path, source in sources.items():
        try:
            drawing = read_drawing(source, tools, is_svg=path.suffix == ".svg")
            different += [f"{path.name}: {one}" for one in differences(doc.listing, drawing)]
        except Unreadable as error:
            unread += [f"{path.name}: {error.cause}: {reason}" for reason in error.reasons]
    if unread:
        return "견주지 못함", unread, over_budget
    return ("다름" if different else "같음"), different, over_budget


def stamp_state(doc: MapDoc, sources: Dict[Path, str]) -> str:
    stamps = [read_stamp(source) for source in sources.values()]
    if len(stamps) < 2 or None in stamps:
        return "없음"
    return "같음" if set(stamps) == {doc.fingerprint} else "낡음"


def _write(files: Dict[Path, str], folder: Path) -> bool:
    """`folder` 의 두 그림을 바꾼다. 옆에 새 글과 원본의 사본을 다 쓴 뒤에 바꿔 넣어, 쓰다가 멈춰도 원본은 그대로다."""
    replaced: List[Path] = []
    try:
        with tempfile.TemporaryDirectory(prefix=".map_check-", dir=folder) as beside:
            for path, source in files.items():
                shutil.copy(path, Path(beside, "old-" + path.name))
                shutil.copy(path, Path(beside, path.name)).write_bytes(source.encode("utf-8"))  # 권한을 이어받는다
            try:
                for path in files:
                    os.replace(Path(beside, path.name), path)
                    replaced.append(path)
            except OSError:
                for path in replaced:
                    try:
                        os.replace(Path(beside, "old-" + path.name), path)
                    except OSError as error:
                        print(f"{path} 를 되돌리지 못했다. 이 파일에는 새 지문이 찍혀 있다: {error}", file=sys.stderr)
                raise
    except OSError as error:
        print(f"{folder} 의 그림에 지문을 쓰지 못했다: {error}", file=sys.stderr)
        return False
    return True


def _say(label: str, value: str, details: Sequence[str] = ()) -> None:
    print(f"{label}: {value}")
    for detail in details:
        print(f"  - {detail}")


def _arguments(argv: Sequence[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    commands = parser.add_subparsers(dest="command", required=True)
    check = commands.add_parser("check", help="목록 · 지문 · 그림의 결과를 낸다")
    check.add_argument("md", type=Path)
    check.add_argument("--diagram-design", type=Path, metavar="<폴더>",
                       help="diagram-design skill 의 폴더. 주지 않으면 그림은 견주지 않는다")
    stamp = commands.add_parser("stamp", help="그림이 목록과 같을 때만 두 그림에 지문을 적는다")
    stamp.add_argument("md", type=Path)
    stamp.add_argument("--diagram-design", type=Path, metavar="<폴더>", required=True,
                       help="diagram-design skill 의 폴더")
    return parser.parse_args(argv)


def main(argv: Sequence[str]) -> int:
    args = _arguments(argv)
    try:
        text = args.md.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as error:
        print(f"{args.md} 를 읽지 못했다: {error}", file=sys.stderr)
        return 2
    try:
        doc = parse_map(text)
    except MapError as error:
        _say("목록", "어긋남", error.reasons)
        return 1
    sources: Dict[Path, str] = {}
    unread = []
    files = [path for path in drawing_paths(args.md) if path.is_file()]
    for path in files:
        try:
            # 바이트로 읽고 쓴다. 줄 끝(CRLF)이 바뀌지 않게 한다
            sources[path] = path.read_bytes().decode("utf-8")
        except (OSError, UnicodeDecodeError) as error:
            unread.append(f"{path.name}: {CAUSE_DRAWING}: {error}")
    drawing, details, over_budget = "안 견줌", unread, ()
    if args.diagram_design:
        drawing, details, over_budget = compare(doc, sources if len(files) == 2 else {}, unread, args.diagram_design)
    if len(files) < 2:
        drawing = "그림 없음"
    if args.command == "stamp" and drawing == "같음":
        stamped = {path: with_stamp(source, doc.fingerprint) for path, source in sources.items()}
        if not _write(stamped, files[0].parent):
            return 2
        sources = stamped
    _say("목록", "바름", over_budget)
    _say("지문", stamp_state(doc, sources))
    _say("그림", drawing, details)
    if args.command == "stamp":
        return 0 if (drawing, stamp_state(doc, sources)) == ("같음", "같음") else 1
    return 1 if drawing == "견주지 못함" else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
