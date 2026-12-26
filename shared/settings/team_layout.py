#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""team_layout.py — team 형식(머리말 `layout: team`)의 이름과 경로가 나오는 한 곳.

표준 라이브러리와 형제 plugin_tag(없어도 불러진다)만 import 한다 — 다른 모듈이 이 모듈을 import 하므로 거꾸로 import 하면 돈다.
경로는 상수를 `/` 로 이어 만든다. 읽기만 한다(파일을 쓰지 않는다).

명령줄: team_layout.py check --roadmap <로드맵 파일> [--base <ref>]
        종료 코드 0 통과 · 1 어긋남 · 2 사용법 · 3 검사 불가 — 검사는 team_check 가 한다.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path
from typing import NamedTuple, Optional

try:
    import plugin_tag  # 형제 사본 — 없는 사본에서도 이 모듈은 불러진다(check 의 사유 줄이 이름 자리에 devbrew 를 쓴다)
except ImportError:
    plugin_tag = None

LAYOUT_KEY = "layout"
LAYOUT_TEAM = "team"
LAYOUTS = (LAYOUT_TEAM,)
LEADER_ROLE = "leader"
WORKER_ROLE = "worker"
ROLES = (LEADER_ROLE, WORKER_ROLE)

ROADMAP_FILE = "roadmap.md"
RULES_FILE = "RULES.md"
HANDBOOK_FILE = "HANDBOOK.md"
ROLE_DOC = "CLAUDE.md"
REVIEW_FILE = "REVIEW.md"
STATUS_FILE = "STATUS.md"
INBOX_DIR = "inbox"
INTENT_DIR = "intent"
ORIGINAL_FILE = "original.md"
JOBS_DIR = "jobs"
INTENT_FILE = "INTENT.md"
SOURCES_FILE = "sources.md"
DESIGN_FILE = "design.md"
SAID_FILE = "said.md"               # 하신 말 파일 — 옛 형식은 `<에픽>.` 을 앞에 붙인다(user_words.py)
SAID_TABLE_FILE = "said-table.md"   # 쓴 자리 표 — 위와 같다
RESULTS_DIR = "results"
KEEP_FILE = ".gitkeep"
BLOCKED_FILE = "BLOCKED.md"
STATE_BRANCH_PREFIX = "conductor/"   # 리더 상태 브랜치 이름의 접두

STAGES = ("design", "plan", "implement", "review")
PLANNED_STAGES = ("plan", "implement", "review")
PLAIN_FLOW_STAGES = ("진행 중", "결과 받음")   # 설계 없는 흐름의 단계 글자(설계 §10) — 브랜치 있음 · 받음 줄 있음

# 단계의 기본 역할 — 단계 이름으로 고른다. design 은 leader, plan · implement 는 worker, review 는 None(역할 문서를 주지 않는다, 설계 §6).
_DEFAULT_ROLES = {"design": LEADER_ROLE, "plan": WORKER_ROLE, "implement": WORKER_ROLE, "review": None}

_JOB_NAME_RE = re.compile(r"[A-Za-z0-9][A-Za-z0-9_-]*")
_PLAN_FILE_RE = re.compile(r"plan-([1-9][0-9]*)\.md")
_PLAN_SHAPE_RE = re.compile(r"plan-([0-9]+)\.md")
_RESULT_RE = re.compile(r"(%s)(?:-plan-([1-9][0-9]*))?-([1-9][0-9]*)\.md" % "|".join(STAGES))


class UnknownLayout(ValueError):
    """머리말 `layout` 의 값이 알려진 형식이 아니다 — `.value` 가 그 값이다."""

    def __init__(self, value: str):
        super().__init__("알 수 없는 layout 값: %r" % value)
        self.value = value


