# 전체 테스트를 나눠 동시에 돌리기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `tools/suite/run-all.sh` 가 테스트 파일을 넷씩 동시에 돌려 전체 테스트 한 번을 1시간 안에 끝낸다.

**Architecture:** `run-all.sh` 는 돌릴 파일의 목록을 만들고 `xargs -P` 로 `run_one.sh` 를 띄운 뒤 결과를 차례대로 모은다. `run_one.sh` 는 파일 하나를 돌려 결과를 파일로 남긴다. 실패한 파일은 끝난 뒤 하나씩 다시 돌고, 동시에 돌 때만 난 실패는 `알림: ` 줄이 된다. `merge_check.py` 와 `merge_prep.py` 가 그 줄을 사람에게 보인다.

**Tech Stack:** bash 3.2 · BSD/GNU `xargs` · Python 3 표준 라이브러리(unittest)

**Spec:** `docs/superpowers/specs/2026-12-25-suite-parallel-design.md`

## Global Constraints

- bash 3.2 와 macOS 기본 도구로 돈다. 새로 설치하는 것이 없다. 변수 바로 뒤에 한글이 오면 `${v}` 로 쓴다.
- 실패 줄 `FAILED <대상>: <이름>` 과 `SUITE_ONLY_FAILED_FILE` 목록의 꼴, 대상 이름(파이썬은 폴더)을 바꾸지 않는다. 이름이 없는 파이썬 실패만 이름 앞에 파일 이름이 붙는다.
- 동시에 도는 수의 기본은 4, `SUITE_JOBS` 로 바꾼다. 실패한 파일이 10개를 넘으면 다시 돌리지 않는다.
- 알림은 표준 오류에 `알림: ` 으로 시작하는 줄이다. 그 아래 출력은 줄마다 `    | ` 를 붙인다.
- `run-all.sh` 의 셸 목록 줄은 `< <(find … |` 꼴을 지킨다(`shared/tests/test_shell_tests_executable.sh` 가 글자로 뽑는다).
- 브랜치에서 `plugin.json` 의 판을 고치지 않는다. `plugins/spec-distill/CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
- 커밋 글은 한국어(`<type>(<scope>): …`)이고 끝줄은 실행하는 세션의 안내를 따른다.
- 전체 테스트를 다른 전체 테스트와 겹쳐 돌리지 않는다. 돌리기 전에 `python3 tools/suite/suite_peers.py` 가 `0` 인지 본다.

## Review Focus

- 한 파일이 처음과 다시 돌 때 서로 다른 이름으로 실패한다 — 둘째 이름은 `FAILED`, 첫 이름은 알림이다(Task 3).
- 테스트가 자기 프로세스 묶음을 죽인다(`kill 0`) — 멈춰 기다리지 않고, 결과를 남기지 못한 파일이 모두 `FAILED` 로 나온다(Task 2).
- 다시 돌리는 중에 멈춘다 — 그때도 남는 프로세스가 없다(Task 3).
- 파일 이름에 빈칸이 있다 — 한 번 돌고 이름이 그대로 나온다(Task 2).
- 하위 패키지에 같은 이름의 파이썬 파일이 있다 — 두 파일의 테스트가 모두 한 번씩 돈다(Task 2).

## 지우는 테스트

`docs/testing.md` 의 표다. 이 계획의 승인이 이 표의 승인이다. 모듈별 시간을 셈하던 코드가 없어져 지킬 동작이 사라진다. 보안 확인은 섞여 있지 않다.

| 테스트(`tools/suite/test_suite_timing.py`) | 판정 | 지키던 것 | 겹침 상대 |
|---|---|---|---|
| `UnittestDirTimingTests` 의 `test_pymod_lines_per_module` · `test_import_failure_module_keyed_by_file` · `test_teardown_time_charged_to_own_module` · `test_last_module_teardown_kept` · `test_setupclass_failure_module_has_line` · `test_nested_package_import_failure_key` · `test_dot_slash_start_same_keys` · `test_module_without_file_key` · `test_result_class_usable_without_runner` | 지우기(동작이 사라짐) | 한 폴더를 도는 동안 모듈마다 걸린 시간을 바르게 나눈다 | 열어 봤다. 파일마다 재는 것은 `test_ac2_lines_and_same_stdout` 이 본다 |
| 〃 의 `test_stdout_and_rc_same_with_and_without_var` · `test_var_not_inherited_by_tests` · `test_relative_path_refused` · `test_unwritable_path_noted_once` · `test_unencodable_key_notes_once_and_does_not_raise` · `test_write_timing_encoding_failure_writes_nothing` | 지우기(동작이 사라짐) | 폴더 러너가 시간 기록 변수를 안전하게 다룬다 | 열어 봤다. 변수는 `run-all.sh` 만 읽는다 — `test_ac27_nested_runner_single_start` · `test_ac27_relative_path` · `test_ac4_unwritable_file` |
| 〃 의 `test_deleted_cwd_same_as_old_runner` | 줄이기(기록 변수 부분만) | 작업 폴더가 지워져도 옛 러너와 같게 끝난다 | 변수 없이 견주는 단언은 남긴다 |
| `RunAllTimingTests.test_python_runner_notice_surfaced` | 지우기(동작이 사라짐) | 폴더 러너의 시간 기록 알림이 표준 오류로 나온다 | 없음 — 그 알림이 없어진다 |

## File Structure

| 파일 | 맡는 일 |
|---|---|
| `tools/suite/run-all.sh` | 목록 만들기 · 띄우기 · 멈추기 · 다시 돌리기 · 차례대로 내기 |
| `tools/suite/run_one.sh`(새로) | 파일 하나 돌리기 · 실패 줄 만들기 · 임시 폴더 · 그 파일의 시간 |
| `tools/suite/suite_lib.sh`(새로) | 위 둘이 함께 쓰는 시간 기록 함수(`write_note` · `peers_note` · `stamp_read`) |
| `tools/suite/run_unittest_dir.py` | 파이썬 파일 하나(또는 폴더)를 돌린다. 시간은 재지 않는다 |
| `tools/suite/test_suite_parallel.py`(새로) | 동시에 돌기 · 다시 돌리기 · 멈추기 |

---

### Task 0: 자리 맞추기

- [ ] **Step 1:** #526 과 #540 이 머지됐는지 본다(`gh pr view <번호> --json state`). 하나라도 아니면 멈춘다.
- [ ] **Step 2:** `git fetch origin && git merge origin/main`. 그다음 이 계획이 가리키는 함수가 있는지 본다: `run-all.sh` 의 `tmp_open` · `tmp_close` · `emit` · `timing_mark` · `py_target` · `only_present`, `merge_check.py` 의 `_compare_command` · `_keep_into` · `report`, `merge_prep.py` 의 `check_suite` · `check` · `main`. 이 계획은 #540 의 `e8bee0319` 와 #526 의 `02d2a07ee` 를 읽고 썼다. 달라진 자리가 있으면 계획을 그 자리에 맞춰 고치고 커밋한 뒤 간다. 다룰 수 없게 달라졌으면 사용자에게 알린다.

### Task 1: 한 사본에서 넷씩 돌려 보기

아무것도 고치기 전에, 지금 테스트들이 한 사본에서 함께 돌 수 있는지 본다.

**Files:** 없음(임시 스크립트는 세션의 scratchpad 에 둔다). 부딪치는 테스트가 나오면 그 테스트 파일만 고친다.

- [ ] **Step 1:** 임시 스크립트로 셸 · node 파일과 파이썬 파일(`python3 tools/suite/run_unittest_dir.py <폴더> <파일 이름>`)을 이름순으로 `xargs -0 -n 1 -P 4` 에 넣는다. 파일마다 빈 `TMPDIR` · 빈 `CLAUDE_CONFIG_DIR` · `PYTHONDONTWRITEBYTECODE=1` 과 지금 `run-all.sh` 머리와 같은 로캘(`LC_COLLATE=C` · UTF-8 `LC_CTYPE`, `LC_ALL` 없음)을 주고 종료 코드 · 출력 · 걸린 초를 파일로 남긴다.
- [ ] **Step 2:** 배경에서 한 바퀴 돈다(1시간 안팎). 끝나면 `git status --short` 가 비었는지 본다.
- [ ] **Step 3:** 실패한 파일을 하나씩 다시 돈다. 혼자서는 통과한 것이 「부딪치는 테스트」 후보다. 출력으로 원인을 찾아 함께 쓰는 자리(고정된 `/tmp` 이름 · 레포 안에 쓰는 파일 · 시간 여유)를 고친다. 임시 파일 이름이나 폴더가 겹치는 단순한 원인이면 모두 합쳐 열 개까지 고치고 계속한다. 그 밖의 원인으로 고칠 파일이 셋을 넘거나, 검사를 약하게 해야 하거나, 모두 합쳐 열 개를 넘으면 멈추고 목록과 원인을 사용자에게 보인다(설계문서 B3).
- [ ] **Step 4:** 고친 것이 있으면 파일마다 커밋한다: `git commit -m "fix(tests): <파일> 이 다른 테스트와 함께 돌아도 통과하게 한다"`. 잰 시간과 실패 목록은 진행 기록에 적는다.

### Task 2: 나눠 동시에 돌고 차례대로 모은다

AC1 · AC2 · AC3 · AC4 · AC7 · AC8 · AC10 을 맡는다.

**Files:**
- Create: `tools/suite/run_one.sh` · `tools/suite/suite_lib.sh` · `tools/suite/test_suite_parallel.py`
- Modify: `tools/suite/run-all.sh` · `tools/suite/run_unittest_dir.py` · `docs/removed-tests.md`
- Test: `tools/suite/test_suite_parallel.py` · `test_suite_timing.py` · `test_suite_only_failed.py` · `test_suite_leftovers.py` · `plugins/spec-distill/tests/test_merge_check.sh`

**Interfaces:**
- Produces — 상태 폴더 `STATE="$LIST.s"`(`run-all.sh` 가 만들고 EXIT 에서 지운다):
  - `units`: 줄마다 `<번호>\t<sh|py|node>\t<대상>\t<파일>`. 번호는 0 을 채운 네 자리, 지금 도는 차례 그대로다. `py` 의 대상은 폴더, 파일은 파일 이름뿐이다.
  - `conf`: 첫 줄 `run-all.sh` 의 PID, 둘째 줄 시간 기록 파일(없으면 빈 줄).
  - `<번호>.out`(지금 표준 출력에 내던 `FAILED …` 줄과 `    | ` 출력) · `<번호>.err`(「이 남긴 것」 줄) · `<번호>.done`(맨 끝에 만드는 빈 파일).
- Produces — `bash tools/suite/run_one.sh <STATE> <번호>`: 위 셋을 남기고 늘 0 으로 끝난다(255 로 끝나면 `xargs` 가 멈춘다).
- Produces — `run-all.sh` 의 `launch <동시에 도는 수> < <번호 파일>`: 파일의 번호들(NUL 로 끊음)을 띄우고 끝날 때까지 기다린다. 파이프로 넘기지 않는다 — 하위 셸에서 돌아 멈춤 신호가 듣지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `test_suite_parallel.py` 에 `RepoMixin` 을 쓰는 `ParallelTests` 를 둔다. `SUITE_FILES` 에 `run_one.sh` · `suite_lib.sh` 를 더하고, `clean_env` 가 `SUITE_JOBS` 도 빼게 한다.

```python
def test_four_run_at_once(self):
    # 파일 넷이 저마다 표시를 만들고 표시 넷이 모일 때까지 0.1초씩 최대 100번 기다린다 — 모이지 않으면 실패한다
    self.assertEqual((rc, out), (0, ""))
