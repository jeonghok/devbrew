#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""gh_repo.py — spec-distill 의 스크립트와 문서 bash 펜스가 gh 를 부르는 한 곳. 레포의 머지 명령
`tools/release/merge_pr.py` 도 이 모듈을 가져다 쓴다.

모든 호출은 `-R <host>/<owner>/<repo>`(origin URL 에서 호스트까지 도출)를 붙인다 — `-R` 을 받지 않는
`repo view` 만 같은 값을 인자로 준다. `gh_graphql`(`gh api graphql`)은 `-R` 대신 `--hostname <host>` 와 owner · name
변수로 같은 레포를 가리킨다. 멈춤은 `GhStop` 하나로 내고, 그 메시지가 사람에게 보일 한 줄이다:
  - gh 없음 → 설치 주소
  - origin 이 없거나 URL 을 못 읽음(https 주소의 첫 `/` 앞에 `#` · `?` 가 있는 것, SSH 꼴의 앞부분이 허용하는 꼴이 아닌 것 포함) → `git remote get-url origin` 확인
  - SSH 꼴 origin 의 호스트를 `ssh -G` 로 풀지 못함(ssh 없음 포함) → 확인할 명령
  - 인증 실패 → `gh auth login --hostname <host>`
  - 레포를 못 찾음(could not resolve to a repository) · GitHub 이 아닌 GraphQL(no such type pullrequest)
    → origin 이 GitHub 인 레포만 지원 · 비공개면 접근 권한
  - 그 밖 → rc 와 stderr 첫 줄

PR 번호 하나 묻기(`pr_view`)와 사람이 준 PR 참조(URL · `#N` · `N`) 읽기(`parse_pr_ref`)도 여기 있다.

CLI (모두 `--root <레포 경로>` 를 받는다 — 없으면 지금 폴더. 멈춤은 rc 3 + 사유(stderr)):
  - `slug` — stdout `<host>/<owner>/<repo>`
  - `pr-number <PR 주소>` — 주소의 레포가 origin 일 때만 stdout 번호
  - `pr-open --head <브랜치> --base <브랜치>` — 그 레포 안 브랜치의 열린 PR 주소(없으면 빈 줄)
  - `pr-create --head <브랜치> --base <브랜치> --title <제목> --body-file <파일>` — stdout 새 PR 주소
  - `pr-identity <번호>` — stdout `<state> <base> <head> <true|false(다른 레포의 브랜치인가)> <head 커밋>`
  - `merge-ways` — stdout 레포가 허용하는 머지 방식(`--merge` · `--squash` · `--rebase` 가운데, 공백으로)
  - `pr-checks <번호> [--watch] [--interval <초>]` ·
    `pr-merge <번호> --merge|--squash|--rebase --match-head-commit <커밋>` — gh 로 갈아탄다: 출력과 종료 코드가
    gh 의 것 그대로다. 머지는 PR 의 head 가 그 커밋일 때만 된다(GitHub 이 대조한다)
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys

STOP_SLUG = "origin URL 에서 호스트 · owner · repo 를 뽑지 못했다 — git remote get-url origin 을 확인한다"
STOP_NO_GH = "gh 가 없다 — devbrew 는 gh 를 필수로 쓴다. https://cli.github.com 에서 설치한다"
ENV_NAMES = ("GH_REPO", "GH_HOST")
AUTH_MARKS = ("auth login", "not logged", "authentication", "bad credentials", "http 401")
UNKNOWN_MARKS = ("could not resolve to a repository", "no such type pullrequest")
_PR_NUM_RE = re.compile(r"#?([0-9]+)")
_COMMIT_RE = re.compile(r"[0-9a-f]{40}(?:[0-9a-f]{24})?")
_PR_URL_RE = re.compile(r"https?://([^/\s]+)/([^/\s]+)/([^/\s]+)/pull/([0-9]+)/?")
PR_FIELDS = ("number", "state", "headRefName", "headRefOid", "isCrossRepository", "baseRefName", "mergeCommit")
MERGE_WAYS = (("mergeCommitAllowed", "--merge"), ("squashMergeAllowed", "--squash"),
              ("rebaseMergeAllowed", "--rebase"))


class GhStop(RuntimeError):
    """사람에게 보일 한 줄을 메시지로 갖는 멈춤."""


