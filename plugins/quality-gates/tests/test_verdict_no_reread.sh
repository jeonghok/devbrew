#!/usr/bin/env bash
# test_verdict_no_reread.sh — 최종 판정은 기계가 낸 결과 줄로만 정해진다(설계 §7 · AC17 · AC18 · R24).
#
# 판정 스크립트(run_verdict.sh 의 세 갈래 — 최종 · trivia · 걸러진 diff 빈 실행)는 세션 폴더를 읽지 않는다. 판정 인자는
# 숫자를 만든 직후의 펜스가 낸 `qg-verdict-args:` 줄이고, 판정 펜스는 그 줄을 따옴표 heredoc 의 자리 줄로 넘긴다.
# 차등 테스트 · e2e 대역이 판정 전에 세션 폴더의 파일을 지우거나 고쳐도 판정 줄은 받은 줄의 값이어야 한다.
# 펜스는 SKILL.md 에서 표지로 뽑아 bash 와 zsh(있으면) 양쪽에서 돌린다 — Bash 도구의 셸은 zsh 다. 자리 이름이 틀린 입력과
# 파일을 쓰지 못하는 경우는 스크립트를 바로 부른다(rv).
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
ROOT="$(cd -- "$PLUGIN_ROOT/../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
. "$PLUGIN_ROOT/tests/lib/recritic_fixture.sh"
export PYTHONDONTWRITEBYTECODE=1
BODY="$PLUGIN_ROOT/skills/quality-pipeline/SKILL.md"
. "$PLUGIN_ROOT/tests/lib/reconstruct-skill.sh"
SKILL="$(reconstruct_skill_md "$BODY" differential-test.md)" || { echo "FAIL: 본문과 단계 파일을 되붙이지 못했다 — 아래 확인이 공허하다"; exit 1; }
MOVED_TEXT="$(moved_text)" || { echo "FAIL: 펜스에서 옮긴 스크립트를 읽지 못했다 — 아래 확인이 공허하다"; exit 1; }
REF="$PLUGIN_ROOT/skills/quality-pipeline/references/differential-test.md"
README="$PLUGIN_ROOT/README.md"
V="$PLUGIN_ROOT/scripts/verdict.py"
RVS="$PLUGIN_ROOT/scripts/run_verdict.sh"
AXIS="$PLUGIN_ROOT/scripts/differential_axis.sh"
NOT_RANGE="범위 아님"
FENCE_PY="$PLUGIN_ROOT/tests/lib/verdict_fence.py"
SHELLS="bash"
if command -v zsh >/dev/null 2>&1; then SHELLS="bash zsh"; else echo "  SKIP: 판정 펜스(zsh) — zsh 가 없다"; fi

T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")"; [ -n "$T" ] && [ -d "$T" ] || { echo "mktemp 실패" >&2; exit 1; }
T="$(cd "$T" && pwd -P)" || exit 1
trap 'rm -f "$SKILL"; rm -rf "$T"' EXIT
SID="noreread01"
R="$T/r"
git init -q -b trunk "$R" && git -C "$R" -c user.email=t@t -c user.name=t -c commit.gpgsign=false commit -q --allow-empty -m init
RD="$R/.claude/quality-gates/$SID"; RV="$T/rv"; mkdir -p "$RD" "$RV"
HEADSHA="$(git -C "$R" rev-parse --short HEAD)"
# 범위 리뷰의 끝 커밋 — 체크아웃한 커밋(HEADSHA)과 다르다
ENDSHA="$(git -C "$R" rev-parse --short "$(git -C "$R" -c user.email=t@t -c user.name=t -c commit.gpgsign=false commit-tree -p HEAD -m end 'HEAD^{tree}')")"
RANGE_LINE="qg-verdict-args: --sha $ENDSHA"

# 펜스 뽑기 — stdin 의 글에서 본문에 needle 이 든 첫 ```bash 펜스(들여쓰기를 걷어 낸 본문).
IFS= read -r -d '' PY_FENCE <<'PY' || true
import sys, textwrap
lines = sys.stdin.read().splitlines()
needle = sys.argv[1]
i = 0
while i < len(lines):
    if lines[i].strip() == "```bash":
        j = i + 1
        body = []
        while j < len(lines) and lines[j].strip() != "```":
            body.append(lines[j]); j += 1
        text = textwrap.dedent("\n".join(body))
        if needle in text:
            print(text); break
        i = j + 1
    else:
        i += 1
PY
fence_with() { python3 -I -X utf8 -c "$PY_FENCE" "$1"; }
section() { awk -v h="$2" '$0 == h {on=1; print; next} on && /^## /{exit} on' "$1"; }

# run_verdict <셸> <표지> [이름=값 …] — 판정 펜스를 채워 R 에서 돌린다. OUT · ERR · RC · LINE 을 채운다.
run_verdict() {
  local sh="$1" marker="$2"; shift 2
  rm -f "$RD/verdict.out" "$T/fence.sh"
  [ "$marker" = final-verdict ] && set -- "QG_ARGS_RR=되올림 없음" "$@"
  if ! python3 -I "$FENCE_PY" "$SKILL" "$marker" "$T/fence.sh" "<session-id>=$SID" "$@" 2>"$T/fill.err"; then
    OUT=""; ERR="$(cat "$T/fill.err")"; RC=99; LINE=""; return
  fi
  OUT="$(cd "$R" && CLAUDE_PLUGIN_ROOT="$PLUGIN_ROOT" "$sh" "$T/fence.sh" 2>"$T/fence.err")"; RC=$?
  ERR="$(cat "$T/fence.err")"
  LINE="$(tail -n 1 "$RD/verdict.out" 2>/dev/null)"
}

# rv <갈래> <표준 입력> — 판정 스크립트를 CWD(기본 R)에서 바로 부른다. OUT · ERR · RC 를 채운다. verdict.out 은 지우지 않는다.
CWD="$R"
rv() {
  printf '%s' "${2:+$2$'\n'}" > "$T/stdin.txt"
  OUT="$(cd "$CWD" && bash "$RVS" "$1" --session "$SID" < "$T/stdin.txt" 2>"$T/rv.err")"; RC=$?
  ERR="$(cat "$T/rv.err")"
}
# final_in [범위 값] — 최종 갈래의 정상 입력. 범위 값의 기본은 「범위 아님」 이다.
final_in() {
  printf 'QG_ARGS_R %s\nQG_ARGS_RR 되올림 없음\nQG_ARGS_D %s\nQG_ARGS_S %s\nQG_ARGS_E %s\n' "$R_LINE" "$D_LINE" "${1-$NOT_RANGE}" "$E_OK"
}

# ── 픽스처: 숫자를 만든 직후의 펜스가 낸 두 줄 ─────────────────────────────
# (1) 리뷰 결과 줄 — 막는 지적 하나를 재비판이 확인했다(합성기 --emit-verdict --verdict-args 의 마지막 줄)
printf '%s\n' '- {agent: r, file: a.py, line: 1, severity: IMPORTANT, summary: s, proposed_fix: f}' > "$RV/findings.yaml"
rf_prep "$RV"
rf_reply "$RV" 'verdicts:
  - {f: f1, verdict: confirm}'
rf_synth "$RV" --emit-verdict --verdict-args > "$RV/synth.out" 2>"$T/synth.err"
R_LINE="$(tail -n 1 "$RV/synth.out")"
assert_eq "$R_LINE" "qg-verdict-args: --blocking 1 --optional 0 --defect" "픽스처: 합성기가 리뷰 결과 줄을 냈다"
# (2) 차등 결과 줄 — D5 사본에서 verdict.py --emit-args 가 낸다
cat > "$RD/differential.yaml" <<'YAML'
adapters: [bash]
verdict_input:
  confirmed_product_defect: false
  silent_drop: false
  baseline_unrunnable: false
attribution_status: ok
degrade_causes: []
new_failures: 0
unclaimed: []
per_adapter:
  - runner: bash
    counts: {still_green: 3, new_regression: 0, pre_existing: 0, fixed: 0, new_test_green: 0, new_test_red: 0, silent_drop: 0, baseline_unrunnable: 0}
YAML
D_LINE="$(python3 "$V" --emit-args --differential "$RD/differential.yaml")"
assert_eq "$D_LINE" "qg-verdict-args: --new-failures 0" "픽스처: verdict.py --emit-args 가 차등 결과 줄을 냈다"
# (3) e2e 결과 줄 — 걷지 않은 실행도 E6 이 낸다
E_OK="qg-verdict-args: --e2e 안 함"

tamper_session() {   # 차등 테스트 · e2e 대역 — 판정 전에 세션 폴더의 판정 재료를 지우고 고친다
  rm -f "$RV/synth.out" "$RV/synth-review.out"
  printf 'adapters: [bash]\nverdict_input:\n  confirmed_product_defect: false\ndegrade_causes: []\nnew_failures: 99\n' > "$RD/differential.yaml"
  printf 'status: ok\nstart: 0000000\nend: 1111111\n' > "$RD/range-scope.txt"
}

