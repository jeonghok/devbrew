"""그림이 mermaid 목록과 같은지 견준다. 목록이 든 문서의 꼴은 모른다.

여기서 말하는 「같다」 는 그림과 목록 사이의 일이다. 코드는 보지 않는다.
"""
from __future__ import annotations

import functools
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Callable, Dict, Iterator, List, Optional, Sequence, Set, Tuple

CAUSE_TOOL = "추출기나 검사기를 읽지 못함"
CAUSE_LISTING = "목록을 읽지 못함"
CAUSE_DRAWING = "그림의 꼴을 읽지 못함"


class Unreadable(Exception):
    """견주지 못했다. `cause` 는 위의 셋 가운데 하나다."""

    def __init__(self, cause: str, reasons: List[str]) -> None:
        super().__init__(cause + ": " + "; ".join(reasons))
        self.cause = cause
        self.reasons = reasons


@dataclass(frozen=True)
class Box:
    """상자 하나. `stack` 이나 `state` 가 None 이면 그 칸은 견주지 않는다. 빈 글은 「그림에도 없어야 한다」 다."""
    id: str
    name: str
    stack: Optional[str]
    state: Optional[str]


@dataclass(frozen=True)
class Link:
    source: str
    target: str
    text: str
    state: Optional[str]


@dataclass(frozen=True)
class Listing:
    boxes: Tuple[Box, ...]
    links: Tuple[Link, ...]
    over_budget: Tuple[str, ...] = ()


@dataclass(frozen=True)
class Drawing:
    """그림에 실제로 그려진 것. `faults` 는 목록 없이도 틀린 것이다(표시와 다른 선, 상자에 닿지 않는 끝)."""
    boxes: Tuple[Box, ...]
    links: Tuple[Link, ...]
    faults: Tuple[str, ...]


def fingerprint(text: str) -> str:
    """줄마다 끝 공백을 뗀 글의 SHA-256 앞 16자."""
    lines = "\n".join(line.rstrip() for line in text.split("\n"))
    return hashlib.sha256(lines.encode("utf-8")).hexdigest()[:16]


# ── 목록 읽기 ────────────────────────────────────────────────────────────────
# mermaid 는 diagram-design 의 추출기가 읽는다. 추출기는 읽지 못한 줄을 두고도 정상으로 끝나므로,
# 문장마다 따로도 읽혀 그 문장에서 무엇이 나왔는지 본다.

_HEADER = re.compile(r"(?:flowchart(?:-elk)?|graph)(?:\s+(?:TB|TD|BT|LR|RL|[<>^v]))?", re.I)
_DIRECTIVE = re.compile(r"(?:click|style|class|classDef|linkStyle|direction|subgraph)\s|end$|accTitle\s*:|accDescr\s*:", re.I)
_ARROW = re.compile(r"--|==|-\.")
_MARK = re.compile(r"([\w.-]+)[\s\]]*:::(planned|open)(?![\w-])")
_CLOSING = {"]": "[", ")": "(", "}": "{"}


def _mask(text: str) -> Tuple[str, bool]:
    """(따옴표와 괄호 안을 빈칸으로 가린 글, 다 닫혔는가). 맨 바깥 괄호 묶음은 끝에 `]` 하나만 남긴다."""
    shown = []
    stack: List[str] = []
    quote = ""
    for char in text:
        seen = " "
        if quote:
            quote = "" if char == quote else quote
        elif char in "\"`":
            quote = char
        elif char in "[({":
            stack.append(char)
        elif char in _CLOSING:
            if stack and stack[-1] == _CLOSING[char]:
                stack.pop()
            seen = " " if stack else "]"
        elif not stack:
            seen = char
        shown.append(seen)
    return "".join(shown), not quote and not stack


def _statements(block: str) -> List[str]:
    """블록을 따옴표와 괄호 밖의 줄바꿈 · `;` 에서 나눈 문장들. 주석과 그리기 설정은 뺀다."""
    text = re.sub(r"\A\s*---\n.*?\n---\n", "", block, flags=re.S)
    text = re.sub(r"^[ \t]*%%\{.*?\}%%[^\n]*$", "", text, flags=re.S | re.M)
    found, pending = [], ""
    for line in text.split("\n"):
        if not pending and line.strip().startswith("%%"):
            continue
        for part in re.split("(;)", line + "\n"):
            if part == ";" and _mask(pending)[1]:
                found.append(pending)
                pending = ""
            else:
                pending += part
        if _mask(pending)[1]:
            found.append(pending)
            pending = ""
    found.append(pending)
    return [statement.strip() for statement in found if statement.strip()]


