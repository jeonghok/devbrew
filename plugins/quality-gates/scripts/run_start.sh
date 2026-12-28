#!/usr/bin/env bash
# run_start.sh — quality-pipeline 실행의 준비.
#
#   run_start.sh open --session <id> -- [호출 인자…]   세션 폴더를 준비하고 앞 실행이 남긴 것(파일 · 앱 · codex 창 · 임시 폴더)을 치운다
#   run_start.sh review-tree --session <id>            범위 모드의 리뷰 트리를 만들어 review-tree.txt 에 적는다
#   run_start.sh tmp --session <id>                    실행 임시 폴더와 의도 원본을 만든다. 표준 입력은 `intent:` 줄 하나다
#
# open 은 `--` 뒤의 인자를 그대로 setup-qg.sh 에 넘긴다. 세션 id 도 거기서 검사한다.
# 이 세션의 id(CLAUDE_CODE_SESSION_ID)가 있고 받은 id 와 다르면, setup 이 거절하지 않아도(--help 등) open 은 그 세션의
# 폴더에 손대지 않고 1 로 멈춘다.
# 실행 임시 폴더의 기록(run-tmp.txt)이 있는데 읽지 못하면 open 은 그 기록을 남기고, tmp 는 덮어쓰지 않고 1 로 멈춘다.
# 다만 앞 실행이 끝난 세션이면 setup 이 폴더를 새로 만들어 그 기록도 없어진다.
# 앞 실행의 파일을 지우지 못하면 이름을 표준 오류 한 줄로 알리고, 종료 코드는 그 일 때문에 바뀌지 않는다.
#
# 표준 출력: open 은 부른 스크립트들의 줄과 `preflight-stop rc=<n>` · review-tree 는 `review_tree: <경로>` 와
#            `qg-verdict-args: --sha <커밋>` · tmp 는 `RV: <경로>`
# exit: 0 준비했다 · 1 git 리포 밖이거나, 만들지 못했거나, open 이 받은 id 가 이 세션의 것이 아니다 · 2 사용법 오류 · 6 리뷰 트리를 만들거나 적지 못했다.
#       open 은 setup-qg.sh 가 거절하면 그 종료 코드, 앞 실행의 review-i* 를 지우지 못하면 find 의 종료 코드로 멈춘다
set -u

usage() { echo "run_start.sh: $1 — 사용: run_start.sh open --session <id> -- [호출 인자…] | run_start.sh <review-tree|tmp> --session <id>" >&2; exit 2; }

MODE="${1:-}"
case "$MODE" in
  open) { [ $# -ge 4 ] && [ "$2" = --session ] && [ "$4" = -- ]; } || usage "--session <id> 와 -- 를 차례로 받는다" ;;
  review-tree|tmp) { [ $# -eq 3 ] && [ "$2" = --session ]; } || usage "--session <id> 하나를 받는다" ;;
  *) usage "첫 인자가 하는 일의 이름이 아니다" ;;
esac
SID="$3"; GOOD_SID=0
[[ ! "$SID" =~ ^[A-Za-z0-9_-]{8,}$ ]] || GOOD_SID=1
[ "$MODE" = open ] || [ "$GOOD_SID" = 1 ] || usage "세션 id 가 패턴([A-Za-z0-9_-]{8,}) 밖이다"

HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)" || exit 1
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — /quality-gates:quality-pipeline 은 git 리포 안에서만 돈다. 멈춘다." >&2; exit 1; }
RD="${TOP}/.claude/quality-gates/${SID}"

# record_readable — 실행 임시 폴더의 기록을 읽을 수 있으면 참. 없어도 거짓이다. 읽지 못한 까닭은 run_cleanup.sh run-tmp 가 알린다.
record_readable() { [ -f "$RD/run-tmp.txt" ] && head -n 1 "$RD/run-tmp.txt" >/dev/null 2>&1; }

# tell_leftovers <경로…> — 지우려던 파일 가운데 없다고 확인하지 못한 것의 이름을 표준 오류 한 줄로 낸다. 모두 없으면 말이 없다.
tell_leftovers() {
  local p why names=""
  for p in "$@" "$RD"/review-i*; do
    if [ ! -L "$p" ] && [ ! -e "$p" ]; then
      why="$(LC_ALL=C command ls -d -- "$p" 2>&1)"
      case "$why" in *"No such file or directory"|*"Not a directory") continue ;; esac
    fi
    p="${p#"$RD/"}"; names="$names · ${p//[[:cntrl:]]/?}"
  done
  [ -r "$RD" ] || names="$names · review-i*(폴더를 읽을 수 없어 남은 것이 있는지 확인하지 못했다)"
  [ -z "$names" ] || printf '%s\n' "[quality-gates] 앞 실행의 파일을 지우지 못했다 — ${names# · } (${RD}). 이번 실행이 새로 쓰기 전에는 이 파일들의 글을 이번 결과로 읽지 않는다" >&2
}

