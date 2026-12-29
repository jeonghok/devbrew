#!/usr/bin/env bash
# guards: shared/worktree/*
# Unit tests for qg-worktree.sh — the subcommand surface and `remove`.
# (create-baseline · create-head 의 동작은 test_runtime_contract_invariance.sh 가 잰다.)
set -u

# test_guards_coverage_bidirectional.sh 가 읽는다 — 이 시험이 돌리는 두 스크립트를 낸다.
[ "${1:-}" = "--emit-scanned" ] && { printf '%s\n' shared/worktree/qg-worktree.sh shared/worktree/seal-worktree.sh; exit 0; }

PLUGIN_DIR="$(cd "$(dirname "$0")/.." && pwd)"
WT="$PLUGIN_DIR/scripts/qg-worktree.sh"

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

# 사용자 전역 git 설정이 시험에 섞이지 않고, 시험도 그것을 건드리지 않게 홈 · 전역 설정을 임시로 돌린다.
ISO_HOME=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")
[ -n "$ISO_HOME" ] && [ -d "$ISO_HOME" ] || { echo "임시 홈을 만들지 못했다" >&2; exit 1; }
trap 'rm -rf "$ISO_HOME"' EXIT
export HOME="$ISO_HOME" GIT_CONFIG_GLOBAL="$ISO_HOME/gitconfig" GIT_CONFIG_NOSYSTEM=1
: > "$GIT_CONFIG_GLOBAL"

new_repo() {   # 커밋 하나짜리 일회용 리포 — 경로를 낸다
  local r; r=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")
  [ -n "$r" ] && [ -d "$r" ] || { echo "mktemp 실패" >&2; exit 1; }
  (cd "$r" && git init -q -b main && git config user.email t@t && \
    git config user.name t && git commit -q --allow-empty -m init && \
    { [ "${1:-}" = ignore ] && printf '.claude/\n' > .gitignore && git add .gitignore && git commit -q -m ign; true; })
  printf '%s' "$r"
}

mk_repo() {   # 부모 셸에서 검사한다 — $(new_repo) 안의 exit 는 서브셸만 끝낸다
  REPO=$(new_repo "$@")
  [ -n "$REPO" ] && [ -d "$REPO" ] || { echo "임시 리포를 만들지 못했다" >&2; exit 1; }
}

# --- surface: branch 모드와 샌드박스 하위명령은 없다 (v10) ---
echo "[surface]"
mk_repo
for sub in sanitize validate-branch create create-sandbox mutation-guard; do
  err=$(cd "$REPO" && "$WT" "$sub" x y 2>&1 >/dev/null); rc=$?
  if [ "$rc" -eq 2 ] && printf '%s' "$err" | grep -q "unknown subcommand: $sub"; then
    ok "'$sub' 는 unknown subcommand 로 거부된다"
  else
    no "'$sub' 가 아직 동작한다 (rc=$rc err=$err)"
  fi
done
# 양의 짝 — 남는 하위명령은 그대로 동작한다
base_sha=$(cd "$REPO" && git rev-parse HEAD)
WTPATH=$(cd "$REPO" && "$WT" create-baseline "$base_sha" "surface1234567" 2>/dev/null)
[ -d "$WTPATH" ] && ok "create-baseline 은 그대로 동작한다" || no "create-baseline 이 깨졌다: '$WTPATH'"
rm -rf "$REPO"

# --- remove ---
echo "[remove]"
mk_repo
base_sha=$(cd "$REPO" && git rev-parse HEAD)
WTPATH=$(cd "$REPO" && "$WT" create-baseline "$base_sha" "remove-test12345" 2>/dev/null)
[ -d "$WTPATH" ] || { no "create-baseline precondition"; }

(cd "$REPO" && "$WT" remove "$WTPATH") \
  && [ ! -d "$WTPATH" ] && ok "remove deletes dir" \
  || no "remove failed or dir remains"

# Remove a nonexistent path → exit 0 (best-effort)
(cd "$REPO" && "$WT" remove "$REPO/.claude/worktrees/qg-base-missing1") \
  && ok "remove missing is noop" || no "remove missing errored"

# Refuse outside-namespace paths (safety)
(cd "$REPO" && "$WT" remove "/tmp" 2>/dev/null) \
  && no "removed outside namespace" || ok "outside namespace refused"

rm -rf "$REPO"

# --- 새 자리 · 자기 것만 지운다 (AC11 · AC12 · AC13 · AC15) ---
echo "[new_location]"
for mode in plain ignore; do
  mk_repo "$mode"; TOP=$(cd "$REPO" && pwd -P); sha=$(cd "$REPO" && git rev-parse HEAD)
  b=$(cd "$REPO" && "$WT" create-baseline "$sha" "newloc1234567" 2>/dev/null)
  (cd "$REPO" && git commit -q --allow-empty -m second); sha2=$(cd "$REPO" && git rev-parse HEAD)
  printf 'mode: range\nstatus: ok\nstart: %s\nend: %s\n' "$sha" "$sha2" > "$REPO/range.txt"
  h=$(cd "$REPO" && "$WT" create-head "$sha2" "newloc1234567" --range "$REPO/range.txt" 2>/dev/null)
  assert_eq "$h" "$TOP/.claude/worktrees/qg-head-newloc12" "[$mode] head 경로가 새 자리다"
  assert_eq "$b" "$TOP/.claude/worktrees/qg-base-newloc12" "[$mode] baseline 경로가 새 자리다"
  [ ! -e "$REPO/.claude/quality-gates/worktrees" ] && ok "[$mode] 옛 자리는 생기지 않는다" || no "[$mode] 옛 자리가 생겼다"
  # linked worktree 안에서 부르면 그 worktree 꼭대기 아래다
  (cd "$REPO" && git worktree add -q --detach "$REPO/lnk" "$sha")
  LTOP=$(cd "$REPO/lnk" && pwd -P)
  lb=$(cd "$REPO/lnk" && "$WT" create-baseline "$sha" "newloc1234567" 2>/dev/null)
  assert_eq "$lb" "$LTOP/.claude/worktrees/qg-base-newloc12" "[$mode] linked worktree 안이면 그 꼭대기 아래다"
  rm -rf "$REPO"
done

echo "[keep_others]"
for mode in plain ignore; do
  mk_repo "$mode"; TOP=$(cd "$REPO" && pwd -P); sha=$(cd "$REPO" && git rev-parse HEAD)
  mkdir -p "$REPO/.claude/worktrees"
  (cd "$REPO" && git worktree add -q -b feat-x "$REPO/.claude/worktrees/feat-x" "$sha" && \
    git worktree add -q --detach "$REPO/.claude/worktrees/other" "$sha")
  echo mine > "$REPO/.claude/worktrees/feat-x/untracked.txt"
  b=$(cd "$REPO" && "$WT" create-baseline "$sha" "keepoth1234567" 2>/dev/null)
  b2=$(cd "$REPO" && "$WT" create-baseline "$sha" "keepoth1234567" 2>/dev/null)
  [ -d "$b" ] && [ "$b" = "$b2" ] && ok "[$mode] 양성 대조: 자기 사본은 (다시) 생긴다" || no "[$mode] 자기 사본이 안 생겼다 ($b / $b2)"
  (cd "$REPO" && "$WT" remove "$b")
  [ ! -e "$b" ] && ok "[$mode] 양성 대조: 자기 사본은 지워진다" || no "[$mode] 자기 사본이 남았다"
  [ -f "$REPO/.claude/worktrees/feat-x/untracked.txt" ] && ok "[$mode] 브랜치를 쥔 남의 worktree 가 그대로다" || no "[$mode] feat-x 를 건드렸다"
  [ -d "$REPO/.claude/worktrees/other" ] && ok "[$mode] 이름이 다른 detached worktree 가 그대로다" || no "[$mode] other 를 지웠다"
  rm -rf "$REPO"
done

echo "[branch_holding_same_name_stops]"
mk_repo; TOP=$(cd "$REPO" && pwd -P); sha=$(cd "$REPO" && git rev-parse HEAD)
mkdir -p "$REPO/.claude/worktrees"
(cd "$REPO" && git worktree add -q -b mine "$REPO/.claude/worktrees/qg-base-brhold12" "$sha")
echo keep > "$REPO/.claude/worktrees/qg-base-brhold12/f"
(cd "$REPO" && "$WT" create-baseline "$sha" "brhold12" >/dev/null 2>&1); assert_eq "$?" "2" "브랜치를 쥔 같은 이름이면 만들기 rc 2"
(cd "$REPO" && "$WT" remove "$REPO/.claude/worktrees/qg-base-brhold12" >/dev/null 2>&1); assert_eq "$?" "2" "브랜치를 쥔 같은 이름이면 remove rc 2"
[ -f "$REPO/.claude/worktrees/qg-base-brhold12/f" ] && ok "그 worktree 가 그대로다" || no "브랜치를 쥔 worktree 를 지웠다"
rm -rf "$REPO"

# 목록을 읽지 못하는 git — `worktree list` 만 실패하고 나머지는 진짜 git 으로 넘긴다.
mk_list_fail_git() {   # → 그 git 이 든 폴더 경로
  local d real; d=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); real=$(command -v git)
  [ -n "$d" ] && [ -d "$d" ] && [ -n "$real" ] || { echo "가짜 git 을 만들지 못했다" >&2; exit 1; }
  printf '#!/bin/sh\nif [ "$1" = worktree ] && [ "$2" = list ]; then echo "fatal: 가짜 — 목록을 읽지 못함" >&2; exit 128; fi\nexec "%s" "$@"\n' "$real" > "$d/git"
  chmod +x "$d/git"
  printf '%s' "$d"
}
echo "[worktree_list_unreadable_stops]"
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
mkdir -p "$REPO/.claude/worktrees"
(cd "$REPO" && git worktree add -q -b mine2 "$REPO/.claude/worktrees/qg-base-wtlist12" "$sha")
echo keep > "$REPO/.claude/worktrees/qg-base-wtlist12/f"
SHIM_DIR=$(mk_list_fail_git)
err=$(cd "$REPO" && PATH="$SHIM_DIR:$PATH" "$WT" remove "$REPO/.claude/worktrees/qg-base-wtlist12" 2>&1 >/dev/null); rc=$?
assert_eq "$rc" "2" "등록된 worktree 목록을 읽지 못하면 remove 는 지우지 않고 rc 2"
assert_contains "$err" "등록된 worktree 목록을 읽지 못했다" "remove 가 목록을 읽지 못한 사유를 알린다"
err=$(cd "$REPO" && PATH="$SHIM_DIR:$PATH" "$WT" create-baseline "$sha" "wtlist12" 2>&1 >/dev/null); rc=$?
assert_eq "$rc" "2" "등록된 worktree 목록을 읽지 못하면 만들기도 앞 사본을 지우지 않고 rc 2"
assert_contains "$err" "등록된 worktree 목록을 읽지 못했다" "만들기가 목록을 읽지 못한 사유를 알린다"
[ -f "$REPO/.claude/worktrees/qg-base-wtlist12/f" ] && ok "목록을 읽지 못했을 때 그 worktree 가 그대로다" || no "목록을 읽지 못했는데 worktree 를 지웠다"
# 폴더가 없으면 등록이 남았는지 모른다 — 지웠다는 뜻의 rc 0 을 내지 않는다
err=$(cd "$REPO" && PATH="$SHIM_DIR:$PATH" "$WT" remove "$REPO/.claude/worktrees/qg-base-wtgone12" 2>&1 >/dev/null); rc=$?
assert_eq "$rc" "2" "폴더가 없고 목록도 읽지 못하면 remove rc 2"
assert_contains "$err" "가짜 — 목록을 읽지 못함" "git 이 낸 까닭을 옮긴다"
err=$(cd "$REPO" && PATH="$SHIM_DIR:$PATH" "$WT" create-baseline "$sha" "wtgone12" 2>&1); rc=$?
assert_eq "$rc:$(ls "$REPO/.claude/worktrees")" "2:qg-base-wtlist12" "만들기도 멈추고 아무것도 남기지 않는다"
rm -rf "$REPO" "$SHIM_DIR"

