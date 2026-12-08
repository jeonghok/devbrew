---
type: context-state
seed: docs/superpowers/intent/2026-12-05-model-routing-intent.md
session_id: 17669edf-440b-4ab8-8de9-b1b5f1ca2d3a
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "S15 — 근본 문제: Fable 을 일꾼(하위 agent · 담당자)으로 막는 장치가 없고, 모델 · 추론 강도를 정하는 자리마다 보는 곳이 달라 사람이 한 곳에서 보고 바꿀 수 없다", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "S4 — Claude Code · codex 공식 문서의 모델 · 추론 강도 지정 수단(조사 2 · 4)을 근거로 받고 실측은 설계 때. Phase 0 의 paseo 등급표는 S1 원문에서 사용자가 superpowers 를 따르자고 줄인 것으로 처분됨", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "S12 — ST1 보완(refined): 한 곳의 표는 지키되 자리마다 쓰는 장치를 적고, 하위 agent · 담당자 세션의 역할별 이름 고정 · codex 실행 인자 핀 · Workflow 배선을 버림. S13 이 지휘자는 Fable 일 때가 많고 담당자는 Opus 라는 모습과 config driven 을 더함", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "S5 — 맹점 조사(조사 3)의 위험 넷(스크립트 설정은 하니스가 모름 · 환경변수는 모든 층을 누름 · 사용자 settings 무시 · 기본 medium · 호출 인자가 한 곳을 덮음)을 설계가 다룬다. 나머지 둘(모델 지원 수준 · codex 계약)은 OQ4 로 이월", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "S16 · S17 — 남은 열린 질문 OQ12(추론 강도 운반체 — 모델과 함께 config driven, S17) · OQ13(qg 리뷰어 등급을 누가 고르는가) · OQ14(플러그인 기본층과 설정 파일의 자리 · 키 모양)를 설계로 넘긴다", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "조사 1 이 repo_claims 를 처음 냈다 — 조사 행위가 이 차원을 함의한다", status: closed, evidence: "S12 — 레포 주장(RC1–RC28)의 처분: ST1 보완에서 판정 agent 설정 값 · codex 비핀 계약과 락 · 지휘 지침 24행을 근거로 받음", reopened: 0, reopen_log: []}
    - {name: rule_conflicts, rationale: "판정 agent 모델 인자 금지(RC1) · qg 외부 dispatch 모델 금지(RC5) · codex 비핀 계약(RC6)과 그 테스트가 한 곳을 보게 하는 길과 부딪힌다 — 조사 1 제안 1·6 을 합침", status: closed, evidence: "S12 · S9 — codex 는 사용자 · 프로젝트 codex 설정(비핀 계약 · 락 유지, S9 의 실행 인자 핀은 ST1 에서 버림). 판정 agent 모델 인자 금지(plugin-authoring 27행 · qg SKILL 402행)는 판정 agent 를 설정 값으로 정하는 S2 · S12 와 맞물려 설계가 고친다", reopened: 0, reopen_log: []}
    - {name: single_place_shape, rationale: "한 곳이 데이터(설정 키)인지 지침(문서 링크)인지, 모델 이름을 박는지 · 덮어쓰기를 남기는지 — 조사 1 제안 2·3 을 합침", status: closed, evidence: "S3 · S6 · S10 · S13 · S14 — 사람이 바꾸는 설정 파일에 superpowers 등급 → 모델과 추론 강도를 적고, 모든 레포를 다스리며 레포가 덮어쓰고, 대시보드가 보인다", reopened: 0, reopen_log: []}
    - {name: fable_exclusion_point, rationale: "Fable 을 어디서 막는지와 가장 센 자리(설계 · 마지막 전체 리뷰)에 무엇이 오는지 — 조사 1 제안 4", status: closed, evidence: "S11 · S13 — 가장 센 자리와 담당자 세션은 Opus, 지휘 세션만 사용자가 고른다(대개 Fable)", reopened: 0, reopen_log: []}
    - {name: effort_delivery, rationale: "추론 강도 high 를 하위 agent · 세션 · codex · Workflow 에 싣는 수단이 있는지 — 조사 1 제안 5", status: closed, evidence: "S4 · S5 — 공식 수단(dispatch effort 인자 · --effort · CLAUDE_CODE_SUBAGENT_EFFORT · 프로젝트 settings)을 근거로 받고 위험 넷을 설계가 다룬다. 운반체 선택은 OQ12", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: fable_exclusion_point
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 2, steelman_builder: 1, repo_researcher: 1, open_researcher: 3}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage-mapper, round: 1, batch: 1, changed: [], opened: [OQ1, OQ2], summary: "파생 차원 제안 · seed 현재 상태 서술 대조 · 판정 agent 가 세션 모델을 따르는 규칙 발견"}
    - {n: 2, device: open-researcher, round: 2, batch: 2, changed: [OQ3, OQ4], opened: [OQ5], summary: "Claude Code · codex 의 모델 · 추론 강도 지정 수단과 우선순위"}
    - {n: 3, device: blind-spot-prober, round: 2, batch: 2, changed: [OQ3], opened: [], summary: "숨은 가정 셋 · 실패 양식 넷"}
    - {n: 4, device: orchestrator, round: 2, batch: 3, changed: [], opened: [], summary: "웹 1차 재확인 · 레포 주장 V1"}
    - {n: 5, device: steelman-builder, round: 5, batch: 4, changed: [], opened: [], summary: "ST1 — 한 곳을 모델 이름을 적은 설정 값으로 두는 방향 vs 지침 + 있는 장치"}
    - {n: 6, device: open-researcher, round: 8, batch: 5, changed: [], opened: [], summary: "Workflow agent() 의 model 은 간접 확인 · effort 칸은 문서에 없음 · CLAUDE_CODE_SUBAGENT_EFFORT 는 workflow agent 에도 닿음"}
    - {n: 7, device: repo-researcher, round: 8, batch: 5, changed: [], opened: [], summary: "qg 는 diff 크기 · 위험을 등급으로 바꾸는 스크립트가 없음 · 판정 agent 모델 금지 문면의 범위"}
    - {n: 8, device: open-researcher, round: 8, batch: 5, changed: [], opened: [], summary: "userConfig 는 사용자 settings 에만 저장 · 스크립트에 안 닿음 · repo_defaults 에 플러그인 기본층 끼울 자리"}
    - {n: 9, device: blind-spot-prober, round: 8, batch: 5, changed: [], opened: [], summary: "세 등급 vs 레포 넷 · 설정은 모델 준수에 머묾 · 호출 인자는 별칭만 · 대시보드는 설정 값과 실제 모델이 다를 수 있음"}
    - {n: 10, device: orchestrator, round: 8, batch: 6, changed: [], opened: [], summary: "웹 1차 재확인 넷 · 레포 주장 V1 RC29–RC51 · 대시보드 세션 회신"}
  saturation_log:
    - {k: 1, round: 7, verdict: not_saturated, basis: "묶음 4(조사 5 steelman)가 OQ2 · OQ4 · OQ7 · OQ9 를 바꾸고 OQ12 · OQ13 · OQ14 를 열었다", gaps: ["confirm/orchestrator — 격리 설치에서 effort 운반체 넷 실측 [OQ12, OQ3]", "confirm/open-researcher — Workflow agent() 의 effort · model 칸과 환경변수 전달 [OQ12, OQ3]", "confirm/repo-researcher — qg 가 계산하는 diff 크기 · 위험 신호와 판정 agent 모델 금지의 범위 [OQ13, OQ7]", "explore/open-researcher — 플러그인 기본층 자리(plugin.json userConfig · repo_defaults 층 · herdr mod 가 읽는 꼴) [OQ14, OQ11]", "confirm/blind-spot-prober — S13 · S14 의 등급 → 모델 설정과 ST1 refined_drops 첫 항목이 같은 표를 가리키는가 [OQ2, OQ9, OQ14]"], user_choice: null}
    - {k: 2, round: 8, verdict: not_saturated, basis: "묶음 5 · 6 이 OQ12 · OQ13 · OQ14 를 바꾸고 대시보드가 보일 값(설정 값인가 실제 모델인가)을 열었다", gaps: ["confirm/orchestrator — 플러그인 기본층 파일 자리를 대시보드 세션과 맞춤 [OQ14]", "confirm/repo-researcher — 판정 agent 모델 금지와 review_model 의 git 이력 [OQ13]", "confirm/open-researcher — 프로젝트 settings 의 effortLevel · modelSettings 가 새 모델에서 받아지는가 [OQ12]", "confirm/repo-researcher — 담당자 세션이 effort 환경변수를 물려받는가 [OQ12]", "explore/blind-spot-prober — 대시보드에 실제로 뜬 모델 · 추론 강도를 보일 출처 [OQ14]", "confirm/repo-researcher — 등급은 넷 vs superpowers 셋, 설정 키 수 [OQ14, OQ13]"], user_choice: S18}
  open_decisions:
    - {id: OQ1, text: "판정에 들어가는 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)의 모델도 한 곳이 정하는가", dimension: fable_exclusion_point, status: resolved, resolved_by: S2}
    - {id: OQ2, text: "한 곳을 설정 값(스크립트가 읽는 키)으로 두는가, 지침 한 문단으로 두는가", dimension: single_place_shape, status: resolved, resolved_by: S29}
    - {id: OQ3, text: "추론 강도 high 를 하위 agent · 담당자 세션 · codex · Workflow 에 싣는 수단이 있는가", dimension: effort_delivery, status: resolved, resolved_by: S4}
    - {id: OQ4, text: "codex 호출을 한 곳의 모델 · 추론 강도로 따르게 하는가", dimension: rule_conflicts, status: resolved, resolved_by: S19}
    - {id: OQ5, text: "한 곳이 다스리는 범위 — devbrew 플러그인이 도는 모든 레포인가, devbrew 레포 안만인가", dimension: single_place_shape, status: resolved, resolved_by: S6}
    - {id: OQ6, text: "Fable 을 빼면 가장 센 자리(설계 · 마지막 전체 리뷰)에 어떤 모델이 오는가", dimension: fable_exclusion_point, status: resolved, resolved_by: S11}
    - {id: OQ7, text: "qg 리뷰어는 어느 모델로 도는가", dimension: fable_exclusion_point, status: resolved, resolved_by: S8}
    - {id: OQ8, text: "레포나 사용자가 한 곳의 값을 덮어쓸 수 있는가", dimension: single_place_shape, status: resolved, resolved_by: S10}
    - {id: OQ9, text: "한 곳에 모델 이름(별칭)을 적는가 — 11월 15일 「모델 이름은 문서에 박지 않는다」와의 관계", dimension: single_place_shape, status: resolved, resolved_by: S14}
    - {id: OQ10, text: "담당자 세션의 모델", dimension: fable_exclusion_point, status: resolved, resolved_by: S31}
    - {id: OQ11, text: "모델 · 추론 강도를 대시보드(herdr mod)에 보이고, 가장 센 모델을 사람이 설정으로 바꾸게 하는가 — config driven", dimension: single_place_shape, status: resolved, resolved_by: S13}
    - {id: OQ12, text: "추론 강도 high 를 실어 나르는 운반체 — dispatch effort 인자 · 세션 --effort · CLAUDE_CODE_SUBAGENT_EFFORT · 프로젝트 settings 가운데 무엇을 쓰는가(격리 설치 실측과 함께)", dimension: effort_delivery, status: open, resolved_by: null}
    - {id: OQ13, text: "qg 리뷰어의 등급을 diff 크기 · 위험에 맞춰 누가 고르는가 — 판정 agent 에 모델 인자를 넘기지 않는 규칙(plugin-authoring 27행 · qg SKILL 402행)과의 관계", dimension: rule_conflicts, status: open, resolved_by: null}
    - {id: OQ14, text: "모든 레포를 다스릴 플러그인 기본층과 그 설정 파일의 자리 · 키 모양(대시보드가 읽을 꼴)", dimension: single_place_shape, status: open, resolved_by: null}
    - {id: OQ15, text: "대시보드가 보일 값 — 설정에 적힌 모델 · 추론 강도인가, 실제로 뜬 모델 · 추론 강도인가(별칭 표류 · availableModels · ANTHROPIC_DEFAULT_OPUS_MODEL 로 둘이 갈림)", dimension: single_place_shape, status: open, resolved_by: null}
    - {id: OQ16, text: "codex 에 한 곳의 모델 · 추론 강도를 무엇으로 싣는가 — 실행 인자 핀은 쓰지 않는다 · 「핀하지 않는다」 계약과 그 락과의 관계", dimension: single_place_shape, status: open, resolved_by: null}
    - {id: OQ17, text: "빠름 · 표준 등급에 둘 기본 모델 — 가장 센 등급만 Opus 로 정했고 아래 두 등급은 framing 라운드 5 에서 답 없이 끝났다", dimension: single_place_shape, status: open, resolved_by: null}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "한 곳이 정한다 — 판정에 들어가는 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)의 모델도 한 곳이 정한다"
  - id: S3
    source: chosen
    round: 1
    text: "설정 값 한 곳 — 한 곳을 스크립트가 읽는 설정 값으로 둔다"
  - id: S4
    source: chosen
    round: 2
    text: "받고 실측은 설계 때 — Claude Code · codex 공식 문서의 모델 · 추론 강도 지정 수단을 근거로 받는다"
  - id: S5
    source: chosen
    round: 2
    text: "스크립트 설정은 하니스가 모름, 환경변수는 모든 층을 누름, 사용자 settings 는 무시·기본 medium, 호출 인자가 한 곳을 덮음 — 설계가 이 위험 넷을 다룬다"
  - id: S6
    source: chosen
    round: 2
    text: "플러그인이 도는 모든 레포 — 한 곳이 devbrew 플러그인이 도는 모든 레포를 다스린다"
  - id: S7
    source: verbatim
    round: 3
    text: "fable"
  - id: S8
    source: chosen
    round: 3
    text: "diff 크기·위험에 맞춰 — qg 리뷰어 모델은 superpowers 리뷰 지침대로 diff 크기 · 위험에 맞춰 고른다"
  - id: S9
    source: chosen
    round: 3
    text: "codex 칸에 모델·high — 한 곳에 codex 칸을 따로 두고 모델과 추론 강도 high 를 싣는다"
  - id: S10
    source: chosen
    round: 3
    text: "레포가 덮어쓸 수 있다 — devbrew 플러그인을 쓰는 레포가 한 곳의 값을 덮어쓸 수 있다(Fable 금지는 그대로)"
  - id: S11
    source: verbatim
    round: 4
    text: "opus로 하자 그런데 지금 하는 방식이 너무 하드코딩 같은데 superpowers나 기존은 어떻지"
  - id: S12
    source: chosen
    round: 5
    text: "보완 — ST1 을 보완으로 처분한다"
  - id: S13
    source: verbatim
    round: 5
    text: "2, 결국 지휘자가 fable일때가 많을테니 그거를 고려하면 좋을거 같아 담당자는 Opus일거고 이게 내가 생각하는 확실한 모습이야 나머지는 지금 비어져 있다보니 지금 채우는거고. 이거 모델이나 effort들도 mod에서 보이려나 옆세션이 대시보드를 만들고 있거든 거기에 전달하자 가장쎈이 뭐인지 정할 수 있게 그리고 설정을 바꾼다면 사람이 바꿀 수 있겠지 전체적으로 config driven으로 feature/artifact-dashboard"
  - id: S14
    source: chosen
    round: 6
    text: "등급 → 모델 전부 — 설정 파일에 superpowers 세 등급(빠름 · 표준 · 가장 센) 각각의 모델을 적고, 어느 등급을 쓸지는 superpowers 판단대로 띄울 때마다 고른다"
  - id: S15
    source: chosen
    round: 6
    text: "맞다 — 근본 문제는 Fable 을 일꾼으로 막는 장치가 없고, 모델 · 추론 강도를 정하는 자리마다 보는 곳이 달라 사람이 한 곳에서 보고 바꿀 수 없다는 것"
  - id: S16
    source: chosen
    round: 7
    text: "설계로 넘긴다 — 남은 열린 질문 셋을 설계에서 정한다"
  - id: S17
    source: verbatim
    round: 7
    text: "1, 내생각에 모델 effort 둘다 config 드리븐으로 되게 하자 "
  - id: S18
    source: chosen
    round: 9
    text: "포화로 보고 brief 로"
  - id: S19
    source: chosen
    round: 10
    text: "고친다 — codex 도 한 곳 따름 — codex 도 한 곳을 따르되 실행 인자 핀은 쓰지 않고, 무엇으로 싣는지는 열린 질문으로 둔다"
  - id: S20
    source: chosen
    round: 10
    text: "고친다 — 근거 S1 · S17 — 목표 「추론 강도는 모든 자리에서 high」 의 근거 표기를 ⟨S1 · S17⟩ 로 바꾼다"
  - id: S21
    source: chosen
    round: 10
    text: "고친다 — 훅을 후보에 넣음 — Agent 도구용 PreToolUse 훅을 Fable 금지 수단 후보에 넣는다"
  - id: S22
    source: chosen
    round: 10
    text: "고친다 — 금지가 설정 위 — 어느 층에 Fable 을 적어도 일꾼 자리에서는 거부하고 알린다"
  - id: S23
    source: chosen
    round: 11
    text: "고친다 — mod 를 후보·순서에 — Claude Code mod 의 agent.spawn 을 외부 사례 · 모델 순서 맨 위 · Fable 금지 수단 후보에 넣는다"
  - id: S24
    source: verbatim
    round: 12
    text: "억지로 진행하기 위해서 이상한 아키를 만들지는 말자 이상한 장치나"
  - id: S25
    source: chosen
    round: 12
    text: "설계 쪽 — 장치 후보"
  - id: S26
    source: chosen
    round: 12
    text: "이대로 낮춘다 — Fable 강제 장치(PreToolUse 훅 · Claude Code mod agent.spawn)를 수단 후보에서 빼고, C14 를 「강제 장치 없이 지침과 설정으로 지킨다」로, Non-goal 에 「진행을 위해 새 강제 장치를 만들지 않는다」"
  - id: S27
    source: verbatim
    round: 13
    text: "나는 가능하면 스킬로가고 모델이 선택하는 방향으로"
  - id: S28
    source: chosen
    round: 13
    text: "이대로 넣는다 — 제약 C16(구현은 가능하면 스킬(지침)로 가고, 등급 · 모델은 띄울 때마다 모델이 고른다)과 §0 한 구절, OQ13 에 「모델이 고른다」 방향"
  - id: S29
    source: chosen
    round: 13
    text: "설정 값 유지 — 스킬이 읽음 — config driven 을 지키고 값은 스킬이 읽어 모델이 고른다"
  - id: S30
    source: chosen
    round: 14
    text: "고친다 — 이유만 적고 모델이 고름 — qg 리뷰어 등급은 모델이 고르는 방향을 지키고, 판정 agent 규칙이 생긴 이유(결과를 만든 쪽이 자기 리뷰어의 세기를 고르는 구조를 막는다)를 OQ13 · K13 에 적는다"
  - id: S31
    source: chosen
    round: 14
    text: "고친다 — 담당자는 가장 센 등급 — 담당자 세션은 설정의 가장 센 등급을 따른다(지금 Opus), 사람이 그 등급을 바꾸면 따라간다"
confirm_repost_count: 0
brief_review_degradations: []
---

## 풀린 입력

~~~~
---
type: intent-seed
next_phase: spec-distill:context-build
audit_file: 2026-12-05-model-routing-intent.audit.md
---

devbrew 는 하위 agent 와 담당자 세션을 띄울 때 모델을 따로 정하지 않아서 세션 모델인 Fable 을 그대로 이어받는다. 그래서 Fable 이 서브에이전트나 담당자로 불리는 일이 생겼고, 사용자는 그 부분이 별로였다고 했다. 처음에는 qg 리뷰어를 Opus 로 돌리면 어떨지, 다른 레포가 모델을 등급표로 두는 모양을 참고하면 어떨지에서 출발했지만, 이야기를 나누다 사용자가 그냥 superpowers 를 따라가자고 줄였다.

모델 고르기는 superpowers ‘Model Selection’ 을 따르되, Fable 은 하위 agent 나 담당자 세션으로 부르지 않는다. (사용자 확인) superpowers 는 고치지 않고, 표는 superpowers ‘Model Selection’ 이 모델을 고르는 방식과 맞물리게 짠다. (사용자 확인)

지금은 모델을 정하는 자리마다 보는 곳이 달라, 모두가 같은 한 곳을 보게 한다. (사용자 확인) 지금 qg 리뷰어는 환경변수가 있으면 그 값을, 없으면 세션 모델을 쓰고, 지휘자의 통합 리뷰와 옮김 대조는 레포 설정 review_model 을, 지휘자가 맡기는 qg 담당자와 일꾼 세션은 그때그때 역할을 보고 고른 모델을 쓴다. 계획 문서는 저마다 Model Selection 으로 고른다는 줄을 다시 적고, codex 리뷰는 사용자의 codex 설정을 따른다. 모델 고르기는 devbrew 전체에 걸쳐 한 곳에 모으고, 하위 agent 밖에서 모델을 쓰는 자리도 그 한 곳을 따른다. (사용자 확인) 하위 agent 말고도 담당자 세션 · codex 호출 · Workflow 와 그 밖의 스크립트가 모두 그 표의 모델과 추론 강도를 따른다. (사용자 확인)

