#!/usr/bin/env bash
# gh-repo.sh — qg 가 gh 를 부르기 전에 gh 를 찾고 `-R` 에 넣을 origin 을 정하는 한 곳.
#
# stdout `<host>/<owner>/<repo>` 한 줄 · exit 0. origin URL(`git remote get-url origin`)을 읽는다:
#   https://[user@]host[:port]/owner/repo[.git][/] · ssh://[user@]host[:port]/owner/repo[.git] · [user@]host:owner/repo[.git]
# https 주소의 첫 `/` 앞에 `#` · `?` 가 있으면 읽지 않는다 — 거기서 호스트가 끝난다. SSH 꼴은 경로 앞부분이 아래 ssh_front 의 꼴일 때만
# 읽는다.
# 호스트는 포트를 떼고 소문자로. *.github.com 은 어느 꼴이든 github.com 으로. upstream 같은 다른 원격은 보지 않는다.
#
# 멈춤(stdout 비움, 사유는 stderr 마지막 줄):
#   exit 4 — gh 가 없다(origin 보다 먼저 본다)
#   exit 3 — origin 이 없거나 URL 에서 호스트 · owner · repo 를 뽑지 못했다 · SSH 꼴 호스트를 `ssh -G` 로 풀지 못했다
# SSH 꼴(ssh:// · scp 꼴)의 호스트는 ~/.ssh/config 별칭일 수 있어 `ssh -G` 의 hostname 으로 바꾼다.
# github.com 과 gh 가 이미 아는 호스트(gh hosts.yml)는 바꾸지 않는다. 바꾸면 stderr 에 알림 한 줄.
# spec-distill 의 scripts/gh_repo.py(gh_slug)도 같은 일을 따로 구현한다 — 한쪽의 호스트 규칙을 고치면 다른 쪽도 본다.
# GH_REPO · GH_HOST 가 설정돼 있으면 stderr 에 알림 한 줄씩(그래도 결과는 origin 이다).
#
# 사용 (리포 안에서): gh-repo.sh
set -u

notice() {  # notice <이름> <값>
  [ -z "$2" ] || printf '%s\n' "${1} 이 설정돼 있다(${2}) — devbrew 는 -R 로 origin 을 명시해 쓴다" >&2
}
notice GH_REPO "${GH_REPO:-}"
notice GH_HOST "${GH_HOST:-}"

if ! command -v gh >/dev/null 2>&1; then
  echo "gh 가 없다 — https://cli.github.com 에서 설치한다" >&2
  exit 4
fi

stop_slug() {
  echo "origin URL 에서 호스트 · owner · repo 를 뽑지 못했다 — git remote get-url origin 을 확인한다" >&2
  exit 3
}

url="$(git remote get-url origin 2>/dev/null)" || stop_slug
# 앞뒤 공백을 뗀다.
url="${url#"${url%%[![:space:]]*}"}"
url="${url%"${url##*[![:space:]]}"}"

# ssh_front <경로 앞부분> — SSH 꼴 주소의 앞부분 전체가 `[사용자@]호스트[:숫자]` 인지 본다. 아니면 멈춘다. 사용자와 호스트는 영숫자 ·
# '.' · '_' · '-' 뿐이고 '-' 로 시작하지 않는다. 그 밖의 글자는 git 이 다르게 가른다 — `ssh://evil.org%2f@github.com/o/r` 과
# `[evil.org]@github.com:o/r` 은 evil.org 에 닿는다.
ssh_front() {
  local LC_ALL=C hp="${1##*@}"   # C — 글자 범위가 ASCII 만 뜻하게
  case "$1" in *@*) case "${1%@*}" in ''|-*|*[!A-Za-z0-9._-]*) stop_slug ;; esac ;; esac
  case "${hp%%:*}" in ''|-*|*[!A-Za-z0-9._-]*) stop_slug ;; esac
  case "$hp" in *:*) case "${hp#*:}" in *[!0-9]*) stop_slug ;; esac ;; esac
}

