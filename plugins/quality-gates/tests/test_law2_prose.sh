#!/usr/bin/env bash
# 활성 문서가 agent 의 도구 제한을 없는 필드 `allowedTools` 나 `disallowedTools` 배열로 설명하지 않고, 저술 가이드가
# `tools:` allowlist 를 말하는지 잰다. 까닭은 서로 다르다.
#   allowedTools          agent 의 필드가 아니라서, 다음 저자가 이것으로 도구를 막으려 하면 막히지 않는다.
#   disallowedTools 배열  지원하는 필드다. 다만 이 레포의 agent 는 allowlist 로 막으므로, 배열이 글에 남으면 다음 저자가
#                         denylist 를 되살리라는 뜻으로 읽을 수 있다.
#
# 보지 않는 것(기록): CHANGELOG · docs/archive/** · docs/superpowers/**
set -u
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/../../.." && pwd)"
cd "$ROOT" || exit 1
. "$ROOT/shared/tests/assert.sh"

# AC16 경로 화이트리스트 — 활성 문서만.
#
# Task 32(무게 감축): 아래 AC16-1/-2/-3 은 전부 **부재** 검사다 — 코퍼스가 줄어도 RED 가
# 되지 않고 조용히 약해진다. SKILL.md 의 절차 전문이 `skills/<skill>/references/*.md` 로
# 분리되기 시작하면서(Task 31 runtime-gate.md · Task 32 finishing.md) `-name 'SKILL.md'`
# 는 그 분리분을 못 본다. 실측: finishing.md 로 233줄이 빠져나간 뒤에도 이 락은 GREEN 이었다.
# agent 도구 표면을 서술하는 산문은 절차 전문 쪽으로 따라 이동하므로 정확히 그 자리가
# 위험하다. references/*.md 를 **도출**해 코퍼스에 넣는다(열거 아님 — 새 파일 자동 포함).
FILES=(CLAUDE.md docs/plugin-authoring.md)
while IFS= read -r f; do FILES+=("$f"); done < <(ls plugins/*/README.md 2>/dev/null)
while IFS= read -r f; do FILES+=("$f"); done < <(find plugins/*/skills -name 'SKILL.md' 2>/dev/null)
# Task 33: 두 skill 이 **공유**하는 참조 파일은 어느 skill 밑도 아닌 플러그인 레벨
# `plugins/<p>/references/*.md` 에 산다(spec-distill 의 proceed-gate.md). agent 도구 표면
# 산문은 공유 계약 쪽으로도 따라 이동하므로 그 자리도 코퍼스에 든다.
n_ref=0
while IFS= read -r f; do FILES+=("$f"); n_ref=$((n_ref + 1)); done \
  < <(find plugins/*/skills -path '*/references/*.md' 2>/dev/null)
n_pref=0
while IFS= read -r f; do FILES+=("$f"); n_pref=$((n_pref + 1)); done \
  < <(find plugins/*/references -name '*.md' 2>/dev/null)
# vacuity: 도출 0건이면 이 락은 분할 이전 범위로 되돌아가면서 GREEN 을 찍는다.
[ "$((n_ref + n_pref))" -ge 1 ] \
  && ok "AC16: references/*.md $((n_ref + n_pref))건 도출 (그중 플러그인 레벨 ${n_pref}건, 코퍼스 vacuous 아님)" \
  || no "AC16: references/*.md 를 0건 도출했다 — 부재 스캔 범위가 조용히 좁아졌다"
# 플러그인 레벨 디렉터리가 하나라도 있는데 도출이 0이면 글롭이 깨진 것이다 — 합집합
# vacuity 는 skills/ 쪽 도출로 통과해 버리므로 여기서 따로 잡는다(기대값 하드코딩 없이
# 디렉터리 실재라는 독립 신호에서 도출).
n_pdir=0
for d in plugins/*/references; do [ -d "$d" ] && n_pdir=$((n_pdir + 1)); done
if [ "$n_pdir" -ge 1 ] && [ "$n_pref" -lt 1 ]; then
  no "AC16: plugins/*/references 디렉터리가 ${n_pdir}개 있는데 .md 도출이 0건 — 글롭이 깨졌다"
fi

# --- AC16-1: `allowedTools` 리터럴 0건 ---
# \b 필수: naive grep은 `disallowedTools`의 부분문자열에 매칭돼 이미 clean한 파일에 false-positive.
for f in "${FILES[@]}"; do
  [ -f "$f" ] || continue
  if grep -qE '\ballowedTools\b' "$f"; then
    no "AC16: $f 가 여전히 allowedTools 를 언급한다 ($(grep -nE '\ballowedTools\b' "$f" | head -1 | cut -c1-80))"
  else
    ok "AC16: $f — allowedTools 없음"
  fi
done

# --- AC16-2: 로드베어링 주장 리터럴 0건 ---
# 'tool이 0개' (조사 '이'): iter-1 리뷰에서 publishing SKILL 이 'tool이 0개'로 'tool 0개' 를
# 피해 거짓 physical-boundary 주장(빌더가 Read 를 갖는데 "파일시스템 tool 0개")을 유지 →
# 조사 변종을 명시 금지에 추가. codex model-diversity 가 단독 적발.
for lit in '실제 키' 'Layer 1 없이' '네트워크 tool 0개' 'tool 0개' 'tool이 0개'; do
  hits="$(grep -rlF "$lit" "${FILES[@]}" 2>/dev/null || true)"
  if [ -n "$hits" ]; then
    no "AC16: 금지 리터럴 '$lit' 잔존 → $hits"
  else
    ok "AC16: 금지 리터럴 '$lit' 없음"
  fi
done

# --- AC16-3: `disallowedTools: [Write, Edit, MultiEdit, NotebookEdit]` 배열 리터럴 산문 0건 ---
# 왜: 이관된 2개 reviewer agent(security-reviewer/code-recritic)는
# 이제 `tools: Read, Grep, Glob` fail-closed allowlist를 선언하고 disallowedTools 키가
# 없다. 이 배열 리터럴이 활성 문서에 남아 있으면 다음 저자가 "denylist를 복원해야
# 한다"고 오독할 수 있다. 배열 없이 `disallowedTools` 이름만
# 말하는 글은 이 리터럴에 걸리지 않는다.
dt_lit='disallowedTools: [Write, Edit, MultiEdit, NotebookEdit]'
hits="$(grep -rlF "$dt_lit" "${FILES[@]}" 2>/dev/null || true)"
if [ -n "$hits" ]; then
  no "AC16: disallowedTools 배열 리터럴 잔존 → $hits"
else
  ok "AC16: disallowedTools 배열 리터럴 없음"
fi

# --- AC1: CLAUDE.md 가 agent 격리로 kebab 을 지목하지 않는다 ---
if grep -nE '`allowed-tools`[[:space:]]*/[[:space:]]*`disallowed-tools`' CLAUDE.md | grep -q .; then
  no "AC1: CLAUDE.md 가 여전히 agent 격리 메커니즘으로 kebab allowed-tools/disallowed-tools 를 지목"
else
  ok "AC1: CLAUDE.md 에 kebab agent-격리 서술 없음"
fi

# --- AC2: 저술 가이드가 agent 격리를 `tools:` allowlist 로 말한다 ---
grep -qE '`tools:`[^`]*allowlist' docs/plugin-authoring.md \
  && ok "AC2: 저술 가이드에 tools: allowlist 격리 명시" \
  || no "AC2: 저술 가이드가 tools: allowlist 격리를 말하지 않는다"
finish
