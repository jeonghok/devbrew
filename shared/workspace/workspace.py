#!/usr/bin/env python3
"""devbrew 작업 자리 약속 — 작업 뿌리 · 레포 자리 · 소유 표시 · 목록.

하위 명령:
  root [--on <서버>]
      작업 뿌리(전역 git 설정 `devbrew.workspaceRoot`)를 stdout 에 절대경로로 낸다.
  set-root <경로> [--on <서버>]
      뿌리를 절대경로로 바꿔 쓰고, 폴더가 없으면 만든다(`--on` 이면 그 서버에서 `mkdir -p`).
      쓴 명령을 stdout 한 줄로 낸다.
  repo-path <레포 이름> [--origin <url>] [--on <서버>]
      `<뿌리>/<레포 이름>` 을 stdout 에 낸다. 폴더가 없으면 경로만 낸다(받아 올 자리).
      폴더가 있고 --origin 이 그 폴더의 origin 과 다르면 폴더를 건드리지 않고 rc 3.

  own --worktree <경로> [--session <id>] [--epic <로드맵/에픽>] [--purpose <글>]
      그 worktree 의 주인을 레포의 공유 설정에 `devbrew.worktree.<관리 이름>.*` 로 적는다.
      `--session` 이 없으면 `CLAUDE_CODE_SESSION_ID`, 그것도 없으면 session 칸을 쓰지 않는다.
      메인 체크아웃이거나 worktree 의 맨 위가 아니면(안쪽 폴더) rc 3.
  disown --worktree <경로> [--repo <레포>]
      그 worktree 의 주인 기록을 지운다. 지울 기록이 없으면 rc 0.
      지워진 worktree 는 --repo, 없으면 경로 자신(남은 조상)으로 레포를 찾는다. 못 찾으면 rc 4.

`--on <서버>` 는 herdr-core 의 `hc exec --on <서버>` 로 그 서버에서 같은 일을 한다. `hc` 가 없으면 rc 4.

종료 코드: 0 = 끝남 · 1 = 기록 없음 · 2 = 사용법 오류 · 3 = 거부 · 4 = 실패.
"""
import argparse
import datetime
import os
import random
import shlex
import shutil
import stat
import subprocess
import sys
import time
from typing import List, Optional, Tuple

ROOT_KEY = "devbrew.workspaceRoot"
OWNER_SECTION = "devbrew.worktree"
OWNER_FIELDS = ("session", "epic", "purpose", "created")
SESSION_ENV = "CLAUDE_CODE_SESSION_ID"

# 설정 파일 잠금이 잡혀 있으면 20–120ms 쉬고 다시 한다 — 여럿이 함께 써도 키가 사라지지 않게.
LOCK_RETRIES = 30
LOCK_SLEEP_MS = (20, 120)
LOCK_ERROR = "could not lock config file"

OK, NONE, USAGE, REFUSED, FAILED = 0, 1, 2, 3, 4


def _run(
    cmd: List[str], cwd: Optional[str] = None, env: Optional[dict] = None
) -> Tuple[int, str, str]:
    try:
        p = subprocess.run(
            cmd,
            cwd=cwd,
            env=env,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            universal_newlines=True,
            encoding="utf-8",
            errors="replace",
        )
    except OSError as e:
        return FAILED, "", "{} 을 돌리지 못했다: {}".format(cmd[0], e)
    return p.returncode, p.stdout, p.stderr


def run_git(args: List[str], cwd: Optional[str] = None) -> Tuple[int, str, str]:
    """이 기계에서 git 을 돌린다. git 이 없으면 (4, "", 사유)."""
    if shutil.which("git") is None:
        return FAILED, "", "git 없음"
    return _run(["git"] + args, cwd=cwd)


