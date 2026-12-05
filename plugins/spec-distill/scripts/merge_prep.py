#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""merge_prep.py — 머지 준비 담당자에게 보내는 글을 틀로 채워 옮김 폴더에 쓴다(설계 §4 · AC22).

틀은 `skills/epic-conductor/references/merge-prep.md`, 세션 꼬리는 `references/conductor-dispatch.md` 의 `### 세션 꼬리` 펜스다.
이 파일은 결과 파일의 절 이름 · 키 글자와 파일 이름 규칙(상수 · `*_path` 함수)이 나오는 한 곳이다.

명령줄(`--root <레포>` 선택):
  fill --roadmap R --epic E --branch B --pr N --worktree W [--mode first|recheck] [--via session|agent]
      보내는 글을 `<옮김 폴더>/merge-prep-pr<N>-<k>.md` 에 쓴다. 첫 줄 `머지 준비 보내는 글 — <경로>`, 다음 줄에 결과 파일 · 물음 파일.
      종료 코드 0 씀 · 1 채우지 못한 자리(파일을 쓰지 않는다) · 2 사용법 · 3 읽지 못함(틀 · 꼬리 · 로드맵 · 링크 자리)
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, NamedTuple, Optional

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parent
sys.path.insert(0, str(HERE))
import conductor_ledger as L  # noqa: E402
import conductor_note  # noqa: E402
import nofollow_write  # noqa: E402
import team_layout  # noqa: E402

PREFIX = "[spec-distill] "
TEMPLATE = PLUGIN / "skills" / "epic-conductor" / "references" / "merge-prep.md"
TAIL_FILE = PLUGIN / "references" / "conductor-dispatch.md"
TAIL_HEAD = "### 세션 꼬리"

# ── 결과 파일의 꼴 — 틀의 `## 결과 파일` 펜스가 같은 글자를 싣는지 테스트가 본다 ──
RESULT_SECTIONS = ("머리", "스위트 대조", "통합 리뷰", "리뷰 뒤 반영", "PR 본문", "리더가 할 것", "막힘")
REVIEW_SUBSECTIONS = ("이 PR 이 고침", "뒤 에픽이 고침")
HEAD_KEYS = ("PR", "브랜치 끝", "기본 브랜치", "끝난 때")
SUITE_KEYS = ("첫 줄", "종료 코드", "출력 파일", "판정 줄", "새 실패", "기준선에도 있는 실패", "원인과 고친 커밋")
REVIEW_KEYS = ("리뷰어 원문",)
AFTER_KEYS = ("고친 것", "좁은 재리뷰", "멈춘 조건")
BODY_KEYS = ("쓴 절",)
REVIEWER_DOWN = "통합 리뷰어가 돌지 못했다"
NO_PR_BODY = "없음(team 형식)"
BLOCKED_SECTION = RESULT_SECTIONS[-1]

# ── 틀의 절 이름 ──
S_SEND, S_FIRST, S_RECHECK = "보내는 글", "맡는 일 — 처음", "맡는 일 — 다시 대조"
S_AGENT, S_RESULT, S_REVIEWER = "하위 agent 로 갈 때", "결과 파일", "통합 리뷰어"
MODES = {"first": S_FIRST, "recheck": S_RECHECK}
BLOCK_SLOTS = {"결과 파일 꼴": S_RESULT, "통합 리뷰어": S_REVIEWER}   # `맡는 일` 은 모드가 고른다

FORMAT_TEAM = ("team 형식이다 — 반려 여부와 검수 결과 파일은 리더가 쓴다. 너는 스위트 대조 · 통합 리뷰 묶음 · "
               "통합 리뷰어 부르기만 하며 지적을 고치지 않는다. 지적을 고치는 일은 다음 시도의 구현 걸음이 한다.")
FORMAT_OLD = "옛 형식이다 — 맡는 일의 걸음을 모두 한다."
MODEL_ABSENT = "(값 없음 — 모델 칸을 빼 세션 모델로 간다)"
MODEL_UNREAD = "(설정을 읽지 못함 — %s — 모델 칸을 빼 세션 모델로 간다)"
NO_LEADER = "없음(하위 agent 로 띄운다)"
LEADER_SLOT = "리더 주소"

