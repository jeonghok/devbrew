# 지휘의 일꾼 자원 정리 (PR 2 · #393) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**착수 조건:** PR 1(#392) 이 머지된 뒤 `origin/main` 에서 새 브랜치(`fix/conductor-cleanup-timing`)를 딴다. PR 1 을 바탕으로 쌓지 않는다.

**Goal:** 지휘 중 일꾼 임시 폴더 · 대조 사본 · 하위 agent worktree 가 로드맵 끝까지 쌓이지 않게, 지울 때를 머지 뒤 · 일꾼이 돌아온 뒤로 앞당긴다.

**Architecture:** `conductor_ledger.py cleanup` 에 에픽 단위 꼴(`--epic`)을 더하고, worktree 갈래가 Claude agent 잠금 · 안 올린 커밋 · 중첩을 판정하게 넓힌다. `merge_check.py` 는 사본을 만들기 전에 공간을 본다. 지휘 지시서 셋이 그것을 부르는 때를 적는다.

**Tech Stack:** Python 3.9 · git worktree · unittest

**Spec:** `docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md` — §2 · §4 의 PR 2 · AC7–AC12

## Global Constraints

- `ledger cleanup` 의 기존 안전 규칙(표지를 쥔 세션만 · 심볼릭 링크 거절 · `disposable_kind` 판정 · 스위트 잠금 중 대조 사본 거절 · 브랜치는 지우지 않음)은 바꾸지 않는다.
- `plugins/*/scripts/*.py` 의 `open(` · `.read_text(` 에는 `encoding=`. `"python3"` 리터럴 금지. `re.compile` 리터럴은 `"## 6. 사용자 원문"` 앞머리와 3글자 넘게 겹치지 않게(`test_check_brief.sh` §6단일화).
- 잠금 판정 · 지우기 판정은 보안 갈래(`docs/testing.md` 「보안 갈래」 — 경로와 링크의 울타리 · 믿지 않는 입력의 검증): 변이 넷(삭제 · 추가 · 반전 · 형태 바꾸기)으로 RED 를 보이고 양성 대조를 둔다. 변이 전에 커밋하고, 되돌릴 때는 `git checkout HEAD -- <파일>` 뒤 `git diff HEAD` 로 확인한다. 변이 사본은 결과를 적은 뒤 지운다.
- 테스트를 돌릴 때 `PYTHONDONTWRITEBYTECODE=1`. 과제는 고친 파일을 덮는 테스트만 돌린다 — 전체 스위트는 Task 6 에서 한 번.
- 출력 글(줄 · 사유)은 고정하지 않는다. 아래에 적힌 글은 예시이고, 시험은 종료 코드 · 파일과 줄의 상태 · 경로나 해시 같은 값만 단언한다 — 문장을 단언하지 않는다(2026-12-10 사용자 결정 — 말 지침을 걷어내는 방향).
- 판: spec-distill minor(PR 1 머지 뒤 main 이 12.13.1 이므로 12.14.0). 머지 직전 `origin/main` 판을 `git diff` 로 견주고, 움직였으면 그 위의 다음 minor 를 쓴다.
- 구현 커밋마다 트레일러 `Spec: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md`.

## Review Focus

1. 잠금 사유의 시각에 공백이 둘인 날짜(`Thu Dec  3`) — `ps -o lstart=` 도 같은 꼴이지만 공백 수가 다를 수 있다. 공백을 하나로 줄여 견준다. → Task 2 의 「한 자리 날짜」 케이스.
2. `ps` 가 없거나 실패하는 환경 — 실패는 닫힌 쪽(풀지 않음). → Task 2 의 `ps` 실패 케이스.
3. 에픽 칸이 비었거나 대소문자 · 공백이 다른 줄 — 글자 그대로 같은 줄만 대상이다. → Task 4 의 비대상 줄.
4. `--epic` 대상 경로가 이미 사라진 줄 — 지운 것으로 치고 줄만 뺀다(단건 `cleanup` 의 「사라진 리뷰 묶음」 처리와 같다). → Task 4.
5. 중첩 worktree 가 바깥보다 먼저 사라져 prunable 로만 남은 경우 — 막지 않고 지나간다. → Task 3.

