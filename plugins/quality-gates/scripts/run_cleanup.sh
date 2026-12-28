#!/usr/bin/env bash
# run_cleanup.sh — 이 세션의 실행이 만든 임시 폴더와 임시 트리를 지운다.
#
#   run_cleanup.sh run-tmp --session <id>                          실행 임시 폴더(세션 폴더의 run-tmp.txt 가 가리킨다)
#   run_cleanup.sh finish --session <id> --memo <경로|없음|모름>   끝까지 간 실행: 메모 → 실행 임시 폴더 → 리뷰 트리(review-tree.txt)
#   run_cleanup.sh stop --session <id> --memo <경로|없음|모름>     도중에 멈춘 실행: finish 의 일 → 이 세션의 기준선 · HEAD 트리
#
# --memo 는 차등 테스트의 메모다: 만들었으면 그 절대 경로, 만들지 않았으면 `없음`, 경로를 잃었으면 `모름`.
# 이름과 등록으로 이 세션의 것임을 확인한 것만 지운다. 이 세션의 codex 복사본은 codex_review.py close 가 지운다.
# finish 와 stop 은 하나를 지우지 못해도 나머지를 마저 한다.
# run-tmp.txt 를 읽지 못하면 까닭을 알리고 그 기록을 지우지 않는다 — 폴더의 자리가 거기에만 있다.
#
# 표준 출력: 지운 것마다 한 줄. 지우지 못했거나 확인하지 못한 것은 경로와 까닭을 표준 오류로 낸다.
# exit: 0 남은 것이 없다(run-tmp 는 폴더를 지우지 못하거나 기록을 읽지 못해도 0 — 표준 오류로 알린다) ·
#       1 git 리포 밖이다, 또는 run-tmp 가 기록(run-tmp.txt)을 지우지 못했다 ·
#       2 사용법 오류, 또는 finish · stop 이 지우지 못했거나 확인하지 못한 것이 있다(판정은 바뀌지 않는다)
set -u

usage() { echo "run_cleanup.sh: $1 — 사용: run_cleanup.sh run-tmp --session <id> | run_cleanup.sh <finish|stop> --session <id> --memo <절대 경로|없음|모름>" >&2; exit 2; }

