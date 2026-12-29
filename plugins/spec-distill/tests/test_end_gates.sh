#!/usr/bin/env bash
# guards: plugins/spec-distill/references/proceed-gate.md plugins/spec-distill/skills/context-build/references/finishing.md plugins/spec-distill/skills/context-build/references/finishing-review.md plugins/spec-distill/skills/context-build/references/finishing-close.md plugins/spec-distill/skills/context-build/references/research.md plugins/spec-distill/skills/context-build/references/state-file.md plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/templates/interview-brief-template.md plugins/spec-distill/skills/context-build/SKILL.md plugins/spec-distill/references/epic-handoff.md plugins/spec-distill/references/brief-handoff.md plugins/spec-distill/references/trivia-escape.md plugins/spec-distill/agents/steelman-builder.md plugins/spec-distill/skills/context-build/references/steelman.md plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/scripts/roadmap_render.py plugins/spec-distill/scripts/roadmap_model.py shared/settings/roadmap_model.py
#
# 끝 게이트: 정본의 둘째 질문(선택) · 인터뷰 끝 이름 표 · 다른 다음 단계의 줄.
# 정적 락이다 — 모델이 이 문면을 실제로 따르는지는 재지 못한다.
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
SD="$ROOT/plugins/spec-distill"
if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/references/proceed-gate.md"
  echo "plugins/spec-distill/skills/context-build/references/finishing.md"
  echo "plugins/spec-distill/skills/context-build/references/finishing-review.md"
  echo "plugins/spec-distill/skills/context-build/references/finishing-close.md"
  echo "plugins/spec-distill/skills/context-build/references/research.md"
  echo "plugins/spec-distill/skills/context-build/references/state-file.md"
  echo "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
  echo "plugins/spec-distill/skills/spec-review/SKILL.md"
  echo "plugins/spec-distill/templates/interview-brief-template.md"
  echo "plugins/spec-distill/skills/context-build/SKILL.md"
  echo "plugins/spec-distill/references/epic-handoff.md"
  echo "plugins/spec-distill/references/brief-handoff.md"
  echo "plugins/spec-distill/references/trivia-escape.md"
  echo "plugins/spec-distill/agents/steelman-builder.md"
  echo "plugins/spec-distill/skills/context-build/references/steelman.md"
  echo "plugins/spec-distill/skills/intent-sync/SKILL.md"
  echo "plugins/spec-distill/scripts/roadmap_render.py"
  echo "plugins/spec-distill/scripts/roadmap_model.py"
  echo "shared/settings/roadmap_model.py"   # 위 링크의 정본 — 링크를 읽으면 이 파일을 읽는다
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
flat() { tr '\n' ' ' < "$1" | tr -s ' '; }
win() { awk -v a="$2" -v b="$3" '$0 ~ a {f=1; print; next} f && $0 ~ b {f=0} f' "$1" | tr '\n' ' ' | tr -s ' '; }
PG="$SD/references/proceed-gate.md"; FIN="$SD/skills/context-build/references/finishing.md"; RDS="$SD/skills/roadmap-draft/SKILL.md"
FIN_R="$SD/skills/context-build/references/finishing-review.md"; FIN_C="$SD/skills/context-build/references/finishing-close.md"   # Step A.5~B-2 · codex 창 닫기~B-4
# AC17(정본) — Step B 안에 있다(다음 단계 명령 절 앞)
STEPB="$(win "$PG" '^## Step B' '^## ')"
[ -n "$STEPB" ] && ok "AC17(양성 대조): 정본 Step B 를 떴다" || no "AC17: 정본 Step B 부재"
for lit in '**둘째 질문(선택) — 다음 단계 갈래.**' \
           '첫 질문의 선택지 셋은 그대로다' '이름과 설명이 특정 단계를 가리키지 않는다' \
           '제안이 없으면 둘째 질문도 없다' '`## 다음 단계 명령` 규칙 3 대로' '「이어서 다음 단계로」'; do
  assert_contains "$STEPB" "$lit" "AC17(정본): «${lit}»"
done
B2="$(win "$FIN_R" '^#### B-2' '^#### ')"; B3="$(win "$FIN_C" '^#### B-3' '^#### ')"
[ -n "$B2" ] && [ -n "$B3" ] && ok "양성 대조: B-2 · B-3 를 떴다" || no "B-2 · B-3 부재"
# AC5 — 분해된 일의 이름 · 하나짜리 이름: 첫 이름이 「확정하고 이어서 …」 하나다
assert_contains "$B2" '| 하나짜리 brief · 둘째 질문 없음 · `leader-usable: YES` | 확정하고 이어서 리더 — 로드맵 PR 머지까지 |' "AC5: 하나짜리 brief · 둘째 질문 없음 행의 이름 — 리더로 넘길 수 있는 레포"
assert_contains "$B2" '| 하나짜리 brief · 둘째 질문 없음 · `YES` 가 아님 | 확정하고 이어서 brainstorming |' "AC5: 하나짜리 brief · 둘째 질문 없음 행의 이름 — 리더로 넘길 수 없는 레포"
assert_not_contains "$B2" '확정하고 /compact 후 brainstorming' "AC5: 옛 「확정하고 /compact 후 brainstorming」 이름이 없다(양성 짝: 위 단언)"
assert_not_contains "$B2" '확정하고 /new 후 brainstorming' "AC5: 옛 「확정하고 /new 후 brainstorming」 이름이 없다 — 「/new 후」 는 기타 칸이다(양성 짝: 위 단언)"
assert_contains "$B2" '**나눈 일 — 이어 가는 게이트(선택지 셋).**' "AC5: 나눈 일은 이어 가는 게이트 문단으로 묻는다"
assert_contains "$B2" '「확정하고 이어서 로드맵 잡기」' "AC5: 나눈 일의 첫 선택지는 확정하고 이어서 로드맵 잡기"
assert_not_contains "$B2" '확정하고 /compact 후 로드맵 잡기로' "AC5: 옛 「확정하고 /compact 후 로드맵 잡기로」 이름이 없다(양성 짝: 위 단언)"
assert_not_contains "$B2" '후 리더로' "AC5: 이름 표에 옛 「리더로」 이름이 없다(양성 짝: 위 단언)"
# AC23 — 둘째 질문이 있으면 단계 안 가리키는 이름 · 정본을 가리킴 · 제안 없으면 없음 · 분해된 일엔 없음
assert_contains "$B2" '| 하나짜리 brief · 둘째 질문 있음 | 확정하고 이어서 다음 단계로 |' "AC23: 둘째 질문이 있으면 단계를 가리키지 않는 이름"
assert_not_contains "$B2" '확정하고 /compact 후 다음 단계로' "AC23: 옛 「확정하고 /compact 후 다음 단계로」 이름이 없다(양성 짝: 위 단언)"
assert_not_contains "$B2" '확정하고 /new 후 다음 단계로' "AC23: 옛 「확정하고 /new 후 다음 단계로」 이름이 없다(양성 짝: 위 단언)"
for lit in '갈래가 어느 경우든 셋이고' \
           '`${CLAUDE_PLUGIN_ROOT}/references/proceed-gate.md` 의 「둘째 질문(선택)」 대로' \
           '판결이 `YES` 면 「리더 — 기본 설계 흐름으로」' '아니면 「brainstorming」' \
           '제안이 없으면 둘째 질문도 없다' '분해된 일에는 둘째 질문을 두지 않는다'; do
  assert_contains "$B2" "$lit" "AC23: B-2 «${lit}»"
done
para() { awk -v m="$2" 'index($0,m)==1{print}' "$1"; }
NEWP="$(para "$FIN_C" '**다른 다음 단계의 줄 — 둘째 질문에서 제안을 골랐을 때.**')"
SAMEP="$(para "$FIN_C" '**이름이 바뀌어도 절차는 같다.**')"
[ -n "$NEWP" ] && [ -n "$SAMEP" ] && ok "양성 대조: B-3 의 「다른 다음 단계의 줄」 · 「이름이 바뀌어도 절차는 같다」 문단을 떴다" || no "B-3 새 문단 부재"
assert_contains "$B3" '**다른 다음 단계의 줄 — 둘째 질문에서 제안을 골랐을 때.**' "AC23: B-3 안에 있다"
assert_contains "$B3" '**이름이 바뀌어도 절차는 같다.**' "AC23: B-3 안에 있다(절차 문단)"
for lit in '`@<brief-path>` 를 원소로' '줄에는 공통 지시를 글자로 싣지 않고' \
           'brief-handoff.md 의 ## 공통 지시 절을 읽고 그 지시를 따른다' \
           '`next_phase:` 를 고른 skill 의 완전명으로 바꾼다' '인용 줄로 두지 않는다'; do
  assert_contains "$NEWP" "$lit" "AC23: 「다른 다음 단계의 줄」 문단 «${lit}»"
