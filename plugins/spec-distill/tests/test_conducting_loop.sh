#!/usr/bin/env bash
# R5 계획 3 — 지휘 순환(`references/conducting.md` 의 `## 지휘 순환` · 걸음마다의 `references/conducting-step-<n>.md` · `references/conducting-resume.md`): 걸음 1~7 · 다섯 칸 · 걸음별 장치 · 끝 절은 손 절차(AC16).
# 정적 락이다 — 리더 세션이 실제로 따르는지는 재지 못한다(그것은 계획 끝의 관측표).
# Run (리포 루트에서): bash plugins/spec-distill/tests/test_conducting_loop.sh
set -u
ROOT="$(cd "$(dirname "$0")/../../.." && pwd)"
. "$ROOT/shared/tests/assert.sh"
. "$ROOT/plugins/spec-distill/tests/conducting_corpus.sh"
CD="$ROOT/plugins/spec-distill/references/conducting.md"
LOOP="$(cd_loop | awk '$0=="## 지휘 순환"{f=1;next} f&&/^## /{exit} f')"
[ -n "$LOOP" ] && ok "지휘 순환 절을 읽었다" || { no "지휘 순환 절이 없다"; finish; exit $?; }
assert_eq "$(grep -E '^## ' "$CD" | tail -1)" "## 손으로 따르는 절차" "끝 절은 손으로 따르는 절차다(AC16)"
assert_eq "$(grep -E '^## ' "$(cd_manual_file)" | tail -1)" "## 손으로 따르는 절차" "손 절차 파일의 끝 절도 손으로 따르는 절차다(AC16)"
assert_eq "$(printf '%s\n' "$LOOP" | grep -E '^### [1-7]\. ' | sed 's/^### \([1-7]\)\..*/\1/' | tr '\n' ' ')" "1 2 3 4 5 6 7 " "걸음 1~7 이 차례로 있다"
step() { printf '%s\n' "$LOOP" | awk -v n="$1" 'index($0, "### " n ". ")==1{f=1;next} f&&/^### /{exit} f'; }
for n in 1 2 3 4 5 6 7; do
  for cell in '- 기본값:' '- 판단:' '- 부를 skill:' '- 기록:' '- 기계 상태:'; do
    assert_eq "$(step "$n" | grep -cF -- "$cell" || true)" "1" "걸음 ${n}: 「${cell}」 칸이 하나"
  done
done
once() { assert_eq "$(step "$1" | grep -oF -- "$2" | wc -l | tr -d ' ')" "1" "걸음 ${1}: 「${2}」 정확히 한 번"; }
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
for lit in 'control_plane.py show --tasks <로드맵>' 'conductor_sync.py --roadmap <로드맵>' '읽기 전용으로 보이며' \
           '덮어쓰지 않는다' '주인을 믿고 캐시를 고친 뒤 알린다' '놀고 있는 agent 는 내린다' '기억에 기대지 않는다' \
           'ledger orphans' '처음일 때만 거두기 · 주인 모를 worktree · 판 차이' '같은 명령에 `--takeover` 를 붙여 다시 부른다'; do once 1 "$lit"; done
for lit in '「지금 답할 수 있나」' '배경과 함께 하나씩' '어느 에픽의 질문인지 알린다' '그 답에 기대는 일' '무관하다고 본 이유를 적는다' \
           '그 리뷰 게이트의 질문 호출에 섞지 않고' 'ledger audit' 'brainstorming 을 거친다' \
           '그 대화의 메시지와' '따로 된 메시지로' 'brainstorming 의 첫 메시지부터 spec 리뷰의 승인 게이트까지'; do once 2 "$lit"; done
for lit in '한 번에 한 에픽씩' '다른 세션을 열라는 줄을 주지 않는다' '`AskUserQuestion` 으로 승인받는다' '같은 폴더 `epic-handoff.md` 의 에픽 넘김 줄' \
           'worktree-path --name <이름>' '하니스의 새 worktree 만들기를 쓸 수 없어서' '옮기기 전에 지금 자리의 쓰기(커밋 포함)를 끝낸다' \
           '진입 사전 검사 줄의 `root=` 가 그 worktree 인지 확인한 뒤 리뷰한다' '리뷰 원장이 라운드 · 상한을 잇는다' \
           'ledger record --spec <설계문서> --approval' '규모(몇 agent · 무엇)를 알린다' '「승인 — 계획 담당자에게」' \
           '같은 턴에 아래 보내기대로 계획 agent 를 보낸다' \
           '묶음의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다' '설계를 시작하는 에픽마다 `superpowers:brainstorming` 을 다시 부른다' '같은 세션에서 앞 에픽 때 부른 것으로 갈음하지 않는다' \
           '설계문서는 사용자가 접근을 고른 뒤에 쓴다' '묶음의 확정 항목에 대한 되비춤만으로' '조사 결과에 대한 한마디 수락만으로 쓰지 않는다' \
           '답이 추천 수락으로만 이어지면' '사용자만 답할 수 있는 물음(무엇을 왜)을 물었는지 다시 본다' '`isolation: "worktree"`' 'git switch --ignore-other-worktrees <에픽 브랜치>' \
           '그 agent 가 돌아올 때까지 그 worktree 를 떠나지 않는다' '임시 파일에 쓴 뒤 `cp` 로 옮긴다' '세션이 옮기면 격리 없이 띄운 하위 agent 도 따라 옮긴다' \
           '`git -C <에픽 worktree> switch --detach` 로 그 브랜치를 놓는다' '깨끗하지 않으면 보내지 않고 보인다' \
           'agent 가 쓴 worktree 를 `## 자원` 의 그 에픽 worktree 로 바꿔 적고' '그 브랜치를 체크아웃한 worktree 가 둘 이상이면 쓰지 않고 멈춰 보인다' \
           '놓은 옛 worktree 에서는 커밋하지 않는다' '`ledger add --section "쌓인 기록"` 으로 쌓았다가 돌아온 뒤 `ledger flush` 로 옮기고'; do once 3 "$lit"; done
once 3 '거절되거나 그 자리의 git 이 막히면'
once 3 '메인 체크아웃 꼭대기를 자기 worktree 꼭대기로 바꾼 경로다'
for old in '절별 승인' '이 턴에는 계획 agent 를 띄우지 않는다' '턴을 끝낸다' '「여기서 계속」'; do
  assert_not_contains "$(step 3)" "$old" "걸음 3: 옛 문장 「${old}」 이 없다(양성 짝: 승인 질문 하나 · 같은 턴 계획 agent)"
done
for lit in '실행 방식은 writing-plans 가 권하는 방식이고' '계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다' \
           '계획을 쓴 agent 가 스스로 가르지 않는다' '답 전에는 그 에픽의 구현을 보내지 않는다' '그 에픽만 멈추고' '다른 에픽은 계속한다' \
           'ledger rulings' '판정 줄 — 셀 수 없음' 'check_bundle_coverage.py --impl' 'ledger write-sections' 'ledger flush' '같은 worktree 에 두 writer 를 두지 않는다'; do once 4 "$lit"; done
# 걸음 5 의 스위트 대조 · 통합 리뷰 · 리뷰 뒤 반영 글은 머지 준비 담당자 틀의 「맡는 일 — 처음」 에 산다(설계 §4)
MP="$ROOT/plugins/spec-distill/skills/epic-conductor/references/merge-prep.md"
mp_first() { [ -f "$MP" ] && awk '$0=="## 맡는 일 — 처음"{f=1;next} f&&/^## /{exit} f' "$MP"; }
once_mp() { assert_eq "$(mp_first | grep -oF -- "$1" | wc -l | tr -d ' ')" "1" "머지 준비 틀 「맡는 일 — 처음」: 「${1}」 정확히 한 번"; }
for lit in 'merge_check.py run --roadmap {{로드맵}} --branch {{브랜치}} --keep-merged{{구현 결과 인자}}{{시험한 커밋 인자}} > {{스위트 출력 파일}}' 'ledger review-pack' \
           '그 자리의 등급(센 — 크기 · 위험에 따라 옮겨도 센 아래로 고르지 않는다)' '「이 PR 이 고침」 · 「뒤 에픽이 고침」' '`## 통합 리뷰 인계`' 'PR 하나에 두 번까지' '3(검사 불가)이면 사유를 그대로 결과 파일 `## 막힘` 에 적고 그 PR 의 머지 준비를 멈춘다' '`실패 출력`'; do once_mp "$lit"; done
for lit in '사용자가 PR 마다 승인하고 리더가 머지한다'; do once 5 "$lit"; done
for lit in 'superpowers:systematic-debugging' 'superpowers:verification-before-completion' 'superpowers:receiving-code-review'; do
  assert_contains "$(step 5)" "$lit" "걸음 5: $lit"