# ── AC18 — 세션 폴더를 바꿔도 판정 줄은 받은 줄의 값이다 ─────────────────────
case_final_verdict_ignores_tampered_session() {
  local sh
  for sh in $SHELLS; do
    tamper_session
    [ ! -e "$RV/synth.out" ] && ok "[$sh] 전제: 대역이 synth.out 을 지웠다" || no "[$sh] 전제: synth.out 이 남았다"
    assert_contains "$(cat "$RD/differential.yaml")" 'new_failures: 99' "[$sh] 전제: 대역이 new_failures 를 99 로 고쳤다"
    run_verdict "$sh" final-verdict "QG_ARGS_R=$R_LINE" "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$E_OK"
    assert_eq "$RC" "0" "[$sh] 최종 판정 펜스 rc 0 (stderr: ${ERR})"
    assert_contains "$OUT" 'verdict rc=0' "[$sh] verdict.py 가 rc 0 으로 끝났다"
    assert_eq "$LINE" "qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 0 · e2e 안 함 · $HEADSHA" \
      "[$sh] 판정 줄은 받은 줄들과 기본값(지금 HEAD)이다 — 변조 값(99 · 범위 파일의 끝)이 아니다"
    assert_not_contains "$LINE" ' · 차등 새 실패 99 · ' "[$sh] 판정 줄의 차등 새 실패 칸이 변조한 99 가 아니다"
    assert_not_contains "$LINE" '1111111' "[$sh] 판정 줄의 커밋이 변조한 범위 파일의 끝이 아니다"
    assert_grep "$(cat "$RD/verdict.out" 2>/dev/null)" '^verdict: defect$' "[$sh] 판정값은 defect"
  done
}

# 양성 대조 — 펜스는 받은 자리를 실제로 쓴다(위 단언이 공허하지 않다).
case_positive_control_slots_are_used() {
  local sh
  for sh in $SHELLS; do
    run_verdict "$sh" final-verdict "QG_ARGS_R=$R_LINE" "QG_ARGS_D=qg-verdict-args: --new-failures 99" \
"QG_ARGS_S=qg-verdict-args: --sha abc1234" \
      "QG_ARGS_E=qg-verdict-args: --e2e 꺼짐(kill switch) --e2e-overridden"
    assert_eq "$RC" "0" "[$sh] 양성 대조 rc 0 (stderr: ${ERR})"
    assert_eq "$LINE" "qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 99 · e2e 꺼짐(kill switch) (사람이 뒤집음) · abc1234" \
      "[$sh] 양성 대조: 네 자리의 값이 판정 줄에 그대로 실린다"
    run_verdict "$sh" final-verdict "QG_ARGS_R=qg-verdict-args: --blocking 0 --optional 2 --reason scope-empty" \
      "QG_ARGS_D=qg-verdict-args: --new-failures 1 --defect --reason silent-drop" "QG_ARGS_S=$NOT_RANGE" \
      "QG_ARGS_E=qg-verdict-args: --e2e 미확인"
    assert_eq "$RC" "0" "[$sh] 리뷰 사유 + 차등 결함 rc 0 (stderr: ${ERR})"
    assert_grep "$(cat "$RD/verdict.out" 2>/dev/null)" '^reasons: \[scope-empty, silent-drop, e2e-unconfirmed\]$' \
      "[$sh] 리뷰 · 차등 · e2e 사유가 한 판정에 모인다"
    assert_eq "$LINE" "qg: defect · 막는 지적 0 · 선택 2 · 차등 새 실패 1 · e2e 미확인 · $HEADSHA" \
      "[$sh] 차등 결함이 판정을 defect 로 만든다"
    # 걷는 사이 코드가 바뀐 걷기(무효)도 판정 펜스가 받는다 — verdict.py 의 e2e 칸 값과 같은 열거다
    run_verdict "$sh" final-verdict "QG_ARGS_R=$R_LINE" "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=qg-verdict-args: --e2e 무효"
    assert_eq "$RC" "0" "[$sh] e2e 무효 rc 0 (stderr: ${ERR})"
    assert_contains "$LINE" ' · e2e 무효 · ' "[$sh] e2e 무효 칸이 판정 줄에 실린다"
  done
  # 판정 펜스 셋은 제외 · 반복 번호 자리를 받지 않는다 — 판정 스크립트의 자기 갈래를 부르고 heredoc 하나를 넘길 뿐이다
  local fvs m
  fvs=$(section "$SKILL" '## Final verdict')
  for m in final trivia scope-empty; do
    assert_eq "$(printf '%s\n' "$fvs" | grep -cxF "\"\$QG/scripts/run_verdict.sh\" $m --session \"<session-id>\" <<'QG_VERDICT_<8 hex>'")" "1" \
      "판정 펜스가 판정 스크립트의 $m 갈래를 부른다(양성 짝)"
  done
  # 이 절의 펜스는 판정 · 기록 · 정리 스크립트로 나갔다. differential_axis.sh 의 `--iter 1` 은 판정기에 넘기는 정당한 인자라 보지 않는다.
  assert_eq "$(printf '%s\n' "$fvs" | cat - "$RVS" "$PLUGIN_ROOT/scripts/run_record.sh" "$PLUGIN_ROOT/scripts/run_cleanup.sh" | grep -cE 'QG_ARGS_X|X_ARGS|--excluded|--iter')" "0" \
    "Final verdict 절과 그 펜스가 간 스크립트(판정 · 기록 · 정리)에 제외 · 반복 번호 자리가 없다"
}

# 차등을 다 재지 못한 두 꼴(`<수>-partial` · `unmeasured`)의 결과 줄을 최종 판정 펜스가 받아 판정 줄에 싣는다.
case_unmeasured_forms_reach_the_verdict_line() {
  local sh label d reason cell
  for sh in $SHELLS; do
    while IFS='|' read -r label d reason cell; do
      [ -n "$label" ] || continue
      run_verdict "$sh" final-verdict "QG_ARGS_R=qg-verdict-args: --blocking 0 --optional 0" "QG_ARGS_D=$d" \
        "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$E_OK"
      assert_eq "$RC" "0" "[$sh] $label: 최종 판정 펜스 rc 0 (stderr: ${ERR})"
      assert_eq "$LINE" "qg: not-certified ($reason) · 막는 지적 0 · 선택 0 · 차등 새 실패 $cell · e2e 안 함 · $HEADSHA" \
        "[$sh] $label: 판정 줄"
      assert_eq "$(grep '^reasons: ' "$RD/verdict.out" 2>/dev/null)" "reasons: [$reason]" "[$sh] $label: 판정의 사유"
    done <<EOF
일부만 쟀다|qg-verdict-args: --new-failures 0-partial --reason baseline-unrunnable|baseline-unrunnable|0(확인 못 한 것 있음)
재지 않았다|qg-verdict-args: --new-failures unmeasured --reason kill-switch|kill-switch|안 잼
EOF
  done
}

