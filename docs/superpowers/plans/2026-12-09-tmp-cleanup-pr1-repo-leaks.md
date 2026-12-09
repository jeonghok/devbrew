# 임시 폴더 · 바이트코드 캐시 누수 (PR 1 · #392) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** qg codex 리뷰어 · 테스트 · 테스트 선택 러너 · 스위트 대조가 `$TMPDIR` 과 `~/Library/Caches/com.apple.python` 에 남기는 것을 멈춘다.

**Architecture:** 만드는 자리마다 지우는 자리를 짝지운다. 리뷰어는 EXIT trap 에서 작업 폴더를 지우고, 테스트는 각자 trap 으로 치우고, Python 을 돌리는 러너는 `PYTHONPYCACHEPREFIX` 를 그 실행과 함께 사라지는 자리로 돌린다.

**Tech Stack:** bash 3.2(macOS) · Python 3.9 · git worktree

**Spec:** `docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md` — §1 · §4 의 PR 1 · AC1–AC6


> 2026-12-09 정정 — #437 이 먼저 머지돼 Task 1(codex 리뷰어 작업 폴더)과 Task 4(테스트 누수 고침 · 변이 지침)는 main 의 구현을 따른다. 이 브랜치에 남는 것은 Task 2 · 3(바이트코드 캐시 · venv 준비 임시 폴더)과 artifact 러너의 생성기 stderr, Task 5 의 판 올림 · 전후 측정이다. 「전」 칸은 #437 이 든 main 에서 잰다.

## Global Constraints

- 셸은 macOS bash 3.2 — `set -u` 아래 빈 변수는 `${VAR:-}` 로, 비ASCII 글자 바로 앞 변수는 `${var}` 중괄호로 쓴다.
- 새 셸 테스트는 실행 비트를 준다(`chmod +x`, `git ls-files -s` 로 100755 확인) — 비트가 없으면 qg 셸 어댑터가 맡지 않는다.
- `plugins/*/scripts/*.py` 의 `open(` · `.read_text(` 에는 `encoding=` 을 붙인다. `plugins/**/*.py` 에 `"python3"` 리터럴을 쓰지 않는다.
- 테스트를 돌릴 때 `PYTHONDONTWRITEBYTECODE=1` 을 붙이고, `LC_ALL=en_US.UTF-8` 은 붙이지 않는다.
- 과제 구현 · 리뷰는 고친 파일과 그 파일을 덮는 테스트만 돌린다. 전체 스위트는 Task 5 에서 컨트롤러가 공유 스위트 잠금 아래 한 번 돈다.
- 사용자가 `PYTHONPYCACHEPREFIX` 를 비어 있지 않은 값으로 정했으면 덮지 않는다(설계 §1.3).
- 커밋 설명은 한국어, `type(scope)` 은 영어. 구현 커밋마다 트레일러 `Spec: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md`.
- 판: 머지 직전 `origin/main` 의 판을 `git diff` 로 견주고 그 위의 다음 patch 번호를 쓴다(이번 머지에서는 quality-gates 19.3.4 · spec-distill 12.11.4).

## Review Focus

1. 리뷰어가 **작업 폴더를 만들기 전에** 끝나는 경로(인자 오류 · `PROJECT_DIR` 없음) — trap 이 빈 `SCRATCH` 로 `rm -rf` 를 부르거나 `set -u` 로 죽지 않아야 한다. → Task 1 의 「만들기 전 종료」 케이스.
2. degrade 기록이 작업 폴더의 파일을 읽는 경우 — 지우기가 먼저 돌면 degrade 사유가 바뀐다. trap 은 degrade 먼저, 지우기 나중이다. → Task 1 의 「중단」 케이스가 `reason: aborted_before_completion` 을 함께 단언한다.
3. `PYTHONPYCACHEPREFIX=""`(빈 값)로 들어온 실행 — 빈 값은 정하지 않은 것으로 보고 우리 자리로 돌린다. → Task 2 · Task 3 의 빈 값 케이스.
4. 일회용 트리의 git-dir 이 상대 경로로 나오는 경우 — 캐시 자리는 절대 경로여야 한다(러너는 다른 cwd 에서 돈다). → Task 2 의 절대 경로 단언.
5. 테스트가 신호로 중단될 때 — trap 이 EXIT 에만 걸려 있어도 bash 3.2 는 SIGTERM 에 EXIT trap 을 돈다(`shared/tests/abort_trigger.sh` 머리 주석의 실측). 새로 붙이는 trap 은 EXIT 하나로 충분하다.

