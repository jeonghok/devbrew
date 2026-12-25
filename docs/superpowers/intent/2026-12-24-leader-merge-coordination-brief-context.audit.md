---
type: context-audit
payload: 2026-12-24-leader-merge-coordination-brief-context.md
created_at: 2026-12-24
session_id: 3a1f4dba-e6bd-49fa-9a2f-5ac98ee4d45e
source: spec-distill context-build
---

# 리더의 머지 조율 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다.

## 1. Coverage Ledger

- floor:root_problem — closed — @S1 — 원문과 의도 맞추기의 받은 답을 그대로 인용
- floor:landscape — closed — @S2 — 머지 큐 불가 · 바깥 도구 대신 전용 브랜치를 골랐다
- floor:skepticism — closed — @S9 @S10 — steelman 0건, §5 검토 항목
- floor:blind_spot — closed — @S5 @S6 @S7 @S8 — 숨은 가정과 실패 양식의 처분
- floor:open_questions — closed — @S10 — 목록 확인. OQ2 는 리뷰에서 사용자가 고른 적이 없음이 드러나 설계가 정할 것으로 되돌렸다
- derived:internal_research — closed — 레포 주장이 나왔다 — 처분 S 로 닫는다; @S5 @S8
- derived:stale_check_enforcement — closed — main 이 움직이면 무조건 다시 대조하게 하는 자리가 문장 · 스크립트 · 테스트 · PR #525 에 흩어져 있다; @S5
- derived:suite_turn_scope — closed — 컴퓨터 부하는 컴퓨터의 문제이고 머지 순서는 레포의 문제라 한 목록이 둘 다 맡는지 정해야 한다; @S4
- derived:stalled_turn — closed — 앞 차례가 승인을 기다리거나 멈추면 뒤가 모두 멈춘다; @S3
- derived:non_conductor_participants — closed — 지휘 지시서를 읽지 않는 세션의 PR 도 대상이다; @S8

## 2. Budget

- 질문 라운드: 3 · agent dispatch: 4 · coverage-mapper 1 · codex 실호출: 3 (성공 3 — 모두 brief 리뷰)
- 조사 호출 4/60 (장치별: 커버리지 1 · 맹점 1 · 반론 0 · 레포 조사 1 · 만든 조사 1 · 본체 직접 3)
- 사용자 종료(@S10) — 포화 판정 전
- 모델 판단으로 건너뜀 — 재비판: 나누지 않은 일 하나이고 라운드마다 지적의 근거를 본체가 다시 볼 수 있을 만큼 적다. 레포 사실을 든 지적은 본체가 확인하고 방향 지적은 사용자에게 묻는다

## 3. Steelman 원문

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-24) — web: enabled
- check_verbatim_coverage.py — exit 0 (2026-12-24)

## 5. 프로세스 로그