추론 강도는 표의 모든 자리에서 high 로 둔다. (사용자 확인)

결과를 합치거나 받는 쪽을 더 높은 모델로 둔다는 생각은 이번 일에서 뺀다. (사용자 확인) 사용량 절약이나 품질 같은 목적을 처음 요청에 더해 적지 않는다. (사용자 확인) qg 리뷰어를 어느 모델로 둘지는 다음 단계에서 정하겠다고 사용자가 골랐다.

지휘 세션은 한 곳에 넣지 않는다 — 지휘 세션의 모델은 사용자가 직접 보고 정한다고 했다. 그리고 지금 흐름에서는 지휘하는 Fable 세션이 결국 마지막에 결과를 본다고 했다.

다시 검증할 것 — 대화가 등급표를 만드는 방향에서 출발해 등급 수를 셋과 넷 사이로 오간 뒤 superpowers 를 따르는 쪽으로 줄었기 때문에, 줄이기 전에 고른 것들이 지금도 살아 있는지는 확인되지 않았다. 그런 것으로 한 곳에 모델 이름을 적고 11월 15일에 정한 모델 이름을 박지 않는다는 결정을 뒤집는 것, 표의 행을 등급으로 나누는 것, 그 한 곳을 레포나 사용자가 덮어쓰지 못하게 고정하는 것이 있다. 확인된 문장에 남은 표라는 말이 새로 만드는 등급표를 가리키는지, superpowers 를 따르고 Fable 을 빼는 그 한 곳을 가리키는지도 열려 있다. superpowers 는 설계와 마지막 전체 리뷰에 가장 센 모델을 쓰라고 하는데 지금 그 자리가 Fable 이 될 수 있어서, Fable 을 빼면 그 자리에 무엇이 오는지 정해야 한다 — 맨 위 등급을 묻는 질문에 사용자가 답한 「1」이 Opus 를 고른다는 뜻이었는지는 Phase 0 이 그렇게 읽었을 뿐 확인되지 않았다. codex 는 superpowers 의 모델 고르기 밖에 있는 다른 회사 모델이라 한 곳을 어떻게 따르는지 정해지지 않았다. agent 파일에 모델 키를 두지 않는다는 플러그인 작성 규칙과 qg 가 외부 agent 를 부를 때 모델을 바꿔 넣지 않는다는 규칙은 Phase 0 이 레포에서 읽은 것이고, 한 곳을 보게 하는 길과 부딪칠 수 있다.
~~~~

### 조사 1 — coverage-mapper · R1 · 묶음 1

계약을 받았다(claims_contract 있음). `<open_decisions>` 가 비어 있어 모든 `decides` 는 []. 웹 조사는 하지 않았다(레포 사실이 핵심이라). superpowers Model Selection 은 설치본 7.0.2 에서 읽었다.

## 검증 결과 요약 (「다시 검증할 것」 항목별)
- **첫 문단 vs 셋째 문단**: 어긋남이 없지는 않다. 첫 문단의 「따로 정하지 않아 Fable 을 이어받는다」는 agent 파일 / qg 리뷰어 경로에는 맞다. 하지만 지휘 경로(담당자 세션 `--model`, 하위 agent dispatch 모델 칸)는 이미 「역할을 보고 고른 모델」을 싣게 돼 있다. 기본값(Fable 상속)은 «싣지 않을 때» 의 폴백이다(RC2). 즉 문제는 전면 미지정이 아니라 지정 자리가 흩어져 있고 Fable 을 배제하는 장치가 없다는 것이다.
- **qg 외부 agent 모델 미덮어쓰기**: 실재. 문구는 SKILL.md 의 "Do not thread a `model:` override into any external dispatch." (RC5).
- **agent 모델 키 금지**: 실재, plugin-authoring.md 26행. 게이트 판정에 들어가는 agent 는 dispatch 시 model 인자도 넘기지 않는다는 하위 규칙이 27행에 있다(RC1). 이 때문에 「한 곳이 qg 리뷰어 모델을 정한다」는 이 규칙 둘과 직접 부딪힌다.
- **11월 15일 결정**: conductor-dispatch.md 21~25행에 흔적이 있고 「모델 이름은 문서에 박지 않는다」가 그대로 살아 있다(RC2). intent audit 에서 사용자 확인으로 읽은 「표에 모델 이름을 적는다」는 이를 뒤집는 해석이라 «다시 검증할 것» 이 맞다.
- **codex**: 두 러너 모두 모델·추론 강도를 핀하지 않고 사용자 codex 설정에 맡긴다고 코드 주석에 명시했다. 이유도 적혀 있다(하향 방지). 「모든 자리 high」와 직접 충돌한다(RC6).

## derived_dimensions 제안
```yaml
derived_dimensions:
  - name: "기존 불변식·락과의 충돌 (agent 키 금지 · 게이트 판정 agent 모델 인자 금지 · codex 비핀 계약)"
    rationale: "한 곳이 qg 리뷰어와 codex 의 모델·강도를 정하게 하면 plugin-authoring 26-27행, qg SKILL 402행, 두 codex 러너 주석(하향 방지 이유)과 부딪히고 이를 지키는 테스트가 있다. 어느 규칙을 개정하고 어느 것을 예외로 둘지가 결정 사항이다."
  - name: "표의 모양과 소비 경로 (표를 읽는 자리 열거: SKILL 펜스 · 해결자 · conductor 문서 · 스크립트)"
    rationale: "지금 모델 출처는 최소 다섯 갈래다(환경변수 · review_model · 담당자 --model · dispatch 모델 칸 · codex 설정). 「한 곳」은 데이터(파일/키)인지 지침(문서 링크)인지 정해지지 않았다. 11-15 에 「지침 한 문단 + 링크」로 간 선례와 방향이 다르다."
  - name: "모델 이름 ↔ 표의 입도 (이름을 박는가, 등급으로 가르는가, 덮어쓰기 계층)"
    rationale: "11-15 결정(이름 박지 않음 · 등급 넷)이 conductor-dispatch.md 에 살아 있다. 이번 변경이 이를 뒤집는지, 그 한 곳을 레포나 사용자가 덮어쓰는 길(review_model, CLAUDE_CODE_SUBAGENT_MODEL)을 남기는지 열려 있다."
  - name: "Fable 배제의 집행 지점과 맨 위 등급 대체"
    rationale: "superpowers 는 설계와 마지막 전체 리뷰에 가장 센 모델을 쓰라고 한다(RC7). 세션 모델이 Fable 이면 「most capable available」이 Fable 이 될 수 있다. 배제 후 무엇이 오는지와 어디서 막는지(문서 지침인지 dispatch 시 검사인지)가 필요하다."
  - name: "하니스 한계: 하위 agent 밖 자리의 모델 지정 수단과 추론 강도 전달"
    rationale: "담당자 세션은 `claude --model` 이 있고 하위 agent 는 모델 칸이 있다. 그러나 추론 강도(high)를 어떤 수단으로 싣는지는 레포에 근거가 없고(Grep 으로 effort 지정 흔적 없음), Workflow·스크립트 호출은 별도 확인이 필요하다."
  - name: "락·테스트·문서 일괄 갱신과 판 올림 (회귀 표면)"
    rationale: "관련 문구를 지키는 테스트가 여럿이다(qg: test_agent_model_unpinned_sweep.sh, test_skill_run_contract.sh 221행의 모델 출처 공시 줄; spec-distill: test_conducting_reference.sh, test_epic_conductor_skill.sh, test_conductor_dispatch_reference.sh). 계획 문서의 'Model Selection 으로 고른다' 줄도 다수라 개념 별칭 스윕이 필요하다."
neglect_flag: true
neglected_dimensions:
  - "기존 규칙·락과의 충돌 (seed 는 목표만 말하고 부딪히는 현행 규칙을 말하지 않는다)"
  - "추론 강도 high 를 전달할 수단의 실현 가능성"
  - "Fable 배제 후 맨 위 등급의 대체"
confidence: 0.7
```

## repo_claims
```yaml
repo_claims:
  - id: RC1
    path: "docs/plugin-authoring.md"
    anchor: "agent frontmatter 에 `model` 키를 두지 않는다 / dispatch 시점의 `model` 인자는 오케스트레이터의 재량이다"
    line: 26
    claim: "agent 파일에 model 키 금지(리터럴 티어는 세션 선택을, inherit 는 CLAUDE_CODE_SUBAGENT_MODEL 을 덮어씀 — CLI 2.1.261 실측 2026-09-06). 27행: 출력이 게이트 판정(verdict·findings)에 들어가는 agent 는 dispatch 시 model 인자를 넘기지 않는다(Law 2 취지). 재량은 사람이 읽는 출력만 내는 agent 에 한한다. 이 규칙은 qg 리뷰어에 표의 모델을 싣는 길을 막는다. 이 문서는 P8 을 인용하는데 메모리상 철학 문서는 삭제됐으니 그 인용은 현재 근거가 못 된다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**모델 고르기.**"
    line: 21
    claim: "23행: 담당자를 띄울 때마다 역할에 맞는 모델을 이름으로 싣고 이유를 한 줄 알린다(세션=`--model`, 하위 agent=dispatch 모델 칸). 싣지 않으면 세션은 그 세션의 기본 모델, 하위 agent 는 리더 모델로 뜬다. 24행: 「등급은 넷이다 … superpowers 「Model Selection」 절을 가리킨다. 모델 이름은 문서에 박지 않는다.」 25행: 판정에 들어가는 agent(통합 리뷰어 · 옮김 대조)는 리더가 모델을 고르지 않고 review_model 값이 그 칸이 받는 이름일 때만 싣는다. 11-15 결정의 현행 흔적이자 seed 첫 문단 서술의 한정(싣지 않을 때만 Fable 상속)이다. 91행에 세션 명령 `claude --model <모델>` 이 있다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "echo \"> [quality-gates] 리뷰어 모델: ${CLAUDE_CODE_SUBAGENT_MODEL:-세션 모델}"
    line: 346
    claim: "qg 리뷰어의 모델은 환경변수 CLAUDE_CODE_SUBAGENT_MODEL 이 있으면 그 값, 없으면 세션 모델이고 이를 공시하는 펜스 줄이 있다. tests/test_skill_run_contract.sh 221행이 이 줄을 글자 그대로 핀한다. README.md 136~149행도 같은 서술과 설정 안내를 담는다. seed 의 qg 서술과 일치한다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/scripts/repo_defaults.py"
    anchor: "TEXT_KEYS = (\"test_command\", \"review_model\")"
    line: 33
    claim: "review_model 은 로드맵 · 레포 설정 · 기본값 3층 해결자의 텍스트 키이고 기본은 None(세션 모델)이다(53행). 지휘자 통합 리뷰어 · 옮김 대조가 읽고(`epic-conductor/SKILL.md` 131·150행 `model: \"<review_model — 받는 이름일 때만>\"`), 설명은 `plugins/spec-distill/README.md` 300·313행에 있다. 「한 곳」으로 모으면 이 3층 해결 구조와 `test_repo_defaults.py` · `test_workspace_invariance.sh` 가 영향을 받는다. seed 서술과 일치한다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "Do not thread a\n`model:` override into any external dispatch."
    line: 401
    claim: "qg 외부 agent(pr-review-toolkit 등) dispatch 에 model 인자를 넣지 않는다는 규칙의 실제 문구 위치. 외부 plugin 모델 핀 존중 방침(메모리)과도 이어진다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "# 추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 사용자 codex 설정이 지배한다."
    line: 226
    claim: "codex 러너는 모델·추론 강도를 핀하지 않는다. 이유는 하니스가 하향을 박으면 high/xhigh 사용자가 조용히 하향되고 그 하향이 별-모델 적발력을 깎는다는 것이다. 바닥값이 필요하면 그때 문서화해서 넣는다고 적혀 있다. 형제로 plugin-audit/scripts/run_audit_codex_reviewer.sh 108행과 docreview 러너가 같은 계약을 진다. 「모든 자리 high」를 codex 에 적용하면 이 계약을 개정해야 한다. 사용자 설정이 이미 high 이상이면 하향 위험은 이 이유에 오히려 부합한다."
    touches: []
    decides: []
  - id: RC7
    path: "/Users/jeonghokim/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/skills/subagent-driven-development/SKILL.md"
    anchor: "## Model Selection"
    line: 140
    claim: "읽었다(설치본 7.0.2). 기준은 역할별이다. 기계적 구현은 싼 모델, 통합·판단은 표준 모델, 아키텍처·설계와 최종 전체 브랜치 리뷰는 «가장 유능한 모델(세션 기본 아님)», 리뷰는 diff 크기·위험에 비례하고 수정 루프 4~5회차는 한 단계 위로 올린다. 「Always specify the model explicitly … omitted model inherits your session's model」 가 있다. 이 절은 등급 이름을 'fast/standard/most capable' 로 쓰고 모델 이름을 박지 않으며 추론 강도(effort)는 다루지 않는다. 따라서 「high 고정」은 superpowers 에 없는 devbrew 고유 축이고 superpowers 의 역할별 가변 선택과 긴장한다(고정 high 는 절약 목적이 없다고 한 사용자 확인과는 부합)."
    touches: []
    decides: []
  - id: RC8
    path: "docs/superpowers/plans/2026-11-29-leader-step-guides-plan2.md"
    anchor: "## 실행 권장(실행하는 쪽이 띄울 때마다 SDD 「Model Selection」 으로 다시 고른다)"
    line: 379
    claim: "계획 문서가 Model Selection 으로 다시 고른다는 줄을 저마다 적는 패턴이 실재한다. 이 줄이 있는 문서는 20개 이상이다. 한 곳으로 모으면 이 줄은 링크로 바뀌어야 하고, 계획 문서 틀을 만드는 자리(writing-plans 는 외부 superpowers 라 건드리지 않음)와 devbrew 쪽 계획 지침의 경계가 필요하다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "model: \"<역할을 보고 고른 모델 — 고른 이유를 한 줄로 알린다>\","
    line: 214
    claim: "지휘자가 맡기는 qg 담당자 dispatch 는 모델을 역할 보고 고른다. seed 서술과 일치한다. 한편 qg 리뷰어 자체는 RC1·RC3 규칙으로 리더가 모델 칸을 안 넘긴다. 같은 qg 안에서 두 경로(담당자 = 지정, 리뷰어 = 비지정)가 공존한다."
    touches: []
    decides: []
```

## 확인 못 한 것
- 추론 강도(effort) 지정 수단이 하위 agent · 세션 · Workflow 별로 무엇인지 레포에는 근거가 없다(모델 칸과 `--model` 은 있다). Workflow 와 그 밖의 스크립트가 모델을 쓰는 자리는 전수 열거하지 않았다.
- 20개 이상이라고 한 계획 문서 수는 파일 목록 기준 대략치이고, 줄 문구가 같은지는 한 건만 읽었다.
- 11-15 결정의 원 기록(`docs/superpowers/interview/2026-11-15-*`)은 직접 확인하지 못했다. 현행 흔적은 conductor-dispatch.md 와 12-05 audit 의 서술이다.

## R1

### 지금 이해
seed 첫 문단의 「모델을 따로 정하지 않아 Fable 을 이어받는다」는 절반만 맞다 — 지휘 경로는 이미 역할을 보고 모델을 이름으로 싣고(RC2 · RC9), Fable 을 이어받는 것은 싣지 않을 때와 판정에 들어가는 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)뿐이다(RC1 · RC3 · RC4). 판정 agent 는 「쓴 쪽이 자기 리뷰어 모델을 고르지 않는다」는 규칙(RC1 27행)으로 일부러 비워 두어 세션 모델을 따르므로, 세션이 Fable 이면 리뷰어도 Fable 이 된다 — 「Fable 을 하위 agent 로 부르지 않는다」와 정면으로 부딪치는 자리다. codex 러너는 모델 · 추론 강도를 일부러 핀하지 않는다(RC6, 하향 방지). superpowers Model Selection 은 추론 강도를 다루지 않는다(RC7). 경로 (a).
조사 호출 1/60 · 이 라운드 본체 직접 1
- 확인 RC1 — 확인 — docs/plugin-authoring.md#agent frontmatter 에 `model` 키를 두지 않는다 — 주장과 일치(26 · 27행, 판정 agent 는 dispatch 시 model 인자도 넘기지 않음)
- 확인 RC2 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#**모델 고르기.** — 주장과 일치(23–25행: 이름으로 싣기 · 등급 넷 · 이름은 문서에 박지 않음 · 판정 agent 는 review_model 만)
- 확인 RC3 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#리뷰어 모델: ${CLAUDE_CODE_SUBAGENT_MODEL:-세션 모델} — 주장과 일치(346행)
- 확인 RC4 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#TEXT_KEYS — 주장과 일치(33행, epic-conductor SKILL 131 · 150행이 review_model 을 모델 칸에)
- 확인 RC5 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Do not thread a `model:` override into any external dispatch. — 주장과 일치(401–402행)
- 확인 RC6 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 주장과 일치(226행)
- 확인 RC7 — 확인 — ~/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/skills/subagent-driven-development/SKILL.md#Model Selection — 주장과 일치(140–152행, 최종 전체 리뷰는 세션 기본이 아닌 가장 센 모델)
- 확인 RC8 — 반증 — docs/superpowers/plans/2026-11-29-leader-step-guides-plan2.md#실행 권장 — 그 자리의 줄 패턴은 실재하지만 Model Selection 을 적은 계획 문서는 14개이고 주장은 20개 이상이었다
- 확인 RC9 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#역할을 보고 고른 모델 — 주장과 일치(214행)
줄인 사실 3개
- 모델 출처는 지금 다섯 갈래다: 환경변수 CLAUDE_CODE_SUBAGENT_MODEL · review_model 해결자 · 담당자 --model · dispatch 모델 칸 · 사용자 codex 설정.
- 추론 강도를 하위 agent · 세션 · Workflow 에 싣는 수단은 레포에 근거가 없다(조사 1 의 확인 못 한 것).
- 관련 문구를 지키는 테스트가 qg 에 둘, spec-distill 에 셋 있다(조사 1 의 회귀 표면 차원).

### 다음 결정
OQ1: 판정에 들어가는 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)의 모델도 한 곳이 정하는가 · 추천: 한 곳이 정한다
OQ2: 한 곳을 설정 값(스크립트가 읽는 키)으로 두는가, 지침 한 문단으로 두는가 · 추천: 설정 값

### 질문
OQ1 — 판정 agent 는 지금 「쓴 쪽이 자기 리뷰어 모델을 고르지 않는다」 규칙으로 모델을 비워 세션 모델을 따른다. 세션이 Fable 이면 리뷰어도 Fable 이 된다. (경로 b)
「한 곳이 정한다 (권장)」 — 얻음: 세션이 Fable 이어도 리뷰어가 Fable 로 뜨지 않고, 쓴 쪽이 아니라 고정된 한 곳이 정해 그 규칙의 취지는 남는다 · 내줌: 「판정 agent 엔 모델을 넘기지 않는다」 규칙 문구와 그 테스트를 고쳐야 한다
「지금처럼 비워 둔다」 — 얻음: 규칙과 테스트를 그대로 둔다 · 내줌: 세션이 Fable 이면 리뷰어가 Fable 로 뜬다
OQ2 — 「한 곳」의 모양. (경로 b)
「설정 값 한 곳 (권장)」 — 얻음: 스크립트 · codex 러너 · Workflow 도 같은 값을 읽는다 · 내줌: 11-15 의 「모델 이름은 문서에 박지 않는다」를 뒤집고 값을 관리할 자리가 생긴다
「지침 한 문단」 — 얻음: 장치 없이 superpowers 링크와 「Fable 은 빼라」 한 줄로 끝난다 · 내줌: 스크립트와 판정 agent 는 글을 읽지 못해 여전히 제각각 본다

### 답
→ S2 (OQ1: 한 곳이 정한다)
→ S3 (OQ2: 설정 값 한 곳)

### 조사 3 — blind-spot-prober · R2 · 묶음 2

confidence: 0.7. 계약은 받았다. 웹 근거는 Claude Code 공식 문서 두 쪽이고, 본문 앞 100000자만 읽었다. 문서 뒤쪽은 읽지 못했다.

핵심은 하나다. 지금 framing 은 OQ3 의 답을 "레포에 근거가 없다(조사 중)"로 두고 있다. 공식 문서에는 그 수단이 있다. 그래서 OQ3 은 열린 질문이 아니라 "문서가 말하는 수단이 우리 한 곳 구조에 맞는가"로 바뀐다. 추론 강도에는 환경변수 둘이 있다.

- `CLAUDE_CODE_EFFORT_LEVEL`: 세션과 하위 agent 를 함께 덮는다.
- `CLAUDE_CODE_SUBAGENT_EFFORT`: 하위 agent 만 덮는다.

```yaml
hidden_assumptions:
  - assumption: "추론 강도를 하위 agent · 세션 · Workflow 에 싣는 수단이 없거나 불확실하다(OQ3 을 열린 채로 둔다)"
    why_risky: "수단이 이미 있다. 한 곳이 만들 장치(스크립트 설정값 → 각 호출에 주입)가 불필요할 수 있다. 반대로 있는 수단의 우선순위를 모르고 설계하면, 설정이 조용히 무시되거나 덮인다."
    evidence:
      - url: "https://code.claude.com/docs/en/model-config"
        supports: both
        claim: "세션 effort 는 CLAUDE_CODE_EFFORT_LEVEL 환경변수가 /effort · --effort · 설정값보다 앞선다. 'CLAUDE_CODE_EFFORT_LEVEL is set, that level applies instead.' 가 하위 agent 에도 적용된다고 명시한다. 환경변수 한 줄이 세션과 하위 agent 를 모두 high 로 고정할 수 있다."
        touches: []
        decides: [OQ3]
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: alternative
        claim: "subagent 정의의 effort frontmatter 와 호출별 effort 인자(v2.1.292+)가 있다. 둘 다 CLAUDE_CODE_EFFORT_LEVEL 아래이고, CLAUDE_CODE_SUBAGENT_EFFORT 는 둘이 없을 때의 대체값이다."
        touches: []
        decides: [OQ3]
  - assumption: "사용자 설정 파일(effortLevel)이나 settings 로 모든 자리를 high 로 맞출 수 있다"
    why_risky: "문서는 사용자 설정 파일의 최상위 effortLevel 을 Opus 5.5 · Sonnet 5.5 · Haiku 5.5 · Fable 5.2 이후 모델에서 무시한다고 한다. 프로젝트 · 로컬 · 관리 설정은 받는다. 한 곳을 어느 설정 층에 두느냐에 따라 high 가 안 걸린다. 모델 기본값은 medium 이라, 무시되면 조용히 medium 으로 돈다."
    evidence:
      - url: "https://code.claude.com/docs/en/model-config"
        supports: current
        claim: "In your user settings file, Claude Code ignores a top-level effortLevel key for Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2, and newer models. 이 모델들의 기본 effort 는 medium 이다."
        touches: []
        decides: [OQ3]
  - assumption: "하위 agent 모델도 환경변수(CLAUDE_CODE_SUBAGENT_MODEL) 하나로 한 곳에서 정해진다"
    why_risky: "문서의 해결 순서는 호출별 model 인자 > agent 정의의 model(inherit 포함) > CLAUDE_CODE_SUBAGENT_MODEL > 세션 모델이다. 환경변수는 세 번째다. superpowers 가 dispatch 때 model 인자를 싣거나 외부 agent 가 model 을 박으면 한 곳이 덮인다. 이것이 사용자가 느낀 「한곳의 표를 안 보는 느낌」과 같은 구조일 수 있다. FORCE 변수는 정의의 model 과 호출별 model 을 무시하지만, qg README 는 그 효과를 측정하지 못했다고 적고 권하지 않는다."
    evidence:
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: both
        claim: "모델 해결 순서와 CLAUDE_CODE_SUBAGENT_MODEL_FORCE 의 효과(정의의 model 무시, Claude 가 model 을 못 넘김)를 서술한다. 플러그인의 agent.spawn 훅이 model 을 정하면 호출별 인자를 대체한다는 문장도 있다."
        touches: []
        decides: [OQ4]
