#!/bin/bash
# E4 — 지금 구성을 보관 표본의 일부 범위에 다시 돌린다(자기가 잡았던 결함을 또 잡는지). 인자: PR 번호들.
set -u
E4=<E4>
: > "$E4/batch-rerun.todo"
for pr in "$@"; do
  rng="$(awk -F'\t' -v p="pr$pr-" '$2 ~ /-premerge-/ && index($2, p){print $6}' "$E4/archive-fixed.tsv" | head -n 1)"
  [ -n "$rng" ] || { echo "범위를 찾지 못했다: $pr"; continue; }
  [ -s "$E4/runs/qg-rerun-pr$pr/out.json" ] || echo "bash $E4/11-run-qg.sh rerun-pr$pr ${rng%%..*} ${rng##*..}" >> "$E4/batch-rerun.todo"
done
cat "$E4/batch-rerun.todo" | cut -c1-200
echo "돌릴 실행 $(wc -l < "$E4/batch-rerun.todo" | tr -d ' ')개 · 시작 $(date '+%H:%M:%S')"
xargs -P 2 -I{} sh -c '{}' < "$E4/batch-rerun.todo" > "$E4/batch-rerun.log" 2>&1
echo "끝 $(date '+%H:%M:%S')"
for d in "$E4"/runs/qg-rerun-*; do
  printf '%s\t%s\t%s bytes\n' "$(basename "$d")" "$(command grep '^rc:' "$d/meta.txt" 2>/dev/null)" "$(wc -c < "$d/out.json" 2>/dev/null | tr -d ' ')"
done
