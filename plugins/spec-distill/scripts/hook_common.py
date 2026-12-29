#!/usr/bin/env python3
"""값 하나를 YAML 인라인 스칼라로 쓰는 함수 `_yaml_scalar` 하나를 담는다.

`brief_review_state.py` 가 import 해 쓴다. 이름과 달리 훅은 이 파일을 쓰지 않는다.
"""
from __future__ import annotations

import json


# `_yaml_scalar` 가 인용해야 하는 문자 — **두 축**이다.
#
# _YAML_UNSAFE_ANYWHERE — 문자열 어디에 있어도 위험: 매핑 구분자 `:` · 주석 `#` ·
#   인용부호 · 개행 · flow collection 지시자 `[]{}`.
# _YAML_UNSAFE_FIRST — **첫 글자일 때만** 위험: block sequence `-` · complex key
#   `?` · tag `!` · anchor/alias `&`/`*` · directive `%` · block scalar `|`/`>` ·
#   flow 구분자 `,` · YAML 이 예약한 `@`/backtick.
#
# 두 집합은 상상이 아니라 전수 측정으로 얻었다(2026-08-19, PyYAML 6.0.3): 첫 글자를
# 0x20–0x7E 전부로 돌려 `k: <값>` 을 파싱했을 때 깨진 첫 글자는
# ` !"#%&'*,-:>?@[]`{|}` 였다. 그 중 ANYWHERE 와 앞뒤 공백 검사(`s.strip() != s`)
# 가 이미 덮는 것을 뺀 잔여가 FIRST 다. 문자 멤버십만 보면 `- ` 로 시작하는 값이
# 인용 없이 나가 ScannerError 로 죽는다 — 위치 축이 따로 필요하다.
_YAML_UNSAFE_ANYWHERE = ":#\"'\n[]{}"
_YAML_UNSAFE_FIRST = "!%&*,->?@|`"


def _yaml_scalar(v) -> str:
    """값 하나를 YAML 인라인 스칼라로. 필요할 때만 인용한다.

    인용하는 것은 빈 문자열(따옴표가 없으면 YAML 이 null 로 읽는다) · 앞뒤에 공백이 있는 값 ·
    `_YAML_UNSAFE_ANYWHERE` 의 글자가 든 값(`[` 로 시작하면 flow sequence 로 읽힌다) ·
    `_YAML_UNSAFE_FIRST` 의 글자로 시작하는 값이다. bool 은 `true` · `false`, None 은 `null`, 숫자는 `str()` 의 글자로 낸다.
    글자로 된 `true` · `null` · `12` 는 인용하지 않는다. 이것은 한계다 — YAML 은 그 값을 글자가 아니라 참거짓 · 빈 값 · 숫자로 읽는다.

    ensure_ascii=False: 이 리포는 Korean-primary 이고 advisory 는 한국어다 —
    \\uXXXX 로 escape 하면 사람이 읽는 게이트가 판독 불가가 된다. 산출 파일은 UTF-8.
    """
    if isinstance(v, bool):
        return "true" if v else "false"
    if isinstance(v, (int, float)):
        return str(v)
    if v is None:
        return "null"
    s = str(v)
    if (s == ""
            or any(c in s for c in _YAML_UNSAFE_ANYWHERE)
            or s[:1] in _YAML_UNSAFE_FIRST
            or s.strip() != s):
        return json.dumps(s, ensure_ascii=False)
    return s
