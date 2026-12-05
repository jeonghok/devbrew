#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""pr_confirm.py — PR 전 확인이 쓰는 승인 기록을 한 곳에 모아 보인다(설계 §4.1 「승인 기록 다시 보이기」 · AC26).

명령줄: pr_confirm.py [--root <레포>] --roadmap R --epic E --spec <설계문서 | INTENT.md 절대경로> (--pr N | --job J --plan n)
  첫 줄 `PR 전 확인 — <에픽> · <PR #N | 과제 계획 n>`, 절마다 고른 줄 그대로이거나 `없음 — <어디에 없었나>`, 끝 줄은 되묻는 글.
  옛 형식은 `--pr`, team 형식은 `--job` · `--plan` 을 받는다. 읽기만 한다 — 기계 상태 · 설계문서 · git 에 쓰지 않는다.
  종료 코드 0 냄 · 2 사용법 · 3 읽지 못함(설계문서 · 하위 명령)
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path
from typing import List, Optional, Tuple

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conductor_ledger as L  # noqa: E402
import conductor_state as cs  # noqa: E402
import roadmap_model  # noqa: E402
import state_path  # noqa: E402
import team_layout  # noqa: E402

PREFIX = "[spec-distill] "
NONE = "없음 — "
LAST_LINE = "하신 적 없는 승인이나 말이 있으면 머지하지 말고 알려 달라."
TEAM_RECORD_HEADING = "## 결정 기록"
PARALLEL_PREFIX = "- 병렬 답 · "
HEARD_MARK = "담당자 세션에서 들음"
ASK_HEAD, ANSWER_HEAD = "실제로 띄운 질문", "사용자 답"
WHOLE_NOTICE = "- 띄운 질문 · 사용자 답 절을 다 찾지 못해 통째로 싣는다 — %s(찾은 절: %s)"
RELAY_KIND = "relay"
QG_REFUSED_RC = 4
QG_REASON_LEAD = "까닭 · "

S_APPROVAL, S_PARALLEL, S_HEARD = "spec 승인 줄", "병렬 답", "담당자 세션에서 들은 말"
S_RELAY, S_QG = "옮김 기록", "머지 앞 품질 게이트"
S_HUMAN, S_BRANCH = "사람 줄 대조", "상태 브랜치 고침"


# ── 옮김 기록의 절 고르기 ──

def _heading(line: str) -> Optional[Tuple[int, str]]:
    """`##` 이하 머리 줄이면 (단계, 머리 글), 아니면 None. 문자열 메서드로만 가른다."""
    n = len(line) - len(line.lstrip("#"))
    if n < 2 or n > 6 or line[n:n + 1] != " ":
        return None
    return n, line[n + 1:].strip()


def _kind_of(title: str) -> Optional[str]:
    for kind in (ASK_HEAD, ANSWER_HEAD):
        if title.startswith(kind):
            return kind
    return None


def _fence_open(line: str) -> Optional[Tuple[str, int]]:
    """CommonMark 여는 펜스 줄이면 (문자, 길이) — 들여쓰기 3칸까지, ` 나 ~ 이 셋 이상. 백틱 펜스의 안내 글에는 백틱이 없다."""
    body = line.lstrip(" ")
    if len(line) - len(body) > 3 or body[:1] not in ("`", "~"):
        return None
    char = body[0]
    n = len(body) - len(body.lstrip(char))
    if n < 3 or (char == "`" and "`" in body[n:]):
        return None
    return char, n


def _fence_closes(line: str, fence: Tuple[str, int]) -> bool:
    """같은 문자를 같거나 더 길게 늘어놓고 다른 글이 없는 줄(들여쓰기 3칸까지)이 닫는 펜스다."""
    body = line.lstrip(" ")
    if len(line) - len(body) > 3:
        return False
    run = len(body) - len(body.lstrip(fence[0]))
    return run >= fence[1] and body[run:].strip() == ""


def relay_sections(text: str) -> Tuple[List[str], set]:
    """(고른 줄 목록, 찾은 종류 집합) — 코드 펜스 밖의 머리 가운데 머리 글이 `실제로 띄운 질문` · `사용자 답` 으로 시작하는 절의
    머리 줄과 몸. 몸은 같거나 높은 단계의 머리 앞까지다 — 더 낮은(깊은) 머리는 일치하는 것도 그 절에 들고 종류만 더한다.
    펜스는 여는 줄의 문자와 길이를 기억해 같은 문자 · 같거나 긴 길이로만 닫는다(안 닫히면 끝까지 펜스다)."""
    picked: List[str] = []
    kinds: set = set()
    level = 0   # 0 이면 고른 절 안이 아니다
    fence: Optional[Tuple[str, int]] = None
    for line in text.split("\n"):
        if fence is not None:
            if _fence_closes(line, fence):
                fence = None
            if level:
                picked.append(line)
            continue
        opened = _fence_open(line)
        head = None if opened else _heading(line)
        if opened:
            fence = opened
        elif head is not None:
            kind = _kind_of(head[1])
            if kind is not None:
                kinds.add(kind)
            if kind is not None and (not level or head[0] <= level):
                level = head[0]
                picked.append(line)
                continue
            if level and head[0] <= level:
                level = 0
        if level:
            picked.append(line)
    while picked and not picked[-1].strip():
        picked.pop()
    return _trim_blank_runs(picked), kinds