def hc_exec(
    server: str,
    argv: List[str],
    cwd: Optional[str] = None,
    timeout: Optional[int] = None,
) -> Tuple[int, str, str]:
    """`hc exec --on <서버> [--cwd D] [--timeout N] <argv…>`. hc 는 명령의 종료 코드를 그대로 낸다."""
    hc = shutil.which("hc")
    if hc is None:
        return FAILED, "", "hc 없음"
    cmd = [hc, "exec", "--on", server]
    if cwd is not None:
        cmd += ["--cwd", cwd]
    if timeout is not None:
        cmd += ["--timeout", str(timeout)]
    return _run(cmd + argv)


def _git_on(on: Optional[str], args: List[str]) -> Tuple[int, str, str]:
    if on is not None:
        return hc_exec(on, ["git"] + args)
    return run_git(args)


def get_root(on: Optional[str] = None) -> Tuple[int, Optional[str], str]:
    """(rc, 경로, 사유). 키가 없으면 rc 1 — 빈 성공이 아니다."""
    rc, out, err = _git_on(on, ["config", "--global", "--get", ROOT_KEY])
    if rc == 0:
        value = out.strip()
        if value:
            return OK, value, ""
        return NONE, None, "기록 없음"
    # git config --get 은 키가 없을 때 말없이 1 을 낸다. 말이 있는 1 은 다른 실패다.
    if rc == 1 and not err.strip():
        return NONE, None, "기록 없음"
    return FAILED, None, err.strip() or "rc {}".format(rc)


def cmd_root(args: argparse.Namespace) -> int:
    rc, path, why = get_root(args.on)
    if rc == OK:
        print(path)
    else:
        print("{}: {}".format("뿌리 기록 없음" if rc == NONE else "뿌리를 읽지 못했다", why), file=sys.stderr)
    return rc


def cmd_set_root(args: argparse.Namespace) -> int:
    on = args.on
    if on is not None:
        path = args.path
        if not path.startswith("/"):
            print("--on 에는 서버의 절대경로를 줘야 한다: {}".format(path), file=sys.stderr)
            return USAGE
        rc, _, err = hc_exec(on, ["mkdir", "-p", path])
        if rc != 0:
            print("서버에서 폴더를 만들지 못했다: {}".format(err.strip() or "rc {}".format(rc)), file=sys.stderr)
            return FAILED
    else:
        path = os.path.realpath(os.path.expanduser(args.path))
        try:
            os.makedirs(path, exist_ok=True)
        except OSError as e:
            print("폴더를 만들지 못했다: {}".format(e), file=sys.stderr)
            return FAILED
    git_args = ["config", "--global", ROOT_KEY, path]
    rc, _, err = _git_on(on, git_args)
    if rc != 0:
        print("뿌리를 쓰지 못했다: {}".format(err.strip() or "rc {}".format(rc)), file=sys.stderr)
        return FAILED
    shown = ["git"] + git_args
    if on is not None:
        shown = ["hc", "exec", "--on", on] + shown
    print(" ".join(shlex.quote(a) for a in shown))
    return OK


def _dir_exists(on: Optional[str], path: str) -> Tuple[int, bool, str]:
    """(rc, 있는가, 사유). 없음과 «알 수 없음» 을 가른다 — 읽을 수 없는 자리는 없음이 아니다."""
    if on is None:
        try:
            st = os.stat(path)
        except FileNotFoundError:
            return OK, False, ""
        except OSError as e:
            return FAILED, False, str(e)
        return OK, stat.S_ISDIR(st.st_mode), ""
    # 서버: `test -d` 의 1 은 «없음». 그 밖의 비영은 확인 실패.
    rc, _, err = hc_exec(on, ["test", "-d", path])
    if rc == 0:
        return OK, True, ""
    if rc == 1 and not err.strip():
        return OK, False, ""
    return FAILED, False, err.strip() or "rc {}".format(rc)


def _git_c_locale(on: Optional[str], args: List[str]) -> Tuple[int, str, str]:
    """git 을 영어 메시지로 돌린다 — stderr 문장으로 «레포 아님» 을 가려야 해서."""
    if on is not None:
        return hc_exec(on, ["env", "LC_ALL=C", "git"] + args)
    if shutil.which("git") is None:
        return FAILED, "", "git 없음"
    env = dict(os.environ)
    env["LC_ALL"] = "C"
    return _run(["git"] + args, env=env)