def _split_git(path: str):
    path = path.strip("/")
    if path.endswith(".git"):
        path = path[:-4]
    parts = path.split("/")
    if len(parts) != 2 or not all(parts):
        return None
    return parts[0], parts[1]


def _ssh_front(front: str) -> bool:
    """SSH 꼴 주소의 경로 앞부분 전체가 `[사용자@]호스트[:숫자]` 인가. 사용자와 호스트는 영숫자 · `.` · `_` · `-` 뿐이고 `-` 로
    시작하지 않는다. 그 밖의 글자는 git 이 다르게 가른다 — `ssh://evil.org%2f@github.com/o/r` 과 `[evil.org]@github.com:o/r` 은
    evil.org 에 닿는다."""
    user, at, hostport = front.rpartition("@")
    host, _colon, port = hostport.partition(":")
    names = [user, host] if at else [host]
    return all(_USER_RE.fullmatch(n) and not n.startswith("-") for n in names) and bool(_PORT_RE.fullmatch(port))


def _parse_origin(url: str):
    """(host 소문자, owner, repo, SSH 꼴인가, 사용자 이름 | "") 또는 None. https · ssh:// · scp 꼴(`[user@]host:owner/repo`)만
    읽는다. https 주소의 첫 `/` 앞에 `#` 이나 `?` 가 있으면 읽지 않는다 — `https://evil.org#@github.com/o/r` 이 실제로 닿는
    호스트는 evil.org 다. SSH 꼴은 경로 앞부분이 `_ssh_front` 의 꼴일 때만 읽는다. ssh 를 부르지 않는다."""
    u = (url or "").strip()
    if "://" in u:
        scheme, rest = u.split("://", 1)
        if scheme.lower() not in ("https", "http", "ssh"):
            return None
        hostport, sep, path = rest.partition("/")
        is_ssh = scheme.lower() == "ssh"
        if not sep or "#" in hostport or "?" in hostport:
            return None
    else:
        hostport, sep, path = u.partition(":")
        if not sep or "/" in hostport or "\\" in hostport:
            return None
        is_ssh = True
    if is_ssh and not _ssh_front(hostport):
        return None
    user, _at, hostport = hostport.rpartition("@")
    host = hostport.partition(":")[0].lower()
    names = _split_git(path)
    if not host or names is None:
        return None
    return host, names[0], names[1], is_ssh, user


def parse_origin_url(url: str):
    """(host, owner, repo) 또는 None. https · ssh:// · scp 꼴(`[user@]host:owner/repo`)만 읽는다 — SSH 별칭은 풀지 않는다
    (그것은 `gh_slug` 의 몫)."""
    got = _parse_origin(url)
    return None if got is None else got[:3]


_HOST_RE = re.compile(r"[a-z0-9._-]+")
_USER_RE = re.compile(r"[A-Za-z0-9._-]+")
_PORT_RE = re.compile(r"[0-9]*")
_RESOLVED_RE = re.compile(r"[a-z0-9.-]+")
_told = set()


def _gh_hosts_file() -> str:
    base = os.environ.get("GH_CONFIG_DIR") or os.path.join(
        os.environ.get("XDG_CONFIG_HOME") or os.path.join(os.path.expanduser("~"), ".config"), "gh")
    return os.path.join(base, "hosts.yml")


def gh_knows_host(host: str) -> bool:
    """gh 설정 hosts.yml 의 최상위 키에 host 가 있는가. gh 를 부르지 않고 파일만 읽는다. 못 읽으면 모른다."""
    try:
        with open(_gh_hosts_file(), encoding="utf-8", errors="replace") as fh:
            lines = fh.read().splitlines()
    except OSError:
        return False
    for k in lines:
        if not k or k[0] in " \t#-":
            continue
        k = k.split(":", 1)[0].strip("\"'")
        if k.lower() == host:
            return True
    return False


def _host_ok(host: str) -> bool:
    """호스트 글자만 있고 '-' 로 시작하지 않는가 — ssh 인자로 넘어가도 옵션이 되지 못하고, `evil.org?.github.com` 처럼 실제로
    닿는 호스트가 앞에서 끝나는 값도 걸린다."""
    return bool(_HOST_RE.fullmatch(host)) and not host.startswith("-")