---

### Task 1: codex 리뷰어 두 스크립트가 작업 폴더를 지운다

> #437 이 채움 — 이 브랜치에서는 건너뛰고 main 의 구현을 따른다.

**Files:**
- Modify: `plugins/quality-gates/scripts/run_codex_reviewer.sh:148` (trap) · `:167` (mktemp)
- Modify: `plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh:96-100` (`_degrade_if_empty` · trap) · `:111` (mktemp)
- Create: `plugins/quality-gates/tests/test_codex_runner_scratch_cleanup.sh` (100755)

**Interfaces:**
- Produces: 작업 폴더 이름 꼴 `${TMPDIR:-/tmp}/qg-codex-rev.XXXXXX` · `${TMPDIR:-/tmp}/qg-art-codex.XXXXXX`. 다른 과제는 이 이름에 기대지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_codex_runner_scratch_cleanup.sh` — 받침은 `test_codex_runner_degrade_contract.sh:48-73` 과 같다(가짜 `CLAUDE_PLUGIN_ROOT` 에 형제 스크립트 복사 · `codex` 스텁 · `shared/tests/assert.sh` · `abort_trigger.sh`). 복사 목록이 20줄을 넘게 겹치면 `shared/tests/test_no_new_duplication.sh` 에 걸리니, 겹치는 부분은 짧게 다시 쓰거나 `tests/lib/` 로 뽑는다.

러너(`run_codex_reviewer.sh` · `run_artifact_codex_reviewer.sh`)와 경로(아래 넷)마다 **새 빈 폴더를 `TMPDIR` 으로** 주고 돌린 뒤 단언한다.

| 경로 | 만드는 법 | 단언 |
|---|---|---|
| 성공 | codex 스텁이 `{"type":"agent_message","text":"none"}` 를 내고 0 으로 끝남 | `TMPDIR` 에 `qg-codex-rev*` · `qg-art-codex*` 항목 0개 |
| degrade | 추출기 스텁이 `exit 1` | 항목 0개 · 산출물에 `codex_failed: true` |
| 중단 | `run_until_aborted`(잠자는 codex + SIGTERM) | 항목 0개 · 산출물에 `reason: aborted_before_completion` |
| 만들기 전 종료 | `PROJECT_DIR` 를 없는 경로로 | 종료 코드는 지금과 같음(0) · stderr 에 `unbound variable` 없음 |

이름 단언: 성공 경로의 codex 스텁이 돌 때 `ls "$TMPDIR" > "$LOG"` 를 하게 한다(작업 폴더가 아직 살아 있는 순간을 잡는다). `LOG` 에 `qg-codex-rev.` (또는 `qg-art-codex.`)로 시작하는 줄이 하나 있고, `XXXXXX` 를 담은 줄은 없다. 이 단언은 「항목 0개」 단언의 양성 짝도 겸한다 — 작업 폴더가 그 `TMPDIR` 에 실제로 만들어졌음을 보인다.

`timeout` 이 없으면 중단 케이스는 loud skip 한다(`abort_trigger.sh` 의 규칙).

- [ ] **Step 2: 테스트를 돌려 실패를 본다**

Run: `chmod +x plugins/quality-gates/tests/test_codex_runner_scratch_cleanup.sh && PYTHONDONTWRITEBYTECODE=1 bash plugins/quality-gates/tests/test_codex_runner_scratch_cleanup.sh`
Expected: 「항목 0개」 단언들이 FAIL(지금은 폴더가 남는다), `-t` 단언 FAIL.

- [ ] **Step 3: 두 러너를 고친다**

- 두 스크립트 모두 앞의 trap 은 degrade 만 하게 둔다. 지우기를 담은 trap(degrade 먼저, 지우기 나중)은 `SCRATCH` 의 가드된 대입이 성공한 **뒤에** 다시 건다(설계 §1.1 정정 2026-12-09).
- `${SCRATCH:-}` 가드를 앞의 trap 에 넣는 꼴은 쓰지 않는다 — 호출한 쪽 환경의 `SCRATCH` 를 만들기 전 종료가 지운다.
- `run_codex_reviewer.sh` 는 `set -e` 라, degrade 기록이 실패해도(exit 3) 지우기가 돌고 종료 코드 3 이 남게 trap 의 두 명령을 잇는다.
- 두 `mktemp -d -t <이름>-XXXXXX` 를 `mktemp -d "${TMPDIR:-/tmp}/<이름>.XXXXXX"` 로 바꾼다(`publish-comment.sh:55` 와 같은 꼴).
- 디버그용으로 남기는 스위치는 두지 않는다(설계 §1.1).

- [ ] **Step 4: 새 테스트와 기존 계약 테스트를 돌린다**

Run: `for t in test_codex_runner_scratch_cleanup.sh test_codex_runner_degrade_contract.sh test_codex_invocation_contract.sh test_sandbox_enforced.sh; do PYTHONDONTWRITEBYTECODE=1 bash plugins/quality-gates/tests/$t >/dev/null 2>&1 && echo "PASS $t" || echo "FAIL $t"; done`
Expected: 넷 다 PASS.

- [ ] **Step 5: 계측기를 확인한다(양성 대조)**

`run_codex_reviewer.sh` 의 trap 에서 `rm -rf` 부분만 지운 사본(임시 폴더에 `cp -RL plugins/quality-gates` 한 뒤 그 사본의 스크립트를 고친다)으로 새 테스트를 돌려 「항목 0개」 가 FAIL 하는 것을 본다. 사본은 결과를 적은 뒤 지운다.

- [ ] **Step 6: 커밋한다**

```bash
git add plugins/quality-gates/scripts/run_codex_reviewer.sh plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh plugins/quality-gates/tests/test_codex_runner_scratch_cleanup.sh
git commit -m "fix(qg): codex 리뷰어가 끝날 때 작업 폴더를 지운다" -m "Spec: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md"
```

---

### Task 2: 테스트 선택 러너가 바이트코드 캐시를 일회용 트리 안으로 돌린다

**Files:**
- Modify: `shared/test-selection/run-test-selection.sh` — 새 함수 하나, `assign`(567행 근처) · `run`(655행 근처) 갈래에서 부름
- Modify: `plugins/quality-gates/tests/test_run_test_selection.sh` — 케이스 셋

**Interfaces:**
- Produces: `use_tree_pycache <tree>` — `PYTHONPYCACHEPREFIX` 가 비어 있으면 `<그 트리의 git-dir 절대 경로>/qg-pycache` 로 `export` 한다. 비어 있지 않으면 그대로 둔다. 실패하면(git-dir 을 못 읽음) 아무것도 바꾸지 않고 0 을 돌려준다 — 캐시 자리 때문에 테스트를 막지 않는다.

자리를 일회용 트리의 git-dir(`.git/worktrees/<id>/`) 아래로 고른 까닭(설계 §1.3 「빌더에게 맡긴 것」 을 이렇게 정함): `git status` 에 보이지 않고, `git worktree remove` 가 그 폴더를 통째로 지우므로 모든 종료 경로에서 함께 사라진다. `assign` · `run` 이 따로 불려도 같은 트리면 같은 자리라 그 사이에는 캐시가 다시 쓰인다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_run_test_selection.sh` 의 venv 픽스처(718–733행 `probe_keeps_env_prefix` 와 같은 받침)를 써서 셋을 더한다. 준비 명령이 도는 것을 보기 위해, 픽스처 `requirements.txt` 는 비우고 테스트 파일 하나가 `import os, sys; open(os.environ["PROBE_OUT"], "w", encoding="utf-8").write(sys.pycache_prefix or "")` 를 하게 한다.

