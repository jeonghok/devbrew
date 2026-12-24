"""reclaim.py — worktree 를 지워도 되는지 보고, 끝난 qg 담당자의 것을 거둔다.

등록된 worktree 목록(`worktrees`), 잠금 판정(`agent_lock_owner` · `pid_alive` · `may_unlock`), 지우면 잃는 것
(`dirty_lines` · `unreachable_head_lines`, 중첩 worktree 폴더 줄은 `is_nested_folder_line`)를 보는 함수들은 지우지 않고,
확인하지 못하면 `Fail`(종료 코드 `rc`)을 낸다. spec-distill · quality-gates 가 `scripts/reclaim.py` 심볼릭 링크로
싣는다.

명령줄: `reclaim.py sweep [--repo <경로>] [--dry-run]` — `agent_reasons` 의 조건을 모두 본 워크트리만 지운다.
  `지움 — <경로>` · `지울 것 — <경로>`(--dry-run) · `남김 — <까닭>: <경로>` · `남김 <n>개 — <까닭>: <경로>, <경로>` ·
  `거둘 것 없음` 을 한 줄씩 낸다. --dry-run 은 아무것도 바꾸지 않는다. 브랜치는 지우지 않는다.
  종료 코드: 0 = 끝남(남긴 것이 있어도) · 4 = 레포를 읽지 못했다.
"""
from __future__ import annotations

import argparse
import os
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path
from typing import Callable, List, Optional, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))   # 링크를 풀지 않는다 — 배포된 자리의 형제를 읽는다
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


def worktrees(root, timeout=None) -> list:
    rc, out, err = git(root, "worktree", "list", "--porcelain", timeout=timeout)
    if rc:
        raise Fail(3, "worktree 목록을 읽지 못했다: %s" % err)
    items, cur = [], None
    for line in out.splitlines() + [""]:
        if line.startswith("worktree "):
            cur = {"path": str(Path(line[len("worktree "):]).resolve()), "branch": "detached", "head": "", "locked": None,
                   "detached": False}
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


def sdd_lines(path: Path) -> list:
    """비지 않은 실행 방식 작업 폴더(SDD 원장 등 git 밖 기록)면 한 줄."""
    work = path / repo_defaults.SDD_WORKSPACE
    if work.is_dir() and any(work.iterdir()):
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


# ── 거두기(sweep) ────────────────────────────────────────────────────────────
# 끝난 qg 담당자의 워크트리를 조건이 모두 맞을 때만 지운다. 확인하지 못한 것은 어긋난 것과 같다 — 까닭과 함께 남긴다.

QG_WORK = "qg 리뷰"   # qg 담당자의 주인 기록에 적힌 목적
QG_RESULTS = ".claude/quality-gates/"   # qg 가 세션마다 결과 폴더를 두는 자리
KEEP_FILE = "devbrew-keep.txt"          # 멈춘 담당자가 워크트리 꼭대기에 두는 표시
RESULT_MD = "result.md"
RESULT_FILES = (RESULT_MD, "findings-pre-merge.yaml", "differential.yaml")
VERDICT_HEAD = "## 판정"                 # RESULT_MD 에 이 줄이 있어야 결과다
ARCHIVED = "archived"                  # 결과를 옮긴 뒤 그 폴더에 두는 거둠 표시
BUDGET_S = 60.0    # 거두기 전체에 쓰는 시간(초)
COMMAND_S = 20.0   # 읽는 git 명령 하나의 시간 제한
REMOVE_S = 60.0    # 지우는 명령의 시간 제한 — 남은 시간으로 자르지 않는다. 중간에 끊으면 반쯤 지운 폴더가 남는다

_AGENT_FOLDER = re.compile(r"agent-[0-9a-f]+", re.ASCII)


