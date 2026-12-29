#!/usr/bin/env bash
# devbrew 전체 스위트 — 실패마다 `FAILED <파일>: <이름>` 한 줄, 그 뒤에 그 대상의 출력을 `    | ` 를 붙여 싣는다(대조의 실패 이름 정규식에 걸리지 않게). 하나라도 있으면 rc 1.
# 셸 테스트(실행 비트와 무관)의 「  ✗ 」 · 「  FAIL: 」 줄 · python unittest 의 FAIL: · ERROR: 줄 · node --test 의 not ok 줄.
# 실패 표시 줄 없이 rc≠0 인 파일은 `FAILED <대상>: rc <n>(실패 표시 줄 없음)`.
# 파이썬은 대상이 폴더이고 파일마다 따로 돈다 — 이름이 없는 실패(rc 줄 · 임시 폴더 줄 · 결과 없음)에는 이름 앞에 파일 이름(폴더 기준 경로)을 붙인다.
# 로드맵 frontmatter test_command 가 이것을 부른다(spec-distill merge_check). 스위트 둘을 같은 시각에 돌리지 않는다.
# 건너뛴 테스트마다 `SKIPPED <파일>: <이름> — <까닭>` 줄을 FAILED 줄 뒤에 낸다(파일을 통째로 건너뛰어 이름이 없으면 `SKIPPED <파일>: <까닭>`).
# 셸 테스트는 `  SKIP: <이름> — <까닭>` 을 찍는다. 건너뜀은 종료 코드를 바꾸지 않는다.
# 맨 끝 줄은 `SUITE 커밋 <해시> · <운영체제> · 파일 <돌린 수> · 실패 <FAILED 줄 수> · 건너뜀 <SKIPPED 줄 수>` 다. SUITE_ONLY_FAILED_FILE 로 일부만 돌았으면 파일 수 뒤에 ` · 일부` 가 붙는다. 도중에 끊기면 나오지 않는다. 커밋은 시작할 때의 것이다.
# SUITE_JOBS=<1 이상의 정수> 만큼 파일을 동시에 돌린다(기본 4). 출력은 모두 끝난 뒤 늘 같은 차례로 낸다. 파일 하나를 돌리는 것은 run_one.sh 다.
# 둘 이상을 동시에 돌았으면 실패한 파일을 끝에 하나씩 다시 돌린다 — 혼자 돌 때 난 이름이 FAILED 이고, 처음에만 난 이름은 stderr 에
# `알림: ` 줄과 그때의 출력으로 낸다. 실패한 파일이 10개를 넘으면 다시 돌리지 않는다. 결과를 남기지 못한 파일은 다시 돌리지 않고
# FAILED 이고, 다시 돌 때 결과를 남기지 못하면 처음 결과를 그대로 낸다. 스위트 대조가 `알림: ` 줄을 옮긴다.
# SUITE_TIMING_FILE=<절대 경로> 가 있으면 시작 · 파일마다 · 끝에 걸린 시간과 다른 스위트 수 줄을 덧붙인다(없으면 아무것도 쓰지 않는다). 시작 줄 끝은 동시에 돌리는 수이고, 다시 돈 파일은 종류가 retry 다.
# 파일마다 빈 폴더를 TMPDIR 로 준다 — 끝나고 비지 않았으면 `FAILED <대상>: 임시 파일을 남겼다` 를 내고(stderr 에
# `run-all: <파일> 이 남긴 것 <n>개: <이름>`) 지운다(#392). 이름(무작위 꼬리)을 FAILED 줄에 두지 않는다 — 스위트 대조가
# FAILED 줄을 글자로 견주므로 base 와 브랜치의 같은 누수가 「새 실패」 로 잡힌다.
# PYTHONDONTWRITEBYTECODE=1 을 준다 — 임시 사본의 .pyc 가 python 캐시 폴더에 남지 않게 한다.
# SUITE_ONLY_FAILED_FILE=<절대 경로> 가 있으면 그 목록(`<대상>: <이름>` 줄)의 대상만 돈다. 파이썬 대상은 폴더와 파일 경로를 모두 받는다(SKIPPED 줄에서 머리 낱말을 떼면 목록의 한 줄이다) — 목록을 읽지 못하면 알리고 전부 돈다. 세 변수는 테스트에게 물려주지 않는다.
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
COMMIT="$(git rev-parse -q --verify HEAD)" || COMMIT=없음
SUITE_PID=$$
TIMING="${SUITE_TIMING_FILE:-}"
unset SUITE_TIMING_FILE
ONLY="${SUITE_ONLY_FAILED_FILE:-}"
unset SUITE_ONLY_FAILED_FILE
JOBS="${SUITE_JOBS:-4}"
unset SUITE_JOBS
case "$JOBS" in
  *[!0-9]*|0*) echo "run-all: SUITE_JOBS 는 1 이상의 정수여야 한다 — 4 로 돈다: $JOBS" >&2
               JOBS=4 ;;
