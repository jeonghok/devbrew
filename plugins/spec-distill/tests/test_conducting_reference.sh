#!/usr/bin/env bash
# R5 계획 2 — 손으로 따르는 지휘 절차(`references/conducting-manual.md`)의 걸음 · 레포 전용 값 없음 · 가리킴.
# 정적 락이다 — 리더 세션이 이 절차를 실제로 따르는지는 재지 못한다.
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_conducting_reference.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
SD="$ROOT/plugins/spec-distill"
. "$ROOT/plugins/spec-distill/tests/conducting_corpus.sh"
TOC="$SD/references/conducting.md"
CD="$(cd_manual_file)"
RED="$SD/references/redecompose.md"
T="$(mktemp -d "${TMPDIR:-/tmp}/tmp.XXXXXX")" || exit 1
[ -n "$T" ] && [ -d "$T" ] || exit 1
trap 'rm -rf "$T"' EXIT
CDALL="$T/conducting-all.md"; cd_all > "$CDALL"
LOOPF="$T/conducting-loop.md"; cd_loop > "$LOOPF"

[ -f "$CD" ] && ok "conducting-manual.md 가 있다" || { no "conducting-manual.md 가 없다"; finish; exit $?; }
assert_eq "$(grep -cxF '## 손으로 따르는 절차' "$CD" || true)" "1" "손 절차 절 머리가 정확히 하나"
assert_eq "$(grep -cxF '## 손으로 따르는 절차' "$TOC" || true)" "1" "차례의 손 절차 절 머리가 정확히 하나"
man_of() {  # man_of <파일> — 그 파일의 손 절차 절
  awk '$0=="## 손으로 따르는 절차"{f=1;next} f&&/^## /{exit} f' "$1"
}
MAN="$(man_of "$CD")"
[ -n "$MAN" ] && ok "손 절차 절을 읽었다" || no "손 절차 절이 비었다 — 아래 단언이 공허하다"
assert_eq "$(printf '%s\n' "$MAN" | grep -oE '^[1-9]\. ' | tr -d '. ' | tr '\n' ' ')" "1 2 3 4 5 6 7 8 9 " "걸음 1~9 가 차례로 있다"
step() {  # step <n> [파일] — 손 절차 걸음 n 의 글(다음 번호 걸음 앞까지). 파일이 없으면 conducting-manual.md
  local m="$MAN"
  [ $# -ge 2 ] && m="$(man_of "$2")"
  printf '%s\n' "$m" | awk -v n="$1" 'index($0, n ". ")==1{f=1; print; next} f && /^[1-9]\. /{exit} f'
}
for n in 1 2 3 4 5 6 7 8 9; do
  [ -n "$(step "$n")" ] && ok "걸음 $n 을 읽었다" || no "걸음 $n 이 비었다"
done
for lit in 'control_plane.py show --tasks <로드맵>' '종료 코드 4' 'roadmap_status.py --roadmap-file <로드맵>' '기억에 기대지 않는다'; do
  assert_contains "$(step 1)" "$lit" "걸음 1(맞추기): $lit"
done
for lit in '`브랜치:` 가 여럿이면' '앞 계획이 머지됐으면 기본 브랜치에서' '한 번에 한 에픽씩'; do
  assert_contains "$(step 2)" "$lit" "걸음 2(에픽과 브랜치): $lit"
done
for lit in 'AskUserQuestion' '거절되면 설계 흐름으로 간다' '`epic-handoff.md` 의 에픽 넘김 줄' '다른 세션을 열라고 하지 않는다' '`--bundle <묶음 절대경로>`'; do
  assert_contains "$(step 3)" "$lit" "걸음 3(흐름과 설계): $lit"
done
for lit in 'writing-plans 가 권하는 방식' '설계에 없던 결정' '답 전에는 그 에픽의 구현을 보내지 않으며' '「브랜치 그대로 두기」'; do
  assert_contains "$(step 4)" "$lit" "걸음 4(설계가 정한 뜻): $lit"
done
assert_not_contains "$(step 4)" 'Push 후 PR' "걸음 4: 옛 미리 받은 답(Push 후 PR)이 없다(양성 짝: 「브랜치 그대로 두기」)"
assert_not_contains "$(step 4)" '기다리지 않고' "걸음 4: 계획 검토를 늘 안 기다리는 옛 문면이 없다(양성 짝: 설계에 없던 결정)"
for lit in 'check_bundle_coverage.py --plan' '--acs' '그 에픽만 멈추고' 'check_bundle_coverage.py --impl' '`### <계획 경로>`'; do
  assert_contains "$(step 5)" "$lit" "걸음 5(계획 · 구현): $lit"
done
assert_contains "$(step 6)" '`redecompose.md`' "걸음 6(머지 뒤): 재분해 절차를 가리킨다"
assert_contains "$(step 7)" 'Spec: <에픽 설계문서 레포 상대경로>' "걸음 7: Spec 트레일러"
for lit in '실패 «이름»' '`test_command`' '등급 모듈이 센 등급으로 낸 모델 · 추론 강도로' '`python3 "<SD>"/scripts/model_tier.py tier strong --leader "<리더 모델>"`' '값을 내지 못하면 두 칸을 빼고 사유 줄을 보인다' '같은 시각에 돌리지 않는다' '`## 통합 리뷰 인계`' '**리뷰 뒤 반영.**' '머지 직전' '스위트 대조 없음'; do
  assert_contains "$(step 8)" "$lit" "걸음 8(머지 전 확인): $lit"
done
for lit in '끝에서 끝' '브랜치는 지우지 않는다'; do
  assert_contains "$(step 9)" "$lit" "걸음 9(끝): $lit"
done
# spec 리뷰는 리더 세션이 직접(걸음 3) · 경유 자리는 두 부분 반환(걸음 4) · 메인 체크아웃 · 경유 질문 보호(걸음 2).
# 2026-10-18 재결정 — 한 번뿐인 문장으로 잰다.
once() {  # once <걸음> <문장> — 그 걸음 글에 문장이 정확히 한 번
  assert_eq "$(printf '%s\n' "$(step "$1")" | grep -oF -- "$2" | wc -l | tr -d ' ')" "1" "걸음 $1: 「${2}」 는 정확히 한 번이다"
}
for lit in 'spec-review 도 리더 세션이 직접 돌린다' '`--bundle` 값이 설계문서 frontmatter `source_intent`(옛 문서는 `source_interview`) 와 다르거나 읽을 수 없으면 리뷰하지 않고 끝나고' '`root=` 가 그 worktree 가 아니면 멈춘다' '다음 단계 줄의 writing-plans 를 직접 따르지 않고' '`## 지휘 기록` 에 한 줄로 커밋한다' '리뷰 원장이 라운드 · 상한을 잇는다' \
           '그다음 메인 체크아웃으로 돌아온다' '「승인 — 계획 담당자에게」' '그리고 같은 턴에 계획 agent 를 보낸다' \
           '승인 줄은 있고 계획은 없는 에픽' '`<SD>`(이 세션이 쓰는 spec-distill 플러그인 폴더의 절대경로)로' \
           'git switch --ignore-other-worktrees <에픽 브랜치>' '리더 세션이 그 에픽 worktree 에 머문 채 격리 없이' '보내고 agent 가 돌아올 때까지 떠나지 않는' \
           '설계를 시작하는 에픽마다 `superpowers:brainstorming` 을 다시 부른다' '같은 세션에서 앞 에픽 때 부른 것으로 갈음하지 않는다' \
           '설계문서는 사용자가 접근을 고른 뒤에 쓴다' '묶음의 확정 항목에 대한 되비춤만으로' '조사 결과에 대한 한마디 수락만으로 쓰지 않는다' '답이 추천 수락으로만 이어지면' '사용자만 답할 수 있는 물음(무엇을 왜)을 물었는지 다시 본다'; do
  once 3 "$lit"
done
for old in '턴을 끝낸다' '「여기서 계속」' '붙여 넣지 않아도 된다' '이 턴에는 계획 agent 를 띄우지 않는다'; do
  assert_not_contains "$(step 3)" "$old" "걸음 3: 옛 ①/② 문장 「${old}」 이 없다(양성 짝: 승인 질문 하나 · 같은 턴 계획 agent)"
done
assert_not_contains "$MAN" '절별 승인' "손 절차: superpowers 7.0.0 에 없는 「절별 승인」 이 없다(양성 짝: 설계문서 점검의 질문)"
assert_contains "$(step 2)" '설계문서 점검의 질문' "걸음 2: 사람에게 묻는 단계에 설계문서 점검의 질문"
once 5 '`### <앞 계획 경로>` 아래로 옮긴다'
once 8 '바탕 브랜치를 지우기 전에 위 PR 의 바탕을 기본 브랜치로 바꾼다'
for lit in 'agent 를 보내거나 거둘 때마다 상태 계산의 동시 가능 목록과 승인된 설계의 남은 계획을 훑어' '의존 · 같은 파일 겹침 · 기다리는 답이 없는 일은 규모를 알리고 바로 보낸다' \
           '동시에 돌리는 큰 작업의 권장 수는 기본 3' '(레포 설정 파일이나 로드맵 머리말의 `parallel_default` 로 바꾼다)' '이고 상한이 아니다(사용자가 늘린다)'; do once 1 "$lit"; done
once 2 '그 브랜치를 체크아웃한 worktree 가 둘 이상이면 쓰지 않고 멈춰 보인다'
once 3 '레포 전용 값 · 계층 · 온톨로지 · 크기 선호'
# 리더가 가른 결과 · 판정은 리뷰 엔진의 얼림 울타리 밖(`## 지휘 기록`)에 — 열린 리뷰의 `## 결정 기록` 에 손으로 쓰면 「허가 없이 바뀜」 으로 돌아온다(R2a 계획 2 통합 재리뷰 · R12 §4)
once 4 '가른 결과와 이유는 그 에픽 설계문서 `## 지휘 기록` 에 적는다'
for lit in '사용자 결정 원문을 설계문서 `## 결정 기록` 에 남겨야 하면 갈래가 셋이다' '그 문서의 리뷰가 열려 있으면 그 리뷰의 결정 줄 펜스(`decision-line` — 엔진 `log-decision`)로 쓴다' \
           '리뷰 원장이 없으면(리뷰 전) 손으로 쓴다' '첫 라운드가 기준선으로 받는다' \
           '리뷰가 닫혔으면 `## 결정 기록` 절 끝(마지막 계수 줄 아래)에 손으로 쓴다' '다음 재리뷰가 그 줄을 기록으로 읽는다'; do once 4 "$lit"; done
for lit in '(재리뷰를 시작한 뒤에 쓴 줄은 다시 묻는다)' '끝맺음을 건너뛰어 계수 줄이 없거나 계수 줄에 표지가 없는' '옛 원장이면' '재리뷰가 그 줄을 한 번 묻는다' '「고친 대로 둠」으로 닫는다'; do
  once 4 "$lit"
  assert_contains "$(cat "$RED")" "$lit" "redecompose.md: 닫힌 리뷰 갈래의 같은 단서 — $lit"
done
once 4 '리뷰가 열려 있는 문서의 `## 결정 기록` 에는 손으로 쓰지 않는다'
assert_not_contains "$(step 4)" '사용자 원문과 함께 `## 지휘 기록` 에 둔다' "걸음 4: 닫힌 리뷰의 결정 줄을 지휘 기록으로 보내던 옛 ③ 이 없다(양성 짝: 새 ③)"
assert_not_contains "$(step 4)" '`## 결정 기록` 에는 손으로 쓰지 않는다 —' "걸음 4: 범위 없는 절대 금지문이 없다(엔진 · redecompose.md 의 「원장이 없으면 손으로 쓴다」 와 맞춤 — 양성 짝: 세 갈래)"
unsectioned() {  # unsectioned <글> — 절 이름 없이 「설계문서에 적」 는 지시(판정 · 구현 대조처럼 절 머리를 바로 붙인 꼴은 뺀다)
  PYTHONIOENCODING=utf-8 python3 -I -c 'import re, sys
for m in re.finditer(r"설계문서에(\(|\s)(?!`## )", sys.argv[1]):
    print(sys.argv[1][max(0, m.start() - 30):m.end() + 20].replace(chr(10), " "))' "$1"
}
assert_eq "$(unsectioned "$(cat "$CDALL")")" "" "conducting.md: 설계문서에 적는 지시는 절 이름을 붙인다(지휘 기록 · 판정 — 결정 기록에 손으로 쓰지 않게)"
[ -n "$(unsectioned '가른 결과와 이유는 그 에픽 설계문서에 적는다.')" ] && ok "양성 대조: 절 없는 「설계문서에 적는다」 를 잡는다" || no "양성 대조: 절 없는 「설계문서에 적는다」 를 못 잡는다"
assert_eq "$(unsectioned '그다음 설계문서에 `## 판정` 절을 둔다.')" "" "양성 짝: 절 머리를 바로 붙이면 허용"
once 1 '목록의 완료 표시는 일이 끝났다는 뜻이 아니다'
for lit in '언제 조회한 것인지 알린다' '조회하지 않은 숫자는 말하지 않는다' '돌고 있는 큰 작업이 권장 수보다 적으면' '남은 계획 · 정리 일 · 미룸 행 가운데' '기다리는 답이 없는 일을 찾아' '보내거나 제안한다'; do once 1 "$lit"; done
once 8 '백그라운드 agent 의 전체 스위트와 같은 잠금 하나'
once 3 '다른 길로 그 에픽 worktree 에 머문 채 보낼 때는 돌아오지 않는다'
once 3 '보내기 전에 에픽 worktree 는 그 브랜치를 놓는다'
# 승인 뒤 차례: 승인 줄 커밋 → 메인 체크아웃으로 → 같은 턴에 계획 agent(리더 수리 1). 첫 출현 위치로 잰다.
approval_order() {  # approval_order <글> — 셋이 이 순서로 있으면 yes
  PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = sys.argv[1]
ks = ["`## 지휘 기록` 에 한 줄로 커밋한다", "그다음 메인 체크아웃으로 돌아온다", "그리고 같은 턴에 계획 agent 를 보낸다"]
ix = [t.find(k) for k in ks]
print("yes" if min(ix) >= 0 and ix == sorted(ix) else "no")' "$1"
}
assert_eq "$(approval_order "$(step 3)")" "yes" "걸음 3: 승인 줄 커밋 → 메인 체크아웃으로 → 같은 턴 계획 agent 순서"
assert_eq "$(approval_order '그다음 메인 체크아웃으로 돌아온다. `## 지휘 기록` 에 한 줄로 커밋한다. 그리고 같은 턴에 계획 agent 를 보낸다.')" "no" "양성 대조: 메인으로 먼저 돌아오면 no"
assert_eq "$(approval_order '그리고 같은 턴에 계획 agent 를 보낸다. `## 지휘 기록` 에 한 줄로 커밋한다. 그다음 메인 체크아웃으로 돌아온다.')" "no" "양성 대조: 기록 전에 계획 agent 를 보내면 no"
assert_eq "$(approval_order '`## 지휘 기록` 에 한 줄로 커밋한다. 그다음 메인 체크아웃으로 돌아온다. 그리고 같은 턴에 계획 agent 를 보낸다.')" "yes" "양성 짝: 커밋 → 메인 → 계획 agent 면 yes"
assert_not_contains "$(step 3)" '끝나면 메인 체크아웃으로 돌아온다' "걸음 3: 승인 줄 커밋 전에 메인으로 돌아오는 옛 문장이 없다(양성 짝: 위 순서)"
assert_eq "$(grep -c '^\*\*/compact\.\*\*' "$CD" || true)" "0" "손 절차: 「/compact.」 문단이 없다"
assert_not_contains "$(cat "$CDALL")" '/compact' "conducting*.md: /compact 가 없다"
assert_not_contains "$(cat "$CDALL")" '압축을 권' "conducting*.md: 「압축을 권」 이 없다"
assert_not_contains "$(cat "$CDALL")" 'spec 리뷰가 끝나 계획 agent 를 보낸 직후처럼 끊기 좋은 자리' "conducting*.md: 「끊기 좋은 자리는 spec 리뷰가 끝나 계획 agent 를 보낸 직후」 문장이 없다"
assert_contains "$(cat "$CDALL")" '압축이나 비우기 뒤에는 읽은 것으로 치지 않는다' "conducting*.md: 압축 · 비우기 뒤 회복 규칙은 남는다(양성 짝)"
for lit in '(a) 사람에게 보일 요약' 'writing-plans 가 끝에 묻는 계획 검토' '선택지를 빠뜨리지 않고' '원문의 추천임을 알리며' '「고르면 무엇이 달라지나」(그대로 두면 · 고치면)' '원문의 선택지와 섞지 않는다' '사용자 답은 원문 라벨 글자 그대로' '같은 agent 에 돌려보내 이어 가게 한다' '이유를 설계문서 `## 지휘 기록` 에 적는다' \
           '결정에 필요한 배경과 선택지에 붙은 조건을 함께 전한다' '원문에 선택지가 없어' '질문이나 선택지를 만들었으면 돌려줄 원문 라벨이 없으니 사용자가 정한 내용을 돌려준다'; do
  once 4 "$lit"
done
for lit in '라벨(돌려줄 값) · skill 자신의 「(권장)」 표시와 사용자 답은 글자 그대로' '사용자 답은 글자 그대로 같은 agent 에 돌려보내'; do
  assert_not_contains "$(step 4)$(step 3)" "$lit" "옮김 꼬리: 옛 문장 없음 — $lit"
done
for lit in '그 리뷰 게이트 질문에 섞지 않고' '어느 에픽의 질문인지 알린다' '따로 된 메시지로' 'worktree 를 떠날 수 있는지' '다른 에픽의 spec 리뷰는 그 에픽 담당 agent 를 거쳐' '하니스의 worktree 들어가기(경로 지정)'; do
  once 2 "$lit"
done
assert_contains "$(step 2)" '메인 체크아웃' "걸음 2: 메인 체크아웃에 머문다"
assert_contains "$(step 5)" '다른 에픽은 계속' "걸음 5: 한 에픽이 멈춰도 다른 에픽은 계속"

# 부재 락 — 부정된 개념으로 잰다. 판정은 함수라 변이 대조가 같은 함수를 부른다.
hit() {  # hit <정규식> — 표준입력에서 맞은 글을 줄마다 낸다
  PYTHONIOENCODING=utf-8 python3 -I -c 'import re,sys
t = sys.stdin.read()
for m in re.finditer(sys.argv[1], t):
    print(m.group(0))' "$1"
}
forbid_23() {  # 걸음 2~3 글: 세션을 새로 열게 하는 말(명시 부정문 제외)
  local t="${1//다른 세션을 열라고 하지 않는다/}"
  printf '%s\n' "$t" | hit '세션[^\n]{0,6}[열연]|다음 세션에서|/new|새 세션|세션을 따로'
}
forbid_4() {  # 걸음 4 글: 계획 검토 무대기 · Push/PR 의 다른 주체 · 실행 방식 고정
  local t="${1//Push 와 PR 은 리더 세션이 구현 대조(5) 뒤에 한다/}"
  printf '%s\n' "$t" | hit '기다리지 않|Push|푸시|subagent-driven|executing-plans'
}
forbid_always_method() {  # 줄에 «언제나/항상» 과 실행 방식 이름이 함께
  printf '%s\n' "$1" | grep -E '언제나|항상' | grep -E 'subagent|executing-plans|인라인|inline' || true
}
forbid_5() {  # 걸음 5 글: 한 에픽이 막히면 다른 에픽도 멈춘다
  printf '%s\n' "$1" | hit '다른 에픽[^\n]{0,8}멈춘'
}
# 걸음 4 에서 문면을 돌려보내도 되는 문장은 이 하나뿐이다(두 부분 반환) — 문장째 허용한다.
ALLOW_B='적어 준 답이 없는 자리(writing-plans 가 끝에 묻는 계획 검토 등)에서 agent 는 멈추고 (a) 사람에게 보일 요약(무엇을 정하나 · 고르면 무엇이 달라지나 · 배경)과 (b) skill 이 낸 문면 · 선택지 원문을 함께 돌려보낸다.'
forbid_relay() {  # 걸음 3 · 4 글: 게이트 문면을 돌려보내는 중계(옛 결정). 허용 문장 하나는 문장째 뺀다
  local t="${1//$'\n'/ }"
  t="${t//"$ALLOW_B"/}"
  printf '%s\n' "$t" | hit '문면[^\n]{0,20}돌려보[내낸]'  # 「돌려보낸다」의 낸 은 내 와 다른 글자다
}
forbid_agent_review() {  # 걸음 3 글: agent 가 spec-review 를 맡는 문장(어순 무관) · 게이트 문면 중계(옛 결정)
  local t="${1//$'\n'/ }"
  printf '%s\n' "$t" | sed 's/\. /.\
/g' | grep -E '(agent|에이전트).*spec-review|spec-review.*(agent|에이전트)' || true
  forbid_relay "$t"
}
forbid_2_main() {  # 걸음 2 글: 메인 체크아웃에서 부르기를 권하는 옛 문장(양성 짝: 「worktree 를 떠날 수 있는지」 정확히 한 번)
  printf '%s\n' "$1" | hit '메인 체크아웃[^.]{0,20}권'
}
S23="$(step 2; step 3)"
assert_eq "$(forbid_23 "$S23")" "" "걸음 2~3: 세션을 새로 열게 하는 말이 없다"
assert_eq "$(forbid_4 "$(step 4)")" "" "걸음 4: 계획 검토 무대기 · 허용 문장 밖 Push · 실행 방식 고정이 없다"
assert_eq "$(forbid_always_method "$MAN")" "" "손 절차: 「언제나/항상」+실행 방식 고정이 없다"
assert_eq "$(forbid_5 "$(step 5)")" "" "걸음 5: 다른 에픽까지 멈추는 말이 없다"
assert_eq "$(forbid_agent_review "$(step 3)")" "" "걸음 3: agent 가 spec-review 를 맡거나 게이트 문면을 그대로 중계하는 말이 없다(음성 대조)"
assert_eq "$(forbid_relay "$(step 4)")" "" "걸음 4: 허용 문장 밖에서 게이트 문면을 돌려보내는 중계가 없다(음성 대조)"
assert_eq "$(printf '%s\n' "$(step 4)" | grep -oF -- "$ALLOW_B" | wc -l | tr -d ' ')" "1" "걸음 4: 허용 문장(두 부분 반환)이 정확히 한 번 있다 — 허용 목록이 낡지 않았다"
assert_eq "$(forbid_2_main "$(step 2)")" "" "걸음 2: 메인 체크아웃에서 부르기를 권하는 옛 문장이 없다"
for lit in '/new 로 에픽 worktree 세션을 연다' '에픽마다 세션을 따로 열어' '새 세션에서 이어 간다' '사용자가 다른 세션을 열어 진행' '다음 세션에서 이어 간다' '에픽마다 세션을 연다'; do
  [ -n "$(forbid_23 "$S23 $lit")" ] && ok "양성 대조(2~3): 「${lit}」 를 잡는다" || no "양성 대조(2~3): 「${lit}」 를 못 잡는다"
done
for lit in '계획 검토는 기다리지 않는다' 'Push 하고 PR 만들기' '푸시 후 PR' 'Push 와 PR 은 리더 세션이 아니라 담당 agent 가 한다' '실행 방식은 subagent-driven 이다' '실행 방식은 executing-plans 다'; do
  [ -n "$(forbid_4 "$(step 4) $lit")" ] && ok "양성 대조(4): 「${lit}」 를 잡는다" || no "양성 대조(4): 「${lit}」 를 못 잡는다"
done
for lit in '실행 방식은 언제나 subagent-driven 이다' '항상 인라인으로 실행한다'; do
  [ -n "$(forbid_always_method "$MAN"$'\n'"$lit")" ] && ok "양성 대조(방식): 「${lit}」 를 잡는다" || no "양성 대조(방식): 「${lit}」 를 못 잡는다"
done
for lit in '다른 에픽도 모두 멈춘다' '다른 에픽도 전부 멈춘다' '다른 에픽도 멈춘다'; do
  [ -n "$(forbid_5 "$(step 5) $lit")" ] && ok "양성 대조(5): 「${lit}」 를 잡는다" || no "양성 대조(5): 「${lit}」 를 못 잡는다"
done
for lit in 'spec-review 부터는 담당 agent 가 맡는다.' '담당 agent 가 게이트 문면을 그대로 돌려보내고 멈춘다.' 'agent 가 /spec-distill:spec-review 를 돌린다.' '담당 에이전트가 spec-review 를 돌린다.' 'spec-review 는 하위 에이전트에게 맡긴다.' '게이트 문면과 선택지를 돌려보내고 멈춘다.'; do
  [ -n "$(forbid_agent_review "$(step 3) $lit")" ] && ok "양성 대조(3): 「${lit}」 를 잡는다" || no "양성 대조(3): 「${lit}」 를 못 잡는다"
done
for lit in '담당 agent 는 게이트 문면과 선택지를 그대로 돌려보내고 멈춘다.' '(b) skill 이 낸 문면을 돌려보낸다.'; do
  [ -n "$(forbid_relay "$(step 4) $lit")" ] && ok "양성 대조(4 중계): 「${lit}」 를 잡는다" || no "양성 대조(4 중계): 「${lit}」 를 못 잡는다"
done
for lit in '메인 체크아웃에서 부르기를 권한다.' '메인 체크아웃으로 옮기기를 권한다.'; do
  [ -n "$(forbid_2_main "$(step 2) $lit")" ] && ok "양성 대조(2 메인): 「${lit}」 를 잡는다" || no "양성 대조(2 메인): 「${lit}」 를 못 잡는다"
done
# 대조 변이(실파일 사본): 리더 세션 문장을 옛 담당 agent 문장으로 되돌린 걸음 3
sed 's/spec-review 도 리더 세션이 직접 돌린다/spec-review 부터는 그 에픽의 담당 agent 가 그 에픽 worktree 에서 맡는다/' "$CD" > "$T/m3.md"
cmp -s "$CD" "$T/m3.md" && no "변이 사본(3)이 원문과 같다 — 아래 대조가 공허하다" || ok "변이 사본(3)이 원문과 달라졌다"
M3="$(step 3 "$T/m3.md")"
[ -n "$M3" ] && ok "변이 사본(3)의 걸음 3 을 읽었다" || no "변이 사본(3)의 걸음 3 이 비었다 — 아래 대조가 공허하다"
[ -n "$(forbid_agent_review "$M3")" ] && ok "변이(3): 옛 담당 agent 문장으로 되돌리면 부재 락이 잡는다" || no "변이(3): 되돌려도 부재 락이 못 잡는다"
assert_eq "$(printf '%s\n' "$M3" | grep -oF -- 'spec-review 도 리더 세션이 직접 돌린다' | wc -l | tr -d ' ')" "0" "변이(3): 되돌리면 리더 세션 문장이 사라진다(위 정확히 한 번 단언이 잡는다)"

# 판정 절 잇기: `### <계획 경로>` 가 쓰라는 말이어야 한다 — 같은 문장에 부정이 없다.
assert_eq "$(step 5 | hit '### <계획 경로>`(?:(?!\. )[^\n])*(않|쓰지|말고|금지|안 )')" "" "걸음 5: ### <계획 경로> 로 잇는 문장에 부정이 없다"
[ -n "$(printf '%s\n' '그 아래 `### <계획 경로>` 는 쓰지 않는다. 다음' | hit '### <계획 경로>`(?:(?!\. )[^\n])*(않|쓰지|말고|금지|안 )')" ] && ok "양성 대조: ### <계획 경로> 뒤 부정을 잡는다" || no "양성 대조: ### <계획 경로> 뒤 부정을 못 잡는다"

# `--acs` 는 «--plan 문장» 안에 있어야 한다(--impl 문장의 것으로 갈음 못 한다).
acs_in_plan() {
  local s="${1#*check_bundle_coverage.py --plan}"
  s="${s%%. *}"
  case "$s" in *'--acs'*) printf 'yes\n';; *) printf 'no\n';; esac
}
assert_eq "$(acs_in_plan "$(step 5)")" "yes" "걸음 5: --plan 문장 안에 --acs"
# 대조는 걸음 5 글과 무관한 합성 입력으로 한다 — 지운 절이 없어도 이 대조만 공허해지지 않는다.
SYN_NO='x check_bundle_coverage.py --plan <설계문서> <계획> 을 돌려 더한다. 다음 check_bundle_coverage.py --impl <설계문서> <보고> 같은 `--acs` 를 준다.'
SYN_OK='x check_bundle_coverage.py --plan <설계문서> <계획> 을 돌려 더한다 — `--acs` 를 준다. 다음 check_bundle_coverage.py --impl <설계문서> <보고> 를 돌린다.'
assert_eq "$(acs_in_plan "$SYN_NO")" "no" "양성 대조: --plan 문장에 --acs 가 없고 --impl 문장에만 있으면 no"
assert_eq "$(acs_in_plan "$SYN_OK")" "yes" "양성 짝: --plan 문장에 --acs 가 있으면 yes"