- `pycache_in_tree_gitdir` — `PYTHONPYCACHEPREFIX` 를 지운(`env -u`) 채 `run` 을 돌리면 `PROBE_OUT` 의 값이 `git -C "$TREE" rev-parse --absolute-git-dir` 아래 `qg-pycache` 이고 `/` 로 시작한다. 그리고 `~/Library/Caches/com.apple.python$TREE` 가 생기지 않는다(`[ ! -e ]`).
- `pycache_respects_user_value` — `PYTHONPYCACHEPREFIX=$REPO/mine` 이면 값이 `$REPO/mine` 그대로다.
- `pycache_empty_is_unset` — `PYTHONPYCACHEPREFIX=` (빈 값)이면 첫 케이스와 같은 자리다.

- [ ] **Step 2: 돌려서 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/quality-gates/tests/test_run_test_selection.sh 2>&1 | grep -E 'pycache_'`
Expected: `pycache_in_tree_gitdir` · `pycache_empty_is_unset` FAIL, `pycache_respects_user_value` PASS(지금은 아무것도 바꾸지 않으니).

- [ ] **Step 3: `use_tree_pycache` 를 쓰고 `assign` · `run` 갈래에서 `tree_is_disposable` 이 통과한 직후 부른다**

git-dir 은 `git -C "$w" rev-parse --absolute-git-dir` 로 얻는다(상대 경로 문제를 피한다 — Review Focus 4).

- [ ] **Step 4: 돌려서 통과를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/quality-gates/tests/test_run_test_selection.sh && PYTHONDONTWRITEBYTECODE=1 bash plugins/quality-gates/tests/test_runner_adapters.sh && PYTHONDONTWRITEBYTECODE=1 bash shared/tests/test_test_selection_bundle.sh`
Expected: 모두 통과(마지막 요약 줄에 실패 0).

