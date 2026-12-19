```json
[
  {
    "file": "plugins/spec-distill/scripts/conductor_sync.py",
    "line": 680,
    "summary": "Questions left open by the previous session can be lost for good when the sync stops partway. `seg_windows` deletes the other session's 「질문 창」 rows before `seg_pr` and `seg_state_branch`, and both of those can stop the whole run. The deleted list is printed only in that one run, so the next sync reports 「앞 세션의 질문 창 — 없음」. Fix: run `seg_windows` after `seg_pr` (ideally after every segment that can stop), or keep the lowered rows somewhere until a sync completes.",
    "failure_scenario": "The old leader dies with an open 「spec 승인」 question and no position note. A new session runs `--takeover` while `gh` is not authenticated: `seg_windows` deletes the row, then `pr-refresh` returns 3 and the sync ends with 「멈춤 — PR 캐시」. The user fixes `gh` and starts another session. That sync says 「없음」, so the leader is never told to ask the approval question again.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_sync.py",
    "line": 429,
    "summary": "A finished worker on out-of-roadmap work is reported as having no result even when its report file exists. `report_of` returns 「결과: 에픽 보고 폴더 없음」 for any epic cell outside `NAME_CHARS`, and the standard value 「로드맵 밖」 is outside it. The code comment says such a folder cannot exist, but the report may sit under another ASCII `--name`. Fix: return a separate 'result location unknown' text for these names.",
    "failure_scenario": "A repair worker has the row `fix-ci · 로드맵 밖 · 구현 · …` and writes its report to `files/report/fix-ci/`, then its terminal finishes. Sync prints 「지울 줄(터미널 끝남): fix-ci · 로드맵 밖 · 구현 · 결과: 에픽 보고 폴더 없음」. Step 1 says to resend when there is no result file, so the leader starts a duplicate worker on finished work and drops the original row.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conducting-step-1.md",
    "line": 8,
    "summary": "Cleaning up a finished worker can hit someone else's terminal. The new text tells the leader to run `hc rm <이름>`, but this change itself treats terminal names as non-unique across leaders and roadmaps. The 「지울 줄」 line prints no address, and an unnamed child is shown as 「(이름 없음)」, which cannot be removed by name. Fix: print the address of my own finished terminal in the 「지울 줄」 line and instruct `hc rm <주소>`; check how `hc rm` resolves duplicate names.",
    "failure_scenario": "Two roadmaps on one machine each have a finished terminal called `plan-e1`, one parented to me and one to another leader. `worker_line` returns 「지울 줄(터미널 끝남): plan-e1 …」 for the (finished, finished) case. The leader runs `hc rm plan-e1`, which is ambiguous and may remove the other leader's terminal before its output is collected.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conducting-resume.md",
    "line": 75,
    "summary": "After an early `/clear`, the leader is told to redo sub-agent work that is already finished. The guide says a 「견줄 줄」 missing from the harness agent list is resent when it has no result file. Those rows are mostly harness sub-agents, which report in their last message rather than in a file, and gate reviewers keep results in their own `qg-…` folder. Fix: before resending, check the branch commits and the execution ledger for plan and implementation rows, and follow `qg_review_state.py next` or the kept `result.md` for review rows.",
    "failure_scenario": "Without a worker session, an implementation sub-agent commits everything and ends, and the user clears before the leader saves its report. The next sync shows 「견줄 줄: impl-e1 · E1 · 구현 · 결과: 에픽 보고 폴더 없음」. The agent is not in the harness list and has no result file, so the leader sends a second implementation agent onto a branch that is already complete.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conductor-dispatch.md",
    "line": 19,
    "summary": "Two workers can end up writing to the same epic branch after the new fallback. When a started session hangs before reading its task, the guide lets the user choose 「이번은 하위 agent 로」, but never says to close the hung session or drop its row first. Step 4's rule about stopping the old agent covers only an implementation agent that came back mid-plan. Fix: before sending the sub-agent, close the hung session (`hc kill`, then `hc rm`) and remove its row from the live-agent table.",
    "failure_scenario": "A new session waits on Claude Code's first-run screen with the task already given as its start prompt. The user picks the sub-agent, which starts committing to the epic branch. Later someone clicks through the first-run screen, the old session wakes, reads the same task file and commits to the same branch.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/references/conducting-resume.md",
    "line": 58,
    "summary": "The resume guide contradicts itself about when the leader may offer the compaction lines. Line 58 says 「이 다섯 자리 밖에서는 두 줄을 주지 않는다」, but the last section tells the leader to give 「두 줄」 (`/compact` and the conductor line) during a design dialogue, which is not one of the five places. Fix: limit the ban to the `/clear` pair, for example 「비우기 두 줄」, and name the compaction section as the exception.",
    "failure_scenario": "A long design conversation gets heavy in context. The leader follows line 58 and never offers `/compact`, so automatic compaction cuts in mid-dialogue without the commit and save step that the last section requires.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/references/conducting-resume.md",
    "line": 8,
    "summary": "One of the five stopping places can never be reached. 「머지 준비 담당자를 보낸 직후」 names a worker that no current guide sends: step 5 has the leader run merge preparation, and the design doc says plan 3 will create that worker. `conducting-step-5.md` also has no pointer to the resume guide, unlike steps 3, 4 and 6. The same phrase is in `conducting.md` line 38. Fix: add this place and the step 5 pointer together with plan 3, or mark it as not available yet.",
    "failure_scenario": "A leader in step 5 reads the list, looks for a merge-preparation worker in `conductor-dispatch.md` and finds none. It either invents a dispatch or skips the stopping point without saying so.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/references/conducting-step-4.md",
    "line": 5,
    "summary": "A sentence inserted in step 4 separates the recommendation rule from the question it belongs to. 「권하는 쪽이 있으면 첫 자리로 옮기고 라벨 끝에 「(권장)」을 단다」 used to follow the plan-decision question directly. It now follows 「구현 담당자를 보낸 뒤는 끊기 좋은 자리다 …」 and reads as if it were about offering `/clear`. Fix: move the new sentence after the 「(권장)」 sentence.",
    "failure_scenario": "A leader asking the user about decisions missing from the design no longer sees the rule attached to that question, so it sends the choices without putting the recommended one first or labelling it.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_sync.py",
    "line": 677,
    "summary": "Worker lines can claim the roadmap format could not be read when it was read later in the same run. `layout` is fixed from the first task calculation and is not updated when the recount after `seg_pr` succeeds. Fix: after the recount, use `layout_of(report)` when the first value was None.",
    "failure_scenario": "The first task calculation hits the 30-second budget, `seg_pr` changes the cache, and the recount succeeds. The closing block shows full task data, but each finished worker line says 「결과: 로드맵 형식을 읽지 못했다 — 작업 목록을 읽지 못해 결과 자리를 모른다」, so the leader cannot tell whether a result exists.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_sync.py",
    "line": 673,
    "summary": "The elapsed time is wrong after a sync that stopped partway. The value is read before this run's first write, but a stopped run has already claimed the marker and rewritten `machine.md`, and it never prints the elapsed time. The next run then measures from that failed attempt. Fix: print the elapsed time and position note on the stop path too, so the real value is shown before it is lost.",
    "failure_scenario": "A leader returns after nine hours. The first sync claims the marker, then stops at 「멈춤 — PR 캐시」 because `gh` is not logged in. A minute later the second sync says 「지난 시간 — 기계 상태를 마지막으로 쓴 때부터 1분」, so the leader treats a nine-hour break as no break.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_sync.py",
    "line": 15,
    "summary": "The module docstring describes worker rules that the code no longer follows. Lines 15-19 say that if any same-name terminal is mine, only mine are considered, and all-finished means 「지울 줄」. Since commit 39de3a02, `worker_line` lets another leader's live or unknown-state terminal override my finished one. Fix: rewrite the paragraph to match `worker_line`.",
    "failure_scenario": "A maintainer restores the documented rule while refactoring. My finished terminal then hides another leader's live worker again and the row is reported as safe to delete, which is the bug that commit fixed.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/CHANGELOG.md",
    "line": 18,
    "summary": "The changelog misstates what an empty `--session` does. It says 「빈 `--session` 은 없는 번호로 멈춘다」, but `session_or_fail` treats an empty value as missing and uses the session number from the environment. It stops only when the environment has none. Fix: say that an empty value is handled the same as leaving the option out.",
    "failure_scenario": "A script passes `--session \"$SID\"` with `SID` unset inside a Claude Code session and relies on the documented stop. The command instead claims the marker and writes machine state as the current session.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/README.md",
    "line": 185,
    "summary": "The README gives too narrow a meaning for exit code 3 of `conductor_note.py`. It lists only 「3 세션 번호 없음」, but `write` also returns 3 when the file cannot be written, and `show` returns 3 for a bad roadmap path, an unreadable folder or an unexpected error. Fix: list those cases as well.",
    "failure_scenario": "`show` returns 3 because the machine-state folder is unreadable. A reader following the README looks for a missing session number, which `show` never uses.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/scripts/conductor_ledger.py",
    "line": 84,
    "summary": "A malformed session number is now reported as a missing one. `session_or_fail` discards everything `resolve_session_id` writes to stderr, including the `rejected by charset/length` reason. Fix: capture that text and, when the value was rejected, include a Korean reason in the `Fail(3)` message.",
    "failure_scenario": "`DEVBREW_SPEC_DISTILL_SESSION_ID` is set to a value with a space. `ledger claim` says 「세션 번호를 얻지 못했다 — --session 을 주거나 Claude Code 세션 안에서 부른다」, with no hint that a value was found and refused.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/references/conducting-resume.md",
    "line": 22,
    "summary": "The resume guide carries justification text that the repo rules keep out of files the model acts on. Line 22 explains why the first condition exists and that it was not measured, instead of giving an instruction. Fix: delete the line, since the condition at line 17 already says what to do, and keep the reason in the design doc or changelog.",
    "failure_scenario": "Breaks `CLAUDE.md`, Forbidden Patterns, Self-narrating artifact: 「근거와 이력은 CHANGELOG·PR·리뷰에 남기고 산출물에는 행동에 필요한 것만 둔다.」 The offending line is 「하니스의 하위 agent 와 백그라운드 셸의 알림이 비운 뒤의 대화에 닿는지는 재지 못했다 — 그래서 첫 조건이 있다. 닿는다는 기록이 생겨도 첫 조건은 둔다.」",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/references/roadmap-ontology.md",
    "line": 38,
    "summary": "The map of conductor state was not updated for the two files this change adds. `roadmap-ontology.md` has no entry for the position note (`position.md`) or the design dialogue record (`design-dialog.md`). Its machine-state row still says only 「쌓인 기록」 cannot be rebuilt, which is no longer true. Fix: add both files with their owner, writer and links, and correct that sentence.",
    "failure_scenario": "Breaks `CLAUDE.md`: 「산출물 · 상태가 얽히면 객체 · 링크 · 속성 · 주인을 적어 진입점에서 따라가게 한다(철학 P5).」 Someone clearing a machine-state folder follows line 38, commits only the pending records and deletes the rest, losing the position note's open questions and next step.",
    "severity": "nit"
  }
]
```