done
for lit in '직접 merge 하지 않는다' '다음 task 경계에서 merge 하라고' '그 에픽만 멈추고 알린다' '`redecompose.md`' '브랜치는 지우지 않는다' 'ledger pending' '맡을 에픽을 제안하고' '이슈를 새로 만드는 것은 그때마다 묻는다'; do once 6 "$lit"; done
for lit in '끝에서 끝 확인' 'ledger release'; do once 7 "$lit"; done
once 5 'qg-review.md` 를 읽고 그 자리(「머지 앞」)'
PREMERGE=('`ledger pr-refresh --roadmap <로드맵> --session <세션> --epic <에픽>`' '으로 PR 캐시를 새로 채운 뒤' '머지 앞 qg 리뷰와 되돌리기' '관문(`gate`)' '→ 스위트 대조')
assert_eq "$(chain "$(step 5)" "${PREMERGE[@]}")" "yes" "걸음 5: pr-refresh → 머지 앞 qg 리뷰 → 관문 → 스위트 대조 차례"
# 첫 조각(pr-refresh 명령)은 걸음 5 에 두 번 나온다 — 차례의 닻이라 1회 확인은 둘째 조각부터
for k in "${PREMERGE[@]:1}"; do once 5 "$k"; done
assert_eq "$(chain '`ledger pr-refresh --roadmap <로드맵> --session <세션> --epic <에픽>` 으로 PR 캐시를 새로 채운 뒤 → 스위트 대조 → 머지 앞 qg 리뷰와 되돌리기 → 관문(`gate`)' "${PREMERGE[@]}")" "no" "양성 대조: 스위트 대조가 머지 앞 qg 리뷰보다 앞이면 no"
# 병렬 — 보내거나 거둘 때마다 동시 가능한 일을 훑어 바로 보낸다(사용자 「일단 더 병렬진행 안한 이유는 3개 진행중이어서인거야?」)
for lit in 'agent 를 보내거나 거둘 때마다 상태 계산의 동시 가능 목록과 승인된 설계의 남은 계획을 훑어' '의존 · 같은 파일 겹침 · 기다리는 답이 없는 일은 규모를 알리고 바로 보낸다' \
           '동시에 돌리는 큰 작업의 권장 수는 기본 3' '(레포 설정 파일이나 로드맵 머리말의 `parallel_default` 로 바꾼다)' '이고 상한이 아니다(사용자가 늘린다)'; do once 1 "$lit"; done
for lit in 'agent 를 보내거나 거둘 때마다 동시에 갈 일을 훑어 보내는 것 · 권장 수 · 구현 담당자 앞의 「차례로」 확인' '`<SD>/references/conducting-step-1.md` 의 판단 칸대로 한다'; do once 4 "$lit"; done
assert_not_contains "$(step 4)" '권장 수는 기본 3' "걸음 4: 걸음 1 과 함께 쓰던 병렬 문단은 걸음 1 에만 있다(양성 짝: once 1 「권장 수는 기본 3」)"
# cap_hits 허용 표본 — 글을 무는 확인이 아니다(아래 양성 짝에만 쓴다)
PAR_SAMPLE='agent 를 보내거나 거둘 때마다 상태 계산의 동시 가능 목록과 승인된 설계의 남은 계획을 훑어, 의존 · 같은 파일 겹침 · 기다리는 답이 없는 일은 규모를 알리고 바로 보낸다 — 동시에 돌리는 큰 작업의 권장 수는 기본 3(레포 설정 파일이나 로드맵 머리말의 `parallel_default` 로 바꾼다)이고 상한이 아니다(사용자가 늘린다).'
# 리더 수리 2 — 원천에서 다시 세기 · 맞추기 순서 · 완료 표시는 끝이 아님 · 잠금 대기는 줄 · 권장 수 · 채우기 · 로드맵 밖 일
for lit in '맞추기 순서(보낼 때 · 돌아올 때 · 진행 상황을 말할 때마다 같은 턴에)' '하니스 agent 목록(`ListAgents`)' '언제 조회했는지 알리며 보고' \
           '조회하지 않은 숫자는 말하지 않는다' '이름 없는 agent(하위 agent 가 띄운 agent)는 세지 않는다' 'ledger progress --roadmap <로드맵>' \
           'completed 만으로 멈춤을 단정하지 않는다' '「waiting on its own background work」' '판단이 모호하면 그 agent 에 한 줄 묻는다' \
           '잠금 대기는 멈춤이 아니라 줄이다' 'ledger suite-lock --roadmap <로드맵>' '짧은 리뷰어와 하위 agent 가 띄운 agent 는 세지 않는다' \
           '권장 수는 기본값이지 상한이 아니다 — 사용자가 늘리고' '리더가 이유와 함께 늘리자고 제안한다' '모자라면 채우기:' \
           '에픽 또는 「로드맵 밖」' '--section "작업"' '표에만 있고 원천에 없는 줄은 지우고'; do once 1 "$lit"; done
recon_order() {  # recon_order <글> — 맞추기 순서 문장 안에서 agent 목록 → 상태 계산 → 권장 수 → 채우기 → 조회한 때 알리기면 yes(「조회」 는 ① 에도 있어 마지막 자리로 본다)
  PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = sys.argv[1]
s = t.find("맞추기 순서(")
e = t.find("\n", s)
seg = (t[s:e] if e >= 0 else t[s:]) if s >= 0 else ""
ks = ["agent 목록", "상태 계산", "권장 수", "채우기"]
ix = [seg.find(k) for k in ks] + [seg.rfind("조회")]
print("yes" if s >= 0 and min(ix) >= 0 and ix == sorted(ix) else "no")' "$1"
}
assert_eq "$(recon_order "$(step 1)")" "yes" "걸음 1: 맞추기 순서는 agent 목록 → 상태 계산 → 권장 수 → 채우기 → 조회한 때"
assert_eq "$(recon_order '맞추기 순서(x): ① 상태 계산 ② agent 목록 ③ 권장 수 ④ 채우기 ⑤ 조회한 때')" "no" "양성 대조: 상태 계산이 agent 목록보다 앞이면 no"
assert_eq "$(recon_order '맞추기 순서(x): ① agent 목록을 조회하고 ② 상태 계산 ③ 권장 수 ④ 채우기')" "no" "양성 대조: 조회한 때가 빠지면 no"
assert_eq "$(recon_order '맞추기 순서(x): ① agent 목록 ② 상태 계산 ③ 권장 수 ④ 채우기 ⑤ 조회한 때')" "yes" "양성 짝: 규칙대로면 yes"
assert_eq "$(recon_order "$(step 4)")" "yes" "걸음 4: 돌아오면 맞추기 순서(agent 목록 → 상태 계산 → 권장 수 → 채우기 → 조회한 때)로 다시 센다"
for lit in '③ 돌고 있는 수 대 권장 수' '⑤ 조회한 때를 알리며 보고'; do once 4 "$lit"; done
once 3 '하위에게 보내는 글에는 `ledger suite-lock --roadmap <로드맵>` 의 첫 줄(공유 스위트 잠금 경로)을 싣는다'
once_mp '하위 agent 의 전체 스위트 · qg 의 차등 테스트와 같은 잠금이다'
assert_not_contains "$(step 5)$(mp_first)" '하위 agent 의 전체 스위트와 같은 잠금이다' "걸음 5 · 머지 준비 틀: 쓰는 쪽을 둘로 적던 옛 잠금 문장이 없다(양성 짝: 셋)"
assert_contains "$(step 4 | grep -F -- '- 기록:')" '「설계에 없던 결정」 을 가른 결과와 이유 → 설계문서 `## 지휘 기록`' "걸음 4: 가른 결과는 지휘 기록에(결정 기록 울타리 밖)"
assert_not_contains "$(step 4)" '사용자 원문과 함께 `## 지휘 기록` 에 둔다' "걸음 4: 닫힌 리뷰의 결정 줄을 지휘 기록으로 보내던 옛 ③ 이 없다(양성 짝: 새 ③)"
for lit in '사용자 결정 원문을 설계문서 `## 결정 기록` 에 남겨야 하면 갈래가 셋이다' '그 문서의 리뷰가 열려 있으면 그 리뷰의 결정 줄 펜스(`decision-line` — 엔진 `log-decision`)로 쓴다' \
           '리뷰 원장이 없으면(리뷰 전) 손으로 쓴다' '첫 라운드가 기준선으로 받는다' \
           '리뷰가 닫혔으면 `## 결정 기록` 절 끝(마지막 계수 줄 아래)에 손으로 쓴다' '다음 재리뷰가 그 줄을 기록으로 읽는다'; do
  assert_contains "$(step 4 | grep -F -- '- 기록:')" "$lit" "걸음 4: 사용자 결정 원문의 세 갈래(열린 리뷰 · 원장 없음 · 닫힌 리뷰) — $lit"
done
for lit in '(재리뷰를 시작한 뒤에 쓴 줄은 다시 묻는다)' '끝맺음을 건너뛰어 계수 줄이 없거나 계수 줄에 표지가 없는' '옛 원장이면' '재리뷰가 그 줄을 한 번 묻는다' '「고친 대로 둠」으로 닫는다'; do
  assert_contains "$(step 4 | grep -F -- '- 기록:')" "$lit" "걸음 4: 닫힌 리뷰 갈래의 단서 — 끝맺음을 건너뛰었거나 옛 원장이면 한 번 묻는다 — $lit"
