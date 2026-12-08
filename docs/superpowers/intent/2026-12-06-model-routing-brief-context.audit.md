---
type: context-audit
payload: 2026-12-06-model-routing-brief-context.md
created_at: 2026-12-06
session_id: 17669edf-440b-4ab8-8de9-b1b5f1ca2d3a
source: spec-distill context-build
---

# 모델 고르기 한 곳 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).

## 1. Coverage Ledger

- floor:root_problem — closed — S15 — 근본 문제: Fable 을 일꾼(하위 agent · 담당자)으로 막는 장치가 없고, 모델 · 추론 강도를 정하는 자리마다 보는 곳이 달라 사람이 한 곳에서 보고 바꿀 수 없다 (@S15)
- floor:landscape — closed — S4 — Claude Code · codex 공식 문서의 모델 · 추론 강도 지정 수단(조사 2 · 4)을 근거로 받고 실측은 설계 때. Phase 0 의 paseo 등급표는 S1 원문에서 사용자가 superpowers 를 따르자고 줄인 것으로 처분됨 (@S4)
- floor:skepticism — closed — S12 — ST1 보완(refined): 한 곳의 표는 지키되 자리마다 쓰는 장치를 적고, 하위 agent · 담당자 세션의 역할별 이름 고정 · codex 실행 인자 핀 · Workflow 배선을 버림. S13 이 지휘자는 Fable 일 때가 많고 담당자는 Opus 라는 모습과 config driven 을 더함 (@S12)
- floor:blind_spot — closed — S5 — 맹점 조사(조사 3)의 위험 넷(스크립트 설정은 하니스가 모름 · 환경변수는 모든 층을 누름 · 사용자 settings 무시 · 기본 medium · 호출 인자가 한 곳을 덮음)을 설계가 다룬다. 나머지 둘(모델 지원 수준 · codex 계약)은 OQ4 로 이월 (@S5)
- floor:open_questions — closed — S16 · S17 — 남은 열린 질문 OQ12(추론 강도 운반체 — 모델과 함께 config driven, S17) · OQ13(qg 리뷰어 등급을 누가 고르는가) · OQ14(플러그인 기본층과 설정 파일의 자리 · 키 모양)를 설계로 넘긴다 (@S16)
- derived:internal_research — closed — 조사 1 이 repo_claims 를 처음 냈다 — 조사 행위가 이 차원을 함의한다; S12 — 레포 주장(RC1–RC28)의 처분: ST1 보완에서 판정 agent 설정 값 · codex 비핀 계약과 락 · 지휘 지침 24행을 근거로 받음 (@S12)
- derived:rule_conflicts — closed — 판정 agent 모델 인자 금지(RC1) · qg 외부 dispatch 모델 금지(RC5) · codex 비핀 계약(RC6)과 그 테스트가 한 곳을 보게 하는 길과 부딪힌다 — 조사 1 제안 1·6 을 합침; S12 · S9 — codex 는 사용자 · 프로젝트 codex 설정(비핀 계약 · 락 유지, S9 의 실행 인자 핀은 ST1 에서 버림). 판정 agent 모델 인자 금지(plugin-authoring 27행 · qg SKILL 402행)는 판정 agent 를 설정 값으로 정하는 S2 · S12 와 맞물려 설계가 고친다 (@S12)
- derived:single_place_shape — closed — 한 곳이 데이터(설정 키)인지 지침(문서 링크)인지, 모델 이름을 박는지 · 덮어쓰기를 남기는지 — 조사 1 제안 2·3 을 합침; S3 · S6 · S10 · S13 · S14 — 사람이 바꾸는 설정 파일에 superpowers 등급 → 모델과 추론 강도를 적고, 모든 레포를 다스리며 레포가 덮어쓰고, 대시보드가 보인다 (@S3)
- derived:fable_exclusion_point — closed — Fable 을 어디서 막는지와 가장 센 자리(설계 · 마지막 전체 리뷰)에 무엇이 오는지 — 조사 1 제안 4; S11 · S13 — 가장 센 자리와 담당자 세션은 Opus, 지휘 세션만 사용자가 고른다(대개 Fable) (@S11)
- derived:effort_delivery — closed — 추론 강도 high 를 하위 agent · 세션 · codex · Workflow 에 싣는 수단이 있는지 — 조사 1 제안 5; S4 · S5 — 공식 수단(dispatch effort 인자 · --effort · CLAUDE_CODE_SUBAGENT_EFFORT · 프로젝트 settings)을 근거로 받고 위험 넷을 설계가 다룬다. 운반체 선택은 OQ12 (@S4)

## 2. Budget

- 질문 라운드: 9 · agent dispatch: 10 · coverage-mapper 1 · codex 실호출: 0 (성공 0)
- 조사 호출 8/60 (장치별: 커버리지 1 · 맹점 2 · 반론 1 · 레포 조사 1 · 만든 조사 3 · 본체 직접 2)
- 포화 판정 1: 아직 — 빈 곳 5개
- 포화 판정 2: 아직 — 빈 곳 6개
- 사용자 종료(@S18) — 마지막 판정 아직

## 3. Steelman 원문

#### ST1 — 한 곳을 모델 이름을 적은 설정 값으로 두는 방향

##### dispatch 입력
- goal: S1 원자료 마지막 두 줄(「지금 턴을 넘어가면서 점점 이상해지는거 같아 그냥 superpowers를 따라 간다고 생각하면 안돼? …」 · 「그리고 이게 한곳의 표를 안보는 느낌이었어」)
- trigger: 기존 사용자 제약과의 충돌 — S11 「지금 하는 방식이 너무 하드코딩 같은데」 · conductor-dispatch.md 「모델 이름은 문서에 박지 않는다」
- 전제: P1 superpowers Model Selection 을 따르고 고치지 않는다(S1) · P2 Fable 은 하위 agent · 담당자 세션으로 부르지 않는다(S1) · P3 모든 자리가 같은 한 곳을 본다, agent 만이 아니다(S1) · P4 추론 강도는 모든 자리 high(S1) · P5 판정 agent 도 한 곳이 정한다(S2) · P6 한 곳은 스크립트가 읽는 설정 값이다(S3) · P7 모든 레포를 다스리고 레포가 덮어쓴다(S6 · S10) · P8 codex 칸에 모델 · high(S9) · P9 가장 센 자리 Opus, qg 리뷰어는 diff 크기 · 위험에 맞춰(S11 · S8) · P10 지휘 세션은 한 곳 밖(S1)
- 제약 S-id 범위: S1–S11

##### builder 출력
(조사 5 원문 — 아래 `### 조사 5` 블록 그대로)

