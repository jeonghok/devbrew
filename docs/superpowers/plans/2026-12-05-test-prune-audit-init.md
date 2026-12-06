# 있는 테스트 정리 PR 6c — plugin-audit · project-init 테스트 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 사용자가 승인한 PR 6c 판정 표(55행)대로 `plugins/plugin-audit/tests/` · `plugins/project-init/tests/` 에서 겹친 확인을 지우고(둘째 줄) · 옮기고 · 사람만 읽는 글을 무는 확인을 지우고(첫째 줄) · 문장 전체를 무는 확인을 뜻 낱말로 줄이고(넷째 줄) · 「임시 폴더는 git 밖」 가정 둘과 추적 파일을 덮는 테스트를 고친다(셋째 줄 · 대상 4 · 5). 사라지는 확인은 `docs/removed-tests.md` 에 열네 줄로 남긴다.

**Architecture:** 표의 줄 번호는 origin/main `24e1b9b4` 기준이다 — 과제 1 이 지금의 origin/main 을 합친 뒤 모든 자리를 **글 조각으로** 다시 찾는다. 줄이기는 그 확인이 보는 범위 · 수를 그대로 두고 리터럴만 짧게 바꾸며, 줄인 확인마다 「문장 통째로 지운 변이」 와 「문장의 절반만 지운 변이」 를 사본에 걸어 붉어지는지 본다(물기 대조). 보안이거나 「애매 → 보안처럼」 인 행은 변이 넷(삭제 · 추가 · 반전 · 형태 바꾸기)과 양성 대조를 사본에서 건다. 표가 「둠(다섯째)」 으로 정한 행과 표에 없는 테스트는 고치지 않는다.

**Tech Stack:** python3 3.9 · unittest · bash(`shared/tests/assert.sh` — `/usr/bin/env bash` 가 3.2 일 수 있다) · node `--test` · git.

**Spec:** `docs/superpowers/specs/2026-11-26-test-prune-design.md` — §2 · §4 대상 1 · 2 · 4 · 5 · §5 · §6 · §7 · `## 테스트할 자리`. 범위는 승인된 판정 표가 정한다: `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/relay/E4/table-pr6c-final.md` — 머리의 「사용자 답」 · 「갈림의 끝」 · 「지운 것 기록에 줄이 드는 행」 이 정해진 쪽이고, 그 아래 5 · 6절 표가 행이다. 승인 줄은 설계문서 `## 지휘 기록` 의 「표 승인 · 2026-12-05 · PR 6c」(fd5d13e1a). 본으로 삼은 앞 계획은 `docs/superpowers/plans/2026-11-28-test-prune-qg.md`(main)와 `origin/feature/test-prune-spec-distill-c` 의 `docs/superpowers/plans/2026-12-02-test-prune-spec-distill-c.md`.

**사용자 답이 정한 것(바꾸지 않는다).** 갈림 ① `test_detect_codex.py` test_7 둔다(도우미 `system_farm_without_timeout` 도 그대로) · B8 axis3 은 세 grep 과 **축 원소 수 단언도 함께** 옮긴다(removed-tests 줄 없음) · B9 test_14 둔다 · B10 skill_orchestration meta 단언은 키 이름에 뜻 구절을 붙인 짧은 꼴로 줄인다 · 대신할 것 없이 사라지는 둘(초기화 보고 끝 문단의 문장 대조 · 브랜치 전략 표의 설명 글자)은 받아들였다.

## 행 번호

표의 행을 표에 나온 차례로 `6c-<번호>` 로 부른다(5절 1–38 · 6절 39–55). 「둠」 은 고치지 않는다.

| # | 테스트 | 판정 | 과제 |
|---|---|---|---|
| 1 | `test_axis3_reachability_question.sh` 전부 → `audit-workflow.test.mjs` 축 3 창 테스트 | 둘째(옮김) · 파일 지움 | 3 |
| 2 | `test_detect_codex.py` test_1 · 2 · 4a · 4b · 5 · 6 · 9 · 10 · 13 | 둘째(지움) · 머리말 :1 고침 | 4 |
| 3 · 4 · 5 | `test_detect_codex.py` test_14 · test_7 · test_3 · 8 · 11 · 12 | 둠 | — |
| 6 | `test_detect_codex.py` test_15 · test_16 · `_with_conf_bytes` | 둘째(지움) · 대상 5 · 보안 | 4 |
| 7 | `test_run_own_tests.py` test_clean_run_reports_ran | 둘째(파일 안 옮김) | 5 |
| 8 | `test_run_own_tests.py` `ns` 단언 셋 | 둘째(덜기) · 보안 | 5 |
| 9 | `test_run_own_tests.py` test_default_helper_is_the_sibling_script_not_cwd | 셋째 · 대상 4 · 5 · 애매 → 보안처럼 | 5 |
| 10 · 11 | `test_run_own_tests.py` 옛 이름 why · 나머지 | 둠 | — |
| 12 · 13 · 14 | `test_check_shape_completeness.py` 셋 | 둠 | — |
| 15 | `test_plain_audit_text.py` test_codex_skip_line… | :42 둘째(지움) · :41 넷째 | 6 |
| 16 | `test_plain_audit_text.py` test_pointer_quote… | 둠 | — |
| 17 · 18 · 19 · 20 | `test_plain_audit_text.py` final_report · IntegrityTextTest · AssembleTextTest · preamble | 넷째 | 6 |
| 21 | `test_plain_audit_text.py` codex_plain 끝에서 끝 | 둠 | — |
| 22 | `test_plain_audit_text.py` ReadmeTextTest | 첫째(지움) | 6 |
| 23 | `test_skill_orchestration.py` INVARIANTS `cost_class: high` + test_cost_class_high_in_frontmatter | 둘째(지움) | 7 |
| 24 | `test_skill_orchestration.py` INVARIANTS `codex-gate:begin runner=…` | 둘째(덜기) · 보안 | 7 |
| 25 · 26 | `test_skill_orchestration.py` INVARIANTS 나머지 · journal/scope | 둠 | — |
| 27 | `test_skill_orchestration.py` test_no_docs_audits_path README 쪽 | 첫째(지움) | 7 |
| 28 | `test_skill_orchestration.py` test_validate_artifacts… 의 `--report` 단언 | 둘째(덜기) | 7 |
| 29 · 30 · 31 | `test_skill_orchestration.py` scope_and_disclosure · workflow_reason · meta_gets_axes(B10) | 넷째 | 7 |
| 32 · 33 · 34 · 35 | workflow_call_passes_axes · `test_skill_codex_gate.py` · `test_ac6_regression.py` · `test_agents_generic.py` | 둠 | — |
| 36 | `test_severity_mapping.py` test_c_order_preserved | 둘째(지움) | 8 |
| 37 | `test_severity_mapping.py` test_a · b · d | 둠 | — |
| 38 | `test_audit_sandbox_mutation_guard.sh` `cleanup_sandbox` 임시 폴더 접두 | 셋째 · 대상 4 · 애매 → 보안처럼 | 9 |
| 39 | `test_command_contract.py` TestCompletionReportPromisesOnlyWhatShips | 둠 | — |
| 40 | `test_command_contract.py` TestS2aH1Retitle 보존 규칙 줄 | 넷째 | 10 |
| 41 | `test_command_contract.py` TestMigrationRefusalChoices 긴 문장 핀 | 넷째 | 11 |
| 42 | `test_command_contract.py` TestMigrationRefusalChoices README 단언 | 첫째(지움) | 10 |
| 43 | 선택지 라벨 · TestGitWorkflowReplaceRefusal | 둠 | — |
| 44 | test_merge_strategy_label_carries_tail | 넷째 | 10 |
| 45 | test_branching_table_carries_gain_and_cost | 둘째(지움) | 10 |
| 46 | release · nonstandard · CharterGate · QuestionDefaults · Phase0 · S2a :68–86 | 둠 | — |
| 47 | `test_plain_init_text.py` test_first_line_says_what_was_done | 넷째 | 12 |
| 48 | `test_plain_init_text.py` test_last_line_is_one_next_action 문장 등호 | 넷째(문장 등호 지움) | 12 |
| 49 | `test_plain_init_text.py` no_promise · next_action · old_lines | 둠 | — |
| 50 | `test_plain_init_text.py` ReadmeTest.test_lead_says_what_it_does | 첫째(지움) | 12 |
| 51 | `test_plain_init_text.py` principles heading | 둠 | — |
| 52 | `test_branch_prefix_templates.py` test_worktree_path_same_rule 문장 핀 | 넷째 | 12 |
| 53 · 54 · 55 | branch_prefix 나머지 · `test_branch_strategy_rebase_clause.sh` · `test_no_write_matcher_hooks.sh` | 둠 | — |

## AC 가르기

| AC | 과제 |
|---|---|
| AC1 · AC2 | 과제 14 Step 9(PR 본문 재료 — 승인 표 그대로 · 승인 줄 · 읽은 담당자 A · 다시 읽은 담당자 B · 갈린 행) |
| AC6 | 과제 1 Step 5(고칠 자리가 표의 행뿐) · 과제 14 Step 4(바뀐 파일 대조) |
| AC7 | 과제 4 Step 6 · 과제 5 Step 5 · 과제 7 Step 5 · 과제 9 Step 4(변이 넷 + 양성 대조) · 과제마다 `keep.py`(남기는 보안 범위가 바이트 그대로) |
| AC8 | 「지운 것 기록 줄」 R1–R14 — 과제 4 · 5 · 6 · 7 · 8 · 10 · 12 의 기록 걸음 · 과제 14 Step 10(PR 번호) |
| AC9 | 과제 1 Step 4(axis3 이름을 부르는 자리) · 과제 3 Step 1 · 과제 14 Step 3 |
| AC10 | 과제 14 Step 3(§5 점검 · 테스트 다섯) |
| AC11 | 과제 13 |
| AC12 · AC14 | 과제 14 Step 4(판 올림 없음 · `test_stage_prose_trim.sh` 안 바뀜) |
| AC13 | 미룸 — 지휘자 대조(전체 스위트는 이 계획에 없다) |
| AC15 | 「없음」 — 승인 표 「줄인 글자 확인 가운데 평가 쓰는 조건 넷에 드는 것: 이 PR 의 행에는 없다」. 과제 14 Step 9 에 그대로 |
| AC16 | 과제 4 Step 4(추적 conf 를 더는 덮지 않음) · 과제 5 Step 6(레포 안 TMPDIR 에서 작업 트리에 쓰지 않음) |
| AC3 · AC4 · AC5 · AC17 | 이 PR 몫이 아니다 — 리뷰가 「미룸 — 다른 PR(PR 1 · 2 · 3 · 로드맵 끝)」 으로 적는다 |

대조 스크립트에 주는 목록: `AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`.

## 설계에 없던 결정 (K 후보)

계획이 정했고 설계 · 표 · 사용자 답에 없던 것이다. ✎ 는 보이는 결과(파일 · 기록 · 시험 수 · 남는 확인)를 바꾸는 것이다.

