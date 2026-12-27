#!/usr/bin/env bash
# guards: plugins/spec-distill/skills/context-build/references/finishing.md plugins/spec-distill/templates/interview-brief-template.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/references/brief-handoff.md plugins/spec-distill/skills/intent-sync/SKILL.md
#
# AC8 · AC16 — 핸드오프 자리(interview 의 다음 단계 줄 · brief 템플릿 §7 · spec-review description)가
# brainstorming → `spec-distill:spec-review` → writing-plans 순서를 싣고, `spec-review` 의 게이트 없는
# 두 종료 경로가 같은 복귀 지시로 끝나는가. spec-review 승인 게이트(로드맵 에픽의 이어 가는 게이트) · 다음 단계 줄 · 정지 요건도 잰다.
#
# **정적 락이다.** 문구의 존재와 순서만 증명한다 — 오케스트레이터가 그 문구대로 부르는지는
# 재지 못한다(AC14 수동 e2e 몫). 게이트 없는 종료의 «실행 출력»은
# `test_reviewing_spec_entry_fence.sh` 가 잰다 — 여기는 그 문장이 표면에 있는지만 본다.
#
# 자리마다 창을 따로 자른다 — 파일 어딘가에 순서가 있으면 통과하는 것이 아니라 그 자리에
# 있어야 한다. 순서는 창 안의 문자 오프셋으로 잰다(한 줄 안의 순서까지).
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
FIN="$ROOT/plugins/spec-distill/skills/context-build/references/finishing.md"
TPL="$ROOT/plugins/spec-distill/templates/interview-brief-template.md"
SKILL="$ROOT/plugins/spec-distill/skills/spec-review/SKILL.md"
ISK="$ROOT/plugins/spec-distill/skills/intent-sync/SKILL.md"

if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/skills/context-build/references/finishing.md"
  echo "plugins/spec-distill/templates/interview-brief-template.md"
  echo "plugins/spec-distill/skills/spec-review/SKILL.md"
  echo "plugins/spec-distill/references/brief-handoff.md"
  echo "plugins/spec-distill/skills/intent-sync/SKILL.md"
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
. "$ROOT/plugins/spec-distill/tests/conducting_corpus.sh"

TMP="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$TMP" ] && [ -d "$TMP" ] || exit 1
trap 'rm -rf "$TMP"' EXIT

RETURN_TAIL='리뷰 없이 끝났다 — writing-plans 로 가기 전에 설계문서 경로를 보이고 사용자에게 검토를 요청하라(brainstorming 이 설계문서 점검을 마친 뒤 문서를 승인받는 자리).'

nonempty() {   # nonempty <라벨> <창> — 빈 창은 통과가 아니라 앵커 파손
  if [ -n "$2" ]; then ok "$1: 창 추출 ($(printf '%s\n' "$2" | wc -l | tr -d ' ')줄)"; return 0; fi
  no "$1: 창이 비었다 — 구조 앵커 파손 (통과 아님)"; return 1
}
order() {   # order <라벨> <창> <앞> <뒤>
  local r
  r="$(WIN="$2" A="$3" B="$4" python3 -c '
import os
w, a, b = os.environ["WIN"], os.environ["A"], os.environ["B"]
i, j = w.find(a), w.find(b)
print("앞 없음" if i < 0 else "뒤 없음" if j < 0 else "ok" if i < j else "역순")
')"
  if [ "$r" = "ok" ]; then ok "$1: '$3' → '$4'"; else no "$1: 순서 판정 $r ('$3' → '$4')"; fi
}

