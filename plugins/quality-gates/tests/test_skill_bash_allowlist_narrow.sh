#!/usr/bin/env bash
# T3-3 / AC44: SKILL.md frontmatter Bash allowlist is narrow (specific
# script entries only, no wildcard `Bash(*)`).
set -euo pipefail
SKILL="plugins/quality-gates/skills/quality-pipeline/SKILL.md"

# Smell check: Bash(*) wildcard absent
if grep -E '^\s*-\s*Bash\(\*\)\s*$|allowed-tools:.*Bash\(\*\)' "$SKILL"; then
  echo "FAIL AC44: Bash(*) wildcard found in SKILL.md frontmatter"
  exit 1
fi

# 양의 짝 — frontmatter 에 allowed-tools 의 Bash 항목이 있다(없으면 위 부재 검사가 공허하다)
if ! awk '/^---$/{n++; next} n==1' "$SKILL" | grep -qE '^[[:space:]]*-[[:space:]]*Bash\('; then
  echo "FAIL AC44: SKILL.md frontmatter 에 Bash 항목이 없다"
  exit 1
fi

echo "PASS AC44: Bash allowlist narrow"
