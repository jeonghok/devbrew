"""그림이 mermaid 목록과 같은지 견준다. 목록이 든 문서의 꼴은 모른다.

여기서 말하는 「같다」 는 그림과 목록 사이의 일이다. 코드는 보지 않는다.
"""
from __future__ import annotations

import functools
import hashlib
import html
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile
import xml.etree.ElementTree as ElementTree
from collections import Counter
from dataclasses import dataclass, field
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Callable, Dict, FrozenSet, Iterator, List, Optional, Sequence, Tuple, Union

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
    arrow = _ARROW.search(shown)
    if not arrow and _DIRECTIVE.match(statement):
        return False
    # 잇는 표시 사이에는 상자가 하나다. 둘이면 추출기가 한 이름으로 뭉갠다. 화살표 없는 `&` 는 추출기가 잇지 않는다
    joints = "~~~|&|" + _ARROW.pattern if arrow else "~~~"
    return any(part.count("]") > 1 for part in re.split(joints, shown)) \
        or not (diagram["edges"] if arrow else diagram["nodes"] or diagram["notes"])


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
# 아래에 적은 요소와 속성만 읽는다. 그 밖의 것이 하나라도 있으면 그림이 어떻게 보이는지 모르므로 견주지 못한 것으로 낸다.
# 받는 꼴은 north-star 의 `references/map-format.md` 에도 있다. 바탕과 같은 색과 겹침은 보지 않는다.
# 파일은 브라우저가 여는 대로 읽는다. SVG 는 XML 이고, HTML 은 XML 이 아니어도 된다.
# 선이 닿는 상자와 화살촉은 diagram-design 의 verify_geometry.py 가 읽는다. 공개를 약속한 함수가 아니라서,
# 부르지 못하면 견주지 못한 것으로 낸다.

DASHES = {("box", "built"): (), ("box", "planned"): (8.0, 4.0), ("box", "open"): (2.0, 3.0),
          ("link", "built"): (), ("link", "planned"): (5.0, 4.0)}
_VOID = frozenset("area base br col embed hr img input link meta source track wbr".split())
_UNPAINTED = frozenset("defs symbol marker pattern clipPath mask style".split())
_CASED = {"viewbox": "viewBox", "clippath": "clipPath"}  # HTML 에서는 대소문자를 가리지 않는 이름
_COMMENT = re.compile(r"<!--(?:-?>|.*?(--\s*!?>|\Z))", re.S)  # 묶음은 닫은 글자다. `-->` 말고는 읽는 쪽마다 끝나는 자리가 다르다
_XMLNS = "http://www.w3.org/2000/svg"
_STROKE = "fill fill-opacity opacity stroke stroke-width stroke-opacity stroke-dasharray stroke-linecap stroke-linejoin "
_WORDS = ("fill fill-opacity opacity x y dx dy text-anchor dominant-baseline font-family font-size font-weight font-style "
          "letter-spacing")
_INSIDE = {tag: frozenset(names.split()) for tag, names in {
    "g": "", "title": "", "desc": "", "text": _WORDS, "tspan": _WORDS,
    "rect": _STROKE + "x y width height rx ry",
    "path": _STROKE + "d marker-start marker-end",
    "line": _STROKE + "x1 y1 x2 y2 marker-start marker-end"}.items()}
# 다른 요소 안에 두면 그려지지 않는다
_PARENTS = {**dict.fromkeys(_INSIDE, ("svg", "g")), "tspan": ("text", "tspan"),
            **dict.fromkeys(("title", "desc"), ("svg", *(tag for tag in _INSIDE if tag not in ("title", "desc"))))}
_AROUND = {"svg": frozenset("viewBox width height class style".split()),
           **{tag: frozenset(("class", "style", "tabindex")) for tag in "html body main div figure section article".split()}}
