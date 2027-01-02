---
type: context-audit
payload: 2026-12-27-cloud-session-handoff-brief-context.md
created_at: 2026-12-27
session_id: 952f0a82-f1a8-4447-8441-95fb8e62e6fd
source: spec-distill context-build
---

# 전체 테스트를 클라우드 Claude 세션에 맡기기 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).

## 1. Coverage Ledger

- floor:root_problem — closed — @S1 — 테스트 부하가 첫 이유(의도 기록 라운드 2 의 받은 답) · @S11
- floor:landscape — closed — @S4 · @S5 — GitHub 러너는 지금 고려하지 않는다
- floor:skepticism — closed — @S11 — 구현까지 맡기는 방향을 테스트만으로 바꿨다
- floor:blind_spot — closed — @S6 · @S7 — 맥 전용 확인은 빠진 것만 맥에서, 세션은 모두 새로
- floor:open_questions — closed — @S12
- derived:internal_research — closed — 레포 주장이 나왔다; @S6 · @S12
- derived:test_venue — closed — 모델이 필요 없는 전체 테스트를 어디서 돌리나 — 맥에서만 나는 실패의 확인 자리 포함; @S4 — GitHub 러너는 고려하지 않는다. 라운드 5 대로 클라우드 세션에서 돌린다
- derived:test_verdict — closed — 다른 컴퓨터에서 돌린 결과를 머지 판정으로 받는 길; @S12 — 테스트가 낸 출력과 커밋 번호로 확인
- derived:worker_env — closed — 클라우드 구현 담당자의 플러그인 · skill · 스크립트 · 환경; @S11 — 첫 버전은 전체 테스트만 클라우드에 맡긴다. 구현 · GitHub 앱 · main 보호는 하지 않는다
- derived:lifecycle — closed — 맡긴 일의 장부 · 끝남을 알아채기 · 비공식 읽기 도구가 막혔을 때; @S11 — 첫 버전은 전체 테스트만 클라우드에 맡긴다. 구현 · GitHub 앱 · main 보호는 하지 않는다
- derived:roundtrip — closed — 시작점과 결과가 빠짐없이 오가는지; @S11 — 첫 버전은 전체 테스트만 클라우드에 맡긴다. 구현 · GitHub 앱 · main 보호는 하지 않는다
- derived:exposure — closed — 올라가는 것과 돌아올 때 공개되는 것; @S11 — 첫 버전은 전체 테스트만 클라우드에 맡긴다. 구현 · GitHub 앱 · main 보호는 하지 않는다
- derived:plugin_boundary — closed — 새 플러그인과 spec-distill 의 경계 · 리더 없이 쓰기; @S12 — 작은 새 플러그인, 머지 단계는 깔려 있을 때만 쓴다

## 2. Budget

- 질문 라운드: 7 · agent dispatch: 2 · coverage-mapper 1 · codex 실호출: 0 (성공 0)
- 조사 호출 2/60 (장치별: 커버리지 1 · 맹점 1 · 반론 0 · 레포 조사 0 · 만든 조사 0 · 본체 직접 4)
- 사용자 종료(@S12) — 포화 판정 전
- 모델 판단으로 건너뜀 — codex: 나누지 않은 작은 일이고, 이어지는 설계 문서 검토가 codex 를 돌린다

## 3. Steelman 원문

## 4. 게이트 실행 기록

## 5. 프로세스 로그

