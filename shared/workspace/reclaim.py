"""reclaim.py — worktree 를 지워도 되는지 보는 함수들.

등록된 worktree 목록(`worktrees`), 잠금 판정(`agent_lock_owner` · `pid_alive` · `may_unlock`), 지우면 잃는 것
(`dirty_lines` · `unreachable_head_lines`, 중첩 worktree 폴더 줄은 `is_nested_folder_line`). 아무것도 지우지 않는다.
확인하지 못하면 `Fail`(종료 코드 `rc`)을 낸다. spec-distill · quality-gates 가 `scripts/reclaim.py` 심볼릭 링크로 싣는다.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Callable, Optional, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # 링크를 풀지 않는다 — 배포된 자리의 형제를 읽는다
import repo_defaults  # noqa: E402

GIT = shutil.which("git") or "git"   # repo_defaults.git_bin_dir 는 여기서 정하지 않는다 — 부르는 쪽이 정한다


class Fail(Exception):
    def __init__(self, rc: int, msg: str):
        super().__init__(msg)
        self.rc = rc


def git(cwd, *args):
    p = subprocess.run([GIT, *args], cwd=str(cwd), capture_output=True, encoding="utf-8", errors="replace")
    return p.returncode, p.stdout.rstrip("\n"), p.stderr.strip()


def worktrees(root) -> list:
    rc, out, err = git(root, "worktree", "list", "--porcelain")
    if rc:
        raise Fail(3, "worktree 목록을 읽지 못했다: %s" % err)
    items, cur = [], None
    for line in out.splitlines() + [""]:
        if line.startswith("worktree "):
            cur = {"path": str(Path(line[len("worktree "):]).resolve()), "branch": "detached", "head": "", "locked": None}
        elif cur is not None and (line == "locked" or line.startswith("locked ")):
            cur["locked"] = line[len("locked "):]
        elif cur is not None and line.startswith("branch "):
            cur["branch"] = line[len("branch "):].split("refs/heads/", 1)[-1]
        elif cur is not None and line.startswith("HEAD "):
            cur["head"] = line[len("HEAD "):]
        elif not line and cur is not None:
            items.append(cur)
            cur = None
    return items


_AGENT_LOCK = re.compile(r"claude agent \S+ \(pid (\d{1,10}) start .+\)", re.ASCII)


def agent_lock_owner(reason: str) -> Optional[int]:
    """Claude agent 가 건 잠금 사유(`claude agent <이름> (pid <N> start <시각>)`)면 N, 아니면 None. 시각은 쓰지 않는다."""
    m = _AGENT_LOCK.fullmatch(reason)
    return int(m.group(1)) if m else None


def pid_alive(pid: int) -> bool:
    """프로세스가 살아 있나 — 없으면 False, 권한이 없어도 있는 것이니 True, 그 밖의 오류는 예외(호출자가 모름으로 읽는다)."""
    try:
        os.kill(pid, 0)
    except ProcessLookupError:
        return False
    except PermissionError:
        return True
    return True


def may_unlock(reason: Optional[str], alive: Callable[[int], bool], explicit: bool = False,
               own: bool = True) -> Tuple[bool, str]:
    """잠금을 풀어도 되나. Claude agent 잠금이 아니면 어떤 경우에도 풀지 않는다. 주인이 죽었으면 푼다. 살아 있으면
    explicit(리더가 agent 가 돌아온 것을 알고 --unlock 을 준 것)일 때만 푼다. alive 가 예외를 내면 풀지 않는다.
    own 이 False(중첩 worktree 의 잠금 — --unlock 이 닿지 않는다)면 사유에 --unlock 을 권하지 않는다."""
    if reason is None:
        return True, "잠기지 않음"
    pid = agent_lock_owner(reason)
    if pid is None:
        return False, "Claude agent 잠금이 아니다 — 풀지 않는다: %s" % reason
    try:
        up = alive(pid)
    except Exception as exc:
        return False, "pid %d 가 있는지 확인하지 못했다(%s: %s) — 풀지 않는다" % (pid, type(exc).__name__, exc)
    if not up:
        return True, "pid %d 인 프로세스가 없다" % pid
    if explicit:
        return True, "pid %d 인 프로세스가 있으나 --unlock 을 받았다" % pid
    if not own:
        return False, "pid %d 인 프로세스가 있다(잠근 프로세스인지는 확인하지 못했다)" % pid
    return False, ("pid %d 인 프로세스가 있다(잠근 프로세스인지는 확인하지 못했다) — agent 가 돌아온 것을 알면 "
                   "--unlock 으로 푼다" % pid)


def dirty_lines(path: Path, planned: frozenset = frozenset()) -> list:
    """지우기 전에 보일 것 — 수정 · 추적 안 된 파일, git 밖 실행 기록 폴더(SDD 원장 등), 어느 ref 에도 닿지 않는 detached
    HEAD 의 올리지 않은 커밋. planned 는 이 지움에서 함께 지울 worktree 의 경로 — 그 HEAD 는 커밋을 지켜 주지 않는다."""
    rc, out, _e = git(path, "-c", "core.quotePath=false", "status", "--porcelain", "--untracked-files=all")
    if rc:
        raise Fail(2, "git status 가 실패해 확인하지 못했다(%s): %s" % (path, _e.strip()))
    lines = ["바뀐 파일: %s" % l[3:] for l in out.splitlines() if l.strip()]
    work = path / repo_defaults.SDD_WORKSPACE
    if work.is_dir() and any(work.iterdir()):
        lines.append("실행 방식 작업 폴더(git 밖 기록 — 남길 것은 설계문서 절로 옮긴다): %s" % work)
    lines.extend(unreachable_head_lines(path, planned))
    return lines


def unreachable_head_lines(path: Path, planned: frozenset = frozenset()) -> list:
    """HEAD 가 detached 이고 그 커밋이 어느 ref 에도 다른 worktree 의 HEAD 에도 닿지 않으면 한 줄 — 지우면 잃는다.
    planned(함께 지울 worktree)의 HEAD 는 커밋을 지켜 주는 뿌리로 치지 않는다.
    git 이 하나라도 실패하면 확인하지 못한 것이므로 「깨끗하다」로 두지 않고 Fail(2) 로 멈춘다."""
    def need(*args, stdin=None):
        p = subprocess.run([GIT, *args], cwd=str(path), capture_output=True, encoding="utf-8",
                           errors="replace", input=stdin)
        if p.returncode:
            raise Fail(2, "git %s 가 실패해 확인하지 못했다: %s" % (args[0], p.stderr.strip()))
        return p.stdout
    p = subprocess.run([GIT, "symbolic-ref", "-q", "HEAD"], cwd=str(path), capture_output=True,
                       encoding="utf-8", errors="replace")
    if p.returncode == 0:
        return []                                # 브랜치에 서 있다
    if p.returncode != 1:
        raise Fail(2, "git symbolic-ref 가 실패해 확인하지 못했다: %s" % p.stderr.strip())
    head = need("rev-parse", "HEAD").strip()
    roots = []
    fmt = "%(objecttype) %(objectname) %(*objecttype) %(*objectname)"
    for l in need("for-each-ref", "--format=" + fmt).splitlines():
        f = l.split()
        if f and f[0] == "commit":
            roots.append(f[1])
        elif f and f[0] == "tag" and len(f) >= 4 and f[2] == "commit":
            roots.append(f[3])                   # 커밋이 아닌 것(블롭 · 트리를 가리키는 태그)은 닿을 커밋이 없다
    me = path.resolve()
    cur = None
    for l in need("worktree", "list", "--porcelain").splitlines():
        if l.startswith("worktree "):
            cur = Path(l[9:]).resolve()
        elif l.startswith("HEAD ") and cur != me and cur not in planned and l[5:].strip("0"):
            roots.append(l[5:])
    left = need("rev-list", "-n1", head, "--stdin", stdin="--not\n" + "".join(r + "\n" for r in roots))
    if not left.strip():
        return []
    short = need("rev-parse", "--short", head).strip()
    return ["올리지 않은 커밋: %s — 어느 브랜치에도 없다" % short]


def is_nested_folder_line(rp: Path, line: str, inner: set) -> bool:
    """계획에 든 worktree(rp) 의 「바뀐 파일」 줄이 등록된 중첩 worktree 폴더 자체(정확히 그 경로)인가."""
    return line.startswith("바뀐 파일: ") and str((rp / line[len("바뀐 파일: "):].rstrip("/")).resolve()) in inner
