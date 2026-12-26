#!/usr/bin/env bash
# devbrew 전체 스위트 — 실패마다 `FAILED <파일>: <이름>` 한 줄, 그 뒤에 그 대상의 출력을 `    | ` 를 붙여 싣는다(대조의 실패 이름 정규식에 걸리지 않게). 하나라도 있으면 rc 1.
# 셸 테스트(실행 비트와 무관)의 「  ✗ 」 · 「  FAIL: 」 줄 · python unittest 의 FAIL: · ERROR: 줄 · node --test 의 not ok 줄.
# 실패 표시 줄 없이 rc≠0 인 파일 · 디렉토리는 `FAILED <대상>: rc <n>(실패 표시 줄 없음)`.
# 로드맵 frontmatter test_command 가 이것을 부른다(spec-distill merge_check). 스위트 둘을 같은 시각에 돌리지 않는다.
# SUITE_TIMING_FILE=<절대 경로> 가 있으면 시작 · 대상마다 · 끝에 걸린 시간과 다른 스위트 수 줄을 덧붙인다(없으면 아무것도 쓰지 않는다).
# 대상마다 빈 폴더를 TMPDIR 로 준다 — 끝나고 비지 않았으면 `FAILED <대상>: 임시 파일을 남겼다` 를 내고(stderr 에
# `run-all: <대상> 이 남긴 것 <n>개: <이름>`) 지운다(#392). 이름(무작위 꼬리)을 FAILED 줄에 두지 않는다 — 스위트 대조가
# FAILED 줄을 글자로 견주므로 base 와 브랜치의 같은 누수가 「새 실패」 로 잡힌다. stdout 은 끝에 정렬되므로 둘째 줄을 둘 수 없다.
# PYTHONDONTWRITEBYTECODE=1 을 준다 — 임시 사본의 .pyc 가 python 캐시 폴더에 남지 않게 한다.
# SUITE_ONLY_FAILED_FILE=<절대 경로> 가 있으면 그 목록(`<대상>: <이름>` 줄)의 대상만 돈다 — 목록을 읽지 못하면 알리고 전부 돈다. 두 변수는 테스트에게 물려주지 않는다.
set -u
# 정렬만 C 로 둔다 — UTF-8 정렬의 macOS awk 는 서로 다른 한글 글자열을 같다고 읽는다. 글자까지 C 면 grep · sed 가 한글을
# 바이트로 세어 `[^」]` · `.{0,4}` 가 어긋난다. 두 UTF-8 로캘이 다 없는 기계에서는 글자도 C 다.
CTYPE=C
for l in en_US.UTF-8 C.UTF-8; do
  if [ "$(LC_ALL="$l" locale charmap 2>/dev/null)" = UTF-8 ]; then CTYPE="$l"; break; fi
