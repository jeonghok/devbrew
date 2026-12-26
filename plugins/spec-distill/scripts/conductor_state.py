#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conductor_state.py — 리더 기계 상태(`machine.md`)의 형식 · 읽기 · 원자 쓰기 · 세션 표지.

기계 상태는 이 기계에서만 뜻이 있는 것(PR 번호 캐시 · 실행 원장 위치 · 자원 · 살아 있는 agent · 작업(로드맵 밖 일 포함) · 에픽 PR 번호 기록 · 기다리는 질문 ·
아직 커밋하지 못한 기록)만 담는다. 이어 가기에 필요한 기록은 에픽 설계문서의 절이 주인이다.
넘김 상태 계산은 읽기 전용 `roadmap_model.py` 가 하고 여기서 다시 내보낸다. 상태 계산(`roadmap_status.py`) · 화면(`control_plane.py`) · 리더 스크립트가 이 모듈 하나를 쓴다.

명령줄(읽기만):
  conductor_state.py path --roadmap <로드맵 레포 상대경로>   이 기계의 기계 상태 파일 경로
  conductor_state.py show --roadmap <…>                     읽은 결과 JSON — 깨졌으면 사유와 rc 3
"""
from __future__ import annotations

import argparse
import contextlib
import datetime
import fcntl
import json
import os
import re
import sys
import tempfile
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import repo_defaults  # noqa: E402
import workflow_superpowers  # noqa: E402
from ledger_marker import _atomic_write, _read_line  # noqa: E402 — 리뷰 원장 표지와 같은 방식
from roadmap_model import (  # noqa: E402,F401 — 옮긴 이름의 옛 자리
    CONFIRM_RE, EPIC_RE, FormatError, IMPL_PREFIX, ISSUE_RE, RECEIVED, RECORD_HEADING, RULINGS_HEADING, _headings,
    confirmed_keys, handoff_key, handoff_rows, impl_done, rulings_archived, section_lines)
from state_path import SESSION_PATTERN, state_root  # noqa: E402

MACHINE_FILE = "machine.md"
MARKER = "conducting-by"
TYPE = "conductor-machine"
WRITER = "spec-distill"
VERSION_RE = re.compile(r"\d+\.\d+\.\d+")
TRUST = "확인한 끝"   # 상태 브랜치에서 남의 고침을 재는 기준 끝 — `확인` 은 사람이 받아들인 끝, `씀` 은 이 기계가 만든 커밋
TRUST_WHY = ("확인", "씀")
HOLDERS = "표지 세션"   # 지휘 표지를 잡은 세션과 잡은 때 — 세션마다 한 줄, 마지막으로 잡은 차례
SECTIONS = (
    ("PR", ("브랜치", "번호", "상태", "확인한 때", "headRefOid", "교차 레포", "baseRefName", "mergeCommit", "쓴 세션")),
    ("에픽 PR", ("에픽", "브랜치", "번호", "적은 때", "쓴 세션")),
    ("실행 원장", ("에픽", "계획", "원장", "읽은 줄")),
    ("자원", ("종류", "경로", "에픽", "용도", "만든 때")),
    ("살아 있는 agent", ("이름", "에픽", "일", "worktree", "보낸 때")),
    ("작업", ("종류", "이름", "에픽", "단계", "담당", "근거")),
    ("기다리는 질문", ("에픽", "기대는 일", "질문")),
    ("지금 묻는 질문", ("에픽", "종류", "건 길", "언제부터", "세션")),
    ("쌓인 기록", ("에픽", "절", "글")),
    (TRUST, ("끝", "까닭", "때", "세션")),
    ("레포 설정", ("키", "값")),
    ("시작 승인", ("세션", "때", "규모")),
    (HOLDERS, ("세션", "잡은 때")),
)
COLUMNS = dict(SECTIONS)
EPIC_PR = "에픽 PR"
ASKING = "지금 묻는 질문"
ASK_KINDS = ("설계 대화", "spec 승인", "계획 검토", "흐름 승인", "걸음 건너뜀", "옮긴 질문", "머지", "그 밖")   # 둘째–다섯째는 사람 줄의 종류 이름과 글자가 같다 — 문서 테스트가 human_lines.KINDS 와 견준다
ASK_VIA = ("질문 창", "턴 끝")
ASK_WINDOW = ASK_VIA[0]
ASK_NO_EPIC = "로드맵 밖"
# 시각 꼴 하나 — `\d` 를 쓰지 않는다(다른 문자 체계의 숫자가 지나간다). 꼴만 본다: 달력 검사는 parse_stamp 몫이다.
STAMP_RE = re.compile(r"[0-9]{4}-[0-9]{2}-[0-9]{2} [0-9]{2}:[0-9]{2} [+-][0-9]{4}")
ASK_EPIC_RE = re.compile(r"[A-Z][0-9]+[a-z]?")
ASK_TASK_MAX = 40   # 로드맵 밖 과제 이름의 길이
ASK_EPIC_WANT = ("에픽은 에픽 이름 · %s · %s(<과제 이름>) 가운데 하나다 — 과제 이름은 글자나 숫자로 시작하고 "
                 "글자 · 숫자 · _ · . · - 만 쓰는 %d자 이하의 한 낱말" % (ASK_NO_EPIC, ASK_NO_EPIC, ASK_TASK_MAX))
_BLANK_LETTERS = "\u115f\u1160\u3164\uffa0"   # 한글 채움 글자 — 글자로 분류되지만 화면에는 빈칸이다
OPTIONAL_SECTIONS = ("작업", EPIC_PR, ASKING, TRUST, HOLDERS)
RETIRED_SECTIONS = ("레포 설정", "시작 승인")  # 읽기에서 줄 검사 없이 버리고 쓰기에서 머리를 쓰지 않는 옛 절
RECORDED_MISSING = "PR %s 이 PR 캐시에 없다 — 리더를 돌려 캐시를 채운다"
WORK_DONE = ("끝", "끝남", "머지됨")  # 「작업」 단계 칸에서 끝으로 세는 낱말 — 지휘 절차(conducting-step-1.md)가 같은 낱말을 밝힌다
PR_STATES = ("열림", "머지됨", "닫힘")
PR_NUMBER_RE = re.compile(r"#\d+")
PR_CROSS = ("예", "아니오")
OID_RE = re.compile(r"[0-9a-f]{40}")
OLD_PR_CELLS = 4
NO_PR = "-"  # PR 절의 「확인함 · PR 0개」 줄 — 번호 칸이 `-` 이고 상태 칸이 NO_PR_STATE, 확인한 때 · 쓴 세션 밖의 칸은 모두 `-`
NO_PR_STATE = "PR 0개"
NO_PR_BLANK = ("headRefOid", "교차 레포", "baseRefName", "mergeCommit")
SEP = " · "


class MachineError(ValueError):
    """기계 상태를 읽거나 쓸 수 없다 — 빈 상태로 읽지 않는다. action_in_message 면 메시지 끝이 할 일이다."""
    action_in_message = False


class OldPrRows(MachineError):
    """옛 판이 쓴 4칸 PR 캐시 줄 — 메시지가 고치는 명령(`--reset`)이다."""
    action_in_message = True


class WriterStop(MachineError):
    """판 · writer 문장 — 메시지 끝이 할 일(업데이트 · 다시 설치 · writer 줄 확인)이다."""
    action_in_message = True


class NotHolder(MachineError):
    """지휘 표지가 이 세션 것이 아니다 — 다시 해도 쓸 수 없다."""


# ── 경로 ─────────────────────────────────────────────────────────────────────

def machine_dir(root, roadmap_rel: str) -> Path:
    """<state-root>/conductor/<로드맵 폴더 이름>."""
    parts = [p for p in roadmap_rel.strip("/").split("/") if p]
    if len(parts) < 2 or parts[-2] in (".", "..") or ".." in parts:
        raise MachineError("로드맵 경로에서 폴더 이름을 얻지 못했다: %r" % roadmap_rel)
    return Path(root) / repo_defaults.CONDUCTOR_DIR / parts[-2]


def machine_path(root, roadmap_rel: str) -> Path:
    return machine_dir(root, roadmap_rel) / MACHINE_FILE


# ── 판 ───────────────────────────────────────────────────────────────────────

def version_triple(text: str) -> tuple[int, int, int] | None:
    """판 문자열에서 첫 숫자 셋(`8.7.0`)을 정수로. 없으면 None."""
    m = VERSION_RE.search(str(text))
    return tuple(int(p) for p in m.group(0).split(".")) if m else None


def own_version() -> str:
    """이 플러그인의 판 — `.claude-plugin/plugin.json` 의 `version`."""
    path = Path(__file__).resolve().parent.parent / ".claude-plugin" / "plugin.json"
    try:
        version = json.loads(path.read_text(encoding="utf-8")).get("version")
    except (OSError, ValueError, AttributeError) as exc:
        raise WriterStop("플러그인 판을 읽지 못했다: %s (%s) — 플러그인을 다시 설치한다" % (path, type(exc).__name__))
    if not isinstance(version, str) or not version.strip():
        raise WriterStop("플러그인 판이 비어 있다: %s — 플러그인을 다시 설치한다" % path)
    return version.strip()


def _own_triple():
    own = own_version()
    triple = version_triple(own)
    if triple is None:
        raise WriterStop("판을 비교하지 못했다 — 지금 판(%s %s)에 숫자 셋(예: 8.7.0)이 없다 — 플러그인을 다시 설치한다"
                           % (WRITER, own))
    return own, triple


def _check_writer(writer):
    """머리말의 `writer` — 없으면 지나간다(쓴 판을 찍기 전 판이 쓴 파일)."""
    if writer is None:
        return
    if writer.split(" ", 1)[0] != WRITER:
        raise WriterStop("이 기계 상태를 쓴 것이 %s 가 아니다(%s) — 기계 상태 파일 머리말의 writer 줄을 확인한다"
                           % (WRITER, writer))
    wrote = version_triple(writer)
    if wrote is None:
        raise WriterStop("판을 비교하지 못했다 — 이 기계 상태를 쓴 판(%s)에 숫자 셋(예: 8.7.0)이 없다 — "
                           "기계 상태 파일 머리말의 writer 줄을 확인한다" % writer)
    own, triple = _own_triple()
    if wrote > triple:
        raise WriterStop("이 기계 상태는 더 새 판(%s)이 썼다 — 플러그인을 업데이트하고 세션을 다시 연다(지금 판 %s)"
                           % (writer, own))


# ── 형식 ─────────────────────────────────────────────────────────────────────

def empty() -> dict:
    return dict((name, []) for name, _cols in SECTIONS)


def no_pr_row(branch: str, when: str, session: str) -> dict:
    """PR 이 하나도 없다고 확인한 브랜치의 PR 절 줄."""
    row = {"브랜치": branch, "번호": NO_PR, "상태": NO_PR_STATE, "확인한 때": when, "쓴 세션": session}
    row.update((c, "-") for c in NO_PR_BLANK)
    return row


def _task_letter(ch: str) -> bool:   # `\w` 는 ½ · ① 같은 숫자 꼴 기호까지 받는다
    return (ch.isalpha() or ch.isdecimal()) and ch not in _BLANK_LETTERS


def ask_epic_ok(cell: str) -> bool:
    """「지금 묻는 질문」 의 에픽 칸 — 에픽 이름 · 로드맵 밖 · 로드맵 밖(<과제 이름>). 과제 이름은 원격에 올라가고 남이 쓴 STATUS 에서도 읽는다."""
    if ASK_EPIC_RE.fullmatch(cell) or cell == ASK_NO_EPIC:
        return True
    head = ASK_NO_EPIC + "("
    if not (cell.startswith(head) and cell.endswith(")")):
        return False
    name = cell[len(head):-1]
    return 0 < len(name) <= ASK_TASK_MAX and _task_letter(name[0]) and all(_task_letter(ch) or ch in "_.-" for ch in name)


def _check_row(section: str, row: dict, where: str):
    if section == "PR" and row["번호"] == NO_PR:
        if row["상태"] != NO_PR_STATE or any(row[c] != "-" for c in NO_PR_BLANK):
            raise MachineError("%s: 번호가 `-` 인 PR 줄은 상태가 %s 이고 %s 칸이 `-` 다: %r"
                               % (where, NO_PR_STATE, " · ".join(NO_PR_BLANK), row))
    elif section == "PR":
        if not PR_NUMBER_RE.fullmatch(row["번호"]):
            raise MachineError("%s: PR 번호는 `#<숫자>` 다: %r" % (where, row["번호"]))
        if row["상태"] not in PR_STATES:
            raise MachineError("%s: PR 상태는 %s 중 하나다: %r" % (where, " · ".join(PR_STATES), row["상태"]))
        if not OID_RE.fullmatch(row["headRefOid"]):
            raise MachineError("%s: headRefOid 는 40자 16진이다: %r" % (where, row["headRefOid"]))
        if row["교차 레포"] not in PR_CROSS:
            raise MachineError("%s: 교차 레포는 %s 중 하나다: %r" % (where, " · ".join(PR_CROSS), row["교차 레포"]))
        if row["mergeCommit"] != "-" and not OID_RE.fullmatch(row["mergeCommit"]):
            raise MachineError("%s: mergeCommit 은 40자 16진이거나 `-` 다: %r" % (where, row["mergeCommit"]))
    if section == EPIC_PR:
        if not EPIC_RE.fullmatch(row["에픽"]):
            raise MachineError("%s: 에픽 이름 꼴이 아니다: %r" % (where, row["에픽"]))
        if not PR_NUMBER_RE.fullmatch(row["번호"]):
            raise MachineError("%s: PR 번호는 `#<숫자>` 다: %r" % (where, row["번호"]))
    if section == ASKING:
        if not ask_epic_ok(row["에픽"]):
            raise MachineError("%s: %s: %r" % (where, ASK_EPIC_WANT, row["에픽"]))
        if row["종류"] not in ASK_KINDS:
            raise MachineError("%s: 종류는 %s 중 하나다: %r" % (where, " · ".join(ASK_KINDS), row["종류"]))
        if row["건 길"] not in ASK_VIA:
            raise MachineError("%s: 건 길은 %s 중 하나다: %r" % (where, " · ".join(ASK_VIA), row["건 길"]))
        if not STAMP_RE.fullmatch(row["언제부터"]):
            raise MachineError("%s: 언제부터는 `YYYY-MM-DD HH:MM ±HHMM` 꼴이다: %r" % (where, row["언제부터"]))
        if not SESSION_PATTERN.fullmatch(row["세션"]):
            raise MachineError("%s: 세션은 session id 꼴이다: %r" % (where, row["세션"]))
    if section == TRUST:
        if not OID_RE.fullmatch(row["끝"]):
            raise MachineError("%s: 끝은 40자 16진이다: %r" % (where, row["끝"]))
        if row["까닭"] not in TRUST_WHY:
            raise MachineError("%s: 까닭은 %s 중 하나다: %r" % (where, " · ".join(TRUST_WHY), row["까닭"]))
        if not STAMP_RE.fullmatch(row["때"]):
            raise MachineError("%s: 때는 `YYYY-MM-DD HH:MM ±HHMM` 꼴이다: %r" % (where, row["때"]))
        if not SESSION_PATTERN.fullmatch(row["세션"]):
            raise MachineError("%s: 세션은 session id 꼴이다: %r" % (where, row["세션"]))
    if section == HOLDERS:
        if not SESSION_PATTERN.fullmatch(row["세션"]):
            raise MachineError("%s: 세션은 session id 꼴이다: %r" % (where, row["세션"]))
        if row["잡은 때"] != "-" and not STAMP_RE.fullmatch(row["잡은 때"]):
            raise MachineError("%s: 잡은 때는 `YYYY-MM-DD HH:MM ±HHMM` 꼴이거나 `-` 다: %r" % (where, row["잡은 때"]))
    if section == "실행 원장" and not re.fullmatch(r"[0-9]+", row["읽은 줄"]):
        raise MachineError("%s: 읽은 줄은 숫자다: %r" % (where, row["읽은 줄"]))


def parse_machine(text: str, roadmap_rel: str, skip: tuple = ()) -> dict:
    """skip 에 든 절은 줄 검사 없이 비운다."""
    lines = text.split("\n")
    if not lines or lines[0] != "---":
        raise MachineError("frontmatter 가 없다")
    try:
        end = lines.index("---", 1)
    except ValueError:
        raise MachineError("frontmatter 가 닫히지 않았다")
    head = dict(line.split(": ", 1) for line in lines[1:end] if ": " in line)
    if head.get("type") != TYPE:
        raise MachineError("type 이 %s 가 아니다" % TYPE)
    if head.get("roadmap") != roadmap_rel:
        raise MachineError("다른 로드맵의 기계 상태다: %s" % head.get("roadmap"))
    _check_writer(head.get("writer"))
    data, cur = empty(), None
    for n, line in enumerate(lines[end + 1:], end + 2):
        if not line.strip():
            continue
        if line.startswith("## "):
            cur = line[3:].strip()
            if cur not in COLUMNS:
                raise MachineError("%d줄: 모르는 절 %r" % (n, cur))
            continue
        if cur in skip:
            continue
        if cur in RETIRED_SECTIONS:
            continue
        if cur is None or not line.startswith("- "):
            raise MachineError("%d줄: 읽지 못한 줄 %r" % (n, line))
        cols = COLUMNS[cur]
        cells = [c.strip() for c in line[2:].split(SEP, len(cols) - 1)]
        if cur == "PR" and len(cells) == OLD_PR_CELLS:
            raise OldPrRows("%d줄: 옛 판이 쓴 PR 캐시 줄이다(칸 4개) — ledger pr-refresh --roadmap <로드맵> "
                               "--session <세션> --reset 으로 다시 채운다" % n)
        if len(cells) != len(cols) or not all(cells):
            raise MachineError("%d줄: %s 절의 칸 %d개(%s)가 아니다" % (n, cur, len(cols), " · ".join(cols)))
        row = dict(zip(cols, cells))
        _check_row(cur, row, "%d줄" % n)
        data[cur].append(row)
    seen = set()
    for row in data[EPIC_PR]:
        key = (row["에픽"], row["브랜치"])
        if key in seen:
            raise MachineError("에픽 PR 절에 같은 (에픽, 브랜치) 줄이 둘 이상이다: %s, %s" % key)
        seen.add(key)
    return data


def recorded_number(epic_rows: list, epic: str, branch: str):
    """에픽 PR 절에 적힌 (에픽, 브랜치) 의 번호(`#12` 꼴) — 없으면 None."""
    for row in epic_rows:
        if row["에픽"] == epic and row["브랜치"] == branch:
            return row["번호"]
    return None


def recorded_cache_row(epic_rows: list, pr_rows: list, epic: str, branch: str) -> tuple:
    """(None, None) 적은 번호 없음 · (번호, 줄) · (번호, None) 캐시에 그 (브랜치, 번호) 줄 없음. 번호가 `-` 인 줄은 보지 않는다."""
    number = recorded_number(epic_rows, epic, branch)
    if number is None:
        return (None, None)
    for row in pr_rows:
        if row["브랜치"] == branch and row["번호"] == number and row["번호"] != NO_PR:
            return (number, row)
    return (number, None)


def render_machine(roadmap_rel: str, data: dict) -> str:
    out = ["---", "type: " + TYPE, "roadmap: " + roadmap_rel, "writer: %s %s" % (WRITER, _own_triple()[0]), "---", ""]
    for name, cols in SECTIONS:
        if name in RETIRED_SECTIONS:
            continue
        if name in OPTIONAL_SECTIONS and not data.get(name):
            continue  # 7.6 에 더한 절 — 비어 있으면 머리를 쓰지 않아 옛 판도 이 파일을 읽는다
        out += ["## " + name, ""]
        for row in data.get(name, []):
            cells = [str(row[c]).replace("\n", " ").strip() for c in cols]
            if not all(cells):
                raise MachineError("%s 절에 빈 칸이 있다: %r" % (name, row))
            if any(SEP in c or c.startswith("·") or c.endswith("·") for c in cells[:-1]):
                raise MachineError("%s 절: 마지막 칸이 아닌 칸에 ` · ` 를 쓰거나 `·` 로 시작·끝낼 수 없다: %r" % (name, row))
            _check_row(name, dict(zip(cols, cells)), name)
            out.append("- " + SEP.join(cells))
        out.append("")
    return "\n".join(out)


def _normalized(data: dict) -> dict:
    out = empty()
    for name, cols in SECTIONS:
        if name in RETIRED_SECTIONS:
            continue
        for row in data.get(name, []):
            out[name].append(dict((c, str(row[c]).replace("\n", " ").strip()) for c in cols))
    return out


def load(path: Path, roadmap_rel: str, skip: tuple = ()) -> dict:
    path = Path(path)
    if path.is_symlink():
        raise MachineError("기계 상태 파일이 링크다: %s" % path)
    if not path.exists():
        return empty()
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise MachineError("기계 상태 파일을 읽지 못했다: %s (%s)" % (path, type(exc).__name__))
    return parse_machine(text, roadmap_rel, skip)


_OLD_REPO_SETTINGS_TODO = (
    "그 값을 옮겨 쓰지 말고, 스위트 대조가 테스트 명령을 모른다고(종료 코드 6) 하면 "
    "사용자에게 다시 물어 --test-command 로 넘기거나 레포 설정 파일(%s)에 올린다" % repo_defaults.SETTINGS_FILE)
OLD_REPO_SETTINGS_SEEN = ("기계 상태 파일에 예전 판이 적은 테스트 명령 줄(`## 레포 설정`)이 남아 있다 — 그 줄은 읽지 않고 "
                          "다음 원장 쓰기에서 지운다. " + _OLD_REPO_SETTINGS_TODO)
OLD_REPO_SETTINGS_DROPPED = ("기계 상태 파일에서 예전 판이 적은 테스트 명령 줄(`## 레포 설정`)을 지웠다 — 그 줄은 이제 "
                             "읽지 않는다. " + _OLD_REPO_SETTINGS_TODO)


def has_old_repo_settings(path) -> bool:
    """옛 `## 레포 설정` 절에 빈 줄 아닌 줄이 있으면 True. 읽지 못하면 False — 읽기 오류는 load 가 낸다."""
    path = Path(path)
    try:
        if path.is_symlink() or not path.is_file():
            return False
        lines = path.read_text(encoding="utf-8").split("\n")
    except (OSError, UnicodeDecodeError):
        return False
    cur = None
    for line in lines:
        if line.startswith("## "):
            cur = line[3:].strip()
        elif cur == "레포 설정" and line.strip():
            return True
    return False


# ── 표지 · 쓰기 ──────────────────────────────────────────────────────────────

def _need_session(session) -> str:
    if not isinstance(session, str) or not SESSION_PATTERN.fullmatch(session):
        raise MachineError("세션 id 형식이 아니다: %r" % (str(session) if session is not None else "")[:32])
    return session


def holder(d: Path):
    return _read_line(Path(d), MARKER) or None


def acquire(d: Path, session: str) -> str:
    """"acquired" · "held" 또는 표지를 쥔 다른 세션 id."""
    _need_session(session)
    d = Path(d)
    d.mkdir(parents=True, exist_ok=True)
    try:
        fd = os.open(str(d / MARKER), os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644)
    except FileExistsError:
        owner = holder(d)
        return "held" if owner == session else (owner or "(빈 표지)")
    try:
        os.write(fd, (session + "\n").encode("utf-8"))
    finally:
        os.close(fd)
    return "acquired"


def note_holder(data: dict, session: str, when: str) -> None:
    """표지 세션 이력에 그 세션의 줄을 끝으로 옮긴다 — 세션마다 한 줄, 잡은 때는 새로."""
    rows = [r for r in data.get(HOLDERS, []) if r["세션"] != session]
    rows.append({"세션": session, "잡은 때": when})
    data[HOLDERS] = rows


def marker_stamp(d: Path) -> str:
    """표지 파일의 바뀐 때 `YYYY-MM-DD HH:MM ±HHMM` — 읽지 못하면 `-`."""
    try:
        mtime = os.stat(str(Path(d) / MARKER)).st_mtime
        return datetime.datetime.fromtimestamp(mtime).astimezone().strftime("%Y-%m-%d %H:%M %z")
    except (OSError, ValueError, OverflowError):
        return "-"


def release(d: Path, session: str) -> bool:
    _need_session(session)
    d = Path(d)
    if holder(d) != session:
        return False
    os.unlink(str(d / MARKER))
    return True


def takeover(d: Path, session: str):
    """표지를 넘겨받는다 — 사용자가 정했을 때만 부른다. 이전 주인을 돌려준다."""
    _need_session(session)
    d = Path(d)
    prev = holder(d)
    _atomic_write(d, MARKER, session + "\n")
    return prev


LOCK_WAIT = 10   # 다른 쓰기가 끝나기를 기다리는 초


@contextlib.contextmanager
def locked(d: Path, what: str = "기계 상태"):
    """폴더 `d` 의 파일을 읽고 고쳐 저장하는 동안 다른 명령의 쓰기를 막는다 — 읽기부터 저장까지 이 안에서 한다. 폴더 자신에 잠금을
    걸어 새 파일이 생기지 않고, 프로세스가 죽으면 풀린다. LOCK_WAIT 초 안에 잡지 못하면 MachineError 다. 파일 잠금이
    안 되는 파일 시스템이면 한 줄을 알리고 잠금 없이 간다. 겹쳐 잡으면 자기를 기다린다.
    `what` 은 오류 글에서 부르는 이름이다."""
    try:
        fd = os.open(str(d), os.O_RDONLY | os.O_DIRECTORY)
    except OSError as exc:
        raise MachineError("%s 폴더를 열지 못했다: %s (%s)" % (what, d, exc.strerror))
    try:
        end = time.monotonic() + LOCK_WAIT
        while True:
            try:
                fcntl.flock(fd, fcntl.LOCK_EX | fcntl.LOCK_NB)
                break
            except BlockingIOError:
                if time.monotonic() >= end:
                    raise MachineError("다른 명령이 %s에 쓰고 있어 %s초를 기다렸으나 끝나지 않았다" % (what, LOCK_WAIT))
                time.sleep(0.05)
            except OSError as exc:   # 파일 잠금이 안 되는 파일 시스템
                print("[spec-distill] %s 폴더를 잠그지 못해 잠금 없이 간다 — %s: %s" % (what, d, exc), file=sys.stderr)
                break
        yield
    finally:
        os.close(fd)


def save(path: Path, roadmap_rel: str, data: dict, session: str) -> None:
    """표지를 쥔 세션만 쓴다. 임시 파일 + os.replace 로 원자적으로. 읽은 것을 고쳐 쓰는 것이면 읽기부터 `locked` 안에서 한다."""
    path = Path(path)
    _need_session(session)
    owner = holder(path.parent)
    if owner != session:
        raise NotHolder("표지가 이 세션 것이 아니다(쥔 세션: %s) — 읽기 전용이다" % (owner or "없음"))
    text = render_machine(roadmap_rel, data)
    if parse_machine(text, roadmap_rel) != _normalized(data):
        raise MachineError("쓴 글을 다시 읽으면 넣은 값과 다르다 — 칸 값에 구분자가 섞였다")
    fd, tmp = tempfile.mkstemp(prefix=".machine.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.replace(tmp, str(path))
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


# ── 설계문서의 절 ────────────────────────────────────────────────────────────

def ledger_rulings(text: str) -> list:
    """실행 방식 원장의 판정 줄 — 줄 나눔과 판정 규칙은 `workflow_superpowers` 의 것이다."""
    return [l.strip() for l in workflow_superpowers.ledger_text_lines(text) if workflow_superpowers.ruling_said(l) is not None]


# ── 넘김 ─────────────────────────────────────────────────────────────────────

def confirm_line(giver: str, spec: str, item: str, basis: str) -> str:
    return "- 넘김 확인 · %s · %s · %s" % (giver, handoff_key(giver, spec, item), basis)


# ── 명령줄 ───────────────────────────────────────────────────────────────────

def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="conductor_state.py", description="리더 기계 상태를 읽는다.")
    ap.add_argument("cmd", choices=("path", "show"))
    ap.add_argument("--roadmap", required=True)
    a = ap.parse_args(argv)
    try:
        path = machine_path(state_root(), a.roadmap)
        if a.cmd == "path":
            print(path)
            return 0
        data = load(path, a.roadmap)
    except MachineError as exc:
        print("[spec-distill] 기계 상태를 읽지 못했다 — %s" % exc)
        return 3
    print(json.dumps({"path": str(path), "holder": holder(path.parent), "data": data}, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
