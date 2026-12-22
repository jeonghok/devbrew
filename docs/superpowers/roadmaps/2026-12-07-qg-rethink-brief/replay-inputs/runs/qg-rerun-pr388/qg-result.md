---
session_id: "8f4cb1ba-fbdf-4395-9518-16c6ab5c24d5"
started_at: "2026-12-17T12:08:16Z"
---

# qg result

## 판정

verdict: defect
reasons: [kill-switch]
qg: defect · 막는 지적 7 · 선택 8 · 차등 새 실패 0 · e2e 안 함 · c106d7cd

## 범위

mode: range
status: ok
reason: -
spec: 24e1b9b4b2baa66ca131a973d2fe2f146fe83bd1..c106d7cdce522143c25b5e668e0c9a23c13fd078
start: 24e1b9b4b2baa66ca131a973d2fe2f146fe83bd1
end: c106d7cdce522143c25b5e668e0c9a23c13fd078
end_from: given
end_ref: -
commits: 26
files: 15
head_is_end: yes

## 문서 경로

doc_paths_source: default
doc_paths: README*,CHANGELOG*
bad_patterns: -
excluded: 0
kept_model: 0
self_state: 0

## 생성 파일

generated_excluded: 0
generated_flagged: 0
generated_kept: 0
large_files: 1
too_large: 0
batches: 2
large	docs/superpowers/plans/2026-12-05-test-prune-audit-init.md	79525

## 지적