failure_modes:
  - mode: "한 곳(스크립트가 읽는 설정값)이 스크립트 호출 경로만 지배하고, 하니스가 직접 띄우는 하위 agent · 세션에는 닿지 않아 갈래가 다섯에서 여섯으로 는다"
    trigger: "설정값이 환경변수로 export 되지 않고 레포 스크립트(repo_defaults 의 review_model 같은 층)에만 있을 때. Claude Code 가 읽는 것은 환경변수 · settings · frontmatter 뿐이다."
    evidence:
      - url: "https://code.claude.com/docs/en/model-config"
        supports: current
        claim: "effort 와 모델의 세션 수준 지배자는 환경변수와 settings 이다. 레포 스크립트 설정값은 그 해결 순서에 들지 않는다."
        touches: []
        decides: [OQ3, OQ4]
  - mode: "CLAUDE_CODE_EFFORT_LEVEL 을 high 로 고정하면 low · medium 을 쓰려던 자리(가벼운 하위 agent, 지휘 세션을 사용자가 고르는 effort)까지 강제로 high 가 된다"
    trigger: "환경변수가 frontmatter 와 호출별 인자, /effort 모두보다 앞서므로, 한 곳을 이 변수에 두면 그 아래 층의 조정이 전부 막힌다."
    evidence:
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: current
        claim: "effort 인자와 frontmatter 는 CLAUDE_CODE_EFFORT_LEVEL 환경변수가 정해 두면 그 아래에서 무시된다."
        touches: []
        decides: [OQ3]
  - mode: "지원 효과 수준이 모델마다 달라 high 가 한결같지 않다. 효과가 모델 위에서 서로 다른 값으로 떨어진다."
    trigger: "모델 목록에 effort 를 지원하지 않는 모델이 섞일 때(문서: 목록에 없는 모델은 effort 미지원). 지원 안 하는 수준은 그 아래 가장 높은 수준으로 낮아진다(예: xhigh 는 Opus 4.6 에서 high)."
    evidence:
      - url: "https://code.claude.com/docs/en/model-config"
        supports: alternative
        claim: "Models not listed here do not support effort. 모델이 바뀌면 같은 설정이 다른 값으로 풀린다."
        touches: []
        decides: [OQ3]
  - mode: "codex 를 한 곳의 모델 · 추론 강도로 따르게 하면 사용자의 codex 설정을 조용히 덮어, 레포가 스스로 세운 「핀하지 않는다」 계약을 깬다"
    trigger: "러너가 -c model_reasoning_effort 나 모델을 한 곳의 값으로 박을 때. codex 는 Claude 의 effort 환경변수 · settings 층 밖이고 모델 이름도 다른 계열이다."
    evidence: []
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 사용자 codex 설정이 지배한다."
    line: 226
    claim: "codex 러너는 추론 강도를 핀하지 않는다. 이 줄의 이유는 하니스가 medium 을 박으면 high/xhigh 사용자가 조용히 하향된다는 것이다. 바닥값이 필요하면 그때 명시적으로 문서화해 넣는다고 적었다. OQ4 를 「따르게 한다」로 풀면 이 계약을 뒤집는 것이므로, 뒤집는다는 사실을 결정으로 드러내야 한다. 반대로 한 곳의 값이 사용자 codex 값보다 낮으면 같은 하향이 생긴다."
    touches: []
    decides: [OQ4]
  - id: RC2
    path: "plugins/quality-gates/README.md"
    anchor: "qg 리뷰 agent(`code-recritic` · `security-reviewer`)는 모델을 고정하지 않는다 — `CLAUDE_CODE_SUBAGENT_MODEL` 이 있으면 그 값, 없으면 세션 모델을 따른다."
    line: 136
    claim: "qg 리뷰어의 모델은 이미 환경변수 한 곳(CLAUDE_CODE_SUBAGENT_MODEL)으로 정해진다. 이 환경변수와 쌍을 이루는 effort 환경변수(CLAUDE_CODE_SUBAGENT_EFFORT)가 문서에 있어 이름이 대칭이다. README 는 FORCE 의 dispatch 인자 · 타 플러그인 핀 효과를 측정하지 못했다고 적었다. 즉 「한 곳」이 타 플러그인과 dispatch 인자를 덮는지는 레포에서도 미측정이다."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "echo \"> [quality-gates] 리뷰어 모델: ${CLAUDE_CODE_SUBAGENT_MODEL:-세션 모델}"
    line: 346
    claim: "이 공시 줄은 환경변수가 없으면 세션 모델이라고 말한다. 세션이 Fable 이면 판정 agent 가 Fable 로 뜬다는 사용자 우려가 여기서 드러난다. 한 곳이 이 변수를 채우는 것이 가장 짧은 길이다. 한 곳이 스크립트 설정값뿐이면 이 줄은 여전히 세션 모델을 말하게 된다."
    touches: []
    decides: [OQ3]
```

다음 확인이 남아 있다.
- 실측: 격리 설치에서 `CLAUDE_CODE_EFFORT_LEVEL=high` 와 `CLAUDE_CODE_SUBAGENT_EFFORT=high` 가 하위 agent 에 실제로 닿는지 재야 한다. 문서 서술만 읽었고 실측하지 않았다.
- Workflow 의 `agent()` 호출과 담당자 세션 `claude --model` 이 같은 환경변수를 물려받는지는 문서에서 확인하지 못했다.
- 문서 뒷부분(model-config 100000자 이후, sub-agents 같은 구간)은 읽지 못했다.

### 조사 2 — open-researcher · R2 · 묶음 2

```yaml
evidence:
  - url: "https://code.claude.com/docs/en/agent-sdk/typescript"
    supports: both
    claim: "Agent 도구 입력(AgentInput, 도구 이름 Agent, Task 는 별칭)에 model?: 'sonnet'|'opus'|'haiku'|'fable' 과 effort?: 'low'|'medium'|'high'|'xhigh'|'max' 가 둘 다 있다. 즉 dispatch 인자로 effort 를 넘길 수 있다. WorkflowInput 은 script/name/scriptPath/args/resumeFromRunId 뿐이고 model·effort 칸이 없다. AgentDefinition.effort 는 이름 수준 또는 정수를 받는다. Options.effort 는 세션용(query 옵션). 이 페이지는 340K자 중 300K자까지만 읽었다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "레포 기록 2.1.332 (plugins/spec-distill/dependencies.md) · 메모리상 최근 측정 2.1.325 · plugin-authoring.md 실측 2.1.261", latest: "문서에 최신 판 번호 없음. 문서가 Opus 5.5 · Sonnet 5.5 · Haiku 5.5 · Fable 5.2 를 말하는 판"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: both
    claim: "agent 정의 파일 frontmatter 에 model(sonnet|opus|haiku|fable|전체 모델 ID|inherit)과 effort(low|medium|high|xhigh|max, 모델에 따라 가능 수준이 다름)가 둘 다 있다. 모델 우선순위는 1 Agent 호출의 model 인자(별칭만, 전체 ID · inherit 불가) 2 정의 파일 model(inherit 포함) 3 CLAUDE_CODE_SUBAGENT_MODEL 4 부모 모델이다. CLAUDE_CODE_SUBAGENT_MODEL 과 CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1 을 함께 두면(v2.1.257+) 정의 파일 model 과 호출 인자를 모두 무시하고 한 모델로 강제한다. FORCE 에도 fork 와 inherit 스킬은 부모 모델을 쓴다. 없는 필드는 조용히 무시된다. 플러그인 subagent 는 permissionMode · mcpServers · hooks 가 무시된다(model · effort 는 해당 없음)."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332 (레포 기록)", latest: "문서 현재 판(번호 미표기)"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/model-config"
    supports: both
    claim: "effort 지정 수단과 우선순위(높은 쪽 먼저) 1 환경변수 CLAUDE_CODE_EFFORT_LEVEL(auto/unset 은 effort 를 보내지 않음, ultracode 불가) 2 세션 안 선택(/effort, /model 선택기, applyFlagSettings) 3 --effort 플래그(세션 한정, --effort ultracode 는 xhigh+ultracode) 4 settings 의 modelSettings 또는 effortLevel 키(low|medium|high|xhigh. max 불가) 5 모델 기본값. effortLevel 은 project·local·managed·--settings 파일의 최상위 키이고 Opus 5.5 · Sonnet 5.5 · Haiku 5.5 · Fable 5.2 이후 모델에서는 user settings 값이 무시된다. maxEffortLevel 설정과 조직 상한은 결과를 제한한다(더 낮은 쪽). 하위 agent 와 effort: effort 가 없는 subagent 는 «메인 대화와 같은 모델을 쓸 때만» 세션의 effort 를 따른다. 다른 모델이면 세션 level 이 적용되지 않는다. 정의 파일 effort 는 그 subagent 가 도는 동안 세션 level 을 덮는다. 환경변수 CLAUDE_CODE_EFFORT_LEVEL 은 subagent effort frontmatter 보다 우선한다. 모델별 기본: Fable 5.2 · Opus 5.5 · Sonnet 5.5 · Haiku 5.5 는 medium, Opus 4.7 은 xhigh, 그 밖은 high. 모델이 지원하지 않는 수준을 요청하면 그 이하 최고 수준으로 내려간다. 모델 설정 순서: /model > --model > ANTHROPIC_MODEL > settings model > ANTHROPIC_DEFAULT_MODEL. 이 페이지는 142K자 중 100K자까지만 읽었다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332 (레포 기록)", latest: "문서 현재 판"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/model-config"
    supports: both
    claim: "모델 별칭: default · best(=opus) · fable(Fable 5.2, ANTHROPIC_DEFAULT_FABLE_MODEL 로 바꿈) · sonnet(최신 Sonnet) · opus(최신 Opus) · haiku · sonnet[1m] · opus[1m] · opusplan(plan 모드는 opus, 실행은 sonnet). Anthropic API 에서 opus=Opus 5.5, sonnet=Sonnet 5.5, haiku=Haiku 5.5. 다른 provider 는 옛 판일 수 있다. 별칭은 시간에 따라 바뀌므로 고정하려면 전체 이름(claude-opus-5-5) 또는 ANTHROPIC_DEFAULT_OPUS_MODEL(Sonnet · Haiku 도 같은 꼴)을 쓴다. subagent 문서상 부모가 같은 계열이면 model: opus 는 부모와 같은 판으로 돈다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332 (레포 기록)", latest: "문서 현재 판"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/cli-reference"
    supports: both
    claim: "claude --model <별칭|전체 이름> 는 세션 모델을 정한다(settings model 과 ANTHROPIC_MODEL 을 덮음). --effort 플래그 행은 가져온 결과에서 본문을 읽지 못했다(긴 줄로 생략됨). --effort 의 존재는 model-config 페이지의 표(--effort flag, 세션 한정)로 확인했다. 허용값의 CLI 쪽 원문은 미확인이다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332 (레포 기록)", latest: "문서 현재 판"}
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/workflows"
    supports: both
    claim: "Workflow 스크립트에서 agent() 의 공식 예시는 옵션 schema · label 과 stallMs 이고 model · effort 옵션 칸은 문서에 없다. 다만 문서가 「스크립트가 한 단계에 이름 지은 모델은 subagent 모델 순서의 호출 인자 자리에 든다. 아무것도 안 정하면 세션 모델로 돈다」, 「availableModels 가 막으면 대체 모델로 돈다」고 적어 agent() 에 model 을 넘길 수 있음을 뒷받침한다. agent() 의 effort 옵션은 공식 문서에서 찾지 못했다. 같은 workflow 안 prompt-cache 문단은 «model, effort level, agent type, tools…» 가 같아야 캐시를 공유한다고 적어, 워크플로 agent 에 effort 가 있다는 간접 신호다. WorkflowInput 자체에는 model · effort 입력이 없다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332 (레포 기록)", latest: "문서 현재 판"}
    certainty: uncertain
  - url: "https://learn.chatgpt.com/docs/developer-commands?surface=cli"
    supports: both
    claim: "codex 호출 쪽 지정: --model / -m 은 설정된 모델을 이번 실행에 한해 덮는다. -c / --config key=value 는 반복 가능하고 값은 TOML 로 해석되며 안 되면 문자열이다. 그 호출에서 우선한다. --profile / -p 는 $CODEX_HOME/<name>.config.toml 을 기본 사용자 config 위에 얹는다. 이 페이지 앞 100K자에서 추론 강도 전용 플래그는 못 찾았다. 추론 강도는 -c model_reasoning_effort=... 로 정한다(아래 config-reference). developers.openai.com/codex/cli/reference 는 이 주소로 308 리다이렉트된다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "레포 기록 codex-cli 0.145.0 (2026-08 실측, 설계문서) · 0.144.6 (07-25 interview audit)", latest: "미확인. 문서 예시 모델이 gpt-6.x 라 레포 기록보다 한참 새 판이다"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-reference"
    supports: both
    claim: "config 키 model(문자열)과 model_reasoning_effort(문자열). 예시값은 low · medium · high · xhigh · max · ultra 이고 «모델과 클라이언트가 내세우는 수준»에 따라 달라 목록은 전수가 아니다. plan_mode_reasoning_effort 가 Plan 모드를 따로 덮는다. profile 파일은 config.toml 옆의 $CODEX_HOME/<이름>.config.toml 이고 --profile 로 고른다. 프로젝트 .codex/config.toml 은 profile 과 profiles 를 못 정하고 신뢰된 프로젝트에서만 읽힌다. 이 페이지는 166K자 중 100K자까지만 읽었다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "0.145.0 (레포 기록)", latest: "미확인"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-basic"
    supports: both
    claim: "codex 설정 우선순위(높은 쪽 먼저) 1 CLI 플래그와 -c/--config 2 프로젝트 .codex/config.toml(가까운 파일이 이김, 신뢰된 프로젝트만) 3 --profile 의 profile 파일 4 사용자 ~/.codex/config.toml 5 클라우드 관리 기본값 6 시스템 /etc/codex/config.toml 7 내장 기본값. 즉 호출 쪽 -m · -c 가 사용자 ~/.codex/config.toml 을 이기고, 프로젝트 config 는 profile 보다 위다. 검색 요약(2차 성격)은 Codex 0.134.0 이상에서 --profile 이 config.toml 의 [profiles.<이름>] 표를 더는 읽지 않고 별도 profile 파일을 쓴다고 전한다. 이 한 줄은 이번에 1차 원문으로 확인하지 못했다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "0.145.0 (레포 기록)", latest: "미확인"}
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "docs/plugin-authoring.md"
    anchor: "agent frontmatter 에 `model` 키를 두지 않는다 … CLI 2.1.261 실측(2026-09-06"
    line: 26
    claim: "레포 규칙은 agent 파일에 model 키 금지(리터럴 티어는 세션 선택을, inherit 는 CLAUDE_CODE_SUBAGENT_MODEL 을 덮는다는 2.1.261 실측 근거). effort 키에 대한 규칙은 이 줄에 없다. 공식 문서(2.1.332 이후 기준)는 frontmatter effort 를 인정하고 CLAUDE_CODE_EFFORT_LEVEL 이 그 위에 있다고 한다. 이 규칙이 effort 에도 미치는지는 레포가 말하지 않는다."
    touches: []
    decides: [OQ3]
  - id: RC2
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| claude-code | 2.1.332 | 2026-11-30 | 기록 | 잰 판을 기록만 한다 |"
    line: 20
    claim: "레포가 기록한 Claude Code 판은 2.1.332(2026-11-30). 이를 읽어 동작하는 스크립트는 없다(docs/superpowers/intent/2026-11-29-obvious-tradeoff-text-brief-context.audit.md RC46). 메모리상 측정판 2.1.325 와 plugin-authoring 의 2.1.261 은 더 오래된 값이다."
    touches: []
    decides: []
  - id: RC3
    path: "docs/superpowers/specs/2026-08-07-codex-usage-unification-design.md"
    anchor: "codex 실측 환경: `codex-cli 0.145.0` … 사용자 config 는 `model = \"gpt-5.6-sol\"` · `model_reasoning_effort = \"xhigh\"`"
    line: 895
    claim: "레포가 기록한 codex 판은 0.145.0(소스 tag rust-v0.145.0). 사용자 config 는 gpt-5.6-sol + xhigh 였다. 같은 스펙이 model_reasoning_effort 하향 핀 4곳 제거(136행)를 정했다."
    touches: []
    decides: [OQ4]
  - id: RC4
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "# 추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 사용자 codex 설정이 지배한다."
    line: 226
    claim: "현재 qg codex 러너는 model 과 effort 를 둘 다 넘기지 않아 사용자 ~/.codex/config.toml 이 지배한다. 락 test_codex_runner_no_effort_pin.sh 가 -c model_reasoning_effort 핀 재도입을 막는다고 docs/archive/plans/2026-08-09-codex-usage-unification.md:71 이 적는다(이 락 파일은 직접 열어 읽지 않았다). 호출 쪽 -c 가 사용자 config 를 이긴다는 공식 우선순위상, 한 곳의 값으로 따르게 하려면 러너가 -c 를 싣는 길이 기술적으로는 열려 있고 레포 락이 그 길을 막고 있다."
    touches: []
    decides: [OQ4]
  - id: RC5
    path: "/Users/jeonghokim/.claude/projects/-Users-jeonghokim-Downloads-devbrew/memory/reference_workflow_law2_agenttype.md"
    anchor: "Workflow 도구의 `agent()` 옵션은 `label / phase / schema / model / effort / isolation / agentType`"
    line: 10
    claim: "메모리 기록은 agent() 옵션에 model · effort 가 있다고 적는다. 레포 안 문서가 아니고 공식 문서로 확인되지 않은 2차 기록이라 근거로 쓰기 전 지금 판에서 재확인이 필요하다(메모리 자체 규칙: 잘못 쌓인 맥락은 없는 것보다 나쁘다). 같은 파일은 agent() 에 tool scoping 이 없다고도 적는다."
    touches: []
    decides: [OQ3]
