# qg 차등 후보에서 지운 테스트 빼기 — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 끝 쪽(토픽 · 범위의 끝 트리, 또는 작업 트리)에 없는 테스트 파일이 차등 테스트 후보로 나오지 않게 한다 (이슈 #460).

**Architecture:** `compute-test-scope-candidates.sh` 의 `universe`(끝 쪽 파일 목록)를 「끝 쪽에 실제로 있는 파일」 로 바로잡고, 지금 `universe` 를 보지 않는 유일한 갈래 `changed_tests` 도 `universe` 로 거른다. 작업 트리 모드의 `universe` 는 `git ls-files` 가 싣는 스테이지 안 한 삭제(`git ls-files --deleted`)를 뺀다. 배정 · 판정 · 지휘자 쪽은 건드리지 않는다.

**Tech Stack:** bash(macOS 3.2 호환) · git · awk. 테스트는 `shared/tests/assert.sh` 를 쓰는 셸 테스트.

**Spec:** `docs/superpowers/specs/2026-12-12-qg-deleted-test-candidates-design.md`

## Global Constraints

- 끝 쪽에 **있는데** 맡는 러너가 없는 후보는 지금처럼 후보로 나온다 — 거름이 진짜 `unclaimed` 를 가리면 안 된다.
- 지운 테스트 수를 따로 알리지 않는다 — 새 출력 줄 · stderr 줄 없음.
- 출력 꼴(리포 상대 경로 한 줄에 하나, 정렬 · 중복 제거)과 종료 코드(0 · 1 · 4)는 그대로다.
- `--total` 은 바꾸지 않는다.
- 판 올림: quality-gates `19.6.1` → `19.6.2`, spec-distill `12.17.1` → `12.17.2`, 둘 다 CHANGELOG 에 적는다. 두 플러그인이 이 스크립트를 심볼릭 링크로 싣는다.
- 셸 테스트 파일은 100755 를 유지한다. bash 3.2 에서 `$var` 바로 뒤에 한글이 오면 중괄호를 쓴다(`${var}`).

## Review Focus

1. **바뀐 소스 + 스테이지 안 한 테스트 삭제(작업 트리 모드)** — `src/foo.py` 를 고치고 `tests/test_foo.py` 를 `rm` 하면, 이름 일치 갈래가 `git ls-files` 에 남은 `tests/test_foo.py` 를 다시 후보로 낸다. 기대: 후보가 아니다. → Task 1 의 `case_unstaged_deleted_mapped_test_not_candidate`.
2. **이름 바꾼 테스트(`git mv`)** — 기대: 새 이름은 후보이고 옛 이름은 아니다. `diff.renames=false` 설정에서도 같다. → Task 1 의 `case_renamed_test_only_new_name`.
3. **경로에 공백이 든 지운 테스트** — 줄 단위 거름이 공백에서 쪼개지면 안 된다. 기대: 지운 `tests/test a.sh` 는 후보가 아니고, 남은 `tests/test b.sh` 는 후보다. → Task 1 의 `case_deleted_test_with_space`.
4. **소스를 지웠는데 이름이 맞는 테스트는 남음** — 기대: 남은 테스트는 지금처럼 후보다. → Task 1 의 `case_deleted_source_keeps_mapped_test`.
5. **하위 폴더에서 부름** — 스크립트가 루트로 옮겨 가므로 `[ -e ]` 같은 상대 경로 검사도 루트 기준이어야 한다. 기존 `case_subdirectory_run_matches_root_run` 이 덮는다. 이번 거름이 `universe` 조인이라 cwd 와 무관하다.

---

### Task 1: 끝 쪽에 없는 테스트를 후보에서 뺀다

**Files:**
- Modify: `shared/test-selection/compute-test-scope-candidates.sh`(머리말 `:9` 후보 정의 · 작업 트리 모드 `universe` · `changed_tests` 줄 `:91`)
- Test: `plugins/quality-gates/tests/test_compute_test_scope_candidates.sh`

**Interfaces:**
- Consumes: 없음.
- Produces: 출력 계약은 그대로다. 달라지는 것은 「끝 쪽에 없는 경로는 어느 갈래로도 후보가 되지 않는다」 한 가지다.

- [ ] **Step 1: 기존 락 `case_deleted_test_is_a_candidate` 를 뒤집고 새 케이스를 쓴다**

기존 케이스는 지우고 아래로 바꾼다. 케이스 목록(파일 끝 `for c in …`)에서도 이름을 바꾸고 새 케이스를 더한다. 단언은 파일에 이미 있는 `want` · `lack`(줄 단위 정확 일치)을 쓴다. `assert_contains` 는 부분 문자열이라 `test_foo.py` 가 `test_foo.py.bak` 에도 맞으므로 쓰지 않는다. 지운 파일마다 「없다」 단언과 같은 실행의 「남은 파일은 있다」 단언을 짝으로 둔다.

