#!/bin/bash
# E4 — 기본 리뷰(/code-review)를 임의의 범위에 헤드리스로 돌린다. 인자: <이름표> <시작> <끝> [강도]
set -u
LABEL="${1:?이름표}"; START="${2:?시작}"; END="${3:?끝}"; LEVEL="${4:-high}"
E4=<E4>
CR=<REPO>
RUN="$E4/runs/base-$LABEL"
rm -rf "$RUN"; mkdir -p "$RUN"
D="$RUN/tree"
git init -q "$D"
git -C "$D" fetch -q "$CR" "$END" || { echo "끝 커밋을 가져오지 못했다"; exit 3; }
git -C "$D" checkout -q --detach FETCH_HEAD
git -C "$D" cat-file -e "${START}^{commit}" || { echo "시작 커밋이 없다"; exit 3; }
{
  echo "range: $START..$END"
  echo "files: $(git -C "$D" diff --name-only "$START" "$END" | wc -l | tr -d ' ')"
  echo "level: $LEVEL"
  echo "claude: $(claude --version 2>&1 | head -n 1)"
  echo "start_at: $(date '+%Y-%m-%d %H:%M:%S')"
} > "$RUN/meta.txt"
cd "$D" || exit 3
printf '%s' "/code-review $LEVEL --max-findings all --include-nits --include-pre-existing $START..$END" \
  | claude -p --output-format json --permission-mode dontAsk \
      --allowedTools 'Read' 'Grep' 'Glob' 'Bash(git *)' 'Agent' 'Task' 'Skill' \
      > "$RUN/out.json" 2> "$RUN/err.txt"
echo "rc: $?" >> "$RUN/meta.txt"
echo "end_at: $(date '+%Y-%m-%d %H:%M:%S')" >> "$RUN/meta.txt"
cat "$RUN/meta.txt"
