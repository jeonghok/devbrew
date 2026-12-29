#!/usr/bin/env bash
# test_e2e_docs.sh — e2e 걸음의 배선 문면(quality-pipeline SKILL.md · references/e2e.md · state-file-format.md).
#
# 문면 락은 「있다」만 재면 뒤에 부정을 붙여도 통과한다. 그래서 위치(절 순서) · 옛 문장의 부재를 함께 재고, 행동을
# 정하는 줄은 고정 문자열 전체로, 그 밖의 표 행 · 문장은 뜻 낱말로 잰다. 부재 단언에는 같은 자리의 양성 짝을 둔다.
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
ROOT="$(cd -- "$PLUGIN_ROOT/../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
BODY="$PLUGIN_ROOT/skills/quality-pipeline/SKILL.md"
. "$SCRIPT_DIR/lib/reconstruct-skill.sh"
SKILL="$(reconstruct_skill_md "$BODY")" || { echo "FAIL: 본문과 단계 파일을 되붙이지 못했다 — 아래 확인이 공허하다"; exit 1; }
MOVED_TEXT="$(moved_text)" || { echo "FAIL: 펜스에서 옮긴 스크립트를 읽지 못했다 — 아래 확인이 공허하다"; exit 1; }
trap 'rm -f "$SKILL"' EXIT
REF="$PLUGIN_ROOT/references/e2e.md"
STATE_FMT="$PLUGIN_ROOT/skills/quality-pipeline/references/state-file-format.md"
RVS="$PLUGIN_ROOT/scripts/run_verdict.sh"
START="$PLUGIN_ROOT/scripts/run_start.sh"   # P2 펜스가 부르는 준비

line_of() { grep -n -x -F -- "$1" "$2" | head -n 1 | cut -d: -f1; }

section() {   # section <file> <정확한 제목 줄> — 그 제목부터 다음 같은 깊이 제목 앞까지
  awk -v h="$2" '
    $0 == h { on = 1; depth = index(h, " "); print; next }
    on && /^#+ / { d = index($0, " "); if (d <= depth) exit }
    on { print }' "$1"
}

walk_section() {   # e2e 단계의 글 — 본문의 `## e2e` 와 걷기의 차례(E0–E5). e2e.md 의 판단 규칙 절은 넣지 않는다: 넣으면 차례에서 빠진 글을 그 절이 대신 채운다
  section "$BODY" "## e2e"; section "$REF" "## 걷기의 차례 — E0~E5"
}

nline_in() {  # nline_in <text> <고정 문자열> — 그 문자열이 처음 나오는 줄 번호(없으면 빈 값)
  printf '%s\n' "$1" | grep -n -F -- "$2" | head -n 1 | cut -d: -f1
}

case_K8_e2e_section_sits_between_differential_and_final() {
  local f e v
  f=$(line_of "## Differential test" "$SKILL"); e=$(line_of "## e2e" "$SKILL"); v=$(line_of "## Final verdict" "$SKILL")
  if [ -n "$f" ] && [ -n "$e" ] && [ -n "$v" ] && [ "$f" -lt "$e" ] && [ "$e" -lt "$v" ]; then
    ok "## e2e 가 ## Differential test 와 ## Final verdict 사이에 있다"
  else
    no "절 순서가 틀렸다 (Differential test=$f e2e=$e Final verdict=$v)"
  fi
}

case_reference_is_read_from_the_e2e_section() {
  local s; s=$(section "$BODY" "## e2e")
  assert_eq "$(printf '%s\n' "$s" | grep -c -x -F 'Read ${CLAUDE_PLUGIN_ROOT}/references/e2e.md')" "1" \
    "## e2e 절이 references/e2e.md 를 정확히 한 번 Read 한다"
  [ -f "$REF" ] && ok "references/e2e.md 가 있다" || no "references/e2e.md 가 없다"
}

case_X5_boot_is_chained_after_fingerprint() {
  local s; s=$(walk_section)
  assert_contains "$s" '"$QG/scripts/e2e-state.sh" fingerprint --out "$D/e2e-before.txt" && "$QG/scripts/e2e-state.sh" boot --dir "$D"' \
    "X5: 부팅은 지문 뒤에 && 로만 이어진다(kill switch 의 exit 3 이 부팅을 막는다)"
  assert_contains "$s" '"$QG/scripts/e2e-state.sh" fingerprint --out "$D/e2e-gate.txt"; echo "e2e-gate rc=$?"' \
    "질문 전에 지문으로 kill switch 를 잰다"
}

case_X4_stop_runs_before_and_after_walk() {
  local s; s=$(walk_section)
  assert_eq "$(printf '%s\n' "$s" | grep -c -F '"$QG/scripts/e2e-state.sh" stop --dir "$D"')" "2" \
    "X4: 걷기 앞(남은 앱) · 뒤(E3) 두 자리에서 stop 을 부른다"
}

case_I1_cli_direct_walk_is_gated_by_the_fingerprint_rc() {
  # CLI 직접 실행은 걷기 자체가 리뷰 대상 코드의 실행이다 — 지문 rc 가 그 앞의 코드 게이트다(X5).
  local s; s=$(walk_section)
  assert_eq "$(printf '%s\n' "$s" | grep -cxF -- '"$QG/scripts/e2e-state.sh" fingerprint --out "$D/e2e-before.txt"; echo "before rc=$?"')" "1" \
    "CLI 직접 실행 경로가 지문을 재고 그 rc 를 낸다"
  assert_eq "$(printf '%s\n' "$s" | grep -cxF -- '- `before rc=0` — E2 로 간다.')" "1" "걷기는 before rc=0 에서만 간다"
  assert_eq "$(printf '%s\n' "$s" | grep -cxF -- '- `before rc=3` — kill switch 다. CLI 명령을 하나도 실행하지 않고 e2e 칸을 `꺼짐(kill switch)` 로 두고 E6 을 돈 뒤 `## Final verdict` 로 간다. 여러 시나리오면 E4 의 「여러 시나리오」 규칙대로 앞 걷기의 `fail` · `무효` · `미확인` 이 남는다.')" "1" \
    "before rc=3 이면 CLI 명령을 실행하지 않고 꺼짐(kill switch)"
  assert_eq "$(printf '%s\n' "$s" | grep -cxF -- '- `before rc` 가 그 밖의 0 아닌 값 — 걷지 않는다. stderr 사유를 공시하고 판정안 `미확인(지문 실패)` 로 E3 를 건너뛰고 E4 로 간다.')" "1" \
    "그 밖의 rc 면 걷지 않고 미확인(지문 실패)"
  assert_not_contains "$s" '만 돌리고 E2 로 간다' "rc 를 보지 않고 E2 로 가는 옛 문장이 없다"
}