- [ ] **Step 5: 커밋한다**

```bash
git add shared/test-selection/run-test-selection.sh plugins/quality-gates/tests/test_run_test_selection.sh
git commit -m "fix(test-selection): 일회용 트리의 바이트코드 캐시를 그 트리와 함께 지운다" -m "Spec: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md"
```

---

### Task 3: 스위트 대조가 테스트 명령의 바이트코드 캐시를 사본 임시 폴더로 돌린다

**Files:**
- Modify: `plugins/spec-distill/scripts/merge_check.py:305-315` (`run_command`) · `:376-387` (`select`)
- Modify: `plugins/spec-distill/tests/test_merge_check.sh` — 케이스 셋

**Interfaces:**
- Produces: `pycache_env(env: dict, tmp: Path) -> dict` (merge_check.py 모듈 함수) — `env.get("PYTHONPYCACHEPREFIX")` 가 비어 있으면 `str(tmp / "pycache")` 를 넣은 사본을 돌려준다. `run_command` 와 `select(…, tmp=…)` 가 부른다. `tmp` 는 `side_tmps` 가 만들고 `drop_tmps` 가 지우는 사본별 폴더다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`test_merge_check.sh` 에 `python3 -c` 로 모듈을 불러 `run_command` 를 직접 부르는 케이스 셋.
- `printf %s "$PYTHONPYCACHEPREFIX"` 를 돌리면 출력이 `<tmp>/pycache` 다(환경에서 변수를 지운 채).
- `PYTHONPYCACHEPREFIX=/x/mine` 이면 `/x/mine` 그대로다.
- 빈 값이면 `<tmp>/pycache` 다.

- [ ] **Step 2: 돌려서 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_merge_check.sh 2>&1 | grep -i pycache`
Expected: 첫째 · 셋째 FAIL.

- [ ] **Step 3: `pycache_env` 를 쓰고 두 자리에서 부른다**

- [ ] **Step 4: 돌려서 통과를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_merge_check.sh`
Expected: 실패 0.

