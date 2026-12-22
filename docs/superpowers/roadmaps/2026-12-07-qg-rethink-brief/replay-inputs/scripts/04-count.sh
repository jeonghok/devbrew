#!/bin/bash
# E4 — 정답 후보 세기(읽기만). 보관된 qg 실행과 머지 뒤 수정 PR.
set -u
MAIN=<HOME>/Downloads/devbrew
CR=$MAIN/.claude/worktrees/qg-rethink
A=$MAIN/.claude/spec-distill/conductor

echo "=== 보관된 실행"
total=0; with_state=0; with_fix=0; fixed_findings=0; reach=0
: > <E4>/archive-fixed.tsv
for d in "$A"/*/files/report/qg-*; do
  [ -d "$d" ] || continue
  total=$((total+1))
  s="$d/qg-review-state.md"
  [ -f "$s" ] || continue
  with_state=$((with_state+1))
  n=$(command grep -c '^- 처리: 고친 커밋' "$s")
  [ "$n" -gt 0 ] || continue
  with_fix=$((with_fix+1))
  fixed_findings=$((fixed_findings+n))
  range=$(sed -n 's/^- 범위: //p' "$s" | head -n 1)
  end=${range##*..}; start=${range%%..*}
  ok=no
  if [ -n "$end" ] && git -C "$CR" cat-file -e "${end}^{commit}" 2>/dev/null && git -C "$CR" cat-file -e "${start}^{commit}" 2>/dev/null; then ok=yes; reach=$((reach+1)); fi
  files=$(git -C "$CR" diff --name-only "$start" "$end" 2>/dev/null | wc -l | tr -d ' ')
  printf '%s\t%s\t%s\t%s\t%s\t%s\n' "$(basename "$(dirname "$(dirname "$(dirname "$d")")")")" "$(basename "$d")" "$n" "$ok" "$files" "$range" >> <E4>/archive-fixed.tsv
done
echo "폴더 $total · 상태 파일 있음 $with_state · 고친 지적이 있는 실행 $with_fix · 고친 막는 지적 줄 $fixed_findings · 범위 커밋이 레포에 있음 $reach"
echo "--- 같은 범위 끝 커밋으로 묶으면"
cut -f6 <E4>/archive-fixed.tsv | LC_ALL=C sort -u | wc -l
echo "--- 실행별(로드맵 · 폴더 · 고친 지적 수 · 커밋 있음 · 바뀐 파일 수)"
cut -f1-5 <E4>/archive-fixed.tsv | cut -c1-150

echo
echo "=== 옛 꼴 상태 파일(「고친 커밋」 줄이 없는 것)의 처리 낱말"
for d in "$A"/*/files/report/qg-*; do
  s="$d/qg-review-state.md"; [ -f "$s" ] || continue
  sed -n 's/^- 처리: \([^ ]*\).*/\1/p' "$s"
done | LC_ALL=C sort | uniq -c | LC_ALL=C sort -rn | head -n 12

echo
echo "=== 머지 뒤 수정 PR 후보 (10-15 뒤 fix/ 브랜치 머지)"
git -C "$CR" log origin/main --merges --since=2026-10-15 --pretty='%h %ad %s' --date=short | command grep -E "from [^ ]+/fix/" | wc -l
git -C "$CR" log origin/main --merges --since=2026-10-15 --pretty='%h %ad %s' --date=short | command grep -E "from [^ ]+/fix/" | cut -c1-120 | head -n 40