_ANYWHERE = re.compile(r"id|role|lang|xmlns(:\w+)?|(data|aria)-[\w-]+")
_NUMERIC = frozenset("x y dx dy width height rx ry x1 y1 x2 y2 opacity fill-opacity stroke-opacity stroke-width font-size".split())
_NUMBER = re.compile(r"[-+]?(\d+\.?\d*|\.\d+)")
_HEX = re.compile(r"#(?:[\da-f]{3}([\da-f])?|[\da-f]{6}([\da-f]{2})?)", re.I)  # 묶음은 투명도다
_RGB = re.compile(r"rgba?\(\s*N\s*,\s*N\s*,\s*N\s*(?:,\s*(N)\s*)?\)".replace("N", r"(?:\d*\.)?\d+"), re.I)
# 그림을 바꾸지 않는 CSS. 앞의 것은 어디에 적혀도 되고, 뒤의 것은 `<svg>` 와 그것을 감싼 요소에만 된다
_PLAIN_CSS = r"(--.*?|box-sizing|color|color-scheme|cursor|letter-spacing|(margin|padding)(-[a-z-]+)?|font-(family|weight|style)):.*"
_PAGE_CSS = (r"((background|border|flex|grid|align|justify|place|overflow)(-[a-z-]+)?|(row-|column-)?gap"
             r"|line-height|text-align|min-(width|height)):.*|display:(block|flex|grid)|(max-)?(width|height):(?![0.]+[a-z%]*$).+")


@dataclass(eq=False)
class _Node:
    tag: str
    attrs: Dict[str, str]
    start: int
    parent: Optional["_Node"]
    parts: List[Union[str, "_Node"]] = field(default_factory=list)  # 글과 안쪽 요소를 적힌 차례대로

    def walk(self) -> Iterator["_Node"]:
        yield self
        for part in self.parts:
            if isinstance(part, _Node):
                yield from part.walk()

    def up(self) -> Iterator["_Node"]:
        """자기부터 위로."""
        node: Optional[_Node] = self
        while node:
            yield node
            node = node.parent

    def own_words(self) -> str:
        return "".join(part for part in self.parts if isinstance(part, str))


class _Tree(HTMLParser):
    """요소의 자리를 아는 나무. HTML 의 규칙으로 읽는다. `stray` 는 `<svg>` 안에 있는 짝 없는 끝 태그다."""

    def __init__(self, source: str) -> None:
        super().__init__(convert_charrefs=True)
        self._lines = [0]
        for line in source.split("\n"):
            self._lines.append(self._lines[-1] + len(line) + 1)
        self.root = self._now = _Node("", {}, 0, None)
        self.stray: List[str] = []
        self.feed(source)
        self.close()

    def handle_starttag(self, tag: str, attrs: Any) -> None:
        self.handle_startendtag(tag, attrs)
        if tag not in _VOID:
            self._now = self._now.parts[-1]  # type: ignore[assignment]

    def handle_startendtag(self, tag: str, attrs: Any) -> None:
        line, column = self.getpos()
        values = {_CASED.get(name, name): (value or "").strip() for name, value in reversed(attrs)}
        self._now.parts.append(_Node(_CASED.get(tag, tag), values, self._lines[line - 1] + column, self._now))

    def handle_endtag(self, tag: str) -> None:
        for node in self._now.up():
            if node.tag == _CASED.get(tag, tag) and node.parent:
                self._now = node.parent
                return
        if any(node.tag == "svg" for node in self._now.up()):
            self.stray.append(tag)

    def handle_data(self, data: str) -> None:
        self._now.parts.append(data)

    def unknown_decl(self, data: str) -> None:
        if data.startswith("CDATA["):  # `<svg>` 안에서는 글로 보인다
            self.handle_data(data[len("CDATA["):])


def _html_tree(source: str) -> _Node:
    """HTML 파일의 나무. 브라우저가 그림을 거기서 끝내거나 주석으로 삼킬 수 있는 꼴이 있으면 Unreadable."""
    tree = _Tree(source)
    reasons = [f"<svg> 안에 짝이 없는 </{tag}> 가 있다" for tag in tree.stray]
    if any(end != "-->" for end in _COMMENT.findall(source)):
        reasons.append("`-->` 로 닫지 않은 주석이 있다")
    if reasons:
        raise Unreadable(CAUSE_DRAWING, reasons)
    return tree.root


def _grown(element: ElementTree.Element, parent: _Node) -> _Node:
    """XML 로 읽은 요소를 나무로 옮긴다. SVG 가 아닌 요소는 `defs` 안에서도 그림을 바꿀 수 있어 Unreadable."""
    space, _, name = element.tag.rpartition("}")
    if space != "{" + _XMLNS:
        raise Unreadable(CAUSE_DRAWING, [f"SVG 의 이름공간이 아닌 요소 <{name}> 이 있다"])
    node = _Node(name, {key: value.strip() for key, value in element.attrib.items()}, 0, parent, [element.text or ""])
    for child in element:
        node.parts += [_grown(child, node), child.tail or ""]
    return node


