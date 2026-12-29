#!/usr/bin/env bash
# guards: plugins/quality-gates/skills/* plugins/quality-gates/references/* plugins/quality-gates/scripts/* shared/worktree/*
# test_one_pipeline_surface.sh — 한 파이프라인의 표면 (설계 §6.1 · §6.4.4 · §6.5.1, AC1 · AC2).
#
# 음의 락(옛 게이트 · verifier 토큰 부재)은 대상을 통째로 지워도 GREEN 이다 — 그래서 양의
# 짝(새 골격의 존재 · 스텝 집합 · 순서)을 함께 둔다. 코퍼스는 오케스트레이터가 읽는 세 파일이다
# (SKILL.md · references/differential-test.md · 플러그인의 references/e2e.md).
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
REPO_ROOT="$(cd -- "$SCRIPT_DIR/../../.." && pwd)"
# 옛 세션 파일 셋의 부재 코퍼스 — 본문 · 걷기 reference · 스크립트 · 스크립트가 링크로 싣는 shared/worktree(리포 상대, 추적 파일).
old_session_corpus() {
  git -C "$REPO_ROOT" ls-files --cached --others --exclude-standard -- \
    plugins/quality-gates/skills plugins/quality-gates/references plugins/quality-gates/scripts shared/worktree | LC_ALL=C sort -u
}
# test_guards_coverage_bidirectional.sh 가 읽는다 — 이 락이 여는 파일(리포 상대)을 낸다.
[ "${1:-}" = "--emit-scanned" ] && { old_session_corpus; exit 0; }
. "$(cd "$SCRIPT_DIR/../../.." && pwd)/shared/tests/assert.sh"
BODY="$PLUGIN_ROOT/skills/quality-pipeline/SKILL.md"
. "$PLUGIN_ROOT/tests/lib/reconstruct-skill.sh"
SKILL="$(reconstruct_skill_md "$BODY" differential-test.md)" || { echo "FAIL: 본문과 단계 파일을 되붙이지 못했다 — 아래 확인이 공허하다"; exit 1; }
trap 'rm -f "$SKILL"' EXIT
REF="$PLUGIN_ROOT/skills/quality-pipeline/references/differential-test.md"
AXIS="$PLUGIN_ROOT/scripts/differential_axis.sh"   # 그 절차의 D1 · D2 · D5 펜스가 부른다
MOVED="$(moved_scripts)" || { echo "FAIL: 펜스에서 옮긴 스크립트를 읽지 못했다 — 아래 확인이 공허하다"; exit 1; }
MOVED_F=(); for f in $MOVED; do MOVED_F+=("$REPO_ROOT/$f"); done   # 「없다」 를 보는 확인은 펜스에서 옮긴 스크립트마다도 본다

assert_file_absent_ci() {  # 대소문자 무관 변형 — 공용 shared/tests/assert.sh 를 고치지 않으려
  # 로컬로 둔다. assert_file_absent 와 같은 모양에 -i 만 더한다.
  local f="$1" pat="$2" msg="$3"
  if [ ! -f "$f" ]; then no "$msg (파일 없음: $f)"; return; fi
  if grep -qEi -- "$pat" "$f"; then no "$msg (금지 패턴이 있다[대소문자 무관]: $pat)"
  else ok "$msg"; fi
}