# ── 다음 단계 줄 — 표지 블록의 한 줄 ────────────────────────────
NSL_MARK='**다음 단계 줄**'
nsl() { awk -v m="$NSL_MARK" '$0==m{f=1;next} f&&NF{print;exit}' "$1" | sed -e 's/^> `//' -e 's/`$//'; }
# 줄 앞 `@<…>` 토큰들을 다루는 셋 — 목록 원소(토큰)가 늘어도 같은 판정이 나온다(설계 G3).
#   lead_only <줄>        줄 안의 꺾쇠 자리표가 줄 앞 토큰의 이름뿐이면 ok
#   split_line <줄> first 첫 토큰(주 산출물)
#   split_line <줄> rest  토큰들을 뗀 나머지
lead_only() { LINE="$1" python3 -I -c '
import os, re
l = os.environ["LINE"]
m = re.match(r"((?:@<[^<>]+> )+)", l)
names = set(re.findall(r"@<([^<>]+)>", m.group(1))) if m else set()
rest = re.findall(r"<([^<>]+)>", l[m.end():]) if m else ["(앞 토큰 없음)"]
print("ok" if m and all(x in names for x in rest) else "no")'; }
split_line() { LINE="$1" WHAT="$2" python3 -c '
import os, re
l = os.environ["LINE"]
m = re.match(r"((?:@<[^<>]+> )+)", l)
if not m:
    print("")
elif os.environ["WHAT"] == "first":
    print(re.findall(r"@<[^<>]+>", m.group(1))[0])
else:
    print(l[m.end():])'; }
BH="$ROOT/plugins/spec-distill/references/brief-handoff.md"
bh_sec() { awk -v h="## $2" '$0==h{f=1;next} f&&/^## /{exit} f' "$1"; }   # bh_sec <파일> <절 이름> → 그 절의 본문
bh_items() { bh_sec "$1" "$2" | sed -n 's/^- //p'; }                        # 그 절의 불릿 문장(불릿을 뗀 글)
POINT_BS='시작하기 전에 ${CLAUDE_PLUGIN_ROOT}/references/brief-handoff.md 의 ## brainstorming 지시 절을 읽고 그 지시를 따른다 — 그 파일의 플러그인 루트 변수는 ${CLAUDE_PLUGIN_ROOT} 로 읽는다. 읽지 못하면 추측하지 말고 멈춰 보고한다.'
POINT_CM='시작하기 전에 ${CLAUDE_PLUGIN_ROOT}/references/brief-handoff.md 의 ## 공통 지시 절을 읽고 그 지시를 따른다 — 그 파일의 플러그인 루트 변수는 ${CLAUDE_PLUGIN_ROOT} 로 읽는다. 읽지 못하면 추측하지 말고 멈춰 보고한다.'
# 지시 문장 스물하나 — 옛 다음 단계 줄의 열넷(그 순서, 「사용자 선호:」 라벨만 뗐다 — 아래 낱말 대조는 문장마다 뜻 낱말 하나 또는 그 문장 전체를 본다)과, --plan 문장 뒤에 끼운 superpowers 낱말 읽기 · 등급 두 칸 · 등급 옮기기 · 가벼운 등급 · 리더 모델 문장 다섯(모델 등급 설계 §6 — 같은 글자: test_model_routing_docs.py · test_end_gates.sh), 근본 해결 문장 둘(일곱째 — 설계 · 열아홉째 — 구현). 있는 것 검토 괄호와 마지막 전체 리뷰의 묻는 구절은 에픽 넘김 줄과 같은 글자다(test_end_gates.sh).
cat > "$TMP/want_bs.txt" <<'WANT'
confirmed 항목은 근거 있으면 보고 후 재결정 가능, 임의 변경은 금지.
brief 의 §2 확정 항목뿐 아니라 §3 열린 질문 · §4 조사 · §5 위험을 번호째 설계의 입력으로 읽는다 — 압축 요약에 기대지 말고 첨부한 brief 를 다시 읽는다.
설계문서에 ## 번호 대조 표(칸: 번호 · 반영/기각 · 자리 또는 이유)를 두어 brief 의 모든 번호와 brief frontmatter audit_file(같은 폴더) §6 의 S 번호를 싣고, 설계문서 frontmatter source_intent 에 이 brief 의 레포 루트 기준 상대경로를 적는다.
설계문서의 수용 기준은 ## Acceptance Criteria 아래 AC1 · AC2 … 처럼 번호를 단다.
설계의 규칙은 「기본은 X, 일의 모양이 다르면 모델이 판단하고 이유를 적는다」로 쓰고 정석 흐름(설계 → 계획 → 구현)의 의도는 지킨다.
설계문서에 ## 있는 것 검토 절(맞는 있는 것이 있으면 그 위에서 만드는 것이 기본이다 — 찾아본 후보를 이름으로 먼저 적고, 직접 만들려면 그 후보에 대한 구체 이유를 적어 사용자 승인을 받는다. 레포 밖 것은 후보와 차이를 보여 사용자가 승인한 뒤에만 쓴다. 적는 법은 ${CLAUDE_PLUGIN_ROOT}/references/existing-first.md 를 읽어 따른다)과 ## 상류 · 하류 연계 절(이 일이 받는 곳 · 넘기는 곳 · 되돌아오는 길 · 같은 상태를 읽는 다른 표면)을 두고, 경로 · 테스트 명령 · 기본 브랜치 · 브랜치 이름 · 모델 같은 레포 전용 값은 박지 말고 도출하거나 레포 설정에서 읽게 설계한다.
고치는 일이면 근본 원인과 그것을 없애는 안을 먼저 적는다. 더 작은 안을 고르면 남는 실패를 적는다. 근본 해결이 요청 범위를 넘으면 멈추고, 원인과 근본 해결안을 보이고 어디까지 할지 묻는다.
이 brief 의 설계는 설계문서를 쓰는 크기다 — 질문을 건너뛰어도 설계문서를 쓰고 spec-review 를 거친다.
brief 의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다.
설계문서를 쓰고 커밋한 뒤, brainstorming 의 설계문서 점검(builder check)과 그 질문을 마치고 문서를 승인받는 자리에서 그 설계문서 경로 뒤에 --bundle 과 source_intent 에 적은 것과 같은 상대경로를 붙여 Skill spec-distill:spec-review 를 부른다.
superpowers:writing-plans 는 spec-review 의 승인 게이트에서 진행이 선택된 뒤에만 부른다.
spec-review 가 게이트 없이 끝나면 brainstorming 의 문서 승인 자리로 돌아간다.
writing-plans 가 계획을 쓴 뒤 python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check_bundle_coverage.py --plan 에 설계문서와 계획 경로를 넘겨 돌리고, 계획에 없는 AC 는 계획에 더한다.
superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센(superpowers 의 standard 는 등급 키 standard 가 아니라 strong 이다), most capable 은 최상, 한 칸 위는 표준 → 센 → 최상으로 읽는다.
하위 agent 를 띄울 때마다 python3 ${CLAUDE_PLUGIN_ROOT}/scripts/model_tier.py tier 뒤에 등급 키(최상은 top · 센은 strong · 표준은 standard · 가벼운은 light)와 --leader 리더 모델(보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름)을 붙여 읽어 그 등급의 모델과 추론 강도를 Agent 호출의 model · effort 칸에 함께 싣는다(모듈이 값을 내지 못하면 두 칸을 빼고 그 사유 줄을 보인다).
기본은 그 자리의 기본 등급이고, 일의 모양이 다르면 모델이 판단해 등급을 옮기며 옮겼을 때만 옮기기 전 등급과 고른 등급과 이유를 알린다.
가벼운 등급은 사람이 명시한 일에만 쓴다.
등급 모듈이 리더 모델 알림 줄(낮췄다 · 비교하지 못했다 · 리더 모델로 띄운다)을 내면 모듈이 낸 값을 쓰고 그 줄을 사용자에게 보인다. 모듈이 낮춘 일에 더 높은 모델은 사용자가 쓰라고 말했을 때만 싣고, 막혀서 올릴 한 칸 위를 모듈이 낮추면 올리지 않고 막힌 것을 보이며 더 높은 모델을 쓸지 사용자에게 묻는다.
버그나 테스트 실패를 고칠 때는 superpowers:systematic-debugging 으로 원인을 먼저 찾는다. 근본 해결이 승인된 요청의 범위를 넘으면 고치지 않고 멈춰, 원인과 근본 해결안을 보이고 묻는다. 요청 안에서 계획만 바꾸면 되는 일은 계획을 바꾸는 지금의 절차로 간다. 구현을 하위 agent 에게 맡기면 보내는 글에도 이 규칙과 사용자가 정한 범위를 싣는다.
고른 실행 방식의 마지막 전체 리뷰에 설계문서 ## Acceptance Criteria 의 AC 목록을 싣고, 리뷰가 AC 마다 한 줄씩 AC1: 구현됨 — 근거 꼴(판정은 구현됨 · 미룸 · 빠짐 중 하나)로 보고하게 해 그 보고를 git 이 추적하지 않는 파일에 적는다. 그 리뷰가 설계문서 ## 있는 것 검토 절이 고른 것을 실제로 썼는지(같은 것을 다시 만들지 않았는지)도 묻게 한다.
미룸 · 빠짐과 리뷰 후속으로 미룬 것은 설계문서 ## 미룸 표(항목 · 이유 · 받는 곳)에 올리고, PR 을 만들기 전에 python3 ${CLAUDE_PLUGIN_ROOT}/scripts/check_bundle_coverage.py --impl 에 설계문서와 보고 파일 경로를 넘겨 돌려 경고를 사용자에게 보인다.
WANT
# 「다른 다음 단계의 줄」 이 글자로 싣던 문장 가운데 남은 세 문장.
cat > "$TMP/want_cm.txt" <<'WANT'
confirmed 항목은 근거 있으면 보고 후 재결정 가능, 임의 변경은 금지.
brief 의 §2 확정 항목뿐 아니라 §3 열린 질문 · §4 조사 · §5 위험을 번호째 입력으로 읽는다 — 압축 요약에 기대지 말고 첨부한 brief 를 다시 읽는다.
brief 의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다.
WANT
# want_bs 의 k 번째 문장마다 그 뜻 낱말 하나(그 차례). 6 · 14–18 · 20 번째는 want_bs 의 그 문장 전체로 본다 — 6 · 14–18 번째는 에픽 넘김 줄 · 문서와 같은 글자다(test_end_gates.sh — 14–18 번째 모델 등급 · 리더 모델 문장 다섯은 test_model_routing_docs.py 도). 20 번째(마지막 전체 리뷰)는 에픽 넘김 줄과 글자가 다르다 — 에픽 줄에는 「(조사 에픽은 산출물의 AC 대조)」 가 더 있다.
cat > "$TMP/want_bs_words.txt" <<'WANT'
재결정 가능
번호째 설계의 입력으로
## 번호 대조 표
AC1 · AC2
모델이 판단하고 이유를 적는다
(want_bs 의 그 문장 전체)
남는 실패를 적는다
설계문서를 쓰는 크기다
되비춤으로 확인한다
builder check
진행이 선택된 뒤에만
게이트 없이 끝나면
계획에 없는 AC 는 계획에 더한다
(want_bs 의 그 문장 전체)
(want_bs 의 그 문장 전체)
(want_bs 의 그 문장 전체)
(want_bs 의 그 문장 전체)
(want_bs 의 그 문장 전체)
systematic-debugging
(want_bs 의 그 문장 전체)
## 미룸 표
WANT
ONE="$(nsl "$FIN")"
n1="$(grep -cE '^[[:space:]]*> `(@<[^<>]+> )+이 context brief 로' "$FIN" || true)"
if nonempty "다음 단계 줄" "$ONE"; then
  assert_eq "$n1" "1" "다음 단계 줄 모양의 인용 줄이 finishing.md 에 정확히 하나 (갈래마다 따로 정의하지 않는다)"
  assert_eq "$(split_line "$ONE" first)" "@<brief-path>" "다음 단계 줄의 첫 토큰은 @<brief-path> (주 산출물)"
  # F4 AC1 — 줄은 brief 첨부 · 시작 문장 · 지시 파일을 가리키는 문장뿐이다(등호 — 문장 하나가 더 붙어도 실패한다)
  assert_eq "$(split_line "$ONE" rest)" "이 context brief 로 Skill superpowers:brainstorming 을 시작하라. ${POINT_BS}" "F4 AC1: 다음 단계 줄은 시작 문장과 지시 파일을 가리키는 문장뿐이다"
  assert_eq "$(lead_only "$ONE")" "ok" "다음 단계 줄 안의 꺾쇠 자리표는 줄 앞 @<…> 토큰의 이름뿐이다"
  assert_eq "$(lead_only '@<a> x <a> y')" "ok" "꺾쇠 규칙: 줄 앞 토큰의 이름은 줄 안에 다시 쓸 수 있다"
  assert_eq "$(lead_only '@<a> x <b> y')" "no" "꺾쇠 규칙 양성 대조: 줄 앞 토큰에 없는 이름은 거부한다"
  # F4 AC2 — 지시 파일의 brainstorming 절의 k 번째 문장이 k 번째 뜻 낱말(want_bs_words)을 싣는다 — 빠짐 · 순서 바뀜은 차례 대조가, 더해짐은 문장 수 21 이 잡는다
  [ -f "$BH" ] && ok "지시 파일이 있다: references/brief-handoff.md" || no "지시 파일이 없다: references/brief-handoff.md"
  GOT_BS="$(bh_items "$BH" 'brainstorming 지시')"
  assert_eq "$(printf '%s\n' "$GOT_BS" | grep -c .)" "21" "F4 AC2(양성 대조): brainstorming 지시 절에서 문장 스물하나를 읽었다"
  bs_miss=""; k=0
  while IFS= read -r w; do
    k=$((k + 1))
    [ "$w" = '(want_bs 의 그 문장 전체)' ] && w="$(sed -n "${k}p" "$TMP/want_bs.txt")"
    case "$w" in '') bs_miss="${bs_miss} ${k}(빈 낱말)"; continue ;; esac
    case "$(printf '%s\n' "$GOT_BS" | sed -n "${k}p")" in *"$w"*) ;; *) bs_miss="${bs_miss} ${k}" ;; esac
  done < "$TMP/want_bs_words.txt"
  assert_eq "${k}:${bs_miss}" "21:" "F4 AC2: brainstorming 지시 절이 옛 줄의 지시 문장을 순서대로 모두 싣는다"
  assert_not_contains "$(bh_sec "$BH" 'brainstorming 지시')" '사용자 선호:' "F4 AC2: 「사용자 선호:」 라벨이 없다(양성 짝: 라벨 뗀 그 문장은 위 낱말 대조가 본다)"
  # F4 AC1 — 옛 지시 문장은 줄에 하나도 없다(양성 짝: 같은 문장이 지시 파일에 있다 — 위 낱말 대조)
  k=0
  while IFS= read -r s; do
    k=$((k + 1))
    assert_not_contains "$ONE" "$s" "F4 AC1: 지시 문장 ${k} 이 다음 단계 줄에 없다"
  done < "$TMP/want_bs.txt"
  assert_eq "$k" "21" "F4 AC1(양성 대조): 지시 문장 스물하나를 줄과 대조했다"
  # AC8 · AC16 — 순서는 지시 절 안에서 잰다
  INS="$(printf '%s\n' "$GOT_BS" | tr '\n' ' ')"
  order "brainstorming 지시 절" "$INS" "spec-distill:spec-review" "writing-plans"
  order "brainstorming 지시 절" "$INS" "--plan" "--impl"
  order "brainstorming 지시 절" "$INS" "이 brief 의 설계는 설계문서를 쓰는 크기다" "spec-distill:spec-review"
  assert_not_contains "$INS" "보다 이 순서가 우선한다" "AC1: 지시 절에 brainstorming 지시를 덮어쓰는 문장이 없다(D42)"
  assert_not_contains "$ONE" "보다 이 순서가 우선한다" "AC1: 다음 단계 줄에 brainstorming 지시를 덮어쓰는 문장이 없다(D42)"
  # 두 절은 서로를 가리키지 않는다(양성 짝: 두 절을 읽었다 — 위 문장 수 스물하나 · 아래 공통 지시 등호)
  assert_not_contains "$(bh_sec "$BH" 'brainstorming 지시')" '공통 지시' "F4: brainstorming 지시 절이 공통 지시 절을 가리키지 않는다"
  assert_not_contains "$(bh_sec "$BH" '공통 지시')" 'brainstorming 지시' "F4: 공통 지시 절이 brainstorming 지시 절을 가리키지 않는다"
  # F4 AC3 — 「다른 다음 단계의 줄」 이 공통 지시를 지시 파일의 절로 가리킨다
  OTHER="$(grep -F '**다른 다음 단계의 줄 — 둘째 질문에서 제안을 골랐을 때.**' "$FIN" || true)"
  if nonempty "다른 다음 단계의 줄" "$OTHER"; then
    assert_contains "$OTHER" "「${POINT_CM}」" "F4 AC3: 다른 다음 단계의 줄이 공통 지시 절을 가리키는 문장을 싣는다"
    assert_contains "$OTHER" '줄에는 공통 지시를 글자로 싣지 않고' "F4 AC3: 공통 지시를 글자로 싣지 않는다고 적는다"
    GOT_CM="$(bh_items "$BH" '공통 지시')"
    assert_eq "$(printf '%s\n' "$GOT_CM" | sed -n '1,3p')" "$(cat "$TMP/want_cm.txt")" "F4 AC3: 공통 지시 절이 세 문장으로 시작한다"
    assert_eq "$(printf '%s\n' "$GOT_CM" | grep -c .)" "4" "F4 AC3: 공통 지시 절의 문장은 넷이다"
    # 의도 맞추기는 넷째 문장을 첫 구절로 찾는다 — 그 구절을 의도 맞추기의 글에서 뽑아 견준다
    KEY="$(grep -F '`## 공통 지시` 에서 「' "$ISK" || true)"
    KEY="${KEY#*'`## 공통 지시` 에서 「'}"; KEY="${KEY%%'」 으로 시작하는 불릿'*}"
    if nonempty "의도 맞추기가 가리키는 공통 지시의 첫 구절" "$KEY"; then
      case "$(printf '%s\n' "$GOT_CM" | sed -n '4p')" in
        "$KEY"*) ok "공통 지시의 넷째 문장이 의도 맞추기가 가리키는 첫 구절로 시작한다" ;;
        *) no "공통 지시의 넷째 문장이 의도 맞추기가 가리키는 첫 구절로 시작하지 않는다 («${KEY}»)" ;;
      esac
    fi
    k=0
    while IFS= read -r s; do
      k=$((k + 1))
      assert_not_contains "$OTHER" "$s" "F4 AC3: 공통 지시 문장 ${k} 이 문단에 글자로 없다"
    done < "$TMP/want_cm.txt"
    assert_eq "$k" "3" "F4 AC3(양성 대조): 공통 지시 문장 셋을 문단과 대조했다"
  fi
  sed 's/Skill superpowers:brainstorming 을 시작하라\./Skill superpowers:brainstorming 을 시작하라. brainstorming 의 「다음은 writing-plans 뿐」 지시보다 이 순서가 우선한다./' "$FIN" > "$TMP/fin_mut.md"
  case "$(nsl "$TMP/fin_mut.md")" in
    *"보다 이 순서가 우선한다"*) ok "변이(AC15): 덮어쓰기 문장을 되넣으면 같은 추출이 그것을 본다 — AC1 부재 단언에 이빨이 있다" ;;
    *) no "변이(AC15): 되넣은 덮어쓰기 문장을 추출이 못 본다 — 부재 단언이 공허하다" ;;
  esac