done
unset LC_ALL
export LC_COLLATE=C LC_CTYPE="$CTYPE"
cd "$(git rev-parse --show-toplevel)" || exit 2
TOP="$(pwd)"
SELF_PID=$$
PEERS="tools/suite/suite_peers.py"
TIMING="${SUITE_TIMING_FILE:-}"
unset SUITE_TIMING_FILE
ONLY="${SUITE_ONLY_FAILED_FILE:-}"
unset SUITE_ONLY_FAILED_FILE
ONLY_ON=""
RAN=""
T_PREV=""
if [ -n "$TIMING" ]; then
  case "$TIMING" in
    /*) { : >> "$TIMING"; } 2>/dev/null || {
          echo "run-all: 시간 기록 파일에 쓸 수 없다 — 기록하지 않는다: $TIMING" >&2
          TIMING=""
        } ;;
    *) echo "run-all: SUITE_TIMING_FILE 은 절대 경로여야 한다 — 기록하지 않는다: $TIMING" >&2
       TIMING="" ;;
  esac
fi
RUNNER="tools/suite/run_unittest_dir.py"
# 바깥 임시 폴더 끝의 / 는 뗀다(macOS 기본값은 / 로 끝난다) — 대상 폴더 경로에 // 가 끼지 않게.
OUTER_TMP="${TMPDIR:-/tmp}"; OUTER_TMP="${OUTER_TMP%/}"; [ -n "$OUTER_TMP" ] || OUTER_TMP=/
LIST="$(mktemp "${OUTER_TMP%/}/run-all.XXXXXX")" || exit 2
trap 'rm -f -- "$LIST" "$LIST.warned" "$LIST.peers-warned" "$LIST.stamp-err" "$LIST.only"; rm -rf -- "$LIST.config"; chmod -R u+rwx "$LIST".t.* 2>/dev/null; rm -rf -- "$LIST".t.*' EXIT
export PYTHONDONTWRITEBYTECODE=1
# 개발자 홈의 Claude Code 설정 폴더(사용자 설정 devbrew.md · 세션 기록)가 테스트 결과에 새지 않게 빈 폴더를 준다.
# 따로 도는 테스트는 각자 고정한다 — 이것은 바퀴 전체의 바닥이다.
mkdir -- "$LIST.config" || exit 2
export CLAUDE_CONFIG_DIR="$LIST.config"

# tmp_open — 대상 하나에 줄 빈 폴더를 TD 에 둔다. 만들지 못하면 TD 는 빈 값이다.
# 대상에게는 끝에 / 를 붙여 준다(TMPDIR="$TD/") — macOS 기본 TMPDIR 처럼 `"${TMPDIR:-/tmp}/x"` 가 // 를
# 만드는 조건이라, 직접 돌릴 때만 깨지는 경로 비교를 스위트도 본다.
tmp_open() {
  RAN=1
  TD="$(mktemp -d "$LIST.t.XXXXXX")" || TD=""
  if [ -n "$TD" ]; then TT="$TD/"; else TT="${TMPDIR:-/tmp}"; fi
}

# tmp_close <대상> — TD 에 남은 것을 알리고 지운다. 이름은 앞 3개, 이스케이프 불가 글자는 ? 다.
tmp_close() {
  local n names
  if [ -z "$TD" ]; then
    echo "FAILED $1: 대상 임시 폴더를 만들지 못했다"
    return 0
  fi
  if ! names="$(ls -Aq -- "$TD" 2>/dev/null)"; then
    echo "FAILED $1: 대상 임시 폴더를 읽지 못했다(지웠거나 잠갔다)"
  elif [ -n "$names" ]; then
    n="$(printf '%s\n' "$names" | wc -l | tr -d ' ')"
    names="$(printf '%s\n' "$names" | head -n 3 | awk 'NR>1{printf " · "}{printf "%s", $0}')"
    echo "FAILED $1: 임시 파일을 남겼다"
    echo "run-all: $1 이 남긴 것 ${n}개: ${names}" >&2
  fi
  chmod -R u+rwx "$TD" 2>/dev/null
  rm -rf -- "$TD"
  TD=""
}

# write_note — 기록 파일 쓰기 실패 알림. 바퀴마다 한 번(하위 셸을 넘도록 파일로 기억한다).
write_note() {
  [ -e "$LIST.warned" ] && return 0
  : > "$LIST.warned"
  echo "run-all: 시간 기록 파일에 쓸 수 없다 — 기록하지 않는다: $TIMING" >&2
}

# peers_note <stamp 종료 코드> — 다른 스위트 수를 못 센 까닭을 바퀴마다 한 번 알린다.
peers_note() {
  [ -e "$LIST.peers-warned" ] && return 0
  : > "$LIST.peers-warned"
  local why
  why="$(head -n 1 "$LIST.stamp-err" 2>/dev/null)"
  if [ -z "$why" ]; then
    if [ "$1" -ne 0 ]; then why="종료 코드 $1"; else why="출력이 없다"; fi
  fi
  echo "run-all: 다른 스위트 수를 세지 못했다 — $why" >&2
}

# stamp_read — 결과를 s 에 둔다. 세지 못했으면(`?` · 빈 출력 · 실패) 까닭을 알린다.
stamp_read() {
  local prc
  s="$(python3 "$PEERS" --pid "$SELF_PID" --stamp 2>"$LIST.stamp-err")"; prc=$?
  case "$s" in
    *" "*) [ "${s#* }" = "?" ] && peers_note "$prc" ;;
    *) peers_note "$prc" ;;
  esac
  return 0
}

# py_notes <출력> — 기록 변수가 있을 때 python 러너 알림 줄을 표준 오류로 옮긴다.
py_notes() {
  [ -n "$TIMING" ] || return 0
  printf '%s\n' "$1" | grep '^run_unittest_dir: ' >&2
  return 0
}

# emit <대상> <rc> <출력> <이름을 뽑는 sed -E 식>  — 이름 줄을 FAILED 로 내고, 없는데 rc≠0 이면 rc 줄을 낸다.
emit() {
  local target="$1" rc="$2" out="$3" expr="$4" names
  # 읽는 쪽(merge_check)은 universal newlines 로 읽어 \r 도 줄을 가른다 — 같은 자리에서 미리 갈라야
  # 접두가 갈라진 조각마다 붙는다(\r\n 은 한 줄바꿈). 이름 뽑기도 갈라진 줄로 한다.
  # sed 도 모두 LC_ALL=C — UTF-8 로캘의 BSD sed 는 UTF-8 이 아닌 바이트에서 멈춰 그 뒤 출력을 버린다.
  out="$(printf '%s\n' "$out" | LC_ALL=C awk '{ sub(/\r$/, ""); gsub(/\r/, "\n"); print }')"
  names="$(printf '%s\n' "$out" | LC_ALL=C sed -nE "$expr")"
  if [ -n "$names" ]; then
    printf '%s\n' "$names" | LC_ALL=C sort | LC_ALL=C sed "s|^|FAILED $target: |"
  elif [ "$rc" -ne 0 ]; then
    echo "FAILED $target: rc $rc(실패 표시 줄 없음)"
  fi
  if { [ -n "$names" ] || [ "$rc" -ne 0 ]; } && [ -n "$out" ]; then
    printf '%s\n' "$out" | LC_ALL=C sed 's/^/    | /'
  fi
}

# timing_mark <sh|py|node> <대상> — 앞 stamp 와의 차를 걸린 초로 대상 줄을 덧붙인다. 기록이 꺼져 있으면 바로 돌아간다.
timing_mark() {
  [ -n "$TIMING" ] || return 0
  local s now n secs
  stamp_read
  now="${s%% *}"; n="${s#* }"
  case "$s" in *" "*) ;; *) now=""; n="?" ;; esac
  secs="?"
  if [ -n "$now" ] && [ -n "$T_PREV" ]; then
    secs="$(awk -v a="$now" -v b="$T_PREV" 'BEGIN{printf "%.3f", a-b}' 2>/dev/null)"
    [ -n "$secs" ] || secs="?"
  fi
  if ! { printf '%s\t%s\t%s\t%s\n' "$secs" "$1" "$2" "$n" >> "$TIMING"; } 2>/dev/null; then
    write_note
  fi
  T_PREV="$now"
}

# only_kind <대상> — 러너가 내는 대상 꼴이면 그 종류(sh · py · node)를 내고, 아니면 아무것도 내지 않는다.
# 셸 shared/tests/…test_*.sh · plugins/<p>/tests/…test_*.sh, python shared/tests · plugins/<p>/tests · tools/<d>,
# node plugins/<p>/tests/…*.test.mjs. case 의 * 는 / 도 맞으므로 <p> · <d> 에 / 가 없는지 따로 본다.
only_kind() {
  local t="$1" p rest
  case "$t" in
    shared/tests) echo py; return 0 ;;
    shared/tests/*) rest="${t#shared/tests/}" ;;
    tools/*)
      p="${t#tools/}"
      case "$p" in ""|*/*) ;; *) echo py ;; esac
      return 0 ;;
    plugins/*/tests|plugins/*/tests/*)
      rest="${t#plugins/}"; p="${rest%%/*}"; rest="${rest#*/}"
      [ -n "$p" ] || return 0
      [ "$rest" = tests ] && { echo py; return 0; }
      [ "${rest#tests/}" != "$rest" ] || return 0
      rest="${rest#tests/}" ;;
    *) return 0 ;;
  esac
  case "${rest##*/}" in
    test_*.sh) echo sh ;;
    *.test.mjs) [ "${t#plugins/}" = "$t" ] || echo node ;;
  esac
  return 0
}