def _origin_of(on: Optional[str], path: str) -> Tuple[int, Optional[str], str]:
    """(rc, origin, 사유). 자기 자신이 레포가 아니거나 origin 이 없으면 rc 1 — 읽다 실패한 것(4)과 가른다."""
    # 그 폴더가 레포의 맨 위여야 한다. 바깥 레포 안의 폴더는 바깥 레포의 origin 을 물려받으면 안 된다.
    rc, out, err = _git_c_locale(on, ["-C", path, "rev-parse", "--show-prefix"])
    if rc != 0:
        if rc == 128 and "not a git repository" in err:
            return NONE, None, err.strip()
        return FAILED, None, err.strip() or "rc {}".format(rc)
    if out.strip():
        return NONE, None, "레포의 맨 위가 아니다(바깥 레포 안의 폴더)"
    # 저장된 값 그대로 — `remote get-url` 은 insteadOf 로 다시 쓴 주소를 낸다.
    rc, out, err = _git_c_locale(on, ["-C", path, "config", "--local", "--get", "remote.origin.url"])
    if rc == 0:
        value = out.strip()
        return (OK, value, "") if value else (NONE, None, "origin 없음")
    if rc == 1 and not err.strip():
        return NONE, None, "origin 없음"
    return FAILED, None, err.strip() or "rc {}".format(rc)


def cmd_repo_path(args: argparse.Namespace) -> int:
    name = args.name
    if not name.strip() or name in (".", "..") or "/" in name:
        print("레포 이름은 폴더 하나의 이름이어야 한다: {!r}".format(name), file=sys.stderr)
        return USAGE
    on = args.on
    rc, root, why = get_root(on)
    if rc != OK:
        print("{}: {}".format("뿌리 기록 없음" if rc == NONE else "뿌리를 읽지 못했다", why), file=sys.stderr)
        return rc
    path = root.rstrip("/") + "/" + name
    rc, exists, why = _dir_exists(on, path)
    if rc != OK:
        print("폴더를 확인하지 못했다: {}".format(why), file=sys.stderr)
        return rc
    if exists and args.origin is not None:
        rc, current, why = _origin_of(on, path)
        if rc == FAILED:
            print("origin 을 읽지 못했다: {}".format(why), file=sys.stderr)
            return FAILED
        if rc == NONE or current != args.origin.strip():
            print(
                "{} 에 이미 다른 폴더가 있다 — 건드리지 않았다.\n  있는 origin: {}\n  원한 origin: {}".format(
                    path, current if current is not None else "(없음)", args.origin
                ),
                file=sys.stderr,
            )
            return REFUSED
    print(path)
    return OK


def _one_line(text: str) -> str:
    """여러 줄 사유를 경고 한 줄에 싣는다."""
    return " / ".join(line.strip() for line in text.strip().splitlines() if line.strip())


def _locate(worktree: str) -> Tuple[int, Optional[str], Optional[str], str]:
    """(rc, 공통 git 폴더, 관리 이름, 사유).

    경로가 링크된 worktree 의 맨 위면 rc 0 — 관리 폴더 `<common>/worktrees/<이름>` 의 이름을 낸다.
    메인 체크아웃이거나 worktree 의 맨 위가 아니면(안쪽 폴더) rc 3.
    레포 안이 아니면 rc 1, 그 밖에 읽지 못하면 rc 4.
    """
    path = os.path.abspath(os.path.expanduser(worktree))
    rc, out, err = _git_c_locale(
        None,
        ["-C", path, "rev-parse", "--path-format=absolute", "--git-dir", "--git-common-dir", "--show-toplevel"],
    )
    if rc != 0:
        why = _one_line(err) or "rc {}".format(rc)
        if rc == 128 and "not a git repository" in err:
            return NONE, None, None, why
        return FAILED, None, None, why
    lines = out.splitlines()
    if len(lines) != 3:
        return FAILED, None, None, "git rev-parse 출력을 읽지 못했다"
    git_dir, common, top = (os.path.realpath(x) for x in lines)
    if os.path.realpath(path) != top:
        return REFUSED, common, None, "worktree 의 맨 위가 아니다(안쪽 폴더)"
    if git_dir != common and os.path.dirname(git_dir) == os.path.join(common, "worktrees"):
        return OK, common, os.path.basename(git_dir), ""
    return REFUSED, common, None, "링크된 worktree 가 아니다(메인 체크아웃)"


