# 저절로 실패하는 테스트 셋 · 대조 실패 출력 남기기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 전체 스위트 대조에서 가끔 저절로 실패하는 테스트 셋(#399 둘 · #413)을 원인대로 고치고, 대조가 실패한 테스트의 출력을 남겨 지휘자가 읽게 한다.

**Architecture:** 테스트 셋은 각자 원인을 없앤다(무작위 해시 · git 배경 정리 · 스레드 시간). 출력 남기기는 두 층이 자기 몫을 한다 — `tools/suite/run-all.sh` 는 실패한 대상의 출력을 `    | ` 접두로 표준 출력에 싣고, `merge_check.py` 는 실패가 있던 쪽의 명령 출력 전체를 기계 상태의 `merge-check/failed-output/` 에 남기고 판정 위에 경로 줄을 낸다.

**Tech Stack:** Python 3.12(unittest) · bash 3.2 호환 셸 · git 2.54

**Spec:** `docs/superpowers/specs/2026-12-07-flaky-suite-tests-design.md`

**Worktree:** `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/flaky-suite-tests` (브랜치 `fix/flaky-suite-tests`). 모든 명령은 이 폴더에서, 절대 경로로.

## Global Constraints

- 레포 문서 · 커밋 설명 · 플러그인이 사람에게 내는 글은 한국어. 사람에게 내는 글은 `shared/style/plain-language.md` 를 따른다.
- 커밋: Conventional Commits, `type(scope)` 는 영어, 설명은 한국어. 끝에 `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>`.
- 판 올림: spec-distill `12.7.0` → `12.8.0` 한 번(Task 5). `CHANGELOG.md` 에 `## [12.8.0] — 2026-12-07`. `tools/suite/` · `plugins/*/tests/` 는 판 대상이 아니다.
- Python 에서 파일을 읽고 쓸 때 `encoding="utf-8"` 를 밝힌다.
- `run-all.sh` 는 macOS bash 3.2 에서 돈다 — `$var` 바로 뒤에 한글 · 기호 글자가 오면 `${var}` 로 감싼다.
- 테스트는 `PYTHONDONTWRITEBYTECODE=1` 로 돌린다. `LC_ALL=en_US.UTF-8` 을 붙이지 않는다.
- **과제 안에서 전체 스위트를 돌리지 않는다.** 각 과제는 적힌 파일만 돌린다. 전체 대조는 머지 전에 한 번(이 계획 밖).
- 반복 측정의 「실패 0번」 을 증거로 쓰지 않는다 — 각 확인은 결정적이어야 한다(설계 「테스트할 자리」).

## Review Focus

1. 실패 출력 파일을 쓰지 못할 때(폴더 자리에 일반 파일이 있음 등) — 대조 판정 줄 · 종료 코드는 그대로이고 알림 한 줄만 더한다. → Task 5 Step 1 의 장면 13d.
2. 출력 없이 실패한 대상(rc≠0, 출력 0바이트) — `FAILED <대상>: rc <n>(실패 표시 줄 없음)` 줄만 나오고 빈 `    | ` 줄은 없다. → Task 4 Step 1.
3. 합친 사본만 실패하고 기준 사본은 깨끗 · 합친 사본이 깨끗해 기준 사본을 돌지 않음 — 실패한 쪽의 줄만, 깨끗하면 줄도 폴더도 없다. → Task 5 Step 1 의 장면 12 · 13 단언.
4. `failed-output/` 안에 대조가 만들지 않은 파일(사람 메모 등) — 정리는 대조가 만든 꼴(`run-*-merged.txt` · `run-*-base.txt`)만 지운다. → Task 5 Step 1 의 장면 13c.
5. 실패한 대상의 출력에 `FAILED ` 로 시작하는 줄이 있음 — `run-all.sh` 가 접두를 붙여 대조의 실패 이름 정규식(`^FAILED (.+)$`)에 걸리지 않는다. 양의 짝: 접두 없는 같은 줄은 이름이 된다. → Task 5 Step 1 의 장면 13b.

---

### Task 1: #399-1 커밋 해시 테스트가 무작위 해시에 기대지 않는다

**Files:**
- Modify: `plugins/spec-distill/tests/test_conductor_branch.py` (`Delete.test_the_counted_tip_may_be_given_whole_or_as_its_first_eight_and_nothing_else`, 지금 :1195–1206)

