#!/usr/bin/env bash
# run_record.sh — 끝 표를 내고, 이번 실행의 결과를 세션 폴더의 result.md 끝에 절로 덧붙인다.
#
#   run_record.sh --session <id> --synth <합성 출력 경로 | 빈 값>    표준 입력: 고칠 목록 · 파일 서술자 3: codex 기록
#
# 합성이 없던 실행(trivia · 걸러진 diff 가 빈 실행)은 --synth 에 빈 값을 준다. codex 기록은 이 실행이 codex 를 불렀을 때
# (codex/prompt.md 가 있을 때)만 쓴다. 두 글은 데이터다 — 풀거나 고치지 않고 받은 그대로 옮긴다.
# 절의 차례와 뜻은 skills/quality-pipeline/references/state-file-format.md 에 있다.
#
# 끝 표의 「결과」 칸은 finished 다. 「판정」 칸에 넣는 값(verdict.out 의 마지막 줄)이 비었거나 공백뿐이면 「판정 없음」 이다.
#
# 판정 절은 verdict.out 을 그대로 옮긴다. 앞 실행의 것은 준비 단계가, 앞서 나온 판정은 판정 스크립트가 시작할 때 지운다 —
# 판정이 멈춘 뒤면 옮길 글이 없어 절이 비고, 그렇다고 알린다. 판정 스크립트를 부르지 않았거나 세션 번호 없이 불렀으면 앞 판정이
# 남아 있을 수 있고, 여기서는 가리지 못한다.
#
# 표준 출력: 끝 표. 읽지 못한 파일은 표준 오류로 낸다.
# exit: 0 덧붙였다 · 1 git 리포 밖이거나 result.md 에 쓰지 못했다 · 2 사용법 오류(파일 서술자 3 이 닫힌 것 포함) — 아무것도 쓰지 않았다.
#       마지막 절(## 뒤집기)을 옮기지 못하면 그 cat 의 종료 코드다
set -u

usage() { echo "run_record.sh: $1. 아무것도 적지 않았다 — 사용: run_record.sh --session <id> --synth <합성 출력 경로 | 빈 값> 3< <codex 기록> < <고칠 목록>" >&2; exit 2; }

{ [ $# -eq 4 ] && [ "$1" = --session ] && [ "$3" = --synth ]; } || usage "--session <id> 와 --synth 를 차례로 받는다"
[[ "$2" =~ ^[A-Za-z0-9_-]{8,}$ ]] || usage "세션 id 가 패턴([A-Za-z0-9_-]{8,}) 밖이다"
SYN="$4"
{ true <&3; } 2>/dev/null || usage "codex 기록 자리(파일 서술자 3)가 없다"

HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)" || exit 1
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — /quality-gates:quality-pipeline 은 git 리포 안에서만 돈다. 멈춘다." >&2; exit 1; }
RD="${TOP}/.claude/quality-gates/$2"

LAST="$(tail -n 1 "$RD/verdict.out")"
case "$LAST" in *[![:space:]]*) OUTCOME=finished ;; *) OUTCOME='판정 없음' ;; esac
printf '판정\t%s\n결과\t%s\n' "$LAST" "$OUTCOME" \
  | "$HERE/render-terminal.py" table --title "Quality Gates — 끝"
if [ ! -f "$RD/verdict.out" ] || [ ! -r "$RD/verdict.out" ] || [ ! -s "$RD/verdict.out" ]; then
  echo "[quality-gates] 판정을 옮기지 못했다 — 세션 폴더의 verdict.out 이 없거나 비었거나 읽지 못한다. 끝 표의 판정 칸과 result.md 의 「판정」 절이 빈다" >&2
