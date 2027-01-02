#!/usr/bin/env bash
# qg 실행 임시 폴더(RV)는 실행이 어떻게 끝나든 지운다 (#392).
#
# 막는 실패: Step 3 이 실행마다 RV 를 만들고 지우지 않아, 시스템 임시 폴더에 `angles.txt · findings.yaml ·
# intent-src.txt` 가 든 `tmp.*` 폴더가 쌓였다(2026-12-08 측정 1,742개 중 다수). RV 는 여러 펜스(Bash 호출)가
# 이어 쓰므로 trap 으로 못 지운다 — 경로를 세션 폴더의 run-tmp.txt 에 적고, Final verdict 의 「실행 임시 폴더
# 지우기」 펜스와 다음 실행의 P2 가 run_cleanup.sh 로 지운다. 지우는 쪽은 경로의 마지막 이름이 qg-run. 으로 시작하는 폴더만
# 지운다 — 손상되거나 잘못 채운 기록으로 엉뚱한 폴더를 지우지 않는다.
#
# 케이스: rv_records_path · rv_remove_deletes_and_clears · rv_remove_noop_without_record ·
#         rv_guard_refuses_foreign_dir · p2_sweeps_stale_rv
#
# 지우지 못한 폴더와 링크인 기록은 경로와 까닭을 한 줄로 알리고 실행을 잇는다. 만들기 펜스는 앞 폴더를 지우고 새로
# 만든다 — 두 번 돌면 앞 폴더의 기록을 잃어 아무도 지우지 못하던 것을 막는다. 이 케이스들은 bash 와 zsh(있으면)
# 양쪽에서 돌린다 — Bash 도구의 셸은 zsh 다.
#
# 케이스: rv_remove_failure_reported · rv_parent_shut_reported · rv_missing_silent · rv_link_reported · rv_created_twice · rv_created_twice_first_stuck ·
#         one_function_for_three_callers
#
# 차등 테스트의 메모도 RV 안에 만들어 같은 정리가 치운다. 메모 지우기의 자리 검사는 TMPDIR 바로 아래만 받으므로
# 만드는 펜스(D0)와 지우는 스크립트(run_cleanup.sh finish)가 같은 폴더를 TMPDIR 로 준다. 메모는 공유 임시 폴더로 되돌아가지 않는다.
#
# 케이스: memo_lives_in_run_tmp · memo_dropped_at_end · memo_of_dead_run_swept ·
#         memo_refused_without_run_tmp · memo_drop_without_run_tmp
set -u
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$REPO/shared/tests/assert.sh"
BODY="$REPO/plugins/quality-gates/skills/quality-pipeline/SKILL.md"
. "$REPO/plugins/quality-gates/tests/lib/reconstruct-skill.sh"
SKILLF="$(reconstruct_skill_md "$BODY" differential-test.md)" || { echo "FAIL: 본문과 단계 파일을 되붙이지 못했다 — 아래 확인이 공허하다"; exit 1; }
QGP="$REPO/plugins/quality-gates"
FENCE="$REPO/plugins/quality-gates/tests/lib/skill_fence.py"
PROCF="$REPO/plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
RV_MARK='"$QG/scripts/run_start.sh" tmp --session "<session-id>" <<'
RM_MARK='"$QG/scripts/run_cleanup.sh" finish --session "<session-id>" --memo '
STOP_MARK='"$QG/scripts/run_cleanup.sh" stop --session "<session-id>" --memo '
P2_MARK='"$QG/scripts/run_start.sh" open --session "<session-id>" -- $ARGUMENTS'
REFUSE='[quality-gates] 실행 임시 폴더 기록이 qg-run. 폴더를 가리키지 않아 지우지 않았다 — '

