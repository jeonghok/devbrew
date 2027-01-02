#!/usr/bin/env bash
# guards: shared/docreview/references/reviewing-document.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/reviewing-brief/SKILL.md plugins/spec-distill/skills/context-build/references/finishing.md plugins/spec-distill/skills/context-build/references/finishing-review.md plugins/spec-distill/skills/context-build/references/finishing-close.md plugins/spec-distill/scripts/brief_advice.sh shared/docreview/scripts/docreview_state.py
#
# 설계 2026-09-27-review-stopping-criterion AC11 — 절차서와 진입 자리의 문면이 참고(advisory) 목록의 한 번 표시 ·
# 박제 절차를 싣고, 그 문면이 부르는 `advice` 서브커맨드의 플래그가 실재한다(`advice --help` 로 도출 — 손 목록 없음).
# 자리별 필수 플래그: 절차서(계약) · spec-review = render · sink · log-file / brief_advice.sh(finishing-review.md 의 Step B 가 부른다) = render ·
# log-file. reviewing-brief 는 부르지 않는다(brief 의 한 번 표시는 Step B 한 곳).
set -u
if [ "${1:-}" = "--emit-scanned" ]; then
  echo "shared/docreview/references/reviewing-document.md"
  echo "plugins/spec-distill/skills/spec-review/SKILL.md"
  echo "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
  echo "plugins/spec-distill/skills/context-build/references/finishing.md"
  echo "plugins/spec-distill/skills/context-build/references/finishing-review.md"
  echo "plugins/spec-distill/skills/context-build/references/finishing-close.md"
  echo "plugins/spec-distill/scripts/brief_advice.sh"
  echo "shared/docreview/scripts/docreview_state.py"
  exit 0
