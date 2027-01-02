#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""merge_prep.py — 머지 준비 담당자에게 보내는 글을 틀로 채워 옮김 폴더에 쓴다(설계 §4 · AC22).

틀은 `skills/epic-conductor/references/merge-prep.md`, 세션 꼬리는 `references/conductor-dispatch.md` 의 `### 세션 꼬리` 펜스다.
이 파일은 결과 파일의 절 이름 · 키 글자와 파일 이름 규칙(상수 · `*_path` 함수)이 나오는 한 곳이다.

명령줄(`--root <레포>` 선택):
  fill --roadmap R --epic E --branch B (--pr N | --job J --plan n) --worktree W [--leader-model M] [--mode first|recheck] [--via session|agent]
       [--tested <커밋 40자> [--tested-output <파일>]]
      보내는 글을 `<옮김 폴더>/merge-prep-pr<N>-<k>.md`(`--job` · `--plan` 이면 `merge-prep-<J>-plan<n>-<k>.md`)에 쓴다. 첫 줄 `머지 준비 보내는 글 — <경로>`, 다음 줄에 결과 파일 · 물음 파일.
      team 형식이면 스위트 대조 명령에 `--branch` 끝 커밋의 그 과제 · 그 계획의 가장 새 implement 결과 파일을
      ` --result <레포 상대 경로>` 로 싣는다 — 찾지 못하면 싣지 않고 그 사유를 `알림:` 한 줄로 낸다(종료 코드는 그대로).
      `--tested` 는 여러 PR 을 합쳐 시험할 때 이 PR 까지 합친 커밋이다 — 스위트 대조 명령에 싣는다. `--tested-output` 은 이미 끝난
      묶음 시험의 출력이다 — 이 PR 의 스위트 출력 자리에 옮기고, 담당자에게 다시 돌리지 말라고 알린다. 그 출력이 이 PR 의 지금 끝을
      덮지 않으면 쓰지 않는다. 둘 다 `--mode recheck` 와는 쓰지 않는다.
      종료 코드 0 씀 · 1 채우지 못한 자리 · 이 PR 을 덮지 않는 출력(파일을 쓰지 않는다) · 2 사용법 · 3 읽지 못함(틀 · 꼬리 · 로드맵 · 묶음 시험의 출력(판정이 없거나 여러 번 돌린 것도) · 원격 · 링크 자리)
  check --roadmap R --epic E --branch B (--pr N | --job J --plan n) [--no-fetch] [--judged-base <커밋 40자>] [--tested <커밋 40자>]
      담당자가 쓴 결과 파일을 원천(스위트 출력 · 리뷰어 원문 · 브랜치 끝 · PR 본문)과 견준다. 어긋남은 한 줄씩 낸다.
      `--judged-base` 는 리더가 전체 테스트를 건너뛰기로 판단했을 때(`references/merge-order.md`) 그 판단에 쓴 기본 브랜치 커밋이다.
      주면 두 끝이 결과 파일과 같은지 대신, 그 커밋이 지금 기본 브랜치 끝이고 브랜치에 합쳐졌고 테스트한 커밋이 브랜치에 남았는지 본다.
      겹친 파일과 테스트 뒤 PR 에서 바뀐 파일도 보인다 — 사실일 뿐 어긋남으로 세지 않는다.
      `--tested` 는 여러 PR 을 합쳐 한 번 돌린 전체 테스트를 쓸 때 이 PR 까지 합친 커밋이다. 주면 머리 줄의 브랜치 끝이 결과 파일과
      같은지 대신, 전체 테스트를 돌린 커밋에 그 커밋이 들었고 그 커밋에 결과 파일의 두 끝이 들었는지 본다.
      그 커밋과 지금 브랜치 끝에서 다른 파일도 보인다 — 사실일 뿐 어긋남으로 세지 않는다.
      스위트 출력의 테스트 명령 알림은 받든 받지 않든 맨 끝에 보인다 — 어긋남으로 세지 않는다.
      스위트 출력 파일과 리뷰어 원문 파일도 담당자가 쓴다 — 받음 다음 줄(`WORKER_FILES`)이 그 사실을 밝힌다.
      종료 코드 0 받음 · 1 받지 않음(어긋남 줄을 낸다) · 2 사용법 · 3 읽지 못함(결과 파일 · 원천 · git · 링크 자리) · 기본 브랜치가 원격과 다름