T="$(mktemp -d "${TMPDIR:-/tmp}/qg-runtmp-test.XXXXXX")" || exit 1
trap 'chmod -R u+rwx "$T" 2>/dev/null; rm -f "$SKILLF"; rm -rf "$T"' EXIT
SHELLS="bash"
if command -v zsh >/dev/null 2>&1; then SHELLS="bash zsh"; else echo "  SKIP: 임시 폴더 정리 펜스(zsh) — zsh 가 없다"; fi
RUN_SH=bash   # 펜스를 돌리는 셸
SID="runtmp01"
G="$T/repo"; mkdir -p "$G" "$T/td"
git -C "$G" init -q && git -C "$G" -c user.email=t@t -c user.name=t commit -q --allow-empty -m init
RDIR="$G/.claude/quality-gates/$SID"; mkdir -p "$RDIR"
printf '# 설계\n' > "$RDIR/intent.md"

# rm_run <이름> — 실행 임시 폴더만 지우는 부름을 Bash 도구처럼 $RUN_SH 에서 부른다.
rm_run() {
  printf '"%s/scripts/run_cleanup.sh" run-tmp --session "%s"\n' "$QGP" "$SID" > "$T/$1.sh"
  ( cd "$G" && TMPDIR="$T/td" "$RUN_SH" "$T/$1.sh" ) > "$T/$1.out" 2> "$T/$1.err"
}

# fence_run <표지> <스크립트 이름> [--sub 옛 새]... — 펜스를 뽑아 채워 임시 리포에서 돌린다(stdout · stderr 따로).
fence_run() {
  local m="$1" n="$2"; shift 2
  python3 "$FENCE" "$SKILLF" "$m" --sub '<session-id>' "$SID" "$@" > "$T/$n.sh" || { echo "FENCE-EXTRACT-FAILED" > "$T/$n.err"; : > "$T/$n.out"; return 99; }
  ( cd "$G" && TMPDIR="$T/td" CLAUDE_PLUGIN_ROOT="$QGP" CLAUDE_CODE_SESSION_ID="$SID" "$RUN_SH" "$T/$n.sh" ) > "$T/$n.out" 2> "$T/$n.err"
}

# memo_run <표지> <스크립트 이름> <자리표> <값> — 차등 테스트 절차의 메모 펜스를 채워 임시 리포에서 돌린다.
memo_run() {
  python3 "$FENCE" "$PROCF" "$1" --sub "$3" "$4" | sed "s/<session-id>/$SID/g" > "$T/$2.sh"
  [ -s "$T/$2.sh" ] || { echo "FENCE-EXTRACT-FAILED" > "$T/$2.err"; : > "$T/$2.out"; return 99; }
  ( cd "$G" && TMPDIR="$T/td" CLAUDE_PLUGIN_ROOT="$QGP" bash "$T/$2.sh" ) > "$T/$2.out" 2> "$T/$2.err"
}
memo_init() { memo_run 'memo-init "<project_dir>"' "$1" '<project_dir>' "$G"; }
memo_drop() { fence_run "$RM_MARK" "$1" --sub '<메모 경로 · 없음 · 모름>' "$2"; }   # 실행 끝의 펜스
new_rv() { fence_run "$RV_MARK" "$1" --sub '<8 hex>' 0a1b2c3d --sub '<P3 에서 찍은 intent: 줄 — 한 줄, 글자 그대로>' 'intent: spec docs/x.md — 설계'; }

note "── rv_records_path"
new_rv rv
assert_eq "$?" "0" "RV 펜스가 rc 0 으로 끝난다"
RVD="$(sed -n 's/^RV: //p' "$T/rv.out" | tail -1)"
assert_eq "$(cat "$RDIR/run-tmp.txt" 2>/dev/null)" "$RVD" "run-tmp.txt 에 RV 경로가 적혔다"
case "${RVD##*/}" in qg-run.?*) ok "RV 의 마지막 이름이 qg-run. 으로 시작한다" ;; *) no "RV 이름이 qg-run. 꼴이 아니다: ${RVD:-없음}" ;; esac
case "$RVD" in "$T/td/"*) ok "RV 는 TMPDIR 아래다" ;; *) no "RV 가 TMPDIR 밖이다: ${RVD:-없음}" ;; esac
[ -n "$RVD" ] && [ -d "$RVD" ] && ok "RV 폴더가 있다" || no "RV 폴더가 없다"

