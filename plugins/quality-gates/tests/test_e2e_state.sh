#!/usr/bin/env bash
# test_e2e_state.sh — scripts/e2e-state.sh (설계 v10 §4 · X1 · X2 · X4 · X5 · AC17 · AC18 · AC20 · AC20a · AC21).
#
# 각 케이스는 mktemp 아래 일회용 git 리포에서 돈다 — 라이브 리포의 워킹트리를 건드리지 않는다.
# 부팅 케이스가 띄우는 프로세스는 이름에 고유 표지(`$MARK`)를 실어, 정지 뒤 남은 것이 없는지를
# 프로세스 그룹이 아니라 **이름**으로 다시 센다(그룹 계수만 보면 그룹을 벗어난 자식을 못 본다).
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
ES="$PLUGIN_ROOT/scripts/e2e-state.sh"
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
unset DEVBREW_QUALITY_GATES_DISABLE DEVBREW_QUALITY_GATES_DISABLE_E2E DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST
MARK="300.$$"   # 띄우는 sleep 의 인자 — 프로세스 명령줄에 남는 고유 표지
TMPLIST="$(mktemp "${TMPDIR:-/tmp}/tmp.XXXXXX")"   # new_repo 가 $( ) 안에서 돌아도 새지 않게 파일로 적는다
cleanup() {
  pkill -f "$MARK" 2>/dev/null
  local d; while IFS= read -r d; do [ -n "$d" ] && rm -rf "$d"; done <"$TMPLIST"
  rm -f "$TMPLIST"
}
trap cleanup EXIT

new_repo() {   # stdout = 일회용 리포 경로(커밋 하나 · 추적 파일 a.txt · 무시 규칙 ignored/ · 기존 untracked u.txt)
  local d; d="$(cd "$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" && pwd -P)"; printf '%s\n' "$d" >>"$TMPLIST"
  git -C "$d" init -q -b main
  printf 'a\n' >"$d/a.txt"; printf 'ignored/\n' >"$d/.gitignore"
  git -C "$d" add -A
  git -C "$d" -c user.email=t@t -c user.name=t -c commit.gpgsign=false commit -q -m init
  printf 'u1\n' >"$d/u.txt"
  mkdir -p "$d/.claude/quality-gates/sid12345"
  printf '%s\n' "$d"
}

fp() { (cd "$1" && bash "$ES" fingerprint --out "$2" >/dev/null); }
cmp_out() { local d="$1"; shift; (cd "$d" && bash "$ES" compare "$@"); }

# ── X2 · AC17 — 지문은 HEAD · 추적 파일 · 무시되지 않는 untracked 를 본다 ─────────────
case_X2_AC17_unchanged_is_same() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  fp "$d" "$s/b"; fp "$d" "$s/a"
  local out rc=0; out=$(cmp_out "$d" "$s/b" "$s/a") || rc=$?
  assert_eq "$rc" "0" "X2: 바뀐 것이 없으면 exit 0"
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "same" "X2: 마지막 줄이 same"
}

case_X2_AC17_tracked_edit_invalidates() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  fp "$d" "$s/b"; printf 'changed\n' >>"$d/a.txt"; fp "$d" "$s/a"
  local out rc=0; out=$(cmp_out "$d" "$s/b" "$s/a") || rc=$?
  assert_eq "$rc" "1" "AC17: 추적 파일 변경은 exit 1"
  assert_grep "$out" '^changed: a\.txt$' "AC17: 바뀐 추적 파일이 경로로 나온다"
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "changed: 1" "AC17: 마지막 줄이 changed: 1"
}

case_X2_AC17_head_move_invalidates() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  fp "$d" "$s/b"
  git -C "$d" -c user.email=t@t -c user.name=t -c commit.gpgsign=false commit -q --allow-empty -m moved
  fp "$d" "$s/a"
  local out rc=0; out=$(cmp_out "$d" "$s/b" "$s/a") || rc=$?
  assert_eq "$rc" "1" "AC17: HEAD 이동은 exit 1"
  assert_grep "$out" '^changed: HEAD \(' "AC17: HEAD 이동이 나온다"
}

case_X2_AC17_existing_untracked_edit_invalidates() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  fp "$d" "$s/b"; printf 'u2\n' >"$d/u.txt"; fp "$d" "$s/a"
  local out rc=0; out=$(cmp_out "$d" "$s/b" "$s/a") || rc=$?
  assert_eq "$rc" "1" "AC17: 이미 있던 untracked 소스의 내용 변경은 exit 1"
  assert_grep "$out" '^changed: u\.txt$' "AC17: 그 untracked 경로가 나온다"
}

case_X2_untracked_add_and_delete_invalidate() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  fp "$d" "$s/b"; printf 'n\n' >"$d/new.txt"; rm -f "$d/u.txt"; fp "$d" "$s/a"
  local out; out=$(cmp_out "$d" "$s/b" "$s/a")
  assert_grep "$out" '^changed: new\.txt$' "X2: untracked 추가가 나온다"
  assert_grep "$out" '^changed: u\.txt$'   "X2: untracked 삭제가 나온다"
}

