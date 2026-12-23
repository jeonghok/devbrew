# 지휘 자원 정리 (PR 1) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 지휘가 만든 워크트리와 임시 폴더가 만들 때 저절로 적히고, 끝나면 지워지고, 끊긴 것은 다음 시작 때 거둬지게 한다.

**Architecture:** 있는 장부 둘(지휘 장부의 `## 자원`, git config 의 주인 기록)을 잇는다. 지워도 되는지의 판정은 두 플러그인이 링크로 함께 싣는 `shared/workspace/reclaim.py` 하나에 모은다. 부르는 쪽은 장부 명령(`cleanup --agent`), 리뷰 상태(`back`), 지휘 시작 맞추기, qg 시작 넷이다.

**Tech Stack:** Python 3.9 문법(표준 라이브러리만) · bash 3.2 · git · unittest · 레포의 셸 테스트(`shared/tests/assert.sh`)

**Spec:** `docs/superpowers/specs/2026-12-23-conductor-resource-use-design.md` — 구현자는 §1–§4 와 Acceptance Criteria 를 함께 읽는다.

## Global Constraints

- 시작 조건: #507 이 머지돼 있다. #509 가 열려 있으면 차례를 사용자에게 묻는다.
- 「모든 규칙은 기본은 X, 일의 모양이 다르면 모델이 판단하고 이유를 적는다」. 자동 삭제의 조건(설계 §3)만 예외다 — 넓히지 않는다.
- 확인한 사실만 낸다. 확인하지 못했으면 지우지 않고 까닭과 함께 「남김」 으로 낸다.
- 하위 agent 띄우기 · 워크트리 만들기 · 임시 폴더 쓰기가 이 변경 때문에 거절되거나 멈추지 않는다.
- 정리의 어떤 실패도 지휘 시작 · qg 시작 · `back` 의 종료 코드와 판정을 바꾸지 않는다.
- 새 훅 · 새 장부 · 새 끄기 스위치가 없다. 브랜치는 지우지 않는다. `git worktree remove --force` 를 agent · qg 사본에 쓰지 않는다.
- 자동으로 거두는 대상은 `agent-<번호>`(목적 「qg 리뷰」)와 `qg-base-*` · `qg-head-*` 뿐이다.
- 새 책임은 새 모듈에 두고 있는 파일에는 부르는 줄만 더한다(`docs/plugin-authoring.md`). `open(` · `.read_text(` 에는 `encoding` 을 준다. 새 셸 테스트는 100755.
- 테스트는 바깥 경계로 확인하고 레포 함수는 가짜로 바꾸지 않는다. 가짜는 `hc` 하나다(PATH 앞의 실행 파일). 죽은 프로세스 번호는 실제로 띄웠다 끝낸 프로세스의 것이다(`docs/testing.md`).
- 화면 글 지시나 고정 문구, 그 글자를 확인하는 테스트를 새로 더하지 않는다. 스크립트가 낸 판결 줄은 여기에 들지 않는다.
- 실제 레포에서는 `--dry-run` 으로만 돌린다. 지우는 시험은 임시 레포에서만 한다.

## Review Focus

- 같은 세션에서 qg 를 다시 돌려 거둠 표시(`archived`)가 새 결과보다 오래됐다 → 거두지 않은 결과로 보고 남긴다 (Task 3)
- 지휘와 qg 가 같은 때에 거둬 한쪽이 먼저 지웠다 → 실패로 내지 않고 남은 기록만 뺀다 (Task 5)
- 바깥 명령이 느리거나 후보가 많다 → 정한 시간 안에 끝나고, 못 본 것은 「남김」 이다 (Task 5)
- 세션을 다시 연 리더가 같은 담당자를 다시 등록한다 → 줄이 둘이 되지 않고 프로세스 번호만 바뀐다 (Task 7)
- 레포 경로에 공백 · 한글이 있거나 `.claude/quality-gates/` 를 무시하지 않는다 → 엉뚱한 경로를 지우지 않고, 무시되지 않는다는 사실을 낸다 (Task 3)

## 설계에 없어 여기서 정한 것

| 정한 것 | 까닭 |
|---|---|
| 같은 이름 · 에픽으로 다시 등록하면 줄을 더하지 않고 바꿔 쓴다 | 설계가 이어 부르기 전에 등록을 한 번 더 부르게 한다. 지금 코드는 줄을 늘린다 |
| `archived` 가 결과 파일보다 오래됐으면 거두지 않은 것이다 | 남기는 쪽으로만 달라진다 |
| 살아 있는 리더의 잠금은 그 번호가 지금 세션의 `CLAUDE_PID` 와 같을 때만 푼다 | 다른 세션이 잠근 자리를 풀지 않는다 |
| 거두기와 늦은 등록 찾기는 세션의 첫 맞추기에서만 돈다 | 지금 「주인 모를 worktree」 구간과 같은 때다 |
| 지휘 시작이 빼는 자원 줄은 `.claude/worktrees/` 아래와 그 로드맵의 `files/tmp/` 아래를 가리키는 것뿐이다 | 다른 서버나 디스크의 경로는 없는지 확인할 수 없다 |
| 거두기 전체에 60초 한도를 둔다 | 바깥 명령마다의 한도(20초)만으로는 후보가 많을 때 시작이 늘어진다 |
| 워크트리를 실제로 지우는 `_remove_worktree` 는 `conductor_ledger.py` 에 남긴다 | 있는 정리 테스트를 고치지 않고 AC12 를 확인한다 |

## 파일

| 파일 | 맡는 일 |
|---|---|
| 새로 `shared/workspace/reclaim.py` | 지워도 되는지의 판정, 거두기, 명령줄 `sweep` |
| 새로 `shared/tests/test_reclaim.py` | 조건마다의 임시 레포 테스트 |
| 새로 `plugins/{spec-distill,quality-gates}/scripts/reclaim.py` | 위 모듈의 심볼릭 링크 |
| `shared/workspace/workspace.py` | 주인 기록의 칸 `pid` · `tmp` |
| `plugins/spec-distill/scripts/conductor_ledger.py` | `resource-dir` · `add` · `cleanup` |
| `plugins/spec-distill/scripts/owner_record.py` | 칸 둘을 넘기는 인자 |
| `plugins/spec-distill/scripts/qg_review_state.py` · `conductor_sync.py` | 정리와 거두기를 부르는 자리 |

---

### Task 0: 시작 확인

**Files:** 없음

