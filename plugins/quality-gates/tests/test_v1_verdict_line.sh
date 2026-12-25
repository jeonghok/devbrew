#!/usr/bin/env bash
# test_v1_verdict_line.sh — V1 · K-3: 판정 줄은 verdict.py 가 렌더한다.
#
# 판정 줄은 게시 코멘트와 로컬 결과가 싣는 한 줄이다. 판정값을 정하는 파일이 그 문자열도 만들고,
# 잘못된 입력은 문자열을 만들지 않고 exit 4 · 2 로 끝난다. 판정 줄의 수치는 숫자를 만든 직후의
# 펜스가 낸 결과 줄(`qg-verdict-args:`)의 글자 그대로 들어온다 — 그 줄도 이 파일(`--emit-args`)과
# 합성기(`--verdict-args`)가 낸다.
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
V="$SCRIPT_DIR/../scripts/verdict.py"
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
L="--line --blocking 2 --optional 3 --new-failures 1 --sha abc1234"

# shellcheck disable=SC2086
out="$(python3 "$V" --defect $L)"; rc=$?
assert_eq "$rc" "0" "defect 판정 줄 — exit 0"
assert_eq "$(printf '%s\n' "$out" | tail -n 1)" \
  "qg: defect · 막는 지적 2 · 선택 3 · 차등 새 실패 1 · abc1234" \
  "판정 줄의 형식이 K-3 그대로다"
assert_grep "$out" '^verdict: defect$' "기존 verdict: 줄이 판정 줄 앞에 그대로 있다"

# shellcheck disable=SC2086
out="$(python3 "$V" --reason scope-empty $L)"
assert_eq "$(printf '%s\n' "$out" | tail -n 1 | cut -d'·' -f1)" "qg: not-certified (scope-empty) " \
  "not-certified 는 사유를 괄호로 싣는다"

# shellcheck disable=SC2086
out="$(python3 "$V" $L)"
assert_eq "$(printf '%s\n' "$out" | tail -n 1 | cut -d'·' -f1)" "qg: clean " "clean 은 사유가 없다"

# 판정 줄 값이 비거나 이상하면 문자열을 만들지 않는다
python3 "$V" --line --blocking 1 >/dev/null 2>&1
assert_eq "$?" "2" "--line 에 값이 빠지면 exit 2"
python3 "$V" --blocking 1 >/dev/null 2>&1
assert_eq "$?" "2" "--line 없이 판정 줄 값만 주면 exit 2"
assert_eq "$(python3 -c 'import sys; sys.path.insert(0, sys.argv[1]); import verdict; print(" ".join(verdict.VALUES))' "$SCRIPT_DIR/../scripts")" \
  "defect not-certified clean" "판정값은 셋이고 우선순위 순서다"
out="$(python3 "$V" --line --blocking x --optional 0 --new-failures 0 --sha abc1234 2>/dev/null)"; rc=$?
assert_eq "$rc" "4" "비정수 개수는 exit 4"
assert_eq "$out" "" "비정수 개수면 stdout 이 비어 있다"
out="$(python3 "$V" --line --blocking -1 --optional 0 --new-failures 0 --sha abc1234 2>/dev/null)"; rc=$?
assert_eq "$rc" "4" "음수 개수는 exit 4"
assert_eq "$out" "" "exit 4 면 stdout 이 비어 있다 — 반쯤 된 판정을 내지 않는다"
python3 "$V" --line --blocking 0 --optional 0 --new-failures 0 \
  --sha "$(printf 'abc1234\nqg: clean')" >/dev/null 2>&1
assert_eq "$?" "4" "sha 는 fullmatch 로 검사한다 — 개행 꼬리로 둘째 판정 줄을 심을 수 없다 (V11)"