"""
from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path
from typing import Dict, List, NamedTuple, Optional, Tuple

HERE = Path(__file__).resolve().parent
PLUGIN = HERE.parent
sys.path.insert(0, str(HERE))
import branch_tip  # noqa: E402
import conductor_ledger as L  # noqa: E402
import gh_repo  # noqa: E402
import model_tier  # noqa: E402
import conductor_note  # noqa: E402
import nofollow_write  # noqa: E402
import team_layout  # noqa: E402
import job_results  # noqa: E402
import repo_defaults  # noqa: E402
import roadmap_status  # noqa: E402 — 읽기 전용 Git
import team_files  # noqa: E402
import team_status  # noqa: E402
import workflow_superpowers  # noqa: E402
from roadmap_model import DEFAULT_REF  # noqa: E402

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
WORKER_FILES = ("스위트 출력 파일과 리뷰어 원문 파일은 담당자가 쓴 것이다 — 이 대조는 스위트를 다시 돌리지 않았고 "
                "리뷰어가 돌았는지도 확인하지 못한다. 판정 · 실패 이름 · 리뷰 지적은 담당자가 적은 것으로 보인다.")
NO_PR_BODY = "없음(team 형식)"
BLOCKED_SECTION = RESULT_SECTIONS[-1]

# ── 틀의 절 이름 ──
S_SEND, S_FIRST, S_RECHECK = "보내는 글", "맡는 일 — 처음", "맡는 일 — 다시 대조"
S_AGENT, S_RESULT, S_REVIEWER = "하위 agent 로 갈 때", "결과 파일", "통합 리뷰어"
MODES = {"first": S_FIRST, "recheck": S_RECHECK}
BLOCK_SLOTS = {"결과 파일 꼴": S_RESULT, "통합 리뷰어": S_REVIEWER}   # `맡는 일` 은 모드가 고른다

FORMAT_TEAM = ("team 형식이다 — 반려 여부와 검수 결과 파일은 리더가 쓴다. 너는 스위트 대조 · 통합 리뷰 묶음 · "
               "통합 리뷰어 부르기만 하며 지적 · 새 실패를 고치지 않는다. 지적 · 새 실패를 고치는 일은 다음 시도의 구현 걸음이 한다. "
               "결과 파일의 `- 쓴 절:` 은 `%s` 이다." % NO_PR_BODY)
FORMAT_OLD = "옛 형식이다 — 맡는 일의 걸음을 모두 한다."
NO_LEADER = "없음(하위 agent 로 띄운다)"
LEADER_SLOT = "리더 주소"
RESULT_ARG_SLOT = "구현 결과 인자"
TESTED_SLOT = "시험한 커밋 인자"
BUNDLE_SLOT = "묶음 시험 안내"
AFTER_FIX_NOTE = ("시험하는 커밋 %s 은 앞 PR 까지 합쳐 둔 것이다. 1 이나 3 에서 고친 것이 있으면 스위트 대조를 다시 돌리지 않는다. 고친 커밋과 돌린 "
                  "관련 테스트를 `## 리더가 할 것` 에 적는다. 전체를 다시 돌릴지는 리더가 정한다. `## 머리` 의 브랜치 끝은 고친 뒤에도 시험한 끝이다 — "
                  "5 와 달리 올린 뒤의 끝과 같지 않아도 된다. 리더가 기본 브랜치를 합쳐 다시 대조하라고 하면 이 안내를 따르지 않고 1 의 명령에서 "
                  "`--tested` 를 떼고 돌린다.")
BUNDLE_NOTE = ("전체 테스트는 여러 PR 을 합친 묶음에서 이미 끝났다. `merge_check.py` 를 돌리지 않는다. 1 은 스위트 출력 파일에서 옮겨 적는 것으로 대신한다. "
               "`- 종료 코드:` 는 판정이 뜻하는 값이다(새 실패 없음 0 · 새 실패 1 · 이름으로 가르지 못한 단위 4 · 스위트 대조 없음 7). "
               "새 실패가 있으면 고치지 않고 적은 뒤 2 로 간다. `## 머리` 의 브랜치 끝은 %s, 기본 브랜치는 %s 이다. "
               "2 의 합친 사본은 `git worktree add --detach <새 폴더> %s` 으로 만들고, 그 경로와 리더가 결과를 받은 뒤 "
               "`git worktree remove` 로 지울 것을 `## 리더가 할 것` 에 적는다.")
BUNDLE_SEEN_NOTE = (" 묶음 시험은 구현 담당자가 본 실패와 견주지 않았다. `git show %s:%s` 의 `" + team_files.SEEN_PREFIX + "` 줄마다 이름을 스위트 출력 파일의 "
                    "실패 항목과 견주고, 글자가 같은 항목이 없는 이름을 `## 리더가 할 것` 에 적는다. 값이 「" + team_files.NOTHING + "」 인 줄과 "
                    "``` 펜스 안의 줄은 뺀다. 이름이 빈 줄은 견주지 못했다고 적는다.")
UNPUSHED_RESULT_NOTE = "알림: 구현 결과 파일이 올린 브랜치 끝에 없어 묶음 시험의 출력과 본 실패를 견주지 못한다 — %s"
NO_RESULT_NOTE = "알림: 구현 결과 파일을 찾지 못해 스위트 대조 명령에 --result 를 싣지 않았다 — %s"

_SLOT_RE = re.compile(r"\{\{([^{}]+)\}\}")
_ANGLE_RE = re.compile(r"<([^<>]+)>")
SD_MARK = "<SD>"
_SLOT_OR_SD_RE = re.compile(r"\{\{([^{}]+)\}\}|" + re.escape(SD_MARK))
_NAME_FIELDS = ("roadmap", "epic", "branch", "worktree", "leader_model")
LEADER_MODEL_UNKNOWN = "모름"   # 등급 모듈이 이 값을 「알아볼 수 없는 값」 으로 알리고 표의 모델을 낸다
NO_LEADER_NOTE = "알림: 보내는 글의 리더 모델 「%s」 에서 모델 계열을 알아보지 못했다(--leader-model 로 준다) — 머지 준비 담당자가 띄우는 agent 의 모델을 리더 모델과 비교하지 못한다"


class Template(NamedTuple):
    sections: Dict[str, str]   # 절 이름 → 몸(첫 ```text 펜스가 있으면 그 안, 없으면 절의 글)


# ── 틀 읽기 ──

def _section_lines(text: str):
    """(줄, 코드 블록의 줄이면 True) 짝들 — 절을 가르는 읽기다. ``` 블록은 들여 쓰지 않은 줄에서만 연다."""
    return workflow_superpowers.fenced_lines(text.split("\n"), opens=lambda ln: ln.startswith("```"),
                                             closes=lambda ln: ln.strip() == "```")


def _split_sections(text: str) -> Dict[str, List[str]]:
    """`## ` 머리로 가른 절의 줄들. 코드 블록 안의 `## ` 줄은 머리가 아니다."""
    out: Dict[str, List[str]] = {}
    cur: Optional[List[str]] = None
    for line, fenced in _section_lines(text):
        if not fenced and line.startswith("## "):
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

class Team(NamedTuple):
    """team 형식의 대상 — 과제와 계획 번호. 옛 형식의 대상은 PR 번호(글자 또는 수) 그대로다."""
    job: str
    plan: str


def stem(who) -> str:
    """파일 이름의 대상 부분 — 옛 형식 `pr<N>`, team 형식 `<과제>-plan<n>`(머지 앞 qg 리뷰의 대상 이름과 같다)."""
    return "%s-plan%s" % who if isinstance(who, Team) else "pr%s" % who


def head_value(who) -> str:
    """결과 파일 `- PR:` 의 값과 보내는 글의 `{{머리 값}}`."""
    return "%s 계획 %s" % who if isinstance(who, Team) else "#%s" % who


def result_path(root, roadmap: str, epic: str, pr) -> Path:
    return L.resource_dir(root, roadmap, "report", epic) / ("merge-prep-%s.md" % stem(pr))


def suite_path(root, roadmap: str, epic: str, pr) -> Path:
    return L.resource_dir(root, roadmap, "report", epic) / ("merge-prep-%s-suite.txt" % stem(pr))


def review_path(root, roadmap: str, epic: str, pr, m) -> Path:
    return L.resource_dir(root, roadmap, "report", epic) / ("merge-prep-%s-review-%s.md" % (stem(pr), m))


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
    return _report_dir_readonly(root, roadmap, epic) / ("merge-prep-%s.md" % stem(pr))


def suite_read_path(root, roadmap: str, epic: str, pr) -> Path:
    return _report_dir_readonly(root, roadmap, epic) / ("merge-prep-%s-suite.txt" % stem(pr))


def review_read_path(root, roadmap: str, epic: str, pr, m) -> Path:
    return _report_dir_readonly(root, roadmap, epic) / ("merge-prep-%s-review-%s.md" % (stem(pr), m))


def _next_send(relay: Path, pr) -> Path:
    k = 1
    while (relay / ("merge-prep-%s-%d.md" % (stem(pr), k))).exists() or (relay / ("merge-prep-%s-%d.md" % (stem(pr), k))).is_symlink():
        k += 1
    return relay / ("merge-prep-%s-%d.md" % (stem(pr), k))


# ── 채우기 ──

def _fill(text: str, values: Dict[str, Optional[str]], missing: List[str]) -> str:
    """`{{이름}}` 과 `<SD>`(플러그인 폴더 절대경로)를 한 번의 치환으로 채운다 — 값 안의 글자는 다시 보지 않는다. 값이 없는 자리는 missing 에 모은다."""
    def one(m):
        if m.group(0) == SD_MARK:
            return str(PLUGIN)
        name = m.group(1)
        val = values.get(name)
        if val is None:
            if name not in missing:
                missing.append(name)
            return m.group(0)
        return val
    return _SLOT_OR_SD_RE.sub(one, text)


def _fill_tail(tail: str, values: Dict[str, str]) -> str:
    tail = tail.replace("<멈춤 문장> ", "").replace("<멈춤 문장>", "")   # 멈춤 문장은 묶음을 쓰는 길의 것이다
    return _ANGLE_RE.sub(lambda m: values.get(m.group(1), m.group(0)), tail)


def check_args(a) -> None:
    for name in _NAME_FIELDS:
        if not hasattr(a, name):
            continue
        val = getattr(a, name)
        if not val or "\n" in val or "\r" in val:
            raise L.Fail(2, "--%s 는 비지 않은 한 줄이어야 한다" % name.replace("_", "-"))
    for name in ("pr", "plan"):
        problem = team_layout.count_arg_problem(name, getattr(a, name))
        if problem:
            raise L.Fail(2, problem)