case_X2_ignored_and_own_namespace_do_not_invalidate() {
  # 양의 짝 — 무시된 파일과 qg 자신의 상태 폴더는 지문 밖이다(그렇지 않으면 매 걷기가 무효다).
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  fp "$d" "$s/b"
  mkdir -p "$d/ignored"; printf 'log\n' >"$d/ignored/app.log"; printf 'x\n' >"$s/evidence.tsv"
  fp "$d" "$s/a"
  local out rc=0; out=$(cmp_out "$d" "$s/b" "$s/a") || rc=$?
  assert_eq "$rc" "0" "X2: 무시된 파일 · .claude/quality-gates 쓰기는 무효가 아니다"
}

case_V8_malformed_fingerprint_is_not_same() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  fp "$d" "$s/b"; printf 'garbage\n' >"$s/a"
  local rc=0; cmp_out "$d" "$s/b" "$s/a" >/dev/null 2>&1 || rc=$?
  assert_eq "$rc" "4" "판독할 수 없는 지문은 same 이 아니라 exit 4"
}

case_V8_missing_after_fingerprint_is_not_same() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  fp "$d" "$s/b"
  local out rc=0; out=$(cmp_out "$d" "$s/b" "$s/missing" 2>/dev/null) || rc=$?
  [ "$rc" -ne 0 ] && ok "M7: 걷기 뒤 지문 파일이 없으면 비0 (rc=$rc)" || no "M7: 걷기 뒤 지문 파일이 없는데 rc 0"
  [ "$(printf '%s\n' "$out" | tail -n 1)" != "same" ] && ok "M7: 걷기 뒤 지문 파일이 없으면 same 이 아니다" || no "M7: 없는 지문 파일을 same 으로 읽었다"
}

# ── X5 · AC20 — kill switch 가 켜지면 측정·실행 전에 exit 3 ─────────
case_X5_AC20_kill_switch_refuses_fingerprint_compare() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  fp "$d" "$s/b"
  local v rc
  for v in DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST; do
    rm -f "$s/x"
    rc=0; (cd "$d" && env "$v=1" bash "$ES" fingerprint --out "$s/x" >/dev/null 2>&1) || rc=$?
    assert_eq "$rc" "3" "X5: $v=1 이면 fingerprint 가 exit 3"
    [ ! -e "$s/x" ] && ok "X5: $v=1 이면 지문 파일이 생기지 않는다" || no "X5: $v=1 인데 지문 파일이 생겼다"
    rc=0; (cd "$d" && env "$v=1" bash "$ES" compare "$s/b" "$s/b" >/dev/null 2>&1) || rc=$?
    assert_eq "$rc" "3" "X5: $v=1 이면 compare 가 exit 3"
  done
}

case_X5_retired_names_do_not_disable() {
  # 은퇴한 이름(e2e 끄기 · 통째 끄기)은 더 듣지 않는다 — 켜도 지문 · 비교 · 부팅이 막히지 않는다.
  # 짝: 남는 차등 테스트 끄기는 같은 호출을 exit 3 으로 막는다(위 · 아래 케이스).
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  fp "$d" "$s/b"
  local v rc
  for v in DEVBREW_QUALITY_GATES_DISABLE_E2E DEVBREW_QUALITY_GATES_DISABLE; do
    rm -f "$s/x" "$d/booted"
    rc=0; (cd "$d" && env "$v=1" bash "$ES" fingerprint --out "$s/x" >/dev/null 2>&1) || rc=$?
    assert_eq "$rc" "0" "X5: 은퇴한 $v=1 은 fingerprint 를 막지 않는다"
    [ -s "$s/x" ] && ok "X5: 은퇴한 $v=1 이어도 지문 파일이 생긴다" || no "X5: 은퇴한 $v=1 이 지문을 막았다"
    rc=0; (cd "$d" && env "$v=1" bash "$ES" compare "$s/b" "$s/b" >/dev/null 2>&1) || rc=$?
    assert_eq "$rc" "0" "X5: 은퇴한 $v=1 은 compare 를 막지 않는다"
    rc=0; (cd "$d" && env "$v=1" bash "$ES" boot --dir "$s" --cmd "touch '$d/booted'" --ready-port 1 --timeout 1 >/dev/null 2>&1) || rc=$?
    [ "$rc" -ne 3 ] && ok "X5: 은퇴한 $v=1 은 boot 를 exit 3 으로 막지 않는다 (rc=$rc)" || no "X5: 은퇴한 $v=1 이 boot 를 exit 3 으로 막았다"
    [ -e "$d/booted" ] && ok "X5: 은퇴한 $v=1 이어도 부팅 명령이 실행된다" || no "X5: 은퇴한 $v=1 인데 부팅 명령이 실행되지 않았다"
    bash "$ES" stop --dir "$s" >/dev/null 2>&1 || true
  done
}