# PR 캐시는 `ledger pr-refresh` 로만 채운다(R8 계획 2 Task 2) — 걸음 1 맞추기 · PR 을 연 뒤 · 머지 전 확인 · 다음 에픽 착수 직전.
cyc() {  # cyc <n> [파일] — 지휘 순환 걸음 n(`### n.` 절)의 글
  awk -v h="### $1. " 'index($0, h)==1{f=1; next} f && /^###? /{exit} f' "${2:-$LOOPF}"
}
for n in 1 3 4 5; do
  [ -n "$(cyc "$n")" ] && ok "지휘 순환 걸음 $n 을 읽었다" || no "지휘 순환 걸음 $n 이 비었다 — 아래 단언이 공허하다"
done
REFRESH='`ledger pr-refresh --roadmap <로드맵> --session <세션>'
chain() {  # chain <글> <첫째> <둘째> … — 각 조각이 앞 조각의 첫 출현 뒤에 차례로 나오면 yes
  PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t, ks = sys.argv[1], sys.argv[2:]
i = 0
for k in ks:
    j = t.find(k, i)
    if j < 0:
        print("no")
        sys.exit(0)
    i = j + len(k)
print("yes")' "$@"
}
assert_contains "$(cyc 1)" "→ 기본 브랜치 → PR 캐시 → 상태 브랜치(" "지휘 걸음 1(맞추기): 맞추기 명령이 기본 브랜치 다음에 PR 캐시를 맞춘다"
# Ruling: 옛 글자 그대로 — 조각 사이의 「(claim · takeover 는 표지를 잡은 뒤 멈춘다) 그 줄이 보인」 을 다른 테스트가 물지 않는다
assert_contains "$(cyc 1)" '`ledger claim` · `ledger takeover` · `ledger pr-refresh` 가 옛 판이 쓴 PR 캐시 줄이라고 멈추면(claim · takeover 는 표지를 잡은 뒤 멈춘다) 그 줄이 보인 `--reset` 명령으로' "지휘 걸음 1(판단): 옛 판 PR 줄에서 claim · takeover · pr-refresh 가 멈추면 그 줄의 --reset"
assert_contains "$(cyc 4)" "${REFRESH} --epic <에픽>\` 으로 PR 캐시를 채운다" "지휘 걸음 4: PR 을 연 뒤 pr-refresh"
assert_contains "$(cyc 4)" '`gh pr create -R "$(python3 "<SD>"/scripts/gh_repo.py slug)"`' "지휘 걸음 4: gh pr create 에 -R origin"
PREMERGE=("${REFRESH} --epic <에픽>\`" '으로 PR 캐시를 새로 채운 뒤' '머지 앞 qg 리뷰와 되돌리기' '관문(`gate`)' '→ 스위트 대조')
assert_eq "$(chain "$(cyc 5)" "${PREMERGE[@]}")" "yes" "지휘 걸음 5(머지 전 확인): pr-refresh(R4) → 머지 앞 qg 리뷰 → 관문(R9) → 스위트 대조 차례"
# 첫 조각(pr-refresh 명령)은 걸음 5 에 두 번 나온다 — 차례의 닻이라 1회 확인은 둘째 조각부터
for k in "${PREMERGE[@]:1}"; do assert_eq "$(printf '%s\n' "$(cyc 5)" | grep -oF -- "$k" | wc -l | tr -d ' ')" "1" "지휘 걸음 5(머지 전 확인): 「${k}」 정확히 한 번"; done
assert_eq "$(chain "${REFRESH} --epic <에픽>\` 으로 PR 캐시를 새로 채운 뒤 → 스위트 대조 → 머지 앞 qg 리뷰와 되돌리기 → 관문(\`gate\`)" "${PREMERGE[@]}")" "no" "양성 대조: 스위트 대조가 머지 앞 qg 리뷰보다 앞이면 no"
# 걸음 5 의 스위트 대조 글은 머지 준비 담당자 틀의 「맡는 일 — 처음」 에 산다(설계 §4)
MP="$SD/skills/epic-conductor/references/merge-prep.md"
MP_FIRST="$([ -f "$MP" ] && awk '$0=="## 맡는 일 — 처음"{f=1;next} f&&/^## /{exit} f' "$MP")"
assert_contains "$MP_FIRST" '그 답을 인자로 붙여 이 대조를 다시 돌리고(`… --keep-merged{{구현 결과 인자}}{{시험한 커밋 인자}} --test-command "<명령>"`' "머지 준비 틀(rc 6): 사용자 답은 merge_check 의 --test-command 인자로 그 호출에만 넘긴다"
MP_AGAIN="$([ -f "$MP" ] && awk '$0=="## 맡는 일 — 다시 대조"{f=1;next} f&&/^## /{exit} f' "$MP")"
for m in "$MP_FIRST" "$MP_AGAIN"; do assert_contains "$m" "실패 항목과 글자가 같지 않은 것" "머지 준비 틀(AC46): 두 모드 모두 대조와 글자가 같지 않은 본 실패를 적게 한다"; done
assert_contains "$MP_FIRST" "답은 기계 상태에 적지 않는다" "머지 준비 틀(rc 6): 답을 기계 상태에 적지 않는다"
assert_contains "$MP_FIRST" "압축 · 새 세션 뒤에는 그 답을 기억하지 못하니 다시 묻는다" "머지 준비 틀(rc 6): 압축 · 새 세션 뒤에는 답을 다시 묻는다"
assert_not_contains "$(cyc 5)$MP_FIRST" '--section "레포 설정"' "지휘 걸음 5 · 머지 준비 틀(rc 6): 기계 상태 레포 설정 절에 쓰라는 명령이 없다"
before() {  # before <글> <앞> <뒤> — 앞이 뒤보다 먼저 나오면 yes
  PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t, a, b = sys.argv[1:4]
i, j = t.find(a), t.find(b)
print("yes" if 0 <= i < j else "no")' "$1" "$2" "$3"
}
assert_eq "$(before "$(cyc 3)" "$REFRESH" '으로 준비된 에픽을 센다')" "yes" "지휘 걸음 3: 다음 에픽을 고르기 직전에 pr-refresh"
assert_eq "$(before "준비된 에픽을 센다. ${REFRESH}" "$REFRESH" '준비된 에픽을 센다')" "no" "양성 대조: pr-refresh 가 고른 뒤에 오면 no"
pr_by_hand() {  # pr_by_hand <파일> — PR 캐시를 손으로 적는 `ledger add … --section PR`
  PYTHONIOENCODING=utf-8 python3 -I -c 'import re, sys
for i, line in enumerate(open(sys.argv[1], encoding="utf-8").read().splitlines(), 1):
    if re.search(r"--section\s+(\"PR\"|'"'"'PR'"'"'|PR)(?![\w가-힣])", line):
        print(i)' "$1"
}
assert_eq "$(pr_by_hand "$CDALL")" "" "conducting.md: PR 캐시를 손으로 적는 ledger add --section PR 이 없다"
for lit in '번호를 `ledger add --section PR` 로 적는다' '`ledger add --roadmap <로드맵> --session <세션> --section "PR" --cells "x"`'; do
  { cat "$CDALL"; printf '%s\n' "$lit"; } > "$T/pr.md"
  [ -n "$(pr_by_hand "$T/pr.md")" ] && ok "양성 대조: 「${lit}」 를 넣으면 잡는다" || no "양성 대조: 「${lit}」 를 못 잡는다"
done
{ cat "$CDALL"; printf '%s\n' '`ledger add --section PRX`'; } > "$T/pr.md"
assert_eq "$(pr_by_hand "$T/pr.md")" "" "양성 짝: 다른 절 이름(PRX)은 잡지 않는다"
assert_not_contains "$(cyc 4)" 'PR 을 열 명령을 사용자에게 준다' "지휘 걸음 4: PR 을 연 뒤 gh 없을 때 PR 명령을 주는 괄호가 없다(양성 짝: 위 gh pr create -R · pr-refresh)"

# 에픽 PR 번호를 적는 자리는 둘뿐이다(R14 §2 · AC2 · AC17 · AC19) — PR 을 열 때(걸음 4 · 손 절차 5)와
# 쌓인 PR 의 바탕을 기본 브랜치로 바꾼 직후(걸음 5 · 손 절차 8). 맞추기(걸음 1)에는 찾아 적는 걸음이 없다.
for where in "cyc 4" "step 5"; do
  assert_eq "$(chain "$($where)" 'gh pr create' 'pr-record --roadmap' 'pr-refresh --roadmap')" "yes" "${where}: gh pr create → pr-record → pr-refresh 순서(AC2)"
  for lit in '종료 코드 4' '예상된 결과'; do
    assert_contains "$($where)" "$lit" "${where}: 쌓인 PR 의 pr-record 거부를 적는다 — $lit"
  done
done
# pr-record 의 종료 코드 4 는 head · 교차 레포 · origin 아닌 URL 에도 난다 — 「예상된 결과」 는 어긋난 칸이 baseRefName
# 하나뿐일 때로 묶이고, 그 밖의 0 아닌 종료 코드는 사유를 보이고 그 에픽의 번호 적기만 멈춘다(pr-refresh 는 그대로).
RC4=('종료 코드 4' '`baseRefName` 하나뿐일 때만' '예상된 결과' '그 밖의 0 아닌 종료 코드' '사유를 그대로 보이고' '번호 적기를 멈춘다' '`pr-refresh` 는 그대로 부른다')
for where in "cyc 4" "step 5"; do
  assert_eq "$(chain "$($where)" "${RC4[@]}")" "yes" "${where}: pr-record 종료 코드 4 는 baseRefName 하나만 어긋날 때만 예상된 결과 · 그 밖은 사유를 보이고 번호 적기만 멈춘다"
done
assert_eq "$(chain '쌓인 PR 이면 `pr-record` 가 종료 코드 4 로 거부한다 — 예상된 결과이고 멈출 오류가 아니다.' "${RC4[@]}")" "no" "양성 대조: 조건 없는 옛 문장(종료 코드 4 는 늘 예상된 결과)이면 no"
assert_eq "$(chain '종료 코드 4 — 예상된 결과. `baseRefName` 하나뿐일 때만. 그 밖의 0 아닌 종료 코드는 사유를 그대로 보이고 번호 적기를 멈춘다 — `pr-refresh` 는 그대로 부른다.' "${RC4[@]}")" "no" "양성 대조: 조건이 「예상된 결과」 뒤로 떨어지면 no"
assert_eq "$(chain '종료 코드 4 는 `baseRefName` 하나뿐일 때만 예상된 결과다. 그 밖의 0 아닌 종료 코드는 사유를 그대로 보이고 번호 적기를 멈춘다 — `pr-refresh` 는 그대로 부른다.' "${RC4[@]}")" "yes" "양성 짝: 조건 · 그 밖 · pr-refresh 가 차례로 있으면 yes"
assert_eq "$(chain 'gh pr create 로 연다. pr-refresh --roadmap 을 부른다. pr-record --roadmap 을 부른다.' 'gh pr create' 'pr-record --roadmap' 'pr-refresh --roadmap')" "no" "양성 대조(AC2): pr-refresh 가 pr-record 앞이면 no"
assert_eq "$(chain 'pr-record --roadmap 을 부른다. gh pr create 로 연다. pr-refresh --roadmap 을 부른다.' 'gh pr create' 'pr-record --roadmap' 'pr-refresh --roadmap')" "no" "양성 대조(AC2): PR 을 열기 전에 적으면 no"
STACK=('바탕을 기본 브랜치로 바꾼 직후' 'pr-record --roadmap' 'pr-refresh --roadmap' '사용자가 PR 마다 승인하고 리더가 머지한다')
for where in "cyc 5" "step 8"; do
  assert_eq "$(chain "$($where)" "${STACK[@]}")" "yes" "${where}: 바탕을 바꾼 직후 → pr-record → pr-refresh → 머지 명령 순서(AC17)"
done
assert_eq "$(chain '바탕을 기본 브랜치로 바꾼 직후 pr-refresh --roadmap 을 부르고 pr-record --roadmap 을 부른다. 사용자가 PR 마다 승인하고 리더가 머지한다' "${STACK[@]}")" "no" "양성 대조(AC17): pr-refresh 가 pr-record 앞이면 no"
assert_eq "$(chain '사용자가 PR 마다 승인하고 리더가 머지한다 바탕을 기본 브랜치로 바꾼 직후 pr-record --roadmap → pr-refresh --roadmap' "${STACK[@]}")" "no" "양성 대조(AC17): 머지 명령이 번호 적기 앞이면 no"
assert_eq "$(chain 'pr-record --roadmap → pr-refresh --roadmap. 바탕을 기본 브랜치로 바꾼 직후. 사용자가 PR 마다 승인하고 리더가 머지한다' "${STACK[@]}")" "no" "양성 대조(AC17): 바탕을 바꾸기 전에 적으면 no"
records() {  # records <글> — 번호를 적는 명령(pr-record)의 출현
  printf '%s\n' "$1" | grep -oF -- 'pr-record' || true
}
for where in "cyc 1" "step 1"; do
  [ -n "$($where)" ] || no "${where} 이 비었다 — 아래 부재 단언이 공허하다"
  assert_eq "$(records "$($where)")" "" "${where}(맞추기): 번호 없는 PR 을 찾아 적는 pr-record 가 없다(AC17 · 8ce8e648 — 양의 짝: 위 순서 락)"
  [ -n "$(records "$($where) 그다음 번호 없는 PR 을 \`ledger pr-record\` 로 적는다.")" ] && ok "양성 대조(${where}): ledger pr-record 를 넣으면 잡는다" || no "양성 대조(${where}): ledger pr-record 를 넣어도 못 잡는다"
done
rebuild_list() {  # rebuild_list <글> — 걸음 1 판단의 「다시 만들 수 있는 것(…)은 주인에서 다시 모은다」 괄호 안
  PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = sys.argv[1]
a = t.find("다시 만들 수 있는 것(")
b = t.find(")은 주인에서 다시 모은다", a)
print(t[a + len("다시 만들 수 있는 것("):b] if 0 <= a < b else "")' "$1"
}
rebuild_names_epic() {  # rebuild_names_epic <글> — 다시 모으는 목록이 에픽 PR 번호 기록을 가리키는 말
  rebuild_list "$1" | hit '에픽 PR|PR 번호|번호 기록'
}
[ -n "$(rebuild_list "$(cyc 1)")" ] && ok "지휘 걸음 1: 다시 모으는 목록을 읽었다" || no "지휘 걸음 1: 다시 모으는 목록이 비었다 — 아래 부재 단언이 공허하다"
assert_eq "$(rebuild_names_epic "$(cyc 1)")" "" "지휘 걸음 1(판단): 다시 모으는 목록이 에픽 PR 번호 기록을 가리키지 않는다(AC17 · AC19 — 양의 짝: 그대로 둔다)"
assert_contains "$(cyc 1)" '`## 에픽 PR` 은 다시 모으지 않고 그대로 둔다' "지휘 걸음 1(판단): 깨진 기계 상태에서도 \`## 에픽 PR\` 은 다시 모으지 않는다"
for lit in '다시 만들 수 있는 것(PR 번호 · 자원 · 기다리는 질문)은 주인에서 다시 모은다.' '다시 만들 수 있는 것(PR 캐시(`## PR`) · `## 에픽 PR` · 자원)은 주인에서 다시 모은다.'; do
  [ -n "$(rebuild_names_epic "$lit")" ] && ok "양성 대조(걸음 1 목록): 「${lit}」 를 잡는다" || no "양성 대조(걸음 1 목록): 「${lit}」 를 못 잡는다"