**Interfaces:**
- Produces: 모듈 함수 `refused_forms(tip: str) -> list[str]` — 그 테스트의 「받으면 안 되는 값」 목록.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — 같은 파일 `Delete` 클래스 앞(모듈 수준)에 `refused_forms` 를 아직 두지 않은 채, 새 클래스를 둔다.

```python
class RefusedForms(unittest.TestCase):   # #399 — 해시 앞 여덟 글자가 숫자뿐이면 대문자로 바꿔도 같은 값이다
    DIGITS = "12345678" + "9abcdef0" * 4    # 앞 여덟 글자가 숫자뿐
    LETTERS = "abcdef12" + "3456789a" * 4

    def test_no_refused_form_is_the_counted_tip_or_its_first_eight(self):
        for tip in (self.DIGITS, self.LETTERS):
            forms = refused_forms(tip)
            self.assertNotIn(tip[:8], forms, tip)
            self.assertNotIn(tip, forms, tip)

    def test_case_is_always_measured_on_the_whole_tip(self):
        for tip in (self.DIGITS, self.LETTERS):
            self.assertIn(tip.upper(), refused_forms(tip), tip)
        self.assertIn(self.LETTERS[:8].upper(), refused_forms(self.LETTERS))   # 글자가 있으면 여덟 글자 대문자도 잰다
```

- [ ] **Step 2: 실패를 본다**

Run: `cd /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/flaky-suite-tests/plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_conductor_branch.RefusedForms -v`
Expected: ERROR — `NameError: name 'refused_forms' is not defined`

- [ ] **Step 3: `refused_forms(tip)` 를 만들고 원래 테스트가 쓰게 한다** — 지금 목록 `(tip[:7], tip[:9], tip[:39], tip + "0", tip[:8].upper(), "g" * 8, "", tip[:8] + " ", "0" * 8, "0" * 40)` 에서 `tip[:8].upper()` 는 `tip[:8]` 과 다를 때만 넣고, `tip.upper()` 를 늘 더한다. `Delete.test_the_counted_tip_…` 의 첫 `for bad in (…)` 를 `for bad in refused_forms(tip)` 로 바꾼다. 기대 종료 코드 식(`"0" * 8` · `"0" * 40` 만 1, 나머지 2)은 그대로 — `tip.upper()` 는 `[0-9a-f]` 꼴 검사에 걸려 2 다.

- [ ] **Step 4: 통과를 본다**

Run: `cd /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/flaky-suite-tests/plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_conductor_branch.RefusedForms test_conductor_branch.Delete -v`
Expected: 모두 OK

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/tests/test_conductor_branch.py
git commit -m "test(spec-distill): 수를 센 끝 거절 목록이 해시 모양에 기대지 않는다 (#399)"
```

---

### Task 2: #413 테스트 레포에서 git 배경 정리를 끈다

**Files:**
- Modify: `plugins/spec-distill/tests/conductor_branch_fixture.py:25` (`GIT_ENV`)
- Test: `plugins/spec-distill/tests/test_conductor_branch.py`

**Interfaces:**
- Consumes: `conductor_branch_fixture.StateRepo`(`self.o` bare 원격 · `self.w` 클론 · `self.clone(label)` · `self.g(*args, repo=)`), `GIT_ENV`, `ENV`.
- Produces: `GIT_ENV` 가 `GIT_CONFIG_COUNT="2"`, `GIT_CONFIG_KEY_0="maintenance.auto"`, `GIT_CONFIG_VALUE_0="false"`, `GIT_CONFIG_KEY_1="gc.auto"`, `GIT_CONFIG_VALUE_1="0"` 를 더 싣는다. `ENV`(= `os.environ` + `GIT_ENV`)와 `mock.patch.dict(os.environ, GIT_ENV)` 가 그대로 퍼뜨린다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `StateRepo` 를 쓰는 새 클래스. 둘째 클론이 올린 커밋을 `self.w` 가 받아 올 때 git 기록(GIT_TRACE2_EVENT)에 `maintenance` 프로세스가 뜨는지 본다. 받아 올 커밋을 매번 새로 만든다(이미 받은 것을 다시 받으면 정리가 뜨지 않아 양성 짝이 공허해진다).

```python
class NoBackgroundMaintenance(StateRepo):   # #413 — fetch · push 뒤 git 이 띄우는 배경 정리가 테스트 레포의 낱개 객체를 팩으로 묶는다
    def fetch_traced(self, env):
        other = self.clone("m%d" % len(list(self.t.iterdir())))
        (other / "m.txt").write_text(str(other), encoding="utf-8")
        self.g("add", "m.txt", repo=other)
        self.g("-c", "user.name=o", "-c", "user.email=o@example.invalid", "commit", "-qm", "m", repo=other)
        self.g("push", "-q", "origin", "HEAD:refs/heads/m-" + other.name, repo=other)
        trace = self.t / ("trace-" + other.name)
        subprocess.run(["git", "fetch", "-q", "origin"], cwd=str(self.w), env=dict(env, GIT_TRACE2_EVENT=str(trace)),
                       check=True, capture_output=True)
        return '"maintenance"' in trace.read_text(encoding="utf-8")

    def test_fixture_env_runs_no_maintenance_after_fetch(self):
        self.assertFalse(self.fetch_traced(ENV))

    def test_without_the_fixture_keys_maintenance_runs(self):   # 양성 짝 — 계측기가 산다
        bare = {k: v for k, v in ENV.items() if not k.startswith("GIT_CONFIG_") or k in ("GIT_CONFIG_GLOBAL", "GIT_CONFIG_NOSYSTEM")}
        self.assertTrue(self.fetch_traced(bare))