def admin_name(worktree: str) -> Optional[str]:
    """링크된 worktree 의 git 관리 이름. 메인 체크아웃 · 레포 아님 · 읽기 실패면 None."""
    rc, _, name, _ = _locate(worktree)
    return name if rc == OK else None


def _config_write(prefix: List[str], args: List[str]) -> Tuple[int, str]:
    """`git <prefix> config --local <args>`. 잠금 실패면 쉬었다가 LOCK_RETRIES 번까지 다시 한다."""
    attempt = 0
    while True:
        rc, _, err = _git_c_locale(None, prefix + ["config", "--local"] + args)
        if rc == 0 or LOCK_ERROR not in err or attempt >= LOCK_RETRIES:
            return rc, err
        attempt += 1
        time.sleep(random.uniform(*LOCK_SLEEP_MS) / 1000.0)


def _remove_section(prefix: List[str], name: str) -> Tuple[int, str]:
    """`devbrew.worktree.<name>` 절을 통째로 지운다. 없는 절이면 끝난 것으로 본다."""
    rc, err = _config_write(prefix, ["--remove-section", "{}.{}".format(OWNER_SECTION, name)])
    if rc != 0 and "no such section" in err:
        return OK, ""
    return (OK, "") if rc == 0 else (FAILED, _one_line(err) or "rc {}".format(rc))


def own(
    worktree: str, session: Optional[str], epic: Optional[str], purpose: Optional[str]
) -> Tuple[int, str]:
    """worktree 의 주인을 적는다. (rc, 관리 이름 또는 사유).

    session 이 None 이면 `CLAUDE_CODE_SESSION_ID` 를 쓰고, 빈 값인 칸은 적지 않는다.
    쓰기 전에 그 절을 통째로 지워, 다시 쓰인 관리 이름이 옛 주인의 칸을 물려받지 않게 한다.
    """
    rc, _, name, why = _locate(worktree)
    if rc != OK:
        return (FAILED if rc == NONE else rc), why
    if session is None:
        session = os.environ.get(SESSION_ENV)
    prefix = ["-C", os.path.abspath(os.path.expanduser(worktree))]
    rc, why = _remove_section(prefix, name)
    if rc != OK:
        return FAILED, why
    created = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    values = {"session": session, "epic": epic, "purpose": purpose, "created": created}
    for field in OWNER_FIELDS:
        value = values[field]
        if not value:
            continue
        rc, err = _config_write(prefix, ["{}.{}.{}".format(OWNER_SECTION, name, field), value])
        if rc != 0:
            return FAILED, _one_line(err) or "rc {}".format(rc)
    return OK, name


def _owner_names(common: str) -> Tuple[int, List[str], str]:
    """(rc, 관리 이름들, 사유). 키가 없으면 rc 0 + 빈 목록 — 읽기 실패(4)와 가른다."""
    rc, out, err = _git_c_locale(
        None,
        ["--git-dir=" + common, "config", "--local", "--name-only", "--get-regexp", r"^devbrew\.worktree\."],
    )
    if rc == 1 and not err.strip():
        return OK, [], ""
    if rc != 0:
        return FAILED, [], _one_line(err) or "rc {}".format(rc)
    names = []  # type: List[str]
    head = OWNER_SECTION + "."
    for key in out.splitlines():
        if key.startswith(head) and "." in key[len(head):]:
            name = key[len(head):].rsplit(".", 1)[0]
            if name not in names:
                names.append(name)
    return OK, names, ""


