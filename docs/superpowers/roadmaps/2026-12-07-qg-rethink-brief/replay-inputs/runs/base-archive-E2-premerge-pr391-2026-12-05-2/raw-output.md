```json
[
  {
    "file": "plugins/quality-gates/skills/quality-pipeline/SKILL.md",
    "line": 798,
    "summary": "The AskUserQuestion templates now show options with no `description`, and nothing beside them tells the model to write one. As I know the tool's schema, `description` is required on every option, so a call copied from the template is rejected. Here `{label: \"그대로 둔다\"}` sits next to options that do have a description. The same shape is in spec-distill `context-build/references/finishing.md` (split decision, B-0, B-1, B-2), `references/redecompose.md`, `references/trivia-escape.md` and the `intent-sync/SKILL.md` worktree question. Fix: keep a placeholder such as `description: \"<지금 상황으로 쓴 설명>\"`, after confirming the field is required in the tool schema.",
    "failure_scenario": "A qg run has lowered findings and reaches step 4.5. The model sends the template as written with `{label: \"그대로 둔다\"}`. The tool call fails input validation, and the gate question does not appear until the model works out the missing field and retries.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/context-build/references/finishing.md",
    "line": 104,
    "summary": "The secret check no longer warns what happens if the user wrongly picks 「비밀값이 아니다 — 그대로 싣는다」. The deleted description said a real secret would be committed into the brief and its copy, and no remaining sentence at this question says so. The design (§2) keeps a notice sentence where a choice is irreversible, and the plan's own table calls this choice irreversible because the value stays in git history. Fix: add a sentence like the other notice sites, e.g. 「「비밀값이 아니다 — 그대로 싣는다」의 설명에는 그 값이 결과물과 사본에 그대로 커밋된다는 사실을 싣는다」.",
    "failure_scenario": "The framing record contains a real token. The question lists three labels and recommends redaction without giving a reason. The user thinks the match is a false positive and picks 「그대로 싣는다」. The token is copied into the brief and committed, and the user was never told that would happen.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/context-build/references/steelman.md",
    "line": 92,
    "summary": "The new steelman wording can promise a follow-up question that never comes. It tells the model, for any option whose dropped premise is missing from the builder output, to write that it will ask after the choice. Step 4 in the same file only asks afterwards for 보완(refined), not for 전환, 유지 or 보류. Fix: limit the 「고른 뒤에 묻는다」 sentence to 「보완」, and for the other options say the premise is not stated in the builder output.",
    "failure_scenario": "The builder recommends kept and names no premise that switching would drop. The 「전환」 description then says the dropped premise will be asked after choosing. The user picks 「전환」 expecting to specify it, and Step 4 records the original direction as rejected without asking anything.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/skills/spec-review/SKILL.md",
    "line": 276,
    "summary": "The question shown when another session is already reviewing the document no longer says what taking over does to that session. The deleted description said 「이어 씀」 takes over the other session's review record if it is still running. Now only 「「그만둠」을 권한다」 remains, with no reason. The same loss is in `intent-sync/SKILL.md` line 529 and `reviewing-brief/SKILL.md` line 157. Fix: add one procedure sentence saying that after 「이어 씀」 the other session's ledger writes stop.",
    "failure_scenario": "Session A is in the middle of a review round. In session B the user sees 「그만둠」 and 「이어 씀 — 표지를 내 것으로 바꾼다」 and picks the second without knowing A is affected. A's next ledger write fails the marker check and its review stops part way.",
    "severity": "nit"
  },
  {
    "file": "shared/docreview/scripts/docreview_ask.py",
    "line": 48,
    "summary": "At the review cap, the question material no longer says that the last edits go unreviewed if no extra round is opened. The old gain/cost text for 「진행 옵션으로」 and 「열지 않음」 carried 「마지막으로 고친 글은 리뷰가 다시 보지 않는다」, used when an option was recommended. The shortened sentences kept here drop it, and I found no other sentence in the engine docs or skills that says it. Fix: add that fact to the `to_options` and `extra_skip` sentences.",
    "failure_scenario": "A document reaches the re-review cap with nothing open, right after fixes were applied. The 「진행 옵션으로」 material says only that it goes to the next question without an extra round. The user picks it without being told that the last fixes were never reviewed.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_proceed_gate_adopters.sh",
    "line": 270,
    "summary": "The check that a skill really offers the compaction gate is now almost always true. It used to need a line with both `/compact` and 「(권장)」, and now any mention of `/compact` in the skill is enough. These skills also mention `/compact` in their free-text (기타 칸) instructions, so the option itself can disappear unnoticed. Fix: match something specific to option ①, such as the ① row or label that contains `/compact`.",
    "failure_scenario": "Someone removes the ①/② compaction options from a skill but leaves the 「`/compact` 후」 free-text sentence and the 「턴 종료(STOP)」 paragraph. The handoff table still says 압축 게이트, and this test stays green.",
    "severity": "nit"
  },
  {
    "file": "plugins/quality-gates/references/e2e.md",
    "line": 110,
    "summary": "Recorded answers can now carry a 「(Recommended)」 tail. The sentence telling the model to strip the tail was removed here and in the e2e section of `quality-pipeline/SKILL.md`, but section 7 still writes the gate choice into `e2e-record.md`, which is copied to `result.md`. `context-build/references/saturation.md` lost the same sentence at places that write `사용자 선택 S<m>: …` and `user_choice`. Design §4 says to keep the sentence where the chosen name goes into a record line. Fix: restore the strip sentence at these recording sites.",
    "failure_scenario": "The question tool's default guidance makes the model label an option 「승인 (Recommended)」 and the user picks it. `e2e-record.md` and `result.md` then record the gate choice as 「승인 (Recommended)」 instead of 「승인」.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/CHANGELOG.md",
    "line": 9,
    "summary": "The release notes say things were removed that are still there. This line says the recommendation tail was removed from the seed edit screen, but `seed_edit_screen.py` still appends 「 (권장)」 and the design keeps it on purpose. The Removed sections here and in `plugins/quality-gates/CHANGELOG.md` also say the engine's fixed-description and approval-option lines were deleted, but they were shortened and renamed to 「고르면」 and 「승인 선택지 고르면」. Fix: say the seed screen keeps its script-decided 「(권장)」, and describe the engine lines as renamed and shortened.",
    "failure_scenario": "A user upgrades to 12.3.0, reads that the tail is gone from the seed edit screen, then sees 「그대로 둔다 (권장)」 and takes it for a bug or a failed update.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/references/proceed-gate.md",
    "line": 49,
    "summary": "The compaction gate still tells the model which option is recommended. The 「(권장)」 tail was removed from option ①, but the canonical table still calls ① 「권장 핸드오프」 and ② 「차선 핸드오프」. Design §3 says default next-step options should keep no recommendation wording, so the model can decide at the time. Fix: rename the rows neutrally, e.g. 「`/compact` 핸드오프」 and 「`/new` 핸드오프」.",
    "failure_scenario": "spec-review or context-build reads this table before showing the four-option gate. The model sees ① described as the recommended handoff and keeps marking it as recommended every time, which is the fixed recommendation this change set out to remove.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_seed_edit_screen.sh",
    "line": 496,
    "summary": "Some test messages still describe the old 「얻음 · 내줌」 format although the assertions now check that it is gone. Lines 496, 498 and 544 say the description carries 얻음 and 내줌 parts. The comment at `test_qg_review_reference.sh` line 636 also still says it checks 「얻음 · 내줌」. Fix: reword these messages to match the new expected text.",
    "failure_scenario": "One of these assertions fails later. The message says the description must contain an 얻음 part and a 내줌 phrase, so the maintainer puts the removed labels back instead of fixing the real mismatch.",
    "severity": "nit"
  },
  {
    "file": "shared/tests/test_conducting_lock_targets.sh",
    "line": 5,
    "summary": "The header comment contradicts itself after one lock was removed. Line 4 was changed from four locks to three, but line 5 still lists four: 「질문 자리 · 쉬운 말 · 레포 전용 값 · 가리킴 락」. The question-site lock (`test_ask_recommendation.sh`) is the one this change deletes. Fix: drop 「질문 자리」 from the list on line 5.",
    "failure_scenario": "A maintainer adding a new conducting instruction file reads the header and believes a question-site lock still covers it, when no such lock exists.",
    "severity": "nit"
  }
]
```