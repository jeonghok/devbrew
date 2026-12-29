#!/usr/bin/env python3
"""spec-distill state path helper.

Resolves state root to <main_repo>/.claude/spec-distill regardless of cwd
(worktree-aware via `git rev-parse --git-common-dir`; a bare common dir keeps it inside:
<common dir>/.claude/spec-distill). Fallback: cwd-relative with loud stderr log.

CLI:
  python3 state_path.py state-root [<cwd>] [--ensure]
                                              → prints absolute path to stdout. --ensure: ensure_state_root first —
                                                creates the root with a `*` .gitignore; tracked files under it → exit 3,
                                                stdout empty, the fix on stderr. Unknown or extra arguments → exit 2
  python3 state_path.py session-id            → prints env-resolved session id (exit 1 if unresolved)
  python3 state_path.py context-state --topic <kebab> [--date YYYY-MM-DD] [--time HHMM] [--cwd <dir>]
                                              → prints context-build state file path (exit 2 on refusal)
  python3 state_path.py path-inside --root <R> <PATH>...
                                              → exit 0 if every PATH is inside R without links, else 2
                                                (a logical cwd prefix of R and PATH is read as the physical cwd —
                                                the session's cwd is trusted; a cwd inside a planted link is
                                                outside the threat model)
  python3 state_path.py payload-root <PAYLOAD>
                                              → prints the root PAYLOAD's writes are measured against: the git
                                                toplevel of its folder; if git sees no tree there but a lexical
                                                ancestor has `.git`, exit 2 — git says it is not a repository:
                                                the folder goes through a link; any other git failure: the tree
                                                could not be checked (git's message). No `.git` above: the lexical
                                                folder, plus one stderr line if git failed for any reason other
                                                than "not a repository". git's message is left out when the folder
                                                goes through a link
  python3 state_path.py state-root-for <DOC> [--ensure]
                                              → prints the state root of the repository DOC lives in; empty DOC is
                                                `state-root`; payload-root refuses DOC's folder → exit 2 (its
                                                reason); DOC outside any git tree, or in a folder git could not
                                                check with no `.git` above → `state-root` + one stderr notice that
                                                says which.
                                                --ensure ensures that same root (DOC's repository) as `state-root --ensure`
"""
from __future__ import annotations

import datetime
import os
import re
import subprocess
import sys
from pathlib import Path

_HERE = str(Path(__file__).resolve().parent)
if _HERE not in sys.path:
    sys.path.insert(0, _HERE)
from legacy_names import (  # noqa: E402
    CONTEXT_AUDIT, CONTEXT_BRIEF, CONTEXT_STATE, CONTEXT_TAIL, DEFAULT_DIR, OLD_DEFAULT_DIR, kind_matches,
)

SESSION_PATTERN = re.compile(r"^[A-Za-z0-9_-]{8,}$")


def resolve_session_id() -> str | None:
    """이 세션의 id — 환경 변수 `DEVBREW_SPEC_DISTILL_SESSION_ID`(세션 id 를 손으로 댈 때), 없거나 비면 `CLAUDE_CODE_SESSION_ID`.

    둘 다 없거나 값의 글자 · 길이가 `SESSION_PATTERN` 에 맞지 않으면 stderr 한 줄을 내고 None 이다.
    """
    sid = os.environ.get("DEVBREW_SPEC_DISTILL_SESSION_ID") or os.environ.get("CLAUDE_CODE_SESSION_ID")
    if not sid:
        print("[spec-distill] 세션 id 를 환경 변수에서 찾지 못했다", file=sys.stderr)
        return None
    if not SESSION_PATTERN.match(sid):
        truncated = sid[:32] + ("..." if len(sid) > 32 else "")
        print(
            f"[spec-distill] session_id rejected by charset/length: '{truncated}'",
            file=sys.stderr,
        )
        return None
    return sid


def state_root_for_common(git_common_dir: Path) -> Path:
    """공용 git 디렉토리 → 상태 루트. 이름이 `.git` 이면 그 부모(<main_repo>/.claude/spec-distill),
    아니면(bare) 그 안(<공용 git 디렉토리>/.claude/spec-distill). git 을 부르지 않는다."""
    common = Path(git_common_dir)
    base = common.parent if common.name == ".git" else common
    return base / ".claude" / "spec-distill"