case_X5_only_exact_one_disables() {
  # 양의 짝 — 전체 토큰 일치(E5). `1` 이 아닌 값은 끄지 않는다.
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local rc=0; (cd "$d" && DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=true bash "$ES" fingerprint --out "$s/x" >/dev/null 2>&1) || rc=$?
  assert_eq "$rc" "0" "X5: DISABLE_DIFFERENTIAL_TEST=true 는 끄지 않는다(1 만 끈다)"
}

case_RF3_odd_path_names_are_reported() {
  # Review Focus 3 — 공백 · 한글 · 줄바꿈이 든 경로도 무효 판정과 경로 목록에 나온다.
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  printf 'x\n' >"$d/a b.txt"; printf 'x\n' >"$d/한글.txt"; printf 'x\n' >"$d/$(printf 'n\nl.txt')"
  fp "$d" "$s/b"
  printf 'y\n' >"$d/a b.txt"; printf 'y\n' >"$d/한글.txt"; printf 'y\n' >"$d/$(printf 'n\nl.txt')"
  fp "$d" "$s/a"
  local out rc=0; out=$(cmp_out "$d" "$s/b" "$s/a") || rc=$?
  assert_eq "$rc" "1" "RF3: 이상한 이름의 파일 변경도 무효다"
  assert_grep "$out" '^changed: a b\.txt$' "RF3: 공백 든 경로"
  assert_grep "$out" '^changed: 한글\.txt$' "RF3: 한글 경로"
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "changed: 3" "RF3: 줄바꿈 든 경로까지 셋 다 센다"
}

# ── X1 · AC18 — 판정안은 증거표에서 코드가 낸다 ──────────────────────────────────────
prop() { local f; f="$(mktemp "${TMPDIR:-/tmp}/tmp.XXXXXX")"; printf '%s\n' "$f" >>"$TMPLIST"; printf '%b' "$1" >"$f"; bash "$ES" propose "$f"; }

case_X1_all_met_with_evidence_is_pass() {
  local out; out=$(prop '기대 상태\t판정\t증거\nPOST 201\t충족\tHTTP/1.0 201 Created\nGET 에 apple\t충족\t{"items": ["apple"]}\n')
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "proposal: pass" "X1: 전부 충족이고 증거가 있으면 pass"
}

case_X1_AC18_met_without_evidence_is_unconfirmed() {
  local out; out=$(prop 'POST 201\t충족\tHTTP/1.0 201 Created\nGET 에 apple\t충족\t-\n')
  assert_grep "$out" '^coerced: 2 충족 → 미확인' "X1: 증거 없는 충족은 미확인으로 강제된다"
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "proposal: 미확인" "AC18: 증거 인용 없는 기대 상태가 있고 불충족이 없으면 미확인"
}

case_X1_unmet_is_fail() {
  local out; out=$(prop 'POST 201\t불충족\tHTTP/1.0 400 Bad Request\nGET 에 apple\t충족\t\n')
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "proposal: fail" "X1: 불충족이 하나라도 있으면 fail"
}

case_X1_empty_table_is_not_pass() {
  local out; out=$(prop '기대 상태\t판정\t증거\n')
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "proposal: 미확인" "X1: 기대 상태가 없으면 pass 가 아니라 미확인"
}

case_V8_malformed_table_is_unreadable() {
  local rc=0; prop 'POST 201\t아마도\tx\n' >/dev/null 2>&1 || rc=$?
  assert_eq "$rc" "4" "열거 밖 판정은 exit 4"
  rc=0; prop 'POST 201\t충족\n' >/dev/null 2>&1 || rc=$?
  assert_eq "$rc" "4" "칸 수가 셋이 아니면 exit 4"
}

case_X5_near_miss_values_do_not_disable() {
  # 음의 짝 — 전체 토큰 일치(E5): 공백이 붙은 `1 ` · `01` · `yes` 는 끄지 않는다.
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local v rc
  for v in "1 " "01" "yes"; do
    rm -f "$s/x"
    rc=0; (cd "$d" && env "DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=$v" bash "$ES" fingerprint --out "$s/x" >/dev/null 2>&1) || rc=$?
    assert_eq "$rc" "0" "X5: DISABLE_DIFFERENTIAL_TEST='$v' 는 끄지 않는다"
  done
}

case_X2_exclusion_is_exactly_own_namespace() {
  # 제외 범위는 `.claude/quality-gates/` 하나뿐이다 — 이웃 폴더의 변경은 무효다.
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local sub rc out
  for sub in ".claude/quality-gates-other" ".claude/other"; do
    fp "$d" "$s/b"
    mkdir -p "$d/$sub"; printf 'x\n' >"$d/$sub/x"
    fp "$d" "$s/a"
    rc=0; out=$(cmp_out "$d" "$s/b" "$s/a") || rc=$?
    assert_eq "$rc" "1" "X2: $sub 아래 변경은 무효다"
    assert_grep "$out" "^changed: $sub/x\$" "X2: $sub/x 가 경로 목록에 나온다"
    rm -rf "$d/$sub"
  done
  fp "$d" "$s/b"
  mkdir -p "$d/.claude/quality-gates/anything"; printf 'x\n' >"$d/.claude/quality-gates/anything/y"
  fp "$d" "$s/a"
  rc=0; cmp_out "$d" "$s/b" "$s/a" >/dev/null || rc=$?
  assert_eq "$rc" "0" "X2: .claude/quality-gates/<무엇이든> 아래 변경은 무효가 아니다"
}