---

### Task 1: 안 올린 커밋을 「남은 것」으로 보인다

**Files:**
- Modify: `plugins/spec-distill/scripts/conductor_ledger.py:185-194` (`dirty_lines`)
- Test: `plugins/spec-distill/tests/test_conductor_ledger.py` — `Resources` 클래스(414행~)

**Interfaces:**
- Produces: `dirty_lines(path: Path) -> list` 가 HEAD 가 detached 이고 그 커밋이 `git for-each-ref` 의 어느 ref(로컬 · 원격 브랜치 · 태그)와 다른 worktree 의 HEAD 에서도 닿지 않을 때 `"올리지 않은 커밋: <짧은 해시> — 어느 브랜치에도 없다"` 한 줄을 더한다. 브랜치에 서 있으면 더하지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `test_cleanup_check_lists_unreachable_detached_commit`: `add_wt("wt-d")`(detached) 안에서 빈 커밋 하나(`commit --allow-empty`) → `cleanup-check` 의 rc 1 · 출력에 그 커밋의 짧은 해시. 짝 `test_cleanup_check_detached_on_known_commit_is_clean`: 커밋하지 않은 detached worktree → rc 0. 짝 `test_cleanup_check_branch_commit_is_clean`: 브랜치 worktree 에서 커밋 → rc 0.
- [ ] **Step 2: 돌려서 첫 테스트만 실패하는 것을 본다** — `cd plugins/spec-distill/tests && PYTHONDONTWRITEBYTECODE=1 python3 -m unittest test_conductor_ledger.Resources -v 2>&1 | tail -20`
- [ ] **Step 3: `dirty_lines` 에 판정을 더한다** — 닿음 판정은 `git rev-list -n1 <HEAD> --not <다른 ref 전부와 다른 worktree HEAD>` 가 비어 있지 않은지로 한다.
- [ ] **Step 4: 돌려서 통과를 본다** — 같은 명령, `Resources` 전부 OK.
- [ ] **Step 5: 커밋한다** — `fix(spec-distill): 지우기 전 확인이 어느 브랜치에도 없는 커밋을 보인다`

---

### Task 2: Claude agent 잠금을 풀어도 되는지 가린다

> 2026-12-10 정정(사용자 결정 — 설계 §2 「잠금」): 아래 판정표는 바뀌었다. 하니스가 잠금 시각을 UTC 로 적고 `ps` 는 지역 시각으로 내서, 시작 시각 비교가 살아 있는 주인을 죽은 것으로 읽었다. 이제 `agent_lock_owner` 는 꼴만 보고 pid 를 낸다(`\d{1,10}` · ASCII). `pid_alive(pid) -> bool` 은 `os.kill(pid, 0)` 으로 본다(없음 → False · 권한 거부 → True · 그 밖은 예외). `may_unlock(reason, alive, explicit=False)` 의 판정은 이렇다: 잠기지 않음 → 푼다 · 다른 꼴 → 안 푼다(`explicit` 이어도) · 주인 죽음 → 푼다 · 살아 있음 → `explicit` 일 때만 푼다 · `alive` 예외 → 안 푼다. `ps_lstart` · `ancestor_pids` · 시각 꼴 검사는 뺐다.

**Files:**
- Modify: `plugins/spec-distill/scripts/conductor_ledger.py:167-182` (`worktrees` 가 `locked` 줄을 읽는다) · 새 함수 둘
- Test: `plugins/spec-distill/tests/test_conductor_ledger.py` — 새 클래스 `AgentLock`

