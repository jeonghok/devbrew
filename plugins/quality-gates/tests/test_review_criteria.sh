#!/usr/bin/env bash
# guards: plugins/quality-gates/references/review-criteria.md
#
# 기준 블록의 막는 조건과 선택 사항. 모든 리뷰어와 codex 가 이 글을 그대로 받는다. 부분 문자열로는
# 뒤에 예외를 덧붙이거나 뜻을 뒤집어도 통과하므로, 머리 줄 둘 · 막는 목록 전체 ·
# 「이미 있는 것」 항목을 등호로 잰다.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
CRITERIA="$HERE/../references/review-criteria.md"

[ "${1:-}" = "--emit-scanned" ] && { echo "plugins/quality-gates/references/review-criteria.md"; exit 0; }

. "$(cd "$HERE/../../.." && pwd)/shared/tests/assert.sh"
[ -f "$CRITERIA" ] || { no "기준 파일 부재: $CRITERIA"; finish; exit; }

BLOCKING="$(awk '/^막는 지적/{f=1; next} /^그 밖은 선택 사항/{f=0} f' "$CRITERIA")"
# 「이미 있는 것」 항목 — 이어 쓴 줄까지 한 항목으로 읽는다.
S_EXISTING="$(awk '/^- 이미 있는 것/{f=1; print; next} /^- /{f=0} /^$/{f=0} f' "$CRITERIA")"

# 머리 줄 둘이 목록에 뜻을 준다 — 「이 셋뿐」 이 느슨해지면 목록이 그대로여도 막는 조건이 늘어난다.
assert_eq "$(grep '막는 지적(' "$CRITERIA")" '막는 지적(CRITICAL · IMPORTANT)은 아래 셋 중 하나일 때만이다:' "막는 조건은 아래 셋뿐이라는 머리 줄이 그대로다"
assert_eq "$(grep '^그 밖은' "$CRITERIA")" '그 밖은 선택 사항(SUGGESTION)이다:' "그 밖은 모두 선택 사항이라는 머리 줄이 그대로다"
assert_eq "$BLOCKING" \
  '- 이 변경이 만들거나 고친 동작이 틀림 — 문제를 고친다는 변경이 증상만 막아, 같은 원인으로 아직 실패하는 입력이나 경로가 남은 것도 여기 든다. 그 입력이나 경로를 구체로 댈 때만이다. 원인이 변경 전부터 있던 코드에 있어도 같고, 임시 처방이라거나 범위를 줄였다고 적혀 있어도 같다.
- 의도 출처에 적힌 요구를 어김
- 변경이 스스로 더하거나 고친 통제가 뚫리는 구체 경로' \
  "막는 조건 셋이 순서대로, 덧붙임 없이 그대로다"
assert_eq "$S_EXISTING" \
  '- 이미 있는 것(이 레포의 코드 · 플랫폼 기본 기능 · 유지되는 플러그인과 skill · 널리 쓰이는 패키지와 도구 — 이 레포가 아직 의존으로 적지 않은 것도)을 두고 다시 만든 것. 무엇이 이미 있는지 이름으로 댈 수 있을 때만이다. 의도 출처가 쓰기로 정한 것을 쓰지 않았으면 위의 요구 위반이다.' \
  "선택 — 다시 만든 것 항목이 통째로 그대로다"

finish
