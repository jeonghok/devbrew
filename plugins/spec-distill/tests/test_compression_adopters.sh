#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/*/SKILL.md plugins/spec-distill/skills/*/references/*.md
#
# 압축 규약의 **채택자** — `references/compression.md` 를 채택한 skill 이 하나 이상이고
# 정본은 코퍼스에 없다. 형제 락 `test_proceed_gate_adopters.sh` 와 다른 것은 하한(여기 1)과
# 그 락의 「정본이 이름을 대는 skill」합집합이 여기엔 없다는 점이다(이유는 아래 「잔여 위험」
# 문단에 있다).
#
# ── guards 선언에 `references/*.md` 글롭이 있는 이유 ──
# 스캔 로직(아래 `derive_reference_adopters`)은 각 채택자의 `references/*.md` 까지 본다
# — **동적으로**, 채택자가 그 디렉터리를 가지면. 지금의 채택자 `context-build` 는
# `references/finishing.md` 에서 정본을 가리킨다. 이 파일 상단의 `# guards:` 는 **정적 선언**이고,
# 그 선언과 `--emit-scanned` 출력이 서로를 덮는지는 `test_guards_coverage_bidirectional.sh` 가
# 두 방향으로 잰다.
#
# ── 하한이 1 인 이유 ─────────────────────
# 하한은 정본이 주장하는 채택자 수와 같아야 정본과 락이 같은 것을 말한다. 정본의 절은 「brief 가
# 이 계약을 게이트로 집행한다」 이고 채택자는 `context-build` 하나다 — 그 하나가 포인터를
# 잃으면(도출 1→0) 이 줄이 RED 다.
#
# ── 채택자의 이름을 테스트에 적어 두지 않는 이유 ────────────────────────────
# 채택자는 **열거가 아니라 도출**이다 — 새 채택자가 생기면 자동으로 대상이 되어야 한다. 이름을
# 적어 두고 늘어난 것도 실패로 보면 채택자가 생길 때마다 이 테스트를 손으로 고쳐야 한다. 하한
# 1(개수)만으로 유일한 채택자가 빠지는 회귀(1→0)를 그대로 잡는다.
#
# **잔여 위험을 숨기지 않는다.** 하한은 개수이지 구성원이 아니다 — `context-build`
# 가 포인터를 잃는 동시에 무관한 다른 skill 이 우연히 정본 포인터를 자기 표면에 갖게 되면
# 개수는 그대로 1이라 이 하한은 그 치환을 못 잡는다. 형제 락은 이 정확한 간극을 「정본
# 본문이 이름을 대는 skill 을 합집합으로 더한다」로 닫았다(`proceed-gate.md` 는 skill
# 디렉터리 이름을 리터럴로 문다) — 그러나 `references/compression.md` 는 "brief"
# 라는 산출물 모양만 말하고 skill 디렉터리 이름은 한 번도 쓰지 않는 문서라, 그 문서에 skill 이름을 새로 심는 편집은 이 락의 범위 밖
# 이다.
#
# ── 코퍼스 스코프 ───────────────────────────────────────────────────────────
# **정본을 코퍼스에 넣지 않는다.** 스캔 대상은 채택 skill 이 소유한 표면(`SKILL.md` ·
# `references/*.md`)뿐이어야 한다 — 정본은 플러그인 공용 계약이라 skill 소유가 아니다.
# 정본이 들어 있으면 도출이 skill 소유 밖 파일까지 훑고 있다는 뜻이다.
set -u
REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$REPO_ROOT/plugins/spec-distill"
CANON="$SD/references/compression.md"
CANON_REF='references/compression\.md'

. "$REPO_ROOT/shared/tests/assert.sh"
. "$REPO_ROOT/shared/tests/presence_corpus.sh"
. "$REPO_ROOT/shared/tests/adopter_derivation.sh"

emit_only=0
[ "${1:-}" = "--emit-scanned" ] && emit_only=1

[ -f "$CANON" ] || { [ "$emit_only" -eq 1 ] && exit 0
  no "정본 $CANON 부재 — 채택자 대칭을 잴 대상이 없다"; finish; exit $?; }

# 도출 로직은 `shared/tests/adopter_derivation.sh` 정본 — 형제 락과 인라인으로
# 나눠 가지면 그 자체가 새 20줄 중복이 된다(그 파일의 "왜 공용인가" 절 참고).
# `emit_only=1` 이면 이 호출이 emit 하고 exit 한다 — 아래로 돌아오지 않는다.
derive_reference_adopters "$SD" "$CANON_REF" "$REPO_ROOT" "$emit_only"
adopters="$ADOPTERS"
scanned="$SCANNED"

n_adopt=0
while IFS= read -r a; do [ -n "$a" ] && n_adopt=$((n_adopt + 1)); done < <(printf '%s' "$adopters")
if [ "$n_adopt" -lt 1 ]; then
  no "채택자 도출 ${n_adopt}개 — 하한 1 미만. 정본은 brief 가 게이트로 집행한다고 주장하는데(「brief 가 이 계약을 게이트로 집행한다」), 도출된 채택자가 없다"
  finish; exit $?
fi
ok "채택자 도출 ${n_adopt}개 (열거 아님 — 정본 포인터에서 도출, 하한 1 충족 — brief 가 게이트 집행)"

SCANNED_ARR=()
while IFS= read -r f; do
  [ -n "$f" ] && SCANNED_ARR+=("$f")
done < <(printf '%s' "$scanned")
assert_presence_corpus_skill_owned "압축 채택자 표면" "${SCANNED_ARR[@]+"${SCANNED_ARR[@]}"}"

if printf '%s' "$scanned" | grep -qxF -- "$CANON"; then
  no "코퍼스: 정본($CANON)이 스캔 대상에 들어 있다 — skill 소유 밖 파일이 코퍼스에 들었다"
else
  ok "코퍼스: 정본이 스캔 대상에 없다 (skill 소유 표면만)"
fi

finish