done
# F4 AC3 — 공통 지시 네 문장은 지시 파일의 `## 공통 지시` 절에 산다 — 앞의 세 문장은 `test_review_handoff_order.sh` F4 AC3 가 글자까지 보고(아래 부재 단언의 짝), 넷째는 첫 구절과 개수로 본다
BHF="$SD/references/brief-handoff.md"
bhsec() { awk -v h="## $1" '$0==h{f=1;next} f&&/^## /{exit} f' "$BHF" | tr '\n' ' ' | tr -s ' '; }
BSS="$(bhsec 'brainstorming 지시')"
[ -n "$BSS" ] && ok "F4(양성 대조): 지시 파일의 brainstorming 지시 절을 떴다" || no "지시 파일의 brainstorming 지시 절 부재 — 원칙 문장 · 묻는 구절 단언이 공허하다"
for lit in 'confirmed 항목은 근거 있으면 보고 후 재결정 가능, 임의 변경은 금지.' \
           '§3 열린 질문 · §4 조사 · §5 위험을 번호째 입력으로 읽는다' \
           'brief 의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다.'; do
  assert_not_contains "$NEWP" "$lit" "F4 AC3: 「다른 다음 단계의 줄」 문단에는 글자로 없다 «${lit}»"
done
assert_contains "$SAMEP" '「같은 턴에서 호출하지 말 것」은 기타 칸 「/new 후」 에만 선다' "AC8: 같은 턴 금지는 기타 칸 「/new 후」 에만 선다"
# AC5 — 「이어서」 는 커밋 펜스 뒤 같은 턴에 부르고, 미커밋이면 부르지 않는다 — git 저장소가 아닐 때만 부른다(2026-12-15 설계 AC5, #401)
assert_contains "$B3" '→ 아래 커밋 펜스(`context-commit` — 세 파일) → 같은 턴에' "AC5: 「이어서」 는 커밋 펜스 뒤 같은 턴에 간다"
assert_contains "$(cat "$FIN_C")" '커밋하지 않은 갈래에서 다음 단계를 부를지는 B-3 의 각 불릿이 정한다.' "qg 8차: 다음 단계를 부를지는 B-3 의 불릿이 정한다고 가리킨다"
assert_contains "$B3" '부르는 것은 펜스가 「brief · audit · 상태 파일을 커밋했다」 줄이나 「커밋하지 않았다 — git 저장소가 아니다」 줄을 냈을 때뿐이다' "AC5 · 2차 A: 부르는 경우만 적는다 — 커밋한 줄과 git 저장소 아님 줄뿐"
assert_contains "$B3" '그 밖의 결과는 모두 부르지 않는다 — 위 「커밋하지 못했을 때」 대로 한다' "AC5 · 2차 A: 그 밖의 결과는 모두 부르지 않는다(위 단언의 짝)"
# 커밋하지 못했을 때 할 일은 갈래들이 함께 가리키는 문단 하나다 — 문단 전체를 등호로 물고, 갈래마다 그 문단을 가리키는지 따로 본다.
NOCOMMIT="$(grep -F '**커밋하지 못했을 때.**' "$FIN_C")"
assert_eq "$NOCOMMIT" '**커밋하지 못했을 때.** 커밋 펜스가 「커밋 입력 부재」 줄을 냈으면 `BRIEF` 를 Step A.5 의 PAYLOAD 절대경로로 다시 채워 펜스를 다시 돈 뒤 그 결과로 정한다. 그 밖이면 사유 · 손으로 커밋할 파일 목록 · 넘기는 줄 · 위치를 보이고, 브랜치에서 커밋한 뒤 그 줄을 입력하라고 알린다. 언제 이 문단대로 하는지, 다음 skill 을 부르는지, 넘기는 줄이 무엇인지는 아래 갈래가 정한다.' "AC5 · 2차 B: 커밋하지 못했을 때의 문단이 하나이고 기대 글자와 같다(입력 부재는 다시 돈다)"
# 진단용 — 잠금은 아래 불릿 전문 핀(B3_OPT1_WANT)이다. 위 부분 문자열과 아래 낱말 개수는 핀이 어긋날 때 어느 자리가
# 바뀌었는지 짚는다: brainstorming 선택지 불릿 안에 「턴을 끝낸다」 는 미커밋 갈래 · 찾지 못함 · 거부 갈래 두 번이다.
B3_OPT1="$(awk 'index($0,"- **확정하고 이어서 brainstorming**")==1{f=1;print;next} f&&/^- \*\*/{exit} f' "$FIN_C" | tr '\n' ' ' | tr -s ' ')"
assert_contains "$B3_OPT1" '부르지 않은 채 설명만 하고 끝내면 polite stop 이다.' "AC5(양성 대조): brainstorming 선택지 불릿을 끝까지 떴다"
assert_eq "$(printf '%s' "$B3_OPT1" | grep -oF '턴을 끝낸다' | wc -l | tr -d ' ')" "2" "AC5: brainstorming 선택지 불릿의 「턴을 끝낸다」 는 미커밋 갈래 · 찾지 못함 · 거부 갈래 두 번이다"
assert_contains "$B3_OPT1" 'Skill 도구가 그 skill 을 찾지 못하거나 거부하면 부르지 않고 사유 · 다음 단계 줄 · 위치를 보이고 턴을 끝낸다.' "AC5: 찾지 못함 · 거부 갈래(위 횟수의 짝)"
# AC5 — 불릿 전문 핀(잠금): 불릿 전체를 기대 글자와 등호로 대조한다. 낱말 개수만으로는 뜻을 뒤집는 문장(예: 미커밋이어도 부른다를
# 덧붙임)을 못 잡는다 — 이 불릿을 고치면 여기 기대 글자도 함께 고친다.
B3_OPT1_WANT="$(printf '%s\n' '- **확정하고 이어서 brainstorming**: 확정 후보를 `status: confirmed`로 반영 → brief 재저장 →' '  `check_brief.py gate` 재실행(통과 확인) → 아래 커밋 펜스(`context-commit` — 세 파일) → 같은 턴에 위 다음 단계 줄(둘째 질문에서 제안을 골랐으면 「다른 다음 단계의 줄」)을' '  따른다 — 이 세션에서 brief 를 읽고 Skill 도구로 `superpowers:brainstorming`(또는 고른 skill)을 부른 뒤 운반 문장의 지시(`brief-handoff.md` 의 절을 읽고 따른다)를 따른다.' '  부르는 것은 펜스가 「brief · audit · 상태 파일을 커밋했다」 줄이나 「커밋하지 않았다 — git 저장소가 아니다」 줄을 냈을 때뿐이다 — 뒤 줄이면 커밋하지 않았다는 것과 그 사유를 알린 채 부른다(다음 단계도 커밋할 곳이 없다).' '  그 밖의 결과는 모두 부르지 않는다 — 위 「커밋하지 못했을 때」 대로 한다(넘기는 줄은 다음 단계 줄). 「커밋 입력 부재」 로 펜스를 다시 돌았으면 그 결과로 다시 정하고, 그 밖이면 턴을 끝낸다.' '  Skill 도구가 그 skill 을 찾지 못하거나 거부하면 부르지 않고 사유 · 다음 단계 줄 · 위치를 보이고 턴을 끝낸다.' '  부르지 않은 채 설명만 하고 끝내면 polite stop 이다.' | tr '\n' ' ' | tr -s ' ')"
assert_eq "$B3_OPT1" "$B3_OPT1_WANT" "AC5: brainstorming 선택지 불릿이 기대 글자와 같다(미커밋이면 부르지 않는다 — 뒤집는 문장이 끼면 실패)"
POLITE="$(awk 'index($0,"- **polite stop 금지**")==1{f=1;print;next} f&&/^- \*\*/{exit} f' "$FIN_C" | tr '\n' ' ' | tr -s ' ')"
assert_contains "$POLITE" '부르지 않고 설명만 하고 끝내도 polite stop 이다' "AC5(양성 대조): 「polite stop 금지」 불릿을 떴다"
assert_contains "$POLITE" '커밋하지 못해 부르지 않고 턴을 끝내는 B-3 의 갈래는 polite stop 이 아니다' "AC5: 미커밋으로 멈추는 갈래는 polite stop 이 아니라고 그 불릿이 밝힌다"
B3_SPLIT_OTHER="$(awk 'index($0,"- **나눈 일 — 기타 칸**")==1{f=1;print;next} f&&/^- \*\*|^\*\*|^$/{exit} f' "$FIN_C" | tr '\n' ' ' | tr -s ' ')"
assert_contains "$B3_SPLIT_OTHER" '「여기서 계속」 은 「나눈 일 ①」 로 읽는다.' "Review Focus 1(양성 대조): 「나눈 일 — 기타 칸」 불릿을 떴다"
assert_contains "$B3_SPLIT_OTHER" '맥락 압축을 뜻하는 말은 불분명한 말로 보고 다시 묻는다.' "Review Focus 1: 「나눈 일 — 기타 칸」 도 맥락 압축을 뜻하는 말은 다시 묻는다(하나짜리 일의 기타 칸과 같다)"
assert_contains "$B3_SPLIT_OTHER" '펜스가 「brief · audit · 상태 파일을 커밋했다」 줄 밖의 결과를 냈으면 위 「커밋하지 못했을 때」 대로 한다(넘기는 줄은 두 줄).' "2차 B: 나눈 일 「/new 후」 도 미커밋이면 두 줄과 함께 커밋 안내를 낸다"
assert_contains "$B3" '**하나짜리 일 — 기타 칸 「/new 후」**' "AC8: 기타 칸 「/new 후」 가 B-3 에 남는다"
B3_SINGLE_OTHER="$(awk 'index($0,"- **하나짜리 일 — 기타 칸 「/new 후」**")==1{f=1;print;next} f&&/^- \*\*|^\*\*|^$/{exit} f' "$FIN_C" | tr '\n' ' ' | tr -s ' ')"
assert_contains "$B3_SINGLE_OTHER" '「여기서 계속」 은 「확정하고 이어서 …」 로 읽고,' "Review Focus 1(양성 대조): 「하나짜리 일 — 기타 칸」 불릿을 끝까지 떴다"
assert_contains "$B3_SINGLE_OTHER" '맥락 압축을 뜻하는 말은 불분명한 말로 보고 다시 묻는다.' "Review Focus 1: 「하나짜리 일 — 기타 칸」 은 맥락 압축을 뜻하는 말을 다시 묻는다"
assert_contains "$B3_SINGLE_OTHER" '위 「커밋하지 못했을 때」 대로 한다(넘기는 줄은 두 줄).' "2차 B: 「/new 후」 가 미커밋이면 두 줄과 함께 커밋 안내를 낸다"
assert_contains "$B3_SINGLE_OTHER" '「brief · audit · 상태 파일을 커밋했다」 줄이나 「커밋하지 않았다 — git 저장소가 아니다」 줄 밖의 결과를 냈으면' "2차 B: 「/new 후」 의 안내 조건도 부르는 경우만 적는 꼴이다"
assert_contains "$B3" '같은 턴에서 `brainstorming`을 호출하지 말 것' "AC8: 「/new 후」 는 같은 턴에 부르지 않고 턴을 끝낸다"
EH="$SD/references/epic-handoff.md"; TPL="$SD/templates/interview-brief-template.md"; SKI="$SD/skills/context-build/SKILL.md"
nsl() { awk -v m="$2" '$0==m{f=1;next} f&&NF{print;exit}' "$1"; }
BL="$(nsl "$FIN_C" '**다음 단계 줄**')"; EL="$(nsl "$EH" '**에픽 넘김 줄**')"
SHARED='설계문서에 ## 있는 것 검토 절(맞는 있는 것이 있으면 그 위에서 만드는 것이 기본이다 — 찾아본 후보를 이름으로 먼저 적고, 직접 만들려면 그 후보에 대한 구체 이유를 적어 사용자 승인을 받는다. 레포 밖 것은 후보와 차이를 보여 사용자가 승인한 뒤에만 쓴다. 적는 법은 ${CLAUDE_PLUGIN_ROOT}/references/existing-first.md 를 읽어 따른다)과 ## 상류 · 하류 연계 절(이 일이 받는 곳 · 넘기는 곳 · 되돌아오는 길 · 같은 상태를 읽는 다른 표면)을 두고, 경로 · 테스트 명령 · 기본 브랜치 · 브랜치 이름 · 모델 같은 레포 전용 값은 박지 말고 도출하거나 레포 설정에서 읽게 설계한다.'
assert_contains "$EL" "$SHARED" "AC22(양성 대조): 에픽 넘김 줄에 원칙 문장"
assert_contains "$BSS" "$SHARED" "AC22: brief 지시 파일의 원칙 문장이 에픽 넘김 줄과 글자가 같다"
assert_not_contains "$BL" "$SHARED" "F4 AC1: 그 원칙 문장은 brief 줄에 글자로 없다(양성 짝: 위 단언)"
# 있는 것 먼저 — brief 지시 파일과 에픽 넘김 줄의 마지막 전체 리뷰가 고른 것을 썼는지도 묻는다(같은 글자: test_review_handoff_order.sh · test_conductor_dispatch_reference.sh)
USED='설계문서 ## 있는 것 검토 절이 고른 것을 실제로 썼는지(같은 것을 다시 만들지 않았는지)도 묻게 한다.'
assert_contains "$BSS" "$USED" "있는 것 먼저: brief 지시 파일의 마지막 전체 리뷰가 고른 것을 썼는지 묻는다"
assert_not_contains "$BL" "$USED" "있는 것 먼저: 그 묻는 구절은 brief 줄에 글자로 없다(양성 짝: 위 단언)"
assert_contains "$EL" "$USED" "있는 것 먼저: 에픽 넘김 줄의 마지막 전체 리뷰가 고른 것을 썼는지 묻는다"
# 근본 해결 — 설계를 여는 글 셋이 고치는 일에서 근본 원인을 먼저 보고, 요청 범위를 넘으면 멈춘다
TL="$(nsl "$EH" '**team 형식 넘김 줄**')"
for lit in '고치는 일이면 근본 원인과 그것을 없애는 안을 먼저' '남는 실패를 적는다' '요청 범위를 넘으면 멈추고' '원인과 근본 해결안을' '어디까지 할지 묻는다'; do
  assert_contains "$BSS" "$lit" "근본 해결: brief 지시 절 — $lit"
  assert_contains "$EL" "$lit" "근본 해결: 에픽 넘김 줄 — $lit"
  assert_contains "$TL" "$lit" "근본 해결: team 넘김 줄 — $lit"