case_I1_each_walk_starts_without_the_previous_walks_files() {
  # 같은 실행의 뒤 걷기(다시 걷기 · 다음 시나리오)가 앞 걷기의 증거표로 판정안을 내지 않는다.
  # 지문을 재는 E1 펜스(부팅 · CLI 직접 실행) 각각에서 지우는 줄이 지문 줄보다 앞이다.
  local s res
  s=$(walk_section)
  res=$(printf '%s\n' "$s" | awk '
    /^```bash$/ { inf = 1; rm = 0; fp = 0; n = 0; next }
    inf && /^```$/ { inf = 0; if (fp) { total++; if (rm && rm < fp) good++ } next }
    inf { n++
          if ($0 == "rm -f \"$D/e2e-evidence.tsv\" \"$D/e2e-after.txt\" \"$D/e2e-before.txt\"") rm = n
          if (index($0, "\"$QG/scripts/e2e-state.sh\" fingerprint --out \"$D/e2e-before.txt\"") == 1 && !fp) fp = n }
    END { printf "%d/%d\n", good, total }')
  assert_eq "$res" "2/2" "E1 펜스 둘 다 지문 앞에서 앞 걷기의 증거표 · 지문 파일을 지운다"
  assert_not_grep "$s" '^rm -f .*e2e-(app\.pgid|record\.md|flip\.md)' "걷기 펜스가 pgid · 기록 · 뒤집기 파일은 지우지 않는다"
}

case_I2_cli_direct_approval_lists_the_command_lines() {
  assert_eq "$(grep -cxF -- '- CLI 직접 실행 시나리오의 `description` 은 부팅 명령 자리에 실행할 CLI 명령 줄을 전부 글자 그대로 담는다. 고르면 그 줄들만 실행을 승인한다.' "$REF")" "1" \
    "CLI 직접 실행 시나리오의 질문이 실행할 명령 줄을 보이고, 고르면 그 줄들만 승인한다(줄 전체)"
  local s; s=$(walk_section)
  assert_contains "$s" '승인된 CLI 명령 줄만 글자 그대로 실행한다. 그 밖에 리뷰 대상 코드를 실행하는 명령은 돌리지 않는다.' \
    "SKILL 의 CLI 직접 실행 경로는 승인된 줄만 실행한다"
}

case_M3_M5_M8_e1_e4_wording() {
  local s; s=$(walk_section)
  assert_contains "$s" '- 두 줄이 없고 `boot rc=5` — 부팅이 실패한 뒤 boot 자신의 정리(stop)도 실패했다.' "boot rc=5 갈래가 있다"
  assert_contains "$s" '남은 앱은 사람이 직접 내려야 한다고 알린다(기록 `e2e-app.pgid` 는 남는다).' "rc=5 는 남은 앱을 사람에게 알린다"
  assert_contains "$s" '호출의 timeout 은 부팅 상한보다 길게 준다: 기본이면 150000 ms, `DEVBREW_QUALITY_GATES_E2E_BOOT_TIMEOUT` 이 있으면' "E1 의 Bash 호출 timeout 이 부팅 상한보다 길다"
  assert_contains "$s" '- **다시 걷기** (pass · fail · 미확인 행) — 시나리오가 쓴 E1 펜스(부팅 펜스, CLI 직접 실행이면 E1 (CLI 직접 실행) 펜스)부터' \
    "다시 걷기가 CLI 직접 실행 펜스도 이름으로 가리킨다"
}

case_M9_preflight_stops_a_leftover_app_before_clearing() {
  local p st rm
  p=$(cat "$START")
  st=$(printf '%s\n' "$p" | grep -nxF -- '  bash "$HERE/e2e-state.sh" stop --dir "$RD"; echo "preflight-stop rc=$?"' | head -n 1 | cut -d: -f1)
  rm=$(nline_in "$p" 'rm -f "${stale[@]}"')
  if [ -n "$st" ] && [ -n "$rm" ] && [ "$st" -lt "$rm" ]; then ok "P2 가 지우기 전에 남은 앱을 내린다(rc 는 막지 않는다)"; else no "P2 의 stop 줄 위치 (stop=$st rm=$rm)"; fi
}

case_e2e_fences_guard_the_repo_root() {
  # D 를 정하는 줄은 전부 바로 앞 줄이 rev-parse 실패에 exit 1 하는 TOP 가드다.
  local s nd unguarded
  s=$(walk_section)
  nd=$(printf '%s\n' "$s" | grep -c '^D="\${TOP}/\.claude/quality-gates/<session-id>"$')
  [ "$nd" -ge 4 ] && ok "## e2e 의 D 는 TOP 에서 정한다 (${nd}곳)" || no "TOP 에서 D 를 정하는 펜스가 모자라다 (${nd}곳)"
  assert_not_contains "$s" 'D="$(git rev-parse --show-toplevel)' "rev-parse 실패를 가드하지 않는 D 대입이 없다"
  unguarded=$(printf '%s\n' "$s" | awk '/^D=/{ if (prev !~ /^TOP="\$\(git rev-parse --show-toplevel\)" \|\| \{ echo .* >&2; exit 1; \}$/) print NR } {prev=$0}')
  assert_eq "$unguarded" "" "## e2e 의 모든 D 대입 바로 앞 줄이 TOP 가드다"
}

case_walk_records_are_staged_not_appended_to_result() {
  # K-2 — 걷기 중에는 result.md 에 덧붙이지 않는다. 기록은 세션 폴더의 두 파일에 쌓고 Final verdict 가 옮긴다.
  local s; s=$(walk_section)
  assert_contains "$s" '>> "$D/e2e-record.md"' "걷기 기록은 e2e-record.md 에 쌓는다"
  assert_contains "$s" '>> "$D/e2e-flip.md"' "뒤집기 줄은 e2e-flip.md 에 쌓는다"
  assert_not_contains "$s" 'result.md"' "## e2e 절의 펜스가 result.md 를 건드리지 않는다"
}

marked() {    # marked <표지> — SKILL 의 `<!-- 표지:begin -->` 과 `<!-- 표지:end -->` 사이
  awk -v b="<!-- $1:begin -->" -v e="<!-- $1:end -->" '$0 == b {on=1; next} $0 == e {exit} on' "$SKILL"
}

case_final_verdict_goes_through_verdict_py_with_e2e() {
  # R24 · K-3 — 판정 펜스 셋(최종 · trivia · 걸러진 diff 빈 실행)은 판정 스크립트의 자기 갈래를 부르고, 숫자를 만든 직후의
  # 펜스가 낸 `qg-verdict-args:` 줄을 따옴표 heredoc 하나의 자리 줄로 넘긴다. 최종 판정 펜스는 다섯 자리(R · RR · D · S · E)를,
  # 나머지 둘은 범위 자리(S)만 넘긴다. 스크립트는 줄을 검사한 뒤 배열로 verdict.py 에 넘기고 세션 폴더를 읽지 않는다.
  local s m f ax axes mode code
  s=$(section "$SKILL" "## Final verdict")
  code=$(grep -vE '^[[:space:]]*#' "$RVS")
  for m in final-verdict trivia-verdict scope-empty-verdict; do
    f=$(marked "$m"); mode="${m%-verdict}"
    [ -n "$f" ] && ok "R24: 판정 펜스 $m 을 표지로 찾았다(아래 부재 단언이 공허하지 않다)" || no "R24: 판정 펜스 $m 이 없다"
    assert_contains "$s" "<!-- $m:begin -->" "R24: $m 표지가 ## Final verdict 안에 있다"
    case "$m" in final-verdict) axes="R RR D S E" ;; *) axes="S" ;; esac
    assert_eq "$(printf '%s\n' "$f" | grep -F '<<')" "\"\$QG/scripts/run_verdict.sh\" $mode --session \"<session-id>\" <<'QG_VERDICT_<8 hex>'" \
      "R24($m): 판정은 판정 스크립트의 $mode 갈래가 내고, 결과 줄은 따옴표 heredoc 하나로 넘긴다"
    assert_eq "$(printf '%s\n' "$f" | sed -n 's/^QG_ARGS_\([A-Z]*\) <.*>$/\1/p' | tr '\n' ' ')" "$axes " "R24($m): 자리 줄은 $axes 이고 차례가 이렇다"
    assert_eq "$(printf '%s\n' "$f" | awk '/^```bash$/{on=1;next} /^```$/{exit} on' | wc -l | tr -d ' ')" "$(( $(printf '%s\n' $axes | wc -l) + 3 ))" \
      "R24($m): 펜스는 루트 가드 · 부름 · 자리 줄 · 끝 줄뿐이다"
    assert_not_contains "$f" "QG_ARGS_X" "R24($m): 제외 결과 줄 자리가 없다(한 실행은 고치지 않는다 — 위 양성 짝)"
    assert_not_grep "$f" '--(blocking|optional|new-failures|excluded|sha) <' "R24($m): 숫자를 모델이 채우는 자리표시가 없다"
    assert_not_grep "$f" '\$\{?(RD|RV|TOP)([^A-Za-z0-9_]|$)' "R24($m): 펜스가 세션 폴더 · RV 를 부르지 않는다"
  done
  assert_contains "$code" 'python3 "$HERE/verdict.py" "${ARGS[@]}"' "R24: 판정은 verdict.py 가 낸다(양성 짝)"
  for ax in R D S E; do
    assert_contains "$code" "\"\${${ax}_ARGS[@]}\"" "R24: $ax 결과 줄은 배열 \"\${${ax}_ARGS[@]}\" 로 넘긴다"
  done
  for ax in QG_ARGS_X synth.out synth-review.out differential.yaml new_failures: excluded.md range-scope.txt --prior 'sed -n' eval '%q'; do
    assert_not_contains "$code" "$ax" "R24: 판정 스크립트가 '$ax' 를 쓰지 않는다(세션 폴더를 읽지 않는다)"
  done
  assert_not_grep "$code" '_ARGS=\( *[<q]' "R24: 결과 줄을 따옴표 없이 ( … ) 안에 붙이는 자리가 없다"
  # 이름 목록 밖의 세션 파일도 못 읽게 — 세션 폴더를 가리키는 경로는 verdict.out 하나이고, 그 경로를 부르는 곳은 지우는 자리 ·
  # 쓰는 자리 · (쓰지 못했을 때) 있는지 보는 자리 셋뿐이다. 경로 모양이 아니라 변수를 부르는 횟수를 센다.
  assert_eq "$(printf '%s\n' "$code" | grep -F '.claude')" 'VERDICT_FILE="${TOP}/.claude/quality-gates/${SID}/verdict.out"' "R24: 세션 폴더를 가리키는 줄은 verdict.out 의 경로 하나뿐이다"
  assert_eq "$(printf '%s\n' "$code" | grep -oE '\$\{?TOP([^A-Za-z0-9_]|$)' | wc -l | tr -d ' ')" "1" "R24: \$TOP 을 부르는 곳은 그 줄 하나뿐이다"
  assert_eq "$(printf '%s\n' "$code" | grep -oE '\$\{?VERDICT_FILE([^A-Za-z0-9_]|$)' | wc -l | tr -d ' ')" "3" "R24: verdict.out 을 부르는 곳은 정확히 세 곳이다"
  assert_eq "$(printf '%s\n' "$code" | grep -cF 'rm -f -- "$VERDICT_FILE"')" "1" "R24: 그 하나는 앞서 나온 판정을 지우는 자리다"
  assert_eq "$(printf '%s\n' "$code" | grep -cF "printf '%s' \"\$TEXT\" > \"\$VERDICT_FILE\"")" "1" "R24: 다른 하나는 방금 만든 판정을 쓰는 자리다"
  assert_eq "$(printf '%s\n' "$code" | grep -cF '[ -f "$VERDICT_FILE" ] ||')" "1" "R24: 나머지 하나는 쓰지 못했을 때 파일이 있는지만 보는 자리다"
  assert_not_grep "$code" '\$\{?R[DV]([^A-Za-z0-9_]|$)' "R24: 판정 스크립트가 \$RD · \$RV 를 쓰지 않는다"
  assert_contains "$code" '[ -n "$R_LINE" ] && [ -n "$D_LINE" ] ||' "R24: 최종 판정은 리뷰 · 차등 결과 줄이 없으면 멈춘다"
  assert_contains "$code" '[ -n "$E_LINE" ] || stop' "R24: 최종 판정은 e2e 결과 줄이 없으면 멈춘다(기본값 안 함 없음)"
  assert_not_contains "$code" "E_ARGS=(--e2e '안 함')" "R24: 최종 판정에 e2e 기본값이 없다"
  assert_contains "$code" "grep -Eqx 'qg-verdict-args:( --[a-z][a-z-]*( [0-9a-z][0-9a-z-]*)?)+'" "R24(final): 결과 줄의 모양을 검사한다"
  assert_contains "$code" 'pass|fail|미확인|무효|"안 함"|"걸을 것 없음"|"걸을 도구 없음"|"꺼짐(kill switch)") ;;' "R24(final): e2e 칸은 닫힌 열거로 검사한다(verdict.py 의 칸 값과 같다 — 무효 포함)"
  assert_contains "$code" '[ "$b1" -ge "$b0" ]' "R24: 되올린 뒤 줄의 막는 지적 수가 앞 줄보다 적으면 멈춘다"
  assert_contains "$code" 'trivia) WHY=(--reason trivia) ;; *) WHY=(--reason scope-empty) ;;' "trivia 갈래는 trivia, 걸러진 diff 빈 실행 갈래는 scope-empty 사유로 판정한다"
  assert_contains "$code" "ARGS=(\"\${WHY[@]}\" --line --blocking 0 --optional 0 --new-failures unmeasured \"\${S_ARGS[@]}\" --e2e '안 함')" \
    "두 갈래가 정해진 값과 범위 줄만 verdict.py 에 넘긴다 — 걷지 않은 실행의 e2e 칸은 안 함"
  assert_contains "$s" '판정값 · 사유 · 우선순위는 `verdict.py` 가 정하고, 판정 인자는 결과 줄의 글자 그대로다 (V1 · R24).' \
    "V1 · R24: 첫 문단이 새 뜻을 말한다"
  assert_not_contains "$s"$'\n'"$MOVED_TEXT" 'you do not retype the verdict, the counts' "옛 「(V1 · R24)」 문장이 없다"
}