- [ ] **Step 1:** `gh pr view 507 --json state` 가 `MERGED` 인지 본다. 아니면 멈추고 알린다.
- [ ] **Step 2:** `gh pr view 509 --json state` 가 `OPEN` 이면 어느 쪽이 먼저일지 사용자에게 묻는다.
- [ ] **Step 3:** `git fetch origin` 뒤 `git merge origin/main`. 충돌하면 멈추고 알린다.
- [ ] **Step 4:** 이 계획이 이름으로 가리키는 함수(`c_add` · `resource_dir` · `c_resource_dir` · `_plan_and_held` · `c_cleanup` · `c_cleanup_epic` · `c_back` · `seg_orphans` · `sync` · `own` · `_owner_cell`)가 그대로 있는지 `grep -n` 으로 본다. 바뀐 것은 계획의 그 자리를 고치고 커밋에 까닭을 적는다.
- [ ] **Step 5:** 기준 확인: `python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py plugins/spec-distill/tests/test_conductor_sync.py plugins/spec-distill/tests/test_qg_review_state.py shared/tests/test_workspace.py`. 이미 실패하는 것이 있으면 이름을 적어 둔다.

---

### Task 1: 주인 기록의 칸 둘 (AC3 의 바탕)

**Files:**
- Modify: `shared/workspace/workspace.py`(`OWNER_FIELDS` · `own` · `cmd_own` · `build_parser`) · `shared/workspace/workspace-convention.md`
- Test: `shared/tests/test_workspace.py`

**Interfaces:**
- Produces:
  - `OWNER_FIELDS = ("session", "epic", "purpose", "created", "pid", "tmp")`
  - `own(worktree, session, epic, purpose, pid=None, tmp=None) -> Tuple[int, str]` — `pid` 가 `None` 이면 환경의 `CLAUDE_PID`, 빈 글이면 적지 않는다. 숫자가 아닌 `CLAUDE_PID` 도 적지 않는다.
  - `set_owner_field(worktree: str, field: str, value: str) -> Tuple[int, str]` — 있는 기록의 칸 하나만 바꾼다. 기록이 없으면 `(NONE, 사유)`.
  - `HC_ABSENT = "hc 없음"` — `hc_sessions()` 가 이 상수를 사유로 낸다.
  - 명령줄 `own … [--pid <번호>] [--tmp <절대경로>]`

- [ ] **Step 1: 실패하는 테스트를 하나씩 쓴다**
  - `test_own_records_pid_from_env` — `CLAUDE_PID=4242` 로 `own` → `list --json` 의 주인 칸 `pid == "4242"`, `tmp is None`
  - `test_own_records_tmp_with_spaces` — `--tmp "/x/가 나/t"` → 같은 글자로 읽힌다
  - `test_own_without_pid_leaves_it_empty` — `CLAUDE_PID` 없음 · `abc` 둘 다 `pid is None`, rc 0
  - `test_set_owner_field_changes_only_that_field` — `pid` 를 바꾼 뒤 `session` · `epic` · `purpose` · `created` · `tmp` 가 그대로다
- [ ] **Step 2:** `python3 -m unittest shared/tests/test_workspace.py` → 새 케이스가 실패한다(`unrecognized arguments: --tmp` 등)
- [ ] **Step 3:** 구현한다. `set_owner_field` 는 `_locate` 로 이름을 얻고 `_owner_records` 로 기록이 있는지 본 뒤 `_config_write` 한 번으로 쓴다.
- [ ] **Step 4:** 같은 명령 → 통과
- [ ] **Step 5:** 약속 문서의 주인 기록 표에 칸 둘(값 · 없으면 어떻게 읽는지)을 더한다. 「지울 근거로 쓰지 않는다」 는 뜻의 문장이 있으면 `reclaim.py` 가 읽는다는 사실로 고친다.
- [ ] **Step 6: Commit** — `feat(workspace): 주인 기록에 만든 프로세스와 짝 임시 폴더를 적는다`

---

### Task 2: 판정 함수를 공용 모듈로 옮긴다 (AC12)

**Files:**
- Create: `shared/workspace/reclaim.py` · `plugins/spec-distill/scripts/reclaim.py` · `plugins/quality-gates/scripts/reclaim.py`(둘 다 `../../../shared/workspace/reclaim.py` 링크)
- Modify: `plugins/spec-distill/scripts/conductor_ledger.py:78-290` · `:1053`, `shared/README.md`(`workspace/` 행)
- Test: 있는 `plugins/spec-distill/tests/test_conductor_ledger.py` 를 **고치지 않고** 쓴다

**Interfaces:**
- Produces(`reclaim.py`, 지금 `conductor_ledger.py` 의 것과 글자까지 같은 동작): `class Fail(Exception)`(`rc`) · `git(cwd, *args) -> (rc, out, err)` · `worktrees(root) -> list` · `agent_lock_owner(reason)` · `pid_alive(pid)` · `may_unlock(reason, alive, explicit=False, own=True)` · `dirty_lines(path, planned=frozenset())` · `unreachable_head_lines(path, planned=frozenset())` · `is_nested_folder_line(rp, line, inner)`
- `conductor_ledger.py` 는 이 이름들을 `from reclaim import …` 로 받아 `L.<이름>` 이 그대로 풀리게 한다. `_is_nested_folder_line` 은 부르는 자리를 새 이름으로 바꾼다. `L.git` 은 `conductor_ledger.py` 에 자기 정의로 남긴다 — 있는 테스트가 그것을 바꿔 끼운다.

- [ ] **Step 1:** 링크 둘을 만들고 `git add` 한다. 모듈 머리는 형제를 링크 자리에서 찾는다: `sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))`(경로를 풀지 않는다 — `repo_defaults.py` 와 같다).
- [ ] **Step 2:** 함수를 옮긴다. 본문은 바꾸지 않는다.
- [ ] **Step 3:** `python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py plugins/spec-distill/tests/test_conductor_sync.py plugins/spec-distill/tests/test_conductor_note.py` → Task 0 과 같은 결과. 테스트 파일의 diff 는 0줄이다.
- [ ] **Step 4:** `bash shared/tests/test_copy_of_contract.sh && bash shared/tests/test_no_new_duplication.sh && bash shared/tests/test_python_floor.sh` 와 `python3 -m unittest plugins/quality-gates/tests/test_utf8_explicit.py` → 통과
- [ ] **Step 5: Commit** — `refactor(workspace): 워크트리 정리 판정을 공용 모듈로 옮긴다`

---

### Task 3: qg 담당자 워크트리를 가려 거둔다 (AC7 · AC8 · AC11 의 워크트리)

**Files:**
- Modify: `shared/workspace/reclaim.py`
- Create: `shared/tests/test_reclaim.py`

