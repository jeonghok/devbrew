#!/usr/bin/env bash
# differential_axis.sh — 차등 테스트 절차(references/differential-test.md)의 HEAD 축 트리(D1) · 후보(D2) · 짝짓기(D5).
#
#   differential_axis.sh head-tree --session <id> --scope <topic|session|range> --base <기준선 커밋|->
#   differential_axis.sh candidates --session <id>
#   differential_axis.sh pair --session <id> --memo <메모> --baseline <커밋|-> --head <커밋|->
#
# head-tree 는 세션 폴더에 남은 차등 출력 사본(differential.yaml · differential-not-counted.md)을 먼저 지우고, 이 실행의 스코프 파일로
# HEAD 축 트리를 만든다. 스코프나 기준선이 D0 의 값(--scope · --base)과 다르면 트리를 만들지 않는다.
# candidates 는 같은 스코프 파일에서 경계와 트리를 읽어 후보와 전체 테스트 수를 낸다.
# pair 는 리포 맨 위로 옮겨 가 두 축의 행을 짝짓고(상대 경로 --memo 도 거기서 푼다), 출력과 커버리지 제외 목록을 세션 폴더에 사본으로 둔다.
#
# 표준 출력: head-tree 는 `axis=ok` 와 scope · boundary · tree · head_commit · head_tree 줄, 어긋나면 `axis=mismatch` 한 줄.
#            candidates 는 후보들 · `candidates rc=<n>` · 전체 수 · `total rc=<n>`.
#            pair 는 `diff_rc=<n>` 과 verdict.py --emit-args 가 낸 차등 결과 줄(qg-verdict-args:)
# exit: 0 — 트리나 후보를 만들지 못한 것, 짝짓기가 실패한 것은 위의 줄로 읽는다 · 1 git 리포 밖이거나 리포 맨 위로 가지 못했다 ·
#       2 사용법 오류(사용: 줄이 있다 — 아무것도 쓰거나 지우지 않았다). pair 는 verdict.py 의 종료 코드로 끝난다
set -u

usage() { echo "differential_axis.sh: $1 — 사용: differential_axis.sh head-tree --session <id> --scope <topic|session|range> --base <기준선 커밋|-> | differential_axis.sh candidates --session <id> | differential_axis.sh pair --session <id> --memo <메모> --baseline <커밋|-> --head <커밋|->" >&2; exit 2; }

