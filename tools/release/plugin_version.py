"""`plugin.json` 의 글에서 판을 읽고 바꾸고, 두 쪽의 변경을 합친다. 설치본이 바뀐 플러그인도 여기서 가른다.

글을 받아 글을 돌려준다. 커밋을 읽는 함수는 git 을 부르는 함수를 받는다.
"""
from __future__ import annotations

import json
import posixpath
import re
from collections.abc import Sequence

MANIFEST = re.compile(r"plugins/([^/]+)/\.claude-plugin/plugin\.json")
VERSION = re.compile(r'"version"\s*:\s*("(?:[^"\\]|\\.)*")')
NUMBERS = re.compile(r"([0-9]+)\.([0-9]+)\.([0-9]+)")
ABSENT = object()


class JsonConflict(Exception):
    """읽을 수 없거나, 같은 값을 양쪽이 다르게 고쳤다. 메시지가 그 이유다."""


def version_of(text: str) -> str | None:
    """맨 위의 판. 없으면 None. JsonConflict 를 낼 수 있다."""
    found = _load(text).get("version")
    return found if isinstance(found, str) else None


def bump(version: str, part: str) -> str:
    """`<숫자>.<숫자>.<숫자>` 의 한 자리를 올린다. 그 꼴이 아니면 ValueError."""
    found = NUMBERS.fullmatch(version)
    if not found:
        raise ValueError("판이 <숫자>.<숫자>.<숫자> 꼴이 아니다: %s" % version)
    major, minor, patch = map(int, found.groups())
    return "%d.%d.%d" % {"major": (major + 1, 0, 0), "minor": (major, minor + 1, 0),
                         "patch": (major, minor, patch + 1)}[part]


def with_version(text: str, version: str) -> str:
    """맨 위 판 값의 글자만 바꾼다. 안쪽 값의 `version` 은 건드리지 않는다."""
    want = dict(_load(text), version=version)
    for m in VERSION.finditer(text):
        new = text[:m.start(1)] + json.dumps(version) + text[m.end(1):]
        if _load(new) == want:
            return new
    raise JsonConflict("`version` 줄을 찾지 못했다")


def merge_json(base: str, ours: str, theirs: str, others: Sequence[str] = ()) -> str:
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


def plugin_files(git, rev):
    """그 커밋의 `plugins/` 아래 파일: 경로 → (모드, blob)."""
    found = {}
    for entry in git("ls-tree", "-r", "-z", rev, "--", "plugins/").split("\0"):
        if entry:
            info, _, path = entry.partition("\t")
            mode, _, blob = info.split(" ")
            found[path] = (mode, blob)
    return found


def changed_plugins(git, main: str, head: str) -> dict[str, list[str]]:
    """설치본이 바뀐 플러그인 → 바뀐 파일. 양쪽에 있고 양쪽에 판이 있는 플러그인만 센다.

    세는 파일은 `shared/tests/test_version_bump_merge.sh` 의 `check_repo` 와 같고, `plugin.json` 은 판 말고 다른 것이
    바뀌었을 때만 센다. JsonConflict 를 낼 수 있다.
    """
    changed = [path for path in git("diff", "--name-only", "-z", "--no-renames", main, head).split("\0") if path]
    before, after = plugin_files(git, main), plugin_files(git, head)
    found = {}
    for manifest in sorted(set(before) & set(after)):
        plugin = MANIFEST.fullmatch(manifest)
        if not plugin:
            continue
        files = _shipped(git, "plugins/%s/" % plugin.group(1), changed, after)
        if not files:
            continue
        texts = []
        for rev, side in ((main, before), (head, after)):
            texts.append(git("cat-file", "blob", side[manifest][1]))
            try:
                version_of(texts[-1])
            except JsonConflict as e:
                raise JsonConflict("커밋 %s 의 %s: %s" % (rev[:9], manifest, e))
        old, new = map(version_of, texts)
        if old is None or new is None:
            continue
        if manifest in files and with_version(texts[0], new) == texts[1]:
            files.remove(manifest)
        if files:
            found[plugin.group(1)] = files
    return found


def _shipped(git, here, changed, after):
    """바뀐 파일 가운데 그 플러그인 폴더의 설치본에 드는 것과, 링크로 싣는 `shared/` 파일."""
    tests, notes = here + "tests/", (here + "CHANGELOG.md", here + "README.md")
    files = [path for path in changed if path.startswith(here) and not path.startswith(tests) and path not in notes]
    shared = [path for path in changed if path.startswith("shared/")]
    linked = set()
    for link, (mode, blob) in after.items() if shared else ():
        if mode == "120000" and link.startswith(here) and not link.startswith(tests):
            target = posixpath.normpath(posixpath.join(posixpath.dirname(link), git("cat-file", "blob", blob)))
            if target.startswith("shared/"):
                linked.update(path for path in shared if path == target or path.startswith(target + "/"))
    return files + sorted(linked)
