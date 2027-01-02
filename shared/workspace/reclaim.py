"""reclaim.py — worktree 를 지워도 되는지 보고, 끝난 qg 담당자의 것과 남은 qg 코드 사본을 짝 임시 폴더 · 주인 기록과 함께 거둔다.

등록된 worktree 목록(`worktrees`), 잠금 판정(`agent_lock_owner` · `pid_alive` · `may_unlock`), 지우면 잃는 것
(`dirty_lines` · `unreachable_head_lines`, 중첩 worktree 폴더 줄은 `is_nested_folder_line`)를 보는 함수들은 지우지 않고,
확인하지 못하면 `Fail`(종료 코드 `rc`)을 낸다. 지우기를 막지 않고 보이기만 하는 `ignored_lines` 는 확인하지 못한 것도 줄로
낸다. spec-distill · quality-gates 가 `scripts/reclaim.py` 심볼릭 링크로 싣는다.

명령줄: `reclaim.py sweep [--repo <경로>] [--dry-run]` — `agent_reasons`(qg 담당자의 워크트리) · `copy_reasons`(qg 의 코드
사본)의 조건을 모두 본 것만 지운다. 안쪽에 다른 워크트리가 있으면 그것까지 모두 지워도 될 때만 안쪽부터 지운다. 워크트리와
함께 주인 기록의 `tmp` 가 가리키는 짝 임시 폴더를 `tmp_reason` 의 조건으로 지우고, 워크트리도 짝도 없는 주인 기록을 뺀다. 지휘
장부(`machine.md`)는 읽지도 쓰지도 않는다.
  `지움 — <경로>` · `지움 — 임시 폴더 <경로>` · `기록 뺌 — <관리 이름>` · `남김 — <까닭>: <경로나 관리 이름>` ·
  `남김 <n>개 — <까닭>: <경로>, <경로>` · `거둘 것 없음` 을 한 줄씩 낸다. 앞의 셋은 할 때마다 바로 낸다.
  --dry-run 이면 앞의 셋이 `지울 것 — <경로>` · `지울 것 — 임시 폴더 <경로>` · `뺄 기록 — <관리 이름>` 이다. 브랜치는 지우지 않는다.
  --dry-run 은 아무것도 지우거나 고치지 않는다(git 객체가 늘 수 있다 — `lossless`).
  종료 코드: 0 = 끝남(남긴 것이 있어도) · 4 = 레포를 읽지 못했다.
"""
from __future__ import annotations

import argparse
import contextlib
import errno
import os
import re
import shutil
import stat
import subprocess
import sys
import time
from pathlib import Path
from typing import Callable, List, Optional, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # 링크를 풀지 않는다 — 배포된 자리의 형제를 읽는다
import gc_common  # noqa: E402
import repo_defaults  # noqa: E402
import workspace  # noqa: E402

GIT = shutil.which("git") or "git"   # repo_defaults.git_bin_dir 는 여기서 정하지 않는다 — 부르는 쪽이 정한다


class Fail(Exception):
    def __init__(self, rc: int, msg: str):
        super().__init__(msg)
        self.rc = rc


def git(cwd, *args, timeout=None):
    """(rc, 출력, 오류). timeout(초)을 주면 넘길 때 Fail(2) — 주지 않으면 끝날 때까지 기다린다."""
    try:
        p = subprocess.run([GIT, *args], cwd=str(cwd), capture_output=True, encoding="utf-8", errors="replace",
                           timeout=timeout)
    except subprocess.TimeoutExpired:
        raise Fail(2, "git 명령이 %.3g초 안에 끝나지 않았다" % timeout)
    return p.returncode, p.stdout.rstrip("\n"), p.stderr.strip()


def resolved(path) -> Path:
    """링크를 푼 경로. 맴도는 링크면 RuntimeError 다 — Python 3.13 부터 resolve() 는 예외 없이 풀지 못한 경로를 낸다."""
    out = Path(path).resolve()
    try:
        os.stat(str(out))
    except OSError as exc:
        if exc.errno == errno.ELOOP:
            raise RuntimeError("심볼릭 링크가 맴돈다: %s" % path)
    return out


def worktrees(root, timeout=None) -> list:
    rc, out, err = git(root, "worktree", "list", "--porcelain", timeout=timeout)
    if rc:
        raise Fail(3, "worktree 목록을 읽지 못했다: %s" % err)
    items, cur = [], None
    for line in out.splitlines() + [""]:
        if line.startswith("worktree "):
            listed = line[len("worktree "):]   # git 이 낸 그대로 — path 는 링크를 푼 것이다
            cur = {"path": str(resolved(listed)), "listed": listed, "branch": "detached", "head": "",
                   "locked": None, "detached": False}
        elif cur is not None and (line == "locked" or line.startswith("locked ")):
            cur["locked"] = line[len("locked "):]
        elif cur is not None and line == "detached":
            cur["detached"] = True   # branch 칸의 글자만으로는 이름이 detached 인 브랜치와 가려지지 않는다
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


def _generated_ignore(entry: Path) -> bool:
    try:
        return entry.name == ".gitignore" and not entry.is_symlink() and entry.is_file() and entry.read_bytes() == b"*\n"
    except OSError:
        return False


def sdd_lines(path: Path) -> list:
    """비지 않은 실행 방식 작업 폴더(SDD 원장 등 git 밖 기록)면 한 줄. superpowers 가 만들고 치우지 않는 `*` 한 줄짜리 `.gitignore`
    만 남았으면 빈 것으로 본다."""
    work = path / repo_defaults.SDD_WORKSPACE
    if work.is_dir() and any(not _generated_ignore(entry) for entry in work.iterdir()):
        return ["실행 방식 작업 폴더(git 밖 기록 — 남길 것은 설계문서 절로 옮긴다): %s" % work]
    return []


def dirty_lines(path: Path, planned: frozenset = frozenset()) -> list:
    """지우기 전에 보일 것 — 수정 · 추적 안 된 파일, git 밖 실행 기록 폴더(SDD 원장 등), 어느 ref 에도 닿지 않는 detached
    HEAD 의 올리지 않은 커밋. planned 는 이 지움에서 함께 지울 worktree 의 경로 — 그 HEAD 는 커밋을 지켜 주지 않는다."""
    rc, out, _e = git(path, "-c", "core.quotePath=false", "status", "--porcelain", "--untracked-files=all")
    if rc:
        raise Fail(2, "git status 가 실패해 확인하지 못했다(%s): %s" % (path, _e.strip()))
    lines = ["바뀐 파일: %s" % l[3:] for l in out.splitlines() if l.strip()]
    lines.extend(sdd_lines(path))
    lines.extend(unreachable_head_lines(path, planned))
    return lines


def ignored_lines(path: Path) -> list:
    """git 이 무시하는 파일 — 무시된 것만 든 폴더는 무시 규칙에 없어도 폴더 이름 하나로 묶인다. `git worktree remove` 는
    이것을 묻지 않고 함께 지운다. 지우기를 막는 `dirty_lines` 와 섞지 않는다. 확인하지 못한 것이 있으면 예외 대신 그렇다는 한
    줄을 끝에 낸다."""
    try:
        rc, out, err = git(path, "-c", "core.quotePath=false", "status", "--porcelain", "--untracked-files=normal",
                           "--ignored", "-z")   # -z 는 빈칸 · 따옴표가 든 이름도 감싸지 않고 낸다
    except OSError as exc:
        rc, out, err = 1, "", str(exc)
    # 줄바꿈 같은 제어 글자는 `\n` 꼴로 바꾼다 — 이름 하나가 여러 줄로 보이지 않게
    lines = ["무시된 파일: %s" % "".join(c if c.isprintable() else repr(c)[1:-1] for c in l[3:])
             for l in out.split("\0") if l.startswith("!! ")]
    if rc or err:   # 열지 못한 폴더는 경고만 나오고 0 으로 끝난다
        lines.append("무시된 파일을 %s확인하지 못했다(%s): %s" % ("" if rc else "모두 ", path, " ".join(err.split())))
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
            cur = resolved(l[9:])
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


# ── 거두기(sweep) ────────────────────────────────────────────────────────────
# 끝난 qg 담당자의 워크트리와 qg 가 남긴 코드 사본, 그 짝 임시 폴더를 조건이 모두 맞을 때만 지운다. 확인하지 못한 것은 어긋난 것과 같다 — 까닭과 함께 남긴다.

QG_WORK = "qg 리뷰"   # qg 담당자의 주인 기록에 적힌 목적
COPY_WORK = ("qg-base", "qg-head")   # qg 코드 사본의 주인 기록에 적힌 목적
QG_RESULTS = ".claude/quality-gates/"   # qg 가 세션마다 결과 폴더를 두는 자리
KEEP_FILE = "devbrew-keep.txt"          # 멈춘 담당자가 워크트리 꼭대기에 두는 표시
RESULT_MD = "result.md"
RESULT_FILES = (RESULT_MD, "findings-pre-merge.yaml", "differential.yaml")
VERDICT_HEAD = "## 판정"                 # RESULT_MD 에 이 줄이 있어야 결과다
ARCHIVED = "archived"                  # 결과를 옮긴 뒤 그 폴더에 두는 거둠 표시
UNFINISHED = ("rebase-merge", "rebase-apply", "sequencer", "CHERRY_PICK_HEAD", "REVERT_HEAD", "MERGE_HEAD",
              "BISECT_LOG")   # 하다 만 작업이 있을 때 git 이 워크트리의 관리 폴더에 두는 것
