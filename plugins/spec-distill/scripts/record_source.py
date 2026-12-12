#!/usr/bin/env python3
"""의도 맞추기 기록(`type: intent-record`)의 전문을 brief `## 6. 사용자 원문` 의 첫 칸(S1)에 싣는다.

CLI
record_source.py place --interview <brief | 상태 파일>
    상태 파일 머리의 `intent_record:`(작업 트리 루트 기준 상대 경로)가 가리키는 기록을 읽어 S1 항목을
    `first_cell_item` 으로 바꾸고, S1 앵커 줄 바로 위에 `READ_NOTE` 한 줄을 둔다. 글이 달라졌을 때만 쓴다.

마지막 줄과 종료 코드(판결 줄은 stdout):
    record-source: PLACED <brief 경로 — 받은 글자에서 도출한 것>      0
    record-source: NONE                                                0   상태 파일에 기록 칸이 없다
    record-source: UNLOADABLE <n>줄 — 첫 줄 기록 <k>째 줄(<사유>)       4   쓰지 않는다
    [record_source] <사유>  (stderr)                                    2   인자 오류 · 읽지 못함 · 거절 · 쓰지 못함

싣는 꼴은 `raw_source` 의 것이다 — 열 0 물결표 펜스 안에 줄마다 빈칸 넷(`raw_source._fence` · `_block`). 날 글을 열 0
펜스에 그대로 넣으면 기록의 `## ` 제목이 §6 의 끝으로 읽혀 게이트가 막는다. 들여 쓴 꼴에서도 게이트가 거부하는 줄
(앵커처럼 읽히는 줄)은 `problems` 가 기존 문법(`section6` · `brief_body.anchor_lines`)에 물어 기록의 줄 번호로 알린다 —
고쳐 쓰지 않는다.

경로 안전은 `interview_state.seed_value` 가 seed 에 쓰는 기준(`state_path.inside_root`)과 같다 — 링크인 기록 · 링크를
거치는 기록 · 작업 트리 밖 기록은 따라가지 않고 거절한다. `place` 는 `raw_source.locate` 를 부르지 않는다.
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from state_path import frontmatter_scalars, inside_root, worktree_root  # noqa: E402
import brief_body  # noqa: E402
import raw_source as rs  # noqa: E402
import section6  # noqa: E402

INTENT_RECORD = "intent-record"
STATE_KEY = "intent_record"
RECORD_NONE = "없음"
FIRST_LABEL = "최초 요청"
READ_NOTE = ("> **첫 칸 읽는 법** — 첫 칸은 의도 맞추기 기록 전문이다. "
             "그 안의 「원문」 절과 라운드마다의 「받은 답」 블록만 사용자의 말이고, "
             "그 밖의 줄(질문 · 추천 · 넘김 · 메모)은 모델의 글이다. "
             "추천 수락은 사용자가 고른 모델 문장이다.")

R_STATE_UNREADABLE = "상태 파일을 읽지 못했다 — %s"
R_UNSAFE = "상태 파일의 기록 경로가 작업 트리 밖이거나 링크를 거친다 — %s: %s"
R_MISSING = "상태 파일이 가리키는 기록 파일이 없다 — %s"
R_NOT_RECORD = "기록 파일 머리의 type 이 intent-record 가 아니다 — %s"
R_UNREADABLE = "기록 파일을 읽지 못했다(권한이 없거나 UTF-8 이 아니다) — %s"
R_SHAPE = "첫 칸 꼴 자체가 brief 문법에 걸린다 — %s"
E_NO_FILE = "파일이 없다 — %s"
E_NO_STATE = "상태 파일이 없다 — %s"

# 문법에 물어볼 가장 작은 brief — §6 에 S1 앵커 한 줄, 뒤에 다음 절.
_PROBE_BRIEF = "## 6. 사용자 원문\n" + rs.anchor_line(FIRST_LABEL) + "\n## 7. Next Action\n"


class RecordRefused(ValueError):
    """기록을 따라가지 못한다(종료 코드 2)."""


# ── 기록 찾기 · 읽기 ──────────────────────────────────────────────────────────

def is_record(path: str) -> bool:
    fm = frontmatter_scalars(path)
    return fm is not None and fm.get("type") == INTENT_RECORD


def recorded(state_path: Path) -> "Path | None":
    """상태 파일 머리의 `intent_record:` 가 가리키는 기록 파일. 칸이 없거나 비었거나 `없음` 이면 None."""
    state_path = Path(state_path)
    fm = frontmatter_scalars(state_path)
    if fm is None:
        raise RecordRefused(R_STATE_UNREADABLE % state_path)
    value = fm.get(STATE_KEY, "")
    if not value or value == RECORD_NONE:
        return None
    root = worktree_root(str(state_path.parent))[0]
    path = root / value
    why = inside_root(path, root)
    if why:
        raise RecordRefused(R_UNSAFE % (value, why))
    if not path.is_file():
        raise RecordRefused(R_MISSING % value)
    head = frontmatter_scalars(path)
    if head is None:   # 읽지 못한 것(권한 · UTF-8 아님)을 type 이 다른 것으로 알리지 않는다
        raise RecordRefused(R_UNREADABLE % value)
    if head.get("type") != INTENT_RECORD:
        raise RecordRefused(R_NOT_RECORD % value)
    return path


def _strip(text: str) -> str:
    """줄 끝을 LF 로 바꾸고 끝의 빈 줄(빈칸 · 탭뿐인 줄)을 뗀 글."""
    lines = rs._lf(text).split("\n")
    while len(lines) > 1 and not lines[-1].strip(" \t"):
        lines.pop()
    return "\n".join(lines)


def record_text(path: Path) -> str:
    return _strip(rs._read_keep_newlines(Path(path)))


# ── 첫 칸 꼴 ─────────────────────────────────────────────────────────────────

def first_cell_item(text: str) -> str:
    return rs.anchor_line(FIRST_LABEL) + "\n" + rs._block(rs._fence((text,)), text)


def problems(text: str) -> "list[tuple[int, str]]":
    """(기록의 줄 번호 1부터, 사유 이름). 빈 목록이면 실을 수 있다.
    가장 작은 brief 에 첫 칸을 실어 `section6.ambiguities` 와 §6 본문의 `brief_body.anchor_lines` 거부 줄을 묻는다.
    본문 줄 1 은 앵커, 2 는 여는 펜스, 3..2+n 이 기록의 줄이다. 그 밖의 줄이 걸리면 꼴 자체의 결함이라 거절한다."""
    candidate = rs.placed_text(_PROBE_BRIEF, first_cell_item(text))
    ambiguous = section6.ambiguities(candidate)
    if ambiguous:
        raise RecordRefused(R_SHAPE % "; ".join(ambiguous))
    n = len(text.split("\n"))
    out = []
    for line_no, why in brief_body.anchor_lines(section6.body(candidate))[1]:
        if not 3 <= line_no <= 2 + n:
            raise RecordRefused(R_SHAPE % ("§6 본문 %d째 줄(%s)" % (line_no, why)))
        out.append((line_no - 2, why))
    return out


def unloadable_line(found: "list[tuple[int, str]]") -> str:
    k, why = found[0]
    return "record-source: UNLOADABLE %d줄 — 첫 줄 기록 %d째 줄(%s)" % (len({n for n, _ in found}), k, why)


def with_note(brief_text: str) -> str:
    """S1 앵커 줄 바로 위에 `READ_NOTE` 한 줄. 이미 있으면 그대로."""
    sp = section6.span(brief_text)
    s1 = None
    if sp is not None:
        anchors = brief_body.anchor_lines(brief_text[sp[1]:sp[2]])[0]
        s1 = next((n for n, sid, _ in anchors if sid == "S1"), None)
    if s1 is None:
        raise rs.PlaceRefused(rs.E_NO_S1)
    lines = brief_body.split_lines(brief_text[sp[1]:sp[2]])
    if s1 >= 2 and lines[s1 - 2] == READ_NOTE:
        return brief_text
    new_body = "\n".join(lines[:s1 - 1] + [READ_NOTE] + lines[s1 - 1:])
    return brief_text[:sp[1]] + new_body + brief_text[sp[2]:]


# ── CLI ───────────────────────────────────────────────────────────────────────

def _err(msg: str) -> int:
    print("[record_source] %s" % msg, file=sys.stderr)
    return 2


def _brief_of(interview: str) -> str:
    suffix = ".state.md"
    return interview[:-len(suffix)] + ".md" if interview.endswith(suffix) else interview


def _cmd_place(interview: str) -> int:
    if not Path(interview).is_file():
        return _err(E_NO_FILE % interview)
    state = rs.state_of(interview)
    brief_s = _brief_of(interview)
    brief = Path(brief_s)
    if brief.is_symlink():
        return _err("결과물이 링크다 — %s" % brief_s)
    if not state.is_file():
        return _err(E_NO_STATE % state)
    record = recorded(state)
    if record is None:
        print("record-source: NONE")
        return 0
    try:
        text = record_text(record)
    except (OSError, UnicodeDecodeError):
        return _err("기록 파일을 읽지 못했다 — %s" % record)
    found = problems(text)
    if found:
        print(unloadable_line(found))
        return 4
    if not brief.is_file():
        return _err(E_NO_FILE % brief_s)
    try:
        old = rs._read_keep_newlines(brief)
    except (OSError, UnicodeDecodeError):
        return _err("결과물을 읽지 못했다 — %s" % brief_s)
    new = with_note(rs.placed_text(old, first_cell_item(text)))
    if new != old:
        try:
            rs._write_atomic(brief, new)
        except OSError:
            return _err("결과물을 쓰지 못했다 — %s" % brief_s)
    print("record-source: PLACED %s" % brief_s)
    return 0


def main(argv: "list[str] | None" = None) -> int:
    ap = argparse.ArgumentParser(prog="record_source.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("place").add_argument("--interview", required=True)
    try:
        a = ap.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0
    try:
        return _cmd_place(a.interview)
    except ValueError as exc:   # RecordRefused · PlaceRefused · 인자 꼴(state_of)
        return _err(str(exc))


if __name__ == "__main__":
    sys.exit(main())
