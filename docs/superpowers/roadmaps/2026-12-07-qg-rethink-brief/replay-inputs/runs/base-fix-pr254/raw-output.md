```json
[
  {
    "file": "plugins/spec-distill/references/conducting.md",
    "line": 78,
    "summary": "Following the step 7 cleanup makes every epic with a recorded PR number stop showing as merged. The line says to keep `## 에픽 PR` and empty everything else, which includes the `## PR` cache. But `merged_by_number` (roadmap_status.py:539) returns \"not merged\" when the recorded number has no `## PR` row, and it never falls back to git history. Fix: tell step 7 to keep `## PR` as well (at least the rows for recorded numbers), or fall back to merge-commit evidence when the row is missing. Also add a test for this cleanup; the current ones only cover `pr-refresh --reset`, which refills the cache.",
    "failure_scenario": "All epics are merged and recorded. The conductor empties `## PR`, keeps `## 에픽 PR`, then releases the marker. `roadmap_status.py` now gets (number, None) from `recorded_cache_row` for each epic. Branches are not deleted, so `progress()` reports the finished epics as 「설계 중 · spec 승인됨 · 계획 없음」 (or 「준비」 if the ref is gone). The status line shows the completed roadmap as unfinished, and `ledger roadmaps` lists it again. Before this change the merge commit alone gave 머지됨.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_status.py",
    "line": 553,
    "summary": "After a recorded PR is merged and fetched, status shows the epic going backwards to 「설계 중」 with no hint that the cache is stale. `judge` returns from the recorded-number path before `merged_by_tips`, and `merged_by_number` returns no info or warning when the cached row still says 열림. A normal merge commit in the default branch is therefore ignored until someone runs `pr-refresh`. Fix: when the cached row is 열림 but the branch tip is already the second parent of a default-branch merge, count it as merged, or at least warn that the cache is stale and `pr-refresh` is needed.",
    "failure_scenario": "The conductor opens PR #12, and `pr-record` caches it as 열림. The user merges it with a merge commit, and `git fetch` runs. `/spec-distill:roadmap-status`, or the `show --tasks` call that step 1 runs before `pr-refresh`, sees the tip contained in main. `branch_plans` is empty, so the epic shows 「설계 중 · spec 승인됨(…) · 계획 없음」 and its dependents stay 대기. That is the exact state in which step 1 tells the conductor to dispatch a new plan agent. Before this change `merged_by_tips` reported 머지됨 regardless of the cached state.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 648,
    "summary": "When the machine state is unreadable, `ledger roadmaps` gives a false reason and hides the command that fixes it. The new hold sets only the block's stage and reason, and exits 3 with empty `unknown_reasons` and `format_errors`. This line then prints 「상태 계산 출력을 읽지 못했다(rc 3)」 although the output parsed fine. `control_plane.tasks_output` has the same gap and prints only 「상태 계산이 3 을 냈다」. Fix: have `build()` add `pr_reason` to `unknown_reasons`, or fall back to the reason of the first 「알 수 없음」 block in both places.",
    "failure_scenario": "The machine state still has the old 4-cell PR rows, which the CHANGELOG says is true of this repo. Running `/spec-distill:epic-conductor` without an argument prints `<roadmap>\\t검사 불가 — 상태 계산 출력을 읽지 못했다(rc 3)`. Step 1's `show --tasks` prints 「검사 불가 — 상태 계산이 3 을 냈다」. Neither mentions `ledger pr-refresh … --reset`, the only way out of the hold. Before this change the same state produced a normal epic count.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 1044,
    "summary": "One recorded number that GitHub cannot resolve blocks the PR cache refresh for the whole roadmap. In `c_pr_refresh`, a recorded number missing from the head list is fetched with `pr_view`, and any `GhStop` becomes `Fail(3)` before anything is written. A mismatched number, by contrast, only warns and lets the other branches refresh. Fix: treat \"PR not found\" like a mismatch: skip that row, print the re-record and `--drop` commands, and continue.",
    "failure_scenario": "A roadmap has #7 recorded, then `origin` is pointed at another repository (a fork or a migrated repo) that has no #7. Every `ledger pr-refresh` ends with rc 3 and 「gh 실패(rc 1): … Could not resolve to a PullRequest …」. No branch of any epic is cached, and the message names neither the epic nor `pr-record --drop`.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/roadmap-ontology.md",
    "line": 38,
    "summary": "The ontology still says accumulated records are the only part of the machine state that cannot be rebuilt (「쌓인 기록만은 다시 만들 수 없다 — 지우기 전에 커밋한다」). This change added `## 에픽 PR`, which cannot be rebuilt either, and updated only the README and conducting.md. The row's contents and links, and the PR row at line 27 (「기계 상태의 것은 캐시」), also omit the recorded number. Fix: add the epic PR number record to both rows and name it as a second part that cannot be rebuilt.",
    "failure_scenario": "A session uses this ontology, which the README names as the place for objects, links and owners, to decide whether `machine.md` can be removed. It commits the accumulated records and deletes the file, as the row allows. All recorded PR numbers are lost, so those epics go back to name and history guessing, and an old branch with the same name can show as merged again.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 1037,
    "summary": "When two epics list the same branch, `pr-refresh` ignores the second epic's recorded number. `epic_of[br]` keeps only the first block that names the branch, and only that epic's number is looked up, fetched and checked. `parse_machine` and its test explicitly allow the same branch under two epics, and the roadmap parser rejects duplicates only within one block. Fix: collect every (epic, branch) pair with a recorded number and check each one.",
    "failure_scenario": "R3 and R7 both list feature/x, and only R7 has a recorded number, #13. The head of #13 is later renamed, so the head list no longer returns it. `pr-refresh` looks up R3, finds no number, and replaces all feature/x rows without #13. It prints no mismatch warning and no `--drop` command. R7 then shows 「PR #13 이 PR 캐시에 없다 — 지휘자를 돌려 캐시를 채운다」, and running the refresh again never fixes it.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/CHANGELOG.md",
    "line": 19,
    "summary": "The compatibility note describes the wrong condition and the wrong message. It says an older version stops with 「모르는 절」 when the machine state has `## 에픽 PR` rows. Version 8.8.0 already checks the `writer:` line before any section and refuses every file written by a newer version. Fix: say that versions with the writer check stop with 「더 새 판이 썼다」 on any machine state 8.9.0 has written, and that 「모르는 절」 applies only to versions without that check.",
    "failure_scenario": "A user runs 8.9.0 in one session without recording any PR number, then opens the same repo with 8.8.0. From the note they expect the file to be readable because it has no `## 에픽 PR` rows. Instead 8.8.0 stops with 「이 기계 상태는 더 새 판(spec-distill 8.9.0)이 썼다」, a message and condition the note does not mention.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/README.md",
    "line": 150,
    "summary": "The README contradicts itself on how merges are judged. It now says an epic with a recorded number is judged only by that PR. A few sentences later it still says that a tip which is the second parent of a default-branch merge commit is merged 「PR 캐시와 상관없이」. The second rule no longer applies to recorded epics. Fix: limit that sentence, and the age, tip and cache rules after it, to epics without a recorded number.",
    "failure_scenario": "A user sees a recorded epic whose merge commit is in the default branch but which shows as not merged. The README says this case is always merged regardless of the cache, so they look for a git problem instead of running `ledger pr-refresh`.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_status.py",
    "line": 850,
    "summary": "The warning for an ignored decision-record merge line can state something untrue. The condition is now `has_pr`, which is also true when a number is recorded but the cache has no row for it. The text still says 「PR 캐시에 그 브랜치의 PR 이 있어」. The multi-branch copy at line 860 has the same problem. Fix: use separate wording for the recorded-number case, such as 「적은 번호 #N 으로 판정한다」.",
    "failure_scenario": "Epic X has #408 recorded, no `## PR` row, and a 머지 line in the decision record. The output says the line was ignored because the PR cache has that branch's PR, while the info line for the same block says 「PR #408 이 PR 캐시에 없다」.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 695,
    "summary": "`ledger add --section \"에픽 PR\"` writes a PR number with none of the checks `pr-record` makes. `c_add` gained validation only for 「레포 설정」, while the new section is accepted through the generic `COLUMNS` lookup. The design rejected hand entry because it lets mistyped numbers in, but only a documentation test enforces that. Fix: make `c_add` refuse this section with rc 2 and point to `ledger pr-record`.",
    "failure_scenario": "A session runs `ledger add --section \"에픽 PR\" --cells \"R14 · feature/x · #21 · … · …\"` with a mistyped number. It is stored without checking head, fork or base. From then on `judge` uses only #21, so a really merged epic shows as not merged.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/plans/2026-10-23-r8-device-leftovers.md",
    "line": 1,
    "summary": "This new 474-line plan has no table of contents, which breaks a rule in the root CLAUDE.md. The rule reads: 「`docs/**.md` 파일이 ~300줄 이상이면 상단(제목 + 에피그래프 + 한 줄 정체성 다음, 본문 진입 직전)에 `## 목차` 섹션 필수.」 The file goes from the header straight to `## Global Constraints`. Fix: add a `## 목차` section with anchor links before `## Global Constraints`.",
    "failure_scenario": "Breaks the CLAUDE.md \"Doc Conventions\" rule requiring `## 목차` in `docs/**.md` files of about 300 lines or more. The design document added in the same change does include one.",
    "severity": "nit"
  }
]
```