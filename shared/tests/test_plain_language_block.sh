#!/usr/bin/env bash
# guards: shared/style/plain-language.md plugins/*/skills/*/SKILL.md plugins/spec-distill/references/redecompose.md
#
# 지침 문장 · 옛 꼬리 부재 · spec-review · redecompose 꼬리.
set -u
ROOT="$(cd "$(dirname "$0")/../.." && pwd)"
if [ "${1:-}" = "--emit-scanned" ]; then
  printf '%s\n' shared/style/plain-language.md plugins/spec-distill/references/redecompose.md
  git -C "$ROOT" ls-files -- 'plugins/*/skills/*/SKILL.md'
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
export PYTHONDONTWRITEBYTECODE=1
# 정본의 예외 문장 — 부른 skill(예: superpowers brainstorming)이 메시지 모양을 정한 대화에서는 그 skill, 이 블록은 낱말에만.
assert_file_grep "$ROOT/shared/style/plain-language.md" '부른 skill 이 메시지 모양을 정한 대화\(예: brainstorming\)에서는 그 skill 을 따르고, 이 블록은 낱말에만 적용한다\.' "정본: 부른 skill 이 메시지 모양을 정한 대화의 예외 문장"  # Ruling: 옛 문장 그대로 — 「(예: brainstorming)에서는」 조건 을 다른 테스트가 물지 않는다
CANON="$(cat "$ROOT/shared/style/plain-language.md")"
REC='추천이 있으면 그 선택지를 첫 자리에 두고 라벨 끝에 「(권장)」을 단다 — 여럿이면 모두. 추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다 — 질문 위 글은 안 보일 수 있다. 모든 선택지의 설명을 「얻음: … · 내줌: …」 한 줄(길어도 세 줄)로 쓰고, 내줌은 그 선택이 틀렸다고 드러날 때 원인이 될 것 하나다. 추천이 없으면 아무 표시도 쓰지 않는다. 질문 없이 한쪽을 권하는 글에는 그 대가를 한 구절 붙인다.'
EXC='추천 표시와 대가 표기는 그 자리에서도 이 블록을 따른다 — 옮긴 질문의 선택지 순서와 설명, steelman 질문의 선택지 순서와 출처 표지만 예외다.'
assert_eq "$(grep -cF -- "$REC" "$ROOT/shared/style/plain-language.md")" "1" "AC1: 정본 6행에 추천과 대가 문장(양)"  # Ruling: 옛 문장 그대로 — 「그 선택지를 · 에 두고 · 을 단다 · 내줌은 그 선택이 · 로 쓰고 · 붙인다」 을 다른 테스트가 물지 않는다
assert_eq "$(grep -cF -- "$EXC" "$ROOT/shared/style/plain-language.md")" "1" "AC1: 정본 3행에 추천 · 대가 예외 문장(양)"  # Ruling: 옛 문장 그대로 — 「예외다」 을 다른 테스트가 물지 않는다
assert_not_contains "$CANON" '여럿이면 모두, 이유는' "AC1: 정본에 옛 추천 꼬리가 없다(음)"
NEW='- 순서: 첫 줄에 지금 상태(무엇을 했고 어디까지 왔나) 한 문장, 가운데에 이유·근거, 맨 끝에 사용자가 할 일. 할 일은 기본 하나다 — 여럿이거나 함께(병렬로) 할 수 있으면 그렇다고 밝히고 함께 쓴다. 할 일이 없으면 없다고 쓴다. 커밋·PR 본문에는 이 순서를 적용하지 않는다.'
assert_eq "$(grep -cxF -- "$NEW" "$ROOT/shared/style/plain-language.md")" "1" "AC1: 정본 순서 줄이 새 문장 그대로(양)"  # Ruling: 옛 문장 그대로 — 「기본 하나다」 · 줄 전체 일치 을 다른 테스트가 물지 않는다
assert_not_contains "$CANON" '맨 끝에 사용자가 할 일 하나.' "AC1: 정본에 옛 「할 일 하나」 가 없다(음)"
assert_contains "$CANON" '확인해서 남은 것도 경고도 없으면 「이상 없음」 한 줄로 쓴다. 확인하지 못한 것·빠진 검사·셀 수 없는 것은 따로 한 줄씩 쓴다 — 없는 것과 확인 못 한 것은 다르다.' "N13: 없음과 확인 못 함을 가른다(양)"  # Ruling: 옛 문장 그대로 — 「한 줄로 쓴다 · 따로 한 줄씩 쓴다」 을 다른 테스트가 물지 않는다
# 모든 skill 본문에 옛 꼬리 「끝에 할 일 하나)」 가 없다(음) — 목록은 글롭으로 도출하고, 양의 짝으로 find 수와 같은지 본다.
SK_N=0
SK_HIT=0
for sk in "$ROOT"/plugins/*/skills/*/SKILL.md; do
  [ -f "$sk" ] || continue
  SK_N=$((SK_N + 1))
  if grep -qF -- '끝에 할 일 하나)' "$sk"; then SK_HIT=$((SK_HIT + 1)); fi
done
SK_FIND="$(cd "$ROOT" && find plugins -path '*/skills/*/SKILL.md' | grep -c .)"
assert_eq "$SK_N" "$SK_FIND" "R9: SKILL.md 글롭 도출 수가 find 수와 같다(양의 짝)"
assert_eq "$SK_HIT" "0" "R9: 어떤 SKILL.md 에도 옛 꼬리 「끝에 할 일 하나)」 가 없다(음)"
assert_file_grep "$ROOT/plugins/spec-distill/skills/spec-review/SKILL.md" '끝에 할 일\(기본 하나 — 여럿이거나 병렬이면 밝힌다\)' "R9: spec-review 계획 세션 넘김 줄이 새 꼬리를 쓴다(양)"
assert_file_grep "$ROOT/plugins/spec-distill/references/redecompose.md" '다음 할 일을 말하고\(기본 하나 — 여럿이거나 병렬이면 밝힌다\) 턴을 끝낸다' "R9: redecompose 성공 줄이 새 꼬리를 쓴다(양)"
RD_OLD="$(grep -cF -- '다음 할 일 하나만 말하고' "$ROOT/plugins/spec-distill/references/redecompose.md" || true)"
assert_eq "$RD_OLD" "0" "R9: redecompose 에 옛 꼬리가 없다(음)"
finish