note "── rv_remove_deletes_and_clears"
rm_run rm1
assert_eq "$?" "0" "지우는 펜스가 rc 0"
[ -n "$RVD" ] && [ ! -e "$RVD" ] && ok "RV 폴더를 지웠다" || no "RV 폴더가 남았다: ${RVD:-없음}"
[ ! -e "$RDIR/run-tmp.txt" ] && ok "run-tmp.txt 를 지웠다" || no "run-tmp.txt 가 남았다"
assert_eq "$(cat "$T/rm1.out")" "run-tmp: removed" "지웠다는 한 줄을 낸다"

note "── rv_remove_noop_without_record"
rm_run rm2
assert_eq "$?" "0" "기록이 없어도 rc 0"
assert_eq "$(cat "$T/rm2.out" "$T/rm2.err")" "" "기록이 없으면 아무것도 내지 않는다"

note "── rv_guard_refuses_foreign_dir"
mkdir -p "$T/keepme"; : > "$T/keepme/f"
printf '%s\n' "$T/keepme" > "$RDIR/run-tmp.txt"
rm_run rm3
assert_eq "$?" "0" "거부해도 rc 0"
[ -f "$T/keepme/f" ] && ok "qg-run. 이 아닌 폴더는 지우지 않는다" || no "qg-run. 이 아닌 폴더를 지웠다"
assert_eq "$(cat "$T/rm3.err")" "${REFUSE}$T/keepme" "거부 줄을 낸다"
[ ! -e "$RDIR/run-tmp.txt" ] && ok "거부한 기록도 지운다(다음 실행이 같은 거부를 되풀이하지 않는다)" || no "거부한 기록이 남았다"

note "── p2_sweeps_stale_rv"
STALE="$T/td/qg-run.stale1"; mkdir -p "$STALE"; : > "$STALE/angles.txt"
printf '%s\n' "$STALE" > "$RDIR/run-tmp.txt"
fence_run "$P2_MARK" p2 --sub '$ARGUMENTS' ''
p2rc=$?
[ "$p2rc" -eq 0 ] && ok "P2 펜스가 rc 0" || { no "P2 펜스 rc $p2rc"; sed 's/^/      /' "$T/p2.err" | head -5; }
[ ! -e "$STALE" ] && ok "P2 가 앞 실행이 남긴 RV 를 지웠다" || no "P2 뒤에도 앞 실행의 RV 가 남았다"
[ ! -e "$RDIR/run-tmp.txt" ] && ok "P2 뒤 run-tmp.txt 가 없다" || no "P2 뒤 run-tmp.txt 가 남았다"

# stick <폴더> — 권한 500 폴더와 파일을 넣어 지울 수 없게 한다. unstick <폴더> 가 되돌리고 치운다.
# 파일 이름의 글자 `\n` 은 rm 오류에 그대로 실린다 — zsh 의 echo 로 내면 두 줄이 된다.
stick() { mkdir -p "$1/locked" && : > "$1/locked/a\\nb" && chmod 500 "$1/locked"; }
unstick() { chmod 700 "$1/locked" && rm -rf "$1"; }
# rm 오류에도 이 경로로 시작하는 파일 경로가 들므로, 폴더의 경로는 바로 뒤의 빈칸까지 견준다.
line_count() { wc -l < "$1" | tr -d ' '; }

