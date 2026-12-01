---
type: context-audit
payload: 2026-11-29-obvious-tradeoff-text-brief-context.md
created_at: 2026-11-29
session_id: ad402c39-0dcd-42eb-a469-247de03db140
source: spec-distill context-build
---

# 사람에게 쓰는 글의 낡은 틀 걷어내기 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

- floor:root_problem — closed — 사용자 원문 인용으로 닫음: 「얻음 잃음에 대한 내용이 너무 자명한게 나오는 경우가 많음」 과 뒤의 「글이 좀 많기도 하고」 · 「원문 그대로 보는 방향은 맞지 않아」 · 「볼거도 이제 많아져서 이거 다 보기에도 부하가 크고」 (@S1 · @S11 · @S13 · @S15)
- floor:landscape — closed — 바깥 선례에서 나온 것을 설계 조건으로 받아들이고 표준 용어 기준을 정함 (@S19 · @S8)
- floor:skepticism — closed — ST1 판정 보완, 전제 충돌 0건 (@S9)
- floor:blind_spot — closed — 맹점 조사가 낸 위험의 처분 (@S19)
- floor:open_questions — closed — 열린 질문을 설계 단계에 넘김 (@S20)
- derived:internal_research — closed — 내부(레포) 조사 축; 레포 확인에서 나온 것의 처분 (@S19)
- derived:container_delivery — closed — 공통 지침을 담을 자리; 사전 검사 줄에 얹기 (@S2)
- derived:removal_map — closed — 걷어낼 장치의 지도; 걷어내되 자리별 표는 설계가 만들어 승인받는다 (@S14 · @S17 · @S20)
- derived:prior_decisions — closed — 다시 정하는 옛 결정; 추천 표시 규칙 · 얻음과 내줌 꼴 · 원문 그대로 보이기 (@S3 · @S9 · @S14)
- derived:terminology_source — closed — 표준 용어 기준의 원천; 공식 이름이나 업계에서 통하는 이름 (@S5 · @S8)
- derived:human_vs_model_text — closed — 정리된 글의 범위; seed · brief 파일까지 지침으로 (@S4 · @S8)
- derived:effect_check — closed — 나아졌는지 확인하는 수단; 열린 질문으로 설계에 넘김 (@S20)

## 2. Budget

- 질문 라운드: 8 · agent dispatch: 20 · coverage-mapper 1 · codex 실호출: 0 (성공 0)
- 조사 호출 12/60 (장치별: 커버리지 1 · 맹점 1 · 반론 1 · 레포 조사 6 · 만든 조사 3 · 본체 직접 5)
- 포화 판정 1: 아직 — 빈 곳 4개
- 포화 판정 2: 아직 — 빈 곳 5개
- 사용자 종료(@S21) — 마지막 판정 아직

## 3. Steelman 원문

#### ST1 — 얻음 · 내줌 모양 의무와 검사 삭제

**dispatch 입력** — goal: S1 의 두 문장(자명한 얻음 · 내줌 · 고를 근거로는 아쉽다) · 전제: P1 틀에 맞추느라 자명해진다(orchestrator 도출) · P2 모델이 그 자리에서 쓰면 더 쓸모 있다(S1) · P3 잃는 것이 없는 선택지에 내줌을 채우게 하면 말이 틀어진다(S1) · P4 추천 쪽 단점은 지침 한 줄로 적힌다(orchestrator 도출) · P5 설명에는 뜻과 방향이 들어가야 한다(S1) · 제약: S1 원문 전량 · trigger: landscape 모순(균형 있는 제시 대 쓸모 있을 때만)과 2026-11-15 사용자 결정과의 충돌