unanswered: "Workflow agent() 의 effort 옵션은 공식 문서에서 찾지 못했다(model 은 문서 문장으로 간접 확인, effort 는 메모리 기록과 cache 문단의 간접 신호뿐). --effort 의 CLI 레퍼런스 원문 행과 codex 최신 판 번호 · codex 가 effort 를 지원하는 모델 목록 · CLAUDE_CODE_SUBAGENT_MODEL 이 effort 에 미치는지(문서상 model 전용으로만 서술됨)는 확인하지 못했다. 또 이 레포는 plugin-authoring 의 2.1.261 실측 시점 이후 기록판이 2.1.332 라 «agent 파일 model 키가 inherit 로 환경변수를 덮는다»는 실측이 지금 판에도 맞는지 이번 조사는 재측정하지 않았다."
```

### 조사 4 — orchestrator · R2 · 묶음 3

- 웹 1차 재확인(code.claude.com/docs/en/sub-agents 원문): frontmatter effort 는 「Overrides the session effort level, but not the `CLAUDE_CODE_EFFORT_LEVEL` environment variable.」 — 확인 [→ OQ3]
- 웹 1차 재확인(sub-agents 원문): 「With none of these, a subagent on the main conversation's model runs at the level you pick in the session … On another model, that level doesn't apply.」 — 확인 [→ OQ3]
- 웹 1차 재확인(sub-agents 원문): effort 없는 하위 agent 의 순서 CLAUDE_CODE_EFFORT_LEVEL → 띄운 subagent 의 effort → 「The level in `CLAUDE_CODE_SUBAGENT_EFFORT`, if you set it.」 → 같은 모델일 때 세션 level — 확인 [→ OQ3]
- 웹 1차 재확인(sub-agents 원문): 모델 순서 호출 인자 → 정의 model(inherit 포함) → CLAUDE_CODE_SUBAGENT_MODEL → 부모 모델, FORCE=1(v2.1.257+)은 정의 model 과 호출 인자를 무시 — 확인 [→ OQ3]
- 웹 1차 재확인(sub-agents 원문): 「it can also pass an `effort` parameter for that invocation」 · 「requires Claude Code v2.1.292 or later」 — 확인 [→ OQ3]
- 웹 재확인(model-config — 원문 앞 40K자 밖, 요약으로만): 사용자 settings 의 최상위 effortLevel 은 Opus 5.5 · Sonnet 5.5 · Haiku 5.5 · Fable 5.2 이후 모델에서 무시 · 이 모델들의 기본 effort 는 medium — 확인 못 함(요약 기반, 조사 2 · 3 과 일치) [→ OQ3]
- 이 세션의 Agent 도구 스키마에 effort(low · medium · high · xhigh · max) 칸이 있다 — 확인 [→ OQ3]
- 확인 RC10 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 주장과 일치(조사 3 의 RC1)
- 확인 RC11 — 확인 — plugins/quality-gates/README.md#qg 리뷰 agent(`code-recritic` · `security-reviewer`)는 모델을 고정하지 않는다 — 주장과 일치(136행, 149행에 FORCE 는 2.1.261 에서 frontmatter inherit 를 덮는 것만 쟀다고 적힘)(조사 3 의 RC2)
- 확인 RC12 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#리뷰어 모델: ${CLAUDE_CODE_SUBAGENT_MODEL:-세션 모델} — 주장과 일치(346행)(조사 3 의 RC3)
- 확인 RC13 — 확인 — docs/plugin-authoring.md#agent frontmatter 에 `model` 키를 두지 않는다 — 주장과 일치(26행, effort 키 규칙은 없음)(조사 2 의 RC1)
- 확인 RC14 — 확인 — plugins/spec-distill/dependencies.md#| claude-code | 2.1.332 | 2026-11-30 | 기록 | — 주장과 일치(20행)(조사 2 의 RC2)
- 확인 RC15 — 반증 — docs/superpowers/specs/2026-08-07-codex-usage-unification-design.md#codex 실측 환경 — 그 자리는 없는 경로이고 문서는 docs/archive/specs/2026-08-07-codex-usage-unification-design.md 에 있으며 주장은 docs/superpowers/specs/ 경로였다(조사 2 의 RC3)
- 확인 RC16 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#추론 강도 핀하지 않음 — 주장과 일치(락 plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh 실재, KEY='model_reasoning_effort')(조사 2 의 RC4)
- 확인 RC17 — 미확인 — ~/.claude/projects/-Users-jeonghokim-Downloads-devbrew/memory/reference_workflow_law2_agenttype.md#agent() 옵션 — 메모리 10행에 model · effort 가 적혀 있지만 레포 밖 2차 기록이고 지금 판의 공식 문서에서 effort 옵션을 찾지 못했다(조사 2 의 RC5)

## 위험 줄 대기

- 위험 — 실패 양식: 한 곳을 레포 스크립트만 읽는 설정 값으로 두면 하니스가 직접 띄우는 하위 agent · 세션은 그 값을 모른다 — 모든 dispatch 자리가 값을 실어 주지 않으면 갈래가 다섯에서 여섯으로 는다 — 조사 3 failure_modes 1 · code.claude.com/docs/en/model-config
- 위험 — 실패 양식: 추론 강도를 환경변수 CLAUDE_CODE_EFFORT_LEVEL 로 고정하면 하위 agent 의 effort 칸 · 호출 인자 · 지휘 세션의 /effort 까지 모두 그 값으로 눌린다 — 조사 3 failure_modes 2 · 조사 4 sub-agents 원문
- 위험 — 숨은 가정: 사용자 settings 의 effortLevel 로 high 를 맞출 수 있다고 보면 틀린다 — 새 모델(Opus 5.5 · Sonnet 5.5 · Haiku 5.5 · Fable 5.2)에서는 무시되고 기본이 medium 이라 조용히 medium 으로 돈다 — 조사 2 · 3 (요약 기반, 원문 확인 못 함)
- 위험 — 숨은 가정: 하위 agent 모델이 환경변수 하나로 정해진다고 보면 틀린다 — 호출 인자 > 정의 model > CLAUDE_CODE_SUBAGENT_MODEL > 부모 순서라 superpowers 나 외부 agent 가 실은 값이 한 곳을 덮는다 — 조사 3 · 조사 4 sub-agents 원문
- 위험 — 실패 양식: 효과 수준을 모델이 지원하지 않으면 그 아래로 내려가 high 가 한결같지 않다 — 조사 3 failure_modes 3
- 위험 — 실패 양식: codex 에 한 곳의 모델 · 추론 강도를 실으면 사용자 codex 설정을 덮어 「핀하지 않는다」 계약과 그 락(test_codex_runner_no_effort_pin.sh)을 깬다 — 한 곳의 값이 사용자 값보다 낮으면 그 계약이 막으려던 하향이 생긴다 — 조사 3 failure_modes 4 · RC10 · RC16

## R2

### 지금 이해
추론 강도를 싣는 공식 수단은 이미 있다 — 하위 agent 는 dispatch 의 effort 인자(v2.1.292+) · agent 파일 effort 칸 · 환경변수 CLAUDE_CODE_SUBAGENT_EFFORT, 세션은 --effort · 프로젝트 settings 의 effortLevel · 환경변수 CLAUDE_CODE_EFFORT_LEVEL(가장 위), codex 는 호출 쪽 -m · -c model_reasoning_effort 가 사용자 config 를 이긴다(조사 2 · 4). 모델도 dispatch 인자가 가장 위다. 다만 Opus 5.5 · Sonnet 5.5 · Haiku 5.5 · Fable 5.2 의 기본 추론 강도는 medium 이라(요약 기반), 지금은 어디서도 high 가 걸려 있지 않을 공산이 크다. 맹점 조사는 위험 여섯을 냈다(`## 위험 줄 대기`). 그리고 devbrew 는 플러그인 마켓플레이스라 그 플러그인이 다른 레포에서도 돈다 — 한 곳이 devbrew 레포 설정에만 있으면 다른 레포에서는 보이지 않는다(RC4 의 3층 해결자: 로드맵 · 레포 설정 · 기본값). 경로 (a) · (b).
조사 호출 3/60 · 이 라운드 본체 직접 1 · 조사 2 와 3 은 서로 기대지 않아 함께 띄웠다
- 확인 RC10 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 주장과 일치
- 확인 RC11 — 확인 — plugins/quality-gates/README.md#qg 리뷰 agent 는 모델을 고정하지 않는다 — 주장과 일치
- 확인 RC12 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#리뷰어 모델 — 주장과 일치
- 확인 RC13 — 확인 — docs/plugin-authoring.md#agent frontmatter 에 `model` 키를 두지 않는다 — 주장과 일치(effort 키 규칙은 없음)
- 확인 RC14 — 확인 — plugins/spec-distill/dependencies.md#claude-code 2.1.332 — 주장과 일치
- 확인 RC15 — 반증 — docs/superpowers/specs/2026-08-07-codex-usage-unification-design.md#codex 실측 환경 — 그 자리는 docs/archive/specs/ 아래이고 주장은 docs/superpowers/specs/ 였다
- 확인 RC16 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#추론 강도 핀하지 않음 — 주장과 일치(락 파일 실재)
- 확인 RC17 — 미확인 — memory/reference_workflow_law2_agenttype.md#agent() 옵션 — 레포 밖 2차 기록이고 공식 문서에서 effort 옵션을 찾지 못했다

### 다음 결정
외부 근거 처분: Claude Code · codex 공식 수단을 근거로 받는가 · 추천: 받아들이고 실측은 설계 때
위험 처분: 위험 여섯 가운데 설계가 다룰 것 · 추천: 없음 — 고르는 것이 사용자의 판단이다
OQ5: 한 곳이 다스리는 범위 — devbrew 플러그인이 도는 모든 레포인가, devbrew 레포 안만인가 · 추천: 플러그인이 도는 모든 레포

### 질문
외부 근거 — 「받아들이고 실측은 설계 때 (권장)」 — 얻음: 공식 문서를 근거로 바로 설계로 간다 · 내줌: 문서와 실제 동작이 다르면 설계 뒤에 드러난다 / 「지금 실측부터」 — 얻음: 격리 설치에서 하위 agent 에 high 가 실제로 닿는지 먼저 잰다 · 내줌: 컨텍스트 쌓기가 그만큼 길어진다 / 「받아들이지 않는다」 — 얻음: 이 근거 없이 간다 · 내줌: 수단을 다시 찾아야 한다
위험(여럿 고름) — 「스크립트 설정은 하니스가 모름」 · 「환경변수는 모든 층을 누름」 · 「사용자 settings 는 무시 · 기본 medium」 · 「호출 인자가 한 곳을 덮음」 — 각 얻음: 설계가 그 위험을 다룬다 · 내줌: 고르지 않은 위험은 설계에서 빠진다 (모델 지원 수준 · codex 계약 위험은 OQ4 와 함께 다음 라운드)
OQ5 — 「플러그인이 도는 모든 레포 (권장)」 — 얻음: 다른 레포에서 devbrew 플러그인을 써도 Fable 이 일꾼으로 뜨지 않는다 · 내줌: 한 곳을 플러그인 안에 실어야 해 판 올림이 따르고 레포마다 바꿀 길은 따로 정해야 한다 / 「devbrew 레포 안만」 — 얻음: 이 레포 설정 하나로 끝난다 · 내줌: 다른 레포에서는 지금처럼 세션 모델(Fable)을 이어받는다

### 답
→ S4 (외부 근거) · S5 (위험 넷) · S6 (다스리는 범위)

## R3

### 지금 이해
R2 로 외부 근거(S4) · 맹점 위험 넷(S5) · 범위(S6)가 정해져 landscape · blind_spot 이 닫혔다. 사용자 codex 설정은 지금 모델 gpt-6.2-astra · 추론 강도 high 다 — 한 곳이 codex 에 high 를 실어도 지금 값과 같다(8월 기록의 xhigh 는 낡음). superpowers 7.0.2 Model Selection 은 설계와 마지막 전체 브랜치 리뷰에 「the most capable available model, not the session default」를, 리뷰는 diff 크기 · 복잡도 · 위험에 맞춰 고르라고 한다. 경로 (a) · (b).
조사 호출 3/60 · 이 라운드 본체 직접 1
사실로 보고 직접 답한 질문 1개 — 사용자 codex 설정의 지금 추론 강도: ~/.codex/config.toml 2행 model_reasoning_effort = "high"
밀린 질문 1개 — 한 곳에 모델 이름(별칭)을 적는가(11월 15일 「이름 박지 않음」과의 관계)

### 다음 결정
OQ6: Fable 을 빼면 가장 센 자리에 오는 모델 · 추천: Opus
OQ7: qg 리뷰어의 모델 · 추천: 가장 센 모델 — 머지 전 마지막 전체 리뷰로 본다
OQ4: codex 를 한 곳의 모델 · 추론 강도로 따르게 하는 방식 · 추천: codex 칸을 따로 두고 모델 · high 를 싣는다
OQ8: 레포나 사용자가 한 곳을 덮어쓸 수 있는가 · 추천: 레포가 덮어쓸 수 있다(Fable 금지는 그대로)

### 질문
OQ6 — 「Opus (권장)」 — 얻음: 설계 · 마지막 리뷰가 Fable 없이 가장 센 모델로 돈다 · 내줌: Fable 이 더 나은 일도 Opus 로 돈다 / 「그때마다 사용자가 고른다」 — 얻음: 일마다 사용자가 정한다 · 내줌: 한 곳이 그 자리를 정하지 못한다
OQ7 — 「가장 센 모델 (권장)」 — 얻음: 머지 전 판정이 늘 같은 모델로 돈다 · 내줌: 작은 diff 에도 비싼 모델이 돈다 / 「diff 크기 · 위험에 맞춰」 — 얻음: superpowers 리뷰 지침 그대로 · 내줌: 판정 모델이 일마다 달라진다
OQ4 — 「codex 칸에 모델 · high (권장)」 — 얻음: 확인한 대로 codex 도 한 곳을 따른다 · 내줌: 「핀하지 않는다」 계약과 그 락을 뒤집는다 / 「추론 강도만 싣는다」 — 얻음: 모델은 사용자 codex 설정이 고른다 · 내줌: codex 모델은 한 곳 밖에 남는다 / 「지금처럼 사용자 설정」 — 얻음: 계약 · 락을 그대로 둔다 · 내줌: 확인한 「codex 도 따른다」를 뒤집는다
OQ8 — 「레포가 덮어쓸 수 있다 (권장)」 — 얻음: 다른 레포가 자기 사정에 맞게 바꾼다 · 내줌: 덮어쓴 레포에서는 한 곳이 하나가 아니다 / 「고정한다」 — 얻음: 어디서나 같은 값 · 내줌: 바꾸려면 플러그인 판을 올려야 한다

### 답
→ S7 (가장 센 자리 — 기타 입력 「fable」) · S8 (qg 리뷰어) · S9 (codex) · S10 (덮어쓰기)

## R4

### 지금 이해
가장 센 자리에 「fable」 이라고 적으셨다(S7). 이 답은 확인된 「Fable 은 하위 agent 나 담당자 세션으로 부르지 않는다」와 겹쳐 두 갈래로 읽힌다 — (1) 설계 · 마지막 전체 리뷰는 하위 agent 로 띄우지 않고 지휘하는 Fable 세션이 직접 한다(seed 의 「지휘하는 Fable 세션이 결국 마지막에 결과를 본다」와 맞음), (2) 그 자리만은 Fable 을 하위 agent 로 띄워도 된다(확인된 금지의 예외). 한 단어 답이라 되묻는다. qg 리뷰어는 diff 크기 · 위험에 맞춰(S8), codex 는 한 곳에 칸을 두고 모델 · high(S9), 레포 덮어쓰기 허용(S10). 경로 (b).
조사 호출 3/60 · 이 라운드 본체 직접 0
밀린 질문 1개 — 한 곳에 모델 이름(별칭)을 적는가

### 다음 결정
OQ6: Fable 을 빼면 가장 센 자리에 오는 모델 — 「fable」 의 뜻 · 추천: 지휘 세션이 직접 한다

### 질문
「지휘 세션이 직접 한다 (권장)」 — 얻음: Fable 을 하위 agent 로 부르지 않는다는 확인과 맞는다 · 내줌: 설계 · 마지막 리뷰가 지휘 세션의 맥락을 쓴다 / 「그 자리만 Fable 하위 agent」 — 얻음: 새 맥락의 Fable 이 그 자리를 맡는다 · 내줌: 「Fable 을 부르지 않는다」에 예외가 생긴다

### 답
→ S11 (기타 입력 — 가장 센 자리는 Opus · 지금 방식이 하드코딩 같다 · superpowers 와 기존은 어떤가)

### 조사 5 — steelman-builder · R5 · 묶음 4

