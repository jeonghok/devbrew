#!/usr/bin/env bash
# 테스트 파일 하나를 돌려 결과를 파일로 남긴다 — run-all.sh 가 xargs 로 여럿을 동시에 띄운다.
# 사용: bash tools/suite/run_one.sh <상태 폴더> <번호>
# 상태 폴더에서 읽는 것: units(줄마다 `<번호>\t<sh|py|node>\t<대상>\t<파일>`) · conf(run-all.sh 의 PID · 시간 기록 파일).
# 남기는 것: <번호>.out(FAILED 줄과 그 출력) · <번호>.err(「이 남긴 것」 줄) · <번호>.more(임시 폴더 때문에만 실패했을 때 테스트의 출력) ·
# <번호>.skip(건너뛴 테스트마다 `SKIPPED <파일>: <이름> — <까닭>` 줄) · <번호>.done(맨 끝에 만든다 — 없으면 결과를 남기지 못한 것이다).
# 번호 끝에 .r 이 붙으면 실패한 파일을 혼자 다시 도는 것이다 — 결과는 <번호>.r.* 에 남고 시간 줄의 종류는 retry 다.
# 늘 0 으로 끝난다 — 실패는 .out 에 있고, 255 로 끝나면 xargs 가 나머지를 띄우지 않는다.
set -u
STATE="$1"
ID="$2"
LIST="${STATE%.s}"
STAMP_ERR="$STATE/$ID.stamp-err"
{ IFS= read -r SUITE_PID; IFS= read -r TIMING; } < "$STATE/conf"
. tools/suite/suite_lib.sh
IFS=$'\t' read -r _ KIND TARGET FILE < <(grep "^${ID%.r}"$'\t' "$STATE/units")
[ -n "$TARGET" ] || exit 0

# LABEL 은 이름이 없는 실패의 앞머리다 — 파이썬은 대상이 폴더라 파일 이름이 없으면 서로 다른 파일의 실패가 같은 글자가 된다.
case "$KIND" in
  py) LABEL="$FILE "; FULL="$TARGET/$FILE" ;;
  *)  LABEL=""; FULL="$TARGET" ;;
esac

# fresh <폴더> — 빈 폴더를 만든다. 다시 돌 때는 처음에 쓰고 남은 것을 먼저 지운다.
fresh() {
  [ "$ID" = "${ID%.r}" ] || { chmod -R u+rwx "$1"; rm -rf -- "$1"; } 2>/dev/null
  mkdir -m 700 -- "$1"
}

# tmp_open — 테스트에 줄 빈 폴더를 TD 에 둔다. 만들지 못하면 TD 는 빈 값이다. 다시 돌 때도 이름이 같다 — 실패 이름에 이 경로가
# 들어 있어도 처음과 글자가 같아야 견줄 수 있다.
# 테스트에게는 끝에 / 를 붙여 준다(TMPDIR="$TD/") — macOS 기본 TMPDIR 처럼 `"${TMPDIR:-/tmp}/x"` 가 // 를
# 만드는 조건이라, 직접 돌릴 때만 깨지는 경로 비교를 스위트도 본다.
tmp_open() {
  TD="$LIST.t.${ID%.r}"
  fresh "$TD" || TD=""
  if [ -n "$TD" ]; then TT="$TD/"; else TT="${TMPDIR:-/tmp}"; fi
}

# tmp_close — TD 에 남은 것을 알리고 지운다. 이름은 앞 3개, 이스케이프 불가 글자는 ? 다. FAILED 줄을 냈으면 1.
tmp_close() {
  local n names bad=0
  if [ -z "$TD" ]; then
    echo "FAILED $TARGET: ${LABEL}대상 임시 폴더를 만들지 못했다"
    return 1
  fi
  if ! names="$(ls -Aq -- "$TD" 2>/dev/null)"; then
    echo "FAILED $TARGET: ${LABEL}대상 임시 폴더를 읽지 못했다(지웠거나 잠갔다)"; bad=1
  elif [ -n "$names" ]; then
    n="$(printf '%s\n' "$names" | wc -l | tr -d ' ')"
    names="$(printf '%s\n' "$names" | head -n 3 | awk 'NR>1{printf " · "}{printf "%s", $0}')"
    echo "FAILED $TARGET: ${LABEL}임시 파일을 남겼다"; bad=1
    echo "run-all: $FULL 이 남긴 것 ${n}개: ${names}" >&2
  fi
  chmod -R u+rwx "$TD" 2>/dev/null
  rm -rf -- "$TD"
  return "$bad"
}

# show <출력> — 출력을 `    | ` 를 붙여 싣는다.
show() {
  [ -z "$1" ] || printf '%s\n' "$1" | LC_ALL=C sed 's/^/    | /'
}

# emit <rc> <출력> <이름을 뽑는 sed -E 식> — 이름 줄을 FAILED 로 내고, 없는데 rc≠0 이면 rc 줄을 낸다. 줄을 가른 출력을 OUT 에 둔다.
# 실패가 있으면 출력까지 싣고 1 이다.
emit() {
  local rc="$1" out="$2" expr="$3" names
  # 읽는 쪽(merge_check)은 universal newlines 로 읽어 \r 도 줄을 가른다 — 같은 자리에서 미리 갈라야
  # 접두가 갈라진 조각마다 붙는다(\r\n 은 한 줄바꿈). 이름 뽑기도 갈라진 줄로 한다.
  # sed 도 모두 LC_ALL=C — UTF-8 로캘의 BSD sed 는 UTF-8 이 아닌 바이트에서 멈춰 그 뒤 출력을 버린다.
  out="$(printf '%s\n' "$out" | LC_ALL=C awk '{ sub(/\r$/, ""); gsub(/\r/, "\n"); print }')"
  OUT="$out"
  names="$(printf '%s\n' "$out" | LC_ALL=C sed -nE "$expr")"
  if [ -n "$names" ]; then
    printf '%s\n' "$names" | LC_ALL=C sort | LC_ALL=C sed "s|^|FAILED $TARGET: |"
  elif [ "$rc" -ne 0 ]; then
    echo "FAILED $TARGET: ${LABEL}rc $rc(실패 표시 줄 없음)"
  fi
  if [ -z "$names" ] && [ "$rc" -eq 0 ]; then return 0; fi
  show "$out"
  return 1
}