> ```yaml
> case_for_alternative:
>   statement: "모양 의무(「얻음: … · 내줌: …」)와 그 검사는 지우되, 균형은 원칙으로 남긴다. 추천이 있는 질문에서는 추천 쪽과 가장 강한 다른 선택지 둘 다에 그 자리에서 실제로 걸린 대가를 적게 하고, 「쓸모 있을 때만」을 균형의 유일한 규칙으로 두지 않는다."
>   strongest: "사용자 goal 은 '고를 수 있는 근거'다. 이 레포가 2026-11-15 에 얻음 · 내줌 꼴을 넣은 본래 이유는 둘이다. ① 추천을 따르면 무엇을 내주는지 모른 채 골랐다(RC6). ② 추천 쪽에만 설득 문장이 붙는 것을 막는다(D21 · Bansal, RC10). Bansal 2021 은 AI 의 설명이 정답 여부와 무관하게 수용률을 올린다고 보였다. 방향이 설명 칸에 모델이 전하려는 '뜻과 방향'(P5)을 더하면 추천 쪽 설득력은 오히려 커진다. 그런데 남는 것은 「단점이 있으면」 조건이 달린 한 줄뿐이다. IPDAS 가 필수 기준으로 둔 것은 '균형 있고 non-directive 한 제시'이지 특정 꼴이 아니다. 그러니 꼴은 버리고 대칭(추천 쪽과 맞수의 실제 대가)은 지키는 것이 근거의 질을 지킨다. 추천 쪽 단점 한 줄이 지침만으로 적힌다는 P4 는 측정된 적이 없다(RC7 · RC8)."
> case_for_current:
>   strongest: "같은 기준(고를 근거)에서 자명함의 원인은 레포에서 확인된다. ① steelman 질문의 네 설명은 skill 글에 박힌 고정 문구다. 어느 방향을 의심했든 같은 글이 나가고, 내줌이 '맞았다면/틀렸다면 그쪽이 버려진다'는 동어반복이다(RC1). ② 편집 처분의 「내줌: 틀린 편집도 남는다」도 스크립트 상수다(RC2). ③ 내줌의 정의('틀렸다고 드러날 때 원인이 될 것')는 측정 없이 넣은 〔내 판단〕이었다. 그 설계가 Anti-goal 로 경고한 '형식만 채운다'가 그대로 일어났다(RC7). 레포 검사(ask_recommendation.py ⑤)는 skill 파일의 고정 설명에서 「얻음:」 「내줌:」 글자가 있는지만 센다. 모델이 그 자리에서 짜는 질문은 처음부터 보지 않았다(RC5). 그래서 이 검사가 지키는 것은 정확히 자명함을 낳는 고정 문구이고, 지워도 모델이 짜는 질문의 강제력은 줄지 않는다. 외부 근거도 같은 쪽이다. 꼴 제약은 LLM 추론을 깎는다(Tam 2024). Anthropic 은 경직된 규칙보다 이유를 주라고 하고, 예시 하나에 패턴이 굳는 것을 경고한다. 공통 규칙에는 얻음 · 내줌 예시가 하나뿐이다(RC3). Win32 지침은 '일관성을 위해 라벨을 되풀이하지 말고 필요할 때만 설명하라'고 한다. 도구 자신의 예시 설명도 뜻만 적는다. 원래 사용자 문제(추천의 대가를 모름)는 남기는 한 줄이 그대로 받는다."
> premise_refutation:
>   hits: []
> premise_list_challenge: "반증은 없다. 다만 목록에 결함 다섯이 있다. (1) P1 을 셋으로 갈라야 한다. 고정 문구의 동어반복은 레포로 확인된다(RC1 · RC2). 모델이 짜는 질문에서의 꼴 의무와 내줌 정의의 효과는 잰 적이 없다(RC7 · RC8). 또 꼴 자체가 원인은 아니다. 같은 꼴이어도 시스템의 실제 효과를 적은 문서 리뷰 엔진의 고정 설명은 자명하지 않다(RC4). 뿌리는 꼴보다 '내용의 출처'(고정 문구 · 정의가 만든 일반론)다. (2) 빠진 전제가 있다. steelman 질문의 유지 · 보완 · 전환 · 보류는 절차 판정이고, 실질은 질문 위의 두 케이스에 있다. 그 위 글은 사라질 수 있다(2026-11-15 설계 Context 의 cc-issue-75182). 그래서 고정 문구를 지워도 설명이 이번 라운드의 대안 · 전제를 담지 않으면 모델이 써도 다시 일반론이 나온다. 이것이 OQ4(고를 근거를 어디에 싣나)의 핵심이다. (3) 균형 전제가 빠졌다. 2026-11-15 의 '모든 선택지 같은 꼴'은 추천 쪽 설득을 막는 장치였다(D21 · Bansal, RC10). 방향이 이 목적을 버리는지, 꼴 없이 지키는지를 전제로 적어야 한다. IPDAS 는 환자 건강 결정(되돌리기 어렵고 이해관계가 큰)의 표준이다. 꼴이 아니라 균형을 요구하므로 '쓸모 있을 때만'과의 충돌은 꼴이 아니라 대칭의 문제다. (4) P4 가 가장 약하다. 측정이 없다. seed 자신도 '모델이 단점이 없다고 여기면 빠질 수 있다'고 적었다. 다만 모델이 짜는 질문에서는 이미 지침만으로 도는 상태라(RC5) 검사를 지워도 그 자리의 사정은 바뀌지 않는다. (5) P2 의 반례가 있다. 꼴 이전에 모델이 줄인 리뷰 질문 119개 중 리뷰어의 길이 사라진 것이 12개였다(RC9). 다만 그때 고친 수단은 꼴이 아니라 엔진이 사실 재료를 대는 것이었다. 그러니 P2 는 '시스템 사실이 공급될 때'라는 조건이 붙어야 성립한다. 2026-11-15 의 D1.1 · D2.6 · D2.10 을 뒤집는 것은 맞다. 그러나 그 셋은 확정 범위(추천 있는 질문)를 skill 글 길이 · 일관성 때문에 넓힌 결정이었고(RC6), 핵심 문제(추천의 대가)는 남는 한 줄이 받는다. 지금 상태(꼴 + 검사 유지)는 사용자가 「얻음·내줌 기본 + 부드럽게」를 고르지 않아 닫힌 길이다. 근거로 봐도 최선이 아니다 — 그 검사가 지키는 것이 문제의 고정 문구다. 같은 입력을 받은 적은 없다."
> recommendation: refined
> refined_takes: "방향의 뼈대를 그대로 취한다. 공통 규칙에서 모든 선택지를 얻음 · 내줌 꼴로 쓰라는 의무와 내줌 정의, 얻음 · 내줌 예시 줄을 지운다. ask_recommendation.py 의 ⑤ 판정(descriptions)과 ask-sites.tsv 의 설명 수 칸도 지운다. 동어반복 고정 문구를 지운다: steelman.md 의 네 고정 설명, seed_edit_screen.py 의 KEEP_TAIL · REVERT_DESC 처럼 상황과 무관한 내줌. 설명 칸 규칙은 도구 정의(뜻 + 고르면 무슨 일이 일어나는지)로 돌린다. 추천한 선택지의 단점 한 줄은 남긴다. 사용자가 고른 대로 시스템의 실제 효과를 적은 고정 설명과 다음 단계가 읽는 라벨은 남긴다(RC4). steelman 질문의 설명은 고정 문구 대신 이번 라운드의 대안 statement · 버려질 전제를 담아 모델이 쓰게 한다(장치 없이 steelman.md 문장 하나로)."
> refined_drops: "추천 쪽에는 「단점이 있으면」 한 줄만 두고 나머지 균형을 「쓸모 있을 때만」에 맡기는 문면을 버린다. 대신 꼴 없는 한 문장으로 바꾼다 — '추천 쪽만 좋게 쓰지 않는다. 추천의 단점은 이번 상황에서 실제로 걸린 것으로 쓴다'(D21 · Bansal · IPDAS 의 균형 목적을 꼴 없이 지킨다). 검사와 함께 tools/plain-language/README.md 재측정 기준의 '추천 있는 질문의 얻음 · 내줌 비율' 항목도 버린다. 남겨 두면 이번 변경을 퇴보로 센다(RC8). 나아졌는지는 글자 수가 아니라 표본 판정('이 설명만 보고 무엇을 내주는지 아는가')으로 본다 — OQ7."
> evidence:
>   - url: "https://code.claude.com/docs/en/agent-sdk/user-input"
>     supports: alternative
>     claim: "AskUserQuestion 의 선택지는 label 과 description 을 갖고, 공식 예시의 description 은 「Brief overview of key points」 「Full explanation with examples」처럼 선택지의 뜻만 적는다. 장단점 꼴을 요구하지 않는다(source_kind: primary · checked_at: 2026-11-29). 「what will happen if chosen」 정의 문구는 공식 페이지에서 원문을 확인하지 못했다(certainty: uncertain)."
>     touches: [P5]
>     decides: [OQ4]
>   - url: "https://learn.microsoft.com/en-us/windows/win32/uxguide/ctrl-radio-buttons"
>     supports: alternative
>     claim: "「Adding an explanation to one radio button doesn't mean that you have to provide explanations for all the radio buttons ... use explanations only when necessary. Don't merely restate the label for consistency.」 또 「If an option is strongly recommended, add \"(recommended)\" to the label」 — 추천 표시는 라벨에 두는 관행을 지지한다(Windows 7 시기 지침 · primary · 확인 2026-11-29)."
>     touches: [P3]
>     decides: [OQ4, OQ5]
>   - url: "https://arxiv.org/abs/2408.02442"
>     supports: alternative
>     claim: "Let Me Speak Freely?(EMNLP 2024): 출력 꼴을 제약하면 LLM 의 추론 성능이 눈에 띄게 떨어지고, 제약이 엄할수록 낙폭이 크며, 느슨한 꼴이 낫다. 단, 측정한 것은 JSON · XML 같은 구조 출력과 추론 과제다 — 한 줄 설명 꼴로 옮기는 것은 외삽이다."
>     touches: [P1, P2]
>     decides: []
>   - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-4-best-practices"
>     supports: alternative
>     claim: "「Providing context or motivation behind your instructions ... can give Claude more information about your goals」 「Claude can generalize from the explanation.」 예시는 「Diverse ... so Claude doesn't pick up unintended patterns」 — 공통 규칙의 얻음 · 내줌 예시 한 줄은 패턴 고착 위험이 있다. 현행 모델은 지시를 글자 그대로 따르는 쪽(literal instruction following)이다(primary · 확인 2026-11-29)."
>     touches: [P1, P2]
>     decides: [OQ4]
>   - url: "https://misq.umn.edu/pub/skin/frontend/default/misq/pdf/V42I2/14124_RA_VanceJenkins.pdf"
>     supports: alternative
>     claim: "같은 경고를 되풀이해 보이면 주의 영역 활성이 줄고 3주 현장 연구에서 준수율이 크게 떨어진다. 모양을 바꾼 경고(polymorphic)는 덜 떨어진다 — 라운드마다 같은 고정 문구는 읽히지 않게 된다."
>     touches: []
>     decides: [OQ2]
>   - url: "https://decisionaid.ohri.ca/IPDAS/PolicyBrief_IPDAS_5.0.pdf"
>     supports: current
>     claim: "IPDAS 5.0 은 선택지의 좋은 점(benefits)과 나쁜 점(harms)을 기술하는 것을 자격 기준으로, 균형 있는(neutral · unbiased · non-directive · complete) 제시를 필수 기준으로 둔다. 나란히 견주게 하는 것(side-by-side)은 권장(enhancing)이다. 대상은 환자 건강 결정이다(PDF 본문을 직접 읽지 못해 검색 발췌와 trigger 인용에 기댄다 — certainty: uncertain)."
>     touches: [P3]
>     decides: [OQ4]
>   - url: "https://arxiv.org/abs/2006.14779"
>     supports: both
>     claim: "Bansal 외 CHI 2021: AI 의 설명은 정답 여부와 무관하게 사람이 AI 추천을 받아들일 확률을 올렸다. 설명 칸에 모델의 '방향'을 담으면 추천 쪽 설득력이 커진다는 위험을 뜻한다. 추천 쪽 단점 한 줄(방향)과 대칭 꼴(원래 D21) 둘 다 이 위험을 겨냥한다."
>     touches: [P4, P5]
>     decides: [OQ4]
>   - url: "https://pubmed.ncbi.nlm.nih.gov/24470076/"
>     supports: current
>     claim: "Cochrane 리뷰(Stacey 외 2014): 선택지의 이득과 위해를 체계적으로 보이는 decision aid 는 통상 진료보다 선택지 지식을 높이고 '정보가 부족하다'는 결정 갈등을 줄인다. 다만 확률까지 담은 완결된 자료 이야기이고, 한 줄 라벨 설명 이야기가 아니다. 무엇을 재야 하는지(내주는 것을 아는가)를 정하는 데 쓰인다."
>     touches: []
>     decides: [OQ7]
> repo_claims:
>   - id: RC1
>     path: "plugins/spec-distill/skills/context-build/references/steelman.md"
>     anchor: "설명은 이렇게 쓴다 — 「유지」: 얻음: 의심한 방향을 그대로 두고 컨텍스트 쌓기를 잇는다 · 내줌: 대안이 더 맞았다면 대안을 기각한 채 원안이 굳는다"
>     line: 92
>     claim: "사용자가 짚은 steelman 질문의 네 설명은 skill 글에 박힌 고정 문구다. 의심 방향 · 대안과 무관하게 같은 글이 나가고, 내줌 넷 모두 '그 선택이 틀렸다면 그쪽이 버려진다'는 동어반복이다. 질문 위의 케이스 내용을 하나도 담지 않는다."
>     touches: [P1]
>     decides: [OQ2, OQ4]
>   - id: RC2
>     path: "plugins/spec-distill/scripts/seed_edit_screen.py"
>     anchor: "KEEP_TAIL = \") · 내줌: 틀린 편집도 남는다\""
>     line: 301
>     claim: "편집 처분 질문의 내줌은 스크립트 상수로 고정돼 있다. seed 가 적은 '세 선택지 모두 「내줌: 틀린 편집도 남는다」'의 출처다 — 모델이 쓴 글이 아니라 고정 문구이고, 내줌 정의('틀렸다고 드러날 때의 원인')를 글자 그대로 따른 동어반복이다."
>     touches: [P1]
>     decides: [OQ2]
>   - id: RC3
>     path: "shared/style/plain-language.md"
>     anchor: "모든 선택지의 설명을 「얻음: … · 내줌: …」 한 줄(길어도 세 줄)로 쓰고, 내줌은 그 선택이 틀렸다고 드러날 때 원인이 될 것 하나다."
>     line: 6
>     claim: "공통 규칙이 모든 선택지에 꼴을 강제하고 내줌을 '틀렸을 때의 원인'으로 정의한다. 예시는 13행의 하나뿐이다. 잃는 것이 없는 선택지에도 내줌 칸을 채우게 하는 문면이다."
>     touches: [P1, P3]
>     decides: [OQ4]
>   - id: RC4
>     path: "shared/docreview/scripts/docreview_ask.py"
>     anchor: "# 고정 설명 — 결과가 정해진 선택지마다 (평문, 얻음 · 내줌). 문구는 엔진이 그 선택으로 실제로 하는 일이다"
>     line: 42
>     claim: "같은 얻음 · 내줌 꼴이어도 엔진의 실제 효과를 적은 고정 설명(예: 「내줌: 이 지적은 승인을 더 막지 않고 리뷰가 다시 묻지 않는다」)은 동어반복이 아니고, 고를 근거가 된다. 자명함의 뿌리가 꼴 자체보다 내용의 출처라는 근거다. 사용자가 남기기로 한 '사실 설명'이 이것이다."
>     touches: [P1]
>     decides: [OQ2]
>   - id: RC5
>     path: "shared/tests/ask_recommendation.py"
>     anchor: "def descriptions(kind, body, descs):"
>     line: 143
>     claim: "⑤ 판정은 설명 수 칸이 0 이 아닌 행에서만 「얻음:」 「내줌:」 글자가 있는지 센다. 모델이 그 자리에서 짜는 질문은 0 을 적어 보지 않는다(머리 주석 15–18행). ask-sites.tsv 40행이 steelman.md 를 「출처꼬리 … 1 4」로 묶어 네 고정 설명의 꼴을 요구한다. 곧 이 검사가 지키는 것은 자명함을 낳는 고정 문구이고, 모델이 짜는 질문의 추천 쪽 단점은 지금도 지침만으로 돈다."
>     touches: [P4]
>     decides: [OQ2]
>   - id: RC6
>     path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
>     anchor: "추천이 붙은 선택지를 고를 때 그 추천을 따르면 무엇을 내주는지 모른 채 골랐다."
>     line: 43
>     claim: "원래 사용자 문제는 '추천의 대가'였다. 추천 없는 질문까지 꼴을 넓힌 D1.1 은 '자리마다 설명이 하나라 skill 글이 짧고 꼴이 한결같은 대신'이라는 skill 글 구조상의 이유였다(148행). D2.6 은 앞 글의 트레이드오프 줄을 뺀 뒤 옮길 자리가 없어서였다(289행). 방향이 뒤집는 것은 이 확장이고, 핵심 문제는 남는 한 줄이 받는다."
>     touches: [P4]
>     decides: []
>   - id: RC7
>     path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
>     anchor: "「내줌은 그 선택이 틀렸다고 드러날 때 원인이 될 것 하나다」 — 형식 채우기를 줄이려는 문장이다〔내 판단〕."
>     line: 139
>     claim: "내줌 정의는 측정 없이 설계가 채운 판단이었다(같은 줄 '효과가 있다는 측정은 없다'). 79행 Anti-goal 은 '얻음 · 내줌이 형식만 채운다'를 실패로 명시했고, 지금 사용자가 겪은 것이 그것이다. 51행은 '글 규칙만으로 형식 채우기를 줄였다는 측정은 찾지 못했다'고 적는다 — P4 에도 같은 공백이다."
>     touches: [P1, P4]
>     decides: [OQ7]
>   - id: RC8
>     path: "tools/plain-language/README.md"
>     anchor: "추천이 있는 질문의 얻음 · 내줌 비율이 PR 본문에 적힌 기준 수보다 높고"
>     line: 8
>     claim: "남은 재측정 기준은 얻음 · 내줌 글자가 있는 비율을 센다. 내용의 질을 보지 못하고, 이번 변경을 그대로 두면 퇴보로 센다. 고친 뒤의 재측정은 아직 결과가 없다(설계 331행 '이 PR 밖')."
>     touches: []
>     decides: [OQ2, OQ7]
>   - id: RC9
>     path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
>     anchor: "가장 흔한 꼴은 리뷰어가 낸 두 길 가운데 하나가 선택지에서 사라진 것(12개)이고"
>     line: 49
>     claim: "꼴 이전에 모델이 리뷰 결정 질문을 줄여 쓸 때 119개 중 19개가 조건을 빼거나 뜻을 바꿨다. 모델이 그 자리에서 쓰는 설명에도 실패 양식이 있다. 그때 고친 수단은 얻음 · 내줌 꼴이 아니라 엔진이 사실 재료를 대는 것(Approaches 「가」)이었다 — P2 는 '사실이 공급될 때'라는 조건이 붙는다."
>     touches: [P2]
>     decides: [OQ4]
>   - id: RC10
>     path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
>     anchor: "「모든 선택지 … 같은 꼴」 — 추천 쪽에만 설득 문장이 붙지 않게 한다(D21 · «bansal-2021»)."
>     line: 138
>     claim: "'모든 선택지 같은 꼴'의 목적은 추천 쪽 설득 비대칭을 막는 균형이었다. 방향이 꼴을 지울 때 이 목적을 꼴 없이 지킬지 버릴지가 전제 목록에 없다."
>     touches: []
>     decides: [OQ4]
> ```
>
> **참고 — orchestrator 용**
>
> - 어느 근거도 P1–P5 문장과 정면으로 부딪치지 않았다. 그래서 `switched` 는 내지 않았다.
> - 추천은 `refined` 다. 뼈대는 방향 그대로이고, 다듬는 것은 셋이다.
>   - 균형 문장 하나
>   - steelman 설명을 이번 라운드 내용으로 쓰게 하는 문장 하나
>   - 재측정 기준의 얻음 · 내줌 비율 항목 삭제
>   - 셋 다 새 장치가 아니라 문장 · 삭제라서 사용자 제약 「우회나 추가 장치 없이 삭제」와 맞는다.
> - ask-sites.tsv 에서 설명 수 칸이 0 이 아닌 행은 grep 으로 36개를 셌다. 하한으로만 읽을 것.
> - 웹 근거 가운데 둘은 원문을 직접 확인하지 못해 `certainty: uncertain` 이다.
>   - IPDAS 5.0 PDF: 본문을 렌더하지 못했다.
>   - AskUserQuestion 의 description 정의 원문: 공식 페이지에서 찾지 못했다.
>
> 관련 경로:
> - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/skills/context-build/references/steelman.md
> - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/scripts/seed_edit_screen.py
> - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/style/plain-language.md
> - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/docreview/scripts/docreview_ask.py
> - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/tests/ask_recommendation.py
> - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/tests/fixtures/ask-sites.tsv
> - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md
> - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/tools/plain-language/README.md

