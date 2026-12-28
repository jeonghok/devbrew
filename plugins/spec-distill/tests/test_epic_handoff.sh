#!/usr/bin/env bash
# guards: plugins/spec-distill/references/epic-handoff.md
#
# R3 AC2 · AC10 — 에픽 넘김 줄(`references/epic-handoff.md`)이 묶음을 첨부하고 로드맵 속 위치를 밝히며,
# brief 다음 단계 줄과 같은 지시(번호째 읽기 · 번호 대조 · source_intent · --bundle · --plan · --impl)를 싣는가.
# 정적 락이다 — 리더 세션이 이 줄을 실제로 치환해 쓰는지는 재지 못한다.
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
EH="$ROOT/plugins/spec-distill/references/epic-handoff.md"
if [ "${1:-}" = "--emit-scanned" ]; then
  echo "plugins/spec-distill/references/epic-handoff.md"
  exit 0
fi
. "$ROOT/shared/tests/assert.sh"
MARK='**에픽 넘김 줄**'
[ -f "$EH" ] && ok "epic-handoff.md 가 있다" || { no "epic-handoff.md 가 없다"; finish; exit $?; }
assert_eq "$(grep -cxF "$MARK" "$EH" || true)" "1" "AC2: 표지 줄이 정확히 하나"
LINE="$(awk -v m="$MARK" '$0==m{f=1;next} f&&NF{print;exit}' "$EH")"
case "$LINE" in
  '> `'*'`') ok "AC2: 표지 아래 첫 줄이 인용 줄이다" ;;
  *) no "AC2: 표지 아래 첫 줄이 인용 줄이 아니다: $LINE" ;;
esac
ONE="$(printf '%s' "$LINE" | sed -e 's/^> `//' -e 's/`$//')"
case "$ONE" in
  '@<bundle-abs> 이 에픽 묶음을 읽고 ${CLAUDE_PLUGIN_ROOT}/references/epic-briefing.md 대로 에픽을 먼저 설명하고, 사용자가 시작하자고 하면 Skill superpowers:brainstorming 을 시작하라(흐름: 칸의 흐름을 따르는 에픽이면 설명 없이 바로 간다).'*) ok "AC2: 줄이 @<bundle-abs> 첨부로 시작해 설명을 먼저 하고 brainstorming 을 부른다" ;;
  *) no "AC2: 줄의 머리가 다르다: $ONE" ;;
esac
for n in '승인된 로드맵 <roadmap-rel> 의 에픽 <epic-id> 다' '번호째' '## 번호 대조 표' 'source_intent 에 <bundle-rel>' \
         '--bundle <bundle-rel>' 'check_bundle_coverage.py --plan' '## Acceptance Criteria 의 AC 목록' \
         'AC1 · AC2 … 처럼 번호를 단다' '구현됨 · 미룸 · 빠짐' 'git 이 추적하지 않는 파일' '## 미룸 표' 'check_bundle_coverage.py --impl' \
         '게이트 없이 끝나면 brainstorming 의 문서 승인 자리로 돌아간다'; do
  assert_contains "$ONE" "$n" "AC2 · AC10: 에픽 넘김 줄에 「${n}」"
done
assert_not_contains "$ONE" "보다 이 순서가 우선한다" "에픽 넘김 줄도 외부 지시를 덮어쓰지 않는다"
# 리더 수리 2 — superpowers 7.0.0 brainstorming 과 맞춤: 크기 · 건너뛰기는 라벨 없는 문장, 자리는 설계문서 점검 뒤 문서 승인
for n in '이 에픽 설계는 설계문서를 쓰는 크기다 — 질문을 건너뛰어도 설계문서를 쓰고 spec-review 를 거친다.' \
         '묶음의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다.' \
         'brainstorming 의 설계문서 점검(builder check)과 그 질문을 마치고 문서를 승인받는 자리에서'; do
  assert_contains "$ONE" "$n" "리더 수리 2: 에픽 넘김 줄에 「${n}」"
done
for old in '사용자 리뷰 게이트' '우선한다'; do
  assert_not_contains "$ONE" "$old" "리더 수리 2: 에픽 넘김 줄에 「${old}」 가 없다(양성 짝: 위 단언)"
