#!/usr/bin/env bash
# run_verdict.sh — 결과 줄(`qg-verdict-args: …`)을 표준 입력으로 받아 검사하고 verdict.py 로 판정을 만든다.
#
#   run_verdict.sh <final|trivia|scope-empty> --session <id>
#
# 표준 입력은 자리마다 한 줄이고 `<자리 이름> <값>` 꼴이다. final 은 QG_ARGS_R(리뷰) · QG_ARGS_RR(되올린 뒤 리뷰) ·
# QG_ARGS_D(차등) · QG_ARGS_S(범위) · QG_ARGS_E(e2e)를, trivia 와 scope-empty 는 QG_ARGS_S 만 받는다. QG_ARGS_RR 의 값은
# 결과 줄이나 `되올림 없음`, QG_ARGS_S 의 값은 결과 줄이나 `범위 아님`(지금 체크아웃한 커밋을 쓴다)이다. 자리 이름이 없는
# 줄은 앞 자리의 이어진 줄이다 — 한 자리에 줄이 둘 이상이면 어느 것이 이번 실행의 것인지 고르지 않고 멈춘다(공백뿐인 줄은 세지 않는다.
# 다만 QG_ARGS_RR 뒤에서는 빈 줄만 세지 않고, 빈칸이나 탭이 든 줄이 이어지면 멈춘다).
#
# 세션 폴더의 글은 읽지 않는다 — 검사받는 코드가 그 폴더를 고칠 수 있다. 여는 파일은 쓰는 verdict.out 하나다.
# 앞서 나온 verdict.out 은 시작할 때 지운다 — 이번 판정이 멈추면 앞 판정이 기록되거나 게시되지 않는다. 부르는 법이 틀려
# 2 로 끝날 때도 인자에 꼴이 맞는 세션 번호가 있으면 지운다. 번호를 알 수 없으면 지울 파일을 찾을 수 없어 앞 판정이 남는다.
#
# 표준 출력: `verdict rc=<verdict.py 의 종료 코드, 파일에 쓰지 못했으면 1>` 과 방금 만든 판정 글(verdict.out 에 쓴 글과 같다).
# exit: 0 판정 명령을 돌렸다(판정이 나왔는지는 verdict rc 로 읽는다) · 1 git 리포 밖이거나, 앞의 verdict.out 을 지우지 못했거나(판정 줄 없음), 새로 만들지 못했다 ·
#       2 사용법 오류(판정 줄 없음) · 4 결과 줄이나 자리가 틀렸다(판정 줄 없음)
set -u

usage() { echo "run_verdict.sh: $1 — 사용: run_verdict.sh <final|trivia|scope-empty> --session <id>" >&2; exit 2; }
stop() { echo "[quality-gates] $1" >&2; exit 4; }

MODE="${1:-}"; BAD=""; SLOTS=""
case "$MODE" in
  final) SLOTS="QG_ARGS_R QG_ARGS_RR QG_ARGS_D QG_ARGS_S QG_ARGS_E" ;;
  trivia|scope-empty) SLOTS="QG_ARGS_S" ;;
  *) BAD="첫 인자가 갈래 이름이 아니다" ;;
