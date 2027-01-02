#!/usr/bin/env bash
# 리더를 가리키는 진입 안내: 나눈 일의 다음 단계 줄(AC36) · 템플릿의 지휘 절차(AC37) ·
# 에픽 넘김 줄은 리더를 끈 경우에만(AC31) · spec-review 승인 게이트의 로드맵 갈래(AC42 · 결정 K) · 재분해 이력 문면.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_entry_guidance.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
SD="$ROOT/plugins/spec-distill"
FIN="$SD/skills/context-build/references/finishing.md"
TPL="$SD/templates/roadmap-template.md"
EH="$SD/references/epic-handoff.md"
SR="$SD/skills/spec-review/SKILL.md"
RED="$SD/references/redecompose.md"
. "$ROOT/plugins/spec-distill/tests/conducting_corpus.sh"
SHARED='writing-plans 가 권하는 방식이고, 계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다'
MARK='**리더 줄 — 로드맵 PR 이 머지된 뒤**'
DLINE="$(awk -v m="$MARK" '$0==m{f=1;next} f&&NF{print;exit}' "$SD/skills/roadmap-draft/SKILL.md")"
assert_eq "$DLINE" '`/spec-distill:epic-conductor <roadmap-path>`' "AC36: 나눈 일의 다음 단계 줄이 리더 호출 한 줄"
for f in "$FIN" "${FIN%.md}-review.md" "${FIN%.md}-close.md"; do   # 마무리 세 파일
  assert_eq "$(grep -cF '이 로드맵의 지휘 절차대로 진행하라' "$f" || true)" "0" "AC36: 옛 지휘 절차 줄이 없다 (${f##*/})"
done
cond() { awk '$0=="## 지휘 절차"{f=1;next} f&&/^## /{exit} f' "$1"; }
for f in "$TPL"; do
  C="$(cond "$f")"
  assert_contains "$C" '/spec-distill:epic-conductor' "AC37: ${f##*/} 지휘 절차가 리더 호출을 안내한다"
  assert_contains "$C" '머지는 사용자가 승인한다. 실행 방식과 승인을 받는 법은 리더의 지휘 절차를 따른다' "AC37: ${f##*/} 머지는 사용자가 승인하고, 실행 방식과 승인을 받는 법은 지휘 절차를 가리킨다"
  assert_not_contains "$C" "$SHARED" "AC37: ${f##*/} 공유 문장을 옮겨 적지 않는다(양성 짝: 아래 conducting.md 의 한 번)"
  assert_contains "$C" '손으로 따르는 절차' "AC37: ${f##*/} 리더를 끈 경우의 손 절차를 가리킨다"
  assert_eq "$(printf '%s\n' "$C" | grep -cE '^[0-9]+\. ' || true)" "0" "AC37: ${f##*/} 지휘 절차에 옛 번호 걸음이 없다"
  assert_contains "$C" '리더를 부르지 않은 채' "Ruling R35: ${f##*/} 손 절차는 리더를 부르지 않고 따른다"
  assert_not_contains "$C" '리더를 껐으면' "Ruling R35: ${f##*/} 「리더를 끄면 손 절차」 옛 문장이 없다"
done
assert_eq "$(cd_all | grep -cF -- "$SHARED")" "1" "AC37: conducting.md 에 같은 문장이 한 번"
assert_contains "$(sed -n '1,5p' "$EH")" '리더를 껐거나' "AC31: 넘김 줄은 리더를 끈 경우(또는 사용자가 따로 진행할 때)에만"
assert_contains "$(sed -n '1,5p' "$EH")" '자기 brainstorming 입력으로 쓴다' "AC31: 리더는 넘김 줄을 사용자에게 주지 않는다"
assert_eq "$(grep -cF '리더 세션이 붙여 넣는 줄' "$EH" || true)" "0" "넘김 줄 머리말: 재결정 전 표현이 없다"
assert_eq "$(grep -cF '새 세션(`/new`)의 첫 줄로' "$EH" || true)" "0" "넘김 줄 끝 문장: 새 세션을 전제하지 않는다"
RB="$(awk '/^\*\*로드맵 에픽이면 — 둘째 줄은 리더 호출\.\*\*/{f=1} f&&/^- \*\*명령 노출 뒤 조기 진행 금지/{exit} f' "$SR")"
[ -n "$RB" ] && ok "AC42: spec-review 의 로드맵 갈래 문단이 있다" || no "AC42: 로드맵 갈래 문단이 없다"
# Ruling: 이 문단의 「계획 agent 의 입력」 · 「명령 두 줄을」 · 「이 갈래는 · 경우다」 을 다른 테스트가 물지 않는다
for lit in '`roadmap:` 줄이 있으면' '`/spec-distill:epic-conductor <roadmap 절대경로>`' '그 줄은 계획 agent 의 입력이라 리더가 넘기고 리더 없이 이 세션에서 이어 갈 때만 친다는 것을 알린다' '`roadmap:` 줄이 없으면 위 줄 그대로다' '이 갈래는 리더 세션 없이 이 리뷰를 부른 경우다' \
           '「승인 — 계획 담당자에게」 · 「수정 필요」 · 「멈춤」' '「수정 필요」 는 위 「수정 필요」 의 후속 갈래 그대로이고, 「멈춤」 은 상태를 보존하고 끝낸다' \
           '같은 턴에 리더 세션이 계획 agent 를 보낸다' '이 갈래는 명령 두 줄을 노출하지 않고 여기서 턴을 끝내지도 않는다'; do
  assert_contains "$RB" "$lit" "AC42 · 리더 수리 1: $lit"
