#!/usr/bin/env bash
# guards: shared/docreview/scripts/docreview_state.py shared/docreview/scripts/docreview_config.py shared/docreview/scripts/docreview_route.py shared/docreview/scripts/docreview_anchor.py shared/tests/fixtures/docreview/**
#
# docreview 원장의 **행동**을 고정한다 — 상태·라운드·게이트. 상태의 정본은 `docreview_state.py` 의 `GATE_ROWS` 다.
# 케이스 본문은 fixtures/docreview/cases.sh 에 있다(mutation 락과 공유). 로캘 케이스 셋의 본문만 이 파일 끝에 있다.
set -u
if [ "${1:-}" = "--emit-scanned" ]; then
  for s in state config route anchor; do echo "shared/docreview/scripts/docreview_$s.py"; done; bash "$(dirname "$0")/docreview_fixture_corpus.sh"; exit 0
fi
HERE="$(cd "$(dirname "$0")" && pwd)"
. "$HERE/assert.sh"
REPO_ROOT="$(cd "$HERE/../.." && pwd)"
SCRIPTS="${SCRIPTS:-$REPO_ROOT/plugins/spec-distill/scripts}"
. "$HERE/fixtures/docreview/cases.sh"
r1_templates_on
case_T37_cap_and_extra
case_config_defaults_disclosed
case_config_env_wins
case_config_entry_beats_profile
case_config_invalid_refused
case_config_maximum_refused
case_config_changes_between_rounds
case_config_profile_fields
case_config_profile_string_refused
case_config_rereview_count_never_decreases
case_T18_adopt_issues_permit
case_T19_reject_closes
case_T20_hold_becomes_ask
case_T21_permit_applied
case_AC38_related_declared_exempt_and_shown
case_AC3_related_changes_escaped
case_AC38_related_undeclared_still_frozen
case_AC38_related_refusals
case_AC38_related_declared_but_unchanged_disclosed
case_AC38_related_immutable_refused_and_frozen
case_AC38_related_insert_after
case_AC38_related_scoped_to_permit_round
case_AC38_related_uncountable_disclosed
case_AC38_audit_row1_forged_related_scope
case_AC38_audit_row2_edit_scope_immutable
case_AC38_audit_row3_insert_after_immutable
case_AC38_audit_row4_fix_intent_pass_validated
case_AC38_audit_row5_labels_never_apply
case_AC38_audit_row6_decision_log_append_only
case_AC38_audit_row9_declare_stale_permit
case_AC38_audit_row10_11_entry_flags
case_AC38_r3_f1_intent_pass_removed
case_AC38_r3_f2_revert_immutable_restored
case_AC38_r3_f3_log_section_fenced
case_AC38_r3_f3_positive_controls
case_AC38_r3_f4_headingless_transition
case_AC38_r3_f5_gate_adopt_unavailable
case_AC38_r3_f6_legacy_ledger_disclosed
case_AC38_r3_f7_invisible_blank_quote
case_AC38_r4_A_log_revert_keeps_engine_lines
case_AC38_r4_B_fake_log_lines
case_AC38_r4_C_log_recreated
case_AC38_r4_m3_invisible_letters
case_AC38_r4_m4_route_alternatives_filtered
case_AC38_r4_m1_revert_target_flagged
case_AC38_r4_snapshot_fields_cannot_switch_guards_off
case_AC38_r5_1_revert_to_absence_keeps_engine_lines
case_AC38_r5_2_window_upper_bound
case_AC38_r5_3_since_corrupt_and_legacy_once
case_AC38_r5_4_duplicate_engine_line
case_AC38_r5_5_combining_only_blank
case_T22_permit_expired_reraise
case_T22b_expired_superseded_unblocks
case_T23_post_adopt_applied
case_T24_post_reject_revert_permit
case_T25_revert_observed
case_T26_revert_missed_reraise
case_T27_intent_pass_records_scope
case_T29_fix_applied
case_T30_fix_unapplied_counts
case_T31_T34_blocked_fix_held_gate_opens
case_T32_ask_answered_unholds
case_T33_user_drops_fix
case_T36_freeze_exceptions_log_targets
case_T38_stagnation
case_AC13_stagnation_first_line
case_T39_gate_derivation
case_cap_zero_open_two_stage
case_AC40_extra_source_required
case_AC40_below_cap_approval_logged
case_AC13_open_count_and_label
case_precap_zero_open_not_two_stage
case_T45_decision_log_append_only
case_T12_immutable_permit_targets_summary
case_AC21_reraise_accumulates
case_AC21_reraise_dedup
case_AC21_unconsumed_counted
case_reraise_successor_immune_to_recritic
case_AC20_nonobligation_successors_still_block
case_AC20_reexpiry_blocks_again
case_AC20_stale_pointer_cleared_on_reobserve
case_AC22_expired_escape_hatch
case_AC22_nonexpired_states_still_refused
case_AC22_post_expiry_render_tail
case_AC22_stale_pointer_cleared_via_redecide
# 아래 케이스들은 매트릭스(test_docreview_mutations.sh)에서만 불리면 규칙이 실제로 깨져도
# 「양성대조 실패(계측기 고장)」로만 보고돼 행동 락으로는 안 잡힌다 — 그래서 여기도 등록한다.
case_AC22b_reraise_successor_hold_refused
case_AC22c_reraise_inherits_post_kind
case_AC22c_reraise_inherits_prev_hash
case_AC22c_reraise_preserves_pre_kind
case_choices_offered_equal_accepted
case_decide_reason_literals_not_open_and_expired
# escalated 케이스 넷 — 위와 같은 이유로 행동 락으로도 잰다.
case_escalated_accumulates
case_escalated_dedup
case_escalated_unconsumed_counted
case_escalated_dropped_fix_not_resurrected
# 교차 원장 케이스 — 위와 같은 이유로 여기 등록한다.
case_GR_held_decide_cross_ledger
case_GR_escalated_fix_blocks_approval
case_GR_escalated_fix_drop_clears_block
case_GR_escalated_fix_reason_persists
# 상태 디렉토리의 문서 정체 — init 거부 둘 · 그 양의 짝 · 빈 state-dir · 문서별 자리 도출.
case_init_other_doc_refused
case_init_other_profile_refused
case_init_same_doc_idempotent
case_init_empty_state_dir_refused
case_init_relative_doc_refused
case_state_dir_for_per_doc
# 관측은 원장의 함수: 건너뛴 라운드의 permit(적용 · 원복)을 뒤 라운드가 그 라운드의 스냅숏으로 따라잡는다.
case_E1_skipped_round_permit_caught_up
case_E5_revert_caught_up_by_its_round_snapshot
case_state_gloss_covers_gate_rows
# AC14 — 줄인 플래그 거부 · brief 원문 절 덧붙이기만 허용.
case_AC14_no_abbrev_flags
case_AC14_append_only_passes
case_AC14_append_only_plus_edit
case_AC14_line_hashes_only_immutable
# AC2 — 불변 절은 0열 새 목록 항목만 추가로 본다.
case_AC2_append_new_item_only
# AC15 — 엔진이 쓰는 줄의 모든 칸은 한 줄 문법.
case_AC15_log_line_one_line_every_field
case_AC15_forged_lines_gain_no_provenance
case_AC15_drop_reason_one_line
case_AC15_decide_quote_one_line
case_AC15_defer_row_one_line_escaped
# AC17 — 원장 요약값.
case_AC17_digest_mismatch_stops
case_AC17_digest_covers_engine_lines_and_body
case_AC17_digest_backfill_disclosed_once
case_AC17_digest_line_strip_stops
case_AC17_era_marker_failure_disclosed
case_AC17_legacy_disclosed_on_every_load
case_AC17_misplaced_or_malformed_digest_stops
# AC38 · AC15 — 사람이 내린 결정 줄은 엔진 명령(log-decision)으로 쓰고, 울타리는 그대로다.
case_AC38_human_decision_via_engine
case_fence_log_decision
case_AC38_human_decision_by_hand_still_frozen
case_AC38_human_decision_creates_section
case_AC38_human_decision_quote_one_line
case_AC38_human_decision_refusals
case_AC38_human_decision_no_ledger_baseline
case_AC38_human_decision_before_first_round_baseline
case_AC38_human_decision_count_prefix
case_lineage_protected_child_pushed_out
case_lineage_adopt_once_then_ask_again
case_lineage_immutable_child_fenced
case_AC13_table_row_with_adopted_decision
case_AC13_table_row_without_decision
case_AC13_table_rows_bound_with_declare
case_AC13_table_rows_without_declare
case_r1_template_isolated
case_r1_template_follows_doc_content
case_r1_template_key_engine_env
case_r1_template_round_start_after_call
case_r1_template_round_start_late_second_save
case_r1_template_unusable_falls_back
# 로캘이 UTF-8 이 아니어도 `state-dir-for` 가 내는 경로와 거부 줄의 바이트가 UTF-8 로캘 때와 같다 —
# 부르는 펜스는 이 바이트를 그대로 폴더 경로로 쓴다.
case_state_dir_for_non_utf8_locale() {
  local w L rc have; w="$(mktemp -d "${TMPDIR:-/tmp}/docreview.XXXXXX")" || { no "로캘: 임시 폴더를 만들지 못했다"; return; }
  mkdir "$w/시험레포" && printf '# 제목\n' > "$w/시험레포/한글.md"
  LC_ALL=en_US.UTF-8 py docreview_state.py state-dir-for --root "$w/시험레포" --doc "$w/시험레포/한글.md" >"$w/want" 2>"$w/err"; rc=$?
  assert_eq "$rc" "0" "로캘: UTF-8 로캘의 state-dir-for 는 rc 0"
  assert_contains "$(cat "$w/want")" "$w/시험레포/.docreview/" "로캘: UTF-8 로캘의 경로가 한글 폴더 아래다"
  LC_ALL=en_US.UTF-8 py docreview_state.py state-dir-for --root "$w/시험레포" --doc "문서/한글.md" >"$w/out" 2>"$w/want_err"
  assert_file_grep "$w/want_err" '문서/한글\.md' "로캘: UTF-8 로캘의 거부 줄이 한글 경로를 싣는다"
  for L in en_US.ISO8859-1 ko_KR.eucKR; do
    have="$(locale -a 2>/dev/null)"
    if ! grep -qx "$L" <<< "$have"; then printf '  SKIP: %s — locale -a 에 없다\n' "$L"; continue; fi
    LC_ALL="$L" py docreview_state.py state-dir-for --root "$w/시험레포" --doc "$w/시험레포/한글.md" >"$w/out" 2>"$w/err"; rc=$?
    assert_eq "$rc:$(od -An -tx1 <"$w/out")" "0:$(od -An -tx1 <"$w/want")" "로캘 ${L}: rc 0 이고 경로의 바이트가 UTF-8 로캘 때와 같다"
    LC_ALL="$L" py docreview_state.py state-dir-for --root "$w/시험레포" --doc "문서/한글.md" >"$w/out" 2>"$w/err"; rc=$?
    assert_eq "$rc:$(od -An -tx1 <"$w/err")" "1:$(od -An -tx1 <"$w/want_err")" "로캘 ${L}: 거부 줄(stderr)의 바이트가 UTF-8 로캘 때와 같다"
  done
  rm -rf "$w"
}
# 한글이 있는지는 파이썬이 본다 — grep 의 글자 범위는 로캘과 grep 판에 따라 오류로 끝난다.
has_hangul() { python3 -I -c 'import re, sys
sys.exit(0 if re.search("[\uac00-\ud7a3]", open(sys.argv[1], encoding="utf-8").read()) else 1)' "$1"; }
# 리뷰를 마무리하는 명령(`prepare-recritic` · `finalize`)과 `snapshot` 도 같다. `finalize` 는 원장을 저장한 뒤에 글을
# 내므로, 내보내다 멈추면 다음 `gate` 가 그 라운드를 정상으로 읽는다. 로캘마다 같은 원장을 같은 자리에 되돌려 놓고 부른다.
case_route_and_anchor_non_utf8_locale() {
  local w d L have critic codex p f s; w="$(mktemp -d "${TMPDIR:-/tmp}/docreview.XXXXXX")" || { no "로캘: 임시 폴더를 만들지 못했다"; return; }
  cp "$FX/design-sample.md" "$w/한글.md"
  d="$(mk_state "$w/한글.md" "$PROF_SD/design-doc.md")" && py docreview_state.py begin-round --state-dir "$d" >/dev/null || { no "로캘: 라운드를 열지 못했다"; rm -rf "$w"; return; }
  critic="$(critic_now "$d" "$FX/critic-r1.txt")"; codex="$(codex_now "$d" "$FX/codex-r1.yaml")"
  cp -Rp "$d" "$w/base"
  have="$(locale -a 2>/dev/null)"
  for L in en_US.UTF-8 en_US.ISO8859-1 ko_KR.eucKR; do
    if [ "$L" != en_US.UTF-8 ] && ! grep -qx "$L" <<< "$have"; then printf '  SKIP: %s — locale -a 에 없다\n' "$L"; continue; fi
    rm -rf "$d"; cp -Rp "$w/base" "$d"
    LC_ALL="$L" py docreview_route.py prepare-recritic --state-dir "$d" --critic "$critic" --codex "$codex" >"$w/$L.prep" 2>"$w/err"; p=$?
    LC_ALL="$L" py docreview_route.py finalize --state-dir "$d" --recritic-skipped --doc "$d/src/한글.md" >"$w/$L.fin" 2>>"$w/err"; f=$?
    LC_ALL="$L" py docreview_anchor.py snapshot "$d/src/한글.md" >"$w/$L.snap" 2>>"$w/err"; s=$?
    if [ "$p $f $s" = "0 0 0" ]; then ok "로캘 ${L}: prepare-recritic · finalize · snapshot 이 rc 0 이다"
    else no "로캘 ${L}: prepare-recritic · finalize · snapshot 의 rc 가 ${p} · ${f} · ${s} 다 — $(tr '\n' ' ' <"$w/err")"; fi
    if [ "$L" = en_US.UTF-8 ]; then
      for p in prep fin snap; do
        if has_hangul "$w/$L.$p"; then ok "로캘: UTF-8 로캘의 ${p} 출력에 한글이 있다"
        else no "로캘: UTF-8 로캘의 ${p} 출력에 한글이 있다"; printf '      file:     %s\n' "$w/$L.$p"; fi
      done
      continue
    fi
    for p in prep fin snap; do
      if cmp -s "$w/$L.$p" "$w/en_US.UTF-8.$p"; then ok "로캘 ${L}: ${p} 출력의 바이트가 UTF-8 로캘 때와 같다"
      else no "로캘 ${L}: ${p} 출력의 바이트가 UTF-8 로캘 때와 다르다 — $(tr '\n' ' ' <"$w/err")"; fi
    done
  done
  rm -rf "$w" "$d"
}
# 인자를 latin-1 로 푸는 로캘(리눅스)에서 받은 경로도 원래 바이트로 낸다 — 아니면 부르는 펜스가 깨진 이름의 폴더를 새로 만든다.
# macOS 의 파이썬은 로캘과 상관없이 인자를 UTF-8 로 풀어 이 꼴이 나오지 않는다. 그래서 푼 글자와 `os.fsencode` 를 직접 그렇게 둔다.
# 파일은 이 컴퓨터의 글자표로 열리므로, 여는 명령에는 깨진 이름의 사본을 함께 둔다.
latin1() { python3 -c '
import os, runpy, sys
script = sys.argv[1]
sys.argv = [script] + [os.fsencode(a).decode("latin-1") for a in sys.argv[2:]]
os.fsencode = lambda p: p if isinstance(p, bytes) else os.fspath(p).encode("latin-1", "surrogateescape")
sys.path.insert(0, os.path.dirname(script))
runpy.run_path(script, run_name="__main__")' "$SCRIPTS/$1" "${@:2}"; }
case_paths_from_latin1_argv() {
  local w d k run gf; w="$(mktemp -d "${TMPDIR:-/tmp}/docreview.XXXXXX")" || { no "latin-1 인자: 임시 폴더를 만들지 못했다"; return; }
  d="$(mk_state "$FX/design-sample.md" "$PROF_SD/design-doc.md")" && cp -Rp "$d" "$w/상태" && cp "$PROF_SD/design-doc.md" "$w/상태/profile.md" && cp "$FX/design-sample.md" "$w/한글.md" && mkdir "$w/원장" \
    && python3 -c 'import os, shutil, sys
for name in ("상태", "원장", "한글.md"):
    src, dst = (os.path.join(sys.argv[1], n) for n in (name, name.encode("utf-8").decode("latin-1")))
    (shutil.copytree if os.path.isdir(src) else shutil.copyfile)(src, dst)' "$w" || { no "latin-1 인자: 준비물을 만들지 못했다"; rm -rf "$w" "$d"; return; }
  for run in py latin1; do
    "$run" docreview_state.py state-dir-for --root "$w/상태" --doc "$w/한글.md" >"$w/$run.dir" 2>&1; echo "rc $?" >>"$w/$run.dir"
    "$run" docreview_state.py state-dir-for --root "$w/상태" --doc "문서/한글.md" >"$w/$run.refuse" 2>&1; echo "rc $?" >>"$w/$run.refuse"
    "$run" docreview_state.py profile-check "$w/상태/profile.md" >"$w/$run.profile" 2>&1; echo "rc $?" >>"$w/$run.profile"
    "$run" docreview_anchor.py snapshot "$w/한글.md" >"$w/$run.snapshot" 2>&1; echo "rc $?" >>"$w/$run.snapshot"
    "$run" docreview_route.py this-round --state-dir "$w/상태" --file "$w/없는 답.txt" >"$w/$run.this-round" 2>&1; echo "rc $?" >>"$w/$run.this-round"
    "$run" docreview_state.py gate-file --state-dir "$w/상태" >"$w/$run.gate-file" 2>&1; echo "rc $?" >>"$w/$run.gate-file"
    "$run" docreview_state.py init --state-dir "$w/원장" --doc "$w/한글.md" --profile "$w/상태/profile.md" >/dev/null 2>&1
    "$run" docreview_state.py init --state-dir "$w/원장" --doc "$w/상태/profile.md" --profile "$w/상태/profile.md" >"$w/$run.other-doc" 2>&1; echo "rc $?" >>"$w/$run.other-doc"
    gf="$(head -n 1 "$w/py.gate-file")"
    "$run" docreview_state.py gate --state-dir "$w/상태" --render --gate-file-result "$gf" >"$w/$run.render" 2>&1; echo "rc $?" >>"$w/$run.render"
  done
  for k in "dir:0:상태/" "refuse:1:문서/한글" "profile:0:상태/" "snapshot:0:/한글" "this-round:1:/없는 답" "gate-file:0:상태/" "render:0:상태/" \
           "other-doc:1:/원장\", \"state_doc\": \"$w/한글.md\", \"requested_doc\": \"$w/상태/profile.md\""; do
    run="${k%%:*}"; k="${k#*:}"
    if [ "$(tail -n 1 "$w/py.$run")" = "rc ${k%%:*}" ] && grep -qF -- "${k#*:}" "$w/py.$run"; then ok "latin-1 인자(${run}): 견줄 출력에 한글 경로가 있다"
    else no "latin-1 인자(${run}): 견줄 출력에 한글 경로가 없다 — $(tail -n 2 "$w/py.$run" | tr '\n' ' ' | cut -c1-300)"; fi
    if cmp -s "$w/py.$run" "$w/latin1.$run"; then ok "latin-1 인자(${run}): 경로를 원래 바이트로 낸다"
    else no "latin-1 인자(${run}): 출력이 다르다 — $(diff "$w/py.$run" "$w/latin1.$run" | tail -n 1 | cut -c1-300)"; fi
  done
  rm -rf "$w" "$d"
}
case_state_dir_for_non_utf8_locale
case_route_and_anchor_non_utf8_locale
case_paths_from_latin1_argv
finish