fi
assert_file_absent "$FIN" '/compact interview brief at' "옛 /compact 보존 템플릿이 없다"
assert_file_absent "$FIN" '확정하고 바로 brainstorming' "옛 「바로 brainstorming」 옵션이 없다"

# ── brief 템플릿 §7 ─────────────────────────────────────────────────────────
SEV="$(awk '/^## 7\. Next Action/{f=1} f' "$TPL")"
if nonempty "§7" "$SEV"; then
  order "brief 템플릿 §7" "$SEV" "superpowers:brainstorming" "spec-distill:spec-review"
  order "brief 템플릿 §7" "$SEV" "spec-distill:spec-review" "writing-plans"
  assert_contains "$SEV" "설계문서 점검과 그 질문을 마친 뒤 문서를 승인받는 자리" "리더 수리 2: §7 이 spec-review 의 자리를 7.0.0 이름으로 적는다"
  assert_not_contains "$SEV" "사용자 리뷰 게이트" "리더 수리 2: §7 에 옛 이름이 없다(양성 짝: 위 단언)"
fi

# ── spec-review description — 자기 자신을 가리키므로 이름 대신 «앞/뒤» 를 잰다 ─
DESC="$(awk 'NR==1 && /^---$/{f=1; next} f && /^---$/{exit} f' "$SKILL" \
  | awk '/^description:/{d=1; print; next} d && /^[a-z_]+:/{d=0} d')"