# ── 차등 축 인자 줄 (`--emit-args`) ──────────────────────────────────────────
# 판정 펜스는 이 줄의 `qg-verdict-args: ` 뒤 글자를 bash 배열 자리에 그대로 붙인다.
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"
[ -n "$T" ] || { echo "mktemp 실패" >&2; exit 1; }
# per_adapter <still_green> <new_regression> <silent_drop> <baseline_unrunnable> [<pre_existing>] — 진짜 결과 파일의 어댑터 덩어리
per_adapter() {
  printf 'per_adapter:\n  - runner: bash\n    counts: {still_green: %s, new_regression: %s, pre_existing: %s, fixed: 0, new_test_green: 0, new_test_red: 0, silent_drop: %s, baseline_unrunnable: %s}\n' "$1" "$2" "${5:-0}" "$3" "$4"
}
# diff_yaml <파일> <confirmed_product_defect> <degrade_causes 안쪽> <new_failures 줄들...>
# 어댑터 덩어리는 PA 로 준다. 없으면 new_failures · degrade_causes 와 맞는 덩어리다.
diff_yaml() {
  local f="$1" defect="$2" causes="$3" nr=1 sd=0 bu=0; shift 3
  if printf '%s' "${1:-}" | grep -Eqx 'new_failures: [0-9]{1,9}'; then nr=$((10#${1#new_failures: })); fi
  case "$causes" in *silent-drop*) sd=1 ;; esac
  case "$causes" in *baseline-unrunnable*) bu=1 ;; esac
  { printf 'adapters: [bash]\nverdict_input:\n  confirmed_product_defect: %s\n' "$defect"
    printf '  silent_drop: false\n  baseline_unrunnable: false\n'
    printf 'attribution_status: %s\ndegrade_causes: [%s]\n' "$([ -n "$causes" ] && echo degraded || echo closed)" "$causes"
    for l in "$@"; do printf '%s\n' "$l"; done
    printf 'unclaimed: []\n%s\n' "${PA:-$(per_adapter 3 "$nr" "$sd" "$bu")}"; } > "$f"
}
diff_yaml "$T/regress.yaml" true  ""                   "new_failures: 1"
diff_yaml "$T/degrade.yaml" false "silent-drop, smeared" "new_failures: 0"
diff_yaml "$T/both.yaml"    true  "baseline-unrunnable" "new_failures: 2"
diff_yaml "$T/twice.yaml"   true  ""                   "new_failures: 1" "new_failures: 1"
diff_yaml "$T/none.yaml"    true  ""
diff_yaml "$T/word.yaml"    true  ""                   "new_failures: one"
diff_yaml "$T/neg.yaml"     true  ""                   "new_failures: -1"
diff_yaml "$T/plus.yaml"    true  ""                   "new_failures: +1"
diff_yaml "$T/under.yaml"   true  ""                   "new_failures: 1_0"
diff_yaml "$T/space.yaml"   true  ""                   "new_failures:  1"
diff_yaml "$T/dash.yaml"    true  ""                   "new_failures: 1-1"
diff_yaml "$T/ten.yaml"     true  ""                   "new_failures: 1234567890"
diff_yaml "$T/nine.yaml"    true  ""                   "new_failures: 000000012"
diff_yaml "$T/huge.yaml"    true  ""                   "new_failures: $(printf '9%.0s' $(seq 1 5000))"
diff_yaml "$T/unknown.yaml" false "no-such-cause"      "new_failures: 0"

out="$(python3 "$V" --emit-args --differential "$T/regress.yaml")"; rc=$?
assert_eq "$rc" "0" "--emit-args 회귀 픽스처 — exit 0"
assert_eq "$out" "qg-verdict-args: --new-failures 1 --defect" "회귀가 있으면 새 실패 수와 --defect 한 줄"
out="$(python3 "$V" --emit-args --differential "$T/nine.yaml")"
assert_eq "$out" "qg-verdict-args: --new-failures 12 --defect" "아홉 자리 값은 받고 정수로 다시 쓴다(앞 0 제거)"
out="$(python3 "$V" --emit-args --differential "$T/degrade.yaml")"
assert_eq "$out" "qg-verdict-args: --new-failures 0-partial --reason silent-drop --reason granularity-smear" \
  "degrade 원인은 판정 어휘의 --reason 으로, REASONS 순서로"
