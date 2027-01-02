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
BODY="$ROOT/quality-gates/skills/quality-pipeline/SKILL.md"
. "$ROOT/quality-gates/tests/lib/reconstruct-skill.sh"
S="$(reconstruct_skill_md "$BODY")" || { echo "FAIL: 본문과 단계 파일을 되붙이지 못했다 — 아래 확인이 공허하다"; exit 1; }
trap 'rm -f "$S"' EXIT

if [[ ! -f "$S" ]]; then
  echo "FAIL: SKILL.md not found at $S"
  exit 1
fi

# ============== V2b: Decision-question anchor (AC6/7) ==============
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"
# 낮춘 지적 게이트의 결정 질문이 본문에 하나인지 본다. 고치기 반복의 질문이 없는 것은
# test_one_pipeline_surface.sh 의 case_one_pass_flow 가 본다. 앵커는 글자 그대로 찾는다(grep -F).
lowered_q=$(grep -cF '낮춘 지적 가운데 되올릴 것을 고르게 한다' "$S" || true)
if [[ "$lowered_q" -ne 1 ]]; then
  echo "FAIL V2b uniqueness: lowered-findings question appears in $lowered_q lines (expected 1)"
  exit 1
fi
echo "PASS V2b (lowered-findings question: 1)"

finish
