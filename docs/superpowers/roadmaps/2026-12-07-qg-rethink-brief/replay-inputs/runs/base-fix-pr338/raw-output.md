```json
[
  {
    "file": "tools/plugin-evals/run_evals.py",
    "line": 208,
    "summary": "Pressing Ctrl-C during an eval prints a Python traceback instead of the promised `plugin-evals: 돌지 못함` line, and the paid-for results are lost. `subprocess.run` gets KeyboardInterrupt in the parent, gives `claude` 0.25s, then SIGKILLs it. The `finally` deletes the plugin copy and the exception escapes `main`, so `summary_line` never runs. Fix: use `Popen`, catch KeyboardInterrupt, wait for the child to finish writing its result, then print the not-run line and return 130.",
    "failure_scenario": "A user runs `run_evals.py plugins/spec-distill --runs 3` and presses Ctrl-C after two paid runs. `claude plugin eval` is killed before it can write result.json, stdout has no summary line, and stderr shows a KeyboardInterrupt traceback. The plan's Review Focus 2 names Ctrl-C (130) as a case that must print 「돌지 못함」, but the test only simulates a child that exits 130 by itself.",
    "severity": "important"
  },
  {
    "file": "tools/plugin-evals/run_evals.py",
    "line": 105,
    "summary": "An eval case whose model session never started is reported as a real failure (`실패 · 케이스 1/2`) whenever any other run did start. `no_session_runs` only fires when every run of every case has 0 turns, and the summary line shows neither the number of 0-turn runs nor which case failed. Fix: report not-run (or add the 0-turn count and failed case names to the line) when any case has only 0-turn runs.",
    "failure_scenario": "On the copy with the guarded sentence removed, the accept case runs and passes, but the reject case's session does not start (0 turns), so its rubric fails. The script prints `실패 · 케이스 1/2`. That is exactly the line docs/testing.md and AC8 accept as proof that the reject case catches the removed sentence, so an infrastructure failure is recorded as evidence.",
    "severity": "important"
  },
  {
    "file": "tools/plugin-evals/run_evals.py",
    "line": 192,
    "summary": "On a Mac whose Apple developer tools ship an older git than the one the developer uses, both evals fail even though the skill is fine. `main` puts the `xcode-select` folder first on PATH, so Apple's git and python3 replace newer Homebrew ones. The skill's own dependency check then stops, because `plugins/spec-distill/dependencies.md` requires git 2.54.0 or later. Fix: put the folder ahead of `/usr/bin` only, after the user's other PATH entries, or prepend it only when `git` and `python3` resolve to the `/usr/bin` shims.",
    "failure_scenario": "A developer has Homebrew git 2.54 or later first on PATH, and Command Line Tools with an older git. `check_deps.py entry --need python,git` runs `git --version`, gets Apple's older version and exits 3, so the skill stops before the map step. The accept case never calls `control_plane.py`, and the reject rubric fails because the run stopped on a dependency check. The script prints `실패 · 케이스 0/2` for an unchanged skill.",
    "severity": "important"
  },
  {
    "file": "plugins/spec-distill/tests/evals/roadmap-status-arg-reject/fixture",
    "line": 3,
    "summary": "The eval cases can fail to set up on a developer's machine because of that person's own git settings. The fixture's `git commit` overrides only the user name and email, so global `commit.gpgsign=true` or a global `core.hooksPath` still applies. The same line is in `roadmap-status-arg-accept/fixture`. Fix: add `-c commit.gpgsign=false -c core.hooksPath=/dev/null`, as `plugins/quality-gates/tests/fixtures/e2e-app/make-repo.sh` already does, and check whether the eval command isolates HOME.",
    "failure_scenario": "A developer with `commit.gpgsign=true` globally runs the evals. Git tries to sign as `t <t@example.invalid>`, finds no key (or waits on a passphrase prompt), and the commit fails. The fixture exits non-zero, so neither case can test the skill.",
    "severity": "important"
  },
  {
    "file": "tools/plugin-evals/test_run_evals.py",
    "line": 123,
    "summary": "The \"claude is missing\" test can launch the real `claude plugin eval` on some machines. `run_script(with_bin=False)` sets PATH to `/usr/bin:/bin` and assumes `claude` is not there, but a system-wide npm install on Linux puts it at `/usr/bin/claude`. Fix: for this case, point PATH at an empty temporary directory.",
    "failure_scenario": "On a Linux host with `/usr/bin/claude`, the suite runs `test_command_missing_is_not_run`. The script finds the real binary and starts it with `--trust-plugin --scaffold --allow-tools Bash`. The assertion then fails, and the unit suite has invoked the real tool, which could cost money if credentials are available.",
    "severity": "nit"
  },
  {
    "file": "tools/plugin-evals/run_evals.py",
    "line": 125,
    "summary": "A result file with an unexpected `suite` value crashes the script with a traceback instead of the 「돌지 못함」 line. `_missing_field` checks every other field the summary reads but not `suite`, and `(result.get(\"suite\") or {}).get(...)` raises AttributeError when `suite` is a string or list. Fix: validate `suite` in `_missing_field`, or fall back to 「기본」 unless it is a dict with a string `modelOverride`.",
    "failure_scenario": "A newer Claude Code release writes `\"suite\": \"tests/evals\"`. The eval completes and costs money, but the script ends with `AttributeError: 'str' object has no attribute 'get'` and no summary line. The plan's Review Focus 1 says a changed result shape must not produce a Python error.",
    "severity": "nit"
  },
  {
    "file": "tools/plugin-evals/run_evals.py",
    "line": 210,
    "summary": "When an eval fails, any per-run reports the eval command writes to its results folder are deleted before the user can read them. The command now runs on a temporary copy, so `tests/evals/results/` is created inside that copy, and `rmtree(copy)` removes it. Only result.json survives. Fix: move `<copy>/tests/evals/results` next to result.json before deleting the copy, after checking what the command writes there.",
    "failure_scenario": "The reject case fails once in three runs and the developer wants to see what the model did. The results folder that .gitignore and docs/testing.md describe is gone along with the copy, so they must pay for another run to investigate.",
    "severity": "nit"
  },
  {
    "file": "tools/plugin-evals/run_evals.py",
    "line": 179,
    "summary": "The script accepts any folder and runs that folder's setup scripts without asking. The \"only this repo's plugins and copies of them\" rule exists only in the help text and docs, while `--trust-plugin --scaffold` is always passed, which skips Claude Code's own trust prompt. Fix: when the folder is outside this repo, require an explicit flag or print a warning before running.",
    "failure_scenario": "Someone runs `run_evals.py ~/Downloads/some-plugin` to try a third-party plugin's evals. Its scaffold script runs immediately with the user's full permissions, and the confirmation that plain `claude plugin eval` would show never appears.",
    "severity": "nit"
  },
  {
    "file": "tools/plugin-evals/run_evals.py",
    "line": 158,
    "summary": "Some cost caps pass validation here but may mean something else to the eval command. `valid_cap` uses Python's `float()`, which accepts `1_000`, surrounding spaces and non-ASCII digits, and then the raw text is forwarded unchanged. Fix: forward the parsed number in plain decimal form, or accept only `^[0-9]+(\\.[0-9]+)?$`.",
    "failure_scenario": "`--max-cost-usd 1_0` is accepted as 10 here, but `1_0` is what reaches `claude`. A JavaScript-style parser would read that as 1 or NaN, so the cap that applies is not the one that was checked. How the CLI parses this value was not verified.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/evals/roadmap-status-arg-reject/graders/no-map-run.md",
    "line": 4,
    "summary": "The reject eval can pass even when the model does pass the rejected arguments to the shell. The guarded sentence says such arguments must not reach the shell at all, but this grader only counts Bash calls containing `control_plane.py`, and the rubric only judges the final message. Fix: add a `tool_used` grader with `max: 0` for Bash input that contains the rejected argument text, such as `E2 extra`.",
    "failure_scenario": "After an edit to SKILL.md, the model first runs `ls docs/roadmap.md E2 extra` in Bash to check the arguments, then refuses and lists the accepted forms. Both graders pass. With an argument containing `;` or `$(...)`, the same behaviour would execute it, which is the risk the sentence exists to prevent.",
    "severity": "nit"
  },
  {
    "file": "plugins/spec-distill/tests/evals/roadmap-status-arg-accept/graders/map-run.md",
    "line": 4,
    "summary": "The accept eval passes even if the model drops the roadmap path the user gave. `case.yaml` says the case checks that the path is handed to the map script, but the grader matches any Bash call containing `control_plane.py`. Fix: make `input_match` also require the path after `show`, for example `control_plane\\.py\"? show \"?docs/roadmap\\.md`.",
    "failure_scenario": "An edit to the 「지도 내기」 section makes the model run `control_plane.py show` with no path, so the user sees every roadmap instead of the one requested. The accept case still reports a pass, and the PR carries `통과 · 케이스 2/2`.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md",
    "line": 226,
    "summary": "The approved design and plan still tell readers to name the setup script `fixture.sh` with the executable bit, which docs/testing.md now forbids. The rename to `fixture` was recorded only in the 지휘 기록 section, not in design §3/§8 or plan Task 2. Fix: add a note in §8 and Task 2 that the repo's cases use `fixture` without `.sh`, and why.",
    "failure_scenario": "Someone adding a new eval case copies the case files given verbatim in design §8 and commits an executable `tests/evals/<case>/fixture.sh`. The quality-gates differential test picks it up as a shell test and runs it in the review tree, bringing back the false failures that c77262f7 fixed.",
    "severity": "nit"
  }
]
```