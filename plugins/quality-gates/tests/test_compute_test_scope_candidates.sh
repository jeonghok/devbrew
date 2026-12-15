#!/usr/bin/env bash
# test_compute_test_scope_candidates.sh — 후보의 바닥(이름 일치 · 바뀐 테스트 · `# guards:`)과 분모.
# 요구: R17 (docs/superpowers/specs/2026-10-08-qg-v10-rebuild-design.md §요구 목록)
#       지원 파일(테스트 폴더의 테스트 아닌 파일)의 길 위 폴더 — docs/superpowers/specs/2026-11-24-qg-planted-text-suite-lock-design.md §5 · AC19
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
SCRIPTS="$(cd -- "$SCRIPT_DIR/.." && pwd)/scripts"
SUT="$SCRIPTS/compute-test-scope-candidates.sh"
. "$(cd "$SCRIPT_DIR/../../.." && pwd)/shared/tests/assert.sh"

R=""
mkrepo() {   # mkrepo [<함수>] — main 에 기준 커밋(origin/HEAD → origin/main 도 거기), feature 브랜치로 체크아웃.
             #   <함수> 는 기준 커밋 앞에 $R 안에서 더 둘 파일을 만든다.
  R=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$R" ] || { echo "mktemp 실패" >&2; exit 1; }
  git init -q -b main "$R" || exit 1
  git -C "$R" config user.email t@t; git -C "$R" config user.name t; git -C "$R" config commit.gpgsign false
  mkdir -p "$R/src" "$R/tests" "$R/web" "$R/lib/tests" "$R/cmd"
  echo 'x=1' > "$R/src/foo.py"; echo x > "$R/tests/test_foo.py"; echo x > "$R/web/bar.ts"; echo x > "$R/web/bar.test.ts"
  echo x > "$R/cmd/plain.go"
  { printf '#!/bin/bash\n'; printf '# %s: src/**\n' guards; printf 'exit 0\n'; } > "$R/lib/tests/test_lock.sh"
  [ -n "${1:-}" ] && ( cd "$R" && "$1" )
  ( cd "$R" && git add -A && git commit -qm base \
    && git update-ref refs/remotes/origin/main main \
    && git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main \
    && git checkout -q -b feature ) || exit 1
}
rmrepo() { cd / && rm -rf "$R"; }
cands() { ( cd "$R" && bash "$SUT" "$@" ) 2>/dev/null; }