# ── X4 · AC20a · AC21 — 띄운 프로세스는 모든 종료 경로에서 내린다 ─────────────────────
left() { pgrep -f "sleep $MARK" | wc -l | tr -d ' '; }

# AC14 · J15 — 지문은 --out 이 <top>/.claude/quality-gates/<sid>/ 아래일 때만 그 세션의 등록된 일회용 사본
# (.claude/worktrees/qg-head-<sid 8자>)을 뺀다. 그 밖의 --out · 같은 폴더의 사용자 worktree 는 새로 빠지지 않는다.
case_AC14_J15_own_copy_excluded_only_for_session_out() {
  local d; d=$(new_repo); [ -n "$d" ] && [ -d "$d" ] || { no "new_repo 실패"; return; }
  local s="$d/.claude/quality-gates/sess0009"; mkdir -p "$s"
  fp "$d" "$s/b"
  git -C "$d" worktree add -q --detach "$d/.claude/worktrees/qg-head-sess0009" HEAD || no "사본 등록 실패"
  fp "$d" "$s/a"
  local out rc=0; out=$(cmp_out "$d" "$s/b" "$s/a") || rc=$?
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "same" "AC14: 세션 폴더의 --out 이면 이 세션의 등록된 사본이 지문에 실리지 않는다"
  assert_eq "$rc" "0" "AC14: 사본이 생겨도 compare 는 exit 0"
  # J15 — --out 이 세션 폴더가 아니면 사본이 지문에 실린다(새로 빼지 않는다).
  fp "$d" "$d/x-after"
  grep -q 'qg-head-sess0009' "$d/x-after" && ok "J15: 세션 폴더가 아닌 --out 은 사본을 빼지 않는다" || no "J15: 사본이 지문에 없다"
  grep -q 'qg-head-sess0009' "$s/a" && no "AC14: 세션 지문에 사본이 실렸다" || ok "AC14: 세션 지문에 사본이 없다(음성 짝)"
  # 사용자 worktree · 다른 세션 이름은 세션 폴더의 --out 이어도 지문에 실린다.
  git -C "$d" worktree add -q --detach "$d/.claude/worktrees/feat-x" HEAD || no "사용자 worktree 등록 실패"
  git -C "$d" worktree add -q --detach "$d/.claude/worktrees/qg-head-zzzzzzzz" HEAD || no "타 세션 사본 등록 실패"
  fp "$d" "$s/c"
  grep -q 'feat-x' "$s/c" && ok "AC14: 사용자 worktree 는 세션 지문에 실린다(양성 대조)" || no "AC14: 사용자 worktree 가 지문에서 빠졌다"
  grep -q 'qg-head-zzzzzzzz' "$s/c" && ok "AC14: 다른 세션 이름의 사본은 세션 지문에 실린다" || no "AC14: 다른 세션 사본이 빠졌다"
}

case_X4_AC21_stop_takes_down_whole_group() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local cmd="(sleep $MARK) & bash -c 'sleep $MARK' & echo ready-$MARK; sleep $MARK"
  local out rc=0; out=$(cd "$d" && bash "$ES" boot --dir "$s" --cmd "$cmd" --ready-log "ready-$MARK" --timeout 10) || rc=$?
  assert_eq "$rc" "0" "X4: 준비 신호(로그 줄)가 오면 exit 0"
  assert_grep "$out" '^ready: pgid=[0-9]+' "X4: ready 줄이 pgid 를 싣는다"
  [ "$(left)" -ge 3 ] && ok "X4: 자식 · 손자 프로세스가 떠 있다(대조)" || no "X4: 대조 실패 — 띄운 프로세스가 $(left)개"
  out=$(bash "$ES" stop --dir "$s"); rc=$?
  assert_eq "$rc" "0" "AC21: stop exit 0"
  assert_grep "$out" '^stopped: pgid=' "AC21: stopped 줄"
  assert_eq "$(left)" "0" "AC21: 정지 뒤 띄운 프로세스가 하나도 남지 않는다"
  out=$(bash "$ES" stop --dir "$s")
  assert_eq "$out" "stopped: none" "X4: 두 번째 stop 은 stopped: none(멱등)"
}

case_boot_tells_why_git_refused() {
  local d plain how where want err rc; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  plain=$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX"); printf '%s\n' "$plain" >>"$TMPLIST"
  for how in "GIT_TEST_ASSUME_DIFFERENT_OWNER=1|$d|dubious ownership" "LC_ALL=C|$plain|not a git repository"; do
    where="${how#*|}"; want="${where#*|}"; where="${where%%|*}"
    rc=0; err=$(cd "$where" && env LC_ALL=C GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 "${how%%|*}" bash "$ES" boot --dir "$s" --cmd "touch '$d/booted'" --ready-port 1 --timeout 1 2>&1 >/dev/null) || rc=$?
    assert_eq "$rc" "4" "boot: git 이 거부하면 exit 4 (${want})"
    assert_contains "$err" "$want" "boot: git 이 댄 까닭을 싣는다 (${want})"
  done
  [ ! -e "$d/booted" ] && ok "boot: 거부됐으면 앱을 띄우지 않는다" || no "boot: 거부됐는데 앱을 띄웠다"
}

