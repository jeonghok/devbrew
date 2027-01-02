#!/usr/bin/env bash
# test_differential_procedure.sh — 차등 테스트 절차 문서와 파이프라인 SKILL 의 판정 입력 배선.
# 요구: R6 · R18 · R22 · R24 — 절차 reference(differential-test.md)의 지킬 것 목록. 지원 파일의 공시 꼬리 · 공유 스위트 잠금.
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
REF="$PLUGIN_ROOT/skills/quality-pipeline/references/differential-test.md"
BODY="$PLUGIN_ROOT/skills/quality-pipeline/SKILL.md"
. "$SCRIPT_DIR/lib/reconstruct-skill.sh"
SKILL="$(reconstruct_skill_md "$BODY" differential-test.md)" || { echo "FAIL: 본문과 단계 파일을 되붙이지 못했다 — 아래 확인이 공허하다"; exit 1; }
trap 'rm -f "$SKILL"' EXIT
MOVED_TEXT="$(moved_text)" || { echo "FAIL: 펜스에서 옮긴 스크립트를 읽지 못했다 — 아래 확인이 공허하다"; exit 1; }
REF_ALL="$(cat "$REF")"$'\n'"$MOVED_TEXT"   # 절차에 「없다」 를 보는 확인은 펜스에서 옮긴 스크립트까지 본다
VERDICT="$PLUGIN_ROOT/scripts/verdict.py"
AXIS="$PLUGIN_ROOT/scripts/differential_axis.sh"   # D1 · D2 · D5 펜스가 부르는 스크립트
. "$(cd "$SCRIPT_DIR/../../.." && pwd)/shared/tests/assert.sh"

has_line() { grep -qxF -- "$2" "$1"; }
section() { awk -v h="$2" '$0 == h {on=1; next} on && /^## /{exit} on' "$1"; }
# axis_fn <함수> — 그 스크립트의 함수 본문(들여쓰기 한 단을 걷는다). axis_fence <절 머리> — 그 절에서 스크립트를 부르는 펜스의 본문.
axis_fn() { awk -v h="$1() {" 'index($0, h) == 1 {f=1; next} f && /^}$/{exit} f' "$AXIS" 2>/dev/null | sed 's/^  //'; }
axis_fence() { section "$REF" "$1" | awk '/^```bash$/{f=1; b=""; next} f && /^```$/{f=0; if (b ~ /\/scripts\/differential_axis\.sh"/) {printf "%s", b; exit}; next} f{b=b $0 "\n"}'; }

# R18 — 짝짓기가 실패하면 error-axis 다. 표의 행이 그 대응을 싣고, verdict.py 가 그 사유를 not-certified 로 낸다.
case_R18_failed_pairing_routes_to_error_axis() {
  has_line "$REF" '| `diff_rc` 가 0 이 아니다 · 파일이 없다 · D5 전에 절차가 끝났다(D0 메모 실패 · D2 exit 4 포함) | `--reason error-axis` (R18) |' \
    && ok "R18: 판정 입력 표에 error-axis 행" || no "R18: 판정 입력 표에 error-axis 행이 없다"
  local out; out=$(python3 "$VERDICT" --reason error-axis)
  assert_eq "$(printf '%s\n' "$out" | sed -n '1,2p' | tr '\n' ' ')" "verdict: not-certified reason: error-axis " \
    "R18: --reason error-axis → not-certified (error-axis)"
}
# R22 — 오케스트레이터 쪽 kill switch: 절차 전체를 건너뛰고 kill-switch 사유를 싣는다.
case_R22_orchestrator_honors_kill_switch() {
  has_line "$REF" '| D0 의 kill switch | `--reason kill-switch` |' \
    && ok "R22: 판정 입력 표에 kill-switch 행" || no "R22: kill-switch 행이 없다"
  grep -qF '`DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 이면 이 절차 전체를 건너뛰고' "$REF" \
    && ok "R22: D0 이 스위치를 먼저 본다" || no "R22: D0 에 스위치 확인이 없다"
}
# R24 — 판정 인자는 숫자를 만든 직후의 펜스가 낸 줄의 글자 그대로다. Step 4 합성기는 D5 의 사본을 읽고,
# 차등 결과 줄은 D5 펜스 끝에서 verdict.py --emit-args 가 같은 사본으로 낸다. 원장 전사 경로가 없다.
case_R24_differential_line_comes_from_the_machine() {
  has_line "$REF" '| `diff_rc=0` 이고 `$RD/differential.yaml` 이 있다 | `--differential "$RD/differential.yaml"` |' \
    && ok "R24: Step 4 합성기의 차등 입력은 D5 가 남긴 세션 폴더 사본이다" || no "R24: 판정 입력 행이 없다"
  has_line "$REF" '- R24 판정 인자는 숫자를 만든 직후의 펜스가 낸 줄(`qg-verdict-args:`)의 글자 그대로다 — 모델은 숫자를 고르거나 옮겨 적지 않고 그 줄을 판정 펜스에 붙인다.' \
    && ok "R24: 지킬 것 목록이 새 뜻을 줄 전체로 싣는다" || no "R24: 새 R24 줄이 없다"
  assert_eq "$(grep -c 'R24 판정 인자는 숫자를 만든 직후의 펜스가 낸 줄' "$REF")" "1" "R24: 새 문장은 절차에 한 번이다"
  # 옛 두 문장은 따옴표를 끊어 둔다 — 금지 문장 grep 이 이 락 자신을 세지 않는다(런타임 값은 이어진 문장이다).
  assert_not_grep "$REF_ALL" '판정은 기계 출력을 직접'' 읽고' "R24: 옛 R24 문장(판정이 기계 출력을 읽는다는 뜻)이 없다"
  assert_not_grep "$REF_ALL" '사본을 직접'' 읽어 정한다' "R24: 옛 D7 문장(verdict.py 가 사본을 읽어 판정한다는 뜻)이 없다"
  assert_eq "$(axis_fence '## D5 짝짓기' | tail -n 1)" '"$QG/scripts/differential_axis.sh" pair --session "<session-id>" --memo "<memo>" --baseline "<기준선 커밋>" --head "<HEAD 커밋>"' \
    "R24: D5 펜스가 짝짓기 스크립트를 부르고 끝난다 — 그 뒤에 결과 줄을 바꾸는 것이 없다"
  local d5; d5=$(axis_fn pair_axes)
  assert_contains "$d5"$'\n<끝>' $'echo "diff_rc=$diff_rc"\nif [ "$diff_rc" -eq 0 ] && [ -f "$RD/differential.yaml" ]; then\n  python3 "$HERE/verdict.py" --emit-args --differential "$RD/differential.yaml"\nelse\n  python3 "$HERE/verdict.py" --emit-args --reason error-axis\nfi\n<끝>' \
    "R24: 짝짓기의 끝이 그 사본으로 차등 결과 줄을 내고, 사본이 없으면 error-axis 줄을 낸다"
  assert_contains "$(section "$REF" '## D7 판정 입력')" 'python3 "$QG/scripts/verdict.py" --emit-args --reason error-axis' "R24: D7 이 D5 에 닿지 못한 실행의 차등 결과 줄을 낸다"
  # $SKILL 은 본문과 다른 단계 파일을 되붙인 글이다 — 메모를 쓰는 differential-test.md 만 뺐다.
  assert_eq "$(grep -c '<memo>' "$SKILL")" "0" "R24 · K-3: 본문과 다른 단계 파일 어디에도 메모 경로 자리표시가 없다(합성기도 사본을 읽는다)"
  local s4; s4=$(awk '/^### Step 4 /{f=1} /^### Step 4\.5/{f=0} f' "$SKILL")
  assert_contains "$s4" '| `--differential "$RD/differential.yaml"` |' "Step 4: 합성기의 차등 입력은 세션 폴더 사본이다"
  assert_contains "$s4" 'RD="${TOP}/.claude/quality-gates/<session-id>"' "Step 4: 합성 펜스가 RD 를 정한다"
  local f n=0
  for f in "$REF" "$SKILL"; do
    grep -qE 'runtime-evidence|check_qa_ledger|floor:verification' "$f" && { n=$((n + 1)); echo "    전사 원장 흔적: $f"; }
  done
  grep -qE 'runtime-evidence|check_qa_ledger|floor:verification' <<< "$MOVED_TEXT" && { n=$((n + 1)); echo "    전사 원장 흔적: 옮긴 스크립트"; }
  assert_eq "$n" "0" "R24: 절차 · 옮긴 스크립트 · SKILL 에 전사 원장이 없다"
  assert_not_grep "$(cat "$SKILL"; printf '%s\n' "$MOVED_TEXT")" 'aggregate[._]yaml|\(new_regression\|new_test_red\)' \
    "R24: SKILL 은 옛 집계 파일을 읽거나 범주 카운트를 다시 세지 않는다(K 는 new_failures: 에서)"
  assert_contains "$d5" '"$HERE/diff-test-results.py" --assign' "R24 양성 짝: 짝짓기가 diff-test-results.py 를 부른다"
}
# 기록 펜스가 부르는 스크립트는 D5 가 세션 폴더에 남긴 사본을 그대로 붙인다(기록이지 판정 입력이 아니다 — 판정 펜스의 재읽기 부재는
# test_e2e_docs.sh 가 잰다). SKILL 펜스에 메모 경로 자리표시가 없다.
case_differential_copy_and_record_fence() {
  local d5; d5=$(axis_fn pair_axes)
  assert_contains "$d5" 'cp "$memo/diff-i1.yaml" "$RD/differential.yaml"' "D5 가 이 실행의 출력을 세션 폴더 사본으로 덮어쓴다"
  assert_contains "$d5" $'else\n  rm -f "$RD/differential.yaml"\nfi' "D5: 출력이 없거나 실패면 사본을 지운다(남은 값이 없다)"
  assert_contains "$d5" '|| { diff_rc=4; rm -f "$RD/differential.yaml"; }' "D5: 사본 복사가 실패하면 error-axis 로 가고 반쪽 사본을 지운다"
  assert_contains "$d5" 'cp "$memo/not-counted-i1.md" "$RD/differential-not-counted.md"' "D5 가 커버리지 제외 목록도 사본으로 둔다"
  assert_eq "$(axis_fn make_head_tree | grep -v '^local ' | head -n 1)" \
    'rm -f "$RD/differential.yaml" "$RD/differential-not-counted.md"' "D1: 시작에 세션 폴더에 남은 사본을 지운다"
  assert_contains "$(section "$REF" '## D2 후보와 배정')" '"<memo>/not-counted-i1.md"' \
    "D2: 커버리지로 세지 않는 목록을 메모 파일에 쓴다"
  assert_contains "$(section "$SKILL" '## Final verdict')" '"$QG/scripts/run_record.sh" --session "<session-id>" ' "기록 펜스가 기록 스크립트를 부른다"
  local rec; rec=$(cat "$PLUGIN_ROOT/scripts/run_record.sh")
  assert_contains "$rec" 'cat "$RD/differential.yaml"' "기록 스크립트: ## 차등 테스트 에 사본을 그대로 붙인다"
  assert_contains "$rec" 'cat "$RD/differential-not-counted.md"' "기록 스크립트: 커버리지 제외 목록을 덧붙인다"
  local memo_in_fence
  memo_in_fence=$(awk '/^[ \t]*```bash$/{f=1; next} f && /^[ \t]*```$/{f=0} f && /<memo>/{print NR}' "$SKILL")
  assert_eq "$memo_in_fence" "" "K-3: SKILL 의 bash 펜스에 <memo> 자리표시가 없다"
}
# R6 — 메모를 지우는 부름(run_cleanup.sh finish)은 기록 펜스 뒤 · 게시 앞에 명시적으로 있고, D8 이 그 자리를 가리킨다.
case_R6_memo_drop_after_record_before_publish() {
  local rec d8 pub
  rec=$(grep -nF '"$QG/scripts/run_record.sh" --session "<session-id>" ' "$SKILL" | tail -1 | cut -d: -f1)
  d8=$(grep -nF '"$QG/scripts/run_cleanup.sh" finish --session "<session-id>" --memo ' "$SKILL" | head -1 | cut -d: -f1)
  pub=$(grep -n '^## Publish$' "$SKILL" | head -1 | cut -d: -f1)
  if [ -n "$rec" ] && [ -n "$d8" ] && [ -n "$pub" ] && [ "$rec" -lt "$d8" ] && [ "$d8" -lt "$pub" ]; then
    ok "R6: 메모를 지우는 펜스가 기록 펜스($rec) 뒤 · Publish($pub) 앞($d8)에 있다"
  else
    no "R6: 메모를 지우는 펜스의 위치 (기록=$rec 지우기=$d8 Publish=$pub)"
  fi
  assert_contains "$(cat "$PLUGIN_ROOT/scripts/run_cleanup.sh")" '"$HERE/qg-worktree.sh" memo-drop "$MEMO"' "그 스크립트가 memo-drop 을 부른다"
  d8=$(section "$REF" '## D8 실행 끝 — 메모 지우기')
  assert_contains "$d8" '`finish.md` 의 「실행 임시 폴더 지우기」 펜스' "D8 이 지우는 펜스를 가리킨다"
  assert_contains "$d8" '`--memo`' "D8 이 메모 경로를 넣을 자리를 말한다"
  assert_eq "$(section "$PLUGIN_ROOT/skills/quality-pipeline/references/finish.md" '## Final verdict' | grep -c '^\*\*실행 임시 폴더 지우기\.\*\*')" "1" "D8 이 가리키는 문단이 finish.md 에 하나 있다"
  assert_contains "$d8" '본문의 `## 멈출 때의 정리`' "D8 이 도중에 멈춘 실행의 자리도 가리킨다"
  assert_eq "$(section "$BODY" '## 멈출 때의 정리' | grep -cF '"$QG/scripts/run_cleanup.sh" stop --session "<session-id>" --memo ')" "1" "그 절이 메모를 지우는 부름을 하나 싣는다"
}
# SKILL 의 차등 절은 reference 를 읽고, 실행이 끝날 때 메모를 지우라고 말한다.
case_skill_section_wires_the_reference() {
  local sec; sec=$(section "$SKILL" '## Differential test')
  assert_contains "$sec" 'Read ${CLAUDE_PLUGIN_ROOT}/skills/quality-pipeline/references/differential-test.md' "SKILL: reference 를 읽는다"
  assert_contains "$sec" 'D8' "SKILL: 실행 끝 메모 지우기(D8)를 가리킨다"
  assert_contains "$(section "$REF" '## D7 판정 입력')" '`new_failures:`' "D7: 판정 줄의 차등 새 실패를 정하는 값에 new_failures: 가 든다"
  assert_contains "$sec" '`> [quality-gates] 차등 테스트가 DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1 로 꺼져 있다 — 이 실행은 not-certified (kill-switch) 다.`' \
    "SKILL: kill switch 공지 줄이 그대로 남았다(R22 오케스트레이터 쪽 공시)"
  assert_not_grep "$sec" 'probe|usable: no' "SKILL: 지운 probe 하위명령을 말하지 않는다"
}