_SLOT_RE = re.compile(r"\{\{([^{}]+)\}\}")
_ANGLE_RE = re.compile(r"<([^<>]+)>")
_NAME_FIELDS = ("roadmap", "epic", "branch", "worktree")


class Template(NamedTuple):
    sections: Dict[str, str]   # 절 이름 → 몸(첫 ```text 펜스가 있으면 그 안, 없으면 절의 글)


# ── 틀 읽기 ──

def _split_sections(text: str) -> Dict[str, List[str]]:
    """`## ` 머리로 가른 절의 줄들. ``` 펜스 안의 `## ` 줄은 머리가 아니다."""
    out: Dict[str, List[str]] = {}
    cur: Optional[List[str]] = None
    in_fence = False
    for line in text.split("\n"):
        if in_fence:
            in_fence = line.strip() != "```"
        elif line.startswith("```"):
            in_fence = True
        elif line.startswith("## "):
            cur = out.setdefault(line[3:].strip(), [])
            continue
        if cur is not None:
            cur.append(line)
    return out


def _fence_body(lines: List[str], lang: str = "text") -> Optional[str]:
    """줄들에서 첫 ```<lang> 펜스의 안쪽 글. 없으면 None."""
    for i, line in enumerate(lines):
        if line.strip() == "```" + lang:
            body: List[str] = []
            for rest in lines[i + 1:]:
                if rest.strip() == "```":
                    return "\n".join(body)
                body.append(rest)
            return None
    return None


def parse_template(text: str) -> Template:
    sections: Dict[str, str] = {}
    for name, lines in _split_sections(text).items():
        fenced = _fence_body(lines)
        sections[name] = fenced if fenced is not None else "\n".join(lines).strip()
    return Template(sections)


def _read_file(path: Path) -> str:
    try:
        return path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        raise L.Fail(3, "읽지 못했다: %s (%s)" % (path, type(exc).__name__))


def read_template() -> Template:
    tpl = parse_template(_read_file(TEMPLATE))
    need = (S_SEND, S_FIRST, S_RECHECK, S_AGENT, S_RESULT, S_REVIEWER)
    gone = [n for n in need if n not in tpl.sections]
    if gone:
        raise L.Fail(3, "틀에 절이 없다: %s (%s)" % (" · ".join(gone), TEMPLATE))
    return tpl


def read_tail() -> str:
    lines = _read_file(TAIL_FILE).split("\n")
    if TAIL_HEAD not in [ln.strip() for ln in lines]:
        raise L.Fail(3, "꼬리 머리가 없다: %s (%s)" % (TAIL_HEAD, TAIL_FILE))
    body = _fence_body(lines[[ln.strip() for ln in lines].index(TAIL_HEAD) + 1:])
    if body is None:
        raise L.Fail(3, "꼬리 펜스가 없다: %s (%s)" % (TAIL_HEAD, TAIL_FILE))
    if _SLOT_RE.search(body):
        raise L.Fail(3, "꼬리 펜스에 {{ }} 자리가 있다 — 꼬리의 자리는 <…> 꼴이다: %s" % TAIL_FILE)
    return body


# ── 결과 파일 꼴 ──

def result_block_problems(text: str) -> List[str]:
    """틀의 결과 파일 글에서 상수가 정한 절 머리 · 키 · 막힘 글자 가운데 빠진 것(없으면 빈 목록)."""
    lines = [ln.rstrip() for ln in text.split("\n")]

    def has(prefix: str) -> bool:
        return any(ln.startswith(prefix) for ln in lines)

    wants = ["## " + n for n in RESULT_SECTIONS] + ["### " + n for n in REVIEW_SUBSECTIONS]
    for keys in (HEAD_KEYS, SUITE_KEYS, REVIEW_KEYS, AFTER_KEYS, BODY_KEYS):
        wants += ["- %s:" % k for k in keys]
    missing = [w for w in wants if not has(w)]
    if REVIEWER_DOWN not in text:
        missing.append(REVIEWER_DOWN)
    return missing


# ── 파일 이름 ──

def result_path(root, roadmap: str, epic: str, pr) -> Path:
    return L.resource_dir(root, roadmap, "report", epic) / ("merge-prep-pr%s.md" % pr)


def suite_path(root, roadmap: str, epic: str, pr) -> Path:
    return L.resource_dir(root, roadmap, "report", epic) / ("merge-prep-pr%s-suite.txt" % pr)


