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
  git -C "$R" config maintenance.auto false; git -C "$R" config gc.auto 0   # 커밋 뒤의 자동 묶기를 끈다 — 낱개 객체 파일을 치우는 케이스가 있다(#529)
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
# 이름 규칙의 나머지 두 꼴 — `<이름>_test.py` 와 `<이름>.spec.<확장자>`.
suffix_layout() { echo x > tests/foo_test.py; echo x > web/bar.spec.ts; }
case_name_mapping_suffix_forms() {
  mkrepo suffix_layout; ( cd "$R" && echo 'x=2' > src/foo.py && echo y > web/bar.ts )
  local out; out=$(cands)
  want "$out" "tests/foo_test.py" "suffix: foo.py 변경 → foo_test.py"
  want "$out" "web/bar.spec.ts" "suffix: bar.ts 변경 → bar.spec.ts"
  rmrepo
}
case_no_change_is_empty() {
  mkrepo
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc:$out" "0:" "변경 없음 → 빈 출력 + exit 0"
  rmrepo
}
case_git_refusal_is_told_in_gits_words() {
  mkrepo
  local plain how where want err rc
  plain=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$plain" ] || exit 1
  for how in "GIT_TEST_ASSUME_DIFFERENT_OWNER=1|$R|dubious ownership" "LC_ALL=C|$plain|not a git repository"; do
    where="${how#*|}"; want="${where#*|}"; where="${where%%|*}"
    err=$(cd "$where" && env LC_ALL=C GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 "${how%%|*}" bash "$SUT" 2>&1 >/dev/null); rc=$?
    assert_eq "$rc" "1" "git 이 거부하면 exit 1: ${want}"
    assert_contains "$err" "$want" "git 이 댄 까닭을 싣는다: ${want}"
  done
  rm -rf "$plain"; rmrepo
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
           "$q/spike/test_sample.sh" "$q/spike/spike_prompt.md" "$q/spike/fixtures/sample.json" \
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
  lack "$out" "$q/spike/test_sample.sh" "support_expands_path_dirs: 다른 하위 폴더(tests/spike/)의 테스트는 들지 않는다(AC19)"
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
  for f in "$q/spike/spike_prompt.md" "$q/spike/fixtures/sample.json"; do
    mkrepo support_layout
    ( cd "$R" && echo y > "$f" )
    out=$(cands)
    want "$out" "$f" "support_in_spike_folder: 바뀐 지원 파일 자신은 지금처럼 후보다 (${f##*/})"
    lack "$out" "$q/spike/test_sample.sh" "support_in_spike_folder: tests/spike/ 는 넓히지 않는다 (${f##*/})"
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
  lack "$out" "$q/spike/test_sample.sh" "support_in_tests_root: tests/spike/ 의 테스트는 들지 않는다"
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
  lack "$b" "$q/spike/test_sample.sh" "topic_mode_same: 토픽 모드도 하위 폴더로 내려가지 않는다"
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
# 테스트 자리를 하위 모듈로 바꾸면 두 모드 모두 후보가 아니다 — 토픽 모드도 끝 트리의 파일(blob)만 센다.
case_gitlink_in_place_of_test_not_candidate() {
  mkrepo
  ( cd "$R" && sha=$(git rev-parse HEAD) && git rm -q --cached tests/test_foo.py && rm tests/test_foo.py \
      && mkdir tests/test_foo.py && git update-index --add --cacheinfo "160000,$sha,tests/test_foo.py" \
      && echo y > web/bar.test.ts && git add web/bar.test.ts )
  local out tree
  out=$(cands)
  lack "$out" "tests/test_foo.py" "gitlink: 테스트 자리의 하위 모듈은 후보가 아니다(작업 트리)"
  want "$out" "web/bar.test.ts" "gitlink: 남은 바뀐 테스트는 후보다(작업 트리 · 짝)"
  ( cd "$R" && git commit -qm sub )
  tree=$(git -C "$R" rev-parse 'HEAD^{tree}'); out=$(cands --topic main "$tree")
  lack "$out" "tests/test_foo.py" "gitlink: 테스트 자리의 하위 모듈은 후보가 아니다(토픽 — 두 모드가 같다)"
  want "$out" "web/bar.test.ts" "gitlink: 남은 바뀐 테스트는 후보다(토픽 · 짝)"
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
    echo "  SKIP: case_unreadable_test_dir_is_exit_4 — chmod 000 으로도 tests 폴더에 들어갈 수 있다 — 권한 검사가 막히지 않는 환경"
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
# 이름에 큰따옴표 · 역슬래시가 든 테스트도 보통 이름처럼 후보다 — git 이 따옴표로 감싼 글자가 아니라 디스크의 이름이 나간다.
quoted_layout() { printf 'x\n' > 'lib/tests/test_a"b.py'; printf 'x\n' > 'lib/tests/test_c\d.py'; }
case_quoted_name_is_a_candidate() {
  mkrepo quoted_layout; ( cd "$R" && echo y >> 'lib/tests/test_a"b.py' && echo y >> 'lib/tests/test_c\d.py' )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "quoted: exit 0"
  want "$out" 'lib/tests/test_a"b.py' "quoted: 큰따옴표가 든 이름 그대로 후보다"
  want "$out" 'lib/tests/test_c\d.py' "quoted: 역슬래시가 든 이름 그대로 후보다"
  lack "$out" '"lib/tests/test_a\"b.py"' "quoted: git 이 감싼 글자는 후보가 아니다"
  rmrepo
}
# 맨 위 tests/ · 루트 test_*.py 의 따옴표 이름 — 작업 트리와 토픽 모드 둘 다 디스크 이름으로 후보다. 분모에도 든다.
quoted_top_layout() { printf 'x\n' > 'tests/test_a"b.py'; printf 'x\n' > 'test_c"d.py'; mkdir -p 'odd"dir/tests'; printf 'x\n' > 'odd"dir/tests/test_foo.py'; }
case_quoted_top_level_topic_and_worktree() {
  mkrepo quoted_top_layout
  local out rc tree
  ( cd "$R" && echo y >> 'tests/test_a"b.py' && echo y >> 'test_c"d.py' && echo 'x=2' > src/foo.py )
  out=$(cands); rc=$?
  assert_eq "$rc" "0" "quoted_top: 작업 트리 exit 0"
  want "$out" 'tests/test_a"b.py' "quoted_top: 작업 트리 — 맨 위 tests/ 의 따옴표 이름이 후보다"
  want "$out" 'test_c"d.py' "quoted_top: 작업 트리 — 루트 test_*.py 의 따옴표 이름이 후보다"
  want "$out" 'odd"dir/tests/test_foo.py' "quoted_top: 작업 트리 — 따옴표 폴더 안의 이름 일치 테스트도 후보다"
  assert_eq "$(cands --total)" "6" "quoted_top: 작업 트리 분모도 따옴표 이름의 테스트를 센다(후보 ⊂ 분모)"
  ( cd "$R" && git add -A && git commit -qm q )
  tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  out=$(cands --topic main "$tree"); rc=$?
  assert_eq "$rc" "0" "quoted_top: 토픽 exit 0"
  want "$out" 'tests/test_a"b.py' "quoted_top: 토픽 — 맨 위 tests/ 의 따옴표 이름이 후보다"
  want "$out" 'test_c"d.py' "quoted_top: 토픽 — 루트 test_*.py 의 따옴표 이름이 후보다"
  lack "$out" '"tests/test_a\"b.py"' "quoted_top: 토픽 — git 이 감싼 글자는 후보가 아니다"
  assert_eq "$(cands --total --tree "$tree")" "6" "quoted_top: 분모가 따옴표 이름의 테스트도 센다(후보 ⊂ 분모)"
  rmrepo
}
# 이름에 줄바꿈이 든 후보는 한 줄 한 경로로 낼 수 없다 — 범위를 확정하지 못했으니 exit 4 다(R17). 무관한 이름이면 막지 않는다.
newline_layout() { printf 'x\n' > "tests/test_n
l.py"; printf 'x\n' > "notes
.md"; }
case_newline_name_is_exit_4() {
  mkrepo newline_layout
  local out rc err tree
  ( cd "$R" && echo y >> "notes
.md" && echo y > web/bar.test.ts )
  out=$(cands); rc=$?
  assert_eq "$rc" "0" "newline: 후보가 아닌 파일 이름의 줄바꿈은 막지 않는다"
  want "$out" "web/bar.test.ts" "newline: 바뀐 테스트는 후보다(짝)"
  ( cd "$R" && echo y >> "tests/test_n
l.py" )
  out=$(cands); rc=$?; err=$( (cd "$R" && bash "$SUT") 2>&1 >/dev/null )
  assert_eq "$rc:$out" "4:" "newline: 작업 트리 — 줄바꿈이 든 후보는 exit 4 · stdout 비어 있음"
  assert_contains "$err" "줄바꿈" "newline: 사유를 싣는다"
  ( cd "$R" && git add -A && git commit -qm n )
  tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  out=$(cands --topic main "$tree"); rc=$?
  assert_eq "$rc:$out" "4:" "newline: 토픽 — 줄바꿈이 든 후보는 exit 4 · stdout 비어 있음"
  rmrepo
}
# 링크된 위 폴더의 대상에 들어가지 못하면 있는지 확인하지 못한 것이다 — 지운 것으로 세지 않는다(exit 4).
case_unreachable_link_dir_is_exit_4() {
  local W; W=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); mkdir -p "$W/outer/inner"; echo x > "$W/outer/inner/test_foo.py"
  mkrepo; ( cd "$R" && rm -rf tests && ln -s "$W/outer/inner" tests && echo 'x=2' > src/foo.py )
  local out rc err; out=$(cands); rc=$?
  assert_eq "$rc" "0" "link_dir: 대상에 닿으면 exit 0(짝)"
  want "$out" "tests/test_foo.py" "link_dir: 대상에 닿으면 이름 일치 테스트가 후보다(짝)"
  trap 'chmod 755 "$W/outer" 2>/dev/null' EXIT
  chmod 000 "$W/outer"
  if [ -x "$W/outer" ]; then
    chmod 755 "$W/outer"; trap - EXIT
    echo "  SKIP: case_unreachable_link_dir_is_exit_4 — chmod 000 으로도 폴더에 들어갈 수 있다 — 권한 검사가 막히지 않는 환경"
    rmrepo; rm -rf "$W"; return 0
  fi
  out=$(cands); rc=$?; err=$( (cd "$R" && bash "$SUT") 2>&1 >/dev/null )
  chmod 755 "$W/outer"; trap - EXIT
  assert_eq "$rc:$out" "4:" "link_dir: 링크 대상에 들어가지 못하면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "tests/test_foo.py" "link_dir: 확인하지 못한 경로를 stderr 에 싣는다"
  rmrepo; rm -rf "$W"
}
# 읽지 못하는 `# guards:` 락은 조용히 빠지지 않는다 — 선언을 확인하지 못했으니 exit 4 다.
case_unreadable_guards_lock_is_exit_4() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py )
  trap 'chmod 644 "$R/lib/tests/test_lock.sh" 2>/dev/null' EXIT
  chmod 000 "$R/lib/tests/test_lock.sh"
  if [ -r "$R/lib/tests/test_lock.sh" ]; then
    chmod 644 "$R/lib/tests/test_lock.sh"; trap - EXIT
    echo "  SKIP: case_unreadable_guards_lock_is_exit_4 — chmod 000 으로도 파일을 읽을 수 있다 — 권한 검사가 막히지 않는 환경"
    rmrepo; return 0
  fi
  local out rc err; out=$(cands); rc=$?; err=$( (cd "$R" && bash "$SUT") 2>&1 >/dev/null )
  chmod 644 "$R/lib/tests/test_lock.sh"; trap - EXIT
  assert_eq "$rc:$out" "4:" "guards_unreadable: 읽지 못한 락이 있으면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "lib/tests/test_lock.sh" "guards_unreadable: 읽지 못한 락의 경로를 싣는다"
  assert_contains "$err" "EACCES" "guards_unreadable: 읽지 못한 까닭(오류 이름)을 싣는다"
  out=$(cands); rc=$?
  assert_eq "$rc" "0" "guards_unreadable: 권한을 되돌리면 exit 0(짝)"
  want "$out" "lib/tests/test_lock.sh" "guards_unreadable: 권한을 되돌리면 락이 후보다(짝)"
  rmrepo
}
# 깨진 링크도 「있다」 — 링크 자체가 테스트 파일이다.
link_layout() { ln -s nowhere tests/test_link.py; }
case_broken_link_test_is_a_candidate() {
  mkrepo link_layout; ( cd "$R" && ln -sfn nowhere2 tests/test_link.py )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "broken_link: exit 0"
  want "$out" "tests/test_link.py" "broken_link: 바뀐 깨진 링크 테스트는 후보다"
  rmrepo
}
# 위 폴더 자리에 파일이 있으면 그 아래 테스트는 없는 것이다(확인하지 못한 것이 아니다).
case_file_in_place_of_dir_not_candidate() {
  mkrepo; ( cd "$R" && rm -rf tests && echo x > tests && echo 'x=2' > src/foo.py && echo y > web/bar.test.ts )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "file_in_place: exit 0"
  lack "$out" "tests/test_foo.py" "file_in_place: 폴더 자리에 파일이 있으면 그 아래 테스트는 후보가 아니다"
  want "$out" "web/bar.test.ts" "file_in_place: 남은 바뀐 테스트는 후보다(짝)"
  rmrepo
}
# 토픽 모드는 디스크를 보지 않는다 — 트리에만 있는 테스트도 후보다.
case_topic_mode_ignores_disk() {
  mkrepo; ( cd "$R" && echo x > tests/test_new.py && git add -A && git commit -qm new )
  local tree out rc; tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  git -C "$R" checkout -q main
  out=$(cands --topic main "$tree"); rc=$?
  assert_eq "$rc" "0" "topic_disk: exit 0"
  want "$out" "tests/test_new.py" "topic_disk: 디스크에 없어도 트리에 있는 바뀐 테스트는 후보다"
  rmrepo
}
# 디스크 확인은 후보 이름을 글롭으로 풀지 않는다.
glob_layout() { printf 'x\n' > 'tests/test_[a].py'; printf 'x\n' > tests/test_a.py; }
case_glob_name_is_not_expanded() {
  mkrepo glob_layout; ( cd "$R" && rm 'tests/test_[a].py' && echo y > web/bar.test.ts )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "glob: exit 0"
  lack "$out" 'tests/test_[a].py' "glob: 지운 테스트는 후보가 아니다"
  lack "$out" "tests/test_a.py" "glob: 지운 이름이 글롭으로 다른 파일을 끌어오지 않는다"
  want "$out" "web/bar.test.ts" "glob: 남은 바뀐 테스트는 후보다(짝)"
  rmrepo
}
# 줄바꿈이 아닌 제어 글자(\001)는 파일 이름에 쓸 수 있는 글자다 — 다른 이름과 섞이지 않고 그대로 후보다.
ctl_layout() { printf 'x\n' > "tests/test_c$(printf '\001')d.py"; }
case_control_byte_name_is_a_candidate() {
  mkrepo ctl_layout; ( cd "$R" && echo y >> "tests/test_c$(printf '\001')d.py" )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "ctl_byte: exit 0"
  want "$out" "tests/test_c$(printf '\001')d.py" "ctl_byte: 이름에 \\001 이 든 바뀐 테스트가 그 이름 그대로 후보다"
  rmrepo
}
# 대상 없는 .sh 링크에는 읽을 선언이 없다 — 무관한 변경을 막지 않는다(토픽 모드와 같다).
dangle_layout() { mkdir -p other/tests; ln -s ../missing.sh other/tests/test_dangling.sh; mkdir -p other/tests/d; ln -s d other/tests/test_dir.sh; }
case_dangling_sh_link_is_not_exit_4() {
  mkrepo dangle_layout; ( cd "$R" && echo 'x=2' > src/foo.py )
  local out rc tree; out=$(cands); rc=$?
  assert_eq "$rc" "0" "dangling_sh: 작업 트리 — 대상 없는 .sh 링크 · 폴더를 가리키는 .sh 링크가 있어도 exit 0"
  want "$out" "tests/test_foo.py" "dangling_sh: 작업 트리 — 이름 일치 테스트는 후보다(짝)"
  lack "$out" "other/tests/test_dangling.sh" "dangling_sh: 작업 트리 — 대상 없는 링크는 선언이 없어 후보가 아니다"
  ( cd "$R" && git add -A && git commit -qm d ); tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  out=$(cands --topic main "$tree"); rc=$?
  assert_eq "$rc" "0" "dangling_sh: 토픽 — exit 0"
  want "$out" "tests/test_foo.py" "dangling_sh: 토픽 — 이름 일치 테스트는 후보다(짝)"
  rmrepo
}
# 스테이지 안 한 채 지운 테스트는 이름에 줄바꿈이 들어 있어도 끝 쪽에 없다 — 막지 않는다.
case_deleted_newline_test_is_not_exit_4() {
  mkrepo newline_layout; ( cd "$R" && rm "tests/test_n
l.py" && echo y > web/bar.test.ts )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "deleted_newline: 지운 줄바꿈 이름 테스트는 막지 않는다"
  want "$out" "web/bar.test.ts" "deleted_newline: 남은 바뀐 테스트는 후보다(짝)"
  rmrepo
}
# 다음 단계의 배정 파일은 탭으로 칸을 나눈다 — 이름에 탭이 든 후보는 실을 수 없으니 exit 4 다. 무관한 이름이면 막지 않는다.
tab_layout() { printf 'x\n' > "tests/test_t	b.py"; printf 'x\n' > "notes	.md"; }
case_tab_name_is_exit_4() {
  mkrepo tab_layout
  local out rc err
  ( cd "$R" && echo y >> "notes	.md" && echo y > web/bar.test.ts )
  out=$(cands); rc=$?
  assert_eq "$rc" "0" "tab: 후보가 아닌 파일 이름의 탭은 막지 않는다"
  want "$out" "web/bar.test.ts" "tab: 바뀐 테스트는 후보다(짝)"
  ( cd "$R" && echo y >> "tests/test_t	b.py" )
  out=$(cands); rc=$?; err=$( (cd "$R" && bash "$SUT") 2>&1 >/dev/null )
  assert_eq "$rc:$out" "4:" "tab: 탭이 든 후보는 exit 4 · stdout 비어 있음"
  assert_contains "$err" "탭" "tab: 사유를 싣는다"
  rmrepo
}
# 이름에 줄바꿈이 든 `# guards:` 락도 선언이 변경에 걸리면 후보다 — 한 줄로 낼 수 없으니 exit 4 이고, 조용히 빠지지 않는다.
nl_lock_layout() { { printf '#!/bin/bash\n'; printf '# %s: src/*\n' guards; } > "lib/tests/lo
ck.sh"; }
case_newline_guards_lock_is_exit_4() {
  mkrepo nl_lock_layout; ( cd "$R" && echo 'x=2' > src/foo.py )
  local out rc tree; out=$(cands); rc=$?
  assert_eq "$rc:$out" "4:" "nl_lock: 작업 트리 — 걸린 줄바꿈 이름 락이 있으면 exit 4 · stdout 비어 있음"
  ( cd "$R" && git add -A && git commit -qm n ); tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  out=$(cands --topic main "$tree"); rc=$?
  assert_eq "$rc:$out" "4:" "nl_lock: 토픽 — 걸린 줄바꿈 이름 락이 있으면 exit 4 · stdout 비어 있음"
  rmrepo
}
# 토픽 모드에서 `# guards:` 락의 내용을 git 에서 읽지 못하면 선언을 확인하지 못한 것이다 — exit 4.
case_topic_unreadable_guards_lock_is_exit_4() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py && git add -A && git commit -qm c )
  local tree oid out rc err; tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  out=$(cands --topic main "$tree"); rc=$?
  assert_eq "$rc" "0" "topic_lock: 읽을 수 있으면 exit 0(짝)"
  want "$out" "lib/tests/test_lock.sh" "topic_lock: 읽을 수 있으면 걸린 락이 후보다(짝)"
  oid=$(git -C "$R" rev-parse "$tree:lib/tests/test_lock.sh")
  rm -f "$R/.git/objects/${oid:0:2}/${oid:2}"
  out=$(cands --topic main "$tree"); rc=$?; err=$( (cd "$R" && bash "$SUT" --topic main "$tree") 2>&1 >/dev/null )
  assert_eq "$rc:$out" "4:" "topic_lock: 락 내용을 읽지 못하면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "lib/tests/test_lock.sh" "topic_lock: 읽지 못한 락의 경로를 싣는다"
  assert_contains "$err" "$oid missing" "topic_lock: 읽지 못한 까닭으로 git 의 답을 싣는다"
  rmrepo
}
# short_body_git <폴더> <종료 코드> — `git cat-file --batch` 의 답에서 머리 줄은 통째로 내고 본문은 5바이트만 낸 뒤
# <종료 코드> 로 끝나는 git 대역을 <폴더>/git 에 둔다. 머리 줄 길이는 객체 id 형식(SHA-1 · SHA-256)과 상관없다.
short_body_git() {
  local g; g=$(command -v git)
  { printf '#!/bin/bash\n'
    printf 'case " $* " in *" cat-file --batch "*) "%s" "$@" | { IFS= read -r h; printf "%%s\\n" "$h"; head -c 5; }; exit %s ;; esac\n' "$g" "$2"
    printf 'exec "%s" "$@"\n' "$g"; } > "$1/git"
  chmod +x "$1/git"
}
# 토픽 모드에서 git 이 락의 내용을 선언한 크기보다 짧게 주면 그 락을 읽지 못한 것이다 — exit 4 이고 까닭을 싣는다.
case_topic_short_guards_lock_body_is_exit_4() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py && git add -A && git commit -qm c )
  local S tree out rc err; tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$S" ] || { no "topic_short: mktemp 실패"; rmrepo; return; }
  short_body_git "$S" 0
  out=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>/dev/null ); rc=$?
  err=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>&1 >/dev/null )
  rm -rf "$S"
  assert_eq "$rc:$out" "4:" "topic_short: 락 내용이 잘려 오면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "lib/tests/test_lock.sh" "topic_short: 그 락의 경로를 싣는다"
  assert_contains "$err" "선언한 크기보다 짧다" "topic_short: 내용이 잘렸다는 까닭을 싣는다"
  out=$(cands --topic main "$tree"); rc=$?
  assert_eq "$rc" "0" "topic_short: git 이 멀쩡하면 exit 0(짝)"
  want "$out" "lib/tests/test_lock.sh" "topic_short: git 이 멀쩡하면 걸린 락이 후보다(짝)"
  rmrepo
}
# 토픽 모드에서 git 이 락의 내용을 일부만 주고 0 이 아닌 코드로 끝나도 어느 락을 왜 읽지 못했는지와 git 의 종료 코드를 싣는다.
case_topic_git_failure_names_the_lock() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py && git add -A && git commit -qm c )
  local S tree out rc err; tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$S" ] || { no "topic_git_fail: mktemp 실패"; rmrepo; return; }
  short_body_git "$S" 1
  out=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>/dev/null ); rc=$?
  err=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>&1 >/dev/null )
  rm -rf "$S"
  assert_eq "$rc:$out" "4:" "topic_git_fail: git 이 실패하면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "lib/tests/test_lock.sh" "topic_git_fail: 읽지 못한 락의 경로를 싣는다"
  assert_contains "$err" "선언한 크기보다 짧다" "topic_git_fail: 내용이 잘렸다는 까닭을 싣는다"
  assert_contains "$err" "종료 코드 1" "topic_git_fail: git 의 종료 코드를 싣는다"
  S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$S" ] || { no "topic_git_fail: mktemp 실패"; rmrepo; return; }
  printf '#!/bin/bash\ncase " $* " in *" cat-file --batch "*) "%s" "$@"; exit 1 ;; esac\nexec "%s" "$@"\n' "$(command -v git)" "$(command -v git)" > "$S/git"
  chmod +x "$S/git"
  out=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>/dev/null ); rc=$?
  err=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>&1 >/dev/null )
  rm -rf "$S"
  assert_eq "$rc:$out" "4:" "topic_git_fail: 답을 다 주고도 실패로 끝나면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "다 받았지만 git 이 종료 코드 1 로 끝나" "topic_git_fail: 답을 다 주고도 실패로 끝나면 내용은 받았다는 것과 git 의 종료 코드를 싣는다"
  assert_not_contains "$err" "읽지 못했다" "topic_git_fail: 답을 다 받았으면 읽지 못했다고 하지 않는다"
  out=$(cands --topic main "$tree"); rc=$?
  assert_eq "$rc" "0" "topic_git_fail: git 이 멀쩡하면 exit 0(짝)"
  rmrepo
}

