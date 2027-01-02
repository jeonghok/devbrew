#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""merge_check.py — 머지 전 스위트 대조(R5 AC18).

합친 사본(origin 기본 브랜치 + 에픽 브랜치)과 기준선 사본(origin 기본 브랜치)을 일회용 worktree 로 만들고,
그 레포의 스위트를 두 사본에서 돌려 실패를 단위와 «이름» 으로 대조한다. 동시 실행은 하위 agent 의 전체 스위트 ·
quality-gates 의 차등 테스트와 같은 공유 스위트 잠금(`suite_lock.py` — 기계 상태 자원 폴더의 `suite-lock`)으로 막는다.

명령줄:
  merge_check.py run --roadmap <로드맵 레포 상대경로> --branch <브랜치|origin/브랜치> [--keep-merged] [--no-fetch] [--wait <초>] [--root <레포>]
                    [--test-command <명령>] [--test-failure-pattern <정규식>] [--result <레포 상대경로>] [--tested <커밋 40자>]

`--tested` 는 여러 브랜치를 이미 합쳐 둔 커밋이다. 주면 새로 합치지 않고 그 커밋을 합친 사본으로 쓴다. 지금 기본 브랜치 끝과
`--branch` 의 끝이 그 커밋에 들어 있어야 한다 — 아니거나 확인하지 못하면 검사 불가다.

무엇을 돌리나: 해결자(`repo_defaults.resolve`)가 낸 `test_command` 가 있으면 그것 — 실패 이름은 `test_failure_pattern`
(정규식, 묶음이 있으면 첫 묶음) 또는 알려진 모양. 해결자는 기본 브랜치의 로드맵 · 레포 설정 파일 순으로 찾고 출처를 함께
낸다 — 설정이 깨졌으면 검사 불가다. 기계 상태 파일은 읽지 않는다(검사받는 하위 agent 도 쓸 수 있다).
`--result` 로 받은 구현 결과 파일도 검사받는 쪽이 쓴 파일이다 — 알림에만 쓰고 판정에 쓰지 않는다. 종료 코드 6 에
리더가 사용자에게 물어 얻은 답은 `--test-command` · `--test-failure-pattern` 으로 그 호출에만 넘긴다 — 출처는 「이 호출의
인자(사용자 답)」 이고 설정 값보다 앞서며, 레포 설정 파일에 올리자고 알린다. 값이 없으면 이
폴더의 공유본 링크로 러너 탐지 · 배정 · 단위 실행 · 귀속을 하고, 양쪽 다 빨간 단위는 그 단위의 러너 출력에서 그
러너의 실패 모양으로만 이름을 뽑아 대조한다(모양을 모르는 러너는 단위 수준만).
테스트 명령은 한 바퀴다 — 합친 사본을 먼저 돌고, 깨끗하면(종료 코드 0 · 실패 이름 없음) 기준 사본을 돌지 않는다. 실패 이름이
있으면 그 목록(`SUITE_ONLY_FAILED_FILE`)을 건네 기준 사본을 돌고, 이름을 뽑지 못했으면 기준 사본을 전부 돈다. 정규식이 없으면,
종료 코드가 0 이어도 이름으로 읽지 못한 `FAIL:` 줄이 있을 때 기준 사본을 돈다(실패가 0 이라는 집계 줄은 뺀다).
테스트에 주는 TMPDIR 은 git 작업 트리 밖에 사본마다 하나씩 만들고(링크를 푼 경로) 대조가 끝나면 지운다 — 그런 자리가
없으면 알리고 실행 폴더 안을 쓴다.

종료 코드: 0 새 실패 없음 · 1 새 실패 있음 · 3 검사 불가 · 4 새 실패는 없으나 이름 대조 불가 단위나 줄이 있다 ·
5 공유 잠금이 잡혀 있다(다른 스위트가 도는 중이거나, 주인이 살았는지 모른다) · 6 테스트 명령을 모른다(사용자에게 묻는다) · 7 스위트 대조 없음(테스트 없음).

본 실패 알림: `--result <레포 상대경로>` 를 주면 `--branch` 의 끝 커밋에서 그 파일을 읽어(작업 폴더의 파일이 아니다)
담당자가 적은 「본 실패」 이름 가운데 보고가 보이는 실패 줄 항목이 가리키는 이름(탐지 경로는 `<단위>: ` 를 뗀 이름)과
글자가 같지 않은 이름을 `판정:` 줄 바로 위에 알린다. 읽지 못하거나 풀다 멈추면 견주지 못했다고 사유와 함께 알린다. 어느 쪽이든 판정 줄 · 종료 코드는 주지 않았을 때와 같다.

실패 출력: 작업 폴더는 대조가 끝나면 지워져 실패한 테스트의 출력도 함께 사라진다. 그래서 실패가 있던 쪽의 출력 전체를
`merge-check/failed-output/<실행 이름>-<merged|base>.txt` 에 남기고, 그 경로를 `판정:` 줄 위에 알린다. 최근 대조
5번 몫만 둔다. 작업 폴더 정리와 orphans 정리가 지우지 않는 자리다. 남기지 못해도 판정은 그대로다.