NEIGHBOR="$T/td/qg-run.other1"; mkdir -p "$NEIGHBOR"; : > "$NEIGHBOR/f"
IS_ROOT=0; [ "$(id -u)" = 0 ] && IS_ROOT=1   # root 는 권한을 넘어 지운다 — 못 지우는 케이스를 만들 수 없다
for RUN_SH in $SHELLS; do
  if [ "$IS_ROOT" = 1 ]; then
    echo "  SKIP: rv_remove_failure_reported (${RUN_SH}) — root 는 권한을 넘어 지운다"
    echo "  SKIP: rv_parent_shut_reported (${RUN_SH}) — root 는 권한을 넘어 지운다"
  else
  note "── rv_remove_failure_reported ($RUN_SH)"
  STUCK="$T/td/qg-run.stuck1"; stick "$STUCK"
  printf '%s\n' "$STUCK" > "$RDIR/run-tmp.txt"
  rm_run rm4
  assert_eq "$?" "0" "지우지 못해도 rc 0"
  assert_not_contains "$(cat "$T/rm4.out")" "run-tmp: removed" "지웠다고 하지 않는다"
  assert_eq "$(line_count "$T/rm4.err")" "1" "stderr 가 한 줄이다"
  assert_contains "$(cat "$T/rm4.err")" "$STUCK " "지우지 못한 폴더의 절대 경로를 낸다"
  assert_contains "$(cat "$T/rm4.err")" "Permission denied" "지우지 못한 까닭을 낸다"
  [ ! -e "$RDIR/run-tmp.txt" ] && ok "기록은 지운다" || no "기록이 남았다"
  unstick "$STUCK"

  # 상위 폴더에 들어갈 수 없으면 -L 도 -d 도 거짓이다. 없는 폴더와 달리 지우지 못했다고 알린다
  note "── rv_parent_shut_reported ($RUN_SH)"
  SHUT="$T/td/shut/qg-run.in1"; mkdir -p "$SHUT"; : > "$SHUT/f"; chmod 000 "$T/td/shut"
  printf '%s\n' "$SHUT" > "$RDIR/run-tmp.txt"
  rm_run rm7
  assert_eq "$?:$(cat "$T/rm7.out")" "0:" "rc 0 이고 지웠다고 하지 않는다"
  assert_eq "$(line_count "$T/rm7.err")" "1" "stderr 가 한 줄이다"
  assert_contains "$(cat "$T/rm7.err")" "$SHUT " "폴더의 절대 경로를 낸다"
  assert_contains "$(cat "$T/rm7.err")" "Permission denied" "까닭을 낸다"
  [ ! -e "$RDIR/run-tmp.txt" ] && ok "기록은 지운다" || no "기록이 남았다"
  chmod 700 "$T/td/shut"; [ -f "$SHUT/f" ] && ok "폴더는 그대로다" || no "폴더를 건드렸다"
  rm -rf "$T/td/shut"
  fi

  note "── rv_missing_silent ($RUN_SH)"
  for gone in "$T/td/qg-run.gone2" "$T/td/none/qg-run.gone3"; do
    printf '%s\n' "$gone" > "$RDIR/run-tmp.txt"
    rm_run rm8
    assert_eq "$?:$(cat "$T/rm8.out" "$T/rm8.err")" "0:" "이미 없는 폴더면 아무것도 내지 않는다(${gone#"$T/td/"})"
  done
  : > "$T/td/qg-run.file1"; printf '%s\n' "$T/td/qg-run.file1" > "$RDIR/run-tmp.txt"
  rm_run rm9; [ -f "$T/td/qg-run.file1" ] && ok "폴더가 아닌 파일은 지우지 않는다" || no "폴더가 아닌 파일을 지웠다"
  rm -f "$T/td/qg-run.file1"

  note "── rv_link_reported ($RUN_SH)"
  LTARGET="$T/link-target"; mkdir -p "$LTARGET"; : > "$LTARGET/f"
  LINK="$T/td/qg-run.link1"; ln -s "$LTARGET" "$LINK"
  printf '%s\n' "$LINK" > "$RDIR/run-tmp.txt"
  rm_run rm5
  assert_eq "$?" "0" "링크여도 rc 0"
  assert_eq "$(cat "$T/rm5.out")" "" "지웠다고 하지 않는다"
  assert_eq "$(line_count "$T/rm5.err")" "1" "stderr 가 한 줄이다"
  assert_contains "$(cat "$T/rm5.err")" "$LINK" "링크의 경로를 낸다"
  assert_contains "$(cat "$T/rm5.err")" "링크" "링크라는 까닭을 낸다"
  [ -L "$LINK" ] && [ -f "$LTARGET/f" ] && ok "링크도 링크의 대상도 그대로다" || no "링크나 링크의 대상을 건드렸다"
  [ ! -e "$RDIR/run-tmp.txt" ] && ok "기록은 지운다" || no "기록이 남았다"
  rm -f "$LINK"

  note "── rv_created_twice ($RUN_SH)"
  new_rv tw1; assert_eq "$?" "0" "준비: 첫 폴더를 만들었다"
  RV1="$(sed -n 's/^RV: //p' "$T/tw1.out")"
  [ -n "$RV1" ] && [ -d "$RV1" ] && ok "준비: 첫 폴더가 있다" || no "준비: 첫 폴더가 없다: ${RV1:-없음}"
  new_rv tw2; assert_eq "$?" "0" "두 번째도 rc 0"
  RV2="$(sed -n 's/^RV: //p' "$T/tw2.out")"
  [ -n "$RV1" ] && [ ! -e "$RV1" ] && ok "첫 폴더를 지웠다" || no "첫 폴더가 남았다: ${RV1:-없음}"
  [ -n "$RV2" ] && [ -s "$RV2/intent-src.txt" ] && ok "둘째 폴더와 그 의도 원본이 있다" || no "둘째 폴더가 없다: ${RV2:-없음}"
  assert_eq "$(cat "$RDIR/run-tmp.txt" 2>/dev/null)" "$RV2" "run-tmp.txt 는 둘째 경로다"

  if [ "$IS_ROOT" = 1 ]; then echo "  SKIP: rv_created_twice_first_stuck (${RUN_SH}) — root 는 권한을 넘어 지운다"; continue; fi
  note "── rv_created_twice_first_stuck ($RUN_SH)"
  stick "$RV2"
  new_rv tw3; assert_eq "$?" "0" "앞 폴더를 지우지 못해도 rc 0"
  RV3="$(sed -n 's/^RV: //p' "$T/tw3.out")"
  assert_contains "$(cat "$T/tw3.err")" "$RV2 " "지우지 못한 앞 폴더의 경로를 낸다"
  [ -n "$RV3" ] && [ "$RV3" != "$RV2" ] && [ -s "$RV3/intent-src.txt" ] && ok "새 폴더를 만들었다" || no "새 폴더가 없다: ${RV3:-없음}"
  assert_eq "$(cat "$RDIR/run-tmp.txt" 2>/dev/null)" "$RV3" "run-tmp.txt 는 새 경로다"
  unstick "$RV2"
  rm_run rm6; assert_eq "$(cat "$T/rm6.out")" "run-tmp: removed" "새 폴더는 실행 끝에 지워진다"