**Interfaces:**
- Produces: `worktrees(root)` 의 항목에 `"locked": Optional[str]` — `locked` 줄이 없으면 `None`, 사유 없는 `locked` 면 `""`, 있으면 사유 글.
- Produces: `agent_lock_owner(reason: str) -> Optional[Tuple[int, str]]` — 사유가 `claude agent <이름> (pid <N> start <시각>)` 꼴이면 `(N, 시각)`, 아니면 `None`.
- Produces: `may_unlock(reason: Optional[str], ancestors: Iterable[int], lstart: Callable[[int], Optional[str]]) -> Tuple[bool, str]` — `(풀어도 되나, 사람에게 보일 까닭)`. `lstart(pid)` 는 살아 있으면 `ps -o lstart= -p <pid>` 의 글, 죽었거나 `ps` 가 실패하면 `None`, `ps` 자체를 못 부르면 예외. 판정:
  - `reason is None` → `(True, "잠기지 않음")`
  - 꼴이 아님 → `(False, "Claude agent 잠금이 아니다 — 풀지 않는다: <사유>")`
  - pid ∈ `ancestors` → `(True, "이 세션이 띄운 agent")`
  - `lstart(pid) is None` → `(True, "잠근 세션이 끝났다")`
  - 공백을 하나로 줄인 두 시각이 다름 → `(True, "잠근 세션이 끝났다(같은 번호의 다른 프로세스)")`
  - 같음 → `(False, "다른 세션이 아직 쓰고 있다 — 풀지 않는다(pid <N>)")`
  - `lstart` 가 예외 → `(False, "잠근 세션을 확인하지 못했다 — 풀지 않는다")`
- Produces: `ancestor_pids() -> List[int]` — `os.getpid()` 에서 `ps -o ppid= -p` 를 따라 1 까지.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `AgentLock` 에 `may_unlock` 표 시험(위 일곱 갈래 각각 하나 + 「한 자리 날짜」 `Thu Dec  3 10:33:06 2026` 와 `Thu Dec 3 10:33:06 2026` 이 같다고 보는 것). `agent_lock_owner` 에 실제 사유 줄 `claude agent agent-a23273d12d80f8676 (pid 7311 start Thu Dec  3 10:33:06 2026)` → `(7311, "Thu Dec  3 10:33:06 2026")`, 다른 꼴 셋(빈 글 · `manual hold` · pid 가 숫자가 아님) → `None`. `worktrees` 가 `git worktree lock --reason` 으로 잠근 worktree 의 사유를 읽는 것 하나.
- [ ] **Step 2: 돌려서 실패를 본다** — `python3 -m unittest test_conductor_ledger.AgentLock -v`
- [ ] **Step 3: 세 함수와 `worktrees` 의 `locked` 칸을 쓴다** — 사유 꼴은 `re.fullmatch` 로 본다(끝 개행 우회 방지).
- [ ] **Step 4: 돌려서 통과를 본다**
- [ ] **Step 5: 변이로 이빨을 본다(보안 갈래)** — 커밋한 뒤 `may_unlock` 에 넷: 「같음 → False」 줄 삭제 · 「꼴이 아님」 을 True 로 반전 · `ancestors` 판정 앞에 무조건 True 추가 · 시각 비교를 공백 정규화 없이 형태 바꾸기. 넷 다 RED. 양성 대조: 변이 없는 HEAD 에서 같은 명령 GREEN. 결과를 커밋 메시지 본문에 적는다.
- [ ] **Step 6: 커밋한다** — `feat(spec-distill): Claude agent 잠금을 풀어도 되는지 가린다`

---

### Task 3: `cleanup` 의 worktree 갈래가 잠금 · 중첩을 다룬다

> 2026-12-10 정정: `cleanup --path` 에 `--unlock` 을 더한다 — 살아 있는 주인의 Claude agent 잠금을 지휘자가 풀라고 넘기는 인자다(걸음 4, agent 가 돌아온 뒤). 시험은 이렇게 바뀐다: 죽은 주인 → rc 0 · 살아 있는 주인 → `--unlock` 없이 rc 1, 있으면 rc 0 · `manual hold` → `--unlock` 이 있어도 rc 1 · 중첩은 그대로.

**Files:**
- Modify: `plugins/spec-distill/scripts/conductor_ledger.py:1011-1023` (`c_cleanup` 의 `else` 갈래)
- Test: `plugins/spec-distill/tests/test_conductor_ledger.py` — `Resources`