echo "[recover_same_name]"
mk_repo; TOP=$(cd "$REPO" && pwd -P); sha=$(cd "$REPO" && git rev-parse HEAD)
OUT=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); [ -n "$OUT" ] && [ -d "$OUT" ] || exit 1
echo precious > "$OUT/p.txt"
mkdir -p "$REPO/.claude/worktrees"
ln -s "$OUT" "$REPO/.claude/worktrees/qg-base-recov123"
w=$(cd "$REPO" && "$WT" create-baseline "$sha" "recov123" 2>/dev/null)
[ -f "$OUT/p.txt" ] && ok "링크만 지우고 밖의 폴더는 그대로다" || no "링크 대상 안을 지웠다"
[ -d "$w" ] && [ ! -L "$w" ] && ok "새 사본이 생겼다" || no "링크 자리에 새 사본이 없다"
(cd "$REPO" && "$WT" remove "$w")
ln -s "$OUT" "$REPO/.claude/worktrees/qg-head-recov123"
(cd "$REPO" && "$WT" remove "$REPO/.claude/worktrees/qg-head-recov123"); assert_eq "$?" "0" "remove 는 링크를 받아 링크만 지운다"
[ ! -L "$REPO/.claude/worktrees/qg-head-recov123" ] && [ -f "$OUT/p.txt" ] && ok "remove 뒤 링크만 사라지고 대상은 산다" || no "remove 가 링크 대상을 건드렸다"
# 등록이 풀린 같은 이름 폴더
mkdir -p "$REPO/.claude/worktrees/qg-base-recov123"; echo junk > "$REPO/.claude/worktrees/qg-base-recov123/junk"
w=$(cd "$REPO" && "$WT" create-baseline "$sha" "recov123" 2>/dev/null)
[ -d "$w" ] && [ ! -e "$w/junk" ] && ok "등록 풀린 같은 이름 폴더는 지우고 다시 만든다" || no "등록 풀린 폴더 복구 실패"
# 브랜치를 쥐지 않은 같은 이름 worktree
echo junk > "$w/junk2"
w2=$(cd "$REPO" && "$WT" create-baseline "$sha" "recov123" 2>/dev/null)
[ -d "$w2" ] && [ ! -e "$w2/junk2" ] && ok "브랜치 없는 같은 이름 worktree 는 지우고 다시 만든다" || no "detached 같은 이름 복구 실패"
rm -rf "$REPO" "$OUT"

echo "[link_to_registered_user_worktree]"
for kind in branch detached; do
  mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
  mkdir -p "$REPO/.claude/worktrees"
  if [ "$kind" = branch ]; then
    (cd "$REPO" && git worktree add -q -b userbr "$REPO/.claude/worktrees/userwt" "$sha")
  else
    (cd "$REPO" && git worktree add -q --detach "$REPO/.claude/worktrees/userwt" "$sha")
  fi
  echo mine > "$REPO/.claude/worktrees/userwt/mine.txt"
  ln -s "$REPO/.claude/worktrees/userwt" "$REPO/.claude/worktrees/qg-base-ulnk0123"
  w=$(cd "$REPO" && "$WT" create-baseline "$sha" "ulnk0123" 2>/dev/null); rc=$?
  [ "$rc" -eq 0 ] && [ -d "$w" ] && [ ! -L "$w" ] && ok "[$kind] 링크 자리에 새 사본이 생겼다" || no "[$kind] 링크 자리 rc=$rc"
  [ -f "$REPO/.claude/worktrees/userwt/mine.txt" ] && ok "[$kind] 만들기 뒤 사용자 worktree 파일이 그대로다" || no "[$kind] 만들기가 링크 대상 worktree 를 지웠다"
  (cd "$REPO" && git worktree list --porcelain | grep -q "^worktree .*/userwt$") && ok "[$kind] 사용자 worktree 등록이 그대로다" || no "[$kind] 사용자 worktree 등록이 풀렸다"
  [ "$kind" != branch ] || { (cd "$REPO" && git rev-parse --verify -q userbr >/dev/null) && ok "[branch] 브랜치가 그대로다" || no "[branch] 브랜치가 사라졌다"; }
  ln -s "$REPO/.claude/worktrees/userwt" "$REPO/.claude/worktrees/qg-head-ulnk0123"
  (cd "$REPO" && "$WT" remove "$REPO/.claude/worktrees/qg-head-ulnk0123" >/dev/null 2>&1); assert_eq "$?" "0" "[$kind] remove 는 링크를 받는다"
  [ ! -L "$REPO/.claude/worktrees/qg-head-ulnk0123" ] && ok "[$kind] remove 가 링크를 지웠다" || no "[$kind] 링크가 남았다"
  [ -f "$REPO/.claude/worktrees/userwt/mine.txt" ] && ok "[$kind] remove 뒤 사용자 worktree 파일이 그대로다" || no "[$kind] remove 가 링크 대상 worktree 를 지웠다"
  (cd "$REPO" && git worktree list --porcelain | grep -q "^worktree .*/userwt$") && ok "[$kind] remove 뒤 등록이 그대로다" || no "[$kind] remove 뒤 등록이 풀렸다"
  [ "$kind" != branch ] || { (cd "$REPO" && git rev-parse --verify -q userbr >/dev/null) && ok "[branch] remove 뒤 브랜치가 그대로다" || no "[branch] remove 뒤 브랜치가 사라졌다"; }
  rm -rf "$REPO"
done

echo "[escape_refused]"
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
OUT=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); [ -n "$OUT" ] && [ -d "$OUT" ] || exit 1
mkdir -p "$REPO/.claude"; ln -s "$OUT" "$REPO/.claude/worktrees"
(cd "$REPO" && "$WT" create-baseline "$sha" "escape12" >/dev/null 2>&1); assert_eq "$?" "2" ".claude/worktrees 가 밖을 가리키면 rc 2"
[ -z "$(ls -A "$OUT")" ] && ok "밖에 아무것도 만들지 않았다" || no "밖에 만들었다"
rm -rf "$REPO" "$OUT"

echo "[old_location_not_handled]"
mk_repo; TOP=$(cd "$REPO" && pwd -P); sha=$(cd "$REPO" && git rev-parse HEAD)
mkdir -p "$REPO/.claude/quality-gates/worktrees"
(cd "$REPO" && git worktree add -q --detach "$REPO/.claude/quality-gates/worktrees/base-oldloc12" "$sha" && \
  git worktree add -q --detach "$REPO/.claude/quality-gates/worktrees/base-zzzzzzzz" "$sha")
w=$(cd "$REPO" && "$WT" create-baseline "$sha" "oldloc1234" 2>/dev/null)
[ -d "$w" ] && ok "새 사본이 생겼다" || no "새 사본이 없다"
[ -d "$REPO/.claude/quality-gates/worktrees/base-oldloc12" ] && ok "만들기가 옛 자리의 같은 세션 사본을 지우지 않는다" || no "만들기가 옛 자리 사본을 지웠다"
[ -d "$REPO/.claude/quality-gates/worktrees/base-zzzzzzzz" ] && ok "옛 자리의 다른 세션 사본은 그대로다" || no "다른 세션의 옛 사본을 지웠다"
(cd "$REPO" && "$WT" remove "$REPO/.claude/quality-gates/worktrees/base-zzzzzzzz" >/dev/null 2>&1); assert_eq "$?" "2" "remove <옛 자리 경로> 는 거부한다"
[ -d "$REPO/.claude/quality-gates/worktrees/base-zzzzzzzz" ] && ok "remove 가 거부한 옛 자리 사본은 그대로다" || no "거부했는데 옛 자리 사본이 사라졌다"
rm -rf "$REPO"

echo "[remove_scope]"
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
mkdir -p "$REPO/.claude/worktrees"
(cd "$REPO" && git worktree add -q --detach "$REPO/.claude/worktrees/feat-x" "$sha")
for t in "$REPO/.claude/worktrees/feat-x" "$REPO/.claude/worktrees" "$REPO/.claude/worktrees/qg-base-x/.." \
         "$REPO/.claude/worktrees/qg-base-toolong12" "$REPO/.claude/worktrees/qg-other-abc" "$REPO/.claude/quality-gates/worktrees/feat-x" \
         "$REPO/.claude/worktrees/qg-base-" "$REPO/../qg-base-abc"; do
  (cd "$REPO" && "$WT" remove "$t" >/dev/null 2>&1); assert_eq "$?" "2" "범위 밖은 rc 2: ${t#$REPO}"
done
[ -d "$REPO/.claude/worktrees/feat-x" ] && ok "feat-x 가 그대로다" || no "feat-x 를 지웠다"
(cd "$REPO" && "$WT" remove "$REPO/.claude/worktrees/qg-base-missing1"); assert_eq "$?" "0" "없는 자기 이름은 rc 0"
rm -rf "$REPO"

echo "[own_paths]"
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
mkdir -p "$REPO/.claude/worktrees"
(cd "$REPO" && git worktree add -q --detach "$REPO/.claude/worktrees/qg-head-ownp1234" "$sha")
out=$(cd "$REPO" && "$WT" own-paths "ownp12345678"); assert_eq "$?" "0" "own-paths rc 0"
assert_eq "$out" ".claude/worktrees/qg-head-ownp1234" "등록된 사본 하나만 낸다"
(cd "$REPO" && "$WT" create-baseline "$sha" "ownp12345678" >/dev/null 2>&1)
out=$(cd "$REPO" && "$WT" own-paths "ownp12345678")
assert_eq "$out" ".claude/worktrees/qg-base-ownp1234
.claude/worktrees/qg-head-ownp1234" "사본 둘이면 두 줄"
mkdir -p "$REPO/.claude/worktrees/qg-base-unregis1"
out=$(cd "$REPO" && "$WT" own-paths "unregis1"); assert_eq "$out" "" "등록 안 된 폴더는 내지 않는다"
(cd "$REPO" && "$WT" remove "$REPO/.claude/worktrees/qg-base-ownp1234" && "$WT" remove "$REPO/.claude/worktrees/qg-head-ownp1234")
out=$(cd "$REPO" && "$WT" own-paths "ownp12345678"); assert_eq "$out" "" "지운 뒤 빈 출력"
(cd "$REPO" && "$WT" own-paths "a b" >/dev/null 2>&1); assert_eq "$?" "2" "나쁜 session id 는 rc 2"
(cd "$REPO" && "$WT" own-paths "" >/dev/null 2>&1); assert_eq "$?" "2" "빈 session id 는 rc 2"
(cd "$REPO" && "$WT" own-paths >/dev/null 2>&1); assert_eq "$?" "2" "인자 없으면 rc 2"
rm -rf "$REPO"