# 절차는 D0~D8 아홉 단계이고, 지운 단계(옛 R-init~R8 · 갭 게이트)가 남지 않았다.
case_reference_steps_are_d0_to_d8() {
  local got; got=$(grep -oE '^## D[0-9]+ ' "$REF" | tr -d '# ' | tr '\n' ' ')
  assert_eq "$got" "D0 D1 D2 D3 D4 D5 D6 D7 D8 " "절차 단계 D0~D8 이 순서대로 하나씩"
  assert_eq "$(grep -c '§' <<< "$REF_ALL")" "0" "모델이 읽는 절차는 설계 문서의 절(§)을 가리키지 않는다 — 지킬 규칙은 절차 안에 있다"
  assert_not_grep "$REF_ALL" '^\*\*Step R|갭 게이트|baseline-cache|test-scope-validator' "옛 단계 · 지운 장치가 절차에 없다"
  assert_contains "$(cat "$REF")" '이 호출 결과가 authoritative 다' "호출 주체 불변식: 스크립트 호출 결과가 판정 입력의 유일한 출처다"
}
# 토픽 스코프 경로: 기준선은 경계, HEAD 축은 합친 커밋, 후보와 분모는 그 트리에서 센다.
# 토픽 값(head_commit · tree)은 topic-scope.txt 에서 읽는다.
case_topic_path_wiring() {
  local d0 d1
  d0=$(section "$REF" '## D0 실행 시작'); d1="$(axis_fn read_scope; axis_fn make_head_tree)"
  assert_eq "$(axis_fence '## D1 HEAD 축 트리' | tail -n 1)" '"$QG/scripts/differential_axis.sh" head-tree --session "<session-id>" --scope "<D0 의 스코프: topic | session | range>" --base "<D0 의 기준선 커밋>"' \
    "D1 펜스가 D0 의 스코프와 기준선 커밋을 스크립트에 넘기고 끝난다"
  assert_contains "$d1" 'S="$RD/topic-scope.txt"' "토픽: D1 이 이 실행의 스코프 파일을 읽는다"
  assert_contains "$d1" "hc=\$(sed -n 's/^head_commit: //p' \"\$S\")" "토픽: HEAD 축 커밋은 그 파일의 head_commit: 이다"
  assert_contains "$d1" 'create-head "$hc" "$SID" --topic "$key"' "토픽: HEAD 축 트리는 --topic 으로 다시 도출해 대조한다"
  assert_not_grep "$d0" 'create-head|head_commit' "토픽: D0(한 번)은 HEAD 축 값을 정하지 않는다"
  assert_contains "$d0" '기준선 커밋은 실행마다 하나로 고정된다' "기준선 고정과 그 공시가 D0 에 있다"
  assert_contains "$(cat "$REF")" '토픽 · 범위 스코프면 `--topic <boundary> <tree>` 를 붙인다' "토픽: 후보는 경계..트리"
  assert_contains "$(cat "$REF")" '(토픽 · 범위 스코프면 `--total --tree <tree>`' "토픽: 분모도 그 트리에서"
}