LOSSLESS_MAX = 64   # 잃을 것이 없는지 가리며 보는 커밋의 수
BUDGET_S = 60.0    # 거두기 전체에 쓰는 시간(초)
COMMAND_S = 20.0   # 읽는 git 명령 하나의 시간 제한
REMOVE_S = 60.0    # 지우는 명령의 시간 제한 — 남은 시간으로 자르지 않는다. 중간에 끊으면 반쯤 지운 폴더가 남는다

AGENT_FOLDER = re.compile(r"agent-[0-9a-f]+", re.ASCII)
_COPY_FOLDER = re.compile(r"qg-(?:base|head)-[A-Za-z0-9_-]{1,8}", re.ASCII)   # qg-worktree.sh 가 사본에 붙이는 이름


class Scan:
    """레포 하나를 읽은 것 — 워크트리 목록 · 주인 기록. 레포를 읽지 못하면 Fail."""

    def __init__(self, root, budget_s=BUDGET_S):
        self.root = str(root)
        self.deadline = time.monotonic() + budget_s
        rc, common, why = workspace._repo_common(os.path.abspath(self.root))
        if rc != workspace.OK:
            raise Fail(4, "레포를 읽지 못했다: %s" % why)
        self.common = common
        rc, records, self._records_why = workspace._owner_records(common)
        self.records = records if rc == workspace.OK else None
        self._names, self._by_path, unread, self._names_why = workspace._admin_dirs(common)
        self._unread_why = "; ".join("%s: %s" % kv for kv in sorted(unread.items()))
        self.items = worktrees(self.root, timeout=COMMAND_S)   # HEAD 가 들어 있어 가장 나중에 읽는다
        if not self.items:
            raise Fail(4, "worktree 목록이 비었다")
        self.main = self.items[0]["path"]
        self._sessions = None   # type: Optional[Tuple[Optional[list], str]]
        self._ancestry = {}   # type: dict

    def left(self) -> float:
        return self.deadline - time.monotonic()

    def forget(self, paths) -> None:
        """이 읽음 뒤에 없어진 워크트리를 목록에서 뺀다."""
        self.items = [w for w in self.items if w["path"] not in paths]

    def fresh(self, with_sessions: bool = False) -> "Scan":
        """지금 다시 읽은 것. 남은 시간은 이어받는다. with_sessions 면 세션부터 읽는다 — 오래 걸리는 것을 먼저 읽어 두어야 기록을
        읽고 지우기까지가 짧다."""
        sessions = self._read_sessions() if with_sessions else None
        now = Scan(self.root, self.left())
        now._sessions = sessions
        return now

    def git(self, cwd, *args):
        """잠금 파일을 만들지 않는 읽기용 git. 시간이 다했으면 돌리지 않고 Fail."""
        left = self.left()
        if left <= 0:
            raise Fail(2, "정리에 쓸 시간이 다했다")
        return git(cwd, "--no-optional-locks", *args, timeout=min(COMMAND_S, left))

    def agents(self) -> list:
        """거둘 자리에 있는 워크트리 — 메인 체크아웃의 하니스 워크트리 폴더 바로 아래 `agent-<번호>` 뿐이다."""
        home = os.path.join(self.main, repo_defaults.WORKTREE_HOME).rstrip("/")
        identity(home)   # 이 폴더를 확인하지 못하면 여기서 멈춘다
        found = []
        for w in self.items[1:]:
            try:
                if AGENT_FOLDER.fullmatch(os.path.basename(w["path"])) and same_folder(os.path.dirname(w["path"]), home):
                    found.append(w)
            except OSError:
                continue   # home 은 확인됐는데 이 부모는 확인되지 않는다 — home 이 아니다
        return found

    def in_a_home(self, path) -> bool:
        """등록된 어느 워크트리의 하니스 워크트리 폴더 바로 아래인가. path 의 자리를 확인하지 못하면 OSError."""
        up = os.path.dirname(path)
        identity(up)
        for w in self.items:
            try:
                if same_folder(up, os.path.join(w["path"], repo_defaults.WORKTREE_HOME).rstrip("/")):
                    return True
            except OSError:
                continue   # up 은 확인됐는데 이 폴더는 확인되지 않는다 — up 이 아니다
        return False

    def copies(self) -> list:
        """거둘 자리에 있는 qg 코드 사본 — 메인을 포함한 어느 워크트리의 것이든. 자리를 확인하지 못한 것도 넣는다 —
        그 까닭은 `copy_reasons` 가 낸다."""
        found = []
        for w in self.items[1:]:
            if _COPY_FOLDER.fullmatch(os.path.basename(w["path"])):
                try:
                    here = self.in_a_home(w["path"])
                except OSError:
                    here = True
                if here:
                    found.append(w)
        return found

    def inner(self, path) -> list:
        """path 바로 안쪽에 등록된 워크트리들 — 폴더가 이미 없는 등록도, 등록된 자리에 링크만 있고 폴더는 밖에 있는 것도
        든다. 더 안쪽 것은 그 사이 워크트리의 안쪽으로 친다."""
        me, tops, above = _here(path), set(), []
        for w in self.items:
            there, seen = self.ancestry(w["path"])
            tops.update(seen[:1] if there else [])
            above.append((w, seen[1:] if there else seen, self.ancestry(os.path.dirname(w["listed"]))[1]))
        return [w for w, *trails in above if any(next((s for s in t if s in tops), None) == me for t in trails)]

    def agents_around(self, path) -> list:
        """path 와 그것을 품은 것들 가운데 agent 워크트리 — 가까운 것부터."""
        trail, found = self.ancestry(path)[1], []
        for w in self.items:
            there, seen = self.ancestry(w["path"])
            if there and seen[0] in trail and AGENT_FOLDER.fullmatch(os.path.basename(w["path"])):
                found.append((trail.index(seen[0]), w))
        return [w for _at, w in sorted(found, key=lambda f: f[0])]

    def name(self, path) -> Optional[str]:
        """그 워크트리의 git 관리 이름. 같은 폴더를 가리키는 이름이 하나로 정해지지 않으면 None."""
        if path in self._by_path:
            return self._by_path[path]
        names = [n for p, n in self._by_path.items() if same_folder(p, path)]
        return names[0] if len(names) == 1 else None

    def ancestry(self, path) -> Tuple[bool, list]:
        """(path 가 있나, path 부터 맨 위까지 있는 폴더들의 신원). 기억해 둔다."""
        if path not in self._ancestry:
            self._ancestry[path] = _ancestry(path)
        return self._ancestry[path]

    def owner(self, path) -> dict:
        if self._names is None:
            return workspace._empty_owner("unknown", "관리 폴더 목록을 읽지 못했다: %s" % self._names_why)
        return workspace._owner_cell(self.common, self.name(path), self.records, self._records_why, self._unread_why)

    def sessions(self) -> Tuple[Optional[list], str]:
        """([(누구, 작업 폴더)], "") — hc 의 live 터미널 · claude 프로세스 · 이 정리가 선 자리. 읽지 못하면 (None, 사유).
        `hc` 가 깔려 있지 않은 것은 읽지 못한 것이 아니다."""
        if self._sessions is None:
            self._sessions = self._read_sessions()
        return self._sessions

    def _read_sessions(self) -> Tuple[Optional[list], str]:
        hc, why = workspace.hc_sessions()
        if hc is None and why != workspace.HC_ABSENT:
            return None, why
        procs, why = workspace.process_cwds()
        if procs is None:
            return None, why
        if any("\\x" in p["cwd"] for p in procs):
            # 로캘이 UTF-8 이 아니면 lsof 가 ASCII 밖 글자를 \\xNN 으로 바꿔 낸다 — 어느 폴더인지 견줄 수 없다
            return None, "lsof 가 작업 폴더를 글자 그대로 내지 않았다"
        seen = [("hc %s" % s["address"], s["cwd"]) for s in hc or []]
        seen += [("claude 프로세스 %s" % p["pid"], p["cwd"]) for p in procs]
        seen += [("이 정리", os.getcwd()), ("이 정리", self.root)]
        return seen, ""


# 폴더가 같은지 · 안에 있는지는 글자가 아니라 디스크의 신원(장치 · inode)으로 본다. 대소문자나 한글 풀어쓰기만 다른 두 표기가
# 한 폴더일 수 있는데 realpath 도 git 도 표기를 하나로 맞추지 않는다 — 글자로 견주면 안쪽에서 하는 일을 놓치고 지운다.

def identity(path) -> Optional[Tuple[int, int]]:
    """그 경로에 있는 것의 신원. 없으면 None, 확인하지 못하면 OSError."""
    try:
        st = os.stat(path)
    except (FileNotFoundError, NotADirectoryError):
        return None
    return st.st_dev, st.st_ino


def _here(path) -> Tuple[int, int]:
    """있어야 하는 폴더의 신원 — 그새 없어졌으면 아무것도 견줄 수 없으므로 Fail."""
    found = identity(path)
    if found is None:
        raise Fail(2, "폴더가 없어졌다")
    return found


def same_folder(a, b) -> bool:
    """같은 폴더인가. 둘 다 없으면 견줄 신원이 없어 글자로 본다."""
    one, two = identity(a), identity(b)
    return str(a) == str(b) if one is None and two is None else one == two


def _find(items: list, path) -> Optional[dict]:
    """path 로 등록된 워크트리. 표기가 바뀌어 등록됐어도 같은 폴더면 찾는다."""
    return next((i for i in items if i["path"] == path), None) or next(
        (i for i in items if same_folder(i["path"], path)), None)


