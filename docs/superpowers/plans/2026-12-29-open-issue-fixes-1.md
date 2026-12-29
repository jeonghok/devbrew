# 열린 이슈 고치기 1 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 설계의 A1 – G12 항목 75개 가운데 D5 를 뺀 74개를 PR 하나로 고쳐 #519 · #555 · #578 을 닫을 수 있게 한다.

**Architecture:** 서로 기대지 않는 작은 수정 묶음이다. 파일이 겹치지 않게 과제 14개로 나누고, 과제마다 커밋한다. 새 모듈 · 새 설정 · 새 환경 변수는 만들지 않는다.

**Tech Stack:** bash 3.2, Python 3 표준 라이브러리, node 내장 테스트, `shared/tests/assert.sh`.

**Spec:** `docs/superpowers/specs/2026-12-29-open-issue-fixes-1-design.md` — 과제의 항목 번호는 이 문서의 표를 가리킨다. 함께 읽는다.

`SD` = `plugins/spec-distill`, `QG` = `plugins/quality-gates`. 줄 번호는 `origin/main` `02294756c` 의 것이다.

**D5 는 PR 3 으로 미룬다.** D5 가 고치는 `test_agent_tools_lock_differential.sh` 는 agent 의 도구 제한을 확인하는 테스트다. 다른 세션이 그 제한을 풀 예정이라 이 테스트가 지워질 수 있다. 지워지면 #594 의 그 항목은 풀리고, 남으면 PR 3 에서 고친다.

## Global Constraints

- 이 워크트리에서만 명령을 돌린다. 맨 `git stash` 를 쓰지 않는다. 임시 레포는 `mktemp -d` 로 만들고, 실제 레포에서 재현하지 않는다.
- 이슈에 없는 결함은 고치지 않는다. 찾으면 보고에 적는다.
- 판(`plugin.json`)을 고치지 않는다. `CHANGELOG.md` 는 과제 14 에서만 고친다.
- 종료 코드와 판결 낱말은 표에 적힌 것 말고는 그대로다.
- 글과 커밋 설명은 한국어, Conventional Commits, 끝줄 `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>`.
- 테스트는 `docs/testing.md` 를 따른다. 이 레포의 스크립트와 함수는 가짜로 바꾸지 않는다(가짜는 codex · gh · `hc` · git 원격 · 시간). 화면 글의 글자를 확인하지 않는다. 건너뛰면 `  SKIP: <이름> — <까닭>` 줄을 낸다. 셸 테스트의 실행 비트(100755)를 지킨다.
- 새 확인은 고치기 전에 실패하는 것을 본다. 고칠 코드가 없는 확인은 지키는 줄을 사본에서 망가뜨려 실패를 한 번 본다.
- **보안 갈래(B1 · B6 · F5 의 거절 사유 · F9 · G4)** 는 변이 넷(삭제 · 추가 · 반전 · 형태 바꾸기)이 모두 실패하고, 바꾸지 않은 사본은 통과하는 것을 본다. 결과를 보고에 적는다. 변이는 커밋한 뒤 사본에서 하고, 파이썬은 `PYTHONDONTWRITEBYTECODE=1` 로 돌린다.
- 과제 중에는 적힌 테스트만 돌린다. 전체 테스트는 과제 14 에서 한 번이다.
- 셸 코드는 bash 3.2 에서 돈다. 한글 앞의 변수는 `${v}` 로 쓴다. Bash 도구의 셸은 zsh 라 `PIPESTATUS` 가 비어 있다.

## Review Focus

1. 사용자가 `CLAUDE_CONFIG_DIR` 을 이미 정했으면 `assert.sh` 가 그 값을 바꾸지 않고, 끝날 때 그 폴더를 지우지 않는다. → 과제 7
2. 같은 폴더에서 앞 파일은 판정되고 뒤 파일이 멈추면, 앞 파일은 그대로 맡고 멈춘 파일만 시간 초과로 맡지 않는다. → 과제 8
3. 실행 폴더가 아직 없으면 `wait` 는 전처럼 `no_run` 이고 `start` 는 폴더를 만들어 띄운다. 볼 수 없는 폴더와 섞이지 않는다. → 과제 3
4. git 이 아닌 폴더에서 의도 폴더 밖의 기록을 절대경로로 주어도 `check` 와 끝맺음의 답이 같다. → 과제 10
5. 한 레포의 로드맵 둘이 같은 리더 세션을 적었으면 그 세션은 한 번만 실린다. → 과제 1

---

### Task 1: Lookout 의 틀린 표시 (A1 – A4)

**Files:**
- Modify: `SD/herdr/lookout/store.js:28-50`, `SD/scripts/lookout_collect.py:83-105,228-248`, `SD/scripts/lookout_github.py:33`
- Test: `SD/tests/lookout_store.test.mjs`, `SD/tests/test_lookout_collect.py`, `SD/tests/test_lookout_github.py`

- [ ] **Step 1: 실패하는 테스트를 쓴다**
  - store: `an epic that gained a branch since the last read is marked unread`. 앞 값은 `branches: ["feature/a"]` 이고 `prs_unread` 가 없다. 이번 값은 `prs_read` 가 참이 아니다. `["feature/b"]` 와 `["feature/a","feature/b"]` 면 `prs_unread === true`, `["feature/a"]` 와 `[]` 면 붙지 않는다. `prs_read: true` 면 새 이름이 있어도 붙지 않는다.
  - collect: `test_leader_outside_every_repo_is_attached_by_the_roadmap`. 세션의 `cwd` 는 레포 밖, 로드맵의 `conductor_session` 은 그 `session_id` → 그 레포의 `sessions` 에 한 번 실린다. 같은 레포의 로드맵 둘이 같은 id 를 적어도 한 번이다(Review Focus 5). 아무 로드맵도 적지 않은 세션은 실리지 않는다.
  - collect: `test_folder_that_cannot_be_looked_at_says_why`. 부모 폴더를 `chmod 000` 으로 두면 `problems` 에 그 폴더의 `roadmap` 까닭이 있고 건너뛴 목록에는 없다. 없는 폴더와 보통 파일은 지금처럼 건너뛴 목록이다. root 면 건너뛴다. 끝나면 권한을 되돌린다.
  - github: 질의 글에 `reviewRequests(first:100)` 이 있다.