esac
{ [ $# -eq 3 ] && [ "$2" = --session ]; } || { [ -n "$BAD" ] || BAD="--session <id> 하나를 받는다"; }
SID=""; PREV=""
for ARG in "$@"; do
  [ "$PREV" = --session ] && [[ "$ARG" =~ ^[A-Za-z0-9_-]{8,}$ ]] && { SID="$ARG"; break; }
  PREV="$ARG"
done
[ -n "$SID" ] || { [ -n "$BAD" ] || BAD="세션 id 가 패턴([A-Za-z0-9_-]{8,}) 밖이다"; usage "$BAD"; }
[ -z "$BAD" ] || [ "$(git rev-parse --is-inside-work-tree 2>/dev/null)" = true ] || usage "$BAD"

HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)" || exit 1
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — /quality-gates:quality-pipeline 은 git 리포 안에서만 돈다. 멈춘다." >&2; exit 1; }
VERDICT_FILE="${TOP}/.claude/quality-gates/${SID}/verdict.out"
if ! rm -f -- "$VERDICT_FILE"; then
  echo "[quality-gates] 세션 폴더의 verdict.out 을 지우지 못했다 — 앞서 나온 판정이 남아 있을 수 있고, 그 글은 이번 판정이 아니다. 위 오류를 보이고 판정 없이 멈춘다" >&2
  [ -n "$BAD" ] || exit 1
fi
[ -z "$BAD" ] || usage "$BAD"

# ── 자리 읽기 ──
R_LINE=""; RR_LINE=""; RR_EXTRA=""; D_LINE=""; S_LINE=""; E_LINE=""
MANY=""   # 줄이 둘 이상인 자리들(QG_ARGS_RR 은 RR_EXTRA 가 맡는다)
N=0; SLOT=""; FILLED=" "
while IFS= read -r LINE || [ -n "$LINE" ]; do
  N=$((N+1)); NAME="${LINE%% *}"
  case "$LINE" in
    *QG_ARGS_*) case " $SLOTS " in *" $NAME "*) ;; *) NAME="" ;; esac ;;
    *) case "$SLOT:$LINE" in
         :*) NAME="" ;;
         QG_ARGS_RR:*) RR_EXTRA="$RR_EXTRA$LINE"; continue ;;
         *:*[![:space:]]*) case " $MANY" in *" $SLOT "*) ;; *) MANY="$MANY$SLOT " ;; esac; continue ;;
         *) continue ;;
       esac ;;
  esac
  [ -n "$NAME" ] || stop "판정 입력의 ${N}번째 줄이 이 판정이 받는 자리 이름(${SLOTS})으로 시작하지 않는다 — 자리마다 한 줄, 자리 이름 · 공백 하나 · 값 꼴로 넣는다. 판정 줄을 만들지 않는다"
  case "$FILLED" in *" $NAME "*) stop "판정 입력에 같은 자리(${NAME})가 두 번 있다 — 자리마다 한 줄만 넣는다. 판정 줄을 만들지 않는다" ;; esac
  SLOT="$NAME"; FILLED="$FILLED$NAME "
  VALUE=""; case "$LINE" in *" "*) VALUE="${LINE#* }" ;; esac
  case "$NAME" in
    QG_ARGS_R) R_LINE="$VALUE" ;; QG_ARGS_RR) RR_LINE="$VALUE" ;; QG_ARGS_D) D_LINE="$VALUE" ;;
    QG_ARGS_S) S_LINE="$VALUE" ;; QG_ARGS_E) E_LINE="$VALUE" ;;
  esac
done

need_scope_line() {
  [ -n "$S_LINE" ] || stop "판정에 넘길 범위 결과 줄이 비었다 — 범위 리뷰면 Preflight 의 리뷰 트리 펜스가 낸 줄을, 아니면 범위 아님 을 글자 그대로 넣는다. 판정 줄을 만들지 않는다"
}

# words <이름> <올 수 있는 이름들> <줄> [모양이 틀렸을 때의 안내] — 줄을 검사해 낱말을 A 에 담는다.
words() {
  local name="$1" may="$2" line="$3" hint="${4:-}" w rest seen=" " need=""
  printf '%s\n' "$line" | grep -Eqx 'qg-verdict-args:( --[a-z][a-z-]*( [0-9a-z][0-9a-z-]*)?)+' \
    || stop "${name} 결과 줄이 정해진 모양(qg-verdict-args: --이름 값 …)이 아니다${hint} — 판정 줄을 만들지 않는다"
  A=(); rest="${line#qg-verdict-args: }"
  while [ -n "$rest" ]; do
    w="${rest%% *}"; case "$rest" in *" "*) rest="${rest#* }" ;; *) rest="" ;; esac
    case "$w" in
      --*)
        [ -z "$need" ] || stop "${name} 결과 줄의 ${need} 에 값이 없다 — 판정 줄을 만들지 않는다"
        case "$may" in *" $w "*) ;; *) stop "${name} 결과 줄에 이 줄에 올 수 없는 값(${w})이 있다 — 판정 줄을 만들지 않는다" ;; esac
        case "$seen" in *" $w "*) [ "$w" = --reason ] || stop "${name} 결과 줄에 같은 값(${w})이 두 번 있다 — 판정 줄을 만들지 않는다" ;; esac
        seen="$seen$w "
        case "$w" in --defect|--review-blocked|--angle-absent) ;; *) need="$w" ;; esac ;;
      -*) stop "${name} 결과 줄에 - 로 시작하는 값(${w})이 있다 — 판정 줄을 만들지 않는다" ;;
      *) [ -n "$need" ] || stop "${name} 결과 줄에 이름 없는 값(${w})이 있다 — 판정 줄을 만들지 않는다"; need="" ;;
    esac
    A+=("$w")
  done
  [ -z "$need" ] || stop "${name} 결과 줄의 ${need} 에 값이 없다 — 판정 줄을 만들지 않는다"
}