class Scan:
    """레포 하나를 읽은 것 — 워크트리 목록 · 주인 기록. 레포를 읽지 못하면 Fail."""

    def __init__(self, root, budget_s=BUDGET_S):
        self.root = str(root)
        self.deadline = time.monotonic() + budget_s
        rc, common, why = workspace._repo_common(os.path.abspath(self.root))
        if rc != workspace.OK:
            raise Fail(4, "레포를 읽지 못했다: %s" % why)
        self.common = common
        self.items = worktrees(self.root, timeout=COMMAND_S)
        if not self.items:
            raise Fail(4, "worktree 목록이 비었다")
        self.main = self.items[0]["path"]
        rc, records, self._records_why = workspace._owner_records(common)
        self.records = records if rc == workspace.OK else None
        self._names, self._by_path, unread, self._names_why = workspace._admin_dirs(common)
        self._unread_why = "; ".join("%s: %s" % kv for kv in sorted(unread.items()))
        self._sessions = None   # type: Optional[Tuple[Optional[list], str]]
        self._ancestry = {}   # type: dict

    def left(self) -> float:
        return self.deadline - time.monotonic()

    def fresh(self) -> "Scan":
        """지금 다시 읽은 것. 남은 시간은 이어받는다."""
        return Scan(self.root, self.left())

    def git(self, cwd, *args):
        """잠금 파일을 만들지 않는 읽기용 git. 시간이 다했으면 돌리지 않고 Fail."""
        left = self.left()
        if left <= 0:
            raise Fail(2, "정리에 쓸 시간이 다했다")
        return git(cwd, "--no-optional-locks", *args, timeout=min(COMMAND_S, left))

    def agents(self) -> list:
        """거둘 자리에 있는 워크트리 — 메인 체크아웃의 하니스 워크트리 폴더 바로 아래 `agent-<번호>` 뿐이다."""
        home = os.path.join(self.main, repo_defaults.WORKTREE_HOME).rstrip("/")
        _identity(home)   # 이 폴더를 확인하지 못하면 여기서 멈춘다
        found = []
        for w in self.items[1:]:
            try:
                if _AGENT_FOLDER.fullmatch(os.path.basename(w["path"])) and _same_folder(os.path.dirname(w["path"]), home):
                    found.append(w)
            except OSError:
                continue   # home 은 확인됐는데 이 부모는 확인되지 않는다 — home 이 아니다
        return found

    def name(self, path) -> Optional[str]:
        """그 워크트리의 git 관리 이름. 같은 폴더를 가리키는 이름이 하나로 정해지지 않으면 None."""
        if path in self._by_path:
            return self._by_path[path]
        names = [n for p, n in self._by_path.items() if _same_folder(p, path)]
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

def _identity(path) -> Optional[Tuple[int, int]]:
    """그 경로에 있는 것의 신원. 없으면 None, 확인하지 못하면 OSError."""
    try:
        st = os.stat(path)
    except (FileNotFoundError, NotADirectoryError):
        return None
    return st.st_dev, st.st_ino


def _here(path) -> Tuple[int, int]:
    """있어야 하는 폴더의 신원 — 그새 없어졌으면 아무것도 견줄 수 없으므로 Fail."""
    found = _identity(path)
    if found is None:
        raise Fail(2, "폴더가 없어졌다")
    return found


def _same_folder(a, b) -> bool:
    """같은 폴더인가. 둘 다 없으면 견줄 신원이 없어 글자로 본다."""
    one, two = _identity(a), _identity(b)
    return str(a) == str(b) if one is None and two is None else one == two


def _find(items: list, path) -> Optional[dict]:
    """path 로 등록된 워크트리. 표기가 바뀌어 등록됐어도 같은 폴더면 찾는다."""
    return next((i for i in items if i["path"] == path), None) or next(
        (i for i in items if _same_folder(i["path"], path)), None)


def _ancestry(path) -> Tuple[bool, list]:
    """(path 가 있나, path 부터 맨 위까지 있는 폴더들의 신원). path 가 지워졌어도 남아 있는 조상으로 어디 안이었는지 안다."""
    at, seen = os.path.realpath(path), []
    there = _identity(at) is not None
    while True:
        found = _identity(at)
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