def _repo_common(start: str) -> Tuple[int, Optional[str], str]:
    """(rc, 공통 git 폴더, 사유). start 가 레포 안이 아니면 rc 1, 그 밖에 읽지 못하면 rc 4."""
    rc, out, err = _git_c_locale(None, ["-C", start, "rev-parse", "--path-format=absolute", "--git-common-dir"])
    if rc == 0 and out.strip():
        return OK, os.path.realpath(out.strip()), ""
    why = _one_line(err) or "rc {}".format(rc)
    if rc == 128 and "not a git repository" in err:
        return NONE, None, why
    return FAILED, None, why


def _nearest_existing(path: str) -> str:
    """경로 자신, 없으면 남아 있는 가장 가까운 조상 폴더."""
    d = path
    while not os.path.isdir(d):
        parent = os.path.dirname(d)
        if parent == d:
            break
        d = parent
    return d


def _registered_name(common: str, path: str) -> Optional[str]:
    """폴더는 없어도 git 에 아직 등록된(prune 전) worktree 의 관리 이름."""
    admin_root = os.path.join(common, "worktrees")
    try:
        entries = sorted(os.listdir(admin_root))
    except OSError:
        return None
    target = os.path.realpath(path)
    for name in entries:
        try:
            with open(os.path.join(admin_root, name, "gitdir"), encoding="utf-8") as f:
                gitdir = f.read().strip()
        except OSError:
            continue
        if os.path.realpath(os.path.dirname(gitdir)) == target:
            return name
    return None


def _is_candidate(name: str, base: str) -> bool:
    """관리 이름이 basename 이거나 그 뒤에 숫자만 붙은 꼴인가(git 이 겹친 이름에 숫자를 붙인다)."""
    if not name.startswith(base):
        return False
    rest = name[len(base):]
    return all(c in "0123456789" for c in rest)


def _drop(common: str, name: str) -> Tuple[int, str]:
    rc, why = _remove_section(["--git-dir=" + common], name)
    return (OK, name) if rc == OK else (FAILED, why)


def disown(worktree: str, repo: Optional[str] = None) -> Tuple[int, str]:
    """worktree 의 주인 기록을 지운다. (rc, 지운 관리 이름 · 없으면 빈 글 · 실패면 사유).

    경로가 링크된 worktree 의 맨 위면 관리 이름으로 지운다. 레포 안의 다른 폴더(메인 체크아웃 ·
    worktree 의 안쪽 폴더)면 우리 기록이 아니므로 아무것도 지우지 않고 rc 0.
    이미 지워졌으면 레포를 repo 에서, 없으면 경로 자신(남은 가장 가까운 조상)에서만 찾는다 —
    지금 폴더(cwd)는 보지 않는다. 레포를 찾지 못하면 «없음» 이 아니라 rc 4.
    그 레포에서 아직 등록된(prune 전) 경로면 그 관리 이름으로, 아니면 관리 폴더가 없는 키 가운데
    이름이 basename 이거나 그 뒤에 숫자만 붙은 것을 지운다 — 후보가 둘 이상이면 아무것도
    지우지 않고 rc 4. 지울 키가 없으면 rc 0.
    """
    path = os.path.abspath(os.path.expanduser(worktree))
    if os.path.isdir(path):
        rc, common, name, why = _locate(path)
        if rc == OK:
            return _drop(common, name)
        if rc == REFUSED:
            # .git 파일만 사라진 채 등록이 남은 자리는 그 관리 이름으로 지운다
            name = _registered_name(common, path)
            return _drop(common, name) if name is not None else (OK, "")
        if rc == FAILED or repo is None:
            return FAILED, "{} 의 레포를 확인하지 못했다: {}".format(path, why)
    if repo is not None:
        rc, common, why = _repo_common(os.path.abspath(os.path.expanduser(repo)))
    else:
        rc, common, why = _repo_common(_nearest_existing(path))
    if rc != OK:
        return FAILED, "{} 가 어느 레포의 worktree 였는지 찾지 못했다(--repo 로 알려 줄 수 있다): {}".format(path, why)
    name = _registered_name(common, path)
    if name is not None:
        return _drop(common, name)
    rc, names, why = _owner_names(common)
    if rc != OK:
        return FAILED, why
    base = os.path.basename(path.rstrip("/"))
    candidates = [
        n for n in names if _is_candidate(n, base) and not os.path.isdir(os.path.join(common, "worktrees", n))
    ]
    if not candidates:
        return OK, ""
    if len(candidates) > 1:
        return FAILED, "후보가 여럿이라 지우지 않았다: {}".format(", ".join(candidates))
    return _drop(common, candidates[0])