MODE="${1:-}"
case "$MODE" in
  run-tmp) { [ $# -eq 3 ] && [ "$2" = --session ]; } || usage "--session <id> 하나를 받는다" ;;
  finish|stop) { [ $# -eq 5 ] && [ "$2" = --session ] && [ "$4" = --memo ]; } || usage "--session <id> 와 --memo 를 차례로 받는다" ;;
  *) usage "첫 인자가 하는 일의 이름이 아니다" ;;
esac
SID="$3"; MEMO="${5:-}"
[[ "$SID" =~ ^[A-Za-z0-9_-]{8,}$ ]] || usage "세션 id 가 패턴([A-Za-z0-9_-]{8,}) 밖이다"
if [ "$MODE" != run-tmp ]; then
  case "$MEMO" in /*|없음|모름) ;; *) usage "--memo 의 값이 절대 경로 · 없음 · 모름 이 아니다" ;; esac
fi

HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)" || exit 1
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — /quality-gates:quality-pipeline 은 git 리포 안에서만 돈다. 멈춘다." >&2; exit 1; }
RD="${TOP}/.claude/quality-gates/${SID}"

LEFT=0        # 지우지 못했거나 확인하지 못한 것이 있다
TMP_STATE=""  # 실행 임시 폴더: none 기록이 없다 · gone 폴더가 없다 · left 남았거나 모른다
TOLD=$'\n'    # 이미 알린 트리의 경로

# absent <경로> — 없다고 확인했으면 참. 거짓이면 WHY 에 닿지 못한 까닭이 있고, 비었으면 그 자리에 무엇이 있다.
absent() {
  WHY=""
  if [ -L "$1" ] || [ -e "$1" ]; then return 1; fi
  WHY="$(LC_ALL=C command ls -d -- "$1" 2>&1)"
  case "$WHY" in *"No such file or directory"|*"Not a directory") return 0 ;; esac
  return 1
}

# read_record — 실행 임시 폴더 기록의 첫 줄을 DIR 에 읽는다. 0 읽었다 · 1 기록이 없다 · 2 있는데 읽지 못했다(까닭은 WHY).
read_record() {
  local rec="$RD/run-tmp.txt"
  DIR=""
  if [ -f "$rec" ]; then
    DIR="$(head -n 1 "$rec" 2>/dev/null)" && return 0
    WHY="$(LC_ALL=C head -n 1 "$rec" 2>&1 >/dev/null)"; WHY="${WHY:-까닭을 알 수 없다}"
  else
    if absent "$rec"; then return 1; fi
    WHY="${WHY:-파일이 아니다}"
  fi
  return 2
}

# remove_run_tmp — 기록이 가리키는 실행 임시 폴더를 지우고 기록을 지운다. 마지막 이름이 qg-run. 인 폴더만 지운다.
remove_run_tmp() {
  local rec="$RD/run-tmp.txt" dir err
  read_record
  case $? in
    1) TMP_STATE=none; return 0 ;;
    2) TMP_STATE=left
       printf '%s\n' "[quality-gates] 실행 임시 폴더의 기록을 읽지 못해 폴더가 남았는지 모른다 — ${rec} (${WHY})" >&2
       return 0 ;;
  esac
  TMP_STATE=left
  dir="$DIR"
  case "${dir##*/}" in
    qg-run.?*)
      if [ -L "$dir" ]; then printf '%s\n' "[quality-gates] 실행 임시 폴더를 지우지 않았다 — ${dir} (기록이 폴더가 아니라 링크라서)" >&2
      elif [ -d "$dir" ]; then
        if err="$(rm -rf -- "$dir" 2>&1)"; then echo "run-tmp: removed"; TMP_STATE=gone
        else printf '%s\n' "[quality-gates] 실행 임시 폴더를 지우지 못했다 — ${dir} ($(printf '%s\n' "$err" | head -n 1))" >&2; fi
      elif absent "$dir"; then TMP_STATE=gone
      elif [ -n "$WHY" ]; then printf '%s\n' "[quality-gates] 실행 임시 폴더를 지우지 못했다 — ${dir} (${WHY})" >&2
      else printf '%s\n' "[quality-gates] 실행 임시 폴더를 지우지 않았다 — ${dir} (기록이 폴더가 아니라 파일이라서)" >&2; fi ;;
    *) echo "[quality-gates] 실행 임시 폴더 기록이 qg-run. 폴더를 가리키지 않아 지우지 않았다 — ${dir}" >&2 ;;
  esac
  rm -f "$rec"
}

# remove_memo — 메모를 지운다. 실행 임시 폴더 안에 있으므로 그 폴더보다 먼저 부른다. 까닭을 냈으면 거짓이다.
remove_memo() {
  local got
  read_record; got=$?
  if [ -d "$DIR" ]; then TMPDIR="$DIR" "$HERE/qg-worktree.sh" memo-drop "$MEMO"
  elif [ -e "$MEMO" ]; then
    if [ "$got" = 2 ]; then printf '%s\n' "[quality-gates] 메모를 지우지 않았다: ${MEMO} — 실행 임시 폴더의 기록을 읽지 못했다(${WHY})" >&2
    else echo "[quality-gates] 메모를 지우지 않았다: ${MEMO} — 실행 임시 폴더를 찾지 못했다(${RD}/run-tmp.txt 의 첫 줄: ${DIR:-읽은 값 없음})" >&2; fi
    return 2
  fi
}

remove_review_tree() {
  local rec="$RD/review-tree.txt"
  if [ -s "$rec" ]; then
    if "$HERE/qg-worktree.sh" remove "$(cat "$rec")"; then
      rm -f "$rec" || LEFT=1
      echo "review-tree: removed"
    else
      echo "[quality-gates] 리뷰 트리를 지우지 못했다 — $(cat "$rec"). 이 저장소의 사본이 아니거나 확인하지 못해 남긴 폴더면 이 세션의 다음 실행도 같은 자리에서 멈춘다." >&2
      LEFT=1; TOLD="$TOLD$(cat "$rec" 2>/dev/null)"$'\n'
    fi
  elif ! absent "$rec" && [ -n "$WHY" ]; then
    printf '%s\n' "[quality-gates] 리뷰 트리의 기록을 읽지 못해 트리가 남았는지 모른다 — ${rec} (${WHY})" >&2
    LEFT=1
  fi
}