def _gh_host(host: str) -> str:
    """`*.github.com` 이면 github.com — gh 도 `-R` 의 호스트를 그렇게 읽는다. 그 밖의 호스트와 호스트 글자가 아닌 것이 든 값은
    그대로 낸다."""
    return "github.com" if _host_ok(host) and host.endswith(".github.com") else host


def resolve_ssh_host(host: str, user: str) -> str:
    """SSH 꼴 origin 의 호스트를 gh 가 쓸 호스트로. ~/.ssh/config 의 별칭이면 `ssh -G` 의 hostname 으로 푼다 — gh 는 -R 에 ssh
    설정을 쓰지 않는다. github.com · *.github.com 과 gh 가 이미 아는 호스트는 풀지 않는다(ssh 설정이 HostName 을 프록시 · IP 로
    돌려도 gh 의 호스트는 그것이다). 풀지 못하면 GhStop. quality-gates 의 gh-repo.sh 도 같은 일을 따로 구현한다 — 한쪽의
    호스트 규칙을 고치면 다른 쪽도 본다. `ssh -G` 의 5초 상한은 여기에만 있다."""
    if not _host_ok(host):
        raise GhStop(STOP_SLUG)
    host = _gh_host(host)
    if host == "github.com" or gh_knows_host(host):
        return host
    # 사용자 이름도 '-' 로 시작하지 않게 — ssh 인자로 넘어가도 옵션이 되지 못한다.
    if user and (not _USER_RE.fullmatch(user) or user.startswith("-")):
        raise GhStop(STOP_SLUG)
    if not shutil.which("ssh"):
        raise GhStop("origin 이 SSH 꼴(%s)인데 ssh 가 없어 실제 호스트로 풀지 못했다 — origin 을 https 꼴로 바꾸거나 "
                     "ssh 를 설치한다" % host)
    failed = GhStop("origin 의 SSH 호스트 %s 를 실제 호스트로 풀지 못했다 — ssh -G -- %s 의 hostname 을 확인한다"
                    % (host, host))
    try:
        p = subprocess.run(["ssh", "-G", *(["-l", user] if user else []), "--", host], stdin=subprocess.DEVNULL,
                           stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, encoding="utf-8", errors="replace",
                           timeout=5)
    except (OSError, subprocess.TimeoutExpired):
        raise failed
    resolved = ""
    if p.returncode == 0:
        for line in p.stdout.splitlines():
            parts = line.split()
            if len(parts) >= 2 and parts[0] == "hostname":
                resolved = parts[1].lower()
                break
    if not _RESOLVED_RE.fullmatch(resolved) or resolved.startswith("-"):
        raise failed
    resolved = _gh_host(resolved)
    if resolved != host and (host, resolved) not in _told:
        _told.add((host, resolved))
        print("[spec-distill] origin 의 SSH 호스트 %s 를 ssh 설정(ssh -G)으로 %s 로 풀었다" % (host, resolved),
              file=sys.stderr)
    return resolved


def _origin_url(cwd: str) -> str:
    """`git remote get-url origin` 의 출력(insteadOf 를 푼 URL). 못 읽으면 GhStop. roadmap_status 의 정적 락이 이 몸의
    subprocess 를 `git remote get-url origin` 하나로 잰다."""
    try:
        p = subprocess.run(["git", "-C", str(cwd), "remote", "get-url", "origin"],
                           capture_output=True, encoding="utf-8", errors="replace", timeout=5)
    except (OSError, subprocess.TimeoutExpired):
        raise GhStop(STOP_SLUG)
    if p.returncode != 0:
        raise GhStop(STOP_SLUG)
    return p.stdout


def origin_slug(cwd: str):
    """(host, owner, repo) — origin URL 의 글자 그대로다. SSH 별칭을 풀지 않는다(ssh 를 부르지 않는다): owner · repo 만 쓰는
    읽기 전용 쪽(roadmap_status 의 origin 소유자)이 부른다. gh 에 넘길 값은 `gh_slug`. origin 이 없거나 URL 을 못 읽으면
    GhStop."""
    got = parse_origin_url(_origin_url(cwd))
    if got is None:
        raise GhStop(STOP_SLUG)
    return got