def test_jobs_one_runs_in_order(self):            # SUITE_JOBS=1: 시작 · 끝을 한 파일에 적으면 겹치지 않고 이름순이다
    self.assertEqual(log, ["a+", "a-", "b+", "b-", "c+", "c-"])
def test_bad_jobs_value_notes_and_uses_four(self):   # "0" · "abc" · "-1" · "2.5" · ""(빈 값은 알림 없이 4)
    self.assertEqual(err, "run-all: SUITE_JOBS 는 1 이상의 정수여야 한다 — 4 로 돈다: %s\n" % value)
    self.assertEqual(start_cols[4], "4")
def test_jobs_not_inherited(self):                # 테스트 안에서 ${SUITE_JOBS-없음} 은 「없음」
def test_output_grouped_in_same_order(self):      # 먼저 끝나는 실패(sleep 0)와 늦게 끝나는 실패(sleep 1)의 블록이 두 번 돌려 글자까지 같다
    self.assertEqual(first_out, second_out)
    self.assertEqual([l for l in out.split("\n") if l.startswith("FAILED ")], sorted_by_target)
def test_python_files_each_once(self):            # 한 폴더의 세 파일 + 하위 패키지 둘(sub1/test_same.py · sub2/test_same.py)이 이름을 파일에 적는다
    self.assertEqual(sorted(names), sorted(expected_names))   # 빠짐 · 두 번 없음