def _creator_lines(lock_pid: Optional[int], recorded: Optional[str]) -> List[str]:
    """만든 세션이 끝났나 — 잠금과 주인 기록의 프로세스 번호 가운데 아는 것이 모두 죽었을 때만 빈 목록이다.
    세션을 다시 열어 기록의 번호를 고친 뒤에도 옛 잠금이 남을 수 있어 둘 다 본다."""
    pids = [] if lock_pid is None else [lock_pid]
    if recorded and recorded.isascii() and recorded.isdigit():
        pids.append(int(recorded))
    if not pids:
        return ["만든 세션이 끝났는지 모른다(프로세스 번호가 없다)"]
    for pid in pids:
        try:
            if pid_alive(pid):
                return ["만든 세션이 살아 있다(pid %d)" % pid]
        except (OSError, OverflowError) as exc:
            return ["만든 세션이 끝났는지 확인하지 못했다(pid %d: %s)" % (pid, exc)]
    return []


def _session_lines(scan: Scan, path: str) -> List[str]:
    found, why = scan.sessions()
    if found is None:
        return ["보이는 세션을 확인하지 못했다(%s)" % why]
    me = _here(path)
    inside = [who for who, cwd in found if me in scan.ancestry(cwd)[1]]
    return ["안에서 도는 세션이 있다(%s)" % ", ".join(dict.fromkeys(inside))] if inside else []


def _nested_lines(scan: Scan, path: str) -> List[str]:
    """이 워크트리 안에 등록된 다른 워크트리. 폴더가 이미 없는 것도 등록이 남아 있으면 센다."""
    me, lines = _here(path), []
    for other in (i["path"] for i in scan.items if i["path"] != path):
        there, seen = scan.ancestry(other)
        if there and seen[0] == me:
            lines.append("같은 폴더가 다른 표기로 두 번 등록돼 있다(%s)" % other)
        elif me in seen:
            lines.append("안쪽 워크트리가 있다(%s%s)" % (other, "" if there else " — 폴더가 없고 등록만 남았다"))
    return lines


def _look(*asks) -> List[str]:
    """(무엇을, 까닭들을 내는 함수)마다 까닭을 모은다. 확인하지 못한 것도 까닭 한 줄이다."""
    lines = []
    for what, ask in asks:
        try:
            lines += ask()
        except (Fail, OSError, ValueError) as exc:
            lines.append("%s 확인하지 못했다(%s)" % (what, exc))
    return lines


def uncollected_lines(path) -> List[str]:
    """담당자가 남긴 표시(KEEP_FILE)와 거두지 않은 qg 결과. 상태를 읽지 못하면 그 사실이 한 줄이다."""
    return _look(("남김 표시를", lambda: _keep_lines(path))) + _uncollected_results(path)


def _uncollected_results(path) -> List[str]:
    return _look(("qg 결과를", lambda: _result_lines(path)))


def _keep_lines(path) -> List[str]:
    """담당자가 남겨 둔 표시. git 의 무시 규칙과 따로 직접 본다."""
    return ["남기라는 표시 %s 가 있다" % KEEP_FILE] if _there(os.path.join(path, KEEP_FILE)) else []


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
    if rc:
        raise Fail(2, "git status: %s" % workspace._one_line(err))
    # 추적되지 않는 KEEP_FILE 은 세지 않는다 — _keep_lines 가 본다
    files = [l[3:] for l in out.splitlines() if l.strip() and l != "?? " + KEEP_FILE]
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
    if rc:
        raise Fail(2, "git for-each-ref: %s" % workspace._one_line(err))
    for line in out.splitlines():
        ref, _, alias = line.partition(" ")
        kind, _, name = ref[len("refs/"):].partition("/")
        mine = name in own or (kind == "remotes" and any(name.endswith("/" + o) for o in own))
        if not alias and not mine:
            return True
    return False


def _commit_lines(scan: Scan, w: dict, own: frozenset) -> List[str]:
    if held_by_branch(scan, w["head"], own):
        return []
    return ["다른 브랜치에 없는 커밋이 있다(%s)" % w["head"][:12]]


