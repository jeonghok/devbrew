#!/usr/bin/env bash
# guards: plugins/quality-gates/references/review-criteria.md
#
# 기준 블록의 막는 조건과 선택 사항. 모든 리뷰어와 codex 가 이 글을 그대로 받으므로, 막는 조건의
# 수와 첫 조건에 딸린 문턱(남은 실패를 구체로 댈 때만)을 잰다.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
CRITERIA="$HERE/../references/review-criteria.md"

[ "${1:-}" = "--emit-scanned" ] && { echo "plugins/quality-gates/references/review-criteria.md"; exit 0; }

. "$(cd "$HERE/../../.." && pwd)/shared/tests/assert.sh"
[ -f "$CRITERIA" ] || { no "기준 파일 부재: $CRITERIA"; finish; exit; }

BLOCKING="$(awk '/^막는 지적/{f=1; next} /^그 밖은 선택 사항/{f=0} f' "$CRITERIA")"
B1="$(printf '%s\n' "$BLOCKING" | grep '^- ' | sed -n '1p')"
B2="$(printf '%s\n' "$BLOCKING" | grep '^- ' | sed -n '2p')"
B3="$(printf '%s\n' "$BLOCKING" | grep '^- ' | sed -n '3p')"
S="$(awk '/^그 밖은 선택 사항/{f=1; next} /^$/{f=0} f' "$CRITERIA")"

[ -n "$BLOCKING" ] && ok "막는 목록 창이 비지 않았다" || no "막는 목록 창이 비었다"
[ -n "$B1" ] && ok "첫 조건 줄이 비지 않았다" || no "첫 조건 줄이 비었다"
[ -n "$B3" ] && ok "셋째 조건 줄이 비지 않았다" || no "셋째 조건 줄이 비었다"
[ -n "$S" ] && ok "선택 사항 창이 비지 않았다" || no "선택 사항 창이 비었다"

assert_eq "$(printf '%s\n' "$BLOCKING" | grep -c '^- ')" "3" "막는 조건은 셋이다"
assert_contains "$B1" '이 변경이 만들거나 고친 동작이 틀림' "첫째 — 틀린 동작"
assert_contains "$B2" '의도 출처에 적힌 요구를 어김' "둘째 — 요구 위반"
assert_contains "$B3" '통제가 뚫리는 구체 경로' "셋째 — 뚫리는 통제"
assert_contains "$B1" '문제를 고친다는 변경이 증상만 막아, 같은 원인으로 아직 실패하는 입력이나 경로가 남은 것도 여기 든다' "첫째 — 남은 실패"
assert_contains "$B1" '그 입력이나 경로를 구체로 댈 때만이다' "첫째 — 구체로 댈 때만"
assert_contains "$B1" '원인이 변경 전부터 있던 코드에 있어도 같고, 임시 처방이라거나 범위를 줄였다고 적혀 있어도 같다' "첫째 — 예외 없음"
assert_contains "$S" '두고 다시 만든 것' "선택 — 다시 만든 것"
assert_contains "$S" '이 레포가 아직 의존으로 적지 않은 것도' "선택 — 아직 의존이 아닌 것도"
assert_contains "$S" '무엇이 이미 있는지 이름으로 댈 수 있을 때만이다' "선택 — 이름을 댈 때만"
assert_contains "$S" '의도 출처가 쓰기로 정한 것을 쓰지 않았으면 위의 요구 위반이다' "선택 — 승인한 것을 안 쓰면 막는다"

finish
