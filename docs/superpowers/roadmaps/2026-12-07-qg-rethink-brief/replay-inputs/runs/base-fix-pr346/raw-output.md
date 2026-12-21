```json
[
  {
    "file": "plugins/spec-distill/scripts/merge_check.py",
    "line": 417,
    "summary": "The pre-merge suite check can report no new failures (exit 0) when the merge breaks a unittest file's import. `assign` now imports each unittest file in the merged copy and marks any it cannot import as `unclaimed`. `assignment()` then drops those rows before either side runs. Fix: treat a test-named file that was dropped because its import or the setup failed as a failure or an unmeasured unit (exit 1 or 4), or take the claim from the base copy as well.",
    "failure_scenario": "No test_command is configured. A branch renames a helper that tests/test_foo.py imports, and other test files still load. Before this change the file was claimed from its text, the base passed, the merged copy failed, and the check returned NEW_REGRESSION with exit 1. Now the merged-copy import raises ImportError, the row is filtered out, and the check prints '판정: 새 실패 없음' with exit 0. The only trace is a generic 'N개 중 M개만 러너가 맡았다' note. A failed `uv sync` in the merged copy drops every unittest file the same way if a shell runner is also present.",
    "severity": "important"
  },
  {
    "file": "shared/test-selection/run-test-selection.sh",
    "line": 207,
    "summary": "A change that breaks a unittest module's import is no longer reported as a regression in the differential test. The new probe runs only on the HEAD tree, and any import exception makes the file `unclaimed`, so neither axis runs it. Fix: when the probe fails to import, fall back to the old text check or probe the baseline tree, so the file is still claimed and fails on HEAD.",
    "failure_scenario": "A PR removes a function that tests/test_api.py imports at the top. The baseline passes and HEAD cannot import the module. Previously HEAD exited 1, giving NEW_REGRESSION, new_failures 1 and a `defect` verdict. Now the output is new_failures 0, confirmed_product_defect false and a `silent-drop` cause, so the run ends as not-certified and the broken test is missing from the '차등 회귀' fix list.",
    "severity": "important"
  },
  {
    "file": "shared/test-selection/run-test-selection.sh",
    "line": 239,
    "summary": "A unittest file whose tests are all skipped in `setUpClass` or `setUpModule` is now recorded as an error instead of a pass. `UT_RUN` exits 5 whenever `testsRun == 0`, but unittest does not count tests in `testsRun` when the class or module fixture raises `SkipTest`. Fix: return 5 only when `testsRun == 0` and `res.skipped` is empty, which is the rule Python 3.12 itself uses.",
    "failure_scenario": "tests/test_docker.py has `setUpClass` raise `unittest.SkipTest('docker not installed')`. On a machine without docker, `python -m unittest` exits 0 (OK, skipped=1). The new runner exits 5 on both axes, both rows become `error`, `error-axis` is added to degrade_causes, and an otherwise clean run cannot be certified.",
    "severity": "important"
  },
  {
    "file": "shared/test-selection/run-test-selection.sh",
    "line": 208,
    "summary": "A unittest module that skips itself at import time is now dropped as untestable. The probe catches `BaseException`, so a module-level `raise unittest.SkipTest(...)` counts as a failed import and the file becomes `unclaimed`. Fix: catch `unittest.SkipTest` separately and treat the file as claimed and skipped.",
    "failure_scenario": "tests/test_redis.py (no `__init__.py`) does `try: import redis` / `except ImportError: raise unittest.SkipTest('no redis')` and defines a TestCase class. Before, it was claimed and `unittest discover` reported one skipped test with exit 0. Now the probe writes 'no import SkipTest', the file is `unclaimed`, and the differential result is degraded with `silent-drop`.",
    "severity": "important"
  },
  {
    "file": "shared/test-selection/run-test-selection.sh",
    "line": 409,
    "summary": "Changing a shared test helper can now pass as fully covered when the tests that use it never ran. A changed non-test file under `tests/` becomes `support` as soon as one claimed test sits directly in a folder on its path. Tests in sibling or child folders are neither added nor reported. Fix: keep a degrade cause or a visible notice when test files exist below the support file's test folder but were not selected, or include them.",
    "failure_scenario": "A PR breaks tests/conftest.py. The repo has tests/test_smoke.py, which is unaffected, and tests/unit/test_*.py, which use the broken fixture. Only test_smoke.py is added and passes, conftest.py is marked `support`, and degrade_causes stays empty, so the differential axis is clean. Before this change conftest.py was `unclaimed` and the run ended with `silent-drop`.",
    "severity": "important"
  },
  {
    "file": "shared/test-selection/run-test-selection.sh",
    "line": 400,
    "summary": "A shell test with a free-form name can be switched off or deleted without the differential test noticing. The shell runner treats any executable `tests/*.sh` as a test, but `support_split` decides by file name only, so a script that loses its execute bit or is removed becomes `support`. Fix: before calling a `tests/*.sh` file `support`, check whether it was executable in the baseline tree, and keep it `unclaimed` if it was.",
    "failure_scenario": "tests/check_release.sh is an executable test on the baseline. A PR runs `chmod -x` on it or deletes it, and tests/test_other.sh is still claimed in the same folder. The file is now assigned `support`, is not run on either axis, and adds no degrade cause. Previously the same change produced `unclaimed` and `silent-drop`.",
    "severity": "important"
  },
  {
    "file": "shared/test-selection/compute-test-scope-candidates.sh",
    "line": 99,
    "summary": "Editing an executable shell test with a free-form name now pulls in every test-named file in its folder, and an untouched file there can cost the run its certification. The script treats any changed file under `tests/` without a test-style name as a support file, even when the shell runner claims it as a test. Test-named files that no runner can run are then added too and end up `unclaimed`. Fix: do not expand for files the shell runner claims, and do not count files added only by the expansion as `unclaimed`.",
    "failure_scenario": "The repo has no make, npm or cargo runner. A PR edits tests/check_release.sh, which is executable, and tests/test_payload.json sits unchanged beside it. Before, the only candidate was check_release.sh, it ran, and the axis was clean. Now test_payload.json matches `^test_`, is added as a candidate, no runner claims it, and the result gets `silent-drop`, so the verdict is not-certified because of a file the PR never touched.",
    "severity": "important"
  },
  {
    "file": "shared/suite-lock/suite_lock.py",
    "line": 149,
    "summary": "A caller waiting for the suite lock can fail at once with a 'not a lock' error while the lock is simply being released. `lock_shaped` lists `owner` and then stats it. If the holder's `rmtree` removes `owner` in between, it returns False, and if the folder has not been removed yet `take` raises `Busy(stuck=True)`. Fix: when `lock_shaped` fails because an entry vanished, loop and look again, and raise stuck only when a foreign entry is actually seen.",
    "failure_scenario": "`merge_check.py --wait 600` polls at the moment another suite finishes. `listdir` returns ['owner'], the holder unlinks it, `lstat` raises FileNotFoundError, and the directory still exists just before its rmdir. `take` raises stuck, and merge_check stops with exit 3 and '잠금 자리에 잠금이 아닌 것이 있다' instead of taking the lock that was about to be free.",
    "severity": "important"
  },
  {
    "file": "plugins/quality-gates/skills/quality-pipeline/SKILL.md",
    "line": 672,
    "summary": "One missing or mistyped end value from the re-critic now throws away its whole review and the run's certification, with no second try. The synthesizer counts the re-critic as dead unless all four 16-character slot values appear in its response, and this step says it is called only once. The other reviewers that get this check can be called again after a mismatch. Fix: check the re-critic's response with `qg_nonce.py check` before Step 3.9 and, on a mismatch, write new slot copies and call it once more.",
    "failure_scenario": "The re-critic reads all four files, rejects two false positives, and returns a valid `qg-recritic` block, but copies only three of the four `qg-slot-end:` lines. `load_recritic` returns dead with '끝 값 없음'. Its verdicts are dropped, the two false positives stay as blocking findings, and the adjudication angle is absent. Before this change the same response was accepted.",
    "severity": "important"
  },
  {
    "file": "plugins/quality-gates/scripts/qg_nonce.py",
    "line": 287,
    "summary": "When a reviewer's diff is split into bundles, a changed file left out of every bundle is never reviewed and nothing says so. The model picks each bundle's file list, and `check_reviewer` only confirms that the bundles which exist were read to the end. The gap was there when bundles were written by hand, but this check now reports the reviewer as `ok`. Fix: compare the files in all of a reviewer's bundle copies with the files in `review-i1.diff`, and fail when one is missing.",
    "failure_scenario": "A 60-file diff is split into three bundles for the security reviewer, and src/auth/session.py is not copied into any of the lists. Each `split` call succeeds and each response carries its end values. `check-reviewer` prints 'security: ok', the angle file says `security: filled`, and the run can be certified clean although no security review saw that file.",
    "severity": "pre_existing"
  },
  {
    "file": "plugins/quality-gates/scripts/intent_critic.py",
    "line": 1096,
    "summary": "Intent-critic questions can show and store escaped text such as `&lt;!--` instead of the original `<!--`. The reviewer now copies from slot files where `<!` was replaced. `_identity` and `_prior` undo the escaping for matching, but `_question_record` saves `target_source`, `target_id`, `quote`, `label` and `question` as received. `_changed_observation` does the same with `previous`. Fix: pass these fields through `io_.unescape_markers` when building the record.",
    "failure_scenario": "The origin document contains the line `<!-- keep this header -->` and the reviewer quotes it. The question shown to the user, and the stored record, read `&lt;!-- keep this header -->`, which does not match the source document when searched for.",
    "severity": "nit"
  },
  {
    "file": "docs/superpowers/specs/2026-11-24-qg-planted-text-suite-lock-design.md",
    "line": 403,
    "summary": "The new design document has no section naming where the tests go, which the repo-root CLAUDE.md requires. Its headings go from '## Files to Modify' to '## Verification Plan', and the phrase '테스트할 자리' appears nowhere in the file. Fix: add a '## 테스트할 자리' section and list it in the table of contents.",
    "failure_scenario": "Breaks the CLAUDE.md rule: \"설계문서에 `## 테스트할 자리` 절을 두고, 테스트는 그 자리에 하나씩 쓴다 — 실패를 먼저 본다.\"",
    "severity": "nit"
  }
]
```