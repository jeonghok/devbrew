---
type: context-audit
payload: 2026-12-23-consumer-principles-brief-context.md
created_at: 2026-12-23
session_id: feb7342c-80e6-4579-80ca-45fc230c8f5a
source: spec-distill context-build
---

# 소비 레포에서 따르는 두 원칙 — Context Audit

> 과정 기록이다. 다음 단계가 읽는 산출물은 payload 다.

## 1. Coverage Ledger

- floor:root_problem — closed — 원문과 「요청 범위를 넘으면 멈추고 묻는다」 (@S1 · @S4)
- floor:landscape — closed — 있는 것을 가리키고 빈 곳만 쓴다 (@S2)
- floor:skepticism — closed — steelman 0건, payload §5 의 검토 항목. 임시 예외를 다시 물어 없앴다 (@S8)
- floor:blind_spot — closed — 모델 판단으로 건너뜀 — 글 몇 곳을 고치는 일이고 첫 조사가 실패할 자리를 이미 냈다 (@S9)
- floor:open_questions — closed — 남은 결정을 설계로 넘긴다 (@S9)
- derived:internal_research — closed — 내부(레포) 조사 축; 레포 주장에 기댄 결정 (@S3 · @S7)
- derived:cause_attribution — closed — 증상만 막은 수정을 재비판에서 살려 두는 조건; 남은 실패를 댈 때만 막는다 (@S3)
- derived:temporary_fix_disclosure — closed — 임시 표시의 자리; 남기지 않는다 (@S5)

## 2. Budget

- 질문 라운드: 3 · agent dispatch: 5 · coverage-mapper 1 · codex 실호출: 2 (성공 2)
- 조사 호출 1/60 (장치별: 커버리지 1 · 맹점 0 · 반론 0 · 레포 조사 0 · 만든 조사 0 · 본체 직접 3)
- 모델 판단으로 건너뜀 — 맹점 조사: 글 몇 곳을 고치는 일이고 첫 조사가 실패할 자리를 이미 냈다(사용자 동의 S9)
- 모델 판단으로 건너뜀 — 포화 판정: 남은 결정은 어느 글에 실을지 하나이고 설계에서 파일을 읽으며 정한다(사용자 동의 S9)
- 모델 판단으로 건너뜀 — 재비판: 마지막 라운드의 지적 여덟을 레포 글과 직접 대조해 모두 맞았고 물리는 지적이 없다. 앞 라운드에는 재비판이 돌았다

## 3. Steelman 원문

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-23) — web: enabled
- check_verbatim_coverage.py — exit 0 (2026-12-23)

## 5. 프로세스 로그