done
assert_eq "$(rebuild_names_epic '다시 만들 수 있는 것(PR 캐시(`## PR`) · 자원 · 기다리는 질문)은 주인에서 다시 모은다.')" "" "양성 짝(걸음 1 목록): PR 캐시 · 자원 · 기다리는 질문은 잡지 않는다"
cyc_head() {  # cyc_head [파일] — `## 지휘 순환` 머리(걸음 1 앞까지)
  awk '$0=="## 지휘 순환"{f=1; next} f && /^###? /{exit} f' "${1:-$LOOPF}"
}
HEAD_BULLET="$(cyc_head | grep -F -- 'pr-record' || true)"
[ -n "$HEAD_BULLET" ] && ok "지휘 순환 머리에 번호 적기 불릿이 있다" || no "지휘 순환 머리에 번호 적기 불릿이 없다"
for lit in '--drop' '맞지 않는다' '걸음 4' '걸음 5' '--pr <번호>'; do
  assert_contains "$HEAD_BULLET" "$lit" "지휘 순환 머리 불릿: $lit"
done
# 걸음 7 정리 — `## 에픽 PR` 과 `## PR`(PR 캐시)을 남긴다(AC19 · #412). 깨지면 끝난 로드맵의 머지된 에픽이 「설계 중」 으로 보인다
KEEP_LINE="$(cyc 7 | grep -F -- '- 기계 상태:' || true)"
LEAVE_LINE="$(cyc 7 | grep -F -- '- 남기는 것:' || true)"
# 긍정형 남김 — 「남기지 않고」 · 「남기지 말고」 · 「남기되」 는 남김이 아니다
KEEP_V='(?:남기(?!지|되)|남긴|남겨)'
keeps() {  # keeps <대상 정규식> <글> — 「 — 」 앞 지시 절에서 대상 뒤에 긍정형 남김이 온다
  printf '%s\n' "$2" | hit "(?m)^[^—\n]*?(${1})[^.—\n]*?${KEEP_V}"
}
only_keeps() {  # only_keeps <글> — 「…만 남기」: 그 밖은 모두 지우라는 뜻
  printf '%s\n' "$1" | hit "만 ?${KEEP_V}"
}
leaves_pr() {  # leaves_pr <남기는 것 줄> — `## PR` 을 남긴다고 하면 ok
  [ -n "$(keeps '`## PR`' "$1")" ] && [ -z "$(only_keeps "$1")" ] && echo ok
}
assert_eq "$(leaves_pr "$LEAVE_LINE")" "ok" "지휘 걸음 7(남기는 것 줄): \`## PR\` 을 남긴다 (#412)"
for lit in '- 남기는 것: 기계 상태(정리하되 `## 에픽 PR` 만 남긴다).' \
           '- 남기는 것: 기계 상태(정리하되 `## 에픽 PR` 은 남긴다 — `## PR` 은 다시 채울 수 있다).' \
           '- 남기는 것: 기계 상태(정리하되 `## 에픽 PR` 은 남기고 `## PR` 은 다시 채운다).'; do
  assert_eq "$(leaves_pr "$lit")" "" "양성 대조(#412 남기는 것 줄): 「${lit}」 를 잡는다"