- [ ] **Step 2: 실패를 본다** — `node --test SD/tests/lookout_store.test.mjs`, `python3 SD/tests/test_lookout_collect.py`, `python3 SD/tests/test_lookout_github.py`. 새 확인만 실패한다.
- [ ] **Step 3: 고친다**
  - `carryPrs`: 지금의 `!old || old.prs_unread === true` 에 「`list(epic.branches)` 에 `list(old.branches)` 에 없는 이름이 있다」 를 더한다. 함수 위 설명에도 적는다.
  - `attach_sessions`: `hit is None` 이면 `entries` 에서 `roadmaps[*].conductor_session == row["session_id"]` 인 첫 레포를 쓴다. 없으면 `continue`.
  - `common_dir`: `os.stat`. `FileNotFoundError` · `NotADirectoryError` · 폴더가 아님은 `(None, None)`, 다른 `OSError` 는 `(None, _why(exc))`.
- [ ] **Step 4: 통과를 본다** — Step 2 의 명령 셋이 모두 통과한다.
- [ ] **Step 5: 커밋** — `fix(spec-distill): Lookout 이 확인하지 못한 것을 없다고 하지 않는다`

### Task 2: 남은 사본 지우기와 비평 창 닫기 (B1 · B4)

**Files:**
- Modify: `shared/worktree/qg-worktree.sh:229-236`(`clear_stale_copy`), `QG/scripts/artifact_round.sh:95-110`(`open_folder`)
- Test: `QG/tests/test_qg_worktree_helper.sh`, `QG/tests/test_artifact_slots.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다**
  - helper: `create-codex` 로 사본을 만들고 그 안에 파일이 든 폴더를 `chmod 500` 으로 둔 뒤, 같은 인자로 다시 부른다. rc 0, 새 사본에 그 폴더가 없다. 사본 안의 링크가 가리키는 바깥 폴더(`chmod 500`)는 권한과 내용이 그대로다. 남의 사본은 전처럼 지우지 않고 권한도 그대로다(`foreign_copy_reason` 이 거절하는 기존 준비물을 쓴다).
  - slots: 322행의 반복에서 첫 대상이고 `artifact-critique` 를 지우지 못하는 경우, 출력에 `앞 실행의 codex 닫기 rc=` 가 있다. 뒤 대상도 열지 않는다는 기존 확인은 그대로 통과해야 한다.
- [ ] **Step 2: 실패를 본다** — `bash QG/tests/test_qg_worktree_helper.sh`, `bash QG/tests/test_artifact_slots.sh`.
- [ ] **Step 3: 고친다**
  - `clear_stale_copy`: `foreign_copy_reason` 확인 뒤, `git worktree remove` 앞에 584행과 같은 줄을 `"$wt"` 로 둔다.
  - `open_folder`: `codex_review close --now` 와 그 `echo` 만 `rm -rf -- "$AC"` 앞으로 옮긴다. codex 파일을 지우는 `find` 는 뒤에 둔다. 앞으로 옮기면 `find` 가 실패했을 때 앞 비평의 `opened` 가 남아 뒤 대상이 열린다.
- [ ] **Step 4: 통과를 본다.** B1 은 변이 넷도 본다.
- [ ] **Step 5: 커밋** — `fix(quality-gates): 남은 사본과 codex 창을 끝까지 치운다`

### Task 3: codex 리뷰 실행 (B2 · B3 · B5 · B6)

**Files:**
- Modify: `shared/codex/codex_review.py:747,862,943,1084,1352,1415,1444`
- Test: `shared/tests/test_codex_review.py`

**Interfaces:**
- Produces: `_check_run_dir(run_dir: Path) -> bool` — 있으면 True, 없으면 False, 볼 수 없으면 `Stop("run_dir_unreadable", …)`. `_close_leftovers(run_dir: Path, session: str)`, `_close_all(run_dir, now, session="", mine="")` — `mine` 은 부르는 세션이고, 비어 있으면 알리지 않는다.

- [ ] **Step 1: 실패하는 테스트를 쓴다** (가짜 `hc`, 있는 준비물)
  - `Start.test_a_warning_from_a_copy_that_was_made_is_told`: 레포의 `.git/config.lock` 을 만들어 주인 기록이 실패하게 한다. `start` 는 성공하고 표준 오류에 `주인 기록을` 이 있다.
  - `Leftovers.test_closing_another_sessions_window_is_told`: 같은 폴더에 다른 세션의 실행을 두고 `start` → 그 창 이름이 표준 오류에 있다. 같은 세션의 것이면 없다.
  - `Wait.test_a_folder_that_cannot_be_looked_into_is_not_an_empty_one`: 실행 폴더를 `chmod 000` → `wait` 와 `start` 모두 `codex-review: FAILED run_dir_unreadable`. 2300행 테스트의 준비물을 쓴다. 폴더가 없으면 `wait` 는 `no_run`, `start` 는 띄운다(Review Focus 3).
  - `Wait.test_a_pipe_in_the_place_of_a_state_file_does_not_hang`: 실행 폴더에 `os.mkfifo("run-0a1b2c3d.json")` → `wait` 가 10초 안에 `no_run` 으로 끝난다. 옆에 보통 상태 파일이 있으면 그것을 읽는다.
- [ ] **Step 2: 실패를 본다** — `python3 shared/tests/test_codex_review.py Start Leftovers Wait Close`.
- [ ] **Step 3: 고친다**
  - `_launch`: 성공했으면 `done[2]` 의 비지 않은 줄마다 `say`. 2026-12-29 에 임시 레포에서 재 보니 문제없는 실행의 표준 오류는 비어 있었다.
  - `close` 의 `listdir` 확인을 `_check_run_dir` 로 떼어 `wait` · `start` 의 들머리에서도 부른다. `start` 에서는 링크 확인 뒤, `_give_up` 앞이다. `_open_states` 안에는 넣지 않는다 — 다른 세션의 폴더를 훑는 반복이 깨진다.
  - `_open_states`: `lstat` 이 보통 파일인 것만 고른다. `lstat` 이 `FileNotFoundError` 가 아닌 오류를 내면 목록에 남겨 `_load_run` 이 멈추게 한다.
- [ ] **Step 4: 통과를 본다** — 같은 파일 전체. B6 은 변이 넷(형태 바꾸기는 `os.path.isfile`)도 본다.
- [ ] **Step 5: 커밋** — `fix(codex): 숨던 경고를 알리고 파이프에서 멈추지 않는다`

### Task 4: git 이 거부한 까닭 (C1 – C6)

**Files:**
- Modify: `SD/scripts/merged_pr_range.py:131-134`, `shared/worktree/seal-worktree.sh:22`, `shared/worktree/qg-worktree.sh:270,595`, `shared/test-selection/compute-test-scope-candidates.sh:23,29`, `QG/scripts/e2e-state.sh:237`, `QG/scripts/resolve-topic.sh:95,109,145`
- Test: `SD/tests/test_merged_pr_range.py`, `QG/tests/test_seal_no_side_effects.sh`, `QG/tests/test_qg_worktree_helper.sh`, `QG/tests/test_compute_test_scope_candidates.sh`, `QG/tests/test_e2e_state.sh`, `QG/tests/test_topic_boundary.sh`

과제 2 가 `qg-worktree.sh` 를 먼저 고친다.

- [ ] **Step 1: 실패하는 테스트를 쓴다.** 스크립트마다 두 경우다.

| 경우 | 출력에 있을 것 | 종료 코드 |
|---|---|---|
| 레포 안, `GIT_TEST_ASSUME_DIFFERENT_OWNER=1` | `dubious ownership` | 아래 표 |
| git 이 아닌 임시 폴더 | `not a git repository` | 같다 |

| 스크립트 | 종료 코드 | 자리 |
|---|---|---|
| `merged_pr_range.py --merge <40자> --head <40자>` | 3 | 표준 오류 |
| `seal-worktree.sh seal <세션>` | 2 | 표준 오류 |
| `qg-worktree.sh own-paths …` · `create-baseline …` | 2 | 표준 오류 |
| `compute-test-scope-candidates.sh …` | 1 | 표준 오류 |
| `e2e-state.sh boot …` | 4 | 표준 오류 |
| `resolve-topic.sh` | 0 | `reason:` 줄 하나. `status: base-unresolved` 그대로 |

  `resolve-topic.sh:145` 는 앞의 확인이 먼저 멈춰 따로 닿지 않는다. 같은 글로 바꾸고 테스트는 두지 않는다.
- [ ] **Step 2: 실패를 본다** — 테스트 파일 여섯.
- [ ] **Step 3: 고친다.** 글은 `git 이 이 폴더의 레포를 열지 못했다: <git 의 첫 줄>`. 셸은 `artifact_round.sh:71` 의 꼴을 쓴다: `why="$(git rev-parse … 2>&1 >/dev/null)"` 가 실패하면 `${why%%$'\n'*}`. 성공했을 때의 값은 지금처럼 따로 받는다. `merged_pr_range.py` 의 `_git` 은 표준 오류를 버리므로 이 자리만 표준 오류까지 받는 함수로 부르고, `_git` 의 돌려주는 꼴은 바꾸지 않는다. `compute-test-scope-candidates.sh` 의 머리 설명은 「1 = git 이 이 폴더의 레포를 열지 못했다」.
- [ ] **Step 4: 통과를 본다.** `bash QG/tests/test_topic_head.sh` 도 돌린다.
- [ ] **Step 5: 커밋** — `fix(git): git 이 거부한 까닭을 레포가 아니라고 바꿔 말하지 않는다`

### Task 5: 머지 명령이 읽지 못한 커밋 (C7)

**Files:**
- Modify: `tools/release/merge_pr.py:29-30,57-62,338-345`
- Test: `tools/release/test_merge_failures.py`

**Interfaces:**
- Consumes: `branch_tip.ancestor_answer(rc: int, err: str) -> Optional[bool]` (`SD/scripts/branch_tip.py:54`, `gh_repo` 와 같은 폴더)

- [ ] **Step 1: 실패하는 테스트를 쓴다** — `test_unreadable_commit_is_not_called_missing`: 가짜 git 이 `merge-base --is-ancestor` 에만 `error: Could not read <해시>` 를 내고 1 로 끝나고, 나머지는 실제 git 에 넘긴다. 머지 명령은 rc 1, 표준 오류에 `Could not read` 가 있고 `들어 있지 않다` 가 없으며, 로컬과 원격의 끝이 그대로다. 짝: 정말 들어 있지 않을 때의 기존 확인이 통과한다.
- [ ] **Step 2: 실패를 본다** — `python3 tools/release/test_merge_failures.py`.
- [ ] **Step 3: 고친다** — `_run` 에 `english=False` 를 더하고, 참이면 그 호출에만 `LC_ALL=C` 를 준다. 모든 호출에 주면 커밋과 올리기의 훅까지 로캘이 바뀐다. `check()` 는 `ancestor_answer` 가 `False` 면 지금의 `Stop`, `None` 이면 `_failed(…)` 를 올린다.
- [ ] **Step 4: 통과를 본다** — `tools/release/test_*.py` 를 파일마다 돌린다.
- [ ] **Step 5: 커밋** — `fix(release): 읽지 못한 커밋을 들어 있지 않다고 하지 않는다`

### Task 6: 전체 테스트 실행기 (D1 – D4 · D7)

**Files:**
- Modify: `tools/suite/run-all.sh:9,340`, `tools/suite/run_one.sh:87-91,101,105`
- Test: `tools/suite/test_suite_only_failed.py`, `test_suite_skipped.py`, `test_suite_parallel.py`, `test_suite_leftovers.py`

- [ ] **Step 1: 실패하는 테스트를 쓴다**
  - D1 `test_partial_run_says_so_in_the_summary`: 목록을 주면 끝 줄이 `… · 파일 1 · 일부 · 실패 0 · 건너뜀 0`, 주지 않으면 `일부` 가 없다. 목록을 버리고 전부 돈 때도 없다.
  - D2 · D7 `test_node_skips_are_listed`(`skipUnless(NODE)`): 지금 `test_every_kind_is_listed_and_counted` 의 node 부분을 옮기고 아래 둘을 더한다. node 25.8.1 에서 첫째는 `not ok 1 - n3 # SKIP why`, 둘째는 들여 쓴 `ok 1 - inner # SKIP no z` 로 나오는 것을 봤다.

    ```js
    test("n3", (t) => { t.skip("why"); throw new Error("x"); });
    describe("grp", () => { it("inner", {skip: "no z"}, () => {}); });
    ```
    `SKIPPED …: n3 — why` 와 `SKIPPED …: inner — no z` 가 있고 `FAILED` 에 `n3` 이 없다. node 가 이 파일에 실패 종료 코드를 내면 그 종료 코드 줄이 어떻게 나오는지 보고에 적는다.
  - D3 `test_skip_list_that_cannot_be_read_fails`: PATH 앞의 가짜 `awk` 가 인자에 `SKIPPED ` 가 있으면 1 로 끝나고 아니면 실제 awk 를 부른다 → 그 파일이 `FAILED`.
  - D4 `test_skip_file_that_cannot_be_written_fails`: `test_result_that_cannot_be_written_fails` 와 같은 꼴로 `0002.skip` 자리에 폴더를 둔다. `test_unreadable_folder_of_a_listed_file_fails`: 목록 줄이 `plugins/p/tests/test_u.py: x` 이고 폴더가 `chmod 000` → `FAILED plugins/p/tests: 테스트 폴더를 읽지 못했다`. 지금 코드로 통과하면 `run-all.sh` 사본의 `*) return 0 ;;` 를 `return 1` 로 바꿔 실패를 본다.