# D1 펜스를 실제로 돌린다 — 플러그인 루트는 호출을 기록하는 대역이다.
d1_fence() { axis_fence '## D1 HEAD 축 트리'; }
case_topic_axis_is_read_from_scope_file() {
  local T; T=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$T" ] || { no "mktemp 실패"; return; }
  git init -q "$T/r" && git -C "$T/r" -c user.email=t@t -c user.name=t commit -q --allow-empty -m init
  local SID=sidd1run01 RDX="$T/r/.claude/quality-gates/sidd1run01"; mkdir -p "$RDX" "$T/stub/scripts"
  printf '#!/bin/sh\nprintf "%%s\\n" "$*" >> "$STUB_LOG"\n[ -n "${STUB_FAIL:-}" ] && exit 2\necho /stub/head-tree\n' > "$T/stub/scripts/qg-worktree.sh"
  printf '#!/bin/sh\necho SEALED\n' > "$T/stub/scripts/seal-worktree.sh"
  chmod +x "$T/stub/scripts/qg-worktree.sh" "$T/stub/scripts/seal-worktree.sh"; cp -p "$AXIS" "$T/stub/scripts/"
  local F; F=$(d1_fence)
  [ -n "$F" ] && ok "D1 펜스를 뽑았다" || { no "D1 펜스가 없다"; rm -rf "$T"; return; }
  run_d1() {   # run_d1 <scope0> <base0> [STUB_FAIL]
    printf '%s\n' "$F" | sed "s/<session-id>/$SID/g; s/<D0 의 스코프: topic | session | range>/$1/g; s/<D0 의 기준선 커밋>/$2/g" > "$T/d1.sh"
    ( cd "$T/r" && CLAUDE_PLUGIN_ROOT="$T/stub" STUB_LOG="$T/log" STUB_FAIL="${3:-}" bash "$T/d1.sh" 2>/dev/null )
  }
  ts() { printf 'topic_key: k1\nstatus: ok\nboundary: %s\ntree: %s\nhead_commit: %s\n' "$1" "$3" "$2" > "$RDX/topic-scope.txt"; }
  local out n
  : > "$T/log"
  ts B1 H1 T1; out=$(run_d1 topic B1)
  assert_grep "$out" '^head_commit=H1$' "HEAD 축은 스코프 파일의 head_commit"
  assert_eq "$(tail -1 "$T/log")" "create-head H1 $SID --topic k1" "create-head --topic 에 그 값"
  out=$(run_d1 topic B1 1)
  assert_grep "$out" '^head_commit=-$' "트리를 못 만들면 HEAD 커밋은 - 다(찍어 둔 sha 를 넘기지 않는다)"
  assert_grep "$out" '^head_tree=$' "트리를 못 만들면 head_tree 는 비었다"
  n=$(wc -l < "$T/log")
  ts B2 H3 T3; out=$(run_d1 topic B1)
  assert_grep "$out" '^axis=mismatch$' "경계가 실행 시작과 다르면 축 불일치(error-axis)"
  rm -f "$RDX/topic-scope.txt"; out=$(run_d1 topic B1)
  assert_grep "$out" '^axis=mismatch$' "topic → session 으로 바뀌면 축 불일치"
  assert_eq "$(wc -l < "$T/log")" "$n" "축 불일치면 트리를 만들지 않는다"
  out=$(run_d1 session M1)
  assert_grep "$out" '^head_commit=SEALED$' "session: 봉인한 커밋이 HEAD 축이다"
  assert_eq "$(tail -1 "$T/log")" "create-head SEALED $SID" "session: create-head 는 --topic 없이 봉인 커밋을 받는다"
  ts M1 H4 T4; out=$(run_d1 session M1)
  assert_grep "$out" '^axis=mismatch$' "session → topic 으로 바뀌면 축 불일치"
  echo stale > "$RDX/differential.yaml"; echo stale > "$RDX/differential-not-counted.md"; run_d1 session M1 >/dev/null
  [ ! -e "$RDX/differential.yaml" ] && [ ! -e "$RDX/differential-not-counted.md" ] \
    && ok "D1 은 축 불일치여도 남은 사본을 먼저 지운다" || no "D1 이 남은 사본을 남겼다"
  rm -rf "$T"
}

# D3/D4 밖의 조사용 실행은 허용하되 표시하고 판정에 넣지 않는다. kill switch 는 그것도 막는다(R22).
case_AC28_investigation_runs_are_marked_and_never_feed_the_verdict() {
  local d2; d2=$(awk '/^## D2 /{f=1;next} f&&/^## /{exit} f' "$REF")
  assert_not_grep "$REF_ALL" 'D3/D4 밖에서 스위트를 돌리지 않는다' "조사용 실행 금지 문장이 없다"
  assert_file_grep "$REF" '돌리기 전에 조사용 실행이고 판정에 쓰지 않는다는 것과 돌릴 명령을 알리고' "돌리기 전에 조사용 실행임과 명령을 알린다"
  assert_file_grep "$REF" 'DISABLE_DIFFERENTIAL_TEST=1` 이면 조사용 실행도' "kill switch 는 조사용 실행도 막는다(보안 — 양성 짝)"
  assert_contains "$d2" 'D3/D4 밖에서 스위트나 테스트를 돌릴 수 있다 — 원인을 찾는 조사용이다.' "D2: 조사용 실행 허용 문장(금지 문장 부재의 양성 짝)"
  assert_contains "$d2" '결과를 판정 입력 어디에도(배정 · 커버리지로 세지 않을 목록 · 행 파일 · D5 · 합성기) 넣지 않고, D3/D4 의 트리(기준선 · head 트리)에서는 돌리지 않는다.' \
    "D2: 결과는 판정 입력 어디에도 넣지 않는다"
  assert_contains "$d2" '`DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 이면 조사용 실행도 하지 않는다 — 저장소 코드를 호스트에서 돌리기 때문이다.' \
    "D2: kill switch 가 켜져 있으면 조사용 실행도 하지 않는다(문장 전체 — R22)"
  # 부분 문자열 락은 문장 끝 뒤 부정(「다만 …」)을 못 잡는다 — 조사용 실행 문단은 한 줄이라 줄 전체로 한 번 더 잰다.
  assert_eq "$(printf '%s\n' "$d2" | grep -cxF -- 'D3/D4 밖에서 스위트나 테스트를 돌릴 수 있다 — 원인을 찾는 조사용이다. 돌리기 전에 조사용 실행이고 판정에 쓰지 않는다는 것과 돌릴 명령을 알리고, 결과를 판정 입력 어디에도(배정 · 커버리지로 세지 않을 목록 · 행 파일 · D5 · 합성기) 넣지 않고, D3/D4 의 트리(기준선 · head 트리)에서는 돌리지 않는다. `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 이면 조사용 실행도 하지 않는다 — 저장소 코드를 호스트에서 돌리기 때문이다.')" "1" \
    "D2: 조사용 실행 문단이 줄 전체 그대로다(끝에 덧붙인 단서 · 부정이 없다)"
  # 스위치가 켜지면 레퍼런스를 읽지 않는다 — D2 의 금지문은 그때 안 읽힌다. 켜진 실행이 읽는 SKILL 문단이 같은 금지를 실어야 한다.
  local sk; sk=$(section "$SKILL" "## Differential test" | awk '/^\*\*Kill switch — /{f=1} f&&/^$/{exit} f')
  assert_contains "$sk" '조사용 실행(레퍼런스 D2)도 하지 않는다 — 이 실행 어디에서도 저장소의 스위트나 테스트를 돌리지 않는다. 1a 는 스위치와 무관하게' \
    "SKILL 의 kill switch 문단(스위치가 켜진 실행이 읽는 자리)이 조사용 실행도 막는다 — 바로 뒤가 1a 문장이라 끝에 덧붙인 예외를 잡는다"
}