done
# 지우거나 비우는 동사 — 연결형(비우고 · 지우고) · 삭제 · 빼기까지. 「비우면」(결과 설명)은 지시가 아니다
WIPE_V='(지우|비우|지운|비운|지워|비워|삭제|빼|뺀)(?!면(?!서))'
# 한 절 창 — 긍정형 남김(남김 절) · 「 — 」(절 나눔) · 문장 끝 `.` 을 넘지 않는다. 파일 확장자의 `.`(`.py` 따위)은 문장 끝이 아니다
CLAUSE="(?:(?!${KEEP_V}| — )(?:[^.]|\\.(?=[A-Za-z_])))*"
wipes() {  # wipes <대상 정규식> <글> — 한 절 안에서 대상과 지우는 동사가 함께 나오는 글
  printf '%s\n' "$2" | hit "(${1})${CLAUSE}${WIPE_V}|${WIPE_V}${CLAUSE}(${1})"
}
wipes_epic() { wipes '에픽 PR' "$1"; }
wipes_pr() { wipes '`## PR`|PR 캐시' "$1"; }
assert_eq "$(wipes_epic "$(cyc 7)")" "" "지휘 걸음 7: \`## 에픽 PR\` 을 지우거나 비우는 문장이 없다(AC19 — 양의 짝: 남기고)"
assert_eq "$(wipes_pr "$(cyc 7)")" "" "지휘 걸음 7: \`## PR\` 을 지우거나 비우는 문장이 없다(#412 — 양의 짝: 남기고)"
for lit in '- 기계 상태: `## 에픽 PR` 도 비운다.' '- 기계 상태: 모두 비운다 — `## 에픽 PR` 까지 지운다.' \
           '- 기계 상태: 모든 절을 비운다(`## 에픽 PR` 포함).' '- `## 에픽 PR` 을 비우고 끝낸다.' \
           '- `## 에픽 PR` 절은 삭제한다.'; do
  [ -n "$(wipes_epic "$(cyc 7) $lit")" ] && ok "양성 대조(AC19): 「${lit}」 를 잡는다" || no "양성 대조(AC19): 「${lit}」 를 못 잡는다"