- [ ] **Step 2: 실패를 본다** — 네 파일을 `python3 tools/suite/<파일>` 로.
- [ ] **Step 3: 고친다**
  - 요약 줄: `ONLY_ON` 이면 `파일 N` 뒤에 ` · 일부`. 머리 설명 9행도 고친다.
  - `skips`: node 식의 `ok` 를 `(not )?ok` 로. 실패 식은 ` # SKIP` 뒤가 빈칸이거나 줄 끝인 줄을 뺀다.
  - `run_unit`: `( set -o pipefail; skips | cat > "$STATE/$ID.skip" ) || return 1`.
- [ ] **Step 4: 통과를 본다** — `tools/suite/test_suite_*.py` 모두.
- [ ] **Step 5: 커밋** — `fix(suite): 건너뜀과 일부 실행을 바르게 센다`

### Task 7: 셸 테스트의 건너뜀과 헬퍼 (D6 · D8 · D11)

**Files:**
- Modify: `shared/tests/assert.sh`, `SD/tests/test_dispatch_profile_inline.sh:301`
- Test: `shared/tests/test_assert_behavior.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다** (`test_assert_behavior.sh`, 하위 셸의 작은 스크립트로)
  - D11: `CLAUDE_CONFIG_DIR` 이 없거나 빈 값이면 source 뒤 그 값이 빈 폴더이고 하위 프로세스에도 보이며, `finish` 뒤 폴더가 없다. 이미 정한 값이면 그대로이고 `finish` 뒤에도 폴더와 그 안의 파일이 남는다(Review Focus 1). source 앞뒤에 둔 `trap … EXIT` 이 모두 돈다. `finish` 의 종료 코드는 실패가 있으면 1, 없으면 0 이다.
  - D8: `ps() { return 1; }` 를 두고 살아 있는 pid 면 0. `ps` 가 불릴 때 그 pid 를 끝내고 `wait` 한 뒤 1 을 돌려주면 1.
- [ ] **Step 2: 실패를 본다** — `bash shared/tests/test_assert_behavior.sh`. D8 은 지금 코드로 통과한다. `running` 의 둘째 `kill -0` 을 `return 0` 으로, 다시 `return 1` 로 바꾼 사본에서 각각 실패를 본다.
- [ ] **Step 3: 고친다**
  - `assert.sh`: `CLAUDE_CONFIG_DIR` 이 비었을 때만 `mktemp -d "${TMPDIR:-/tmp}/…"` 로 만들어 export 하고, 자기가 만든 경로를 export 하지 않는 `_ASSERT_CONFIG` 에 둔다. `trap` 을 쓰지 않고 `finish` 가 그 폴더만 지운다. 만들지 못하면 `no` 로 센다.
  - D6: zsh 가 없으면 건너뛰는 모양 11개마다 `  SKIP: W(zsh·<모양>) — zsh 가 없다`.
- [ ] **Step 4: 통과를 본다.** D6 은 zsh 가 없는 PATH 로 한 번 돌려 `SKIP` 줄이 11개인 것을 본다. `assert.sh` 를 쓰면서 `CLAUDE_CONFIG_DIR` 을 다루는 테스트(`git grep -l CLAUDE_CONFIG_DIR -- '*/tests/test_*.sh'`)를 모두 돌린다.
- [ ] **Step 5: 커밋** — `fix(tests): 하나만 돌린 셸 테스트에 사용자 설정이 섞이지 않는다`

### Task 8: 테스트 고르기의 시간 한도와 겹친 경로 (D9 · D10)

**Files:**
- Modify: `shared/test-selection/run-test-selection.sh:182-232,567-581,705`
- Test: `QG/tests/test_run_test_selection.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다**
  - `case_unittest_probe_time_limit`: 스크립트 사본에서 한도 줄만 2초로 바꾸고(바뀐 줄이 하나인지 먼저 확인) `assign`. 같은 폴더의 `test_a_ok.py` 는 보통 테스트, `test_b_hang.py` 는 불러올 때 `time.sleep(600)`. 20초 안에 끝나고, 앞은 `unittest`, 뒤는 `unittest` 가 아니며 표준 오류의 그 파일 줄에 `시간 초과` 가 있다(Review Focus 2).
  - `case_same_path_twice_is_one`: `tests/test_real.py` 를 두 번 준다 → `unittest	file` 한 줄, `rows=1`.