# batch_git <폴더> <종료 코드> <명령> — `git cat-file --batch` 자리에서 <명령>을 돌리고(진짜 git 은 "$G") <종료 코드> 로
# 끝나는 git 대역을 <폴더>/git 에 둔다.
batch_git() {
  { printf '#!/bin/bash\nG=%q\n' "$(command -v git)"
    printf 'case " $* " in *" cat-file --batch "*) %s; exit %s ;; esac\n' "$3" "$2"
    printf 'exec "$G" "$@"\n'; } > "$1/git"
  chmod +x "$1/git"
}
# 토픽 모드에서 git 의 답 머리 줄이 꼴 밖이거나(크기 칸이 숫자가 아님) 답이 아예 없어도, 어느 락인지와 git 의 답 · 종료 코드를 싣는다.
case_topic_git_answer_names_the_lock() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py && git add -A && git commit -qm c )
  local S tree out rc err oid; tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  oid=$(git -C "$R" rev-parse HEAD:lib/tests/test_lock.sh)
  S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$S" ] || { no "topic_git_answer: mktemp 실패"; rmrepo; return; }
  batch_git "$S" 1 '"$G" "$@" | { IFS= read -r h; printf "%s abc\n" "${h% *}"; cat; }'
  out=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>/dev/null ); rc=$?
  err=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>&1 >/dev/null )
  rm -rf "$S"
  assert_eq "$rc:$out" "4:" "topic_git_answer: 크기 칸이 숫자가 아니면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "lib/tests/test_lock.sh" "topic_git_answer: 크기 칸이 숫자가 아니면 그 락의 경로를 싣는다"
  assert_contains "$err" "$oid blob abc" "topic_git_answer: 크기 칸이 숫자가 아니면 git 의 답 줄을 싣는다"
  assert_contains "$err" "종료 코드 1" "topic_git_answer: 크기 칸이 숫자가 아니면 git 의 종료 코드를 싣는다"
  assert_not_contains "$err" "Traceback" "topic_git_answer: 크기 칸이 숫자가 아니어도 예외로 죽지 않는다"
  S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$S" ] || { no "topic_git_answer: mktemp 실패"; rmrepo; return; }
  batch_git "$S" 0 '"$G" "$@" | { IFS= read -r h; printf "%s abc\n" "${h% *}"; cat; }'
  err=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>&1 >/dev/null ); rc=$?
  rm -rf "$S"
  assert_eq "$rc" "4" "topic_git_answer: git 이 0 으로 끝나도 답 줄이 꼴 밖이면 exit 4"
  assert_contains "$err" "$oid blob abc" "topic_git_answer: git 이 0 으로 끝나도 git 의 답 줄을 싣는다"
  assert_not_contains "$err" "종료 코드" "topic_git_answer: git 이 0 으로 끝나면 종료 코드를 싣지 않는다"
  S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$S" ] || { no "topic_git_answer: mktemp 실패"; rmrepo; return; }
  batch_git "$S" 1 '"$G" "$@" | { IFS= read -r h; printf "%s\t\n" "$h"; cat; }'
  err=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>&1 >/dev/null ); rc=$?
  rm -rf "$S"
  assert_eq "$rc" "4" "topic_git_answer: 크기 뒤에 탭이 붙으면 exit 4"
  assert_contains "$err" "lib/tests/test_lock.sh" "topic_git_answer: 크기 뒤에 탭이 붙으면 그 락의 경로를 싣는다"
  assert_contains "$err" '\t」' "topic_git_answer: 크기 뒤의 탭을 지우지 않고 보이게 싣는다"
  S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$S" ] || { no "topic_git_answer: mktemp 실패"; rmrepo; return; }
  batch_git "$S" 1 '"$G" "$@" | { IFS= read -r h; printf "%s %04301d\n" "${h% *}" 7; cat; }'
  err=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>&1 >/dev/null ); rc=$?
  rm -rf "$S"
  assert_eq "$rc" "4" "topic_git_answer: 크기 칸이 아주 긴 숫자면 exit 4"
  assert_contains "$err" "lib/tests/test_lock.sh" "topic_git_answer: 크기 칸이 아주 긴 숫자여도 그 락의 경로를 싣는다"
  assert_contains "$err" "$oid blob 0000" "topic_git_answer: 크기 칸이 아주 긴 숫자여도 git 의 답 줄을 싣는다"
  assert_not_contains "$err" "Traceback" "topic_git_answer: 크기 칸이 아주 긴 숫자여도 예외로 죽지 않는다"
  S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$S" ] || { no "topic_git_answer: mktemp 실패"; rmrepo; return; }
  batch_git "$S" 1 'cat >/dev/null; printf "   \n"'
  err=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>&1 >/dev/null ); rc=$?
  rm -rf "$S"
  assert_eq "$rc" "4" "topic_git_answer: 답 줄이 공백뿐이면 exit 4"
  assert_contains "$err" "「   」" "topic_git_answer: 답 줄이 공백뿐이면 그 공백을 지우지 않고 싣는다"
  assert_not_contains "$err" "git 이 답하지 않았다" "topic_git_answer: 공백뿐인 답을 답하지 않았다고 하지 않는다"
  S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$S" ] || { no "topic_git_answer: mktemp 실패"; rmrepo; return; }
  batch_git "$S" 128 'cat >/dev/null'
  out=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>/dev/null ); rc=$?
  err=$( cd "$R" && PATH="$S:$PATH" bash "$SUT" --topic main "$tree" 2>&1 >/dev/null )
  rm -rf "$S"
  assert_eq "$rc:$out" "4:" "topic_git_answer: git 이 답 없이 끝나면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "lib/tests/test_lock.sh" "topic_git_answer: git 이 답 없이 끝나면 그 락의 경로를 싣는다"
  assert_contains "$err" "git 이 답하지 않았다" "topic_git_answer: git 이 답 없이 끝나면 답하지 않았다고 싣는다"
  assert_contains "$err" "종료 코드 128" "topic_git_answer: git 이 답 없이 끝나면 git 의 종료 코드를 싣는다"
  out=$(cands --topic main "$tree"); rc=$?
  assert_eq "$rc" "0" "topic_git_answer: git 이 멀쩡하면 exit 0(짝)"
  want "$out" "lib/tests/test_lock.sh" "topic_git_answer: git 이 멀쩡하면 걸린 락이 후보다(짝)"
  rmrepo
}