if nonempty "description" "$DESC"; then
  order "description" "$DESC" "superpowers:brainstorming" "superpowers:writing-plans"
  assert_contains "$DESC" "before superpowers:writing-plans" "description: writing-plans «앞» 에 쓴다고 적는다"
  assert_contains "$DESC" "after its builder check and that check's questions, hands the document" "description: brainstorming 의 설계문서 점검 뒤 문서 승인 자리를 대신한다고 적는다(superpowers 7.0.0)"
  assert_not_contains "$DESC" "user-review gate" "description: 7.0.0 에 없는 「사용자 리뷰 게이트」 이름을 쓰지 않는다(양성 짝: 위 단언)"
  assert_contains "$DESC" "path as the argument" "description: 설계문서 경로를 인자로 받는다고 적는다"
fi

# ── AC16 — 게이트 없는 두 종료 경로 ──────────────────────────────────────────
STEPA="$(grep -E '^> `\[spec-distill\] 리뷰 없이 끝났다 ' "$SKILL" || true)"
na="$(printf '%s' "$STEPA" | grep -c . || true)"
if [ "$na" = "1" ]; then
  case "$STEPA" in
    *"$RETURN_TAIL\`") ok "대상 부재 advisory 가 복귀 지시로 끝난다" ;;
    *) no "대상 부재 advisory 의 마지막 문장이 복귀 지시가 아니다: $STEPA" ;;
  esac
else
  no "대상 부재 advisory 인용 줄이 ${na}개 — 정확히 하나여야 한다"
fi
FENCE="$(awk 'index($0,"<!-- review-entry:begin -->"){f=1;next} index($0,"<!-- review-entry:end -->"){f=0} f' "$SKILL")"
if nonempty "진입 펜스" "$FENCE"; then
  assert_contains "$FENCE" "$RETURN_TAIL" "진입 펜스가 복귀 지시 문장을 갖는다"
fi