```

(`clone` 이 그 클론의 user 설정을 이미 넣으면 `-c user.*` 는 빼도 된다 — 픽스처의 `clone` 을 읽고 맞춘다.)

- [ ] **Step 2: 실패를 본다**

Run: `cd /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/flaky-suite-tests/plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_conductor_branch.NoBackgroundMaintenance -v`
Expected: `test_fixture_env_runs_no_maintenance_after_fetch` FAIL, 양성 짝 OK

- [ ] **Step 3: `GIT_ENV` 에 다섯 키를 더한다** — 위 Produces 값 그대로. 주석 한 줄: 「git 이 fetch · push 뒤 배경에서 띄우는 정리(maintenance · gc)를 끈다 — 테스트 레포의 객체 상태가 테스트 밖에서 바뀌지 않게(#413)」. 바깥 환경에 이미 `GIT_CONFIG_COUNT` 가 있으면 덮는다(테스트 레포는 바깥 설정을 타지 않는 것이 이 픽스처의 뜻이다).

- [ ] **Step 4: 통과를 보고, 원장 테스트 · 픽스처를 쓰는 모듈이 그대로인지 본다**

Run: `cd /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/flaky-suite-tests/plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_conductor_branch test_conductor_ledger test_leader_seat 2>&1 | tail -3`
Expected: `OK` (실패가 있으면 이 과제 전의 커밋에서 같은 명령으로 같은 실패가 나는지 견준다)

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/tests/conductor_branch_fixture.py plugins/spec-distill/tests/test_conductor_branch.py
git commit -m "test(spec-distill): 테스트 레포에서 git 배경 정리를 끈다 (#413)"
```

---

### Task 3: #399-2 잠금 테스트의 순서를 시간 대신 신호로 맞춘다

**Files:**
- Modify: `plugins/spec-distill/tests/test_suite_lock.py` (`Lock.test_wait_queues_until_released`, 지금 :90–107)

**Interfaces:**
- Consumes: `suite_lock.take(d, owner, wait, say)` — 바쁜 잠금을 처음 볼 때 `say("[suite-lock] 기다린다(줄) — …")` 를 한 번 부른다. `sl.POLL`.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — 지금 테스트 몸을 `wait_queues(self, late: float)` 도우미로 옮기되 지금 꼴(0.6초 잔 뒤 지움) 그대로 두고, 본 스레드가 `take` 전에 `late` 초 쉬게 한다. 케이스 둘:

```python
    def test_wait_queues_until_released(self):
        self.wait_queues(late=0)

    def test_wait_queues_even_when_the_waiter_starts_late(self):   # #399 — 기계가 바빠 본 스레드가 늦게 기다림에 들어와도
        self.wait_queues(late=1.0)
```

- [ ] **Step 2: 실패를 본다**

Run: `cd /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/flaky-suite-tests/plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_suite_lock.Lock.test_wait_queues_even_when_the_waiter_starts_late -v`
Expected: FAIL — `said` 에 「기다린다(줄)」 이 없다