> ```yaml
> case_for_alternative:
>   statement: "한 곳은 지휘 문서의 「모델 고르기」 표 하나다. 이 표는 superpowers SDD 「Model Selection」 을 가리키고 세 문장만 더한다: Fable 은 하위 agent · 담당자 세션으로 부르지 않는다, 가장 센 자리는 Opus, effort 는 high. 값을 실어 나르는 일은 이미 있는 손잡이가 한다 — `.devbrew.md` 의 review_model, CLAUDE_CODE_SUBAGENT_MODEL / CLAUDE_CODE_SUBAGENT_EFFORT, dispatch 의 model · effort 인자, 세션의 --model · --effort, 사용자 · 프로젝트 codex 설정. 새 설정 값 · codex 칸 · 스크립트 배선은 짓지 않는다."
>   strongest: |
>     goal 첫 줄은 「그냥 superpowers를 따라 간다고 생각하면 안돼?」 다. superpowers 「Model Selection」 에는 설정 파일 · 환경변수 · 모델 이름이 하나도 없다. 등급 셋과 판단이 전부다.
>     - 리뷰 모델은 「scaled to the diff's size, complexity, and risk」 로 dispatch 마다 판단해서 고른다.
>     - 역할마다 별칭을 박은 고정 값으로는 이 판단을 표현할 수 없다. diff 크기에 따라 움직이지 못하니 P1 · P9(S8) 를 스스로 어긴다.
>     - 사용자가 S11 에서 「너무 하드코딩 같은데」 라고 했다. 11-15 에도 같은 모양의 안(레포 설정이 등급을 모델 이름으로 푸는 해결자)을 빼고 「모델을 하드코딩 하란말은 아니였어」 라고 했다. 두 번 같은 쪽으로 판정한 것이다.
>     - goal 의 불만은 「Fable 이 담당자로 불렸다」 다. 이것은 지침에 Fable 제외 한 문장이 없어서 생긴 결함이다. 그 한 문장과 「가장 센 = Opus」 로 고쳐진다.
>     - codex 칸은 이 사용자에게 얻는 것이 없다. ~/.codex/config.toml 이 이미 high 다. 그런데 레포 전역 락(추론 강도 핀 금지)을 깨고, xhigh 로 둔 사용자를 조용히 high 로 내린다.
>     - 레포가 덮어쓰는 길(P7)도 이미 있다. Claude Code 는 프로젝트 settings 의 model · effortLevel 을 받고, codex 는 신뢰한 프로젝트의 `.codex/config.toml` 을 받는다.
> case_for_current:
>   strongest: |
>     goal 둘째 줄은 「이게 한곳의 표를 안보는 느낌이었어」 다. 그리고 지침만 두는 방식은 이미 한 번 실패했다.
>     - 11-15 부터 지휘 문서에 「역할에 맞는 모델을 이름으로 싣고 … superpowers Model Selection 을 가리킨다」 가 있었다. 그런데도 Fable 이 담당자 · 하위 agent 로 불렸다.
>     - 원인은 구조다. 산문은 모델이 읽고 옮겨야 효력이 난다. superpowers 의 「most capable available model」 은 Fable 세션에서 그대로 Fable 로 풀린다.
>     - 산문은 codex 러너 · Workflow · 스크립트 걸음 같은 비모델 자리가 읽을 수 없다. P3(「agent만이 아니야」) 를 지침으로는 원리상 채우지 못한다.
>     - effort 도 같다. 새 모델의 기본은 medium 이고, 사용자 settings 의 effortLevel 은 Opus 5.5 · Sonnet 5.5 등에서 무시된다. 세션과 다른 모델로 뜬 하위 agent 는 세션 level 을 물려받지 않는다. 그래서 high 는 dispatch 마다 명시적으로 실어야 한다. 기억에 맡기면 조용히 medium 으로 떨어진다(S5 의 위험 넷).
>     - 스크립트가 읽는 값 하나는 이 실어 나르기를 결정적으로 만든다. Fable 을 거절하는 검사를 붙일 자리도 생긴다.
>     - prior-art 인 paseo-coordinator-board 도 등급 → 모델 후보 표 하나를 코드(shared/dispatch.ts)가 읽는 구조다.
>     - 레포에 이미 같은 모양의 선례가 있다. review_model 이 스크립트가 읽는 설정 값에 모델 이름을 적는다.
> premise_refutation:
>   hits: [P6, P8]
>   why: |
>     P6 — 근거 https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/SKILL.md 와 RC1 (plugins/spec-distill/references/conductor-dispatch.md 「모델 이름은 문서에 박지 않는다」).
>     - P1 은 「superpowers Model Selection 을 따른다」 고 했다. 그 본문은 설정 · 환경변수 · 모델 이름 없이, 리뷰를 「choose the model with the same judgment, scaled to the diff's size, complexity, and risk」 로 dispatch 마다 판단하게 한다.
>     - 방향이 정한 꼴은 「한 곳은 스크립트가 읽는 설정 값이고 거기에 역할별 모델 별칭을 적는다」 다. 이 꼴은 그 판단을 고정 값으로 바꾼다. diff 크기에 맞춘다는 P9 도 고정 값으로는 표현되지 않는다.
>     - 그래서 P6(이 꼴 그대로)은 P1 · P9 와 함께 참일 수 없다.
>     - 판정 agent 에 한정한 설정 값은 이 충돌 밖이다. RC4 · RC6 이 이미 그렇게 한다.
>     P8 — 근거 RC9 (plugins/quality-gates/scripts/run_codex_reviewer.sh 「추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 사용자 codex 설정이 지배한다」), RC10 (plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh 「리포 전역: 추론 강도 실행 인자 핀 없음」), https://learn.chatgpt.com/docs/config-file/config-basic.
>     - codex 에서 사용자 · 프로젝트 설정을 이기는 것은 CLI 플래그와 `-c`/`--config` 뿐이다(문서의 우선순위 1위).
>     - 그래서 「codex 칸에 high 를 싣는다」 는 러너에 `-c model_reasoning_effort=high` 를 넣는 일이 된다. 이것은 플러그인 전체를 훑는 레포 락이 RED 로 막는 행위 그 자체다.
>     - 락에 적힌 이유(xhigh 사용자를 조용히 내림)도 그대로 맞는다.
>     - 모델 `-m` 핀도 신뢰한 프로젝트의 `.codex/config.toml`(P7 의 레포 덮어쓰기)을 누른다.
> premise_list_challenge: |
>   1. P5 + P9 의 이음매가 비어 있다.
>      - qg 리뷰어 모델을 diff 크기 · 위험에 맞춰 누가 고르는지가 없다.
>      - RC6(docs/plugin-authoring.md: 게이트 판정에 들어가는 agent 에는 오케스트레이터가 `model` 인자를 넘기지 않는다)과 RC8(quality-pipeline SKILL.md 「Do not thread a `model:` override into any external dispatch」)은 writer 인 오케스트레이터의 선택을 막는다.
>      - 따라서 둘 중 하나여야 한다. 스크립트가 diff 크기에서 등급을 결정적으로 내든지, 이 규칙을 고친다는 전제가 목록에 있어야 한다.
>      - 이 자리는 「게이트일 때만 장치」 라는 기존 지침과도 맞는다. 판정 agent 쪽만은 스크립트가 읽는 값이 정당하다.
>   2. P7 은 지금 받쳐 줄 층이 없다.
>      - RC4(repo_defaults.py `_DEFAULTS` 의 review_model = None, 층은 로드맵 > 레포 설정 > 상수)에는 플러그인 수준 기본값이 없다.
>      - 「모든 레포를 다스린다」 는 새 기본층을 뜻한다. 그 층이 Fable 제외 · Opus 같은 모델 이름을 플러그인 코드에 박게 된다는 점이 OQ9 와 바로 부딪친다.
>   3. P2 를 지킬 수단이 전제에 없다. 생략하면 부모 모델을 물려받는다. 둘 중 하나가 함께 정해져야 P2 가 지켜진다.
>      - 모든 dispatch 가 model 을 늘 싣는다.
>      - CLAUDE_CODE_SUBAGENT_MODEL 바닥값을 둔다.
>   4. P4 를 실어 나를 수단이 전제에 없다.
>      - 사용자 settings 의 effortLevel 은 새 모델에서 무시되고, 세션과 다른 모델의 하위 agent 는 세션 level 을 물려받지 않는다.
>      - 그래서 dispatch 의 effort 인자 · 세션의 --effort · CLAUDE_CODE_SUBAGENT_EFFORT 가운데 무엇이 운반체인지가 정해져야 한다.
>   5. S3(설정 값 한 곳)와 사용자의 앞선 판단이 부딪친다.
>      - 11-15 판단(메모리 feedback_guidance_over_mechanism.md: 「레포 설정이 등급을 모델 이름으로 푸는 해결자」 를 뺌 · feedback_subagent_model_explicit.md: 「모델을 하드코딩 하란말은 아니였어」)과 S11 이 S3 와 맞선다.
>      - 사용자가 S11 로 S3 를 다시 연 것으로 읽는다. 이 두 메모리는 레포 밖 기록이라 repo_claims 에 넣지 않았다.
>   6. 같은 입력을 다시 받은 정황은 없다.
> recommendation: refined
> refined_takes: |
>   - 「한 곳의 표」 는 지킨다(goal 둘째 줄). 다만 값 표가 아니라 손잡이 표다. 자리는 conductor-dispatch.md 「모델 고르기」 이고, 칸은 자리 · 등급 · 그 자리가 읽는 손잡이다.
>     - 하위 agent · 담당자 세션: superpowers 등급. 별칭은 「가장 센 자리(설계 · 마지막 전체 리뷰) = Opus」 와 「Fable 은 부르지 않는다」 두 문장에만 쓴다(S11 · P2).
>     - effort: 모든 dispatch 에 high 를 명시한다(effort 인자 · --effort high). 원하면 CLAUDE_CODE_SUBAGENT_EFFORT 를 바닥으로 둔다.
>     - 판정 agent: 스크립트가 읽는 설정 값을 쓴다. 게이트라 장치를 둘 수 있는 자리다. 있는 review_model 해결자(RC4)를 qg 리뷰어 · 재비판까지 넓히고, 레포가 덮어쓰게 둔다. 값이 Fable 이면 거절한다.
>     - codex: 사용자 · 프로젝트 codex 설정이 정한다(지금 high). 표에는 「여기서 정한다」 만 적는다.
>   - OQ9 에 대한 답: 별칭은 판정 agent 설정 값과 「가장 센 = Opus · Fable 제외」 문장에만 적는다. 24행은 이 두 예외를 허용하도록 고친다.
> refined_drops: |
>   - 하위 agent · 담당자 세션의 역할별 모델 별칭을 스크립트가 읽는 설정 값에 적는 것. superpowers 의 판단을 고정 값으로 바꾸고, diff 크기에 따라 움직이지 못하며, 11-15 결정 · S11 과 부딪친다.
>   - codex 칸에서 모델 · high 를 실행 인자(`-m` · `-c model_reasoning_effort`)로 싣는 것. 레포 전역 락 RED, xhigh 사용자 하향, 프로젝트 `.codex/config.toml` 무시. 이 사용자에게는 얻는 것이 없다.
>   - Workflow · 스크립트 걸음이 모델 이름 설정을 읽게 하는 배선. 스크립트 걸음은 리더가 직접 돌려 모델을 띄우지 않는다(conductor-dispatch.md 표의 「스크립트 걸음」 행).
> evidence:
>   - url: "https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/SKILL.md"
>     supports: alternative
>     claim: "Model Selection 은 설정 파일 · 환경변수 · 모델 이름 없이 등급(fast/cheap · standard · most capable available)과 판단으로만 쓰였다. 리뷰는 「scaled to the diff's size, complexity, and risk」 로 dispatch 마다 고르고, 「Always specify the model explicitly」 를 요구한다. 설치본 7.0.2 의 140~162행과 내용이 같다."
>     touches: [P1, P6, P9]
>     decides: [OQ9]
>     source_kind: primary
>     checked_at: "2026-12-06"
>     certainty: confirmed
>   - url: "https://code.claude.com/docs/en/sub-agents"
>     supports: both
>     claim: |
>       - 하위 agent 모델의 우선순위: 호출 model 인자(별칭만 받음) > 정의의 model > CLAUDE_CODE_SUBAGENT_MODEL > 부모 모델. 생략하면 부모(Fable 세션이면 Fable)를 물려받는다.
>       - effort 의 우선순위: CLAUDE_CODE_EFFORT_LEVEL > 호출 effort > 정의 effort, 없으면 부모 effort > CLAUDE_CODE_SUBAGENT_EFFORT.
>       - 「On another model, that level doesn't apply」: 세션과 다른 모델의 하위 agent 는 세션 level 을 쓰지 않는다.
>     touches: [P2, P3, P4]
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-06"
>     certainty: confirmed
>   - url: "https://code.claude.com/docs/en/model-config"
>     supports: both
>     claim: |
>       - Fable 5.2 · Opus 5.5 · Sonnet 5.5 · Haiku 5.5 의 기본 effort 는 medium 이다.
>       - 사용자 settings 의 effortLevel 은 이 모델들에서 무시된다. 프로젝트 · local · managed settings 의 effortLevel 과 model 은 받는다.
>       - 따라서 high 는 명시적 운반체가 필요하다(원안 편). 레포 덮어쓰기는 프로젝트 settings 로 이미 된다(대안 편).
>     touches: [P4, P7]
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-06"
>     certainty: confirmed
>   - url: "https://learn.chatgpt.com/docs/config-file/config-basic"
>     supports: alternative
>     claim: "codex 설정의 우선순위는 CLI 플래그 · --config > 프로젝트 .codex/config.toml(신뢰한 프로젝트만) > --profile > 사용자 ~/.codex/config.toml > 시스템 > 내장 기본값이다. 레포 덮어쓰기는 codex 에 이미 있다. 플러그인이 강도를 강제하려면 -c 핀밖에 길이 없다."
>     touches: [P7, P8]
>     decides: []
>     source_kind: primary
>     checked_at: "2026-12-06"
>     certainty: confirmed
>   - url: "https://github.com/devbrother2024/paseo-coordinator-board"
>     supports: current
>     claim: "prior-art: 등급 → 모델 후보를 한 표(설정 → 모델 배정)에 두고, 기본 후보 선정은 코드(shared/dispatch.ts)가 정한다. 한 표를 기계가 읽는 구조다. 다만 앱 UI 설정이라 플러그인 설정 파일과 꼴이 같지는 않다."
>     touches: [P3, P6]
>     decides: [OQ9]
>     source_kind: primary
>     checked_at: "2026-12-06"
>     certainty: uncertain
> repo_claims:
>   - id: RC1
>     path: "plugins/spec-distill/references/conductor-dispatch.md"
>     anchor: "등급은 넷이다. … 모델 이름은 문서에 박지 않는다."
>     line: 24
>     claim: "11-15 결정: 등급 기준은 superpowers 를 가리키기만 하고 모델 이름은 문서에 박지 않는다. 역할별 별칭을 한 곳에 적는 방향과 바로 부딪친다."
>     touches: [P1, P6]
>     decides: [OQ9]
>   - id: RC2
>     path: "plugins/spec-distill/references/conductor-dispatch.md"
>     anchor: "담당자를 띄울 때마다 역할에 맞는 모델을 이름으로 싣고 고른 이유를 한 줄 알린다"
>     line: 23
>     claim: "지침에는 Fable 을 제외하는 문장이 없다. 싣지 않으면 세션 · 하위 agent 가 리더 모델로 뜬다고 적혀 있다. 지침만으로는 Fable 담당자를 막지 못한 구조적 빈틈이 여기다. 원안이 가장 강해지는 근거다."
>     touches: [P2, P3]
>     decides: [OQ9]
>   - id: RC3
>     path: "plugins/spec-distill/references/conductor-dispatch.md"
>     anchor: "생각 깊이는 다루지 않고, 한도에 걸렸을 때 등급을 내리는 규칙은 두지 않는다."
>     line: 26
>     claim: "지금 지침은 effort 를 다루지 않는다. P4 를 넣으려면 이 줄을 바꿔야 한다."
>     touches: [P4]
>     decides: []
>   - id: RC4
>     path: "plugins/spec-distill/scripts/repo_defaults.py"
>     anchor: "TEXT_KEYS = (\"test_command\", \"review_model\") · _DEFAULTS 의 \"review_model\": None · merge_layers"
>     line: 33
>     claim: "스크립트가 읽는 설정 값에 모델 이름을 적는 선례가 이미 있다(.devbrew.md 기본 브랜치 판, 로드맵 > 레포 설정 > 상수). 다만 플러그인 수준 기본값은 None(세션 모델)이다. 「모든 레포를 다스림」(P7)을 받칠 층은 없다."
>     touches: [P5, P6, P7]
>     decides: [OQ9]
>   - id: RC5
>     path: "plugins/spec-distill/references/conductor-dispatch.md"
>     anchor: "모델 칸은 해결자(`review_model`)의 값이 그 칸이 받는 이름일 때만 그 값을 싣고, 아니면 칸을 뺀다."
>     line: 25
>     claim: "판정 agent 는 리더가 고르지 않고 해결자 값을 쓴다. 판정 자리에 한해서는 「스크립트가 읽는 값」 이 지금 규칙이다."
>     touches: [P5]
>     decides: [OQ9]
>   - id: RC6
>     path: "docs/plugin-authoring.md"
>     anchor: "그 agent 의 출력이 **게이트 판정(verdict·findings)에 들어가면 인자를 넘기지 않는다.**"
>     line: 27
>     claim: "agent frontmatter 에는 model 키를 두지 않는다. dispatch 의 model 인자는 오케스트레이터 재량이지만 게이트 판정 agent 에는 넘기지 않는다. 오케스트레이터가 diff 크기로 qg 리뷰어를 고르는 P9 와 부딪친다. 사용자가 12-05 에 Law 문서를 지웠어도 이 본문은 레포에 남아 있다."
>     touches: [P5, P9]
>     decides: [OQ9]
>   - id: RC7
>     path: "plugins/quality-gates/README.md"
>     anchor: "Choosing a cheaper tier for devbrew subagents is the user's call, not the plugin's."
>     line: 143
>     claim: "qg 리뷰 agent 는 모델을 고정하지 않고 CLAUDE_CODE_SUBAGENT_MODEL 또는 세션 모델을 따른다(136행). 등급 선택은 사용자 settings 의 몫이다. 있는 손잡이가 환경변수다."
>     touches: [P5, P9]
>     decides: []
>   - id: RC8
>     path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
>     anchor: "Do not thread a `model:` override into any external dispatch."
>     line: 402
>     claim: "qg 는 외부 리뷰어 dispatch 에 model 을 싣지 않는다. 346행은 리뷰어 모델을 ${CLAUDE_CODE_SUBAGENT_MODEL:-세션 모델} 로 알린다. P5 · P9 를 넣으려면 이 두 자리를 고쳐야 한다."
>     touches: [P5, P9]
>     decides: []
>   - id: RC9
>     path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
>     anchor: "추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 사용자 codex 설정이 지배한다."
>     line: 226
>     claim: "하니스가 강도를 박으면 high/xhigh 사용자가 조용히 내려가 별 모델 적발력이 깎인다는 계약이다. codex 칸에 high 를 싣는 P8 과 정면으로 부딪친다."
>     touches: [P8]
>     decides: []
>   - id: RC10
>     path: "plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh"
>     anchor: "ok \"리포 전역: 추론 강도 실행 인자 핀 없음\""
>     line: 96
>     claim: "모든 플러그인(링크 포함)의 비주석 줄에서 `-c`/`--config` 와 model_reasoning_effort 가 한 줄에 함께 있으면 RED 다. codex 칸을 실행 인자로 구현하면 이 락이 막는다."
>     touches: [P8]
>     decides: []
>   - id: RC11
>     path: "plugins/spec-distill/README.md"
>     anchor: "| `review_model` | 통합 리뷰어 · 옮김 대조의 모델 | 없음(세션 모델) | 받는다 |"
>     line: 313
>     claim: "review_model 이 다스리는 자리는 통합 리뷰어 · 옮김 대조 둘뿐이다. qg 리뷰어 · 재비판은 이 값 밖이라, 「판정 agent 도 한 곳이 정한다」(P5)는 지금 갈라져 있다."
>     touches: [P5]
>     decides: [OQ9]
> ```