case_K2_result_records_e2e_after_differential() {
  # K-2 — result.md 절 순서: … ## 차등 테스트 · ## e2e · ## 뒤집기 · ## 게시. 기록 펜스가 부르는 스크립트가 그 순서로 옮긴다.
  local s p d e f
  assert_contains "$(section "$SKILL" "## Final verdict")" '"$QG/scripts/run_record.sh" ' "K-2: 기록 펜스가 기록 스크립트를 부른다"
  s=$(cat "$PLUGIN_ROOT/scripts/run_record.sh")
  assert_contains "$s" 'cat "$RD/e2e-record.md"' "K-2: 기록 스크립트가 걷기 기록을 result.md 로 옮긴다"
  assert_contains "$s" 'cat "$RD/e2e-flip.md"' "K-2: 기록 스크립트가 뒤집기 줄을 result.md 로 옮긴다"
  p=$(nline_in "$s" "printf '\\n## 판정\\n\\n'")
  d=$(nline_in "$s" "printf '\\n## 차등 테스트\\n\\n'")
  e=$(nline_in "$s" "printf '\\n## e2e\\n\\n'")
  f=$(nline_in "$s" "printf '\\n## 뒤집기\\n\\n'")
  if [ -n "$p" ] && [ -n "$d" ] && [ -n "$e" ] && [ -n "$f" ] && [ "$p" -lt "$d" ] && [ "$d" -lt "$e" ] && [ "$e" -lt "$f" ]; then
    ok "K-2: 기록 스크립트가 ## 판정 · ## 차등 테스트 · ## e2e · ## 뒤집기 순서로 쓴다"
  else
    no "K-2: 기록 스크립트의 절 순서가 틀렸다 (판정=$p 차등=$d e2e=$e 뒤집기=$f)"
  fi
  local fmt_d fmt_e fmt_f fmt_g
  fmt_d=$(line_of "## 차등 테스트" "$STATE_FMT"); fmt_e=$(line_of "## e2e" "$STATE_FMT")
  fmt_f=$(line_of "## 뒤집기" "$STATE_FMT"); fmt_g=$(line_of "## 게시" "$STATE_FMT")
  if [ -n "$fmt_d" ] && [ -n "$fmt_e" ] && [ -n "$fmt_f" ] && [ -n "$fmt_g" ] \
     && [ "$fmt_d" -lt "$fmt_e" ] && [ "$fmt_e" -lt "$fmt_f" ] && [ "$fmt_f" -lt "$fmt_g" ]; then
    ok "K-2: state-file-format 의 형식이 ## 차등 테스트 · ## e2e · ## 뒤집기 · ## 게시 순서다"
  else
    no "K-2: state-file-format 의 절 순서가 틀렸다 (차등=$fmt_d e2e=$fmt_e 뒤집기=$fmt_f 게시=$fmt_g)"
  fi
}

