#!/usr/bin/env bash
# guards: plugins/spec-distill/references/docreview-profiles/design-doc.md
#
# R3 AC13 — design-doc 프로필이 정답 출처를 설계문서 `source_interview` 파일의 종류로 정한다(묶음 · brief · 기존 §2).
# 정답 출처를 말하는 세 자리(ground_truth · 층 1 첫 문장 · 층 1 판정 관계 줄)가 같은 모드 문장이고, 깊이 판정이
# scope 축 설명에 붙는다. layer_rubric 은 그대로다.
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
P="$ROOT/plugins/spec-distill/references/docreview-profiles/design-doc.md"
if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/references/docreview-profiles/design-doc.md"
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
GT="$(grep -E '^ground_truth: ' "$P" || true)"
for n in '`source_intent`(옛 문서는 `source_interview`)' '`epic-bundle` 이면 묶음 모드' '`context-brief`(옛 `interview-brief`) 면 brief 모드' '§3 열린 질문 · §4 조사 · §5 위험' '그 밖의 종류면 brief §2 확정 항목' '`job` 이면' 'sources.md' 'intent/original.md' '두 키가 다 없거나'; do
  assert_contains "$GT" "$n" "AC13: ground_truth 에 「${n}」"
done
L1="$(awk '/^## 층 1 — /{f=1;next} f&&NF{print;exit}' "$P")"
for n in 'source_intent`(옛 문서는 `source_interview`)' 'epic-bundle' 'context-brief' '`job` 이면' 'sources.md' 'intent/original.md'; do
  assert_contains "$L1" "$n" "AC13: 층 1 첫 문장이 모드 문장이다 — 「${n}」"
done
REL="$(grep -F '**층 1 판정 관계** —' "$P" || true)"
assert_contains "$REL" "같은 정답 출처 파일의 §1 Goal" "AC13: 판정 관계 줄의 과설계 기준이 정답 출처 파일의 §1 Goal"
assert_contains "$REL" "과제 파일 모드면 \`## 목표\`" "AC31: 판정 관계 줄의 과설계 기준 — 과제 파일이면 목표 칸"
assert_not_contains "$REL" "브리프 §2 확정 항목" "AC13: 판정 관계 줄이 정답 출처를 brief §2 하나로 적지 않는다"
# 단순 작업(kind: task)에는 번호 파일도 범위 줄도 없다 — 없는 파일을 정답이라 하지 않게 세 자리가 저마다 그 예외를 말한다
TASK_EXC='단순 작업(`kind: task`)이면 `sources.md` 와 범위 줄이 없고 지시 원문 칸이 받은 말 그대로다'
assert_contains "$GT" "$TASK_EXC" "단순 작업의 예외: ground_truth"
assert_contains "$L1" "$TASK_EXC" "단순 작업의 예외: 층 1 첫 문장"
UO="$(grep -F '에 있는지 인용으로 대조한다' "$P" || true)"
assert_contains "$UO" '에픽이면 `## 지시 원문` 칸의 범위 줄이 가리키는 원자료 줄이고, 단순 작업이면 `## 지시 원문` 칸이다' "단순 작업의 예외: 사용자 원문 대조 줄"
SEP='과제 파일 모드의 원자료(`intent/original.md`)도 같다 — `질문 전체` 구간에서는 「당신이 답한 것」 줄과 「사용자가 적은 말」 칸만 사용자의 말이고, `사용자 원문` 구간의 첫 칸은 위 읽는 법을 따른다.'
assert_eq "$(grep -cxF -- "$SEP" "$P")" "1" "과제 파일 모드의 원자료에서 모델의 글과 사용자의 말을 가르는 줄"
assert_file_absent "$P" '정답의 출처는 인터뷰 브리프 §2 의 확정 항목이다' "AC13: 옛 층 1 첫 문장이 없다(한 프로필에 정답 출처 두 가지 금지)"
assert_file_grep "$P" '^- `scope` — .*번호 대조 표의 반영 칸이 가리킨 자리가 그 번호에 실제로 답하는가' "AC13: 깊이 판정이 scope 축 설명에 붙는다"
assert_file_grep "$P" '^  layer1: \[goal_fit, problem_definition, scope, architecture, component_relations, data_flow, tradeoffs, feasibility, overdesign\]$' "layer_rubric layer1 은 그대로"
finish