def _unquote(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
        return value[1:-1]
    return value


def layout_of(meta: dict) -> Optional[str]:
    """머리말의 형식. 키가 없으면 None, 알려진 값이면 그 값, 아니면(빈 값 포함) UnknownLayout."""
    if LAYOUT_KEY not in meta:
        return None
    value = _unquote(str(meta[LAYOUT_KEY]).strip())
    if value in LAYOUTS:
        return value
    raise UnknownLayout(value)


def team_name_problem(name: str) -> Optional[str]:
    """팀 폴더 이름으로 못 쓰는 사유 한 줄, 쓸 수 있으면 None."""
    if name in ROLES:
        return "역할 이름(%s)은 팀 이름으로 쓰지 않는다" % name
    if name in (".", ".."):
        return "팀 이름으로 . · .. 을 쓰지 않는다(%r)" % name
    return None


def job_name_problem(name: str) -> Optional[str]:
    """작업 이름으로 못 쓰는 사유 한 줄, 쓸 수 있으면 None."""
    if name in ROLES:
        return "역할 이름(%s)은 작업 이름으로 쓰지 않는다" % name
    if not _JOB_NAME_RE.fullmatch(name):
        return "작업 이름은 영문자 · 숫자로 시작하고 영문자 · 숫자 · _ · - 만 쓴다(%r)" % name
    return None


def count_arg_problem(name: str, value: Optional[str]) -> Optional[str]:
    """`--pr` · `--plan` 값이 1 이상의 숫자가 아닐 때의 사유 한 줄(값이 없으면 None — 있는지는 target_args_problem 이 본다)."""
    if value is not None and not (value.isascii() and value.isdigit() and int(value) > 0):
        return "--%s 는 1 이상의 숫자여야 한다: %r" % (name, value)
    return None


def target_args_problem(team: bool, pr: Optional[str], job: Optional[str], plan: Optional[str]) -> Optional[str]:
    """로드맵 형식과 맞지 않는 대상 인자의 사유 한 줄 — team 형식은 `--job` · `--plan`, 옛 형식은 `--pr` 만 받는다."""
    if team:
        if pr is not None or job is None or plan is None:
            return "team 형식은 --job 과 --plan 을 받고 --pr 은 받지 않는다"
    elif pr is None or job is not None or plan is not None:
        return "옛 형식은 --pr 을 받고 --job · --plan 은 받지 않는다"
    return None


def job_rel(job: str, *names: str) -> str:
    return "/".join((JOBS_DIR, job) + names)


def sources_rel(job: str) -> str:
    return job_rel(job, SOURCES_FILE)


def intent_rel(job: str) -> str:
    return job_rel(job, INTENT_FILE)


def original_rel() -> str:
    return INTENT_DIR + "/" + ORIGINAL_FILE


def plan_name(n: int) -> str:
    if n < 1:
        raise ValueError("계획 번호는 1 이상이다: %r" % n)
    return "plan-%d.md" % n


def plan_number(name: str) -> Optional[int]:
    """`plan-<n>.md` 의 n(0 으로 시작하지 않는 1 이상의 수). 그 꼴이 아니면 None."""
    m = _PLAN_FILE_RE.fullmatch(name)
    return int(m.group(1)) if m else None


def plan_shape_digits(name: str) -> Optional[str]:
    """`plan-<숫자>.md` 모양이면 그 숫자 글자(0 · 앞의 0 포함), 아니면 None — 올바른 이름은 `plan_number` 가 가린다."""
    m = _PLAN_SHAPE_RE.fullmatch(name)
    return m.group(1) if m else None


def result_name(stage: str, attempt: int, plan: Optional[int] = None) -> str:
    if stage not in STAGES:
        raise ValueError("단계 이름이 아니다: %r" % stage)
    if attempt < 1:
        raise ValueError("시도 번호는 1 이상이다: %r" % attempt)
    if plan is None:
        return "%s-%d.md" % (stage, attempt)
    if stage == STAGES[0]:
        raise ValueError("%s 결과에는 계획 번호가 붙지 않는다" % stage)
    if plan < 1:
        raise ValueError("계획 번호는 1 이상이다: %r" % plan)
    return "%s-plan-%d-%d.md" % (stage, plan, attempt)


def parse_result_name(name: str) -> Optional[tuple]:
    """결과 파일 이름 → (단계, 계획 | None, 시도). 꼴이 아니면 None."""
    m = _RESULT_RE.fullmatch(name)
    if not m or (m.group(2) and m.group(1) == STAGES[0]):
        return None
    return (m.group(1), int(m.group(2)) if m.group(2) else None, int(m.group(3)))


def job_of_path(roadmaps_dir: str, rel: str) -> Optional[tuple]:
    """`<roadmaps_dir><팀>/jobs/<과제>/<나머지>` 꼴이면 (Team, 과제, 나머지), 아니면 None."""
    if not rel.startswith(roadmaps_dir):
        return None
    parts = rel[len(roadmaps_dir):].split("/")
    if len(parts) < 4 or parts[1] != JOBS_DIR or not parts[0] or not parts[3]:
        return None
    if team_name_problem(parts[0]) or job_name_problem(parts[2]):
        return None
    return Team(roadmaps_dir, parts[0]), parts[2], "/".join(parts[3:])


def handbook(roadmaps_dir: str) -> str:
    return roadmaps_dir + HANDBOOK_FILE


def role_doc(roadmaps_dir: str, role: str) -> str:
    if role not in ROLES:
        raise ValueError("역할 이름이 아니다: %r" % role)
    return roadmaps_dir + role + "/" + ROLE_DOC


def common_docs(roadmaps_dir: str) -> tuple:
    """로드맵 폴더 바로 아래의 공통 문서 셋 — 역할 문서 둘과 공통 규칙 파일의 레포 상대 경로."""
    return tuple(role_doc(roadmaps_dir, r) for r in ROLES) + (handbook(roadmaps_dir),)


def default_role(stage: str) -> Optional[str]:
    """단계의 기본 역할. review 는 None(역할 문서를 주지 않는다). STAGES 밖이면 ValueError."""
    if stage not in _DEFAULT_ROLES:
        raise ValueError("단계 이름이 아니다: %r" % stage)
    return _DEFAULT_ROLES[stage]


def leader_ref(default_ref: str, state_tip: Optional[str] = None) -> str:
    """리더가 쓰는 파일(팀 규칙 파일)을 읽을 ref — 고르기만 한다. 상태 브랜치의 끝(`state_tip`)이 있으면 그것, 없으면
    `default_ref` 를 그대로 돌려준다. 상태 브랜치의 끝은 `team_status.rules_tip` 이 계산해 넘긴다(켜짐 · 사본 있음 ·
    남의 고침 없음일 때만 끝을 준다)."""
    return state_tip or default_ref


class Team(NamedTuple):
    roadmaps_dir: str
    name: str

    @property
    def dir(self) -> str:
        return self.roadmaps_dir + self.name

    def path(self, team_rel: str) -> str:
        return self.dir + "/" + team_rel

    @property
    def roadmap(self) -> str:
        return self.path(ROADMAP_FILE)

    @property
    def rules(self) -> str:
        return self.path(RULES_FILE)

    @property
    def original(self) -> str:
        return self.path(original_rel())

    @property
    def status(self) -> str:
        return self.path(STATUS_FILE)

    @property
    def inbox(self) -> str:
        return self.path(INBOX_DIR)

    @property
    def jobs(self) -> str:
        return self.path(JOBS_DIR)

    def job(self, job: str, *names: str) -> str:
        return self.path(job_rel(job, *names))

    def intent(self, job: str) -> str:
        return self.path(intent_rel(job))

    def sources(self, job: str) -> str:
        return self.path(sources_rel(job))

    def results(self, job: str) -> str:
        return self.job(job, RESULTS_DIR)

    def keep(self, job: str) -> str:
        return self.job(job, RESULTS_DIR, KEEP_FILE)

    def design(self, job: str) -> str:
        return self.job(job, DESIGN_FILE)

    def plan(self, job: str, n: int) -> str:
        return self.job(job, plan_name(n))

    def result(self, job: str, stage: str, attempt: int, plan: Optional[int] = None) -> str:
        return self.job(job, RESULTS_DIR, result_name(stage, attempt, plan))

    def blocked(self, job: str) -> str:
        return self.job(job, RESULTS_DIR, BLOCKED_FILE)


def team_from_roadmap(roadmaps_dir: str, roadmap_rel: str) -> Team:
    """`<roadmaps_dir><팀>/roadmap.md` 꼴의 경로에서 Team. 꼴이 아니거나 팀 이름이 역할 이름이면 ValueError."""
    if not roadmap_rel.startswith(roadmaps_dir):
        raise ValueError("로드맵 폴더(%s) 밖이다: %s" % (roadmaps_dir, roadmap_rel))
    parts = roadmap_rel[len(roadmaps_dir):].split("/")
    if len(parts) != 2 or not parts[0] or parts[1] != ROADMAP_FILE:
        raise ValueError("<팀>/%s 꼴이 아니다: %s" % (ROADMAP_FILE, roadmap_rel))
    problem = team_name_problem(parts[0])
    if problem:
        raise ValueError(problem)
    return Team(roadmaps_dir, parts[0])


def main(argv=None) -> int:
    # 이 파일의 정본은 shared/settings/ 이고 플러그인 scripts/ 에는 심볼릭 링크로 있다. 링크로 실행하면
    # sys.path[0] 은 링크 대상의 폴더(shared/settings)라 플러그인에 남은 team_check 를 못 찾는다 —
    # 실행한 링크의 폴더(풀지 않는다)를 앞에 넣는다.
    sys.path.insert(0, str(Path(sys.argv[0]).absolute().parent))
    try:
        import team_check  # noqa: E402 — 함수 안에서 가져온다(team_check 가 이 모듈을 가져오므로 맨 위에서 하면 import 가 돈다)
    except ModuleNotFoundError as exc:
        if exc.name != "team_check":
            raise
        # qg 사본에는 team_check 가 없다 — traceback 대신 사유 한 줄.
        tag = plugin_tag.plugin_name() if plugin_tag is not None else "devbrew"
        sys.stderr.write("[%s] 이 플러그인에는 check 명령이 없다 — spec-distill 의 scripts/team_layout.py check 로 부른다\n" % tag)
        return 3
    return team_check.run(argv)


if __name__ == "__main__":
    sys.exit(main())
