#!/usr/bin/env bash
# guards: plugins/quality-gates/README.md plugins/quality-gates/scripts/review-diff.sh
#
# README 원칙 절 제목이 Principles Instantiated 인지, README 에 intent-critic 머리가 없는지(의도 출처 머리가 양의 짝),
# review-diff.sh 의 출력 칸 수가 그 스크립트 머리 주석의 줄 수와 맞는지 문다.
set -u
PLUGIN_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REPO_ROOT="$(cd "$PLUGIN_ROOT/../.." && pwd)"
# 본문이 여는 파일(리포 상대). 본문의 경로 변수와 --emit-scanned 가 이 배열 하나를 쓴다 — 새 파일은 여기에 더하고 위 guards 선언에도 적는다.
Q="plugins/quality-gates"
SCANNED=(
  "$Q/README.md"
  "$Q/scripts/review-diff.sh"
)
[ "${1:-}" = "--emit-scanned" ] && { printf '%s\n' "${SCANNED[@]}"; exit 0; }
. "$REPO_ROOT/shared/tests/assert.sh"
RM="$REPO_ROOT/${SCANNED[0]}"
REVIEW_DIFF="$REPO_ROOT/${SCANNED[1]}"
assert_file_grep "$RM" '^## Principles Instantiated$' "docs/plugin-authoring.md: 원칙 절은 레포 규칙 이름(Principles Instantiated)이다"
# 의도 점검 단계의 절을 지웠다 — 음의 단언은 양의 짝(의도 출처 절은 남는다)과 함께 선다.
assert_eq "$(grep -c '^### intent-critic' "$RM")" "0" "README 에 intent-critic 으로 시작하는 머리가 없다"
assert_eq "$(grep -c '^## 의도 출처 (`discover-spec.sh`)$' "$RM")" "1" "README 에 의도 출처 머리가 한 번 있다(양의 짝)"
hdr_n="$(grep -F "printf 'mode: %s" "$REVIEW_DIFF" | grep -o '%s' | wc -l | tr -d ' ')"
assert_eq "$hdr_n" "17" "review-diff.sh 의 출력이 17 칸이다"
assert_contains "$(sed -n '1,40p' "$REVIEW_DIFF")" "stdout 17줄" "review-diff.sh 머리 주석이 stdout 17줄이라 말한다(실제 출력과 같은 수)"
finish
