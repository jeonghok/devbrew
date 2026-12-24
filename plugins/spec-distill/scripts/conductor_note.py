#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conductor_note.py — 리더의 자리 글을 쓰고 보고, 기계 상태를 마지막으로 쓴 때부터 지난 시간을 낸다(설계 §3.1 · §3.2 · §3.7).

자리 글은 로드맵마다 하나, `<기계 상태 폴더>/position.md` 다. 절은 다섯(`## 머리` · `## 지금 자리` · `## 아직 문서에 없는 것` ·
`## 열어 둔 질문` · `## 들고 있는 것`)이 이 차례로 한 번씩이고, 머리는 이 명령이 쓴다(적은 때 · 적은 세션 · 적은 터미널).
나머지 넷은 받은 글이고 절마다 `- ` 줄이 하나 이상, 그 밖의 줄은 빈 줄만 받는다. 쓰기는 표지를 쥔 세션만 하고
`nofollow_write.replace_bytes` 를 거친다(통째로 바꿔 쓴다). 폴더를 만들지 않는다.
지난 시간은 기계 상태 폴더 바로 아래의 일반 파일(링크 · 폴더 · 점으로 시작하는 파일은 빼고) 가운데 가장 늦은 수정 시각부터다.
한 시간을 넘게 쉬었으면 그 줄 끝에 이을 지시서의 경로가 붙는다(`resume_notice.elapsed_tail`).
맞추기 명령은 `last_write` · `view_lines` 를 가져다 같은 줄을 낸다.

명령줄(모두 `--root <레포>` 선택):
  write --roadmap R [--session S] --from <파일|->   자리 글을 쓴다. 0 · 2 받은 글의 절이 어긋남 · 3 세션 번호 없음 · 5 표지를 쥔 세션이 아님
  show  --roadmap R                                  지난 시간과 자리 글을 낸다(읽기만 한다). 0 · 3 기계 상태 폴더를 얻지 못함