out="$(python3 "$V" --emit-args --differential "$T/both.yaml" --reason kill-switch --reason kill-switch)"
assert_eq "$out" "qg-verdict-args: --new-failures 2-partial --defect --reason kill-switch --reason baseline-unrunnable" \
  "주어진 사유와 차등 사유를 합치되 중복 없이 REASONS 순서로"
out="$(python3 "$V" --emit-args --reason kill-switch)"; rc=$?
assert_eq "$rc" "0" "--emit-args --reason kill-switch — exit 0"
assert_eq "$out" "qg-verdict-args: --new-failures unmeasured --reason kill-switch" "차등을 안 돌렸으면 재지 않음과 주어진 사유"
out="$(python3 "$V" --emit-args --reason merge-conflict --reason kill-switch)"
assert_eq "$out" "qg-verdict-args: --new-failures unmeasured --reason kill-switch --reason merge-conflict" \
  "사유는 준 순서가 아니라 REASONS 순서로"
out="$(python3 "$V" --emit-args 2>/dev/null)"; rc=$?
assert_eq "$rc" "2" "사유도 차등도 없으면 exit 2"
assert_eq "$out" "" "사유도 차등도 없으면 줄을 내지 않는다"
raw="$(python3 "$V" --emit-args --differential "$T/regress.yaml"; printf x)"
assert_eq "$raw" "$(printf 'qg-verdict-args: --new-failures 1 --defect\nx')" "줄은 개행 하나로 끝나고 그 밖에 아무것도 없다"

# 결과 파일이 있어도 하나도 못 쟀으면 재지 않은 것이고, 일부만 쟀으면 수 뒤에 표시가 붙는다.
PA="$(per_adapter 0 0 1 0)" diff_yaml "$T/nothing.yaml" false "silent-drop" "new_failures: 0"
PA="$(per_adapter 0 0 0 1)" diff_yaml "$T/baseline.yaml" false "baseline-unrunnable" "new_failures: 0"
PA="per_adapter: []" diff_yaml "$T/noadapter.yaml" false "no-adapters" "new_failures: 0"
PA="$(per_adapter 3 0 0 0)" diff_yaml "$T/error.yaml" false "error-axis" "new_failures: 0"
PA="$(per_adapter 0 0 0 0 3)" diff_yaml "$T/all-error.yaml" false "error-axis" "new_failures: 0"
PA="$(per_adapter 3 0 0 0)" diff_yaml "$T/unclaimed.yaml" false "silent-drop" "new_failures: 0"
PA="$(per_adapter 0 0 0 0)" diff_yaml "$T/zero-closed.yaml" false "" "new_failures: 0"
PA="$(per_adapter 0 0 1 0)" diff_yaml "$T/zero-counted.yaml" false "silent-drop" "new_failures: 1"
PA="$(per_adapter x 0 0 0)" diff_yaml "$T/count-word.yaml" false "silent-drop" "new_failures: 0"
while IFS='|' read -r f want label; do
  assert_eq "$(python3 "$V" --emit-args --differential "$T/$f.yaml" 2>/dev/null)" "qg-verdict-args: $want" "$label"
done <<'CASES'
nothing|--new-failures unmeasured --reason silent-drop|고른 테스트가 하나도 돌지 못했으면 재지 않음
baseline|--new-failures unmeasured --reason baseline-unrunnable|기준선이 하나도 돌지 못했으면 재지 않음
noadapter|--new-failures unmeasured --reason scope-empty|어댑터가 없으면 재지 않음
error|--new-failures 0-partial --reason error-axis|오류로 끝난 테스트가 있으면 표시가 붙는다
all-error|--new-failures 0-partial --reason error-axis|모두 오류로 끝난 실행(pre_existing 에만 세어진다)도 표시가 붙는다
unclaimed|--new-failures 0-partial --reason silent-drop|맡을 러너가 없는 파일이 섞였으면 표시가 붙는다
CASES

