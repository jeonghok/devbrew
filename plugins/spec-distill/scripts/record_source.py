#!/usr/bin/env python3
"""의도 맞추기 기록(`type: intent-record`)의 전문을 brief `## 6. 사용자 원문` 의 첫 칸(S1)에 싣는다.

CLI
record_source.py place --interview <brief | 상태 파일>
    상태 파일 머리의 `intent_record:`(git 이면 작업 트리 루트 기준, git 이 아니면 상태 파일 폴더 — 의도 폴더 —
    기준 상대 경로)가 가리키는 기록을 읽어 S1 항목을 `first_cell_item` 으로 바꾸고, S1 앵커 줄 바로 위에
    `READ_NOTE` 한 줄을 둔다. 글이 달라졌을 때만 쓴다.
record_source.py check --record <기록 경로 — 상대 경로이거나 절대 경로>
    기록 하나를 `place` 와 같은 `problems` 로 검사만 한다. 아무것도 쓰지 않는다. 경로 안전 · 읽기 · type 확인도 같다.
    상대 경로의 기준은 git 이면 cwd 의 작업 트리 루트다. git 이 아니면 값을 의도 폴더 아래에 먼저 대어 보고(진입의
    `record=` · `intent_record:` 값은 그 폴더 기준 파일 이름이다), 거기에 아무것도 없으면 작업 폴더(cwd) 아래에 댄다.
    작업 폴더 아래에서 찾은 기록은 의도 폴더 아래 파일의 절대 경로일 때만 받는다 — 다른 값은 `place` 가 찾지 못한다.
    어느 자리든 경로 안전은 cwd 의 작업 트리 루트(git 이 아니면 cwd)에서 잰다.
    git 이 거부해 작업 트리를 확인하지 못했으면 찾지 못한 까닭에 git 의 말을 싣는다. `..` 이나 링크가 든 값은 그
    사유를 낸다. 그 밖에 cwd 아래의 절대 경로는 볼 자리가 그것 하나라, 거기 파일이 없으면 「기록 파일이 없다」 만 낸다.

마지막 줄과 종료 코드(판결 줄은 stdout):
    record-source: PLACED <brief 경로 — 받은 글자에서 도출한 것>      0   (place)
    record-source: NONE                                                0   (place) 상태 파일에 기록 칸이 없다
    record-source: LOADABLE                                            0   (check) 걸리는 줄이 없다
    record-source: UNLOADABLE <n>줄 — 첫 줄 기록 <k>째 줄(<사유>)       4   쓰지 않는다 — 앞에 걸린 줄마다 한 줄
    [record_source] <사유>  (stderr)                                    2   인자 오류 · 읽지 못함 · 거절 · 쓰지 못함
    (그 밖의 예외는 잡지 않는다 — 스크립트 결함을 입력에 대한 거절처럼 보이지 않게 traceback · 종료 코드 1 로 둔다)

UNLOADABLE 앞의 걸린 줄 한 줄 꼴: `기록 <k>째 줄 — <풀이>(<사유 이름>): <그 줄의 글자>` — 풀이는
`brief_body.ANCHOR_REASON_TEXT` 의 것이고, 글자의 보이지 않는 글자(제어 · 줄 나눔 · 공백이 아닌 빈칸 글자)는
`\\uXXXX` 꼴로 드러낸다. 그 줄이 사용자의 글인지 모델의 글인지는 판정하지 않는다 — 기록을 읽는 규칙으로 가르는 것은 모델이다.

싣는 꼴은 `raw_source` 의 것이다 — 열 0 물결표 펜스 안에 줄마다 빈칸 넷(`raw_source._fence` · `_block`). 날 글을 열 0
펜스에 그대로 넣으면 기록의 `## ` 제목이 §6 의 끝으로 읽혀 게이트가 막는다. 들여 쓴 꼴에서도 게이트가 거부하는 줄
(앵커처럼 읽히는 줄)은 `problems` 가 기존 문법(`section6` · `brief_body.anchor_lines`)에 물어 기록의 줄 번호로 알린다 —
고쳐 쓰지 않는다.

경로 안전 검사는 `state_path.inside_root` 하나를 진입(`interview_state.tree_rel`)과 함께 쓴다 — 링크인 기록 · 링크를
거치는 기록 · 잰 루트 밖 기록은 따라가지 않고 거절한다. 재는 루트는 서로 다르다: 진입의 `tree_rel` 은 기록 자기 폴더가
속한 트리(git 이 아니면 기록 자기 폴더), `place` 는 상태 파일 폴더가 속한 트리(git 이 아니면 상태 파일 폴더), `check` 는
cwd 의 작업 트리(git 이 아니면 cwd — 의도 폴더 아래에 댄 값도 cwd 에서 잰다)다. `place` 는 `raw_source.locate` 를
부르지 않는다.
"""
from __future__ import annotations