case_preflight_clears_walk_files_but_keeps_the_pgid() {
  # 실행 단위 e2e 파일은 P2 가 지운다. 앞 실행이 남긴 앱의 pgid 파일은 지우지 않는다 — E0 의 stop 이 그것으로 앱을 내린다(X4).
  local rm_line f
  rm_line=$(grep '^  stale=(' "$START")
  for f in e2e-record.md e2e-flip.md e2e-evidence.tsv e2e-cmd.txt e2e-gate.txt e2e-before.txt e2e-after.txt; do
    assert_contains "$rm_line" "\"\$RD/$f\"" "P2 가 실행 단위 파일 $f 를 지운다"
  done
  assert_not_contains "$rm_line" 'e2e-app.pgid' "X4: P2 가 남은 앱의 pgid 파일을 지우지 않는다"
}

case_kill_switch_index_names_differential_test() {
  local s; s=$(section "$SKILL" "## kill switch")
  assert_grep "$s" 'DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1.*e2e' "kill switch 색인의 DISABLE_DIFFERENTIAL_TEST 줄이 e2e 를 말한다"
  assert_eq "$(printf '%s\n' "$s" | grep -c '^- `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1`')" "1" \
    "kill switch 색인에 DISABLE_DIFFERENTIAL_TEST 항목은 하나다(제자리 확장)"
}