**Interfaces:**
- Consumes: Task 1 `dirty_lines` · Task 2 `worktrees()["locked"]` · `may_unlock` · `ancestor_pids`.
- Produces: 단건 `cleanup --path <worktree>` 의 동작.
  1. 지울 worktree 아래 경로에 등록된 worktree(중첩)를 깊은 것부터 모은다. 폴더가 없는 것(prunable)은 건너뛴다.
  2. 중첩 · 바깥 모두에 `require_user_worktree` · `dirty_lines` · `may_unlock` 을 먼저 다 본다. 하나라도 남은 것이 있거나 풀 수 없으면 아무것도 지우지 않고 그 줄들과 「지우지 않았다 — 위 내용을 사용자에게 보이고 묻는다(--force 를 쓰지 않는다)」 를 내고 rc 1.
  3. 모두 되면 깊은 것부터 `git worktree unlock`(잠겼으면) → `git worktree remove` 한다. 실패하면 rc 3(지금과 같은 글).
  4. `## 자원` 에서 바깥 경로 줄을 빼는 것은 지금과 같다. 중첩 경로 줄이 있으면 함께 뺀다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — 넷.
  - `test_cleanup_unlocks_dead_agent_lock`: worktree 를 `git worktree lock --reason "claude agent agent-x (pid 999999 start Thu Dec  3 10:33:06 2026)"` 로 잠그고(없는 pid) `cleanup` → rc 0, 폴더 없음, 브랜치 남음.
  - `test_cleanup_keeps_live_foreign_lock`: 사유의 pid 를 이 테스트가 띄운 `sleep 60` 자식으로, 시각을 그 자식의 `ps -o lstart=` 로 → rc 1, 폴더 남음. (이 테스트 프로세스는 `sleep` 의 조상이지 자손이 아니므로 「이 세션」 이 아니다.) 끝에 자식을 죽인다.
  - `test_cleanup_keeps_non_agent_lock`: 사유 `manual hold` → rc 1.
  - `test_cleanup_nested_blocks_outer`: 바깥 worktree 안 `.claude/worktrees/qg-base-x` 에 detached worktree 를 더하고 그 안에 추적 안 된 파일 → rc 1, 둘 다 남음. 그 파일을 지우면 rc 0, 둘 다 없음.
- [ ] **Step 2: 돌려서 실패를 본다**
- [ ] **Step 3: `else` 갈래를 위 순서로 고친다**
- [ ] **Step 4: 돌려서 통과를 본다** — `Resources` · `AgentLock` 전부, 그리고 `test_ledger_sweep.py` · `test_ledger_wiring.sh`.
- [ ] **Step 5: 변이로 이빨을 본다(보안 갈래)** — 「먼저 다 본다」 를 「하나씩 보고 바로 지운다」 로 형태 바꾸기 → `nested_blocks_outer` RED. `may_unlock` 결과 무시(삭제) → `keeps_live_foreign_lock` RED. 양성 대조 GREEN.
- [ ] **Step 6: 커밋한다** — `feat(spec-distill): worktree 정리가 끝난 agent 잠금과 중첩 worktree 를 다룬다`

---

### Task 4: `cleanup --epic` — 그 에픽 몫 일회용을 한 번에 지운다

**Files:**
- Modify: `plugins/spec-distill/scripts/conductor_ledger.py` — `c_cleanup` 앞머리(`--epic` 이면 새 함수로), argparse 표 2196행(`--path` 와 `--epic` 중 하나 — `add_mutually_exclusive_group(required=True)`)
- Test: `plugins/spec-distill/tests/test_conductor_ledger.py` — 새 클래스 `EpicCleanup`

