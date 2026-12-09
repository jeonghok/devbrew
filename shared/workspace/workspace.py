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

`--on <서버>` 는 herdr-core 의 `hc exec --on <서버>` 로 그 서버에서 같은 일을 한다. `hc` 가 없으면 rc 4.

종료 코드: 0 = 끝남 · 1 = 기록 없음 · 2 = 사용법 오류 · 3 = 거부 · 4 = 실패.
"""
import argparse
import os
import shlex
import shutil
import stat
import subprocess
import sys
from typing import List, Optional, Tuple

ROOT_KEY = "devbrew.workspaceRoot"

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
    return ap


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