def agent_reasons(scan: Scan, w: dict, reported: bool = False, abandon: bool = False) -> List[str]:
    """agent 워크트리를 남기는 까닭들. 빈 목록이면 지워도 된다. reported(리더가 최종 보고를 받았다)면 목적과 만든 세션이
    끝났는지를 보지 않고, abandon(이어 부르지 않기로 했다)이면 KEEP_FILE 하나를 세지 않는다."""
    path = w["path"]
    if scan.left() <= 0:
        return ["정리에 쓸 시간이 다해 보지 않았다"]
    try:
        if not _there(path):
            return ["폴더가 없고 git 등록만 남았다"]
    except OSError as exc:
        return ["폴더를 확인하지 못했다(%s)" % exc]
    owner = scan.owner(path)
    if owner["state"] == "none":
        return ["주인 기록이 없다"]
    if owner["state"] == "stale":
        return ["주인 기록이 이 워크트리보다 오래됐다"]
    if owner["state"] != "known" or owner["reason"]:   # 기록은 있으나 오래됐는지 가리지 못한 것도 여기다
        return ["주인 기록을 확인하지 못했다(%s)" % owner["reason"]]
    if not reported and owner["purpose"] != QG_WORK:
        return ["qg 담당자의 것이 아니다(목적: %s)" % (owner["purpose"] or "빈 칸")]
    reasons = []
    own = "worktree-" + os.path.basename(path)   # Claude Code 가 이 워크트리에 만든 브랜치
    lock_pid = agent_lock_owner(w["locked"]) if w["locked"] is not None else None
    if w["locked"] is not None and lock_pid is None:
        reasons.append("Claude agent 잠금이 아니다(%s)" % (w["locked"] or "사유 없음"))
    if not reported:
        reasons += _creator_lines(lock_pid, owner["pid"])
    if not w["detached"] and w["branch"] != own:
        reasons.append("다른 일의 브랜치 %s 에 서 있다" % w["branch"])
    reasons += _look(
        ("안쪽 워크트리를", lambda: _nested_lines(scan, path)),
        ("보이는 세션을", lambda: _session_lines(scan, path)),
        ("커밋하지 않은 변경을", lambda: _changed_lines(scan, path)),
        ("커밋이 다른 브랜치에도 있는지", lambda: _commit_lines(scan, w, frozenset([own]))),
        ("실행 방식 작업 폴더를", lambda: sdd_lines(Path(path))),
    )
    return reasons + (_uncollected_results(path) if abandon else uncollected_lines(path))


def _unlock(scan: Scan, path: str, name: str) -> Optional[str]:
    """죽은 Claude agent 의 잠금을 푼다. 풀지 못한 까닭, 풀었거나 이미 없으면 None. 판정하는 사이 다른 잠금으로
    바뀌었을 수 있어 잠금 파일을 바로 앞에서 다시 읽는다."""
    try:
        with open(os.path.join(scan.common, "worktrees", name, "locked"), encoding="utf-8", errors="replace") as fh:
            pid = agent_lock_owner(fh.read().strip())
    except FileNotFoundError:
        return None
    if pid is None or pid_alive(pid):
        return "지우기 직전에 다른 잠금이 걸렸다"
    rc, _out, err = scan.git(scan.main, "worktree", "unlock", path)
    return "잠금을 풀지 못했다(%s)" % workspace._one_line(err) if rc else None


def _what_is_left(scan: Scan, path: str, unlocked: bool) -> Optional[str]:
    """지우기가 끝까지 가지 못한 뒤 실제로 남은 것. 등록도 폴더도 없으면 None. git 은 폴더를 다 지우지 못해도 등록은 지운다."""
    try:
        there = _there(path)
        listed = _find(worktrees(scan.root, timeout=COMMAND_S), path) is not None
    except (Fail, OSError, RuntimeError) as exc:
        return "무엇이 남았는지 확인하지 못했다(%s)" % exc
    if not listed:
        return "git 등록은 없어지고 폴더만 남았다" if there else None
    note = " — 죽은 agent 의 잠금은 풀린 채다" if unlocked else ""
    return ("git 등록과 폴더가 남아 있다" if there else "폴더는 없어지고 git 등록만 남았다") + note