def target_of(root, a):
    """부른 대상 인자를 로드맵 형식에 맞춰 읽는다 — 옛 형식은 PR 번호 글자, team 형식은 Team(과제, 계획). 맞지 않는 인자는 Fail(2)."""
    layout = L._known_layout(L.frontmatter(L._read(Path(root) / a.roadmap)), a.roadmap)   # 모르는 값은 Fail(3)
    team = layout == team_layout.LAYOUT_TEAM
    problem = team_layout.target_args_problem(team, a.pr, a.job, a.plan)
    if problem:
        raise L.Fail(2, problem)
    if not team:
        return a.pr
    problem = team_layout.job_name_problem(a.job)
    if problem:
        raise L.Fail(2, "--job: " + problem)
    return Team(a.job, a.plan)


def implement_result(root, roadmap: str, branch: str, target) -> tuple:
    """(구현 결과 파일의 레포 상대 경로 | None, 못 찾은 사유 | None). 옛 형식 대상(Team 이 아님)이면 (None, None).
    `--branch` 의 끝 커밋(team_status.read_tip 이 고른다)의 그 과제 결과 폴더에서 그 계획의 가장 새 implement 시도를
    고르고, 그 계획 번호의 이름이 없으면 계획 번호 없는 implement 이름(설계 없는 흐름)에서 고른다. 읽기만 한다."""
    if not isinstance(target, Team):
        return None, None
    git = roadmap_status.Git(str(root)).without_links()
    try:
        resolved = repo_defaults.resolve(str(root))
        if resolved["errors"]:
            return None, "팀 폴더를 정하지 못했다: %s" % resolved["errors"][0]
        team = team_layout.team_from_roadmap(resolved["values"]["roadmaps_dir"], roadmap.strip("/"))
    except ValueError as exc:   # repo_defaults.SettingsError 도 ValueError 다
        return None, "팀 폴더를 정하지 못했다: %s" % exc
    tip, _note, split = team_status.read_tip(git, branch)
    if tip is None:
        return None, "브랜치 %s 의 끝을 읽지 못했다 — %s" % (branch, split or "로컬에도 origin 에도 없다")
    names = job_results.result_names(git, tip, team, target.job)
    if names is None:
        return None, "과제 %s 의 결과 폴더를 읽지 못했다 — %s" % (target.job, (git.failures or ["?"])[-1])
    stage = team_layout.STAGES[2]   # implement
    name = job_results.newest(names, stage, int(target.plan)) or job_results.newest(names, stage, None)
    if name is None:
        return None, "과제 %s 의 결과 폴더에 계획 %s 의 implement 결과 파일이 없다" % (target.job, target.plan)
    return team.results(target.job) + "/" + name, None


def bundle_values(root, branch: str, tested: str, path: str):
    """(출력 바이트, 시험한 브랜치 끝, 기본 브랜치) — 끝난 묶음 시험의 출력이 이 PR 의 지금 끝을 덮는지 원격을 받아 보고 낸다.
    덮지 않으면 Fail(1), 읽지 못하거나 끝나지 않은 출력이면 Fail(3). 파일은 쓰지 않는다."""
    try:
        data = Path(path).read_bytes()
        lines = data.decode("utf-8").split("\n")
    except (OSError, UnicodeDecodeError) as exc:
        raise L.Fail(3, "묶음 시험의 출력을 읽지 못했다(%s) — %s" % (type(exc).__name__, path))
    m = suite_head(lines)[1]
    if m is None:
        raise L.Fail(3, "묶음 시험의 출력에 읽을 수 있는 「스위트 대조 —」 머리 줄이 없다 — %s" % path)
    problem = one_run_problem(lines)
    if problem:
        raise L.Fail(3, "%s: %s" % (problem, path))
    git = roadmap_status.Git(str(root))
    tip, base = current_ends(root, branch, True)[0], commit_by_prefix(git, m.group(2))
    if base is None:
        raise L.Fail(3, "묶음 시험이 쓴 기본 브랜치 커밋 %s 을 git 이 읽지 못했다 — %s" % (m.group(2), path))
    bad = tested_problems(git, tested, m.group(3), tip, base)
    if bad:
        raise L.Fail(1, "묶음 시험의 출력을 이 PR 의 결과로 쓸 수 없다: %s" % " / ".join(ln[2:] for ln in bad))
    return data, tip, base


def fill(root, roadmap: str, epic: str, branch: str, pr, worktree: str, mode: str = "first",
         via: str = "session", notes: Optional[List[str]] = None, leader_model: str = LEADER_MODEL_UNKNOWN,
         tested: Optional[str] = None, tested_output: Optional[str] = None):
    """보내는 글을 채워 옮김 폴더에 쓴다. (보내는 글 경로, 결과 파일 경로, 물음 파일 경로)를 낸다.
    `notes` 목록을 주면 표준 출력에 낼 알림 줄(구현 결과 파일을 찾지 못함)을 거기에 담는다. 못 채우면 L.Fail(1)."""
    tpl = read_template()
    tail = read_tail() if via == "session" else None
    layout = L._known_layout(L.frontmatter(L._read(Path(root) / roadmap)), roadmap)
    leader = conductor_note.terminal_here() if via == "session" else NO_LEADER
    if not leader:   # 폴더를 만들기 전에 거절한다 — 거절이 부작용을 남기지 않게
        raise L.Fail(1, "채우지 못한 자리: " + LEADER_SLOT)
    bundle = bundle_values(root, branch, tested, tested_output) if tested_output is not None else None
    found, why = implement_result(root, roadmap, branch, pr)
    if why is not None and notes is not None:
        notes.append(NO_RESULT_NOTE % why)
    if model_tier.leader_family(leader_model) is None and notes is not None:
        notes.append(NO_LEADER_NOTE % leader_model)
    says_bundle = [] if tested is None else [AFTER_FIX_NOTE % tested]
    if bundle is not None:
        pushed = bool(found) and roadmap_status.Git(str(root)).exists(bundle[1], found)
        if found and not pushed and notes is not None:
            notes.append(UNPUSHED_RESULT_NOTE % found)
        if notes is not None and _ancestor(roadmap_status.Git(str(root)), bundle[1], bundle[2]) is None:
            notes.append("알림: " + BASE_UNSURE % (_short(bundle[1]), _short(bundle[2])))
        says_bundle.insert(0, BUNDLE_NOTE % (bundle[1], bundle[2], tested) + (BUNDLE_SEEN_NOTE % (bundle[1], found) if pushed else ""))
    relay = L.resource_dir(root, roadmap, "relay", epic)
    result = result_path(root, roadmap, epic, pr)
    send = _next_send(relay, pr)
    ask = send.with_name(send.stem + "-ask-1.md")
    says = send.with_name(send.stem + "-user-says.md")
    values: Dict[str, Optional[str]] = {
        "로드맵": roadmap, "에픽": epic, "브랜치": branch, "대상": ("%s 계획 %s" % pr) if isinstance(pr, Team) else "PR #%s" % pr,
        "머리 값": head_value(pr), "worktree": worktree,
        "결과 파일": str(result), "스위트 출력 파일": str(suite_path(root, roadmap, epic, pr)),
        "리뷰어 원문 파일": str(review_path(root, roadmap, epic, pr, 1)),
        LEADER_SLOT: leader, "리더 모델": leader_model,
        "형식": FORMAT_TEAM if layout == team_layout.LAYOUT_TEAM else FORMAT_OLD,
        RESULT_ARG_SLOT: " --result %s" % found if found else "",
        TESTED_SLOT: " --tested %s" % tested if tested is not None else "",
        BUNDLE_SLOT: "".join("\n" + ln for ln in says_bundle),
    }
    blocks = dict(BLOCK_SLOTS, **{"맡는 일": MODES[mode]})
    main = _SLOT_RE.sub(lambda m: tpl.sections[blocks[m.group(1)]] if m.group(1) in blocks else m.group(0),
                        tpl.sections[S_SEND])   # 틀의 큰 덩이를 먼저 펼친다 — 펼친 글의 자리는 아래 한 번의 치환이 채운다
    missing: List[str] = []
    parts = [_fill(main, values, missing)]
    if tail is not None:
        tail_values = {"SD": str(PLUGIN), "리더 터미널 주소": leader, "리더 주소": leader, "브랜치": branch, "결과 파일": str(result),
                       "막힘을 적을 파일": "결과 파일의 `## %s` 절" % BLOCKED_SECTION,
                       "물음 파일 절대경로": str(ask), "사용자 말 파일 절대경로": str(says)}
        parts.append(_fill_tail(tail, tail_values))
    else:
        parts.append(_fill(tpl.sections[S_AGENT], values, missing))
    if missing:
        raise L.Fail(1, "채우지 못한 자리: " + " · ".join(missing))
    text = "\n\n".join(parts) + "\n"
    if bundle is not None:   # 보내는 글보다 먼저 옮긴다 — 글이 있으면 출력도 있다
        suite = suite_path(root, roadmap, epic, pr)
        try:
            nofollow_write.replace_bytes(str(suite), bundle[0])
        except OSError as exc:
            raise L.Fail(3, "묶음 시험의 출력을 옮기지 못했다: %s (%s)" % (suite, type(exc).__name__))
    try:
        nofollow_write.replace_bytes(str(send), text.encode("utf-8"))
    except OSError as exc:
        raise L.Fail(3, "보내는 글을 쓰지 못했다: %s (%s)" % (send, type(exc).__name__))
    return send, result, ask