# 막는 길 — 자리가 비었거나 모양 밖이면 판정 줄 없이 멈춘다(fail-closed).
case_bad_lines_fail_closed() {
  local sh label r d s e want
  for sh in $SHELLS; do
    while IFS='|' read -r label r d s e want; do
      [ -n "$label" ] || continue
      run_verdict "$sh" final-verdict "QG_ARGS_R=$r" "QG_ARGS_D=$d" "QG_ARGS_S=$s" "QG_ARGS_E=$e"
      if [ "$RC" -ne 0 ] && [ "$RC" -ne 99 ]; then ok "[$sh] $label: 0 이 아닌 값으로 끝난다 (rc $RC)"; else no "[$sh] $label: rc $RC"; fi
      [ ! -e "$RD/verdict.out" ] && ok "[$sh] $label: verdict.out 을 쓰지 않는다" || no "[$sh] $label: verdict.out 이 생겼다"
      assert_contains "$ERR" "$want" "[$sh] $label: 멈춘 이유를 밝힌다"
    done <<EOF
리뷰 줄 없음||$D_LINE|$NOT_RANGE|$E_OK|리뷰 결과 줄이나 차등 테스트 결과 줄이 비었다
차등 줄 없음|$R_LINE||$NOT_RANGE|$E_OK|리뷰 결과 줄이나 차등 테스트 결과 줄이 비었다
e2e 줄 없음|$R_LINE|$D_LINE|$NOT_RANGE||e2e 결과 줄이 비었다
리뷰 자리에 자리표시가 남음|<리뷰 줄>|$D_LINE|$NOT_RANGE|$E_OK|리뷰 결과 줄이 정해진 모양
리뷰 줄이 합성기 본문 줄|blocking: 1|$D_LINE|$NOT_RANGE|$E_OK|리뷰 결과 줄이 정해진 모양
리뷰 줄에 차등 축 인자|qg-verdict-args: --blocking 0 --optional 0 --new-failures 0|$D_LINE|$NOT_RANGE|$E_OK|이 줄에 올 수 없는 값(--new-failures)
차등 줄에 리뷰 축 인자|$R_LINE|qg-verdict-args: --new-failures 0 --blocking 0|$NOT_RANGE|$E_OK|이 줄에 올 수 없는 값(--blocking)
리뷰 줄에 같은 이름 두 번|qg-verdict-args: --blocking 1 --blocking 0 --optional 0|$D_LINE|$NOT_RANGE|$E_OK|같은 값(--blocking)이 두 번
범위 줄에 리뷰 인자|$R_LINE|$D_LINE|qg-verdict-args: --sha abc1234 --blocking 1|$E_OK|이 줄에 올 수 없는 값(--blocking)
범위 줄 값이 대문자|$R_LINE|$D_LINE|qg-verdict-args: --sha ABC1234|$E_OK|범위 결과 줄이 정해진 모양
값이 - 로 시작(-h)|qg-verdict-args: --blocking 1 --optional 0 --reason -h|$D_LINE|$NOT_RANGE|$E_OK|리뷰 결과 줄이 정해진 모양
값이 - 로 시작(-1)|qg-verdict-args: --blocking -1 --optional 0|$D_LINE|$NOT_RANGE|$E_OK|리뷰 결과 줄이 정해진 모양
도움말 이름|qg-verdict-args: --blocking 1 --optional 0 --help|$D_LINE|$NOT_RANGE|$E_OK|이 줄에 올 수 없는 값(--help)
값 없는 이름에 값|qg-verdict-args: --blocking 1 --optional 0 --defect 1|$D_LINE|$NOT_RANGE|$E_OK|이름 없는 값(1)
값이 필요한 이름에 값 없음|qg-verdict-args: --blocking --optional 0|$D_LINE|$NOT_RANGE|$E_OK|--blocking 에 값이 없다
끝 이름에 값 없음|$R_LINE|qg-verdict-args: --new-failures|$NOT_RANGE|$E_OK|--new-failures 에 값이 없다
사유에 값 없음|qg-verdict-args: --blocking 0 --optional 0 --reason|$D_LINE|$NOT_RANGE|$E_OK|--reason 에 값이 없다
e2e 칸이 열거 밖|$R_LINE|$D_LINE|$NOT_RANGE|qg-verdict-args: --e2e 몰라|e2e 결과 줄의 칸이 정해진 값이 아니다
e2e 줄 머리가 없음|$R_LINE|$D_LINE|$NOT_RANGE|--e2e pass|e2e 결과 줄이 정해진 모양
EOF
  done
  # 되올린 뒤 리뷰 자리는 비울 수 없다 — 빈 줄이면 리뷰 자리의 줄로 조용히 넘어가지 않고 멈춘다.
  local rrl rrv rrw
  for sh in $SHELLS; do
    while IFS='|' read -r rrl rrv rrw; do
      [ -n "$rrl" ] || continue
      run_verdict "$sh" final-verdict "QG_ARGS_R=$R_LINE" "QG_ARGS_RR=$rrv" "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$E_OK"
      assert_eq "$RC" "4" "[$sh] $rrl: 판정 펜스가 4 로 끝난다"
      [ ! -e "$RD/verdict.out" ] && ok "[$sh] $rrl: verdict.out 을 쓰지 않는다" || no "[$sh] $rrl: verdict.out 이 생겼다"
      assert_contains "$ERR" "$rrw" "[$sh] $rrl: 멈춘 이유를 밝힌다"
    done <<EOF
RR 빈 줄||되올리기 여부가 비었다 — 되올리지 않았으면 되올림 없음 을 적어라
RR 자리표시가 남음|<되올린 뒤 리뷰 결과 줄 — 되올리지 않았으면 되올림 없음>|되올린 뒤 리뷰 결과 줄이 정해진 모양(qg-verdict-args: --이름 값 …)이 아니다 — 되올리지 않았으면 되올림 없음 을 글자 그대로 적어라
RR 뒤에 글이 붙음|되올림 없음 (사용자가 고르지 않음)|되올린 뒤 리뷰 결과 줄이 정해진 모양(qg-verdict-args: --이름 값 …)이 아니다 — 되올리지 않았으면 되올림 없음 을 글자 그대로 적어라
EOF
    # 두 줄 — 첫 줄만 읽고 나머지를 버리지 않는다(되올림 없음 뒤에 줄이 더 있어도 리뷰 자리의 줄로 넘어가지 않는다)
    for rrv in "되올림 없음
qg-verdict-args: --blocking 2 --optional 0 --defect" "되올림 없음

x"; do
      run_verdict "$sh" final-verdict "QG_ARGS_R=$R_LINE" "QG_ARGS_RR=$rrv" "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$E_OK"
      assert_eq "$RC" "4" "[$sh] RR 두 줄 이상: 판정 펜스가 4 로 끝난다"
      [ ! -e "$RD/verdict.out" ] && ok "[$sh] RR 두 줄 이상: verdict.out 을 쓰지 않는다" || no "[$sh] RR 두 줄 이상: verdict.out 이 생겼다"
      assert_contains "$ERR" "되올린 뒤 리뷰 자리에 줄이 둘 이상이다" "[$sh] RR 두 줄 이상: 멈춘 이유를 밝힌다"
    done
    # 리뷰 자리의 모양 오류에는 되올리기 안내가 붙지 않는다
    run_verdict "$sh" final-verdict "QG_ARGS_R=blocking: 1" "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$E_OK"
    assert_not_contains "$ERR" "되올림 없음 을 글자 그대로" "[$sh] 리뷰 자리의 모양 오류에는 되올리기 안내가 없다"
    # 양성 짝 — 되올림 없음 이면 리뷰 자리의 줄로 판정한다
    run_verdict "$sh" final-verdict "QG_ARGS_R=$R_LINE" "QG_ARGS_RR=되올림 없음" "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$E_OK"
    assert_eq "$RC" "0" "[$sh] 되올림 없음 → R 사용: rc 0 (stderr: ${ERR})"
    assert_eq "$LINE" "qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 0 · e2e 안 함 · $HEADSHA" \
      "[$sh] 되올림 없음 → R 사용: 판정 줄은 리뷰 자리의 줄의 값이다"
  done
  # verdict.py 는 -h · --help 로 도움말을 내고 0 으로 끝나지 않는다(판정 인자 자리의 낱말이 판정 없이 성공하지 못한다)
  local rc h
  for h in -h --help; do
    rc=0; python3 "$V" --line --blocking 0 --optional 0 --new-failures 0 --sha abc1234 "$h" >/dev/null 2>&1 || rc=$?
    assert_eq "$rc" "2" "verdict.py $h 는 사용법 오류(rc 2)다"
  done
}

# 위조 줄 — 자리에 셸 확장을 심어도 펼쳐지지 않고 멈춘다(따옴표 heredoc · eval 없음).
case_forged_line_is_not_expanded() {
  local sh m1 m2 m3 m4 mk
  for sh in $SHELLS; do
    m1="$T/pwned-$sh-1"; m2="$T/pwned-$sh-2"; m3="$T/pwned-$sh-3"; m4="$T/pwned-$sh-4"
    rm -f "$m1" "$m2" "$m3" "$m4"
    run_verdict "$sh" final-verdict "QG_ARGS_R=qg-verdict-args: --blocking 0 --optional 0 \$(touch $m1)" \
      "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$E_OK"
    [ ! -e "$m1" ] && ok "[$sh] 위조 \$( ) 줄이 실행되지 않는다" || no "[$sh] 위조 \$( ) 줄이 실행됐다"
    [ "$RC" -ne 0 ] && [ "$RC" -ne 99 ] && [ ! -e "$RD/verdict.out" ] && ok "[$sh] 위조 \$( ) 줄은 판정 없이 멈춘다" || no "[$sh] 위조 \$( ) 줄로 판정이 나왔다 (rc $RC)"
    run_verdict "$sh" final-verdict "QG_ARGS_R=$R_LINE" "QG_ARGS_D=qg-verdict-args: --new-failures \`touch $m2\`" \
      "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$E_OK"
    [ ! -e "$m2" ] && ok "[$sh] 위조 역따옴표 줄이 실행되지 않는다" || no "[$sh] 위조 역따옴표 줄이 실행됐다"
    [ "$RC" -ne 0 ] && [ "$RC" -ne 99 ] && [ ! -e "$RD/verdict.out" ] && ok "[$sh] 위조 역따옴표 줄은 판정 없이 멈춘다" || no "[$sh] 위조 역따옴표 줄로 판정이 나왔다 (rc $RC)"
    run_verdict "$sh" final-verdict "QG_ARGS_R=$R_LINE" "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" \
      "QG_ARGS_E=qg-verdict-args: --e2e pass\$(touch $m3)"
    [ ! -e "$m3" ] && ok "[$sh] 위조 e2e 줄이 실행되지 않는다" || no "[$sh] 위조 e2e 줄이 실행됐다"
    [ "$RC" -ne 0 ] && [ "$RC" -ne 99 ] && [ ! -e "$RD/verdict.out" ] && ok "[$sh] 위조 e2e 줄은 판정 없이 멈춘다" || no "[$sh] 위조 e2e 줄로 판정이 나왔다 (rc $RC)"
    run_verdict "$sh" final-verdict "QG_ARGS_R=$R_LINE" "QG_ARGS_D=$D_LINE" \
      "QG_ARGS_S=qg-verdict-args: --sha *" "QG_ARGS_E=$E_OK"
    [ "$RC" -ne 0 ] && [ "$RC" -ne 99 ] && [ ! -e "$RD/verdict.out" ] && ok "[$sh] 글롭 글자가 든 줄은 판정 없이 멈춘다" || no "[$sh] 글롭 글자가 든 줄로 판정이 나왔다 (rc $RC)"
    for mk in trivia-verdict scope-empty-verdict; do
      rm -f "$m4"
      run_verdict "$sh" "$mk" "QG_ARGS_S=qg-verdict-args: --sha \$(touch $m4)"
      [ ! -e "$m4" ] && ok "[$sh] $mk 펜스도 위조 줄을 펼치지 않는다" || no "[$sh] $mk 펜스가 위조 줄을 실행했다"
      [ "$RC" -ne 0 ] && [ "$RC" -ne 99 ] && [ ! -e "$RD/verdict.out" ] && ok "[$sh] $mk 펜스도 위조 줄로 멈춘다" || no "[$sh] $mk 펜스가 위조 줄로 판정을 냈다 (rc $RC)"
    done
  done
}