echo "[case_variant_branch_holder]"
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
mkdir -p "$REPO/.claude/worktrees"
(cd "$REPO" && git worktree add -q -b userbr "$REPO/.claude/worktrees/QG-Base-casev123" "$sha")
echo keep > "$REPO/.claude/worktrees/QG-Base-casev123/f"
if [ -d "$REPO/.claude/worktrees/qg-base-casev123" ]; then
  (cd "$REPO" && "$WT" remove "$REPO/.claude/worktrees/qg-base-casev123" >/dev/null 2>&1); assert_eq "$?" "2" "대소문자만 다른 브랜치 worktree 는 remove rc 2"
  (cd "$REPO" && "$WT" create-baseline "$sha" "casev123" >/dev/null 2>&1); assert_eq "$?" "2" "대소문자만 다른 브랜치 worktree 는 만들기 rc 2"
  [ -f "$REPO/.claude/worktrees/QG-Base-casev123/f" ] && ok "그 worktree 가 그대로다" || no "대소문자만 다른 사용자 worktree 를 지웠다"
else
  echo "  SKIP: case_variant_branch_holder — 대소문자를 구분하는 파일시스템이라 이 모양을 만들 수 없다"
fi
rm -rf "$REPO"

echo "[own_paths_branch_holder]"
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
mkdir -p "$REPO/.claude/worktrees"
(cd "$REPO" && git worktree add -q -b userbr2 "$REPO/.claude/worktrees/qg-base-ownbr123" "$sha")
out=$(cd "$REPO" && "$WT" own-paths "ownbr123"); assert_eq "$out" "" "브랜치를 쥔 같은 이름은 자기 사본으로 내지 않는다"
rm -rf "$REPO"
echo "[own_paths_case_variant_and_alias]"
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
mkdir -p "$REPO/.claude/worktrees"
(cd "$REPO" && git worktree add -q --detach "$REPO/.claude/worktrees/QG-Base-ownc1234" "$sha")
if [ -d "$REPO/.claude/worktrees/qg-base-ownc1234" ]; then
  out=$(cd "$REPO" && "$WT" own-paths "ownc1234"); assert_eq "$out" "" "대소문자만 다른 detached 사용자 worktree 는 own-paths 에 없다"
else
  echo "  SKIP: own_paths_case_variant — 대소문자를 구분하는 파일시스템이라 이 모양을 만들 수 없다"
fi
rm -rf "$REPO"
# 별칭 경로(링크 낀 경로)로 등록한 정확한 이름의 사본은 자기 것으로 센다
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
ALIAS_DIR=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); [ -n "$ALIAS_DIR" ] && [ -d "$ALIAS_DIR" ] || exit 1
ln -s "$REPO" "$ALIAS_DIR/alias"
mkdir -p "$REPO/.claude/worktrees"
(cd "$REPO" && git worktree add -q --detach "$ALIAS_DIR/alias/.claude/worktrees/qg-head-alias123" "$sha")
out=$(cd "$REPO" && "$WT" own-paths "alias123"); assert_eq "$out" ".claude/worktrees/qg-head-alias123" "별칭 경로로 등록한 정확한 이름의 사본도 낸다"
rm -rf "$REPO" "$ALIAS_DIR"

# --- codex 용 복사본 (AC4 · AC7) ---
echo "[create-codex]"
mk_repo
SEAL="$PLUGIN_DIR/scripts/seal-worktree.sh"
(
  cd "$REPO" || exit 1
  mkdir -p .codex pkg/.agents/skills/x sub/.Codex keep node_modules/m pkg/node_modules
  echo '# planted' > .codex/config.toml; echo planted > pkg/.agents/skills/x/SKILL.md
  echo '{}' > sub/.Codex/hooks.json; echo sample > keep/.env.sample; echo code > pkg/a.js
  printf 'node_modules/\n' > .gitignore
  git add -A && git commit -q -m planted
  echo S=1 > .env; echo S=2 > pkg/.env.local; mkdir -p pkg/.env.d/in; echo S=3 > pkg/.env.d/in/prod
  echo S=4 > .env.staged; echo S=5 > pkg/.ENV.Named; git add .env.staged; git add -N pkg/.ENV.Named   # 커밋하지 않고 index 에만 있다
  echo S=6 >> keep/.env.sample; git add keep/.env.sample
  echo m > node_modules/m/i.js; echo p > pkg/node_modules/p.js
) || no "codex 복사본 준비"
SEALED=$(cd "$REPO" && "$SEAL" seal abcdefgh1234)
before=$(cat "$REPO/.git/config")
C=$(cd "$REPO/pkg" && "$WT" create-codex "$SEALED" abcdefgh1234 0a1b2c3d)
assert_eq "$C" "$(cd "$REPO" && pwd -P)/.claude/worktrees/qg-codex-abcdefgh-0a1b2c3d" "이름에 세션과 실행이 있고 표준 출력은 경로 한 줄이다"
if [ -d "$C" ]; then
  for p in .codex pkg/.agents sub/.Codex .env pkg/.env.local pkg/.env.d/in/prod .env.staged pkg/.ENV.Named; do
    [ ! -e "$C/$p" ] && ok "$p 가 빠졌다" || no "$p 가 남았다"; done
  [ -d "$C/pkg" ] && [ ! -e "$C/pkg/.env.d" ] && ok "빼고 나서 빈 .env.d 폴더는 남지 않는다" || no "빈 .env.d 폴더가 남았다"
  [ -f "$C/keep/.env.sample" ] && ok "커밋된 .env.* 는 남는다" || no "커밋된 .env.* 가 빠졌다"
  assert_eq "$(git -C "$C" status --porcelain | grep -v node_modules)" "" "git 상태가 깨끗하다"
  assert_contains "$(git -C "$C" show HEAD:.codex/config.toml)" "planted" "뺀 파일도 git show 로 읽힌다"
  [ -L "$C/node_modules" ] && [ -L "$C/pkg/node_modules" ] && [ -f "$C/pkg/node_modules/p.js" ] \
    && ok "의존성 폴더는 링크다" || no "의존성 링크가 없다"
  # 앞 실행의 사본에 읽기 전용 폴더가 남아 있어도 같은 이름으로 다시 만든다. 사본 안의 링크가 가리키는 바깥 폴더는 그대로다
  mkdir -p "$C/ro/in"; : > "$C/ro/in/f"; ln -s "$REPO/node_modules/m" "$C/ro/ext"; chmod 500 "$C/ro/in" "$C/ro"
  chmod 500 "$REPO/node_modules/m"; perms=$(ls -ld "$REPO/node_modules/m")
  again=$(cd "$REPO" && "$WT" create-codex "$SEALED" abcdefgh1234 0a1b2c3d 2>"$ISO_HOME/err"); rc=$?
  assert_eq "$rc:$again" "0:$C" "읽기 전용 폴더가 든 사본이 남아 있어도 다시 만든다 ($(cat "$ISO_HOME/err"))"
  [ ! -e "$C/ro" ] && [ -f "$C/pkg/a.js" ] && ok "새 사본에 앞 사본의 폴더가 없다" || no "앞 사본의 폴더가 남았다"
  assert_eq "$(ls -ld "$REPO/node_modules/m"):$(cat "$REPO/node_modules/m/i.js")" "$perms:m" "사본의 링크가 가리키는 바깥 폴더는 권한과 내용이 그대로다"
  chmod 700 "$REPO/node_modules/m"; [ ! -d "$C/ro" ] || chmod -R u+rwx "$C/ro"
  C2=$(cd "$REPO" && "$WT" create-codex "$SEALED" abcdefgh1234 ffffffff)
  assert_eq "$(cd "$REPO" && "$WT" own-paths abcdefgh1234)" ".claude/worktrees/qg-codex-abcdefgh-0a1b2c3d
.claude/worktrees/qg-codex-abcdefgh-ffffffff" "own-paths 가 이 세션의 복사본을 한 줄씩 낸다"
  assert_eq "$(cd "$REPO" && "$WT" own-paths zzzzzzzz)" "" "다른 세션의 own-paths 에는 없다"
  # 테스트가 남긴 읽기 전용 폴더가 있거나 맨 위에 들어갈 수 없어도 지운다. 링크로 이은 원본 폴더의 권한은 그대로다
  mkdir -p "$C/ro/shut/in"; : > "$C/ro/shut/in/f"; ln -s "$REPO/node_modules/m" "$C/ro/ext"
  chmod 000 "$C/ro/shut/in"; chmod 500 "$C/ro/shut" "$C/ro"; chmod 600 "$C"
  chmod 500 "$REPO/node_modules/m" "$REPO/node_modules"; perms=$(ls -ld "$REPO/node_modules" "$REPO/node_modules/m")
  (cd "$REPO" && "$WT" remove "$C")
  assert_eq "$(ls -ld "$REPO/node_modules" "$REPO/node_modules/m")" "$perms" "이은 폴더의 권한을 바꾸지 않는다"
  chmod 700 "$REPO/node_modules" "$REPO/node_modules/m"
  [ ! -e "$C" ] && [ -f "$REPO/node_modules/m/i.js" ] && [ -f "$REPO/pkg/node_modules/p.js" ] \
    && ok "링크만 지워졌다" || no "복사본이 남았거나 원본이 지워졌다"
  # git 이 놓친 복사본 — rm -rf 갈래도 링크를 따라가지 않는다
  rm -f "$C2/.git"
  (cd "$REPO" && "$WT" remove "$C2" 2>/dev/null)
  [ ! -e "$C2" ] && [ -f "$REPO/node_modules/m/i.js" ] && [ -f "$REPO/pkg/node_modules/p.js" ] \
    && ok "rm -rf 갈래도 링크만 지운다" || no "rm -rf 갈래: 복사본이 남았거나 원본이 지워졌다"
  assert_eq "$(cat "$REPO/.git/config")" "$before" "치운 뒤 .git/config 가 처음과 같다"
else
  no "create-codex 가 복사본을 만들지 못했다"
fi
(cd "$REPO" && "$WT" remove "$REPO/.claude/worktrees/qg-codex-abcdefgh-XYZ" >/dev/null 2>&1)
assert_eq "$?" "2" "실행 id 꼴이 아니면 remove rc 2"

echo "[create-codex_odd_shapes]"
OUT=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); [ -n "$OUT" ] && [ -d "$OUT" ] || exit 1
mkdir "$OUT/.codex"; echo precious > "$OUT/.codex/x"
NL="줄
바꿈 폴더"
(
  cd "$REPO" || exit 1
  mkdir -p "$NL/.codex" file vendor deps
  echo x > "$NL/.codex/c d"; echo x > file/.codex; ln -s "$OUT" .agents; echo committed > vendor/v.go
  git add -A && git add -f vendor/v.go
  # 폴더 자리에 레포 밖을 가리키는 링크를 심는다 — 대소문자를 구분하지 않는 파일시스템에서는 링크가 이긴다
  blob=$(git hash-object -w vendor/v.go); lnk=$(printf '%s' "$OUT" | git hash-object -w --stdin)
  git update-index --add --cacheinfo "100644,$blob,Trap/.codex/x" --cacheinfo "120000,$lnk,trap"
  git commit -q -m odd
  printf 'vendor/\ndeps/\n.venv/\n' >> .gitignore
  echo S=3 > "$NL/.env.비밀"; echo d > deps/d.js; echo local > vendor/local.go
  mkdir -p .venv "$NL/.agents/node_modules"; echo v > .venv/v; echo n > "$NL/.agents/node_modules/n.js"
) || no "이상한 꼴 준비"
# 작업 폴더를 봉인하면 심은 링크가 빠지므로, 커밋의 트리에 추적되지 않던 파일만 얹은 커밋을 봉인의 메시지로 만든다
ODD=$(cd "$REPO" && export GIT_INDEX_FILE="$OUT/index" && git read-tree HEAD && git add -- "$NL/.env.비밀" && \
  git commit-tree "$(git write-tree)" -p HEAD -m "qg: sealed")