# ── 결과 대조 ──

_KEY_RE = re.compile(r"- ([^:]+):(.*)")


def parse_result(text: str):
    """(절 이름 → 줄들, 어긋남 줄 목록). 절은 `## ` 머리로 가르고 코드 블록 안은 머리가 아니다 — 없거나 겹친 절은 어긋남이다."""
    found: Dict[str, List[List[str]]] = {}
    cur: Optional[List[str]] = None
    for line, fenced in _section_lines(text):
        if not fenced and line.startswith("## "):
            cur = []
            found.setdefault(line[3:].strip(), []).append(cur)
            continue
        if cur is not None:
            cur.append(line.rstrip())
    bad: List[str] = []
    sections: Dict[str, List[str]] = {}
    for name in RESULT_SECTIONS:
        got = found.get(name, [])
        if len(got) != 1:
            bad.append("- 결과 파일: 「## %s」 절이 %s — 결과 파일의 꼴" % (name, "없다" if not got else "두 번 있다"))
        sections[name] = got[0] if got else []
    return sections, bad


def unfenced(lines: List[str]) -> List[str]:
    """코드 블록 밖의 줄 — 블록 안의 `- 키:` 예시는 키가 아니다."""
    return [ln for ln, fenced in workflow_superpowers.fenced_lines(lines) if not fenced]


def section_keys(name: str, lines: List[str], keys, bad: List[str]) -> Dict[str, List[str]]:
    """절의 `- <키>: <값>` 줄을 키마다 모은다. 정해진 키가 없거나 겹치면 어긋남이다(`keys` 는 하나씩만 있어야 하는 키)."""
    out: Dict[str, List[str]] = {}
    for ln in unfenced(lines):
        m = _KEY_RE.fullmatch(ln)
        if m:
            out.setdefault(m.group(1).strip(), []).append(m.group(2).strip())
    for k in keys:
        n = len(out.get(k, []))
        if n != 1:
            bad.append("- 결과 파일: 「## %s」 의 「- %s:」 줄이 %s — 결과 파일의 꼴" % (name, k, "없다" if n == 0 else "두 번 있다"))
    return out


def _run_git(root, *args: str, ok=(0,)):
    """git 한 번의 결과. 종료 코드가 ok 밖이면 Fail(3) — 검사 불가다."""
    try:
        p = subprocess.run(["git", "-C", str(root), *args], capture_output=True, encoding="utf-8", errors="replace",
                           timeout=120)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise L.Fail(3, "git %s 를 돌리지 못했다 (%s)" % (args[0], type(exc).__name__))
    if p.returncode not in ok:
        why = next((ln.strip() for ln in p.stderr.splitlines() if ln.strip()), "종료 코드 %d" % p.returncode)
        raise L.Fail(3, "git %s 가 실패했다: %s" % (" ".join(args[:2]), why))
    return p


def _git(root, *args: str) -> str:
    """git 한 줄의 stdout(끝 공백 뺌). 실패하면 Fail(3)."""
    return _run_git(root, *args).stdout.strip()


def current_ends(root, branch: str, fetch: bool):
    """(지금의 origin/<브랜치> 끝, 지금의 기본 브랜치 끝) — `git fetch` 한 번 뒤. 기본 브랜치는 `origin/HEAD`. 그것이 없거나,
    받아 올 때 원격의 기본 브랜치와 다르면 고치는 법을 담은 Fail(3). 원격과 견주지 못했으면 표준 오류로 알리고 잇는다."""
    p = _run_git(root, "symbolic-ref", "-q", DEFAULT_REF, ok=(0, 1))   # 1 은 그 ref 가 없거나 브랜치를 가리키지 않는 것
    default = repo_defaults.short_default_name(p.returncode, p.stdout)
    if default is None:
        origin = _run_git(root, "config", "--get", "remote.origin.url", ok=(0, 1))
        raise L.Fail(3, repo_defaults.missing_default_reason(origin.returncode))
    if fetch:
        state, line = repo_defaults.check_remote_head(str(root), default)   # 받기 앞 — 원격에서 지워진 옛 이름은 받지 못한다
        if state == "differs":
            raise L.Fail(3, line)
        if state == "unchecked":
            print(PREFIX + line, file=sys.stderr)
        _git(root, "fetch", "-q", "origin", *("+refs/heads/%s:refs/remotes/origin/%s" % (b, b)   # fetch 설정이 빼놓은 브랜치도 갱신한다
                                              for b in dict.fromkeys((branch, default))))
    return (_git(root, "rev-parse", "--verify", "refs/remotes/origin/%s^{commit}" % branch),
            _git(root, "rev-parse", "--verify", DEFAULT_REF + "^{commit}"))


def _short(sha: str) -> str:
    return sha[:8] if sha else "(없음)"


SUITE_HEAD_START = PREFIX + "스위트 대조 — "
_SUITE_HEAD_RE = re.compile(r".+\(([0-9a-f]{8})\) 를 기본 브랜치 .+\(([0-9a-f]{8})\) 에 합친 사본\(([0-9a-f]{8})\)")


VERDICT_OK = "판정: 새 실패 없음"
VERDICT_NEW = "판정: 새 실패 "
VERDICT_UNSETTLED = "판정: 새 실패는 찾지 못했으나 이름으로 가르지 못한 단위가 있다"
NO_SUITE = "스위트 대조 없음"
NOTE_NOT_REJECT = "반려 사유 아님 — 사용자에게 따로 보인다"
_ALARM_RE = re.compile(r"- 알림\((합친 사본|기본 브랜치 사본)\): (.*)")   # merge_check.report 가 내는 테스트 명령의 알림 줄
_BASELINE_RE = re.compile(r"- 양쪽 다 있는 실패 [0-9]+개(?:: (.*))?")


