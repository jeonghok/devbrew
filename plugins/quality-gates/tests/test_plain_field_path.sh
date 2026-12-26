#!/usr/bin/env bash
# guards: plugins/quality-gates/scripts/synthesize_findings.py plugins/quality-gates/scripts/synthesize_artifact_findings.py plugins/quality-gates/agents/security-reviewer.md plugins/quality-gates/agents/code-recritic.md plugins/quality-gates/tests/lib/recritic_fixture.sh
#
# `plain` 이 든 지적도 버려지지 않고 끝까지 간다 · 재비판자에게 `plain` 을 넘기지 않는다
set -u
PLUGIN_ROOT="$(cd "$(dirname "$0")/.." && pwd)"
REPO_ROOT="$(cd "$PLUGIN_ROOT/../.." && pwd)"
# 본문이 여는 파일(리포 상대). 본문의 경로 변수와 --emit-scanned 가 이 배열 하나를 쓴다 — 새 파일은 여기에 더하고 위 guards 선언에도 적는다.
Q="plugins/quality-gates"
SCANNED=(
  "$Q/scripts/synthesize_findings.py"
  "$Q/scripts/synthesize_artifact_findings.py"
  "$Q/agents/security-reviewer.md"
  "$Q/agents/code-recritic.md"
  "$Q/tests/lib/recritic_fixture.sh"
)
[ "${1:-}" = "--emit-scanned" ] && { printf '%s\n' "${SCANNED[@]}"; exit 0; }
. "$REPO_ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
# SCANNED[0](synthesize_findings.py)은 recritic_fixture.sh 의 rf_* 가 부른다.
ART="$REPO_ROOT/${SCANNED[1]}"
SEC="$REPO_ROOT/${SCANNED[2]}"
RECRITIC="$REPO_ROOT/${SCANNED[3]}"
. "$REPO_ROOT/${SCANNED[4]}"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
trap 'rm -rf "$T"' EXIT

# ① 리뷰어 도구 목록은 읽기뿐이다(Law 2)
assert_file_grep "$SEC" '^tools: Read, Grep, Glob$' "Law 2: security-reviewer 의 tools 는 그대로다"
assert_file_grep "$RECRITIC" '^tools: Read, Grep, Glob$' "Law 2: code-recritic 의 tools 는 그대로다"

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

# ③ 비코드 산출물 경로 — key → synth. codex 의 목록도 비평자의 것과 같은 꼴로 여기에 들어온다
printf 'findings:\n  - {agent: codex-reviewer, category: logic, target_anchor: "#x", severity: IMPORTANT, summary: "x 절이 비었다", plain: "이 절에는 내용이 없다", proposed_fix: "채운다"}\n' > "$T/acx.yaml"
python3 "$ART" --phase key --findings "$T/acx.yaml" > "$T/acx-merged.yaml" 2>/dev/null
K="$(python3 -c 'import sys,yaml; print(yaml.safe_load(open(sys.argv[1],encoding="utf-8"))["findings"][0]["dedup_key"])' "$T/acx-merged.yaml")"
printf 'verdicts:\n  - {finding_key: "%s", verdict: confirm, evidence: real}\n' "$K" > "$T/acx-adv.yaml"
out="$(python3 "$ART" --phase synth --findings "$T/acx-merged.yaml" --adversarial "$T/acx-adv.yaml" 2>/dev/null)"
assert_contains "$out" "x 절이 비었다" "비코드 지적이 plain 을 내도 key · synth 를 지나 출력에 있다"

# ④ 표 칸을 깨는 글자 (Review Focus 2)
mkdir -p "$T/esc"
printf -- '- agent: security-reviewer\n  file: a.py\n  line: 1\n  severity: IMPORTANT\n  summary: "왼쪽 | 오른쪽\\n둘째 줄"\n  proposed_fix: "p"\n' > "$T/esc/findings.yaml"
rf_prep "$T/esc"; rf_reply "$T/esc" 'verdicts:
  - {f: f1, verdict: confirm}'
out="$(rf_synth "$T/esc")"
assert_eq "$(printf '%s\n' "$out" | grep -c '^| IMPORTANT |')" "1" "Review Focus 2: 요약의 | 와 개행이 표 행을 깨지 않는다"
assert_grep "$out" '\| 왼쪽 \\\| 오른쪽 둘째 줄 \| security-reviewer \|$' "Review Focus 2: | 는 이스케이프되고 개행은 공백이 된다"

# ⑤ 같은 줄 · 같은 심각도의 요약이 다른 두 지적을 합치면 먼저 온 쪽의 요약이 남는다
mkdir -p "$T/dupx"
printf -- '- {agent: code-reviewer, file: e.py, line: 7, severity: IMPORTANT, summary: "반복 경계가 하나 넘친다", proposed_fix: "< 로 바꾼다"}\n- {agent: security-reviewer, file: e.py, line: 7, severity: IMPORTANT, summary: "경로 탐색", plain: "사용자가 준 경로로 폴더 밖 파일을 읽을 수 있다", proposed_fix: "경로를 정규화한다"}\n' > "$T/dupx/findings.yaml"
rf_prep "$T/dupx"; rf_reply "$T/dupx" 'verdicts:
  - {f: f1, verdict: confirm}
  - {f: f2, verdict: confirm}'
out="$(rf_synth "$T/dupx")"
assert_eq "$(printf '%s\n' "$out" | grep -c '^| IMPORTANT | e\.py:7 |')" "1" "전제: 같은 좌표의 두 지적이 한 행으로 합쳐졌다"
assert_grep "$out" '^\| IMPORTANT \| e\.py:7 \| 반복 경계가 하나 넘친다 \|' "요약이 다른 둘을 합치면 먼저 온 쪽의 요약이 남는다"
finish
