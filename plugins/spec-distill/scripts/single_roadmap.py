#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""single_roadmap.py — 나누지 않은 일을 에픽 하나(E1)짜리 로드맵으로 리더에게 넘기는 명령들.

명령줄(모두 앞에 `[--root <레포>]` 를 받는다 — 없으면 지금 폴더이고, 상대 경로는 그 기준이다):
  make --brief <brief> [--spec <설계문서 레포 상대경로>] --name <에픽 이름> --intent <한 줄> --scope <한 줄>
       [--paths <경로 예약>] [--branch <에픽 브랜치>] [--flow <흐름> --output <산출물>]
       --approval <고른 글> --date <YYYY-MM-DD> [--layout team]
      --spec 이 있으면 설계문서를 가리키는 브랜치 에픽(--branch 가 있어야 한다), 없으면 묶음 에픽이다.
      그 설계문서가 --branch 의 로컬 브랜치 끝 커밋에 없으면 거절한다.
      묶음 에픽의 브랜치는 --branch 가 없으면 `<지금 브랜치>-e1` 이다. 에픽 브랜치가 기본 브랜치면 거절하고,
      기본 브랜치를 알 수 없으면 확인하지 못했다고 stderr 로 내고 만든다.
      brief 옆 상태 파일의 `## 분해안` 절에 한 줄짜리 표를 쓰고 `roadmap_write.py create` 를 부른다.
      brief 는 고치지 않는다. 커밋하지 않는다.
      --layout team 이면 새 형식으로 만든다 — `roadmap_write.py original` 로 원자료 사본을 먼저 만들고(brief · audit 이
      커밋돼 있어야 한다) 표의 지시 원문 범위에 그 사본 전체를 적는다. 새 형식에는 브랜치 에픽이 없어 --spec 이 있어도
      묶음 에픽이다 — 설계문서의 경로는 로드맵에 적지 않는다. 실패하면 두 명령이 쓴 것까지 부르기 전대로 되돌린다.
      첫 줄: `single-roadmap: CREATED <로드맵 레포 상대경로>` | `single-roadmap: REFUSED <사유>`
  path --brief <brief>
      그 brief 의 로드맵 경로를 이름에서 얻는다(`make` 가 만드는 자리). 로드맵이 있는지는 보지 않고, 레포 설정의 알림은
      내지 않는다 — 부르는 펜스의 폴더 판정이 같은 알림을 낸다.
      첫 줄: `roadmap-path: NAMED <로드맵 레포 상대경로>`(0) | `roadmap-path: SPLIT`(1 — brief §7 에 `분해됨` 줄이 있다.
      나눈 일의 경로는 그 줄이 정한다) | `roadmap-path: REFUSED <사유>`
      `make` 와 `path` 는 §7 의 `분해됨` 줄이 정해진 꼴이 아니면 나눈 일인지 가르지 못했다고 거절한다(3).
  usable [--spec <설계문서 절대경로>]
      origin 이 저장소로 읽히고 gh 가 있는가. 호스트(SSH 별칭은 푼다)가 github.com 이 아니면 gh 의 로그인 목록
      (hosts.yml)에 있어야 한다. 토큰이 지금 통하는지는 보지 않는다.
      --spec 이 있으면 그 설계문서가 있는 작업 트리도 본다 — --root 의 작업 트리와 다르거나, 지금 브랜치가 기본
      브랜치이거나, 기본 브랜치를 알 수 없어 그런지 확인하지 못했으면 NO 다. 브랜치 위가 아니면(detached HEAD)
      브랜치로는 거르지 않는다. 원격에 묻지 않는다.
      첫 줄: `leader-usable: YES`(0) | `leader-usable: NO <이유>`(1 — 설계문서 · 그 브랜치 · 기본 브랜치 ·
      --root 의 작업 트리를 읽지 못했으면 3)
  short-brief --spec <설계문서 절대경로> [--origin <첫 요청 글 파일>] [--from <작업 브랜치>]
      설계문서만 있는 일의 짧은 brief · audit · 상태 파일을 --root 의 의도 폴더에 쓴다. 커밋하지 않는다.
      설계문서의 `source_intent` 가 `type: context-brief`(옛 이름 포함)인 파일이면 새로 만들지 않고 그것을 쓴다.
      brief 와 audit 를 읽을 수 있어야 하고 내용은 검사하지 않는다. 가리키는 파일은 --root 에서 찾고, 없으면 --from 의
      로컬 브랜치 끝 커밋에서 읽어 --root 로 옮긴다. 상태 파일만 두 곳에 다 없으면 새로 만들고 stderr 로 알린다.
      상태 파일의 생성 기록에 적힌 파일이 --root 에 남아 있으면(이미 로드맵을 만든 brief) 거절한다.
      원문은 받은 글자 그대로 싣는다 — 비밀값은 부르기 전에 가려져 있어야 한다.
      첫 줄: `short-brief: CREATED|EXISTING <brief 레포 상대경로>` | `short-brief: REFUSED <사유>`
  link-spec --spec <설계문서> --roadmap <로드맵 레포 상대경로>
      설계문서 머리에 `roadmap:` 줄을 더한다(머리가 없으면 만든다). 다른 값이 있으면 고치지 않는다.
      첫 줄: `spec-link: ADDED|PRESENT` | `spec-link: REFUSED <사유>`
  release --branch <에픽 브랜치> [--state <상태 파일 레포 상대경로>] [--roadmap-worktree <경로>]
      --root 의 worktree 가 쥔 그 브랜치를 놓는다(떨어진 HEAD). 브랜치는 지우지 않고 원격에 쓰지 않는다.
      --state 가 기본 브랜치(로컬에 받아 둔 `origin` 의 것 — 여기서 받아 오지 않는다)의 것과 다르면 그것으로 맞춰
      그 파일만 커밋한 뒤 놓는다. 놓은 뒤, 또는 이 worktree 가 그 브랜치를 쥐고 있지 않아 놓을 것이 없을 때
      (stderr 로 알린다) --roadmap-worktree 를 지운다. KEPT 로 멈췄으면 건드리지 않는다.
      첫 줄: `release: DONE`(로드맵 worktree 를 지우지 않았거나 그 자리에 아무것도 없었으면 ` — ` 뒤에 그 경로와
      이유. 지우려고 잠금을 푼 뒤에 실패했으면 그것도) | `release: KEPT <사유>`

