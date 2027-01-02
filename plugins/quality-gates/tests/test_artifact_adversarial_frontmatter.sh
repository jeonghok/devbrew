#!/usr/bin/env bash
# T9/AC4/AC13a-b — artifact-adversarial: frontmatter 에 model 키 없음(모델은 띄울 때 등급에서) + verdict schema.
set -u
cd "$(dirname "$0")/../../.." || exit 1   # 어디서 불러도 레포 루트에서 돈다
A="plugins/quality-gates/agents/artifact-adversarial.md"
. shared/tests/assert.sh

assert_file_grep "$A" '^name: artifact-adversarial$' "name is artifact-adversarial"
MODEL_KEY="^[\"']?model[\"']?[[:space:]]*:"
assert_file_absent "$A" "$MODEL_KEY" "frontmatter 에 model 키 없음 (모델은 띄울 때 등급 모듈의 값을 싣는다)"
assert_file_grep "$A" 'finding_key' "verdict schema uses finding_key (echoed dedup_key)"
assert_file_grep "$A" 'new_severity' "downgrade carries new_severity"
assert_file_grep "$A" 'new_findings' "adversarial can add missed findings"
# frontmatter `description:` 에도 "amplified into real edits" 가 있다 — 본문에만 있는 글로 본다.
assert_file_grep "$A" 'This loop turns surviving findings into real' "통과한 지적이 실제 수정이 된다는 이유가 본문에 있다"

assert_file_grep "$A" 'check the environment variable `DEVBREW_QUALITY_GATES_DISABLE_WEB`: if it is exactly `1`, or you cannot read it, do not use the web — not through web tools, shell commands, or MCP tools\.' "웹 끄기 스위치를 스스로 보고, 셸 · MCP 로도 웹에 닿지 않는다"
finish