# skips — OUT 에서 건너뛴 테스트를 뽑아 SKIPPED 줄로 낸다. 셸과 파이썬은 `  SKIP: <이름> — <까닭>` 줄, node 는 TAP 의 `ok <n> - <이름> # SKIP <까닭>` 줄이다.
# node 는 건너뛴다고 한 뒤에 오류를 낸 테스트를 `not ok … # SKIP` 으로 내고 skipped 로 센다.
skips() {
  local expr='s/^ *SKIP: //p'
  [ "$KIND" != node ] || expr='s/^ *(not )?ok [0-9]+ - (.*) # SKIP *$/\2 — 까닭 없음/p; s/^ *(not )?ok [0-9]+ - (.*) # SKIP +/\2 — /p'
  printf '%s\n' "$OUT" | LC_ALL=C sed -nE "$expr" | LC_ALL=C awk -v f="$FULL" '{ print "SKIPPED " f ": " $0 }'
}

run_unit() {
  local out rc expr failed=""
  tmp_open
  case "$KIND" in
    sh) expr='s/^ *(✗|FAIL:) //p'
        out="$(TMPDIR="$TT" bash "$FILE" 2>&1 < /dev/null)"; rc=$? ;;
    py) expr='/^(FAIL|ERROR): /p'
        out="$(TMPDIR="$TT" python3 tools/suite/run_unittest_dir.py "$TARGET" "$FILE" 2>&1 < /dev/null)"; rc=$? ;;
    # node 가 실패로 세지 않는 것(SKIP · TODO 표시)은 뺀다. 그런 테스트를 담은 묶음도 표시 없는 `not ok` 라, 이름은 까닭
    # (failureType)을 보고 낸다 — 까닭이 하위 테스트뿐인 묶음은 빼고, 실패한 하위 테스트는 저마다 자기 줄로 나온다.
    # AbortSignal 로 중단된 테스트에는 failureType 줄이 없다. 그 뒤에 오는 error 줄에서 낸다.
    node) expr="/^ *not ok /{ / # (SKIP|TODO)( |\$)/s/.*//; h; }
/^ *(failureType|error): /{ /^ *failureType: 'subtestsFailed'/!{ g; s/^ *not ok( [0-9]+)?( - )?//p; }; s/.*//; h; }"
        out="$(TMPDIR="$TT" node --test --test-reporter=tap "$FILE" 2>&1 < /dev/null)"; rc=$? ;;
  esac
  emit "$rc" "$out" "$expr" || failed=1
  ( set -o pipefail; skips | cat > "$STATE/$ID.skip" ) || return 1
  # 임시 폴더 때문에만 실패했다 — FAILED 에는 싣지 않던 출력이지만, 다시 나지 않으면 단서가 되므로 알림이 쓰게 둔다
  tmp_close || [ -n "$failed" ] || show "$OUT" > "$STATE/$ID.more"
  return 0
}

# record_time <시작 시각> — 걸린 초로 시간 줄을 덧붙인다.
record_time() {
  local secs="?" kind="$KIND"
  [ "$ID" = "${ID%.r}" ] || kind=retry
  stamp_read
  if [ "$NOW" != "?" ] && [ "$1" != "?" ]; then
    secs="$(awk -v a="$NOW" -v b="$1" 'BEGIN{printf "%.3f", a-b}' 2>/dev/null)"
    [ -n "$secs" ] || secs="?"
  fi
  timing_line "$secs"$'\t'"$kind"$'\t'"$FULL"$'\t'"$PEER_N"
}

# 개발자 홈의 Claude Code 설정 폴더(사용자 설정 devbrew.md · 세션 기록)가 테스트 결과에 새지 않게 빈 폴더를 준다.
# 이름은 다시 돌 때도 같다(tmp_open 과 같은 까닭).
export CLAUDE_CONFIG_DIR="$STATE/${ID%.r}.config"
fresh "$CLAUDE_CONFIG_DIR" || exit 0
# 시간 기록의 알림은 바퀴에 한 번뿐이라 .err 에 담지 않고 바로 낸다 — 다시 돈 파일의 첫 .err 는 버려질 수 있다.
[ -z "$TIMING" ] || { stamp_read; STARTED="$NOW"; }
# 결과를 다 쓰지 못했으면(디스크가 찼다) .done 을 만들지 않는다 — 실패한 테스트가 통과로 세어지지 않게 한 번에 쓰고 확인한다.
# 쓰기는 cat 이 한다 — bash 3.2 의 printf 는 쓰지 못해도 0 이다.
WROTE=""
RESULT="$(run_unit 2> "$STATE/$ID.err")" && printf '%s' "${RESULT:+$RESULT
}" | cat > "$STATE/$ID.out" && WROTE=1
[ -z "$TIMING" ] || record_time "$STARTED"
[ -z "$WROTE" ] || : > "$STATE/$ID.done"
exit 0