def _common_dir(cwd: str) -> Path | None:
    """cwd 의 공용 git 디렉토리(상대면 cwd 기준으로 푼다). git 이 아니면 None."""
    try:
        cp = subprocess.run(
            ["git", "rev-parse", "--git-common-dir"],
            cwd=cwd, capture_output=True, timeout=5, check=False,
        )
    except (subprocess.TimeoutExpired, OSError, FileNotFoundError):
        return None
    said = os.fsdecode(cp.stdout).strip()   # 로캘의 글자표로 풀지 않는다 — git_tree 와 같은 까닭이다
    if cp.returncode != 0 or not said:
        return None
    git_dir = Path(said)
    if not git_dir.is_absolute():
        git_dir = (Path(cwd) / git_dir).resolve()
    return git_dir


def find_state_root(cwd: str | None = None) -> tuple[Path, bool]:
    """(`state_root` 의 자리, git 이 답한 자리인가). git 이 답하지 않았으면 cwd 기준이고, 그렇다고 한 줄을 낸다."""
    if cwd is None:
        cwd = os.getcwd()
    common = _common_dir(cwd)
    if common is not None:
        return state_root_for_common(common), True
    fallback = Path(cwd) / ".claude" / "spec-distill"
    print(
        f"[spec-distill] state root fallback: cwd ({cwd}) — main repo 미해석",
        file=sys.stderr,
    )
    return fallback, False


def state_root(cwd: str | None = None) -> Path:
    """Return <main_repo>/.claude/spec-distill. cwd fallback on git failure.
    `holder_history.state_root` 는 이 함수의 사본이라 같이 맞춰야 한다 — `test_human_lines.py` 의 `HolderHistory.test_state_root_is_the_state_path_one` 이 둘을 묶는다."""
    return find_state_root(cwd)[0]


class StateRootError(RuntimeError):
    """상태 루트를 쓸 수 없다 — 메시지는 고치는 법까지 담은 한 줄이다."""


_GIT_ENV = ("GIT_DIR", "GIT_WORK_TREE")


def _write_ignore(root: Path) -> None:
    """`<root>/.gitignore` 가 없으면 `*` 한 줄로 만든다. 마지막 성분이 링크면 거부한다."""
    path = root / ".gitignore"
    try:
        fd = os.open(str(path), os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o644)
    except FileExistsError:
        if os.path.islink(str(path)):
            raise StateRootError("상태 폴더의 .gitignore 가 링크다 — {0} 를 지운 뒤 다시 돈다".format(path))
        return
    except OSError as exc:
        raise StateRootError("상태 폴더에 .gitignore 를 쓰지 못했다({0}) — {1} 의 권한을 확인한 뒤 다시 돈다".format(
            exc.strerror or type(exc).__name__, root))
    try:
        os.write(fd, b"*\n")
    finally:
        os.close(fd)


def ensure_state_root(root: Path, cwd: str | None = None) -> list[str]:
    """상태 루트를 만들고 스스로를 무시하게 한다. 돌려주는 것은 알림 줄들이다.

    추적 검사(무시 탐침 · 추적 파일)는 cwd 가 아니라 공용 git 디렉토리의 부모(본 체크아웃)에서 돈다.
    공용 git 디렉토리의 이름이 `.git` 이 아니거나 `.git` 이름의 bare 레포면 검사를 건너뛴다. git 레포가 아니어도 건너뛴다.
    무시되지 않거나 추적 파일이 있거나 검사가 실패하면 StateRootError — 그 메시지는 사유 줄 뒤에 알림 줄들을 붙인다.
    """
    root = Path(root)
    cwd = cwd or os.getcwd()
    notes = []
    set_vars = [v for v in _GIT_ENV if os.environ.get(v)]
    if set_vars:
        notes.append("[spec-distill] 환경 변수 {0} 가 설정된 채로 돈다 — 상태 폴더({1})는 그 값이 가리키는 레포를 따른다. "
                     "다른 레포를 뜻했으면 변수를 풀고 다시 돈다".format(" · ".join(set_vars), root))
    try:
        _check_state_root(root, cwd)
    except StateRootError as exc:
        if not notes:
            raise
        raise StateRootError("\n".join([str(exc)] + notes)) from exc
    return notes


