#!/usr/bin/env bash
# brief_advice.sh list|all <PAYLOAD 절대경로> — brief 리뷰의 참고(advisory) 목록.
# list: 리뷰 표지를 잡고(이미 이 세션 것이면 그대로) 목록을 한 번 보이고, 결과 문서에 아직 없는 항목을 `advice-missing:` 줄의 JSON 배열로 내고, audit 에 계수를 적은 뒤 표지를 푼다. 다른 세션의 표지면 건너뛰었다는 줄을 내고 0 으로 끝난다(쓰지도 풀지도 않는다).
#       세션 번호를 몰라 표지를 잡지 못했으면 쓰지 않고 3, 표지를 풀지 못했으면 2 로 끝난다.
# all: 목록 전부를 읽어 낸다. 원장에 쓰지 않는다.
# 인자가 틀리면 원장을 건드리지 않고 2 로 끝난다.
set -u
# bash 3.2 는 EUC-KR 로캘에서 한글이 든 줄을 읽지 못할 때가 있다(글자 배열에 달렸다). 이 셸만 C 로 읽고, 부르는 명령에는 받은 로캘을 그대로 넘긴다.
lc="${LC_ALL:-}"; export -n LC_ALL; LC_ALL=C
[ -z "$lc" ] || export LANG="$lc" LC_COLLATE="$lc" LC_CTYPE="$lc" LC_MESSAGES="$lc" LC_MONETARY="$lc" LC_NUMERIC="$lc" LC_TIME="$lc"
SD="$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)"
case "$#:${1:-}" in 2:list|2:all) ;; *) echo "[spec-distill] 참고(advisory) 목록 인자 오류 — brief_advice.sh list|all <PAYLOAD 절대경로> 로 다시 불러라(받은 인자 ${#}개)." >&2; exit 2 ;; esac
PAYLOAD="$2"
harness_sid=""
[ "$1" = all ] || harness_sid="$(python3 "$SD/scripts/state_path.py" session-id || true)"
ROOT="$(python3 "$SD/scripts/state_path.py" state-root-for "$PAYLOAD" || true)"
STATE_DIR="$(python3 "$SD/scripts/docreview_state.py" state-dir-for --root "$ROOT" --doc "$PAYLOAD" || true)"
[ -z "${STATE_DIR:-}" ] || python3 "$SD/scripts/state_path.py" path-inside --root "${ROOT%/.claude/spec-distill}" "$STATE_DIR" || STATE_DIR=""
if [ "$1" = all ]; then
  if [ -z "${STATE_DIR:-}" ] || [ ! -f "$STATE_DIR/docreview-state.md" ]; then
    echo "[spec-distill] 참고(advisory) 목록 없음 — brief 리뷰 원장을 찾지 못했다(STATE_DIR='${STATE_DIR:-}'). 게이트 앞 글에 싣는다."; exit 0
  fi
  adv_all="$(python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR")" \
    || { echo "[spec-distill] 참고 전부 보기 실패 — 엔진 원장을 읽지 못했다. 게이트 앞 글에 싣는다."; exit 0; }
  printf '%s' "$adv_all" | python3 -I -X utf8 -c '
import json, sys
items = json.load(sys.stdin).get("items") or []
print("참고 전부 %d건" % len(items))
for it in items:
    print("- [%s] %s — %s" % (it.get("category"), it.get("anchor"), " ".join(str(it.get("summary") or "").split())))
'
  exit
fi
AUDIT="${PAYLOAD%.md}.audit.md"
STATE="${PAYLOAD%.md}.state.md"
wt_top="$(python3 "$SD/scripts/state_path.py" payload-root "$PAYLOAD")" || wt_top=""
paths_ok=0; [ -n "$wt_top" ] && python3 "$SD/scripts/state_path.py" path-inside --root "$wt_top" "$PAYLOAD" "$AUDIT" "$STATE" && paths_ok=1
lm_rc=0
if [ "$paths_ok" -eq 1 ] && [ -n "${STATE_DIR:-}" ] && [ -d "$STATE_DIR" ] && [ -n "${harness_sid:-}" ]; then
  python3 "$SD/scripts/ledger_marker.py" acquire --dir "$STATE_DIR" --session "$harness_sid" >/dev/null || lm_rc=$?