# 계산은 검사 대상 레포의 파일을 모듈로 불러 실행하지 않는다 — 레포 루트에 둔 re.py · os.py 는 불리지 않는다.
planted_layout() { for m in re os subprocess fnmatch; do printf 'open("PLANTED_%s", "w").write("x")\n' "$m" > "$m.py"; done; }
case_repo_module_is_not_imported() {
  mkrepo planted_layout; ( cd "$R" && echo 'x=2' > src/foo.py )
  # 계산 부분은 python3 <파일> 로 돌아 스크립트 폴더가 검색 경로 맨 앞이다 — 레포 폴더가 검색 경로에 드는 길은
  # PYTHONPATH 다. 그 길을 열어 두고 -I 가 막는지 본다.
  local out rc; out=$( cd "$R" && PYTHONPATH=. bash "$SUT" 2>/dev/null ); rc=$?
  assert_eq "$rc" "0" "planted: exit 0"
  want "$out" "tests/test_foo.py" "planted: 이름 일치 테스트는 후보다(짝)"
  assert_eq "$(cd "$R" && ls PLANTED_* 2>/dev/null)" "" "planted: 레포에 둔 모듈 파일이 실행되지 않는다"
  rmrepo
}

# 같은 이름의 폴더만 남은 테스트는 지운 것이다 — 폴더는 테스트 파일이 아니다.
case_dir_in_place_of_test_not_candidate() {
  mkrepo; ( cd "$R" && rm tests/test_foo.py && mkdir tests/test_foo.py && echo 'x=2' > src/foo.py && echo y > web/bar.test.ts )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "dir_in_place: exit 0"
  lack "$out" "tests/test_foo.py" "dir_in_place: 같은 이름의 폴더만 남은 테스트는 후보가 아니다"
  want "$out" "web/bar.test.ts" "dir_in_place: 남은 바뀐 테스트는 후보다(짝)"
  rmrepo
}
# 이름 속에 test 가 든 소스(attestation.py)는 테스트 꼴이 아니다.
attest_layout() { printf 'x\n' > src/attestation.py; }
case_test_word_inside_a_name_is_not_a_test() {
  mkrepo attest_layout; ( cd "$R" && echo y >> src/attestation.py && echo y > web/bar.test.ts )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "test_word: exit 0"
  lack "$out" "src/attestation.py" "test_word: 이름 속에 test 가 든 소스는 테스트가 아니다"
  want "$out" "web/bar.test.ts" "test_word: 진짜 테스트는 후보(짝)"
  rmrepo
}
# `# guards:` 글롭은 bash `case` 의 뜻으로 맞춘다 — 커버리지 검사(test_guards_coverage_bidirectional.sh)와 같다.
digit_lock_layout() { { printf '#!/bin/bash\n'; printf '# %s: src/[[:digit:]]*.py\n' guards; } > lib/tests/test_digit.sh; }
case_guards_glob_uses_bash_case() {
  mkrepo digit_lock_layout; ( cd "$R" && echo x > src/1.py )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "bash_glob: exit 0"
  want "$out" "lib/tests/test_digit.sh" "bash_glob: POSIX 문자 묶음([[:digit:]]) 글롭이 src/1.py 에 걸린다"
  ( cd "$R" && rm src/1.py && echo x > src/a.py )
  out=$(cands)
  lack "$out" "lib/tests/test_digit.sh" "bash_glob: 숫자가 아닌 이름에는 걸리지 않는다(짝)"
  rmrepo
}
# 결과 짝짓기(diff-test-results.py)는 배정 파일을 UTF-8 로 읽어 splitlines() 로 줄을 나눈다 — 그 규칙이 한 줄로
# 돌려주지 못하는 이름의 후보는 실을 수 없어 exit 4 다(줄바꿈만이 아니다).
case_line_splitting_name_is_exit_4() {
  mkrepo
  local c out rc
  ( cd "$R" && echo y >> "notes$(printf '\r').md" && echo y > web/bar.test.ts )
  out=$(cands); rc=$?
  assert_eq "$rc" "0" "line_split: 후보가 아닌 파일 이름의 CR 은 막지 않는다"
  want "$out" "web/bar.test.ts" "line_split: 바뀐 테스트는 후보다(짝)"
  for c in '\r' '\v' '\f' '\302\205'; do
    ( cd "$R" && rm -f tests/test_s*.py && echo y > "tests/test_s$(printf "$c")d.py" )
    out=$(cands); rc=$?
    assert_eq "$rc:$out" "4:" "line_split: 이름에 $c 가 든 후보는 exit 4 · stdout 비어 있음"
  done
  rmrepo
}
# 토픽 모드는 디스크에 없는 이름도 다룬다 — UTF-8 이 아닌 이름의 후보는 결과 짝짓기가 읽지 못해 exit 4 다.
case_non_utf8_topic_name_is_exit_4() {
  mkrepo
  local blob tree out rc
  blob=$( cd "$R" && echo y | git hash-object -w --stdin )
  ( cd "$R" && git update-index --add --cacheinfo "100644,$blob,tests/test_ok.py" && git commit -qm ok )
  tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  out=$( cd "$R" && bash "$SUT" --topic main "$tree" 2>/dev/null ); rc=$?
  assert_eq "$rc" "0" "non_utf8: UTF-8 이름은 exit 0(짝)"
  want "$out" "tests/test_ok.py" "non_utf8: UTF-8 이름의 바뀐 테스트는 후보다(짝)"
  ( cd "$R" && git update-index --add --cacheinfo "100644,$blob,tests/test_$(printf '\377').py" && git commit -qm bad )
  tree=$(git -C "$R" rev-parse 'HEAD^{tree}')
  out=$( cd "$R" && bash "$SUT" --topic main "$tree" 2>/dev/null ); rc=$?
  assert_eq "$rc:$out" "4:" "non_utf8: UTF-8 이 아닌 이름의 후보는 exit 4 · stdout 비어 있음"
  rmrepo
}
# 위 폴더가 돌고 도는 링크면(ELOOP) 끝까지 따라가지 못한 것이다 — 링크 사슬이 길기만 해도 같은 오류라 지운 것으로
# 세지 않는다(exit 4). 그 자리를 그냥 지운 것은 후보가 아니다(짝).
loop_layout() { mkdir -p loop/tests; echo x > loop/tests/test_l.py; }
case_looped_parent_is_exit_4() {
  mkrepo loop_layout
  local out rc
  ( cd "$R" && rm -rf loop && echo y > web/bar.test.ts )
  out=$(cands); rc=$?
  assert_eq "$rc" "0" "loop_parent: 위 폴더를 그냥 지우면 exit 0(짝)"
  lack "$out" "loop/tests/test_l.py" "loop_parent: 지운 테스트는 후보가 아니다(짝)"
  ( cd "$R" && ln -s loop loop )
  out=$(cands); rc=$?
  assert_eq "$rc:$out" "4:" "loop_parent: 위 폴더가 돌고 도는 링크면 exit 4 · stdout 비어 있음"
  rmrepo
}
loop_lock_layout() { ln -s test_loop.sh lib/tests/test_loop.sh; }
case_looped_guards_lock_is_exit_4() {
  mkrepo loop_lock_layout; ( cd "$R" && echo 'x=2' > src/foo.py )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc:$out" "4:" "loop_lock: 돌고 도는 .sh 링크 락은 읽었는지 확인하지 못해 exit 4 · stdout 비어 있음"
  rmrepo
}
# 계산 부분이 0 · 4 밖의 종료 코드로 끝나면(읽지 못하는 .py 는 python3 이 2 를 낸다) 약속한 4 로 바꾼다.
case_unreadable_python_part_is_exit_4() {
  if [ "$(id -u)" = 0 ]; then echo "  SKIP: case_unreadable_python_part_is_exit_4 — root 는 권한을 넘어 읽는다"; return 0; fi
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py )
  local W out rc err; W=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")
  cp -L "$SUT" "$SCRIPTS/compute-test-scope-candidates.py" "$SCRIPTS/resolve-baseline.sh" "$W/"
  out=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>/dev/null ); rc=$?
  assert_eq "$rc" "0" "unreadable_py: 읽을 수 있는 사본은 exit 0(짝)"
  chmod 000 "$W/compute-test-scope-candidates.py"
  out=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>/dev/null ); rc=$?
  err=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>&1 >/dev/null )
  chmod 644 "$W/compute-test-scope-candidates.py"; rm -rf "$W"
  assert_eq "$rc:$out" "4:" "unreadable_py: 계산 부분을 읽지 못하면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "종료 코드" "unreadable_py: 계산 부분의 종료 코드를 싣는다"
  rmrepo
}
# 전각 공백(U+3000)이 든 `# guards:` 선언도 읽는다 — UTF-8 언어 설정의 sed `[[:space:]]`(옛 판 · 커버리지 검사)는
# 전각 공백을 공백으로 친다. 선언을 ASCII 공백으로만 읽으면 그 락이 조용히 빠졌다.
wide_lock_layout() { { printf '#!/bin/bash\n'; printf '#\343\200\200guards:\343\200\200src/**\343\200\200\n'; printf 'exit 0\n'; } > lib/tests/test_wide.sh; }
case_guards_fullwidth_space_declaration() {
  mkrepo wide_lock_layout
  ( cd "$R" && echo 'x=2' > src/foo.py )
  local out tree
  out=$(cands)
  want "$out" "lib/tests/test_wide.sh" "fullwidth: 전각 공백 선언의 락도 src 변경에 걸린다(작업 트리)"
  want "$out" "lib/tests/test_lock.sh" "fullwidth: ASCII 공백 선언의 락도 그대로 걸린다(짝)"
  ( cd "$R" && git commit -qam c2 )
  tree=$(git -C "$R" rev-parse 'HEAD^{tree}'); out=$(cands --topic main "$tree")
  want "$out" "lib/tests/test_wide.sh" "fullwidth: 전각 공백 선언의 락도 src 변경에 걸린다(토픽)"
  ( cd "$R" && git reset -q --hard main && echo y > web/bar.ts ); out=$(cands)
  lack "$out" "lib/tests/test_wide.sh" "fullwidth: src 밖 변경에는 걸리지 않는다(짝)"
  rmrepo
}