def _ancestry(path) -> Tuple[bool, list]:
    """(path 가 있나, path 부터 맨 위까지 있는 폴더들의 신원). path 가 지워졌어도 남아 있는 조상으로 어디 안이었는지 안다."""
    at, seen = os.path.realpath(path), []
    there = identity(at) is not None
    while True:
        found = identity(at)
        if found is not None:
            seen.append(found)
        up = os.path.dirname(at)
        if up == at:
            return there, seen
        at = up


def _there(path) -> bool:
    """경로에 무엇이든 있나. 확인하지 못하면 OSError — 「없다」 로 접지 않는다."""
    try:
        os.lstat(path)
    except (FileNotFoundError, NotADirectoryError):
        return False
    return True


def _purpose(record: dict) -> str:
    """알릴 글에 싣는 목적 칸 — 기록의 값은 검사하지 않은 글자라 한 줄로 접는다."""
    return workspace._one_line(record.get("purpose") or "") or "빈 칸"


def _creator_pids(lock_pid: Optional[int], recorded: Optional[str]) -> List[int]:
    """만든 세션의 프로세스 번호로 아는 것 — 세션을 다시 열어 기록의 번호를 고친 뒤에도 옛 잠금이 남을 수 있어 둘 다 본다."""
    pids = [] if lock_pid is None else [lock_pid]
    if recorded and recorded.isascii() and recorded.isdigit():
        pids.append(int(recorded))
    return pids


def _creator_lines(lock_pid: Optional[int], recorded: Optional[str]) -> List[str]:
    """만든 세션이 끝났나 — 아는 번호가 모두 죽었을 때만 빈 목록이다."""
    pids = _creator_pids(lock_pid, recorded)
    return _alive_lines(pids) if pids else ["만든 세션이 끝났는지 모른다(프로세스 번호가 없다)"]


def _alive_lines(pids: List[int]) -> List[str]:
    for pid in pids:
        try:
            if pid_alive(pid):
                return ["pid %d 인 프로세스가 있다(만든 세션인지는 확인하지 못했다)" % pid]
        except (OSError, OverflowError) as exc:
            return ["만든 세션이 끝났는지 확인하지 못했다(pid %d: %s)" % (pid, exc)]
    return []


def _own_pid() -> Optional[int]:
    """이 정리를 부른 Claude 세션의 프로세스 번호. 모르면 None."""
    pid = os.environ.get(workspace.PID_ENV, "")
    return int(pid) if pid.isascii() and pid.isdigit() else None


def _lock_lines(w: dict) -> Tuple[Optional[int], List[str]]:
    """(agent 잠금의 프로세스 번호, 까닭들) — 다른 쪽이 건 잠금은 풀지 않으므로 남긴다."""
    if w["locked"] is None:
        return None, []
    pid = agent_lock_owner(w["locked"])
    return pid, [] if pid is not None else ["Claude agent 잠금이 아니다(%s)" % (w["locked"] or "사유 없음")]


def _session_lines(scan: Scan, path: str) -> List[str]:
    found, why = scan.sessions()
    if found is None:
        return ["보이는 세션을 확인하지 못했다(%s)" % why]
    me = _here(path)
    inside = [who for who, cwd in found if me in scan.ancestry(cwd)[1]]
    return ["안에서 도는 세션이 있다(%s)" % ", ".join(dict.fromkeys(inside))] if inside else []


def _nested_lines(scan: Scan, path: str, reported: bool = False) -> List[str]:
    """이 워크트리 안에 등록된 다른 워크트리 가운데 지우면 안 되는 것 — 그 안쪽까지 종류에 맞는 조건으로 본다."""
    me, lines = _here(path), []
    for other in (i["path"] for i in scan.items if i["path"] != path):
        there, seen = scan.ancestry(other)
        if there and seen[0] == me:
            lines.append("같은 폴더가 다른 표기로 두 번 등록돼 있다(%s)" % other)
    for w in scan.inner(path):
        why = _reasons(scan, w, reported and _is_copy(w))
        if why and not _gone(scan, w["path"]):   # 다른 쪽이 지운 것은 바깥 것을 막지 않는다
            lines.append("안쪽 워크트리 %s: %s" % (w["path"], ", ".join(why)))
    return lines


def _look(*asks) -> List[str]:
    """(무엇을, 까닭들을 내는 함수)마다 까닭을 모은다. 확인하지 못한 것도 까닭 한 줄이다."""
    lines = []
    for what, ask in asks:
        try:
            lines += ask()
        except (Fail, OSError, ValueError, RuntimeError) as exc:   # 맴도는 링크는 RuntimeError 다
            lines.append("%s 확인하지 못했다(%s)" % (what, exc))
    return lines


def uncollected_lines(path) -> List[str]:
    """담당자가 남긴 표시(KEEP_FILE)와 거두지 않은 qg 결과. 상태를 읽지 못하면 그 사실이 한 줄이다."""
    return _uncollected(path, False)


def _uncollected(path, abandon: bool) -> List[str]:
    return _look(("남김 표시를", lambda: _keep_lines(path, abandon)), ("qg 결과를", lambda: _result_lines(path)))


def _keep_lines(path, abandon: bool = False) -> List[str]:
    """담당자가 남겨 둔 표시. git 의 무시 규칙과 따로 직접 본다. abandon 이면 표시 파일은 세지 않는다 — 이름만 같은 링크나 폴더는
    그 표시가 아니라서 그때도 남긴다."""
    try:
        mode = os.lstat(os.path.join(path, KEEP_FILE)).st_mode
    except (FileNotFoundError, NotADirectoryError):
        return []
    if not abandon:
        return ["남기라는 표시 %s 가 있다" % KEEP_FILE]
    return [] if stat.S_ISREG(mode) else ["%s 가 표시 파일이 아니라 링크나 폴더다" % KEEP_FILE]


def _result_lines(path) -> List[str]:
    """거두지 않은 qg 결과 — 결과가 든 세션 폴더에 결과보다 늦은 거둠 표시(ARCHIVED)가 없으면 폴더마다 한 줄."""
    base = os.path.join(path, QG_RESULTS)
    try:
        sessions = sorted(os.listdir(base))
    except FileNotFoundError:
        return []
    lines = []
    for folder in (os.path.join(base, s) for s in sessions):
        made = [t for t in (_result_time(folder, n) for n in RESULT_FILES) if t is not None]
        if not made:
            continue
        stamp = _mtime(os.path.join(folder, ARCHIVED))
        if stamp is None or stamp < max(made):
            lines.append("거두지 않은 qg 결과가 있다(%s)" % folder)
    return lines


def _mtime(path) -> Optional[int]:
    """고친 시각(ns). 없으면 None, 읽지 못하면 OSError."""
    try:
        return os.stat(path).st_mtime_ns
    except (FileNotFoundError, NotADirectoryError):
        return None


def _result_time(folder: str, name: str) -> Optional[int]:
    """결과 파일의 고친 시각. 없거나, 판정 절이 없는 RESULT_MD(qg 가 시작할 때 만드는 뼈대)면 None."""
    path = os.path.join(folder, name)
    made = _mtime(path)
    if made is not None and name == RESULT_MD:
        with open(path, encoding="utf-8", errors="replace") as fh:
            if not any(line.strip() == VERDICT_HEAD for line in fh):
                return None
    return made


def _changed_lines(scan: Scan, path: str) -> List[str]:
    """커밋하지 않은 변경 — 추적되지 않는 파일까지."""
    rc, out, err = scan.git(path, "-c", "core.quotePath=false", "-c", "core.fsmonitor=false", "status", "--porcelain",
                            "--untracked-files=all", "--ignore-submodules=none")
    if rc or err:   # 열지 못한 폴더는 경고만 나오고 0 으로 끝난다
        raise Fail(2, "git status: %s" % workspace._one_line(err))
    # 추적되지 않는 KEEP_FILE 은 세지 않는다 — _keep_lines 가 본다
    # 추적되지 않는 폴더로 나온 안쪽 워크트리도 세지 않는다 — _nested_lines 가 본다
    lines = [l for l in out.splitlines() if l.strip() and l != "?? " + KEEP_FILE]
    inner = scan.inner(path) if any(l.startswith("?? ") and l.endswith("/") for l in lines) else []
    files = [l[3:] for l in lines if not (l.startswith("?? ") and l.endswith("/") and any(
        same_folder(os.path.join(path, l[3:]), i["path"]) for i in inner))]
    if not files:
        return []
    more = " …" if len(files) > 3 else ""
    lines = ["커밋하지 않은 변경 %d개(%s%s)" % (len(files), ", ".join(files[:3]), more)]
    if any(f.lstrip('"').startswith(QG_RESULTS) for f in files):
        lines.append("이 레포의 git 이 %s 를 무시하지 않는다" % QG_RESULTS)
    return lines


def held_by_branch(scan: Scan, oid: str, own: frozenset) -> bool:
    """커밋이 own 밖의 로컬 브랜치나 원격 추적 브랜치에서 닿나. own 의 이름이면 어느 원격의 것이든 치지 않는다.
    다른 이름으로 가리키기만 하는 ref(`<원격>/HEAD` 등)도 치지 않는다 — 가리키는 브랜치가 목록에 따로 있다."""
    rc, out, err = scan.git(scan.main, "for-each-ref", "--contains", oid, "--format=%(refname) %(symref)",
                            "refs/heads", "refs/remotes")
    if rc or err:   # 이력 가운데 읽지 못한 커밋이 있으면 git 은 오류를 내면서도 0 으로 끝나고 모든 ref 를 닿는 것으로 낸다
        raise Fail(2, "git for-each-ref: %s" % workspace._one_line(err))
    for line in out.splitlines():
        ref, _, alias = line.partition(" ")
        kind, _, name = ref[len("refs/"):].partition("/")
        mine = name in own or (kind == "remotes" and any(name.endswith("/" + o) for o in own))
        if not alias and not mine:
            return True
    return False


