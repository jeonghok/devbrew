"""이 세션의 qg 결과에 판정이나 게시 기록이 없거나 문서 비평에 끝 표시가 없으면 압축 직후 모델에게 그 경로를 알린다.

파일은 읽기만 하고, 알림에는 경로와 확인한 사실만 싣는다(파일의 내용은 싣지 않는다)."""
from __future__ import annotations

import errno
import os
import re
import shutil
import stat
import subprocess

QG, CRITIQUE = "qg", "문서 비평"
SESSION_PATTERN = re.compile(r"^[A-Za-z0-9_-]{8,}$")
VERDICT_LINE = "## 판정"   # quality-pipeline 이 판정을 적을 때 쓰는 제목 줄. 줄 전체가 같아야 한다
# 경로는 알림 한 줄에 그대로 실린다. 루트는 막을 글자를, 그 아래는 받을 글자를 적는다.
SAFE_REL = re.compile(r"[\w./ -]+")
UNSAFE_ROOT_CHARS = frozenset("'\x7f") | {chr(code) for code in range(0x20)}
GIT_SECONDS = 5
HEAD = "[quality-gates] 압축 직후 확인 — "
HEADER = re.compile(r"---\n(.*?)\n---\n", re.S)
# 문서 비평은 쓰지 않고 qg 만 세션 폴더 바로 아래에 쓰는 파일
QG_ONLY = re.compile(r"review-tree\.txt|intent\.md|run-tmp\.txt|review-i[0-9]+\..+")
CRITIQUE_UNKNOWN = ". 문서 비평이 있는지도 확인하지 못했다"   # 두 종류가 함께 쓰는 자리를 보지 못했을 때


def _worktree_top(cwd: str) -> str | None:
    """git 이 답한 작업 트리 루트. 답을 얻지 못하면 None."""
    git = shutil.which("git")
    if git is None:
        return None
    try:
        answer = subprocess.run([git, "rev-parse", "--show-toplevel"], cwd=cwd, timeout=GIT_SECONDS,
                                stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL)
    except (OSError, subprocess.TimeoutExpired):
        return None
    top = os.fsdecode(answer.stdout[:-1])   # git 이 붙인 줄바꿈 하나만 뗀다
    return top if answer.returncode == 0 and top else None


def _inside_repo(cwd: str) -> bool:
    """git 에 묻지 않고 본다 — cwd 에서 위로 올라가며 `.git` 을 만나는가."""
    at = os.path.realpath(cwd)
    while not os.path.lexists(os.path.join(at, ".git")):
        above = os.path.dirname(at)
        if above == at:
            return False
        at = above
    return True


def _header_session(text: str) -> str | None:
    """맨 앞 `---` 블록의 `session_id` 값. 따옴표는 벗긴다."""
    header = HEADER.match(text)
    for line in header.group(1).split("\n") if header else ():
        key, _, value = line.partition(":")
        if key == "session_id":
            return value.strip().strip("\"'")
    return None


def _own_result(top: str, session: str) -> str | None:
    """이 세션의 `result.md` 글. 링크를 지나거나, 경로를 알림에 실을 수 없거나, 이 세션의 것이라고 적혀 있지 않으면 None.

    qg 와 문서 비평이 같은 폴더를 쓰므로 두 종류 모두 이 확인을 지난 뒤에만 본다."""
    result = os.path.join(top, ".claude", "quality-gates", session, "result.md")
    if os.path.realpath(result) != result:   # top 아래 어느 마디가 링크다
        return None
    if UNSAFE_ROOT_CHARS.intersection(top) or not SAFE_REL.fullmatch(os.path.relpath(result, top)):
        return None
    try:
        with open(result, encoding="utf-8", newline="") as fh:
            text = fh.read()
    except (FileNotFoundError, NotADirectoryError, UnicodeDecodeError):
        return None
    return text if _header_session(text) == session else None


