#!/usr/bin/env bash
# guards: plugins/quality-gates/README.md
#
# README 원칙 절 제목이 Principles Instantiated 인지, README 에 intent-critic 머리가 없는지(의도 출처 머리가 양의 짝),
# review-diff.sh 의 출력 칸 수가 그 스크립트 머리 주석의 줄 수와 맞는지 문다.
set -u
PLUGIN_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REPO_ROOT="$(cd "$PLUGIN_ROOT/../.." && pwd)"
if [ "${1:-}" = "--emit-scanned" ]; then
  sed -n '2s/^# guards: //p' "$0" | tr ' ' '\n'
  exit 0
fi
. "$REPO_ROOT/shared/tests/assert.sh"
RM="$PLUGIN_ROOT/README.md"
assert_file_grep "$RM" '^## Principles Instantiated$' "CLAUDE.md: 원칙 절은 레포 규칙 이름(Principles Instantiated)이다"
assert_file_absent "$RM" '^## 인스턴스화한 원칙$' "원칙 절의 옛 제목이 없다(plugin-audit 이 영어 제목만 읽는다)"
# 의도 점검 단계의 절을 지웠다 — 음의 단언은 양의 짝(의도 출처 절은 남는다)과 함께 선다.
assert_eq "$(grep -c '^### intent-critic' "$RM")" "0" "README 에 intent-critic 으로 시작하는 머리가 없다"
assert_eq "$(grep -c '^## 의도 출처 (`discover-spec.sh`)$' "$RM")" "1" "README 에 의도 출처 머리가 한 번 있다(양의 짝)"
hdr_n="$(grep -F "printf 'mode: %s" "$PLUGIN_ROOT/scripts/review-diff.sh" | grep -o '%s' | wc -l | tr -d ' ')"
assert_eq "$hdr_n" "11" "review-diff.sh 의 출력이 11 칸이다"
assert_contains "$(sed -n '1,40p' "$PLUGIN_ROOT/scripts/review-diff.sh")" "stdout 11줄" "review-diff.sh 머리 주석이 stdout 11줄이라 말한다(실제 출력과 같은 수)"
finish