def _svg_tree(source: str) -> _Node:
    """SVG 파일의 나무. XML 로 열리지 않는 파일은 그림이 보이지 않으므로 Unreadable."""
    for mark in ("<!ENTITY", "<?xml-stylesheet"):  # 앞의 것은 읽는 동안 한도 없이 불어날 수 있고, 뒤의 CSS 는 나무에 남지 않는다
        if mark in source:
            raise Unreadable(CAUSE_DRAWING, [f"{mark} 는 읽지 않는다"])
    try:
        element = ElementTree.fromstring(source)
    except ElementTree.ParseError as error:
        raise Unreadable(CAUSE_DRAWING, [f"XML 로 열리지 않는다: {error}"])
    if element.tag != f"{{{_XMLNS}}}svg" or not _outer_svg(source):  # 뒤의 것은 `<x:svg>` 다. 지문을 찍을 자리를 못 찾는다
        raise Unreadable(CAUSE_DRAWING, [f'맨 바깥이 <svg xmlns="{_XMLNS}"> 가 아니다'])
    root = _Node("", {}, 0, None)
    root.parts.append(_grown(element, root))
    return root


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


def _dashes(value: str) -> Optional[Tuple[float, ...]]:
    """점선의 값. 실선이면 빈 것, 수로 읽지 못하면 None."""
    parts = [] if value in ("", "none") else re.split(r"\s*,\s*|\s+", value)
    if not all(_NUMBER.fullmatch(part) for part in parts):
        return None
    found = tuple(float(part) for part in parts)
    return found if any(found) else ()


def _declarations(css: str) -> Iterator[Tuple[List[str], str]]:
    """CSS 의 선언마다 (감싼 머리들, `이름:값`). 괄호와 따옴표 안은 지운다."""
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    css = re.sub(r""""(\\.|[^"\\])*"|'(\\.|[^'\\])*'""", '""', css, flags=re.S)
    count = 1
    while count:
        css, count = re.subn(r"\([^()]+\)", "()", css)
    heads: List[str] = []
    for text, mark in re.findall(r"([^{};]*)([{};]|$)", css):
        if mark == "{":
            heads.append(text.strip())
            continue
        name, colon, value = text.partition(":")
        if colon:
            yield list(heads), f"{name.strip().lower()}:{' '.join(value.split('!')[0].lower().split())}"
        if mark == "}" and heads:
            heads.pop()


def _reaches(selector: str, node: _Node) -> bool:
    """선택자의 끝 조각이 이 요소를 가리킬 수 있는가. 조상과 속성, 의사 클래스는 맞는 것으로 친다."""
    last = re.split(r"[\s>+~]+", re.sub(r"\[[^\]]*\]", ":x", selector).strip())[-1]
    tag = re.match(r"[\w*-]*", last).group().lower()  # type: ignore[union-attr]
    return bool(last) and "::" not in last and tag in ("", "*", node.tag) \
        and set(re.findall(r"\.([\w-]+)", last)) <= set(node.attrs.get("class", "").split()) \
        and set(re.findall(r"#([\w-]+)", last)) <= {node.attrs.get("id", "")}


def _css_reasons(css: str, inside: Sequence[_Node], around: Sequence[_Node]) -> Iterator[str]:
    """그림에 닿는 CSS 가운데 그림을 바꿀지 모르는 것. 값은 해석하지 않는다."""
    for heads, declaration in _declarations(css):
        rules = [head for head in heads if not head.startswith("@")]
        if not rules or any("keyframes" in head for head in heads) or re.fullmatch(_PLAIN_CSS, declaration):
            continue
        reached = list(inside) + ([] if re.fullmatch(_PAGE_CSS, declaration) else list(around))
        if any(_reaches(selector, node) for selector in rules[-1].split(",") for node in reached):
            yield f"CSS 규칙 `{rules[-1]}` 의 {declaration}"