def lossless(scan: Scan, oid: str, own: frozenset) -> Tuple[bool, str]:
    """(없어져도 잃는 내용이 없는 커밋인가, 견주지 못한 까닭 — 견주었으면 빈 글). qg 가 봉인하거나 합쳐 만든 커밋은 어느
    브랜치에도 없으므로 내용을 견준다 — own 밖의 브랜치에서 닿거나, 하나뿐인 부모와 트리가 같거나, 두 부모를 git 이 다시
    합친 트리와 같다. 뒤의 둘은 부모들도 모두 그래야 한다. 그 밖의 꼴이거나 본 커밋이 LOSSLESS_MAX 를 넘으면 견주지 못한 것이다.
    `git merge-tree --write-tree` 는 합친 트리를 레포의 객체 저장소에 남긴다(--dry-run 에서도) — ref 를 얻지 않아 git 이
    스스로 거둔다. ref · 워크트리 · 설정 · 잠금은 건드리지 않는다."""
    todo, seen = [oid], set()
    try:
        while todo:
            at = todo.pop()
            if at in seen:
                continue
            if len(seen) == LOSSLESS_MAX:
                return False, "커밋 %d개까지만 본다" % LOSSLESS_MAX
            seen.add(at)
            if held_by_branch(scan, at, own):
                continue
            tree, parents = _commit(scan, at)
            if len(parents) == 1:
                same = _commit(scan, parents[0])[0]
            elif len(parents) == 2:
                same = _merged_tree(scan, parents)
            else:
                return False, "부모가 %d개인 커밋이다" % len(parents)
            if same != tree:
                return False, ""
            todo += parents
    except (Fail, OSError) as exc:
        return False, workspace._one_line(str(exc))
    return True, ""


def _commit(scan: Scan, oid: str) -> Tuple[str, List[str]]:
    """(커밋의 트리, 부모들)."""
    rc, out, err = scan.git(scan.main, "cat-file", "commit", oid)
    if rc:
        raise Fail(2, "git cat-file: %s" % workspace._one_line(err))
    head = [line.split(" ", 1) for line in out.partition("\n\n")[0].splitlines()]
    return next(h[1] for h in head if h[0] == "tree"), [h[1] for h in head if h[0] == "parent"]


def _merged_tree(scan: Scan, parents: List[str]) -> str:
    """두 커밋을 combine-tips.sh 와 같은 호출로 다시 합친 트리."""
    rc, out, err = scan.git(scan.main, "merge-tree", "--write-tree", *parents)
    if rc == 1 and out:   # 읽지 못한 커밋에도 1 이다 — 충돌이면 트리를 함께 낸다
        raise Fail(2, "두 부모를 다시 합치면 충돌한다")
    if rc:
        raise Fail(2, "git merge-tree: %s" % workspace._one_line(err or out))
    return out.partition("\n")[0]


def _commit_lines(scan: Scan, w: dict, own: frozenset) -> List[str]:
    if held_by_branch(scan, w["head"], own):
        return []
    return ["다른 브랜치에 없는 커밋이 있다(%s)" % w["head"][:12]]


def _record(scan: Scan, path: str) -> Tuple[dict, List[str]]:
    """(주인 기록, 까닭들) — 시간 · 폴더 · 기록에서 어긋나면 나머지를 볼 수 없다."""
    if scan.left() <= 0:
        return {}, ["정리에 쓸 시간이 다해 보지 않았다"]
    try:
        there = _there(path)
    except OSError as exc:
        return {}, ["폴더를 확인하지 못했다(%s)" % exc]
    if not there:
        return {}, _look(("폴더가 없고, git 등록이 남았는지", lambda: [
            "폴더가 없고 git 등록만 남았다" if _listed(scan, path) else "이 자리에 폴더도 git 등록도 없다"]))
    owner = scan.owner(path)
    if owner["state"] == "none":
        return owner, ["주인 기록이 없다"]
    if owner["state"] == "stale":
        return owner, ["주인 기록이 이 워크트리보다 오래됐다"]
    if owner["state"] != "known" or owner["reason"]:   # 기록은 있으나 오래됐는지 가리지 못한 것도 여기다
        return owner, ["주인 기록을 확인하지 못했다(%s)" % owner["reason"]]
    return owner, []


def agent_reasons(scan: Scan, w: dict, reported: bool = False, abandon: bool = False, quick: bool = False) -> List[str]:
    """agent 워크트리를 남기는 까닭들. 빈 목록이면 지워도 된다. reported(리더가 최종 보고를 받았다)면 목적과 만든 세션이
    끝났는지를 보지 않되, 산 agent 잠금은 부르는 세션의 것일 때만 넘어간다. abandon(이어 부르지 않기로 했다)이면 KEEP_FILE
    하나를 세지 않는다. quick 이면 기록과 파일만 읽어 아는 것까지만 본다 — `_moved` 가 쓴다. 목적이 다르면 만든 세션까지만 보고
    그친다 — 사용자가 그 줄을 보고 손으로 지울 것을 고른다."""
    path = w["path"]
    owner, reasons = _record(scan, path)
    if reasons:
        return reasons
    if not reported and owner["purpose"] != QG_WORK:
        return ["qg 담당자의 것이 아니다(목적: %s)" % _purpose(owner)] + _creator_lines(_lock_lines(w)[0], owner["pid"])
    own = "worktree-" + os.path.basename(path)   # Claude Code 가 이 워크트리에 만든 브랜치
    lock_pid, reasons = _lock_lines(w)
    if not reported:
        reasons += _creator_lines(lock_pid, owner["pid"])
    elif lock_pid is not None and lock_pid != _own_pid():
        reasons += _alive_lines([lock_pid])
    if not w["detached"] and w["branch"] != own:
        reasons.append("다른 일의 브랜치 %s 에 서 있다" % w["branch"])
    reasons += _look(
        ("끝나지 않은 git 작업을", lambda: _unfinished_lines(scan, path)),
        ("워크트리 폴더 안의 것을", lambda: _stray_lines(scan, path)),
        ("실행 방식 작업 폴더를", lambda: sdd_lines(Path(path))),
    )
    reasons += _uncollected(path, abandon)
    if not quick:
        reasons += _look(
            ("안쪽 워크트리를", lambda: _nested_lines(scan, path, reported)),
            ("보이는 세션을", lambda: _session_lines(scan, path)),
            ("커밋하지 않은 변경을", lambda: _changed_lines(scan, path)),
            ("무시하는 폴더에 다른 레포가 있는지", lambda: _inner_repo_lines(scan, path)),
            ("커밋이 다른 브랜치에도 있는지", lambda: _commit_lines(scan, w, _own_branches(scan, path) | {own})),
        )
    return reasons


def _own_branches(scan: Scan, path: str) -> frozenset:
    """path 와 그것을 품은 agent 워크트리에 Claude Code 가 만든 브랜치들. 그 워크트리와 함께 없어질 수 있어 커밋을 지켜
    주는 것으로 치지 않는다."""
    return frozenset("worktree-" + os.path.basename(i["path"]) for i in scan.agents_around(path))


def _holder_lines(scan: Scan, path: str) -> List[str]:
    """사본을 품은 가장 가까운 agent 워크트리의 세션이 살아 있나."""
    holder = next(iter(scan.agents_around(path)), None)
    if holder is None:
        return []
    owner, lock_pid = scan.owner(holder["path"]), _lock_lines(holder)[0]
    if owner["state"] == "unknown":
        return ["사본을 품은 %s 의 주인 기록을 확인하지 못했다(%s)" % (holder["path"], owner["reason"])]
    why = _alive_lines(_creator_pids(lock_pid, owner["pid"]))
    return ["사본을 품은 %s: %s" % (holder["path"], line) for line in why]


def _copy_commit_lines(scan: Scan, w: dict, own: frozenset) -> List[str]:
    """봉인 · 합친 커밋은 어느 브랜치에도 없으므로 내용까지 견준다."""
    same, why = lossless(scan, w["head"], own)
    lines = [] if same else _commit_lines(scan, w, own)
    return ["%s — 그 내용을 브랜치의 것과 견주지 못했다(%s)" % (l, why) for l in lines] if why else lines


def _place_lines(scan: Scan, path: str) -> List[str]:
    return [] if scan.in_a_home(path) else ["등록된 워크트리의 %s 바로 아래가 아니다" % repo_defaults.WORKTREE_HOME]


def _stray_lines(scan: Scan, path: str) -> List[str]:
    """워크트리 폴더 안에 있는, 등록되지 않은 것 — 따로 받은 클론이나 지우다 만 워크트리. 그 폴더는 흔히 git 이 무시해서
    git 이 묻지 않고 함께 지운다. 빈 폴더와 그 폴더 바로 아래의 추적되는 파일(커밋된 `.gitkeep` 등)은 세지 않는다."""
    home = os.path.join(path, repo_defaults.WORKTREE_HOME)
    if not _there(home):
        return []
    known = {seen[0] for there, seen in (scan.ancestry(w["path"]) for w in scan.items) if there}
    stray = [e.name for e in sorted(os.scandir(home), key=lambda e: e.name)
             if identity(e.path) not in known and not (e.is_dir(follow_symlinks=False) and not os.listdir(e.path))]
    if stray:
        rc, out, err = scan.git(path, "ls-files", "-z", "--", repo_defaults.WORKTREE_HOME)
        if rc:
            raise Fail(2, "git ls-files: %s" % workspace._one_line(err))
        tracked = set(out.split("\0"))
        stray = [n for n in stray if repo_defaults.WORKTREE_HOME + n not in tracked]
    return ["%s 안에 등록되지 않은 것이 있다(%s)" % (repo_defaults.WORKTREE_HOME, ", ".join(stray))] if stray else []


