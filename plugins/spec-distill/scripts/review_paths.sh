#!/usr/bin/env bash
# review_paths.sh <상태 파일 절대경로> — brief 리뷰에 넘길 두 절대경로를 `PAYLOAD=<경로>` · `AUDIT=<경로>` 두 줄로 낸다.
# 상태 파일의 줄기 그대로 짓고, 파일이 있는지는 보지 않는다. 경로가 비었거나 자리표거나 절대경로가 아니면 1, 인자가 하나가 아니면 2 로 끝난다.
set -u
# bash 3.2 는 EUC-KR 로캘에서 한글이 든 줄을 읽지 못할 때가 있다(글자 배열에 달렸다). 이 셸만 C 로 읽고, 부르는 명령에는 받은 로캘을 그대로 넘긴다.
lc="${LC_ALL:-}"; export -n LC_ALL; LC_ALL=C
[ -z "$lc" ] || export LANG="$lc" LC_COLLATE="$lc" LC_CTYPE="$lc" LC_MESSAGES="$lc" LC_MONETARY="$lc" LC_NUMERIC="$lc" LC_TIME="$lc"
[ "$#" -eq 1 ] || { echo "[spec-distill] 리뷰 경로 인자 오류 — review_paths.sh <상태 파일 절대경로> 로 다시 불러라(받은 인자 ${#}개)." >&2; exit 2; }
STATE_F="$1"
case "$STATE_F" in /*.state.md) ;; *) echo "[spec-distill] 상태 파일 경로가 비었거나 자리표 그대로거나 절대경로가 아니다 — 이 컨텍스트 쌓기의 상태 파일 절대경로로 바꿔 다시 돌린다" >&2; exit 1 ;; esac
PAYLOAD="${STATE_F%.state.md}.md"
AUDIT="${PAYLOAD%.md}.audit.md"   # payload 의 audit sidecar (§6 S2+ 원문)
printf 'PAYLOAD=%s\nAUDIT=%s\n' "$PAYLOAD" "$AUDIT"