**게이트-전 확인** — repo_claims: steelman.md 고정 설명 확인 · seed_edit_screen.py 상수 확인 · plain-language.md 6행 확인 · docreview_ask.py 고정 설명 확인 · ask_recommendation.py 판정 확인 · 2026-11-15 설계 43 · 49 · 138 · 139 · 148 · 289행 확인 · tools/plain-language/README.md 8행 확인 (10 중 10 확인) · 부착 주장: 질문 도구 공식 문서 → P5 확인 · Microsoft Win32 → P3 확인 · Tam 2024 → P1 · P2 확인 · Anthropic 프롬프트 지침 → P1 · P2 확인 · Bansal 2021 → P4 · P5 확인 · IPDAS 5.0 → P3 확인 못 함 · 재검토 자격: 사유 없음

**사용자 선택** — 보완 (S9)

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-11-29) — web: enabled

## 5. 프로세스 로그

- round 1: path (b) — 공통 지침의 자리 · 추천 표시 장치 · 정리된 글의 범위 · 용어 범위를 물었다. 둘은 고르고 둘은 되물음이 왔다
- round 2: path (b) — 되묻기: 표준 용어 · 정리된 글 · 기존 것 정리의 풀이 셋을 확인받았다
- round 3: path (b) — 얻음 · 내줌 의무 삭제 방향의 양쪽 논거를 보이고 판정을 받았다(보완)
- round 4: path (b) — 원문을 그대로 띄우는 규칙을 걷어낸다는 풀이를 확인받았다
- round 5: path (b) — 화면은 결정하는 데 쓰고 기록은 파일에 둔다는 방향을 물었다
- round 6: path (b) — 조사에서 나온 위험 넷의 처분과 열린 질문 목록을 확인받았다
- round 7: path (b) — 포화 판정이 두 번 아직이어서 조사를 끝낼지 물었다
- round 8: path (b) — 분해 판단: 나눈다
- 확인 RC1 — 확인 — shared/style/plain-language.md#「모든 선택지의 설명을 「얻음: … · 내줌: …」 한 줄(길어도 세 줄)로 쓰고」 — 한 줄(6행)에 모양 의무 · 내줌 정의 · 「(권장)」 첫 자리 · 「질문 창만 보고 고를 수 있게」 가 함께 있다. 블록은 14줄 1,614자
- 확인 RC2 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#`<!-- plain-language:begin -->` — 블록 사본은 SKILL.md 11개 전부에 있고 심볼릭 링크는 0, 명령 파일 0, agent 정의 0
- 확인 RC3 — 확인 — shared/tests/plain_language_block.py#`region != canon` — 동일성 락이 바이트 일치와 H1 다음 자리를 재고, test_plain_language_block.sh 가 추천 · 얻음 · 내줌 문장과 예시 줄을 글자 그대로 핀한다. 동기 스크립트는 없다(PR1 계획 P2)
- 확인 RC4 — 확인 — docs/superpowers/specs/2026-10-08-plain-language-output-design.md#「압축 뒤에도 앞 5,000토큰 안에 남는 자리다. 설치본에서 권한 질문 없이 본문으로 읽힌다.」 — 복사를 고른 이유 두 문장(166행)과 기각 셋(510–513행: 세션 시작 훅 · 출력 스타일 강제 · 경로 reference). `!` 사전 단계와 따로 둔 skill 을 견준 문장은 없다
- 확인 RC5 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#`entry_preflight.py` — `!` 사전 검사 줄이 SKILL.md 10곳에 있고(reviewing-brief 제외) allowed-tools 가 그 한 줄을 사전 허용한다. 스크립트는 shared/entry 정본을 네 플러그인이 심볼릭 링크로 싣고 rc 는 늘 0 이다
- 확인 RC6 — 확인 — plugins/project-init/hooks/hooks.json#PostToolUse — 플러그인 hook 은 project-init 의 PostToolUse 하나뿐이고 SessionStart · UserPromptSubmit · PreCompact 는 없다
- 확인 RC7 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#`user-invocable: false` — 모델만 부르는 skill 은 이 하나이고 finishing.md 가 `Skill spec-distill:reviewing-brief` 줄로 부른다
- 확인 RC8 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`## 늘 싣는 것` — 지휘자가 담당자에게 보내는 글에 블록은 실리지 않는다. agent 정의 21개에 블록도 얻음 · 내줌도 없다
- 확인 RC9 — 확인 — docs/superpowers/specs/2026-08-16-devbrew-weight-reduction-design.md#「역참조(dereference)」 — 플러그인이 심볼릭 링크로 싣는 shared 파일은 설치 때 실제 파일로 들어간다(2026-08-17 실측 · 문서에 없는 동작)
- 확인 RC10 — 확인 — plugins/spec-distill/dependencies.md#`| claude-code | 2.1.332 |` — 레포가 기록한 Claude Code 판은 2.1.332(2026-11-26)이고 이 세션의 판도 2.1.332 다
- 확인 RC11 — 확인 — shared/tests/fixtures/ask-sites.tsv#「# 종류: 꼬리 · 지시 · 비움 · 출처꼬리 · 언급 · 떼기.」 — 183줄 162행(꼬리 47 · 지시 41 · 떼기 35 · 비움 23 · 언급 15 · 출처꼬리 1), 설명 수 합 149 · 설명이 적힌 행 56
- 확인 RC12 — 확인 — shared/tests/ask_recommendation.py#`GAIN, GIVE = "얻음:", "내줌:"` — 한 스크립트 · 한 목록이 얻음 · 내줌 개수와 「(권장)」 꼬리 · 지시 문장 · 떼기 문장을 함께 잰다. skill 글에 박힌 문장은 지시 38줄/15파일 · 떼기 37줄/16파일 · 비움 24줄/14파일이다
- 확인 RC13 — 확인 — shared/docreview/scripts/docreview_ask.py#`FIXED_DESC = {` — 고정 설명 일곱이 (평문, 얻음 · 내줌) 짝이고 평문이 엔진이 하는 일이다. spec-distill · quality-gates 가 심볼릭 링크로 싣는다
- 확인 RC14 — 확인 — plugins/spec-distill/scripts/seed_edit_screen.py#`KEEP_TAIL = ") · 내줌: 틀린 편집도 남는다"` — Phase 0 회의에서 본 동어반복은 모델 글이 아니라 스크립트 상수이고 test_seed_edit_screen.sh 가 글자로 핀한다
- 확인 RC15 — 확인 — plugins/spec-distill/skills/context-build/references/steelman.md#「「유지」: 얻음: 의심한 방향을 그대로 두고 컨텍스트 쌓기를 잇는다」 — 네 설명이 고정 문구다. 설명 글자를 핀하는 테스트는 없고(0건) 꼴만 ask-sites 40행이 잰다
- 확인 RC16 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#「형식 채우기를 줄이려는 문장이다〔내 판단〕」 — 내줌 정의는 설계 저자의 판단이고 「이 문장이 효과가 있다는 측정은 없다」(139행). 위험 목록에 「얻음 · 내줌이 형식만 채운다」(79행). seed 의 「내줌 정의가 동어반복의 뿌리」 는 여전히 재지 않은 추정이다
- 확인 RC17 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#「인터뷰 라운드의 질문은 추천이 없어도 얻음 · 내줌 꼴로 쓴다(사용자 결정 D2.6 · §6).」 — 추천이 없어도 얻음 · 내줌을 쓰게 한 것(고정 선택지 D1.1 · D2.10, 라운드 질문 D2.6)은 그때 리뷰 지적을 채택한 사용자 결정이다
- 확인 RC18 — 확인 — docs/superpowers/specs/2026-10-28-askquestion-recommendation-design.md#「추천 표시가 없는 곳이 55곳이다」 — 「(권장)」 첫 자리 규칙은 사용자 결정이고 동기는 표시가 없어 반대쪽을 고른 일이다. 꼴은 Claude Code 질문 도구의 습관에 맞췄고, 사용자 경계는 「너무 강제하게 만드는 장치는 만들지 마」 였다
- 확인 RC19 — 확인 — shared/tests/test_conducting_lock_targets.sh#`shared/tests/test_ask_recommendation.sh:emit` — 얻음 · 내줌 · 「(권장)」 글자를 가진 테스트 · 도구 파일은 59개(얻음 · 내줌 27 · 「(권장)」 52)이고, 질문 자리 목록을 읽는 테스트는 다섯이다
- 확인 RC20 — 확인 — tools/plain-language/measure_questions.py#「recommended_all_tradeoff」 — 측정 도구는 얻음 · 내줌 글자가 있는지만 세고 내용이 동어반복인지는 재지 못한다
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/check_seed.py#「문법(산문 문단만)이 받지 않는 줄이 없는지를 본다(부재 검사).」 — seed 는 일부러 산문만 받는다(양식이 내용을 구멍 모양으로 강제하는 것을 막는 설계 · test_seed_one_sentence.sh)
- 확인 RC22 — 확인 — shared/style/plain-language.md#「지시문·subagent 프롬프트·state 파일에는 적용하지 않는다.」 — 블록의 적용 범위는 사용자에게 보이는 글이다. 「제목과 목록으로 나누되」 는 있고 산문을 피하라는 말은 없다
- 확인 RC23 — 확인 — shared/docreview/scripts/docreview_state.py#`STATE_GLOSS = {` — 내부 상태 이름과 쉬운 말의 짝 표가 코드 옆에 있다. 2026-10-08 설계가 용어집 문서를 만들지 않기로 했다(518행)
- 확인 RC24 — 확인 — CLAUDE.md#「사용자가 명시 결정한 재건은 deprecation 창 없이 제거하고 CHANGELOG Removed 에 적는다.」 — 지우는 길은 열려 있다. docs/testing.md 는 테스트를 지우기 전에 표를 사용자에게 보여 승인받게 한다(184행)
- 확인 RC25 — 확인 — shared/style/plain-language.md#「지어낸 말은 쓰지 않거나 처음 쓸 때 풀어 쓴다.」 — 낱말을 정하는 문장은 이것 하나이고 무엇이 표준인지의 기준은 없다. devbrew 용어집 파일은 없다(project-init 의 소비자용 템플릿뿐)
- 확인 RC26 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#`PR_UNCHECKED = "PR 상태 미확인 — 지휘자를 돌려라"` — 스크립트가 사람에게 그대로 내는 줄에 지휘자 · 기계 상태 · 원장 · 냉독 · 감시줄 · 덩어리가 풀이 없이 나온다. 공통 지침 9행이 스크립트 줄을 「그대로 쓰고 다시 풀지 않는다」 고 정해 모델이 풀어 줄 길도 없다
- 확인 RC27 — 확인 — plugins/spec-distill/scripts/control_plane.py#「셀 수 없음 — 기계 상태를 읽지 못해 원장을 모른다」 — 규모(테스트 · CHANGELOG · docs 제외): 펜스 919곳/71파일 · 원장 699/65 · 공시 308/62 · 지휘자 279/47 · 컨텍스트 쌓기 254/47 · 담당자 229/23 · 얻음: 210/27 · 처분 208/52 · 기계 상태 201/35 · 재비판 165/40 · 포화 판정 106/11 · 덩어리 87/12 · 감시줄 70/13 · 냉독 54/11. 「원장(ledger)」 · 「공시(disclosure)」 꼴 병기는 0건이다
- 확인 RC28 — 확인 — CLAUDE.md#「**Korean-primary, English-terms-only.**」 — Doc Conventions 는 영어를 쓰는 범위만 정하고 한국어로 지어낸 낱말을 풀거나 병기하라는 조항은 없다
- 확인 RC29 — 확인 — plugins/spec-distill/scripts/seed_body.py#「**목록을 받지 않는 이유**: seed 템플릿 예시에 목록이 없고, 목록은 문단을 항목 양식으로 바꾼다.」 — seed 가 목록을 받지 않는 이유는 이 한 줄이고, 같은 파일이 「seed 는 다음 세션에 보내는 메시지이지 문서가 아니다」 라고 적는다. 칸 존재 검사 금지(check_seed.py)와는 다른 규칙이다
- 확인 RC30 — 확인 — plugins/spec-distill/scripts/human_lines.py#`KIND_SPEC, KIND_PLAN, KIND_FLOW, KIND_SKIP = "spec 승인", "계획 검토", "흐름 승인", "걸음 건너뜀"` — 기록 종류와 통과 라벨(PASS_LABELS)을 글자 일치로 읽고, conductor_ledger.py 가 `clean_label(pick.label) != _pass_label(t)` 로 사람 확인을 판정한다. 용어를 바꾸는 일이 이 글자에 닿으면 이미 쌓인 기록을 읽지 못한다
- 확인 RC31 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#「추천이 붙은 선택지를 고를 때 그 추천을 따르면 무엇을 내주는지 모른 채 골랐다.」 — 원래 문제는 추천의 대가였다. 추천 없는 질문까지 꼴을 넓힌 이유는 「자리마다 설명이 하나라 skill 글이 짧고 꼴이 한결같은 대신」(148행)과 앞 글의 트레이드오프 줄을 옮길 자리가 없어서(289행)였다
- 확인 RC32 — 확인 — tools/plain-language/README.md#「추천이 있는 질문의 얻음 · 내줌 비율이 PR 본문에 적힌 기준 수보다 높고」 — 남아 있는 재측정 기준이 얻음 · 내줌 글자 비율을 센다. 그대로 두면 이번 변경을 퇴보로 센다
- 확인 RC33 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#「가장 흔한 꼴은 리뷰어가 낸 두 길 가운데 하나가 선택지에서 사라진 것(12개)」 — 꼴 이전에 모델이 줄여 쓴 리뷰 결정 질문 119개 가운데 19개가 조건을 빼거나 뜻을 바꿨다. 그때 고친 수단은 엔진이 사실 재료를 대는 것이었다
- 확인 RC34 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#「「모든 선택지 … 같은 꼴」 — 추천 쪽에만 설득 문장이 붙지 않게 한다(D21 · «bansal-2021»).」 — 모든 선택지를 같은 꼴로 쓰게 한 목적은 추천 쪽 설득의 비대칭을 막는 것이었다
- 확인 RC35 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#「추천의 이유는 그 선택지의 얻음에 담긴다.」 — 얻음 칸은 추천 근거를 질문 창 안에 싣는 자리였다(136행)
- 확인 RC36 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#「**질문에도 라운드에도 분량에도 상한이 없습니다.**」 — 분량에 상한이 없다고 적은 문장이 있다(231행). compression.md 30행도 「상한을 두지 않는다」 고 적는다
- 확인 RC37 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「(요약 금지)」 — qg 가 범위 블록을 요약 없이 보이게 하고(667행) 끝 판정에서 같은 블록을 다시 verbatim 으로 낸다(1216행) — 한 실행에 두 번이다
- 확인 RC38 — 확인 — plugins/quality-gates/skills/quality-pipeline/references/intent-critic.md#「그대로(요약 없이) 보인다」 — 부른 흐름이 읽는 계약이라는 이유로 필드 스무 개쯤의 돌려주는 꼴을 화면에 낸다(326행) — 화면이 agent 사이의 통로로 쓰인다
- 확인 RC39 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#「원문은 늘 붙인다」 — 지휘자가 옮기는 질문은 쉬운 요약 뒤에 원문을 늘 붙이고 문장 수를 지키게 한다(57행). 이유는 「사용자가 결정하지 못하게 되는 것이 가장 큰 실패다」 이고 relay-checker 가 대조한다
- 확인 RC40 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#「같은 줄을 게이트 앞 글에도 다시 싣습니다」 — 같은 공시를 두 번 내라는 지시가 글로 적혀 있다(1234행). 저자 편집 화면 글은 「줄이거나 고쳐 쓰지 않는다」(988행)
- 확인 RC41 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#「사용자에게 보이는 출력과 state 본문 기록이 같은 형식이다」 — 라운드 화면이 상태 파일과 같은 꼴이라 내부 번호(RC · OQ · S)가 화면에 나간다(177행). finishing.md 는 게이트 앞 공시를 「접지 않습니다」(282행)
- 확인 RC42 — 확인 — plugins/plugin-audit/skills/plugin-audit/SKILL.md#「사용자가 물을 때만 보인다」 — 이미 줄여서 내는 자리가 있다: 끝 보고가 상태 한 줄 · 경고 · 리포트 경로 · 할 일이고 긴 내용은 파일로 보낸다(296행). 지휘자의 qg 결과 글도 원문 줄을 「보관 폴더의 파일로 가리킨다」(qg-review.md 156행)
- 확인 RC43 — 확인 — plugins/spec-distill/scripts/human_lines.py#`RECOMMENDED_TAILS = ("(권장)", "(Recommended)")` — 답 라벨을 글자로 읽는 스크립트는 두 꼬리를 다 뗀다. relay-checker 도 두 꼬리를 뗀 라벨로 대조한다(agents/relay-checker.md 33행). seed_edit_screen.py 는 「 (권장)」 꼬리를 스스로 붙이는 스크립트다(326 · 340행) — 추천 표시 규칙을 지워도 이 스크립트가 붙이는 꼬리는 남는다
- 확인 RC44 — 확인 — tools/plain-language/measure_output.py#「사람에게 보이는 글의 양을 고정한 세션 기록 목록에서 잰다」 — 턴당 보이는 글의 중앙값과 p90, 상태 줄로 시작하는 질문 수, 여러 질문을 묶은 호출 수를 세션 기록에서 내는 도구가 레포에 이미 있다. 글자가 있는지가 아니라 양을 잰다
- 확인 RC45 — 확인 — docs/superpowers/interview/2026-10-27-askquestion-recommendation-interview.md#「Claude Code 질문 도구 설명문 — 추천은 첫 자리 + 라벨 끝 「(Recommended)」」 — 2026-10-27 에 추출본으로 확인한 도구 설명과 2026-11-29 이 세션(2.1.332)의 도구 정의가 같은 내용이다. 한 달 사이 이 문구는 바뀌지 않았다
- 확인 RC46 — 확인 — plugins/spec-distill/dependencies.md#「확인한 판 — Claude Code 2.1.296 – 2.1.327.」 — Claude Code 판은 dependencies.md 에 기록만 되고, 그 값을 읽어 무엇을 하는 스크립트는 없다(scripts · shared/entry 에서 0건). 판이 바뀐 것을 알아채는 장치는 지금 없다
- 확인 RC47 — 확인 — docs/superpowers/specs/2026-10-08-plain-language-output-design.md#「턴당 보이는 글 중앙값 1,075자(p90 5,770)」 — 화면 글의 양에 대한 기준선이 설계문서에 적혀 있다. 그때 쓴 세션 기록 목록은 레포에 없다
- 대체됨: 공통 지침 블록의 사본이 15곳이다(Phase 0 audit D19) → SKILL.md 11곳이다. 15는 2026-10-08 설계 때의 수(skill 8 + 명령 파일 7)이고 명령 파일은 지금 없다 (조사 4)
- 대체됨: Claude Code 공식 한국어 용어집은 훅 · 스킬 · 서브에이전트처럼 한글로 옮긴 표제어를 쓴다(조사 9) → 표제어 대부분은 영어 그대로이고 한글 표기는 본문에 나온다. 옮긴 표제어는 여섯뿐이다 (조사 12)

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 7건 · 열린 채 남은 항목 0건 — 마지막 라운드의 결정 둘(abf668a4#r3.1 · abf668a4#r3.2)과 수정 셋(1677e331#r3.1 · 54d639fc#r3.1 · 9b7056b0#r3.1)은 결과물에 반영했으나 리뷰가 다시 보지 않았다(추가 라운드를 열지 않음 — S30)
- codex: 없음 — 세 라운드 모두 사용 한도(quota) · 웹: Claude doc-critic-web · codex codex 부재
- 냉독: gap 3건 (G3 2 — C2 · C3 의 내용이 요약에 없음 · G7 1 — §7 의 로드맵 경로가 이미 있는 파일처럼 읽힘) — §0–§3 · §7 만 실어 읽혔다
- degrade: readback:부분 입력(§4–§6 · frontmatter 제외) · codex:quota(세 라운드)

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ R1 선택:
  > "사전 검사 줄에 얹기 — 공통 지침을 한 곳으로 옮기는 방식(원본 파일 하나를 SKILL.md 의 사전 검사 줄이 불러온다)"
- **S3** ☑ R1 선택:
  > "규칙까지 뺀다 — 추천 표시 규칙(첫 자리 · 「(권장)」)을 공통 지침에서도 지우고 도구의 기본 습관에 맡긴다. 목록 · 검사 · 질문 옆 문장도 걷는다"
- **S4** 🗣 R1 답:
  > "2, 글을 정리하는것과 모양에 맞춰진다는 거는 조금 다른거 같아 정리된 글을 만든다는거는 지침으로 줄 수 있는거지 템플릿이 아니자나 맞는지 이야기해줘"
- **S5** 🗣 R1 답:
  > "용어 방향이 일상이인거야? 표준어를 지향하자 했는데."
- **S6** 🗣 R1 답:
  > "그리고 기존에 말을 하는데 영향을 줬던게 있다면 정리를 한번 해야겠네"
- **S7** 🗣 R1 답:
  > "없는거보다 있는게 문제가 되는거니까"
- **S8** ☑ R2 선택:
  > "풀이 1 — 표준 용어 · 풀이 2 — 정리된 글 · 풀이 3 — 기존 것 정리 (셋 다 고름: 표준 용어는 공식 이름이나 업계에서 통하는 이름을 뜻하고, 그런 이름이 있으면 새로 지어 옮기지 않고 그대로 쓰며 일상어는 그런 이름이 없을 때만 쓴다 / seed · brief 같은 파일도 정리된 글로 쓰게 하되 지침으로 걸고, 어떤 칸이 있어야 한다는 검사는 두지 않는다 / 지금 레포에 있는 것 가운데 모델이 말하는 방식에 영향을 주는 규칙 · 고정 문구 · 검사를 모두 찾아 정리하고, 없어도 되는 것은 남기지 않고 걷어낸다)"
- **S9** ☑ R3 선택:
  > "보완 — 얻음 · 내줌 모양 의무와 검사를 지우는 방향은 두고 셋을 다듬는다(추천 쪽만 좋게 쓰지 않는다는 문장 · steelman 질문 설명을 그때의 내용으로 · 측정 기준의 글자 비율 항목 삭제)"
- **S10** 🗣 R3 답:
  > "지금 이거 원문 뜨는거도 너 생각은 어때 괜찮은거 같아? 이러한 위치가 또 뭐있으려나"
- **S11** 🗣 R3 답:
  > "글이 좀 많기도 하고"
- **S12** 🗣 R3 답:
  > "그리고 steelman만 생각하는거 아니야 다른 것들도 다 조사해"
- **S13** 🗣 R3 답:
  > "다 보이는거도 예전에 만든거인데 이거들은 stale한거라고 생각하고 걷어내자 흔적없이 왜냐면 이제 방식이 변경되었다보니 그리고 모델 성능도 높아졌고 그래서 원문 그대로 보는 방향은 맞지 않아"
- **S14** ☑ R4 선택:
  > "풀이 1 — 걷어낸다 · 풀이 2 — 걷지 않는 것 (둘 다 고름: 남이 쓴 글(하위 agent 보고 · 리뷰어 지적 · 스크립트 출력)을 화면에 원문 그대로 띄우게 한 규칙은 낡은 것으로 보고 흔적 없이 걷어내고, 화면에는 모델이 정리해서 보인다 / 사용자의 말을 기록 파일에 글자 그대로 남기는 것과 스크립트가 글자로 읽는 줄은 화면 표시가 아니므로 이번에 걷는 대상이 아니다)"
- **S15** 🗣 R4 답:
  > "볼거도 이제 많아져서 이거 다 보기에도 부하가 크고"
- **S16** 🗣 R4 답:
  > "적절한 방향은 뭥리거 같아"
- **S17** 🗣 R5 답:
  > "1, 네이티브 클로드 코드도 이거를 이미 한다면 우리가 굳이 더 만들필요는 없고 이해하나? 이건 모두에 반영되는거야 "
- **S18** 🗣 R5 답:
  > "이렇게 하면 영향은 어디로 퍼지지"
- **S19** ☑ R6 선택:
  > "줄여 옮길 때 뜻 지키기 · 추천이 설득으로 기울지 않기 · 기계가 읽는 글자 그대로 · 정리가 조각 나열이 되지 않기 (넷 다 고름 — 걷어낼 때 설계가 지켜야 할 조건으로 받아들인다)"
- **S20** ☑ R6 선택:
  > "이대로 넘긴다 — 자리마다 남기고 지울 것 · 고를 근거를 싣는 자리 · 나아졌는지 확인하는 수단 · 네이티브 Claude Code 와 겹치는 규칙의 대조를 열린 질문으로 설계 단계에 넘긴다"
- **S21** ☑ R7 선택:
  > "여기서 끝낸다 — 조사를 마치고 남은 세부는 열린 질문으로 설계에 넘긴다"
- **S22** ☑ R8 선택:
  > "나눈다 — 확정 뒤 로드맵 잡기로"
- **S23** ☑ R9 선택:
  > "고친다 — 열어 둔다 (리뷰 결정: devbrew skill 을 쓰지 않는 대화에까지 지침이 닿게 하는 것은 지금은 하지 않고, 가장 좋은 방향은 설계에서 다시 본다)"
- **S24** ☑ R9 선택:
  > "고친다 — 장단점으로 부른다 (리뷰 결정: 표준 용어 기준대로 장단점 또는 트레이드오프로 부르고 얻는 것 · 내주는 것 줄을 뺀다)"
- **S25** ☑ R9 선택:
  > "고친다 — 그 알림은 그대로 둔다 (리뷰 결정: 레포 규칙이 언제나 드러내라고 정한 짧은 알림 — 빠진 검사 · 판정 줄 · 꺼 둔 기능 알림 — 은 걷지 않고 글자 그대로 보인다)"
- **S26** ☑ R10 선택:
  > "고친다 — 그 23자리는 남긴다 (리뷰 결정: 걷는 것은 추천을 표시하게 하는 문장과 꼬리를 떼어 읽으라는 문장, 그 목록과 검사로 한정하고, 이 질문에서는 권하지 않는다는 문장은 남기며 그 문장의 꼴을 재는 검사만 걷는다)"
- **S27** ☑ R10 선택:
  > "고친다 — 받아들인다고 적는다 (리뷰 결정: skill 의 셸 실행을 정책으로 꺼 둔 환경에서는 공통 지침이 실리지 않는다는 것을 위험 목록에 적고 README 의 전제 조건에 밝힌다)"
- **S28** ☑ R11 선택:
  > "고친다 — seed 문법도 연다 (리뷰 결정: seed 도 제목과 목록을 받게 하고, seed 문법과 그 문법을 함께 쓰는 스크립트를 고치는 일을 스크립트가 글자로 읽는 것은 건드리지 않는다는 조건의 예외로 적는다)"
- **S29** ☑ R11 선택:
  > "고친다 — 따로 갈라 보안 리뷰 (리뷰 결정: 리뷰어 역할 파일의 문장은 자리별 표에서 따로 갈라 사용자 승인을 받고, 지우는 변경은 보안 리뷰를 거친다)"
- **S30** ☑ R11 선택:
  > "열지 않음 (리뷰 추가 라운드를 열지 않는다)"

## 7. 확산 원자료

- «cc-context-window» — https://code.claude.com/docs/en/context-window — 압축 뒤 무엇이 남는가 — skill 본문 · 출력 스타일 · hook 이 넣은 글
- «cc-skills» — https://code.claude.com/docs/en/skills — skill 본문의 사전 단계 · 압축 뒤 다시 붙는 양 · user-invocable
- «cc-output-styles» — https://code.claude.com/docs/en/output-styles — 플러그인 출력 스타일의 강제 · 기본 스타일 · 내장 Concise 스타일
- «cc-plugins-reference» — https://code.claude.com/docs/en/plugins-reference — 플러그인 루트의 CLAUDE.md 는 읽히지 않는다
- «cc-hooks-guide» — https://code.claude.com/docs/en/hooks-guide — SessionStart hook 의 compact matcher
- «cc-sub-agents» — https://code.claude.com/docs/en/sub-agents — agent 정의의 skills 칸 · 하위 agent 결과가 돌아오는 꼴
- «cc-memory» — https://code.claude.com/docs/en/memory — /doctor prompt-audit 의 대상과 최소 판
- «anthropic-skill-best-practices» — https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices — Claude 가 이미 아는 것은 적지 말라 · 평가 먼저
- «anthropic-prompting» — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices — 예시 · 이유 · 프롬프트 서식이 출력에 주는 영향
- «cc-user-input» — https://code.claude.com/docs/en/agent-sdk/user-input — AskUserQuestion 의 질문 · 선택지 꼴과 예시 설명
- «ms-win32-radio» — https://learn.microsoft.com/en-us/windows/win32/uxguide/ctrl-radio-buttons — 선택지 설명은 필요할 때만 · 권하는 선택지 표시
- «govuk-radios» — https://design-system.service.gov.uk/components/radios/ — 선택지를 미리 고르지 말 것 · 순서와 치우침
- «codex-request-user-input» — https://raw.githubusercontent.com/openai/codex/main/codex-rs/core/src/tools/handlers/request_user_input_spec.rs — 다른 에이전트 제품의 질문 도구 정의
- «bansal-2021» — https://arxiv.org/abs/2006.14779 — AI 의 설명이 추천 수용률에 주는 영향
- «tam-2024» — https://arxiv.org/abs/2408.02442 — 형식 제약이 LLM 추론에 주는 영향
- «ipdas-5» — https://decisionaid.ohri.ca/IPDAS/PolicyBrief_IPDAS_5.0.pdf — 결정 보조 자료 기준 — 본문은 읽지 못했다
- «ms-technical-terms» — https://learn.microsoft.com/en-us/style-guide/word-choice/use-technical-terms-carefully — 기술어 쓰기 — 있는 낱말 쓰기 · 한 개념 한 낱말
- «google-jargon» — https://developers.google.com/style/jargon — 전문어를 다루는 순서
- «cc-glossary-ko» — https://code.claude.com/docs/ko/glossary — 공식 한국어 용어집의 표제어와 이름이 바뀐 용어
- «k8s-ko-localization» — https://kubernetes.io/ko/docs/contribute/localization_ko/ — 한국어 기술 문서의 영어 용어 처리 순서
- «nng-bulleted-lists» — https://www.nngroup.com/articles/presenting-bulleted-lists/ — 목록의 쓸모와 지나친 사용

## 8. 리뷰 결정

- D1.1 · r1 · adopt · 2c0abd98#r1.1 · "고친다 — 열어 둔다 (권장)" — 지침이 devbrew skill 밖의 대화까지 닿게 하는 것을 하지 않는 일로 못박았는데, 사용자 말은 「일단 없는 것 같다 · 가장 좋은 방향은 생각해 보자」 여서 닫은 것인지 열어 둔 것인지 두 가지로 읽힌다.
- D1.2 · r1 · adopt · abf668a4#r1.1 · "고친다 — 장단점으로 부른다 (권장)" — 장단점을 가리키는 말을 「얻는 것 · 내주는 것」으로 정한 줄과, 통하는 이름이 있으면 그대로 쓰고 일상어는 그런 이름이 없을 때만 쓴다는 표준 용어 기준이 서로 부딪친다 — 장단점 · 트레이드오프라는 통하는 이름이 이미 있다 (C5 · D8).
- D1.3 · r1 · adopt · abf668a4#r1.2 · "고친다 — 그 알림은 그대로 둔다 (권장)" — 남이 쓴 글(스크립트 출력 포함)을 화면에 원문 그대로 띄우는 규칙을 흔적 없이 걷는다는 줄이, 저하 알림 · 판정 줄 · 꺼 둔 기능 알림을 언제나 드러내고 고치지 않고 보이라는 레포 상시 규칙과 부딪치는데, 남길 것의 기준에 이 줄들이 없다 (D10 · D12).
- D2.4 · r2 · adopt · abf668a4#r2.1 · "고친다 — 그 23자리는 남긴다 (권장)" — 추천 표시 규칙과 함께 걷기로 한 「질문 옆 문장」 안에는 추천을 표시하게 하는 문장만이 아니라 그 질문에서는 권하지 말라는 문장이 23자리 들어 있다(끄기 변수를 무시하고 계속할지 · 쓴 쪽이 권할 수 없는 처분 · 저자가 자기 편집을 남길지 등) — 이 문장까지 걷는 상태와, 표시 규칙만 걷고 이 문장은 남기는 상태 둘 가운데 어느 쪽인지 문서가 가르지 않았다 (D7 · D14).
- D2.5 · r2 · adopt · 27d0b627#r2.1 · "고친다 — 받아들인다고 적는다 (권장)" — 공통 지침을 사전 검사 줄이 불러오게 하면, 셸 실행을 정책으로 꺼 둔 환경에서는 그 줄 자리에 고정 문구만 들어가 공통 지침이 통째로 실리지 않는다 — 지금은 지침이 SKILL.md 본문에 복사돼 있어 그 환경에서도 실린다. 문서는 이 사실을 조사 줄에 적어 놓고도 위험 목록에는 명령이 실패하는 경우만 올렸고, 「다른 레포에서 쓰는 사람에게도 닿는다」 는 제약과 부딪치는 이 경우를 받아들일지 막을지 가르지 않았다 (D6 · C2 · K8).
- D3.6 · r3 · adopt · abf668a4#r3.1 · "고친다 — seed 문법도 연다 (권장)" — seed 파일에도 제목과 목록을 쓰게 한다는 줄과, 스크립트가 글자로 읽는 것은 건드리지 않는다는 줄이 seed 에서 서로 부딪친다 — seed 본문은 스크립트 여럿이 한 문법으로 읽는 글이고, 그 문법은 제목과 목록을 거부한다 (D9 · D14).
- D3.7 · r3 · adopt · abf668a4#r3.2 · "고친다 — 따로 갈라 보안 리뷰 (권장)" — 걷어낼 문장의 부류(추천 꼬리를 떼어 읽는 문장 · 그대로 보인다는 문장)가 리뷰어 역할 파일 안에도 있다 — 레포 규칙은 그 파일에서 규칙을 지우는 변경을 보안 리뷰 대상으로 정했는데, 문서의 지킬 조건과 남길 것 어디에도 이 줄이 없다 (D7 · D10 · D12 · D14).
- docreview 계수 — spec-distill-59ec298a/2026-11-29-obvious-tradeoff-text-brief-c-1a23431211c1cd32 r1: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-11-29-obvious-tradeoff-text-brief-c-1a23431211c1cd32 r2: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-11-29-obvious-tradeoff-text-brief-c-1a23431211c1cd32 r3: advice_new=0 · advice_repeat=1 · mc_preexisting_new=3