done
for lit in '- 기계 상태: `## PR` 도 비운다.' '- 기계 상태: PR 캐시까지 지운다.' \
           '- 기계 상태: 모든 절을 비운다(`## PR` 포함).' '- 표지를 풀기 전에 `## PR` 을 비우고 끝낸다.' \
           '- PR 캐시를 지우고 표지를 푼다.' '- `## PR` 절은 삭제한다.' '- `## PR` 줄은 걸음 6 처럼 뺀다.' \
           '- `## PR` 은 `conductor_ledger.py drop` 으로 지운다.' '- `## 에픽 PR` 은 남기고 `## PR` 은 비운다.'; do
  [ -n "$(wipes_pr "$(cyc 7) $lit")" ] && ok "양성 대조(#412): 「${lit}」 를 잡는다" || no "양성 대조(#412): 「${lit}」 를 못 잡는다"
done
for lit in '- 기계 상태: `## 에픽 PR` 과 `## PR`(PR 캐시)은 남기고 나머지를 비운다(남은 자원이 없을 때) — 에픽 PR 번호와 PR 캐시로 판정한다.' \
           '- PR 캐시를 비우면 상태 보기에서 머지된 에픽이 머지되지 않은 것으로 보인다.'; do
  assert_eq "$(wipes_epic "$lit")$(wipes_pr "$lit")" "" "양성 짝(AC19 · #412): 남김 절 · 결과 설명은 잡지 않는다 — 「${lit}」"