##### 게이트-전 확인
- 부착 evidence 1 (superpowers SDD) → P1 · P6 · P9 — 확인(설치본 7.0.2 152–155 · 160행 「Always specify the model explicitly」)
- 부착 evidence 2 (sub-agents) → P2 · P3 · P4 — 확인(조사 4 원문 재확인)
- 부착 evidence 3 (model-config) → P4 · P7 — 확인(요약 기반, 조사 2 · 3 · 4 와 일치)
- 부착 evidence 4 (codex config-basic) → P7 · P8 — 확인(조사 2 와 일치)
- 부착 evidence 5 (paseo) → P3 · P6 — 확인 못 함(shared/dispatch.ts 를 직접 읽지 않음, builder 도 uncertain) — M 에 넣지 않음
- hits P6 — 확인: superpowers 리뷰 모델은 dispatch 마다 diff 크기 · 위험으로 판단(P1 · P9)하는데, 역할별 별칭 고정 값은 그 판단을 표현하지 못한다
- hits P8 — 확인: 락 test_codex_runner_no_effort_pin.sh 96행이 플러그인 전역에서 `-c` 와 model_reasoning_effort 동행을 막는다
- 확인 RC18 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#모델 이름은 문서에 박지 않는다 — 주장과 일치
- 확인 RC19 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#담당자를 띄울 때마다 역할에 맞는 모델을 이름으로 싣고 — 주장과 일치(Fable 제외 문장 없음)
- 확인 RC20 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#생각 깊이는 다루지 않고 — 주장과 일치(26행)
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#TEXT_KEYS — 주장과 일치(review_model 기본 None)
- 확인 RC22 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#모델 칸은 해결자(`review_model`)의 값이 — 주장과 일치
- 확인 RC23 — 확인 — docs/plugin-authoring.md#게이트 판정(verdict·findings)에 들어가면 인자를 넘기지 않는다 — 주장과 일치(27행)
- 확인 RC24 — 확인 — plugins/quality-gates/README.md#Choosing a cheaper tier for devbrew subagents is the user's call — 주장과 일치(143행)
- 확인 RC25 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Do not thread a `model:` override — 주장과 일치(402행)
- 확인 RC26 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#추론 강도 핀하지 않는다 — 주장과 일치
- 확인 RC27 — 확인 — plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh#리포 전역: 추론 강도 실행 인자 핀 없음 — 주장과 일치(96행)
- 확인 RC28 — 확인 — plugins/spec-distill/README.md#| `review_model` | 통합 리뷰어 · 옮김 대조의 모델 — 주장과 일치(313행)
- 근거 5 중 부착 4 · 리포 주장 11 중 확인 11

