# -*- coding: utf-8 -*-
"""plugin_tag.py — 실행 중인 스크립트가 어느 플러그인 것인지 이름을 낸다.

표준 라이브러리만 import 한다 — 해결자를 싣지 못한 갈래에서도 쓴다.
경로를 풀지 않은 채 스크립트 위치를 본다: 플러그인의 `scripts/` 에 링크로 실린 사본은
그 플러그인의 이름을, 그 밖(shared 원본 등)은 `devbrew` 를 낸다. 예외를 올리지 않는다.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Optional

DEFAULT_NAME = "devbrew"
NAME_PATTERN = "[a-z0-9][a-z0-9-]{0,63}"


def plugin_name(script: Optional[str] = None) -> str:
    try:
        path = Path(script if script is not None else sys.argv[0]).absolute()
        if not path.is_file() or path.parent.name != "scripts":
            return DEFAULT_NAME
        manifest = path.parent.parent / ".claude-plugin" / "plugin.json"
        name = json.loads(manifest.read_text(encoding="utf-8")).get("name")
        if isinstance(name, str) and re.fullmatch(NAME_PATTERN, name):
            return name
    except Exception:
        pass
    return DEFAULT_NAME