def gh_slug(cwd: str):
    """(host, owner, repo) — gh 의 `-R` 에 넘길 값. SSH 꼴 origin 의 호스트는 `resolve_ssh_host` 로 푼다(별칭 → 실제 호스트).
    https 꼴도 `*.github.com` 은 github.com 이다. origin 이 없거나 URL 을 못 읽거나 호스트를 풀지 못하면 GhStop."""
    got = _parse_origin(_origin_url(cwd))
    if got is None:
        raise GhStop(STOP_SLUG)
    host, owner, repo, is_ssh, user = got
    if is_ssh:
        return resolve_ssh_host(host, user), owner, repo
    if not _host_ok(host):
        raise GhStop(STOP_SLUG)
    return _gh_host(host), owner, repo


def gh_exe() -> str:
    exe = shutil.which("gh")
    if not exe:
        raise GhStop(STOP_NO_GH)
    return exe


def env_notices(env=None) -> list:
    env = os.environ if env is None else env
    return ["%s 이 설정돼 있다(%s) — devbrew 는 -R 로 origin 을 명시해 쓴다" % (name, env[name])
            for name in ENV_NAMES if env.get(name)]


def stop_for(rc: int, stderr: str, host: str, slug: str) -> str:
    """gh 가 rc≠0 으로 끝났을 때 사람에게 보일 한 줄."""
    low = (stderr or "").lower()
    if any(m in low for m in AUTH_MARKS):
        return "gh 인증이 안 됐다 — gh auth login --hostname %s 를 돈다" % host
    if any(m in low for m in UNKNOWN_MARKS):
        return ("gh 가 origin(%s)을 다루지 못한다 — devbrew 는 origin 이 GitHub 인 레포만 지원한다"
                "(비공개 레포면 접근 권한도 확인한다)" % slug)
    first = next((ln.strip() for ln in (stderr or "").splitlines() if ln.strip()), "")
    return "gh 실패(rc %d): %s" % (rc, first)


def gh_env() -> dict:
    return dict(os.environ, GH_PROMPT_DISABLED="1", NO_COLOR="1", GH_NO_UPDATE_NOTIFIER="1")


def gh_out(cwd: str, args: list, timeout: float = 15.0, repo_arg: bool = False):
    """(`gh <args> -R <host>/<owner>/<repo>` 의 stdout, slug). `repo_arg` 면 `-R` 대신 slug 를 끝 인자로 준다.
    실패는 GhStop."""
    exe = gh_exe()
    host, owner, repo = gh_slug(cwd)
    slug = "%s/%s/%s" % (host, owner, repo)
    tail = [slug] if repo_arg else ["-R", slug]
    try:
        p = subprocess.run([exe, *args, *tail], cwd=str(cwd), capture_output=True, encoding="utf-8",
                           errors="replace", env=gh_env(), timeout=timeout)
    except subprocess.TimeoutExpired:
        raise GhStop("gh 가 %g초 안에 끝나지 않았다(%s) — 네트워크를 확인하고 다시 돈다" % (timeout, slug))
    except OSError as exc:
        raise GhStop("gh 를 실행하지 못했다(%s) — gh 설치를 확인한다" % exc)
    if p.returncode != 0:
        raise GhStop(stop_for(p.returncode, p.stderr, host, slug))
    return p.stdout, slug


def gh_json(cwd: str, args: list, timeout: float = 15.0, repo_arg: bool = False):
    """`gh <args> -R <host>/<owner>/<repo>` 의 JSON 출력. 실패는 GhStop."""
    out, slug = gh_out(cwd, args, timeout, repo_arg)
    try:
        return json.loads(out)
    except ValueError:
        first = next((ln.strip() for ln in out.splitlines() if ln.strip()), "")
        raise GhStop("gh 출력이 JSON 이 아니다(%s): %s" % (slug, first[:160]))


def _only_missing(stdout: str, missing_ok) -> dict:
    """gh 가 rc≠0 으로 끝났을 때, 오류가 모두 `missing_ok` 자리의 NOT_FOUND 뿐이면 응답의 `data`, 아니면 None.
    GitHub 은 못 찾은 자리를 null 로 두고 `errors` 에 `{"type": "NOT_FOUND", "path": ["repository", "n0"], …}` 를 싣는다."""
    try:
        got = json.loads(stdout)
    except ValueError:
        return None
    data = got.get("data") if isinstance(got, dict) else None
    errors = got.get("errors") if isinstance(got, dict) else None
    if not isinstance(data, dict) or not isinstance(errors, list) or not errors:
        return None
    for err in errors:
        if not (isinstance(err, dict) and err.get("type") == "NOT_FOUND" and isinstance(err.get("path"), list)
                and tuple(err["path"]) in missing_ok):
            return None
    return data