# remove_own_trees — 경로를 몰라도 이 세션의 기준선 · HEAD 트리를 찾아 지우고, 지운 뒤 그 자리가 비었는지 본다.
remove_own_trees() {
  local dir="$TOP/.claude/worktrees" list rel path
  if ! list="$("$HERE/qg-worktree.sh" own-paths "$SID")"; then
    echo "[quality-gates] 이 세션의 기준선 · HEAD 트리를 확인하지 못했다 — ${dir} 아래에 남았을 수 있다(까닭은 위 줄)" >&2
    LEFT=1
  fi
  while IFS= read -r rel; do
    case "${rel##*/}" in qg-base-*|qg-head-*) ;; *) continue ;; esac
    path="$TOP/$rel"
    case "$TOLD" in *$'\n'"$path"$'\n'*) continue ;; esac
    if "$HERE/qg-worktree.sh" remove "$path"; then echo "worktree: removed — ${rel}"
    else
      printf '%s\n' "[quality-gates] 임시 트리를 지우지 못했다 — ${path}(까닭은 위 줄)" >&2
      LEFT=1; TOLD="$TOLD$path"$'\n'
    fi
  done <<< "$list"
  # own-paths 는 등록을 확인하지 못한 폴더를 말없이 뺀다
  absent "$dir" && return 0
  if [ -n "$WHY" ] || [ ! -r "$dir" ] || [ ! -x "$dir" ]; then
    printf '%s\n' "[quality-gates] 이 세션의 기준선 · HEAD 트리가 남았는지 확인하지 못했다 — ${dir} (${WHY:-읽을 수 없는 폴더})" >&2
    LEFT=1; return 0
  fi
  for path in "$dir"/qg-base-* "$dir"/qg-head-*; do   # 파일 이름의 대소문자까지 견주려고 폴더의 목록에서 고른다
    case "${path##*/}" in "qg-base-${SID:0:8}"|"qg-head-${SID:0:8}") ;; *) continue ;; esac
    { [ -e "$path" ] || [ -L "$path" ]; } || continue
    case "$TOLD" in *$'\n'"$path"$'\n'*) continue ;; esac
    printf '%s\n' "[quality-gates] 이 세션 이름의 임시 트리를 지우지 않았다 — ${path} (브랜치를 쥐었거나, 이 저장소의 임시 트리인지 확인하지 못했다)" >&2
    LEFT=1
  done
}

if [ "$MODE" = run-tmp ]; then remove_run_tmp; exit; fi

MEMO_TOLD=0
case "$MEMO" in 없음|모름) ;; *) remove_memo || MEMO_TOLD=1 ;; esac
remove_run_tmp || LEFT=1
[ "$TMP_STATE" != left ] || LEFT=1
case "$MEMO" in
  없음) ;;
  모름)
    if [ "$TMP_STATE" != gone ]; then
      echo "[quality-gates] 차등 테스트의 메모가 남았을 수 있다 — 메모는 실행 임시 폴더 안에 있는데 그 폴더를 찾지 못했거나 지우지 못했고, 메모의 자리는 모른다" >&2
      LEFT=1
    fi ;;
  *)
    if ! absent "$MEMO"; then   # 실행 임시 폴더와 함께 지워졌을 수 있어 여기서 본다
      LEFT=1
      [ "$MEMO_TOLD" = 1 ] || printf '%s\n' "[quality-gates] 메모를 지웠는지 확인하지 못했다 — ${MEMO} (${WHY:-그 자리에 남아 있다})" >&2
    fi ;;
esac
remove_review_tree
[ "$MODE" != stop ] || remove_own_trees
[ "$LEFT" = 0 ] || exit 2