- round 1: path (a) + (b) — 첫 조사와 레포 주장 스물둘 확인, 싣는 법 · 막는 조건 · 범위를 넘을 때(S2 · S3 · S4)
- round 2: path (b) — 임시 표시 · 효과 확인 · 순서(S5 · S6 · S7). 웹 근거 둘을 원문으로 다시 확인
- round 3: path (b) — 임시 예외를 없애고 조사를 마침(S8 · S9)
- 대체됨 — 원래: 임시 처방이라고 밝힌 변경은 막지 않고 참고 의견으로 남긴다(기록 라운드 2 의 Q5) / 재결정: 예외 없이 막는다(S8) / 근거: S5
- 확인 RC1 — 확인 — plugins/spec-distill/references/existing-first.md#설계문서의 `## 있는 것 검토` 절을 쓸 때 따른다 — 주장과 일치
- 확인 RC2 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#**있는 것 먼저.** — 주장과 일치
- 확인 RC3 — 반증 — plugins/spec-distill/skills/context-build/SKILL.md#(d) **ontological** — 줄은 있지만 같은 절 아래에 「경로 (a) 로 찾을 수 있는 것은 묻기 전에 먼저 찾아」 가 있어, 코드로 찾을 수 있는 원인까지 질문이 된다는 주장은 틀렸다. 처음에는 확인으로 적었고 brief 리뷰가 잡았다
- 확인 RC4 — 확인 — plugins/quality-gates/references/review-criteria.md#막는 지적(CRITICAL · IMPORTANT)은 아래 셋 중 하나일 때만이다 — 주장과 일치
- 확인 RC5 — 확인 — plugins/quality-gates/references/recritic-code-profile.md#**B — 이 변경이 도입했는가.** — 주장과 일치
- 확인 RC6 — 확인 — plugins/quality-gates/references/recritic-code-profile.md#**E — 처방이 이 변경의 범위를 넘는가.** — 프로필 글은 주장과 일치. 테스트 줄 번호는 보지 않았다
- 확인 RC7 — 확인 — plugins/quality-gates/scripts/build_codex_prompt.py#PROMPT_TEMPLATE — 주장과 일치
- 확인 RC8 — 확인 — plugins/quality-gates/scripts/discover-spec.sh#emit "spec-trailer" — 주장과 일치
- 확인 RC9 — 확인 — plugins/quality-gates/scripts/discover-spec.sh#범위 모드 — PR 본문 안 읽음 — 주장과 일치
- 확인 RC10 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#that tells a reviewer what to report, skip, or downgrade — 주장과 일치
- 확인 RC11 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#reviewers cannot read the plugin cache path — 주장과 일치
- 확인 RC12 — 확인 — plugins/spec-distill/references/docreview-profiles/design-doc.md### 층 1 `overdesign` — 설계자 시선 — 주장과 일치
- 확인 RC13 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#설계문서 ## 있는 것 검토 절이 고른 것을 실제로 썼는지 — 주장과 일치. 테스트가 글자를 무는지는 보지 않았다
- 확인 RC14 — 확인 — plugins/spec-distill/skills/epic-conductor/references/merge-prep.md#`superpowers:systematic-debugging` 으로 원인을 찾아 고치거나 이유를 적는다 — 주장과 일치
- 확인 RC15 — 확인 — plugins/spec-distill/references/trivia-escape.md#**그대로** — 다음 안내를 내고 진행하지 않는다 — 주장과 일치
- 확인 RC16 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E6 — 원칙이 내려가고 올라가는 길 — 주장과 일치. 지금 상태는 RC21
- 확인 RC17 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#### E3 — 도표와 같은 이해 — 예약 줄이 주장과 일치
- 확인 RC18 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md#「더 낫다」 의 기준 — 주장과 일치
- 확인 RC19 — 확인 — docs/superpowers/specs/2026-12-19-principles-flow-design.md#플러그인이 까는 HANDBOOK 틀에 devbrew 원칙을 넣지 않는다(C12) — 브랜치 origin/feature/principles-flow 에서 읽었고 주장과 일치. 84–89행은 보지 않았다
- 확인 RC20 — 확인 — docs/testing.md#글자를 그대로 대조하는 확인은 행동을 정하는 문장에 둔다 — 주장과 일치
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/control_plane.py#show --tasks — `control_plane.py show --tasks <conductor-context-economy 로드맵>` 을 돌린 값: E2 일부 머지 3/4 · E4 일부 머지 4/6 · E5 대기 · E6 계획(2026-12-23)
- 확인 RC22 — 확인 — plugins/spec-distill/references/epic-handoff.md#있는 것 검토 — 열린 PR 496(feature/leader-wording)이 conductor-dispatch.md · epic-handoff.md · spec-review SKILL.md 를 고친다(`gh pr list` 로 확인, 2026-12-23). 뒤에 `gh pr diff 496` 으로 다시 봐 qg-review.md 와 quality-gates 쪽 몇 파일도 고치는 것을 더했다
- 확인 RC23 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#묻지 않고 구현 길로 돌려보낸다 — 주장과 일치. qg 만 부른 경우는 quality-pipeline SKILL 의 흐름도로 확인
- 확인 RC24 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Report findings this change caused — 주장과 일치
- 확인 RC25 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#**고치지 않은 막는 지적.** — 주장과 일치
- 확인 RC26 — 확인 — plugins/spec-distill/scripts/qg_review_state.py#NEXT_ROWS — R7d 가 「돌려보낸다」 이고 USER_LEFT 값이 있다. 주장과 일치

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 라운드 1 은 게이트가 막은 채 열려 리뷰어가 돌지 않았다. 실제 리뷰는 라운드 2 와 3 이다
- 결정: `## 8. 리뷰 결정` 8건 · 열린 채 남은 항목 7건(402da1b4#r3.1 · abf668a4#r3.2 · 1677e331#r3.1 · 1677e331#r3.2 · 54d639fc#r3.1 · 9b7056b0#r3.1 · eb353eb4#r3.1) — 일곱 모두 문서에 반영했고, 추가 라운드를 열지 않아 리뷰어가 반영을 다시 보지 않았다. 다섯 fix 는 고치기 전 확인(check-intent)을 거치지 않고 고쳤다
- codex: 있음 · 웹: Claude doc-critic-web · codex 켜짐
- degrade: 라운드 3 재비판 건너뜀(모델 판단) — 지적은 본체가 레포 글과 대조했다

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ R1 선택 (원칙 문장을 싣는 법):
  > "있는 것을 가리키고 빈 곳만 쓴다 (Recommended) — 두 글은 그대로 부르고, 빠진 부분만 짧게 새로 쓴다"
- **S3** ☑ R1 선택 (qg 가 막는 조건):
  > "남은 실패를 구체로 보일 때만 (Recommended) — 같은 원인으로 아직 실패하는 입력이나 경로를 대야 막는다"
- **S4** ☑ R1 선택 (범위를 넘을 때):
  > "멈추고 묻는다 (Recommended) — 원인과 근본 해결안을 보이고 어디까지 할지 묻는다"
- **S5** 🗣 R2 답 (임시 표시 자리):
  > "남기지 말까 변명만 할거 같은데"
- **S6** ☑ R2 선택 (효과 확인):
  > "작은 예제 세 가지 (Recommended) — 증상만 막은 수정 · 원인을 고친 수정 · 임시라고 밝힌 수정을 만들어 qg 가 다르게 판정하는지 본다"
- **S7** ☑ R2 선택 (진행 순서):
  > "qg 먼저, 나머지는 뒤에 (Recommended) — 설계는 하나로 쓰고 PR 을 둘로 나눈다. qg 는 바로 고치고 겹치는 파일은 앞선 작업이 머지된 뒤 고친다"
- **S8** ☑ R3 선택 (임시 예외):
  > "예외 없이 막는다 (Recommended) — Claude 가 스스로 빠져나갈 문구가 없다. 급해서 그대로 내보낼지는 qg 결과를 본 사용자가 정한다"
- **S9** ☑ R3 선택 (조사 마치기):
  > "조사를 마친다 (Recommended) — 어느 글에 실을지는 설계로 넘기고, 맹점 조사와 조사 충분성 판정은 건너뛴다"
- **S10** ☑ 리뷰 게이트 선택 (급할 때 묻는 시점):
  > "고친다 — 급하다고 했을 때만 묻기 (Recommended) — qg 의 차단 판정은 유지하고, 긴급 배포를 요청한 경우에만 자동 수정 전에 그대로 내보낼지 묻는다"
- **S11** ☑ 리뷰 게이트 선택 (임시 표시의 뜻):
  > "고친다 — 시키지만 않기 (Recommended) — 표시를 의무로 요구하지 않는다. 자발적으로 표시해도 qg 의 차단 판정에는 영향을 주지 않는다"
- **S12** ☑ 리뷰 게이트 선택 (외부 리뷰어 지시):
  > "고친다 — 고칠 자리 넷으로 (Recommended) — 기준 글 · 재비판 관문 · codex 지시 · 외부 리뷰어 지시를 설계에 넘긴다"
- **S13** ☑ 리뷰 게이트 선택 (조사 정정):
  > "고친다 — 고칠 후보에서 빼기 (Recommended) — 컨텍스트 쌓기의 근본 원인 줄은 먼저 찾으라는 줄이 같은 절에 있어 고칠 후보에서 뺀다"
- **S14** ☑ 리뷰 게이트 선택 (줄인 범위의 자동 수정):
  > "고친다 — 정한 범위 안에서만 자동 수정 (Recommended) — 담당자는 사용자가 정한 범위 안에서만 고친다. 근본 해결이 그 범위를 넘으면 차단 판정을 유지하고, 못 고친 이유와 함께 기존 사용자 결정 절차로 돌려보낸다"
- **S15** ☑ 리뷰 게이트 선택 (급할 때 머지 관문):
  > "고친다 — 스크립트가 답을 받게 (Recommended) — 그대로 내보내기로 하면 기존 스크립트가 답과 남긴 지적을 기록하고, 그 지적 때문에 머지 준비가 막히지 않게 한다. qg 의 차단 판정과 다른 머지 조건은 유지한다"

## 7. 확산 원자료

- «superpowers» — https://github.com/obra/superpowers — 라이선스 · 유지 · 쓰임, 설치본의 systematic-debugging
- «레포» — 이 레포의 파일 — 항목마다 경로를 적었고 확인 줄은 §5 에 있다
- «team-atlanta» — https://team-atlanta.github.io/blog/post-patch-2026-ensemble/ — 틀린 패치의 유형별 수
- «google-emergencies» — https://google.github.io/eng-practices/review/emergencies.html — 긴급 변경의 리뷰
- «google-standard» — https://google.github.io/eng-practices/review/reviewer/standard.html — 승인 기준(본체가 원문을 다시 확인하지 못함)

## 8. 리뷰 결정

- D2.1 · r2 · adopt · abf668a4#r2.2 · "고친다 — 급하다고 했을 때만 묻기" — 급한 변경을 그대로 내보낼지는 사용자가 정하기로 했지만 현재 지휘자는 막는 지적을 받으면 묻지 않고 수정을 시작한다. 사용자에게 결정 기회를 줄 시점을 정해야 한다.
- D2.2 · r2 · adopt · ea3cd3f2#r2.1 · "고친다 — 시키지만 않기" — 임시 처방 표시를 의무로 두지 않는 것과 표시 자체를 남기지 않는 것은 다르지만 문서는 두 뜻을 모두 해결된 결정으로 적었다.
- D2.3 · r2 · adopt · 27d0b627#r2.1 · "고친다 — 고칠 자리 넷으로" — 증상만 막은 수정을 못 찾을 위험을 codex 한쪽에만 적었는데, Claude 쪽 외부 리뷰어도 「이 변경이 일으킨 문제만 보고하라」 는 지시를 받아 원래 있던 원인이 남은 것을 보고하지 않을 수 있다.
- D2.4 · r2 · adopt · b73addba#r2.1 · "고친다 — 고칠 후보에서 빼기" — 컨텍스트 쌓기가 코드로 찾을 수 있는 버그 원인까지 사용자에게 묻게 한다고 적고 고칠 후보로 올렸지만, 같은 절이 코드에서 찾을 수 있는 것은 묻기 전에 먼저 찾으라고 이미 말한다.
- D2.5 · r2 · adopt · abf668a4#r2.3 · "예외 없이 막는다 (컨텍스트 쌓기 라운드 3 의 답 — 그 선택지 설명에 「작게 고치기로 이미 정한 경우에도 qg 가 한 번 더 막습니다」 가 있었다. 이 게이트에서 다시 묻지 않았다)" — 근본 해결이 너무 커서 사용자가 「이번에는 여기까지만」 이라고 범위를 줄인 수정도, 남은 실패가 보이면 품질 게이트가 다시 막는다 — 범위를 묻는 결정과 예외 없이 막는 결정이 같은 변경에서 부딪친다 (D5 · D8).
- D3.6 · r3 · adopt · abf668a4#r3.2 · "고친다 — 정한 범위 안에서만 자동 수정" — 사용자가 수정 범위를 줄였는데 같은 원인의 실패가 남으면, 긴급하지 않은 경우의 자동 수정 지시와 사용자가 정한 범위가 충돌한다. 자동 수정에도 기존 범위 제한을 그대로 적용할까?
- D3.7 · r3 · reject · abf668a4#r3.1 · "고친다 — 정한 범위 안에서만 자동 수정 (같은 질문에 함께 보인 다른 길 「자동 수정 전에 먼저 묻기」 는 고르지 않았다)" · supersedes D2.5 — 근본 해결이 너무 커서 사용자가 「이번에는 여기까지만」 이라고 정한 수정도, 급하다고 말하지 않았으면 품질 게이트가 막은 뒤 묻지 않고 자동 수정에 들어간다 — 사용자가 정한 범위를 자동 수정이 말없이 넓힐 수 있다 (D5 · D8 · D13).
- D3.8 · r3 · adopt · 402da1b4#r3.1 · "고친다 — 스크립트가 답을 받게" — 긴급 배포를 선택해도 현재 머지 관문은 첫 차단 직후 그 답을 받아들일 수 없다. 사용자 결정을 기록하고 머지 준비로 넘어가도록 기존 상태 관리 스크립트까지 고칠까?
- docreview 계수 — spec-distill-59ec298a/2026-12-23-consumer-principles-brief-con-b7efe453af8f17d8 r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=7
- docreview 계수 — spec-distill-59ec298a/2026-12-23-consumer-principles-brief-con-b7efe453af8f17d8 r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