**Interfaces:**
- Consumes: 단건 `cleanup` 의 갈래(대조 사본 · 리뷰 묶음 · 자원 폴더 항목) — 줄마다 같은 규칙을 쓰도록 단건 처리 본문을 `_cleanup_one(root, a, path) -> Tuple[str, str]` 로 뽑아 둘이 함께 쓴다. 첫 값은 `"지움"` · `"건너뜀"`(스위트 잠금 중 · 살아 있는 agent) · `"못 지움"`, 둘째는 사람에게 보일 까닭. 단건 `cleanup` 은 이것을 지금의 종료 코드로 옮긴다 — 지움 0, 스위트 잠금 중 3(지금과 같음), 남은 것이 있어 묻는 worktree 1, 못 지움 3. 단건의 기존 시험(`Resources`)이 그대로 통과해야 한다.
- Produces: `cleanup --roadmap <로드맵> --session <세션> --epic <에픽>`.
  - 대상: `## 자원` 에서 `에픽` 칸 == `<에픽>`(글자 그대로) 이고 `disposable_kind` 가 `merge` · `pack` 이거나, `file` 이면서 부모 폴더 이름이 `tmp` 인 줄.
  - 건너뜀: `## 살아 있는 agent` 에서 에픽이 같은 줄의 `이름` 과 폴더 이름이 같은 `files/tmp/<이름>` — 「건너뜀 — 아직 도는 agent 의 폴더: <경로>」.
  - 출력: 줄마다 `지움 — <경로>` · `건너뜀 — <까닭>: <경로>` · `못 지움 — <까닭>: <경로>`, 마지막에 `정리 — 지움 <n> · 건너뜀 <n> · 못 지움 <n>`.
  - 종료 코드: 0 대상이 모두 지워졌다(대상 0개 포함) · 1 건너뛴 것이 있다(살아 있는 agent · 스위트 잠금 중) · 3 못 지운 것이 있다(1 과 함께면 3) · 5 표지를 쥐지 않았다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** — 한 기계 상태에 줄 여덟: 에픽 A1 의 `files/tmp/a1-impl`(대상) · A1 의 대조 사본 `merge-check/run-x/merged`(대상) · A1 의 `review/pack1`(대상) · A1 의 `files/relay/A1`(비대상) · A1 의 `files/report/A1`(비대상) · A2 의 `files/tmp/a2-impl`(비대상) · 에픽 칸 `-` 인 `files/tmp/misc`(비대상) · A1 의 `files/tmp/a1-fix` 인데 `## 살아 있는 agent` 에 `a1-fix · A1 · …` 가 있음(건너뜀).
  - `test_epic_cleanup_targets_only_its_disposables`: rc 1(건너뜀 하나) · 대상 셋은 폴더와 줄이 없음 · 비대상 넷과 건너뜀 하나는 폴더와 줄이 남음(센 수는 폴더 · 줄 상태로 확인한다 — 요약 줄의 글자를 단언하지 않는다).
  - `test_epic_cleanup_all_gone_is_zero`: 살아 있는 agent 줄을 지우고 다시 → rc 0.
  - `test_epic_cleanup_missing_path_drops_row`: 대상 폴더를 먼저 지워 두면 줄만 빠지고 `지움` 으로 센다.
  - `test_epic_cleanup_suite_lock_skips_copy`: 스위트 잠금을 쥔 채 → 대조 사본은 `건너뜀`, rc 1.
  - `test_epic_cleanup_needs_seat`: 표지 없이 → rc 5, 아무것도 지우지 않음.
  - `test_cleanup_needs_path_or_epic`: 둘 다 없거나 둘 다 주면 rc 2.
- [ ] **Step 2: 돌려서 실패를 본다** — `python3 -m unittest test_conductor_ledger.EpicCleanup -v`
- [ ] **Step 3: `_cleanup_one` 을 뽑고 `--epic` 갈래를 쓴다** — 단건 `cleanup` 의 기존 시험(`Resources`)이 그대로 통과해야 한다.
- [ ] **Step 4: 돌려서 통과를 본다** — `Resources` · `EpicCleanup` · `AgentLock` 전부.
- [ ] **Step 5: 변이로 이빨을 본다** — 대상 판정에서 「부모 폴더 이름이 `tmp`」 조건 삭제 → relay · report 가 지워져 RED. 에픽 비교를 `in` 으로 형태 바꾸기(`A1` 이 `A10` 에 맞음) — 픽스처에 `A10` 줄을 하나 두어 RED 가 나게 한다. 양성 대조 GREEN.
- [ ] **Step 6: 커밋한다** — `feat(spec-distill): cleanup --epic 으로 머지된 에픽의 일회용을 한 번에 지운다`