def _check_state_root(root: Path, cwd: str) -> None:
    why = inside_root(root, root.parent.parent)
    if why:
        raise StateRootError("상태 폴더 경로가 링크를 거친다({0}) — {1} 의 링크를 걷은 뒤 다시 돈다".format(why, root))
    try:
        root.mkdir(parents=True, exist_ok=True)
    except OSError as exc:
        raise StateRootError("상태 폴더를 만들지 못했다({0}) — {1} 의 권한을 확인한 뒤 다시 돈다".format(
            exc.strerror or type(exc).__name__, root))
    _write_ignore(root)
    common = _common_dir(cwd)
    if common is None or common.name != ".git":
        return
    env = dict((k, v) for k, v in os.environ.items() if k not in _GIT_ENV)
    try:
        bare = subprocess.run(["git", "--git-dir", str(common), "config", "--bool", "core.bare"],
                              capture_output=True, timeout=10, check=False, env=env)
    except (subprocess.TimeoutExpired, OSError):
        bare = None
    if bare is not None and bare.returncode == 0 and bare.stdout.strip() == b"true":
        return
    top = common.parent
    rel = os.path.relpath(os.path.abspath(str(root)), os.path.abspath(str(top)))
    if rel == ".." or rel.startswith(".." + os.sep) or os.path.isabs(rel):
        raise StateRootError("상태 폴더({0})가 본 체크아웃({1}) 밖이다 — cwd 를 그 레포 안으로 옮긴 뒤 다시 돈다".format(root, top))

    def git(*args):
        try:
            return subprocess.run(["git", "-C", str(top), *args], capture_output=True,
                                  encoding="utf-8", errors="replace", timeout=10, check=False, env=env)
        except (subprocess.TimeoutExpired, OSError) as exc:
            raise StateRootError("상태 폴더가 무시되는지 확인하지 못했다(git: {0}) — git 이 도는지 확인한 뒤 다시 돈다".format(
                type(exc).__name__))

    probe = git("check-ignore", "-q", "--", os.path.join(rel, "probe"))
    if probe.returncode == 1:
        raise StateRootError("상태 폴더가 git 무시 목록에 들지 않는다 — {0} 를 * 한 줄로 고친 뒤 다시 돈다".format(
            root / ".gitignore"))
    if probe.returncode != 0:
        raise StateRootError("상태 폴더가 무시되는지 확인하지 못했다(git: {0}) — 위 사유를 고친 뒤 다시 돈다".format(
            (probe.stderr.strip().splitlines() or ["rc %d" % probe.returncode])[0]))
    listed = git("ls-files", "--", rel)
    if listed.returncode != 0:
        raise StateRootError("상태 폴더의 추적 파일을 확인하지 못했다(git: {0}) — 위 사유를 고친 뒤 다시 돈다".format(
            (listed.stderr.strip().splitlines() or ["rc %d" % listed.returncode])[0]))
    if listed.stdout.strip():
        raise StateRootError("상태 폴더 아래 파일이 이미 추적된다 — git rm --cached -r {0} 로 추적을 푼 뒤 다시 돈다".format(root))


KEBAB = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_DATE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
# 한 컨텍스트 쌓기의 세 자리와 각 자리가 받아들이는 frontmatter `type:`(새 글자 — 견줄 때 옛 글자도 받는다).
_SLOTS = ((".state.md", CONTEXT_STATE), (".md", CONTEXT_BRIEF), (".audit.md", CONTEXT_AUDIT))
_HHMM = re.compile(r"^([01]\d|2[0-3])[0-5]\d$")


def _one_line(text: str) -> str:
    return " ".join(line.strip() for line in text.splitlines() if line.strip())


def git_tree(cwd: str | os.PathLike | None = None, timeout: float | None = 5) -> tuple[str | None, str, str]:
    """(작업 트리 루트, 종류, git 의 말). 종류는 "ok" · "not_repo"(git 이 저장소를 찾지 못했다고 답했다) ·
    "unknown"(거부 · 시간 초과 · git 을 부르지 못함). ok 가 아니면 루트는 None, unknown 이 아니면 말은 "".
    git 의 출력을 로캘의 글자표로 풀지 않는다 — UTF-8 이 아닌 로캘에서도 한글이 든 루트가 그 폴더를 그대로 가리킨다."""
    cwd = cwd or os.getcwd()
    try:
        cp = subprocess.run(
            ["git", "-C", os.fspath(cwd), "rev-parse", "--show-toplevel"],
            capture_output=True, timeout=timeout, check=False,
            env=dict(os.environ, LC_ALL="C"),
        )
    except (subprocess.TimeoutExpired, OSError) as exc:
        return None, "unknown", _one_line(str(exc))
    top, err = os.fsdecode(cp.stdout).strip(), cp.stderr.decode("utf-8", errors="replace")
    if cp.returncode == 0 and top:
        return top, "ok", ""
    # 괄호까지 본다 — 연결이 깨진 워크트리에서도 git 은 `not a git repository: <경로>` 라고 한다.
    if cp.returncode != 0 and "not a git repository (or any " in err:
        return None, "not_repo", ""
    return None, "unknown", _one_line(err) or "git rc {0}, 출력 없음".format(cp.returncode)


