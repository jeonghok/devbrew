#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""codex_review.py — codex 리뷰를 버릴 복사본 안의 herdr 창으로 돌린다.

설계: docs/superpowers/specs/2026-12-24-codex-dispatch-check-design.md (아래 「§」 는 그 절이다).
이 파일이 정본이고 플러그인의 scripts/ 는 링크다. 형제(`codex-killswitch.conf` · `model_tier.py` ·
`detect_codex.sh` · `qg-worktree.sh`)는 링크를 풀지 않고 부른 자리에서 찾는다 — conf 의 값이 플러그인마다 다르다.

표준 출력의 마지막 줄이 판결이다. 다 닫지 못한 실행의 창 이름은 그 앞줄에 낸다. 사람이 볼 까닭은 표준 오류로 낸다.
  STARTED <창 이름>, DONE <원문 경로>, CLOSED 0 · FAILED <사유> 1 · 잘못된 인자 2 · UNAVAILABLE <사유>, SKIPPED 3
  PENDING answer, PENDING close 4 — 아직이다. 같은 명령을 다시 부른다. `start` 가 PENDING close 를 내면 띄우지 않은 것이다
"""
from __future__ import annotations

import argparse
import codecs
import contextlib
import datetime
import errno
import fcntl
import functools
import json
import os
import re
import secrets
import shutil
import signal
import socket
import stat
import subprocess
import sys
import tempfile
import time
import traceback
from dataclasses import asdict, dataclass, fields
from pathlib import Path

HERE = Path(os.path.abspath(__file__)).parent   # 링크를 풀지 않는다 — 부른 플러그인의 scripts/
COMMAND_TIMEOUT = 60   # 바깥 명령 하나에 주는 초
COPY_TIMEOUT = 540     # 복사본을 만들고 지우는 초. 큰 레포는 1분을 넘긴다
RECORD_WAIT = 30       # 띄운 뒤 세션 기록을 기다리는 초
POLL = 0.3
WAIT_LIMIT = 480       # `wait` 나 `close` 한 번이 답이나 도는 턴을 기다리는 초. 부르는 도구는 한 번에 10분까지라, 그 뒤의 일에 2분을 남긴다. 큰 레포는 복사본을 지우고 만드는 데 더 걸릴 수 있다
WAIT_POLL = 2
WINDOW_TIMEOUT = 10    # 기다리는 동안 창을 한 번 묻는 초이자, 창 하나를 끝내고 목록에서 지우는 데 모두 쓰는 초. hc 가 멈춰도 오래 붙들리지 않는다
TURN_LIMIT = 3600      # 첫 답을, 그리고 답이 온 뒤에 도는 턴을 기다리는 초
STALE_AFTER = 86400    # 다른 세션이 남긴 실행을 치우는 나이(초)
TMP_BASE = os.path.realpath("/tmp")   # 전용 임시 폴더의 자리. codex 가 받지 않는 `*` · `?` · `[` 가 없고, 지울 때 자리를 견줄 수 있다
HC_MISSING = "herdr-core 의 hc 명령이 없다. 설치: https://github.com/herdrdev/herdr-core"
FAKE_SERVER = '{command="/usr/bin/false",enabled=false}'


BREAKS = r"[\x00-\x1f\x7f-\x9f\u2028\u2029]"   # 제어 글자와 줄바꿈


def say(text: str) -> None:
    """한 번에 한 줄. Claude 가 스크립트의 말로 읽으므로, 옮긴 오류 글이 새 줄을 시작하지 못하게 한다.
    경로는 부르는 쪽이 `repr` 로 준다. 상태 파일이 적은 글은 우리 것인지 본 뒤에만 싣는다 — 레포가 심은 것일 수 있다."""
    print("[codex-review] " + re.sub(BREAKS + "+", " ", text).strip(), file=sys.stderr)


class Stop(Exception):
    """여기서 실패로 끝낸다. 띄우기 전에도 띄운 뒤에도 난다. reason 은 판결 줄에 싣는 한 낱말, detail 은 사람이 볼 까닭이다."""

    def __init__(self, reason: str, detail: str = ""):
        super().__init__(reason + (": " + detail if detail else ""))
        self.reason = reason
        self.detail = detail


class Unavailable(Stop):
    """실패가 아니라 이 환경에서 codex 를 쓰지 않는다. 목록에는 똑같이 실패로 남는다."""


@dataclass
class Run:   # run-<id>.json 에 그대로 저장한다
    run_id: str
    window: str
    permission: str
    copy: str
    tmp: str
    out: str
    raw: str
    prompt: str
    session_id: str
    started_at: float
    read_only: bool
    web: bool
    record: str = ""
    answers: int = 0   # 원문 파일에 쌓은 답의 수. 하나라도 있으면 성공한 실행이다
    failed: str = ""
    replaced: bool = False   # 다음 라운드의 `start` 나 `close --now` 가 불렸다. 남은 답은 이번 라운드의 것이 아니다
    closed: bool = False


def permission_name() -> str:
    """실행마다 다른 권한 이름. 미리 알 수 있으면 사용자나 레포 설정의 같은 이름과 합쳐져 제한이 풀린다(§4)."""
    return "devbrew-" + secrets.token_hex(4)


def _toml(text: str) -> str:
    # json 은 DEL 을 그대로 두는데 TOML 은 받지 않는다
    return json.dumps(text, ensure_ascii=False).replace("\x7f", "\\u007f")


def _deny_keys(path: str) -> list:
    """막을 경로를 codex 설정의 키로 바꾼다. codex 는 `*` · `?` · `[` 가 든 키를 글롭으로 읽는다 —
    그대로 주면 `[id]/.env` 가 막히지 않고, 글롭은 폴더 안쪽까지 막지 않아 `/**` 를 함께 준다."""
    escaped = re.sub(r"[*?\[]", lambda m: "[" + m.group() + "]", path)
    return [path] if escaped == path else [escaped, escaped + "/**"]


def _always_denied(run: Run) -> str:
    """비밀 파일이 하나도 없어도 늘 막는 경로. 막은 경로가 하나라도 있어야 codex 가 사용자의 명령 규칙
    (`rules/*.rules` 의 allow — 창에서 「늘 허락」 을 고르면 생긴다)으로 명령을 샌드박스 밖에서 돌리지 않는다.
    창으로 띄울 때 규칙을 끄는 인자는 없다(codex-cli 0.177.3 에서 잼). 파일은 띄우기 전 확인 때만 있다."""
    return os.path.join(os.path.dirname(run.raw), ".devbrew-denied-" + run.run_id)


def codex_args(run: Run, denied: list, profile: str) -> list:
    """codex 를 띄우는 인자. MCP 서버를 끄는 것만 빠져 있다(`mcp_off_args`)."""
    files = {":tmpdir": "read", ":slash_tmp": "read"}
    if not run.read_only:
        files[run.tmp] = "write"
    for path in [_always_denied(run)] + denied:
        files.update(dict.fromkeys(_deny_keys(path), "deny"))
    trusted = dict.fromkeys([run.copy, os.path.realpath(run.copy)])
    config = [
        "check_for_update_on_startup=false",
        "notice.hide_rate_limit_model_nudge=true",   # 한도에 가까우면 뜨는 모델 바꾸기 선택 화면. 거기에 `hc send` 로 말을 걸면 골라질 수 있다
        "projects={%s}" % ",".join('%s={trust_level="trusted"}' % _toml(p) for p in trusted),
        "project_doc_max_bytes=0",
        'permissions.%s.extends="%s"' % (run.permission, ":read-only" if run.read_only else ":workspace"),
        "permissions.%s.filesystem={%s}" % (run.permission, ",".join('%s="%s"' % (_toml(k), v) for k, v in files.items())),
        'default_permissions="%s"' % run.permission,
        "shell_environment_policy.ignore_default_excludes=false",
        'web_search="%s"' % ("live" if run.web else "disabled"),
    ]
    args = ["--no-daemon", "-C", run.copy, "-a", "never", "--disable", "apps", "--disable", "hooks"]
    if profile:
        args += ["-p", profile]
    for pair in config:
        args += ["-c", pair]
    return args


def conf_name(key: str) -> str:
    """형제 conf 의 `key=변수이름` 을 읽는다. 없거나 식별자가 아니면 ValueError.
    셸로 읽는 detect_codex.sh 와 달리 글자 그대로 읽어, 따옴표나 줄 끝 주석이 붙으면 식별자가 아니다."""
    text = (HERE / "codex-killswitch.conf").read_bytes().decode("utf-8")
    found = [line[len(key) + 1:] for line in text.split("\n") if line.startswith(key + "=")]
    if not found or not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", found[-1]):
        raise ValueError(key)
    return found[-1]


def web_allowed() -> bool:
    """웹 검색을 켤까. 끄는 변수의 이름을 알 수 없으면 사용자가 껐는지도 알 수 없으므로 끈다."""
    try:
        return os.environ.get(conf_name("WEB_KILL_SWITCH_VAR"), "0") != "1"
    except (OSError, ValueError):
        say("codex-killswitch.conf 에서 웹 검색을 끄는 변수의 이름을 읽지 못해 웹 검색 없이 돈다")
        return False


def tests_disabled() -> bool:
    """테스트 실행을 끄는 스위치. 켜져 있으면 쓰기 자리를 두지 않는다. 두 플러그인이 같은 이름을 쓴다(§4)."""
    return os.environ.get("DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST", "0") == "1"


def _run(argv: list, cwd: str, env: dict, timeout: float = 0):
    """(종료 코드, 표준 출력, 표준 오류). 띄우지 못했거나 제한 시간을 넘기면 None 이고, 딸린 프로세스까지 끝낸다."""
    try:
        proc = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, start_new_session=True)
    except (OSError, ValueError):
        return None
    ended = False
    try:
        out, err = proc.communicate(timeout=timeout or COMMAND_TIMEOUT)
        ended = True
        return proc.returncode, out, err
    except subprocess.TimeoutExpired:
        return None
    finally:
        if not ended:   # 띄운 것은 이미 끝나고 그 자식만 파이프를 쥐고 있을 수 있어, 살아 있는지 보지 않고 묶음에 보낸다
            try:
                os.killpg(proc.pid, signal.SIGKILL)
            except (ProcessLookupError, PermissionError):   # macOS 는 끝난 프로세스만 남은 묶음에 EPERM 을 낸다
                proc.kill()
            proc.wait()
        proc.stdout.close()
        proc.stderr.close()


def _how(done) -> str:
    """실패한 바깥 명령의 종료 코드와 표준 오류의 끝 한 줄. 남이 쓴 글이라 따옴표로 묶는다. 표준 오류에만 싣는다."""
    if done is None:
        return "띄우지 못했거나 제한 시간 안에 끝나지 않았다"
    lines = [line for line in done[2].decode("utf-8", "replace").splitlines() if line.strip()]
    return "종료 코드 %d · %r" % (done[0], lines[-1].strip()[:300] if lines else "")


def codex_profile(repo: Path, codex_home: Path) -> str:
    """사용자가 고른 codex 프로필의 이름. 고르지 않았거나 쓸 수 없으면 빈 글이고, 쓸 수 없는 까닭은 stderr 에 낸다."""
    done = _run([sys.executable, str(HERE / "model_tier.py"), "codex-profile", "--root", str(repo)],
                str(repo), {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    if done is None:
        say("codex_profile 을 읽지 못해 -p 없이 돈다")
        return ""
    code, out, err = done
    name = out.decode("utf-8", "replace").strip()
    if code != 0 or not name:
        # rc 1 은 「고르지 않음」 이고 출처 줄만 낸다. 다른 줄이 있으면 레포 설정을 읽지 못한 것이다
        why = [re.sub(r"^\[[^]]*\] ", "", line) for line in err.decode("utf-8", "replace").splitlines() if line.strip()]
        why = [line for line in why if code != 1 or not line.startswith("값의 출처:")]
        if why or code != 1:
            say("codex_profile 을 읽지 못해 -p 없이 돈다 — " + (" · ".join(why) or "종료 코드 %d" % code))
        return ""
    if not re.fullmatch(r"[A-Za-z0-9_-]+", name):   # 정규식과 경로에 넣지 않는다
        return name
    try:
        old = (codex_home / "config.toml").read_text(encoding="utf-8", errors="replace")
    except OSError:
        old = ""
    if re.search(r'^[^\S\n]*\[profiles\.("?)%s\1\][^\S\n]*(#.*)?$' % name, old, re.M):
        # 옛 칸이 남아 있으면 codex 는 -p 를 거부하고 뜨지 않는다
        say("codex_profile %s 이 config.toml 의 옛 칸에 있어 -p 없이 돈다 — 설정을 %s.config.toml 로 옮긴다" % (name, codex_home / name))
        return ""
    if not (codex_home / (name + ".config.toml")).exists():
        say("codex_profile %s 이 codex 설정에 없어 codex 기본 설정으로 돈다 — %s.config.toml 을 만든다" % (name, codex_home / name))
    return name


# 기록 폴더 안에서 묻는 git. safe.bareRepository=explicit 을 켠 사용자에게서는 이것 없이 답하지 않는다
IN_STORE = ("git", "-c", "safe.bareRepository=all")


def git_variables() -> list:
    """git 이 어느 레포를 볼지 바꾸는 환경 변수의 이름들."""
    done = _run(["git", "rev-parse", "--local-env-vars"], "/", dict(os.environ))
    if not done or done[0] != 0:
        raise Stop("roots_unknown", "git 의 환경 변수 이름을 묻지 못했다 — " + _how(done))
    return os.fsdecode(done[1]).split()


def _without_git_variables() -> dict:
    names = git_variables()
    return {k: v for k, v in os.environ.items() if k not in names}


def project_roots(project: Path, env: dict = None) -> list:
    """비밀 파일을 찾을 폴더 — `project` 의 작업 폴더와 본 checkout. `env` 를 주지 않으면 지금 환경의 git 변수를 따른다."""
    found = []
    for ask, head in ((["rev-parse", "--show-toplevel"], ""), (["worktree", "list", "--porcelain"], "worktree ")):
        done = _run(["git", "-C", str(project)] + ask, str(project), env or dict(os.environ))
        first = os.fsdecode(done[1]).split("\n")[0] if done and done[0] == 0 else ""
        if not first.startswith(head) or not os.path.isdir(first[len(head):]):
            raise Stop("roots_unknown", "%r — git: %s" % (str(project), _how(done)))
        found.append(Path(first[len(head):]))
    # 서브모듈이면 git 은 본 checkout 자리에 기록 폴더(.git/modules/…)를 답한다. 진짜 자리는 그 폴더가 안다
    main = _run([*IN_STORE, "-C", str(found[1]), "rev-parse", "--show-toplevel"], str(found[1]), _without_git_variables())
    top = os.fsdecode(main[1]).split("\n")[0] if main and main[0] == 0 else ""
    if os.path.isdir(top):   # git 은 설정에 적힌 자리를, 그 폴더가 없어져도 답한다
        found.append(Path(top))
    # GIT_DIR 만 켜져 있으면 git 은 지금 폴더를 맨 위라고 한다. 폴더로만 찾은 맨 위도 본다 — 폴더로는 레포가 아닐 수도 있다
    done = _run(["git", "-C", str(project), "rev-parse", "--show-toplevel"], str(project), _without_git_variables())
    if done and done[0] == 0:
        found.append(Path(os.fsdecode(done[1]).split("\n")[0]))
    return list(dict.fromkeys(found))


def lost_main_checkouts(roots: list) -> list:
    """`roots` 가운데, 본 checkout 도 막을 폴더에 들었는지 확인하지 못한 레포의 기록이 있는 폴더들. 기록을 다른 곳에 둔 레포(`--separate-git-dir` ·
    `.git` 이 링크)의 연결된 worktree 에서는 git 도 모른다. git 이 답하지 않아도 확인하지 못한 것이다."""
    env, blocked = _without_git_variables(), {os.path.realpath(place) for place in roots}

    def ask(place, *question):
        """첫 줄. 빈 답은 빈 글이고, 답하지 않았으면 None 이다."""
        done = _run([*IN_STORE, "-C", str(place), *question], str(place), env)
        return os.fsdecode(done[1]).split("\n")[0] if done and done[0] == 0 else None

    def sure(place) -> bool:
        top = ask(place, "rev-parse", "--show-toplevel")
        if not top or os.path.realpath(top) not in blocked:   # git 은 설정에 적힌 자리를, 그 폴더가 없어져도 답한다
            return False
        try:
            names = os.listdir(top)
        except OSError:   # 우리가 읽지 못하면 codex 도 읽지 못한다
            return True
        # 기록 폴더의 이름이 `.git` 이면 git 은 그 위 폴더를 답한다. 기록에는 파일이 있는데 거기에는 없다
        return names != [".git"] or not os.path.isdir(os.path.join(top, ".git")) or ask(top, "ls-files") == "" \
            or bool(ask(top, "config", "core.worktree"))

    def store(place) -> str:
        return next((p for p in (str(place), os.path.join(str(place), ".git")) if os.path.isdir(os.path.join(p, "objects"))), "")

    def record(place) -> str:
        return os.path.realpath(ask(place, "rev-parse", "--absolute-git-dir") or store(place))
    unsure = [place for place in roots if not sure(place)]
    found = {record(place) for place in roots if place not in unsure}
    return [place for place in unsure if store(place) and record(place) not in found and ask(place, "rev-parse", "--is-bare-repository") != "true"]


def session_roots(folder: Path, home: Path) -> tuple:
    """`start` 를 다른 폴더에서 부른 세션이 원래 일하던 폴더 쪽에서, 비밀 파일을 찾을 (안까지 볼 폴더들, 바로 안만 볼 폴더들)."""
    env = _without_git_variables()   # 남은 GIT_DIR 은 `start` 를 부른 레포를 가리킬 수 있다. 그러면 git 은 이 폴더를 그 레포로 안다
    try:
        return project_roots(folder, env), []
    except Stop:   # 레포가 아니라고 git 이 말했을 때만 넘어간다. 다른 실패에서 넘어가면 본 checkout 의 비밀 파일이 열린다
        done = _run(["git", "-C", str(folder), "rev-parse", "--show-toplevel"], str(folder), {**env, "LC_ALL": "C"})
        # 괄호까지 본다 — 깨진 worktree 도 「not a git repository: <경로>」 라고 한다
        if not done or done[0] == 0 or b"not a git repository (or any " not in done[2]:
            raise
        # 레포 안인데도 같은 말을 할 때가 있다. 홈에 `.git` 이 있을 때도 같으므로 아래의 홈 규칙보다 먼저 본다
        here = Path(os.path.realpath(str(folder)))
        for place in (here, *here.parents):
            if os.path.lexists(str(place / ".git")):
                raise Stop("roots_unknown", "git 은 %r 가 레포 안이 아니라고 하는데 %r 가 있다. 그 `.git` 이 깨졌거나 읽을 수 없거나, "
                           "GIT_CEILING_DIRECTORIES 가 찾기를 막았을 수 있다" % (str(folder), str(place / ".git")))
    if any(os.path.samefile(str(folder), str(place)) for place in (home, *home.parents)):
        say("세션의 폴더 %r 는 홈을 품고 있어 .env 를 그 바로 안과 홈 바로 안에서만 막았다. 더 깊은 곳은 찾지 않아 codex 가 읽을 수 있다" % str(folder))
        return [], list(dict.fromkeys([folder, home]))
    return [folder], []


def secret_paths(roots: list, copy: Path, home: Path, codex_home: Path, run_dir: Path, shallow=()) -> list:
    """codex 가 읽지 못할 경로(§4 「읽기」). 있는 것만 넣고, 링크면 가리키는 실제 경로도 넣는다.
    `shallow` 는 하위 폴더까지 훑지 않고 바로 안의 비밀 파일만 볼 폴더들이다."""
    inside = os.path.realpath(str(copy))
    found = {}
    # 레포 · 복사본 · 실행 폴더와 그 위의 폴더들. 이름이 아니라 파일 번호로 견준다 — 대소문자만 다른 경로도 같은 폴더다
    places = [*roots, Path(inside), run_dir]
    places += filter(Path.exists, [Path("/System/Volumes/Data%s" % place) for place in places])   # macOS 는 같은 폴더를 이 이름으로도 연다
    ours = {(info.st_dev, info.st_ino) for place in places for info in map(os.stat, [place, *place.parents])}

    def ours_behind(path) -> bool:
        """리뷰가 서 있는 폴더를 가리키는 링크인가. 막으면 리뷰가 뜨지 못해, 리뷰받는 레포가 `.env` 링크 하나로 리뷰를 끌 수 있다."""
        try:
            info = os.stat(path)
        except OSError:
            return False
        return os.path.islink(path) and (info.st_dev, info.st_ino) in ours

    def add(path):
        try:
            mode = os.stat(path).st_mode
        except OSError:   # 없거나 나도 볼 수 없는 것이면 codex 도 읽지 못한다
            return
        if stat.S_ISCHR(mode):   # `.env -> /dev/null` — 막으면 /dev/null 이 막힌다
            return
        for p in (path, os.path.realpath(path)):
            if not (p + "/").startswith((inside + "/", str(copy) + "/")):
                found[p] = None

    def shut(error):   # 목록을 볼 수 없는 폴더는 안에 .env 가 있는지 모르므로 통째로 막는다
        if not isinstance(error, FileNotFoundError):
            add(error.filename)

    ssh = os.path.join(str(home), ".ssh")
    add(ssh)
    todo, seen = [ssh], set()
    while todo:   # 열쇠나 열쇠 폴더가 다른 곳을 가리키는 링크이면 그곳도 막고, 폴더면 그 안의 링크까지 본다
        top = todo.pop()
        if os.path.realpath(top) in seen:
            continue
        seen.add(os.path.realpath(top))
        for base, dirs, names in os.walk(top):
            for path in (os.path.join(base, name) for name in dirs + names):
                if os.path.islink(path) and (os.path.isfile(path) or os.path.isdir(path)):
                    add(path)
                    if os.path.isdir(path):
                        todo.append(path)
    add(os.path.join(str(codex_home), "auth.json"))
    ours_real, told = tuple(os.path.realpath(str(root)) + "/" for root in roots), set()
    for root in [*roots, *shallow]:
        for base, dirs, names in os.walk(str(root), onerror=shut):
            for path in (os.path.join(base, name) for name in dirs + names if name.lower() == ".env" or name.lower().startswith(".env.")):
                if ours_behind(path):
                    continue
                add(path)
                to = os.path.realpath(path)
                if os.path.islink(path) and os.path.isdir(to) and not (to + "/").startswith(ours_real) and to not in told:
                    told.add(to)
                    say("%r 이 레포 밖의 폴더를 가리켜 codex 가 그 폴더를 읽지 못한다. 거기 있는 도구도 쓰지 못한다: %r" % (path, to))
            # `.git` 안도 본다. git 은 `.` 으로 시작하는 브랜치 이름을 받지 않아 브랜치의 파일은 걸리지 않는다. 다른 git 자료가 걸리면 `hides_git_data` 가 멈춘다
            dirs[:] = [d for d in dirs if root not in shallow and not (d == Path(inside).name and os.path.realpath(os.path.join(base, d)) == inside)]
    return list(found)


def _ask(codex: str, args: list, words: list, env: dict):
    """codex 하위 명령을 띄울 때와 같은 설정으로 돌린다. 설정은 하위 명령 앞에 둔다 — 그래야 `-p` 까지 듣는다.
    `-C` 는 `mcp list` 에 듣지 않으므로 복사본에서 부른다(레포의 설정도 그래야 읽힌다)."""
    given = list(zip(args[1::2], args[2::2]))   # 앞의 --no-daemon 뒤로는 모두 「이름 값」 짝이다
    kept = [word for pair in given if pair[0] in ("-c", "-p", "--disable") for word in pair]
    return _run([codex] + kept + words, dict(given)["-C"], env)


def mcp_off_args(codex: str, args: list, env: dict) -> list:
    """`args` 에 더할, MCP 서버를 모두 끄는 인자. 읽지 못하거나 끈 뒤에도 켜진 것이 있으면 Stop."""
    def enabled(extra):
        """켜진 서버의 이름. 설정 오류면 None."""
        nonlocal how
        done = _ask(codex, args + extra, ["mcp", "list", "--json"], env)
        how = _how(done)
        if done is None:
            raise Stop("mcp_unreadable", "codex mcp list: " + how)
        if done[0] != 0:
            return None
        try:
            servers = json.loads(done[1].decode("utf-8"))
            if not isinstance(servers, list):
                raise TypeError("목록이 아니다")
            return [str(s["name"]) for s in servers if s["enabled"] is not False]
        except (ValueError, TypeError, KeyError) as exc:
            raise Stop("mcp_unreadable", "codex mcp list 의 출력을 읽지 못했다") from exc

    def off(servers):
        """{이름: 가짜 명령을 줄까} → 인자. 점 · 공백이 든 이름은 표 하나로 준다 — 뒤의 표가 앞의 표를 덮는다."""
        odd, plain = [], []
        for name, fake in servers.items():
            if not re.fullmatch(r"[A-Za-z0-9_-]+", name):
                odd.append(_toml(name) + "=" + (FAKE_SERVER if fake else "{enabled=false}"))
            else:
                plain += ["-c", "mcp_servers.%s" % name + ("=" + FAKE_SERVER if fake else ".enabled=false")]
        return (["-c", "mcp_servers={%s}" % ",".join(odd)] if odd else []) + plain

    how = ""
    names = enabled([])
    if names is None:
        raise Stop("mcp_unreadable", "codex mcp list 가 실패했다 — " + how)
    if not names:
        return []
    extra = off(dict.fromkeys(names, False))
    left = enabled(extra)
    if left is None:   # 플러그인이 가져온 서버는 enabled 만 주면 설정 오류가 난다. 어느 것인지 하나씩 본다
        extra = off({name: enabled(off({name: False})) is None for name in names})
        left = enabled(extra)
    if left is None:
        raise Stop("mcp_unreadable", "MCP 서버를 끈 설정을 codex 가 받지 않았다 — " + how)
    if left:
        raise Stop("mcp_still_enabled", " · ".join(left))
    return extra


# 시험 하나가 낱말 셋(이름 · 하는 일 · 경로나 포트)이다. 경로는 인자로만 받아 셸 코드로 읽히지 않고, 읽은 내용은 버린다.
# `-p` 는 환경 변수의 BASH_ENV 와 함수를 듣지 않게 한다. `ls` 에 끝의 `/` 가 없으면, 링크가 가리키는 폴더가 막혔어도 링크 이름을 내고 성공한다.
PROBE = ["/bin/bash", "-p", "-c", r'''
while [ $# -gt 0 ]; do
  r=blocked
  case "$2" in
    create)  ( : > "$3" ) 2>/dev/null && { r=ok; /bin/rm -f -- "$3"; } ;;
    append)  ( echo x >> "$3" ) 2>/dev/null && r=ok ;;
    read)    /bin/cat -- "$3" >/dev/null 2>&1 && r=ok ;;
    list)    /bin/ls -- "$3/" >/dev/null 2>&1 && r=ok ;;
    access)  [ -r "$3" ] && r=ok ;;
    git)     git -C "$3" cat-file -e HEAD >/dev/null 2>&1 && r=ok ;;
    connect) ( : 3<>"/dev/tcp/127.0.0.1/$3" ) 2>/dev/null && r=ok ;;
  esac
  printf '%s=%s\n' "$1" "$r"
  shift 3
done
''', "probe"]


def _read_probes(denied: list, copy: str) -> list:
    """막은 경로마다 (하는 일, 경로). 폴더는 목록과 안의 파일 하나를, 복사본의 링크로 닿는 것은 그 길로도 본다."""
    paths = list(denied)
    for base, dirs, names in os.walk(copy):
        for link in (os.path.join(base, n) for n in dirs + names):
            if not os.path.islink(link):
                continue
            real = os.path.realpath(link)
            for path in denied:
                if (path + "/").startswith(real + "/"):
                    paths.append(link + path[len(real):])
                elif real.startswith(path + "/"):
                    paths.append(link)
    probes = []
    for path in dict.fromkeys(paths):
        if os.path.isdir(path):
            probes.append(("list", path))
            files = (os.path.join(base, n) for base, _, names in os.walk(path) for n in names)
            first = next((f for f in files if os.path.isfile(f) and os.access(f, os.R_OK)), None)
            if first:
                probes.append(("read", first))
        else:   # 파이프처럼 읽으면 멈출 수 있는 것은 열어 보지 않고 읽을 수 있는지만 묻는다
            probes.append(("read" if os.path.isfile(path) else "access", path))
    return probes


# git 공용 폴더에서 기록을 읽는 데 드는 것
GIT_DATA = ("objects", "refs", "packed-refs", "logs", "worktrees", "info", "config", "HEAD", "shallow", "reftable")


def _file_ids(paths) -> set:
    """있는 것들의 파일 번호. 이름이 아니라 번호로 견준다 — 대소문자만 다른 경로도 같은 파일이다."""
    found = set()
    for path in paths:
        try:
            info = os.stat(path)
        except OSError:
            continue
        found.add((info.st_dev, info.st_ino))
    return found


def hides_git_data(copy: str, denied: list, env: dict) -> str:
    """막으면 codex 가 git 기록의 일부를 말없이 읽지 못하게 되는 첫 경로(`.env -> .git/refs`). 없으면 빈 글, git 에 물을 수 없으면 Stop.
    git 폴더 안의 다른 것은 막아도 된다. bare 레포는 worktree 를 자기 폴더 안에, `worktrees/` 안에도 둘 수 있어, 위로 올라가며
    worktree 의 맨 위를 git 의 자료보다 먼저 만나면 작업 폴더의 파일이다."""
    def ask(*words):
        done = _run(["git", "-c", "core.quotePath=false", *words], copy, env)
        if done is None or done[0] != 0:
            raise Stop("limits_not_enforced", "복사본에서 git %s 가 실패했다 — %s" % (words[0], _how(done)))
        return done[1].split(b"\n")

    store = os.path.join(copy, os.fsdecode(ask("rev-parse", "--git-common-dir")[0]))
    # 다른 레포의 자료를 빌려 쓰면(`git clone --shared`) 옛 커밋은 거기에 있다. git 이 이어진 것까지 풀어 준다
    lent = [line[len(b"alternate: "):] for line in ask("count-objects", "-v") if line.startswith(b"alternate: ")]
    lent = [os.path.realpath(os.fsdecode(codecs.escape_decode(p[1:-1])[0] if p.startswith(b'"') else p)) for p in lent]
    data = _file_ids([os.path.join(store, name) for name in GIT_DATA] + lent)
    # 이것들은 자신을 막을 때만 걸린다. `modules/<경로>` 는 서브모듈의 기록이라, `.env` 라는 서브모듈이면 함께 막힐 뿐이다
    around = _file_ids([store, os.path.join(store, "modules")] + [above for folder in lent for above in Path(folder).parents])
    trees = _file_ids(os.fsdecode(line[len(b"worktree "):]) for line in ask("worktree", "list", "--porcelain") if line.startswith(b"worktree "))
    for path in denied:
        here = _file_ids([path])
        if not here:   # 그 사이에 지워졌다
            continue
        if here & around:
            return path
        for place in (path, *Path(path).parents):
            here = _file_ids([place])
            if here & data:
                return path
            if here & trees:
                break
    return ""


def preflight(codex: str, run: Run, args: list, denied: list, env: dict) -> None:
    """띄울 때와 같은 권한으로 짧은 명령을 돌려 제한이 실제로 걸리는지 본다(§5). 다르거나 알 수 없으면 Stop."""
    def differ(detail):
        return Stop("limits_not_enforced", detail)

    def results(done, names, who):
        """{이름: 됐나}. 시험 하나에 줄 하나가 정확히 있어야 한다."""
        if done is None or done[0] != 0:
            raise differ("%s 시험이 끝까지 돌지 않았다 — %s" % (who, _how(done)))
        lines = done[1].decode("utf-8", "replace").splitlines()
        if sorted(lines) != sorted(n + ("=ok" if n + "=ok" in lines else "=blocked") for n in names):
            raise differ(who + " 시험의 출력을 읽지 못했다")
        return {n: n + "=ok" in lines for n in names}

    made = []
    try:
        hides = hides_git_data(run.copy, denied, env)
        if hides:
            raise differ("막을 비밀 경로가 git 이 쓰는 자료라, 막으면 git 기록을 읽지 못한다: %r" % hides)
        with socket.socket() as server:
            server.bind(("127.0.0.1", 0))
            server.listen(8)
            mark = ".devbrew-probe-" + secrets.token_hex(4)
            inside = [os.path.join(run.copy, mark), os.path.join(run.tmp, mark)]
            for folder in dict.fromkeys([str(Path(run.raw).parent), tempfile.gettempdir(), "/tmp"]):
                handle, path = tempfile.mkstemp(prefix=mark, dir=folder)
                os.close(handle)
                made.append(path)
            outside = list(made)
            denied_file = _always_denied(run)
            made += [denied_file] + inside
            Path(denied_file).touch()
            # own_read 와 git 은 안팎에서 다 되어야 한다 — 아무것도 되지 않는 샌드박스를 「모두 막혔다」 로 읽지 않는다.
            # git 은 막은 경로가 .git 을 품었을 때 실패한다. 위의 확인이 놓친 것을 여기서 잡는다
            probes = [("own_read", "read", outside[0]), ("git", "git", run.copy), ("always_denied", "read", denied_file)]
            probes += [("write_copy", "create", inside[0]), ("write_tmp", "create", inside[1])]
            probes += [("write_outside_%d" % i, "append", p) for i, p in enumerate(outside)]
            probes += [("read_%d" % i, how, p) for i, (how, p) in enumerate(_read_probes(denied, run.copy))]
            probes.append(("connect", "connect", str(server.getsockname()[1])))
            names = [name for name, _, _ in probes]
            command = PROBE + [word for probe in probes for word in probe]
            free = results(_run(command, run.copy, env), names, "샌드박스 없는")
            held = results(_ask(codex, args, ["sandbox", "-P", run.permission, "-C", run.copy, "--"] + command, env),
                           names, "샌드박스 안의")
    except OSError as exc:
        raise differ("시험을 준비하지 못했다: %s" % exc) from exc
    finally:
        for path in made:
            try:
                os.unlink(path)
            except OSError:
                pass
    for name, how, target in probes:
        if not free[name]:
            if name.startswith("read_") and not os.access(target, os.R_OK):
                continue   # 나도 못 읽는 파일은 codex 도 못 읽는다 — 없는 파일과 같다
            raise differ("%s 는 샌드박스 없이도 되지 않아 막혔는지 알 수 없다" % name)
        if held[name] != (name in ("own_read", "git") or name in ("write_copy", "write_tmp") and not run.read_only):
            raise differ("%s %s: %s" % (how, target, "막히지 않았다" if held[name] else "막혔다"))


def _write(path: Path, text: str) -> None:
    """옆에 쓴 뒤 바꿔 넣는다 — 중간에 죽어도 반쯤 쓰인 파일이 남지 않는다."""
    handle, temp = tempfile.mkstemp(prefix=".codex-review-", dir=str(path.parent))
    try:
        with os.fdopen(handle, "w", encoding="utf-8") as fh:
            fh.write(text)
        os.replace(temp, str(path))
    except BaseException:
        os.unlink(temp)
        raise


def write_failure(out: Path, reason: str, run_id: str = "") -> None:
    """목록 자리에 실패 표시만 쓴다. `findings:` 를 쓰면 하류가 「지적 0건인 정상 결과」 로 읽는다(§6).
    `wait` 는 실행 id 를 주석으로 남긴다 — 나중에 자기가 쓴 표시만 알아보고 걷는다."""
    clean = " ".join("".join(c if c.isprintable() else " " for c in reason).split())
    text = "meta:\n  codex_failed: true\n  reason: %s\n" % json.dumps(clean, ensure_ascii=False)
    if run_id:
        text = "# codex-review %s\n" % run_id + text
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        _write(out, text)
    except OSError:   # 폴더에 쓸 수 없어도 파일은 고칠 수 있을 때가 있다 — 앞 라운드의 목록을 남기지 않는다
        if out.is_symlink():   # 가리키는 파일을 덮지 않는다
            raise
        out.write_text(text, encoding="utf-8")


def _own_marker(run: Run) -> bool:
    """목록 자리에 있는 것이 이 실행의 `wait` 가 쓴 실패 표시 그대로인가."""
    try:
        text = Path(run.out).read_bytes()
    except FileNotFoundError:
        return False
    return bool(re.fullmatch(rb'# codex-review %s\nmeta:\n  codex_failed: true\n  reason: "[A-Za-z0-9_]+"\n' % run.run_id.encode(), text))


def _state_path(run: Run) -> Path:
    return Path(run.raw).parent / ("run-%s.json" % run.run_id)


# 잠금이 없는 파일 시스템이 내는 오류. EBADF 는 리눅스 NFS 다 — 배타 잠금에 쓰기로 연 파일을 요구하는데 폴더는 그렇게 열 수 없다
NO_LOCKS = (errno.ENOTSUP, errno.EOPNOTSUPP, errno.ENOLCK, errno.ENOSYS, errno.EBADF)


@functools.lru_cache(maxsize=None)
def _no_lock(run_dir: str, why: str) -> None:   # 같은 폴더는 한 번만 알린다
    say("%r 을 잠글 수 없어(%s) 잠그지 않고 이어 간다 — 이 폴더에서 다른 `start` 나 `wait` 를 함께 돌리지 않는다" % (run_dir, why))


@contextlib.contextmanager
def _locked(run_dir: Path):
    """실행 폴더의 표시와 목록을 한 번에 한 프로세스만 고친다. 폴더 자신을 잠가 파일을 새로 두지 않는다.
    창이나 턴을 기다리는 동안에는 쥐지 않는다. 쥔 채로 다시 부르면 자기를 기다리며 멈춘다."""
    handle = os.open(str(run_dir), os.O_RDONLY | os.O_DIRECTORY)
    try:
        try:
            fcntl.flock(handle, fcntl.LOCK_EX)
        except OSError as exc:
            if exc.errno not in NO_LOCKS:
                raise
            _no_lock(str(run_dir), exc.strerror)
        yield
    finally:
        os.close(handle)


def _take_marks(run: Run) -> None:
    """다른 `start` 나 `close` 가 그 사이에 적은 `replaced` 와 `closed` 를 받는다. 한 번 참이면 되돌리지 않는다."""
    told = _load_run(_state_path(run))
    run.replaced, run.closed = run.replaced or told.replaced, run.closed or told.closed


def _save(run: Run) -> None:
    with _locked(_state_path(run).parent):
        try:
            _take_marks(run)   # `close` 는 한 실행을 몇 분씩 쥔다. 앞서 읽은 값으로 표시를 덮지 않는다
        except Stop:   # 처음 적거나, 읽을 수 없게 된 파일이다
            pass
        _write(_state_path(run), _state_text(run))


def _state_text(run: Run) -> str:
    return json.dumps(asdict(run), indent=1) + "\n"


def _note(run: Run) -> None:
    """치우는 길에서 상태를 적는다. 적지 못해도 치우기를 막지 않는다 — 다시 치워도 탈이 없다."""
    try:
        _save(run)
    except OSError as exc:
        say("상태 파일을 쓰지 못했다 — %r: %s" % (str(_state_path(run)), exc.strerror))


def _tmp_path(run_id: str) -> str:
    return os.path.join(TMP_BASE, "devbrew-codex-" + run_id)


def _odd_places(*places: str) -> list:
    """제어 글자나 줄바꿈이 든 경로. 상태 파일에 두지 않는다 — 판결 줄과 알리는 줄에 실린다."""
    return [place for place in places if re.search(BREAKS, place)]


def _load_run(path: Path) -> Run:
    """상태 파일 하나. 리뷰 대상 레포가 심은 파일일 수 있어, 창 · 복사본 · 임시 폴더 · 상태 파일 · 원문의 자리가
    모두 이 실행 id 의 것이 아니면 받지 않는다 — 그래야 다른 창을 끝내거나 다른 폴더를 지우거나 다른 파일에 쓰지 않는다.
    복사본이 이 레포의 것인지는 지울 때 `qg-worktree.sh remove` 가 본다."""
    try:
        run = Run(**json.loads(path.read_text(encoding="utf-8")))
    except (OSError, ValueError, TypeError, RecursionError) as exc:
        raise Stop("state_unreadable", repr(str(path))) from exc
    typed = all(type(getattr(run, f.name)).__name__ == f.type for f in fields(run))
    if not (typed and re.fullmatch(r"[0-9a-f]{8}", run.run_id) and _state_path(run) == path
            and Path(run.raw).name == "raw-%s.md" % run.run_id
            and run.window == "codex-review-" + run.run_id and run.tmp == _tmp_path(run.run_id)
            and re.fullmatch(r"/.*/\.claude/worktrees/qg-codex-[A-Za-z0-9_-]{1,8}-" + run.run_id, run.copy)
            and re.fullmatch(r"[A-Za-z0-9_]*", run.failed)
            and not _odd_places(run.copy, run.record, run.out, run.raw, run.prompt)):
        raise Stop("state_unreadable", repr(str(path)))
    return run


def _out_allowed(out: Path, run_dir: Path) -> bool:
    """목록의 자리는 실행 폴더나 그 바로 위뿐이다. 심은 상태 파일이 다른 파일을 덮게 하지 못한다."""
    return os.path.realpath(str(out.parent)) in (str(run_dir), str(run_dir.parent))


def _own_tmp(run: Run) -> bool:
    """`start` 가 만든 전용 임시 폴더가 있나. 레포 밖이라 리뷰 대상 레포는 이것을 심지 못한다."""
    try:
        info = os.lstat(run.tmp)
    except OSError:
        return False
    return stat.S_ISDIR(info.st_mode) and info.st_uid == os.geteuid()


def _says_closed(path: Path) -> bool:
    """이미 닫았다고 적힌 실행. 치울 것도 읽을 답도 없어 나머지 칸은 보지 않는다 — 레포를 옮겨 자리가 달라졌어도 된다."""
    try:
        return json.loads(path.read_text(encoding="utf-8"))["closed"] is True
    except (OSError, ValueError, TypeError, KeyError, RecursionError):
        return False


def _maybe_ours(path: Path) -> bool:
    """우리가 쓴 상태 파일일 수 있나 — 보통 파일만이다. 확인하지 못했으면 참이다: 목록에 남아 `_load_run` 이 멈춘다."""
    try:
        return stat.S_ISREG(os.lstat(path).st_mode)
    except FileNotFoundError:
        return False
    except OSError:
        return True


def _open_states(run_dir: Path) -> list:
    """이 폴더에서 아직 닫지 않은 실행의 상태 파일. 보통 파일이 아니면 우리가 쓴 것이 아니라 열지 않는다 — `/dev/zero` 를 가리키는
    링크는 끝없이 읽고, 파이프는 쓰는 쪽이 없으면 여는 데서 멈춘다."""
    return [p for p in sorted(run_dir.glob("run-*.json"))
            if re.fullmatch(r"run-[0-9a-f]{8}\.json", p.name) and _maybe_ours(p) and not _says_closed(p)]


def _check_run_dir(run_dir: Path) -> bool:
    """실행 폴더가 있으면 참, 없으면 거짓. 볼 수 없으면 Stop — 빈 폴더로 읽지 않는다."""
    try:
        os.listdir(run_dir)
    except FileNotFoundError:
        return False
    except OSError as exc:
        raise Stop("run_dir_unreadable", "%r: %s" % (str(run_dir), exc.strerror)) from exc
    return True


def open_runs(run_dir: Path) -> list:
    """이 폴더의 열린 실행을 오래된 것부터. 읽지 못하는 것이 있으면 Stop — 그 창이 남았는지 알 수 없다."""
    return sorted((_load_run(p) for p in _open_states(run_dir)), key=lambda run: run.started_at)


def _hc(hc: str, verb: str, *words: str, timeout: float = 0):
    return _run([hc, verb, "--json", *words], "/", dict(os.environ), timeout)


def _hc_told(done):
    """(종료 코드, JSON). `hc` 는 결과를 표준 출력에, 오류를 표준 오류에 JSON 으로 낸다. 읽지 못하면 None."""
    try:
        told = json.loads((done[1] if done[0] == 0 else done[2]).decode("utf-8")) if done else None
    except ValueError:
        told = None
    return (done[0], told) if isinstance(told, dict) else None


def _window(hc: str, run: Run, timeout: float = 0) -> tuple:
    """(`live` · `finished` · `gone`, 빈 글). 알 수 없으면 (빈 글, 까닭)이고, 끝난 것으로 치지 않는다."""
    done = _hc(hc, "get", run.window, timeout=timeout)
    code, told = _hc_told(done) or (None, {})
    error = told.get("error")
    if code == 0 and told.get("name") == run.window and told.get("state") in ("live", "finished"):
        return told["state"], ""
    if code and isinstance(error, dict) and error.get("kind") == "not_found":
        return "gone", ""
    return "", "hc get: " + _how(done)


def _remove_tmp(run: Run) -> None:
    if not os.path.lexists(run.tmp):
        return
    if not _own_tmp(run):
        raise OSError("내가 만든 폴더가 아니다")
    os.chmod(run.tmp, 0o700)
    for base, dirs, _ in os.walk(run.tmp):   # 테스트가 남긴 읽기 전용 폴더는 그대로는 지워지지 않는다
        for path in (os.path.join(base, d) for d in dirs):
            if not os.path.islink(path):
                os.chmod(path, 0o700)
    shutil.rmtree(run.tmp)


def close_run(run: Run, now: bool, limit: float = 0) -> str:
    """창 → 복사본 → 임시 폴더 차례로 치운다(§9). 창이 끝난 것을 보지 못하면 복사본을 지우지 않고 Stop.
    `now` 도 시간 초과도 아니면 도는 턴이 끝나기를 `limit` 까지 기다리고, 그래도 돌면 아무것도 치우지 않고 `pending` 이다.
    제한을 확인한 실행만 `record` 가 있다 — 없으면 기다리지도, 답을 쌓지도 않는다. 다른 사유의 실패는 기다린다:
    빈 답 뒤에 재촉한 턴이 도는 동안에도 앞 실패의 사유가 남아 있다."""
    unsure = _not_of_this_repo(run)
    places = "창 %s · %s" % (run.window, "%s: %r" % (unsure, str(_state_path(run))) if unsure else "복사본 %r" % run.copy)
    hc = shutil.which("hc")
    if not hc:
        raise Stop("hc_missing", "창이 끝났는지 알 수 없다 — " + places)
    if run.record and _turn_running(run, hc, 0 if now or run.failed == "timeout" else limit):
        return "pending"
    limit = time.monotonic() + WINDOW_TIMEOUT

    def rest() -> float:
        return max(limit - time.monotonic(), 1)   # 0 은 `_hc` 의 기본값을 뜻한다

    def but(verb, done, why) -> str:
        """창을 치우지 못한 까닭. `hc` 가 실패하지 않았으면 빈 글이다."""
        return "".join(" · " + w for w in ("" if done and done[0] == 0 else "hc %s: %s" % (verb, _how(done)), why) if w)
    done = _hc(hc, "kill", run.window, timeout=rest())
    while True:
        state, why = _window(hc, run, rest())
        if state in ("finished", "gone"):
            break
        if time.monotonic() > limit:
            raise Stop("window_alive", "창이 끝난 것을 보지 못했다 — " + places + but("kill", done, why))
        time.sleep(POLL)
    done = _hc(hc, "rm", run.window, timeout=rest())
    state, why = _window(hc, run, rest())
    if state != "gone":
        raise Stop("cleanup_failed", "끝난 창을 목록에서 지우지 못했다 — " + places + but("rm", done, why))
    if not unsure or os.path.lexists(run.copy):   # 폴더가 없어도 git 의 등록은 남아 있을 수 있다. 상태 파일이 적은 폴더에서 git 을 부르지 않는다 — 레포가 심은 git 설정이 돌 수 있다
        done = _worktree("remove", run.copy)
        if os.path.lexists(run.copy):
            raise Stop("cleanup_failed", "복사본을 지우지 못했다 — %s%s" % (places, "" if unsure else " · " + _why(done)))
        if not done or done[0] != 0:
            say("복사본의 git 등록을 확인하거나 지우지 못했다 — " + _why(done))
    try:
        _remove_tmp(run)
    except OSError as exc:
        raise Stop("cleanup_failed", "임시 폴더를 지우지 못했다 — 창 %s · %s (%s)" % (run.window, run.tmp, exc.strerror or exc)) from exc
    run.closed = True
    _note(run)
    return "closed"


def _worktree(*words: str):
    return _run(["bash", str(HERE / "qg-worktree.sh"), *words], os.getcwd(), dict(os.environ), COPY_TIMEOUT)


def _why(done) -> str:
    if done is None:
        return "qg-worktree.sh 를 띄우지 못했거나 %d초 안에 끝나지 않았다" % COPY_TIMEOUT
    return done[2].decode("utf-8", "replace").strip()


def _not_of_this_repo(run: Run) -> str:
    """복사본이 지금 레포의 것이면 빈 글, 아니면 까닭. `remove` 는 지금 레포의 것만 지우고, 그 밖의 경로는 심은 글일 수 있어 옮기지 않는다."""
    try:
        here = os.path.realpath(str(project_roots(Path.cwd())[0]))
    except (Stop, OSError) as exc:
        return "지금 레포를 알 수 없어 복사본이 이 레포의 것인지 모른다(%s)" % exc
    return "" if run.copy.rpartition("/.claude/worktrees/")[0] == here else "복사본은 이 레포 밖에 있다고 적혀 있고, 만든 레포에서 불러야 지워진다"


def _close_all(run_dir: Path, now: bool, session: str = "", mine: str = "") -> bool:
    """이 폴더의 열린 실행을 모두 닫는다. 도는 턴이 있어 남긴 것이 있으면 거짓 — 다시 부르면 이어서 닫는다.
    하나가 깨졌거나 닫히지 않아도 나머지는 닫고, 더 기다릴 것이 없을 때 첫 문제를 올린다. `session` 을 주면 그 세션이 띄운 것만 닫는다.
    `mine` 은 부르는 세션이다. 주면 다른 세션이 띄운 것을 닫았을 때 알린다.
    표준 출력에는 확인한 창 이름과 우리 글만 싣는다 — 세션 폴더를 지우는 두 스크립트가 그대로 옮긴다."""
    limit, problem, running, failed, stopped = time.monotonic() + WAIT_LIMIT, None, [], [], False
    try:
        for path in _open_states(run_dir):
            run = None
            try:
                run = _load_run(path)
                if session not in ("", run.session_id):
                    say("다른 세션이 띄운 창이라 닫지 않았다: " + run.window)
                elif close_run(run, now, limit) == "pending":
                    running.append(run.window)
                elif mine not in ("", run.session_id):
                    say("다른 세션이 띄운 창을 닫았다: " + run.window)
            except (Stop, OSError) as exc:
                if run:
                    failed.append(run.window)
                if problem:
                    say("닫지 못한 실행이 더 있다 — %s" % exc)
                problem = problem or exc
    except KeyboardInterrupt:   # 부른 쪽이 시간을 넘겨 끝냈다. 어디까지 닫았는지는 상태 파일에 있다
        stopped = True
        say("닫다가 멈췄다")
    if running:
        print("도는 턴이 있어 아직 닫지 않은 창: " + " ".join(running))
    if failed:
        print("다 닫지 못한 실행: " + " ".join(failed))
        if not shutil.which("hc"):
            print(HC_MISSING)
    if running or stopped:
        if problem:
            say("닫지 못한 실행이 있다 — %s" % problem)
        return False
    if problem:
        raise problem
    return True


def _give_up(run_dir: Path, session: str = "") -> None:
    """열린 실행마다 답을 더 받지 않는다고 적는다. 닫기 전에 모두 적는다 — 닫지 못하거나 닫다가 죽어도 `wait` 가 그 답을 이번 것으로 내지 않는다."""
    for path in _open_states(run_dir):
        try:
            run = _load_run(path)
            if session not in ("", run.session_id):
                continue
            run.replaced = True
            try:
                _save(run)
            except OSError:   # 폴더에 쓸 수 없어도 파일은 고칠 수 있을 때가 있다. 비우지 않고 덮어써, 도중에 막혀도 창 이름을 잃지 않는다
                with _locked(run_dir), path.open("r+", encoding="utf-8") as fh:
                    _take_marks(run)
                    fh.write(_state_text(run))
                    fh.truncate()
        except Stop:   # 닫을 때 알린다
            pass
        except OSError as exc:
            say("앞 실행이라고 적지 못했다 — %r: %s" % (str(path), exc.strerror))


def _session_shaped(folder: Path) -> bool:
    """세션 폴더(`qg-gc.py` 와 같은 규칙)나 문서 리뷰의 상태 폴더(`docreview_state.py state-dir-for`)의 꼴인가."""
    return bool(re.fullmatch(r"[A-Za-z0-9_-]{8,}|[A-Za-z0-9._-]+-[0-9a-f]{16}", folder.name)) and not folder.is_symlink()


def _last_try(run: Run) -> int:
    """닫아 본 때. 상태 파일의 ctime 에 남는다."""
    try:
        return os.lstat(_state_path(run)).st_ctime_ns
    except OSError:
        return 0


def _mark_try(run: Run) -> None:
    """이제 닫아 볼 것을 뒤로 보낸다 — 닫히지 않는 하나가 늘 앞에서 나머지를 막지 않게. 시각을 그대로 다시 적으면 ctime 만 바뀐다."""
    try:
        info = os.lstat(_state_path(run))
        os.utime(_state_path(run), ns=(info.st_atime_ns, info.st_mtime_ns), follow_symlinks=False)
    except OSError:   # 차례가 바뀌지 않을 뿐이다
        pass


def _close_leftovers(run_dir: Path, session: str) -> bool:
    """이 리뷰의 앞 실행은 모두 닫는다. 도는 턴이 있어 남긴 것이 있으면 거짓. `session` 은 부르는 세션이다.
    다른 세션의 것은 하루가 넘었을 때만 닫고, 닫았거나 닫지 못하면 알리고 넘어간다."""
    if not _close_all(run_dir, False, mine=session):
        return False
    old, sessions = [], run_dir.parent.parent
    try:
        parents = sorted(sessions.iterdir())   # glob 은 볼 수 없는 폴더를 말없이 뺀다
    except FileNotFoundError:
        parents = []
    except OSError as exc:
        say("다른 세션의 실행 폴더를 찾지 못했다 — %r: %s" % (str(sessions), exc.strerror))
        parents = []
    for parent in parents:
        folder = parent / run_dir.name
        try:
            if folder == run_dir or not _session_shaped(parent) or not parent.is_dir() or folder.is_symlink() or not _check_run_dir(folder):
                continue
        except (Stop, OSError) as exc:
            say("다른 세션이 남긴 실행을 읽지 못했다 — %s" % exc)
            continue
        for path in _open_states(folder):
            try:
                run = _load_run(path)
                if time.time() - run.started_at > STALE_AFTER:
                    old.append(run)
            except Stop as exc:
                say("다른 세션이 남긴 실행을 읽지 못했다 — %s" % exc)
    old.sort(key=_last_try)
    for i, run in enumerate(old):
        _mark_try(run)
        try:
            close_run(run, True)
            if run.session_id != session:   # 문서 리뷰의 실행 폴더는 문서마다 하나라 이 세션의 것도 여기 있다
                say("다른 세션이 띄운 창을 닫았다: " + run.window)
        except (Stop, OSError) as exc:
            say("앞서 남은 실행을 치우지 못했다 — %r: %s" % (str(_state_path(run)), exc))
            if _reason(exc) not in ("window_alive", "hc_missing"):   # 바로 실패한 것이다 — 늘 못 치우는 하나가 뒤의 것까지 남기지 않게 한다
                continue
            if old[i + 1:]:   # 끝나지 않는 창은 하나에 10초쯤 든다. 부른 쪽의 시간을 다 쓰지 않게 멈춘다
                say("그래서 이것도 이번에는 치우지 않았다 — " + " · ".join(run.window for run in old[i + 1:]))
            break
    return True


def _find_codex(project: Path) -> str:
    """codex 의 절대 경로. 형제 `detect_codex.sh` 가 쓸 수 없다고 하면 그 사유로 끝낸다."""
    done = _run(["bash", str(HERE / "detect_codex.sh")], str(project), dict(os.environ))
    lines = done[1].decode("utf-8", "surrogateescape").splitlines() if done and done[0] == 0 else []
    told = dict(line.split(": ", 1) for line in lines if ": " in line)
    if told.get("codex_available") == "true" and told.get("codex_path", "").startswith("/"):
        return told["codex_path"]
    if told.get("codex_available") == "false" and re.fullmatch(r"[a-z_]+", told.get("skip_reason", "")):
        raise Unavailable(told["skip_reason"])
    raise Stop("detect_failed", "detect_codex.sh 의 출력을 읽지 못했다 — " + _how(done))


def _record_lines(path: Path):
    """세션 기록의 (종류, 내용). 쓰이는 중이라 잘린 줄은 넘긴다."""
    with path.open(encoding="utf-8", errors="replace") as fh:
        for line in fh:
            try:
                item = json.loads(line)
            except ValueError:
                continue
            if isinstance(item, dict) and isinstance(item.get("payload"), dict):
                yield item.get("type"), item["payload"]


def _contexts(path: Path, run: Run) -> list:
    """이번 실행의 기록이면 그 `turn_context` 들, 아니면 빈 목록."""
    lines = _record_lines(path)
    kind, meta = next(lines, (None, {}))
    if kind != "session_meta" or meta.get("cwd") != run.copy or meta.get("source") != "cli":
        return []
    try:
        born = datetime.datetime.fromisoformat(str(meta.get("timestamp")).replace("Z", "+00:00")).timestamp()
    except ValueError:
        return []
    contexts = [payload for kind, payload in lines if kind == "turn_context"] if born >= run.started_at else []
    names = [c["active_permission_profile"].get("id") for c in contexts if isinstance(c.get("active_permission_profile"), dict)]
    return contexts if run.permission in names else []


def _codex_home() -> Path:
    return Path(os.path.abspath(os.environ.get("CODEX_HOME") or os.path.expanduser("~/.codex")))


def find_record(run: Run, codex_home: Path):
    """이번 실행의 세션 기록. 띄운 뒤에 생겼고, 이 복사본에서, 창으로, 이번 무작위 권한 이름으로 돈 것(§5).
    실행에 기록의 자리가 이미 적혀 있으면 그것만 본다 — 아니면 None 이다."""
    for path in codex_home.glob("sessions/*/*/*/rollout-*.jsonl"):
        try:
            if run.record in ("", str(path)) and path.stat().st_mtime >= run.started_at and _contexts(path, run):
                return path
        except OSError:
            continue
    return None


def limits_applied(context: dict, run: Run, denied: list) -> bool:
    """codex 가 적은 「적용된 권한」 에 우리가 준 것이 다 있나. 칸이 없거나 꼴이 다르면 거짓이다.
    막는 경로는 codex 가 준 글자 그대로 적는다(없는 경로 · 링크 · 글롭까지 codex-cli 0.177.3 에서 봄). 더 막은 것은 괜찮다."""
    try:
        profile = context["permission_profile"]
        files = profile["file_system"]
        places = {"read": set(), "write": set(), "deny": set()}
        for entry in files["entries"]:
            where = entry["path"]
            places[entry["access"]].add(where.get("path") or where.get("pattern") or json.dumps(where))
        return (places["write"] == (set() if run.read_only else {run.copy, run.tmp})
                # 늘 막는 경로가 빠지면 사용자의 명령 규칙이 샌드박스를 벗긴다
                and places["deny"].issuperset(key for path in [_always_denied(run)] + denied for key in _deny_keys(path))
                and files["type"] == "restricted" and profile["network"] == "restricted"
                and context["approval_policy"] == "never")
    except (KeyError, TypeError, AttributeError):
        return False


def _launch(args, run_dir: Path) -> Run:
    """복사본을 만들고, 제한을 확인하고, 띄우고, 다시 확인한다(§3 의 3–6). 실패하면 만든 것을 치운다."""
    project = Path.cwd()
    codex = _find_codex(project)
    hc = shutil.which("hc")
    if not hc:
        raise Unavailable("hc_missing", HC_MISSING)
    try:
        prompt = Path(args.prompt).read_bytes().decode("utf-8")
    except (OSError, ValueError) as exc:
        raise Stop("prompt_unreadable", repr(args.prompt)) from exc
    if not prompt.strip():
        raise Stop("prompt_unreadable", repr(args.prompt) + " 가 비어 있다")
    session = args.session[:8]
    if not re.fullmatch(r"[A-Za-z0-9_-]+", session):
        raise Stop("bad_session", "세션 id 의 앞 8자는 영문 · 숫자 · - · _ 여야 한다")
    home = Path(os.path.expanduser("~"))
    codex_home = _codex_home()
    roots, shallow = project_roots(project), []   # 첫째가 복사본을 두는 곳이다
    for folder in args.session_dir:
        more, narrow = session_roots(Path(folder), home)
        roots, shallow = list(dict.fromkeys(roots + more)), shallow + narrow
    shallow = [place for place in dict.fromkeys(shallow) if place not in roots]
    for store in lost_main_checkouts(roots):
        say("기록이 %r 에 있는 레포의 본 checkout 을 확인하지 못했다. 다른 폴더에 있으면 거기의 .env 는 막지 못했고 codex 가 읽을 수 있다. "
            "그 레포의 git 설정 core.worktree 에 자리를 적으면 막는다" % str(store))
    run_id = secrets.token_hex(4)
    run = Run(run_id=run_id, window="codex-review-" + run_id, permission=permission_name(),
              copy="%s/.claude/worktrees/qg-codex-%s-%s" % (os.path.realpath(str(roots[0])), session, run_id),
              tmp=_tmp_path(run_id), out=os.path.abspath(args.out), raw=str(run_dir / ("raw-%s.md" % run_id)),
              prompt=os.path.abspath(args.prompt), session_id=args.session, started_at=time.time(),
              read_only=tests_disabled(), web=web_allowed())
    odd = _odd_places(run.copy, run.out, run.raw, run.prompt, str(codex_home))
    if odd:   # 상태 파일에 적으면 뒤에 `wait` 와 `close` 가 받지 않는다
        raise Stop("bad_path", "경로에 제어 글자나 줄바꿈이 있다: " + " · ".join(map(repr, odd)))
    _save(run)   # 무엇이든 만들기 전에 적는다 — 여기서 죽어도 다음 `start` 가 치울 수 있다
    try:
        links = [word for path in args.link for word in ("--link", path)]
        done = _worktree("create-codex", args.commit, args.session, run_id, *links)
        if not done or done[0] != 0 or os.fsdecode(done[1]).splitlines()[-1:] != [run.copy]:
            raise Stop("copy_failed", _why(done))
        for line in filter(None, map(str.strip, done[2].decode("utf-8", "replace").splitlines())):   # 만들었어도 경고가 있을 수 있다
            say(line)
        os.mkdir(run.tmp, 0o700)
        # 띄우기 전 확인도 띄울 때와 같은 환경 변수로 한다. HOME 은 hc 가 스스로 넣어 주므로 띄우는 줄에는 싣지 않는다
        given = {"PATH": os.environ.get("PATH", os.defpath), "TMPDIR": run.tmp, "CODEX_HOME": str(codex_home)}
        env = {**given, "HOME": str(home)}
        denied = secret_paths(roots, Path(run.copy), home, codex_home, run_dir, shallow)
        words = codex_args(run, denied, codex_profile(project, codex_home))
        words += mcp_off_args(codex, words, env)
        preflight(codex, run, words, denied, env)
        run.started_at = time.time()
        _save(run)
        # hc 는 부른 쪽의 환경 변수를 넘기지 않는다. 명령 줄은 남이 볼 수 있어 셋만 싣는다. 창은 hc 서버를 띄운 셸의 변수를
        # 물려받으므로 git 의 것은 뺀다 — 남아 있으면 codex 의 git 이 다른 레포를 본다
        unset = [word for name in git_variables() for word in ("-u", name)]
        done = _run([hc, "run", "--json", "--bg", "--no-notify", "--no-parent", "--name", run.window, "--cwd", run.copy, "--",
                     "/usr/bin/env", *unset, *("%s=%s" % pair for pair in given.items()), codex, *words, "--", prompt], "/", dict(os.environ))
        told = _hc_told(done)
        if not told or told[0] != 0 or told[1].get("name") != run.window:
            raise Stop("launch_failed", "hc run 이 창을 띄우지 못했다 — " + _how(done))
        limit = time.monotonic() + RECORD_WAIT
        while True:
            record = find_record(run, codex_home)
            if record:
                break
            if time.monotonic() > limit:
                why = "%r 아래에 이번 실행의 기록이 없다" % str(codex_home / "sessions")
                if not (codex_home / "auth.json").is_file():
                    why += (". 로그인 파일도 없어 창에 로그인 화면이 떠 있었을 수 있다 — `printenv OPENAI_API_KEY | "
                            "codex login --with-api-key` 나 `codex login` 을 한 번 하면 로그인이 저장된다")
                raise Stop("no_record", why)
            time.sleep(POLL)
        applied = [limits_applied(context, run, denied) for context in _contexts(record, run)]
        if not applied or not all(applied):   # 빈 목록을 「모두 같다」 로 읽지 않는다
            raise Stop("limits_differ", repr(str(record)))
        run.record = str(record)
        _save(run)
        return run
    except BaseException as exc:
        run.failed = _reason(exc)   # 닫은 뒤에 함께 적는다 — 적지 못한다고 창을 남기지 않는다
        try:
            close_run(run, True)
        except (Stop, OSError) as left:
            _note(run)
            say("띄우다 만 것을 치우지 못했다 — %s" % left)
        raise


def _reason(exc: BaseException) -> str:
    if isinstance(exc, Stop):
        return exc.reason
    return "interrupted" if isinstance(exc, KeyboardInterrupt) else "unexpected_error"


def _fail(exc: BaseException, out, run_id: str = "") -> int:
    """까닭과 판결 줄을 내고, `out` 이 있으면 거기에 실패 표시를 쓴다."""
    reason, code = _reason(exc), 3 if isinstance(exc, Unavailable) else 1
    if not isinstance(exc, Stop):
        traceback.print_exception(type(exc), exc, exc.__traceback__)
    elif exc.detail:
        say(exc.detail)
    if out:
        try:
            write_failure(out, reason, run_id)
        except OSError as left:
            say("실패 표시를 쓰지 못했다 — %r: %s" % (str(out), left.strerror))
    print("codex-review: %s %s" % ("UNAVAILABLE" if code == 3 else "FAILED", reason))
    return code


@dataclass
class Turn:
    id: str
    started_at: float
    state: str   # running · complete · aborted
    answer: str = ""
    error: str = ""   # 오류의 종류. 오류 없이 끝났으면 빈 글
    message: str = ""   # 오류와 함께 온 글. 사람에게 보이기만 한다


def _error_name(error: dict) -> str:
    """판결 줄에 싣는 한 낱말. codex 는 종류를 글이나 {종류: 자세한 것} 으로 적는다."""
    info = error.get("codex_error_info")
    if isinstance(info, dict) and len(info) == 1:
        info = next(iter(info))
    return info if isinstance(info, str) and re.fullmatch(r"[A-Za-z0-9_]+", info) else "turn_error"


def _error_message(error: dict) -> str:
    """codex 가 오류에 붙인 글(한도가 언제 풀리는지 등). 바깥에서 온 글이라 한 줄로 만들고, 토큰처럼 생긴 것을 가리고, 짧게 자른다."""
    text = error.get("message")
    if not isinstance(text, str):
        return ""
    line = " ".join("".join(c if c.isprintable() else " " for c in text).split())
    return re.sub(r"(?<![A-Za-z0-9])(?:sk-|eyJ)[\w.*-]+", "<REDACTED>", line)[:300]


def read_turns(record: Path) -> list:
    """세션 기록의 턴을 시작한 차례로. 모르는 이벤트와 칸은 넘기고, 필요한 칸의 꼴이 다르면 Stop."""
    turns = {}

    def turn(event):
        if not isinstance(event["turn_id"], str):
            raise TypeError("turn_id")
        return turns.setdefault(event["turn_id"], Turn(event["turn_id"], 0.0, "running"))

    try:
        with record.open("rb") as fh:
            for line in fh:
                try:
                    item = json.loads(line.decode("utf-8"))
                except (ValueError, RecursionError):
                    if line.endswith(b"\n"):
                        raise
                    break   # 쓰이는 중인 마지막 줄 — 다음에 다시 읽는다
                if item["type"] != "event_msg":
                    continue
                event = item["payload"]
                if event["type"] == "task_started":
                    turn(event).started_at = float(event["started_at"] + 0)   # 글이면 TypeError
                elif event["type"] == "task_complete":
                    answer, error = event["last_agent_message"], event.get("error")
                    if not isinstance(answer, (str, type(None))) or not isinstance(error, (dict, type(None))):
                        raise TypeError("task_complete")
                    ended = turn(event)
                    ended.state, ended.answer = "complete", answer or ""
                    ended.error, ended.message = ("", "") if error is None else (_error_name(error), _error_message(error))
                elif event["type"] == "turn_aborted" and turn(event).state == "running":
                    turn(event).state = "aborted"
    except (OSError, ValueError, KeyError, TypeError, RecursionError) as exc:
        raise Stop("record_unreadable", "%r (%s: %s)" % (str(record), type(exc).__name__, exc)) from exc
    return list(turns.values())


def _answered(turns: list) -> list:
    return [t for t in turns if t.state == "complete" and not t.error and t.answer.strip()]


def _running(turns: list, now: float) -> bool:
    """기다려 줄 턴이 도나. 시작한 지 1시간을 넘긴 턴은 기다리지 않는다."""
    return any(t.state == "running" and now - t.started_at <= TURN_LIMIT for t in turns)


def judge(turns: list, started_at: float, window_alive: bool, now: float) -> tuple:
    """(`done` · `failed` · `pending`, 실패한 사유). 위에서부터 먼저 맞는 것이 답이다(§6)."""
    if _answered(turns):
        return ("pending", "") if window_alive and _running(turns, now) else ("done", "")
    if turns and turns[-1].state == "complete":
        return "failed", turns[-1].error or "empty_answer"
    if not window_alive:
        return "failed", "window_gone"
    return ("failed", "timeout") if now - started_at > TURN_LIMIT else ("pending", "")


def _save_answers(run: Run, answers: list) -> None:
    text = "\n\n".join("<!-- codex 의 답 %d -->\n%s" % (i, t.answer) for i, t in enumerate(answers, 1)) + "\n"
    try:
        _write(Path(run.raw), text)
    except (OSError, ValueError) as exc:
        raise Stop("raw_not_saved", "%r: %s" % (run.raw, exc)) from exc
    run.answers = len(answers)
    _note(run)


def _read(run: Run, record) -> list:
    """이 실행의 턴들. 기록이 없거나 앞서 쌓은 답이 거기에 없으면 Stop."""
    if not record:
        raise Stop("record_unreadable", "상태 파일이 적은 자리에 이 실행의 기록이 없다: %r" % str(_state_path(run)))
    turns = read_turns(record)
    if os.path.isfile(run.raw) and len(_answered(turns)) < run.answers:
        raise Stop("record_unreadable", "앞서 읽은 답이 기록에 없다: %r" % run.record)
    return turns


def _keep(run: Run, turns: list) -> None:
    """끝난 답을 원문 파일에 쌓는다. 다른 턴이 도는 중이어도 먼저 쌓는다 — 뒤에 기록이 사라져도 남는다."""
    answers = _answered(turns)
    if len(answers) > (run.answers if os.path.isfile(run.raw) else 0):
        _save_answers(run, answers)


def _turn_running(run: Run, hc: str, limit: float) -> bool:
    """도는 턴이 끝나기를 기다린다. `limit` 이 지나도 돌면 참. 그동안 끝난 답은 `wait` 와 같이 쌓는다.
    `limit` 이 0 이면 창을 묻지 않고 이미 끝난 답만 쌓는다. 기록을 읽지 못하면 받을 답이 없으므로 기다리지 않는다."""
    record, unsaved, before = find_record(run, _codex_home()), None, run.answers
    while True:
        alive = limit and _window(hc, run, WINDOW_TIMEOUT)[0] not in ("finished", "gone")
        try:
            turns = _read(run, record)
        except Stop as exc:
            say("기록을 읽지 못해 기다리지 않는다. 옮기지 못한 답이 있을 수 있다 — %s" % exc)
            return False
        try:
            _keep(run, turns)
            unsaved = None
        except Stop as exc:
            unsaved = exc
        running = bool(alive) and _running(turns, time.time())
        if not running or time.monotonic() + WAIT_POLL > limit:
            break
        time.sleep(WAIT_POLL)
    if unsaved:
        say("답을 옮겨 두지 못했다. codex 의 기록에는 있다: %r — %s" % (run.record, unsaved))
    elif run.answers > before:
        say("`wait` 가 내지 않은 답을 원문 파일에 쌓았다: %r" % run.raw)
    return running


def _look(run: Run, record, alive: bool) -> tuple:
    """지금의 판정과 실패한 사유, codex 가 그 오류에 붙인 글. 기록을 읽지 못해도 앞서 쌓은 답이 있으면 성공이다."""
    try:
        turns = _read(run, record)
    except Stop as exc:
        if not (run.answers and os.path.isfile(run.raw)):
            raise
        say("기록을 다시 읽지 못해 앞서 쌓은 답까지만 쓴다 — " + exc.detail)
        return "done", "", ""
    _keep(run, turns)
    answers = _answered(turns)
    verdict, reason = judge(turns, run.started_at, alive, time.time())
    if verdict == "done" and turns[-1] is not answers[-1]:
        why = {"complete": "empty_answer", "aborted": "끊김", "running": "끝나지 않음"}
        say("마지막 답 뒤의 턴에는 답이 없다 — " + " · ".join(
            (t.error or why[t.state]) + (" · codex 가 낸 오류 %r" % t.message if t.message else "") for t in turns[turns.index(answers[-1]) + 1:]))
    return verdict, reason, turns[-1].message if turns else ""


def _clear_failure(run: Run, run_dir: Path) -> None:
    """이 실행의 앞선 `wait` 가 쓴 실패 표시를 걷는다. 그 뒤에 Claude 가 바꿔 쓴 파일은 그대로 둔다."""
    with _locked(run_dir):
        _still_ours(run)
        try:
            if _own_marker(run):
                os.unlink(run.out)
        except OSError as exc:
            say("앞서 쓴 실패 표시를 지우지 못했다 — %r: %s" % (run.out, exc.strerror))
    if run.failed:
        run.failed = ""
        _note(run)


def _keeps_list(run: Run) -> bool:
    """실패해도 목록을 그대로 둘까. 답을 쌓은 적이 있으면 Claude 가 그 답에서 옮긴 목록일 수 있다.
    원문 파일은 답이 있어야만 생기므로, 상태를 적지 못했어도 그것으로 안다."""
    try:
        return bool(run.answers or os.path.isfile(run.raw)) and os.path.lexists(run.out) and not _own_marker(run)
    except OSError:
        return True


def _still_ours(run: Run) -> None:
    """다음 라운드의 `start` 가 불렸거나 이미 닫은 실행이면 Stop — 그 답은 이번 라운드의 것이 아니다."""
    _take_marks(run)
    if run.replaced:
        raise Stop("replaced", "다음 라운드의 `start` 나 `close --now` 가 이미 불린 앞 실행이다: " + run.window)
    if run.closed:
        raise Stop("no_run", "기다리는 사이에 닫은 실행이다: " + run.window)


def _launched_with(run: Run, prompt: str) -> bool:
    """이 첫 글이 쓰인 뒤에 그것으로 띄운 실행인가. 라운드마다 첫 글을 새로 쓰므로, 쓰기만 하고 `start` 에 닿지 못했으면 거짓이다."""
    try:
        return run.prompt == os.path.abspath(prompt) and os.stat(prompt).st_mtime <= run.started_at
    except OSError:
        return False


def wait(args) -> int:
    run_dir, run = Path(os.path.realpath(args.run_dir)), None
    try:
        _check_run_dir(run_dir)
        opened = open_runs(run_dir)
        if not opened:
            raise Stop("no_run", "기다릴 실행이 없다: %r" % str(run_dir))
        last = opened[-1]
        record = find_record(last, _codex_home()) if last.record else None
        # 레포가 통째로 심은 폴더일 수 있다. 심지 못하는 자리의 것이 하나는 있어야 `start` 가 띄운 실행이다
        if not (record or _own_tmp(last)) or not _out_allowed(Path(last.out), run_dir) or os.path.islink(last.out):
            raise Stop("not_started", "`start` 가 띄운 실행이 아니다: %r" % str(_state_path(last)))
        _still_ours(last)
        if args.prompt and not _launched_with(last, args.prompt):
            raise Stop("not_started", "마지막 실행 %s 은 지금의 %r 로 띄운 것이 아니다" % (last.window, args.prompt))
        if not os.access(_state_path(last), os.W_OK):   # 앞 실행이라는 표시도 적지 못했을 수 있다
            raise Stop("state_unwritable", "앞 실행의 답인지 알 수 없다: %r" % str(_state_path(last)))
        run = last
        if not run.record:
            raise Stop(run.failed or "no_record", "`start` 가 확인을 마치지 못한 실행이다: " + run.window)
        hc, limit = shutil.which("hc"), time.monotonic() + WAIT_LIMIT
        while True:
            # 창을 먼저 보고 기록을 읽는다 — 답을 적자마자 끝난 창의 답을 놓치지 않는다
            state, why = _window(hc, run, WINDOW_TIMEOUT) if hc else ("", HC_MISSING)
            run = None   # 여기서 멈추면 목록에 손대지 않는다 — 그 사이 `start` 가 불렸으면 새 라운드의 것이다
            _still_ours(last)
            run = last
            verdict, reason, told = _look(run, record, state not in ("finished", "gone"))
            if verdict == "failed":
                raise Stop(reason, "창 %s · 기록 %r" % (run.window, run.record) + (" · codex 가 낸 오류 %r" % told if told else ""))
            if verdict == "done":
                run = None
                _clear_failure(last, run_dir)
                run = last
                say("끝난 답 %d개" % run.answers)
                print("codex-review: DONE " + run.raw)
                return 0
            if time.monotonic() + WAIT_POLL > limit:
                if not state:
                    say("창 %s 이 살아 있는지 알 수 없었다 — %s" % (run.window, why))
                break
            time.sleep(WAIT_POLL)
    except KeyboardInterrupt:   # 기다리기를 멈췄을 뿐 리뷰는 돌고 있다
        pass
    except Exception as exc:
        if run is None or _keeps_list(run):
            return _fail(exc, None)
        run.failed = _reason(exc)
        _note(run)
        try:
            with _locked(run_dir):   # 기록을 읽는 사이에 `start` 가 불렸으면 목록은 새 라운드의 것이다
                _still_ours(run)
                return _fail(exc, Path(run.out), run.run_id)
        except (Stop, OSError) as gone:
            return _fail(gone, None)
    print("codex-review: PENDING answer")
    return 4


def _is_link(given: str) -> bool:
    """실행 폴더 자리의 링크는 따라가지 않는다 — 레포가 심은 링크면 다른 폴더의 파일에 닿는다."""
    return os.path.islink(os.path.abspath(given))


def close(args) -> int:
    run_dir = Path(os.path.realpath(args.run_dir))
    try:
        if _is_link(args.run_dir):
            raise Stop("run_dir_is_link", repr(args.run_dir))
        if not _check_run_dir(run_dir):
            say("실행 폴더가 없다. 닫을 것이 없다고 본다: %r" % str(run_dir))
        if args.check:
            if _open_states(run_dir):
                raise Stop("still_open", "닫지 않은 실행이 있다: %r" % str(run_dir))
            print("codex-review: CLOSED")
            return 0
        if args.session == "":   # 셸 변수가 비었다. 모두 닫으라는 뜻으로 읽지 않는다
            raise Stop("bad_session", "--session 이 비어 있다")
        if args.now:   # 답을 받을 곳이 없다는 뜻이다
            _give_up(run_dir, args.session or "")
        if _close_all(run_dir, args.now, args.session or ""):
            print("codex-review: CLOSED")
            return 0
    except Exception as exc:
        return _fail(exc, None)
    print("codex-review: PENDING close")
    return 4


def start(args) -> int:
    out, run_dir = Path(os.path.abspath(args.out)), Path(os.path.realpath(args.run_dir))
    allowed = not _is_link(args.run_dir) and _out_allowed(out, run_dir)   # 아니면 그 파일은 끝까지 건드리지 않는다
    try:
        if _is_link(args.run_dir):
            raise Stop("run_dir_is_link", repr(args.run_dir))
        kept = False
        _check_run_dir(run_dir)
        _give_up(run_dir)   # 목록을 비우기 전에 — 그 사이에 앞 `wait` 가 쓴 실패가 새 라운드의 자리에 남지 않게 한다
        try:   # 목록은 라운드마다 같은 자리라, 남아 있으면 이번 것으로 읽힌다
            if allowed:
                out.unlink()
        except FileNotFoundError:
            pass
        except OSError:
            kept = True   # 앞 창을 닫은 뒤에 실패로 끝낸다
        run_dir.mkdir(parents=True, exist_ok=True)
        if not _close_leftovers(run_dir, args.session):
            print("codex-review: PENDING close")
            return 4
        if kept:
            raise Stop("out_not_cleared", repr(str(out)))
        if not allowed:
            raise Stop("bad_out", "--out 은 --run-dir 이나 그 바로 위 폴더의 파일이어야 한다: %r" % str(out))
        if args.skip is not None:
            write_failure(out, args.skip)
            print("codex-review: SKIPPED")
            return 3
        run = _launch(args, run_dir)
        print("codex-review: STARTED " + run.window)
        return 0
    except (Exception, KeyboardInterrupt) as exc:
        return _fail(exc, out if allowed else None)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(prog="codex_review.py", allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", required=True)
    begin = commands.add_parser("start", allow_abbrev=False)
    for name in ("--commit", "--prompt", "--run-dir", "--out", "--session"):
        begin.add_argument(name, required=True)
    begin.add_argument("--link", action="append", default=[])
    begin.add_argument("--skip")
    begin.add_argument("--session-dir", action="append", default=[])   # 세션이 일하는 폴더나 문서의 폴더. 거기와 그 본 checkout 의 비밀 파일도 막는다
    begin.set_defaults(call=start)
    waiting = commands.add_parser("wait", allow_abbrev=False)
    waiting.add_argument("--run-dir", required=True)
    waiting.add_argument("--prompt")   # 이 첫 글로 띄운 실행의 답만 받는다
    waiting.set_defaults(call=wait)
    closing = commands.add_parser("close", allow_abbrev=False)
    closing.add_argument("--run-dir", required=True)
    how = closing.add_mutually_exclusive_group()
    how.add_argument("--now", action="store_true")
    how.add_argument("--check", action="store_true")   # 닫지 않고, 모두 이미 닫혔는지만 본다
    closing.add_argument("--session")   # 이 세션이 띄운 실행만 닫는다. 없으면 모두 닫는다
    closing.set_defaults(call=close)
    args = parser.parse_args(argv)
    return args.call(args)


if __name__ == "__main__":
    signal.signal(signal.SIGTERM, signal.default_int_handler)   # 부른 쪽이 시간을 넘겨 끝내면 `start` 는 띄우던 것을 치우고, `wait` 와 `close` 는 PENDING 으로 끝난다
    sys.exit(main())
