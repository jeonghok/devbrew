```json
[
  {
    "file": "plugins/quality-gates/scripts/gen_files.py",
    "line": 73,
    "summary": "An uncommitted `.git/info/attributes` line can remove a file from review even though the repo's committed `.gitattributes` says to review it. `git check-attr` lets the local file override the committed `-linguist-generated`, so `base` is no longer \"unset\". Row 3 (`elif in_base and name`) then excludes by name without looking at `local`. Fix: when `local` is true, do not exclude a name match whose attribute is \"set\"; flag it `local-attr`. Also handle `!linguist-generated`, which hides the committed unset as unspecified.",
    "failure_scenario": "The base branch has `keep.lock -linguist-generated`. Someone writes `keep.lock linguist-generated` (or `keep.lock !linguist-generated`) to `.git/info/attributes` and changes `keep.lock` together with `src/a.py`. Both attribute reads return set (or unspecified), row 1 and row 2 are skipped, and row 3 returns `exclude/name`. The file leaves the review diff, although the design says uncommitted attribute files may only increase review (AC4, AC18 and the third anti-goal).",
    "severity": "important"
  },
  {
    "file": "plugins/quality-gates/scripts/review-diff.sh",
    "line": 642,
    "summary": "A range review now stops with rc 4 when the start commit shares no reachable history with the default branch. `git merge-base` finds nothing and the code calls `gitfail`, even if the range contains no generated files. `resolve-range.sh` accepts such ranges, so they were reviewed before this change. Fix: when there is no merge base, set `GEN_BASE_KNOWN=no` (flag only, exclude nothing) and continue.",
    "failure_scenario": "Run `range A..B` on an orphan branch such as `gh-pages`, or in a shallow clone whose cut-off hides the common ancestor. `--is-ancestor` returns 1, `git merge-base` prints nothing, and the script exits 4 with no review diff. The pipeline stops without a verdict.",
    "severity": "important"
  },
  {
    "file": "plugins/quality-gates/skills/quality-pipeline/SKILL.md",
    "line": 419,
    "summary": "A review batch that is never dispatched goes unnoticed, and the reviewer still counts as ok. This change makes splitting mandatory at two or more batches, but `check-reviewer` in `qg_nonce.py` only looks at slot files that exist and never compares them with `review-i1.batches`. Finer splits by line range are not checked for gaps either. Fix: have `check-reviewer` read the plan and fail when a planned path is in no slot for that reviewer.",
    "failure_scenario": "A change with one 70 KB file and some small files gives `batches: 2`. The orchestrator dispatches security for batch 1 only, or splits a batch into lines 1-5 and 7-10. Every slot that exists passes, so the output is `security: ok` and the angle file says `security: filled`. The run can be certified clean although security never saw some files.",
    "severity": "important"
  },
  {
    "file": "plugins/quality-gates/scripts/gen_files.py",
    "line": 321,
    "summary": "The excluded-file list at the top of every reviewer slot has no size limit, so a change with many generated files can still fill the reviewer input. `_slot_head` writes one row per excluded file into each batch slot, and `build_codex_prompt.py` inlines the same rows. The batch plan does not count them. Only the result file is capped, at 200 rows. Fix: cap the rows in the slot and the codex prompt, and point to `review-i1.gen-files` for the rest.",
    "failure_scenario": "The base has `dist/** linguist-generated` and a rebuild renames 20,000 hashed bundles alongside a one-line source fix. At about 60 bytes a row, each slot starts with over 1 MB of paths, although the plan says one small batch. Reviewers must read to the last line to return the end value, so security can fail twice and the run ends `not-certified (angle-absent)`.",
    "severity": "important"
  },
  {
    "file": "plugins/quality-gates/scripts/gen_files.py",
    "line": 133,
    "summary": "A generated-name file that was replaced by a symlink or had its mode changed can still be left out of review in session and paths modes. `_raw` only compares modes when the new mode is not 000000. A path removed from the index but still present on disk is recorded as deleted, so `mode_changed` misses it. Fix: if a path is in both the tracked and untracked lists, compare the base mode with the file on disk, or flag it instead of excluding it.",
    "failure_scenario": "Run `git rm --cached yarn.lock`, replace it with `ln -s src/a.py yarn.lock`, and edit another file. The raw record is `100644 -> 000000`, so the path counts as in base and not mode-changed. It is excluded as `name`, and reviewers never see that the file became a symlink, which AC20 says must be flagged and reviewed.",
    "severity": "important"
  },
  {
    "file": "plugins/quality-gates/scripts/review-diff.sh",
    "line": 720,
    "summary": "A file reported as excluded can still appear in full in the review diff. This happens when a kept changed path is also the parent folder name of the excluded file, because `:(literal)x` also matches `x/...`. The `dirname` rule only restores excluded paths that are themselves folder names, not excluded files under a kept one. Fix: after building the filtered diff, drop chunks whose path is in `gexcl.z`, or do not exclude files under a kept path that is a folder name.",
    "failure_scenario": "The base has `dist/** linguist-generated` and a tracked file or symlink named `dist`. A branch deletes `dist` and commits `dist/bundle.js` (2 MiB). `dist` is kept, so `:(literal)dist` pulls `dist/bundle.js` into `review-i1.diff`. The file is listed as excluded, yet it is also counted as too large, which makes the run `degraded: yes` and not certified.",
    "severity": "important"
  },
  {
    "file": "plugins/quality-gates/scripts/review-diff.sh",
    "line": 798,
    "summary": "The advice for large files prints a `.gitattributes` line that does not work for paths with spaces or control characters, or for other names that `%q` rewrites as `$'...'`. It inserts the shell-escaped name from `esc_name`, but gitattributes needs such a pattern in C-style double quotes. Fix: print the pattern in gitattributes quoting, for example `\"big file.html\" linguist-generated`, and keep the shell escaping for the display name only.",
    "failure_scenario": "`big file.html` is over 1 MiB, so the run cannot be certified. The message says to add `big\\ file.html linguist-generated`. Git reads the pattern as `big\\` and `file.html` as an attribute name, so nothing matches. The user merges the line to the base branch and the next run is still not certified.",
    "severity": "important"
  },
  {
    "file": "plugins/quality-gates/scripts/review-diff.sh",
    "line": 798,
    "summary": "Following the large-file advice for a file at the repo root can silently drop same-named files in other folders from review. The printed pattern has no slash, and a gitattributes pattern without a slash matches that name at every depth. Fix: print root-level paths with a leading slash, for example `/bundle.js linguist-generated`.",
    "failure_scenario": "The root `bundle.js` is large, so the message suggests `bundle.js linguist-generated`. After that line is merged, a hand-written `src/auth/bundle.js` also gets the base attribute. It is excluded as `base-attr` in later reviews, including when it is a new file.",
    "severity": "important"
  },
  {
    "file": "plugins/quality-gates/skills/quality-pipeline/SKILL.md",
    "line": 694,
    "summary": "A correct finding about an excluded generated file can be rejected or lowered in the re-critique step. Detection reviewers are told to open `review-i1.gen.diff`, but the re-critic gets only `review-i1.diff`, with no excluded list and no path to the excluded diff. The design defers this gap to a later epic, but this change introduces it. Fix: build the re-critic diff slot with `gen_files.py slot` and give it the `gen.diff` path too.",
    "failure_scenario": "A change edits `package.json` and points a `yarn.lock` entry at a malicious registry. The security reviewer opens `gen.diff` and reports it as CRITICAL. The re-critic sees `yarn.lock` in the scope list but no hunk for it, so it can reject the finding as not shown in the diff, and the run may come out clean.",
    "severity": "important"
  },
  {
    "file": "plugins/quality-gates/scripts/review-diff.sh",
    "line": 797,
    "summary": "The large-file advice also appears for files where adding the attribute would change nothing. Only `kept` paths are skipped, so files flagged `mode-change`, `local-attr` or `no-origin-head` get it even when the base already marks them as generated. This breaks the CLAUDE.md rule \"장치는 모델에게 틀린 정보나 불필요한 오류를 넘기지 않는다.\" Fix: record the flag reason as well and skip or reword the advice for those three reasons.",
    "failure_scenario": "The base already has `out/*.html linguist-generated`, and `.git/info/attributes` contains an unrelated line. A large `out/a.html` is flagged `local-attr`. The message tells the user to add the same attribute to the base so it is left out next time, but the next run flags it again. This breaks the quoted rule in the root `CLAUDE.md`.",
    "severity": "nit"
  },
  {
    "file": "plugins/quality-gates/scripts/gen_files.py",
    "line": 82,
    "summary": "In range mode, a lock file that existed long before can be reported to the user as created by this change. When the range restores a file to its merge-base content, the evidence diff has no record for it, so `in_base` is false and the reason becomes `new-file`. This breaks the CLAUDE.md rule \"스크립트 · 훅 · 검사가 모델에게 넘기는 출력과 오류에는 확인한 사실만 담는다.\" Fix: check whether the path exists in the evidence commit's tree instead of inferring it from the diff.",
    "failure_scenario": "A branch changes `yarn.lock` in commit 1 and reverts it in commit 2, then a narrow re-review runs `range commit1..commit2`. `yarn.lock` equals the merge base, so it is absent from `eraw.z` and is flagged `new-file`. SKILL.md then has the model tell the user that this change created the file. This breaks the quoted rule in the root `CLAUDE.md`.",
    "severity": "nit"
  },
  {
    "file": "plugins/quality-gates/scripts/review-diff.sh",
    "line": 266,
    "summary": "A run killed while the batch plan is being written can leave a qg temp file that the next run reviews as user code. `review_batches.py` writes through `nofollow_write.replace_bytes`, which first creates `.batches.<random>.tmp`, `.marks.z.<random>.tmp` or `.diff.sized.<random>.tmp` in the temp folder. The artifact-name list accepts only the final names, and its test reads names from the shell script only. Fix: add these temp names to `QG_NAMES`.",
    "failure_scenario": "The target repo does not ignore `.claude/quality-gates`, and a session run is killed with SIGKILL between creating and renaming the temp file. The next run in the same session lists `.review-diff.XXXXXX/.batches.ab12cd34.tmp` as an untracked change. It is counted in `files:` and sent to reviewers instead of being skipped as `self_state`.",
    "severity": "nit"
  },
  {
    "file": "plugins/quality-gates/CHANGELOG.md",
    "line": 11,
    "summary": "The changelog says that on a machine with an uncommitted attributes file, generated files are reviewed instead of excluded. That is true only for files matched by the base attribute. Files matched by the name rule are still excluded, and `case_gen_local_attr` asserts exactly that. Fix: limit the sentence to files marked by the base branch's `.gitattributes`.",
    "failure_scenario": "A user with any line in `.git/info/attributes` reads the changelog and expects `yarn.lock` to be reviewed. The run still excludes it with reason `name`.",
    "severity": "nit"
  }
]
```