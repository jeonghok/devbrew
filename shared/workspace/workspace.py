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
      그 자리에 폴더가 아닌 것(파일 등)이 있으면 rc 3. 폴더가 있고 --origin 을 주었는데 그 폴더가
      레포의 맨 위가 아니거나 · origin 이 없거나 · --origin 과 다르면 폴더를 건드리지 않고 rc 3.

  own --worktree <경로> [--session <id>] [--epic <로드맵/에픽>] [--purpose <글>] [--pid <번호>] [--tmp <절대경로>]
      그 worktree 의 주인을 레포의 공유 설정에 `devbrew.worktree.<관리 이름>.*` 로 적는다.
      `--session` 이 없으면 `CLAUDE_CODE_SESSION_ID`, 그것도 없으면 session 칸을 쓰지 않는다.
      `--pid`(만든 세션의 프로세스 번호)가 없으면 `CLAUDE_PID` 를 쓴다. 빈 값이거나 숫자가 아니면 pid 칸을
      쓰지 않는다. `--tmp` 는 짝 임시 폴더의 절대경로다.
      메인 체크아웃이거나 worktree 의 맨 위가 아니면(안쪽 폴더) rc 3.
  disown --worktree <경로> [--repo <레포>]
      그 worktree 의 주인 기록을 지운다. 지울 기록이 없으면 rc 0.
      지워진 worktree 는 --repo, 없으면 경로 자신(남은 조상)으로 레포를 찾는다. 못 찾으면 rc 4.
  disown --name <관리 이름> --repo <레포>
      지우기 전에 잡아 둔 관리 이름의 기록만 짐작 없이 지운다. 틀린 꼴의 이름 · --worktree 와 함께 ·
      --repo 없음은 rc 2.

  list [--json] [--brief] [--repo <경로>]…
      뿌리 바로 아래 레포 + --repo 의 worktree 마다 중첩 · 잠김 · 사라짐 · 세션 · 안 커밋한 변경 ·
      머지됨 · 주인을 낸다. 뿌리 기록이 없으면 지금 레포를 함께 보고 그 사실을 낸다. 읽기만 한다.
      읽지 못한 원천은 칸마다 「알 수 없음 — 사유」로 낸다. 읽지 못한 원천이 있어도 rc 0.
      사용법 오류는 2, 예상 못 한 오류는 4.
      --brief 는 세션 · 안 커밋한 변경 · 머지됨을 읽지 않는다(그 칸은 「알 수 없음」) — worktree 가
      많으면 전체 목록이 몇 초 걸린다(실측은 workspace-convention.md).

`--on <서버>` 는 herdr-core 의 `hc exec --on <서버>` 로 그 서버에서 같은 일을 한다. `hc` 가 없으면 rc 4.

