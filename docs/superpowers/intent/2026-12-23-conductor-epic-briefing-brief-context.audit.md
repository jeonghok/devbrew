---
type: context-audit
payload: 2026-12-23-conductor-epic-briefing-brief-context.md
created_at: 2026-12-23
session_id: 1f2e661b-90ff-4f06-8dd7-562098c53d9b
source: spec-distill context-build
---

# 설계 전에 지휘자가 에픽을 설명하기 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).

## 1. Coverage Ledger

- floor:root_problem — closed — 사용자 원문과 설명 예시를 읽고 고른 답 (@S1 · @S2)
- floor:landscape — closed — 바깥 사례를 찾아보고 가져올 것을 골랐다 (@S4 · @S5)
- floor:skepticism — closed — 되풀이 위험을 보고 방향을 지켰다. steelman 0건 (@S6)
- floor:blind_spot — closed — 모델 판단으로 건너뜀 — 지시 문서 몇 곳에 설명하는 때를 더하는 작은 일이라 본체가 읽은 사실로 위험을 적는다
- floor:open_questions — closed — 더 정할 것이 없다 (@S7)
- derived:internal_research — closed — 내부(레포) 조사 축; 레포 사실을 보고 고치는 순서를 골랐다 (@S3)

## 2. Budget

- 질문 라운드: 2 · agent dispatch: 1 · coverage-mapper 0 · codex 실호출: 3 (성공 2)
- 조사 호출 1/60 (장치별: 커버리지 0 · 맹점 0 · 반론 0 · 레포 조사 0 · 만든 조사 1 · 본체 직접 2)
- 모델 판단으로 건너뜀 — 포화 판정: 지시 문서 몇 곳을 고치는 작은 일이고 열린 결정이 모두 사용자 답으로 풀렸다
- 모델 판단으로 건너뜀 — 범위 조사: 지시 문서 몇 곳에 설명하는 때를 더하는 작은 일이고 닿는 자리를 의도 맞추기에서 이미 훑었다
- 모델 판단으로 건너뜀 — 맹점 조사: 지시 문서 몇 곳을 고치는 작은 일이라 본체가 읽은 사실과 바깥 조사 한 건에서 위험을 적었다

## 3. Steelman 원문

## 4. 게이트 실행 기록

## 5. 프로세스 로그

