---
type: context-audit
payload: 2026-12-26-false-failing-tests-brief-context.md
created_at: 2026-12-26
session_id: d66d3ac3-36e3-4121-8002-947c0e5ba9a3
source: spec-distill context-build
---

# 헛실패 테스트 고치기 — Context Audit

## 1. Coverage Ledger

- floor:root_problem — closed — 원문 「헛실패 테스트 둘 고치기 — 이슈 #533 · #529」 (@S1)
- floor:landscape — closed — 외부 선례 무관 (@S3)
- floor:skepticism — closed — steelman 0건, 확인 결과를 받아 설계로 넘김 (@S4)
- floor:blind_spot — closed — 모델 판단으로 건너뜀 — 테스트 파일만 고치는 작은 일이고 두 원인으로 보이는 조건을 일부러 만들어 확인했다
- floor:open_questions — closed — OQ1 · OQ2 를 설계로 넘김 (@S4)
- derived:internal_research — closed — 두 실패의 원인과 같은 약점이 있는 테스트를 레포에서 재야 한다; 확인 결과를 근거로 함께 넘김 (@S4)

## 2. Budget

- 질문 라운드: 2 · agent dispatch: 0 · coverage-mapper 0 · codex 실호출: 0 (성공 0)
- 조사 호출 0/60 (장치별: 커버리지 0 · 맹점 0 · 반론 0 · 레포 조사 0 · 만든 조사 0 · 본체 직접 1)
- 모델 판단으로 건너뜀 — 범위 조사: 테스트 파일만 고치는 작은 일이고, 같은 약점이 있는 자리를 본체가 직접 찾아 쟀다
- 모델 판단으로 건너뜀 — 맹점 조사: 테스트 파일만 고치는 작은 일이고 두 원인으로 보이는 조건을 일부러 만들어 확인했다
- 모델 판단으로 건너뜀 — 포화 판정: 두 원인으로 보이는 조건을 만들어 확인했고 남은 결정 둘은 설계에서 정하기로 했다(@S4)
- 모델 판단으로 건너뜀 — codex: 테스트 파일만 고치는 작은 일의 brief 이고, 설계문서 리뷰에서 codex 가 다시 본다
- 모델 판단으로 건너뜀 — 재비판: 나누지 않은 작은 일이고, 지적마다 근거를 본체가 레포에서 직접 확인했다

## 3. Steelman 원문

## 4. 게이트 실행 기록

## 5. 프로세스 로그

- round 1: a · b — 두 실패를 재현하고 같은 약점이 있는 테스트를 잰 뒤, 범위 하나 · 바깥 조사 · 남은 결정 둘을 물었다
- round 2: b — spec 하나로 할지 물었다
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/control_plane.py#STATUSLINE_BUDGET — 상태줄이 부르는 git 만 0.6초씩 늦추고 test_workspace_invariance.sh 를 돌리니 90개 중 3개가 실패했고 #533 의 세 줄과 같다. 출력은 「상태줄 — 시간 초과」
- 확인 RC2 — 확인 — plugins/spec-distill/tests/test_control_plane.sh#sl — 같은 조건에서 218개 중 68개 실패(시간을 재는 확인도 섞여 있다). test_default_branch.sh 는 43개 중 2개 실패
- 확인 RC3 — 확인 — plugins/spec-distill/tests/test_status_split_brief_without_roadmap.sh#cp_line — 같은 조건에서 17개 모두 통과. 종료 코드와 없어야 하는 글만 봐서 시간 초과를 알아채지 못한다
- 확인 RC4 — 확인 — plugins/spec-distill/tests/test_team_write.sh#miss_obj — git 2.54.0 의 커밋 뒤 자동 유지 보수는 .git/objects/17 폴더의 객체가 둘 이상이면 낱개 객체를 모두 묶는다. 작은 레포에 그 폴더의 객체를 0 · 1 · 2 · 3개 심어 재니 0 · 1개면 그대로, 2 · 3개면 방금 커밋한 블롭까지 낱개 파일이 사라졌다. 이 파일은 그 기능을 끄지 않고, 세 번 돌려 한 번 실패했다
- 확인 RC5 — 확인 — plugins/spec-distill/tests/conductor_branch_fixture.py#GIT_ENV — 같은 조건(3개)에서 maintenance.auto=false 면 묶이지 않고, gc.auto=0 만으로는 묶인다. 이 파일은 둘 다 끈다
- 확인 RC6 — 확인 — plugins/spec-distill/tests/fixtures/team_repo.sh#GIT_CONFIG_GLOBAL — test_team_tasks.sh 와 test_team_review_entry.sh 가 쓰는 레포이고 자동 유지 보수를 끄지 않는다. 낱개 객체를 치우는 quality-gates 의 test_compute_test_scope_candidates.sh 와 shared/tests/test_reclaim.py 도 끄지 않는다. test_conductor_ledger.py 의 그 케이스는 conductor_branch_fixture.py 의 StateRepoCopy 를 써서 이미 끈 환경에서 돈다
- 확인 RC7 — 확인 — plugins/spec-distill/tests/test_control_plane_parallel.py#DRIVER — 제품 코드를 바꾸지 않고 테스트 안에서만 STATUSLINE_BUDGET 을 300초로 바꿔 부르는 앞선 예

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한(열린 것 없음) · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 1건 · 열린 채 남은 항목 0건
- codex: 없음 — 모델 판단으로 건너뜀(테스트 파일만 고치는 작은 일의 brief 이고, 설계문서 리뷰에서 codex 가 다시 본다) · 웹: Claude doc-critic-web · codex 건너뜀
- degrade: codex 리뷰 없음(모델 판단으로 건너뜀) · 재비판 없음(모델 판단으로 건너뜀)

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ R1 선택:
  > 함께 고친다 — 제한 시간을 늘리고, 시간 초과가 나지 않았는지도 본다(test_status_split_brief_without_roadmap.sh)
- **S3** ☑ R1 선택:
  > 외부 선례 무관 — 이 레포의 테스트만 고치는 일이라 건너뛴다
- **S4** ☑ R1 선택:
  > 설계로 넘긴다 — 상태줄 제한 시간을 늘리는 방법과 git 자동 유지 보수를 끄는 자리를 설계에서 정하고, 확인 결과를 근거로 함께 넘긴다
- **S5** ☑ R2 선택:
  > spec 하나로 — 설계 하나와 PR 하나로 간다
- **S6** ☑ brief 리뷰 라운드 1 선택:
  > 고친다 — 목표를 좁힌다: 목표를 내용을 보는 확인과 git 객체 파일을 치우는 확인으로 좁히고, 시간을 재는 확인은 바쁠 때 여전히 실패할 수 있다고 위험에 적는다

## 7. 확산 원자료

## 8. 리뷰 결정

- D1.1 · r1 · adopt · a6484ced#r1.1 · "고친다 — 목표를 좁힌다" — 목표는 컴퓨터가 바빠도 이 테스트들이 헛실패하지 않는 것인데, 고칠 파일 두 개에는 걸린 시간을 재는 확인이 있고 그 확인은 고치지 않기로 했다. 그래서 두 파일은 고친 뒤에도 바쁠 때 헛실패할 수 있고, 목표와 범위가 서로 맞지 않는다.
- docreview 계수 — spec-distill-59ec298a/2026-12-26-false-failing-tests-brief-con-c808129e5cdbe6a6 r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-26-false-failing-tests-brief-con-c808129e5cdbe6a6 r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=2
- docreview 계수 — spec-distill-59ec298a/2026-12-26-false-failing-tests-brief-con-c808129e5cdbe6a6 r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