done
RUN_SH=bash
[ -f "$NEIGHBOR/f" ] && ok "기록에 없는 qg-run. 폴더는 그대로다" || no "기록에 없는 폴더를 지웠다"

note "── one_function_for_three_callers"
# 준비(P2) · 만들기 · 실행 끝의 세 부름이 모두 run_cleanup.sh 의 한 함수를 지난다 — 같은 기록에 같은 줄을 낸다
CLEAN="$(cat "$QGP/scripts/run_cleanup.sh")"; START="$(cat "$QGP/scripts/run_start.sh")"
assert_eq "$(printf '%s\n' "$CLEAN" | grep -c '^remove_run_tmp() {$'):$(printf '%s\n' "$CLEAN" | grep -c 'rm -rf -- ')" "1:1" "폴더를 지우는 줄은 그 함수 안의 한 줄이다"
assert_eq "$(printf '%s\n' "$START" | grep -cF '"$HERE/run_cleanup.sh" run-tmp --session "$SID"')" "2" "run_start.sh 의 두 부름(open · tmp)이 run_cleanup.sh 를 부른다"
assert_not_contains "$(cat "$SKILLF")" '"$RD/run-tmp.txt"' "본문의 펜스는 기록을 스스로 읽거나 지우지 않는다"
for via in p2 만들기 "실행 끝"; do
  printf '%s\n' "$T/keepme" > "$RDIR/run-tmp.txt"
  case "$via" in
    p2) fence_run "$P2_MARK" one --sub '$ARGUMENTS' '' ;;
    만들기) new_rv one ;;
    *) memo_drop one 없음 ;;
  esac
  assert_contains "$(cat "$T/one.err")" "${REFUSE}$T/keepme" "$via: 같은 거부 줄을 낸다"
  [ -f "$T/keepme/f" ] && ok "$via: 그 폴더는 그대로다" || no "$via: qg-run. 이 아닌 폴더를 지웠다"
  [ "$via" != 만들기 ] || rm_run one
