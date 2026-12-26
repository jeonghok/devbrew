#!/usr/bin/env bash
# AC1 — detect_codex.sh probe verification: 판정(available · skip_reason)마다 한 케이스 · kill switch conf.

set -u
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
PROBE="$PLUGIN_ROOT/scripts/detect_codex.sh"
CONF="$PLUGIN_ROOT/scripts/codex-killswitch.conf"
MOCKS="$SCRIPT_DIR/mocks"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/qg-detect-codex-test.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

echo "=== Case 1: not installed ==="
out="$(PATH=/usr/bin:/bin bash "$PROBE")"
assert_grep "$out" 'skip_reason: not_installed' "not installed"

echo "=== Case 2: installed + auth + safe version ==="
out="$(PATH="$MOCKS/safe-v1:$MOCKS/bin-stubs:/usr/bin:/bin" CODEX_API_KEY=test bash "$PROBE")"
assert_grep "$out" 'codex_available: true' "ok"

echo "=== Case 3: kill switch ==="
out="$(DEVBREW_QUALITY_GATES_DISABLE_CODEX=1 bash "$PROBE")"
assert_grep "$out" 'skip_reason: kill_switch' "kill switch"

echo "=== Case 4a: inside codex (CODEX_SANDBOX) ==="
out="$(CODEX_SANDBOX=1 bash "$PROBE")"
assert_grep "$out" 'skip_reason: inside_codex_sandbox' "inside codex via CODEX_SANDBOX"

echo "=== Case 4b: inside codex (CODEX_SESSION_ID) ==="
out="$(CODEX_SESSION_ID=abc bash "$PROBE")"
assert_grep "$out" 'skip_reason: inside_codex_sandbox' "inside codex via CODEX_SESSION_ID"

echo "=== Case 5: auth missing ==="
mkdir -p "$TMP/no-codex-home"
out="$(PATH="$MOCKS/safe-v1:$MOCKS/bin-stubs:/usr/bin:/bin" CODEX_API_KEY= OPENAI_API_KEY= CODEX_HOME= HOME="$TMP/no-codex-home" bash "$PROBE")"
assert_grep "$out" 'skip_reason: auth_missing' "auth missing"

# 로그인 파일 자리 — CODEX_HOME 이 있으면 거기를, 없으면 $HOME/.codex 를 본다.
mkdir -p "$TMP/codex-home-authed" "$TMP/codex-home-empty" "$TMP/home-authed/.codex"
: > "$TMP/codex-home-authed/auth.json"
: > "$TMP/home-authed/.codex/auth.json"

echo "=== Case 5b: 로그인 파일이 CODEX_HOME 에만 있다 ==="
out="$(PATH="$MOCKS/safe-v1:$MOCKS/bin-stubs:/usr/bin:/bin" CODEX_API_KEY= OPENAI_API_KEY= CODEX_HOME="$TMP/codex-home-authed" HOME="$TMP/no-codex-home" bash "$PROBE")"
assert_grep "$out" 'codex_available: true' "CODEX_HOME 의 로그인 파일을 본다"

echo "=== Case 5c: CODEX_HOME 에는 없고 HOME 에만 있다 ==="
out="$(PATH="$MOCKS/safe-v1:$MOCKS/bin-stubs:/usr/bin:/bin" CODEX_API_KEY= OPENAI_API_KEY= CODEX_HOME="$TMP/codex-home-empty" HOME="$TMP/home-authed" bash "$PROBE")"
assert_grep "$out" 'skip_reason: auth_missing' "CODEX_HOME 이 있으면 HOME 의 로그인 파일은 치지 않는다"

echo "=== Case 6: codex 를 실행하지 않는다 — 판을 묻지 않고 통과한다 ==="
mkdir -p "$TMP/marker-bin"
printf '#!/bin/sh\n: > "%s/codex-ran"\nexit 1\n' "$TMP" > "$TMP/marker-bin/codex"; chmod +x "$TMP/marker-bin/codex"
out="$(PATH="$TMP/marker-bin:$MOCKS/bin-stubs:/usr/bin:/bin" CODEX_API_KEY=test bash "$PROBE")"
assert_grep "$out" 'codex_available: true' "깔려 있고 인증이 있으면 통과"
[ ! -e "$TMP/codex-ran" ] && ok "감지기가 codex 를 실행하지 않았다" || no "감지기가 codex 를 실행했다(--version 을 물었다)"

# AC25 — 이웃 플러그인의 kill switch 변수는 이 감지기를 끄지 않는다.
echo "=== Case 10: 이웃 플러그인 kill switch 변수는 무효해야 한다 ==="
out="$(PATH="$MOCKS/safe-v1:$MOCKS/bin-stubs:/usr/bin:/bin" CODEX_API_KEY=test DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1 bash "$PROBE")"
assert_grep "$out" 'codex_available: true' "foreign kill switch inert"