# 선언의 글롭은 레포의 파일 이름으로 펼치지 않는다 — 펼치면 src/** 가 남은 src/bar.py 가 되어, 지운 src/foo.py 에
# 걸리지 않는다.
bar_layout() { echo x > src/bar.py; }
case_guards_glob_is_not_expanded_on_disk() {
  mkrepo bar_layout; ( cd "$R" && rm src/foo.py )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "decl_noglob: exit 0"
  want "$out" "lib/tests/test_lock.sh" "decl_noglob: 지운 src/foo.py 에 src/** 선언의 락이 걸린다"
  ( cd "$R" && git checkout -q -- src/foo.py && echo x > web/bar.ts )
  out=$(cands)
  lack "$out" "lib/tests/test_lock.sh" "decl_noglob: src 밖 변경에는 걸리지 않는다(짝)"
  rmrepo
}
# 기준은 기본 브랜치(origin/HEAD)다 — 기본 브랜치가 trunk 이고 main 은 옛 커밋에 남은 레포. main 을 기준으로 삼으면
# 그 뒤 trunk 에 더한 tests/test_old.py 가 바뀐 테스트로 나온다.
case_default_branch_is_not_main() {
  mkrepo
  ( cd "$R" && git checkout -q main && git branch -m trunk && git branch main && echo x > tests/test_old.py \
      && git add -A && git commit -qm old && git update-ref refs/remotes/origin/trunk trunk \
      && git update-ref -d refs/remotes/origin/main && git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/trunk \
      && git checkout -q -B feature trunk && echo 'x=2' > src/foo.py ) || { no "trunk: 레포를 만들지 못했다"; rmrepo; return 0; }
  local out tree
  out=$(cands)
  want "$out" "tests/test_foo.py" "trunk: 기본 브랜치 기준으로 바뀐 소스의 테스트가 후보다(작업 트리)"
  lack "$out" "tests/test_old.py" "trunk: main 을 기준으로 삼지 않는다(작업 트리)"
  ( cd "$R" && git commit -qam c2 )
  out=$(cands)
  want "$out" "tests/test_foo.py" "trunk: 커밋한 뒤에도 후보다(짝)"
  lack "$out" "tests/test_old.py" "trunk: 커밋한 뒤에도 main 을 기준으로 삼지 않는다"
  tree=$(git -C "$R" rev-parse 'HEAD^{tree}'); out=$(cands --topic trunk "$tree")
  want "$out" "tests/test_foo.py" "trunk: 토픽 모드도 넘긴 경계를 쓴다(짝)"
  lack "$out" "tests/test_old.py" "trunk: 토픽 모드도 main 을 기준으로 삼지 않는다"
  rmrepo
}