case_reconstructed_skill_keeps_the_e2e_window_whole() {
  # 재구성 헬퍼(tests/lib/reconstruct-skill.sh)가 e2e.md 를 되접어도 `## e2e` 창은 다음 `## ` 앞까지 E0~E5 를 품는다.
  local out w e
  if ! out="$(reconstruct_skill_md "$BODY")"; then no "재구성 헬퍼가 실패했다"; return; fi
  w=$(awk '/^## e2e$/{f=1; print; next} f && /^## /{exit} f' "$out")
  assert_eq "$(grep -cx '# e2e — 걷기 절차' "$out")" "0" "재구성본에 e2e.md 의 # 제목이 없다"
  assert_eq "$(printf '%s\n' "$w" | grep -cx '### 1. 시나리오 만들기')" "1" "e2e.md 본문이 ## e2e 창 안에 ### 로 내려 들어갔다"
  for e in E0 E1 E2 E3 E4 E5; do
    printf '%s\n' "$w" | grep -q "^\*\*${e} " && ok "재구성본의 ## e2e 창에 ${e} 가 있다" || no "재구성본의 ## e2e 창에 ${e} 가 없다"
  done
  rm -f "$out"
}

case_X3_local_origin_rule() {
  assert_file_grep "$REF" '^- 승인된 명령이 띄운 `127\.0\.0\.1` · `localhost` origin 만 연다\.$' "X3: 로컬 origin 규칙(줄 끝까지)"
  assert_file_grep "$REF" '^- 파일 업로드 · 다운로드 저장 · 외부 계정 로그인 · 결제는 하지 않는다\.$' "X3: 업로드 금지 규칙"
}

case_AC24_more_than_three_candidates_are_disclosed() {
  local s1 q
  s1=$(section "$REF" "## 1. 시나리오 만들기"); q=$(section "$REF" "## 2. 질문")
  assert_grep "$s1" '셋을 넘으면 셋만 만들고 .*후보 수를 센다\.' "§1: 셋을 넘으면 셋만 만들고 나머지 후보 수를 센다"
  assert_grep "$q" '질문 본문에 「시나리오 후보 N개 중 셋만 만들었다 — 「기타」.*더 만든다」 를 적는다' "§2: 질문 본문에 후보 수와 더 여는 길을 싣는다"
  assert_eq "$(printf '%s\n' "$q" | grep -cxF -- '- 시나리오를 고르지 않고 「기타」 칸에 아직 만들지 않은 후보를 적으면 그 시나리오를 만들어 같은 질문을 한 번 더 띄운다(그 선택이 실행 승인이다 — 아래 시나리오 수정 갈래와 같은 한 번).')" "1" "§2: 「기타」 로 후보를 더 여는 규칙(줄 전체)"
  assert_grep "$q" '둘째 질문은 .*시나리오\(셋까지\)와 `안 한다` 만 선택지로 내고 첫 질문의 시나리오는 다시 싣지 않는다\..*N개 중 …」 줄은 다시 싣지 않는다' "§2: 둘째 질문도 선택지 넷 안이다(새 시나리오 + 안 한다만)"
  assert_grep "$q" '선택지는 넷을 넘지 않는다\.' "선택지 넷 상한 문장이 있다(양성 짝)"
}