- [ ] **Step 2: 실패를 본다** — `bash QG/tests/test_run_test_selection.sh`. 앞 케이스는 테스트가 바깥 한도로 끊어 실패로 센다.
- [ ] **Step 3: 고친다**
  - 스크립트 위쪽에 `UT_PROBE_LIMIT=120`. 환경 변수로 받지 않는다. `UT_PROBE` 가 인자로 받아 파일을 불러오기 전에 `signal.signal(SIGALRM, SIG_DFL)` 과 `signal.alarm(한도)` 를 둔다. 폴더마다 한 번이다.
  - 확인 프로세스가 142 로 끝났고 그 파일의 판정 줄이 없으면 까닭을 `시간 초과(${UT_PROBE_LIMIT}초)` 로 한다.
  - 받은 경로는 `LC_ALL=C awk '!seen[$0]++'` 를 거쳐 읽는다.
- [ ] **Step 4: 통과를 본다.**
- [ ] **Step 5: 커밋** — `fix(test-selection): 멈춘 테스트 파일이 고르기를 붙잡지 않는다`

### Task 9: 클라우드 결과 확인 (E1 – E5)

**Files:**
- Modify: `SD/references/merge-cloud.md`(걸음 4 의 글과 첫 블록, 걸음 5)
- Test: `SD/tests/test_merge_prep.py:2181-2230`