# 되올린 뒤 리뷰 결과 줄(차등 테스트 뒤 세션 폴더에서 만든 줄)은 차등 테스트 전 리뷰 결과 줄보다 느슨할 수 없다.
case_restore_line_cannot_loosen() {
  local sh label r0 rr want
  R0="qg-verdict-args: --blocking 2 --optional 0 --defect --review-blocked --reason scope-empty"
  for sh in $SHELLS; do
    while IFS='|' read -r label rr want; do
      [ -n "$label" ] || continue
      run_verdict "$sh" final-verdict "QG_ARGS_R=$R0" "QG_ARGS_RR=$rr" "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$E_OK"
      if [ "$RC" -ne 0 ] && [ "$RC" -ne 99 ]; then ok "[$sh] $label: 0 이 아닌 값으로 끝난다 (rc $RC)"; else no "[$sh] $label: rc $RC"; fi
      [ ! -e "$RD/verdict.out" ] && ok "[$sh] $label: verdict.out 을 쓰지 않는다" || no "[$sh] $label: verdict.out 이 생겼다"
      assert_contains "$ERR" "$want" "[$sh] $label: 멈춘 이유를 밝힌다"
    done <<EOF
막는 지적 수가 줄었다|qg-verdict-args: --blocking 1 --optional 1 --defect --review-blocked --reason scope-empty|막는 지적 수가 차등 테스트 전 리뷰 결과 줄보다 적거나
사유가 빠졌다|qg-verdict-args: --blocking 2 --optional 0 --defect --review-blocked|--reason scope-empty 가 없다
결함 표시가 빠졌다|qg-verdict-args: --blocking 2 --optional 0 --review-blocked --reason scope-empty|--defect 가 없다
항목 소실 표시가 빠졌다|qg-verdict-args: --blocking 3 --optional 0 --defect --reason scope-empty|--review-blocked 가 없다
막는 지적 수가 없다|qg-verdict-args: --optional 0 --defect --review-blocked --reason scope-empty|막는 지적 수가 차등 테스트 전 리뷰 결과 줄보다 적거나
되올린 줄이 모양 밖|blocking: 3|되올린 뒤 리뷰 결과 줄이 정해진 모양
EOF
    # 양성 짝 — 되올리기가 막는 지적을 늘리면 그 줄이 판정에 쓰인다
    run_verdict "$sh" final-verdict "QG_ARGS_R=qg-verdict-args: --blocking 0 --optional 1" \
      "QG_ARGS_RR=qg-verdict-args: --blocking 1 --optional 0 --defect" "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$E_OK"
    assert_eq "$RC" "0" "[$sh] 되올린 줄이 더 엄하면 rc 0 (stderr: ${ERR})"
    assert_eq "$LINE" "qg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 0 · e2e 안 함 · $HEADSHA" \
      "[$sh] 되올린 뒤 리뷰 결과 줄의 수가 판정 줄에 실린다"
    run_verdict "$sh" final-verdict "QG_ARGS_R=$R0" \
      "QG_ARGS_RR=qg-verdict-args: --blocking 2 --optional 0 --defect --review-blocked --reason merge-conflict --reason scope-empty" \
      "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$E_OK"
    assert_eq "$RC" "0" "[$sh] 같은 수 · 사유가 더 많은 되올린 줄은 받는다 (stderr: ${ERR})"
    assert_grep "$(cat "$RD/verdict.out" 2>/dev/null)" '^reasons: \[merge-conflict, scope-empty, findings-lost\]$' "[$sh] 되올린 줄의 사유가 판정에 실린다"
  done
}

# trivia · 걸러진 diff 빈 실행 — 범위 줄만 받고 나머지는 정해진 값(지적 0 · 차등 안 잼 · e2e 안 함)이며 세션 폴더를 읽지 않는다.
case_trivia_and_scope_empty_fences() {
  local sh mk bad
  for sh in $SHELLS; do
    tamper_session
    run_verdict "$sh" trivia-verdict "QG_ARGS_S=$NOT_RANGE"
    assert_eq "$RC" "0" "[$sh] trivia 펜스 rc 0 (stderr: ${ERR})"
    assert_eq "$LINE" "qg: not-certified (trivia) · 막는 지적 0 · 선택 0 · 차등 새 실패 안 잼 · e2e 안 함 · $HEADSHA" \
      "[$sh] trivia 판정 줄 — 범위 파일 · 차등 사본을 읽지 않는다"
    run_verdict "$sh" trivia-verdict "QG_ARGS_S=qg-verdict-args: --sha abc1234"
    assert_eq "$LINE" "qg: not-certified (trivia) · 막는 지적 0 · 선택 0 · 차등 새 실패 안 잼 · e2e 안 함 · abc1234" \
      "[$sh] trivia 판정 줄 — 범위 줄의 커밋을 쓴다(양성 짝)"
    tamper_session
    run_verdict "$sh" scope-empty-verdict "QG_ARGS_S=$NOT_RANGE"
    assert_eq "$RC" "0" "[$sh] 걸러진 diff 빈 실행 펜스 rc 0 (stderr: ${ERR})"
    assert_eq "$LINE" "qg: not-certified (scope-empty) · 막는 지적 0 · 선택 0 · 차등 새 실패 안 잼 · e2e 안 함 · $HEADSHA" \
      "[$sh] 걸러진 diff 빈 실행 판정 줄 — 차등 사본의 99 · 범위 파일의 끝이 아니다"
    run_verdict "$sh" scope-empty-verdict "QG_ARGS_S=qg-verdict-args: --sha abc1234"
    assert_eq "$LINE" "qg: not-certified (scope-empty) · 막는 지적 0 · 선택 0 · 차등 새 실패 안 잼 · e2e 안 함 · abc1234" \
      "[$sh] 걸러진 diff 빈 실행 판정 줄 — 범위 줄의 커밋을 쓴다(양성 짝)"
    for mk in trivia-verdict scope-empty-verdict; do
      for bad in "qg-verdict-args: --defect" "qg-verdict-args: --sha 0123 --defect"; do
        run_verdict "$sh" "$mk" "QG_ARGS_S=$bad"
        if [ "$RC" -ne 0 ] && [ "$RC" -ne 99 ]; then ok "[$sh] $mk: 범위 자리의 「${bad}」 는 0 이 아닌 값으로 끝난다"; else no "[$sh] $mk: 범위 자리의 「${bad}」 — rc $RC"; fi
        [ ! -e "$RD/verdict.out" ] && ok "[$sh] $mk: 범위 자리의 「${bad}」 는 verdict.out 을 쓰지 않는다" || no "[$sh] $mk: 범위 자리의 「${bad}」 로 verdict.out 이 생겼다"
      done
    done
  done
}

# ── 판정 스크립트(run_verdict.sh) — 범위 줄 · 자리 이름 · 세션 폴더의 파일 ────────────
# 기대 글은 손으로 적은 글자다 — 고치기 전 펜스가 같은 입력에 낸 글이다.
final_text() { printf 'verdict rc=0\nverdict: defect\nqg: defect · 막는 지적 1 · 선택 0 · 차등 새 실패 0 · e2e 안 함 · %s' "$1"; }
short_text() { printf 'verdict rc=0\nverdict: not-certified\nreason: %s\nreasons: [%s]\nqg: not-certified (%s) · 막는 지적 0 · 선택 0 · 차등 새 실패 안 잼 · e2e 안 함 · %s' "$1" "$1" "$1" "$2"; }

# 범위 줄을 잃으면 세 갈래 모두 멈춘다 — 체크아웃한 커밋으로 대신하지 않는다(AC20).
case_scope_line_lost() {
  local label s_final s_short rc_final rc_trivia rc_empty all
  [ "$HEADSHA" != "$ENDSHA" ] && ok "전제: 체크아웃한 커밋과 범위의 끝이 다르다" || no "전제: 체크아웃한 커밋이 범위의 끝이다"
  for label in "빈 값" "이름만" "줄 없음"; do
    case "$label" in
      "빈 값")   s_final="$(final_in "")"; s_short="QG_ARGS_S " ;;
      "이름만")  s_final="$(final_in "" | sed 's/^QG_ARGS_S $/QG_ARGS_S/')"; s_short="QG_ARGS_S" ;;
      "줄 없음") s_final="$(final_in "" | grep -v '^QG_ARGS_S ')"; s_short="" ;;
    esac
    rm -f "$RD/verdict.out"
    rv final "$s_final"; rc_final=$RC; all="$OUT"
    assert_contains "$ERR" "범위 결과 줄이 비었다" "범위 줄 $label(final): 멈춘 이유를 밝힌다"
    rv trivia "$s_short"; rc_trivia=$RC; all="$all$OUT"
    assert_contains "$ERR" "아니면 범위 아님 을" "범위 줄 $label(trivia): 범위 리뷰가 아니면 무엇을 넣을지 말한다"
    rv scope-empty "$s_short"; rc_empty=$RC; all="$all$OUT"
    assert_contains "$ERR" "리뷰 트리 펜스가 낸 줄" "범위 줄 $label(scope-empty): 범위 리뷰면 어느 줄을 넣을지 말한다"
    assert_eq "$rc_final $rc_trivia $rc_empty" "4 4 4" "범위 줄 $label: 셋 다 4 로 멈춘다"
    assert_not_grep "$all" '^(verdict: |qg: |verdict rc=)' "범위 줄 $label: 판정 줄이 없다"
    [ ! -e "$RD/verdict.out" ] && ok "범위 줄 $label: verdict.out 을 쓰지 않는다" || no "범위 줄 $label: verdict.out 이 생겼다"
  done
}