done
step7_keeps() {  # step7_keeps <기계 상태 줄> — 지시가 두 절을 남기고 어느 쪽도 지우지 않으면 ok
  [ -n "$(keeps '`## 에픽 PR`' "$1")" ] && [ -n "$(keeps '`## PR`' "$1")" ] && [ -z "$(only_keeps "$1")" ] \
    && [ -z "$(wipes_epic "$1")" ] && [ -z "$(wipes_pr "$1")" ] && echo ok
}
assert_eq "$(step7_keeps "$KEEP_LINE")" "ok" "지휘 걸음 7(기계 상태 줄): 두 절을 남기고 지우지 않는다(AC19 · #412)"
# 뒤집은 지시 — #412 의 원래 문장과 qg 리뷰가 재현한 말 바꾸기. 어느 것도 통과하면 안 된다
for lit in '- 기계 상태: `## 에픽 PR` 만 남기고 나머지를 비운다(남은 자원 · agent · 쌓인 기록이 없을 때) — 에픽 PR 번호 기록은 다시 만들 수 없고, 정리 뒤에도 같은 번호로 머지를 판정한다.' \
           '- 기계 상태: `## 에픽 PR` 만 남기고 나머지를 비운다 — `## PR` 은 다시 만들 수 있다.' \
           '- 기계 상태: `## 에픽 PR` 은 남기고 `## PR` 은 남기지 않고 나머지와 함께 비운다(남은 자원이 없을 때).' \
           '- 기계 상태: `## 에픽 PR` 은 남기고 `## PR` 은 남기지 말고 비운다.' \
           '- 기계 상태: `## 에픽 PR` 은 남기고, `## PR` 은 남길 필요가 없다. 나머지를 비운다.' \
           '- 기계 상태: `## 에픽 PR` 과 `## PR` 중 `## 에픽 PR` 만 남기고 나머지를 비운다.' \
           '- 기계 상태: `## 에픽 PR` 과 `## PR` 은 남기되 끝나면 비운다.' \
           '- 기계 상태: `## 에픽 PR` 은 남기고 `## PR` 을 비우면서 정리한다.'; do
  assert_eq "$(step7_keeps "$lit")" "" "양성 대조(#412 뒤집기): 「${lit}」 를 잡는다"