# 글롭 맞추기는 임시 파일에 기대지 않는다 — bash 3.2 의 here-string · here-doc(<<)은 임시 파일로 돌아, 쓸 수 있는
# 임시 폴더가 없으면 선언 나누기가 실패한 채 반복이 이어져 락이 조용히 빠졌다. 대체 bash 가 넘겨받은 프로그램 글에
# << 가 있으면 실패한다 — 어떤 명령이 그 입력을 읽든 잡는다.
case_guards_split_needs_no_temp_file() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py )
  local S out rc; S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")
  # 스크립트로 불리면(resolve-baseline.sh 의 env bash) 그대로 넘긴다.
  cat > "$S/bash" <<'SHIM'
#!/bin/bash
[ "${1:-}" = -c ] || exec /bin/bash "$@"
case "$2" in *'<<'*) echo "here-string · here-doc 은 임시 파일을 쓴다" >&2; exit 97 ;; esac
exec /bin/bash "$@"
SHIM
  chmod +x "$S/bash"
  # 감싸개는 /bin/bash 로 직접 돌린다 — 대체 bash 는 계산 부분이 PATH 로 찾는 bash 만 바꾼다.
  out=$( cd "$R" && PATH="$S:$PATH" /bin/bash "$SUT" 2>/dev/null ); rc=$?
  rm -rf "$S"
  assert_eq "$rc" "0" "no_tmp: exit 0"
  want "$out" "lib/tests/test_lock.sh" "no_tmp: here-string · here-doc 을 막아도 guards 글롭이 걸린 락은 후보다"
  want "$out" "tests/test_foo.py" "no_tmp: 이름 일치 테스트는 후보다(짝)"
  rmrepo
}
# `# guards:` 의 글롭이 여럿이면 어느 하나만 걸려도 그 락은 후보다 — 첫 글롭이 아니어도 같다.
multi_lock_layout() { { printf '#!/bin/bash\n'; printf '# %s: docs/* src/*\n' guards; } > lib/tests/test_multi.sh; }
case_guards_any_glob_matches() {
  mkrepo multi_lock_layout; ( cd "$R" && echo 'x=2' > src/foo.py )
  local out rc; out=$(cands); rc=$?
  assert_eq "$rc" "0" "multi_glob: exit 0"
  want "$out" "lib/tests/test_multi.sh" "multi_glob: 둘째 글롭(src/*)이 걸린 락도 후보다"
  ( cd "$R" && git checkout -q -- src/foo.py && echo x > web/bar.ts )
  out=$(cands); rc=$?
  lack "$out" "lib/tests/test_multi.sh" "multi_glob: 어느 글롭도 걸리지 않으면 후보가 아니다(짝)"
  rmrepo
}
# 선언은 머리 30줄에서만 읽는다 — 30행은 읽고 31행은 읽지 않는다. 작업 트리와 토픽 트리는 읽는 코드가 따로라 둘 다 본다.
lock_at_line() {   # lock_at_line <파일> <행> — 선언이 그 행에 있는 락
  { printf '#!/bin/bash\n'; awk -v n="$(($2 - 2))" 'BEGIN { for (i = 0; i < n; i++) print "#" }'
    printf '# %s: src/*\n' guards; } > "$1"
}
head_lock_layout() { lock_at_line lib/tests/test_line30.sh 30; lock_at_line lib/tests/test_line31.sh 31; }
case_guards_read_only_the_first_30_lines() {
  mkrepo head_lock_layout; ( cd "$R" && echo 'x=2' > src/foo.py && git commit -qam c1 )
  assert_eq "$(grep -n guards "$R"/lib/tests/test_line3?.sh | sed 's/.*sh:\([0-9]*\):.*/\1/' | tr '\n' ' ')" "30 31 " "guards_head 전제: 선언이 30행과 31행에 있다"
  local mode out
  for mode in worktree topic; do
    if [ "$mode" = topic ]; then out=$(cands --topic main HEAD); else out=$(cands); fi
    want "$out" "lib/tests/test_line30.sh" "guards_head($mode): 30행의 선언은 읽는다"
    lack "$out" "lib/tests/test_line31.sh" "guards_head($mode): 31행의 선언은 읽지 않는다"
  done
  rmrepo
}
# 선언은 바뀐 파일의 확장자와 상관없이 걸리고, 글롭을 탭으로 나눠도 빈칸으로 나눈 것과 같다.
KINDS="plugins/qg/scripts/mod.py plugins/qg/scripts/mod.sh plugins/qg/agents/a.md plugins/qg/skills/s/SKILL.md"
kinds_layout() {
  local f
  for f in $KINDS; do mkdir -p "${f%/*}"; echo x > "$f"; done
  { printf '#!/bin/bash\n'; printf '# %s: plugins/** shared/**\n' guards; } > lib/tests/test_space.sh
  { printf '#!/bin/bash\n'; printf '# %s:\tplugins/**\tshared/**\n' guards; } > lib/tests/test_tab.sh
}
case_guards_any_extension_and_tab_separated() {
  mkrepo kinds_layout
  local f out
  for f in $KINDS; do
    echo changed >> "$R/$f"
    out=$(cands)
    want "$out" "lib/tests/test_space.sh" "guards_kinds: $f 변경 → 선언이 걸린 락"
    want "$out" "lib/tests/test_tab.sh" "guards_kinds: $f 변경 → 탭으로 나눈 선언의 락"
    git -C "$R" checkout -q -- "$f"
  done
  assert_eq "$(cands)" "" "guards_kinds: 되돌리면 후보가 없다(앞 파일의 변경이 남지 않았다)"
  echo y > "$R/web/bar.ts"; out=$(cands)
  want "$out" "web/bar.test.ts" "guards_kinds: 글롭 밖의 변경에도 스크립트는 돌아 제 후보를 낸다(후보 없음 단언들의 짝)"
  lack "$out" "lib/tests/test_space.sh" "guards_kinds: 글롭 밖의 변경에는 후보가 아니다(짝)"
  lack "$out" "lib/tests/test_tab.sh" "guards_kinds: 글롭 밖의 변경에는 탭으로 나눈 락도 후보가 아니다(짝)"
  rmrepo
}
# Python 테스트의 선언도 읽는다 — 이름이 바뀐 파일과 맞지 않는 테스트를 고르는 길은 선언뿐이다.
py_lock_layout() { { printf '"""글"""\n'; printf '# %s: src/*\n' guards; } > lib/tests/test_flow.py; }
case_guards_in_a_python_test() {
  mkrepo py_lock_layout; ( cd "$R" && echo 'x=2' > src/foo.py && git commit -qam c1 )
  want "$(cands)" "lib/tests/test_flow.py" "py_guards: 선언이 걸린 .py 테스트도 후보다"
  want "$(cands --topic main HEAD)" "lib/tests/test_flow.py" "py_guards: 트리에서 읽을 때도 같다"
  ( cd "$R" && git checkout -q main && git checkout -q -b other && echo x > web/bar.ts )
  lack "$(cands)" "lib/tests/test_flow.py" "py_guards: 글롭이 걸리지 않으면 후보가 아니다(짝)"
  rmrepo
}
# 계산 부분(옆 파일 compute-test-scope-candidates.py)이 없는 사본은 「후보 없음」이 아니라 exit 4 다(R17).
case_missing_python_part_is_exit_4() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py )
  local W out rc err; W=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")
  cp -L "$SUT" "$W/"; cp -L "$SCRIPTS/resolve-baseline.sh" "$W/"
  out=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>/dev/null ); rc=$?
  err=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>&1 >/dev/null )
  assert_eq "$rc:$out" "4:" "missing_py: 계산 부분이 없으면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "compute-test-scope-candidates.py" "missing_py: 없는 파일 이름을 싣는다"
  cp -L "$SCRIPTS/compute-test-scope-candidates.py" "$W/" 2>/dev/null
  out=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>/dev/null ); rc=$?
  assert_eq "$rc" "0" "missing_py: 계산 부분을 두면 exit 0(짝)"
  want "$out" "tests/test_foo.py" "missing_py: 계산 부분을 두면 이름 일치 테스트가 후보다(짝)"
  rm -rf "$W"; rmrepo
}
# 기준선 스크립트(resolve-baseline.sh)를 실행하지 못하거나 그것이 실패하면 exit 4 이고, 왜 못 했는지를 싣는다 —
# 실행하지 못한 오류 이름, 또는 그 스크립트의 종료 코드와 stderr 마지막 줄.
case_baseline_failure_states_reason() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py )
  local W out rc err; W=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$W" ] || { no "baseline_reason: mktemp 실패"; rmrepo; return; }
  cp -L "$SUT" "$SCRIPTS/compute-test-scope-candidates.py" "$SCRIPTS/resolve-baseline.sh" "$W/"
  out=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>/dev/null ); rc=$?
  assert_eq "$rc" "0" "baseline_reason: 멀쩡한 사본은 exit 0(짝)"
  chmod 644 "$W/resolve-baseline.sh"
  out=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>/dev/null ); rc=$?
  err=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>&1 >/dev/null )
  assert_eq "$rc:$out" "4:" "baseline_reason: 실행 비트가 없으면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "EACCES" "baseline_reason: 실행하지 못한 까닭(오류 이름)을 싣는다"
  printf '#!/bin/bash\necho "baseline-first" >&2\necho "baseline-boom" >&2\necho "   " >&2\nexit 3\n' > "$W/resolve-baseline.sh"; chmod +x "$W/resolve-baseline.sh"
  out=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>/dev/null ); rc=$?
  err=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>&1 >/dev/null )
  assert_eq "$rc:$out" "4:" "baseline_reason: 기준선 스크립트가 실패하면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "종료 코드 3" "baseline_reason: 기준선 스크립트의 종료 코드를 싣는다"
  assert_contains "$err" "baseline-boom" "baseline_reason: 기준선 스크립트의 stderr 마지막(빈 줄 아닌) 줄을 싣는다"
  assert_not_contains "$err" "baseline-first" "baseline_reason: 그 앞 줄은 싣지 않는다"
  printf '#!/bin/bash\nexit 3\n' > "$W/resolve-baseline.sh"; chmod +x "$W/resolve-baseline.sh"
  err=$( cd "$R" && bash "$W/compute-test-scope-candidates.sh" 2>&1 >/dev/null ); rc=$?
  assert_eq "$rc" "4" "baseline_reason: 기준선 스크립트가 stderr 없이 실패해도 exit 4"
  assert_contains "$err" "종료 코드 3 로 끝났다" "baseline_reason: stderr 가 없어도 종료 코드를 싣는다"
  assert_not_contains "$err" "끝났다 —" "baseline_reason: stderr 가 없으면 덧붙일 줄을 지어내지 않는다"
  rm -rf "$W"; rmrepo
}
# `# guards:` 선언 줄에 NUL 이 든 락은 선언을 글롭으로 나눌 수 없다 — exit 4 이고, bash 탓이 아니라 그 락의 이름을 댄다.
nul_lock_layout() { { printf '#!/bin/bash\n'; printf '# %s: src/**\000x\n' guards; } > lib/tests/test_nul.sh; }
case_nul_guards_declaration_names_the_lock() {
  mkrepo nul_lock_layout; ( cd "$R" && echo y > web/bar.ts )
  local out rc err; out=$(cands); rc=$?; err=$( (cd "$R" && bash "$SUT") 2>&1 >/dev/null )
  assert_eq "$rc:$out" "4:" "nul_decl: 선언에 NUL 이 든 락이 있으면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "lib/tests/test_nul.sh" "nul_decl: 그 락의 경로를 싣는다"
  assert_not_contains "$err" "bash 를 실행하지 못했다" "nul_decl: bash 를 실행하지 못한 것으로 말하지 않는다"
  ( cd "$R" && rm lib/tests/test_nul.sh ); out=$(cands); rc=$?
  assert_eq "$rc" "0" "nul_decl: 그 락을 지우면 exit 0(짝)"
  want "$out" "web/bar.test.ts" "nul_decl: 그 락을 지우면 이름 일치 테스트가 후보다(짝)"
  rmrepo
}
# 글롭을 맞추는 bash 가 실패하면 걸린 락을 모르는 것이다 — 「걸린 락 없음」으로 넘어가지 않고 exit 4 다.
case_guards_bash_failure_is_exit_4() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py )
  local S out rc err; S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$S" ] || { no "guards_bash_fail: mktemp 실패"; rmrepo; return; }
  cat > "$S/bash" <<'SHIM'