def _inner_repo_lines(scan: Scan, path: str) -> List[str]:
    """git 이 무시하는 자리에 받아 둔 다른 레포 — git 은 묻지 않고 함께 지우고, 거기에만 있는 커밋은 되찾을 수 없다. 등록된
    워크트리는 `_nested_lines` 가 본다. 추적되는 파일이 있는 폴더에 만든 레포는 이 목록에 나오지 않는다."""
    rc, out, err = scan.git(path, "-c", "core.fsmonitor=false", "ls-files", "-z", "--others", "--ignored", "--exclude-standard")
    if rc or err:   # 열지 못한 폴더는 경고만 나오고 0 으로 끝난다
        raise Fail(2, "git ls-files: %s" % workspace._one_line(err))
    found = [entry.rpartition("/") for entry in out.split("\0")[:-1]]
    # 판정하는 사이에 생긴 워크트리를 다른 레포라고 하지 않게 목록을 다시 읽는다 — 그것은 `_moved` 가 본다
    now = worktrees(scan.root, timeout=COMMAND_S) if any(not name for _folder, _, name in found) else []
    known = {identity(w["path"]) for w in now} - {None}
    repos = []
    for folder, _, name in found:
        if name not in ("", "HEAD"):
            continue
        at = os.path.join(path, folder)
        here = identity(at)
        if here is None:   # 그새 없어졌거나, 이름의 글자가 git 의 출력을 읽으며 바뀌었다
            raise Fail(2, "git 이 낸 자리를 찾지 못했다: %s" % folder)
        # git 은 안쪽 레포만 `/` 로 끝나는 폴더 하나로 내고, bare 는 파일마다 낸다
        bare = name and all(os.path.isdir(os.path.join(at, n)) for n in ("objects", "refs"))
        if bare or not name and here not in known:
            repos.append(folder)
    more = " 외 %d개" % (len(repos) - 1) if len(repos) > 1 else ""
    return ["git 이 무시하는 폴더에 다른 레포가 있다(%s%s)" % (repos[0], more)] if repos else []


def _unfinished_lines(scan: Scan, path: str) -> List[str]:
    """하다 만 rebase 등은 작업 트리가 깨끗하고 detached 로 보인다. git 이 관리 폴더에 둔 자취로 가린다."""
    name = scan.name(path)
    if name is None:
        raise Fail(2, "관리 폴더를 찾지 못했다")
    left = [n for n in UNFINISHED if _there(os.path.join(scan.common, "worktrees", name, n))]
    return ["끝나지 않은 git 작업이 있다(%s)" % ", ".join(left)] if left else []


def _link_lines(w: dict) -> List[str]:
    try:
        mode = os.lstat(w["listed"]).st_mode
    except (FileNotFoundError, NotADirectoryError):
        return []   # 폴더가 없는 것은 _record 가 말한다
    return ["등록된 자리에 링크가 있다(%s)" % w["listed"]] if stat.S_ISLNK(mode) else []


def copy_reasons(scan: Scan, w: dict, reported: bool = False, quick: bool = False) -> List[str]:
    """qg 코드 사본을 남기는 까닭들. 빈 목록이면 지워도 된다. 만든 세션이 끝났는지는 사본의
    기록에 더해 사본을 품은 가장 가까운 agent 워크트리의 잠금 · 기록으로도 본다 — 세션을 다시 열면 그쪽 번호만 산 것으로
    고쳐진다. 그 agent 가 살아 있거나 확인하지 못하면 남기고, 번호가 없으면 사본의 기록이 정한다. 이름을 붙인 워크트리나
    메인 체크아웃에 보이는 세션은 까닭이 아니다 — 같은 자리에서 다시 시작한 qg 가 옛 사본을 거둘 수 있어야 한다.
    reported(사본을 만든 담당자의 최종 보고를 받았다)면 만든 세션이 끝났는지만 보지 않는다. quick 은 `agent_reasons` 와 같다."""
    path = w["path"]
    owner, reasons = _record(scan, path)
    if reasons:
        return reasons
    if owner["purpose"] not in COPY_WORK:
        return ["qg 사본이 아니다(목적: %s)" % _purpose(owner)] + (
            [] if reported else _creator_lines(_lock_lines(w)[0], owner["pid"]))
    lock_pid, reasons = _lock_lines(w)
    if not reported:
        reasons += _creator_lines(lock_pid, owner["pid"])
    elif lock_pid is not None:   # 보고한 쪽이 건 잠금은 바깥 것에 있다 — 사본의 산 잠금은 다른 쪽의 것이다
        reasons += _creator_lines(lock_pid, None)
    if not w["detached"]:
        reasons.append("브랜치 %s 를 쥐고 있다" % w["branch"])
    reasons += _look(
        ("품은 agent 워크트리의 세션을", lambda: [] if reported else _holder_lines(scan, path)),
        ("자리를", lambda: _place_lines(scan, path)),
        ("링크인지", lambda: _link_lines(w)),
        ("끝나지 않은 git 작업을", lambda: _unfinished_lines(scan, path)),
        ("워크트리 폴더 안의 것을", lambda: _stray_lines(scan, path)),
        ("남김 표시를", lambda: _keep_lines(path)),
    )
    if not quick:
        reasons += _look(
            ("안쪽 워크트리를", lambda: _nested_lines(scan, path, reported)),
            ("보이는 세션을", lambda: _session_lines(scan, path)),
            ("커밋하지 않은 변경을", lambda: _changed_lines(scan, path)),
            ("무시하는 폴더에 다른 레포가 있는지", lambda: _inner_repo_lines(scan, path)),
            ("커밋이 다른 브랜치에도 있는지", lambda: _copy_commit_lines(scan, w, _own_branches(scan, path))),
        )
    return reasons


def _is_copy(w: dict) -> bool:
    """이름이 qg 사본의 꼴인가. 바깥 담당자의 보고는 그가 만든 사본까지만 닿는다 — 안쪽 agent 는 제 기록으로 본다."""
    return _COPY_FOLDER.fullmatch(os.path.basename(w["path"])) is not None


def _reasons(scan: Scan, w: dict, reported: bool = False, abandon: bool = False, quick: bool = False) -> List[str]:
    """이름으로 종류를 가려 그 조건으로 본다."""
    if _is_copy(w):
        return copy_reasons(scan, w, reported, quick)
    if AGENT_FOLDER.fullmatch(os.path.basename(w["path"])):
        return _look(("자리를", lambda: _place_lines(scan, w["path"])),
                     ("링크인지", lambda: _link_lines(w))) or agent_reasons(scan, w, reported, abandon, quick)
    return ["거두는 대상이 아니다"]


def _unlock(scan: Scan, path: str, name: str, own: Optional[int]) -> Optional[str]:
    """죽은 Claude agent 의 잠금과, own(부른 세션의 번호)이 건 잠금을 푼다. 풀지 못한 까닭, 풀었거나 이미 없으면 None.
    판정하는 사이 다른 잠금으로 바뀌었을 수 있어 잠금 파일을 바로 앞에서 다시 읽는다."""
    try:
        with open(os.path.join(scan.common, "worktrees", name, "locked"), encoding="utf-8", errors="replace") as fh:
            pid = agent_lock_owner(fh.read().strip())
    except FileNotFoundError:
        return None
    if pid is None or (pid != own and pid_alive(pid)):
        return "지우기 직전에 다른 잠금이 걸렸다"
    rc, _out, err = scan.git(scan.main, "worktree", "unlock", path)
    return "잠금을 풀지 못했다(%s)" % workspace._one_line(err) if rc else None


def _listed(scan: Scan, path: str) -> bool:
    """지금 git 에 이 자리로 등록된 워크트리가 있나 — scan 의 목록은 앞서 읽은 것이라 다시 읽는다. 확인하지 못하면 예외."""
    return _find(worktrees(scan.root, timeout=COMMAND_S), path) is not None


def _what_is_left(scan: Scan, path: str, unlocked: bool) -> Optional[str]:
    """지우기가 끝까지 가지 못한 뒤 실제로 남은 것. 등록도 폴더도 없으면 None. git 은 폴더를 다 지우지 못해도 등록은 지운다."""
    try:
        there = _there(path)
        listed = _listed(scan, path)
    except (Fail, OSError, RuntimeError) as exc:
        return "무엇이 남았는지 확인하지 못했다(%s)" % exc
    if not listed:
        return "git 등록은 없어지고 폴더만 남았다" if there else None
    note = " — agent 의 잠금은 풀린 채다" if unlocked else ""
    return ("git 등록과 폴더가 남아 있다" if there else "폴더는 없어지고 git 등록만 남았다") + note


def _moved(scan: Scan, w: dict, reported: bool, abandon: bool) -> List[str]:
    """판정한 뒤에 바뀐 것 — 지우기 바로 앞에서 본다. 판정은 hc · lsof · git status 를 기다리므로 그 사이에 커밋하거나 브랜치를
    옮길 수 있다. 여기서는 그런 것을 다시 읽지 않는다.
    남는 틈은 이 읽기에서 git 이 폴더를 지우기까지다. 그 사이에 바뀐 파일은 git 이 스스로 보고 거절하지만, 새 커밋과 브랜치
    전환은 git 도 보지 않는다 — 그 틈에 detached 로 한 커밋은 잃는다."""
    last = scan.fresh()
    again = _find(last.items, w["path"])
    if again is None:
        return []   # 다른 쪽이 먼저 지웠다 — 이어지는 지우기가 남은 것을 확인한다
    if any(again[k] != w[k] for k in ("head", "branch", "detached")):
        return ["판정하는 사이 HEAD 가 바뀌었다"]
    if last.inner(again["path"]):
        return ["판정하는 사이 안쪽에 워크트리가 생겼다"]
    return _reasons(last, again, reported, abandon, quick=True)