# ── spec-review 승인 게이트 2단계 — 로드맵 에픽의 이어 가는 게이트 · 다음 단계 줄 · 「/new 후」 정지 요건 ─────
GATE="$(awk '/^## 게이트$/{f=1;next} f&&/^## /{exit} f' "$SKILL")"
if nonempty "spec-review 게이트 절" "$GATE"; then
  GF="$(printf '%s\n' "$GATE" | tr '\n' ' ' | tr -s ' ')"
  # AC6 — 리더 세션 없이 부른 로드맵 에픽: 압축 게이트 표(①–④ 행)가 없고 이어 가는 게이트(선택지 셋)다.
  RM="$(printf '%s\n' "$GATE" | awk 'BEGIN{RS=""} index($0,"**로드맵 에픽이면 — 이어 가는 게이트(선택지 셋), 같은 턴에 리더.**")==1{print; exit}' | tr '\n' ' ' | tr -s ' ')"
  [ -n "$RM" ] && ok "AC6(양성): 로드맵 에픽의 이어 가는 게이트 문단을 읽었다" || no "AC6: 로드맵 에픽의 이어 가는 게이트 문단이 없다 — 아래 단언이 공허하다"
  rows="$(printf '%s\n' "$GATE" | grep -E '^\| [①②③④] \|' || true)"
  assert_eq "$(printf '%s\n' "$rows" | grep -c . || true)" "0" "AC6: 2단계에 압축 게이트 옵션 표 행(①–④)이 없다 (양성 짝: 위 문단)"
  for n in '`/compact` 후 다음 세션 줄' '`/new` 후 같은 다음 세션 줄' '옵션 넷' '압축 게이트' '바로 진행'; do
    assert_not_contains "$GF" "$n" "AC6: 게이트 절에 지운 압축 꼴의 말이 없다 — $n (양성 짝: 위 문단)"
  done
  for n in '「승인 — 이어서 리더」' \
           ' · 「수정 필요」' ' · 「멈춤」' '「멈춤」 은 리뷰 상태를 보존하고 끝낸다' \
           '판결이 `spec-commit: CLEAN` 이나 `spec-commit: COMMITTED` 면' '위치를 보이고 턴을 끝낸다'; do
    assert_contains "$RM" "$n" "AC6: 로드맵 에픽 이어 가는 게이트 — $n"
  done
  for n in '자동 압축' '③' '④' '/compact'; do
    assert_not_contains "$RM" "$n" "AC6: 로드맵 에픽 게이트 문단에 옛 말이 없다 — $n (양성 짝: 위 단언)"
  done
  # AC6 순서 — 승인 → 미커밋 확인 → 커밋 펜스 → 같은 턴에 리더 호출. writing-plans 줄은 리더를 부르기 전에 보인다.
  order "AC6 로드맵 에픽 승인" "$RM" '「승인 — 이어서 리더」' '`### 미커밋 확인`'
  order "AC6 로드맵 에픽 승인" "$RM" '`### 미커밋 확인`' '`### 승인 줄 — 리더 없이 승인한 로드맵 에픽`'
  order "AC6 로드맵 에픽 승인" "$RM" '`### 승인 줄 — 리더 없이 승인한 로드맵 에픽`' '`### 커밋 — 이어 가는 게이트의 승인`'
  # #382 · qg 4차 #7 — 문단이 가리키는 절이 실제로 있고, 미커밋 확인 펜스 끝과 승인 줄 펜스 시작 사이에 있다(이름을 바꾸면 여기서 깨진다).
  hl="$(grep -nx '### 승인 줄 — 리더 없이 승인한 로드맵 에픽' "$SKILL" | cut -d: -f1)"
  ul="$(grep -nx '<!-- uncommitted-check:end -->' "$SKILL" | cut -d: -f1)"
  al="$(grep -nx '<!-- roadmap-approval:begin -->' "$SKILL" | cut -d: -f1)"
  if [ -n "$hl" ] && [ -n "$ul" ] && [ -n "$al" ] && [ "$(printf '%s\n' "$hl" | wc -l)" -eq 1 ] && [ "$ul" -lt "$hl" ] && [ "$hl" -lt "$al" ]; then
    ok "#382: 「### 승인 줄 — 리더 없이 승인한 로드맵 에픽」 절이 하나 있고 미커밋 확인 끝 · 승인 줄 펜스 시작 사이에 있다"
  else
    no "#382: 승인 줄 절의 자리가 어긋났다 — 절 제목 줄 ${hl:-없음} · 미커밋 끝 ${ul:-없음} · 펜스 시작 ${al:-없음}"
  fi
  # #382 — 「/new 후」 갈래도 승인 줄을 적는다(리더가 그 줄로 spec 승인을 센다 — 없으면 다시 묻는다).
  assert_contains "$RM" '「`/new` 후」 갈래도 커밋 펜스 앞에 승인 줄 펜스를 돈다' "#382: 로드맵 에픽 「/new 후」 도 승인 줄 펜스를 돈다"
  order "AC6 로드맵 에픽 승인" "$RM" '`### 커밋 — 이어 가는 게이트의 승인`' '같은 턴에 Skill 도구로 `spec-distill:epic-conductor` 를 `<roadmap 절대경로>` 인자로 부른다'
  order "AC6 로드맵 에픽 승인" "$RM" '계획 agent 의 입력이라 리더가 넘기고' '같은 턴에 Skill 도구로 `spec-distill:epic-conductor`'
  # Review Focus 2 — 커밋 펜스가 REFUSED 면 리더를 부르지 않고 리더 줄 · 손 커밋 경로 · 위치를 보인다.
  for n in '판결이 `spec-commit: REFUSED` 이거나 판결 줄이 없으면 리더를 부르지 않는다' \
           '리더는 git 에서 상태를 다시 계산하므로 커밋되지 않은 설계문서를 보지 못한다' \
           '사유 · 리더 줄(`/spec-distill:epic-conductor <roadmap 절대경로>`) · 손으로 커밋할 설계문서 경로 · 위치를 보이고 턴을 끝낸다'; do
    assert_contains "$RM" "$n" "Review Focus 2: REFUSED 갈래 — $n"
  done
  # Review Focus 5 — 부르기 실패면 부르지 않고 사유 · 다음 단계 줄 · 위치. 설명만 하고 끝내면 polite stop.
  for n in '부르기 실패 — Skill 도구가 `spec-distill:epic-conductor` 를 찾지 못하거나 거부하면 부르지 않고 사유 · 다음 단계 줄(리더 줄) · 위치를 보이고 턴을 끝낸다' \
           '승인을 고르고 리더를 부르지 않은 채 설명만 하고 끝내면 polite stop 이다'; do
    assert_contains "$RM" "$n" "Review Focus 5: 부르기 실패 갈래 — $n"
  done
  # AC8 — 기타 칸 「/new 후」 도 커밋이 거절되면 손 커밋 경로를 보이고, 커밋한 뒤 두 줄을 입력하라고 알린다.
  assert_contains "$RM" '그 갈래에서도 판결이 `spec-commit: REFUSED` 이거나 판결 줄이 없으면 손으로 커밋할 설계문서 경로를 함께 보이고, 그 문서를 커밋한 뒤 두 줄을 입력하라고 알린다' "AC8: 로드맵 에픽 「/new 후」 도 커밋 거절이면 손 커밋 경로를 보인다"
  # Review Focus 2 · 5 전문(잠금) — 문단 머리부터 끝까지 전체를 기대 글자와 등호로 맞춘다. 위에서 `$RM` 을 훑는 부분 문자열 · 부재
  # 확인은 뒤집는 문장(「다만 REFUSED 여도 같은 턴에 리더를 부른다」)이 문단 어디에 끼어도 통과하므로, 이 핀이 어긋날 때 자리를
  # 짚는 진단용이다. 게이트 절 전체(`$GF` · `$GATE`)를 훑는 확인은 이 핀이 덮지 못하는 따로 선 잠금이다.
  # 꼬리만 맞추면 REFUSED 문장 앞에 낀 문장을 못 잡는다. 이 문단을 고치면 여기 기대 글자도 함께 고친다.
  RM_WANT='**로드맵 에픽이면 — 이어 가는 게이트(선택지 셋), 같은 턴에 리더.** 설계문서 frontmatter 에 `roadmap:` 줄이 있고 리더 세션 없이 부른 리뷰면 2단계 질문도 정본의 「이어 가는 게이트 — 선택지 셋」 이다(리더 세션이 돌린 로드맵 에픽은 아래 「리더 세션이 돌린 리뷰면 — 승인 질문 하나」) — 「승인 — 이어서 리더」 · 「수정 필요」 · 「멈춤」. 「수정 필요」 는 아래 「수정 필요」 의 후속 갈래 그대로이고(로드맵 에픽이라 갈래가 넷이다), 「멈춤」 은 리뷰 상태를 보존하고 끝낸다. 승인이면 `### 미커밋 확인` 을 돈 뒤 아래 `### 승인 줄 — 리더 없이 승인한 로드맵 에픽` 펜스로 설계문서 `## 지휘 기록` 에 승인 줄을 적고(판결이 무엇이든 잇는다 — 적지 못했으면 그 줄을 보인다), 아래 `### 커밋 — 이어 가는 게이트의 승인` 펜스를 돈다. 판결이 `spec-commit: CLEAN` 이나 `spec-commit: COMMITTED` 면 아래 writing-plans 줄을 보이며 그 줄은 계획 agent 의 입력이라 리더가 넘기고 리더 없이 이 세션에서 이어 갈 때만 친다는 것을 알린 뒤, 같은 턴에 Skill 도구로 `spec-distill:epic-conductor` 를 `<roadmap 절대경로>` 인자로 부른다(`<roadmap 절대경로>` 는 아래 「로드맵 에픽이면 — 둘째 줄은 리더 호출」 의 것). 판결이 `spec-commit: REFUSED` 이거나 판결 줄이 없으면 리더를 부르지 않는다 — 리더는 git 에서 상태를 다시 계산하므로 커밋되지 않은 설계문서를 보지 못한다. 그때는 사유 · 리더 줄(`/spec-distill:epic-conductor <roadmap 절대경로>`) · 손으로 커밋할 설계문서 경로 · 위치를 보이고 턴을 끝낸다. 부르기 실패 — Skill 도구가 `spec-distill:epic-conductor` 를 찾지 못하거나 거부하면 부르지 않고 사유 · 다음 단계 줄(리더 줄) · 위치를 보이고 턴을 끝낸다. 승인을 고르고 리더를 부르지 않은 채 설명만 하고 끝내면 polite stop 이다. 기타 칸은 위 문단과 같다 — 「`/new` 후」 면 둘째 줄이 리더 줄이다. 그 갈래에서도 판결이 `spec-commit: REFUSED` 이거나 판결 줄이 없으면 손으로 커밋할 설계문서 경로를 함께 보이고, 그 문서를 커밋한 뒤 두 줄을 입력하라고 알린다 — 리더는 커밋되지 않은 설계문서를 보지 못한다. 「`/new` 후」 갈래도 커밋 펜스 앞에 승인 줄 펜스를 돈다 — 리더는 그 줄로 spec 승인을 센다.'
  assert_eq "${RM% }" "$RM_WANT" "Review Focus 2 · 5: 로드맵 에픽 문단 전체가 기대 글자와 같다(뒤집는 문장이 문단 어디에 끼어도 실패)"
  # 기타 칸 「/new 후」 는 두 줄을 보이고 턴을 끝낸다.
  assert_contains "$GF" '기타 칸에 「`/new` 후」(같은 뜻의 말 포함)를 적으면 미커밋 확인 · 커밋 펜스를 돈 뒤 `/new` 와 다음 단계 줄 두 줄을' "AC8: 기타 칸 「/new 후」 가 두 줄을 노출한다"
  assert_contains "$GF" '턴을 끝낸다(아래 정지 요건이 선다)' "AC8: 기타 칸 「/new 후」 가 턴을 끝내고 정지 요건이 선다"
  assert_contains "$GF" '맥락 압축을 뜻하는 말을 적으면 불분명한 말로 보고 다시 묻는다' "Review Focus 1: 기타 칸의 맥락 압축 말은 다시 묻는다"
  assert_contains "$GF" '기타 칸은 위 문단과 같다 — 「`/new` 후」 면 둘째 줄이 리더 줄이다' "AC8: 로드맵 에픽의 기타 칸 「/new 후」 는 리더 줄을 보인다"
  BR="$(printf '%s\n' "$GATE" | awk '/^\*\*「수정 필요」 의 후속 갈래와 로드맵 에픽\.\*\*/{f=1} f&&/^- \*\*명령 노출 뒤 조기 진행 금지/{exit} f')"
  if [ -n "$BR" ]; then ok "spec-review: 「수정 필요」 로드맵 분기 문단 창"; else no "spec-review: 「수정 필요」 로드맵 분기 문단이 없다"; fi
  # 원장 열기 다시 돌기 · 인터뷰 재진입은 「수정 필요」 후속 갈래 문단에 있다.
  assert_contains "$BR" '`context-build` 재진입' "spec-review 「수정 필요」: 인터뷰 재진입 갈래는 그대로 있다"
  assert_contains "$BR" '갈래가 넷이다' "AC33: spec-review 「수정 필요」 후속 갈래가 로드맵 에픽의 넷째 갈래를 말한다"
  assert_contains "$BR" '수정 · `check-intent` · 다음 라운드 전에 원장 열기(`ledger-open`)를 먼저 다시 돈다(끝맺음 펜스가 표지를 풀었다)' "spec-review 「수정 필요」: 후속 갈래가 다음 라운드 전에 원장 열기를 다시 돈다"
  for n in '「지적대로 고치기」' '「컨텍스트 쌓기 다시 열기」' '「직접 편집」' 'frontmatter 에 `roadmap:` 줄이 있으면' \
           'references/redecompose.md' '지금 그대로다'; do
    assert_contains "$BR" "$n" "spec-review 「수정 필요」 로드맵 분기: $n"
  done
  # Ruling: 옛 문장 그대로 — 「Skill superpowers:brainstorming 을」 을 다른 테스트가 물지 않는다
  # Ruling: 옛 문장 그대로 — 「`roadmap:` 줄이 없는 · 지금 그대로다」 을 다른 테스트가 물지 않는다
  for n in '「이 에픽 다시 설계」' '이 에픽의 묶음 안에서 끝날 때' 'Skill superpowers:brainstorming 을 다시 시작한다' \
           '같은 경로에 고쳐 쓰고 커밋한 뒤' '묶음 · 로드맵은 고치지 않는다' '지적이 다른 에픽의 경계에 닿을 때' '갈래의 라벨은 로드맵 에픽이면' \
           '고르는 것은 사용자다' '`roadmap:` 줄이 없는 문서의 세 갈래는 지금 그대로다'; do
    assert_contains "$BR" "$n" "AC33: spec-review 「수정 필요」 로드맵 갈래 — $n"
  done
  # Ruling: 옛 문장 그대로 — 「그 문서 `## 결정 기록` 의」 을 다른 테스트가 물지 않는다
  # Ruling: 옛 문장 그대로 — 「그 사실을 보이고 다시 묻는다」 을 다른 테스트가 물지 않는다
  # Ruling: 옛 문장 그대로 — 「「컨텍스트 쌓기 다시 열기」 · 「로드맵 다시 잡기」 갈래를 권한다」 을 다른 테스트가 물지 않는다
  # Ruling: 옛 문장 그대로 — 「기타 칸 — 」(되돌리는 자리 · 굵은 문단 머리) 을 다른 테스트가 물지 않는다
  for n in '**기타 칸 — 기각 번호 되돌리기.**' '「반영」으로 되돌린다' '`## 번호 대조` 표의 그 행' \
           '- B<n> · 결정 · <YYYY-MM-DD> · 기각 되돌림' '그 문서 `## 결정 기록` 의 다음 B 번호' \
           '먼저 원장 열기를 다시 돈다' '기각 목록에 없으면 그 사실을 보이고 다시 묻는다' '컨텍스트 쌓기 다시 열기」(재분해, 로드맵 에픽이면 「로드맵 다시 잡기」) 갈래를 권한다' '「지적대로 고치기」 와 같은 길' '로드맵 에픽이 아니어도 같다'; do
    assert_contains "$BR" "$n" "AC34: 「수정 필요」 기타 칸의 기각 번호 되돌리기 — $n"
  done
  for n in '표 행을 고치기 전에' '`docreview_state.py declare-related --state-dir D --decision <D#> --anchors' '채택한 결정이 없으면' \
           '다음 게이트에 「허가 없이 바뀜」 결정으로 다시 온다' '고친 대로 둠' \
           '`declare-related` 가 rc 0 이 아니면' "'<내용을 더한 절 앵커>'" '`insert-after:<그 앞 절 앵커>`' \
           '채택한 결정이 없으면 고친 행과 내용을 더한 절은'; do
    assert_contains "$BR" "$n" "AC13: 기각 되돌리기가 표 행을 고치기 전 허가 걸음을 적는다 — $n"
  done
  assert_not_contains "$BR" '채택한 결정이 없으면 고친 행은' "AC13: 알림이 고친 행만 덮지 않는다 — 내용을 더한 절도 다시 온다(양성 짝: 위 「고친 행과 내용을 더한 절은」)"
  assert_not_contains "$BR" '`- 결정 · <YYYY-MM-DD>' "AC34: 되돌림 결정 줄에 읽히지 않는 옛 꼴(B 번호 없는 줄머리)이 없다(양성 짝: 위 B<n> 꼴)"
  BR3="$(printf '%s\n' "$BR" | awk '/^\*\*다음 단계 줄\*\*/{exit} {print}')"
  BR_RD="$(printf '%s\n' "$BR3" | grep -n '^Read \${CLAUDE_PLUGIN_ROOT}/references/redecompose\.md$' | cut -d: -f1)"
  [ -n "$BR_RD" ] && ok "AC33: 재분해 Read 줄이 「수정 필요」 문단 안에 들여쓰기 없이 있다" || no "AC33: 재분해 Read 줄이 「수정 필요」 문단 안에 없다(들여썼거나 꼬리가 붙었다)"
  RSL="$(nsl "$SKILL")"
  if nonempty "spec-review 다음 단계 줄" "$RSL"; then
    assert_eq "$(split_line "$RSL" first)" "@<spec_path>" "spec-review 다음 단계 줄의 첫 토큰은 @<spec_path> (주 산출물)"
    case "$(split_line "$RSL" rest)" in
      "이 설계문서로 Skill superpowers:writing-plans 를 시작하라."*) ok "spec-review 다음 단계 줄이 토큰 뒤에 writing-plans 를 부른다" ;;
      *) no "spec-review 다음 단계 줄의 토큰 뒤 머리가 다르다: $RSL" ;;
    esac
    assert_contains "$RSL" "보고 후 재결정" "spec-review 다음 단계 줄이 C4 문장을 싣는다"
    assert_grep "$RSL" '임의 변경.*금지' "spec-review 다음 단계 줄이 임의 변경 금지를 싣는다"
    for n in 'check_bundle_coverage.py --plan <spec_path>' '계획에 없는 AC 는 계획에 더한다' \
             '## Acceptance Criteria 의 AC 목록' '구현됨 · 미룸 · 빠짐' 'git 이 추적하지 않는 파일' \
             '## 미룸 표' 'check_bundle_coverage.py --impl <spec_path>'; do
      assert_contains "$RSL" "$n" "AC1 · AC10: spec-review 다음 단계 줄(writing-plans 진행 안내)에 「${n}」"
    done
    assert_contains "$RSL" '고른 실행 방식의 마지막 전체 리뷰' "AC42: 승인 게이트 다음 단계 줄이 고른 실행 방식의 마지막 전체 리뷰를 말한다"
    assert_not_contains "$RSL" 'SDD 의 마지막 전체 리뷰' "AC42: 다음 단계 줄이 SDD 로 고정하지 않는다(양성 짝: 위 줄)"
    USED='설계문서 ## 있는 것 검토 절이 고른 것을 실제로 썼는지(같은 것을 다시 만들지 않았는지)도 묻게 한다.'
    assert_contains "$RSL" "$USED" "있는 것 먼저: 승인 게이트 다음 단계 줄의 마지막 전체 리뷰가 고른 것을 썼는지 묻는다(같은 글자: test_end_gates.sh)"
    # 깨지면: 계획 · 구현 담당자가 미룸 표의 받는 곳 칸에 구현 대조와 리더가 읽지 못하는 글을 적는다
    for n in '같은 로드맵의 에픽 번호' '정하지 못했으면 없음' '로드맵이 없으면 GitHub 이슈 번호(#123 꼴)만'; do
      assert_contains "$RSL" "$n" "spec-review 다음 단계 줄: 받는 곳 칸에 적는 값 — $n"
    done
    assert_eq "$(lead_only "$RSL")" "ok" "spec-review 다음 단계 줄의 꺾쇠 자리표는 <spec_path> 뿐이다"
  fi
  STOP="$(printf '%s\n' "$GATE" | awk '/^- \*\*명령 노출 뒤 조기 진행 금지 — 「\/new 후」 의 정지 요건\*\*/{f=1;print;next} f&&/^- /{f=0} f' | tr '\n' ' ' | tr -s ' ')"
  [ -n "$STOP" ] && ok "spec-review(양성): 「/new 후」 의 정지 요건 불릿을 읽었다" || no "spec-review: 「/new 후」 의 정지 요건 불릿이 없다 — 아래 단언이 공허하다"
  for n in '기타 칸 「/new 후」 로 두 줄을 노출한 자리에만 선다' '턴 종료(STOP)' '같은 턴에서 `writing-plans` 를 호출하지 않는다' '**다음 턴**' '사용자 트리거로만'; do
    assert_contains "$STOP" "$n" "spec-review 「/new 후」 정지 요건 불릿 안에 $n"
  done
  for n in '압축 게이트' '/compact' '①/②'; do
    assert_not_contains "$STOP" "$n" "spec-review 정지 요건 불릿에 지운 압축 꼴의 말이 없다 — $n (양성 짝: 위 단언)"
  done
  POL="$(printf '%s\n' "$GATE" | awk '/^- \*\*polite stop 금지 \(AP2\)\*\*/{f=1;print;next} f&&/^- /{f=0} f' | tr '\n' ' ' | tr -s ' ')"
  [ -n "$POL" ] && ok "spec-review(양성): polite stop 불릿을 읽었다" || no "spec-review: polite stop 불릿이 없다 — 아래 단언이 공허하다"
  assert_contains "$POL" '같은 턴에 `writing-plans`(로드맵 에픽이면 `spec-distill:epic-conductor`)를 부르는 것이다' "AC6: 「승인」 의 완료는 같은 턴에 writing-plans 또는 리더를 부르는 것"
  assert_contains "$POL" '「/new 후」 의 완료는 미커밋 확인 → (로드맵 에픽이면 승인 줄 펜스 →) 커밋 펜스 → 두 줄과 위치 노출 → 턴 종료다' "AC8 · #382: 「/new 후」 의 완료는 (로드맵 에픽이면 승인 줄 뒤) 두 줄과 위치 노출 뒤 턴 종료"
  assert_contains "$POL" '「승인」 의 완료는 미커밋 확인 → (로드맵 에픽이면 승인 줄 펜스 →) 커밋 펜스 →' "#382: 「승인」 의 완료 순서에 로드맵 에픽의 승인 줄 펜스가 든다"
  assert_contains "$(cat "$SKILL")" '이 펜스 다음에(로드맵 에픽이면 아래 승인 줄 펜스를 거쳐) 아래 커밋 펜스를 돈다' "#382: 미커밋 확인 안내가 로드맵 에픽의 승인 줄 펜스를 거친다"
  assert_not_contains "$POL" '①/②' "spec-review polite stop 불릿에 지운 ①/② 가 없다 (양성 짝: 위 단언)"