# 한 실행은 한 번 지난다 — 절차 reference 에 반복 · 다시 돌기 낱말이 없고(부재), 절 머리가 반복 표지 없이 선다(양의 짝).
# 지원 파일(배정의 support 행) 때문에 테스트를 더 돌린다는 알림 · 고른 수 · 실행 제외.
case_disclosure_suffix() {
  local d2 d3 d4 d7 tail_line
  d2=$(section "$REF" '## D2 후보와 배정'); d3=$(section "$REF" '## D3 HEAD 축 실행')
  d4=$(section "$REF" '## D4 기준선 축 — 아직 돌지 않은 unit 만'); d7=$(section "$REF" '## D7 판정 입력')
  tail_line=$(printf '%s\n' "$d2" | grep -F '테스트 폴더의 테스트 아닌 파일이 그 행 수만큼 바뀌어 그 폴더의 테스트를 함께 돌린다는 것도 알린다')
  [ -n "$tail_line" ] && ok "disclosure_suffix: D2 가 지원 파일 때문에 테스트를 더 돌린다고 알린다" || no "disclosure_suffix: D2 에 지원 파일 때문에 테스트를 더 돌린다고 알리는 말이 없다"
  assert_contains "$tail_line" '`support` 행' "disclosure_suffix: 알리는 파일 수는 support 행 수다(같은 줄)"
  assert_contains "$tail_line" '0 이면 알리지 않는다' "disclosure_suffix: 0 이면 알리지 않는다(같은 줄)"
  assert_grep "$(tr '\n' ' ' <<< "$d2")" '계획을 알린다 — 고른 영향 테스트의 수와 전체 테스트의 수, .*고른 수는 배정 파일의 행 가운데 `support` 행을 뺀 수다' "disclosure_suffix: 고른 수와 전체 수를 알리고, 고른 수는 support 행을 뺀 수다"
  assert_contains "$d2" '전체 수는 `--total` 의 출력이다' "disclosure_suffix: 전체 수는 --total 의 출력이다"
  assert_contains "$d2" '`total rc=0` 줄 바로 앞의 숫자' "disclosure_suffix: 전체 수를 어디서 읽는지 댄다"
  assert_contains "$d2" '`<unit>\t<runner|unclaimed|support>\t<granularity>`' "disclosure_suffix: 배정 행 꼴이 support 를 싣는다"
  assert_contains "$d3" '배정 파일의 러너마다(unclaimed · support 제외)' "disclosure_suffix: D3 은 support 를 러너로 돌리지 않는다"
  assert_not_contains "$d3" '(unclaimed 제외)' "disclosure_suffix: D3 의 옛 제외 괄호가 없다"
  assert_contains "$d4" '(unclaimed · support 제외)' "disclosure_suffix: D4 도 support 를 러너로 돌리지 않는다"
  assert_contains "$d7" '`support:`' "disclosure_suffix: D7 이 차등 출력의 support 목록을 싣는다"
  assert_contains "$d7" '`support_tests:`' "disclosure_suffix: D7 이 그 때문에 더한 테스트 수를 싣는다"
}
case_one_pass_vocabulary() {
  local tok n
  for tok in 'iteration' 'Retry' 'excluded.md' 'extra-iterations.md' '제외 패치' '추가 반복'; do
    n=$(grep -cF -- "$tok" <<< "$REF_ALL"); assert_eq "$n" "0" "절차 reference 와 옮긴 스크립트에 '$tok' 이 없다"
  done
  for tok in '## D0 실행 시작' '## D1 HEAD 축 트리' '## D2 후보와 배정' '## D5 짝짓기'; do
    n=$(grep -cxF -- "$tok" "$REF"); assert_eq "$n" "1" "절 머리 '$tok' 가 한 번 선다(반복 표지 없이)"
  done
}