# not_looser — 되올린 뒤 리뷰 줄이 차등 테스트 전 리뷰 줄보다 느슨하면 멈춘다.
not_looser() {
  local r=" ${R_LINE#qg-verdict-args: } " rr=" ${RR_LINE#qg-verdict-args: } " b0 b1 rest w prev="" lost
  b0="${r#* --blocking }"; b0="${b0%% *}"; b1="${rr#* --blocking }"; b1="${b1%% *}"
  case "$b0" in ''|*[!0-9]*|??????????*) b0=x ;; esac; case "$b1" in ''|*[!0-9]*|??????????*) b1=x ;; esac
  { [ "$b0" != x ] && [ "$b1" != x ] && [ "$b1" -ge "$b0" ]; } \
    || stop "되올린 뒤 리뷰 결과 줄의 막는 지적 수가 차등 테스트 전 리뷰 결과 줄보다 적거나 읽을 수 없다 — 세션 폴더가 바뀌었을 수 있다. 판정 줄을 만들지 않는다"
  rest="${R_LINE#qg-verdict-args: }"
  while [ -n "$rest" ]; do
    w="${rest%% *}"; case "$rest" in *" "*) rest="${rest#* }" ;; *) rest="" ;; esac
    lost=""
    case "$w" in --defect|--review-blocked|--angle-absent) case "$rr" in *" $w "*) ;; *) lost="$w" ;; esac ;; esac
    [ "$prev" != --reason ] || case "$rr" in *" --reason $w "*) ;; *) lost="--reason $w" ;; esac
    [ -z "$lost" ] || stop "되올린 뒤 리뷰 결과 줄에 차등 테스트 전 리뷰 결과 줄의 ${lost} 가 없다 — 세션 폴더가 바뀌었을 수 있다. 판정 줄을 만들지 않는다"
    prev="$w"
  done
}