case_AC20a_boot_exit_nonzero_is_boot_failed() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local out rc=0; out=$(cd "$d" && bash "$ES" boot --dir "$s" --cmd "echo dying-$MARK; exit 7" --ready-port 1 --timeout 10) || rc=$?
  assert_eq "$rc" "4" "AC20a: 부팅 명령이 비0 이면 exit 4"
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "boot-failed: exit-7" "AC20a: 마지막 줄 boot-failed: exit-7"
  assert_grep "$out" "dying-$MARK" "AC20a: 부팅 출력 끝부분이 증거로 나온다"
  [ ! -e "$s/e2e-app.pgid" ] && ok "AC21: 부팅 실패 뒤 pgid 파일이 없다" || no "AC21: 부팅 실패 뒤 pgid 파일이 남았다"
  assert_not_contains "$out" "stopped:" "AC20a: 정리가 성공하면 그 출력은 보이지 않는다"
}

# ── 부팅 실패 뒤 정리까지 실패하면 그 까닭을 보인다 ────────────────────────────────────
no_ps() {   # 아무것도 내지 않는 ps 를 담은 폴더 — PATH 앞에 두면 시작 시각이 기록되지 않아 정리가 실패한다
  mkdir -p "$1/fakebin"; printf '#!/bin/sh\nexit 0\n' >"$1/fakebin/ps"; chmod +x "$1/fakebin/ps"
  printf '%s\n' "$1/fakebin"
}

case_failed_cleanup_after_boot_exit_is_shown() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local fake; fake=$(no_ps "$d")
  local out rc=0; out=$(cd "$d" && PATH="$fake:$PATH" bash "$ES" boot --dir "$s" --cmd "exit 7" --ready-port 1 --timeout 10) || rc=$?
  assert_eq "$rc" "5" "정리 실패: 부팅 명령이 끝난 뒤 정리까지 실패하면 exit 5"
  assert_grep "$out" '^stop-failed: pgid=' "정리 실패: stop-failed 줄이 출력에 있다"
  assert_not_contains "$out" "stopped:" "정리 실패: 내렸다는 줄은 없다"
}

case_failed_cleanup_with_unreadable_record_is_shown() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local out rc=0; out=$(cd "$d" && bash "$ES" boot --dir "$s" --cmd "until [ -s '$s/e2e-app.pgid' ]; do sleep 0.1; done; echo junk >'$s/e2e-app.pgid'; exit 7" --ready-port 1 --timeout 10) || rc=$?
  assert_eq "$rc" "5" "정리 실패: 기록이 깨졌으면 exit 5"
  assert_contains "$out" "pgid 파일이 판독 불가다" "정리 실패: 기록을 읽지 못했다는 까닭이 출력에 있다"
}

case_failed_cleanup_after_signal_is_shown() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local fake; fake=$(no_ps "$d")
  (cd "$d" && PATH="$fake:$PATH" exec bash "$ES" boot --dir "$s" --cmd "sleep $MARK" --ready-log never-printed --timeout 30 >"$d/out" 2>&1) &
  local bp=$!
  local i=0; while [ ! -s "$s/e2e-app.pgid" ] && [ "$i" -lt 25 ]; do sleep 0.2; i=$((i+1)); done
  sleep 0.5
  kill -TERM "$bp" 2>/dev/null
  local rc=0; wait "$bp" 2>/dev/null || rc=$?
  assert_eq "$rc" "5" "정리 실패: 기다리는 중 TERM 을 받고 정리까지 실패하면 exit 5"
  assert_grep "$(cat "$d/out")" '^stop-failed: pgid=' "정리 실패: 신호를 받은 때도 stop-failed 줄이 출력에 있다"
  # boot 가 내리지 못한 앱은 여기서 기록된 pgid 로 내린다
  local pg; read -r pg _ <"$s/e2e-app.pgid"
  if [[ "$pg" =~ ^[1-9][0-9]+$ ]]; then kill -KILL -- "-$pg" 2>/dev/null; fi
}

case_AC20a_AC21_boot_timeout_leaves_nothing() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local out rc=0; out=$(cd "$d" && bash "$ES" boot --dir "$s" --cmd "sleep $MARK" --ready-log never-printed --timeout 1) || rc=$?
  assert_eq "$rc" "4" "AC20a: 준비 신호가 상한 안에 안 오면 exit 4"
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "boot-failed: timeout-1s" "AC20a: 마지막 줄 boot-failed: timeout-1s"
  assert_eq "$(left)" "0" "AC21: 시간 초과 뒤 띄운 프로세스가 남지 않는다"
}