done
# 근본 해결 — 구현을 여는 글이 버그 · 테스트 실패에서 원인을 먼저 찾고, 승인된 요청의 범위를 넘으면 고치지 않고 멈춘다(지휘 틀 둘: test_conductor_dispatch_reference.sh)
RL="$(nsl "$SD/skills/spec-review/SKILL.md" '**다음 단계 줄**')"
for lit in '버그나 테스트 실패를 고칠 때는 superpowers:systematic-debugging 으로 원인을 먼저' '승인된 요청의 범위를 넘으면 고치지 않고 멈춰' '근본 해결안을 보이고 묻는다' '요청 안에서 계획만 바꾸면' '계획을 바꾸는 지금의 절차로 간다.' '구현을 하위 agent 에게 맡기면 보내는 글에도 이 규칙과 사용자가 정한 범위를 싣는다'; do
  assert_contains "$BSS" "$lit" "근본 해결: brief 지시 절 — $lit"
  assert_contains "$RL" "$lit" "근본 해결: spec-review 다음 단계 줄 — $lit"
done
# 모델 등급(설계 §6 · AC12) — superpowers 낱말 읽기 · 등급 두 칸 · 등급 옮기기 · 가벼운 등급 · 리더 모델 문장 다섯을 brief 지시 파일과 에픽 넘김 줄이 싣는다. 셋째(등급 옮기기) 말고는 같은 글자다(네 자리 전부 · 차례 · 개수: test_model_routing_docs.py)
n_mt=0
for lit in 'superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센(superpowers 의 standard 는 등급 키 standard 가 아니라 strong 이다), most capable 은 최상, 한 칸 위는 표준 → 센 → 최상으로 읽는다.' \
           '하위 agent 를 띄울 때마다 python3 ${CLAUDE_PLUGIN_ROOT}/scripts/model_tier.py tier 뒤에 등급 키(최상은 top · 센은 strong · 표준은 standard · 가벼운은 light)와 --leader 리더 모델(보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름)을 붙여 읽어 그 등급의 모델과 추론 강도를 Agent 호출의 model · effort 칸에 함께 싣는다(모듈이 값을 내지 못하면 두 칸을 빼고 그 사유 줄을 보인다).' \
           '기본은 그 자리의 기본 등급이고, 일의 모양이 다르면 모델이 판단해 등급을 옮기며 옮겼을 때만 옮기기 전 등급과 고른 등급과 이유를 알린다.' \
           '가벼운 등급은 사람이 명시한 일에만 쓴다.' \
           '등급 모듈이 리더 모델 알림 줄(낮췄다 · 비교하지 못했다 · 리더 모델로 띄운다)을 내면 모듈이 낸 값을 쓰고 그 줄을 사용자에게 보인다. 모듈이 낮춘 일에 더 높은 모델은 사용자가 쓰라고 말했을 때만 싣고, 막혀서 올릴 한 칸 위를 모듈이 낮추면 올리지 않고 막힌 것을 보이며 더 높은 모델을 쓸지 사용자에게 묻는다.'; do
  n_mt=$((n_mt + 1))
  assert_contains "$BSS" "$lit" "모델 등급: brief 지시 파일의 문장 ${n_mt}"
  # 셋째는 에픽 넘김 줄이 brief 지시 파일과 글자가 다르다 — 옮겼을 때 알릴 것을 따로 적는다
  el_lit="$lit"; [ "$n_mt" = 3 ] && el_lit='옮겼을 때만 어느 agent 를 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다.'
  assert_contains "$EL" "$el_lit" "모델 등급: 에픽 넘김 줄의 문장 ${n_mt}"
  assert_not_contains "$BL" "$lit" "모델 등급: brief 줄은 지시 파일을 가리킬 뿐 문장 ${n_mt} 을 글자로 싣지 않는다(양성 짝: 위 단언)"