- round 1: a · b — 설명 예시를 보이고 설명 내용 · 순서 · 바깥 조사를 정했다
- round 2: a · b — 바깥 조사 결과를 보이고 가져올 것 · 되풀이를 정했다. 분해 판단은 「spec 하나로」
- round 3: b — 문서 리뷰 1라운드의 지적 넷을 보이고 다른 지휘 방식 · 지시 문서의 범위 · 첫 메시지와의 겹침 · 나머지 다섯 자리를 정했다
- round 4: b — 문서 리뷰 2라운드의 지적 다섯을 보이고 질문이 없는 자리 · 시작 줄 · 팀 형식의 순서 · 되풀이하지 않기를 적을 곳 · 첫 메시지의 모양을 정했다
- round 5: b — 문서 리뷰 3라운드의 지적 하나를 보이고 걸음표도 함께 고치기로 정했다. 추가 리뷰는 열지 않기로 했다
- 확인 RC1 — 확인 — plugins/spec-distill/references/conducting-step-3.md#판단 — 묶음을 입력으로 brainstorming 을 부르고, 그 앞에 사용자에게 에픽을 설명하라는 문장은 없다
- 확인 RC2 — 확인 — plugins/spec-distill/references/conducting-step-2.md#기본값 — 배경을 붙여 묻는 자리는 흐름 승인 · 감사 · 계획 검토 · 옮긴 질문 · spec 승인이고 brainstorming 의 질문은 뺀다
- 확인 RC3 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#4. 고치기 · 승인 — 승인 질문 전에 보이는 것은 분해안 표와 번호 세기 출력이다
- 확인 RC4 — 확인 — plugins/spec-distill/references/redecompose.md#3. 영향 보이기 — 바뀌는 것을 표로 보이고 질문으로 간다
- 확인 RC5 — 확인 — plugins/spec-distill/references/conducting-resume.md#끊기 좋은 자리 — 오래 쉬었다 돌아온 첫 턴에는 이어 갈지 새로 시작할지를 말한다
- 확인 RC6 — 확인 — plugins/spec-distill/references/conducting-step-5.md#판단 — 머지 명령 줄만 준비하고 머지는 사용자가 한다
- 확인 RC7 — 확인 — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md#E8 — E8 이 지휘 문서, E9 가 context-build, E10 이 roadmap-draft 의 화면 글 지시를 걷는다. 무엇을 언제 묻고 알리는지는 남긴다. E8 은 PR #506 으로 열려 있고 E9 · E10 브랜치는 원격에 없다(2026-12-23)
- 확인 RC8 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#E4 — 리뷰 넷(승인과 머지 포함)의 배경을 보이는 꼴과 자리를 E4 가 맡는다
- 확인 RC9 — 확인 — plugins/spec-distill/references/conducting-step-2.md#배경을 붙여 묻는 것은 리더가 정할 질문 — brainstorming 의 질문은 brainstorming 의 모양에 맡긴다
- 확인 RC10 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#보이기 — 지휘 소식은 brainstorming 메시지에 얹지 않고 따로 보인다. 배경 설명이 지휘 소식에 드는지는 적혀 있지 않다
- 확인 RC11 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#사람 자리 — 옮긴 질문에는 배경을 먼저 쓰는 규칙이 있고 이해를 확인하는 절차는 없다
- 확인 RC12 — 확인 — plugins/spec-distill/references/conducting-manual.md#흐름과 설계 — 손으로 지휘할 때도 리더 세션이 brainstorming 의 질문을 맡고, 그 앞에 에픽을 설명하라는 문장은 없다
- 확인 RC13 — 확인 — plugins/spec-distill/references/conducting-team.md#사용자 자리 다섯 — 「방향 확인」 은 과제를 받으면 바로 시작하지 않고 대응표와 찾은 것을 먼저 보이는 자리다
- 확인 RC14 — 확인 — plugins/spec-distill/references/epic-handoff.md#에픽 넘김 줄 — 기본 형식과 팀 형식의 줄 모두 brainstorming 을 시작하라는 말로 열리고, 그 앞에 설명하라는 문장은 없다
- 확인 RC15 — 확인 — plugins/spec-distill/references/walk-table.md#설계 흐름 — 「방향 확인」 의 작업 방식 칸이 superpowers:brainstorming 이고, conducting-team.md 는 걸음표와 다르면 걸음표를 따르라고 한다

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 10건 · 열린 채 남은 항목 0건. 3라운드의 지적 둘(걸음표 · 한눈에 절)은 문서에 반영했고, 반영한 문장은 다시 리뷰하지 않았다
- codex: 1 · 2라운드 있음, 3라운드 없음 — exit_nonzero(사용 한도) · 웹: Claude doc-critic-web · codex 켜짐
- degrade: codex:3라운드 실패(사용 한도)
- 2라운드 재비판자가 인용을 확인하다가 이 파일을 열어 앞 라운드의 결정을 보았다. 그 라운드의 재비판은 완전히 가려진 판정이 아니다

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ 선택 (설명에 담을 것):
  > "이대로 충분하다 — 설명에 다섯 가지를 담고 길이는 에픽에 맞춰 지휘자가 정한다"
- **S3** ☑ 선택 (같은 파일을 고치는 다른 일):
  > "지휘 문서만 기다린다 (권장) — #506 과 #507 이 머지되면 여섯 자리를 한 번에 고친다. E9 · E10 은 기다리지 않고 그쪽 세션에 알린다"
- **S4** ☑ 선택 (바깥 사례 조사):
  > "찾아본다 — 설계 전에 사람에게 배경을 설명하는 방식을 다른 도구에서 찾아본다"
- **S5** ☑ 선택 (바깥에서 가져올 것 · 여럿 고름):
  > "확인한 것과 짐작을 나눠 적기 (권장) · 추천은 나중에 말하기 (권장)"
- **S6** ☑ 선택 (되풀이되는 설명):
  > "새로 알아야 할 것만 (권장) — 여섯 자리에 모두 두되 앞에서 이미 설명한 것은 짧게 짚고 달라진 것 위주로 말한다"
- **S7** ☑ 선택 (남은 결정):
  > "없다 — 설계 전에 더 정하거나 알아볼 것이 없다"
- **S8** ☑ 선택 (다른 방식으로 지휘할 때):
  > "고친다 — 세 방식 모두 설명 (권장) — 손으로 지휘하는 절차에도 같은 설명을 넣고, 팀 형식은 「방향 확인」이 설명을 겸하게 한다"
- **S9** ☑ 선택 (지시 문서에 적을 범위):
  > "고친다 — 때와 내용만 적기 (권장) — 지시 문서에는 언제 설명하는지, 다섯 가지 내용, 기다리기만 적는다. 방식 세 가지는 설계문서에 바람으로만 남는다"
