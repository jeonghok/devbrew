#!/usr/bin/env bash
# context_commit.sh <brief 절대경로> — 컨텍스트 쌓기의 끝내기 커밋 하나.
# brief · audit · 상태 파일(과 커밋되지 않은 framing 기록 · seed · 의도 맞추기 기록)을 brief 가 사는 레포에 커밋한다.
# 그 앞에서 상태 파일 머리에 `finished: yes` 를 적는다 — 커밋하지 못해도 남고, 적지 못했으면 커밋하지 않는다.
# 결과는 `[spec-distill]` 줄이 말하고, 커밋하지 않았을 때도 종료 코드는 0 이다. 그 줄의 앞부분은 finishing-close.md 의 갈래가 글자로 읽는다.
set -u
# bash 3.2 는 EUC-KR 로캘에서 한글이 든 줄을 읽지 못할 때가 있다(글자 배열에 달렸다). 이 셸만 C 로 읽고, 부르는 명령에는 받은 로캘을 그대로 넘긴다.
lc="${LC_ALL:-}"; export -n LC_ALL; LC_ALL=C
[ -z "$lc" ] || export LANG="$lc" LC_COLLATE="$lc" LC_CTYPE="$lc" LC_MESSAGES="$lc" LC_MONETARY="$lc" LC_NUMERIC="$lc" LC_TIME="$lc"
SD="$(CDPATH='' cd -- "$(dirname -- "$0")/.." && pwd)"
[ "$#" -eq 1 ] || { echo "[spec-distill] 커밋 입력 부재 — 인자가 ${#}개다(Step A.5 의 PAYLOAD 절대경로 하나만 넘겨 다시 돌려라)."; exit 0; }
BRIEF="$1"
case "$BRIEF" in ""|"<"*) echo "[spec-distill] 커밋 입력 부재 — BRIEF 가 비었거나 자리표 그대로다(Step A.5 의 PAYLOAD 절대경로로 바꿔 다시 돌려라)."; exit 0 ;; esac
# 없는 파일은 입력 문제다 — 「git 저장소가 아니다」(다음 단계를 부르는 근거)로 떨어지지 않게 먼저 거른다.
[ -f "$BRIEF" ] || { echo "[spec-distill] 커밋 입력 부재 — BRIEF 파일이 없다: ${BRIEF}(Step A.5 의 PAYLOAD 절대경로로 바꿔 다시 돌려라)."; exit 0; }
# cwd 접두만 물리 경로로 바꾼다 — 그 아래 성분(링크 포함)은 path-inside 가 잰다.
cwd_l="$(pwd -L)"
case "$BRIEF" in "$cwd_l"/*) BRIEF="$(pwd -P)/${BRIEF#"$cwd_l"/}" ;; esac
stem="${BRIEF%.md}"
AUDIT_F="${stem}.audit.md"
STATE_F="${stem}.state.md"
FILES="${BRIEF} · ${AUDIT_F} · ${STATE_F}"
# 끝났다는 표시는 git 의 거절보다 먼저 적는다 — 커밋하지 못해도 사용자는 이미 끝내기로 했다. 적지 못했을 때의 거절은 손 목록을 다 만든 뒤에 낸다.
fin=0
if root="$(python3 "$SD/scripts/state_path.py" payload-root "$STATE_F")" && python3 "$SD/scripts/state_path.py" path-inside --root "$root" "$STATE_F"; then
  python3 "$SD/scripts/interview_state.py" finish --state "$STATE_F" && fin=1
else
  echo "[spec-distill] 상태 파일에 finished: yes 를 적지 않았다 — 작업 트리 밖이거나 링크를 거치거나, 그런지 확인하지 못했다(위 사유): ${STATE_F}"
fi
top="$(git -C "$(dirname -- "$BRIEF")" rev-parse --show-toplevel 2>/dev/null)" || top=""
if [ -z "$top" ]; then
  why="$(LC_ALL=C git -C "$(dirname -- "$BRIEF")" rev-parse --show-toplevel 2>&1 >/dev/null | LC_ALL=C tr '\n' ' ')" || :
  case "$why" in
    *"not a git repository (or any "*) echo "[spec-distill] 커밋하지 않았다 — git 저장소가 아니다: ${FILES}" ;;
    *) echo "[spec-distill] 커밋하지 않았다 — 작업 트리를 확인하지 못했다 — ${why:-git 이 말을 내지 않았다}. 확인한 뒤 직접 커밋하라: ${FILES}" ;;
  esac
  exit 0
fi
# framing 기록 · seed 는 첫 거절보다 앞에서 알아 둔다 — 거절 갈래의 손 목록에도 든다.
# seed 경로는 상태 파일의 seed 값(레포 상대)이고 기록 경로에서 짓지 않는다.
RAW_A=""
RAW_S=""
rv_rc=0
rv="$(python3 "$SD/scripts/raw_source.py" locate --interview "$BRIEF" --absolute)" || rv_rc=$?
[ "$rv_rc" -eq 0 ] || [ -z "$rv" ] || printf '%s\n' "$rv"
case "$rv" in "raw-source: FOUND "*)
  RAW_A="${rv#raw-source: FOUND }"
  sv="$(awk 'NR==1&&$0!="---"{exit} NR>1&&$0=="---"{exit} /^seed:/{sub(/^seed:[ \t]*/,""); print; exit}' "$STATE_F" 2>/dev/null | tr -d "\"'")" || sv=""
  case "$sv" in ""|"없음") ;; *) RAW_S="${top}/${sv}" ;; esac ;;
