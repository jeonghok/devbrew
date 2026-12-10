#!/usr/bin/env bash
# test_check_review_scope.sh — coverage for scripts/check-review-scope.sh
# (design v2.7.0 §5.2, AC1–AC4). Each case isolates a throwaway git repo under
# mktemp so the live repo's working tree is untouched (fail-closed).

set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
SCRIPT="$PLUGIN_ROOT/scripts/check-review-scope.sh"

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"
REPO=""

# field <key> <output-text> → prints the value after "<key>: "

# Build a repo with a 'main' base branch + a 'feature' branch 1 commit ahead.
# origin/HEAD → origin/main (= main 의 tip) — 기준선은 origin/HEAD 하나다.
# Sets global REPO and leaves CWD inside it (on feature, clean tree).
mk_repo_feature_ahead() {
  REPO=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") || exit 1; cd "$REPO" || exit 1   # fail-closed: never run git in caller's repo
  git init -q
  git config user.email t@t.test; git config user.name tester
  git checkout -q -b main
  echo base > a.txt; git add a.txt; git commit -qm base
  git update-ref refs/remotes/origin/main main
  git symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
  git checkout -q -b feature
  echo work >> a.txt; git commit -qam work
}

# AC1: branch ahead → changes_exist yes, branch_ahead_count=1, base=main, degraded=no
case_changes_exist_branch_ahead() {
  mk_repo_feature_ahead
  local out; out=$(bash "$SCRIPT")
  if [[ "$(field changes_exist "$out")" == "yes" \
     && "$(field branch_ahead_count "$out")" == "1" \
     && "$(field base "$out")" == "main" \
     && "$(field degraded "$out")" == "no" ]]; then
    ok "branch ahead → changes_exist=yes (ahead=1, base=main, degraded=no)"
  else
    no "branch ahead (got: $out)"
  fi
  cd / && rm -rf "$REPO"
}

# AC1: on base, clean tree → changes_exist no (genuine no-op)
case_changes_exist_none() {
  mk_repo_feature_ahead
  git checkout -q main
  local out; out=$(bash "$SCRIPT")
  if [[ "$(field changes_exist "$out")" == "no" \
     && "$(field branch_ahead_count "$out")" == "0" \
     && "$(field worktree_dirty "$out")" == "no" \
     && "$(field degraded "$out")" == "no" ]]; then
    ok "on base, clean tree → changes_exist=no (genuine no-op)"
  else
    no "no changes (got: $out)"
  fi
  cd / && rm -rf "$REPO"
}

# AC3 (NG4): a .gitignore'd build artifact must NOT trip changes_exist.
case_ng4_ignored_not_counted() {
  mk_repo_feature_ahead
  git checkout -q main
  echo 'build/' > .gitignore; git add .gitignore; git commit -qm gitignore
  git update-ref refs/remotes/origin/main main   # 기본 브랜치에 들어간 커밋
  mkdir -p build; echo obj > build/x.o   # ignored, untracked
  local out; out=$(bash "$SCRIPT")
  if [[ "$(field changes_exist "$out")" == "no" \
     && "$(field worktree_dirty "$out")" == "no" \
     && "$(field branch_ahead_count "$out")" == "0" ]]; then
    ok "gitignored artifact → changes_exist=no (NG4 --exclude-standard)"
  else
    no "ng4 ignored (got: $out)"
  fi
  cd / && rm -rf "$REPO"
}

# AC3 (NG4): a non-ignored untracked file → worktree_dirty + changes_exist yes.
case_ng4_untracked_counted() {
  mk_repo_feature_ahead
  git checkout -q main
  echo new > newfile.txt   # non-ignored, untracked
  local out; out=$(bash "$SCRIPT")
  if [[ "$(field worktree_dirty "$out")" == "yes" \
     && "$(field changes_exist "$out")" == "yes" ]]; then
    ok "non-ignored untracked → worktree_dirty=yes, changes_exist=yes (NG4)"
  else
    no "ng4 untracked (got: $out)"
  fi
  cd / && rm -rf "$REPO"
}

# AC2 (F2 regression): origin/main exists but there is NO local main — the
# fresh-clone / CI-checkout / worktree topology. base must resolve to a git-usable
# ref (origin/main) so merge-base succeeds and the signal does NOT fail-open to
# degraded in a common setup. A correct branch_ahead_count (>0) + degraded=no
# proves the internal merge_base resolved (merge_base is no longer emitted in v2.7.0).
case_f2_origin_head_no_local_main() {
  local remote; remote=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") || exit 1; git init -q --bare "$remote"
  mk_repo_feature_ahead
  git remote add origin "$remote"
  git push -q origin main
  git push -q origin feature
  git fetch -q origin main feature 2>/dev/null || true  # ensure refs/remotes/origin/* exist
  git remote set-head origin main
  git branch -D main >/dev/null 2>&1   # only origin/main remains (no local main)
  local out rc; out=$(bash "$SCRIPT"); rc=$?
  if [[ "$(field base "$out")" == "main" \
     && "$(field changes_exist "$out")" == "yes" \
     && "$(field branch_ahead_count "$out")" == "1" \
     && "$(field degraded "$out")" == "no" \
     && "$rc" -eq 0 ]]; then
    ok "origin/main but NO local main → changes_exist=yes (not degraded fail-open)"
  else
    no "F2 no-local-main fail-open (rc=$rc got: $out)"
  fi
  cd / && rm -rf "$REPO" "$remote"
}