case_AC21_interrupted_boot_leaves_nothing() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  (cd "$d" && exec bash "$ES" boot --dir "$s" --cmd "sleep $MARK" --ready-log never-printed --timeout 30 >/dev/null 2>&1) &
  local bp=$!
  local i=0; while [ ! -s "$s/e2e-app.pgid" ] && [ "$i" -lt 25 ]; do sleep 0.2; i=$((i+1)); done
  sleep 0.5
  kill -TERM "$bp" 2>/dev/null; wait "$bp" 2>/dev/null
  sleep 1
  assert_eq "$(left)" "0" "AC21: 기다리는 중 boot 가 TERM 을 받아도 띄운 프로세스가 남지 않는다"
}

case_AC21_second_signal_does_not_cut_the_cleanup() {
  # 정리는 하위 셸에서 돈다 — 프로세스 그룹에 신호가 한 번 더 와도 그 셸이 죽어 앱을 남기지 않는다.
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  (cd "$d" && exec python3 -I -c 'import os, sys
os.setsid()
os.execvp("bash", ["bash"] + sys.argv[1:])' "$ES" boot --dir "$s" --cmd "trap 'sleep 2; exit' TERM; echo up; sleep $MARK & wait" \
    --ready-log never-printed --timeout 30 >"$d/out" 2>&1) &
  local bp=$!
  local i=0; while [ ! -s "$s/e2e-app.log" ] && [ "$i" -lt 25 ]; do sleep 0.2; i=$((i+1)); done
  sleep 0.5
  kill -TERM -- "-$bp" 2>/dev/null; sleep 0.7; kill -TERM -- "-$bp" 2>/dev/null
  local rc=0; wait "$bp" 2>/dev/null || rc=$?
  assert_eq "$rc/$(tail -n 1 "$d/out")" "4/boot-failed: interrupted" "AC21: 정리하는 중 TERM 이 또 와도 정리를 마치고 exit 4"
  [ ! -e "$s/e2e-app.pgid" ] && ok "AC21: 신호가 두 번 온 뒤 pgid 파일이 없다" || no "AC21: 신호가 두 번 온 뒤 pgid 파일이 남았다"
}

case_RF1_port_in_use_before_boot_is_boot_failed() {
  # Review Focus 1 — 부팅 전에 이미 열린 포트를 준비 신호로 읽으면 다른 앱을 걷고 pass 를 낸다.
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local port; port=$(python3 -c 'import socket; s = socket.socket(); s.bind(("127.0.0.1", 0)); print(s.getsockname()[1])')
  python3 -c 'import socket, sys, time
s = socket.socket(); s.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
s.bind(("127.0.0.1", int(sys.argv[1]))); s.listen(); time.sleep(float(sys.argv[2]))' "$port" "$MARK" &
  local squatter=$!
  sleep 0.5
  local out rc=0; out=$(cd "$d" && bash "$ES" boot --dir "$s" --cmd "touch '$d/booted'; sleep $MARK" --ready-port "$port" --timeout 5) || rc=$?
  assert_eq "$rc" "4" "RF1: 부팅 전에 이미 열린 포트는 exit 4"
  assert_grep "$out" '^boot-failed: port-in-use' "RF1: 사유가 port-in-use"
  [ ! -e "$d/booted" ] && ok "RF1: 부팅 명령을 실행하지 않았다" || no "RF1: 포트가 남의 것인데 부팅 명령을 실행했다"
  kill "$squatter" 2>/dev/null; wait "$squatter" 2>/dev/null
}

case_RF2_AC21_launcher_exiting_early_leaves_nothing() {
  # Review Focus 2 — 리더가 자식을 남기고 0 으로 먼저 끝나는 런처. 준비 신호 전 리더 종료는 부팅 실패이고,
  # 그룹에 남은 자식도 내린다.
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local out rc=0; out=$(cd "$d" && bash "$ES" boot --dir "$s" --cmd "(sleep $MARK &) ; exit 0" --ready-log never-printed --timeout 5) || rc=$?
  assert_eq "$rc" "4" "RF2: 준비 신호 전에 리더가 끝나면 exit 4"
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "boot-failed: exit-0" "RF2: 사유가 exit-0"
  sleep 0.5
  assert_eq "$(left)" "0" "RF2: 리더가 남긴 자식도 내려간다"
}

case_X4_second_boot_with_a_record_is_refused() {
  # 앞 부팅의 기록이 있는데 다시 띄우면 그 기록이 덮여 앞 앱을 내릴 길이 사라진다.
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  printf '424242 Thu Jan  1 00:00:00 1970\n' >"$s/e2e-app.pgid"
  local rc=0; (cd "$d" && bash "$ES" boot --dir "$s" --cmd "touch '$d/booted'" --ready-log x --timeout 5 >/dev/null 2>&1) || rc=$?
  assert_eq "$rc" "2" "M7: 기록이 있는데 다시 boot 하면 exit 2"
  [ ! -e "$d/booted" ] && ok "M7: 두 번째 부팅 명령을 실행하지 않았다" || no "M7: 기록이 있는데 부팅 명령을 실행했다"
  assert_eq "$(cat "$s/e2e-app.pgid")" "424242 Thu Jan  1 00:00:00 1970" "M7: 앞 부팅의 기록이 그대로다"
}

case_X4_stop_refuses_unsafe_pgid() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  printf '1 x\n' >"$s/e2e-app.pgid"
  local rc=0; bash "$ES" stop --dir "$s" >/dev/null 2>&1 || rc=$?
  assert_eq "$rc" "5" "X4: pgid 1 로는 kill 하지 않는다(exit 5)"
}

