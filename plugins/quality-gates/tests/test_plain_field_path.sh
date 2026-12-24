#!/usr/bin/env bash
# guards: plugins/quality-gates/scripts/synthesize_findings.py plugins/quality-gates/scripts/synthesize_artifact_findings.py shared/codex/codex_findings_to_yaml.py plugins/quality-gates/agents/security-reviewer.md plugins/quality-gates/agents/code-recritic.md plugins/quality-gates/tests/lib/recritic_fixture.sh plugins/quality-gates/scripts/extract_codex_artifact_yaml.py
#
# `plain` 이 든 지적도 버려지지 않고 끝까지 간다 · 재비판자에게 `plain` 을 넘기지 않는다
set -u
PLUGIN_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REPO_ROOT="$(cd "$PLUGIN_ROOT/../.." && pwd)"
if [ "${1:-}" = "--emit-scanned" ]; then
  sed -n '2s/^# guards: //p' "$0" | tr ' ' '\n'
  exit 0
fi
. "$REPO_ROOT/shared/tests/assert.sh"
. "$PLUGIN_ROOT/tests/lib/recritic_fixture.sh"
export PYTHONDONTWRITEBYTECODE=1
SYNTH="$PLUGIN_ROOT/scripts/synthesize_findings.py"
ART="$PLUGIN_ROOT/scripts/synthesize_artifact_findings.py"
CONV="$REPO_ROOT/shared/codex/codex_findings_to_yaml.py"
A="$PLUGIN_ROOT/agents"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
trap 'rm -rf "$T"' EXIT

# ① 리뷰어 도구 목록은 읽기뿐이다(Law 2)
assert_file_grep "$A/security-reviewer.md" '^tools: Read, Grep, Glob$' "Law 2: security-reviewer 의 tools 는 그대로다"
assert_file_grep "$A/code-recritic.md" '^tools: Read, Grep, Glob$' "Law 2: code-recritic 의 tools 는 그대로다"

# ② 보안 리뷰어 · 외부 리뷰어 경로 — 오케스트레이터가 쓴 findings.yaml → 재비판 → 합성기 표
mkdir -p "$T/sec"
printf -- '- {agent: security-reviewer, file: app.py, line: 3, severity: CRITICAL, summary: "SQL 문자열 결합", plain: "입력값이 그대로 데이터베이스 명령에 들어간다", proposed_fix: "바인딩"}\n- {agent: code-reviewer, file: lib.py, line: 7, severity: IMPORTANT, summary: "예외를 삼킨다", proposed_fix: "다시 던진다"}\n- {agent: code-reviewer, file: k.py, line: 9, severity: IMPORTANT, summary: "빈 칸", plain: "   ", proposed_fix: p}\n' > "$T/sec/findings.yaml"
rf_prep "$T/sec"; rf_reply "$T/sec" 'verdicts:
  - {f: f1, verdict: confirm}
  - {f: f2, verdict: confirm}
  - {f: f3, verdict: confirm}'
out="$(rf_synth "$T/sec")"
assert_grep "$out" '\| SQL 문자열 결합 \| security-reviewer \|$' "옛 리뷰어가 plain 을 내도 그 지적이 요약으로 표에 있다"
assert_grep "$out" '^\*\*Findings:\*\* 1 CRITICAL / 2 IMPORTANT / 0 SUGGESTION$' "AC9: 세 지적 모두 셌다(버린 것 없음)"
# 재비판자에게는 plain 을 넘기지 않는다 — 누가 어떻게 풀어 썼는지가 판단을 끌고 간다
assert_not_contains "$(cat "$T/sec/rf.yaml")" "plain" "프레이밍 차단: 익명 목록에 plain 이 없다"
assert_not_contains "$(cat "$T/sec/rf.yaml")" "입력값이 그대로 데이터베이스 명령에 들어간다" "프레이밍 차단: 익명 목록에 plain 문장 자체가 어느 키로도 실리지 않는다"
assert_contains "$(cat "$T/sec/rf.yaml")" "SQL 문자열 결합" "익명 목록에 요약은 있다(양성 짝)"

# ③ codex 코드 리뷰 경로 — codex JSONL → codex_findings_to_yaml(default) → 합성기
python3 - "$T/codex.jsonl" <<'PY'
import json, sys
text = "```json\n" + json.dumps({"findings": [{"file": "x.py", "line": 2, "severity": "IMPORTANT",
        "summary": "경계 검사 누락", "plain": "길이를 확인하지 않아 범위를 넘어 읽는다", "proposed_fix": "검사 추가"}]}, ensure_ascii=False) + "\n```"