- round 1: a · b — 전체 테스트를 어디서 돌릴지. GitHub 러너를 시험하다가 사용자가 빼기로 했다
- round 2: b — 맥 전용 확인과 세션 쓰는 법
- round 3: b — 코드 회수. GitHub 앱을 골랐다가 사용자가 다시 열어 구현을 범위에서 뺐다
- round 4: b — 네 가지로 범위 확정, 설계 하나로
- round 5: b — 문서 검토가 올린 결정 다섯(맥 셸 확인 · 중간 확인 · 맥 기록 · 테스트 환경 · 결과 확인)
- round 6: b — 문서 검토가 올린 결정 둘(셸 테스트의 범위 · 목표의 조건)
- round 7: b — 문서 검토가 올린 결정 하나(남는 도구 차이)와 추가 라운드를 열지 않기
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/merge_check.py#def make_copies — 주장과 일치: 사본 둘을 이 기계의 worktree 로 만들고 이 기계에서 돌린다. 다른 곳의 결과를 받는 인자가 없다
- 확인 RC2 — 확인 — plugins/spec-distill/scripts/merge_check.py#--test-command — 주장과 일치: 돌릴 명령은 바꿀 수 있고 --roadmap 은 필수다. --result 는 알림에만 쓴다
- 확인 RC3 — 확인 — plugins/spec-distill/scripts/merge_prep.py#def check_suite — 주장과 일치: 스위트 출력 파일의 머리 줄 커밋과 판정 줄을 결과 파일과 견준다
- 확인 RC4 — 미확인 — plugins/spec-distill/references/conductor-dispatch.md#### 세션 꼬리 — 머리 줄만 봤고 꼬리 글 전문을 아직 읽지 않았다
- 확인 RC5 — 확인 — plugins/spec-distill/references/conducting-step-1.md#돌고 있는 담당자의 원천은 둘이다 — 주장과 일치: 하니스 agent 목록과 hc 자식만 원천이고 원천에 없는 표 줄은 지운다
- 확인 RC6 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#리더가 끝나면 담당자도 끝난다 — 주장과 일치: 세션 담당자의 수명이 리더에 묶여 있다
- 확인 RC7 — 확인 — plugins/spec-distill/references/conducting-step-1.md#완료 표시는 일이 끝났다는 뜻이 아니다 — 주장과 일치: 턴이 끝난 것과 일이 끝난 것을 가른다
- 확인 RC8 — 확인 — plugins/spec-distill/references/conductor-remote.md#git 브랜치로 나르지 않는다 — 주장과 일치: 공개 원격에 사용자 말이 올라가지 않게 하는 규칙이 있다
- 확인 RC9 — 확인 — tools/suite/run-all.sh#정렬만 C 로 둔다 — 주장과 일치: macOS awk 의 차이를 따로 다룬다
- 확인 RC10 — 확인 — plugins/spec-distill/references/merge-order.md#기본 브랜치를 따로 테스트하지 않는다 — 주장과 일치: 머지 뒤 테스트는 끼어든 변경이 있을 때만 돈다
- 확인 RC11 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#quality-gates:quality-pipeline — 주장과 일치: 다른 플러그인이 skill 목록에 없으면 알리고 건너뛰는 선례다
- 확인 RC12 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#일의 종류마다 길 하나다 — 주장과 일치: 담당자의 길은 hc 세션과 하위 agent 뿐이다
- 확인 RC13 — 확인 — plugins/spec-distill/herdr/lookout/sessions.js#export function sessions — 주장과 일치: 세션 목록이 터미널 목록에서 시작한다
- 확인 RC14 — 확인 — docs/superpowers/specs/2026-12-10-lookout-status-board-design.md#AC15 — 주장과 일치: 화면은 세션에 입력을 보내지 않고 링크는 GitHub 주소만 연다
- 확인 RC15 — 확인 — plugins/spec-distill/tests/test_team_write.sh#local b="" prev — 주장과 일치: 선언만 한 변수를 다음 줄에서 읽는다. 77줄이 모두 이 때문인지는 확인하지 않았다
- 확인 RC26 — 확인 — shared/tests/test_nofollow_write.sh#bash32_fence — 맥에서 새 스크립트 첫 실행은 중앙값 225ms, 둘째 실행은 6–8ms(120개씩 두 번). 테스트 넷의 시간은 맥 78.9 · 54.8 · 49.8 · 3.6초, GitHub 리눅스 12.7 · 26.3 · 19.7 · 2.0초이고 그동안 새 파일 검사는 74 · 12 · 35 · 3회(가만히 있어도 6초에 4회)였다. 검사 한 번을 0.23초로 치면 각각 많아야 약 17 · 3 · 8 · 1초라 차이의 일부만 설명한다. 맥은 Chrome 등으로 바빴다(부하 28) [RC26 → 없음]
- 확인 RC16 — 확인 — plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh#확장은 bash 3.2 + `set -u` — 주장과 일치
- 확인 RC17 — 확인 — shared/tests/test_nofollow_write.sh#bash 3.2 펜스 empty 링크: fail 아님 — /bin/bash 를 부른다
- 확인 RC18 — 확인 — tools/suite/run_one.sh#if [ -z "$names" ] && [ "$rc" -eq 0 ]; then return 0; fi — 통과하면 출력을 싣지 않는다
- 확인 RC19 — 확인 — plugins/quality-gates/tests/test_qg_worktree_helper.sh#SKIP: 대소문자를 구분하는 파일시스템이라 — 두 곳, root 일 때 두 곳 더
- 확인 RC20 — 확인 — plugins/spec-distill/references/merge-order.md#선언 없이 레포 전체를 훑는 테스트와 — 주장과 일치
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/merge_check.py#알림에만 쓰고 판정에 쓰지 않는다 — 주장과 일치
- 확인 RC22 — 확인 — plugins/spec-distill/scripts/merge_prep.py#_SUITE_HEAD_RE — 머리 줄에 OS 가 없다
- 확인 RC23 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#**단계마다 새 세션.** — 주장과 일치
- 확인 RC24 — 확인 — plugins/spec-distill/references/conducting-step-1.md#표에 있는데 원천에 없는 줄은 지우고 — 주장과 일치
- 확인 RC25 — 확인 — plugins/spec-distill/scripts/merge_check.py#repo_defaults.default_branch(str(root)) — 못 찾으면 3 으로 멈춘다. origin 없는 세션에서 돌려 보지는 않았다

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 8건 · 열린 채 남은 항목 0건. 3라운드의 결정 하나와 고침 셋은 반영했으나 리뷰가 다시 확인하지 않았다(사용자가 추가 라운드를 열지 않기로 했다). 218e3644#r3.1 은 리뷰어가 적은 고칠 자리(#5-기각-blind-spots)가 문서의 앵커(#5-기각--blind-spots)와 달라 원장에는 막힘으로 남았고, 내용은 §5 에 반영했다
- codex: 없음 — 모델 판단으로 건너뜀 · 웹: Claude doc-critic-web · codex 부재
- degrade: 입력 묶음을 dispatch 글에 붙이지 않고 같은 내용의 파일로 주어 리뷰어가 읽었다

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ R1 답:
  > "시험해 보기 — 공개 저장소에 시험 브랜치를 올려 GitHub 의 맥과 리눅스에서 전체 테스트를 한 번씩 돌리고, 결과를 받으면 브랜치를 지우고 클라우드 세션과 견줘 다시 묻는다"