def test_nameless_python_failure_names_file(self):   # 모듈 맨 위에서 os._exit(3)
    self.assertEqual(out, "FAILED plugins/p/tests: test_dead.py rc 3(실패 표시 줄 없음)\n")
def test_filename_with_space(self):               # shared/tests/test_a b.sh 가 실패 → "FAILED shared/tests/test_a b.sh: broke"
def test_unit_without_result_is_failed(self):     # kill -9 $PPID 로 run_one 을 죽이는 테스트
    self.assertIn("FAILED shared/tests/test_kill.sh: 결과를 남기지 못했다\n", out)
def test_kill_zero_does_not_hang_or_pass(self):   # kill 0 — 60초 안에 rc 1, done 없는 대상마다 「결과를 남기지 못했다」
def test_stop_leaves_no_process(self):            # SIGINT → rc 130, SIGTERM → rc 143. run-all.sh 의 pid 하나에만 보낸다
    self.assertEqual(survivors, [])               # 테스트가 적어 둔 pid(TERM 을 무시하는 것 하나 포함)
    self.assertEqual(self.outer_dirs(), [])       # run-all.* 임시 자리도 없다
```

- [ ] **Step 2:** `python3 -m unittest discover -s tools/suite -p test_suite_parallel.py` 를 돌려 위 테스트가 실패하는지 본다(시험 레포에 복사할 새 파일이 없다는 오류가 먼저 나면 빈 파일을 만들고 다시 본다).
- [ ] **Step 3: `suite_lib.sh` · `run_one.sh` 를 쓴다.** `run-all.sh` 의 `write_note` · `peers_note` · `stamp_read` 를 `suite_lib.sh` 로, `tmp_open` · `tmp_close` · `emit` · `timing_mark` 를 `run_one.sh` 로 옮긴다. 달라지는 것만 적는다.
  - 「바퀴마다 한 번」 표시 파일은 `( set -C; : > "$LIST.warned" ) 2>/dev/null` 이 성공한 쪽만 알린다. 동시에 도는 둘이 함께 알리지 않게 하려는 것이다.
  - `emit` · `tmp_close` 는 `py` 일 때 이름이 없는 실패(rc 줄 · 임시 폴더 줄 셋)의 이름 앞에 `<파일> ` 을 붙인다. 「이 남긴 것」 줄의 대상은 `<대상>/<파일>` 이다.
  - 시간은 그 파일을 돌리기 앞과 뒤의 stamp 차다. 줄은 돌자마자 덧붙이고 대상 칸은 `py` 면 `<폴더>/<파일>` 이다.
  - `CLAUDE_CONFIG_DIR` 은 바퀴에 하나이던 것을 `"$STATE/<번호>.config"` 로 파일마다 준다. 세 종류 모두 표준 입력은 `/dev/null` 이다.
- [ ] **Step 4: `run-all.sh` 를 고친다.** 지금 반복문 넷은 돌리는 대신 `units` 에 줄을 더한다. 파이썬 폴더는 `find`(지금 `has_py_tests` 와 같은 조건)로 뽑은 파일 이름을 겹침 없이 이름순으로 한 줄씩 더한다 — `discover(폴더, pattern=이름)` 이 하위 패키지까지 보므로 이름마다 한 번이면 폴더째 도는 것과 같다. 읽지 못한 폴더는 `.out` 에 지금의 `FAILED` 줄을 쓰고 `.done` 까지 만들어 두며 띄우지 않는다. 띄우기와 멈추기는 이 꼴이다(2026-12-25 에 bash 3.2 에서 SIGINT · SIGTERM · TERM 을 무시하는 자식까지 확인했다):

```bash
XP=""
stop() {   # stop <종료 코드> — 띄운 묶음을 끝내고 나간다
  trap '' INT TERM
  if [ -n "$XP" ]; then
    kill -TERM -- "-$XP" 2>/dev/null
    i=0; while kill -0 -- "-$XP" 2>/dev/null && [ "$i" -lt 20 ]; do sleep 0.1; i=$((i+1)); done
    kill -KILL -- "-$XP" 2>/dev/null
  fi
  exit "$1"
}
trap 'stop 130' INT; trap 'stop 143' TERM
launch() {   # 배경 작업은 SIGINT 를 무시하므로 set -m 으로 묶음을 따로 만든다
  set -m
  xargs -0 -n 1 -P "$1" bash tools/suite/run_one.sh "$STATE" <&0 &
  XP=$!
  set +m
  wait "$XP"; XP=""
}
```

  `xargs -n 1` 은 번호를 맨 뒤에 붙인다. Task 3 의 다시 돌리기 표시는 환경이 아니라 번호 글자(`<번호>.r`)로 넘긴다. 다 돈 뒤 `units` 차례로 `.out` 을 `$LIST` 에, `.err` 를 표준 오류에 낸다. `.done` 이 없으면 `FAILED <대상>: 결과를 남기지 못했다`(`py` 는 `<파일> 결과를 남기지 못했다`)를 낸다. 시작 줄 끝에 다섯째 칸으로 동시에 도는 수를 더한다. 머리 주석에 `SUITE_JOBS` 를 적고, 세 변수는 테스트에게 물려주지 않는다고 고친다.
- [ ] **Step 5: `run_unittest_dir.py` 를 줄인다.** `main(argv)` 는 폴더와 패턴을 받아 `defaultTestLoader.discover` 와 `TextTestRunner(stream=sys.stdout, verbosity=1)` 로 돌고, `SUITE_ONLY_FAILED_FILE` 을 환경에서 빼는 것은 그대로 둔다. 시간을 재던 함수 · 클래스 · `SUITE_TIMING_FILE` 처리를 지운다.
- [ ] **Step 6: 있는 테스트를 맞춘다.** 위 「지우는 테스트」 표대로 지우고 `docs/removed-tests.md` 에 표의 지운 줄마다 한 줄을 적는다(PR 번호는 PR 을 연 뒤 채운다). 그 밖에 바뀌는 기대값:
  - `test_suite_timing.py`: `test_ac2_…` 의 `pymod` 단언을 「`pymod` 줄이 없다」 로, `check_stamp_unavailable` 의 시작 줄을 `"start\t?\t?\t" + repo + "\t4"` 로. `test_ac3_peer_appearing_mid_round` · `test_only_end_line_write_fails_…` · `test_only_start_line_write_fails_…` 는 `SUITE_JOBS=1` 로 돌리고, 끝 줄의 stamp 차례는 `n == 10` 이다(시작 1 + 대상 넷 × 2 + 끝 1).
  - `test_suite_only_failed.py`: `ran` 의 `tools/x` 를 `tools/x/test_t.py` 로. 목록에 적는 대상(`tools/x: …`)과 `일부만 돌았다 — 대상 %d개` 의 수는 그대로다.
  - `test_suite_leftovers.py`: `test_py_dir_leftover_fails` 의 기대를 `"FAILED plugins/p/tests: test_u.py 임시 파일을 남겼다\n"` 과 `DETAIL` 대상 `plugins/p/tests/test_u.py` 로.
  - `test_merge_check.sh` 의 `with_runner` 복사 목록에 `run_one.sh` · `suite_lib.sh`.
- [ ] **Step 7:** `for f in timing only_failed leftovers parallel; do python3 -m unittest discover -s tools/suite -p "test_suite_$f.py"; done` · `bash shared/tests/test_shell_tests_executable.sh` · `bash plugins/spec-distill/tests/test_merge_check.sh` 가 모두 통과하는지 본다(서로 기대지 않으니 동시에 돌려도 된다).
- [ ] **Step 8:** 커밋한다: `feat(suite): 전체 테스트가 파일을 넷씩 동시에 돌린다 (#405)`.

### Task 3: 실패한 것을 혼자 다시 돌린다

AC5 · AC6 과, 다시 돌 때의 AC7 · AC8 · AC10 을 맡는다.

**Files:**
- Modify: `tools/suite/run-all.sh` · `tools/suite/run_one.sh`
- Test: `tools/suite/test_suite_parallel.py`

**Interfaces:**
- Consumes: Task 2 의 상태 폴더 · `launch` · `run_one.sh`.
- Produces: `run_one.sh <STATE> <번호>.r` 은 같은 파일을 돌아 `<번호>.r.out` · `.r.err` · `.r.done` 을 남기고 시간 줄의 종류를 `retry` 로 적는다. 알림 줄은 `알림: 동시에 돌 때만 실패했다 — <파일 경로>: <이름>` 과 `알림: 실패한 파일이 <n>개라 다시 돌리지 않았다(한도 10개) — 동시에 돌아서 난 실패인지는 가리지 못했다` 두 가지다. 파일 경로는 `py` 면 `<폴더>/<파일>` 이다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** 처음 한 번만 실패하는 테스트는 시험 폴더의 표시 파일이 없으면 만들고 실패하는 본문이다.

```python
def test_only_concurrent_failure_is_notice(self):
    self.assertEqual((rc, out), (0, ""))
    self.assertIn("알림: 동시에 돌 때만 실패했다 — shared/tests/test_once.sh: once\n    |   ✗ once\n", err)
def test_real_failure_stays_failed(self):          # 늘 실패 → FAILED 한 번, 알림 없음, rc 1
def test_mixed_names_in_one_file(self):            # 처음 a · b, 다시 b · c → FAILED b · c, 알림은 a 하나
def test_notice_output_cannot_look_like_failure(self):   # 처음만 실패하는 파이썬 → "FAILED (failures=1)" 로 시작하는 줄이 stdout · stderr 어디에도 없다
def test_missing_result_is_not_retried(self):      # kill -9 $PPID 는 한 번만 돌고 FAILED
def test_over_ten_failures_not_retried(self):      # 처음만 실패하는 파일 11개 → rc 1 · FAILED 11줄 · 돈 횟수 11 · 한도 알림 한 줄
def test_ten_failures_are_retried(self):           # 10개 → rc 0 · 알림 10줄
def test_jobs_one_does_not_retry(self):            # SUITE_JOBS=1: 처음만 실패해도 rc 1 · 알림 없음
def test_retry_timing_line(self):                  # 그 대상의 줄이 sh 하나 · retry 하나
def test_stop_during_retry_leaves_no_process(self):   # 다시 돌 때 오래 자는 테스트 → SIGTERM 뒤 남는 pid 없음
```

- [ ] **Step 2:** `python3 -m unittest discover -s tools/suite -p test_suite_parallel.py` 에서 위 열이 실패하는지 본다.
- [ ] **Step 3: 구현한다.** 첫 바퀴 뒤 `.out` 에 `FAILED ` 줄이 있는 번호를 모은다. `.done` 이 없는 것은 실패한 파일 수에는 세고 다시 돌리지 않는다. 동시에 도는 수가 1 이거나 모인 것이 없으면 건너뛰고, 10 을 넘으면 한도 알림만 낸다. 아니면 `launch 1` 로 `<번호>.r` 을 띄운다. `.r.done` 이 있으면 그 파일의 결과는 `.r.out` · `.r.err` 다. `.out` 의 `FAILED ` 줄 가운데 `.r.out` 에 글자가 같은 줄이 없는 것이 알림이고, 그 이름들의 알림 줄 뒤에 `.out` 의 `    | ` 줄과 `.err` 의 줄(`    | ` 를 붙여)을 한 번 싣는다. `.r.done` 이 없으면 첫 결과를 그대로 낸다.
- [ ] **Step 4:** Step 2 의 명령과 Task 2 Step 7 의 명령이 모두 통과하는지 본다.
- [ ] **Step 5:** 커밋한다: `feat(suite): 동시에 돌 때만 난 실패를 혼자 다시 돌려 가리고 알린다 (#405)`.

### Task 4: 스위트 대조와 리더의 확인이 알림을 보인다

AC9 를 맡는다.

**Files:**
- Modify: `plugins/spec-distill/scripts/merge_check.py` · `merge_prep.py` · `plugins/spec-distill/CHANGELOG.md` · `docs/testing.md`
- Test: `plugins/spec-distill/tests/test_merge_check.sh` · `test_merge_prep.py`

**Interfaces:**
- Consumes: 테스트 명령 출력의 `알림: ` 줄(Task 3).
- Produces: 대조 결과의 `res["alarms"]: list[(side, 글)]` 와 `판정:` 줄 위의 `- 알림(합친 사본): <글>` · `- 알림(기본 브랜치 사본): <글>`(이름은 있는 `SIDE_LABELS`). `merge_prep.check(..., alarms: Optional[List[str]] = None)`.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** `test_merge_check.sh` 에 `test_command: bash run.sh` 레포 셋:
  - 통과하며 `알림: x` 를 표준 오류에 내고 `중간 알림: y` 도 내는 명령 → 종료 코드 0 · `판정: 새 실패 없음` · `- 알림(합친 사본): x` 가 `판정:` 위에 한 번 · `y` 는 없음 · 출력 경로 줄이 가리키는 파일에 `알림: x` 가 있음.
  - 두 사본이 모두 실패하며 서로 다른 알림을 내는 명령 → 두 줄이 사본 이름을 달고 나오고, 종료 코드는 알림을 뺀 같은 명령과 같다.
  - 알림 없이 통과하는 명령 → `- 알림(` 줄도 출력 파일도 없다.

  `test_merge_prep.py` 에 스위트 출력 파일에 두 알림 줄을 넣은 경우 둘: 받을 때 종료 코드 0 이고, 새 실패로 받지 않을 때 종료 코드 1 이며 `어긋남 1개` 그대로다. 둘 다 출력에 아래 줄이 있다.

```text
스위트 알림(반려 사유 아님 — 사용자에게 따로 보인다): 합친 사본: x
```

- [ ] **Step 2:** `bash plugins/spec-distill/tests/test_merge_check.sh` 와 `python3 tools/suite/run_unittest_dir.py plugins/spec-distill/tests test_merge_prep.py` 에서 새 확인이 실패하는지 본다.
- [ ] **Step 3:** `merge_check.py` — `_compare_command` 가 두 사본의 출력에서 `알림: ` 으로 시작하는 줄을 `res["alarms"]` 에 담고, 통과한 쪽도 알림이 있으면 `_keep_into` 로 출력을 남긴다. `report` 가 출력 경로 줄 다음에 알림 줄을 낸다. 탐지한 러너로 도는 경로의 `res` 에는 빈 목록을 둔다.
- [ ] **Step 4:** `merge_prep.py` — `check_suite` 가 출력 파일의 `- 알림(합친 사본): ` · `- 알림(기본 브랜치 사본): ` 줄을 `alarms` 에 위 꼴로 담고, `main` 이 받을 때와 받지 않을 때 모두 맨 끝에 낸다. 구현 결과를 견준 기존 `- 알림: …` 줄은 담지 않는다.
- [ ] **Step 5:** `CHANGELOG.md` `## [Unreleased]` 의 `### Added` 에 한 줄(테스트 명령의 `알림: ` 줄을 대조와 머지 준비 확인이 보인다 · 판정은 그대로)을 적는다. `docs/testing.md` 에 두 줄을 더한다: 테스트 파일은 같은 사본에서 다른 테스트와 동시에 돈다(고정된 임시 이름 · 레포 안에 쓰기에 기대지 않는다), 알림에 나온 이름은 고칠 거리로 이슈에 적는다.
- [ ] **Step 6:** Step 2 의 두 명령과 `docs/testing.md` · `merge_check.py` 를 읽는 테스트(`git grep -l 'docs/testing.md\|merge_check\|merge_prep' -- '*/tests/*'`)를 돌려 통과를 본다.
- [ ] **Step 7:** 커밋한다: `feat(spec-distill): 스위트 대조가 테스트 명령의 알림을 보인다 (#405)`.

### Task 5: 전체로 확인하고 PR

AC11 과, 실제 테스트 전체에서의 AC1 · AC4 를 확인한다.

- [ ] **Step 1:** 다른 전체 테스트가 없을 때 `SUITE_TIMING_FILE=<scratchpad>/p4.tsv bash tools/suite/run-all.sh` 를 배경에서 돈다. 시간 · 알림 · `git status --short`(비어야 한다)를 적는다. 1시간을 넘으면 잰 값과 가장 오래 걸린 파일 열 개를 사용자에게 보이고 다음을 묻는다.
- [ ] **Step 2:** 빠지거나 두 번 돈 것이 없는지 본다. `git show origin/main:tools/suite/run-all.sh` 의 찾는 규칙으로 뽑은 셸 · node 파일과 파이썬 파일 목록이 시간 기록의 `sh` · `py` · `node` 줄과 하나씩 맞고, 파이썬 폴더마다 폴더째 뽑은 테스트 이름과 파일마다 뽑은 이름이 횟수까지 같아야 한다.
- [ ] **Step 3:** 같은 커밋을 `SUITE_JOBS=1` 로 한 바퀴 돌려 `FAILED` 줄이 같은지 견준다(두 시간 안팎). 기본 브랜치에도 있는 실패는 따로 적는다.
- [ ] **Step 4:** 마지막 전체 리뷰를 받는다. 리뷰어에게 설계문서 AC1–AC11 을 싣고 AC 마다 `AC1: 구현됨 — 근거`(구현됨 · 미룸 · 빠짐) 한 줄과, 설계가 고른 있는 것(`xargs -P` · 지금의 실행기)을 실제로 썼는지를 묻는다. 보고는 git 이 추적하지 않는 파일에 적고 `python3 <spec-distill>/scripts/check_bundle_coverage.py --impl <설계문서> <보고 파일>` 의 경고를 사용자에게 보인다. 미룬 것은 설계문서의 `## 미룸` 표에 올린다.
- [ ] **Step 5:** 새 테스트 실패가 없고 마지막 리뷰에 막는 지적이 없으면 묻지 않고 push · PR 열기 · qg 까지 한다. qg 지적은 승인된 설계 범위 안의 것만 고치고, 범위를 넘으면 멈추고 묻는다(설계문서 B3). 머지는 사용자에게 따로 묻는다. 머지는 `docs/git-workflow/pr-process.md` 대로 하고 판은 `--bump spec-distill=minor` 다. PR 본문에 「지우는 테스트」 표와 잰 시간을 싣고, PR 번호를 `docs/removed-tests.md` 에 채운다.