case_AC28_e2e_scenarios_are_multi_select() {
  # 여러 시나리오를 고를 수 있고, 번호 순으로 하나씩 걷기마다 게이트, 칸은 가장 나쁜 결과.
  local q w g s
  q=$(section "$REF" "## 2. 질문"); w=$(section "$REF" "## 5. 걷기 직후 게이트"); g=$(section "$REF" "## 6. 게이트 결과 → e2e 칸")
  assert_file_grep "$REF" 'multiSelect: true' "e2e 질문은 여러 선택이다"
  assert_file_absent "$REF" '질문 하나, 단일 선택이다' "옛 단일 선택 문장이 없다"
  assert_grep "$q" '`AskUserQuestion` 질문 하나, 여러 선택\(`multiSelect: true`\)이다\.' \
    "§2 가 질문 하나 · 여러 선택이라고 말한다(옛 문장 부재의 양성 짝)"
  assert_contains "$q" '시나리오를 하나 이상 고르면 고른 시나리오만 걷는다 — 「안 한다」 · 「걸을 것 없음」을 함께 골랐어도 그렇다.' \
    "§2: 시나리오와 「안 한다」 · 「걸을 것 없음」을 함께 고르면 시나리오만 걷는다"
  assert_contains "$q" '고른 시나리오 하나하나가 그 시나리오의 부팅 명령' "§2: 승인은 고른 시나리오마다다"
  assert_contains "$q" '고르지 않은 시나리오의 명령' "§2: 고르지 않은 시나리오의 명령은 실행하지 않는다"
  assert_grep "$w" '번호 순으로 하나씩 걷는다.*E1~E5 를 돌고.*걷기마다 게이트를 띄운다.*\(선택지가 하나면 알림만\)' \
    "§5: 번호 순 · 시나리오마다 E1~E5 · 걷기마다 게이트"
  assert_contains "$w" '- fail 로 둔다 · 무효로 남긴다 · kill switch(exit 3) — 남은 시나리오를 걷지 않고 끝낸다.' "§5: fail 로 둔다 · 무효로 남긴다면 남은 시나리오를 걷지 않고 끝낸다"
  assert_contains "$w" '- 다시 걷기 — 같은 시나리오를 다시 걷는다.' "§5: 다시 걷기는 같은 시나리오를 다시 걷는다"
  assert_file_grep "$REF" 'fail` > `무효` > `미확인` > `pass`' "여러 시나리오의 e2e 칸은 가장 나쁜 결과"
  assert_contains "$g" '여러 시나리오를 걸었으면 판정 줄의 e2e 칸은 가장 나쁜 결과다 — `fail` > `무효` > `미확인` > `pass`.' \
    "§6: 가장 나쁜 결과 문장이 §6 안에 통째로 있다"
  assert_contains "$g" '뒤집은 걷기를 뒤집기 전 판정안으로 되돌려 다시 합쳤을 때 칸이 달라지면' "§6: 「사람이 뒤집음」은 뒤집기가 칸을 바꿨을 때다"
  assert_contains "$w" '뒤집기(`fail 로 뒤집기` · `pass 로 뒤집기` · 산출물 확인)는 사람에게 사유를 받는다.' "§5: 뒤집기는 사유를 받는다(양성 짝)"
  s=$(walk_section)
  assert_contains "$s" '- `e2e-gate rc=0` — 아래 1 · 2 절대로 시나리오를 만들고 질문(여러 선택)을 띄운다. 시나리오를 하나 이상 골랐으면 고른 시나리오를 번호 순으로 하나씩' \
    "e2e.md E0: rc=0 이 여러 선택 질문과 번호 순 걷기를 가리킨다"
  assert_contains "$s" '- **여러 시나리오** — ' "e2e.md E4: 여러 시나리오 갈래가 있다"
  assert_contains "$s" '「다시 걷기」면 같은 시나리오를 다시 걷는다.' "e2e.md E4: 다시 걷기는 같은 시나리오를 다시 걷는다"
  assert_not_contains "$s" '질문을 생략하고' "e2e.md E4: 루프에서 돌아와 질문 없이 다시 걷는 옛 문장이 없다(위 양성 짝)"
  # e2e 칸과 「사람이 뒤집음」은 마무리의 E6(`## e2e 결과 줄`)이 결과 줄로 낸다 — Final verdict 는 그 줄을 받는다.
  local e6; e6=$(section "$SKILL" "## e2e 결과 줄" | awk '/^\*\*E6 — /{f=1} f')
  [ -n "$e6" ] && ok "finish.md: E6 e2e 결과 줄 문단이 있다" || no "finish.md: E6 문단이 없다"
  assert_contains "$e6" '시나리오가 여럿이면 e2e 단계가 e2e 칸을 정한 걷기를 정하고,' "E6: 여러 시나리오의 「사람이 뒤집음」은 e2e.md §6 이 정한다"
  assert_contains "$e6" '그 걷기가 마지막 걷기 대신 쓰인다.' "E6: 칸을 정한 걷기가 마지막 걷기 대신 쓰인다"
  assert_contains "$e6" '앞 걷기(`e2e-flip.md` 의 앞 줄)의 뒤집기는 세지 않는다' "E6: 앞 걷기의 뒤집기는 세지 않는다"
  assert_not_contains "$(section "$SKILL" "## Final verdict"; printf '%s\n' "$MOVED_TEXT")" 'e2e-flip.md` 의 앞 줄' "Final verdict 에 뒤집기 규칙의 사본이 남지 않았다"
  # e2e 단계의 갈래 · 질문의 답이 `## Final verdict` 로 가는 문장은 모두 E6 을 거친다(E6 을 건너뛰면 판정 펜스가 e2e 줄 없이 멈춘다).
  local pre all via
  pre="$s"
  all=$(printf '%s\n' "$pre" | grep -o -F -- '`## Final verdict` 로 간다' | wc -l | tr -d ' ')
  via=$(printf '%s\n' "$pre" | grep -o -F -- 'E6 을 돈 뒤 `## Final verdict` 로 간다' | wc -l | tr -d ' ')
  [ "$all" -ge 9 ] && ok "SKILL: e2e 단계에서 Final verdict 로 가는 문장 ${all}개를 찾았다(아래 등호가 공허하지 않다)" \
    || no "SKILL: e2e 단계에서 Final verdict 로 가는 문장이 모자라다 (${all}개)"
  assert_eq "$via" "$all" "SKILL: e2e 단계에서 Final verdict 로 가는 문장은 모두 E6 을 돈 뒤 간다"
}