done
assert_eq "$(step7_keeps '- 기계 상태: `## PR`(PR 캐시)과 `## 에픽 PR` 은 남겨 두고 나머지는 비운다 — 상태 계산이 PR 캐시 줄로 머지를 판정한다.')" "ok" \
  "양성 짝(#412): 말을 바꿔도 두 절을 남기면 통과한다"
epic_pr_by_hand() {  # epic_pr_by_hand <파일> — `## 에픽 PR` 을 손으로 적는 `--section "에픽 PR"`
  PYTHONIOENCODING=utf-8 python3 -I -c 'import re, sys
for i, line in enumerate(open(sys.argv[1], encoding="utf-8").read().splitlines(), 1):
    if re.search(r"--section\s+(\"에픽 PR\"|'"'"'에픽 PR'"'"')", line):
        print(i)' "$1"
}
assert_eq "$(epic_pr_by_hand "$CDALL")" "" "conducting.md: 에픽 PR 번호를 손으로 적는 --section \"에픽 PR\" 이 없다(AC2 — 양의 짝: pr-record)"
for lit in '`ledger add --roadmap <로드맵> --session <세션> --section "에픽 PR" --cells "x"`' "\`ledger add --section '에픽 PR' --cells \"x\"\`"; do
  { cat "$CDALL"; printf '%s\n' "$lit"; } > "$T/epr.md"
  [ -n "$(epic_pr_by_hand "$T/epr.md")" ] && ok "양성 대조(AC2): 「${lit}」 를 넣으면 잡는다" || no "양성 대조(AC2): 「${lit}」 를 못 잡는다"
done
pr_hash() {  # pr_hash <글> — 명령 예시의 `--pr #…`(번호는 숫자만 쓴다)
  printf '%s\n' "$1" | hit '--pr\s+#'
}
assert_eq "$(pr_hash "$(cat "$CDALL")")" "" "conducting.md: 명령 예시에 --pr # 가 없다(번호는 숫자만)"
[ -n "$(pr_hash 'ledger pr-record --epic <에픽> --pr #123')" ] && ok "양성 대조: --pr #123 을 잡는다" || no "양성 대조: --pr #123 을 못 잡는다"

# gh 없을 때의 대체 길은 없다(R8 계획 2 Task 5 · AC20) — 「gh 가 없…」 · 「`gh` 가 없…」 · 「gh 없음」 문장 부재 + 손 절차 5 의 -R 양의 짝.
gh_absent() {  # gh_absent <파일> — gh 가 없을 때를 말하는 줄 번호
  PYTHONIOENCODING=utf-8 python3 -I -c 'import re, sys
for i, line in enumerate(open(sys.argv[1], encoding="utf-8").read().splitlines(), 1):
    if re.search(r"(?<![\w-])`?gh`?\s*(?:가\s*|이\s*)?없", line):
        print(i)' "$1"
}
assert_eq "$(gh_absent "$CDALL")" "" "conducting.md: gh 가 없을 때의 대체 길 문장이 없다"
for lit in '`gh` 가 없거나 GitHub 레포가 아니면 설계문서 `## 미룸` 표에 적는다.' 'gh 가 없으면 PR 을 열 명령을 준다.' 'gh 없음이면 건너뛴다.'; do
  { cat "$CDALL"; printf '%s\n' "$lit"; } > "$T/gh.md"
  [ -n "$(gh_absent "$T/gh.md")" ] && ok "양성 대조: 「${lit}」 를 넣으면 잡는다" || no "양성 대조: 「${lit}」 를 못 잡는다"
done
{ cat "$CDALL"; printf '%s\n' 'ghost 가 없다 · gh-repo.sh 가 없다'; } > "$T/gh.md"
assert_eq "$(gh_absent "$T/gh.md")" "" "양성 짝: 다른 낱말(ghost · gh-repo.sh)은 잡지 않는다"
assert_contains "$(step 5)" '`gh pr create -R "$(python3 "<SD>"/scripts/gh_repo.py slug)"`' "손 절차 5: PR 은 gh_repo.py slug 로 origin 을 명시해 연다(음의 락의 양의 짝)"