esac
[ -z "$RAW_A" ] || [ -n "$(git -C "$top" status --porcelain -- "$RAW_A" 2>/dev/null)" ] || RAW_A=""
[ -z "$RAW_S" ] || [ -n "$(git -C "$top" status --porcelain -- "$RAW_S" 2>/dev/null)" ] || RAW_S=""
# 의도 맞추기 기록은 상태 파일의 intent_record 값(레포 상대)이다. git 이 재지 못하거나(트리 밖 경로)
# 그 자리에 일반 파일이 없으면 빼지 않고 아래 확인에 맡긴다.
RAW_R=""
rr="$(awk '{sub(/\r$/,"")} NR==1&&$0!="---"{exit} NR>1&&$0=="---"{exit} /^intent_record:/{sub(/^intent_record:[ \t]*/,""); sub(/[ \t]+$/,""); print; exit}' "$STATE_F" 2>/dev/null | tr -d "\"'")" || rr=""
case "$rr" in ""|"없음") ;; *) RAW_R="${top}/${rr}" ;; esac
rst="?"; [ -z "$RAW_R" ] || rst="$(git -C "$top" status --porcelain -- "$RAW_R" 2>/dev/null)" || rst="?"
[ -n "$rst" ] || [ ! -f "$RAW_R" ] || RAW_R=""
FILES="${FILES}${RAW_A:+ · ${RAW_A}}${RAW_S:+ · ${RAW_S}}${RAW_R:+ · ${RAW_R}}"
echo "[spec-distill] 읽은 트리: 이 작업공간"
python3 "$SD/scripts/repo_defaults.py" check-path intent_dir "$BRIEF" --root "$top" || { echo "[spec-distill] 커밋하지 않았다 — brief 가 정해진 의도 폴더(옛 꼴 파일은 옛 의도 폴더) 바로 아래인지 확인하지 못했거나 아니다(위 사유). 확인한 뒤 직접 커밋하라: ${FILES}"; exit 0; }
python3 "$SD/scripts/state_path.py" path-inside --root "$top" "$BRIEF" "$AUDIT_F" "$STATE_F" || { echo "[spec-distill] 커밋하지 않았다 — 세 파일 중 작업 트리 밖이거나 링크를 거치는 경로가 있다(위 사유). 확인한 뒤 직접 커밋하라: ${FILES}"; exit 0; }
[ "$fin" = 1 ] || { echo "[spec-distill] 커밋하지 않았다 — 상태 파일 머리에 finished: yes 를 적지 못했다(위 사유). 다시 돌리거나, 머리의 finished 를 yes 한 줄로 고친 뒤 직접 커밋하라: ${FILES}"; exit 0; }
if [ -n "${RAW_A}${RAW_S}" ]; then
  [ -z "$RAW_A" ] || python3 "$SD/scripts/repo_defaults.py" check-path intent_dir "$RAW_A" --root "$top" || { echo "[spec-distill] 커밋하지 않았다 — framing 기록 파일이 정해진 의도 폴더(옛 꼴 파일은 옛 의도 폴더) 바로 아래인지 확인하지 못했거나 아니다(위 사유). 확인한 뒤 직접 커밋하라: ${FILES}"; exit 0; }
  [ -z "$RAW_S" ] || python3 "$SD/scripts/repo_defaults.py" check-path intent_dir "$RAW_S" --root "$top" || { echo "[spec-distill] 커밋하지 않았다 — seed 파일이 정해진 의도 폴더(옛 꼴 파일은 옛 의도 폴더) 바로 아래인지 확인하지 못했거나 아니다(위 사유). 확인한 뒤 직접 커밋하라: ${FILES}"; exit 0; }
  python3 "$SD/scripts/state_path.py" path-inside --root "$top" ${RAW_A:+"$RAW_A"} ${RAW_S:+"$RAW_S"} || { echo "[spec-distill] 커밋하지 않았다 — framing 기록 파일이나 seed 파일이 작업 트리 밖이거나 링크를 거친다(위 사유). 확인한 뒤 직접 커밋하라: ${FILES}"; exit 0; }