**Interfaces:**
- Consumes: Task 1 의 `pid` 칸 · `HC_ABSENT`, Task 2 의 함수, `workspace._owner_records` · `_admin_dirs` · `_owner_cell` · `hc_sessions` · `process_cwds` · `_inside`
- Produces:
  - `QG_WORK = "qg 리뷰"` · `KEEP_FILE = "devbrew-keep.txt"` · `ARCHIVED = "archived"` · `BUDGET_S = 60.0`
  - `class Scan(root, budget_s=BUDGET_S)` — `root` · `common` · `items` · `records` 와, 처음 물을 때 한 번만 읽는 `sessions() -> (Optional[list], str)` · `owner(path) -> dict`(`_owner_cell` 의 꼴) · `fresh() -> Scan`(남은 시간은 이어받는다)
  - `agent_reasons(scan, w: dict, reported=False, abandon=False) -> List[str]` — 빈 목록이면 지워도 된다. `reported` 는 표의 둘째 · 셋째 조건을 보지 않고, `abandon` 은 `KEEP_FILE` 하나를 세지 않는다(Task 8 이 쓴다)
  - `uncollected_lines(path) -> List[str]` — `KEEP_FILE` 과 거두지 않은 qg 결과. 상태를 읽지 못하면 그 사실이 한 줄이다
  - 명령줄 `reclaim.py sweep [--repo <경로>] [--dry-run]` — rc 0, 레포를 못 읽으면 4

판정 줄은 표준 출력에 한 줄씩이다: `지움 — <경로>` · `지울 것 — <경로>`(`--dry-run`) · `남김 — <까닭>: <경로>` · `남김 <n>개 — <까닭>: <경로>, <경로>`(까닭이 같은 것) · `거둘 것 없음`.

- [ ] **Step 1: 준비물** — `test_reclaim.py` 에 임시 레포 하나를 세우는 `Rig`. 경로는 `<임시>/가 나/repo` 다(공백 · 한글). `.gitignore` 에 `.claude/` 가 있다.
  - `rig.agent(num, purpose="qg 리뷰", pid=<죽은 번호>)` — `<repo>/.claude/worktrees/agent-<num>` 을 `worktree-agent-<num>` 브랜치로 만들고 기록을 적는다
  - `rig.sweep(*args) -> (rc, 줄들)` — `plugins/spec-distill/scripts/reclaim.py` 를 하위 프로세스로 부른다. `PATH` 는 가짜 `hc`(빈 터미널 목록) + `/usr/bin:/bin:/usr/sbin:/sbin`
- [ ] **Step 2: 모두 맞는 짝부터** — `test_finished_qg_worktree_is_removed`

```python
wt = rig.agent("a1")
rc, out = rig.sweep()
self.assertEqual(rc, 0)
self.assertIn("지움 — %s" % wt, out)
self.assertFalse(wt.exists())
self.assertEqual(rig.owner_keys("agent-a1"), [])
self.assertIn("worktree-agent-a1", rig.branches())
```

- [ ] **Step 3:** 돌려 실패를 보고(`invalid choice: 'sweep'` 류), 그것만 통과시킨다. 지우기 직전에 `scan.fresh()` 로 다시 판정하고, 죽은 주인의 잠금만 풀고, `--force` 없이 지운 뒤 `workspace.disown_name` 을 부른다.
- [ ] **Step 4: 하나씩 어긋난 짝을 하나씩 더한다** — 케이스마다 `wt.exists()` 이고 그 경로의 「남김」 줄에 아래 낱말이 있다.

| 테스트 | 어긋난 하나 | 까닭의 낱말 |
|---|---|---|
| `test_kept_without_owner_record` | 기록 없음 | `주인 기록이 없다` |
| `test_kept_with_stale_record` | `created` 가 1시간 이르다 | `오래됐다` |
| `test_kept_other_work` · `test_kept_empty_purpose` | 목적 `구현` · 빈 칸 | `qg 담당자의 것이 아니다` |
| `test_kept_live_creator` | `pid` 가 살아 있는 프로세스 | `만든 세션이 살아 있다` |
| `test_kept_unknown_creator` | `pid` 없음 · 잠금 없음 | `끝났는지 모른다` |
| `test_kept_live_lock_beats_dead_pid` | 산 프로세스의 agent 잠금, `pid` 는 죽음 | `만든 세션이 살아 있다` |
| `test_kept_foreign_lock` | `git worktree lock --reason 손으로` | `Claude agent 잠금이 아니다` |
| `test_kept_visible_session` | `hc` 가 그 안에서 도는 live 터미널을 낸다 | `안에서 도는 세션` |
| `test_kept_when_hc_unreadable` | `hc` 가 rc 1 | `확인하지 못했다` |
| `test_kept_uncommitted` · `test_kept_untracked` | 고친 파일 · 새 파일 | `커밋하지 않은 변경` |
| `test_kept_keep_file_even_if_ignored` | `.gitignore` 가 무시하는 `devbrew-keep.txt` | `devbrew-keep.txt` |
| `test_kept_commit_only_here` | 자기 브랜치에만 있는 커밋 | `다른 브랜치에 없는 커밋` |
| `test_kept_commit_only_in_tag` · `test_kept_commit_only_in_other_head` · `test_kept_commit_only_in_own_remote_branch` | 태그 · 다른 워크트리의 HEAD · `origin/worktree-agent-a1` 에만 있다 | `다른 브랜치에 없는 커밋` |
| `test_kept_on_other_branch` | `feature/x` 에 서 있다 | `다른 일의 브랜치` |
| `test_kept_sdd_workspace` | `.superpowers/sdd/progress.md` | `실행 방식 작업 폴더` |
| `test_kept_verdict` · `test_kept_findings_only` · `test_kept_differential_only` | `## 판정` 이 있는 `result.md` · `findings-pre-merge.yaml` 만 · `differential.yaml` 만 | `거두지 않은 qg 결과` |
| `test_kept_archived_older_than_result` | `archived` 가 결과보다 60초 이르다 | `거두지 않은 qg 결과` |

- [ ] **Step 5: 지워지는 쪽의 짝을 더한다** — 셋 다 `wt` 가 사라진다.
  - `test_removed_when_hc_is_absent` — `PATH` 에 `hc` 가 없다
  - `test_removed_with_result_skeleton` — `## 판정` 없는 `result.md` 만 있다
  - `test_removed_when_archived` — 결과 셋과 그보다 늦은 `archived`
- [ ] **Step 6: 대상이 아닌 것** — `test_named_and_suite_copies_are_never_removed`: 조건이 모두 맞는 `.claude/worktrees/my-topic` 과 `<상태 폴더>/conductor/rm/merge-check/run-1/base` 가 남는다. `test_unignored_result_folder_is_named`: `.gitignore` 가 빈 레포에 `archived` 까지 있는 결과 → 남고, 까닭에 `.claude/quality-gates/` 와 `무시` 가 있다. `test_dry_run_removes_nothing`: `지울 것 — ` 줄이 나오고 폴더와 기록이 그대로다.
- [ ] **Step 7:** `python3 -m unittest shared/tests/test_reclaim.py` → 통과
- [ ] **Step 8: 망가뜨려 본다** — 커밋한 뒤, `agent_reasons` 의 조건마다 그 조건을 건너뛰게 바꿔 같은 이름의 테스트가 실패하는지 본다. 되돌린 뒤 `git status` 가 깨끗하다. 실패하지 않은 조건이 있으면 테스트를 고친다. 결과 표를 커밋 메시지에 싣는다.
- [ ] **Step 9: Commit** — `feat(workspace): 끝난 qg 담당자의 워크트리를 조건을 모두 볼 때만 거둔다`