```bash
# 작업 트리 모드 — 스테이지 안 한 삭제(rm)와 스테이지한 삭제(git rm) 둘 다 후보가 아니다. 남은 바뀐 테스트는 후보다.
case_deleted_test_not_candidate_worktree() {
  mkrepo; ( cd "$R" && rm tests/test_foo.py && git rm -q lib/tests/test_lock.sh && echo y > web/bar.test.ts )
  local out; out=$(cands)
  lack "$out" "tests/test_foo.py" "deleted_worktree: 스테이지 안 한 삭제는 후보가 아니다"
  lack "$out" "lib/tests/test_lock.sh" "deleted_worktree: 스테이지한 삭제는 후보가 아니다"
  want "$out" "web/bar.test.ts" "deleted_worktree: 남은 바뀐 테스트는 후보다(짝)"
  rmrepo
}
# 토픽 모드 — 끝 트리에 없는 셸 · .py 테스트는 후보가 아니다. 남은 바뀐 테스트는 후보다.
case_deleted_test_not_candidate_topic() {
  mkrepo; ( cd "$R" && git rm -q tests/test_foo.py lib/tests/test_lock.sh && echo y > web/bar.test.ts \
            && git add -A && git commit -qm del )
  local tree out; tree=$(git -C "$R" rev-parse 'HEAD^{tree}'); out=$(cands --topic main "$tree")
  lack "$out" "tests/test_foo.py" "deleted_topic: 지운 .py 테스트는 후보가 아니다"
  lack "$out" "lib/tests/test_lock.sh" "deleted_topic: 지운 셸 테스트는 후보가 아니다"
  want "$out" "web/bar.test.ts" "deleted_topic: 남은 바뀐 테스트는 후보다(짝)"
  rmrepo
}
# Review Focus 1 — 이름 일치 갈래도 스테이지 안 한 삭제를 다시 내지 않는다.
case_unstaged_deleted_mapped_test_not_candidate() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py && rm tests/test_foo.py )
  local out; out=$(cands)
  lack "$out" "tests/test_foo.py" "mapped_deleted: 지운 테스트는 이름이 맞아도 후보가 아니다"
  want "$out" "lib/tests/test_lock.sh" "mapped_deleted: 같은 변경의 guards 락은 후보다(짝)"
  rmrepo
}
# Review Focus 2 — 이름 바꾼 테스트는 새 이름만. rename 감지를 꺼도 같다.
case_renamed_test_only_new_name() {
  mkrepo; ( cd "$R" && git mv tests/test_foo.py tests/test_moved.py && git commit -qm mv )
  local tree out; tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  for rn in true false; do
    git -C "$R" config diff.renames "$rn"
    out=$(cands --topic main "$tree")
    want "$out" "tests/test_moved.py" "renamed(renames=${rn}): 새 이름은 후보다"
    lack "$out" "tests/test_foo.py" "renamed(renames=${rn}): 옛 이름은 후보가 아니다"
  done
  rmrepo
}
# Review Focus 3 — 공백이 든 경로.
case_deleted_test_with_space() {
  sp() { printf '#!/bin/sh\n' > "tests/test a.sh"; printf '#!/bin/sh\n' > "tests/test b.sh"; }
  mkrepo sp; ( cd "$R" && rm "tests/test a.sh" && echo '#' >> "tests/test b.sh" )
  local out; out=$(cands)
  lack "$out" "tests/test a.sh" "space: 지운 공백 경로는 후보가 아니다"
  want "$out" "tests/test b.sh" "space: 남은 공백 경로는 후보다(짝)"
  rmrepo
}
# Review Focus 4 — 소스를 지워도 남은 이름 일치 테스트는 후보다.
case_deleted_source_keeps_mapped_test() {
  mkrepo; ( cd "$R" && git rm -q src/foo.py )
  want "$(cands)" "tests/test_foo.py" "deleted_source: 남은 이름 일치 테스트는 후보다"
  rmrepo
}
```

`want` · `lack` 은 지원 파일 케이스 앞(`:143` 근처)에 정의돼 있다. 새 케이스가 그보다 위에 오면 정의를 위로 옮기거나 케이스를 정의 아래에 둔다 — 셸은 호출 때 정의를 찾으므로 어느 쪽이든 동작하지만, 읽는 순서상 정의 아래에 둔다.

- [ ] **Step 2: 돌려서 실패를 본다**

Run: `bash plugins/quality-gates/tests/test_compute_test_scope_candidates.sh`
Expected: `deleted_worktree` 두 `lack` · `deleted_topic` 두 `lack` · `mapped_deleted` 의 `lack` · `renamed(renames=false)` 의 `lack` · `space` 의 `lack` 이 FAIL. `want` 단언과 `deleted_source` · `renamed(renames=true)` 는 PASS(지금 동작으로도 맞는 양성 짝이다).

- [ ] **Step 3: 거름을 넣는다**