case_name_mapping_and_changed_tests() {
  mkrepo
  ( cd "$R" && echo 'x=2' > src/foo.py && git commit -qam c1 && echo y > web/bar.ts && echo n > tests/test_new.py )
  local out; out=$(cands | tr '\n' ' ')
  assert_contains "$out" "tests/test_foo.py" "커밋된 소스 변경 → 이름이 맞는 테스트"
  assert_contains "$out" "web/bar.test.ts" "미커밋 소스 변경 → 이름이 맞는 테스트"
  assert_contains "$out" "tests/test_new.py" "untracked 새 테스트도 후보"
  assert_contains "$out" "lib/tests/test_lock.sh" "guards 글롭이 바뀐 파일에 걸린 락"
  rmrepo
}
case_no_change_is_empty() {
  mkrepo
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc:$out" "0:" "변경 없음 → 빈 출력 + exit 0"
  rmrepo
}
case_unsupported_language_has_no_mapping() {
  mkrepo; ( cd "$R" && echo y > cmd/plain.go )
  assert_eq "$(cands)" "" "이름 규칙이 없는 언어는 매핑하지 않는다"
  rmrepo
}
# R17 — 범위를 확정하지 못한 것은 「후보 없음」이 아니다: 기준선 미확정 · git 실패는 exit 4.
case_R17_unresolved_baseline_is_exit_4() {
  R=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); git init -q -b weird "$R"; git -C "$R" config user.email t@t; git -C "$R" config user.name t
  ( cd "$R" && echo a > a && git add a && git commit -qm a && git checkout -q -b other && git branch -qD weird )
  local out rc err; out=$(cands); rc=$?
  assert_eq "$rc" "4" "R17: 기준선을 못 풀면 exit 4"
  assert_eq "$out" "" "R17: stdout 은 비어 있다"
  err=$( (cd "$R" && bash "$SUT") 2>&1 >/dev/null )
  assert_contains "$err" "compute-test-scope-candidates: 기본 브랜치를 찾지 못했다 — origin/HEAD 가 없거나 가리키는 브랜치가 없다. git remote set-head origin --auto 로 고친다" \
    "R17: 기본 브랜치가 없으면 고치는 법을 자기 이름으로 stderr 에 낸다"
  assert_contains "$err" "사유='no-default-branch'" "R17: exit 4 줄이 사유를 싣는다"
  rmrepo
}
case_default_branch_found_no_guidance() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py )
  local err rc; err=$( (cd "$R" && bash "$SUT") 2>&1 >/dev/null ); rc=$?
  assert_eq "$rc" "0" "origin/HEAD 가 있으면 exit 0"
  assert_not_contains "$err" "set-head" "origin/HEAD 가 있으면 기본 브랜치 안내가 없다(부재 짝)"
  rmrepo
}
case_R17_git_failure_is_exit_4() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py )
  printf 'garbage' > "$R/.git/index"
  local rc; cands >/dev/null; rc=$?
  assert_eq "$rc" "4" "R17: 인덱스가 깨져 git 이 실패하면 exit 4"
  rmrepo
}
case_R17_bad_topic_args_are_exit_4() {
  mkrepo
  cands --topic nope HEAD >/dev/null; assert_eq "$?" "4" "R17: 풀 수 없는 경계 → exit 4"
  cands --topic main >/dev/null; assert_eq "$?" "4" "R17: --topic 인자 모양 위반 → exit 4"
  cands --total --tree >/dev/null; assert_eq "$?" "4" "R17: --total 인자 모양 위반 → exit 4"
  rmrepo
}
case_topic_mode_reads_the_tree() {
  mkrepo
  ( cd "$R" && echo 'x=2' > src/foo.py && git commit -qam c1 )
  local tree; tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  git -C "$R" checkout -q main
  local out; out=$(cands --topic main "$tree" | tr '\n' ' ')
  assert_contains "$out" "tests/test_foo.py" "토픽: 경계..트리 변경의 이름 일치"
  assert_contains "$out" "lib/tests/test_lock.sh" "토픽: 트리 안 락의 guards 를 읽는다"
  rmrepo
}
# 분모는 후보를 포함한다(후보 ⊂ 분모). 비율을 부풀릴 수 없게 분모를 이 스크립트가 센다.
case_total_contains_every_candidate() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py && echo n > tests/test_new.py )
  local n m; n=$(cands | grep -c .); m=$(cands --total)
  [ "$m" -ge "$n" ] && [ "$n" -ge 1 ] && ok "분모 $m ≥ 후보 $n" || no "분모 $m < 후보 $n"
  assert_eq "$m" "4" "분모는 추적 테스트 3 + untracked 새 테스트 1 (untracked 를 빼면 3)"
  local tree; tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  assert_eq "$(cands --total --tree "$tree")" "3" "--total --tree 는 그 트리(커밋된 것)의 테스트 수"
  rmrepo
}
case_subdirectory_run_matches_root_run() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py && echo n > tests/test_new.py )
  local a b ta tb
  a=$(cands); b=$( cd "$R/src" && bash "$SUT" 2>/dev/null )
  assert_eq "$b" "$a" "하위 디렉토리에서 돌려도 후보가 루트와 같다"
  ta=$(cands --total); tb=$( cd "$R/src" && bash "$SUT" --total 2>/dev/null )
  assert_eq "$tb" "$ta" "하위 디렉토리에서 돌려도 분모가 루트와 같다"
  rmrepo
}
case_emit_guards_only_lists_guards() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py )
  assert_eq "$(cands --emit-guards)" "lib/tests/test_lock.sh" "--emit-guards 는 guards 후보만"
  rmrepo
}

