#!/usr/bin/env bash
# review_slots.sh — 리뷰어에게 경로로 넘기는 칸 사본을 세션 폴더에 쓴다. 사본마다 끝에 새 끝 값이 붙는다.
#
#   review_slots.sh reviewer --session <id> --rv <RV> --name <리뷰어> --batch <B> --try <T> [--split [--plan-batch <P> --lines <시작>,<끝>]]
#   review_slots.sh recritic --session <id> --rv <RV>
#
# reviewer 는 보안 · 외부 리뷰어의 호출 하나에 쓸 칸 둘(의도 · 리뷰 diff)을 쓴다. --split 이 없으면 diff 전체, 있으면 묶음 계획
# (review-i1.batches)에서 --batch 묶음의 조각만이다. --plan-batch 를 주면 계획의 그 묶음에서 --lines 차례의 경로만 싣고 --batch 는
# 사본의 이름에만 쓴다. 묶음의 경로 목록은 RV 에 남는다.
# recritic 은 앞 재비판 응답(recritic.txt)을 먼저 지우고, 익명 목록 · 대응표 · diff 사본을 RV 에, 칸 넷을 세션 폴더에 쓴다.
#
# 표준 출력: 쓴 칸 사본의 경로 — reviewer 는 의도 · diff 차례로 두 줄, recritic 은 범위 · 목록 · diff · 의도 차례로 네 줄
# exit: 0 모두 썼다 · 1 리뷰어를 부르지 않는다 — git 리포 밖이거나(아무것도 남기지 않는다) 쓰지 못했다. reviewer 는 쓰지 못했으면 의도 칸
#       자리에 빈 사본을 남겨 대조가 그 시도를 실패로 세게 한다
#       2 reviewer 가 그 빈 사본도 쓰지 못했거나(그렇다는 줄이 있다), 사용법 오류(사용: 줄이 있다 — 아무것도 쓰거나 지우지 않았다)
set -u

usage() { echo "review_slots.sh: $1 — 사용: review_slots.sh reviewer --session <id> --rv <RV> --name <리뷰어> --batch <B> --try <T> [--split [--plan-batch <P> --lines <시작>,<끝>]] | review_slots.sh recritic --session <id> --rv <RV>" >&2; exit 2; }

MODE="${1:-}"
case "$MODE" in
  reviewer) { [ $# -eq 11 ] || [ $# -eq 12 ] || [ $# -eq 16 ]; } && [ "$2 $4 $6 $8 ${10}" = "--session --rv --name --batch --try" ] \
      && [ "${12---split}" = --split ] && { [ $# -ne 16 ] || [ "${13} ${15}" = "--plan-batch --lines" ]; } || usage "값을 모두 차례로 받는다"
    [[ "${11}" != --* ]] || usage "--try 의 값이 -- 로 시작한다"
    [ $# -ne 16 ] || [[ "${16}" == *,* ]] || usage "--lines 의 값에 쉼표가 없다" ;;
  recritic) [ $# -eq 5 ] && [ "$2 $4" = "--session --rv" ] || usage "--session <id> 와 --rv <RV> 를 차례로 받는다" ;;
  *) usage "첫 인자가 하는 일의 이름이 아니다" ;;
esac
[[ "$3" =~ ^[A-Za-z0-9_-]{8,}$ ]] || usage "세션 id 가 패턴([A-Za-z0-9_-]{8,}) 밖이다"

HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)" || exit 1
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — /quality-gates:quality-pipeline 은 git 리포 안에서만 돈다. 멈춘다." >&2; exit 1; }
RD="${TOP}/.claude/quality-gates/$3"
RV="$5"

attach() { python3 "$HERE/qg_nonce.py" attach "$1" "$2"; }
bundle_paths() { python3 "$HERE/review_batches.py" paths "$RD/review-i1.batches" "$1"; }

# reviewer_slots <리뷰어> <묶음> <시도> <whole | batch | lines> [<계획 묶음> <시작,끝>]
# whole 은 diff 전체, batch 는 계획의 <묶음> 전부, lines 는 <계획 묶음> 에서 <시작,끝> 차례의 경로만 싣는다.
reviewer_slots() {
  local R="$1" B="$2" T="$3" PART="$4" PLAN="${5:-}" SPAN="${6:-}" I D L=""
  I="$RD/review-i1-slot-${R}-b${B}-t${T}-intent.txt"; D="$RD/review-i1-slot-${R}-b${B}-t${T}-diff.txt"
  [ "$PART" = whole ] || L="$RV/bundle-${R}-b${B}-t${T}.txt"   # 실을 경로 목록
  case "$PART" in
    whole) ;;
    batch) bundle_paths "$B" > "$L" ;;
    lines) bundle_paths "$PLAN" > "$L.all" && sed -n "${SPAN}p" "$L.all" > "$L" ;;
  esac \
    && attach "$RV/intent-src.txt" "$I" \
    && python3 "$HERE/gen_files.py" slot --gen-files "$RD/review-i1.gen-files" --diff "$RD/review-i1.diff" ${L:+--paths-file "$L"} --out "$D" \
    && return
  rm -f "$I" "$D"
  : > "$I" || { echo "[quality-gates] ${R} 의 빈 칸 사본도 쓰지 못했다(묶음 ${B} · 시도 ${T}) — ${R} 를 실패로 센다" >&2; exit 2; }
  echo "[quality-gates] ${R} 의 칸 사본을 쓰지 못했다(묶음 ${B} · 시도 ${T}) — 이 호출을 부르지 않는다" >&2; exit 1
}

recritic_slots() {
  local S="$RD/review-i1-slot-recritic-b1-t1"
  rm -f "$RV/recritic.txt" || { echo "[quality-gates] 앞 재비판 응답(${RV}/recritic.txt)을 지우지 못했다 — 재비판을 부르지 않는다. 합성기가 재비판을 「끝 값 없음」 으로 알리면 실제 원인은 이 지우기 실패다" >&2; exit 1; }
  cp "$RD/review-i1.diff" "$RV/recritic.diff" || { echo "[quality-gates] Step 1c 의 리뷰 diff 를 재비판 폴더로 복사하지 못했다 — 재비판을 부르지 않는다" >&2; exit 1; }
  python3 "$HERE/synthesize_findings.py" prepare --findings "$RV/findings.yaml" \
    --out-findings "$RV/recritic-findings.yaml" --out-map "$RV/recritic-map.json" \
    || { echo "[quality-gates] 재비판에 줄 익명 목록을 만들지 못했다 — 재비판을 부르지 않는다" >&2; exit 1; }
  attach "$RD/review-i1.names" "${S}-scope.txt" \
    && attach "$RV/recritic-findings.yaml" "${S}-findings.txt" \
    && attach "$RV/recritic.diff" "${S}-diff.txt" \
    && attach "$RV/intent-src.txt" "${S}-intent.txt" \
    || { echo "[quality-gates] 재비판 칸 사본을 쓰지 못했다 — 재비판을 부르지 않는다" >&2; exit 1; }
}

case "$MODE" in
  reviewer)
    case $# in
      11) reviewer_slots "$7" "$9" "${11}" whole ;;
      12) reviewer_slots "$7" "$9" "${11}" batch ;;
      16) reviewer_slots "$7" "$9" "${11}" lines "${14}" "${16}" ;;
    esac ;;
  recritic) recritic_slots ;;
esac