done
# 작업 표의 단계 칸은 자유 글이다 — 끝난 일은 상태 보기가 끝으로 세는 낱말(conductor_state.WORK_DONE)로 적거나 줄을 지운다(통합 리뷰 지적)
DONE_RULE='끝난 일은 단계 칸에 「끝」 으로 적거나 그 줄을 지운다(`ledger drop`) — 상태 보기는 단계가 '
assert_contains "$(step 1)" "$DONE_RULE" "걸음 1: 끝난 작업 줄의 단계 낱말"
DONE_WORDS="$(PYTHONDONTWRITEBYTECODE=1 python3 -I -c 'import sys
sys.path.insert(0, sys.argv[1])
import conductor_state as cs
print("\n".join(cs.WORK_DONE))' "$ROOT/plugins/spec-distill/scripts")"
[ -n "$DONE_WORDS" ] && ok "conductor_state.WORK_DONE 를 읽었다" || no "conductor_state.WORK_DONE 이 없다"
DONE_LISTED="$(step 1 | PYTHONIOENCODING=utf-8 python3 -I -c 'import re, sys
t = sys.stdin.read()
s = t.find(sys.argv[1])
e = t.find(" 인 줄만 끝으로 세고", s)
seg = t[s + len(sys.argv[1]):e] if s >= 0 and e > s else ""
print("\n".join(sorted(re.findall("「([^」]+)」", seg))))' "$DONE_RULE")"
assert_eq "$DONE_LISTED" "$(printf '%s\n' "$DONE_WORDS" | LC_ALL=C sort | sed '/^$/d' | python3 -I -c 'import sys; print("\n".join(sorted(l.strip() for l in sys.stdin if l.strip())))')" "걸음 1: 끝으로 세는 낱말 목록이 conductor_state.WORK_DONE 과 같다(등호 — 더하거나 빼면 RED)"
for lit in '담당 agent 가 돌아오면(거두거나 내리면)' '그 줄의 담당 칸을 「없음」 으로 바꾼다' '상태 보기는 담당으로 돌고 있는 수를 센다'; do once 1 "$lit"; done
for n in 1 3 4; do assert_contains "$(step "$n" | grep -F -- '- 기계 상태:')" '`## 작업`' "걸음 ${n}: 기계 상태 칸에 작업 표"; done
# 음의 락 — 동시에 돌리는 일의 개수를 수량 상한에 묶는 문장(리더 수리 1 리뷰 넘김 · 수리 2). 「권장(기본값) · 사용자가 늘림」 은 허용.
cap_hits() {  # cap_hits <글> — 상한 문장을 한 줄씩(명시 부정 「상한이 아니다」 류는 뺀 뒤 잰다)
  PYTHONIOENCODING=utf-8 python3 -I -c 'import re, sys
SUBJ = re.compile(r"동시|병렬|한꺼번에|한 번에|큰 작업|돌리는 (작업|일)|agent 수|agent 를 [^.]{0,12}개|concurren|parallel", re.I)
QUANT = re.compile(r"[0-9]|하나|둘|셋|넷|다섯|여섯|일곱|여덟|아홉|한 ?개|두 ?개|세 ?개|네 ?개")
LIMIT = re.compile(r"까지만|까지 만|이하|미만|초과|넘지|넘기지|넘으면|넘는|넘게|넘을|넘어|넘기면|최대|상한|한도|제한|"
                   r"(하나|[0-9]+|한|두|세|네|둘|셋|넷|다섯) ?개?만|이상[^.]{0,10}(금지|않)|at most|no more than|max|limit|cap\b", re.I)
NEG = re.compile(r"머지는 이 로드맵의 PR 가운데 한 번에 하나만 한다|상한(이|은|을|도) ?(아니|없|두지 않)[가-힣]*|한도(가|는) ?(아니|없)[가-힣]*|is not a (cap|limit)|not a (cap|limit)", re.I)
W = 40  # 주어 앞뒤 이 글자 안에서만 수량 · 상한을 본다(같은 문장의 다른 상한 — 예: 리뷰 라운드 상한 — 과 엮지 않게)
for sent in re.split(r"(?<=[.。!?])\s+|\n", sys.argv[1]):
    probe = NEG.sub("", sent)
    for m in SUBJ.finditer(probe):
        win = probe[max(0, m.start() - W):m.end() + W]
        if QUANT.search(win) and LIMIT.search(win):
            print(sent.strip()[:160])
            break' "$1"
}
SKILL_MD="$ROOT/plugins/spec-distill/skills/epic-conductor/SKILL.md"
assert_eq "$(cap_hits "$(cd_all)")" "" "conducting.md: 동시 개수를 수량 상한에 묶는 문장이 없다"
for f in "$ROOT/plugins/spec-distill/references/conductor-dispatch.md" "$SKILL_MD"; do
  assert_eq "$(cap_hits "$(cat "$f")")" "" "$(basename "$f"): 동시 개수를 수량 상한에 묶는 문장이 없다"
done
for lit in '동시에 셋까지만 돌린다.' '병렬 agent 는 최대 3개다.' '큰 작업을 3개 넘게 돌리지 않는다.' '동시 개수 상한은 3 이다.' \
           'Run at most 3 parallel agents.' '돌리는 큰 작업은 네 개 이하로 둔다.' '병렬 agent 는 3개로 제한한다.' \
           '동시에 셋만 돌린다.' '큰 작업이 3개를 넘기면 안 된다.' '동시에 넷 이상은 금지다.' '동시에 두 개만 돌린다.' '한 번에 하나만 보낸다.'; do
  [ -n "$(cap_hits "$lit")" ] && ok "양성 대조: 「${lit}」 를 잡는다" || no "양성 대조: 「${lit}」 를 못 잡는다"
done
for lit in "$PAR_SAMPLE" '권장 수는 기본 3 이고 상한이 아니다 — 사용자가 늘린다.' '좁은 재리뷰는 PR 하나에 두 번까지다.' \
           '머지는 이 로드맵의 PR 가운데 한 번에 하나만 한다 — 한 PR 이 머지됨이 되면 다음 PR 로 간다.'; do
  assert_eq "$(cap_hits "$lit")" "" "양성 짝: 권장(기본값) · 사용자가 늘림 문장은 허용 — 「${lit:0:40}…」"
done
assert_not_contains "$LOOP" '### /compact 시점' "지휘 순환: 「/compact 시점」 절이 없다"
assert_not_contains "$LOOP" '/compact' "지휘 순환: 압축을 권하는 말이 없다(같은 \$LOOP 의 양성 짝: 아래 끊고 잇기의 \`/clear\` 두 줄 단언)"
assert_contains "$(cat "$(cd_files all | head -1)")" '압축이나 비우기 뒤에는 읽은 것으로 치지 않는다' "지휘 차례: 압축 · 비우기 뒤 회복 규칙은 남는다(AC7)"
RESUME="$(printf '%s\n' "$LOOP" | awk '$0=="### 끊고 잇기"{f=1;next} f&&/^### /{exit} f')"
assert_not_contains "$RESUME" '/compact' "끊고 잇기: \`/compact\` 를 권하지 않는다(양성 짝: 아래 \`/clear\` 두 줄)"
assert_contains "$RESUME" '`/clear` 와 `/spec-distill:epic-conductor <로드맵>`' "끊고 잇기: 두 줄은 \`/clear\` 와 리더 한 줄"
assert_not_contains "$RESUME" '#### 이어서 해야 할 때 — 압축' "끊고 잇기: 압축 길 절이 없다"
# 끊고 잇기(설계 §3.1 · §3.3 · §3.4) — 비우기는 사용자만 · 다섯 자리 밖에서는 두 줄 없음 · 기다리는 것을 말함 · 지난 시간 보기가 먼저
assert_not_contains "$RESUME" '압축은 사용자만 한다' "끊고 잇기: 리더가 압축을 권할 수 있다고 읽히는 「· 압축은 사용자만」 이 없다(양성 짝: 아래 「비우기는 사용자만 한다」)"
for lit in '비우기는 사용자만 한다 — 리더는 자리를 알리고 권할 뿐이다.' '이 다섯 자리 밖에서는 두 줄을 주지 않는다.' '담당자나 돌고 있는 일을 기다리는 중이면 무엇을 기다리는지를 말한다.' '표지 다시 잡기보다 먼저'; do
  assert_contains "$RESUME" "$lit" "끊고 잇기: 「${lit}」"
done
assert_contains "$(cat "$CD")" '표지 다시 잡기보다 먼저' "차례: 돌아온 첫 턴은 지난 시간 보기가 표지 다시 잡기보다 먼저"
cut_order() {  # cut_order <글> — 자리 글 쓰기 → 표지 풀기 → `/clear` 의 첫 자리가 이 차례면 yes
  PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = sys.argv[1]
ix = [t.find(k) for k in ("conductor_note.py write", "ledger release", "/clear")]
print("yes" if min(ix) >= 0 and ix == sorted(ix) else "no")' "$1"
}
assert_eq "$(cut_order "$RESUME")" "yes" "끊고 잇기: 자리 글 쓰기 → 표지 풀기 → 두 줄(\`/clear\`) 차례"
assert_eq "$(cut_order '`/clear` 를 준다. ledger release 로 푼다. conductor_note.py write 로 쓴다.')" "no" "양성 대조: 두 줄을 먼저 주면 no"
assert_eq "$(cut_order 'conductor_note.py write 로 쓴다. ledger release 로 푼다. `/clear` 를 준다.')" "yes" "양성 짝: 쓰기 → 풀기 → 두 줄이면 yes"
RESUME_LINE="$(awk '$0=="### 걸음에 달리지 않은 지시서"{f=1;next} f&&/^#/{exit} f' "$CD" | grep -F 'conducting-resume.md' || true)"
assert_eq "$(printf '%s' "$RESUME_LINE" | grep -c . || true)" "1" "차례: 끊고 잇기 지시서 줄이 하나"
for lit in '계획 담당자를 보낸 직후' '구현 담당자를 보낸 직후' '머지 준비 담당자를 보낸 직후' '걸음 6 을 마친 직후' '돌아온 첫 턴'; do
  assert_contains "$RESUME_LINE" "$lit" "차례: 끊고 잇기 줄이 끊기 좋은 자리 「${lit}」 를 든다"