case_old_surface_absent() {
  # 파일 단위 제외 없이 — 이 파일들에 이 토큰이 설 자리는 없다(설계 §6.4.4 일곱 · §6.5.1).
  #
  # PASS/FAIL 경계 정규식은 대소문자 그대로 둔다 — `pass`/`fail`/`fail-open`/`fail-closed`
  # 는 차등 테스트의 현재 어휘(개별 unit 결과·정책 이름)로 레퍼런스 전체에 수십 회
  # 등장한다. -i 를 붙이면 이 락이 자기 코퍼스 대부분에서 RED 가 된다.
  # 옛 판정 어휘(대문자 PASS/FAIL, verdict.py 밖 금지)와 새 소문자 pass/fail 어휘를 가르는
  # 것이 바로 이 대소문자 구분이다 — 둘을 섞으면 락의 이빨이 아니라 락 자체가 무너진다.
  local tok f
  for tok in '(^|[^A-Za-z_])PASS([^A-Za-z_]|$)' '(^|[^A-Za-z_-])FAIL([^A-Za-z_:]|$)'; do
    for f in "$SKILL" "$REF" "${MOVED_F[@]}"; do
      assert_file_absent "$f" "$tok" "$(basename "$f") 에 '$tok' 이 없다"
    done
  done

  # 나머지 토큰은 다단어 식별자/아키텍처 이름이라 대소문자 충돌 위험이 낮다 — -i 로 대소문자
  # 변형(RUNTIME GATE · runtime gate 등)도 잡는다. 'review gate'/'runtime gate' 는
  # 앞 글자가 영문자나 하이픈이 아닐 때만 잡는다 — 다른 낱말에 이어 붙은 꼴은 다른 말이다.
  for tok in 'runtime-verifier' 'detect-runtime' 'create-sandbox' 'mutation-guard' \
             'effective_skip_runtime' 'block_policy' 'approved_surfaces' 'resolution_iter' \
             'NEEDS_RESOLUTION' 'SKIP_WITH_EVIDENCE' 'Decision [12]' \
             'RUNTIME_MAX_RESOLUTIONS' 'DISABLE_RUNTIME_SANDBOX' \
             '(^|[^-A-Za-z])runtime gate' '(^|[^-A-Za-z])review gate' \
             'runtime-gate\.md' 'Tier [ABC]' 'ac_coverage' \
             'Runtime 게이트' 'Review 게이트'; do
    for f in "$SKILL" "$REF" "${MOVED_F[@]}"; do
      assert_file_absent_ci "$f" "$tok" "$(basename "$f") 에 '$tok' 이 없다(대소문자 무관)"
    done
  done

  # 옛 판정값 일곱은 낱말 경계로 다시 잰다 — 위 PASS/FAIL 정규식이 비켜 가는 `FAIL:` 꼴과
  # 한 번도 실재하지 않은 셋까지. 코퍼스에는 SKILL 이 읽게 하는 references/e2e.md 도 든다.
  for f in "$SKILL" "$REF" "${MOVED_F[@]}" "$PLUGIN_ROOT/references/e2e.md"; do
    assert_file_absent "$f" '\b(PASS|FAIL|SKIP_WITH_EVIDENCE|NEEDS_RESOLUTION|PARTIAL|INCONCLUSIVE|DEGRADED_VERDICT)\b' \
      "$(basename "$f") 에 옛 판정값 일곱이 낱말로 없다"
  done
}

case_new_skeleton_present() {
  assert_file_grep "$SKILL" '^## Flow$'                             "SKILL 에 흐름 절이 있다"
  assert_file_grep "$SKILL" '^## Differential test$'                "SKILL 에 차등 테스트 포인터 절이 있다"
  assert_file_grep "$SKILL" 'references/differential-test\.md'      "포인터가 새 레퍼런스를 가리킨다"
  local heads; heads=$(grep -E '^## ' "$SKILL")
  assert_eq "$(printf '%s\n' "$heads" | grep -xE '## (Flow|Differential test|e2e|Final verdict)' | tr '\n' '|')" \
    "## Flow|## Differential test|## e2e|## Final verdict|" "K-8 — Flow 가 Differential test · e2e · Final verdict 보다 앞이다(각 한 번)"
  assert_eq "$(printf '%s\n' "$heads" | grep -ciE 'fix|loop|iter|고치|반복')" "0" \
    "SKILL 에 고치기 반복 절(옛 ## Fix-loop)이 없다 — 한 번 지난다"
  assert_file_grep "$REF"   'scripts/differential_axis\.sh" head-tree' "D1 이 HEAD 축 트리의 스크립트를 부른다"
  assert_file_grep "$AXIS"  '"\$HERE/seal-worktree\.sh" seal'       "HEAD 축은 봉인에서 선다"
  assert_file_grep "$AXIS"  '"\$HERE/qg-worktree\.sh" create-head'  "HEAD 축 트리를 만든다"
  assert_file_grep "$REF"   'scripts/qg-worktree\.sh" create-baseline' "기준선 축 트리를 만든다"
  assert_file_grep "$REF"   'scripts/differential_axis\.sh" pair'     "D5 가 짝짓기 스크립트를 부른다"
  assert_file_grep "$AXIS"  '"\$HERE/diff-test-results\.py" --assign' "짝짓기는 배정 파일을 받아 diff-test-results.py 가 한다"
  # SKILL 자체의 양의 짝 — 세 파일 중 하나가 지워져도 이 절대 안 걸리던 공백을 메운다.
  assert_file_grep "$SKILL" 'one pipeline'                          "SKILL 이 '한 파이프라인' 정체성을 말한다"
  assert_file_grep "$SKILL" '^## 진입 단계$'                         "SKILL 이 진입 단계를 가진다(명령 층이 없다)"
  assert_file_grep "$SKILL" 'not-certified'                         "SKILL 이 새 판정 어휘를 쓴다"
}


