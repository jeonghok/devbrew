#!/usr/bin/env bash
# guards: plugins/quality-gates/README.md
#
# README 원칙 절 제목이 Principles Instantiated 인지와, review-diff.sh 의 출력 칸 수가 그 스크립트 머리 주석의 줄 수와 맞는지 문다.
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
hdr_n="$(grep -F "printf 'mode: %s" "$PLUGIN_ROOT/scripts/review-diff.sh" | grep -o '%s' | wc -l | tr -d ' ')"
assert_eq "$hdr_n" "11" "review-diff.sh 의 출력이 11 칸이다"
assert_contains "$(sed -n '1,40p' "$PLUGIN_ROOT/scripts/review-diff.sh")" "stdout 11줄" "review-diff.sh 머리 주석이 stdout 11줄이라 말한다(실제 출력과 같은 수)"
finish
