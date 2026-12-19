#!/bin/bash
# E4 한 건 시험 — 보관된 실행 하나의 범위에 기본 리뷰(/code-review)를 헤드리스로 돌린다.
# 인자: <보관 폴더 이름> <강도>
set -u
NAME="${1:?보관 폴더 이름}"; LEVEL="${2:-high}"
E4=<E4>
CR=<REPO>
RANGE="$(awk -F'\t' -v n="$NAME" '$2==n{print $6}' "$E4/archive-fixed.tsv" | head -n 1)"
[ -n "$RANGE" ] || { echo "범위를 찾지 못했다: $NAME"; exit 2; }
START="${RANGE%%..*}"; END="${RANGE##*..}"
RUN="$E4/runs/base-$NAME"
rm -rf "$RUN"; mkdir -p "$RUN"
D="$RUN/tree"
# 끝 커밋까지만 든 따로 된 레포 — 고친 뒤의 커밋과 다른 브랜치가 보이지 않는다.
git init -q "$D"
git -C "$D" fetch -q "$CR" "$END" || { echo "끝 커밋을 가져오지 못했다"; exit 3; }
git -C "$D" checkout -q --detach FETCH_HEAD
git -C "$D" cat-file -e "${START}^{commit}" || { echo "시작 커밋이 없다"; exit 3; }
echo "range: $START..$END" > "$RUN/meta.txt"
echo "files: $(git -C "$D" diff --name-only "$START" "$END" | wc -l | tr -d ' ')" >> "$RUN/meta.txt"
echo "level: $LEVEL" >> "$RUN/meta.txt"
echo "claude: $(claude --version 2>&1 | head -n 1)" >> "$RUN/meta.txt"
echo "start_at: $(date '+%Y-%m-%d %H:%M:%S')" >> "$RUN/meta.txt"
cd "$D" || exit 3
printf '%s' "/code-review $LEVEL --max-findings all --include-nits --include-pre-existing $START..$END" \
  | claude -p --output-format json --permission-mode dontAsk \
      --allowedTools 'Read' 'Grep' 'Glob' 'Bash(git *)' 'Agent' 'Task' 'Skill' \
      > "$RUN/out.json" 2> "$RUN/err.txt"
echo "rc: $?" >> "$RUN/meta.txt"
echo "end_at: $(date '+%Y-%m-%d %H:%M:%S')" >> "$RUN/meta.txt"
cat "$RUN/meta.txt"