# 「범위 아님」 이면 지금 커밋, 범위 줄이 있으면 그 끝 커밋 — 글은 고치기 전 펜스와 같다.
case_not_a_range() {
  local s sha
  for s in "$NOT_RANGE" "$RANGE_LINE"; do
    sha="$HEADSHA"; [ "$s" = "$RANGE_LINE" ] && sha="$ENDSHA"
    rv final "$(final_in "$s")"
    assert_eq "$RC $OUT" "0 $(final_text "$sha")" "final 「${s}」: 판정 글"
    assert_eq "$OUT" "verdict rc=0
$(cat "$RD/verdict.out")" "final 「${s}」: 화면의 판정이 verdict.out 과 같다"
    rv trivia "QG_ARGS_S $s"
    assert_eq "$RC $OUT" "0 $(short_text trivia "$sha")" "trivia 「${s}」: 판정 글"
    rv scope-empty "QG_ARGS_S $s"
    assert_eq "$RC $OUT" "0 $(short_text scope-empty "$sha")" "scope-empty 「${s}」: 판정 글"
  done
  rv final "$(final_in "범위 아님 (branch)")"
  assert_eq "$RC" "4" "「범위 아님」 뒤에 글이 붙으면 멈춘다"
}

# 세션 폴더에 다른 결과를 심어도 판정이 같다(AC5).
case_planted_folder() {
  local m clean planted in
  for m in final trivia scope-empty; do
    in="QG_ARGS_S $NOT_RANGE"; [ "$m" = final ] && in="$(final_in)"
    rm -rf "$RD"; mkdir -p "$RD"
    rv "$m" "$in"; clean="$RC $OUT"
    printf 'verdict: clean\nqg: clean · 막는 지적 0 · 선택 0 · 차등 새 실패 0 · e2e pass · %s\n' "$ENDSHA" > "$RD/verdict.out"
    printf 'adapters: [bash]\nverdict_input:\n  confirmed_product_defect: true\ndegrade_causes: [silent-drop]\nnew_failures: 99\n' > "$RD/differential.yaml"
    printf 'status: ok\nstart: %s\nend: %s\n' "$HEADSHA" "$ENDSHA" > "$RD/range-scope.txt"
    printf '\n## 판정\n\nverdict: clean\nqg: clean\n\n## 범위\n' > "$RD/result.md"
    rv "$m" "$in"; planted="$RC $OUT"
    assert_eq "$planted" "$clean" "$m: 세션 폴더의 글이 판정을 바꾸지 않는다"
    assert_contains "$clean" "verdict rc=0" "$m: 견준 판정이 실제로 나왔다(양성 짝)"
  done
}

# 앞서 나온 판정은 시작할 때 지운다(설계 2 의 아홉째 예외). 지우지 못하면 판정 없이 멈추고, 어느 때에도 앞 판정 줄을 이번 판정처럼
# 보이지 않는다(다섯째 예외).
case_stale_verdict_out() {
  local OLD_LINE="qg: clean · 막는 지적 0 · 선택 0 · 차등 새 실패 0 · e2e pass · 01d01d0" m
  # 판정이 나온 뒤 다시 부른 판정이 멈추면 앞 판정이 남지 않는다 — 결과 줄이 틀림(4) · 갈래 이름이 틀림 · 갈래가 없음 · 인자가 남음(2)
  for m in "final|4|QG_ARGS_R x" "trivia|4|QG_ARGS_S x"; do
    rv final "$(final_in)"; assert_contains "$(cat "$RD/verdict.out")" "$HEADSHA" "다시 부름 전에 판정이 있다(양성 짝)"
    rv "${m%%|*}" "${m##*|}"
    assert_eq "$RC $OUT $([ -e "$RD/verdict.out" ] && echo 남음)" "4  " "다시 부른 ${m%%|*} 판정이 4 로 멈추면 앞 판정이 남지 않는다"
  done
  for m in "fina --session $SID" "--session $SID" "trivia --session $SID extra" "trivia x --session $SID" "trivia --session abc --session $SID"; do
    rv final "$(final_in)"; usage_stop $m
    [ ! -e "$RD/verdict.out" ] && ok "사용법 오류 「${m}」: 세션 번호가 맞으면 앞 판정을 지운다" || no "사용법 오류 「${m}」: 앞 판정이 남았다"
  done
  for m in "trivia --session" "trivia --session abc" "trivia $SID"; do   # 세션 번호를 알 수 없으면 지울 파일을 찾지 못한다
    rv final "$(final_in)"; usage_stop $m
    assert_eq "$([ -e "$RD/verdict.out" ] && echo 남음) $(grep -c . "$T/o2")" "남음 1" "사용법 오류 「${m}」: 세션 번호를 몰라 손대지 않고 사용법 줄만 낸다"
  done
  # 링크면 링크만 지운다 — 가리키는 파일에 쓰지 않는다
  echo keep > "$T/target"; rm -f "$RD/verdict.out"; ln -s "$T/target" "$RD/verdict.out"; rv final "$(final_in)"
  assert_eq "$RC $(cat "$T/target") $([ -L "$RD/verdict.out" ] && echo 링크)" "0 keep " "verdict.out 이 링크면 링크를 지우고 새 파일에 쓴다"
  # 폴더라 지우지 못한다
  rm -f "$RD/verdict.out"; mkdir "$RD/verdict.out"; echo keep > "$RD/verdict.out/f"
  rv final "$(final_in)"
  assert_eq "$RC $OUT $(cat "$RD/verdict.out/f")" "1  keep" "verdict.out 이 폴더: 판정 줄 없이 1 로 멈추고 폴더에 손대지 않는다"
  assert_contains "$ERR" "verdict.out 을 지우지 못했다" "verdict.out 이 폴더: 지우지 못했다고 알린다"
  usage_stop fina --session "$SID"
  assert_contains "$(cat "$T/o2")" "verdict.out 을 지우지 못했다" "사용법 오류에서도 지우지 못했으면 알린다"
  rm -rf "$RD/verdict.out"
  # 디스크가 찬 것처럼 파일은 만들어지지만 쓰지 못한다 — 앞 판정도, 쓰다 만 글도 이번 판정으로 보이지 않는다
  printf 'verdict: clean\n%s\n' "$OLD_LINE" > "$RD/verdict.out"
  OUT="$(trap '' XFSZ; ulimit -f 0; cd "$R" && final_in | bash "$RVS" final --session "$SID" 2>/dev/null)"; RC=$?
  assert_grep "$OUT" '^verdict rc=[1-9]' "쓰지 못함: verdict rc 가 0 이 아니다"
  assert_not_contains "$OUT" "$OLD_LINE" "쓰지 못함: 앞 판정 줄을 내지 않는다"
  assert_eq "$RC $OUT" "0 $(final_text "$HEADSHA" | sed 's/^verdict rc=0$/verdict rc=1/')" "쓰지 못함: 방금 만든 판정만 낸다"
  assert_eq "$([ -f "$RD/verdict.out" ] && wc -c < "$RD/verdict.out" | tr -d ' ')" "0" "쓰지 못함: 파일이 정말 쓰이지 않았고 앞 판정도 없다(양성 짝)"
  printf 'verdict: clean\n%s\n' "$OLD_LINE" > "$RD/verdict.out"
  ERR="$(trap '' XFSZ; ulimit -f 0; cd "$R" && final_in | bash "$RVS" final --session "$SID" 2>&1 >/dev/null)"
  assert_contains "$ERR" "verdict.out 에 쓰지 못했다" "쓰지 못함: 쓰지 못했다고 말한다"
  assert_not_contains "$ERR" "$OLD_LINE" "쓰지 못함: 앞 판정 줄을 오류로도 내지 않는다"
  if [ "$(id -u)" = 0 ]; then
    echo "  SKIP: stale_verdict_out · 읽기 전용 — root 는 권한을 넘어 읽고 쓴다"
    echo "  SKIP: stale_verdict_out · 폴더가 555 — root 는 권한을 넘어 읽고 쓴다"
    echo "  SKIP: stale_verdict_out · 폴더가 000 — root 는 권한을 넘어 읽고 쓴다"
    echo "  SKIP: stale_verdict_out · 만들지 못함 — root 는 권한을 넘어 읽고 쓴다"
  else
    rm -rf "$RD"; mkdir -p "$RD"
    printf 'verdict: clean\n%s\n' "$OLD_LINE" > "$RD/verdict.out"; chmod 444 "$RD/verdict.out"
    rv final "$(final_in)"
    assert_eq "$RC $OUT" "0 $(final_text "$HEADSHA")" "앞 판정이 읽기 전용이어도 지우고 새로 쓴다"
    assert_not_contains "$(cat "$RD/verdict.out")" "$OLD_LINE" "파일에도 앞 판정이 남지 않는다"
    # 폴더에 쓰지 못하거나 닿지 못한다 — 앞 판정을 지우지 못하면 판정 줄 없이 멈춘다
    for m in 555 000; do
      printf 'verdict: clean\n%s\n' "$OLD_LINE" > "$RD/verdict.out"; chmod "$m" "$RD"
      rv final "$(final_in)"; chmod 755 "$RD"
      assert_eq "$RC $OUT" "1 " "폴더가 $m: 판정 줄 없이 1 로 멈춘다"
      assert_contains "$ERR" "verdict.out 을 지우지 못했다" "폴더가 $m: 지우지 못했다고 알린다"
      assert_contains "$ERR" "Permission denied" "폴더가 $m: 까닭을 댄다"
      assert_not_contains "$ERR" "$OLD_LINE" "폴더가 $m: 앞 판정 줄을 내지 않는다"
      assert_contains "$(cat "$RD/verdict.out")" "$OLD_LINE" "폴더가 $m: 파일이 정말 남았다(양성 짝)"
    done
    # 앞 판정이 없고 폴더에 쓰지 못한다
    rm -f "$RD/verdict.out"; chmod 555 "$RD"
    rv final "$(final_in)"; chmod 755 "$RD"
    assert_eq "$RC $OUT" "1 verdict rc=1" "만들지 못함: 판정 글 없이 1 로 끝난다"
    assert_contains "$ERR" "verdict.out 에 쓰지 못했다" "만들지 못함: 쓰지 못했다고 말한다"
  fi
  rm -rf "$RD"
  rv final "$(final_in)"
  assert_eq "$RC $OUT" "1 verdict rc=1" "세션 폴더 없음: 판정 글 없이 1 로 끝난다"
  [ ! -e "$RD" ] && ok "세션 폴더 없음: 폴더를 만들지 않는다" || no "세션 폴더 없음: 폴더를 만들었다"
  mkdir -p "$RD"
}

