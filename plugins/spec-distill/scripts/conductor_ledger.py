#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""conductor_ledger.py — 리더의 쓰기 · 자원 · 기록 절 · 감사 후보(R5 설계 §2 · §5).

기계 상태(`conductor_state.py` 형식) 쓰기는 세션 표지를 쥔 세션만 한다. 이어 가기에 필요한 기록은 에픽 설계문서의
절(`## 판정` · `## 구현 대조 — <계획>` · `## 지휘 기록`)에 쓰고, 커밋은 리더가 한다(이 스크립트는 커밋하지 않는다).
team 형식(머리말 `layout: team`) 로드맵의 과제 폴더 안 문서를 `--spec` 으로 받으면 `record` · `flush` 는 그 과제
INTENT.md 의 `## 결정 기록` 에 쓰고 `write-sections` 는 쓰지 않고 알린다 — 커밋은 리더가 한다.
team 형식이고 상태 브랜치를 쓸 수 있으면 대기 줄(`add --section "쌓인 기록"` · `drop` · `pending` · `flush`)은 상태 브랜치의
`pending.md` 를 다룬다(`leader_seat` — 함수 안에서 가져온다). 로컬에 브랜치가 없으면 쓰는 명령은 원격에서 한 번 받아 보고,
원격에도 없거나 받지 못하면 기계 상태에 쌓고 알린다.

명령줄(모두 `--root <레포>` 선택. `--session` 을 빼면 이 세션의 번호를 환경에서 읽고, 얻지 못하면 쓰지 않고 rc 3):
  roadmaps                                             끝나지 않은 로드맵 찾기(frontmatter `type: roadmap`)
  claim | takeover | release --roadmap R [--session S]    세션 표지
  add  --roadmap R [--session S] --section 절 --cells "칸 · 칸 …" [--tmp 절대경로]
                                                       「살아 있는 agent」 절이면 담당자의 워크트리를 찾아 worktree 칸 · `## 자원` ·
                                                       주인 기록에도 적는다. --tmp 는 그 담당자의 임시 폴더다(이 절에만). 줄을 적은 뒤의
                                                       실패는 표준 오류 한 줄이고 0 이다
  drop --roadmap R [--session S] --section 절 --where 칸=값 [--where 칸=값]
                                                       조건에 모두 맞는 줄을 지운다. 그 줄들이 여러 에픽의 것이면 아무것도 지우지 않고
                                                       보인 뒤 2 다 — `--where 에픽=<에픽>` 으로 좁힌다
  cleanup --roadmap R [--session S] --path 경로 [--unlock]   워크트리나 일회용 하나를 지우고 자원 줄을 뺀다. --unlock 은 워크트리에만 준다(일회용이면 2)
  cleanup --roadmap R [--session S] --epic E           그 에픽 몫 일회용을 지운다. 살아 있는 agent 의 임시 폴더는 남긴다
  cleanup --roadmap R [--session S] --agent 이름 [--abandon]
                                                       최종 보고를 받은 담당자의 워크트리 · 짝 임시 폴더 · 주인 기록 · 자원 줄 · agent
                                                       줄을 한 번에 거둔다. --abandon 은 멈춘 담당자를 이어 부르지 않을 때 준다 — 남김
                                                       표시 파일 하나만 넘어간다. 0 거둠 · 1 남김(까닭 줄 — 지운 것이 없다) ·
                                                       2 사용법 · 3 지우다 실패 · 5 표지 없음
  pr-refresh --roadmap R [--session S] [--epic E] [--reset]   PR 캐시를 head 이름의 PR 전부로 채운다(적은 번호는 따로 받는다)
  pr-record  --roadmap R [--session S] --epic E --pr <PR> [--drop]   대조한 에픽 PR 번호 줄과 PR 캐시 줄을 쓴다(--drop 은 지운다)
  (Task 5~7 이 자원 · 기록 절 · 감사 명령을 더한다)
  ask-head --human K --roadmap R --job J [--plan n]    사람 줄 질문 머리 한 줄(team 형식). 0 · 1 · 2 · 3
  record --human K --roadmap R --job J [--plan n] [--gate G]   리더 세션 기록의 질문 창 답에서만 사람 줄을 적는다.
                                                       0 적었다(또는 같은 줄이 있다) · 1 쓰지 않았다 · 2 사용법 · 3 확인 못 함
  human-check --roadmap R --job J                      그 과제의 사람 줄마다 대조 판정 · 있어야 하는데 없는 줄(team 형식). 아무것도 쓰지 않는다.
                                                       0 모두 지남(같은 관문의 뒤 줄이 지난 낡음 포함) · 1 그 밖 · 2 사용법 · 3 읽지 못함
  defer-answer --spec <설계문서 | 산출물> --giver E --item 항목 --to 버림|새 에픽 [--bundle 묶음] --date D --choice 고른글 [--roadmap R]
                                                       미룸 답 줄. 과제 폴더 밖 문서의 형식은 --roadmap 으로, 안 주면 문서
                                                       머리말의 roadmap: 으로 가른다. 둘 다 없으면 쓰지 않고 3
  handoff-confirm --spec <받는 쪽 설계문서 | INTENT.md> --giver E --giver-spec <준 쪽 설계문서> --item 항목 --basis 근거 [--roadmap R]
                                                       넘김 확인 줄. 두 문서가 모두 과제 폴더 밖이면 준 문서의 형식을 위와
                                                       같이 가른다
                                                       둘 다 0 적었다(또는 같은 줄이 있다) · 1 쓰지 않았다 · 2 사용법 · 3 읽지 못함 ·
                                                       형식을 모름.
                                                       새 형식이면 그 과제 INTENT.md 의 결정 기록에 적는다
  finish-check --roadmap R                             0 남은 넘김 없음 · 1 남은 넘김이 있다 · 3 읽지 못함
  resource-dir --roadmap R [--session S] --kind tmp|relay|report --name 이름 [--epic E] [--purpose 용도]
                                                       자원 폴더를 만들고 경로 한 줄을 낸다. tmp 는 부를 때마다 새 폴더이고 `## 자원` 에
                                                       스스로 적는다 — 적지 못해도 폴더는 만들고 0 (까닭은 표준 오류)
  suite-lock --roadmap R                               공유 스위트 잠금 경로 · 주인 · 잡은 시각
  progress   --roadmap R                               실행 원장마다 마지막 고친 시각 · 마지막 줄