##### 사용자 선택
S12 — 보완 · S13 (덧붙인 말)
- 기각 — 하위 agent · 담당자 세션의 역할별 모델 별칭을 스크립트가 읽는 설정 값에 고정 · codex 에 모델 · high 를 실행 인자로 핀 · Workflow · 스크립트 걸음의 모델 이름 배선 → superpowers 의 판단을 고정 값으로 바꾸고, 레포 전역 락이 codex 핀을 막으며, 11-15 결정 · S11 과 부딪친다 — verdict: refined — ST1 — 부착 4/5

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-06) — web: enabled

## 5. 프로세스 로그

- round 1: (a) · (b) — 범위 조사(조사 1)와 seed 대조, 판정 agent 와 한 곳의 꼴을 물음 → S2 · S3
- round 2: (a) · (b) — 공식 문서 조사(조사 2)와 맹점 조사(조사 3), 본체 재확인(조사 4) → S4 · S5 · S6
- round 3: (b) — 가장 센 자리 · qg 리뷰어 · codex · 레포 덮어쓰기 → S7 · S8 · S9 · S10
- round 4: (b) · (d) — 가장 센 자리 다시 묻기 → S11(하드코딩 의심)
- round 5: (b) — 반대 논거(ST1, 조사 5) 처분 → S12 · S13
- round 6: (b) · (d) — 설정 파일에 적을 것과 근본 문제 확인 → S14 · S15
- round 7: (b) — 남은 열린 질문을 설계로 → S16 · S17
- round 8: (a) — 포화 판정 1 의 빈 곳 조사(조사 6–10) · 포화 판정 2
- round 9: (b) — 포화 판정 2 처분 → S18(사용자 종료 — 마지막 판정 아직)
- 정정: R8 · R9 기록의 「조사 호출 9/60」 은 잘못 센 값이고 맞는 값은 8/60 이다(본체 직접 조사는 상한에 세지 않는다)
- 정정: R9 에서 반복이 아닌 빈 곳을 조사하지 않고 처분을 물었다(본체 실수) — 사용자 답은 「사용자 종료 — 마지막 판정 아직」 으로 기록했다