| 심각도 | 위치 | 내용 | 낸 곳 |
|---|---|---|---|
| IMPORTANT | docs/removed-tests.md:224 | If the warning shown when codex is skipped were reversed to say model diversity is fine, no test would notice, yet the removal log says one would. (The record says `test_skill_codex_gate.py` `test_degrade_advisory_is_loud` now guards the removed notice 「다른 모델의 확인이 없다 · 모델 다양성 없음(degraded)」, but that test only checks that 「모델 다양성」 appears somewhere in the gate block. Mutating SKILL.md (deleting 「이 감사에는 다른 모델의 확인이 없다.」; changing 「모델 다양성 없음(degraded)」 to 「모델 다양성 확보」) failed the old test both times, while the full plugin-audit unittest suite and test_codex_gate_observation.sh pass with this PR. The "second line" verdict is wrong: the check is gone but the record says it is still guarded. (docs/superpowers/specs/2026-11-26-test-prune-design.md AC8)) | code-reviewer, pr-test-analyzer, silent-failure-hunter |
| IMPORTANT | docs/superpowers/plans/2026-12-05-test-prune-audit-init.md:164 | The record says another test still protects the "no second model checked this" warning, but that test would pass even if the warning said the opposite. (R4 names a replacement test that does not guard what was deleted (also line 261, copied to docs/removed-tests.md:224). The deleted assertion pinned 「이 감사에는 다른 모델의 확인이 없다. 모델 다양성 없음(degraded).」; `test_degrade_advisory_is_loud` (plugins/plugin-audit/tests/test_skill_codex_gate.py:56-59) only checks that 「모델 다양성」 appears in the gate block, so dropping the sentence or flipping 「없음」 to 「있음」 at SKILL.md:192 would pass. The loss is not recorded, which the anti-goal 「잃은 줄 모르는 확인」 forbids, and plan Task 6 Step 4 mutates only the shortened assertions, not this receiving test. (docs/superpowers/specs/2026-11-26-test-prune-design.md AC8, G3)) | code-reviewer, silent-failure-hunter |
| IMPORTANT | plugins/plugin-audit/tests/test_detect_codex.py:67 | A dated "who changed this and when" note that this cleanup was meant to remove is still in a file the PR edited. (The plan contradicts itself on history comments, so one was left in: Task 13 (plan line 346) uses the tag in `# 재조준(F1/C1, 2026-08-17):` as its example of history to remove, but Task 4's keep list (plan line 230) covers the same range. The tag was removed, then put back by e48a43fa. This PR edits the file, so §7 and AC11 require the tag to go; unlike test_run_audit_codex_reviewer.py it is not listed under 「미룸」 or in a Ruling. (docs/superpowers/specs/2026-11-26-test-prune-design.md AC11)) | code-reviewer |
| IMPORTANT | plugins/plugin-audit/tests/test_plain_audit_text.py:42 | When the codex check is skipped, the message could wrongly say another model did review the work, and no test would notice. (The assertion for 「이 감사에는 다른 모델의 확인이 없다. 모델 다양성 없음(degraded).」 was deleted as "covered by another test" (cause: plan :164 R4 and :261; record docs/removed-tests.md:224), but the named receiver `test_degrade_advisory_is_loud` only checks that 「모델 다양성」 appears in the block. Three changes to SKILL.md:192 (「모델 다양성 있음(ok)」, the other-model sentence removed, 「이 감사는 다른 모델이 확인했다. 모델 다양성 확보」) failed the old tests and passed the new ones. No other test checks this line, so the record names a protector that does not protect it (anti-goal 「잃은 줄 모르는 확인」, §7). (docs/superpowers/specs/2026-11-26-test-prune-design.md AC8)) | pr-test-analyzer |
| IMPORTANT | plugins/project-init/tests/test_command_contract.py:311 | If the migration instructions stopped telling the tool to carry over existing git rules, the test that used to catch it no longer would. (The old assertion checked 「`## Git Workflow` 섹션과 `## Project Charter` 섹션(있으면, 관리 섹션이다) 추출」; the new one checks only 「Charter` 섹션(있으면, 관리 섹션이다) 추출」. Removing 「`## Git Workflow` 섹션과」 from S2a (a) in SKILL.md failed the old test, while the project-init and plugin-audit suites and test_ask_recommendation.sh all pass with this PR. S2a (c) then replaces CLAUDE.md with a one-line pointer, so this extraction step is what saves the existing git rules; step (b) mentions moving them only for the "keep git rules" choice. The loss is not in docs/removed-tests.md, the deferral table or the rulings. (docs/superpowers/specs/2026-11-26-test-prune-design.md Anti-goals, §3 「잃는 확인」)) | code-reviewer, pr-test-analyzer, silent-failure-hunter |
| IMPORTANT | plugins/project-init/tests/test_command_contract.py:350 | 기존 규칙 절을 옮길지 정하는 조건에서 「어느 파일에 없을 때」인지를 시험이 더는 확인하지 않아, 그 말이 빠지거나 바뀌어도 시험이 통과한다. (S4 이전 조건의 단언이 「AGENTS.md 에 `## Project Charter` 가 없으면 …」에서 「`## Project Charter` 가 없으면 …」으로 줄어, 어느 파일에 없을 때인지를 정하는 「AGENTS.md 에」가 빠졌다. 341행의 `## Git Workflow` 조건도 같다(옛 글자 「S4 (i) 는 AGENTS.md 에 `## Git Workflow` 가 없으면」). 코드를 읽어 보면, SKILL.md:238 의 「단 AGENTS.md 에」나 :74 의 「S4 (i) 는 AGENTS.md 에」를 지우거나 CLAUDE.md 로 바꾸면 옛 단언은 실패하고 새 단언은 통과한다(실행해 보지는 않았다). 이 조건은 CLAUDE.md 를 포인터로 바꾸기 전에 절을 옮길지를 정한다. 이 PR 의 판정 13 은 옛 핀이 잡던 「자리」를 잃으면 되살린다고 했고, 같은 꼴인 343행은 「AGENTS.md 에」를 남겼다. 손실은 지운 기록에도 계획에도 없다. (docs/superpowers/specs/2026-11-26-test-prune-design.md Anti-goals 「잃은 줄 모르는 확인」)) | code-recritic |
| IMPORTANT | plugins/project-init/tests/test_command_contract.py:362 | The same shortening dropped the subject 「CLAUDE.md 의 관리 절은」 from the kept-CLAUDE.md report assertion. Changing it to 「AGENTS.md 의 관리 절은」 passes now and failed before. The loss is not recorded, and the run's Ruling 13 says lost objects must be restored. (docs/superpowers/specs/2026-11-26-test-prune-design.md AC8) | pr-test-analyzer |
| SUGGESTION | docs/removed-tests.md:233 | The note about what is no longer tested can be read as saying it is still tested. (The 「지금 지키는 것」 field (same wording in the plan, :173 R13) names `test_next_action_names_each_rule_state`, then lists the action itself, the `origin/HEAD` sentence and others, with 「없음 — 받아들임」 only at the very end, so it reads as if that test protects the list. Removing 「커밋해 원격 기본 브랜치에 머지하고 받아 와라(`git fetch`)」 passes every test run. The loss was approved; only the wording misleads.) | pr-test-analyzer |
| SUGGESTION | docs/superpowers/plans/2026-12-05-test-prune-audit-init.md:153 | Lines 153 and 232 list `shared/tests/test_codex_copies_agree.sh`, which does not exist. The real file is `plugins/quality-gates/tests/test_codex_copies_agree.sh`. Ruling 4 in the design doc notes the typo, but the plan was not corrected. | code-reviewer, pr-test-analyzer, silent-failure-hunter |
| SUGGESTION | docs/superpowers/plans/2026-12-05-test-prune-audit-init.md:384 | The final-review checklist cites 「과제 4 Step 5」 for the planned mutations, but Step 5 is the record and commit step. The security mutations are in Step 6, as the AC7 row on line 67 correctly says. | code-reviewer |
| SUGGESTION | plugins/plugin-audit/tests/test_detect_codex.py:67 | `# 재조준(F1/C1, 2026-08-17):` is the plan's own Task 13 example of what to remove for AC11; the sweep removed it and e48a43fa put it back because the line was on the keep list. The same kind of leftover in test_run_audit_codex_reviewer.py got a deferral row, but this one did not. test_skill_orchestration.py:34 also still has `(codex re-verify)`, although the PR removed that tag from the sibling `H R4` comment. | code-reviewer, pr-test-analyzer, silent-failure-hunter |
| SUGGESTION | plugins/plugin-audit/tests/test_plain_audit_text.py:41 | The skip notice could show a blank reason and no test would fail. (The assertion now stops at `reason: ${skip_reason`, so `:-unknown` can be removed without any test failing (confirmed by mutation). If the detector ever gives no reason, the notice would read "(reason: )". The approved table chose this shorter text.) | silent-failure-hunter |
| SUGGESTION (lowered) | plugins/plugin-audit/tests/test_plain_audit_text.py:136 | 자동으로 채운 답에 붙는 「검증 안 됨」 표시가 사라져도 테스트가 통과하고, 그 확인을 뺐다는 기록도 없다. (빈칸 채움 사유를 「(backfilled」까지만 물어 「— 검증 안 됨」 꼬리를 지키는 확인이 사라졌다(같은 꼴 164, 166). `assemble-audit-data.py`에서 그 꼬리 두 곳을 지우면 옛 테스트 둘이 실패하고 새 테스트는 모두 통과한다. 계획 264행은 이 손실을 알고 받아들였다고 적었지만 docs/removed-tests.md에는 줄이 없다. (docs/superpowers/specs/2026-11-26-test-prune-design.md AC8)) | pr-test-analyzer, silent-failure-hunter |
| SUGGESTION | plugins/project-init/tests/test_command_contract.py:443 | 권하는 병합 방식의 장단점 설명이 바뀌어도 테스트가 모르고, 그렇게 정했다는 기록도 없다. (Squash merge의 얻음 · 내줌 글자를 더는 물지 않는다. 설명 개수는 test_ask_recommendation.sh가 잡지만 내용 변경은 잡지 못하고, 이 손실의 기록도 없다.) | pr-test-analyzer |
| SUGGESTION | plugins/project-init/tests/test_plain_init_text.py:31 | 보고 첫 줄의 뜻이 달라져도 낱말 둘만 있으면 통과한다. (첫 줄 등호를 낱말 둘로 나눠(31-32행), 첫 줄을 「… 전략 파일을 하나도 쓰지 않고 초기화했다.」로 바꿔도 통과한다.) | pr-test-analyzer |


## 낮춘 지적

| 번호 | 위치 | 원래 심각도 | 내용 | 낮춘 이유 |
|---|---|---|---|---|
| L1 | plugins/plugin-audit/tests/test_plain_audit_text.py:136 | IMPORTANT | 자동으로 채운 답에 붙는 「검증 안 됨」 표시가 사라져도 테스트가 통과하고, 그 확인을 뺐다는 기록도 없다. (빈칸 채움 사유를 「(backfilled」까지만 물어 「— 검증 안 됨」 꼬리를 지키는 확인이 사라졌다(같은 꼴 164, 166). `assemble-audit-data.py`에서 그 꼬리 두 곳을 지우면 옛 테스트 둘이 실패하고 새 테스트는 모두 통과한다. 계획 264행은 이 손실을 알고 받아들였다고 적었지만 docs/removed-tests.md에는 줄이 없다. (docs/superpowers/specs/2026-11-26-test-prune-design.md AC8)) | 빈칸 채움 사유의 「검증 안 됨」 꼬리를 더는 시험하지 않는 것은 맞지만, 모르고 잃은 확인은 아니다. 계획 264행이 「:135 의 「검증 안 됨」 꼬리 차이는 표가 리뷰 몫으로 받아들였다」고 적었다. 설계문서 §7 도 「확인을 옮긴 합치기와 줄이기는 남기지 않는다」고 해서, 글자를 줄인 이 단언에 지운 기록 줄이 없는 것은 요구 위반이 아니다. |


## 고칠 목록

### 막는 지적

- IMPORTANT docs/removed-tests.md:224 — If the warning shown when codex is skipped were reversed to say model diversity is fine, no test would notice, yet the removal log says one would. (The record says `test_skill_codex_gate.py` `test_degrade_advisory_is_loud` now guards the removed notice 「다른 모델의 확인이 없다 · 모델 다양성 없음(degraded)」, but that test only checks that 「모델 다양성」 appears somewhere in the gate block. Mutating SKILL.md (deleting 「이 감사에는 다른 모델의 확인이 없다.」; changing 「모델 다양성 없음(degraded)」 to 「모델 다양성 확보」) failed the old test both times, while the full plugin-audit unittest suite and test_codex_gate_observation.sh pass with this PR. The "second line" verdict is wrong: the check is gone but the record says it is still guarded. (docs/superpowers/specs/2026-11-26-test-prune-design.md AC8)) · 고칠 방법: Add `self.assertIn("다른 모델의 확인이 없다", block)` and `self.assertIn("모델 다양성 없음(degraded)", block)` to `test_codex_skip_line_is_plain_and_keeps_reason_token`, then drop line 224 from the record. If the loss is intended, change "지금 지키는 것" to say only the word 「모델 다양성」 is guarded and the rest is 「없음 — 받아들임」, and get that verdict change approved.
- IMPORTANT docs/superpowers/plans/2026-12-05-test-prune-audit-init.md:164 — The record says another test still protects the "no second model checked this" warning, but that test would pass even if the warning said the opposite. (R4 names a replacement test that does not guard what was deleted (also line 261, copied to docs/removed-tests.md:224). The deleted assertion pinned 「이 감사에는 다른 모델의 확인이 없다. 모델 다양성 없음(degraded).」; `test_degrade_advisory_is_loud` (plugins/plugin-audit/tests/test_skill_codex_gate.py:56-59) only checks that 「모델 다양성」 appears in the gate block, so dropping the sentence or flipping 「없음」 to 「있음」 at SKILL.md:192 would pass. The loss is not recorded, which the anti-goal 「잃은 줄 모르는 확인」 forbids, and plan Task 6 Step 4 mutates only the shortened assertions, not this receiving test. (docs/superpowers/specs/2026-11-26-test-prune-design.md AC8, G3)) · 고칠 방법: Restore two short assertions on `block` (`다른 모델의 확인이 없다`, `모델 다양성 없음(degraded)`) in `test_codex_skip_line_is_plain_and_keeps_reason_token`, then remove R4 and the line at docs/removed-tests.md:224. If the loss is intended, change "지금 지키는 것" to say only the words 「모델 다양성」 are guarded and the rest is 「없음 — 받아들임」, and get that approved.
- IMPORTANT plugins/plugin-audit/tests/test_detect_codex.py:67 — A dated "who changed this and when" note that this cleanup was meant to remove is still in a file the PR edited. (The plan contradicts itself on history comments, so one was left in: Task 13 (plan line 346) uses the tag in `# 재조준(F1/C1, 2026-08-17):` as its example of history to remove, but Task 4's keep list (plan line 230) covers the same range. The tag was removed, then put back by e48a43fa. This PR edits the file, so §7 and AC11 require the tag to go; unlike test_run_audit_codex_reviewer.py it is not listed under 「미룸」 or in a Ruling. (docs/superpowers/specs/2026-11-26-test-prune-design.md AC11)) · 고칠 방법: Change the start of the comment to `# PROBE 는 정본을 가리키는 심볼릭 링크라 …` and keep the sentences explaining why the conf file is read. In the plan, limit the Task 4 keep list to assertion lines so it no longer overrides Task 13.
- IMPORTANT plugins/plugin-audit/tests/test_plain_audit_text.py:42 — When the codex check is skipped, the message could wrongly say another model did review the work, and no test would notice. (The assertion for 「이 감사에는 다른 모델의 확인이 없다. 모델 다양성 없음(degraded).」 was deleted as "covered by another test" (cause: plan :164 R4 and :261; record docs/removed-tests.md:224), but the named receiver `test_degrade_advisory_is_loud` only checks that 「모델 다양성」 appears in the block. Three changes to SKILL.md:192 (「모델 다양성 있음(ok)」, the other-model sentence removed, 「이 감사는 다른 모델이 확인했다. 모델 다양성 확보」) failed the old tests and passed the new ones. No other test checks this line, so the record names a protector that does not protect it (anti-goal 「잃은 줄 모르는 확인」, §7). (docs/superpowers/specs/2026-11-26-test-prune-design.md AC8)) · 고칠 방법: Add `self.assertIn("다른 모델의 확인이 없다", block)` and `self.assertIn("모델 다양성 없음(degraded)", block)` back to this test, then drop the removed-tests.md:224 line and plan row R4. Alternatively, tighten `test_degrade_advisory_is_loud` to check both phrases and keep the record.
- IMPORTANT plugins/project-init/tests/test_command_contract.py:311 — If the migration instructions stopped telling the tool to carry over existing git rules, the test that used to catch it no longer would. (The old assertion checked 「`## Git Workflow` 섹션과 `## Project Charter` 섹션(있으면, 관리 섹션이다) 추출」; the new one checks only 「Charter` 섹션(있으면, 관리 섹션이다) 추출」. Removing 「`## Git Workflow` 섹션과」 from S2a (a) in SKILL.md failed the old test, while the project-init and plugin-audit suites and test_ask_recommendation.sh all pass with this PR. S2a (c) then replaces CLAUDE.md with a one-line pointer, so this extraction step is what saves the existing git rules; step (b) mentions moving them only for the "keep git rules" choice. The loss is not in docs/removed-tests.md, the deferral table or the rulings. (docs/superpowers/specs/2026-11-26-test-prune-design.md Anti-goals, §3 「잃는 확인」)) · 고칠 방법: Keep the object in the fragment: `self.assertIn("`## Git Workflow` 섹션과 `## Project Charter` 섹션(있으면, 관리 섹션이다) 추출", s2)`.
- IMPORTANT plugins/project-init/tests/test_command_contract.py:350 — 기존 규칙 절을 옮길지 정하는 조건에서 「어느 파일에 없을 때」인지를 시험이 더는 확인하지 않아, 그 말이 빠지거나 바뀌어도 시험이 통과한다. (S4 이전 조건의 단언이 「AGENTS.md 에 `## Project Charter` 가 없으면 …」에서 「`## Project Charter` 가 없으면 …」으로 줄어, 어느 파일에 없을 때인지를 정하는 「AGENTS.md 에」가 빠졌다. 341행의 `## Git Workflow` 조건도 같다(옛 글자 「S4 (i) 는 AGENTS.md 에 `## Git Workflow` 가 없으면」). 코드를 읽어 보면, SKILL.md:238 의 「단 AGENTS.md 에」나 :74 의 「S4 (i) 는 AGENTS.md 에」를 지우거나 CLAUDE.md 로 바꾸면 옛 단언은 실패하고 새 단언은 통과한다(실행해 보지는 않았다). 이 조건은 CLAUDE.md 를 포인터로 바꾸기 전에 절을 옮길지를 정한다. 이 PR 의 판정 13 은 옛 핀이 잡던 「자리」를 잃으면 되살린다고 했고, 같은 꼴인 343행은 「AGENTS.md 에」를 남겼다. 손실은 지운 기록에도 계획에도 없다. (docs/superpowers/specs/2026-11-26-test-prune-design.md Anti-goals 「잃은 줄 모르는 확인」)) · 고칠 방법: 350행을 「AGENTS.md 에 `## Project Charter` 가 없으면 CLAUDE.md 의 `## Project Charter` 는 git 규칙 선택과 상관없이 이전한다」로, 341행을 「AGENTS.md 에 `## Git Workflow` 가 없으면 CLAUDE.md 의 그 절을 새 template 없이 AGENTS.md 로 옮기며」로 늘린다. 같은 식으로 자리가 빠진 369 · 379 · 400행도 함께 본다.
- IMPORTANT plugins/project-init/tests/test_command_contract.py:362 — The same shortening dropped the subject 「CLAUDE.md 의 관리 절은」 from the kept-CLAUDE.md report assertion. Changing it to 「AGENTS.md 의 관리 절은」 passes now and failed before. The loss is not recorded, and the run's Ruling 13 says lost objects must be restored. (docs/superpowers/specs/2026-11-26-test-prune-design.md AC8) · 고칠 방법: Restore the subject: 「CLAUDE.md 의 관리 절은 갱신하지 않았다 — AGENTS.md 와 다를 수 있다」.

### 제안

- SUGGESTION docs/removed-tests.md:233 — The note about what is no longer tested can be read as saying it is still tested. (The 「지금 지키는 것」 field (same wording in the plan, :173 R13) names `test_next_action_names_each_rule_state`, then lists the action itself, the `origin/HEAD` sentence and others, with 「없음 — 받아들임」 only at the very end, so it reads as if that test protects the list. Removing 「커밋해 원격 기본 브랜치에 머지하고 받아 와라(`git fetch`)」 passes every test run. The loss was approved; only the wording misleads.) · 고칠 방법: Split the field into 「지키는 것: 규칙 파일의 세 상태 구분 · 맨 끝 줄 자리」 and 「지키는 곳 없음 — 받아들임: 할 일 자체 · …」.
- SUGGESTION docs/superpowers/plans/2026-12-05-test-prune-audit-init.md:153 — Lines 153 and 232 list `shared/tests/test_codex_copies_agree.sh`, which does not exist. The real file is `plugins/quality-gates/tests/test_codex_copies_agree.sh`. Ruling 4 in the design doc notes the typo, but the plan was not corrected. · 고칠 방법: Correct the path in both places.
- SUGGESTION docs/superpowers/plans/2026-12-05-test-prune-audit-init.md:384 — The final-review checklist cites 「과제 4 Step 5」 for the planned mutations, but Step 5 is the record and commit step. The security mutations are in Step 6, as the AC7 row on line 67 correctly says. · 고칠 방법: Change it to 「과제 4 Step 6」.
- SUGGESTION plugins/plugin-audit/tests/test_detect_codex.py:67 — `# 재조준(F1/C1, 2026-08-17):` is the plan's own Task 13 example of what to remove for AC11; the sweep removed it and e48a43fa put it back because the line was on the keep list. The same kind of leftover in test_run_audit_codex_reviewer.py got a deferral row, but this one did not. test_skill_orchestration.py:34 also still has `(codex re-verify)`, although the PR removed that tag from the sibling `H R4` comment. · 고칠 방법: Remove the date and tags but keep the explanation, or add a deferral row as was done for the sibling file.
- SUGGESTION plugins/plugin-audit/tests/test_plain_audit_text.py:41 — The skip notice could show a blank reason and no test would fail. (The assertion now stops at `reason: ${skip_reason`, so `:-unknown` can be removed without any test failing (confirmed by mutation). If the detector ever gives no reason, the notice would read "(reason: )". The approved table chose this shorter text.) · 고칠 방법: Use `self.assertIn("reason: ${skip_reason:-unknown}", block)`.
- SUGGESTION (lowered) plugins/plugin-audit/tests/test_plain_audit_text.py:136 — 자동으로 채운 답에 붙는 「검증 안 됨」 표시가 사라져도 테스트가 통과하고, 그 확인을 뺐다는 기록도 없다. (빈칸 채움 사유를 「(backfilled」까지만 물어 「— 검증 안 됨」 꼬리를 지키는 확인이 사라졌다(같은 꼴 164, 166). `assemble-audit-data.py`에서 그 꼬리 두 곳을 지우면 옛 테스트 둘이 실패하고 새 테스트는 모두 통과한다. 계획 264행은 이 손실을 알고 받아들였다고 적었지만 docs/removed-tests.md에는 줄이 없다. (docs/superpowers/specs/2026-11-26-test-prune-design.md AC8)) · 고칠 방법: 136 · 164 · 166행의 조각을 「(backfilled — 검증 안 됨」까지 늘린다. 손실을 받아들인다면 기록에 「없음 — 받아들임」으로 한 줄을 더한다.
- SUGGESTION plugins/project-init/tests/test_command_contract.py:443 — 권하는 병합 방식의 장단점 설명이 바뀌어도 테스트가 모르고, 그렇게 정했다는 기록도 없다. (Squash merge의 얻음 · 내줌 글자를 더는 물지 않는다. 설명 개수는 test_ask_recommendation.sh가 잡지만 내용 변경은 잡지 못하고, 이 손실의 기록도 없다.) · 고칠 방법: docs/removed-tests.md에 한 줄을 더한다. 글자 단언은 되살릴 필요가 없다.
- SUGGESTION plugins/project-init/tests/test_plain_init_text.py:31 — 보고 첫 줄의 뜻이 달라져도 낱말 둘만 있으면 통과한다. (첫 줄 등호를 낱말 둘로 나눠(31-32행), 첫 줄을 「… 전략 파일을 하나도 쓰지 않고 초기화했다.」로 바꿔도 통과한다.) · 고칠 방법: 「전략으로 git workflow 를 초기화했다」를 한 조각으로 문다.

### 차등 회귀

(없음)

## 차등 테스트

(이번 실행에 차등 출력 없음)

## 게시

게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다(범위에는 열린 PR 이 없다)