setsid_victim() {   # 자기 그룹의 리더로 $MARK 표지 sleep 을 띄운다 — 전역 VICTIM 에 pid
  rm -f "$1.pid"
  python3 -c 'import os, sys
os.setsid()
open(sys.argv[2], "w").write(str(os.getpid()))
os.execvp("sleep", ["sleep", sys.argv[1]])' "$MARK" "$1.pid" >/dev/null 2>&1 &
  local i=0; while [ ! -s "$1.pid" ] && [ "$i" -lt 25 ]; do sleep 0.1; i=$((i+1)); done
  VICTIM=$(cat "$1.pid")
}

case_X4_stop_skips_reused_pid() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  setsid_victim "$d/v"
  printf '%s %s\n' "$VICTIM" "Thu Jan  1 00:00:00 1970" >"$s/e2e-app.pgid"
  local out; out=$(bash "$ES" stop --dir "$s")
  assert_grep "$out" '^stopped: none \(pid ' "X4: 시작 시각이 다르면 재사용된 pid 로 보고 죽이지 않는다"
  kill -0 "$VICTIM" 2>/dev/null && ok "X4: 무관한 프로세스가 살아 있다" || no "X4: 무관한 프로세스를 죽였다"
  kill "$VICTIM" 2>/dev/null
}

case_X4_stop_refuses_when_start_time_unknown() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  setsid_victim "$d/v"
  printf '%s\n' "$VICTIM" >"$s/e2e-app.pgid"
  local rc=0; bash "$ES" stop --dir "$s" >/dev/null 2>&1 || rc=$?
  assert_eq "$rc" "5" "I2: 시작 시각 없는 기록은 살아 있는 리더를 죽이지 않고 exit 5"
  kill -0 "$VICTIM" 2>/dev/null && ok "I2: 프로세스가 살아 있다" || no "I2: 시작 시각을 모르는데 죽였다"
  [ -s "$s/e2e-app.pgid" ] && ok "I2: 기록이 남는다" || no "I2: 기록이 지워졌다"
  kill "$VICTIM" 2>/dev/null
}

case_X4_stop_refuses_unreadable_records() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345" v rc
  for v in "0 x" "-5 x" "01 x" "99999999999 x" "12345678 x"; do
    printf '%s\n' "$v" >"$s/e2e-app.pgid"; rc=0
    bash "$ES" stop --dir "$s" >/dev/null 2>&1 || rc=$?
    assert_eq "$rc" "5" "m7: 기록 '$v' 는 판독 불가(exit 5)"
  done
}

case_I1_m4_bad_timeout_and_port_refused_before_launch() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345" rc
  rc=0; (cd "$d" && DEVBREW_QUALITY_GATES_E2E_BOOT_TIMEOUT=09 bash "$ES" boot --dir "$s" --cmd "touch '$d/booted'" --ready-log x >/dev/null 2>&1) || rc=$?
  assert_eq "$rc" "2" "I1: 환경 변수 09 는 exit 2"
  rc=0; (cd "$d" && bash "$ES" boot --dir "$s" --cmd "touch '$d/booted'" --ready-log x --timeout 08 >/dev/null 2>&1) || rc=$?
  assert_eq "$rc" "2" "I1: --timeout 08 은 exit 2"
  rc=0; (cd "$d" && bash "$ES" boot --dir "$s" --cmd "touch '$d/booted'" --ready-port 70000 >/dev/null 2>&1) || rc=$?
  assert_eq "$rc" "2" "m4: --ready-port 70000 은 exit 2"
  rc=0; (cd "$d" && bash "$ES" boot --dir "$s" --cmd "touch '$d/booted'" --ready-port 0 >/dev/null 2>&1) || rc=$?
  assert_eq "$rc" "2" "m4: --ready-port 0 은 exit 2"
  [ ! -e "$d/booted" ] && [ ! -e "$s/e2e-app.pgid" ] && ok "I1: 아무것도 띄우지 않았고 기록도 없다" || no "I1: 잘못된 값인데 띄웠다"
}

case_X5_AC20_kill_switch_refuses_boot() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local v rc
  for v in DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST; do
    rm -f "$d/booted"
    rc=0; (cd "$d" && env "$v=1" bash "$ES" boot --dir "$s" --cmd "touch '$d/booted'" --ready-port 1 >/dev/null 2>&1) || rc=$?
    assert_eq "$rc" "3" "X5: $v=1 이면 boot 가 exit 3"
    [ ! -e "$d/booted" ] && ok "X5: $v=1 이면 부팅 명령이 실행되지 않는다" || no "X5: $v=1 인데 부팅 명령이 실행됐다"
  done
}