---

### Task 4: qg 사본과 중첩 워크트리 (AC25 · AC7 의 중첩)

**Files:** Modify `shared/workspace/reclaim.py` · Test `shared/tests/test_reclaim.py`

**Interfaces:**
- Consumes: Task 3 의 `Scan` · `agent_reasons`
- Produces:
  - `copy_reasons(scan, w: dict, reported=False) -> List[str]`
  - `lossless(scan, oid: str, own: frozenset) -> bool` — `own` 은 커밋을 지켜 주는 것으로 치지 않을 브랜치 이름들. 사본에서는 그것을 품은 agent 워크트리의 자기 브랜치도 든다
  - `agent_reasons` 는 안쪽 워크트리를 종류에 맞는 함수로 보고, 어긋나면 `안쪽 워크트리 <경로>: <까닭>` 을 더한다

`lossless` 는 이 차례다.

1. `oid` 가 `own` 밖의 로컬 브랜치나 원격 추적 브랜치에서 닿으면 참.
2. 부모가 하나면, 부모와 트리가 같고 부모가 `lossless` 일 때 참.
3. 부모가 둘이면, `git merge-tree --write-tree <p1> <p2>`(`combine-tips.sh` 와 같은 호출)가 rc 0 이고 첫 줄이 `oid` 의 트리와 같으며 두 부모가 모두 `lossless` 일 때 참.
4. 그 밖과 git 실패는 거짓. 본 커밋은 기억해 두고, 64개를 넘기면 거짓이다.

- [ ] **Step 1: 테스트를 하나씩** — `rig.copy(outer, "qg-base-x1", rev, purpose="qg-base", pid=<죽은 번호>)` 로 `<outer>/.claude/worktrees/` 바로 아래에 detached 로 만든다.
  - `test_copy_removed_from_another_worktree` — 다른 워크트리에서 `sweep` 해도 지워진다
  - 남는 것: `test_copy_kept_wrong_place`(`<repo>/tmp/qg-base-x1`) · `_wrong_purpose` · `_without_record` · `_stale_record` · `_live_creator` · `_visible_session` · `_untracked` · `_on_branch` · `_commit_only_here`
  - `test_sealed_copy_with_same_tree_is_removed` — 트리가 부모와 같은 `qg: sealed` 커밋
  - `test_sealed_copy_with_uncommitted_content_is_kept` — 같은 제목인데 파일 하나가 더 있다 → `다른 브랜치에 없는 커밋`
  - `test_combined_copy_is_removed` — `commit-tree <합친 트리> -p b1 -p b2 -m "qg: combine step 1"` 위에 다시 봉인한 것
  - `test_combined_title_with_other_content_is_kept` · `test_combined_from_unreachable_parent_is_kept`
  - `test_outer_removed_with_clean_nested_copy` — 안쪽이 먼저, 바깥이 다음으로 지워진다
  - `test_outer_kept_when_nested_is_kept` — 안쪽에 산 잠금 → 둘 다 남고 바깥의 까닭이 `안쪽 워크트리` 로 시작한다
- [ ] **Step 2:** 케이스마다 실패를 본 뒤 구현하고, 파일 전체를 돌려 통과를 본다.
- [ ] **Step 3: 망가뜨려 본다** — `copy_reasons` 의 조건마다, 그리고 `lossless` 의 트리 비교 둘을 늘 참으로. 케이스가 실패해야 한다.
- [ ] **Step 4: Commit** — `feat(workspace): 남은 qg 사본을 내용까지 견줘 거둔다`

---

### Task 5: 짝 임시 폴더와 기록만 남은 것 (AC26 · AC10 · AC11)

**Files:** Modify `shared/workspace/reclaim.py` · Test `shared/tests/test_reclaim.py`

**Interfaces:**
- Consumes: Task 1 의 `tmp` 칸, `gc_common.safe_rmtree(target, root) -> bool`, `repo_defaults.CONDUCTOR_DIR`
- Produces:
  - `tmp_reason(scan, name: str, tmp: str) -> Optional[str]` — `None` 이면 지워도 된다
  - `remove(scan, w: dict, reported=False, abandon=False, with_tmp=True) -> Tuple[bool, List[str]]` — 다시 판정하고 지운다. (지웠나, 줄들)
  - `sweep(root, dry_run=False, budget_s=BUDGET_S) -> List[str]`
  - 줄 두 가지가 더해진다: `지움 — 임시 폴더 <경로>` · `기록 뺌 — <관리 이름>`

짝 폴더의 자리는 `<공통 git 폴더의 부모>/.claude/spec-distill/<CONDUCTOR_DIR>/<로드맵>/files/tmp/<이름>` 이다. `conductor` 부터 그 폴더까지 마디마다 링크가 아닌지 본다. 지운 뒤 폴더가 남았는지 다시 본다 — `safe_rmtree` 는 지우기 실패를 알리지 않는다.

- [ ] **Step 1: 테스트를 하나씩**
  - `test_pair_tmp_goes_with_worktree` — 둘 다 사라지고 기록도 없다
  - `test_pair_tmp_stays_when_worktree_stays`
  - `test_pair_tmp_kept_*` 넷 — `files/tmp/a/b`(한 단계 깊다) · `files/report/a` · 가운데 마디가 링크 · 같은 `tmp` 를 가리키는 기록이 둘. 넷 다 폴더와 링크 너머의 파일이 그대로다
  - `test_orphan_tmp_of_qg_worker_is_removed` — 워크트리를 먼저 지운 qg 담당자. `pid` 가 죽었으면 지워지고, 살아 있거나 없으면 남는다
  - `test_orphan_tmp_of_plan_worker_is_kept` — 목적 `계획` · `구현`
  - `test_record_without_worktree_and_tmp_is_dropped` — 목적과 관계없이 `기록 뺌` 이 나오고 키가 없다
  - `test_unrecorded_agents_are_grouped` — 기록 없는 셋이 한 줄(`남김 3개 — `)이고 경로 셋이 있다
  - `test_already_gone_is_not_a_failure` — `reclaim.remove` 에 넘긴 뒤 다른 프로세스가 먼저 지운 워크트리 → 「남김」 줄이 없고 기록이 빠진다
  - `test_budget_exhausted_keeps_and_says_so` — `reclaim.sweep(root, budget_s=0)` → 아무것도 지우지 않고 `시간` 이 든 「남김」
  - `test_sweep_does_not_touch_conductor_ledger` — `## 자원` 이 있는 `machine.md` 의 바이트와 mtime 이 그대로다. 읽지 못하게 권한을 뺀 채로도 rc 0 이다
  - `test_quality_gates_link_runs` — `plugins/quality-gates/scripts/reclaim.py` 를 `python3 -I -X utf8` 로 불러도 같은 결과
