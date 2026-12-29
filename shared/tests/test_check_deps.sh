#!/usr/bin/env bash
# guards: shared/deps/check_deps.py plugins/*/dependencies.md plugins/*/scripts/check_deps.py plugins/*/scripts/entry_preflight.py
# shared/deps/check_deps.py entry · 플러그인 배포 링크 · 플러그인 의존 목록.
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd -P)"
S="$ROOT/shared/deps/check_deps.py"
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
PY="$(command -v python3)"
# 진입 검사를 실은 플러그인 — 진입이 의존 확인도 함께 부른다
PLUGINS="$(git -C "$ROOT" ls-files -- 'plugins/*/scripts/entry_preflight.py' | cut -d/ -f2 | tr '\n' ' ')"
if [ "${1:-}" = "--emit-scanned" ]; then   # 읽는 파일
  echo "shared/deps/check_deps.py"
  for p in $PLUGINS; do printf '%s\n' "plugins/$p/dependencies.md" "plugins/$p/scripts/check_deps.py" "plugins/$p/scripts/entry_preflight.py"; done
  exit 0
fi

TMP="$(mktemp -d "${TMPDIR:-/tmp}/checkdeps.XXXXXX")" || exit 1
[ -n "$TMP" ] && [ -d "$TMP" ] || exit 1
TMP="$(cd "$TMP" && pwd -P)" || exit 1
case "$TMP" in /*/checkdeps.*) ;; *) echo "임시 폴더 경로가 이상하다: $TMP" >&2; exit 1 ;; esac
trap 'rm -rf "$TMP"' EXIT

for p in spec-distill quality-gates; do
  case " $PLUGINS" in *" $p "*) ok "$p 에 진입 검사가 있다" ;; *) no "$p 에 진입 검사가 없다 (찾은 것: $PLUGINS)" ;; esac
done

# ── 1. 배포 지점마다 정본을 가리키는 추적된 심볼릭 링크다 ─────────────────
for p in $PLUGINS; do
  link="plugins/$p/scripts/check_deps.py"
  mode="$(cd "$ROOT" && git ls-files -s -- "$link" | awk '{print $1}')"
  assert_eq "$mode" "120000" "$p: $link 가 인덱스에 심볼릭 링크(120000)로 있다"
  tgt=""
  [ -L "$ROOT/$link" ] && tgt="$(cd "$(dirname "$ROOT/$link")" && cd "$(dirname "$(readlink "$ROOT/$link")")" && pwd -P)/$(basename "$(readlink "$ROOT/$link")")"
  assert_eq "$tgt" "$S" "$p: 링크가 shared/deps/check_deps.py 를 가리킨다"
done

# ── 2. 플러그인마다 의존 목록이 있고, 행이 정해진 이름이다 ──
expected_names() {
  case "$1" in
    spec-distill)  echo "python python-hook PyYAML git gh superpowers quality-gates herdr-core herdr-app codex" ;;
    quality-gates) echo "python python-hook git gh pr-review-toolkit herdr-core codex curl pgrep/ps 브라우저 MCP" ;;
    north-star)    echo "python git diagram-design spec-distill" ;;
    *)             echo "(기대값 표에 없는 플러그인)" ;;
  esac
}
for p in $PLUGINS; do
  f="$ROOT/plugins/$p/dependencies.md"
  # 첫 표만 읽는다 — 머리 줄에서 시작해 표가 끝나는 첫 줄에서 멈춘다
  names="$(awk -F'|' '/^\| 이름 \|/ {t=1; next} t && /^\|---/ {next} t && !/^\|/ {exit} t {gsub(/^ +| +$/, "", $2); printf "%s ", $2}' "$f" | sed 's/ $//')"
  assert_eq "$names" "$(expected_names "$p")" "$p: dependencies.md 의 행 이름"
  assert_file_grep "$f" "^plugin: ${p}\$" "$p: 머리말 plugin 이 플러그인 이름이다"
done

# ── 5. entry — 진입의 의존 확인 ─────────────────────────────────────────────
EDEMO="$TMP/plugins/edemo"; mkdir -p "$EDEMO" "$TMP/ebin"
mk_tool() {   # mk_tool <이름> <--version 에 답할 글> — 실행되면 $TMP/ran-<이름> 을 남긴다
  printf '#!/bin/sh\n: > "%s/ran-%s"\necho "%s"\n' "$TMP" "$1" "$2" > "$TMP/ebin/$1"; chmod +x "$TMP/ebin/$1"
}
run_entry() {   # run_entry <--need 값> → 출력은 $out, rc 는 $erc
  out="$(PATH="$TMP/ebin:/bin" "$PY" "$ROOT/plugins/spec-distill/scripts/check_deps.py" entry --plugin-root "$EDEMO" --need "$1")"; erc=$?
}
mk_tool git "git version 2.0.0"; mk_tool gh "gh version unknown"
run_entry python,git,gh
assert_eq "$erc" "0" "entry: git · gh 가 PATH 에 있으면 rc 0 — 낮은 판 · 판을 못 읽는 답이어도"
assert_eq "$out" "[devbrew-deps] ok — python · git · gh" "entry: ok 줄에 이름만"
[ ! -e "$TMP/ran-git" ] && [ ! -e "$TMP/ran-gh" ] && ok "entry: 도구를 실행하지 않는다(--version 을 묻지 않는다)" || no "entry: 도구를 실행했다"
# 의존 표를 읽지 않는다 — 표가 없을 때와 깨졌을 때
run_entry python,git
assert_eq "$erc" "0" "entry: 의존 표가 없어도 rc 0"
printf 'garbage\n' > "$EDEMO/dependencies.md"
run_entry python,git
assert_eq "$erc" "0" "entry: 의존 표가 깨졌어도 rc 0"
# gh 없음 — --need 에 gh 가 있을 때만 멈춘다
rm -f "$TMP/ebin/gh"
run_entry python,git
assert_eq "$erc" "0" "entry: gh 를 쓰지 않는 진입은 gh 가 없어도 rc 0"
assert_not_contains "$out" "gh" "entry: gh 를 쓰지 않는 진입은 gh 를 말하지 않는다"
run_entry python,git,gh
assert_eq "$erc" "3" "entry: gh 를 쓰는 진입은 gh 가 없으면 rc 3"
assert_contains "$out" "[devbrew-deps] 멈춤 — gh 없음 · " "entry: 없는 이름을 말한다"
assert_contains "$out" "https://cli.github.com" "entry: gh 설치 안내"
[ -z "$(printf '%s' "$out" | grep -E '[0-9]+\.[0-9]+\.[0-9]+')" ] && ok "entry: 멈춤 줄에 판 숫자가 없다" || no "entry: 멈춤 줄에 판 숫자가 있다: $out"
# 모르는 이름 — git · gh 와 같은 길
run_entry python,svn
assert_eq "$erc" "3" "entry: 모르는 이름이 PATH 에 없으면 rc 3"
assert_contains "$out" "[devbrew-deps] 멈춤 — svn 없음 · " "entry: 모르는 이름도 없음으로 말한다"
mk_tool svn x
run_entry python,svn
assert_eq "$erc" "0" "entry: 모르는 이름이 PATH 에 있으면 rc 0"
err="$("$PY" "$S" entry --plugin-root "$EDEMO" 2>&1 >/dev/null)"; rc=$?
assert_eq "$rc" "2" "entry: --need 없음은 rc 2"
err="$("$PY" "$S" entry --plugin-root "$EDEMO" --need "python,,git" 2>&1 >/dev/null)"; rc=$?
assert_eq "$rc" "2" "entry: 빈 이름이 낀 --need 는 rc 2"

# ── 6. 하위 명령은 entry 하나다 ──
err="$("$PY" "$S" superpowers --plugin-root "$EDEMO" 2>&1 >/dev/null)"; rc=$?
assert_eq "$rc" "2" "모르는 하위 명령 superpowers: rc 2"
assert_contains "$err" "invalid choice" "모르는 하위 명령 superpowers: rc 2 의 사유가 하위 명령 선택이다"

# 사용법
err="$("$PY" "$S" 2>&1 >/dev/null)"; rc=$?
assert_eq "$rc" "2" "하위 명령 없음: rc 2"
assert_contains "$err" "usage: check_deps.py" "하위 명령 없음: 사용법을 보인다"
err="$("$PY" "$S" measure --plugin-root "$EDEMO" 2>&1 >/dev/null)"; rc=$?
assert_eq "$rc" "2" "measure 는 없는 하위 명령이다: rc 2"
assert_contains "$err" "invalid choice" "measure: rc 2 의 사유가 하위 명령 선택이다"

finish