esac
ONLY_ON=""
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
# 바깥 임시 폴더 끝의 / 는 뗀다(macOS 기본값은 / 로 끝난다) — 대상 폴더 경로에 // 가 끼지 않게.
OUTER_TMP="${TMPDIR:-/tmp}"; OUTER_TMP="${OUTER_TMP%/}"; [ -n "$OUTER_TMP" ] || OUTER_TMP=/
LIST="$(mktemp "${OUTER_TMP%/}/run-all.XXXXXX")" || exit 2
STATE="$LIST.s"
STAMP_ERR="$LIST.stamp-err"
trap 'rm -f -- "$LIST" "$LIST.warned" "$LIST.peers-warned" "$STAMP_ERR" "$LIST.only" "$LIST.skipped"; chmod -R u+rwx "$STATE" "$LIST".t.* 2>/dev/null; rm -rf -- "$STATE" "$LIST".t.*' EXIT
export PYTHONDONTWRITEBYTECODE=1
. tools/suite/suite_lib.sh

XP=""   # 지금 도는 xargs 묶음
# kill_group — 그 묶음과, 테스트가 새 세션 · 새 묶음으로 띄운 자손을 TERM 으로 끝내고, 2초 안에 안 끝나면 KILL 로 끝낸다.
# 자손은 부모를 거슬러 묶음에 닿는 프로세스다 — 부모가 먼저 끝나면 이어진 자취가 없어져 찾지 못한다.
kill_group() {
  local i=0 away
  kill -TERM "$XP" 2>/dev/null   # 자손을 찾는 사이에 새 테스트를 띄우지 않게 xargs 부터 끝낸다
  away="$(ps -Ao pid=,ppid=,pgid= | awk -v g="$XP" '
    { up[$1] = $2; group[$1] = $3 }
    END { for (p in up) if (group[p] != g) {
            for (q = up[p]; q in up && q > 1 && group[q] != g; q = up[q]) ;
            if (q > 1 && group[q] == g) print p } }')"
  # $away 는 번호 여럿이라 따옴표 없이 낱말로 나눈다. kill 은 하나라도 닿으면 0 이다.
  kill -TERM -- "-$XP" $away 2>/dev/null
  while kill -0 -- "-$XP" $away 2>/dev/null && [ "$i" -lt 20 ]; do sleep 0.1; i=$((i+1)); done
  kill -KILL -- "-$XP" $away 2>/dev/null
}

# stop <종료 코드> — 띄운 테스트를 끝내고 나간다.
stop() {
  trap '' HUP INT TERM
  [ -z "$XP" ] || kill_group
  exit "$1"
}
trap 'stop 129' HUP; trap 'stop 130' INT; trap 'stop 143' TERM