# ── 공유 스위트 잠금 ─────────────────────────────────────────────────
OVL_RESULT_HEAD='- 겹침: 차등 테스트가 다른 전체 테스트와 겹쳐 돌았다 — 결과가 경합일 수 있다('
# 테스트를 돌리는 `run` 줄은 모두 감싸개를 거친다 — 도출: 절차 문서에서 `run-test-selection.sh" run` 이 든 줄 전부.
case_run_lines_wrapped() {
  local lines n bad
  lines=$(grep -F 'run-test-selection.sh" run ' "$REF")
  n=$(printf '%s\n' "$lines" | grep -c .)
  [ "$n" -ge 5 ] && ok "run_lines_wrapped: run 줄 ${n}개를 도출했다(D3 · D4 · flaky)" || no "run_lines_wrapped: run 줄 도출이 ${n}개뿐이다"
  bad=$(printf '%s\n' "$lines" | grep -vF '"$QG/scripts/with-suite-lock.sh" "$RD" -- "$QG/scripts/run-test-selection.sh" run ')
  assert_eq "$bad" "" "run_lines_wrapped: 모든 run 줄이 with-suite-lock.sh \"\$RD\" -- 뒤에 있다"
  bad=$(grep -F 'run-test-selection.sh" run ' <<< "$MOVED_TEXT" | grep -vF '"$HERE/with-suite-lock.sh" "$RD" -- "$HERE/run-test-selection.sh" run ')
  assert_eq "$bad" "" "run_lines_wrapped: 펜스에서 옮긴 스크립트에도 감싸지 않은 run 줄이 없다"
  local sec
  for sec in '## D3 HEAD 축 실행' '## D4 기준선 축 — 아직 돌지 않은 unit 만' '## D5 짝짓기'; do
    assert_contains "$(section "$REF" "$sec")" '"$QG/scripts/with-suite-lock.sh" "$RD" -- "$QG/scripts/run-test-selection.sh" run ' "run_lines_wrapped: ${sec} 에 감싼 run 줄이 있다"
  done
  # 감싼 줄이 든 펜스는 RD 를 정한다 — 펜스마다 따로 돈다
  local fences; fences=$(awk '/^```bash$/{f=1;b="";next} f&&/^```$/{f=0; if (b ~ /with-suite-lock/) {n++; if (b !~ /\nRD="\$\{TOP\}\/\.claude\/quality-gates\/<session-id>"\n/) print "no-rd"}; next} f{b=b "\n" $0} END{print n " fences"}' "$REF")
  assert_eq "$fences" "3 fences" "run_lines_wrapped: 감싼 줄이 든 펜스 셋이 모두 RD 를 정한다"
}
case_sequential_sentence() {
  assert_contains "$(section "$REF" '## D3 HEAD 축 실행')" '`$RD/suite-lock-path.txt` 가
있으면 테스트 명령을 나란히 돌리지 않고 하나씩 돌린다 — 러너가 둘이어도 같다.' "sequential_sentence: 잠금 자리가 있으면 하나씩 돌린다 — 러너가 둘이어도"
  assert_contains "$(section "$REF" '## D3 HEAD 축 실행')" '그대로 보인다' "sequential_sentence: 감싸개의 겹침 줄을 그대로 보인다"
}
# 러너 둘인 작은 리포에서 D3 펜스를 러너마다 문서 차례대로 돌린다 — 이 실행이 쥔 잠금을 겹침으로 세지 않는다.
d3_fence() { awk '$0 == "## D3 HEAD 축 실행" {on=1; next} on && /^## /{exit} on && /^```bash$/{f=1; b=""; next} on && f && /^```$/{f=0; if (b ~ /run-test-selection.sh" run/) {printf "%s", b; exit}; next} on && f {b=b $0 "\n"}' "$REF"; }
case_two_runners_sequential_no_overlap() {
  local T; T=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$T" ] || { no "mktemp 실패"; return; }
  local R="$T/r" SID=sidseq0001 F
  mkdir -p "$R/tests" "$T/locks" "$T/memo"
  printf '#!/bin/sh\nexit 0\n' > "$R/tests/test_a.sh"; chmod +x "$R/tests/test_a.sh"
  printf 'import unittest\n\n\nclass T(unittest.TestCase):\n    def test_ok(self):\n        self.assertTrue(True)\n' > "$R/tests/test_b.py"
  git -C "$R" init -q && git -C "$R" add -A && git -C "$R" -c user.email=t@t -c user.name=t -c commit.gpgsign=false commit -q -m init \
    && git -C "$R" worktree add -q --detach "$T/head" HEAD   # 러너는 일회용 detached 트리에서만 돈다(D1 의 HEAD 축 트리처럼)
  local RDX="$R/.claude/quality-gates/$SID"; mkdir -p "$RDX"; printf '%s\n' "$T/locks/lk" > "$RDX/suite-lock-path.txt"
  F=$(d3_fence)
  [ -n "$F" ] && ok "two_runners: D3 펜스를 뽑았다" || { no "two_runners: D3 펜스가 없다"; rm -rf "$T"; return; }
  local runner unit err=""
  for runner in shell unittest; do
    case "$runner" in shell) unit=tests/test_a.sh ;; unittest) unit=tests/test_b.py ;; esac
    printf '%s\n' "$F" | sed -e "s|<session-id>|$SID|g" -e "s|<head_tree>|$T/head|g" -e "s|<memo>|$T/memo|g" -e "s|<runner>|$runner|g" \
      -e "s|<fail·error 인 unit>\.\.\.|$unit|g" -e "s|<unit>\.\.\.|$unit|g" > "$T/d3-$runner.sh"
    ( cd "$R" && CLAUDE_PLUGIN_ROOT="$PLUGIN_ROOT" bash "$T/d3-$runner.sh" ) >/dev/null 2>"$T/d3-$runner.err"
    err="$err$(cat "$T/d3-$runner.err")"
  done
  assert_grep "$(cat "$T/memo/head-shell-i1.tsv" 2>/dev/null)" '^tests/test_a\.sh	pass	' "two_runners: shell 러너가 돌았다(행 pass)"
  assert_grep "$(cat "$T/memo/head-unittest-i1.tsv" 2>/dev/null)" '^tests/test_b\.py	pass	' "two_runners: unittest 러너가 돌았다(행 pass)"
  [ ! -e "$RDX/suite-overlap.txt" ] && ok "two_runners: 겹침 기록이 없다" || no "two_runners: 겹침 기록이 생겼다: $(cat "$RDX/suite-overlap.txt")"
  assert_not_contains "$err" '겹쳐 돈다' "two_runners: 겹침 줄이 없다"
  assert_eq "$(python3 "$PLUGIN_ROOT/scripts/suite_lock.py" show --lock "$T/locks/lk")" "스위트 잠금: 비어 있음" "two_runners: 끝난 뒤 잠금이 비었다"
  rm -rf "$T"
}
# 기록 펜스를 뽑아 겹침 기록 있음 · 없음으로 돌린다 — `## 차등 테스트` 에 겹침 줄이 하나 · 없다.
record_fence() { section "$SKILL" '## Final verdict' | awk '/^```bash$/{f=1;b="";next} f&&/^```$/{f=0; if (b ~ /run_record\.sh/) {printf "%s", b; exit}; next} f{b=b $0 "\n"}'; }
run_record() {   # run_record <디렉토리> <겹침 기록 내용 | -> [절 머리] [겹침 기록 권한] → 그 디렉토리 result.md 의 그 절(기본 `## 차등 테스트`)을 낸다
  local d="$1" sid=sidrec0001 rd
  mkdir -p "$d"; git -C "$d" init -q && git -C "$d" -c user.email=t@t -c user.name=t -c commit.gpgsign=false commit -q --allow-empty -m init
  rd="$d/.claude/quality-gates/$sid"; mkdir -p "$rd"
  record_fence | sed -e "s/<8 hex>/deadbeef/g" -e "s/<session-id>/$sid/g" -e "s|<Step 3 의 RV 절대 경로>|$d|g" > "$d/rec.sh"
  printf 'verdict: clean\nqg: clean · 막는 지적 0 · 선택 0 · 차등 새 실패 0 · e2e 안 함 · abc1234\n' > "$rd/verdict.out"
  printf -- '---\nsession_id: "%s"\n---\n\n# qg result\n' "$sid" > "$rd/result.md"
  printf 'new_failures: 0\n' > "$rd/differential.yaml"
  [ "$2" = "-" ] || printf '%s' "$2" > "$rd/suite-overlap.txt"
  [ -z "${4:-}" ] || chmod "$4" "$rd/suite-overlap.txt"
  (cd "$d" && CLAUDE_PLUGIN_ROOT="$PLUGIN_ROOT" bash "$d/rec.sh") >/dev/null 2>&1
  awk -v h="${3:-## 차등 테스트}" '$0==h{f=1;next} f&&/^## /{exit} f' "$rd/result.md"
}
case_overlap_line_in_result() {
  local T; T=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$T" ] || { no "mktemp 실패"; return; }
  [ -n "$(record_fence)" ] && ok "overlap_line_in_result: 기록 펜스를 뽑았다" || { no "overlap_line_in_result: 기록 펜스가 없다"; rm -rf "$T"; return; }
  local out
  out=$(run_record "$T/busy" "$(printf 'busy\tmerge_check feature/x\t2026-11-27 01:02:03\nunusable\t-\t-\n')")
  assert_eq "$(printf '%s\n' "$out" | grep -cF -- "$OVL_RESULT_HEAD")" "1" "overlap_line_in_result: 겹쳤으면 ## 차등 테스트 에 겹침 줄이 하나다"
  assert_contains "$out" "${OVL_RESULT_HEAD}잠금 주인: merge_check feature/x · 2026-11-27 01:02:03)" "overlap_line_in_result: 첫 겹침의 주인 · 잡은 시각"
  assert_contains "$out" "new_failures: 0" "overlap_line_in_result: 차등 사본이 그대로 붙는다(겹침 줄은 그 뒤)"
  out=$(run_record "$T/unusable" "$(printf 'unusable\t-\t-\n')")
  assert_eq "$(printf '%s\n' "$out" | grep -xF -- "${OVL_RESULT_HEAD}잠금을 쓸 수 없었다)" | grep -c .)" "1" "overlap_line_in_result: 쓸 수 없었으면 괄호 안이 「잠금을 쓸 수 없었다」"
  out=$(run_record "$T/none" -)
  assert_contains "$out" "new_failures: 0" "overlap_line_in_result: 겹침 기록이 없을 때도 기록 펜스가 돌았다(양성 짝)"
  assert_eq "$(printf '%s\n' "$out" | grep -cF -- '- 겹침:')" "0" "overlap_line_in_result: 겹치지 않았으면 겹침 줄이 없다"
  assert_overlap_unconfirmed "$(run_record "$T/empty" '')" "빈 겹침 기록"
  assert_overlap_unconfirmed "$(run_record "$T/blank" "$(printf '\nbusy\tx\t2026-11-27 01:02:03')")" "첫 줄이 빈 겹침 기록"
  assert_overlap_unconfirmed "$(run_record "$T/cut" bus)" "첫 줄이 쓰다 끊긴 겹침 기록"
  mkdir -p "$T/link/.claude/quality-gates/sidrec0001" && ln -s "$T/link/nowhere" "$T/link/.claude/quality-gates/sidrec0001/suite-overlap.txt"
  assert_overlap_unconfirmed "$(run_record "$T/link" -)" "가리키는 곳이 없는 링크인 겹침 기록"
  if [ "$(id -u)" = 0 ]; then echo "  SKIP: 읽을 수 없는 겹침 기록 — root 는 권한을 넘어 읽는다"
  else assert_overlap_unconfirmed "$(run_record "$T/noperm" "$(printf 'busy\tx\t2026-11-27 01:02:03\n')" '' 000)" "읽을 수 없는 겹침 기록"
  fi
  rm -rf "$T"
}
assert_overlap_unconfirmed() {   # assert_overlap_unconfirmed <## 차등 테스트 절> <경우>
  assert_eq "$(printf '%s\n' "$1" | grep -cF -- '- 겹침:')" "1" "overlap_line_in_result: $2 — 겹침 줄이 하나다"
  assert_eq "$(printf '%s\n' "$1" | grep -F -- '- 겹침:' | grep -cF -- '확인하지 못했다')" "1" "overlap_line_in_result: $2 — 그 줄은 확인하지 못했다고 말한다"
  assert_contains "$1" "new_failures: 0" "overlap_line_in_result: $2 — 차등 사본은 그대로 붙는다"
}
# 결과 파일 꼴의 정본(state-file-format.md 「## 형식」)도 기록 펜스가 쓰는 겹침 줄을 `## 차등 테스트` 에 적는다.
case_overlap_line_in_state_file_format() {
  local sff="$PLUGIN_ROOT/skills/quality-pipeline/references/state-file-format.md" blk
  blk=$(awk '$0=="## 차등 테스트"{f=1;next} f&&/^## /{exit} f' "$sff")
  [ -n "$blk" ] && ok "overlap_line_in_sff: 형식의 ## 차등 테스트 를 읽었다" || no "overlap_line_in_sff: 형식에 ## 차등 테스트 가 없다 — 아래 단언이 공허하다"
  assert_contains "$blk" "${OVL_RESULT_HEAD}잠금 주인: <이름> · <잡은 시각>)" "overlap_line_in_sff: 형식의 ## 차등 테스트 에 겹침 줄(주인 · 잡은 시각)"
  assert_contains "$blk" '괄호 안이 `잠금을 쓸 수 없었다`' "overlap_line_in_sff: 쓸 수 없었던 경우의 괄호 안"
  assert_contains "$blk" '`suite-overlap.txt`' "overlap_line_in_sff: 겹침 줄의 출처는 겹침 기록"
}
# 겹침은 알리되 판정을 바꾸지 않는다. verdict.py 는 겹침 기록을 입력으로 받지 않으므로 verdict.py 를 두 번 돌려
# 견주는 것은 실패할 수 없다 — 대신 겹침 기록이 판정에 닿을 수 있는 길 셋을 막는다:
#   (1) 기록 펜스를 겹침 기록 있음 · 없음으로 돌려 `## 판정` 절이 같다(겹침 줄은 `## 차등 테스트` 에만 붙는다)
#   (2) 판정 펜스(final-verdict 표지 사이)와 D5 펜스가 부르는 짝짓기(차등 결과 줄을 낸다)가 겹침 기록을 이름으로 들지 않는다
#   (3) scripts/ 아래 전부(하위 폴더 · shared 에서 링크로 싣는 스크립트 포함 — BSD grep -R 은 링크를 따라가지 않아
#       find -L 로 연다)에서 겹침 기록을 아는 파일은 감싸개(쓴다) · 리뷰 diff 의 상태 파일 거르기 · 기록(위 1 의 펜스가 부른다) · 준비(앞 실행의 것을 지운다)뿐이다
case_verdict_unchanged_with_overlap() {
  local T; T=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$T" ] || { no "mktemp 실패"; return; }
  local a b
  a=$(run_record "$T/none" - '## 판정')
  b=$(run_record "$T/busy" "$(printf 'busy\tx\t2026-11-27 01:02:03\n')" '## 판정')
  assert_contains "$a" 'qg: clean · 막는 지적 0' "verdict_unchanged_with_overlap: 겹침 기록 없이 돈 기록 펜스의 ## 판정 절을 읽었다(양성 짝)"
  assert_eq "$b" "$a" "verdict_unchanged_with_overlap: 겹침 기록이 있어도 ## 판정 절이 같다"
  assert_contains "$(run_record "$T/busy2" "$(printf 'busy\tx\t2026-11-27 01:02:03\n')")" "$OVL_RESULT_HEAD" "verdict_unchanged_with_overlap: 같은 기록으로 돈 펜스가 ## 차등 테스트 에는 겹침 줄을 붙인다(기록이 실제로 읽혔다)"
  local vf d5
  vf=$(awk '/<!-- final-verdict:begin -->/{f=1;next} /<!-- final-verdict:end -->/{exit} f' "$SKILL")
  d5="$(axis_fence '## D5 짝짓기'; axis_fn pair_axes)"
  assert_contains "$vf" 'run_verdict.sh" final ' "verdict_unchanged_with_overlap: 판정 펜스를 읽었다(양성 짝)"
  assert_contains "$d5" 'verdict.py" --emit-args --differential' "verdict_unchanged_with_overlap: D5 의 짝짓기를 읽었다(양성 짝)"
  assert_not_contains "$vf" 'suite-overlap' "verdict_unchanged_with_overlap: 판정 펜스가 겹침 기록을 읽지 않는다"
  assert_not_contains "$d5" 'suite-overlap' "verdict_unchanged_with_overlap: D5 펜스와 짝짓기가 겹침 기록을 읽지 않는다"
  local readers; readers=$(find -L "$PLUGIN_ROOT/scripts" -type f ! -path '*/__pycache__/*' -exec grep -lI 'suite-overlap' {} + 2>/dev/null | sed "s|$PLUGIN_ROOT/||" | LC_ALL=C sort | tr '\n' ' ')
  assert_eq "$readers" "scripts/review-diff.sh scripts/run_record.sh scripts/run_start.sh scripts/with-suite-lock.sh " "verdict_unchanged_with_overlap: scripts/ 아래 전부에서 겹침 기록을 아는 파일은 감싸개(쓴다) · 리뷰 diff 의 상태 파일 거르기 · 기록(## 차등 테스트 에 옮긴다) · 준비(지운다)뿐이다 — 판정 · 합성 스크립트는 읽지 않는다"
  assert_eq "$(grep 'suite-overlap' "$PLUGIN_ROOT/scripts/run_start.sh" | cut -c1-9)" "  stale=(" "verdict_unchanged_with_overlap: 준비에서 겹침 기록의 이름은 지우는 목록 한 줄에만 있다"
  rm -rf "$T"
}
# 앞 실행이 남긴 겹침 기록은 다음 실행의 P2 가 지운다 · 잠금 자리 파일은 setup 이 다시 쓴다.
case_stale_overlap_cleared() {
  local T; T=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$T" ] || { no "mktemp 실패"; return; }
  local SID=sidstale001 P2F
  git -C "$T" init -q && git -C "$T" -c user.email=t@t -c user.name=t -c commit.gpgsign=false commit -q --allow-empty -m init
  mkdir -p "$T/locks"
  P2F=$(awk '/^\*\*P2 — setup\.\*\*/{p=1} p&&/^```bash$/{f=1;next} f&&/^```$/{exit} f' "$SKILL")
  [ -n "$P2F" ] && ok "stale_overlap_cleared: P2 펜스를 뽑았다" || { no "stale_overlap_cleared: P2 펜스가 없다"; rm -rf "$T"; return; }
  local RDX="$T/.claude/quality-gates/$SID"
  run_p2() {   # run_p2 <인자> — $ARGUMENTS 자리에 인자를 넣어 P2 를 돈다
    printf '%s\n' "$P2F" | sed -e "s/<session-id>/$SID/g" -e "s|\$ARGUMENTS|$1|g" > "$T/p2.sh"
    ( cd "$T" && CLAUDE_PLUGIN_ROOT="$PLUGIN_ROOT" CLAUDE_CODE_SESSION_ID="$SID" bash "$T/p2.sh" ) >/dev/null 2>&1
  }
  run_p2 "--suite-lock $T/locks/lk"
  printf 'busy\told\t2000-01-01 00:00:00\n' > "$RDX/suite-overlap.txt"
  run_p2 "--suite-lock $T/locks/lk"
  [ ! -e "$RDX/suite-overlap.txt" ] && ok "stale_overlap_cleared: 앞 실행의 겹침 기록을 지웠다" || no "stale_overlap_cleared: 앞 실행의 겹침 기록이 남았다"
  assert_eq "$(cat "$RDX/suite-lock-path.txt" 2>/dev/null)" "$T/locks/lk" "stale_overlap_cleared: 잠금 자리 파일은 남는다(P2 의 지우기 목록이 지우지 않는다)"
  printf 'busy\told\t2000-01-01 00:00:00\n' > "$RDX/suite-overlap.txt"
  run_p2 ""
  [ ! -e "$RDX/suite-lock-path.txt" ] && ok "stale_overlap_cleared: 인자 없이 다시 부르면 잠금 자리 파일이 없다" || no "stale_overlap_cleared: 인자 없이 불렀는데 잠금 자리 파일이 남았다"
  [ ! -e "$RDX/suite-overlap.txt" ] && ok "stale_overlap_cleared: 인자 없는 실행에서도 겹침 기록을 지운다" || no "stale_overlap_cleared: 인자 없는 실행에 겹침 기록이 남았다"
  rm -rf "$T"
}

