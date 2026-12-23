"""spec-distill — 이 세션의 끝나지 않은 진행 파일을 찾아 압축 직후 모델에게 알릴 글을 만든다. 읽기만 한다.

`notice(payload)` 가 `SessionStart`(`compact`) 훅의 입력 객체를 받는다. 세션은 그 입력의 `session_id` 로만 가른다.
"""
from __future__ import annotations

import errno
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from interview_state import unsafe_name  # noqa: E402
from legacy_names import CONTEXT_STATE, kind_matches, state_suffixes  # noqa: E402
from state_path import (  # noqa: E402
    SESSION_PATTERN, frontmatter_scalars, inside_root, intent_dirs, state_root, worktree_root,
)

CONTEXT = "컨텍스트 쌓기"
REVIEW = "문서 리뷰"
CONDUCT = "로드맵 지휘"
# 아래 이름의 정본은 `ledger_marker` · `docreview_state` · `conductor_state` · `repo_defaults` 다. PyYAML 과 큰 모듈을
# 압축 때마다 읽지 않으려고 글자로 적는다 — 정본과 같은지는 `test_names_match_sources` 가 본다.
REVIEW_DIR = ".docreview"
REVIEW_MARKER = "reviewing-by"
REVIEW_LEDGER = "docreview-state.md"
CONDUCT_DIR = "conductor"
CONDUCT_MARKER = "conducting-by"
CONDUCT_MACHINE = "machine.md"


def _names(folder: Path) -> list[str]:
    """폴더 안 이름들. 폴더가 없으면 빈 목록, 있는데 읽지 못하면 OSError."""
    try:
        return os.listdir(str(folder))
    except (FileNotFoundError, NotADirectoryError):
        return []


def _reportable(path: Path, root: Path) -> bool:
    """root 안에 링크 없이 있는 보통 파일이고, 알림 한 줄에 그대로 실어도 되는 글자뿐인가."""
    return inside_root(path, root) is None and unsafe_name(path, root) is None and os.path.isfile(str(path))


def _marker_session(marker: Path) -> str | None:
    """표지에 적힌 세션 번호. 없거나 링크이거나 읽지 못하면 None."""
    try:
        fd = os.open(str(marker), os.O_RDONLY | os.O_NOFOLLOW)
    except OSError:
        return None
    try:
        return os.read(fd, 4096).decode("utf-8", "replace").strip()
    except OSError:
        return None
    finally:
        os.close(fd)


def _context_builds(folder: Path, top: Path, session: str) -> list[Path]:
    """의도 폴더 하나에서 짝 brief(`<줄기>.md`)가 없는 이 세션의 상태 파일."""
    names = set(_names(folder))
    found = []
    for name in names:
        if not name.endswith(state_suffixes()) or name[:-len(".state.md")] + ".md" in names:
            continue
        path = folder / name
        if not _reportable(path, top):
            continue
        head = frontmatter_scalars(path) or {}
        if head.get("session_id") == session and kind_matches(head.get("type"), CONTEXT_STATE):
            found.append(path)
    return found


def _marked(root: Path, sub: str, marker: str, ledger: str, session: str) -> list[Path]:
    """`<root>/<sub>/*/` 가운데 이 세션의 표지가 남은 폴더의 ledger 파일."""
    if inside_root(root / sub, root):
        return []
    found = []
    for name in _names(root / sub):
        folder = root / sub / name
        if not folder.is_symlink() and _marker_session(folder / marker) == session \
                and _reportable(folder / ledger, root):
            found.append(folder / ledger)
    return found


def _has_dot_git(cwd: str) -> bool:
    """cwd 나 그 조상에 `.git` 이 있는가 — git 이 답하지 않은 레포를 git 밖의 폴더와 가른다."""
    here = Path(os.path.realpath(cwd))
    return any(os.path.lexists(str(d / ".git")) for d in (here, *here.parents))


def find_unfinished(cwd: str, session: str) -> tuple[list[tuple[str, str]], list[tuple[str, str]]]:
    """(알릴 것 [(종류 이름, 절대경로)], 확인하지 못한 자리 [(종류 이름, 이유)]) — 저마다 정렬한다."""
    found, unread = [], []

    def search(label, look, *where):
        try:
            found.extend((label, str(path)) for path in look(*where, session))
        except OSError as exc:
            unread.append((label, errno.errorcode.get(exc.errno, type(exc).__name__)))

    top, is_git = worktree_root(cwd)
    if not is_git and _has_dot_git(cwd):   # top 이 레포 자리가 아니다. 멈춘 git 일 수 있어 더 부르지 않는다
        return [], [(label, "git 으로 레포 자리를 찾지 못했다") for label in sorted((CONTEXT, REVIEW, CONDUCT))]
    new, old, why = intent_dirs(top, is_git)
    if why:   # 사유 글에는 레포 안 이름이 들 수 있어 옮기지 않는다
        unread.append((CONTEXT, "레포 설정을 읽지 못했다"))
    folders = [d for d in (new, old) if d is not None and inside_root(d, top) is None]
    if len(folders) == 2 and os.path.realpath(str(folders[0])) == os.path.realpath(str(folders[1])):
        folders.pop()
    for folder in folders:
        search(CONTEXT, _context_builds, folder, top)
    root = state_root(cwd)
    if inside_root(root, root.parent.parent) is None:
        search(REVIEW, _marked, root, REVIEW_DIR, REVIEW_MARKER, REVIEW_LEDGER)
        search(CONDUCT, _marked, root, CONDUCT_DIR, CONDUCT_MARKER, CONDUCT_MACHINE)
    return sorted(found), sorted(set(unread))


def notice(payload: dict) -> str | None:
    """`additionalContext` 에 실을 글. 낼 것이 없으면 None."""
    if payload.get("agent_id"):
        return None
    session, cwd = payload.get("session_id"), payload.get("cwd")
    if not isinstance(session, str) or not SESSION_PATTERN.fullmatch(session):
        return "[spec-distill] 압축 직후 확인 — 훅 입력의 세션 번호를 읽지 못해 이 세션의 진행 파일을 확인하지 못했다."
    if not isinstance(cwd, str) or not os.path.isdir(cwd):
        return "[spec-distill] 압축 직후 확인 — 훅 입력의 작업 폴더를 읽지 못해 이 세션의 진행 파일을 확인하지 못했다."
    found, unread = find_unfinished(cwd, session)
    if not found and not unread:
        return None
    if found:
        first = ("이 세션의 spec-distill 진행 파일 가운데 끝났다는 표시가 없는 것이다. "
                 "지금 실제로 하던 일인지는 확인하지 못했다. 무엇을 이을지는 읽고 정한다.")
    else:
        first = "이 세션의 spec-distill 진행 파일을 찾는 자리 가운데 확인하지 못한 것이 있다."
    lines = ["[spec-distill] 압축 직후 확인 — " + first]
    lines += ["- {0}: {1}".format(label, path) for label, path in found]
    lines += ["- {0}: 이 자리는 확인하지 못했다 — {1}".format(label, reason) for label, reason in unread]
    return "\n".join(lines)