open_session() {
  local stale rc i codex_left="" own="${CLAUDE_CODE_SESSION_ID:-$SID}"
  if [ "$GOOD_SID" = 1 ] && [ "$own" = "$SID" ]; then "$HERE/run_cleanup.sh" run-tmp --session "$SID"; fi
  "$HERE/setup-qg.sh" --ensure --session-id "$SID" "$@" || exit
  [ "$own" = "$SID" ] || { printf '%s\n' "[quality-gates] 받은 세션 번호 '${SID}' 가 이 세션의 번호와 다르다 — 그 세션의 폴더에 손대지 않고 멈춘다. 이 세션의 id: ${own}" >&2; exit 1; }
  if grep -q '^## 판정$' "$RD/result.md" 2>/dev/null; then "$HERE/setup-qg.sh" --session-id "$SID" "$@" || exit; fi
  bash "$HERE/e2e-state.sh" stop --dir "$RD"; echo "preflight-stop rc=$?"
  if [ -L "$RD/codex" ] || [ ! -d "$RD/codex" ]; then :
  elif ( cd "$TOP" && python3 -I -X utf8 "$HERE/codex_review.py" close --now --run-dir "$RD/codex" ); then rm -rf -- "$RD/codex" || codex_left="$RD/codex"
  else rm -f "$RD/codex/prompt.md" "$RD/codex/findings.yaml"; fi
  stale=("$RD/differential.yaml" "$RD/differential-not-counted.md" "$RD/verdict.out" "$RD/intent.md" "$RD/topic-scope.txt" "$RD/range-scope.txt" "$RD/review-tree.txt" "$RD/run-tmp.txt" "$RD/comment-head.md" "$RD/comment.md" "$RD/publish.out" "$RD/publish.err" "$RD/publish-at.txt" "$RD/e2e-record.md" "$RD/e2e-flip.md" "$RD/e2e-evidence.tsv" "$RD/e2e-cmd.txt" "$RD/e2e-gate.txt" "$RD/e2e-before.txt" "$RD/e2e-after.txt" "$RD/findings-pre-merge.yaml" "$RD/suite-overlap.txt")
  if ! record_readable; then
    for i in "${!stale[@]}"; do [ "${stale[$i]}" != "$RD/run-tmp.txt" ] || unset "stale[$i]"; done
  fi
  rm -f "${stale[@]}"
  ( cd "$RD" && find . ! -name . -prune -type f -name 'review-i*' -exec rm -f {} + ); rc=$?
  tell_leftovers "${stale[@]}" ${codex_left:+"$codex_left"} "$RD/codex/prompt.md" "$RD/codex/findings.yaml"
  [ "$rc" -eq 0 ] || exit "$rc"
  python3 -I -X utf8 "$HERE/reclaim.py" sweep --repo "$TOP" || echo "[quality-gates] 거두기가 끝까지 돌지 못했다(종료 코드 $?) — 계속한다" >&2
}

make_review_tree() {
  local rs="$RD/range-scope.txt" tree
  rm -f "$RD/review-tree.txt"
  tree="$("$HERE/qg-worktree.sh" create-head "$(sed -n 's/^end: //p' "$rs")" "$SID" --range "$rs")" && [ -n "$tree" ] && [ -d "$tree" ] \
    || { echo "[quality-gates] 리뷰어가 읽을 끝 커밋의 임시 트리를 만들지 못했다 — 지금 체크아웃으로 대신하지 않고 멈춘다(판정 없음)." >&2; exit 6; }
  printf '%s\n' "$tree" > "$RD/review-tree.txt" \
    || { if "$HERE/qg-worktree.sh" remove "$tree"; then echo "[quality-gates] 리뷰 트리 경로를 기록하지 못했다 — 트리를 지우고 멈춘다(판정 없음)." >&2
         else echo "[quality-gates] 리뷰 트리 경로를 기록하지 못했고 트리도 지우지 못했다 — ${tree}. 멈춘다(판정 없음)." >&2; fi; exit 6; }
  echo "review_tree: $tree"
  printf 'qg-verdict-args: --sha %s\n' "$(git rev-parse --short "$(sed -n 's/^end: //p' "$rs")")"
}

make_run_tmp() {
  local line RV
  line="$(cat; printf x)"; line="${line%x}"   # 끝의 줄바꿈까지 받은 그대로 둔다
  [ -n "$line" ] || usage "표준 입력에 intent: 줄이 없다"
  "$HERE/run_cleanup.sh" run-tmp --session "$SID"
  RV="$(mktemp -d "${TMPDIR:-/tmp}/qg-run.XXXXXX")" || { echo "[quality-gates] 실행 임시 폴더(RV)를 만들지 못했다 — 리뷰어를 부르지 않고 멈춘다" >&2; exit 1; }
  { record_readable || { [ ! -e "$RD/run-tmp.txt" ] && [ ! -L "$RD/run-tmp.txt" ]; }; } && printf '%s\n' "$RV" > "$RD/run-tmp.txt" \
    || { rm -rf -- "$RV"; echo "[quality-gates] 실행 임시 폴더 경로를 세션 폴더에 적지 못했다 — 리뷰어를 부르지 않고 멈춘다" >&2; exit 1; }
  { printf '%s' "$line"; if [ -f "$RD/intent.md" ]; then cat "$RD/intent.md"; fi; } > "$RV/intent-src.txt" || { echo "[quality-gates] 의도 원본을 RV 에 쓰지 못했다 — 리뷰어를 부르지 않고 멈춘다" >&2; exit 1; }
  echo "RV: $RV"
}

case "$MODE" in
  open) shift 4; open_session "$@" ;;
  review-tree) make_review_tree ;;
  tmp) make_run_tmp ;;
esac
