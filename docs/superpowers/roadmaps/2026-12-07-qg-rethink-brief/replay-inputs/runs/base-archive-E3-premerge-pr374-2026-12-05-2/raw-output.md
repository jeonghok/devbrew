```json
[
  {
    "file": "plugins/spec-distill/references/conductor-remote.md",
    "line": 56,
    "summary": "A live remote worker can be dropped from the ledger and a second worker launched for the same job. The new file records the worker in `## 살아 있는 agent`, but step 1 (`conducting-step-1.md`) still says to delete any row missing from `hc ls`, and it has no exception for `<서버>:<경로>` rows. The PR defers this to R5 in the design doc, so a leader following these instructions gets no warning. Fix: say here and in step 1 that remote rows are never dropped just because `hc ls` lacks them; check them by the launched address or ask the user.",
    "failure_scenario": "The remote child does not appear in the leader's `hc ls` (the design lists this as unknown). `conductor_sync.py` prints 「견줄 줄: …」 and step 1 tells the leader to `ledger drop` the row. `ledger live-agent` then returns 1 (none), so the leader sends another worker. Because the resource row still exists, launch step 6 reuses the same remote worktree, and two sessions write to one branch.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conductor-remote.md",
    "line": 25,
    "summary": "The remote worker is given relay, report and temp folder paths that nobody creates on the server. Locally `ledger resource-dir` creates `files/<종류>/<이름>`, but the remote steps only run `state_path.py state-root --ensure`, which makes the state root and its `.gitignore`. Fix: add a step that creates the mapped relay, report and tmp folders on the server (for example `hc exec --on <서버> mkdir -p …`) before writing files and launching.",
    "failure_scenario": "First launch on a server: the task text sets `TMPDIR=<mapped tmp folder>`, which does not exist there, so `mktemp` and test suites run by the worker fail. If `hc file write` does not create parent folders (not checked), writing the task file into the missing relay folder fails as well.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conductor-remote.md",
    "line": 42,
    "summary": "After compaction or a new leader session, the leader may not know how to reach the remote worker. The file says to send and wait using the address the launch command returned, but it never says to record that address. The ledger row keeps only the hc name and the `<서버>:<경로>` worktree. Fix: say where to store the returned address, for example in the `## 작업` evidence cell or a relay-folder file.",
    "failure_scenario": "The leader launches a worker, gets back a machine-qualified address, and then compacts. The worker stops with a question. The resumed leader has only the bare name from the ledger, so if a bare name does not resolve across machines, `hc send`, `hc wait` and `hc kill` fail. The answer is never delivered and the session cannot be closed.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conductor-remote.md",
    "line": 35,
    "summary": "A remote worker's second or later question can go unseen. The session tail tells the worker to write each new question to a new file with a higher number, but the leader only knows the first path and has no command to list the server's relay folder. The text says not to rely on notifications, yet here the notification is the only pointer. The PR defers this to R5. Fix: have the leader list the mapped relay folder with `hc exec` on every return, or try the next numbered name.",
    "failure_scenario": "The worker writes its second question to the next-numbered file and its `hc send` to the leader fails (whether the leader's address works from the server is listed as unknown). The leader polls, re-reads only the first question file, sees nothing new, and the worker waits indefinitely.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conductor-remote.md",
    "line": 33,
    "summary": "A remote worker can be told to restore a work-record backup that is not on its server. The inherited `자리:` line passes the previous worker's backup path, and this section rewrites every path to the server's equivalent. Only the task file, the team bundle and later answers are actually copied over. Fix: say to copy the backup to the server as well, or to write 「없음」 when it was not copied.",
    "failure_scenario": "An implementation worker on this machine hands back a CHECKPOINT and its SDD work folder is backed up locally. The leader sends the next worker to a server with the rewritten backup path. The path does not exist there, so the new worker either stops or starts without the progress ledger and repeats finished tasks.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conductor-remote.md",
    "line": 34,
    "summary": "A remote team-format worker gets opposite orders about running the start bundle. The task text now says not to run it, but the bundle the worker must read embeds the role doc verbatim (`start_bundle.py` `role_block`). All four role docs and their templates open with 「받은 명령으로 시작 묶음을 첫 걸음에 돌리고 …」, and `team-files.md` line 542 says the same. Fix: say in the replacement line that it overrides the role doc's bundle instruction, or have the leader adjust that line in the copied bundle.",
    "failure_scenario": "The leader sends a team-format implementation worker to a server. The worker reads the bundle, follows the first item of its role doc, and runs `start_bundle.py` there. The server has no leader session record or machine state, so the human-approval check stops it, as the design's Handoff Context says. The worker then reports a blocked bundle instead of doing the job.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conductor-remote.md",
    "line": 35,
    "summary": "Review fixes done by a remote worker can be recorded as never handled. `qg-review.md` uses one 처리 파일 path both in the text sent to the worker (`render --kind return-list --handling-file`) and in the leader's `record` `return` item. A remote worker needs the server path in the text, while `qg_review_state.py` checks the recorded path on this machine (`has_handling`). Fix: say here that the text carries the server path and `record` gets this machine's path for the fetched copy.",
    "failure_scenario": "The repo sits at different absolute paths on the two machines, and a merge review returns blocking findings to a remote worker. The leader records the server path that it put in the text. The worker fixes everything and the result file is fetched locally, but `next` looks at the server path, reports the file missing and says to record 「처리 파일 없이 끝남」. The same findings are sent out again, and a second miss turns into a question to the user.",
    "severity": "important"
  },
  {
    "file": "docs/superpowers/plans/2026-12-01-remote-session-spawn-plan2.md",
    "line": 28,
    "summary": "The plan commits a machine-specific absolute path that includes the user's account name. The suite-lock command hardcodes `/Users/<계정>/Downloads/devbrew/.claude/spec-distill/…/suite-lock`, although line 23 of the same plan and the design's Constraints forbid this machine's absolute paths in tracked files. The design doc says the repository is public. Fix: use a placeholder such as `<스위트 잠금 경로>` and let the leader fill it in the task text.",
    "failure_scenario": "Pushing the branch publishes the local username and folder layout. Anyone running the plan from another machine or checkout would also take a lock at a path that does not match the real shared lock, so suites could overlap.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/references/conductor-remote.md",
    "line": 26,
    "summary": "The remote worktree can start from a different commit than the one just verified. Step 4 compares the fetched `origin` branch tip, but step 6 runs `git worktree add <path> <브랜치>`, which prefers an existing local branch of that name on the server. The PR defers this to R5. Fix: after creating the worktree, check that its HEAD equals the verified tip, and fast-forward or stop before launching.",
    "failure_scenario": "The server has an old local `feature/x` from earlier work. Step 4 passes on `origin/feature/x`, then the worktree checks out the stale local branch. If that branch only lags, the worker's ff-only merge repairs it. If it diverged, the worker is launched and then stops straight away.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/references/conductor-remote.md",
    "line": 61,
    "summary": "Cleanup leaves the worker's own files on the server after the epic is merged. Step 3 deletes only the worktree and files the leader wrote with `hc file write`. Result, question, stop and user-words files written by the worker outside the worktree stay behind. The PR defers this to R5. Fix: after the last fetch, also remove the mapped relay, report and tmp folders for that epic, or tell the user they remain.",
    "failure_scenario": "An epic finishes on a remote server and the leader follows the cleanup steps and drops the resource row. The user's verbatim words and the question files remain on that server, and no ledger row points to them any more.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/references/conductor-remote.md",
    "line": 58,
    "summary": "A remote worktree whose epic never merges has no cleanup path. Remote cleanup is tied to 「머지 뒤(걸음 6)」, and only steps 4 and 6 point to this file. Step 7 (`conducting-step-7.md`) clears leftover resources at the end of the roadmap but has no pointer for `<서버>:<경로>` rows. Fix: add the same pointer line to step 7, and say here that dropped or stopped epics are cleaned up the same way.",
    "failure_scenario": "An epic that had a remote worker is removed by a re-split. At the end of the roadmap, step 7 lists its `<서버>:<경로>` row and the leader runs `ledger cleanup` on it. That exits 2 with 「폴더가 없다」 and keeps the row. If the leader then drops the row to empty the machine state, the worktree stays on the server with nothing pointing to it.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md",
    "line": 455,
    "summary": "The design doc gained two top-level sections that its table of contents does not list. `## 판정` (line 455) and `## 구현 대조 — …plan2.md` (line 472) were added, but `## 목차` (lines 14–23) still ends at 지휘 기록. Fix: add both anchors to the 목차.",
    "failure_scenario": "Breaks the root CLAUDE.md rule under Doc Conventions: 「섹션 추가/이름 변경/삭제 시 같은 commit에서 TOC도 동기화 (drift 시 cite-by-anchor 깨짐)」. The document is over 300 lines and has a `## 목차`, so the rule applies.",
    "severity": "nit"
  }
]
```