def gh_graphql(cwd: str, query: str, variables: dict, timeout: float = 20.0, missing_ok=()) -> dict:
    """`gh api graphql --hostname <host> -f query=… -f owner=<owner> -f name=<repo>` 의 응답 `data`. 변수는 문자열이면
    `-f k=v`, 정수면 `-F k=v` 로 붙인다 — 값이 질의 글에 들어가지 않는다. `api` 는 `-R` 을 받지 않아 붙이지 않는다.
    실패(종료 코드 · 시간 초과 · JSON 아님 · `data` 없음)는 GhStop. 예외 하나: `missing_ok`(응답 경로 튜플의 모음, 예
    `("repository", "n0")`)를 주면, 오류가 모두 그 자리들의 NOT_FOUND 뿐일 때는 종료 코드가 0 이 아니어도 `data` 를
    돌려준다 — 못 찾은 자리는 `data` 안에서 null 이다. 다른 오류가 하나라도 섞이면 GhStop."""
    exe = gh_exe()
    host, owner, repo = gh_slug(cwd)
    slug = "%s/%s/%s" % (host, owner, repo)
    argv = [exe, "api", "graphql", "--hostname", host, "-f", "query=" + query, "-f", "owner=" + owner,
            "-f", "name=" + repo]
    for key, value in variables.items():
        if isinstance(value, bool) or not isinstance(value, (str, int)):
            raise TypeError("GraphQL 변수 %s 는 문자열이나 정수여야 한다: %r" % (key, value))
        argv += ["-f" if isinstance(value, str) else "-F", "%s=%s" % (key, value)]
    try:
        p = subprocess.run(argv, cwd=str(cwd), capture_output=True, encoding="utf-8", errors="replace",
                           env=gh_env(), timeout=timeout)
    except subprocess.TimeoutExpired:
        raise GhStop("gh 가 %g초 안에 끝나지 않았다(%s) — 네트워크를 확인하고 다시 돈다" % (timeout, slug))
    except OSError as exc:
        raise GhStop("gh 를 실행하지 못했다(%s) — gh 설치를 확인한다" % exc)
    if p.returncode != 0:
        partial = _only_missing(p.stdout, frozenset(tuple(x) for x in missing_ok)) if missing_ok else None
        if partial is not None:
            return partial
        raise GhStop(stop_for(p.returncode, p.stderr, host, slug))
    try:
        got = json.loads(p.stdout)
    except ValueError:
        first = next((ln.strip() for ln in p.stdout.splitlines() if ln.strip()), "")
        raise GhStop("gh 출력이 JSON 이 아니다(%s): %s" % (slug, first[:160]))
    data = got.get("data") if isinstance(got, dict) else None
    if not isinstance(data, dict):
        errors = got.get("errors") if isinstance(got, dict) else None
        first = errors[0] if isinstance(errors, list) and errors else {}
        first = first.get("message", "") if isinstance(first, dict) else ""
        raise GhStop("gh GraphQL 응답에 data 가 없다(%s): %s" % (slug, str(first)[:160]))
    return data


def gh_exec(cwd: str, args: list):
    """`gh <args> -R <host>/<owner>/<repo>` 로 갈아탄다(exec) — 출력과 종료 코드가 gh 의 것 그대로이고 돌아오지 않는다.
    갈아타지 못하면 GhStop."""
    exe = gh_exe()
    slug = "/".join(gh_slug(cwd))
    sys.stdout.flush()
    sys.stderr.flush()
    try:
        os.chdir(str(cwd))
        os.execve(exe, [exe, *args, "-R", slug], gh_env())
    except OSError as exc:
        raise GhStop("gh 를 실행하지 못했다(%s) — gh 설치를 확인한다" % exc)


def pr_list(cwd: str, branch: str, limit: int = 100):
    """(PR 목록, 한도에 닿았는가). 모양이 다르면 GhStop."""
    items = gh_json(cwd, ["pr", "list", "--state", "all", "--head", branch, "--json", ",".join(PR_FIELDS),
                          "--limit", str(limit)])
    if not isinstance(items, list) or not all(isinstance(it, dict) and all(k in it for k in PR_FIELDS)
                                              for it in items):
        raise GhStop("gh pr list 출력 모양이 다르다(브랜치 %s) — gh 판을 확인한다" % branch)
    return items, len(items) >= limit


