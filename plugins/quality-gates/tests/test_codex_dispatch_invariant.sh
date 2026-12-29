#!/usr/bin/env bash
# AC2 — 다른 모델의 각도(codex)는 쓸 수 있으면 리뷰 범위와 상관없이 부르고, 없으면 알리기만 하고 계속 간다.
# SKILL.md 의 글을 잰다 — 모델이 실제로 부르는지는 여기서 재지 않는다.
set -u
cd "$(dirname "$0")/../../.." || exit 1   # 어디서 불러도 레포 루트에서 돈다
. shared/tests/assert.sh

REPO_ROOT="$(git rev-parse --show-toplevel)"
SKILL_REAL="$REPO_ROOT/plugins/quality-gates/skills/quality-pipeline/SKILL.md"

# case 5(c5_bad) 는 pre-2.13.0 codex_manifest 폴백 산문이 "스킬 어디에도" 없다는 전량
# 불변식이다 — 단계 파일에서 그 산문이 되살아나도 잡도록, 단계 파일을 본문의 Read 줄
# 자리에 끼워 되붙인 글 위에서 돈다.
# case 1-4의 윈도우 검사는 전부 다른 전제 각도(codex) 섹션만 앵커하므로 영향받지 않는다.
# 재구성 실패는 조용히 원본으로 폴백하지 않고 FAIL 한다.
. "$REPO_ROOT/plugins/quality-gates/tests/lib/reconstruct-skill.sh"
if ! SKILL="$(reconstruct_skill_md "$SKILL_REAL")"; then
  echo "FAIL: SKILL.md 와 단계 파일 되붙이기 실패 ($SKILL_REAL)"
  exit 1
fi
trap 'rm -f "$SKILL"' EXIT
MOVED_TEXT="$(moved_text)" || { echo "FAIL: 펜스에서 옮긴 스크립트를 읽지 못했다 — 아래 확인이 공허하다"; exit 1; }

# 1. 다른 전제 각도(codex) prose present (body-unique anchor).
if grep -qF '다른 전제 각도 — codex (사용 가능하면 부른다' "$SKILL"; then
  ok "1: 다른 전제 각도(codex) anchor present"
else
  no "1: SKILL missing 다른 전제 각도(codex) anchor"
fi

# 2. codex is scope-independent (dispatched regardless of scope when available).
#    Anchor the 'regardless of scope' claim within the codex-angle window (codex
#    anchor → next '**추가 리뷰어' or '## ' heading) so it can't be satisfied by the
#    security-angle line.
tb_start=$(awk '/다른 전제 각도 — codex \(사용 가능하면 부른다/{print NR; exit}' "$SKILL")
tb_end=$(awk -v s="$tb_start" 'NR>s && (/\*\*추가 리뷰어/ || /^## /){print NR; exit}' "$SKILL")
if [[ -n "$tb_start" && -n "$tb_end" ]] && awk -v s="$tb_start" -v e="$tb_end" 'NR>=s && NR<e' "$SKILL" | grep -qF 'regardless of scope'; then
  ok "2: codex dispatch is scope-independent (in codex-angle window $tb_start..$tb_end)"
else
  no "2: codex-angle window lacks a scope-independence claim (s=$tb_start e=$tb_end)"
fi

# 3. codex 는 스크립트로 띄우고, 띄운 창을 닫는 자리도 있다. 닫기는 끝까지 간 실행의 부름(`--now` 없음)으로 잰다 — 멈출 때의 정리의 `close --now` 로 채워지지 않는다.
for verb in "start --commit" "wait --run-dir" "close --run-dir"; do
  if grep -F "codex_review.py\" $verb " "$SKILL" | grep -qvF -- '--now'; then
    ok "3: codex_review.py $verb 를 부른다"
  else
    no "3: SKILL 에 codex_review.py $verb 호출이 없다"
  fi
done

# 4. Floor dispatch blocks thread project_dir.
# The re-critic (code-recritic, Step 3.5) is not in this loop: it
# carries project_dir as a `<project_dir>` slot, not a `project_dir:` field —
# shared/tests/test_agent_input_slots.sh measures that delivery.
c4_bad=0
for name in security-reviewer; do
  awk -v name="quality-gates:$name" '
    $0 ~ name { found=NR }
    found && NR <= found+12 && /project_dir:/ { ok=1; exit }
    END { exit !ok }
  ' "$SKILL" || { c4_bad=1; no "4: floor dispatch block for $name lacks project_dir within 12 lines"; }
done
[ "$c4_bad" -eq 0 ] && ok "4: floor dispatch block (security-reviewer) threads project_dir"

# 5. Negative: the removed pre-2.13.0 fallback structure must be GONE.
c5_bad=0
for stale in 'codex_manifest.codex_available == false' 'codex_manifest.codex_available == true'; do
  if grep -qF "$stale" "$SKILL" || grep -qF "$stale" <<< "$MOVED_TEXT"; then
    c5_bad=1
    no "5: stale pre-2.13.0 codex_manifest prose still present — '$stale'"
  fi
done
[ "$c5_bad" -eq 0 ] && ok "5: stale codex_manifest fallback prose absent (scope-driven rewrite)"

# 6. codex 를 못 쓰면 빼고 계속 간다 — SKILL 이 그 degrade 경로를 적는다.
if grep -qE 'If codex is unavailable, continue without it' "$SKILL"; then
  ok "6: codex-unavailable degrade path documented"
else
  no "6: SKILL missing the codex-unavailable degrade path"
fi

finish