# has_py_tests <폴더> — 그 폴더에 돌릴 파이썬 테스트 파일이 하나라도 있는가(하위 폴더까지). 0 있다 · 1 없다 · 2 다 읽지 못했다.
has_py_tests() {
  local found
  [ -d "$1" ] || return 1
  found="$(find "$1" -name 'test_*.py' -not -type d -not -path '*/fixtures/*' -not -path '*/spike/*')" || return 2
  [ -n "$found" ]
}

# py_target <폴더> — 파이썬 대상으로 돌 폴더인가. 다 읽지 못한 폴더는 돌지 않고 FAILED 줄을 낸다.
py_target() {
  local prc
  has_py_tests "$1"; prc=$?
  if [ "$prc" -eq 2 ]; then RAN=1; echo "FAILED $1: 테스트 폴더를 읽지 못했다"; fi
  return "$prc"
}

# only_present <종류> <대상> — 이 사본에서 반복문이 실제로 도는 대상인가.
only_present() {
  case "$2" in */./*|*/../*|*//*|plugins/.*|tools/.*) return 1 ;; esac
  case "$1" in
    sh) case "$2" in */spike/*|*/fixtures/*) return 1 ;; esac
        [ -e "$2" ] ;;
    py) has_py_tests "$2" 2>/dev/null; [ $? -ne 1 ] ;;
    node) git ls-files 'plugins/*/tests/*.test.mjs' | grep -qxF -- "$2" ;;
    *) return 1 ;;
  esac
}

# only_drop <까닭> <값> — 목록을 버리고 전부 돈다고 알린다.
only_drop() {
  printf 'run-all: 실패 목록을 읽지 못해 전부 돈다 — %s: %s\n' "$1" "$2" >&2
}

if [ -n "$ONLY" ]; then
  case "$ONLY" in
    /*)
      if ! o_raw="$(cat -- "$ONLY" 2>/dev/null)"; then
        only_drop "파일을 읽지 못했다" "$ONLY"
      else
        : > "$LIST.only"
        o_no=0; o_lines=0; o_sel=0; o_bad=""
        while IFS= read -r o_line; do
          o_no=$((o_no+1))
          [ -n "$o_line" ] || continue
          o_lines=$((o_lines+1))
          case "$o_line" in
            *": "*) o_t="${o_line%%: *}" ;;
            *) o_bad="${o_no}번째 줄"; break ;;
          esac
          o_kind="$(only_kind "$o_t")"
          [ -n "$o_kind" ] || { o_bad="${o_no}번째 줄"; break; }
          only_present "$o_kind" "$o_t" || continue
          grep -qxF -- "$o_t" "$LIST.only" && continue
          printf '%s\n' "$o_t" >> "$LIST.only"
          o_sel=$((o_sel+1))
        done <<< "$o_raw"
        if [ -n "$o_bad" ]; then
          only_drop "대상 경로 꼴이 아닌 줄이 있다" "$o_bad"
        elif [ "$o_lines" -eq 0 ]; then
          only_drop "읽을 줄이 없다" "$ONLY"
        else
          ONLY_ON=1
          echo "run-all: 일부만 돌았다 — 대상 ${o_sel}개(SUITE_ONLY_FAILED_FILE)" >&2
        fi
      fi ;;
    *) only_drop "절대 경로가 아니다" "$ONLY" ;;
  esac
fi

if [ -n "$TIMING" ]; then
  stamp_read
  case "$s" in *" "*) now="${s%% *}"; n="${s#* }" ;; *) now="?"; n="?" ;; esac
  if ! { printf 'start\t%s\t%s\t%s\n' "$now" "$n" "$TOP" >> "$TIMING"; } 2>/dev/null; then
    write_note
  fi
  T_PREV="$now"
  [ "$T_PREV" = "?" ] && T_PREV=""
fi

{
  while IFS= read -r f; do
    [ -z "$ONLY_ON" ] || grep -qxF -- "$f" "$LIST.only" || continue
    tmp_open
    out="$(TMPDIR="$TT" bash "$f" 2>&1 < /dev/null)"; rc=$?
    emit "$f" "$rc" "$out" 's/^ *(✗|FAIL:) //p'
    tmp_close "$f"
    timing_mark sh "$f"
  done < <(find shared/tests plugins/*/tests -name 'test_*.sh' -not -path '*/spike/*' -not -path '*/fixtures/*' | LC_ALL=C sort)
  for d in plugins/*/tests shared/tests; do
    [ -z "$ONLY_ON" ] || grep -qxF -- "$d" "$LIST.only" || continue
    py_target "$d" || continue
    tmp_open
    out="$(TMPDIR="$TT" SUITE_TIMING_FILE="$TIMING" python3 "$RUNNER" "$d" 2>&1)"; rc=$?
    py_notes "$out"
    emit "$d" "$rc" "$out" '/^(FAIL|ERROR): /p'
    tmp_close "$d"
    timing_mark py "$d"
  done
  for d in tools/*/; do
    d="${d%/}"
    [ -z "$ONLY_ON" ] || grep -qxF -- "$d" "$LIST.only" || continue
    py_target "$d" || continue
    tmp_open
    out="$(TMPDIR="$TT" SUITE_TIMING_FILE="$TIMING" python3 "$RUNNER" "$d" 2>&1)"; rc=$?
    py_notes "$out"
    emit "$d" "$rc" "$out" '/^(FAIL|ERROR): /p'
    tmp_close "$d"
    timing_mark py "$d"
  done
  for f in $(git ls-files 'plugins/*/tests/*.test.mjs'); do
    [ -z "$ONLY_ON" ] || grep -qxF -- "$f" "$LIST.only" || continue
    tmp_open
    out="$(TMPDIR="$TT" node --test --test-reporter=tap "$f" 2>&1)"; rc=$?
    emit "$f" "$rc" "$out" 's/^[[:space:]]*not ok( [0-9]+)?( - )?//p'
    tmp_close "$f"
    timing_mark node "$f"
  done
  if [ -z "$ONLY_ON" ] && [ -z "$RAN" ]; then
    echo "FAILED tools/suite/run-all.sh: 돌릴 테스트를 하나도 찾지 못했다"
  fi
} > "$LIST"
if [ -n "$TIMING" ]; then
  stamp_read
  case "$s" in *" "*) now="${s%% *}"; n="${s#* }" ;; *) now="?"; n="?" ;; esac
  if ! { printf 'end\t%s\t%s\n' "$now" "$n" >> "$TIMING"; } 2>/dev/null; then
    write_note
  fi
fi
cat "$LIST"
[ -s "$LIST" ] && exit 1 || exit 0