def _unknown(node: _Node, known: Dict[str, FrozenSet[str]]) -> List[str]:
    """이 요소에서 읽을 줄 모르는 것."""
    if node.tag not in known:
        return [f"읽지 않는 요소 <{node.tag}>"]
    found = [f'<{node.tag}> 의 읽지 않는 속성 {name}="{value}"' for name, value in node.attrs.items()
             if name not in known[node.tag] and not _ANYWHERE.fullmatch(name)]
    styles = [declaration for _, declaration in _declarations(node.attrs.get("style", ""))]
    if node.tag == "svg":
        styles += [f"{name}:{node.attrs[name]}" for name in ("width", "height") if name in node.attrs]
    elif node.tag in _INSIDE:
        if node.parent and node.parent.tag not in _PARENTS[node.tag]:
            found.append(f"<{node.parent.tag}> 안의 <{node.tag}> 는 그려지지 않는다")
        whole = ("width", "height") if node.tag == "rect" and "stroke" not in node.attrs else ()  # 바탕에 까는 것
        found += [f'<{node.tag}> 의 {name}="{value}" 를 수로 읽지 못했다' for name, value in node.attrs.items()
                  if name in _NUMERIC and not _NUMBER.fullmatch(value) and not (name in whole and value == "100%")]
        if _dashes(node.attrs.get("stroke-dasharray", "")) is None:
            found.append(f'<{node.tag}> 의 stroke-dasharray="{node.attrs["stroke-dasharray"]}" 를 수로 읽지 못했다')
    return found + [f"<{node.tag}> 의 {one}" for one in styles if not re.fullmatch(f"{_PLAIN_CSS}|{_PAGE_CSS}", one)]


def _visible(color: str) -> bool:
    """읽을 줄 아는 색이고 투명하지 않은가."""
    code, rgb = _HEX.fullmatch(color), _RGB.fullmatch(color)
    if code:
        return (code.group(1) or code.group(2) or "f").strip("0") != ""
    return bool(rgb) and float(rgb.group(1) or 1) > 0  # type: ignore[union-attr]


def _unseen(node: _Node, name: str) -> List[str]:
    """글이나 선을 안 보이게 하거나, 보이는지 알 수 없게 하는 속성."""
    paint, size = ("fill", "font-size") if node.tag in ("text", "tspan") else ("stroke", "stroke-width")
    found = [key for key in (size, "opacity", paint + "-opacity") if key in node.attrs and float(node.attrs[key]) <= 0]
    reasons = [f'{name}: <{node.tag}> 의 {key}="{node.attrs[key]}" 라 보이지 않는다' for key in found]
    if paint in node.attrs and not _visible(node.attrs[paint]):
        reasons.append(f'{name}: <{node.tag}> 의 {paint}="{node.attrs[paint]}" 를 보이는 색으로 읽지 못했다')
    return reasons


def _runs(text: _Node) -> Iterator[Tuple[str, float, float]]:
    """`<text>` 의 글 조각마다 (글, 기준점의 x, y). 앞 조각의 너비는 세지 않는다."""
    at = {"x": 0.0, "y": 0.0}

    def read(node: _Node) -> Iterator[Tuple[str, float, float]]:
        for key in at:
            at[key] = float(node.attrs.get(key, at[key])) + float(node.attrs.get("d" + key, 0))
        for part in node.parts:
            if isinstance(part, str):
                yield part, at["x"], at["y"]
            elif part.tag == "tspan":
                yield from read(part)
    return read(text)


def _said(group: _Node, part: Optional[str] = None) -> str:
    """묶음 안에 보이는 글. `part` 를 주면 그 `data-part` 의 것만."""
    return "".join(words for node in group.walk() if node.tag == "text" and part in (None, node.attrs.get("data-part"))
                   for words, _, _ in _runs(node))


def _words_outside(group: _Node, area: Tuple[float, float, float, float]) -> List[str]:
    """이 묶음의 글 가운데 기준점이 `area` 밖에 있는 것."""
    return [f"{words.strip()} (x={x:g}, y={y:g})" for node in group.walk() if node.tag == "text"
            for words, x, y in _runs(node)
            if words.strip() and not (area[0] <= x <= area[2] and area[1] <= y <= area[3])]


def _state(kind: str, group: _Node, shape: _Node, name: str, faults: List[str]) -> str:
    """표시한 상태. 실제 선의 모양이 그것과 다르면 `faults` 에 적는다."""
    state = group.attrs.get("data-state", "")
    dashes = shape.attrs.get("stroke-dasharray", "")
    if (kind, state) not in DASHES:
        faults.append(f"{name}: 모르는 data-state `{state}`")
    elif _dashes(dashes) != DASHES[kind, state]:
        faults.append(f"{name}: data-state 는 {state} 인데 선의 stroke-dasharray 가 `{dashes}` 다")
    return state