```yaml
case_for_alternative:
  statement: "한 곳은 지휘 문서의 「모델 고르기」 표 하나다. 이 표는 superpowers SDD 「Model Selection」 을 가리키고 세 문장만 더한다: Fable 은 하위 agent · 담당자 세션으로 부르지 않는다, 가장 센 자리는 Opus, effort 는 high. 값을 실어 나르는 일은 이미 있는 손잡이가 한다 — `.devbrew.md` 의 review_model, CLAUDE_CODE_SUBAGENT_MODEL / CLAUDE_CODE_SUBAGENT_EFFORT, dispatch 의 model · effort 인자, 세션의 --model · --effort, 사용자 · 프로젝트 codex 설정. 새 설정 값 · codex 칸 · 스크립트 배선은 짓지 않는다."
  strongest: |
    goal 첫 줄은 「그냥 superpowers를 따라 간다고 생각하면 안돼?」 다. superpowers 「Model Selection」 에는 설정 파일 · 환경변수 · 모델 이름이 하나도 없다. 등급 셋과 판단이 전부다.
    - 리뷰 모델은 「scaled to the diff's size, complexity, and risk」 로 dispatch 마다 판단해서 고른다.
    - 역할마다 별칭을 박은 고정 값으로는 이 판단을 표현할 수 없다. diff 크기에 따라 움직이지 못하니 P1 · P9(S8) 를 스스로 어긴다.
    - 사용자가 S11 에서 「너무 하드코딩 같은데」 라고 했다. 11-15 에도 같은 모양의 안(레포 설정이 등급을 모델 이름으로 푸는 해결자)을 빼고 「모델을 하드코딩 하란말은 아니였어」 라고 했다. 두 번 같은 쪽으로 판정한 것이다.
    - goal 의 불만은 「Fable 이 담당자로 불렸다」 다. 이것은 지침에 Fable 제외 한 문장이 없어서 생긴 결함이다. 그 한 문장과 「가장 센 = Opus」 로 고쳐진다.
    - codex 칸은 이 사용자에게 얻는 것이 없다. ~/.codex/config.toml 이 이미 high 다. 그런데 레포 전역 락(추론 강도 핀 금지)을 깨고, xhigh 로 둔 사용자를 조용히 high 로 내린다.
    - 레포가 덮어쓰는 길(P7)도 이미 있다. Claude Code 는 프로젝트 settings 의 model · effortLevel 을 받고, codex 는 신뢰한 프로젝트의 `.codex/config.toml` 을 받는다.
case_for_current:
  strongest: |
    goal 둘째 줄은 「이게 한곳의 표를 안보는 느낌이었어」 다. 그리고 지침만 두는 방식은 이미 한 번 실패했다.
    - 11-15 부터 지휘 문서에 「역할에 맞는 모델을 이름으로 싣고 … superpowers Model Selection 을 가리킨다」 가 있었다. 그런데도 Fable 이 담당자 · 하위 agent 로 불렸다.
    - 원인은 구조다. 산문은 모델이 읽고 옮겨야 효력이 난다. superpowers 의 「most capable available model」 은 Fable 세션에서 그대로 Fable 로 풀린다.
    - 산문은 codex 러너 · Workflow · 스크립트 걸음 같은 비모델 자리가 읽을 수 없다. P3(「agent만이 아니야」) 를 지침으로는 원리상 채우지 못한다.
    - effort 도 같다. 새 모델의 기본은 medium 이고, 사용자 settings 의 effortLevel 은 Opus 5.5 · Sonnet 5.5 등에서 무시된다. 세션과 다른 모델로 뜬 하위 agent 는 세션 level 을 물려받지 않는다. 그래서 high 는 dispatch 마다 명시적으로 실어야 한다. 기억에 맡기면 조용히 medium 으로 떨어진다(S5 의 위험 넷).
    - 스크립트가 읽는 값 하나는 이 실어 나르기를 결정적으로 만든다. Fable 을 거절하는 검사를 붙일 자리도 생긴다.
    - prior-art 인 paseo-coordinator-board 도 등급 → 모델 후보 표 하나를 코드(shared/dispatch.ts)가 읽는 구조다.
    - 레포에 이미 같은 모양의 선례가 있다. review_model 이 스크립트가 읽는 설정 값에 모델 이름을 적는다.
premise_refutation:
  hits: [P6, P8]
  why: |
    P6 — 근거 https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/SKILL.md 와 RC1 (plugins/spec-distill/references/conductor-dispatch.md 「모델 이름은 문서에 박지 않는다」).
    - P1 은 「superpowers Model Selection 을 따른다」 고 했다. 그 본문은 설정 · 환경변수 · 모델 이름 없이, 리뷰를 「choose the model with the same judgment, scaled to the diff's size, complexity, and risk」 로 dispatch 마다 판단하게 한다.
    - 방향이 정한 꼴은 「한 곳은 스크립트가 읽는 설정 값이고 거기에 역할별 모델 별칭을 적는다」 다. 이 꼴은 그 판단을 고정 값으로 바꾼다. diff 크기에 맞춘다는 P9 도 고정 값으로는 표현되지 않는다.
    - 그래서 P6(이 꼴 그대로)은 P1 · P9 와 함께 참일 수 없다.
    - 판정 agent 에 한정한 설정 값은 이 충돌 밖이다. RC4 · RC6 이 이미 그렇게 한다.
    P8 — 근거 RC9 (plugins/quality-gates/scripts/run_codex_reviewer.sh 「추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 사용자 codex 설정이 지배한다」), RC10 (plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh 「리포 전역: 추론 강도 실행 인자 핀 없음」), https://learn.chatgpt.com/docs/config-file/config-basic.
    - codex 에서 사용자 · 프로젝트 설정을 이기는 것은 CLI 플래그와 `-c`/`--config` 뿐이다(문서의 우선순위 1위).
    - 그래서 「codex 칸에 high 를 싣는다」 는 러너에 `-c model_reasoning_effort=high` 를 넣는 일이 된다. 이것은 플러그인 전체를 훑는 레포 락이 RED 로 막는 행위 그 자체다.
    - 락에 적힌 이유(xhigh 사용자를 조용히 내림)도 그대로 맞는다.
    - 모델 `-m` 핀도 신뢰한 프로젝트의 `.codex/config.toml`(P7 의 레포 덮어쓰기)을 누른다.
premise_list_challenge: |
  1. P5 + P9 의 이음매가 비어 있다.
     - qg 리뷰어 모델을 diff 크기 · 위험에 맞춰 누가 고르는지가 없다.
     - RC6(docs/plugin-authoring.md: 게이트 판정에 들어가는 agent 에는 오케스트레이터가 `model` 인자를 넘기지 않는다)과 RC8(quality-pipeline SKILL.md 「Do not thread a `model:` override into any external dispatch」)은 writer 인 오케스트레이터의 선택을 막는다.
     - 따라서 둘 중 하나여야 한다. 스크립트가 diff 크기에서 등급을 결정적으로 내든지, 이 규칙을 고친다는 전제가 목록에 있어야 한다.
     - 이 자리는 「게이트일 때만 장치」 라는 기존 지침과도 맞는다. 판정 agent 쪽만은 스크립트가 읽는 값이 정당하다.
  2. P7 은 지금 받쳐 줄 층이 없다.
     - RC4(repo_defaults.py `_DEFAULTS` 의 review_model = None, 층은 로드맵 > 레포 설정 > 상수)에는 플러그인 수준 기본값이 없다.
     - 「모든 레포를 다스린다」 는 새 기본층을 뜻한다. 그 층이 Fable 제외 · Opus 같은 모델 이름을 플러그인 코드에 박게 된다는 점이 OQ9 와 바로 부딪친다.
  3. P2 를 지킬 수단이 전제에 없다. 생략하면 부모 모델을 물려받는다. 둘 중 하나가 함께 정해져야 P2 가 지켜진다.
     - 모든 dispatch 가 model 을 늘 싣는다.
     - CLAUDE_CODE_SUBAGENT_MODEL 바닥값을 둔다.
  4. P4 를 실어 나를 수단이 전제에 없다.
     - 사용자 settings 의 effortLevel 은 새 모델에서 무시되고, 세션과 다른 모델의 하위 agent 는 세션 level 을 물려받지 않는다.
     - 그래서 dispatch 의 effort 인자 · 세션의 --effort · CLAUDE_CODE_SUBAGENT_EFFORT 가운데 무엇이 운반체인지가 정해져야 한다.
  5. S3(설정 값 한 곳)와 사용자의 앞선 판단이 부딪친다.
     - 11-15 판단(메모리 feedback_guidance_over_mechanism.md: 「레포 설정이 등급을 모델 이름으로 푸는 해결자」 를 뺌 · feedback_subagent_model_explicit.md: 「모델을 하드코딩 하란말은 아니였어」)과 S11 이 S3 와 맞선다.
     - 사용자가 S11 로 S3 를 다시 연 것으로 읽는다. 이 두 메모리는 레포 밖 기록이라 repo_claims 에 넣지 않았다.
  6. 같은 입력을 다시 받은 정황은 없다.
recommendation: refined
refined_takes: |
  - 「한 곳의 표」 는 지킨다(goal 둘째 줄). 다만 값 표가 아니라 손잡이 표다. 자리는 conductor-dispatch.md 「모델 고르기」 이고, 칸은 자리 · 등급 · 그 자리가 읽는 손잡이다.
    - 하위 agent · 담당자 세션: superpowers 등급. 별칭은 「가장 센 자리(설계 · 마지막 전체 리뷰) = Opus」 와 「Fable 은 부르지 않는다」 두 문장에만 쓴다(S11 · P2).
    - effort: 모든 dispatch 에 high 를 명시한다(effort 인자 · --effort high). 원하면 CLAUDE_CODE_SUBAGENT_EFFORT 를 바닥으로 둔다.
    - 판정 agent: 스크립트가 읽는 설정 값을 쓴다. 게이트라 장치를 둘 수 있는 자리다. 있는 review_model 해결자(RC4)를 qg 리뷰어 · 재비판까지 넓히고, 레포가 덮어쓰게 둔다. 값이 Fable 이면 거절한다.
    - codex: 사용자 · 프로젝트 codex 설정이 정한다(지금 high). 표에는 「여기서 정한다」 만 적는다.
  - OQ9 에 대한 답: 별칭은 판정 agent 설정 값과 「가장 센 = Opus · Fable 제외」 문장에만 적는다. 24행은 이 두 예외를 허용하도록 고친다.
refined_drops: |
  - 하위 agent · 담당자 세션의 역할별 모델 별칭을 스크립트가 읽는 설정 값에 적는 것. superpowers 의 판단을 고정 값으로 바꾸고, diff 크기에 따라 움직이지 못하며, 11-15 결정 · S11 과 부딪친다.
  - codex 칸에서 모델 · high 를 실행 인자(`-m` · `-c model_reasoning_effort`)로 싣는 것. 레포 전역 락 RED, xhigh 사용자 하향, 프로젝트 `.codex/config.toml` 무시. 이 사용자에게는 얻는 것이 없다.
  - Workflow · 스크립트 걸음이 모델 이름 설정을 읽게 하는 배선. 스크립트 걸음은 리더가 직접 돌려 모델을 띄우지 않는다(conductor-dispatch.md 표의 「스크립트 걸음」 행).
evidence:
  - url: "https://github.com/obra/superpowers/blob/main/skills/subagent-driven-development/SKILL.md"
    supports: alternative
    claim: "Model Selection 은 설정 파일 · 환경변수 · 모델 이름 없이 등급(fast/cheap · standard · most capable available)과 판단으로만 쓰였다. 리뷰는 「scaled to the diff's size, complexity, and risk」 로 dispatch 마다 고르고, 「Always specify the model explicitly」 를 요구한다. 설치본 7.0.2 의 140~162행과 내용이 같다."
    touches: [P1, P6, P9]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: both
    claim: |
      - 하위 agent 모델의 우선순위: 호출 model 인자(별칭만 받음) > 정의의 model > CLAUDE_CODE_SUBAGENT_MODEL > 부모 모델. 생략하면 부모(Fable 세션이면 Fable)를 물려받는다.
      - effort 의 우선순위: CLAUDE_CODE_EFFORT_LEVEL > 호출 effort > 정의 effort, 없으면 부모 effort > CLAUDE_CODE_SUBAGENT_EFFORT.
      - 「On another model, that level doesn't apply」: 세션과 다른 모델의 하위 agent 는 세션 level 을 쓰지 않는다.
    touches: [P2, P3, P4]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/model-config"
    supports: both
    claim: |
      - Fable 5.2 · Opus 5.5 · Sonnet 5.5 · Haiku 5.5 의 기본 effort 는 medium 이다.
      - 사용자 settings 의 effortLevel 은 이 모델들에서 무시된다. 프로젝트 · local · managed settings 의 effortLevel 과 model 은 받는다.
      - 따라서 high 는 명시적 운반체가 필요하다(원안 편). 레포 덮어쓰기는 프로젝트 settings 로 이미 된다(대안 편).
    touches: [P4, P7]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-basic"
    supports: alternative
    claim: "codex 설정의 우선순위는 CLI 플래그 · --config > 프로젝트 .codex/config.toml(신뢰한 프로젝트만) > --profile > 사용자 ~/.codex/config.toml > 시스템 > 내장 기본값이다. 레포 덮어쓰기는 codex 에 이미 있다. 플러그인이 강도를 강제하려면 -c 핀밖에 길이 없다."
    touches: [P7, P8]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/devbrother2024/paseo-coordinator-board"
    supports: current
    claim: "prior-art: 등급 → 모델 후보를 한 표(설정 → 모델 배정)에 두고, 기본 후보 선정은 코드(shared/dispatch.ts)가 정한다. 한 표를 기계가 읽는 구조다. 다만 앱 UI 설정이라 플러그인 설정 파일과 꼴이 같지는 않다."
    touches: [P3, P6]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "등급은 넷이다. … 모델 이름은 문서에 박지 않는다."
    line: 24
    claim: "11-15 결정: 등급 기준은 superpowers 를 가리키기만 하고 모델 이름은 문서에 박지 않는다. 역할별 별칭을 한 곳에 적는 방향과 바로 부딪친다."
    touches: [P1, P6]
    decides: [OQ9]
  - id: RC2
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "담당자를 띄울 때마다 역할에 맞는 모델을 이름으로 싣고 고른 이유를 한 줄 알린다"
    line: 23
    claim: "지침에는 Fable 을 제외하는 문장이 없다. 싣지 않으면 세션 · 하위 agent 가 리더 모델로 뜬다고 적혀 있다. 지침만으로는 Fable 담당자를 막지 못한 구조적 빈틈이 여기다. 원안이 가장 강해지는 근거다."
    touches: [P2, P3]
    decides: [OQ9]
  - id: RC3
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "생각 깊이는 다루지 않고, 한도에 걸렸을 때 등급을 내리는 규칙은 두지 않는다."
    line: 26
    claim: "지금 지침은 effort 를 다루지 않는다. P4 를 넣으려면 이 줄을 바꿔야 한다."
    touches: [P4]
    decides: []
  - id: RC4
    path: "plugins/spec-distill/scripts/repo_defaults.py"
    anchor: "TEXT_KEYS = (\"test_command\", \"review_model\") · _DEFAULTS 의 \"review_model\": None · merge_layers"
    line: 33
    claim: "스크립트가 읽는 설정 값에 모델 이름을 적는 선례가 이미 있다(.devbrew.md 기본 브랜치 판, 로드맵 > 레포 설정 > 상수). 다만 플러그인 수준 기본값은 None(세션 모델)이다. 「모든 레포를 다스림」(P7)을 받칠 층은 없다."
    touches: [P5, P6, P7]
    decides: [OQ9]
  - id: RC5
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "모델 칸은 해결자(`review_model`)의 값이 그 칸이 받는 이름일 때만 그 값을 싣고, 아니면 칸을 뺀다."
    line: 25
    claim: "판정 agent 는 리더가 고르지 않고 해결자 값을 쓴다. 판정 자리에 한해서는 「스크립트가 읽는 값」 이 지금 규칙이다."
    touches: [P5]
    decides: [OQ9]
  - id: RC6
    path: "docs/plugin-authoring.md"
    anchor: "그 agent 의 출력이 **게이트 판정(verdict·findings)에 들어가면 인자를 넘기지 않는다.**"
    line: 27
    claim: "agent frontmatter 에는 model 키를 두지 않는다. dispatch 의 model 인자는 오케스트레이터 재량이지만 게이트 판정 agent 에는 넘기지 않는다. 오케스트레이터가 diff 크기로 qg 리뷰어를 고르는 P9 와 부딪친다. 사용자가 12-05 에 Law 문서를 지웠어도 이 본문은 레포에 남아 있다."
    touches: [P5, P9]
    decides: [OQ9]
  - id: RC7
    path: "plugins/quality-gates/README.md"
    anchor: "Choosing a cheaper tier for devbrew subagents is the user's call, not the plugin's."
    line: 143
    claim: "qg 리뷰 agent 는 모델을 고정하지 않고 CLAUDE_CODE_SUBAGENT_MODEL 또는 세션 모델을 따른다(136행). 등급 선택은 사용자 settings 의 몫이다. 있는 손잡이가 환경변수다."
    touches: [P5, P9]
    decides: []
  - id: RC8
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "Do not thread a `model:` override into any external dispatch."
    line: 402
    claim: "qg 는 외부 리뷰어 dispatch 에 model 을 싣지 않는다. 346행은 리뷰어 모델을 ${CLAUDE_CODE_SUBAGENT_MODEL:-세션 모델} 로 알린다. P5 · P9 를 넣으려면 이 두 자리를 고쳐야 한다."
    touches: [P5, P9]
    decides: []
  - id: RC9
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "추론 강도(`model_reasoning_effort`)는 핀하지 않는다 — 사용자 codex 설정이 지배한다."
    line: 226
    claim: "하니스가 강도를 박으면 high/xhigh 사용자가 조용히 내려가 별 모델 적발력이 깎인다는 계약이다. codex 칸에 high 를 싣는 P8 과 정면으로 부딪친다."
    touches: [P8]
    decides: []
  - id: RC10
    path: "plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh"
    anchor: "ok \"리포 전역: 추론 강도 실행 인자 핀 없음\""
    line: 96
    claim: "모든 플러그인(링크 포함)의 비주석 줄에서 `-c`/`--config` 와 model_reasoning_effort 가 한 줄에 함께 있으면 RED 다. codex 칸을 실행 인자로 구현하면 이 락이 막는다."
    touches: [P8]
    decides: []
  - id: RC11
    path: "plugins/spec-distill/README.md"
    anchor: "| `review_model` | 통합 리뷰어 · 옮김 대조의 모델 | 없음(세션 모델) | 받는다 |"
    line: 313
    claim: "review_model 이 다스리는 자리는 통합 리뷰어 · 옮김 대조 둘뿐이다. qg 리뷰어 · 재비판은 이 값 밖이라, 「판정 agent 도 한 곳이 정한다」(P5)는 지금 갈라져 있다."
    touches: [P5]
    decides: [OQ9]
```

## R5

### 지금 이해
의심 방향: 한 곳을 역할별 모델 이름 · high · codex 칸을 적은 설정 값으로 두는 것(S3 · S9). trigger: 기존 사용자 제약과의 충돌(S11 「너무 하드코딩 같은데」 · conductor-dispatch.md 「모델 이름은 문서에 박지 않는다」). steelman(ST1) 결과 재검토 열림 — 전제 P6 · P8 충돌 확인 2건. builder: refined · orchestrator: 보완. 레포 주장 11개 확인(RC18–RC28, `## 반대 논거 기록 대기` 의 ST1 게이트-전 확인).
조사 호출 4/60 · 이 라운드 본체 직접 1

### 다음 결정
ST1 처분 — 유지 / 보완 / 전환 / 보류

### 질문
steelman 고정 순서 — 「유지」 · 「보완 (builder·orchestrator 추천)」 · 「전환」 · 「보류」 (설명은 steelman.md 규약 문면)

## 반대 논거 기록 대기

#### ST1 — 한 곳을 모델 이름을 적은 설정 값으로 두는 방향

##### dispatch 입력
- goal: S1 원자료 마지막 두 줄(「지금 턴을 넘어가면서 점점 이상해지는거 같아 그냥 superpowers를 따라 간다고 생각하면 안돼? …」 · 「그리고 이게 한곳의 표를 안보는 느낌이었어」)
- trigger: 기존 사용자 제약과의 충돌 — S11 「지금 하는 방식이 너무 하드코딩 같은데」 · conductor-dispatch.md 「모델 이름은 문서에 박지 않는다」
- 전제: P1 superpowers Model Selection 을 따르고 고치지 않는다(S1) · P2 Fable 은 하위 agent · 담당자 세션으로 부르지 않는다(S1) · P3 모든 자리가 같은 한 곳을 본다, agent 만이 아니다(S1) · P4 추론 강도는 모든 자리 high(S1) · P5 판정 agent 도 한 곳이 정한다(S2) · P6 한 곳은 스크립트가 읽는 설정 값이다(S3) · P7 모든 레포를 다스리고 레포가 덮어쓴다(S6 · S10) · P8 codex 칸에 모델 · high(S9) · P9 가장 센 자리 Opus, qg 리뷰어는 diff 크기 · 위험에 맞춰(S11 · S8) · P10 지휘 세션은 한 곳 밖(S1)
- 제약 S-id 범위: S1–S11

##### builder 출력
(조사 5 원문 — 아래 `### 조사 5` 블록 그대로)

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

### 답
→ S12 (보완) · S13 (기타 입력 — 지휘자는 Fable 이 많음 · 담당자는 Opus · 대시보드에 전달 · config driven)

## R6

### 지금 이해
지휘 세션은 대개 Fable(사용자가 고름), 담당자 세션 · 가장 센 자리는 Opus, 추론 강도는 모두 high(S13). config driven 요구를 superpowers 와 맞추는 꼴 — 띄울 때마다 등급은 superpowers 판단으로 고르고 설정 파일은 등급 → 모델만 적는다. 이 꼴은 ST1 이 짚은 P6 충돌(고정 값이 diff 크기 판단을 못 함)을 피한다. 겹침: 11월 15일 사용자가 「레포 설정이 등급을 모델 이름으로 푸는 해결자」를 뺀 기록(메모리 — 레포 밖)이 있고 이번 요구는 그것을 다시 들인다. 대시보드 세션(devbrew-7d, feature/artifact-dashboard)에 S13 요구를 전했다(읽음 미확인). 경로 (b) · (d).
조사 호출 4/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ9: 설정 파일에 무엇을 적는가 · 추천: 등급 → 모델 전부
근본 문제 확인 · 추천: 없음 — 저자의 풀이라 사용자가 고른다

### 질문
OQ9 — 「등급 → 모델 전부 (권장)」 — 얻음: 세 등급이 모두 설정에서 풀리고 대시보드에 보인다 · 내줌: 11월 15일에 뺀 해결자를 다시 들인다 / 「가장 센 자리만」 — 얻음: 설정이 작다 · 내줌: 나머지 등급은 세션이 골라 대시보드에 안 보이고 매번 명시해야 한다
근본 문제 — 「맞다」 — 얻음: 설계의 출발점으로 쓴다 · 내줌: 빠진 문제는 설계가 못 다룬다 / 「다르다」 — 얻음: 출발점을 고친다 · 내줌: 한 라운드가 더 돈다

### 답
→ S14 (등급 → 모델 전부) · S15 (근본 문제 맞다)

## R7

### 지금 이해
남은 열린 질문 셋(OQ12 추론 강도 운반체 · OQ13 qg 리뷰어 등급을 누가 고르는가 · OQ14 플러그인 기본층과 설정 파일의 자리 · 키 모양)은 구현에 가까워 설계에서 실측 · 대시보드 세션과 맞춰 정하는 편이 맞다. 경로 (b).
조사 호출 4/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ12 · OQ13 · OQ14 를 어디서 정하는가 · 추천: 설계로 넘긴다

### 질문
「설계로 넘긴다 (권장)」 — 얻음: 설계가 실측과 대시보드 모양을 보고 정한다 · 내줌: 설계 중에 다시 물을 수 있다 / 「지금 더 묻는다」 — 얻음: 설계 전에 셋을 정한다 · 내줌: 실측 없이 정해 뒤집힐 수 있다

### 답
→ S16 (설계로 넘긴다) · S17 (기타 입력 — 모델 · 추론 강도 둘 다 config driven)

### 조사 6 — open-researcher · R8 · 묶음 5