open(sys.argv[1], "w", encoding="utf-8").write(json.dumps({"type": "item.completed", "item": {"type": "agent_message", "text": text}}, ensure_ascii=False) + "\n")
PY
python3 "$CONV" < "$T/codex.jsonl" > "$T/codex.yaml"
mkdir -p "$T/cx"
python3 -c 'import sys,yaml; d=yaml.safe_load(open(sys.argv[1],encoding="utf-8")); fs=d["findings"]; [f.__setitem__("agent","codex-reviewer") for f in fs]; open(sys.argv[2],"w",encoding="utf-8").write(yaml.safe_dump(fs,allow_unicode=True))' "$T/codex.yaml" "$T/cx/findings.yaml"
rf_prep "$T/cx"; rf_reply "$T/cx" 'verdicts:
  - {f: f1, verdict: confirm}'
out="$(rf_synth "$T/cx")"
assert_grep "$out" '\| 경계 검사 누락 \| codex-reviewer \|$' "codex 가 plain 을 내도 그 지적이 변환 · 합성을 지나 표에 있다"

# ④ 비코드 codex 경로 — codex JSONL → extract_codex_artifact_yaml → key → synth. 중간 변환을 실제로 지난다(합친 qg #4)
python3 - "$T/acx.jsonl" <<'PY'
import json, sys
text = "```yaml\nfindings:\n  - {category: logic, target_anchor: \"#x\", severity: IMPORTANT, summary: \"x 절이 비었다\", plain: \"이 절에는 내용이 없다\", proposed_fix: \"채운다\"}\n```"
open(sys.argv[1], "w", encoding="utf-8").write(json.dumps({"type": "item.completed", "item": {"type": "agent_message", "text": text}}, ensure_ascii=False) + "\n")
PY
python3 "$PLUGIN_ROOT/scripts/extract_codex_artifact_yaml.py" < "$T/acx.jsonl" > "$T/acx.yaml"
python3 "$ART" --phase key --findings "$T/acx.yaml" > "$T/acx-merged.yaml" 2>/dev/null
K="$(python3 -c 'import sys,yaml; print(yaml.safe_load(open(sys.argv[1],encoding="utf-8"))["findings"][0]["dedup_key"])' "$T/acx-merged.yaml")"
printf 'verdicts:\n  - {finding_key: "%s", verdict: confirm, evidence: real}\n' "$K" > "$T/acx-adv.yaml"
out="$(python3 "$ART" --phase synth --findings "$T/acx-merged.yaml" --adversarial "$T/acx-adv.yaml" 2>/dev/null)"
assert_contains "$out" "x 절이 비었다" "비코드 codex 지적이 추출 · key · synth 를 지나 kept 에 있다"

# ⑤ 표 칸을 깨는 글자 (Review Focus 2)
mkdir -p "$T/esc"
printf -- '- agent: security-reviewer\n  file: a.py\n  line: 1\n  severity: IMPORTANT\n  summary: "왼쪽 | 오른쪽\\n둘째 줄"\n  proposed_fix: "p"\n' > "$T/esc/findings.yaml"
rf_prep "$T/esc"; rf_reply "$T/esc" 'verdicts:
  - {f: f1, verdict: confirm}'
out="$(rf_synth "$T/esc")"
assert_eq "$(printf '%s\n' "$out" | grep -c '^| IMPORTANT |')" "1" "Review Focus 2: 요약의 | 와 개행이 표 행을 깨지 않는다"
assert_grep "$out" '\| 왼쪽 \\\| 오른쪽 둘째 줄 \| security-reviewer \|$' "Review Focus 2: | 는 이스케이프되고 개행은 공백이 된다"

# ⑥ 같은 줄 · 같은 심각도의 요약이 다른 두 지적을 합치면 먼저 온 쪽의 요약이 남는다
mkdir -p "$T/dupx"
printf -- '- {agent: code-reviewer, file: e.py, line: 7, severity: IMPORTANT, summary: "반복 경계가 하나 넘친다", proposed_fix: "< 로 바꾼다"}\n- {agent: security-reviewer, file: e.py, line: 7, severity: IMPORTANT, summary: "경로 탐색", plain: "사용자가 준 경로로 폴더 밖 파일을 읽을 수 있다", proposed_fix: "경로를 정규화한다"}\n' > "$T/dupx/findings.yaml"
rf_prep "$T/dupx"; rf_reply "$T/dupx" 'verdicts:
  - {f: f1, verdict: confirm}
  - {f: f2, verdict: confirm}'
out="$(rf_synth "$T/dupx")"
assert_eq "$(printf '%s\n' "$out" | grep -c '^| IMPORTANT | e\.py:7 |')" "1" "#1 전제: 같은 좌표의 두 지적이 한 행으로 합쳐졌다"
assert_grep "$out" '^\| IMPORTANT \| e\.py:7 \| 반복 경계가 하나 넘친다 \|' "요약이 다른 둘을 합치면 먼저 온 쪽의 요약이 남는다"
finish