slot_stop() {   # slot_stop <라벨> <갈래> <입력> <이유 조각>
  rm -f "$RD/verdict.out"
  rv "$2" "$3"
  assert_eq "$RC $OUT" "4 " "자리 — $1: 판정 줄 없이 4 로 멈춘다"
  assert_contains "$ERR" "$4" "자리 — $1: 멈춘 이유를 밝힌다"
  [ ! -e "$RD/verdict.out" ] && ok "자리 — $1: verdict.out 을 쓰지 않는다" || no "자리 — $1: verdict.out 이 생겼다"
}

after_slot() {   # after_slot <자리> <더할 글> — 표준 입력의 그 자리 줄 뒤에 글을 더한다
  local l
  while IFS= read -r l; do
    printf '%s\n' "$l"
    case "$l" in "$1 "*) printf '%s\n' "$2" ;; esac
  done
}

# 한 자리에 결과 줄이 둘 이상이면 어느 줄이 이번 실행의 것인지 고르지 않고 멈춘다(설계 2 의 여섯째 예외). 공백뿐인 줄은 줄로 세지 않는다.
more_than_one_line() {
  local ax other m in want blank=$' \t\n\n  \r' d0="qg-verdict-args: --new-failures 0" d3="qg-verdict-args: --new-failures 3 --defect"
  for ax in R D S E; do
    slot_stop "$ax 에 두 줄" final "$(final_in | after_slot "QG_ARGS_$ax" "$d3")" "QG_ARGS_$ax "
    assert_contains "$ERR" "둘 이상" "자리 — $ax 에 두 줄: 줄이 둘 이상이라고 말한다"
    for other in R RR D S E; do
      [ "$other" = "$ax" ] || assert_not_contains "$ERR" "QG_ARGS_$other " "자리 — $ax 에 두 줄: 다른 자리($other)는 말하지 않는다"
    done
    slot_stop "$ax 에 빈 줄 뒤 둘째 줄" final "$(final_in | after_slot "QG_ARGS_$ax" "
x")" "QG_ARGS_$ax "
    rv final "$(final_in | after_slot "QG_ARGS_$ax" "$blank")"
    assert_eq "$RC $OUT|$ERR" "0 $(final_text "$HEADSHA")|" "자리 — $ax 에 빈 줄만 이어짐: 판정이 같고 오류 줄이 없다"
  done
  # 막는 지적이 없는 리뷰 — 한 줄만 쓰면 clean 이 나올 수 있는 입력이다
  in="$(final_in | sed 's/^QG_ARGS_R .*/QG_ARGS_R qg-verdict-args: --blocking 0 --optional 0/; /^QG_ARGS_D /d')"
  rv final "$in
QG_ARGS_D $d0"
  assert_grep "$OUT" '^verdict: clean$' "자리 — 새 실패 0 한 줄이면 clean 이다(양성 짝)"
  slot_stop "차등에 새 실패 0 과 3(0 이 앞)" final "$in
QG_ARGS_D $d0
$d3" "QG_ARGS_D "
  slot_stop "차등에 새 실패 0 과 3(3 이 앞)" final "$in
QG_ARGS_D $d3
$d0" "QG_ARGS_D "
  slot_stop "차등에 같은 줄 두 번" final "$in
QG_ARGS_D $d0
$d0" "QG_ARGS_D "
  slot_stop "두 자리에 두 줄" final "$(final_in | after_slot QG_ARGS_D "$d3" | after_slot QG_ARGS_E "y")" "QG_ARGS_D "
  assert_contains "$ERR" "QG_ARGS_E " "자리 — 두 자리에 두 줄: 둘째 자리도 댄다"
  for m in final trivia scope-empty; do
    in="QG_ARGS_S $NOT_RANGE"; want="$(short_text "$m" "$HEADSHA")"
    [ "$m" = final ] && { in="$(final_in)"; want="$(final_text "$HEADSHA")"; }
    rv "$m" "$in"
    assert_eq "$RC $OUT|$ERR" "0 $want|" "자리 — $m 의 정상 입력: 오류 줄이 없다"
    slot_stop "$m 의 범위에 두 줄" "$m" "$(printf '%s\n' "$in" | after_slot QG_ARGS_S "$RANGE_LINE")" "QG_ARGS_S "
    rv "$m" "$(printf '%s\n' "$in" | after_slot QG_ARGS_S "$blank")"
    assert_eq "$RC $OUT|$ERR" "0 $want|" "자리 — $m 의 범위에 빈 줄만 이어짐: 판정이 같다"
  done
}

# 자리 이름 — 빠졌거나 두 번이거나 모르는 이름이면 다른 자리의 값으로 읽지 않고 멈춘다.
case_slots() {
  slot_stop "첫 줄에 이름 없음" final "$(final_in | sed 's/^QG_ARGS_R //')" "1번째 줄이"
  slot_stop "첫 줄에 이름 없음(trivia)" trivia "$RANGE_LINE" "1번째 줄이"
  slot_stop "첫 줄이 빈 줄" final "
$(final_in)" "1번째 줄이"
  slot_stop "되올린 자리의 이름이 빠짐" final "$(final_in | sed 's/^QG_ARGS_RR //')" "되올리기 여부가 비었다"
  slot_stop "되올린 자리 줄이 없고 차등 이름이 빠짐" final "$(final_in | grep -v '^QG_ARGS_RR ' | sed 's/^QG_ARGS_D //')" "차등 테스트 결과 줄이 비었다"
  slot_stop "차등 이름이 빠져 되올린 자리에 붙음" final "$(final_in | sed 's/^QG_ARGS_D //')" "차등 테스트 결과 줄이 비었다"
  slot_stop "범위 자리의 이름이 빠짐" final "$(final_in "$RANGE_LINE" | sed 's/^QG_ARGS_S //')" "범위 결과 줄이 비었다"
  slot_stop "e2e 자리의 이름이 빠짐" final "$(final_in | sed 's/^QG_ARGS_E //')" "e2e 결과 줄이 비었다"
  slot_stop "같은 자리 두 번" final "$(final_in)
QG_ARGS_R qg-verdict-args: --blocking 0 --optional 0" "같은 자리(QG_ARGS_R)가 두 번"
  slot_stop "같은 자리 두 번(앞이 빈 값)" trivia "QG_ARGS_S
QG_ARGS_S $NOT_RANGE" "같은 자리(QG_ARGS_S)가 두 번"
  slot_stop "모르는 이름" final "$(final_in)
QG_ARGS_X qg-verdict-args: --blocking 0" "6번째 줄이"
  slot_stop "이름이 잘림" final "$(final_in)
QG_ARGS_ qg-verdict-args: --blocking 0" "6번째 줄이"
  slot_stop "들여쓴 이름" final "$(final_in | sed 's/^QG_ARGS_D/  QG_ARGS_D/')" "3번째 줄이"
  slot_stop "이름 뒤가 공백이 아님" final "$(final_in | sed 's/^QG_ARGS_D /QG_ARGS_D:/')" "3번째 줄이"
  slot_stop "trivia 에 다른 자리" trivia "QG_ARGS_S $NOT_RANGE
QG_ARGS_R $R_LINE" "2번째 줄이"
  slot_stop "scope-empty 에 다른 자리" scope-empty "QG_ARGS_E $E_OK
QG_ARGS_S $NOT_RANGE" "1번째 줄이"
  slot_stop "되올린 자리에 두 줄" final "$(final_in | sed 's/^QG_ARGS_D /qg-verdict-args: --blocking 2 --optional 0 --defect\
&/')" "되올린 뒤 리뷰 자리에 줄이 둘 이상이다"
  more_than_one_line
  # 마지막 줄에 줄바꿈이 없어도 읽는다
  OUT="$(cd "$R" && printf 'QG_ARGS_S %s' "$NOT_RANGE" | bash "$RVS" trivia --session "$SID" 2>&1)"
  assert_eq "$OUT" "$(short_text trivia "$HEADSHA")" "자리 — 끝 줄바꿈이 없는 입력도 읽는다"
}