```yaml
evidence:
  - url: "https://code.claude.com/docs/en/workflows"
    supports: current
    claim: "(1-model) 문서는 agent() 의 model 칸이 있다고 간접 말한다. 원문: 'Claude Code picks each workflow agent's model in the same order it uses for subagents. A model the script names for a stage counts as the per-invocation model in that order. When nothing else assigns one, the agent runs on your session's model.' 옵션 이름(model)·받는 값(별칭/전체 ID)·문법은 이 페이지에 없다. 같은 페이지가 직접 보인 agent() 옵션은 schema · label · stallMs 뿐이다(예: agent(prompt, { stallMs: 1800000 }))."
    touches: []
    decides: [OQ12, OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332 (plugins/spec-distill/dependencies.md 20행 기록)", latest: "문서에 판 번호 없음. 문서 본문에 v2.1.318, v2.1.319 가 최신 언급"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/workflows"
    supports: current
    claim: "(1-effort) workflows 페이지 전문을 읽었으나 agent() 에 effort 옵션이 있다는 문장은 없다. 'effort' 는 ultracode 와 프롬프트 캐시 키('same model, effort level, agent type, tools, output schema, and working directory') 문맥에만 나온다. agent() 의 effort 옵션 존재 여부는 이 페이지로 확정 못 한다(없다고도 단정 못 함)."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/workflows"
    supports: current
    claim: "(1-agentType) 이 페이지는 agentType 옵션을 적지 않는다. 캐시 문장에 'agent type' 이 같음의 조건으로만 나온다. 레포의 agentType 사용(repo_claims RC1)은 이 페이지가 아닌 레포 기록이 근거다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/env-vars"
    supports: current
    claim: "(2-EFFORT) 원문 표 행: 'CLAUDE_CODE_SUBAGENT_EFFORT | The default effort level for subagents and workflow agents: low, medium, high, xhigh, or max. It doesn't apply to forks, forked skills, or teammates. Requires Claude Code v2.1.315 or later'. 즉 workflow agent 에 전달된다고 명시. (env-vars 페이지 100000자 이후 구간에서 확인)"
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332 (>= 2.1.315 요건 충족)", latest: "문서에 최신 판 없음"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/env-vars"
    supports: current
    claim: "(2-FORCE) 원문: 'CLAUDE_CODE_SUBAGENT_MODEL_FORCE | Set to 1 to force one model onto subagents, teammates, and workflow agents. ... Requires Claude Code v2.1.257 or later'."
    touches: []
    decides: [OQ12, OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/model-config"
    supports: current
    claim: "(2-MODEL) 뒷부분(100000자 이후) 환경변수 표 원문: 'CLAUDE_CODE_SUBAGENT_MODEL | The default model for subagents, agent team teammates, and workflow agents that aren't assigned a model another way. Accepts an alias such as haiku or a full model name. A per-invocation model or a definition's model field, including inherit, takes precedence. To change that, set CLAUDE_CODE_SUBAGENT_MODEL_FORCE'. workflow agent 에 전달된다고 명시."
    touches: []
    decides: [OQ12, OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/model-config"
    supports: current
    claim: "(2-EFFORT_LEVEL, effortLevel) 앞부분(0~100000자) 원문: 우선순위 1 'The CLAUDE_CODE_EFFORT_LEVEL environment variable' > 2 세션 중 고른 값(/effort 등) > 3 '--effort' > 4 설정(effortLevel 키·modelSettings) > 5 모델 기본. 'On the main conversation's model, a subagent or teammate with no other level set runs at the level you pick in the session or set with --effort. On another model, that level doesn't apply.' 프로젝트·로컬·managed settings 의 최상위 effortLevel 은 받고 'In your user settings file, Claude Code ignores a top-level effortLevel key for Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2, and newer models.' 이 페이지는 workflow agent 의 effort 를 따로 말하지 않는다('The page doesn't mention workflow agents' effort'). 100000자 이후 구간(1M 컨텍스트·환경변수·판 이력)에는 effort 관련 문장이 없다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/env-vars"
    supports: current
    claim: "(2-EFFORT_LEVEL 행) 원문: 'CLAUDE_CODE_EFFORT_LEVEL | Set the effort level for supported models. Values: low, medium, high, xhigh, or max. ... Takes precedence over --effort, /effort, and the modelSettings and effortLevel settings.' (auto/unset 이면 effort 를 보내지 않아 API 기본이 적용)."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: current
    claim: "(subagent 순서, workflows 페이지가 'same order' 로 가리킴) 모델 우선순위 원문: '1. The per-invocation model parameter ... 2. The model field in the subagent's definition, including inherit 3. The CLAUDE_CODE_SUBAGENT_MODEL environment variable 4. The main conversation's model'. effort 는 'A subagent other than a fork, forked skill, or teammate runs at the first of these that applies: 1. CLAUDE_CODE_EFFORT_LEVEL 2. The effort set for the subagent that spawned it, or a level set only for the current turn, such as a skill's effort 3. CLAUDE_CODE_SUBAGENT_EFFORT. With none of these, a subagent on the main conversation's model runs at the level you pick in the session, such as with /effort, or set with --effort. On another model, that level doesn't apply.' 이 effort 순서가 workflow agent 에도 그대로 적용된다는 문장은 없다(subagent 절 문장). sub-agents 페이지는 앞 100000자만 읽음(14526자 미독)."
    touches: []
    decides: [OQ12, OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/workflows"
    supports: current
    claim: "(3-기본값) 아무것도 정하지 않을 때: 모델은 'When nothing else assigns one, the agent runs on your session's model.' (환경변수 CLAUDE_CODE_SUBAGENT_MODEL 이 있으면 그 값 — model-config 행). effort 는 workflows 페이지가 직접 말하지 않는다. 가장 가까운 문장은 sub-agents/model-config 의 subagent 절('a subagent on the main conversation's model runs at the level you pick in the session ... On another model, that level doesn't apply')이며, agent() 스테이지에 적용되는지는 문서가 명시하지 않았다. 따라서 effort 기본값은 추정이고 격리 설치 실측이 필요하다."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/workflows"
    supports: current
    claim: "availableModels 허용 목록 문장: 'When an availableModels allowlist blocks a model the script requests for an agent, that agent runs on a substituted model instead, following the same substitution rules as subagents.' 스크립트가 모델을 요청한다는 두 번째 근거."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/agent-sdk/typescript"
    supports: current
    claim: "뒷부분(300000자 이후, 총 340210자)에는 Workflow·agent() 옵션·모델·effort 내용이 없다(SDKTaskStarted 등 메시지 타입, Sandbox 설정). Workflow 도구 입력은 200000~300000자 구간에 있고 필드는 script · name · scriptPath · args · resumeFromRunId · title · description 뿐이다. model/effort 칸은 없다(그건 Agent 도구 입력 몫). 'The Workflow tool is available in Agent SDK v0.3.149 and later.' 또 'parent_task_id ... absent when ... A teammate or an agent inside a workflow launched the task', 그리고 앞쪽 구간에 modelUsage 가 'Workflow agents' 호출을 센다는 언급."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/agent-sdk/typescript"
    supports: alternative
    claim: "AgentDefinition 타입에 model?: string 과 effort?: 'low'|'medium'|'high'|'xhigh'|'max'|number 가 있다. 이는 SDK 의 agents 옵션(서브에이전트 정의)이며 Workflow agent() 옵션이 아니다. 혼동 주의."
    touches: []
    decides: [OQ12]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-08-22-subagent-adjudication-contract-design.md"
    anchor: "const auditor = (prompt, opts) => agent(prompt, {...opts, agentType: 'plugin-audit:plugin-auditor'})"
    line: 422
    claim: "레포는 Workflow JS 의 agent() 옵션으로 agentType 을 이미 쓴다(설계·계획·옛 archive 에 동일 꼴). 레포 안에서 agent() 호출에 model 이나 effort 를 넘기는 코드는 grep 으로 찾지 못했다(docs 파일 범위, 0건)."
    touches: []
    decides: [OQ13]
  - id: RC2
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| claude-code | 2.1.332 | 2026-11-30 | 기록 | 잰 판을 기록만 한다 |"
    line: 20
    claim: "레포가 기록한 Claude Code 판은 2.1.332. CLAUDE_CODE_SUBAGENT_EFFORT 요건(v2.1.315+)과 MODEL_FORCE 요건(v2.1.257+)은 이 판이 충족한다."
    touches: []
    decides: [OQ12]
unanswered: "workflows 페이지·Workflow 도구 스키마에 agent() 의 model 옵션 값 형식과 effort 옵션 존재 여부가 적혀 있지 않다(model 은 'a model the script names for a stage' 로만 간접 확인). effort 를 정하지 않았을 때 agent() 단계의 실제 effort 와 CLAUDE_CODE_EFFORT_LEVEL · 프로젝트 effortLevel 이 agent() 단계로 가는지는 공식 문서에 직접 문장이 없어 격리 설치 실측이 필요하다. sub-agents 페이지 끝 14526자는 미독."
```

### 조사 7 — repo-researcher · R8 · 묶음 5

```yaml
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "### Step 3 — reviewers / **시작 구성** 표 (자리 · agent · 조건)"
    line: 372
    claim: "리뷰어 선택 걸음은 있다. 하지만 고르는 쪽은 스크립트가 아니라 SKILL 을 읽는 오케스트레이터(모델)다. 표의 항상 셋(정확성 code-reviewer · 보안 security-reviewer · codex 러너)에 조건부 넷을 diff 내용으로 더한다. 조건부 넷은 테스트 파일 추가·변경(pr-test-analyzer), 에러 처리 줄(silent-failure-hunter), 새 타입 정의(type-design-analyzer), 주석 줄 50줄 초과 또는 변경 줄의 절반 이상이 주석(comment-analyzer)이다. 표 뒤 문장은 신호가 없는 리뷰어나 다른 읽기 전용 리뷰 agent 도 한 줄 근거를 달고 더할 수 있다고 한다. 재비판 code-recritic 은 항상 부른다. 이 신호들은 표 칸의 산문 조건이다. 신호를 계산하는 스크립트는 찾지 못했다. 시작 줄과 끝 줄(`> [quality-gates] 리뷰어 <n>명을 부른다 … 선택/더함/제외`)이 선택과 근거를 사람에게 보인다. 바뀌는 것은 부르는 리뷰어의 종류와 수이고, 리뷰 강도(깊이)나 모델 등급은 아니다."
    touches: []
    decides: ["OQ13"]
  - id: RC2
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "Step 1c `files:` / `filtered_files:` / `degraded:` 값; 「diff 가 한 리뷰어에게 너무 크면 파일 묶음으로 나눠 같은 리뷰어를 나란히 부를 수 있다(나눠 돌림)」"
    line: 283
    claim: "결정적으로 나오는 크기·범위 값은 review-diff.sh 가 내는 `files:`(문서 경로를 빼기 전 바뀐 파일 수) · `filtered_files:` · `degraded:` 다. check-review-scope.sh 는 `changes_exist` · `branch_ahead_count`(커밋 수가 아니라 변경 파일 수) · `worktree_dirty` · `base` · `degraded` 를 낸다. 범위 모드(P2b)는 커밋 수와 바뀐 파일 수를 한 줄로 알린다. 이 값들은 정직-verdict floor(`scope-empty` · `error-axis`)와 빈 diff 중단에만 쓰인다. 줄 수나 diff 크기 임계값으로 리뷰어를 고르거나 강도를 바꾸는 코드는 없다. 파일 수는 리뷰어 선택에 쓰이지 않는다. 큰 diff 는 나눠 돌림(같은 리뷰어를 파일 묶음별로 여러 번 부름)으로 처리하며, 그 판단도 모델이 한다. 위험 점수 계산은 없다. review-diff.sh 는 바이너리 · 제외 경로를 가려 알리고(numstat 의 `-\\t-`), secret-scan.py 는 비밀값을 찾는다. trivia 판단('한 문장으로 설명되는 diff' — typo · rename · 주석만 · 포매팅, 파일 수와 무관)도 모델 판단이며 결과는 파이프라인을 건너뛰는 것이다."
    touches: []
    decides: ["OQ13"]
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "echo \"> [quality-gates] 리뷰어 모델: ${CLAUDE_CODE_SUBAGENT_MODEL:-세션 모델}(CLAUDE_CODE_SUBAGENT_MODEL 이 있으면 그 값, 없으면 세션 모델)\""
    line: 346
    claim: "qg 는 리뷰어 모델을 고르거나 싣지 않고, 사용자 환경변수 CLAUDE_CODE_SUBAGENT_MODEL 이 있으면 그 값을, 없으면 세션 모델을 알리기만 한다."
    touches: []
    decides: ["OQ13"]
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "「If `pr-review-toolkit` is not installed, continue and print … Do not thread a `model:` override into any external dispatch.」"
    line: 400
    claim: "401~402행의 금지는 문면상 pr-review-toolkit 외부 specialist dispatch 에만 걸린다. 위치가 미설치 degraded 문장 바로 뒤이고, 금지의 대상은 `external dispatch` 다. 오케스트레이터가 골랐는지 스크립트·설정이 낸 값인지 가르는 말은 없다. `model:` override 를 싣는 것 전체를 막는다. qg 자체 agent(security-reviewer · code-recritic)와 codex 러너에 대한 별도 모델 금지 문장은 이 자리에 없다."
    touches: []
    decides: ["OQ13"]
  - id: RC5
    path: "docs/plugin-authoring.md"
    anchor: "「**agent frontmatter 에 `model` 키를 두지 않는다.**」 / 「dispatch 시점의 `model` 인자는 오케스트레이터의 재량이다 … 게이트 판정(verdict·findings)에 들어가면 인자를 넘기지 않는다」"
    line: 26
    claim: "26행은 agent frontmatter 의 `model` 키(리터럴 티어와 `inherit` 모두)를 금지한다. 근거는 세션 모델 선택과 사용자의 CLAUDE_CODE_SUBAGENT_MODEL 을 덮어쓴다는 것이고, 어느 값이든 하니스가 티어를 정하는 것이라 P8 위반이라고 적었다. 이 P8 인용은 메모리가 이미 철학 문서가 지워졌다고 한 항목이라 있는 규칙으로 읽으면 안 된다. 27행은 dispatch 시점 `model` 인자를 오케스트레이터의 재량으로 두되, 그 agent 의 출력이 게이트 판정(verdict·findings)에 들어가면 인자를 넘기지 않는다. 이유는 writer 인 오케스트레이터가 자기 리뷰어의 티어를 고르는 구조가 Law 2 취지와 충돌한다는 것이다. 금지의 문면은 오케스트레이터가 고르는 것에 맞춰져 있다. 스크립트·설정이 낸 값을 싣는 경우는 이 글이 다루지 않는다. 재량이 허용되는 쪽은 사람이 읽는 출력만 내는 agent(예 smoke-probe)다. 금지 쪽 예시는 spec-distill:doc-recritic 이고, frontmatter 에 model 키가 없고 dispatch 에 `model:` 도 없다. 잠금은 shared/tests/test_docreview_agents.sh(키 부재)와 shared/tests/test_copy_of_contract.sh(사본 바이트 동일)다."
    touches: []
    decides: ["OQ13"]
  - id: RC6
    path: "plugins/spec-distill/scripts/repo_defaults.py"
    anchor: "TEXT_KEYS = (\"test_command\", \"review_model\") · KEYS · ROADMAP_LAYER_KEYS · _DEFAULTS[\"review_model\"] = None"
    line: 33
    claim: "review_model 은 해결자가 낸다. 텍스트 키이고, 로드맵 층이 받는 키이며, 기본값은 None(값 없음 → 세션 모델)이다. 합치는 순서는 CHANGELOG 기준으로 로드맵 머리말 > 레포 설정 파일(.devbrew.md) > 기계 상태 > 기본값이고 값마다 출처를 보인다. 종료 코드는 1(값 없음)과 3(설정을 못 읽음)이 epic-conductor SKILL 에 쓰여 있다. 값은 스크립트와 설정이 정한다. 레포 설정 파일의 키 모양은 .devbrew.md 레포 루트 머리말이고, README 의 `## 설정` 에 예시가 있다(README 300·313행). 이 해결자는 대시보드가 읽을 꼴이나 모든 레포에 걸친 플러그인 기본층은 아니다. 레포 단위 설정이다. 이 스크립트 안에서 `review_model` 값을 모델 이름 목록과 대조하는 코드는 찾지 못했다."
    touches: []
    decides: ["OQ14"]
  - id: RC7
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "「판정에 들어가는 agent(지휘가 띄우는 것은 통합 리뷰어 · 옮김 대조 둘이다)는 지금 규칙 그대로다 — 리더가 모델을 고르지 않는다. 모델 칸은 해결자(`review_model`)의 값이 그 칸이 받는 이름일 때만 그 값을 싣고, 아니면 칸을 뺀다.」"
    line: 25
    claim: "spec-distill 은 판정 agent(통합 리뷰어 · 옮김 대조)에 대해 「리더가 모델을 고르지 않는다」를 지킨다. 대신 해결자가 낸 review_model 을 dispatch 모델 칸에 싣는 길을 연다. 즉 spec-distill 은 plugin-authoring 27행의 금지를 「오케스트레이터가 고르는 것」에 한정해 읽고, 스크립트·설정이 낸 값은 허용으로 읽는다. 같은 줄 앞(23행)은 판정 밖 담당자에 대해서는 리더가 역할에 맞는 모델을 이름으로 싣게 한다. 26행은 생각 깊이(effort)를 다루지 않으며 한도 시 등급 내림 규칙을 두지 않는다고 적었다. 따라서 effort 운반체는 이 문서에 없다. 이것은 plugin-authoring 의 문면이 허용하는지에 대한 레포 쪽 해석이다. plugin-authoring 에 이 해석을 명시한 문장은 없다."
    touches: []
    decides: ["OQ12", "OQ13"]
  - id: RC8
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "### 6. 통합 리뷰어 · ### 7. 옮김 대조 — `model: \"<review_model — 받는 이름일 때만>\"`"
    line: 124
    claim: "두 dispatch 자리(6 통합 리뷰어 spec-distill:integration-reviewer, 7 옮김 대조 spec-distill:relay-checker)가 `repo_defaults.py get review_model --roadmap <로드맵>` 의 값을 `model:` 칸에 싣는다. 종료 코드 1(값 없음)이거나 받는 이름이 아니면 칸을 빼 세션 모델로 가며 그 사실을 알린다. 종료 코드 3(설정을 못 읽음)이면 사유 줄을 보이고 칸을 빼 세션 모델로 간다. 두 dispatch 는 `**처분** — consumer=orchestrator · fail-closed` 앵커를 단다. 「받는 이름」이 무엇인지(어떤 이름 집합인지)를 정의한 문장은 spec-distill 아래에서 찾지 못했다. 정의가 conductor-dispatch.md · conducting-step-5.md 등 여러 파일에 같은 어구로 반복될 뿐이다. 이 SKILL 의 dispatch 는 effort 인자를 싣지 않는다."
    touches: []
    decides: ["OQ12", "OQ13"]
  - id: RC9
    path: "plugins/spec-distill/CHANGELOG.md"
    anchor: "「지휘자의 통합 리뷰 · 옮김 대조가 리뷰 모델을 로드맵 머리말이 아니라 해결자(`repo_defaults.py get review_model`)에서 얻는다 — 레포 설정 파일의 `review_model` 도 쓰이고, 설정을 못 읽으면 사유를 보이고 세션 모델로 간다.」"
    line: 937
    claim: "리뷰 모델 출처를 로드맵 머리말 한 곳에서 해결자(로드맵 > .devbrew.md > 기본값)로 옮긴 이력이다. 사용자 설정이 낸 값을 판정 agent 모델 칸에 싣는 구조는 의도된 설계였다. 그 판의 .devbrew.md 키 아홉 개 목록은 922행에 있다(specs_dir · plans_dir · roadmaps_dir · interview_dir · test_command · test_failure_pattern · review_model · parallel_default · branch_prefix)."
    touches: []
    decides: ["OQ14"]