def _split_places(said: str, cwd: str) -> tuple[str, str] | None:
    """`git_places` 가 받은 두 줄 → (공용 폴더, 작업 트리 루트). 폴더 이름에도 개행이 들 수 있어, 가를 자리가 여럿이면
    둘 다 실제로 있는 폴더가 되는 자리를 쓴다. 그런 자리가 하나가 아니면 None."""
    cuts = [i for i, ch in enumerate(said) if ch == "\n"]
    pairs = [(said[:i], said[i + 1:]) for i in cuts]
    if len(pairs) > 1:
        pairs = [(common, top) for common, top in pairs
                 if os.path.isabs(top) and os.path.isdir(top) and os.path.isdir(os.path.join(cwd, common))]
    return pairs[0] if len(pairs) == 1 and all(pairs[0]) else None


def git_places(cwd: str | os.PathLike | None = None, timeout: float | None = 5) -> tuple[str | None, Path | None, str, str]:
    """(작업 트리 루트, 공용 git 디렉토리, 종류, git 의 말) — git 을 한 번만 부른다. 종류와 말은 `git_tree` 와 같다.
    작업 트리가 없는 저장소는 git 이 공용 디렉토리를 낸 뒤 루트에서 멈춘다. 종류는 "unknown" 이고 공용 디렉토리는 있다.
    그 밖에 ok 가 아니면 공용 디렉토리는 None 이다."""
    cwd = os.fspath(cwd or os.getcwd())
    try:
        cp = subprocess.run(
            ["git", "-C", cwd, "rev-parse", "--git-common-dir", "--show-toplevel"],
            capture_output=True, timeout=timeout, check=False,
            env=dict(os.environ, LC_ALL="C"),
        )
    except (subprocess.TimeoutExpired, OSError) as exc:
        return None, None, "unknown", _one_line(str(exc))
    said, err = os.fsdecode(cp.stdout), cp.stderr.decode("utf-8", errors="replace")
    said = said[:-1] if said.endswith("\n") else said   # git 이 붙인 줄바꿈 하나만 뗀다

    def at(common):   # 상대로 나온 공용 디렉토리는 cwd 기준이다
        return Path(common) if os.path.isabs(common) else (Path(cwd) / common).resolve()

    if cp.returncode == 0:
        places = _split_places(said, cwd)
        if places:
            return places[1], at(places[0]), "ok", ""
        return None, None, "unknown", "git 의 답에서 작업 트리와 공용 폴더를 가르지 못했다"
    if "not a git repository (or any " in err:
        return None, None, "not_repo", ""
    no_tree = said and "must be run in a work tree" in err
    return None, at(said) if no_tree else None, "unknown", _one_line(err) or "git rc {0}, 출력 없음".format(cp.returncode)


def said_at(folder: str, said: str) -> str:
    """`folder` 에서 `git_tree` 가 받은 git 의 말 — 폴더가 링크를 거치면 싣지 않는다. 링크 너머의 경로가 들어 있을 수 있다."""
    return said if os.path.realpath(folder) == folder else "그 파일의 폴더가 링크를 거친다(git 의 말은 싣지 않는다)"


def worktree_root(cwd: str | None = None) -> tuple[Path, bool]:
    """(작업 트리 루트, git 인가). 메인 레포가 아니라 이 cwd 가 속한 worktree 의 루트다."""
    cwd = cwd or os.getcwd()
    top, kind, _said = git_tree(cwd)
    if kind == "ok":
        return Path(top), True
    return Path(cwd).resolve(), False


def intent_dirs(root: Path, is_git: bool, run=None) -> tuple[Path | None, Path | None, str | None]:
    """(새 의도 폴더, 옛 의도 폴더, 사유). git 레포면 해결자가 기본 브랜치의 레포 설정으로 정한 `intent_dir` 와
    옛 키의 폴더(둘이 같을 수 있다), 아니면 두 기본값. 레포 설정이 깨졌으면 (None, None, 사유).
    `run` 은 해결자가 git 을 부를 함수다(`repo_defaults.resolve` 의 것) — 주면 root 를 레포의 맨 위로 믿고 다시 묻지 않는다.
    해결자는 여기서만 불러온다 — 상태 루트만 쓰는 호출은 그 모듈을 읽지 않는다."""
    new_rel, old_rel = DEFAULT_DIR, OLD_DEFAULT_DIR
    if is_git:
        import repo_defaults as rd
        try:
            result = rd.resolve(str(root), run=run)
        except rd.SettingsError as exc:
            return None, None, "[spec-distill] 레포 설정을 읽지 못해 의도 폴더를 정하지 못했다 — {0}".format(exc)
        if result["errors"]:
            return None, None, "[spec-distill] 레포 설정을 읽지 못해 의도 폴더를 정하지 못했다 — {0}".format(
                result["errors"][0])
        new_rel, old_rel = rd.intent_dirs(result)
    def under(rel):
        return None if rel is None else root.joinpath(*rel.strip("/").split("/"))
    return under(new_rel), under(old_rel), None