# ── X2 — 걷는 사이 리포 안의 before 지문을 고쳐 써도 드러난다 ─────────────────────────
case_X2_before_fingerprint_rewrite_is_caught() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345"
  local out want rc
  out=$(cd "$d" && bash "$ES" fingerprint --out "$s/b")
  want=$(printf '%s\n' "$out" | sed -n 's/^sha256: //p')
  assert_eq "$(printf '%s\n' "$out" | tail -n 1)" "sha256: $(shasum -a 256 "$s/b" | cut -d' ' -f1)" "X2: fingerprint 의 마지막 줄이 지문 파일의 sha256"
  # 양성 짝 — 손대지 않은 before 는 같은 값이라 same
  printf 'changed\n' >>"$d/a.txt"; fp "$d" "$s/a"; git -C "$d" checkout -q -- a.txt; fp "$d" "$s/a"
  rc=0; out=$(cmp_out "$d" --before-sha256 "$want" "$s/b" "$s/a") || rc=$?
  assert_eq "$rc/$(printf '%s\n' "$out" | tail -n 1)" "0/same" "X2: before 가 그대로면 해시를 넘겨도 same"
  # 걷는 사이 추적 파일을 고치고, before 를 그 상태로 다시 써서 감춘다
  printf 'changed\n' >>"$d/a.txt"; fp "$d" "$s/b"; fp "$d" "$s/a"
  rc=0; out=$(cmp_out "$d" "$s/b" "$s/a") || rc=$?
  assert_eq "$rc" "0" "X2 전제: 해시 없이는 고쳐 쓴 before 가 same 으로 통과한다"
  rc=0; out=$(cmp_out "$d" --before-sha256 "$want" "$s/b" "$s/a") || rc=$?
  assert_eq "$rc/$(printf '%s\n' "$out" | tail -n 1)" "1/changed: 1" "X2: 해시를 넘기면 고쳐 쓴 before 가 changed 로 드러난다"
  assert_contains "$out" "changed: before 지문 파일" "X2: 무엇이 바뀌었는지 밝힌다"
  rc=0; (cd "$d" && bash "$ES" compare --before-sha256 NOTHEX "$s/b" "$s/a" >/dev/null 2>&1) || rc=$?
  assert_eq "$rc" "2" "X2: 형식 밖 해시는 exit 2"
  # UTF-8 이 아닌 로케일 — 한국어 줄을 못 찍고 죽어 rc 1(=changed)인데 마지막 줄이 없으면 E3 가 판정안으로 흘린다
  local loc; loc=$(locale -a 2>/dev/null | grep -ixE 'en_US\.iso-?8859-?15' | sed -n 1p)   # 맥은 ISO8859-15, 리눅스는 iso885915 로 적는다
  if [ -n "$loc" ]; then
    rc=0; out=$(cd "$d" && LC_ALL="$loc" LANG="$loc" bash "$ES" compare --before-sha256 "$want" "$s/b" "$s/a" 2>/dev/null) || rc=$?
    assert_eq "$rc/$(printf '%s\n' "$out" | tail -n 1)" "1/changed: 1" "X2: UTF-8 아닌 로케일에서도 고쳐 쓴 before 가 changed 로 드러난다"
  else
    echo "  SKIP: X2 UTF-8 아닌 로케일 — en_US.ISO8859-15 로케일이 없다"
  fi
}

# compare 본문에서 예상 못 한 예외가 나도 rc 1(=changed)로 새지 않는다 — 4 다
case_X2_compare_unexpected_error_is_4_not_1() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345" rc out
  # 경로 칸이 JSON 이지만 해시할 수 없는 값(목록) — load() 가 잡지 않는 TypeError 로 excepthook 까지 간다
  fp "$d" "$s/a"; printf 'e2e-fingerprint v1\nhead abc\ntracked d1 [1]\n' > "$s/b"
  rc=0; out=$(cd "$d" && bash "$ES" compare "$s/b" "$s/a" 2>/dev/null) || rc=$?
  assert_eq "$rc" "4" "X2: compare 의 예상 못 한 예외는 exit 4 — 1(changed)로 새지 않는다"
  assert_not_contains "$out" "changed:" "X2: 죽은 compare 는 changed 줄을 내지 않는다"
}

case_X2_compare_read_failure_is_4() {
  local d; d=$(new_repo); local s="$d/.claude/quality-gates/sid12345" rc
  fp "$d" "$s/b"; mkdir -p "$s/a"   # after 자리가 디렉토리 — 읽기에서 IsADirectoryError(load 가 잡는다)
  rc=0; (cd "$d" && bash "$ES" compare "$s/b" "$s/a" >/dev/null 2>&1) || rc=$?
  assert_eq "$rc" "4" "X2: 판독 실패는 exit 4"
}

for c in $(declare -F | awk '{print $3}' | grep '^case_'); do
  note "── $c"
  "$c"
done
finish
