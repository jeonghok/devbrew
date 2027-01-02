#!/usr/bin/env bash
# guards: plugins/quality-gates/skills/*/SKILL.md
# AC2 — 문서 비평 skill 이 adversarial 에게 넘기는 경로를 사실대로 말한다.
set -u
# test_guards_coverage_bidirectional.sh 가 읽는다 — 이 락이 여는 파일(리포 상대)을 낸다.
if [ "${1:-}" = "--emit-scanned" ]; then
  cd "$(dirname "$0")/../../.." || exit 1
  ls plugins/quality-gates/skills/*/SKILL.md
  exit 0
fi
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
SK="$(ls "$ROOT"/plugins/quality-gates/skills/*/SKILL.md | xargs grep -l 'artifact-adversarial' | head -1)"
# E2c 는 경로 문자열을 고정한다(inode 는 고정하지 않는다) — 「그 파일로 고정」은 그보다 큰 약속이다.
assert_file_absent "$SK" '그 파일로 고정' "adversarial 문장은 경로를 고정한다고 말한다(미룸)"
assert_contains "$(cat "$SK")" "E2c 가 인가한 그 경로로 읽게" "adversarial 문장 양성 짝(그 경로로)"
finish