- [ ] **Step 2:** 케이스마다 실패 → 구현 → 통과
- [ ] **Step 3: 망가뜨려 본다** — `tmp_reason` 의 조건마다
- [ ] **Step 4: Commit** — `feat(workspace): 짝 임시 폴더와 남은 기록을 함께 거둔다`

---

### Task 6: `resource-dir` 이 스스로 적는다 (AC1 · AC2)

**Files:** Modify `plugins/spec-distill/scripts/conductor_ledger.py`(`c_resource_dir` · `COMMANDS`) · Test `plugins/spec-distill/tests/test_conductor_ledger.py`

**Interfaces:**
- Consumes: 있는 `resource_dir(root, roadmap, kind, name) -> Path` · `add_resource(root, roadmap, session, cells)`
- Produces: `ledger resource-dir --kind tmp --name <이름> [--epic <에픽>] [--purpose <용도>]` → 표준 출력은 만든 경로 한 줄. 폴더 이름은 `<이름>-<16진수 16자>`(`secrets.token_hex(8)`). 함수 `resource_dir` 의 동작은 그대로다.

- [ ] **Step 1: 테스트를 하나씩**
  - `test_tmp_dir_is_recorded_and_never_reused`

```python
a = self.tmp_dir("A1-plan", "--epic", "A1", "--purpose", "계획")
b = self.tmp_dir("A1-plan", "--epic", "A1", "--purpose", "계획")
self.assertNotEqual(a, b)
self.assertEqual([(r["종류"], r["경로"], r["에픽"], r["용도"]) for r in self._rows()],
                 [("tmp", str(a), "A1", "계획"), ("tmp", str(b), "A1", "계획")])
shutil.rmtree(a)
self.assertNotIn(self.tmp_dir("A1-plan"), (a, b))
```

  - `test_tmp_dir_without_epic_uses_dash` — 에픽 칸이 `-`
  - `test_tmp_dir_by_non_holder_still_works` — 다른 세션이 표지를 쥠 · 세션 번호 없음 · 깨진 기계 상태 셋 다 rc 0, 폴더가 있고, 표준 오류에 `적지 못했다`, 장부는 그대로
  - `test_report_and_relay_dirs_are_not_recorded` — 명령과 함수 둘 다 줄이 없다
  - 있는 `test_resource_dir_creates_and_cleanup_removes` 의 `tmp` 기대값을 「부모가 `files/tmp`, 이름이 `A1-plan-` 으로 시작」 으로 고치고, 그 종류의 손 등록을 뺀다
- [ ] **Step 2:** 실패를 본 뒤 구현한다. 차례는 이름 정하기 → 줄 적기 → 만들기다. `mkdir` 이 `FileExistsError` 를 내면 새 값으로 다시 한다. 적기의 `Fail` 은 표준 오류 한 줄로 접는다. 이름 · 링크 검사의 `Fail` 은 지금처럼 낸다.
- [ ] **Step 3:** `python3 -m unittest plugins/spec-distill/tests/test_conductor_ledger.py` → 통과
- [ ] **Step 4: Commit** — `feat(spec-distill): 임시 폴더를 만들 때 장부에 저절로 적는다`

---

### Task 7: 등록이 워크트리까지 적는다 (AC3 · AC24)

**Files:** Modify `plugins/spec-distill/scripts/conductor_ledger.py`(`c_add` · `COMMANDS`) · `owner_record.py` · Test `test_conductor_ledger.py`

**Interfaces:**
- Consumes: Task 1 의 `own` · `set_owner_field`, Task 3 의 `Scan.owner`
- Produces:
  - `ledger add --section "살아 있는 agent" --cells … [--tmp <절대경로>]`. 다른 절에 `--tmp` 를 주면 rc 2
  - `agent_worktree(root, name: str, cell: str) -> Optional[Path]` — `<메인>/.claude/worktrees/agent-<이름>`(이름이 이미 `agent-` 로 시작하면 그대로)이 등록돼 있으면 그것, 아니면 칸이 메인 아닌 등록된 워크트리의 절대경로일 때 그것, 아니면 `None`
  - `record_worktree(root, roadmap, session, row, path, tmp, pid=None) -> None` — 자원 줄(같은 경로가 있으면 더하지 않는다)과 주인 기록. 실패는 표준 오류 한 줄
  - `owner_record.record(verb, worktree, repo=None, purpose=None, name=None, epic=None, pid=None, tmp=None)`

맞는 기록은 이 워크트리보다 오래되지 않았고, 에픽이 같고, 목적이 같거나 「에픽」 인 것이다. 맞으면 `pid` 가 다를 때 그 칸만, `--tmp` 를 받았는데 칸이 비었을 때 그 칸만 고친다. 맞지 않으면 다시 쓰되 `--tmp` 가 없으면 있던 `tmp` 를 이어 적는다. 에픽 글자는 `<로드맵 폴더 이름>/<에픽>` 이다.

- [ ] **Step 1: 테스트를 하나씩**
  - `test_add_agent_by_number_records_worktree` — 칸에 「agent 격리 worktree」 라고 적어도 worktree 칸이 실제 경로이고, 자원 줄 하나, 기록의 `purpose` 는 일 칸 · `pid` 는 `CLAUDE_PID` · `tmp` 는 준 경로
  - `test_add_agent_without_worktree_registers_as_given` — rc 0, 받은 칸 그대로, 자원 줄 없음
  - `test_add_session_worker_records_epic_worktree` · `test_add_main_or_plain_folder_only_registers` · `test_add_remote_cell_only_registers`(`srv:/x/y`)
  - `test_add_again_keeps_matching_record` — `created` 가 그대로다. 목적 「에픽」 인 기록도 그대로다
  - `test_add_again_updates_only_pid` — `CLAUDE_PID` 를 바꿔 다시 부르면 `pid` 만 바뀌고 살아 있는 agent 줄은 하나다
  - `test_add_new_work_on_same_agent_rewrites_purpose` — 「qg 리뷰」 였던 agent 를 「구현」 으로 등록하면 목적이 바뀌고 `tmp` 는 남는다(거두기가 구현 담당자를 qg 로 읽지 않는다)
  - `test_add_survives_record_failure` — `.git/config.lock` 이 있어 기록이 실패해도 rc 0 이고 줄이 있다
- [ ] **Step 2:** 실패 → 구현 → `test_conductor_ledger.py` 전체 통과
- [ ] **Step 3: Commit** — `feat(spec-distill): 담당자를 등록하면 워크트리와 주인을 함께 적는다`

---

### Task 8: `cleanup --agent` 와 남길 것을 지키는 정리 (AC5)