# 레포 전용 값 · 루트 토큰 · references/ 꼴 가리킴 — 줄마다 낸다.
banned() {
  python3 -I - "$1" <<'PY'
import re, sys
text = open(sys.argv[1], encoding="utf-8").read()
pats = [r"origin/main", r"(?<![A-Za-z])main(?![A-Za-z])", r"(?<![A-Za-z])opus(?![A-Za-z])",
        r"(?<![A-Za-z])fable(?![A-Za-z])", r"plugins/spec-distill", r"docs/superpowers", r"feature/",
        r"(?<![A-Za-z])master(?![A-Za-z])", r"(?<![A-Za-z])sonnet(?![A-Za-z])", r"(?<![A-Za-z])haiku(?![A-Za-z])",
        r"plugins/", r"shared/tests", r"\.superpowers/", r"DEVBREW_", r"\$\{CLAUDE_PLUGIN_ROOT\}", r"references/[A-Za-z0-9_.-]+\.md",
        r"worktree 의 spec-distill"]
for i, line in enumerate(text.splitlines(), 1):
    # `<SD>/…/x.md`(`..` 성분 없음)는 conducting.md 가 정의한 플러그인 폴더 자리표 아래 경로다 — references/ 금지에서만 그 구간을 뺀다.
    # 나머지 금지 패턴은 줄 원문 그대로 본다. 맨몸 references/x.md 는 그대로 잡는다.
    scan = re.sub(r"<SD>/(?:(?!\.\.)[A-Za-z0-9_.-]+/)*(?!\.\.)[A-Za-z0-9_.-]+\.md", "", line)
    for p in pats:
        target = scan if p == r"references/[A-Za-z0-9_.-]+\.md" else line
        if re.search(p, target):
            print("%d: %s — %s" % (i, p, line.strip()[:80]))
PY
}
assert_eq "$(banned "$CDALL")" "" "레포 전용 값 · 루트 토큰 · references/ 꼴 가리킴이 없다"
for lit in 'origin/main' 'model_strong: opus' 'python3 plugins/spec-distill/scripts/x.py' '${CLAUDE_PLUGIN_ROOT}/scripts' \
           'references/epic-handoff.md' 'feature/roadmap-x' 'main 에서 만든다' '.superpowers/sdd/x' \
           'origin/master' 'model_standard: sonnet' 'haiku 로 부른다' 'plugins/other/x.py' 'shared/tests/x.sh' \
           '줄 안의 플러그인 루트 변수는 그 에픽 worktree 의 spec-distill 플러그인 폴더로' \
           '`<SD>/main.md`' '`<SD>/feature/x.md`' '`<SD>/../../docs/superpowers/specs/x.md`' '`<SD>/.superpowers/sdd/x.md`' \
           '`<SD>/../x/references/y.md`'; do
  { cat "$CDALL"; printf '%s\n' "$lit"; } > "$T/mut.md"
  [ -n "$(banned "$T/mut.md")" ] && ok "양성 대조: 「${lit}」 를 넣으면 잡는다" || no "양성 대조: 「${lit}」 를 못 잡는다"
done
{ cat "$CDALL"; printf '%s\n' '`<SD>/skills/epic-conductor/references/qg-review.md` 를 읽고'; } > "$T/mut.md"
assert_eq "$(banned "$T/mut.md")" "" "음성 대조: <SD>/ 아래 references 경로는 잡지 않는다"
{ cat "$CDALL"; printf '%s\n' '`<SD>/x.md` 와 맨몸 references/qg-review.md'; } > "$T/mut.md"
[ -n "$(banned "$T/mut.md")" ] && ok "양성 대조: <SD>/ 경로 옆의 맨몸 references/ 는 잡는다" || no "양성 대조: <SD>/ 경로 옆의 맨몸 references/ 를 못 잡는다"

# 가리키는 skill 은 실재한다(아직 없는 skill 을 가리키는 릴리스 금지 — 설계 §11).
# dispatch 자리의 `subagent_type: "spec-distill:<이름>"` 은 skill 이 아니라 agent 를 가리킨다 — 그 이름은 agents/<이름>.md 로 따로 본다.
REF_FILES="$CDALL $SD/references/epic-handoff.md $RED $SD/references/proceed-gate.md"
skill_refs() { grep -hv 'subagent_type:' "$@" | grep -oE 'spec-distill:[a-z][a-z-]*' | sed 's/^spec-distill://' | LC_ALL=C sort -u; }
agent_refs() { grep -h 'subagent_type:' "$@" | grep -oE 'spec-distill:[a-z][a-z-]*' | sed 's/^spec-distill://' | LC_ALL=C sort -u; }
missing_refs() {  # missing_refs <파일...> — 없는 것을 `skill <이름>` · `agent <이름>` 줄로
  local x
  for x in $(skill_refs "$@"); do [ -f "$SD/skills/$x/SKILL.md" ] || echo "skill $x"; done
  for x in $(agent_refs "$@"); do [ -f "$SD/agents/$x.md" ] || echo "agent $x"; done
}
n=0
# shellcheck disable=SC2086
for s in $(skill_refs $REF_FILES); do
  n=$((n+1))
  [ -f "$SD/skills/$s/SKILL.md" ] && ok "가리키는 skill 이 있다: $s" || no "없는 skill 을 가리킨다: $s"
done
[ "$n" -ge 1 ] && ok "skill 이름을 ${n}개 읽었다" || no "skill 이름을 하나도 못 읽었다 — 위 검사가 공허하다"
m=0
# shellcheck disable=SC2086
for a in $(agent_refs $REF_FILES); do
  m=$((m+1))
  [ -f "$SD/agents/$a.md" ] && ok "dispatch 자리가 부르는 agent 가 있다: $a" || no "없는 agent 를 부른다: $a"
done
[ "$m" -ge 1 ] && ok "dispatch 자리 agent 이름을 ${m}개 읽었다" || no "dispatch 자리 agent 이름을 하나도 못 읽었다 — 위 검사가 공허하다"
# 변이 대조 — 변이 전 사본은 없음이 0 이고, 없는 skill · 없는 agent · skill 이름으로 부른 agent 를 넣으면 그 줄 하나가 나온다
# shellcheck disable=SC2086
cat $REF_FILES > "$T/refs.md"
assert_eq "$(missing_refs "$T/refs.md")" "" "변이 대조의 짝: 변이 전 사본은 없는 skill · agent 가 없다"
{ cat "$T/refs.md"; printf '%s\n' '`/spec-distill:no-such-skill` 을 부른다'; } > "$T/refs-mut.md"
assert_eq "$(missing_refs "$T/refs-mut.md")" "skill no-such-skill" "변이 대조: 없는 skill 이름을 넣으면 잡는다"
{ cat "$T/refs.md"; printf '%s\n' '  subagent_type: "spec-distill:no-such-agent",'; } > "$T/refs-mut.md"
assert_eq "$(missing_refs "$T/refs-mut.md")" "agent no-such-agent" "변이 대조: 없는 agent 이름을 넣으면 잡는다"
{ cat "$T/refs.md"; printf '%s\n' '  subagent_type: "spec-distill:spec-review",'; } > "$T/refs-mut.md"
assert_eq "$(missing_refs "$T/refs-mut.md")" "agent spec-review" "변이 대조: skill 이름으로 agent 를 부르면 잡는다(skill 실재가 agent 검사를 채우지 않는다)"

# 환경 때문에 기본값을 지키지 못할 때 — 지휘 순환 첫 문단이 풀 길 찾기와 알림을 시킨다
FIRSTP="$(awk '$0=="## 지휘 순환"{f=1;next} f&&NF{p=1} f&&p&&!NF{exit} f&&p' "$TOC")"
for lit in '스스로 풀 길을 먼저 찾고' '그 응답에서 무엇이 막혔는지 사용자에게 알린다'; do
  assert_contains "$FIRSTP" "$lit" "지휘 순환 첫 문단: $lit"
done

# 고아 방지 — 재분해 6 이 손 절차를 가리킨다.
assert_file_grep "$RED" '\$\{CLAUDE_PLUGIN_ROOT\}/references/conducting-manual\.md' "재분해 6 이 손 절차 파일을 가리킨다"
finish