- [ ] **Step 1: 실패하는 테스트를 쓴다** (`test_cloud_file_commands` 를 고치고 하나를 더한다)
  - 모든 준비물에 수가 맞는 `SUITE` 줄을 넣는다. 아래는 저마다 거절된다.

| 결과 줄 파일 | 나올 글 |
|---|---|
| `SUITE` 줄의 실패 수가 `FAILED` 줄 수와 다르다 | `수가 다르다` |
| 건너뜀 수가 다르다 | `수가 다르다` |
| `SUITE` 줄이 없다 · 둘이다 | `수가 다르다` |
| 맞는 `LIST` 줄에 다른 `LIST` 줄이 하나 더 있다 | `목록이 다르다` |

  - 자료에 `FAILED B.sh: …` 와 `FAILED a.sh: …` 를 넣고, 있는 UTF-8 로캘(`locale -a` 에서 `en_US.UTF-8` 이나 `C.UTF-8`)로 돌린다. 표준 오류 파일에도 `SKIPPED` 줄 하나를 둔다.
  - 쓰기 실패는 `chmod` 대신 `<목록>` 자리에 폴더를 둬서 만든다.
  - `cloud-build` `SKILL.md` 의 `grep -Fx "LIST …` 명령도 뽑아 돌린다. 맞는 파일이면 그 줄을 내고, `FAILED` 줄 하나를 빼면 rc 1 이다.
  - `test_merge_order_points_at_the_cloud_file`: `doc("references/merge-order.md")` 에 `merge-cloud.md` 가 있다.
- [ ] **Step 2: 실패를 본다** — `python3 SD/tests/test_merge_prep.py`. 정렬 확인은 블록의 `LC_ALL=C sort` 에서 `LC_ALL=C` 를 뺀 사본으로도 실패를 본다.
- [ ] **Step 3: 고친다.** 첫 블록의 둘째 줄을 아래 둘로 바꾼다.