OUTSIDE = "작업 트리 밖이다"
REALLY_OUTSIDE = "실제 위치가 작업 트리 밖이다"
# `inside_root` 의 사유 가운데 root 가 작업 트리의 루트여야 참인 것 — 나머지(`..` · 링크)는 root 와 상관없이 확인한 사실이다.
OUTSIDE_REASONS = (OUTSIDE, REALLY_OUTSIDE)


def inside_root(path, root) -> str | None:
    """path 가 root 안에 있고 root 아래 성분 중 링크가 없으면 None, 아니면 짧은 사유."""
    if ".." in str(path).split(os.sep):
        return "'..' 성분이 있다"  # 링크 뒤의 '..' 는 문자열 정규화로 알 수 없다
    rel = os.path.relpath(os.path.abspath(str(path)), os.path.abspath(str(root)))
    if rel == ".." or rel.startswith(".." + os.sep) or os.path.isabs(rel):
        return OUTSIDE
    cur = os.path.abspath(str(root))
    parts = [] if rel == "." else rel.split(os.sep)
    for i, part in enumerate(parts):
        cur = os.path.join(cur, part)
        if os.path.islink(cur):
            return "링크를 거친다 ({0})".format(os.sep.join(parts[:i + 1]))
    probe = cur
    while not os.path.lexists(probe) and probe != os.path.dirname(probe):
        probe = os.path.dirname(probe)
    real_root = os.path.realpath(str(root))
    real = os.path.realpath(probe)
    if real != real_root and not real.startswith(real_root + os.sep):
        return REALLY_OUTSIDE
    return None


def physical_cwd_prefix(path: str, cwd: str) -> str:
    """cwd(또는 그 논리 표기 $PWD) 접두만 물리 경로로 바꾼다 — 그 아래 성분의 링크는 inside_root 가 본다."""
    real_cwd = os.path.realpath(cwd)
    prefixes = [os.path.abspath(cwd)]
    pwd = os.environ.get("PWD", "")
    if pwd and os.path.isabs(pwd) and os.path.realpath(pwd) == real_cwd:
        prefixes.append(os.path.abspath(pwd))
    for lc in prefixes:
        if path == lc or path.startswith(lc + os.sep):
            return real_cwd + path[len(lc):]
    return path


def frontmatter_scalars(path) -> dict | None:
    """맨 앞 `---` 블록의 최상위 `key: value` 줄. 읽지 못하면 None, frontmatter 가 없으면 {}."""
    try:
        text = Path(path).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return None
    if not text.startswith("---\n"):
        return {}
    out = {}
    for line in text[4:].splitlines():
        if line.strip() == "---":
            break
        if not line or line[0] in " \t#-" or ":" not in line:
            continue
        key, val = line.split(":", 1)
        out[key.strip()] = val.strip().strip('"').strip("'")
    return out


FINISHED_KEY = "finished"
_FINISHED = re.compile(re.escape(FINISHED_KEY) + r"[ \t]*:")


def head_lines(text: str) -> tuple[list[tuple[int, str]], int | None]:
    """맨 앞 `---` 블록의 줄 [(시작 자리, 줄 끝 글자를 뺀 줄)] 과 닫는 `---` 줄의 시작 자리(닫히지 않았으면 None).
    닫는 줄은 들여 쓰지 않은 것만이다 — 머리에 적은 사용자의 말 속 `---` 에서 끝나지 않는다. 블록이 없으면 ([], None)."""
    lines, at = [], 0
    while at < len(text):
        end = text.find("\n", at)
        end = len(text) if end < 0 else end
        line = text[at:end].rstrip("\r")
        if at == 0:
            if line.rstrip() != "---":
                break
        elif line.rstrip() == "---":
            return lines, at
        else:
            lines.append((at, line))
        at = end + 1
    return lines, None


