#!/usr/bin/env bash
# AC53 · AC55 — agents/ 의 모든 agent 파일이 frontmatter 에 color 를 적고, 그 값 전체가 Claude Code 의 여덟 색 가운데 하나다.
set -euo pipefail
cd "$(dirname "$0")/../../.." || exit 1   # 어디서 불러도 레포 루트에서 돈다
ALLOWED='cyan|green|yellow|blue|red|purple|orange|pink'
fail=0

for f in plugins/quality-gates/agents/*.md; do
  if ! grep -q '^color:' "$f"; then
    echo "FAIL AC53: $f missing color frontmatter"
    fail=1
    continue
  fi
  val=$(sed -n 's/^color:[[:space:]][[:space:]]*//p' "$f" | sed 's/[[:space:]]*$//')
  if ! [[ "$val" =~ ^($ALLOWED)$ ]]; then
    echo "FAIL AC55: $f color='$val' not in 8-color enum"
    fail=1
  fi
done

[[ "$fail" -eq 0 ]] || exit 1
echo "PASS AC53/AC55: all extant agents have color in Claude Code 8-color enum"