- [ ] **Step 5: 커밋한다**

```bash
git add plugins/spec-distill/scripts/merge_check.py plugins/spec-distill/tests/test_merge_check.sh
git commit -m "fix(spec-distill): 스위트 대조의 바이트코드 캐시를 사본 임시 폴더로 돌린다" -m "Spec: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md"
```

---

### Task 4: 임시 폴더를 남기는 테스트를 찾아 고친다 · 변이 지침

> #437 이 채움 — 이 브랜치에서는 건너뛰고 main 의 구현을 따른다.

**Files:**
- Modify: `shared/tests/fixtures/docreview/cases.sh:27,71,93,273,289,313,339,350` 근처 — 만든 폴더를 지운다
- Modify: 측정으로 찾은 테스트 파일들
- Modify: `docs/testing.md` 「망가뜨려 보기」(129행 근처)
- Create(커밋하지 않음): `$SCRATCH/measure-tmp-leaks.sh` — 측정용 일회 스크립트

**Interfaces:**
- Consumes: Task 1 · 2 · 3 가 끝난 트리(그 셋의 누수는 이미 막혔다).

- [ ] **Step 1: 측정 스크립트를 쓴다(커밋하지 않는다)**

`tools/suite/run-all.sh` 가 고르는 테스트 파일 목록을 그대로 쓴다(그 스크립트의 파일 열거 방식을 읽어 같은 목록을 낸다). 파일마다 새 빈 폴더를 `TMPDIR` 으로 주고 그 파일 하나를 돌린 뒤, 남은 항목 수가 0 이 아니면 `<파일>\t<수>\t<첫 항목 이름 셋>` 을 한 줄로 낸다. 돌린 폴더는 결과를 적은 뒤 지운다.

macOS 의 `/usr/bin/mktemp -t` 는 `TMPDIR` 을 무시하고 사용자 임시 폴더(`getconf DARWIN_USER_TEMP_DIR`)에 만든다 — 테스트에 그런 호출이 178곳 있다. 그래서 측정 동안 `PATH` 앞에 `mktemp` 대리 스크립트(커밋하지 않음)를 둔다: 인자에 경로(`/`)가 없는 호출이면 `-p "$TMPDIR"` 를 붙여 `/usr/bin/mktemp` 로 넘기고, 경로가 있으면 그대로 넘긴다. 대리 스크립트를 거치지 않는 호출(절대 경로 `/usr/bin/mktemp` · `PATH` 를 갈아 끼운 테스트)은 Task 5 Step 4 의 사용자 임시 폴더 대조가 잡는다.

- [ ] **Step 2: 측정을 돌려 표를 얻는다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash "$SCRATCH/measure-tmp-leaks.sh" > "$SCRATCH/leaks-before.tsv"`
Expected: `cases.sh` 를 싣는 테스트가 `docreview-*` 와 함께 나온다. 나온 줄 전부를 PR 본문 표의 「전」 칸으로 쓴다.

- [ ] **Step 3: 나온 파일마다 정리를 붙인다**

- 파일 맨 위에서 폴더를 만드는 꼴이면 EXIT trap 으로 지운다. 이미 trap 이 있으면 그 trap 에 더한다(덮어써서 앞 정리를 잃지 않는다).
- 함수 안에서 그때그때 만드는 꼴(`cases.sh`)이면 그 함수가 끝날 때 지우거나, 파일의 공유 정리 목록에 경로를 더한다.
- 상한 없이 전부 고친다. 고칠 수 없는 것만 이유를 적어 두고 PR 본문에 싣는다(설계 §1.2 · AC3).

- [ ] **Step 4: 다시 재서 0 을 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash "$SCRATCH/measure-tmp-leaks.sh" > "$SCRATCH/leaks-after.tsv"; wc -l < "$SCRATCH/leaks-after.tsv"`
Expected: `0`(또는 Step 3 에서 이유를 적은 줄만).

- [ ] **Step 5: `docs/testing.md` 「망가뜨려 보기」 표 아래에 한 줄을 넣는다**