**Files:** Modify `plugins/spec-distill/scripts/conductor_ledger.py`(`c_cleanup` · `c_cleanup_epic` · `_plan_and_held` · `_path_or_epic`) · Test `test_conductor_ledger.py`

**Interfaces:**
- Consumes: Task 3 의 `agent_reasons(…, reported, abandon)` · `uncollected_lines`, Task 5 의 `remove` · `tmp_reason`, Task 7 의 `agent_worktree`
- Produces:
  - `ledger cleanup --agent <이름> [--abandon]` — rc 0 거둠 · 1 남김(까닭 줄) · 2 잘못된 인자 · 3 지우다 실패 · 5 표지 없음. `--abandon` 은 `--agent` 와만, `--unlock` 은 `--path` 와만
  - `cleanup_agent(root, roadmap, session, name, abandon=False) -> Tuple[int, List[str]]` — Task 9 가 부른다
  - `KEEP_TMP_WORKS = ("계획", "구현", "머지 준비")`

`reported` 일 때 잠금은 이렇게 본다. 담당자 워크트리의 agent 잠금은 주인이 죽었거나 그 번호가 `CLAUDE_PID` 와 같을 때 푼다. 안쪽 워크트리의 산 잠금은 누구 것이든 남긴다. 일은 살아 있는 agent 줄에서, 없으면 주인 기록의 목적에서 읽는다. 일이 비었거나 `KEEP_TMP_WORKS` 의 낱말로 시작하면 임시 폴더와 그 자원 줄을 남긴다.

- [ ] **Step 1: 테스트를 하나씩**
  - `test_cleanup_agent_removes_everything_of_a_qg_worker` — 워크트리 · 짝 폴더 · 기록 · 자원 줄 둘 · agent 줄이 없다. 잠금은 `claude agent agent-a1 (pid <CLAUDE_PID> start x)`
  - `test_cleanup_agent_keeps_tmp_of_builders` — `계획` · `구현` · `머지 준비` · 빈 목적마다 워크트리만 없고 폴더와 그 자원 줄이 있다
  - `test_cleanup_agent_removes_tmp_of_other_workers` — 일이 `조사`
  - `test_cleanup_agent_keeps_all_when_one_condition_fails` — 고친 파일 · 거두지 않은 결과 · 다른 산 세션의 잠금 · 안쪽의 산 잠금마다 rc 1, 까닭이 나오고 다섯이 모두 그대로다
  - `test_cleanup_agent_keep_file_needs_abandon` — 없으면 rc 1. `--abandon` 이면 지워진다. 고친 파일이나 거두지 않은 결과가 함께 있으면 `--abandon` 이어도 rc 1 이고 `devbrew-keep.txt` 가 그대로 있다
  - `test_cleanup_agent_without_worktree_drops_the_rest`
  - `test_cleanup_agent_leaves_a_session_worker_on_epic_branch` — 에픽 브랜치에 선 워크트리는 rc 1
  - `test_cleanup_path_keeps_agent_worktree_with_leftovers` — `--unlock` 을 줘도 무시되는 `devbrew-keep.txt` 나 거두지 않은 결과가 있으면 rc 1. `cleanup-check` 도 같은 줄을 낸다
  - `test_cleanup_epic_keeps_live_agents_folder` — 이름이 `a1-plan` 인 산 agent 가 있으면 `a1-plan` · `a1-plan-0011…` 이 남고 `a1-planner-…` 는 지워진다. 산 agent 의 워크트리 기록이 `tmp` 로 가리키는 폴더도 이름과 관계없이 남는다
- [ ] **Step 2:** 실패 → 구현 → 전체 통과. `--abandon` 은 지우기 직전에 표시 파일을 치우고, 지우기가 실패하면 같은 내용으로 되돌려 놓는다.
- [ ] **Step 3: 망가뜨려 본다** — `reported` · `abandon` 이 건너뛰는 조건을 하나씩 더 넓혀 본다. 해당 케이스가 실패해야 한다.
- [ ] **Step 4: Commit** — `feat(spec-distill): 돌아온 담당자의 자리를 한 번에 거둔다`

---

### Task 9: `back` 이 정리를 부른다 (AC6 · AC23)

**Files:** Modify `plugins/spec-distill/scripts/qg_review_state.py`(`c_back` · 인자) · Test `plugins/spec-distill/tests/test_qg_review_state.py`

**Interfaces:**
- Consumes: Task 8 의 `L.cleanup_agent`
- Produces: `back … [--reported]`. 첫 줄 `할 일 · next 를 부른다 · …` 과 종료 코드는 그대로이고, 정리의 줄은 그 뒤에 붙는다. `WORKER_DONE = "worker-done"`

- [ ] **Step 1: 테스트를 하나씩**
  - `test_back_cleans_when_all_three` — 얻은 결과 + `worker-done` + `--reported` → 담당자 워크트리가 없다
  - `test_back_only_judges_when_one_is_missing` — 셋 중 하나씩 뺀 세 경우에 워크트리가 있고, 상태 파일과 종료 코드가 앞 케이스와 같다
  - `test_back_cleanup_failure_changes_nothing` — 워크트리에 고친 파일 → 종료 코드 · 상태 파일이 같고 까닭 한 줄이 있다. 표지를 다른 세션이 쥔 경우도 같다
  - `test_back_with_team_target` — 대상 `t1-plan1` 로도 정리된다
  - `test_marker_alone_is_not_obtained` — 보관 폴더에 `worker-done` 만 있으면 「돌아옴」 으로 읽히고 `back` 뒤 「얻지 못함」 이다
- [ ] **Step 2:** 실패 → 구현 → `python3 -m unittest plugins/spec-distill/tests/test_qg_review_state.py plugins/spec-distill/tests/test_qg_review_state_walk.py plugins/spec-distill/tests/test_qg_review_state_sweep.py` 와 `bash plugins/spec-distill/tests/test_qg_review_state_locks.sh` 통과. 상태를 쓴 **뒤에** 정리하고, 정리의 모든 예외를 한 줄로 접는다.
- [ ] **Step 3: Commit** — `feat(spec-distill): 리뷰 결과를 받으면 담당자의 자리를 거둔다`

---

### Task 10: 시작할 때 거둔다 (AC9 · AC10 · AC11 의 임시 폴더)

**Files:**
- Modify: `plugins/spec-distill/scripts/conductor_sync.py`(`sync` · 새 `seg_reclaim`) · `conductor_ledger.py`(함수 둘) · `plugins/quality-gates/skills/quality-pipeline/SKILL.md`(P2 펜스)
- Create: `plugins/quality-gates/tests/test_reclaim_at_setup.sh`(100755)
- Test: `plugins/spec-distill/tests/test_conductor_sync.py` · 위 새 파일

