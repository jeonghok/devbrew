REVIEW.md was not followed, because git doesn't know origin's default branch in this checkout. To record it, run `git remote set-head origin --auto` in your own terminal.

```json
[
  {
    "file": "plugins/plugin-audit/tests/test_plain_audit_text.py",
    "line": 41,
    "summary": "The codex-skipped notice can lose or reverse its \"no other model checked this, degraded\" disclosure and every test stays green. The PR dropped the assertion on that sentence, and docs/removed-tests.md:224 says test_skill_codex_gate.py `test_degrade_advisory_is_loud` still guards it, but that test only looks for the two words 「모델 다양성」. Fix: assert 「다른 모델의 확인이 없다」 and 「모델 다양성 없음(degraded)」 in the gate block (here or in the receiving test), or correct the ledger line to 「없음 — 받아들임」 for that part.",
    "failure_scenario": "Someone edits the SKILL.md gate echo to 「… 건너뛰었다 (reason: …) — 모델 다양성 확인됨」. The old assertIn failed on this. Now `reason: ${skip_reason`, 「codex 독립 감사를 건너뛰었다」 and 「모델 다양성」 all still match, so the suite passes while users are told the opposite of the truth.",
    "severity": "important"
  },
  {
    "file": "plugins/plugin-audit/tests/test_plain_audit_text.py",
    "line": 136,
    "summary": "Backfilled open-question answers can lose their 「검증 안 됨」 (unverified) marker without any test failing. The exact-match checks became prefix checks that stop at 「(backfilled」, here for OQ1 and at lines 165–166 for D4 and OQ2. No other test asserts the marker in assemble output, and the dropped check is not in docs/removed-tests.md. Fix: match through 「backfilled — 검증 안 됨)」 for the OQ and unchosen-axis reasons, or record the loss in the ledger.",
    "failure_scenario": "assemble-audit-data.py changes the OQ reason to 「축 감사가 끝나지 않아 빈칸을 채웠다(backfilled)」. An OQ entry has `answer: None` and no verdict field; the code comment there says the reason text is the only place the unverified state is shown. The report stops saying the question was never verified, and the tests pass.",
    "severity": "important"
  },
  {
    "file": "plugins/project-init/tests/test_command_contract.py",
    "line": 311,
    "summary": "The S2a migration check no longer verifies that the user's `## Git Workflow` section is extracted from CLAUDE.md. The pin was cut from 「`## Git Workflow` 섹션과 `## Project Charter` 섹션(…) 추출」 to 「Charter` 섹션(…) 추출」. No other test pins the Git Workflow half of step (a), and the loss is not recorded. Fix: restore the 「`## Git Workflow` 섹션과」 part of the literal.",
    "failure_scenario": "An edit to the SKILL.md S2 row drops 「`## Git Workflow` 섹션과」 from step (a). The old assertion failed; the new one passes. The model can then replace CLAUDE.md with `@AGENTS.md` without having extracted the existing git rules, so the user's section may be lost.",
    "severity": "important"
  },
  {
    "file": "plugins/plugin-audit/tests/test_audit_sandbox_mutation_guard.sh",
    "line": 330,
    "summary": "When `create-sandbox` fails in the C-A(iii-tilde) case, the test leaves its temp repo behind and runs on with an empty `$SANDBOX`. `cleanup_sandbox` returns early on an empty path, and this case has no `rm -rf \"$R\"` fallback like the one at line 207. The PR lists the leak as deferred, but the new MADE_LIST makes it easy to fix. Fix: call `sandbox_ok \"$OUT\"` after line 321, and have the EXIT trap remove every repo listed in MADE_LIST before deleting the list.",
    "failure_scenario": "Run the file with the runtime-sandbox kill switch set, or with `git worktree add` failing in this case. SANDBOX is empty, so line 323 tries to write `/backdoor.js` at the filesystem root (it succeeds when run as root in a container), and the `$R` repo stays in the temp dir.",
    "severity": "pre_existing"
  },
  {
    "file": "plugins/plugin-audit/tests/test_run_own_tests.py",
    "line": 124,
    "summary": "`test_default_helper_is_the_sibling_script_not_cwd` fails for anyone who has the sandbox kill switch exported. The new `env` copies all of `os.environ` and adds only the git ceiling, while `_real_helper_run` in the same file strips both switch names. Fix: build `env` without NEW_SWITCH and LEGACY_SWITCH, and also drop GIT_DIR and GIT_WORK_TREE so the ceiling cannot be bypassed.",
    "failure_scenario": "With `DEVBREW_PLUGIN_AUDIT_DISABLE_RUNTIME_SANDBOX=1` in the shell, create-sandbox exits 3 and `why` is 「sandbox kill-switch (…)」. `assertIn(\"sandbox 생성 실패\", why)` then fails although the code is correct.",
    "severity": "pre_existing"
  },
  {
    "file": "plugins/plugin-audit/tests/test_audit_sandbox_create.sh",
    "line": 125,
    "summary": "The kill-switch test says no sandbox folder is created, but it looks in the old location `.claude/plugin-audit`. Sandboxes now go under `.claude/worktrees`, so this check can never fail. The PR removed the matching checks from test_run_own_tests.py for the same reason and now names this `kill_case` as the guard; its worktree count sees a registered worktree but not a leftover folder. Fix: check that `$r/.claude/worktrees` does not exist.",
    "failure_scenario": "The kill-switch exit in audit-sandbox.sh is moved below `mkdir -p \"$parent\"` (line 129). With the switch on, `.claude/worktrees/` is created in the user's repo. `kill_case` still sees exit 3, no `.claude/plugin-audit` and one worktree, so every assertion passes.",
    "severity": "pre_existing"
  },
  {
    "file": "plugins/project-init/tests/test_command_contract.py",
    "line": 290,
    "summary": "Step 1 of the skill refers to a 4e rule by its quoted name, and the tests no longer notice if that name disappears. The 4e pin lost its opening words 「갱신할 헌장 절이 쓸」, while line 283 still pins the reference 「갱신할 헌장 절이 쓸 파일에 없으면」 in the detection section. Fix: keep the full condition 「갱신할 헌장 절이 쓸 파일에 없으면 C-S1 처럼」 in the 4e assertion.",
    "failure_scenario": "4e is reworded to 「헌장 절이 그 파일에 없으면 C-S1 처럼 그 파일에 `## Project Charter` 섹션을 새로 더한다」. Both assertions still pass, but the detection step now points the model to a rule name that does not exist in 4e.",
    "severity": "nit"
  },
  {
    "file": "plugins/plugin-audit/tests/test_plain_audit_text.py",
    "line": 60,
    "summary": "The final-report test no longer checks that the path shown to the user is the report's. The pin 「리포트 (`$RUN_DIR/audit.md`)의 절대경로를 보인다」 was replaced by a bare `audit.md`, and the order check at line 59 only needs 「절대경로를 보인다」 to appear somewhere in step 8. No other test ties the two together. Fix: assert 「audit.md`)의 절대경로를 보인다」.",
    "failure_scenario": "Step 8 is edited to 「데이터(`$RUN_DIR/audit-data.json`)의 절대경로를 보인다 … 리포트(`$RUN_DIR/audit.md`) 경로는 물을 때만」. Both loose checks still match, so the suite passes while the skill hands users the raw JSON path instead of the report.",
    "severity": "nit"
  },
  {
    "file": "plugins/project-init/tests/test_branch_prefix_templates.py",
    "line": 174,
    "summary": "The branch-strategy templates can reverse what they say about branches the user moved onto, and this test still passes. The full clause 「그 브랜치로 옮겨 간 경우다」 was cut to the two words 「옮겨 간」, which carry neither the object nor whether the case is checked. Fix: assert 「그 브랜치로 옮겨 간 경우다」.",
    "failure_scenario": "A template is changed to 「그 이름이 명령에 드러나거나 할 때다. 그 브랜치로 옮겨 간 경우는 뺀다」. The line 173 pin, 「옮겨 간」 and the three forbidden phrases all still pass. Projects then get a rule file saying the hook skips branches it does check.",
    "severity": "nit"
  },
  {
    "file": "plugins/project-init/tests/test_plain_init_text.py",
    "line": 34,
    "summary": "`test_last_line_is_one_next_action` no longer checks the last line. After the sentence match was removed, it only counts that one 「> 다음 할 일:」 line exists anywhere in the report block. The position is now checked only by `test_next_action_names_each_rule_state`. Fix: assert `self.block[-1].startswith(\"> 다음 할 일:\")` here too, or rename the test to say it checks for a single next-action line.",
    "failure_scenario": "The next-action line is moved to the middle of the report block. The test named for the last line passes, and the failure shows up under a test about rule states, which misleads whoever is debugging.",
    "severity": "nit"
  },
  {
    "file": "plugins/plugin-audit/tests/audit-workflow.test.mjs",
    "line": 731,
    "summary": "Adding or removing an audit axis now fails a test named for the axis-3 switch question, with a message that reads like a disclaimer. The whole-file AXES count was put inside the axis-3 test. CLAUDE.md says to follow docs/testing.md (「테스트를 쓰거나 고치거나 지우기 전에 docs/testing.md 를 따른다」), which says 「한 케이스가 한 동작이다」. Fix: move the count into its own test, for example 'AXES has exactly six elements', with a message saying what to update.",
    "failure_scenario": "Breaks the root CLAUDE.md 테스트 기준 rule through docs/testing.md 「한 케이스가 한 동작이다」. A developer adds a seventh axis and sees 'axis 3 question asks for the per-feature switch, not the hook kill switch' fail with 'adding or removing an axis is not this test', which points away from the cause.",
    "severity": "nit"
  },
  {
    "file": "plugins/plugin-audit/tests/test_skill_orchestration.py",
    "line": 102,
    "summary": "The new `# Ruling:` comments cite a table that a reader of the repo cannot open. They say 「표 「잃는 확인 없음」 이 서지 않아 옛 글자를 둔다」, but that approval table lives in the conductor's untracked state folder. The same comment is at lines 105, 130 and 132, and at test_plain_audit_text.py:62. Fix: say what the literal protects, for example 「행위자 · 동사를 함께 물어야 해서 문장을 통째로 둔다」, or cite the tracked design doc section.",
    "failure_scenario": "A later maintainer wants to shorten one of these literals, finds no such table in the repo, and cannot tell which meaning the long text protects. They either leave it forever or cut the part that mattered.",
    "severity": "nit"
  },
  {
    "file": "docs/removed-tests.md",
    "line": 233,
    "summary": "This ledger row reads as if `test_next_action_names_each_rule_state` still guards the next-action text, which it does not. The \"now guarded by\" field names that test, then lists four phrases joined by 「·」, and only the very end says 「없음 — 받아들임」. Line 232 mixes guarded and unguarded items the same way. Fix: split the field into 「지키는 것: …」 and 「없음 — 받아들임: …」.",
    "failure_scenario": "The 「커밋해 원격 기본 브랜치에 머지하고 받아 와라(`git fetch`)」 instruction is dropped from the report and someone checks this ledger, as docs/testing.md tells them to. They read that the named test covers it and look for a broken test, when nothing has covered it since this PR.",
    "severity": "nit"
  },
  {
    "file": "plugins/plugin-audit/tests/test_run_audit_codex_reviewer.py",
    "line": 67,
    "summary": "The rewritten comment says the sibling `run()` in test_detect_codex.py already replaces PATH, but it does so only when the caller passes `path_dirs`. `test_3_kill_switch` calls it without that argument and inherits the real PATH. Fix: say 「`path_dirs` 를 주면 PATH 를 교체한다」, or make `run()` always replace PATH.",
    "failure_scenario": "Someone trusts the comment and adds a case using `run({...})` without `path_dirs`. The detector then finds the codex installed on that machine, so the result depends on the developer's install instead of the mock.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/specs/2026-11-26-test-prune-design.md",
    "line": 745,
    "summary": "The design doc gains a new `## 구현 대조 — …audit-init.md` section, but its `## 목차` was not updated. The contents list stops at 「지휘 기록」, so this section, 「판정」 and the earlier 「구현 대조」 sections cannot be reached from it. Root CLAUDE.md (Doc Conventions) says 「섹션 추가/이름 변경/삭제 시 같은 commit에서 TOC도 동기화」. Fix: add 「판정」 and 「구현 대조」 links to the contents list.",
    "failure_scenario": "Breaks the root CLAUDE.md rule 「섹션 추가/이름 변경/삭제 시 같은 commit에서 TOC도 동기화 (drift 시 cite-by-anchor 깨짐)」. A reader using the contents list of this 740+ line document does not find the implementation check for this PR.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/specs/2026-11-26-test-prune-design.md",
    "line": 706,
    "summary": "Ruling 13 sends the reader to a section that does not exist in this document. It ends with 「위 「먼저 볼 것」 1」, which was copied from the implementer's result file; the phrase appears nowhere else in the design doc. Fix: replace the pointer with the fact itself, or point to the 「구현 대조」 entry that describes the two 6c-31 lines.",
    "failure_scenario": "Someone checking why the 6c-31 assertions kept their old text follows 「위 「먼저 볼 것」 1」 and finds nothing, so the reason for departing from the user's B10 answer cannot be traced from that line.",
    "severity": "nit"
  }
]
```