def review_path(root, roadmap: str, epic: str, pr, m) -> Path:
    return L.resource_dir(root, roadmap, "report", epic) / ("merge-prep-pr%s-review-%s.md" % (pr, m))


def _report_dir_readonly(root, roadmap: str, epic: str) -> Path:
    """보고 폴더의 경로만 계산한다 — 만들지 않는다. 폴더 경로에 링크가 있으면 Fail(3)."""
    if not epic or not set(epic) <= L.NAME_CHARS or epic in (".", ".."):
        raise L.Fail(2, "자원 이름은 영숫자 · . · _ · - 만 쓴다: %r" % epic)
    mdir = L.mpath(root, roadmap).parent
    out = mdir / L.FILES_DIR / "report" / epic
    for p in (mdir, mdir / L.FILES_DIR, out.parent, out):
        if p.is_symlink():
            raise L.Fail(3, "자원 폴더 경로에 심볼릭 링크가 있다: %s" % p)
    return out


def result_read_path(root, roadmap: str, epic: str, pr) -> Path:
    """결과 파일 경로(읽기용 — 폴더를 만들지 않는다). `check` 가 쓴다."""
    return _report_dir_readonly(root, roadmap, epic) / ("merge-prep-pr%s.md" % pr)


def suite_read_path(root, roadmap: str, epic: str, pr) -> Path:
    return _report_dir_readonly(root, roadmap, epic) / ("merge-prep-pr%s-suite.txt" % pr)


def review_read_path(root, roadmap: str, epic: str, pr, m) -> Path:
    return _report_dir_readonly(root, roadmap, epic) / ("merge-prep-pr%s-review-%s.md" % (pr, m))


def _next_send(relay: Path, pr) -> Path:
    k = 1
    while (relay / ("merge-prep-pr%s-%d.md" % (pr, k))).exists() or (relay / ("merge-prep-pr%s-%d.md" % (pr, k))).is_symlink():
        k += 1
    return relay / ("merge-prep-pr%s-%d.md" % (pr, k))


# ── 채우기 ──

def _review_model(root, roadmap: str) -> str:
    """해결자의 review_model 값을 글에 넣을 꼴로 — 1 값 없음 · 그 밖의 실패는 사유 줄과 함께."""
    p = subprocess.run([sys.executable, str(HERE / "repo_defaults.py"), "get", "review_model", "--roadmap", roadmap,
                        "--root", str(root)], capture_output=True, encoding="utf-8", errors="replace")
    if p.returncode == 0 and p.stdout.strip():
        return p.stdout.strip().splitlines()[0]
    if p.returncode == 1:
        return MODEL_ABSENT
    why = [ln.strip() for ln in p.stderr.splitlines() if ln.strip()]
    return MODEL_UNREAD % (why[-1] if why else "해결자 종료 코드 %d" % p.returncode)


def _fill(text: str, values: Dict[str, Optional[str]], missing: List[str]) -> str:
    """`{{이름}}` 을 한 번의 치환으로 채운다 — 값 안의 `{{` 는 다시 보지 않는다. 값이 없는 자리는 missing 에 모은다."""
    def one(m):
        name = m.group(1)
        val = values.get(name)
        if val is None:
            if name not in missing:
                missing.append(name)
            return m.group(0)
        return val
    return _SLOT_RE.sub(one, text)


def _fill_tail(tail: str, values: Dict[str, str]) -> str:
    tail = tail.replace("<멈춤 문장> ", "").replace("<멈춤 문장>", "")   # 멈춤 문장은 묶음을 쓰는 길의 것이다
    return _ANGLE_RE.sub(lambda m: values.get(m.group(1), m.group(0)), tail)


def check_args(a) -> None:
    for name in _NAME_FIELDS:
        val = getattr(a, name)
        if not val or "\n" in val or "\r" in val:
            raise L.Fail(2, "--%s 는 비지 않은 한 줄이어야 한다" % name)
    if not (a.pr.isascii() and a.pr.isdigit()):
        raise L.Fail(2, "--pr 은 숫자여야 한다: %r" % a.pr)


