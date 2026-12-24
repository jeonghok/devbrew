Review of `eaf96cb5e..7538fd6a5`. HEAD is the target commit and the tree is clean, so I read the files in place. I did not run any code or tests, and per the instructions there was no verify pass. REVIEW.md was not followed.

```json
[
  {
    "file": "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md",
    "line": 45,
    "summary": "The receiving epic for 「뒤 에픽이 고침」 findings never reaches the PR body. The worker writes the literal 「리더가 정함」 in that column, and step 5 (conducting-step-5.md:9) only tells the leader to decide the epic, not to write it back. The old step 5 required the section to carry the responsible epic. Fix: in step 5, tell the leader to replace 「리더가 정함」 in `## 통합 리뷰 인계` with the chosen epic before issuing the merge command, and ideally have `check` or a follow-up step catch leftovers.",
    "failure_scenario": "Epic A's integration review finds an item epic B must fix. The worker writes the handoff row with 「리더가 정함」, the leader decides on B in chat, and the PR merges. Later `review-pack` collects that section into handoffs.md, and B's reviewer sees an item with no owner, so it can be dropped.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conducting-team.md",
    "line": 33,
    "summary": "In team-layout roadmaps nobody writes the `## 통합 리뷰 인계` section into the PR body. The worker is told to skip the PR body and put findings only in the result file, while conducting-step-5.md:3 says the worker writes that section for epic PRs. The team guide only tells the leader to move the qg section once the PR opens. Fix: add a team-layout line saying the leader copies the 「뒤 에픽이 고침」 items, with receiving epics, into the PR body when the PR is opened.",
    "failure_scenario": "A team roadmap job's integration review yields a 「뒤 에픽이 고침」 finding. It stays in the machine-state result file, which `ledger cleanup` may delete. The PR opens without the handoff section, so `review-pack` for the next epic produces no handoff and the defect is never followed up.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md",
    "line": 45,
    "summary": "The worker can overwrite or duplicate a `## 통합 리뷰 인계` section the leader already wrote. qg-review.md:330 has the leader record qg findings the user chose to leave in that same section, before merge prep starts. The template only protects 「다른 절」 (other sections). Fix: tell the worker to keep existing lines in `## 통합 리뷰 인계` and `## 리뷰 뒤 반영` and append to them.",
    "failure_scenario": "The user leaves a blocking qg finding for epic B and the leader records it under `## 통합 리뷰 인계`. The merge-prep worker then writes its own `## 통합 리뷰 인계` section and replaces the old one. `check` only looks for the heading, so it accepts, and the deferred blocking finding disappears.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md",
    "line": 37,
    "summary": "Team-layout workers get contradictory orders about fixing code. Step 1 says exit code 1 means find the cause and fix it, with no team exception, and the recheck block (line 54) says the same. The design and conducting-team.md:33 say 「team 형식에서는 담당자가 고치지 않는다」. Steps 3 and 4 carry a team exception, but this one does not. Fix: add 「형식이 team 이면 고치지 않고 원인만 적는다」 to the exit-code-1 text in both blocks.",
    "failure_scenario": "During a team review step the suite comparison returns 1. The worker follows step 1, commits a fix to the job branch and pushes it. The fix bypasses the next implement attempt and its result file, and the leader's review result no longer matches the reviewed commit.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md",
    "line": 38,
    "summary": "In repos without a configured test command, the user is asked for it again on every epic PR and every recheck. The answer used to live in the leader session and be reused. Now each worker is a new session, and `merge_prep.py fill` has no way to pass a known answer. The old instruction to suggest saving it in `.devbrew.md` was also dropped, and `merge_check.py`'s own hint now goes into the redirected output file. Fix: let `fill` accept the known test command and pattern, and restore the 「레포 설정 파일에 올리자」 step in step 5.",
    "failure_scenario": "The repo has no `test_command` and `merge_check.py` exits 6. The user answers for PR 1. After PR 1 merges, the PR 2 and PR 3 recheck workers each hit exit 6 and each send a question file back, and nobody tells the user that a settings entry would stop it.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_prep.py",
    "line": 490,
    "summary": "Coverage warnings from the suite comparison no longer reach the leader or the user. `merge_check.py` output is now redirected to a file, and `check` only surfaces baseline failures, exit 4 units and exit 7. Lines such as 「테스트로 보이는 파일 N개 중 M개만 러너가 맡았다」 and 「귀속 강등」 are dropped. Fix: have `check_suite` add those warning lines from the output file to `notes`.",
    "failure_scenario": "The detected runner covers 3 of 40 test files and they pass. `merge_check.py` prints the coverage warning and exits 0. The worker records 「판정: 새 실패 없음」, `check` prints 「받음」 with no note, and the user merges believing the whole suite ran.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_prep.py",
    "line": 578,
    "summary": "`check` accepts an old-layout result even when a required PR body section was never written. It only confirms the section names the worker chose to list under `- 쓴 절:`, not that both `통합 리뷰 인계` and `리뷰 뒤 반영` are there. Fix: for the old layout, require both names in `- 쓴 절:` and both headings in the PR body.",
    "failure_scenario": "The worker writes only `## 리뷰 뒤 반영` and records `- 쓴 절: 리뷰 뒤 반영`. `check` finds that heading and returns 0. The PR merges without the integration handoff, so later epics' review packs miss its findings.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md",
    "line": 101,
    "summary": "A worker that records a leader's correction can have a good result rejected as 「막힘」. The session tail requires a `받은 고침 · …` line in the result file, but the fixed result format has no place for it. `## 막힘` is the last section, so a line appended at the end lands there, and `check_blocked` treats any text in it as a blocker. Fix: add a defined section or key for 받은 고침 to the template and constants.",
    "failure_scenario": "The leader sends a direction change mid-run. The worker finishes and appends `받은 고침 · 2026-12-05 14:00 · …` to the end of the result file. `check` returns 1 with `- 막힘: 담당자가 막힘을 적었다`. Step 5 then tells the leader not to send it back but to show the user a blocker that does not exist.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md",
    "line": 36,
    "summary": "The suite command breaks when the repo path contains a space. The redirect target `> {{스위트 출력 파일}}` is filled with an absolute path and is not quoted, although `\"<SD>\"` in the same command is. The recheck block (line 54) has the same problem. Fix: write `> \"{{스위트 출력 파일}}\"` in both blocks and update the literal in test_conducting_loop.sh.",
    "failure_scenario": "The repo lives at `/Users/me/My Projects/app`. The filled command redirects to `/Users/me/My` and passes `Projects/app/...` to `merge_check.py` as an extra argument. argparse fails, the expected suite file is never written, and `check` reports it cannot read the output.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/pr_confirm.py",
    "line": 174,
    "summary": "With ten or more relay records, the user sees questions and answers out of order. Files named `relay-<번호>.md` are sorted as text, so `relay-10.md` comes before `relay-2.md`. Fix: sort by the numeric part of the name, then by name.",
    "failure_scenario": "An epic has relay-1 to relay-11. The pre-merge screen shows 1, 10, 11, 2, 3 and so on. An answer that was later changed appears before the original, so the user reads the superseded decision as the latest one while confirming approvals.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/pr_confirm.py",
    "line": 203,
    "summary": "When quality-gates is not installed, the pre-merge screen gives the wrong reason for the missing gate. qg-review.md:23 says `render` must be called with `--no-qg` in that case, but `_qg_lines` never passes it and `pr_confirm.py` has no such option. Step 5 also tells the leader to show the output unchanged and add nothing. Fix: add a `--no-qg` option to `pr_confirm.py`, pass it to `render`, and mention it in step 5.",
    "failure_scenario": "quality-gates is not installed, so no state file exists. `render --kind approval` without `--no-qg` exits 4. The user sees 「없음 — 대상 pr12 의 상태 파일이 없다 — 먼저 open 으로 연다」 instead of 「qg 리뷰 없음(quality-gates 가 설치돼 있지 않다)」, so they are told to open a review that cannot run and not that the gate was skipped.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conducting-step-5.md",
    "line": 6,
    "summary": "For PRs the leader opens itself, the user is no longer told when the suite comparison was skipped or inconclusive. Step 5 now sends the leader to the worker block 「맡는 일 — 처음」, which says to write exit codes 3, 4 and 7 into a result file and to send exit 6 back to the leader. A leader-run PR has no result file path and never runs `check`. The deleted step 5 text told the leader to show these to the user. Fix: in step 5 or the template head, say that when the leader runs the block it shows these results to the user directly and asks the exit 6 question itself.",
    "failure_scenario": "The leader opens a repair PR and `merge_check.py` exits 4 or 7. The block says to record the code and go on, because the result check will show it to the user. No result check runs for this PR, so the leader hands over the merge command without saying that some units could not be compared or that no suite ran.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md",
    "line": 62,
    "summary": "Without `hc`, the merge-prep sub-agent is not told how to get onto the epic branch. The session tail says the starting folder is the worktree, but the 「하위 agent 로 갈 때」 block has no 자리 sentence. The other sub-agent templates in conductor-dispatch.md have one (`git switch --ignore-other-worktrees <브랜치>`), and conducting-step-3.md says an agent cannot move to another worktree by itself. Fix: add the same 자리 instructions to this block, and point step 5 at the 「하위 agent 의 자리」 rules for the `--via agent` path.",
    "failure_scenario": "`hc` is missing, so the leader sends the filled text to a sub-agent. The agent starts in the leader's detached worktree or in its own isolated one. It commits a review fix or the recheck merge there, and `git push origin <브랜치>` pushes the unchanged branch ref. The fix never reaches the PR, or the agent stops because it cannot write to the epic worktree.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md",
    "line": 40,
    "summary": "In a repo with no tests, the integration reviewer has no merged copy to read. On exit code 7 the template says to do only the integration review, but `merge_check.py` raises before it marks the copy as kept (lines 626-628) and deletes it even with `--keep-merged`. The old step 5 had the same gap. Fix: set `keep = merged` before the comparison when `--keep-merged` is given, or tell the worker how to make the copy for exit 7.",
    "failure_scenario": "`merge_check.py run --keep-merged` exits 7 and prints no 「남긴 사본」 line. The worker has no path for `review-pack --merged` or `MERGED_COPY`, so the read-only reviewer reviews without the merged tree or the worker invents a path.",
    "severity": "pre_existing"
  },
  {
    "file": "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md",
    "line": 54,
    "summary": "The recheck instructions do not say what to do on exit code 7 (no tests). They cover 1, 3, 4, 5 and 6, while the first-run block explains 7. `check` needs the exact verdict text 「스위트 대조 없음」. Fix: add the exit 7 sentence to the recheck block.",
    "failure_scenario": "The default branch moves in a repo without tests and a recheck worker gets exit 7. It writes `없음` or its own wording in `- 판정 줄:`. `check` rejects the result and the worker needs another round trip.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_prep.py",
    "line": 472,
    "summary": "When new failures remain, `check` does not compare the worker's `- 새 실패:` list with the suite output. It compares the baseline list but only reports 「새 실패가 남았다」 here. Step 5 then has the leader show the failure names to the user. Fix: parse 「이 브랜치에만 있는 실패 N개: …」 and report a mismatch, or include the names in the rejection line.",
    "failure_scenario": "The suite output lists two new failures but the result file says `- 새 실패: 없음` or names only one. The only mismatch is 「새 실패가 남았다」, so the leader treats it as a plain rejection and shows the user an incomplete list.",
    "severity": "nit"
  },
  {
    "file": "shared/tests/test_version_bump_merge.sh",
    "line": 49,
    "summary": "The version test counts `plugin.json` itself as a changed file, so an edit to only that file turns it red. The approved design (AC27) says it should fail only when another file of the plugin changed, and that typo-only PRs without a bump must not be rejected by this test. Fix: exclude `plugins/$p/.claude-plugin/plugin.json` from the `git diff` path list and add a case for it.",
    "failure_scenario": "A PR fixes a typo in a plugin's `description` in `plugin.json` and changes nothing else. The commit touches `plugin.json`, the version is unchanged, and `files` is `plugins/p/.claude-plugin/plugin.json`. The test fails with 「같은 판으로 합쳐졌다」 although no two changes shared a version, and the suite comparison reports a new failure.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_merge_prep.py",
    "line": 449,
    "summary": "The new tests build a fresh git repo for every case. `CheckRepo.setUp` and `FillRepo.setUp` (line 49) run `git init`, commits and pushes per test method, and `newrepo` in shared/tests/test_version_bump_merge.sh does it per case. No reason is given at the top of either file. Fix: build the repo once per class or file and reset only what each case changes, or add the one-line reason the rule asks for.",
    "failure_scenario": "Breaks the test rules that the root CLAUDE.md requires (「테스트를 쓰거나 고치거나 지우기 전에: docs/testing.md」). docs/testing.md says 「케이스마다 레포를 새로 세우지 않는다 — 한 번 세워 나눠 쓴다.」 and allows exceptions only with 「이유를 테스트 머리에 한 줄로 적는다」.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_pr_confirm.py",
    "line": 341,
    "summary": "New tests replace this repo's own functions with fakes. Here `mock.patch.object(P, \"_run\", fake)` fakes the `conductor_ledger.py` call, and the new TeamRulingsInReports cases in test_conductor_ledger.py patch `L._status`. Fix: produce the real state (a failing human line, an unreadable result file) and run the real scripts.",
    "failure_scenario": "Breaks the test rules that the root CLAUDE.md requires (「테스트를 쓰거나 고치거나 지우기 전에: docs/testing.md」). docs/testing.md limits fakes to system boundaries and says 「이 레포의 스크립트와 함수는 가짜로 바꾸지 않는다」.",
    "severity": "nit"
  }
]
```