```bash
[ "$(grep -c '^SUITE ' "<결과 줄 파일>")" = 1 ] && grep -qx "SUITE .* · 실패 $(grep -c '^FAILED ' "<결과 줄 파일>") · 건너뜀 $(grep -c '^SKIPPED ' "<결과 줄 파일>")" "<결과 줄 파일>" || echo "수가 다르다"
{ [ "$(grep -c '^LIST ' "<결과 줄 파일>")" = 1 ] && grep -Fx "LIST $(LC_ALL=C sort "<목록>" | cksum)" "<결과 줄 파일>"; } || echo "목록이 다르다"
```

  걸음 4 의 목록에 「수가 다르다」 가 뜻하는 것(줄이 빠졌거나 두 결과가 섞였다)을 한 항목으로 더한다. 걸음 5 에는 이 길에서는 대조가 전부 돌렸다고 해도 두 사본 모두 목록에 든 파일만 돌았다는 문장을 더한다.
- [ ] **Step 4: 통과를 본다.**
- [ ] **Step 5: 커밋** — `fix(spec-distill): 잘리거나 섞인 클라우드 결과를 받아들이지 않는다`

### Task 10: 의도 기록 싣기 (F1 – F5)

**Files:**
- Modify: `SD/scripts/record_source.py:137-155,232-247,308-340,356-365`
- Test: `SD/tests/test_record_source.py`

- [ ] **Step 1: F4 를 재현한다.** git 이 아닌 임시 폴더 셋을 만든다. 기록은 저마다 ⓐ `x-intent.md` ⓑ `notes/n-intent.md` ⓒ ⓐ 의 절대경로로 가리킨다. 진입(`interview_state.py entry`)이 낸 `record=` 값을 `docs/superpowers/intent/` 의 상태 파일에 적고, `check` 와 `place` 의 종료 코드를 표로 만든다. 진입이 받지 않는 값은 그렇게 적는다.
- [ ] **Step 2: 실패하는 테스트를 쓴다**
  - F1: 싣고 나서 읽는 법 줄과 `S1` 사이에 빈 줄을 넣고 다시 `place` → `READ_NOTE` 가 1개다. `S1` 이 없으면 전처럼 rc 2 이고 `rs.E_NO_S1` 이 나온다.
  - F2: 인자 없음 · 모르는 하위 명령 → rc 2, 표준 출력은 비었고 표준 오류는 `[record_source] ` 로 시작하는 한 줄이다. `--help` 는 rc 0 이다.
  - F3: 의도 폴더의 기록이 링크이거나 `type` 이 다르면 거절 사유에 `docs/superpowers/intent/<이름>` 이 있다.
  - F4: Step 1 에서 `check` 는 0 인데 `place` 는 2 인 꼴마다 `check` 도 rc 2 이고 사유에 의도 폴더의 경로가 있다(절대경로 포함, Review Focus 4). `test_no_intent_dir_cwd_values_stay_loadable` 의 기대를 재현된 대로 바꾼다. 기록을 의도 폴더로 옮기면 0 이다. 재현되지 않은 꼴은 고치지 않고 표를 보고에 싣는다.
  - F5: `test_refuses_link_outside_missing_wrong_type` 의 여섯 값마다 기대하는 사유를 짝지어 확인한다. `test_places_and_is_idempotent` 는 둘째 호출 앞뒤의 inode 와 `st_mtime_ns` 도 견준다. 기록 A 를 싣고 B 로 고쳐 다시 실으면 첫 칸이 B 이고 A 의 글이 없다. 링크 거절 넷(624행의 링크 값과 769 – 795행의 셋)은 첫머리 글이 아니라 `inside_root` 가 낸 끝 사유(`링크를 거친다 (docs)` 처럼 걸린 자리가 든 글)로 확인한다.
- [ ] **Step 3: 실패를 본다** — `python3 SD/tests/test_record_source.py`.
- [ ] **Step 4: 고친다**
  - `with_note`: 절이 없으면 맨 앞에서 거절한다. `S1` 바로 위의 빈 줄들을 건너뛴 줄이 `READ_NOTE` 면 글을 그대로 돌려준다.
  - `main`: `argparse.ArgumentParser` 의 `error` 를 `_err` 로 내고 2 로 끝나게 한다. 하위 명령의 파서도 같은 클래스다.
  - `record_at`: `path` 를 받았으면 사유에 `value` 대신 `root` 기준의 그 경로를 싣고 설명도 고친다.
  - `_check_target` 의 ②: 재현된 꼴만 거절하고, 의도 폴더로 옮기라고 알린다. 함수 설명의 「옛 동작 그대로」 도 고친다.
- [ ] **Step 5: 통과를 본다.** F5 의 거절 사유는 변이 넷도 본다.
- [ ] **Step 6: 커밋** — `fix(spec-distill): 끝에서 멈출 기록을 처음에 알린다`

### Task 11: 의도 맞추기 테스트 (F6 – F9)

**Files:**
- Test: `SD/tests/test_intent_sync_wrap.sh:21,31-46`, `SD/tests/test_intent_sync_blocks.sh:54-63`, `SD/tests/test_request_framing_entry.sh:158-222`, `SD/tests/test_framing_raw_source.sh:140-147`
- Modify: `docs/removed-tests.md`(끝에 한 줄)