TESTED_MARK = "- 시험한 커밋: "   # merge_check.TESTED_MARK 가 내는 줄의 머리
BASE_UNSURE = "브랜치 끝 %s 이 기본 브랜치 %s 에 이미 들어 있는지 확인하지 못했다(git 이 읽지 못했거나 얕은 클론이다)"
_END_RE = re.compile(r"판정: (새 실패 없음|새 실패 [0-9]+개.*|새 실패는 찾지 못했으나 .+)")


def commit_by_prefix(git, short: str) -> Optional[str]:
    """앞자리가 short 인 커밋 하나의 40자. 없거나 여럿이면 None — 같은 이름의 태그나 브랜치로 풀지 않는다."""
    rc, out = git.run("rev-parse", "--disambiguate=" + short)
    found = {sha for sha in out.split() if git.commit(sha) == sha} if rc == 0 else set()
    return found.pop() if len(found) == 1 else None


def tested_problems(git, tested: str, top8: str, tip: str, base: str) -> List[str]:
    """묶음 시험의 결과를 이 PR 의 것으로 쓸 수 없는 까닭 줄들(없으면 쓴다). tested 는 이 PR 까지 합친 커밋, top8 은 전체 테스트를
    돌린 커밋의 앞 8자(머리 줄의 합친 사본), tip · base 는 시험한 브랜치 끝과 기본 브랜치다. 커밋의 포함 관계만 본다."""
    if git.commit(tested) != tested:
        return ["- 시험한 커밋: %s — 확인하지 못했다(커밋이 아니거나 git 이 읽지 못했다)" % _short(tested)]
    bad = ["- %s: %s — 커밋이 아니거나 40자가 아니다" % (name, _short(sha)) for name, sha in (("브랜치 끝", tip), ("기본 브랜치", base))
           if git.commit(sha) not in (None, sha)]   # 읽지 못한 것(None)은 아래에서 확인하지 못했다고 한다
    if bad:
        return bad
    top = commit_by_prefix(git, top8)
    pairs = [("시험한 커밋", tested, "전체 테스트를 돌린 커밋", top or top8), ("브랜치 끝", tip, "시험한 커밋", tested),
             ("기본 브랜치", base, "시험한 커밋", tested)]
    for name, inner, where, outer in pairs:
        got = _ancestor(git, inner, outer)
        if got is not True:
            bad.append("- %s: %s — %s %s 에 %s" % (name, _short(inner), where, _short(outer), "들어 있지 않다" if got is False
                       else "들어 있는지 확인하지 못했다(git 이 읽지 못했거나 얕은 클론이다)"))
    if not bad and _ancestor(git, tip, base):
        bad.append("- 브랜치 끝: %s — 시험이 쓴 기본 브랜치 %s 에 이미 들어 있다. 이 PR 이 더한 커밋이 아니다" % (_short(tip), _short(base)))
    return bad


def suite_head(lines: List[str]):
    """(스위트 출력의 머리 줄, 그 줄의 세 커밋을 읽은 match) — 줄이 없거나 꼴이 다르면 그 자리는 None."""
    first = next((ln.rstrip() for ln in lines if ln.startswith(SUITE_HEAD_START)), None)
    return first, None if first is None else _SUITE_HEAD_RE.match(first[len(SUITE_HEAD_START):])   # 뒤에 merge_check.HEAD_TAILS 의 꼬리가 붙는다


def one_run_problem(lines: List[str]) -> Optional[str]:
    """끝까지 돈 실행 하나의 출력이 아닌 까닭(맞으면 None). 머리 줄과 끝 줄(판정 · 스위트 대조 없음)은 실행마다 하나이고 머리 줄이 먼저다.
    합쳐 둔 커밋을 시험했다는 줄은 많아야 하나이고 머리 줄의 합친 사본과 같은 커밋이다."""
    heads = [i for i, ln in enumerate(lines) if ln.startswith(SUITE_HEAD_START) and _SUITE_HEAD_RE.match(ln[len(SUITE_HEAD_START):])]
    ends = [i for i, ln in enumerate(lines) if _END_RE.fullmatch(ln.rstrip()) or ln.startswith(SUITE_HEAD_START + NO_SUITE)]
    if not ends:
        return "스위트 출력에 판정이 없다 — 아직 돌고 있거나 도중에 멈춘 출력이다"
    if len(heads) != 1 or len(ends) != 1:
        return "스위트 출력에 머리 줄이 %d개, 끝 줄이 %d개다 — 여러 번 돌린 출력이 섞여 어느 판정이 어느 커밋의 것인지 가를 수 없다" % (len(heads), len(ends))
    if ends[0] < heads[0]:
        return "스위트 출력의 판정이 머리 줄보다 앞에 있다 — 앞 실행의 판정이고 머리 줄의 실행은 끝나지 않았다"
    top8 = _SUITE_HEAD_RE.match(lines[heads[0]][len(SUITE_HEAD_START):]).group(3)
    marks = [ln[len(TESTED_MARK):] for ln in lines if ln.startswith(TESTED_MARK)]
    if len(marks) > 1 or any(not mark.startswith(top8) for mark in marks):
        return "스위트 출력의 「%s」 줄이 머리 줄의 합친 사본(%s)과 맞지 않는다" % (TESTED_MARK.strip("- :"), top8)
    return None