종료 코드: 0 = 끝남 · 1 = 기록 없음 · 2 = 사용법 오류 · 3 = 거부 · 4 = 실패.
"""
import argparse
import calendar
import datetime
import json
import os
import random
import secrets
import shlex
import shutil
import stat
import subprocess
import sys
import time
from typing import Dict, List, Optional, Tuple

ROOT_KEY = "devbrew.workspaceRoot"
OWNER_SECTION = "devbrew.worktree"
OWNER_FIELDS = ("session", "epic", "purpose", "created", "pid", "tmp")
SESSION_ENV = "CLAUDE_CODE_SESSION_ID"
PID_ENV = "CLAUDE_PID"  # 만든 Claude 세션의 프로세스 번호

# 설정 파일 잠금이 잡혀 있으면 20–120ms 쉬고 다시 한다 — 여럿이 함께 써도 키가 사라지지 않게.
LOCK_RETRIES = 30
LOCK_SLEEP_MS = (20, 120)
LOCK_ERROR = "could not lock config file"

HC_ABSENT = "hc 없음"  # `hc` 명령이 없을 때의 사유 — 부르는 쪽이 「hc 실패」 와 이 글로 가른다

OK, NONE, USAGE, REFUSED, FAILED = 0, 1, 2, 3, 4

# 바깥 명령 하나가 넘지 않을 시간(초). 넘으면 죽이고 rc 4 + 사유 — 멈춘 lsof · hc 가 목록을 붙잡지 않게.
RUN_TIMEOUT_S = 20.0


def _run(
    cmd: List[str],
    cwd: Optional[str] = None,
    env: Optional[dict] = None,
    timeout: Optional[float] = None,
) -> Tuple[int, str, str]:
    """명령을 돌린다. timeout 이 없으면 RUN_TIMEOUT_S(부를 때 읽는다)."""
    limit = RUN_TIMEOUT_S if timeout is None else timeout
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
            timeout=limit,
        )
    except subprocess.TimeoutExpired:
        return FAILED, "", "{} 이 {:g}초 안에 끝나지 않았다".format(os.path.basename(cmd[0]), limit)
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
        return FAILED, "", HC_ABSENT
    cmd = [hc, "exec", "--on", server]
    if cwd is not None:
        cmd += ["--cwd", cwd]
    if timeout is not None:
        cmd += ["--timeout", str(timeout)]
        # hc 가 스스로 끊을 시간보다 먼저 죽이지 않는다
        return _run(cmd + argv, timeout=timeout + RUN_TIMEOUT_S)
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
        if not value:
            return NONE, None, "기록 없음"
        if not value.startswith("/"):
            return FAILED, None, "절대경로가 아니다: {} — set-root 로 다시 적는다".format(value)
        return OK, value, ""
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


PATH_NONE, PATH_DIR, PATH_OTHER = "none", "dir", "other"


def _path_kind(on: Optional[str], path: str) -> Tuple[int, str, str]:
    """(rc, 없음 · 폴더 · 폴더 아닌 것, 사유). 없음과 «알 수 없음» 을 가른다 — 읽을 수 없는 자리는 없음이 아니다."""
    if on is None:
        try:
            st = os.stat(path)
        except FileNotFoundError:
            return OK, PATH_NONE, ""
        except OSError as e:
            return FAILED, PATH_NONE, str(e)
        return OK, PATH_DIR if stat.S_ISDIR(st.st_mode) else PATH_OTHER, ""
    # 서버: `test -e` · `test -d` 의 1 은 «아니다». 그 밖의 비영은 확인 실패.
    kind = PATH_NONE
    for flag, yes in (("-e", PATH_OTHER), ("-d", PATH_DIR)):
        rc, _, err = hc_exec(on, ["test", flag, path])
        if rc == 0:
            kind = yes
            continue
        if rc == 1 and not err.strip():
            return OK, kind, ""
        return FAILED, PATH_NONE, err.strip() or "rc {}".format(rc)
    return OK, kind, ""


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
    rc, kind, why = _path_kind(on, path)
    if rc != OK:
        print("폴더를 확인하지 못했다: {}".format(why), file=sys.stderr)
        return rc
    if kind == PATH_OTHER:
        print("{} 에 폴더가 아닌 것이 있다 — 건드리지 않았다.".format(path), file=sys.stderr)
        return REFUSED
    if kind == PATH_DIR and args.origin is not None:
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
    worktree: str,
    session: Optional[str],
    epic: Optional[str],
    purpose: Optional[str],
    pid: Optional[str] = None,
    tmp: Optional[str] = None,
) -> Tuple[int, str]:
    """worktree 의 주인을 적는다. (rc, 관리 이름 또는 사유).

    session 이 None 이면 `CLAUDE_CODE_SESSION_ID` 를, pid 가 None 이면 `CLAUDE_PID` 를 쓰고, 빈 값인 칸은
    적지 않는다.
    쓰기 전에 그 절을 통째로 지워, 다시 쓰인 관리 이름이 옛 주인의 칸을 물려받지 않게 한다.
    칸을 쓰다 실패하면 그 절을 다시 지워 반쪽 기록을 남기지 않는다(그 지우기도 실패하면 사유에 함께 적는다).
    """
    rc, _, name, why = _locate(worktree)
    if rc != OK:
        return (FAILED if rc == NONE else rc), why
    if session is None:
        session = os.environ.get(SESSION_ENV)
    if pid is None:
        pid = os.environ.get(PID_ENV)
    if pid and not (pid.isascii() and pid.isdigit()):
        pid = None  # 프로세스 번호가 아닌 값은 적지 않는다 — 읽는 쪽에는 「모름」 이 된다
    prefix = ["-C", os.path.abspath(os.path.expanduser(worktree))]
    rc, why = _remove_section(prefix, name)
    if rc != OK:
        return FAILED, why
    created = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    values = {
        "session": session, "epic": epic, "purpose": purpose, "created": created,
        "pid": pid, "tmp": tmp,
    }
    for field in OWNER_FIELDS:
        value = values[field]
        if not value:
            continue
        rc, err = _config_write(prefix, ["{}.{}.{}".format(OWNER_SECTION, name, field), value])
        if rc != 0:
            why = _one_line(err) or "rc {}".format(rc)
            undo_rc, undo_why = _remove_section(prefix, name)
            if undo_rc != OK:
                why += " — 반쪽 기록도 지우지 못했다: " + undo_why
            return FAILED, why
    return OK, name


def set_owner_field(worktree: str, field: str, value: str) -> Tuple[int, str]:
    """있는 주인 기록의 칸 하나만 바꾼다. (rc, 관리 이름 또는 사유).

    기록이 없으면 rc 1 — 칸 하나짜리 기록을 새로 만들지 않는다.
    """
    rc, common, name, why = _locate(worktree)
    if rc != OK:
        return (FAILED if rc == NONE else rc), why
    return _set_field(["-C", os.path.abspath(os.path.expanduser(worktree))], common, name, field, value)


def set_owner_field_by_name(name: str, field: str, value: str, repo: str) -> Tuple[int, str]:
    """`set_owner_field` 와 같되 관리 이름으로 고른다 — 워크트리가 이미 없어도 된다. 틀린 꼴의 이름은 rc 2."""
    if not valid_admin_name(name):
        return USAGE, "관리 이름의 꼴이 아니다: {!r}".format(name)
    rc, common, why = _repo_common(os.path.abspath(os.path.expanduser(repo)))
    return _set_field(["--git-dir=" + common], common, name, field, value) if rc == OK else (FAILED, why)


def _set_field(prefix: List[str], common: str, name: str, field: str, value: str) -> Tuple[int, str]:
    rc, records, why = _owner_records(common)
    if rc != OK:
        return FAILED, why
    if name not in records:
        return NONE, "주인 기록이 없다: {}".format(name)
    rc, err = _config_write(prefix, ["{}.{}.{}".format(OWNER_SECTION, name, field), value])
    if rc != 0:
        return FAILED, _one_line(err) or "rc {}".format(rc)
    return OK, name


def _owner_records(common: str) -> Tuple[int, Dict[str, Dict[str, str]], str]:
    """(rc, {관리 이름: {칸: 값}}, 사유). 키가 없으면 rc 0 + 빈 사전 — 읽기 실패(4)와 가른다."""
    rc, out, err = _git_c_locale(
        None,
        ["--git-dir=" + common, "config", "--local", "-z", "--get-regexp", r"^devbrew\.worktree\."],
    )
    if rc == 1 and not err.strip():
        return OK, {}, ""
    if rc != 0:
        return FAILED, {}, _one_line(err) or "rc {}".format(rc)
    records = {}  # type: Dict[str, Dict[str, str]]
    head = OWNER_SECTION + "."
    # -z: 항목마다 «키\n값\0» — 값에 공백 · 줄바꿈이 있어도 갈린다
    for entry in out.split("\0"):
        key, _, value = entry.partition("\n")
        if key.startswith(head) and "." in key[len(head):]:
            name, field = key[len(head):].rsplit(".", 1)
            records.setdefault(name, {})[field] = value
    return OK, records, ""


def _owner_names(common: str) -> Tuple[int, List[str], str]:
    """(rc, 관리 이름들, 사유). 키가 없으면 rc 0 + 빈 목록 — 읽기 실패(4)와 가른다."""
    rc, records, why = _owner_records(common)
    return rc, list(records), why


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


def _admin_dirs(common: str) -> Tuple[Optional[List[str]], Dict[str, str], Dict[str, str], str]:
    """(관리 이름들, {worktree 실경로: 관리 이름}, {gitdir 을 못 읽은 관리 이름: 사유}, 사유).

    `<common>/worktrees/<이름>/gitdir` 의 폴더가 그 worktree 의 경로다 — worktree 폴더가 지워져도
    (prune 전) 이어진다. 관리 폴더 목록을 읽지 못하면 이름들이 None.
    """
    admin_root = os.path.join(common, "worktrees")
    try:
        entries = sorted(os.listdir(admin_root))
    except FileNotFoundError:
        return [], {}, {}, ""
    except OSError as e:
        return None, {}, {}, str(e)
    names = []  # type: List[str]
    by_path = {}  # type: Dict[str, str]
    unread = {}  # type: Dict[str, str]
    for name in entries:
        if not os.path.isdir(os.path.join(admin_root, name)):
            continue
        names.append(name)
        try:
            with open(os.path.join(admin_root, name, "gitdir"), encoding="utf-8") as f:
                gitdir = f.read().strip()
        except (OSError, ValueError) as e:
            # UTF-8 아닌 gitdir 은 UnicodeDecodeError(ValueError) — 목록 전체를 멈추지 않고 그 이름의 사유로 남긴다
            unread[name] = str(e)
            continue
        # worktree.useRelativePaths 면 관리 폴더 기준 상대경로가 적힌다 — 지금 폴더 기준으로 풀면 안 된다
        gitdir = os.path.join(admin_root, name, gitdir)
        by_path.setdefault(os.path.realpath(os.path.dirname(gitdir)), name)
    return names, by_path, unread, ""


def _is_candidate(name: str, base: str) -> bool:
    """관리 이름이 basename 이거나 그 뒤에 숫자만 붙은 꼴인가(git 이 겹친 이름에 숫자를 붙인다)."""
    if not name.startswith(base):
        return False
    rest = name[len(base):]
    return all(c in "0123456789" for c in rest)


def _drop(common: str, name: str) -> Tuple[int, str]:
    rc, why = _remove_section(["--git-dir=" + common], name)
    return (OK, name) if rc == OK else (FAILED, why)


def valid_admin_name(name: str) -> bool:
    """git 관리 이름의 꼴인가 — 폴더 한 마디(`/` 없음 · `.` · `..` 아님)이고 공백 · 제어 문자가 없다."""
    if not name or name in (".", "..") or "/" in name:
        return False
    return not any(c.isspace() or ord(c) < 32 or ord(c) == 127 for c in name)


def disown_name(name: str, repo: str) -> Tuple[int, str]:
    """관리 이름 name 의 주인 기록을 짐작 없이 지운다. (rc, 그 이름 · 실패면 사유).

    worktree 를 스스로 지우는 쪽이 지우기 전에 잡아 둔 이름을 준다. 틀린 꼴의 이름은 rc 2,
    레포를 찾지 못하면 rc 4. 지울 기록이 없어도 rc 0.
    """
    if not valid_admin_name(name):
        return USAGE, "관리 이름의 꼴이 아니다: {!r}".format(name)
    rc, common, why = _repo_common(os.path.abspath(os.path.expanduser(repo)))
    if rc != OK:
        return FAILED, "{} 의 레포를 찾지 못했다: {}".format(repo, why)
    return _drop(common, name)


def disown(worktree: str, repo: Optional[str] = None) -> Tuple[int, str]:
    """worktree 의 주인 기록을 지운다.

    돌려주는 값은 (rc, 찾은 관리 이름 — 그 기록이 있었는지와 상관없다 · 지울 이름을 못 찾았으면 빈 글 ·
    실패면 사유). 지울 키가 없으면 rc 0.

    경로가 있을 때: 링크된 worktree 의 맨 위면 관리 이름으로 지운다. 레포 안의 다른 폴더(메인 체크아웃 ·
    worktree 의 안쪽 폴더)면 우리 기록이 아니므로 아무것도 지우지 않고 rc 0. 단, git 에 아직 등록된
    worktree 자리(.git 파일만 사라져 안쪽 폴더로 읽히는 자리 포함)면 그 관리 이름으로 지운다.

    이미 지워졌을 때: 레포를 repo 에서, 없으면 경로 자신(남은 가장 가까운 조상)에서만 찾는다 —
    지금 폴더(cwd)는 보지 않는다. 레포를 찾지 못하면 «없음» 이 아니라 rc 4.
    그 레포에서 아직 등록된(prune 전) 경로면 그 관리 이름으로, 아니면 관리 폴더가 없는 키 가운데
    이름이 basename 이거나 그 뒤에 숫자만 붙은 것을 지운다 — 후보가 둘 이상이면 아무것도
    지우지 않고 rc 4. 관리 폴더 목록을 읽지 못하면 짐작하지 않고 rc 4.

    스스로 지우는 쪽은 지우기 전에 관리 이름을 잡아 disown_name 으로 지운다 — 이 짐작은 그 이름이 없을 때만 쓴다.
    """
    path = os.path.abspath(os.path.expanduser(worktree))
    common = None  # type: Optional[str]
    refused = False   # 레포 안의 폴더지만 링크된 worktree 의 맨 위가 아니다(메인 체크아웃 · 안쪽 폴더)
    if os.path.isdir(path):
        rc, located, name, why = _locate(path)
        if rc == OK:
            return _drop(located, name)
        if rc == REFUSED:
            common, refused = located, True
        elif rc == FAILED or repo is None:
            return FAILED, "{} 의 레포를 확인하지 못했다: {}".format(path, why)
    if common is None:
        if repo is not None:
            rc, common, why = _repo_common(os.path.abspath(os.path.expanduser(repo)))
        else:
            rc, common, why = _repo_common(_nearest_existing(path))
        if rc != OK:
            return FAILED, "{} 가 어느 레포의 worktree 였는지 찾지 못했다(--repo 로 알려 줄 수 있다): {}".format(path, why)
    admin_names, by_path, _, admin_why = _admin_dirs(common)
    if admin_names is None:
        return FAILED, "관리 폴더 목록을 읽지 못해 지우지 않았다: {}".format(admin_why)
    # 아직 등록된(prune 전) 경로 — .git 파일만 사라진 자리도 여기서 그 관리 이름으로 찾는다
    name = by_path.get(os.path.realpath(path))
    if name is not None:
        return _drop(common, name)
    if refused:
        return OK, ""
    rc, names, why = _owner_names(common)
    if rc != OK:
        return FAILED, why
    base = os.path.basename(path.rstrip("/"))
    live = set(admin_names)
    candidates = [n for n in names if _is_candidate(n, base) and n not in live]
    if not candidates:
        return OK, ""
    if len(candidates) > 1:
        return FAILED, "후보가 여럿이라 지우지 않았다: {}".format(", ".join(candidates))
    return _drop(common, candidates[0])


def cmd_own(args: argparse.Namespace) -> int:
    rc, msg = own(args.worktree, args.session, args.epic, args.purpose, args.pid, args.tmp)
    if rc == OK:
        print("{}.{}".format(OWNER_SECTION, msg))
    elif rc == REFUSED:
        print("주인 기록을 두지 않는다 — {}: {}".format(args.worktree, msg), file=sys.stderr)
    else:
        print("주인 기록을 적지 못했다: {}".format(msg), file=sys.stderr)
    return rc


def cmd_disown(args: argparse.Namespace) -> int:
    if args.name is not None:
        if args.repo is None:
            print("--name 에는 --repo 를 함께 줘야 한다 — 지금 폴더로 레포를 짐작하지 않는다", file=sys.stderr)
            return USAGE
        rc, msg = disown_name(args.name, args.repo)
    else:
        rc, msg = disown(args.worktree, args.repo)
    if rc == OK:
        if msg:
            print("{}.{}".format(OWNER_SECTION, msg))
    else:
        print("주인 기록을 지우지 못했다: {}".format(msg), file=sys.stderr)
    return rc


# ── 목록 ──────────────────────────────────────────────────────────────
# 칸마다 셋을 가른다: 값 · 기록 없음 · 알 수 없음(사유). 읽지 못한 원천을 빈 값으로 내지 않는다.

UNKNOWN = "알 수 없음 — "
CREATED_FORMAT = "%Y-%m-%dT%H:%M:%SZ"
STALE_SLACK_S = 2
BRIEF_SKIPPED = "--brief 라 읽지 않았다"


def _unknown(why: str) -> str:
    return UNKNOWN + why


def hc_sessions() -> Tuple[Optional[List[dict]], str]:
    """`hc ls --json --all` 의 live 터미널 [{address, cwd}]. 원천 없음 · 실패 → (None, 사유)."""
    hc = shutil.which("hc")
    if hc is None:
        return None, HC_ABSENT
    rc, out, err = _run([hc, "ls", "--json", "--all"])
    if rc != 0:
        return None, "hc ls 실패: {}".format(_one_line(err) or "rc {}".format(rc))
    try:
        data = json.loads(out)
    except ValueError as e:
        return None, "hc ls 출력을 읽지 못했다: {}".format(e)
    terminals = data.get("terminals") if isinstance(data, dict) else None
    if not isinstance(terminals, list):
        return None, "hc ls 출력에 terminals 목록이 없다"
    seen = []
    for t in terminals:
        if not isinstance(t, dict) or t.get("state") != "live":
            continue
        cwd = t.get("cwd")
        if not isinstance(cwd, str) or not cwd:
            # 작업 폴더를 모르는 live 세션은 어느 worktree 것인지 모른다 — 「없음」 으로 접지 않는다
            return None, "live 터미널 {} 의 작업 폴더가 없다".format(t.get("address"))
        seen.append({"address": str(t.get("address")), "cwd": cwd})
    return seen, ""


def process_cwds() -> Tuple[Optional[List[dict]], str]:
    """claude 프로세스들의 작업 폴더 [{pid, cwd}]. claude 가 없으면 ([], "") — 읽었고 없다.

    `ps` 에서 실행 이름의 마지막 성분이 `claude` 인 pid 를 골라 `lsof` 한 번으로 읽는다
    (`lsof -c claude` 는 이 Mac 에서 아무것도 내지 않는다 — 2026-12-10 실측).
    """
    lsof = shutil.which("lsof")
    if lsof is None:
        return None, "lsof 없음"
    ps = shutil.which("ps")
    if ps is None:
        return None, "ps 없음"
    rc, out, err = _run([ps, "-axo", "pid=,stat=,comm="])
    if rc != 0:
        return None, "ps 실패: {}".format(_one_line(err) or "rc {}".format(rc))
    pids = []
    for line in out.splitlines():
        parts = line.strip().split(None, 2)
        # 좀비(Z)는 작업 폴더가 없다 — 세지 않는다
        if len(parts) == 3 and parts[0].isdigit() and not parts[1].startswith("Z"):
            if os.path.basename(parts[2].strip()) == "claude":
                pids.append(parts[0])
    if not pids:
        return [], ""
    rc, out, err = _run([lsof, "-a", "-p", ",".join(pids), "-d", "cwd", "-Fpn"])
    # 그새 끝난 pid 가 하나라도 있으면 lsof 는 rc 1 을 낸다 — 찾은 것은 읽고, 빠진 pid 는 아래에서 가른다.
    if rc not in (0, 1):
        return None, "lsof 실패: {}".format(_one_line(err) or "rc {}".format(rc))
    seen = []
    pid = None
    for line in out.splitlines():
        if line.startswith("p"):
            pid = line[1:]
        elif line.startswith("n") and pid is not None:
            seen.append({"pid": pid, "cwd": line[1:]})
    got = {s["pid"] for s in seen}
    unread = []
    for pid in pids:
        if pid in got:
            continue
        rc, now, _err = _run([ps, "-o", "pid=,stat=", "-p", pid])
        if rc == 0 and now.split()[1:2] and now.split()[1].startswith("Z"):
            continue  # 그새 끝났고 부모가 아직 거두지 않았다
        # 있는지는 ps 뒤에 본다 — ps 를 부르는 사이에 끝나고 거둬진 것도 여기서 걸린다
        try:
            os.kill(int(pid), 0)
        except ProcessLookupError:
            continue  # 그새 끝났다 — 세션이 아니다
        except OSError:
            pass  # 권한 없음 — 살아 있다
        unread.append(pid)
    if unread:
        # 살아 있는데 작업 폴더를 못 읽은 claude 는 「세션 없음」 이 아니다
        detail = _one_line(err)
        return None, "claude 프로세스 {} 의 작업 폴더를 읽지 못했다{}".format(
            ", ".join(unread), ": " + detail if detail else ""
        )
    return seen, ""


def _repos_under(root: str) -> Tuple[Optional[List[str]], str]:
    """뿌리 바로 아래에서 `.git` 이 있는 폴더들. 뿌리를 못 읽으면 (None, 사유).
    뿌리 폴더가 없으면 `([], 사유)`.

    `.git` 을 확인하지 못한 폴더(권한)는 넣는다 — 레포 단위 오류로 드러나게.
    """
    try:
        names = sorted(os.listdir(root))
    except FileNotFoundError:
        return [], "뿌리 폴더가 없다"
    except OSError as e:
        return None, str(e)
    found = []
    for name in names:
        path = os.path.join(root, name)
        if not os.path.isdir(path):
            continue
        try:
            os.lstat(os.path.join(path, ".git"))
        except (FileNotFoundError, NotADirectoryError):
            continue
        except OSError:
            pass
        found.append(path)
    return found, ""


def _parse_porcelain(text: str) -> List[dict]:
    items = []  # type: List[dict]
    cur = None  # type: Optional[dict]
    for line in text.split("\n"):
        if not line:
            cur = None
            continue
        key, _, value = line.partition(" ")
        if key == "worktree":
            cur = {"path": value, "head": None, "branch": None, "bare": False, "locked": None, "prunable": False}
            items.append(cur)
        elif cur is None:
            continue
        elif key == "HEAD":
            cur["head"] = value
        elif key == "branch":
            cur["branch"] = value[len("refs/heads/"):] if value.startswith("refs/heads/") else value
        elif key == "bare":
            cur["bare"] = True
        elif key == "locked":
            cur["locked"] = value
        elif key == "prunable":
            cur["prunable"] = True
    return items


def _default_ref(common: str) -> Tuple[Optional[str], str]:
    """기본 브랜치를 그때 도출한다 — `refs/remotes/origin/HEAD` 가 가리키는 곳."""
    rc, out, err = _git_c_locale(None, ["--git-dir=" + common, "symbolic-ref", "-q", "refs/remotes/origin/HEAD"])
    if rc == 0 and out.strip():
        return out.strip(), ""
    why = "기본 브랜치를 정하지 못했다"
    detail = _one_line(err)
    return None, "{}: {}".format(why, detail) if detail else why


def _merged_cell(common: str, wt: dict, default_ref: Optional[str], default_why: str) -> dict:
    if wt["branch"] is None:
        return {"value": None, "reason": "브랜치가 없다(detached HEAD)"}
    if default_ref is None:
        return {"value": None, "reason": _unknown(default_why)}
    rc, _, err = _git_c_locale(
        None, ["--git-dir=" + common, "merge-base", "--is-ancestor", wt["head"] or "HEAD", default_ref]
    )
    if rc in (0, 1) and not err.strip():
        return {"value": rc == 0, "reason": None}
    return {"value": None, "reason": _unknown(_one_line(err) or "rc {}".format(rc))}


def _skipped_value() -> dict:
    return {"value": None, "reason": _unknown(BRIEF_SKIPPED)}


def _filter_overrides(path: str) -> Tuple[Optional[List[Tuple[str, str]]], str]:
    """그 worktree 설정의 filter 드라이버마다 clean · process 를 빈 값으로, required 를 false 로 덮는
    (키, 값) 쌍들 — required 드라이버가 빈 clean 으로 실패하지 않게(그러면 칸이 「알 수 없음」 이 된다).

    racy 항목(색인보다 늦게 바뀐 듯한 파일)은 diff-files 도 내용을 다시 읽어 clean 필터를 돌린다
    (2026-12-10 실측, git 2.54). 드라이버는 설정에서만 정의되므로 설정의 이름을 모두 덮는다.
    """
    rc, out, err = _git_c_locale(
        None, ["--no-optional-locks", "-C", path, "config", "--name-only", "-z", "--get-regexp", r"^filter\."]
    )
    if rc == 1 and not err.strip():
        return [], ""
    if rc != 0:
        return None, _one_line(err) or "rc {}".format(rc)
    names = []  # type: List[str]
    for key in out.split("\0"):
        if key.startswith("filter.") and key.count(".") >= 2:
            name = key[len("filter."):].rsplit(".", 1)[0]
            if name not in names:
                names.append(name)
    pairs = []  # type: List[Tuple[str, str]]
    for name in names:
        for field, value in (("clean", ""), ("process", ""), ("required", "false")):
            pairs.append(("filter.{}.{}".format(name, field), value))
    return pairs, ""


ENV_CONFIG_PROBE_KEY = "devbrew.envconfigprobe"
ENV_CONFIG_DEAF = "이 git 이 GIT_CONFIG_COUNT 설정을 받지 않아 필터를 끄지 못했다"
_env_config_ok = None  # type: Optional[Tuple[bool, str]]


def _config_env(pairs: List[Tuple[str, str]]) -> dict:
    """pairs 를 GIT_CONFIG_COUNT · GIT_CONFIG_KEY_<n> · GIT_CONFIG_VALUE_<n> 로 실은 환경(LC_ALL=C).

    `-c 키=값` 은 git 이 첫 «=» 에서 자른다 — 드라이버 이름에 «=» 가 있으면 그 드라이버가 덮이지 않는다.
    환경변수는 키와 값이 따로 간다(git 2.31+). 이미 있는 항목 뒤에 붙인다.
    """
    env = dict(os.environ)
    env["LC_ALL"] = "C"
    try:
        n = int(env.get("GIT_CONFIG_COUNT") or "0")
    except ValueError:
        n = 0
    for key, value in pairs:
        env["GIT_CONFIG_KEY_{}".format(n)] = key
        env["GIT_CONFIG_VALUE_{}".format(n)] = value
        n += 1
    env["GIT_CONFIG_COUNT"] = str(n)
    return env


def _env_config_honored() -> Tuple[bool, str]:
    """(이 git 이 환경변수 설정을 받는가, 아니면 사유) — 한 번 재고 기억한다.

    탐침이 실패하면(rc ≠ 0) 그 사유를 싣는다. 받지 않는다고 적는 것은 탐침이 돌았는데 값이 다를 때
    (키가 없다는 말 없는 rc 1 포함)뿐이다.
    """
    global _env_config_ok
    if _env_config_ok is None:
        if shutil.which("git") is None:
            return False, "git 없음"
        # 값은 잴 때마다 새로 뽑고, 레포 밖(`/`)에서 잰다 — 지금 레포의 로컬 설정이 같은 키 · 값을 심어
        # 환경변수를 못 받는 git 을 받는 것처럼 보이게 할 수 없다
        value = secrets.token_hex(8)
        rc, out, err = _run(
            ["git", "config", "--get", ENV_CONFIG_PROBE_KEY],
            cwd="/",
            env=_config_env([(ENV_CONFIG_PROBE_KEY, value)]),
        )
        if rc == 0 and out.rstrip("\n") == value:
            _env_config_ok = (True, "")
        elif rc == 0 or (rc == 1 and not err.strip()):
            _env_config_ok = (False, ENV_CONFIG_DEAF)
        else:
            detail = _one_line(err) or "rc {}".format(rc)
            _env_config_ok = (False, "git 이 환경변수 설정을 받는지 재지 못해 필터를 끄지 못했다: " + detail)
    return _env_config_ok


def _is_unborn(head: Optional[str]) -> bool:
    """porcelain 의 HEAD 가 0 뿐이면 커밋이 아직 없다(태어나지 않은 HEAD)."""
    return not head or set(head) == {"0"}


def _dirty_cell(wt: dict) -> dict:
    """안 커밋한 변경 — `status` 대신 필터 · fsmonitor 를 돌리지 않는 배관 명령 셋으로 본다.

    `status` 는 core.fsmonitor 명령과 .gitattributes 가 고른 clean 필터를 돌린다.
    작업 트리 쪽(diff-files)은 보통 stat 으로 견주고 racy 항목만 내용을 다시 읽는다 — 그래서 필터를 끈다.
    stat 으로 견주므로 시각만 바뀐 파일도 변경으로 본다 — 변경 쪽으로 틀리는 것은 괜찮다.
    --ignore-submodules=dirty: 하위 모듈 안의 작업 트리는 들여다보지 않는다(그 안에서 다시 필터가 돌 수 있다).
    가리키는 커밋이 바뀐 하위 모듈은 변경으로 본다.
    """
    if wt["bare"]:
        return {"value": None, "reason": _unknown("bare 레포라 작업 트리가 없다")}
    if not os.path.isdir(wt["path"]):
        return {"value": None, "reason": _unknown("worktree 폴더가 없다")}
    if shutil.which("git") is None:
        return {"value": None, "reason": _unknown("git 없음")}
    overrides, why = _filter_overrides(wt["path"])
    if overrides is None:
        return {"value": None, "reason": _unknown(why)}
    if overrides:
        honored, why = _env_config_honored()
        if not honored:
            # -c 로 물러서지 않는다 — 이름에 «=» 가 든 드라이버가 덮이지 않고 돌 수 있다
            return {"value": None, "reason": _unknown(why)}
    env = _config_env(overrides)
    # --no-optional-locks: 색인을 고쳐 쓰지 않게 — 목록은 아무것도 쓰지 않는다. 고정 키라 -c 로 둔다
    base = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false", "-C", wt["path"]]
    if _is_unborn(wt["head"]):
        # 커밋이 없으면 비교할 HEAD 가 없다 — 색인에 든 것이 곧 스테이지된 변경이다
        staged = base + ["ls-files", "--cached"]
    else:
        staged = base + ["diff-index", "--cached", "--quiet", "--ignore-submodules=dirty", "HEAD"]
    checks = (staged, base + ["diff-files", "--quiet", "--ignore-submodules=dirty"])
    for cmd in checks:
        rc, out, err = _run(cmd, env=env)
        if (rc == 1 and not err.strip()) or (rc == 0 and out.strip()):
            return {"value": True, "reason": None}
        if rc != 0:
            return {"value": None, "reason": _unknown(_one_line(err) or "rc {}".format(rc))}
    rc, out, err = _run(
        base + ["ls-files", "--others", "--exclude-standard", "--directory", "--no-empty-directory"], env=env
    )
    if rc != 0:
        return {"value": None, "reason": _unknown(_one_line(err) or "rc {}".format(rc))}
    return {"value": bool(out.strip()), "reason": None}


def _empty_owner(state: str, reason: Optional[str] = None) -> dict:
    cell = {"state": state, "reason": reason}  # type: dict
    for field in OWNER_FIELDS:
        cell[field] = None
    return cell


def _owner_cell(
    common: str,
    name: Optional[str],
    records: Optional[Dict[str, Dict[str, str]]],
    records_why: str,
    unread_why: str = "",
) -> dict:
    if records is None:
        return _empty_owner("unknown", _unknown(records_why))
    if name is None:
        why = "관리 폴더를 찾지 못했다"
        if unread_why:
            why += " — gitdir 을 읽지 못한 관리 폴더: " + unread_why
        return _empty_owner("unknown", _unknown(why))
    record = records.get(name)
    if not record:
        return _empty_owner("none")
    cell = _empty_owner("known")
    for field in OWNER_FIELDS:
        cell[field] = record.get(field)
    # 다시 쓰인 관리 이름이 옛 주인을 물려받았는가 — commondir 은 git 이 worktree 를 만들 때 한 번 쓴다
    try:
        created = calendar.timegm(time.strptime(record.get("created") or "", CREATED_FORMAT))
        made = os.stat(os.path.join(common, "worktrees", name, "commondir")).st_mtime
    except (ValueError, OSError) as e:
        cell["reason"] = "주인 기록이 이 worktree 보다 오래됐는지 가리지 못했다: {}".format(e)
        return cell
    if created < made - STALE_SLACK_S:
        cell["state"] = "stale"
    return cell


def _repo_error(path: str, why: str) -> dict:
    return {
        "path": path,
        "error": _unknown(why),
        "worktrees": None,
        "orphan_owner_keys": None,
        "orphan_owner_keys_reason": _unknown(why),
    }


def _collect_repo(start: str, common: str, brief: bool = False) -> dict:
    rc, out, err = _git_c_locale(None, ["-C", start, "worktree", "list", "--porcelain"])
    if rc != 0:
        return _repo_error(start, _one_line(err) or "rc {}".format(rc))
    items = _parse_porcelain(out)
    if not items:
        return _repo_error(start, "git worktree list 가 아무것도 내지 않았다")
    rc, records, records_why = _owner_records(common)
    owners = records if rc == OK else None  # type: Optional[Dict[str, Dict[str, str]]]
    admin_names, by_path, unread, admin_why = _admin_dirs(common)
    # gitdir 을 못 읽은 관리 폴더는 어느 worktree 것인지 모른다 — 짝을 못 찾은 칸에 그 사유를 싣는다
    unread_why = "; ".join("{}: {}".format(n, _one_line(w)) for n, w in sorted(unread.items()))
    default_ref, default_why = (None, BRIEF_SKIPPED) if brief else _default_ref(common)
    worktrees = []
    for i, item in enumerate(items):
        main = i == 0
        if main:
            owner = _empty_owner("none", "메인 체크아웃 — 주인 기록을 두지 않는다")
        elif admin_names is None:
            owner = _empty_owner("unknown", _unknown("관리 폴더 목록을 읽지 못했다: " + admin_why))
        else:
            owner = _owner_cell(
                common, by_path.get(os.path.realpath(item["path"])), owners, records_why, unread_why
            )
        worktrees.append({
            "path": item["path"],
            "main": main,
            "branch": item["branch"],
            "head": item["head"],
            "nested_in": None,
            "locked": item["locked"],
            "prunable": item["prunable"],
            "sessions": None,
            "dirty": _skipped_value() if brief else _dirty_cell(item),
            "merged": _skipped_value() if brief else _merged_cell(common, item, default_ref, default_why),
            "owner": owner,
        })
    if owners is None:
        orphans, orphans_why = None, _unknown(records_why)
    elif admin_names is None:
        orphans, orphans_why = None, _unknown("관리 폴더 목록을 읽지 못했다: " + admin_why)
    else:
        orphans, orphans_why = [], None
        for name, record in owners.items():
            if name not in admin_names:
                entry = {"name": name}
                for field in OWNER_FIELDS:
                    entry[field] = record.get(field)
                orphans.append(entry)
    return {
        "path": items[0]["path"],
        "error": None,
        "worktrees": worktrees,
        "orphan_owner_keys": orphans,
        "orphan_owner_keys_reason": orphans_why,
    }


def _inside(child: str, parent: str) -> bool:
    """child 가 parent 와 같거나 그 아래인가(실경로끼리)."""
    return child == parent or child.startswith(parent.rstrip("/") + "/")


def _source_cell(found: Optional[List[dict]], why: str) -> dict:
    return {"state": "ok", "reason": None} if found is not None else {"state": "unknown", "reason": _unknown(why)}


def collect(repos: List[str], brief: bool = False) -> dict:
    """뿌리 아래 레포 + repos 를 엮은 목록 자료. 읽기만 한다 — 아무것도 쓰지 않는다.

    brief 면 세션 · 안 커밋한 변경 · 머지됨을 읽지 않고 그 칸을 UNKNOWN + BRIEF_SKIPPED 사유로 낸다
    (sessions 는 원천별 사유를 이어 붙인 꼴 — workspace-convention.md --brief).
    """
    rc, root_path, root_why = get_root()
    starts = []  # type: List[str]
    if rc == OK:
        found, why = _repos_under(root_path)
        if found is None:
            root = {"path": root_path, "state": "unknown", "reason": _unknown(why)}
        else:
            root = {"path": root_path, "state": "ok", "reason": why or None}
            starts += found
    elif rc == NONE:
        root = {"path": None, "state": "none", "reason": "뿌리 기록 없음"}
    else:
        root = {"path": None, "state": "unknown", "reason": _unknown(root_why)}
    starts += [os.path.abspath(os.path.expanduser(r)) for r in repos]
    if root["state"] != "ok":
        # 뿌리로 레포를 고를 수 없으면 지금 작업 폴더의 레포를 함께 본다
        try:
            here = os.getcwd()
        except OSError:
            here = None
        if here is not None and _repo_common(here)[0] != NONE:
            starts.append(here)

    out_repos = []
    seen = set()
    for start in starts:
        rc, common, why = _repo_common(start)
        key = common if rc == OK else os.path.realpath(start)
        if key in seen:
            continue
        seen.add(key)
        out_repos.append(_collect_repo(start, common, brief) if rc == OK else _repo_error(start, why))

    every = [wt for r in out_repos for wt in (r["worktrees"] or [])]
    real = {id(wt): os.path.realpath(wt["path"]) for wt in every}
    linked = [wt for wt in every if not wt["main"]]
    for wt in every:
        # 중첩: 다른 «링크된» worktree 아래. 메인 체크아웃 아래 배치는 보통이라 중첩이 아니다
        mine = real[id(wt)]
        parents = [p for p in linked if real[id(p)] != mine and _inside(mine, real[id(p)])]
        if parents:
            wt["nested_in"] = max(parents, key=lambda p: len(real[id(p)]))["path"]

    if brief:
        hc_found, hc_why = None, BRIEF_SKIPPED
        proc_found, proc_why = None, BRIEF_SKIPPED
    else:
        hc_found, hc_why = hc_sessions()
        proc_found, proc_why = process_cwds()
    sources = {"hc": _source_cell(hc_found, hc_why), "processes": _source_cell(proc_found, proc_why)}
    seen_by = {id(wt): [] for wt in every}  # type: Dict[int, List[dict]]
    sightings = [("hc", s["address"], s["cwd"]) for s in hc_found or []]
    sightings += [("process", s["pid"], s["cwd"]) for s in proc_found or []]
    for source, ident, cwd in sightings:
        here = os.path.realpath(cwd)
        holders = [wt for wt in every if _inside(here, real[id(wt)])]
        if holders:
            # 작업 폴더를 담는 가장 깊은 worktree(메인 포함) 하나
            deepest = max(holders, key=lambda wt: len(real[id(wt)]))
            seen_by[id(deepest)].append({"source": source, "id": ident})
    missing = [
        "{}: {}".format(name, cell["reason"][len(UNKNOWN):]) for name, cell in sources.items() if cell["state"] != "ok"
    ]
    for wt in every:
        found = seen_by[id(wt)]
        if found:
            wt["sessions"] = {"state": "seen", "seen": found, "reason": None}
        elif missing:
            wt["sessions"] = {"state": "unknown", "seen": [], "reason": _unknown("; ".join(missing))}
        else:
            wt["sessions"] = {"state": "none_visible", "seen": [], "reason": None}
    return {"root": root, "sources": sources, "repos": out_repos}


def _cell_text(cell: dict, yes: str, no: str) -> str:
    if cell["value"] is None:
        return cell["reason"]
    return yes if cell["value"] else no


def _owner_text(owner: dict) -> str:
    fields = ", ".join("{}={}".format(f, owner[f]) for f in OWNER_FIELDS if owner.get(f) is not None)
    if owner["state"] == "none":
        return "기록 없음" + (" ({})".format(owner["reason"]) if owner["reason"] else "")
    if owner["state"] == "unknown":
        return owner["reason"]
    text = fields
    if owner["state"] == "stale":
        text = "주인 기록이 이 worktree 보다 오래됨 — " + fields
    if owner["reason"]:
        text += " ({})".format(owner["reason"])
    return text


def render_text(data: dict) -> str:
    """사람용 글. collect() 의 자료만 쓴다 — --json 과 같은 자료다."""
    lines = []
    root = data["root"]
    if root["state"] == "ok":
        lines.append("뿌리: {}{}".format(root["path"], " ({})".format(root["reason"]) if root["reason"] else ""))
    else:
        lines.append("뿌리: {}{}".format(root["path"] + " — " if root["path"] else "", root["reason"]))
    for name, label in (("hc", "hc 세션"), ("processes", "claude 프로세스")):
        cell = data["sources"][name]
        lines.append("{}: {}".format(label, "읽음" if cell["state"] == "ok" else cell["reason"]))
    for repo in data["repos"]:
        lines.append("")
        lines.append("레포 {}".format(repo["path"]))
        if repo["error"]:
            lines.append("  " + repo["error"])
        for wt in repo["worktrees"] or []:
            where = wt["branch"] if wt["branch"] is not None else "detached {}".format((wt["head"] or "")[:12])
            marks = [where] + (["메인"] if wt["main"] else [])
            if wt["nested_in"]:
                marks.append("중첩: {} 안".format(wt["nested_in"]))
            if wt["locked"] is not None:
                marks.append("잠김" + (": {}".format(wt["locked"]) if wt["locked"] else ""))
            if wt["prunable"]:
                marks.append("폴더 사라짐")
            lines.append("  {}  [{}]".format(wt["path"], " · ".join(marks)))
            sessions = wt["sessions"]
            if sessions["state"] == "seen":
                text = ", ".join("{} {}".format(s["source"], s["id"]) for s in sessions["seen"])
            elif sessions["state"] == "none_visible":
                text = "보이는 세션 없음"
            else:
                text = sessions["reason"]
            lines.append("    세션: " + text)
            lines.append("    안 커밋한 변경: " + _cell_text(wt["dirty"], "있음", "없음"))
            lines.append("    머지됨: " + _cell_text(wt["merged"], "예", "아니오"))
            lines.append("    주인: " + _owner_text(wt["owner"]))
        if repo["orphan_owner_keys"] is None:
            if not repo["error"]:
                lines.append("  worktree 없는 주인 기록: " + repo["orphan_owner_keys_reason"])
        elif repo["orphan_owner_keys"]:
            lines.append("  worktree 없는 주인 기록:")
            for entry in repo["orphan_owner_keys"]:
                fields = ", ".join("{}={}".format(f, entry[f]) for f in OWNER_FIELDS if entry.get(f) is not None)
                lines.append("    {}  {}".format(entry["name"], fields))
    return "\n".join(lines)


def cmd_list(args: argparse.Namespace) -> int:
    data = collect(args.repo, args.brief)
    if args.json:
        print(json.dumps(data, ensure_ascii=False, indent=2))
    else:
        print(render_text(data))
    return OK


def server_name(value: str) -> str:
    """`--on` 값. 빈 값 · 공백뿐인 값은 사용법 오류(rc 2) — 비어 있으면 이 기계로 새어 들어간다."""
    if not value.strip():
        raise argparse.ArgumentTypeError("서버 이름이 비었다")
    return value


def admin_name_arg(value: str) -> str:
    """`disown --name` 값. 관리 이름의 꼴이 아니면 사용법 오류(rc 2)."""
    if not valid_admin_name(value):
        raise argparse.ArgumentTypeError("관리 이름의 꼴이 아니다: {!r}".format(value))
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
    p.add_argument("--pid", default=None, help="만든 세션의 프로세스 번호(없으면 CLAUDE_PID)")
    p.add_argument("--tmp", default=None, help="짝 임시 폴더의 절대경로")
    p.set_defaults(func=cmd_own)

    p = sub.add_parser("disown", help="worktree 의 주인 기록을 지운다")
    which = p.add_mutually_exclusive_group(required=True)
    which.add_argument("--worktree", default=None, help="worktree 경로(지워졌어도 된다)")
    which.add_argument("--name", type=admin_name_arg, default=None,
                       help="지우기 전에 잡아 둔 관리 이름 — 짐작 없이 그 기록만 지운다(--repo 가 필요하다)")
    p.add_argument("--repo", default=None, help="레포(지워진 worktree 를 경로로 찾지 못할 때 · --name 일 때)")
    p.set_defaults(func=cmd_disown)

    p = sub.add_parser("list", help="레포 × worktree × 상태 × 주인 목록")
    p.add_argument("--json", action="store_true", help="JSON 으로 낸다")
    p.add_argument("--repo", action="append", default=[], help="더 볼 레포(여러 번 줄 수 있다)")
    p.add_argument("--brief", action="store_true", help="세션 · 안 커밋한 변경 · 머지됨을 읽지 않는다(빠름)")
    p.set_defaults(func=cmd_list)
    return ap


def main(argv: Optional[List[str]] = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return args.func(args)
    except Exception as e:  # noqa: BLE001 — 예상 못 한 오류가 「기록 없음」(1)으로 읽히지 않게
        print("예상 못 한 오류로 멈췄다: {}: {}".format(type(e).__name__, _one_line(str(e)) or "-"), file=sys.stderr)
        return FAILED


if __name__ == "__main__":
    sys.exit(main())