def _is_there(path: str, is_type) -> bool:
    """path 가 링크가 아니고 그 꼴(`stat.S_IS…`)인가. 권한 같은 다른 오류는 그대로 올린다."""
    try:
        return is_type(os.lstat(path).st_mode)
    except FileNotFoundError:
        return False


def _why(exc: OSError) -> str:
    return errno.errorcode.get(exc.errno, type(exc).__name__)


def find_unfinished(cwd: str, session: str) -> tuple[list[tuple[str, str, str]], list[tuple[str, str]]]:
    """(알릴 것 [(종류 이름, 절대경로, 없는 것)], 확인하지 못한 자리 [(종류 이름, 이유)])."""
    top = _worktree_top(cwd)
    if top is None and _inside_repo(cwd):   # cwd 는 루트가 아닐 수 있다. 거기서 찾으면 없는 것처럼 보인다
        return [], [(QG, "git 으로 작업 트리 루트를 찾지 못했다" + CRITIQUE_UNKNOWN)]
    top = os.path.realpath(top or cwd)
    folder = os.path.join(top, ".claude", "quality-gates", session)
    critique = os.path.join(folder, "artifact-critique")
    try:
        text = _own_result(top, session)
        if text is None:
            return [], []
        has_critique = _is_there(critique, stat.S_ISDIR)
    except OSError as exc:
        return [], [(QG, _why(exc) + CRITIQUE_UNKNOWN)]
    found, unread = [], []
    result = os.path.join(folder, "result.md")
    try:
        if VERDICT_LINE in text.split("\n"):
            # run_publish.sh 는 결과 파일에 게시 절을 쓰면 게시 · 건너뜀 · 실패를 가리지 않고 이 파일을 남긴다.
            # 결과 파일 안의 `## 게시` 글자는 리뷰어가 낸 글일 수 있어 보지 않는다
            if not _is_there(os.path.join(folder, "publish-at.txt"), stat.S_ISREG):
                found.append((QG, result, "`## 판정` 줄은 있는데 게시 기록(publish-at.txt)이 없다"))
        # 비평도 result.md 뼈대를 만든다. 비평 폴더가 있으면 뼈대만으로는 qg 가 돌았는지 모른다
        elif not has_critique or any(QG_ONLY.fullmatch(name) for name in os.listdir(folder)):
            found.append((QG, result, "판정이 없다"))
    except OSError as exc:
        unread.append((QG, _why(exc)))
    try:
        if has_critique and not _is_there(os.path.join(critique, "finished"), stat.S_ISREG):
            found.append((CRITIQUE, critique, "끝 표시(finished)가 없다"))
    except OSError as exc:
        unread.append((CRITIQUE, _why(exc)))
    return found, unread


def notice(payload: dict) -> str | None:
    """`SessionStart`(`compact`) 훅 입력을 받아 모델에게 줄 글을 만든다. 줄 것이 없으면 None."""
    if payload.get("agent_id"):
        return None
    session, cwd = payload.get("session_id"), payload.get("cwd")
    if not (isinstance(session, str) and SESSION_PATTERN.fullmatch(session)):
        return HEAD + "훅 입력의 세션 번호를 읽지 못해 이 세션의 진행 파일을 확인하지 못했다."
    if not (isinstance(cwd, str) and os.path.isdir(cwd)):
        return HEAD + "훅 입력의 작업 폴더를 읽지 못해 이 세션의 진행 파일을 확인하지 못했다."
    found, unread = find_unfinished(cwd, session)
    out = ["- {0}: {1} — {2}".format(kind, path, missing) for kind, path, missing in found]
    out += ["- {0}: 이 자리는 확인하지 못했다 — {1}".format(kind, reason) for kind, reason in unread]
    if not out:
        return None
    if found:
        out.insert(0, HEAD + "이 세션에 끝난 기록이 없는 일이 있다. 지금 실제로 하던 일인지는 확인하지 못했다. "
                             "무엇을 이을지는 읽고 정한다.")
    else:
        out.insert(0, HEAD + "이 세션의 진행 파일을 찾는 자리 가운데 확인하지 못한 곳이 있다.")
    return "\n".join(out)