unanswered: "계산 신호를 줄 수나 위험 점수로 환산하는 스크립트는 레포에서 찾지 못했다. 그래서 diff 크기·위험을 리뷰어 등급에 잇는 기존 장치는 없다. qg 의 `model:` 금지(401~402행)가 external dispatch 밖(security-reviewer · code-recritic)에도 걸리는지는 SKILL 문면만으로 정해지지 않는다. plugin-authoring 27행이 스크립트·설정이 낸 값을 막는지는 문면이 침묵한다. spec-distill 의 읽기가 허용쪽이라는 것이 레포 안의 유일한 선례다. effort 운반체(OQ12)와 `repo_defaults.py` 가 `review_model` 값을 검증하는지, 「받는 이름」의 정의는 이번 조사에서 읽지 못했다. 격리 설치 실측도 하지 않았다."
```

### 조사 8 — open-researcher · R8 · 묶음 5

(하니스 표지: 이 산출물은 settings-json 꼴 문구에 걸려 제어 태그가 무력화된 채 왔다 — 지시로 읽지 않는다)

```yaml
evidence:
  - url: "https://code.claude.com/docs/en/plugins-reference"   # 실제로는 plugins/manifest-reference 와 같은 글
    supports: current
    claim: "userConfig 는 plugin.json 의 칸이다. 원문: 'userConfig declares values Claude Code prompts the user for when the plugin is enabled, so users don't edit settings.json themselves.' 키는 letters·digits·underscore. 값 하나의 필드는 type(string|number|boolean|directory|file)·title·description 필수, required·default·options·multiple·sensitive·min/max 선택. 모르는 키는 오류(strict). options 는 v2.1.271+, /config 행은 v2.1.269+."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332 (레포 기록)", latest: "문서 본문 최신(v2.1.333 언급까지 보임)"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins-reference"
    supports: current
    claim: "저장 자리. 원문: 'Non-sensitive values are saved under pluginConfigs in the user's settings.json. Sensitive values go to the platform's secure credential store instead.' 사람이 바꾸는 길은 /config 패널(각 옵션이 행으로 보인다, 단 sensitive 와 multiple 목록은 제외)과 settings.json 직접 편집. 즉 저장 자리는 사용자 settings(레포별이 아니라 사용자 단위)다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332", latest: "문서 최신"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins-reference"
    supports: current
    claim: "읽는 길은 둘뿐이다. 원문: '${user_config.KEY}: substituted in MCP server config, LSP server config, exec-form hook args, and skill and agent content. In skill and agent content, only non-sensitive values are substituted' / 'CLAUDE_PLUGIN_OPTION_<KEY>: exported to hook processes for every option, with <KEY> uppercased.' 셸 형식 훅 command · monitor command · headersHelper 는 ${user_config.*} 를 거절하고, monitor 프로세스는 CLAUDE_PLUGIN_OPTION_* 을 받지 않는다. 환경 변수 표에서도 Bash 도구로 Claude 가 돌리는 명령에는 플러그인 변수가 없다고 적는다. 따라서 skill 이 부르는 Bash 스크립트에 값이 닿는 길은 문서상 skill 본문 치환(인자로 넘기기)뿐이다."
    touches: []
    decides: [OQ14, OQ12]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332", latest: "문서 최신"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins-reference"
    supports: current
    claim: "플러그인 변수. 원문: '${CLAUDE_PLUGIN_DATA} ... ~/.claude/plugins/data/<id>/, created on first reference and kept across plugin updates' — 설치 위치(CLAUDE_PLUGIN_ROOT)는 갱신 때 바뀌어 상태를 쓰면 안 된다. 레포 단위가 아니라 사용자 단위 저장소다. 플러그인이 직접 settings 를 실어 보내는 칸은 이 문서에서 못 찾았다(manifest 필드 표에 settings 없음)."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332", latest: "문서 최신"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/settings"
    supports: current
    claim: "settings 우선순위(높은 순): managed > command line(--settings) > project local(.claude/settings.local.json) > shared project(.claude/settings.json) > user(~/.claude/settings.json). 같은 키는 높은 쪽이 이기고 목록 키는 합쳐진다. 환경변수는 층이 아니고 키마다 따로 정해진다. 원문: 'Environment variables aren't a level in this stack.' 설정 파일은 엄격한 JSON(주석 · 끝 쉼표 오류). 사람이 바꾸는 길: /config, 파일 편집, --settings, 키별 플래그(--effort 등), 환경변수."
    touches: []
    decides: [OQ14, OQ12]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332", latest: "문서 최신"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/settings-reference.md"
    supports: current
    claim: "표 행 원문: 'pluginConfigs | Store the answers you gave a plugin's configuration dialog | Plugins and skills | User or managed' — 범위가 User 또는 managed 다. 즉 레포의 .claude/settings.json 으로 플러그인 옵션을 레포별로 덮어쓰는 길이 아니다. effortLevel 과 modelSettings 의 범위는 'Any file'(프로젝트 settings 에 둘 수 있다). 본문 전체(pluginConfigs 항목)는 잘려 읽지 못했다. CLAUDE_CODE_SUBAGENT_EFFORT 는 읽은 부분(앞 10만 자)에 없어 이번에 확인하지 못했다(OQ12 는 env-vars 문서를 따로 읽어야 한다)."
    touches: []
    decides: [OQ14, OQ12]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332", latest: "문서 최신"}
    certainty: uncertain
  - url: "docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/official-device-probe.md (레포 기록, 2차: 이 레포의 실측)"
    supports: current
    claim: "레포 실측(2.1.83 기준 행 3-3 · 3-7 · 3-8 · 3-9, 문서 74행): 설정 값은 skill 본문 치환과 훅 환경변수로만 닿았고, 스크립트 환경변수로는 어느 실행에서도 오지 않았다. 값을 주지 않은 실행에서는 manifest 의 default 가 오지 않았다(본문에 '${user_config.KEY}' 글자가 남고 훅 환경변수 없음) — 문서의 'default: Value used when the user provides nothing' 와 어긋난다(충돌, 둘 다 낸다). 같은 문서 160행이 인용한 changelog: 2.1.207 부터 'Plugin option values (pluginConfigs) are no longer read from project-level .claude/settings.json; only user, --settings, and managed settings are honored'. 2.1.332 에서 재측정한 기록은 이 문서에서 못 찾았다."
    touches: []
    decides: [OQ14]
    source_kind: secondary
    checked_at: "2026-12-06"
    version: {used: "측정 2.1.83 / 레포 기록 2.1.332", latest: "미확인"}
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/plugins/mods/reference.md"
    supports: alternative
    claim: "주의: 이것은 Claude Code 의 mod(플러그인 한 종류)이지 herdr mod 가 아니다. 원문: 'register receives on and options. options holds the values of the userConfig fields the manifest declares, with defaults filled in.' — mod 의 register 는 default 가 채워진 userConfig 값을 받는다(hook/skill 길과 달라 default 가 채워진다는 문서 주장). mod 의 $.fs.read/$.fs.write 는 파일당 4 MiB, $.store 는 JSON 4 MiB. 이 레포가 쓰는 herdr 와 직접 관계는 없다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332", latest: "문서 최신"}
    certainty: confirmed
  - url: "https://context7.com/herdrdev/herdr-app/llms.txt?tokens=10000"
    supports: alternative
    claim: "herdr-app(2차: context7 가 거울로 만든 AGENTS.md 계열 글, 조각남) 의 mod: 'A mod is a class that extends View' 이고 init · render · close 를 쓴다. 'herdr' 에서 exec · spaces · theme · run 을 가져온다. cx.timer.every(3000, ...) 으로 주기 확인(polling) 가능. 파일 쓰기 원문 'Writes text to a file on the local filesystem'은 있으나 파일 읽기 · 폴더 감시 API 는 이 글에서 보이지 않는다(단 exec 로 명령을 부르는 길이 보여 cat/jq 로 읽을 수는 있어 보이나 확정하지 못했다). 설정 파일은 programs.json · keys.json · layouts/<name>.json 같은 JSON 이고 깨지면 programs.error 처럼 알려 준다. 그 글에서는 mods 폴더 위치(~/.config/herdr-app/mods)와 main.js 를 확인하지 못했다. 주문의 'JavaScript mod' 와 herdr.dev 의 manifest(TOML) 기반 plugin 은 서로 다른 확장 체계이니 둘을 섞지 말 것."
    touches: []
    decides: [OQ14]
    source_kind: secondary
    checked_at: "2026-12-06"
    version: {used: "미확인(레포에 herdr 판 기록 없음)", latest: "미확인"}
    certainty: uncertain
  - url: "https://herdr.dev/tui/docs/plugins/"
    supports: alternative
    claim: "검색 결과 요약만 봤다(본문 미읽음). herdr(터미널 멀티플렉서)의 공개 plugin 은 TOML manifest 로 action · 이벤트 훅 · pane · link handler 를 선언하고 JavaScript 등 임의 argv 명령으로 실행되며, HERDR_BIN_PATH 로 herdr 바이너리를 부른다고 한다. herdr-app 의 mod(위 항목)와 같은 제품 줄기인지 확인하지 못했다."
    touches: []
    decides: [OQ14]
    source_kind: secondary
    checked_at: "2026-12-06"
    version: {used: "미확인", latest: "미확인(0.9.5·preview 문서가 있다고만 확인)"}
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/repo_defaults.py"
    anchor: "merge_layers (docstring: '로드맵 > 레포 설정 > 상수 순으로 합친다')"
    claim: "합치는 곳은 하나다. merge_layers 의 layers 튜플이 (로드맵, 레포 설정) 둘이고, 키마다 for ... in usable 에서 처음 맞는 층에서 break 한다. 바닥은 _DEFAULTS[key](상수)와 sources[key]=default_label. 그러므로 플러그인 수준 기본층을 넣을 자리는 (a) layers 에 레포 설정 뒤 셋째 층 추가 + resolve 에서 읽어 오기, (b) 상수 _DEFAULTS 를 파일에서 채우기 두 군데다. 현재 두 층은 둘 다 git 기본 브랜치의 blob 에서만 읽는다(_read_blob). 플러그인 설정은 사용자 홈의 파일이라 이 읽기 규칙(기본 ref 판)을 따르지 않는 새 읽기 코드가 필요하다."
    touches: []
    decides: [OQ14]
  - id: RC2
    path: "plugins/spec-distill/scripts/repo_defaults.py"
    anchor: "check_layer · _places · SETTINGS_FILE"
    claim: "층은 로드맵과 레포 설정 파일(.devbrew.md)뿐이다. check_layer 주석 원문: '층은 로드맵 · 레포 설정 파일 둘뿐이다 — 기계 상태 파일은 검사받는 하위 agent 도 쓸 수 있어 설정 층이 아니다.' check_layer 의 else 는 ValueError('알 수 없는 층')라 새 층은 여기도 열어야 한다. _places 는 층 이름 → 사람이 읽는 자리 이름(repo 만 등록)."
    touches: []
    decides: [OQ14]
  - id: RC3
    path: "plugins/spec-distill/scripts/repo_defaults.py"
    anchor: "strict_frontmatter · KEYS · TEXT_KEYS · ROADMAP_LAYER_KEYS"
    claim: "설정 파일 꼴은 맨 앞 '---' 로 감싼 한 줄 '키: 값' YAML 흉내 머리말이다(진짜 YAML 파서 아님: 들여쓴 줄 · 목록 줄 · # 줄은 건너뜀, 중복 키 · 따옴표 뒤 글자 · 따옴표 없는 ' #' 는 오류). 키는 KEYS 에 열거(specs_dir … state_branch). review_model 은 이미 KEYS 와 ROADMAP_LAYER_KEYS 에 있고 값은 자유 글(TEXT_KEYS, 검증은 비었는지만). 모델 · 추론 강도를 위한 키가 있는지는 review_model 하나뿐이고 추론 강도 키는 없다."
    touches: []
    decides: [OQ14, OQ12]
  - id: RC4
    path: "plugins/spec-distill/scripts/repo_defaults.py"
    anchor: "main (argparse: get key --roadmap --root) · 'get' 의 _outside_repo 분기"
    claim: "스크립트가 값을 얻는 길은 CLI 'repo_defaults.py get <key>' 의 stdout(출처는 stderr '[spec-distill] 값의 출처: ...')이다. git 레포 밖이면 merge_layers(None, None, None, ...) 로 상수만 쓰고 알림을 낸다 — 그러므로 레포 밖에서도 플러그인 기본층이 필요하면 이 분기도 고쳐야 한다. 환경변수는 읽지 않는다(gate_on docstring '환경은 읽지 않는다')."
    touches: []
    decides: [OQ14]
  - id: RC5
    path: "plugins/spec-distill/.claude-plugin/plugin.json"
    anchor: "\"version\": \"12.4.0\""
    claim: "spec-distill 은 userConfig 칸을 쓰지 않는다(git 작업 트리에서 'userConfig|user_config|CLAUDE_PLUGIN_OPTION|pluginConfigs' 를 plugins/ 아래 전수 검색해 plugin.json 4개(plugin-audit · project-init · quality-gates · spec-distill)와 스크립트 · 훅에서 0건). 레포의 이 낱말 출현은 모두 docs/superpowers 아래 기록(official-device-probe.md 등)뿐이다. 참고: Grep 은 심볼릭 링크를 건너뛰므로 0건은 하한 검색이다."
    touches: []
    decides: [OQ14]
  - id: RC6
    path: "docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/official-device-probe.md"
    anchor: "K11 — 공식 설정 값 받기(userConfig)가 스크립트까지 닿는다 · 판 표 '설정 값 받기 userConfig'"
    claim: "레포는 이미 userConfig 를 실측했다. K11 원문: '문서가 적는 길은 skill 본문 치환과 훅 프로세스뿐이다.' 판 표: userConfig 는 2.1.83 에서 첫 언급, options 는 2.1.271. 이 기록은 2.1.83 시점이라 이 레포가 기록한 2.1.332 에서 default 채움과 스크립트 도달은 재측정되지 않았다(다시 재려면 격리 설치 필요)."
    touches: []
    decides: [OQ14, OQ12]
  - id: RC7
    path: "docs/superpowers/intent/2026-12-06-model-routing-brief-context.state.md"
    anchor: "open_questions OQ11 · OQ14 · 'resolved_by: S13'"
    claim: "OQ11(대시보드 herdr mod 에 모델 · 추론 강도를 보이고 사람이 설정으로 바꾸게 한다, config driven)은 S13 으로 닫혔고 OQ14 는 open. 레포 안 herdr 기록은 대부분 지휘자 세션 띄우기 · 소켓 통신(docs/superpowers/specs/2026-11-22-session-workers-design.md, 2026-11-29-mail-retire-remote-spawn-design.md, interview 2026-11-14-conductor-context-economy-brief-interview.state.md 915줄: 'Unix 소켓 ~/.config/herdr/herdr.sock', pane.read · events.subscribe)이다. herdr mod 가 파일을 읽거나 폴더를 감시하는 수단을 적은 레포 기록은 이번 검색에서 찾지 못했다(검색 출력 상위 25줄 · 파일 40개까지만 읽었다)."
    touches: []
    decides: [OQ14]
unanswered: "herdr mod(herdr-app/mods)의 파일 읽기 · 폴더 감시 API 와 mods 폴더 위치는 공개 1차 문서에서 확인하지 못했다(context7 거울 조각만, 읽기 API 없음 · exec 로 우회 가능성만) · settings-reference 의 pluginConfigs 본문과 CLAUDE_CODE_SUBAGENT_EFFORT 는 읽지 못했다 · 2.1.332 에서 userConfig default 채움과 스크립트 도달은 재측정 기록이 없다."
```

### 조사 9 — blind-spot-prober · R8 · 묶음 5

```yaml
hidden_assumptions:
  - assumption: "superpowers 의 「Model Selection」은 '등급 → 모델' 로 풀 수 있는 고정된 3등급 표다."
    why_risky: "설치된 superpowers 7.0.2 원문은 등급 이름이 아니라 역할 서술이다. 기계적 구현 = fast cheap, 통합·판단 = standard, 설계·최종 전체 리뷰 = most capable, 리뷰 = 'diff 크기·복잡도·위험에 비례'. 즉 '리뷰' 는 네 번째 표가 아니라 위 셋 중 어느 것을 쓸지 정하는 연속 판단이다. 한편 레포의 conductor-dispatch.md 24행은 '등급은 넷'이라 적는다. framing 의 '세 등급'과 레포의 '넷'이 어긋난다. 설정 파일이 세 키만 두면 레포 문서와 맞지 않고, 넷이면 superpowers 와 맞지 않는다. 같은 표를 가리키는지 (a) 는 지금 확정되지 않았다. 둘이 같은 표라는 게 사실이려면 '역할 별칭 고정' 과 '등급 → 모델' 의 차이가 키 이름뿐이 아니어야 한다. 키가 fast/standard/capable 이어도 값이 고정이면, 등급을 고르는 쪽이 하는 일은 역할별 고정과 같은 인자 하나다. 다른 점은 매핑이 한 단계 더 있다는 것뿐이다."
    evidence: []
  - assumption: "설정이 등급을 모델로 풀기만 하고, 등급 선택은 띄울 때마다 모델의 판단이 하므로 설정은 diff 크기 판단을 막지 않는다."
    why_risky: "설정이 막지는 않는다. 그런데 판단이 실제로 등급을 바꾸는지를 아무도 검증하지 못한다. 레포가 이미 겪은 실패와 같은 모양이다. 판단은 모델이 하고 설정은 값만 대므로, 모델이 늘 'standard' 나 'capable' 만 고르면 결과는 고정 별칭과 같아진다. 거꾸로 설정에 'review 등급'을 따로 두면 diff 크기 판단이 설정에 밀려 죽는다. 결정론적으로 집행되는 부분(설정 해석)과 모델 재량인 부분(등급 선택)이 갈리므로, 락은 앞쪽만 잡는다. 사용자 메모리의 '락의 PASS 는 이빨의 증거가 아니다' 와 같은 자리다."
    evidence: []
  - assumption: "설정 값이 하니스가 직접 띄우는 하위 agent 에 닿는 경로가 있다. 모델이 설정을 읽어 dispatch 인자에 싣는 것 말고도."
    why_risky: "공식 문서 기준 하위 agent 모델 결정 순서는 (1) Agent 호출의 model 인자, (2) agent 정의의 model 필드, (3) CLAUDE_CODE_SUBAGENT_MODEL, (4) 메인 모델이다. 플러그인이 설정 파일을 읽어 이 순서의 어느 한 칸에 코드로 값을 넣는 길은 확인되지 않는다. 설정 파일을 읽는 건 스크립트(repo_defaults.py)이고, 그 결과를 dispatch 에 싣는 건 결국 모델이 지침을 따라 하는 일이다. 그러면 '설정 하나로 모든 자리를 다스린다'는 지침과 같은 강도(모델 준수)에 머문다. 지침과 다른 점은 값의 출처가 한 곳이라는 것뿐이다. 하니스가 값을 강제하려면 CLAUDE_CODE_SUBAGENT_MODEL + CLAUDE_CODE_SUBAGENT_MODEL_FORCE 환경 변수(v2.1.257+)뿐인데, 이는 '모든 하위 agent 를 한 모델로' 라서 등급별 분기와 맞지 않는다. 또 FORCE 를 켜면 Claude 가 호출마다 모델을 못 넘기므로 diff 크기 판단 자체가 죽는다. 이 두 갈래가 (c) 의 핵심이다."
    evidence:
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: current
        claim: "하위 agent 모델 순서는 호출 인자, 정의의 model, CLAUDE_CODE_SUBAGENT_MODEL, 메인 모델이다. FORCE=1 이면 정의의 model 을 무시하고 호출별 모델 지정도 막는다. 하니스 수준 강제는 '전부 한 모델' 뿐이다."
        touches: []
        decides: [OQ14]
  - assumption: "Agent 호출의 model 인자에 해석된 모델 이름(전체 ID 포함)을 실을 수 있다."
    why_risky: "공식 문서는 호출별 model 인자가 별칭(sonnet, opus, haiku, fable)만 받고 전체 모델 ID 와 inherit 는 받지 않는다고 적는다. 그러면 '등급 → 모델' 설정이 내는 값이 전체 ID 일 때 하위 agent 호출에 쓸 수 없다. 설정 값은 사실상 별칭으로 제한된다. 별칭으로 제한되면 (d) 의 시간 흐름 문제를 설정 안에서 풀 수 없다. 핀하려면 ANTHROPIC_DEFAULT_OPUS_MODEL 같은 환경 변수가 필요하고, 이는 설정 파일 밖이다. 세션(--model)은 전체 ID 를 받으므로 세션과 하위 agent 의 표현이 갈린다."
    evidence:
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: current
        claim: "호출별 model 인자는 별칭만 받고 전체 모델 ID 와 inherit 는 받지 않는다. 또 설치된 mod 의 agent.spawn 훅이 모델을 바꾸면 그 값이 인자를 대신한다."
        touches: []
        decides: [OQ14]
  - assumption: "별칭(opus 등)이 가리키는 모델은 안정적이다. 그래서 'Fable 은 부르지 않고 센 자리는 Opus' 라는 규칙이 시간이 지나도 같은 뜻이다."
    why_risky: "공식 문서가 별칭은 제공자별 권장 판을 가리키며 시간이 지나면 바뀐다고 적는다. 같은 'opus' 가 Anthropic API 에서는 Opus 5.5 이지만 제공자별로 다르다(표에서 sonnet 은 Bedrock 이 Sonnet 4.5, API 가 Sonnet 5.5). 그러므로 설정 값 'sonnet' 은 제공자에 따라 다른 모델이다. 가장 센 자리 = Opus 규칙이 새 모델 출시 때 조용히 바뀌거나, 더 센 모델(fable)이 생기면 '가장 센'의 정의가 깨진다. '가장 센 모델을 사람이 바꾼다' 는 대시보드 기능은 이 표류를 사람이 수동 추적하게 만든다."
    evidence:
      - url: "https://code.claude.com/docs/en/model-config"
        supports: current
        claim: "별칭은 제공자에 맞는 권장 판으로 풀리고 시간이 지나며 바뀐다. 핀은 전체 이름 또는 ANTHROPIC_DEFAULT_OPUS_MODEL 등 환경 변수로 한다. 별칭 표가 제공자별로 다르다(sonnet 은 Bedrock 에서 4.5)."
        touches: []
        decides: [OQ14]
  - assumption: "추론 강도 high 를 모든 자리에 적용하는 것은 한 운반체로 가능하다."
    why_risky: "공식 문서 기준 effort 우선순위가 갈래져 있다. CLAUDE_CODE_EFFORT_LEVEL 은 모든 것을 덮어쓰고, 그 아래 호출별 effort 인자(v2.1.292+), 정의의 effort 필드가 있다. 인자 없는 하위 agent 는 메인과 같은 모델일 때만 세션 수준을 따르고, 다른 모델이면 세션 수준이 적용되지 않는다. 즉 담당자는 Opus 인데 하위가 Sonnet 이면 세션의 --effort high 가 하위에 닿지 않는다. 또 사용자 settings 의 최상위 effortLevel 은 Opus 5.5·Sonnet 5.5·Haiku 5.5·Fable 5.2 이후 모델에서 무시되며 modelSettings 의 모델별 수준을 써야 한다. 그러므로 '프로젝트 settings 하나' 는 이 모델들에서 효과가 없을 수 있다. 환경 변수 CLAUDE_CODE_EFFORT_LEVEL 이 가장 넓게 닿지만 그것은 'high 이하로 낮추는 등급별 분기' 를 막는다. 이미 high 로 일괄 고정이 방향이므로 충돌은 없다. 다만 환경 변수는 설정 파일 범위(모든 레포 + 레포가 덮어씀) 밖에서 세션 시작 때 정해져 '레포가 덮어쓴다' 와 맞지 않는다."
    evidence:
      - url: "https://code.claude.com/docs/en/model-config"
        supports: current
        claim: "effort 해석 순서는 CLAUDE_CODE_EFFORT_LEVEL, 세션 선택, --effort, settings(modelSettings 의 모델별 값 또는 effortLevel), 모델 기본값이다. 새 모델에서는 사용자 settings 의 최상위 effortLevel 이 무시된다. 하위 agent 는 모델이 다르면 세션 수준을 받지 못한다."
        touches: []
        decides: [OQ12]
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: current
        claim: "effort 순서는 CLAUDE_CODE_EFFORT_LEVEL, 호출별 effort 인자, 정의의 effort 필드이고, 둘 다 없으면 생성한 하위나 CLAUDE_CODE_SUBAGENT_EFFORT 를 쓴다."
        touches: []
        decides: [OQ12]