---

### Task 5: 스위트 대조가 사본을 만들기 전에 남은 공간을 본다

**Files:**
- Modify: `plugins/spec-distill/scripts/merge_check.py` — 새 함수 둘, `main` 의 `make_copies` 앞(609행 근처)
- Test: `plugins/spec-distill/tests/test_merge_check.sh`

**Interfaces:**
- Produces: `need_bytes(root: Path, rev: str) -> int` — `git ls-tree -r -l <rev>` 의 크기 합 × `SPACE_FACTOR` + `SPACE_MARGIN`. 상수 `SPACE_FACTOR = 3` · `SPACE_MARGIN = 2 * 1024**3`(설계 §2.4 — Step 5 의 실측으로 맞춘다).
- Produces: `free_bytes(path: Path) -> int` — `shutil.disk_usage(path).free`. 시험에서 갈아 끼울 수 있게 환경 변수 `SPEC_DISTILL_MERGE_CHECK_FREE_BYTES`(정수)가 있으면 그 값을 쓴다 — 이름이 시험용임을 주석에 밝힌다.
- 모자라면 `Stop(3, …)` — 글에는 필요한 공간과 남은 공간 수치를 싣는다(문장은 고정하지 않는다). 사본 · 실행 폴더를 만들지 않는다(잠금은 잡기 전에 본다).

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `SPEC_DISTILL_MERGE_CHECK_FREE_BYTES=1` 로 `mc` → rc 3 · `merge-check/run-*` 없음. 짝: 값을 `10**15` 로 → 지금과 같은 rc(0)와 머리 줄.
- [ ] **Step 2: 돌려서 실패를 본다** — `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_merge_check.sh 2>&1 | grep -E '공간|FAIL'`
- [ ] **Step 3: 두 함수를 쓰고 잠금을 잡기 전에 본다**
- [ ] **Step 4: 돌려서 통과를 본다**
- [ ] **Step 5: 계수를 실측으로 맞춘다** — 이 레포에서 실제 대조 한 번(`merge_check.py run --roadmap <아무 로드맵> --branch <이 브랜치> --keep-merged`)을 돌리며 실행 폴더의 최대 크기를 `du -sk` 로 1분마다 잰다(끝나면 남긴 사본을 `ledger cleanup` 으로 지운다). 「최대 크기 ÷ 추적 파일 크기 합」 이 3 을 넘으면 `SPACE_FACTOR` 를 그 값의 올림으로 바꾸고, 잰 값을 상수 옆 주석에 적는다.
- [ ] **Step 6: 커밋한다** — `feat(spec-distill): 스위트 대조가 남은 공간이 모자라면 띄우지 않는다`

---

### Task 6: 지휘 지시서 · 판 올림 · 끝에서 끝 (컨트롤러)

