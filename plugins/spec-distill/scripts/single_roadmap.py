#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""single_roadmap.py — 나누지 않은 일로 에픽 하나(E1)짜리 로드맵을 만든다. 옛 형식 로드맵에만 쓴다.

명령줄:
  single_roadmap.py [--root <레포>] make --brief <brief> [--spec <설계문서 레포 상대경로>]
                    --name <에픽 이름> --intent <한 줄> --scope <한 줄> [--paths <경로 예약>]
                    [--branch <에픽 브랜치>] [--flow <흐름> --output <산출물>]
                    --approval <고른 글> --date <YYYY-MM-DD>
      --spec 이 있으면 설계문서를 가리키는 브랜치 에픽(--branch 가 있어야 한다), 없으면 묶음 에픽이다.
      묶음 에픽의 브랜치는 --branch 가 없으면 `<지금 브랜치>-e1` 이다.
      brief 옆 상태 파일의 `## 분해안` 절에 한 줄짜리 표를 쓰고 `roadmap_write.py create` 를 부른다.
      상대 경로는 --root(없으면 지금 폴더) 기준이다. brief 는 고치지 않는다. 커밋하지 않는다.

종료 코드: 0 만들었다 · 1 만들지 않았다 · 2 사용법 · 3 읽지 못함(사유에 「되돌리지 못했다」 가 있으면
          만들다 실패했고 그 파일이 남았다)
첫 줄: `single-roadmap: CREATED <로드맵 레포 상대경로>` | `single-roadmap: REFUSED <사유>`
"""
from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import legacy_names  # noqa: E402
import repo_defaults  # noqa: E402
import roadmap_model as M  # noqa: E402
import roadmap_render as R  # noqa: E402
import roadmap_write as W  # noqa: E402
from check_brief import payload_is_split  # noqa: E402
from lookout_epics import doc_title  # noqa: E402

GENERATOR = Path(__file__).resolve().parent / "roadmap_write.py"
EPIC = "E1"
NONE = "없음"
VERDICT = "single-roadmap: "


class Stop(Exception):
    """만들지 않고 끝낸다 — 종료 코드와 사유."""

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


def _roadmaps_dir(top: Path) -> str:
    try:
        result = repo_defaults.resolve(str(top))
    except repo_defaults.SettingsError as exc:
        raise Stop(3, str(exc))
    if result["errors"]:
        raise Stop(3, "레포 설정을 읽지 못해 로드맵 폴더를 정하지 못했다 — %s" % result["errors"][0])
    for line in result["notices"] + result["warnings"]:
        print("[spec-distill] " + line, file=sys.stderr)
    return result["values"]["roadmaps_dir"]


def _current_branch(top: Path) -> str:
    """지금 브랜치 이름. 브랜치 위가 아니면(detached HEAD) 빈 글자."""
    p = subprocess.run(["git", "-C", str(top), "symbolic-ref", "--short", "-q", "HEAD"], capture_output=True)
    if p.returncode not in (0, 1):   # 1 은 브랜치 위가 아니라는 답이다
        raise Stop(3, "지금 브랜치를 읽지 못했다: %s" % p.stderr.decode("utf-8", "replace").strip())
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
        p = subprocess.run([sys.executable, str(GENERATOR), "create"] + args, cwd=str(top), capture_output=True)
        if p.returncode != 0:
            raise Stop(1, "생성기가 실패했다(rc %d) — %s" % (p.returncode, _tail(p)))
        said.append(p.stdout.decode("utf-8", "replace"))

    try:
        W.run_txn(txn, body)
    except OSError as exc:
        raise Stop(1, "쓰지 못했다: %s" % exc)
    except W.Refused as exc:   # 되돌리기가 다 되지 않았다 — 「만들지 않았다」(1)가 사실이 아니다
        raise Stop(3, str(exc))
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
    if payload_is_split(brief_text):
        raise Stop(1, "brief §7 에 `분해됨` 줄이 있다 — 나눈 일이다: %s" % a.brief)
    _check_record(top, state_text)
    title = doc_title(brief_text, "")
    if not title:
        raise Stop(3, "brief 에 제목(`# `) 줄이 없다: %s" % a.brief)
    branch = _epic_branch(a, _current_branch(top))
    try:
        non_s, s_ids, _k = M.brief_universe(brief_text, audit_text)
    except M.FormatError as exc:
        raise Stop(3, "번호를 셀 수 없다: %s" % exc)
    row = R.Row(EPIC, a.name, R.KIND_BRANCH if a.spec else R.KIND_BUNDLE, a.spec or "", a.intent, a.scope,
                deps=NONE, branch=branch, reserved=a.paths, ids=sorted(non_s | s_ids, key=M.id_sort_key),
                extras={"흐름": a.flow, "산출물": a.output} if a.flow else {})
    section = R.format_table([row]) + "\n승인: 「%s」\n" % a.approval
    folder = _roadmaps_dir(top) + roadmap_folder_name(os.path.basename(brief))
    said = _generate(top, top / folder, Path(state), with_plan(state_text, section),
                     ["--brief", brief, "--audit", audit, "--plan-table", state, "--out", str(top / folder),
                      "--title=" + title, "--date", a.date, "--approval=" + a.approval])
    print(VERDICT + "CREATED " + folder + "/roadmap.md")
    sys.stdout.write(said)   # 생성기의 알림(위험 번호를 줄 순서로 매겼다 등)을 버리지 않는다
    return 0


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="single_roadmap.py", description="에픽 하나짜리 로드맵을 만든다.")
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
    return ap


COMMANDS = {"make": cmd_make}


def main(argv=None) -> int:
    sys.stdout.reconfigure(encoding="utf-8")
    a = build_parser().parse_args(argv)
    try:
        return COMMANDS[a.cmd](a, Path(os.path.abspath(a.root or os.getcwd())))
    except W.Usage as exc:
        print("[spec-distill] 사용법 오류 — %s" % exc, file=sys.stderr)
        return 2
    except Stop as exc:
        print(VERDICT + "REFUSED %s" % exc)
        return exc.rc
    except Exception as exc:   # 어떤 오류도 만든 것으로 내지 않는다 — 쓴 것은 run_txn 이 되돌렸다
        print(VERDICT + "REFUSED 내부 오류 %s: %s" % (type(exc).__name__, exc))
        return 1


if __name__ == "__main__":
    sys.exit(main())