def fill(root, roadmap: str, epic: str, branch: str, pr, worktree: str, mode: str = "first",
         via: str = "session"):
    """보내는 글을 채워 옮김 폴더에 쓴다. (보내는 글 경로, 결과 파일 경로, 물음 파일 경로)를 낸다. 못 채우면 L.Fail(1)."""
    tpl = read_template()
    tail = read_tail() if via == "session" else None
    layout = L._known_layout(L.frontmatter(L._read(Path(root) / roadmap)), roadmap)
    leader = conductor_note.terminal_here() if via == "session" else NO_LEADER
    if not leader:   # 폴더를 만들기 전에 거절한다 — 거절이 부작용을 남기지 않게
        raise L.Fail(1, "채우지 못한 자리: " + LEADER_SLOT)
    relay = L.resource_dir(root, roadmap, "relay", epic)
    result = result_path(root, roadmap, epic, pr)
    send = _next_send(relay, pr)
    ask = send.with_name(send.stem + "-ask-1.md")
    says = send.with_name(send.stem + "-user-says.md")
    values: Dict[str, Optional[str]] = {
        "로드맵": roadmap, "에픽": epic, "브랜치": branch, "PR": "#%s" % pr, "worktree": worktree,
        "결과 파일": str(result), "스위트 출력 파일": str(suite_path(root, roadmap, epic, pr)),
        "리뷰어 원문 파일": str(review_path(root, roadmap, epic, pr, 1)),
        LEADER_SLOT: leader, "리뷰 모델": _review_model(root, roadmap),
        "형식": FORMAT_TEAM if layout == team_layout.LAYOUT_TEAM else FORMAT_OLD,
    }
    blocks = dict(BLOCK_SLOTS, **{"맡는 일": MODES[mode]})
    main = _SLOT_RE.sub(lambda m: tpl.sections[blocks[m.group(1)]] if m.group(1) in blocks else m.group(0),
                        tpl.sections[S_SEND])   # 틀의 큰 덩이를 먼저 펼친다 — 펼친 글의 자리는 아래 한 번의 치환이 채운다
    missing: List[str] = []
    parts = [_fill(main, values, missing)]
    if tail is not None:
        tail_values = {"리더 터미널 주소": leader, "리더 주소": leader, "브랜치": branch, "결과 파일": str(result),
                       "막힘을 적을 파일": "결과 파일의 `## %s` 절" % BLOCKED_SECTION,
                       "물음 파일 절대경로": str(ask), "사용자 말 파일 절대경로": str(says)}
        parts.append(_fill_tail(tail, tail_values))
    else:
        parts.append(_fill(tpl.sections[S_AGENT], values, missing))
    if missing:
        raise L.Fail(1, "채우지 못한 자리: " + " · ".join(missing))
    text = "\n\n".join(parts) + "\n"
    try:
        nofollow_write.replace_bytes(str(send), text.encode("utf-8"))
    except OSError as exc:
        raise L.Fail(3, "보내는 글을 쓰지 못했다: %s (%s)" % (send, type(exc).__name__))
    return send, result, ask


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    ap = argparse.ArgumentParser(prog="merge_prep.py", description="머지 준비 담당자에게 보내는 글 채우기")
    ap.add_argument("--root")
    sub = ap.add_subparsers(dest="cmd", required=True)
    f = sub.add_parser("fill", help="보내는 글을 채워 옮김 폴더에 쓴다")
    f.add_argument("--roadmap", required=True)
    f.add_argument("--epic", required=True)
    f.add_argument("--branch", required=True)
    f.add_argument("--pr", required=True)
    f.add_argument("--worktree", required=True)
    f.add_argument("--mode", choices=sorted(MODES), default="first")
    f.add_argument("--via", choices=("session", "agent"), default="session")
    a = ap.parse_args(argv)
    try:
        check_args(a)
        root = Path(a.root) if a.root else L.top()
        send, result, ask = fill(root, a.roadmap, a.epic, a.branch, a.pr, a.worktree, a.mode, a.via)
        print("머지 준비 보내는 글 — %s" % send)
        print("결과 파일 — %s" % result)
        print("물음 파일 — %s" % ask)
        return 0
    except L.Fail as exc:
        print(PREFIX + str(exc), file=sys.stderr)
        return exc.rc
    except Exception as exc:   # 예상 밖 예외도 3 — 쓰지 못한 것이다
        print(PREFIX + "내부 오류로 하지 못했다(%s: %s)" % (type(exc).__name__, exc), file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
