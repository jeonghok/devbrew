#!/usr/bin/env bash
# T2-5 / AC19-AC21: SKILL.md prose must surface the codex skip_reason
# enum with correct visibility policy (2 visible + 2 silent).

set -euo pipefail
cd "$(dirname "$0")/../../.." || exit 1   # 어디서 불러도 레포 루트에서 돈다
BODY="plugins/quality-gates/skills/quality-pipeline/SKILL.md"
. "plugins/quality-gates/tests/lib/reconstruct-skill.sh"
SKILL="$(reconstruct_skill_md "$BODY")" || { echo "FAIL: 본문과 단계 파일을 되붙이지 못했다 — 아래 확인이 공허하다"; exit 1; }
MOVED_TEXT="$(moved_text)" || { echo "FAIL: 펜스에서 옮긴 스크립트를 읽지 못했다 — 아래 확인이 공허하다"; exit 1; }
trap 'rm -f "$SKILL"' EXIT
fail=0

# AC19 — visible 사유는 각각 최소 1회 등장한다.
# visible 2종(not_installed · auth_missing)은 사용자가 조치할 수 있는 사유다.
# silent 2종(kill_switch · inside_codex_sandbox)은
# 사용자 조치 대상이 아니라 아래 AC20이 별도로 다룬다.
visible_patterns=(
  "Codex CLI not installed"
  "auth missing"
)
for p in "${visible_patterns[@]}"; do
  if grep -Eq "$p" "$SKILL"; then
    echo "PASS visible: $p"
  else
    echo "FAIL AC19 visible message missing: $p"
    fail=1
  fi
done

# AC20 — 2 silent reasons MUST NOT appear as a stderr-emit pattern
# (i.e., they appear in the policy table as structural references, but no
# "[quality-gates] ... <reason>" or "Codex skipped: ... <reason>" actionable message)
silent_reasons=(kill_switch inside_codex_sandbox)
shows_reason() { grep -Eq "\[quality-gates\].*$1|Codex skipped.*$1"; }   # shows_reason <사유> — 표준 입력에서 찾는다
for r in "${silent_reasons[@]}"; do
  for planted in "Codex skipped: running in ${r}" "[quality-gates] not running codex: ${r}"; do
    if shows_reason "$r" <<< "$planted"; then
      echo "PASS planted: $planted"
    else
      echo "FAIL AC20 planted message not caught: $planted"
      fail=1
    fi
  done
  if shows_reason "$r" < "$SKILL" || shows_reason "$r" <<< "$MOVED_TEXT"; then
    echo "FAIL AC20 silent reason has visible message: $r"
    fail=1
  else
    echo "PASS silent: $r"
  fi
done

# AC21 — the visibility policy section header exists (compounding anchor)
if grep -q "Codex skip 안내" "$SKILL"; then
  echo "PASS AC21: visibility-policy section header present"
else
  echo "FAIL AC21: visibility-policy section header missing"
  fail=1
fi

[[ "$fail" -eq 0 ]] || exit 1
echo ""
echo "AC19/AC20/AC21: PASS"
