#!/usr/bin/env bash
# guards: plugins/spec-distill/references/epic-briefing.md plugins/spec-distill/references/conducting-step-3.md plugins/spec-distill/references/conducting-manual.md plugins/spec-distill/references/conducting-team.md plugins/spec-distill/references/epic-handoff.md plugins/spec-distill/references/redecompose.md plugins/spec-distill/references/conducting.md plugins/spec-distill/references/conducting-resume.md plugins/spec-distill/references/conducting-step-5.md plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/skills/context-build/SKILL.md
#
# 배경을 설명하는 자리마다 공용 문서 `references/epic-briefing.md` 를 가리키는가. 가리키는 자리 · 경로와, 자리들이
# 이름으로 가리키는 절이 있는지만 잰다 — 설명의 글자도, 지휘자가 실제로 설명하고 기다리는지도 재지 않는다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_epic_briefing_wiring.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
P=plugins/spec-distill
# <자리>|<파일>|<그 줄에만 있는 글> — 그 글이 있는 줄이 정확히 하나이고, 그 줄이 공용 문서를 가리켜야 한다
SITES='지휘 skill|references/conducting-step-3.md|설계를 시작하는 에픽마다
손 지휘|references/conducting-manual.md|설계를 시작하는 에픽마다
팀 형식|references/conducting-team.md|| 방향 확인 |
시작 줄(기본)|references/epic-handoff.md|> `@<bundle-abs> 
시작 줄(팀)|references/epic-handoff.md|> `@<intent-abs> 
로드맵 승인|skills/roadmap-draft/SKILL.md|4. **고치기 · 승인.**
다시 나누기 승인|references/redecompose.md|그대로 다시 나눌지
돌아온 첫 턴|references/conducting.md|돌아온 첫 턴 — 
끊고 잇기|references/conducting-resume.md|그 첫 턴에는
머지|references/conducting-step-5.md|사용자가 PR 마다 승인하고 리더가 머지한다
머지(손 지휘)|references/conducting-manual.md|사용자가 PR 마다 승인하고 리더가 머지한다
컨텍스트 쌓기의 첫 질문|skills/context-build/SKILL.md|- 이슈나 문서로 시작했으면 첫 라운드의'
if [ "${1:-}" = "--emit-scanned" ]; then
  { printf '%s\n' "$P/references/epic-briefing.md"; printf '%s\n' "$SITES" | cut -d'|' -f2 | sed "s#^#$P/#"; } | sort -u
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
[ -s "$ROOT/$P/references/epic-briefing.md" ] && ok "공용 문서가 있다" || no "공용 문서가 없다: references/epic-briefing.md"
for head in '## 에픽 설계를 시작할 때' '## 다른 다섯 자리'; do
  assert_eq "$(grep -cxF -- "$head" "$ROOT/$P/references/epic-briefing.md")" "1" "공용 문서에 절이 하나 있다: ${head}"
done
POINTER='(<SD>/references/|\$\{CLAUDE_PLUGIN_ROOT\}/references/|같은 폴더 `)epic-briefing\.md(`|[[:space:]]|$)'
SKILL_POINTER='\$\{CLAUDE_PLUGIN_ROOT\}/references/epic-briefing\.md(`|[[:space:]]|$)'
while IFS= read -r row; do
  name="${row%%|*}"; rest="${row#*|}"; file="${rest%%|*}"; key="${rest#*|}"
  hit="$(grep -F -- "$key" "$ROOT/$P/$file" || true)"
  assert_eq "$(printf '%s' "$hit" | grep -c '')" "1" "${name}: 자리가 ${file} 에 정확히 하나"
  # `<SD>` 는 지휘 문서가 푸는 자리다 — skill 글에서는 ${CLAUDE_PLUGIN_ROOT} 만 경로로 바뀐다
  case "$file" in skills/*) pointer="$SKILL_POINTER" ;; *) pointer="$POINTER" ;; esac
  printf '%s\n' "$hit" | grep -qE "$pointer" && ok "${name}: 공용 문서를 가리킨다" || no "${name}: ${file} 의 그 줄에 공용 문서 경로가 없다"
done <<<"$SITES" || no "검사 목록을 읽지 못했다"
finish