# launch <동시에 도는 수> < <번호 파일> — NUL 로 끊은 번호를 run_one.sh 로 띄우고 끝날 때까지 기다린다.
# 파이프로 넘기면 하위 셸에서 돌아 trap 이 듣지 않는다. 배경 작업은 SIGINT 를 무시하므로 set -m 으로 묶음을 따로 만든다.
# macOS 의 bash 는 묶음을 제대로 만들고도 드물게 「child setpgid …」 오류를 낸다 — 거짓이라 xargs 를 띄우는 순간의 stderr 만 버린다.
# 끝나면 묶음에 남은 것을 끝낸다 — xargs 가 도중에 죽어 남은 테스트나, 끝난 테스트가 남긴 배경 자식이다.
launch() {
  set -m
  { xargs -0 -n 1 -P "$1" bash tools/suite/run_one.sh "$STATE" <&0 2>&3 3>&- & } 3>&2 2>/dev/null
  XP=$!
  set +m
  wait "$XP"
  kill_group
  XP=""
}

# only_kind <대상> — 러너가 내는 대상 꼴이면 그 종류(sh · py · pyfile · node)를 내고, 아니면 아무것도 내지 않는다.
# 셸 shared/tests/…test_*.sh · plugins/<p>/tests/…test_*.sh, python 은 폴더 shared/tests · plugins/<p>/tests · tools/<d> 와 그 아래의 …test_*.py 파일,
# node plugins/<p>/tests/…*.test.mjs. case 의 * 는 / 도 맞으므로 <p> · <d> 에 / 가 없는지 따로 본다.
only_kind() {
  local t="$1" p rest
  case "$t" in
    shared/tests) echo py; return 0 ;;
    shared/tests/*) rest="${t#shared/tests/}" ;;
    tools/*)
      p="${t#tools/}"
      case "$p" in
        ""|/*) ;;
        */*) case "${p##*/}" in test_*.py) echo pyfile ;; esac ;;
        *) echo py ;;
      esac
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
    test_*.py) echo pyfile ;;
    *.test.mjs) [ "${t#plugins/}" = "$t" ] || echo node ;;
  esac
  return 0
}

# has_py_tests <폴더> — 그 폴더에서 돌릴 파이썬 테스트 파일의 경로(폴더 기준)를 PY_NAMES 에 차례대로 둔다(하위 폴더까지).
# 0 있다 · 1 없다 · 2 다 읽지 못했다.
has_py_tests() {
  local found
  PY_NAMES=""
  [ -d "$1" ] || return 1
  found="$(find "$1" -name 'test_*.py' -not -type d -not -path '*/fixtures/*' -not -path '*/spike/*')" || return 2
  [ -n "$found" ] || return 1
  PY_NAMES="$(printf '%s\n' "$found" | sed "s|^$1/||" | LC_ALL=C sort)"
}