# AC4: detached HEAD → degraded + exit 0 (fail-open)
case_degraded_detached() {
  mk_repo_feature_ahead
  git checkout -q --detach
  local out rc; out=$(bash "$SCRIPT"); rc=$?
  if [[ "$(field degraded "$out")" == "yes" && "$(field changes_exist "$out")" == "no" && "$rc" -eq 0 ]]; then
    ok "detached HEAD → degraded + exit 0 (fail-open)"
  else
    no "degraded detached (rc=$rc got: $out)"
  fi
  cd / && rm -rf "$REPO"
}

# AC4: no main/master base branch + no remote → degraded + exit 0
case_degraded_no_base() {
  REPO=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") || exit 1; cd "$REPO" || exit 1   # fail-closed
  git init -q; git config user.email t@t.test; git config user.name tester
  git checkout -q -b weirdname
  echo x > a.txt; git add a.txt; git commit -qm x
  local out rc; out=$(bash "$SCRIPT"); rc=$?
  if [[ "$(field degraded "$out")" == "yes" && "$rc" -eq 0 \
     && "$(field degraded_reason "$out")" == "no-default-branch" ]]; then
    ok "no main/master base → degraded + exit 0 · degraded_reason: no-default-branch"
  else
    no "degraded no-base (rc=$rc got: $out)"
  fi
  cd / && rm -rf "$REPO"
}

# AC4: shallow clone → degraded + exit 0 (fail-open). A shallow checkout truncates
# history, so merge-base may resolve to a grafted boundary commit (a wrong count)
# instead of failing — the script must degrade on shallow REGARDLESS. The fixture's
# own `--is-shallow-repository == true` is asserted so this case cannot pass vacuously
# (e.g. if a future git silently full-clones the local path).
case_degraded_shallow() {
  local origin; origin=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") || exit 1
  ( cd "$origin" || exit 1
    git init -q; git config user.email t@t.test; git config user.name tester
    git checkout -q -b main
    echo base > a.txt; git add a.txt; git commit -qm base
    echo more >> a.txt; git commit -qam more ) || exit 1
  REPO=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX") || exit 1
  # file:// forces the transport that honors --depth (a plain local path may ignore it).
  git clone -q --depth 1 "file://$origin" "$REPO/clone" 2>/dev/null
  cd "$REPO/clone" || { cd / && rm -rf "$REPO" "$origin"; no "shallow clone setup"; return; }
  local out rc shallow; out=$(bash "$SCRIPT"); rc=$?
  shallow=$(git rev-parse --is-shallow-repository 2>/dev/null)
  if [[ "$(field degraded "$out")" == "yes" && "$rc" -eq 0 && "$shallow" == "true" ]]; then
    ok "shallow clone → degraded + exit 0 (fail-open, AC4)"
  else
    no "degraded shallow (rc=$rc shallow=$shallow got: $out)"
  fi
  cd / && rm -rf "$REPO" "$origin"
}

# C2 fail-open: a git DATA-query failure AFTER sanity/base resolution must degrade,
# not silently report a false "no changes" (a false-clean). Simulated with a `git`
# shim on PATH that passes the sanity/base/merge-base calls through to real git but
# fails every `git diff` — so the count/worktree queries error and must emit_degraded.
case_degraded_git_query_failure() {
  mk_repo_feature_ahead   # normal (non-shallow) repo, on feature 1 commit ahead of main
  local realgit; realgit=$(command -v git)
  local shim="$REPO/shim"; mkdir -p "$shim"
  cat > "$shim/git" <<EOF
#!/bin/sh
if [ "\$1" = "diff" ]; then exit 1; fi
exec "$realgit" "\$@"
EOF
  chmod +x "$shim/git"
  local out rc; out=$(PATH="$shim:$PATH" bash "$SCRIPT"); rc=$?
  if [[ "$(field degraded "$out")" == "yes" && "$rc" -eq 0 \
     && "$(field degraded_reason "$out")" == "git-query" ]]; then
    ok "git diff failure after sanity → degraded (fail-open, C2) · degraded_reason: git-query"
  else
    no "git-query fail-open (rc=$rc got: $out)"
  fi
  cd / && rm -rf "$REPO"
}

# read-only: working tree + git status unchanged before/after
case_read_only() {
  mk_repo_feature_ahead
  local before after
  before=$(git status --porcelain=v1; find . -type f | sort)
  bash "$SCRIPT" >/dev/null 2>&1
  after=$(git status --porcelain=v1; find . -type f | sort)
  if [[ "$before" == "$after" ]]; then
    ok "read-only: working tree + git status unchanged"
  else
    no "read-only violated (before != after)"
  fi
  cd / && rm -rf "$REPO"
}

# 형제 resolve-baseline.sh 를 못 돌리면 resolve-baseline-failed — 사유가 비지 않는다.
case_degraded_resolver_missing() {
  mk_repo_feature_ahead
  local lone="$REPO/.git/lone"; mkdir -p "$lone"; cp "$SCRIPT" "$lone/check-review-scope.sh"
  local out rc; out=$(bash "$lone/check-review-scope.sh" 2>/dev/null); rc=$?
  if [[ "$rc" -eq 0 && "$(field degraded "$out")" == "yes" \
     && "$(field degraded_reason "$out")" == "resolve-baseline-failed" ]]; then
    ok "resolve-baseline.sh 를 못 돌림 → degraded · degraded_reason: resolve-baseline-failed"
  else
    no "resolver missing (rc=$rc got: $out)"
  fi
  cd / && rm -rf "$REPO"
}

case_changes_exist_branch_ahead
case_degraded_resolver_missing
case_changes_exist_none
case_ng4_ignored_not_counted
case_ng4_untracked_counted
case_f2_origin_head_no_local_main
case_degraded_detached
case_degraded_no_base
case_degraded_shallow
case_degraded_git_query_failure
case_read_only
finish
