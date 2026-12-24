"""이 세션의 qg 결과 파일에 판정이 없으면 압축 직후 모델에게 그 경로를 알린다. 파일은 읽기만 한다."""
from __future__ import annotations

import errno
import os
import re
import shutil
import subprocess

KIND = "qg"
SESSION_PATTERN = re.compile(r"^[A-Za-z0-9_-]{8,}$")
VERDICT_LINE = "## 판정"   # quality-pipeline 이 판정을 적을 때 쓰는 제목 줄. 줄 전체가 같아야 한다
# 경로는 알림 한 줄에 그대로 실린다. 루트는 막을 글자를, 그 아래는 받을 글자를 적는다.
SAFE_REL = re.compile(r"[\w./ -]+")
UNSAFE_ROOT_CHARS = frozenset("'\x7f") | {chr(code) for code in range(0x20)}
GIT_SECONDS = 5
HEAD = "[quality-gates] 압축 직후 확인 — "
HEADER = re.compile(r"---\n(.*?)\n---\n", re.S)
CRITIQUE_NOTE = "문서 비평만 돌렸다면 판정이 원래 적히지 않아 끝났는지 확인하지 못했다"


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


def find_unfinished(cwd: str, session: str) -> tuple[list[tuple[str, str, str]], list[tuple[str, str]]]:
    """(알릴 것 [(종류 이름, 절대경로, 덧붙일 사실)], 확인하지 못한 자리 [(종류 이름, 이유)])."""
    top = _worktree_top(cwd)
    if top is None and _inside_repo(cwd):   # cwd 는 루트가 아닐 수 있다. 거기서 찾으면 없는 것처럼 보인다
        return [], [(KIND, "git 으로 작업 트리 루트를 찾지 못했다")]
    top = os.path.realpath(top or cwd)
    folder = os.path.join(top, ".claude", "quality-gates", session)
    result = os.path.join(folder, "result.md")
    if os.path.realpath(result) != result:   # top 아래 어느 마디가 링크다
        return [], []
    if UNSAFE_ROOT_CHARS.intersection(top) or not SAFE_REL.fullmatch(os.path.relpath(result, top)):
        return [], []
    try:
        with open(result, encoding="utf-8", newline="") as fh:
            text = fh.read()
    except (FileNotFoundError, NotADirectoryError, UnicodeDecodeError):
        return [], []
    except OSError as exc:
        return [], [(KIND, errno.errorcode.get(exc.errno, type(exc).__name__))]
    if _header_session(text) != session or VERDICT_LINE in text.split("\n"):
        return [], []
    critique = os.path.isdir(os.path.join(folder, "artifact-critique"))
    return [(KIND, result, CRITIQUE_NOTE if critique else "")], []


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
    out = ["- {0}: {1}".format(kind, path) + (" — " + fact if fact else "") for kind, path, fact in found]
    out += ["- {0}: 이 자리는 확인하지 못했다 — {1}".format(kind, reason) for kind, reason in unread]
    if not out:
        return None
    if found:
        out.insert(0, HEAD + "이 세션의 qg 결과 파일에 판정이 없다. 지금 실제로 하던 일인지는 확인하지 못했다. "
                             "무엇을 이을지는 읽고 정한다.")
    else:
        out.insert(0, HEAD + "이 세션의 qg 결과 파일을 찾는 자리를 확인하지 못했다.")
    return "\n".join(out)