done
# 리더 세션이 돌린 리뷰 문단은 지운 압축 꼴(넷 · ①/② · ③ · ④)을 가리키지 않는다 — 양성 짝: 위 「「수정 필요」 의 후속 갈래」 단언.
for lit in '「수정 필요」 는 ③ 의 후속 갈래 그대로이고, 「멈춤」 은 ④ 다' '위 넷 대신' '두 갈래(①/②)' '아래 정지 요건은 ①/② 의 것이다'; do
  assert_not_contains "$RB" "$lit" "리더 수리 1: 옛 번호 가리킴이 없다 — $lit"
done
for lit in '위 「승인 — 이어서 리더」 의 이어 가는 게이트 대신' '아래 정지 요건은 기타 칸 「`/new` 후」 의 것이다'; do
  assert_contains "$RB" "$lit" "리더 수리 1: 선택지 이름으로 가리킨다 — $lit"
done
# 리더 수리 1 — 리더 세션이 돌린 리뷰의 승인: 미커밋 확인 → 승인 줄과 커밋 → 기계 상태 저장 → 같은 턴에 계획 agent
gate_order() {  # gate_order <글> — 넷이 이 순서면 yes
  PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = sys.argv[1]
s = t.find("**리더 세션이 돌린 리뷰면 — 승인 질문 하나.**")
ks = ["`### 미커밋 확인`", "승인 줄 기록", "기계 상태 저장", "같은 턴에 리더 세션이 계획 agent 를 보낸다"]
ix = [t.find(k, s) for k in ks]
print("yes" if s >= 0 and min(ix) >= 0 and ix == sorted(ix) else "no")' "$1"
}
assert_eq "$(gate_order "$RB")" "yes" "리더 수리 1: 승인 갈래는 미커밋 확인 → 승인 줄 · 커밋 → 저장 → 같은 턴 계획 agent 차례"
assert_eq "$(gate_order '**리더 세션이 돌린 리뷰면 — 승인 질문 하나.** 같은 턴에 리더 세션이 계획 agent 를 보낸다. `### 미커밋 확인` 승인 줄 기록 기계 상태 저장')" "no" "양성 대조: 계획 agent 를 먼저 보내면 no"
for old in '①/② 를 골라도 정리만 한다' '계획 agent 는 이 턴에 띄우지 않는다'; do
  assert_not_contains "$RB" "$old" "리더 수리 1: 옛 문장 「${old}」 이 없다(양성 짝: 위 승인 질문 하나 문장)"
done
assert_contains "$(awk '/^## 5\. 적용/{f=1;next} f&&/^## /{exit} f' "$RED")" '고른 라벨을 글자 그대로' "재분해 5: 라벨만 고른 답의 --approval"
assert_contains "$(awk '/^## 5\. 적용/{f=1;next} f&&/^## /{exit} f' "$RED")" '「순서만」' "재분해 5: 순서만 바뀐 경우"
# 손 절차로 가는 두 길 — 차례(conducting.md)의 끝 절과 로드맵 틀의 안내 줄이 모두 conducting-manual.md 를 가리킨다
TOC_MD="$SD/references/conducting.md"
LASTH="$(grep -E '^## ' "$TOC_MD" | tail -n 1)"
assert_eq "$LASTH" '## 손으로 따르는 절차' "안내 줄 대상: 차례의 마지막 절이 「손으로 따르는 절차」"
assert_contains "$(awk '$0=="## 손으로 따르는 절차"{f=1;next} f&&/^## /{exit} f' "$TOC_MD")" 'conducting-manual.md' "안내 줄 대상: 그 절이 conducting-manual.md 를 가리킨다"
assert_contains "$(cat "$TPL")" '`references/conducting-manual.md` 「손으로 따르는 절차」' "안내 줄 대상: 로드맵 틀의 안내 줄이 손 절차 파일과 그 절을 이름으로 부른다"
assert_eq "$(grep -cxF '## 손으로 따르는 절차' "$SD/references/conducting-manual.md")" "1" "안내 줄 대상: 손 절차 파일에 그 절이 있다"
finish