def check_suite(root, roadmap: str, epic: str, pr, sections, head, bad: List[str], notes: List[str], alarms: List[str],
                tested: Optional[str] = None) -> None:
    """결과 파일의 `## 스위트 대조` 를 스위트 출력 파일(원천)과 견준다. 어긋남은 bad 에, 받을 때 사용자에게 따로 보일 줄
    (기준선에도 있는 실패 · 스위트 대조 없음 · 이름 대조 불가 단위)은 notes 에 모은다. 테스트 명령의 알림은 받지 않을 때도
    보여야 해 alarms 에 따로 모은다."""
    suite = section_keys("스위트 대조", sections["스위트 대조"], SUITE_KEYS, bad)
    path = suite_read_path(root, roadmap, epic, pr)
    try:
        lines = path.read_text(encoding="utf-8").split("\n")
    except (OSError, UnicodeDecodeError) as exc:
        bad.append("- 스위트 대조: 스위트 출력 파일을 읽지 못했다(%s) — %s" % (type(exc).__name__, path))
        return
    alarms.extend("스위트 알림(%s): %s: %s" % (NOTE_NOT_REJECT, m.group(1), m.group(2))
                  for m in map(_ALARM_RE.fullmatch, lines) if m)
    first, m = suite_head(lines)
    if first is None:
        bad.append("- 스위트 대조: 출력 파일에 「스위트 대조 —」 머리 줄이 없다 — 대조가 멈춘 출력이다(%s)" % path)
        return
    wrote = suite.get("첫 줄", [""])[0]
    if wrote != first:
        bad.append("- 스위트 대조: 결과 파일의 첫 줄이 출력 파일의 머리 줄과 다르다 — %s" % path)
    code = suite.get("종료 코드", [""])[0]
    if m is None:
        bad.append("- 스위트 대조: 출력 파일의 머리 줄을 읽지 못했다 — %s" % first)
        return
    tip, base = head.get("브랜치 끝", [""])[0], head.get("기본 브랜치", [""])[0]
    problem = one_run_problem(lines) if tested is not None else None
    if problem:
        bad.append("- 스위트 대조: %s — %s" % (problem, path))
        return
    if tested is None and any(ln.startswith(TESTED_MARK) for ln in lines):   # 맨 뒤 PR 은 머리 줄의 두 커밋이 자기 것과 같다
        bad.append("- 스위트 대조: 다른 PR 과 합쳐 둔 커밋을 시험한 출력이다 — `--tested <이 PR 까지 합친 커밋>` 을 붙여 다시 대조한다: %s" % path)
        return
    if tested is not None:   # 머리 줄의 브랜치 끝은 묶음에서 전체 테스트를 부른 PR 의 것이다 — 이 PR 과 견주지 않는다
        bad.extend(tested_problems(roadmap_status.Git(str(root)), tested, m.group(3), tip, base))
        if not base.startswith(m.group(2)):
            bad.append("- 스위트 대조: 머리 줄의 기본 브랜치(%s)가 결과 파일 머리의 것(%s)과 다르다 — %s" % (m.group(2), _short(base), path))
    elif not tip.startswith(m.group(1)) or not base.startswith(m.group(2)):
        bad.append("- 스위트 대조: 머리 줄의 커밋(브랜치 끝 %s · 기본 브랜치 %s)이 결과 파일 머리의 것(%s · %s)과 다르다 — %s"
                   % (m.group(1), m.group(2), _short(tip), _short(base), path))
    judged = suite.get("판정 줄", [""])[0]
    if any(ln.startswith(SUITE_HEAD_START + NO_SUITE) for ln in lines):   # 종료 코드 7 — 머리 줄 다음 줄에 정지 줄이 온다
        want_code = "7"
        if judged != NO_SUITE:
            bad.append("- 판정 줄: 출력 파일이 「%s」 로 끝났는데 결과 파일의 판정 줄이 「%s」 가 아니다 — %s" % (NO_SUITE, NO_SUITE, judged or "(없음)"))
        notes.append("%s(종료 코드 7) — %s" % (NO_SUITE, NOTE_NOT_REJECT))
    else:
        verdicts = [ln.rstrip() for ln in lines if ln.startswith("판정:")]
        verdict = verdicts[-1] if verdicts else ""
        if judged != verdict:
            bad.append("- 판정 줄: 결과 파일의 판정 줄이 출력 파일의 판정 줄(%s)과 다르다 — %s" % (verdict or "없음", path))
        if verdict == VERDICT_OK:
            want_code = "0"
        elif verdict.startswith(VERDICT_UNSETTLED):   # 종료 코드 4 — 새 실패는 없고 이름으로 가르지 못한 단위가 있다
            want_code = "4"
            units = [ln.rstrip() for ln in lines if ln.startswith("- 이름 대조 불가")]
            notes.append("이름으로 가르지 못한 단위(종료 코드 4) — %s: %s" % (NOTE_NOT_REJECT, " / ".join(units) or "출력 파일 참고"))
        elif verdict.startswith(VERDICT_NEW):
            want_code = "1"
            bad.append("- 스위트 대조: 새 실패가 남았다 — 반려 사유")
        else:
            want_code = None
            bad.append("- 스위트 대조: 판정이 「새 실패 없음」이 아니다(%s) — 받을 수 없다" % (verdict or "판정 줄 없음"))
    if want_code is not None and code != want_code:
        bad.append("- 종료 코드: 결과 파일은 %s · 출력 파일이 말하는 종료 코드는 %s" % (code or "(없음)", want_code))
    if want_code in ("0", "4", "7") and suite.get("새 실패", [""])[0] != "없음":
        bad.append("- 스위트 대조: 새 실패가 없는 출력인데 결과 파일의 「- 새 실패:」 가 「없음」 이 아니다 — %s" % (suite.get("새 실패", ["(없음)"])[0]))
    names: List[str] = []
    for ln in lines:
        m = _BASELINE_RE.fullmatch(ln.rstrip())
        if m and m.group(1):
            names = [n.strip() for n in m.group(1).split(" · ") if n.strip()]
    written = suite.get("기준선에도 있는 실패", [""])[0]
    written_names = [] if written in ("", "없음") else [n.strip() for n in written.split(" · ") if n.strip()]
    if sorted(names) != sorted(written_names):
        bad.append("- 스위트 대조: 출력 파일의 양쪽 다 있는 실패(%s)와 결과 파일의 기준선에도 있는 실패(%s)가 다르다"
                   % (" · ".join(names) or "없음", " · ".join(written_names) or "없음"))
    if names:
        notes.append("기준선에도 있는 실패 %d개 — 반려 사유가 아니다(사용자에게 따로 보인다): %s" % (len(names), " · ".join(names)))


_REVIEW_NUM_RE = re.compile(r"-review-([0-9]+)\.md")


def _review_places(lines: List[str]):
    """(자리, 줄) 목록과 펜스가 닫히지 않았는지. 코드 블록 안 줄은 빼고, 자리는 「첫 소절 앞」 이나 그 줄이 든 `### ` 소절 머리다
    (펜스 안의 `### ` 줄은 소절 머리가 아니다). 펜스가 열린 채 절이 끝나면 둘째 값이 참이다 — 뒤 줄을 건너뛴 허가가 아니다."""
    out: List[Tuple[str, str]] = []
    place = "첫 소절 앞"
    *marked, (_, still_open) = workflow_superpowers.fenced_lines(lines + [""])   # 끝에 더한 빈 줄이 펜스 안이면 닫히지 않은 것이다
    for ln, fenced in marked:
        if fenced:
            continue
        if ln.startswith("### "):
            place = "「%s」" % ln.strip()
            continue
        out.append((place, ln))
    return out, still_open


def _down_reason(place: str, ln: str) -> Optional[str]:
    """줄이 「리뷰어가 돌지 못했다」 는 보고면 그 사유, 아니면 None.
    첫 소절 앞은 그 글자가 든 줄이면 어떤 꼴이든 보고다. 소절 안은 키 꼴(`- 통합 리뷰어가 돌지 못했다: <사유>`)만 보고다 —
    지적을 옮겨 적는 자리라 문장 속 언급 · 인용은 세지 않지만, 키 꼴은 진짜 보고와 가를 수 없어 받지 않는 쪽이다.
    값이 없음 · 빈 값이면 돌았다는 뜻이다(틀의 「값이 없으면 없음」)."""
    if REVIEWER_DOWN not in ln:
        return None
    if place != "첫 소절 앞":
        m = _KEY_RE.fullmatch(ln)
        if not m or m.group(1).strip() != REVIEWER_DOWN:
            return None
    why = ln.split(REVIEWER_DOWN, 1)[1].strip(" :—-")
    return None if why in ("", "없음") else why