def _extract(sources: List[str], tools: Path) -> List[Dict[str, Any]]:
    """mermaid 글마다 추출기가 읽은 것. 추출기는 한 번만 띄운다."""
    script = tools / "scripts" / "mermaid_extract.py"
    if not script.is_file():
        raise Unreadable(CAUSE_TOOL, [f"{script} 가 없다"])
    fence = "~" * 40
    with tempfile.TemporaryDirectory() as folder:
        page = Path(folder) / "listing.md"
        page.write_text("".join(f"{fence}mermaid\n{source}\n{fence}\n" for source in sources), encoding="utf-8")
        done = subprocess.run([sys.executable, str(script), str(page), "--json", "--diagram", "all"],
                              stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                              env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    said = done.stderr.decode("utf-8", "replace").strip()
    if done.returncode == 2 and said.startswith("mermaid_extract: "):  # 추출기가 이 글을 읽지 않겠다고 한 것이다
        where = re.search(r"\bline (\d+)", said)
        lines = sources[0].split("\n")
        at = int(where.group(1)) - 2 if where else -1
        raise Unreadable(CAUSE_LISTING, [said + (f": {lines[at].strip()}" if 0 <= at < len(lines) else "")])
    if done.returncode != 0:
        raise Unreadable(CAUSE_TOOL, [f"mermaid_extract.py 가 {done.returncode} 로 끝났다: {(said.splitlines() or [''])[-1]}"])
    try:
        diagrams = json.loads(done.stdout.decode("utf-8"))["diagrams"]
        if len(diagrams) != len(sources):
            raise ValueError(f"블록 {len(sources)}개를 줬는데 {len(diagrams)}개를 읽었다")
        return diagrams
    except (ValueError, KeyError, TypeError) as error:
        raise Unreadable(CAUSE_TOOL, [f"mermaid_extract.py 의 출력을 읽지 못했다: {error!r}"])


def _edges(diagram: Dict[str, Any]) -> Counter:
    return Counter((e["source"], e["target"], e["label"], e["style"]) for e in diagram["edges"])


def _lost(statement: str, diagram: Dict[str, Any]) -> bool:
    """그 문장에 적힌 상자나 연결이 추출기의 출력에 없는가."""
    shown = _mask(statement)[0]
    if _ARROW.search(shown):  # 화살표와 `&` 사이에는 상자가 하나다. 둘이면 추출기가 한 이름으로 뭉갠다
        return not diagram["edges"] or any(part.count("]") > 1 for part in re.split(_ARROW.pattern + "|&", shown))
    if _DIRECTIVE.match(statement):
        return False
    return shown.count("]") > 1 or not (diagram["nodes"] or diagram["notes"])


def read_listing(block: str, tools: Path) -> Listing:
    """mermaid flowchart 하나를 추출기로 읽는다. 빠진 줄이 있으면 Unreadable. 상자의 `stack` 은 늘 None 이다.

    `tools` 는 diagram-design skill 의 폴더다.
    """
    block = "\n".join(line.rstrip() for line in block.split("\n"))
    statements = _statements(block)
    if not statements:
        raise Unreadable(CAUSE_LISTING, ["mermaid 블록이 비었다"])
    whole, *parts = _extract([block] + ["flowchart LR\n" + s for s in statements[1:]], tools)
    try:
        if whole["kind"] != "flowchart":
            raise Unreadable(CAUSE_LISTING, [f"flowchart 가 아니다: {statements[0]}"])
        reasons = [] if _HEADER.fullmatch(statements[0]) else [f"머리줄에 다른 글이 붙어 있다: {statements[0]}"]
        reasons += [f"읽히지 않는다: {s}" for s, part in zip(statements[1:], parts) if _lost(s, part)]
        reasons += [f"한쪽 끝에만 화살촉이 있는 연결이 아니다: {s}" for s, part in zip(statements[1:], parts)
                    if any(e["bidirectional"] or e["undirected"] for e in part["edges"])]
        apart, together = sum((_edges(part) for part in parts), Counter()), _edges(whole)
        reasons += [f"문장마다 읽은 것과 한꺼번에 읽은 것이 다르다: {source} → {target} {label}".rstrip()
                    for source, target, label, _ in ((apart - together) + (together - apart))]
        if reasons:
            raise Unreadable(CAUSE_LISTING, reasons)
        nodes = [node for node in whole["nodes"] if not node["container"]]
        states: Dict[str, str] = {}
        for statement in statements[1:]:
            for name, mark in _MARK.findall(_mask(statement)[0]):
                # 가린 글에서는 `a---b:::open` 의 앞 상자까지 한 낱말이라, 끝이 맞는 가장 긴 id 를 고른다
                ends = [node["id"] for node in nodes if name.endswith(node["id"])]
                states.setdefault(max(ends, key=len, default=name), mark)
        budget = whole["analysis"]
        return Listing(
            tuple(Box(n["id"], n["label"], None, states.get(n["id"], "built")) for n in nodes),
            tuple(Link(e["source"], e["target"], e["label"], "planned" if e["style"] == "dashed" else "built")
                  for e in whole["edges"]),
            tuple(text for over, text in (
                (budget["over_node_budget"], f"상자 {len(nodes)}개가 한도를 넘는다"),
                (budget["over_edge_budget"], f"화살표 {len(whole['edges'])}개가 한도를 넘는다")) if over))
    except (KeyError, TypeError) as error:
        raise Unreadable(CAUSE_TOOL, [f"mermaid_extract.py 의 출력이 아는 꼴이 아니다: {error!r}"])


# ── 그림 읽기 ────────────────────────────────────────────────────────────────
# 모양이 요소의 속성으로 적힌 그림만 읽는다. CSS 는 해석하지 않고, 모양을 바꿀 만한 규칙이 있으면 읽지 않는다.
# 선이 닿는 상자와 화살촉은 diagram-design 의 verify_geometry.py 가 읽는다. 묶음 하나의 글만 넘기면
# 어느 묶음의 선인지 알 수 있다. 공개를 약속한 함수가 아니라서, 부르지 못하면 견주지 못한 것으로 낸다.

DASHES = {("box", "built"): (), ("box", "planned"): (8.0, 4.0), ("box", "open"): (2.0, 3.0),
          ("link", "built"): (), ("link", "planned"): (5.0, 4.0)}
_VOID = frozenset("area base br col embed hr img input link meta source track wbr".split())
_UNPAINTED = frozenset("defs symbol marker pattern clippath mask".split())
_READABLE = frozenset("g rect path line text tspan title desc".split())
_STYLED = re.compile(r"(?:^|[;{])\s*((?:stroke|fill|marker)(?:-[a-z]+)?|opacity|visibility|transform|translate|rotate|scale"
                     r"|text-transform|clip-path|mask|filter|d|x|y)\s*:|(?:^|[;{])\s*(display)\s*:\s*none", re.I)


@dataclass(eq=False)
class _Node:
    tag: str
    attrs: Dict[str, str]
    start: int
    parent: Optional["_Node"]
    end: int = -1
    kids: List["_Node"] = field(default_factory=list)
    words: List[str] = field(default_factory=list)

    def walk(self) -> Iterator["_Node"]:
        yield self
        for kid in self.kids:
            yield from kid.walk()

    def up(self) -> Iterator["_Node"]:
        """자기부터 위로."""
        node: Optional[_Node] = self
        while node:
            yield node
            node = node.parent

    def given(self, name: str) -> str:
        """물려받은 것까지 본 속성의 값."""
        return next((node.attrs[name].strip() for node in self.up() if name in node.attrs), "")

    def said(self) -> str:
        return "".join("".join(node.words) for node in self.walk())


class _Tree(HTMLParser):
    """요소의 자리를 아는 나무. HTML 과 SVG 를 함께 읽는다."""

    def __init__(self, source: str) -> None:
        super().__init__(convert_charrefs=True)
        self._lines = [0]
        for line in source.split("\n"):
            self._lines.append(self._lines[-1] + len(line) + 1)
        self._source = source
        self.root = self._now = _Node("", {}, 0, None)
        self.feed(source)
        self.close()

    def _at(self) -> int:
        line, column = self.getpos()
        return self._lines[line - 1] + column

    def handle_starttag(self, tag: str, attrs: Any) -> None:
        self.handle_startendtag(tag, attrs)
        if tag not in _VOID:
            self._now = self._now.kids[-1]

    def handle_startendtag(self, tag: str, attrs: Any) -> None:
        node = _Node(tag, {name: value or "" for name, value in reversed(attrs)}, self._at(), self._now)
        node.end = node.start + len(self.get_starttag_text() or "")
        self._now.kids.append(node)

    def handle_endtag(self, tag: str) -> None:
        for node in self._now.up():
            if node.tag == tag and node.parent:
                node.end = self._source.index(">", self._at()) + 1
                self._now = node.parent
                return

    def handle_data(self, data: str) -> None:
        self._now.words.append(data)


@functools.lru_cache(maxsize=None)
def _geometry(tools: Path) -> Callable[..., Any]:
    """`verify_geometry.py` 의 함수를 이름으로 부르는 함수. 안에서 난 오류는 도구를 읽지 못한 것으로 낸다."""
    script = tools / "scripts" / "verify_geometry.py"
    name = "_diagram_design_verify_geometry"
    before, sys.dont_write_bytecode = sys.dont_write_bytecode, True  # 남의 설치 폴더에 __pycache__ 를 남기지 않는다
    try:
        spec = importlib.util.spec_from_file_location(name, str(script))
        module = importlib.util.module_from_spec(spec)  # type: ignore[arg-type]
        sys.modules[name] = module
        spec.loader.exec_module(module)  # type: ignore[union-attr]
        functions = {key: getattr(module, key) for key in ("connectors", "stroked_nodes", "end_node")}
    except Exception as error:  # 남의 모듈이라 무엇이 날지 모른다
        raise Unreadable(CAUSE_TOOL, [f"verify_geometry.py: {error!r}"])
    finally:
        sys.dont_write_bytecode = before

    def call(key: str, *args: Any) -> Any:
        try:
            return functions[key](*args)
        except Exception as error:
            raise Unreadable(CAUSE_TOOL, [f"verify_geometry.py 의 {key}: {error!r}"])
    return call


def _numbers(value: str) -> Tuple[float, ...]:
    found = tuple(float(n) for n in re.findall(r"\d*\.?\d+", value))
    return found if any(found) else ()


def _hides(node: _Node) -> List[str]:
    """이 요소의 속성 가운데 자신이나 안쪽을 안 보이게 하는 것."""
    found = [f'{name}="{node.attrs[name]}"' for name, value in (("display", "none"), ("visibility", "hidden"))
             if node.attrs.get(name, "").strip().lower() == value]
    for name in ("opacity", "fill-opacity", "stroke-opacity"):
        if name in node.attrs and not _numbers(node.attrs[name]):
            found.append(f'{name}="{node.attrs[name]}"')
    return found


def _css_reasons(tree: _Node, groups: Sequence[_Node]) -> List[str]:
    """상자나 연결의 모양을 바꿀 만한 CSS 규칙. 값은 해석하지 않고 규칙이 있다는 것만 짚는다."""
    above = {node for group in groups for node in group.up() if node.tag and node is not group}
    tags = _READABLE | {node.tag for node in above} | {"*"}
    classes = {name for node in above for name in node.attrs.get("class", "").split()}
    css = re.sub(r"/\*.*?\*/", "", "\n".join(n.said() for n in tree.walk() if n.tag == "style"), flags=re.S)
    reasons = []
    for selectors, body in re.findall(r"([^{}]*)\{([^{}]*)\}", css):
        styled = _STYLED.search(body)
        if not styled:
            continue
        written = selectors.rsplit(";", 1)[-1].strip()
        for selector in re.sub(r"\[[^\]]*\]", "[]", written).split(","):
            last = re.split(r"[\s>+~]+", selector.strip())[-1]
            tag = re.match(r"[\w*-]*", last).group().lower()  # type: ignore[union-attr]
            if last and "::" not in last and (not tag or tag in tags) and set(re.findall(r"\.([\w-]+)", last)) <= classes:
                reasons.append(f"CSS 규칙 `{written}` 의 {styled.group(1) or styled.group(2)}")
                break
    return reasons


def _shape_reasons(group: _Node, name: str) -> List[str]:
    """이 묶음의 모양을 속성만으로 읽을 수 없게 하는 것."""
    reasons = []
    for node in list(group.up())[1:]:
        moved = ["transform"] if "transform" in node.attrs else []
        styled = [f'style="{node.attrs["style"]}"'] if _STYLED.search(node.attrs.get("style", "")) else []
        reasons += [f"{name}: 감싼 <{node.tag}> 의 속성 {one}" for one in moved + styled + _hides(node)]
        if node.tag == "svg" and any(outer.tag == "svg" for outer in list(node.up())[1:]):
            reasons.append(f"{name}: 안쪽 <svg> 에 있다")
    for node in group.walk():
        if node.tag not in _READABLE:
            reasons.append(f"{name}: 묶음 안의 <{node.tag}>")
        plain = [key for key in ("transform", "class", "style") if key in node.attrs]
        reasons += [f"{name}: <{node.tag}> 의 속성 {one}" for one in plain + _hides(node)]
        if node.tag == "text" and node.given("fill").lower() in ("none", "transparent"):
            reasons.append(f"{name}: <text> 의 fill 이 비어 글이 보이지 않는다")
    return reasons


def _state(kind: str, group: _Node, shape: _Node, name: str, faults: List[str]) -> str:
    """표시한 상태. 실제 선의 모양이 그것과 다르면 `faults` 에 적는다."""
    state = group.attrs.get("data-state", "")
    if (kind, state) not in DASHES:
        faults.append(f"{name}: 모르는 data-state `{state}`")
    elif _numbers(shape.given("stroke-dasharray")) != DASHES[kind, state]:
        faults.append(f"{name}: data-state 는 {state} 인데 선의 stroke-dasharray 가 "
                      f"`{shape.given('stroke-dasharray')}` 다")
    return state


def _canvas(svg: _Node) -> Optional[Tuple[float, float, float, float]]:
    """그림에서 보이는 자리(왼쪽, 위, 오른쪽, 아래). `viewBox` 를 읽지 못하면 None."""
    try:
        x, y, width, height = (float(n) for n in re.split(r"[\s,]+", svg.attrs.get("viewbox", "").strip()))
    except ValueError:
        return None
    return x, y, x + width, y + height


def _words_outside(group: _Node, area: Tuple[float, float, float, float]) -> List[str]:
    """이 묶음의 글 가운데 기준점이 `area` 밖에 있는 것. 자리를 숫자로 읽지 못한 것도 넣는다."""
    found = []
    for node in group.walk():
        words = "".join(node.words).strip()
        if node.tag not in ("text", "tspan") or not words:
            continue
        x, y = node.given("x") or "0", node.given("y") or "0"
        try:
            inside = area[0] <= float(x) <= area[2] and area[1] <= float(y) <= area[3]
        except ValueError:
            inside = False
        if not inside:
            found.append(f"{words} (x={x}, y={y})")
    return found


def read_drawing(source: str, tools: Path) -> Drawing:
    """그림(HTML 이나 SVG 의 글)에 그려진 상자와 연결. 읽지 못하면 Unreadable."""
    call = _geometry(tools)
    tree = _Tree(source).root
    outer = [n for n in tree.walk() if n.tag == "svg" and not any(up.tag == "svg" for up in list(n.up())[1:])]
    if len(outer) != 1:
        raise Unreadable(CAUSE_DRAWING, [f"바깥 <svg> 가 하나여야 하는데 {len(outer)}개다"])
    svg = outer[0]
    painted = [n for n in svg.walk() if not any(up.tag in _UNPAINTED for up in n.up())]

    marked: List[Tuple[str, str, _Node]] = []  # (종류, 부르는 이름, 묶음)
    faults: List[str] = []
    for node in painted:
        if node.tag != "g":
            continue
        if "data-object-id" in node.attrs:
            marked.append(("box", f"상자 {node.attrs['data-object-id']}", node))
        elif "data-from" in node.attrs or "data-to" in node.attrs:
            marked.append(("link", f"연결 {node.attrs.get('data-from')} → {node.attrs.get('data-to')}", node))
        elif node.attrs.get("data-part") in ("title", "legend"):
            marked.append(("note", "제목" if node.attrs["data-part"] == "title" else "범례", node))
    held: Set[_Node] = {group for _, _, group in marked}
    faults += [f"{name}: 다른 묶음 안에 있다" for _, name, group in marked if held & set(list(group.up())[1:])]

    shapes = [(name, group) for kind, name, group in marked if kind != "note"]
    reasons = [reason for name, group in shapes for reason in _shape_reasons(group, name)]
    reasons += _css_reasons(tree, [group for _, group in shapes])
    loose = [n for n in painted if not held & set(n.up())]
    reasons += [f"묶음 밖에 <{n.tag}> 가 있다" for n in loose if n.tag in ("use", "foreignobject")]
    canvas = _canvas(svg)
    if canvas is None:
        raise Unreadable(CAUSE_DRAWING, reasons + ["바깥 <svg> 의 viewBox 를 읽지 못했다"])

    def part(node: _Node) -> str:
        return source[node.start:node.end]

    boxes: List[Box] = []
    borders: List[Tuple[Any, str]] = []  # (verify_geometry 의 Rect, 상자 id)
    for kind, name, group in marked:
        if kind != "box":
            continue
        box_id = group.attrs["data-object-id"]
        rects = [(node, call("stroked_nodes", part(node))) for node in group.walk() if node.tag == "rect"]
        rects = [(node, found[0]) for node, found in rects if found]
        texts = {key: "".join(n.said() for n in group.walk() if n.tag == "text" and n.attrs.get("data-part") == key)
                 for key in ("name", "stack")}
        rest = "".join(n.said() for n in group.walk()
                       if n.tag == "text" and n.attrs.get("data-part") not in ("name", "stack")).strip()
        if rest:
            faults.append(f"{name}: 이름도 스택도 아닌 글이 있다: {rest}")
        if call("connectors", part(group)):
            faults.append(f"{name}: 묶음 안에 화살표가 있다")
        if len(rects) != 1:
            faults.append(f"{name}: 60×40 이상의 테두리가 하나여야 하는데 {len(rects)}개다")
        for _, border in rects:
            edges = border.x, border.y, border.right, border.bottom
            if edges[0] < canvas[0] or edges[1] < canvas[1] or edges[2] > canvas[2] or edges[3] > canvas[3]:
                faults.append(f"{name}: 테두리 {border!r} 가 그림 밖으로 나간다")
            faults += [f"{name}: 글이 테두리 밖에 있다: {one}" for one in _words_outside(group, edges)]
        borders += [(found, box_id) for _, found in rects]
        state = _state("box", group, rects[0][0], name, faults) if rects else group.attrs.get("data-state", "")
        boxes.append(Box(box_id, texts["name"], texts["stack"], state))

    def touching(x: float, y: float) -> Optional[str]:
        near = call("end_node", x, y, [rect for rect, _ in borders])
        return next((box_id for rect, box_id in borders if rect is near), None)

    ids = {n.attrs["id"] for n in svg.walk() if n.tag == "marker" and "id" in n.attrs}
    links: List[Link] = []
    for kind, name, group in marked:
        if kind != "link":
            continue
        ends = group.attrs.get("data-from", ""), group.attrs.get("data-to", "")
        text = "".join(n.said() for n in group.walk() if n.tag == "text")
        faults += [f"{name}: 글이 그림 밖에 있다: {one}" for one in _words_outside(group, canvas)]
        lines = [n for n in group.walk() if n.tag in ("path", "line")]
        arrows = call("connectors", part(group))
        state = group.attrs.get("data-state", "")
        if call("stroked_nodes", part(group)):
            faults.append(f"{name}: 묶음 안에 테두리 상자가 있다")
        if len(lines) != 1 or len(arrows) != 1:
            faults.append(f"{name}: 화살촉이 있는 선이 하나여야 하는데 선 {len(lines)}개, 화살촉이 있는 선 {len(arrows)}개다")
        else:
            line, segments = lines[0], arrows[0][2]
            state = _state("link", group, line, name, faults)
            if line.given("stroke").lower() in ("", "none", "transparent") or line.given("stroke-width") in ("0", "0px"):
                reasons.append(f"{name}: 선에 stroke 가 없어 보이지 않는다")
            if line.given("marker-start") not in ("", "none"):
                faults.append(f"{name}: 시작 쪽에 화살촉이 있다")
            head = re.fullmatch(r"url\([\"']?#(.+?)[\"']?\)", line.given("marker-end"))
            if not head or head.group(1) not in ids:
                faults.append(f"{name}: marker-end 가 가리키는 화살촉이 없다")
            if segments is None:
                reasons.append(f"{name}: path 를 읽지 못했다")
            else:
                touched = touching(*segments[0][1:3]), touching(*segments[-1][3:5])
                if touched != ends:
                    faults.append(f"{name}: 선이 실제로 닿는 상자는 {touched[0] or '없음'} → {touched[1] or '없음'} 이다")
        links.append(Link(ends[0], ends[1], text, state))

    for kind, name, group in marked:
        if kind == "note":
            for _, label, segments, _ in call("connectors", part(group)):
                if segments and (touching(*segments[0][1:3]) or touching(*segments[-1][3:5])):
                    faults.append(f"{name}: 선이 상자에 닿는다: {label}")
    faults += [f"묶음 밖에 글이 있다: {n.said().strip()}" for n in loose if n.tag == "text" and n.said().strip()]
    outside, at = "", svg.start
    for group in (g for _, _, g in marked if not held & set(list(g.up())[1:])):
        outside += source[at:group.start]
        at = group.end
    outside += source[at:svg.end]
    faults += [f"묶음 밖에 테두리 상자가 있다: {rect!r}" for rect in call("stroked_nodes", outside)]
    faults += [f"묶음 밖에 화살표가 있다: {label}" for _, label, _, _ in call("connectors", outside)]
    if reasons:
        raise Unreadable(CAUSE_DRAWING, list(dict.fromkeys(reasons)))
    return Drawing(tuple(boxes), tuple(links), tuple(faults))


# ── 견주기 ──────────────────────────────────────────────────────────────────

def _squash(text: Optional[str]) -> str:
    """줄을 나눈 자리와 띄어쓰기는 같다고 본다."""
    return "".join((text or "").split())


def _agree(want: Optional[str], got: Optional[str]) -> bool:
    return want is None or _squash(want) == _squash(got)


def differences(listing: Listing, drawing: Drawing) -> List[str]:
    """그림이 목록과 다른 것을 하나씩. 비었으면 같다."""
    found = list(drawing.faults)
    drawn = Counter(box.id for box in drawing.boxes)
    listed = {box.id for box in listing.boxes}
    found += [f"상자 {box_id}: 그림에 없다" for box_id in sorted(listed - set(drawn))]
    found += [f"상자 {box_id}: 목록에 없다" for box_id in sorted(set(drawn) - listed)]
    found += [f"상자 {box_id}: 그림에 {count}개 있다" for box_id, count in drawn.items() if count > 1]
    shown = {box.id: box for box in drawing.boxes}
    for box in listing.boxes:
        if box.id in shown:
            for what, want, got in (("이름", box.name, shown[box.id].name), ("스택", box.stack, shown[box.id].stack),
                                    ("상태", box.state, shown[box.id].state)):
                if not _agree(want, got):
                    found.append(f"상자 {box.id}: {what} — 목록 `{want}` · 그림 `{(got or '').strip()}`")
    left = list(drawing.links)
    for link in listing.links:
        same = next((one for one in left if (one.source, one.target) == (link.source, link.target)
                     and _agree(link.text, one.text) and _agree(link.state, one.state)), None)
        if same:
            left.remove(same)
        else:
            found.append(f"연결 {link.source} → {link.target}: 그림에 없다 — `{link.text}` · {link.state}")
    found += [f"연결 {one.source} → {one.target}: 목록에 없다 — `{one.text.strip()}` · {one.state}" for one in left]
    return found


# ── 지문 ────────────────────────────────────────────────────────────────────

_STAMP = "data-devbrew-source"


def _outer_svg(source: str) -> Optional[_Node]:
    return next((node for node in _Tree(source).root.walk() if node.tag == "svg"), None)


def read_stamp(source: str) -> Optional[str]:
    """그림에 찍힌 지문. 찍은 적이 없으면 None."""
    svg = _outer_svg(source)
    return svg.attrs.get(_STAMP) if svg else None


def with_stamp(source: str, value: str) -> str:
    """맨 바깥 `<svg>` 에 지문을 넣거나 바꾼 글. 다른 글자는 그대로다."""
    svg = _outer_svg(source)
    if svg is None:
        raise Unreadable(CAUSE_DRAWING, ["<svg> 가 없다"])
    rest = source[svg.start:]
    mark = f'{_STAMP}="{value}"'
    if _STAMP in svg.attrs:
        rest = re.sub(_STAMP + r"""(\s*=\s*("[^"]*"|'[^']*'|[^\s"'>]+))?""", mark, rest, count=1)
    else:
        rest = f"{rest[:4]} {mark}{rest[4:]}"
    return source[:svg.start] + rest