- [ ] **Step 3: 도우미를 신호로 바꾼다** — `say` 를 받은 글을 `said` 에 쌓고 「기다린다(줄)」 이 든 글이면 `threading.Event` 를 세우는 함수로 바꾼다. 지우는 스레드는 `time.sleep(0.6)` 대신 그 신호를 `wait(timeout=10)` 으로 기다린 뒤 `shutil.rmtree`. 신호가 안 오면 지우지 않고 끝난다 — 그러면 `take` 가 `wait=10` 끝에 `Busy` 로 멈춰 테스트가 실패한다(멈춰 있지 않는다). `sl.POLL = 0.2` 바꾸기 · 되돌리기와 `th.join()` 은 그대로.

- [ ] **Step 4: 통과를 본다**

Run: `cd /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/flaky-suite-tests/plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_suite_lock -v 2>&1 | tail -3`
Expected: `OK`

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/tests/test_suite_lock.py
git commit -m "test(spec-distill): 잠금 기다림 테스트의 순서를 시간 대신 신호로 맞춘다 (#399)"
```

---

### Task 4: `run-all.sh` 가 실패한 대상의 출력을 싣는다

**Files:**
- Modify: `tools/suite/run-all.sh` (`emit`, 머리 주석 :2–4)
- Test: `tools/suite/test_suite_timing.py` (`FAIL_OUT` :561 · `RunAllTimingTests`), `tools/suite/test_suite_only_failed.py`(`FAIL_OUT` 를 가져다 쓴다 — 고칠 것 없음을 확인만)

**Interfaces:**
- Produces: 표준 출력의 꼴 — 실패한 대상마다 지금의 `FAILED …` 줄(들) 바로 뒤에, 그 대상의 출력 각 줄을 `    | ` (빈칸 넷 · 세로 막대 · 빈칸)를 앞에 붙여 낸다. 성공한 대상(이름 줄 없음 · rc 0)은 지금처럼 아무것도 내지 않는다. 출력이 0바이트면 접두 줄을 내지 않는다. Task 5 의 장면이 이 꼴에 기댄다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**
  - `test_suite_timing.py` 의 `FAIL_OUT` 을 `"FAILED plugins/p/tests/test_fail.sh: broke\n    |   ✗ broke\n"` 로 바꾼다(기대값은 손으로 쓴 글자 — BASE 의 `test_fail.sh` 가 `  ✗ broke` 를 낸다).
  - `RunAllTimingTests` 에 케이스 셋:
    - `test_failed_python_target_carries_its_traceback` — `tools/x/test_t.py` 가 `self.fail("boom")` 하는 레포: 표준 출력에 `"FAILED tools/x/: FAIL: test_1 (test_t.T"` 줄(대상 글자는 지금 러너가 내는 꼴을 먼저 한 번 돌려 확인해 적는다)과 `"    | Traceback (most recent call last):"` · `"    | AssertionError: boom"` 이 있다.
    - `test_passing_target_output_stays_out` — BASE 로 돌려 표준 출력에 `"✓ ok"` 가 없다(양의 짝: 같은 출력에 `"✗ broke"` 는 있다).
    - `test_silent_failure_has_no_empty_prefix_line` — `exit 3` 만 하는 셸 대상: 표준 출력이 정확히 `"FAILED plugins/p/tests/test_quiet.sh: rc 3(실패 표시 줄 없음)\n"` 이다.

- [ ] **Step 2: 실패를 본다**

Run: `cd /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/flaky-suite-tests/tools/suite && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_suite_timing test_suite_only_failed 2>&1 | tail -5`
Expected: `FAIL_OUT` 를 쓰는 케이스들과 새 python 케이스가 FAIL, 나머지 두 새 케이스는 OK

- [ ] **Step 3: `emit` 을 고친다** — 이름 줄을 냈거나 rc≠0 일 때, `out` 이 비어 있지 않으면 `printf '%s\n' "$out" | sed 's/^/    | /'` 로 싣는다. 머리 주석 첫 줄을 「실패마다 `FAILED <파일>: <이름>` 한 줄, 그 뒤에 그 대상의 출력을 `    | ` 를 붙여 싣는다(대조의 실패 이름 정규식에 걸리지 않게)」 로 고친다.

- [ ] **Step 4: 통과를 본다** — Step 2 와 같은 명령. Expected: `OK`. `FAIL_OUT` 말고 표준 출력을 글자 그대로 견주는 다른 단언이 붉으면, 그 대상이 실제로 낸 출력을 접두 줄로 기대값에 더한다(단언을 느슨하게 하지 않는다).

- [ ] **Step 5: 커밋**

```bash
git add tools/suite/run-all.sh tools/suite/test_suite_timing.py tools/suite/test_suite_only_failed.py
git commit -m "feat(suite): run-all 이 실패한 대상의 출력을 접두를 붙여 싣는다"
```

---

### Task 5: `merge_check.py` 가 실패 출력을 남기고 지휘자가 읽는다

**Files:**
- Modify: `plugins/spec-distill/scripts/merge_check.py` (`_compare_command` · `compare_detected` · `report` · `run`, 머리 docstring)
- Modify: `plugins/spec-distill/references/conducting-step-5.md:6` (종료 코드 1 문장)
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` (`12.7.0` → `12.8.0`), `plugins/spec-distill/CHANGELOG.md`
- Test: `plugins/spec-distill/tests/test_merge_check.sh` (장면 12 · 13 · 3 에 단언, 새 장면 13b · 13c · 13d), `plugins/spec-distill/tests/test_conducting_loop.sh:48`(`once 5` 목록)

