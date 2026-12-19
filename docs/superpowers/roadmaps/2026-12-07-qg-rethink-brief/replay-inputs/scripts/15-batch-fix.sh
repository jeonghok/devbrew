#!/bin/bash
# E4 — 수정 PR 표본: 원래 PR 범위에 두 구성을 돌린다(둘씩 함께). 인자: 돌릴 원래 PR 번호들.
# 이미 끝난 실행(out.json 이 차 있음)은 건너뛴다.
set -u
E4=<E4>
: > "$E4/batch-fix.todo"
for pr in "$@"; do
  line="$(awk -F'\t' -v p="$pr" '$1==p{print $2" "$3}' "$E4/cases-fix.tsv")"
  [ -n "$line" ] || { echo "범위 표에 없다: $pr"; continue; }
  [ -s "$E4/runs/qg-fix-pr$pr/out.json" ]   || echo "bash $E4/11-run-qg.sh fix-pr$pr $line" >> "$E4/batch-fix.todo"
  [ -s "$E4/runs/base-fix-pr$pr/out.json" ] || echo "bash $E4/14-run-base-range.sh fix-pr$pr $line high" >> "$E4/batch-fix.todo"
done
echo "돌릴 실행 $(wc -l < "$E4/batch-fix.todo" | tr -d ' ')개 · 시작 $(date '+%H:%M:%S')"
xargs -P 2 -I{} sh -c '{}' < "$E4/batch-fix.todo" > "$E4/batch-fix.log" 2>&1
echo "끝 $(date '+%H:%M:%S')"
for d in "$E4"/runs/*fix-pr*; do
  printf '%s\t%s\t%s bytes\n' "$(basename "$d")" "$(command grep '^rc:' "$d/meta.txt" 2>/dev/null)" "$(wc -c < "$d/out.json" 2>/dev/null | tr -d ' ')"
done