# py_dir <파이썬 테스트 파일> — 그 파일이 든 테스트 폴더(shared/tests · plugins/<p>/tests · tools/<d>)를 낸다.
py_dir() {
  local rest="${1#*/}"
  case "$1" in
    plugins/*) echo "plugins/${rest%%/*}/tests" ;;
    *) echo "${1%%/*}/${rest%%/*}" ;;
  esac
}

# add_unit <종류> <대상> <파일> — 돌릴 파일 한 줄을 더한다. 번호는 결과를 내는 차례다.
UNITS=0
add_unit() {
  UNITS=$((UNITS+1))
  printf -v ID '%04d' "$UNITS"
  printf '%s\t%s\t%s\t%s\n' "$ID" "$1" "$2" "$3" | cat >> "$STATE/units" || exit 2   # 적지 못한 파일은 돌지 않는다. bash 3.2 의 printf 는 쓰지 못해도 0 이다
}

# add_py_dir <폴더> — 폴더의 파이썬 테스트 파일을 하나씩 더한다. 다 읽지 못한 폴더는 돌지 않고 FAILED 줄을 결과로 둔다.
# 목록을 받았으면 폴더가 목록에 있을 때 전부, 그 안의 파일만 있으면 그 파일만 더한다. 둘 다 없는 폴더는 읽지 않는다.
add_py_dir() {
  local name picked=""
  if [ -n "$ONLY_ON" ] && ! grep -qxF -- "$1" "$LIST.only"; then
    D="$1/" LC_ALL=C awk 'index($0, ENVIRON["D"]) == 1 && /\.py$/ { hit = 1 } END { exit !hit }' "$LIST.only" || return 0
    picked=1
  fi
  has_py_tests "$1"
  case $? in
    0) while IFS= read -r name; do
         [ -z "$picked" ] || grep -qxF -- "$1/$name" "$LIST.only" || continue
         add_unit py "$1" "$name"
       done < <(printf '%s\n' "$PY_NAMES") ;;
    1) ;;
    *) add_unit py "$1" ""
       echo "FAILED $1: 테스트 폴더를 읽지 못했다" | cat > "$STATE/$ID.out" || exit 2
       : > "$STATE/$ID.err"; : > "$STATE/$ID.skip"; : > "$STATE/$ID.done" ;;
  esac
}

# only_present <종류> <대상> — 이 사본에서 반복문이 실제로 도는 대상인가.
only_present() {
  local dir
  case "$2" in */./*|*/../*|*//*|plugins/.*|tools/.*) return 1 ;; esac
  case "$1" in
    sh) case "$2" in */spike/*|*/fixtures/*) return 1 ;; esac
        [ -e "$2" ] ;;
    py) has_py_tests "$2" 2>/dev/null; [ $? -ne 1 ] ;;
    pyfile) dir="$(py_dir "$2")"
            has_py_tests "$dir" 2>/dev/null
            case $? in
              0) printf '%s\n' "$PY_NAMES" | grep -qxF -- "${2#"$dir/"}" ;;
              1) return 1 ;;
              *) return 0 ;;   # 폴더를 다 읽지 못했다 — add_py_dir 이 FAILED 로 낸다
            esac ;;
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

mkdir -m 700 -- "$STATE" && printf '%s\n%s\n' "$SUITE_PID" "$TIMING" > "$STATE/conf" && : > "$STATE/units" || exit 2
if [ -n "$TIMING" ]; then
  stamp_read
  timing_line "start"$'\t'"$NOW"$'\t'"$PEER_N"$'\t'"$TOP"$'\t'"$JOBS"
fi

while IFS= read -r f; do
  [ -z "$ONLY_ON" ] || grep -qxF -- "$f" "$LIST.only" || continue
  add_unit sh "$f" "$f"
done < <(find shared/tests plugins/*/tests -name 'test_*.sh' -not -path '*/spike/*' -not -path '*/fixtures/*' | LC_ALL=C sort)
for d in plugins/*/tests shared/tests tools/*/; do
  add_py_dir "${d%/}"
done
for f in $(git ls-files 'plugins/*/tests/*.test.mjs'); do
  [ -z "$ONLY_ON" ] || grep -qxF -- "$f" "$LIST.only" || continue
  add_unit node "$f" "$f"
done

STARTED_N=0
while IFS=$'\t' read -r id _; do
  [ ! -e "$STATE/$id.done" ] || continue
  printf '%s\0' "$id"
  STARTED_N=$((STARTED_N+1))
done < "$STATE/units" > "$STATE/todo"
[ ! -s "$STATE/todo" ] || launch "$JOBS" < "$STATE/todo"

RETRY_MAX=10
if [ "$JOBS" -ne 1 ] && [ "$STARTED_N" -gt 1 ]; then
  failed=0
  : > "$STATE/todo"
  while IFS=$'\t' read -r id kind target file; do
    [ -n "$file" ] || continue   # 읽지 못한 폴더는 돈 적이 없다
    if [ ! -e "$STATE/$id.done" ]; then
      failed=$((failed+1))       # 결과를 남기지 못한 파일은 다시 돌려 통과해도 실패다
    elif grep -q '^FAILED ' "$STATE/$id.out"; then
      failed=$((failed+1))
      printf '%s.r\0' "$id" >> "$STATE/todo"
    fi
  done < "$STATE/units"
  if [ "$failed" -gt "$RETRY_MAX" ]; then
    echo "알림: 실패했거나 결과를 남기지 못한 파일이 ${failed}개라 다시 돌리지 않았다(한도 ${RETRY_MAX}개) — 동시에 돌아서 난 실패인지는 가리지 못했다" >&2
  elif [ -s "$STATE/todo" ]; then
    launch 1 < "$STATE/todo"
    lost=0
    while IFS= read -r -d '' id; do [ -e "$STATE/$id.done" ] || lost=$((lost+1)); done < "$STATE/todo"
    [ "$lost" -eq 0 ] || echo "알림: 다시 돌 때 결과를 남기지 못한 파일이 ${lost}개다 — 동시에 돌아서 난 실패인지는 가리지 못했다" >&2
  fi