**Interfaces:**
- Consumes: Task 5 의 명령줄 `sweep`, Task 7 의 `agent_worktree` · `record_worktree`
- Produces:
  - `L.adopt_worktrees(root, roadmap, session) -> List[str]` — 자원 줄이 없는 살아 있는 agent 줄마다 워크트리를 찾아 적는다. `pid=""` · `tmp` 없음
  - `L.settle_resources(root, roadmap, session) -> List[str]` — 없어진 자리의 자원 줄을 빼고, 에픽이 `-` 인 임시 폴더마다 `남김 — 에픽이 적히지 않은 임시 폴더: <경로>` 를 낸다
  - 맞추기 구간 「거두기」 — 「주인 모를 worktree」 바로 앞, 세션의 첫 맞추기에서만. 줄이 `거둘 것 없음` 하나면 정상 구간, 아니면 이상 구간으로 원문을 낸다

- [ ] **Step 1: 맞추기 테스트를 하나씩**
  - `SEGMENTS` · `FIRST_ONLY` 에 「거두기」 를 더한다
  - `test_start_reclaims_and_drops_rows` — 끝난 qg 워크트리와 그 자원 줄이 있는 레포에서 첫 맞추기 뒤 둘 다 없다
  - `test_start_adopts_late_worktree` — 등록 뒤에 생긴 워크트리의 자원 줄과 기록이 생기고 `pid` 는 비어 있다
  - `test_start_lists_epicless_tmp` — 「남김」 이 나오고 폴더와 줄이 그대로다
  - `test_rows_outside_known_places_stay` — `/x/e3` · `srv:/x` 줄이 그대로다
  - `test_reclaim_failure_does_not_stop_sync` — 플러그인 사본에서 `reclaim.py` 를 늘 rc 4 로 끝나는 파일로 바꾼 경우와 `hc` 가 rc 1 인 경우에, 맞추기가 끝 묶음까지 가고 rc 가 같다. 앞의 것은 「거두기」 가 이상 구간이다
- [ ] **Step 2: qg 펜스 테스트** — `test_run_tmp_cleanup.sh` 처럼 `tests/lib/skill_fence.py` 로 P2 펜스를 뽑아 임시 레포에서 돌린다.
  - `p2_reclaims_finished_copy` — 끝난 `qg-base-*` 가 사라진다
  - `p2_continues_when_reclaim_fails` — `QG` 사본에서 `reclaim.py` 를 늘 rc 4 로 끝나는 파일로 바꿔도 펜스가 rc 0 이고 `preflight-stop rc=` 줄이 나온다
  - `p2_keeps_the_running_worktree` — 펜스를 돌린 워크트리는 `pid` 가 죽었어도 남는다
- [ ] **Step 3:** 실패를 본 뒤 구현한다. 펜스에 더할 줄은 `setup-qg.sh` 두 줄 다음의 하나다.

```bash
python3 -I -X utf8 "$QG/scripts/reclaim.py" sweep --repo "$TOP" || echo "[quality-gates] 남은 자리를 거두지 못했다 — 계속한다" >&2
```

- [ ] **Step 4:** 두 테스트와 `bash plugins/quality-gates/tests/test_run_tmp_cleanup.sh` · `bash plugins/quality-gates/tests/test_e2e_docs.sh` 통과
- [ ] **Step 5: Commit** — `feat(spec-distill,quality-gates): 시작할 때 끊겨 남은 자리를 거둔다`

---

### Task 11: 지시서 (AC4 · AC14)

**Files:**
- Modify: `plugins/spec-distill/skills/epic-conductor/references/qg-review.md` · `plugins/spec-distill/references/{conducting,conducting-step-1,conducting-step-3,conducting-step-4,conducting-step-6,conducting-team,conductor-dispatch}.md`
- Test: `plugins/spec-distill/tests/test_qg_review_reference.sh` · `test_conducting_loop.sh` · `test_conductor_dispatch_reference.sh`

**Interfaces:** Consumes: Task 6–10 의 명령 꼴

- [ ] **Step 1: 확인을 먼저 고친다** — 짧은 낱말만 문다.
  - `test_qg_review_reference.sh` — 보내는 글 펜스에서 `differential.yaml` · `archived` · `배경 작업` · `처음 브랜치` · `worker-done` · `마지막 보고` 의 줄 번호가 이 차례다. `devbrew-keep.txt` 가 있다. 옛 복사 줄(`L_copy`)의 확인은 뺀다
  - `test_conducting_loop.sh` — 걸음 1 의 `처음일 때만 거두기 · 주인 모를 worktree · 판 차이`, 걸음 3 의 `거절되거나 그 자리의 git 이 막히면`
- [ ] **Step 2:** 셋을 돌려 실패를 본다.
- [ ] **Step 3: `qg-review.md`** — 보내는 글의 첫 줄에 「옮기기 전에 지금 브랜치 이름을 적어 둔다(처음 브랜치)」 를 더하고, 「끝내기 전에 …」 줄을 아래로 바꾼다.

```text
끝맺음은 이 차례다.
1. qg 세션 폴더의 result.md · findings-pre-merge.yaml · differential.yaml 가운데 있는 것을 모두 <보관 폴더> 로 셸 복사하고, 복사가 끝나면 qg 세션 폴더에 빈 파일 archived 를 둔다.
2. 네가 띄운 배경 작업이 모두 끝나기를 기다린다.
3. 적어 둔 처음 브랜치로 돌아간다(`git switch <처음 브랜치>`).
4. <보관 폴더> 에 빈 파일 worker-done 을 둔다.
5. 마지막 보고를 한다.
질문을 남기고 멈추거나 결과를 옮기지 못했으면 3 · 4 를 하지 않는다. 네 worktree 꼭대기에 devbrew-keep.txt 를 만들어 까닭 한 줄을 적고, 그 까닭과 원본 자리를 보고한다. 옮기지 못한 결과에는 archived 를 두지 않는다. `git status` 에 devbrew-keep.txt 가 보이지 않으면 그 사실도 보고한다.
```

  같은 파일에서 함께 고칠 것:
  - 등록 줄에 `--tmp <그 담당자의 임시 폴더>` 를 더한다
  - 「돌아옴」 펜스에 `[--reported]` 를 더하고, 담당자의 마지막 보고를 받았을 때만 붙인다고 적는다
  - 멈춘 담당자를 이어 부르기 전에 등록을 한 번 더 부르고, 그 뒤 `devbrew-keep.txt` 를 지운다
  - 이어 부르지 않기로 했으면 쓸 자료를 옮긴 뒤 `ledger cleanup --agent <이름> --abandon` 을 부른다. 멈춘 보고를 받지 못했으면 부르지 않는다
  - 상태 파일이 없는 자리는 결과 · `worker-done` · 마지막 보고를 확인한 뒤 `ledger cleanup --agent <이름>` 을 부른다