| # | 자리 | 정한 것 | 이유 | 다른 길 |
|---|---|---|---|---|
| K1 | 행 이름 | 표 차례대로 `6c-1`–`6c-55` | 표에 행 번호 칸이 없다 | 테스트 이름으로만 |
| K2 ✎ | 6c-9 의 변이 | 표 칸은 「`SB` 를 cwd 로 풀게 한 변이 하나」 지만 변이 넷 + 양성 대조로 한다(과제 5 Step 5) | 지휘자 과제 글 3 「애매 → 보안처럼 인 행은 설계 §6 · `docs/testing.md` 대로 변이 넷 + 양성 대조」 · 표 칸보다 확인이 넓다 | 표 칸대로 하나 |
| K3 ✎ | 6c-8 의 `_real_helper_run` | `ns` 단언을 지우며 돌려주는 값을 `(obj, marker 있음)` 둘로 줄이고 부르는 셋을 맞춘다 | 쓰이지 않는 셋째 값(옛 자리 `.claude/plugin-audit`)을 남기면 그 이름이 거짓 인용이 된다 | 셋째 값만 남김 |
| K4 ✎ | 6c-2 머리말 :1 | 「plugin-audit detect_codex.sh — 이 사본 몫의 케이스(자기 끄기 변수 · 이웃 변수 무효 · conf 변수 이름 · timeout 없음 · 바닥 값). 판정 갈래 공통 케이스는 qg `test_detect_codex.sh` 가 정본이다.」 꼴 | 지운 뒤 「14-케이스 · 형제와 같은 커버리지」 가 거짓이 된다(표 6c-2 고침 칸) | — |
| K5 ✎ | `test_run_audit_codex_reviewer.py` 의 형제 인용 주석 | 줄 번호 `test_detect_codex.py:21-22` 를 「형제 `test_detect_codex.py` 의 `run()` 은 이미 PATH 를 교체한다」 로 바꾼다(이 파일은 이 주석 한 줄만 고친다) | 표 6c-2 기대는 곳 · 과제 글 8 — 내용 인용으로 맞춘다 | — |
| K6 ✎ | 6c-15 :41 · 6c-47 | 단언 하나를 짧은 단언 둘로 나눈다(6c-15: `reason: ${skip_reason` · 「건너뛰었다」 / 6c-47: `{strategy 이름}` · 「초기화했다」) — 둘 다 같은 범위(gate 블록 · 첫 줄) | 표 고침 칸이 낱말 둘을 정했다. 한 단언에 둘을 이으면 그 사이 글자를 다시 문다 | 이음매 하나로 |
| K7 ✎ | 6c-38 고치는 꼴 | 테스트 머리에서 `MADE_LIST="$(mktemp)"` 를 만들고 `trap` 으로 지운다. `mk_sandbox` 가 `git init` 앞에서 `r` 을 `cd "$r" && pwd -P` 로 물리 경로로 바꾸어 그 목록에 한 줄 더한다. `cleanup_sandbox` 는 꼴 · 빈 값 거절(지금 첫 두 갈래)을 그대로 두고 셋째 갈래(접두 목록)를 「`repo` 의 물리 경로가 목록에 한 줄로 그대로 있다(`grep -qxF`)」 로 바꾼다 | `mk_sandbox` 는 `$( )` 안에서 돌아 부모 셸 변수를 못 바꾼다 — 파일 목록이 그 경계를 넘는 가장 작은 꼴이다. 표 「첫 안이 낫다」 | TMPDIR 접두로 견줌(표가 기각) |
| K8 | 물기 대조 계측기 | `bite.py` 가 과제마다 한 번 만든 git 클론(`$W/clone`)을 변이마다 `reset --hard` 로 되돌려 쓴다. 클론은 일하는 브랜치가 아니라 HEAD 뒤로 옮기기 금지에 걸리지 않는다 | `check-integrity.sh` 처럼 git 을 읽는 스크립트도 사본에서 돈다 · `git archive` 사본은 `.git` 이 없다 | `git archive` 사본 |
| K9 ✎ | 줄임의 절반 변이 | 줄인 단언마다 「문장 통째」 · 「조건 쪽 절반」 · 「규칙 쪽 절반」 셋을 지운 변이를 건다(절반이 없는 짧은 문장은 통째 하나). 절반 변이에서 안 물리면 낱말을 고쳐 다시 걸고, 어떤 낱말로도 안 물리면 옛 글자를 그대로 두고 `# Ruling:` 주석을 달아 `$W/rulings.md` 에 적는다 | 과제 글 6 — 앞 조각 4b-2 의 교훈 · 설계 §2 「잃는 확인을 그대로 두는 길이 있으면 그 길을 쓴다」 | 통째 변이만 |
| K10 | 옛 `test_run_own_tests.py` 와 TMPDIR | 과제 5 가 커밋되기 전에는 이 파일을 git 작업 트리 안의 TMPDIR(지휘자 폴더 포함 — 그 폴더는 메인 레포 작업 트리 안이다)로 돌리지 않는다. 기준값 · 고치기 전 시간은 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` 로 잰다. AC16 확인은 `$W/fakerepo` 안 TMPDIR 로 한다 | 옛 default_helper 케이스는 TMPDIR 이 레포 안이면 그 레포에 worktree 를 만들고 설정을 건다(E1 설계 :274 · 표 6c-9 B 실측) | 지휘자 TMPDIR 그대로 |
| K11 | `test_detect_codex.py` 고치기 전 시간 | 일하는 자리에서 잰 뒤 `git status --porcelain -- plugins/plugin-audit/scripts/codex-killswitch.conf` 가 비었는지 본다 | 옛 판은 추적 conf 를 덮었다 되돌린다(`finally`). 잴 때 한 번만 돈다 | 클론에서 잼 |
| K12 ✎ | 6c-6 받는 쪽 변이 | PR 5 의 결과를 인용하지 않고 이 PR 에서 qg Case 13–15 에 변이 넷 + 양성 대조를 다시 건다 | 몇 초짜리이고 지금 나무에서 본 근거가 낫다 | PR 5 결과 인용(표가 허락) |
| K13 ✎ | 지운 것 기록의 판정 낱말 | 첫째 줄 행은 「첫째 줄(지키는 것을 댈 수 없다)」, 둘째 줄 행은 「둘째 줄(같은 것을 다른 테스트가 지킨다)」, 6c-48 은 「넷째 줄(글자에 묶였으면 줄인다) — 문장 등호를 지움」 | 머리 꼴의 「판정: 어느 줄」 · 앞 PR 줄들의 표기 | — |
| K14 | `shared/tests/test_python_floor.sh` 의 줄 인용 | 6c-40 을 줄 수가 같게 고쳐(여러 줄 `assertIn(` 꼴 유지) `test_command_contract.py` 의 `h["command"].split()[-1]` 줄을 움직이지 않는다. 움직였으면 그 주석의 줄 번호만 맞춘다 | 과제 글 8 — 이 PR 이 `shared/tests/` 에서 고칠 수 있는 것은 그 주석 하나 | 늘 주석을 고침 |
| K15 | 잠금 · 대조 스크립트 판 | `spec-distill/12.1.1/scripts/suite_lock.py` · 같은 판의 `check_bundle_coverage.py`. 구현 잠금의 주인 이름은 `e4-impl-6c`(지휘자가 다른 명령을 주면 그것) | 과제 글이 준 판 | — |
| K16 | 6c-1 옮기는 자리 | 세 낱말과 원소 수 단언을 mjs 의 `axis 3 question asks for the per-feature switch…` 테스트 안에 더한다(새 test 를 만들지 않는다). 원소 수는 소스 전체에서 `/^[ \t]*n: \d+,/gm` 의 맞은 수가 6 | 표 6c-1 고침 칸 「:713 의 축 3 창 테스트로」 | 새 test |

## Global Constraints

- **표에 없는 테스트 · 「둠」 행은 고치지 않는다**(설계 §2 걸음 3). 고치는 파일은 아래 「파일 표」 뿐이다. 구현 중 새 후보를 찾으면 고치지 않고 보고에 적는다.
- **줄이는 꼴(넷째 줄).** 확인의 범위(창 · 절 · 줄)와 수(`count == 1` · `assertGreaterEqual(…, 2)`)는 그대로 두고 무는 리터럴만 짧게 바꾼다. 새 낱말은 (1) 옛 문장 안에 있고 (2) 그 단언이 보는 범위에서 옛 단언이 요구한 수를 지키고 (3) **문장의 조건 쪽과 규칙 쪽 가운데 뜻을 정하는 절반을 떨어뜨리지 않는다** — 두 절반이 떨어져 있으면 그 사이 이음매를 담은 가장 짧은 조각을 고른다. 「없어야 한다」 단언과 그 양성 짝은 짝째 남긴다. 줄이기는 기록 줄을 남기지 않는다(`docs/testing.md` — 확인을 옮긴 합치기와 줄이기는 남기지 않는다).
- **물기 대조(K9).** 줄인 단언마다 `$W/reduce-<과제>.tsv` 에 변이 줄(통째 · 조건 절반 · 규칙 절반)을 적고 `bite.py` 로 건다. 기대: 모두 「물림」. 「함께 짐」 은 사유 한 줄. 「안 물림」 이면 낱말을 고쳐 다시 건다. 어떤 낱말로도 「안 물림」 이면 그 단언은 옛 글자 그대로 두고 바로 위에 `# Ruling: <잃는 것 한 마디> — 표 「잃는 확인 없음」 이 서지 않아 옛 글자를 둔다` 를 달아 `$W/rulings.md`(파일 · 테스트 · 안 물린 절반 · 고른 낱말 후보)에 적는다. 변이 없는 사본은 실패 0(양성 대조).
- **보안처럼 다루는 행(6c-6 · 8 · 9 · 24 · 38).** 변이 넷 — 삭제 · 추가 · 반전 · 형태 바꾸기 — 를 커밋해 둔 뒤 사본에서만 걸고, 각 변이에서 받는 쪽 확인이 붉고 변이 없는 사본은 녹색임을 구현 보고 표(변이 · 바꾼 글 · 붉어진 라벨)에 싣는다.
- **남길 글자는 바이트 그대로.** 과제마다 「남길 글자」 를 `$W/keep-<과제>.txt` 에 글 조각으로 적고 `keep.py "$B0" HEAD <파일> <목록>` 이 rc 0 이어야 한다. 보안 칸이 「예」 인 둠 범위(6c-5 · 10 · 11 · 25 · 33 · 35)가 같은 파일 안에 있으면 반드시 넣는다.
- **지운 것 기록(설계 §7).** R1–R14 만 `docs/removed-tests.md` `## 항목` 끝에 한 줄씩 머리 꼴대로: `- <지운 날> · <테스트 파일 · 케이스> · 지키던 것: <한 문장> · 판정: <K13> · 지금 지키는 것: <경로 | 없음 — 받아들임> · PR #<번호>`. 날은 지운 커밋의 날, PR 번호는 PR 을 연 뒤 같은 PR 의 다음 커밋에서 채운다(과제 14 Step 10). 줄 번호 대신 앵커 · 케이스 이름을 쓴다.
- **같은 결과의 기준.** python 은 `-v` 의 케이스 id 와 결과, 셸은 `^  [✓✗] ` 줄과 `Total` 줄, node 는 `ok` / `not ok` 이름. 과제마다 고치기 전 · 뒤를 견줘 다른 것이 그 과제가 정한 뺌 · 더함 · 리터럴 라벨뿐임을 보고에 싣는다.
- 새 파일을 만들지 않는다(셸 테스트 포함). 실행 비트를 바꾸지 않는다 — 고친 셸 테스트는 `git ls-files -s` 로 100755.
- 판을 올리지 않는다 — 바뀌는 파일이 `plugins/plugin-audit/tests/` · `plugins/project-init/tests/` · `docs/` 와 (줄이 움직였을 때만) `shared/tests/test_python_floor.sh` 의 주석 한 줄뿐이어야 한다. `plugin.json` · `CHANGELOG.md` · `README.md` · `docs/testing.md` · `plugins/spec-distill/tests/test_stage_prose_trim.sh` · `shared/tests/fixtures/ask-sites.tsv` · 제품 파일(`plugins/*/scripts/` · `skills/` · `agents/` · `hooks/` · `shared/codex/`)을 바꾸지 않는다 — 변이는 사본에서만.
- **TMPDIR(K10).** 지휘자가 준 폴더를 쓰되 `W=$TMPDIR/e4-pr6c/` 에 기준값 · 보고 · 사본을 둔다. 그 폴더는 메인 레포 작업 트리 안이다 — 과제 5 커밋 전에는 `test_run_own_tests.py` 를 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` 로만 돌린다. 과제의 「돈다」 걸음은 고친 파일을 기본 TMPDIR(`getconf DARWIN_USER_TEMP_DIR` — `/var` 링크 꼴)과 지휘자 TMPDIR 두 꼴로 돈다(과제 5 전의 run_own_tests 는 앞 꼴만).
- **전체 스위트(`tools/suite/run-all.sh`)는 돌지 않는다.** 과제는 고친 파일과 그 파일을 읽는 레포 락만 돈다. AC13 은 「미룸 — 지휘자 대조」.
- **시간은 대상 파일만, 공유 잠금 아래에서만**: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/suite-lock --owner e4-impl-6c --wait 7200 -- bash "$W/time.sh" <목록 파일> <결과 tsv>`. 지휘자가 다른 잠금 명령을 주면 그것. 잠금을 못 잡으면 잠금 없이 돌리지 않고 주인 · 잡은 시각을 보고한다. 하위 agent 에게 보내는 글에도 이 잠금 줄과 경로를 그대로 싣는다.
- bash 3.2: 연관 배열 · `${v,,}` · `mapfile` 이 없다. `$v` 바로 뒤에 한글 · 「」 가 오면 `${v}`. `$( )` 안에 here-doc 을 두지 않는다. Bash 도구의 셸은 zsh — 파이프 종료 코드는 `bash -c` 안에서 잡는다. python 파일 읽기 · 쓰기에 `encoding="utf-8"`. 변이 · 테스트는 `PYTHONDONTWRITEBYTECODE=1` 로 돈다. git 경로 꼴은 `'plugins/*/tests/*'`. 복합 셸 명령은 `$W` 의 스크립트 파일로 돈다.
- git: 커밋은 pathspec 으로만(`git add -- <경로>` · `git commit -m … -- <경로>`). Conventional Commits(`test(plugin-audit): …` · `test(project-init): …` · `docs: …` · `docs(spec): …` — 설명은 한국어). 본문 끝에 `Spec: docs/superpowers/specs/2026-11-26-test-prune-design.md` 와 `Co-Authored-By: Claude <그 agent 의 모델 이름> <noreply@anthropic.com>`. 금지: `git stash` · `git checkout --` · 일하는 브랜치의 HEAD 뒤로 옮기기 · 공유 임시 폴더 glob 삭제 · 다른 worktree 의 git · 기계 상태(`machine.md`)의 확인한 끝 절과 상태 브랜치 쓰기.
- **모델.** 구현 · 고침 · 과제 리뷰 · 마지막 리뷰는 Opus. 재기만 하는 걸음(과제 2)과 주석만 덜기(과제 13)는 Sonnet 을 허락한다. 띄울 때마다 superpowers subagent-driven-development 「Model Selection」 으로 고른 모델을 이름으로 지정하고 이유를 한 줄 적는다. 과제 리뷰어에게 「계획이 정한 낱말 규칙 · 계획이 쓴 변이 · 계측기」 를 그렇다고 밝힌다.
- 설계 · 승인 표의 판정 · 수용 기준을 바꿔야 할 것 같으면 스스로 정하지 말고 멈춰 지휘자에게 보고한다(BLOCKED — 행 · 다시 읽은 것 · 근거).

## Review Focus

1. **몸 전체를 보는 줄인 단언이 다른 자리로 채워진다.** `test_skill_orchestration.py` 는 창 없이 SKILL 전체(`body`)를 보는 단언이 많다(`axes` 7회 · `얻음` · `내줌` 7회). 줄인 낱말이 다른 절에 있으면 옛 문장을 지워도 통과한다 — 물기 대조의 통째 변이가 잰다. 6c-31 은 표가 정한 뜻 구절 꼴(「`axes` 를 consent 아티팩트와 같은 값」 · 「`fanout` 을 글자 그대로」 · 「`assigned_axis` 가 없을 때만」 — 지금 SKILL 에서 각 1회)을 쓴다.
2. **문장 절반 낙하.** 6c-41 의 긴 핀은 조건(「…이면」 · 「…없으면」)과 규칙(「…옮긴다」 · 「…쓰지 않는다」)이 한 문장에 있다. 조건 쪽만 남기면 규칙을 뒤집어도 통과한다 — 절반 변이(K9)가 잰다.
3. **레포 안 TMPDIR.** 지휘자 TMPDIR 은 메인 레포 작업 트리 안이다. 6c-9 를 고친 뒤 그 꼴에서도 통과하고 둘레 레포에 `.claude/worktrees/` 가 생기지 않아야 한다(과제 5 Step 6). 6c-38 을 고친 뒤 그 꼴에서 임시 레포가 남지 않아야 한다(과제 9 Step 5).
4. **기본 브랜치 합침의 끝 줄.** `docs/removed-tests.md` 끝과 설계문서 `## 지휘 기록` 끝에 PR 6a · 6b · 4b-2 · #383 이 줄을 더한다. main 줄을 글자 · 차례 그대로 먼저, 이 브랜치 줄을 뒤에 — 과제 1 · 과제 14 Step 10 이 그 꼴을 본다.
5. **옮긴 원소 수 단언의 꼴.** mjs 로 옮긴 축 원소 수는 소스 전체에서 세어 6 과 견준다(셸의 `grep -cE '^[[:space:]]*n: [0-9]+,'` 와 같은 집합). 축을 더하면(`n: 7,`) 붉고 지우면 붉다 — 과제 3 Step 4 의 변이 둘이 잰다.

---

## 파일 표

| 파일 | 맡는 일 | 과제 |
|---|---|---|
| `plugins/plugin-audit/tests/test_axis3_reachability_question.sh` | 지움(6c-1) | 3 |
| `plugins/plugin-audit/tests/audit-workflow.test.mjs` | 받는 쪽(6c-1) | 3 |
| `plugins/plugin-audit/tests/test_detect_codex.py` | 6c-2 · 6 · 머리말 | 4 |
| `plugins/plugin-audit/tests/test_run_audit_codex_reviewer.py` | 형제 인용 주석 한 줄(K5) | 4 |
| `plugins/plugin-audit/tests/test_run_own_tests.py` | 6c-7 · 8 · 9 | 5 |
| `plugins/plugin-audit/tests/test_plain_audit_text.py` | 6c-15 · 17–20 · 22 | 6 |
| `plugins/plugin-audit/tests/test_skill_orchestration.py` | 6c-23 · 24 · 27–31 | 7 |
| `plugins/plugin-audit/tests/test_severity_mapping.py` | 6c-36 | 8 |
| `plugins/plugin-audit/tests/test_audit_sandbox_mutation_guard.sh` | 6c-38 | 9 |
| `plugins/project-init/tests/test_command_contract.py` | 6c-40 · 42 · 44 · 45 / 6c-41 | 10 / 11 |
| `plugins/project-init/tests/test_plain_init_text.py` | 6c-47 · 48 · 50 | 12 |
| `plugins/project-init/tests/test_branch_prefix_templates.py` | 6c-52 | 12 |
| `shared/tests/test_python_floor.sh` | 줄이 움직였을 때만 주석 한 줄(K14) | 10 · 11 |
| 위 테스트 파일 | 이력 주석 · 꼬리표 | 13 |
| `docs/removed-tests.md` | R1–R14 · PR 번호 | 4–8 · 10 · 12 · 14 |
| `docs/superpowers/specs/2026-11-26-test-prune-design.md` | 합침 충돌 · `## 미룸`(리뷰 후속이 있을 때만) | 1 · 14 |

받는 쪽 · 읽는 락으로 돌리기만 하는 것(`$W/receivers.txt`): `plugins/quality-gates/tests/test_detect_codex.sh` · `plugins/spec-distill/tests/test_detect_codex.sh` · `shared/tests/test_codex_copies_agree.sh` · `plugins/plugin-audit/tests/test_audit_sandbox_create.sh` · `plugins/plugin-audit/tests/test_skill_codex_gate.py` · `plugins/plugin-audit/tests/test_render_audit_report.py` · `plugins/plugin-audit/tests/test_run_audit_codex_reviewer.py` · `plugins/plugin-audit/tests/test_run_own_tests_accumulate.sh` · `shared/tests/test_skill_cost_class_place.sh` · `shared/tests/test_ask_recommendation.sh` · `shared/tests/test_python_floor.sh` · `shared/tests/test_assert_behavior.sh`(주석이 mutation_guard 를 부른다) · `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `shared/tests/test_charter_citations.sh` · `plugins/spec-distill/tests/test_epic_conductor_skill.sh` · `plugins/spec-distill/tests/test_begin_round_snapshot.sh` · `shared/tests/test_presence_corpus_behavior.sh` · `shared/tests/test_no_new_duplication.sh`. 과제 1 Step 4 가 고친 파일 이름마다 찾은 부르는 쪽을 더한다.

## 지운 것 기록 줄 (R1–R14)

재료는 승인 표 머리 「지운 것 기록에 줄이 드는 행」 이다. 「지키던 것」 은 표 행의 「지키던 것」 칸에서 지운 몫만 한 문장으로 쓴다.

| # | 과제 | 행 | 테스트 · 케이스 | 판정 | 지금 지키는 것 |
|---|---|---|---|---|---|
| R1 | 4 | 6c-2 | `plugins/plugin-audit/tests/test_detect_codex.py` · test_1 · 2 · 4a · 4b · 5 · 6 · 9 · 10 · 13 | 둘째 | `plugins/quality-gates/tests/test_detect_codex.sh` Case 1–8 · AC7 |
| R2 | 4 | 6c-6 | 같은 파일 · test_15 · test_16 · `_with_conf_bytes` | 둘째 | `plugins/quality-gates/tests/test_detect_codex.sh` Case 13–15 |
| R3 | 5 | 6c-8 | `plugins/plugin-audit/tests/test_run_own_tests.py` · 새 이름 · 옛 이름 kill switch 케이스의 샌드박스 네임스페이스 부재 단언(`ns`) | 둘째 | `plugins/plugin-audit/tests/test_audit_sandbox_create.sh` kill_case 의 worktree 수 단언 |
| R4 | 6 | 6c-15 | `plugins/plugin-audit/tests/test_plain_audit_text.py` · test_codex_skip_line… 의 「다른 모델의 확인이 없다 · 모델 다양성 없음(degraded)」 단언 | 넷째(줄임 — 사용자 답 2026-12-05 으로 6c-15 「지움」→「줄임」) | 「모델 다양성」 낱말은 `plugins/plugin-audit/tests/test_skill_codex_gate.py` test_degrade_advisory_is_loud · 「없음」 방향은 같은 케이스에 되살린 단언 「모델 다양성 없음」 · 「(degraded)」 · 「다른 모델의 확인이 없다」 글자는 없음 — 받아들임(승인 표 6c-15 가 적은 몫) |
| R5 | 6 | 6c-22 | 같은 파일 · ReadmeTextTest | 첫째 | 없음 — 받아들임(README 는 사람만 읽는 글) |
| R6 | 7 | 6c-23 | `plugins/plugin-audit/tests/test_skill_orchestration.py` · INVARIANTS `cost_class: high` · test_cost_class_high_in_frontmatter | 둘째 | `shared/tests/test_skill_cost_class_place.sh` |
| R7 | 7 | 6c-24 | 같은 파일 · INVARIANTS `codex-gate:begin runner=run_audit_codex_reviewer.sh` | 둘째 | `plugins/plugin-audit/tests/test_skill_codex_gate.py` test_marker_names_the_runner_it_gates |
| R8 | 7 | 6c-27 | 같은 파일 · test_no_docs_audits_path 의 README 몫 | 첫째 | 없음 — 받아들임(README 글) |
| R9 | 7 | 6c-28 | 같은 파일 · test_validate_artifacts_invocation_is_not_bare_directory 의 `--report` 단언 | 둘째 | 같은 파일 INVARIANTS 의 `--artifacts "$RUN_DIR/audit-data.json" --report "$RUN_DIR/audit.md"` |
| R10 | 8 | 6c-36 | `plugins/plugin-audit/tests/test_severity_mapping.py` · test_c_order_preserved | 둘째 | `plugins/plugin-audit/tests/test_render_audit_report.py` test_sort_severity_then_cost |
| R11 | 10 | 6c-42 | `plugins/project-init/tests/test_command_contract.py` · TestMigrationRefusalChoices 의 README 단언 | 첫째 | 없음 — 받아들임 |
| R12 | 10 | 6c-45 | 같은 파일 · TestRecommendationLabelShape.test_branching_table_carries_gain_and_cost | 둘째 | `shared/tests/test_ask_recommendation.sh` — `ask-sites.tsv` 의 「다음 3개 옵션을 사용자에게 제시:」 행(설명 수 3) · 표 머리 「설명」 · GitHub Flow 행 설명 글자 · 「Best for」 부재는 없음 — 받아들임 |
| R13 | 12 | 6c-48 | `plugins/project-init/tests/test_plain_init_text.py` · test_last_line_is_one_next_action 의 할 일 줄 문장 등호 | K13 넷째 | 같은 파일 test_next_action_names_each_rule_state(세 상태의 조건 · 둘째 · 셋째 상태의 결과 · 「`origin` 원격이 없으면」 안내) · 할 일 자체(「커밋해 원격 기본 브랜치에 머지하고 받아 와라(`git fetch`)」)는 없음 — 받아들임 · 「훅은 브랜치 이름 규칙을 `origin/HEAD` 판에서 읽는다」는 없음 — 받아들임 · 「새로 만든」 상태의 결과 구절(「머지 전까지는 기본 브랜치에 있는 판으로 검사한다」 · 「그 판이 없으면 … 읽지 못했다고만 알리고」)은 없음 — 받아들임 · `git remote set-head origin --auto` 안내는 없음 — 받아들임 |
| R14 | 12 | 6c-50 | 같은 파일 · ReadmeTest.test_lead_says_what_it_does | 첫째 | 없음 — 받아들임 |

옮김인 6c-1 · 6c-7 과 줄임 행은 줄이 없다.

---

### Task 1: 기본 브랜치 합침 · 다시 확인

**Model:** Opus(합침 충돌 풀이 · 근거 자리 판정).

**Files:** `docs/superpowers/specs/2026-11-26-test-prune-design.md` · `docs/removed-tests.md`(충돌만)

- [ ] **Step 1: 합친다** — `git fetch -q origin` · `git merge --no-edit origin/main`. 충돌이 설계문서 `## 지휘 기록` 끝이나 `docs/removed-tests.md` `## 항목` 끝이면 main 쪽 줄을 글자 · 차례 그대로 먼저 두고 이 브랜치 줄을 그 뒤에 남긴다(설계문서의 다른 절 — `## 미룸` 표 · `## 판정` · `## 구현 대조 — ` — 은 `merge-order-notes.md` 의 풀이: 미룸 표는 한 표에 먼저 머지된 쪽 행이 위 · `## 판정` 하나 · `## 구현 대조 — ` 는 계획마다 한 절). 그 밖의 충돌이면 고치기 전에 멈추고 보고한다. 확인: `grep -c '^## 지휘 기록$'` = 1 · `grep -c '^## 판정$'` ≤ 1 · `grep -c '표 승인 · 2026-12-05 · PR 6c'` = 1 · `docs/removed-tests.md` 의 `## 항목` 아래 줄이 모두 `- ` 로 시작한다.
- [ ] **Step 2: 열린 PR** — `gh pr list --state open --json number,headRefName` 의 번호마다 `gh pr diff <번호> --name-only` 를 「파일 표」 의 테스트 파일 · `shared/tests/fixtures/ask-sites.tsv` · `shared/tests/test_python_floor.sh` 와 견줘 `$W/open-prs.tsv` 에 적는다. 이 PR 의 테스트 파일을 고치는 열린 PR 이 있으면 멈추고 보고한다(계획을 쓴 2026-12-05 에는 없었다 — `ask-sites.tsv` 는 #367 · #374 · #383 이, `docs/removed-tests.md` 는 #383 이 고친다).
- [ ] **Step 3: 받는 쪽 행** — `ask-sites.tsv` 에서 `plugins/project-init/skills/project-init/SKILL.md	지시	다음 3개 옵션을 사용자에게 제시:	### Step 3: 커스터마이징 질문		3` 꼴의 행이 하나 있는지 내용으로 찾는다(줄 번호는 적기만 한다). 없거나 내용이 다르면 6c-45 를 고치기 전에 BLOCKED.
- [ ] **Step 4: 교차 참조(§5 · AC9)** — (가) `test_axis3_reachability_question` 을 `git grep -n -F` 로 레포 전체에서 찾는다(심볼릭 링크 · 숨김 폴더 포함 — `git ls-files` 기준). 기록인 자리(`docs/superpowers/**` · `docs/archive/**` · `CHANGELOG.md` · `docs/removed-tests.md`)를 뺀 결과가 0 이어야 한다 — 지움을 막는 문서(`CLAUDE.md` · `docs/philosophy/` · `docs/plugin-authoring.md` · `docs/testing.md` · `docs/git-workflow/` · `README.md` · `plugins/*/skills/**` · `references/**` · `agents/**` · `templates/**`) · 다른 테스트 · 목록 · `# guards:` · `codex-blessed-red.txt` · 부재 락 코퍼스 가운데 하나라도 이름을 부르면 지우지 않고 멈춰 보고한다. `tools/suite/run-all.sh` 의 `git ls-files 'plugins/*/tests/*.test.mjs'` 루프가 mjs 를 늘 도는지 본다. (나) 고칠 테스트 파일 이름마다 `git grep -l -F <이름> -- 'plugins/*/tests/*' 'shared/tests/*'` 로 부르는 쪽을 찾아 `receivers.txt` 에 더한다. (다) `plugins/project-init/README.md` 가 `test_command_contract.py` · `test_branch_prefix_templates.py` · `test_branch_strategy_rebase_clause.sh` · `test_no_write_matcher_hooks.sh` 를 부르는지 본다(파일은 모두 남는다).
- [ ] **Step 5: 자리를 다시 연다(AC6)** — 과제 3–12 의 자리를 합친 HEAD 에서 **글 조각으로** 찾아 `$W/anchors.tsv`(과제 · 행 · 표의 번호 · 지금 번호 · 같은 글인가)에 적는다. 조각: 6c-1 `grep -qF '무엇을 막는가'` · `NAX="$(grep -cE` / 6c-2 `def test_1_not_installed` … `def test_13_version_probe_wrapped_in_timeout` / 6c-6 `def _with_conf_bytes` / 6c-7 `def test_clean_run_reports_ran` · `def test_target_path_resolves_in_sandbox` / 6c-8 `(repo / ".claude" / "plugin-audit").exists()` / 6c-9 `def test_default_helper_is_the_sibling_script_not_cwd` / 6c-15 `co-audit SKIPPED` / 6c-17 `8. **종료 보고**` / 6c-18 `class IntegrityTextTest` / 6c-19 `class AssembleTextTest` / 6c-20 `Optional \`plain\` (string)` / 6c-22 `class ReadmeTextTest` / 6c-23 `"cost_class: high",` · `def test_cost_class_high_in_frontmatter` / 6c-24 `"codex-gate:begin runner=` / 6c-27 `for path in (SKILL, README):` / 6c-28 `"--report",` / 6c-29 `def test_scope_and_disclosure_announce_axes_and_scale` / 6c-30 `def test_workflow_reason_is_user_invocation` / 6c-31 `def test_meta_gets_axes_and_staleness_key_is_never_zero_filled` / 6c-36 `def test_c_order_preserved` / 6c-38 `cleanup_sandbox() {` / 6c-40 `파일명을 지칭하는 제목은 이전 후 대상 파일을 잘못 가리키므로` / 6c-41 `class TestMigrationRefusalChoices` / 6c-42 `readme = (PLUGIN / "README.md")` / 6c-44 `def test_merge_strategy_label_carries_tail` / 6c-45 `def test_branching_table_carries_gain_and_cost` / 6c-47 `def test_first_line_says_what_was_done` / 6c-48 `def test_last_line_is_one_next_action` / 6c-50 `def test_lead_says_what_it_does`(project-init) / 6c-52 `로 만든 이름을 확인한다 — 그 이름이 명령에 드러나거나`. 그리고 근거 자리(겹침 상대 · 받는 쪽)가 지금도 표가 말한 내용인지 본다: qg `test_detect_codex.sh` Case 1–8 · 13–15 의 mock 과 기대 사유 · `audit-workflow.js` 의 `AXES_RUN` 기본값 `[1, 2, 3, 4, 5, 6]` · `test_audit_sandbox_create.sh` `kill_case` 의 worktree 수 단언 · `test_skill_codex_gate.py` 의 두 케이스 · `test_render_audit_report.py` test_sort_severity_then_cost · `test_skill_cost_class_place.sh` 의 plugin-audit `high` 행 · project-init SKILL 의 「유일한 예외는 파일명을 지칭」(1회) · 「Squash merge (권장)」 줄 · `audit-sandbox.sh` 의 끄기 · worktree 자리. 글이 달라져 행의 판정이 서지 않는 자리가 있으면 그 행을 고치기 전에 BLOCKED 로 올린다. 계획을 쓴 HEAD(fd5d13e1a = origin/main 24e1b9b4 + 승인 줄)에서는 모두 표와 같았다.
- [ ] **Step 6: 합침 확인** — `git diff origin/main -- docs/superpowers/specs/2026-11-26-test-prune-design.md` 가 이 브랜치의 승인 줄뿐이고, 이 계획 파일이 더해져 있다. 합침이 없었으면(origin/main 이 그대로) 「합칠 것 없음」.

### Task 2: 기준값 · 계측기 · 고치기 전 시간

**Model:** Sonnet 허락(돌리고 재기만 — 계측기는 계획이 정한 꼴대로 쓴다).

**Files:** 없음(`$W/` — git 밖)

**Interfaces:**
- Produces:
  - `$W/B0` — 이 과제 시작 HEAD.
  - `$W/targets.txt` — 파일 표의 테스트 파일 열하나(axis3 · mjs · detect_codex.py · run_own_tests.py · plain_audit_text.py · skill_orchestration.py · severity_mapping.py · mutation_guard.sh · command_contract.py · plain_init_text.py · branch_prefix_templates.py). `$W/receivers.txt` — 위 목록 + 과제 1 Step 4 에서 더한 것.
  - `$W/run1.sh <파일>` — 확장자로 고른다: `.py` 는 그 폴더에서 `python3 -m unittest -v <모듈>`, `.sh` 는 `bash <파일>`, `.mjs` 는 `node --test <파일>`. 출력과 rc 를 그대로 낸다.
  - `$W/time.sh <목록> <결과 tsv>` — 목록의 파일마다 `run1.sh` 를 한 번 돌려 (파일 · 초 · rc · 그때 1분 부하)를 적는다. 안에서 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` 를 쓴다(K10).
  - `$W/before/<파일 이름>.labels` — python 은 `^test_\S+ \(.*\) \.\.\. ` 줄, 셸은 `^  [✓✗] ` 줄과 `Total` 줄, node 는 `^(not )?ok ` 줄.
  - `$W/bite.py <tsv> <커밋> -- <명령…>` — tsv 칸: `id`(실패 줄에서 찾을 이름 — python 케이스 이름 · 셸 라벨 앞부분 · node test 이름) · `file`(레포 상대) · `cut`(그 파일에서 정확히 한 번 나오는 글 — 여러 줄이면 `\n`) · `put`(바꿀 글 · 빈 칸이면 지움) · `kind`(통째 · 조건 절반 · 규칙 절반 · 변이-삭제 · 변이-추가 · 변이-반전 · 변이-형태 · 양성). 처음 한 번 `git clone -q --no-local <worktree> $W/clone` 하고 줄마다 `git -C $W/clone reset -q --hard <커밋> && git -C $W/clone clean -fdq` 뒤 `cut` 을 `put` 으로 바꿔(0 번이거나 여러 번이면 「무효 — 자리 N개」) 클론에서 명령을 돈다. 실패 줄은 `^(FAIL|ERROR): ` · `^\s*✗ ` · `^\s*not ok ` 꼴이다. `kind=양성` 은 바꾸지 않고 돌아 종료 코드 0 · 실패 줄 0 · 성공 라벨(python `... ok` · 셸 `✓` · node `ok`) 1개 이상이 모두 맞을 때만 「양성 — 녹색」 — 성공 라벨이 0개(0개 실행)면 「계측 실패」 로 적는다. 그 밖은 `id` 를 품은 실패 줄이 있으면 「물림」, 없고 다른 실패 줄이 있으면 「함께 짐 — <그 줄>」, 실패 줄이 없으면 「안 물림」 을 `<tsv>.bite` 에 낸다. 돌 때 `PYTHONDONTWRITEBYTECODE=1`.
  - `$W/keep.py <커밋 A> <커밋 B> <파일> <조각 목록>` — 조각마다 두 커밋의 파일(`git show <커밋>:<파일>`)에서 그 조각을 품은 줄을 찾아(각 쪽 정확히 하나) 바이트로 견준다. 다르거나 0 · 여럿이면 rc 1 과 그 조각.

- [ ] **Step 1: 기준값** — `git rev-parse HEAD > $W/B0`. `targets.txt` 를 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` 로 하나씩 돌려 `before/<이름>.labels` 를 만든다(K10 — run_own_tests 는 이 꼴만). `receivers.txt` 도 돌려 rc 와 마지막 줄을 `$W/receivers-before.tsv` 에. 돈 뒤 `git status --porcelain` 이 비었는지 본다(K11). 실패가 있으면 이름과 케이스를 적는다(이 PR 이 만든 것이 아니다 — 계획을 쓸 때는 모두 녹색이었다).
- [ ] **Step 2: 계측기 확인** — (가) `bite.py` 한 줄 tsv: id `test_14_floor_value_is_declared` · file `shared/codex/detect_codex.sh` · cut `CODEX_VERSION_FLOOR='0.118.0'` · put `CODEX_VERSION_FLOOR='0.119.0'` · kind 변이-형태, 명령 `bash -c 'cd plugins/plugin-audit/tests && python3 -m unittest -v test_detect_codex.TestDetectCodex.test_14_floor_value_is_declared'` → 「물림」. (나) 같은 줄의 cut 을 없는 글자로 → 「무효」. (다) kind 양성 줄 → 「양성 — 녹색」. (라) `keep.py "$B0" "$B0" plugins/plugin-audit/tests/test_detect_codex.py <「def test_14_floor_value_is_declared」 한 줄>` → rc 0. 하나라도 다르면 계측기를 고친다. 끝나면 `git -C <worktree> status --porcelain` 이 비었는지 본다(클론이 일하는 자리를 건드리지 않았다).
- [ ] **Step 3: 고치기 전 시간** — 잠금 명령으로 `bash "$W/time.sh" "$W/targets.txt" "$W/before-times.tsv"`. 뒤에 `git status --porcelain -- plugins/plugin-audit/scripts/codex-killswitch.conf` 가 빈다(K11).

### Task 3: 6c-1 — axis3 확인을 mjs 로 옮기고 파일을 지운다

**Model:** Opus.

**Files:** Modify `plugins/plugin-audit/tests/audit-workflow.test.mjs`(`axis 3 question asks for the per-feature switch…` 테스트) · Delete `plugins/plugin-audit/tests/test_axis3_reachability_question.sh`

- [ ] **Step 1: 지우기 전 다시 찾기(AC9)** — 과제 1 Step 4 (가) 를 지금 HEAD 에서 한 번 더 돈다. 0 이 아니면 멈춘다.
- [ ] **Step 2: 옮긴다(K16)** — 그 테스트의 `win` 에 단언 셋을 더한다: `win.includes('무엇을 막는가')` · `win.includes('systemMessage')` · `win.includes('도착했는지 확인하는 자리')`(메시지는 셸 파일의 ok 글을 영어 한 줄로). `kill switch` 는 이미 있다. 원소 수: `const nAx = (src.match(/^[ \t]*n: \d+,/gm) || []).length; assert.equal(nAx, 6, 'AXES has six elements — adding or removing an axis is not this test')`. 셸 파일의 「창이 실재한다」 는 이미 `a >= 0 && b > a` 가 잰다.
- [ ] **Step 3: 지운다 · 돈다** — `git rm -q plugins/plugin-audit/tests/test_axis3_reachability_question.sh`. `node --test plugins/plugin-audit/tests/audit-workflow.test.mjs` 실패 0 · 테스트 수가 `before` 와 같다(같은 test 안에 더했다). 커밋 `test(plugin-audit): 축 3 질문 확인을 워크플로 시험으로 옮기고 셸 파일을 지운다` 를 `B3` 로.
- [ ] **Step 4: 옮긴 뒤에도 잡는가** — `reduce-3.tsv` 를 `B3` 에, 명령 `node --test plugins/plugin-audit/tests/audit-workflow.test.mjs`, id `axis 3 question asks for the per-feature switch`: (가) `audit-workflow.js` 축 3 창의 「도착했는지 확인하는 자리」 지움 → 물림 (나) `n: 6,` 줄 뒤에 `n: 7,` 줄 하나 더함(표가 「`n: 7` 더함 → 옛 :475 통과」 를 본 변이) → 물림 (다) `n: 5,` 줄 지움 → 물림(:475 와 함께 짐도 받음) (라) 양성. 결과를 보고에.

### Task 4: 6c-2 · 6c-6 — detect_codex.py 의 겹친 케이스와 conf 덮어쓰기를 지운다

**Model:** Opus(보안 받는 쪽 변이 · 대상 5).

**Files:** Modify `plugins/plugin-audit/tests/test_detect_codex.py` · `plugins/plugin-audit/tests/test_run_audit_codex_reviewer.py`(주석 한 줄 — K5) · `docs/removed-tests.md`(R1 · R2)

- [ ] **Step 1: 남길 글자** — `$W/keep-4.txt`: `def system_farm_without_timeout` 와 그 몸 · `def run(` 몸 · `def test_3_kill_switch` · `def test_7_timeout_binary_missing` · `def test_8_foreign_kill_switch_inert` · `def test_11_kill_switch_var_name` · `def test_12_no_stale_foreign_var` · `def test_14_floor_value_is_declared` 와 각 단언 줄(6c-3 · 4 · 5 — 둠 · 보안 :56–58 · :84–88 · :98–110).
- [ ] **Step 2: 지운다** — test_1 · 2 · 4a · 4b · 5 · 6 · 9 · 10 · 13 · 15 · 16 과 `_with_conf_bytes`(N5 SIGKILL docstring 포함)를 지운다. 머리말 :1 을 K4 꼴로. 남는 케이스가 쓰는 `_mocks` · `QG_MOCKS` · `TIMEOUT_NAMES` 는 둔다 — 쓰이지 않게 된 이름이 있으면(`CONF` 는 test_11 · 12 가 쓴다) 지운다. `test_run_audit_codex_reviewer.py` 의 「형제 `test_detect_codex.py:21-22`」 를 K5 꼴로.
- [ ] **Step 3: 돈다** — `test_detect_codex.py` 6 케이스 OK(3 · 7 · 8 · 11 · 12 · 14) · `test_run_audit_codex_reviewer.py` OK · qg · spec-distill `test_detect_codex.sh` · `shared/tests/test_codex_copies_agree.sh` 실패 0 · `keep.py "$B0" HEAD` rc 0. 
- [ ] **Step 4: 추적 conf 를 덮지 않는다(AC16)** — `git grep -n -e 'write_bytes' -e 'write_text' -- plugins/plugin-audit/tests/test_detect_codex.py` 가 0. 파일을 돈 뒤 `git status --porcelain` 이 빈다.
- [ ] **Step 5: 기록 · 커밋** — R1 · R2 를 `docs/removed-tests.md` 끝에. 커밋 `test(plugin-audit): detect_codex 의 형제와 겹친 케이스와 추적 conf 를 덮던 케이스를 지운다` — 경로: 두 테스트 파일 · `docs/removed-tests.md` — 를 `B4` 로.
- [ ] **Step 6: 받는 쪽 보안 변이(K12 · AC7)** — `reduce-4.tsv` 를 `B4` 에 건다. 명령 `bash plugins/quality-gates/tests/test_detect_codex.sh`, file `shared/codex/detect_codex.sh`, id `malformed conf(CRLF) fail-closed` 와 `malformed conf(공백만) fail-closed`: 변이-삭제(`killswitch_config_invalid` 를 내는 식별자 정규식 `if` 블록 지움) · 변이-추가(정규식 문자 집합에 공백 문자 부류를 더함) · 변이-반전(조건 앞 `!` 지움) · 변이-형태(끝 고정 `$` 지움) · 양성. 기대: 넷 모두 두 라벨 가운데 적어도 하나가 물림, 양성 녹색. 반전 변이에서 Case 15 가 함께 붉어지는 것은 덧붙여 적는다.

### Task 5: 6c-7 · 6c-8 · 6c-9 — run_own_tests

**Model:** Opus(보안처럼 다루는 행 둘 · 대상 5).

**Files:** Modify `plugins/plugin-audit/tests/test_run_own_tests.py` · `docs/removed-tests.md`(R3)

- [ ] **Step 1: 남길 글자** — `$W/keep-5.txt`: test_forced_downgrade_invalidates 몸(:54–61) · test_kill_switch_sandbox_is_not_ran 몸(:72–78) · test_real_helper_without_switch_runs_target_test 의 두 단언 · 새 · 옛 이름 케이스의 `ran` · `kill-switch` · 이름 · marker 단언(6c-10 · 11 — 보안 :101–122 의 `ns` 밖) · test_missing_helper_degrades · test_timeout_reports_ran_false · test_mutation_guard_indeterminate_forces_downgrade 의 단언 줄 · default_helper 의 두 단언(`assertNotIn("부재", why)` · `assertIn("sandbox 생성 실패", why)`).
- [ ] **Step 2: 6c-7 옮김** — `self.assertFalse(obj["own_tests"]["forced_downgrade"])` 를 test_target_path_resolves_in_sandbox 의 `ran` 단언 뒤로 옮기고 test_clean_run_reports_ran 을 지운다.
- [ ] **Step 3: 6c-8 덜기(K3)** — `_real_helper_run` 이 `obj, marker.exists()` 를 돌려주게 하고, 부르는 셋을 `obj, ran_marker = …` 로 맞추고, 「샌드박스 네임스페이스가 생겼다」 단언 둘을 지운다.
- [ ] **Step 4: 6c-9 구조** — default_helper 의 `subprocess.run` 에 `env` 를 준다: `env = dict(os.environ); env["GIT_CEILING_DIRECTORIES"] = os.path.dirname(os.path.realpath(d))`. 단언은 그대로. 주석의 「비-git 임시 디렉토리라」 를 「git 이 임시 폴더 위로 올라가지 않게 천장을 둬 비-git 폴더라」 꼴로 고친다(머리 주석 첫 줄은 지키는 것이라 둔다). `_real_helper_run` 은 바꾸지 않는다(스스로 `git init` 한다).
- [ ] **Step 5: 돈다 · 커밋 · 변이** — 기본 TMPDIR 로 실패 0 · 케이스 수가 하나 준다(clean_run). `test_run_own_tests_accumulate.sh` · `test_audit_sandbox_create.sh` 실패 0 · `keep.py` rc 0. 커밋을 `B5` 로(R3 를 `docs/removed-tests.md` 에 함께 — `test(plugin-audit): run_own_tests 의 옛 자리 단언을 덜고 기본 도우미 시험에 git 천장을 둔다`). 그다음 `reduce-5.tsv` 를 `B5` 에 건다:
  - 6c-7(옮긴 뒤에도 잡는가) — file 이 테스트 자신: test_target_path_resolves_in_sandbox 안의 `_stub_qg(qg, sbx, guard="no")` → `guard="yes"`, id `test_target_path_resolves_in_sandbox` → 물림.
  - 6c-8(받는 쪽 보안 변이) — 명령 `bash plugins/plugin-audit/tests/test_audit_sandbox_create.sh`, file `plugins/plugin-audit/scripts/audit-sandbox.sh`, id 는 kill_case 의 worktree 수 라벨: 변이-삭제(끄기 갈래의 `exit 3` 블록 지움) · 변이-추가(끄기 판정 앞에 `git worktree add --detach` 한 줄) · 변이-반전(끄기 조건을 뒤집음) · 변이-형태(끄기 블록을 worktree 생성 뒤로 옮김) · 양성. 기대: 넷 모두 worktree 수 라벨 물림(exit 코드 라벨이 함께 붉은 것은 「함께 짐」 이 아니라 물림에 덧붙여 적는다).
  - 6c-9(K2 — 변이 넷) — 명령 `bash -c 'cd plugins/plugin-audit/tests && python3 -m unittest -v test_run_own_tests.TestRunOwnTests.test_default_helper_is_the_sibling_script_not_cwd'`, file `plugins/plugin-audit/scripts/run-own-tests.sh`, 이때 클론 안 cwd 에 `audit-sandbox.sh` 가 없으니 변이는 도우미를 못 찾게 만드는 꼴로 건다: 변이-삭제(`[ -z "$SB" ] && SB=…` 줄 지움) · 변이-추가(그 줄 앞에 `SB="./audit-sandbox.sh"` 한 줄 — cwd 로 풂) · 변이-반전(`[ -z "$SB" ]` → `[ -n "$SB" ]`) · 변이-형태(`$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/audit-sandbox.sh` → `$(pwd)/audit-sandbox.sh`) · 양성. 기대: 넷 모두 물림(사유가 「부재」).
- [ ] **Step 6: 레포 안 TMPDIR 조건(AC16 · 표 6c-9 조건)** — `$W/fakerepo` 에 `git init -q` 하고 `$W/fakerepo/tmp` 를 만들어 `TMPDIR=$W/fakerepo/tmp` 로 test_default_helper… 하나를 돈다 → 통과. 돈 뒤 `git -C $W/fakerepo status --porcelain` 이 `tmp/` 밖에 아무것도 보이지 않고 `$W/fakerepo/.claude/worktrees` 가 없으며 `git -C $W/fakerepo worktree list` 가 한 줄이다. 따로 지은 `$W/fakerepo-old`(같은 꼴)에서 `$B0` 클론의 옛 파일로 같은 케이스를 돌리면 `'sandbox 생성 실패' not found` 로 실패하고 fakerepo-old 에 흔적이 남는 것을 한 번 본다(고침이 이빨을 가진 증거). 끝나면 두 폴더를 `rm -rf "$W/fakerepo" "$W/fakerepo-old"`(이름을 밝힌 경로만)로 지운다. 이어 지휘자 TMPDIR(메인 레포 안)로 고친 파일 전체를 돌고 메인 레포의 `git worktree list` 가 돌기 전과 같은지 본다. 결과를 보고에.

### Task 6: 6c-15 · 17–20 · 22 — plain_audit_text

**Model:** Opus.

**Files:** Modify `plugins/plugin-audit/tests/test_plain_audit_text.py` · `docs/removed-tests.md`(R4 · R5)

- [ ] **Step 1: 남길 글자** — `$W/keep-6.txt`: :43 「co-audit SKIPPED」 부재 · 6c-16 test_pointer_quote… 몸 · final_report 의 순서 단언 둘(`assertLess`) · 부재 :63–64 · rc 단언 전부 · :104 의 정규식 · :105 부재 · :136 · :166 · 6c-21 몸. (ReadmeTextTest 의 `test_done_report_line_matches_the_skill` 도 표 6c-22 「클래스 지움」 으로 함께 지워진다.)
- [ ] **Step 2: 줄인다 · 지운다** — 표 칸 그대로:
  - 6c-15: :42 지움(R4 — 사용자 답 2026-12-05 으로 줄임: 「모델 다양성 없음」 조각) · :41 을 K6 의 두 단언(gate 블록 안 각 1회).
  - 6c-17: :55 · :56–57 · :60–62 의 문장을 `step` 창 안 낱말(「상태 문장」 · 「`⚠` 줄」 · `audit.md` · 「물을 때만」 · 「할 일」)로. :57 의 `step.count(...) == 1` 은 줄인 낱말로 같은 꼴을 지키고, :58–59 의 `step.index(...)` 도 줄인 낱말을 쓴다. 「할 일」 은 「할 일 하나를 쓴다」 부재(:63)와 겹친다 — 규칙 쪽 절반(「여럿이거나 함께(병렬로) 할 수 있으면 그렇다고 밝히고」)을 담은 낱말을 고른다.
  - 6c-18: 여섯 단언에서 `[check-integrity] FATAL:` · 인자 이름 · rc 는 두고, :79 「값이 없다」 · :84 「값이 없다」 · :89 「알 수 없는 인자」 · :94 「필요하다」 · :99 「비었다」 를 갈래를 가르는 낱말로 남긴다(표 조건 — :79 와 :94 가 서로의 메시지로 통과하지 않는다).
  - 6c-19: `assertEqual` 넷을 갈래 낱말(「끝나지 않아」 · 「고르지 않은 축」 · `backfilled`)의 `assertIn` 으로. :135 의 「검증 안 됨」 꼬리 차이는 표가 리뷰 몫으로 받아들였다.
  - 6c-20: :180–181 을 `Optional` · `plain` · 「no internal IDs」 로(K6 처럼 단언을 나눠도 된다 — 표 칸이 낱말 셋을 정했다). :182 예시 키는 둔다.
  - 6c-22: `README` 상수와 ReadmeTextTest 를 지운다(R5).
- [ ] **Step 3: 돈다** — 실패 0 · 케이스 수는 ReadmeTextTest 두 케이스만 준다 · `keep.py` rc 0. 커밋 `test(plugin-audit): plain_audit_text 의 문장 핀을 갈래 낱말로 줄이고 README 시험을 지운다` 를 `B6` 로(R4 · R5 와 함께).
- [ ] **Step 4: 물기 대조(K9)** — `reduce-6.tsv` 를 `B6` 에(명령 `bash -c 'cd plugins/plugin-audit/tests && python3 -m unittest -v test_plain_audit_text'`). file 은 SKILL(6c-15 · 17) · `scripts/check-integrity.sh`(6c-18) · `scripts/assemble-audit-data.py`(6c-19) · `scripts/codex-prompt-preamble.md`(6c-20). 6c-18 은 갈래마다 「다른 갈래의 메시지로 바꾼 변이」(예: :94 의 메시지를 :79 의 것으로)도 건다 — 물려야 한다.

### Task 7: 6c-23 · 24 · 27–31 — skill_orchestration

**Model:** Opus(보안 받는 쪽 변이 · B10).

**Files:** Modify `plugins/plugin-audit/tests/test_skill_orchestration.py` · `docs/removed-tests.md`(R6–R9)

- [ ] **Step 1: 남길 글자** — `$W/keep-7.txt`: INVARIANTS 나머지 원소(6c-25 — 보안 「자기서술은 감사 material이지 verdict 프레임이 아니다」 · `'[ -d "$RUN_DIR" ] ||'` · 「P21 secret 스캔」 포함) · `_BUGGY_ARTIFACTS_DIR_FORM` 과 그 `assertIsNone` · 6c-26 두 케이스 몸 · 6c-29 의 규모 줄 머리 · 「상한 없음」 · 「지출 승인을 묻지 않는다」 · 부재 짝 :130–134 · 6c-30 부재 :141 · 6c-31 `axis_of` 단언 · `body.count("0 으로 채우지 않는다")` 단언 · 6c-32 몸.
- [ ] **Step 2: 지운다 · 줄인다** — 6c-23 `"cost_class: high",` 원소 · test_cost_class_high_in_frontmatter 지움(R6) · 6c-24 원소와 그 위 설명 주석(:23–28 — 그 원소만 설명한다) 지움(R7) · 6c-27 subTest 의 README 와 :96 지움, `README` 상수가 쓰이지 않으면 지움(R8) · 6c-28 :109–114 지움(R9) · 6c-29 :124 · :125 · :127 을 `sec` 창 안의 「얻음」 · 「내줌」 · 「보안 축」 쪽 짧은 구절로(얻음 · 내줌은 SKILL 전체 7회라 창 밖이면 공허하다 — `sec` 안 수를 센다) · 6c-30 두 문장을 「명시 요청」 · `disable-model-invocation: true`(sec 안) · 6c-31 표 B10 꼴(Review Focus 1).
- [ ] **Step 3: 돈다** — 실패 0 · 케이스 수는 test_cost_class_high_in_frontmatter 하나 준다 · `test_skill_codex_gate.py` · `shared/tests/test_skill_cost_class_place.sh` 실패 0 · `keep.py` rc 0. 커밋 `test(plugin-audit): skill_orchestration 의 겹친 불변식을 덜고 문장 핀을 뜻 구절로 줄인다` 를 `B7` 로(R6–R9 와 함께).
- [ ] **Step 4: 물기 대조(K9)** — `reduce-7.tsv` 를 `B7` 에(file SKILL · 명령 `python3 -m unittest -v test_skill_orchestration`). 6c-31 은 「meta.json 에 axes 를 적는다」 문장만 지운 변이에서 물려야 한다(A 안이 못 잡던 변이 — 표 B10).
- [ ] **Step 5: 받는 쪽 보안 변이(6c-24 · AC7)** — 같은 tsv 에 명령 `bash -c 'cd plugins/plugin-audit/tests && python3 -m unittest -v test_skill_codex_gate'`, id `test_marker_names_the_runner_it_gates`, file SKILL: 변이-삭제(`codex-gate:begin runner=…` 마커 지움) · 변이-추가(러너 이름을 실재하지 않는 `run_audit_codex_reviewer2.sh` 로 — 마커는 남음) · 변이-반전(마커와 러너 호출 줄의 차례를 뒤집어 러너를 게이트 밖에) · 변이-형태(`runner=` → `runner =`) · 양성. 넷 가운데 받는 쪽이 못 잡는 것이 있으면 그 변이 · 이유를 적고, 그 몫을 옛 INVARIANTS 원소는 잡았는지(옛 사본 `$B0` 에서) 견준다 — 옛것만 잡으면 6c-24 를 되돌리고 BLOCKED.

### Task 8: 6c-36 — severity test_c

**Model:** Opus.

**Files:** Modify `plugins/plugin-audit/tests/test_severity_mapping.py` · `docs/removed-tests.md`(R10)

- [ ] **Step 1: 지운다 · 돈다** — test_c_order_preserved 를 지운다(`CANON` 은 test_a 가 쓴다 — 둔다). 실패 0 · `test_render_audit_report.py` 실패 0. 커밋 `test(plugin-audit): 렌더 정렬 시험과 겹친 severity 순위 시험을 지운다`(R10 과 함께)를 `B8` 로.
- [ ] **Step 2: 받는 쪽이 잡는가** — `reduce-8.tsv` 를 `B8` 에: file `plugins/plugin-audit/scripts/render-audit-report.py` 의 `SEV_RANK` 에서 IMPORTANT 와 SUGGESTION 을 같은 값으로(붕괴) 한 줄 · 양성, 명령 `python3 -m unittest -v test_render_audit_report`, id `test_sort_severity_then_cost` → 물림(표가 넷을 이미 실측했다 — 하나만 다시 본다).

### Task 9: 6c-38 — mutation_guard 의 임시 폴더 울타리

**Model:** Opus(보안처럼 다루는 경로 울타리).

**Files:** Modify `plugins/plugin-audit/tests/test_audit_sandbox_mutation_guard.sh`(`mk_sandbox` · `cleanup_sandbox` · 머리)

**Interfaces:**
- Produces: `MADE_LIST` — 이 테스트가 `mk_sandbox` 로 만든 임시 레포의 물리 경로 목록 파일(한 줄 하나).

- [ ] **Step 1: 고친다(K7)** — 머리 가까이 `MADE_LIST="$(mktemp)" || exit 2` · `trap 'rm -f "$MADE_LIST"' EXIT`. `mk_sandbox` 는 `[ -n "$r" ] && [ -d "$r" ] || return 1` 뒤에 `r="$(cd "$r" && pwd -P)"` 와 `printf '%s\n' "$r" >> "$MADE_LIST"`. `cleanup_sandbox` 의 첫 두 갈래(꼴 · 빈 값 · bad repo root 거절)는 그대로 두고, 셋째 `case "$repo" in /tmp/*|…` 를 `repo_p="$(cd "$repo" && pwd -P)"` 뒤 `grep -qxF -- "$repo_p" "$MADE_LIST"` 이면 `rm -rf "$repo_p"`, 아니면 `⚠ cleanup_sandbox: repo '$repo' was not made by this test; skipping rm` 으로. 머리 주석의 「(which would otherwise resolve far outside the temp dir)」 이 지키는 것 문장은 남긴다. 파일 안 다른 `trap` 이 있으면 겹치지 않게 한 줄로 합친다.
- [ ] **Step 2: 돈다 · 커밋** — 기본 TMPDIR 로 80/80 · `bash -n` · `shared/tests/test_assert_behavior.sh` 실패 0 · 돈 뒤 `ls "$(getconf DARWIN_USER_TEMP_DIR)"` 에 이 실행이 만든 `tmp.*` 레포가 남지 않는다(돌기 전 · 뒤 목록 차이 0). 커밋 `test(plugin-audit): mutation_guard 의 정리 울타리를 이 시험이 만든 레포로 좁힌다` 를 `B9` 로.
- [ ] **Step 3: 울타리 몰이꾼(계획이 쓴 시험 코드)** — `$W/cleanup-drive.sh <테스트 파일>`: `sed -n '/^cleanup_sandbox() {/,/^}/p'` 로 함수를 뽑아(빈 결과 · `bash -n` 실패면 rc 2 — 뽑기 실패를 녹색으로 읽지 않는다) 소스하고, `MADE_LIST` 를 새로 만들어 다음 넷을 돈다: (a) 만든 레포 `$X/made` 를 목록에 적고 `$X/made/.claude/worktrees/audit-rt-x` 를 준다 → 그 레포가 지워진다 (b) 목록에 없는 `$X/other/.claude/worktrees/audit-rt-x` → 남는다 (c) 빈 값 → 아무것도 안 지움 (d) 목록엔 `$X/made2` 의 물리 경로를 적고 링크 `$X/link → $X/made2` 를 거친 `$X/link/.claude/worktrees/audit-rt-x` 를 준다 → `made2` 가 지워진다(물리 경로로 견준다). 「잘못」 이면 `✗ <갈래>` 를 내고 rc 1.
- [ ] **Step 4: 변이 넷 + 양성 대조(AC7)** — `reduce-9.tsv` 를 `B9` 에, 명령 `bash $W/cleanup-drive.sh plugins/plugin-audit/tests/test_audit_sandbox_mutation_guard.sh`, file 테스트 자신: 변이-삭제(`grep -qxF` 조건을 지워 늘 지움) → (b) 물림 · 변이-추가(목록 검사에 `|| case "$repo_p" in "$TMPDIR"*) true;; esac` 를 덧붙여 넓힘) → (b) 물림 · 변이-반전(`grep -qxF` 앞에 `!`) → (a) 물림 · 변이-형태(`-qxF` → `-qF` — 줄 일부만 맞아도 지움; (b) 의 경로를 목록 줄의 접두로 만든 갈래 (e) 를 몰이꾼에 둔다) → (e) 물림 · 양성 → 녹색. 결과를 보고에.
- [ ] **Step 5: 레포 안 TMPDIR 한 바퀴** — 지휘자 TMPDIR(메인 레포 안)로 고친 파일을 돈다 → 80/80, 「not under a temp dir; skipping rm」 경고 0, 돈 뒤 그 TMPDIR 에 이 실행의 `tmp.*` 레포가 남지 않는다.

### Task 10: 6c-40 · 42 · 44 · 45 — command_contract 의 짧은 넷

**Model:** Opus.

**Files:** Modify `plugins/project-init/tests/test_command_contract.py` · `docs/removed-tests.md`(R11 · R12) · (줄이 움직였을 때만) `shared/tests/test_python_floor.sh`(주석 한 줄)

- [ ] **Step 1: 남길 글자** — `$W/keep-10.txt`: TestCompletionReportPromisesOnlyWhatShips 전부(6c-39) · `_shipped_post_tool_use_scripts` 의 `Path(h["command"].split()[-1]).name` 줄 · TestS2aH1Retitle :68–86 · 선택지 라벨 단언 · TestGitWorkflowReplaceRefusal · test_release_label_carries_tail · test_nonstandard_markers_are_gone · TestCharterGateChoice · TestQuestionDefaultsDisclosed · TestPhase0MayOverlap(6c-43 · 46).
- [ ] **Step 2: 고친다** — 6c-40: :96 의 리터럴을 「유일한 예외는 파일명을 지칭」 으로(`assertIn(` 여러 줄 꼴과 줄 수 그대로 — K14) · 6c-44: 정규식을 `r"(?m)^\s*- Squash merge \(권장\)( — .*)?$"` 한 줄로 — 줄이 하나 줄면 아래 단언의 줄 번호만 움직이고 `:125` 앞이 아니라 K14 에 닿지 않는다 · 6c-42: test_keep_claude_md_discloses_charter_reread 의 `readme` 두 줄, test_keep_claude_md_charter_reread_condition 의 `readme` · `readme_line` 줄과 subTest 튜플의 `("README", readme_line)` · 끝 루프의 `self.assertNotIn(broad, readme)` 를 지운다(subTest 는 S4 · Step 5 둘만 돈다 · R11) · 6c-45: test_branching_table_carries_gain_and_cost 지움(R12).
- [ ] **Step 3: 돈다 · 줄 인용** — 실패 0 · 케이스 수는 하나 준다(branching_table) · `keep.py` rc 0 · `grep -n 'h\["command"\].split()\[-1\]' plugins/project-init/tests/test_command_contract.py` 의 줄 번호가 `shared/tests/test_python_floor.sh` 주석의 `test_command_contract.py:<N>` 과 같다 — 다르면 그 주석의 숫자만 맞추고 `test_python_floor.sh` 를 돈다. `test_ask_recommendation.sh` 실패 0. 커밋 `test(project-init): command_contract 의 README 단언과 겹친 표 시험을 지우고 두 핀을 줄인다` 를 `B10` 로(R11 · R12 와 함께).
- [ ] **Step 4: 물기 대조** — `reduce-10.tsv` 를 `B10` 에(file SKILL · 명령 `python3 -m unittest -v test_command_contract`): 6c-40 은 「유일한 예외는 파일명을 지칭하는 H1(`# CLAUDE.md`)이다」 예외 선언 문장만 지운 변이 → 물림(표 고침 덧이 노린 변이) · 이유 문장만 지운 변이 → 안 물림이 맞다(리뷰 몫 — 「함께 짐」 칸에 「설계상 안 물림」 으로 적는다). 6c-44 는 Squash 줄의 「(권장)」 지움 → 물림 · 「(권장)」 을 Rebase 줄로 옮김 → 물림. 6c-45 는 받는 쪽: `ask-sites.tsv` 는 고치지 않으니, SKILL Step 2 표에서 「내줌:」 하나를 지운 변이에 명령 `bash shared/tests/test_ask_recommendation.sh` 가 물리는지 본다.

### Task 11: 6c-41 — TestMigrationRefusalChoices 의 긴 문장 핀

**Model:** Opus(문장 절반 낙하 — Review Focus 2).

**Files:** Modify `plugins/project-init/tests/test_command_contract.py`(TestMigrationRefusalChoices 의 SKILL 쪽 `assertIn`)

- [ ] **Step 1: 남길 글자** — `$W/keep-11.txt`: 부재 단언(「(ii) abort」 · 「헌장 감지는 AGENTS.md 가 있으면 AGENTS.md 만 읽으므로」 · 「CLAUDE.md 를 그대로 뒀다면:」 · 「hook」 · 「훅」 · 「검증」 루프 · 「AGENTS.md 에 헌장 절이 아직 없을 때」 꼴 둘 · 존재 문장 부재 둘)과 그 양성 짝 · `standalone_line` 앵커(`"> 「CLAUDE.md 는 그대로 두기」를 골랐다면:"` · `"| **S4 ("` · `"> git 규칙을 그대로 뒀다면:"` · `"> 헌장 절을 옮겼다면:"` · `"> 옮기지 않은 절이 있다면:"` · `"위 git 규칙 질문에서 …"`) · 조건이 공시 앞이라는 순서 단언(`assertLess(start, line.index(sentence))`) · 「(C-S2)」 · 「(C-S3 (b))」.
- [ ] **Step 2: 줄인다** — 표 6c-41 범위(test_charter_detection_reads_the_canonical_file 부터 test_step5_report_names_moved_sections 까지)의 SKILL 쪽 `assertIn` 리터럴을 Global Constraints 의 줄이는 꼴로. 조건과 규칙이 한 문장에 있는 핀(예: 「갱신할 헌장 절이 쓸 파일에 없으면 C-S1 처럼 그 파일에 `## Project Charter` 섹션을 새로 더한다」 · 「AGENTS.md 에 `## Project Charter` 가 없으면 … 이전한다」 · 「「git 규칙은 그대로 두고 헌장만」을 골랐고 … 이전한다」)은 조건 끝과 규칙 머리를 잇는 조각을 고른다. `sentence` · `condition` 변수는 세 자리(S4 · Step 5 · 순서 단언)에서 함께 쓰인다 — 줄인 뒤에도 `line.index(condition) < line.index(sentence)` 가 뜻을 지키는지 본다. `cases` 세 낱말은 이미 짧다 — 둔다.
- [ ] **Step 3: 돈다** — 실패 0 · 케이스 수 같음 · `keep.py` rc 0 · K14 의 줄 인용을 다시 본다. 커밋 `test(project-init): 이전 거절 선택지 시험의 긴 문장 핀을 뜻 조각으로 줄인다` 를 `B11` 로.
- [ ] **Step 4: 물기 대조(K9)** — `reduce-11.tsv` 를 `B11` 에. 줄인 핀마다 통째 · 조건 절반 · 규칙 절반 셋. 안 물리는 절반이 남으면 Global Constraints 대로 옛 글자 + `# Ruling:` + `$W/rulings.md`.

### Task 12: 6c-47 · 48 · 50 · 52 — plain_init_text · branch_prefix_templates

**Model:** Opus.

**Files:** Modify `plugins/project-init/tests/test_plain_init_text.py` · `plugins/project-init/tests/test_branch_prefix_templates.py` · `docs/removed-tests.md`(R13 · R14)

- [ ] **Step 1: 남길 글자** — `$W/keep-12.txt`: plain_init :43(할 일 줄 하나) · 6c-49 세 케이스 몸 · 6c-51 몸 / branch_prefix needle 넷 · 「reflog」 · 부재 셋 · 6c-53 의 케이스 전부(`HookEnv` 포함).
- [ ] **Step 2: 고친다** — 6c-47 K6 의 두 단언 · 6c-48 :34–42 의 `assertEqual` 지움(R13 — `docs/removed-tests.md` 줄에 R13 칸의 넓이 그대로) · 6c-50 test_lead_says_what_it_does 지움(R14 · ReadmeTest 클래스와 `README` 상수는 6c-51 이 쓴다 — 둔다) · 6c-52 :173–174 를 「명령에 드러나거나」 · 「옮겨 간」 으로(같은 `sec` 안 — 두 단언 또는 표가 고른 두 낱말을 각자).
- [ ] **Step 3: 돈다** — 두 파일 실패 0 · 케이스 수는 test_lead 하나 준다 · `keep.py` rc 0. 커밋 `test(project-init): 초기화 보고와 worktree 절 시험을 뜻 낱말로 줄이고 README 첫 문단 시험을 지운다` 를 `B12` 로(R13 · R14 와 함께).
- [ ] **Step 4: 물기 대조(K9)** — `reduce-12.tsv` 를 `B12` 에. 6c-47 은 SKILL 보고 첫 줄의 「초기화했다」 지움 · `{strategy 이름}` 지움 각각. 6c-52 는 세 템플릿(`plugins/project-init/templates/{github-flow,git-flow,trunk-based}/branch-strategy.md`) 가운데 `github-flow` 에서 「옮겨 간」 절반 지움 · 「명령에 드러나거나」 절반 지움 → 물림.

### Task 13: 이력 주석 · 꼬리표 쓸기(AC11)

**Model:** Sonnet 허락(주석 · 메시지만 덜기). 리뷰는 Opus.

**Files:** Modify — 과제 3–12 가 고친 테스트 파일의 주석 · 실패 메시지 · docstring 만

- [ ] **Step 1: 덜기 전 커밋** — `B13=$(git rev-parse HEAD)`.
- [ ] **Step 2: 꼴 목록으로 훑는다** — 고친 파일에서 이력 조각을 `$W/history.tsv` 에 적고 줄마다 가른다. 던다: 언제 · 어느 PR · 누가 고쳤는지만 말하는 조각(예: `# 재조준(F1/C1, 2026-08-17):` 의 날짜 · 꼬리표 부분 · `(review fix 1)` · `# H (qg 2026-07-20 round-2):` · `# E (AC-11, qg 2026-07-20 round-2)` · `(Task 25 …)`). 둔다: 무엇을 지키는지 · 왜 그 꼴인지 말하는 문장(실측 · 우회 기록은 지키는 것 한 문장으로 줄여 — 설계 §7 · RC37) · 요구 앵커(AC · § · R 번호) · 단언 대상 글자 · `# Ruling:` 주석 · 남길 글자(`keep-*.txt`). 고치지 않은 파일(둠만 있는 파일)은 건드리지 않는다.
- [ ] **Step 3: 주석 · 메시지만 바뀌었다** — python 은 `ast.dump` 를 독스트링 · `msg=` · `assert*` 의 메시지 인자를 지운 꼴로 `$B13` 과 견준다(같아야 한다). 셸은 `bash -n` 과 `git diff "$B13"` 의 hunk 가 `#` 줄이거나 `ok` · `no` 메시지 인자뿐임을 보고에. mjs 는 `//` 줄뿐. `keep.py "$B13" HEAD` 를 고친 파일마다 → rc 0.
- [ ] **Step 4: 돈다 · 커밋** — 고친 파일을 다시 돌려 실패 0 · 라벨이 메시지 글만 다르다. `test(plugin-audit,project-init): 정리한 테스트에서 이력 주석과 꼬리표를 덜어 낸다`. 후보가 없던 파일은 「없음」.

### Task 14: 마무리 — 뒤 시간 · 두 TMPDIR · 점검 · 리뷰 · 미룸 · 대조 · PR 재료

**Model:** Step 1 Sonnet 허락 · 나머지 Opus · 마지막 리뷰 Opus.

**Files:** Modify `docs/superpowers/specs/2026-11-26-test-prune-design.md`(`## 미룸` — 리뷰 후속이 있을 때만) · `docs/removed-tests.md`(PR 번호)

- [ ] **Step 1: 뒤 시간** — `targets-after.txt` = targets 에서 axis3 을 뺀 열(mjs 는 남는다). 잠금 명령으로 `bash "$W/time.sh" "$W/targets-after.txt" "$W/after-times.tsv"`. 파일마다 앞 · 뒤 · 차이 · 부하를 `$W/times.md` 표로(axis3 은 앞만 · 「지움」). 표의 「줄어드는 초」 는 axis3 ≈−0.04 · clean_run −0.18 · 나머지 ≈0 이다 — 뒤가 앞보다 1초 넘게 크면 까닭을 적는다(6c-38 은 목록 파일 쓰기만 더했다).
- [ ] **Step 2: 두 TMPDIR 한 바퀴(Review Focus 3)** — 고친 테스트 파일을 기본 TMPDIR(`getconf DARWIN_USER_TEMP_DIR` — 링크 꼴인지 먼저 적는다)과 지휘자 TMPDIR(메인 레포 안)로 하나씩 돈다. 기대: 모두 실패 0 · 메인 레포 `git worktree list` 와 `git status --porcelain` 이 돌기 전과 같다.
- [ ] **Step 3: §5 점검(AC9 · AC10)** — 구현 보고에 기대는 꼴마다 한 줄씩(표의 「기대는 곳」 칸과 견준다). 지운 파일 이름(`test_axis3_reachability_question.sh`)을 지움을 막는 문서 자리에서 찾아 0(기록인 자리는 세지 않는다). 실행 · 목록 요구: 고친 파일 이름마다 부르는 쪽을 돈다. import: plugin-audit · project-init 테스트를 import 하는 파일 0. `# guards:`: `test_guards_coverage_bidirectional.sh`. 실패 원장(`codex-blessed-red.txt`) 등재 0. 부재 락 코퍼스: `test_presence_corpus_behavior.sh` · `test_no_new_duplication.sh`. 줄 인용 주석: `test_python_floor.sh` 의 command_contract 줄 번호(K14) · `test_run_audit_codex_reviewer.py` 의 형제 인용(K5). 그리고 `receivers.txt` 를 하나씩 돌려 실패 0 — AC10 의 다섯(`test_guards_coverage_bidirectional.sh` · `test_charter_citations.sh` · `test_epic_conductor_skill.sh` · `test_begin_round_snapshot.sh` · `test_presence_corpus_behavior.sh`)을 표에 따로 싣는다. 실패가 있으면 `B0` 클론에서도 같은지 가른다.
- [ ] **Step 4: 판 · 금지 파일(AC6 · AC9 · AC12 · AC14 · AC16)** — `git diff --name-only origin/main...HEAD` 가 파일 표의 것 · 설계문서 · 이 계획뿐이다(`plugin.json` · `CHANGELOG.md` · `README.md` · `test_stage_prose_trim.sh` · `docs/testing.md` · `ask-sites.tsv` · 제품 파일 없음). 지운 파일은 `test_axis3_reachability_question.sh` 하나(`--diff-filter=D`). `git diff origin/main...HEAD -- docs/removed-tests.md` 는 더한 줄(R1–R14)뿐이다. 고친 셸 테스트가 100755. 새 파일 0(`--diff-filter=A` 가 이 계획뿐). 판 올림이 없는 까닭(바뀐 것이 tests · docs · `shared/tests/` 주석뿐 — CLAUDE.md 의 판 올림 제외 목록)을 보고에 한 줄로.
- [ ] **Step 5: push** — `git push origin feature/test-prune-audit-init`.
- [ ] **Step 6: 마지막 전체 리뷰** — 아래 「마지막 전체 리뷰에 싣는 것」 대로 Opus 리뷰어(쓰기 도구 없는 agent)를 띄우고, AC 보고를 git 이 추적하지 않는 `$W/ac-report.md` 에 쓴다. AC13 은 「미룸 — 지휘자 대조」(전체 스위트는 이 계획에 없다), 이 PR 몫이 아닌 AC3 · AC4 · AC5 · AC17 은 「미룸 — 다른 PR」 으로 적게 한다.
- [ ] **Step 7: 미룸** — 리뷰가 「미룸」 · 「빠짐」 으로 낸 AC(AC13 과 다른 PR 몫은 빼고)와 리뷰 후속으로 미룬 것을 `## 미룸` 표(항목 · 이유 · 받는 곳)에 한 줄씩 더한다. `$W/rulings.md` 의 항목은 미룸에 올리지 않고 PR 본문 재료로 넘긴다(리더가 사용자에게 보인다). 커밋 `docs(spec): E4 PR 6c 의 미룸 줄을 맞춘다`(바꿀 것이 없으면 건너뛴다) · push.
- [ ] **Step 8: 묶음 대조** — `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-26-test-prune-design.md "$W/ac-report.md" --acs "AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16"`. 출력(경고 포함)을 `$W/bundle-coverage.out` 에 두고 그대로 지휘자에게 보인다.
- [ ] **Step 9: PR 본문 재료(AC1 · AC2 · AC15)** — `$W/pr-body.md` 에 모아 지휘자에게 넘긴다.
  - 승인 표 — `table-pr6c-final.md` 의 머리 세 절과 5 · 6절 표를 그대로.
  - 승인 줄 — 설계문서 `## 지휘 기록` 의 「표 승인 · 2026-12-05 · PR 6c」 와 사용자 답 셋(셋으로 나눔 · 권하는 쪽 그대로 · 셋 다 B 쪽으로)과 승인 질문의 「내줌」(초기화 보고 끝 문단 · 브랜치 전략 표 설명 글자가 대신할 것 없이 사라진다).
  - 판정자 — 읽은 담당자 A · 다시 읽은 담당자 B(서로 다른 세션 담당자 · 둘 다 Opus). 갈린 행은 6c-1(B8) · 6c-3(B9) · 6c-31(B10)과 갈림 ①(6c-4 — 두 담당자 같은 권고)이다(A · B 원문 그대로, 고른 쪽 표시).
  - 시간 앞뒤 — `times.md`. 물기 대조 표 — `reduce-*.tsv.bite` 합계(물림 · 함께 짐 · 줄 수) · 보안 변이 표(6c-6 · 8 · 9 · 24 · 38 — 변이 · 붉어진 라벨 · 양성) · 두 TMPDIR 한 바퀴 · 레포 안 TMPDIR 조건(과제 5 Step 6 · 과제 9 Step 5).
  - `# Ruling:` 목록 — `$W/rulings.md`(없으면 「없음」).
  - §5 점검 표 · `docs/removed-tests.md` 에 더한 줄(R1–R14) · AC15 「없음 — 이 PR 의 행에는 평가 쓰는 조건 넷에 드는 줄인 글자 확인이 없다(두 담당자 같은 읽기)」.
  - 겹침 — #374(두 플러그인의 `plugin.json` · `CHANGELOG.md` — 이 PR 은 닿지 않음) · #367 · #374 · #383(`ask-sites.tsv` — 받는 쪽 행 내용 그대로) · #383(`docs/removed-tests.md` 끝 줄) · #379(CLAUDE.md — check_shape 앵커에 닿지 않음) · PR 6a · 6b(같은 두 파일 끝 줄 · 같은 테스트 파일 없음).
  - 설계에 없던 결정(K 표).
- [ ] **Step 10: PR 번호 채움(AC8 — PR 을 연 뒤)** — 지휘자가 번호를 주면 `docs/removed-tests.md` 의 R1–R14 줄 끝 `PR #<번호>` 를 채워 같은 PR 의 다음 커밋으로 올린다(`docs: 지운 테스트 기록에 PR 번호를 채운다` · push). 그 사이 main 이 움직여 같은 파일 끝에 줄이 더해졌으면 과제 1 Step 1 의 합침 규칙으로 먼저 합친다. 받지 못하면 자리표시를 두고 AC8 의 번호 부분을 「미룸 — PR 연 뒤」 로 보고한다.

## 마지막 전체 리뷰에 싣는 것

- 범위: `origin/main...HEAD` 전체. 리뷰어는 쓰기 도구가 없는 agent 다(Law 2). 모델은 Opus.
- 설계문서 `## Acceptance Criteria` 원문 · 승인 표 원문(`table-pr6c-final.md`) · 이 계획의 `## 행 번호` · `## AC 가르기` · `## 설계에 없던 결정` · `## 지운 것 기록 줄` · `$W/rulings.md`.
- 요청: 이 PR 몫 AC(`AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`)마다 한 줄 `AC<n>: <구현됨|미룸|빠짐> — <근거(파일:줄 · 테스트 이름 · 명령 결과)>`. AC13 은 「미룸 — 지휘자 대조」. AC7 은 보안처럼 다룬 다섯 행의 변이 표와 남긴 보안 범위의 바이트 대조로 본다 — 보안 칸이 「예」 인 둠 범위가 바뀌었으면 「빠짐」. AC8 은 R1–R14 가 머리 꼴대로 있는지 · 옮김 · 줄임에 줄이 없는 것이 맞는지 · PR 번호 칸. AC9 는 지운 파일 하나의 이름 찾기. AC15 는 「없음」 이 맞는지. AC16 은 detect_codex.py 가 추적 conf 를 쓰지 않는지와 default_helper 가 레포 안 TMPDIR 에서 둘레 레포에 쓰지 않는지(과제 5 Step 6). AC3 · AC4 · AC5 · AC17 은 「미룸 — 다른 PR」.
- 요청: 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지 — 새 파일 없음 · 시간은 대상 파일만 공유 잠금 아래 · 기준은 `docs/testing.md` 그대로 · 점검에 `test_guards_coverage_bidirectional.sh` · `test_charter_citations.sh` · 평가 장치를 쓰지 않았는가.
- 끝에서 끝을 따로 물어라: 줄인 단언마다 범위 · 수가 그대로인가(`git diff "$B0" -- 'plugins/*/tests/*'`) · 물기 대조에 「안 물림」 이 남지 않았는가(남았으면 `# Ruling:` 과 목록이 있는가) · 절반 변이가 줄인 단언마다 걸렸는가 · 6c-18 의 rc 2 두 갈래가 서로의 메시지로 통과하지 않는가 · 6c-31 이 「meta.json 에 axes 를 적는다」 만 지운 변이를 잡는가 · 6c-1 의 원소 수가 축 더하기와 지우기를 둘 다 잡는가 · 6c-7 이 옮긴 단언으로 guard="yes" 를 잡는가 · 6c-9 의 천장이 물리 경로인가 · 6c-38 의 꼴 · 빈 값 거절이 그대로이고 목록 견줌이 물리 경로인가 · 6c-42 뒤 subTest 가 S4 · Step 5 둘을 도는가 · K14 의 줄 인용이 맞는가.
- **과제 사이 이음매를 따로 물어라:** 과제 1 의 합침이 `docs/removed-tests.md` · 설계문서 끝에서 main 줄을 먼저 두었는가 · 과제 13 의 쓸기가 과제 3–12 의 단언 · 라벨 · `# Ruling:` · 물기 대조가 기대는 글자를 바꾸지 않았는가 · 과제 4 가 남긴 `test_detect_codex.py` 의 이름(`_mocks` · `CONF` · `TIMEOUT_NAMES`)이 남는 케이스에서 모두 쓰이는가 · 과제 14 Step 10 의 PR 번호 커밋 앞에 main 이 움직였으면 끝 줄 차례가 맞는가.
- **TMPDIR 을 따로 물어라:** 고친 테스트가 기본 값(링크 꼴)과 지휘자 값(메인 레포 안) 둘에서 도는가 — 과제 14 Step 2 의 결과를 근거로. 옛 run_own_tests 를 레포 안 TMPDIR 로 돌린 걸음이 없었는가(K10).
- 계획이 정한 낱말 규칙 · 계획이 쓴 계측기(`bite.py` · `keep.py` · `cleanup-drive.sh`) · 계획이 정한 변이(과제 3 Step 4 · 과제 4 Step 5 · 과제 5 Step 5 · 과제 7 Step 5 · 과제 9 Step 4 · 과제 10 Step 4)는 계획이 정한 것이라고 밝혀 같은 눈으로 보게 한다.

## 테스트할 자리와의 대응

| 설계 「테스트할 자리」 | 이 계획 |
|---|---|
| 한 번 지어 복사하는 준비물 | 해당 없음 — 이 PR 은 준비물 도우미를 바꾸지 않는다 |
| 옮기거나 합친 확인 — 전에 잡던 것을 옮긴 뒤에도 잡는다(보안은 변이 넷 · 양성 대조) | 옮긴 6c-1 · 6c-7 은 과제 3 Step 4 · 과제 5 Step 5 가 전에 잡던 변이를 옮긴 뒤에도 잡는지 본다. 지우며 상대에 기대는 보안 행(6c-6 · 8 · 24)은 받는 쪽에 변이 넷 + 양성 대조, 구조를 고친 「보안처럼」 행(6c-9 · 38)은 고친 확인에 변이 넷 + 양성 대조. 줄인 확인은 「그 밖에 고친 확인」 이라 물기 대조(통째 · 절반)가 실패를 본다 |