- **S10** ☑ 선택 (설계 대화 첫 메시지와의 겹침):
  > "고친다 — 배경은 앞 설명에서만 (권장) — 설명하고 기다리는 것은 그대로 두고, 설계 대화의 첫 메시지는 한두 줄 확인과 첫 질문으로 간다"
- **S11** ☑ 선택 (나머지 다섯 자리):
  > "고친다 — 질문과 함께 보이기 (권장) — 그 자리의 결정에 필요한 배경만 기존 질문과 같은 차례에 보인다. 따로 멈추지 않는다"
- **S12** ☑ 선택 (질문이 없는 자리):
  > "고친다 — 안내에 붙이기 (권장) — 머지에서는 명령을 건넬 때, 이어 가는 대화에서는 재개 안내에 배경을 붙인다. 설명하려고 질문이나 멈춤을 새로 만들지 않는다"
- **S13** ☑ 선택 (직접 연 세션에서 진행할 때):
  > "고친다 — 시작 줄에도 넣기 (권장) — 기본 형식과 팀 형식의 시작 줄에 모두 넣는다. 어느 길로 시작해도 설명을 먼저 듣는다"
- **S14** ☑ 선택 (팀 형식의 「방향 확인」):
  > "고친다 — 설계 대화 전으로 옮기기 (권장) — 「방향 확인」의 내용을 설명에 담아 먼저 보내고, 시작하자고 할 때까지 기다린다. 설계 없는 과제의 승인은 그대로다"
- **S15** ☑ 선택 (지시 문서에 더 적을 것):
  > "고친다 — 되풀이하지 않기도 적기 (권장) — 이 사실 하나만 더 적고, 「한두 줄」 같은 길이는 적지 않는다"
- **S16** ☑ 선택 (설계 대화의 첫 메시지):
  > "고친다 — 규칙은 brainstorming에 맡기기 (권장) — 앞 설명과 답한 것을 설계 대화에 넘기고 배경만 되풀이하지 않게 한다. 정할 것이 없으면 질문을 만들지 않는다"
- **S17** ☑ 선택 (팀 형식의 걸음표):
  > "고친다 — 걸음표도 함께 (권장) — 기본 걸음표의 「방향 확인」 칸을 지시서와 맞춘다. 걸음 이름과 차례는 그대로다. 자기 걸음표를 따로 쓰는 레포의 표는 바뀌지 않는다"

## 7. 확산 원자료

