#!/usr/bin/env bash
# context-build 는 사용자가 직접 부르는 진입 skill 이다(`/spec-distill:context-build`).
# AC2: frontmatter 의 description 보존 / AC3: 옛 command 파일 부재 + spec-review re-entry 참조 보존 /
# AC31: 옛 skill 경로가 디렉토리로도 링크(깨진 링크 포함)로도 없고, seed 템플릿의 next_phase 가 정확히 새 이름이다.
set -uo pipefail

PLUGIN_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL="$PLUGIN_DIR/skills/context-build/SKILL.md"
REVIEW="$PLUGIN_DIR/skills/spec-review/SKILL.md"
SD="$PLUGIN_DIR"

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

# AC2 — description 보존
grep -q '^description:' "$SKILL" \
    && ok "AC2: description preserved" \
    || no "AC2: description field broken"

# AC3 — 옛 command 는 alias 없이 사라졌고, spec-review 의 re-entry 참조는 산다
[ ! -e "$SD/commands/inter""view.md" ] \
    && ok "AC3: 옛 interview 명령 파일 부재 (skill 이 진입을 흡수)" \
    || no "AC3: 옛 interview 명령 파일이 남아 있다"
grep -q 'context-build' "$REVIEW" \
    && ok "AC3: spec-review re-entry reference preserved" \
    || no "AC3: spec-review re-entry reference MISSING"
[ ! -e "$SD/skills/spec-""interview" ] && [ ! -L "$SD/skills/spec-""interview" ] \
    && ok "AC31: 옛 skill 디렉토리가 없다(별칭 · 링크 없음)" \
    || no "AC31: 옛 skill 디렉토리가 남아 있다(링크 포함)"
grep -qx 'next_phase: spec-distill:context-build' "$SD/templates/interview-seed-template.md" \
    && ok "AC31: seed 템플릿의 next_phase 가 새 이름이다" \
    || no "AC31: seed 템플릿의 next_phase 가 새 이름이 아니다"
finish