- **S3** 🗣 R1 답:
  > "깃허브는 돈이 들수도 있자나"
- **S4** 🗣 R1 답:
  > "일단 고려 하지 말자"
- **S5** 🗣 R1 답:
  > "나중에 필요해지면 고려"
- **S6** ☑ R2 답:
  > "빠진 것만 맥에서 — 클라우드가 건너뛴 테스트 이름을 결과에 함께 적고, 머지 전에 그 테스트 파일만 맥에서 돌린다"
- **S7** ☑ R2 답:
  > "모두 새로 띄우기 — 테스트도 구현도 매번 새 세션에서 한다"
- **S8** ☑ R3 답:
  > "GitHub 앱을 devbrew에만 — Claude GitHub 앱을 devbrew 저장소에만 설치해 클라우드가 작업 브랜치를 올리고 맥이 받는다"
- **S9** 🗣 R3 답:
  > "이전 깃허브 앱에 대한거 이상한데"
- **S10** 🗣 R3 답:
  > "그렇게 까지 가야하나"
- **S11** 🗣 R3 답:
  > "그래, 그리고 너무 복잡하게 가는건 아니지?"
- **S12** ☑ R4 답:
  > "그래 — 네 가지(리눅스에서 실패하는 테스트 고치기 · 건너뛴 테스트 표시 · 작은 새 플러그인 · 머지 단계 연결)로 범위를 확정하고 추가 조사 없이 정리 문서를 쓴다"
- **S13** ☑ R4 답:
  > "설계 하나로 — 설계 문서와 승인은 한 번으로 하고, 작업은 테스트 고치기 PR 과 나머지 PR 로 차례로 올린다"
- **S14** ☑ R5 답:
  > "맥에서 함께 돌리기 — 맥의 셸에 기대는 테스트가 리눅스에서는 건너뜀이라고 적게 고쳐, 건너뛴 목록에 올라 맥에서 돌게 한다"
- **S15** ☑ R5 답:
  > "재 보고 나서 만들기 — 첫 PR 뒤에 클라우드에서 시간과 사용량을 다시 재고, 미리 적어 둔 기준을 넘을 때만 플러그인과 머지 연결을 만든다"
- **S16** ☑ R5 답:
  > "설계에서 정하기 — 만들지 않을 것은 자동 보관만 남기고, 맥 기록을 첫 버전에 넣을지는 설계에 넘긴다"
- **S17** ☑ R5 답:
  > "공식 설정을 먼저 쓰기 — 클라우드 환경의 설치 스크립트를 후보로 더하고, 일반 계정으로 테스트를 돌리는 것까지 되는지 설계에서 확인한다"
- **S18** ☑ R5 답:
  > "목표로 정하기 — 클라우드 결과는 클라우드 Claude 의 설명이 아니라 테스트가 낸 출력과 커밋 번호로 확인한다"
- **S19** 🗣 R6 답:
  > "1, 다만 고정은 말고"
- **S20** ☑ R6 답:
  > "조건 붙이기 — 플러그인과 머지 연결 두 목표에 「다시 잰 값이 기준을 넘으면」 을 붙인다. 테스트 고치기와 건너뛴 이름 표시는 조건 없이 남는다"
- **S21** ☑ R7 답:
  > "받아들이고 적어 두기 — bash 판을 맞춰도 남는 맥과 리눅스의 도구 차이는 받아들이고 위험으로 적는다. 고친 파일에 관련된 맥 테스트로 걸러지는 만큼만 거른다"

