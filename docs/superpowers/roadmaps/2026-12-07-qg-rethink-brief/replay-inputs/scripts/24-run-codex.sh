#!/usr/bin/env bash
# 지금 구성이 codex 없이 돈 범위 하나에 codex 리뷰어만 따로 돌린다.
# 쓰는 법: 24-run-codex.sh <실행 이름표>   (예: qg-fix-pr194)
# 입력은 그 실행이 남긴 격리 레포(tree)와 diff(review-i1.diff) 그대로다 —
# 파이프라인이 codex 를 부를 때 넘기는 것과 같은 인자다.
set -u
E=<E4>
QG=<QG-CACHE>/19.7.1
r="$1"
S="$(ls -d "$E/runs/$r/session"/*/ | head -n 1)"; S="${S%/}"
T="$E/runs/$r/tree"
O="$E/runs/$r/codex"
mkdir -p "$O"
start="$(sed -n 's/^start: //p' "$S/range-scope.txt")"
end="$(sed -n 's/^end: //p' "$S/range-scope.txt")"
{
  echo "range: $start..$end"
  echo "diff_bytes: $(wc -c < "$S/review-i1.diff" | tr -d ' ')"
  echo "quality-gates: 19.7.1"
  echo "codex: $(codex --version 2>&1 | head -n 1)"
  echo "start_at: $(date '+%Y-%m-%d %H:%M:%S')"
} > "$O/meta.txt"
rc=0
bash "$QG/scripts/run_codex_reviewer.sh" "$S/review-i1.diff" "$T" "$O/codex-findings.yaml" \
  --range "$start" "$end" > "$O/stdout.txt" 2> "$O/stderr.txt" || rc=$?
{
  echo "rc: $rc"
  echo "end_at: $(date '+%Y-%m-%d %H:%M:%S')"
} >> "$O/meta.txt"
echo "$r rc=$rc $(grep -c '^- ' "$O/codex-findings.yaml" 2>/dev/null) $(sed -n '/^meta:/,$p' "$O/codex-findings.yaml" | tr '\n' ' ')"
