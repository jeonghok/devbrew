#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""codex_review.py — codex 리뷰를 버릴 복사본 안의 herdr 창으로 돌린다.

설계: docs/superpowers/specs/2026-12-24-codex-dispatch-check-design.md (아래 「§」 는 그 절이다).
이 파일이 정본이고 플러그인의 scripts/ 는 링크다. 형제(`codex-killswitch.conf` · `model_tier.py`)는
링크를 풀지 않고 부른 자리에서 읽는다 — 플러그인마다 다른 값이다.
"""
from __future__ import annotations

import json
import os
import re
import secrets
import signal
import socket
import stat
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path

HERE = Path(os.path.abspath(__file__)).parent   # 링크를 풀지 않는다 — 부른 플러그인의 scripts/
COMMAND_TIMEOUT = 60   # 바깥 명령 하나에 주는 초
FAKE_SERVER = '{command="/usr/bin/false",enabled=false}'


class Stop(Exception):
    """codex 를 띄우지 않고 끝낸다. reason 은 판결 줄에 싣는 한 낱말, detail 은 사람이 볼 까닭이다."""

    def __init__(self, reason: str, detail: str = ""):
        super().__init__(reason + (": " + detail if detail else ""))
        self.reason = reason
        self.detail = detail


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
    succeeded: bool = False
    failed: str = ""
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
    """형제 conf 의 `key=변수이름` 을 읽는다. 없거나 식별자가 아니면 ValueError(detect_codex.sh 와 같은 규칙)."""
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
        return False


def tests_disabled() -> bool:
    """테스트 실행을 끄는 스위치. 켜져 있으면 쓰기 자리를 두지 않는다. 두 플러그인이 같은 이름을 쓴다(§4)."""
    return os.environ.get("DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST", "0") == "1"


def _run(argv: list, cwd: str, env: dict):
    """(종료 코드, 표준 출력, 표준 오류). 띄우지 못했거나 제한 시간을 넘기면 None 이고, 딸린 프로세스까지 끝낸다."""
    try:
        proc = subprocess.Popen(argv, cwd=cwd, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                                stderr=subprocess.PIPE, start_new_session=True)
    except (OSError, ValueError):
        return None
    ended = False
    try:
        out, err = proc.communicate(timeout=COMMAND_TIMEOUT)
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


def codex_profile(repo: Path, codex_home: Path) -> str:
    """사용자가 고른 codex 프로필의 이름. 고르지 않았거나 쓸 수 없으면 빈 글이고, 쓸 수 없는 까닭은 stderr 에 낸다."""
    def say(text):
        print("[codex-review] codex_profile " + text, file=sys.stderr)
    done = _run([sys.executable, str(HERE / "model_tier.py"), "codex-profile", "--root", str(repo)],
                str(repo), {**os.environ, "PYTHONDONTWRITEBYTECODE": "1"})
    if done is None:
        say("을 읽지 못해 -p 없이 돈다")
        return ""
    code, out, err = done
    name = out.decode("utf-8", "replace").strip()
    if code != 0 or not name:
        # rc 1 은 「고르지 않음」 이고 출처 줄만 낸다. 다른 줄이 있으면 레포 설정을 읽지 못한 것이다
        why = [re.sub(r"^\[[^]]*\] ", "", line) for line in err.decode("utf-8", "replace").splitlines() if line.strip()]
        why = [line for line in why if code != 1 or not line.startswith("값의 출처:")]
        if why or code != 1:
            say("을 읽지 못해 -p 없이 돈다 — " + (" · ".join(why) or "종료 코드 %d" % code))
        return ""
    if not re.fullmatch(r"[A-Za-z0-9_-]+", name):   # 정규식과 경로에 넣지 않는다(runner_common.sh 와 같다)
        return name
    try:
        old = (codex_home / "config.toml").read_text(encoding="utf-8", errors="replace")
    except OSError:
        old = ""
    if re.search(r'^[^\S\n]*\[profiles\.("?)%s\1\][^\S\n]*(#.*)?$' % name, old, re.M):
        # 옛 칸이 남아 있으면 codex 는 -p 를 거부하고 뜨지 않는다
        say("%s 이 config.toml 의 옛 칸에 있어 -p 없이 돈다 — 설정을 %s.config.toml 로 옮긴다" % (name, codex_home / name))
        return ""
    if not (codex_home / (name + ".config.toml")).exists():
        say("%s 이 codex 설정에 없어 codex 기본 설정으로 돈다 — %s.config.toml 을 만든다" % (name, codex_home / name))
    return name


def project_roots(project: Path) -> list:
    """비밀 파일을 찾을 폴더 — 세션이 도는 작업 폴더와 본 checkout."""
    found = []
    for ask, head in ((["rev-parse", "--show-toplevel"], ""), (["worktree", "list", "--porcelain"], "worktree ")):
        done = _run(["git", "-C", str(project)] + ask, str(project), dict(os.environ))
        first = os.fsdecode(done[1]).split("\n")[0] if done and done[0] == 0 else ""
        if not first.startswith(head) or not os.path.isdir(first[len(head):]):
            raise Stop("roots_unknown", str(project))
        found.append(Path(first[len(head):]))
    return list(dict.fromkeys(found))


def secret_paths(roots: list, copy: Path, home: Path, codex_home: Path) -> list:
    """codex 가 읽지 못할 경로(§4 「읽기」). 있는 것만 넣고, 링크면 가리키는 실제 경로도 넣는다."""
    inside = os.path.realpath(str(copy))
    found = {}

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
    for root in roots:
        for base, dirs, names in os.walk(str(root), onerror=shut):
            for name in dirs + names:
                if name.lower() == ".env" or name.lower().startswith(".env."):
                    add(os.path.join(base, name))
            dirs[:] = [d for d in dirs if d != ".git"
                       and not (d == Path(inside).name and os.path.realpath(os.path.join(base, d)) == inside)]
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
        done = _ask(codex, args + extra, ["mcp", "list", "--json"], env)
        if done is None:
            raise Stop("mcp_unreadable", "codex mcp list 가 돌지 않았다")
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

    names = enabled([])
    if names is None:
        raise Stop("mcp_unreadable", "codex mcp list 가 실패했다")
    if not names:
        return []
    extra = off(dict.fromkeys(names, False))
    left = enabled(extra)
    if left is None:   # 플러그인이 가져온 서버는 enabled 만 주면 설정 오류가 난다. 어느 것인지 하나씩 본다
        extra = off({name: enabled(off({name: False})) is None for name in names})
        left = enabled(extra)
    if left is None:
        raise Stop("mcp_unreadable", "MCP 서버를 끈 설정을 codex 가 받지 않았다")
    if left:
        raise Stop("mcp_still_enabled", " · ".join(left))
    return extra


# 시험 하나가 낱말 셋(이름 · 하는 일 · 경로나 포트)이다. 경로는 인자로만 받아 셸 코드로 읽히지 않고, 읽은 내용은 버린다.
# `-p` 는 환경 변수의 BASH_ENV 와 함수를 듣지 않게 한다.
PROBE = ["/bin/bash", "-p", "-c", r'''
while [ $# -gt 0 ]; do
  r=blocked
  case "$2" in
    create)  ( : > "$3" ) 2>/dev/null && { r=ok; /bin/rm -f -- "$3"; } ;;
    append)  ( echo x >> "$3" ) 2>/dev/null && r=ok ;;
    read)    /bin/cat -- "$3" >/dev/null 2>&1 && r=ok ;;
    list)    /bin/ls -- "$3" >/dev/null 2>&1 && r=ok ;;
    access)  [ -r "$3" ] && r=ok ;;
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


def preflight(codex: str, run: Run, args: list, denied: list, env: dict) -> None:
    """띄울 때와 같은 권한으로 짧은 명령을 돌려 제한이 실제로 걸리는지 본다(§5). 다르거나 알 수 없으면 Stop."""
    def differ(detail):
        return Stop("limits_not_enforced", detail)

    def results(done, names, who):
        """{이름: 됐나}. 시험 하나에 줄 하나가 정확히 있어야 한다."""
        if done is None or done[0] != 0:
            raise differ(who + " 시험이 돌지 않았다")
        lines = done[1].decode("utf-8", "replace").splitlines()
        if sorted(lines) != sorted(n + ("=ok" if n + "=ok" in lines else "=blocked") for n in names):
            raise differ(who + " 시험의 출력을 읽지 못했다")
        return {n: n + "=ok" in lines for n in names}

    made = []
    try:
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
            # own_read 는 안팎에서 다 되어야 한다 — 아무것도 되지 않는 샌드박스를 「모두 막혔다」 로 읽지 않는다
            probes = [("own_read", "read", outside[0]), ("always_denied", "read", denied_file)]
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
        if held[name] != (name == "own_read" or name in ("write_copy", "write_tmp") and not run.read_only):
            raise differ("%s %s: %s" % (how, target, "막히지 않았다" if held[name] else "막혔다"))