usage_stop() {   # usage_stop <인자…> — 사용법 오류는 표준 출력 없이 2
  local rc=0
  ( cd "$R" && printf 'QG_ARGS_S %s\n' "$NOT_RANGE" | bash "$RVS" "$@" ) > "$T/o1" 2>"$T/o2" || rc=$?
  assert_eq "$rc $(cat "$T/o1")" "2 " "사용법 오류 「$*」: 2 로 끝난다"
  assert_contains "$(cat "$T/o2")" "run_verdict.sh:" "사용법 오류 「$*」: 이유를 낸다"
}

# 레포의 하위 폴더에서 불러도 작업 트리 루트의 세션 폴더를 쓴다. 사용법 오류는 2, 레포 밖은 1 이다.
case_where_and_how_it_is_called() {
  local sub="$R/sub/deep" rc=0
  mkdir -p "$sub"; rm -f "$RD/verdict.out"
  CWD="$sub"; rv final "$(final_in)"; CWD="$R"
  assert_eq "$RC $OUT" "0 $(final_text "$HEADSHA")" "하위 폴더: 같은 판정"
  assert_contains "$(cat "$RD/verdict.out" 2>/dev/null)" "$HEADSHA" "하위 폴더: 루트의 세션 폴더에 쓴다"
  assert_eq "$(cd "$R/sub" && find . | LC_ALL=C sort | tr '\n' ' ')" ". ./deep " "하위 폴더: 아무것도 만들지 않는다"
  rm -rf "$R/sub"; rm -f "$RD/verdict.out"
  usage_stop
  usage_stop trivia
  usage_stop other --session "$SID"
  usage_stop trivia --session
  usage_stop trivia --session ""
  usage_stop trivia --session ../../../x
  usage_stop trivia --session "<session-id>"
  assert_contains "$(cat "$T/o2")" "세션 id 가 패턴([A-Za-z0-9_-]{8,}) 밖이다 — 사용:" "사용법 오류: 세션 번호의 꼴을 온전히 댄다(bash 3.2 의 중괄호 확장에 깨지지 않는다)"
  usage_stop trivia --session "$SID" extra
  [ ! -e "$RD/verdict.out" ] && ok "사용법 오류: verdict.out 을 쓰지 않는다" || no "사용법 오류: verdict.out 이 생겼다"
  # 임시 폴더가 레포 안이어도 잰다 — git 이 T 위로 올라가지 않게 막는다
  mkdir -p "$T/nogit"
  ( cd "$T/nogit" && printf 'QG_ARGS_S %s\n' "$NOT_RANGE" | GIT_CEILING_DIRECTORIES="$T" bash "$RVS" trivia --session "$SID" ) > "$T/o1" 2>"$T/o2" || rc=$?
  assert_eq "$rc $(cat "$T/o1")" "1 " "레포 밖: 판정 없이 1 로 끝난다"
  assert_contains "$(cat "$T/o2")" "git 리포 밖이다" "레포 밖: 이유를 밝힌다"
}

# ── AC17 — 숫자를 만드는 펜스가 결과 줄을 낸다 ───────────────────────────────
case_review_axis_synthesis_precedes_the_differential_test() {
  local s35 s39 s4 dt s39w fence
  s35=$(grep -nxF '### Step 3.5 — re-critique (판정 각도)' "$SKILL" | cut -d: -f1)
  s39=$(grep -nxF '### Step 3.9 — 리뷰 축 합성 (차등 테스트 전)' "$SKILL" | cut -d: -f1)
  s4=$(grep -nxF '### Step 4 — synthesis (after the differential test)' "$SKILL" | cut -d: -f1)
  dt=$(grep -nxF '## Differential test' "$SKILL" | cut -d: -f1)
  if [ -n "$s35" ] && [ -n "$s39" ] && [ -n "$s4" ] && [ -n "$dt" ] && [ "$s35" -lt "$s39" ] && [ "$s39" -lt "$s4" ] && [ "$s4" -lt "$dt" ]; then
    ok "Step 3.9 가 Step 3.5 와 Step 4 사이에 있다"
  else no "Step 3.9 위치 (3.5=$s35 3.9=$s39 4=$s4 차등=$dt)"; fi
  s39w=$(awk '$0 == "### Step 3.9 — 리뷰 축 합성 (차등 테스트 전)" {on=1; next} on && /^### /{exit} on' "$SKILL")
  fence=$(printf '%s\n' "$s39w" | fence_with 'synthesize_findings.py')
  assert_contains "$fence" '--emit-verdict --angles "$RV/angles.txt" --verdict-args' "Step 3.9: 합성기가 리뷰 결과 줄을 낸다"
  assert_contains "$fence" '> "$RV/synth-review.out"' "Step 3.9: 출력은 Step 4 와 따로 synth-review.out 이다"
  assert_eq "$(printf '%s\n' "$fence" | tail -n 1)" 'tail -n 1 "$RV/synth-review.out"' "Step 3.9: 펜스의 마지막 명령이 리뷰 결과 줄을 보인다"
  assert_not_contains "$fence" '--differential' "Step 3.9: 차등 입력을 싣지 않는다"
  assert_not_contains "$fence" 'kill-switch' "Step 3.9: 차등 기원 사유(kill-switch)를 싣지 않는다"
  assert_contains "$s39w" '② 에서 온 세 행' "Step 3.9: 판정 입력은 Step 4 표에서 ② 의 행을 뺀 것이다"
  # R4 — Step 4 본 합성은 리뷰 결과 줄을 내지 않는다. 되올려 다시 합성하기만 새 줄을 낸다.
  local s4w s4f
  s4w=$(awk '$0 == "### Step 4 — synthesis (after the differential test)" {on=1; next} on && /^### /{exit} on' "$SKILL")
  s4f=$(printf '%s\n' "$s4w" | fence_with 'synthesize_findings.py')
  assert_contains "$s4f" '> "$RV/synth.out"' "Step 4: 본 합성 펜스(양성 짝)"
  assert_not_contains "$s4f" '--verdict-args' "Step 4: 본 합성은 리뷰 결과 줄을 내지 않는다"
  assert_not_contains "$s4w" '--verdict-args' "Step 4: 되올려 다시 합성하기도 Step 4 합성으로는 리뷰 결과 줄을 내지 않는다(차등 기원 사유가 섞인다)"
  assert_contains "$s4w" 'Step 3.9 의 펜스를 같은 판정 입력에 같은 `--restore-lowered <번호들>` 을 더해 다시 돌린다' "되올린 뒤 리뷰 결과 줄은 Step 3.9 를 다시 돌려 낸다"
  assert_contains "$s4w" 'Step 3.9 가 처음 낸 줄도 버리지 않는다 — 판정 펜스가' "되올리기 전 리뷰 결과 줄을 판정 펜스가 함께 받는다"
  local fvs; fvs=$(section "$SKILL" '## Final verdict')
  assert_contains "$fvs" '| `QG_ARGS_RR` 되올린 뒤 리뷰(최종 판정 펜스만) |' "Final verdict: 되올린 뒤 리뷰 자리"
  assert_contains "$fvs" '자리(따옴표 here-doc 안의 `<자리 이름> <값>` 한 줄)마다 정확히 한 줄 — 그 줄을 낸 펜스가 출력한 `qg-verdict-args: …` 기계 줄 하나 — 만 글자 그대로 넣는다.' \
    "Final verdict: 자리마다 기계 줄 정확히 한 줄"
  local flow a b c
  flow=$(section "$SKILL" '## Flow')
  a=$(printf '%s\n' "$flow" | grep -n '^| ① 리뷰어 ' | head -1 | cut -d: -f1)
  b=$(printf '%s\n' "$flow" | grep -n "^| ①' 판단 앞 .*리뷰 결과 줄을 냈다" | head -1 | cut -d: -f1)
  c=$(printf '%s\n' "$flow" | grep -n '^| ② 차등 테스트 ' | head -1 | cut -d: -f1)
  if [ -n "$a" ] && [ -n "$b" ] && [ -n "$c" ] && [ "$a" -lt "$b" ] && [ "$b" -lt "$c" ]; then ok "흐름 표: 리뷰 결과 줄을 내는 ①' 가 ① 과 ② 사이다"
  else no "흐름 표: ①' 위치 (①=$a ①'=$b ②=$c)"; fi
}