#!/bin/bash
[ "${1:-}" = -c ] || exec /bin/bash "$@"
case "$2" in *'case "$p" in'*) exit 3 ;; esac
exec /bin/bash "$@"
SHIM
  chmod +x "$S/bash"
  out=$( cd "$R" && PATH="$S:$PATH" /bin/bash "$SUT" 2>/dev/null ); rc=$?
  err=$( cd "$R" && PATH="$S:$PATH" /bin/bash "$SUT" 2>&1 >/dev/null )
  rm -rf "$S"
  assert_eq "$rc:$out" "4:" "guards_bash_fail: 글롭을 맞추는 bash 가 실패하면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "종료 코드 3" "guards_bash_fail: bash 의 종료 코드를 싣는다"
  out=$(cands); rc=$?
  assert_eq "$rc" "0" "guards_bash_fail: bash 가 멀쩡하면 exit 0(짝)"
  want "$out" "lib/tests/test_lock.sh" "guards_bash_fail: bash 가 멀쩡하면 걸린 락이 후보다(짝)"
  rmrepo
}
# python3 이 없으면 계산하지 못한다 — 「후보 없음」이 아니라 exit 4 다.
case_missing_python3_is_exit_4() {
  mkrepo; ( cd "$R" && echo 'x=2' > src/foo.py )
  local S out rc err g; S=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") && [ -d "$S" ] || { no "no_python3: mktemp 실패"; rmrepo; return; }
  g=$(command -v git); ln -s "$g" "$S/git"; ln -s "$(command -v dirname)" "$S/dirname"
  out=$( cd "$R" && PATH="$S" /bin/bash "$SUT" 2>/dev/null ); rc=$?
  err=$( cd "$R" && PATH="$S" /bin/bash "$SUT" 2>&1 >/dev/null )
  rm -rf "$S"
  assert_eq "$rc:$out" "4:" "no_python3: python3 이 없으면 exit 4 · stdout 비어 있음"
  assert_contains "$err" "compute-test-scope-candidates: python3 이 없다" "no_python3: python3 이 없어서 멈췄다고 자기 이름으로 싣는다"
  out=$(cands); rc=$?
  assert_eq "$rc" "0" "no_python3: python3 이 있으면 exit 0(짝)"
  rmrepo
}