def _trim_blank_runs(lines: List[str]) -> List[str]:
    """절 사이에 낀 끝 빈 줄 하나만 남기지 않는다 — 절 끝의 빈 줄은 다음 절 머리 앞에서 뗀다."""
    out: List[str] = []
    for line in lines:
        if line.startswith("#") and out and not out[-1].strip():
            while out and not out[-1].strip():
                out.pop()
            out.append("")
        out.append(line)
    return out


# ── 읽기 ──

def _read_text(path: Path, what: str) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise L.Fail(3, "%s 을(를) 읽지 못했다: %s (%s)" % (what, path, type(exc).__name__))


def _relay_dir_readonly(root, roadmap: str, epic: str) -> Path:
    """옮김 폴더의 경로만 계산한다 — 만들지 않는다. 폴더 경로에 링크가 있으면 Fail(3)."""
    if not epic or not set(epic) <= L.NAME_CHARS or epic in (".", ".."):
        raise L.Fail(2, "자원 이름은 영숫자 · . · _ · - 만 쓴다: %r" % epic)
    mdir = L.mpath(root, roadmap).parent
    out = mdir / L.FILES_DIR / RELAY_KIND / epic
    for p in (mdir, mdir / L.FILES_DIR, out.parent, out):
        if p.is_symlink():
            raise L.Fail(3, "자원 폴더 경로에 심볼릭 링크가 있다: %s" % p)
    return out


def _record_lines(spec_text: str, heading: str) -> List[str]:
    try:
        return roadmap_model.section_lines(spec_text, heading) or []
    except roadmap_model.FormatError as exc:
        raise L.Fail(3, "기록 절을 읽지 못했다: %s" % exc)


def _approval_lines(record: List[str]) -> List[str]:
    out = []
    for line in record:
        try:
            if line.startswith("- ") and roadmap_model.approval_in([line]):
                out.append(line)
        except roadmap_model.FormatError as exc:
            raise L.Fail(3, "spec 승인 줄을 읽지 못했다: %s" % exc)
    return out


def _or_none(lines: List[str], where: str) -> List[str]:
    return lines if lines else [NONE + where]


def _relay_lines(root, roadmap: str, epic: str) -> List[str]:
    folder = _relay_dir_readonly(root, roadmap, epic)
    files = sorted(p for p in folder.glob("relay-*.md")) if folder.is_dir() else []
    if not files:
        return [NONE + "옮김 폴더에 relay-*.md 가 없다(%s)" % folder]
    out: List[str] = []
    for path in files:
        if path.is_symlink() or not path.is_file():
            raise L.Fail(3, "옮김 기록이 보통 파일이 아니다: %s" % path)
        text = _read_text(path, "옮김 기록")
        picked, kinds = relay_sections(text)
        if kinds == {ASK_HEAD, ANSWER_HEAD}:
            out += ["- " + path.name] + picked
        else:
            found = " · ".join(k for k in (ASK_HEAD, ANSWER_HEAD) if k in kinds) or "없음"
            out += [WHOLE_NOTICE % (path.name, found), "- " + path.name] + text.rstrip("\n").split("\n")
    return out


# ── 하위 명령 ──

def _run(script: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, str(HERE / script), *args], capture_output=True, encoding="utf-8")


def _sub_fail(name: str, p: subprocess.CompletedProcess) -> L.Fail:
    why = (p.stderr or p.stdout).strip().split("\n")[0] if (p.stderr or p.stdout).strip() else ""
    return L.Fail(3, "%s 가 rc %d 로 끝났다: %s" % (name, p.returncode, why))


def _qg_lines(root, roadmap: str, target: str) -> List[str]:
    p = _run("qg_review_state.py", "render", "--roadmap", roadmap, "--target", target, "--repo", str(root),
             "--kind", "approval")
    if p.returncode == 0:
        return p.stdout.rstrip("\n").split("\n")
    if p.returncode == QG_REFUSED_RC:
        why = " ".join(x[len(QG_REASON_LEAD):] if x.startswith(QG_REASON_LEAD) else x
                       for x in p.stdout.strip().split("\n") if x.strip())
        return [NONE + (why or "qg 상태를 지을 수 없다")]
    raise _sub_fail("qg_review_state.py render", p)


def _human_lines(root, roadmap: str, job: str) -> List[str]:
    p = _run("conductor_ledger.py", "--root", str(root), "human-check", "--roadmap", roadmap, "--job", job)
    if p.returncode in (0, 1):
        return _or_none(p.stdout.rstrip("\n").split("\n") if p.stdout.strip() else [], "human-check 가 낸 줄이 없다")
    if p.returncode == 2:
        raise L.Fail(2, "human-check 사용법: " + (p.stderr or p.stdout).strip())
    raise _sub_fail("human-check", p)