done
pos() { WIN="$ONE" A="$1" python3 -I -c 'import os; print(os.environ["WIN"].find(os.environ["A"]))'; }
a="$(pos 'Skill superpowers:brainstorming')"; b="$(pos 'spec-distill:spec-review')"; c="$(pos 'writing-plans')"
[ "$a" -ge 0 ] && [ "$a" -lt "$b" ] && [ "$b" -lt "$c" ] && ok "순서: brainstorming → spec-review → writing-plans" || no "순서가 다르다(${a} · ${b} · ${c})"
a="$(pos '이 에픽 설계는 설계문서를 쓰는 크기다')"
[ "$a" -ge 0 ] && [ "$a" -lt "$b" ] && ok "리더 수리 2: 크기 문장이 spec-review 부르기보다 앞" || no "리더 수리 2: 크기 문장의 자리가 다르다(${a} · ${b})"
names_ok() { LINE="$1" python3 -I -c '
import os, re
bad = [x for x in re.findall(r"<([^<>]+)>", os.environ["LINE"])
       if x not in ("bundle-abs", "bundle-rel", "roadmap-rel", "epic-id")]
print("ok" if not bad else "no " + " ".join(bad))'; }
assert_eq "$(names_ok "$ONE")" "ok" "AC2: 자리표는 넷(bundle-abs · bundle-rel · roadmap-rel · epic-id)뿐"
assert_eq "$(names_ok "$ONE <spec>")" "no spec" "양성 대조: 모르는 자리표를 잡는다"
assert_file_grep "$EH" '치환되지 않은 자리표가 남으면 쓰지 않는다' "AC2: 자리표 규칙"
assert_file_grep "$EH" '\$\{CLAUDE_PLUGIN_ROOT\}' "줄의 스크립트 경로는 플러그인 루트 기준이고 치환 대상이다"
assert_eq "$(grep -c '^> `@<bundle-abs> ' "$EH")" "1" "있는 넘김 줄은 하나 그대로"
assert_eq "$(grep -c '^> `@<intent-abs> ' "$EH" || true)" "1" "team 꼴(@<intent-abs>)의 인용 줄이 하나뿐이다"
assert_eq "$(grep '^> `@<' "$EH" | grep -cvE '^> `@<(bundle|intent)-abs> ' || true)" "0" "두 꼴 밖의 인용 줄(@<…> 첨부)이 없다 — 인용 줄은 둘뿐이다"
# R5 계획 2 AC31 — 흐름을 고정하지 않는다 · 재분해 보고 · 고른 실행 방식 · 있는 것 검토 · 연계 · 레포 전용 값
for n in '흐름: 칸이 있으면 brainstorming 대신 그 칸의 흐름' '설계문서 대신 산출물: 칸의 파일을 낸다' \
         '묶음을 다시 나눌 근거가 보이면' '${CLAUDE_PLUGIN_ROOT}/references/redecompose.md' \
         '고른 실행 방식의 마지막 전체 리뷰(조사 에픽은 산출물의 AC 대조)' \
         '## 있는 것 검토 절' '사용자가 승인한 뒤에만' '## 상류 · 하류 연계 절' '레포 전용 값은 박지 말고'; do
  assert_contains "$ONE" "$n" "AC31: 에픽 넘김 줄에 「${n}」"
done
# 리더 수리 2 — R11 이 넘긴 원칙 5(계층 · 온톨로지 · 컨트롤 플레인 진입점). 작은 일엔 과하게 만들지 않는다.
assert_contains "$ONE" '여러 산출물 · 상태가 얽히는 설계면 계층 · 온톨로지(객체 · 링크 · 속성 · 주인)를 명시하고 컨트롤 플레인 진입점에서 식별자로 따라 내려가게 설계한다 — 작은 일엔 과하게 만들지 않는다' "원칙 5: 에픽 넘김 줄에 계층 · 온톨로지 · 진입점"
a="$(pos '계층 · 온톨로지(객체')"; b="$(pos 'spec-distill:spec-review')"
[ "$a" -ge 0 ] && [ "$a" -lt "$b" ] && ok "원칙 5: 설계 지시라 spec-review 부르기보다 앞" || no "원칙 5: 자리가 다르다(${a} · ${b})"
assert_not_contains "$ONE" 'SDD 의 마지막 전체 리뷰' "AC31: 실행 방식을 SDD 로 고정하지 않는다(양성 짝: 고른 실행 방식)"
assert_not_contains "$ONE" '묶음을 다시 나누지 않는다' "AC31: 나누지 말라는 금지 대신 재분해 보고(양성 짝: 근거가 보이면)"
assert_contains "$ONE" '모델이 판단해 맞추거나 건너뛰고 그 이유를 보고한다' "AC31: 흐름에 없는 단계는 모델이 판단하고 이유를 보고한다"
assert_not_contains "$ONE" '그 흐름이 정한 대로 한다' "AC31: 순환 문구가 없다(양성 짝: 위 줄)"
# 계획 2 AC17 — team 형식의 넘김 줄(설계 §12 의 지시 넷). 「있는 넘김 줄은 하나 그대로」 는 위 인용 줄 수 단언이 잰다.
assert_eq "$(grep -cF '> `@<intent-abs> 이 과제 파일을 읽고 ${CLAUDE_PLUGIN_ROOT}/references/epic-briefing.md 대로 에픽을 먼저 설명하고, 사용자가 시작하자고 하면 Skill superpowers:brainstorming 을 시작하라(흐름: 칸의 흐름을 따르는 에픽이면 설명 없이 바로 간다).' "$EH")" "1" "AC17: team 형식의 넘김 줄이 하나 있다"
TEAM_LINE="$(grep -m1 '^> `@<intent-abs> ' "$EH")"
for lit in '원자료 <original-rel> 전체와 번호 파일 <sources-rel> 을 읽는다' '설계문서에 ## 원문 대조 표(칸: 원문 요소 · 설계 요소 · 그대로/바꿈 · 근거)를 두어' \
           '바꾼 것은 근거를 적거나 「작성자 제안」 으로 표시한다' 'source_intent 에 <intent-rel> 을' '--bundle <intent-rel>' '<place-sentence>' \
           '설계문서에 ## 번호 대조 표(칸: 번호 · 반영/기각 · 자리 또는 이유)를 두어 번호 파일 ids 의 모든 번호를 싣고'; do
  assert_contains "$TEAM_LINE" "$lit" "AC17: team 넘김 줄 — $lit"
done
assert_not_contains "$TEAM_LINE" "bundle-" "AC17: team 넘김 줄에 묶음 자리표가 남지 않았다"
for ph in '<intent-abs>' '<intent-rel>' '<original-rel>' '<sources-rel>' '<place-sentence>'; do
  assert_eq "$(sed -n '/^## team 형식의 넘김 줄/,$p' "$EH" | grep -c -- "^- \`$ph\`")" "1" "AC17: 자리표 $ph 의 설명이 있다"
done
for lit in '이 과제 파일은 승인된 로드맵 <roadmap-rel>(team 형식)의 에픽 <epic-id> 다' 'roadmap 에 <roadmap-rel> 을 적는다'; do
  assert_contains "$TEAM_LINE" "$lit" "AC17: team 넘김 줄 — 로드맵 자리 · $lit"
done
team_names() { LINE="$1" python3 -I -c '
import os, re
want = {"intent-abs", "intent-rel", "original-rel", "sources-rel", "place-sentence", "roadmap-rel", "epic-id"}
got = set(re.findall(r"<([^<>]+)>", os.environ["LINE"]))
print("ok" if got == want else "no 남는 것=" + " ".join(sorted(got - want)) + " 빠진 것=" + " ".join(sorted(want - got)))'; }
assert_eq "$(team_names "$TEAM_LINE")" "ok" "AC17: team 넘김 줄의 자리표는 일곱(intent-abs · intent-rel · original-rel · sources-rel · place-sentence · roadmap-rel · epic-id)과 같다"
assert_eq "$(team_names "$TEAM_LINE <spec-rel>")" "no 남는 것=spec-rel 빠진 것=" "양성 대조: team 줄의 모르는 자리표를 잡는다"
# team 줄 전체 — 있는 줄에 brief 의 치환 표를 기계적으로 적용한 글과 바이트가 같다(글자 단언 뒤에 덧붙인 부정도 잡는다)
team_expected() { OLD="$LINE" python3 -I -c '
import os, sys
line = os.environ["OLD"]
subs = [
    ("@<bundle-abs> 이 에픽 묶음을 읽고", "@<intent-abs> 이 과제 파일을 읽고"),
    ("이 묶음은 승인된 로드맵 <roadmap-rel> 의 에픽 <epic-id> 다",
     "이 과제 파일은 승인된 로드맵 <roadmap-rel>(team 형식)의 에픽 <epic-id> 다"),
    ("묶음을 다시 나눌 근거가 보이면", "과제를 다시 나눌 근거가 보이면"),
    ("묶음의 근거가 지금도 맞는지", "번호 파일의 근거가 지금도 맞는지"),
    ("묶음의 모든 번호(확정 · 열린 질문 · 조사 · 위험 · 발화)를 번호째 설계의 입력으로 읽는다"
     " — 압축 요약에 기대지 말고 첨부한 묶음을 다시 읽는다.",
     "설계 전에 원자료 <original-rel> 전체와 번호 파일 <sources-rel> 을 읽는다"
     " — 과제 파일의 지시 원문 줄 범위는 일꾼용이고 설계는 원자료 전체를 기준으로 한다."
     " 번호 파일의 모든 번호(확정 · 열린 질문 · 조사 · 위험)를 번호째 설계의 입력으로 읽는다"
     " — 압축 요약에 기대지 말고 그 두 파일을 다시 읽는다."),
    ("묶음 ids 의 모든 번호를 싣고", "번호 파일 ids 의 모든 번호를 싣고"),
    ("다른 에픽으로 넘기는 번호는 기각 칸에 그 에픽 번호를 적는다.",
     "다른 에픽으로 넘기는 번호는 기각 칸에 그 에픽 번호를 적는다."
     " 설계문서에 ## 원문 대조 표(칸: 원문 요소 · 설계 요소 · 그대로/바꿈 · 근거)를 두어 원자료의 요소마다"
     " 한 행을 싣고, 바꾼 것은 근거를 적거나 「작성자 제안」 으로 표시한다."),
    ("source_intent 에 <bundle-rel> 을", "source_intent 에 <intent-rel> 을"),
    ("그 보고를 git 이 추적하지 않는 파일에 적는다", "그 줄들을 그 과제의 결과 파일(results/)에 적는다"),
    ("묶음의 확정 항목은 다시 묻지 않고", "번호 파일의 확정 항목은 다시 묻지 않고"),
    ("설계문서를 쓰고 커밋한 뒤,", "<place-sentence> 설계문서를 쓰고 커밋한 뒤,"),
    ("--bundle <bundle-rel>", "--bundle <intent-rel>"),
    # 받는 곳 칸 문장은 옛 형식 줄에만 있다 — 미룬 것을 묻는 절차(deferrals.md)가 옛 형식의 것이다
    (" 받는 곳 칸에는 같은 로드맵의 에픽 번호나 GitHub 이슈 번호(#123 꼴)를 적고, 정하지 못했으면 없음으로 적는다"
     "(리더가 머지 준비 전에 사용자에게 묻는다). 번호는 사용자나 설계문서가 이미 정한 것만 적고, 짐작이면 없음으로 적는다.", ""),
]
for old, new in subs:
    if line.count(old) != 1:
        print("치환 자리가 하나가 아니다(%d): %s" % (line.count(old), old)); sys.exit(0)
    line = line.replace(old, new)
# 리더 답 여덟째 — 원문 대조 셋째 칸의 값 셋과 넘김 의 근거 칸. 있는 줄에 없는 문장이라 치환 표 밖의 한 걸음으로 끼운다.
anchor = "바꾼 것은 근거를 적거나 「작성자 제안」 으로 표시한다."
if line.count(anchor) != 1:
    print("끼울 자리가 하나가 아니다(%d): %s" % (line.count(anchor), anchor)); sys.exit(0)
line = line.replace(anchor, anchor + " 셋째 칸은 그대로 · 바꿈 · 넘김 가운데 하나이고 「작성자 제안」 도 근거 칸에 적으며,"
                    " 넘김 은 근거 칸에 받는 곳을 적는다.")
print(line)'; }
assert_not_contains "$TEAM_LINE" "git 이 추적하지 않는 파일" "AC30: team 넘김 줄은 보고를 추적하지 않는 파일에 적으라고 하지 않는다"
assert_eq "$TEAM_LINE" "$(team_expected)" "AC17: team 넘김 줄 전체가 있는 줄에 brief 치환 표와 리더 답 여덟째의 한 문장을 적용한 글과 같다"
for lit in '셋째 칸은 그대로 · 바꿈 · 넘김 가운데 하나이고' '넘김 은 근거 칸에 받는 곳을 적는다'; do
  assert_contains "$TEAM_LINE" "$lit" "리더 답 여덟째: team 넘김 줄 — 원문 대조 값 셋 · $lit"
done
# 에픽 맥락 이어받기 AC9 — 직접 연 세션도 하신 말을 쌓고 대조하는 지시를 받는다
UW='references/user-words.md'
assert_contains "$ONE" "\${CLAUDE_PLUGIN_ROOT}/$UW" "AC9: 에픽 넘김 줄이 하신 말 지시를 가리킨다"
assert_contains "$TEAM_LINE" "\${CLAUDE_PLUGIN_ROOT}/$UW" "AC9: team 넘김 줄이 하신 말 지시를 가리킨다"
[ -s "$ROOT/plugins/spec-distill/$UW" ] && ok "AC9: 가리킨 파일이 있다" || no "AC9: 가리킨 파일이 없다: $UW"
finish