종료 코드: 0 했다 · 1 하지 않았다 · 2 사용법 · 3 읽지 못함(사유에 「되돌리지 못했다」 가 있으면 하다가 실패했고
          그 파일이 남았다). 레포 설정의 알림과 경고는 stderr 로 낸다.
"""
from __future__ import annotations

import argparse
import contextlib
import json
import os
import posixpath
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Optional

sys.path.insert(0, str(Path(__file__).resolve().parent))
import conductor_ledger as L  # noqa: E402
import gh_repo  # noqa: E402
import legacy_names  # noqa: E402
import record_source  # noqa: E402
import repo_defaults  # noqa: E402
import roadmap_model as M  # noqa: E402
import roadmap_render as R  # noqa: E402
import roadmap_write as W  # noqa: E402
import section6  # noqa: E402
import state_path  # noqa: E402
import team_files  # noqa: E402
import team_layout  # noqa: E402
from check_brief import SPLIT_LINE_PREFIX, payload_is_split  # noqa: E402
from lookout_epics import doc_title  # noqa: E402

GENERATOR = Path(__file__).resolve().parent / "roadmap_write.py"
EPIC = "E1"
NONE = "없음"
GITHUB = "github.com"
DESIGN_TAIL = "-design"
ROADMAP_KEY = "roadmap"          # 설계문서 머리에서 로드맵을 가리키는 칸
ALIGN_MESSAGE = "docs(roadmap): 상태 파일을 기본 브랜치의 것으로 맞춘다"
ORIGINAL_HEADING = "## 원문"      # 의도 기록에서 사용자의 요청이 사는 절
NO_ORIGINAL = "원문을 찾지 못함"
SPLIT_WORD = SPLIT_LINE_PREFIX.split(" ")[0]
VERDICT = "single-roadmap: "
# 명령마다 하지 않고 끝낼 때의 첫 줄 머리 — 뒤에 사유가 붙는다.
STOPPED = {"make": VERDICT + "REFUSED", "path": "roadmap-path: REFUSED", "usable": "leader-usable: NO",
           "short-brief": "short-brief: REFUSED", "link-spec": "spec-link: REFUSED", "release": "release: KEPT"}


class Stop(Exception):
    """하지 않고 끝낸다 — 종료 코드와 사유."""

    def __init__(self, rc: int, why: str):
        super().__init__(why)
        self.rc = rc


def roadmap_folder_name(brief_name: str) -> str:
    """brief 파일 이름 → 로드맵 폴더 이름. 끝의 `-context.md` 나 옛 꼬리를 뗀다. 꼬리가 없으면 `.md` 만 뗀다."""
    stem = brief_name[:-len(".md")] if brief_name.endswith(".md") else brief_name
    for tail in (legacy_names.CONTEXT_TAIL, legacy_names.OLD_TAIL):
        if stem.endswith(tail):
            return stem[:-len(tail)]
    return stem


def _is_split(brief_text: str) -> bool:
    """나눈 일인가. brief §7 에 정해진 꼴이 아닌 `분해됨` 줄만 있으면 어느 쪽인지 가르지 못한 것이다."""
    if payload_is_split(brief_text):
        return True
    in7 = False
    for line in brief_text.split("\n"):   # §7 의 범위는 payload_is_split 과 같다
        if line.startswith("## 7."):
            in7 = True
        elif in7 and line.startswith("## "):
            break
        elif in7 and line.lstrip(" \t-*+>_`").startswith(SPLIT_WORD):
            raise Stop(3, "나눈 일인지 가르지 못했다 — brief §7 의 `%s` 줄이 정해진 꼴(`%s<로드맵 경로>`)이 아니다: 「%s」"
                       % (SPLIT_WORD, SPLIT_LINE_PREFIX, line.strip()))
    return False


def _folder(top: Path, key: str, say: bool = True) -> str:
    """레포 설정의 폴더 값(끝이 `/`). say 가 거짓이면 레포 설정의 알림과 경고를 내지 않는다."""
    try:
        result = repo_defaults.resolve(str(top))
    except repo_defaults.SettingsError as exc:
        raise Stop(3, str(exc))
    if result["errors"]:
        raise Stop(3, "레포 설정을 읽지 못해 %s 폴더를 정하지 못했다 — %s" % (key, result["errors"][0]))
    for line in result["notices"] + result["warnings"] if say else ():
        print("[spec-distill] " + line, file=sys.stderr)
    return result["values"][key]


def _roadmap_path(top: Path, brief: str, say: bool = True) -> str:
    """그 brief 의 로드맵 레포 상대경로."""
    return _folder(top, "roadmaps_dir", say) + roadmap_folder_name(os.path.basename(brief)) + "/roadmap.md"


def _git(top: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(["git", "-C", str(top), *args], stdin=subprocess.DEVNULL, capture_output=True)


def _said(p: subprocess.CompletedProcess) -> str:
    """git 이 댄 사유 한 줄."""
    return " / ".join((p.stderr or p.stdout).decode("utf-8", "replace").split("\n")).strip(" /") or "사유를 내지 않았다"


def _current_branch(top: Path) -> str:
    """지금 브랜치 이름. 브랜치 위가 아니면(detached HEAD) 빈 글자. 같은 이름의 태그가 있어도 `heads/` 가 붙지 않는다."""
    p = _git(top, "branch", "--show-current")
    if p.returncode != 0:
        raise Stop(3, "지금 브랜치를 읽지 못했다: %s" % _said(p))
    return p.stdout.decode("utf-8", "replace").strip()


def _read(path: str, keep_newlines: bool = False) -> str:
    try:
        return W.read(path, keep_newlines)
    except W.Refused as exc:
        raise Stop(3, str(exc))


def with_plan(state_text: str, section: str) -> str:
    """상태 파일의 `## 분해안` 절을 section 으로 바꾼 글 — 절이 없으면 끝에 붙인다."""
    lines = state_text.splitlines(keepends=True)
    heads = list(M._heading_indexes(lines))
    start = next((i for i in heads if (lines[i].rstrip() + " ").startswith(R.TABLE_HEADING + " ")), None)
    if start is None:
        return state_text.rstrip("\n") + "\n\n" + section
    end = next((i for i in heads if i > start), None)
    return "".join(lines[:start]) + section + ("" if end is None else "\n" + "".join(lines[end:]))


def _check_record(top: Path, state_text: str) -> None:
    try:
        left = sorted(p for p in W.read_record(state_text) if os.path.lexists(str(top / p)))
    except W.Refused as exc:
        raise Stop(3, "상태 파일의 생성 기록을 읽지 못했다: %s" % exc)
    if left:
        raise Stop(1, "상태 파일의 생성 기록에 적힌 파일이 남아 있다 — %s" % " · ".join(left))


def _tail(p: subprocess.CompletedProcess) -> str:
    """생성기가 댄 사유 — 거절은 표준 출력에, 사용법 오류와 죽은 흔적은 stderr 에 온다. 둘의 마지막 줄."""
    ends = [out.decode("utf-8", "replace").strip().splitlines()[-1:] for out in (p.stdout, p.stderr)]
    return " / ".join(line for end in ends for line in end) or "사유를 내지 않았다"


def _transact(txn: W.Txn, body) -> None:
    try:
        W.run_txn(txn, body)
    except OSError as exc:
        raise Stop(1, "쓰지 못했다: %s" % exc)
    except W.Refused as exc:   # 되돌리기가 다 되지 않았다 — 「만들지 않았다」(1)가 사실이 아니다
        raise Stop(3, str(exc))


def _writer(top: Path, *args: str) -> str:
    """로드맵 생성기의 명령 하나를 돌려 그 화면 글을 돌려준다."""
    p = subprocess.run([sys.executable, str(GENERATOR), *args], cwd=str(top), capture_output=True)
    if p.returncode != 0:
        raise Stop(1, "생성기가 실패했다(rc %d) — %s" % (p.returncode, _tail(p)))
    return p.stdout.decode("utf-8", "replace")


def _generate(top: Path, out: Path, state: Path, new_state: str, args: list) -> str:
    """상태 파일에 표를 쓰고 생성기를 불러 그 화면 글을 돌려준다. 실패하면 상태 파일은 원래 바이트로, 새 폴더와 새 파일은 없던 대로 되돌린다."""
    txn = W.Txn()
    said = []

    def body():
        txn.ensure_dir(out)
        for path in (out / "roadmap.md", out / (EPIC + ".md")):   # 생성기가 되돌리지 못하고 죽어도 남기지 않는다
            if not os.path.lexists(str(path)):
                txn.created.append(path)
        txn.write(state, new_state)
        said.append(_writer(top, "create", *args))

    _transact(txn, body)
    return "".join(said)


def _journaled(txn, journal: Path) -> None:
    """생성기가 적어 둔 「새로 만드는 자리」 가운데 지금 있는 것을 거래에 더한다. 다른 세션이 그사이에 만든 것은 거기 없거나
    생성기가 물렸으므로 지우지 않는다."""
    noted = {}
    for line in journal.read_text(encoding="utf-8").splitlines():
        try:
            kind, path = json.loads(line)
        except ValueError:   # 빈 줄이거나 쓰다 만 줄이다 — 적고 나서 만들므로 그 자리는 아직 만들지 않았다
            continue
        if kind == W.UNMADE:
            noted.pop(path, None)
        else:
            noted[path] = kind
    for path, kind in noted.items():
        made = txn.dirs if kind == "dir" else txn.created
        if Path(path) not in made and os.path.lexists(path):
            made.append(Path(path))


def _generate_team(top: Path, team: team_layout.Team, brief: str, state: Path, new_state, args: list) -> str:
    """원자료 사본을 만들고, 그 줄 수로 new_state 가 지은 상태 파일을 쓰고, 생성기를 불러 두 명령의 화면 글을 돌려준다.
    실패하면 상태 파일과 있던 원자료 사본은 원래 바이트로, 두 명령이 만든 파일과 폴더는 없던 대로 되돌린다."""
    txn = W.Txn()
    said = []
    out, original = top / team.dir, top / team.original
    copied = original.read_bytes() if original.is_file() and not original.is_symlink() else None

    def body(journal: Path):
        txn.ensure_dir(out)
        try:
            said.append(_writer(top, "original", "--brief", brief, "--out", str(out), "--journal", str(journal)))
            total = team_files.line_count(_read(str(original), keep_newlines=True).encode("utf-8"))
            txn.write(state, new_state(total))
            said.append(_writer(top, "create", "--layout", team_layout.LAYOUT_TEAM, "--journal", str(journal), *args))
        except BaseException:   # 앞 명령은 이미 끝났고 뒤 명령은 되돌리지 못하고 죽었을 수 있다 — 만든 것을 거래에 적는다
            _journaled(txn, journal)
            if copied is not None and original.read_bytes() != copied:   # 있던 사본의 끝에 이번 brief 의 말이 붙었다
                txn.saved[original] = copied
            raise

    with tempfile.TemporaryDirectory() as tmp:
        journal = Path(tmp) / "made"
        journal.touch()
        _transact(txn, lambda: body(journal))
    return "".join(said)


def _check_args(a) -> None:
    for flag in ("name", "intent", "scope", "paths", "branch", "spec", "flow", "output", "approval"):
        value = getattr(a, flag)
        if value is not None and (not value.strip() or len(value.splitlines()) != 1):
            raise W.Usage("--%s 는 비지 않은 한 줄이다: %r" % (flag, value))
    if not M.DATE_RE.fullmatch(a.date):
        raise W.Usage("--date 는 YYYY-MM-DD 다: %r" % a.date)
    if (a.flow is None) != (a.output is None):
        raise W.Usage("--flow 와 --output 은 함께 준다")
    if a.spec is not None and a.branch is None:
        raise W.Usage("--spec 을 주면 --branch 도 준다 — 그 설계문서의 작업 브랜치다")
    if a.spec is not None and os.path.isabs(a.spec):
        raise W.Usage("--spec 은 레포 상대경로다: %s" % a.spec)


def _epic_branch(a, current: str) -> str:
    """에픽 브랜치. 묶음 에픽은 지금 브랜치를 쓰지 않는다 — 로드맵 PR 이 그 브랜치를 머지하면 시작 전부터 머지된 에픽이 된다."""
    if a.branch is None and not current:
        raise Stop(3, "브랜치 위가 아니라(detached HEAD) 에픽 브랜치 이름을 짓지 못했다 — --branch 를 준다")
    branch = a.branch or current + "-e1"
    if a.spec is None and branch == current:
        raise Stop(1, "에픽 브랜치가 지금 브랜치와 같다: %s" % branch)
    return branch


def _default_branch(top: Path) -> tuple:
    """(기본 브랜치 이름, None) 또는 (None, 알 수 없는 까닭)."""
    try:
        return repo_defaults.default_branch(str(top))[1:]
    except repo_defaults.SettingsError as exc:
        return None, str(exc)


def cmd_make(a, root: Path) -> int:
    _check_args(a)
    top = W.git_top(root)
    brief = str(root / a.brief)
    W.rel(top, brief)   # 레포 밖이면 사용법 오류
    try:
        audit, state = legacy_names.siblings(brief)
    except ValueError:
        raise W.Usage("--brief 는 .md 파일이다: %s" % a.brief)
    brief_text, audit_text, state_text = _read(brief), _read(audit), _read(state, keep_newlines=True)
    if _is_split(brief_text):
        raise Stop(1, "brief §7 에 `분해됨` 줄이 있다 — 나눈 일이다: %s" % a.brief)
    _check_record(top, state_text)
    title = doc_title(brief_text, "")
    if not title:
        raise Stop(3, "brief 에 제목(`# `) 줄이 없다: %s" % a.brief)
    branch = _epic_branch(a, _current_branch(top))
    default, why = _default_branch(top)
    if default is None:
        print("[spec-distill] 에픽 브랜치 %s 가 기본 브랜치인지 확인하지 못했다 — %s" % (branch, why), file=sys.stderr)
    elif branch == default:   # 리더가 지금 자리에서 그 브랜치를 놓고, 에픽의 커밋이 기본 브랜치에 쌓인다
        raise Stop(1, "에픽 브랜치가 기본 브랜치다: %s" % branch)
    if a.spec is not None and _committed(top, branch, a.spec) is None:   # 리더는 이 브랜치에서 설계문서를 찾는다
        raise Stop(1, "브랜치 %s 에 커밋된 설계문서가 없다: %s" % (branch, a.spec))
    try:
        non_s, s_ids, _k = M.brief_universe(brief_text, audit_text)
    except M.FormatError as exc:
        raise Stop(3, "번호를 셀 수 없다: %s" % exc)
    points = a.spec if a.layout is None else None   # 새 형식에는 설계문서를 가리키는 블록이 없다
    row = R.Row(EPIC, a.name, R.KIND_BRANCH if points else R.KIND_BUNDLE, points or "", a.intent, a.scope,
                deps=NONE, branch=branch, reserved=a.paths, ids=sorted(non_s | s_ids, key=M.id_sort_key),
                extras={"흐름": a.flow, "산출물": a.output} if a.flow else {})
    roadmap = _roadmap_path(top, brief)
    out = (top / roadmap).parent
    args = ["--brief", brief, "--audit", audit, "--plan-table", state, "--out", str(out),
            "--title=" + title, "--date", a.date, "--approval=" + a.approval]

    def new_state(total: Optional[int] = None) -> str:
        """표를 넣은 상태 파일 글. total 은 원자료 사본의 줄 수다 — 에픽 하나가 그 전부를 맡는다."""
        row.ranges = [] if total is None else [(1, total)]
        return with_plan(state_text, R.format_table([row], a.layout) + "\n승인: 「%s」\n" % a.approval)

    if a.layout is None:
        said = _generate(top, out, Path(state), new_state(), args)
    else:
        folder, name = posixpath.split(posixpath.dirname(roadmap))
        said = _generate_team(top, team_layout.Team(folder + "/", name), brief, Path(state), new_state, args)
    print(VERDICT + "CREATED " + roadmap)
    sys.stdout.write(said)   # 생성기의 알림(위험 번호를 줄 순서로 매겼다 등)을 버리지 않는다
    return 0


def cmd_path(a, root: Path) -> int:
    brief = str(root / a.brief)
    if _is_split(_read(brief)):
        print("roadmap-path: SPLIT")
        return 1
    print("roadmap-path: NAMED " + _roadmap_path(W.git_top(root), brief, say=False))
    return 0


# ── 짧은 brief ───────────────────────────────────────────────────────────────

def _inside(value: str) -> Optional[str]:
    """레포 상대경로를 다듬은 글. 절대경로 · 레포 밖 · 비었거나 여러 줄이면 None."""
    norm = posixpath.normpath(value)
    if not value.strip() or len(value.splitlines()) != 1 or norm.startswith("/") or norm.split("/")[0] in (".", ".."):
        return None
    return norm


def _head_end(lines: list, what: str) -> Optional[int]:
    """머리를 닫는 `---` 줄의 자리. 머리가 없으면 None, 닫히지 않았으면 읽지 못한 것이다."""
    if lines[0].rstrip("\r") != "---":
        return None
    for i, line in enumerate(lines[1:], 1):
        if line.rstrip("\r") == "---":
            return i
    raise Stop(3, "머리의 `---` 가 닫히지 않았다: %s" % what)


def _blob(top: Path, commit: str, path: str) -> Optional[str]:
    """그 커밋에 있는 일반 파일의 blob 번호. 없으면 None."""
    p = _git(top, "ls-tree", "-z", "--full-tree", commit, "--", path)
    if p.returncode != 0:
        raise Stop(3, "커밋 %s 의 파일 목록을 읽지 못했다: %s" % (commit[:8], _said(p)))
    entry = p.stdout.split(b"\0")[0].decode("utf-8", "replace")
    if not entry:
        return None
    mode, _kind, sha = entry.split("\t", 1)[0].split(" ")
    if not mode.startswith("100"):
        raise Stop(3, "커밋 %s 의 %s 는 일반 파일이 아니다" % (commit[:8], path))
    return sha


def _committed(top: Path, branch: str, path: str) -> Optional[str]:
    """로컬 브랜치 끝 커밋에 있는 그 파일의 글(줄바꿈 그대로). 없으면 None."""
    tip = _git(top, "rev-parse", "--verify", "--quiet", "refs/heads/%s^{commit}" % branch)
    if tip.returncode != 0:
        raise Stop(3, "브랜치 %s 를 찾지 못했다" % branch)
    sha = _blob(top, tip.stdout.decode("ascii").strip(), path)
    if sha is None:
        return None
    p = _git(top, "cat-file", "blob", sha)
    if p.returncode != 0:
        raise Stop(3, "브랜치 %s 의 %s 를 읽지 못했다: %s" % (branch, path, _said(p)))
    try:
        return p.stdout.decode("utf-8")
    except UnicodeDecodeError:
        raise Stop(3, "브랜치 %s 의 %s 가 UTF-8 글이 아니다" % (branch, path))


def _find(top: Path, path: str, branch: Optional[str]) -> tuple:
    """(글, 이 worktree 에 있나) — 이 worktree 의 파일이 먼저고, 없으면 그 브랜치에 커밋된 것이다. 두 곳에 다 없으면 글이 None."""
    if os.path.lexists(str(top / path)):
        return _read(str(top / path), keep_newlines=True), True
    if branch is None:
        raise Stop(3, "이 worktree 에 없다: %s (--from 을 주지 않아 다른 브랜치는 보지 않았다)" % path)
    return _committed(top, branch, path), False


def _here_or_committed(top: Path, path: str, branch: Optional[str]) -> tuple:
    """`_find` 와 같되, 두 곳에 다 없으면 멈춘다."""
    text, here = _find(top, path, branch)
    if text is None:
        raise Stop(3, "이 worktree 에도 브랜치 %s 에도 없다: %s" % (branch, path))
    return text, here


def _original_section(record: str, what: str) -> Optional[str]:
    """의도 기록의 `## 원문` 절에 있는 사용자의 글 — 절 전체가 펜스 하나면 그 안의 글이다. 절이 없거나 비었으면 None."""
    text = record.replace("\r\n", "\n")
    fences = section6.fence_spans(text)
    heads, pos = [], 0
    for line in text.split("\n"):
        if line.startswith("## ") and not any(a <= pos < b for a, b in fences):   # 요청 속의 제목 줄에서 끊지 않는다
            heads.append((pos, line.rstrip(), pos + len(line) + 1))
        pos += len(line) + 1
    hits = [i for i, (_at, line, _next) in enumerate(heads) if line == ORIGINAL_HEADING]
    if len(hits) > 1:
        raise Stop(3, "의도 기록에 `%s` 절이 %d개다: %s" % (ORIGINAL_HEADING, len(hits), what))
    if not hits:
        return None
    end = heads[hits[0] + 1][0] if hits[0] + 1 < len(heads) else len(text)
    body = text[heads[hits[0]][2]:end].strip("\n")
    if section6.fence_spans_in(body) == [(0, len(body))]:
        lines = body.split("\n")
        if len(lines) < 2 or set(lines[-1].strip()) != {lines[0].lstrip()[0]}:
            raise Stop(3, "의도 기록의 `%s` 절 펜스가 닫히지 않았다: %s" % (ORIGINAL_HEADING, what))
        body = "\n".join(lines[1:-1])
    return body if body.strip() else None


def _s1_item(original: Optional[str]) -> str:
    if original is None:
        return record_source.rs.anchor_line(record_source.FIRST_LABEL) + " " + NO_ORIGINAL
    found = record_source.problems(original)
    if found:
        raise Stop(1, "원문에 brief 문법이 받지 않는 줄이 있어 그대로 싣지 못한다 — 원문 %s" % " · ".join(
            "%d째 줄(%s)" % (n, record_source.reason_text(why)) for n, why in found))
    return record_source.first_cell_item(original)


def _state_text(title: str, made: str) -> str:
    """새 상태 파일의 글. made 는 무엇에서 만들었는지 적는 한 줄이다."""
    return "---\ntype: %s\n---\n\n# %s — 상태\n\n%s" % (legacy_names.CONTEXT_STATE, title, made)


def _short_texts(spec: str, title: str, stem: str, original: Optional[str]) -> tuple:
    """(brief, audit, 상태 파일) 의 글. 설계문서에 있는 내용은 옮기지 않고 가리킨다."""
    follow = "설계문서 %s 대로 한다" % spec
    made = "> 설계문서 %s 에서 만든 짧은 brief 다. 설계문서의 내용은 옮기지 않았다.\n" % spec
    seen = "여기 옮기지 않았다 — 설계문서를 본다."
    brief = ("---\nname: %s\ntype: %s\naudit_file: %s.audit.md\nuser_sourced_items:\n  - id: C1\n    source: chosen\n"
             "    status: confirmed\n    statement: \"%s\"\n---\n\n# %s\n\n%s"
             % (stem, legacy_names.CONTEXT_BRIEF, stem, follow, title, made))
    for head, body in (("0. 한눈에", follow + "."), ("1. Goal · Non-goal", seen),
                       ("2. 제약", "- ☑ confirmed **C1** — " + follow), ("3. Open Questions", seen),
                       ("4. External Landscape", seen), ("5. 기각 · Blind Spots", seen),
                       ("6. 사용자 원문", _s1_item(original)), ("7. Next Action", "로드맵의 에픽 하나로 이어 간다.")):
        brief += "\n## %s\n\n%s\n" % (head, body)
    audit = ("---\ntype: %s\n---\n\n# %s — audit\n\n%s\n## 6. 사용자 원문\n\nbrief 의 같은 절이 전부다.\n"
             % (legacy_names.CONTEXT_AUDIT, title, made))
    try:
        non_s, s_ids, _k = M.brief_universe(brief, audit)
    except M.FormatError as exc:
        raise Stop(1, "만들 brief 의 번호를 셀 수 없다: %s" % exc)
    if (non_s, s_ids) != ({"C1"}, {"S1"}):
        raise Stop(1, "만들 brief 의 번호가 C1 · S1 만이 아니다: %s" % " · ".join(sorted(non_s | s_ids, key=M.id_sort_key)))
    return brief, audit, _state_text(title, made)


def _existing(top: Path, brief: str, branch: Optional[str]) -> int:
    """온전한 brief 가 있다 — 새로 만들지 않고, 셋 가운데 이 worktree 에 없는 것만 그 브랜치에서 옮긴다.
    상태 파일은 brief 보다 늦게 생긴 형식이라 옛 일에는 없다. 그것만 두 곳에 다 없으면 새로 만든다."""
    if not brief.endswith(".md"):
        raise Stop(3, "설계문서가 가리키는 brief 가 .md 파일이 아니다: %s" % brief)
    audit, state = legacy_names.siblings(brief)
    found = {path: _here_or_committed(top, path, branch) for path in (brief, audit)}
    found[state] = _find(top, state, branch)
    made = found[state][0] is None
    if made:
        title = doc_title(found[brief][0], posixpath.basename(brief)[:-len(".md")])
        found[state] = _state_text(title, "> %s 의 상태 파일이 없어 새로 만들었다.\n" % brief), False
    _check_record(top, found[state][0])   # `make` 가 거절할 brief 다 — 설계문서를 고치기 전에 멈춘다
    _write_all({top / path: text for path, (text, here) in found.items() if not here})
    if made:
        print("[spec-distill] 상태 파일이 이 worktree 에도 브랜치 %s 에도 없어 새로 만들었다: %s" % (branch, state), file=sys.stderr)
    print("short-brief: EXISTING " + brief)
    return 0


def cmd_short_brief(a, root: Path) -> int:
    top, spec_path = W.git_top(root), root / a.spec
    if spec_path.suffix != ".md":
        raise W.Usage("--spec 은 .md 파일이다: %s" % a.spec)
    spec_text = _read(str(spec_path))
    spec = W.rel(W.git_top(spec_path), spec_path)   # 설계문서는 다른 worktree 에 있을 수 있다
    _head_end(spec_text.split("\n"), spec)
    source = M.unquote(legacy_names.source_of(M.frontmatter(spec_text)))
    original = None
    if source:
        path = _inside(source)
        if path is None:
            raise Stop(3, "설계문서의 %s 가 레포 상대경로가 아니다: %s" % (legacy_names.HEAD_KEY, source))
        text, _here = _here_or_committed(top, path, a.from_branch)
        kind = M.unquote(M.frontmatter(text).get("type", ""))
        if legacy_names.kind_matches(kind, legacy_names.CONTEXT_BRIEF):
            return _existing(top, path, a.from_branch)
        if kind == record_source.INTENT_RECORD:
            original = _original_section(text, path)
            if original is None:
                print("[spec-distill] 의도 기록에 `%s` 절이 없거나 비었다: %s" % (ORIGINAL_HEADING, path), file=sys.stderr)
    if original is None and a.origin is not None:
        original = _read(str(root / a.origin)).strip("\n")
        if not original.strip():   # 원문이 없으면 --origin 을 빼고 부른다 — 빈 파일은 옮겨 적다 실패한 것이다
            raise Stop(3, "--origin 파일이 비었다: %s" % a.origin)
    stem = spec_path.stem
    stem = (stem[:-len(DESIGN_TAIL)] if stem.endswith(DESIGN_TAIL) else stem) + legacy_names.CONTEXT_TAIL
    brief = _folder(top, legacy_names.SETTING_KEY) + stem + ".md"
    audit, state = legacy_names.siblings(brief)
    taken = [p for p in (brief, audit, state) if os.path.lexists(str(top / p))]
    if taken:
        raise Stop(1, "같은 이름의 파일이 이미 있다 — %s" % " · ".join(taken))
    texts = _short_texts(spec, doc_title(spec_text, spec_path.stem), stem, original)
    _write_all({top / audit: texts[1], top / state: texts[2], top / brief: texts[0]})
    print("short-brief: CREATED " + brief)
    return 0


def _write_all(files: dict) -> None:
    """파일들을 모두 쓰거나, 실패하면 모두 쓰기 전대로 되돌린다."""
    txn = W.Txn()

    def body():
        for path, text in files.items():
            txn.ensure_dir(path.parent)
            txn.write(path, text)

    _transact(txn, body)


# ── 설계문서 머리 ────────────────────────────────────────────────────────────

def cmd_link_spec(a, root: Path) -> int:
    roadmap, spec = _inside(a.roadmap), Path(os.path.realpath(str(root / a.spec)))
    if roadmap is None:
        raise W.Usage("--roadmap 은 레포 상대경로다: %r" % a.roadmap)
    text = _read(str(spec), keep_newlines=True)
    lines = text.split("\n")   # M.frontmatter 와 같은 줄 나눔
    end, have = _head_end(lines, a.spec), M.frontmatter(text).get(ROADMAP_KEY)
    if have is not None:
        if M.unquote(have) != roadmap:
            raise Stop(1, "`%s:` 줄에 다른 값이 있다: %s" % (ROADMAP_KEY, have or "빈 값"))
        print("spec-link: PRESENT")
        return 0
    cr = "\r" if lines[0].endswith("\r") else ""
    line = "%s: %s%s" % (ROADMAP_KEY, roadmap, cr)
    new = ["---" + cr, line, "---" + cr, cr] + lines if end is None else lines[:end] + [line] + lines[end:]
    _write_all({spec: "\n".join(new)})
    print("spec-link: ADDED")
    return 0


# ── 작업 브랜치 놓기 ─────────────────────────────────────────────────────────

def _changes(top: Path) -> list:
    """커밋하지 않은 변경 — 추적하지 않는 파일도 하나씩 센다. 이 레포에 등록된 다른 worktree 의 자리는 변경이 아니다."""
    p = _git(top, "status", "--porcelain", "-z", "--no-renames", "--untracked-files=all")
    if p.returncode != 0:
        raise Stop(3, "커밋하지 않은 변경이 있는지 읽지 못했다: %s" % _said(p))
    entries = [e for e in p.stdout.decode("utf-8", "replace").split("\0") if e]
    try:
        others = {w["path"] for w in L.worktrees(top)}
    except L.Fail as exc:   # 목록을 모르면 거르지 않는다
        others = set()
        print("[spec-distill] worktree 목록을 읽지 못해 안쪽 worktree 도 변경으로 셌다 — %s" % exc, file=sys.stderr)
    # git 은 안쪽 저장소를 펼치지 않고 `?? <경로>/` 한 줄로 낸다
    return [e[3:] for e in entries
            if not (e.startswith("?? ") and e.endswith("/") and str((top / e[3:]).resolve()) in others)]


def _align_state(top: Path, state: str) -> None:
    """상태 파일이 기본 브랜치의 것과 다르면 그것으로 맞춰 그 파일만 커밋한다. 실패하면 파일을 되돌리고 멈춘다."""
    try:
        default, _short, why = repo_defaults.default_branch(str(top))
    except repo_defaults.SettingsError as exc:
        raise Stop(3, str(exc))
    if default is None:
        raise Stop(3, why)
    want, have = _blob(top, default, state), _blob(top, "HEAD", state)
    if want is None:
        print("[spec-distill] 기본 브랜치(커밋 %s)에 상태 파일이 없어 맞추지 않았다: %s" % (default[:8], state), file=sys.stderr)
    if want is None or have is None or want == have:   # 작업 브랜치에 없으면 합칠 때 부딪칠 것도 없다
        return
    done = _git(top, "--literal-pathspecs", "checkout", "--quiet", default, "--", state)
    if done.returncode == 0:
        done = _git(top, "--literal-pathspecs", "commit", "--quiet", "--only", "-m", ALIGN_MESSAGE, "--", state)
    if done.returncode != 0:
        why = "상태 파일을 맞춘 커밋이 실패했다: %s" % _said(done)
        back = _git(top, "--literal-pathspecs", "checkout", "--quiet", "HEAD", "--", state)
        if back.returncode != 0:
            raise Stop(3, "%s / %s 를 되돌리지 못했다: %s" % (why, state, _said(back)))
        raise Stop(1, why)


def _drop_worktree(top: Path, path: Path) -> Optional[str]:
    """그 worktree 를 지우고 None, 지우지 않았으면 판정 줄에 붙일 글. 살피고 지우는 일은 리더의 정리와 같은 함수가 한다."""
    try:
        os.lstat(str(path))
    except FileNotFoundError:
        return "로드맵 worktree 자리에 아무것도 없다 — 지운 것이 없다: %s" % path
    except OSError as exc:
        return "로드맵 worktree 를 지우지 않았다: %s (그 자리를 확인하지 못했다: %s)" % (path, exc.strerror or exc)
    done = []
    try:
        L.require_user_worktree(top, path)
        plan, held = L._plan_and_held(top, path, False)
        inner = [w["path"] for w in plan if w["path"] != str(path.resolve())]
        if inner:   # 받은 경로 하나만 지운다 — 안의 것은 남의 자리일 수 있다
            held.insert(0, "안에 다른 worktree 가 있다: %s" % " · ".join(inner))
        if not held:
            with contextlib.redirect_stdout(sys.stderr):   # 표준 출력의 첫 줄은 판정이다
                L._show_ignored(plan, path)
            L._remove_worktree(top, plan[0], done)
    except Exception as exc:   # 브랜치는 이미 놓았거나 쥐고 있지 않았다 — 여기서 무엇이 실패해도 「놓지 않았다」 가 되지 않는다
        held = [str(exc) if isinstance(exc, L.Fail) else "%s: %s" % (type(exc).__name__, exc)]
        if any(unlocked and not removed for _path, unlocked, removed in done):
            held.append("잠금은 풀었고 다시 잠그지 않았다")
    if not held:
        return None
    return "로드맵 worktree 를 지우지 않았다: %s (%s)" % (path, " / ".join(" / ".join(held).splitlines()))


def cmd_release(a, root: Path) -> int:
    top, state = W.git_top(root), None
    if a.state is not None:
        state = _inside(a.state)
        if state is None:
            raise W.Usage("--state 는 레포 상대경로다: %r" % a.state)
    current = _current_branch(top)
    if current != a.branch:
        print("[spec-distill] 이 worktree 는 %s 를 쥐고 있지 않다(지금 %s) — 놓을 것이 없다"
              % (a.branch, current or "브랜치 위가 아니다"), file=sys.stderr)
    else:
        changes = _changes(top)
        if changes:
            raise Stop(1, "커밋하지 않은 변경이 있다 — %s" % " · ".join(changes))
        if state is not None:
            _align_state(top, state)
        done = _git(top, "switch", "--detach")
        if _current_branch(top) == a.branch:
            raise Stop(1, "브랜치를 놓지 못했다: %s" % _said(done))
    line = "release: DONE"
    if a.roadmap_worktree is not None:
        left = _drop_worktree(top, root / a.roadmap_worktree)
        if left:
            line += " — " + left
    print(line)
    return 0


# ── 갈 수 있는 일 ────────────────────────────────────────────────────────────

def _check_spec_tree(root: Path, spec: Path) -> None:
    """설계문서가 있는 작업 트리가 root 의 것과 다르거나, 링크를 거치거나, 기본 브랜치 위이거나, 그런지 확인하지 못했으면 멈춘다."""
    if not spec.is_file():
        raise Stop(3, "설계문서를 찾지 못했다: %s" % spec)
    try:
        top = W.git_top(spec.parent)
    except W.Usage as exc:
        raise Stop(3, "설계문서가 있는 git 작업 트리를 찾지 못했다: %s — %s" % (spec, exc))
    try:
        here = W.git_top(root)
    except W.Usage as exc:
        raise Stop(3, "이 세션의 git 작업 트리를 찾지 못했다: %s — %s" % (root, exc))
    if top != here:
        raise Stop(1, "설계문서가 이 세션과 다른 작업 트리에 있다: %s (이 세션 %s)" % (top, here))
    why = state_path.inside_root(state_path.physical_cwd_prefix(str(spec), os.getcwd()), str(top))   # 승인 줄 · 커밋 펜스와 같은 판정
    if why:
        raise Stop(1, "설계문서가 작업 트리 밖이거나 링크를 거친다 — %s: %s" % (spec, why))
    branch = _current_branch(top)
    if not branch:
        return
    default, why = _default_branch(top)
    if default is None:
        raise Stop(3, "설계문서의 브랜치 %s 가 기본 브랜치인지 확인하지 못했다 — %s" % (branch, why))
    if branch == default:
        raise Stop(1, "설계문서가 있는 작업 트리가 기본 브랜치 %s 위다 — 리더로 넘기려면 설계문서를 고쳐 커밋해야 하는데 "
                      "기본 브랜치에는 직접 커밋하지 않는다" % branch)


def cmd_usable(a, root: Path) -> int:
    if a.spec is not None and not a.spec.strip():
        raise W.Usage("--spec 이 비었다 — 설계문서의 절대경로를 넣어 다시 부른다")
    try:
        host = gh_repo.gh_slug(str(root))[0]
        gh_repo.gh_exe()
    except gh_repo.GhStop as exc:
        raise Stop(1, str(exc))
    if host != GITHUB and not gh_repo.gh_knows_host(host):   # 못 읽은 목록도 「찾지 못했다」 다 — GitHub 이 아니라고 단정하지 않는다
        raise Stop(1, "origin 의 호스트 %s 를 gh 의 로그인 목록(hosts.yml)에서 찾지 못했다 — GitHub Enterprise 면 "
                      "gh auth login --hostname %s 뒤 다시 부른다" % (host, host))
    if a.spec is not None:
        _check_spec_tree(root, root / a.spec)
    print("leader-usable: YES")
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="single_roadmap.py", description="나누지 않은 일을 에픽 하나짜리 로드맵으로 넘긴다.")
    ap.add_argument("--root")
    sub = ap.add_subparsers(dest="cmd", required=True)
    m = sub.add_parser("make")
    for flag in ("--brief", "--name", "--intent", "--scope", "--approval", "--date"):
        m.add_argument(flag, required=True)
    m.add_argument("--spec")
    m.add_argument("--branch")
    m.add_argument("--paths", default=NONE)
    m.add_argument("--flow")
    m.add_argument("--output")
    m.add_argument("--layout", choices=team_layout.LAYOUTS)
    p = sub.add_parser("path")
    p.add_argument("--brief", required=True)
    u = sub.add_parser("usable")
    u.add_argument("--spec")
    b = sub.add_parser("short-brief")
    b.add_argument("--spec", required=True)
    b.add_argument("--origin")
    b.add_argument("--from", dest="from_branch")
    k = sub.add_parser("link-spec")
    k.add_argument("--spec", required=True)
    k.add_argument("--roadmap", required=True)
    e = sub.add_parser("release")
    e.add_argument("--branch", required=True)
    e.add_argument("--state")
    e.add_argument("--roadmap-worktree")
    return ap


COMMANDS = {"make": cmd_make, "path": cmd_path, "usable": cmd_usable, "short-brief": cmd_short_brief,
            "link-spec": cmd_link_spec, "release": cmd_release}


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    a = build_parser().parse_args(argv)
    try:
        return COMMANDS[a.cmd](a, Path(os.path.abspath(a.root or os.getcwd())))
    except W.Usage as exc:
        print("[spec-distill] 사용법 오류 — %s" % exc, file=sys.stderr)
        return 2
    except Stop as exc:
        print(STOPPED[a.cmd] + " " + " / ".join(str(exc).splitlines()))   # 사유가 여러 줄이어도 판결은 첫 줄 하나다
        return exc.rc
    except Exception as exc:   # 어떤 오류도 만든 것으로 내지 않는다 — 쓴 것은 run_txn 이 되돌렸다
        print(STOPPED[a.cmd] + " 내부 오류 %s: %s" % (type(exc).__name__, exc))
        return 1


if __name__ == "__main__":
    sys.exit(main())