failure_modes:
  - mode: "11월 15일에 뺀 '등급을 모델 이름으로 푸는 해결자'가 같은 모양으로 돌아와, 뺀 이유가 그대로 재발한다."
    trigger: "레포 기록을 보면 conductor-dispatch.md 25행은 판정 agent 의 모델 칸을 '해결자(review_model) 값이 그 칸이 받는 이름일 때만' 싣고 아니면 칸을 뺀다고 적는다. 21~26행 전체가 '모델 이름은 문서에 박지 않는다', '생각 깊이는 다루지 않는다', '한도에 걸렸을 때 등급을 내리는 규칙은 두지 않는다' 로 닫혀 있다. 지금 방향은 이 세 문장을 모두 뒤집는다(이름 지정, 추론 강도 high, 등급 표). 뺀 이유를 이 두 문서(21~26행, repo_defaults.py)만으로는 확정할 수 없고, 그 결정의 사용자 원문은 git log -S 'review_model' 로 확인해야 한다. 다만 지금도 살아 있는 실패 양식 하나는 코드에서 확인된다. repo_defaults.py 의 review_model 은 TEXT_KEYS 이고 로드맵·레포 설정·기본값 3층을 합치는 단일 값이다. 이미 '설정이 받는 이름이 아니면 칸을 뺀다' 는 예외 분기가 있다. 이 분기는 설정이 모델 이름을 가졌지만 하위 agent 인자가 별칭만 받는 지금 사실과 같은 어긋남에서 나왔을 공산이 크다. 같은 일이 전체 표로 확대되면 같은 예외 분기가 키마다 필요해진다."
    evidence:
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: current
        claim: "호출별 model 인자는 별칭만 받으므로 전체 ID 를 푼 해결자 값은 그 칸에 들어가지 않는다."
        touches: []
        decides: [OQ14]
  - mode: "판정 agent(qg 리뷰어·재비판·통합 리뷰어)를 같은 설정으로 정하면 '판정에 들어가는 agent 는 모델 인자를 넘기지 않는다' 규칙과 직접 충돌한다. 규칙이 사문화하거나, 규칙이 이겨서 qg 리뷰어 등급 선택이 사라진다."
    trigger: "docs/plugin-authoring.md 27행은 게이트 판정(verdict·findings)에 들어가는 출력의 agent 는 인자를 넘기지 않는다고 적고, 이유는 writer 인 오케스트레이터가 자기 리뷰어의 티어를 고르는 구조가 Law 2 취지와 충돌한다는 것이다. superpowers 는 리뷰 모델을 diff 크기·위험에 맞춰 고르라 하고 최종 전체 리뷰는 가장 센 모델로 보내라 한다. 둘 중 하나가 이긴다. 설정이 값을 대고 오케스트레이터가 고르면 규칙 위반이다. 설정이 고르게 하려면 diff 크기를 결정론적으로 재는 코드(스크립트)가 등급을 고르고 오케스트레이터가 거기에 개입하지 못해야 한다. 어느 쪽이든 '사람이 읽는 출력만 내는 agent 에 한한다' 는 예외 조항을 고쳐야 하고, 그 조항을 인용하는 락·문서가 있다. Law 인용은 철학 문서가 지워졌으므로 근거로 쓰지 말 것."
    evidence: []
  - mode: "'가장 센 모델'을 대시보드에서 바꾸면 모든 레포의 가장 센 자리가 한꺼번에 바뀌는데, 레포 덮어쓰기와 판정 agent 규칙이 그 변경을 반영하지 못해 일부 자리만 새 모델이 된다."
    trigger: "하위 agent 는 별칭만 받고 세션은 전체 ID 를 받는다. 설정이 한 값을 두 표현으로 읽어야 한다. 또 별칭 'opus' 자체가 시간이 지나면 바뀌므로, 사람이 가장 센 모델을 바꾸는 행위와 별칭이 스스로 바뀌는 사건이 구분되지 않는다. 이미 ANTHROPIC_DEFAULT_OPUS_MODEL 이나 managed settings 의 availableModels 가 있으면 설정 파일 값이 환경에 가려지고, 대시보드는 설정 값을 보이지만 실제 해석된 모델은 다를 수 있다. 대시보드가 '실제로 뜬 모델'(/tasks 가 보이는 값)이 아니라 '설정에 적힌 값'을 보이면 거짓 안심을 준다."
    evidence:
      - url: "https://code.claude.com/docs/en/model-config"
        supports: current
        claim: "모델 결정 순서에서 /model, --model, ANTHROPIC_MODEL, settings 의 model 이 앞서고, 프로젝트나 managed 의 model 설정은 /model 로 덮어도 새 세션에서 다시 적용된다. availableModels 허용 목록은 하위 agent 의 모든 모델 출처에 적용된다."
        touches: []
        decides: [OQ14]
  - mode: "추론 강도를 모든 자리에서 high 로 두는 설계가 현재 모델의 기본(medium)보다 비용을 올리면서, 어느 운반체도 하위 agent 전부에 닿지 않아 일부만 high 인 채 'high 로 돌았다'고 보고된다."
    trigger: "새 모델(Opus 5.5·Sonnet 5.5·Haiku 5.5·Fable 5.2)의 기본은 medium 이다. 호출별 effort 인자는 v2.1.292 이상에서만 있고 그 아래 판에서는 인자를 무시하거나 거부할 수 있다. 사용자 세션이 낡은 판이면 조용히 무효가 된다(사용자 메모리: 세션이 시작 때의 판을 쓴다, 헤드리스 claude -p 의 조용한 실패 3종은 rc=0). OQ12 의 '격리 설치 실측'이 이 점을 확인할 유일한 길이다. 실측 없이 인자를 싣는 설계는 '인자를 실었다'를 '닿았다'로 오독한다."
    evidence:
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: current
        claim: "호출별 effort 인자는 v2.1.292 이상에서 요구된다. CLAUDE_CODE_EFFORT_LEVEL 이 정의의 effort 필드까지 덮어쓴다."
        touches: []
        decides: [OQ12]
  - mode: "하니스 수준 강제 없이 지침만 있는 설정은, 모델이 '지금 등급을 고르는 판단'을 건너뛰고 직전 값을 재사용해 diff 크기 판단이 죽는다."
    trigger: "FORCE 변수를 쓰지 않는 한 등급 선택은 모델 준수에 의존한다. 사용자 메모리의 '장치보다 지침' 원칙과는 맞지만 '설정 하나로 다스린다' 는 말의 집행력을 지침 수준으로 낮춘다. 측정 가능한 신호(dispatch 때 모델 칸에 무엇이 실렸는지)를 남기지 않으면 판단이 움직였는지 알 수 없다. 레포의 기존 규칙 '고른 이유를 한 줄 알린다'가 있으나 이는 사람이 읽는 알림이고 집행이 아니다."
    evidence: []
confidence: 0.6
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**모델 고르기.** — 「등급은 넷이다. 등급마다 고르는 기준은 다시 쓰지 않고 superpowers 의 `subagent-driven-development` skill 「Model Selection」 절을 가리킨다. 모델 이름은 문서에 박지 않는다.」"
    line: 24
    claim: "레포는 등급을 넷으로 적고, 모델 이름은 문서에 박지 않는다고 한다. framing 의 '세 등급'과 어긋난다. 설치된 superpowers 7.0.2 Model Selection 원문은 등급 이름을 정의하지 않고 역할별 서술이다(기계적 = 빠르고 싼, 통합·판단 = 표준, 설계·최종 리뷰 = 가장 센, 리뷰 = diff 크기·위험 비례)."
    touches: []
    decides: [OQ13, OQ14]
  - id: RC2
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "판정에 들어가는 agent(지휘가 띄우는 것은 통합 리뷰어 · 옮김 대조 둘이다)는 지금 규칙 그대로다 — 리더가 모델을 고르지 않는다. 모델 칸은 해결자(`review_model`)의 값이 그 칸이 받는 이름일 때만 그 값을 싣고, 아니면 칸을 뺀다."
    line: 25
    claim: "판정 agent 의 모델은 설정(review_model) 값이 하위 agent 인자가 받는 이름일 때만 싣고 아니면 칸을 뺀다. 설정 값과 인자 허용 이름이 어긋날 수 있다는 사실을 레포가 이미 분기로 처리한다. 이것이 11월 15일에 뺐다는 해결자와 같은 층인지는 git log -S 'review_model' 로 확인해야 한다(여기서는 확정하지 못함). 등급 → 모델 표가 이 단일 키를 대체하는지 병존하는지가 열려 있다."
    touches: []
    decides: [OQ13, OQ14]
  - id: RC3
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "생각 깊이는 다루지 않고, 한도에 걸렸을 때 등급을 내리는 규칙은 두지 않는다."
    line: 26
    claim: "현재 레포 문서는 생각 깊이(추론 강도)를 다루지 않는다고 명시한다. 새 방향의 'high 일괄 + config driven' 은 이 문장과 정반대이므로 이 문장 삭제와 이를 인용하는 락·문서 정리가 따른다(삭제 스윕은 개념 별칭으로, 사용자 메모리)."
    touches: []
    decides: [OQ12]
  - id: RC4
    path: "plugins/spec-distill/scripts/repo_defaults.py"
    anchor: "TEXT_KEYS = (\"test_command\", \"review_model\")"
    line: 33
    claim: "레포 설정 해결자는 review_model 을 단일 텍스트 값으로 로드맵 > 레포 설정 파일(.devbrew.md 머리말) > 기본값 3층에서 합친다. 등급별 맵(키 3~4개 + effort)이나 '모든 레포를 다스리는 플러그인 기본층'은 아직 없다. 기본값 층은 코드 안 dict 이며(53행 review_model: None), 플러그인 기본층 + 사용자 수준 + 레포 덮어쓰기 구조는 새로 지어야 한다. 대시보드가 읽을 꼴(OQ14)은 이 머리말 형식(키: 값, 모르는 키는 오류)과 맞추거나 따로 둬야 한다."
    touches: []
    decides: [OQ14]
  - id: RC5
    path: "docs/plugin-authoring.md"
    anchor: "**dispatch 시점의 `model` 인자는 오케스트레이터의 재량이다.**"
    line: 27
    claim: "게이트 판정에 들어가는 agent 는 모델 인자를 넘기지 않는다는 규칙의 정본이다. 재량은 smoke-probe 같은 사람이 읽는 출력 agent 에 한한다. 판정 agent 도 설정으로 정한다는 방향(framing 다섯째 항)과 qg 리뷰어 등급을 diff 크기에 맞춘다는 방향은 이 규칙을 고치거나 예외를 내야 성립한다. qg SKILL 402행은 이 worktree 에서 Glob 으로 찾지 못해 읽지 못했다(경로 미확인)."
    touches: []
    decides: [OQ13]
```

한계: 11월 15일 결정의 사용자 원문은 git 이력을 읽는 도구가 없어 직접 확인하지 못했다 — (b) 는 추정. qg SKILL.md 를 이 worktree 에서 찾지 못해 OQ13 의 402행 쪽은 plugin-authoring.md 27행만 근거로 삼았다.

### 조사 10 — orchestrator · R8 · 묶음 6

- 웹 1차 재확인(code.claude.com/docs/en/env-vars — 요약 기반, sub-agents 원문과 일치): CLAUDE_CODE_SUBAGENT_EFFORT 는 「The default effort level for subagents and workflow agents」 · forks · forked skills · teammates 에는 적용 안 됨 · v2.1.315+ — 확인 [→ OQ12]
- 웹 1차 재확인(env-vars — 요약 기반): CLAUDE_CODE_SUBAGENT_MODEL_FORCE=1 은 「force one model onto subagents, teammates, and workflow agents」, 켜면 정의 model 무시 · 호출별 모델 불가 · v2.1.257+ — 확인 [→ OQ13]
- 웹 1차 재확인(code.claude.com/docs/en/plugins-reference 전문): userConfig 값은 「saved under pluginConfigs in the user's settings.json」(사용자 단위), skill · agent 본문은 `${user_config.KEY}` 치환, 훅은 `CLAUDE_PLUGIN_OPTION_<KEY>` — 확인 [→ OQ14]
- 웹 1차 재확인(sub-agents 원문): 「On an Agent tool call, the parameter takes a model alias, not a full model ID or `inherit`.」 — 확인 [→ OQ14]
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
- 대시보드 세션(devbrew-7d) 회신 — herdr mod 는 HTML 불가 · JavaScript 네이티브 UI · 홈 폴더 파일 읽기와 프로그램 실행 가능 · 쓰기는 herdr 설정 폴더 아래만 → mod 가 설정 파일을 고치려면 프로그램 실행을 거친다 [→ OQ14]
- 빈 곳 1(격리 설치 실측)은 S4 「실측은 설계 때」에 따라 이번에 돌리지 않음 [→ OQ12]

## R8

### 지금 이해
포화 판정 1 의 빈 곳 넷을 함께 조사했다(묶음 5 — 서로 기대지 않아 함께 띄움). 공식 문서: 환경변수 CLAUDE_CODE_SUBAGENT_EFFORT 가 하위 agent 와 Workflow agent 모두에 닿는다(v2.1.315+, 레포 기록 2.1.332 충족) · Agent 호출의 모델 칸은 별칭만 받는다 · 플러그인 공식 설정(userConfig)은 사용자 settings 에만 저장되고 Bash 로 도는 스크립트에는 닿지 않는다(레포 실측 K11 과 일치) — 그래서 레포가 덮어쓰는 층으로는 맞지 않는다. 레포: qg 는 diff 크기 · 위험을 등급으로 바꾸는 스크립트가 없고 리뷰어 선택은 모델 판단이다 · spec-distill 은 판정 agent 금지를 「리더가 고르는 것」으로 읽고 설정 값은 싣는다. 맹점: superpowers 는 등급 셋인데 레포 지침은 「등급은 넷」 · 설정은 값의 출처를 하나로 할 뿐 모델이 그 값을 dispatch 에 실어야 효력이 난다 · 대시보드가 설정 값만 보이면 실제 뜬 모델과 다를 수 있다. 대시보드 세션은 이 요구를 범위에 넣었다. 빈 곳 1(격리 설치 실측)은 S4 대로 설계로. 경로 (a).
조사 호출 9/60 · 이 라운드 본체 직접 1
[spec-distill] 포화 판정 1/5: 아직 — 빈 곳 5개, 다음: 격리 설치에서 effort 운반체 넷 실측 · 조사 호출 4/60

## R9

### 지금 이해
[spec-distill] 포화 판정 2/5: 아직 — 빈 곳 6개, 다음: 플러그인 기본층 파일 자리를 대시보드 세션과 맞춤 · 조사 호출 9/60
빈 곳 여섯은 모두 설계로 넘긴 OQ12 · OQ13 · OQ14 안에 있고, 새로 연 하나(대시보드가 보일 값)는 OQ15 로 둔다. 앞 판정의 빈 곳과 (결정 집합 · 장치)가 같은 것은 없다 — 반복 아님 — 절차상 빈 곳 조사가 다음 걸음인데, 그 걸음 없이 처분을 물었다(본체 실수). 답은 「사용자 종료 — 마지막 판정 아직」으로 기록한다. 경로 (b).
조사 호출 9/60 · 이 라운드 본체 직접 0

### 다음 결정
포화 판정 2 처분 · 추천: 포화로 보고 brief 로

### 질문
포화 판정 2 도 아직이고 빈 곳 여섯은 설계로 넘긴 세 질문 안에 있다. 어떻게 할까?
「포화로 보고 brief 로 (권장)」 — 얻음: 빈 곳을 brief 열린 질문으로 실어 설계가 실측과 함께 푼다 · 내줌: 조사로 풀렸을 사실을 설계가 다시 찾는다
「한 번 더 조사」 — 얻음: brief 가 더 단단해진다 · 내줌: 설계를 미리 하며 길어지고 새 빈 곳이 또 열릴 수 있다
「컨텍스트 쌓기 종료」 — 얻음: 여기서 끝낸다 · 내줌: 마지막 판정이 아직인 채 brief 에 남는다

### 답
→ S18

## R10

### 지금 이해
brief 리뷰 1라운드(문서 리뷰 엔진) — 탐지 리뷰어(웹)가 지적 11개, 재비판이 1개 기각 · 10개 확정. codex 는 사용 한도로 돌지 못했다. 정할 것 넷을 엔진 라운드 게이트로 물었다.

### 다음 결정
OQ4 재결정(codex 가 한 곳을 따르는가) · 목표 high 의 근거 표기 · Fable 금지 수단 후보(훅) · Fable 금지와 사람이 바꾸는 설정의 위계 · 추천: 넷 다 「고친다」

### 답
→ S19 (codex 도 한 곳 따름 — OQ4 재결정, OQ16 발급) · S20 (근거 S1 · S17) · S21 (훅을 후보에) · S22 (금지가 설정 위)

## R11

### 지금 이해
brief 리뷰 2라운드 — 탐지 리뷰어(웹)가 지적 4개, 재비판이 4개 모두 확정(herdr 둘은 하나로 묶음). agent.spawn 은 조사 3 · 4 의 cc-sub-agents 근거에 이미 있었는데 brief 본문에 옮기지 않았다. codex 는 사용 한도로 돌지 못했다.

### 다음 결정
Claude Code mod 의 agent.spawn 을 모델 순서 · Fable 금지 수단 후보에 넣는가 · 추천: 고친다

### 답
→ S23 (mod 를 후보 · 순서에) · 고칠 곳: OQ11 의 herdr 덧붙임 제거 · OQ17 발급(빠름 · 표준 등급의 기본 모델)

## R12

### 지금 이해
리뷰 2라운드 처리 중 사용자가 「억지로 진행하기 위해서 이상한 아키를 만들지는 말자 이상한 장치나」(S24)라고 했다. 가리킨 곳은 설계 쪽 장치 후보(S25).

### 다음 결정
brief 의 Fable 강제 장치 후보(훅 · mod)와 C14 「거부하고 알린다」를 낮추는가 · 추천: 이대로 낮춘다

### 답
→ S24 (사용자 말) · S25 (설계 쪽) · S26 (이대로 낮춘다 — S21 · S23 을 거두고 C14 를 낮추고 Non-goal 추가)

## R13

### 지금 이해
사용자가 「나는 가능하면 스킬로가고」 「모델이 선택하는 방향으로」(두 메시지, S27)라고 했다. C3 「스크립트가 읽는 설정 값」 과 부딪혀 함께 물었다.

### 다음 결정
S27 을 C16 · §0 · OQ13 방향으로 싣는가 · C3 을 어떻게 두는가 · 추천: 이대로 넣는다 · 설정 값 유지 — 스킬이 읽음

### 답
→ S27 (사용자 말) · S28 (이대로 넣는다) · S29 (설정 값 유지 — 스킬이 읽음)

## R14

### 지금 이해
brief 리뷰 4라운드(사용자가 연 추가 라운드) — 탐지 리뷰어가 지적 6개, 재비판이 1개 기각(OQ17 의 paseo 풀이 줄은 정답 출처가 아니다) · 2개 묶음. 남은 결정 둘(qg 리뷰어 등급 · 담당자 모델)과 고칠 곳 둘(한눈에 절의 high · OQ2 근거 표시). codex 는 사용 한도로 돌지 못했다.

### 다음 결정
qg 리뷰어 등급을 누가 고르는가의 표기 · 담당자 세션의 모델을 이름으로 묶는가 · 추가 라운드 · 추천: 이유만 적고 모델이 고름 · 담당자는 가장 센 등급 · 열지 않음

### 답
→ S30 (이유만 적고 모델이 고름) · S31 (담당자는 가장 센 등급) · 추가 라운드는 열지 않음

## audit §2 대기 줄

- 포화 판정 1: 아직 — 빈 곳 5개
- 포화 판정 2: 아직 — 빈 곳 6개
- 사용자 종료(@S18) — 마지막 판정 아직