case_pipeline_order() {
  # C1 — 리뷰(①) → 차등 테스트(②) → 합성·판정(③). 흐름 절 안에서 이 순서로 처음 나온다.
  local body prev=0 n m good=1
  body=$(awk '/^## Flow$/{f=1;next} f&&/^## /{exit} f' "$SKILL")
  for m in ① ② ③; do
    n=$(printf '%s\n' "$body" | grep -n "$m" | head -1 | cut -d: -f1)
    if [ -z "$n" ] || [ "$n" -le "$prev" ]; then good=0; fi
    prev=${n:-0}
  done
  assert_eq "$good" "1" "흐름 절이 ① 리뷰 → ② 차등 테스트 → ③ 합성·판정 순서로 적혀 있다 (C1)"
  assert_grep "$(printf '%s\n' "$body" | grep '①')" '리뷰' "① 은 리뷰다 (C1 — 리뷰가 차등보다 먼저)"
  # ② 는 전체 스위트가 아니라 이 변경의 영향 테스트만 기준선 대비로 돈다(differential-test.md 의 영향 테스트 선택).
  local d2; d2=$(awk '/^## D2 /{f=1;next} f&&/^## /{exit} f' "$REF")
  assert_contains "$d2" '이번 변경의 영향분만 기준선 대비로 돌린다는 것' "D2 가 「이번 변경의 영향분만 기준선 대비로」 돈다고 알리게 한다"
  assert_contains "$d2" '`granularity: bulk` 러너가 하나라도 있으면 `커버리지 미보장(러너가 선택을 무시함)`' "D2 가 bulk 러너는 선택을 무시한다(커버리지 미보장)고 알리게 한다"
  assert_file_grep "$REF" '영향 테스트' "양의 짝: 차등 절차 문서가 영향 테스트를 고른다"
}

case_no_gate_scope_question() {
  # AC1 — 게이트 범위를 묻는 질문이 없다. 두 파일의 본문 전체에서 본다.
  assert_not_grep "$(cat "$SKILL" "$REF" "${MOVED_F[@]}")" 'Gate scope|Runtime scope|Runtime resolve' "게이트 · 런타임 범위 질문이 없다"
  assert_eq "$(grep -cF '낮춘 지적 가운데 되올릴 것을 고르게 한다' "$SKILL")" "1" "결정 도구는 낮춘 지적 게이트 하나가 남아 있다(양의 짝)"
}

case_one_pass_flow() {
  # AC1 · AC2 — 한 실행은 한 번 지난다. 막는 지적 · 차등 defect 가 있어도 묻지 않고 고칠 목록을 남긴다.
  # 양의 짝: 흐름 표의 판단 뒤 행과 그 다음 행 · Step 4.5 의 「그다음」 줄과 고칠 목록 문단 · 끝의 안내. 부재: 고치기 반복 장치의 낱말.
  local flow s45 body tok n
  flow=$(awk '/^## Flow$/{f=1;next} f&&/^## /{exit} f' "$SKILL" | grep '^|')
  assert_grep "$(printf '%s\n' "$flow" | grep -A1 '^| ③ 판단 뒤 ' | tail -n 1)" '^\| e2e \|' "흐름 표: 판단 뒤의 다음 행이 e2e 다"
  assert_grep "$(printf '%s\n' "$flow" | grep '^| ③ 판단 뒤 ')" '고칠 목록을 만들었다' "흐름 표: 판단 뒤는 고칠 목록을 만들어야 끝난다"
  s45=$(awk '$0 == "### Step 4.5 — Surface the verdict" {f=1; next} f && /^###? /{exit} f' "$SKILL")
  assert_eq "$(printf '%s\n' "$s45" | grep -cE '^그다음: 판정이 무엇이든 .*## e2e.* 로 간다.*고칠 목록.*늘 남긴다.*막는 지적 · 차등 defect 가 있어도 묻지 않는다')" "1" \
    "Step 4.5: 막는 지적 · 차등 defect 가 있어도 묻지 않고 고칠 목록을 남기고 e2e 로 간다(한 줄)"
  # 머리 `**고칠 목록.**` 만으로는 못 맞춘다 — 본문 낱말(코드를 고치지 않는다 · 사용자가 다시 부른다 · 세 절)을 같은 줄에서 잰다.
  assert_eq "$(printf '%s\n' "$s45" | grep -cE '^\*\*고칠 목록\.\*\* .*코드를 고치지 않는다.*사용자는.*다시 부른다.*세 절')" "1" \
    "Step 4.5 의 고칠 목록 문단이 「코드를 고치지 않는다」 · 고친 뒤 다시 부름 · 세 절을 말한다(한 번)"
  assert_eq "$(grep -cE '고칠 목록이 `result\.md` 의 `## 고칠 목록` 에 있다는 것과, 고친 뒤 qg 를 다시 부른다' "$SKILL")" "1" \
    "끝의 안내(고칠 목록은 result.md 에 · 고친 뒤 다시 부른다)가 본문에 한 번 있다"
  # 부재 — 본문 전체(`## e2e` 절 포함)와 옮긴 스크립트에서 잰다.
  body=$(cat "$SKILL" "${MOVED_F[@]}")
  assert_grep "$(cat "$SKILL")" '^## Final verdict$' "전제: 부재 코퍼스가 e2e 뒤 절까지 담는다"
  for tok in 'Fix-loop' 'Max-iter' 'excluded.md' 'extra-iterations.md' 'classification.md' 'accepted with findings' \
             'aborted iter' '<iteration>' 'skipped: aborted' '멈추기' '고치고 다시 돌기' '한 번 더 돌기' '지금 판정으로 끝내기'; do
    n=$(printf '%s\n' "$body" | grep -cF -- "$tok")
    assert_eq "$n" "0" "본문에 '$tok' 이 없다"
  done
  n=$(printf '%s\n' "$body" | grep -cE '(^|[^A-Za-z])CAP([^A-Za-z]|$)')
  assert_eq "$n" "0" "본문에 'CAP' 이 없다"
  # X3 — 걷다 본 버그는 증거표 · `## e2e` 절에 남고 고칠 목록에 들지 않는다(고칠 목록은 Step 4.5 가 지적 · 차등 회귀로 만든다).
  local x3
  x3=$(awk '/^### 걷기의 차례 — E0~E5$/{f=1;next} f&&/^###? /{exit} f' "$SKILL" | grep '^\*\*e2e 걷기 (X3):\*\*')
  assert_grep "$x3" '걷다 본 버그는 고치지 않고 증거표에.*## e2e` 절에 남.*고칠 목록.*들지 않는다' \
    "X3 — 걷기의 차례의 첫 문단이 걷다 본 버그의 자리(증거표 · ## e2e)와 고칠 목록에 들지 않음을 말한다"
  assert_not_contains "$x3" '고칠 목록에 남는다' "X3 음성 — 걷다 본 버그가 고칠 목록에 남는다는 옛 문장이 없다(양성 짝: 위 줄)"
}


