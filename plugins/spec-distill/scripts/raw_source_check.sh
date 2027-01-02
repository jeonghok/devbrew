#!/usr/bin/env bash
# raw_source_check.sh <payload 경로> [place] — 끝맺음에서 원자료(framing 기록)의 판결을 받는다. place 를 붙이면 원자료를 payload 의 첫 칸에 싣는다.
# 표준 출력의 `raw-source: …` 줄은 raw_source.py locate(place 를 붙이면 place)가 낸 그대로다. 그 종료 코드가 0 이 아니면 표준 오류에 한 줄로 알리고, 이 스크립트는 0 으로 끝난다.
# 상태 파일이 없거나 인자가 위 꼴이 아니면 판결도 싣기도 없이 2 로 끝난다.
set -u
# bash 3.2 는 EUC-KR 로캘에서 한글이 든 줄을 읽지 못할 때가 있다(글자 배열에 달렸다). 이 셸만 C 로 읽고, 부르는 명령에는 받은 로캘을 그대로 넘긴다.
lc="${LC_ALL:-}"; export -n LC_ALL; LC_ALL=C
[ -z "$lc" ] || export LANG="$lc" LC_COLLATE="$lc" LC_CTYPE="$lc" LC_MESSAGES="$lc" LC_MONETARY="$lc" LC_NUMERIC="$lc" LC_TIME="$lc"
SD="$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)"
case "$#:${2:-}" in 1:|2:place) ;; *) echo "[spec-distill] 원자료 판결 인자 오류 — raw_source_check.sh <payload 경로> [place] 로 다시 불러라(받은 인자 ${#}개)." >&2; exit 2 ;; esac
PAYLOAD_P="$1"
STATE_P="${PAYLOAD_P%.md}.state.md"
[ -e "$STATE_P" ] || { printf '%s\n' "[spec-distill] 원자료를 싣지 않았다 — 상태 파일이 없다: ${STATE_P}" >&2; exit 2; }
if [ "$#" -eq 2 ]; then set -- place --interview "$PAYLOAD_P"; else set -- locate --interview "$PAYLOAD_P" --absolute; fi
rc=0; python3 "$SD/scripts/raw_source.py" "$@" || rc=$?
if [ "${rc}" -eq 3 ] || [ "${rc}" -eq 4 ]; then printf '%s\n' "[spec-distill] 원자료 판결 종료 코드 ${rc} — 위 판결 줄대로 간다(멈추지 않는다)" >&2
elif [ "${rc}" -ne 0 ]; then printf '%s\n' "[spec-distill] 원자료 판결 종료 코드 ${rc} — 판결 줄이 없다. 아래 마지막 갈래대로 멈춘다" >&2; fi
