# run-all.sh 와 run_one.sh 가 함께 쓰는 시간 기록 함수 — 실행하지 않고 source 로 읽는다.
# 쓰는 변수: LIST(바퀴의 임시 자리 접두) · TIMING(기록 파일, 꺼졌으면 빈 값) · SUITE_PID(run-all.sh 의 PID) · STAMP_ERR(이 프로세스만 쓰는 파일)
PEERS="tools/suite/suite_peers.py"

# first_time <파일> — 그 파일을 처음 만든 쪽만 0 이다. 동시에 도는 둘이 같은 알림을 두 번 내지 않게 한다.
first_time() { ( set -C; : > "$1" ) 2>/dev/null; }

# write_note — 기록 파일 쓰기 실패 알림. 바퀴마다 한 번.
write_note() {
  first_time "$LIST.warned" || return 0
  echo "run-all: 시간 기록 파일에 쓸 수 없다 — 기록하지 않는다: $TIMING" >&2
}

# peers_note <stamp 종료 코드> — 다른 스위트 수를 못 센 까닭을 바퀴마다 한 번 알린다.
peers_note() {
  first_time "$LIST.peers-warned" || return 0
  local why
  why="$(head -n 1 "$STAMP_ERR" 2>/dev/null)"
  if [ -z "$why" ]; then
    if [ "$1" -ne 0 ]; then why="종료 코드 $1"; else why="출력이 없다"; fi
  fi
  echo "run-all: 다른 스위트 수를 세지 못했다 — $why" >&2
}

# stamp_read — 지금 시각을 NOW, 다른 스위트 수를 PEER_N 에 둔다. 읽지 못한 값은 ? 이고 까닭을 알린다.
stamp_read() {
  local s prc
  s="$(python3 "$PEERS" --pid "$SUITE_PID" --stamp 2>"$STAMP_ERR")"; prc=$?
  case "$s" in
    *" "*) NOW="${s%% *}"; PEER_N="${s#* }" ;;
    *) NOW="?"; PEER_N="?" ;;
  esac
  [ "$PEER_N" != "?" ] || peers_note "$prc"
}

# timing_line <줄> — 기록 파일에 한 줄 덧붙인다.
timing_line() {
  { printf '%s\n' "$1" >> "$TIMING"; } 2>/dev/null || write_note
}
