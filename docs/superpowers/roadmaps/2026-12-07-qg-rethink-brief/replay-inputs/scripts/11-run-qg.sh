#!/bin/bash
# E4 — 지금 탐지 구성(quality-pipeline 의 리뷰 층)을 과거 범위에 헤드리스로 돌린다.
# 인자: <이름표> <시작 커밋> <끝 커밋>
set -u
LABEL="${1:?이름표}"; START="${2:?시작}"; END="${3:?끝}"
E4=<E4>
CR=<REPO>
RUN="$E4/runs/qg-$LABEL"
rm -rf "$RUN"; mkdir -p "$RUN"
D="$RUN/tree"
# 끝 커밋까지만 든 따로 된 레포. 기본 브랜치 자리는 시작 커밋을 가리킨다(원격은 없다).
git init -q "$D"
git -C "$D" fetch -q "$CR" "$END" || { echo "끝 커밋을 가져오지 못했다"; exit 3; }
git -C "$D" checkout -q -b replay FETCH_HEAD
git -C "$D" cat-file -e "${START}^{commit}" || { echo "시작 커밋이 없다"; exit 3; }
git -C "$D" update-ref refs/heads/main "$START"
git -C "$D" update-ref refs/remotes/origin/main "$START"
git -C "$D" symbolic-ref refs/remotes/origin/HEAD refs/remotes/origin/main
{
  echo "range: $START..$END"
  echo "files: $(git -C "$D" diff --name-only "$START" "$END" | wc -l | tr -d ' ')"
  echo "claude: $(claude --version 2>&1 | head -n 1)"
  echo "quality-gates: $(ls <QG-CACHE>/ | tail -n 1)"
  echo "codex: $(codex --version 2>&1 | head -n 1)"
  echo "start_at: $(date '+%Y-%m-%d %H:%M:%S')"
} > "$RUN/meta.txt"
cd "$D" || exit 3
printf '%s' "/quality-gates:quality-pipeline range $START..$END" \
  | DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1 DEVBREW_QUALITY_GATES_DISABLE_PUBLISH=1 CLAUDE_CODE_PRINT_BG_WAIT_CEILING_MS=0 \
    claude -p --output-format json --permission-mode dontAsk \
      --allowedTools 'Read' 'Grep' 'Glob' 'Bash' 'Write' 'Edit' 'Agent' 'Task' 'Skill' \
      > "$RUN/out.json" 2> "$RUN/err.txt"
echo "rc: $?" >> "$RUN/meta.txt"
echo "end_at: $(date '+%Y-%m-%d %H:%M:%S')" >> "$RUN/meta.txt"
# 실행이 남긴 세션 폴더(지적 목록 · 결과)를 트리 밖으로 옮겨 둔다.
mkdir -p "$RUN/session"
cp -R "$D"/.claude/quality-gates/. "$RUN/session/" 2>/dev/null
cat "$RUN/meta.txt"
find "$RUN/session" -maxdepth 2 -type f | head -n 40