- [ ] **Step 1: 고친다**
  - F6: `has` 로 파일 전체를 보던 확인을 있는 `in_sec` 으로 그 절만 보게 한다. 설치 명령은 걸음 1, grilling 이름은 걸음 1 과 걸음 4, 「기록」 확인은 걸음 2 다. 표지 앞을 보는 확인은 그대로다.
  - F7: 의도 폴더의 그 이름에 끊긴 링크를 두면 `record-path: EXISTS` · rc 3 이다. `-2` 를 붙인 둘째 이름의 확인은 첫 호출의 `today` 대신 둘째 호출이 낸 줄에서 날짜를 읽는다. 지금은 두 호출 사이에 자정을 넘기면 실패한다.
  - F8: B6 에 `assert_not_contains "$(cat "$cmr/b6.out")" "record-commit: COMMITTED"` 를 더한다. B8 묶음을 지운다. B4 와 B6 은 레포 하나를 나눠 쓴다. B7 은 기본 브랜치가 달라 따로 둔다.
  - F9: `SKILL.md` 사본 둘에서 확인이 실패한다. 하나는 `### 비밀값 가리기` 절을 통째로 지운 것(`secret_tokens` · `secret_before_write`), 하나는 그 절의 문장에서 「`## 원문` 절과」 만 지운 것(`secret_path` 의 원문 항목. 그 항목이 없으면 더한다)이다.
  - `docs/removed-tests.md`: B8 한 줄. 판정은 설계의 「지우는 테스트」 표 그대로, 지금 지키는 것은 `test_intent_sync_blocks.sh` 의 「기준: git add 실패」. `PR #<번호>` 는 과제 14 에서 채운다.
- [ ] **Step 2: 통과와 실패를 본다** — 네 파일을 돌린다. 그 뒤 `SKILL.md` 사본에서 grilling 이름을 다른 절로 옮기면 F6 이, 경로 블록의 `|| [ -L "$RECORD" ]` 를 빼면 F7 이 실패하는 것을 본다. F9 는 변이 넷이다.
- [ ] **Step 3: 커밋** — `test(spec-distill): 의도 맞추기 테스트가 맞는 자리를 본다`

### Task 12: 읽는 글과 설계 기록 (F10 · G6 · G7 · G10 · G11)

**Files:**
- Modify: `SD/references/docreview-profiles/brief.md:3,101`, `SD/references/docreview-profiles/design-doc.md:42`, `shared/workspace/workspace-convention.md:36-39` 과 「### 레포」 표, `shared/workspace/workspace.py:533-549`(docstring 만), `docs/superpowers/specs/2026-11-24-conductor-qg-review-edges-design.md`(§3 까닭 7 = 235행, §4 의 R7c 칸), `docs/superpowers/specs/2026-12-15-branch-safe-handoff-design.md:237`, `docs/superpowers/plans/2026-12-15-branch-safe-handoff.md`(머리 · 79행 · 219행)

- [ ] **Step 1: 고친다**
  - F10: `brief.md` 의 `ground_truth` 에 첫 칸 바로 위에 「첫 칸 읽는 법」 줄이 있으면 본문의 읽는 법을 따른다는 말을 더한다. 두 프로필의 읽는 법 문단에 `[답 없음]` 은 답하지 않은 질문이라 정해지지 않은 것이고 추천을 고른 것이 아니라는 문장을 더한다.
  - G6: 까닭 7 에 「마지막 리뷰가 재리뷰로 이어짐으로 닫혔고 그 뒤 새 리뷰가 없다」 를, R7c 칸의 뒤 상태에 R7b 의 뒤 상태를 더한다. 앞서 적힌 미룸 표(608 · 609행)는 기록이라 그대로 둔다. 쓰기 전에 `qg_review_state.py` 의 `Row("R7c", …)` 와 `reasons()` 가 지금 그렇게 하는지 확인한다.
  - G7: 설계 E 의 첫 문장을 지금 동작(늘 복사한다 · 다른 파일이 있으면 덮지 않고 보인다 · 붙여 넣은 seed 면 가져올 것이 없다 · 링크 검사를 하지 않는다)으로 바꾸고 경위는 하위 항목으로 내린다. 계획의 머리에 구현 뒤 바뀐 자리는 설계가 정본이라는 한 줄, 두 펜스 아래에 실제 펜스가 있는 파일(`worktree-entry.md` · `intent-sync/SKILL.md`)을 적는다. 뒤에 seed 가 걷혀 두 문서와 코드가 또 달라졌으면 그 사실만 적는다.
  - G10: 지워진 worktree 를 `--repo` 없이 주면 경로의 조상에서 레포를 찾는데, worktree 가 레포 밖에 있었으면 조상에 레포가 없어 rc 4 라는 까닭. 「### 레포」 표의 `path` 에, 오류 난 레포는 받은 경로 그대로라는 것.
  - G11: `disown` 설명을 돌려주는 값 / 경로가 있을 때 / 이미 지워졌을 때 / 스스로 지우는 쪽 네 문단으로 나눈다. 내용은 바꾸지 않는다.
- [ ] **Step 2: 이 글을 읽는 테스트를 돌린다** — `git grep -l -e docreview-profiles -e workspace-convention -- '*/tests/*'` 의 테스트 파일들과 `QG/tests` · `SD/tests` · `shared/tests` 에서 이름에 `workspace` 가 든 테스트. 모두 통과한다. F10 은 리뷰어가 읽는 글이라 글자를 확인하는 테스트를 더하지 않는다.
- [ ] **Step 3: 커밋** — `docs: 지금 동작과 다른 글을 바로잡는다`

### Task 13: 나머지 테스트와 댓글 읽기 (G1 – G5 · G8 · G9 · G12)

**Files:**
- Modify: `QG/scripts/publish-comment.sh:180`, `docs/removed-tests.md`(끝에 셋)
- Test: `SD/tests/test_epic_briefing_wiring.sh`, `test_walk_table.py`, `test_control_plane.sh:657-673`, `test_spec_review_commit_fence.sh`, `fixtures/brief-closing-irrelevant.state.md:2`, `fixtures/brief-closing-saturation.state.md:2`, `test_repo_defaults.py:911`, `test_model_routing_docs.py:103-133`(모두 `SD/tests`), `QG/tests/test_publish_comment_sink.sh:57,92,690,761`

