#!/usr/bin/env bash
# research_prep.sh <조사> — 조사 하나를 띄우기 직전에 웹 끄기(DEVBREW_SPEC_DISTILL_DISABLE_WEB 이 정확히 1) · 조사 주장 계약 · 최신 근거 요약을 확인하고, 실을 글을 낸다.
# <조사>: repo-researcher | open-researcher | coverage-mapper | blind-spot-prober | steelman-builder | web-landscape
# 표준 출력의 첫 줄이 판결 `research-prep: GO` · `research-prep: SKIP` 이다. GO 뒤에 그 조사에 실을 글이 온다 — web_disabled= 줄(coverage-mapper), <claims_contract> 블록, <fresh_evidence> 블록(open-researcher).
# SKIP 의 까닭과 대신 할 일은 표준 오류에 낸다. GO 와 웹이 꺼진 SKIP 은 0, 계약이나 요약을 읽지 못한 SKIP 은 1, 인자가 틀리면 판결 없이 2 로 끝난다.
set -u
# bash 3.2 는 EUC-KR 로캘에서 한글이 든 줄을 읽지 못할 때가 있다(글자 배열에 달렸다). 이 셸만 C 로 읽고, 부르는 명령에는 받은 로캘을 그대로 넘긴다.
lc="${LC_ALL:-}"; export -n LC_ALL; LC_ALL=C
[ -z "$lc" ] || export LANG="$lc" LC_COLLATE="$lc" LC_CTYPE="$lc" LC_MESSAGES="$lc" LC_MONETARY="$lc" LC_NUMERIC="$lc" LC_TIME="$lc"
SD="$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)"
# off: 웹이 꺼졌을 때의 줄(빈 값이면 웹을 보지 않는다). way: 계약을 읽지 못했을 때 대신 할 일(빈 값이면 계약을 싣지 않는다).
case "$#:${1:-}" in
  1:repo-researcher) off=""; way="본체가 직접 조사한다." ;;
  1:open-researcher) off="open-researcher 를 띄우지 않는다. 레포 질문은 repo-researcher 로 보내고, 웹 질문은 「웹이 꺼져 확인하지 못함」으로 «지금 이해»에 불확실로 적는다."; way="본체가 직접 조사한다." ;;
  1:coverage-mapper) off="coverage-mapper가 codebase 근거만 사용"; way="state 본문 ## audit §2 대기 줄 에 - coverage-mapper 0 (unavailable: 계약 배달 실패) 를 적는다(상태 파일이 아직 없으면 파일을 만들 때)." ;;
  1:blind-spot-prober) off="blind-spot-prober 자동 생략, inline premortem으로 전환"; way="inline premortem 으로 강등한다." ;;
  1:steelman-builder) off="steelman 자동 생략, 사용자에게 의심 방향 수동 확인 요청"; way="수동 의심 게이트로 전환한다." ;;
  1:web-landscape) off="landscape 생략, codebase 근거만 사용"; way="" ;;
  *) echo "[spec-distill] 조사 준비 인자 오류 — research_prep.sh <repo-researcher|open-researcher|coverage-mapper|blind-spot-prober|steelman-builder|web-landscape> 로 다시 불러라(받은 인자 ${#}개). 판결이 없으니 아직 띄우지 않는다." >&2; exit 2 ;;
esac
web_disabled=false
if [ -n "$off" ] && [ "${DEVBREW_SPEC_DISTILL_DISABLE_WEB:-0}" = 1 ]; then
  web_disabled=true
  printf '%s\n' "[spec-distill] web 비활성 — ${off}" >&2
  [ "$1" = coverage-mapper ] || { echo "research-prep: SKIP"; exit 0; }
fi
# 판결은 실을 글을 다 읽은 뒤에 낸다.
bad=0
if [ "$1" = open-researcher ]; then
  FE="$SD/references/fresh-evidence.md"
  fe_rc=0; FRESH_EVIDENCE="$(awk '/<!-- order-summary:end -->/{f=0} f; /<!-- order-summary:begin -->/{f=1}' "$FE")" || fe_rc=$?
  if [ "$fe_rc" -ne 0 ] || [ -z "$FRESH_EVIDENCE" ]; then
    bad=1; printf '%s\n' "[spec-distill] 신선한 근거 요약을 읽지 못했다(rc ${fe_rc}): ${FE} — open-researcher 를 띄우지 않고 본체가 직접 조사한다." >&2
  fi
fi
if [ -n "$way" ]; then
  CLAIMS="$SD/references/research-claims.md"
  claims_rc=0; CLAIMS_CONTRACT="$(cat "$CLAIMS")" || claims_rc=$?
  if [ "$claims_rc" -ne 0 ] || [ -z "$CLAIMS_CONTRACT" ]; then
    bad=1; printf '%s\n' "[spec-distill] 조사 주장 계약을 읽지 못했다(cat rc ${claims_rc}): ${CLAIMS} — 이 장치를 dispatch 하지 않는다. 컨텍스트 쌓기는 계속하고, 그 차원을 자동으로 닫지 않는다. ${way}" >&2
  fi
fi
[ "$bad" -eq 0 ] || { echo "research-prep: SKIP"; exit 1; }
echo "research-prep: GO"
[ "$1" != coverage-mapper ] || echo "web_disabled=${web_disabled}"
[ -z "$way" ] || printf '<claims_contract>\n%s\n</claims_contract>\n' "$CLAIMS_CONTRACT"
[ "$1" != open-researcher ] || printf '<fresh_evidence>\n%s\n</fresh_evidence>\n' "$FRESH_EVIDENCE"
