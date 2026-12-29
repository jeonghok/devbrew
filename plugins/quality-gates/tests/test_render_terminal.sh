#!/usr/bin/env bash
# test_render_terminal.sh — coverage for scripts/render-terminal.py `table` (the Final verdict STATUS table).
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PLUGIN_ROOT="$(cd -- "$SCRIPT_DIR/.." && pwd)"
SCRIPT="$PLUGIN_ROOT/scripts/render-terminal.py"
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

case_table_aligned() {
  local out
  out=$(printf 'target\tPR #123\nidentity\toctocat (id 583231)\n' \
        | python3 "$SCRIPT" table --title "Status")
  # every value column must start at the same offset (aligned, not prose)
  local c1 c2
  c1=$(printf '%s\n' "$out" | grep -n 'PR #123' | head -1 | sed 's/.*://' | awk '{print index($0,"PR")}')
  c2=$(printf '%s\n' "$out" | grep -n 'octocat' | head -1 | sed 's/.*://' | awk '{print index($0,"octocat")}')
  if [[ -n "$c1" && "$c1" == "$c2" ]]; then ok "STATUS columns aligned (offset $c1)"; else no "table not aligned ($c1 vs $c2)"; fi
}

case_table_aligned
# 소비자 배선 — finish.md 의 `## Final verdict` 절(펜스 밖 헤딩만 절 경계로 센다)이 기록 스크립트를 부르고, 그
# 스크립트가 render-terminal 의 `table` 을 부른다. 헤딩부터 EOF 까지 읽으면 뒤따르는 `## Publish` 가 만족시킬 수 있어 절 창으로 잰다.
BODY="$PLUGIN_ROOT/skills/quality-pipeline/SKILL.md"
. "$PLUGIN_ROOT/tests/lib/reconstruct-skill.sh"
SKILL="$(reconstruct_skill_md "$BODY")" || { echo "FAIL: 본문과 단계 파일을 되붙이지 못했다 — 아래 확인이 공허하다"; exit 1; }
trap 'rm -f "$SKILL"' EXIT
FV="$(awk '/^```/{inf=!inf} !inf && /^## /{f=($0=="## Final verdict")} f' "$SKILL")"
grep -qF '"$QG/scripts/run_record.sh" ' <<<"$FV" \
  && ok "Final verdict calls run_record.sh" || no "Final verdict does not call run_record.sh"
grep -v '^[[:space:]]*#' "$PLUGIN_ROOT/scripts/run_record.sh" | grep -qF 'render-terminal.py" table' \
  && ok "run_record.sh uses render-terminal.py table" || no "run_record.sh does not call render-terminal.py table"
finish