def cmd_own(args: argparse.Namespace) -> int:
    rc, msg = own(args.worktree, args.session, args.epic, args.purpose)
    if rc == OK:
        print("{}.{}".format(OWNER_SECTION, msg))
    elif rc == REFUSED:
        print("주인 기록을 두지 않는다 — {}: {}".format(args.worktree, msg), file=sys.stderr)
    else:
        print("주인 기록을 적지 못했다: {}".format(msg), file=sys.stderr)
    return rc


def cmd_disown(args: argparse.Namespace) -> int:
    rc, msg = disown(args.worktree, args.repo)
    if rc == OK:
        if msg:
            print("{}.{}".format(OWNER_SECTION, msg))
    else:
        print("주인 기록을 지우지 못했다: {}".format(msg), file=sys.stderr)
    return rc


def server_name(value: str) -> str:
    """`--on` 값. 빈 값 · 공백뿐인 값은 사용법 오류(rc 2) — 비어 있으면 이 기계로 새어 들어간다."""
    if not value.strip():
        raise argparse.ArgumentTypeError("서버 이름이 비었다")
    return value


def build_parser() -> argparse.ArgumentParser:
    ap = argparse.ArgumentParser(prog="workspace.py", description="devbrew 작업 자리 약속")
    sub = ap.add_subparsers(dest="command", required=True)

    p = sub.add_parser("root", help="작업 뿌리를 낸다")
    p.add_argument("--on", type=server_name, default=None, help="서버 이름(hc exec --on)")
    p.set_defaults(func=cmd_root)

    p = sub.add_parser("set-root", help="작업 뿌리를 바꿔 쓴다")
    p.add_argument("path")
    p.add_argument("--on", type=server_name, default=None, help="서버 이름(hc exec --on)")
    p.set_defaults(func=cmd_set_root)

    p = sub.add_parser("repo-path", help="뿌리 아래 레포 자리를 낸다")
    p.add_argument("name", help="레포 이름(폴더 하나)")
    p.add_argument("--origin", default=None, help="있는 폴더의 origin 이 이 주소여야 한다")
    p.add_argument("--on", type=server_name, default=None, help="서버 이름(hc exec --on)")
    p.set_defaults(func=cmd_repo_path)

    p = sub.add_parser("own", help="worktree 의 주인을 적는다")
    p.add_argument("--worktree", required=True, help="worktree 경로(상대경로면 지금 폴더 기준)")
    p.add_argument("--session", default=None, help="세션 id(없으면 CLAUDE_CODE_SESSION_ID)")
    p.add_argument("--epic", default=None, help="로드맵/에픽")
    p.add_argument("--purpose", default=None, help="쓰임")
    p.set_defaults(func=cmd_own)

    p = sub.add_parser("disown", help="worktree 의 주인 기록을 지운다")
    p.add_argument("--worktree", required=True, help="worktree 경로(지워졌어도 된다)")
    p.add_argument("--repo", default=None, help="지워진 worktree 의 레포(경로로 찾지 못할 때)")
    p.set_defaults(func=cmd_disown)
    return ap


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