case_AC28_fix1_kill_switch_does_not_erase_an_earlier_walk() {
  # 뒤 시나리오가 exit 3 이면 앞 걷기의 fail · 미확인을 지우지 않는다(꺼짐은 verdict.py 에서 defect 도 사유도 아니다 — fail-open).
  local g s
  g=$(section "$REF" "## 6. 게이트 결과 → e2e 칸"); s=$(walk_section)
  assert_contains "$g" '`fail` > `무효` > `미확인` > `꺼짐(kill switch)` > `pass` 로 합친다 — 이 차례에 이미 걸은 걷기가 `fail` · `무효` · `미확인` 이면 칸은 그것이고, 아니면 `꺼짐(kill switch)` 이다.' \
    "§6: kill switch 로 끝나도 이 차례의 앞 걷기 fail · 미확인이 칸이다"
  assert_not_contains "$g" 'kill switch 로 끝났으면 칸은 `꺼짐(kill switch)` 이다.' "§6: 앞 걷기를 지우는 옛 kill switch 문장이 없다"
  assert_contains "$s" 'E1 · E3 의 kill switch 갈래(exit 3)도 이때는 칸을 바로 `꺼짐(kill switch)` 로 두지 않는다 — 이 차례에 이미 걸은 걷기가 `fail` · `무효` · `미확인` 이면 칸은 그것이다(6 절 끝).' \
    "e2e.md E4: 여러 시나리오에서 E1 · E3 의 exit 3 갈래가 앞 걷기를 지우지 않는다"
  # kill switch 갈래 줄 셋(E1 부팅 · E1 CLI · E3)이 각자 그 규칙을 가리킨다(줄 전체)
  local ptr='여러 시나리오면 E4 의 「여러 시나리오」 규칙대로 앞 걷기의 `fail` · `무효` · `미확인` 이 남는다.'
  assert_eq "$(printf '%s\n' "$s" | grep -cxF -- "- 두 줄이 없고 \`boot rc=3\` — kill switch 가 켜졌다. e2e 칸을 \`꺼짐(kill switch)\` 로 두고 E6 을 돈 뒤 \`## Final verdict\` 로 간다. $ptr")" "1" \
    "e2e.md E1 부팅: kill switch 줄이 여러 시나리오 규칙을 가리킨다"
  assert_eq "$(printf '%s\n' "$s" | grep -cxF -- "- \`before rc=3\` — kill switch 다. CLI 명령을 하나도 실행하지 않고 e2e 칸을 \`꺼짐(kill switch)\` 로 두고 E6 을 돈 뒤 \`## Final verdict\` 로 간다. $ptr")" "1" \
    "e2e.md E1 CLI: kill switch 줄이 여러 시나리오 규칙을 가리킨다"
  assert_eq "$(printf '%s\n' "$s" | grep -cxF -- "- \`after rc=3\` — 걷는 사이 kill switch 가 켜졌다. e2e 칸을 \`꺼짐(kill switch)\` 로 두고 E5 로 기록하고 E6 을 돈 뒤 \`## Final verdict\` 로 간다. $ptr")" "1" \
    "e2e.md E3: kill switch 줄이 여러 시나리오 규칙을 가리킨다"
  assert_eq "$(printf '%s\n' "$s" | grep -cF -- "$ptr")" "3" "e2e.md: 가리키는 문장은 kill switch 갈래 줄 셋에만 있다(양성 짝)"
}

case_AC28_fix2_last_walk_per_scenario_and_choice_rules() {
  local g q
  g=$(section "$REF" "## 6. 게이트 결과 → e2e 칸"); q=$(section "$REF" "## 2. 질문")
  assert_contains "$g" '시나리오마다 자기 마지막 걷기 하나만 센다 — 「다시 걷기」로 끝난 걷기는 칸을 내지 않는다.' \
    "§6: 시나리오마다 마지막 차례의 마지막 걷기만 센다"
  assert_contains "$q" '「안 한다」와 「걸을 것 없음」을 둘 다 골랐으면 `안 한다` 로 닫는다.' "§2: 둘 다 고르면 안 한다로 닫는다"
  # 줄 전체로 잰다: 뒤에 예외(「단, …」)를 붙이면 줄이 달라져 실패한다
  assert_eq "$(printf '%s\n' "$q" | grep -cxF -- '- 「기타」 칸 글은 고른 시나리오를 바꾸지 않는다. 시나리오를 하나 이상 골랐으면 고른 시나리오를 보인 명령 그대로 걷고, 「기타」 칸 글은 7 절의 기록에 메모로 적는다 — 이 실행에서 명령을 바꾸거나 더하지 않는다.')" "1" \
    "§2: 시나리오와 「기타」를 함께 고르면 시나리오를 보인 명령 그대로 걷고 「기타」는 메모 (줄 전체)"
  assert_eq "$(printf '%s\n' "$q" | grep -c '^- 「기타」 칸 글은 고른 시나리오를 바꾸지 않는다\. ')" "1" "§2: 그 「기타」 규칙 줄이 하나다(양성 짝)"
  assert_contains "$q" '- 시나리오를 고르지 않고 「기타」 칸에만 글이 있으면 시나리오 수정으로 읽는다.' "§2: 시나리오 없이 「기타」만이면 수정으로 읽는다"
  assert_contains "$q" '두 번째에도 시나리오 없이 「기타」 면 `안 한다` 로 닫는다.' "§2: 두 번째 「기타」 닫기는 시나리오가 없을 때만"
  assert_not_contains "$q" '「기타」 로 받은 답은 시나리오 수정으로 읽는다.' "§2: 고른 시나리오가 있어도 「기타」를 수정으로 읽던 옛 문장이 없다"
}

case_gate_rows_one_pass() {
  # 걷기 직후 게이트는 한 번 지나고 끝난다: 5 절 표의 네 행 · 6 절의 fail · 무효 행이 제 선택지 낱말을 갖고,
  # 고치기 반복 장치의 낱말이 `## e2e` 와 e2e.md 전체에 없다(부재 락은 양성 짝이 있어야 의미가 있다).
  local w g s tok n
  w=$(section "$REF" "## 5. 걷기 직후 게이트"); g=$(section "$REF" "## 6. 게이트 결과 → e2e 칸"); s=$(walk_section)
  assert_grep "$w" '^\| pass \|.*승인.*fail 로 뒤집기.*다시 걷기' "§5: pass 행"
  assert_grep "$w" '^\| fail \|.*fail 로 둔다.*pass 로 뒤집기.*다시 걷기' "§5: fail 행"
  assert_grep "$w" '^\| 미확인[^|]*\|.*다시 걷기.*fail 로 뒤집기.*그대로 둠' "§5: 미확인 행"
  assert_grep "$w" '^\| 무효[^|]*\|.*무효로 남긴다.*산출물임을 확인하고 판정안 유지' "§5: 무효 행"
  assert_grep "$g" '^\| fail 로 둔다 \|.*`fail`.*아니오' "§6: fail 로 둔다 행"
  assert_grep "$g" '^\| 무효로 남긴다 \|.*`무효`.*아니오' "§6: 무효로 남긴다 행"
  assert_contains "$s" '- **fail 로 둔다** (fail 행) — E6 을 돈 뒤 `## Final verdict` 로 간다. e2e 칸은 `fail` 이다.' "e2e.md E4: fail 로 둔다 불릿"
  assert_contains "$s" '- **무효로 남긴다** (무효 행) — E6 을 돈 뒤 `## Final verdict` 로 간다. e2e 칸은 `무효` 이다.' "e2e.md E4: 무효로 남긴다 불릿"
  assert_contains "$g" '걷는 사이 코드가 바뀐 걷기가 하나라도 있으면 칸은 `무효` 다(`fail` 이 있으면 `fail`).' "§6: 무효 걷기가 있으면 합친 칸은 무효다(fail 이 이긴다)"
  assert_not_contains "$g" '`무효` 와 괄호 사유가 붙은' "§6: 무효를 미확인으로 접던 옛 문장이 없다(위 양성 짝)"
  for tok in '고치고 다시 돌기' '리뷰·테스트부터 다시' '한 번 더 돌기' '멈추기' 'Fix-loop' 'Retry' 'iteration' 'aborted' 'skipped: aborted'; do
    assert_eq "$(printf '%s\n' "$s" | grep -cF -- "$tok")" "0" "e2e 단계의 글에 '$tok' 이 없다"
    assert_eq "$(grep -cF -- "$tok" "$REF")" "0" "e2e.md 에 '$tok' 이 없다"
  done
  assert_eq "$(printf '%s\n' "$s" | grep -cE '(^|[^A-Za-z])CAP([^A-Za-z]|$)')" "0" "e2e 단계의 글에 'CAP' 이 없다"
  assert_eq "$(grep -cE '(^|[^A-Za-z])CAP([^A-Za-z]|$)' "$REF")" "0" "e2e.md 에 'CAP' 이 없다"
}