# 지원 파일 — 테스트 폴더 아래 이름이 테스트 꼴이 아닌 파일(§5 · AC19). 길 위 폴더 = 그 파일이 든 폴더부터 가장 가까운
# tests · test 폴더까지(둘 다 포함). 그 폴더들에 바로 든 테스트 꼴 파일만 더하고 하위 폴더로 내려가지 않는다.
# 길 위 폴더 가운데 경로 성분에 `spike` · `fixtures` 가 든 폴더는 넓히지 않는다(tools/suite/run-all.sh 의 제외와 같은 규칙).
support_layout() {
  local q=plugins/quality-gates/tests f
  mkdir -p "$q/fixtures/e2e-app/base/tests" "$q/spike/fixtures" "$q/mocks" "$q/data/sub" "$q/spikes" "$q/my-fixtures" \
           shared/tests/fixtures shared/tests/fixtures/adjudication shared/tests/sub
  for f in "$q/fixtures/x.tsv" "$q/fixtures/test_a.sh" "$q/data/x.tsv" "$q/data/test_a.sh" "$q/data/q_test.go" \
           "$q/data/w.spec.js" "$q/data/testing.sh" "$q/data/latest_test" "$q/data/sub/test_d.sh" \
           "$q/test_b.py" "$q/helper.sh" "$q/e2e-scenarios.md" \
           "$q/spike/test_codex_json_extraction.sh" "$q/spike/spike_prompt.md" "$q/spike/fixtures/codex_jsonl_sample.json" \
           "$q/fixtures/e2e-app/base/tests/test_store.sh" "$q/fixtures/e2e-app/base/tests/store.json" "$q/mocks/mock-x.sh" \
           "$q/spikes/test_s1.sh" "$q/spikes/notes.md" "$q/my-fixtures/test_m.sh" "$q/my-fixtures/data.tsv" \
           shared/tests/fixtures/adjudication/names_ok.md shared/tests/fixtures/test_f.sh shared/tests/test_s.sh \
           shared/tests/sub/test_z.sh; do
    echo x > "$f"
  done
}
has() { printf '%s\n' "$1" | grep -qxF -- "$2"; }
want() {   # want <후보> <경로> <메시지>
  has "$1" "$2" && ok "$3" || no "$3 — 후보에 '$2' 가 없다"
}
lack() {   # lack <후보> <경로> <메시지>
  has "$1" "$2" && no "$3 — 후보에 '$2' 가 들었다" || ok "$3"
}
case_support_expands_path_dirs() {
  mkrepo support_layout
  local q=plugins/quality-gates/tests out
  ( cd "$R" && echo y > "$q/data/x.tsv" )
  out=$(cands)
  want "$out" "$q/data/x.tsv" "support_expands_path_dirs: 바뀐 지원 파일 자신은 지금처럼 후보다"
  want "$out" "$q/data/test_a.sh" "support_expands_path_dirs: 지원 파일이 든 폴더의 테스트(test_ 로 시작)"
  want "$out" "$q/data/q_test.go" "support_expands_path_dirs: 같은 폴더의 _test.<확장자> 꼴"
  want "$out" "$q/data/w.spec.js" "support_expands_path_dirs: 같은 폴더의 .spec.<확장자> 꼴"
  want "$out" "$q/test_b.py" "support_expands_path_dirs: 위로 올라간 테스트 폴더(tests/)에 바로 든 테스트"
  lack "$out" "$q/data/sub/test_d.sh" "support_expands_path_dirs: 지원 파일 폴더의 하위 폴더로 내려가지 않는다(AC19)"
  lack "$out" "$q/spike/test_codex_json_extraction.sh" "support_expands_path_dirs: 다른 하위 폴더(tests/spike/)의 테스트는 들지 않는다(AC19)"
  lack "$out" "$q/fixtures/test_a.sh" "support_expands_path_dirs: 다른 하위 폴더(tests/fixtures/)의 테스트는 들지 않는다"
  lack "$out" "$q/mocks/mock-x.sh" "support_expands_path_dirs: 다른 하위 폴더의 테스트 아닌 파일은 들지 않는다"
  lack "$out" "$q/helper.sh" "support_expands_path_dirs: 길 위 폴더의 테스트 꼴이 아닌 파일은 더하지 않는다"
  lack "$out" "$q/data/testing.sh" "support_expands_path_dirs: test_ 로 시작하지 않는 testing.sh 는 테스트 꼴이 아니다"
  lack "$out" "$q/data/latest_test" "support_expands_path_dirs: 확장자 없는 _test 는 테스트 꼴이 아니다"
  lack "$out" "shared/tests/test_s.sh" "support_expands_path_dirs: 다른 테스트 폴더의 테스트는 들지 않는다"
  rmrepo
}
# 경로 성분에 fixtures 가 든 폴더는 넓히지 않는다 — tests/fixtures/x.tsv 는 tests/ 에 바로 든 테스트만 더한다.
case_support_in_fixtures_folder() {
  mkrepo support_layout
  local q=plugins/quality-gates/tests out
  ( cd "$R" && echo y > "$q/fixtures/x.tsv" )
  out=$(cands)
  want "$out" "$q/fixtures/x.tsv" "support_in_fixtures_folder: 바뀐 지원 파일 자신은 지금처럼 후보다"
  want "$out" "$q/test_b.py" "support_in_fixtures_folder: tests/ 에 바로 든 테스트는 더한다"
  lack "$out" "$q/fixtures/test_a.sh" "support_in_fixtures_folder: tests/fixtures/ 는 넓히지 않는다"
  lack "$out" "$q/fixtures/e2e-app/base/tests/test_store.sh" "support_in_fixtures_folder: fixture 앱으로 내려가지 않는다"
  rmrepo
}
# 경로 성분에 spike 가 든 폴더(그 안의 fixtures 포함)는 넓히지 않는다 — tests/ 에 바로 든 테스트만 더한다.
case_support_in_spike_folder() {
  local q=plugins/quality-gates/tests out f
  for f in "$q/spike/spike_prompt.md" "$q/spike/fixtures/codex_jsonl_sample.json"; do
    mkrepo support_layout
    ( cd "$R" && echo y > "$f" )
    out=$(cands)
    want "$out" "$f" "support_in_spike_folder: 바뀐 지원 파일 자신은 지금처럼 후보다 (${f##*/})"
    lack "$out" "$q/spike/test_codex_json_extraction.sh" "support_in_spike_folder: tests/spike/ 는 넓히지 않는다 (${f##*/})"
    want "$out" "$q/test_b.py" "support_in_spike_folder: tests/ 에 바로 든 테스트는 더한다 (${f##*/})"
    rmrepo
  done
}
# 테스트 폴더 위쪽 경로에 fixtures 가 들면(fixture 앱) 길 전체를 넓히지 않는다.
case_support_in_fixture_app() {
  mkrepo support_layout
  local q=plugins/quality-gates/tests out
  ( cd "$R" && echo y > "$q/fixtures/e2e-app/base/tests/store.json" )
  out=$(cands)
  want "$out" "$q/fixtures/e2e-app/base/tests/store.json" "support_in_fixture_app: 바뀐 지원 파일 자신은 지금처럼 후보다"
  lack "$out" "$q/fixtures/e2e-app/base/tests/test_store.sh" "support_in_fixture_app: fixture 앱의 테스트 폴더는 넓히지 않는다"
  rmrepo
}
# 성분 전체가 맞을 때만 뺀다 — spikes/ · my-fixtures/ 는 그대로 넓힌다.
case_support_partial_component_name() {
  mkrepo support_layout
  local q=plugins/quality-gates/tests out
  ( cd "$R" && echo y > "$q/spikes/notes.md" && echo y > "$q/my-fixtures/data.tsv" )
  out=$(cands)
  want "$out" "$q/spikes/test_s1.sh" "support_partial_component_name: tests/spikes/ 는 넓힌다"
  want "$out" "$q/my-fixtures/test_m.sh" "support_partial_component_name: tests/my-fixtures/ 는 넓힌다"
  rmrepo
}
case_support_in_tests_root() {
  mkrepo support_layout
  local q=plugins/quality-gates/tests out
  ( cd "$R" && echo y > "$q/e2e-scenarios.md" )
  out=$(cands)
  want "$out" "$q/test_b.py" "support_in_tests_root: tests/ 바로 든 테스트를 더한다"
  lack "$out" "$q/fixtures/test_a.sh" "support_in_tests_root: 하위 폴더(tests/fixtures/)의 테스트는 들지 않는다"
  lack "$out" "$q/spike/test_codex_json_extraction.sh" "support_in_tests_root: tests/spike/ 의 테스트는 들지 않는다"
  rmrepo
}
case_shared_tests_fixture() {
  mkrepo support_layout
  local out
  ( cd "$R" && echo y > shared/tests/fixtures/adjudication/names_ok.md )
  out=$(cands)
  lack "$out" "shared/tests/fixtures/test_f.sh" "shared_tests_fixture: shared/tests/fixtures/ 는 넓히지 않는다"
  want "$out" "shared/tests/test_s.sh" "shared_tests_fixture: shared/tests/ 바로 든 테스트"
  lack "$out" "shared/tests/sub/test_z.sh" "shared_tests_fixture: 다른 하위 폴더(shared/tests/sub/)의 테스트는 들지 않는다"
  lack "$out" "plugins/quality-gates/tests/test_b.py" "shared_tests_fixture: 다른 플러그인의 테스트 폴더는 들지 않는다"
  rmrepo
}
case_topic_mode_same() {
  mkrepo support_layout
  local q=plugins/quality-gates/tests a b tree
  ( cd "$R" && echo y > "$q/data/x.tsv" && git commit -qam c1 )
  a=$(cands)
  tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  git -C "$R" checkout -q main
  b=$(cands --topic main "$tree")
  want "$b" "$q/data/test_a.sh" "topic_mode_same: 토픽 모드도 지원 파일의 길 위 폴더 테스트를 더한다"
  lack "$b" "$q/spike/test_codex_json_extraction.sh" "topic_mode_same: 토픽 모드도 하위 폴더로 내려가지 않는다"
  assert_eq "$b" "$a" "topic_mode_same: 같은 변경이면 토픽 모드와 작업 트리 모드의 후보가 같다"
  rmrepo
}

