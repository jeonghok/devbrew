#!/bin/bash
# E4 — 보관 표본의 나머지 실행에 기본 리뷰를 돌린다(셋씩 함께). 이미 끝난 실행(out.json 이 차 있음)은 건너뛴다.
set -u
E4=<E4>
LEVEL="${1:-high}"
awk -F'\t' '$2 ~ /-premerge-/{print $2}' "$E4/archive-fixed.tsv" | while IFS= read -r n; do
  [ -s "$E4/runs/base-$n/out.json" ] && continue
  echo "$n"
done > "$E4/batch-base.todo"
echo "돌릴 실행 $(wc -l < "$E4/batch-base.todo" | tr -d ' ')개 · 시작 $(date '+%H:%M:%S')"
xargs -P 3 -I{} bash "$E4/07-spike-base.sh" {} "$LEVEL" < "$E4/batch-base.todo" > "$E4/batch-base.log" 2>&1
echo "끝 $(date '+%H:%M:%S')"
for d in "$E4"/runs/base-*; do
  printf '%s\t%s\t%s bytes\n' "$(basename "$d")" "$(command grep '^rc:' "$d/meta.txt" 2>/dev/null)" "$(wc -c < "$d/out.json" 2>/dev/null | tr -d ' ')"
done