import argparse
import os
import stat
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from state_path import (OUTSIDE_REASONS, frontmatter_scalars, git_tree, inside_root, intent_dirs,  # noqa: E402
                        physical_cwd_prefix, said_at, stdout_utf8)
import brief_body  # noqa: E402
import raw_source as rs  # noqa: E402
import section6  # noqa: E402
import seed_review_log as srl  # noqa: E402

INTENT_RECORD = "intent-record"
STATE_KEY = "intent_record"
RECORD_NONE = "없음"
FIRST_LABEL = "최초 요청"
READ_NOTE = ("> **첫 칸 읽는 법** — 첫 칸은 의도 맞추기 기록 전문이다. "
             "그 안의 「원문」 절과 라운드마다의 「받은 답」 블록만 사용자의 말이고, "
             "그 밖의 줄(요약 · 질문 · 추천 · 넘김 · 메모)은 모델의 글이다. "
             "추천 수락은 사용자가 고른 모델 문장이다.")
NOTE_HEAD = READ_NOTE.partition(" — ")[0]   # 앞 판이 남긴 줄도 이 머리로 알아본다

R_STATE_UNREADABLE = "상태 파일을 읽지 못했다 — %s"
R_UNSAFE = "상태 파일의 기록 경로가 작업 트리 밖이거나 링크를 거친다 — %s: %s"
R_UNSAFE_ARG = "기록 경로가 작업 트리 밖이거나 링크를 거친다 — %s: %s"
R_MISSING_ARG = "기록 파일이 없다 — %s"
R_MISSING_NONGIT = "기록 파일이 없다 — %s (git 이 아닌 폴더라 의도 폴더 %s 와 작업 폴더 기준으로 찾았다)"
R_UNSAFE_UNCHECKED = "작업 트리를 확인하지 못했다 — %s (기록 경로 %s)"
R_MISSING_UNCHECKED = ("기록 파일을 찾지 못했다 — %s (작업 트리를 확인하지 못했다 — %s. "
                       "의도 폴더 %s 와 작업 폴더 기준으로만 찾았다)")
R_MISSING = "상태 파일이 가리키는 기록 파일이 없다 — %s"
R_STATE_UNCHECKED = ("작업 트리를 확인하지 못했다 — %s (상태 파일의 기록 경로 %s 를 상태 파일 폴더 안에서 찾지 못했고, "
                     "그 밖은 확인하지 않았다)")
R_NOT_RECORD = "기록 파일 머리의 type 이 intent-record 가 아니다 — %s"
R_NOT_IN_INTENT = ("기록 파일이 의도 폴더 아래에 있지 않다 — %s (git 이 아닌 폴더에서는 brief 에 실을 때 의도 폴더 %s "
                   "아래에서만 기록을 찾는다. 기록을 그 폴더로 옮긴다)")
R_VALUE = "기록 경로를 의도 폴더 기준으로 적지 않았다 — %s (git 이 아닌 폴더에서는 의도 폴더 %s 기준으로 적는다: %s)"
R_NOT_FILE = "기록 경로가 일반 파일이 아니다(폴더 등) — %s"
R_UNREADABLE = "기록 파일을 읽지 못했다(권한이 없거나 UTF-8 이 아니다) — %s"
R_UNCHECKED = "기록 파일을 확인하지 못했다 — %s: %s"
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
    """상태 파일 머리의 `intent_record:` 가 가리키는 기록 파일. 칸이 없거나 비었거나 `없음` 이면 None.
    git 의 작업 트리가 아니면 기준은 상태 파일의 폴더다. git 이 거부해 그 폴더를 쓴 때는 그것이 작업 트리의 루트인지 모르므로,
    거기서 찾지 못한 기록을 「없다」 · 「밖이다」 라고 하지 않고 git 의 말을 낸다."""
    state_path = Path(state_path)
    fm = frontmatter_scalars(state_path)
    if fm is None:
        raise RecordRefused(R_STATE_UNREADABLE % state_path)
    value = fm.get(STATE_KEY, "")
    if not value or value == RECORD_NONE:
        return None
    top, kind, said = git_tree(state_path.parent)
    root = Path(top) if kind == "ok" else state_path.parent.resolve()
    if kind == "unknown" and not _found_below(root, value):
        folder = physical_cwd_prefix(os.path.abspath(str(state_path.parent)), os.getcwd())
        raise RecordRefused(R_STATE_UNCHECKED % (said_at(folder, said), value))
    return record_at(root, value, R_UNSAFE, R_MISSING)