done
assert_eq "${RESUME_LINE##* — }" '`<SD>/references/conducting-resume.md`' "차례: 끊고 잇기 줄의 마지막 ' — ' 뒤가 지시서 경로다"
assert_eq "$(cd_resume_file | sed 's#.*/plugins/spec-distill/##')" "references/conducting-resume.md" "차례 파서(files --kind extra)가 끊고 잇기 지시서 경로를 낸다"
ALERT="$(printf '%s\n' "$LOOP" | awk '$0=="### 알림"{f=1;next} f&&/^### /{exit} f')"
assert_contains "$ALERT" '멈췄을 때와 모두 끝났거나 더 갈 일이 없을 때만' "알림: 두 경우만"
# 순서: 옮겨 간 뒤 root= 확인이 spec-review 부르기보다 먼저(같은 문장 안)
order="$(PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = sys.argv[1]
a, b = t.find("`pwd` 와 `git rev-parse --show-toplevel` 이 그 worktree 인지 보고"), t.find("확인한 뒤 리뷰한다")
print("yes" if 0 <= a < b else "no")' "$(step 3)")"
assert_eq "$order" "yes" "걸음 3: 위치 확인 → root= 확인 → 리뷰 순서"
# 순서(리더 수리 1 — R34 재결정): 승인이면 미커밋 확인 → 승인 줄 기록 · 커밋 → 기계 상태 저장 → 같은 턴에 계획 agent.
# 그 문장(「승인이면 이 세션은」 부터 「계획 agent 를 보낸다」 까지) 안에서 턴을 끝내거나 두 줄을 주지 않는다.
approve_order() {  # approve_order <글> — 규칙대로면 yes
  PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = sys.argv[1]
s = t.find("승인이면 이 세션은 writing-plans 를 따르지 않고")
e = t.find("계획 agent 를 보낸다", s)
if s < 0 or e < 0:
    print("no"); sys.exit()
seg = t[s:e]
ks = ["미커밋 확인", "ledger record --spec <설계문서> --approval", "worktree 에서 커밋", "기계 상태 저장", "같은 턴에"]
ix = [seg.find(k) for k in ks]
stop = "턴을 끝" in seg or "`/compact` 와" in seg
print("yes" if min(ix) >= 0 and ix == sorted(ix) and not stop else "no")' "$1"
}
seat_order() {  # seat_order <글> — 「하위 agent 의 자리」 안에서 놓기 → 돌아오면 바꿔 적기 순서면 yes
  PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = sys.argv[1]
s = t.find("하위 agent 의 자리(")
a, b = t.find("switch --detach", s), t.find("돌아오면 agent 가 쓴 worktree", s)
print("yes" if 0 <= s < a < b else "no")' "$1"
}
assert_eq "$(seat_order "$(step 3)")" "yes" "걸음 3: 격리 agent 를 보내기 전에 에픽 worktree 가 브랜치를 놓고, 돌아오면 자원을 바꿔 적는다"
assert_eq "$(seat_order '하위 agent 의 자리(x): 돌아오면 agent 가 쓴 worktree 로. 그다음 switch --detach.')" "no" "양성 대조: 놓기가 돌아온 뒤면 no"
assert_eq "$(approve_order "$(step 3)")" "yes" "걸음 3: 승인이면 기록 · 커밋 · 저장 뒤 같은 턴에 계획 agent 를 보낸다"
OLD_STOP='승인이면 이 세션은 writing-plans 를 따르지 않고 — 미커밋 확인 → ledger record --spec <설계문서> --approval → worktree 에서 커밋 → 기계 상태 저장 → 두 줄(`/compact` 와 `/spec-distill:epic-conductor <로드맵>`) → 거기서 턴을 끝내고 다음에 같은 턴에 계획 agent 를 보낸다.'
assert_eq "$(approve_order "$OLD_STOP")" "no" "양성 대조: 승인 문장 안에서 두 줄을 주고 턴을 끝내면 no"
NO_SAVE='승인이면 이 세션은 writing-plans 를 따르지 않고 — 미커밋 확인 → ledger record --spec <설계문서> --approval → worktree 에서 커밋 → 같은 턴에 계획 agent 를 보낸다.'
assert_eq "$(approve_order "$NO_SAVE")" "no" "양성 대조: 기계 상태 저장이 빠지면 no"
EARLY='승인이면 이 세션은 writing-plans 를 따르지 않고 — 같은 턴에 → 미커밋 확인 → ledger record --spec <설계문서> --approval → worktree 에서 커밋 → 기계 상태 저장 → 계획 agent 를 보낸다.'
assert_eq "$(approve_order "$EARLY")" "no" "양성 대조: 기록 전에 보내면 no"
GOOD='승인이면 이 세션은 writing-plans 를 따르지 않고 — 미커밋 확인 → ledger record --spec <설계문서> --approval → worktree 에서 커밋 → 기계 상태 저장 → 같은 턴에 계획 agent 를 보낸다.'
assert_eq "$(approve_order "$GOOD")" "yes" "양성 짝: 규칙대로 쓴 문장은 yes"
assert_not_contains "$(step 3)" '계획 agent 를 보내고 기록을 커밋하고' "걸음 3: 계획 agent 를 먼저 보내던 옛 문장이 없다"
# Ruling R42: 계획 agent 는 같은 에픽 · 일로 살아 있는 agent 가 없을 때만 보낸다(두 writer 금지)
GUARD_RE='live-agent --roadmap <로드맵> --epic <에픽> --work 계획` 이 1'
assert_contains "$(step 1)" "$GUARD_RE" "걸음 1: 계획 agent 보내기 앞에 live-agent 확인"
assert_contains "$(step 3)" "$GUARD_RE" "걸음 3: 보내기 앞에 live-agent 확인"
HAND="$(awk '$0=="## 손으로 따르는 절차"{f=1;next} f' "$(cd_manual_file)" | grep -E '^3\. \*\*흐름과 설계')"
assert_contains "$HAND" "$GUARD_RE" "손 절차 3: 보내기 앞에 live-agent 확인"
assert_contains "$HAND" '--section "살아 있는 agent"' "손 절차 3: 보낸 뒤 살아 있는 agent 에 적는다"
assert_contains "$(step 3)" '--section "살아 있는 agent"' "걸음 3: 보낸 뒤 살아 있는 agent 에 적는다"
assert_contains "$(step 1)" '「spec 승인됨(…) · 계획 없음」' "걸음 1: 승인됐고 계획이 없는 에픽에 계획 agent 를 보낸다"
assert_not_contains "$(step 3)" '압축을 권하고' "걸음 3: 보낸 뒤 압축을 권하지 않는다"
assert_not_contains "$(step 3)" '압축 길' "걸음 3: 지시서의 압축 길을 가리키지 않는다(양성 짝: 아래 비우기 문장)"
AFTERSEND=('보낸 뒤는 끊기 좋은 자리다' '준비된 다음 에픽이 없으면' '`<SD>/references/conducting-resume.md` 대로 비우기를 권하고' '아니면 같은 턴에 다음 에픽의 설계로 간다')
assert_eq "$(chain "$(step 3)" "${AFTERSEND[@]}")" "yes" "걸음 3: 보낸 뒤 준비된 다음 에픽이 없으면 비우기를 권하고 있으면 같은 턴에 다음 설계로(설계 §3.3 · 사용자 2026-11-29)"
for k in "${AFTERSEND[@]}"; do once 3 "$k"; done
assert_eq "$(chain '보낸 뒤는 끊기 좋은 자리다 — 아니면 같은 턴에 다음 에픽의 설계로 간다, 준비된 다음 에픽이 없으면 `<SD>/references/conducting-resume.md` 대로 비우기를 권하고' "${AFTERSEND[@]}")" "no" "양성 대조: 두 갈래를 맞바꾸면 no"
assert_contains "$(step 3)" '끊기 좋은 자리에서는 이 터미널의 `/clear` 와 리더를 부르는 한 줄을' "걸음 3: 끊기 좋은 자리에서 주는 줄은 이 터미널의 \`/clear\` 와 리더 한 줄(설계 §3.3)"
assert_not_contains "$(step 3)" '`/compact` 뒤 이어 갈 줄만 준다' "걸음 3: \`/compact\` 만 주던 옛 구절이 없다(양성 짝: 바로 위 \`/clear\` 줄)"
for lit in '지우기 전에' '바탕을 기본 브랜치로 바꾼다'; do once 5 "$lit"; done
assert_contains "$(mp_first)" '`<SD>/references/conducting-step-6.md` 의 충돌 처리' "머지 준비 틀 「맡는 일 — 처음」: 충돌 처리는 걸음 6 지시서를 가리킨다"
assert_contains "$(step 6)" '--section "쌓인 기록" --where' "걸음 6: PR 본문에 실은 쌓인 기록을 뺀다"
for lit in '설계문서 없이 산출물만 내는 에픽이면' '같은 절(지휘 기록 · 판정 · 구현 대조)' '그 산출물 파일에 둔다'; do
  assert_eq "$(printf '%s\n' "$LOOP" | grep -oF -- "$lit" | wc -l | tr -d ' ')" "1" "지휘 순환: 설계문서 없는 에픽의 기록 자리 — $lit"
done
for lit in '브랜치나 worktree 가 이미 있으면' '새로 만들지 않고 그것을 쓴다'; do once 3 "$lit"; done
assert_eq "$(step 7 | grep -cF -- '끝에서 끝으로 걸어 본 결과' || true)" "1" "걸음 7: 기록 칸의 결과 문구"
assert_not_contains "$ALERT" '보고 있' "알림: 사용자가 보고 있을 때의 동작을 단정하지 않는다(실측 없음)"
[ -n "$(printf '%s\n' '사용자가 보고 있으면 보내지 않는다' | grep -F '보고 있' || true)" ] && ok "양성 대조: 「보고 있」 를 잡는다" || no "양성 대조: 「보고 있」 를 못 잡는다"
# 부재 — 다른 세션을 열게 하는 말 · 옛 미리 받은 답 · 플러그인 루트 토큰
forbid() { printf '%s\n' "$1" | sed -e 's/다른 세션을 열라는 줄을 주지 않는다//g' -e 's/세션을 새로 열지 않고//g' | grep -nE '세션을 (새로 )?열어|/new 로|새 세션에서|Push 후 PR|계획 검토는 기다리지 않' || true; }
assert_eq "$(forbid "$LOOP")" "" "지휘 순환: 세션을 새로 열게 하는 말 · 옛 미리 받은 답이 없다"
for lit in '새 세션에서 이어 간다' '에픽마다 세션을 새로 열어' 'Push 후 PR 을 고른다'; do
  [ -n "$(forbid "$lit")" ] && ok "양성 대조: 「${lit}」 를 잡는다" || no "양성 대조: 「${lit}」 를 못 잡는다"