fi
if [ "$paths_ok" -ne 1 ]; then
  echo "[spec-distill] 참고(advisory) 목록 건너뜀 — brief · audit · 상태 파일의 자리를 확인하지 못했거나, 링크를 거치거나 작업 트리 밖인 경로가 있다(위 사유 · PAYLOAD='${PAYLOAD}'). audit 에 쓰지 않는다. 게이트 앞 글에 싣는다."
elif [ -z "${STATE_DIR:-}" ] || [ ! -f "$STATE_DIR/docreview-state.md" ]; then
  echo "[spec-distill] 참고(advisory) 목록 없음 — brief 리뷰 원장이 없다(STATE_DIR='${STATE_DIR:-}'): 리뷰가 skip 됐거나 원장이 정리됐다. 게이트 앞 글에 싣는다."
elif [ "$lm_rc" -eq 3 ]; then
  echo "[spec-distill] 참고(advisory) 목록 건너뜀 — 이 원장의 표지가 다른 세션 것이다(rc ${lm_rc}). 박제 · 계수 · 표시를 하지 않는다. 게이트 앞 글에 싣는다."
elif [ "$lm_rc" -ne 0 ]; then
  echo "[spec-distill] 참고(advisory) 목록 건너뜀 — 표지를 확인하지 못했다(rc ${lm_rc}) — 원장 쓰기를 하지 않는다. 박제 · 계수 · 표시를 하지 않는다. 게이트 앞 글에 싣는다."
else
  g_out="$(python3 "$SD/scripts/ledger_marker.py" check --dir "$STATE_DIR" --session "$harness_sid" 2>&1)" || { printf '%s\n' "$g_out"; case "$g_out" in *"표지 없음"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 없다(끝맺음 펜스가 풀었다). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; *"다른 세션"*) echo "[spec-distill] 원장 쓰기를 멈췄다 — 이 문서의 리뷰 표지가 이 세션 것이 아니다(위 사유). 이어 가려면 원장 열기의 표지 질문에서 「이어 씀」을 고른다.";; *) echo "[spec-distill] 원장 쓰기를 멈췄다 — 리뷰 표지를 확인하지 못했다(위 사유). 원장 열기 펜스(ledger-open)를 먼저 다시 돌려라.";; esac; exit 3; }
  adv_rc=0
  adv_list="$(python3 "$SD/scripts/docreview_state.py" advice-list --state-dir "$STATE_DIR" 2>&1)" || adv_rc=$?
  adv_out="$adv_list"
  [ "$adv_rc" -ne 0 ] || echo "advice-list: $adv_list"
  # 빠진 항목은 원장과 결과 문서만으로 가린다 — 프로필 파일이 없어 목록을 읽지 못해도 낸다.
  if adv_missing="$(python3 "$SD/scripts/brief_resume.py" missing --payload "$PAYLOAD")"; then echo "advice-missing: $adv_missing"
  else echo "[spec-distill] 결과 문서에 아직 없는 참고 항목을 가리지 못했다(위 사유) — 게이트 앞 글에 싣는다."; fi
  if [ "$adv_rc" -eq 0 ]; then
    adv_out="$(python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" --log-file "$AUDIT" --render --where "brief §3 · §5" 2>&1)" || adv_rc=$?
    [ "$adv_rc" -ne 0 ] || printf '%s\n' "$adv_out"
  fi
  if [ "$adv_rc" -ne 0 ]; then
    printf '%s\n' "$adv_out" >&2
    echo "[spec-distill] 참고 목록 판독 · 표시 실패(rc $adv_rc) — 위 stderr 사유를 게이트 앞 글에 싣는다."
    printf '%s' "$adv_out" | grep -qE '"reason": "(profile_has_no_must_catch|advice_module_missing)"' || python3 "$SD/scripts/docreview_state.py" advice --state-dir "$STATE_DIR" --render --where "brief §3 · §5" || echo "[spec-distill] 참고 목록 표시도 실패했다 — 목록 본문 없음을 게이트 앞 글에 싣는다."
  fi
fi
[ -z "${STATE_DIR:-}" ] || [ ! -d "$STATE_DIR" ] || [ -z "${harness_sid:-}" ] || python3 "$SD/scripts/ledger_marker.py" release --dir "$STATE_DIR" --session "$harness_sid"