fi

# alarms <번호> <대상> <파일 경로> — 처음에만 난 실패 이름마다 알림 줄을 내고, 그 뒤에 처음의 출력을 `    | ` 를 붙여 한 번 싣는다.
# 이름에 돌 때마다 바뀌는 글자(테스트가 스스로 만든 무작위 이름 · 시각)가 들어 있으면 늘 나는 실패는 FAILED 로도, 처음 이름의 알림으로도 나온다.
alarms() {
  local line only
  only="$(LC_ALL=C awk 'FILENAME == ARGV[1] { seen[$0] = 1; next } /^FAILED / && !seen[$0]++' "$STATE/$1.r.out" "$STATE/$1.out")" || exit 2
  [ -n "$only" ] || return 0
  while IFS= read -r line; do
    printf '알림: 동시에 돌 때 실패했고 혼자 다시 돌 때는 나지 않았다 — %s: %s\n' "$3" "${line#"FAILED $2: "}"
  done < <(printf '%s\n' "$only")
  LC_ALL=C grep '^    | ' "$STATE/$1.out"
  cat "$STATE/$1.more" 2>/dev/null   # 임시 폴더 때문에만 실패했을 때의 출력
  LC_ALL=C sed 's/^/    | /' "$STATE/$1.err"
}

SEEN=0
: > "$LIST.skipped" || exit 2
while IFS=$'\t' read -r id kind target file; do
  SEEN=$((SEEN+1))
  if [ -e "$STATE/$id.done" ]; then
    if [ -e "$STATE/$id.r.done" ]; then
      cat "$STATE/$id.r.out" || exit 2
      cat "$STATE/$id.r.skip" >> "$LIST.skipped" || exit 2
      { cat "$STATE/$id.r.err"
        if [ "$kind" = py ]; then alarms "$id" "$target" "$target/$file"; else alarms "$id" "$target" "$target"; fi
      } >&2
    else
      cat "$STATE/$id.out" || exit 2
      cat "$STATE/$id.skip" >> "$LIST.skipped" || exit 2
      cat "$STATE/$id.err" >&2
    fi
  else
    [ "$kind" = py ] && file="$file " || file=""
    echo "FAILED $target: ${file}결과를 남기지 못했다" | cat || exit 2
  fi
done < "$STATE/units" > "$LIST"
if [ "$SEEN" -ne "$UNITS" ]; then
  echo "run-all: 돌리려던 파일 ${UNITS}개 가운데 ${SEEN}개의 결과만 모았다 — 통과로 볼 수 없다" >&2
  exit 2
fi
if [ -z "$ONLY_ON" ] && [ "$UNITS" -eq 0 ]; then
  echo "FAILED tools/suite/run-all.sh: 돌릴 테스트를 하나도 찾지 못했다" | cat > "$LIST" || exit 2
fi
if [ -n "$TIMING" ]; then
  stamp_read
  timing_line "end"$'\t'"$NOW"$'\t'"$PEER_N"
fi
cat "$LIST" "$LIST.skipped"
echo "SUITE 커밋 ${COMMIT} · $(uname -s) · 파일 ${STARTED_N}${ONLY_ON:+ · 일부} · 실패 $(LC_ALL=C grep -c '^FAILED ' "$LIST") · 건너뜀 $(LC_ALL=C grep -c '^SKIPPED ' "$LIST.skipped")"
[ -s "$LIST" ] && exit 1 || exit 0