def _found_below(root: Path, value: str) -> bool:
    """`root` 아래의 `value` 자리에 무엇이든(끊긴 링크도) 있는가. `..` 이 든 값은 자리를 보지 않고 거절할 값이라 참으로 둔다.
    확인하지 못한 자리는 `_checked_mode` 가 거절한다."""
    path = root / value
    if ".." in path.parts:
        return True
    if root != path and root not in path.parents:
        return False
    return os.path.lexists(str(path)) or _checked_mode(path, value) is not None


def _checked_mode(path: Path, value: str) -> "int | None":
    """`path` 의 `st_mode`, 없으면 None. 확인하지 못하면(권한 · 너무 긴 이름) 「없다」 가 아니라 거절이다."""
    try:
        return rs._mode(path)
    except OSError as exc:
        raise RecordRefused(R_UNCHECKED % (value, exc.strerror))


def record_at(root: Path, value: str, unsafe: str = R_UNSAFE_ARG, missing: str = R_MISSING_ARG,
              path: "Path | None" = None) -> Path:
    """작업 트리 루트 `root` 기준 `value`(절대 경로도 받는다)의 기록 파일 — 안전 · 있음 · 읽힘 · type 을 확인한다.
    `path` 를 주면 `root/value` 대신 그 경로를 확인한다 — 안전은 여전히 `root` 에서 재고, 사유 줄에는 `value` 대신 `root` 기준의 그 경로를 싣는다."""
    if path is None:
        path = Path(root) / value
    else:
        value = os.path.relpath(str(path), str(root))
    why = inside_root(path, root)
    if why:
        raise RecordRefused(unsafe % (value, why))
    mode = _checked_mode(path, value)
    if mode is None:
        raise RecordRefused(missing % value)
    if not stat.S_ISREG(mode):
        raise RecordRefused(R_NOT_FILE % value)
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
    본문 줄 1 은 앵커, 2 는 여는 펜스, 3..2+n 이 기록의 줄이다. 그 밖의 줄이 걸리면 꼴 자체의 결함이라 거절한다.
    다른 줄 나눔 글자(홀로 선 CR · U+2028 등 — `seed_review_log.separator_lines`)가 든 줄도 `line_separator` 로 낸다
    (`raw_source.load_problems` 와 같다) — 게이트 · 원문 완전성 검사는 그 글자에서 줄을 나눠 읽어 첫 칸이 기록과 어긋난다.
    줄 순서대로, 같은 줄이면 `anchor_lines` 의 사유가 먼저다."""
    candidate = rs.placed_text(_PROBE_BRIEF, first_cell_item(text))
    ambiguous = section6.ambiguities(candidate)
    if ambiguous:
        raise RecordRefused(R_SHAPE % "; ".join(ambiguous))
    n = len(text.split("\n"))
    out = []
    for line_no, why in brief_body.anchor_lines(section6.body(candidate))[1]:
        if not 3 <= line_no <= 2 + n:
            raise RecordRefused(R_SHAPE % ("§6 본문 %d째 줄(%s)" % (line_no, why)))
        out.append((line_no - 2, 0, why))
    out.extend((k, 1, rs.R_LINE_SEPARATOR) for k in srl.separator_lines(text))
    out.sort(key=lambda x: (x[0], x[1]))
    return [(k, why) for k, _, why in out]


def unloadable_line(found: "list[tuple[int, str]]") -> str:
    k, why = found[0]
    return "record-source: UNLOADABLE %d줄 — 첫 줄 기록 %d째 줄(%s)" % (len({n for n, _ in found}), k, why)


def _visible(s: str) -> str:
    """보이지 않는 글자(제어 · 줄 나눔 · 공백이 아닌 빈칸 글자)를 `\\uXXXX` 로 드러낸 한 줄."""
    return "".join(c if c == " " or c.isprintable() else "\\u%04x" % ord(c) for c in s)


# `brief_body.ANCHOR_REASON_TEXT` 에 없는 사유의 풀이 — 같은 꼴(무엇이 든 줄인지 · 왜 문제인지)로.
REASON_TEXT = {
    rs.R_LINE_SEPARATOR: "줄을 나누는 다른 글자(홀로 선 CR · U+2028 등)가 든 줄이라 읽는 쪽마다 줄 나눔이 달라지는 줄",
}


def reason_text(why: str) -> str:
    return brief_body.ANCHOR_REASON_TEXT.get(why) or REASON_TEXT.get(why, why)


def problem_lines(text: str, found: "list[tuple[int, str]]") -> "list[str]":
    """걸린 줄마다 한 줄 — `기록 <k>째 줄 — <풀이>(<사유 이름>): <글자>`. 한 줄에 사유가 여럿이면 ` · ` 로 잇는다."""
    lines = text.split("\n")
    whys: "dict[int, list[str]]" = {}
    for k, why in found:
        if why not in whys.setdefault(k, []):
            whys[k].append(why)
    out = []
    for k in sorted(whys):
        reason = " · ".join("%s(%s)" % (reason_text(w), w) for w in whys[k])
        out.append("기록 %d째 줄 — %s: %s" % (k, reason, _visible(lines[k - 1]) if 0 < k <= len(lines) else ""))
    return out


def with_note(brief_text: str) -> str:
    """S1 앵커 줄 바로 위에 `READ_NOTE` 한 줄. 이미 있으면(사이에 빈 줄이 있어도) 그대로, 앞 판의 글이면 지금 글로 바꾼다."""
    sp = section6.span(brief_text)
    if sp is None:
        raise rs.PlaceRefused(rs.E_NO_S1)
    anchors = brief_body.anchor_lines(brief_text[sp[1]:sp[2]])[0]
    s1 = next((n for n, sid, _ in anchors if sid == "S1"), None)
    if s1 is None:
        raise rs.PlaceRefused(rs.E_NO_S1)
    lines = brief_body.split_lines(brief_text[sp[1]:sp[2]])
    above = s1 - 1
    while above and not lines[above - 1].strip():
        above -= 1
    if above and lines[above - 1] == READ_NOTE:
        return brief_text
    if above and lines[above - 1].startswith(NOTE_HEAD):
        lines[above - 1] = READ_NOTE
    else:
        lines.insert(s1 - 1, READ_NOTE)
    new_body = "\n".join(lines)
    return brief_text[:sp[1]] + new_body + brief_text[sp[2]:]


# ── CLI ───────────────────────────────────────────────────────────────────────

def _err(msg: str) -> int:
    """사유를 한 줄로 낸다 — 사유에 실린 경로에 줄바꿈이 있어도 줄이 나뉘지 않는다."""
    print("[record_source] %s" % " ".join(msg.splitlines()), file=sys.stderr)
    return 2


class _Parser(argparse.ArgumentParser):
    def error(self, message: str):
        sys.exit(_err(message))


def _brief_of(interview: str) -> str:
    suffix = ".state.md"
    return interview[:-len(suffix)] + ".md" if interview.endswith(suffix) else interview


def _cmd_place(interview: str) -> int:
    if not rs._is_file(Path(interview)):
        return _err(E_NO_FILE % interview)
    try:
        state = rs.state_of(interview)
    except ValueError as exc:   # 인자 꼴(brief · 상태 파일이 아님)
        return _err(str(exc))
    brief_s = _brief_of(interview)
    brief = Path(brief_s)
    if brief.is_symlink():
        return _err("결과물이 링크다 — %s" % brief_s)
    if not rs._is_file(state):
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
        return _unloadable(text, found)
    if not rs._is_file(brief):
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
    rs.print_placed("record-source", brief_s)
    return 0


def _unloadable(text: str, found: "list[tuple[int, str]]") -> int:
    for line in problem_lines(text, found):
        print(line)
    print(unloadable_line(found))
    return 4


def _check_target(record_arg: str) -> Path:
    """check 가 검사할 기록 파일. 경로 안전(링크 · 밖 · `..`)은 늘 cwd 의 작업 트리 루트에서 잰다.
    git 이면 그 루트 기준 `record_arg` 하나다. git 이 아니면(루트 = cwd) 값을 대어 볼 자리가 둘이다 — ① 의도 폴더 아래
    (`<의도 폴더>/<값>` — 끝맺음 `recorded` 가 상태 파일 폴더 기준으로 푸는 것과 같은 파일) ② cwd 아래. ① 에 무엇이든
    있으면(링크 포함) 그것을 확인하고, 없으면 ② 로 간다. ② 의 기록은 의도 폴더 아래 파일의 절대 경로일 때만 받는다 —
    끝맺음은 의도 폴더 밖을 찾지 않고 상대 경로를 그 폴더에 댄다. 의도 폴더를 정하지 못했거나 두 자리가 같은 경로(절대 경로 값)면
    ② 만 본다. 어느 자리에도 없으면 값이 루트 기준으로 안전하지 않을 때 그 거절 사유를, 안전하면 「없다」 를 낸다.
    git 이 거부했으면(저장소가 아니라는 답이 아니다) 같은 자리를 보되, cwd 가 작업 트리의 루트인지 모르므로 「밖이다」 ·
    「없다」 대신 작업 트리를 확인하지 못했다는 것과 git 의 말을 낸다. 다만 cwd 아래의 절대 경로에 파일이 없으면 git 의
    말 없이 「없다」 다. `..` 과 링크는 루트와 상관없는 사실이라 그 사유 그대로다."""
    top, kind, said = git_tree(os.getcwd())
    if kind == "ok":
        return record_at(Path(top), record_arg)
    root = Path(os.getcwd()).resolve()
    intent = intent_dirs(root, False)[0]
    in_cwd = Path(root) / record_arg
    in_intent = None if intent is None else Path(intent) / record_arg
    if in_intent is not None and os.path.abspath(str(in_intent)) == os.path.abspath(str(in_cwd)):
        in_intent = None
    if in_intent is not None and os.path.lexists(str(in_intent)):     # ① — 안전은 cwd 루트에서 잰다
        return record_at(root, record_arg, path=in_intent)
    why = inside_root(in_cwd, root)
    if why in OUTSIDE_REASONS and kind == "unknown":
        raise RecordRefused(R_UNSAFE_UNCHECKED % (said, record_arg))
    if in_intent is None or os.path.lexists(str(in_cwd)):              # ②
        found = record_at(root, record_arg)
        below = None if intent is None else Path(os.path.realpath(str(intent)))   # `resolve()` 는 링크의 고리에서 죽는다
        real = Path(os.path.realpath(str(found)))
        if below is None or (in_intent is None and below in real.parents):
            return found
        if kind == "unknown":
            raise RecordRefused(R_UNSAFE_UNCHECKED % (said, record_arg))
        if below in real.parents:
            raise RecordRefused(R_VALUE % (record_arg, intent, real.relative_to(below)))
        raise RecordRefused(R_NOT_IN_INTENT % (record_arg, intent))
    if why:                                                            # 두 자리를 다 봤는데 없다
        raise RecordRefused(R_UNSAFE_ARG % (record_arg, why))
    for spot in (in_intent, in_cwd):                                    # 확인하지 못한 자리가 있으면 「없다」 라고 하지 않는다
        if spot is not None:
            _checked_mode(spot, record_arg)
    if kind == "unknown":
        raise RecordRefused(R_MISSING_UNCHECKED % (record_arg, said, intent))
    raise RecordRefused(R_MISSING_NONGIT % (record_arg, intent))


def _cmd_check(record_arg: str) -> int:
    record = _check_target(record_arg)
    try:
        text = record_text(record)
    except (OSError, UnicodeDecodeError):
        return _err(R_UNREADABLE % record_arg)
    found = problems(text)
    if found:
        return _unloadable(text, found)
    print("record-source: LOADABLE")
    return 0


def main(argv: "list[str] | None" = None) -> int:
    stdout_utf8()
    ap = _Parser(prog="record_source.py")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("place").add_argument("--interview", required=True)
    sub.add_parser("check").add_argument("--record", required=True)
    try:
        a = ap.parse_args(argv)
    except SystemExit as exc:
        return 2 if exc.code not in (0, None) else 0
    try:
        if a.cmd == "check":
            return _cmd_check(a.record)
        return _cmd_place(a.interview)
    # 의도한 거절과 확인하지 못한 경로(OSError)만 — 그 밖의 예외는 결함이라 traceback 으로 둔다
    except (RecordRefused, rs.PlaceRefused, OSError) as exc:
        return _err(str(exc))


if __name__ == "__main__":
    sys.exit(main())