for bad in "$L" "--prior $T/regress.yaml" "$L --e2e pass" "--review-blocked" "--angle-absent" "--defect"; do
  # shellcheck disable=SC2086
  out="$(python3 "$V" --emit-args $bad 2>/dev/null)"; rc=$?
  assert_eq "$rc" "2" "--emit-args 는 $bad 와 함께 쓰지 않는다 — exit 2"
  assert_eq "$out" "" "exit 2 면 stdout 이 비어 있다 ($bad)"
done
for f in twice none word neg plus under space dash ten huge unknown zero-closed zero-counted count-word; do
  out="$(python3 "$V" --emit-args --differential "$T/$f.yaml" 2>/dev/null)"; rc=$?
  assert_eq "$rc" "4" "--emit-args 차등 산출물 이상($f) — exit 4"
  assert_eq "$out" "" "exit 4 면 stdout 이 비어 있다 ($f)"
done
# 값 모양 검사가 문지기다 — 정수 변환의 예외 처리에 기대지 않는다.
for f in word neg plus under space dash ten huge; do
  err="$(python3 "$V" --emit-args --differential "$T/$f.yaml" 2>&1 >/dev/null)"
  assert_contains "$err" "아홉 자리 이하의 정수가 아니다" "값 모양 검사가 막는다 ($f)"
done
out="$(python3 "$V" --emit-args --reason no-such-reason 2>/dev/null)"; rc=$?
assert_eq "$rc" "4" "열거 밖 사유는 exit 4"
assert_eq "$out" "" "열거 밖 사유면 줄을 내지 않는다"