- 작업 트리 모드: `deleted=$("${GIT[@]}" ls-files --deleted)` 를 읽는다(실패면 `die4 "ls-files --deleted 실패"`). `universe` 는 `(tracked − deleted) ∪ untracked` 다. 빼기는 줄 단위 정확 일치(awk 조인 또는 `comm -23` — 둘 다 정렬된 입력)로 한다.
- 두 모드 공통: `changed_tests` 를 `changed ∩ universe` 가운데 `TESTRE` 에 맞는 것으로 만든다. `universe` 정렬 · 중복 제거가 끝난 뒤(`:81` 다음)에 계산한다.
- 머리말 `:9` 의 「바뀐 테스트 파일」 을 「끝 쪽(토픽 트리 또는 작업 트리)에 있는 바뀐 테스트 파일」 로 고친다.
- `mapped` · `expanded` · `guarded` 는 이미 `universe` 를 쓰므로 그대로 둔다. `universe` 가 바로잡혔으니 함께 맞아진다.

- [ ] **Step 4: 돌려서 통과를 본다**

Run: `bash plugins/quality-gates/tests/test_compute_test_scope_candidates.sh`
Expected: 모든 케이스 PASS, 마지막 `finish` 가 실패 0.

Run: `bash shared/tests/test_test_selection_bundle.sh && bash plugins/quality-gates/tests/test_range_wiring.sh && bash plugins/quality-gates/tests/test_guards_declaration_mapping.sh && bash plugins/spec-distill/tests/test_merge_check.sh`
Expected: 모두 실패 0.

Run: `git ls-files -s plugins/quality-gates/tests/test_compute_test_scope_candidates.sh`
Expected: `100755` 로 시작한다.

- [ ] **Step 5: 변이로 이빨을 확인한다**

먼저 Step 6 커밋을 하고(`git checkout --` 는 index 로 되돌린다), 아래 세 변이마다 테스트를 돌려 FAIL 을 본 뒤 `git checkout HEAD -- shared/test-selection/compute-test-scope-candidates.sh` 로 되돌리고 `git diff HEAD --stat` 가 비었는지 확인한다.
1. `changed_tests` 의 `universe` 거름을 뺀다 → `deleted_topic` FAIL.
2. 작업 트리 `universe` 의 `--deleted` 빼기를 없앤다 → `deleted_worktree` · `mapped_deleted` FAIL.
3. `changed_tests` 를 빈 값으로 만든다 → 양성 짝(`deleted_worktree` · `deleted_topic` 의 `want`) FAIL.

- [ ] **Step 6: 커밋**

```bash
git add shared/test-selection/compute-test-scope-candidates.sh plugins/quality-gates/tests/test_compute_test_scope_candidates.sh
git commit -m "fix(qg): 끝 쪽에 없는 테스트 파일을 차등 후보에서 뺀다 (#460)"
```

### Task 2: 판 올림과 CHANGELOG

**Files:**
- Modify: `plugins/quality-gates/.claude-plugin/plugin.json`(`"version": "19.6.2"`)
- Modify: `plugins/quality-gates/CHANGELOG.md`(맨 위에 `## [19.6.2] — 2026-12-12` · `### Fixed`)
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json`(`"version": "12.17.2"`)
- Modify: `plugins/spec-distill/CHANGELOG.md`(맨 위에 `## [12.17.2] — 2026-12-12` · `### Changed`)

**Interfaces:**
- Consumes: Task 1 의 동작 변경.
- Produces: 없음.

- [ ] **Step 1: 판과 항목을 쓴다**

- quality-gates `### Fixed`: 「테스트 파일을 지우는 변경이 `not-certified (silent-drop)` 로 끝나던 것을 고쳤다. 끝 쪽(범위 · 토픽의 끝 트리, 또는 작업 트리)에 없는 테스트 파일은 차등 테스트 후보가 되지 않는다. 파일이 있는데 맡는 러너가 없는 후보는 지금처럼 인증을 막는다(#460).」
- spec-distill `### Changed`: 「같이 싣는 차등 후보 계산 파일(`compute-test-scope-candidates.sh`)이 지운 테스트 파일을 후보에서 뺀다. spec-distill 은 이 파일로 테스트 수만 세므로 동작은 그대로다.」

- [ ] **Step 2: 레포 락을 돌린다**

Run: `git grep -ln "CHANGELOG\|plugin.json" -- 'tests/*' 'shared/tests/*' 'plugins/*/tests/*' | head` 로 판 · CHANGELOG 락을 찾아 돌린다.
Expected: 모두 실패 0.

- [ ] **Step 3: 커밋**

```bash
git add plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/CHANGELOG.md \
        plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "chore(qg): 지운 테스트 후보 수리로 판을 올린다 (#460)"
```

## 머지 앞

- 레포 규칙대로 qg(`/quality-gates:quality-pipeline`)를 먼저 돌리고, 그 뒤 전체 스위트 대조를 한 번 돈다.
