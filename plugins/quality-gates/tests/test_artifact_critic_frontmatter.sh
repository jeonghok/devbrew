#!/usr/bin/env bash
# T8/AC4/AC13a-b — artifact-critic: frontmatter 에 model 키 없음(모델은 띄울 때 등급에서) + 역할과 출력 꼴.
set -u
cd "$(dirname "$0")/../../.." || exit 1   # 어디서 불러도 레포 루트에서 돈다
A="plugins/quality-gates/agents/artifact-critic.md"
. shared/tests/assert.sh

assert_file_grep "$A" '^name: artifact-critic$' "name is artifact-critic"
MODEL_KEY="^[\"']?model[\"']?[[:space:]]*:"
assert_file_absent "$A" "$MODEL_KEY" "frontmatter 에 model 키 없음 (모델은 띄울 때 등급 모듈의 값을 싣는다)"
assert_file_grep "$A" 'You are \*\*Artifact Critic\*\*' "persona body frames the critic role (body-unique, not header-satisfiable)"
assert_file_grep "$A" 'NOT responsible' "persona has explicit non-responsibility"
assert_file_grep "$A" 'findings:' "output schema documented"

assert_file_grep "$A" 'DEVBREW_QUALITY_GATES_DISABLE_WEB.*(MCP tools|웹을 쓰지 않는다.*MCP)' "웹 끄기 스위치를 스스로 보고, 셸 · MCP 로도 웹에 닿지 않는다"
finish