**Interfaces:**
- Consumes: Task 4 의 `run-all.sh` 출력 꼴. `run()` 의 `work`(= `<기계 상태 폴더>/merge-check/run-<YYYYmmddHHMMSS>-<pid>`) — `work.parent` 가 merge-check 폴더, `work.name` 이 실행 이름.
- Produces:
  - 상수 `FAILED_OUTPUT_DIR = "failed-output"`, `OUTPUT_KEEP_RUNS = 5`, `SIDE_LABELS = {"merged": "합친 사본", "base": "기본 브랜치 사본"}`.
  - `keep_output(work: Path, side: str, text: str) -> Path | None` — `work.parent / FAILED_OUTPUT_DIR / f"{work.name}-{side}.txt"` 에 UTF-8 로 쓰고 경로를 돌려준다. `OSError` 면 `[spec-distill] 실패 출력을 남기지 못했다(<예외 이름>) — 판정은 그대로다` 를 출력하고 `None`.
  - `prune_outputs(mdir: Path, keep: int = OUTPUT_KEEP_RUNS) -> None` — `mdir/failed-output` 안에서 이름이 `run-*-merged.txt` · `run-*-base.txt` 꼴인 파일만 실행 이름(`-merged`/`-base` 앞)으로 묶어 이름 순으로 최근 `keep` 개 실행의 것만 남긴다. 다른 파일은 건드리지 않는다. `OSError` 는 삼킨다.
  - `res["outputs"]`: `[(side, path), …]` — `report` 가 `판정:` 줄 바로 앞에 쪽마다 `- 실패 출력 — <SIDE_LABELS[side]>: <path>` 를 낸다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** (`test_merge_check.sh`, 있는 도우미 `mkrepo` · `put` · `push_base` · `branch_with` · `with_runner` · `mc` · `assert_*` 사용). 실패 출력 폴더는 `FO="$(echo "$W"/.claude/spec-distill/conductor/*/merge-check/failed-output)"` 꼴로 찾는다(실제 자리를 한 번 돌려 확인해 맞춘다).
  - 장면 12(깨끗): `assert_not_contains "$out" "실패 출력"` · 폴더가 없다.
  - 장면 13(실제 러너, 양쪽 실패): `실패 출력 — 합친 사본: ` 줄과 `실패 출력 — 기본 브랜치 사본: ` 줄이 하나씩, 합친 사본 파일에 `    |   ✗ new` 가 있다.
  - 장면 3(탐지 경로, 양쪽 빨강): 두 쪽 줄이 있고 파일에 그 셸 단위의 `✗` 줄이 있다.
  - 새 장면 13b(Review Focus 5): run-all 레포, 새 대상이 `echo "  ✗ new"; echo "FAILED (failures=1)"; exit 1` → 「이 브랜치에만 있는 실패 1개: shared/tests/test_new.sh: new」 이고 출력에 `(failures=1)` 이 실패 이름으로 나오지 않는다. 양의 짝: `test_command: bash run.sh` 레포의 `run.sh` 가 접두 없이 `echo "FAILED (failures=1)"; exit 1` → 새 실패 이름에 `(failures=1)` 이 있다.
  - 새 장면 13c(정리 · Review Focus 4): 대조 전에 `$FO` 에 `run-20000101000001-1-merged.txt` … `run-20000101000006-1-merged.txt`(여섯) 와 `note.md` 를 만들어 둔다 → 대조 뒤 `run-*` 파일의 실행 이름이 다섯이고, 가장 오래된 `run-20000101000001-1` · `…02-1` 가 없고, 이번 실행의 파일이 있고, `note.md` 가 있다.
  - 새 장면 13d(Review Focus 1): 대조 전에 `$FO` 자리에 일반 파일을 둔다 → 종료 코드 · `판정:` 줄은 같은 레포의 정상 실행과 같고, `실패 출력을 남기지 못했다` 줄이 있고, `- 실패 출력 — ` 줄은 없다.
  - `test_conducting_loop.sh:48` 의 `once 5` 목록에 `'`실패 출력`'` 를 더한다.