done
assert_eq "$n_mt" "5" "모델 등급(양성 대조): 문장 다섯을 대조했다"
# 설계 3 — 끝내기 커밋 문단(finishing.md) · 템플릿은 확정이 일어나는 자리를 선택지 이름으로 적는다(번호 ①/② 없음)
SF="$SD/skills/context-build/references/state-file.md"
assert_contains "$(flat "$SF")" '언제 커밋하고 무엇이 함께 드는지는 그 절의 「끝내기 커밋」 이 정한다' "설계 3: 상태 파일 reference 의 끝낼 때가 끝내기 커밋 문단을 가리킨다"
assert_contains "$(flat "$FIN_C")" '**끝내기 커밋 — 「확정하고 이어서 …」 · 기타 칸 「/new 후」 는 확정 반영 · 게이트 재실행 통과' "설계 3: 끝내기 커밋 문단이 이어 가는 갈래의 커밋 때를 선택지 이름으로 적는다"
assert_contains "$(flat "$FIN_C")" 'B-1 끝 질문의 「확정하고 끝낸다」 는 확정 반영 · 게이트 재실행 통과 뒤 끝 안내 전, 「brief만 종료」 와 B-1 의 「brief만 종료」 는 (나눈 일이면 위험 번호 검사 통과 뒤) 종료 안내 직전' "설계 3: 끝내기 커밋 문단이 끝내는 갈래의 커밋 때를 선택지 이름으로 적는다"
assert_contains "$(flat "$FIN_C")" '나눈 일 ①(B-1 의 같은 이름 포함)은 확정 반영 · 게이트 재실행 통과 · 위험 번호 검사 통과 뒤' "설계 3: 끝내기 커밋 문단이 나눈 일 ① 의 커밋 때를 적는다"
assert_not_contains "$(flat "$SF")" '(①/②' "설계 3: 상태 파일 reference 에 옛 ①/② 번호가 없다(양성 짝: 위 단언)"
assert_contains "$(flat "$TPL")" '확정 반영(「확정하고 이어서 …」 · 기타 칸 「/new 후」 선택) 시 그 줄을 같은 write에서 지운다.' "설계 3: 템플릿의 확정 반영 자리가 선택지 이름으로 적힌다"
assert_not_contains "$(flat "$TPL")" 'proceed 게이트 ①/②' "설계 3: 템플릿에 옛 ①/② 번호가 없다(양성 짝: 위 단언)"
# AC18
grep -qxF 'next_phase: superpowers:brainstorming   # 기본 다음 단계 — 끝 게이트의 둘째 질문에서 다른 단계를 고르면 그 skill 의 완전명(리더로 넘기는 일은 그대로 둔다)' "$TPL" \
  && ok "AC18: 템플릿 next_phase 가 기본 다음 단계라고 말한다" || no "AC18: 템플릿 next_phase 주석 부재"
assert_contains "$(flat "$TPL")" '§7 대로 기본 다음 단계(brainstorming 해답공간)로' "AC18: 템플릿 정의 문장"  # Ruling: 옛 문장 그대로 — 「(brainstorming 해답공간)」 을 다른 테스트가 물지 않는다
assert_contains "$(win "$TPL" '^## 7[.]' '^## ')" '(기본 다음 단계 — superpowers 있으면:' "AC18: §7 이 기본 다음 단계를 말한다"  # Ruling: 옛 문장 그대로 — 「superpowers 있으면」 을 다른 테스트가 물지 않는다
assert_contains "$(flat "$FIN")" '`next_phase: superpowers:brainstorming`(기본 다음 단계 — 끝 게이트의 둘째 질문에서 다른 단계를 고르면 `finishing-close.md` B-3 이 그 skill 의 완전명으로 바꾼다' "AC18: Step A 의 next_phase"  # Ruling: 문장 그대로 — 「다른 단계를 고르면 B-3 이 그 skill 의 완전명으로 바꾼다」 을 다른 테스트가 물지 않는다
assert_contains "$(flat "$SKI")" 'context brief**(다음 단계에 넘기는 meta-prompt)' "AC18: SKILL 정의 문장"  # Ruling: 문장 그대로 — 「context brief · meta-prompt」 을 다른 테스트가 물지 않는다
grep -qF 'brainstorming용 meta-prompt' "$SKI" && no "AC18: 옛 「brainstorming용」 정의 잔존" || ok "AC18: 옛 정의 없음(양성 짝: 위 단언)"
# AC19 · AC20
TE="$SD/references/trivia-escape.md"; SB="$SD/agents/steelman-builder.md"; SM="$SD/skills/context-build/references/steelman.md"
TEF="$(flat "$TE")"
grep -qxF '# Trivia Escape — 한 문장 기준' "$TE" && ok "AC19: 머리가 한 문장 기준" || no "AC19: 머리가 다르다"
for lit in '한 문장으로 설명 가능한 사소한 변경이면' '아래 다섯은 그 기준에 드는 흔한 예시다' \
           '목록에 없어도 한 문장으로 설명되는 변경이면 trivia 로 보고' '목록에 들어도 의미가 바뀌는 변경이면 trivia 가 아니다' \
           '**짧은 요청 + 명백히 안전한 syntactic action 동사**' '(보기: 10 토큰 안팎)' '판정 근거를 함께 알리'; do
  assert_contains "$TEF" "$lit" "AC19: «${lit}»"
done
for old in '<10 토큰' '다섯 중 하나에 해당하면' '맞은 패턴'; do
  grep -qF "$old" "$TE" && no "AC19: 옛 문구 «${old}» 잔존" || ok "AC19: 옛 문구 «${old}» 없음(양성 짝: 위 단언)"
done
for f in "$SD/skills/context-build/SKILL.md" "$SD/skills/intent-sync/SKILL.md"; do
  assert_contains "$(flat "$f")" '그 파일의 기준과 예시로 판정한다' "AC19: ${f##*/skills/} 진입이 기준으로 판정"
  grep -qF '다섯 패턴' "$f" && no "AC19: ${f##*/skills/} 에 「다섯 패턴」 잔존" || ok "AC19: ${f##*/skills/} 「다섯 패턴」 없음"
done
SBF="$(flat "$SB")"
for lit in '보기: landscape 모순 · 알려진 anti-pattern · 기존 사용자 제약과의 충돌. 이 셋에 한정하지 않는다.' \
           '<goal 기준으로 대안이 이기는 케이스 — 길이는 근거가 정한다(보기: 2-4줄)>' \
           '<같은 기준으로 원안이 이기는 케이스 — 길이는 근거가 정한다(보기: 2-4줄)>'; do
  assert_contains "$SBF" "$lit" "AC20: steelman-builder «${lit}»"
done
for old in '충돌 중 하나.' ', 2-4줄>'; do
  grep -qF "$old" "$SB" && no "AC20: steelman-builder 옛 «${old}» 잔존" || ok "AC20: 옛 «${old}» 없음(양성 짝: 위 단언)"
