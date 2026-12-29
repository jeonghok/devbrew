#!/usr/bin/env bash
# 클라우드 세션(Ubuntu 24.04 · root)에서 전체 테스트를 돌릴 준비를 한다. 세션이 시작한 뒤 돌린다(README.md 의 시킬 말).
# 이미 있는 것은 넘어간다. 갖추지 못한 것마다 `못 갖춤: <이름>` 줄을 내고 0 으로 끝난다 — 줄이 없으면 다 갖춘 것이다.

# 맥의 `bash --version` 과 같은 판이다. 맥의 판이 바뀌면 이 값과 아래 sha256 을 함께 바꾼다.
MAC_BASH=3.2.57
# bash-3.2.57.tar.gz 의 sha256. ftp.gnu.org 와 ftpmirror.gnu.org 에서 받은 파일로 셌고(2026-12-27), OpenEmbedded 의
# bash 3.2.57 레시피와 live-bootstrap 이 적어 둔 값과 같다.
MAC_BASH_SHA256=3fa9daf85ebf35068f090ce51283ddeeb3c75eb5bc70b1a4a7cb05868bfe06a4

set -u
BASH_BIN=/opt/suite-bash/bin/bash   # /bin/bash 는 바꾸지 않는다
CA_FILE=/home/suite/ca-bundle.crt   # 세션의 인증서 묶음은 /root 안에 있어 suite 계정이 읽지 못한다. 시킬 말의 SSL_CERT_FILE 과 같다
export DEBIAN_FRONTEND=noninteractive
cd / || exit 1   # suite 계정도 읽을 수 있는 자리에서 돈다

has_account() { id suite; }
has_locale() { [ "$(LC_ALL=en_US.UTF-8 locale charmap)" = UTF-8 ]; }
has_latin() { locale -a | grep -qx en_US.iso885915; }
has_zsh() { [ -x /bin/zsh ]; }   # 테스트가 이름과 이 경로를 모두 찾는다
has_ssh() { command -v ssh-keygen; }
has_pytest() { runuser -u suite -- env HOME=/home/suite PATH="$PATH" python3 -I -c 'import pytest, yaml'; }
has_uv() { runuser -u suite -- env HOME=/home/suite PATH="$PATH" bash -c 'uv --version && [ -s "$1" ] && [ -r "$1" ]' _ "$CA_FILE"; }
has_bash() { [ "$("$BASH_BIN" -c 'echo "${BASH_VERSION%%(*}"')" = "$MAC_BASH" ]; }

add_account() { useradd -m -s /bin/bash suite; }
add_locale() { apt-get install -y -q locales && locale-gen en_US.UTF-8; }
add_latin() { localedef -i en_US -f ISO-8859-15 en_US.ISO-8859-15; }
add_zsh() { apt-get install -y -q zsh; }
add_ssh() { apt-get install -y -q openssh-client; }
add_pytest() { python3 -I -m pip install --break-system-packages pytest pyyaml; }
add_uv() {
  command -v uv || python3 -I -m pip install --break-system-packages uv
  [ -x /usr/local/bin/uv ] || install -m 755 "$(command -v uv)" /usr/local/bin/uv
  install -m 644 "${SSL_CERT_FILE:-/etc/ssl/certs/ca-certificates.crt}" "$CA_FILE"
}
# 받은 소스의 sha256 이 맞을 때만 풀어 짓는다.
add_bash() {
  local dir rc tar="bash-$MAC_BASH.tar.gz"
  apt-get install -y -q build-essential bison
  dir="$(mktemp -d /tmp/suite-bash.XXXXXX)" || return 1
  ( cd "$dir" &&
    { curl -fsSL -o "$tar" "https://ftp.gnu.org/gnu/bash/$tar" ||
      curl -fsSL -o "$tar" "https://ftpmirror.gnu.org/gnu/bash/$tar"; } &&
    echo "$MAC_BASH_SHA256  $tar" | sha256sum -c - &&
    tar xzf "$tar" && cd "bash-$MAC_BASH" &&
    CFLAGS="-O1 -std=gnu89 -fcommon -w" ./configure --without-bash-malloc && make &&
    install -D -m 755 bash "$BASH_BIN" )
  rc=$?
  rm -rf -- "$dir"
  return "$rc"
}

# need <이름> <has_ · add_ 뒤의 낱말> — 없으면 갖추고, 그래도 없으면 알린다. 설치 출력은 로그에 둔다.
LOG=/tmp/suite-setup.log
: > "$LOG"
need() {
  "has_$2" >> "$LOG" 2>&1 || { "add_$2" >> "$LOG" 2>&1; "has_$2" >> "$LOG" 2>&1; } || echo "못 갖춤: $1 (까닭은 $LOG)"
}
apt-get update -q >> "$LOG" 2>&1
need "일반 계정 suite" account
need "로캘 en_US.UTF-8" locale
need "로캘 en_US.ISO-8859-15" latin
need "zsh" zsh
need "ssh-keygen" ssh
need "pytest · pyyaml" pytest
need "uv" uv
need "bash $MAC_BASH" bash
exit 0