# ── 판정 인자 ──
if [ "$MODE" = final ]; then
  [ -n "$R_LINE" ] && [ -n "$D_LINE" ] || stop "판정에 넘길 리뷰 결과 줄이나 차등 테스트 결과 줄이 비었다 — 판정 줄을 만들지 않는다"
  [ -n "$RR_LINE" ] || stop "되올리기 여부가 비었다 — 되올리지 않았으면 되올림 없음 을 적어라. 판정 줄을 만들지 않는다"
  [ -z "$RR_EXTRA" ] || stop "되올린 뒤 리뷰 자리에 줄이 둘 이상이다 — 한 줄만 넣는다(되올리지 않았으면 되올림 없음). 판정 줄을 만들지 않는다"
  REVIEW_MAY=" --blocking --optional --defect --review-blocked --angle-absent --reason "
  words "리뷰" "$REVIEW_MAY" "$R_LINE"; R_ARGS=("${A[@]}")
  RR_ARGS=()
  if [ "$RR_LINE" != "되올림 없음" ]; then
    words "되올린 뒤 리뷰" "$REVIEW_MAY" "$RR_LINE" " — 되올리지 않았으면 되올림 없음 을 글자 그대로 적어라"; RR_ARGS=("${A[@]}")
  fi
  words "차등 테스트" " --new-failures --defect --reason " "$D_LINE"; D_ARGS=("${A[@]}")
  need_scope_line
  if [ "$S_LINE" = "범위 아님" ]; then S_ARGS=(--sha "$(git rev-parse --short HEAD)")
  else words "범위" " --sha " "$S_LINE"; S_ARGS=("${A[@]}"); fi
  if [ "${#RR_ARGS[@]}" -gt 0 ]; then not_looser; R_ARGS=("${RR_ARGS[@]}"); fi
  [ -n "$E_LINE" ] || stop "판정에 넘길 e2e 결과 줄이 비었다 — finish.md 의 E6 펜스가 낸 줄을 넣는다(걷지 않은 실행도 E6 을 돈다). 판정 줄을 만들지 않는다"
  case "$E_LINE" in "qg-verdict-args: --e2e "*) ;; *) stop "e2e 결과 줄이 정해진 모양(qg-verdict-args: --e2e <칸>)이 아니다 — 판정 줄을 만들지 않는다" ;; esac
  E_STATE="${E_LINE#qg-verdict-args: --e2e }"; E_OV=""
  case "$E_STATE" in *" --e2e-overridden") E_STATE="${E_STATE% --e2e-overridden}"; E_OV="--e2e-overridden" ;; esac
  case "$E_STATE" in
    pass|fail|미확인|무효|"안 함"|"걸을 것 없음"|"걸을 도구 없음"|"꺼짐(kill switch)") ;;
    *) stop "e2e 결과 줄의 칸이 정해진 값이 아니다 — 판정 줄을 만들지 않는다" ;;
  esac
  E_ARGS=(--e2e "$E_STATE"); [ -z "$E_OV" ] || E_ARGS+=("$E_OV")
  ARGS=(--line "${R_ARGS[@]}" "${D_ARGS[@]}" "${S_ARGS[@]}" "${E_ARGS[@]}")
else
  need_scope_line
  if [ "$S_LINE" = "범위 아님" ]; then S_ARGS=(--sha "$(git rev-parse --short HEAD)")
  else
    printf '%s\n' "$S_LINE" | grep -Eqx 'qg-verdict-args: --sha [0-9a-f]+' \
      || stop "범위 결과 줄이 정해진 모양(qg-verdict-args: --sha 커밋)이 아니다 — 판정 줄을 만들지 않는다"
    S_ARGS=(--sha "${S_LINE#qg-verdict-args: --sha }")
  fi
  case "$MODE" in trivia) WHY=(--reason trivia) ;; *) WHY=(--reason scope-empty) ;; esac
  ARGS=("${WHY[@]}" --line --blocking 0 --optional 0 --new-failures unmeasured "${S_ARGS[@]}" --e2e '안 함')
fi
[ -z "$MANY" ] || stop "판정 입력의 ${MANY}자리에 줄이 둘 이상이다 — 자리마다 이번 실행의 맞는 결과 줄 하나만 넣어 판정 펜스를 다시 돌린다. 판정 줄을 만들지 않는다"

# ── 판정 ──
# 화면에 내는 글은 방금 받은 값이다 — verdict.out 을 다시 읽으면 쓰지 못했거나 다른 것이 바꾼 글이 이번 판정처럼 나온다.
TEXT="$(python3 "$HERE/verdict.py" "${ARGS[@]}")"; RC=$?
[ -z "$TEXT" ] || TEXT="$TEXT"$'\n'
if ! printf '%s' "$TEXT" > "$VERDICT_FILE"; then
  echo "[quality-gates] 이번 판정을 세션 폴더의 verdict.out 에 쓰지 못했다 — 그 파일에 글이 남아 있어도 이번 판정으로 읽지 않는다. 위 오류를 보이고 멈춘다" >&2
  RC=1
  [ -f "$VERDICT_FILE" ] || { echo "verdict rc=$RC"; exit 1; }
fi
echo "verdict rc=$RC"; printf '%s' "$TEXT"