- round 1: (a) 확인 뒤 (b) — 목록을 둘 곳 · 멈춘 차례 · 전체 테스트의 범위
- round 2: (a) 확인 뒤 (b) — 건너뛰는 기준 · main 확인 · 다음 리더 깨우기 · 로드맵 없는 세션
- round 3: (a) 확인 뒤 (b) — 목록을 쓰는 방법 · 마침 · 분해 판단
- 첫 조사 셋에 실은 조사 계약 글은 원문을 조금 줄인 것이었다. coverage-mapper 의 첫 칸에는 기록 전문 대신 레포 안 경로와 요지를 실었다
- 조사 상한 두 값은 환경 변수를 재지 않고 기본값으로 적었다
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#branch_of — 상태 브랜치는 로드맵마다 하나 — 주장과 일치(원격에 여덟 개)
- 확인 RC2 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_need_marker — 그 로드맵의 표지를 쥔 세션만 쓴다 — 주장과 일치
- 확인 RC3 — 확인 — plugins/spec-distill/references/conductor-state-branch.md#무엇이 어디에 사나 — 머지 순서 칸이 없다 — 주장과 일치
- 확인 RC4 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_publish — 거절되면 새 끝에서 다시 만들어 세 번까지 — 주장과 일치
- 확인 RC5 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_line_edit — 다시 얹을 때 더한 줄은 끝에 붙는다 — 주장과 일치
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/conductor_status.py#cross_view — 다른 리더의 STATUS 는 읽지 않는다 — 주장과 일치
- 확인 RC7 — 확인 — plugins/spec-distill/references/conductor-state-branch.md#싣지 않는 것 — secret · 질문 본문 · 사람 이름 · 기계 이름 · 절대경로를 적지 않는다 — 주장과 일치
- 확인 RC8 — 확인 — shared/suite-lock/suite_lock.py#lock_path — 로드맵별 기계 폴더 안 — 주장과 일치
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/state_path.py#state_root_for_common — 주 체크아웃의 .claude/spec-distill — 주장과 일치
- 확인 RC10 — 확인 — shared/workspace/workspace.py#ROOT_KEY — git 설정 기록 둘 — 주장과 일치
- 확인 RC11 — 확인 — plugins/spec-distill/scripts/merge_prep.py#if base != base_now — 기본 브랜치 커밋이 다르면 받지 않는다 — 주장과 일치
- 확인 RC12 — 확인 — plugins/spec-distill/scripts/merge_prep.py#check_suite — 머리 줄의 두 커밋을 견주고 돌린 명령은 보지 않는다 — 주장과 일치
- 확인 RC13 — 확인 — plugins/spec-distill/scripts/merge_check.py#--test-command — 부를 때마다 fetch 하고 새 사본으로 돈다 — 주장과 일치
- 확인 RC14 — 확인 — plugins/spec-distill/references/conducting-step-5.md#머지 하나씩 — 한 로드맵 안으로 한정된 문장 — 주장과 일치
- 확인 RC15 — 확인 — plugins/spec-distill/tests/test_merge_prep.py#test_moved_default_branch_is_refused — 거절을 테스트가 확인한다 — 주장과 일치
- 확인 RC16 — 확인 — plugins/spec-distill/skills/epic-conductor/references/merge-prep.md#머지는 사용자가 한다 — 같은 뜻의 문장이 아홉 파일에 있다 — 주장과 일치
- 확인 RC17 — 확인 — plugins/spec-distill/tests/test_conducting_loop.sh#머지는 사용자가 한다 — 이 글자를 확인하는 테스트는 이것 하나 — 주장과 일치
- 확인 RC18 — 확인 — shared/test-selection/compute-test-scope-candidates.sh#--topic — 두 커밋 사이 변경의 후보 테스트를 낸다 — 주장과 일치
- 확인 RC19 — 확인 — shared/test-selection/run-test-selection.sh#assign — 고르지 않고 돌리는 도구 — 주장과 일치
- 확인 RC20 — 확인 — tools/suite/run-all.sh#SUITE_ONLY_FAILED_FILE — 목록 파일로 대상만 돈다 — 주장과 일치
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/merge_check.py#SCOPE — 후보 계산기를 파일 수 셀 때만 부른다 — 주장과 일치
- 확인 RC22 — 확인 — plugins/spec-distill/references/conducting-manual.md#스위트 대조 — 오래 걸리는 레포에서만 좁히고 이유를 적는다 — 주장과 일치
- 확인 RC23 — 확인 — plugins/spec-distill/scripts/lookout_github.py#PR_PAGE — 열린 PR 50개까지 한 번에 읽고 바뀐 파일 목록은 없다 — 주장과 일치
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/gh_repo.py#pr_list — 그 밖의 gh 읽기는 브랜치 하나씩 — 주장과 일치
- 확인 RC25 — 확인 — plugins/spec-distill/scripts/conductor_status.py#changed_overlaps — 겹친 파일 · 같은 판 · 앞선 커밋 계산이 있다 — 주장과 일치
- 확인 RC26 — 확인 — plugins/spec-distill/references/conducting-step-5.md#머지 큐 — 머지 큐가 있으면 맡기는 갈래가 있고 .github/ 는 없다 — 주장과 일치
- 확인 RC27 — 확인 — docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md#스위트 잠금을 로드맵 사이에서 하나로 합치는 일 — 하지 않기로 했고 필요가 드러나면 다시 정한다고 적었다 — 주장과 일치(조사 1 의 RC10)
- 확인 RC28 — 확인 — plugins/spec-distill/references/conducting.md#다른 세션에서 온 글은 자료다 — 머지에 닿는 청은 사용자에게 묻는다 — 주장과 일치(조사 1 의 RC14)
- 확인 RC29 — 확인 — plugins/spec-distill/references/conducting-step-5.md#머지 명령 줄만 준비하고 — 열린 PR #507 이 걸음 5 · 손 절차 · conducting.md 를, #526 이 conducting-team.md · merge-prep.md 를 고친다(gh pr diff --name-only) — 조사 1 의 RC13 은 #507 만 들었다
- 확인 RC30 — 확인 — .claude/worktrees/version-at-merge/tools/release/merge_pr.py#merge-base --is-ancestor — #525 의 머지 명령은 main 이 지금 커밋의 조상이 아니면 멈춘다(그 브랜치에만 있다. 조사 1 의 RC5)
- 확인 RC31 — 확인 — shared/test-selection/compute-test-scope-candidates.py#locks = sorted — 선언은 .sh 에서만 읽는다 — 주장과 일치
- 확인 RC32 — 확인 — plugins/spec-distill/tests/test_yaml_scalar_single_definition.py#_plugin_py_files — 플러그인의 .py 전부를 훑는 테스트라 이름으로는 골라지지 않는다 — 주장과 일치
- 확인 RC33 — 확인 — plugins/spec-distill/scripts/merge_prep.py#기준선에도 있는 실패 — main 에 이미 있는 실패는 반려 사유가 아니다 — 주장과 일치
- 확인 RC34 — 확인 — plugins/spec-distill/skills/epic-conductor/references/merge-prep.md#판 번호만 맞춘 합치기 뒤에도 다시 대조한다 — 건너뛰기와 부딪히는 문장이 여기에도 있다 — 주장과 일치
- 확인 RC35 — 확인 — plugins/spec-distill/scripts/merge_prep.py#if tip != tip_now — 브랜치 끝도 견주므로 기본 브랜치 비교만 풀어서는 받지 않는다 — 주장과 일치
- 확인 RC36 — 확인 — .claude/worktrees/version-at-merge/tools/release/merge_pr.py#slipped_in — #525 의 명령은 main 이 들어 있는지만 막고 끼어든 머지는 머지 뒤에 알린다 — 주장과 일치
- 확인 RC37 — 확인 — plugins/spec-distill/scripts/merge_check.py#lock = suite_lock.lock_path(mroot) — 잠금은 로드맵이 있어야 잡힌다 — 주장과 일치
- 확인 RC38 — 확인 — plugins/spec-distill/references/conducting.md#돌아온 첫 턴 — 다른 PR 의 머지로 리더를 깨우는 길은 이 문장에 없다 — 주장과 일치
- 확인 RC39 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_state_tails — conductor/ 아래 브랜치는 모두 로드맵으로 세어진다 — 브랜치 규칙은 다섯 접두만 받는다 — 주장과 일치
- 확인 RC40 — 확인 — shared/test-selection/compute-test-scope-candidates.sh#--topic — 돌려서 쟀다(--topic <합침 바탕> <브랜치 끝>, 전체 920 파일은 --total --tree origin/main): #507 57 · #527 175 · #525 30 · #526 75, main 쪽 변경 #509 196 · #517 0(문서 셋) · #515 51. 모두 종료 코드 0
- 확인 RC41 — 확인 — tools/suite/test_mktemp_template.py#test_mktemp_template — 커밋 bc837e392: main 이 들인 레포 전체를 훑는 테스트가 브랜치만 바꾼 테스트 파일 둘을 깨뜨렸다(git show · git diff --name-only 로 양쪽을 견줌)
- 확인 RC42 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#다음 단계 줄 — 합친 뒤 고친 기록 넷(c05c30d3c · bc837e392 · 9dabbc354 · 9168e6634)은 모두 양쪽이 함께 바꾼 파일이 있었다(28 · 42 · 6 · 15개). 커밋 제목으로 찾은 것이라 전부는 아니다
- 확인 RC43 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_write_floor — write · ensure · delete 모두 그 로드맵의 표지를 먼저 본다. 로드맵 없는 세션은 그대로 쓸 수 없다
- 확인 RC44 — 확인 — shared/workspace/workspace.py#OWNER_SECTION — worktree 마다 주인 세션 id 가 git 설정에 있다(이 컴퓨터에만). 글을 보낼 때 쓰는 세션 이름은 없다
- 확인 RC48 — 확인 — plugins/spec-distill/references/conducting-step-5.md#쌓인 PR — 앞 계획 브랜치를 바탕으로 연 PR 은 앞 PR 부터 머지하고 바탕을 기본 브랜치로 바꾼다고 적혀 있다
- 확인 RC49 — 확인 — .claude/worktrees/version-at-merge/docs/git-workflow/pr-process.md#설치본이 바뀌는 PR — 설치본이 바뀌지 않는 PR(문서 · 로드맵)은 merge_pr.py 가 필요 없다고 적혀 있고, 끼어든 변경 확인은 그 명령 안에만 있다(열린 PR #525)
- 확인 RC50 — 확인 — plugins/spec-distill/scripts/merge_check.py#compare_detected — 테스트 도구를 자동으로 찾는 길은 기준 사본(main)과 합친 사본을 항상 둘 다 돌린다. 합친 사본이 통과하면 main 을 돌리지 않는 것은 _compare_command(테스트 명령을 설정한 레포)뿐이다
- 확인 RC51 — 확인 — plugins/spec-distill/references/conducting-team.md#PR 전 확인 — 팀 로드맵은 PR 전에 구현 중 판정 · 스위트 대조 결과 · 승인 뒤 달라진 미룬 항목을 사용자에게 보이고, 사용자가 머지로 답한다
- 확인 RC45 — 확인 — plugins/spec-distill/references/conducting-step-6.md#기본값 — 「열린 에픽 브랜치마다 다시 대조한다」 가 있다. 같은 뜻의 문장이 conducting-step-5.md(머지 하나씩) · conducting-manual.md(머지 하나씩) · merge-prep.md(판 번호만 맞춘 합치기 뒤에도)에도 있다
- 확인 RC46 — 확인 — plugins/spec-distill/scripts/merge_check.py#_compare_command — 합친 사본이 종료 코드 0 이고 실패 이름이 없으면 기준 사본(main)을 돌리지 않는다
- 확인 RC47 — 확인 — .claude/worktrees/version-at-merge/tools/release/merge_pr.py#slipped_in — 머지 뒤 첫 부모가 확인한 main 이 아니면 main 에서 전체 테스트를 돌리라고 알린다(열린 PR #525)

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 14건 · 열린 채 남은 항목 1건(4761ac45#r3.1 — 모두 잠정이라는 줄의 근거. 사용자가 끝 질문에서 33개를 모두 확정해 그 줄을 지웠다)
- codex: 있음 · 웹: Claude doc-critic-web · codex 켜짐
- degrade: 재비판: 모델 판단으로 세 라운드 모두 건너뜀 — 잘못된 지적을 걸러 내지 못했다
- 마지막 라운드 뒤에 고친 여덟 곳(D3.11–D3.14 의 반영과 fix 넷)은 리뷰어가 다시 보지 않았다. 구조 검사와 원문 대조만 거쳤다. 사용자가 추가 라운드를 열지 않기로 했다
- 엔진은 D2.10 이 D1.6 을 대신한다고 적었지만 둘 다 산다. 목록은 목록이 있는 레포만(S17), 건너뛰기는 모든 레포(S21)다
- 3라운드 탐지 리뷰어에게는 frontmatter 항목 목록과 audit §6 사본을 싣지 않고, 본문과 글자까지 같다는 한 줄로 바꿨다. codex 는 묶음 전체를 봤다

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ R1 선택:
  > "전용 브랜치의 파일 — 순서 목록을 전용 브랜치의 파일에 둔다(이슈 하나 · 바깥 도구 쓰기는 고르지 않았다)"
- **S3** ☑ R1 선택:
  > "영향 없으면 먼저 — 앞 차례 PR 이 멈춰 있어도 그 PR 에 영향이 없는 뒤 PR 은 먼저 머지된다. 영향이 있으면 기다리고 사용자에게 알린다"
- **S4** 🗣 R1 답:
  > "3, 하나만 도는건 너무 느려"
- **S5** ☑ R2 선택:
  > "겹친 파일 없을 때만 — 함께 바꾼 파일이 없고 레포 전체를 훑는 테스트나 공통 규칙도 바뀌지 않았을 때만 전체 테스트를 건너뛰고, 양쪽 변경에 닿는 테스트는 돌리며, 이유를 PR 과 순서 목록에 적는다. 판 번호와 CHANGELOG 만 겹친 것은 겹친 것으로 치지 않는다. 거절하는 코드도 함께 고친다"
- **S6** ☑ R2 선택:
  > "다음 전체 테스트가 겸함 — main 확인을 따로 돌리지 않는다. 다음 전체 테스트에서 main 에도 있는 실패가 나오면 그 리더가 사용자에게 알리고 고침을 먼저 넣는다"
- **S7** ☑ R2 선택:
  > "머지한 리더가 알림 — 머지한 리더가 다음 차례의 세션에 한 줄을 보낸다. 닫힌 세션이면 사용자에게 알린다"
- **S8** ☑ R2 선택:
  > "레포 문서에 한 줄 — CLAUDE.md 와 PR 절차 문서에 머지 전에 순서 목록을 보라고 적어 모든 세션이 목록을 보고 고친다"
- **S9** ☑ R3 선택:
  > "gh 명령을 지시서에 — 순서 목록을 읽고 쓰는 gh 명령을 문서에 적고 새 스크립트는 만들지 않는다"
- **S10** ☑ R3 선택:
  > "정리한다 — 정할 것은 모두 답했고 조사를 마치고 정리한다"
- **S11** ☑ R3 선택:
  > "spec 하나로 — 목록과 건너뛰기 기준을 한 설계로 다룬다"
- **S12** ☑ R3 선택:
  > "이때만 main 테스트 — 판단에 없던 변경이 끼어든 것을 머지 뒤에 발견하면 예외로 처리한다. 사용자에게 알리고 main 에서 전체 테스트를 돌린다"
- **S13** ☑ R3 선택:
  > "한계를 적는다 — main 은 지금처럼 따로 돌리지 않는다. 합친 사본에서 실패가 나오면 main 에도 있는지 본다. main 만의 실패를 모두 찾지는 못한다고 적는다"
- **S14** ☑ R3 선택:
  > "그 뒤 들어온 변경 전부 — 마지막 전체 테스트가 쓴 main 커밋부터 지금 main 까지 들어온 모든 변경과 견준다. 하나라도 기준에 맞지 않으면 전체 테스트를 다시 돌린다"
- **S15** ☑ R3 선택:
  > "건너뛰기 기준과 같게 — 먼저 머지돼도 앞 PR 이 전체 테스트를 다시 돌리지 않아도 될 때만 「영향이 없다」로 본다. 앞 PR 이 테스트를 돌리는 중일 때도 같다"
- **S16** ☑ R3 선택:
  > "같은 기준을 쓴다 — 머지 전 결과 확인과 머지 뒤 다시 돌리기에 같은 건너뛰기 기준을 쓴다. 다시 돌릴 담당자를 보내기 전에 이 기준을 확인한다"
- **S17** ☑ R3 선택:
  > "목록이 있는 레포만 — 목록 브랜치가 이미 있는 레포에서만 목록을 따른다. 없으면 지금처럼 로드맵 안의 순서대로 한다. 이 레포에는 목록 브랜치와 문서 한 줄을 만든다"
- **S18** ☑ R3 선택:
  > "바로 머지할 수 있는 PR만 — 기본 브랜치로 바로 머지할 수 있는 PR끼리만 영향이 없으면 앞지른다. 쌓인 PR은 앞 PR을 머지하고 바탕을 기본 브랜치로 바꾼 뒤 차례를 정한다"
- **S19** ☑ R3 선택:
  > "모든 PR에서 확인 — 문서나 로드맵만 바꾸는 PR도 머지 전에 판단한 main 커밋과 실제로 머지에 쓰인 main 커밋을 견준다. 다르면 알리고 main에서 전체 테스트를 돌린다"
- **S20** ☑ R3 선택:
  > "맞다, 내 계정의 PR만 — gh 에 로그인된 계정이 연 PR만 조율하고 다른 사람의 PR은 순서에 넣지 않는다"
- **S21** ☑ R3 선택:
  > "모든 레포에서 허용 — 같은 건너뛰기 기준을 모든 레포에 쓰고, 목록이 없으면 이유를 PR에만 적는다"
- **S22** ☑ R3 선택:
  > "내용이 바뀌면 다시 돌린다 — 마지막 전체 테스트 뒤 PR에 더해진 것이 main을 충돌 없이 합친 커밋과 판 번호 · CHANGELOG 맞춤뿐일 때만 건너뛴다. 내용이 바뀐 커밋이 있으면 전체 테스트를 다시 돌린다"
- **S23** ☑ R3 선택:
  > "달라진 것이 있으면 다시 확인 — 팀 로드맵에서 사전 승인한 PR도 최종 검수 결과는 항상 보인다. 승인 뒤 새 판정이나 달라진 미룬 항목이 있으면 멈추고 묻고, 없으면 바로 머지한다"
- **S24** ☑ R3 선택:
  > "큐가 있으면 큐에 맡긴다 — 머지 큐가 필수인 레포에서는 목록으로 테스트와 큐에 넣을 차례만 맞추고 머지 순서는 큐에 맡긴다. 실제 머지가 끝난 것을 확인한 뒤 다음 세션에 알린다"
- **S25** ☑ R3 선택:
  > "레포마다 지금 방식 유지 — 테스트 명령을 설정한 레포는 합친 사본에서 실패가 나면 main을 확인하고, 테스트 도구를 자동으로 찾는 레포는 두 사본을 모두 테스트한다"

## 7. 확산 원자료

- «레포» — 이 레포의 파일 — 항목마다 경로를 적었고 확인 줄은 §5 에 있다
- «gh-merge-queue» — https://raw.githubusercontent.com/github/docs/main/data/reusables/gated-features/merge-queue.md — 쓸 수 있는 레포의 조건
- «merge-coordinator» — https://raw.githubusercontent.com/archos-media/merge-coordinator/main/scripts/lib/freshness.py — 다시 돌리지 않는 기준과 한계
- «gh-contents-api» — https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28 — 파일을 고칠 때 필요한 sha
- «gh-conditional» — https://raw.githubusercontent.com/github/docs/main/content/rest/using-the-rest-api/best-practices-for-using-the-rest-api.md — 쓰기 요청의 조건부 요청 지원

## 8. 리뷰 결정

- D1.1 · r1 · adopt · 27d0b627#r1.1 · "고친다 — 이때만 main 테스트" — 건너뛰기를 판단한 뒤 실제 머지까지 다른 변경이 끼어들면 별도 main 검사를 생략하는 결정과 새 머지 명령의 복구 지침이 충돌한다.
- D1.2 · r1 · adopt · 402da1b4#r1.1 · "고친다 — 한계를 적는다" — 현재 전체 테스트는 합친 사본이 통과하면 main 자체를 검사하지 않아 다음 실행이 main 전체 확인을 겸한다는 설명과 맞지 않는다.
- D1.3 · r1 · adopt · abf668a4#r1.1 · "고친다 — 그 뒤 들어온 변경 전부" — 두 PR만 비교하는 기준으로는 마지막 전체 테스트 이후 여러 PR이 먼저 머지된 경우의 영향을 가릴 수 없다.
- D1.4 · r1 · adopt · abf668a4#r1.2 · "고친다 — 건너뛰기 기준과 같게" — 뒤 PR 이 먼저 가도 되는 조건인 「영향이 없다」 가 무엇인지 적혀 있지 않다. 전체 테스트를 건너뛰는 기준보다 느슨하게 읽으면, 이 일의 계기가 된 사건(작은 PR 둘이 먼저 머지돼 큰 PR 이 테스트를 다시 돌린 일)이 그대로 다시 허용된다.
- D1.5 · r1 · adopt · abf668a4#r1.3 · "고친다 — 같은 기준을 쓴다" — 머지 준비 결과를 받는 코드를 고쳐도 머지 뒤의 별도 지시가 열린 브랜치마다 전체 테스트를 다시 시작시킨다.
- D1.6 · r1 · adopt · abf668a4#r1.4 · "고친다 — 목록이 있는 레포만" — 순서 목록과 건너뛰기를 이 레포에서만 쓰는지, 지휘 플러그인을 설치한 모든 레포에서 쓰는지가 정해지지 않았다. 명령을 적을 지시서는 플러그인에 실려 다른 레포에도 배포되는데, 목록을 보라는 안내는 이 레포의 문서에만 적기로 했다.
- D2.7 · r2 · adopt · 27d0b627#r2.1 · "고친다 — 모든 PR에서 확인" — 머지 사이에 끼어든 변경을 찾는 기존 코드는 문서와 로드맵만 바꾸는 PR에서 실행되지 않는다. 이 경로에도 머지 뒤 확인을 적용할지 정해야 한다.
- D2.8 · r2 · adopt · 671c9601#r2.1 · "맞다 — 내 계정의 PR만" — 다른 사람의 PR을 조율 대상에서 제외한다는 해석이 사용자 원문에서 직접 정한 목표 범위로 표시돼 있다.
- D2.9 · r2 · adopt · abf668a4#r2.1 · "고친다 — 바로 머지할 수 있는 PR만" — 앞 PR과 바꾼 파일이 겹치지 않아도 그 브랜치를 바탕으로 열린 뒤 PR은 먼저 머지할 수 없다. 앞지르기를 기본 브랜치로 바로 들어갈 수 있는 PR에 한정할지 정해야 한다.
- D2.10 · r2 · adopt · abf668a4#r2.2 · "고친다 — 모든 레포에서 허용" · supersedes D1.6 — 순서 목록이 없는 레포에서도 전체 테스트를 건너뛸 수 있는지가 정해지지 않았다. 목록은 「있는 레포만」 으로 정했지만, 건너뛰기를 받도록 고칠 코드와 지시서는 플러그인에 실려 모든 레포에 배포된다. 건너뛴 이유를 목록에도 적으라는 조건은 목록이 없는 레포에서 지킬 수 없다.
- D3.11 · r3 · adopt · 402da1b4#r3.1 · "고친다 — 큐가 있으면 큐에 맡긴다" — 머지 큐를 쓰지 않는다는 결론과 모든 레포에 적용할 조율 방식이 머지 큐를 의무화한 레포에서 충돌한다. 그런 레포에서는 큐에 순서를 맡길지 정해야 한다.
- D3.12 · r3 · adopt · abf668a4#r3.1 · "고친다 — 달라진 것이 있으면 다시 확인" — 조건부 사전 승인으로 리더가 바로 머지하면 팀 로드맵에서 사용자가 최종 검수 결과를 확인하는 절차가 사라진다. 사전 승인으로 이 확인까지 대신할지 정해야 한다.
- D3.13 · r3 · adopt · abf668a4#r3.2 · "고친다 — 내용이 바뀌면 다시 돌린다" — 전체 테스트를 건너뛰는 기준이 main 에 새로 들어온 변경만 본다. 마지막 전체 테스트 뒤에 그 PR 자체에 내용 커밋이 더해진 경우 건너뛰어도 되는지는 정해지지 않았다.
- D3.14 · r3 · adopt · b73addba#r3.1 · "고친다 — 레포마다 지금 방식 유지" — 합친 사본이 통과하면 기본 브랜치를 검사하지 않는다는 설명은 테스트 명령이 설정된 레포에서만 맞는다. 테스트 도구를 자동으로 찾는 레포에서도 기본 브랜치 검사를 줄일지 정해야 한다.
- docreview 계수 — spec-distill-59ec298a/2026-12-24-leader-merge-coordination-bri-a984a3cfabe2bab6 r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-24-leader-merge-coordination-bri-a984a3cfabe2bab6 r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=1
- docreview 계수 — spec-distill-59ec298a/2026-12-24-leader-merge-coordination-bri-a984a3cfabe2bab6 r3: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