is_ssh=1
case "$url" in
  *://*)
    scheme="$(printf '%s' "${url%%://*}" | LC_ALL=C tr 'A-Z' 'a-z')"
    case "$scheme" in https|http) is_ssh=0 ;; ssh) ;; *) stop_slug ;; esac
    rest="${url#*://}"
    case "$rest" in */*) ;; *) stop_slug ;; esac
    hostport="${rest%%/*}"
    case "$hostport" in *[#?]*) stop_slug ;; esac
    path="${rest#*/}"
    host="${hostport##*@}"
    host="${host%%:*}"
    case "$hostport" in *@*) user="${hostport%@*}" ;; *) user="" ;; esac
    ;;
  *:*)
    hostport="${url%%:*}"
    path="${url#*:}"
    case "$hostport" in */*|*\\*) stop_slug ;; esac
    host="${hostport##*@}"
    case "$hostport" in *@*) user="${hostport%@*}" ;; *) user="" ;; esac
    ;;
  *) stop_slug ;;
esac
if [ "$is_ssh" = 1 ]; then ssh_front "$hostport"; fi

host="$(printf '%s' "$host" | LC_ALL=C tr 'A-Z' 'a-z')"
# 호스트 글자(영숫자 · '.' · '-' · ssh 별칭의 '_')만, '-' 로 시작하지 않게 — ssh 인자로 넘어가도 옵션이 되지 못한다.
case "$host" in ''|-*|*[!a-z0-9._-]*) stop_slug ;; esac

# SSH 꼴(ssh:// · scp 꼴)은 ~/.ssh/config 의 별칭일 수 있다 — gh 는 -R 에 ssh 설정을 쓰지 않으므로
# `ssh -G` 의 hostname 으로 푼다. *.github.com(ssh.github.com 443 우회 등)은 gh 처럼 github.com.
# github.com 자신은 풀지 않는다 — ssh 설정이 그 HostName 을 프록시 · IP 로 돌려도 gh 의 호스트는 github.com 이다.
case "$host" in github.com|*.github.com) host=github.com; is_ssh=0 ;; esac
# gh 가 이미 아는 호스트(gh 설정 hosts.yml 의 최상위 키 — GHE 등)도 풀지 않는다 — 같은 까닭이다.
# gh 를 부르지 않고 파일만 읽는다(이 스크립트는 gh 를 부르기 전에 돈다).
gh_knows_host() {  # gh_knows_host <호스트>
  local cfg="${GH_CONFIG_DIR:-${XDG_CONFIG_HOME:-${HOME:-}/.config}/gh}/hosts.yml" k
  [ -f "$cfg" ] || return 1
  while IFS= read -r k || [ -n "$k" ]; do
    case "$k" in ''|' '*|'	'*|'#'*|-*) continue ;; esac
    k="${k%%:*}"; k="${k#\"}"; k="${k%\"}"; k="${k#\'}"; k="${k%\'}"
    [ "$(printf '%s' "$k" | LC_ALL=C tr 'A-Z' 'a-z')" = "$1" ] && return 0
  done < "$cfg"
  return 1
}
if [ "$is_ssh" = 1 ] && gh_knows_host "$host"; then is_ssh=0; fi
if [ "$is_ssh" = 1 ]; then
  if ! command -v ssh >/dev/null 2>&1; then
    echo "origin 이 SSH 꼴(${host})인데 ssh 가 없어 실제 호스트로 풀지 못했다 — origin 을 https 꼴로 바꾸거나 ssh 를 설치한다" >&2
    exit 3
  fi
  # 사용자 이름도 같은 꼴로만 ssh 에 넘긴다(`Match user` 규칙이 이 이름으로 HostName 을 고른다).
  case "${user:-}" in -*|*[!A-Za-z0-9._-]*) stop_slug ;; esac
  resolved=""
  if sshcfg="$(ssh -G ${user:+-l "$user"} -- "$host" </dev/null 2>/dev/null)"; then
    while read -r k v _; do
      [ "$k" = hostname ] && { resolved="$v"; break; }
    done <<EOF
$sshcfg
EOF
  fi
  resolved="$(printf '%s' "$resolved" | LC_ALL=C tr 'A-Z' 'a-z')"
  case "$resolved" in
    ''|-*|*[!a-z0-9.-]*)
      echo "origin 의 SSH 호스트 ${host} 를 실제 호스트로 풀지 못했다 — ssh -G -- ${host} 의 hostname 을 확인한다" >&2
      exit 3 ;;
  esac
  case "$resolved" in *.github.com) resolved=github.com ;; esac
  [ "$resolved" = "$host" ] || echo "origin 의 SSH 호스트 ${host} 를 ssh 설정(ssh -G)으로 ${resolved} 로 풀었다" >&2
  host="$resolved"
fi
while :; do case "$path" in /*) path="${path#/}" ;; *) break ;; esac; done
while :; do case "$path" in */) path="${path%/}" ;; *) break ;; esac; done
case "$path" in *.git) path="${path%.git}" ;; esac
case "$path" in
  */*/*|/*|*/) stop_slug ;;
  ?*/?*) owner="${path%%/*}"; repo="${path#*/}" ;;
  *) stop_slug ;;
esac
[ -n "$host" ] && [ -n "$owner" ] && [ -n "$repo" ] || stop_slug
printf '%s/%s/%s\n' "$host" "$owner" "$repo"