C=$(cd "$REPO" && "$WT" create-codex "$ODD" abcdefgh1234 0a1b2c3d --link deps); assert_eq "$?" "0" "이상한 꼴에서도 rc 0"
if [ -d "$C" ]; then
  for p in "$NL/.codex" "$NL/.env.비밀" "$NL/.agents" file/.codex; do
    [ -d "$C/${p%/*}" ] && [ ! -e "$C/$p" ] && ok "$p 가 빠졌다" || no "$p 가 남았거나 폴더가 없다"; done
  [ ! -L "$C/.agents" ] && ok "링크로 심은 .agents 도 빠졌다" || no ".agents 링크가 남았다"
  [ -f "$OUT/.codex/x" ] && ok "커밋이 심은 링크를 따라 레포 밖을 지우지 않는다" || no "레포 밖 파일을 지웠다"
  [ ! -L "$C/vendor" ] && [ -f "$C/vendor/v.go" ] && ok "커밋에 있는 vendor 는 링크로 덮지 않는다" || no "커밋된 vendor 를 덮었다"
  [ -f "$C/deps/d.js" ] && [ -f "$C/.venv/v" ] && ok "--link 폴더와 무시되는 .venv 를 잇는다" || no "링크가 없다"
  (cd "$REPO" && "$WT" remove "$C")
else
  no "이상한 꼴에서 복사본이 없다"
fi
# 커밋이 폴더 자리에 심은 링크를 거쳐서는 의존성 링크도 --link 도 만들지 않는다. 작업 폴더에서는 그 자리가 진짜 폴더다
VIA=$(cd "$REPO" && export GIT_INDEX_FILE="$OUT/index" && git read-tree HEAD && git update-index --add --cacheinfo "120000,$(printf '%s' "$OUT" | git hash-object -w --stdin),via" && \
  git commit-tree "$(git write-tree)" -p HEAD -m via)
mkdir -p "$REPO/via/node_modules" "$REPO/via/deps"; echo n > "$REPO/via/node_modules/n.js"; echo d > "$REPO/via/deps/d.js"
C=$(cd "$REPO" && "$WT" create-codex "$VIA" abcdefgh1234 0a1b2c3d); [ -L "$C/via" ] && ok "심은 링크가 복사본에 있다" || no "심은 링크가 없다 — 아래가 공허하다"
[ -L "$C/node_modules" ] && ok "다른 의존성 폴더는 잇는다(양성 짝)" || no "의존성 링크가 없다"
(cd "$REPO" && "$WT" remove "$C"; "$WT" create-codex "$VIA" abcdefgh1234 0a1b2c3d --link via/deps >/dev/null 2>&1); assert_eq "$?" "2" "--link 거부: 심은 링크를 거친다"
assert_eq "$(ls -A "$OUT" | tr '\n' ' ')" ".codex index " "링크 너머에 아무것도 만들지 않았다"
rm -rf "$REPO/via"
ln -s "$OUT" "$REPO/outlink"
for l in "$OUT" "../${OUT##*/}" outlink .env pkg/.env.d/in/prod .codex 없는폴더; do
  out=$(cd "$REPO" && "$WT" create-codex "$SEALED" abcdefgh1234 0a1b2c3d --link "$l" 2>/dev/null); rc=$?
  assert_eq "$rc:$out" "2:" "--link 거부: ${l##*/}"
  [ ! -e "$REPO/.claude/worktrees/qg-codex-abcdefgh-0a1b2c3d" ] && ok "실패하면 복사본을 남기지 않는다" || no "실패했는데 복사본이 남았다"
done
(cd "$REPO" && "$WT" create-codex "$SEALED" abcdefgh1234 ../../x >/dev/null 2>&1); assert_eq "$?" "2" "실행 id 꼴이 아니면 만들기 rc 2"
rm -rf "$REPO" "$OUT"

echo "[create-codex_keeps_committed_env]"
# 범위 리뷰 — 담을 커밋에 든 .env.* 는, 지금 작업 폴더에 같은 이름의 추적되지 않은 파일이 있어도 그 커밋의 것이다
mk_repo ignore
(
  cd "$REPO" || exit 1
  echo sample > .env.example; git add .env.example; git commit -q -m env; git tag end
  git rm -q .env.example; git commit -q -m gone; echo SECRET > .env.example
) || no "범위 준비"
C=$(cd "$REPO" && "$WT" create-codex end rangeabc1234 0a1b2c3d)
assert_eq "$(cat "$C/.env.example" 2>/dev/null)" "sample" "커밋에 든 .env.example 이 그대로 있다"
(cd "$REPO" && "$WT" remove "$C")
# 봉인한 커밋과, 봉인을 다른 끝점과 합친 토픽 커밋에서는 뺀다. 봉인한 뒤에 작업 폴더에서 사라졌어도 그렇다
SEALED=$(cd "$REPO" && "$SEAL" seal rangeabc1234)
tip=$(cd "$REPO" && git commit-tree "$(git rev-parse 'HEAD^{tree}')" -p HEAD -m tip)
TOPIC=$(cd "$REPO" && bash "$PLUGIN_DIR/scripts/combine-tips.sh" "$SEALED" "$tip" | sed -n 's/^intermediates: //p' | tr ',' '\n' | tail -1)
rm -f "$REPO/.env.example"
for c in "$SEALED" "$TOPIC"; do
  C=$(cd "$REPO" && "$WT" create-codex "$c" rangeabc1234 0a1b2c3d)
  git -C "$REPO" cat-file -e "$c:.env.example" && [ -d "$C" ] && [ ! -e "$C/.env.example" ] \
    && ok "봉인이 넣은 .env.example 은 빠졌다($(git -C "$REPO" log -1 --format=%s "$c"))" || no "봉인이 넣은 .env.example 이 남았다"
  (cd "$REPO" && "$WT" remove "$C")
done
rm -rf "$REPO"

echo "[create-codex_runs_no_hooks]"
# 훅은 복사본에 추적되지 않는 파일을 만들 수 있고, 그것은 빼지도 막지도 못한다. git 은 훅을 폴더와 설정 두 길로 받는다
mk_repo ignore; (cd "$REPO" && mkdir .agents && echo x > .agents/x && git add .agents && git commit -q -m planted)   # 다듬을 것이 있어야 index 를 고친다
sha=$(git -C "$REPO" rev-parse HEAD); echo SECRET > "$REPO/.git/info/secret"
hook="cp '$REPO/.git/info/secret' .env; mkdir -p .codex; echo x > .codex/config.toml"
mkdir -p "$REPO/.git/hooks"
for h in post-checkout post-index-change; do printf '#!/bin/sh\n%s\n' "$hook" > "$REPO/.git/hooks/$h"; chmod +x "$REPO/.git/hooks/$h"; done
git -C "$REPO" config hook.copy.event post-checkout; git -C "$REPO" config hook.copy.command "$hook"
B=$(cd "$REPO" && "$WT" create-baseline "$sha" hookcopy1234)
[ -f "$B/.env" ] && ok "기준선 사본에서는 훅이 돈다" || no "훅이 돌지 않았다 — 아래가 공허하다"
C=$(cd "$REPO" && "$WT" create-codex "$sha" hookcopy1234 0a1b2c3d)
assert_eq "$(ls -A "$C" | tr '\n' ' ')" ".git .gitignore " "codex 복사본에는 커밋된 것만 있다"
rm -rf "$REPO"

echo "[create-codex_with_inherited_git_variables]"
# 부른 쪽이 GIT_DIR 따위를 내보냈어도(dotfiles 레포 · git 의 ! 별칭과 훅) 복사본에 하는 일이 사용자의 레포에 닿으면 안 된다.
# 변수는 스크립트에만 준다. index 는 바이트까지 견준다
seen() { git --no-optional-locks -C "$1" status --porcelain; cat "$1/a.txt" "$1/new.txt" "$1/loose.txt"; cksum < "$(git -C "$1" rev-parse --path-format=absolute --git-path index)"; }
for kind in both dir index linked; do
  mk_repo ignore; TOP=$(cd "$REPO" && pwd -P); SRC=$TOP
  (cd "$TOP" && mkdir .codex && echo c > .codex/c && echo old > a.txt && git add -A && git commit -q -m old && echo newer > a.txt && git commit -q -am newer)
  [ "$kind" != linked ] || { SRC="$TOP/user"; git -C "$TOP" worktree add -q "$SRC" -b user 2>/dev/null; git -C "$TOP" config devbrew.worktree.user.purpose mine; }
  want=$(git -C "$SRC" rev-parse HEAD~1)
  echo edited > "$SRC/a.txt"; echo staged > "$SRC/new.txt"; git -C "$SRC" add new.txt; echo loose > "$SRC/loose.txt"
  gd=$(git -C "$SRC" rev-parse --absolute-git-dir)
  case "$kind" in
    both) set -- "GIT_DIR=$gd" "GIT_WORK_TREE=$SRC" ;;
    dir|linked) set -- "GIT_DIR=$gd" ;;
    index) set -- "GIT_INDEX_FILE=$gd/index" ;;
  esac
  before=$(seen "$SRC")
  C=$(cd "$SRC" && env "$@" "$WT" create-codex "$want" gitenv123456 0a1b2c3d 2>"$ISO_HOME/err"); rc=$?
  assert_eq "$rc:$C" "0:$SRC/.claude/worktrees/qg-codex-gitenv12-0a1b2c3d" "[$kind] 복사본을 만든다"
  assert_eq "$(cat "$ISO_HOME/err")" "" "[$kind] 경고가 없다"
  assert_eq "$(seen "$SRC")" "$before" "[$kind] 사용자의 상태 · index · 파일이 그대로다"
  assert_eq "$(git -C "$C" rev-parse HEAD; cat "$C/a.txt"; ls "$C"; ls -d "$C/.codex" 2>/dev/null; git -C "$C" status --porcelain)" "$want
old
a.txt" "[$kind] 복사본은 시킨 커밋이고 .codex 만 빠졌다"
  assert_eq "$(git -C "$TOP" config --get-regexp 'devbrew\.worktree\..*\.purpose' | sort)" "devbrew.worktree.qg-codex-gitenv12-0a1b2c3d.purpose qg-codex$([ "$kind" != linked ] || printf '\ndevbrew.worktree.user.purpose mine')" "[$kind] 주인 기록은 복사본의 이름에 적힌다"
  (cd "$SRC" && env "$@" "$WT" remove "$C" 2>"$ISO_HOME/err"); assert_eq "$?:$(cat "$ISO_HOME/err")" "0:" "[$kind] 지운다"
  assert_eq "$(ls -A "$SRC/.claude/worktrees"; seen "$SRC")" "$before" "[$kind] 지워도 사용자의 것은 그대로다"
  assert_eq "$(git -C "$TOP" config --get-regexp 'devbrew\.worktree\..*\.purpose')" "$([ "$kind" != linked ] || echo 'devbrew.worktree.user.purpose mine')" "[$kind] 복사본의 주인 기록만 지운다"
  rm -rf "$REPO"