**Files:**
- Modify: `plugins/spec-distill/references/conductor-dispatch.md:36` (「늘 싣는 것」 5) · `:44` 근처(9 「스위트 잠금」 처럼 하위의 하위에도 싣는 줄)
- Modify: `plugins/spec-distill/references/conducting-step-4.md` 「판단」
- Modify: `plugins/spec-distill/references/conducting-step-6.md` 「기본값」
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md`

- [ ] **Step 1: 문서 시험을 먼저 찾는다** — `git grep -ln "conductor-dispatch.md\|conducting-step-4.md\|conducting-step-6.md" plugins/spec-distill/tests` 로 이 셋의 글자를 보는 시험을 찾고, 고칠 문장을 핀으로 박은 것이 있으면 그 시험을 새 문장에 맞춘다(지키던 뜻이 사라지지 않게).
- [ ] **Step 2: 세 문서를 고친다**
  - `conductor-dispatch.md` 5: 「하위는 자기 폴더만 쓰고 지운다」 를 뜻으로 바꾼다 — 하위는 자기 폴더만 쓴다 · 변이 사본 같은 일회용 사본은 결과를 적은 즉시 지운다 · 꼭대기 결과물은 두고 폴더는 머지 뒤 지휘자가 지운다. 하위가 띄우는 하위 agent 에게도 이 줄을 싣는다고 적는다.
  - `conducting-step-4.md`: 격리 하위 agent 가 돌아오면, 결과가 알려 준 worktree 경로(없으면 `## 살아 있는 agent` 의 worktree 칸)를 `ledger cleanup --roadmap <로드맵> --session <세션> --path <경로> --unlock` 으로 지운다(agent 가 돌아왔으므로 그 잠금을 풀어도 된다) · 경로가 둘 다 없으면 하니스가 이미 치운 것 · 다음 일꾼에게 넘길 실행 방식 작업 폴더가 있으면 백업한 뒤 지운다 · rc 1 이면 그 줄을 사용자에게 보이고 묻는다.
  - `conducting-step-4.md` 의 세션 담당자 갈래(2026-12-10 추가 — 지휘의 기본 일꾼은 hc 세션이다): 세션 담당자는 에픽 worktree 에서 `--cwd` 로 돌고, 그 세션이 띄운 하위 agent 의 worktree 는 에픽 worktree 안에 중첩되며 잠금 주인은 그 세션 프로세스다. 거두기에서 세션을 닫은 **뒤에** 정리한다 — 닫으면 주인이 죽어 `--unlock` 없이 풀린다. 에픽 worktree 는 머지까지 쓰므로 여기서 지우지 않는다(걸음 6 이 중첩째 지운다).
  - `conducting-step-6.md`: 「머지된 에픽의 worktree 는 … 지운다」 바로 뒤에 「같은 자리에서 `ledger cleanup --roadmap <로드맵> --session <세션> --epic <에픽>` 으로 그 에픽의 일꾼 임시 폴더 · 남긴 대조 사본 · 리뷰 묶음을 지운다」. 결과를 사람에게 어떻게 보일지는 적지 않는다.
- [ ] **Step 3: 문서 시험과 부재 확인을 돌린다** — Step 1 에서 찾은 시험들 + `git grep -n "자기 폴더만 쓰고 지운다" plugins/` 가 0건(AC12).
- [ ] **Step 4: 판을 올리고 CHANGELOG 에 적는다** — `### Added`(`cleanup --epic`) · `### Changed`(worktree 정리의 잠금 · 중첩 · 안 올린 커밋, 대조 전 공간 확인, 지시서 셋). `shared/tests/test_changelog_integrity.sh` 를 돌린다.
- [ ] **Step 5: 커밋한다** — `docs(spec-distill): 머지 뒤 · 일꾼이 돌아온 뒤 정리하는 때를 지시서에 적는다`
- [ ] **Step 6: 끝에서 끝으로 걸어 본다** — 임시 레포에 로드맵 기계 상태를 만들고(`test_conductor_ledger.py` 의 `Repo` 받침과 같은 꼴), 에픽 하나에 tmp 폴더 · 대조 사본 · 잠긴 agent worktree(실제 하니스 잠금 꼴 — 시각은 UTC — 살아 있는 pid 로 잠금)와, 세션 담당자 길 하나(에픽 worktree 안에 중첩된 agent worktree, 이미 끝난 pid 로 잠금)를 두고, 걸음 4 의 `cleanup --path` → 걸음 6 의 `cleanup --epic` 을 차례로 불러 모두 사라지고 브랜치는 남는 것을 본다. 결과를 PR 본문에 싣는다.
- [ ] **Step 7: 전체 스위트(공유 스위트 잠금 아래 한 번) · qg** — PR 본문에 `Closes #393`, qg 판정, 끝에서 끝 결과.