case_invalid_single_option_no_question() {
  # 무효 걷기에서 바뀐 경로에 소스 파일이 있어 선택지가 하나만 남으면 질문 창 없이 알리고
  # 「무효로 남긴다」 의 길로 간다. 걷기의 차례(E4)와 5 절이 같은 말을 한다.
  # 둘이 남는 경우의 표 행은 case_gate_rows_one_pass 가 행마다 선택지 낱말로 잰다.
  local w s t name notice notice_w notice_s rec
  w=$(section "$REF" "## 5. 걷기 직후 게이트"); s=$(section "$REF" "## 걷기의 차례 — E0~E5")
  notice_w='걷는 사이 소스 파일이 바뀌었다는 것과 그 경로(많으면 처음 몇 개와 수), 이 걷기는 무효로 남긴다는 것을 알린 뒤'
  notice_s='걷는 사이 소스 파일이 바뀌어 이 걷기를 무효로 남긴다는 것과 바뀐 경로(많으면 처음 몇 개와 수)를 알리고'
  rec='`질문 없이 무효 — 소스 파일이 바뀜`'
  for name in w s; do
    if [ "$name" = w ]; then t="$w"; notice="$notice_w"; else t="$s"; notice="$notice_s"; fi
    assert_eq "$(tr -s '\n ' ' ' <<< "$t" | grep -oF -- "$notice" | grep -c .)" "1" "무효 걷기에서 알릴 내용이 한 번 있다($name)"
    assert_eq "$(printf '%s\n' "$t" | grep -cF -- "$rec")" "1" "걷기 기록 글 「질문 없이 무효 — 소스 파일이 바뀜」 이 한 번 있다($name)"
    assert_contains "$t" '질문 창을 띄우지 않는다' "선택지가 하나면 질문 창을 띄우지 않는다($name)"
    assert_contains "$t" '「사람이 뒤집음」 으로 적지 않는다.' "질문 없는 무효를 「사람이 뒤집음」 으로 적지 않는다($name)"
  done
  assert_eq "$(tr -s '\n ' ' ' < "$REF" | grep -oF -- "$notice_w" | grep -c .)" "1" "e2e.md 전체에 알릴 내용이 한 번뿐이다(5 절)"
  assert_eq "$(grep -cF -- "$notice_s" "$SKILL")" "1" "SKILL 전체에 알릴 내용이 한 번뿐이다(걷기의 차례)"
}

case_walk_approval_question_has_no_recommendation() {
  local s line='추천을 달지 않는다 — 고르는 것이 곧 이 컴퓨터에서 명령을 실행해도 된다는 승인이다.'
  s=$(section "$REF" "## 2. 질문")
  assert_eq "$(grep -cF -- "$line" "$REF")" "1" "e2e 실행 승인 질문: 추천을 달지 않는다는 문장이 e2e.md 에 글자 그대로 한 번 있다"
  assert_eq "$(printf '%s\n' "$s" | grep -cF -- "$line")" "1" "e2e 실행 승인 질문: 그 문장이 ## 2. 질문 절 안에 있다"
  assert_not_contains "$s" '(권장)' "e2e 실행 승인 질문: ## 2. 질문 절에 「(권장)」 꼬리가 없다"
  assert_not_contains "$s" '(Recommended)' "e2e 실행 승인 질문: ## 2. 질문 절에 「(Recommended)」 꼬리가 없다"
}

for c in $(declare -F | awk '{print $3}' | grep '^case_'); do
  note "── $c"
  "$c"
done
finish
