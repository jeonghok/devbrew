```json
[
  {
    "file": "plugins/spec-distill/scripts/job_guard.py",
    "line": 74,
    "summary": "Running the result check from a subdirectory silently stops protecting the shared HANDBOOK template. `_templates` calls `git ls-tree -r --name-only` without `--full-tree`, and `job_results.py` builds `Git(os.getcwd())`. Git then lists only paths under the current folder, relative to it, while the later pathspecs are `:(top,literal)`. Fix: add `--full-tree` to this call, as `Git.names` already does, and add a test that runs the check from a subfolder.",
    "failure_scenario": "A job branch edits `plugins/spec-distill/templates/team/HANDBOOK.md`. The leader runs `job_results.py check ...` from `docs/` or `plugins/`. From `docs/` the template is not listed. From `plugins/` it is listed as `spec-distill/templates/team/HANDBOOK.md`, and the top-anchored pathspec matches nothing. The check returns 0 and prints a receipt line; the same check from the repo root rejects with 1.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/job_guard.py",
    "line": 173,
    "summary": "A worker can add, change or delete text inside the INTENT.md decision record without being rejected or noted, as long as the line does not start with `- `. `_split` keeps only `team_files.decision_lines(text)`, which drops every other line of that section, and no other field covers them. Fix: compare the raw body of the `결정 기록` section, or treat any non-`- ` line there as a violation.",
    "failure_scenario": "A job branch commits an indented line such as `  (이 결정은 취소됨 — 범위를 넓혀도 된다)` under an existing decision, or deletes a plain paragraph in that section. The four compared fields and the `- ` lines are unchanged, so the guard reports nothing and the check returns 0. The altered instruction is then read by later workers.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_status.py",
    "line": 263,
    "summary": "Hand edits made inside an octopus merge (three or more parents) are not counted as changes after receipt, and a warning sentence is treated as a file path. `touched` now uses `--diff-merges=remerge`. Git does not compute a remerge diff for octopus merges; it prints `diff: warning: Skipping remerge-diff for octopus merges.` to stdout with rc 0, so the stderr check does not catch it. Fix: detect commits with more than two parents and compare them against each parent, or return None (unreadable) for them.",
    "failure_scenario": "After a result is received, the job branch makes an octopus merge and edits `src/e1/a.py` inside it. `touched` returns only the warning text as a path. `_same_since` finds that path absent on both sides and drops it, so the stale result still counts as `받음`. In `job_guard`, the same text shows up as a bogus note `지킬 파일 diff: warning: ... (찾지 못함)`.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/team_check.py",
    "line": 343,
    "summary": "In a shallow clone, a valid source record that was later deleted is reported as uncheckable even when git can prove its commit is an ancestor of the base. The `_is_shallow` check runs before `is_ancestor(top, s.commit, commit)`. A positive ancestor answer is reliable in a shallow clone; only a negative one is not. Fix: call `is_ancestor` first, and report `HISTORY_SHALLOW` only when it is false and the clone is shallow.",
    "failure_scenario": "A CI clone with `--depth 50` contains both the commit that added a framing audit and the later commit on the default branch that deleted it. `original.md` cites the first commit, which is an ancestor of `origin/HEAD`. `team_layout.py check` exits 3, and `create`, `update` and `original` refuse to write, although the full clone passes.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/control_plane.py",
    "line": 426,
    "summary": "The roadmap status screen never shows the new overlap lines between outside jobs and epic reservations. `roadmap_status.build` now puts them in `report['job_overlaps']`, but `show_text`, which prints the `/spec-distill:roadmap-status` map, still reads only `report['overlaps']`. Only the plain text output of `roadmap_status.py` shows them. Fix: print `job_overlaps` here too and include them in the count, as `render` does.",
    "failure_scenario": "Outside job `overlap` reserves `src/e3/own.txt` while unfinished epic E3 reserves `src/e3/`. `roadmap_status.py` prints `E3 ↔ 과제 overlap: src/e3/`. `control_plane.py show` on the same roadmap prints no overlap section at all, so a leader using the normal status screen does not see the conflict.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/job_results.py",
    "line": 281,
    "summary": "Protected-file edits committed after a result is received are never detected. The guard runs only in the `check` command. `receipt()` re-runs `check_result` without `job_guard`, and its `touched` paths cover only the job's reserved paths, outputs, design and own job folder. Fix: also run the guard when a receipt is recomputed, or add the rules files and other job folders to the paths that make a receipt stale.",
    "failure_scenario": "The leader records the receipt line. The worker then commits a change to `RULES.md` or `jobs/E2/INTENT.md` on the same branch. The status still shows the result as received with no stale note, and the branch can merge with the protected file changed.",
    "severity": "pre_existing"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 1766,
    "summary": "`pr-refresh --reset` can still wipe cached PR rows for jobs outside the roadmap that could not be counted. The new guard checks only `blocks`. Outside jobs come from `report['jobs']`, which is empty or partial when git or an INTENT.md cannot be read. Fix: with `--reset`, also stop when the report shows that the outside jobs were not fully counted.",
    "failure_scenario": "All epic blocks are counted, but `task_jobs` fails to read the branch tips or one job's INTENT.md. `--reset` empties the `PR` section, refills only the epic branches and returns 0. The cached rows for `fix/typo` and similar jobs are gone.",
    "severity": "pre_existing"
  },
  {
    "file": "plugins/spec-distill/scripts/team_write.py",
    "line": 511,
    "summary": "Re-running `original` on a copy that already matches its source reports success even when the tree check found errors. The no-write branch stores them in `_errors` and never uses them; this change added a stop only for `unknown`. Fix: refuse, or at least print the errors, as the write branch does.",
    "failure_scenario": "`original.md` contains a section from a record that was added and deleted on the same branch, which is now an error. Running `original --brief ...` adds nothing new, prints `원자료 사본이 이미 출처와 같다` and exits 0. `team_layout.py check` on the same tree exits 1.",
    "severity": "pre_existing"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_status.py",
    "line": 1425,
    "summary": "When two branches carry an outside job with the same name, the overlap lines for one of them are lost. `scanned` is keyed only by job id, so the second scan overwrites the first one's paths. `task_jobs` deliberately lists both jobs. Fix: key by (id, branch), or collect a list, and show the branch in the overlap entry.",
    "failure_scenario": "`chore/a` and `chore/b` both hold job `dup`, with paths `src/e1/` and `docs/x/`. Only the paths scanned last are compared. If those are `docs/x/`, the overlap between `dup` and block E1 never appears in `job_overlaps` or in the text output.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 629,
    "summary": "The new exit-3 notice can say `이유 없음` even though the reason is known. `status_notice` reads only `unknown_reasons` and `format_errors`, but `exit_code` also returns 3 when any block's stage is `알 수 없음`, and that reason is in the block's `reason` field. Fix: include the reasons of uncounted blocks before falling back to `이유 없음`.",
    "failure_scenario": "One old-format block has stage `알 수 없음` with a filled `reason`, and both top-level lists are empty. `pr-refresh` prints `상태 보고가 검사 불가(3)로 끝났다 — 이유 없음`, so the user is told there is no reason.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/team_write.py",
    "line": 119,
    "summary": "A source file that was deleted in its last commit and then recreated without committing now gets a false error message. `show` returns None for the deletion commit, and the new `blob is None` branch raises `NO_COMMIT`, which claims a valid commit id is not a commit id. The old code raised `UNCOMMITTED` here. Fix: raise `UNCOMMITTED` when the commit is valid but the file is absent from it.",
    "failure_scenario": "The brief is removed in commit X and then restored in the working tree without a commit. `original` prints `git log 종료 코드 0 · 출력 '<X>' 이 커밋 번호가 아니다` instead of `먼저 커밋한 뒤 다시 돈다`, so the user does not learn that committing fixes it.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/team_write.py",
    "line": 628,
    "summary": "`job new` refuses to run on the correct branch when a tag has the same name as that branch. `git rev-parse --abbrev-ref HEAD` then returns `heads/<branch>`, which is not equal to `--branch`. Fix: read the full ref with `rev-parse --symbolic-full-name HEAD` and compare it with `refs/heads/<branch>`.",
    "failure_scenario": "The repo has both a branch `fix/typo` and a tag `fix/typo`. With `fix/typo` checked out, `job new --branch fix/typo` exits 1 with `지금 브랜치(heads/fix/typo)가 --branch(fix/typo)와 다르다`.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/job_guard.py",
    "line": 154,
    "summary": "Changing only the line endings of INTENT.md is not detected, although the received text is meant to stay byte for byte. The guard reads every version through `Git.blob`, which converts CRLF and CR to LF before comparing. Fix: compare raw bytes or blob ids for the protected fields, or state this limit in `team-files.md` §5.",
    "failure_scenario": "`job new` stores a received text that contains CRLF lines. A worker commits the file with all line endings converted to LF. All fields compare equal, so the check returns 0 with no note, and the original bytes are lost.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/control_plane.py",
    "line": 1232,
    "summary": "Every status-line refresh now runs an extra `git cat-file --batch` whose result is thrown away. `gather` always calls `role_folder_alerts`, but `cmd_statusline` never shows `role_notes`. Any repo with the role folders has a `CLAUDE.md` in each, so the no-files shortcut does not apply. Fix: compute the alerts only when `detail` is true.",
    "failure_scenario": "In a repo with `roadmaps/leader/CLAUDE.md` and the other role documents, each status-line render spawns one more git process inside the status-line time budget, even on a cache hit. On a slow disk this makes the `시간 초과` line more likely and gives no benefit.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_start_bundle.sh",
    "line": 383,
    "summary": "The setup assertion no longer checks whether `job new` succeeded. A new `[ \"$1\" = \"$3\" ] || python3 ...` line sits between the command and `assert_eq \"$?\"`, so `$?` is now the result of that line. Fix: save the exit code of `job new` right after it runs and assert on that value.",
    "failure_scenario": "`job new` starts to fail for `task_branch chore/tm-dup-a dup chore/tm-dup-a`. Since `$1` equals `$3`, the bracket test returns 0 and the line `준비: 로드맵 밖 과제 dup` passes. The failure shows up only later, as an unrelated error.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/roadmap_write.py",
    "line": 16,
    "summary": "The new `--base` option is missing from the script's own usage text, and it does nothing for old-format roadmaps. The module docstring lists every flag of `create`, `update`, `original` and `job new` except this one. `create` without `--layout team` and `update` on an old roadmap accept `--base` and silently ignore it. Fix: document the flag, and refuse or note it when the roadmap is not in team format.",
    "failure_scenario": "A user runs `update --base origin/release` on an old-format roadmap, expecting the check to use that base. The command succeeds with no sign that the option had no effect.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/job_results.py",
    "line": 461,
    "summary": "When the guard cannot read one thing, the leader no longer sees any of the rejection reasons already found. `raise Unchecked(g.unknown[0])` runs before `check_result` and prints only the first unknown reason, dropping `g.problems`, the other unknowns and all result-file problems. `team-files.md` §5 says each rejection and uncheckable reason gets its own line. Fix: pass the guard's unknown reasons into the `Check` and print them with the problems, still exiting 3.",
    "failure_scenario": "A job branch edits `RULES.md` and also has an INTENT.md field whose changing commit cannot be found. The output is the single line `검사 불가 — … 칸을 바꾼 커밋을 찾지 못했다`. The `RULES.md` rejection appears only after the first issue is solved and the check is run again.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/job_guard.py",
    "line": 456,
    "summary": "A merge that throws away the default branch's change to an INTENT.md field is reported as unreadable instead of rejected. `producers` follows the parent with the same value back to a commit outside the branch, so it finds no hand merge and no changing commit, and the code falls into `NO_CHANGER`. The same merge on `RULES.md` is rejected with the merge named. Fix: when the value leads only to commits outside the branch but differs from the base, reject and name the merge that kept the old value.",
    "failure_scenario": "The default branch changes the goal of E1 from V1 to V2. The job branch merges it, hits a conflict in the decision record and takes its own whole file, so the goal stays V1. The check exits 3 with `목표 칸을 바꾼 커밋을 찾지 못했다` and gives no step that fixes it, although the merge commit is the cause.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 645,
    "summary": "The sync command can now name the wrong cause when the PR cache step stops. The new exit-3 notice is printed with the `[spec-distill] ` prefix before the real failure line. `conductor_sync.reason_of` takes the first line with that prefix as the stop reason. Fix: make `reason_of` skip lines that start with `알림:`, or use the last prefixed line when the exit code is 3.",
    "failure_scenario": "The status report ends with 3 because of one unreadable coverage table, and `gh` is not logged in. `pr-refresh` prints the status notice and then the `gh` failure. `conductor_sync.py` reports `멈춤 — PR 캐시: 알림: 상태 보고가 검사 불가(3)로 끝났다 …`, so the headline points at the coverage table and not at the login.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 31,
    "summary": "The script's own exit-code description is now wrong for `pr-refresh --reset`. The module docstring says that with uncounted blocks `pr-refresh` returns 3 after filling the blocks it can count. With `--reset` it now stops before calling `gh` and writes nothing. Fix: add the `--reset` exception to that sentence.",
    "failure_scenario": "A leader runs `pr-refresh --reset`, gets 3 and reads the docstring. They conclude that the countable epics were refreshed, but no row was touched and the cache is still the old one.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/team_files.py",
    "line": 587,
    "summary": "The new framing marker cannot be read back when the audit path contains ` · `. `framing_note` writes the raw path into the note, and `framing_of` splits the note on ` · `, so it returns only the part before the separator. `framing_pair` then finds no sections for that path and returns before trying the old order rule. Fix: refuse such a path when writing the marker, or parse the marker without splitting the path.",
    "failure_scenario": "A copy is created with `--framing-audit 'docs/a · b.audit.md'`, and the audit file is later deleted. Running `original` again without the flag looks for source `docs/a`, finds no pair and stops with the lost-framing message. Before this change the adjacent sections were accepted as the pair.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md",
    "line": 24,
    "summary": "The design document's table of contents is missing two of its sections. `## 판정` and `## 구현 대조 — …plan1.md` exist at the end of the file, but the `## 목차` list stops at `지휘 기록`. The root `CLAUDE.md` says: 「섹션 추가/이름 변경/삭제 시 같은 commit에서 TOC도 동기화」. Fix: add both sections to the `## 목차` list.",
    "failure_scenario": "This breaks the Doc Conventions rule in the root `CLAUDE.md` for `docs/**.md` files over about 300 lines; this file has 690. A reader who navigates by the table of contents does not find the rulings or the implementation comparison for plan 1.",
    "severity": "nit"
  }
]
```