# 끝 쪽(토픽 트리 또는 작업 트리)에 없는 테스트는 어느 갈래로도 후보가 아니다 — 이슈 #460.
# docs/superpowers/specs/2026-12-12-qg-deleted-test-candidates-design.md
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
# 이름 일치 갈래도 스테이지 안 한 삭제를 다시 내지 않는다.
case_unstaged_deleted_mapped_test_not_candidate() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py && rm tests/test_foo.py )
  local out; out=$(cands)
  lack "$out" "tests/test_foo.py" "mapped_deleted: 지운 테스트는 이름이 맞아도 후보가 아니다"
  want "$out" "lib/tests/test_lock.sh" "mapped_deleted: 같은 변경의 guards 락은 후보다(짝)"
  rmrepo
}
# 이름 바꾼 테스트는 새 이름만. rename 감지를 꺼도 같다.
case_renamed_test_only_new_name() {
  mkrepo; ( cd "$R" && git mv tests/test_foo.py tests/test_moved.py && git commit -qm mv )
  local tree out rn; tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  for rn in true false; do
    git -C "$R" config diff.renames "$rn"
    out=$(cands --topic main "$tree")
    want "$out" "tests/test_moved.py" "renamed(renames=${rn}): 새 이름은 후보다"
    lack "$out" "tests/test_foo.py" "renamed(renames=${rn}): 옛 이름은 후보가 아니다"
  done
  rmrepo
}
# 공백이 든 경로.
space_layout() { printf '#!/bin/sh\n' > "tests/test a.sh"; printf '#!/bin/sh\n' > "tests/test b.sh"; }
case_deleted_test_with_space() {
  mkrepo space_layout; ( cd "$R" && rm "tests/test a.sh" && echo '#' >> "tests/test b.sh" )
  local out; out=$(cands)
  lack "$out" "tests/test a.sh" "space: 지운 공백 경로는 후보가 아니다"
  want "$out" "tests/test b.sh" "space: 남은 공백 경로는 후보다(짝)"
  rmrepo
}
# 소스를 지워도 남은 이름 일치 테스트는 후보다.
case_deleted_source_keeps_mapped_test() {
  mkrepo; ( cd "$R" && git rm -q src/foo.py )
  want "$(cands)" "tests/test_foo.py" "deleted_source: 남은 이름 일치 테스트는 후보다"
  rmrepo
}
# 읽지 못한 파일은 지운 파일이 아니다 — 위 폴더에 들어가지 못하면 있는지 확인하지 못한 것이다.
# 있는지 확인하지 못했으면 「후보 없음」이 아니라 exit 4 다(R17).
case_unreadable_test_dir_is_exit_4() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py )
  trap 'chmod 755 "$R/tests" 2>/dev/null' EXIT
  chmod 000 "$R/tests"
  if [ -x "$R/tests" ]; then   # root 처럼 권한이 막히지 않는 환경 — 이 케이스가 가정하는 상태를 만들 수 없다
    chmod 755 "$R/tests"; trap - EXIT
    note "  (건너뜀: chmod 000 으로도 tests 폴더에 들어갈 수 있다 — 권한 검사가 막히지 않는 환경)"
    rmrepo; return 0
  fi
  local out rc err; out=$(cands); rc=$?
  err=$( (cd "$R" && bash "$SUT") 2>&1 >/dev/null )
  chmod 755 "$R/tests"; trap - EXIT
  assert_eq "$rc" "4" "unreadable: 있는지 확인하지 못하면 exit 4"
  assert_eq "$out" "" "unreadable: stdout 은 비어 있다"
  assert_contains "$err" "compute-test-scope-candidates: " "unreadable: 스크립트가 자기 이름으로 사유를 낸다"
  assert_contains "$err" "tests/test_foo.py" "unreadable: 확인하지 못한 경로를 stderr 에 싣는다"
  out=$(cands); rc=$?
  assert_eq "$rc" "0" "unreadable: 권한을 되돌리면 exit 0(짝)"
  want "$out" "tests/test_foo.py" "unreadable: 권한을 되돌리면 이름 일치 테스트가 후보다(짝)"
  rmrepo
}
# 후보와 무관한 폴더를 읽지 못해도 범위는 확정된다.
private_layout() { mkdir -p private; echo n > private/notes.md; }
case_unreadable_unrelated_dir_is_not_exit_4() {
  mkrepo private_layout; ( cd "$R" && echo 'x=2' > src/foo.py )
  trap 'chmod 755 "$R/private" 2>/dev/null' EXIT
  chmod 000 "$R/private"
  local out rc; out=$(cands); rc=$?
  chmod 755 "$R/private"; trap - EXIT
  assert_eq "$rc" "0" "unrelated_unreadable: 후보와 무관한 폴더를 읽지 못해도 exit 0"
  want "$out" "tests/test_foo.py" "unrelated_unreadable: 이름 일치 테스트는 후보다"
  rmrepo
}
# git 의 진단 출력(GIT_TRACE)은 범위를 바꾸지 않는다.
case_git_trace_is_not_exit_4() {
  mkrepo; ( cd "$R" && rm tests/test_foo.py && echo y > web/bar.test.ts )
  local out rc; out=$( cd "$R" && GIT_TRACE=1 bash "$SUT" 2>/dev/null ); rc=$?
  assert_eq "$rc" "0" "git_trace: GIT_TRACE=1 이어도 exit 0"
  want "$out" "web/bar.test.ts" "git_trace: 남은 바뀐 테스트는 후보다"
  lack "$out" "tests/test_foo.py" "git_trace: 지운 테스트는 후보가 아니다"
  rmrepo
}
# 부분 체크아웃(skip-worktree)으로 디스크에 없는 테스트는 후보가 아니다.
case_sparse_absent_test_not_candidate() {
  mkrepo; ( cd "$R" && git update-index --skip-worktree tests/test_foo.py && rm tests/test_foo.py \
            && echo 'x=2' > src/foo.py && echo y > web/bar.test.ts )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "sparse: exit 0"
  lack "$out" "tests/test_foo.py" "sparse: 디스크에 없는 skip-worktree 테스트는 후보가 아니다"
  want "$out" "web/bar.test.ts" "sparse: 남은 바뀐 테스트는 후보다(짝)"
  rmrepo
}
# 끝 쪽으로 거르는 단계가 실패하면 「후보 없음」이 아니라 exit 4 다(R17).
case_filter_failure_is_exit_4() {
  mkrepo; ( cd "$R" && echo y > web/bar.test.ts )
  local shim out rc real; shim=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); real=$(command -v awk)
  { printf '#!/bin/sh
'; printf 'case "$*" in *"have["*) exit 2 ;; esac
'; printf 'exec %s "$@"
' "$real"; } > "$shim/awk"
  chmod +x "$shim/awk"
  out=$( cd "$R" && PATH="$shim:$PATH" bash "$SUT" 2>/dev/null ); rc=$?
  rm -rf "$shim"
  assert_eq "$rc" "4" "filter_failure: 거르는 awk 가 실패하면 exit 4"
  assert_eq "$out" "" "filter_failure: stdout 은 비어 있다"
  rmrepo
}
# 지운 테스트 자리에 같은 이름의 폴더가 있어도 그 테스트는 없는 것이다 — 파일이나 링크만 「있다」.
case_dir_in_place_of_test_not_candidate() {
  mkrepo; ( cd "$R" && rm tests/test_foo.py && mkdir tests/test_foo.py && echo 'x=2' > src/foo.py && echo y > web/bar.test.ts )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "dir_in_place: exit 0"
  lack "$out" "tests/test_foo.py" "dir_in_place: 같은 이름의 폴더만 남은 테스트는 후보가 아니다"
  want "$out" "web/bar.test.ts" "dir_in_place: 남은 바뀐 테스트는 후보다(짝)"
  rmrepo
}
# git 이 따옴표로 감싸 낸 경로(이름에 큰따옴표 · 역슬래시)는 작업 트리에서 찾을 수 없다 — 있는지 확인하지 못했으니 exit 4 다(R17).
quoted_layout() { printf 'x\n' > 'lib/tests/test_a"b.py'; }
case_quoted_path_is_exit_4() {
  mkrepo quoted_layout; ( cd "$R" && echo y >> 'lib/tests/test_a"b.py' )
  local out rc err; out=$(cands); rc=$?
  err=$( (cd "$R" && bash "$SUT") 2>&1 >/dev/null )
  assert_eq "$rc" "4" "quoted: 따옴표로 감싼 후보는 exit 4"
  assert_eq "$out" "" "quoted: stdout 은 비어 있다"
  assert_contains "$err" "test_a" "quoted: 확인하지 못한 경로를 stderr 에 싣는다"
  ( cd "$R" && git checkout -q -- . )
  out=$(cands); rc=$?
  assert_eq "$rc:$out" "0:" "quoted: 그 파일을 되돌리면 exit 0 · 후보 없음(짝)"
  rmrepo
}
quoted_top_layout() { printf 'x\n' > 'tests/test_a"b.py'; printf 'x\n' > 'test_c"d.py'; }
case_quoted_top_level_is_exit_4() {
  mkrepo quoted_top_layout
  local out rc err
  ( cd "$R" && echo y >> 'tests/test_a"b.py' )
  out=$(cands); rc=$?; err=$( (cd "$R" && bash "$SUT") 2>&1 >/dev/null )
  assert_eq "$rc:$out" "4:" "quoted_top: 맨 위 tests/ 의 따옴표 경로도 exit 4 · stdout 비어 있음"
  assert_contains "$err" "test_a" "quoted_top: 확인하지 못한 경로를 stderr 에 싣는다"
  ( cd "$R" && git checkout -q -- . && echo y >> 'test_c"d.py' )
  out=$(cands); rc=$?
  assert_eq "$rc:$out" "4:" "quoted_top: 루트의 따옴표 test_*.py 도 exit 4 · stdout 비어 있음"
  ( cd "$R" && git checkout -q -- . )
  out=$(cands); rc=$?
  assert_eq "$rc:$out" "0:" "quoted_top: 되돌리면 exit 0 · 후보 없음(짝)"
  rmrepo
}
sort_shim() {   # sort_shim <디렉터리> <표지> — 입력에 <표지> 가 든 sort 만 실패한다.
  local real; real=$(command -v sort)
  cat > "$1/sort" <<EOF
#!/bin/sh
in=\$(cat)
case "\$in" in *"$2"*) exit 2 ;; esac
printf '%s\n' "\$in" | exec $real "\$@"
EOF
  chmod +x "$1/sort"
}
case_sort_failure_is_exit_4() {
  mkrepo; ( cd "$R" && echo y > web/bar.test.ts )
  local shim out rc err
  shim=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); sort_shim "$shim" "cmd/plain.go"
  out=$( cd "$R" && PATH="$shim:$PATH" bash "$SUT" 2>/dev/null ); rc=$?
  err=$( cd "$R" && PATH="$shim:$PATH" bash "$SUT" 2>&1 >/dev/null )
  assert_eq "$rc:$out" "4:" "sort_failure: 끝 쪽 파일 목록의 sort 가 실패하면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "끝 쪽 파일 목록을 정리하지 못했다" "sort_failure: 끝 쪽 목록 정리 실패를 사유로 싣는다"
  rm -rf "$shim"; shim=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); sort_shim "$shim" "web/bar.test.ts"
  out=$( cd "$R" && PATH="$shim:$PATH" bash "$SUT" 2>/dev/null ); rc=$?
  err=$( cd "$R" && PATH="$shim:$PATH" bash "$SUT" 2>&1 >/dev/null )
  assert_eq "$rc:$out" "4:" "sort_failure: 바뀐 파일 목록의 sort 가 실패하면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "바뀐 파일 목록을 정리하지 못했다" "sort_failure: 바뀐 목록 정리 실패를 사유로 싣는다"
  rm -rf "$shim"
  out=$(cands); rc=$?
  assert_eq "$rc" "0" "sort_failure: shim 없이는 exit 0(짝)"
  want "$out" "web/bar.test.ts" "sort_failure: shim 없이는 바뀐 테스트가 후보(짝)"
  rmrepo
}
attest_layout() { printf 'x\n' > src/attestation.py; }
case_test_word_inside_a_name_is_not_a_test() {
  mkrepo attest_layout; ( cd "$R" && echo y >> src/attestation.py && echo y > web/bar.test.ts )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "test_word: exit 0"
  lack "$out" "src/attestation.py" "test_word: 이름 속에 test 가 든 소스는 테스트가 아니다"
  want "$out" "web/bar.test.ts" "test_word: 진짜 테스트는 후보(짝)"
  rmrepo
}
for c in case_name_mapping_and_changed_tests case_no_change_is_empty case_unsupported_language_has_no_mapping \
         case_R17_unresolved_baseline_is_exit_4 case_default_branch_found_no_guidance case_R17_git_failure_is_exit_4 case_R17_bad_topic_args_are_exit_4 \
         case_topic_mode_reads_the_tree case_total_contains_every_candidate case_emit_guards_only_lists_guards \
         case_subdirectory_run_matches_root_run \
         case_deleted_test_not_candidate_worktree case_deleted_test_not_candidate_topic \
         case_unstaged_deleted_mapped_test_not_candidate case_renamed_test_only_new_name \
         case_deleted_test_with_space case_deleted_source_keeps_mapped_test case_unreadable_test_dir_is_exit_4 \
         case_unreadable_unrelated_dir_is_not_exit_4 case_git_trace_is_not_exit_4 case_sparse_absent_test_not_candidate \
         case_filter_failure_is_exit_4 case_dir_in_place_of_test_not_candidate case_quoted_path_is_exit_4 case_quoted_top_level_is_exit_4 case_sort_failure_is_exit_4 case_test_word_inside_a_name_is_not_a_test \
         case_support_expands_path_dirs case_support_in_fixtures_folder case_support_in_spike_folder \
         case_support_in_fixture_app case_support_partial_component_name \
         case_support_in_tests_root case_shared_tests_fixture case_topic_mode_same; do
  echo "== $c"; $c
done
finish
