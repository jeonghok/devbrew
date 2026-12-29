#!/usr/bin/env bash
# B1 — reviewing-brief SKILL 이 배포 단위 밖 경로(감사 폴더)를 읽지 않고, 그 폴더가 리포에 되살아나지 않았다.
# 부재만 보는 단언은 대상을 통째로 지워도 통과하므로 (3) 이 같은 파일의 글을 먼저 문다.
set -u
SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd -- "$SCRIPT_DIR/../../.." && pwd)"
. "$REPO_ROOT/shared/tests/assert.sh"

# (3) 양성 증인 — 그 절이 사라졌어도 brief finding 의 hard gate 서술은 남아 있다. 부재
# 단언보다 먼저 둔다 — 설정이 통째로 무너져도(예: SKILL 파일이 비어버려도) 부재
# 단언은 공허하게 통과하지만, 이 증인은 그때 함께 RED가 되어 조용한 통과를 막는다.
SKILL="$REPO_ROOT/plugins/spec-distill/skills/reviewing-brief/SKILL.md"
grep -qF 'finding 은 hard gate 다' "$SKILL" \
  && ok "brief finding 이 여전히 hard gate 로 서술된다 (층 1·2 둘 다 — 차단력 유지)" \
  || no "hard gate 서술이 사라졌다 — 완화가 아니라 유지여야 한다"

# (4) 부재 — SKILL 본문이 실행 시점에 배포 단위 밖 경로를 읽지 않는다.
grep -qF 'docs/audits/' "$SKILL" \
  && no "reviewing-brief SKILL 이 여전히 docs/audits/ 경로를 참조한다 (N3 위반)" \
  || ok "reviewing-brief SKILL 에 배포 단위 밖 경로 참조 없음"

# (5) 감사 폴더는 리포에 없다 — 작업 트리의 존재를 잰다(추적 여부와 무관). 폴더가 되살아나면
#     (다른 브랜치 병합 · 옛 캐시의 재기록) 여기서 RED 다.
{ [ ! -e "$REPO_ROOT/docs/audits" ] && [ ! -e "$REPO_ROOT/docs/archive/audits" ]; } \
  && ok "감사 폴더 docs/audits · docs/archive/audits 가 작업 트리에 없다" \
  || no "감사 폴더가 되살아났다 — docs/audits 또는 docs/archive/audits 가 작업 트리에 있다"
finish
