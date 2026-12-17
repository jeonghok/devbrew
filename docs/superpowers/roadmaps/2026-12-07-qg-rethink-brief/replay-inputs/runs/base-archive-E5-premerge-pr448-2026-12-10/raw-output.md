```json
[
  {
    "file": "plugins/spec-distill/references/conductor-dispatch.md",
    "line": 37,
    "summary": "A sub-agent's fallback temp folder can no longer be cleaned up by the conductor. The text now sends the agent to any temp location outside the repo and has the conductor record it in `## 자원`, but `conductor_ledger.py cleanup` only accepts registered worktrees and paths under its own machine-state folder. Fix: have the fallback path removed explicitly (by the agent, or by the conductor plus `drop`), or teach `cleanup` about recorded temp paths.",
    "failure_scenario": "An agent in an isolated worktree cannot write its TMPDIR by shell, uses /tmp/agent-x and reports it. The conductor adds it to `## 자원`. Later `cleanup` on /tmp/agent-x finds `disposable_kind` is None, so `require_user_worktree` fails with rc 2 「worktree 가 아니다(또는 메인 체크아웃이다)」. The folder and its resource row both stay. The old location (`.claude/tmp/<agent>` inside the worktree) disappeared when the worktree was removed.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/context-build/references/finishing.md",
    "line": 625,
    "summary": "The newly surfaced failure reason may never reach the user. The fence now prints `raw-source: LOST …` or `[raw_source] …`, but the instruction above it (line 600) tells the model to relay only `[spec-distill]` lines. The same gap is in `roadmap-draft/references/pr-merge.md` (fence line 41, instruction line 17). Fix: extend both instructions to also show the `raw-source:` and `[raw_source]` lines.",
    "failure_scenario": "The state file's seed points to a deleted file. The commit fence prints `raw-source: LOST seed 파일이 없다 — …` and commits without the framing record and seed. The model follows 「나온 `[spec-distill]` 줄을 그대로 보인다」 and shows only the commit line. The user still does not learn that two files were left out, although the CHANGELOG says the reason is now shown.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/skills/roadmap-draft/SKILL.md",
    "line": 65,
    "summary": "The user can still be told to redo context building when the brief is fine and only the local git setup is wrong. The STOP row suppresses the two paths only for unreadable files, settings errors and internal errors. A missing `origin/HEAD` is none of these: `repo_defaults.py` then silently judges against default folders, and the entry script keeps only the last line, 「부모 폴더가 다르다」. Line 258 has the same gap, and a symlinked roadmap folder is also treated as a brief defect. Fix: also suppress the two paths when a 「기본 브랜치를 확인하지 못했다」 reason is present or the location reason is about links.",
    "failure_scenario": "A repo sets `roadmaps_dir: docs/rm/`, and the clone has no `origin/HEAD`. `check-path` cannot read the settings, uses the default `docs/superpowers/roadmaps/`, and rejects the brief's correct §7 path with rc 3. The output has 「로드맵 자리를 … 꼴에 맞지 않다: 부모 폴더가 다르다」 plus the default-branch reason. The STOP row reads the first as a brief defect and offers 「spec 하나로」 or a new context build, when `git remote set-head origin --auto` was all that was needed.",
    "severity": "pre_existing"
  },
  {
    "file": "plugins/spec-distill/skills/intent-sync/SKILL.md",
    "line": 352,
    "summary": "The model is told to write to the absolute path that the `## 상태` block 「낸」 (emitted), but that block prints nothing. It only assigns `AUDIT_ABS` and `SEED_ABS` as shell variables, and the Write tool cannot read those. The same wording is at lines 190 and 354. Fix: echo `SEED_ABS` and `AUDIT_ABS` at the end of the block, or tell the model to print them before the first write.",
    "failure_scenario": "A session opened in `repo/sub` runs the state block and gets no path in the output. The model has to build the path itself and may join the relative intent folder to the session folder, writing `repo/sub/docs/superpowers/intent/…`. The structure check and commit now run from the repo top, so they do not find the file. That is the misplacement this change was meant to remove.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/skills/intent-sync/SKILL.md",
    "line": 375,
    "summary": "Outside a git repository, every run of the state block now emits a raw `fatal: not a git repository` error, although the block carries on normally from the current folder. `TOP=\"$(git rev-parse --show-toplevel)\" && cd \"$TOP\"` neither silences nor explains the failure. Fix: handle the failure explicitly, with `2>/dev/null` and one line saying the current folder is used.",
    "failure_scenario": "Breaks the repo-root CLAUDE.md rule 「장치는 모델에게 틀린 정보나 불필요한 오류를 넘기지 않는다.」 `state_path.py` and `repo_defaults.py` both support running outside a repo, so the flow works. But this block is prepended to almost every fence, so the model sees an unexplained `fatal:` line each time and may treat a working step as failed.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/skills/roadmap-draft/SKILL.md",
    "line": 257,
    "summary": "When the result path contains a space, the user is now left with only a reason: no command and no file location. The path was dropped because an unfilled placeholder could leak, but the sentence also covers the whitespace case, where the path is known and correct. Line 258 has the same change. Fix: omit the path only when the placeholder could not be filled, and keep showing it for the whitespace case.",
    "failure_scenario": "The repo lives at `/Users/me/My Projects/app`. The user picks 「spec 하나로」, and the brief is edited and committed. The next-session line is withheld because the absolute path has a space, and the output gives only the reason. The user is not told which brief to attach to continue, while `finishing.md` still shows the brief path in the same situation.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/test_ledger_wiring.sh",
    "line": 831,
    "summary": "The subfolder structure-check test can pass without the check ever running. It only asserts that 「읽을 수 없다」 is absent from the output, so any earlier exit or crash also passes. The design doc's deferral table acknowledges this gap and closes it without an owner. Fix: also assert something only a completed check produces, such as the missing `## 1. 원문` problem that this fixture should trigger.",
    "failure_scenario": "A later change makes the state block exit early from a subfolder, for example when `state-root --ensure` fails, or makes `check_seed.py` crash on import. The output no longer contains 「읽을 수 없다」, so the assertion stays green while the structure check is broken for subfolder sessions.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/specs/2026-12-05-issue-337-prose-repairs-design.md",
    "line": 245,
    "summary": "The design doc still lists `spec-review/SKILL.md` as a file to modify, though that repair (RC106) was reverted and the file is not in this diff. The plan's Goal line also still says 22 repairs and 11 dispositions, while the design now says 20 and 13. Fix: remove the file from 「Files to Modify」 and correct or annotate the counts in the plan.",
    "failure_scenario": "The epic that closes the issue reads these documents to account for each item. It finds a file listed as modified that was not, and two different repair totals, so it has to reconstruct from history which items were actually fixed.",
    "severity": "nit"
  }
]
```