- [ ] **Step 2: 실패를 본다**

Run: `cd /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/flaky-suite-tests && PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_merge_check.sh 2>&1 | grep -E "✗|passed|failed" | tail -15; bash plugins/spec-distill/tests/test_conducting_loop.sh 2>&1 | grep "✗"`
Expected: 새 단언들이 ✗(13b 의 양의 짝 · 장면 12 의 부재 단언은 이미 ✓ 일 수 있다), 걸음 5 의 `실패 출력` ✗

- [ ] **Step 3: `merge_check.py` 를 고친다**
  - 테스트 명령 경로: 합친 사본이 `m_rc != 0 or m_names` 면 `keep_output(work, "merged", m_out)`, 기준 사본을 돌았고 `b_rc != 0 or b_names` 면 `keep_output(work, "base", b_out)`. 돌려받은 경로가 있으면 `res["outputs"]` 에 더한다. (`_compare_command` 에 `work` 가 이미 들어온다.)
  - 탐지 경로: 귀속 판정으로 빨간 쪽을 가린다 — `NEW` 는 합친 사본, `FIXED` 는 기준 사본, `PRE_EXISTING` 은 양쪽. 쪽마다 빨간 단위의 로그(`m_logs` · `b_logs` 의 `(runner, unit)`)를 `== <runner> <unit> ==` 머리 줄로 나눠 이어 붙여 `keep_output` 한다.
  - `report`: `판정:` 줄 셋 가운데 어느 것이든 그 앞에 `res.get("outputs", [])` 를 낸다.
  - `run`: `report` 뒤, `finally` 정리 앞에서 `prune_outputs(mdir)`.
  - 머리 docstring 에 한 문단: 실패가 있던 쪽의 출력 전체를 `merge-check/failed-output/<실행 이름>-<merged|base>.txt` 에 남기고 최근 대조 5번 몫만 둔다 · 작업 폴더 정리와 orphans 정리가 지우지 않는 자리다.

- [ ] **Step 4: 걸음 5 지시서 · 판 · CHANGELOG**
  - `conducting-step-5.md:6` 의 「종료 코드 1(새 실패)이면 `superpowers:systematic-debugging` 으로 원인을 찾아」 를 「종료 코드 1(새 실패)이면 `판정:` 줄 위의 `실패 출력` 줄이 가리키는 파일을 먼저 읽고 `superpowers:systematic-debugging` 으로 원인을 찾아」 로 고친다.
  - `plugin.json` 판 `12.8.0`. `CHANGELOG.md` 맨 위에 `## [12.8.0] — 2026-12-07` · `### Added` 한 줄(스위트 대조가 실패한 쪽의 출력을 남기고 판정 위에 경로를 알린다 · 최근 5번 몫만 둔다 · 지휘자는 새 실패에서 그 파일을 먼저 읽는다).

- [ ] **Step 5: 통과를 본다** — Step 2 와 같은 명령에 더해, 걸음 5 지시서를 읽는 다른 테스트도 돌린다: `git grep -l 'conducting-step-5' -- 'plugins/spec-distill/tests/*'` 가 내는 파일 전부(`test_plain_gate_templates.sh` · `test_walk_docs.py` · `test_decompose_surface.sh` 등). Expected: ✗ · FAIL 없음.

- [ ] **Step 6: 커밋**

```bash
git add plugins/spec-distill/scripts/merge_check.py plugins/spec-distill/references/conducting-step-5.md \
  plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md \
  plugins/spec-distill/tests/test_merge_check.sh plugins/spec-distill/tests/test_conducting_loop.sh
git commit -m "feat(spec-distill): 스위트 대조가 실패 출력을 남기고 지휘자가 먼저 읽는다 (#399)"
```