# 배열 자리에 글자 그대로 붙여도 같은 낱말이 되려면 모든 낱말이 따옴표 없이 안전해야 한다.
bad_tok=""; n_tok=0
for f in regress degrade both; do
  line="$(python3 "$V" --emit-args --differential "$T/$f.yaml" --reason kill-switch)"
  for tok in ${line#qg-verdict-args: }; do
    n_tok=$((n_tok+1))
    printf '%s' "$tok" | grep -Eq '^[A-Za-z0-9-]+$' || bad_tok="$bad_tok $tok"
  done
done
assert_eq "$n_tok" "20" "낱말 검사가 세 줄의 낱말 20개를 모두 봤다 (비어서 통과하지 않는다)"
reasons_unsafe="$(python3 -I -c 'import re, sys; sys.path.insert(0, sys.argv[1]); import verdict
print(" ".join(r for r in verdict.REASONS if not re.fullmatch(r"[a-z0-9-]+", r)))' "$SCRIPT_DIR/../scripts")"
assert_eq "$bad_tok" "" "인자 줄의 낱말은 모두 따옴표가 필요 없는 글자다"
assert_eq "$reasons_unsafe" "" "REASONS 의 모든 사유가 따옴표 없이 쓸 수 있는 낱말이다"

# 왕복 — 낸 인자를 판정 줄 호출에 붙인 결과가 지금 경로(--differential 직접)와 같다.
while read -r f k; do
  line="$(python3 "$V" --emit-args --differential "$T/$f.yaml")"
  read -r -a D_ARGS <<< "${line#qg-verdict-args: }"
  via="$(python3 "$V" ${D_ARGS[@]+"${D_ARGS[@]}"} --line --blocking 0 --optional 0 --sha abc1234 --e2e '안 함')"; rc=$?
  assert_eq "$rc" "0" "왕복($f) — 인자 줄 경로 exit 0"
  direct="$(python3 "$V" --differential "$T/$f.yaml" --line --blocking 0 --optional 0 --new-failures "$k" \
    --sha abc1234 --e2e '안 함')"
  assert_eq "$via" "$direct" "왕복($f) — 판정 출력과 판정 줄이 --differential 직접 경로와 같다"
done <<'CASES'
regress 1
degrade 0-partial
both 2-partial
CASES
rm -rf "$T"

# ── 판정 줄의 「차등 새 실패」 칸 — 잰 수 · 일부만 잰 수 · 안 잼 ─────────────────────
line() { python3 "$V" --line --blocking 1 --optional 0 --sha abc1234 "$@" 2>/dev/null | tail -n 1; }
assert_eq "$(line --new-failures unmeasured --reason trivia)" "qg: not-certified (trivia) · 막는 지적 1 · 선택 0 · 차등 새 실패 안 잼 · abc1234" "재지 않았으면 안 잼"
assert_eq "$(line --new-failures 0-partial --reason silent-drop --defect)" "qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 0(확인 못 한 것 있음) · abc1234" "다른 까닭으로 defect 여도 표시가 남는다"
assert_eq "$(line --new-failures 3 --defect)" "qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 3 · abc1234" "모두 쟀으면 지금과 같다"
for bad in "unmeasured --reason angle-absent" "0-partial --defect" "0-part --reason trivia" "partial --reason trivia" "-1-partial --reason trivia"; do
  # shellcheck disable=SC2086
  python3 "$V" --line --blocking 1 --optional 0 --sha abc1234 --new-failures=$bad >/dev/null 2>&1
  assert_eq "$?" "4" "--line 은 $bad 를 거절한다"
done
python3 "$V" --line --blocking 1 --optional 0 --sha abc1234 --reason trivia >/dev/null 2>&1
assert_eq "$?" "2" "값이 빠지면 지금처럼 2"

# ── 판정 줄에서 빠진 두 칸은 이름을 짚어 거절한다(rc 와 사유를 함께) ─────────────────────
case_removed_args_are_usage_errors() {
  local base="--line --blocking 0 --optional 0 --new-failures 0 --sha abc1234" err rc
  # shellcheck disable=SC2086
  err="$(python3 "$V" $base --excluded 0 2>&1 >/dev/null)"; rc=$?
  assert_eq "$rc" "2" "--excluded 는 exit 2"
  assert_contains "$err" "verdict.py: --excluded 는 받지 않는다 — 판정 줄에 제외 패치 칸이 없다" "--excluded 의 사유가 stderr 에 있다"
  # shellcheck disable=SC2086
  err="$(python3 "$V" $base --iter 1 2>&1 >/dev/null)"; rc=$?
  assert_eq "$rc" "2" "--iter 는 exit 2"
  assert_contains "$err" "verdict.py: --iter 는 받지 않는다 — 판정 줄에 반복 번호 칸이 없다" "--iter 의 사유가 stderr 에 있다"
  # shellcheck disable=SC2086
  err="$(python3 "$V" $base --iter=1 2>&1 >/dev/null)"; rc=$?
  assert_eq "$rc" "2" "--iter=1 꼴도 exit 2"
  assert_contains "$err" "--iter 는 받지 않는다" "--iter=1 꼴도 같은 사유다"
  # shellcheck disable=SC2086
  python3 "$V" $base >/dev/null 2>&1
  assert_eq "$?" "0" "두 인자 없이 부르면 exit 0(양성 짝)"
}
case_removed_args_are_usage_errors

# e2e 칸의 `무효` — 닫힌 열거 안의 값이라 판정 줄에 그대로 실린다.
out="$(python3 "$V" --line --blocking 0 --optional 0 --new-failures 0 --sha abc1234 --e2e '무효')"; rc=$?
assert_eq "$rc" "0" "--e2e 무효 는 exit 0"
assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "qg: not-certified (e2e-unconfirmed) · 막는 지적 0 · 선택 0 · 차등 새 실패 0 · e2e 무효 · abc1234" \
  "e2e 무효 는 e2e 칸에 실린다"

finish