알림: 테스트 명령(test_command)이 낸 줄 가운데 `알림: ` 으로 시작하는 줄을 `- 알림(<사본>): <글>` 로 `판정:` 줄 위에 옮긴다.
알림이 있으면 통과한 쪽의 출력도 같은 자리에 남긴다. 판정과 종료 코드에는 쓰지 않는다.
"""
from __future__ import annotations

import argparse
import datetime
import json
import os
import re
import shutil
import signal
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import branch_tip as branch_tip_mod  # noqa: E402
import conductor_state as cs  # noqa: E402
import owner_record  # noqa: E402
import repo_defaults  # noqa: E402
import suite_lock  # noqa: E402
import team_files  # noqa: E402
from roadmap_model import DEFAULT_REF, NO_DEFAULT  # noqa: E402
from state_path import StateRootError, ensure_state_root, state_root  # noqa: E402

SELECT = HERE / "run-test-selection.sh"
DIFF = HERE / "diff-test-results.py"
SCOPE = HERE / "compute-test-scope-candidates.sh"
# pytest 가 요약 줄에 적는 이름 — `<파일>::<이름>[<매개변수>]` 이거나 `.py` 파일이고, 뒤에 ` - <사유>` 가 붙을 수 있다. 파일과 매개변수에는
# 빈칸도 ` - ` 도 들 수 있어, `::` 뒤에서는 대괄호 밖의 첫 ` - ` 까지가 이름이다. 끝을 정하지 못하면 줄 끝까지 읽는다
PYTEST_NAME = r"\S.*?(?:\.\w+::(?:[^\[\n]*?(?:\[.*?\])?(?= - |$)|.*)|\.py(?= - |$))"
KNOWN_SHAPES = (
    # 그 꼴이 아닌 줄은 첫 낱말만 읽는다 — `ERROR` 로 시작하는 로그의 시각 같은 글이 이름에 들면 실행마다 다른 이름이 된다
    ("pytest", re.compile(r"^(?:FAILED|ERROR) (?!\()(%s|\S+)" % PYTEST_NAME, re.M)),
    ("unittest", re.compile(r"^(?:FAIL|ERROR): (\S+ \([^()\s]*\).*)$", re.M)),
    ("tap", re.compile(r"^\s*not ok \d+ - (.+)$", re.M)),
    ("✗ 표시", re.compile(r"^\s*✗ (.+)$", re.M)),
)
# 탐지 경로의 러너별 실패 모양 — 다른 러너의 모양(예: 셸 출력의 `ERROR:` 진단 줄)이 이름 집합을 가로채지 않게 한다.
# 여기 없는 러너는 이름을 뽑지 않는다(「이름 대조 불가 — 단위 수준만」).
RUNNER_SHAPES = {
    "pytest": (KNOWN_SHAPES[0],),
    "unittest": (KNOWN_SHAPES[1],),
    "shell": (("✗ · FAIL: 표시", re.compile(r"^\s*(?:✗|FAIL:) (.+)$", re.M)), KNOWN_SHAPES[2]),
}
# 실패를 알리는 꼴의 줄 — 위 모양이 이름으로 읽지 못한 것을 말없이 버리지 않으려고 본다(unread_lines). `FAIL:` 은 들여쓴 줄도 본다.
# 실패가 0 이라는 집계(`FAIL: 0` · `FAIL: 0 / 12`)는 실패를 알리지 않는다 — 「12개 중 0개 통과」 의 뜻일 수도 있어 뺀 줄을 보인다(zero_tallies)
_ZERO = r"[ \t]*0+(?:[ \t]*/[ \t]*\d+)?[ \t]*$"
FAILURE_LINE = re.compile(r"^(?:[ \t]*FAIL|ERROR): (?!%s).*\S" % _ZERO, re.M)
ZERO_TALLY = re.compile(r"^(?:[ \t]*FAIL|ERROR): %s" % _ZERO, re.M)
# 줄 머리 · 끝의 진행 표시(`[ 50%]` · pytest-xdist 의 `[gw0]`)
PROGRESS = r"(?:\[(?:[ \t]*\d+%|gw\d+)\][ \t]*)*"
NEW, FIXED = ("NEW_REGRESSION", "NEW_TEST_RED"), ("FIXED",)
ARG_LABEL = "이 호출의 인자(사용자 답)"
# 기준 사본의 부분 실행에만 건네는 실패 목록 — 실행 폴더의 파일, 합친 쪽 이름을 정렬해 한 줄에 하나(utf-8)
ONLY_FAILED_ENV = "SUITE_ONLY_FAILED_FILE"
ONLY_FAILED_FILE = "only-failed.txt"
# 머리 줄 「스위트 대조 — <브랜치>(<커밋>) 를 기본 브랜치 <이름>(<커밋>) 에 합친 사본(<커밋>)」 뒤의 꼬리 — 기준 사본을 어떻게 돌렸나
HEAD_TAILS = {
    "detected": "과 기본 브랜치 사본을 돌렸다",
    "skipped": "을 돌렸다 — 기본 브랜치 사본은 돌리지 않았다",
    "listed": "을 돌렸고 기본 브랜치 사본은 합친 사본의 실패 목록(%s)을 건네 돌렸다" % ONLY_FAILED_ENV,
    "full": "과 기본 브랜치 사본을 돌렸다 — 기본 브랜치 사본은 목록 없이 전부 돌렸다",
}
SIDES = ("base", "merged")
FAILED_OUTPUT_DIR = "failed-output"   # merge-check 폴더 안 — 작업 폴더(run-*) 밖이라 대조가 끝나도 남는다
OUTPUT_KEEP_RUNS = 5
SIDE_LABELS = {"merged": "합친 사본", "base": "기본 브랜치 사본"}
OUTPUT_FILE_RE = re.compile(r"^(run-.+)-(merged|base)\.txt$")
SEEN_UNSHOWN = ("- 알림: 담당자가 결과 파일에 적은 실패 가운데 이 대조의 실패 항목과 글자가 같지 않은 이름 %d개: %s"
                " — 담당자가 적은 글이고, 기계는 글자만 견줬다(줄여 적은 이름은 위 실패 줄에 있어도 여기 든다)")
SEEN_UNREAD = "- 알림: 결과 파일을 읽지 못해 담당자가 본 실패를 이 대조와 견주지 못했다: %s — %s"
SEEN_NAMELESS = "- 알림: %s — 그 줄은 이 대조와 견주지 못했다" % team_files.SEEN_UNREAD
_COMMIT_RE = re.compile(r"[0-9a-f]{40}")
FAIL_KEYS = ("new", "fixed", "both", "unit_only")   # 대조의 실패 줄 — 이 브랜치에만 · 기본 브랜치에만 · 양쪽 다 · 이름 대조 불가
TMP_FALLBACK_NOTE = ("[spec-distill] git 작업 트리 밖 임시 폴더를 찾지 못해 실행 폴더 안을 쓴다 — "
                     "임시 폴더가 git 밖이라고 가정한 테스트가 다르게 돌 수 있다")


class Stop(Exception):
    def __init__(self, rc: int, msg: str):
        super().__init__(msg)
        self.rc = rc


def git(cwd, *args, env=None):
    p = subprocess.run(["git", *args], cwd=str(cwd), env=env, capture_output=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def pattern_error(pattern: str):
    """`test_failure_pattern` 이 컴파일되지 않으면 그 `re.error` 글, 되면 None. `run` 이 부른다."""
    try:
        re.compile(pattern, re.M)
    except re.error as exc:
        return str(exc)
    return None


def names_in(text: str, pattern=None, shapes=None):
    """(실패 이름 집합, 쓴 모양). 모양이 하나도 안 맞으면 (빈 집합, None) — 「이름 대조 불가」 의 근거다.

    pattern 이 있으면 그것만, 없으면 모양들(shapes — 러너별 모양, 주지 않으면 알려진 모양 전부)이 뽑은 이름의 합집합 —
    한 출력에 꼴이 섞여도(이미 있던 pytest 실패 옆의 새 ✗ 실패) 첫 꼴만 세지 않는다."""
    if not pattern:
        shapes = KNOWN_SHAPES if shapes is None else shapes
        found, labels = set(), []
        for label, rx in shapes:
            got = set((m.group(1) if rx.groups else m.group(0)).strip() for m in rx.finditer(text))
            if got:
                found |= got
                labels.append(label)
        return found, (" · ".join(labels) if labels else None)
    rx = re.compile(pattern, re.M)
    found = set((m.group(1) if rx.groups else m.group(0)).strip() for m in rx.finditer(text))
    return found, ("test_failure_pattern" if found else None)


def neutral(text: str, tree: Path, tmp: Path) -> str:
    """사본 · 임시 폴더 경로를 자리표시로 — 두 사본에서 같은 실패가 경로 글자 때문에 새 실패 · 고쳐짐으로 갈리지 않게 한다."""
    for path, mark in ((tmp, "<tmp>"), (tree, "<tree>")):
        for p in sorted({str(path), os.path.realpath(str(path))}, key=len, reverse=True):
            text = text.replace(p, mark)
    return text


def side_names(text: str, tree: Path, tmp: Path, pattern=None, shapes=None):
    """(이름 집합, 쓴 모양) — 이름은 원래 출력에서 뽑고(정규식이 경로 글자를 기대할 수 있다) 뽑은 이름 안의 경로만 자리표시로 바꾼다."""
    names, shape = names_in(text, pattern, shapes)
    return {neutral(n, tree, tmp) for n in names}, shape


def unread_lines(side, other, shapes=None) -> list:
    """side 의 `FAIL:` · `ERROR:` 줄 가운데 모양들이 이름으로 읽지 못했고 other 의 출력에 같은 줄이 없는 것 — 경로는 자리표시로
    바꿔 견준다. side · other 는 (출력, 사본, 임시 폴더). 이름이 읽힌 다른 실패 옆에서 새 실패가 말없이 빠지지 않게 한다."""
    text, tree, tmp = side
    seen = {ln.rstrip() for ln in neutral(*other).split("\n")}
    lines = (m.group(0) for m in FAILURE_LINE.finditer(text))
    return sorted({neutral(ln, tree, tmp).rstrip() for ln in lines if not names_in(ln, shapes=shapes)[0]} - seen)


def zero_tallies(side, other) -> list:
    """side 의 실패 0 집계 줄 가운데 other 의 출력에 없는 것. side · other 는 (출력, 사본, 임시 폴더)."""
    seen = {ln.strip() for ln in neutral(*other).split("\n")}
    return sorted({m.group(0).strip() for m in ZERO_TALLY.finditer(side[0])} - seen)


def note_tallies(res: dict, lines: list) -> None:
    if lines:
        res["notes"].append("실패가 0 이라는 집계로 보고 판정에 쓰지 않은 줄: %s" % " · ".join(lines))


def failed_line(name: str):
    """그 이름의 결과 자리에 실패 낱말이 있는 줄의 모양 — 낱말이 줄 머리에 있고 바로 다음이 이름이거나, 이름 바로 뒤에 낱말이 오고 줄이 끝난다
    (이때 이름 앞의 다른 낱말은 가리지 않는다 — `case a FAILED`).
    이름 뒤가 줄 끝이나 ` - <사유>` 가 아니면 더 긴 다른 이름일 수 있어 치지 않는다. `::` 를 든 이름은
    `FAIL` 뒤에서 빈칸 뒤의 글도 사유로 본다(빈칸이 든 매개변수 이름과는 가르지 못한다). `ERROR` 는 로그와 안내의 머리이기도 해서(`ERROR: <이름> not found`) 그렇게 보지 않는다."""
    n, end = re.escape(name), r"(?:$|[ \t]+- %s)"
    reason = end % (r"|:?[ \t]" if "::" in name else "")
    end = end % ""
    return re.compile(r"[ \t]*%s(?:(?:(?:FAIL|FAILED|FAILURE):?[ \t]+|✗[ \t]*|not ok \d+ (?:- )?)%s%s|ERROR:?[ \t]+%s%s"
                      r"|[\w \t]*(?<!\S)%s(?:[ \t]+(?:\.\.\.|-)|:)?[ \t]+(?:FAIL|FAILED|FAILURE|ERROR|✗|not ok)[ \t]*%s$)"
                      % (PROGRESS, n, reason, n, end, n, PROGRESS))


def fresh_names(names, other) -> tuple:
    """(새 실패로 셀 이름, other 의 출력에도 실패했다는 줄이 있는 이름) — other 가 실패했는데 이름을 하나도 읽지 못했을 때 쓴다.
    other 는 (출력, 사본, 임시 폴더). 실패했다는 줄은 failed_line 이 정한다. 그 꼴에 맞는 줄이 없는 이름은 새 실패로 센다."""
    lines, seen = [ln.rstrip() for ln in neutral(*other).split("\n")], set()
    for name in names:
        rx = failed_line(name)
        if any(name in ln and rx.match(ln) for ln in lines):
            seen.add(name)
    return sorted(set(names) - seen), sorted(seen)


BASE_NAMELESS = "기본 브랜치 사본도 실패했으나 그 이름을 뽑지 못했다"
MAYBE_OLD = "(새 실패로 센 이름이 기본 브랜치에서도 실패했는지는 확인하지 못했다)"
SEEN_IN_BASE = "새 실패인지 모른다(기본 브랜치 사본의 출력에도 이 이름이 실패했다는 줄이 있다)"


def add_unread(res: dict, unit: str, lines: list) -> None:
    """합친 사본에만 있는 읽지 못한 줄을 「이름 대조 불가」 에 넣는다 — 새 실패로 세지 않는다. 본 실패는 줄 머리를 뗀 글과 견준다."""
    for line in lines:
        text = "%s — 이름으로 읽지 못한 줄(기본 브랜치 사본의 출력에 없다): %s" % (unit, line)
        res.setdefault("names", {})[text] = line.partition(": ")[2].strip()
        res["unit_only"].append(text)


# ── 잠금 ─────────────────────────────────────────────────────────────────────
# 하위 agent 의 전체 스위트 · quality-gates 의 차등 테스트와 같은 잠금 하나(`suite_lock.py`) — 리더 대조와 담당자 스위트가
# 같은 시각에 돌지 않는다. qg 는 잠금이 잡혀 있으면 기다리지 않고 겹침 줄을 내며 잠금 없이 돈다.

def take_lock(d: Path, branch: str, wait: float = 0) -> None:
    try:
        suite_lock.take(d, "merge_check %s" % branch, wait)
    except suite_lock.Busy as exc:
        if exc.stuck:   # 잠금 꼴이 아니거나(다른 파일이 섞인 산 잠금도) 남은 잠금을 옮기지 못했다
            raise Stop(3, "스위트 잠금을 잡지 못했다(%s) — 잠금 %s" % (exc, d))
        if exc.unsure:   # 주인이 살았는지 모른다 — 기다리면 풀린다고 하지 않는다
            raise Stop(5, "스위트 잠금이 잡혀 있는데 다른 스위트가 도는지 모른다(%s) — 잠금 %s" % (exc, d))
        raise Stop(5, "다른 스위트가 도는 중이다(%s) — 끝난 뒤 다시 돈다(잠금 %s)" % (exc, d))


def drop_lock(d: Path) -> None:
    suite_lock.drop(d)


# ── 사본 ─────────────────────────────────────────────────────────────────────

def branch_tip(root: Path, branch: str) -> str:
    try:
        tip, note = branch_tip_mod.tip(root, branch)
    except branch_tip_mod.TipError as exc:
        raise Stop(3, str(exc))
    if tip is None:
        raise Stop(3, "브랜치를 찾지 못했다: %s" % branch)
    if note:
        print(note)
    return tip


# 사본 둘(기본 브랜치 · 합친 사본)과 테스트가 만드는 부산물의 크기를 추적 파일 크기 합의 몇 배로 어림한다.
# 2026-12-10 실측: 이 레포 전체 스위트를 대조로 한 번 돌릴 때 실행 폴더 최대 244476 KiB ÷ 추적 파일 크기 합 57745819 바이트
# = 4.3 → 올림 5. 그때는 합친 사본만 돌았다(기준 사본은 합친 쪽에 실패가 있을 때만 돈다) — 둘 다 도는 경우의 몫은 여유가 맡는다.
# 여유는 그 밖의 쓰기를 위한 몫이다.
SPACE_FACTOR = 5
SPACE_MARGIN = 2 * 1024 ** 3
# 시험용 — 이 환경 변수(정수)가 있으면 실제 남은 공간 대신 그 값을 쓴다. 사용자가 쓰라고 있는 변수가 아니다.
FREE_BYTES_ENV = "SPEC_DISTILL_MERGE_CHECK_FREE_BYTES"


def need_bytes(root: Path, rev: str) -> int:
    """`git ls-tree -r -l <rev>` 의 크기 합 × SPACE_FACTOR + SPACE_MARGIN. 어림이다 — 잰 필요량이 아니다. git 이 실패하면 ValueError."""
    p = subprocess.run(["git", "ls-tree", "-r", "-l", rev], cwd=str(root), capture_output=True, encoding="utf-8", errors="replace")
    if p.returncode:
        raise ValueError("git ls-tree 가 실패했다: %s" % p.stderr.strip()[-200:])
    total = 0
    for line in p.stdout.splitlines():
        meta = line.split("\t", 1)[0].split()
        if len(meta) >= 4 and meta[3].isdigit():   # 서브모듈(commit)은 크기 칸이 `-` 다
            total += int(meta[3])
    return total * SPACE_FACTOR + SPACE_MARGIN


def free_bytes(path: Path) -> int:
    """path 가 놓일 디스크의 남은 바이트. 아직 없는 폴더면 있는 가장 가까운 윗 폴더로 잰다. 시험용 환경 변수가 정수면 그 값."""
    given = os.environ.get(FREE_BYTES_ENV, "")
    if given.strip():
        return int(given)   # 정수가 아니면 ValueError — 호출한 쪽이 「점검 못 함」으로 다룬다
    p = path
    while not p.exists() and p != p.parent:
        p = p.parent
    return shutil.disk_usage(str(p)).free


def check_space(root: Path, rev: str, where: Path) -> None:
    """남은 공간이 어림한 필요량보다 적으면 Stop(3). 점검 자체가 안 되면 숫자를 지어내지 않고 알린 뒤 계속한다."""
    try:
        need, free = need_bytes(root, rev), free_bytes(where)
    except (ValueError, OSError) as exc:
        print("[spec-distill] 남은 공간을 확인하지 못했다 — 그대로 진행한다(%s)" % exc)
        return
    if free < need:
        raise Stop(3, "남은 공간이 모자랄 수 있어 사본을 만들지 않았다 — 남은 공간 %d바이트(측정), 필요량 약 %d바이트(어림: %s 추적 파일 크기 합 × %d + 여유 %d바이트)"
                   % (free, need, rev, SPACE_FACTOR, SPACE_MARGIN))


FETCH_FAILED = "원격을 받지 못해 --tested 커밋에 지금 기본 브랜치 끝이 들었는지 확인하지 못했다(%s)"
HEAD_UNCHECKED = ("원격의 기본 브랜치가 지금도 %s 인지 확인하지 못해 --tested 커밋을 시험하지 않았다 — "
                  "`git ls-remote --symref origin HEAD` 가 답하는지 보고 다시 부른다")
TESTED_MARK = "- 시험한 커밋: %s — 여러 브랜치를 이미 합쳐 둔 커밋이다"   # merge_prep.py 가 이 줄로 새로 합친 실행과 가른다


def check_tested(root: Path, tested: str, inside) -> None:
    """이미 합쳐 둔 커밋 tested 에 inside((이름, 커밋) 들)가 모두 들어 있는지 본다 — 아니거나 확인하지 못하면 Stop(3)."""
    for name, commit in inside:
        rc, _o, err = git(root, "merge-base", "--is-ancestor", commit, tested, env=dict(os.environ, LC_ALL="C"))
        answer = branch_tip_mod.ancestor_answer(rc, err)
        if not answer:
            whole = answer is False and git(root, "rev-parse", "--is-shallow-repository")[1].strip() == "false"
            raise Stop(3, "--tested 커밋 %s 에 %s(%s)이 %s" % (
                tested[:8], name, commit[:8], "들어 있지 않다" if whole
                else "들어 있는지 확인하지 못했다: %s" % (err[-200:] or "이력이 잘린 얕은 클론이거나 그런지 알 수 없다")))


def fetch_with_default(root: Path):
    """원격을 받는다. 클론의 fetch 설정이 기본 브랜치를 빼놓아도 그 추적 ref 를 함께 갱신한다. (종료 코드, 표준 출력, 표준 오류)."""
    rc, full, _e = git(root, "symbolic-ref", "--quiet", DEFAULT_REF)
    name = full[len("refs/remotes/origin/"):] if rc == 0 else ""
    also = ["-c", "remote.origin.fetch=+refs/heads/%s:%s" % (name, full)] if name else []   # -c 는 레포 설정에 더한다
    return git(root, *also, "fetch", "--quiet", "origin")


def check_still(root: Path, ref_name: str, before: str, remote: bool) -> None:
    """잠금을 기다린 뒤에도 기본 브랜치가 시작할 때(before)와 같은지 본다 — 아니거나 확인하지 못하면 Stop(3).
    이미 합쳐 둔 커밋은 새로 합치지 않고, 테스트 명령도 시작할 때의 기본 브랜치에서 읽었다. remote 가 거짓이면 원격에
    묻지 않고 받아 둔 것만 견준다 — 그것도 다른 작업 폴더가 원격을 받으면 움직인다."""
    if remote:
        rc, _o, err = fetch_with_default(root)
        if rc:
            raise Stop(3, FETCH_FAILED % err[-200:])
        state, line = repo_defaults.check_remote_head(str(root), ref_name)
        if state != "same":
            raise Stop(3, HEAD_UNCHECKED % ref_name if state == "unchecked" else line)
    now = git(root, "rev-parse", "--verify", "--quiet", DEFAULT_REF + "^{commit}")[1]
    if now != before:
        raise Stop(3, "잠금을 기다리는 동안 기본 브랜치가 움직였다(%s → %s) — 합쳐 둔 커밋에 새 끝이 들었는지 보고 다시 부른다" % (before[:8], now[:8]))


def make_copies(root: Path, work: Path, branch: str, tested=None):
    """(기준 사본, 합친 사본, 기본 브랜치 끝, 브랜치 끝, 합친 커밋). tested 가 있으면 합치지 않고 그 커밋을 합친 사본으로 쓴다."""
    rc, base_sha, _e = git(root, "rev-parse", "--verify", "--quiet", DEFAULT_REF + "^{commit}")
    if rc:
        raise Stop(3, NO_DEFAULT)
    tip = branch_tip(root, branch)
    if tested is not None:
        check_tested(root, tested, (("지금 기본 브랜치 끝", base_sha), ("브랜치 끝", tip)))
    base, merged = work / "base", work / "merged"
    for d, sha in ((base, base_sha), (merged, tested or base_sha)):
        rc, _o, err = git(root, "worktree", "add", "--detach", str(d), sha)
        if rc:
            raise Stop(3, "사본을 만들지 못했다(%s): %s" % (d, err))
        owner_record.record("own", d, purpose=repo_defaults.MERGE_CHECK_DIR)
    if tested is not None:
        return base, merged, base_sha, tip, tested
    rc, _o, err = git(merged, "-c", "user.name=merge-check", "-c", "user.email=merge-check@invalid",
                      "-c", "commit.gpgsign=false", "merge", "--no-ff", "--no-edit", tip)
    if rc:
        _r, files, _e = git(merged, "diff", "--name-only", "--diff-filter=U")
        git(merged, "merge", "--abort")
        raise Stop(3, "합칠 수 없다 — 충돌 파일: %s" % (" · ".join(files.split()) or err))
    _r, merged_sha, _e = git(merged, "rev-parse", "HEAD")
    return base, merged, base_sha, tip, merged_sha


def drop_copy(root: Path, d: Path, work: Path) -> None:
    """일회용 사본만 지운다 — work 밖 경로는 건드리지 않는다. git 이 지우지 못하면 폴더를 직접 지운다."""
    if work not in d.parents:
        return
    existed = d.exists()   # 만든 적 없는 사본(일찍 멈춘 실행)이면 남은 다른 기록을 짐작으로 지우지 않는다
    name = owner_record.admin_name(d) if existed else None   # 지우기 전에 관리 이름을 잡아 둔다 — 지운 뒤 짐작하지 않게
    rc, _o, err = git(root, "worktree", "remove", "--force", str(d))
    if rc and d.exists():
        shutil.rmtree(str(d), ignore_errors=True)
        if d.exists():
            print("[spec-distill] 일회용 사본을 지우지 못했다 — 남은 폴더는 사용자가 정리한다: %s (git: %s)"
                  % (d, " ".join(err.split())))
        else:
            print("[spec-distill] 일회용 사본을 git 으로 지우지 못해 폴더만 지웠다 — "
                  "남은 git worktree 등록은 사용자가 정리한다(git worktree prune)(%s)" % d)
    if existed and not d.exists():
        owner_record.record("disown", d, repo=root, name=name)


def drop_leftovers(work: Path, keep: Path) -> None:
    """남긴 사본 밖의 실행 폴더 항목(테스트 임시 폴더 · 행 파일 · 배정)을 지운다 — 사본은 `ledger cleanup` 이 지운다."""
    for child in list(work.iterdir()):
        if child == keep:
            continue
        try:
            if child.is_dir() and not child.is_symlink():
                shutil.rmtree(str(child))
            else:
                child.unlink()
        except OSError as exc:
            print("[spec-distill] 스위트 대조의 임시 항목을 지우지 못했다(%s: %s) — 남은 것은 사용자가 정리한다"
                  % (type(exc).__name__, child))


# ── 테스트 임시 폴더 ─────────────────────────────────────────────────────────

def tmp_candidates() -> list:
    """테스트에 줄 임시 폴더를 만들 자리 후보 — 차례대로 본다. 기본 임시 자리를 정하지 못하면(OSError) 그 예외가 경로
    대신 들어간다 — `side_tmps` 가 건너뛰고 대체 길 알림에 까닭을 싣는다."""
    try:
        first = tempfile.gettempdir()
    except OSError as exc:
        first = exc
    return [first, "/tmp", "/var/tmp"]


def _why(exc: BaseException) -> str:
    return "%s: %s" % (type(exc).__name__, getattr(exc, "strerror", None) or exc)


def outside_git(path: str):
    """(판정, 까닭). 판정은 git 작업 트리 밖이면 True, 안(작업 트리 · .git 폴더 안)이면 False, 가리지 못하면 None.
    git 이 「레포가 아니다」 로 답할 때만 밖이다. 호출한 쪽의 GIT_DIR · GIT_WORK_TREE 는 빼고 잰다(있으면 어디서나 「안」
    이라 답한다). git 의 답은 C 로캘로 받는다."""
    env = dict(os.environ, LC_ALL="C")
    env.pop("GIT_DIR", None)
    env.pop("GIT_WORK_TREE", None)
    try:
        p = subprocess.run(["git", "-C", path, "rev-parse", "--is-inside-work-tree"], env=env,
                           capture_output=True, encoding="utf-8", errors="replace")
    except OSError as exc:
        return None, _why(exc)
    if p.returncode == 0:
        return False, ""
    if "not a git repository" in p.stderr:   # 파일시스템 경계에서는 끝 줄이 다른 안내다 — 전체에서 찾는다
        return True, ""
    lines = [l.strip() for l in p.stderr.splitlines() if l.strip()]
    fatal = [l for l in lines if l.startswith("fatal:")]
    return None, (fatal or lines[-1:] or ["git rc %d" % p.returncode])[0]


def side_tmps(work: Path):
    """({"base": 폴더, "merged": 폴더}, 알림 또는 None). 후보를 링크를 푼 경로로 견주어 있는 폴더 · 쓸 수 있음 · git
    작업 트리 밖인 첫 자리 아래에 사본마다 하나씩 만든다(돌려주는 폴더도 링크를 푼 경로). 후보가 없으면 실행 폴더 안
    (work/tmp-<사본>)을 쓰고, 후보마다 떨어진 까닭을 실은 알림을 돌려준다. 지우는 것은 `drop_tmps`."""
    seen, why = [], []
    for cand in tmp_candidates():
        if isinstance(cand, BaseException):
            why.append("기본 임시 자리를 정하지 못했다(%s)" % _why(cand))
            continue
        real = os.path.realpath(str(cand))
        if real in seen:
            continue
        seen.append(real)
        if not (os.path.isdir(real) and os.access(real, os.W_OK | os.X_OK)):
            why.append("%s: 쓸 수 있는 폴더가 아니다" % real)
            continue
        out, detail = outside_git(real)
        if out is None:
            why.append("%s: git 밖인지 가리지 못했다(%s)" % (real, detail))
            continue
        if not out:
            why.append("%s: git 작업 트리 안이다" % real)
            continue
        made = {}
        try:
            for side in SIDES:
                made[side] = Path(os.path.realpath(tempfile.mkdtemp(prefix="merge-check-%s-" % side, dir=real)))
        except OSError as exc:
            drop_tmps(made)
            why.append("%s: 폴더를 만들지 못했다(%s)" % (real, _why(exc)))
            continue
        return made, None
    tmps = dict((side, work / ("tmp-" + side)) for side in SIDES)
    for d in tmps.values():
        d.mkdir(parents=True, exist_ok=True)
    return tmps, TMP_FALLBACK_NOTE + (" — 후보마다: " + " · ".join(why) if why else "")


def drop_tmps(tmps: dict) -> None:
    """`side_tmps` 가 만든 폴더만 지운다 — 못 지운 것은 알린다."""
    for d in tmps.values():
        if not d.exists():
            continue
        try:
            shutil.rmtree(str(d))
        except OSError as exc:
            print("[spec-distill] 스위트 대조의 임시 폴더를 지우지 못했다(%s: %s) — 남은 것은 사용자가 정리한다"
                  % (type(exc).__name__, d))


# ── 실패 출력 ────────────────────────────────────────────────────────────────

def keep_output(work: Path, side: str, text: str, what: str = "실패 출력"):
    """실패나 알림이 있던 쪽의 출력을 작업 폴더 밖(`<merge-check>/failed-output/<실행 이름>-<쪽>.txt`)에 남기고 경로를 돌려준다.
    쓰지 못하면 알리고 None — 판정은 그대로다."""
    path = work.parent / FAILED_OUTPUT_DIR / ("%s-%s.txt" % (work.name, side))
    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
    except OSError as exc:
        print("[spec-distill] %s을 남기지 못했다(%s) — 판정은 그대로다" % (what, type(exc).__name__))
        return None
    return path


def prune_outputs(mdir: Path, current: str = "", keep: int = OUTPUT_KEEP_RUNS) -> None:
    """failed-output 안에서 `run-*-merged.txt` · `run-*-base.txt` 꼴만 실행 이름으로 묶어 이름 순 최근 keep 개 실행의 것만 둔다.
    current(이번 실행 이름)의 묶음은 시계가 뒤로 가 이름이 앞서도 지우지 않는다 — 남기는 keep 개 중 하나로 센다."""
    d = mdir / FAILED_OUTPUT_DIR
    try:
        runs = {}
        for f in d.iterdir():
            m = OUTPUT_FILE_RE.match(f.name)
            if m and f.is_file():
                runs.setdefault(m.group(1), []).append(f)
        names = sorted(n for n in runs if n != current)
        if current in runs:
            keep -= 1
        for name in names[:-keep] if keep > 0 else names:
            for f in runs[name]:
                f.unlink()
    except OSError:
        pass


# ── 테스트 명령 ──────────────────────────────────────────────────────────────

def pycache_env(env: dict, tmp: Path) -> dict:
    """바이트코드 캐시 자리를 사본 임시 폴더(대조가 끝나면 `drop_tmps` 가 지운다) 아래로 돌린 env 사본(#392).
    시스템 Python 의 기본 캐시(macOS 는 ~/Library/Caches 아래 Apple 폴더)에 사본 경로를 본뜬 .pyc 가 쌓이지 않게 한다.
    사용자가 비어 있지 않은 값을 정했으면 덮지 않는다 — 빈 값은 Python 도 정하지 않은 것으로 본다."""
    out = dict(env)
    if not out.get("PYTHONPYCACHEPREFIX"):
        out["PYTHONPYCACHEPREFIX"] = str(tmp / "pycache")
    return out


def run_command(cmd: str, tree: Path, tmp: Path, only_failed=None):
    """(종료 코드, 출력). 호출한 쪽의 목록 변수는 빼고, only_failed(목록 파일)가 있을 때만 그 경로를 넣는다."""
    tmp.mkdir(parents=True, exist_ok=True)
    env = pycache_env(dict(os.environ, TMPDIR=str(tmp)), tmp)
    env.pop(ONLY_FAILED_ENV, None)
    if only_failed is not None:
        env[ONLY_FAILED_ENV] = str(only_failed)
    p = subprocess.Popen(["bash", "-c", cmd], cwd=str(tree), env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                         encoding="utf-8", errors="replace")
    try:
        out, err = p.communicate()
    except KeyboardInterrupt:   # 터미널의 Ctrl-C 는 명령도 함께 받는다 — 띄운 테스트를 스스로 치울 시간을 준다
        old = signal.signal(signal.SIGINT, signal.SIG_IGN)   # 한 번 더 눌러도 치우는 도중에 끝내지 않는다
        try:
            p.communicate(timeout=10)
        except subprocess.TimeoutExpired:
            pass
        finally:
            signal.signal(signal.SIGINT, old)
        raise
    finally:
        p.kill()   # 이미 끝났으면 아무 일도 없다
    return p.returncode, out + "\n" + err


def compare_command(cmd: str, pattern, base: Path, merged: Path, work: Path, tmps: dict, sources=None) -> dict:
    """테스트 명령 경로의 대조. tmps 는 `side_tmps` 의 사본별 임시 폴더. 어느 예외로 멈춰도 그때까지 기준 사본을 어떻게
    돌렸는지(`base_run`)를 예외에 싣는다 — 머리 줄의 꼬리가 그것을 쓴다."""
    sources = sources or {}
    res = {"new": [], "fixed": [], "both": [], "unit_only": [], "fixed_unmeasured": None, "base_run": "skipped",
           "outputs": [], "alarms": [],
           "notes": ["무엇을 돌렸나: test_command(`%s`)%s" % (cmd, sources.get("test_command", ""))]}
    if pattern:
        res["notes"].append("실패 이름 정규식: test_failure_pattern(`%s`)%s" % (pattern, sources.get("test_failure_pattern", "")))
    try:
        return _compare_command(cmd, pattern, base, merged, work, tmps, res)
    except BaseException as exc:
        try:
            exc.base_run = res["base_run"]
        except Exception as why:   # 속성을 받지 않는 예외 — 꼬리는 「돌리지 않았다」 로 접힌다
            print("[spec-distill] 멈춘 예외(%s)에 기준 사본을 어떻게 돌렸는지(%s)를 싣지 못했다(%s) — 머리 줄 꼬리가 "
                  "실제와 다를 수 있다" % (type(exc).__name__, res["base_run"], type(why).__name__))
        raise


def _keep_into(res: dict, work: Path, side: str, text: str, what: str = "실패 출력") -> None:
    path = keep_output(work, side, text, what)
    if path is not None:
        res["outputs"].append((side, path, what))


ALARM = "알림: "   # 테스트 명령이 판정과 따로 사람에게 전하는 줄의 머리


def _without_alarms(text: str) -> str:
    """알림 줄을 뺀 출력 — 실패 이름은 여기서 뽑는다. 줄 머리를 못박지 않은 정규식이면 알림 글도 맞는다."""
    return "\n".join(ln for ln in text.split("\n") if not ln.startswith(ALARM))


def _keep_side(res: dict, work: Path, side: str, text: str, failed: bool) -> None:
    """그 쪽 출력의 알림 줄을 모으고, 실패나 알림이 있으면 출력을 남긴다."""
    alarms = [ln[len(ALARM):] for ln in text.split("\n") if ln.startswith(ALARM)]
    res["alarms"] += [(side, a) for a in alarms]
    if failed or alarms:
        _keep_into(res, work, side, text, "실패 출력" if failed else "테스트 출력")


def _compare_command(cmd: str, pattern, base: Path, merged: Path, work: Path, tmps: dict, res: dict) -> dict:
    m_rc, m_out = run_command(cmd, merged, tmps["merged"])
    if m_rc == 127:
        raise Stop(3, "테스트 명령을 실행하지 못했다(rc 127): %s" % cmd)
    m_names, shape = side_names(_without_alarms(m_out), merged, tmps["merged"], pattern)
    m_side = (_without_alarms(m_out), merged, tmps["merged"])
    # 종료 코드가 0 이면 `ERROR:` 줄은 로그로 보고 `FAIL:` 줄만 본다
    odd = [] if pattern or m_rc != 0 else [ln for ln in unread_lines(m_side, ("", base, tmps["base"])) if ln.lstrip().startswith("FAIL: ")]
    _keep_side(res, work, "merged", m_out, bool(m_rc != 0 or m_names or odd))
    if m_rc == 0 and not m_names and not odd:
        res["notes"].append("기준 사본은 돌리지 않았다 — 합친 사본이 종료 코드 0 이고 실패 이름이 없다")
        res["fixed_unmeasured"] = "기준 사본을 돌지 않았다"
        if not pattern:
            note_tallies(res, zero_tallies(m_side, ("", base, tmps["base"])))
        return res
    only = None
    if m_names:
        only = work / ONLY_FAILED_FILE
        only.write_text("".join(n + "\n" for n in sorted(m_names)), encoding="utf-8")
        res["notes"].append("기준 사본은 합친 사본의 실패 이름 %d개를 목록(%s)으로 건네 돌렸다 — "
                            "목록을 아는 명령은 그 대상만 돈다" % (len(m_names), ONLY_FAILED_ENV))
        res["fixed_unmeasured"] = "기준 사본에 실패 목록을 건네 돌렸다"
        res["base_run"] = "listed"
    else:
        res["notes"].append("기준 사본은 전부 돌렸다 — %s" % ("합친 사본이 종료 코드 0 인데 이름으로 읽지 못한 `FAIL:` 줄을 냈다" if odd
                                                       else "합친 사본이 실패했으나 이름을 뽑지 못했다"))
        res["fixed_unmeasured"] = "합친 사본의 실패 이름을 뽑지 못했다"
        res["base_run"] = "full"
    b_rc, b_out = run_command(cmd, base, tmps["base"], only)
    if b_rc == 127:
        raise Stop(3, "테스트 명령을 실행하지 못했다(rc 127): %s" % cmd)
    b_names, _s = side_names(_without_alarms(b_out), base, tmps["base"], pattern)
    _keep_side(res, work, "base", b_out, bool(b_rc != 0 or b_names))
    b_side = (_without_alarms(b_out), base, tmps["base"])
    if m_names and b_rc != 0 and not b_names:   # 합친 쪽에서 읽은 이름은 기준 쪽을 못 읽었다고 버리지 않는다
        res["new"], seen = fresh_names(m_names, b_side)
        res["unit_only"].append("(test_command) — %s%s" % (BASE_NAMELESS, MAYBE_OLD if res["new"] else ""))
        for n in seen:
            text = "(test_command) — %s: %s" % (SEEN_IN_BASE, n)
            res.setdefault("names", {})[text] = n
            res["unit_only"].append(text)
        res["notes"].append("실패 이름 모양: %s" % shape)
    elif (b_rc == 0 or b_names) and (m_rc == 0 or m_names):
        res["new"] = sorted(m_names - b_names)
        res["fixed"] = sorted(b_names - m_names)
        res["both"] = sorted(b_names & m_names)
        if shape:
            res["notes"].append("실패 이름 모양: %s" % shape)
        if m_rc != 0 and not res["new"] and not m_names - b_names and b_rc == 0:
            res["new"].append("(test_command) 전체 — 종료 코드만 실패")
    elif m_rc != 0 and b_rc == 0:
        res["new"].append("(test_command) 전체 — 이름 대조 불가 — 단위 수준만")
    elif m_rc != 0 and b_names:
        res["unit_only"].append("(test_command) — 양쪽 다 실패, 합친 사본의 이름을 뽑지 못했다(기본 브랜치 사본의 실패 %d개: %s)"
                                % (len(b_names), " · ".join(sorted(b_names))))
    elif m_rc != 0:
        res["unit_only"].append("(test_command) — 양쪽 다 실패, 이름을 뽑지 못했다")
    elif b_rc != 0:
        res["fixed"].append("(test_command) 전체")
    if not pattern:
        fresh = unread_lines(m_side, b_side)
        add_unread(res, "(test_command)", fresh if m_rc != 0 else [ln for ln in fresh if ln in odd])
        note_tallies(res, zero_tallies(m_side, b_side))
    return res


# ── 탐지 경로(공유본) ────────────────────────────────────────────────────────

def select(*args, stdin=None, tmp=None):
    env = dict(os.environ)
    env.pop(ONLY_FAILED_ENV, None)   # 호출한 쪽의 목록 변수는 탐지 경로의 러너에 건네지 않는다
    if tmp:
        env["TMPDIR"] = str(tmp)
        env = pycache_env(env, Path(tmp))
    p = subprocess.run(["bash", str(SELECT), *args], input=stdin, capture_output=True, encoding="utf-8",
                       errors="replace", env=env)
    return p.returncode, p.stdout, p.stderr


def test_file_count(tree: Path):
    p = subprocess.run(["bash", str(SCOPE), "--total", "--tree", "HEAD"], cwd=str(tree), capture_output=True,
                       encoding="utf-8", errors="replace")
    out = p.stdout.strip()
    return int(out) if p.returncode == 0 and out.isdigit() else None


# 배정 행의 둘째 칸 가운데 러너가 아닌 값 — unclaimed(맡는 러너 없음)와 support(지원 파일 — 돌리지 않는다).
NOT_RUNNERS = ("unclaimed", "support")


def _assign_rows(path: Path):
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line and not line.startswith("#"):
            cells = line.split("\t")
            if len(cells) == 3:
                rows.append(tuple(cells))
    return rows


def assignment(tree: Path, work: Path):
    _rc, files, _e = git(tree, "-c", "core.quotePath=false", "ls-files")   # 영어가 아닌 경로도 글자 그대로
    first = work / "all.assign"
    rc, _o, err = select("assign", str(tree), str(first), stdin=files + "\n")
    if rc:
        raise Stop(3, "배정이 실패했다: %s" % err.strip()[-300:])
    claimed = [u for u, r, _g in _assign_rows(first) if r not in NOT_RUNNERS]
    final = work / "units.assign"
    rc, _o, err = select("assign", str(tree), str(final), stdin="\n".join(claimed) + "\n")
    if rc:
        raise Stop(3, "배정이 실패했다: %s" % err.strip()[-300:])
    return final, [r for r in _assign_rows(final) if r[1] not in NOT_RUNNERS]


def run_side(tree: Path, side: str, rows: list, work: Path, tmp: Path) -> dict:
    """{(러너, 단위): 그 실행의 표준 오류}. 행 파일은 공유본이 쓴다. tmp 는 그 사본의 임시 폴더(TMPDIR)."""
    logs, rows_dir = {}, work / "rows"
    rows_dir.mkdir(exist_ok=True)
    for runner in sorted({r for _u, r, _g in rows}):
        units = [u for u, r, _g in rows if r == runner]
        gran = next(g for _u, r, g in rows if r == runner)
        target = rows_dir / (("baseline-%s.tsv" % runner) if side == "base" else ("head-%s-i1.tsv" % runner))
        groups, mode = ([["BULK"]], "bulk") if gran == "bulk" else ([[u] for u in units], "per-unit")
        for grp in groups:
            rc, _o, err = select("run", str(tree), runner, mode, str(target), *grp, tmp=tmp)
            if rc == 2:
                raise Stop(3, "단위 실행이 실패했다(%s %s): %s" % (runner, grp[0], err.strip()[-300:]))
            logs[(runner, grp[0])] = err
    return logs


def parse_attributions(text: str) -> list:
    out, runner, unit = [], None, None
    for line in text.splitlines():
        s = line.strip()
        if s.startswith("- runner: "):
            runner = s[len("- runner: "):]
        elif s.startswith("- unit: "):
            unit = json.loads(s[len("- unit: "):])
        elif s.startswith("verdict: ") and unit is not None:
            out.append((runner, unit, s[len("verdict: "):]))
            unit = None
    return out


def compare_detected(base: Path, merged: Path, base_sha: str, merged_sha: str, work: Path, tmps: dict) -> dict:
    rc, out, err = select("detect", str(merged))
    if rc:
        raise Stop(3, "러너 탐지가 실패했다: %s" % err.strip()[-300:])
    runners = [l.split(": ", 1)[1] for l in out.splitlines() if l.startswith("runner: ")]
    count = test_file_count(merged)
    final, rows = assignment(merged, work) if runners else (None, [])
    if not rows:
        if count is None:
            raise Stop(3, "테스트 파일 수를 세지 못했다 — compute-test-scope-candidates 가 숫자를 내지 않았다")
        if count:
            raise Stop(6, "테스트로 보이는 파일 %d개를 돌릴 러너를 모른다 — 테스트 명령(`test_command`)을 정해 주면 "
                          "이 대조를 --test-command 로 다시 돌리고, 그 값은 레포 설정 파일(%s)에 올린다"
                          % (count, repo_defaults.SETTINGS_FILE))
        raise Stop(7, "스위트 대조 없음 — 이 레포에서 테스트를 찾지 못했다. 통합 리뷰만 한다")
    res = {"new": [], "fixed": [], "both": [], "unit_only": [],
           "outputs": [], "alarms": [], "names": {},
           "notes": ["무엇을 돌렸나: 탐지한 러너 %s" % " · ".join(sorted({r for _u, r, _g in rows}))]}
    files = [u for u, _r, g in rows if g == "file"]
    if count is not None and len(files) < count and not any(g == "bulk" for _u, _r, g in rows):
        res["notes"].append("테스트로 보이는 파일 %d개 중 %d개만 러너가 맡았다 — 나머지까지 돌리려면 "
                            "`test_command` 를 정한다(리더가 한 번 묻는다)" % (count, len(files)))
    b_logs = run_side(base, "base", rows, work, tmps["base"])
    m_logs = run_side(merged, "merged", rows, work, tmps["merged"])
    p = subprocess.run([sys.executable, str(DIFF), "--assign", str(final), "--rows", str(work / "rows"),
                        "--iter", "1", "--baseline-commit", base_sha, "--head-commit", merged_sha],
                       cwd=str(merged), capture_output=True, encoding="utf-8", errors="replace")
    if p.returncode:
        raise Stop(3, "귀속이 실패했다: %s" % p.stderr.strip()[-300:])
    for line in p.stdout.splitlines():
        if line.startswith("degrade_causes: ") and line != "degrade_causes: []":
            res["notes"].append("귀속 강등: %s" % line[len("degrade_causes: "):])
    base_unread = False   # 기준 사본에만 있는, 이름으로 읽지 못한 실패 줄이 있다
    tallies = set()
    red = {"merged": [], "base": []}   # 쪽마다 빨간 단위 — 귀속 판정이 가린다(NEW 는 합친 사본, FIXED 는 기준 사본, 둘 다 있던 건 양쪽, 못 돈 단위는 출력이 있는 쪽 모두)
    for runner, unit, verdict in parse_attributions(p.stdout):
        if verdict in NEW:
            red["merged"].append((runner, unit))
        elif verdict in FIXED:
            red["base"].append((runner, unit))
        elif verdict == "PRE_EXISTING":
            red["merged"].append((runner, unit))
            red["base"].append((runner, unit))
        elif verdict in ("SILENT_DROP", "BASELINE_UNRUNNABLE"):
            # 한쪽에서 못 돌았다 — 다른 쪽은 통과했을 수도 실패했을 수도 있다((U,F) · (F,U)). 판정 이름으로 한쪽을
            # 고르면 실제로 실패한 쪽의 출력이 버려지므로, 출력이 있는 쪽을 모두 남긴다
            if m_logs.get((runner, unit), "").strip():
                red["merged"].append((runner, unit))
            if b_logs.get((runner, unit), "").strip():
                red["base"].append((runner, unit))
        shapes = RUNNER_SHAPES.get(runner, ())
        b_names, _s = side_names(b_logs.get((runner, unit), ""), base, tmps["base"], shapes=shapes)
        m_names, _s = side_names(m_logs.get((runner, unit), ""), merged, tmps["merged"], shapes=shapes)
        m_side = (m_logs.get((runner, unit), ""), merged, tmps["merged"])
        b_side = (b_logs.get((runner, unit), ""), base, tmps["base"])
        if verdict in NEW:
            fresh = sorted(m_names - b_names)
            res["new"] += [_item(res, unit, n) for n in fresh] or [_item(res, unit, why="이름 대조 불가 — 단위 수준만")]
        elif verdict in FIXED:
            res["fixed"].append(_item(res, unit))
        elif verdict == "PRE_EXISTING":
            if b_names and m_names:
                res["new"] += [_item(res, unit, n) for n in sorted(m_names - b_names)]
                res["fixed"] += [_item(res, unit, n) for n in sorted(b_names - m_names)]
                res["both"] += [_item(res, unit, n) for n in sorted(b_names & m_names)]
            elif m_names:   # 합친 쪽에서 읽은 이름은 기준 쪽을 못 읽었다고 버리지 않는다
                fresh, seen = fresh_names(m_names, b_side)
                res["new"] += [_item(res, unit, n) for n in fresh]
                res["unit_only"].append(_item(res, unit, why=BASE_NAMELESS + (MAYBE_OLD if fresh else "")))
                for n in seen:
                    text = "%s — %s: %s" % (unit, SEEN_IN_BASE, n)
                    res["names"][text] = n
                    res["unit_only"].append(text)
            elif b_names:
                res["unit_only"].append(_item(res, unit, why="양쪽 다 빨강, 합친 사본의 이름을 뽑지 못했다(기본 브랜치 사본의 실패 %d개: %s)"
                                              % (len(b_names), " · ".join(sorted(b_names)))))
            else:
                res["unit_only"].append(_item(res, unit, why="양쪽 다 빨강, 이름을 뽑지 못했다"))
        elif verdict in ("SILENT_DROP", "BASELINE_UNRUNNABLE"):
            read = ["%s의 실패 %d개: %s" % (SIDE_LABELS[side], len(names), " · ".join(sorted(names)))
                    for side, names in (("merged", m_names), ("base", b_names)) if names]
            res["unit_only"].append(_item(res, unit, why=verdict + ("(%s)" % " / ".join(read) if read else "")))
        # 셸 단위의 `ERROR:` 는 진단 줄이다 — 이 꼴로 실패를 알리는 러너만 본다
        if runner == "unittest" and (verdict in NEW or verdict == "PRE_EXISTING"):
            add_unread(res, unit, unread_lines(m_side, b_side, shapes))
            tallies.update(zero_tallies(m_side, b_side))
            if verdict == "PRE_EXISTING":   # 기준 단위가 통과했으면 고쳐질 실패가 없다
                base_unread = base_unread or bool(unread_lines(b_side, m_side, shapes))
    note_tallies(res, sorted(tallies))
    if (res["unit_only"] or base_unread) and not res["fixed"]:   # 센 고쳐짐이 있으면 그대로 보인다
        res["fixed_unmeasured"] = "이름으로 견주지 못한 단위나 줄이 있다"
    for side, logs in (("merged", m_logs), ("base", b_logs)):
        if red[side]:
            _keep_into(res, work, side, "".join("== %s %s ==\n%s\n" % (r, u, logs.get((r, u), "")) for r, u in red[side]))
    return res


def _item(res: dict, unit: str, name=None, why=None) -> str:
    """탐지 경로의 대조 항목 글자 — `<단위>: <이름>` · `<단위> — <사유>` · `<단위>`. 그 항목이 가리키는 이름(이름이 없으면
    단위)을 res["names"] 에 둔다 — 본 실패는 표시용 단위 접두사 · 사유 꼬리를 뗀 그 이름과 견준다(seen_line)."""
    text = "%s: %s" % (unit, name) if name is not None else ("%s — %s" % (unit, why) if why else unit)
    res["names"][text] = unit if name is None else name
    return text


# ── 보고 ─────────────────────────────────────────────────────────────────────

def _hidden(res: dict, key: str) -> bool:
    """보고가 그 실패 줄의 항목을 보이지 않는가 — 고쳐짐을 재지 않았으면(까닭은 res["fixed_unmeasured"])
    고쳐짐 줄은 「재지 않았다」 로만 나온다. report 와 seen_line 이 같은 규칙을 쓴다."""
    return key == "fixed" and bool(res.get("fixed_unmeasured"))


def shown_items(res: dict) -> list:
    """보고가 실패 줄로 보이는 항목 전부 — 이 브랜치에만 · 고쳐짐(가리지 않았을 때) · 양쪽 다 · 이름 대조 불가."""
    return [item for key in FAIL_KEYS if not _hidden(res, key) for item in res.get(key, [])]

def read_result(root: Path, tip: str, path: str):
    """(결과 파일 글, None) 또는 (None, 사유). 끝 커밋 tip 의 블롭을 읽는다 — 작업 폴더의 파일이 아니다. 링크면 읽지 않는다."""
    if not path or path.startswith("/") or ".." in path.split("/"):
        return None, "레포 상대 경로가 아니다(비었거나 절대 경로이거나 `..` 가 들었다)"
    import roadmap_status   # 결과 파일을 준 때만 쓴다
    why = roadmap_status.Git(str(root)).without_links().why(tip, path)
    if why:
        return None, "끝 커밋 %s 에서 그 경로를 읽지 못했다(%s)" % (tip[:8], why)
    spec = "%s:%s" % (tip, path)
    rc, kind, err = git(root, "cat-file", "-t", spec)
    if rc:
        return None, "끝 커밋 %s 에서 그 경로를 읽지 못했다(%s)" % (tip[:8], err.splitlines()[-1] if err else "git rc %d" % rc)
    if kind != "blob":
        return None, "끝 커밋 %s 에서 그 경로가 파일이 아니다(%s)" % (tip[:8], kind)
    p = subprocess.run(["git", "show", spec], cwd=str(root), capture_output=True, encoding="utf-8", errors="replace")
    if p.returncode:
        return None, "git show 가 실패했다(%s)" % (p.stderr.strip()[-200:] or "rc %d" % p.returncode)
    return p.stdout, None


def seen_line(res: dict, root: Path, tip: str, path: str):
    """`--result` 의 알림(이름이 없는 본 실패 줄이 있으면 그 알림이 한 줄 더) 또는 None. 담당자가 적은 본 실패 이름이 보고가 보이는 실패 줄 항목(shown_items)의 글자나
    그 항목이 가리키는 이름(탐지 경로는 `<단위>: ` 를 뗀 이름, 이름 없는 항목은 단위 — res["names"])과 같을 때만 나온 것이다.
    앞머리 · 일부만 같은 이름(test_a 와 test_ab)은 나온 것이 아니다 — 가를 수 없으면 알린다. 기계 줄을 빠뜨린 결과 파일
    (team_files.lost_lines)과 읽기 · 풀이가 예외로 멈춘 결과 파일은 견주지 못한 것으로 알린다 — 판정 줄을 막지 않는다."""
    try:
        text, why = read_result(root, tip, path)
        if text is None:
            return SEEN_UNREAD % (path, why)
        result = team_files.parse_result(text)
        lost = team_files.lost_lines(result)
    except Exception as exc:   # 멈춤 신호(KeyboardInterrupt · SystemExit)는 잡지 않는다
        return SEEN_UNREAD % (path, "결과 파일을 읽다 멈췄다(%s: %s)" % (type(exc).__name__, " ".join(str(exc).split())[:200]))
    if lost:
        return SEEN_UNREAD % (path, "결과 파일로 읽지 못했다: " + " · ".join(lost))
    items, names = shown_items(res), res.get("names", {})
    present = set(items) | set(names.get(item, item) for item in items)
    unshown = []
    for name in result.seen:
        if name not in unshown and name not in present:
            unshown.append(name)
    lines = [SEEN_UNSHOWN % (len(unshown), " · ".join(unshown))] if unshown else []
    if team_files.SEEN_UNREAD in result.unread:
        lines.append(SEEN_NAMELESS)
    return "\n".join(lines) or None


def report(res: dict, before_verdict=None) -> int:
    """before_verdict 는 `판정:` 줄 바로 위에 내는 알림(없으면 None) — 판정과 종료 코드에 쓰지 않는다."""
    for note in res["notes"]:
        print("- " + note)
    for label, key in (("이 브랜치에만 있는 실패", "new"), ("기본 브랜치에만 있는 실패(고쳐짐)", "fixed"),
                       ("양쪽 다 있는 실패", "both")):
        if _hidden(res, key):
            print("- %s — 재지 않았다(%s)" % (label, res["fixed_unmeasured"]))
            continue
        print("- %s %d개%s" % (label, len(res[key]), (": " + " · ".join(res[key])) if res[key] else ""))
    if res["unit_only"]:
        print("- 이름 대조 불가 — 단위 수준만 %d개: %s" % (len(res["unit_only"]), " · ".join(res["unit_only"])))
    for side, path, what in res["outputs"]:
        print("- %s — %s: %s" % (what, SIDE_LABELS[side], path))
    for side, text in res["alarms"]:
        print("- 알림(%s): %s" % (SIDE_LABELS[side], text))
    if before_verdict:
        print(before_verdict)
    if res["new"]:
        print("판정: 새 실패 %d개 — 고치거나 이유를 적는다" % len(res["new"]))
        return 1
    if res["unit_only"]:
        print("판정: 새 실패는 찾지 못했으나 이름으로 가르지 못한 단위가 있다 — 위 줄을 사용자에게 보인다")
        return 4
    print("판정: 새 실패 없음")
    return 0


def suite_settings(root: Path, roadmap: str, given=None) -> tuple:
    """(test_command, test_failure_pattern, 출처 꼬리표). 해결자가 로드맵 · 레포 설정 파일 · 기본값을 합친다 —
    둘 다 해결자가 기본 브랜치 판에서 읽는다. 깨졌으면 검사 불가. given({키: 이 호출의 인자 또는 None})이 있으면 그 값이
    앞선다 — 종료 코드 6 의 답이다."""
    try:
        res = repo_defaults.resolve(str(root), roadmap=roadmap)
    except repo_defaults.SettingsError as exc:
        raise Stop(3, str(exc))
    for line in res["notices"] + res["warnings"]:
        print("[spec-distill] " + line)
    if res["errors"]:
        raise Stop(3, "레포 설정이 깨졌다: %s" % res["errors"][0])
    keys = ("test_command", "test_failure_pattern")
    values = dict((k, res["values"][k]) for k in keys)
    origin = dict((k, res["sources"][k]) for k in keys)
    given = given or {}
    # 쓰지 못할 값이면 레포 설정 파일에 올리자는 줄을 내기 전에 거부한다
    if given.get("test_failure_pattern") is not None and given.get("test_command") is None and values["test_command"] is None:
        raise Stop(3, "--test-failure-pattern 은 테스트 명령과 함께만 쓴다 — --test-command 를 함께 준다")
    for key in keys:
        value = given.get(key)
        if value is not None and not value.strip():
            raise Stop(3, "--%s 값이 비었다 — 값을 주거나 인자를 뺀다" % key.replace("_", "-"))
    if given.get("test_failure_pattern") is not None:
        why = pattern_error(given["test_failure_pattern"])
        if why:
            raise Stop(3, "test_failure_pattern 정규식이 깨졌다 — 출처 %s: %s" % (ARG_LABEL, why))
    for key in keys:
        value = given.get(key)
        if value is None:
            continue
        if values[key] is not None:
            print("[spec-distill] %s의 %s(`%s`) 대신 이 호출의 인자를 쓴다" % (origin[key], key, values[key]))
        values[key], origin[key] = value, ARG_LABEL
        print("[spec-distill] %s 를 %s에서 읽었다 — 이 값을 레포 설정 파일(%s)에 올린다"
              % (key, ARG_LABEL, repo_defaults.SETTINGS_FILE))
    sources = dict((k, " — 출처 %s" % origin[k]) for k in keys)
    return values["test_command"], values["test_failure_pattern"], sources


def run(root: Path, a) -> int:
    if a.tested is not None and not _COMMIT_RE.fullmatch(a.tested):
        raise Stop(3, "--tested 는 커밋 40자다: %r" % a.tested)
    if not a.no_fetch:
        rc, _o, err = git(root, "fetch", "--quiet", "origin") if a.tested is None else fetch_with_default(root)
        if rc and a.tested is not None:
            raise Stop(3, FETCH_FAILED % err[-200:])
        if rc:
            print("[spec-distill] git fetch 가 실패했다 — 받아 둔 기본 브랜치로 대조한다(%s)" % err[-200:])
    if a.tested is not None and git(root, "rev-parse", "--verify", "--quiet", a.tested + "^{commit}")[1] != a.tested:
        raise Stop(3, "--tested %s 은 커밋이 아니거나 이 레포에 없다" % a.tested)
    started = git(root, "rev-parse", "--verify", "--quiet", DEFAULT_REF + "^{commit}")[1]
    try:
        _sha, ref_name, why = repo_defaults.default_branch(str(root))
        if why:
            raise Stop(3, why)
        if a.no_fetch:   # 네트워크 진입이 아니다 — 대조를 건너뛰되 알린다
            state, line = "unchecked", repo_defaults.unchecked_line(ref_name)
        else:
            state, line = repo_defaults.check_remote_head(str(root), ref_name)
    except repo_defaults.SettingsError as exc:
        raise Stop(3, str(exc))
    if state == "differs":
        raise Stop(3, line)
    if state == "unchecked" and a.tested is not None and not a.no_fetch:
        raise Stop(3, HEAD_UNCHECKED % ref_name)
    if state == "unchecked":
        print("[spec-distill] " + line)
    sroot = state_root(str(root))
    try:
        mroot = cs.machine_dir(sroot, a.roadmap)
        for line in ensure_state_root(sroot, str(root)):
            print(line)
    except (cs.MachineError, StateRootError) as exc:
        raise Stop(3, str(exc))
    if cs.has_old_repo_settings(mroot / cs.MACHINE_FILE):
        print("[spec-distill] " + cs.OLD_REPO_SETTINGS_SEEN)
    test_command, pattern, sources = suite_settings(root, a.roadmap, {"test_command": a.test_command,
                                                                       "test_failure_pattern": a.test_failure_pattern})
    why = pattern_error(pattern) if pattern else None
    if why:
        raise Stop(3, "test_failure_pattern 정규식이 깨졌다%s: %s" % (sources.get("test_failure_pattern", ""), why))
    mdir = mroot / repo_defaults.MERGE_CHECK_DIR
    try:   # make_copies 가 합치는 끝 커밋과 같은 풀이 — 못 풀면 이름 그대로 넘겨 확인 못 함 경로를 타고, 뒤의 make_copies 가 제 오류로 멈춘다
        space_rev, _n = branch_tip_mod.tip(root, a.branch)
    except branch_tip_mod.TipError:
        space_rev = None
    check_space(root, a.tested or space_rev or a.branch, mdir)   # 잠금을 잡고 폴더를 만들기 전에 본다
    lock = suite_lock.lock_path(mroot)
    take_lock(lock, a.branch, a.wait)
    work = mdir / ("run-%s-%d" % (datetime.datetime.now().strftime("%Y%m%d%H%M%S"), os.getpid()))
    keep, tmps = None, {}
    try:
        if a.tested is not None:
            check_still(root, ref_name, started, not a.no_fetch)
        work.mkdir(parents=True)
        base, merged, base_sha, tip, merged_sha = make_copies(root, work, a.branch, a.tested)
        tmps, note = side_tmps(work)
        if note:
            print(note)
        head = ("[spec-distill] 스위트 대조 — %s(%s) 를 기본 브랜치 %s(%s) 에 합친 사본(%s)"
                % (a.branch, tip[:8], ref_name, base_sha[:8], merged_sha[:8]))
        if test_command:   # 머리 줄은 기준 사본을 어떻게 돌렸는지 안 뒤에 낸다 — 어느 예외로 멈춰도 낸다
            try:
                res = compare_command(test_command, pattern, base, merged, work, tmps, sources)
            except BaseException as exc:
                print(head + HEAD_TAILS.get(getattr(exc, "base_run", None), HEAD_TAILS["skipped"]))
                raise
            print(head + HEAD_TAILS[res["base_run"]])
            if a.tested is not None:
                print(TESTED_MARK % a.tested)
        else:
            print(head + HEAD_TAILS["detected"])
            if a.tested is not None:
                print(TESTED_MARK % a.tested)
            res = compare_detected(base, merged, base_sha, merged_sha, work, tmps)
        if a.keep_merged:
            keep = merged
        rc = report(res, seen_line(res, root, tip, a.result) if a.result is not None else None)
        prune_outputs(mdir, work.name)
        if keep is not None:
            print("남긴 사본: %s" % keep)
        return rc
    finally:
        try:
            drop_tmps(tmps)   # --keep-merged 여도 · 예외로 멈춰도 지운다
            for d in (work / "base", work / "merged"):
                if d != keep:
                    drop_copy(root, d, work)
            if keep is None:
                shutil.rmtree(str(work), ignore_errors=True)
            elif work.is_dir():
                drop_leftovers(work, keep)
        finally:
            drop_lock(lock)   # 정리가 실패해도 잠금은 푼다


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="merge_check.py", description="머지 전 스위트 대조")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run")
    r.add_argument("--roadmap", required=True)
    r.add_argument("--branch", required=True)
    r.add_argument("--keep-merged", action="store_true")
    r.add_argument("--no-fetch", action="store_true")
    r.add_argument("--wait", type=float, default=0, help="잠금이 잡혀 있으면 이 초까지 기다린다(줄)")
    r.add_argument("--root")
    r.add_argument("--test-command", help="종료 코드 6 에 사용자가 답한 테스트 명령 — 이 호출에만 쓴다")
    r.add_argument("--test-failure-pattern", help="종료 코드 6 에 사용자가 답한 실패 이름 정규식 — 이 호출에만 쓴다")
    r.add_argument("--tested", help="여러 브랜치를 이미 합쳐 둔 커밋 40자 — 새로 합치지 않고 이 커밋을 시험한다")
    r.add_argument("--result", help="구현 결과 파일(레포 상대경로) — --branch 의 끝 커밋에서 읽어 담당자가 본 실패를 알림에만 쓴다")
    a = ap.parse_args(argv)
    try:
        top = a.root
        if not top:
            rc, top, err = git(os.getcwd(), "rev-parse", "--show-toplevel", env=dict(os.environ, LC_ALL="C"))
            if rc or not top:
                why = branch_tip_mod.top_refusal(os.getcwd(), rc, err)
                raise Stop(3, "작업 트리를 확인하지 못했다 — %s" % why if why else "git 레포 안이 아니다")
        return run(Path(top), a)
    except Stop as stop:
        print("[spec-distill] 스위트 대조 — %s" % stop)
        return stop.rc
    except Exception as exc:  # 기본 종료 코드 1 은 「새 실패 있음」 이라 섞이면 안 된다
        print("[spec-distill] 스위트 대조 — 내부 오류: %s: %s" % (type(exc).__name__, exc))
        return 3


if __name__ == "__main__":
    sys.exit(main())