done
assert_contains "$(flat "$SM")" '**trigger** — 기본은 셋이다: landscape 모순 / 알려진 anti-pattern / 기존 사용자 제약과의 충돌. 다른 이유로 방향이 의심되면 모델이 판단해 띄우고 그 이유를 trigger 로 적는다.' "AC20: 인터뷰 쪽 trigger 도 예시"  # Ruling: 옛 문장 그대로 — 「기본은 셋이다 · 그 이유를 trigger 로 적는다」 을 다른 테스트가 물지 않는다
# 정본 둘째 질문 문단 — 리더 아래 승인 질문에는 둘째 질문이 없다(문단 한정: 「기타 칸」 문단의 비슷한 문장과 가른다)
PG2="$(awk 'index($0,"**둘째 질문(선택) — 다음 단계 갈래.**")==1{f=1} f&&!NF{exit} f{print}' "$PG" | tr '\n' ' ')"
[ -n "$PG2" ] && ok "AC17(양성 대조): 정본 둘째 질문 문단을 떴다" || no "AC17: 정본 둘째 질문 문단 부재"
assert_contains "$PG2" '리더 아래 승인 질문에는 다음 단계 갈래 질문이 없다' "AC17: 둘째 질문 문단이 리더 아래엔 없다고 말한다"  # Ruling: 뒤 「(에픽의 흐름은 …) — 둘째 질문으로는 … 병렬 질문만 붙을 수 있다(`conducting.md`).」 는 test_parallel_recommend_docs.sh 의 「PG: 56행 새 문장」 단언이 문다
assert_not_contains "$PG2" '리더 아래 승인 질문에는 둘째 질문이 없다(' "AC17: 옛 둘째 질문 문장은 사라졌다"
# AC25 — 위험 번호를 brief §5 줄에 박는다
DJ="$(win "$FIN" '^### 분해 판단' '^### ')"; SA="$(win "$FIN" '^### Step A ' '^### ')"
BA="$(win "$FIN_R" '^#### B-A' '^#### ')"; BR="$(win "$RDS" '^## 5[.] 생성' '^## ')"; RDJ="$(win "$RDS" '^## 3[.] 분해안 표' '^## 5[.]')"
[ -n "$DJ" ] && [ -n "$SA" ] && [ -n "$BA" ] && [ -n "$BR" ] && [ -n "$RDJ" ] && ok "AC25(양성 대조): 분해 판단 · Step A · B-A · 생성 · 분해안 표 를 떴다" || no "AC25: 분해 판단 · Step A · B-A · 생성 · 분해안 표 부재"
parab() { awk -v m="$2" 'index($0,m)==1{f=1} f&&!NF{exit} f{print}' "$1" | tr '\n' ' ' | tr -s ' '; }
RISKP="$(parab "$FIN" '   **위험 번호.**')"
assert_contains "$SA" ' **위험 번호.** payload §5 의 위험 줄마다' "AC25: 「위험 번호」 문단이 Step A 안에 있다"
# Ruling: 「K1 부터 매긴다」 는 옛 글자 그대로 — 차례 「숨은 가정 · 실패 양식」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「이 brief 의 §5, 로드맵이 있으면 그 `## 위험 번호표` 까지」 을 다른 테스트가 물지 않는다
for lit in '`- 위험 K<n> — <숨은 가정 | 실패 양식 | 리뷰 참고> …`' '숨은 가정 · 실패 양식 · 리뷰 참고 순으로 K1 부터 매긴다' \
           '다른 줄의 번호를 고치지 않는다.' \
           '지운 위험의 번호는 다시 쓰지 않는다 — 새로 더하는 위험 줄은 지금까지 나온 가장 큰 K(이 brief 의 §5, 로드맵이 있으면 그 `## 위험 번호표` 까지)의 다음 수를 받는다.'; do
  assert_contains "$RISKP" "$lit" "AC25: Step A 「위험 번호」 «${lit}»"
done
assert_not_contains "$RISKP" '이 brief 의 가장 큰 K 다음 수' "AC25: Step A 「위험 번호」 에 옛 「이 brief 의 가장 큰 K」 없음(양성 짝: 위 단언)"
assert_contains "$RDJ" '위험 K 는 결과물 §5 위험 줄에 박힌 번호다.' "AC25: 분해 표 배정 번호 불릿(번호는 앞 단계가 결과물에 박았다)"
RMT="$SD/templates/roadmap-template.md"
for f in "$FIN" "$FIN_R" "$FIN_C" "$RMT"; do
  grep -qF '번호 없는 위험 줄' "$f" && no "AC25: 옛 「번호 없는 위험 줄」 잔존(${f##*/})" || ok "AC25: 옛 「번호 없는 위험 줄」 없음(${f##*/}, 양성 짝: 위 · 아래 단언)"
done
RMTR="$(win "$RMT" '^## 위험 번호표' '^## ')"
# Ruling: 옛 문장 그대로 — 「brief §5」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「번호가 박히지 않은」 을 다른 테스트가 물지 않는다
for lit in '번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다.' '지운 위험의 번호는 다시 쓰지 않는다.' \
           '번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다.'; do
  assert_contains "$RMTR" "$lit" "AC25: 로드맵 템플릿 「위험 번호표」 «${lit}»"
done
assert_contains "$BA" '`- 위험 K<n> — 리뷰 참고 | [<category>] <anchor> — <summary> (리뷰 <id>)`(`<n>` 은 지금까지 나온 가장 큰 K(이 brief 의 §5, 로드맵이 있으면 그 `## 위험 번호표` 까지)의 다음 수 — 지운 위험의 번호는 다시 쓰지 않는다)' "AC25: B-A 의 §5 줄 꼴이 Step A 와 같은 번호 규칙을 그 자리에 적는다"  # Ruling: 옛 문장 그대로 — 「지운 위험의 번호는 다시 쓰지 않는다」 을 다른 테스트가 물지 않는다
assert_not_contains "$BA" '이 brief 의 가장 큰 K 다음 수' "AC25: B-A 에 옛 「이 brief 의 가장 큰 K」 없음(양성 짝: 위 단언)"
# 분해 판단 5 — 로드맵 폴더 이름은 brief 파일 이름에서 도출한다(<주제>-<HHMM> 줄기도)
DJ5="$(parab "$RDS" '5. **기록.**')"
assert_contains "$RDJ" '5. **기록.**' "분해 판단 5 가 roadmap-draft 의 고치기 · 승인 절 안에 있다"
assert_contains "$DJ5" '로드맵 폴더는 `<roadmaps_dir><YYYY-MM-DD>-<주제 또는 주제-HHMM>/` 다(`roadmaps_dir` 은 레포 설정의 로드맵 폴더) — 폴더 이름은 brief 파일 이름(`<줄기>.md`)에서 끝의 `-context.md`(옛 꼴 줄기면 옛 `-interview.md`)를 뗀 것, 곧 brief 파일 이름의 날짜 · 주제 부분 그대로다.' "분해 판단 5: 로드맵 폴더 이름을 brief 파일 이름에서 도출"  # Ruling: 옛 문장 그대로 — 「<roadmaps_dir> · 옛 꼴 줄기면 옛 `-interview.md`」 을 다른 테스트가 물지 않는다
assert_not_contains "$DJ5" '(brief 와 같은 날짜 · 주제)' "분해 판단 5: 옛 「brief 와 같은 날짜 · 주제」 없음(양성 짝: 위 단언)"
# Ruling: 「unknown_ids」 줄은 옛 문장 그대로 — 사유 이름과 처리가 문장 두 끝에 있고 다른 테스트가 사유 이름을 물지 않는다
# Ruling: 옛 문장 그대로 — 「brief 에 없으면 `unknown_ids` 와 같이 표에서 뺀다」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「brief 에 있으면 · 그 번호와 사유를 보이고 멈춘다」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「`## 되돌아가는 길` 의 둘째 갈래」 을 다른 테스트가 물지 않는다
for lit in '사유가 `unassigned` · `orphans` · `unknown_ids` 이거나 `brief 에서 줄을 찾지 못한 번호` 면' \
           '`unknown_ids` 는 표가 brief 에 없는 번호(지운 위험의 K 등)를 배정한 것이다 — 표에서 그 번호를 뺀다.' \
           '`brief 에서 줄을 찾지 못한 번호` 면 그 번호를 brief 에서 찾아 가른다 — brief 에 없으면 `unknown_ids` 와 같이 표에서 뺀다.' \
           'brief 에 있으면 생성기가 그 줄을 읽지 못한 것이다(생성기의 빈틈) — 표를 고치지 않고 그 번호와 사유를 그대로 보이고 아래 「표로 고칠 수 없는 사유」 처럼 멈춘다.' \
           '면 표가 아니라 결과물 쪽 결함이다 — 결과물을 고치지 않고 `## 되돌아가는 길` 의 둘째 갈래로 간다.'; do
  assert_contains "$BR" "$lit" "AC25: B-R «${lit}»"