def pr_view(cwd: str, number: int) -> dict:
    """번호 하나의 PR. 모양이 다르면 GhStop."""
    got = gh_json(cwd, ["pr", "view", str(number), "--json", ",".join(PR_FIELDS)])
    if not isinstance(got, dict) or not all(k in got for k in PR_FIELDS):
        raise GhStop("gh pr view 출력 모양이 다르다(PR #%d) — gh 판을 확인한다" % number)
    return got


def parse_pr_ref(text: str):
    """`(번호, (host 소문자, owner, repo) | None)` 또는 None. `N` · `#N` · PR URL 만 읽는다. 호스트는 `gh_slug` 처럼
    `*.github.com` 이면 github.com 이다 — 둘을 견준다."""
    t = (text or "").strip()
    m = _PR_NUM_RE.fullmatch(t)
    if m:
        ref, number = None, int(m.group(1))
    else:
        m = _PR_URL_RE.fullmatch(t)
        if not m:
            return None
        ref, number = (_gh_host(m.group(1).lower()), m.group(2), m.group(3)), int(m.group(4))
    return (number, ref) if number >= 1 else None


def same_repo(a, b) -> bool:
    """(host, owner, repo) 둘이 같은 레포인가 — 호스트 · owner · repo 는 대소문자를 가리지 않는다."""
    return (a[0].lower(), a[1].casefold(), a[2].casefold()) == (b[0].lower(), b[1].casefold(), b[2].casefold())


def origin_pr_number(cwd: str, text: str) -> int:
    """PR 주소의 번호 — 주소의 레포가 origin 일 때만. 주소가 아니거나 다른 레포면 GhStop."""
    ref = parse_pr_ref(text)
    if ref is None or ref[1] is None:
        raise GhStop("PR 주소를 읽지 못했다: %r — https://<호스트>/<owner>/<repo>/pull/<번호> 꼴을 준다" % text)
    origin = gh_slug(cwd)
    if not same_repo(ref[1], origin):
        raise GhStop("PR 주소의 레포(%s)가 origin(%s)이 아니다" % ("/".join(ref[1]), "/".join(origin)))
    return ref[0]


def pr_open_url(cwd: str, head: str, base: str) -> str:
    """head → base 로 가는, 이 레포 안 브랜치의 열린 PR 주소. 없으면 빈 문자열. 모양이 다르면 GhStop."""
    items = gh_json(cwd, ["pr", "list", "--state", "open", "--head", head, "--base", base,
                          "--json", "url,isCrossRepository", "--limit", "20"])
    if not isinstance(items, list) or not all(
            isinstance(it, dict) and isinstance(it.get("url"), str) and isinstance(it.get("isCrossRepository"), bool)
            for it in items):
        raise GhStop("gh pr list 출력 모양이 다르다(브랜치 %s) — gh 판을 확인한다" % head)
    return next((it["url"] for it in items if not it["isCrossRepository"] and it["url"]), "")


def pr_create(cwd: str, head: str, base: str, title: str, body_file: str) -> str:
    """새 PR 의 주소. gh 가 주소를 내지 않으면 GhStop."""
    out, slug = gh_out(cwd, ["pr", "create", "--base", base, "--head", head, "--title", title,
                             "--body-file", body_file], timeout=60.0)
    last = next((ln.strip() for ln in reversed(out.splitlines()) if ln.strip()), "")
    ref = parse_pr_ref(last)
    if ref is None or ref[1] is None:
        raise GhStop("gh pr create 가 PR 주소를 내지 않았다(%s): %s" % (slug, last[:160]))
    return last


def pr_identity(cwd: str, number: int) -> str:
    """`<state> <base> <head> <true|false> <head 커밋>` 한 줄 — 넷째 칸은 다른 레포의 브랜치에서 온 PR 인가."""
    it = pr_view(cwd, number)
    cells = [it["state"], it["baseRefName"], it["headRefName"], it["headRefOid"]]
    if not all(isinstance(c, str) and c and not any(ch.isspace() for ch in c) for c in cells) \
            or not isinstance(it["isCrossRepository"], bool):
        raise GhStop("gh pr view 출력 모양이 다르다(PR #%d) — gh 판을 확인한다" % number)
    return " ".join(cells[:3] + ["true" if it["isCrossRepository"] else "false", cells[3]])