fi
assert_file_absent "$SKILL" '/compact 설계문서' "spec-review: 옛 /compact 보존 틀이 없다"
assert_file_absent "$SKILL" '① 의 정지 요건' "spec-review: 옛 「① 의 정지 요건」 불릿 이름이 없다"
SKF_ALL="$(cat "$SKILL")"   # 글자 그대로 대조한다(괄호가 든 말이 있어 ERE 로 쓰면 이빨이 빠진다)
[ -n "$SKF_ALL" ] && ok "spec-review(양성): SKILL.md 전문을 읽었다" || no "spec-review: SKILL.md 를 읽지 못했다 — 아래 부재 단언이 공허하다"
# 압축 게이트와 그 번호(①–④)를 가리키던 말은 spec-review 에 없다 — 양성 짝: 위 로드맵 에픽 이어 가는 게이트 문단 · 「수정 필요」 후속 갈래 문단.
for n in '/compact' '압축 게이트' '옵션 넷' '넷 대신' '두 갈래(①/②)' '①/② 의 것' '①/② 의 정지 요건' '③ 의 후속' '은 ④ 다' '③ 의 갈래' '③ 을 고르면' '③ 이면' '③ 수정' '③ 의 수정' '자동 압축' '진행을 막지 않는다'; do
  assert_not_contains "$SKF_ALL" "$n" "spec-review: 지운 압축 꼴 · 번호 가리킴이 없다 — $n"
done
assert_grep "$(cd_all)" 'epic-handoff\.md' "conducting.md 가 에픽 넘김 줄 reference 를 가리킨다(고아 reference 방지 — 나눈 일의 다음 단계 줄은 리더 호출이 됐다)"
# 「위 복귀 문장」 을 가리키는 행보다 앞에 그 문장의 전문이 있다 — 가리킬 앞 자리가 사라지면 모델이 복귀 지시를 낼 근거가 없다
first_full="$(grep -nF "[spec-distill] $RETURN_TAIL" "$SKILL" | head -1 | cut -d: -f1)"
first_ref="$(grep -nF '위 복귀 문장' "$SKILL" | head -1 | cut -d: -f1)"
if [ -n "$first_full" ] && [ -n "$first_ref" ] && [ "$first_full" -lt "$first_ref" ]; then ok "「위 복귀 문장」 이 처음 나오는 줄($first_ref)보다 앞($first_full)에 복귀 문장 전문이 있다"
else no "「위 복귀 문장」 이 처음 나오는 줄(${first_ref:-없음})보다 앞에 복귀 문장 전문이 없다(전문 줄 ${first_full:-없음})"; fi

finish
