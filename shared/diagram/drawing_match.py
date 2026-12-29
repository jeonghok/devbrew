"""그림이 mermaid 목록과 같은지 견준다. 목록이 든 문서의 꼴은 모른다.

여기서 말하는 「같다」 는 그림과 목록 사이의 일이다. 코드는 보지 않는다.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass
from typing import Optional, Tuple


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