def _split_note(rest: str) -> tuple[str, str]:
    """(값, 그 뒤의 빈칸부터 줄 끝까지의 설명) — 설명은 빈칸 · 탭 바로 뒤의 첫 `#` 이 연다. 남이 커밋한 긴 줄도 한 번만 훑는다."""
    at = rest.find("#")
    while at >= 0:
        if rest[max(at - 1, 0)] in " \t":
            value = rest[:at].rstrip(" \t")
            return value, rest[len(value):]
        at = rest.find("#", at + 1)
    return rest, ""


def finished_lines(text: str) -> list[tuple[int, str, str, str]]:
    """머리의 `finished` 줄마다 (시작 자리, 줄, 값, 값 뒤의 `#` 설명)."""
    out = []
    for at, line in head_lines(text)[0]:
        m = _FINISHED.match(line)
        if m:
            value, note = _split_note(line[m.end():])
            out.append((at, line, value.strip().strip('"').strip("'"), note))
    return out


def finished_value(text: str) -> str | None:
    """상태 파일 글의 머리에서 `finished` 칸의 값 "yes" · "no". 칸이 없거나, 다른 값이거나, 두 줄의 값이 다르면 None."""
    values = {value for _at, _line, value, _note in finished_lines(text)}
    return values.pop() if values in ({"yes"}, {"no"}) else None


def state_text(state: str | os.PathLike) -> str:
    """상태 파일의 글. 읽지 못하면 빈 글이다 — `finished` 칸이 없는 것과 같이 본다."""
    try:
        return Path(state).read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):
        return ""


def context_finished(state: str | os.PathLike, text: str | None = None) -> bool:
    """끝난 컨텍스트 쌓기인가 — 머리의 `finished` 가 `yes` 면 참, `no` 면 거짓, 그 밖이면 짝 결과 문서(`<줄기>.md`)가 있는지.
    `text` 는 이미 읽은 상태 파일의 글이다. 끝났는지는 이 함수로만 가른다."""
    value = finished_value(state_text(state) if text is None else text)
    if value is not None:
        return value == "yes"
    return os.path.exists(os.fspath(state)[:-len(".state.md")] + ".md")


def _slot_problem(d: Path, stem: str) -> str | None:
    """세 자리 중 이미 있는 파일의 `type:` 이 그 자리의 종류(옛 글자 포함)와 다르면 짧은 사유, 아니면 None."""
    for suffix, kind in _SLOTS:
        p = d / (stem + suffix)
        if not (p.exists() or p.is_symlink()):
            continue
        fm = frontmatter_scalars(p)
        have = None if fm is None else fm.get("type")
        if not kind_matches(have, kind):
            shown = "읽지 못함" if fm is None else have or "없음"
            return ("[spec-distill] 계산한 자리에 다른 종류의 파일이 있다 — {0} (type: {1}). "
                    "남의 파일 위에 컨텍스트 쌓기를 시작하지 않는다.".format(p, shown))
    return None


def _path_problem(d: Path, root: Path, stem: str) -> str | None:
    for q in [d] + [d / (stem + sfx) for sfx, _ in _SLOTS]:
        why = inside_root(q, root)
        if why:
            return "[spec-distill] 경로가 작업 트리 밖이거나 링크를 거친다 — {0}: {1}".format(q, why)
    return None