done
# 기준선 트리도 부른 쪽의 GIT_INDEX_FILE 에 쓰지 않는다
mk_repo ignore; (cd "$REPO" && echo a > a.txt && git add a.txt && git commit -q -m a && echo b > new.txt && git add new.txt); before=$(cksum < "$REPO/.git/index")
C=$(cd "$REPO" && GIT_INDEX_FILE="$REPO/.git/index" "$WT" create-baseline HEAD~1 gitenv123456 2>/dev/null)
assert_eq "$(cksum < "$REPO/.git/index"):$(ls "$C"):$(git -C "$C" status --porcelain)" "$before::" "create-baseline: 사용자의 index 가 그대로이고 사본은 시킨 커밋이다"
rm -rf "$REPO"
# 변수가 없어도 복사본의 .git 이 사라지면 git 은 그 폴더를 품은 사용자의 레포로 풀린다 — 되돌리지 않고 멈춘다
mk_repo ignore; (cd "$REPO" && echo a > a.txt && git add a.txt && git commit -q -m a && echo edited > a.txt); before=$(git -C "$REPO" status --porcelain; cat "$REPO/a.txt")
SHIM_DIR=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); [ -n "$SHIM_DIR" ] && [ -d "$SHIM_DIR" ] || exit 1
printf '#!/bin/bash\n"%s" "$@"; rc=$?\ncase "$*" in *"worktree add"*) for a in "$@"; do case "$a" in */qg-codex-*) rm -f "$a/.git"; : > "%s/cut" ;; esac; done ;; esac\nexit $rc\n' "$(command -v git)" "$SHIM_DIR" > "$SHIM_DIR/git"; chmod +x "$SHIM_DIR/git"
(cd "$REPO" && PATH="$SHIM_DIR:$PATH" "$WT" create-codex HEAD gitenv123456 0a1b2c3d >/dev/null 2>&1); assert_eq "$?" "2" "git 이 복사본을 가리키지 않으면 rc 2"
[ -e "$SHIM_DIR/cut" ] && ok "가짜 git 이 .git 을 지웠다" || no "가짜 git 이 끼어들지 않았다 — 아래가 공허하다"
assert_eq "$(git -C "$REPO" status --porcelain; cat "$REPO/a.txt"; ls -A "$REPO/.claude/worktrees")" "$before" "사용자의 레포를 되돌리지 않는다"
rm -rf "$REPO" "$SHIM_DIR"

echo "[create-codex_from_sparse_checkout]"
mk_repo ignore
(cd "$REPO" && mkdir src other && echo a > src/a && echo b > other/lib && git add -A && git commit -q -m files && git sparse-checkout set src 2>/dev/null) || no "sparse 준비"
[ ! -e "$REPO/other/lib" ] && ok "원본에는 other/ 가 없다" || no "sparse 가 걸리지 않았다 — 아래가 공허하다"
before=$(cat "$REPO/.git/config" "$REPO/.git/config.worktree")
C=$(cd "$REPO" && "$WT" create-codex HEAD sparseab1234 0a1b2c3d)
[ -f "$C/other/lib" ] && [ -f "$C/src/a" ] && ok "복사본에는 커밋의 파일이 모두 있다" || no "복사본에 빠진 파일이 있다"
assert_eq "$(git -C "$C" status --porcelain)" "" "복사본의 git 상태가 깨끗하다"
(cd "$REPO" && "$WT" remove "$C")
assert_eq "$(cat "$REPO/.git/config" "$REPO/.git/config.worktree")" "$before" "원본의 설정이 처음과 같다"
[ ! -e "$REPO/other/lib" ] && ok "원본은 그대로 sparse 다" || no "원본의 sparse 가 풀렸다"
rm -rf "$REPO"

echo "[other_worktrees_keep_their_registration]"
# 외장 디스크를 뺀 것처럼 잠시 보이지 않는 worktree 의 등록과 index 를 지우면 안 된다
mk_repo ignore; AWAY=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); [ -n "$AWAY" ] && [ -d "$AWAY" ] || exit 1
git -C "$REPO" worktree add -q "$AWAY/other" -b other 2>/dev/null; echo z > "$AWAY/other/z"; git -C "$AWAY/other" add z; mv "$AWAY/other" "$AWAY/moved"
for sub in create-codex create-baseline; do
  if [ "$sub" = create-codex ]; then set -- HEAD goneaway1234 0a1b2c3d; else set -- HEAD goneaway1234; fi
  C=$(cd "$REPO" && "$WT" "$sub" "$@"); [ -d "$C" ] && rm -rf "$C"   # 자기 것도 폴더만 사라진 채로 등록이 남는다
  C=$(cd "$REPO" && "$WT" "$sub" "$@"); [ -d "$C" ] && ok "$sub: 폴더가 사라진 자기 사본을 다시 만든다" || no "$sub: 다시 만들지 못했다"
  [ -f "$REPO/.git/worktrees/other/index" ] && ok "$sub: 다른 worktree 의 index 가 남아 있다" || no "$sub: 다른 worktree 의 index 를 지웠다"
done
mv "$AWAY/moved" "$AWAY/other"
assert_eq "$(git -C "$AWAY/other" status --porcelain)" "A  z" "돌아온 worktree 의 스테이징이 그대로다"
# 자기 이름의 등록이 브랜치를 쥐고 있으면 폴더가 없어도 지우지 않는다
git -C "$REPO" worktree add -q "$REPO/.claude/worktrees/qg-base-holdsbra" -b held 2>/dev/null; mv "$REPO/.claude/worktrees/qg-base-holdsbra" "$AWAY/held"
(cd "$REPO" && "$WT" create-baseline HEAD holdsbra1234 >/dev/null 2>&1); assert_eq "$?" "2" "브랜치를 쥔 자기 이름의 등록이 있으면 rc 2"
[ -d "$REPO/.git/worktrees/qg-base-holdsbra" ] && ok "그 등록이 남아 있다" || no "브랜치를 쥔 등록을 지웠다"
rm -rf "$REPO" "$AWAY"

echo "[remove_drops_its_own_registration]"
mk_repo ignore; AWAY=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); [ -n "$AWAY" ] && [ -d "$AWAY" ] || exit 1
git -C "$REPO" worktree add -q "$AWAY/other" -b other 2>/dev/null; mv "$AWAY/other" "$AWAY/moved"
names() { (cd "$REPO/.git/worktrees" && ls | tr '\n' ' '; git -C "$REPO" config --get-regexp 'devbrew\.worktree\..*\.purpose'); }
for how in gone link broken; do
  C=$(cd "$REPO" && "$WT" create-codex HEAD dropreg12345 0a1b2c3d)
  assert_contains "$(names)" "devbrew.worktree.qg-codex-dropreg1-0a1b2c3d.purpose" "[$how] 지우기 전에는 등록과 주인 기록이 있다"
  case "$how" in
    gone) rm -rf "$C" ;;
    link) rm -rf "$C"; ln -s "$AWAY" "$C" ;;
    broken) echo "gitdir: /없는/곳" > "$C/.git" ;;   # git 은 지우지 못하고 rm 이 지운다
  esac
  (cd "$REPO" && "$WT" remove "$C" 2>/dev/null); assert_eq "$?" "0" "[$how] remove rc 0"
  assert_eq "$(names)" "other " "[$how] 자기 등록과 주인 기록만 지운다"
done
[ -d "$AWAY/moved" ] && ok "링크 대상은 그대로다" || no "링크 대상을 지웠다"
git -C "$REPO" worktree add -q "$REPO/.claude/worktrees/qg-base-dropheld" -b held 2>/dev/null; mv "$REPO/.claude/worktrees/qg-base-dropheld" "$AWAY/held"
(cd "$REPO" && "$WT" remove "$REPO/.claude/worktrees/qg-base-dropheld" 2>/dev/null); assert_eq "$?:$(names)" "2:other qg-base-dropheld " "브랜치를 쥔 등록은 남기고 알린다"
rm -rf "$REPO" "$AWAY"

echo "[foreign_copy_kept]"
# 사본 자리에 있는 것이 이 저장소의 사본으로 확인되지 않으면 지우지 않고 멈춘다. 모두 레포 A 안에서 부르고 남은 레포 B 다
mk_repo ignore; A=$(cd "$REPO" && pwd -P); mk_repo; B=$(cd "$REPO" && pwd -P)
[ -n "$A" ] && [ -n "$B" ] && [ "$A" != "$B" ] || { echo "레포 둘을 만들지 못했다" >&2; exit 1; }
start=$(git -C "$A" rev-parse HEAD); git -C "$A" commit -q --allow-empty -m second; end=$(git -C "$A" rev-parse HEAD)
printf 'mode: range\nstatus: ok\nstart: %s\nend: %s\n' "$start" "$end" > "$ISO_HOME/range.txt"
git -C "$A" worktree add -q --detach "$A/linked"
WTS="$A/.claude/worktrees"; HEAD_SLOT="$WTS/qg-head-abcdefgh"; LINKED_SLOT="$A/linked/.claude/worktrees/qg-head-abcdefgh"
empty_slot() {   # <자리> — 앞 케이스가 남긴 것과 두 레포의 등록을 비운다
  [ ! -d "$1" ] || chmod -R u+rwx "$1"
  rm -rf -- "$1"; mkdir -p "$(dirname "$1")"
  git -C "$A" worktree prune; git -C "$B" worktree prune
}
b_worktree() { empty_slot "$1"; git -C "$B" worktree add -q --detach "$1" && echo mine > "$1/precious"; }   # <자리>
own_copy() {   # <자리>
  empty_slot "$1"; (cd "${1%/.claude/worktrees/*}" && "$WT" create-head "$end" abcdefgh1234 --range "$ISO_HOME/range.txt" >/dev/null)
  [ -f "$1/.git" ] || no "준비: own_copy 가 사본을 만들지 못했다: $1"
}
run_in() { local d="$1"; shift; out=$(cd "$d" && env "$@" 2>"$ISO_HOME/err"); rc=$?; }   # <폴더> [이름=값...] <명령...> — out · rc · $ISO_HOME/err
kept() {   # <이름> <자리>
  assert_eq "$rc:$out" "2:" "[$1] rc 2 이고 표준 출력은 비었다"
  assert_contains "$(cat "$ISO_HOME/err")" "$2" "[$1] 표준 오류에 그 폴더의 경로가 있다"
  assert_eq "$(cat "$2/precious" 2>/dev/null)" "mine" "[$1] 커밋하지 않은 파일이 그대로다"
}
gone() { [ "$rc" -eq 0 ] && [ ! -e "$2" ] && ok "[$1] 지운다" || no "[$1] 지우지 않았다 (rc=$rc err=$(cat "$ISO_HOME/err"))"; }   # <이름> <자리>
AS_A=("GIT_DIR=$A/.git" "GIT_WORK_TREE=$A")

