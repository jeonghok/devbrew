#!/usr/bin/env bash
# reviewer_models.sh — 이 실행의 리뷰어가 도는 모델 · 추론 강도를 알리는 줄을 낸다. 읽기만 한다.
#
#   reviewer_models.sh --leader <모델> [--named <모델> [--for <리뷰어 이름들>]]
#
# --leader 는 맨 위 리더의 모델이다. --named 는 사용자가 쓰라고 말한 더 높은 모델이고, 비었으면 말하지 않은 것이다.
# --for 는 그 모델을 쓰라고 말한 리뷰어 이름들이고, 비었으면 모든 리뷰어다. 말한 모델이 없으면 --for 는 쓰지 않는다.
# 등급 표의 값은 model_tier.py 가 부른 자리의 레포 설정과 사용자 설정에서 읽는다. 읽지 못해도 멈추지 않고 그 까닭을 줄에 싣는다.
#
# 표준 출력: `> [quality-gates] …` 줄 한둘. 일부 리뷰어에만 말한 모델이 있으면 셋까지다. 표준 오류는 사용법 오류뿐이다.
# exit: 0 알림을 냈다 · 2 사용법 오류
set -u

usage() { echo "reviewer_models.sh: $1 — 사용: reviewer_models.sh --leader <모델> [--named <모델> [--for <리뷰어 이름들>]]" >&2; exit 2; }

{ [ $# -eq 2 ] || [ $# -eq 4 ] || [ $# -eq 6 ]; } && [ "$1" = --leader ] && [ "${3---named}" = --named ] && [ "${5---for}" = --for ] \
  || usage "--leader · --named · --for 를 값과 함께 차례로 받는다"
LEADER="$2"; named="${4:-}"; named_for="${6:-}"

HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)" || exit 1

tier_line="$(python3 "$HERE/model_tier.py" tier strong --leader "$LEADER" 2>/dev/null)" || tier_line=""
tier_note="$(python3 "$HERE/model_tier.py" tier strong --leader "$LEADER" 2>&1 >/dev/null | sed 's/^\[[a-z-]*\] //')"
tier_src="$(printf '%s\n' "$tier_note" | grep '^값의 출처: ' | head -1)"; tier_why="$(printf '%s\n' "$tier_note" | paste -sd ' ' -)"; tier_cap="$(printf '%s\n' "$tier_note" | grep '^리더 모델' | head -1)"
who="리뷰어 모델"; if [ -n "$named" ]; then echo "> [quality-gates] 리뷰어 모델: ${named}${tier_line:+ · 추론 강도 ${tier_line#* }}(사용자가 말함 — ${named_for:-모든 리뷰어})"; who="그 밖의 리뷰어 모델"; fi
if [ -n "$named" ] && [ -z "$named_for" ]; then case "${tier_line:+${tier_cap}}" in "리더 모델로 띄운다"*) tier_cap="설정을 읽지 못해 추론 강도는 기본값이다 — ${tier_cap#* — }" ;; *) tier_cap="" ;; esac; [ -n "$tier_line" ] || tier_cap="설정을 읽지 못해 추론 강도를 정하지 않는다 — ${tier_why:-사유를 받지 못했다}"
elif [ -n "$tier_line" ]; then echo "> [quality-gates] ${who}: ${tier_line%% *} · 추론 강도 ${tier_line#* }(등급 센(strong) · ${tier_src})"; else echo "> [quality-gates] ${who}: agent 정의에 적힌 모델, 없으면 하위 agent 기본 모델 설정이나 세션 모델(설정을 읽지 못함 — ${tier_why:-사유를 받지 못했다})"; fi
if [ -n "$tier_cap" ]; then echo "> [quality-gates] ${tier_cap}"; fi