fi
REPO_ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
. "$REPO_ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
HELP="$(python3 "$REPO_ROOT/plugins/spec-distill/scripts/docreview_state.py" advice --help 2>&1)"
assert_contains "$HELP" "--render" "전제: advice 서브커맨드가 실재한다(--help)"
CALL_RE='docreview_state\.py"? advice( |$)'
check_site() {   # check_site <파일> <필수 플래그…>
  local f="$1"; shift
  local calls flag
  calls="$(grep -E "$CALL_RE" "$REPO_ROOT/$f")"
  if [ -z "$calls" ]; then no "$f: advice 호출 줄이 없다"; return; fi
  ok "$f: advice 호출 줄 $(printf '%s\n' "$calls" | grep -c .)개"
  for flag in $(printf '%s\n' "$calls" | grep -oE -- '--[a-z][a-z-]*' | sort -u); do
    if printf '%s\n' "$HELP" | grep -qE -- "(^|[[ ])${flag}([] ,=]|$)"; then ok "$f: ${flag} 는 advice 가 받는다"
    else no "$f: ${flag} 는 advice --help 에 없다"; fi
  done
  for flag in "$@"; do
    if printf '%s\n' "$calls" | grep -qE -- "${flag}( |$)"; then ok "$f: ${flag} 호출이 있다"; else no "$f: ${flag} 호출이 없다"; fi
  done
}
check_site shared/docreview/references/reviewing-document.md --render --sink --log-file
check_site plugins/spec-distill/skills/spec-review/SKILL.md --render --sink --log-file
check_site plugins/spec-distill/scripts/brief_advice.sh --render --log-file
RB="$(cat "$REPO_ROOT/plugins/spec-distill/skills/reviewing-brief/SKILL.md")"
assert_not_grep "$RB" "$CALL_RE|brief_advice\.sh\"? (list|all)( |\$)" "reviewing-brief: advice 를 부르지 않는다 — brief 의 한 번 표시는 호출자 Step B 한 곳"
assert_contains "$RB" "참고(advisory) 목록은 이 skill 이 보이지 않는다" "reviewing-brief: 참고 목록은 Step B 가 보인다고 말한다"
RS="$(cat "$REPO_ROOT/plugins/spec-distill/skills/spec-review/SKILL.md")"
assert_contains "$RS" "1단계가 있었으면 그것이 진행 쪽으로 닫힌 뒤" "spec-review: 표시 시점이 1단계가 진행 쪽으로 닫힌 뒤 · 2단계 앞이다"
assert_contains "$RS" "「추가 라운드 1회 열기」를 고른 흐름에서는 돌리지 않는다" "spec-review: 추가 라운드를 열면 표시가 미뤄진다"
FIN_R="$(cat "$REPO_ROOT/plugins/spec-distill/skills/context-build/references/finishing-review.md")"
FIN_ALL="$(cat "$REPO_ROOT/plugins/spec-distill/skills/context-build/references/finishing.md" "$REPO_ROOT/plugins/spec-distill/skills/context-build/references/finishing-close.md") $FIN_R"   # 마무리 세 파일
assert_contains "$FIN_R" "사용자가 고를 것이 있는가" "finishing: §3 / §5 를 가르는 판단 문면이 있다"
assert_contains "$FIN_R" 'check_brief.py" gate "$PAYLOAD"' "finishing: 박제 뒤 구조 게이트를 다시 돈다"
assert_not_contains "$FIN_ALL" "층 1(방향성) 결정은 라운드 게이트에서 이미 사용자가 판정했습니다" "finishing: B-2 의 낡은 문장(방향이 라운드 게이트에 온다)이 없다"
assert_contains "$FIN_R" "B-A 가 낸 것을 싣습니다" "finishing: B-2 가 B-A 의 산출(목록 · 박제 결과 또는 부재 · 실패 공시)을 싣는다"
RSP="$REPO_ROOT/plugins/spec-distill/skills/spec-review/SKILL.md"
FINP="$REPO_ROOT/plugins/spec-distill/skills/context-build/references/finishing-review.md"
BASP="$REPO_ROOT/plugins/spec-distill/scripts/brief_advice.sh"
ADV_FENCE="$(awk '/<!-- advice-display:begin -->/{f=1} f; /<!-- advice-display:end -->/{f=0}' "$RSP")"
assert_contains "$ADV_FENCE" 'elif [ ! -f "$spec_path" ]; then' "spec-review: 설계문서가 없으면 advice 를 부르지 않는다(박제 · 계수가 빈 파일을 만들지 않게)"
BA="$(awk '/^#### B-A/{f=1;print;next} /^#### /{f=0} f' "$FINP")"
assert_contains "$BA" 'bash "$SD/scripts/brief_advice.sh" list "$PAYLOAD"' "finishing B-A: 참고 목록 스크립트를 부른다"
assert_contains "$(cat "$BASP")" 'echo "advice-list: $adv_list"' "brief_advice.sh: JSON 목록을 한 줄로 낸다(파일로 넘기지 않는다)"
assert_contains "$(cat "$BASP")" 'echo "advice-missing: $adv_missing"' "brief_advice.sh: 결과 문서에 아직 없는 항목을 한 줄로 낸다"
ba_missing="$(grep -F "advice-missing:\` 줄의 JSON" <<< "$BA")"
assert_contains "$ba_missing" "이어받았" "finishing B-A: 이을 때의 박제는 결과 문서에 아직 없는 항목의 줄을 읽는다"
assert_contains "$ba_missing" "통째로 다시 썼" "finishing B-A: 결과 문서를 다시 쓴 뒤의 박제도 그 줄을 읽는다(다시 쓰면 옮겨 둔 참고가 사라진다)"
assert_contains "$ba_missing" "첫 B-A" "finishing B-A: 그 줄은 첫 B-A 에서만 읽는다(사용자가 뺀 참고가 다시 들어오지 않는다)"
assert_contains "$ba_missing" "확인할 수 없으면" "finishing B-A: 어느 쪽인지 모르면 잃지 않는 쪽으로 간다"
ba_shown="$(grep -F '`shown` 이 거짓' <<< "$BA")"
assert_contains "$ba_shown" "그 밖" "finishing B-A: 그 밖에는 아직 보이지 않은 항목만 박제한다"
assert_contains "$ba_shown" "advice-list:\` 줄의 JSON" "finishing B-A: 그 밖의 박제는 목록 줄의 JSON 을 읽는다"
first_line() {   # first_line <파일> <고정 문자열> <이 줄 뒤에서> — 없으면 0
  awk -v n="$2" -v from="$3" 'NR>from && index($0,n){print NR; exit}' "$1" | grep . || echo 0
}
in_order() {   # in_order <메시지> <줄번호…> — 전부 양수이고 순증가
  local msg="$1" prev=0 x; shift
  for x in "$@"; do
    if [ "$x" -le "$prev" ]; then no "$msg (줄번호 $*)"; return; fi
    prev="$x"
  done
  ok "$msg"
}
in_order "spec-review: 「미검증」 문단 → advice 펜스 → 2단계 질문(이어 가는 게이트) 순서다" \
  "$(first_line "$RSP" '**「미검증」 라운드**' 0)" "$(first_line "$RSP" '<!-- advice-display:begin -->' 0)" \
  "$(first_line "$RSP" '**로드맵 에픽이면 — 이어 가는 게이트(선택지 셋), 같은 턴에 리더.**' 0)"
BA_AT="$(first_line "$FINP" '#### B-A' 0)"
in_order "brief_advice.sh: JSON → 표시 순서다" \
  "$(first_line "$BASP" 'advice-list --state-dir "$STATE_DIR" 2>&1' 0)" "$(first_line "$BASP" '--log-file "$AUDIT" --render --where' 0)"
in_order "finishing: B-A 가 B-1 앞이고, B-A 안에서 목록 → 재게이트 순서다" \
  "$BA_AT" "$(first_line "$FINP" 'brief_advice.sh" list "$PAYLOAD"' "$BA_AT")" \
  "$(first_line "$FINP" 'check_brief.py" gate "$PAYLOAD"' "$BA_AT")" \
  "$(first_line "$FINP" '#### B-1' 0)"
RD="$(cat "$REPO_ROOT/shared/docreview/references/reviewing-document.md")"
assert_contains "$RD" "끝에서 한 번" "절차서: 참고 목록은 끝에서 한 번이다"
# Ruling: 판정 표의 「잃는 확인: 없음」 이 이 줄에서 서지 않는다 — 첫 문장의 규칙 절반 「「허가 없이 바뀜」 결정으로 돌아온다」 와 둘째 문장의 조건 절반 「리뷰가 닫힌 뒤(끝맺음이 계수 줄을 쓴 뒤) … 손으로 쓴 줄은」 을 무는 낱말이 없다
assert_contains "$RD" '열린 리뷰에서 손으로 쓴 줄은 「허가 없이 바뀜」 결정으로 돌아온다. 리뷰가 닫힌 뒤(끝맺음이 계수 줄을 쓴 뒤) 결정 기록 절 끝 — 마지막 계수 줄 아래 — 에 손으로 쓴 줄은 다음 재리뷰가 기록으로 읽는다' "절차서: 손 줄이 돌아오는 것은 열린 리뷰다 — 닫힌 리뷰의 끝 손 줄은 기록이다(AC11)"
assert_not_contains "$RD" '얼림 검사를 지난다. 손으로 쓴 줄은' "절차서: 범위 없는 「손으로 쓴 줄은 돌아온다」 문장이 없다(양성 짝: 위 줄)"
finish