def interview_state_path(topic: str, date: str | None = None, cwd: str | None = None,
                         hhmm: str | None = None) -> tuple[Path | None, list[str]]:
    """`<작업 트리 루트>/<의도 폴더>/<날짜>-<topic>-context.state.md` — 의도 폴더는 `intent_dirs()` 의 새 폴더다.

    계산한 세 자리(상태 · brief · audit) 중 이미 있는 파일의 `type:` 이 그 자리의 종류(옛 글자 포함)와 다르면
    경로를 내지 않는다 — seed(`intent-seed`) · seed audit(`intent-seed-audit`) 위에 컨텍스트 쌓기를 시작하지 않는다.
    그 자리의 일이 끝났으면(`context_finished`) `<topic>-<HHMM>` 자리를 대신 낸다.
    """
    msgs: list[str] = []
    if not topic or not KEBAB.fullmatch(topic):
        return None, ["[spec-distill] topic 이 kebab-case 가 아니다: {0!r}".format(topic)]
    date = date or datetime.date.today().isoformat()
    if not _DATE.fullmatch(date):
        return None, ["[spec-distill] 날짜가 YYYY-MM-DD 가 아니다: {0!r}".format(date)]
    if hhmm is not None and not _HHMM.fullmatch(hhmm):
        return None, ["[spec-distill] 시각이 HHMM 이 아니다: {0!r}".format(hhmm)]
    top, kind, said = git_tree(cwd)
    is_git = kind == "ok"
    root = Path(top) if is_git else Path(cwd or os.getcwd()).resolve()
    if kind == "not_repo":
        msgs.append("[spec-distill] git 저장소가 아니다 — {0} 기준으로 경로를 냈다".format(root))
    elif kind == "unknown":
        msgs.append("[spec-distill] 작업 트리를 확인하지 못했다 — {0} — {1} 기준으로 경로를 냈다".format(said, root))
    new_d, _old_d, why = intent_dirs(root, is_git)
    d, tail = new_d, CONTEXT_TAIL
    if d is None:
        msgs.append(why)
        return None, msgs
    stem = "{0}-{1}{2}".format(date, topic, tail)
    why = _path_problem(d, root, stem) or _slot_problem(d, stem)
    if why:
        msgs.append(why)
        return None, msgs
    state = d / (stem + ".state.md")
    if context_finished(state):
        brief = d / (stem + ".md")
        done = brief if brief.exists() else state
        hhmm = hhmm or datetime.datetime.now().strftime("%H%M")
        stem2 = "{0}-{1}-{2}{3}".format(date, topic, hhmm, tail)
        new_state = d / (stem2 + ".state.md")
        why = _path_problem(d, root, stem2) or _slot_problem(d, stem2)
        if why:
            msgs.append(why)
            return None, msgs
        if context_finished(new_state):
            msgs.append("[spec-distill] 새 자리 {0} 에도 끝난 컨텍스트 쌓기가 있다 — "
                        "잠시 뒤 다시 부르거나 다른 주제 이름을 쓴다".format(new_state))
            return None, msgs
        msgs.append("[spec-distill] 같은 날 같은 주제의 컨텍스트 쌓기가 이미 끝났다({0}) — "
                    "새 컨텍스트 쌓기는 {1} 에서 시작한다. 끝난 컨텍스트 쌓기의 파일은 건드리지 않는다.".format(done, new_state))
        return new_state, msgs
    return state, msgs


def payload_root(payload: str) -> tuple[str | None, bool, str | None, str | None]:
    """(뿌리, git 인가, 거부 사유, 확인하지 못한 까닭). 뿌리는 payload 폴더의 git 최상위; git 이 못 보는데 어휘적 조상에
    `.git` 이 있으면 (None, False, 사유) — git 이 저장소가 아니라고 답했으면 폴더가 링크를 거친다, 그 밖의
    실패면 확인하지 못했다(git 의 말); 조상에 `.git` 이 없으면 (그 폴더, False, None, 까닭) — 까닭은 git 이
    저장소가 아니라고 답했으면 None, 그 밖의 실패면 git 의 말이다."""
    d = os.path.dirname(os.path.abspath(payload))
    top, kind, said = git_tree(d)
    if kind == "ok":
        return top, True, None, None
    said = said_at(d, said)
    cur = d
    while True:
        if os.path.lexists(os.path.join(cur, ".git")):
            if kind == "unknown":
                return None, False, "[spec-distill] 작업 트리를 확인하지 못했다 — {0}: {1}".format(said, d), None
            return None, False, ("[spec-distill] payload 폴더가 저장소({0}) 안인데 git 은 그 밖으로 본다 — "
                                 "링크를 거친다: {1}".format(cur, d)), None
        parent = os.path.dirname(cur)
        if parent == cur:
            break
        cur = parent
    return d, False, None, said if kind == "unknown" else None


def _root_for_doc(doc: str) -> tuple[str | None, Path | None]:
    """(상태 루트를 고른 cwd, 상태 루트) — DOC 가 사는 레포. `payload_root` 가 거부하면 사유를 내고 (None, None)."""
    if not doc:
        return None, state_root()
    _root, is_git, why, unchecked = payload_root(doc)
    if why:
        print(why, file=sys.stderr)
        return None, None
    if is_git:
        d = os.path.dirname(os.path.abspath(doc))
        return d, state_root(d)
    fact = "문서가 git 작업 트리 밖이다" if unchecked is None else "작업 트리를 확인하지 못했다 — {0}".format(unchecked)
    print("[spec-distill] {0} — 지금 작업 폴더의 레포 원장을 쓴다: {1}".format(fact, doc), file=sys.stderr)
    return None, state_root()


def _print_path(path: str | os.PathLike) -> None:
    """경로를 파일 시스템의 바이트 그대로 한 줄로 낸다 — 로캘의 글자표에 없는 글자가 들어도 예외가 나지 않는다."""
    sys.stdout.buffer.write(os.fsencode(path) + b"\n")
    sys.stdout.buffer.flush()


