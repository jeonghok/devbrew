#!/usr/bin/env bash
# T8/AC4/AC13a-b — artifact-critic: frontmatter 에 model 키 없음(모델은 띄울 때 등급에서) + read-only.
set -u
cd "$(dirname "$0")/../../.." || exit 1   # 어디서 불러도 레포 루트에서 돈다
A="plugins/quality-gates/agents/artifact-critic.md"
. shared/tests/assert.sh

assert_file_grep "$A" '^name: artifact-critic$' "name is artifact-critic"
MODEL_KEY="^[\"']?model[\"']?[[:space:]]*:"
assert_file_absent "$A" "$MODEL_KEY" "frontmatter 에 model 키 없음 (모델은 띄울 때 등급 모듈의 값을 싣는다)"
assert_file_grep "$A" '^tools: Read, Grep, Glob[[:space:]]*$' "tools: allowlist (fail-closed, read-only)"
assert_file_absent "$A" '^disallowedTools:' "denylist 제거됨 (allowlist 가 컨트롤)"
assert_file_absent "$A" '^tools:.*(Write|Edit|MultiEdit|NotebookEdit|Bash|Agent|Monitor|mcp__)' "tools: 에 write/exec/delegation/MCP 없음"
assert_file_grep "$A" 'You are \*\*Artifact Critic\*\*' "persona body frames the critic role (body-unique, not header-satisfiable)"
assert_file_grep "$A" 'NOT responsible' "persona has explicit non-responsibility (Law 2 role framing)"
assert_file_grep "$A" 'findings:' "output schema documented"

finish