## 7. 확산 원자료

- «cc-web» — https://code.claude.com/docs/en/claude-code-on-the-web — 띄우기 · 업로드 · 한도 공유
- «cc-tools» — https://code.claude.com/docs/en/tools-reference — 백그라운드 명령 시간 제한
- «cc-env» — https://code.claude.com/docs/en/cloud-environments — VM 이 멈추고 회수되는 조건
- «usage-promo» — https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion — 절반만 계산되는 기간
- «cc-plugins» — https://code.claude.com/docs/en/plugins/loading — 계정 플러그인의 동기화
- «gh-billing» — https://docs.github.com/en/billing/concepts/product-billing/github-actions — 공개 · 비공개 저장소의 요금
- «repo» — https://github.com/jeonghok/devbrew — 레포 주장(RC 번호)의 출처

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.1 · "맥에서 함께 돌리기 (Recommended)" — D7 은 「건너뛴」 테스트만 맥에서 다시 돌리는데, 레포에는 건너뛰지 않고 리눅스의 bash 5 로 조용히 통과하는 bash 3.2 확인이 있어 이 결정만으로는 맥 전용 확인이 메워지지 않는다(문서는 OQ2 를 해결로 닫았다).
- D1.2 · r1 · adopt · 402da1b4#r1.1 · "재 보고 나서 만들기 (Recommended)" — D10 · D11 은 네 가지를 모두 만드는 것으로 정했지만, 옮길 만한지(OQ7)는 첫 PR 뒤에야 잴 수 있고 그 결과로 나머지를 멈추거나 바꾸는 지점이 없다.
- D1.3 · r1 · adopt · 0fbd6ae3#r1.2 · "설계에서 정하기 (Recommended)" — Non-goal 「클라우드 세션의 장부와 자동 보관」 이 S12 를 근거로 들지만 S12 에는 장부 이야기가 없고, 사용자는 라운드 3 · 6 에서 맥에 기록을 남기는 쪽을 받아들였다.
- D1.4 · r1 · adopt · b73addba#r1.1 · "공식 설정을 먼저 쓰기 (Recommended)" — OQ6(매번 새 세션의 테스트 환경 갖추기)에는 Claude Code 의 공식 기능이 이미 있는데 §4 조사에 빠져 있어, C3(있는 기능은 새로 만들지 않는다)과 어긋난 설계로 갈 수 있다.
- D1.5 · r1 · adopt · 0fbd6ae3#r1.1 · "목표로 정하기 (Recommended)" — Goal 「결과는 클라우드 세션의 설명이 아니라 테스트가 낸 출력과 커밋 번호로 확인한다」 가 S12 를 근거로 들지만, S12 에도 다른 사용자 줄에도 이 말이 없다.
- D2.6 · r2 · adopt · abf668a4#r2.1 · "1, 다만 고정은 말고" — D19 의 「맥의 셸에 기대는 테스트」 는 어디까지인지 정해져 있지 않다. 스위트는 셸 테스트를 모두 `bash` 로 띄우고 이 맥의 `bash` 는 3.2 라서, 넓게 읽으면 셸 테스트 거의 전부가 맥으로 돌아오고(C4 · D16 과 충돌), 좁게 읽으면 나머지 셸 테스트는 리눅스의 새 bash 로만 통과해 K1 이 그대로 남는다.
- D2.7 · r2 · adopt · 30e53be6#r2.1 · "조건 붙이기 (Recommended)" — §1 의 Goal 둘(새 플러그인을 만든다 · 머지 단계가 클라우드 결과를 쓴다)은 조건 없이 적혀 있는데, 사용자는 S15 에서 다시 잰 값이 기준을 넘을 때만 만들기로 했다.
- D3.8 · r3 · adopt · abf668a4#r3.1 · "받아들이고 적어 두기 (Recommended)" — D22 대로 클라우드에 맥과 같은 판의 bash 를 깔아도 맥에서만 나는 실패의 일부는 그대로 남는다. 맥의 awk · sed · grep 은 리눅스 것과 다르게 동작하고, /bin/bash 를 경로로 부르는 테스트와 스크립트는 PATH 앞에 깐 bash 를 쓰지 않는다. 이 나머지를 위험으로 적고 받아들이는 길과, 맥에서 돌릴 테스트에 더하는 길이 있는데 문서는 OQ2 를 해결로 닫았다.
- docreview 계수 — spec-distill-59ec298a/2026-12-27-cloud-session-handoff-brief-c-09e23fbd34c486ff r1: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-27-cloud-session-handoff-brief-c-09e23fbd34c486ff r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-27-cloud-session-handoff-brief-c-09e23fbd34c486ff r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
