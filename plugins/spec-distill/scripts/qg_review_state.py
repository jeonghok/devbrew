#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""머지 앞 qg 리뷰의 상태 파일을 만들고 옮기고 읽는 명령 일곱 — open · send · back · record · next · gate · render.

명령줄: `qg_review_state.py <명령> --roadmap <로드맵> --target <대상> [--repo <레포>] [--at <YYYY-MM-DD HH:MM>]`.
대상은 옛 형식 `pr<번호>`, team 형식 `<과제>-plan<n>`. 뺄 파일은 옛 형식 `--spec <설계문서>` · team 형식
`--job-dir <과제 폴더>` 가운데 하나다(open · record · next · gate). 경로는 레포 상대경로다.

종료 코드: 0 됨(관문 열림 포함) · 1 관문 닫힘 · 2 사용법 · 3 파일을 읽거나 쓰지 못함(상태 파일을 읽지 못함 포함) ·
4 받지 않음(`open` 거절 · 그 상태에서 할 수 없는 쓰기).

쓰기 명령은 그 대상의 마지막 리뷰에만 쓴다 — 상태 파일 경로를 인자로 받지 않는다. 판정에 보는 것은 상태 파일 · 거기 적힌
경로의 파일 · 보관 폴더 · git · 인자뿐이다.