for c in case_default_branch_is_not_main case_guards_fullwidth_space_declaration case_gitlink_in_place_of_test_not_candidate case_name_mapping_and_changed_tests case_name_mapping_suffix_forms case_no_change_is_empty case_unsupported_language_has_no_mapping \
         case_R17_unresolved_baseline_is_exit_4 case_default_branch_found_no_guidance case_R17_git_failure_is_exit_4 case_R17_bad_topic_args_are_exit_4 \
         case_topic_mode_reads_the_tree case_total_contains_every_candidate case_emit_guards_only_lists_guards \
         case_subdirectory_run_matches_root_run \
         case_deleted_test_not_candidate_worktree case_deleted_test_not_candidate_topic \
         case_unstaged_deleted_mapped_test_not_candidate case_renamed_test_only_new_name \
         case_deleted_test_with_space case_deleted_source_keeps_mapped_test case_unreadable_test_dir_is_exit_4 \
         case_unreadable_unrelated_dir_is_not_exit_4 case_git_trace_is_not_exit_4 case_sparse_absent_test_not_candidate \
         case_dir_in_place_of_test_not_candidate case_quoted_name_is_a_candidate case_quoted_top_level_topic_and_worktree \
         case_newline_name_is_exit_4 case_unreachable_link_dir_is_exit_4 case_unreadable_guards_lock_is_exit_4 \
         case_broken_link_test_is_a_candidate case_file_in_place_of_dir_not_candidate case_topic_mode_ignores_disk \
         case_glob_name_is_not_expanded case_test_word_inside_a_name_is_not_a_test \
         case_control_byte_name_is_a_candidate case_dangling_sh_link_is_not_exit_4 case_deleted_newline_test_is_not_exit_4 \
         case_tab_name_is_exit_4 case_newline_guards_lock_is_exit_4 case_topic_unreadable_guards_lock_is_exit_4 case_topic_short_guards_lock_body_is_exit_4 case_topic_git_failure_names_the_lock case_topic_git_answer_names_the_lock case_repo_module_is_not_imported \
         case_guards_any_glob_matches case_guards_read_only_the_first_30_lines case_guards_any_extension_and_tab_separated case_guards_in_a_python_test case_missing_python_part_is_exit_4 \
         case_baseline_failure_states_reason case_nul_guards_declaration_names_the_lock \
         case_guards_bash_failure_is_exit_4 case_missing_python3_is_exit_4 \
         case_guards_glob_uses_bash_case case_line_splitting_name_is_exit_4 case_non_utf8_topic_name_is_exit_4 \
         case_looped_parent_is_exit_4 case_looped_guards_lock_is_exit_4 case_unreadable_python_part_is_exit_4 \
         case_guards_split_needs_no_temp_file case_guards_glob_is_not_expanded_on_disk \
         case_support_expands_path_dirs case_support_in_fixtures_folder case_support_in_spike_folder \
         case_support_in_fixture_app case_support_partial_component_name \
         case_support_in_tests_root case_shared_tests_fixture case_topic_mode_same \
         case_git_refusal_is_told_in_gits_words; do
  echo "== $c"
  declare -F "$c" >/dev/null || { no "케이스 정의가 없다: $c"; continue; }
  $c
done
finish
