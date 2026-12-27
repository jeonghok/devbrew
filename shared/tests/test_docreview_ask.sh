#!/usr/bin/env bash
# guards: shared/docreview/scripts/docreview_ask.py shared/docreview/scripts/docreview_advice.py shared/docreview/scripts/docreview_route.py shared/docreview/scripts/docreview_state.py shared/docreview/scripts/docreview_config.py shared/docreview/scripts/nofollow_write.py plugins/*/references/docreview-profiles/*.md shared/tests/fixtures/docreview/**
#
# 전문 파일 · 결과 글의 전문 줄 · 부재 표기의 행동 — 전문 파일은 설계 2026-11-15-present-tradeoffs AC5,
# 결과 글의 전문 줄과 그 사유는 설계 2026-12-24-docreview-text-strip §3.
# 케이스 본문은 fixtures/docreview/cases_ask.sh 에 있다.
set -u
if [ "${1:-}" = "--emit-scanned" ]; then
  echo "shared/docreview/scripts/docreview_ask.py"
  echo "shared/docreview/scripts/docreview_advice.py"; echo "shared/docreview/scripts/docreview_route.py"
  echo "shared/docreview/scripts/docreview_state.py"; echo "shared/docreview/scripts/docreview_config.py"
  echo "shared/docreview/scripts/nofollow_write.py"
  git ls-files -- 'plugins/*/references/docreview-profiles/*.md'
  bash "$(dirname "$0")/docreview_fixture_corpus.sh"; exit 0
fi
HERE="$(cd "$(dirname "$0")" && pwd)"
. "$HERE/assert.sh"
REPO_ROOT="$(cd "$HERE/../.." && pwd)"
SCRIPTS="${SCRIPTS:-$REPO_ROOT/plugins/spec-distill/scripts}"
. "$HERE/fixtures/docreview/cases.sh"
. "$HERE/fixtures/docreview/cases_advice.sh"
. "$HERE/fixtures/docreview/cases_ask.sh"
r1_templates_on
ask_prep_template_on
case_gate_render_absent_fields
case_gate_render_fields_without_view
case_gate_text_gate_file_failed
case_gate_text_module_missing
case_gate_file_two_zones_match_render
case_gate_file_originals_preserved
case_gate_file_channel_zone_not_duplicated
case_gate_file_advice_included
case_gate_file_round_and_rejected
case_gate_file_symlink_refused
case_gate_file_ledger_untouched
case_gate_file_success_feeds_gate_text
case_gate_file_module_missing
case_gate_file_is_write_command
case_ask_display_path
case_ask_originals_block_unit
case_ask_prep_copy_isolated
finish