count_old_session_tokens() {  # count_old_session_tokens <루트> <목록 파일> — 옛 세션 파일 이름이 든 줄 수
  local root="$1" list="$2" f n=0 c
  while IFS= read -r f; do
    [ -f "$root/$f" ] || continue
    c=$(grep -cF -e 'excluded.md' -e 'extra-iterations.md' -e 'classification.md' -- "$root/$f")
    n=$((n + c))
  done < "$list"
  printf '%s\n' "$n"
}

case_old_session_files_absent_wide() {
  # §7 · AC23 — 옛 세션 파일 셋(excluded.md · extra-iterations.md · classification.md)이 본문만이 아니라 걷기 reference ·
  # 스크립트에도 없다. 코퍼스는 git 에서 도출한다. 짝: 시험 안 사본 하나에 이름을 넣으면 잡힌다.
  local tmp list n f
  tmp="$(mktemp -d "${TMPDIR:-/tmp}/qg-oldsess.XXXXXX")" || { no "mktemp 실패"; return; }
  list="$tmp/corpus.txt"
  old_session_corpus > "$list"
  for f in plugins/quality-gates/skills/quality-pipeline/SKILL.md plugins/quality-gates/references/e2e.md \
           plugins/quality-gates/skills/quality-pipeline/references/differential-test.md \
           plugins/quality-gates/scripts/synthesize_findings.py; do
    grep -qxF -- "$f" "$list" && ok "옛 세션 파일 코퍼스에 $f 가 든다" || no "옛 세션 파일 코퍼스에 $f 가 없다"
  done
  assert_eq "$(count_old_session_tokens "$REPO_ROOT" "$list")" "0" "옛 세션 파일 셋의 이름이 qg 본문 · reference · 스크립트 어디에도 없다"
  # 양의 짝 — 같은 셈을 사본 위에서: 걷기 reference 사본에 extra-iterations.md 를 넣으면 1 로 잡힌다.
  mkdir -p "$tmp/root/plugins/quality-gates/references"
  { cat "$REPO_ROOT/plugins/quality-gates/references/e2e.md"; printf '앞 실행의 extra-iterations.md 를 읽는다.\n'; } \
    > "$tmp/root/plugins/quality-gates/references/e2e.md"
  printf '%s\n' plugins/quality-gates/references/e2e.md > "$tmp/one.txt"
  assert_eq "$(count_old_session_tokens "$tmp/root" "$tmp/one.txt")" "1" "짝: 사본에 넣은 extra-iterations.md 를 같은 셈이 잡는다"
  rm -rf "$tmp"
}

for c in case_old_surface_absent case_new_skeleton_present \
         case_pipeline_order case_no_gate_scope_question case_one_pass_flow \
         case_old_session_files_absent_wide \
; do
  "$c"
done
finish
