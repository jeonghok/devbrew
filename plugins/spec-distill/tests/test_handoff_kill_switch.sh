#!/usr/bin/env bash
# AC6 — design 자리는 **집행하지 못하는 kill switch 를 이름 대지 않는다.**
#
# `DEVBREW_SPEC_DISTILL_SKIP_HANDOFF_CHECK` 를 읽는 곳이 없다 — 이름만 적혀 있으면 사용자는 꺼진 줄 안다.
# 훑는 자리: 진입 skill · 문서 리뷰 프로필 · 공용 엔진 · `README.md`.
set -u -o pipefail

REPO_ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$REPO_ROOT/plugins/spec-distill"
SWITCH='DEVBREW_SPEC_DISTILL_SKIP_HANDOFF_CHECK'

. "$(cd "$(dirname "$0")/../../.." && pwd)/shared/tests/assert.sh"

CORPUS=()
while IFS= read -r f; do
  [ -n "$f" ] && CORPUS+=("$f")
done < <(find "$SD/skills/spec-review" "$SD/references/docreview-profiles" \
              "$REPO_ROOT/shared/docreview" -type f 2>/dev/null | sort)
CORPUS+=("$SD/README.md")

# 양의 짝 ③ — README.md 가 코퍼스 원소로 실재하고 읽을 수 있다.
# 실측(mutation): README.md 를 옮기거나 이름을 바꿔도 배열 리터럴 "$SD/README.md" 는
# 문자열이라 그대로 남고, 아래 `grep -lF` 는 대상 부재를 `2>/dev/null` 로 삼킨다 — 그러면
# 양의 짝 ①(개수 ≥4)·②(살아있는 스위치 두 건)는 나머지 파일들만으로도 만족돼 본 판정이
# README 없이도 조용히 GREEN 을 낸다. 그래서 이 자리를 **파일시스템**에서 직접 확인한다
# (배열 원소 존재 자체가 아니라 그 경로에 실제 파일이 있는지).
if [ -f "$SD/README.md" ]; then
  ok "AC6: README.md 가 코퍼스 경로에 실재한다 (양의 짝 — path drift 감지)"
else
  no "AC6: README.md 가 코퍼스 경로에 없다(path drift) — 아래 부재 판정이 README 없이도 통과할 수 있다"
fi

# 양의 짝 ① — 코퍼스가 비어 있지 않다. 부재 락은 코퍼스가 0 이면 통째로 공허하다.
if [ "${#CORPUS[@]}" -ge 4 ]; then
  ok "AC6: design 자리 표면 ${#CORPUS[@]}개 수집 (부재 판정이 공허하지 않다)"
else
  no "AC6: 코퍼스가 ${#CORPUS[@]}개뿐 — 아래 부재 판정이 공허하다 (find 필터 파손)"
  finish; exit
fi

# 양의 짝 ② — 그 코퍼스를 실제로 **읽었다**. 집행되는 스위치 둘이 거기 있어야 한다.
# 이것이 없으면 코퍼스를 통째로 빈 파일로 바꿔도 아래 부재 판정이 통과한다.
for live in 'DEVBREW_SPEC_DISTILL_DISABLE_CODEX' 'DEVBREW_SPEC_DISTILL_DISABLE_WEB'; do
  if grep -qlF "$live" "${CORPUS[@]}" >/dev/null 2>&1; then
    ok "AC6: 집행되는 스위치 '$live' 가 코퍼스에서 읽힌다 (양의 짝)"
  else
    no "AC6: 집행되는 스위치 '$live' 를 코퍼스에서 못 찾았다 — 코퍼스를 실제로 읽고 있는지 의심"
  fi
done

# 본 판정 — 집행 지점이 없는 스위치 이름이 이 표면에 없다.
HITS="$(grep -lF "$SWITCH" "${CORPUS[@]}" 2>/dev/null || true)"
if [ -z "$HITS" ]; then
  ok "AC6: '$SWITCH' 가 design 자리 표면에 없다 (집행 지점 0 — 이름만 남기지 않는다)"
else
  no "AC6: '$SWITCH' 가 아직 이름 대어진다 — 집행 지점이 없는데 껐다고 믿게 만든다:$(printf '\n  - %s' $HITS)"
fi
finish