done
assert_not_contains "$LOOP" 'CLAUDE_PLUGIN_ROOT' "지휘 순환: 플러그인 루트 토큰 없음(<SD>)"
# 지휘 순환이 부르는 `ledger <명령>` 이름은 모두 conductor_ledger.COMMANDS 의 키다(Ruling R15)
LEDGER_KEYS="$(PYTHONDONTWRITEBYTECODE=1 python3 -I -c 'import sys
sys.path.insert(0, sys.argv[1])
import conductor_ledger
print("\n".join(sorted(conductor_ledger.COMMANDS)))' "$ROOT/plugins/spec-distill/scripts")"
unknown_ledger_cmds() {  # unknown_ledger_cmds <본문> — COMMANDS 에 없는 `ledger <명령>` 을 한 줄씩
  printf '%s\n' "$1" | grep -oE '(conductor_)?ledger(\.py)? [a-z][a-z_-]*' | sed -E 's/^(conductor_)?ledger(\.py)? //' | sort -u \
    | while IFS= read -r c; do printf '%s\n' "$LEDGER_KEYS" | grep -qxF -- "$c" || printf '%s\n' "$c"; done
}
WHOLE="$(cd_all)"
assert_eq "$(unknown_ledger_cmds "$WHOLE")" "" "conducting.md 전체의 ledger 명령 이름은 모두 COMMANDS 의 키다"
DISP="$(cat "$ROOT/plugins/spec-distill/references/conductor-dispatch.md")"
assert_eq "$(unknown_ledger_cmds "$DISP")" "" "conductor-dispatch.md 의 ledger 명령 이름도 모두 COMMANDS 의 키다"
for t in "$WHOLE" "$DISP"; do
  assert_contains "$(printf '%s\n' "$t" | grep -oE '(conductor_)?ledger(\.py)? [a-z][a-z_-]*' | sort -u)" "resource-dir" "추출이 resource-dir 줄을 본다"
