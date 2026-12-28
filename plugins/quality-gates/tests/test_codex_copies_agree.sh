#!/usr/bin/env bash
# AC10 · AC15 — 사본 갈라짐 **행동** 락.
#
# 왜 파일 diff가 아닌가: 사본은 의도된 차이(kill switch 변수명 — 형제 conf)를 갖는다. diff로
# 재면 그 차이 때문에 항상 RED거나, 그것을 예외로 빼는 순간 다른 모든 차이도 함께
# 빠진다. 여기서 재는 것은 **같은 입력에 같은 답을 내는가**이다.
#
# **층①(detect_codex.sh)** — 두 배포 지점은 shared/codex/detect_codex.sh 를 가리키는
# 상대 심볼릭 링크다(설계 §16.1). **바이트 동일성**은 파일이 하나뿐이라는 구조로
# 보장되고, 링크가 링크인지 · 존재하는 정본을 가리키는지는
# `shared/tests/test_copy_of_contract.sh` 가 잰다. 사본 사이의 의도된 차이(kill switch
# 변수명)는 형제 설정 파일 `codex-killswitch.conf` 에 있다 — 두 링크가 **서로 다른 conf
# 둘**을 읽으므로 이 파일의 kill switch 축은 conf 드리프트 · 교차배선 · 스위치
# 영구정지에 이빨이 있다.
#
# mock 자산 교집합 락은 그 절 머리가 적는다.
set -u -o pipefail
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
QG="$ROOT/plugins/quality-gates"
SD="$ROOT/plugins/spec-distill"
. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

TMP="$(mktemp -d "${TMPDIR:-/tmp}/qg-copies.XXXXXX")" || exit 1
trap 'rm -rf "$TMP"' EXIT

# ── 층①: detect_codex.sh 두 사본 ────────────────────────────────────────────
# kill switch 변수명은 **의도된 차이**이므로 그 축만 파라미터로 뺀다. 순진하게 걸면
# 첫 실행부터 RED다.
MOCKS="$QG/tests/mocks"
declare -a PROBES=("$QG/scripts/detect_codex.sh" "$SD/scripts/detect_codex.sh")
declare -a SWITCHES=(DEVBREW_QUALITY_GATES_DISABLE_CODEX DEVBREW_SPEC_DISTILL_DISABLE_CODEX)

probe_out() {   # $1 = probe, $2 = mock dir 이름, $3 = 추가 env(KEY=VAL 또는 빈 문자열)
  local extra="$3"
  env -i PATH="$MOCKS/$2:$MOCKS/bin-stubs:/usr/bin:/bin" HOME="$TMP/nohome" \
      CODEX_API_KEY=t ${extra:+"$extra"} bash "$1" 2>/dev/null
}
mkdir -p "$TMP/nohome"

for scenario in safe-v1; do
  outs=()
  for p in "${PROBES[@]}"; do outs+=("$(probe_out "$p" "$scenario" "")"); done
  if [ "${outs[0]}" = "${outs[1]}" ]; then
    ok "층① $scenario: 두 사본이 같은 판정 (공통 축)"
  else
    no "층① $scenario: 판정이 갈라졌다"
    for i in 0 1; do echo "      ${PROBES[$i]}: $(printf '%s' "${outs[$i]}" | tr '\n' ' ')"; done
  fi
done

# kill switch는 **각자의 변수에만** 반응해야 한다 (의도된 차이 — 파라미터 축).
for i in 0 1; do
  own="$(probe_out "${PROBES[$i]}" safe-v1 "${SWITCHES[$i]}=1")"
  grep -q 'skip_reason: kill_switch' <<< "$own" \
    && ok "층① $(basename "$(dirname "$(dirname "${PROBES[$i]}")")"): 자기 변수에 반응" \
    || no "층① $(basename "$(dirname "$(dirname "${PROBES[$i]}")")"): 자기 변수에 무반응"
  for j in 0 1; do
    [ "$i" = "$j" ] && continue
    other="$(probe_out "${PROBES[$i]}" safe-v1 "${SWITCHES[$j]}=1")"
    grep -q 'codex_available: true' <<< "$other" \
      && ok "층① ${SWITCHES[$j]} 가 ${PROBES[$i]##*/plugins/} 에 무효" \
      || no "층① 이웃 변수 ${SWITCHES[$j]} 가 ${PROBES[$i]##*/plugins/} 에 영향을 준다"
  done
done

# ── mock 자산 사본 ──────────────────────────────────────────────────────────
# 바이트 diff로 재지 않는다 — 헤더 주석 한 줄 차이에 영구 RED가 나고, 그것을
# 예외로 빼는 순간 실제 행동 차이도 함께 빠진다. **같은 인자에 같은 출력을
# 내는가**를 잰다.
#
# 대상은 **두 플러그인에 같은 이름으로 있는 것**의 교집합이다(`comm -12`) —
# 한쪽 고유 mock 은 이름 열거가 아니라 교집합 자체가 대상에서 뺀다 —
# 대조하지 않고, 그 결과 RED도 나지 않는다.
#
# bin-stubs는 `shift; exec "$@"` 스텁이다 — 여기서 태우는 인자는 실행마다 1개뿐이라
# shift 후 "$@"가 비고 exec는 무동작이지만(실측 확인됨), 인자 목록이 늘어나는
# 미래 편집에 대비해 PATH를 시스템 디렉토리로 좁혀 실제 codex 바이너리에 닿을
# 경로를 없앤다 — 이 테스트가 진짜 codex를 호출하는 일은 없어야 한다.
mock_groups="$(comm -12 \
  <(ls "$QG/tests/mocks" 2>/dev/null | sort) \
  <(ls "$SD/tests/mocks" 2>/dev/null | sort))"
n_groups="$(printf '%s\n' "$mock_groups" | grep -c . || true)"
# 바닥은 실측값(2 — `safe-v1` · `bin-stubs`)이다 — 그보다 헐거운 바닥은 그룹 하나가
# 조용히 사라져도(2→1) 못 잡는다. 실측치를 바닥으로 두면 축소는 반드시 RED,
# 확장(그룹이 늘어나는 것)은 여전히 자유롭다.
if [ "$n_groups" -ge 2 ]; then
  ok "mock 교집합 ${n_groups}그룹 도출 (vacuous 아님, 실측 바닥 2 유지)"
else
  no "mock 교집합이 ${n_groups}그룹뿐 — 도출이 실측 바닥(2) 밑으로 줄었다"
fi

while IFS= read -r g; do
  [ -n "$g" ] || continue
  a="$QG/tests/mocks/$g"; b="$SD/tests/mocks/$g"
  if [ -d "$a" ] && [ -d "$b" ]; then
    # 디렉토리형 mock: 안의 실행 파일을 같은 인자로 태워 출력을 대조한다.
    for exe in "$a"/*; do
      [ -f "$exe" ] || continue
      name="$(basename "$exe")"
      [ -f "$b/$name" ] || { no "mock $g/$name: sd 쪽에 없다"; continue; }
      for arg in --version "exec"; do
        oa="$(PATH="/usr/bin:/bin" bash "$exe" "$arg" 2>&1; echo "rc=$?")"
        ob="$(PATH="/usr/bin:/bin" bash "$b/$name" "$arg" 2>&1; echo "rc=$?")"
        [ "$oa" = "$ob" ] \
          && ok "mock $g/$name ($arg): 두 사본이 같은 행동" \
          || { no "mock $g/$name ($arg): 행동이 갈라졌다"; echo "      qg: $oa"; echo "      sd: $ob"; }
      done
    done
  fi
done <<EOF
$mock_groups
EOF
finish