done

note "── memo_lives_in_run_tmp"
new_rv rv2
assert_eq "$?" "0" "준비: 실행 임시 폴더를 만들었다"
RVD="$(cat "$RDIR/run-tmp.txt" 2>/dev/null)"
RVR="$(cd "${RVD:-/nonexistent}" 2>/dev/null && pwd -P)"
memo_init init1
assert_eq "$?" "0" "메모 만들기 펜스가 rc 0"
MEMO="$(cat "$T/init1.out")"
[ -n "$MEMO" ] && [ -d "$MEMO" ] && ok "낸 경로에 메모가 있다" || no "메모가 없다: ${MEMO:-없음}"
assert_eq "${MEMO%/*}" "${RVR:-실행 임시 폴더 없음}" "메모의 부모가 run-tmp.txt 의 폴더다"
assert_eq "$(find "$T/td" -maxdepth 1 -name 'qg-memo.*')" "" "공유 임시 폴더 바로 아래에 메모가 없다"

note "── memo_dropped_at_end"
: > "${MEMO:-$T/none}/baseline-shell.tsv"
case "$MEMO" in "${RVR:-실행 임시 폴더 없음}"/*) ok "지우기 전의 메모가 실행 임시 폴더 안에 있다" ;; *) no "지우기 전의 메모가 실행 임시 폴더 밖이다: ${MEMO:-없음}" ;; esac
memo_drop drop1 "$MEMO"
assert_eq "$?:$(cat "$T/drop1.err")" "0:" "실행 끝의 펜스가 rc 0 이고 메모의 자리 검사가 거부하지 않는다"
[ -n "$MEMO" ] && [ ! -e "$MEMO" ] && ok "메모를 지웠다" || no "메모가 남았다: ${MEMO:-없음}"
[ -n "$RVD" ] && [ ! -e "$RVD" ] && ok "실행 임시 폴더도 지웠다" || no "실행 임시 폴더가 남았다: ${RVD:-없음}"
if [ "$IS_ROOT" = 0 ]; then   # 메모는 폴더와 함께가 아니라 따로, 먼저 지운다
  new_rv rv3; RVD="$(cat "$RDIR/run-tmp.txt")"; memo_init init4; MEMO="$(cat "$T/init4.out")"; stick "$RVD"
  memo_drop drop4 "$MEMO"
  assert_eq "$?" "2" "폴더를 지우지 못하면 rc 2"
  [ -n "$MEMO" ] && [ ! -e "$MEMO" ] && [ -d "$RVD" ] && ok "폴더를 지우지 못해도 메모는 지웠다" || no "메모가 남았다: ${MEMO:-없음}"
  unstick "$RVD"
else
  echo "  SKIP: memo_dropped_at_end · 지우지 못한 폴더 — root 는 권한을 넘어 지운다"
fi

note "── memo_of_dead_run_swept"
new_rv rv4; RVD="$(cat "$RDIR/run-tmp.txt")"
OTHER="$T/td/qg-memo.other1"; mkdir -p "$OTHER"; : > "$OTHER/.qg-memo"
memo_init init2
MEMO="$(cat "$T/init2.out")"
[ -n "$MEMO" ] && [ -d "$MEMO" ] && ok "준비: 메모를 만들고 아무것도 지우지 않았다" || no "준비: 메모가 없다"
fence_run "$P2_MARK" p2b --sub '$ARGUMENTS' ''
assert_eq "$?" "0" "다음 시작의 P2 펜스가 rc 0"
[ -n "$MEMO" ] && [ ! -e "$MEMO" ] && ok "다음 시작이 죽은 실행의 메모를 치웠다" || no "죽은 실행의 메모가 남았다: ${MEMO:-없음}"
[ -n "$RVD" ] && [ ! -e "$RVD" ] && ok "다음 시작이 실행 임시 폴더를 치웠다" || no "실행 임시 폴더가 남았다: ${RVD:-없음}"
[ -f "$OTHER/.qg-memo" ] && ok "공유 임시 폴더에 있던 남의 메모는 그대로다" || no "남의 메모를 지웠다"

note "── memo_refused_without_run_tmp"
for rec in 없음 "빈 기록" "없는 폴더"; do
  case "$rec" in
    없음) rm -f "$RDIR/run-tmp.txt" ;;
    "빈 기록") : > "$RDIR/run-tmp.txt" ;;
    "없는 폴더") printf '%s\n' "$T/td/qg-run.gone1" > "$RDIR/run-tmp.txt" ;;
  esac
  memo_init init3
  assert_eq "$?" "2" "기록 ${rec}: 메모 만들기 펜스가 rc 2"
  [ -s "$T/init3.err" ] && ok "기록 ${rec}: 까닭을 stderr 에 낸다" || no "기록 ${rec}: stderr 가 비었다"
  assert_eq "$(cat "$T/init3.out")" "" "기록 ${rec}: stdout 이 비었다(메모를 만들지 않았다)"
done

note "── memo_drop_without_run_tmp"
rm -f "$RDIR/run-tmp.txt"
memo_drop drop2 "$MEMO"
assert_eq "$?" "0" "메모가 실행 임시 폴더와 함께 이미 없으면 rc 0"
assert_eq "$(cat "$T/drop2.out" "$T/drop2.err")" "" "이미 없으면 아무것도 내지 않는다"
memo_drop drop3 "$OTHER"
assert_eq "$?" "2" "기록 없이 남은 메모는 rc 2"
assert_contains "$(cat "$T/drop3.err")" "$OTHER" "지우지 않은 메모의 경로를 낸다"
[ -f "$OTHER/.qg-memo" ] && ok "기록 없이는 메모를 지우지 않는다" || no "기록 없이 메모를 지웠다"

note "── 자리"
FV="$(awk '/^## Final verdict$/{f=1;next} f&&/^## /{exit} f' "$SKILLF")"
assert_contains "$FV" "$RM_MARK" "지우는 펜스는 Final verdict 절에 있다"
rm_ln="$(grep -nF "$RM_MARK" "$SKILLF" | tail -1 | cut -d: -f1)"
tree_ln="$(grep -n '^\*\*리뷰 트리 지우기' "$SKILLF" | cut -d: -f1)"
if [ -n "$rm_ln" ] && [ -n "$tree_ln" ] && [ "$rm_ln" -lt "$tree_ln" ]; then ok "실행 임시 폴더 지우기가 리뷰 트리 지우기 바로 앞이다"
else no "실행 임시 폴더 지우기 자리가 틀렸다(${rm_ln:-없음} · 리뷰 트리 ${tree_ln:-없음})"; fi
# 끝까지 간 실행은 finish 가, 도중에 멈춘 실행은 본문의 `## 멈출 때의 정리` 가 지운다 — 두 길이 합쳐 어느 경로든 덮는다.
assert_contains "$(printf '%s\n' "$FV" | tr '\n' ' ')" '**실행 임시 폴더 지우기.** 최종 판정을 낸 실행은 위 기록 펜스 바로 뒤, 게시 앞에서 이 펜스를 돈다. 도중에 멈춘 실행은 이 펜스 대신 본문의 `## 멈출 때의 정리` 를 돈다.' "지우는 펜스는 끝까지 간 실행의 것이고 멈춘 실행의 자리를 댄다"

note "── stop_cleanup"
ST="$(awk '/^## 멈출 때의 정리$/{f=1;next} f&&/^## /{exit} f' "$BODY")"
assert_contains "$(printf '%s\n' "$ST" | tr '\n' ' ')" '이번 실행에서 P2 를 마친 뒤 `finish.md` 의 정리까지 가지 못하고 멈추면, 어느 단계였든 아래 셋을 차례대로 돈다. 하나가 실패해도 다음 것을 돈다.' "멈춘 실행은 어느 단계였든 정리 셋을 돈다"
# P2 를 마쳤는지 모르면 채운 id 가 다른 세션의 것일 수 있다 — 세 스크립트는 id 를 견주지 않으니 글이 먼저 견주게 한다.
UNSURE="$(printf '%s\n' "$ST" | awk '/^```/{exit} /P2 를 마쳤는지 확인할 수 없어/')"
assert_eq "$(printf '%s' "$UNSURE" | grep -c .)" "1" "P2 를 마쳤는지 모를 때의 규칙이 첫 펜스보다 앞에 한 문단으로 있다"
assert_contains "$UNSURE" '`$CLAUDE_CODE_SESSION_ID` 의 값과 같은지 먼저 본다. 같으면 셋을 돈다.' "모를 때도 이 세션의 id 면 정리한다(띄운 앱 · 창 · 폴더가 남지 않는다)"
assert_contains "$UNSURE" '다르거나 확인할 수 없으면 셋을 돌지 않고, 그 id 와 남았을 수 있는 것' "모르고 id 도 다르면 정리하지 않고 남았을 것을 알린다(다른 세션의 것을 지우지 않는다)"
assert_eq "$(printf '%s\n' "$ST" | grep -c 'CLAUDE_CODE_SESSION_ID')" "1" "id 를 견주는 것은 그 갈래뿐이다(P2 뒤에 다시 연 세션은 옛 id 로 제 것을 치운다)"
assert_eq "$(printf '%s\n' "$ST" | grep -oE 'e2e-state\.sh" stop|codex_review\.py" close .*--now|run_cleanup\.sh" stop' | sed -E 's/ .*//' | tr '\n' '|')" 'e2e-state.sh"|codex_review.py"|run_cleanup.sh"|' "차례: 앱 내리기 · codex 창 닫기 · 지우기"
new_rv stoprv; RVD="$(sed -n 's/^RV: //p' "$T/stoprv.out" | tail -1)"
[ -n "$RVD" ] && [ -d "$RVD" ] && ok "전제: 지울 실행 임시 폴더가 있다" || no "전제: 실행 임시 폴더를 만들지 못했다"
# 이 정리는 준비를 마쳤는지 모를 때도 돈다 — 앞서 끝난 리뷰의 결과를 건드리면 안 된다.
printf '# qg result\n\n## 판정\n\nverdict: clean\n' > "$RDIR/result.md"; printf 'qg: clean\n' > "$RDIR/verdict.out"
KEPT="$(cat "$RDIR/result.md" "$RDIR/verdict.out" | cksum)"
fence_run '"$QG/scripts/e2e-state.sh" stop --dir "${TOP}/' stop0
assert_contains "$(cat "$T/stop0.out")" 'stop rc=0' "앱 내리기 펜스가 내릴 앱이 없어도 돈다"
fence_run "$STOP_MARK" stop1 --sub '<메모 경로 · 없음 · 모름>' 없음
assert_eq "$?" "0" "멈춤 정리 펜스가 rc 0 으로 끝난다"
[ -n "$RVD" ] && [ ! -e "$RVD" ] && ok "멈춤 정리가 실행 임시 폴더를 지웠다" || no "멈춤 정리 뒤에도 실행 임시 폴더가 남았다"
[ ! -e "$RDIR/run-tmp.txt" ] && ok "멈춤 정리가 그 기록도 지웠다" || no "멈춤 정리 뒤에도 기록이 남았다"
assert_eq "$(cat "$RDIR/result.md" "$RDIR/verdict.out" 2>/dev/null | cksum)" "$KEPT" "앞 결과(result.md · verdict.out)는 그대로다"

finish