done
assert_not_contains "$BR" '`unknown_ids` · `brief 에서 줄을 찾지 못한 번호` 는 표가' "AC25: B-R 이 두 사유를 한데 묶어 표에서 빼지 않는다(양성 짝: 위 단언)"
# B-R 이 brief 를 고치게 하는 위험 번호 사유는 생성기의 글과 같은 글이다
for msg in 'brief §5 위험 줄 가운데 K 번호가 없는 줄이 있다' 'brief §5 위험 줄의 K 번호가 겹친다'; do
  assert_contains "$BR" "\`${msg}\`" "AC25: B-R 이 위험 번호 사유 «${msg}» 를 이름으로 가른다"
  grep -F 'raise FormatError(' "$SD/scripts/roadmap_model.py" | grep -qF "$msg" \
    && ok "AC25: roadmap_model 의 FormatError 글에 «${msg}» 가 있다" || no "AC25: roadmap_model 의 FormatError 글이 B-R 과 다르다(«${msg}»)"
done
# B-R 이 부르는 묶음 그리기 사유는 생성기의 글과 같은 글이다(문서 · 코드가 따로 바뀌지 않게)
NOFIND='brief 에서 줄을 찾지 못한 번호'
assert_contains "$BR" "\`${NOFIND}\` 면" "AC25: B-R 이 묶음 그리기 사유를 이름으로 가른다"
grep -F 'raise TableError(' "$SD/scripts/roadmap_render.py" | grep -qF "$NOFIND" \
  && ok "AC25: roadmap_render 의 TableError 글에 «${NOFIND}» 가 있다" || no "AC25: roadmap_render 의 TableError 글이 B-R 과 다르다"
assert_contains "$BA" '로 적습니다. brief 의 위험 줄에 번호가 없으면(옛 brief) 이 줄도 번호 없이 `- 위험 — 리뷰 참고 | …` 로 쓴다.' "AC25: B-A 옛 brief 는 번호 없이"  # Ruling: 옛 문장 그대로 — 「brief 의 위험 줄에 · `- 위험 — 리뷰 참고 | …` 로 쓴다」 을 다른 테스트가 물지 않는다
TPL5="$(win "$TPL" '^## 5[.]' '^## ')"
for lit in '- 위험 K1 — <숨은 가정 | 실패 양식>: <내용> — <근거>' '- 위험 K2 — 숨은 가정 | <내용> — RC3 (plugins/x/y.py#sym) [RC3 → OQ1]'; do
  assert_contains "$TPL5" "$lit" "AC25: 템플릿 §5 «${lit}»"
done
# 인터뷰 중 §5 위험 줄은 번호 없이 적고 번호는 Step A 가 박는다(섞인 줄은 생성기가 FormatError 로 막는다)
assert_contains "$(flat "$SD/skills/context-build/references/research.md")" '라운드 중에는 번호 없이 적고, brief 를 쓸 때 Step A 가 줄마다 `위험` 바로 뒤에 번호를 박는다(`- 위험 K<n> — …`, `finishing.md` 「위험 번호」).' "AC25: 인터뷰 중 위험 줄의 번호는 Step A 가 박는다"  # Ruling: 옛 문장 그대로 — 「줄마다 `위험` 바로 뒤에 번호를 박는다」 을 다른 테스트가 물지 않는다
# AC24 — 분해 표의 선택 칸 여섯 · 조사 에픽
DT="$(win "$RDS" '^3[.] [*][*]분해안 표' '^4[.] [*][*]')"
[ -n "$DT" ] && ok "AC24(양성 대조): 분해 판단 3 창을 떴다" || no "AC24: 분해 판단 3 창 부재"
# Ruling: 옛 문장 그대로 — 「선택 칸 여섯의 이름」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「조사 에픽은 · `산출물` 에 결과 파일의 레포 상대경로」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「로드맵 결정 기록으로 끝나는 일」 을 다른 테스트가 물지 않는다
for lit in '칸은 기본 열하나다:' \
           '선택 칸 여섯(크기 · 병렬 · 순서 이유 · 근거 · 흐름 · 산출물)을 더한 열일곱 칸' \
           '쓰지 않는 칸은 「없음」이다' \
           'roadmap-ontology.md` 의 에픽 · 산출물 행' \
           '조사 에픽은 종류 「묶음」에 `흐름` 「조사 — <단계 한 줄>」, `산출물` 에 결과 파일의 레포 상대경로를 쓴다' \
           '「결정」은 산출물 없이 로드맵 결정 기록으로 끝나는 일이다'; do
  assert_contains "$DT" "$lit" "AC24: 분해 판단 3 «${lit}»"
done
assert_not_contains "$DT" '칸은 열하나다:' "AC24: 옛 «칸은 열하나다:» 없음(양성 짝: 위 단언)"
[ -f "$SD/references/roadmap-ontology.md" ] && ok "AC24: 인용한 roadmap-ontology.md 가 있다" || no "AC24: roadmap-ontology.md 부재"
# F4 AC8 · AC14 — 건너뛴 것 보이기(B-2) · 리뷰 뒤 다시 짓기(B-A) · 건너뛴 것을 나중에 돌리는 길(B-S)
BSW="$(win "$FIN_R" '^#### B-S' '^#### ')"
[ -n "$BSW" ] && ok "F4(양성 대조): B-S 를 떴다" || no "F4: B-S 부재 — 아래가 공허하다"
# Ruling: 옛 문장 그대로 — 「건너뛴 것이 있으면 「이상 없음」 · 「경고 없음」 을 쓰지 않는다」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「두 번 세지 않는다」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「사용자가 기타 칸에」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「「여기서 계속」 인지」 을 다른 테스트가 물지 않는다
for lit in '`check_brief.py gate` 의 `advisories` 가운데 `건너뜀 — ` 으로 시작하는 줄마다 자리와 이유를, 그리고 모두 몇 개인지 알린다' \
           '이 줄들은 경고(목록 3)로 다시 알리지 않되 질문에서도 몇 개를 건너뛰었는지 알린다 — 건너뛴 것이 있으면 「이상 없음」 · 「경고 없음」 을 쓰지 않는다.' \
           '그 항목이 경고에도 있다는 것을 여기서 알린다' \
           '같은 부품을 함께 말해도 개수를 더하지 않으므로 두 번 세지 않는다' \
           '그 `건너뜀 — ` 줄은 건너뛴 수(목록 4)' \
           '하게 하려면 기타 칸에 적으면 된다는 것을 알린다' \
           '0개면 이 항목을 알리지 않는다.' \
           '**기타 칸 — 건너뛴 것을 하라는 말.** 사용자가 기타 칸에 건너뛴 것을 하라고 적으면 아래 「codex 창 닫기」 를 한 번 돈 뒤 B-S 로 간다.' \
           '그 말이 「여기서 계속」 인지 건너뛴 것을 하라는 것인지 불분명하면 다시 묻는다.'; do
  assert_contains "$B2" "$lit" "F4 AC8: B-2 «${lit}»"
done
# finishing-close.md 를 거치지 않는 갈래도 codex 창을 닫는다 — 부름은 그 파일의 것과 한 글자도 다르지 않다.
closef() { awk '/^<!-- codex-close:begin -->$/{f=1} f; /^<!-- codex-close:end -->$/{exit}' "$1"; }
CW="$(win "$FIN_R" '^#### codex 창 닫기' '^#### ')"
assert_contains "$(closef "$FIN_C")" 'bash "$SD/scripts/codex_close.sh" "$PAYLOAD"' "AC3: 답을 처리하는 파일에서 codex 창을 닫는 펜스를 떴다"
assert_eq "$(closef "$FIN_R")" "$(closef "$FIN_C")" "AC3: 리뷰 단계 파일에도 같은 닫는 펜스가 있다"
assert_contains "$CW" '`bash "$SD/scripts/codex_close.sh" --now "$PAYLOAD"` 로 바꿔 돈다' "AC3: 답 없이 멈출 때 기다리지 않고 닫는 부름이 리뷰 단계 파일에 있다"
assert_contains "$(sed -n '/^### /q;p' "$FIN_R")" '답 없이 멈추게 되면 이 파일 끝의 「codex 창 닫기」 를 `--now` 로 한 번 돌고 멈춘다' "AC3: 리뷰 단계 파일의 머리가 그 부름을 가리킨다"
assert_not_contains "$B2" '「경고 N개」 에는 센다' "F4 AC8: 건너뛴 것을 경고 개수에 더하라는 옛 문장이 없다(양성 짝: 위 「질문에서도 몇 개를 건너뛰었는지」 단언)"
assert_not_contains "$B2" '끄기 스위치가 아니라 모델 판단' "AC23: 재비판 건너뜀 줄에 덧붙이던 옛 문장이 없다(양성 짝: 위 「그 항목이 경고에도 있다는 것」 단언)"
# Ruling: 첫째는 옛 문장 그대로 — 조건 「적을 참고 항목이 없어도」 와 동작이 문장 두 끝에 있고 다른 테스트가 조건을 물지 않는다
# Ruling: 옛 문장 그대로 — 「건너뜀 줄은 여기서 검사에 닿고」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「아래 B-S 로 갑니다」 을 다른 테스트가 물지 않는다
for lit in '적은 뒤 — 적을 참고 항목이 없어도 — audit §2 의 사건 줄을 상태 파일의 `## audit §2 대기 줄` 블록에서 다시 짓고 구조 게이트를 다시 돕니다.' \
           '리뷰가 그 블록에 더한 건너뜀 줄은 여기서 검사에 닿고, B-2 의 게이트 앞 글이 읽는 `advisories` 는 이 실행의 것입니다.' \
           '사유가 「나눈 일은 건너뛸 수 없다」 면 끝 질문을 띄우지 않고 아래 B-S 로 갑니다:'; do
  assert_contains "$BA" "$lit" "F4 AC8: B-A «${lit}»"
