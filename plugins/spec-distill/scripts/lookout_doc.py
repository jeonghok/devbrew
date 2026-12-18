#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""lookout_doc.py — Lookout 수집기의 문서 본문 몫. 읽기만 한다.

- `read_doc(folder, branch, rel, commit, deadline)` — 그 브랜치의 문서 하나를 경로 울타리 안에서 읽는다.
  `{"ok": True, "text": 본문, "source": {"kind": "worktree", "path": 읽은 파일의 실제 경로}}` ·
  `{"ok": True, "text": 본문, "source": {"kind": "commit", "commit": 커밋}}` · `{"ok": False, "reason": 사유}`.

규칙(차례대로):
1. `rel` 이 비었거나, 절대경로이거나, 조각 가운데 `..` 가 있거나, NUL · 줄바꿈이 들어 있으면 거절한다.
2. 그 브랜치를 체크아웃한 worktree 가 있으면 그 맨 위 폴더 아래 `rel` 을 읽는다 — 실제 경로가 맨 위 폴더의 실제 경로
   안이고 일반 파일일 때만. 폴더가 지워졌는데 git 목록에만 남은 worktree 는 없는 것이다.
3. 없으면 `commit`(16진수 40자 · 64자, 그 레포의 커밋)에서 읽는다 — 그 경로의 항목이 일반 파일(100644 · 100755)일 때만.
4. 본문이 UTF-8 이 아니면 거절한다.

git 은 `control_plane.run_bounded` 로 남은 시간 안에서 부른다 — 시간을 넘기면 `control_plane.TimedOut` 이 올라간다.
환경은 `control_plane.git_env` 다 — partial clone 에서 빠진 blob 은 원격에서 받아 오지 않고 「읽지 못했다」 가 된다.
"""
from __future__ import annotations

import os
import posixpath
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import control_plane as cp  # noqa: E402

COMMIT_RE = re.compile(r"[0-9a-fA-F]{40}|[0-9a-fA-F]{64}")
FILE_MODES = ("100644", "100755")
BAD_CHARS = ("\x00", "\n", "\r")


def _no(reason: str) -> dict:
    return {"ok": False, "reason": reason}


def _git(folder: str, deadline, *args, **env):
    return cp.run_bounded(["git", *args], folder, cp.git_env(**env), deadline, "git " + args[0])


def _rel_problem(rel):
    """규칙 1 — 거절 사유, 받아들이면 None."""
    if not isinstance(rel, str) or rel == "":
        return "문서 경로가 비었다"
    if any(ch in rel for ch in BAD_CHARS):
        return "문서 경로에 NUL 이나 줄바꿈이 들어 있다"
    if rel.startswith("/") or os.path.isabs(rel):
        return "문서 경로가 절대경로다: %s" % rel
    if ".." in rel.replace(os.sep, "/").split("/"):
        return "문서 경로에 상위 폴더(..) 조각이 있다: %s" % rel
    return None


def _worktree_top(folder: str, branch: str, deadline):
    """(그 브랜치를 체크아웃한 worktree 의 맨 위 폴더 | None, 사유 | None) — 폴더가 실제로 있는 것만."""
    rc, out = _git(folder, deadline, "worktree", "list", "--porcelain", "-z")
    if rc != 0:
        return None, "worktree 목록을 읽지 못했다(git worktree list 가 %d 로 끝났다)" % rc
    want = "branch refs/heads/" + branch
    top = None
    for field in out.decode("utf-8", "surrogateescape").split("\0"):
        if field.startswith("worktree "):
            top = field[len("worktree "):]
        elif field == want and top is not None and os.path.isdir(top):
            return top, None
    return None, None


def _decoded(data: bytes, where: str):
    try:
        return data.decode("utf-8"), None
    except UnicodeDecodeError:
        return None, "문서 본문이 UTF-8 이 아니다: %s" % where


def _from_worktree(top: str, rel: str) -> dict:
    top_real = os.path.realpath(top)
    target = os.path.realpath(os.path.join(top_real, rel))
    if os.path.commonpath([top_real, target]) != top_real:
        return _no("문서 경로가 worktree 밖으로 풀린다: %s → %s" % (rel, target))
    if not os.path.isfile(target):
        return _no("worktree 에 그 경로의 일반 파일이 없다: %s" % target)
    try:
        with open(target, "rb") as fh:
            data = fh.read()
    except OSError as exc:
        return _no("worktree 의 문서를 읽지 못했다: %s (%s)" % (target, exc.strerror or exc))
    text, problem = _decoded(data, target)
    if problem:
        return _no(problem)
    return {"ok": True, "text": text, "source": {"kind": "worktree", "path": target}}


def _from_commit(folder: str, rel: str, commit, deadline) -> dict:
    if commit is None:
        return _no("그 브랜치의 worktree 가 없고 읽을 커밋을 받지 못했다")
    if not isinstance(commit, str) or not COMMIT_RE.fullmatch(commit):
        return _no("커밋이 16진수 40자나 64자가 아니다: %r" % (commit,))
    rc, out = _git(folder, deadline, "cat-file", "-t", commit)
    if rc != 0 or out.strip() != b"commit":
        return _no("그 레포에 커밋 %s 가 없다" % commit)
    path = posixpath.normpath(rel)
    rc, out = _git(folder, deadline, "ls-tree", "-z", "--full-tree", commit, "--", path,
                   GIT_LITERAL_PATHSPECS="1")   # 경로를 패턴이 아닌 글자 그대로
    if rc != 0:
        return _no("커밋 %s 의 항목을 읽지 못했다(git ls-tree 가 %d 로 끝났다)" % (commit, rc))
    entry = None
    for record in out.split(b"\0"):
        head, sep, name = record.partition(b"\t")
        if sep and name.decode("utf-8", "surrogateescape") == path:
            entry = head.decode("ascii", "replace").split(" ")
    if entry is None or len(entry) != 3:
        return _no("커밋 %s 에 그 경로가 없다: %s" % (commit, rel))
    mode, _kind, blob = entry
    if mode not in FILE_MODES:
        return _no("커밋 %s 의 그 경로는 일반 파일이 아니다(mode %s): %s" % (commit, mode, rel))
    rc, data = _git(folder, deadline, "cat-file", "blob", blob)
    if rc != 0:
        return _no("커밋 %s 의 문서를 읽지 못했다(git cat-file 이 %d 로 끝났다)" % (commit, rc))
    text, problem = _decoded(data, "%s:%s" % (commit, rel))
    if problem:
        return _no(problem)
    return {"ok": True, "text": text, "source": {"kind": "commit", "commit": commit}}


def read_doc(folder: str, branch: str, rel: str, commit, deadline) -> dict:
    problem = _rel_problem(rel)
    if problem:
        return _no(problem)
    top, problem = _worktree_top(folder, branch, deadline)
    if problem:
        return _no(problem)
    if top is not None:
        return _from_worktree(top, rel)
    return _from_commit(folder, rel, commit, deadline)
