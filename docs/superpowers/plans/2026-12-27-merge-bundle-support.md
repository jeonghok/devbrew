# 묶음 시험 결과를 머지 준비에서 쓰기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 여러 PR 을 합쳐 한 번 돌린 전체 테스트를, 머지 준비 담당자를 보내는 PR 도 자기 결과로 쓴다.

**Architecture:** `merge_check.py run` 이 이미 쌓아 둔 커밋을 받아 시험하고, `merge_prep.py` 의 `check` 와 `fill` 이 그 커밋을 받는다. 스크립트는 커밋의 포함 관계만 막고 다른 파일은 사실로 보인다. 판단과 절차는 `references/merge-order.md` 한 곳에 둔다.

**Tech Stack:** Python 3 표준 라이브러리 · bash 3.2 · git

**Spec:** `docs/superpowers/specs/2026-12-27-merge-bundle-support-design.md`

## Global Constraints

- 새 인자를 주지 않으면 세 명령의 출력과 종료 코드가 지금과 같다(보내는 글의 글자까지).
- 순서 · 묶을 PR · 건너뛰기를 정하는 코드, 판 번호 파일 이름의 목록을 스크립트에 넣지 않는다.
- `merge-order.md` 는 11,654자를 넘지 않는다(`wc -m`).
- 절차는 `merge-order.md` 에만 적고 다른 문서는 그 절을 가리킨다.
- 화면 글의 글자를 확인하는 테스트를 새로 더하지 않는다. 테스트는 종료 코드와, 사유가 가리키는 커밋 · 파일로 확인한다.
- `plugin.json` 의 판은 고치지 않고 `CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
- 레포 문서는 한국어, 커밋은 한국어 Conventional Commits.
- Task 마다 그 Task 의 테스트만 돌린다. 전체 테스트는 머지 전에 한 번이다.

## Review Focus

- 시험한 뒤 PR 브랜치에 커밋이 더해졌다 — 시험한 브랜치 끝이 결과 파일에 남아 있어야 받고, 더해진 파일이 보인다. Task 2 `test_a_commit_added_after_the_test_is_shown`
- 다른 묶음의 출력을 잘못 옮겼다 — 받지 않는다. Task 2 `test_output_of_another_stack_is_refused`
- 쌓은 커밋이 지워져 git 이 읽지 못한다 — 「들어 있지 않다」 가 아니라 확인하지 못했다고 하며 받지 않는다. Task 2 `test_missing_stack_commit_is_not_called_absent`
- 시험하는 사이에 기본 브랜치가 움직였다 — `run --tested` 가 시험을 시작하기 전에 3 으로 멈춘다. Task 1
- 옮길 출력 파일이 없거나 비었다 — 보내는 글을 쓰지 않는다. Task 3 `test_unreadable_output_writes_nothing`

---

### Task 1: `merge_check.py run --tested`

AC1 · AC5

**Files:**
- Modify: `plugins/spec-distill/scripts/merge_check.py`(머리 설명의 명령줄 · `make_copies` · `run` · `main`)
- Test: `plugins/spec-distill/tests/test_merge_check.sh`(장면 9 뒤에 새 장면)

**Interfaces:**
- Produces: `run … --tested <커밋 40자>`. 머리 줄의 꼴은 그대로이고 합친 사본 칸이 준 커밋의 앞 8자다. `make_copies(root, work, branch, tested=None)` 의 반환은 지금과 같은 다섯 값이다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

장면은 `mkrepo` 로 trunk · `feature/s1` · `feature/s2` 를 만들고, trunk 위에 둘을 차례로 `merge --no-ff` 한 커밋을 `refs/sim/top` 에 둔다. `test_command` 는 `s1.txt` 와 `s2.txt` 가 모두 있어야 통과하는 명령이다.

```bash
out="$(mc --branch feature/s2)"; assert_eq "$?" "1" "쌓은 커밋: 바탕 — s2 만 합치면 실패한다"
out="$(mc --branch feature/s2 --tested "$TOP")"; assert_eq "$?" "0" "쌓은 커밋: 그 커밋을 그대로 시험한다"
assert_eq "$(headline "$out" feature/s2 '.*')" "1" "쌓은 커밋: 머리 줄의 꼴이 그대로다"
assert_contains "$out" "합친 사본(${TOP%"${TOP#????????}"})" "쌓은 커밋: 머리 줄이 그 커밋을 가리킨다"
out="$(mc --branch feature/s3 --tested "$TOP")"; assert_eq "$?" "3" "쌓은 커밋: 브랜치 끝이 들어 있지 않으면 멈춘다"
# trunk 를 한 커밋 옮겨 올린 뒤
out="$(mc --branch feature/s2 --tested "$TOP")"; assert_eq "$?" "3" "쌓은 커밋: 지금 기본 브랜치 끝이 들어 있지 않으면 멈춘다"
for v in "" abc feature/s2 "$(printf '%040d' 0)"; do mc --branch feature/s2 --tested "$v" >/dev/null; assert_eq "$?" "3" "쌓은 커밋: 쓸 수 없는 값 「${v}」"; done
assert_eq "$(git -C "$W" worktree list | wc -l | tr -d ' ')" "1" "쌓은 커밋: 멈춘 뒤에도 사본이 남지 않는다"
```

- [ ] **Step 2: 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_merge_check.sh 2>&1 | grep '쌓은 커밋'`
Expected: 바탕 줄은 통과, `--tested` 줄은 모르는 인자(2)라 실패

- [ ] **Step 3: 구현한다**

`make_copies` 는 `tested` 가 있으면 합치지 않고 `merged` 사본을 그 커밋으로 만든다. 사본을 만들기 전에 40자 꼴, 커밋이 있는지, `git merge-base --is-ancestor` 로 `base_sha` 와 `tip` 이 들어 있는지 본다. rc 1 은 들어 있지 않다, 그 밖의 rc 는 확인하지 못했다로 갈라 `Stop(3, …)`. 공간 점검은 `tested` 커밋의 크기로 한다.

- [ ] **Step 4: 통과를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_merge_check.sh`
Expected: 실패 0

- [ ] **Step 5: 커밋** — `feat(spec-distill): 이미 합쳐 둔 커밋을 그대로 시험한다`

### Task 2: `merge_prep.py check --tested`

AC2 · AC3 · AC5

**Files:**
- Modify: `plugins/spec-distill/scripts/merge_prep.py`(머리 설명 · `check_suite` · `check` · `main`)
- Test: `plugins/spec-distill/tests/test_merge_prep.py`(새 클래스 `CheckTestedTests(CheckRepo)`)

**Interfaces:**
- Consumes: Task 1 의 머리 줄(합친 사본 칸 = 쌓은 맨 위 커밋의 앞 8자).
- Produces: `tested_problems(git, tested, top8, tip, base) -> List[str]` — 어긋남 줄 목록. 비면 문제 없음. `check(…, tested: Optional[str] = None)`. Task 3 이 `tested_problems` 를 쓴다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`setUp` 은 `go_team()` 뒤에 `feature/b1` 을 하나 더 만들고, `origin/main` 에 a1 을 합친 커밋을 `self.mid`, 거기에 b1 을 합친 커밋을 `self.top` 으로 둔다. 출력 파일의 머리 줄은 `feature/b1(<b1 끝>) … 합친 사본(<top 8자>)`, 결과 파일의 머리는 a1 의 끝과 `origin/main` 이다.

| 테스트 | 부르는 것 | 확인 |
|---|---|---|
| `test_one_output_is_accepted_for_a_lower_pr` | `--tested mid` | rc 0 |
| `test_without_tested_it_is_still_refused` | 인자 없음 | rc 1 |
| `test_top_commit_itself_is_accepted_for_the_last_pr` | b1 의 결과 파일로 `--tested top` | rc 0 |
| `test_output_of_another_stack_is_refused` | top 이 mid 를 담지 않는 다른 묶음 | rc 1 |
| `test_tip_or_base_outside_the_tested_commit_is_refused` | mid 에 없는 끝 · 기본 브랜치 | rc 1 씩 |
| `test_missing_stack_commit_is_not_called_absent` | 머리 줄의 합친 사본이 없는 커밋 | rc 1, 줄에 「확인하지 못했다」 |
| `test_new_failure_is_still_refused` | 판정이 새 실패 | rc 1 |
| `test_a_commit_added_after_the_test_is_shown` | a1 에 `late.txt` 를 더해 올리고 `--judged-base` 와 함께 | rc 0, 다른 파일 줄에 `late.txt` |
| `test_after_the_front_pr_is_merged` | main 에 a1 을 머지하고 b1 에 main 을 합친 뒤 b1 을 `--tested top --judged-base <main>` | rc 0, 다른 파일 「없음」 |
| `test_tested_must_be_a_full_commit` | 빈 값 · 8자 · 브랜치 이름 | rc 2, 표준 출력 비어 있음 |

- [ ] **Step 2: 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py -k CheckTested`
Expected: `test_without_tested_it_is_still_refused` 말고 실패

- [ ] **Step 3: 구현한다**

`tested_problems` 는 `top8` 을 `rev-parse --verify <top8>^{commit}` 로 풀고, 있는 `_ancestor` 로 `tested` 가 top 에, `tip` 과 `base` 가 `tested` 에 들어 있는지 본다. `False` 는 들어 있지 않다, `None` 은 확인하지 못했다. `check_suite` 는 `tested` 가 있으면 머리 줄의 브랜치 끝 대조만 `tested_problems` 로 바꾸고 기본 브랜치 대조는 그대로 한다. 사실 줄은 `_fact("시험한 커밋과 지금 브랜치 끝에서 다른 파일", …)` 이고 `git.diff_names(tested, tip_now, [""])` 에서 온다.

- [ ] **Step 4: 통과를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py`
Expected: OK

- [ ] **Step 5: 커밋** — `feat(spec-distill): 묶음 시험의 출력 하나를 묶음 속 PR 의 결과로 받는다`

### Task 3: `merge_prep.py fill --tested` · `--tested-output`

AC4 · AC5 · AC7

**Files:**
- Modify: `plugins/spec-distill/scripts/merge_prep.py`(`fill` · `main` · 상수 `BUNDLE_NOTE`)
- Modify: `plugins/spec-distill/skills/epic-conductor/references/merge-prep.md`(「맡는 일 — 처음」 1 의 명령 끝에 `{{시험한 커밋 인자}}`, 「보내는 글」 의 `{{맡는 일}}` 바로 뒤에 `{{묶음 시험 안내}}`)
- Modify: `plugins/spec-distill/tests/test_conducting_loop.sh:64`(명령 글자)
- Test: `plugins/spec-distill/tests/test_merge_prep.py`(새 클래스 `FillTestedTests(CheckRepo)`)

**Interfaces:**
- Consumes: Task 2 의 `tested_problems`.
- Produces: `fill(…, tested: Optional[str] = None, tested_output: Optional[str] = None)`. 두 자리의 값은 인자가 없으면 빈 글이다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

먼저 고치기 전 코드로 `--mode first` · `recheck` 의 보내는 글을 하나씩 만들어 스크래치에 둔다(Step 4 에서 견준다).

| 테스트 | 확인 |
|---|---|
| `test_tested_goes_into_the_suite_command` | 명령에 ` --tested <mid>` 가 한 번 있다. 안내 글은 없다 |
| `test_output_is_copied_and_the_run_is_replaced` | 출력 파일이 `suite_path` 에 같은 바이트로 있다. 안내 글에 a1 의 끝과 기본 브랜치의 40자, mid 가 있다 |
| `test_unreadable_output_writes_nothing` | 없는 파일 · 빈 파일 · 머리 줄 없는 파일: rc 3, 옮김 폴더에 보내는 글이 없다 |
| `test_output_that_does_not_cover_the_pr_writes_nothing` | 다른 묶음의 출력: rc 1, 보내는 글이 없다 |
| `test_wrong_combinations_are_usage_errors` | `--tested-output` 만 · `--tested` 와 `--mode recheck` · 40자 아님: rc 2 |
| `test_two_prs_share_one_run` | 임시 레포에서 PR 둘을 쌓아 진짜 `merge_check.py run --tested top` 을 한 번 돌리고, 두 PR 에 `fill --tested-output` 과 `check --tested` 를 차례로 부른다. 둘 다 0 |

- [ ] **Step 2: 실패를 본다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py -k FillTested`
Expected: 모두 실패

- [ ] **Step 3: 구현한다**

`--tested-output` 이 있으면 폴더와 파일을 만들기 전에 출력을 읽어 머리 줄을 풀고 `tested_problems` 를 본다. 문제가 있으면 `Fail(1, 첫 줄)`. 출력은 `nofollow_write.replace_bytes` 로 옮긴다. `BUNDLE_NOTE` 가 담당자에게 말할 것:

- 전체 테스트는 끝났으니 `merge_check.py` 를 돌리지 않고, 1 은 스위트 출력 파일에서 옮겨 적는 것으로 대신한다.
- `- 종료 코드:` 는 판정이 뜻하는 값이다(새 실패 없음 0 · 새 실패 1 · 이름으로 가르지 못함 4 · 스위트 대조 없음 7).
- `## 머리` 의 브랜치 끝과 기본 브랜치(40자 값을 싣는다).
- 2 의 합친 사본은 `git worktree add --detach <새 폴더> <커밋>` 으로 만들고 경로를 `## 리더가 할 것` 에 적는다.
- 3 에서 고친 것이 있으면 대조를 다시 돌리지 않는다. 고친 커밋과 돌린 관련 테스트를 `## 리더가 할 것` 에 적는다. 다시 돌릴지는 리더가 정한다.

- [ ] **Step 4: 통과를 보고, 인자가 없을 때의 글이 그대로인지 견준다**

Run: `PYTHONDONTWRITEBYTECODE=1 python3 -m unittest plugins/spec-distill/tests/test_merge_prep.py && PYTHONDONTWRITEBYTECODE=1 bash plugins/spec-distill/tests/test_conducting_loop.sh`
Expected: OK · 실패 0. Step 1 에서 남긴 글과 `cmp` 가 같다(임시 경로는 같은 값으로 맞춘다).

- [ ] **Step 5: 커밋** — `feat(spec-distill): 끝난 묶음 시험의 결과를 머지 준비 담당자에게 넘긴다`

### Task 4: 지시서와 가리키는 문서

AC6

**Files:**
- Modify: `plugins/spec-distill/references/merge-order.md`
- Modify: `plugins/spec-distill/references/conducting-step-5.md`(「머지 준비 담당자 보내기」 · 「결과 대조」)
- Modify: `plugins/spec-distill/README.md`(`merge_check.py` · `merge_prep.py` 줄) · `plugins/spec-distill/CHANGELOG.md`
- Test: `plugins/spec-distill/tests/test_parallel_recommend_docs.sh`

- [ ] **Step 1: 실패하는 테스트를 쓴다**

`merge-order` 절의 절 목록 뒤에 더한다: `### 줄지 않는 PR` 이 없다. `### 묶음 시험` 절 안에 `--tested` 와 `--tested-output` 이 있다. 행동을 정하는 조건 문장 셋은 절 안에서 센다. 20,000자 상한 줄은 그대로 둔다.

- [ ] **Step 2: 실패를 본다**

Run: `bash plugins/spec-distill/tests/test_parallel_recommend_docs.sh | grep merge-order`
Expected: 새로 더한 줄만 실패

- [ ] **Step 3: 지시서를 고친다**

- 설계 §4 의 세 조건과 새 실패만 남은 `check` 를 다루는 법을 「묶음 시험」 에, §5 의 항목을 해당 절에 넣는다.
- 판 번호 예외를 앞쪽 한 곳에서 「판 맞춤」 으로 정의하고, 나머지 자리는 그 말을 쓴다.
- 명령 셋을 한 번씩 적는다: `run --tested`, `fill --tested [--tested-output]`, `check --tested [--judged-base]`.
- 「줄지 않는 PR」 절을 지운다. 이 절을 가리키던 글이 없는지 `git grep '줄지 않는 PR'` 로 본다.
- 걸음 5 에는 묶음에 든 PR 이면 「묶음 시험」 절의 인자를 붙인다는 한 문장씩만 더한다. 「새 실패가 남았다」 를 반려로 다루는 문장에는 그 절의 조건을 만족할 때는 아니라고 적는다.

- [ ] **Step 4: 통과와 길이를 본다**

Run: `for t in test_parallel_recommend_docs test_conducting_loop test_repo_literals; do f=plugins/spec-distill/tests/$t.sh; [ -f "$f" ] && PYTHONDONTWRITEBYTECODE=1 bash "$f" | tail -1; done; wc -m plugins/spec-distill/references/merge-order.md`
Expected: 실패 0 · 11654 이하

- [ ] **Step 5: 고친 문서를 읽는 다른 테스트를 찾아 돌린다**

Run: `git grep -lE 'conducting-step-5|merge-prep\.md|merge-order|merge_prep|merge_check' -- '*/tests/*'`
Expected: 나온 테스트가 모두 통과

- [ ] **Step 6: 커밋** — `docs(spec-distill): 묶음 시험의 지시서를 겪은 대로 고친다`

### Task 5: 마무리

- [ ] **Step 1:** 바뀐 파일에 닿는 테스트와 레포 전체를 훑는 테스트를 돌린다. 실패 0.
- [ ] **Step 2:** 새 리뷰어가 브랜치 전체를 한 번 본다.
- [ ] **Step 3:** PR 을 열고 qg 를 돌린다. 막는 지적을 고친다.
- [ ] **Step 4:** 순서 목록에 줄을 더한다. 전체 테스트는 조율 세션의 차례를 받아 돌린다.
- [ ] **Step 5:** 사용자에게 머지 승인을 묻는다. 판은 `merge_pr.py <PR> --bump spec-distill=minor`.