종료 코드: 0 · 1(없음/아님) · 2 사용법 · 3 읽기 불가(gh 멈춤 — gh 없음 · origin · 인증 포함) · 4 받은 gh 출력이 기대와
다르다(pr-refresh: 다른 head · 모르는 값 / pr-record: head · 교차 레포 · base 대조 실패 · PR URL 의 레포가 origin 아님 —
아무것도 쓰지 않는다) · 5 다른 세션의 표지. 예상 밖 예외도 3 이다(1 로 새지 않는다). pr-handoffs · pr-refresh · pr-record 는
단계 계산이 세지 못한 블록(브랜치를 읽지 못함 — 「브랜치 없음」 과 다르다)에서 3 이다(pr-refresh 는 셀 수 있는 블록을 채운 뒤).
"""
from __future__ import annotations

import argparse
import collections
import contextlib
import datetime
import hashlib
import io
import json
import os
import re
import secrets
import shlex
import shutil
import stat
import subprocess
import sys
import tempfile
import time
import traceback
from pathlib import Path
from typing import Callable, Iterable, List, NamedTuple, Optional, Tuple

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import branch_tip  # noqa: E402
import conductor_state as cs  # noqa: E402
import gh_repo  # noqa: E402
import human_lines as HL  # noqa: E402
import ledger_lock  # noqa: E402
import owner_record  # noqa: E402
from reclaim import (AGENT_FOLDER, QG_WORK, Fail, Log, Scan, agent_lock_owner, dirty_lines, ignored_lines,  # noqa: E402
                     is_gone, is_nested_folder_line, left_reasons, may_unlock, pid_alive, remove, remove_left,
                     reported_reasons, resolved, uncollected_lines, unreachable_head_lines, worktrees)   # noqa: F401
import repo_defaults  # noqa: E402
import resume_notice  # noqa: E402
import session_record  # noqa: E402
import suite_lock  # noqa: E402
import team_files  # noqa: E402
import team_layout  # noqa: E402
import workspace  # noqa: E402
from roadmap_model import (ANSWER_PREFIX, APPROVAL_PREFIX, BLOCK_ID_RE, DEFAULT_REF, IMPL_PREFIX, RECEIVER_DROP,  # noqa: E402
                           RECEIVER_NEW, RECORD_HEADING, RULINGS_HEADING, FormatError, approval_date, blob_reader,
                           field_list, find_roadmaps, frontmatter, parse_roadmap, role_folder_entries,
                           role_folder_notes, section_lines, tree_entries)
from state_path import StateRootError, ensure_state_root, resolve_session_id, state_root  # noqa: E402

DONE = ("머지됨", "끝남")
GIT = shutil.which("git") or "git"
if os.path.isabs(GIT):  # 이 스크립트가 찾은 git 을 해결자의 git 호출도 쓰게 한다
    repo_defaults.git_bin_dir = os.path.dirname(GIT)


def session_or_fail(given: Optional[str]) -> str:
    """--session 을 비지 않은 글로 받았으면 그대로, 없거나 비면 이 세션의 번호. 얻지 못하면 기계 상태를 쓰기 전에 Fail(3)."""
    if given:
        return given
    with contextlib.redirect_stderr(io.StringIO()):   # 해결자의 줄은 내지 않는다 — 아래 Fail 이 할 일까지 알린다
        sid = resolve_session_id()
    if not sid:
        raise Fail(3, "세션 번호를 얻지 못했다 — --session 을 주거나 Claude Code 세션 안에서 부른다. 기계 상태를 쓰지 않았다")
    return sid


def git(cwd, *args, env=None):
    p = subprocess.run([GIT, *args], cwd=str(cwd), env=env, capture_output=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout.rstrip("\n"), p.stderr.strip()


def top(cwd=None) -> Path:
    at = cwd or os.getcwd()
    rc, out, err = git(at, "rev-parse", "--show-toplevel", env=dict(os.environ, LC_ALL="C"))
    if rc or not out:
        why = branch_tip.top_refusal(at, rc, err)
        raise Fail(3, "작업 트리를 확인하지 못했다 — %s" % why if why else "git 레포 안이 아니다")
    return Path(out)


def now() -> str:
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")


def mpath(root, roadmap: str) -> Path:
    try:
        return cs.machine_path(state_root(str(root)), roadmap)
    except cs.MachineError as exc:
        raise Fail(3, str(exc))


def mdir_for_write(root, roadmap: str) -> Path:
    """기계 상태 폴더 — 상태 루트를 먼저 보장한다(스스로 무시 · 추적 파일이면 멈춤). 폴더를 만드는 자리만 부른다."""
    path = mpath(root, roadmap)
    try:
        for line in ensure_state_root(state_root(str(root)), str(root)):
            print(line, file=sys.stderr)
    except StateRootError as exc:
        raise Fail(3, str(exc))
    return path.parent


def _load_at(path: Path, roadmap: str, skip: tuple) -> dict:
    try:
        return cs.load(path, roadmap, skip)
    except cs.OldPrRows as exc:
        raise Fail(3, str(exc))
    except cs.MachineError as exc:
        raise Fail(3, "기계 상태를 읽지 못했다 — 덮어쓰지 않는다: %s" % exc)


def load(root, roadmap: str, skip: tuple = ()) -> dict:
    return _load_at(mpath(root, roadmap), roadmap, skip)


def _need_holder_at(path: Path, session: str) -> None:
    owner = cs.holder(path.parent)
    if owner != session:
        raise Fail(5, "읽기 전용 — 표지를 쥔 세션: %s" % (owner or "없음(먼저 claim)"))


def need_holder(root, roadmap: str, session: str) -> None:
    _need_holder_at(mpath(root, roadmap), session)


class LedgerBusy(Fail):
    """남이 쥔 잠금을 기다리다 그만뒀다. why 는 까닭만이다 — 글(str)에는 다시 부르라는 말이 붙는데, 다시 부르면 안 되는 명령도 있다."""

    def __init__(self):
        self.why = ("다른 명령이 기계 상태를 쓰는 중이라 %g초를 기다리고 그만뒀다 — 이 쓰기는 기계 상태를 바꾸지 않았다"
                    % ledger_lock.WAIT_SECONDS)
        super().__init__(3, self.why + ". 다시 부른다")


def update(root, roadmap: str, session: str, change, skip: tuple = ()) -> dict:
    """표지를 쥔 세션만 쓴다. 깨진 기계 상태는 읽기에서 멈춘다(빈 상태로 덮어쓰지 않는다).

    표지 확인 · 읽기 · change · 쓰기는 기계 상태 폴더의 잠금(`ledger_lock`) 안이다 — 겹쳐 부른 명령이 서로의 줄을 지우지
    않는다. change 는 받은 값만 고친다 — 그 안에서 update 를 다시 부르거나 git · 네트워크를 부르지 않는다.
    `cs.save` 를 직접 부르는 자리(`conductor_branch.py` · `leader_seat.py`)는 같은 폴더를 `cs.locked` 로 잠근다 — 서로 막고, 겹쳐
    잡으면 자기를 기다린다."""
    path = mpath(root, roadmap)
    _need_holder_at(path, session)   # 쥐지 않은 쪽은 잠금을 기다리지 않는다
    try:
        with ledger_lock.held(path.parent):
            _need_holder_at(path, session)   # 기다리는 사이에 표지가 넘어갔을 수 있다
            old_settings = cs.has_old_repo_settings(path)   # 다시 쓰면 옛 절이 사라진다 — 조용히 버리지 않는다
            data = _load_at(path, roadmap, skip)
            change(data)
            try:
                cs.save(path, roadmap, data, session)
            except cs.MachineError as exc:
                raise Fail(3, "기계 상태를 쓰지 못했다: %s" % exc)
    except ledger_lock.Busy:
        raise LedgerBusy()
    if old_settings:
        print("[spec-distill] " + cs.OLD_REPO_SETTINGS_DROPPED)
    return data


def split_cells(section: str, text: str) -> dict:
    cols = cs.COLUMNS.get(section)
    if cols is None:
        raise Fail(2, "모르는 절: %r — 절은 %s" % (section, " · ".join(cs.COLUMNS)))
    cells = [c.strip() for c in text.split(cs.SEP, len(cols) - 1)]
    if len(cells) != len(cols) or not all(cells):
        raise Fail(2, "%s 절은 칸 %d개(%s)다 — 받은 것: %r" % (section, len(cols), " · ".join(cols), text))
    return dict(zip(cols, cells))


REVIEW_PACK_DIR = "review"
FILES_DIR = "files"                      # 기계 상태 자원 폴더 — <기계 상태 폴더>/files/<종류>/<이름>
FILE_KINDS = ("tmp", "relay", "report")  # agent 몫 임시 폴더 · 옮김 기록 · 하위 보고
TMP_DRAWS = 5                            # 새 임시 폴더 이름이 이미 있을 때 다시 뽑는 횟수까지
def disposable_kind(root, roadmap: str, path: Path, follow: bool = True):
    """리더가 직접 만든 일회용만 「merge」(스위트 대조 사본) · 「pack」(리뷰 묶음) · 「file」(자원 폴더의 바로 아래
    항목 — `resource-dir` 이 만든 것) — 그 밖은 None. follow=False 면 마지막 이름의 링크를 따라가지 않고 링크 자리로 판정한다."""
    mdir = mpath(root, roadmap).parent.resolve()
    rp = resolved(path) if follow else resolved(path.parent) / path.name
    if (rp.parent.parent == mdir / repo_defaults.MERGE_CHECK_DIR and rp.parent.name.startswith("run-")
            and rp.name in ("base", "merged")):
        return "merge"
    if rp.parent == mdir / REVIEW_PACK_DIR:
        return "pack"
    if rp.parent.parent == mdir / FILES_DIR and rp.parent.name in FILE_KINDS:
        return "file"
    return None


def _suite_lock_hold(root, roadmap: str) -> str:
    """공유 스위트 잠금이 바쁘면 대조 사본을 지우지 않는 까닭, 아니면 빈 글 — 판정은 `suite_lock.state` 하나."""
    lock = suite_lock.lock_path(mpath(root, roadmap).parent)
    s = suite_lock.state(lock)
    if not s["busy"]:
        return ""
    if s["unsure"]:
        return "공유 스위트 잠금이 잡혀 있는데 도는 스위트가 있는지 모른다(주인 %s · %s) — 잠금 %s" % (s["owner"], s["why"], lock)
    return "공유 스위트 잠금을 누가 쥐고 있다(주인 %s) — 스위트가 끝난 뒤 지운다" % (s["owner"] or "기록 전")


def require_user_worktree(root, path: Path) -> None:
    """일회용이 아닌 경로는 등록된 worktree 이고 메인 체크아웃이 아니어야 한다."""
    if path.is_symlink():
        raise Fail(2, "worktree 가 아니다(심볼릭 링크): %s" % path)
    items = worktrees(root)
    rp = path.resolve()
    if str(rp) not in {w["path"] for w in items[1:]}:
        raise Fail(2, "worktree 가 아니다(또는 메인 체크아웃이다): %s" % path)
    here = Path(os.getcwd()).resolve()
    if rp == Path(root).resolve() or rp == here or rp in here.parents:
        raise Fail(2, "지금 작업 중인 자리다 — 지우지 않는다: %s" % path)


def _heads(lines: list) -> list:
    """(줄 번호, 머리) — 펜스 밖 `## ` 머리."""
    out, fence = [], False
    for i, line in enumerate(lines):
        if line.lstrip().startswith("```"):
            fence = not fence
        elif not fence and line.startswith("## "):
            out.append((i, line.rstrip()))
    return out


def _section_end(lines: list, start: int) -> int:
    nxt = [i for i, _h in _heads(lines) if i > start]
    end = nxt[0] if nxt else len(lines)
    while end > start + 1 and not lines[end - 1].strip():
        end -= 1
    return end


def _finish(lines: list) -> str:
    return "\n".join(lines).rstrip("\n") + "\n"


def _one_line(value: str, what: str) -> None:
    """줄 나눔 글자(\\n · \\r · U+2028 …)가 든 값은 쓰지 않는다 — 쓴 문서가 달리 읽힌다."""
    if len(value.splitlines()) > 1 or (value and value.splitlines() != [value]):
        raise Fail(2, "%s 에 줄 나눔 글자가 들어 있다" % what)


def _bullet(line: str) -> str:
    return line if line.startswith("- ") else "- " + line


def _refuse_answer(line: str, queued=None) -> None:
    """미룸 답 줄이면 Fail(2) — 표와 맞춰 보고 쓰는 defer-answer 만 적는다. 쌓인 기록의 줄이면 queued 에 flush 의 인자를 준다 —
    글에 그 줄을 빼는 명령을 더한다."""
    if _bullet(line).startswith(ANSWER_PREFIX):
        raise Fail(2, "미룸 답 줄은 defer-answer 로만 적는다 — 쓰지 않았다" + (
            "" if queued is None else ". 쌓인 기록에서 그 줄을 이 명령으로 빼고 defer-answer 로 적는다: "
            + _drop_command(queued, PENDING, "글=" + line, "에픽=" + queued.epic)))


def _drop_command(a, section: str, *where: str) -> str:
    """section 절에서 where(`칸=값` — 둘까지)에 모두 맞는 줄을 빼는 명령 — a(부른 명령의 인자)의 로드맵 · 세션 그대로."""
    words = ["--root", a.root] if a.root else []
    words += ["drop", "--roadmap", a.roadmap, "--session", a.session, "--section", section]
    for cell in where:
        words += ["--where", cell]
    return " ".join(["conductor_ledger.py"] + [_shell_word(w) for w in words])


def _shell_word(word: str) -> str:
    """셸 낱말 하나. visible 이 바꿔 보이는 글자가 있으면 그 글자를 바이트로 적은 `$'…'` 꼴이다 — 화면의 글을 그대로 돌려도 같은 값이 된다.
    작은따옴표 · 역슬래시도 바이트로 적는다 — 대화형 bash 3.2 의 `!` 확장은 `\\'` 를 따옴표의 끝으로 보고 그 뒤를 펼친다."""
    CB, _LS = _seat()
    if CB.visible(word) == word:
        return shlex.quote(word)
    return "$'%s'" % "".join(c if CB.visible(c) == c and c not in "\\'"
                             else "".join("\\%03o" % b for b in c.encode("utf-8")) for c in word)


def insert_record(text: str, line: str) -> str:
    _one_line(line, "기록 한 줄")
    line = _bullet(line)
    try:
        section_lines(text, RECORD_HEADING)
    except FormatError as exc:
        raise Fail(3, "지휘 기록 절을 읽지 못했다: %s" % exc)
    lines = text.rstrip("\n").split("\n")
    at = [i for i, h in _heads(lines) if h == RECORD_HEADING]
    if not at:
        out = _finish(lines + ["", RECORD_HEADING, "", line])
    else:
        end = _section_end(lines, at[0])
        if end == at[0] + 1:
            out = _finish(lines[:end] + ["", line] + lines[end:])
        else:
            out = _finish(lines[:end] + [line] + lines[end:])
    try:
        approval_date(out)
    except FormatError as exc:
        raise Fail(2, "이 줄을 더하면 승인 줄을 읽을 수 없게 된다: %s" % exc)
    return out


def approval_line(date: str, choice: str) -> str:
    return "%s%s · 「%s」" % (APPROVAL_PREFIX, date, choice)


def _date_shape(value: str) -> bool:
    """YYYY-MM-DD 꼴 — 글자 검사 + 실제 달력 날짜."""
    if len(value) != 10 or value[4] != "-" or value[7] != "-":
        return False
    if not (value[:4] + value[5:7] + value[8:]).isdigit() or not value.isascii():
        return False
    try:
        datetime.date(int(value[:4]), int(value[5:7]), int(value[8:]))
    except ValueError:
        return False
    return True


def insert_sections(text: str, plan_rel: str, rulings: list, impl_line: str, counts: str) -> str:
    for what, val in [("계획 경로", plan_rel), ("구현 대조 줄", impl_line), ("보고 줄", counts)] + \
            [("판정 줄", r) for r in rulings]:
        _one_line(val, what)
    lines = text.rstrip("\n").split("\n")
    heads = _heads(lines)
    if any(h == IMPL_PREFIX + plan_rel for _i, h in heads):
        raise Fail(2, "이미 있다 — %s%s" % (IMPL_PREFIX, plan_rel))
    try:
        section_lines(text, RULINGS_HEADING)
    except FormatError as exc:
        raise Fail(3, "판정 절을 읽지 못했다: %s" % exc)
    block = ["### " + plan_rel, ""] + [r if r.startswith("- ") else "- " + r for r in rulings]
    at = [i for i, h in heads if h == RULINGS_HEADING]
    if at:
        end = _section_end(lines, at[0])
        body = lines[at[0] + 1:end]
        if any(l.rstrip() == "### " + plan_rel for l in body):
            raise Fail(2, "이미 있다 — ### %s (판정 절 안)" % plan_rel)
        first_sub = next((k for k, l in enumerate(body) if l.startswith("### ")), len(body))
        if any(l.startswith("- ") for l in body[:first_sub]):
            raise Fail(3, "앞 계획의 판정 줄이 하위 머리 없이 있다 — 먼저 `### <앞 계획 경로>` 아래로 옮긴다")
        lines = lines[:end] + [""] + block + lines[end:]
    else:
        lines = lines + ["", RULINGS_HEADING, ""] + block
    lines += ["", IMPL_PREFIX + plan_rel, "", "- 구현 대조: " + impl_line, "- 보고: " + counts]
    return _finish(lines)


def harvest(report_text: str, ledger_texts: list) -> dict:
    """실행 중 원장에서 읽은 판정과 하위의 마지막 보고의 판정을 합친다 — 보고에만 · 원장에만 있는 수도 낸다."""
    def norm(l):
        body = l.strip()
        if body[:2] in ("- ", "* "):
            body = body[2:].strip()
        return "- " + body
    led = [norm(l) for t in ledger_texts for l in cs.ledger_rulings(t)]
    rep = [norm(l) for l in cs.ledger_rulings(report_text)]
    lines = list(dict.fromkeys(led + rep))
    return {"lines": lines, "report": len(rep), "ledger": len(led),
            "only_report": [l for l in rep if l not in led], "only_ledger": [l for l in led if l not in rep]}


def write_atomic(path: Path, text: str) -> None:
    """인코딩을 먼저 하고 임시 파일 + 교체 — 실패해도 원래 파일이 남는다."""
    try:
        data = text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise Fail(3, "글을 UTF-8 로 바꾸지 못해 쓰지 않았다: %s" % exc)
    fd, tmp = tempfile.mkstemp(prefix=".ledger.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "wb") as fh:
            fh.write(data)
        if path.exists():
            os.chmod(tmp, stat.S_IMODE(path.stat().st_mode))
        os.replace(tmp, str(path))
    except BaseException:
        try:
            os.unlink(tmp)
        except OSError:
            pass
        raise


def _read(path: Path, keep_newlines: bool = False) -> str:
    """keep_newlines 면 줄바꿈을 바꾸지 않는다 — 원장의 줄 안 `\\r` 이 개행이 되면 판정이 거기서 잘린다."""
    try:
        if keep_newlines:
            return path.read_bytes().decode("utf-8")
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise Fail(3, "읽지 못했다: %s (%s)" % (path, type(exc).__name__))


HANDOFF_HEADING = "## 통합 리뷰 인계"
AFTER_REVIEW = "리뷰 뒤 반영"
CARRY_HEADS = ("## 번호 대조", "## Acceptance Criteria", "## 미룸")
CARRY_PREFIX = 16


def handoff_section(body: str) -> list:
    out, inside = [], False
    for line in body.splitlines():
        if line.startswith("## "):
            inside = line.rstrip() == HANDOFF_HEADING
            continue
        if inside and line.strip():
            out.append(line.rstrip())
    return out


def after_review_lines(body: str) -> list:
    return [l.rstrip() for l in body.splitlines() if AFTER_REVIEW in l and l.lstrip().startswith("- ")]


def _plain(text: str) -> str:
    return " ".join(text.translate({ord("`"): None, ord("*"): None}).split())


def carried(item: str, receiver_text: str) -> bool:
    """받은 쪽 설계문서의 번호 대조 · AC · 미룸 절에 넘김 항목의 앞부분이 있는가 — 「줄어든 넘김 의심」 후보용."""
    key = _plain(item)[:CARRY_PREFIX]
    body, inside = [], False
    for line in receiver_text.splitlines():
        if line.startswith("## "):
            inside = line.rstrip() in CARRY_HEADS
            continue
        if inside:
            body.append(line)
    return bool(key) and key in _plain("\n".join(body))


def version_report(root, plugin_json: Path):
    """(rc, 한 줄). rc 1 = 설치본이 옛 판이거나 비교하지 못했다."""
    def cannot(why):
        return 1, "판을 비교하지 못했다 — %s" % why
    try:
        inst = json.loads(Path(plugin_json).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return cannot("설치본 plugin.json 을 읽지 못했다: %s" % plugin_json)
    if not isinstance(inst, dict) or not str(inst.get("name") or "").strip():
        return cannot("설치본 plugin.json 에 이름이 없다")
    name = str(inst["name"]).strip()
    iv = cs.version_triple(inst.get("version", ""))
    if iv is None:
        return cannot("설치본 판 %r 을 읽지 못했다" % inst.get("version"))
    rc, out, err = git(root, "-c", "core.quotePath=false", "ls-files", "--", "*plugin.json")
    if rc:
        return cannot("추적 파일 목록을 읽지 못했다: %s" % err)
    broken = []
    for rel in out.splitlines():
        try:
            src = json.loads((Path(root) / rel).read_text(encoding="utf-8"))
        except (OSError, ValueError):
            broken.append(rel)
            continue
        if not isinstance(src, dict):
            broken.append(rel)
            continue
        if str(src.get("name") or "").strip() != name:
            continue
        sv = cs.version_triple(src.get("version", ""))
        if sv is None:
            return cannot("레포 사본 판 %r 을 읽지 못했다" % src.get("version"))
        if sv > iv:
            extra = (" — 레포 사본의 기능(예: 묶음 대조 · 「여기서 계속」 · 기각 번호 보이기)이 없을 수 있다"
                     if name == "spec-distill" else "")
            return 1, ("설치된 %s %s 이 레포 사본 %s 보다 옛 판이다%s. 플러그인을 갱신하거나 레포 사본으로 지휘한다"
                       % (name, inst.get("version"), src.get("version"), extra))
        if iv > sv:
            return 0, "설치된 %s %s 이 레포 사본 %s 보다 새 판이다" % (name, inst.get("version"), src.get("version"))
        return 0, "설치본과 레포 사본의 판이 맞다(%s)" % inst.get("version")
    if broken:
        return cannot("추적 중인 plugin.json 을 읽지 못했다: %s" % " · ".join(broken[:3]))
    return 0, "레포에 같은 이름(%s)의 플러그인 소스가 없다" % name


def version_gap(root, plugin_json: Path):
    rc, msg = version_report(root, plugin_json)
    return msg if rc else None


def _status(root, roadmap: str) -> dict:
    p = subprocess.run([sys.executable, str(HERE / "roadmap_status.py"), "--json", roadmap], cwd=str(root),
                       capture_output=True, encoding="utf-8", errors="replace")
    try:
        rep = json.loads(p.stdout)
    except ValueError:
        raise Fail(3, "상태 계산을 읽지 못했다(rc %d): %s" % (p.returncode, p.stderr.strip()[-200:]))
    if not isinstance(rep, dict):
        raise Fail(3, "상태 계산 출력의 모양이 다르다")
    if rep.get("exit") in (3, 4) and not any(x.get("stage") for x in rep.get("blocks") or []):
        why = list(rep.get("unknown_reasons") or []) + list(rep.get("format_errors") or [])
        if not why and rep.get("not_on_default"):
            why = ["로드맵이 기본 브랜치에 없다(읽은 곳: %s)" % rep.get("source")]
        raise Fail(3, "상태를 셀 수 없다 — %s" % (" · ".join(str(w) for w in why) or "이유 없음(rc %s)" % rep.get("exit")))
    return rep


def _block(report: dict, epic: str) -> dict:
    b = next((x for x in report.get("blocks") or [] if x.get("id") == epic), None)
    if b is None:
        raise Fail(2, "에픽 %s 가 로드맵에 없다" % epic)
    return b


UNCOUNTED_STAGE = "알 수 없음"
UNCOUNTED = "%s 의 단계를 세지 못해 브랜치를 읽지 못했다 — %s"


def uncounted_reason(b: dict) -> Optional[str]:
    """단계 계산이 세지 못한 블록(단계 「알 수 없음」 · 브랜치 칸에 이름이 적힘 · 브랜치 목록 빔)이면 멈춤 글, 아니면 None(Q18).
    「브랜치 없음」 과 「브랜치를 읽지 못함」 은 다른 사실이다 — pr-handoffs · pr-refresh · pr-record 가 이 판정 하나를 쓴다.
    칸이 「없음」 이면 이름을 적지 않은 것이라 「브랜치 없음」 이 사실이다(field_list 가 빈 목록으로 읽는다)."""
    if b.get("stage") != UNCOUNTED_STAGE or not field_list(str(b.get("branch") or "")) or _branches_of(b):
        return None
    return UNCOUNTED % (b.get("id"), b.get("reason") or "사유 없음")


def _counted_block(report: dict, epic: str) -> dict:
    """고른 블록. 단계 계산이 그 블록을 세지 못했으면 gh 를 부르기 전에 Fail(3)."""
    b = _block(report, epic)
    why = uncounted_reason(b)
    if why:
        raise Fail(3, why)
    return b


def _ref(b: dict) -> str:
    return b.get("tip") or DEFAULT_REF


def _doc(root, b: dict, path: str):
    """문서 글. 읽지 못하면 None — 빈 글과 다른 사실이다."""
    rc, text, _e = git(root, "show", "%s:%s" % (_ref(b), path))
    return text if rc == 0 else None


def _team_doc(root, b: dict, path: str) -> tuple:
    """새 형식의 (문서 글, 읽지 못한 까닭) — 읽지 못하면 글이 None 이고, 까닭은 링크라서 읽지 않았을 때만 안다."""
    import roadmap_status
    rs = roadmap_status.Git(str(root)).without_links()
    text = rs.blob(_ref(b), path)
    return text, rs.why(_ref(b), path) if text is None else ""


HANDOFF_STOP = "PR 인계를 읽지 못했다 — %s"


def _gh() -> str:
    """gh 실행 파일. 없으면 Fail(3) — 멈춤 문장은 gh_repo 가 낸다."""
    try:
        return gh_repo.gh_exe()
    except gh_repo.GhStop as exc:
        raise Fail(3, HANDOFF_STOP % exc)


PR_LIMIT = 20


def _epic_rows(root, roadmap: str) -> list:
    """기계 상태의 `## 에픽 PR` 줄 — 옛 판의 PR 캐시 줄에 걸리지 않게 `## PR` 은 읽지 않는다."""
    return load(root, roadmap, skip=("PR",))[cs.EPIC_PR]


def _prs(root, b: dict, epic_rows: list):
    """[(브랜치, [PR…], 한도에 닿았는가)]. 브랜치가 없으면 []. PR 본문(인계 절)이 필요해 gh_repo.gh_json 으로 묻는다.
    번호를 적은 브랜치는 그 번호의 PR 하나만 번호로 묻는다 — 이름으로 먼저 잡히는 다른 PR 을 읽지 않는다."""
    _gh()
    out = []
    for br in _branches_of(b):
        number = cs.recorded_number(epic_rows, b.get("id"), br)
        try:
            if number is not None:
                it = gh_repo.gh_json(str(root), ["pr", "view", number.lstrip("#"), "--json", "number,state,body"])
                if not isinstance(it, dict):
                    raise Fail(3, HANDOFF_STOP % ("gh pr view 출력 모양이 다르다(PR %s) — gh 판을 확인한다" % number))
                out.append((br, [it], False))
                continue
            items = gh_repo.gh_json(str(root), ["pr", "list", "--state", "all", "--head", br, "--json", "number,state,body",
                                                "--limit", str(PR_LIMIT)])
        except gh_repo.GhStop as exc:
            raise Fail(3, HANDOFF_STOP % exc)
        if not isinstance(items, list):
            raise Fail(3, HANDOFF_STOP % ("gh pr list 출력 모양이 다르다(브랜치 %s) — gh 판을 확인한다" % br))
        items = [it for it in items if isinstance(it, dict)]
        out.append((br, items, len(items) >= PR_LIMIT))
    return out


NAME_CHARS = set("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789._-")


def _default_sha(root) -> str:
    """기본 브랜치 커밋. 못 찾으면 고치는 법(origin 없음 · origin/HEAD 없음)을 담아 멈춘다."""
    try:
        sha, _short, why = repo_defaults.default_branch(str(root))
    except repo_defaults.SettingsError as exc:
        raise Fail(3, str(exc))
    if why:
        raise Fail(3, why)
    return sha


def _roadmap_blocks(root, roadmap: str) -> list:
    _default_sha(root)
    rc, text, err = git(root, "show", "%s:%s" % (DEFAULT_REF, roadmap))
    if rc:
        raise Fail(3, "기본 브랜치에서 로드맵을 읽지 못했다: %s" % roadmap)
    meta, blocks, _r, _k, errors = parse_roadmap(text)
    _known_layout(meta, roadmap)
    if errors:
        raise Fail(3, "로드맵 형식이 깨졌다: %s" % errors[0])
    return blocks


def _with_copy_branches(root, roadmap: str, blocks: list, warns: list) -> list:
    """블록 `브랜치:` 에 기본 브랜치에 아직 들어가지 않은 브랜치의 로드맵 사본이 더한 이름을 잇는다 — 상태 계산과 같은 규칙
    (`roadmap_status.extra_branches`: 사본 블록이 기본 브랜치 블록의 브랜치를 모두 품을 때만). 계획 2 · 3 의 브랜치는 자기
    사본에서만 블록에 자신을 더해서, 기본 브랜치 블록만 읽으면 열린 에픽 브랜치를 빠뜨린다."""
    import roadmap_status as rs
    main = _default_sha(root)
    g = rs.Git(str(root))
    if os.path.isabs(GIT):  # 이 스크립트가 찾은 git 을 상태 계산의 git 호출도 쓰게 한다
        g.env["PATH"] = os.path.dirname(GIT) + os.pathsep + g.env.get("PATH", "")
    try:
        extra, broken = rs.extra_branches(g, main, roadmap, blocks)
    except RuntimeError as exc:
        warns.append("로드맵 사본을 읽지 못했다 — 사본이 더한 브랜치를 빠뜨렸을 수 있다(%s)" % exc)
        return blocks
    for f in g.failures:
        warns.append("로드맵 사본을 다 읽지 못했다 — 사본이 더한 브랜치를 빠뜨렸을 수 있다(%s)" % f)
    if broken:
        warns.append("기본 브랜치에 아직 들어가지 않은 브랜치의 로드맵 사본 %d개는 형식이 깨져 읽은 블록만 셌다" % broken)
    for b in blocks:
        if uncounted_reason(b):   # 세지 못한 블록에 사본의 브랜치를 더하면 「세지 못함」 이 가려진다
            continue
        more = [br for br in extra.get(b["id"], []) if br not in (b.get("branches") or [])]
        if more:
            b["branches"] = list(b.get("branches") or []) + more
            warns.append("%s: 블록 `브랜치:` 에 없는 %s 도 열린 브랜치로 셌다 — 기본 브랜치에 아직 들어가지 않은 브랜치의 "
                         "로드맵 사본이 이 블록에 더했다" % (b["id"], " · ".join(more)))
    return blocks


RESET_UNCOUNTED = "세지 못한 블록이 있어 PR 캐시를 비우지 않았다 — %s"
STATUS_3 = "상태 보고가 검사 불가(3)로 끝났다 — %s"


def status_notice(rep: dict) -> list:
    """상태 보고의 종료 코드가 3 이면 그 사유를 한 줄로(없으면 「이유 없음」). 아니면 []."""
    if rep.get("exit") != 3:
        return []
    why = [str(w) for w in list(rep.get("unknown_reasons") or []) + list(rep.get("format_errors") or [])]
    return [STATUS_3 % (" · ".join(why) or "이유 없음")]


def _print_status_notice(rep: dict) -> None:
    for n in status_notice(rep):
        print("[spec-distill] 알림: %s" % n)


def _status_with_copies(root, roadmap: str) -> dict:
    """상태 계산 + 로드맵 사본이 더한 브랜치. 사본 경고는 여기서 보인다 — pr-refresh · pr-record 가 같은 해석을 쓴다."""
    report = _status(root, roadmap)
    warns = []
    report["blocks"] = _with_copy_branches(root, roadmap, report.get("blocks") or [], warns)
    for w in warns:
        print("[spec-distill] " + w)
    _print_status_notice(report)
    return report


def _branches_of(b: dict) -> list:
    """블록의 브랜치 — `branches` 가 없으면 상태 계산의 `branch_states` 이름."""
    return list(b.get("branches") or [s["branch"] for s in b.get("branch_states") or []])


def _pack_diff(root, tip: str, warns: list, label: str) -> str:
    rc, d, err = git(root, "-c", "core.quotePath=false", "diff", "%s...%s" % (DEFAULT_REF, tip))
    if rc:
        warns.append("%s diff 를 만들지 못했다 — %s" % (label, err[-160:]))
        return "diff 를 만들지 못했다 — %s\n" % err[-160:]
    return d + "\n"


# ── 하위 명령 ────────────────────────────────────────────────────────────────

def _roadmaps_dir(root) -> str:
    """해결자가 기본 브랜치의 레포 설정으로 정한 로드맵 폴더. 설정이 깨졌으면 멈춘다 — 기본 폴더로 조용히 찾지 않는다."""
    try:
        result = repo_defaults.resolve(str(root))
    except repo_defaults.SettingsError as exc:
        raise Fail(3, str(exc))
    if result["errors"]:
        raise Fail(3, "레포 설정을 읽지 못해 로드맵 폴더를 정하지 못했다 — %s" % result["errors"][0])
    return result["values"]["roadmaps_dir"]


UNKNOWN_LAYOUT = "모르는 형식 — %s 머리말 %s: %s (아는 값: %s)"


def _known_layout(meta: dict, roadmap: str) -> Optional[str]:
    """로드맵 머리말의 형식(옛 형식이면 None). 모르는 값이면 Fail(3) — 옛 형식 규칙으로 읽지 않는다."""
    try:
        return team_layout.layout_of(meta)
    except team_layout.UnknownLayout as exc:
        raise Fail(3, UNKNOWN_LAYOUT % (roadmap, team_layout.LAYOUT_KEY, exc.value, " · ".join(team_layout.LAYOUTS)))


NO_TEAM_ROADMAP = "%s 는 team 과제 폴더 꼴의 경로인데 그 팀의 로드맵 %s 가 없다 — 설계문서 본문에 쓰지 않았다"


def team_intent(root, spec) -> Optional[Path]:
    """`spec` 경로가 `layout: team` 로드맵의 과제 폴더 안이면 그 과제 INTENT.md 의 경로, 아니면 None(Q17).
    과제 폴더 꼴이 아닌 경로는 해결자를 부르지 않는다(옛 형식의 기록은 전과 같다). 모르는 layout 값이면 Fail(3)."""
    rel = os.path.relpath(os.path.realpath(str(spec)), os.path.realpath(str(root))).replace(os.sep, "/")
    parts = rel.split("/")
    if parts[0] == ".." or team_layout.JOBS_DIR not in parts:
        return None
    hit = team_layout.job_of_path(_roadmaps_dir(root), rel)
    if hit is None:
        return None
    team, job, _rest = hit
    roadmap = Path(root) / team.roadmap
    if not roadmap.is_file():
        raise Fail(3, NO_TEAM_ROADMAP % (rel, team.roadmap))
    if _known_layout(frontmatter(_read(roadmap)), team.roadmap) != team_layout.LAYOUT_TEAM:
        return None
    return Path(root) / team.intent(job)


HUMAN_BY_ARGS = "사람 줄(%s)은 record --human 으로만 적는다 — 고른 글을 인자로 받지 않는다"


def _gate_on(root) -> bool:
    """레포 설정의 human_gate. 설정을 읽지 못하면 켜진 것으로 본다(J19 와 같다)."""
    return repo_defaults.human_gate_on(str(root))


def _append_decisions(root, intent: Path, lines: list, human_ok: bool = False, queued=None) -> tuple:
    """(새 글, 더한 줄 수) — 결정 기록에 줄들을 차례로 더한 글. 못 받는 줄이면 Fail(2), 결정 기록 칸을 못 읽으면 Fail(3)
    — 둘 다 아무것도 쓰지 않는다. 미룸 답 줄도 Fail(2) 다(_refuse_answer — queued 는 쌓인 기록을 옮기는 flush 의 인자).
    같은 줄이 이미 있으면 더하지 않는다(team_files.append_decision).
    사람 줄 종류가 하나라도 있고 human_gate 가 켜져 있으면 Fail(2) — 사람 줄은 record --human(human_ok)만 적는다(AC3)."""
    if not human_ok:
        kinds = []
        for line in lines:
            kind = HL.is_human(_bullet(line))
            if kind and kind not in kinds:
                kinds.append(kind)
        if kinds and _gate_on(root):
            raise Fail(2, HUMAN_BY_ARGS % " · ".join(kinds))
    for line in lines:
        _refuse_answer(line, queued)
    text = _read(intent)
    added = 0
    for line in lines:
        why = team_files.decision_problem(_bullet(line))
        if why:
            raise Fail(2, "결정 기록에 쓸 수 없는 줄이라 쓰지 않았다 — %s" % why)
        try:
            new = team_files.append_decision(text, line)
        except FormatError as exc:
            raise Fail(3, "결정 기록 칸을 읽지 못했다(%s): %s" % (intent, exc))
        added += new != text
        text = new
    return text, added


PENDING = "쌓인 기록"
FLUSHED = "지휘 기록"
FLUSH_WROTE = "INTENT.md 에 %d줄을 적었다"


def _seat():
    """(conductor_branch, leader_seat) — 함수 안에서 가져온다. 현황 화면(conductor_status)이 이 원장을 가져오지만
    리더 자리는 끌어오지 않게."""
    import conductor_branch as CB
    import leader_seat as LS
    return CB, LS


def _ls(fn, *args):
    """leader_seat 부름 — 그 BranchError 는 같은 종료 코드의 Fail 로 바꾼다(I7). 0 은 쓸 수 없어 알리고 넘어간 것이라
    main 이 알림 줄로 내고 0 으로 끝난다(실패가 아니다)."""
    CB, _LS = _seat()
    try:
        return fn(*args)
    except CB.BranchError as e:
        raise Fail(e.rc, e.args[0])   # 글이 든 `cause` 를 잃지 않게 그대로


NOTE_MARK = "[spec-distill] "


def _tell(notes) -> None:
    """쓰기 결과의 알림 — 지금 출력 뒤에 줄마다 `[spec-distill] <알림>`."""
    for line in notes:
        print(NOTE_MARK + line)


def _odd_told(root, roadmap: str) -> tuple:
    """상태 브랜치의 대기 줄에 꼴이 틀려 읽지 못한 줄이 있으면 그 수를 알리는 줄 — 없으면 빈 튜플."""
    LS = _seat()[1]
    odd = _ls(LS.pending_malformed, root, roadmap)
    return (LS.PENDING_ODD % odd,) if odd else ()


def _ask_seat(root, a):
    """`LS.pending_seat` 의 결과 — 무엇이든 쓰기 전에 부른다. 알림은 `a.seat_notes` 에도 둔다: 뒤 걸음이 실패하면 `main()` 이 거절 글 앞에 낸다."""
    seat = _ls(_seat()[1].pending_seat, root, a.roadmap, a.session)
    a.seat_notes = seat.notes if seat is not None else ()
    return seat


def _pending_seat(root, a) -> tuple:
    """(대기 줄을 지우고 옮길 때 상태 브랜치도 다루는가, 알릴 줄들) — 무엇이든 쓰기 전에 부른다. 원격에 있는 것을 아는데
    받아 오지 못했으면 Fail(3) — 한 자리만 고치면 다른 자리의 같은 줄이 남는다."""
    LS = _seat()[1]
    seat = _ask_seat(root, a)
    if seat is None:
        return False, ()
    if seat.state == "받지 못함":
        a.seat_notes = ()   # 거절 글이 싣는다
        raise Fail(3, " · ".join(seat.notes) + LS.PENDING_UNTOUCHED)
    return seat.state == "받음", seat.notes + ((LS.PENDING_MACHINE_ONLY,) if seat.state == "모름" else ())


BRANCH_LINES = "상태 브랜치의 %d줄"
BRANCH_GONE = "로컬 상태 브랜치에서 %d줄을 지웠다"
BRANCH_UNSEEN = "상태 브랜치에서 %d줄을 지웠는지는 확인하지 못했다"
CALL_AGAIN = "막은 까닭이 풀리면 같은 명령을 다시 부른다(남은 줄만 다룬다)"


@contextlib.contextmanager
def _after_first_write(done: list, left: list, branch=None):
    """첫 쓰기 뒤의 걸음 — 실패하면 되돌리지 않고, 사유 뒤에 바꾼 자리(`done`)와 다 지우지 못한 자리(`left`)를 적어 그 종료 코드로 끝낸다.
    바꾼 것이 없으면 사유 그대로다. 상태 브랜치에서 지우는 걸음이면 `branch` 로 (지우려던 줄 수, 남은 줄 수를 다시 세는 함수 — 확실히
    셀 수 없으면 None)를 준다 — 줄을 지운 커밋을 올린 뒤에도 실패할 수 있어, 바꾼 것이 있는지를 세어 본 뒤에 정한다. None 이면
    다시 부르라고 하지 않는다 — 그 사이 남이 더한 같은 줄을 지울 수 있다.
    사유는 까닭만 쓴다(`_why`) — 다시 부를지는 여기서 정한다."""
    try:
        yield
    except Exception as exc:   # 디스크 · 권한의 OSError 도 — 반만 바뀐 것을 말하지 않고 지나가지 않는다
        want, still = (branch[0], branch[1]()) if branch is not None else (0, 0)
        if still is None:
            tail = BRANCH_UNSEEN % want
        else:
            if branch is not None:
                done, left = done + ([BRANCH_GONE % (want - still)] if want > still else []), [BRANCH_LINES % still] if still else []
            if not done:
                raise
            tail = "%s은 다 지우지 못했다 — %s" % (" · ".join(left), CALL_AGAIN) if left else "지울 줄은 남지 않았다"
        why = _why(exc) if isinstance(exc, (Fail, cs.MachineError)) else "쓰지 못했다(%s: %s)" % (type(exc).__name__, exc)
        raise Fail(getattr(exc, "rc", 3), "%s — %s" % (why, ". ".join(([" · ".join(done)] if done else []) + [tail]))) from exc


def _take_out(rows: list):
    """읽어서 옮긴 `rows` 만 대기 줄에서 하나씩 빼는 `update` 의 고침 — 읽은 뒤에 더해진 줄은 남는다."""
    def change(d):
        for r in rows:
            if r in d[PENDING]:
                d[PENDING].remove(r)
    return change


def _key(row: dict) -> tuple:
    return tuple(row[c] for c in cs.COLUMNS[PENDING])


def _default_roadmaps(root, main: str) -> tuple:
    """(로드맵 경로들, [(검사 불가 경로, 사유)], [알림]) — 기본 브랜치의 로드맵 폴더 목록과 blob 읽기로 find_roadmaps 를 부른다.
    알림은 역할 이름 폴더에 둔 로드맵(목록에서 빠진다)."""
    folder = _roadmaps_dir(root)
    p = subprocess.run([GIT, "ls-tree", "-r", "-z", main, "--", folder], cwd=str(root), capture_output=True)
    if p.returncode:
        raise Fail(3, "기본 브랜치의 로드맵 목록을 읽지 못했다: %s" % p.stderr.decode("utf-8", "replace").strip())
    entries = tree_entries(p.stdout, folder)

    def cat(sha):
        c = subprocess.run([GIT, "cat-file", "blob", sha], cwd=str(root), capture_output=True)
        return c.returncode, c.stdout
    roles = role_folder_entries(p.stdout, folder)
    notes = role_folder_notes(list(roles), blob_reader(roles, cat, set()), folder)
    return (*find_roadmaps(list(entries), blob_reader(entries, cat, set()), folder), notes)


def c_roadmaps(root, a) -> int:
    found_paths, unchecked, role_notes = _default_roadmaps(root, _default_sha(root))
    for n in role_notes:
        print("[spec-distill] 알림: %s" % n, file=sys.stderr)
    unchecked = dict(unchecked)
    found = 0

    def _one_line(why) -> str:   # 한 줄 한 로드맵 — 사유의 첫 줄만, 칸 구분자(탭)는 공백으로
        return (str(why).splitlines() or [""])[0].replace("\t", " ") or "사유 없음"
    for path in sorted(found_paths + list(unchecked)):
        if path in unchecked:   # 머리말을 못 읽은 후보 — 조용히 빼지 않고 사유와 함께 검사 불가로 센다
            print("%s\t검사 불가 — %s" % (path, _one_line(unchecked[path])))
            found += 1
            continue
        p = subprocess.run([sys.executable, str(HERE / "roadmap_status.py"), "--json", path], cwd=str(root),
                           capture_output=True, encoding="utf-8", errors="replace")
        unread = "상태 계산 출력을 읽지 못했다(rc %d)" % p.returncode
        try:
            rep_ = json.loads(p.stdout)
            blocks = rep_.get("blocks") or []
            staged = any(b.get("stage") for b in blocks)
            reasons = list(rep_.get("unknown_reasons") or []) + list(rep_.get("format_errors") or [])
            if rep_.get("exit") == 3 or (not staged and reasons):
                left = "검사 불가 — %s" % (_one_line(reasons[0]) if reasons else unread)
            else:
                left = str(sum(1 for b in blocks if b.get("stage") not in DONE))
        except ValueError:
            left = "검사 불가 — %s" % unread
        if left != "0":
            print("%s\t%s" % (path, left))
            found += 1
    if not found:
        print("끝나지 않은 로드맵이 없다")
        return 2
    return 0


def _note_holder(root, a, when) -> None:
    update(root, a.roadmap, a.session, lambda d: cs.note_holder(d, a.session, when))


def _now_stamp() -> str:
    return datetime.datetime.now().astimezone().strftime("%Y-%m-%d %H:%M %z")


def c_claim(root, a) -> int:
    a.session = session_or_fail(a.session)
    mdir = mdir_for_write(root, a.roadmap)
    got = cs.acquire(mdir, a.session)
    if got in ("acquired", "held"):
        if got == "acquired":
            _note_holder(root, a, _now_stamp())
        elif not any(r["세션"] == a.session for r in load(root, a.roadmap).get(cs.HOLDERS, [])):
            _note_holder(root, a, cs.marker_stamp(mdir))   # 이력을 쌓기 전에 표지를 잡은 세션
        print(got)
        return 0
    print("다른 세션(%s)이 이 로드맵을 지휘하고 있다 — 이 세션은 읽기 전용으로 보인다. 넘겨받을지는 사용자가 정한다(takeover)" % got)
    return 5


def c_takeover(root, a) -> int:
    a.session = session_or_fail(a.session)
    prev = cs.takeover(mdir_for_write(root, a.roadmap), a.session)
    _note_holder(root, a, _now_stamp())
    print("표지를 넘겨받았다 — 이전 주인: %s" % (prev or "없음"))
    return 0


def c_release(root, a) -> int:
    a.session = session_or_fail(a.session)
    print("표지를 풀었다" if cs.release(mpath(root, a.roadmap).parent, a.session) else "이 세션의 표지가 아니다 — 그대로 둔다")
    return 0


RESOURCES = "자원"


def add_resource(root, roadmap: str, session: str, cells: str) -> None:
    """`## 자원` 에 한 줄을 더한다 — 칸은 `종류 · 경로 · 에픽 · 용도 · 만든 때`. 표지를 쥔 세션만 쓴다."""
    row = split_cells(RESOURCES, cells)
    update(root, roadmap, session, lambda d: d[RESOURCES].append(row))


AGENTS = "살아 있는 agent"


def _numbered_spot(scan, name: str) -> Optional[str]:
    """이름이 하니스의 agent 번호일 때 그 워크트리가 있을 자리 — 메인 체크아웃의 `agent-<번호>`. 다른 폴더를 가리키는 이름이면 None."""
    folder = name if name.startswith("agent-") else "agent-" + name
    return None if "/" in folder else os.path.join(scan.main, repo_defaults.WORKTREE_HOME, folder)


def _spots(scan, name: str, cells: list) -> List[str]:
    """담당자의 워크트리가 있을 만한 자리 — 번호의 자리, worktree 칸들의 절대경로. 겹친 것은 뺀다."""
    numbered = _numbered_spot(scan, name)
    return list(dict.fromkeys(([numbered] if numbered else []) + [c for c in cells if os.path.isabs(c)]))


def agent_worktree(root, name: str, cell: str) -> Optional[Path]:
    """담당자가 일하는 등록된 워크트리 — git 이 등록한 표기 그대로다. 없으면 None, 확인하지 못하면 예외.

    이름이 하니스의 agent 번호면 메인 체크아웃의 `agent-<번호>` 를 먼저 보고, 없으면 worktree 칸의 절대경로를 본다. 메인 체크아웃 ·
    워크트리가 아닌 폴더 · 다른 서버의 자리(`<서버>:<경로>`)는 어느 쪽으로도 나오지 않는다."""
    return _agent_worktree(Scan(root), name, cell)


def _agent_worktree(scan, name: str, cell: str) -> Optional[Path]:
    numbered = _numbered_spot(scan, name)
    spots = [] if numbered is None or os.path.islink(numbered) else [numbered]   # 링크는 번호가 아니다
    for spot in spots + ([cell] if os.path.isabs(cell) else []):
        w = owner_record.registered(scan, spot)
        if w is not None:
            return Path(w["listed"])
    return None


def record_worktree(root, roadmap: str, session: str, row: dict, path: Path, tmp: Optional[str],
                    pid: Optional[str] = None) -> None:
    """담당자 줄 row 의 워크트리 path(`agent_worktree` 가 낸 것)를 worktree 칸 · 자원 줄 · 주인 기록에 적는다. pid 는
    `owner_record.assign` 과 같다. 어떤 실패도 표준 오류 한 줄이고, 장부에 적지 못해도 주인 기록은 적는다.

    폴더를 남기는 일이 쓴 임시 폴더는 그 자원 줄의 용도에 그 일을 앞에 붙여 둔다 — 주인 기록은 마지막 일만 안다."""
    where, used, noted, seen = str(path), [], False, {}

    def change(data):
        used[:] = [r["용도"] for r in _tmp_rows(data, tmp) if _names_a_keeper(r["용도"])] if tmp else []
        seen.update({section: [dict(r) for r in data[section]] for section in (RESOURCES, AGENTS)})
        for r in data[AGENTS]:
            if r == row:
                r["worktree"] = where
        if not any(owner_record.same_folder(r["경로"], where) for r in data[RESOURCES]):
            data[RESOURCES].append({"종류": "worktree", "경로": where, "에픽": row["에픽"], "용도": row["일"], "만든 때": now()})
    try:
        with contextlib.redirect_stdout(sys.stderr):
            update(root, roadmap, session, change)
        noted = True
    except Exception as exc:
        print("[spec-distill] 담당자의 워크트리를 장부에 적지 못했다 — %s: %s" % (_why(exc), where), file=sys.stderr)

    def unmark(spot, owner):   # 장부를 읽지 못했으면 표시인지 확실하지 않다
        return _unmarked(seen, [r for r in seen[AGENTS] if _same_worker(r["이름"], row["이름"])], spot, owner) if noted else owner
    kept = owner_record.assign(
        root, path, roadmap, row["에픽"], row["일"], pid, tmp, row["이름"], next(iter(used), None), unmark)
    if noted:
        _note_tmp_use(root, roadmap, session, kept)


def _tmp_rows(data: dict, folder: str) -> list:
    """임시 폴더 folder 의 자원 줄들."""
    return [r for r in data[RESOURCES] if r["종류"] == "tmp" and owner_record.same_spot(r["경로"], folder)]


def _note_tmp_use(root, roadmap: str, session: str, used: list) -> None:
    """(임시 폴더, 그것을 쓴 일)들 가운데 폴더를 남기는 일을 그 자원 줄의 용도 앞에 붙인다. 실패는 표준 오류 한 줄이다."""
    used = [(folder, work) for folder, work in used if _names_a_keeper(work)]

    def note(data):
        for folder, work in used:
            for r in _tmp_rows(data, folder):
                if not _names_a_keeper(r["용도"]):
                    r["용도"] = owner_record.with_text(work, r["용도"])
    if used:
        try:
            with contextlib.redirect_stdout(sys.stderr):
                update(root, roadmap, session, note)
        except Exception as exc:
            print("[spec-distill] 임시 폴더를 쓴 일을 자원 줄에 적지 못했다 — %s: %s"
                  % (_why(exc), ", ".join(folder for folder, _work in used)), file=sys.stderr)


def _names_a_keeper(use: Optional[str]) -> bool:
    """자원 줄의 용도가 임시 폴더를 남기는 일을 대나. 빈 용도는 아무것도 말하지 않는다."""
    return bool(owner_record.work_text(use)) and owner_record.keeps_tmp(use)


def _names_a_place(cell: str) -> bool:
    """worktree 칸이 스스로 자리를 대나 — 절대경로 · 상대경로 · `~…` · `<서버>:<경로>`. `agent 격리 worktree` 같은 글은 아니다."""
    return "/" in cell or cell.startswith("~") or re.match(r"[^\s:/]+:\S", cell) is not None


def _record_agent_seat(root, a, row: dict, replaced: list) -> None:
    """방금 적은 담당자 줄의 워크트리를 찾아 적는다. 등록은 이미 끝났다 — 어떤 실패도 그것을 되돌리거나 막지 않는다.

    이름과 칸으로 찾지 못했고 칸이 자리를 대지 않거나 앞 자리의 안을 대면, 그 줄이 바꾼 줄들(replaced)의 칸으로 찾는다 — 이어
    부른 담당자의 끝난 번호가 기록에 남지 않게 한다. 칸이 다른 자리를 대면 옮긴 것이라 떠난 자리에는 아무것도 적지 않는다."""
    lost = path = None
    try:
        path = agent_worktree(root, row["이름"], row["worktree"])
        if path is None:
            before = [r["worktree"] for r in reversed(replaced) if os.path.isabs(r["worktree"])]
            elsewhere = _names_a_place(row["worktree"])
            if elsewhere and before:   # 앞 자리의 안이면 떠난 것이 아니다 — 같은 칸으로 다시 등록한 것과 같다
                scan = Scan(root)
                before = [c for c in before if owner_record.lies_in(scan, row["worktree"], c)]
            path = next(filter(None, (agent_worktree(root, row["이름"], c) for c in before)), None)
            if path is not None and not elsewhere:
                print("[spec-distill] 받은 칸에 자리가 없어 같은 등록의 앞 줄에 적힌 워크트리로 적는다: %s" % path, file=sys.stderr)
            elif path is None and not elsewhere:   # 워크트리였다는 증거는 등록할 때 함께 적은 자원 줄이다
                known = {r["경로"] for r in load(root, a.roadmap)[RESOURCES] if r["종류"] == "worktree"} if before else ()
                lost = next((c for c in before if c in known), None)
        if path is not None:
            record_worktree(root, a.roadmap, a.session, row, path, a.tmp)
        elif lost is not None:
            print("[spec-distill] 담당자의 워크트리를 찾지 못해 주인 기록을 새로 고치지 않았다 — 앞서 적힌 자리: %s%s"
                  % (lost, " · 받은 임시 폴더도 적지 않았다: %s" % a.tmp if a.tmp else ""), file=sys.stderr)
        elif a.tmp:
            print("[spec-distill] 담당자의 워크트리를 찾지 못해 임시 폴더의 짝을 적지 않았다: %s" % a.tmp, file=sys.stderr)
    except Exception as exc:
        print("[spec-distill] 담당자의 워크트리를 적지 못했다 — %s" % _why(exc), file=sys.stderr)
    if path is None and a.tmp:   # 주인 기록에 짝으로 적지 못했어도 그가 쓴 폴더다
        _note_tmp_use(root, a.roadmap, a.session, [(a.tmp, row["일"])])


def c_add(root, a) -> int:
    if a.tmp is not None:
        if a.section != AGENTS:
            raise Fail(2, "--tmp 는 %s 절에만 준다" % AGENTS)
        if not os.path.isabs(a.tmp):
            raise Fail(2, "--tmp 는 절대경로다: %r" % a.tmp)
    a.session = session_or_fail(a.session)
    if a.section == RESOURCES:
        add_resource(root, a.roadmap, a.session, a.cells)
        print("적었다 — %s: %s" % (a.section, a.cells))
        return 0
    row = split_cells(a.section, a.cells)
    if a.section == "레포 설정":   # 검사받는 하위 agent 도 쓸 수 있는 파일이라 스위트 대조가 읽지 않는다
        raise Fail(2, "기계 상태에는 레포 설정을 적지 않는다 — 사용자가 답한 테스트 명령은 `merge_check.py run … "
                      "--test-command \"<명령>\"`(실패 이름 정규식은 `--test-failure-pattern`)으로 그 호출에만 넘기고, "
                      "레포 설정 파일(%s)에 올리자고 알린다" % repo_defaults.SETTINGS_FILE)
    if a.section in cs.RETIRED_SECTIONS:
        raise Fail(2, "%s 절은 옛 절이라 쓰지 않는다(읽을 때 버린다)" % a.section)
    if a.section == PENDING:   # 형식 · 자리와 상관없이 — 쌓이면 flush 가 그 에픽의 다른 줄까지 옮기지 못한다
        _refuse_answer(row["글"])
    told, replaced = (), []
    if a.section == PENDING:
        _CB, LS = _seat()
        seat = _ask_seat(root, a)
        if seat is not None and seat.state == "받음":   # M14 — 상태 브랜치 자리
            kind = HL.is_human(_bullet(row["글"]))
            if kind and _gate_on(root):   # M15 — 사람 줄은 record --human 으로만
                raise Fail(2, HUMAN_BY_ARGS % kind)
            res = _ls(LS.pending_add, root, a.roadmap, a.session, row)
            if res.commit is None:
                raise Fail(3, "대기 줄을 상태 브랜치에 쓰지 못했다 — %s" % (" · ".join(res.notes) or "바뀐 것 없음"))
            print("적었다 — %s: %s" % (a.section, a.cells))
            _tell(seat.notes + res.notes)
            return 0
        elif seat is not None:
            told = seat.notes + (LS.PENDING_NO_BRANCH if seat.state == "없음" else LS.PENDING_ON_MACHINE,)

    def change(d):
        if a.section == AGENTS:   # 같은 등록(이름 · 에픽 · 일)을 다시 부른 것이면 줄을 새것으로 바꾼다
            replaced[:] = [r for r in d[AGENTS] if all(r[c] == row[c] for c in ("이름", "에픽", "일"))]
            d[AGENTS] = [r for r in d[AGENTS] if r not in replaced]
        d[a.section].append(row)
    update(root, a.roadmap, a.session, change)
    print("적었다 — %s: %s" % (a.section, a.cells))
    _tell(told)
    if a.section == AGENTS:
        _record_agent_seat(root, a, row, replaced)
        _notice(lambda: resume_notice.sent_line(row, load(root, a.roadmap)[AGENTS]))
    return 0


def _to_stderr(text: str) -> None:
    """표준 오류로 낸다. 쓸 수 없으면 내지 않는다 — 안내나 자취를 내다 종료 코드를 바꾸지 않는다."""
    if sys.stderr is None:   # None 에 쓰면 `print` 가 표준 출력으로 낸다
        return
    try:
        print(text, file=sys.stderr, flush=True)
    except (OSError, ValueError):
        sys.stderr = open(os.devnull, "w", encoding="utf-8")   # 남은 글을 끝날 때 다시 쓰다 종료 코드가 120 이 되지 않게


def _notice(build: Callable[[], Optional[str]]) -> None:
    """끊기 좋은 자리의 안내 한 줄을 표준 오류로 낸다. 할 일은 이미 끝났다 — 안내를 짓지 못하면 까닭만 알리고, 표준 오류에 쓸 수
    없으면 내지 않는다."""
    try:
        line = build()
    except Exception as exc:  # noqa: BLE001
        line = "[spec-distill] 이을 지시서 안내를 짓지 못했다 — %s" % _why(exc)
    if line:
        _to_stderr(line)


def _need_one_epic(rows: list) -> None:
    """지우려는 줄들이 여러 에픽의 것이면 그 줄들을 실은 Fail(2). 에픽 칸이 없는 절은 지나간다."""
    epics = sorted({r["에픽"] for r in rows if "에픽" in r})
    if len(epics) > 1:
        shown = _seat()[0].visible   # 상태 브랜치의 줄은 남이 쓴 글일 수 있다
        raise Fail(2, "\n".join(
            ["고른 줄이 여러 에픽의 것이라 아무것도 지우지 않았다(%s) — `--where \"에픽=<에픽>\"` 을 함께 줘 한 에픽씩 지운다"
             "(--where 는 둘까지)" % shown(", ".join(epics))] + ["- " + shown(" · ".join(r.values())) for r in rows]))


def c_drop(root, a) -> int:
    a.session = session_or_fail(a.session)
    if len(a.where) > 2:
        raise Fail(2, "--where 는 둘까지 준다 — 받은 것 %d개" % len(a.where))
    wanted = []
    for cell in a.where:
        key, eq, value = cell.partition("=")
        if not eq:
            raise Fail(2, "--where 는 <칸>=<값> 모양이다: %r" % cell)
        if key not in cs.COLUMNS.get(a.section, ()):
            raise Fail(2, "%s 절에 %r 칸이 없다" % (a.section, key))
        wanted.append((key, value))

    def picked(r):
        return all(r[key] == value for key, value in wanted)
    gone, hit, odd, seen, rows, since = [], [], (), (), [], None
    if a.section == PENDING:
        LS = _seat()[1]
        on_branch, seen = _pending_seat(root, a)
        if on_branch:   # M14 — 두 자리를 함께(S8 — 남은 사람 줄을 지우는 길). 읽지 못하면 아무것도 지우지 않는다
            since = _ls(LS.pending_tip, root, a.roadmap)
            rows, _unconfirmed, _bad = _ls(LS.pending_rows, root, a.roadmap)
            hit = [r for r in rows if picked(r)]
            odd = _odd_told(root, a.roadmap)

    def change(d):
        mine = [r for r in d[a.section] if picked(r)]
        _need_one_epic(mine + hit)
        gone.extend(mine)
        d[a.section] = [r for r in d[a.section] if not picked(r)]
    update(root, a.roadmap, a.session, change)
    dropped, told = len(gone), ()
    if hit:
        with _after_first_write(["기계 상태에서 %d줄을 지웠다" % len(gone)] if gone else [], [],
                               (len(hit), lambda: LS.pending_left(root, a.roadmap, a.session, since, rows, hit))):
            res = _ls(LS.pending_drop, root, a.roadmap, a.session, hit)
        dropped += len(hit) if res.commit is not None else 0
        told = res.notes
    print("지웠다 %d줄 — %s: %s" % (dropped, a.section, " · ".join(a.where)))
    _tell(seen + told + odd)
    return 0 if dropped else 1


def c_resources(root, a) -> int:
    rows = load(root, a.roadmap)["자원"]
    for r in rows:
        print(" · ".join(r[c] for c in cs.COLUMNS["자원"]))
    if not rows:
        print("없음")
    return 0


def _plan_and_held(root, path: Path, unlock: bool):
    """path(사용자 worktree)와 그 아래 중첩 worktree 를 지울 계획(안쪽부터)과 남은 것 줄을 낸다 — 아무것도 지우지 않는다.
    cleanup 과 cleanup-check 가 같은 확인을 쓴다. unlock 은 대상 worktree 자신의 잠금과, 같은 주인 pid 의 중첩 agent 잠금에 듣는다."""
    rp = path.resolve()
    items = worktrees(root)[1:]
    nested = [w for w in items if rp in Path(w["path"]).parents and Path(w["path"]).is_dir()]
    nested.sort(key=lambda w: len(Path(w["path"]).parts), reverse=True)
    inner = {w["path"] for w in nested}
    plan = nested + [w for w in items if w["path"] == str(rp)]
    planned = frozenset(Path(w["path"]).resolve() for w in plan)
    held = []
    outer_lock = next((w["locked"] for w in plan if w["path"] == str(rp)), None)
    outer_owner = agent_lock_owner(outer_lock) if outer_lock is not None else None
    for w in plan:
        wp = Path(w["path"])
        require_user_worktree(root, wp)
        for l in dirty_lines(wp, planned):
            if is_nested_folder_line(wp, l, inner):
                continue                          # 중첩 worktree 폴더 자체 — 따로 살핀다
            held.append("%s: %s" % (wp, l) if wp != rp else l)
        if AGENT_FOLDER.fullmatch(wp.name):   # git 이 무시하는 것이라 위의 확인에 보이지 않을 수 있다
            held.extend("%s: %s" % (wp, l) if wp != rp else l for l in uncollected_lines(wp))
        same = wp == rp or (outer_owner is not None and w["locked"] is not None
                            and agent_lock_owner(w["locked"]) == outer_owner)   # 바깥과 같은 주인의 중첩 agent 잠금
        ok, why = may_unlock(w["locked"], pid_alive, unlock and same, own=same)
        if not ok:
            held.append("%s: %s" % (wp, why))
    return plan, held


def _note_outer_live_lock(root, path: Path) -> None:
    """바깥 worktree 가 살아 있는 주인의 agent 잠금을 쥐고 있으면 cleanup 에 --unlock 이 필요하다고 알린다(확인은 이 잠금을 보지 않았다)."""
    for w in worktrees(root)[1:]:
        if w["path"] == str(path.resolve()) and w["locked"] is not None:
            pid = agent_lock_owner(w["locked"])
            try:
                alive = pid is not None and pid_alive(pid)
            except Exception:
                alive = False
            if alive:
                print("이 worktree 의 잠금 주인(pid %d)인 프로세스가 있다 — cleanup 은 --unlock 이 있어야 지운다" % pid)


def _show_ignored(plan: list, outer: Path) -> bool:
    """지울 worktree 마다 git 이 무시하는 파일과 확인하지 못한 것을 보인다 — 지우기를 막지는 않는다. 보인 줄이 있으면 True."""
    shown = False
    for w in plan:
        for l in ignored_lines(Path(w["path"])):
            print(l if w["path"] == str(outer.resolve()) else "%s: %s" % (w["path"], l))
            shown = True
    return shown


def c_cleanup_check(root, a) -> int:
    path = Path(a.path)
    if not path.is_dir():
        print("worktree 가 아니다: %s" % path)
        return 2
    if a.roadmap and not path.is_symlink() and disposable_kind(root, a.roadmap, path):
        print("일회용(리더가 만든 사본 · 묶음 · 자원 폴더 항목) — 확인 없이 지운다: %s" % path)
        return 0
    try:
        require_user_worktree(root, path)
    except Fail as exc:
        print(exc)
        return exc.rc
    plan, held = _plan_and_held(root, path, True)
    for l in held:
        print(l)
    ignored = _show_ignored(plan, path)
    if not held:
        print(("지우기를 막는 것은 찾지 못했다. 위에 적은 것을 보고 지울지 정한다: %s" if ignored else "깨끗하다 — 지워도 된다: %s") % path)
        _note_outer_live_lock(root, path)
    return 1 if held else 0


def _remove_worktree(root, w: dict, done: list, force: bool = False) -> None:
    """worktree 하나를 지운다 — 잠겼으면 풀고 `git worktree remove`. 한 일은 done 에 (경로, 풀었나, 지웠나) 로 남긴다 — 예외로 끝나도 남긴다.
    force 는 리더가 직접 만든 스위트 대조 사본만 준다 — 사용자 · agent worktree 는 주지 않는다."""
    unlocked = removed = False
    if w["locked"] is not None:
        rc, _o, err = git(root, "worktree", "unlock", w["path"])
        if rc:
            raise Fail(3, "worktree 잠금을 풀지 못했다: %s" % err)
        unlocked = True
    try:
        name = owner_record.admin_name(w["path"])   # 지우기 전에 관리 이름을 잡아 둔다 — 지운 뒤 짐작하지 않게
        rc, _o, err = git(root, "worktree", "remove", *(["--force"] if force else []), w["path"])
        if rc:
            raise Fail(3, "worktree 를 지우지 못했다: %s" % err)
        removed = True
        owner_record.record("disown", w["path"], repo=root, name=name)
    finally:
        if unlocked or removed:
            done.append((w["path"], unlocked, removed))


def _remove_user_worktree(root, path: Path, unlock: bool, done: list) -> bool:
    """사용자 worktree 와 그 아래에 등록된 중첩 worktree 를 지운다. 먼저 모두 살핀 뒤 하나라도 남은 것이 있거나 잠금을
    풀 수 없으면 아무것도 지우지 않고 줄을 낸 채 False(→ 호출자가 rc 1). --unlock 은 대상 worktree 의 잠금과, 같은 주인의 중첩 agent 잠금에 듣는다."""
    if not path.is_dir():
        raise Fail(2, "폴더가 없다: %s" % path)
    require_user_worktree(root, path)
    plan, held = _plan_and_held(root, path, unlock)
    _show_ignored(plan, path)
    if held:
        for l in held:
            print(l)
        print("지우지 않았다 — 위 내용을 사용자에게 보이고 묻는다(--force 를 쓰지 않는다)")
        return False
    for w in plan:
        _remove_worktree(root, w, done)
    return True


def _report_done(root, a, done: list, outer: Path) -> None:
    """지우거나 푼 것을 알리고, 이미 지운 worktree 의 자원 줄을 뺀다."""
    for p, unlocked, removed in done:
        if unlocked:
            print(("잠금을 풀었다: %s" if removed else "잠금을 풀었지만 지우지 못했다 — 다시 잠그지 않았다: %s") % p)
        if removed and Path(p).resolve() != outer.resolve():
            print("중첩 worktree 를 지웠다: %s" % p)
    gone = {Path(p).resolve() for p, _u, removed in done if removed}
    if gone:
        _drop_resource_rows(root, a, gone)


def _cleanup_one(root, a, path: Path) -> Tuple[str, str]:
    """일회용 하나(대조 사본 · 리뷰 묶음 · 자원 폴더 항목)를 지운다 — (「지움」 · 「건너뜀」(스위트 잠금이 잡혀 있다) · 「못 지움」, 까닭).
    자원 줄은 건드리지 않는다 — 부르는 쪽이 「지움」 인 것만 뺀다. 이미 없는 경로는 지운 것으로 센다."""
    if path.is_symlink():
        return "못 지움", "심볼릭 링크는 지우지 않는다"
    was_there = path.exists()
    kind = disposable_kind(root, a.roadmap, path)
    if kind == "merge":
        hold = _suite_lock_hold(root, a.roadmap)
        if hold:
            return "건너뜀", hold
        if path.exists():
            try:
                _remove_worktree(root, {"path": str(path), "locked": None}, [], force=True)
            except Fail as exc:
                return "못 지움", "스위트 대조 사본을 지우지 못했다: %s" % exc
        run = path.resolve().parent   # 실행 폴더(run-<ts>) — 남은 사본이 없으면 임시 폴더 · 결과와 함께 지운다
        if run.is_dir() and not any((run / n).exists() for n in ("base", "merged")):
            try:
                shutil.rmtree(str(run))
            except OSError as exc:
                print("[spec-distill] 스위트 대조 실행 폴더를 지우지 못했다(%s) — 남은 것은 사용자가 정리한다: %s"
                      % (type(exc).__name__, run))
    elif kind == "pack":
        if path.exists():
            try:
                shutil.rmtree(str(path))
            except OSError as exc:
                return "못 지움", "리뷰 묶음을 지우지 못했다: %s" % exc
    elif kind == "file":
        if path.exists():
            try:
                if path.is_dir():
                    shutil.rmtree(str(path))
                else:
                    os.unlink(str(path))
            except OSError as exc:
                return "못 지움", "자원 폴더의 항목을 지우지 못했다: %s" % exc
    else:
        return "못 지움", "일회용이 아니다"
    if path.exists():
        return "못 지움", "지웠는데 아직 남아 있다 — 자원 줄을 그대로 둔다"
    return "지움", "" if was_there else "이미 없었다 — 자원 줄만 뺀다"


def _split_loops(rows: list) -> Tuple[list, List[str]]:
    """자원 줄들을 (경로를 풀 수 있는 줄들, 맴도는 링크라 건너뛴 줄마다 알릴 글)로 나눈다 — 그 줄 하나가 나머지를 막지 않는다."""
    kept, told = [], []
    for r in rows:
        try:
            resolved(r["경로"])
        except (OSError, RuntimeError):
            told.append("자원 줄의 경로를 풀지 못해 건너뛴다(맴도는 심볼릭 링크): %s" % r["경로"])
        else:
            kept.append(r)
    return kept, told


def _row_gone(row: dict, gone: set) -> bool:
    """자원 줄의 경로가 gone 에 있나. 풀지 못하는 경로(맴도는 링크)는 지운 폴더가 아니다."""
    try:
        return Path(row["경로"]).resolve() in gone
    except (OSError, RuntimeError):
        return False


def _drop_resource_rows(root, a, gone: set) -> None:
    """이제 없는 폴더들(gone — 링크를 푼 경로)의 자원 줄을 뺀다. 빼지 못했으면 폴더가 없다는 것과 남은 줄을 함께 알린다 —
    사용자 worktree 는 다시 부르면 「폴더가 없다」 로 거절되어, 남은 줄은 `drop` 으로만 뺄 수 있다."""
    try:
        update(root, a.roadmap, a.session,
               lambda d: d.__setitem__("자원", [r for r in d["자원"] if not _row_gone(r, gone)]))
    except Exception as exc:   # 폴더는 이미 없다 — 까닭이 무엇이든 남은 줄을 알린다
        try:
            left = [(r["경로"], r["에픽"]) for r in load(root, a.roadmap)["자원"] if _row_gone(r, gone)]
        except Exception as unread:
            raise Fail(exc.rc if isinstance(exc, Fail) else 3, "폴더는 이제 없지만 자원 줄을 빼지 못했다(%s) — 남은 줄은 확인하지 못했다(%s). 없는 폴더: %s"
                       % (_why(exc), _why(unread), ", ".join(sorted(map(str, gone)))))
        if left:
            raise Fail(exc.rc if isinstance(exc, Fail) else 3, "폴더는 이제 없지만 자원 줄을 빼지 못했다(%s) — 남은 줄은 아래 명령으로 하나씩 뺀다\n%s" % (
                _why(exc), "\n".join(_drop_command(a, RESOURCES, "경로=" + p, "에픽=" + e) for p, e in dict.fromkeys(left))))


def _named_by_live(root, rows: list) -> Callable[[Path], set]:
    """임시 폴더를 받아, 그 폴더나 그 안을 짝으로 가리키는 주인 기록을 가진 살아 있는 agent 들의 이름을 내는 함수. 워크트리가 먼저
    사라진 담당자의 기록도 보고, 기록이 오래됐는지는 보지 않는다 — 남기는 데만 쓴다. 확인하지 못하면 그 함수가 예외를 낸다."""
    try:
        if not rows:
            return lambda path: set()
        scan, found = Scan(root), []
        if scan.records is None:
            raise Fail(3, "주인 기록을 읽지 못했다")
        for r in rows:
            for spot in _spots(scan, r["이름"], [r["worktree"]]):
                w = _registered_at(scan, spot)
                tmp = scan.records.get(scan.name(w["path"]) if w else os.path.basename(spot), {}).get("tmp")
                if tmp and not os.path.isabs(tmp):
                    raise Fail(3, "%s 의 주인 기록에 적힌 임시 폴더가 절대경로가 아니다: %s" % (r["이름"], tmp))
                found += [(r["이름"], tmp)] if tmp else []
        return lambda path: {name for name, tmp in found if owner_record.lies_in(scan, tmp, str(path))}
    except Exception as exc:
        failed = exc

        def unread(path):
            raise failed
        return unread


def c_cleanup_epic(root, a) -> int:
    """그 에픽 몫 일회용을 한 번에 지운다. 대상은 줄마다 따로 정한다 — 막힌 대상이 다른 대상을 막지 않는다.

    그 에픽에 살아 있는 agent 줄이 하나라도 있으면 임시 폴더를 모두 둔다 — 담당자가 지금 어느 폴더를 쓰는지 장부와 주인 기록은 모른다.
    다른 에픽의 살아 있는 agent 는 그의 주인 기록이 대는 폴더만 막는다."""
    rows = load(root, a.roadmap)
    live = sorted({r["이름"] for r in rows[AGENTS] if r["에픽"] == a.epic})
    named = _named_by_live(root, rows[AGENTS])
    count = {"지움": 0, "건너뜀": 0, "못 지움": 0}
    gone: set = set()
    if not any(r["에픽"] == a.epic for r in rows["자원"]):
        print("`## 자원` 에 에픽 %s 의 줄이 없다 — 지울 것을 찾지 못했다(에픽 이름이 맞는지는 확인하지 못했다)" % a.epic)
    for r in rows["자원"]:
        if r["에픽"] != a.epic:
            continue
        path = Path(r["경로"])
        try:
            kind = disposable_kind(root, a.roadmap, path, follow=False)   # 링크는 가리키는 곳이 아니라 그 자리로 판정한다
            if not (kind in ("merge", "pack") or (kind == "file" and path.parent.resolve().name == "tmp")):
                continue
        except Exception as exc:   # 맴도는 링크 등 — 이 줄만 남기고 나머지를 이어 간다
            count["못 지움"] += 1
            print("못 지움 — 일회용인지 확인하지 못했다(%s): %s" % (_why(exc), path))
            continue
        owners, unread = [], ""
        if kind == "file":
            try:
                owners = live or sorted(named(path))
            except Exception as exc:
                unread = _why(exc)
        if unread:
            status, why = "건너뜀", "살아 있는 agent 의 것인지 확인하지 못했다(%s)" % unread
        elif owners:
            status, why = "건너뜀", "살아 있는 agent 절에 %s 줄이 있다(그 agent 가 지금 도는지는 확인하지 않았다)" % " · ".join(owners)
        else:
            try:
                status, why = _cleanup_one(root, a, path)
            except Exception as exc:   # 한 대상의 뜻밖의 오류가 다른 대상과 줄 정리를 막지 않는다
                _to_stderr(traceback.format_exc())
                status, why = "못 지움", "뜻밖의 오류(%s: %s)" % (type(exc).__name__, exc)
        count[status] += 1
        if status == "지움":
            gone.add(path.resolve())
            print("지움 — %s" % path if not why else "지움 — %s: %s" % (why, path))
        else:
            print("%s — %s: %s" % (status, why, path))
    try:
        if gone:
            _drop_resource_rows(root, a, gone)
    finally:
        print("정리 — 지움 %d · 건너뜀 %d · 못 지움 %d" % (count["지움"], count["건너뜀"], count["못 지움"]))
    if count["못 지움"] or count["건너뜀"]:
        return 3 if count["못 지움"] else 1
    _notice(lambda: resume_notice.merged_line(a.epic, rows[AGENTS]))
    return 0


KEEP_TMP_WORKS = owner_record.KEEP_TMP_WORKS   # 이 일의 임시 폴더는 남긴다 — 판정은 `owner_record.keeps_tmp`


class _Seat(NamedTuple):
    """담당자 하나의 것 — 디스크와 장부에서 찾은 것."""
    rows: list                 # 그의 agent 줄
    worktree: Optional[dict]   # 등록된 워크트리(`reclaim.worktrees` 의 한 줄)
    left: list                 # 워크트리가 이미 없는데 주인 기록이 남은 관리 이름
    with_tmp: bool             # 짝 임시 폴더도 지우나
    keepers: list              # 폴더를 남기라는 장부의 일들 — agent 줄의 일, 자원 줄의 용도의 차례
    spots: list                # 이것들이 없어지면 자원 줄을 뺄 경로


def _is_in(scan, path: str, folder: str) -> bool:
    """절대경로 path 가 folder 이거나 그 안인가. 폴더가 이미 없으면 견줄 신원이 없어 글자로 본다. 확인하지 못하면 예외."""
    if owner_record.lies_in(scan, path, folder):
        return True
    path, folder = os.path.realpath(path), os.path.realpath(folder)
    return path == folder or path.startswith(folder.rstrip("/") + "/")


def _registered_at(scan, spot: str) -> Optional[dict]:
    """spot 에 등록된 워크트리 — 폴더가 없고 등록만 남은 것도 든다(그것은 없어진 것이 아니다)."""
    return owner_record.registered(scan, spot) or next(
        (w for w in scan.items[1:] if is_gone(spot) and w["path"] == os.path.realpath(spot)), None)


def _same_worker(a: str, b: str) -> bool:
    """이름이 같은 담당자인가 — 하니스의 번호는 `<번호>` 로도 `agent-<번호>` 로도 적힌다."""
    a, b = (n[len("agent-"):] if n.startswith("agent-") else n for n in (a, b))
    return owner_record.same_text(a, b)


def _find_seat(scan, roadmap: str, name: str, data: dict) -> Tuple[_Seat, List[str]]:
    """담당자 name 의 것과, 장부와 디스크가 맞지 않아 아무것도 거두지 않을 까닭들."""
    rows = [r for r in data[AGENTS] if _same_worker(r["이름"], name)]
    cells = [r["worktree"] for r in rows]
    held = ["worktree 칸이 이 기계의 절대경로가 아니다: %s" % c for c in cells if _names_a_place(c) and not os.path.isabs(c)]
    numbered = _numbered_spot(scan, name)
    folder = os.path.basename(numbered or "")   # `be` 처럼 지어 준 이름도 번호의 꼴이다 — 그 워크트리나 기록이 있을 때만 번호로 본다
    by_number = AGENT_FOLDER.fullmatch(folder) is not None and (
        folder in (scan.records or {}) or not os.path.islink(numbered) and _registered_at(scan, numbered) is not None)
    if not by_number and len({r["에픽"] for r in rows}) > 1:   # 번호는 겹치지 않지만 지어 준 이름은 겹칠 수 있다
        held.append("같은 이름의 줄이 여러 에픽에 있다 — 한 담당자인지 모른다: %s" % ", ".join(sorted({r["에픽"] for r in rows})))
    known = [r["경로"] for r in data[RESOURCES] if r["종류"] == "worktree"]
    found, gone = {}, []
    for spot in _spots(scan, name, cells):
        w = None if spot == numbered and os.path.islink(spot) else _registered_at(scan, spot)
        if w is not None:
            found[w["path"]] = w
        elif is_gone(spot):
            gone.append(spot)
        elif spot == numbered or AGENT_FOLDER.fullmatch(os.path.basename(spot)) or any(
                owner_record.same_folder(spot, k) for k in known):
            held.append("등록된 워크트리가 아닌 것이 그 자리에 있다: %s" % spot)   # 지우다 만 폴더일 수 있다. 그 밖의 폴더는 담당자의 것이 아니다
    if len(found) > 1:
        held.append("이 담당자의 워크트리가 둘 이상이다: %s" % ", ".join(sorted(found)))
    w = next(iter(found.values()), None)
    if w is None and not by_number:
        held += ["worktree 칸의 글로는 어느 자리인지 모른다: %s" % c for c in cells
                 if not _names_a_place(c) and any(x.isalnum() for x in c)]
    if scan.records is None:
        held.append("주인 기록을 읽지 못했다")
    records = scan.records or {}
    left = [n for n in dict.fromkeys(map(os.path.basename, gone)) if AGENT_FOLDER.fullmatch(n) and n in records]
    at = {os.path.basename(g): g for g in gone}
    seats = ([(scan.name(w["path"]), w["path"])] if w else []) + [(n, at[n]) for n in left]
    mine = [records[n] for n, _path in seats if n in records]
    held += ["주인 기록의 에픽이 이 로드맵의 것이 아니다(%s)" % (r.get("epic") or "빈 칸")
             for r in mine if not owner_record.of_roadmap(scan, r.get("epic"), roadmap)]
    held += ["다른 agent 의 자리이고 주인 기록이 이 담당자의 일이 아니다(%s: %s · %s)" % (
        n, records[n].get("epic") or "빈 칸", records[n].get("purpose") or "빈 칸") for n, path in seats if n in records
             and not owner_record.handed_over(scan, path, _unmarked(data, rows, path, records[n]), name, roadmap,
                                              [(r["에픽"], r["일"]) for r in rows])]
    places = ([w["path"]] if w else []) + [g for g in gone if os.path.basename(g) in left]
    held += ["다른 담당자의 줄이 이 자리를 가리킨다(%s · %s)" % (r["이름"], r["일"]) for r in data[AGENTS]
             if r not in rows and any(_is_in(scan, s, p) for s in _spots(scan, r["이름"], [r["worktree"]]) for p in places)]
    tmps = [r["tmp"] for r in mine if os.path.isabs(r.get("tmp") or "")]
    evidence = {"worktree": places, "tmp": tmps}
    keepers = [r["일"] for r in rows if owner_record.keeps_tmp(r["일"])] + [
        r["용도"] for r in data[RESOURCES] if _names_a_keeper(r["용도"])
        and any(owner_record.same_spot(r["경로"], p) for p in evidence.get(r["종류"], ()))]
    with_tmp = not keepers and not any(owner_record.keeps_tmp(r.get("purpose")) for r in mine)
    return _Seat(rows, w, left, with_tmp, keepers, ([w["path"]] if w else []) + gone + (tmps if with_tmp else [])), held


def cleanup_agent(root, roadmap: str, session: str, name: str, abandon: bool = False) -> Tuple[int, List[str]]:
    """최종 보고를 받은 담당자 name 의 워크트리 · 짝 임시 폴더 · 주인 기록 · 자원 줄 · agent 줄을 한 번에 거둔다. 부르는 것이 보고를
    받았다고 알리는 것이다. abandon 은 멈춘 담당자를 이어 부르지 않기로 했다는 뜻이다. (종료 코드, 알릴 줄들) — 0 거둠 · 1 남김 ·
    2 이름이 비었다 · 3 지우다 실패했거나 장부를 읽지 못했다 · 5 표지 없음. 예상한 실패로는 예외를 내지 않는다.

    먼저 모두 판정한다. 하나라도 어긋나거나 확인하지 못하면 아무것도 바꾸지 않는다. 줄 때문에 임시 폴더를 남기면 지우기 전에
    주인 기록의 목적부터 맞춘다(`_mark_kept`) — 그 뒤에 조건이 바뀌어 1 로 남겨도 바꾼 목적은 둔다. 장부는 디스크의 결과를 본 뒤에, 정말 없어진
    것의 줄만 뺀다 — 다 거두지 못했으면 agent 줄을 남겨 다시 부를 수 있게 한다."""
    if not name.strip():
        return 2, ["담당자의 이름이 비었다"]
    lines = []   # type: List[str]
    try:
        with contextlib.redirect_stdout(sys.stderr):
            return _cleanup_agent(root, roadmap, session, name, abandon, lines), [" ".join(l.splitlines()) for l in lines]
    except Exception as exc:
        if not isinstance(exc, (Fail, cs.MachineError)):
            _to_stderr(traceback.format_exc())
        rc = exc.rc if isinstance(exc, Fail) else 3
        return rc, [" ".join(l.splitlines()) for l in lines] + [_why(exc)]


def _cleanup_agent(root, roadmap: str, session: str, name: str, abandon: bool, lines: List[str]) -> int:
    need_holder(root, roadmap, session)
    data = load(root, roadmap)
    try:
        scan = Scan(root)
        seat, held = _find_seat(scan, roadmap, name, data)
        if seat.worktree is not None:
            held += reported_reasons(scan, seat.worktree, abandon, seat.with_tmp)
        for n in seat.left:
            held += left_reasons(scan, n, seat.with_tmp)
        solid, told = _split_loops(data[RESOURCES])
        lines += told
        rows = [r["경로"] for r in solid if os.path.isabs(r["경로"]) and any(
            _is_in(scan, r["경로"], s) for s in seat.spots)]
    except Exception as exc:
        held = ["확인하지 못했다(%s)" % _why(exc)]
    if held:
        lines += ["남김 — %s" % why for why in dict.fromkeys(held)]
        return 1
    if not (seat.rows or seat.worktree or seat.left or rows):
        lines.append("거둘 것 없음 — 이 이름의 agent 줄 · 워크트리 · 주인 기록이 없다(이름이 맞는지는 확인하지 못했다): %s" % name)
        return 0
    need_holder(root, roadmap, session)   # 판정하는 사이에 표지가 넘어갔거나 담당자를 이어 불렀을 수 있다
    if load(root, roadmap)[AGENTS] != data[AGENTS]:
        lines.append("남김 — 판정하는 사이에 agent 줄이 바뀌었다")
        return 1
    if not _mark_kept(scan, seat, lines):
        return 1
    done, logs = True, [Log()]
    if seat.worktree is not None:
        outer = Path(seat.worktree["path"])
        _show_ignored([w for w in scan.items[1:] if outer in (Path(w["path"]), *Path(w["path"]).parents)
                       and Path(w["path"]).is_dir()], outer)   # 알릴 줄들은 지운 뒤에 나온다 — 이것은 지금 표준 오류로 낸다
        done, said = remove(scan, seat.worktree, reported=True, abandon=abandon, with_tmp=seat.with_tmp, log=logs[0])
        lines += said
    for n in seat.left if done else ():
        logs.append(Log())
        lines += remove_left(scan, n, seat.with_tmp, logs[-1])
    done = done and _all_put_away(root, scan, seat, lines)
    if not done and not any(log.began for log in logs):
        return 1   # 판정한 뒤에 조건이 바뀌어 남겼다 — 지우기를 시작하지 않았다
    gone = {p for p in rows if is_gone(p)}

    def change(d):
        d[AGENTS] = [r for r in d[AGENTS] if r not in dropped]
        d[RESOURCES] = [r for r in d[RESOURCES] if r["경로"] not in gone]
    dropped = seat.rows if done else []
    if gone or dropped:
        try:
            update(root, roadmap, session, change)
            lines.append("장부에서 뺌 — agent 줄 %d · 자원 줄 %d" % (len(dropped), sum(r["경로"] in gone for r in data[RESOURCES])))
        except Exception as exc:
            lines.append("장부의 줄을 빼지 못했다 — %s" % _why(exc))
            return 3
    return 0 if done else 3


def _unmarked(data: dict, rows: list, path: str, owner: dict) -> dict:
    """주인 기록 owner 의 목적 앞에 붙은 일이 `_mark_kept` 가 붙인 것이면 그것을 뗀 기록, 아니거나 확실하지 않으면 그대로. rows 는 담당자의
    agent 줄이고 path 는 그 자리다.

    리더도 일 칸에 같은 꼴(`구현 — qg 리뷰`)을 적으므로 꼴만으로는 가리지 못한다. 남기는 일의 등록은 쓴 임시 폴더의 용도에 그 일을
    적는다 — 기록의 폴더가 장부에 있는데 남기는 일을 대지 않으면 이 목적은 등록이 적은 것이 아니다. 붙은 일도 정리가 읽는 장부의
    일이어야 한다."""
    tmp = owner.get("tmp")
    uses = [r["용도"] for r in _tmp_rows(data, tmp)] if tmp else []
    if not uses or any(map(_names_a_keeper, uses)):
        return owner
    works = [r["일"] for r in rows] + [r["용도"] for r in data[RESOURCES] if r["종류"] == "worktree"
                                      and owner_record.same_spot(r["경로"], path)]
    for work in filter(_names_a_keeper, works):
        was = owner_record.without_work(owner.get("purpose"), work)
        if was and not owner_record.keeps_tmp(was):
            return dict(owner, purpose=was)
    return owner


def _record_names(scan, seat: _Seat) -> List[str]:
    return ([scan.name(seat.worktree["path"])] if seat.worktree else []) + seat.left


def _mark_kept(scan, seat: _Seat, lines: List[str]) -> bool:
    """장부의 줄 때문에 남기는 임시 폴더의 주인 기록이 스스로는 폴더를 남기지 않는 목적이면 그 줄의 일을 앞에 붙인다(빈 일이면 비운다).
    앞 목적은 뒤에 남아, 도중에 남긴 뒤의 다음 부름도 이 담당자의 자리로 본다.
    장부를 읽지 않는 `sweep` 과, 줄이 빠진 뒤의 다음 부름은 기록만 보고 지운다. 워크트리를 지우기 전에 부른다. 바꾸지 못했으면 거짓."""
    if not seat.keepers:
        return True
    work = next(filter(None, map(owner_record.work_text, seat.keepers)), "")
    for name in _record_names(scan, seat):
        owner = scan.records.get(name, {})
        if owner_record.keeps_tmp(owner.get("purpose")) or not owner.get("tmp") or is_gone(owner["tmp"]):
            continue
        purpose = owner_record.with_text(work, owner["purpose"])
        rc, why = workspace.set_owner_field_by_name(name, "purpose", purpose, scan.main)
        if rc != workspace.OK:
            lines.append("남김 — 임시 폴더를 남기려면 주인 기록 %s 의 목적을 「%s」 로 바꿔야 하는데 바꾸지 못했다(%s)" % (name, purpose or "빈 칸", why))
            return False
        lines.append("주인 기록 %s 의 목적을 「%s」 에서 「%s」 로 바꿨다 — 임시 폴더를 남긴다: %s" % (
            name, owner["purpose"], purpose or "빈 칸", owner["tmp"]))
    return True


def _all_put_away(root, scan, seat: _Seat, lines: List[str]) -> bool:
    """거두기로 한 주인 기록이 모두 없어졌나 — 짝 임시 폴더가 남으면 그 기록도 남는다. 폴더를 남기기로 했으면 기록은 있어야 한다."""
    names = _record_names(scan, seat)
    try:
        now = Scan(root).records
    except Exception as exc:
        lines.append("주인 기록이 없어졌는지 확인하지 못했다(%s)" % _why(exc))
        return False
    if now is None:
        lines.append("주인 기록이 없어졌는지 확인하지 못했다")
        return False
    return all(n not in now or not seat.with_tmp and now[n].get("tmp") and not is_gone(now[n]["tmp"]) for n in names)


def c_cleanup(root, a) -> int:
    if a.epic is not None and not a.epic:
        raise Fail(2, "--epic 이 비었다 — 에픽 이름을 준다")
    if a.agent is not None and not a.agent.strip():
        raise Fail(2, "--agent 가 비었다 — 담당자의 이름을 준다")
    if a.unlock and a.path is None:
        raise Fail(2, "--unlock 은 --path 와 함께만 준다 — --epic 은 worktree 를 지우지 않고, --agent 는 풀어도 되는 잠금을 스스로 푼다")
    if a.abandon and a.agent is None:
        raise Fail(2, "--abandon 은 --agent 와 함께만 준다")
    a.session = session_or_fail(a.session)
    owner = cs.holder(mpath(root, a.roadmap).parent)
    if owner != a.session:
        raise Fail(5, "읽기 전용 — 표지를 쥔 세션: %s" % (owner or "없음(먼저 claim)"))
    if a.epic is not None:
        return c_cleanup_epic(root, a)
    if a.agent is not None:
        rc, lines = cleanup_agent(root, a.roadmap, a.session, a.agent, a.abandon)
        print("\n".join(lines))
        return rc
    path = Path(a.path)
    if path.is_symlink():
        raise Fail(3, "심볼릭 링크는 지우지 않는다: %s" % path)
    if disposable_kind(root, a.roadmap, path) is None:
        done: list = []
        try:
            ok = _remove_user_worktree(root, path, a.unlock, done)
        except BaseException as exc:
            try:
                _report_done(root, a, done, path)
            except Fail as also:   # 지우지 못한 까닭을 남은 줄의 안내로 덮지 않는다
                if not isinstance(exc, (Fail, cs.MachineError)):   # 아래에서 Fail 로 바뀌어 `main` 은 이 자취를 내지 못한다
                    _to_stderr("".join(traceback.format_exception(type(exc), exc, exc.__traceback__)))
                raise Fail(exc.rc if isinstance(exc, Fail) else 3, "%s · 지운 안쪽 것: %s" % (_why(exc), also))
            raise
        _report_done(root, a, done, path)
        if not ok:
            return 1
        if path.exists():
            raise Fail(3, "지웠는데 아직 남아 있다 — 자원 줄을 그대로 둔다: %s" % path)
    else:
        if a.unlock:
            raise Fail(2, "일회용이라 --unlock 을 받지 않는다 — 지우지 않았다. 빼고 다시 부른다: %s" % path)
        status, why = _cleanup_one(root, a, path)
        if status != "지움":
            raise Fail(3, "%s: %s" % (why, path))
    _drop_resource_rows(root, a, {path.resolve()})
    print("정리했다 — %s (브랜치는 그대로)" % path)
    return 0


def _merge_copy(conductor: Path, path: Path) -> bool:
    """어느 로드맵의 것이든 스위트 대조 사본인가 — `<conductor>/<로드맵 폴더>/merge-check/run-*/` 의 `base` · `merged`.
    둘 다 링크를 푼 경로로 받는다. 주인 모를 목록에서만 쓴다 — 확인 없이 지워도 되는지는 `disposable_kind` 가 정한다."""
    run = path.parent
    return (path.name in ("base", "merged") and run.name.startswith("run-")
            and run.parent.name == repo_defaults.MERGE_CHECK_DIR and run.parent.parent.parent == conductor)


def adopt_worktrees(root, roadmap: str, session: str) -> List[str]:
    """등록할 때 아직 없던 담당자의 워크트리를 찾아 자원 줄과 주인 기록을 적는다 — 살아 있는 agent 줄 가운데 워크트리의 자원 줄이 없는
    것만이다. 알릴 줄들(적지 못한 까닭)을 낸다.

    없는 것만 더한다. 있는 주인 기록은 고치지 않고, 이 로드맵의 것이 아니거나 이 워크트리의 것인지 모르는 기록이면 자원 줄도 적지 않는다.
    만든 세션과 짝 임시 폴더는 모르므로 비운다. 한 자리에 줄이 여럿이면 거두기가 지우지 않을 일로 적는다."""
    data = load(root, roadmap)
    if not data[AGENTS]:
        return []
    scan, seats, lines = Scan(root), {}, io.StringIO()
    with contextlib.redirect_stderr(lines):
        for row in data[AGENTS]:
            try:
                path = _agent_worktree(scan, row["이름"], row["worktree"])
                if path is not None and not any(owner_record.same_folder(r["경로"], str(path)) for r in data[RESOURCES]):
                    seats.setdefault(path, []).append(row)
            except Exception as exc:
                print("담당자 %s 의 워크트리를 확인하지 못했다 — %s" % (row["이름"], _why(exc)), file=sys.stderr)
        for path, rows in seats.items():
            try:
                _adopt(root, roadmap, session, scan, path, rows)
            except Exception as exc:
                print("담당자의 워크트리를 적지 못했다 — %s: %s" % (_why(exc), path), file=sys.stderr)
    return lines.getvalue().splitlines()


def _adopt(root, roadmap: str, session: str, scan, path: Path, rows: list) -> None:
    """agent 줄 rows 가 가리키는 워크트리 path 를 적는다 — `adopt_worktrees` 의 한 자리."""
    owner = scan.owner(str(path))
    if owner["state"] == "unknown" or owner["reason"]:
        print("담당자의 워크트리를 적지 않았다 — %s: %s" % (owner["reason"], path), file=sys.stderr)
    elif (owner["state"] == "none" or owner["state"] == "known" and owner_record.of_roadmap(scan, owner["epic"], roadmap)) \
            and any(owner_record.own_seat(str(path), r["이름"]) for r in rows):
        rows = sorted(rows, key=lambda r: (not owner_record.keeps_tmp(r["일"]), owner_record.same_text(r["일"], QG_WORK)))
        record_worktree(root, roadmap, session, rows[0], path, None, pid="")


def _own_place(root, roadmap: str, scan, row: dict) -> bool:
    """자원 줄의 경로가 이 플러그인이 스스로 만드는 자리인가 — 메인 체크아웃의 `agent-<번호>` 워크트리(그 안의 것도)와 이 로드맵의
    `files/tmp/` 바로 아래뿐이다. 이름을 붙인 워크트리 · 다른 서버의 자리 · 그 밖의 폴더는 아니다."""
    path = row["경로"].rstrip("/")
    if not os.path.isabs(path) or os.path.normpath(path) != path:
        return False
    if row["종류"] == "tmp":
        return owner_record.same_spot(os.path.dirname(path), str(mpath(root, roadmap).parent / FILES_DIR / "tmp"))
    home = os.path.join(scan.main, repo_defaults.WORKTREE_HOME)
    return row["종류"] == "worktree" and any(
        AGENT_FOLDER.fullmatch(up.name) and owner_record.same_spot(str(up.parent), home) for up in (Path(path), *Path(path).parents))


def settle_resources(root, roadmap: str, session: str) -> List[str]:
    """없어진 자리의 자원 줄을 빼고, 남은 것 가운데 알릴 줄들을 낸다 — 에픽이 `-` 인 임시 폴더는 에픽 정리가 보지 않는다.

    `_own_place` 의 줄만, 그것이 없는 것을 확인했을 때만 뺀다. 워크트리는 git 등록과 주인 기록도 없어야 한다 — 기록이 남았으면 짝 임시
    폴더도 남아 있고, 그 폴더를 남길지는 이 줄의 용도도 말한다(`_find_seat`)."""
    rows = load(root, roadmap)[RESOURCES]
    scan, gone, lines = Scan(root) if rows else None, [], []
    for r in rows:
        path = r["경로"]
        if _own_place(root, roadmap, scan, r):
            if is_gone(path):
                if r["종류"] == "tmp" or _registered_at(scan, path) is None and _unowned(scan, path):
                    gone.append(r)
                continue
            if not os.path.lexists(path):
                lines.append("남김 — 없어졌는지 확인하지 못한 자원 줄: %s" % path)
                continue
        if r["종류"] == "tmp" and r["에픽"] == "-" and not is_gone(path):
            lines.append("남김 — 에픽이 적히지 않은 임시 폴더: %s" % path)

    def change(data):   # 명령은 줄을 적은 뒤에 폴더를 만든다 — 판정하는 사이에 생긴 폴더의 줄은 둔다
        data[RESOURCES] = [r for r in data[RESOURCES] if r not in gone or not is_gone(r["경로"])]
    if gone:
        update(root, roadmap, session, change)
    return lines


def _unowned(scan, path: str) -> bool:
    """없어진 워크트리 path 의 주인 기록이 남지 않았나. 기록을 읽지 못했으면 예외."""
    if scan.records is None:
        raise Fail(3, "주인 기록을 읽지 못했다")
    return os.path.basename(path.rstrip("/")) not in scan.records


def c_orphans(root, a) -> int:
    solid, told = _split_loops(load(root, a.roadmap)["자원"])
    for line in told:
        print(line)
    known = {str(resolved(r["경로"])) for r in solid}
    items = worktrees(root)
    conductor = mpath(root, a.roadmap).parent.parent.resolve()   # 지휘 상태 폴더 — 바로 아래가 로드맵마다의 폴더
    stray = [w for w in items[1:] if w["path"] not in known and not _merge_copy(conductor, Path(w["path"]))]
    for w in stray:
        try:
            if not Path(w["path"]).is_dir():
                state = "폴더 없음(prunable)"
            else:
                n = len(dirty_lines(Path(w["path"])))
                hidden = ignored_lines(Path(w["path"]))
                seen = [l.startswith("무시된 파일: ") for l in hidden]   # 이 꼴이 아닌 줄은 확인하지 못했다는 줄이다
                said = [] if not n else ["남은 것 %d개" % n]
                if hidden:
                    said.append("무시된 파일이 있음" + ("" if all(seen) else "(모두 확인하지는 못함)") if any(seen)
                                else "무시된 파일을 확인하지 못함")
                state = " · ".join(said) or "깨끗"
        except (Fail, OSError):
            state = "상태를 읽지 못함"
        print("%s\t%s\t%s" % (w["path"], w["branch"], state))
    if not stray:
        print("주인 모름 worktree 없음")
    return 0


def c_record(root, a) -> int:
    if a.human is not None:
        return c_record_human(root, a)
    stray = [n for n, v in (("--roadmap", a.roadmap), ("--job", a.job), ("--plan", a.plan), ("--gate", a.gate)) if v is not None]
    if stray:
        raise Fail(2, "%s 는 --human 과 함께만 준다" % " · ".join(stray))
    if not a.spec:
        raise Fail(2, "--spec 이 필요하다(사람 줄은 record --human 으로 적는다)")
    path = Path(a.spec)
    if a.approval:
        if not (a.date and a.choice):
            raise Fail(2, "--approval 에는 --date 와 --choice 가 필요하다")
        if not _date_shape(a.date):
            raise Fail(2, "--date 는 YYYY-MM-DD 꼴이어야 한다: %s" % a.date)
        line = approval_line(a.date, a.choice)
    elif a.line:
        line = a.line
    else:
        raise Fail(2, "--line 또는 --approval 이 필요하다")
    intent = team_intent(root, path)
    if intent is not None:
        text, added = _append_decisions(root, intent, [line])
        if not added:
            print("이미 있어 쓰지 않았다 — %s 의 결정 기록: %s" % (intent, _bullet(line)))
            return 0
        write_atomic(intent, text)
        print("적었다(커밋은 리더가) — %s 의 결정 기록: %s" % (intent, _bullet(line)))
        return 0
    _refuse_answer(line)
    write_atomic(path, insert_record(_read(path), line))
    print("적었다(커밋은 리더가) — %s: %s" % (path, line))
    return 0


# 미룸 답 줄 · 넘김 확인 줄 · 끝내기 관문 — 일은 deferral.py 가 한다
def c_defer_answer(root, a) -> int:
    import deferral
    return deferral.answer(sys.modules[__name__], root, a)


def c_handoff_confirm(root, a) -> int:
    import deferral
    return deferral.confirm(sys.modules[__name__], root, a)


def c_finish_check(root, a) -> int:
    import deferral
    return deferral.finish(sys.modules[__name__], root, a)


# ── 사람 줄(ask-head · record --human) ───────────────────────────────────────

HUMAN_ONLY = "team 형식 로드맵에서만 쓴다"
HUMAN_TAIL = " — 세션 기록의 꼴이 바뀐 것이면 레포 설정 human_gate: 끔 으로 연다"
NO_ANSWER = "쓰지 않았다 — 머리 %s 로 시작하는 질문 창 답이 리더 세션 기록에 없다"
DUP_QUESTION = " — 같은 글의 질문이 둘인 호출이 있어 쓰지 않았다"
_PLAN_ARG = re.compile(r"[1-9][0-9]*")


class Target(NamedTuple):
    team: object
    job: str
    kind: str
    plan: Optional[int]   # 머리에 넣는 계획 번호 — 계획 검토만
    path: str             # 묶일 파일(레포 상대)
    head: str
    git: object           # roadmap_status.Git
    rev: str
    tip: str              # HEAD 커밋
    others: tuple         # 쓸 브랜치를 뺀 그 과제의 브랜치들
    gate: Optional[str]
    branch: Optional[str] = None   # 쓸 브랜치 — HEAD 가 그 브랜치임을 symbolic-ref 로 확인했다


def _human_args(a, record: bool) -> tuple:
    """(종류, 계획 번호 | None, 관문 이름 | None). 계획 번호는 쓸 브랜치를 고르는 번호다 — 건너뜀이면 관문 이름의 것."""
    kind = a.human
    if kind not in HL.KINDS:
        raise Fail(2, "--human 은 %s 가운데 하나다: %r" % (" · ".join(HL.KINDS), kind))
    if record:
        extra = [n for n, v in (("--spec", a.spec), ("--line", a.line), ("--approval", a.approval),
                                ("--choice", a.choice), ("--date", a.date)) if v]
        if extra:
            raise Fail(2, "record --human 에는 %s 를 주지 않는다 — 고른 글과 날짜는 세션 기록의 답에서 정한다" % " · ".join(extra))
        if not (a.roadmap and a.job):
            raise Fail(2, "record --human 에는 --roadmap 과 --job 이 필요하다")
    plan = None
    if a.plan is not None:
        if not _PLAN_ARG.fullmatch(a.plan):
            raise Fail(2, "--plan 은 1 이상의 수다: %r" % a.plan)
        plan = int(a.plan)
    gate = getattr(a, "gate", None)
    if kind == HL.KIND_PLAN and plan is None:
        raise Fail(2, "`%s` 에는 --plan 이 필요하다" % kind)
    if kind in (HL.KIND_SPEC, HL.KIND_FLOW) and plan is not None:
        raise Fail(2, "`%s` 에는 --plan 을 주지 않는다" % kind)
    if kind != HL.KIND_SKIP and gate is not None:
        raise Fail(2, "--gate 는 `%s` 에만 준다" % HL.KIND_SKIP)
    if kind == HL.KIND_SKIP and record:
        if gate is None:
            raise Fail(2, "`%s` 에는 --gate \"<관문 이름>\" 이 필요하다" % HL.KIND_SKIP)
        if HL.gate_names_in(gate) != [gate]:
            raise Fail(2, "--gate 는 관문 이름 하나다(spec 승인 · 계획 검토 plan <n> · 다시 시도 plan <n> 시도 <k> · "
                          "다시 시도 구현 시도 <k>): %r" % gate)
        named = HL.parse_gate(gate).plan
        if plan is not None and plan != named:
            raise Fail(2, "--plan %d 이 관문 이름 %r 의 계획 번호와 다르다" % (plan, gate))
        plan = named
    return kind, plan, gate


def _write_branch(report: dict, job: str, plan: Optional[int], merged_stage: str) -> tuple:
    """(쓸 브랜치, 그 과제의 다른 브랜치들) — J7. 계획 번호가 있으면 블록의 그 번째, 없으면 아직 머지되지 않은 가장 앞
    브랜치. 로드맵 밖 과제는 INTENT.md 머리의 branch."""
    b = next((x for x in report.get("blocks") or [] if x.get("id") == job and x.get("kind") != "decision"), None)
    if b is None:
        found = [j for j in report.get("jobs") or [] if j.get("id") == job]
        if not found:
            raise Fail(2, "과제 %s 가 로드맵의 과제 블록에도 로드맵 밖 과제에도 없다" % job)
        if len(found) > 1:
            raise Fail(1, "같은 이름의 로드맵 밖 과제가 둘이다: %s — %s" % (job, " · ".join(j.get("branch", "") for j in found)))
        if found[0].get("stage") == merged_stage:
            raise Fail(1, "%s 는 이미 기본 브랜치에 머지됐다" % job)
        if not found[0].get("branch"):
            raise Fail(1, "로드맵 밖 과제 %s 의 INTENT.md 머리에 branch 가 없다" % job)
        return found[0]["branch"], []
    states = b.get("branch_states") or []
    if not states:
        raise Fail(1, "블록 %s 의 브랜치 칸에 브랜치가 없다" % job)
    if plan is not None:
        if plan > len(states):
            raise Fail(2, "블록 %s 의 브랜치 칸에 %d 번째 브랜치가 없다(브랜치 %d개)" % (job, plan, len(states)))
        pick = states[plan - 1]
        if pick.get("merged") and not pick.get("uncountable"):
            raise Fail(1, "%s 는 이미 기본 브랜치에 머지됐다" % pick["branch"])
    else:
        pick = next((s for s in states if not s.get("merged") or s.get("uncountable")), None)
        if pick is None:
            raise Fail(1, "%s 의 브랜치가 모두 이미 기본 브랜치에 머지됐다" % job)
    if pick.get("uncountable"):
        raise Fail(3, "쓸 브랜치의 상태를 세지 못했다 — %s" % pick["uncountable"])
    return pick["branch"], [s["branch"] for s in states if s["branch"] != pick["branch"]]


def _human_target(root, a, record: bool = False) -> Target:
    """사람 줄의 과제 · 쓸 브랜치 · 묶일 파일 · 머리. 쓸 브랜치를 체크아웃한 worktree 에서만, 묶일 파일의 본문이 커밋돼
    있을 때만 머리를 낸다(J6 · AC4)."""
    import roadmap_status
    import team_status
    kind, plan, gate = _human_args(a, record)
    roadmap = a.roadmap.strip("/")
    rpath = Path(root) / roadmap
    if not rpath.is_file() or _known_layout(frontmatter(_read(rpath)), roadmap) != team_layout.LAYOUT_TEAM:
        raise Fail(2, "%s — %s 는 team 형식 로드맵이 아니다" % (HUMAN_ONLY, roadmap))
    try:
        team = team_layout.team_from_roadmap(_roadmaps_dir(root), roadmap)
    except ValueError as exc:
        raise Fail(2, "%s — %s" % (HUMAN_ONLY, exc))
    if team_layout.job_name_problem(a.job):
        raise Fail(2, "과제 이름이 아니다: %r" % a.job)
    write, others = _write_branch(_status(root, roadmap), a.job, plan, team_status.MERGED)
    rc, cur, _err = git(root, "symbolic-ref", "--short", "-q", "HEAD")
    cur = cur if rc == 0 and cur else None
    if cur != write:
        raise Fail(1, "이 worktree 는 %s 다 — %s 를 체크아웃한 worktree 에서 부른다" % (cur or "브랜치 없는 HEAD", write))
    rs = roadmap_status.Git(str(root)).without_links()
    tip = rs.commit("HEAD")
    if tip is None:
        raise Fail(3, "HEAD 커밋을 읽지 못했다")
    head_plan = plan if kind == HL.KIND_PLAN else None
    name = HL.bound_name(kind, head_plan)
    path = team.job(a.job, name)
    committed = rs.blob(tip, path)
    if committed is None:
        if rs.why(tip, path):
            raise Fail(1 if rs.gone(tip, path) else 3, "커밋된 %s" % rs.unread(tip, path))
        raise Fail(1, "%s 이 커밋돼 있지 않다" % path)
    try:
        working = (Path(root) / path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        working = None
    if working is None or HL.body_of(name, working) != HL.body_of(name, committed):
        raise Fail(1, "%s 의 본문에 커밋되지 않은 변경이 있다 — 커밋한 뒤 다시 묻는다" % path)
    rev = HL.version(rs, tip, path)
    if rev is None:
        raise Fail(3, "%s 의 판을 정하지 못했다%s" % (path, (" — " + rs.failures[-1]) if rs.failures else ""))
    return Target(team, a.job, kind, head_plan, path, HL.head(a.job, rev, head_plan), rs, rev, tip, tuple(others), gate, write)


def _with_human_tail(fn, root, a) -> int:
    """사람 줄 명령의 3 은 글이 늘 「확인 못 함」 으로 시작하고 끄는 길로 끝난다(AC6) — record --human 과 ask-head 가 같이 쓴다."""
    try:
        return fn(root, a)
    except Fail as exc:
        if exc.rc != 3:
            raise
        msg = str(exc)
        if not msg.startswith(HL.UNCHECKED):
            msg = "%s — %s" % (HL.UNCHECKED, msg)
        if not msg.endswith(HUMAN_TAIL):
            msg += HUMAN_TAIL
        raise Fail(3, msg)


def _ask_head(root, a) -> int:
    print(_human_target(root, a).head)
    return 0


def c_ask_head(root, a) -> int:
    return _with_human_tail(_ask_head, root, a)


def _job_lines(root, t: Target) -> tuple:
    """(그 과제의 결정 기록 줄들, 알림들) — 쓸 브랜치를 뺀 그 과제의 브랜치 끝 · 기본 브랜치 · HEAD 와 작업 폴더 INTENT.md."""
    import team_status
    tips, notes, names = [], [], {}
    for br in t.others:
        tip, _note, split = team_status.read_tip(t.git, br)
        if split:
            notes.append("%s 의 줄을 읽지 않았다 — %s" % (br, split))
        elif tip:
            tips.append(tip)
            names.setdefault(tip, br)
    if t.branch:
        names.setdefault(t.tip, t.branch)
    tips += [_default_sha(root), t.tip]
    lines, more = HL.collect(t.git, t.team, t.job, tips, names=names)
    intent = Path(root) / t.team.intent(t.job)
    try:
        working = team_files.decision_lines(_read(intent))
    except FormatError as exc:
        raise Fail(3, "결정 기록 칸을 읽지 못했다(%s): %s" % (intent, exc))
    return list(lines) + [l for l in working if l not in lines], notes + list(more)


def _pass_label(t: Target) -> str:
    if t.kind == HL.KIND_SKIP:
        return HL.RETRY_LABEL if t.gate.startswith("다시 시도 ") else HL.SKIP_LABEL
    return HL.PASS_LABELS[t.kind][0]


def _no_answer(rec: Path, t: Target) -> int:
    """쓸 답이 없을 때 — 질문을 읽지 못한 호출이 그 머리의 것일 수 있으면 3, 아니면 1(같은 글 질문 둘인 호출은 알린다)."""
    try:
        lost = session_record.unreadable(rec)
        dups = session_record.duplicates(rec)
    except session_record.Unreadable as exc:
        raise Fail(3, str(exc))
    if any(c.text == "" or c.text.startswith(t.head) for c in lost):
        raise Fail(3, "질문을 읽지 못한 질문 창 호출이 있어 머리 %s 의 답인지 가르지 못했다" % t.head)
    msg = NO_ANSWER % t.head
    if any(HL.starts_with_head(q, t.job, t.rev, t.plan) for q in dups):
        msg += DUP_QUESTION
    raise Fail(1, msg)


def _record_human(root, a) -> int:
    t = _human_target(root, a, record=True)
    owner = cs.holder(mpath(root, a.roadmap.strip("/")).parent)
    if not owner:
        raise Fail(3, "이 로드맵의 지휘 표지가 없다(먼저 claim)")
    try:
        rec = session_record.locate(owner)
        found = session_record.answers(rec)
    except session_record.Unreadable as exc:
        raise Fail(3, str(exc))
    lines, notes = _job_lines(root, t)
    for note in notes:
        print("[spec-distill] 알림: %s" % note)
    file = t.path.rsplit("/", 1)[-1]

    def render(ans, date):
        return HL.render(t.kind, date, HL.clean_label(ans.label), file, t.rev, ans.session, ans.key, t.gate)

    def used(ans):   # 그 답을 근거로 쓴 다른 줄이 있다 — 세션이 달라도 같은 답이다(J3). 쓰려는 줄과 같은 줄은 빼고 본다(J23)
        mine = render(ans, session_record.day(ans.when, True) or "")
        return any(p is not None and p.key == ans.key and raw != mine for raw in lines for p in [HL.parse(raw)])
    pick = next((ans for ans in reversed(found)
                 if HL.starts_with_head(ans.question, t.job, t.rev, t.plan)
                 and (t.kind != HL.KIND_SKIP or HL.names_gate(ans.question, t.gate))
                 and ans.who != session_record.NOT_HUMAN and not used(ans)), None)
    if pick is None:
        return _no_answer(rec, t)
    if pick.who == session_record.UNKNOWN:
        raise Fail(3, pick.why)
    if HL.clean_label(pick.label) != _pass_label(t):
        raise Fail(1, "쓰지 않았다 — 사람이 고른 라벨: 「%s」" % pick.label)
    named = HL.gate_names_in(pick.question) if t.kind == HL.KIND_SKIP else []
    if len(named) > 1:
        raise Fail(1, "쓰지 않았다 — 그 질문에 관문 이름이 둘 이상 있다(%s) — 관문마다 따로 묻는다" % " · ".join(named))
    date = session_record.day(pick.when, True)
    if date is None:
        raise Fail(3, "답한 시각을 읽지 못해 적을 날짜가 없다")
    line = render(pick, date)
    import holder_history
    sessions = holder_history.sessions(root, t.team.roadmap)
    check = HL.match(HL.Scope(t.git, t.team, t.job, t.tip, tuple(lines), sessions=sessions), line)   # 쓰기 전에 대조 판정을 한 번 더(설계 §2)
    for note in sessions.notes():   # 그 판정이 멈추게 해도 먼저 낸다
        print("[spec-distill] 알림: %s" % note)
    if check.verdict == HL.UNCHECKED:
        raise Fail(3, "쓰려던 줄이 대조 판정을 지나지 못했다 — %s" % check.why)
    if check.verdict != HL.PASS:
        raise Fail(1, "쓰지 않았다 — 쓰려던 줄의 대조 판정: %s — %s" % (check.verdict, check.why))
    intent = Path(root) / t.team.intent(t.job)
    text, added = _append_decisions(root, intent, [line], human_ok=True)
    if not added:
        print("이미 있어 쓰지 않았다 — %s 의 결정 기록: %s" % (intent, line))
        return 0
    write_atomic(intent, text)
    print("적었다(커밋은 리더가) — %s 의 결정 기록: %s" % (intent, line))
    return 0


def c_record_human(root, a) -> int:
    return _with_human_tail(_record_human, root, a)


def _check_tips(rs, branches: list, merged: list, main: str) -> tuple:
    """(줄의 계획 번호 → 끝 고르기, 머지되지 않은 (브랜치, 끝)들, 알림들). 끝은 계획 번호가 있는 줄은 그 계획의 브랜치 끝, 그 밖은 아직
    머지되지 않은 가장 앞 브랜치 끝, 끝이 없으면 기본 브랜치다(J17). 머지되지 않은 끝들은 브랜치 차례이고 끝이 같으면 한 번이다(K12)."""
    import team_status
    tips, notes = [], []
    for br in branches:
        tip, _note, split = team_status.read_tip(rs, br)
        if split:
            notes.append("%s 의 줄을 읽지 않았다 — %s" % (br, split))
        tips.append(tip)
    open_tips = []
    for br, tip, done in zip(branches, tips, merged):
        if tip and not done and all(tip != t for _b, t in open_tips):
            open_tips.append((br, tip))
    front = open_tips[0][1] if open_tips else main

    def pick(plan):
        if plan is not None and 1 <= plan <= len(tips) and tips[plan - 1]:
            return tips[plan - 1]
        return front if plan is None else main
    return pick, open_tips, notes


def _match_unplanned(scope_at, open_tips: list, fallback: str, raw: str):
    """계획 번호 없는 줄의 대조 판정(K12) — 머지되지 않은 끝마다 판정해 브랜치 차례로 첫 지남 아닌 것을 낸다. 사유 앞에 그 브랜치 끝을 적는다.
    머지되지 않은 끝이 없으면 fallback(기본 브랜치) 하나에서 판정한다."""
    if not open_tips:
        return HL.match(scope_at(fallback), raw)
    first = None
    for br, tip in open_tips:
        got = HL.match(scope_at(tip), raw)
        if got.verdict != HL.PASS:
            return got._replace(why="%s 끝에서: %s" % (br, got.why))
        first = first or got
    return first


def _check_job(root, a) -> tuple:
    """(team, git, reader, 기본 브랜치 커밋, 과제 브랜치 이름들, 머지 여부들, 설계 없는 흐름인가, 사본 경고들) — 로드맵 블록이면 블록의
    브랜치들(상태 계산과 같은 사본 규칙으로 — 기본 브랜치 블록의 브랜치 뒤에 로드맵 사본이 더한 브랜치), 로드맵 밖 과제면 그 브랜치.
    머지 여부는 상태 보고의 같은 이름 브랜치에서 찾는다 — 보고에 없는 이름(사본이 더했는데 상태 계산이 세지 않은 브랜치)은 머지 안 됨."""
    import roadmap_status
    import team_status
    roadmap = a.roadmap.strip("/")
    rpath = Path(root) / roadmap
    if not rpath.is_file() or _known_layout(frontmatter(_read(rpath)), roadmap) != team_layout.LAYOUT_TEAM:
        raise Fail(2, "%s 는 team 형식 로드맵이 아니다" % roadmap)
    try:
        team = team_layout.team_from_roadmap(_roadmaps_dir(root), roadmap)
    except ValueError as exc:
        raise Fail(2, str(exc))
    if team_layout.job_name_problem(a.job):
        raise Fail(2, "과제 이름이 아니다: %r" % a.job)
    report = _status(root, roadmap)
    rs = roadmap_status.Git(str(root)).without_links()
    main = _default_sha(root)
    reader = team_status.Reader(rs, main, team, lambda path: rs.blob(main, path), lambda path: rs.absent(main, path))
    block = next((b for b in _roadmap_blocks(root, roadmap) if b.get("id") == a.job and b.get("kind") != "decision"), None)
    if block is not None:
        warns = []   # 이 과제 블록만 넓힌다 — 다른 에픽 블록에 사본이 더한 브랜치의 알림은 이 과제의 확인과 상관없다
        _with_copy_branches(root, roadmap, [block], warns)
        mine = next((x for x in report.get("blocks") or [] if x.get("id") == a.job), None)
        states = {s.get("branch"): s for s in (mine or {}).get("branch_states") or []}
        branches = list(block.get("branches") or [])
        merged = [bool(states.get(br, {}).get("merged") and not states.get(br, {}).get("uncountable")) for br in branches]
        return team, rs, reader, main, branches, merged, reader.flow(block) == team_status.PLAIN_FLOW, warns
    found = [j for j in report.get("jobs") or [] if j.get("id") == a.job]
    if not found:
        raise Fail(2, "과제 %s 가 로드맵의 과제 블록에도 로드맵 밖 과제에도 없다" % a.job)
    if len(found) > 1:
        raise Fail(1, "같은 이름의 로드맵 밖 과제가 둘이다: %s — %s" % (a.job, " · ".join(j.get("branch", "") for j in found)))
    branch = found[0].get("branch")
    return team, rs, reader, main, [branch] if branch else [], [found[0].get("stage") == team_status.MERGED], True, []


def _check_traces(rs, team, job: str, tips: list) -> tuple:
    """(계획 파일 이름들, 결과 파일 이름들, 꼴 맞는 받음 줄의 결과 파일 이름들) — 그 과제의 브랜치 끝들과 기본 브랜치에서 모은다."""
    import job_results
    plans, results, got, done = set(), set(), [], set()
    for tip in tips:
        if tip in done:
            continue
        done.add(tip)
        names = rs.names(tip, team.job(job))
        found = job_results.result_names(rs, tip, team, job)
        if names is None or found is None:
            raise Fail(3, "과제 폴더를 읽지 못했다: %s — %s" % (team.job(job), (rs.failures or ["?"])[-1]))
        plans.update(n for n in names if team_layout.plan_number(n) is not None)
        results.update(found)
        text = rs.blob(tip, team.intent(job))
        why = rs.why(tip, team.intent(job)) if text is None else ""
        if why:
            raise Fail(3, "결정 기록 칸을 읽지 못했다(%s): %s — %s" % (tip[:8], team.intent(job), why))
        if text is not None:
            try:
                got += [x.name for x in team_files.received(text)[0] if x.name not in got]
            except FormatError as exc:
                raise Fail(3, "결정 기록 칸을 읽지 못했다(%s): %s" % (tip[:8], exc))
    return sorted(plans), sorted(results), got


NOT_COUNTED = "줄로 세지 않는다"
RENEWED = "승인한 판 뒤에 본문이 바뀌었지만, 같은 관문의 뒤 줄이 지금 본문으로 지난다 — 할 일이 없다"
RENEWED_SKIP = "승인한 판 뒤에 본문이 바뀌었지만, 같은 관문을 뒤에 건너뛰었다 — 할 일이 없다"


def _counts_off(scope, raw: str) -> bool:
    """관문이 꺼졌을 때(J9) 이 줄 하나가 관문을 지나는 줄로 세어지는가 — 결과 대조가 쓰는 `passed` 에 그 줄만 넣어 묻는다."""
    kind = HL.is_human(raw)
    one = HL.Scope(scope.git, scope.team, scope.job, scope.tip, (raw,), False, scope.sessions)   # 꺼진 길이라 이력을 읽지 않는다
    if kind != HL.KIND_SKIP:
        return HL.passed(one, kind, None, deep=True)[0] is not None
    names = HL.gate_names_in(raw)
    if len(names) != 1:
        return False
    g = HL.parse_gate(names[0])
    if g.kind == HL.GATE_RETRY:
        return HL.retry_open(one, g.plan, g.attempt, deep=True)
    return HL.passed(one, g.kind, g.plan, deep=True)[0] is not None


def _retry_of(gate: str) -> tuple:
    g = HL.parse_gate(gate)
    return g.plan, g.attempt


def _renewed(got, later: list) -> str:
    """낡은 줄 뒤에 같은 관문의 줄이 지났으면 할 일이 없는 까닭, 아니면 빈 글 — 본문을 고친 뒤 다시 승인받았거나 그 관문을
    건너뛴 것이다. 건너뜀 줄은 지금 본문과 견주지 않으므로 견줬다고 하지 않는다."""
    def gate(verdict):
        line = verdict.line
        if line.kind in (HL.KIND_SPEC, HL.KIND_PLAN):
            return HL.gate_name(line.kind, line.plan)   # 그 관문의 건너뜀 줄이 관문 칸에 적는 이름
        return line.gate or line.kind
    kinds = [x.line.kind for x in later if x.verdict == HL.PASS and gate(x) == gate(got)] if got.verdict == HL.STALE else []
    if not kinds:
        return ""
    return RENEWED if any(kind != HL.KIND_SKIP for kind in kinds) else RENEWED_SKIP


def _has_kind(scope, kind: str, plan: Optional[int]) -> bool:
    """그 종류(와 계획)의 줄이 하나라도 있는가 — 그 관문 이름의 건너뜀 줄도 센다. 꼴을 못 읽은 계획 검토 줄은 어느 계획의 것인지 모른다."""
    name = HL.gate_name(kind, plan) if kind in (HL.KIND_SPEC, HL.KIND_PLAN) else None
    for raw in scope.lines:
        who = HL.is_human(raw)
        if who == kind:
            line = HL.parse(raw)
            if kind != HL.KIND_PLAN or line is None or line.plan == plan:
                return True
        elif who == HL.KIND_SKIP and name is not None and HL.names_gate(raw, name):
            return True
    return False


def c_human_check(root, a) -> int:
    """human-check — 그 과제의 사람 줄마다 대조 판정을 보이고, 관문 표로 있어야 하는데 줄이 하나도 없는 자리를 드러낸다(J24).
    낡은 줄은 같은 관문의 뒤 줄(다시 승인 · 건너뜀)이 지나면 실패로 치지 않는다. 아무것도 쓰지 않는다. 0 모두 지남(그런 낡은 줄 포함) · 1 그 밖의 지나지 못한 줄이나 없는 줄 · 2 사용법 · 3 읽지 못함."""
    team, rs, reader, main, branches, merged, plain, warns = _check_job(root, a)
    pick, open_tips, notes = _check_tips(rs, branches, merged, main)
    every = reader.job_tips(branches)
    lines, more = HL.collect(rs, team, a.job, every, names=reader.tip_names)
    gate_on = reader.gate_on()
    sessions = reader.sessions()

    def scope_at(tip):
        return HL.Scope(rs, team, a.job, tip, lines, gate_on, sessions)
    out, ok = [], True
    if not gate_on:
        out.append(HL.GATE_OFF)
    for note in warns + notes + list(more):
        out.append("알림: %s" % note)
    told = len(out)   # 이력 알림은 판정이 끝난 뒤 지금의 알림 줄들 바로 뒤에 넣는다
    shown, judged = 0, []
    for raw in lines:
        if HL.is_human(raw) is None:
            continue
        shown += 1
        if not gate_on:
            if _counts_off(scope_at(main), raw):
                out.append("%s — %s" % (HL.PASS, raw))
            else:
                out.append("%s — %s" % (NOT_COUNTED, raw))
                out.append("    사유: 꺼진 대조(J9)는 날짜 칸 · 관문 이름이 맞는 줄만 줄로 센다")
                ok = False
            continue
        parsed = HL.parse(raw)
        if parsed is not None and parsed.plan is None:
            got = _match_unplanned(scope_at, open_tips, main, raw)
        else:   # 계획 번호가 있는 줄 · 꼴을 못 읽은 줄(끝과 상관없이 근거 없음)은 고른 끝 하나에서 본다
            got = HL.match(scope_at(pick(parsed.plan if parsed is not None else None)), raw)
        judged.append((raw, got))
    for at, (raw, got) in enumerate(judged):
        out.append("%s — %s" % (got.verdict, raw))
        if got.verdict == HL.PASS:
            continue
        renewed = _renewed(got, [x for _raw, x in judged[at + 1:]])
        out.append("    사유: %s" % (renewed or got.why))
        ok = ok and bool(renewed)
    plans, results, received = _check_traces(rs, team, a.job, every)
    for kind, plan, trace in HL.expected(plain, plans, results, received):
        scope = scope_at(pick(plan))
        if HL.passed(scope, kind, plan, deep=True)[0] is not None or (gate_on and _has_kind(scope, kind, plan)):
            continue   # 꺼졌으면 결과 대조와 같은 길(passed — 줄의 유무) 하나로만 본다
        out.append("줄 없음 — `%s` 줄%s" % (kind, "" if plan is None else "(계획 %d)" % plan))
        out.append("    사유: %s" % trace)
        shown += 1
        ok = False
    out[told:told] = ["알림: %s" % note for note in sessions.notes()]
    if rs.failures:
        raise Fail(3, "git 을 읽지 못했다 — %s" % rs.failures[-1])
    if not shown:
        out.append("사람 줄 없음")
    print("\n".join(out))
    return 0 if ok else 1


def c_rulings(root, a) -> int:
    got = harvest(_read(Path(a.report), keep_newlines=True),
                  [_read(Path(p), keep_newlines=True) for p in a.ledger or []])
    if not got["lines"]:
        print("판정 줄 — 셀 수 없음(보고에도 원장에도 판정이 없다)")
        return 3
    text = "\n".join(got["lines"]) + "\n"
    if a.out:
        write_atomic(Path(a.out), text)
    print(text, end="")
    print("판정 %d개(보고 %d · 원장 %d · 보고에만 %d · 원장에만 %d)"
          % (len(got["lines"]), got["report"], got["ledger"], len(got["only_report"]), len(got["only_ledger"])))
    return 0


def c_write_sections(root, a) -> int:
    path = Path(a.spec)
    intent = team_intent(root, path)
    if intent is not None:
        print("[spec-distill] team 형식 — 설계문서를 고치지 않았다. 판정은 결과 파일의 Ruling 줄이, "
              "구현 대조는 결과 파일의 AC 줄과 받음 줄이 대신한다(%s)" % intent)
        return 0
    raw = [l for l in _read(Path(a.rulings)).splitlines() if l.strip()]
    stray = [l for l in raw if not l.startswith("- ")]
    if stray:
        raise Fail(2, "판정 파일에 `- ` 로 시작하지 않는 줄이 있다 — 쓰지 않았다: %s" % " | ".join(stray[:3]))
    rulings = raw
    if not [l for l in rulings if l[2:].strip()]:
        raise Fail(3, "판정 줄 — 셀 수 없음(판정 파일에 판정이 없다) — 쓰지 않았다")
    write_atomic(path, insert_sections(_read(path), a.plan, rulings, a.impl_line, a.counts))
    print("판정 %d줄과 구현 대조 절을 썼다(커밋 · push 는 리더가) — %s" % (len(rulings), path))
    return 0


def c_flush(root, a) -> int:
    a.session = session_or_fail(a.session)
    path = Path(a.spec)
    owner = cs.holder(mpath(root, a.roadmap).parent)
    if owner != a.session:
        raise Fail(5, "읽기 전용 — 표지를 쥔 세션: %s" % (owner or "없음(먼저 claim)"))
    intent = team_intent(root, path)
    on_branch, seen = _pending_seat(root, a) if intent is not None else (False, ())
    # 자리를 정한 뒤에 읽는다 — 원격을 기다리는 동안 더해진 줄도 옮긴다
    rows = [r for r in load(root, a.roadmap)[PENDING] if r["에픽"] == a.epic and r["절"] == FLUSHED]
    if intent is not None:
        if on_branch:
            return _flush_seat(root, a, intent, rows, seen)
        text, moved = _append_decisions(root, intent, [r["글"] for r in rows], queued=a)
        if moved:
            write_atomic(intent, text)
        with _after_first_write([FLUSH_WROTE % moved] if moved else [], ["기계 상태의 %d줄" % len(rows)]):
            update(root, a.roadmap, a.session, _take_out(rows))
        print("쌓인 기록 %d줄을 옮겼고 %d줄은 이미 있어 건너뛰었다(커밋은 리더가) — %s 의 결정 기록"
              % (moved, len(rows) - moved, intent))
        _tell(seen)
        return 0
    text = _read(path)
    try:
        section_lines(text, RECORD_HEADING)
    except FormatError as exc:
        raise Fail(3, "지휘 기록 절을 읽지 못했다: %s" % exc)
    moved = 0
    for r in rows:
        have = section_lines(text, RECORD_HEADING) or []
        if _bullet(r["글"]) not in [l.strip() for l in have]:
            text = insert_record(text, r["글"])
            moved += 1
    write_atomic(path, text)
    update(root, a.roadmap, a.session, _take_out(rows))
    print("쌓인 기록 %d줄을 옮겼고 %d줄은 이미 있어 건너뛰었다(커밋은 리더가) — %s"
          % (moved, len(rows) - moved, path))
    return 0


def _flush_seat(root, a, intent: Path, machine: list, seen: tuple) -> int:
    """M16 — 상태 브랜치 자리의 flush. 옮길 줄 = 기계 상태의 그 에픽 · 지휘 기록 줄 + `pending.md` 의 같은 줄 가운데 확인 안 된 줄을
    뺀 것(다중집합). human_gate 가 켜져 있으면 사람 줄을 먼저 갈라 건너뛰고(M15 · F19) 남은 것에서 확인 안 된 줄을 센다.
    INTENT.md 에 먼저 쓰고 그 뒤 옮긴 줄만 두 자리에서 뺀다 — 건너뛴 줄은 두 자리에 그대로 남는다(I6).
    `seen` 은 상태 브랜치를 받아 온 알림이다."""
    CB, LS = _seat()
    since = _ls(LS.pending_tip, root, a.roadmap)
    rows, unconfirmed, bad = _ls(LS.pending_rows, root, a.roadmap)
    odd = _odd_told(root, a.roadmap)
    pend = [r for r in rows if r["에픽"] == a.epic and r["절"] == FLUSHED]
    gate = _gate_on(root)

    def human(r):
        return gate and HL.is_human(_bullet(r["글"])) is not None
    skipped = len([r for r in machine + pend if human(r)])
    from_machine = [r for r in machine if not human(r)]
    left = collections.Counter(_key(r) for r in unconfirmed or ())
    from_pending, foreign = [], bad   # 확인 안 된 커밋이 더한 꼴 틀린 줄도 확인 안 된 쪽이다 — 옮기지 않는다
    for r in pend:
        if human(r) or unconfirmed is None:   # 재지 못했으면 pending.md 줄은 하나도 옮기지 않는다(I11)
            continue
        if left[_key(r)] > 0:
            left[_key(r)] -= 1
            foreign += 1
            continue
        from_pending.append(r)
    texts = [r["글"] for r in from_machine + from_pending]
    try:
        text, moved = _append_decisions(root, intent, texts, queued=a)
    except Fail as exc:   # 사유가 남이 쓴 줄을 담을 수 있다
        raise Fail(exc.rc, CB.visible(str(exc)))
    if moved:
        write_atomic(intent, text)
    done, left = [FLUSH_WROTE % moved] if moved else [], [BRANCH_LINES % len(from_pending)] if from_pending else []
    if from_machine:
        with _after_first_write(done, ["기계 상태의 %d줄" % len(from_machine)] + left):
            update(root, a.roadmap, a.session, _take_out(from_machine))
        done.append("기계 상태에서 %d줄을 지웠다" % len(from_machine))
    told = ()
    if from_pending:
        with _after_first_write(done, [], (len(from_pending),
                                           lambda: LS.pending_left(root, a.roadmap, a.session, since, rows, from_pending))):
            told = _ls(LS.pending_drop, root, a.roadmap, a.session, from_pending, "대기 줄 옮김").notes
    print("쌓인 기록 %d줄을 옮겼고 %d줄은 이미 있어 건너뛰었다(커밋은 리더가) — %s 의 결정 기록"
          % (moved, len(texts) - moved, intent))
    _tell(([LS.PENDING_HUMAN % skipped] if skipped else []) + ([LS.FOREIGN_UNMEASURED] if unconfirmed is None else [])
          + ([LS.PENDING_FOREIGN % foreign] if foreign else []) + list(odd))
    _tell(seen + told)
    return 0


def _pending_report(seen: Optional[str], epic: Optional[str]) -> str:
    """`pending` 보고의 폴더 이름 — 끝과 에픽마다 다르다. 에픽 번호는 그대로 넣고, 그 밖의 이름은 폴더 이름에 못 쓰는 글자를 `_` 로
    바꾸고 해시를 붙인다(대소문자만 다른 이름은 한 폴더가 되는 파일 시스템이 있어 번호 꼴 밖은 모두 붙인다)."""
    name = "pending-" + (seen[:8] if seen else "local")
    if not epic:
        return name
    if BLOCK_ID_RE.fullmatch(epic):
        return name + "-" + epic
    return "%s-%s-%s" % (name, "".join(c if c in NAME_CHARS else "_" for c in epic)[:32],
                         hashlib.sha256(epic.encode("utf-8", "surrogatepass")).hexdigest()[:16])


def c_pending(root, a) -> int:
    rows = [r for r in load(root, a.roadmap)["쌓인 기록"] if not a.epic or r["에픽"] == a.epic]
    lines = ["- %s · %s" % (r["에픽"], r["글"]) if not a.epic else "- " + r["글"] for r in rows]
    told, seen, foreign, unmeasured = (), None, 0, False
    CB, LS = _seat()
    if LS.pending_on_branch(root, a.roadmap):   # M14 — 기계 상태 줄 먼저, 그 뒤 pending.md(남의 글은 보이는 글자로)
        branch, unconfirmed, _bad = _ls(LS.pending_rows, root, a.roadmap)
        name = CB.team_of(root, a.roadmap).name
        seen = CB.seen_tip(root, name)[0]
        left, flagged = collections.Counter(_key(r) for r in unconfirmed or ()), [False] * len(branch)
        for i in range(len(branch) - 1, -1, -1):   # 같은 줄이 여럿이면 뒤의 것부터 — 남의 고침은 끝에 붙는다
            if left[_key(branch[i])] > 0:
                left[_key(branch[i])] -= 1
                flagged[i] = True
        for r, mark in zip(branch, flagged):
            if not a.epic or r["에픽"] == a.epic:
                text = CB.visible(r["글"])
                line = "- %s · %s" % (CB.visible(r["에픽"]), text) if not a.epic else "- " + text
                lines.append(line + (LS.PENDING_UNCONFIRMED_TAIL if mark else ""))
                foreign += mark
        unmeasured = unconfirmed is None   # I11 — 남의 줄로 잘못 적지 않고 재지 못했다고 한 번 알린다
        told = ((LS.FOREIGN_UNMEASURED,) if unmeasured else ()) + _odd_told(root, a.roadmap)
        if seen and CB.local_tip(root, name) is None:
            told += (LS.PENDING_FROM_TRACKED % seen[:8],)
    elif LS.pending_not_looked(root, a.roadmap):
        told = (LS.PENDING_NOT_LOOKED,)
    path = spill(root, a.roadmap, _pending_report(seen, a.epic), lines, lines + [NOTE_MARK + n for n in told],
                 ["에픽 %s 로 거른 대기 줄이다" % CB.visible(a.epic) if a.epic else "모든 에픽의 대기 줄이다"])
    if path is not None:   # 재지 못했으면 수를 대지 않는다 — 아래 알림이 말한다
        lines = ["쌓인 기록 %d줄" % len(lines) + ("" if unmeasured else " · 그 가운데 " + LS.FOREIGN % foreign + "줄"), REPORT_AT % path]
    for line in lines:
        print(line)
    if not lines:
        print("쌓인 기록 없음")
    _tell(told)
    return 0


def c_live_agent(root, a) -> int:
    """살아 있는 agent 행 가운데 에픽 · 일이 같은 것을 낸다 — 0 있음 · 1 없음 · 3 기계 상태를 못 읽음."""
    rows = [r for r in load(root, a.roadmap)["살아 있는 agent"] if r["에픽"] == a.epic and r["일"] == a.work]
    for r in rows:
        print(" · ".join(r[c] for c in cs.COLUMNS["살아 있는 agent"]))
    if not rows:
        print("%s · %s 로 살아 있는 agent 없음" % (a.epic, a.work))
    return 0 if rows else 1


def c_pr_handoffs(root, a) -> int:
    _gh()  # gh 가 없으면 상태 계산보다 먼저 멈춘다
    rep = _status(root, a.roadmap)
    _print_status_notice(rep)
    b = _counted_block(rep, a.epic)
    got = _prs(root, b, _epic_rows(root, a.roadmap))
    if not got:
        print("%s 브랜치 없음" % a.epic)
    for br, items, hit in got:
        if not items:
            print("%s PR 없음" % br)
        for it in items:
            body = str(it.get("body") or "")
            print("%s #%s(%s)" % (br, it.get("number"), it.get("state")))
            for line in handoff_section(body) or ["(인계 절 없음)"]:
                print("  " + line)
            for line in after_review_lines(body):
                print("  " + line)
        if hit:
            print("%s PR 목록이 %d개 한도에 닿았다 — 더 있을 수 있다" % (br, PR_LIMIT))
    return 0


PR_REFRESH_LIMIT = 100
GH_PR_STATES = {"OPEN": "열림", "MERGED": "머지됨", "CLOSED": "닫힘"}


def _cache_row(br: str, it: dict, when: str, session: str) -> dict:
    state = GH_PR_STATES.get(it.get("state"))
    cross = it.get("isCrossRepository")
    if it.get("headRefName") != br:
        raise Fail(4, "gh 가 다른 브랜치의 PR 을 냈다(브랜치 %s · PR #%s 의 head %s) — 아무것도 적지 않았다. gh 판을 확인한다"
                   % (br, it.get("number"), it.get("headRefName")))
    if state is None or not isinstance(cross, bool):
        raise Fail(4, "gh pr list 출력 모양이 다르다(브랜치 %s · PR #%s) — gh 판을 확인한다" % (br, it.get("number")))
    merge = it.get("mergeCommit")
    oid = merge.get("oid") if isinstance(merge, dict) else None
    return {"브랜치": br, "번호": "#%s" % it.get("number"), "상태": state, "확인한 때": when,
            "headRefOid": str(it.get("headRefOid") or ""), "교차 레포": "예" if cross else "아니오",
            "baseRefName": str(it.get("baseRefName") or ""), "mergeCommit": str(oid or "-"), "쓴 세션": session}


RECORD_MISMATCH = ("적은 PR #%d 이 %s 와 맞지 않는다(%s) — 이 에픽의 PR 이면 `ledger pr-record --roadmap %s --session %s "
                   "--epic %s --pr <번호>` 로 다시 적고, 아니면 `ledger pr-record --roadmap %s --session %s --epic %s "
                   "--pr %d --drop`")


def _recorded_mismatch(br: str, n: int, it: dict) -> list:
    """적은 번호로 받은 PR 이 그 브랜치와 어긋난 칸들(`<칸>: <기대 값> ≠ <gh 값>`). 맞으면 []."""
    bad = []
    if it.get("number") != n:
        bad.append("number: %d ≠ %s" % (n, it.get("number")))
    if it.get("headRefName") != br:
        bad.append("headRefName: %s ≠ %s" % (br, it.get("headRefName")))
    if it.get("isCrossRepository") is True:
        bad.append("isCrossRepository: false ≠ true")
    return bad


def c_pr_refresh(root, a) -> int:
    """대상 블록(없으면 끝나지 않은 블록 전부, `--reset` 이면 끝난 블록까지)의 브랜치마다 그 head 이름의 PR 을 모두 받아
    그 브랜치의 PR 줄을 통째로 바꾼다. PR 이 없는 브랜치는 「PR 0개」 줄 하나로 확인한 때를 남긴다. 번호를 적은 브랜치는
    그 번호를 목록에 없으면 따로 받아 줄을 두고, 그 PR 이 브랜치와 어긋나면 그 줄만 빼고 경고한다(rc 0).
    `--epic` 이 없으면 team 로드맵의 로드맵 밖 단순 작업(`jobs` — `--reset` 이 아니면 끝나지 않은 것)의 브랜치도 채우고
    그 줄의 에픽 칸은 과제 이름이다."""
    a.session = session_or_fail(a.session)
    if a.reset and a.epic:
        raise Fail(2, "`--reset` 은 PR 절 전체를 다시 채운다 — `--epic` 을 빼고 다시 돌려라")
    for line in gh_repo.env_notices():
        print("[spec-distill] " + line)
    need_holder(root, a.roadmap, a.session)
    skip = ("PR",) if a.reset else ()
    epic_rows = load(root, a.roadmap, skip)[cs.EPIC_PR]  # 옛 판의 PR 줄 · 깨진 상태는 gh 를 부르기 전에 멈춘다
    report = _status_with_copies(root, a.roadmap)
    if a.epic:
        blocks = [_counted_block(report, a.epic)]
    elif a.reset:
        blocks = list(report["blocks"])  # PR 절을 비웠으니 끝난 에픽의 줄도 다시 채운다 — 아니면 squash 머지가 머지됨에서 빠진다
    else:
        blocks = [b for b in report["blocks"] if b.get("stage") not in DONE]
    uncounted = [w for w in (uncounted_reason(b) for b in blocks) if w]   # 브랜치 목록이 비어 아래 고리가 건너뛴다 — 채운 뒤 3
    if a.reset and uncounted:   # 세지 못한 블록의 브랜치 줄까지 비우게 된다 — gh 를 부르기 전 · update 전에 멈춘다
        raise Fail(3, RESET_UNCOUNTED % " · ".join(uncounted))
    branches, epic_of = [], {}
    for b in blocks:
        for br in _branches_of(b):
            if br not in branches:
                branches.append(br)
                epic_of[br] = b.get("id")
    if not a.epic:   # 로드맵 밖 단순 작업의 브랜치도 채운다 — 그 줄의 에픽 칸은 과제 이름이다(R3 M23)
        for j in report.get("jobs") or []:
            br = j.get("branch")
            if br and br not in branches and (a.reset or j.get("stage") not in DONE):
                branches.append(br)
                epic_of[br] = j.get("id")
    when = now()
    fresh, warns = {}, []
    for br in branches:
        try:
            items, hit = gh_repo.pr_list(str(root), br, PR_REFRESH_LIMIT)
        except gh_repo.GhStop as exc:
            raise Fail(3, str(exc))
        if hit:
            print("[spec-distill] %s 의 PR 목록이 %d개 한도에 닿았다 — 더 있을 수 있다" % (br, PR_REFRESH_LIMIT))
        number = cs.recorded_number(epic_rows, epic_of[br], br)
        if number is not None:
            n = int(number.lstrip("#"))
            it = next((x for x in items if x.get("number") == n), None)
            listed = it is not None
            if not listed:
                try:
                    it = gh_repo.pr_view(str(root), n)
                except gh_repo.GhStop as exc:
                    raise Fail(3, str(exc))
            bad = _recorded_mismatch(br, n, it)
            if bad:
                items = [x for x in items if x.get("number") != n]
                warns.append(RECORD_MISMATCH % (n, br, " · ".join(bad), a.roadmap, a.session, epic_of[br],
                                                a.roadmap, a.session, epic_of[br], n))
            elif not listed:
                items = list(items) + [it]
        fresh[br] = [_cache_row(br, it, when, a.session) for it in items] or [cs.no_pr_row(br, when, a.session)]

    def change(d):
        kept = [r for r in d["PR"] if r["브랜치"] not in fresh]
        d["PR"] = kept + [r for br in branches for r in fresh[br]]
    update(root, a.roadmap, a.session, change, skip)
    for w in warns:
        print("[spec-distill] " + w)
    print("PR 캐시: 브랜치 %d개 · PR %d개를 %s 에 채웠다"
          % (len(branches), sum(1 for v in fresh.values() for r in v if r["번호"] != cs.NO_PR), when))
    for w in uncounted:
        print("[spec-distill] " + w)
    return 3 if uncounted else 0


def c_pr_record(root, a) -> int:
    """번호로 물은 PR 의 head · 교차 · base 를 그 에픽의 브랜치와 대조한 뒤에만 `## 에픽 PR` 번호 줄과 `## PR` 캐시 줄을
    한 번에 쓴다. `--drop` 은 gh 없이 (에픽, 번호) 줄을 지운다."""
    a.session = session_or_fail(a.session)
    for line in gh_repo.env_notices():
        print("[spec-distill] " + line)
    ref = gh_repo.parse_pr_ref(a.pr)
    if ref is None:
        raise Fail(2, "PR 번호를 읽지 못했다: %r — PR URL 이나 숫자(예: --pr 123)를 준다" % a.pr)
    n, url = ref
    number = "#%d" % n
    if a.drop:
        gone = []

        def drop(d):
            gone.extend(r for r in d[cs.EPIC_PR] if r["에픽"] == a.epic and r["번호"] == number)
            d[cs.EPIC_PR] = [r for r in d[cs.EPIC_PR] if not (r["에픽"] == a.epic and r["번호"] == number)]
        update(root, a.roadmap, a.session, drop)
        if not gone:
            print("[spec-distill] 지울 번호 줄이 없다 — %s · %s" % (a.epic, number))
            return 1
        print("번호 줄을 지웠다 — %s · %s" % (a.epic, number))
        return 0
    need_holder(root, a.roadmap, a.session)
    load(root, a.roadmap)  # 깨진 기계 상태는 gh 를 부르기 전에 멈춘다
    if url is not None:
        try:
            origin = gh_repo.gh_slug(str(root))
        except gh_repo.GhStop as exc:
            raise Fail(3, str(exc))
        if (url[0].lower(), url[1].casefold(), url[2].casefold()) != \
                (origin[0].lower(), origin[1].casefold(), origin[2].casefold()):
            raise Fail(4, "PR URL 의 레포(%s)가 origin(%s)이 아니다 — 아무것도 적지 않았다"
                       % ("/".join(url), "/".join(origin)))
    branches = _branches_of(_counted_block(_status_with_copies(root, a.roadmap), a.epic))
    try:
        it = gh_repo.pr_view(str(root), n)
    except gh_repo.GhStop as exc:
        raise Fail(3, str(exc))
    try:
        _sha, base, why = repo_defaults.default_branch(str(root))
    except repo_defaults.SettingsError as exc:
        raise Fail(3, str(exc))
    if why:
        raise Fail(3, why)
    head = it.get("headRefName")
    bad = []
    if it.get("number") != n:
        bad.append("number: %d ≠ %s" % (n, it.get("number")))
    if head not in branches:
        bad.append("headRefName: %s 중 하나 ≠ %s" % (" · ".join(branches) or "브랜치 없음", head))
    if it.get("isCrossRepository") is not False:
        bad.append("isCrossRepository: false ≠ %s" % json.dumps(it.get("isCrossRepository")))
    if it.get("baseRefName") != base:
        bad.append("baseRefName: %s ≠ %s — 쌓인 PR 이면 바탕을 기본 브랜치로 바꾼 직후 다시 적는다"
                   % (base, it.get("baseRefName")))
    if bad:
        raise Fail(4, "PR %s 이 에픽 %s 와 맞지 않는다(%s) — 아무것도 적지 않았다" % (number, a.epic, " · ".join(bad)))
    when = now()
    cache = _cache_row(head, it, when, a.session)
    mine = {"에픽": a.epic, "브랜치": head, "번호": number, "적은 때": when, "쓴 세션": a.session}

    def change(d):
        rows = d[cs.EPIC_PR]
        at = next((i for i, r in enumerate(rows) if r["에픽"] == a.epic and r["브랜치"] == head), None)
        if at is None:
            rows.append(mine)
        else:
            rows[at] = mine
        d["PR"] = [r for r in d["PR"] if not (r["브랜치"] == head and r["번호"] in (number, cs.NO_PR))] + [cache]
    update(root, a.roadmap, a.session, change)
    print("번호를 적었다 — %s · %s · %s(PR 캐시 줄도 썼다)" % (a.epic, head, number))
    return 0


def _unread(spec: str, b: dict, why: str = "") -> str:
    return "셀 수 없음 — %s 을 %s 에서 읽지 못했다" % (spec, _ref(b)) + (" — " + why if why else "")


def c_audit(root, a) -> int:
    import check_bundle_coverage as cbc
    from roadmap_model import rulings_archived, section_body
    report = _status(root, a.roadmap)
    b = _block(report, a.epic)
    groups = []  # (머리, 항목 줄들, 셀 수 있는 후보 수, 셀 수 없는가)
    team = report.get("layout") == team_layout.LAYOUT_TEAM

    def add(label, items, count=None, bad=False):
        groups.append((label, items, len(items) if count is None else count, bad))
    reasons = [str(r) for r in report.get("unknown_reasons") or []]
    if reasons:
        add("상태 계산", reasons, 0, True)
    specs = b.get("specs") or []
    texts = {}
    if b.get("stage") == "알 수 없음":
        add("설계문서", ["셀 수 없음 — %s" % (b.get("reason") or "단계를 알 수 없다")], 0, True)
        specs = []
    for spec in specs:
        text, why = _team_doc(root, b, spec) if team else (_doc(root, b, spec), "")
        texts[spec] = text
        if text is None:
            for label in ("기각한 번호", "미룸") + (() if team else ("판정",)):
                add("%s(%s)" % (label, spec), [_unread(spec, b, why)], 0, True)
            continue
        label = "기각한 번호(%s)" % spec
        try:
            if section_body(text, cbc.TABLE_HEADING) is None:
                add(label, [])
            else:
                rows = [(ids, cell) for ids, verb, cell in cbc.table_rows(text) if verb.startswith("기각")]
                add(label, ["%s — %s" % (" · ".join(ids), cell) for ids, cell in rows],
                    sum(len(ids) for ids, _c in rows))
        except FormatError as exc:
            add(label, ["셀 수 없음 — %s" % exc], 0, True)
        try:
            add("미룸(%s)" % spec, ["%s → %s" % (it, recv) for it, _w, recv in cbc.deferred_rows(text)])
        except FormatError as exc:
            add("미룸(%s)" % spec, ["셀 수 없음 — %s" % exc], 0, True)
        if team:
            continue   # team 형식의 판정은 설계문서 절이 아니라 결과 파일에서 온다(아래)
        try:
            add("판정(%s)" % spec, rulings_archived(text) or [])
        except FormatError as exc:
            add("판정(%s)" % spec, ["셀 수 없음 — %s" % exc], 0, True)
    if team:
        import review_intents   # 판정 줄을 읽는 한 자리 — 통합 리뷰 묶음의 intents.md 와 같은 줄
        got, bad = review_intents.team_rulings(b)
        if got is not None:
            add(review_intents.RULINGS_HEAD, got, 0 if bad else len(got), bad)
    try:
        lines, notes = [], []
        for br, items, hit in _prs(root, b, _epic_rows(root, a.roadmap)):
            lines += [l for it in items for l in after_review_lines(str(it.get("body") or ""))]
            if hit:
                notes.append("%s PR 목록이 %d개 한도에 닿았다 — 더 있을 수 있다" % (br, PR_LIMIT))
        add("리뷰 뒤 반영", lines)
        if notes:
            add("리뷰 뒤 반영(셀 수 없음)", notes, 0, True)
    except Fail as exc:
        add("리뷰 뒤 반영", ["읽지 못함 — %s" % exc], 0, True)
    handoffs = report.get("handoffs")
    if handoffs is None:
        add("줄어든 넘김 의심", ["셀 수 없음 — 넘김 목록을 읽지 못했다"], 0, True)
    else:
        mine = None if any(texts.get(s) is None for s in specs) else "\n".join(texts[s] for s in specs)
        shrunk, cannot = [], []
        for h in handoffs:
            if h.get("receiver") != a.epic:
                continue
            tag = "%s/%s: %s" % (h.get("giver"), h.get("spec"), h.get("item"))
            if h.get("state") == "셀 수 없음":
                cannot.append("셀 수 없음 — %s (%s)" % (tag, h.get("basis")))
            elif mine is None:
                cannot.append("셀 수 없음 — %s (받는 쪽 설계문서를 읽지 못했다)" % tag)
            elif specs and not carried(str(h.get("item")), mine):  # 설계문서가 아직 없으면 줄어들 것도 없다
                shrunk.append("%s → %s" % (tag, a.epic))
        add("줄어든 넘김 의심", shrunk)
        if cannot:
            add("줄어든 넘김 의심(셀 수 없음)", cannot, 0, True)
    shown = 0
    for label, items, count, bad in groups:
        if count or bad:
            print("%s %s" % (label, "— 셀 수 없음" if bad else "%d개" % count))
            for it in items:
                print("  " + it)
            shown += 1
    if not shown:
        print("감사 후보 없음(읽은 곳 모두에서)")
    return 0


def c_review_pack(root, a) -> int:
    if not a.epic or not set(a.epic) <= NAME_CHARS or a.epic in (".", ".."):
        raise Fail(2, "에픽 이름은 영숫자 · . · _ · - 만 쓴다: %r" % a.epic)
    files, conflicts, warns, skipped = [], [], [], []
    blocks = _with_copy_branches(root, a.roadmap, _roadmap_blocks(root, a.roadmap), warns)
    try:
        tip, note = branch_tip.tip(root, a.branch)
    except branch_tip.TipError as exc:
        raise Fail(3, str(exc))
    if tip is None:
        raise Fail(3, "브랜치를 찾지 못했다: %s" % a.branch)
    if note:
        print(note)
    default_dir = (mpath(root, a.roadmap).parent if a.out else mdir_for_write(root, a.roadmap)) / REVIEW_PACK_DIR
    out = Path(a.out) if a.out else default_dir / ("%s-%s" % (a.epic, datetime.datetime.now().strftime("%Y%m%d%H%M%S")))
    try:
        out.mkdir(parents=True, exist_ok=False)
    except FileExistsError:
        raise Fail(2, "이미 있는 폴더다 — 새 폴더를 쓴다: %s" % out)
    except OSError as exc:
        raise Fail(3, "묶음 폴더를 만들지 못했다: %s (%s)" % (out, type(exc).__name__))

    def put(name, text):
        write_atomic(out / name, text)
        files.append(name)
    put("pr.diff", _pack_diff(root, tip, warns, "pr.diff"))
    for b in blocks:
        for br in b.get("branches") or []:
            if a.branch in (br, "origin/" + br):
                continue
            try:
                other, note = branch_tip.tip(root, br)
            except branch_tip.TipError as exc:
                skipped.append("%s(%s): %s — 충돌 미리 보기에서 빠짐" % (b["id"], br, exc))
                continue
            if note:
                warns.append(note)
            if other is None:
                skipped.append("%s(%s): 브랜치를 찾지 못했다(아직 안 만들었거나 받지 않음) — 충돌 미리 보기에서 빠짐"
                               % (b["id"], br))
                continue
            rc, _o, err = git(root, "merge-base", "--is-ancestor", other, DEFAULT_REF, env=dict(os.environ, LC_ALL="C"))
            entered = branch_tip.ancestor_answer(rc, err)
            if entered:
                continue  # 이미 기본 브랜치에 들어갔다
            if entered is None:
                warns.append("%s(%s) 가 기본 브랜치에 들어갔는지 읽지 못했다 — 열린 것으로 다룬다" % (b["id"], br))
            name = "open-%s-%s.diff" % (b["id"], br.replace("/", "_"))
            put(name, _pack_diff(root, other, warns, name))
            rc, mt, err = git(root, "-c", "core.quotePath=false", "merge-tree", "--write-tree", "--name-only", tip, other)
            if rc == 1:
                names = []
                for n in mt.splitlines()[1:]:
                    if not n.strip():
                        break  # 첫 빈 줄 뒤는 안내 글이다
                    names.append(n.strip())
                if names:
                    conflicts.append("%s(%s): %s" % (b["id"], br, " · ".join(names)))
                else:
                    conflicts.append("%s(%s): 미리 보기 실패 — 충돌 파일 이름을 읽지 못했다" % (b["id"], br))
                    warns.append("%s(%s) 충돌 파일 이름을 읽지 못했다" % (b["id"], br))
            elif rc != 0:
                conflicts.append("%s(%s): 미리 보기 실패 — %s" % (b["id"], br, err[-160:]))
                warns.append("%s(%s) 충돌 미리 보기를 만들지 못했다" % (b["id"], br))
    warns.extend(skipped)
    body = list(conflicts) + skipped
    if not conflicts:
        body.insert(0, "충돌 없음(미리 본 브랜치만)" if skipped else "충돌 없음")
    put("conflicts.txt", "\n".join(body) + "\n")
    try:
        lines = []
        epic_rows = _epic_rows(root, a.roadmap)
        for b in blocks:
            for br, items, hit in _prs(root, b, epic_rows):
                if hit:
                    note = "%s PR 목록이 %d개 한도에 닿았다 — 더 있을 수 있다" % (br, PR_LIMIT)
                    lines += ["(" + note + ")", ""]
                    warns.append(note)
                for it in items:
                    sec = handoff_section(str(it.get("body") or ""))
                    if sec:
                        lines += ["### %s %s #%s(%s)" % (b["id"], br, it.get("number"), it.get("state")), ""] + sec + [""]
        handoffs = "\n".join(lines) or "앞선 인계 절 없음"
    except Fail as exc:
        handoffs = "(%s)" % exc
        warns.append(str(exc))
    put("handoffs.md", handoffs + "\n")
    import review_intents  # 상태 계산을 끌어오므로 늦게 불러온다
    import roadmap_status
    try:
        intents, more = review_intents.build(_status(root, a.roadmap), a.epic, tip,
                                             lambda *args: git(root, "-c", "core.quotePath=false", *args,
                                                               env=dict(os.environ, LC_ALL="C")),
                                             roadmap_status.Git(str(root)).without_links())
        warns.extend(more)
    except Fail as exc:
        intents, more = review_intents.uncountable(exc)
        warns.extend(more)
    put("intents.md", intents)
    readme = ["이 폴더는 통합 리뷰 묶음이다 — %s 의 %s" % (a.epic, a.branch),
              "합친 사본: %s" % (a.merged or "(넘기지 않았다)"),
              "pr.diff — 기본 브랜치에서 갈라진 뒤 이 브랜치의 diff",
              "open-<에픽>-<브랜치>.diff — 아직 기본 브랜치에 안 들어간 다른 에픽 브랜치의 diff",
              "conflicts.txt — 이 브랜치와 열린 다른 브랜치를 합칠 때 충돌할 파일(git merge-tree)",
              "handoffs.md — 앞선 PR 들의 `## 통합 리뷰 인계` 절",
              "intents.md — 이 PR 과 함께 진행된 다른 에픽들의 설계문서 전문(머지됨 · 끝남 · 열림 · %s 표시)"
              % review_intents.UNVERIFIED] + skipped
    put("README.txt", "\n".join(readme) + "\n")
    print(out)
    for f in files:
        print("  " + f)
    for w in warns:
        print("경고: " + w)
    try:
        inside = out.resolve().parent == default_dir.resolve()
    except OSError:
        inside = False
    if not inside:
        print("이 묶음은 리더의 review 폴더 밖에 있다 — `ledger cleanup` 이 지우지 않는다")
    return 0


def c_worktree_path(root, a) -> int:
    if not a.name or not set(a.name) <= NAME_CHARS or a.name in (".", ".."):
        raise Fail(2, "worktree 이름은 영숫자 · . · _ · - 만 쓴다: %r" % a.name)
    main_checkout = Path(worktrees(root)[0]["path"])
    print(main_checkout / repo_defaults.WORKTREE_HOME / a.name)
    return 0


def _resource_name(name: str) -> None:
    if not name or not set(name) <= NAME_CHARS or name in (".", ".."):
        raise Fail(2, "자원 이름은 영숫자 · . · _ · - 만 쓴다: %r" % name)


def _resource_place(root, roadmap: str, kind: str, name: str) -> Path:
    """이름 · 링크 검사를 지난 자원 폴더 자리 `<기계 상태 폴더>/files/<종류>/<이름>` — 폴더를 만들지는 않는다."""
    _resource_name(name)
    mdir = mdir_for_write(root, roadmap)
    base = mdir / FILES_DIR / kind
    out = base / name
    for p in (mdir, mdir / FILES_DIR, base, out):
        if p.is_symlink():
            raise Fail(3, "자원 폴더 경로에 심볼릭 링크가 있다 — 만들지 않는다: %s" % p)
    return out


def _resource_mkdir(out: Path, exist_ok: bool) -> None:
    """자원 폴더를 만든다 — Fail 이면 만들지 못한 것이다. exist_ok 가 아닌데 이미 있으면 FileExistsError 를 그대로 낸다."""
    try:
        out.mkdir(parents=True, exist_ok=exist_ok)
    except OSError as exc:
        if isinstance(exc, FileExistsError) and not exist_ok:
            raise
        raise Fail(3, "자원 폴더를 만들지 못했다: %s (%s)" % (out, type(exc).__name__))


def _confirm_made(root, roadmap: str, out: Path) -> None:
    """만든 폴더가 `cleanup` 이 치우는 자리에 있나 — 만드는 사이에 가는 길이 링크로 바뀌었을 수 있다."""
    try:
        kind = disposable_kind(root, roadmap, out)
    except Exception as exc:
        raise Fail(3, "만든 폴더의 자리를 확인하지 못했다(%s): %s" % (_why(exc), out))
    if kind != "file":
        raise Fail(3, "만든 폴더가 자원 폴더 자리가 아니다: %s" % out)


def resource_dir(root, roadmap: str, kind: str, name: str) -> Path:
    """기계 상태 자원 폴더 `<기계 상태 폴더>/files/<종류>/<이름>` 을 만들고 그 경로를 낸다 — `cleanup` 이 확인 없이 치우는 자리."""
    out = _resource_place(root, roadmap, kind, name)
    _resource_mkdir(out, exist_ok=True)
    _confirm_made(root, roadmap, out)
    return out


SCREEN_MAX_BYTES = 16000   # 화면에 낼 글 전체의 UTF-8 바이트 한도 — 31.9KB 를 낸 명령에서 모델에게 앞 2KB 만 보였다. 그 절반이다
REPORT_FILE = "report.txt"
REPORT_AT = "전문은 이 파일에 있다: %s"


def spill(root, roadmap: str, name: str, lines: list, screen: Optional[list] = None, head: Iterable = ()) -> Optional[Path]:
    """화면에 낼 글이 한도 안이면 None, 넘으면 자원 폴더 `report/<name>` 의 `report.txt` 에 `lines` 전문을 쓰고 그 경로(있던 보고는 새 글로 바꾼다).
    화면에 나가는 줄이 `lines` 와 다르면(앞말 · 알림이 붙는다) `screen` 으로 준다 — 한도는 그것으로 잰다. `head` 는 파일 맨 위에만 적는다.
    글은 받은 그대로다 — 남의 글을 보이는 글자로 바꾸는 것은 부르는 쪽이다. 쓰지 못하면 Fail(3)."""
    shown = "\n".join(lines if screen is None else screen) + "\n"
    if len(shown.encode("utf-8", "replace")) <= SCREEN_MAX_BYTES:
        return None
    path = resource_dir(root, roadmap, "report", name) / REPORT_FILE
    try:
        write_atomic(path, "\n".join([*head, *lines]) + "\n")
    except OSError as exc:
        raise Fail(3, "보고 파일을 쓰지 못했다: %s (%s)" % (path, type(exc).__name__))
    return path


def _why(exc: Exception) -> str:
    """실패의 까닭 한 줄 — 이 명령을 다시 돌리라는 말은 뺀다(`LedgerBusy.why` · `branch_tip.cause`)."""
    if isinstance(exc, LedgerBusy):
        text = exc.why
    elif isinstance(exc, Fail):
        text = branch_tip.cause(exc.args[0])
    else:
        text = str(exc) if isinstance(exc, (cs.MachineError, resume_notice.Unread)) else "%s: %s" % (type(exc).__name__, exc)
    return " ".join(text.splitlines())


def _change_resources(root, a, change) -> None:
    """`resource-dir` 의 `## 자원` 쓰기 — 그 명령의 표준 출력은 경로 한 줄이라 쓰기가 내는 줄은 표준 오류로 돌린다."""
    with contextlib.redirect_stdout(sys.stderr):
        update(root, a.roadmap, session_or_fail(a.session), lambda d: change(d[RESOURCES]))


def _record_tmp(root, a, path: Path) -> Optional[str]:
    """임시 폴더의 자원 줄을 적는다 — 적었으면 None, 적지 못했으면 까닭. 어떤 실패도 폴더 만들기를 막지 않는다."""
    try:
        row = {"종류": "tmp", "경로": str(path), "에픽": (a.epic or "").strip() or "-",
               "용도": (a.purpose or "").strip() or "-", "만든 때": now()}
        for column, value in row.items():
            _one_line(value, column)   # 쓰기가 받아 주면 그 줄이 갈라져 장부가 읽히지 않는다
        _change_resources(root, a, lambda rows: rows.append(row))
    except Exception as exc:
        return _why(exc)
    return None


def _unrecord_tmp(root, a, path: Path) -> None:
    """방금 적은 줄 하나를 뺀다 — 경로가 같은 마지막 줄만이다(같은 경로의 앞 줄은 먼저 있던 폴더의 것이다)."""
    def change(rows):
        at = [i for i, r in enumerate(rows) if r["경로"] == str(path)]
        if at:   # 그 사이에 누가 뺐으면 뺄 것이 없다
            del rows[at[-1]]
    try:
        _change_resources(root, a, change)
    except Exception as exc:
        print("[spec-distill] 만들지 못한 폴더의 자원 줄을 빼지 못했다 — %s: %s" % (_why(exc), path), file=sys.stderr)


def _new_tmp_dir(root, a) -> Path:
    """부를 때마다 새 임시 폴더 `<이름>-<겹치지 않는 값>`. 먼저 적고 만든다 — 사이에 끊기면 없는 폴더의 줄만 남는다.
    적은 줄은 폴더를 만들지 못했을 때만 도로 뺀다 — 폴더가 생겼으면 그 줄이 폴더를 찾을 실마리다."""
    _resource_name(a.name)
    for _draw in range(TMP_DRAWS):
        out = _resource_place(root, a.roadmap, "tmp", "%s-%s" % (a.name, secrets.token_hex(8)))
        unrecorded = _record_tmp(root, a, out)
        try:
            _resource_mkdir(out, exist_ok=False)
        except (FileExistsError, Fail) as exc:
            if unrecorded is None:
                _unrecord_tmp(root, a, out)
            if isinstance(exc, FileExistsError):
                continue
            raise
        if unrecorded is not None:
            print("[spec-distill] 임시 폴더를 `## 자원` 에 적지 못했다 — %s: %s" % (unrecorded, out), file=sys.stderr)
        _confirm_made(root, a.roadmap, out)
        return out
    raise Fail(3, "자원 폴더를 만들지 못했다 — 새 이름 %d개가 모두 이미 있었다: %s" % (TMP_DRAWS, a.name))


def c_resource_dir(root, a) -> int:
    """`tmp` 는 새 폴더를 만들어 스스로 적는다. `relay` · `report` 는 같은 이름이면 같은 폴더이고 적지 않는다."""
    print(_new_tmp_dir(root, a) if a.kind == "tmp" else resource_dir(root, a.roadmap, a.kind, a.name))
    return 0


def c_suite_lock(root, a) -> int:
    """공유 스위트 잠금 경로(첫 줄)와 지금 주인 · 잡은 시각(둘째 줄). 경로는 하위에게 보내는 글에 싣는다."""
    lock = suite_lock.lock_path(mpath(root, a.roadmap).parent)
    print(lock)
    print(suite_lock.describe(lock))
    return 0


PROGRESS_TAIL = 120


def c_progress(root, a) -> int:
    """실행 원장마다 마지막으로 고친 시각과 마지막 줄 — 멈춤 판단의 근거(완료 표시만으로 멈춤을 단정하지 않는다)."""
    rows = load(root, a.roadmap)["실행 원장"]
    print("기준 %s" % datetime.datetime.now().strftime("%H:%M"))
    for r in rows:
        head = "%s · %s" % (r["에픽"], r["계획"])
        path = Path(r["원장"])
        try:
            mtime = path.stat().st_mtime
            lines = [l.strip() for l in path.read_text(encoding="utf-8").splitlines() if l.strip()]
        except (OSError, UnicodeDecodeError) as exc:
            print("%s · 원장을 읽지 못했다(%s · %s)" % (head, path, type(exc).__name__))
            continue
        ago = int((time.time() - mtime) // 60)
        last = lines[-1][:PROGRESS_TAIL] if lines else "(빈 원장)"
        print("%s · 마지막 고침 %s(%d분 전) · %s" % (
            head, datetime.datetime.fromtimestamp(mtime).strftime("%Y-%m-%d %H:%M"), ago, last))
    if not rows:
        print("실행 원장 없음")
    return 0


def c_version(root, a) -> int:
    rc, msg = version_report(root, Path(a.plugin_json))
    print(msg)
    return rc


def _rs(p):
    p.add_argument("--roadmap", required=True)
    p.add_argument("--session", default=None)


def _cleanup_target(p):
    g = p.add_mutually_exclusive_group(required=True)
    for name in ("--path", "--epic", "--agent"):
        g.add_argument(name)
    p.add_argument("--unlock", action="store_true")
    p.add_argument("--abandon", action="store_true")


def _rows(p):
    _rs(p)
    p.add_argument("--section", required=True)


def _deferred(p):
    for name in ("--spec", "--giver", "--item"):
        p.add_argument(name, required=True)


COMMANDS = {
    "roadmaps": (c_roadmaps, lambda p: None),
    "claim": (c_claim, _rs),
    "takeover": (c_takeover, _rs),
    "release": (c_release, _rs),
    "add": (c_add, lambda p: (_rows(p), p.add_argument("--cells", required=True), p.add_argument("--tmp"))),
    "drop": (c_drop, lambda p: (_rows(p), p.add_argument("--where", required=True, action="append"))),
    "resources": (c_resources, lambda p: p.add_argument("--roadmap", required=True)),
    "cleanup-check": (c_cleanup_check, lambda p: (p.add_argument("--path", required=True),
                                                  p.add_argument("--roadmap", default=None))),
    "cleanup": (c_cleanup, lambda p: (_rs(p), _cleanup_target(p))),
    "orphans": (c_orphans, lambda p: p.add_argument("--roadmap", required=True)),
    "ask-head": (c_ask_head, lambda p: (p.add_argument("--human", required=True), p.add_argument("--roadmap", required=True),
                                        p.add_argument("--job", required=True), p.add_argument("--plan"))),
    "record": (c_record, lambda p: (p.add_argument("--spec"), p.add_argument("--line"),
                                    p.add_argument("--approval", action="store_true"), p.add_argument("--date"),
                                    p.add_argument("--choice"), p.add_argument("--human"), p.add_argument("--roadmap"),
                                    p.add_argument("--job"), p.add_argument("--plan"), p.add_argument("--gate"))),
    "defer-answer": (c_defer_answer, lambda p: (_deferred(p), p.add_argument("--to", required=True,
                                                                             choices=(RECEIVER_DROP, RECEIVER_NEW)),
                                                p.add_argument("--bundle"), p.add_argument("--date", required=True),
                                                p.add_argument("--choice", required=True), p.add_argument("--roadmap"))),
    "handoff-confirm": (c_handoff_confirm, lambda p: (_deferred(p), p.add_argument("--giver-spec", required=True),
                                                      p.add_argument("--basis", required=True), p.add_argument("--roadmap"))),
    "finish-check": (c_finish_check, lambda p: p.add_argument("--roadmap", required=True)),
    "human-check": (c_human_check, lambda p: (p.add_argument("--roadmap", required=True), p.add_argument("--job", required=True))),
    "rulings": (c_rulings, lambda p: (p.add_argument("--report", required=True),
                                      p.add_argument("--ledger", action="append"), p.add_argument("--out"))),
    "write-sections": (c_write_sections, lambda p: (p.add_argument("--spec", required=True),
                                                    p.add_argument("--plan", required=True),
                                                    p.add_argument("--rulings", required=True),
                                                    p.add_argument("--impl-line", required=True),
                                                    p.add_argument("--counts", required=True))),
    "flush": (c_flush, lambda p: (_rs(p), p.add_argument("--epic", required=True), p.add_argument("--spec", required=True))),
    "pending": (c_pending, lambda p: (p.add_argument("--roadmap", required=True), p.add_argument("--epic"))),
    "live-agent": (c_live_agent, lambda p: (p.add_argument("--roadmap", required=True), p.add_argument("--epic", required=True),
                                            p.add_argument("--work", required=True))),
    "pr-refresh": (c_pr_refresh, lambda p: (_rs(p), p.add_argument("--epic"), p.add_argument("--reset", action="store_true"))),
    "pr-record": (c_pr_record, lambda p: (_rs(p), p.add_argument("--epic", required=True), p.add_argument("--pr", required=True),
                                          p.add_argument("--drop", action="store_true"))),
    "pr-handoffs": (c_pr_handoffs, lambda p: (p.add_argument("--roadmap", required=True), p.add_argument("--epic", required=True))),
    "audit": (c_audit, lambda p: (p.add_argument("--roadmap", required=True), p.add_argument("--epic", required=True))),
    "review-pack": (c_review_pack, lambda p: (p.add_argument("--roadmap", required=True), p.add_argument("--epic", required=True),
                                              p.add_argument("--branch", required=True), p.add_argument("--merged"),
                                              p.add_argument("--out"))),
    "worktree-path": (c_worktree_path, lambda p: p.add_argument("--name", required=True)),
    "resource-dir": (c_resource_dir, lambda p: (_rs(p), p.add_argument("--kind", required=True, choices=FILE_KINDS),
                                                p.add_argument("--name", required=True), p.add_argument("--epic"),
                                                p.add_argument("--purpose"))),
    "version": (c_version, lambda p: p.add_argument("--plugin-json", required=True)),
    "suite-lock": (c_suite_lock, lambda p: p.add_argument("--roadmap", required=True)),
    "progress": (c_progress, lambda p: p.add_argument("--roadmap", required=True)),
}


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="conductor_ledger.py", description="리더 기록 · 자원 · 감사")
    ap.add_argument("--root")
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name, (_fn, define) in COMMANDS.items():
        define(sub.add_parser(name))
    a = ap.parse_args(argv)
    try:
        root = Path(a.root) if a.root else top()
        try:
            return COMMANDS[a.cmd][0](root, a)
        except Exception:
            _tell(getattr(a, "seat_notes", ()))   # 이미 받아 온 브랜치 · 확인하지 못한 원격은 실패로 끝나도 말한다
            raise
    except Fail as exc:
        print("[spec-distill] %s" % exc)
        return exc.rc
    except cs.MachineError as exc:
        print("[spec-distill] %s" % exc)
        return 3
    except Exception as exc:   # 파이썬 기본 rc 1 은 「없음/아님」 으로 읽힌다(live-agent 면 같은 agent 를 또 보낸다) — 검사 불가다
        _to_stderr(traceback.format_exc())
        print("[spec-distill] 내부 오류로 판정하지 못했다(%s: %s) — 이 줄을 그대로 알린다" % (type(exc).__name__, exc))
        return 3


if __name__ == "__main__":
    sys.exit(main())