뜻: 사본은 바뀌는 파일이 있는 폴더만 만든다(플러그인 폴더 · `git archive <rev> <경로>`) · 결과를 적은 뒤 사본을 지운다.

- [ ] **Step 6: 고친 테스트 파일들을 돌려 통과를 본다**

Run: 고친 파일마다 `PYTHONDONTWRITEBYTECODE=1 bash <파일>`(파이썬이면 `python3 -m unittest <파일>`)
Expected: 모두 통과.

- [ ] **Step 7: 커밋한다**

```bash
git add shared/tests/fixtures/docreview/cases.sh docs/testing.md <고친 테스트 파일들>
git commit -m "test: 테스트가 만든 임시 폴더를 끝날 때 지운다" -m "Spec: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md"
```

---

### Task 5: 판 올림 · 전후 측정 · 전체 스위트 (컨트롤러)

**Files:**
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json` · `plugins/quality-gates/CHANGELOG.md`
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md`
- 마켓플레이스 목록에 판이 따로 적혀 있으면 그 줄도(`git grep -n '"19.2.1"'` · `'"12.9.1"'` 로 찾는다)

- [ ] **Step 1: 판을 올리고 CHANGELOG 에 적는다**

quality-gates 19.2.2 — codex 리뷰어 작업 폴더 정리 · 테스트 선택 러너의 캐시 자리. spec-distill 12.9.2 — 스위트 대조의 캐시 자리 · 공유 `run-test-selection.sh`. 머리는 바로 다음 판만(`shared/tests/test_changelog_integrity.sh`).

- [ ] **Step 2: 판 확인 테스트를 돌린다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash shared/tests/test_changelog_integrity.sh`
Expected: 실패 0.

- [ ] **Step 3: 커밋한다**

```bash
git add plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "chore: quality-gates 19.2.2 · spec-distill 12.9.2" -m "Spec: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md"
```

- [ ] **Step 4: 전후 측정 — 빈 `TMPDIR` 으로 전체 스위트를 공유 스위트 잠금 아래 한 번 돌린다**

Task 4 Step 1 의 `mktemp` 대리 스크립트를 `PATH` 앞에 둔 채 돌린다. 돌리기 전후로 `~/Library/Caches/com.apple.python` 크기와 그 `TMPDIR` 의 항목 수를 잰다. 대리 스크립트를 거치지 않고 새는 것을 보려고, 사용자 임시 폴더(`getconf DARWIN_USER_TEMP_DIR`)의 항목 이름도 전후로 적어 새로 생긴 것을 센다 — 그 폴더는 다른 세션과 같이 쓰므로 새 항목 전체와, 그 가운데 이 스위트의 테스트가 쓰는 이름 접두로 거른 수를 함께 적는다. 같은 측정을 `origin/main` 의 분리 worktree 에서도 한 번 해 「전」 칸으로 쓴다(분리 worktree 에서 `TestCrossResolverAdvisory` 가 실패하는 것은 기존 실패다 — 기준 쪽에서도 같은지 본다).
Expected: 「후」 의 `TMPDIR` 항목 0(또는 이유를 적은 것만) · 사용자 임시 폴더의 새 항목이 「전」 보다 적다 · 캐시 증가가 「전」 보다 작다. PR 본문 AC3 표에 `TMPDIR` 칸과 사용자 임시 폴더 칸을 함께 싣는다.

- [ ] **Step 5: 실제 codex 리뷰 한 번**

`run_codex_reviewer.sh` 를 이 브랜치 diff 로 실제 codex 와 한 번 돌리고, 전후 `$TMPDIR` 의 `qg-codex-rev*` 수가 같은지 본다.

- [ ] **Step 6: qg 를 돌린다(머지 준비)**

`/quality-gates:quality-pipeline` 을 이 브랜치에서 돌리고 판정을 PR 본문에 싣는다. PR 본문에 `Closes #392`, 측정 표, Task 4 에서 이유를 적은 것을 싣는다.