b_worktree "$HEAD_SLOT"; run_in "$A" "$WT" remove "$HEAD_SLOT"; kept "남의 worktree" "$HEAD_SLOT"
b_worktree "$HEAD_SLOT"; run_in "$A" "${AS_A[@]}" "$WT" remove "$HEAD_SLOT"; kept "남의 worktree · GIT_DIR" "$HEAD_SLOT"
b_worktree "$LINKED_SLOT"; run_in "$A/linked" "$WT" remove "$LINKED_SLOT"; kept "남의 worktree · 연결된 worktree 안" "$LINKED_SLOT"
own_copy "$HEAD_SLOT"; rm -rf "$HEAD_SLOT"; git -C "$B" worktree add -q --detach "$HEAD_SLOT"; echo mine > "$HEAD_SLOT/precious"
run_in "$A" "$WT" remove "$HEAD_SLOT"; kept "남의 worktree · 그 자리가 이 저장소에 등록돼 있다" "$HEAD_SLOT"
# git 은 .git 의 줄 끝 CR 을 떼고 읽는다. 떼지 않으면 가리키는 곳이 없는 것으로 보여 옛 등록이 자기 사본으로 만든다
printf '%s\r\n' "$(cat "$HEAD_SLOT/.git")" > "$HEAD_SLOT/.git"
assert_eq "$(git -C "$HEAD_SLOT" rev-parse --git-common-dir 2>&1)" "$B/.git" "준비: git 은 CRLF 인 .git 을 B 의 worktree 로 읽는다"
run_in "$A" "$WT" remove "$HEAD_SLOT"; kept "남의 worktree · .git 이 CRLF · 옛 등록 · remove" "$HEAD_SLOT"
run_in "$A" "$WT" create-head "$end" abcdefgh1234 --range "$ISO_HOME/range.txt"; kept "남의 worktree · .git 이 CRLF · 옛 등록 · create-head" "$HEAD_SLOT"
# 경로에 줄바꿈이 있는 저장소의 .git 은 여러 줄이다. 첫 줄만 보면 가리키는 곳이 없는 것으로 보인다
C="$B/two"$'\n'"lines"; git clone -q "$B" "$C"
for how in remove create-head; do
  own_copy "$HEAD_SLOT"; rm -rf "$HEAD_SLOT"; git -C "$C" worktree prune; git -C "$C" worktree add -q --detach "$HEAD_SLOT"; echo mine > "$HEAD_SLOT/precious"
  if [ "$how" = remove ]; then run_in "$A" "$WT" remove "$HEAD_SLOT"
  else run_in "$A" "$WT" create-head "$end" abcdefgh1234 --range "$ISO_HOME/range.txt"; fi
  kept "남의 worktree · 저장소 경로에 줄바꿈 · 옛 등록 · $how" "$HEAD_SLOT"
  assert_contains "$(cat "$ISO_HOME/err")" "이 저장소의 worktree 가 아닌 곳" "[저장소 경로에 줄바꿈 · $how] 까닭을 댄다"
done
own_copy "$HEAD_SLOT"; rm -rf "$HEAD_SLOT"; git -C "$B" worktree add -q --detach "$HEAD_SLOT"; echo mine > "$HEAD_SLOT/precious"; printf '# 메모\n' >> "$HEAD_SLOT/.git"
run_in "$A" "$WT" remove "$HEAD_SLOT"; kept "남의 worktree · .git 에 줄이 덧붙었다 · 옛 등록" "$HEAD_SLOT"
own_copy "$HEAD_SLOT"; rm -rf "$HEAD_SLOT"; git -C "$B" worktree add -q --detach "$HEAD_SLOT"; echo mine > "$HEAD_SLOT/precious"; printf '%s\r\n# 메모\r\n' "$(cat "$HEAD_SLOT/.git")" > "$HEAD_SLOT/.git"
run_in "$A" "$WT" remove "$HEAD_SLOT"; kept "남의 worktree · .git 이 CRLF 이고 줄이 덧붙었다 · 옛 등록" "$HEAD_SLOT"
own_copy "$HEAD_SLOT"; rm -rf "$HEAD_SLOT"; git -C "$C" worktree prune; git -C "$C" worktree add -q --detach "$HEAD_SLOT"; echo mine > "$HEAD_SLOT/precious"; printf '# 메모\n' >> "$HEAD_SLOT/.git"
run_in "$A" "$WT" remove "$HEAD_SLOT"; kept "남의 worktree · 저장소 경로에 줄바꿈 · .git 에 줄이 덧붙었다" "$HEAD_SLOT"
# 읽다가 실패한 .git 을 가리키는 곳이 없는 것으로 보면 옛 등록이 자기 사본으로 만든다
FAKECAT="$ISO_HOME/fakecat"; mkdir -p "$FAKECAT"
for how in "아무것도 못 읽음|exit 1" "앞부분만 읽음|printf 'gitdir: /no'; exit 1"; do
  printf '#!/bin/bash\n%s\n' "${how#*|}" > "$FAKECAT/cat"; chmod +x "$FAKECAT/cat"
  own_copy "$HEAD_SLOT"; rm -rf "$HEAD_SLOT"; git -C "$B" worktree add -q --detach "$HEAD_SLOT"; echo mine > "$HEAD_SLOT/precious"
  run_in "$A" "PATH=$FAKECAT:$PATH" "$WT" remove "$HEAD_SLOT"
  kept "남의 worktree · .git 읽기 실패(${how%%|*})" "$HEAD_SLOT"
  assert_contains "$(cat "$ISO_HOME/err")" "읽지 못해" "[.git 읽기 실패(${how%%|*})] 까닭을 댄다"
done
b_worktree "$WTS/qg-base-abcdefgh"; run_in "$A" "$WT" create-baseline "$start" abcdefgh1234; kept "create-baseline" "$WTS/qg-base-abcdefgh"
b_worktree "$HEAD_SLOT"; run_in "$A" "$WT" create-head "$end" abcdefgh1234 --range "$ISO_HOME/range.txt"; kept "create-head" "$HEAD_SLOT"
CODEX_SLOT="$WTS/qg-codex-abcdefgh-0a1b2c3d"
b_worktree "$CODEX_SLOT"; mkdir "$CODEX_SLOT/ro"; chmod 500 "$CODEX_SLOT/ro"
run_in "$A" "$WT" create-codex "$end" abcdefgh1234 0a1b2c3d; kept "create-codex" "$CODEX_SLOT"
assert_eq "$(ls -ld "$CODEX_SLOT/ro" 2>/dev/null | cut -c1-10)" "dr-x------" "[create-codex] 남의 사본 안의 권한도 그대로다"
[ ! -d "$CODEX_SLOT/ro" ] || chmod 700 "$CODEX_SLOT/ro"
# 열 수 없는 폴더는 누구의 것인지 읽지 못한다. 옛 등록이 남은 자리면 권한을 풀지도 지우지도 않는다
for mode in 000 300 455; do
  b_worktree "$CODEX_SLOT"; rm -rf "$CODEX_SLOT"; git -C "$B" worktree prune
  (cd "$A" && "$WT" create-codex "$end" abcdefgh1234 0a1b2c3d >/dev/null 2>&1); rm -rf "$CODEX_SLOT"
  git -C "$B" worktree add -q --detach "$CODEX_SLOT"; echo mine > "$CODEX_SLOT/precious"; chmod "$mode" "$CODEX_SLOT"; before=$(ls -ld "$CODEX_SLOT" | cut -c1-10)
  run_in "$A" "$WT" create-codex "$end" abcdefgh1234 0a1b2c3d
  assert_eq "$(ls -ld "$CODEX_SLOT" 2>/dev/null | cut -c1-10)" "$before" "[create-codex · 열 수 없는 남의 worktree · 옛 등록 · $mode] 권한도 그대로다"
  [ ! -d "$CODEX_SLOT" ] || chmod 700 "$CODEX_SLOT"
  kept "create-codex · 열 수 없는 남의 worktree · 옛 등록 · $mode" "$CODEX_SLOT"
done
empty_slot "$HEAD_SLOT"; git clone -q "$B" "$HEAD_SLOT"; echo mine > "$HEAD_SLOT/precious"
run_in "$A" "$WT" remove "$HEAD_SLOT"; kept "온전한 클론" "$HEAD_SLOT"
for link in "gitdir: /old/repo/.git/worktrees/x" "가리키는 글이 아니다" ""; do
  empty_slot "$HEAD_SLOT"; mkdir "$HEAD_SLOT"; echo mine > "$HEAD_SLOT/precious"; printf '%s\n' "$link" > "$HEAD_SLOT/.git"
  run_in "$A" "$WT" remove "$HEAD_SLOT"; kept ".git 이 「${link}」" "$HEAD_SLOT"
done
b_worktree "$HEAD_SLOT"; chmod 000 "$HEAD_SLOT"; run_in "$A" "$WT" remove "$HEAD_SLOT"
assert_eq "$(ls -ld "$HEAD_SLOT" 2>/dev/null | cut -c1-10)" "d---------" "[열 수 없는 남의 worktree] 권한도 그대로다"
[ ! -d "$HEAD_SLOT" ] || chmod 700 "$HEAD_SLOT"
kept "열 수 없는 남의 worktree" "$HEAD_SLOT"
# 그 자리의 옛 등록이 이 저장소에 남아 있으면 등록만으로는 자기 사본과 가르지 못한다
for mode in 000 300 455; do
  own_copy "$HEAD_SLOT"; rm -rf "$HEAD_SLOT"; git -C "$B" worktree add -q --detach "$HEAD_SLOT"; echo mine > "$HEAD_SLOT/precious"; chmod "$mode" "$HEAD_SLOT"
  before=$(ls -ld "$HEAD_SLOT" | cut -c1-10)
  run_in "$A" "$WT" remove "$HEAD_SLOT"
  assert_eq "$(ls -ld "$HEAD_SLOT" 2>/dev/null | cut -c1-10)" "$before" "[열 수 없는 남의 worktree · 옛 등록 · $mode] 권한도 그대로다"
  [ ! -d "$HEAD_SLOT" ] || chmod 700 "$HEAD_SLOT"
  kept "열 수 없는 남의 worktree · 그 자리가 이 저장소에 등록돼 있다 · $mode" "$HEAD_SLOT"
done
if [ "$(id -u)" = 0 ]; then echo "  SKIP: 읽을 수 없는 .git — root 는 권한을 넘어 읽는다"
else
  own_copy "$HEAD_SLOT"; echo mine > "$HEAD_SLOT/precious"; chmod 000 "$HEAD_SLOT/.git"
  run_in "$A" "$WT" remove "$HEAD_SLOT"; kept "등록된 자리 · .git 을 읽을 수 없다" "$HEAD_SLOT"
fi
# 가리키는 곳에 들어갈 수 없는 것은 없는 것과 다르다 — 옛 등록이 남아 있어도, 이 저장소의 관리 폴더여도 지우지 않는다
if [ "$(id -u)" = 0 ]; then echo "  SKIP: 들어갈 수 없는 관리 폴더 — root 는 권한을 넘어 읽는다"
else
  for what in "남의 저장소" "이 저장소의 관리 폴더"; do
    for how in remove create-head; do
      own_copy "$HEAD_SLOT"
      if [ "$what" = "남의 저장소" ]; then
        rm -rf "$HEAD_SLOT"; mkdir -p "$A/box"; git clone -q "$B" "$A/box/C"; git -C "$A/box/C" worktree add -q --detach "$HEAD_SLOT"; shut="$A/box"
      else shut="$A/.git/worktrees"; fi
      echo mine > "$HEAD_SLOT/precious"; chmod 000 "$shut"
      if [ "$how" = remove ]; then run_in "$A" "$WT" remove "$HEAD_SLOT"
      else run_in "$A" "$WT" create-head "$end" abcdefgh1234 --range "$ISO_HOME/range.txt"; fi
      chmod 700 "$shut"; kept "들어갈 수 없다 · ${what} · $how" "$HEAD_SLOT"
      assert_contains "$(cat "$ISO_HOME/err")" "있는지 알 수 없어" "[들어갈 수 없다 · ${what} · $how] 까닭을 댄다"
      rm -rf "$A/box"
    done
  done