# `$PROBE`는 정본 shared/codex/detect_codex.sh 를 가리키는 심볼릭 링크다 — 본문에는
# 어느 kill switch 변수명도 리터럴로 없다(형제 conf 에 있다). `$PROBE` 본문을 grep 하면
# 자기 변수도 못 찾아 양(positive)이 조용히 RED 되고, 이웃 변수도 못 찾아 음(negative)이
# 조용히 vacuous 통과가 된다 — 두 축 다 형제 conf `$CONF` 를 잰다. conf 부재는
# assert_file_grep/assert_file_absent 계약대로 fail-closed(no()) 다.
echo "=== Case 11: kill switch 변수명 (conf grep) ==="
assert_file_grep "$CONF" 'CODEX_KILL_SWITCH_VAR=DEVBREW_QUALITY_GATES_DISABLE_CODEX' "kill-switch var name"

echo "=== Case 12: 이웃 플러그인 변수 잔존 없음 ==="
assert_file_absent "$CONF" 'DEVBREW_SPEC_DISTILL_DISABLE_CODEX' "이웃 변수 잔존 없음"

# malformed conf 는 fail-closed 다. 추적 conf 는 덮지 않는다 —
# 링크를 푼 감지기 사본을 $TMP/probe 에 두고, 감지기가 dirname "${BASH_SOURCE[0]}"
# 로 찾는 형제 conf 자리에 망가진 값을 쓴다.
mkdir -p "$TMP/probe"
cp -L "$PROBE" "$TMP/probe/detect_codex.sh"

echo "=== Case 13: malformed conf(CRLF) 는 fail-closed 다 ==="
printf 'CODEX_KILL_SWITCH_VAR=DEVBREW_QUALITY_GATES_DISABLE_CODEX\r\n' > "$TMP/probe/codex-killswitch.conf"
out="$(bash "$TMP/probe/detect_codex.sh" 2>&1)"
assert_grep "$out" 'skip_reason: killswitch_config_invalid' "malformed conf(CRLF) fail-closed"

echo "=== Case 14: malformed conf(공백만) 는 fail-closed 다 ==="
printf 'CODEX_KILL_SWITCH_VAR="   "\n' > "$TMP/probe/codex-killswitch.conf"
out="$(bash "$TMP/probe/detect_codex.sh" 2>&1)"
assert_grep "$out" 'skip_reason: killswitch_config_invalid' "malformed conf(공백만) fail-closed"

# 13 · 14 의 양의 짝 — 같은 사본 옆에 정상 conf 를 두면 invalid 가 아니다. 사본이 형제
# conf 를 읽지 못하면 killswitch_config_missing 이 나므로 available 로 판정한다.
echo "=== Case 15: 정상 conf 를 둔 사본은 killswitch_config_invalid 가 아니다 ==="
cp "$CONF" "$TMP/probe/"
out="$(PATH="$MOCKS/safe-v1:$MOCKS/bin-stubs:/usr/bin:/bin" CODEX_API_KEY=test bash "$TMP/probe/detect_codex.sh" 2>&1)"
assert_grep "$out" 'codex_available: true' "정상 conf 사본은 형제 conf 를 읽고 invalid 가 아니다"

echo "=== Case 16: 로그인 파일을 찾는 자리 ==="
# 로그인 파일을 찾는 자리 — CODEX_HOME 이 있으면 그 폴더, 없거나 비었으면 $HOME/.codex(AC4). 모두 종료 코드 0.
mkdir -p "$TMP/login-ch" "$TMP/login-empty" "$TMP/login-home/.codex"
: > "$TMP/login-ch/auth.json"; : > "$TMP/login-home/.codex/auth.json"
login_case() {   # login_case <라벨> <기대 줄> <변수 대입…>
  local label="$1" want="$2" got rc; shift 2
  got="$(env -i PATH="$MOCKS/safe-v1:$MOCKS/bin-stubs:/usr/bin:/bin" "$@" bash "$PROBE")"; rc=$?
  assert_eq "$rc $(printf '%s\n' "$got" | grep -cxF -- "$want")" "0 1" "로그인 확인: $label"
}
login_case "CODEX_HOME 에만 로그인 파일이 있으면 쓸 수 있다" 'codex_available: true' CODEX_HOME="$TMP/login-ch" HOME="$TMP/login-empty"
login_case "CODEX_HOME 이 빈 폴더면 HOME 에 있어도 auth_missing" 'skip_reason: auth_missing' CODEX_HOME="$TMP/login-empty" HOME="$TMP/login-home"
login_case "CODEX_HOME 이 빈 문자열이면 HOME 을 본다" 'codex_available: true' CODEX_HOME= HOME="$TMP/login-home"
login_case "CODEX_HOME 이 없으면 HOME 을 본다" 'codex_available: true' HOME="$TMP/login-home"
login_case "둘 다 없으면 auth_missing" 'skip_reason: auth_missing'

finish