MODE="${1:-}"
case "$MODE" in
  head-tree) { [ $# -eq 7 ] && [ "$2 $4 $6" = "--session --scope --base" ]; } || usage "--session · --scope · --base 의 값을 모두 차례로 받는다" ;;
  candidates) { [ $# -eq 3 ] && [ "$2" = --session ]; } || usage "--session <id> 하나를 받는다" ;;
  pair) { [ $# -eq 9 ] && [ "$2 $4 $6 $8" = "--session --memo --baseline --head" ]; } || usage "--session · --memo · --baseline · --head 의 값을 모두 차례로 받는다" ;;
  *) usage "첫 인자가 하는 일의 이름이 아니다" ;;
esac
SID="$3"
[[ "$SID" =~ ^[A-Za-z0-9_-]{8,}$ ]] || usage "세션 id 가 패턴([A-Za-z0-9_-]{8,}) 밖이다"

HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)" || exit 1
TOP="$(git rev-parse --show-toplevel)" || { echo "[quality-gates] git 리포 밖이다 — /quality-gates:quality-pipeline 은 git 리포 안에서만 돈다. 멈춘다." >&2; exit 1; }
RD="${TOP}/.claude/quality-gates/${SID}"

# read_scope — 이 실행의 스코프 파일을 읽어 scope · base · key · hc · tree 를 채운다. session 이면 scope 말고는 비어 있다.
read_scope() {
  local S="$RD/topic-scope.txt" RS="$RD/range-scope.txt"
  scope=session; base=""; key=""; hc=""; tree=""
  if [ -f "$RS" ] && [ "$(sed -n 's/^status: //p' "$RS")" = ok ]; then
    scope=range; base=$(sed -n 's/^start: //p' "$RS"); hc=$(sed -n 's/^end: //p' "$RS"); tree="$hc"
  elif [ -f "$S" ] && [ "$(sed -n 's/^status: //p' "$S")" = ok ]; then
    scope=topic; base=$(sed -n 's/^boundary: //p' "$S"); key=$(sed -n 's/^topic_key: //p' "$S")
    hc=$(sed -n 's/^head_commit: //p' "$S"); tree=$(sed -n 's/^tree: //p' "$S")
  fi
}

# make_head_tree <D0 의 스코프> <D0 의 기준선 커밋>
make_head_tree() {
  local SCOPE0="$1" BASE0="$2" head_tree="" cand="" head_commit="-"
  rm -f "$RD/differential.yaml" "$RD/differential-not-counted.md"
  read_scope
  [ "$scope" != session ] || base="$BASE0"
  if [ "$scope" != "$SCOPE0" ] || [ "$base" != "$BASE0" ]; then
    echo "[quality-gates] 지금의 비교 기준(${scope} @ ${base:--})이 처음 정한 기준(${SCOPE0} @ ${BASE0})과 달라서, 테스트 비교는 판정에 쓰지 않는다(error-axis). 기준을 바꾸려면 /quality-gates:quality-pipeline 을 처음부터 다시 돌린다." >&2
    echo "axis=mismatch"; exit 0
  fi
  if [ "$scope" = range ]; then
    cand="$hc"; head_tree=$("$HERE/qg-worktree.sh" create-head "$hc" "$SID" --range "$RD/range-scope.txt") || head_tree=""
  elif [ "$scope" = topic ]; then
    cand="$hc"; head_tree=$("$HERE/qg-worktree.sh" create-head "$hc" "$SID" --topic "$key") || head_tree=""
  else
    cand=$("$HERE/seal-worktree.sh" seal "$SID") || cand=""
    if [ -n "$cand" ]; then head_tree=$("$HERE/qg-worktree.sh" create-head "$cand" "$SID") || head_tree=""; fi
  fi
  [ -z "$head_tree" ] || head_commit="$cand"
  printf 'axis=ok\nscope=%s\nboundary=%s\ntree=%s\nhead_commit=%s\nhead_tree=%s\n' "$scope" "$base" "${tree:--}" "$head_commit" "$head_tree"
}

list_candidates() {
  read_scope
  if [ -n "$tree" ]; then
    "$HERE/compute-test-scope-candidates.sh" --topic "$base" "$tree"; echo "candidates rc=$?"
    "$HERE/compute-test-scope-candidates.sh" --total --tree "$tree"; echo "total rc=$?"
  else
    "$HERE/compute-test-scope-candidates.sh"; echo "candidates rc=$?"
    "$HERE/compute-test-scope-candidates.sh" --total; echo "total rc=$?"
  fi
}

# pair_axes <메모> <기준선 커밋> <HEAD 커밋>
pair_axes() {
  local memo="$1" diff_rc
  cd "$TOP" || exit 1
  "$HERE/diff-test-results.py" --assign "$memo/assign-i1.tsv" --rows "$memo" --iter 1 \
    --baseline-commit "$2" --head-commit "$3" > "$memo/diff-i1.yaml"
  diff_rc=$?
  if [ "$diff_rc" -eq 0 ] && [ -s "$memo/diff-i1.yaml" ]; then
    cp "$memo/diff-i1.yaml" "$RD/differential.yaml" || { diff_rc=4; rm -f "$RD/differential.yaml"; }
  else
    rm -f "$RD/differential.yaml"
  fi
  if [ -f "$memo/not-counted-i1.md" ]; then cp "$memo/not-counted-i1.md" "$RD/differential-not-counted.md"; else rm -f "$RD/differential-not-counted.md"; fi
  echo "diff_rc=$diff_rc"
  if [ "$diff_rc" -eq 0 ] && [ -f "$RD/differential.yaml" ]; then
    python3 "$HERE/verdict.py" --emit-args --differential "$RD/differential.yaml"
  else
    python3 "$HERE/verdict.py" --emit-args --reason error-axis
  fi
}

case "$MODE" in
  head-tree) make_head_tree "$5" "$7" ;;
  candidates) list_candidates ;;
  pair) pair_axes "$5" "$7" "$9" ;;
esac
