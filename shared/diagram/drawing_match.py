"""그림이 mermaid 목록과 같은지 견준다. 목록이 든 문서의 꼴은 모른다.

여기서 말하는 「같다」 는 그림과 목록 사이의 일이다. 코드는 보지 않는다.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import subprocess
import sys
import tempfile
from collections import Counter
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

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
_MARK = re.compile(r"([\w.-]+)\s*:::(planned|open)(?![\w-])")
_CLOSING = {"]": "[", ")": "(", "}": "{"}


def _mask(text: str) -> Tuple[str, int, bool]:
    """(따옴표와 괄호 안을 빈칸으로 가린 글, 맨 바깥 괄호 묶음의 수, 다 닫혔는가)."""
    shown = []
    stack: List[str] = []
    quote = ""
    groups = 0
    for char in text:
        hidden = True
        if quote:
            quote = "" if char == quote else quote
        elif char in "\"`":
            quote = char
        elif char in "[({":
            stack.append(char)
        elif char in _CLOSING:
            if stack and stack[-1] == _CLOSING[char]:
                stack.pop()
            groups += not stack
        else:
            hidden = bool(stack)
        shown.append(" " if hidden else char)
    return "".join(shown), groups, not quote and not stack


def _statements(block: str) -> List[str]:
    """블록을 따옴표와 괄호 밖의 줄바꿈 · `;` 에서 나눈 문장들. 주석과 그리기 설정은 뺀다."""
    text = re.sub(r"\A\s*---\n.*?\n---\n", "", block, flags=re.S)
    text = re.sub(r"^[ \t]*%%\{.*?\}%%[^\n]*$", "", text, flags=re.S | re.M)
    found, pending = [], ""
    for line in text.split("\n"):
        if not pending and line.strip().startswith("%%"):
            continue
        for part in re.split("(;)", line + "\n"):
            if part == ";" and _mask(pending)[2]:
                found.append(pending)
                pending = ""
            else:
                pending += part
        if _mask(pending)[2]:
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
    shown, groups, _ = _mask(statement)
    if _ARROW.search(shown):
        return not diagram["edges"]
    if _DIRECTIVE.match(statement):
        return False
    return groups > 1 or not (diagram["nodes"] or diagram["notes"])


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