done
assert_contains "$LEDGER_KEYS" "resource-dir" "COMMANDS 에 resource-dir 이 있다"
assert_contains "$(printf '%s\n' "$WHOLE" | grep -oE '(conductor_)?ledger(\.py)? [a-z][a-z_-]*' | sort -u)" "conductor_ledger.py worktree-path" "추출이 worktree-path 줄을 본다"
mutated="$(printf '%s\n' "$WHOLE" | sed 's/conductor_ledger.py worktree-path/conductor_ledger.py nosuch-cmd/')"
assert_eq "$(unknown_ledger_cmds "$mutated")" "nosuch-cmd" "변이: worktree-path 이름을 바꾸면 잡는다"
assert_contains "$LEDGER_KEYS" "claim" "COMMANDS 키를 읽었다"
assert_eq "$(unknown_ledger_cmds 'ledger nosuchcmd')" "nosuchcmd" "양성 대조: 없는 ledger 명령을 잡는다"
for lit in '돌고 있는 담당자의 원천은 둘이다' '하니스 agent 목록과 hc 의 내 자식(`hc ls` 에서 `parent` 가 내 주소인 것)' '끝난 세션은 스스로 닫히지 않고 「살아 있음 · 끝남」 으로 남는다'; do once 1 "$lit"; done
once 1 '내 자식인데 표에 없는 터미널은 무엇인지 보고 닫거나 표에 올린다'
SENT_NEXT='머지 앞 리뷰에 매인 줄(qg 담당자 · 돌려보낸 구현 담당자)은 다시 보내지 않고 `qg_review_state.py next` 의 할 일대로 한다.'
SENT_OTHER='맞추기가 「다른 터미널의 리더가 띄운 담당자」 로 낸 줄의 담당자도 살아 있는 담당자로 넘긴다.'
once 1 "$SENT_NEXT"
once 1 "$SENT_OTHER"
assert_eq "$(cd_resume_file | xargs cat | grep -oF -- "$SENT_NEXT" | wc -l | tr -d ' ')" "1" "끊고 잇기: 비운 뒤 견줄 줄 문장 끝에 「머지 앞 리뷰에 매인 줄은 next 의 할 일대로」 가 한 번"
for lit in 'hc 가 있으면 계획 · 구현 담당자는 따로' '따로 띄운 세션으로 보낸다 — `conductor-dispatch.md` 의 `## 세션 담당자`'; do once 3 "$lit"; done
REAP=('결과 파일을 읽는다' '지금 걸음 4 의 처리(판정 · 수용 기준 보고 거두기)를 그 파일로 한다' '사용자 말 파일을 읽고' '아직 옮기지 않은 글을 결정 줄로 옮긴다' '세션을 닫는다(`hc kill` → `hc rm`)' '표에서 그 줄을 뺀다' '내가 띄운 살아 있는 터미널 가운데' '표에 없는 것이 0 인지 본다')
assert_eq "$(chain "$(step 4)" "${REAP[@]}")" "yes" "걸음 4: 세션 담당자 거두기 차례(결과 파일 → 사용자 말 파일 → 닫기 → 표에서 빼기 → 남은 터미널 0)"
for k in "${REAP[@]}"; do once 4 "$k"; done
assert_eq "$(chain '결과 파일을 읽는다 → 지금 걸음 4 의 처리(판정 · 수용 기준 보고 거두기)를 그 파일로 한다 → 세션을 닫는다(`hc kill` → `hc rm`) → 사용자 말 파일을 읽고 아직 옮기지 않은 글을 결정 줄로 옮긴다 → 표에서 그 줄을 뺀다 → 내가 띄운 살아 있는 터미널 가운데 표에 없는 것이 0 인지 본다' "${REAP[@]}")" "no" "양성 대조: 사용자 말 파일을 닫은 뒤에 읽으면 no"
for lit in '띄운 직후의 기다리기(`hc wait`)' '첫 턴이 시작되기 전에 `idle` 로' '끝으로 읽지 않는다'; do once 4 "$lit"; done
once 4 '남의 세션은 건드리지 않는다 — `parent` 가 내 주소인 것만 닫는다'
once 4 'hc wait --children any --timeout <초>'
once 4 '질문 창에서 사용자 답을 받은 직후에도 한 번 본다'
for lit in '같은 걸음에서 담당자가 두 번 이어 막히면' '세 번째로 보내지 않고 사용자에게 간다'; do once 4 "$lit"; done
once 4 '「담당자 세션에서 들음 · <세션 이름>」'
once 4 '승인 줄로는 적지 않는다'
once 4 '리더는 담당자의 질문 창 · 권한 창에 답하지 않고 어느 세션이 무엇을 묻고 있는지 사용자에게 알린다'
once 4 '권한 물음으로 거듭 멈추면 사용자에게 알리고 그 일을 하위 agent 길로 돌릴지 묻는다'
for lit in '답과 방향 고침 · 받은 고침 확인 · 「중간」 알림은' '`conductor-dispatch.md` 의 `### 리더 쪽` 을 따른다'; do once 4 "$lit"; done
once 5 '목록을 보인다 — 그 가운데 리더가 쓰지 않은 고침이 있으면 머지하지 않고 사용자에게 알린다'
once 5 'team 형식이면 표시 없는 `conductor_branch.py confirm` 이 낸 출력(「이 기계가 쓴 것으로 적힌 고침」 목록 줄과 「확인할 끝」 이 한 출력에 나온다)의 '
once 5 '사용자가 머지를 정하면 그 출력의 「확인할 끝」 으로 `conductor_branch.py confirm --confirmed <확인할 끝>` 을 불러 확인한 끝을 기록한다 — 1 로 끝나면 끝이 옮겨진 것이니 새로 낸 목록을 다시 보이고 묻는다. 그 전에는 `sync` 가 그 목록을 접지 않는다.'
assert_not_contains "$(step 5)" '`conductor_status.py show` 가 내는 「이 기계가 쓴 것으로 적힌 고침」 목록' "걸음 5: 접기 전에 싣는 목록은 끝을 찍지 않는 show 의 것이 아니다"
once 7 '표지를 풀기 전에 내가 띄운 살아 있는 터미널이 0 인지 본다'
# ── R9 Task 11 — 다시 들어오기 · 머지 관문 · team 형식이 리뷰 상태 스크립트를 부른다(설계 §3 · §4 · §5 · §9 · AC1 · AC6 · AC8 · AC9 · AC10 · AC20 · AC23)
QRS="$ROOT/plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
TEAMS="$(awk '$0=="## team 형식 로드맵"{f=1;next} f&&/^## /{exit} f' "$(cd_team_file)")"
MANS="$(awk '$0=="## 손으로 따르는 절차"{f=1;next} f' "$(cd_manual_file)")"
mstep() { printf '%s\n' "$MANS" | awk -v n="$1" 'index($0, n ". ")==1{f=1;print;next} f&&/^[1-9]\. /{exit} f'; }
tbul() { printf '%s\n' "$TEAMS" | awk -v h="$1" 'index($0, h)==1'; }
TQB="$(tbul '- **검수 걸음의 qg.**')"; TPR="$(tbul '- **PR 전 확인.**')"; M8B="$(mstep 8 | grep -F -- '- **머지 앞 qg 리뷰.**')"
[ -n "$TQB" ] && [ -n "$TPR" ] && [ -n "$M8B" ] && [ -n "$(mstep 1)" ] && ok "R9: team 절 · 손 절차의 불릿을 읽었다" || no "R9: team 절 · 손 절차의 불릿이 비었다 — 아래 단언이 공허하다"
onein() { assert_eq "$(printf '%s\n' "$2" | grep -oF -- "$3" | wc -l | tr -d ' ')" "1" "${1}: 「${3}」 정확히 한 번"; }
# 인용한 이름이 스크립트에 실재한다 — 명령 · 글 짓기 종류 · 답 적기 종류 · 표시 값 · 처리 머리(재도출: 스크립트에서 읽는다)
SNAMES="$(PYTHONDONTWRITEBYTECODE=1 python3 -I -c 'import sys
sys.path.insert(0, sys.argv[1])
import qg_review_state as S
print("cmd", "|".join(S.COMMANDS)); print("kind", "|".join(S.RENDER_KINDS)); print("item", "|".join(sorted(S.ITEM_FIELDS)))
print("head", S.HANDLING_HEAD)' "$ROOT/plugins/spec-distill/scripts")"
[ -n "$SNAMES" ] && ok "R9: qg_review_state 의 이름들을 읽었다" || no "R9: qg_review_state 의 이름들을 읽지 못했다"
unknown_state_names() {  # unknown_state_names <글> — 스크립트에 없는 명령 · 종류를 한 줄씩
  PYTHONIOENCODING=utf-8 python3 -I -c 'import re, sys
names = dict(l.split(" ", 1) for l in sys.argv[2].splitlines() if " " in l)
cmds, kinds = names["cmd"].split("|"), names["kind"].split("|")
items = names["item"].split("|")
t = sys.argv[1]
seen = 0
for m in re.finditer(r"qg_review_state\.py`? ([a-z][a-z-]*)", t):
    seen += 1
    if m.group(1) not in cmds: print("cmd:" + m.group(1))
for m in re.finditer(r"render --kind ([a-z][a-z-]*)", t):
    if m.group(1) not in kinds: print("kind:" + m.group(1))
for m in re.finditer(r"`record` 의 `([a-z_]+)`", t):
    if m.group(1) not in items: print("item:" + m.group(1))
if seen == 0: print("none")' "$1" "$SNAMES"
}
assert_eq "$(unknown_state_names "$WHOLE")" "" "R9: conducting.md 가 인용한 qg_review_state 명령 · 종류 · 표시는 스크립트에 있다"
assert_eq "$(unknown_state_names '`python3 "<SD>"/scripts/qg_review_state.py nosuch` 를 부른다')" "cmd:nosuch" "양성 대조: 없는 명령을 잡는다"
assert_eq "$(unknown_state_names 'qg_review_state.py render --kind nosuch-kind · `record` 의 `nosuch_item`')" "$(printf 'kind:nosuch-kind\nitem:nosuch_item')" "양성 대조: 없는 종류 · 답 적기를 잡는다"
assert_eq "$(unknown_state_names '스크립트 이름이 없는 글')" "none" "양성 대조: 인용이 하나도 없으면 공허하지 않게 none"
assert_eq "$(grep -cxF -- '## 머지 앞 리뷰 상태' "$QRS")" "1" "R9: 가리키는 qg-review.md 의 \`## 머지 앞 리뷰 상태\` 절이 실재한다"
# step1-calls-next — 다시 들어오면 머지 앞 리뷰가 있는 PR 마다 next 를 부르고, 살아 있는 이름은 걸음 1 의 원천으로 센다(AC8 · §4)
NEXT_CALL='`python3 "<SD>"/scripts/qg_review_state.py next` 를 부르고 그 할 일대로 한다'
once 1 "$NEXT_CALL"
for lit in '살아 있는 담당자(그 PR 의 qg 담당자와 돌려보낸 구현 담당자 가운데 아직 끝나지 않은 것)' '위 「원천」 · 「세션 담당자의 원천」 으로 센다'; do once 1 "$lit"; done
onein "손 절차 1" "$(mstep 1)" "$NEXT_CALL"
for lit in '살아 있는 담당자(그 PR 의 qg 담당자와 돌려보낸 구현 담당자 가운데 아직 끝나지 않은 것)' '지휘 순환 걸음 1 의 「원천」 · 「세션 담당자의 원천」 으로 센다'; do onein "손 절차 1" "$(mstep 1)" "$lit"; done
s1_order="$(PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = sys.argv[1]
a, b, c = t.find("\n  - 원천:"), t.find("\n  - 세션 담당자의 원천:"), t.find(sys.argv[2])
print("yes" if 0 <= a < b < c else "no")' "$(step 1)" "$NEXT_CALL")"
assert_eq "$s1_order" "yes" "걸음 1: next 를 부르는 불릿은 「원천」 · 「세션 담당자의 원천」 불릿 뒤(「위」 가 가리키는 자리)"
assert_contains "$(step 1)" '`<SD>/skills/epic-conductor/references/qg-review.md` 의 `## 머지 앞 리뷰 상태`' "걸음 1: next 의 꼴과 표는 qg-review.md 의 머지 앞 리뷰 상태 절"
# step5-gate — 스위트 대조 앞에서 gate, rc 0 일 때만 머지 준비, 그 밖이면 next(AC6 · §3) — 옛 형식(걸음 5 · 손 절차 8) · team 형식(PR 전 확인)
GATE_GO='qg_review_state.py gate` 를 부르고 rc 0 일 때만 머지 준비로 간다 — 그 밖이면 `next` 를 부르고 걸린 까닭의 할 일을 한다'
once 5 "에픽 PR 이면 스위트 대조 앞에서 \`python3 \"<SD>\"/scripts/${GATE_GO}"
onein "손 절차 8 머지 앞 qg 리뷰" "$M8B" "$GATE_GO"
onein "team PR 전 확인" "$TPR" "$GATE_GO"
gate_rc1() {  # gate_rc1 <글> — 관문 문장 가운데 닫힘 하나(rc 1)만 적어 다른 rc 가 지나가게 하는 문장을 한 줄씩
  PYTHONIOENCODING=utf-8 python3 -I -c 'import re, sys
ONE = re.compile(r"(rc|종료 코드)\s*(가\s*|이\s*)?1\s*(\(|이면|일 때|이 나오면|로 끝나면)|관문(\(`gate`\))?이 닫히면|닫힘이면")
for sent in re.split(r"(?<=[.。])\s+|\n", sys.argv[1]):
    if ("`gate`" in sent or "qg_review_state.py gate" in sent) and ONE.search(sent):
        print(sent.strip()[:160])' "$1"
}
for w in "걸음 5:$(step 5)" "손 절차 8:$(mstep 8)" "team 절:$TEAMS"; do
  assert_eq "$(gate_rc1 "${w#*:}")" "" "${w%%:*}: 관문의 닫힘 하나만 적어 다른 rc 가 지나가는 문장이 없다(양성 짝: rc 0 일 때만)"
done
for lit in '`gate` 를 부르고 rc 1 이면 `next` 로 돌아간다.' '관문(`gate`)이 종료 코드 1(닫힘)이면 머지하지 않는다.' '관문(`gate`)이 닫히면 `next` 를 부른다.' '`gate` 가 rc 가 1 로 끝나면 멈춘다.'; do
  [ -n "$(gate_rc1 "$lit")" ] && ok "양성 대조: 「${lit}」 를 잡는다" || no "양성 대조: 「${lit}」 를 못 잡는다"
done
assert_eq "$(gate_rc1 "$GATE_GO")" "" "양성 짝: rc 0 일 때만 문장은 허용"
assert_eq "$(gate_rc1 '종료 코드 1(새 실패)이면 고친다.')" "" "양성 짝: 관문이 아닌 문장의 종료 코드 1 은 보지 않는다"
for w in "걸음 5:$(step 5)" "손 절차 8:$(mstep 8)"; do
  assert_not_contains "${w#*:}" '고쳐졌거나 사용자가 남기기로 한 뒤에 스위트 대조로 간다' "${w%%:*}: 관문의 조건을 다시 적던 옛 문장이 없다(양성 짝: gate)"
done
assert_not_contains "$WHOLE" '`- 답:` 줄' "conducting.md: 기록 파일의 \`- 답:\` 줄을 읽으라는 문장이 없다(AC1)"
# lock-users-qg — 공유 스위트 잠금을 쓰는 쪽에 qg 를 더한다(R7 이 넘긴 한 줄 · D47 · D58)
once 1 '공유 스위트 잠금(리더의 스위트 대조 · 하위 agent 의 전체 스위트 · qg 가 같이 쓰는 잠금)'
assert_not_contains "$(step 1)" '리더의 스위트 대조와 하위 agent 의 전체 스위트가 같이 쓰는 잠금' "걸음 1: 쓰는 쪽을 둘로 적던 옛 잠금 문장이 없다(양성 짝: 셋)"
# team-review-qg — 검수 걸음의 qg 는 같은 스크립트 · 대상 <과제>-plan<n> · 펜스는 표시(AC1 · AC20 · AC23 · §9)
for lit in '같은 스크립트(`qg_review_state.py`)와 상태 파일을 쓴다 — 대상은 `<과제>-plan<n>`, 뺄 파일은 `--job-dir <과제 폴더>`' \
           '`open` 의 `--epic` 은 그 과제가 속한 에픽 번호' '자리 글자는 `premerge-<과제>-plan<n>` · `recheck-<과제>-plan<n>`' \
           '`render --kind team-fence` 가 지은 글(바깥 펜스까지)을 싣는다' '그 펜스는 표시이고 리더는' '거기서 읽지 않는다' \
           '「두 번까지」 는 옛 형식과 같고' '검수 반려로 다시 보낸 시도가 돌아온 때에는' '걸음 4 의 기본 브랜치 합치기를 하지 않는다' \
           '다음 시도를 보낸 즉시 `record` 의 `return`' '시작 묶음과 과제 결정 기록에 싣는 글에는 리뷰 보관 폴더 · 상태 파일의 경로를 싣지 않는다'; do
  onein "team 검수 걸음의 qg" "$TQB" "$lit"
done
for old in '펜스 하나 안에 적고 거기서 센다' '거기서 센다' '펜스 안 줄은 결과 파일의 기계 줄로 읽히지 않는다'; do
  assert_not_contains "$TEAMS" "$old" "team 절: 펜스에 적고 거기서 세던 옛 문장 「${old}」 이 없다(양성 짝: 펜스는 표시)"
done
# team-handling-header — 결정 기록에 싣는 한 줄이 처리 머리(스크립트가 처리 파일을 알아보는 머리)를 쓴다(D74)
DLINE="$(PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
t = sys.argv[1]
k = "과제 결정 기록의 한 줄(「"
s = t.find(k)
e = t.find("」)", s)
print(t[s + len(k):e] if 0 <= s < e else "")' "$TQB")"
[ -n "$DLINE" ] && ok "team 검수 걸음의 qg: 결정 기록에 싣는 한 줄을 읽었다" || no "team 검수 걸음의 qg: 결정 기록에 싣는 한 줄(「…」)이 없다 — 아래 단언이 공허하다"
HEAD_T="$(printf '%s\n' "$SNAMES" | sed -n 's/^head //p')"
assert_eq "$HEAD_T" "## 지적마다의 처리" "R9: 스크립트의 처리 머리를 읽었다"
assert_contains "$DLINE" "구현 결과 파일의 \`${HEAD_T}\` 머리 아래에" "team-handling-header: 결정 기록 한 줄이 구현 결과 파일의 처리 머리(스크립트 값) 아래에 쓰라고 싣는다"
onein "team 검수 걸음의 qg" "$TQB" "다음 시도의 구현 결과 파일의 \`${HEAD_T}\` 머리 아래에 적게 한다"
for tok in '보관 폴더' '상태 파일' 'qg-' 'state' 'resource-dir'; do
  assert_not_contains "$DLINE" "$tok" "AC23: 결정 기록에 싣는 한 줄에 「${tok}」 가 없다(보관 폴더 · 상태 파일 경로를 싣지 않는다)"
done
# team-return-path(fix 1 I1) — 반려 때 적는 처리 파일은 next 가 그 경로를 열어 처리 머리를 찾는 자리다: 리더 worktree 안 다음 시도의 구현 결과 파일 · 돌아오면 next 전에 과제 브랜치를 가져온다
RPATH='`<과제 폴더>/results/implement-plan-<n>-<시도>.md` 절대경로'
onein "team 검수 걸음의 qg" "$TQB" "리더가 과제 브랜치를 읽는 worktree(\`--repo\` 로 넘기는 자리) 안의 ${RPATH}"
onein "team 검수 걸음의 qg" "$TQB" '`<시도>` 는 보낼 때 그 계획의 가장 큰 `implement` 시도 번호에 1 을 더한 수다'
onein "team 검수 걸음의 qg" "$TQB" '담당자가 돌아오면 `next` 를 부르기 전에 그 worktree 에서 `git fetch origin` 뒤 `git merge --ff-only origin/<과제 브랜치>` 로 과제 브랜치를 가져온다'
assert_not_contains "$TQB" '처리 파일은 그 시도의 구현 결과 파일의 절대경로' "team 검수 걸음의 qg: 어느 자리 · 어느 시도인지 없던 옛 처리 파일 글이 없다(양성 짝: worktree 안 다음 시도 파일)"
rp_shape() {  # rp_shape <글> — 글이 인용한 처리 파일 이름이 결과 파일 이름 꼴(team_layout._RESULT_RE)의 implement 계획 결과면 yes
  PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 python3 -I -c 'import re, sys
sys.path.insert(0, sys.argv[2])
import team_layout as L
m = re.search(r"`<과제 폴더>/results/([^`]+)` 절대경로", sys.argv[1])
name = m.group(1).replace("<n>", "1").replace("<시도>", "2") if m else ""
r = L._RESULT_RE.fullmatch(name)
print("yes" if r and r.group(1) == "implement" and r.group(2) == "1" and r.group(3) == "2" else "no")' "$1" "$ROOT/plugins/spec-distill/scripts"
}
assert_eq "$(rp_shape "$TQB")" "yes" "team 검수 걸음의 qg: 처리 파일 이름이 결과 파일 이름 꼴(team_layout)의 implement 계획 결과다"
assert_eq "$(rp_shape '`<과제 폴더>/results/implement-<시도>-plan-<n>.md` 절대경로')" "no" "양성 대조: 칸 차례가 틀린 이름은 no"
assert_eq "$(rp_shape '`<과제 폴더>/results/review-plan-<n>-<시도>.md` 절대경로')" "no" "양성 대조: 검수 결과 파일 이름은 no"
# team-handling-number(fix 1 m2) — 결정 기록 한 줄이 처리를 펜스가 보인 막는 지적 번호로 적게 한다(스크립트가 펜스에 짓는 꼴)
assert_contains "$DLINE" '`막는 지적 <n>`(<돌려보낸 번호들>)마다' "team-handling-number: 결정 기록 한 줄이 돌려보낸 막는 지적 번호마다 처리를 쓰라고 싣는다"
assert_eq "$(grep -cF '"- 막는 지적 %d"' "$ROOT/plugins/spec-distill/scripts/qg_review_state.py")" "1" "team-handling-number: 펜스가 「- 막는 지적 <n>」 꼴로 번호를 보인다(스크립트)"
# gate-rc-pointer(fix 1 m1) — 「그 밖이면 next」 뒤에 종료 코드의 뜻을 가리킨다(2 · 3 은 next 로 가지 않는다)
for w in "걸음 5:$(step 5)" "손 절차 8:$M8B" "team PR 전 확인:$TPR"; do
  for lit in '종료 코드의 뜻' '(2 부른 꼴을 고친다 · 3 사유를 보이고 멈춘다)' '`qg-review.md` 의 `## 머지 앞 리뷰 상태` 다'; do onein "${w%%:*}" "${w#*:}" "$lit"; done
done
# step1-resource(fix 1 m3) — 보관 폴더를 자원에 적는 것은 두 형식 모두
once 1 '두 형식 모두 그 보관 폴더는 `open` 이 `## 자원` 에 적는다'
# step3-no-mark(AC5) — 걸음 3 은 「잘못 골랐다」 행선 · mark 를 말하지 않고, spec 리뷰 줄은 품질 게이트 리뷰를 끝내라고 하지 않는다
assert_not_contains "$(step 3)" '「잘못 골랐다」 의 행선' "step3-no-mark 음성: 걸음 3 에 행선 절 인용이 없다(양성 짝: 아래 spec 리뷰 줄)"
assert_not_contains "$(step 3)" '`mark`' "step3-no-mark 음성: 걸음 3 에 mark 가 없다(양성 짝: 아래 spec 리뷰 줄)"
assert_not_contains "$(step 3)" '품질 게이트 리뷰를 끝낸다' "step3-no-mark 음성: spec 리뷰 앞 품질 게이트 문장이 없다(양성 짝: 아래 spec 리뷰 줄)"
assert_eq "$(step 3 | grep -cF -- '  - spec 리뷰: 설계문서는')" "1" "step3-no-mark 양성: 걸음 3 의 spec 리뷰 줄이 「spec 리뷰:」 로 시작한다"
assert_not_contains "$(step 5)" '(team 형식은 검수 결과 파일의 펜스 안)' "걸음 5: qg 답 자리가 옛 형식 문장 안 괄호에만 있지 않다"
assert_not_contains "$(step 4)" 'hc keys' "걸음 4: 리더가 키를 넣는 길을 적지 않는다"
# 차례(AC2 · AC37) — 걸음 표 · 끝 절 · 지킬 순서 · 리더 줄
python3 "$ROOT/plugins/spec-distill/scripts/conductor_toc.py" files >/dev/null 2>&1 && ok "차례 파서가 rc 0 으로 파일 목록을 낸다" || no "차례 파서가 실패한다"
TOC="$(cd_files all | head -1)"
TOC_TEXT="$(cat "$TOC")"
assert_eq "$(awk '$0=="### 걸음 표"{f=1;next} f&&/^#/{exit} f&&/^\| [1-9] /{split($0,c,"|"); gsub(/^ +| +$/,"",c[2]); print c[2]}' "$TOC" | tr '\n' ',')" "1 맞추기,2 사람 몫 모으기,3 다음 일 고르기와 보내기,4 돌아오기,5 머지 전 확인,6 머지 뒤,7 끝," "차례: 걸음 표의 첫 칸이 일곱, 글자 그대로, 차례대로"
assert_eq "$(grep -E '^## ' "$TOC" | tail -1)" "## 손으로 따르는 절차" "차례: 끝 절 제목이 손으로 따르는 절차다"
assert_eq "$(awk '$0=="## 손으로 따르는 절차"{f=1;next} f' "$TOC" | grep -oF 'conducting-manual.md' | wc -l | tr -d ' ')" "1" "차례: 끝 절에 conducting-manual.md 가 한 번"
assert_eq "$(printf '%s\n' "$TOC_TEXT" | grep -oF '제대로 아는 것이 이긴다' | wc -l | tr -d ' ')" "1" "차례: 지킬 순서 — 「제대로 아는 것이 이긴다」 한 번"
for lit in '계획 검수' '설계 대화' '다른 에픽으로 넘기는'; do
  assert_contains "$TOC_TEXT" "$lit" "차례: 지킬 순서가 「${lit}」 를 말한다"
done
assert_eq "$(printf '%s\n' "$TOC_TEXT" | grep -oF '리더는 로드맵을 이끄는 세션이다' | wc -l | tr -d ' ')" "1" "차례: 「리더는 로드맵을 이끄는 세션이다」 한 번"
# 걸음 지시서의 꼴(AC3 · 설계 §1.3) — 첫 줄 `### <N>. ` · 바로 아래 읽을 것 · 남기는 것 · 그 뒤 다섯 칸, 칸마다 하나
GUIDES="$(cd_files step)"
guide() { printf '%s\n' "$GUIDES" | sed -n "${1}p"; }
gi=0
while IFS= read -r g; do
  [ -n "$g" ] || continue
  gi=$((gi + 1))
  assert_eq "$(head -1 "$g" | grep -cE "^### ${gi}\. " || true)" "1" "지시서 ${gi}: 첫 줄이 「### ${gi}. 」"
  assert_eq "$(sed -n 2p "$g" | grep -c '^- 읽을 것: ' || true)" "1" "지시서 ${gi}: 둘째 줄이 「- 읽을 것:」"
  assert_eq "$(sed -n 3p "$g" | grep -c '^- 남기는 것: ' || true)" "1" "지시서 ${gi}: 셋째 줄이 「- 남기는 것:」"
  for cell in '- 읽을 것:' '- 남기는 것:' '- 기본값:' '- 판단:' '- 부를 skill:' '- 기록:' '- 기계 상태:'; do
    assert_eq "$(grep -c -- "^${cell}" "$g" || true)" "1" "지시서 ${gi}: 「${cell}」 칸이 하나"
  done
  assert_eq "$(grep -n -- '^- 기본값:' "$g" | head -1 | cut -d: -f1)" "4" "지시서 ${gi}: 기본값 칸이 머리 두 줄 바로 뒤(넷째 줄)"
done <<EOF
$GUIDES
EOF
assert_eq "$gi" "7" "지시서 일곱을 읽었다"
also_of() {  # also_of <걸음> — 차례 걸음 표의 함께 읽는 것 칸을 읽을 것 줄의 꼴로(— 는 없음)
  PYTHONDONTWRITEBYTECODE=1 PYTHONIOENCODING=utf-8 python3 -I -c 'import sys
from pathlib import Path
sys.path.insert(0, sys.argv[1] + "/scripts")
import conductor_toc as T
s = next(s for s in T.load(Path(sys.argv[1])).steps if s.number == int(sys.argv[2]))
print("- 읽을 것: " + ("없음" if s.also == "—" else s.also))' "$ROOT/plugins/spec-distill" "$1"
}
for n in 1 2 3 4 5 6 7; do
  assert_eq "$(sed -n 2p "$(guide "$n")")" "$(also_of "$n")" "걸음 ${n}: 읽을 것 줄이 차례 걸음 표의 함께 읽는 것 칸과 같다"
done
# 읽는 때(AC6 · 설계 §1.5) — 보내는 글 틀은 걸음 3 · 4, 상태 브랜치 절차는 걸음 1 · 2 · 5 · 7 에서만 읽으라고 한다
READS_PY='import re, sys
needle, skip = sys.argv[1], sys.argv[2]
for p in sys.argv[3:]:
    text = sys.stdin.read() if p == "-" else open(p, encoding="utf-8").read()
    for line in text.split("\n"):
        if line.startswith("|"):
            continue
        line = re.sub(r"^\s*-\s+", "", line)
        for s in re.split(r"(?<=\.)\s+", line):
            s = s.strip()
            if needle in s and "읽" in s and s != skip:
                print(p.rsplit("/", 1)[-1] + ": " + s)'
reads_in() { PYTHONIOENCODING=utf-8 python3 -I -c "$READS_PY" "$@"; }   # reads_in <바늘> <면제 문장 | ''> <파일 | -> …
DISPATCH_SKIP='하위에게 보내는 글은 같은 폴더 `conductor-dispatch.md` 의 틀이다 — 읽는 때는 걸음 표의 함께 읽는 것 칸이다.'
assert_eq "$(reads_in conductor-dispatch.md "$DISPATCH_SKIP" "$TOC" "$(guide 1)" "$(guide 2)" "$(guide 5)" "$(guide 6)" "$(guide 7)")" "" \
  "AC6: 걸음 1 · 2 · 5 · 6 · 7 지시서와 차례의 걸음 표 밖에 보내는 글 틀을 읽으라는 문장이 없다"
assert_eq "$(grep -cF -- "- $DISPATCH_SKIP" "$TOC" || true)" "1" "AC6 면제: 차례 머리 불릿의 그 한 문장이 있다(면제가 공허하지 않다)"
assert_contains "$(printf '%s\n' '- 보내는 글은 `conductor-dispatch.md` 를 읽고 쓴다.' | reads_in conductor-dispatch.md "$DISPATCH_SKIP" -)" '읽고 쓴다' "양성 대조: 보내는 글 틀을 읽으라는 문장을 잡는다"
assert_contains "$(printf '%s\n' "- ${DISPATCH_SKIP%.} — 걸음마다 읽는다." | reads_in conductor-dispatch.md "$DISPATCH_SKIP" -)" '걸음마다 읽는다' "양성 대조: 면제는 그 문장 글자 그대로일 때만이다"
assert_eq "$(printf '%s\n' '| 3 | x | y | `conductor-dispatch.md`(처음 보낼 때 읽는다) |' | reads_in conductor-dispatch.md '' -)" "" "양성 짝: 걸음 표의 줄은 세지 않는다"
for n in 3 4; do
  assert_contains "$(sed -n 2p "$(guide "$n")")" '`<SD>/references/conductor-dispatch.md`' "AC6: 걸음 ${n} 의 읽을 것 줄에 보내는 글 틀이 있다"
done
# 걸음 4 · 6 에서 구현 담당자를 보낼 때 걸음 3 의 「보내기」(글 틀 · 자리 · 살아 있는 agent 줄)를 가리킨다(리뷰 I4)
SEND_PTR='같은 파일의 「보내기」(글 틀 · 하위 agent 의 자리 · `## 살아 있는 agent` 줄)대로'
for n in 4 6; do
  line="$(grep -F -- "$SEND_PTR" "$(guide "$n")" || true)"
  assert_eq "$(printf '%s' "$line" | grep -c .)" "1" "걸음 ${n}: 구현 담당자 보내기가 걸음 3 의 「보내기」 를 가리키는 줄이 하나"
  assert_contains "$line" '`<SD>/references/conducting-step-3.md`' "걸음 ${n}: 그 「같은 파일」 이 걸음 3 지시서다"
done
assert_contains "$(cat "$(guide 3)")" '  - 보내기: ' "걸음 3: 가리키는 「보내기」 자리가 실재한다"
for n in 1 2 5 7; do
  assert_contains "$(sed -n 2p "$(guide "$n")")" '`<SD>/references/conductor-state-branch.md`' "AC6: 걸음 ${n} 의 읽을 것 줄에 상태 브랜치 절차가 있다"
done
assert_eq "$(reads_in conductor-state-branch.md '' "$(guide 3)" "$(guide 4)" "$(guide 6)")" "" "AC6: 걸음 3 · 4 · 6 지시서에 상태 브랜치 절차를 읽으라는 문장이 없다"
assert_contains "$(printf '%s\n' '- 이상이 나면 `conductor-state-branch.md` 를 읽고 따른다.' | reads_in conductor-state-branch.md '' -)" '읽고 따른다' "양성 대조: 상태 브랜치 절차를 읽으라는 문장을 잡는다"
# 겹침(설계 §1.3) — 걸음끼리 함께 쓰는 문단은 한 지시서에만 둔다: 지시서 둘에 같은 문장(마침표로 끝나는 80자 이상)이 없다
OVERLAP_PY='import re, sys
def sents(t):
    for line in t.split("\n"):
        line = re.sub(r"^\s*-\s+", "", line)
        for s in re.split(r"(?<=\.)\s+", line):
            s = s.strip()
            if s.endswith(".") and len(s) >= 80:
                yield s
texts = [(p.rsplit("/", 1)[-1], open(p, encoding="utf-8").read()) for p in sys.argv[2:]]
if sys.argv[1] == "control":   # 걸음 1 의 첫 긴 문장을 걸음 5 끝에 붙인 글로 돈다
    texts[4] = (texts[4][0], texts[4][1] + "\n- " + next(sents(texts[0][1])) + "\n")
seen = {}
for name, t in texts:
    for s in set(sents(t)):
        seen.setdefault(s, []).append(name)
for s, names in sorted(seen.items()):
    if len(names) > 1:
        print(" · ".join(sorted(names)) + " — " + s[:60])'
overlaps() { PYTHONIOENCODING=utf-8 python3 -I -c "$OVERLAP_PY" "$@"; }   # overlaps real|control <걸음 1~7 지시서>
# shellcheck disable=SC2046
assert_eq "$(overlaps real $(printf '%s\n' "$GUIDES"))" "" "지시서 둘에 같은 문장(마침표로 끝나는 80자 이상)이 없다"
# shellcheck disable=SC2046
assert_contains "$(overlaps control $(printf '%s\n' "$GUIDES"))" "conducting-step-1.md · conducting-step-5.md — " "양성 대조: 걸음 1 의 문장을 걸음 5 에 붙이면 잡는다"
# 에픽 맥락 이어받기 AC9 — 설계로 가는 길과 말을 쌓고 올리고 옮기는 자리가 하신 말 지시를 가리키고, 가리킨 절이 있다
UW="$ROOT/plugins/spec-distill/references/user-words.md"
[ -s "$UW" ] && ok "AC9: user-words.md 가 있다" || no "AC9: user-words.md 가 없다"
RD="$ROOT/plugins/spec-distill/references/redecompose.md"
for f in "$TOC" "$(guide 3)" "$(guide 6)" "$(guide 7)" "$(cd_manual_file)" "$(cd_team_file)" "$RD"; do
  assert_contains "$(cat "$f")" 'references/user-words.md`' "AC9: ${f##*/} 가 user-words.md 를 가리킨다"
  named="$(grep -oE 'user-words\.md` 의 「[^」]+」' "$f" | sed -e 's/.*「//' -e 's/」$//')"
  [ -n "$named" ] || no "AC9: ${f##*/} 가 user-words.md 의 절을 이름으로 가리키지 않는다"
  while IFS= read -r h; do
    [ -z "$h" ] || { grep -qxF -- "## $h" "$UW" 2>/dev/null && ok "AC9: ${f##*/} → 「${h}」 절이 있다" || no "AC9: ${f##*/} → 「${h}」 절이 없다"; }
  done <<< "$named"
done
for n in 6 7; do assert_contains "$(step "$n")" '`사용자 말`' "AC9: 걸음 ${n} 이 「사용자 말」 줄을 따로 다룬다"; done
finish