- 확인 RC1 — 확인 — docs/plugin-authoring.md#agent frontmatter 에 `model` 키를 두지 않는다 — 주장과 일치(26 · 27행, 판정 agent 는 dispatch 시 model 인자도 넘기지 않음)
- 확인 RC2 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#**모델 고르기.** — 주장과 일치(23–25행: 이름으로 싣기 · 등급 넷 · 이름은 문서에 박지 않음 · 판정 agent 는 review_model 만)
- 확인 RC3 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#리뷰어 모델: ${CLAUDE_CODE_SUBAGENT_MODEL:-세션 모델} — 주장과 일치(346행)
- 확인 RC4 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#TEXT_KEYS — 주장과 일치(33행, epic-conductor SKILL 131 · 150행이 review_model 을 모델 칸에)
- 확인 RC5 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Do not thread a `model:` override into any external dispatch. — 주장과 일치(401–402행)
- 확인 RC6 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 주장과 일치(226행)
- 확인 RC7 — 확인 — ~/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/skills/subagent-driven-development/SKILL.md#Model Selection — 주장과 일치(140–152행, 최종 전체 리뷰는 세션 기본이 아닌 가장 센 모델)
- 확인 RC8 — 반증 — docs/superpowers/plans/2026-11-29-leader-step-guides-plan2.md#실행 권장 — 그 자리의 줄 패턴은 실재하지만 Model Selection 을 적은 계획 문서는 14개이고 주장은 20개 이상이었다
- 확인 RC9 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#역할을 보고 고른 모델 — 주장과 일치(214행)
- 확인 RC10 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 주장과 일치(조사 3 의 RC1)
- 확인 RC11 — 확인 — plugins/quality-gates/README.md#qg 리뷰 agent(`code-recritic` · `security-reviewer`)는 모델을 고정하지 않는다 — 주장과 일치(136행, 149행에 FORCE 는 2.1.261 에서 frontmatter inherit 를 덮는 것만 쟀다고 적힘)(조사 3 의 RC2)
- 확인 RC12 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#리뷰어 모델: ${CLAUDE_CODE_SUBAGENT_MODEL:-세션 모델} — 주장과 일치(346행)(조사 3 의 RC3)
- 확인 RC13 — 확인 — docs/plugin-authoring.md#agent frontmatter 에 `model` 키를 두지 않는다 — 주장과 일치(26행, effort 키 규칙은 없음)(조사 2 의 RC1)
- 확인 RC14 — 확인 — plugins/spec-distill/dependencies.md#| claude-code | 2.1.332 | 2026-11-30 | 기록 | — 주장과 일치(20행)(조사 2 의 RC2)
- 확인 RC15 — 반증 — docs/superpowers/specs/2026-08-07-codex-usage-unification-design.md#codex 실측 환경 — 그 자리는 없는 경로이고 문서는 docs/archive/specs/2026-08-07-codex-usage-unification-design.md 에 있으며 주장은 docs/superpowers/specs/ 경로였다(조사 2 의 RC3)
- 확인 RC16 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#추론 강도 핀하지 않음 — 주장과 일치(락 plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh 실재, KEY='model_reasoning_effort')(조사 2 의 RC4)
- 확인 RC17 — 미확인 — ~/.claude/projects/-Users-jeonghokim-Downloads-devbrew/memory/reference_workflow_law2_agenttype.md#agent() 옵션 — 메모리 10행에 model · effort 가 적혀 있지만 레포 밖 2차 기록이고 지금 판의 공식 문서에서 effort 옵션을 찾지 못했다(조사 2 의 RC5)
- 확인 RC18 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#모델 이름은 문서에 박지 않는다 — 주장과 일치
- 확인 RC19 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#담당자를 띄울 때마다 역할에 맞는 모델을 이름으로 싣고 — 주장과 일치(Fable 제외 문장 없음)
- 확인 RC20 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#생각 깊이는 다루지 않고 — 주장과 일치(26행)
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#TEXT_KEYS — 주장과 일치(review_model 기본 None)
- 확인 RC22 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#모델 칸은 해결자(`review_model`)의 값이 — 주장과 일치
- 확인 RC23 — 확인 — docs/plugin-authoring.md#게이트 판정(verdict·findings)에 들어가면 인자를 넘기지 않는다 — 주장과 일치(27행)
- 확인 RC24 — 확인 — plugins/quality-gates/README.md#Choosing a cheaper tier for devbrew subagents is the user's call — 주장과 일치(143행)
- 확인 RC25 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Do not thread a `model:` override — 주장과 일치(402행)
- 확인 RC26 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#추론 강도 핀하지 않는다 — 주장과 일치
- 확인 RC27 — 확인 — plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh#리포 전역: 추론 강도 실행 인자 핀 없음 — 주장과 일치(96행)
- 확인 RC28 — 확인 — plugins/spec-distill/README.md#| `review_model` | 통합 리뷰어 · 옮김 대조의 모델 — 주장과 일치(313행)
- 확인 RC29 — 확인 — docs/superpowers/specs/2026-08-22-subagent-adjudication-contract-design.md#agentType: 'plugin-audit:plugin-auditor' — 주장과 일치(422행)(조사 6 의 RC1)
- 확인 RC30 — 확인 — plugins/spec-distill/dependencies.md#| claude-code | 2.1.332 | — 주장과 일치(조사 6 의 RC2)
- 확인 RC31 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#**시작 구성** — 주장과 일치(372행, 리뷰어 선택은 모델 판단 · 신호 계산 스크립트 없음)(조사 7 의 RC1)
- 확인 RC32 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`degraded: no` 면 `$resolved_scope_file_count` = `files:` 값 — 주장과 일치(284행 부근, 나눠 돌림은 398행)(조사 7 의 RC2)
- 확인 RC33 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#리뷰어 모델: ${CLAUDE_CODE_SUBAGENT_MODEL:-세션 모델} — 주장과 일치(조사 7 의 RC3)
- 확인 RC34 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Do not thread a `model:` override into any external dispatch. — 주장과 일치(조사 7 의 RC4)
- 확인 RC35 — 확인 — docs/plugin-authoring.md#agent frontmatter 에 `model` 키를 두지 않는다 — 주장과 일치(조사 7 의 RC5)
- 확인 RC36 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#TEXT_KEYS — 주장과 일치(조사 7 의 RC6)
- 확인 RC37 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#모델 칸은 해결자(`review_model`)의 값이 — 주장과 일치(조사 7 의 RC7)
- 확인 RC38 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#model: "<review_model — 받는 이름일 때만>" — 주장과 일치(131 · 150행)(조사 7 의 RC8)
- 확인 RC39 — 확인 — plugins/spec-distill/CHANGELOG.md#리뷰 모델을 로드맵 머리말이 아니라 해결자 — 주장과 일치(937행)(조사 7 의 RC9)
- 확인 RC40 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#merge_layers — 주장과 일치(211행)(조사 8 의 RC1)
- 확인 RC41 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#check_layer — 주장과 일치(192행)(조사 8 의 RC2)
- 확인 RC42 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#strict_frontmatter — 주장과 일치(146행)(조사 8 의 RC3)
- 확인 RC43 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#_outside_repo — 주장과 일치(375 · 668행)(조사 8 의 RC4)
- 확인 RC44 — 확인 — plugins/spec-distill/.claude-plugin/plugin.json#"version" — 주장과 일치(plugins/ 아래 userConfig · user_config · CLAUDE_PLUGIN_OPTION 0건)(조사 8 의 RC5)
- 확인 RC45 — 확인 — docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/official-device-probe.md#K11 — 주장과 일치(53 · 134행)(조사 8 의 RC6)
- 확인 RC46 — 확인 — docs/superpowers/intent/2026-12-06-model-routing-brief-context.state.md#OQ14 — 주장과 일치(조사 8 의 RC7)
- 확인 RC47 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#등급은 넷이다 — 주장과 일치(24행)(조사 9 의 RC1)
- 확인 RC48 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#모델 칸은 해결자 — 주장과 일치(조사 9 의 RC2)
- 확인 RC49 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#생각 깊이는 다루지 않고 — 주장과 일치(조사 9 의 RC3)
- 확인 RC50 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#TEXT_KEYS — 주장과 일치(조사 9 의 RC4)
- 확인 RC51 — 확인 — docs/plugin-authoring.md#dispatch 시점의 `model` 인자는 오케스트레이터의 재량이다 — 주장과 일치(조사 9 의 RC5)

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 4 · 재리뷰 카운트 2 · 추가 라운드 1 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 10건 · 열린 채 남은 항목 0건 — 고친 곳 2건(54d639fc#r4.1 · ae71e8f6#r4.1)과 4라운드 결정 둘(D4.9 · D4.10)의 수정은 brief 에 반영했으나 사용자가 추가 라운드를 열지 않아 리뷰가 다시 보지 않았다 · D1.3 · D2.5 가 넣은 강제 장치 후보는 사용자 말(S24 · S26)로 거뒀다 — 엔진의 결정 기록 명령이 그 재결정을 받지 않아 §8 에는 없다
- codex: 없음 — exit_nonzero(사용 한도, 라운드 1–4 네 번 모두) · 웹: Claude doc-critic-web · codex 켜짐
- degrade: codex:exit_nonzero

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ R1 선택:
  > "한 곳이 정한다 — 판정에 들어가는 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)의 모델도 한 곳이 정한다"
- **S3** ☑ R1 선택:
  > "설정 값 한 곳 — 한 곳을 스크립트가 읽는 설정 값으로 둔다"
- **S4** ☑ R2 선택:
  > "받고 실측은 설계 때 — Claude Code · codex 공식 문서의 모델 · 추론 강도 지정 수단을 근거로 받는다"
- **S5** ☑ R2 선택:
  > "스크립트 설정은 하니스가 모름, 환경변수는 모든 층을 누름, 사용자 settings 는 무시·기본 medium, 호출 인자가 한 곳을 덮음 — 설계가 이 위험 넷을 다룬다"
- **S6** ☑ R2 선택:
  > "플러그인이 도는 모든 레포 — 한 곳이 devbrew 플러그인이 도는 모든 레포를 다스린다"
- **S7** 🗣 R3 답:
  > "fable"
- **S8** ☑ R3 선택:
  > "diff 크기·위험에 맞춰 — qg 리뷰어 모델은 superpowers 리뷰 지침대로 diff 크기 · 위험에 맞춰 고른다"
- **S9** ☑ R3 선택:
  > "codex 칸에 모델·high — 한 곳에 codex 칸을 따로 두고 모델과 추론 강도 high 를 싣는다"
- **S10** ☑ R3 선택:
  > "레포가 덮어쓸 수 있다 — devbrew 플러그인을 쓰는 레포가 한 곳의 값을 덮어쓸 수 있다(Fable 금지는 그대로)"
- **S11** 🗣 R4 답:
  > "opus로 하자 그런데 지금 하는 방식이 너무 하드코딩 같은데 superpowers나 기존은 어떻지"
- **S12** ☑ R5 선택:
  > "보완 — ST1 을 보완으로 처분한다"
- **S13** 🗣 R5 답:
  > "2, 결국 지휘자가 fable일때가 많을테니 그거를 고려하면 좋을거 같아 담당자는 Opus일거고 이게 내가 생각하는 확실한 모습이야 나머지는 지금 비어져 있다보니 지금 채우는거고. 이거 모델이나 effort들도 mod에서 보이려나 옆세션이 대시보드를 만들고 있거든 거기에 전달하자 가장쎈이 뭐인지 정할 수 있게 그리고 설정을 바꾼다면 사람이 바꿀 수 있겠지 전체적으로 config driven으로 feature/artifact-dashboard"
- **S14** ☑ R6 선택:
  > "등급 → 모델 전부 — 설정 파일에 superpowers 세 등급(빠름 · 표준 · 가장 센) 각각의 모델을 적고, 어느 등급을 쓸지는 superpowers 판단대로 띄울 때마다 고른다"
- **S15** ☑ R6 선택:
  > "맞다 — 근본 문제는 Fable 을 일꾼으로 막는 장치가 없고, 모델 · 추론 강도를 정하는 자리마다 보는 곳이 달라 사람이 한 곳에서 보고 바꿀 수 없다는 것"
- **S16** ☑ R7 선택:
  > "설계로 넘긴다 — 남은 열린 질문 셋을 설계에서 정한다"
- **S17** 🗣 R7 답:
  > "1, 내생각에 모델 effort 둘다 config 드리븐으로 되게 하자 "
- **S18** ☑ R9 선택:
  > "포화로 보고 brief 로"
- **S19** ☑ R10 선택:
  > "고친다 — codex 도 한 곳 따름 — codex 도 한 곳을 따르되 실행 인자 핀은 쓰지 않고, 무엇으로 싣는지는 열린 질문으로 둔다"
- **S20** ☑ R10 선택:
  > "고친다 — 근거 S1 · S17 — 목표 「추론 강도는 모든 자리에서 high」 의 근거 표기를 ⟨S1 · S17⟩ 로 바꾼다"
- **S21** ☑ R10 선택:
  > "고친다 — 훅을 후보에 넣음 — Agent 도구용 PreToolUse 훅을 Fable 금지 수단 후보에 넣는다"
- **S22** ☑ R10 선택:
  > "고친다 — 금지가 설정 위 — 어느 층에 Fable 을 적어도 일꾼 자리에서는 거부하고 알린다"
- **S23** ☑ R11 선택:
  > "고친다 — mod 를 후보·순서에 — Claude Code mod 의 agent.spawn 을 외부 사례 · 모델 순서 맨 위 · Fable 금지 수단 후보에 넣는다"
- **S24** 🗣 R12 답:
  > "억지로 진행하기 위해서 이상한 아키를 만들지는 말자 이상한 장치나"
- **S25** ☑ R12 선택:
  > "설계 쪽 — 장치 후보"
- **S26** ☑ R12 선택:
  > "이대로 낮춘다 — Fable 강제 장치(PreToolUse 훅 · Claude Code mod agent.spawn)를 수단 후보에서 빼고, C14 를 「강제 장치 없이 지침과 설정으로 지킨다」로, Non-goal 에 「진행을 위해 새 강제 장치를 만들지 않는다」"
- **S27** 🗣 R13 답:
  > "나는 가능하면 스킬로가고 모델이 선택하는 방향으로"
- **S28** ☑ R13 선택:
  > "이대로 넣는다 — 제약 C16(구현은 가능하면 스킬(지침)로 가고, 등급 · 모델은 띄울 때마다 모델이 고른다)과 §0 한 구절, OQ13 에 「모델이 고른다」 방향"
- **S29** ☑ R13 선택:
  > "설정 값 유지 — 스킬이 읽음 — config driven 을 지키고 값은 스킬이 읽어 모델이 고른다"
- **S30** ☑ R14 선택:
  > "고친다 — 이유만 적고 모델이 고름 — qg 리뷰어 등급은 모델이 고르는 방향을 지키고, 판정 agent 규칙이 생긴 이유(결과를 만든 쪽이 자기 리뷰어의 세기를 고르는 구조를 막는다)를 OQ13 · K13 에 적는다"
- **S31** ☑ R14 선택:
  > "고친다 — 담당자는 가장 센 등급 — 담당자 세션은 설정의 가장 센 등급을 따른다(지금 Opus), 사람이 그 등급을 바꾸면 따라간다"

## 7. 확산 원자료

- «cc-sub-agents» — https://code.claude.com/docs/en/sub-agents — 하위 agent 모델 · 추론 강도 순서, 호출 인자는 별칭만
- «cc-model-config» — https://code.claude.com/docs/en/model-config — 추론 강도 순서, 새 모델 기본 medium, 사용자 settings effortLevel 무시
- «cc-env-vars» — https://code.claude.com/docs/en/env-vars — CLAUDE_CODE_SUBAGENT_EFFORT · CLAUDE_CODE_SUBAGENT_MODEL_FORCE 행
- «cc-workflows» — https://code.claude.com/docs/en/workflows — Workflow agent 모델 순서, effort 옵션 부재
- «cc-plugins-reference» — https://code.claude.com/docs/en/plugins-reference — userConfig 저장 자리와 읽는 길
- «cc-settings» — https://code.claude.com/docs/en/settings — settings 우선순위, 환경변수는 층이 아님
- «codex-config» — https://learn.chatgpt.com/docs/config-file/config-basic — codex model · model_reasoning_effort 와 실행 인자 우선
- «superpowers-sdd» — https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/SKILL.md — Model Selection 세 등급과 리뷰 비례
- «paseo» — https://github.com/devbrother2024/paseo-coordinator-board — 다른 레포의 모델 등급표(Phase 0 참고)
- «herdr-app» — https://context7.com/herdrdev/herdr-app/llms.txt?tokens=10000 — herdr-app mod 구조(2차 거울)
- «cc-mods» — https://code.claude.com/docs/en/plugins/mods/reference.md — Claude Code mod 의 agent.spawn · register(options = userConfig) · turn.step (brief 리뷰 2라운드가 인용 · 본체는 agent.spawn 만 cc-sub-agents 로 확인)

## 8. 리뷰 결정

- D1.1 · r1 · adopt · 0138b17b#r1.1 · "고친다 — codex 도 한 곳 따름 (권장)" — 사용자는 codex 호출도 한 곳의 모델과 추론 강도를 따르는 자리로 골랐다. 그런데 문서는 'codex 는 사용자 · 프로젝트 codex 설정을 따른다' 를 정한 것으로 적어 codex 를 한 곳 밖으로 뺐다. 사용자가 버린 것은 '실행 인자로 핀하는 방법' 이지 'codex 가 한 곳을 따르는 것' 자체가 아니다. 원문이 두 가지로 읽히므로 사용자가 정해야 한다 (확정 목록, 해결로 적힌 OQ4)
- D1.2 · r1 · adopt · 0fbd6ae3#r1.1 · "고친다 — 근거 S1 · S17 (권장)" — '추론 강도는 모든 자리에서 high' 라는 목표의 근거로 S17 만 달려 있는데, S17 은 '설정으로 정한다' 만 말하고 high 는 말하지 않는다. high 는 첫 요청에서 나온 말이다. 목표 절은 보호 절이라 근거 표기를 바꾸는 것도 사용자의 결정이다
- D1.3 · r1 · adopt · 27d0b627#r1.1 · "고친다 — 훅을 후보에 넣음 (권장)" — 문서는 하니스가 모델을 강제할 길이 환경변수로 모든 일꾼을 한 모델로 누르는 것뿐이라고 적지만, Claude Code 의 공식 훅은 하위 agent 를 띄우기 직전에 고른 모델을 보고 막거나 바꿀 수 있다. 사용자가 짚은 근본 문제인 'Fable 을 일꾼으로 막는 장치가 없다' 를 등급 분기를 죽이지 않고 막을 수단이 있는 셈이다. 훅으로 막는 쪽과 지침과 설정만 두는 쪽 중 어느 것으로 갈지 정해야 한다 (위험 K4)
- D1.4 · r1 · adopt · abf668a4#r1.1 · "고친다 — 금지가 설정 위 (권장)" — Fable 은 일꾼으로 부르지 않는다는 결정과, 사람이 설정에서 가장 센 모델을 직접 고른다는 결정이 서로 부딪친다. 사람이 설정의 가장 센 등급을 Fable 로 바꾸면 그 값을 따를지 막을지 문서에 없다
- D2.5 · r2 · adopt · b73addba#r2.1 · "고친다 — mod 를 후보·순서에 (권장)" — Claude Code 플러그인이 싣는 mod 는 하위 agent 가 뜰 때마다 모델을 정하고, 그 값이 호출 인자까지 이깁니다. 문서는 이 장치를 모델 순서에도 Fable 금지 수단 후보에도 넣지 않았습니다. 설계가 이 장치를 한 곳의 값을 실어 나르는 수단 후보로 볼지는 사용자가 정할 일입니다.
- D3.6 · r3 · adopt · 14b32652#r3.1 · "현재 변경 유지(채택) — 제약 절 S24–S29 반영 (권장)" — finding 없이 바뀜: 2. 제약 (modified)
- D3.7 · r3 · adopt · 402da1b4#r3.1 · "고친다(채택) — skill effort 후보 추가 (권장)" — 추론 강도를 실을 수단의 후보 목록(OQ12)이 공식 문서와 맞지 않는다. 빠진 것은 두 길이다. 하나는 skill 정의의 effort 다. 이 값은 그 턴에 띄우는 하위 agent 까지 닿고 CLAUDE_CODE_SUBAGENT_EFFORT 보다 앞서서 「가능하면 스킬로」 결정과 바로 맞물린다. 다른 하나는 사용자 settings 의 모델별 값(modelSettings)이다. 반대로 후보에 든 「세션 --effort」 는 이 brief 의 결정 아래서 하위 agent 에 끝내 닿지 않는다. 세션과 다른 모델로 뜬 하위 agent 에는 적용되지 않는데, 지휘 세션은 대개 Fable 이고 일꾼은 Fable 이 아니기 때문이다. 고를 두 상태는 이렇다: 후보 목록을 공식 문서 사실로 다시 세워 설계에 넘긴다 / 지금 목록 그대로 넘긴다.
- D3.8 · r3 · adopt · 9e5ecd9f#r3.1 · "현재 변경 유지(채택) — Non-goal 추가 유지 (권장)" — finding 없이 바뀜: 1. Goal · Non-goal (modified)
- D4.9 · r4 · adopt · 402da1b4#r4.1 · "고친다(채택) — 이유만 적고 모델이 고름 (권장)" — qg 리뷰어 등급을 모델이 고르게 하면, 리뷰받을 결과를 만든 쪽이 자기 리뷰어의 세기를 고르게 된다. 판정 agent 에 모델 인자를 넘기지 않는다는 레포 규칙은 바로 이 구조를 막으려고 생겼다. 그런데 문서는 규칙과 부딪친다는 사실만 적고 규칙이 생긴 이유는 적지 않았다. 고를 상태는 둘이다. 띄우는 쪽이 판정 agent 의 등급도 고르거나, 판정 agent 만은 설정에 적힌 값을 그대로 싣고 띄우는 쪽은 고르지 않는다 (OQ13 · 위험 K13).
- D4.10 · r4 · adopt · abf668a4#r4.1 · "고친다(채택) — 담당자는 가장 센 등급 (권장)" — 담당자 세션을 Opus 로 정한 결정이 다른 두 결정과 부딪친다. 하나는 등급과 모델을 띄울 때마다 설정의 세 등급 가운데서 고른다는 결정이고, 다른 하나는 역할별 모델 고정을 버린다는 결정이다. 고를 상태는 셋이다. 담당자 세션이 설정의 가장 센 등급을 따르거나(기본은 Opus), 다른 일꾼처럼 띄울 때마다 등급을 고르거나, 설정과 상관없이 늘 Opus 로 뜬다 (C11 · C12 · C16 · Non-goal).
- docreview 계수 — spec-distill-59ec298a/2026-12-06-model-routing-brief-context-f7828b4f822545fb r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-06-model-routing-brief-context-f7828b4f822545fb r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-06-model-routing-brief-context-f7828b4f822545fb r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-06-model-routing-brief-context-f7828b4f822545fb r4: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