fi
if [ -n "$RAW_R" ]; then
  [ -f "$RAW_R" ] || [ -L "$RAW_R" ] || { echo "[spec-distill] 커밋하지 않았다 — 상태 파일의 의도 맞추기 기록 경로가 파일을 가리키지 않는다: ${RAW_R}. 확인한 뒤 직접 커밋하라: ${FILES}"; exit 0; }
  python3 "$SD/scripts/repo_defaults.py" check-path intent_dir "$RAW_R" --root "$top" || { echo "[spec-distill] 커밋하지 않았다 — 의도 맞추기 기록 파일이 정해진 의도 폴더(옛 꼴 파일은 옛 의도 폴더) 바로 아래인지 확인하지 못했거나 아니다(위 사유). 확인한 뒤 직접 커밋하라: ${FILES}"; exit 0; }
  python3 "$SD/scripts/state_path.py" path-inside --root "$top" "$RAW_R" || { echo "[spec-distill] 커밋하지 않았다 — 의도 맞추기 기록 파일이 작업 트리 밖이거나 링크를 거친다(위 사유). 확인한 뒤 직접 커밋하라: ${FILES}"; exit 0; }
fi
d_rc=0
def="$(python3 "$SD/scripts/repo_defaults.py" default-branch --check-remote --root "$top")" || d_rc=$?
[ "$d_rc" -eq 0 ] && [ -n "$def" ] || { echo "[spec-distill] 커밋하지 않았다 — 기본 브랜치를 판정하지 못했다(위 사유). 고친 뒤 다시 돌리거나 직접 커밋하라: ${FILES}"; exit 0; }
b_rc=0
cur="$(git -C "$top" branch --show-current)" || b_rc=$?
[ "$b_rc" -eq 0 ] || { echo "[spec-distill] 커밋하지 않았다 — 현재 브랜치를 읽지 못했다(git rc ${b_rc} · 위 사유). 확인한 뒤 직접 커밋하라: ${FILES}"; exit 0; }
[ -n "$cur" ] || { echo "[spec-distill] 커밋하지 않았다 — 지금 브랜치 위가 아니다(detached HEAD). 브랜치에서 커밋하라: ${FILES}"; exit 0; }
[ "$cur" != "$def" ] || { echo "[spec-distill] 커밋하지 않았다 — 지금 기본 브랜치(${def})에 있다. 브랜치에서 커밋하라: ${FILES}"; exit 0; }
[ -z "${RAW_A}${RAW_S}" ] || echo "[spec-distill] framing 기록 쪽의 커밋되지 않은 변경을 같은 커밋에 넣는다: ${RAW_A}${RAW_A:+${RAW_S:+ · }}${RAW_S}"
[ -z "$RAW_R" ] || echo "[spec-distill] 의도 맞추기 기록의 커밋되지 않은 변경을 같은 커밋에 넣는다: ${RAW_R}"
c_rc=0
git -C "$top" add -- "$BRIEF" "$AUDIT_F" "$STATE_F" ${RAW_A:+"$RAW_A"} ${RAW_S:+"$RAW_S"} ${RAW_R:+"$RAW_R"} || c_rc=$?
done_note=""
if [ "$c_rc" -eq 0 ] && git -C "$top" diff --cached --quiet HEAD -- "$BRIEF" "$AUDIT_F" "$STATE_F" ${RAW_A:+"$RAW_A"} ${RAW_S:+"$RAW_S"} ${RAW_R:+"$RAW_R"} 2>/dev/null; then
  done_note="새로 커밋할 변경이 없다(이미 커밋돼 있다) · "
fi
[ "$c_rc" -ne 0 ] || [ -n "$done_note" ] || git -C "$top" commit -q --only -m "docs(context): $(basename -- "$stem") brief · audit · 상태 기록" -- "$BRIEF" "$AUDIT_F" "$STATE_F" ${RAW_A:+"$RAW_A"} ${RAW_S:+"$RAW_S"} ${RAW_R:+"$RAW_R"} || c_rc=$?
if [ "$c_rc" -ne 0 ]; then
  echo "[spec-distill] 커밋이 실패했다(rc ${c_rc}): ${FILES}"
else
  echo "[spec-distill] brief · audit · 상태 파일을 커밋했다 — ${done_note}$(git -C "$top" rev-parse --short HEAD) (${cur})"
fi