- [ ] **Step 1: G5 의 실패하는 테스트를 쓴다.** 가짜 gh 가 주소의 `per_page`(없으면 30)로 쪽을 나눈다. `--paginate` 가 없으면 첫 쪽만 내고, 낸 쪽 수를 `$T/pages` 에 적는다. 주소의 `?` 는 `case` 에서 아무 글자에나 맞으므로 따옴표로 묶는다. 기존 `case_check_multiple_pages`(댓글 151개)에서 `skipped: already-posted` 이고 쪽 수가 2 다. `API_LIST` 상수도 새 주소로 바꾼다.
- [ ] **Step 2: 실패를 보고 고친다** — `bash QG/tests/test_publish_comment_sink.sh`. 지금은 30개씩이라 쪽 수가 6 이다. 주소를 `…/comments?per_page=100` 으로 바꾸면 통과한다.
- [ ] **Step 3: 테스트만 고치는 항목**
  - G1: `## 에픽 설계를 시작할 때` 도 정확히 하나인지 본다. `skills/` 로 시작하는 파일은 `${CLAUDE_PLUGIN_ROOT}/references/epic-briefing.md` 꼴만 받는다. 반복 끝은 `done <<<"$SITES" || no "검사 목록을 읽지 못했다"`.
  - G2: `self.assertEqual(rows["방향 확인"].method, "—")`.
  - G3: `show` 셋의 `timed 10` 을 `timed 60` 으로. `within "$out" 8` 과 `statusline` 의 한도는 그대로다.
  - G4: 작업 저장소로 가는 링크를 만들고, 고친 설계문서를 그 링크를 거친 경로와 cwd 로 넘긴다 → `spec-commit: COMMITTED <해시>` 이고 그 커밋에 설계문서 하나만 있다. 거절하는 짝은 이미 있는 `test_approval_symlink` · `test_approval_symlink_dir` 이다.
  - G8: 두 파일의 2행을 `context-state` 로.
  - G9: 사용자 설정 파일 자리에 폴더를 둔다 → `rd.resolve(work)["user_errors"]` 가 하나이고 `읽지 못했다` 가 있으며, 값은 기본값이다.
  - G12: 세 테스트를 지우고 `docs/removed-tests.md` 에 한 줄씩 적는다. 지금 지키는 것은 `test_present_once_in_block`(앞의 둘)과 `test_spawn_line` 이다. 혼자 쓰이던 도우미와 import 가 남으면 함께 지운다.
- [ ] **Step 4: 통과와 실패를 본다** — 고친 테스트 파일과 `git grep -l brief-closing- -- SD/tests` 가 가리키는 준비물을 쓰는 테스트를 돌린다. G1 은 제목 · 경로 꼴을 바꾼 사본에서, G2 는 표의 칸을 바꾼 사본에서, G9 는 `except OSError` 를 뺀 사본에서 실패를 본다. G4 는 변이 넷이다.
- [ ] **Step 5: 커밋** — 둘로 나눈다. `fix(quality-gates): 댓글을 한 번에 100개씩 읽는다`, `test(spec-distill): 이슈에 남은 테스트 빈틈을 메운다`

### Task 14: 마무리와 PR

**Files:**
- Modify: `SD/CHANGELOG.md`, `QG/CHANGELOG.md`(`## [Unreleased]` 만), `docs/removed-tests.md`(PR 번호)

- [ ] **Step 1: 항목을 대조한다** — 설계의 A1 – G12 마다 고친 커밋이나 재현되지 않은 결과(D5 는 미룬 까닭)를 표로 적는다. 빠진 것이 있으면 그 과제로 돌아간다.
- [ ] **Step 2: CHANGELOG** — 쓰는 사람에게 달라지는 것만 적는다. `shared/` 의 변경은 그 파일을 링크로 싣는 두 플러그인에 모두 적는다.
- [ ] **Step 3: 겹침을 다시 본다** — `git fetch origin` 뒤 열린 PR 과 원격 브랜치가 바꾼 파일을 이 브랜치의 것과 견준다. `CHANGELOG.md` 와 `docs/removed-tests.md` 말고 겹치면 그 항목만 되돌려 뒤 PR 로 옮긴다.
- [ ] **Step 4: 올리기 전 확인** — `merge-order` 브랜치의 목록을 읽고 `python3 tools/release/merge_pr.py --sync`. 테스트에 붙은 `# guards:` 와 스크립트 공통 규칙을 보는 테스트(`QG/tests/test_guards_coverage_bidirectional.sh` 등)를 먼저 돌린다.
- [ ] **Step 5: 전체 테스트와 리뷰** — `bash tools/suite/run-all.sh` 의 새 실패가 0 이다. `quality-gates:quality-pipeline` 을 한 번 돌린다. 막는 지적을 고치면 고친 파일의 테스트를 다시 돌린다.
- [ ] **Step 6: PR 을 연다** — 본문에 항목 표, 승인받은 「지우는 테스트」 표, F4 의 재현 결과, 설계의 표에 없던 자리에 더한 테스트와 까닭, 보안 갈래의 변이 결과를 싣는다. 번호가 나오면 `docs/removed-tests.md` 의 네 줄에 채워 커밋한다.
- [ ] **Step 7: 머지** — 사용자의 승인을 받는다. #601 이 아직 열려 있으면 정비 로드맵 리더에게 먼저 알린다. `python3 tools/release/merge_pr.py <PR> --bump spec-distill=patch --bump quality-gates=patch`.
- [ ] **Step 8: 이슈** — #519 · #555 · #578 을 닫고, #267 을 뺀 나머지(#377 · #480 · #487 · #488 · #513 · #541 · #559 · #590 · #594)에는 고친 항목 번호와 PR 을 댓글로 남긴다.