case_differential_line_producers() {
  local d5 body fake out
  d5=$(section "$REF" '## D5 짝짓기' | fence_with 'differential_axis.sh" pair ')
  body=$(awk '$0 == "pair_axes() {" {f=1; next} f && /^}$/ {print b; exit} f {b = b $0 "\n"}' "$AXIS")   # 닫는 줄까지 못 뽑으면 비어 아래 둘이 실패한다
  assert_contains "$body" 'python3 "$HERE/verdict.py" --emit-args --differential "$RD/differential.yaml"' "D5: 사본이 있으면 그 사본으로 차등 결과 줄"
  assert_contains "$body" 'python3 "$HERE/verdict.py" --emit-args --reason error-axis' "D5: 사본이 없으면 error-axis 차등 결과 줄"
  # D5 펜스를 실제로 돌린다 — 짝짓기 스크립트는 정해진 출력과 rc 를 내는 대역, verdict.py 는 진짜다.
  fake="$T/fakeplug"; mkdir -p "$fake/scripts" "$T/memo"; cp "$V" "$fake/scripts/verdict.py"; cp -p "$AXIS" "$fake/scripts/"
  printf '#!/bin/sh\nif [ "${STUB_RC:-0}" != 0 ]; then exit "$STUB_RC"; fi\nprintf "adapters: [bash]\\nverdict_input:\\n  confirmed_product_defect: true\\ndegrade_causes: [silent-drop]\\nnew_failures: 2\\nper_adapter:\\n  - runner: bash\\n    counts: {still_green: 3, new_regression: 2, pre_existing: 0, fixed: 0, new_test_green: 0, new_test_red: 0, silent_drop: 1, baseline_unrunnable: 0}\\n"\n' > "$fake/scripts/diff-test-results.py"
  chmod +x "$fake/scripts/diff-test-results.py"
  printf '%s\n' "$d5" | sed -e "s|<memo>|$T/memo|g" -e 's/<N>/1/g' -e "s/<session-id>/$SID/g" \
    -e 's/<기준선 커밋>/b0/g' -e 's/<HEAD 커밋>/h0/g' > "$T/d5.sh"
  out=$(cd "$R" && CLAUDE_PLUGIN_ROOT="$fake" bash "$T/d5.sh" 2>/dev/null)
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "qg-verdict-args: --new-failures 2-partial --defect --reason silent-drop" "D5 실행: 마지막 줄이 사본에서 낸 차등 결과 줄"
  out=$(cd "$R" && CLAUDE_PLUGIN_ROOT="$fake" STUB_RC=4 bash "$T/d5.sh" 2>/dev/null)
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "qg-verdict-args: --new-failures unmeasured --reason error-axis" "D5 실행: 짝짓기가 실패하면 error-axis 차등 결과 줄"
  # D7 — D5 에 닿지 못한 실행의 줄, SKILL 의 kill switch 펜스의 줄
  local d7 ks
  d7=$(section "$REF" '## D7 판정 입력' | fence_with '--emit-args')
  out=$(cd "$R" && CLAUDE_PLUGIN_ROOT="$PLUGIN_ROOT" bash -c "$d7" 2>/dev/null)
  assert_eq "$out" "qg-verdict-args: --new-failures unmeasured --reason error-axis" "D7 펜스: D5 전에 끝난 실행의 차등 결과 줄"
  ks=$(section "$SKILL" '## Differential test' | fence_with '--emit-args')
  out=$(cd "$R" && CLAUDE_PLUGIN_ROOT="$PLUGIN_ROOT" bash -c "$ks" 2>/dev/null)
  assert_eq "$out" "qg-verdict-args: --new-failures unmeasured --reason kill-switch" "kill switch 펜스: 차등 결과 줄"
  # 새 R24 문장은 절차에 한 번, 옛 두 문장은 없다
  assert_eq "$(grep -cxF -- '- R24 판정 인자는 숫자를 만든 직후의 펜스가 낸 줄(`qg-verdict-args:`)의 글자 그대로다 — 모델은 숫자를 고르거나 옮겨 적지 않고 그 줄을 판정 펜스에 붙인다.' "$REF")" "1" \
    "R24: 새 문장이 지킬 것 목록에 줄 전체로 한 번 있다"
  # 옛 두 문장은 따옴표를 끊어 둔다 — 금지 문장 grep 이 이 락 자신을 세지 않는다(런타임 값은 이어진 문장이다).
  assert_eq "$(cat "$REF" "$SKILL" - <<< "$MOVED_TEXT" | grep -c '판정은 기계 출력을 직접'' 읽고')" "0" "R24: 옛 R24 문장(판정이 기계 출력을 읽는다는 뜻)이 절차 · SKILL 에 없다"
  assert_eq "$(cat "$REF" "$SKILL" - <<< "$MOVED_TEXT" | grep -c '사본을 직접'' 읽어 정한다')" "0" "R24: 옛 D7 문장(verdict.py 가 사본을 읽어 판정한다는 뜻)이 절차 · SKILL 에 없다"
}

case_scope_e2e_producers() {
  local out
  local tree
  tree=$(awk '/^\*\*P2b — /{f=1} /^\*\*P3 — /{f=0} f' "$SKILL" | fence_with 'run_start.sh" review-tree')
  assert_eq "$(printf '%s\n' "$tree" | tail -n 1)" '"$QG/scripts/run_start.sh" review-tree --session "<session-id>"' "범위 결과 줄: 리뷰 트리 펜스가 run_start.sh 를 부르고 끝난다"
  assert_eq "$(awk '/^make_review_tree\(\) \{$/{f=1;next} f&&/^}$/{exit} f' "$PLUGIN_ROOT/scripts/run_start.sh" | tail -n 1)" "  printf 'qg-verdict-args: --sha %s\\n' \"\$(git rev-parse --short \"\$(sed -n 's/^end: //p' \"\$rs\")\")\"" \
    "범위 결과 줄: 그 부름의 마지막 줄이 끝 커밋의 짧은 이름을 낸다"
  local e6
  e6=$(section "$SKILL" '## e2e 결과 줄' | fence_with 'qg-verdict-args: --e2e')
  assert_eq "$e6" "printf 'qg-verdict-args: --e2e %s%s\\n' '<e2e 칸>' '<뒤집음>'" "e2e 결과 줄 펜스(E6)"
  assert_not_contains "$(section "$SKILL" '## e2e'; section "$SKILL" '## e2e 결과 줄')" '%q' "e2e 결과 줄은 printf %q 를 쓰지 않는다"
  out=$(printf '%s\n' "$e6" | sed -e "s/<e2e 칸>/꺼짐(kill switch)/" -e "s/<뒤집음>/ --e2e-overridden/" | bash 2>&1)
  assert_eq "$out" "qg-verdict-args: --e2e 꺼짐(kill switch) --e2e-overridden" "E6 실행: 칸과 뒤집음 표시"
  run_verdict bash final-verdict "QG_ARGS_R=$R_LINE" "QG_ARGS_D=$D_LINE" "QG_ARGS_S=$NOT_RANGE" "QG_ARGS_E=$out"
  assert_contains "$LINE" ' · e2e 꺼짐(kill switch) (사람이 뒤집음) · ' "E6 이 낸 줄을 최종 판정 펜스가 받는다"
  local e2e e6p
  # 범위 모드의 갈래는 걷기 파일을 읽으라는 줄보다 앞, 본문에 있다 — 그 파일을 열지 않고 정한다.
  e2e=$(awk '$0 == "## e2e" {on=1; next} on && (/^## / || /^Read /) {exit} on' "$BODY")
  assert_eq "$(printf '%s\n' "$e2e" | grep -c '^범위 모드는 .*건너뛰고 e2e 칸을 `안 함` 으로 둔 채 `finish\.md` 의 E6 으로 간다')" "1" "e2e: 범위 모드만 걷기 없이 E6 을 돈다"
  e6p=$(section "$SKILL" '## e2e 결과 줄')
  assert_contains "$e6p" '걷기를 건너뛰었든(범위 모드 — 칸은 `안 함`)' "E6: 어느 길로 판정에 가든 돈다"
  assert_contains "$e6p" '시나리오가 여럿이면 e2e 단계가 e2e 칸을 정한 걷기를 정하고,' "E6: 여러 시나리오의 「사람이 뒤집음」은 e2e 단계가 정한다"
  assert_contains "$(section "$PLUGIN_ROOT/references/e2e.md" '## 6. 게이트 결과 → e2e 칸')" '뒤집은 걷기를 뒤집기 전 판정안으로 되돌려 다시 합쳤을 때 칸이 달라지면' "e2e.md 6 절이 그 걷기를 정한다"
}

case_readme_limits() {
  local lim
  lim=$(section "$README" '## 한계')
  [ -n "$lim" ] && ok "README 에 한계 절이 있다" || no "README 에 한계 절이 없다"
  assert_contains "$lim" 'qg 는 최종 판정 수치를 레포 코드가 돌기 전 또는 만든 직후에 읽어 지킨다. 중간 단계와 레포 코드가 남긴 프로세스의 영향은 막지 않는다. 판정 뒤 게시 단계(게시를 시도할지는 `range-scope.txt` 유무로 정하고, 이미 게시했는지는 GitHub 에 같은 본문의 댓글이 있는지로 정한다 — result.md 의 `## 게시` 줄은 읽지 않는다)도 같다' \
    "README 한계: 설계 §7 의 문장 — 「이미 게시함」 은 GitHub 이 정한다(R7 §2)"
  assert_not_contains "$lim" '`## 게시` 줄로 정한다' \
    "README 한계 음성: 게시 여부를 결과 파일의 게시 줄로 정한다던 옛 문장이 없다(양성 짝: GitHub 에 같은 본문의 댓글)"
}

for c in case_final_verdict_ignores_tampered_session case_positive_control_slots_are_used case_unmeasured_forms_reach_the_verdict_line case_bad_lines_fail_closed \
         case_forged_line_is_not_expanded case_restore_line_cannot_loosen case_trivia_and_scope_empty_fences \
         case_scope_line_lost case_not_a_range case_planted_folder case_stale_verdict_out case_slots case_where_and_how_it_is_called \
         case_review_axis_synthesis_precedes_the_differential_test case_differential_line_producers \
         case_scope_e2e_producers case_readme_limits; do
  echo "== $c"; "$c"
done
finish
