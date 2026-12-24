#!/usr/bin/env bash
# SKILL.md orchestration verification (static grep approach).
#
# Wraps spec verification steps:
#   V2b: decision-question anchor (one pass — lowered-findings gate only)
#
# Protocol-shape coverage (dispatch ordering, proximity, fan-out membership) lives in
# tests/harness/test_skill_orchestration_behavior.sh and tests/test_one_pipeline_surface.sh.
#
# Exit 0 if all pass; non-zero with diagnostic on first failure.

set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)"
S="$ROOT/quality-gates/skills/quality-pipeline/SKILL.md"

if [[ ! -f "$S" ]]; then
  echo "FAIL: SKILL.md not found at $S"
  exit 1
fi

# ============== V2b: Decision-question anchor (AC6/7) ==============
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"
# 한 실행은 한 번 지난다 — 고치기 반복의 결정 질문(`qg 반복 N: <ask-line>`)은 없고, 남은 결정 질문은
# 낮춘 지적 게이트 하나다. 앵커는 글자 그대로 찾는다(grep -F).
lowered_q=$(grep -cF '낮춘 지적 가운데 되올릴 것을 고르게 한다' "$S" || true)
if [[ "$lowered_q" -ne 1 ]]; then
  echo "FAIL V2b uniqueness: lowered-findings question appears in $lowered_q lines (expected 1)"
  exit 1
fi
echo "PASS V2b (lowered-findings question: 1)"

finish