def _canvas(svg: _Node) -> Optional[Tuple[float, float, float, float]]:
    """그림에서 보이는 자리(왼쪽, 위, 오른쪽, 아래). `viewBox` 를 읽지 못하면 None."""
    try:
        x, y, width, height = (float(n) for n in re.split(r"[\s,]+", svg.attrs.get("viewBox", "")))
    except ValueError:
        return None
    return x, y, x + width, y + height


def read_drawing(source: str, tools: Path, *, is_svg: bool) -> Drawing:
    """그림(HTML 의 글, `is_svg` 면 SVG 파일의 글)에 그려진 상자와 연결. 읽지 못하면 Unreadable."""
    call = _geometry(tools)
    tree = _svg_tree(source) if is_svg else _html_tree(source)
    outer = [n for n in tree.walk() if n.tag == "svg" and not any(up.tag == "svg" for up in list(n.up())[1:])]
    if len(outer) != 1:
        raise Unreadable(CAUSE_DRAWING, [f"바깥 <svg> 가 하나여야 하는데 {len(outer)}개다"])
    svg = outer[0]
    around = [n for n in svg.up() if n.tag]
    painted = [n for n in svg.walk() if n is not svg and not any(up.tag in _UNPAINTED for up in n.up())]

    marked: List[Tuple[str, str, _Node]] = []  # (종류, 부르는 이름, 묶음)
    for node in painted:
        if node.tag != "g":
            continue
        if "data-object-id" in node.attrs:
            marked.append(("box", f"상자 {node.attrs['data-object-id']}", node))
        elif "data-from" in node.attrs or "data-to" in node.attrs:
            marked.append(("link", f"연결 {node.attrs.get('data-from')} → {node.attrs.get('data-to')}", node))
        elif node.attrs.get("data-part") in ("title", "legend"):
            marked.append(("note", "제목" if node.attrs["data-part"] == "title" else "범례", node))
    names = {group: name for _, name, group in marked}
    faults = [f"{name}: 다른 묶음 안에 있다" for _, name, group in marked if any(up in names for up in list(group.up())[1:])]

    canvas = _canvas(svg)
    reasons = [] if canvas else ["바깥 <svg> 의 viewBox 를 읽지 못했다"]
    reasons += [one for node in around for one in _unknown(node, _AROUND)]
    reasons += [f"{next((names[up] for up in node.up() if up in names), '묶음 밖')}: {one}"
                for node in painted for one in _unknown(node, _INSIDE)]
    reasons += _css_reasons("\n".join(n.own_words() for n in tree.walk() if n.tag == "style"), painted, around)
    if reasons or canvas is None:
        raise Unreadable(CAUSE_DRAWING, list(dict.fromkeys(reasons)))

    # 여기부터는 읽을 줄 아는 요소와 속성만 있다. 모양은 요소마다 제 속성으로 다 적혀 있어 하나씩 넘겨도 된다
    borders: Dict[_Node, Any] = {}  # 60×40 이상의 테두리 → verify_geometry 의 Rect
    arrows: Dict[_Node, Tuple[str, Any]] = {}  # 화살촉이 있는 선 → (부르는 이름, 선분들)
    for node in painted:
        blank = {"rect": ("x", "y"), "line": ("x1", "y1", "x2", "y2")}.get(node.tag, ())  # 적지 않으면 0 이다
        markup = "<" + node.tag + "".join(f' {key}="{html.escape(value)}"' for key, value in
                                          {**dict.fromkeys(blank, "0"), **node.attrs}.items()) + "/>"
        if node.tag == "rect":
            borders.update((node, rect) for rect in call("stroked_nodes", markup))
        elif node.tag in ("path", "line"):
            arrows.update((node, (label, segments)) for _, label, segments, _ in call("connectors", markup))

    boxes: List[Box] = []
    owners: List[Tuple[Any, str]] = []  # (테두리, 상자 id)
    for kind, name, group in marked:
        if kind != "box":
            continue
        box_id = group.attrs["data-object-id"]
        inner = list(group.walk())
        rects = [node for node in inner if node in borders]
        reasons += [one for node in inner if node.tag in ("text", "tspan") or node in borders for one in _unseen(node, name)]
        rest = [_said(node).strip() for node in inner if node.tag == "text" and node.attrs.get("data-part") not in ("name", "stack")]
        faults += [f"{name}: 이름도 스택도 아닌 글이 있다: {words}" for words in rest if words]
        faults += [f"{name}: 묶음 안에 화살표가 있다" for node in inner if node in arrows]
        if len(rects) != 1:
            faults.append(f"{name}: 60×40 이상의 테두리가 하나여야 하는데 {len(rects)}개다")
        for border in (borders[node] for node in rects):
            edges = border.x, border.y, border.right, border.bottom
            if edges[0] < canvas[0] or edges[1] < canvas[1] or edges[2] > canvas[2] or edges[3] > canvas[3]:
                faults.append(f"{name}: 테두리 {border!r} 가 그림 밖으로 나간다")
            faults += [f"{name}: 글이 테두리 밖에 있다: {one}" for one in _words_outside(group, edges)]
            owners.append((border, box_id))
        state = _state("box", group, rects[0], name, faults) if rects else group.attrs.get("data-state", "")
        boxes.append(Box(box_id, _said(group, "name"), _said(group, "stack"), state))

    def touching(x: float, y: float) -> Optional[str]:
        near = call("end_node", x, y, [rect for rect, _ in owners])
        return next((box_id for rect, box_id in owners if rect is near), None)

    ids = {n.attrs["id"] for n in svg.walk() if n.tag == "marker" and "id" in n.attrs}
    links: List[Link] = []
    for kind, name, group in marked:
        if kind != "link":
            continue
        ends = group.attrs.get("data-from", ""), group.attrs.get("data-to", "")
        inner = list(group.walk())
        reasons += [one for node in inner if node.tag in ("text", "tspan", "path", "line") for one in _unseen(node, name)]
        faults += [f"{name}: 글이 그림 밖에 있다: {one}" for one in _words_outside(group, canvas)]
        faults += [f"{name}: 묶음 안에 테두리 상자가 있다" for node in inner if node in borders]
        lines = [node for node in inner if node.tag in ("path", "line")]
        state = group.attrs.get("data-state", "")
        if len(lines) != 1 or lines[0] not in arrows:
            faults.append(f"{name}: 화살촉이 있는 선이 하나여야 하는데 선 {len(lines)}개, "
                          f"화살촉이 있는 선 {sum(node in arrows for node in lines)}개다")
        else:
            line, segments = lines[0], arrows[lines[0]][1]
            state = _state("link", group, line, name, faults)
            if "stroke" not in line.attrs:
                reasons.append(f"{name}: 선에 stroke 가 없어 보이지 않는다")
            if line.attrs.get("marker-start", "none") not in ("", "none"):
                faults.append(f"{name}: 시작 쪽에 화살촉이 있다")
            head = re.fullmatch(r"url\([\"']?#(.+?)[\"']?\)", line.attrs.get("marker-end", ""))
            if not head or head.group(1) not in ids:
                faults.append(f"{name}: marker-end 가 가리키는 화살촉이 없다")
            if segments is None:
                reasons.append(f"{name}: path 를 읽지 못했다")
            else:
                touched = touching(*segments[0][1:3]), touching(*segments[-1][3:5])
                if touched != ends:
                    faults.append(f"{name}: 선이 실제로 닿는 상자는 {touched[0] or '없음'} → {touched[1] or '없음'} 이다")
        links.append(Link(ends[0], ends[1], _said(group), state))

    for kind, name, group in marked:
        for label, segments in (arrows[node] for node in group.walk() if kind == "note" and node in arrows):
            if segments and (touching(*segments[0][1:3]) or touching(*segments[-1][3:5])):
                faults.append(f"{name}: 선이 상자에 닿는다: {label}")
    loose = [node for node in painted if not any(up in names for up in node.up())]
    faults += [f"묶음 밖에 글이 있다: {_said(n).strip()}" for n in loose if n.tag == "text" and _said(n).strip()]
    faults += [f"묶음 밖에 테두리 상자가 있다: {borders[n]!r}" for n in loose if n in borders]
    faults += [f"묶음 밖에 화살표가 있다: {arrows[n][0]}" for n in loose if n in arrows]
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
