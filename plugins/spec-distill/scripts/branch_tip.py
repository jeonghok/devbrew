#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""branch_tip.py — 대조 · 리뷰할 브랜치 끝을 고른다. 스위트 대조(`merge_check.py`)와 통합 리뷰 묶음
(`conductor_ledger.py review-pack`)이 같은 커밋을 보게 하는 한 곳이다.

`tip(root, branch)` → (커밋 | None, 알릴 줄 | None):
  - `origin/<b>` 를 주면 그 원격 끝
  - 로컬과 origin 중 하나만 있거나 같으면 그것(알릴 줄 없음)
  - 둘이 다르면 앞선 쪽을 쓰고 알릴 줄(두 끝 8자를 함께)을 낸다 — 갈라졌으면 TipError, 조상 관계를 잴 수 없으면 그 갈래인
    Unmeasured(부르는 쪽은 검사 불가 3 — TipError 를 잡으면 둘 다 잡는다)

`ancestor_answer(rc, err)` — git 의 조상 검사가 낸 답을 읽는다. 다른 스크립트의 조상 검사도 이것으로 읽는다.
`top_refusal(folder, rc, err)` — 작업 트리의 맨 위를 묻는 git 이 실패한 까닭. 레포 밖이면 None 이다.
"""
from __future__ import annotations

import os
import subprocess
from typing import Optional

GIT_ALLOWED = frozenset({"rev-parse", "merge-base"})
_IMPORT_PATH = os.environ.get("PATH", "")   # import 때의 PATH — 그 뒤 PATH 에서 git 이 빠져도 같은 git 을 부른다


def _env():
    """자식 프로세스의 환경 — PATH 는 import 때의 PATH 를 앞에 둔다(빈 칸은 현재 폴더라 넣지 않는다). 오류 글은 영어로 받는다."""
    parts = [p for p in (_IMPORT_PATH, os.environ.get("PATH", "")) if p]
    env = dict(os.environ, LC_ALL="C")
    if parts:
        env["PATH"] = os.pathsep.join(parts)
    return env


class Reason(str):
    """사유 글. `cause` 는 같은 사유에서 「다시 돈다」 를 뺀 글이다 — 다시 돌리면 안 되는 자리는 그것을 쓴다(`cause()`)."""
    def __new__(cls, text: str, cause: str):
        made = super().__new__(cls, text)
        made.cause = cause
        return made


def cause(text: str) -> str:
    """다시 돌리라는 말이 없는 사유 — 따로 든 것이 없으면 글 그대로다."""
    return getattr(text, "cause", text)


class TipError(Exception):
    pass


class Unmeasured(TipError):
    """조상 관계를 재지 못했다(`ancestor_answer` 가 None 이다) — 갈라졌는지 모른다."""


def ancestor_answer(rc: int, err: str) -> Optional[bool]:
    """`git merge-base --is-ancestor` 의 답 — 조상이면(같은 커밋도) True, 아니면 False, 확인하지 못했으면 None.
    옛 git(2.43)은 이력을 읽지 못해도 오류 글만 내고 1 로 끝난다 — 오류 글이 있는 1 도 확인하지 못한 것이다.
    err 는 LC_ALL=C 로 부른 표준 오류여야 한다 — 오류 글의 머리(`error:`)는 언어 설정을 따라 바뀐다."""
    if rc == 1 and any(line.startswith("error:") for line in err.splitlines()):
        return None
    return {0: True, 1: False}.get(rc)


def top_refusal(folder, rc: int, err: str) -> Optional[str]:
    """`folder` 에서 부른 `git rev-parse --show-toplevel` 이 실패한 까닭 — 레포 밖이면 None, 아니면 git 이 낸 첫 줄.
    `.git` 을 읽을 권한이 없어도 git 은 레포를 찾지 못했다고 한다 — 위쪽에 `.git` 이 보이면 레포 밖으로 치지 않는다.
    err 는 LC_ALL=C 로 부른 표준 오류여야 한다."""
    said = next((line.strip() for line in err.splitlines() if line.strip()), "git rc %d, 출력 없음" % rc)
    if "not a git repository (or any " not in err:   # 괄호까지 본다 — 연결이 깨진 워크트리에서는 `not a git repository: <경로>` 다
        return said
    at = os.path.realpath(str(folder))
    while not os.path.lexists(os.path.join(at, ".git")):
        up = os.path.dirname(at)
        if up == at:
            return None
        at = up
    return "%s 이 있는데 git 이 레포로 읽지 못했다 — %s" % (os.path.join(at, ".git"), said)


def _git(root, *args):
    if args[0] not in GIT_ALLOWED:
        raise ValueError("허용하지 않는 git 명령: %s" % args[0])
    p = subprocess.run(["git", *args], cwd=str(root), env=_env(), capture_output=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def resolve(root, ref: str):
    rc, out, _e = _git(root, "rev-parse", "--verify", "--quiet", ref + "^{commit}")
    return out if rc == 0 else None


def _is_ancestor(root, a: str, b: str) -> bool:
    rc, _o, err = _git(root, "merge-base", "--is-ancestor", a, b)
    answer = ancestor_answer(rc, err)
    if answer is not None:
        return answer
    raise Unmeasured("조상 관계를 잴 수 없다(%s · %s): %s" % (a[:8], b[:8], err[-200:]))


def _both(local: str, remote: str) -> str:
    return " (로컬 끝 %s · 원격 끝 %s)" % (local[:8], remote[:8])


def tip(root, branch: str):
    if branch.startswith("origin/"):
        remote = resolve(root, "refs/remotes/" + branch)
        if remote:
            return remote, None
    local = resolve(root, "refs/heads/" + branch)
    remote = resolve(root, "refs/remotes/origin/" + branch)
    if local is None or remote is None or local == remote:
        return local or remote, None
    if _is_ancestor(root, local, remote):
        return remote, ("[spec-distill] 로컬 브랜치 %s 가 origin 보다 뒤라 origin/%s(%s) 를 썼다%s"
                        % (branch, branch, remote[:8], _both(local, remote)))
    if _is_ancestor(root, remote, local):
        return local, ("[spec-distill] origin/%s 가 로컬보다 뒤라(push 하지 않았거나 받아 오지 않은 커밋) 로컬 %s(%s) 를 썼다%s"
                       % (branch, branch, local[:8], _both(local, remote)))
    apart = "로컬 브랜치 %s(%s) 와 origin/%s(%s) 가 갈라졌다" % (branch, local[:8], branch, remote[:8])
    raise TipError(Reason(apart + " — 한쪽으로 맞춘 뒤 다시 돈다", apart))
