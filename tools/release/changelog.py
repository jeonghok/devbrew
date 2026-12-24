"""CHANGELOG 의 `## [Unreleased]` 절을 합치고, 그 절에 판을 적는다.

글을 받아 글을 돌려준다. git 과 파일은 부르는 쪽이 다룬다.
"""
import re

UNRELEASED = "## [Unreleased]"

HEADING = re.compile(r"^## \[.*\n?", re.M)
FENCE_OPEN = re.compile(r"\s*(?:[-*] +)?(`{3,})[^`]*")


class PastEdited(Exception):
    """이 브랜치가 지난 줄을 고쳤거나 새 절을 둘 이상 두었고, main 도 그 파일을 바꿨다."""


def split(text):
    """(머리, [(제목 줄, 본문)]). 이어 붙이면 원문과 같다. 제목 줄은 줄바꿈까지다."""
    found = list(HEADING.finditer(text))
    if not found:
        return text, []
    ends = [m.start() for m in found[1:]] + [len(text)]
    return text[:found[0].start()], [(m.group(), text[m.end():end]) for m, end in zip(found, ends)]


def label(heading):
    """제목 줄의 `[` 와 `]` 사이."""
    return heading.partition("[")[2].partition("]")[0]


def items(body):
    """절 본문을 [(소제목 줄 또는 None, 항목)] 으로 가른다."""
    found, sub, cur, fence, blank = [], None, None, None, False
    for line in body.split("\n"):
        if fence:
            cur.append(line)
            if re.fullmatch(r"\s*`{%d,}\s*" % len(fence), line):
                fence = None
            continue
        if not line.strip():
            blank = True
            if cur:
                cur.append(line)
            continue
        if line.startswith("### "):
            sub, cur, blank = line.rstrip(), None, False
            continue
        starts = line.startswith(("- ", "* ")) or (blank and not line[0].isspace())
        if cur is None or starts:
            cur = []
            found.append((sub, cur))
        cur.append(line)
        blank = False
        opened = FENCE_OPEN.fullmatch(line)
        fence = opened.group(1) if opened else None
    return [(s, re.sub(r"(\n[ \t]*)+\Z", "", "\n".join(lines))) for s, lines in found]


def render(its):
    """항목을 소제목별로 모아 절 본문으로 쓴다. 같은 소제목 아래 같은 항목은 한 번만 싣는다."""
    groups = {None: []}
    for sub, item in its:
        group = groups.setdefault(sub, [])
        if item not in group:
            group.append(item)
    blocks = []
    for sub, group in groups.items():
        text = ""
        for prev, item in zip([None] + group, group):
            if prev is not None:
                text += "\n" if _listed(prev) and _listed(item) else "\n\n"
            text += item
        if group:
            blocks.append(text if sub is None else sub + "\n" + text)
    return "\n" + "".join(block + "\n\n" for block in blocks)


def _listed(item):
    return item.startswith(("- ", "* "))


def sync(base, ours, theirs, others=()):
    """main 의 글 위에 이 브랜치의 절을 `## [Unreleased]` 로 얹는다.

    base 는 갈라진 자리, ours 는 이 브랜치, theirs 는 main 의 글이다. others 는 갈라진 자리가 여럿일 때 나머지의 글이다.
    PastEdited 를 낼 수 있다.
    """
    if ours == theirs:
        return ours
    before, shapes = [], []     # 갈라진 자리마다 Unreleased 의 항목과, 그것을 뺀 (머리, 절들)
    for text in (base, *others):
        fork_head, fork = split(text)
        if _is_open(fork):
            before += items(fork[0][1])
            fork = fork[1:]
        shapes.append((fork_head, fork))
    past = [part for _, fork in shapes for part in fork]
    released = {label(h) for h, _ in past}

    head, parts = split(ours)
    # 갈라진 자리와 글자까지 같은 절이 main 의 것이다. 이 브랜치가 고친 절은 번호로 찾고, 번호가 둘이면 아래 것으로 본다.
    last = {label(h): n for n, (h, _) in enumerate(parts)}
    top = min([n for n, part in enumerate(parts) if part in past] + [last[v] for v in released if v in last],
              default=len(parts))
    mine, rest = parts[:top], parts[top:]
    still = theirs == base or theirs in others
    # main 이 그대로면 새 절을 모두 합친다. 아니면 옛 방식의 새 절이 남은 Unreleased 위에 있을 때만 합친다.
    if len(mine) > 1 and (still or len(mine) == 2 and _is_open(mine[1:])):
        mine = [(UNRELEASED + "\n", render([i for _, b in reversed(mine) for i in items(b)]))]
    if still:
        return _join(head, [(_retitle(h, UNRELEASED), b) for h, b in mine] + rest)

    body = mine[0][1] if mine else ""
    now = items(body)
    kept = now + [i for _, b in rest for i in items(b)]     # 앞선 sync 가 판 절로 옮긴 항목도 남아 있는 것이다
    if len(mine) > 1 or (head, rest) not in shapes or any(i not in kept for i in before):
        raise PastEdited()
    own = [i for i in now if i not in before]
    if not own:
        return theirs
    head, parts = split(theirs)
    if _is_open(parts):
        body = render(items(parts[0][1]) + own)
        parts = parts[1:]
    elif own != now:
        body = render(own)
    return _join(_gap(head), [(UNRELEASED + "\n", _gap(body) if parts else body)] + parts)


def versions(text):
    """절 제목의 판들. `Unreleased` 는 뺀다."""
    return [label(h) for h, _ in split(text)[1] if label(h) != "Unreleased"]


def residue(main):
    """main 맨 위에 남은 `Unreleased` 의 본문. 없으면 None."""
    _, parts = split(main)
    return parts[0][1] if _is_open(parts) else None


def _is_open(parts):
    """맨 위 절이 `Unreleased` 인가."""
    return bool(parts) and label(parts[0][0]) == "Unreleased"


def own_section(main, head):
    """main 의 판 절들 위에 정확히 하나 더 있는 맨 위 절의 본문. 없거나 둘 이상이면 None."""
    _, parts = split(head)
    if not parts or [label(h) for h, _ in parts[1:]] != versions(main):
        return None
    return parts[0][1]


def release(text, version, date):
    """맨 위 절의 제목을 `## [<판>] — <날짜>` 로 바꾼다."""
    head, parts = split(text)
    heading, body = parts[0]
    return _join(head, [(_retitle(heading, "## [%s] — %s" % (version, date)), body)] + parts[1:])


def _join(head, parts):
    return head + "".join(h + b for h, b in parts)


def _gap(text):
    """뒤에 절이 올 글은 빈 줄로 끝낸다."""
    return text if not text or text.endswith("\n\n") else text.rstrip("\n") + "\n\n"


def _retitle(heading, title):
    return title + heading[len(heading.rstrip("\r\n")):]