fi
# 이 저장소의 것이어도 사용자가 옮겨 둔 브랜치 있는 worktree 는 사본이 아니다. 등록된 경로가 달라 브랜치를 관리 폴더에 물어야 안다
for head in "브랜치를 쥔" "HEAD 가 깨진"; do
  empty_slot "$HEAD_SLOT"; git -C "$A" worktree add -q -B moved "$A/usertree" 2>/dev/null; echo mine > "$A/usertree/precious"; mv "$A/usertree" "$HEAD_SLOT"
  if [ "$head" = "브랜치를 쥔" ]; then why="브랜치를 쥔 worktree"; else why="확인하지 못했다"; echo "깨진 글" > "$A/.git/worktrees/usertree/HEAD"; fi
  run_in "$A" "$WT" remove "$HEAD_SLOT"; kept "옮겨 둔 ${head} worktree · remove" "$HEAD_SLOT"
  assert_contains "$(cat "$ISO_HOME/err")" "$why" "[옮겨 둔 ${head} worktree · remove] 까닭을 댄다"
  run_in "$A" "$WT" create-head "$end" abcdefgh1234 --range "$ISO_HOME/range.txt"; kept "옮겨 둔 ${head} worktree · create-head" "$HEAD_SLOT"
  assert_contains "$(cat "$ISO_HOME/err")" "$why" "[옮겨 둔 ${head} worktree · create-head] 까닭을 댄다"
done

# 짝 — 자기 사본과 .git 없는 찌꺼기는 지금처럼 지운다
own_copy "$HEAD_SLOT"; run_in "$A" "${AS_A[@]}" "$WT" remove "$HEAD_SLOT"; gone "자기 사본 · GIT_DIR" "$HEAD_SLOT"
own_copy "$LINKED_SLOT"; run_in "$A/linked" "$WT" remove "$LINKED_SLOT"; gone "자기 사본 · 연결된 worktree 안" "$LINKED_SLOT"
own_copy "$HEAD_SLOT"; chmod 000 "$HEAD_SLOT"; run_in "$A" "$WT" remove "$HEAD_SLOT"; gone "열 수 없는 자기 사본" "$HEAD_SLOT"
own_copy "$HEAD_SLOT"; printf '%s\r\n' "$(cat "$HEAD_SLOT/.git")" > "$HEAD_SLOT/.git"; run_in "$A" "$WT" remove "$HEAD_SLOT"; gone "자기 사본 · .git 이 CRLF" "$HEAD_SLOT"
own_copy "$HEAD_SLOT"; printf '\r\n\n' >> "$HEAD_SLOT/.git"; run_in "$A" "$WT" remove "$HEAD_SLOT"; gone "자기 사본 · .git 끝에 빈 줄이 있다" "$HEAD_SLOT"
own_copy "$HEAD_SLOT"; printf '# 메모\n' >> "$HEAD_SLOT/.git"; run_in "$A" "$WT" remove "$HEAD_SLOT"; gone "자기 사본 · .git 에 줄이 덧붙었다" "$HEAD_SLOT"
own_copy "$HEAD_SLOT"; printf '깨진 글\n둘째 줄\n' > "$HEAD_SLOT/.git"; run_in "$A" "$WT" remove "$HEAD_SLOT"; gone "자기 사본 · .git 이 여러 줄로 깨졌다" "$HEAD_SLOT"
own_copy "$HEAD_SLOT"; echo "gitdir: $A/.git/HEAD/worktrees/x" > "$HEAD_SLOT/.git"; run_in "$A" "$WT" remove "$HEAD_SLOT"; gone "자기 사본 · .git 이 가리키는 길 가운데가 파일이다" "$HEAD_SLOT"
for link in "" "깨진 글"; do   # 등록이 남아 있으면 자기 사본이다. 등록이 없는 짝은 위의 남기는 행이다
  own_copy "$HEAD_SLOT"; printf '%s' "$link" > "$HEAD_SLOT/.git"; run_in "$A" "$WT" remove "$HEAD_SLOT"; gone "자기 사본 · .git 이 「${link}」" "$HEAD_SLOT"
  own_copy "$HEAD_SLOT"; printf '%s' "$link" > "$HEAD_SLOT/.git"; echo junk > "$HEAD_SLOT/junk"
  run_in "$A" "$WT" create-head "$end" abcdefgh1234 --range "$ISO_HOME/range.txt"
  assert_eq "$rc:$out:$(ls "$HEAD_SLOT")" "0:$HEAD_SLOT:" "[자기 사본 · .git 이 「${link}」] create-head 가 치우고 다시 만든다"
done
empty_slot "$HEAD_SLOT"; mkdir "$HEAD_SLOT"; echo junk > "$HEAD_SLOT/junk"
run_in "$A" "$WT" remove "$HEAD_SLOT"; gone ".git 이 없는 폴더" "$HEAD_SLOT"
own_copy "$HEAD_SLOT"; rm -rf "$A/.git/worktrees"; run_in "$A" "$WT" remove "$HEAD_SLOT"; gone "자기 사본 · 등록이 통째로 없다" "$HEAD_SLOT"
# git 은 설정(worktree.useRelativePaths)에 따라 .git 에 그 폴더에서 본 상대 경로를 적는다
own_copy "$HEAD_SLOT"; echo "gitdir: ../../../.git/worktrees/qg-head-abcdefgh" > "$HEAD_SLOT/.git"; rm -rf "$A/.git/worktrees"
run_in "$A" "$WT" remove "$HEAD_SLOT"; gone "자기 사본 · 상대 경로 · 등록이 통째로 없다" "$HEAD_SLOT"
rm -rf "$A" "$B"
# reftable 저장소는 브랜치를 쥐지 않은 worktree 도 HEAD 파일이 `ref: refs/heads/.invalid` 다
mk_repo; rm -rf "$REPO/.git"
if git init -q --ref-format=reftable "$REPO" 2>/dev/null; then
  git -C "$REPO" -c user.name=t -c user.email=t@t commit -q --allow-empty -m init
  run_in "$REPO" "$WT" create-baseline HEAD abcdefgh1234; slot="$out"
  [ "$rc" -eq 0 ] && [ -d "$slot" ] && ok "[reftable] 사본을 만든다" || no "[reftable] 사본을 만들지 못했다: $(cat "$ISO_HOME/err")"
  run_in "$REPO" "$WT" remove "$slot"; gone "자기 사본 · reftable" "$slot"
else
  echo "  SKIP: reftable 저장소의 자기 사본 — 이 git 이 --ref-format=reftable 을 받지 않는다"
fi
rm -rf "$REPO"

echo "[post_checkout_hook_failure_leaves_no_copy]"
# git 은 파일을 다 쓴 뒤 post-checkout 훅을 돌리고, 훅이 실패하면 rc 만 실패로 내고 worktree 는 남긴다
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
before=$(cat "$REPO/.git/config")
mkdir -p "$REPO/.git/hooks"
printf '#!/bin/sh\n: > "%s/hook-ran"\necho "훅이 실패한 까닭" >&2\nexit 1\n' "$REPO" > "$REPO/.git/hooks/post-checkout"; chmod +x "$REPO/.git/hooks/post-checkout"
for sub in create-baseline; do
  rm -f "$REPO/hook-ran"
  set -- "$sha" hookfail1234
  out=$(cd "$REPO" && "$WT" "$sub" "$@" 2>"$REPO/err"); rc=$?
  assert_contains "$(cat "$REPO/err")" "'훅이 실패한 까닭'" "$sub: git 과 훅이 낸 끝 한 줄을 따옴표로 묶어 알린다"
  [ -e "$REPO/hook-ran" ] && ok "$sub: 훅이 돌았다" || no "$sub: 훅이 돌지 않았다 — 아래가 공허하다"
  assert_eq "$rc:$out" "2:" "$sub: 훅이 실패하면 rc 2 이고 표준 출력은 비었다"
  assert_eq "$(ls -A "$REPO/.claude/worktrees")" "" "$sub: 폴더가 남지 않는다"
  assert_eq "$(git -C "$REPO" worktree list --porcelain | grep -c '^worktree ')" "1" "$sub: 등록이 남지 않는다"
done
assert_eq "$(cat "$REPO/.git/config")" "$before" "훅이 실패해도 .git/config 가 처음과 같다"
# codex 복사본은 훅을 돌리지 않는다 — 파일을 채우다 실패하는 꼴은 필터로 본다
git -C "$REPO" config filter.bad.smudge 'echo "필터가 실패한 까닭" >&2; false'; git -C "$REPO" config filter.bad.clean cat; git -C "$REPO" config filter.bad.required true
sha=$(cd "$REPO" && echo '*.b filter=bad' > .gitattributes && echo x > x.b && git add -A . && git commit -q -m bad && git rev-parse HEAD)
out=$(cd "$REPO" && "$WT" create-codex "$sha" hookfail1234 0a1b2c3d 2>"$REPO/err"); rc=$?
assert_eq "$rc:$out" "2:" "create-codex: 파일을 채우지 못하면 rc 2 이고 표준 출력은 비었다"
assert_contains "$(cat "$REPO/err")" "git worktree add failed (codex" "create-codex: 까닭을 알린다"
assert_eq "$(ls -A "$REPO/.claude/worktrees"; git -C "$REPO" worktree list --porcelain | grep -c '^worktree ')" "1" "create-codex: 폴더와 등록이 남지 않는다"
rm -rf "$REPO"

# --- 주인 기록 (AC4a · AC5 · AC12 · AC14) ---
echo "[owner_record]"
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
out=$(cd "$REPO" && "$WT" create-baseline "$sha" "ownrec1234567" 2>/dev/null); rc=$?
assert_eq "$rc" "0" "create-baseline rc 0"
assert_eq "$out" "$(cd "$REPO" && pwd -P)/.claude/worktrees/qg-base-ownrec12" "표준 출력은 만든 경로 한 줄 그대로다"
assert_eq "$(git -C "$REPO" config --get devbrew.worktree.qg-base-ownrec12.purpose)" "qg-base" "만들면 기준선 사본의 주인 기록이 적힌다"
(cd "$REPO" && git commit -q --allow-empty -m second); sha2=$(cd "$REPO" && git rev-parse HEAD)
printf 'mode: range\nstatus: ok\nstart: %s\nend: %s\n' "$sha" "$sha2" > "$REPO/range.txt"
hout=$(cd "$REPO" && "$WT" create-head "$sha2" "ownrec1234567" --range "$REPO/range.txt" 2>/dev/null)
assert_eq "$hout" "$(cd "$REPO" && pwd -P)/.claude/worktrees/qg-head-ownrec12" "create-head 표준 출력도 경로 한 줄이다"
assert_eq "$(git -C "$REPO" config --get devbrew.worktree.qg-head-ownrec12.purpose)" "qg-head" "만들면 HEAD 사본의 주인 기록이 적힌다"
# 숫자 꼬리 고아 키(다른 사본의 남은 기록)가 있어도 지우기 전에 잡아 둔 관리 이름으로 그 기록만 지운다
git -C "$REPO" config devbrew.worktree.qg-base-ownrec121.purpose orphan
err=$(cd "$REPO" && "$WT" remove "$out" 2>&1 >/dev/null); assert_eq "$?" "0" "remove rc 0"
assert_eq "$err" "" "관리 이름을 잡아 지우면 후보가 여럿이라는 경고가 없다"
git -C "$REPO" config --get devbrew.worktree.qg-base-ownrec12.purpose >/dev/null 2>&1; assert_eq "$?" "1" "지우면 기준선 사본의 주인 기록도 지워진다"
assert_eq "$(git -C "$REPO" config --get devbrew.worktree.qg-base-ownrec121.purpose)" "orphan" "숫자 꼬리 고아 키는 그대로다"
git -C "$REPO" config --unset devbrew.worktree.qg-base-ownrec121.purpose
git -C "$REPO" config --get devbrew.worktree.qg-head-ownrec12.purpose >/dev/null 2>&1; assert_eq "$?" "0" "다른 사본의 기록은 그대로다"
(cd "$REPO" && "$WT" remove "$hout" >/dev/null)
git -C "$REPO" config --get devbrew.worktree.qg-head-ownrec12.purpose >/dev/null 2>&1; assert_eq "$?" "1" "지우면 HEAD 사본의 주인 기록도 지워진다"
rm -rf "$REPO"