def check_review(root, roadmap: str, epic: str, pr, sections, bad: List[str]) -> None:
    """`## 통합 리뷰` — 리뷰어가 돌지 못했다고 적었거나 펜스가 닫히지 않았거나 리뷰어 원문이 없거나 비면 받지 않는다."""
    lines = sections["통합 리뷰"]
    report_dir = result_read_path(root, roadmap, epic, pr).parent   # 링크 낀 보고 폴더는 여기서 Fail(3)
    places, open_fence = _review_places(lines)
    down = [(place, why) for place, why in ((p, _down_reason(p, ln)) for p, ln in places) if why is not None]
    files = [m.group(2).strip() for m in map(_KEY_RE.fullmatch, unfenced(lines)) if m and m.group(1).strip() == REVIEW_KEYS[0]]
    if down:
        place, why = down[0]
        where, hint = (place, "") if place == "첫 소절 앞" else (
            place + " 머리 뒤",
            " — 옮겨 적은 지적이면 그 줄을 「- 키: 값」 꼴이 아니게 고쳐 쓰고, "
            "리뷰어가 정말 돌지 못했으면 리뷰어를 다시 돌리거나 그 줄을 첫 소절 앞에 둔다")
        bad.append("- 통합 리뷰: %s(%s) — %s에 있다. 이 결과는 받지 않는다. 담당자를 다시 보낸다%s" % (REVIEWER_DOWN, why, where, hint))
    if open_fence:
        bad.append("- 통합 리뷰: ``` 펜스가 닫히지 않았다 — 그 뒤 줄을 읽지 않았다. 이 결과는 받지 않는다. 담당자를 다시 보낸다")
    if down or open_fence:
        return
    if not files:
        bad.append("- 통합 리뷰: 「- %s:」 줄도 「- %s:」 줄도 없다 — 리뷰가 돌았다는 근거가 없다" % (REVIEW_KEYS[0], REVIEWER_DOWN))
    for f in files:
        name = Path(f).name
        lead = "merge-prep-%s" % stem(pr)
        m = _REVIEW_NUM_RE.fullmatch(name[len(lead):]) if name.startswith(lead) else None
        if m is None:
            bad.append("- 통합 리뷰: 리뷰어 원문 파일 이름이 기대와 다르다(%s-review-<번호>.md) — %s" % (lead, f))
            continue
        path = review_read_path(root, roadmap, epic, pr, m.group(1))   # 읽기용 — 링크 낀 보고 폴더는 여기서 Fail(3)
        given = Path(f) if f.startswith("/") else report_dir / f
        try:
            inside = given.parent.resolve() == report_dir.resolve()
        except (OSError, ValueError):
            inside = False
        if not inside:
            bad.append("- 통합 리뷰: 리뷰어 원문 파일이 보고 폴더 밖에 있다 — %s" % f)
        elif path.is_symlink():
            bad.append("- 통합 리뷰: 리뷰어 원문 파일이 링크다 — %s" % f)
        else:
            try:
                size = path.stat().st_size
            except (OSError, ValueError):
                size = None
            if not size:
                bad.append("- 통합 리뷰: 리뷰어 원문 파일이 %s — %s" % ("없다" if size is None else "비었다", f))


def check_blocked(sections, bad: List[str]) -> None:
    """`## 막힘` 이 비었거나 「없음」 이 아니면 담당자가 막혔다고 적은 것이다 — 내용을 보이고 받지 않는다."""
    said = [ln.strip() for ln in sections[BLOCKED_SECTION] if ln.strip()]
    said = [ln for ln in said if ln not in ("없음", "- 없음")]
    if said:
        bad.append("- 막힘: 담당자가 막힘을 적었다 — %s" % " / ".join(ln[2:] if ln.startswith("- ") else ln for ln in said))


_COMMIT_RE = re.compile(r"[0-9a-f]{40}")


def _ancestor(git, a: str, b: str) -> Optional[bool]:
    """a 가 b 와 같거나 b 의 조상인지. 확인하지 못하면 None 이다 — 커밋 40자가 아니거나, git 이 읽지 못하거나, 얕은 클론이라
    이력이 잘려 「아니다」 를 믿을 수 없을 때다(`Git.is_ancestor` 는 이것들도 False 로 낸다)."""
    if not (_COMMIT_RE.fullmatch(a) and _COMMIT_RE.fullmatch(b)):
        return None
    rc, _out, err = git.run_err("merge-base", "--is-ancestor", a, b)
    answer = branch_tip.ancestor_answer(rc, err)
    if answer is False:
        src, out, _err = git.run_err("rev-parse", "--is-shallow-repository")
        return False if src == 0 and out.strip() == "false" else None
    return answer


def check_judged(git, tip: str, base: str, tip_now: str, base_now: str, judged: str, bad: List[str]) -> None:
    """건너뛰기 판단에 쓴 기본 브랜치 커밋(judged)과 테스트한 브랜치 끝(tip)을 지금의 두 끝에 견준다."""
    if judged != base_now:
        bad.append("- 판단한 기본 브랜치: %s · 지금 %s — 판단한 뒤에 또 움직였다" % (_short(judged), _short(base_now)))
    for name, commit, broken in (("판단한 기본 브랜치", judged, "아직 합치지 않았다"),
                                 ("결과 파일의 브랜치 끝", tip, "테스트한 커밋이 브랜치에 없다")):
        got = _ancestor(git, commit, tip_now)
        if got is not True:
            bad.append("- %s: %s · 지금 브랜치 끝 %s — %s" % (
                name, _short(commit), _short(tip_now), broken if got is False else "조상인지 확인하지 못했다(git 이 읽지 못했거나 얕은 클론이다)"))
    if _ancestor(git, base, judged) is None:   # 들어온 변경을 견줄 시작점이다 — 읽지 못하면 건너뛸 근거가 없다
        bad.append("- 결과 파일의 기본 브랜치: %s — 확인하지 못했다(git 이 읽지 못했거나 얕은 클론이다). 들어온 변경을 견줄 수 없다" % _short(base))


def _fact(name: str, files: Optional[List[str]], why: str) -> str:
    if files is None:
        return "%s: 확인하지 못했다 — %s" % (name, why)
    shown = [f if f.isprintable() and " · " not in f else repr(f) for f in files]   # 줄바꿈이 든 이름이 다른 줄을 흉내 내지 못하게
    return "%s %d개: %s" % (name, len(files), " · ".join(shown)) if files else "%s: 없음" % name


def judged_facts(git, tip: str, base: str, tip_now: str, judged: str) -> List[str]:
    """리더가 볼 사실 두 줄 — 들어온 변경과 PR 이 함께 바꾼 파일 · 테스트 뒤 PR 에서 바뀐 파일(기본 브랜치에서 온 것은 뺀다)."""
    names = ("겹친 파일", "테스트 뒤 PR 에서 바뀐 파일")
    if not (_COMMIT_RE.fullmatch(tip) and _COMMIT_RE.fullmatch(base)):
        return [_fact(n, None, "결과 파일의 커밋이 40자가 아니다") for n in names]
    both, why = None, "공통 조상이 없다"
    fork = git.merge_base(judged, tip_now)
    if fork is not None:
        (rc1, came), (rc2, mine) = git.diff_names(base, judged, [""]), git.diff_names(fork, tip_now, [""])
        if rc1 == 0 and rc2 == 0:
            both = sorted(set(came) & set(mine))
        else:
            why = "git diff 가 실패했다(rc %d · %d)" % (rc1, rc2)
    elif git.failures:
        why = git.failures[-1]
    after = git.touched(tip_now, [tip, judged], [""])
    return [_fact(names[0], both, why), _fact(names[1], after, git.failures[-1] if after is None else "")]