fi
{
  printf '\n## 판정\n\n'; cat "$RD/verdict.out"
  if [ -f "$RD/range-scope.txt" ]; then printf '\n## 범위\n\n'; cat "$RD/range-scope.txt"; fi
  DP="$RD/review-i1.doc-paths"; SSF="$RD/review-i1.self-state"
  if [ -s "$DP" ]; then
    printf '\n## 문서 경로\n\n'; awk '/^(exclude|kept)\t/{exit} /^(doc_paths_source|doc_paths|bad_patterns|excluded|kept_model): /' "$DP"
    if [ -f "$SSF" ]; then printf 'self_state: %s\n' "$(grep -c . "$SSF")"; else echo "self_state: -"; fi
  fi
  GF="$RD/review-i1.gen-files"
  if [ -s "$GF" ]; then printf '\n## 생성 파일\n\n'; python3 "$HERE/gen_files.py" section "$GF" || sed -n '1,6p' "$GF"; fi
  printf '\n## 지적\n\n'; if [ -f "$SYN" ] && grep -q '^| 심각도 |' "$SYN"; then sed -n '/^| 심각도 |/,/^$/p' "$SYN"; else echo "(없음)"; fi
  if [ -n "$SYN" ] && { [ ! -f "$SYN" ] || [ ! -r "$SYN" ]; }; then
    echo "[quality-gates] 합성 출력을 읽지 못했다 — ${SYN}. result.md 의 「지적」 절에 (없음)으로 적지만 지적이 없다는 뜻이 아니다" >&2
  fi
  if [ -f "$SYN" ] && grep -q '^| 번호 | 위치 | 원래 심각도 |' "$SYN"; then printf '\n## 낮춘 지적\n\n'; sed -n '/^| 번호 | 위치 | 원래 심각도 |/,/^$/p' "$SYN"; fi
  if [ -f "$RD/codex/prompt.md" ]; then printf '\n## codex\n\n'; cat <&3; fi
  printf '\n## 고칠 목록\n\n'; cat
  printf '\n## 차등 테스트\n\n'; if [ -f "$RD/differential.yaml" ]; then cat "$RD/differential.yaml"; else echo "(이번 실행에 차등 출력 없음)"; fi
  OV="$RD/suite-overlap.txt"; OV_KIND=""; OV_WHO=""; OV_AT=""; OV_IN=""; OV_NO=""
  if [ -f "$OV" ] && [ -r "$OV" ] && [ -s "$OV" ]; then
    IFS="$(printf '\t')" read -r OV_KIND OV_WHO OV_AT < "$OV"
    case "$OV_KIND" in
      busy) OV_IN="잠금 주인: ${OV_WHO} · ${OV_AT}" ;;
      unusable) OV_IN="잠금을 쓸 수 없었다" ;;
      *) OV_NO="겹침 기록을 읽지 못했다" ;;
    esac
  elif [ -e "$OV" ] || [ -L "$OV" ]; then
    if [ -f "$OV" ] && [ ! -s "$OV" ]; then OV_NO="겹침 기록이 비어 있다"; else OV_NO="겹침 기록을 읽지 못했다"; fi
  fi
  if [ -n "$OV_IN" ]; then printf '\n- 겹침: 차등 테스트가 다른 전체 테스트와 겹쳐 돌았다 — 결과가 경합일 수 있다(%s)\n' "$OV_IN"; fi
  if [ -n "$OV_NO" ]; then printf '\n- 겹침: 차등 테스트가 다른 전체 테스트와 겹쳐 돌았는지 확인하지 못했다(%s)\n' "$OV_NO"; fi
  if [ -s "$RD/differential-not-counted.md" ]; then printf '\n커버리지로 세지 않은 테스트:\n\n'; cat "$RD/differential-not-counted.md"; fi
  if [ -s "$RD/e2e-record.md" ]; then printf '\n## e2e\n\n'; cat "$RD/e2e-record.md"; fi
  if [ -s "$RD/e2e-flip.md" ]; then printf '\n## 뒤집기\n\n'; cat "$RD/e2e-flip.md"; fi
} >> "$RD/result.md"