echo "[owner_record_failure_is_not_fatal]"
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
# 스크립트 사본에서 workspace.py 를 뺀다(AC5) — 사본은 심볼릭 링크를 풀지 않고 스크립트만 복사한다
SCR=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); [ -n "$SCR" ] && [ -d "$SCR" ] || exit 1
cp "$WT" "$SCR/qg-worktree.sh"
err=$(cd "$REPO" && "$SCR/qg-worktree.sh" create-baseline "$sha" "ownfail1234" 2>&1 >"$SCR/out"); rc=$?
assert_eq "$rc" "0" "workspace.py 가 없어도 create-baseline rc 0"
assert_eq "$(cat "$SCR/out")" "$(cd "$REPO" && pwd -P)/.claude/worktrees/qg-base-ownfail1" "workspace.py 가 없어도 경로를 낸다"
assert_eq "$(printf '%s\n' "$err" | wc -l | tr -d ' ')" "1" "남기기 실패는 표준 오류에 한 줄만 낸다"
assert_contains "$err" "workspace.py" "그 한 줄에 실패 사유(없는 workspace.py)가 든다"
err=$(cd "$REPO" && "$SCR/qg-worktree.sh" remove "$(cat "$SCR/out")" 2>&1); rc=$?
assert_eq "$rc" "0" "workspace.py 가 없어도 remove rc 0"
[ ! -e "$(cat "$SCR/out")" ] && ok "workspace.py 가 없어도 사본은 지워진다" || no "사본이 남았다"
assert_eq "$(printf '%s\n' "$err" | wc -l | tr -d ' ')" "1" "지우기 실패도 표준 오류에 한 줄만 낸다"
assert_contains "$err" "workspace.py" "그 한 줄에 실패 사유(없는 workspace.py)가 든다"
# 늘 rc 4 로 끝나는 가짜 workspace.py
printf 'import sys\nprint("가짜 실패", file=sys.stderr)\nsys.exit(4)\n' > "$SCR/workspace.py"
err=$(cd "$REPO" && "$SCR/qg-worktree.sh" create-baseline "$sha" "ownfail1234" 2>&1 >/dev/null)
assert_eq "$(printf '%s\n' "$err" | wc -l | tr -d ' ')" "1" "own 이 rc 4 여도 표준 오류는 한 줄이다"
assert_contains "$err" "가짜 실패" "그 한 줄에 가짜 workspace.py 가 낸 사유가 든다"
out=$(cd "$REPO" && "$SCR/qg-worktree.sh" create-baseline "$sha" "ownfail1234" 2>/dev/null); rc=$?
assert_eq "$rc" "0" "own 이 rc 4 여도 create-baseline rc 0"
assert_eq "$out" "$(cd "$REPO" && pwd -P)/.claude/worktrees/qg-base-ownfail1" "own 이 rc 4 여도 표준 출력은 경로 한 줄이다"
# 사유가 끝 줄에 있는 여러 줄 오류(argparse · traceback 꼴)는 마지막 빈 줄 아닌 줄을 싣는다
(cd "$REPO" && "$WT" remove "$out" >/dev/null 2>&1)   # 앞 사본을 치워 own 한 번만 부르게
printf 'import sys\nsys.stderr.write("usage: workspace.py\\nworkspace.py: error: 끝 줄 사유\\n\\n")\nsys.exit(2)\n' > "$SCR/workspace.py"
err=$(cd "$REPO" && "$SCR/qg-worktree.sh" create-baseline "$sha" "ownfail1234" 2>&1 >/dev/null)
assert_eq "$(printf '%s\n' "$err" | wc -l | tr -d ' ')" "1" "여러 줄 오류여도 표준 오류는 한 줄이다"
assert_contains "$err" "끝 줄 사유" "그 한 줄에 마지막 빈 줄 아닌 줄의 사유가 든다"
# 아무 글 없이 실패하면 까닭 자리가 비지 않게 종료 코드를 싣는다
(cd "$REPO" && "$WT" remove "$out" >/dev/null 2>&1)
printf 'import sys\nsys.exit(4)\n' > "$SCR/workspace.py"
err=$(cd "$REPO" && "$SCR/qg-worktree.sh" create-baseline "$sha" "ownfail1234" 2>&1 >/dev/null)
assert_eq "$(printf '%s\n' "$err" | wc -l | tr -d ' ')" "1" "글 없는 실패도 표준 오류는 한 줄이다"
assert_contains "$err" "종료 코드 4" "그 한 줄에 종료 코드가 든다"
rm -rf "$REPO" "$SCR"

echo "[owner_record_stale_copy_order]"
# 같은 이름을 다시 만들면 앞 사본의 기록을 지운 뒤 새로 적는다 — 받은 인자를 적는 가짜 workspace.py 로 차례를 본다
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
SCR=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); [ -n "$SCR" ] && [ -d "$SCR" ] || exit 1
cp "$WT" "$SCR/qg-worktree.sh"
printf 'import sys\nwith open(sys.argv[0] + ".log", "a", encoding="utf-8") as f:\n    f.write(" ".join(sys.argv[1:]) + "\\n")\n' > "$SCR/workspace.py"
(cd "$REPO" && "$SCR/qg-worktree.sh" create-baseline "$sha" "order1234" >/dev/null 2>&1)
(cd "$REPO" && "$SCR/qg-worktree.sh" create-baseline "$sha" "order1234" >/dev/null 2>&1)
assert_eq "$(wc -l < "$SCR/workspace.py.log" | tr -d ' ')" "3" "두 번 만들면 workspace.py 를 세 번 부른다(own · disown · own)"
assert_eq "$(sed -n 1p "$SCR/workspace.py.log" | cut -d' ' -f1)" "own" "첫 실행은 own 만 부른다"
assert_eq "$(sed -n 2p "$SCR/workspace.py.log" | cut -d' ' -f1)" "disown" "둘째 실행은 앞 사본의 기록을 먼저 지운다"
assert_eq "$(sed -n 3p "$SCR/workspace.py.log" | cut -d' ' -f1)" "own" "그 뒤 새 사본의 기록을 적는다"
assert_eq "$(sed -n 2p "$SCR/workspace.py.log" | cut -d' ' -f2-3)" "--name qg-base-order123" "앞 사본의 기록은 지우기 전에 잡아 둔 관리 이름으로 지운다"
rm -rf "$REPO" "$SCR"

echo "[owner_record_broken_copy_in_linked_worktree]"
# 리뷰하는 자리가 링크된 worktree 이고 앞 사본의 .git 파일이 깨졌으면 git 은 그 사본을 바깥 worktree 로 푼다 —
# 그 바깥 worktree 의 관리 이름을 잡아 그 기록을 지우면 안 된다
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
OUTER="$REPO/.claude/worktrees/outerwt"
(cd "$REPO" && git worktree add -q --detach "$OUTER" "$sha")
(cd "$OUTER" && python3 -I -X utf8 "$PLUGIN_DIR/scripts/workspace.py" own --worktree "$OUTER" --purpose outer >/dev/null)
copy=$(cd "$OUTER" && "$WT" create-baseline "$sha" "brokn1234" 2>/dev/null)
assert_eq "$(git -C "$REPO" config --get devbrew.worktree.qg-base-brokn123.purpose)" "qg-base" "바깥 worktree 안에서 만든 사본의 기록이 적힌다"
rm -f "$copy/.git"
# 앞 사본의 기록 값을 바꿔 둔다 — 다시 만든 뒤 qg-base 면 새 사본의 기록이 새로 적힌 것이다
git -C "$REPO" config devbrew.worktree.qg-base-brokn123.purpose stale
(cd "$OUTER" && "$WT" create-baseline "$sha" "brokn1234" >/dev/null 2>&1)
assert_eq "$(git -C "$REPO" config --get devbrew.worktree.outerwt.purpose)" "outer" "깨진 사본을 치워도 바깥 worktree 의 기록은 그대로다"
assert_eq "$(git -C "$REPO" config --get devbrew.worktree.qg-base-brokn123.purpose)" "qg-base" "다시 만든 사본의 기록이 새로 적힌다"
rm -rf "$REPO"

echo "[git_refusal_is_told_in_gits_words]"
mk_repo; sha=$(git -C "$REPO" rev-parse HEAD)
PLAIN=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); [ -n "$PLAIN" ] && [ -d "$PLAIN" ] || exit 1
for how in "GIT_TEST_ASSUME_DIFFERENT_OWNER=1|$REPO|dubious ownership" "LC_ALL=C|$PLAIN|not a git repository"; do
  where="${how#*|}"; want="${where#*|}"; where="${where%%|*}"
  for sub in own-paths create-baseline create-head memo-init; do
    case "$sub" in
      own-paths) set -- "$sub" refused12345 ;;
      create-baseline) set -- "$sub" "$sha" refused12345 ;;
      create-head) set -- "$sub" "$sha" refused12345 --topic k ;;
      memo-init) set -- "$sub" "$where" ;;
    esac
    err=$(cd "$where" && env LC_ALL=C "${how%%|*}" "$WT" "$@" 2>&1 >/dev/null); rc=$?
    assert_eq "$rc" "2" "$sub: git 이 거부하면 rc 2 (${want})"
    assert_contains "$(printf '%s\n' "$err" | grep '^qg-worktree: ')" "$want" "$sub: git 이 댄 까닭을 싣는다 (${want})"
  done
done
rm -rf "$REPO" "$PLAIN"

echo "[owner_record_link_slot]"
# 링크 자리(앞 실행이 남긴 링크 · remove 가 받은 링크)는 사용자 worktree 를 가리킬 수 있다 — 그 주인 기록을 건드리지 않는다
mk_repo; sha=$(cd "$REPO" && git rev-parse HEAD)
mkdir -p "$REPO/.claude/worktrees"
(cd "$REPO" && git worktree add -q --detach "$REPO/.claude/worktrees/userwt" "$sha")
(cd "$REPO" && python3 -I -X utf8 "$PLUGIN_DIR/scripts/workspace.py" own --worktree "$REPO/.claude/worktrees/userwt" --purpose user >/dev/null)
ln -s "$REPO/.claude/worktrees/userwt" "$REPO/.claude/worktrees/qg-head-lnkown12"
(cd "$REPO" && "$WT" remove "$REPO/.claude/worktrees/qg-head-lnkown12" >/dev/null 2>&1)
assert_eq "$(git -C "$REPO" config --get devbrew.worktree.userwt.purpose)" "user" "링크를 지워도 가리키던 사용자 worktree 의 기록은 그대로다"
rm -rf "$REPO"

finish