def check(root, roadmap: str, epic: str, branch: str, pr, fetch: bool = True, notes: Optional[List[str]] = None,
          judged: Optional[str] = None, facts: Optional[List[str]] = None, alarms: Optional[List[str]] = None,
          tested: Optional[str] = None) -> List[str]:
    """결과 파일을 원천(지금의 원격 · 스위트 출력 파일 · 리뷰어 원문 · PR 본문)과 견준다. 어긋남 줄 목록(없으면 받는다).
    `notes` 목록을 주면 받을 때 사용자에게 따로 보일 줄을, `alarms` 목록을 주면 받든 받지 않든 보일 스위트 알림 줄을 거기에 담는다.
    `judged`(건너뛰기 판단에 쓴 기본 브랜치 커밋)를 주면 두 끝의 비교가 `check_judged` 로 바뀌고 `facts` 에 사실 두 줄을 담는다.
    `tested`(묶음 시험에서 이 PR 까지 합친 커밋)를 주면 스위트 출력을 `tested_problems` 로 견주고 `facts` 에 사실 한 줄을 더한다."""
    text = _read_file(result_read_path(root, roadmap, epic, pr))
    sections, bad = parse_result(text)
    head = section_keys("머리", sections["머리"], HEAD_KEYS, bad)
    if head.get("PR", [""])[0] != head_value(pr):
        bad.append("- PR: 결과 파일은 %s 의 것이다 · 지금 보는 것은 %s — 다른 대상의 결과다" % (head.get("PR", ["(없음)"])[0], head_value(pr)))
    tip_now, base_now = current_ends(root, branch, fetch)
    tip, base = head.get("브랜치 끝", [""])[0], head.get("기본 브랜치", [""])[0]
    if judged is not None:
        git = roadmap_status.Git(str(root))
        check_judged(git, tip, base, tip_now, base_now, judged, bad)
        if facts is not None:
            facts.extend(judged_facts(git, tip, base, tip_now, judged))
    else:
        if tip != tip_now:
            bad.append("- 브랜치 끝: 결과 파일 %s · 지금 %s — origin/%s 의 끝" % (_short(tip), _short(tip_now), branch))
        if base != base_now:
            bad.append("- 기본 브랜치: 결과 파일 %s · 지금 %s — 건너뛸 수 있는지 먼저 판단한다(references/merge-order.md 「건너뛰기 기준」). "
                       "아니면 「다시 대조」 담당자를 보낸다" % (_short(base), _short(base_now)))
    if tested is not None and facts is not None:
        rc, files = roadmap_status.Git(str(root)).diff_names(tested, tip_now, [""])
        if tip != base and _ancestor(roadmap_status.Git(str(root)), tip, base) is None:
            facts.append(BASE_UNSURE % (_short(tip), _short(base)))
        facts.append(_fact("시험한 커밋과 지금 브랜치 끝에서 다른 파일", files if rc == 0 else None, "git diff 가 실패했다(rc %d)" % rc))
    section_keys("리뷰 뒤 반영", sections["리뷰 뒤 반영"], AFTER_KEYS, bad)
    check_suite(root, roadmap, epic, pr, sections, head, bad, notes if notes is not None else [],
                alarms if alarms is not None else [], tested)
    check_review(root, roadmap, epic, pr, sections, bad)
    check_blocked(sections, bad)
    body = section_keys("PR 본문", sections["PR 본문"], BODY_KEYS, bad)
    wrote = body.get("쓴 절", [""])[0]
    names = [n.strip() for n in wrote.split(" · ") if n.strip()]
    team = L._known_layout(L.frontmatter(L._read(Path(root) / roadmap)), roadmap) == team_layout.LAYOUT_TEAM   # 모르는 값은 Fail(3)
    if wrote != NO_PR_BODY and not names:
        bad.append("- PR 본문: 「- 쓴 절:」 의 값이 비었다 — 절 이름 또는 「%s」 를 적는다" % NO_PR_BODY)
    elif wrote == NO_PR_BODY and not team:
        bad.append("- PR 본문: 로드맵이 옛 형식인데 「%s」 를 적었다 — 옛 형식은 PR 본문에 절을 쓴다" % NO_PR_BODY)
    elif wrote != NO_PR_BODY and team:
        bad.append("- PR 본문: 로드맵이 team 형식인데 절 목록(%s)을 적었다 — team 형식은 「%s」 를 적는다" % (" · ".join(names), NO_PR_BODY))
    elif wrote != NO_PR_BODY:
        try:
            got, _slug = gh_repo.gh_out(str(root), ["pr", "view", str(pr), "--json", "body", "--jq", ".body"])
        except gh_repo.GhStop as exc:
            raise L.Fail(3, "PR 본문을 읽지 못했다: %s" % exc)
        lines = [ln.rstrip() for ln in got.split("\n")]
        for n in names:
            if "## " + n not in lines:
                bad.append("- PR 본문: 「## %s」 절이 PR #%s 본문에 없다 — gh pr view" % (n, pr))
    return bad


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
    for name in ("pr", "job", "plan"):
        f.add_argument("--" + name)
    f.add_argument("--worktree", required=True)
    f.add_argument("--leader-model", default=LEADER_MODEL_UNKNOWN)
    f.add_argument("--mode", choices=sorted(MODES), default="first")
    f.add_argument("--via", choices=("session", "agent"), default="session")
    f.add_argument("--tested", help="여러 PR 을 합쳐 시험할 때 이 PR 까지 합친 커밋 40자")
    f.add_argument("--tested-output", help="이미 끝난 묶음 시험의 출력 파일")
    c = sub.add_parser("check", help="결과 파일을 원천과 견준다")
    for name in ("roadmap", "epic", "branch"):
        c.add_argument("--" + name, required=True)
    for name in ("pr", "job", "plan"):
        c.add_argument("--" + name)
    c.add_argument("--no-fetch", action="store_true")
    c.add_argument("--judged-base", help="건너뛰기 판단에 쓴 기본 브랜치 커밋 40자")
    c.add_argument("--tested", help="여러 PR 을 합쳐 시험했을 때 이 PR 까지 합친 커밋 40자")
    a = ap.parse_args(argv)
    try:
        check_args(a)
        root = Path(a.root) if a.root else L.top()
        who = target_of(root, a)
        if a.tested is not None and not _COMMIT_RE.fullmatch(a.tested):
            raise L.Fail(2, "--tested 는 커밋 40자다: %r" % a.tested)
        if a.cmd == "check":
            if a.judged_base is not None and not _COMMIT_RE.fullmatch(a.judged_base):
                raise L.Fail(2, "--judged-base 는 커밋 40자다: %r" % a.judged_base)
            notes: List[str] = []
            facts: List[str] = []
            alarms: List[str] = []
            bad = check(root, a.roadmap, a.epic, a.branch, who, not a.no_fetch, notes, a.judged_base, facts, alarms, a.tested)
            if not bad:
                print("머지 준비 결과 대조: 받음 — %s" % result_read_path(root, a.roadmap, a.epic, who))
                print(WORKER_FILES)
                for line in notes + facts + alarms:
                    print(line)
                return 0
            print("머지 준비 결과 대조: 받지 않음 — 어긋남 %d개" % len(bad))
            for line in bad + facts + alarms:
                print(line)
            return 1
        if a.tested_output is not None and a.tested is None:
            raise L.Fail(2, "--tested-output 은 --tested 와 함께만 쓴다")
        if a.tested is not None and a.mode != "first":
            raise L.Fail(2, "--tested 는 --mode %s 와 함께 쓰지 않는다 — 다시 대조는 지금 기본 브랜치에서 새로 시험한다" % a.mode)
        fill_notes: List[str] = []
        send, result, ask = fill(root, a.roadmap, a.epic, a.branch, who, a.worktree, a.mode, a.via, fill_notes, a.leader_model,
                                 a.tested, a.tested_output)
        print("머지 준비 보내는 글 — %s" % send)
        print("결과 파일 — %s" % result)
        print("물음 파일 — %s" % ask)
        for line in fill_notes:
            print(line)
        return 0
    except L.Fail as exc:
        print(PREFIX + str(exc), file=sys.stderr)
        return exc.rc
    except Exception as exc:   # 예상 밖 예외도 3 — 쓰지 못한 것이다
        print(PREFIX + "내부 오류로 하지 못했다(%s: %s)" % (type(exc).__name__, exc), file=sys.stderr)
        return 3


if __name__ == "__main__":
    sys.exit(main())