def stdout_utf8() -> None:
    """stdout 을 로캘과 상관없이 UTF-8 로 정한다 — 글자표에 없는 글자로 판결 줄이 죽거나, 읽는 쪽이 다른 글자표로 푼 줄을 받지 않게 한다."""
    if hasattr(sys.stdout, "reconfigure"):   # 한 프로세스에서 부르는 쪽이 stdout 을 바꿔 두었을 수 있다
        sys.stdout.reconfigure(encoding="utf-8", errors="surrogateescape")


def shown(path: str | os.PathLike) -> str:
    """UTF-8 로 정한 stdout 에 싣는 경로 — 파일 시스템의 바이트가 그대로 나가게 한다."""
    return os.fsencode(path).decode("utf-8", "surrogateescape")


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print("usage: state_path.py {state-root|state-root-for|session-id|context-state|path-inside|payload-root} …", file=sys.stderr)
        return 2
    sub = argv[1]
    if sub in ("state-root", "state-root-for"):
        pos, flags, unknown = [], 0, False
        for arg in argv[2:]:
            if arg == "--ensure":
                flags += 1
            elif arg.startswith("--"):
                unknown = True
            else:
                pos.append(arg)
        ensure = flags == 1
        if unknown or flags > 1 or len(pos) > 1:
            print("usage: state_path.py {0} [<{1}>] [--ensure]".format(sub, "cwd" if sub == "state-root" else "DOC"),
                  file=sys.stderr)
            return 2
        if sub == "state-root":
            cwd = pos[0] if pos else None
            root = state_root(cwd)
        else:
            cwd, root = _root_for_doc(pos[0] if pos else "")
            if root is None:
                return 2
        if ensure:
            try:
                notes = ensure_state_root(root, cwd)
            except StateRootError as exc:
                print("[spec-distill] {0}".format(exc), file=sys.stderr)
                return 3
            for line in notes:
                print(line, file=sys.stderr)
        _print_path(root)
        return 0
    if sub == "session-id":
        # Skills use this sid as the owner of a ledger's review marker (`ledger_marker.py --session`)
        # and as the context-build session (`interview_state.py --session` — it also finds the
        # previous version's per-session context-build record to migrate).
        # 계약: 풀리지 않으면 exit 1, stdout 은 비어 있다.
        # 규칙: 호출자는 빈 sid 로 표지를 잡거나 확인하지 않는다. 호출자는 여기 적지 않고
        # `git grep -n 'state_path.py" session-id'` 로 센다.
        sid = resolve_session_id()
        if sid is None:
            return 1
        print(sid)
        return 0
    if sub == "context-state":
        def opt(name):
            if name in argv:
                i = argv.index(name)
                if i + 1 < len(argv):
                    return argv[i + 1]
            return None
        path, msgs = interview_state_path(opt("--topic") or "", opt("--date"), opt("--cwd"), opt("--time"))
        for m in msgs:
            print(m, file=sys.stderr)
        if path is None:
            return 2
        _print_path(path)
        return 0
    if sub == "payload-root":
        if len(argv) != 3 or not argv[2]:
            print("usage: state_path.py payload-root <PAYLOAD>", file=sys.stderr)
            return 2
        root, _is_git, why, unchecked = payload_root(argv[2])
        if why:
            print(why, file=sys.stderr)
            return 2
        if unchecked is not None:
            print("[spec-distill] 작업 트리를 확인하지 못했다 — {0} — payload 의 폴더를 루트로 낸다: {1}".format(unchecked, root),
                  file=sys.stderr)
        _print_path(root)
        return 0
    if sub == "path-inside":
        if "--root" not in argv or argv.index("--root") + 1 >= len(argv):
            print("usage: state_path.py path-inside --root <R> <PATH>...", file=sys.stderr)
            return 2
        i = argv.index("--root")
        cwd = os.getcwd()
        root = physical_cwd_prefix(argv[i + 1], cwd)
        paths = argv[2:i] + argv[i + 2:]
        if not paths:
            print("usage: state_path.py path-inside --root <R> <PATH>...", file=sys.stderr)
            return 2
        bad = 0
        for q in paths:
            why = inside_root(physical_cwd_prefix(q, cwd), root)
            if why:
                print("[spec-distill] 경로가 작업 트리 밖이거나 링크를 거친다 — {0}: {1}".format(q, why),
                      file=sys.stderr)
                bad = 1
        return 2 if bad else 0
    print(f"unknown subcommand: {sub}", file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