# ── D1 · D2 · D5 의 스크립트를 끝에서 끝으로 돌린다 ────────────────────────
# 작은 리포 하나를 케이스들이 나눠 쓴다. AXB(기준선) 와 AXH(HEAD) 는 트리가 다른 두 커밋이고, 짝짓기 · 판정 스크립트는 진짜다.
AXR=""; AXS=sidaxis001; ERR_AXIS=$'diff_rc=%s\nqg-verdict-args: --new-failures unmeasured --reason error-axis'
axis_repo() {
  [ -z "$AXR" ] || return 0
  AXR=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$AXR" ] && AXR=$(cd "$AXR" && pwd -P) || { no "mktemp 실패"; AXR=""; return 1; }
  trap 'rm -f "$SKILL"; chmod -R u+rwx "$AXR"; rm -rf "$AXR"' EXIT
  AXG="$AXR/r"; AXD="$AXG/.claude/quality-gates/$AXS"; AXM="$AXR/memo"
  mkdir -p "$AXG/tests" "$AXG/sub/deep" "$AXD"
  printf '#!/bin/sh\nexit 0\n' > "$AXG/tests/test_a.sh"; chmod +x "$AXG/tests/test_a.sh"; echo .claude/ > "$AXG/.gitignore"
  axg() { git -C "$AXG" -c user.email=t@t -c user.name=t -c commit.gpgsign=false "$@"; }
  axg init -q -b trunk && axg add -A && axg commit -qm base; AXB=$(axg rev-parse HEAD)
  printf '#!/bin/sh\nexit 1\n' > "$AXG/tests/test_a.sh"; axg commit -qam head; AXH=$(axg rev-parse HEAD)
  axg update-ref refs/remotes/origin/trunk "$AXB"; axg symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/trunk
}
# axis_memo <기준선 상태> <HEAD 상태> [기준선 커밋] [HEAD 커밋] — 배정과 두 축의 행이 든 메모를 새로 쓴다.
axis_memo() {
  rm -rf "$AXM"; mkdir -p "$AXM"
  printf 'tests/test_a.sh\tshell\tfile\n#qg-assign\tadapters=shell\trows=1\n' > "$AXM/assign-i1.tsv"
  printf 'tests/test_a.sh\t%s\t0\tper-unit\n#qg-rows\trunner=shell\tcommit=%s\trows=1\tflaky=0\n' "$1" "${3:-$AXB}" > "$AXM/baseline-shell.tsv"
  printf 'tests/test_a.sh\t%s\t0\tper-unit\n#qg-rows\trunner=shell\tcommit=%s\trows=1\tflaky=0\n' "$2" "${4:-$AXH}" > "$AXM/head-shell-i1.tsv"
}
# axis_stale — 앞 짝짓기가 남긴 두 사본을 심는다. 결과 줄에 새면 새 실패 99 로 드러난다.
axis_stale() { printf 'adapters: [shell]\nverdict_input:\n  confirmed_product_defect: false\ndegrade_causes: [silent-drop]\nnew_failures: 99\nper_adapter:\n  - runner: shell\n    counts: {still_green: 1}\n' > "$AXD/differential.yaml"; echo '- 앞 실행의 목록' > "$AXD/differential-not-counted.md"; }
# axis_run <절 머리> [옛 새]... — 그 절의 펜스를 채워 $AXC(리포 안의 폴더, 기본 맨 위)에서 $AXSH(기본 bash)로 돌린다. OUT · ERR · RC 를 채운다.
AXC=""; AXSH=bash
axis_run() {
  local b; b="$(axis_fence "$1")"; shift
  set -- '<session-id>' "$AXS" "$@"
  while [ $# -ge 2 ]; do b="${b//"$1"/$2}"; shift 2; done
  printf '%s\n' "$b" > "$AXR/fence.sh"; [ -n "$b" ] || echo 'echo "펜스를 뽑지 못했다" >&2; exit 99' > "$AXR/fence.sh"
  OUT=$(cd "$AXG/$AXC" && CLAUDE_PLUGIN_ROOT="$PLUGIN_ROOT" "$AXSH" "$AXR/fence.sh" 2>"$AXR/err"); RC=$?; ERR=$(cat "$AXR/err")
}
d1_run() { axis_run '## D1 HEAD 축 트리' '<D0 의 스코프: topic | session | range>' "$1" '<D0 의 기준선 커밋>' "$2"; }
d5_run() { axis_run '## D5 짝짓기' '<memo>' "${1:-$AXM}" '<기준선 커밋>' "${2:-$AXB}" '<HEAD 커밋>' "${3:-$AXH}"; }
not_as_root() { [ "$(id -u)" != 0 ] || { echo "  SKIP: $1 — root 는 권한을 넘어 읽고 쓴다"; return 1; }; }

case_pair_stale_copy() {
  axis_repo || return
  axis_memo pass fail; echo '- tests/test_old.sh — 옛 동작' > "$AXM/not-counted-i1.md"; axis_stale; d5_run
  assert_eq "$RC:$OUT" $'0:diff_rc=0\nqg-verdict-args: --new-failures 1 --defect' "pair_stale_copy: 짝짓기가 되면 이번 사본으로 결과 줄을 낸다(양성 짝)"
  cmp -s "$AXM/diff-i1.yaml" "$AXD/differential.yaml" && cmp -s "$AXM/not-counted-i1.md" "$AXD/differential-not-counted.md" \
    && ok "pair_stale_copy: 두 사본이 이번 메모의 것이다" || no "pair_stale_copy: 사본이 이번 메모와 다르다"
  axis_memo fail fail; d5_run
  assert_eq "$RC:$OUT" $'0:diff_rc=0\nqg-verdict-args: --new-failures 0' "pair_stale_copy: 양쪽 빨강은 새 실패가 아니다"
  assert_grep "$(cat "$AXD/differential.yaml")" '^resolution_disclosure: ' "pair_stale_copy: 양쪽 빨강을 사본이 공시한다"
  axis_memo pass pass; ln -s /dev/null "$AXM/diff-i1.yaml"; axis_stale; d5_run
  assert_eq "$RC:$OUT" "0:$(printf "$ERR_AXIS" 0)" "pair_stale_copy: 짝짓기의 출력이 비면 0 으로 끝나도 error-axis 다"
  [ ! -e "$AXD/differential.yaml" ] && ok "pair_stale_copy: 그때 빈 사본도 앞 사본도 없다" || no "pair_stale_copy: 출력이 비었는데 사본이 있다"
  axis_memo pass pass; rm "$AXM/head-shell-i1.tsv"; axis_stale; d5_run
  assert_eq "$RC:$OUT" "0:$(printf "$ERR_AXIS" 4)" "pair_stale_copy: 이번 짝짓기가 실패하면 결과 줄은 error-axis 다"
  assert_contains "$ERR" "행 파일이 없다" "pair_stale_copy: 짝짓기가 실패한 까닭을 낸다"
  [ ! -e "$AXD/differential.yaml" ] && [ ! -e "$AXD/differential-not-counted.md" ] && ok "pair_stale_copy: 앞 사본이 남지 않는다" || no "pair_stale_copy: 앞 사본이 남았다"
}
case_pair_cannot_drop() {
  axis_repo || return; not_as_root pair_cannot_drop || return
  local why
  for why in "짝짓기 실패" "복사 실패"; do
    axis_memo pass pass; axis_stale
    if [ "$why" = "짝짓기 실패" ]; then rm "$AXM/head-shell-i1.tsv"; else chmod 444 "$AXD/differential.yaml"; fi
    chmod 555 "$AXD"; d5_run; chmod 755 "$AXD"
    assert_eq "$RC:$OUT" "0:$(printf "$ERR_AXIS" 4)" "pair_cannot_drop: ${why} — 지우지 못한 앞 사본으로 만든 결과 줄을 내지 않는다"
    assert_grep "$ERR" "^rm: .*/differential\.yaml'?: " "pair_cannot_drop: ${why} — 지우지 못한 사본의 경로를 낸다"
    assert_contains "$(cat "$AXD/differential.yaml")" 'new_failures: 99' "pair_cannot_drop: ${why} — 전제: 앞 사본이 남아 있다"
  done
  rm -f "$AXD/differential.yaml" "$AXD/differential-not-counted.md"
}
case_memo_unreadable() {
  axis_repo || return
  axis_stale; d5_run "$AXR/no-such-memo"
  assert_eq "$RC:$OUT" "0:$(printf "$ERR_AXIS" 1)" "memo_unreadable: 메모가 없으면 error-axis"
  [ ! -e "$AXD/differential.yaml" ] && ok "memo_unreadable: 그때 앞 사본을 지운다" || no "memo_unreadable: 앞 사본이 남았다"
  not_as_root memo_unreadable || return
  axis_memo pass pass; axis_stale; chmod 000 "$AXM"; d5_run; chmod 755 "$AXM"
  assert_eq "$RC:$OUT" "0:$(printf "$ERR_AXIS" 1)" "memo_unreadable: 메모 폴더를 읽지 못하면 error-axis"
  assert_contains "$ERR" "$AXM" "memo_unreadable: 읽지 못한 메모의 경로를 낸다"
  [ ! -e "$AXD/differential.yaml" ] && ok "memo_unreadable: 읽지 못할 때도 앞 사본을 지운다" || no "memo_unreadable: 읽지 못했는데 앞 사본이 남았다"
  chmod 000 "$AXM/baseline-shell.tsv"; axis_stale; d5_run; chmod 644 "$AXM/baseline-shell.tsv"
  assert_eq "$RC:$OUT" "0:$(printf "$ERR_AXIS" 4)" "memo_unreadable: 행 파일 하나를 읽지 못해도 error-axis"
  d5_run
  assert_eq "$RC:$OUT" $'0:diff_rc=0\nqg-verdict-args: --new-failures 0' "memo_unreadable: 읽을 수 있게 되면 같은 메모로 결과가 난다(양성 짝)"
}
# D1 이 앞 사본을 지우지 못하면 그 이름을 내고 트리 만들기는 이어 간다. 짝짓기나 복사가 실패한 때 앞 사본이 결과 줄에 새지 않는 것은 pair_cannot_drop 이 잰다.
case_head_tree_leftovers() {
  axis_repo || return; not_as_root head_tree_leftovers || return
  axis_stale; chmod 555 "$AXD"; d1_run session "$AXB"; chmod 755 "$AXD"
  assert_eq "$RC:$(printf '%s\n' "$OUT" | sed -n '1,2p' | tr '\n' ' ')" "0:axis=ok scope=session " "head_tree_leftovers: 트리 만들기는 이어 간다"
  assert_eq "$(printf '%s\n' "$ERR" | grep -cE "^rm: .*/differential(\.yaml|-not-counted\.md)'?: ")" "2" "head_tree_leftovers: 지우지 못한 두 사본의 경로를 낸다"
  rm -f "$AXD/differential.yaml" "$AXD/differential-not-counted.md"
}
# 스코프 파일을 읽지 못하면 그 스코프로 읽지 않는다 — D0 의 스코프와 어긋나 트리 없이 멈춘다.
case_scope_unreadable() {
  axis_repo || return; not_as_root scope_unreadable || return
  local f k
  rm -rf "$AXG/.claude/worktrees"; axg worktree prune
  for k in topic range; do
    f="$AXD/$k-scope.txt"; printf 'topic_key: k\nstatus: ok\nboundary: %s\nstart: %s\nend: %s\ntree: %s\nhead_commit: %s\n' "$AXB" "$AXB" "$AXH" "$AXH" "$AXH" > "$f"
    chmod 000 "$f"; d1_run "$k" "$AXB"
    assert_eq "$RC:$OUT" "0:axis=mismatch" "scope_unreadable: ${k} — 스코프 파일을 읽지 못하면 axis=mismatch"
    assert_contains "$ERR" "$f: Permission denied" "scope_unreadable: ${k} — 읽지 못한 파일을 낸다"
    chmod 644 "$f"; chmod 000 "$AXD"; d1_run "$k" "$AXB"; chmod 755 "$AXD"
    assert_eq "$RC:$OUT" "0:axis=mismatch" "scope_unreadable: ${k} — 세션 폴더를 읽지 못해도 axis=mismatch"
    rm -f "$f"
  done
  [ ! -e "$AXG/.claude/worktrees" ] && ok "scope_unreadable: 그때 트리를 만들지 않는다" || no "scope_unreadable: 트리를 만들었다"
}
# 상태가 ok 가 아닌 스코프 파일은 쓰지 않는다 — 트리도 후보도 session 이다.
case_scope_not_ok() {
  axis_repo || return
  local k want; axis_run '## D2 후보와 배정'; want="$OUT"
  for k in topic range; do
    printf 'status: failed\nboundary: %s\nstart: %s\nend: %s\ntree: %s\nhead_commit: %s\n' "$AXH" "$AXH" "$AXB" "$AXB" "$AXB" > "$AXD/$k-scope.txt"
    d1_run session "$AXB"; assert_contains "$RC:$OUT" $'0:axis=ok\nscope=session\nboundary='"$AXB"$'\ntree=-\n' "scope_not_ok: ${k} — D1 은 session 이다"
    axis_run '## D2 후보와 배정'; assert_eq "$RC:$OUT" "0:$want" "scope_not_ok: ${k} — D2 의 후보는 작업 트리의 것이다"
    rm -f "$AXD/$k-scope.txt"
  done
}
# 후보나 전체 수를 내지 못해도 두 rc 줄이 다 나오고 0 으로 끝난다 — 본문이 그 숫자(4)로 error-axis 를 고른다.
case_candidates_rc() {
  axis_repo || return
  axg symbolic-ref --delete refs/remotes/origin/HEAD; axis_run '## D2 후보와 배정'; axg symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/trunk
  assert_eq "$RC:$OUT" $'0:candidates rc=4\n1\ntotal rc=0' "candidates_rc: 기준선을 모르면 candidates rc=4 이고 전체 수는 낸다"
  [ -n "$ERR" ] && ok "candidates_rc: 까닭이 표준 오류에 있다" || no "candidates_rc: 까닭이 없다"
  printf 'status: ok\nboundary: %s\ntree: none\n' "$AXB" > "$AXD/topic-scope.txt"; axis_run '## D2 후보와 배정'; rm -f "$AXD/topic-scope.txt"
  assert_eq "$RC:$OUT" $'0:candidates rc=4\ntotal rc=4' "candidates_rc: 트리를 풀지 못하면 둘 다 4 다"
}
# 레포의 하위 폴더에서 불러도 맨 위의 세션 폴더를 쓴다. 상대 경로 메모는 옛 펜스처럼 리포 맨 위에서 푼다.
case_axis_from_subfolder() {
  axis_repo || return
  local want tree shs=bash
  if command -v zsh >/dev/null 2>&1; then shs="bash zsh"; else echo "  SKIP: axis_from_subfolder (zsh) — zsh 가 없다"; fi
  AXC=""; axis_run '## D2 후보와 배정'; want="$OUT"
  assert_eq "$want" $'tests/test_a.sh\ncandidates rc=0\n1\ntotal rc=0' "axis_from_subfolder: 맨 위에서 부른 후보와 분모(양성 짝)"
  axis_memo pass pass; rm -rf "$AXG/.claude/memo"; cp -R "$AXM" "$AXG/.claude/memo"
  AXC=sub/deep
  for AXSH in $shs; do
    axis_stale; d1_run session "$AXB"
    tree=$(printf '%s\n' "$OUT" | sed -n 's/^head_tree=//p')
    assert_eq "$RC:$tree" "0:$AXG/.claude/worktrees/qg-head-${AXS:0:8}" "axis_from_subfolder: head-tree 가 맨 위에 트리를 만든다($AXSH)"
    assert_eq "$(git -C "$tree" rev-parse 'HEAD^{tree}' 2>/dev/null)" "$(axg rev-parse "$AXH^{tree}")" "axis_from_subfolder: 그 트리는 봉인한 작업 트리다($AXSH)"
    [ ! -e "$AXD/differential.yaml" ] && ok "axis_from_subfolder: 맨 위 세션 폴더의 앞 사본을 지웠다($AXSH)" || no "axis_from_subfolder: 맨 위 세션 폴더의 앞 사본이 남았다($AXSH)"
    axis_run '## D2 후보와 배정'
    assert_eq "$RC:$OUT" "0:$want" "axis_from_subfolder: candidates 가 맨 위에서 부른 것과 같다($AXSH)"
    d5_run .claude/memo
    assert_eq "$RC:$OUT" $'0:diff_rc=0\nqg-verdict-args: --new-failures 0' "axis_from_subfolder: 상대 경로 메모를 리포 맨 위에서 푼다($AXSH)"
    [ -s "$AXD/differential.yaml" ] && ok "axis_from_subfolder: 사본은 맨 위 세션 폴더에 있다($AXSH)" || no "axis_from_subfolder: 맨 위 세션 폴더에 사본이 없다($AXSH)"
  done
  AXC=""; AXSH=bash
  assert_eq "$(find "$AXG/sub" | LC_ALL=C sort)" "$AXG/sub"$'\n'"$AXG/sub/deep" "axis_from_subfolder: 하위 폴더에 아무것도 만들지 않는다"
}
# 부르는 법이 틀리면 사용법 줄과 2 로 끝나고 아무것도 쓰거나 지우지 않는다. 값이 이상한 것은 막지 않는다.
case_axis_usage() {
  axis_repo || return
  axis_memo pass pass; axis_stale; rm -rf "$AXG/.claude/worktrees"; axg worktree prune
  local before after a sec; before=$(cd "$AXR" && find memo r/.claude -type f | LC_ALL=C sort; cat "$AXD/differential.yaml")
  bad_call() {   # bad_call <인자>...
    OUT=$(cd "$AXG" && bash "$AXIS" "$@" 2>"$AXR/err"); RC=$?
    assert_eq "$RC:$OUT:$(grep -c '^differential_axis\.sh: .* — 사용: ' "$AXR/err")" "2::1" "axis_usage: [$*]"
  }
  bad_call; bad_call pairs --session "$AXS"; bad_call candidates; bad_call candidates --sid "$AXS"; bad_call candidates --session "$AXS" x
  bad_call head-tree --session "$AXS" --scope session; bad_call head-tree --session "$AXS" --scope --base "$AXB"
  bad_call head-tree --session "$AXS" --base "$AXB" --scope session; bad_call head-tree --session "$AXS" --scope session --base "$AXB" x
  bad_call pair --session "$AXS" --memo "$AXM" --baseline "$AXB"; bad_call pair --session "$AXS" --memo "$AXM" --head "$AXH" --baseline "$AXB"
  bad_call pair --session "$AXS" --memo "$AXM" --baseline "$AXB" --head
  for a in "" abc '<session-id>' "../$AXS"; do
    bad_call head-tree --session "$a" --scope session --base "$AXB"; bad_call candidates --session "$a"
    bad_call pair --session "$a" --memo "$AXM" --baseline "$AXB" --head "$AXH"
  done
  after=$(cd "$AXR" && find memo r/.claude -type f | LC_ALL=C sort; cat "$AXD/differential.yaml")
  assert_eq "$after" "$before" "axis_usage: 아무것도 쓰거나 지우지 않았다"
  d1_run 토픽 "$AXB"; assert_eq "$RC:$OUT" "0:axis=mismatch" "axis_usage: 모르는 스코프 값은 사용법 오류가 아니라 axis=mismatch"
  d1_run session -; assert_contains "$RC:$OUT" $'0:axis=ok\nscope=session\nboundary=-\n' "axis_usage: --base - 는 정상 값이다"
  axis_memo unrun pass - "$AXH"; d5_run "$AXM" -
  assert_contains "$OUT" $'diff_rc=0\nqg-verdict-args: --new-failures unmeasured ' "axis_usage: --baseline - 는 정상 값이다"
  axis_memo pass unrun "$AXB" -; d5_run "$AXM" "$AXB" -
  assert_contains "$OUT" $'diff_rc=0\nqg-verdict-args: --new-failures unmeasured ' "axis_usage: --head - 는 정상 값이다"
  # 그 줄을 본 모델이 할 일이 절마다 있다 — 고쳐 다시 부르고, 못 고치면 갈 길이 정해져 있다
  for sec in '## D1 HEAD 축 트리' '## D2 후보와 배정' '## D5 짝짓기'; do
    a=$(section "$REF" "$sec" | grep -F '`differential_axis.sh: … — 사용: …`')
    assert_grep "$a" '고쳐 다시 부' "axis_usage: ${sec} — 사용법 줄이 있으면 고쳐 다시 부른다"
    case "$sec" in *D5*) assert_contains "$a" '멈춘다 — 판정 없음' "axis_usage: ${sec} — 결과 줄이 없으면 멈춘다" ;;
      *) assert_contains "$a" '`--reason error-axis`' "axis_usage: ${sec} — 고치지 못하면 error-axis" ;; esac
  done
}

for c in case_AC28_investigation_runs_are_marked_and_never_feed_the_verdict \
         case_R18_failed_pairing_routes_to_error_axis case_R22_orchestrator_honors_kill_switch \
         case_R24_differential_line_comes_from_the_machine case_differential_copy_and_record_fence \
         case_R6_memo_drop_after_record_before_publish case_skill_section_wires_the_reference \
         case_reference_steps_are_d0_to_d8 case_topic_path_wiring case_topic_axis_is_read_from_scope_file case_one_pass_vocabulary \
         case_run_lines_wrapped case_sequential_sentence case_two_runners_sequential_no_overlap \
         case_overlap_line_in_result case_overlap_line_in_state_file_format case_verdict_unchanged_with_overlap case_stale_overlap_cleared \
         case_disclosure_suffix \
         case_pair_stale_copy case_pair_cannot_drop case_memo_unreadable case_head_tree_leftovers case_scope_unreadable case_scope_not_ok case_candidates_rc \
         case_axis_from_subfolder case_axis_usage; do
  echo "== $c"; $c
done
finish