done
# Ruling: 옛 문장 그대로 — 「그 블록에서 지우고」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「그 건너뜀 줄을 대기 줄 블록에서 지우고」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「맹점 조사를 건너뛴 차원은」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「`reviewing-brief` 를」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「리뷰 한 라운드를 돈다」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「audit §2 를 다시 지은 뒤 끝 질문으로 돌아간다」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「바뀐 brief 가 리뷰 없이 끝 질문에 닿지 않는다」 을 다른 테스트가 물지 않는다
# Ruling: 옛 문장 그대로 — 「B-A 의 다시 짓기 · 게이트 포함」 을 다른 테스트가 물지 않는다
for lit in '줄은 그 블록에서 지우고 audit §2 를 그 블록에서 다시 짓는다' \
           '그 건너뜀 줄을 대기 줄 블록에서 지우고 Step A.5 의 「조사 계속」 갈래로 간다' \
           '맹점 조사를 건너뛴 차원은 다시 열려 지금 규칙대로 사용자 발화로 닫힌다.' \
           '`reviewing-brief` 를 한 라운드 더 돈다(탐지부터 — 재리뷰 상한에 든다).' \
           '줄만 지우고 audit 을 그대로 두면 그 skill 의 진입 게이트가 옛 audit 으로 구조 게이트를 돌려 나눈 일은 다시 막힌다.' \
           '리뷰 부품의 줄(재비판 · codex)을 전부 지우고 audit §2 를 다시 지은 뒤 리뷰 한 라운드를 돈다.' \
           '줄 하나만 지우면 남은 줄 때문에 진입 게이트가 다시 막는다.' \
           '「추가 라운드 1회 열기」 질문의 답으로만 연다' \
           '사용자가 열지 않으면 지운 줄을 대기 줄 블록에 그대로 되돌리고 audit §2 를 다시 지은 뒤 끝 질문으로 돌아간다' \
           '나눈 일은 건너뛴 리뷰 부품을 돌려야 끝낼 수 있다는 것과, 추가 라운드를 열거나 나누지 않기로 하면 그렇게 말해 달라는 것을 알리고 턴을 끝낸다.' \
           '어느 쪽이든 brief 가 바뀌면 리뷰를 다시 지난다 — 바뀐 brief 가 리뷰 없이 끝 질문에 닿지 않는다.' \
           '라운드가 끝나면 Step B 를 B-0 부터 다시 돈다(B-A 의 다시 짓기 · 게이트 포함).'; do
  assert_contains "$BSW" "$lit" "F4 AC14: B-S «${lit}»"
done
# 재리뷰 상한이 찬 길의 「추가 라운드 1회 열기」 질문은 B-A 가 표지를 푼 뒤라 결과 글 펜스를 다시 돌리지 않는다
BS_NOFENCE='이 질문은 B-A 가 표지를 푼 뒤라 결과 글 펜스를 돌리지 않고, 앞서 받은 결과 글의 첫 줄과 전문 파일의 경로(쓰지 못했으면 그 사유), 게이트 글(`gate --render`)로 짠다.'
assert_contains "$BSW" "$BS_NOFENCE" "B-S: 재리뷰 상한이 찬 길의 추가 라운드 질문은 결과 글 펜스를 다시 돌리지 않고 앞서 받은 첫 줄 · 경로와 게이트 글로 짠다"
assert_eq "$(cat "$FIN" "$FIN_R" "$FIN_C" | grep -oF -- "$BS_NOFENCE" | wc -l | tr -d ' ')" "1" "B-S: 그 문장은 끝맺음 절차 파일에 한 번만 있다"
assert_contains "$SA" '사유가 「나눈 일은 건너뛸 수 없다」 면 건너뜀 줄만 지워 통과시키지 않는다 — `finishing-review.md` 의 B-S 로 가서 건너뛴 조사 · 리뷰를 돌린 뒤에 지운다.' "F4 AC14: Step A 의 게이트 걸음이 나눈 일 사유를 줄 지우기로 넘기지 않는다"  # Ruling: 문장 그대로 — 「건너뛴 조사 · 리뷰를 돌린 뒤에 지운다」 을 다른 테스트가 물지 않는다
# F4 AC10 — superpowers 가 없을 때의 끝 질문: B-0 · B-3 · B-R · B-4 가 새 동작에 맞는다
B0="$(win "$FIN_R" '^#### B-0' '^#### ')"; B4="$(win "$FIN_C" '^#### B-4' '^#### ')"
[ -n "$B0" ] && [ -n "$B4" ] && ok "F4(양성 대조): B-0 · B-4 를 떴다" || no "F4: B-0 · B-4 부재 — 아래가 공허하다"
assert_contains "$B0" 'B-1 의 끝 질문에서 왔으면 그 끝 질문' "F4: 「지금 목록으로 확정」 이 돌아갈 자리"
assert_not_contains "$B0$B3" 'B-2 게이트를 다시 띄운다 — 다음 단계는 그 게이트에서 고른다' "F4: 옛 「B-2 게이트를 다시 띄운다」 가 없다(양성 짝: 위 두 단언)"
# AC9 — 생성은 표 승인 뒤 한 번 돈다: roadmap-draft 의 생성 절은 앞 단계의 끝 질문 갈래를 말하지 않는다(양성 짝: 위 사유 갈래 단언)
assert_not_contains "$BR" 'B-1 끝 질문' "AC9: 생성 절에 앞 단계 끝 질문의 갈래가 없다"
assert_contains "$B4" '(b) superpowers 가 없을 때의 B-1 끝 질문 (선택지 셋)을 거친다 — 질문 없는 **silent 종료 금지**.' "F4 AC10: Step B 를 끝내는 경로는 proceed 게이트와 B-1 끝 질문 둘이다"  # Ruling: 옛 문장 그대로 — 「질문 없는 silent 종료 금지」 을 다른 테스트가 물지 않는다
assert_not_contains "$B4" '게이트를 거치지 않는 예외' "F4 AC10: 옛 「게이트를 거치지 않는 예외」 가 없다(양성 짝: 위 단언)"
assert_contains "$B2" '갈래가 어느 경우든 셋이고' "F4 AC10: B-2 게이트의 선택지 셋 문장이 있다"
assert_not_contains "$B2" '선택지 넷' "F4 AC10: B-2 에 옛 「선택지 넷」 이 없다(양성 짝: 위 단언)"
assert_not_contains "$(cat "$FIN" "$FIN_R" "$FIN_C")" '압축 게이트' "AC2: 끝내기 절차 파일에 「압축 게이트」 가 없다(양성 짝: 위 선택지 셋 단언)"
# F4 AC10 — 옛 B-1(멈춤 · 미커밋)을 말하던 B-0 · B-3 의 문장이 새 끝 질문에 맞는다
[ -n "$B0" ] && [ -n "$B3" ] && ok "F4(양성 대조): B-0 · B-3 창이 비어 있지 않다" || no "F4: B-0 · B-3 창이 비었다 — 아래가 공허하다"
assert_contains "$B0" '또는 superpowers 가 없을 때 B-1 끝 질문의 「확정하고 끝낸다」 를 고를 때만 일어납니다.' "F4 AC10: B-0 의 확정 전이는 B-2 의 「확정하고 이어서 …」 · 기타 칸 「/new 후」 와 B-1 끝 질문의 「확정하고 끝낸다」 로만 일어난다"
assert_contains "$B0" '「확정하고 이어서 …」 나 기타 칸 「/new 후」 를 고를 때' "F4 AC10: B-0 의 확정 전이가 새 선택지 이름으로 적힌다"
assert_not_contains "$B0" '확정-후-진행 옵션(①/②)을 고를 때만 일어납니다' "F4 AC10: B-0 에 B-1 구절 없는 옛 확정 전이 문장이 없다(양성 짝: 위 단언)"
assert_not_contains "$B0" '(①/②)' "F4 AC10: B-0 에 옛 ①/② 번호가 없다(양성 짝: 위 새 이름 단언)"
assert_not_contains "$(cat "$FIN" "$FIN_R" "$FIN_C")" 'B-1 부재 advisory와 같은 톤' "F4 AC10: 「brief만 종료」 에 끊긴 「B-1 부재 advisory」 가리킴이 없다"
assert_contains "$B3" '설계(brainstorming)로 넘기지 않는다' "F4 AC10: 「brief만 종료」 의 남은 글은 그대로다(양성 짝: 위 부재 단언)"
assert_contains "$B3" '「확정하고 이어서 …」 나 기타 칸 「/new 후」 나 B-1 끝 질문의 「확정하고 끝낸다」 를 통해서만 바뀐다' "F4 AC10: 「확정 목록 수정」 의 status 변경 경로에 B-1 끝 질문이 든다"
assert_not_contains "$B3" '게이트(①/②)' "F4 AC10: status 변경 경로에 옛 ①/② 번호가 없다(양성 짝: 위 단언)"
assert_contains "$B3" '**끝내기 커밋 — 「확정하고 이어서 …」 · 기타 칸 「/new 후」 는 확정 반영 · 게이트 재실행 통과 · Step A 8 의 대상이면 위험 번호 검사 통과 뒤 다음 skill 을 부르거나 두 줄을 노출하기 전, B-1 끝 질문의 「확정하고 끝낸다」 는 확정 반영 · 게이트 재실행 통과 뒤 끝 안내 전, 「brief만 종료」 와 B-1 의 「brief만 종료」 는 (나눈 일이면 위험 번호 검사 통과 뒤) 종료 안내 직전, 한 번.**' "F4 AC10 · AC39: 끝내기 커밋 문장이 B-1 의 때와 커밋 전 위험 번호 검사를 말한다"
assert_contains "$(grep -F -- '- **brief만 종료**:' "$FIN_C")" '(나눈 일이면 Step A 8 의 위험 번호 검사 뒤)' "「brief만 종료」 의 위험 번호 검사는 나눈 일만 — 하나짜리 일은 여기서 로드맵 생성기로 가지 않는다"
# 컨텍스트 쌓기는 확정 · 커밋까지(AC5 · AC15 · AC39). 나눈 일의 끝 줄은 로드맵 잡기 줄이다.
CB_SKILL="$SKI"
FINT="$(cat "$FIN" "$FIN_R" "$FIN_C")"   # 마무리 세 파일
# Ruling: 「K1 부터 매긴다」 는 옛 글자 그대로(위 「위험 번호」 단언과 같은 글자)
# Ruling: 옛 문장 그대로 — 「손으로 커밋할 파일 목록과 함께」 을 다른 테스트가 물지 않는다
for lit in '/spec-distill:roadmap-draft @<결과물 절대경로>' \
           '로드맵 잡기를 같은 턴에 부르지 않고 끝나는 갈래' \
           '손으로 커밋할 파일 목록과 함께 로드맵 잡기 줄을 내고 커밋한 뒤 입력하라고 알린다' \
           'python3 "$SD/scripts/roadmap_write.py" check --brief' \
           '숨은 가정 · 실패 양식 · 리뷰 참고 순으로 K1 부터 매긴다'; do
  assert_contains "$FINT" "$lit" "finishing «${lit}»"