def _take(scan: Scan, w: dict) -> Tuple[bool, List[str]]:
    """지우기 직전에 다시 읽고 다시 판정한 뒤 지운다. (지웠나, 알릴 까닭들). 다른 쪽이 먼저 지웠으면 (False, []).
    끝까지 지우지 못했으면 주인 기록을 남긴다 — 등록이 없어진 폴더를 다음에 찾을 실마리다."""
    now = scan.fresh()
    cur = _find(now.items, w["path"])
    if cur is None:
        return False, []
    path = cur["path"]
    reasons = agent_reasons(now, cur)
    if reasons:
        return False, reasons
    name = now.name(path)
    why = _unlock(now, path, name) if cur["locked"] is not None else None
    if why:
        return False, [why]
    cut = False
    try:
        rc, _out, err = git(now.main, "worktree", "remove", path, timeout=REMOVE_S)
    except Fail as exc:
        cut, rc, err = True, exc.rc, "%s, 일부만 지워졌을 수 있다" % exc
    left = _what_is_left(now, path, cur["locked"] is not None) if rc else None
    if rc and left is None and not cut:
        return False, []   # 다른 쪽이 먼저 지웠다
    if left is not None:
        return False, ["끝까지 지우지 못했다(%s) — %s" % (workspace._one_line(err), left)]
    rc, why = workspace.disown_name(name, now.main)
    return True, [] if rc == workspace.OK else ["워크트리는 지웠고 주인 기록은 지우지 못했다(%s)" % why]


def sweep(root, dry_run: bool = False, budget_s: float = BUDGET_S) -> List[str]:
    """거둔 것과 남긴 것을 한 줄씩. 까닭이 같은 남김은 한 줄로 묶는다. 레포를 읽지 못하면 Fail."""
    scan = Scan(root, budget_s)
    lines, kept = [], {}
    for w in scan.agents():
        gone = False
        try:
            reasons = agent_reasons(scan, w)
            if not reasons and dry_run:
                lines.append("지울 것 — %s" % w["path"])
            elif not reasons:
                gone, reasons = _take(scan, w)
        except Exception as exc:   # 하나의 실패가 나머지와 부르는 쪽을 막지 않는다
            reasons = ["오류가 나 멈췄다(%s: %s)" % (type(exc).__name__, exc)]
        if gone:
            lines.append("지움 — %s" % w["path"])
        if reasons:
            kept.setdefault(" · ".join(reasons), []).append(w["path"])
    for why, paths in kept.items():
        count = " %d개" % len(paths) if len(paths) > 1 else ""
        lines.append("남김%s — %s: %s" % (count, why, ", ".join(paths)))
    return lines or ["거둘 것 없음"]


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(prog="reclaim.py", description="끝난 qg 담당자의 워크트리를 가려 거둔다")
    sub = ap.add_subparsers(dest="command", required=True)
    p = sub.add_parser("sweep", help="조건이 모두 맞는 것만 지우고, 나머지는 까닭과 함께 「남김」 으로 낸다")
    p.add_argument("--repo", default=".", help="레포 안의 경로(없으면 지금 폴더)")
    p.add_argument("--dry-run", action="store_true", help="지우지 않고 지울 것만 낸다")
    a = ap.parse_args(argv)
    if hasattr(sys.stdout, "reconfigure"):   # 지운 뒤에 글자를 못 내 죽지 않게
        sys.stdout.reconfigure(encoding="utf-8", errors="backslashreplace")
    try:
        lines = sweep(a.repo, a.dry_run)
    except Exception as exc:   # 워크트리 하나의 실패는 sweep 이 까닭으로 낸다 — 여기 오는 것은 레포를 읽지 못한 것이다
        why = str(exc) if isinstance(exc, Fail) else "레포를 읽지 못했다(%s: %s)" % (type(exc).__name__, exc)
        print("거두지 않았다 — %s" % why, file=sys.stderr)
        return 4
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
