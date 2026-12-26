#!/usr/bin/env bash
# AC1 + AC2 + AC15(codex-only) — 판정(available · skip_reason)마다 한 케이스 + kill-switch var mutation teeth.
set -u
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
PROBE="$PLUGIN_ROOT/scripts/detect_codex.sh"
CONF="$PLUGIN_ROOT/scripts/codex-killswitch.conf"
MOCKS="$SCRIPT_DIR/mocks"
TMP="$(mktemp -d "${TMPDIR:-/tmp}/sd-detect-codex-test.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT
chmod +x "$MOCKS"/bin-stubs/* "$MOCKS"/safe-v1/* 2>/dev/null || true

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

# Case 1: not installed
assert_grep "$(PATH=/usr/bin:/bin bash "$PROBE")" 'skip_reason: not_installed' "not_installed"
# Case 2: ok
assert_grep "$(PATH="$MOCKS/safe-v1:$MOCKS/bin-stubs:/usr/bin:/bin" CODEX_API_KEY=t bash "$PROBE")" 'codex_available: true' "available"
# Case 3: codex-only kill switch (AC1 + AC15 codex-only)
assert_grep "$(DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1 bash "$PROBE")" 'skip_reason: kill_switch' "kill_switch"
# Case 4a/4b: recursion guard
assert_grep "$(CODEX_SANDBOX=1 bash "$PROBE")" 'skip_reason: inside_codex_sandbox' "inside CODEX_SANDBOX"
assert_grep "$(CODEX_SESSION_ID=abc bash "$PROBE")" 'skip_reason: inside_codex_sandbox' "inside CODEX_SESSION_ID"
# Case 5: auth missing
mkdir -p "$TMP/nohome"
assert_grep "$(PATH="$MOCKS/safe-v1:$MOCKS/bin-stubs:/usr/bin:/bin" CODEX_API_KEY= OPENAI_API_KEY= CODEX_HOME= HOME="$TMP/nohome" bash "$PROBE")" 'skip_reason: auth_missing' "auth_missing"
# Case 7: timeout · gtimeout 이 없어도 결과가 같다 — /usr/bin · /bin 을 링크로 모으되 timeout · gtimeout 만 뺀 폴더를 만든다
# (OS 가 /usr/bin/timeout 을 싣는 기계에서도 「timeout 없음」 을 시험이 스스로 만든다)
mkdir -p "$TMP/no-timeout"
for f in /usr/bin/* /bin/*; do
  n="${f##*/}"
  case "$n" in timeout|gtimeout) continue ;; esac
  [ -e "$TMP/no-timeout/$n" ] || [ -L "$TMP/no-timeout/$n" ] || ln -s "$f" "$TMP/no-timeout/$n"
done
assert_grep "$(PATH="$MOCKS/safe-v1:$TMP/no-timeout" CODEX_API_KEY=t bash "$PROBE")" 'codex_available: true' "timeout · gtimeout 이 없어도 통과"

# AC1 regression: qg var DEVBREW_QUALITY_GATES_DISABLE_CODEX must NOT affect this script.
assert_grep "$(PATH="$MOCKS/safe-v1:$MOCKS/bin-stubs:/usr/bin:/bin" CODEX_API_KEY=t DEVBREW_QUALITY_GATES_DISABLE_CODEX=1 bash "$PROBE")" 'codex_available: true' "qg var inert"

# $PROBE는 정본을 가리키는 심볼릭 링크라 본문에 어느 변수명도 리터럴로 없다(변수명은
# 형제 conf 에 있다). 그래서 형제 conf 를 본다 — 부재는
# assert_file_grep/assert_file_absent 계약대로 fail-closed.
assert_file_grep "$CONF" 'CODEX_KILL_SWITCH_VAR=DEVBREW_SPEC_DISTILL_DISABLE_CODEX' "kill-switch var name (expect DEVBREW_SPEC_DISTILL_DISABLE_CODEX)"
# 형제 conf 에 이웃 플러그인의 변수가 없다 — QG 를 본다(qg 의 형제 테스트도
# 자기 이웃 변수를 본다). 이웃은 더 열거해도 되고, 빼면 안 된다.
assert_file_absent "$CONF" 'DEVBREW_QUALITY_GATES_DISABLE_CODEX' "no stale foreign var"

# malformed conf 는 fail-closed 다.
# 검출기는 자기 곁(dirname "${BASH_SOURCE[0]}")의 conf 만 읽는다 — 임시 사본 곁에 conf 를 쓴다.
mkdir -p "$TMP/probe"
cp -L "$PROBE" "$TMP/probe/detect_codex.sh"
printf 'CODEX_KILL_SWITCH_VAR=DEVBREW_SPEC_DISTILL_DISABLE_CODEX\r\n' > "$TMP/probe/codex-killswitch.conf"
out="$(bash "$TMP/probe/detect_codex.sh" 2>&1)"
assert_grep "$out" 'skip_reason: killswitch_config_invalid' "malformed conf(CRLF) fail-closed"

printf 'CODEX_KILL_SWITCH_VAR="   "\n' > "$TMP/probe/codex-killswitch.conf"
out="$(bash "$TMP/probe/detect_codex.sh" 2>&1)"
assert_grep "$out" 'skip_reason: killswitch_config_invalid' "malformed conf(공백만) fail-closed"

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
