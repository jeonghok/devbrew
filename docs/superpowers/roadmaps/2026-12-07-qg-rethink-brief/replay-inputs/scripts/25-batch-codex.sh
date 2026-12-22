#!/usr/bin/env bash
# codex 리뷰어를 일곱 범위에 셋씩 함께 돌린다. 인자가 있으면 그 이름표만.
E=<E4>
if [ "$#" -eq 0 ]; then
  set -- qg-rerun-pr388 qg-fix-pr338 qg-rerun-pr396 qg-fix-pr194 qg-fix-pr226 qg-rerun-pr370 qg-fix-pr346
fi
printf '%s\n' "$@" | xargs -P 3 -n 1 bash "$E/24-run-codex.sh" 2>&1 | tee "$E/batch-codex.log"
echo "batch done $(date '+%H:%M:%S')"