done
assert_not_contains "$FINT" '분해 판단 표가 이 순서로 미리 배정했다' "AC25: 위험 번호 문단에 「분해 판단 표가 미리 배정했다」 가 없다(양성 짝: 위 「K1 부터 매긴다」)"
assert_contains "$(cat "$CB_SKILL")" '모델 판단으로 건너뜀' "AC15: SKILL 에 모델 판단 건너뜀"
# AC39 — 위험 번호 검사는 Step A 안(구조 게이트 뒤)에 있고, 커밋하는 파일(finishing-close.md)에도 구조 게이트 · 커밋 펜스 사이에 있다
line_of() { grep -nF -- "$2" "$1" | head -n 1 | cut -d: -f1; }   # line_of <파일> <글자> → 첫 줄 번호(없으면 빈 값)
AC39_N="$(line_of "$FIN" 'python3 "$SD/scripts/roadmap_write.py" check --brief')"
GATE_N="$(line_of "$FIN" 'python3 "$SD/scripts/check_brief.py" gate "<Step A 2 의 payload 경로>"')"
if [ -n "$AC39_N" ] && [ -n "$GATE_N" ] && [ "$GATE_N" -lt "$AC39_N" ]; then ok "AC39: Step A 의 위험 번호 검사(${AC39_N})가 구조 게이트(${GATE_N}) 뒤"
else no "AC39: Step A 의 위험 번호 검사 자리가 틀렸다(게이트 ${GATE_N:-없음} · 검사 ${AC39_N:-없음})"; fi
AC39_N="$(line_of "$FIN_C" 'python3 "$SD/scripts/roadmap_write.py" check --brief')"
GATE_N="$(line_of "$FIN_C" 'python3 "$SD/scripts/check_brief.py" gate "<Step A.5 의 PAYLOAD 절대경로>"')"
CF_N="$(line_of "$FIN_C" '<!-- context-commit:begin -->')"
if [ -n "$AC39_N" ] && [ -n "$GATE_N" ] && [ -n "$CF_N" ] && [ "$GATE_N" -lt "$AC39_N" ] && [ "$AC39_N" -lt "$CF_N" ]; then
  ok "AC39: 커밋하는 파일의 위험 번호 검사(${AC39_N})가 구조 게이트(${GATE_N}) 뒤 · 커밋 펜스(${CF_N}) 앞"
else no "AC39: 커밋하는 파일의 위험 번호 검사 자리가 틀렸다(게이트 ${GATE_N:-없음} · 검사 ${AC39_N:-없음} · 커밋 펜스 ${CF_N:-없음})"; fi
assert_contains "$SA" '8. **위험 번호 검사 — 「나눈다」 를 고른 결과물과 리더로 넘길 수 있는 하나짜리 일, 커밋 전에.**' "AC39: 위험 번호 검사는 Step A 의 걸음 8"  # Ruling: 문장 그대로 — 검사의 대상 둘을 다른 테스트가 함께 물지 않는다
assert_contains "$(flat "$FIN_R")" '그다음 `finishing.md` Step A 의 3 · 4 · 7 · 8 을 다시 돈 뒤 Step A.5 로 돌아간다(8 은 그 걸음의 대상만)' "AC39: 되묻기 갈래가 위험 번호 검사도 다시 돈다"  # Ruling: 문장 그대로 — 「그다음 Step A 의」 을 다른 테스트가 물지 않는다
assert_not_contains "$FINT" '8 은 로드맵이 있을 때만' "AC39: 옛 「8 은 로드맵이 있을 때만」 이 없다(양성 짝: 위 단언)"
# 넘김 지시 파일 읽기 조건 — 같은 턴에 이어 가는 권장 갈래(「확정하고 이어서 …」)도 이 세션이 읽는다
BHREAD="$(grep -F '`brief-handoff.md` 는 이 세션이' "$SKI")"
[ -n "$BHREAD" ] && ok "넘김 읽기(양성 대조): SKILL 의 읽기 조건 줄을 떴다" || no "넘김 읽기: SKILL 의 읽기 조건 줄이 없다"
assert_contains "$BHREAD" '끝 질문에서 「확정하고 이어서 …」 를 골랐거나' "넘김 읽기: 권장 갈래에서도 이 세션이 brief-handoff.md 를 읽는다"
assert_contains "$BHREAD" '기타 칸 「/new 후」 면 다음 세션이 읽는다.' "넘김 읽기: 다음 세션이 읽는 갈래를 이름으로 든다"
assert_contains "$BHREAD" '「brief만 종료」 는 다음 단계로 넘기지 않으므로 아무도 읽지 않는다.' "넘김 읽기: 「brief만 종료」 는 넘기지 않아 아무도 읽지 않는다(다음 세션 갈래와 묶지 않는다)"
assert_not_contains "$BHREAD" '「brief만 종료」 면 다음 세션이 읽는다' "넘김 읽기: 「brief만 종료」 를 다음 세션이 읽는 갈래로 묶지 않는다(양성 짝: 위 단언)"
assert_not_contains "$BHREAD" '지시를 따를 때만 읽는다' "넘김 읽기: 「여기서 계속」 만 덮던 옛 조건이 없다(양성 짝: 위 두 단언)"
finish
