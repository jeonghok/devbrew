```json
[
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 275,
    "summary": "On the auto-detected runner path, every test runs with TMPDIR pointing at a folder that does not exist. `run_side` passes `tmp=work/\"tmp-<side>\"` to `select`, but only `run_command` (the `test_command` path) creates that folder. Fix: `mkdir(parents=True, exist_ok=True)` the folder in `run_side` before the loop.",
    "failure_scenario": "A repo has no `test_command`, and its shell tests use `mktemp \"${TMPDIR:-/tmp}/x.XXXXXX\"` (or plain `mktemp -d` on Linux). mktemp fails with \"No such file or directory\" in both copies, so green units go red on both sides. They are reported as PRE_EXISTING or unnamed, and real regressions in them are hidden.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 257,
    "summary": "Go tests are detected but never run in the pre-merge comparison. `assignment` feeds the first pass's units back into `assign`. For Go those units are package directories (`pkg/foo`), not `*_test.go` files, so the second pass marks them `unclaimed` and they are filtered out. Fix: feed the original claimed file paths to the second pass, or filter the first assignment's rows directly.",
    "failure_scenario": "In a pure Go repo with no Makefile `test:` target, the first pass gives `pkg/foo go package` and the second gives `pkg/foo unclaimed file`. `rows` is empty, so the run exits 6 with \"러너를 모른다\" although the go runner was detected. In a mixed Go and shell repo, only the shell tests run and a Go regression is missed.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 309,
    "summary": "When a repo has no tests (exit 7), the merged copy that the integration reviewer needs is deleted even with `--keep-merged`. `compare_detected` raises `Stop(7)` before `keep` is set, so the `finally` block removes both copies. Step 5 of `conducting.md` says to continue with integration review only in this case. Fix: set `keep = merged` before comparing (or on rc 7) and print the `남긴 사본:` line.",
    "failure_scenario": "Run `merge_check.py run ... --keep-merged` on a repo without tests. It exits 7, prints no `남긴 사본:` line, and `run-*/merged` is gone. The conductor must then dispatch `integration-reviewer` with a required `MERGED_COPY` path that does not exist.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 795,
    "summary": "An epic whose implementation made no rulings can never be marked finished by the ledger. `rulings` exits 3 without writing `--out`, and `write-sections` refuses an empty rulings file, yet `write-sections` is the only command that writes the `## 구현 대조 — <계획>` section. The status calculation needs that section to reach \"구현 끝\". Fix: let `write-sections` write the comparison section with an explicit \"판정 없음 / 셀 수 없음\" line when there are no rulings.",
    "failure_scenario": "A small plan is implemented through `executing-plans`, and the final report has no `Ruling:` line. `ledger rulings` exits 3 and `ledger write-sections` exits 3 (\"판정 파일에 판정이 없다 — 쓰지 않았다\"). The epic stays at \"구현 중\" and the documented path to commit, push and PR is blocked unless the section is written by hand.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 89,
    "summary": "With a `test_command` that runs more than one runner and no `test_failure_pattern`, new failures can be reported as \"새 실패 없음\". `names_in` returns only the first known shape that matches anything, so names from every other runner are discarded. Fix: take the union of all known shapes, or treat mixed shapes as \"이름 대조 불가\".",
    "failure_scenario": "`test_command: pytest; node --test --test-reporter=tap`, with one pytest failure already on the default branch. The branch breaks a node test. Both sides match the pytest shape and give the same single name, the `not ok` line is ignored, and the verdict is exit 0.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 44,
    "summary": "A new pytest failure can be hidden when parametrized test ids contain spaces. The pattern captures `(\\S+)`, so `test_x[foo bar]` and `test_x[foo baz]` both become `test_x[foo`. Fix: capture up to ` - ` or end of line, for example `(.+?)(?: - .*)?$`.",
    "failure_scenario": "The default branch fails `tests/t.py::test_x[foo bar]` and the PR newly breaks `tests/t.py::test_x[foo baz]`. Both sides yield `tests/t.py::test_x[foo`, so the new failure is listed under \"양쪽 다 있는 실패\" and the exit code is 0.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 214,
    "summary": "A suite that crashes partway in the merged copy can pass as \"새 실패 없음\", with missing failures shown as fixed. In `compare_command`, the exit-code check only applies when the baseline exit code was 0. If the baseline already had a named failure, a different or worse merged exit code is ignored. Fix: when both sides fail with different exit codes and there are no new names, report `unit_only` (exit 4) or a new failure.",
    "failure_scenario": "The baseline exits 1 with failures A and B. The merged run prints A and is then killed or segfaults (exit 137 or 139). `new` is empty, B is listed as \"고쳐짐\", and the script returns 0.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 209,
    "summary": "An old failure is reported as new when its name contains an absolute path. Failure names are compared as raw text, but the two copies live at different roots (`run-*/base` and `run-*/merged`) and use different TMPDIRs (`tmp-base` and `tmp-merged`). The per-unit comparison at lines 331 and 337 has the same problem. Fix: replace each side's copy root and TMPDIR with a fixed placeholder before extracting names.",
    "failure_scenario": "This repo's own `shared/tests/assert.sh` prints `✗ <msg> (파일 없음: <absolute path>)`. If such a check already fails on the default branch, the base name contains `.../base/...` and the merged name contains `.../merged/...`. The check lists one new failure and one fixed failure and exits 1 for a PR that changed nothing there.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 190,
    "summary": "An ordinary `test_command` such as `npm test` fails in every merge check, because both copies are fresh worktrees without installed dependencies. `compare_command` runs the command directly and never runs the setup step that the detected-runner path runs. Neither the script nor `conducting.md` tells the user that the command must install dependencies. Fix: run the detected setup before the command, or state this requirement when asking for `test_command`.",
    "failure_scenario": "The check exits 6, the conductor asks for a test command, and the user answers `npm test`. The copies have no `node_modules`, so the runner is not found and npm exits 127. The script stops with \"테스트 명령을 실행하지 못했다(rc 127)\", and merge preparation for every PR is halted.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 1147,
    "summary": "A rejected worktree name creates a worktree in a folder named after the error message. `main` prints failures to stdout, while `conducting.md` step 3 runs `git worktree add \"$(... worktree-path --name <이름>)\" -b <브랜치> origin/HEAD`. The error text becomes the path, and the command substitution hides the non-zero exit. Fix: print `Fail` and `MachineError` messages to stderr; the same applies to `resource-dir`.",
    "failure_scenario": "The conductor passes the branch name as the worktree name: `worktree-path --name feature/x`. It exits 2 and prints `[spec-distill] worktree 이름은 …: 'feature/x'` on stdout. `git worktree add` then creates that literal path under the current directory and creates the epic branch there.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 137,
    "summary": "Cleaning up an epic worktree silently deletes git-ignored files such as `.env` or local databases. `dirty_lines` uses `git status --untracked-files=all`, which omits ignored files, and `git worktree remove` does not refuse because of them. Only the SDD folder is special-cased. Fix: also list ignored files (`--ignored`) and show them before removing.",
    "failure_scenario": "A merged epic's worktree contains a hand-written, ignored `.env.local`. `cleanup-check` prints \"깨끗하다 — 지워도 된다\" and `cleanup` removes the worktree. The file is lost without being shown to the user.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 720,
    "summary": "Cleanup can discard commits made in a detached-HEAD worktree while reporting it clean. `worktrees()` records `detached` and the HEAD sha, but neither `dirty_lines`, `c_cleanup` nor `c_orphans` checks whether those commits are reachable from a branch. Fix: for detached worktrees, refuse or warn when HEAD is not contained in any branch or remote ref.",
    "failure_scenario": "An agent worktree on detached HEAD has two commits and a clean tree. `orphans` lists it as \"깨끗\". The user picks it for removal, `cleanup` removes it and says \"브랜치는 그대로\", and the commits remain only as unreachable objects until gc.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_model.py",
    "line": 557,
    "summary": "A withdrawn spec approval still counts as approved. `approval_date` skips lines containing words like \"철회\" or \"취소\" but keeps the earlier approval line and returns its date. A redesign after approval has the same effect. Fix: process lines in order and let a later withdrawal line clear earlier approvals.",
    "failure_scenario": "`## 지휘 기록` contains `- spec 승인 · 2026-10-18 · 「…」` and then `- 2026-10-19 spec 승인 철회 — 다시 설계`. Status still shows \"spec 승인됨(2026-10-18) · 계획 없음\", so step 1 of the conductor dispatches a plan agent for a spec the user withdrew.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/spec-review/SKILL.md",
    "line": 673,
    "summary": "An epic approved in the user's own session is handed to the conductor with no approval record. For any design doc with `roadmap:`, ①/② now tells the user to run `/spec-distill:epic-conductor`. The approval line is written only when the conductor itself ran the review, and the epic handoff line does not ask for it either. Fix: have the gate record the approval line and commit it for every roadmap epic before showing the two lines.",
    "failure_scenario": "The user designs an epic in a separate session through the epic handoff line, approves the spec with ①, and runs the conductor command. Status shows \"설계 중 · spec 있음\" instead of \"spec 승인됨 · 계획 없음\". Step 1 therefore sends no plan agent, and the conductor treats an approved spec as unapproved.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/epic-conductor/SKILL.md",
    "line": 99,
    "summary": "The conductor has no stop for a roadmap that is not on the default branch yet, although the interview's ending now hands the user straight to it. `control_plane.py show` returns no blocks in that state, yet step 4 goes on to build a scale line and ask for approval. The fallback hint to call it without an argument cannot help, because `ledger roadmaps` only searches `origin/HEAD`. Fix: detect the \"아직 기본 브랜치에 없다\" state in the entry steps, tell the user to merge the roadmap first, and release the marker.",
    "failure_scenario": "After decomposition the user picks ①, compacts, and pastes `/spec-distill:epic-conductor <path>` before the roadmap PR is merged. The skill claims the marker and has no epic count to show. If it continues, worktrees are created from `origin/HEAD` without the roadmap or bundles, so `spec-review --bundle` in that worktree cannot read its bundle.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 558,
    "summary": "Running `/spec-distill:epic-conductor` without an argument in this repo never resolves to the single real roadmap. `c_roadmaps` accepts any Markdown file with `type: roadmap` frontmatter. That includes `templates/roadmap-template.md` and the fixture this PR adds, `tests/fixtures/conductor-e2e/roadmap.md`. Both fail parsing and are listed as \"검사 불가\". Fix: exclude template and fixture paths, or skip files whose blocks cannot be parsed as a live roadmap.",
    "failure_scenario": "After merge, `ledger roadmaps` prints three rows (the real roadmap, the template and the fixture), so the user is always asked to choose. Once every epic is done, it still lists the template and fixture instead of returning \"끝나지 않은 로드맵이 없다\".",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 551,
    "summary": "Roadmaps at non-ASCII paths are silently skipped. `git grep -l` is run without `core.quotePath=false`, so Korean paths come back octal-escaped. The following `git show` fails, its exit code is ignored, and the file is dropped. `merge_check.py` line 252 (`git ls-files`) has the same mistake and drops Korean-named test files. Fix: add `-c core.quotePath=false` (or `-z`) in both places and report a failed `git show`.",
    "failure_scenario": "The only roadmap is `docs/로드맵/roadmap.md`. `ledger roadmaps` tries to show a quoted, escaped path, gets empty text, and prints \"끝나지 않은 로드맵이 없다\" with exit 2.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 787,
    "summary": "Passing an absolute or `./` plan path to `write-sections` succeeds but leaves the epic stuck before \"구현 끝\". The path is written into the heading unchanged, while `impl_done` looks for the repo-relative path exactly. `conducting.md` says `<설계문서>` is absolute and does not define `<계획>` for this command. Fix: convert `--plan` to a path relative to the spec's worktree root and reject one that does not exist there.",
    "failure_scenario": "The conductor runs `write-sections --spec /repo/wt/spec.md --plan /repo/wt/plans/p1.md ...`. The command reports success and writes `## 구현 대조 — /repo/wt/plans/p1.md`. Status compares it with `## 구현 대조 — plans/p1.md`, so the epic stays at \"구현 중\" and never shows its PR stage.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 274,
    "summary": "On JS or Python projects with a lockfile, the comparison reinstalls dependencies for every test file on both sides. `run_side` starts one `run-test-selection.sh run` process per unit, and each one runs `adapter_usable`, which executes the setup command (`npm ci`, `uv sync`, or venv plus pip install). Fix: set up each tree once per runner, or pass all units in one call and split the logs per unit.",
    "failure_scenario": "A jest repo with 200 test files runs `npm ci` 400 times in one merge check. At 20 seconds each, that is more than two hours of installs, repeated for every PR and after every merge.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 46,
    "summary": "A passing suite can be reported as having a new failure. `compare_command` counts every matching line even when the merged run exits 0, and the TAP shape accepts `not ok` lines marked `# TODO`, which TAP does not treat as failures. `tools/suite/run-all.sh` line 41 has the same gap and turns such a line into `FAILED`. Fix: skip `not ok ... # TODO` and `# SKIP` lines, and do not count names as new failures when the merged exit code is 0.",
    "failure_scenario": "A PR adds a node test marked `{ todo: true }` that does not pass yet. `node --test --test-reporter=tap` prints `not ok 2 - x # TODO` and exits 0. The merge check lists it under \"이 브랜치에만 있는 실패\" and exits 1.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 436,
    "summary": "If the merge check is killed by a timeout, it leaves worktrees behind and its suite may keep running while a second one starts. Cleanup is only in `finally`, which does not run on SIGTERM, and no timeout or background run is specified in the script or `conducting.md`. The next run treats the lock as stale because the Python pid is dead. Fix: handle SIGTERM by killing the child process group and cleaning up, and tell the conductor to run it in the background.",
    "failure_scenario": "A suite runs longer than the Bash tool's timeout and the Python process is terminated. `run-*/base` and `run-*/merged` stay registered as worktrees. The child test process can survive, and a retry clears the lock and runs a second suite alongside it, which is the contention the lock is meant to prevent.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conducting.md",
    "line": 13,
    "summary": "After a session dies, an epic can wait forever for a plan agent that no longer exists. `live-agent` only checks for a row in the machine state, and exit 0 is defined as \"이미 돌고 있어 보내지 않고 기다려 거두고\". Rows carry no session id and are not cleared on claim or takeover. The same rule appears at line 32. Fix: clear or re-verify these rows when the marker is newly acquired or taken over, or record the session and ignore rows from other sessions.",
    "failure_scenario": "Session A dispatches a plan agent, records the row, and is closed. Session B takes over. The epic shows \"spec 승인됨 · 계획 없음\" and `live-agent` returns 0, so B waits for a completion notice that never arrives.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 591,
    "summary": "With a corrupted machine state file, a session takes the conductor marker and then cannot release it. `c_claim` acquires the marker before `_drop_approval` loads the file and fails with exit 3. `c_release` also calls `_drop_approval` first, so it fails before releasing. Fix: load the state before acquiring (or release on failure), and let `release` drop the marker even when the state is unreadable.",
    "failure_scenario": "`machine.md` is malformed. `claim` exits 3 and the skill stops, but the `conducting-by` marker remains. `release` also exits 3. Every other session then gets exit 5, \"다른 세션이 지휘하고 있다\", although nobody is conducting.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/epic-conductor/SKILL.md",
    "line": 51,
    "summary": "The command the plugin itself tells users to paste is rejected when the repo path contains Korean or other non-ASCII letters. The argument check allows only ASCII letters, digits and `._/@+-`. `finishing.md` and `spec-review` emit an absolute roadmap path and only guard against spaces and unresolved placeholders. Fix: reject only shell-unsafe characters, or have the emitters fall back to the no-argument form for such paths.",
    "failure_scenario": "The repo lives at `/Users/홍길동/work/app`. After decomposition the user pastes `/spec-distill:epic-conductor /Users/홍길동/work/app/docs/.../roadmap.md`. The skill prints \"인자는 로드맵 경로 하나다\" and stops.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conducting.md",
    "line": 20,
    "summary": "Deferred questions and relay records share the same file names in the same folder. Step 2 stores a raw question as `relay-<순번>.md`, while `conductor-dispatch.md` line 30 stores the finished relay record as `relay-<번호>.md`. `SKILL.md` line 161 then sends every `relay-*.md` to the relay checker and says raw questions are other files. Fix: give raw questions a different prefix, such as `question-<순번>.md`.",
    "failure_scenario": "A question arrives during another epic's review and is saved as `relay-1.md`. A later relay record for the same epic is also numbered 1 and overwrites it. If the numbers differ, the checker receives a file with no shown question or answer and reports \"확인 못 함\" for a correctly relayed question.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 806,
    "summary": "`ledger flush` silently leaves behind queued records that are not for `## 지휘 기록`. Step 4 of `conducting.md` tells the conductor to queue rulings and implementation-comparison records in \"쌓인 기록\" and move them all with one flush. `c_flush` filters on that single section, and its output never mentions the rows it skipped. Fix: print the count and section of rows it did not move, or reject unsupported section names in `add`.",
    "failure_scenario": "While an agent works in the worktree, the conductor queues `R1 · 판정 · Ruling: …`. `flush` later prints \"쌓인 기록 0줄을 옮겼고 0줄은 이미 있어 건너뛰었다\" and exits 0. The ruling never reaches the design document unless someone checks `ledger pending`.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 721,
    "summary": "`ledger cleanup` has no way to finish after the user agrees to delete a worktree with leftovers. It exits 1 whenever `dirty_lines` returns anything, including an SDD work folder that is still there, and tells the conductor to ask the user without `--force`. There is no option to record the user's approval. Fix: add an explicit confirmation flag that removes the worktree after the listed leftovers were shown.",
    "failure_scenario": "A merged epic still has `.superpowers/sdd/<plan>/progress.md`. `cleanup` lists it and exits 1. The user says to delete it, the same command exits 1 again, and the conductor has to delete files by hand outside the ledger before the resource row can be cleared.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 738,
    "summary": "Worktrees that belong to another roadmap are shown as \"주인 모름\". `c_orphans` compares all git worktrees against the resources of the one roadmap passed in. Fix: collect known paths from every roadmap's machine state under the conductor folder, or label those rows as owned by another roadmap.",
    "failure_scenario": "Two roadmaps are conducted in one repo. Running `orphans --roadmap A` lists roadmap B's registered epic worktree as ownerless and clean. If the user selects it, `cleanup` under A removes it while B still depends on it.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/control_plane.py",
    "line": 770,
    "summary": "A merged epic can show a closed PR number as the merged one. `merged_prs` hard-codes the state \"머지됨\" for any cached row and ignores `row[\"상태\"]`. Fix: use the cached row only when its state is \"머지됨\" or \"열림\", and otherwise ask `gh`.",
    "failure_scenario": "PR #10 was closed and cached as \"닫힘\", and the same branch was later merged through PR #12. The epic view shows \"#10 머지됨(기계 상태)\".",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 440,
    "summary": "Each `--keep-merged` run leaves a `run-*` folder that nothing can clean up. When the copy is kept, the work folder with `rows/`, `*.assign` and temp files stays. `ledger cleanup` accepts only the `base` and `merged` subfolders and rejects the parent. Fix: delete everything except `merged` before returning, and have `cleanup` remove the empty parent.",
    "failure_scenario": "The conductor runs the check with `--keep-merged` for every PR and cleans the merged copy afterwards. `.claude/spec-distill/conductor/<roadmap>/merge-check/run-*` folders accumulate, and `ledger cleanup --path <run-*>` answers \"worktree 가 아니다\".",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 93,
    "summary": "A valid `test_failure_pattern` with alternation crashes the check after both suites have already run. When the first group does not take part in a match, `m.group(1)` is None and `.strip()` raises. Fix: use the first non-None group, or fall back to `m.group(0)`.",
    "failure_scenario": "`test_failure_pattern: \"^(?:FAILED (\\\\S+)|✗ (.+))$\"` and an output line starting with `✗`. The script ends with \"내부 오류: AttributeError: 'NoneType' object has no attribute 'strip'\" and exit 3.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/plans/2026-10-18-epic-conductor-3-loop.md",
    "line": 1,
    "summary": "The new 4002-line plan document has no table of contents, which breaks a rule in the root `CLAUDE.md`. The edited `docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/roadmap.md` (403 lines) also lacks one. Fix: add a `## 목차` section with anchors after the title block.",
    "failure_scenario": "Breaks the `CLAUDE.md` Doc Conventions rule: \"`docs/**.md` 파일이 ~300줄 이상이면 상단(제목 + 에피그래프 + 한 줄 정체성 다음, 본문 진입 직전)에 `## 목차` 섹션 필수.\" The file goes from its title straight into the plan header with no `## 목차`.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/README.md",
    "line": 293,
    "summary": "The README declares quality-gates as an optional dependency but says the behavior when it is missing is undefined: \"설치돼 있지 않을 때의 동작은 걸음 7 이 따로 말하지 않는다\". Step 7 of `conducting.md` only covers a gate that does not accept a range. Fix: state in step 7 that a missing quality-gates plugin is skipped and disclosed, then update this line.",
    "failure_scenario": "Breaks the root `CLAUDE.md` rule: \"누락된 optional 의존성은 capability를 downgrade, crash하지 않음 — 사용자가 출력에서 fallback이 돌았음을 알 수 있어야 함.\" On a machine without quality-gates, step 7 gives no instruction to skip it or tell the user.",
    "severity": "nit"
  }
]
```