`back --reported` 는 리더가 담당자의 최종 보고를 받았다고 알리는 것이다. 결과를 얻었고 보관 폴더에 끝남 표시(`worker-done`)도 있으면
상태 파일을 쓴 뒤 그 담당자의 자리를 `conductor_ledger.cleanup_agent` 로 거두고, 그 일을 첫 줄 뒤에 `담당자의 자리 · ` 줄로 낸다.
이 정리는 지휘 장부 · 주인 기록 · 담당자의 워크트리 · 보이는 세션도 보고, 장부와 주인 기록을 고친다.
거두지 못해도 판정과 종료 코드는 같다.
"""
from __future__ import annotations

import argparse
import contextlib
import copy
import datetime
import functools
import json
import os
import re
import shutil
import stat
import subprocess
import sys
from pathlib import Path, PurePosixPath
from typing import List, Optional, Sequence, Tuple

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import conductor_ledger as L  # noqa: E402
import qg_review_archive as A  # noqa: E402
import qg_review_file as F  # noqa: E402
import repo_defaults  # noqa: E402
import team_layout as T  # noqa: E402

RC_OK, RC_CLOSED, RC_USAGE, RC_FILE, RC_REFUSED = 0, 1, 2, 3, 4

GIT = shutil.which("git") or "git"
COMMANDS = ("open", "send", "back", "record", "next", "gate", "render")
EXCLUDING = ("open", "record", "next", "gate")    # 뺄 파일(--spec | --job-dir)이 필수인 명령

OBTAINED = ("얻음", "리뷰할 것 없음")             # 리뷰할 것 없음은 지적 목록을 얻은 것과 같이 다룬다
FIRST_CAP = 2
ASK_TWO_MAX = "두 번까지"
ONE_MORE = "한 번 더 돌려보낸다"
CLEAN_CLOSES = ("막는 지적 없음", "재리뷰로 이어짐", "사용자가 남김")
FIRST_AFTER = ("막는 지적 없음", "사용자가 남김", "리뷰 없이 감")
FAILED_CLOSES = ("다시 보냄", "리뷰 없이 감")
OPEN_HANDLINGS = (F.NO_HANDLING, F.RETURNED_AGAIN)

WORKER_DONE = "worker-done"   # 담당자가 끝에 보관 폴더에 두는 끝남 표시
REPORT_KIND = "report"
RESOURCE_KIND = "qg 보관"
LEGACY_TRACES = ("pr-body", "ledger")
LEGACY_SITES = ("premerge", "recheck")
LEGACY_NOTICE = "알림 · 옛 흔적이 있다 — PR 전체를 처음부터 리뷰한다"
LEGACY_PR_BODY = "할 일 · 사용자 차례 · 옛 PR 본문의 막는 지적과 사용자 답을 한 번 보인다"
BACK_NEXT = ("할 일 · next 를 부른다 · 돌아온 결과를 상태 파일에 옮겼다 — "
             "다음 할 일은 next 가 정한다")
REPO_OFF_HEAD = ("--repo 가 리뷰받는 브랜치 끝에 서 있지 않다 — --repo 의 HEAD %s · --head %s. "
                 "리뷰받는 브랜치를 체크아웃한 자리를 --repo 로 준다")
GLOB_SPECIALS = "\\*?["
RECORD_NAMES = ("CHANGELOG.md", "README.md")     # 어느 폴더에 있든 기록 파일
OLD_TARGET_RE = re.compile("pr[1-9][0-9]*")
ASK_FAILED_ID = "q-failed"
ASK_TWO_MAX_ID = "q-cap"
ASK_URGENT_ID = "q-urgent"
ASK_UNFIXED_ID = "q-unfixed-%d"          # 뒤 수는 그 질문을 적을 때의 「돌려보냄」 줄 수 — 세기를 처음부터 다시 할 자리

ASK_FAILED = "지적 목록을 얻지 못함"
ASK_UNFIXED = "고치지 않은 막는 지적"
ASK_WORKER = "담당자가 옮긴 질문"
ASK_URGENT = "급한 배포"                 # 스크립트가 먼저 띄우지 않는다 — 사용자가 긴급 배포를 요청했을 때 리더가 묻고 답만 적는다
STOP_EPIC = "이 에픽을 멈춘다"
RESEND, NO_REVIEW_GO = "다시 보낸다", "리뷰 없이 머지 준비로 간다"
RETURN_AGAIN, ACCEPT_REBUTTAL = "다시 돌려보낸다", "반박을 받아들이고 남긴 지적으로 적는다"
LEAVE_REST = "남은 지적을 적고 머지 준비로 간다"
FIX_FIRST = "고친 뒤 간다"
CHOICES = {ASK_FAILED: (RESEND, NO_REVIEW_GO, STOP_EPIC),
           ASK_UNFIXED: (RETURN_AGAIN, ACCEPT_REBUTTAL, STOP_EPIC),
           ASK_TWO_MAX: (ONE_MORE, LEAVE_REST, STOP_EPIC),
           ASK_URGENT: (LEAVE_REST, FIX_FIRST, STOP_EPIC)}
RECOMMENDED_TAIL = "(권장)"
MOVED, NOT_YET, NO_FILE, OUT_OF_RANGE = F.RETURN_MOVED
EMPTY_RETURNS = (NO_FILE, OUT_OF_RANGE)
PICK_KINDS = ("고른 제안", "되올린 지적")
# 구현 담당자가 적는 처리 — 사용자 · 스크립트만 적는 값(사용자가 남김 · 다시 돌려보냄 · 리뷰 없이 가기로 함)은 받지 않는다.
WORKER_HANDLING_HEADS = (F.NO_HANDLING, F.FIXED + " ", F.REBUTTED, F.UNTOUCHED)
OUT_OF_RANGE_NOTICE = "알림 · 적어 낸 고친 커밋 %s 가 범위에 없다"
FIX_ELSEWHERE = ("고친 커밋이 이 레포에는 있지만 --repo 의 HEAD %s 에 들어 있지 않다 — %s. 아무것도 적지 않았다. 먼저 --repo 가 리뷰받는 "
                 "브랜치를 체크아웃한 자리인지 보고, 틀렸으면 자리를 고쳐 같은 입력으로 다시 부른다. 자리가 맞고 그 브랜치를 리베이스했으면 ")
REWRITE_WRITTEN = ("입력 없이 record 를 한 번 불러 이미 적힌 것을 「처리 없음」 으로 되돌린다. 그 지적의 새 해시는, 처리를 옮길 「돌려보냄」 이 "
                   "남아 있으면 그 처리와 함께 적고 없으면 next 가 말하는 대로 돌려보낸 뒤 적는다")
REWRITE_GIVEN = "이번 입력의 해시를 새 해시로 바꿔 다시 부른다"
RECORDS = "기록 파일(설계문서 · 계획 · 로드맵 폴더, %s)" % " · ".join(RECORD_NAMES)
SHOWN_COMMITS = 5
# 입력 항목 — 종류마다 (칸 이름, 꼴) — 꼴: line(한 줄 · 빈 글 아님) · text(여러 줄 · 빈 글 아님) · any(여러 줄 · 빈 글 됨) · int
ITEM_FIELDS = {
    "answer": (("question", "line"), ("ask_kind", "line"), ("value", "line"), ("original", "any")),
    "handling": (("finding", "int"), ("value", "line")),
    "return": (("worker", "line"), ("handling_file", "line")),
    "return_moved": (("value", "line"),),
    "pick": (("text", "text"), ("from_order", "int"), ("pick_kind", "line")),
    "worker_ask": (("question", "line"), ("text", "text")),
    "stop_rule": (("text", "any"),),
}


class GitError(Exception):
    """git 이 답하지 못했다 — 사유 글을 담는다."""


class Usage(Exception):
    """사용법이 틀렸다(종료 코드 2) — 사유 글은 표준 오류로 낸다."""


class Stop(Exception):
    """명령을 끝낸다 — 종료 코드와 표준 출력에 낼 줄들."""

    def __init__(self, rc: int, lines: List[str]):
        super().__init__("\n".join(lines))
        self.rc = rc
        self.lines = lines


# ---------------------------------------------------------------- git

def _git(repo, *args: str) -> str:
    p = subprocess.run([GIT, "-C", str(repo), *args], capture_output=True, encoding="utf-8", errors="replace")
    if p.returncode:
        raise GitError("git %s → %d: %s" % (args[0], p.returncode, p.stderr.strip()[:400]))
    return p.stdout


def resolve(repo, ref: str) -> str:
    """ref → 커밋 해시."""
    return _git(repo, "rev-parse", "--verify", "--quiet", ref + "^{commit}").strip()


def merge_base(repo, base: str, head: str) -> str:
    return _git(repo, "merge-base", base, head).strip()


def glob_literal(path: str) -> str:
    return "".join("\\" + ch if ch in GLOB_SPECIALS else ch for ch in path)


def exclusions(spec: Optional[str] = None, job_dir: Optional[str] = None) -> List[str]:
    """리더가 쓰는 기록 파일 — 옛 형식은 설계문서, team 형식은 과제 폴더의 의도 파일과 결과 폴더의 리뷰 결과(이름은 team_layout)."""
    if (spec is None) == (job_dir is None):
        raise ValueError("spec 과 job_dir 가운데 하나만 준다")
    if spec is not None:
        return [glob_literal(spec)]
    job = glob_literal(job_dir.rstrip("/"))
    return ["/".join((job, T.INTENT_FILE)), "/".join((job, T.RESULTS_DIR, T.STAGES[-1] + "-*"))]


def record_files(record_dirs: Sequence[str]) -> List[str]:
    """기록 파일의 glob — 받은 폴더 아래 전부와 `RECORD_NAMES`. 레포 상대 폴더가 아닌 값(레포 루트 포함)은 뺀다."""
    folders = [PurePosixPath(d) for d in record_dirs]
    return ([glob_literal(str(d)) + "/**" for d in folders if d.parts and not d.is_absolute() and ".." not in d.parts]
            + ["**/" + name for name in RECORD_NAMES])


def _outside(exclude: List[str]) -> List[str]:
    return ["."] + [":(exclude,glob)" + p for p in exclude]


def base_commits(repo, start: str, end: str, exclude: List[str]) -> List[str]:
    """`start..end` 에서 뺄 파일 밖을 바꾼 커밋 — 기준 커밋(설계 §2). merge 커밋은 `has_merge` 가 따로 본다."""
    out = _git(repo, "log", "--format=%H", "%s..%s" % (start, end), "--", *_outside(exclude))
    return [line for line in out.splitlines() if line]


def differs(repo, start: str, end: str, exclude: List[str]) -> bool:
    """두 커밋의 파일이 뺄 파일 밖에서 다른가 — 사이의 커밋이 아니라 두 끝을 견준다."""
    return bool(_git(repo, "diff-tree", "-r", "--name-only", start, end, "--", *_outside(exclude)).strip())


def is_ancestor(repo, commit: str, head: str) -> bool:
    p = subprocess.run([GIT, "-C", str(repo), "merge-base", "--is-ancestor", commit, head],
                       capture_output=True, encoding="utf-8", errors="replace")
    if p.returncode not in (0, 1):
        raise GitError("git merge-base → %d: %s" % (p.returncode, p.stderr.strip()[:400]))
    return p.returncode == 0


def commit_exists(repo, commit: str) -> bool:
    """그 해시의 커밋이 이 레포에 있나 — 다른 브랜치나 다른 작업 폴더에서 만든 것도 있는 것이다."""
    return subprocess.run([GIT, "-C", str(repo), "cat-file", "-e", commit + "^{commit}"],
                          capture_output=True).returncode == 0


def has_merge(repo, start: str, end: str) -> bool:
    return bool(_git(repo, "rev-list", "--merges", "%s..%s" % (start, end)).strip())


class GitState:
    """git 에서 읽는 것 — 필요할 때 한 번만 읽는다. `start` 는 지적 목록을 얻은 마지막 리뷰의 끝(없으면 빈 글).
    `record_dirs` 는 기록 파일로 볼 폴더들(레포 상대경로)이다."""

    def __init__(self, repo, head: str, exclude: List[str], start: str = "", base: str = "",
                 record_dirs: Sequence[str] = ()):
        self.repo, self.head, self.exclude, self.start, self.base = repo, head, list(exclude), start, base
        self.beyond = self.exclude + record_files(record_dirs)

    @functools.cached_property
    def base_commits(self) -> List[str]:
        return base_commits(self.repo, self.start, self.head, self.exclude) if self.start else []

    @functools.cached_property
    def beyond_records(self) -> List[str]:
        """기준 커밋 가운데 기록 파일 밖도 바꾼 것. 이름을 바꾼 파일은 옛 경로와 새 경로를 모두 본다."""
        return base_commits(self.repo, self.start, self.head, self.beyond) if self.start else []

    @functools.cached_property
    def records_only(self) -> bool:
        """기준 커밋이 있고 그 커밋들이 기록 파일만 바꿨나. 리뷰받은 커밋이 브랜치에서 빠졌으면 남은 커밋만으로는 보이지
        않으므로 두 끝의 파일도 견준다."""
        return (bool(self.base_commits) and not self.beyond_records
                and not differs(self.repo, self.start, self.head, self.beyond))

    @functools.cached_property
    def merge(self) -> bool:
        return has_merge(self.repo, self.start, self.head) if self.start else False

    @functools.cached_property
    def merge_base(self) -> str:
        if not self.base:
            raise GitError("기본 브랜치를 받지 않아 PR 의 바탕을 정할 수 없다")
        return merge_base(self.repo, self.base, self.head)


# ---------------------------------------------------------------- 세는 수 · 상한 · 시작

def is_obtained(review: F.Review) -> bool:
    return review.result.kind in OBTAINED


def recheck_start(reviews: List[F.Review]) -> Optional[str]:
    """지적 목록을 얻은 마지막 리뷰의 범위 끝. 없으면 None."""
    for review in reversed(reviews):
        if is_obtained(review):
            return review.range_end
    return None


def _counted(review: F.Review) -> bool:
    return review.site == "recheck" and is_obtained(review)


def counted_rechecks(reviews: List[F.Review]) -> int:
    """세는 재리뷰 수 — 좁은 재리뷰 가운데 지적 목록을 얻은 것."""
    return sum(1 for review in reviews if _counted(review))


def _one_more(review: F.Review) -> bool:
    """그 리뷰의 답이 좁은 재리뷰를 한 번 더 허용하나 — 「한 번 더 돌려보낸다」 · 「급한 배포」 의 「고친 뒤 간다」 ·
    어느 질문에서든 남은 지적을 적었는데 남길 수 없는 새로 깨진 테스트가 있다. 「급한 배포」 는 마지막 답만 본다 —
    다만 「고친 뒤 간다」 로 이미 돌려보냈으면 답을 바꿔도 센다(그 고침이 사라지면 다시 돌려보내야 한다)."""
    if any(a.kind == ASK_TWO_MAX and a.answer == ONE_MORE for a in review.answers):
        return True
    urgent = [a.answer for a in review.answers if a.kind == ASK_URGENT]
    if FIX_FIRST in urgent and (urgent[-1] == FIX_FIRST or review.returns):
        return True
    left = urgent[-1:] == [LEAVE_REST] or any(a.kind == ASK_TWO_MAX and a.answer == LEAVE_REST for a in review.answers)
    return left and any(f.kind == A.KIND_BROKEN for f in review.blocking)


def cap(reviews: List[F.Review]) -> int:
    """상한 — 처음 2, 한 번 더 허용하는 답(`_one_more`)이 있는 리뷰마다 그 리뷰까지의 세는 수 + 1. 뒤 리뷰가 앞 상한을 줄이지 않는다."""
    limit, seen = FIRST_CAP, 0
    for review in reviews:
        if _counted(review):
            seen += 1
        if _one_more(review):
            limit = max(limit, seen + 1)
    return limit


# ---------------------------------------------------------------- 받는 상태

def inconsistency(reviews: List[F.Review]) -> str:
    """칸끼리 맞지 않는 값의 사유. 맞으면 빈 글."""
    for review in reviews[:-1]:
        if review.stage != "닫힘":
            return "차례 %d 은 마지막 리뷰가 아닌데 닫히지 않았다(단계 %s)" % (review.order, review.stage)
    for review in reviews:
        if review.stage != "닫힘":
            continue
        head = "차례 %d 이 「%s」 로 닫혔는데 " % (review.order, review.close_reason)
        if review.close_reason in CLEAN_CLOSES:
            if not is_obtained(review):
                return head + "지적 목록을 얻지 못했다"
            if any(f.handling in OPEN_HANDLINGS for f in review.blocking):
                return head + "처리 없음 · 다시 돌려보냄인 막는 지적이 있다"
            if review.asks:
                return head + "물을 것이 남았다"
            if any(line.moved == "아직" for line in review.returns):
                return head + "처리를 옮기지 않은 돌려보냄이 있다"
        if review.close_reason in FAILED_CLOSES and review.result.kind != "얻지 못함":
            return head + "지적 목록을 얻지 못한 리뷰가 아니다"
    return ""


def _decide(reviews: List[F.Review], gs: GitState, site: str) -> Tuple[bool, str, str]:
    """(받나, 까닭, 범위의 꼴) — 꼴은 `whole`(PR 전체) · `same`(마지막 리뷰와 같은 범위) · `recheck`(좁은 재리뷰)."""
    bad = inconsistency(reviews)
    if bad:
        return False, "상태 파일의 칸끼리 맞지 않는다 — " + bad, ""
    if not reviews:
        if site == "recheck":
            return False, "상태 파일이 없다 — 좁은 재리뷰가 아니라 첫 리뷰(--site premerge)를 연다", ""
        return True, "상태 파일이 없다", "whole"
    last = reviews[-1]
    reason = last.close_reason
    if last.stage != "닫힘":
        return False, "마지막 리뷰(차례 %d)가 닫히지 않았다 — 단계 %s" % (last.order, last.stage), ""
    if reason == "다시 보냄" and site == last.site:
        return True, "다시 보냄 — 같은 자리 · 같은 범위", "same"
    if site == "asked":
        row = refuses_asked(reviews, gs)
        if row is not None:
            return False, ("마지막 리뷰(차례 %d)가 「%s」 로 닫혔고 까닭 %d(%s)이 풀리지 않았다 — "
                           "이름으로 청한 리뷰도 받지 않는다" % (last.order, reason, row.reason,
                                                       REASON_NAMES[row.reason])), ""
        return True, "마지막 리뷰가 닫혀 있다 — 이름으로 청한 리뷰", "whole"
    if reason == "다시 보냄":
        return False, "마지막 리뷰가 「다시 보냄」 으로 닫혔다 — 같은 자리(--site %s)로 연다" % last.site, ""
    if reason == "재리뷰로 이어짐":
        if site != "recheck":
            return False, "마지막 리뷰가 「재리뷰로 이어짐」 으로 닫혔다 — 좁은 재리뷰(--site recheck)를 연다", ""
        if not gs.base_commits:
            return False, ("기준 커밋이 없다 — 지적 목록을 얻은 마지막 리뷰의 끝 %s 뒤에 리더 기록 파일 밖을 "
                           "바꾼 커밋이 없다" % gs.start[:8]), ""
        answered = any(a.kind in (ASK_TWO_MAX, ASK_URGENT) for a in last.answers)
        if counted_rechecks(reviews) >= cap(reviews) and not answered:
            return False, "세는 재리뷰가 상한(%d)에 닿았다 — 「두 번까지」 · 「급한 배포」 의 답이 없다" % cap(reviews), ""
        return True, "좁은 재리뷰", "recheck"
    if reason in FIRST_AFTER:
        if any(r.site == "premerge" for r in reviews):
            return False, "마지막 리뷰가 「%s」 로 닫혔고 머지 앞 첫 리뷰가 이미 있다" % reason, ""
        if site != "premerge":
            return False, "머지 앞 첫 리뷰가 없다 — 첫 리뷰(--site premerge)를 연다", ""
        return True, "머지 앞 첫 리뷰가 없다", "whole"
    return False, "마지막 리뷰가 「%s」 으로 닫혔다" % reason, ""


def open_accepts(reviews: List[F.Review], git_state: GitState, site: str) -> Tuple[bool, str]:
    """설계 §2 「「열기」 가 받는 상태」 — (받나, 까닭)."""
    ok, why, _shape = _decide(reviews, git_state, site)
    return ok, why


def open_range(reviews: List[F.Review], gs: GitState, shape: str) -> Tuple[str, str]:
    if shape == "same":
        return reviews[-1].range_start, reviews[-1].range_end
    if shape == "recheck" and not gs.merge:
        return gs.start, gs.head
    return gs.merge_base, gs.head


# ---------------------------------------------------------------- 보관 폴더

def site_tag(site: str, target: str) -> str:
    return "asked" if site == "asked" else "%s-%s" % (site, target)


def legacy_folders(report_root: Path, target: str) -> List[Path]:
    """상태 파일 없는 같은 대상의 머지 앞 qg 보관 폴더 — 자리 글자 뒤가 `-` 이거나 이름 끝일 때만 같다."""
    if not report_root.is_dir():
        return []
    found = []
    for path in sorted(report_root.iterdir()):
        if path.is_symlink() or not path.is_dir() or not path.name.startswith("qg-"):
            continue
        if (path / F.STATE_NAME).exists():
            continue
        for site in LEGACY_SITES:
            token = "-%s-%s" % (site, target)
            at = path.name.find(token)
            while at != -1:
                after = at + len(token)
                if after == len(path.name) or path.name[after] == "-":
                    found.append(path)
                    break
                at = path.name.find(token, at + 1)
            if found and found[-1] == path:
                break
    return found


def archive_name(report_root: Path, epic: str, tag: str, date: str) -> str:
    stem = "qg-%s-%s-%s" % (epic, tag, date)
    name, n = stem, 1
    while (report_root / name).exists() or (report_root / name).is_symlink():
        n += 1
        name = "%s-%d" % (stem, n)
    return name


# ---------------------------------------------------------------- 명령

class Ctx:
    def __init__(self, a):
        self.a = a
        try:
            self.root = L.top(a.repo)
            self.report_root = L.mpath(self.root, a.roadmap).parent / L.FILES_DIR / REPORT_KIND
        except L.Fail as exc:
            raise Stop(RC_FILE if exc.rc != RC_USAGE else RC_USAGE, ["까닭 · " + str(exc)])
        self.exclude = exclusions(spec=a.spec, job_dir=a.job_dir) if a.cmd in EXCLUDING else []

    def git_state(self, reviews: List[F.Review], head: str, base: str = "") -> GitState:
        """이 대상의 GitState — 명령마다 같은 기록 폴더를 본다. 설정을 읽지 못했거나 깨졌으면 로드맵 폴더만 넘긴다."""
        dirs = [str(PurePosixPath(self.a.roadmap).parent)]
        try:
            found = repo_defaults.resolve(str(self.root))
            errors = found["errors"]    # 틀린 값은 예외가 아니라 여기로 온다 — 그 키는 None 이거나 기본값이다
        except repo_defaults.SettingsError as exc:
            errors = [str(exc)]
        if errors:
            print("[spec-distill] 레포 설정을 읽지 못했거나 값이 틀려 설계문서 · 계획 폴더의 파일을 기록 파일로 보지 않는다 — %s" % " · ".join(errors),
                  file=sys.stderr)
        else:
            dirs += [found["values"][key] for key in repo_defaults.DIR_KEYS]
        return GitState(self.root, head, self.exclude, recheck_start(reviews) or "", base, record_dirs=dirs)

    def reviews(self) -> List[F.Review]:
        try:
            return F.reviews_for(self.report_root, self.a.target)
        except F.Unreadable as exc:
            raise Stop(RC_FILE, ["까닭 · 상태 파일을 읽지 못했다 — " + exc.reason])

    def last(self) -> Tuple[List[F.Review], Path]:
        """그 대상의 리뷰들과 마지막 리뷰의 상태 파일 경로 — 쓰기 명령은 이 파일에만 쓴다."""
        reviews = self.reviews()
        if not reviews:
            raise Stop(RC_REFUSED, ["까닭 · 대상 %s 의 상태 파일이 없다 — 먼저 open 으로 연다" % self.a.target])
        bad = inconsistency(reviews)
        if bad:
            raise Stop(RC_REFUSED, ["까닭 · 상태 파일의 칸끼리 맞지 않는다 — " + bad])
        return reviews, self.paths()[reviews[-1].order]

    def paths(self) -> dict:
        """그 대상의 차례 → 상태 파일 경로. 마지막 리뷰의 경로를 찾지 못하면 Stop."""
        found = {}
        for path, archived in F.state_paths(self.report_root):
            if not archived:
                continue
            try:
                review = F.read_review(path)
            except F.Unreadable:
                continue
            if review.target == self.a.target:
                found[review.order] = path
        last = len(self.reviews())
        if last not in found:
            raise Stop(RC_FILE, ["까닭 · 마지막 리뷰(차례 %d)의 상태 파일을 다시 찾지 못했다" % last])
        return found


def _write(path: Path, review: F.Review) -> None:
    try:
        F.write_review(path, review)
    except (ValueError, OSError) as exc:
        raise Stop(RC_FILE, ["까닭 · 상태 파일을 쓰지 못했다 — %s" % exc])


def _ledger(fn, *args):
    """conductor_ledger 의 쓰기 — 그쪽 알림은 표준 오류로 보내고, 실패는 Stop 으로."""
    try:
        with contextlib.redirect_stdout(sys.stderr):
            return fn(*args)
    except L.Fail as exc:
        raise Stop(RC_USAGE if exc.rc == RC_USAGE else RC_FILE, ["까닭 · " + str(exc)])


def c_open(ctx: Ctx) -> int:
    a = ctx.a
    reviews = ctx.reviews()
    head = resolve(ctx.root, a.head)
    here = resolve(ctx.root, "HEAD")
    if here != head:  # record · next · gate 는 --repo 의 HEAD 로 기준 커밋을 본다
        raise Stop(RC_REFUSED, ["까닭 · " + REPO_OFF_HEAD % (here[:12], head[:12])])
    gs = ctx.git_state(reviews, head, resolve(ctx.root, a.base))
    ok, why, shape = _decide(reviews, gs, a.site)
    if not ok:
        folder = ctx.paths()[reviews[-1].order].parent if reviews else None
        raise Stop(RC_REFUSED, ["까닭 · " + why] + next_lines(reviews, gs, folder=folder))
    start, end = open_range(reviews, gs, shape)
    traces = []
    if not reviews and a.site == "premerge":
        traces = list(legacy_folders(ctx.report_root, a.target)) + list(a.legacy_trace or ())
    _ledger(L.need_holder, ctx.root, a.roadmap, a.session)
    tag = site_tag(a.site, a.target)
    name = archive_name(ctx.report_root, a.epic, tag, a.at[:10])
    folder = _ledger(L.resource_dir, ctx.root, a.roadmap, REPORT_KIND, name)
    if L.cs.SEP in str(folder):
        raise Stop(RC_FILE, ["까닭 · 보관 폴더 경로에 칸 구분자가 있어 자원 줄을 적을 수 없다: %s" % folder])
    order = len(reviews) + 1
    review = F.Review(site=a.site, site_tag=tag, target=a.target, order=order, range_start=start, range_end=end)
    try:
        F.write_review(folder / F.STATE_NAME, review)
    except (ValueError, OSError) as exc:
        raise Stop(RC_FILE, ["까닭 · 상태 파일을 쓰지 못했다 — %s" % exc])
    cells = L.cs.SEP.join((RESOURCE_KIND, str(folder), a.epic, "qg 리뷰 %s %d" % (tag, order), a.at))
    _ledger(L.add_resource, ctx.root, a.roadmap, a.session, cells)
    lines = ["보관 폴더 · %s" % folder, "범위 · %s..%s" % (start, end), "자리 글자 · %s" % tag]
    if traces:
        lines.append(LEGACY_NOTICE)
    if "pr-body" in traces:
        lines.append(LEGACY_PR_BODY)
    print("\n".join(lines))
    return RC_OK


def c_send(ctx: Ctx) -> int:
    """보내기 직전 `--phase start`(열림 → 보내는 중) · 보낸 뒤 `--phase done --worker`(보내는 중 → 보냄)."""
    a = ctx.a
    reviews, path = ctx.last()
    review = reviews[-1]
    want = "열림" if a.phase == "start" else "보내는 중"
    if review.stage != want:
        raise Stop(RC_REFUSED, ["까닭 · 마지막 리뷰(차례 %d)의 단계가 %s 이다 — send --phase %s 는 %s 에서만 받는다"
                                % (review.order, review.stage, a.phase, want)])
    if a.phase == "start":
        review.stage = "보내는 중"
    else:
        review.stage, review.worker = "보냄", "%s · %s" % (a.worker, a.at)
    _write(path, review)
    lines = ["단계 · " + review.stage]
    if review.worker:
        lines.append("담당자 · " + review.worker)
    print("\n".join(lines))
    return RC_OK


def _two_max_text(limit: int, blocking: List[F.Finding]) -> str:
    stuck = sum(1 for f in blocking if f.kind == A.KIND_BROKEN)
    head = "세는 재리뷰가 상한(%d)에 닿았는데 막는 지적 %d개가 돌아왔다 — 한 번 더 돌려보낼지, " % (limit, len(blocking))
    if stuck == len(blocking):  # 남길 수 있는 것이 없다 — 받지 않을 답을 묻지 않는다
        return head + "이 에픽을 멈출지 · 모두 새로 깨진 테스트 %d개라 남기지 못한다" % stuck
    return head + "남은 지적을 적고 머지 준비로 갈지" + (
        " · 그중 새로 깨진 테스트 %d개는 남기지 못한다" % stuck if stuck else "")


def apply_outcome(reviews: List[F.Review], out: A.Outcome) -> F.Review:
    """돌아온 결과를 마지막 리뷰에 옮기고, 닫을 수 있으면 「막는 지적 없음」 으로 닫는다."""
    review = reviews[-1]
    r = review.result
    r.kind, r.reason, r.seen_range = out.kind, out.reason, out.seen_range
    r.verdict_line = out.verdict_line
    if out.kind == A.NOT_OBTAINED:
        review.asks.append(F.Ask(kind="지적 목록을 얻지 못함", id=ASK_FAILED_ID, text=out.reason))
        review.stage = "돌아옴"
        return review
    review.blocking += out.blocking
    if out.blocking and counted_rechecks(reviews) >= cap(reviews):
        review.asks.append(F.Ask(kind=ASK_TWO_MAX, id=ASK_TWO_MAX_ID,
                                 text=_two_max_text(cap(reviews), out.blocking)))
    if not review.blocking and not review.asks:
        review.stage, review.close_reason = "닫힘", "막는 지적 없음"
    else:
        review.stage = "돌아옴"
    return review


def _worker_done(folder: Path) -> bool:
    """보관 폴더에 끝남 표시가 보통 파일로 있나 — 링크와 폴더는 표시가 아니다."""
    try:
        return stat.S_ISREG(os.lstat(str(folder / WORKER_DONE)).st_mode)
    except FileNotFoundError:
        return False


def _put_worker_away(ctx: Ctx, review: F.Review, folder: Path) -> List[str]:
    """최종 보고를 받은 담당자의 자리를 거두고 알릴 줄들을 낸다. 결과나 끝남 표시가 없으면 부르지 않는다. 거두지 않은 까닭은 모두 한
    줄이다. 상태 파일은 이미 썼으므로 어떤 예외도(Ctrl-C 와 SystemExit 도) 밖으로 내지 않는다."""
    try:
        missing = [] if is_obtained(review) else ["보관 폴더에서 얻은 결과"]
        missing += [] if _worker_done(folder) else ["끝남 표시 %s" % WORKER_DONE]
        name = _worker_name(review)
        if missing:
            said = ["거두지 않았다 — 없는 것: %s" % " · ".join(missing)]
        elif name != name.strip() or L.cs.SEP in name or not any(c.isalnum() for c in name):
            said = ["거두지 않았다 — 상태 파일에서 담당자의 이름을 얻지 못했다: %r" % name]
        else:
            rc, said = L.cleanup_agent(ctx.root, ctx.a.roadmap, L.session_or_fail(None), name)
            said = said if rc == RC_OK else ["다 거두지 못했다(종료 코드 %d) — %s" % (rc, " · ".join(said) or "까닭을 받지 못했다")]
    except BaseException as exc:   # noqa: BLE001 — 이 뒤에 하는 일은 줄을 내는 것뿐이다
        said = ["거두다 멈췄다 — %s: %s" % (type(exc).__name__, exc)]
        if not isinstance(exc, Exception):   # 중간에 끊겼다 — 어디까지 지웠는지 정리가 말하지 못했다
            said = [said[0] + " · 자리가 어떤 상태인지는 확인하지 못했다"]
    return ["담당자의 자리 · " + " ".join(x.splitlines()).encode("utf-8", "backslashreplace").decode("utf-8") for x in said]


def c_back(ctx: Ctx) -> int:
    """보내는 중 · 보냄 → 돌아옴(또는 바로 닫힘). 판정은 보관 폴더의 파일만 본다 — `--reported` 의 정리는 판정을 쓴 뒤의 일이다."""
    reviews, path = ctx.last()
    review = reviews[-1]
    if review.stage not in ("보내는 중", "보냄"):
        raise Stop(RC_REFUSED, ["까닭 · 마지막 리뷰(차례 %d)의 단계가 %s 이다 — back 은 보내는 중 · 보냄에서만 받는다"
                                % (review.order, review.stage)])
    out = A.read_archive(path.parent, review)
    apply_outcome(reviews, out)
    _write(path, review)
    print("\n".join([BACK_NEXT] + out.notices), flush=ctx.a.reported)   # 정리는 오래 걸릴 수 있다 — 판정부터 낸다
    if ctx.a.reported:
        print("\n".join(_put_worker_away(ctx, review, path.parent)))
    return RC_OK


# ---------------------------------------------------------------- 답 적기 · 닫는 조건

def latest_answers(review: F.Review) -> dict:
    """질문 정체 → 그 정체의 마지막 답(앞 답은 「사용자 답」 칸에 남는다)."""
    out = {}
    for a in review.answers:
        out[a.id] = a
    return out


def _unfixed(handling: str) -> bool:
    """반박 · 손대지 않음(꼬리 포함) — 고치지 않은 막는 지적의 질문이 다루는 처리."""
    return handling.startswith(F.REBUTTED) or handling.startswith(F.UNTOUCHED)


def _open(handling: str) -> bool:
    return handling in OPEN_HANDLINGS


def _leavable(review: F.Review) -> List[F.Finding]:
    """「남은 지적을 적고 머지 준비로 간다」 로 남길 수 있는 막는 지적 — 처리가 열렸거나 고치지 않은 것. 새로 깨진
    테스트는 머지 준비의 스위트 대조가 막으므로 남기지 못한다."""
    return [f for f in review.blocking
            if f.kind != A.KIND_BROKEN and (_open(f.handling) or _unfixed(f.handling))]


def urgent_refusal(review: F.Review) -> str:
    """「급한 배포」 의 답을 받지 않는 사유 — 받을 수 있으면 빈 글. `record` 의 거절과 `next` 의 안내 줄이 함께 본다."""
    where = "마지막 리뷰(차례 %d)" % review.order
    if not is_obtained(review):
        return "%s에 돌아온 지적 목록이 없다(단계 %s)" % (where, review.stage)
    stop = _stopping_answer(review) if review.stage == "닫힘" and review.close_reason == STOPPED else None
    if review.stage != "돌아옴" and not (stop and stop.kind == ASK_URGENT):
        return "%s의 단계가 %s 이다 — 「%s」 의 답은 돌아옴에서만 받는다" % (where, review.stage, ASK_URGENT)
    if any(line.moved == NOT_YET for line in review.returns):
        return "처리를 아직 옮기지 않은 「돌려보냄」 이 있다 — 그 처리를 옮긴 뒤 적는다"
    other = [a for a in review.asks if a.kind != ASK_TWO_MAX]
    if other:
        return "물을 것이 남았다(「%s」) — 그 답을 먼저 적는다" % other[0].kind
    if not _leavable(review):
        return "남길 수 있는 막는 지적이 없다 — 새로 깨진 테스트는 남기지 못한다"
    return ""


def _reset_index(review: F.Review, answer: F.Answer) -> int:
    """「다시 돌려보낸다」 답이 세기를 처음부터 다시 하는 자리 — 그 앞의 「돌려보냄」 줄 수."""
    head = ASK_UNFIXED_ID.split("%")[0]
    tail = answer.id[len(head):] if answer.id.startswith(head) else ""
    if F.ORDER_RE.fullmatch(tail):
        return int(tail)
    # 정체에 줄 수가 없으면(손으로 지은 질문) 답을 적은 때보다 늦게 보낸 줄만 뒤로 본다.
    return sum(1 for line in review.returns if line.at <= answer.at)


def empty_returns(review: F.Review) -> int:
    """쓸 처리 없이 끝난 「돌려보냄」 수 — 마지막 「옮김」 줄이나 「다시 돌려보낸다」 답 가운데 늦은 것의 뒤(설계 §4)."""
    start = 0
    for i, line in enumerate(review.returns):
        if line.moved == MOVED:
            start = i + 1
    for a in review.answers:
        if a.kind == ASK_UNFIXED and a.answer == RETURN_AGAIN:
            start = max(start, _reset_index(review, a))
    return sum(1 for line in review.returns[start:] if line.moved in EMPTY_RETURNS)


def set_handling(f: F.Finding, value: str) -> None:
    """처리를 새로 적는다 — 되돌린 커밋 칸을 비운다(판정 11: 새 처리를 적으면 비운다). 되돌리기는 `revert_unreachable` 만 한다."""
    f.handling, f.reverted = value, ""


def _add_ask(review: F.Review, kind: str, ident: str, text: str) -> None:
    if not any(a.kind == kind for a in review.asks):
        review.asks.append(F.Ask(kind=kind, id=ident, text=text))


def _ask_unfixed(review: F.Review) -> None:
    count = sum(1 for f in review.blocking if _unfixed(f.handling))
    _add_ask(review, ASK_UNFIXED, ASK_UNFIXED_ID % len(review.returns),
             "구현 담당자가 고치지 않고 돌아온 막는 지적 %d개 — 다시 돌려보낼지, "
             "반박을 받아들이고 남긴 지적으로 적을지" % count)


def _after_empty(review: F.Review) -> None:
    """쓸 처리 없이 끝난 줄이 두 번째면 그 지적들을 「손대지 않음 — …」 으로 적고 고치지 않은 막는 지적의 질문을 적는다."""
    if not review.returns or review.returns[-1].moved not in EMPTY_RETURNS or empty_returns(review) < 2:
        return
    value = F.UNTOUCHED_NO_FILE if review.returns[-1].moved == NO_FILE else F.UNTOUCHED_OUT_OF_RANGE
    changed = [f for f in review.blocking if _open(f.handling)]
    for f in changed:
        set_handling(f, value)
    if changed:
        _ask_unfixed(review)


def _fixed_hash(handling: str) -> str:
    return handling[len(F.FIXED) + 1:].split(" — ", 1)[0] if handling.startswith(F.FIXED + " ") else ""


def revert_unreachable(review: F.Review, gs: GitState) -> List[str]:
    """「고친 커밋 <해시>」 가운데 기준 커밋에 없는 것을 「처리 없음」 으로 되돌린다 — 알림 줄들을 낸다.

    되돌렸으면 마지막 「옮김」 줄의 값을 「옮겼으나 범위 밖 커밋」 으로 바꾼다(그 줄이 그 처리를 옮겼다).
    """
    notices, base = [], None
    for f in review.blocking:
        h = _fixed_hash(f.handling)
        if not h:
            continue
        if base is None:
            base = gs.base_commits
        if not any(c.startswith(h) for c in base):
            f.handling, f.reverted = F.NO_HANDLING, h
            notices.append(OUT_OF_RANGE_NOTICE % h)
    if notices:
        for line in reversed(review.returns):
            if line.moved == MOVED:
                line.moved = OUT_OF_RANGE
                break
    return notices


def refuse_elsewhere(review: F.Review, given: Sequence[int], gs: GitState) -> None:
    """고친 커밋이 이 레포에는 있는데 HEAD 의 조상이 아닌 막는 지적이 있으면 거절한다. `given` 은 이번 입력이 처리를 적은 지적
    번호다 — 이미 적혀 있던 것과 이어 가는 법이 다르다."""
    found = []
    for n, f in enumerate(review.blocking, 1):
        h = _fixed_hash(f.handling)
        if h and commit_exists(gs.repo, h) and not is_ancestor(gs.repo, h, gs.head):
            found.append((n, h, n in given))
    if not found:
        return
    what = " · ".join("막는 지적 %d 의 %s(%s)" % (n, h, "이번 입력" if new else "이미 적힘") for n, h, new in found)
    how = [REWRITE_WRITTEN] if any(not new for _n, _h, new in found) else []
    how += [REWRITE_GIVEN] if any(new for _n, _h, new in found) else []
    _refuse(FIX_ELSEWHERE % (gs.head[:12], what) + ". 그리고 ".join(how))


def _all_left(review: F.Review) -> bool:
    return bool(review.blocking) and all(f.handling == F.USER_LEFT for f in review.blocking)


def recheck_cause(review: F.Review, gs: GitState) -> List[str]:
    """막는 지적을 모두 남겼는데도 「재리뷰로 이어짐」 으로 닫힌 까닭 줄 — 그 닫힘이 아니면 빈 목록."""
    if review.close_reason != "재리뷰로 이어짐" or not _all_left(review):
        return []
    found = gs.beyond_records
    if found:
        more = " 외 %d개" % (len(found) - SHOWN_COMMITS) if len(found) > SHOWN_COMMITS else ""
        return ["알림 · 막는 지적은 모두 남겼지만 %s 밖을 바꾼 커밋이 있어 재리뷰로 이어진다 — %s%s"
                % (RECORDS, " · ".join(c[:8] for c in found[:SHOWN_COMMITS]), more)]
    if gs.base_commits and not gs.records_only:
        return ["알림 · 막는 지적은 모두 남겼지만 리뷰가 본 끝 %s 와 지금 HEAD %s 의 파일이 %s 밖에서 달라 재리뷰로 이어진다"
                % (gs.start[:8], gs.head[:8], RECORDS)]
    return []


def close_if_ready(review: F.Review, reviews: List[F.Review], git_state: GitState) -> F.Review:
    """「돌아옴」 인 리뷰를 설계 §1 「닫는 조건」 의 사유 차례로 보고, 맞으면 닫는다."""
    if review.stage != "돌아옴":
        return review
    latest = latest_answers(review).values()
    answers = {(a.kind, a.answer) for a in latest}

    def close(reason: str) -> F.Review:
        review.stage, review.close_reason = "닫힘", reason
        return review

    if any(a.answer == STOP_EPIC for a in latest):
        return close("에픽을 멈춤")
    if (ASK_FAILED, NO_REVIEW_GO) in answers:
        return close("리뷰 없이 감")
    if (ASK_FAILED, RESEND) in answers:
        return close("다시 보냄")
    if review.asks or not is_obtained(review):
        return review
    if review.blocking:
        if any(_open(f.handling) for f in review.blocking) or any(x.moved == NOT_YET for x in review.returns):
            return review
        if git_state.base_commits and not (_all_left(review) and git_state.records_only):
            return close("재리뷰로 이어짐")
        if any(f.handling == F.USER_LEFT for f in review.blocking):
            return close("사용자가 남김")
        return review
    return close("막는 지적 없음")


def _reopen(review: F.Review) -> None:
    review.stage, review.close_reason = "돌아옴", ""


def _refuse(why: str):
    raise Stop(RC_REFUSED, ["까닭 · " + why])


def _check_value(kind: str, name: str, value, shape: str) -> None:
    where = "%s 항목의 %s" % (kind, name)
    if shape == "int":
        if isinstance(value, bool) or not isinstance(value, int) or value < 1:
            raise Usage("%s 는 1 이상의 정수다: %r" % (where, value))
        return
    if not isinstance(value, str):
        raise Usage("%s 는 글이다: %r" % (where, value))
    if shape in ("line", "text") and value.strip() == "":
        raise Usage("%s 가 비었다" % where)
    if shape == "line" and ("\n" in value or "\r" in value):
        raise Usage("%s 는 한 줄이다 — 여러 줄을 접어 적지 않는다: %r" % (where, value))


def load_items(path: Optional[str]) -> List[dict]:
    """`record --input` 의 JSON — `{"items": [...]}`. 꼴이 틀리면 Usage, 읽지 못하면 Stop(rc 3)."""
    if path is None:
        return []
    try:
        with open(path, "r", encoding="utf-8") as fh:
            text = fh.read()
    except (OSError, UnicodeDecodeError) as exc:
        raise Stop(RC_FILE, ["까닭 · 입력 파일을 읽지 못했다 — %s" % exc.__class__.__name__])
    try:
        data = json.loads(text)
    except ValueError as exc:
        raise Usage("입력 파일이 JSON 이 아니다 — %s" % exc)
    if not isinstance(data, dict) or set(data) != {"items"} or not isinstance(data["items"], list):
        raise Usage('입력은 {"items": [...]} 하나다')
    for item in data["items"]:
        if not isinstance(item, dict) or not isinstance(item.get("kind"), str) or item["kind"] not in ITEM_FIELDS:
            raise Usage("항목의 kind 가 틀 밖이다: %r" % (item,))
        fields = ITEM_FIELDS[item["kind"]]
        if set(item) != {"kind"} | {name for name, _shape in fields}:
            raise Usage("%s 항목의 칸은 %s 이다: %s" % (item["kind"], ", ".join(n for n, _s in fields),
                                                    ", ".join(sorted(item))))
        for name, shape in fields:
            _check_value(item["kind"], name, item[name], shape)
        _check_item(item)
    return data["items"]


def _check_item(item: dict) -> None:
    """상태와 무관한 항목 값 검사."""
    kind = item["kind"]
    if kind == "answer":
        if item["ask_kind"] not in F.ASK_KINDS:
            raise Usage("ask_kind 가 틀 밖이다: %r" % item["ask_kind"])
        value = item["value"].rstrip()
        if value.endswith(RECOMMENDED_TAIL):
            raise Usage("답 값에서 「%s」 꼬리를 떼고 적는다: %r" % (RECOMMENDED_TAIL, item["value"]))
        allowed = CHOICES.get(item["ask_kind"])
        if allowed and item["value"] not in allowed:
            raise Usage("「%s」 질문의 답은 %s 가운데 하나다: %r" % (item["ask_kind"], " · ".join(allowed), item["value"]))
        if item["ask_kind"] == ASK_URGENT:
            if item["question"] != ASK_URGENT_ID:
                raise Usage("「%s」 의 질문 정체는 %s 다: %r" % (ASK_URGENT, ASK_URGENT_ID, item["question"]))
            if item["original"].strip() == "":
                raise Usage("「%s」 의 original 이 비었다 — 긴급 배포를 요청한 사용자의 말을 싣는다" % ASK_URGENT)
    elif kind == "handling":
        value = item["value"]
        if not F.HANDLING_RE.fullmatch(value) or not value.startswith(WORKER_HANDLING_HEADS):
            raise Usage("처리 값은 처리 없음 · 고친 커밋 <해시> · 반박 · 손대지 않음 가운데 하나다(꼬리 「 — <글>」): %r"
                        % value)
    elif kind == "return":
        worker, path = item["worker"], item["handling_file"]
        if " · " in worker or worker != worker.strip():
            raise Usage("담당자 이름에 ` · ` · 앞뒤 빈칸을 쓰지 않는다: %r" % worker)
        if not Path(path).is_absolute():
            raise Usage("처리 파일은 절대경로다: %r" % path)
    elif kind == "return_moved" and item["value"] not in (MOVED, NO_FILE):
        raise Usage("return_moved 값은 %s · %s 가운데 하나다: %r" % (MOVED, NO_FILE, item["value"]))
    elif kind == "pick" and item["pick_kind"] not in PICK_KINDS:
        raise Usage("pick_kind 는 %s 가운데 하나다: %r" % (" · ".join(PICK_KINDS), item["pick_kind"]))


class Recorder:
    """「답 적기」 한 번 — 마지막 리뷰(메모리 안)에 항목을 차례로 적는다. 거절이면 아무것도 쓰지 않는다."""

    def __init__(self, reviews: List[F.Review], gs: GitState, at: str):
        self.reviews, self.review, self.gs, self.at = reviews, reviews[-1], gs, at
        self.notices: List[str] = []
        self.prior_changed: List[F.Review] = []
        self.evaluate = False

    def reopen(self) -> None:
        """닫힌 리뷰를 되돌린다."""
        if self.review.stage == "닫힘":
            _reopen(self.review)
        self.evaluate = True

    def need_stage(self, what: str, *stages: str) -> None:
        if self.review.stage not in stages:
            _refuse("마지막 리뷰(차례 %d)의 단계가 %s 이다 — %s 는 %s 에서만 받는다"
                    % (self.review.order, self.review.stage, what, " · ".join(stages)))

    def answer(self, item: dict) -> None:
        if item["ask_kind"] == ASK_URGENT:
            self.urgent(item)
            return
        rv, ident, value = self.review, item["question"], item["value"]
        asked = [a for a in rv.asks if a.id == ident]
        prior = latest_answers(rv).get(ident)
        kind = asked[0].kind if asked else (prior.kind if prior else None)
        if kind is None:
            _refuse("마지막 리뷰(차례 %d)에 질문 %s 가 없다" % (rv.order, ident))
        if kind != item["ask_kind"]:
            _refuse("질문 %s 의 종류는 「%s」 다 — 「%s」 로 적지 않는다" % (ident, kind, item["ask_kind"]))
        if not asked:
            if prior.answer == value and prior.answer_text == item["original"]:
                return                                   # 같은 답 — 다시 적지 않는다
            if rv.stage != "닫힘":
                _refuse("질문 %s 는 이미 답했다 — 다른 답은 닫힌 리뷰에서 다시 띄운 질문에만 적는다" % ident)
        if kind == ASK_WORKER:
            self.need_stage("담당자가 옮긴 질문의 답", "보냄", "돌아옴")
        else:
            self.need_stage("답", "돌아옴", "닫힘")
        left = _leavable(rv)
        if kind == ASK_TWO_MAX and value == LEAVE_REST and not left \
                and any(_open(f.handling) or _unfixed(f.handling) for f in rv.blocking):
            _refuse("남길 수 있는 막는 지적이 없다 — 새로 깨진 테스트는 남기지 못한다. 「%s」 나 「%s」 로 적는다"
                    % (ONE_MORE, STOP_EPIC))
        if rv.stage != "보냄":
            self.reopen()
        rv.asks = [a for a in rv.asks if a.id != ident]
        question = asked[0].text if asked else prior.question       # 물을 것에서 내리기 전에 질문 글을 옮긴다
        rv.answers.append(F.Answer(id=ident, kind=kind, answer=value, at=self.at, answer_text=item["original"],
                                   question=question))
        if kind == ASK_UNFIXED and value in (RETURN_AGAIN, ACCEPT_REBUTTAL):
            to = F.RETURNED_AGAIN if value == RETURN_AGAIN else F.USER_LEFT
            for f in rv.blocking:
                if _unfixed(f.handling):
                    set_handling(f, to)
        elif kind == ASK_TWO_MAX and value == LEAVE_REST:
            for f in left:
                set_handling(f, F.USER_LEFT)
        elif kind == ASK_FAILED and value == NO_REVIEW_GO:
            self.no_review_prior()

    def urgent(self, item: dict) -> None:
        """「급한 배포」 의 답 — 물을 것에 없어도 받고, 떠 있는 「두 번까지」 를 함께 내린다."""
        rv, value = self.review, item["value"]
        left = _leavable(rv)
        prior = latest_answers(rv).get(ASK_URGENT_ID)
        changes = any(a.kind == ASK_TWO_MAX for a in rv.asks) or (value == LEAVE_REST and bool(left))
        if prior and (prior.answer, prior.answer_text) == (value, item["original"]) and not changes:
            return                                       # 같은 답 — 다시 적지 않는다
        why = urgent_refusal(rv)
        if why:
            _refuse(why)
        self.reopen()
        rv.asks = [a for a in rv.asks if a.kind != ASK_TWO_MAX]
        # 질문 글은 `render` 가 싣는다 — 사용자의 말은 답 원문에만 둔다.
        rv.answers.append(F.Answer(id=ASK_URGENT_ID, kind=ASK_URGENT, answer=value, at=self.at,
                                   answer_text=item["original"],
                                   question="긴급 배포 요청 — 남길 수 있는 막는 지적 %d개" % len(left)))
        if value == LEAVE_REST:
            for f in left:
                set_handling(f, F.USER_LEFT)

    def no_review_prior(self) -> None:
        """앞 리뷰에서 처리가 「고친 커밋」 인 막는 지적 가운데 아직 그 고침을 본 리뷰가 없는 것을 「리뷰 없이 가기로 함」 으로."""
        before = self.reviews[:-1]
        for i, prior in enumerate(before):
            if any(is_obtained(x) for x in before[i + 1:]):
                continue
            changed = False
            for f in prior.blocking:
                if f.handling.startswith(F.FIXED + " "):
                    set_handling(f, F.NO_REVIEW)
                    changed = True
            if changed:
                self.prior_changed.append(prior)

    def handle_return(self, item: dict) -> None:
        rv = self.review
        self.need_stage("돌려보냄", "돌아옴")
        if any(x.moved == NOT_YET for x in rv.returns):
            _refuse("처리를 아직 옮기지 않은 「돌려보냄」 이 있다 — 다시 돌려보내지 않는다")
        if rv.asks:
            _refuse("물을 것이 남았다(먼저 「%s」) — 답을 받은 뒤 돌려보낸다" % rv.asks[0].kind)
        if not any(_open(f.handling) for f in rv.blocking):
            _refuse("돌려보낼 막는 지적(처리 없음 · 다시 돌려보냄)이 없다")
        rv.returns.append(F.ReturnLine(worker=item["worker"], at=self.at, path=item["handling_file"]))
        self.evaluate = True

    def moved(self, item: dict, handlings: List[dict]) -> None:
        rv = self.review
        self.need_stage("처리 옮기기", "돌아옴")
        if not rv.returns or rv.returns[-1].moved != NOT_YET:
            _refuse("처리를 옮길 「아직」 인 「돌려보냄」 줄이 없다")
        if (item["value"] == MOVED) != bool(handlings):
            raise Usage("return_moved 「%s」 는 handling 항목을 함께 싣고, 「%s」 는 싣지 않는다" % (MOVED, NO_FILE))
        given, taken = [], 0
        for h in handlings:
            n = h["finding"]
            if n > len(rv.blocking):
                _refuse("막는 지적 %d 이 없다(마지막 리뷰의 막는 지적 %d개)" % (n, len(rv.blocking)))
            if _open(rv.blocking[n - 1].handling):
                set_handling(rv.blocking[n - 1], h["value"])
                given.append(n)
            else:
                taken = taken or n
        refuse_elsewhere(rv, given, self.gs)     # 되돌리기 앞에서 본다
        if taken:
            _refuse("막는 지적 %d 의 처리가 「%s」 다 — 돌려보낸 지적(처리 없음 · 다시 돌려보냄)에만 처리를 옮긴다"
                    % (taken, rv.blocking[taken - 1].handling))
        rv.returns[-1].moved = item["value"]
        self.notices += revert_unreachable(rv, self.gs)
        _after_empty(rv)
        if any(_unfixed(f.handling) for f in rv.blocking):
            _ask_unfixed(rv)
        self.evaluate = True

    def pick(self, item: dict) -> None:
        rv = self.review
        if rv.stage not in ("돌아옴", "닫힘"):
            _refuse("마지막 리뷰(차례 %d)가 도는 중이다(단계 %s) — 돌아온 뒤 적는다" % (rv.order, rv.stage))
        if not is_obtained(rv) or (rv.stage == "닫힘" and rv.close_reason not in CLEAN_CLOSES):
            _refuse("마지막 리뷰(차례 %d)가 「%s」 다 — 고른 제안 · 되올린 지적은 지적 목록을 얻은 리뷰에 적는다"
                    % (rv.order, rv.close_reason or rv.result.kind or rv.stage))
        if item["from_order"] > rv.order:
            _refuse("차례 %d 의 리뷰가 없다" % item["from_order"])
        self.reopen()
        origin = "" if item["from_order"] == rv.order else str(item["from_order"])
        rv.blocking.append(F.Finding(kind=item["pick_kind"], text=item["text"], from_review=origin))
        if counted_rechecks(self.reviews) >= cap(self.reviews):
            todo = [f for f in rv.blocking if _open(f.handling)]
            if all(f.kind in PICK_KINDS for f in todo):
                text = ("세는 재리뷰가 상한(%d)에 닿았는데 고른 제안 · 되올린 지적 %d개를 돌려보내야 한다 — "
                        "한 번 더 돌려보낼지, 남은 지적을 적고 머지 준비로 갈지" % (cap(self.reviews), len(todo)))
            else:
                text = _two_max_text(cap(self.reviews), todo)
            _add_ask(rv, ASK_TWO_MAX, ASK_TWO_MAX_ID, text)
            for a in rv.asks:  # 이미 떠 있던 질문이면 글을 지금의 막는 지적에 맞춘다
                if a.kind == ASK_TWO_MAX:
                    a.text = text

    def worker_ask(self, item: dict) -> None:
        rv = self.review
        self.need_stage("담당자가 옮긴 질문", "보냄")
        if any(a.id == item["question"] for a in rv.asks):
            _refuse("질문 %s 가 이미 물을 것에 있다" % item["question"])
        rv.asks.append(F.Ask(kind=ASK_WORKER, id=item["question"], text=item["text"]))

    def revert(self) -> None:
        """기준 커밋에 없는 고친 커밋을 되돌리고, 그것으로 줄이 쓸 처리 없이 끝난 두 번째가 됐으면 그 출구로.

        에픽을 멈춘 답이 살아 있으면 출구의 질문을 만들지 않는다 — 멈춘 동안 `next` 는 멈추게 한 질문만 말해, 새 질문이 그 답을
        막는다. 되돌린 지적이 열린 채 남으므로 다시 이은 뒤의 부름이 만든다."""
        rv = self.review
        self.notices += revert_unreachable(rv, self.gs)
        if _stopping_answer(rv):
            return
        if any(f.reverted and _open(f.handling) for f in rv.blocking):
            _after_empty(rv)

    def bare(self) -> None:
        """적을 값 없이 — git 과 닫는 조건에 대어 다시 가린다. git 이 사유를 바꾸지 못하는 닫힘(에픽을 멈춤 ·
        다시 보냄 · 리뷰 없이 감)은 닫힌 채로 두고, 범위에 없는 고친 커밋만 되돌린다."""
        rv = self.review
        self.need_stage("다시 가리기", "돌아옴", "닫힘")
        if rv.stage == "닫힘" and rv.close_reason not in CLEAN_CLOSES:
            self.revert()     # 되돌리지 않으면 멈춘 에픽을 이어 가는 답이 계속 거절된다
            return
        if rv.stage == "닫힘":
            _reopen(rv)
        self.settle()

    def settle(self) -> None:
        self.revert()
        close_if_ready(self.review, self.reviews, self.gs)
        self.notices += recheck_cause(self.review, self.gs)

    def run(self, items: List[dict]) -> None:
        if not items:
            self.bare()
            return
        handlings = [x for x in items if x["kind"] == "handling"]
        moves = [x for x in items if x["kind"] == "return_moved"]
        if handlings and not moves:
            raise Usage("handling 항목은 return_moved 항목과 함께 싣는다")
        if len(moves) > 1:
            raise Usage("return_moved 항목은 하나만 싣는다")
        for item in items:
            kind = item["kind"]
            if kind == "handling":
                continue
            if kind == "return_moved":
                self.moved(item, handlings)
            elif kind == "return":
                self.handle_return(item)
            elif kind == "stop_rule":
                self.review.stop_rule = item["text"]
            else:
                getattr(self, kind)(item)
        refuse_elsewhere(self.review, (), self.gs)
        if self.evaluate and self.review.stage == "돌아옴":
            self.settle()


# ---------------------------------------------------------------- 관문 · 다음

REASON_NAMES = {1: "리뷰가 도는 중", 2: "에픽을 멈춤", 3: "지적 목록을 얻지 못함", 4: "물을 것이 남음",
                7: "열린 막는 지적", 8: "첫 리뷰 없음"}
RUNNING = ("열림", "보내는 중", "보냄")
STOPPED = "에픽을 멈춤"
GATE_OPEN = "관문 · 열림"
GATE_OPEN_NO_QG = "관문 · 열림 — qg 리뷰 없음(quality-gates 가 설치돼 있지 않다)"
GATE_CLOSED = "관문 · 닫힘"
NO_QG_IGNORED = "알림 · qg 없음 인자를 쓰지 않았다 — 이 PR 에 상태 파일이 있다"
UNREADABLE = "읽지 못함"
MISMATCH = "칸끼리 맞지 않음"
# 보관 폴더에서 리더가 보내기 전에 만드는 파일 — 이 밖의 것은 담당자가 옮긴 파일이다(설계 §4 · D75).
PRE_SEND_FILES = (F.STATE_NAME,)
HANDLING_HEAD = "## 지적마다의 처리"
HANDLING_READ_LIMIT = 1 << 20
RAW_HEAD_LINES = 16
# 물을 것의 차례 — 지적 목록을 얻지 못함 → 담당자가 옮긴 질문 → 「두 번까지」 → 고치지 않은 막는 지적.
# 「급한 배포」 는 답만 적히고 물을 것에 오르지 않아 여기 없다.
ASK_ORDER = (ASK_FAILED, ASK_WORKER, ASK_TWO_MAX, ASK_UNFIXED)


def _latest_failed_answer(review: F.Review) -> bool:
    return any(a.kind == ASK_FAILED for a in latest_answers(review).values())


def _finding_open(scope: List[F.Review], i: int, f: F.Finding) -> bool:
    """설계 §3 까닭 7 — 막는 지적이 닫히는 길은 셋(뒤 리뷰가 얻은 고친 커밋 · 사용자가 남김 · 리뷰 없이 가기로 함)."""
    if f.handling in (F.USER_LEFT, F.NO_REVIEW):
        return False
    if f.handling.startswith(F.FIXED + " "):
        return not any(is_obtained(later) for later in scope[i + 1:])
    return True


def reasons(reviews: List[F.Review], git_state: GitState, no_qg: bool) -> List[int]:
    """관문을 닫는 까닭(설계 §3 — 1 · 2 · 3 · 4 · 7 · 8) — 걸린 번호들. 빈 목록이면 관문이 열린다.

    세는 범위는 그 대상의 리뷰 전부다. `git_state` 는 「다음」 과 같은 꼴로 받는다 — 기준 커밋을 품었는지는 뒤 리뷰가
    지적 목록을 얻었는지로 가린다(§3 까닭 7).
    """
    del git_state
    if not reviews:
        return [] if no_qg else [8]
    scope = list(reviews)
    out = []
    if scope:
        last = scope[-1]
        closed = last.stage == "닫힘"
        if last.stage in RUNNING:
            out.append(1)
        if closed and last.close_reason == STOPPED:
            out.append(2)
        failed = last.stage == "돌아옴" and last.result.kind == A.NOT_OBTAINED and not _latest_failed_answer(last)
        if failed or (closed and last.close_reason == "다시 보냄"):
            out.append(3)
        if last.stage not in RUNNING and any(a.kind != ASK_FAILED for a in last.asks):
            out.append(4)
        # 「재리뷰로 이어짐」 으로 닫힌 마지막 리뷰는 올라온 커밋이 재리뷰를 받기 전이다(§1 · §4 「표가 덮는 것」).
        rereview = closed and last.close_reason == "재리뷰로 이어짐"
        if rereview or any(_finding_open(scope, i, f) for i, rv in enumerate(scope) for f in rv.blocking):
            out.append(7)
    if not any(rv.site == "premerge" for rv in scope):
        out.append(8)
    return out


def _worker_name(review: F.Review) -> str:
    m = F.WORKER_RE.fullmatch(review.worker)
    return m.group(1) if m else ""


def _moved_files(folder: Optional[Path]) -> List[str]:
    """보관 폴더에서 리더가 보내기 전에 만든 파일 밖의 보통 파일 이름 — 담당자가 옮긴 파일(폴더 · 링크 · `.` 으로 시작하는 이름은 세지 않는다)."""
    if folder is None or not folder.is_dir():
        return []
    return sorted(p.name for p in folder.iterdir()
                  if p.name not in PRE_SEND_FILES and not p.name.startswith(".") and p.is_file()
                  and not p.is_symlink())


def has_handling(path: str) -> bool:
    """처리 파일이 「있다」 — 그 경로의 파일에 `## 지적마다의 처리` 머리 줄이 있다(설계 §1 · D74)."""
    p = Path(path)
    try:
        if not p.is_file():
            return False
        with open(str(p), "r", encoding="utf-8", errors="replace") as fh:
            text = fh.read(HANDLING_READ_LIMIT)
    except OSError:
        return False
    return any(line.rstrip() == HANDLING_HEAD for line in text.split("\n"))


def _pending_return(review: F.Review) -> Optional[F.ReturnLine]:
    pending = [x for x in review.returns if x.moved == NOT_YET]
    return pending[-1] if pending else None


def _first_ask(review: F.Review) -> Optional[F.Ask]:
    ranked = sorted(review.asks, key=lambda a: ASK_ORDER.index(a.kind) if a.kind in ASK_ORDER else len(ASK_ORDER))
    return ranked[0] if ranked else None


def _ident(value: str) -> str:
    return value if value else "(정체 없음)"


class View:
    """「다음」 한 번이 보는 것 — 상태 파일들 · git · 살아 있는 담당자 이름 · 「qg 없음」 · 마지막 리뷰의 보관 폴더."""

    def __init__(self, reviews: List[F.Review], gs: GitState, alive=(), no_qg: bool = False,
                 folder: Optional[Path] = None):
        self.reviews, self.gs, self.alive, self.no_qg, self.folder = reviews, gs, tuple(alive), no_qg, folder
        self.last = reviews[-1] if reviews else None

    def stage(self, *stages: str) -> bool:
        return self.last is not None and self.last.stage in stages

    def closed(self, *close_reasons: str) -> bool:
        return self.stage("닫힘") and self.last.close_reason in close_reasons

    def opens(self, site: str) -> bool:
        return open_accepts(self.reviews, self.gs, site)[0]

    @functools.cached_property
    def reasons(self) -> List[int]:
        return reasons(self.reviews, self.gs, self.no_qg)

    @functools.cached_property
    def moved(self) -> List[str]:
        return _moved_files(self.folder)

    def under_cap(self) -> bool:
        return counted_rechecks(self.reviews) < cap(self.reviews)


class Todo:
    """줄 하나가 내는 할 일 — 꼴 낱말 · 글 · 리더가 가리는 글 · 물을 것 · 알림."""

    def __init__(self, kind: str, text: str, choose: str = "", ask: Optional[Tuple[str, str]] = None,
                 notices: Optional[List[str]] = None):
        self.kind, self.text, self.choose, self.ask = kind, text, choose, ask
        self.notices = list(notices or [])


class Row:
    """설계 §4 표의 줄 하나. `kind` 는 꼴 낱말(보관 폴더에 따라 갈리는 줄은 그 tuple)."""

    def __init__(self, id, reason, kind, conductor_choices, match, emit):
        self.id, self.reason, self.kind = id, reason, kind
        self.conductor_choices = tuple(conductor_choices)
        self.match, self.emit = match, emit

    def opens_review(self) -> bool:
        return "열기" in (self.kind if isinstance(self.kind, tuple) else (self.kind,))


def _e_r0(v: View) -> Todo:
    return Todo("머지 준비", "관문은 「열림 — qg 리뷰 없음(quality-gates 가 설치돼 있지 않다)」 — 머지 준비로 간다")


def _e_open_first(v: View) -> Todo:
    return Todo("열기", "첫 리뷰(open --site premerge — PR 전체)를 연다")


def _e_r1a(v: View) -> Todo:
    return Todo("보냄", "같은 상태 파일 · 같은 범위로 보낸다 — 보내기 직전 send --phase start, 보낸 뒤 "
                       "send --phase done --worker <이름>. 새로 열지 않는다")


def _e_r1b(v: View) -> Todo:
    rv = v.last
    choose = ("하니스 목록에서 그 리뷰의 설명(qg %s %d)과 맞는 살아 있는 담당자를 찾으면 다시 띄우지 않고 "
              "send --phase done --worker <그 이름> 으로 적는다" % (rv.site_tag, rv.order))
    if v.moved:
        return Todo("돌아옴", "보관 폴더에 담당자가 옮긴 파일이 있다(%s) — back 으로 보관 폴더의 파일로 결과를 가린다"
                    % ", ".join(v.moved), choose)
    return Todo("보냄", "보관 폴더에 담당자가 옮긴 파일이 없다 — 담당자를 다시 띄운 뒤 "
                       "send --phase done --worker <이름> 으로 적는다(같은 상태 파일 · 같은 범위)", choose)


def _e_r1c(v: View) -> Todo:
    ask = [a for a in v.last.asks if a.kind == ASK_WORKER][0]
    return Todo("사용자 차례", "담당자가 옮긴 질문을 띄워 답을 record 로 적는다",
                "답을 적은 뒤 같은 담당자를 이어 부르거나, 이어 부를 수 없으면(담당자의 자리가 지워졌다) back 을 부른다",
                (ASK_WORKER, _ident(ask.id)))


def _e_r1d(v: View) -> Todo:
    return Todo("기다린다", "qg 담당자 %s 가 살아 있다 — 끝나 살아 있는 이름에서 빠지면 back 으로 결과를 가린다"
                % _worker_name(v.last))


def _not_alive(role: str, name: str) -> str:
    """받은 살아 있는 이름에 그 담당자가 없을 때의 앞 글 — 끝났는지는 스크립트가 알지 못한다."""
    return ("받은 살아 있는 이름(--alive)에 %s %s 가 없다 — 아직 끝나지 않았으면 --alive 로 그 이름을 주어 next 를 다시 부르고, "
            "끝났으면 " % (role, name))


def _e_r1e(v: View) -> Todo:
    return Todo("돌아옴", _not_alive("qg 담당자", _worker_name(v.last)) + "back 으로 보관 폴더의 파일로 결과를 가린다")


def _stopping_answer(review: F.Review) -> Optional[F.Answer]:
    stops = [a for a in latest_answers(review).values() if a.answer == STOP_EPIC]
    return stops[-1] if stops else None


def _e_r2(v: View) -> Todo:
    stop = _stopping_answer(v.last)
    which = "(%s · %s)" % (stop.kind, _ident(stop.id)) if stop else ""
    return Todo("사용자 차례", "이 에픽은 멈춰 있다 — 사용자가 이어 가자고 하면 멈추게 한 질문%s 을 다시 띄우고 "
                           "다른 답을 record 로 적는다" % which)


def _e_r3a(v: View) -> Todo:
    asked = [a for a in v.last.asks if a.kind == ASK_FAILED]
    ident = asked[0].id if asked else ASK_FAILED_ID
    return Todo("사용자 차례", "지적 목록을 얻지 못했다(%s) — 질문 하나로 묻고(%s) 답을 record 로 적는다"
                % (v.last.result.reason, " · ".join(CHOICES[ASK_FAILED])), ask=(ASK_FAILED, _ident(ident)))


def _e_r3b(v: View) -> Todo:
    return Todo("열기", "같은 자리(open --site %s) · 같은 범위의 새 리뷰를 연다 — 「두 번까지」 에 세지 않는다"
                % v.last.site)


URGENT_RECORD = ("종류 「%s」 · 정체 %s 로 record 에 적고, original 에 긴급 배포를 요청한 말을 글자 그대로 싣는다"
                 % (ASK_URGENT, ASK_URGENT_ID))


def _e_r4(v: View) -> Todo:
    ask = _first_ask(v.last)
    choose = ""
    if ask.kind == ASK_TWO_MAX and not urgent_refusal(v.last):
        choose = ("사용자가 이 변경의 긴급 배포를 요청했으면 이 질문의 답을 %s — 「%s」 는 「%s」 로 적는다"
                  % (URGENT_RECORD, ONE_MORE, FIX_FIRST))
    return Todo("사용자 차례", "물을 것 %d개 — 먼저 「%s」 질문을 띄워 답을 record 로 적는다" % (len(v.last.asks), ask.kind),
                choose, (ask.kind, _ident(ask.id)))


def _e_r7a(v: View) -> Todo:
    return Todo("기다린다", "구현 담당자 %s 가 살아 있다 — 다시 돌려보내지 않는다. 끝나 살아 있는 이름에서 빠지면 처리 파일을 본다"
                % _pending_return(v.last).worker)


def _e_r7b(v: View) -> Todo:
    line = _pending_return(v.last)
    return Todo("답 적기", _not_alive("구현 담당자", line.worker)
                + "처리 파일 %s 을 읽어 record 로 옮긴다(return_moved 「%s」 와 지적마다 handling)" % (line.path, MOVED))


def _e_r7c(v: View) -> Todo:
    line, second = _pending_return(v.last), empty_returns(v.last) >= 1
    tail = ("그러면 쓸 처리 없이 끝난 두 번째다 — 다시 보내지 않는다(record 가 고치지 않은 막는 지적의 질문을 적는다)" if second
            else "그러면 쓸 처리 없이 끝난 첫 번째다 — 적은 뒤 다시 돌려보내고 record 로 return 을 새로 적는다")
    return Todo("답 적기", "처리 머리가 있는 처리 파일 %s 이 없다. " % line.path + _not_alive("구현 담당자", line.worker)
                + "record 로 그 줄에 「%s」 를 적는다. %s" % (NO_FILE, tail),
                "하위 agent 길이고 그 마지막 메시지가 낸 지적마다의 처리가 대화에 남아 있으면 그 대신 그 처리를 "
                "record(return_moved 「%s」 와 지적마다 handling)로 옮긴다" % MOVED)


def _e_r7d(v: View) -> Todo:
    rv = v.last
    count = sum(1 for f in rv.blocking if _open(f.handling))
    notices = [OUT_OF_RANGE_NOTICE % f.reverted for f in rv.blocking if f.reverted and _open(f.handling)]
    choose = ""
    if not urgent_refusal(rv) and not any(a.kind == ASK_URGENT for a in rv.answers):
        choose = ("사용자가 이 변경의 긴급 배포를 요청했으면 돌려보내기 전에 먼저 묻는다(%s) — 답을 %s"
                  % (" · ".join(CHOICES[ASK_URGENT]), URGENT_RECORD))
    return Todo("돌려보낸다", "막는 지적 %d개를 구현 길로 돌려보낸다(목록은 스크립트가 짓는다) — 보낸 즉시 record 로 "
                           "return(담당자 이름 · 처리 파일)을 적는다" % count, choose, notices=notices)


def _e_r7e(v: View) -> Todo:
    return Todo("열기", "좁은 재리뷰(open --site recheck)를 연다", notices=recheck_cause(v.last, v.gs))


def _e_r7f(v: View) -> Todo:
    return Todo("답 적기", "리뷰가 본 끝 %s 와 --repo 의 HEAD %s 사이에 기준 커밋이 없다 — 열지 않는다. 먼저 --repo 가 리뷰받는 브랜치를 "
                         "체크아웃한 자리인지 보고, 틀렸으면 자리를 고쳐 next 를 다시 부른다. 자리가 맞으면 적을 값 없이 record 를 불러 "
                         "그 리뷰를 다시 가린다 — 범위에 없는 고친 커밋은 「처리 없음」 으로 되돌려 적힌다"
                % (v.gs.start[:12], v.gs.head[:12]))


def _e_r8b(v: View) -> Todo:
    return Todo("열기", "머지 앞 첫 리뷰(open --site premerge — PR 전체)를 연다 — 이름으로 청한 리뷰는 첫 리뷰를 대신하지 않는다")


def _e_r9(v: View) -> Todo:
    return Todo("머지 준비", "관문이 열렸다 — 머지 준비로 간다")


def _m_r7(v: View, alive: Optional[bool] = None, header: Optional[bool] = None) -> bool:
    pending = _pending_return(v.last) if v.stage("돌아옴") else None
    if pending is None:
        return False
    if alive is not None:
        return (pending.worker in v.alive) == alive
    return pending.worker not in v.alive and has_handling(pending.path) == header


# 설계 §4 표 — 위에서부터 보고 처음 맞는 줄을 쓴다. 「열기」 를 내는 줄은 「열기」 와 같은 기준(open_accepts)을 본다.
NEXT_ROWS = [
    Row("R0", None, "머지 준비", (), lambda v: v.last is None and v.no_qg, _e_r0),
    Row("R8a", 8, "열기", (), lambda v: v.last is None and v.opens("premerge"), _e_open_first),
    Row("R1a", 1, "보냄", (), lambda v: v.stage("열림"), _e_r1a),
    Row("R1b", 1, ("돌아옴", "보냄"), ("send --phase done --worker <이름>",),
        lambda v: v.stage("보내는 중") and not v.last.worker, _e_r1b),
    Row("R1c", 1, "사용자 차례", ("back",),
        lambda v: v.stage("보냄") and any(a.kind == ASK_WORKER for a in v.last.asks), _e_r1c),
    Row("R1d", 1, "기다린다", (), lambda v: v.stage("보냄") and _worker_name(v.last) in v.alive, _e_r1d),
    Row("R1e", 1, "돌아옴", (), lambda v: v.stage("보냄"), _e_r1e),
    Row("R2", 2, "사용자 차례", (), lambda v: v.closed(STOPPED), _e_r2),
    Row("R3a", 3, "사용자 차례", (),
        lambda v: v.stage("돌아옴") and v.last.result.kind == A.NOT_OBTAINED and not _latest_failed_answer(v.last),
        _e_r3a),
    Row("R3b", 3, "열기", (), lambda v: v.closed("다시 보냄") and v.opens(v.last.site), _e_r3b),
    Row("R4", 4, "사용자 차례", ("record --input <answer 급한 배포>",),
        lambda v: v.stage("돌아옴") and bool(v.last.asks), _e_r4),
    Row("R7a", 7, "기다린다", (), lambda v: _m_r7(v, alive=True), _e_r7a),
    Row("R7b", 7, "답 적기", (), lambda v: _m_r7(v, header=True), _e_r7b),
    Row("R7c", 7, "답 적기", ("record --input <return_moved 옮김 · handling>",),
        lambda v: _m_r7(v, header=False), _e_r7c),
    Row("R7d", 7, "돌려보낸다", ("record --input <answer 급한 배포>",),
        lambda v: (v.stage("돌아옴") and is_obtained(v.last) and any(_open(f.handling) for f in v.last.blocking)
                   and v.under_cap()), _e_r7d),
    Row("R7e", 7, "열기", (), lambda v: v.closed("재리뷰로 이어짐") and v.opens("recheck"), _e_r7e),
    Row("R7f", 7, "답 적기", (), lambda v: v.closed("재리뷰로 이어짐") and not v.gs.base_commits, _e_r7f),
    Row("R8b", 8, "열기", (), lambda v: v.closed(*FIRST_AFTER) and v.opens("premerge"), _e_r8b),
    Row("R9", None, "머지 준비", (), lambda v: v.last is not None and not v.reasons, _e_r9),
    Row("RX", None, "상태 보이기", (), lambda v: True, None),
]
LAST_ROW = NEXT_ROWS[-1]


def first_row(v: View) -> Row:
    """표를 위에서부터 보고 처음 맞는 줄 — 칸끼리 맞지 않는 상태는 끝 줄."""
    if inconsistency(v.reviews):
        return LAST_ROW
    for row in NEXT_ROWS[:-1]:
        if row.match(v):
            return row
    return LAST_ROW


def _reason_line(reason: Optional[int]) -> str:
    return "까닭 · " + ("없음" if reason is None else str(reason))


def _todo_lines(row: Row, todo: Todo, notices: List[str]) -> List[str]:
    lines = ["할 일 · %s · %s" % (todo.kind, todo.text), "줄 · " + row.id, _reason_line(row.reason)]
    if todo.choose:
        lines.append("리더가 가린다 · " + todo.choose)
    lines += todo.notices + notices
    if todo.ask:
        lines.append("물을 것 · %s · %s" % todo.ask)
    return lines


def _review_values(reviews: List[F.Review]) -> List[str]:
    """상태 파일의 지금 값을 줄로 — 끝 줄(상태 보이기)이 사용자에게 보인다."""
    out = []
    for rv in reviews:
        head = "값 · 차례 %d" % rv.order
        tail = [rv.close_reason] if rv.close_reason else []
        out.append(" · ".join([head, rv.site, rv.stage] + tail + ["범위 %s..%s" % (rv.range_start[:8], rv.range_end[:8]),
                                                                "지적 목록 %s" % (rv.result.kind or "빔")]))
        for n, f in enumerate(rv.blocking, 1):
            out.append("%s · %s %d · %s" % (head, f.kind, n, f.handling))
        for n, x in enumerate(rv.returns, 1):
            out.append("%s · 돌려보냄 %d · %s · %s" % (head, n, x.worker, x.moved))
        for a in rv.asks:
            out.append("%s · 물을 것 · %s · %s" % (head, a.kind, _ident(a.id)))
        for a in rv.answers:
            out.append("%s · 사용자 답 · %s · %s · %s" % (head, a.kind, _ident(a.id), a.answer))
    return out


def _show_lines(why: str, values: List[str]) -> List[str]:
    return (["할 일 · 상태 보이기 · 아무것도 하지 않고 상태 파일의 지금 값을 사용자에게 보인다",
             "줄 · " + LAST_ROW.id, "까닭 · " + why] + values)


def next_lines(reviews: List[F.Review], gs: GitState, alive: Tuple[str, ...] = (), no_qg: bool = False,
               folder: Optional[Path] = None) -> List[str]:
    """그 상태에서 `next` 가 내는 줄들 — 첫 줄 `할 일 · <꼴> · <글>`, 둘째 줄 `줄 · <id>`, 셋째 줄 `까닭 · <번호|없음>`."""
    v = View(reviews, gs, alive, no_qg, folder)
    notices = [NO_QG_IGNORED] if (reviews and no_qg) else []
    bad = inconsistency(reviews)
    if bad:
        return _show_lines("%s — %s" % (MISMATCH, bad), _review_values(reviews)) + notices
    row = first_row(v)
    if row is LAST_ROW:
        why = " · ".join(str(n) for n in v.reasons) or "없음"
        return _show_lines(why + " — 어느 줄에도 맞지 않는다", _review_values(reviews)) + notices
    return _todo_lines(row, row.emit(v), notices)


def refuses_asked(reviews: List[F.Review], gs: GitState) -> Optional[Row]:
    """이름으로 청한 리뷰를 받지 않는 닫힘 — 그 상태의 줄이 까닭 2 의 「열기」 아닌 줄이면 그 줄(설계 §2 · D77 · D78)."""
    row = first_row(View(reviews, gs))
    return row if row.reason == 2 and not row.opens_review() else None


def raw_values(report_root: Path, target: str) -> List[str]:
    """읽지 못한 상태 파일들의 머리 줄을 원본 그대로 — 대상 줄이 다른 대상으로 읽히는 파일은 뺀다.
    보관 폴더 이름 틀 밖의 폴더에 있는 파일은 대상과 상관없이 싣는다(그 파일이 읽지 못한 까닭이다)."""
    out = []
    for path, archived in F.state_paths(report_root):
        try:
            with open(str(path), "r", encoding="utf-8", errors="replace") as fh:
                lines = fh.read(HANDLING_READ_LIMIT).split("\n")[:RAW_HEAD_LINES]
        except OSError as exc:
            out.append("값 · %s · 읽지 못했다 — %s" % (path, exc.__class__.__name__))
            continue
        named = [x[len("- 대상: "):] for x in lines if x.startswith("- 대상: ")]
        if archived and named and named[0] != target and F.TARGET_RE.fullmatch(named[0]):
            continue
        out += ["값 · %s · %s" % (path, x) for x in lines if x.startswith("- ")]
    return out


def c_record(ctx: Ctx) -> int:
    """「답 적기」 — 마지막 리뷰에 적고, 닫을 수 있으면 닫는다. 입력 없이 부르면 다시 가린다."""
    items = load_items(ctx.a.input)
    reviews, path = ctx.last()
    gs = ctx.git_state(reviews, resolve(ctx.root, "HEAD"))
    before = copy.deepcopy(reviews)
    rec = Recorder(reviews, gs, ctx.a.at)
    rec.run(items)
    bad = inconsistency(reviews)
    if bad:
        raise Stop(RC_FILE, ["까닭 · 쓰지 않았다 — 적은 뒤 상태 파일의 칸끼리 맞지 않는다: " + bad])
    paths = ctx.paths() if rec.prior_changed else {}
    for prior in rec.prior_changed:                      # 앞 리뷰 먼저 — 끊겨도 같은 입력으로 다시 부르면 이어진다
        _write(paths[prior.order], prior)
    if reviews[-1] != before[-1]:
        _write(path, reviews[-1])
    # 이 입력으로 막 돌려보낸 구현 담당자는 살아 있는 이름으로 본다 — 보낸 즉시 적는 줄이다(설계 §4).
    sent = tuple(item["worker"] for item in items if item["kind"] == "return")
    print("\n".join(next_lines(reviews, gs, sent, folder=path.parent)[:1] + rec.notices))
    return RC_OK


def c_unbuilt(ctx: Ctx) -> int:
    print("[spec-distill] %s 명령은 아직 받지 않는다" % ctx.a.cmd, file=sys.stderr)
    return RC_USAGE


def c_next(ctx: Ctx) -> int:
    """「다음」 — 그 대상에서 지금 할 일 하나. 상태 파일을 읽지 못하면 끝 줄(상태 보이기)로 원본의 머리 줄을 보인다."""
    a = ctx.a
    try:
        reviews = F.reviews_for(ctx.report_root, a.target)
    except F.Unreadable as exc:
        lines = _show_lines("%s — %s" % (UNREADABLE, exc.reason), raw_values(ctx.report_root, a.target))
        print("\n".join(lines + ([NO_QG_IGNORED] if a.no_qg else [])))
        return RC_OK
    gs = ctx.git_state(reviews, resolve(ctx.root, "HEAD"))
    folder = ctx.paths()[reviews[-1].order].parent if reviews else None
    print("\n".join(next_lines(reviews, gs, tuple(a.alive), a.no_qg, folder)))
    return RC_OK


def c_gate(ctx: Ctx) -> int:
    """「관문」 — rc 0 열림 · rc 1 닫힘(걸린 까닭마다 한 줄). 읽지 못한 · 칸끼리 맞지 않는 상태 파일은 닫힘."""
    a = ctx.a
    try:
        reviews = F.reviews_for(ctx.report_root, a.target)
    except F.Unreadable as exc:
        notices = [NO_QG_IGNORED] if a.no_qg else []   # 읽지 못한 것도 상태 파일이 있는 것이다
        print("\n".join([GATE_CLOSED, "까닭 · %s — %s" % (UNREADABLE, exc.reason)] + notices))
        return RC_CLOSED
    if not reviews and a.no_qg:
        print(GATE_OPEN_NO_QG)
        return RC_OK
    notices = [NO_QG_IGNORED] if (reviews and a.no_qg) else []
    bad = inconsistency(reviews)
    if bad:
        print("\n".join([GATE_CLOSED, "까닭 · %s — %s" % (MISMATCH, bad)] + notices))
        return RC_CLOSED
    gs = ctx.git_state(reviews, resolve(ctx.root, "HEAD"))
    found = reasons(reviews, gs, a.no_qg)
    if not found:
        print("\n".join([GATE_OPEN] + notices))
        return RC_OK
    print("\n".join([GATE_CLOSED] + ["까닭 · %d %s" % (n, REASON_NAMES[n]) for n in found] + notices))
    return RC_CLOSED


# ---------------------------------------------------------------- 글 짓기

RENDER_KINDS = ("pr-body", "return-list", "team-fence")
NO_REVIEW_LINE = "qg 리뷰 없이 감 — 사용자 결정(%s)"
NO_QUESTION_TEXT = "질문 글이 상태 파일에 없다"
HANDLING_FILE_LINE = "처리 파일: %s"
HANDLING_FILE_RULE = "이 파일의 `%s` 머리 아래에 지적마다의 처리를 쓴다" % HANDLING_HEAD
FENCE_MIN = 3
# 글은 상태 파일의 칸에서만 짓는다 — 경로를 담은 칸(「돌려보냄」 의 처리 파일)은 싣지 않는다.
# 처리 파일 경로는 return-list 의 인자에서만 온다.


def _indented(text: str, depth: int = 1) -> List[str]:
    """여러 줄 글을 들여 써 싣는다 — 원문 줄이 목록 머리(`- 호출 · ` 등)나 맨 앞 펜스로 읽히지 않게."""
    pad = F.INDENT * depth
    return [pad + line for line in text.split("\n")] if text != "" else []


def _one_line(text: str) -> str:
    """질문 글 한 줄 — 첫 글 줄, 줄이 더 있으면 끝에 「 …」."""
    lines = [x for x in text.split("\n") if x.strip()]
    if not lines:
        return ""
    return lines[0] + (" …" if len(lines) > 1 else "")


def _question_line(review: F.Review, a: F.Answer) -> str:
    if a.question.strip():
        return _one_line(a.question)
    if a.kind == ASK_FAILED and review.result.reason:
        return review.result.reason
    return NO_QUESTION_TEXT


def _closing(review: F.Review) -> str:
    if review.stage != "닫힘":
        return "닫히지 않음 — 단계 %s" % review.stage
    return review.close_reason


def _verdict(review: F.Review) -> str:
    r = review.result
    if r.kind == "":
        return "아직 돌아오지 않았다 — 단계 %s" % review.stage
    if r.kind == A.NOT_OBTAINED:
        return "%s — %s" % (ASK_FAILED, r.reason)
    return r.verdict_line or r.kind


def _finding_head(n: int, f: F.Finding) -> str:
    parts = ["- 막는 지적 %d" % n, f.kind, f.handling]
    if f.reverted:
        parts.append("되돌린 커밋 " + f.reverted)
    if f.from_review:
        parts.append("낸 리뷰 " + f.from_review)
    return " · ".join(parts)


def _answer_lines(review: F.Review, a: F.Answer) -> List[str]:
    lines = ["- 질문 · %s · %s" % (a.kind, _question_line(review, a)), "  답 · " + a.answer]
    if a.answer_text != "" and a.kind != ASK_URGENT:     # 긴급 배포를 요청한 말은 상태 파일에만 남긴다
        lines += ["  답 원문"] + _indented(a.answer_text, 2)
    return lines


def pr_body_lines(reviews: List[F.Review]) -> List[str]:
    """PR 본문 `## qg 리뷰` 절의 몸(머리 줄 없이) — 리뷰마다 호출 줄 · 판정 줄 · 막는 지적과 처리 · 멈출 조건 · 사용자 답,
    끝에 남긴 지적."""
    out: List[str] = []
    for rv in reviews:
        if out:
            out.append("")
        out += ["- 호출 · %s · %s..%s" % (rv.site_tag, rv.range_start, rv.range_end), "- 판정 · " + _verdict(rv)]
        if rv.close_reason == "리뷰 없이 감":
            out.append("- " + NO_REVIEW_LINE % rv.result.reason)
        for n, f in enumerate(rv.blocking, 1):
            out += [_finding_head(n, f)] + _indented(f.text)
        if rv.stop_rule != "":
            out += ["- 멈출 조건"] + _indented(rv.stop_rule)
        for a in rv.answers:
            out += _answer_lines(rv, a)
        out.append("- 닫힘 · " + _closing(rv))
    left = ["- 남긴 지적 · 차례 %d 막는 지적 %d" % (rv.order, n)
            for rv in reviews for n, f in enumerate(rv.blocking, 1) if f.handling == F.USER_LEFT]
    return out + ([""] + left if left else [])


def return_list_lines(review: F.Review, handling_file: str) -> List[str]:
    """구현 담당자에게 돌려보낼 지적 목록 — 처리 없음 · 다시 돌려보냄인 막는 지적(고른 제안 · 되올린 지적 포함)의 원문과
    처리 파일의 절대경로. 번호는 상태 파일의 막는 지적 번호(답 적기의 `handling` 항목이 쓰는 번호)다."""
    items = [(n, f) for n, f in enumerate(review.blocking, 1) if _open(f.handling)]
    if not items:
        _refuse("마지막 리뷰(차례 %d)에 돌려보낼 막는 지적(처리 없음 · 다시 돌려보냄)이 없다" % review.order)
    out: List[str] = []
    for n, f in items:
        out += [_finding_head(n, f)] + _indented(f.text)
    return out + ["", HANDLING_FILE_LINE % handling_file, HANDLING_FILE_RULE]


def fenced(lines: List[str]) -> List[str]:
    """바깥 펜스까지 — 길이는 글 안의 가장 긴 백틱 줄 + 1(최소 3). 백틱 펜스는 백틱 줄만 닫는다."""
    longest = 0
    for line in lines:
        bare = line.lstrip(" \t")
        longest = max(longest, len(bare) - len(bare.lstrip("`")))
    fence = "`" * max(FENCE_MIN, longest + 1)
    return [fence] + lines + [fence]


def _inside_archive(ctx: Ctx, path: str) -> bool:
    """처리 파일이 리뷰 보관 폴더(상태 파일이 있는 폴더) 안이면 참 — 그 경로를 검사받는 쪽에 보내지 않는다."""
    target = Path(path).resolve()
    for state in Path(ctx.report_root).glob("*/" + F.STATE_NAME):
        folder = state.parent.resolve()
        if target == folder or folder in target.parents:
            return True
    return False


def c_render(ctx: Ctx) -> int:
    """「글 짓기」 — 표준 출력에 그 글. 상태 파일에 경로를 담은 칸을 싣지 않는다."""
    a = ctx.a
    if a.kind == "return-list":
        if _inside_archive(ctx, a.handling_file):
            raise Usage("처리 파일이 리뷰 보관 폴더 안이다 — 그 에픽의 보고 폴더 안 경로를 준다: %s" % a.handling_file)
        reviews, _path = ctx.last()
    else:
        reviews = ctx.reviews()
        if not reviews:
            raise Stop(RC_REFUSED, ["까닭 · 대상 %s 의 상태 파일이 없다" % a.target])
    if reviews and a.no_qg:
        print(NO_QG_IGNORED, file=sys.stderr)      # 표시 글에 섞지 않는다
    if a.kind == "return-list":
        lines = return_list_lines(reviews[-1], a.handling_file)
    else:
        lines = pr_body_lines(reviews)
        if a.kind == "team-fence":
            lines = fenced(lines)
    print("\n".join(lines))
    return RC_OK


HANDLERS = {"open": c_open, "send": c_send, "back": c_back, "record": c_record, "next": c_next, "gate": c_gate,
            "render": c_render}


# ---------------------------------------------------------------- 명령줄

def _parser() -> argparse.ArgumentParser:
    common = argparse.ArgumentParser(add_help=False)
    common.add_argument("--roadmap", required=True)
    common.add_argument("--target", required=True)
    common.add_argument("--repo", default=".")
    common.add_argument("--at")
    excl = argparse.ArgumentParser(add_help=False)
    group = excl.add_mutually_exclusive_group(required=True)
    group.add_argument("--spec")
    group.add_argument("--job-dir", dest="job_dir")
    ap = argparse.ArgumentParser(prog="qg_review_state.py", description="머지 앞 qg 리뷰 상태")
    sub = ap.add_subparsers(dest="cmd", required=True)
    parents = {name: [common, excl] if name in EXCLUDING else [common] for name in COMMANDS}
    p = sub.add_parser("open", parents=parents["open"])
    p.add_argument("--site", required=True, choices=F.SITES)
    p.add_argument("--base", required=True)
    p.add_argument("--head", required=True)
    p.add_argument("--epic", required=True)
    p.add_argument("--session", required=True)
    p.add_argument("--legacy-trace", dest="legacy_trace", action="append", choices=LEGACY_TRACES)
    p = sub.add_parser("send", parents=parents["send"])
    p.add_argument("--phase", required=True, choices=("start", "done"))
    p.add_argument("--worker")
    p = sub.add_parser("back", parents=parents["back"])
    p.add_argument("--reported", action="store_true")
    p = sub.add_parser("record", parents=parents["record"])
    p.add_argument("--input")
    p = sub.add_parser("next", parents=parents["next"])
    p.add_argument("--alive", action="append", default=[])
    p.add_argument("--no-qg", dest="no_qg", action="store_true")
    p = sub.add_parser("gate", parents=parents["gate"])
    p.add_argument("--no-qg", dest="no_qg", action="store_true")
    p = sub.add_parser("render", parents=parents["render"])
    p.add_argument("--kind", required=True, choices=RENDER_KINDS)
    p.add_argument("--no-qg", dest="no_qg", action="store_true")
    p.add_argument("--handling-file", dest="handling_file")
    return ap


def _usage(a) -> Optional[str]:
    """argparse 밖의 사용법 검사 — 틀리면 사유 글."""
    if not F.TARGET_RE.fullmatch(a.target):
        return "대상은 pr<번호> 또는 <과제>-plan<n> 이다: %r" % a.target
    if a.at is None:
        a.at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    elif not F.TIME_RE.fullmatch(a.at):
        return "--at 은 YYYY-MM-DD HH:MM 이다: %r" % a.at
    if a.cmd in EXCLUDING:
        given = a.spec if a.spec is not None else a.job_dir
        rel = PurePosixPath(given)
        if not given or rel.is_absolute() or ".." in rel.parts or given.startswith("-"):
            return "뺄 파일은 레포 상대경로다: %r" % given
        team = not OLD_TARGET_RE.fullmatch(a.target)
        if team != (a.job_dir is not None):
            return "옛 형식 대상(pr<번호>)은 --spec, team 형식 대상(<과제>-plan<n>)은 --job-dir 을 받는다"
    if a.cmd == "send":
        if a.phase == "done" and not a.worker:
            return "send --phase done 은 --worker <담당자 이름> 을 받는다"
        if a.phase == "start" and a.worker is not None:
            return "send --phase start 는 --worker 를 받지 않는다"
        if a.worker is not None and (" · " in a.worker or a.worker != a.worker.strip()
                                     or any(ch in a.worker for ch in "\n\r")):
            return "담당자 이름에 ` · ` · 줄바꿈 · 앞뒤 빈칸을 쓰지 않는다: %r" % a.worker
    if a.cmd == "render":
        if a.kind != "return-list":
            if a.handling_file is not None:
                return "--handling-file 은 --kind return-list 만 받는다"
        elif not a.handling_file:
            return "render --kind return-list 는 --handling-file <처리 파일의 절대경로> 를 받는다"
        elif not Path(a.handling_file).is_absolute() or any(ch in a.handling_file for ch in "\n\r"):
            return "처리 파일은 한 줄 절대경로다: %r" % a.handling_file
    if a.cmd == "open":
        if not a.epic or not set(a.epic) <= L.NAME_CHARS or a.epic in (".", ".."):
            return "에픽은 영숫자 · . · _ · - 만 쓴다: %r" % a.epic
        if a.base.startswith("-") or a.head.startswith("-"):
            return "--base · --head 는 ref 다"
    return None


def main(argv=None) -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    a = _parser().parse_args(argv)
    why = _usage(a)
    if why:
        print("[spec-distill] " + why, file=sys.stderr)
        return RC_USAGE
    try:
        ctx = Ctx(a)
        return HANDLERS.get(a.cmd, c_unbuilt)(ctx)
    except Stop as stop:
        print("\n".join(stop.lines))
        return stop.rc
    except Usage as exc:
        print("[spec-distill] %s" % exc, file=sys.stderr)
        return RC_USAGE
    except GitError as exc:
        print("까닭 · git 이 답하지 못했다 — %s" % exc)
        return RC_FILE


if __name__ == "__main__":
    sys.exit(main())