def _branch_lines(root, roadmap: str) -> List[str]:
    """`conductor_branch.py confirm` 은 `--confirmed` 없이 부르면 읽고 보이기만 한다(`leader_seat.confirm` — 확인한 끝은
    `confirmed` 가 읽을 끝과 같을 때만 쓴다). 그래서 부른다. 지휘 표지를 쥔 세션이 없으면 부르지 않고 그 사실을 보인다."""
    holder = cs.holder(cs.machine_dir(state_path.state_root(str(root)), roadmap))
    if holder is None:
        return [NONE + "이 로드맵의 지휘 표지를 쥔 세션이 없어 상태 브랜치 고침을 보이지 못했다"]
    p = _run("conductor_branch.py", "--root", str(root), "confirm", "--roadmap", roadmap, "--session", holder)
    if p.returncode in (0, 1):
        return _or_none((p.stdout + p.stderr).rstrip("\n").split("\n") if (p.stdout + p.stderr).strip() else [],
                        "confirm 이 낸 줄이 없다")
    if p.returncode == 5:
        return [NONE + "지휘 표지가 다른 세션 것이다 — " + (p.stderr or p.stdout).strip()]
    raise _sub_fail("conductor_branch.py confirm", p)


# ── 모으기 ──

def collect(root, roadmap: str, epic: str, spec, pr: Optional[str] = None, job: Optional[str] = None,
            plan: Optional[str] = None) -> List[str]:
    root = Path(root)
    layout = L._known_layout(L.frontmatter(L._read(root / roadmap)), roadmap)
    team = layout == team_layout.LAYOUT_TEAM
    if team:
        if pr is not None or job is None or plan is None:
            raise L.Fail(2, "team 형식은 --job 과 --plan 을 받고 --pr 은 받지 않는다")
        target, label = "%s-plan%s" % (job, plan), "%s 계획 %s" % (job, plan)
        heading = TEAM_RECORD_HEADING
    else:
        if pr is None or job is not None or plan is not None:
            raise L.Fail(2, "옛 형식은 --pr 을 받고 --job · --plan 은 받지 않는다")
        target, label = "pr%s" % pr, "PR #%s" % pr
        heading = roadmap_model.RECORD_HEADING
    spec_text = _read_text(Path(spec), "설계문서")
    record = _record_lines(spec_text, heading)
    where = "%s 의 「%s」 절(%s)" % (Path(spec).name, heading[3:], "절이 없다" if not record else "해당 줄이 없다")
    heard_src = record if team else record + _record_lines(spec_text, TEAM_RECORD_HEADING)   # 들음 줄은 두 기록 절 어디든 든다
    heard = [x for x in heard_src if HEARD_MARK in x]
    out = ["PR 전 확인 — %s · %s" % (epic, label), ""]

    def add(title: str, lines: List[str]) -> None:
        out.extend(["## " + title] + lines + [""])

    if team:
        add(S_HUMAN, _human_lines(root, roadmap, job))
        add(S_BRANCH, _branch_lines(root, roadmap))
        add(S_HEARD, _or_none(heard, where))
    else:
        add(S_APPROVAL, _or_none(_approval_lines(record), where))
        add(S_PARALLEL, _or_none([x for x in record if x.startswith(PARALLEL_PREFIX)], where))
        add(S_HEARD, _or_none(heard, where))
        add(S_RELAY, _relay_lines(root, roadmap, epic))
    add(S_QG, _qg_lines(root, roadmap, target))
    out.append(LAST_LINE)
    return out


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="pr_confirm.py", description="PR 전 확인이 쓰는 승인 기록 모으기")
    ap.add_argument("--root")
    ap.add_argument("--roadmap", required=True)
    ap.add_argument("--epic", required=True)
    ap.add_argument("--spec", required=True)
    ap.add_argument("--pr")
    ap.add_argument("--job")
    ap.add_argument("--plan")
    a = ap.parse_args(argv)
    try:
        for name, value in (("pr", a.pr), ("plan", a.plan)):
            if value is not None and not (value.isascii() and value.isdigit() and int(value) > 0):
                raise L.Fail(2, "--%s 는 1 이상의 숫자여야 한다: %r" % (name, value))
        root = Path(a.root) if a.root else L.top()
        for line in collect(root, a.roadmap, a.epic, a.spec, a.pr, a.job, a.plan):
            print(line)
        return 0
    except L.Fail as exc:
        print(PREFIX + str(exc), file=sys.stderr)
        return exc.rc
    except Exception as exc:   # 예상 밖 예외도 3 — 읽지 못한 것이다
        print(PREFIX + "내부 오류로 하지 못했다(%s: %s)" % (type(exc).__name__, exc), file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
