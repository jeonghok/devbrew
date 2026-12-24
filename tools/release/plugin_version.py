"""`plugin.json` 의 글에서 판을 읽고 바꾸고, 두 쪽의 변경을 합친다.

글을 받아 글을 돌려준다. git 과 파일은 부르는 쪽이 다룬다.
"""
from __future__ import annotations

import json
import re

VERSION = re.compile(r'"version"\s*:\s*("(?:[^"\\]|\\.)*")')
ABSENT = object()


class JsonConflict(Exception):
    """읽을 수 없거나, 같은 값을 양쪽이 다르게 고쳤다. 메시지가 그 이유다."""


def version_of(text: str) -> str | None:
    """맨 위의 판. 없으면 None. JsonConflict 를 낼 수 있다."""
    found = _load(text).get("version")
    return found if isinstance(found, str) else None


def with_version(text: str, version: str) -> str:
    """맨 위 판 값의 글자만 바꾼다. 안쪽 값의 `version` 은 건드리지 않는다."""
    want = dict(_load(text), version=version)
    for m in VERSION.finditer(text):
        new = text[:m.start(1)] + json.dumps(version) + text[m.end(1):]
        if _load(new) == want:
            return new
    raise JsonConflict("`version` 줄을 찾지 못했다")


def merge_json(base: str, ours: str, theirs: str, others: list[str] = ()) -> str:
    """판은 theirs 의 것으로 두고, 나머지는 맨 위 키마다 한쪽만 바꾼 값을 따른다.

    others 는 갈라진 자리가 여럿일 때 나머지의 글이다. 자리마다 셈해 답이 다르면 어느 쪽이 맞는지 알 수 없다.
    JsonConflict 를 낼 수 있다.
    """
    first, *rest = [_merge(text, ours, theirs) for text in (base, *others)]
    for text in rest:
        a, b = _load(first), _load(text)
        keys = [key for key in dict(a, **b) if a.get(key, ABSENT) != b.get(key, ABSENT)]
        if keys:
            raise JsonConflict("갈라진 자리가 여럿이고 자리마다 합친 값이 다르다: %s"
                               % ", ".join("`%s`" % key for key in keys))
    return first


def _merge(base, ours, theirs):
    if ours == base:
        return theirs
    version = version_of(theirs)
    if version is not None:
        base, ours = (text if version_of(text) is None else with_version(text, version) for text in (base, ours))
    if ours == base:
        return theirs
    if theirs == base:
        return ours

    old, mine, main = _load(base), _load(ours), _load(theirs)
    merged = {}
    for key in list(main) + [k for k in mine if k not in main]:
        b, o, t = (side.get(key, ABSENT) for side in (old, mine, main))
        if o != t and b not in (o, t):
            raise JsonConflict("`%s` 를 양쪽이 다르게 고쳤다" % key)
        value = t if o == b else o
        if value is not ABSENT:
            merged[key] = value
    return json.dumps(merged, ensure_ascii=False, indent=2) + "\n"


def _load(text):
    try:
        found = json.loads(text)
    except ValueError as e:
        raise JsonConflict("JSON 으로 읽을 수 없다(%s)" % e)
    if not isinstance(found, dict):
        raise JsonConflict("JSON 객체가 아니다")
    return found
