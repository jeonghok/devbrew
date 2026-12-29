#!/usr/bin/env bash
# guards: plugins/quality-gates/*.md plugins/quality-gates/.claude-plugin/plugin.json plugins/quality-gates/scripts/run_*.sh plugins/quality-gates/scripts/review_slots.sh plugins/quality-gates/scripts/reviewer_models.sh plugins/quality-gates/scripts/differential_axis.sh
# test_gate_era_prose_absent.sh — 한 파이프라인 뒤 옛 게이트 시대 문구의 부재 (설계 §6.5.3 · §16 범위 기록).
#
# `Review gate` · `Runtime gate` · `2-gate`/`two-gate` 는 게이트가 둘이던 시절의 이름이다 — 한 파이프라인
# 뒤에 남으면 산문이 없는 게이트를 가리킨다. 코퍼스는 qg 의 산문 전체(추적되는 *.md 와 plugin.json)와 펜스에서 옮긴 스크립트이고
# tests/ · CHANGELOG.md 는 이력이라 뺀다. 음의 락이라 양의 짝을 둔다 — 코퍼스 하한 · 고친 자리의 새 문구.
# `Review` · `Runtime` 의 첫 글자는 대문자로 잰다 — 소문자 꼴은 test_one_pipeline_surface.sh 가 SKILL 과 차등 테스트
# 레퍼런스에서 잰다. `Gate`/`gate`, `-`/공백, 복수형 `gates` 는 모두 잡는다(모의 실행이 `Runtime Gate` ·
# `Two-gate` · `2 gates` 생존을 실측했다).
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$SCRIPT_DIR/../../.." && pwd)"
. "$SCRIPT_DIR/lib/reconstruct-skill.sh"
corpus() {
  (cd "$ROOT" && git ls-files -- 'plugins/quality-gates/*.md' 'plugins/quality-gates/.claude-plugin/plugin.json' \
    | grep -v -E '^plugins/quality-gates/(tests/|CHANGELOG\.md$)')
  moved_scripts
}
[ "${1:-}" = "--emit-scanned" ] && { corpus; exit 0; }
. "$ROOT/shared/tests/assert.sh"
QG="$ROOT/plugins/quality-gates"

case_gate_era_tokens_absent() {
  local files n f hit bad=0
  files=$(corpus) || no "코퍼스의 파일을 다 읽지 못했다"
  n=$(printf '%s\n' "$files" | grep -c .)
  if [ "$n" -ge 15 ]; then
    ok "코퍼스 ${n}개(qg 의 *.md · plugin.json, tests · CHANGELOG 제외 — 하한 15)"
  else
    no "코퍼스가 ${n}개뿐이다(하한 15) — 도출이 무너졌다"
  fi
  while IFS= read -r f; do
    [ -n "$f" ] || continue
    hit=$(grep -n -E '(Review|Runtime)[ -][Gg]ates?|(^|[^A-Za-z0-9])([Tt]wo|2)[- ][Gg]ates?' -- "$ROOT/$f" | head -3 | tr '\n' ' ')
    if [ -n "$hit" ]; then bad=$((bad+1)); no "$f 에 옛 게이트 문구가 남았다: $hit"; fi
  done <<EOF
$files
EOF
  [ "$bad" -eq 0 ] && ok "qg 산문과 옮긴 스크립트에 Review gate · Runtime gate · 2-gate 가 없다"
}

case_new_wording_present() {
  assert_file_grep "$QG/agents/security-reviewer.md" '^description: Security angle of the qg review pipeline — always-run code-level security review' \
    "security-reviewer 설명이 늘 도는 보안 각도라고 말한다"
  assert_file_grep "$QG/agents/security-reviewer.md" '^You are \*\*security-reviewer\*\*, the code-level security specialist for the security angle of the review pipeline\.$' \
    "security-reviewer 역할 문장이 리뷰 파이프라인의 보안 각도를 이름 붙인다"
  assert_file_grep "$QG/skills/artifact-critique/SKILL.md" '^  /quality-gates:quality-pipeline \(one pipeline, one verdict\)\.$' \
    "artifact-critique SKILL 이 코드 대상을 한 파이프라인으로 보낸다"
}

case_codex_consent_gate_not_claimed() {
  # 최종 리뷰 M5 — codex 의 「First-use cost consent gate」 는 구현된 적이 없다. 막지 않는 것을 막는다고
  # 믿게 하는 선언이 README 에 남지 않는다. 음의 락이라 그 단락의 남은 문장을 양의 짝으로 잰다.
  assert_file_absent "$QG/README.md" '[Cc]onsent gate prompts via|First-use cost consent' \
    "README 가 없는 codex 비용 동의 게이트를 주장하지 않는다"
  assert_file_grep "$QG/README.md" '리뷰할 diff 가 있는 실행마다.*끄려면 `DEVBREW_QUALITY_GATES_DISABLE_CODEX=1` 을 준다\.$' \
    "Codex reviewer cost 단락은 kill switch 로 끝난다 (양의 짝)"
}

for c in case_gate_era_tokens_absent case_new_wording_present case_codex_consent_gate_not_claimed; do
  "$c"
done
finish