@contextlib.contextmanager
def _keep_file_aside(path: str, log: "Log"):
    """KEEP_FILE 을 치워 두고, 끝났을 때 워크트리의 폴더가 남아 있으면 같은 내용과 모드로 되돌린다 — git 은 추적되지 않는 파일이 있으면
    지우지 않는다. 도중에 끊겨도(예외) 되돌린다. 그새 같은 이름이 생겼으면 그것을 둔다. 표시가 없으면 아무 일도 하지 않는다."""
    spot = os.path.join(path, KEEP_FILE)
    try:
        fd = os.open(spot, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
    except FileNotFoundError:
        yield
        return
    with os.fdopen(fd, "rb") as fh:
        mode, text = os.fstat(fd).st_mode, fh.read()
    try:
        os.unlink(spot)
        yield
    finally:
        if os.path.lexists(path):
            try:
                with os.fdopen(os.open(spot, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600), "wb") as fh:
                    fh.write(text)
                    os.fchmod(fh.fileno(), stat.S_IMODE(mode))
            except FileExistsError:
                pass
            except OSError as exc:
                log.began = True
                log.keep("남김 표시를 되돌려 놓지 못했다(%s)" % exc, spot)


class Log:
    """정리 하나가 한 일과 남긴 것. tell 을 주면 한 일의 줄마다 그 자리에서 부른다."""

    def __init__(self, tell: Optional[Callable[[str], None]] = None):
        self.tell = tell
        self.did = []       # type: List[str]
        self.kept = {}      # type: dict
        self.gone = set()   # type: set
        self.names = set()  # type: set
        self.began = False  # 지우기를 하나라도 시작했나 — 거짓이면 디스크와 기록이 그대로다

    def do(self, line: str) -> None:
        """한 일 한 줄."""
        self.did.append(workspace._one_line(line))
        if self.tell is not None:
            self.tell(self.did[-1])

    def keep(self, why: str, what: str) -> None:
        self.kept.setdefault(why, []).append(what)

    def drop(self, gone: Callable[[str], bool]) -> None:
        """남겼다고 적은 것 가운데 없어진 것을 뺀다."""
        left = {why: [what for what in items if not gone(what)] for why, items in self.kept.items()}
        self.kept = {why: items for why, items in left.items() if items}

    def lines(self) -> List[str]:
        """한 줄씩. 까닭이 같은 남김은 한 줄로 묶는다. 경로와 기록의 값에 줄바꿈이 들어 있어도 하지 않은 일이 한 줄로 서지 않게
        줄마다 접는다."""
        kept = ["남김%s — %s: %s" % (" %d개" % len(items) if len(items) > 1 else "", why, ", ".join(items))
                for why, items in self.kept.items()]
        return self.did + [workspace._one_line(line) for line in kept]


def _gone(scan: Scan, path: str) -> bool:
    """이 자리에 워크트리의 폴더도 등록도 없나 — 지워졌거나 다른 자리로 옮겨졌다. 없으면 scan 의 목록에서도 뺀다. 확인하지
    못하면 거짓."""
    if os.path.lexists(path) or _what_is_left(scan, path, False) is not None:
        return False
    scan.forget({path})
    return True


def _take(scan: Scan, w: dict, log: Log, reported: bool = False, abandon: bool = False,
          with_tmp: bool = True) -> List[str]:
    """워크트리를 짝 임시 폴더 · 주인 기록과 함께 거둔다. 한 일은 log 에 적고, 워크트리가 남은 까닭들을 낸다 — 비어 있으면
    워크트리는 없다. 다른 쪽이 먼저, 또는 도중에 지웠으면 남은 것이 아니므로 짝과 기록만 거둔다."""
    try:
        reasons = _take_standing(scan, w, log, reported, abandon, with_tmp)
    except (Fail, OSError):   # 보던 폴더가 도중에 없어져도 난다
        if not _gone(scan, w["path"]):
            raise
    else:
        if not reasons or not _gone(scan, w["path"]):
            return reasons
    now, name = scan.fresh(), scan.name(w["path"])
    record = (now.records or {}).get(name) or (scan.records or {}).get(name)
    if record is not None:
        _finish(now, name, record, log, reported=reported, with_tmp=with_tmp)
    return []


def _take_standing(scan: Scan, w: dict, log: Log, reported: bool, abandon: bool, with_tmp: bool) -> List[str]:
    """지우기 직전에 다시 읽고 다시 판정한 뒤 안쪽 워크트리부터 지우고, 짝 임시 폴더와 주인 기록까지 거둔다. 지우지 못한 까닭들을
    낸다 — 다른 쪽이 먼저 지운 것도 까닭으로 나오고, 부르는 `_take` 가 가린다. 안쪽 하나라도 지우지 못하면 거기서 멈춘다.
    끝까지 지우지 못했으면 주인 기록을 남긴다 — 등록이 없어진 폴더를 다음에 찾을 실마리다."""
    now = scan.fresh()
    cur = _find(now.items, w["path"])
    if cur is None:
        log.names.add(scan.name(w["path"]))
        return [_what_is_left(now, w["path"], False) or "다른 쪽이 먼저 지웠다"]
    path = cur["path"]
    reasons = _reasons(now, cur, reported, abandon)
    if reasons:
        return reasons
    inner = now.inner(path)
    for i in inner:
        why = _take(now, i, log, reported and _is_copy(i), False, with_tmp)
        if why:
            return ["안쪽 워크트리 %s: %s" % (i["path"], ", ".join(why))]
    if inner:   # 안쪽을 지우는 사이에 바깥이 바뀌었을 수 있다 — 바깥을 처음부터 다시 본다
        return _take(now, w, log, reported, abandon, with_tmp)
    moved = _moved(now, cur, reported, abandon)
    if moved:
        return moved
    name = now.name(path)
    log.names.add(name)
    own = _own_pid() if reported and not _is_copy(cur) else None
    cut, began = False, log.began
    with _keep_file_aside(path, log) if abandon else contextlib.nullcontext():
        log.began = True   # 표시를 읽거나 치우지 못해 여기 오지 않았으면 바꾼 것이 없다
        why = _unlock(now, path, name, own) if cur["locked"] is not None else None
        if why:
            log.began = began   # 잠금이 그대로라 아직 바꾼 것이 없다
            return [why]
        try:
            # 레포가 추적되지 않는 파일을 숨기게 해 두면 git 은 그것을 보지 않고 지운다 — 마지막으로 본 뒤에 생긴 파일을 잃는다
            rc, _out, err = git(now.main, "-c", "status.showUntrackedFiles=all", "worktree", "remove", path, timeout=REMOVE_S)
        except Fail as exc:
            cut, rc, err = True, exc.rc, "%s, 일부만 지워졌을 수 있다" % exc
    left = _what_is_left(now, path, cur["locked"] is not None) if rc else None
    if rc and left is None and not cut:
        return ["다른 쪽이 먼저 지웠다"]
    if left is not None:
        return ["끝까지 지우지 못했다(%s) — %s" % (workspace._one_line(err), left)]
    log.gone.add(w["path"])   # 부른 쪽이 아는 표기로
    log.do("지움 — %s" % w["path"])
    _finish(now, name, now.records[name], log, w["path"], with_tmp=with_tmp)
    return []


# ── 짝 임시 폴더 ─────────────────────────────────────────────────────────────
# git 이 한 번 더 막아 주지 않는다 — 넘긴 폴더는 그대로 없어진다. 주인 기록의 `tmp` 는 적을 때 검사하지 않은 글자라 여기서만 가린다.

def _tmp_place(scan: Scan, tmp: str) -> Tuple[Optional[str], str]:
    """(지울 폴더의 경로, "") — tmp 가 이 레포의 어느 로드맵의 `files/tmp/` 바로 아래 있는 실제 폴더일 때만이다. 아니면
    (None, 까닭). 경로는 이 레포의 지휘 상태 폴더(state_path.state_root_for_common 의 자리)에서부터 다시 짓고 마디마다 링크인지
    본 것이다 — 적힌 표기가 달라도 같은 폴더인지는 신원으로 가린다."""
    if not os.path.isabs(tmp) or os.path.normpath(tmp) != tmp:
        return None, "적힌 경로가 군더더기 없는 절대경로가 아니다"
    base = os.path.dirname(scan.common) if os.path.basename(scan.common) == ".git" else scan.common
    at = os.path.join(base, ".claude", "spec-distill", repo_defaults.CONDUCTOR_DIR)
    roadmap = os.path.basename(os.path.dirname(os.path.dirname(os.path.dirname(tmp))))
    outside = "이 레포의 지휘 상태 폴더에서 어느 로드맵의 files/tmp/ 바로 아래가 아니다"
    for step in (None, roadmap, "files", "tmp", os.path.basename(tmp)):
        at = os.path.join(at, step) if step is not None else at
        try:
            mode = os.lstat(at).st_mode
        except (FileNotFoundError, NotADirectoryError):
            return None, outside
        if stat.S_ISLNK(mode):
            return None, "가는 길에 링크가 있다(%s)" % at
        if not stat.S_ISDIR(mode):
            return None, "폴더가 아니다"
    return (at, "") if identity(at) == identity(tmp) else (None, outside)


def _tmp_lines(scan: Scan, name: str, tmp: str) -> List[str]:
    at, why = _tmp_place(scan, tmp)
    if at is None:
        return [why]
    if scan.records is None:
        return ["주인 기록을 읽지 못했다(%s)" % scan._records_why]
    me, lines = _here(at), _session_lines(scan, at)
    for other, theirs in sorted((n, rec["tmp"]) for n, rec in scan.records.items() if n != name and rec.get("tmp")):
        if not os.path.isabs(theirs):
            lines.append("어디를 가리키는지 모르는 주인 기록이 있다(%s: %s)" % (other, theirs))
        elif me in scan.ancestry(theirs)[1]:   # 이 폴더의 안쪽을 가리켜도 함께 없어진다
            lines.append("같은 폴더를 가리키는 주인 기록이 또 있다(%s)" % other)
    for w in scan.items:
        there, seen = scan.ancestry(w["path"])
        if there and me in seen:
            lines.append("안에 등록된 워크트리가 있다(%s)" % w["path"])
    return lines


def tmp_reason(scan: Scan, name: str, tmp: str) -> Optional[str]:
    """주인 기록 name 의 짝 임시 폴더 tmp 를 남기는 까닭. None 이면 지워도 된다. 워크트리와 만든 세션은 보지 않는다 — 부르는
    쪽이 본다. 자리와 링크에 더해, 다른 주인 기록 · 보이는 세션 · 등록된 워크트리가 그 안을 가리키지 않아야 한다."""
    return workspace._one_line(" · ".join(_look(("폴더를", lambda: _tmp_lines(scan, name, tmp))))) or None


def _remove_tmp(scan: Scan, name: str, tmp: str, log: "Log") -> Optional[str]:
    """짝 임시 폴더를 지운다. 지우지 못한 까닭, 지웠으면 None. 자리는 지우기 바로 앞에서 한 번 더 본다 — 남는 틈은 그 읽기에서
    지우기 시작까지다."""
    why = tmp_reason(scan, name, tmp)
    if why:
        return why
    at, why = _tmp_place(scan, tmp)
    if at is None:
        return why
    log.began = True
    gc_common.safe_rmtree(at, os.path.dirname(at))
    return "끝까지 지우지 못했다 — 폴더가 남아 있다" if _there(at) else None   # safe_rmtree 는 지우기 실패를 알리지 않는다


def _reported_pair_lines(scan: Scan, name: Optional[str], with_tmp: bool) -> List[str]:
    """최종 보고를 받은 담당자의 짝 임시 폴더 때문에 그의 것을 모두 남기는 까닭들. with_tmp 가 거짓이면 폴더는 어차피 남으므로 그
    안에서 도는 세션만 본다."""
    if scan.records is None:
        return ["주인 기록을 읽지 못했다(%s)" % scan._records_why]
    tmp = scan.records.get(name, {}).get("tmp")
    if not tmp or os.path.isabs(tmp) and _missing(tmp):
        return []
    if with_tmp:
        why = tmp_reason(scan, name, tmp)
        lines = [why] if why else []
    else:
        lines = _session_lines(scan, tmp) if os.path.isabs(tmp) else ["적힌 경로가 절대경로가 아니다"]
    return ["짝 임시 폴더 %s: %s" % (tmp, line) for line in lines]


def is_gone(path: str) -> bool:
    """절대경로에 아무것도 없는 것이 확인됐나. 확인하지 못하면 거짓이다 — 지운 것으로 읽지 않는다."""
    try:
        return os.path.isabs(path) and _missing(path)
    except (Fail, OSError):
        return False


def _missing(path: str) -> bool:
    """경로에 아무것도 없나. 가는 길의 링크가 끊겨 있으면(떨어진 디스크 등) 없는 것인지 알 수 없으므로 Fail."""
    if _there(path):
        return False
    up = os.path.dirname(path)
    while not _there(up):
        up = os.path.dirname(up)
    if identity(up) is None:
        raise Fail(2, "가는 길의 링크가 끊겨 있다: %s" % up)
    return True


def _pair_lines(scan: Scan, name: str, record: dict, by_record: bool, with_tmp: bool) -> List[str]:
    """있는 짝 임시 폴더를 남기는 까닭들. 비어 있으면 지워도 된다. by_record(판정한 워크트리도 받은 보고도 없다)면 qg 담당자의
    것이고 만든 세션이 끝났는지를 기록으로 본다."""
    if not with_tmp:
        return ["워크트리와 함께 지우지 않기로 했다"]
    lines = []
    if by_record:
        lines = _creator_lines(None, record.get("pid"))
        if record.get("purpose") != QG_WORK:
            return ["qg 담당자의 것이 아니다(목적: %s)" % _purpose(record)] + lines
    why = tmp_reason(scan, name, record["tmp"])
    return lines + ([why] if why else [])


# ── 주인 기록 ────────────────────────────────────────────────────────────────

def _registered(scan: Scan, name: str) -> bool:
    """git 관리 폴더가 있나 — 워크트리의 폴더가 없어도(떨어진 디스크 등) 등록은 남는다. 확인하지 못하면 OSError."""
    return _there(os.path.join(scan.common, "worktrees", name))


def _record_now(scan: Scan, name: str, record: dict) -> Tuple[bool, str]:
    """(주인 기록이 판정한 그대로 있나, 남기는 까닭) — 기록을 지금 다시 읽는다. (거짓, "") 이면 다른 쪽이 먼저 거둔 것이다."""
    rc, records, why = workspace._owner_records(scan.common)
    if rc != workspace.OK:
        return False, "주인 기록을 다시 읽지 못했다(%s)" % why
    if _registered(scan, name):
        return False, "이 이름으로 등록된 워크트리가 있다"   # 다시 만들었거나 다른 자리로 옮겼다
    if name not in records:
        return False, ""
    return (True, "") if records[name] == record else (False, "판정하는 사이 주인 기록이 바뀌었다")


def _left_lines(scan: Scan, name: str) -> List[str]:
    """등록된 워크트리들의 하니스 워크트리 폴더 바로 아래에 그 이름의 등록되지 않은 폴더가 있나 — git 이 지우다 만 것이다. git 은
    겹친 이름에 숫자를 붙여 등록하므로 끝의 숫자를 뗀 이름의 폴더도 본다."""
    folders = [name[:n] for n in range(len(name), 0, -1) if workspace._is_candidate(name, name[:n])]
    spots = [os.path.join(w["path"], repo_defaults.WORKTREE_HOME, folder) for w in scan.items for folder in folders]
    return ["git 등록 없이 폴더만 남아 있다(%s)" % at for at in spots
            if _there(at) and not any(same_folder(at, w["path"]) for w in scan.items)]


def _clear_pair(scan: Scan, name: str, record: dict, log: Log, by_record: bool, with_tmp: bool,
                dry_run: bool) -> List[str]:
    """짝 임시 폴더를 지운다. 남기는 까닭들을 낸다 — 짝이 없어도 비어 있다. 까닭이 있어도 그 폴더가 이미 없으면 다른 쪽이 먼저
    지운 것이라 남긴 것이 아니다."""
    tmp = record.get("tmp")
    def gone():
        return os.path.isabs(tmp) and _missing(tmp)
    if not tmp or gone():
        return []
    why = _pair_lines(scan, name, record, by_record, with_tmp)
    if not why and not dry_run:
        why = _remove_judged(scan, name, record, log)
    if why:
        return [] if gone() else why
    log.do("%s — 임시 폴더 %s" % ("지울 것" if dry_run else "지움", tmp))
    return []


def _remove_judged(scan: Scan, name: str, record: dict, log: Log) -> List[str]:
    """판정을 마친 짝을, 세션 · 기록 · 워크트리를 다시 읽고 다시 본 뒤 지운다. 지우지 못한 까닭을 낸다."""
    last = scan.fresh(with_sessions=True)
    same, why = _record_now(last, name, record)
    if not same:
        return [why or "주인 기록이 먼저 없어져 이 폴더를 가리키는 것이 없다"]
    if last.left() <= 0:
        return ["정리에 쓸 시간이 다해 지우지 않았다"]
    why = _remove_tmp(last, name, record["tmp"], log)
    return [why] if why else []


def _clear_record(scan: Scan, name: str, record: dict, log: Log, alone: bool, dry_run: bool) -> List[str]:
    if alone or not dry_run:   # --dry-run 이면 함께 지울 워크트리는 아직 등록돼 있다
        same, why = _record_now(scan, name, record)
        if not same:
            return [why] if why else []
    if not dry_run:
        log.began = True
        rc, why = workspace.disown_name(name, scan.main)
        if rc != workspace.OK:
            return [why]
    if alone:   # 워크트리와 함께 거둔 기록은 따로 알리지 않는다
        log.do("%s — %s" % ("뺄 기록" if dry_run else "기록 뺌", name))
    return []


def _finish(scan: Scan, name: str, record: dict, log: Log, path: Optional[str] = None, reported: bool = False,
            with_tmp: bool = True, dry_run: bool = False) -> None:
    """워크트리가 없어진 뒤 짝 임시 폴더, 주인 기록의 차례로 거둔다. 앞의 것이 남으면 기록도 남긴다 — 그것을 가리키는 하나뿐인
    실마리다. path 는 방금 지운 워크트리의 자리이고, None 이면 워크트리가 먼저 사라진 것이다. scan 은 그것을 판정할 때 읽은
    것이다."""
    log.names.add(name)
    alone = path is None
    label = "주인 기록" if alone else "워크트리는 지웠고 주인 기록은 남았다"
    for about, what, step in (
            (label, name, lambda: _left_lines(scan, name)),
            ("짝 임시 폴더", record.get("tmp"), lambda: _clear_pair(
                scan, name, record, log, alone and not reported, with_tmp, dry_run)),
            (label, path or name, lambda: _clear_record(scan, name, record, log, alone, dry_run))):
        why = _look(("남은 것을", step))
        if why:
            log.keep("%s: %s" % (about, " · ".join(why)), what)
            return


def _finish_leftovers(scan: Scan, log: Log, dry_run: bool) -> None:
    """워크트리가 이미 없는 주인 기록들을 거둔다. 이번에 다룬 이름은 다시 보지 않는다."""
    if scan.records is None:
        log.keep("주인 기록을 읽지 못했다(%s)" % scan._records_why, scan.common)
        return
    alone, now = [], None
    for name in sorted(set(scan.records) - log.names):
        if not workspace.valid_admin_name(name):
            log.keep("주인 기록의 이름이 워크트리 이름의 꼴이 아니다", name)
            continue
        try:
            if not _registered(scan, name):
                alone.append(name)
        except OSError as exc:
            log.keep("워크트리가 없는 주인 기록인지 확인하지 못했다(%s)" % exc, name)
    for name in alone:
        try:
            if scan.left() <= 0:
                log.keep("워크트리가 없는 주인 기록: 정리에 쓸 시간이 다해 보지 않았다", name)
                continue
            now = now or scan.fresh()
            if now.records is None:
                log.keep("주인 기록을 다시 읽지 못했다(%s)" % now._records_why, name)
            else:
                _finish(now, name, now.records.get(name, scan.records[name]), log, dry_run=dry_run)
        except Exception as exc:   # 하나의 실패가 나머지와 부르는 쪽을 막지 않는다
            log.keep("워크트리가 없는 주인 기록: 오류가 나 멈췄다(%s: %s)" % (type(exc).__name__, exc), name)


def _inner_first(scan: Scan, w: dict) -> List[str]:
    """w 를 지울 때 함께 지울 것들의 경로 — 지우는 차례대로."""
    return [p for i in scan.inner(w["path"]) for p in _inner_first(scan, i)] + [w["path"]]


def _plan(scan: Scan, w: dict, log: Log) -> None:
    """--dry-run — w 를 지울 때 함께 지울 것을 지우는 차례대로 적는다."""
    for path in _inner_first(scan, w):
        if path not in log.gone:
            log.gone.add(path)
            log.do("지울 것 — %s" % path)
            name = scan.name(path)
            _finish(scan, name, scan.records[name], log, path, dry_run=True)


def _take_or_say(scan: Scan, w: dict, log: Log, **options) -> bool:
    """w 를 거둔다. 남으면 까닭을 log 에 적고 거짓 — 오류도 까닭이다. 하나의 실패가 나머지와 부르는 쪽을 막지 않는다."""
    try:
        reasons = _take(scan, w, log, **options)
    except Exception as exc:
        reasons = ["오류가 나 멈췄다(%s: %s)" % (type(exc).__name__, exc)]
    if reasons:
        log.keep(" · ".join(reasons), w["path"])
    return not reasons


def remove(scan: Scan, w: dict, reported: bool = False, abandon: bool = False,
           with_tmp: bool = True, log: Optional[Log] = None) -> Tuple[bool, List[str]]:
    """워크트리 w 를 다시 판정하고 지운다 — 안쪽 워크트리, w, 짝 임시 폴더, 주인 기록의 차례다. (w 가 없어졌나, 알릴 줄들).
    reported · abandon 은 `agent_reasons` 와 같다. with_tmp 가 거짓이면 짝 임시 폴더와 그것을 가리키는 기록을 남긴다.
    log 를 주면 부르는 쪽이 `log.began` 으로 남긴 것(아무것도 지우지 않았다)과 지우다 만 것을 가린다."""
    log = Log() if log is None else log
    done = _take_or_say(scan, w, log, reported=reported, abandon=abandon, with_tmp=with_tmp)
    return done, log.lines()


def reported_reasons(scan: Scan, w: dict, abandon: bool = False, with_tmp: bool = True) -> List[str]:
    """최종 보고를 받은 담당자의 것을 통째로 남기는 까닭들 — 그의 agent 워크트리 w 와 짝 임시 폴더를 함께 본다. 비어 있으면
    `remove(scan, w, reported=True, …)` 로 거둬도 된다."""
    if not AGENT_FOLDER.fullmatch(os.path.basename(w["path"])):
        return ["agent 워크트리가 아니다(브랜치: %s)" % w["branch"]]
    return _reasons(scan, w, True, abandon) + _look(
        ("짝 임시 폴더를", lambda: _reported_pair_lines(scan, scan.name(w["path"]), with_tmp)))


def left_reasons(scan: Scan, name: str, with_tmp: bool = True) -> List[str]:
    """최종 보고를 받은 담당자의 워크트리가 이미 없을 때, 그의 주인 기록 name 과 짝 임시 폴더를 남기는 까닭들."""
    def registered():
        return ["이 이름으로 등록된 워크트리가 있다"] if _registered(scan, name) else []
    return _look(("워크트리가 없는지", registered), ("남은 폴더를", lambda: _left_lines(scan, name)),
                 ("짝 임시 폴더를", lambda: _reported_pair_lines(scan, name, with_tmp)))


def remove_left(scan: Scan, name: str, with_tmp: bool = True, log: Optional[Log] = None) -> List[str]:
    """워크트리가 이미 없는 담당자의 짝 임시 폴더와 주인 기록을 거둔다 — 부르는 쪽이 그의 최종 보고를 받았다. 알릴 줄들을 낸다.
    log 는 `remove` 와 같다 — 이름마다 새것을 준다."""
    log = Log() if log is None else log
    try:
        now = scan.fresh()
        if now.records is None:
            log.keep("주인 기록을 다시 읽지 못했다(%s)" % now._records_why, name)
        elif name in now.records:
            _finish(now, name, now.records[name], log, reported=True, with_tmp=with_tmp)
    except Exception as exc:
        log.keep("오류가 나 멈췄다(%s: %s)" % (type(exc).__name__, exc), name)
    return log.lines()


def sweep(root, dry_run: bool = False, budget_s: float = BUDGET_S, tell: Optional[Callable[[str], None]] = None) -> List[str]:
    """거둔 것과 남긴 것을 한 줄씩 — 거둔 것이 앞이고, tell 이 받는 줄과 차례가 같다. 레포를 읽지 못하면 Fail."""
    scan, log = Scan(root, budget_s), Log(tell)
    listed = {w["path"] for w in scan.items}
    for w in scan.copies() + scan.agents():
        if w["path"] in log.gone:
            continue   # 바깥 것과 함께 다뤘다
        try:
            reasons = _reasons(scan, w)
            if not reasons and dry_run:
                _plan(scan, w, log)
        except Exception as exc:
            reasons = ["오류가 나 멈췄다(%s: %s)" % (type(exc).__name__, exc)]
        if reasons and not _gone(scan, w["path"]):   # 판정하는 사이 다른 쪽이 지웠으면 남은 것이 아니다
            log.keep(" · ".join(reasons), w["path"])
        elif not dry_run:
            _take_or_say(scan, w, log)
            scan.forget(log.gone)
    _finish_leftovers(scan, log, dry_run)
    # 다른 쪽이 지우는 중인 워크트리는 파일이 바뀐 것으로 보여 남겼을 수 있다 — 그새 다 지웠으면 남은 것이 아니다.
    # 이 정리가 지운 것(log.gone)의 줄은 워크트리가 아니라 남은 기록의 이야기라 그대로 둔다
    log.drop(lambda what: what in listed - log.gone and _gone(scan, what))
    return log.lines() or ["거둘 것 없음"]


class Told:
    """거둔 것의 줄을 그 자리에서 낸다 — 도중에 끊겨도 이미 지운 것이 보인다. 낸 줄의 수를 센다."""

    def __init__(self):
        self.count = 0
        self.open = True

    def __call__(self, line: str) -> None:
        if self.open:
            try:
                print(line, flush=True)
                self.count += 1
            except OSError:   # 읽는 쪽이 없어졌다 — 지우던 것은 끝까지 간다. 못 낸 줄은 끝에서 한 번 더 내 본다
                self.open = False


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="reclaim.py", description="끝난 qg 담당자의 워크트리와 qg 코드 사본을 가려 거둔다")
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("sweep", help="조건이 모두 맞는 것만 지우고, 나머지는 까닭과 함께 「남김」 으로 낸다")
    p.add_argument("--repo", default=".", help="레포 안의 경로(없으면 지금 폴더)")
    p.add_argument("--dry-run", action="store_true", help="지우지 않고 지울 것만 낸다")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):   # 지운 뒤에 글자를 못 내 죽지 않게
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    told = Told()
    try:
        lines = sweep(a.repo, a.dry_run, tell=told)
    except Exception as exc:   # 워크트리 하나의 실패는 sweep 이 까닭으로 낸다 — 여기 오는 것은 레포를 읽지 못한 것이다
        why = str(exc) if isinstance(exc, Fail) else "레포를 읽지 못했다(%s: %s)" % (type(exc).__name__, exc)
        print("거두지 않았다 — %s" % workspace._one_line(why), file=sys.stderr)
        return 4
    if lines[told.count:]:
        print("\n".join(lines[told.count:]))
    return 0


if __name__ == "__main__":
    sys.exit(main())