def merge_ways(cwd: str) -> list:
    """레포가 허용하는 머지 방식의 gh 플래그 — merge commit · squash · rebase 순서. 모양이 다르면 GhStop."""
    got = gh_json(cwd, ["repo", "view", "--json", ",".join(key for key, _flag in MERGE_WAYS)], repo_arg=True)
    if not isinstance(got, dict) or not all(isinstance(got.get(key), bool) for key, _flag in MERGE_WAYS):
        raise GhStop("gh repo view 출력 모양이 다르다 — gh 판을 확인한다")
    return [flag for key, flag in MERGE_WAYS if got[key]]


def _pr_number(text: str) -> int:
    if not text.isdigit() or int(text) < 1:
        raise argparse.ArgumentTypeError("PR 번호는 1 이상의 숫자다: %r" % text)
    return int(text)


def _head_commit(text: str) -> str:
    if _COMMIT_RE.fullmatch(text) is None:
        raise argparse.ArgumentTypeError("커밋은 16진 소문자 40자(또는 64자)의 전체 SHA 다: %r" % text)
    return text


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="gh_repo.py")
    sub = ap.add_subparsers(dest="cmd", required=True)

    def cmd(name, text):
        p = sub.add_parser(name, help=text)
        p.add_argument("--root", default=None, help="레포 경로(없으면 지금 폴더)")
        return p

    cmd("slug", "origin 의 <host>/<owner>/<repo>")
    cmd("pr-number", "PR 주소의 번호 — 주소의 레포가 origin 일 때만").add_argument("url")
    p = cmd("pr-open", "head → base 로 가는 이 레포 안 브랜치의 열린 PR 주소(없으면 빈 줄)")
    p.add_argument("--head", required=True)
    p.add_argument("--base", required=True)
    p = cmd("pr-create", "새 PR 을 열고 그 주소를 낸다")
    p.add_argument("--head", required=True)
    p.add_argument("--base", required=True)
    p.add_argument("--title", required=True)
    p.add_argument("--body-file", required=True)
    cmd("pr-identity", "<state> <base> <head> <true|false> <head 커밋>").add_argument("number", type=_pr_number)
    p = cmd("pr-checks", "gh pr checks 그대로(출력 · 종료 코드)")
    p.add_argument("number", type=_pr_number)
    p.add_argument("--watch", action="store_true")
    p.add_argument("--interval", type=_pr_number, default=None)
    cmd("merge-ways", "레포가 허용하는 머지 방식")
    p = cmd("pr-merge", "gh pr merge 그대로(출력 · 종료 코드)")
    p.add_argument("number", type=_pr_number)
    how = p.add_mutually_exclusive_group(required=True)
    for _key, flag in MERGE_WAYS:
        how.add_argument(flag, dest="how", action="store_const", const=flag)
    p.add_argument("--match-head-commit", required=True, type=_head_commit,
                   help="PR 의 head 가 이 커밋일 때만 머지한다")
    a = ap.parse_args(argv)
    root = a.root or os.getcwd()
    for line in env_notices():
        print("[spec-distill] " + line, file=sys.stderr)
    try:
        if a.cmd == "slug":
            print("/".join(gh_slug(root)))
        elif a.cmd == "pr-number":
            print(origin_pr_number(root, a.url))
        elif a.cmd == "pr-open":
            print(pr_open_url(root, a.head, a.base))
        elif a.cmd == "pr-create":
            print(pr_create(root, a.head, a.base, a.title, a.body_file))
        elif a.cmd == "pr-identity":
            print(pr_identity(root, a.number))
        elif a.cmd == "merge-ways":
            print(" ".join(merge_ways(root)))
        elif a.cmd == "pr-checks":
            extra = (["--watch"] if a.watch else []) + (["--interval", str(a.interval)] if a.interval else [])
            gh_exec(root, ["pr", "checks", str(a.number)] + extra)
        else:
            gh_exec(root, ["pr", "merge", str(a.number), a.how, "--match-head-commit", a.match_head_commit])
    except GhStop as exc:
        print("[spec-distill] " + str(exc), file=sys.stderr)
        return 3
    return 0


if __name__ == "__main__":
    sys.exit(main())