"""
from __future__ import annotations

import argparse
import datetime
import os
import stat
import sys
import time
from pathlib import Path
from typing import Optional

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conductor_ledger as L  # noqa: E402
import nofollow_write  # noqa: E402
import resume_notice  # noqa: E402

NOTE_FILE = "position.md"
SECTIONS = ("머리", "지금 자리", "아직 문서에 없는 것", "열어 둔 질문", "들고 있는 것")
NO_TERMINAL = ""
HEAD_KEYS = ("적은 때", "적은 세션", "적은 터미널")
STAMP = "%Y-%m-%d %H:%M %z"
INDENT = "    "
PREFIX = "[spec-distill] "


class NoteError(ValueError):
    """자리 글의 꼴이 어긋났다 — 메시지는 무엇이 어긋났는지 한 구절이다."""


# ── 지난 시간 ────────────────────────────────────────────────────────────────

def last_write(mdir: Path) -> Optional[float]:
    """기계 상태 폴더 바로 아래 일반 파일 가운데 가장 늦은 수정 시각(에포크 초). 폴더나 셀 파일이 없으면 None. 읽기만 한다."""
    try:
        entries = list(os.scandir(str(mdir)))
    except (FileNotFoundError, NotADirectoryError):
        return None
    times = [e.stat(follow_symlinks=False).st_mtime for e in entries
             if not e.name.startswith(".") and e.is_file(follow_symlinks=False)]
    return max(times) if times else None


def fmt_elapsed(seconds: float) -> str:
    minutes = max(0, int(seconds)) // 60
    if minutes < 60:
        return "%d분" % minutes
    hours = minutes // 60
    if hours < 24:
        return "%d시간 %d분" % (hours, minutes % 60)
    return "%d일 %d시간" % (hours // 24, hours % 24)


# ── 자리 글의 꼴 ─────────────────────────────────────────────────────────────

def parse(text: str, expected: tuple) -> dict:
    """절 이름 → `- ` 줄 목록. 절이 expected 와 다르거나 빈 절 · 그 밖의 줄이 있으면 NoteError."""
    body = {}
    order = []
    current = None
    for no, line in enumerate(text.splitlines(), 1):
        line = line.rstrip()
        if line.startswith("## "):
            current = line[3:].strip()
            order.append(current)
            body.setdefault(current, [])
        elif line.startswith("- ") and line[2:].strip() and current is not None:
            body[current].append(line)
        elif line:
            raise NoteError("%d째 줄이 절 머리(`## `) · `- ` 줄 · 빈 줄이 아니다" % no)
    if tuple(order) != expected:
        raise NoteError(_order_reason(order, expected))
    for name in expected:
        if not body[name]:
            raise NoteError("절 「%s」 에 `- ` 줄이 없다(없으면 `- 없음`)" % name)
    return body


def _order_reason(order: list, expected: tuple) -> str:
    if SECTIONS[0] in order and SECTIONS[0] not in expected:
        return "`## 머리` 는 명령이 쓴다 — 받은 글에 넣지 않는다"
    for name in order:
        if name not in expected:
            return "모르는 절: 「%s」" % name
        if order.count(name) > 1:
            return "절이 두 번 나온다: 「%s」" % name
    missing = [n for n in expected if n not in order]
    if missing:
        return "절이 빠졌다: " + " · ".join("「%s」" % n for n in missing)
    return "절의 차례가 다르다 — " + " · ".join(expected)


def read_head(body: dict) -> dict:
    """머리 절의 세 줄 → {적은 때, 적은 세션, 적은 터미널}. 꼴이 다르면 NoteError."""
    rows = body[SECTIONS[0]]
    if len(rows) != len(HEAD_KEYS):
        raise NoteError("머리 절의 줄이 %d 개다(셋이어야 한다)" % len(rows))
    head = {}
    for key, row in zip(HEAD_KEYS, rows):
        mark = "- %s:" % key
        if not (row == mark or row.startswith(mark + " ")):
            raise NoteError("머리 절에 「%s」 줄이 없다" % key)
        head[key] = row[len(mark):].strip()
    if not head[HEAD_KEYS[0]] or not head[HEAD_KEYS[1]]:
        raise NoteError("머리 절의 적은 때 · 적은 세션이 비었다")
    return head


def render(head: dict, body: dict) -> str:
    out = ["## " + SECTIONS[0], ""]
    for key in HEAD_KEYS:
        value = head[key]
        out.append(("- %s: %s" % (key, value)) if value else ("- %s:" % key))
    for name in SECTIONS[1:]:
        out += ["", "## " + name, ""] + body[name]
    return "\n".join(out) + "\n"


def terminal_here() -> str:
    """지금 터미널의 주소(`HC_TERMINAL_ID`) — 없으면 빈 값. 줄을 깨는 글자는 뺀다."""
    raw = os.environ.get("HC_TERMINAL_ID", NO_TERMINAL)
    return "".join(ch for ch in raw if ch.isprintable()).strip()


# ── 보기 ─────────────────────────────────────────────────────────────────────

def _read_note(path: Path) -> Optional[str]:
    """자리 글의 글. 없으면 None. 링크 · 일반 파일이 아니면 · 읽지 못하면 NoteError."""
    try:
        st = os.lstat(str(path))
    except FileNotFoundError:
        return None
    except OSError as exc:
        raise NoteError("살피지 못했다(%s)" % exc.strerror)
    if not stat.S_ISREG(st.st_mode):
        raise NoteError("일반 파일이 아니다")
    try:
        fd = os.open(str(path), os.O_RDONLY | os.O_NOFOLLOW)
        with os.fdopen(fd, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        raise NoteError("열지 못했다(%s)" % exc.strerror)
    try:
        return data.decode("utf-8")
    except UnicodeDecodeError:
        raise NoteError("UTF-8 글이 아니다")


def _shown(value: str) -> str:
    return value if value else "빈 값"


def view_lines(mdir: Path, elapsed: Optional[float], here: str) -> list:
    if elapsed is None:
        lines = ["지난 시간 — 모름(기계 상태 파일이 없다)"]
    else:
        lines = ["지난 시간 — 기계 상태를 마지막으로 쓴 때부터 " + fmt_elapsed(elapsed)
                 + resume_notice.elapsed_tail(elapsed)]
    try:
        text = _read_note(Path(mdir) / NOTE_FILE)
        if text is None:
            return lines + ["자리 글 — 없음"]
        body = parse(text, SECTIONS)
        head = read_head(body)
    except NoteError as exc:
        return lines + ["자리 글 — 이상: 읽지 못했다 — %s" % exc]
    lines.append("자리 글 — %s · 세션 %s — 원천과 견줄 주장이다" % (head["적은 때"], head["적은 세션"][:8]))
    for name in SECTIONS[1:]:
        lines += [INDENT + "## " + name] + [INDENT + row for row in body[name]]
    wrote = head["적은 터미널"]
    if wrote != here:
        lines.append("자리 글을 적은 터미널과 다른 터미널이다 — 적은 터미널 %s · 지금 %s" % (_shown(wrote), _shown(here)))
    return lines


# ── 명령 ─────────────────────────────────────────────────────────────────────

def _read_input(src: str) -> str:
    try:
        if src == "-":
            return sys.stdin.buffer.read().decode("utf-8")
        return Path(src).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise L.Fail(2, "자리 글을 쓰지 않았다 — 받은 글을 읽지 못했다(%s)" % exc)


def c_write(root: Path, a) -> int:
    session = L.session_or_fail(a.session)
    mdir = L.mpath(root, a.roadmap).parent
    L.need_holder(root, a.roadmap, session)
    text = _read_input(a.source)
    try:
        body = parse(text, SECTIONS[1:])
    except NoteError as exc:
        raise L.Fail(2, "자리 글을 쓰지 않았다 — %s" % exc)
    head = {"적은 때": datetime.datetime.now().astimezone().strftime(STAMP), "적은 세션": session,
            "적은 터미널": terminal_here()}
    path = mdir / NOTE_FILE
    try:
        nofollow_write.replace_bytes(str(path), render(head, body).encode("utf-8"))
    except OSError as exc:
        raise L.Fail(3, "자리 글을 쓰지 못했다 — %s" % exc)
    print(PREFIX + "자리 글을 썼다 — %s" % path)
    return 0


def c_show(root: Path, a) -> int:
    mdir = L.mpath(root, a.roadmap).parent
    stamp = last_write(mdir)
    elapsed = None if stamp is None else time.time() - stamp
    for line in view_lines(mdir, elapsed, terminal_here()):
        print(line)
    return 0


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="conductor_note.py", description="리더 자리 글 쓰기 · 보기")
    ap.add_argument("--root")
    sub = ap.add_subparsers(dest="cmd", required=True)
    w = sub.add_parser("write", help="자리 글을 쓴다(표지를 쥔 세션만)")
    w.add_argument("--roadmap", required=True)
    w.add_argument("--session")
    w.add_argument("--from", dest="source", required=True)
    s = sub.add_parser("show", help="지난 시간과 자리 글을 낸다(읽기만 한다)")
    s.add_argument("--roadmap", required=True)
    a = ap.parse_args(argv)
    try:
        root = Path(a.root) if a.root else L.top()
        return (c_write if a.cmd == "write" else c_show)(root, a)
    except L.Fail as exc:
        print(PREFIX + str(exc), file=sys.stderr)
        return exc.rc
    except Exception as exc:   # 예상 밖 예외도 3 — 쓰거나 보이지 못한 것이다
        print(PREFIX + "내부 오류로 하지 못했다(%s: %s)" % (type(exc).__name__, exc), file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
