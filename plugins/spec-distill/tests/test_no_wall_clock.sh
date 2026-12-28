#!/usr/bin/env bash
# spec-distill — 인터뷰 월클락 제거 회귀 락.
# Run: bash plugins/spec-distill/tests/test_no_wall_clock.sh
# 월클락 토큰이 라이브 surface(README + SKILL + 참조)로 되살아나지 않음을 보장.
# CHANGELOG는 history 보존이라 스캔 제외(과거 Removed 엔트리가 정당하게 "wall-clock" 언급).
# Exits 0 on pass, 1 on fail.

set -u
set -o pipefail

REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
PLUGIN_ROOT="$REPO_ROOT/plugins/spec-distill"

# 라이브 surface — 월클락 토큰이 0이어야 하는 파일 (CHANGELOG 제외).
#
# 이 락은 **순수 부재 락**이다 — 코퍼스가 줄어도 RED 가 되지 않고
# 조용히 약해진다. `context-build` 의 `## 종료` 절차 전문이
# `skills/context-build/references/finishing.md` 로 분리되면서, 이 열거형 배열이
# 보는 범위는 그 스킬에서 614줄 중 396줄로 줄었는데도 GREEN 이었다(실측). 하필 종료
# 절차가 "얼마나 오래 걸렸나"를 다시 재고 싶어지는 **가장 그럴듯한 자리**다.
# 그래서 references/*.md 를 **열거가 아니라 도출**한다 — 새 참조 파일이 생기면 자동으로
# 대상이 된다. README 만 열거하고 SKILL · 참조는 도출한다 — 새 skill 의 SKILL.md 도 자동으로 대상이 된다.
SURFACES=(
  "$PLUGIN_ROOT/README.md"
)
#
# 두 skill 이 공유하는 참조 파일은 어느 skill 밑도 아닌 **플러그인 레벨**
# `plugins/<p>/references/*.md` 에 산다(proceed-gate.md). `skills/*/references/` 글롭만
# 두면 그 자리가 다시 스캔 밖이다 — 같은 실패의 한 칸 위 버전이다.
SKILLS=()
DERIVED=()
n_plugin_ref=0
while IFS= read -r _f; do
  [[ -n "$_f" ]] || continue
  case "$_f" in */skills/*/SKILL.md) SKILLS+=("$_f"); continue ;; esac
  DERIVED+=("$_f")
  case "$_f" in */skills/*/references/*) ;; *) n_plugin_ref=$((n_plugin_ref + 1)) ;; esac
done < <(ls "$PLUGIN_ROOT"/skills/*/SKILL.md "$PLUGIN_ROOT"/skills/*/references/*.md "$PLUGIN_ROOT"/references/*.md 2>/dev/null)
SURFACES+=("${SKILLS[@]+"${SKILLS[@]}"}" "${DERIVED[@]+"${DERIVED[@]}"}")

# 금지 토큰 (재도입 방지).
TOKENS=(
  "wall_clock_started_at"
  "DEVBREW_SPEC_DISTILL_TIMEOUT_MIN"
  "wall-clock"
)

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

echo "=== interview wall-clock removal regression lock ==="

# vacuity: 도출이 0건이면 이 락은 분할 이전 범위로 조용히 되돌아가면서 GREEN 을 찍는다.
# '참조 파일 없음'과 '글롭이 깨졌음'은 여기서 구별되지 않으므로 둘 다 loud FAIL 한다.
if [[ "${#DERIVED[@]}" -ge 1 ]]; then
  ok "코퍼스: references/*.md ${#DERIVED[@]}건 도출 (그중 플러그인 레벨 ${n_plugin_ref}건, vacuous 아님)"
else
  no "코퍼스: references/*.md 를 0건 도출했다 — 스캔 범위가 조용히 좁아졌다"
fi
# 플러그인 레벨 개수 0 자체는 정당한 상태다(그런 파일이 없는 리포). 하지만 디렉터리가
# **있는데** 0건이면 글롭이 깨진 것이다 — 합집합이 비지 않아 위 vacuity 는 통과하므로
# 여기서 따로 잡지 않으면 조용히 좁아진다. 기대값을 하드코딩하지 않고 디렉터리 실재라는
# 독립 신호에서 도출한다.
if [[ -d "$PLUGIN_ROOT/references" && "$n_plugin_ref" -lt 1 ]]; then
  no "코퍼스: $PLUGIN_ROOT/references 는 있는데 도출이 0건 — 플러그인 레벨 글롭이 깨졌다"
fi
# SKILL.md 도출도 같은 함정이다 — 0건이면 참조만으로 위 두 가드가 통과한다. 기대값은 skill 폴더 수라는
# 독립 신호에서 얻는다(폴더마다 SKILL.md 하나).
n_skill_dirs=0
for _d in "$PLUGIN_ROOT"/skills/*/; do [[ -d "$_d" ]] && n_skill_dirs=$((n_skill_dirs + 1)); done
if [[ "$n_skill_dirs" -ge 1 && "${#SKILLS[@]}" -eq "$n_skill_dirs" ]]; then
  ok "코퍼스: skills/*/SKILL.md ${#SKILLS[@]}건 도출 (skill 폴더 ${n_skill_dirs}개와 같다)"
else
  no "코퍼스: skills/*/SKILL.md 를 ${#SKILLS[@]}건 도출했다 — skill 폴더는 ${n_skill_dirs}개, SKILL 스캔이 조용히 좁아졌다"
fi

has_token() { grep -qiF -- "$1" "$2"; }   # has_token <낱말> <파일> — 아래 부재 확인과 양성 대조가 같은 식을 쓴다

# 양성 대조 — 금지 낱말을 심은 글(TOKENS 와 따로 적었다)에서 같은 식이 셋을 다 잡는다. 식이나 목록이 깨지면 여기서 실패한다.
planted=0
for tok in "${TOKENS[@]+"${TOKENS[@]}"}"; do
  has_token "$tok" <(printf '%s\n' 'x wall_clock_started_at: 1' 'DEVBREW_SPEC_DISTILL_TIMEOUT_MIN=30' 'the Wall-Clock limit') && planted=$((planted + 1))
done
assert_eq "$planted" "3" "양성 대조: 금지 낱말을 심은 글에서 같은 식이 셋을 다 잡는다"

for surface in "${SURFACES[@]}"; do
  rel="${surface#"$REPO_ROOT"/}"
  if [[ ! -f "$surface" ]]; then
    no "surface missing: $rel"
    continue
  fi
  for tok in "${TOKENS[@]}"; do
    if has_token "$tok" "$surface"; then
      no "$rel still contains token '$tok'"
    else
      ok "$rel free of '$tok'"
    fi
  done
done
finish
