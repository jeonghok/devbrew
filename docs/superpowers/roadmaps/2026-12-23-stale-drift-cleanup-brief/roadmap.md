---
type: roadmap
source_brief: docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.md
---

# 레포 안팎의 낡고 갈라진 곳 정비 — 로드맵

승인된 분해안의 에픽 지도다. 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. 상태 칸은 없다 — 단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다.

## 에픽

### E1 — 판을 머지 직전에 고르기
- 의도: 정비 PR 이 여럿 열려도 같은 판으로 합쳐지지 않아, 고친 것이 설치본에 빠짐없이 닿는다
- 범위:
  - 한다: 브랜치에서는 CHANGELOG 의 `Unreleased` 에만 적고 머지 직전 main 을 합친 뒤 「main 의 판 + 1」 을 적는 작은 스크립트(이슈 #470) · 그 순서에 맞게 CLAUDE.md 와 커밋 · PR 규칙, 지휘 문서 고치기 · 판을 보는 테스트 둘 맞추기
  - 안 한다: 자동 릴리스 도구 · 머지를 막는 훅
- 의존: 없음
- 브랜치: feature/version-at-merge
- 묶음: E1.md
- 경로 예약: CLAUDE.md, docs/git-workflow/commit-conventions.md, docs/git-workflow/pr-process.md, plugins/quality-gates/tests/test_governance_no_capability_caps.sh, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/references/conductor-state-branch.md, shared/tests/test_changelog_integrity.sh, shared/tests/test_version_bump_merge.sh, tools/release/
- 크기: 작음
- 병렬: 없음(순서 첫째)
- 순서 이유: 다른 정비 PR 이 모두 판을 올린다
- 근거: 이슈 #470 · 사용자가 2026-12-16 에 정한 방향

### E2 — 첫 문서와 레포 규칙
- 의도: 레포를 처음 읽는 사람과 모델이 README · CLAUDE.md · 규칙 문서에서 맞는 사실만 읽는다
- 범위:
  - 한다: README 의 플러그인 표 · 설치 주소 · 없는 폴더 고치기 · 커밋 규칙의 영어 명령형을 한국어 규칙에 맞추기 · 저술 가이드의 필수 절에서 원칙 번호 걷기 · shared/README 고치기 · 이 문서들의 문장을 보는 테스트가 원칙 번호에 기대지 않게 하기 · 메모리의 규칙 하나를 저술 가이드로 옮기기(`records-result.md` 의 「메모리」)
  - 안 한다: 플러그인 README 둘 · project-init 줄 지우기(E3) · 끝난 설계문서
- 의존: E1
- 브랜치: feature/stale-first-docs, feature/stale-first-docs-tests
- 묶음: E2.md
- 경로 예약: .gitignore, CLAUDE.md, README.md, REVIEW.md, docs/git-workflow/branch-strategy.md, docs/git-workflow/commit-conventions.md, docs/git-workflow/pr-process.md, docs/plugin-authoring.md, docs/removed-tests.md, docs/testing.md, plugins/quality-gates/tests/test_governance_no_capability_caps.sh, shared/README.md, shared/tests/test_charter_citations.sh, shared/tests/test_plugin_description_parity.sh
- 크기: 발견 65건(중복 포함) — 피해 높음 3 · 중간 16
- 병렬: E4 · E5 · E6 · E7 · E8
- 순서 이유: CLAUDE.md 와 커밋 규칙을 E1 이 먼저 고친다
- 근거: 02 · 25 · 28 조사

### E3 — project-init 제거
- 의도: 쓰지 않기로 한 플러그인이 설치본과 다른 플러그인의 글 · 테스트에 남지 않는다
- 범위:
  - 한다: 플러그인 폴더와 마켓플레이스 항목 지우기 · `renames` 에 null 로 제거 기록 · 이름을 적은 첫 문서와 공용 진입 검사, 테스트 고치기 · 그 공용 파일에서 나온 발견 함께 고치기 · project-init 을 걷기로 한 네 곳이 정말 걷혔는지 다시 보기(`records-result.md` 의 「새로 본 것」)
  - 안 한다: `docs/git-workflow/` 지우기(spec-distill 이 브랜치 규칙으로 읽는다) · spec-distill README 와 지휘 스크립트의 언급(E6 · E7 이 이름 없이 고쳐 쓴다) · 받아 둔 설치 파일의 강제 삭제(설계에서 묻는다)
- 의존: E1, E2
- 브랜치: feature/remove-project-init
- 묶음: E3.md
- 경로 예약: .claude-plugin/marketplace.json, CLAUDE.md, README.md, docs/git-workflow/pr-process.md, docs/plugin-authoring.md, docs/removed-tests.md, plugins/project-init/, plugins/quality-gates/tests/test_governance_no_capability_caps.sh, plugins/quality-gates/tests/test_utf8_explicit.py, plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh, shared/README.md, shared/entry/check_invocation_surface.py, shared/python/, shared/tests/fixtures/hookprobe/, shared/tests/fixtures/seamprobe/, shared/tests/test_changelog_integrity.sh, shared/tests/test_check_deps.sh, shared/tests/test_entry_dep_needs.sh, shared/tests/test_entry_preflight.sh, shared/tests/test_inline_python_isolated.sh, shared/tests/test_invocation_surface.sh, shared/tests/test_python_floor.sh, shared/tests/test_skill_cost_class_place.sh, shared/tests/test_switch_tables.sh
- 크기: 발견 46건(중복 포함) — 피해 높음 1 · 중간 7
- 병렬: E4 · E5 · E6 · E7 · E8
- 순서 이유: 첫 문서 넷과 그 테스트를 E2 와 함께 고친다
- 근거: 03 조사 · 이름을 적은 산 파일 찾기

### E4 — 품질 게이트
- 의도: 품질 게이트가 재지 않은 것을 사실로 알리지 않고, 테스트가 실제로 틀린 것을 잡는다
- 범위:
  - 한다: 리뷰 범위 알림 · 재지 않은 새 실패 수 · 설명서 고치기 · 원칙 번호 걷기 · 늘 통과하는 테스트 고치고 겹치는 것은 표로 승인받아 지우기 · 이슈 #267 · #377 · #266 가운데 이 영역 몫 · 고칠 때 앞선 결정 함께 보기(`records-result.md` 처분표의 「넘김 E4」 행)
  - 안 한다: 탐지 리뷰어 바꾸기 · 보안 리뷰어에 웹 주기(#430) · 끄기 변수 질문(E9) · 죽은 e2e 시나리오는 앞선 결정을 다시 물은 뒤에만
- 의존: E1
- 브랜치: feature/stale-quality-gates, feature/stale-quality-gates-cleanup
- 묶음: E4.md
- 경로 예약: plugins/quality-gates/README.md, plugins/quality-gates/agents/, plugins/quality-gates/dependencies.md, plugins/quality-gates/references/, plugins/quality-gates/scripts/angles.py, plugins/quality-gates/scripts/artifact_branch_guard.sh, plugins/quality-gates/scripts/artifact_max_rounds.sh, plugins/quality-gates/scripts/artifact_path_auth.py, plugins/quality-gates/scripts/build_artifact_codex_prompt.py, plugins/quality-gates/scripts/build_codex_prompt.py, plugins/quality-gates/scripts/check-review-scope.sh, plugins/quality-gates/scripts/discover-spec.sh, plugins/quality-gates/scripts/doc_paths.py, plugins/quality-gates/scripts/e2e-state.sh, plugins/quality-gates/scripts/extract_codex_artifact_yaml.py, plugins/quality-gates/scripts/publish-comment.sh, plugins/quality-gates/scripts/qg-gc.py, plugins/quality-gates/scripts/qg-worktree.sh, plugins/quality-gates/scripts/qg_nonce.py, plugins/quality-gates/scripts/resolve-topic.sh, plugins/quality-gates/scripts/review-diff.sh, plugins/quality-gates/scripts/run_codex_reviewer.sh, plugins/quality-gates/scripts/scope_tuple.py, plugins/quality-gates/scripts/secret-scan.py, plugins/quality-gates/scripts/setup-qg.sh, plugins/quality-gates/scripts/synthesize_artifact_findings.py, plugins/quality-gates/scripts/synthesize_findings.py, plugins/quality-gates/scripts/verdict.py, plugins/quality-gates/scripts/with-suite-lock.sh, plugins/quality-gates/skills/, plugins/quality-gates/switches.md, plugins/quality-gates/tests/codex-blessed-red.txt, plugins/quality-gates/tests/e2e-scenarios.md, plugins/quality-gates/tests/fixtures/, plugins/quality-gates/tests/harness/, plugins/quality-gates/tests/lib/, plugins/quality-gates/tests/mocks/, plugins/quality-gates/tests/spike/, plugins/quality-gates/tests/test_a20_tool_agnostic_scope.py, plugins/quality-gates/tests/test_agent_color.sh, plugins/quality-gates/tests/test_agent_frontmatter_keys.sh, plugins/quality-gates/tests/test_agent_model_mutation.sh, plugins/quality-gates/tests/test_agent_tools_lock_differential.sh, plugins/quality-gates/tests/test_agent_tools_lock_mutation.sh, plugins/quality-gates/tests/test_angle_coverage.sh, plugins/quality-gates/tests/test_artifact_bounds.sh, plugins/quality-gates/tests/test_artifact_codex_reviewer.sh, plugins/quality-gates/tests/test_artifact_critic_frontmatter.sh, plugins/quality-gates/tests/test_artifact_slots.sh, plugins/quality-gates/tests/test_code_recritic_frontmatter.sh, plugins/quality-gates/tests/test_codex_backward_compat.sh, plugins/quality-gates/tests/test_codex_copies_agree.sh, plugins/quality-gates/tests/test_codex_dispatch_invariant.sh, plugins/quality-gates/tests/test_codex_gate_observation.sh, plugins/quality-gates/tests/test_codex_prompt_untrusted_clause.sh, plugins/quality-gates/tests/test_codex_result_banner.sh, plugins/quality-gates/tests/test_codex_reviewer_frontmatter.sh, plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh, plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh, plugins/quality-gates/tests/test_codex_runner_scratch_cleanup.sh, plugins/quality-gates/tests/test_compute_test_scope_candidates.sh, plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh, plugins/quality-gates/tests/test_detect_codex.sh, plugins/quality-gates/tests/test_detector_failure_e2e.sh, plugins/quality-gates/tests/test_diff_test_results.py, plugins/quality-gates/tests/test_differential_procedure.sh, plugins/quality-gates/tests/test_discover_spec.sh, plugins/quality-gates/tests/test_discover_spec_keys.sh, plugins/quality-gates/tests/test_e2e_docs.sh, plugins/quality-gates/tests/test_e2e_state.sh, plugins/quality-gates/tests/test_e2e_verdict.sh, plugins/quality-gates/tests/test_entry_safety_e1_e6.sh, plugins/quality-gates/tests/test_gate_era_prose_absent.sh, plugins/quality-gates/tests/test_gh_repo.sh, plugins/quality-gates/tests/test_guards_declaration_mapping.sh, plugins/quality-gates/tests/test_heredoc_nonce.sh, plugins/quality-gates/tests/test_law2_prose.sh, plugins/quality-gates/tests/test_no_secret_prompts.py, plugins/quality-gates/tests/test_one_pipeline_surface.sh, plugins/quality-gates/tests/test_plain_field_path.sh, plugins/quality-gates/tests/test_plain_qg_templates.sh, plugins/quality-gates/tests/test_plain_readme.sh, plugins/quality-gates/tests/test_plain_synth_output.sh, plugins/quality-gates/tests/test_precheck_retired.sh, plugins/quality-gates/tests/test_publish_comment_sink.sh, plugins/quality-gates/tests/test_publish_pipeline_wiring.sh, plugins/quality-gates/tests/test_publish_surface_removed.sh, plugins/quality-gates/tests/test_qg_critique_routing.sh, plugins/quality-gates/tests/test_qg_false_clean_floor.sh, plugins/quality-gates/tests/test_qg_gc.py, plugins/quality-gates/tests/test_qg_nonce.py, plugins/quality-gates/tests/test_qg_worktree_helper.sh, plugins/quality-gates/tests/test_range_wiring.sh, plugins/quality-gates/tests/test_readme_scope_reconcile.sh, plugins/quality-gates/tests/test_recritic_code_profile.sh, plugins/quality-gates/tests/test_removed_plan_arg.sh, plugins/quality-gates/tests/test_resolve_baseline.sh, plugins/quality-gates/tests/test_review_diff.sh, plugins/quality-gates/tests/test_review_scope_composition.sh, plugins/quality-gates/tests/test_run_test_selection.sh, plugins/quality-gates/tests/test_run_tmp_cleanup.sh, plugins/quality-gates/tests/test_runner_adapters.sh, plugins/quality-gates/tests/test_sandbox_enforced.sh, plugins/quality-gates/tests/test_seal_no_side_effects.sh, plugins/quality-gates/tests/test_secret_scan.py, plugins/quality-gates/tests/test_secret_scan_fp.py, plugins/quality-gates/tests/test_security_reviewer_behavior.py, plugins/quality-gates/tests/test_security_reviewer_persona.sh, plugins/quality-gates/tests/test_setup_qg.sh, plugins/quality-gates/tests/test_skill_bash_allowlist_narrow.sh, plugins/quality-gates/tests/test_skill_codex_skip_prose.sh, plugins/quality-gates/tests/test_skill_drop_notice_consumed.sh, plugins/quality-gates/tests/test_skill_orchestration.sh, plugins/quality-gates/tests/test_skill_run_contract.sh, plugins/quality-gates/tests/test_slot_files.sh, plugins/quality-gates/tests/test_synthesize_artifact_findings.sh, plugins/quality-gates/tests/test_synthesize_disposition.sh, plugins/quality-gates/tests/test_synthesize_findings.sh, plugins/quality-gates/tests/test_synthesize_findings_adjudication.py, plugins/quality-gates/tests/test_synthesize_pre_merge.py, plugins/quality-gates/tests/test_synthesize_promoted_findings.sh, plugins/quality-gates/tests/test_synthesize_recritic.sh, plugins/quality-gates/tests/test_topic_boundary.sh, plugins/quality-gates/tests/test_v1_verdict_line.sh, plugins/quality-gates/tests/test_v_requirements.sh, plugins/quality-gates/tests/test_verdict_no_reread.sh, plugins/quality-gates/tests/test_verdict_vocabulary.sh, plugins/quality-gates/tests/test_with_suite_lock.sh, plugins/quality-gates/tests/test_worktree.sh, shared/worktree/qg-worktree.sh
- 크기: 발견 210건(중복 포함) — 피해 높음 2 · 중간 44
- 병렬: E2 · E3 · E5 · E6 · E7 · E8
- 순서 이유: skill 크기 줄이기 E5 가 이 뒤에 나눈다
- 근거: 04 · 05 · 07 · 17 · 18 조사

### E5 — 공용 엔진과 전체 테스트 실행기
- 의도: 두 플러그인이 함께 쓰는 리뷰 엔진 · codex 연결 · 테스트 실행기가 틀린 결과를 내지 않는다
- 범위:
  - 한다: 코드 블록 안의 # 을 절 끝으로 읽는 버그 · 테스트가 실제 리뷰 기록 폴더에 시험용 폴더를 남기는 것 · 테스트 0개를 성공으로 끝내는 전체 실행 · codex 오류 분류 · 로드맵마다 따로인 테스트 잠금(이슈 #321) · 원칙 번호 걷기 · 늘 통과하는 테스트 · 설계문서의 `## 미룸` 안에 붙는 참고 표(`records-result.md` 의 「새로 본 것」 — 쓰는 쪽. E7 과 함께 어느 쪽을 고칠지 정한다)
  - 안 한다: 엔진의 규칙과 상한 바꾸기 · 공용 설정(E6 · E7) · 코드 블록 판별 이슈 #468(E7)
- 의존: E1
- 브랜치: feature/stale-shared-engine, feature/stale-shared-engine-text
- 묶음: E5.md
- 경로 예약: plugins/quality-gates/scripts/codex_prompt_common.py, plugins/quality-gates/scripts/gc_common.py, plugins/quality-gates/scripts/runner_common.sh, plugins/spec-distill/agents/doc-critic-web.md, plugins/spec-distill/agents/doc-critic.md, plugins/spec-distill/agents/doc-recritic.md, plugins/spec-distill/scripts/codex_prompt_common.py, plugins/spec-distill/scripts/gc_common.py, plugins/spec-distill/scripts/ledger_sweep.py, plugins/spec-distill/tests/test_begin_round_snapshot.sh, plugins/spec-distill/tests/test_ledger_sweep.py, plugins/spec-distill/tests/test_reviewing_brief_residue.sh, plugins/spec-distill/tests/test_reviewing_spec_residue.sh, plugins/spec-distill/tests/test_state_dir_writes.sh, pyproject.toml, shared/codex/, shared/deps/, shared/docreview/, shared/gc/, shared/suite-lock/, shared/test-selection/, shared/tests/assert.sh, shared/tests/docreview_fixture_corpus.sh, shared/tests/fixtures/adjudication/, shared/tests/fixtures/docreview/, shared/tests/presence_corpus.sh, shared/tests/test_adjudication_consumed.sh, shared/tests/test_adjudication_wiring.sh, shared/tests/test_agent_input_slots.sh, shared/tests/test_assert_behavior.sh, shared/tests/test_codex_runner_scratch_trap_order.sh, shared/tests/test_copy_of_contract.sh, shared/tests/test_cost_disclosure.sh, shared/tests/test_dispatch_disposition.sh, shared/tests/test_dispatch_name_defined.sh, shared/tests/test_docreview_agent_fields.sh, shared/tests/test_docreview_agents.sh, shared/tests/test_docreview_codex.sh, shared/tests/test_docreview_copy_set.sh, shared/tests/test_docreview_golden.sh, shared/tests/test_docreview_layer1_wiring.sh, shared/tests/test_docreview_mutations.sh, shared/tests/test_docreview_procedure_paths.sh, shared/tests/test_docreview_profile_schema.sh, shared/tests/test_docreview_state.sh, shared/tests/test_model_tier_sites.sh, shared/tests/test_no_new_duplication.sh, shared/tests/test_nofollow_write.sh, shared/tests/test_plugin_root_no_cwd_fallback.sh, shared/tests/test_presence_corpus_behavior.sh, shared/tests/test_runner_disposition.sh, shared/tests/test_shell_tests_executable.sh, shared/tests/test_skill_reference_pointers.sh, shared/tests/test_variant_of_contract.sh, shared/tests/test_workspace.py, shared/workspace/, tools/adjudication/, tools/plain-language/README.md, tools/plain-language/token_boundary.py, tools/plugin-evals/, tools/suite/
- 크기: 발견 161건(중복 포함) — 피해 높음 1 · 중간 31
- 병렬: E2 · E3 · E4 · E6 · E7 · E8
- 순서 이유: 열린 PR 과 겹치는 발견이 0건이라 바로 고칠 수 있다
- 근거: 06 · 15 · 16 · 23 · 24 조사

### E6 — 앞단과 문서 리뷰 skill
- 의도: 의도 맞추기부터 로드맵 잡기까지의 글과 스크립트가 지금 동작과 맞고, 옛 seed 길이 남지 않는다
- 범위:
  - 한다: 옛 seed 로 시작하는 길 끊기(거절 줄 두기 · 남길 확인 세 사례 옮긴 뒤 테스트 지우기 · 이슈 #487) · 적으라는 대로 적으면 검사가 실패하는 글 고치기 · spec-distill README 와 리뷰 프로필 고치기 · 원칙 번호 걷기 · 이슈 #488 · #490 · #480 · 다시 본 「하지 않음」 가운데 E6 몫과 메모리의 규칙 하나 옮기기(`records-result.md` 의 「다시 본 「하지 않음」」 · 「메모리」)
  - 안 한다: 끝난 옛 brief 를 읽는 옛 이름과 기록 템플릿 지우기 · 끄기 변수 질문(E9) · skill 파일 나누기
- 의존: E1
- 브랜치: feature/stale-front-stage, feature/stale-front-stage-text
- 묶음: E6.md
- 경로 예약: docs/removed-tests.md, plugins/spec-distill/README.md, plugins/spec-distill/agents/blind-spot-prober.md, plugins/spec-distill/agents/coverage-mapper.md, plugins/spec-distill/agents/open-researcher.md, plugins/spec-distill/agents/repo-researcher.md, plugins/spec-distill/agents/saturation-judge.md, plugins/spec-distill/agents/steelman-builder.md, plugins/spec-distill/dependencies.md, plugins/spec-distill/references/compression.md, plugins/spec-distill/references/docreview-profiles/, plugins/spec-distill/references/existing-first.md, plugins/spec-distill/references/proceed-gate.md, plugins/spec-distill/references/research-claims.md, plugins/spec-distill/references/trivia-escape.md, plugins/spec-distill/scripts/brief_review_state.py, plugins/spec-distill/scripts/build_brief_bundle.py, plugins/spec-distill/scripts/check_brief.py, plugins/spec-distill/scripts/check_verbatim_coverage.py, plugins/spec-distill/scripts/hook_common.py, plugins/spec-distill/scripts/interview_state.py, plugins/spec-distill/scripts/raw_source.py, plugins/spec-distill/scripts/record_source.py, plugins/spec-distill/scripts/review_entry.py, plugins/spec-distill/scripts/roadmap_draft_entry.py, plugins/spec-distill/scripts/roadmap_render.py, plugins/spec-distill/scripts/roadmap_write.py, plugins/spec-distill/scripts/seed_body.py, plugins/spec-distill/scripts/seed_provenance.py, plugins/spec-distill/scripts/seed_review_log.py, plugins/spec-distill/scripts/spec_review_bundle.py, plugins/spec-distill/scripts/state_path.py, plugins/spec-distill/scripts/user_words_model.py, plugins/spec-distill/skills/context-build/, plugins/spec-distill/skills/intent-sync/, plugins/spec-distill/skills/reviewing-brief/, plugins/spec-distill/skills/roadmap-draft/, plugins/spec-distill/skills/spec-review/, plugins/spec-distill/switches.md, plugins/spec-distill/templates/interview-audit-template.md, plugins/spec-distill/templates/interview-brief-template.md, plugins/spec-distill/templates/interview-seed-audit-template.md, plugins/spec-distill/templates/roadmap-template.md, plugins/spec-distill/tests/fixtures/brief-closing-irrelevant.md, plugins/spec-distill/tests/fixtures/brief-closing-saturation.md, plugins/spec-distill/tests/fixtures/brief-verbatim-p21-laundering.md, plugins/spec-distill/tests/fixtures/interview-brief-na-tried.md, plugins/spec-distill/tests/fixtures/interview-brief-review-only-no-reject.md, plugins/spec-distill/tests/fixtures/interview-brief-review-record-malformed.md, plugins/spec-distill/tests/fixtures/interview-brief-steelman-empty.md, plugins/spec-distill/tests/fixtures/interview-brief-v2-valid.md, plugins/spec-distill/tests/fixtures/reviewer-output-mixed.md, plugins/spec-distill/tests/grammar_vs_markdown_it_check.py, plugins/spec-distill/tests/mocks/, plugins/spec-distill/tests/test_blind_spot_prober_frontmatter.sh, plugins/spec-distill/tests/test_brief_agents.sh, plugins/spec-distill/tests/test_brief_bundle.sh, plugins/spec-distill/tests/test_brief_line_readers.py, plugins/spec-distill/tests/test_brief_no_length_cap.sh, plugins/spec-distill/tests/test_brief_no_statement_cap.sh, plugins/spec-distill/tests/test_brief_review_entry.sh, plugins/spec-distill/tests/test_brief_review_meta.sh, plugins/spec-distill/tests/test_brief_review_ng3.sh, plugins/spec-distill/tests/test_brief_review_no_external_precondition.sh, plugins/spec-distill/tests/test_brief_review_short.sh, plugins/spec-distill/tests/test_brief_review_state.py, plugins/spec-distill/tests/test_brief_verbatim_full.sh, plugins/spec-distill/tests/test_check_brief.sh, plugins/spec-distill/tests/test_check_brief_frontmatter.py, plugins/spec-distill/tests/test_check_verbatim_coverage.sh, plugins/spec-distill/tests/test_codex_findings_to_yaml.py, plugins/spec-distill/tests/test_compression_adopters.sh, plugins/spec-distill/tests/test_conducting_interview_stage.sh, plugins/spec-distill/tests/test_context_worktree_entry.sh, plugins/spec-distill/tests/test_decompose_surface.sh, plugins/spec-distill/tests/test_distortion_devices.sh, plugins/spec-distill/tests/test_finish_commit_roadmap.sh, plugins/spec-distill/tests/test_finish_pr_merge.sh, plugins/spec-distill/tests/test_finishing_block_scope.py, plugins/spec-distill/tests/test_framing_raw_source.sh, plugins/spec-distill/tests/test_fresh_evidence.sh, plugins/spec-distill/tests/test_grammar_vs_markdown_it.sh, plugins/spec-distill/tests/test_handoff_design_mode.sh, plugins/spec-distill/tests/test_handoff_kill_switch.sh, plugins/spec-distill/tests/test_intent_layers_release.sh, plugins/spec-distill/tests/test_intent_sync_blocks.sh, plugins/spec-distill/tests/test_interview_raw_source_entry.sh, plugins/spec-distill/tests/test_interview_state.py, plugins/spec-distill/tests/test_interview_state_flow.sh, plugins/spec-distill/tests/test_ledger_root.sh, plugins/spec-distill/tests/test_legacy_names.py, plugins/spec-distill/tests/test_overdesign_rubric.sh, plugins/spec-distill/tests/test_plain_gate_templates.sh, plugins/spec-distill/tests/test_pm_interview_entry.sh, plugins/spec-distill/tests/test_proceed_gate_adopters.sh, plugins/spec-distill/tests/test_r2_bypass_residue.py, plugins/spec-distill/tests/test_raw_source.py, plugins/spec-distill/tests/test_raw_source_profiles.sh, plugins/spec-distill/tests/test_raw_source_text.py, plugins/spec-distill/tests/test_readme_sync.sh, plugins/spec-distill/tests/test_request_framing_entry.sh, plugins/spec-distill/tests/test_request_framing_open.sh, plugins/spec-distill/tests/test_rereview_cap_consistency.sh, plugins/spec-distill/tests/test_research_agents_frontmatter.sh, plugins/spec-distill/tests/test_research_claims_contract.sh, plugins/spec-distill/tests/test_resume_candidate_names.sh, plugins/spec-distill/tests/test_review_entry.py, plugins/spec-distill/tests/test_review_hook_removed.py, plugins/spec-distill/tests/test_reviewing_brief_skill.sh, plugins/spec-distill/tests/test_reviewing_spec_design_only.sh, plugins/spec-distill/tests/test_reviewing_spec_disclosure.sh, plugins/spec-distill/tests/test_reviewing_spec_entry_fence.sh, plugins/spec-distill/tests/test_roadmap_draft_entry.py, plugins/spec-distill/tests/test_roadmap_draft_skill.sh, plugins/spec-distill/tests/test_roadmap_ontology.py, plugins/spec-distill/tests/test_roadmap_render.py, plugins/spec-distill/tests/test_roadmap_write.sh, plugins/spec-distill/tests/test_roadmap_write_check.py, plugins/spec-distill/tests/test_saturation_reference.sh, plugins/spec-distill/tests/test_seed_at_path_handoff.sh, plugins/spec-distill/tests/test_seed_body_placeholder.py, plugins/spec-distill/tests/test_seed_cut_table.sh, plugins/spec-distill/tests/test_seed_grammar_crosscheck.py, plugins/spec-distill/tests/test_seed_input_provenance.sh, plugins/spec-distill/tests/test_seed_provenance.sh, plugins/spec-distill/tests/test_seed_review_log.sh, plugins/spec-distill/tests/test_seed_trust_boundary.sh, plugins/spec-distill/tests/test_skepticism_module.sh, plugins/spec-distill/tests/test_spec_review_bundle.sh, plugins/spec-distill/tests/test_spec_review_commit_fence.sh, plugins/spec-distill/tests/test_stage_prose_trim.sh, plugins/spec-distill/tests/test_stage_read_budget.sh, plugins/spec-distill/tests/test_stage_split.sh, plugins/spec-distill/tests/test_stale_terms.sh, plugins/spec-distill/tests/test_state_path.sh, plugins/spec-distill/tests/test_state_storage_e2e.sh, plugins/spec-distill/tests/test_steelman_builder_scope.sh, plugins/spec-distill/tests/test_web_kill_switch.sh, shared/settings/brief_body.py, shared/settings/legacy_names.py, shared/settings/section6.py, shared/tests/test_docreview_profiles.sh
- 크기: 발견 273건(중복 포함) — 피해 높음 9 · 중간 66
- 병렬: E2 · E3 · E4 · E5 · E7 · E8
- 순서 이유: skill 크기 줄이기 E3 · E4 가 이 뒤에 나눈다. E2 의 둘째 PR 뒤에 시작한다
- 근거: 08 · 09 · 10 · 13 · 14 · 19 · 20 · 55 조사

### E7 — 지휘 문서와 스크립트
- 의도: 지휘자가 없는 명령을 권하거나 확인하지 못한 것을 사실로 말하지 않고, 남의 기록을 지우지 않는다
- 범위:
  - 한다: 새 형식에서만 생기는 수리 9건을 재현해 먼저 고치기 · R5 로 미뤄진 작은 수리 · 거절 글의 없는 명령 · 지우지 못한 사본 · git 오류를 다르게 읽는 것 · 잘리는 판정 줄 · 현황판의 절대경로 · 지휘 문서끼리 어긋난 곳 · 원칙 번호 걷기 · 이슈 #265 · #457 · #492 · #468 · 상태 도구의 판 번호 줄로 판을 정하라는 `conducting-step-5.md` 의 문장 고치기(E1 설계가 넘김 — PR #507 머지 뒤) · 다시 본 「하지 않음」 가운데 E7 몫과 `## 미룸` 안에 붙는 참고 표의 읽는 쪽(`records-result.md` 의 「다시 본 「하지 않음」」 · 「새로 본 것」)
  - 안 한다: 새 기능 · 옛 형식 로드맵 옮기기와 재측정(지휘 맥락 경제 R5) · team-files.md 와 conductor-dispatch.md 나누기 · Lookout 화면
- 의존: E1
- 브랜치: feature/stale-conducting, feature/stale-conducting-cleanup, feature/stale-conducting-team-fixes
- 묶음: E7.md
- 경로 예약: plugins/spec-distill/agents/integration-reviewer.md, plugins/spec-distill/references/conducting-manual.md, plugins/spec-distill/references/conducting-step-1.md, plugins/spec-distill/references/conducting-step-2.md, plugins/spec-distill/references/conducting-step-3.md, plugins/spec-distill/references/conducting-step-4.md, plugins/spec-distill/references/conducting-step-5.md, plugins/spec-distill/references/conducting-step-6.md, plugins/spec-distill/references/conducting-team.md, plugins/spec-distill/references/conducting.md, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/references/conductor-remote.md, plugins/spec-distill/references/conductor-state-branch.md, plugins/spec-distill/references/epic-handoff.md, plugins/spec-distill/references/redecompose.md, plugins/spec-distill/references/roadmap-ontology.md, plugins/spec-distill/references/team-files.md, plugins/spec-distill/references/user-words.md, plugins/spec-distill/scripts/branch_tip.py, plugins/spec-distill/scripts/check_bundle_coverage.py, plugins/spec-distill/scripts/conductor_branch.py, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/scripts/conductor_state.py, plugins/spec-distill/scripts/conductor_status.py, plugins/spec-distill/scripts/control_plane.py, plugins/spec-distill/scripts/gh_repo.py, plugins/spec-distill/scripts/job_results.py, plugins/spec-distill/scripts/leader_seat.py, plugins/spec-distill/scripts/lookout_collect.py, plugins/spec-distill/scripts/lookout_doc.py, plugins/spec-distill/scripts/lookout_epics.py, plugins/spec-distill/scripts/merge_check.py, plugins/spec-distill/scripts/merge_prep.py, plugins/spec-distill/scripts/merged_pr_range.py, plugins/spec-distill/scripts/owner_record.py, plugins/spec-distill/scripts/qg_review_state.py, plugins/spec-distill/scripts/review_intents.py, plugins/spec-distill/scripts/roadmap_status.py, plugins/spec-distill/scripts/rules_copy.py, plugins/spec-distill/scripts/start_bundle.py, plugins/spec-distill/scripts/team_check.py, plugins/spec-distill/scripts/team_rules.py, plugins/spec-distill/scripts/team_status.py, plugins/spec-distill/scripts/team_write.py, plugins/spec-distill/scripts/user_words.py, plugins/spec-distill/scripts/walk_table.py, plugins/spec-distill/scripts/workflow_superpowers.py, plugins/spec-distill/skills/epic-conductor/, plugins/spec-distill/tests/evals/, plugins/spec-distill/tests/fixtures/sweep_anchor_fixtures.py, plugins/spec-distill/tests/fixtures/team_repo.sh, plugins/spec-distill/tests/test_bundle_coverage.sh, plugins/spec-distill/tests/test_conducting_loop.sh, plugins/spec-distill/tests/test_conducting_reference.sh, plugins/spec-distill/tests/test_conductor_branch.py, plugins/spec-distill/tests/test_conductor_cross.py, plugins/spec-distill/tests/test_conductor_dispatch_reference.sh, plugins/spec-distill/tests/test_conductor_ledger.py, plugins/spec-distill/tests/test_conductor_state.py, plugins/spec-distill/tests/test_conductor_state_branch_docs.py, plugins/spec-distill/tests/test_conductor_status.py, plugins/spec-distill/tests/test_conductor_sync.py, plugins/spec-distill/tests/test_control_plane.sh, plugins/spec-distill/tests/test_coverage_scope.py, plugins/spec-distill/tests/test_end_gates.sh, plugins/spec-distill/tests/test_epic_conductor_skill.sh, plugins/spec-distill/tests/test_handover_repairs.sh, plugins/spec-distill/tests/test_human_gate_e2e.sh, plugins/spec-distill/tests/test_human_judge.py, plugins/spec-distill/tests/test_job_results.sh, plugins/spec-distill/tests/test_leader_seat.py, plugins/spec-distill/tests/test_merge_check.sh, plugins/spec-distill/tests/test_model_routing_docs.py, plugins/spec-distill/tests/test_no_wall_clock.sh, plugins/spec-distill/tests/test_parallel_recommend_docs.sh, plugins/spec-distill/tests/test_probe_sweep_residue.sh, plugins/spec-distill/tests/test_qg_review_reference.sh, plugins/spec-distill/tests/test_qg_review_state.py, plugins/spec-distill/tests/test_repo_defaults.py, plugins/spec-distill/tests/test_repo_literals.sh, plugins/spec-distill/tests/test_review_handoff_order.sh, plugins/spec-distill/tests/test_roadmap_migrate.py, plugins/spec-distill/tests/test_roadmap_model.py, plugins/spec-distill/tests/test_roadmap_status.sh, plugins/spec-distill/tests/test_session_fixture.py, plugins/spec-distill/tests/test_start_bundle.sh, plugins/spec-distill/tests/test_team_coverage.sh, plugins/spec-distill/tests/test_team_docs.py, plugins/spec-distill/tests/test_team_files.py, plugins/spec-distill/tests/test_team_rules.py, plugins/spec-distill/tests/test_team_status.sh, plugins/spec-distill/tests/test_team_status_stub.sh, plugins/spec-distill/tests/test_team_sync.sh, plugins/spec-distill/tests/test_team_tasks.sh, plugins/spec-distill/tests/test_team_write.sh, plugins/spec-distill/tests/test_user_words.py, plugins/spec-distill/tests/test_walk_docs.py, plugins/spec-distill/tests/test_workflow_superpowers.py, shared/settings/repo_defaults.py, shared/settings/roadmap_model.py, shared/settings/team_layout.py
- 크기: 발견 214건(중복 포함) — 피해 높음 8 · 중간 60
- 병렬: E2 · E3 · E4 · E5 · E6 · E8
- 순서 이유: 열린 PR #495 의 파일은 머지 뒤에(#507 · #509 는 2026-12-24 에 머지됐다), 새 형식 9건은 지휘 맥락 경제 E5 의 머지 전에 고친다
- 근거: 11 · 12 · 21 · 22 · 54 조사

### E8 — 로드맵 · 이슈 · 메모리 · 남은 브랜치
- 의도: 도는 로드맵과 이슈, Claude 메모리가 이미 끝났거나 틀린 일을 가리키지 않는다
- 범위:
  - 한다: 이슈 26개와 메모리 165개의 처분 목록을 보여 한 번에 승인받고 승인한 것만 바꾸기(메모리는 먼저 백업) · 「하지 않음」 으로 닫힌 것 가운데 틀린 정보를 주는 항목 묻기 · 남은 이름 있는 로컬 브랜치 묻기 · 꼴이 깨졌거나 어긋난 로드맵 고치기 · 지휘 맥락 경제 E5 가 새 형식 9건(E7)을 기다린다고 적기 · 가를 수 없는 미룬 일은 「확인 못 함」 으로 옮기기
  - 안 한다: 메모리 내용을 레포에 커밋하기 · 워크트리와 임시 폴더 정리(conductor-resource-use 설계) · 끝난 설계문서 다시 쓰기
- 의존: 없음
- 브랜치: feature/stale-records
- 묶음: E8.md
- 경로 예약: docs/qg-intent-answers/, docs/superpowers/specs/2026-12-08-qg-generated-files-design.md, docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md, docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/roadmap.md, docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md, docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md, docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md, docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md, docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md, docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md
- 크기: 발견 146건(중복 포함) — 피해 높음 5 · 중간 49
- 병렬: 모두
- 순서 이유: 플러그인을 고치지 않아 E1 을 기다리지 않는다
- 근거: 27 · 28 · 31 – 37 · 41 – 46 조사
- 흐름: 조사 — 목록을 보여 한 번에 승인받고, 승인한 것만 바꾼 뒤 결과를 적는다
- 산출물: docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/records-result.md

### E9 — 마무리
- 의도: 영역을 걸친 문장이 한꺼번에 맞고, 이번에 찾은 것이 하나도 처리되지 않은 채 남지 않는다
- 범위:
  - 한다: 끄기 변수 표를 읽지 못했을 때의 질문을 진입 skill 아홉과 그 테스트에서 한 PR 로 고치기 · 두 플러그인의 테스트가 함께 보는 README 의 원칙 번호 걷기 · 찾은 것마다 고침 · 지움 · 이유 적고 닫음이 적혔는지 세기 · 이 로드맵이 받은 이슈 닫기 · 다시 본 「하지 않음」 가운데 E9 몫(`records-result.md`) · 이 레포를 workspace 뿌리로 옮기는 손일(돌고 있는 세션이 없을 때 사용자와 함께) · E8 이 열린 PR 때문에 기다리게 둔 화면 글 로드맵의 글 다섯 건 고치기(`records-result.md` 의 「기다림」 행) · 화면 글 로드맵이 지우기로 한 `tools/plain-language/` 가 정말 지워졌는지 보기
  - 안 한다: 새로 찾기 · 새 검사 만들기
- 의존: E2, E3, E4, E5, E6, E7, E8
- 브랜치: feature/stale-closing, feature/stale-closing-docs
- 묶음: E9.md
- 경로 예약: docs/plugin-authoring.md, docs/removed-tests.md, docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md, docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md, docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md, docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md, docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/closing-result.md, docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/conducting-result.md, docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/front-stage-result.md, docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/quality-gates-result.md, docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/records-result.md, docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/shared-engine-result.md, docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md, docs/superpowers/specs/2026-12-24-quality-gates-cleanup-design.md, docs/superpowers/specs/2026-12-24-shared-engine-cleanup-design.md, plugins/quality-gates/README.md, plugins/quality-gates/scripts/secret-scan.py, plugins/quality-gates/scripts/setup-qg.sh, plugins/quality-gates/skills/artifact-critique/SKILL.md, plugins/quality-gates/skills/quality-pipeline/SKILL.md, plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md, plugins/quality-gates/tests/lib/codex_observation.sh, plugins/quality-gates/tests/test_codex_dispatch_invariant.sh, plugins/quality-gates/tests/test_codex_result_banner.sh, plugins/quality-gates/tests/test_detector_failure_e2e.sh, plugins/quality-gates/tests/test_git_derived_scope.sh, plugins/quality-gates/tests/test_no_write_matcher_hooks.sh, plugins/quality-gates/tests/test_recritic_code_profile.sh, plugins/quality-gates/tests/test_resolve_baseline.sh, plugins/quality-gates/tests/test_security_reviewer_persona.sh, plugins/quality-gates/tests/test_skill_drop_notice_consumed.sh, plugins/quality-gates/tests/test_synthesize_artifact_findings.sh, plugins/quality-gates/tests/test_synthesize_disposition.sh, plugins/quality-gates/tests/test_synthesize_findings_adjudication.py, plugins/quality-gates/tests/test_synthesize_recritic.sh, plugins/spec-distill/README.md, plugins/spec-distill/agents/doc-critic.md, plugins/spec-distill/references/conducting-step-6.md, plugins/spec-distill/scripts/check_brief.py, plugins/spec-distill/scripts/hook_common.py, plugins/spec-distill/scripts/seed_review_log.py, plugins/spec-distill/skills/context-build/SKILL.md, plugins/spec-distill/skills/context-build/references/finishing.md, plugins/spec-distill/skills/epic-conductor/SKILL.md, plugins/spec-distill/skills/epic-conductor/references/merge-prep.md, plugins/spec-distill/skills/intent-sync/SKILL.md, plugins/spec-distill/skills/lookout-open/SKILL.md, plugins/spec-distill/skills/roadmap-draft/SKILL.md, plugins/spec-distill/skills/roadmap-status/SKILL.md, plugins/spec-distill/skills/spec-review/SKILL.md, plugins/spec-distill/tests/test_brief_agents.sh, plugins/spec-distill/tests/test_brief_bundle.sh, plugins/spec-distill/tests/test_ledger_wiring.sh, plugins/spec-distill/tests/test_qg_review_reference.sh, plugins/spec-distill/tests/test_stale_terms.sh, plugins/spec-distill/tests/test_team_docs.py, shared/adjudication/adjudication.py, shared/docreview/agents/doc-critic.md, shared/docreview/scripts/docreview_anchor.py, shared/docreview/scripts/docreview_state.py, shared/entry/check_invocation_surface.py, shared/suite-lock/README.md, shared/test-selection/README.md, shared/tests/fixtures/adjudication/run_slots.py, shared/tests/fixtures/docreview/cases.sh, shared/tests/fixtures/docreview/cases_advice.sh, shared/tests/test_adjudication_behavior.sh, shared/tests/test_dispatch_disposition.sh, shared/tests/test_docreview_agent_fields.sh, shared/tests/test_docreview_copy_set.sh, shared/tests/test_docreview_mutations.sh, shared/tests/test_docreview_route.sh, shared/tests/test_docreview_state.sh, shared/tests/test_skill_cost_class_place.sh, shared/tests/test_switch_tables.sh, shared/tests/test_workspace.py, shared/tests/variant_of.py, tools/adjudication/check_wiring.py
- 크기: 발견 2건(중복 포함) — 피해 높음 0 · 중간 1
- 병렬: 없음(순서 마지막)
- 순서 이유: 여러 영역의 파일을 함께 고친다. 코드 PR 은 E6 의 둘째 PR 뒤 · E7 의 셋째 PR 앞에, 문서와 마지막 확인의 PR 은 E7 뒤에 한다(재분해 이력 2026-12-28)
- 근거: OQ13 · 53 조사의 짝 표

## 지휘 절차

이 로드맵은 리더가 이끈다 — `/spec-distill:epic-conductor docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md`. 다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇는다. 리더 없이 진행하려면 리더를 부르지 않은 채 spec-distill 의 `references/conducting.md` 끝 절 「손으로 따르는 절차」 를 따른다.

- 사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 리더 세션이 한 번에 한 에픽씩 배경과 함께 묻는다.
- 실행 방식은 writing-plans 가 권하는 방식이고, 계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다.
- 머지는 사용자가 한다.

## 결정 기록

줄 형식은 `- <블록> · <결정|머지> · <YYYY-MM-DD> · 「원문」` 이다. 컨텍스트 쌓기 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용한다. 「머지」 줄은 PR 없이 로컬에서 머지한 에픽에만 적는다 — PR 로 머지한 에픽은 리더가 채운 PR 상태로 머지됨이 된다(squash · rebase 포함).

## 재분해 이력

### 2026-12-24 · 처음 로드맵
- 원문:
  - 「승인」

### 2026-12-24 · E1 의 범위와 경로 예약을 승인된 설계와 계획에 맞추고, E8 에서 받은 답을 더한다 — E9 가 정비 끝에 레포를 workspace 뿌리로 옮기는 손일과, E8 이 열린 PR 때문에 기다리게 둔 다섯 건을 맡고, 그 파일을 예약에 더한다. E8 의 경로 예약에 qg 설계문서 하나를 더한다. 다시 연 「하지 않음」 항목의 처분과 새로 본 문제, 메모리에서 옮길 규칙은 `records-result.md` 에 있고, 받는 E2 · E3 · E5 · E6 · E7 · E9 의 범위에 그 절 이름을 적는다. 고칠 때 함께 볼 앞선 결정은 같은 문서 처분표의 「넘김」 행이고, 받는 에픽마다 묶음의 「받는 것」 에 적는다. 상태 도구의 판 번호 줄을 말하는 문장 하나는 E1 이 E7 에 넘긴다. 에픽 경계 · 의존 · 브랜치는 그대로
- 바뀜: 바뀐 에픽 E1 · E2 · E3 · E4 · E5 · E6 · E7 · E8 · E9 「정비가 끝난 뒤」
- 원문:
  - 「정비가 끝난 뒤」
  - 「아홉을 지운다」
  - 「둘 다 고친다」
  - 「다섯 다 고친다」

### 2026-12-25 · 에픽마다 둘째 PR 의 브랜치 이름을 더한다(E2 · E4 · E5 · E6 · E7). 이름이 없으면 첫 PR 만 머지돼도 에픽이 끝난 것으로 계산된다. 경로 예약을 승인된 설계와 설계 초안에 맞춘다(E3 · E4 · E6). 에픽 경계 · 의존 · 배정 번호는 그대로
- 바뀜: 바뀐 에픽 E2 · E3 · E4 · E5 · E6 · E7 「열고 머지까지」
- 원문:
  - 「열고 머지까지」

### 2026-12-26 · 쓰지 않기로 한 작은 PR 의 브랜치 이름을 E7 에서 뺀다 — 남겨 두면 E7 이 끝난 것으로 계산되지 않아 E9 가 시작하지 못한다. 경로 예약을 열린 PR 과 승인된 설계 · 계획에 맞춘다(E4 · E5 · E6 · E7). E9 의 마무리에 `tools/plain-language/` 확인을 더한다. 에픽 경계 · 의존 · 배정 번호는 그대로
- 바뀜: 바뀐 에픽 E4 · E5 · E6 · E7 · E9 「그래」
- 원문:
  - 「그래」

### 2026-12-28 · E9 의 코드 PR 을 E7 의 셋째 PR 앞으로 옮긴다 — 문서와 마지막 확인은 둘째 PR 로 나눠 E7 뒤에 한다. 둘째 PR 의 브랜치 이름을 더하고, 경로 예약을 설계에 맞춘다. 진입 skill 의 수를 아홉으로 바로잡는다. 에픽 경계 · 의존 · 배정 번호는 그대로
- 바뀜: 바뀐 에픽 E9 「그래」
- 원문:
  - 「그래」

## 위험 번호표

번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다. 박은 번호는 그 위험의 정체다 — 지운 위험의 번호는 다시 쓰지 않는다. 번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다.

- K1 — 위험 — 숨은 가정: 조사 주장이 에픽 크기를 정할 만큼 맞다고 본다. 표본 60건을 다시 맞춰 보니 맞음 50 · 일부만 맞음 9 · 틀림 1 이었고, 고치는 법은 14건을 바꿔야 했다. 고치기 직전에 다시 확인한다 ⟨S7⟩
- K2 — 위험 — 숨은 가정: 문서와 다르면 동작이 맞다고 본다. 워크트리 지우기 확인처럼 문서 쪽이 더 안전한 자리가 있다. 설계를 먼저 본다 ⟨S7⟩
- K3 — 위험 — 숨은 가정: 머지됨 · 변경 없음 · 잠금 없음이면 지워도 된다고 본다. 쓰는 중인 비교용 워크트리와 안에 다른 워크트리를 품은 것이 섞여 있고, git 은 무시된 파일을 막지 않는다. 지우기 직전에 모두 다시 본다 ⟨S5⟩
- K4 — 위험 — 숨은 가정: 열린 PR 의 파일만 피하면 된다고 본다. PR 없이 진행 중인 브랜치와도 겹친다. 새로 막히는 주장은 10건이다 — RC47 [RC47 → OQ2]
- K5 — 위험 — 숨은 가정: 새 형식에서만 생기는 수리 9건은 모두 고칠 값이 있다고 본다. 코드를 읽어 낸 판단이고 재현하지 않았다. 고치기 직전에 재현한다 ⟨S19⟩. ✎ 재현한 뒤 드문 경우로 드러난 것은 횟수만 보지 않고 피해와 기존 결정을 함께 보고 정한다 — RC91 [RC91 → OQ10]
- K6 — 위험 — 숨은 가정: 지휘 맥락 경제 E5 보다 9건을 먼저 끝낼 수 있다고 본다. E5 는 아직 브랜치도 PR 도 없지만, 그쪽 로드맵에 이 정비를 기다린다고 적지 않으면 먼저 머지될 수 있다 — RC100 [RC100 → OQ10]
- K7 — 위험 — 실패 양식: 적힌 고치는 법을 그대로 따른다. 피해 높음 · 중간 가운데 표본에 없던 212건을 글자로 대조하니, 92건은 그대로 고치면 승인된 설계나 테스트와 부딪히는 것으로 보인다. 테스트는 돌리지 않았고 같은 일이 여러 번 적힌 것도 셌다. 예를 들어 죽은 e2e 시나리오를 지우려면 앞선 결정을 다시 정해야 한다 — RC51 [RC51 → OQ8]
- K8 — 위험 — 실패 양식: 로드맵이 긴 발견 목록이 되어 고칠 차례에는 목록이 낡는다. 조사하는 하루 동안에도 PR 여섯이 머지됐다
- K9 — 위험 — 실패 양식: 정비 PR 끼리나 열린 PR 과 같은 판으로 올라 설치본이 수리를 받지 못한다. 같은 값이라 git 충돌도 나지 않는다 — RC33 [RC33 → OQ2]
- K10 — 위험 — 실패 양식: 원칙 번호를 한꺼번에 걷다가 보안 확인이 약해지거나 테스트가 무더기로 실패한다. 산 파일 123개 455줄 가운데 보안 보호 문장이 31줄이고, 번호가 있어야 통과하는 단언이 29자리다. 글과 테스트를 같은 커밋에서 고친다 — RC32 [RC32 → OQ2]
- K11 — 위험 — 실패 양식: 부르는 곳이 없다고 지운 것이 도는 로드맵이나 머지 전 브랜치에서 불린다. 외부 대시보드용 수집기 다섯은 열린 #495 가 부른다. 진행 중 브랜치까지 찾은 뒤 지운다 ⟨S7⟩
- K12 — 위험 — 실패 양식: 옛 seed 테스트를 지우면서 유일한 확인을 잃는다. 깨진 기록 파일을 알아보는 확인은 지울 쪽에만 있었다. 세 사례를 남는 테스트로 옮긴 뒤 지운다 — RC98 [RC98 → OQ8]
- K13 — 위험 — 실패 양식: 옛 seed 걷기와 화면 글 로드맵 E9 가 같은 글을 함께 고친다. 시작할 때 E9 의 PR 이 열려 있으면 기다린다 ⟨S6⟩ — RC96 [RC96 → OQ9]
- K14 — 위험 — 실패 양식: 테스트 정리가 승인에서 막히거나 승인이 훑어보기가 된다. 겹치는 테스트는 지우기로 했고 ⟨S11⟩, ✎ `docs/testing.md` 는 PR 마다 다섯 칸 표와 승인을 요구한다
- K15 — 위험 — 실패 양식: 메모리를 되돌릴 수 없게 잃거나 도는 다른 세션의 행동을 바꾼다. git 이력이 없고 모든 워크트리가 함께 쓴다. 목록을 보고 한 번에 승인받는다 ⟨S9⟩. ✎ 바꾸기 전에 백업하고 승인한 것만 바꾼다
- K16 — 위험 — 실패 양식: 메모리 조사 원문이 공개 레포에 올라간다. 원문 두 개는 싣지 않았고, 목록을 보일 때도 레포에 커밋하지 않는다
- K17 — 위험 — 실패 양식: 새 검사 없이 몇 주에 걸쳐 고치는 동안 다시 낡아 끝났다고 말할 수 없다. 끝의 기준은 이번에 찾은 것을 모두 처리한 때다 ⟨S30⟩
- K18 — 위험 — 실패 양식: 원문이 없어 가를 수 없는 미룬 일 8건과 끝까지 보지 못한 7건이 조용히 사라진다. 로드맵에 「확인 못 함」 으로 옮긴다
- K19 — 위험 — 실패 양식: skill 크기 줄이기 로드맵이 겹치는 skill 을 먼저 나눠, 고친 글이 새 파일에 실리지 않거나 조사에서 적은 줄 자리가 어긋난다. 그 로드맵의 에픽 줄은 경로 예약이 비어 있어 겹침이 보이지 않는다. 겹치는 skill 의 정비를 먼저 끝낸다 ⟨S25⟩. ✎ 그쪽 로드맵에 이 정비를 기다린다고 적는 것은 모델의 제안이다
- K20 — 위험 — 실패 양식: project-init 을 지운 뒤에도 다른 플러그인의 글 · 테스트 · 공용 코드가 그 이름을 부른다. 통째로 제거하기로 했으므로 ⟨S24⟩ 플러그인 폴더 밖에서 이름을 적은 파일까지 함께 고친다. ✎ 이미 만든 `docs/git-workflow/` 문서는 spec-distill 이 브랜치 이름 규칙으로 읽으므로 남기자는 것은 모델의 제안이다
- K21 — 위험 — 실패 양식: 이미 설치한 사람의 설정에 없어진 이름이 남아 찾을 수 없다는 오류가 난다. 마켓플레이스의 `renames` 에 null 로 제거 기록을 남긴다 ⟨S28⟩. ✎ 받아 둔 설치 파일까지 강제로 지울지는 제거 에픽의 설계에서 묻는다
- K22 — 위험 — 실패 양식: 화면 글 걷기 로드맵의 E11 과 skill 크기 줄이기 로드맵의 E2 가 지워질 project-init 을 고치거나 없는 폴더를 찾는다. 두 에픽에서 project-init 에만 해당하는 일을 걷고 다른 플러그인의 일은 남긴다 ⟨S29⟩. 워크트리 · 임시 폴더 정리 설계의 project-init 안내 셋 · 판 올림 · 테스트와 압축 알림 훅 설계의 project-init 설명서 수정도 걷는다 ⟨S31⟩
- K23 — 위험 — 실패 양식: 같은 README 를 고치는 에픽들이 겹치지 않는 것으로 나와 동시에 시작한다. 로드맵의 겹침 계산은 `README.md` · `CHANGELOG.md` · 판 번호 파일을 세지 않는다. 표를 짤 때 README 를 손으로 견준다 ⟨S32⟩