- «brainstorming-7.1.0» — https://raw.githubusercontent.com/obra/superpowers/v7.1.0/skills/brainstorming/SKILL.md — 첫 메시지의 길이와 되비춤, 절차 설명 금지
- «google-design-docs» — https://www.industrialempathy.com/posts/design-docs-at-google/ — 배경 절은 짧게, 객관적인 사실만
- «cfr-46-116» — https://www.law.cornell.edu/cfr/text/45/46.116 — 핵심 정보를 짧게 먼저, 떨어진 사실의 나열 금지
- «nhs-chunk-check» — https://rightdecisions.scot.nhs.uk/infoforwellbeing/module-3-supporting-health-literacy/tools-and-techniques/communication-tools-and-techniques/chunk-and-check — 이해했는지 묻지 말라는 안내
- «bansal-2021» — https://arxiv.org/abs/2006.14779 — 초록에서 확인
- «steyvers» — https://arxiv.org/abs/2401.13835 — 초록에서 확인
- «vasconcelos-2023» — https://ar5iv.labs.arxiv.org/html/2212.06823 — 본문 요약 절에서 확인
- «yu-2026» — https://arxiv.org/abs/2606.22721 — 초록에서 확인
- «레포:conducting-step-3» — plugins/spec-distill/references/conducting-step-3.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:conducting-step-2» — plugins/spec-distill/references/conducting-step-2.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:roadmap-draft» — plugins/spec-distill/skills/roadmap-draft/SKILL.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:redecompose» — plugins/spec-distill/references/redecompose.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:conducting-resume» — plugins/spec-distill/references/conducting-resume.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:conducting-step-5» — plugins/spec-distill/references/conducting-step-5.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:text-strip-roadmap» — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:dashboard-roadmap» — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:epic-conductor» — plugins/spec-distill/skills/epic-conductor/SKILL.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:conductor-dispatch» — plugins/spec-distill/references/conductor-dispatch.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:conducting-manual» — plugins/spec-distill/references/conducting-manual.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:conducting-team» — plugins/spec-distill/references/conducting-team.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:epic-handoff» — plugins/spec-distill/references/epic-handoff.md — 본체가 직접 읽어 확인(2026-12-23)
- «레포:walk-table» — plugins/spec-distill/references/walk-table.md — 본체가 직접 읽어 확인(2026-12-23)

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.1 · "고친다 — 세 방식 모두 설명" — 에픽 설계를 시작하는 길은 셋인데 문서는 지휘 skill 이 쓰는 걸음 지시서 하나만 보아, 손으로 지휘할 때는 설명이 빠지고 팀 형식에서는 이미 있는 「방향 확인」 자리와 겹친다.
- D1.2 · r1 · adopt · abf668a4#r1.2 · "고친다 — 때와 내용만 적기" — 설명의 길이 · 순서 · 표기 · 그림까지 지시 문서에 적으면, 모델이 말하는 방식을 플러그인이 정하지 않는다는 이 레포의 규칙과 부딪치는데 문서는 이 규칙을 제약으로 적지 않았다.
- D1.3 · r1 · adopt · b73addba#r1.1 · "고친다 — 배경은 앞 설명에서만" — 문서는 brainstorming 첫 메시지가 일의 배경을 다루지 않는다고 적었지만, 실제로는 왜 필요한지 · 지금 어떻게 돌아가는지 · 무엇에 닿는지를 이미 말하게 되어 있어, 앞에 둘 설명의 다섯 가지 가운데 셋이 바로 다음 메시지와 겹친다.
- D1.4 · r1 · adopt · eb353eb4#r1.1 · "고친다 — 질문과 함께 보이기" — 다섯 가지를 담고 설명만 보낸 뒤 기다린다는 답은 에픽 설계 앞의 설명을 두고 받은 것인데, 요약은 그 범위를 떼어 나머지 다섯 자리에도 똑같이 적용되는 것처럼 읽힌다.
- D2.5 · r2 · adopt · abf668a4#r2.1 · "고친다 — 안내에 붙이기" — 머지와 설계 대화 재개에는 기존 질문이 없는 경우가 있다. 질문이 없는 경우에도 기존 안내와 함께 배경을 보일지 정해야 한다.
- D2.6 · r2 · adopt · abf668a4#r2.2 · "고친다 — 시작 줄에도 넣기" — 에픽을 따로 연 세션에서 설계할 때 붙여 넣는 시작 줄은 곧바로 설계 대화를 부르는데, 문서는 이 길을 다루지 않아 지휘 문서 셋을 고쳐도 여기서는 설명 없이 설계가 시작된다.
- D2.7 · r2 · adopt · abf668a4#r2.3 · "고친다 — 설계 대화 전으로 옮기기" — 팀의 방향 확인은 현재 설계 대화의 첫 메시지에 남는다. 이 자리를 설계 시작 전으로 옮겨 기다릴지, 팀에서는 첫 메시지와 설명을 합칠지 정해야 한다.
- D2.8 · r2 · adopt · abf668a4#r2.4 · "고친다 — 되풀이하지 않기도 적기" — 설계 대화의 첫 메시지가 배경을 되풀이하지 않게 하려면 지휘 문서에 그 말이 있어야 하는데, 지시 문서에는 설명하는 때 · 다섯 가지 내용 · 기다리기만 적기로 해서 이 결정을 실제로 지키게 할 자리가 없다.
- D2.9 · r2 · adopt · abf668a4#r2.5 · "고친다 — 규칙은 brainstorming에 맡기기" — 설계 대화의 첫 메시지를 짧은 확인과 질문으로 고정하면 외부 설계 도구의 첫 메시지 규칙과 충돌한다. 기존 규칙을 유지하면서 앞 설명을 활용할지, 지휘 절차에 예외를 둘지 정해야 한다.
- D3.10 · r3 · adopt · abf668a4#r3.1 · "고친다 — 걸음표도 함께" — 팀 형식의 「방향 확인」을 설계 대화 전으로 옮기기로 했지만, 팀 형식의 기본 걸음표는 「방향 확인」을 brainstorming 으로 하는 걸음으로 적고 있고, 지시서와 걸음표가 다르면 걸음표를 따르게 되어 있다. 문서는 이 걸음표를 다루지 않는다.
- docreview 계수 — spec-distill-59ec298a/2026-12-23-conductor-epic-briefing-brief-c6d0393e9d875d9d r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-23-conductor-epic-briefing-brief-c6d0393e9d875d9d r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-23-conductor-epic-briefing-brief-c6d0393e9d875d9d r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