- [ ] **Step 4: 지휘 지시서**
  - `conducting.md` 15행 · `conductor-dispatch.md` 38행 — 임시 폴더는 명령이 스스로 적는다. 명령이 낸 경로를 쓰고 등록할 때 `--tmp` 로 넘긴다. 보고 · 옮김 폴더는 지금처럼 `## 자원` 에 적는다
  - `conducting-step-1.md` — 차례에 「거두기」 를 넣는다. 「남김」 줄은 사용자에게 보이고 고른 것만 지운다
  - `conducting-step-3.md` — 워크트리는 늘 메인 체크아웃 쪽을 먼저 해 보고, 만들기가 거절되거나 그 자리의 git 이 막히면 자기 worktree 안쪽에 만든 뒤 알린다. 정해진 예외 둘(qg 사본은 도는 worktree 안쪽 · 스위트 대조 사본은 지휘 폴더 안)을 적는다. 등록 줄에 `--tmp` 를 더한다
  - `conducting-step-4.md` · `conducting-team.md` — 등록과 `back` 을 가리키는 자리를 새 꼴에 맞춘다
  - `conducting-step-6.md` — `cleanup --path` 가 `devbrew-keep.txt` 나 거두지 않은 qg 결과로 남기면 까닭을 보이고 묻는다
- [ ] **Step 5:** 세 테스트와 `bash shared/tests/test_conducting_lock_targets.sh` · `bash shared/tests/test_skill_reference_pointers.sh` · `bash plugins/spec-distill/tests/test_conductor_e2e.sh` 통과. `git grep -n "qg-review.md\|conducting-step" -- 'plugins/spec-distill/tests/evals'` 로 이 글을 쓰는 평가 케이스를 찾아, 있으면 PR 본문에 적는다.
- [ ] **Step 6: Commit** — `docs(spec-distill): 담당자의 끝맺음과 자리 정리를 새 명령에 맞춘다`

---

### Task 12: 안내 · 넘김 · 판 (AC13 · AC15 · AC18)

**Files:** Modify `docs/git-workflow/branch-strategy.md:68-76` · `plugins/quality-gates/README.md:364-366` · `docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E5.md` · 두 플러그인의 `.claude-plugin/plugin.json` · `CHANGELOG.md`

**Interfaces:** 없음

- [ ] **Step 1:** 브랜치 안내의 `../<폴더>` 를 `.claude/worktrees/<이름>` 으로 바꾼다(만들기 · 지우기 둘 다).
- [ ] **Step 2:** qg 설명서의 `../pr-123` 을 `.claude/worktrees/pr-123` 으로 바꾸고, 그 앞에 `.gitignore` 에 `.claude/worktrees/` 를 넣으라는 한 줄을 싣는다.
- [ ] **Step 3:** E5 묶음의 `## 5. 기각 · 위험` 앞에 `## 넘겨받은 값 — qg 비용(2026-12-23)` 절을 더한다. 출처는 `docs/superpowers/intent/2026-12-23-conductor-resource-use-brief-context.md` 이고 싣는 것은 그 문서 「qg 다시 짜기 E5 에 넘길 값」 의 항목 여섯 그대로다. 까닭 둘(쓴 양이 묶음 수와 함께 올랐다 · 큰 파일 15개 중 13개가 PR 에 함께 든 계획 · 설계 · 조사 문서였다)이 들어 있는지 본다. 청구액이 아니라 공개 단가 환산이라는 말도 남긴다.
- [ ] **Step 4:** E5 묶음을 읽는 확인을 돌린다: `git grep -ln "qg-rethink-brief" -- 'plugins/*/tests' 'shared/tests'` 가 낸 파일과 `python3 plugins/spec-distill/scripts/control_plane.py show docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md`. 넣기 전과 같은 결과여야 한다.
- [ ] **Step 5:** 합친 `main` 의 판에서 spec-distill 과 quality-gates 를 각각 minor 로 한 번 올리고 `CHANGELOG.md` 에 적는다. `bash shared/tests/test_changelog_integrity.sh` 통과.
- [ ] **Step 6: Commit** — `docs(git-workflow): 워크트리 안내를 .claude/worktrees/ 로 맞춘다` 와 `chore(release): 두 플러그인의 판을 올린다`

---

### Task 13: PR 전 확인

**Files:** 없음(보고 파일은 git 이 추적하지 않는 자리)

- [ ] **Step 1:** 이 레포에서 `python3 plugins/spec-distill/scripts/reclaim.py sweep --dry-run` 을 돌린다. 걸린 시간과 「지울 것」 · 「남김」 줄을 사용자에게 보인다. `--dry-run` 없이 돌리지 않는다. 지울 것에 뜻밖의 자리가 있으면 멈추고 고친다.
- [ ] **Step 2:** 레포의 스위트 대조를 기본 브랜치와 견줘 돌린다. 새로 깨진 것이 없다.
- [ ] **Step 3:** 전체 리뷰에 설계문서의 AC 목록을 싣고 AC 마다 `AC1: 구현됨 — 근거` 꼴로 보고 파일에 적게 한다. 「있는 것 검토」 가 고른 것(정리 함수 옮겨 쓰기 · 주인 기록 · `gc_common.py` · Claude Code 자동 정리)을 실제로 썼는지도 묻는다.
- [ ] **Step 4:** 미룸 · 빠짐을 설계문서 `## 미룸` 표에 올리고 `check_bundle_coverage.py --impl <설계문서> <보고 파일>` 의 경고를 사용자에게 보인다. PR 2 의 AC19–AC22 는 이 PR 의 빠짐이 아니다.
- [ ] **Step 5:** PR 을 만든다. 본문에 「설계에 없어 여기서 정한 것」 표, 망가뜨려 본 결과, `--dry-run` 결과를 싣는다.

---

### Task 14: 머지 뒤에 할 일 (AC16 · AC17)

**Files:** 없음 — 코드가 아닌 일이다. PR 1 이 머지된 뒤에 하고, 이것을 마쳐야 이 일이 끝난다.

- [ ] **Step 1 (AC16):** 설계 §5 의 표로 새로 쌓인 것의 지울 · 남길 목록을 크기 · 까닭과 함께 사용자에게 보인다. 대화 기록은 넣지 않는다.
- [ ] **Step 2 (AC16):** 사용자가 확인한 것만 지우고 전후 크기를 알린다.
- [ ] **Step 3 (AC16):** 다른 기계는 목록만 읽어 보인다. 닿지 못하면 확인하지 못했다고 적는다.
- [ ] **Step 4 (AC17):** 새 판으로 연 지휘 세션이 에픽 하나를 끝낸 뒤, 그 에픽에서 생긴 워크트리 · 임시 폴더의 수 · 적힌 수 · 끝났는데 남은 수와 까닭을 세어 PR 1 의 댓글에 남긴다. 까닭 없이 남은 qg 담당자의 워크트리가 0개여야 한다. 아니면 후속으로 고친다.
