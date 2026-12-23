---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-23-conductor-epic-briefing-intent.md
session_id: 1f2e661b-90ff-4f06-8dd7-562098c53d9b
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "S1 · S2", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "S4 · S5", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "S6", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "모델 판단으로 건너뜀 — 지시 문서 몇 곳에 설명하는 때를 더하는 작은 일이라 본체가 읽은 사실로 위험을 적는다", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "S7", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "레포 주장이 산출됐다", status: closed, evidence: "S3", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 0, blind_spot_prober: 0, steelman_builder: 0, repo_researcher: 0, open_researcher: 1}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: orchestrator, round: 1, batch: 1, changed: [], opened: [OQ1, OQ2, OQ3], summary: "지금 설명이 있는 자리와 없는 자리, 같은 파일을 고치는 다른 일을 읽었다"}
    - {n: 2, device: open_researcher, round: 2, batch: 2, changed: [], opened: [OQ5, OQ6], summary: "다른 도구 · 사람 팀 · 연구에서 결정 전 설명의 방식과 부작용을 찾았다"}
    - {n: 3, device: orchestrator, round: 2, batch: 3, changed: [], opened: [], summary: "조사 2 의 인용과 레포 주장을 원문에서 확인했다"}
  saturation_log: []
  open_decisions:
    - {id: OQ1, text: "에픽 설계 전 설명에 다섯 가지를 담는 것이 맞는가", dimension: root_problem, status: resolved, resolved_by: S2}
    - {id: OQ2, text: "같은 파일을 고치는 다른 일이 끝나기를 어디까지 기다리는가", dimension: internal_research, status: resolved, resolved_by: S3}
    - {id: OQ3, text: "바깥 선례를 찾아볼 것인가", dimension: landscape, status: resolved, resolved_by: S4}
    - {id: OQ4, text: "결정 전에 사람에게 배경을 설명하는 바깥 방식 가운데 가져올 것이 있는가", dimension: landscape, status: resolved, resolved_by: S5}
    - {id: OQ5, text: "비슷한 설명이 여섯 자리에서 되풀이될 때 어떻게 할 것인가", dimension: skepticism, status: resolved, resolved_by: S6}
    - {id: OQ6, text: "더 정할 것이 남아 있는가", dimension: open_questions, status: resolved, resolved_by: S7}
    - {id: OQ7, text: "모델 판단으로 건너뛴 맹점 조사 — 본체가 적은 위험 말고 놓친 것이 있는가", dimension: blind_spot, status: open, resolved_by: null}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "이대로 충분하다 — 설명에 다섯 가지를 담고 길이는 에픽에 맞춰 지휘자가 정한다"
  - id: S3
    source: chosen
    round: 1
    text: "지휘 문서만 기다린다 (권장) — #506 과 #507 이 머지되면 여섯 자리를 한 번에 고친다. E9 · E10 은 기다리지 않고 그쪽 세션에 알린다"
  - id: S4
    source: chosen
    round: 1
    text: "찾아본다 — 설계 전에 사람에게 배경을 설명하는 방식을 다른 도구에서 찾아본다"
  - id: S5
    source: chosen
    round: 2
    text: "확인한 것과 짐작을 나눠 적기 (권장) · 추천은 나중에 말하기 (권장)"
  - id: S6
    source: chosen
    round: 2
    text: "새로 알아야 할 것만 (권장) — 여섯 자리에 모두 두되 앞에서 이미 설명한 것은 짧게 짚고 달라진 것 위주로 말한다"
  - id: S7
    source: chosen
    round: 2
    text: "없다 — 설계 전에 더 정하거나 알아볼 것이 없다"
  - id: S8
    source: chosen
    round: 3
    text: "고친다 — 세 방식 모두 설명 (권장) — 손으로 지휘하는 절차에도 같은 설명을 넣고, 팀 형식은 「방향 확인」이 설명을 겸하게 한다"
  - id: S9
    source: chosen
    round: 3
    text: "고친다 — 때와 내용만 적기 (권장) — 지시 문서에는 언제 설명하는지, 다섯 가지 내용, 기다리기만 적는다. 방식 세 가지는 설계문서에 바람으로만 남는다"
  - id: S10
    source: chosen
    round: 3
    text: "고친다 — 배경은 앞 설명에서만 (권장) — 설명하고 기다리는 것은 그대로 두고, 설계 대화의 첫 메시지는 한두 줄 확인과 첫 질문으로 간다"
  - id: S11
    source: chosen
    round: 3
    text: "고친다 — 질문과 함께 보이기 (권장) — 그 자리의 결정에 필요한 배경만 기존 질문과 같은 차례에 보인다. 따로 멈추지 않는다"
  - id: S12
    source: chosen
    round: 4
    text: "고친다 — 안내에 붙이기 (권장) — 머지에서는 명령을 건넬 때, 이어 가는 대화에서는 재개 안내에 배경을 붙인다. 설명하려고 질문이나 멈춤을 새로 만들지 않는다"
  - id: S13
    source: chosen
    round: 4
    text: "고친다 — 시작 줄에도 넣기 (권장) — 기본 형식과 팀 형식의 시작 줄에 모두 넣는다. 어느 길로 시작해도 설명을 먼저 듣는다"
  - id: S14
    source: chosen
    round: 4
    text: "고친다 — 설계 대화 전으로 옮기기 (권장) — 「방향 확인」의 내용을 설명에 담아 먼저 보내고, 시작하자고 할 때까지 기다린다. 설계 없는 과제의 승인은 그대로다"
  - id: S15
    source: chosen
    round: 4
    text: "고친다 — 되풀이하지 않기도 적기 (권장) — 이 사실 하나만 더 적고, 「한두 줄」 같은 길이는 적지 않는다"
  - id: S16
    source: chosen
    round: 4
    text: "고친다 — 규칙은 brainstorming에 맡기기 (권장) — 앞 설명과 답한 것을 설계 대화에 넘기고 배경만 되풀이하지 않게 한다. 정할 것이 없으면 질문을 만들지 않는다"
  - id: S17
    source: chosen
    round: 5
    text: "고친다 — 걸음표도 함께 (권장) — 기본 걸음표의 「방향 확인」 칸을 지시서와 맞춘다. 걸음 이름과 차례는 그대로다. 자기 걸음표를 따로 쓰는 레포의 표는 바뀌지 않는다"
confirm_repost_count: 0
brief_review_degradations: []
---

## 풀린 입력

~~~~
---
type: intent-record
---

## 원문
~~~
Brainstorming 들어가기 전에 지휘자가 나에게 해당 에픽에 대해서 설명을 먼저 해줘 내가 이해하고 설계를 할 수 있게, 그리고 이렇게 나를 이해시켜줘야 하는 자리가 더 있을지도 보고.
~~~

## 문답

### 라운드 1
- Q1 물은 것: 설계를 시작하기 전에 설명에 무엇을 담을까
  - 추천: 다섯 가지 — 이 에픽이 왜 필요한지 · 지금은 어떻게 돌아가는지 · 끝나면 무엇이 달라지는지 · 이미 정해진 것 · 사용자가 정할 것. 번호나 내부 용어는 풀어서 쓴다 · 근거: 모델 짐작 · 내줌: 에픽마다 읽을 글이 늘고 작은 에픽에는 과할 수 있다
  - 답: [추천 수락]
- Q2 물은 것: 설명만 보내고 기다릴까, 같은 메시지에서 첫 설계 질문까지 할까
  - 추천: 설명만 보내고 기다린다. 사용자가 궁금한 것을 묻고 답을 들은 뒤 시작하자고 하면 설계 질문으로 넘어간다 · 근거: 사용자의 말 · 내줌: 에픽마다 주고받기가 한 번 늘고 답할 때까지 그 에픽은 멈춘다
  - 답: [추천 수락]
- Q3 물은 것: 에픽 설계 시작 말고 지금 설명이 없는 다섯 자리(로드맵 승인 · 다시 나누기 승인 · 쉬었다 이어 가는 설계 대화 · 머지 · 이슈나 문서로 시작한 컨텍스트 쌓기의 첫 질문)에도 넣을까
  - 추천: 다섯 자리 모두 넣는다. 머지는 대시보드 로드맵 E4 와 겹치지만 여기서는 무엇이 달라지는지 말로 설명하는 것만 넣고 화면에 어떻게 보일지는 E4 에 남긴다 · 근거: 읽은 사실 · 내줌: 로드맵 잡기와 컨텍스트 쌓기까지 고치게 되어 일이 커지고 그 파일들을 고치는 다른 작업(PR #506 등)과 겹친다
  - 답: [추천 수락]

받은 답:
~~~
yes 그리고 이게 herdr에서 화면을 만들고 있는곳과도 논의가 되면 좋겠어
~~~

### 라운드 2
- Q4 물은 것: 설명을 대화에서만 할까, 파일로도 남겨 Lookout 화면에서 보이게 할까 (처음에는 파일로도 남기자고 추천했다가, Lookout 쪽 답을 듣고 사용자가 답하기 전에 추천을 바꿔 다시 물었다)
  - 추천: 이번에는 대화에서만 설명한다. Lookout 에는 「지금은 어떻게 돌아가는지」 와 「끝나면 무엇이 달라지는지」 두 칸이 필요하다고 대시보드 로드맵 E3 에 전하고, 화면에 어떻게 보일지는 E3 설계 때 사용자와 정하게 한다 · 근거: 읽은 사실(Lookout 쪽의 답) · 내줌: E3 가 끝날 때까지는 지난 설명을 다시 보려면 대화를 거슬러 올라가야 한다
  - 답: [추천 수락]
- Q5 물은 것: 설명에 그림도 넣을까
  - 추천: 흐름이나 구조가 바뀌는 에픽에만 지금과 달라진 뒤를 견주는 간단한 그림을 대화에 글자로 그려 넣는다. 그릴 것이 없는 에픽에는 넣지 않는다 · 근거: 사용자의 말(2026-12-06 「그거를 가장 잘 설명해주는게 도표라고 생각하고」) · 내줌: 글자로 그린 그림은 복잡한 구조를 담기 어렵고 제대로 된 도표는 E3 를 기다려야 한다
  - 답: [추천 수락]

받은 답:
~~~
yes
~~~

## 뒤 단계로 넘김
- 없음 — 바깥을 조사해 견줘야 정할 결정은 나오지 않았다

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 읽은 사실: 에픽 설계를 시작할 때 사용자에게 설명하라는 지시가 없다. `plugins/spec-distill/references/conducting-step-3.md` 는 묶음을 입력으로 brainstorming 을 바로 부르고, `conducting-step-2.md` 는 배경을 붙여 묻는 자리를 리더 질문(흐름 승인 · 감사 · 계획 검토 · 옮긴 질문 · spec 승인)으로 정한다.
- 읽은 사실: 라운드 1 이 말한 다섯 자리의 파일 — 로드맵 승인 `skills/roadmap-draft/SKILL.md` 의 `## 4.` · 다시 나누기 `references/redecompose.md` 의 `## 3.` · 쉬었다 이어 가는 대화 `references/conducting-resume.md` 와 `conducting.md` 의 「돌아온 첫 턴」 · 머지 `references/conducting-step-5.md` · 컨텍스트 쌓기 첫 질문 `skills/context-build/SKILL.md` 의 라운드 규약(모두 `plugins/spec-distill/` 아래).
- 읽은 사실: 사용자는 2026-12-09 #424 의 컨텍스트 쌓기에서도 「나에게 이 이슈에 대해서 설명을 먼저 해줘 내가 이해하고 설계를 할 수 있게」 라고 했다(`docs/superpowers/intent/2026-12-09-roadmap-unsettled-section-context.md` 의 S4).
- 읽은 사실: 로드맵 2026-11-29-obvious-tradeoff-text-brief 가 화면 글의 문구 · 틀 지시를 걷고 있고 무엇을 언제 묻고 알리는지는 남긴다. 그 E8 이 PR #506 으로 열려 있고 `conducting.md` 와 걸음 1 – 4 지시서 · `conducting-resume.md` · `redecompose.md` · `epic-handoff.md` · `epic-conductor/SKILL.md` 를 고친다. 설계는 `docs/superpowers/specs/2026-12-22-conductor-text-strip-design.md` 다. context-build 와 roadmap-draft 는 같은 로드맵의 E9 · E10 이 맡는다. PR #507 도 걸음 4 – 7 지시서 · `redecompose.md` · `epic-handoff.md` 를 고친다.
- 추론: 그 방향과 맞추려면 이 일은 「언제 무엇을 설명하고 기다린다」 만 적고 제목 · 틀 · 고정 문구 · 그것을 글자로 확인하는 테스트는 두지 않는다. 사용자에게 이렇게 하겠다고 알렸고 반대가 없었다.
- 추론: 위 PR 들이 머지된 뒤의 글 위에서 고치는 편이 충돌이 적다. 순서는 사용자에게 묻지 않았다.
- 읽은 사실: 대시보드 로드맵(2026-12-06-artifact-dashboard-brief) E4 가 문서 리뷰 · 옮긴 질문 · 코드 리뷰 · 승인과 머지의 배경을 보이는 꼴과 자리를 맡고 E1 – E3 뒤에 시작한다. 여기서 머지는 무엇이 달라지는지 말로 설명하는 것까지다.
- 읽은 사실(Lookout 지휘 세션의 답 · 2026-12-23): 에픽 묶음은 기본 브랜치의 것을 읽고, 설계문서가 생기면 화면은 그쪽만 읽는다. 「지금은 어떻게 돌아가는지」 · 「끝나면 무엇이 달라지는지」 를 보이는 칸은 없다.
- 확인 못 함: 설명만 보내고 턴을 끝낸 세션이 Lookout 의 「입력 대기」 가 아니라 「턴 종료」 로 보이는지 — 그 세션이 설계 글로 읽은 것이고 재지 않았다. 이 일에서는 바꾸지 않고 그쪽에 알려만 두겠다고 사용자에게 말했다.
- 남은 일: Q4 대로 두 칸이 필요하다는 것과 이 기록의 경로를 Lookout 지휘 세션에 알린다. 그 세션이 E3 · E4 설계 때 먼저 읽도록 적어 두겠다고 했다.
- 열린 것: 작은 에픽에서 설명을 얼마나 줄일지는 따로 묻지 않았다 — 모델이 에픽에 맞춰 정한다고 보았다.
~~~~

## R1

### 지금 이해
(경로 a) 에픽 설계를 시작할 때와 다섯 자리에는 설명하라는 지시가 없고, 배경을 붙이라는 지시는 리더가 정할 질문에만 있다. 설명에 담을 다섯 가지는 모델 짐작을 근거로 한 추천을 받은 것이라 한 번 다시 확인한다(그런 답 1개).
조사 호출 0/60 · 이 라운드 본체 직접 1
- 확인 RC1 — 확인 — plugins/spec-distill/references/conducting-step-3.md#판단 — 묶음을 입력으로 brainstorming 을 부르고, 그 앞에 사용자에게 에픽을 설명하라는 문장은 없다
- 확인 RC2 — 확인 — plugins/spec-distill/references/conducting-step-2.md#기본값 — 배경을 붙여 묻는 자리는 흐름 승인 · 감사 · 계획 검토 · 옮긴 질문 · spec 승인이고 brainstorming 의 질문은 뺀다
- 확인 RC3 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#4. 고치기 · 승인 — 승인 질문 전에 보이는 것은 분해안 표와 번호 세기 출력이다
- 확인 RC4 — 확인 — plugins/spec-distill/references/redecompose.md#3. 영향 보이기 — 바뀌는 것을 표로 보이고 질문으로 간다
- 확인 RC5 — 확인 — plugins/spec-distill/references/conducting-resume.md#끊기 좋은 자리 — 오래 쉬었다 돌아온 첫 턴에는 이어 갈지 새로 시작할지를 말한다
- 확인 RC6 — 확인 — plugins/spec-distill/references/conducting-step-5.md#판단 — 머지 명령 줄만 준비하고 머지는 사용자가 한다
- 확인 RC7 — 확인 — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md#E8 — E8 이 지휘 문서, E9 가 context-build, E10 이 roadmap-draft 의 화면 글 지시를 걷는다. 무엇을 언제 묻고 알리는지는 남긴다. E8 은 PR #506 으로 열려 있고 E9 · E10 브랜치는 원격에 없다(2026-12-23)
- 확인 RC8 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#E4 — 리뷰 넷(승인과 머지 포함)의 배경을 보이는 꼴과 자리를 E4 가 맡는다

### 다음 결정
OQ1: 에픽 설계 전 설명에 다섯 가지를 담는 것이 맞는가 · 추천: 없음 — 사용자가 읽어 보고 정한다
OQ2: 같은 파일을 고치는 다른 일이 끝나기를 어디까지 기다리는가 · 추천: 지휘 문서만 기다린다
OQ3: 바깥 선례를 찾아볼 것인가 · 추천: 외부 선례 무관

### 질문
본문 앞에 skill-size-compaction 로드맵 E1 을 예로 쓴 설명을 보였다.
Q1 에픽 설계 전에 위 예시처럼 설명하면 이해하고 설계를 시작하기에 충분한가요?
「이대로 충분하다」 — 다섯 가지를 담고 길이는 에픽에 맞춰 지휘자가 정한다
「더 자세해야 한다」 — 배경이나 지금 동작을 더 풀어 쓴다
「더 짧아야 한다」 — 핵심만 먼저 말하고 나머지는 물으면 답한다
Q2 같은 파일을 고치는 다른 일을 어디까지 기다릴까요?
「지휘 문서만 기다린다 (권장)」 — #506 과 #507 이 머지되면 여섯 자리를 한 번에 고치고 E9 · E10 은 기다리지 않는다
「모두 기다린다」 — E9 · E10 까지 끝난 뒤에 고친다
「기다리지 않는다」 — 바로 고치고 충돌은 한쪽이 맞춘다
Q3 다른 제품이나 도구의 사례를 웹에서 찾아볼까요?
「외부 선례 무관 (권장)」 — 웹 조사 없이 간다
「찾아본다」 — 다른 도구의 방식을 찾아본다

### 답
→ S2 · S3 · S4

## R2

### 지금 이해
(경로 a) 조사 1건을 받아 인용 문장을 원문에서 확인했다. 설계 대화 앞에 스스로 배경을 설명하고 멈추는 기성 도구는 찾은 범위에 없었고, 그 앞 설명을 직접 시험한 연구도 없었다. 연구는 AI 의 추천에 붙은 설명이나 코드 리뷰를 다룬 것이라 그대로 옮겨 쓸 수 없다.
조사 호출 1/60 · 이 라운드 본체 직접 1
- 확인 RC9 — 확인 — plugins/spec-distill/references/conducting-step-2.md#배경을 붙여 묻는 것은 리더가 정할 질문 — brainstorming 의 질문은 brainstorming 의 모양에 맡긴다
- 확인 RC10 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#보이기 — 지휘 소식은 brainstorming 메시지에 얹지 않고 따로 보인다. 배경 설명이 지휘 소식에 드는지는 적혀 있지 않다
- 확인 RC11 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#사람 자리 — 옮긴 질문에는 배경을 먼저 쓰는 규칙이 있고 이해를 확인하는 절차는 없다
- 웹 원문 확인(2026-12-23) — superpowers 7.1.0 첫 메시지 약 200단어 · 45 CFR 46.116 의 concise and focused · NHS Scotland 의 되묻기 안내 · Vasconcelos 의 읽기 어려운 설명과 과신 · Bansal 의 regardless of its correctness · Steyvers 의 longer explanations · Yu 의 승인율 30.1% → 36.8% · Google 설계문서 글의 objective background facts
- 확인 못 함 — Buçinca 의 유의한 감소가 한 세부 과제에만 있었다는 것과 teach-back 고찰의 19/20 은 본체가 원문에서 다시 보지 않았다

### 다음 결정
OQ4: 바깥 방식 가운데 가져올 것 · 추천: 확인한 것과 짐작을 나눠 적기 · 추천은 설계 질문에서 말하기
OQ5: 비슷한 설명이 여섯 자리에서 되풀이될 때 · 추천: 새로 알아야 할 것만
OQ6: 더 정할 것이 남아 있는가 · 추천: 없음 — 사용자만 안다

### 질문
본문 앞에 조사에서 찾은 것과 가져올 만한 세 가지를 보였다.
Q1 바깥에서 찾은 방식 가운데 무엇을 설명에 넣을까요? (여러 개)
「확인한 것과 짐작을 나눠 적기 (권장)」 — 확인한 사실에는 파일 위치를 붙이고 짐작은 짐작이라고 쓴다
「추천은 나중에 말하기 (권장)」 — 설명에서는 정할 것만 말하고 추천은 그 설계 질문을 할 때 낸다
「이해한 대로 다시 말해 보기」 — 사용자가 이해한 내용을 적으면 지휘자가 틀린 곳을 바로잡는다
「가져오지 않는다」 — 다섯 가지만 담는다
Q2 여섯 자리에서 비슷한 설명이 되풀이되면 읽지 않고 넘기게 될 수 있습니다. 어떻게 할까요?
「새로 알아야 할 것만 (권장)」 — 여섯 자리에 모두 두되 이미 설명한 것은 짧게 짚고 달라진 것 위주로 말한다
「매번 처음부터」 — 앞 대화를 몰라도 읽히게 다 설명한다
「자리를 줄인다」 — 꼭 필요한 자리만 남긴다
Q3 이 밖에 설계 전에 더 정하거나 알아볼 것이 있나요?
「없다」 — 결과물 문서로 정리한다
「있다」 — 한 라운드를 더 한다

### 답
→ S5 · S6 · S7

## audit §2 대기 줄
- 모델 판단으로 건너뜀 — 포화 판정: 지시 문서 몇 곳을 고치는 작은 일이고 열린 결정이 모두 사용자 답으로 풀렸다
- 모델 판단으로 건너뜀 — 범위 조사: 지시 문서 몇 곳에 설명하는 때를 더하는 작은 일이고 닿는 자리를 의도 맞추기에서 이미 훑었다
- 모델 판단으로 건너뜀 — 맹점 조사: 지시 문서 몇 곳을 고치는 작은 일이라 본체가 읽은 사실과 바깥 조사 한 건에서 위험을 적었다

## 위험 줄 대기
- 위험 — 실패 양식: 설명에 넣을 것을 틀로 정하면 화면 글 지시를 걷는 로드맵이 걷은 것을 되살린다 — RC7
- 위험 — 실패 양식: 설명이 문서만 옮기고 지금 코드를 확인하지 않으면 사용자가 틀린 그림으로 설계한다
- 위험 — 실패 양식: 설명 바로 뒤의 brainstorming 첫 메시지가 같은 내용을 되풀이한다 — RC1
- 위험 — 실패 양식: 머지 설명이 틀까지 정하면 대시보드 로드맵 E4 가 정할 것을 먼저 정한다 — RC8
- 위험 — 실패 양식: 비슷한 설명이 여러 자리에서 되풀이되면 읽지 않고 넘기게 된다 — Yu 외 2026(AI 가 만든 PR 의 거듭된 리뷰를 관찰한 연구)
- 위험 — 실패 양식: 길고 매끄러운 설명이 이해가 아니라 확신만 키운다 — Steyvers 외(지식 문제 과제)

### 조사 1 — orchestrator · R1 · 묶음 1
위 RC1 – RC8 의 확인 줄과 같다.

### 조사 2 — open_researcher · R2 · 묶음 2
~~~~~~
조사 결과입니다(2026-12-23 확인).

읽기 전에 알아 둘 것:
- 웹 원문은 WebFetch 요약기를 거쳐 읽었습니다. 큰따옴표 인용은 요약기가 원문이라고 돌려준 글이니, 글자 그대로 옮겨 쓰려면 다시 확인해야 합니다.
- `[해석]` 은 제 연결이고 출처의 말이 아닙니다.
- 우리 방식과 어긋날 수 있는 근거는 1, 3, 9, 10, 12번입니다.

```yaml
evidence:
  # --- 1. AI 코딩 도구 · skill ---
  - url: "https://raw.githubusercontent.com/obra/superpowers/v7.1.0/skills/brainstorming/SKILL.md"
    supports: both
    claim: >
      superpowers brainstorming 7.1.0 의 첫 메시지: 요청이 이미 구체적이면 메시지 전체를 약 200단어로 하고,
      사용자의 요청을 자기 말로 되비추고, 프로젝트에서 찾은 것을 요청에 어떤 뜻인지로 풀어 말하고, 고칠 점을 묻는 한 줄을 둔다.
      사용자가 brainstorming 을 직접 불렀으면 질문에서 멈춘다. 직접 부르지 않았으면 200-300단어의 설계안을 덧붙인다.
      「과정을 먼저 설명해야겠다」 는 잘못된 생각 표에 올라 있다("Ask your question. The process shows itself.").
      이 금지는 일의 배경이 아니라 진행 절차 설명에 대한 것이다.
      [해석] 배경 설명을 이 첫 메시지 안에 넣으면 200단어 목표와 부딪칠 수 있다. 앞에 따로 된 메시지로 두는 경우는 이 skill 이 다루지 않는다.
      만든 쪽: obra(제3자). 라이선스 MIT. 7.1.0 은 12월 12일 릴리스(페이지에 연도 표시 없음).
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "7.0.2 (이 기기의 설치 캐시 폴더 이름, spec-distill CHANGELOG 의 「다시 쟀다」 판과 같음)", latest: "7.1.0"}
    certainty: confirmed

  - url: "https://claude.com/blog/a-field-guide-to-claude-fable-finding-your-unknowns"
    supports: both
    claim: >
      Anthropic 직원 Thariq Shihipar 의 공식 블로그 글(2026-07-06). 구현 전에는 사용자가 「blind spot pass」 나
      「모르는 분야를 가르쳐 달라」 고 요청해 배경을 얻는다. 계획은 바뀔 가능성이 큰 결정부터 앞에 놓게 한다.
      이해 확인용 퀴즈는 설계 전이 아니라 구현 뒤 머지 앞에 둔다("I only merge after I pass the quiz perfectly").
      모두 사용자가 청하는 프롬프트 예시이고, 에이전트가 자동으로 하는 기능이 아니다. 길이 기준은 찾지 못했다.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  - url: "https://code.claude.com/docs/en/output-styles"
    supports: alternative
    claim: >
      Claude Code 의 Explanatory 스타일은 코드 앞뒤에 요점 두세 개짜리 Insight 블록을 붙인다. 멈춘다는 서술은 없다.
      Learning 스타일은 사용자가 코드를 쓸 자리에서 Context · Your Task · Guidance 세 칸을 보이고 "Claude then stops and waits".
      두 스타일은 Default 보다 답이 길어지게 만들어졌다. 스타일은 세션의 모든 응답에 걸리고,
      한 종류의 일에만 쓸 지시는 skill 이 맞다고 문서가 안내한다. 지시일 뿐 보장은 아니라고도 적는다.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  - url: "https://code.claude.com/docs/en/permission-modes"
    supports: current
    claim: >
      plan mode 는 조사하고 계획을 쓴 뒤 승인 질문에서 멈춘다. 선택지는 자동으로 진행 · 편집마다 승인 · 계속 계획이다.
      plan mode 절에는 계획에 무엇을 담는지, 배경을 설명하거나 이해를 확인하라는 말이 없다(그 절을 읽은 범위에서).
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  - url: "https://raw.githubusercontent.com/ovargas/virtual-team/main/skills/knowledge-check/SKILL.md"
    supports: alternative
    claim: >
      이해를 문제로 확인하는 공개 skill. 계획 승인 «뒤»와 PR «앞»에 문제 3-5개를 내고 60% 이상이면 통과다.
      "on" 은 경고만 하고 진행하고, "strict" 는 통과할 때까지 멈춘다. 설정이 없으면 건너뛴다. 승인 «전» 설명이 아니다.
      만든 쪽: 개인(비공식). 라이선스 MIT, 별 14개. 마지막 갱신일은 확인 못 함.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/productivity/wait-what/SKILL.md"
    supports: alternative
    claim: >
      사람이 못 알아들었을 때 직접 부르는 짧은 skill. 맥락을 조금 주고, 단순화한 기술 영어와 레포 용어집의 낱말로 다시 설명하게 한다.
      모델이 스스로 부르지는 못한다(disable-model-invocation: true). 미리 길게 설명하는 대신 필요할 때 다시 설명하는 방식이다.
      만든 쪽: Matt Pocock(비공식). 라이선스 MIT, 별 약 35만 6천(페이지 표시). 마지막 갱신일은 확인 못 함.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # --- 2. 사람 팀의 관행 ---
  - url: "https://www.industrialempathy.com/posts/design-docs-at-google/"
    supports: current
    claim: >
      Google 의 설계문서 관행을 전 구성원이 쓴 글. 「Context and scope」 절은 "entirely focused on objective background facts" 이고
      짧게 쓰며("Keep it succinct!") 자세한 것은 링크로 넘긴다. 목표와 해법은 다른 절에서 다룬다.
      이해를 확인하는 절차는 확인한 부분에서 보지 못했다.
      [해석] 배경 사실과 추천 · 해법을 나누는 틀로 가져올 수 있다.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  - url: "https://www.law.cornell.edu/cfr/text/45/46.116"
    supports: current
    claim: >
      미국의 연구 참여 동의 규정(45 CFR 46.116). 동의는 핵심 정보의 "concise and focused presentation" 으로 «시작»해야 하고,
      참여할 이유와 참여하지 않을 이유를 이해하도록 도와야 하며, "merely provide lists of isolated facts" 여서는 안 된다.
      그 정보를 두고 이야기할 기회도 주어야 한다.
      조문은 1차 자료이고 Cornell 게시본으로 읽었다(정부 eCFR 은 열지 못함).
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  - url: "https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0231350"
    supports: both
    claim: >
      의료의 teach-back(설명한 뒤 상대가 자기 말로 다시 말하게 하고, 틀리면 다시 설명) 체계적 고찰(2020).
      20개 연구 중 19개에서 효과가 있었다. 다만 연구 질은 중간 정도이고, 출판 편향이 있을 수 있고,
      학습 결과는 대부분 직후에만 쟀다. 환자 교육 연구이며 소프트웨어 설계 결정을 다룬 것이 아니다.
      [해석] 이해를 확인하는 근거가 있는 방식은 설명을 읽히고 넘어가는 것이 아니라 되말하게 하는 것이다.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  - url: "https://rightdecisions.scot.nhs.uk/infoforwellbeing/module-3-supporting-health-literacy/tools-and-techniques/communication-tools-and-techniques/chunk-and-check"
    supports: both
    claim: >
      NHS Scotland 안내. 정보를 작은 조각으로 나누고 조각마다 이해를 확인한다(teach-back 과 함께 쓸 수 있다).
      「이해했나요?」 라고 묻지 말라고 한다 — "they may just nod or say yes!".
      [해석] 설명 뒤에 「이해했다 / 넘어간다」 선택지만 두면 이 안내가 피하라는 모양이 된다.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # --- 3. AI 설명이 판단에 미치는 영향 ---
  - url: "https://ar5iv.labs.arxiv.org/html/2212.06823"
    supports: both
    claim: >
      Vasconcelos 외(CSCW 2023, 연구 다섯, N=731). 설명은 «어려운» 과제에서만 과신을 줄였고 쉬움 · 중간 과제에서는 차이가 없었다.
      설명이 읽기 어려울수록 과신이 늘었다("as explanations increase in difficulty to understand, overreliance on the AI increases").
      저자의 해석은 설명이 AI 답을 검증하는 수고를 충분히 줄여야 효과가 있다는 것이다.
      한계: 위험이 낮은 미로 과제, 모의 AI, 생성형이 아닌 과제.
      [해석] 짧고, 사람이 직접 확인할 수 있는 근거(파일 · 이슈 자리)가 붙은 설명이 유리하다.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  - url: "https://arxiv.org/abs/2006.14779"
    supports: alternative
    claim: >
      Bansal 외(CHI 2021). AI 설명은 사람과 AI 가 함께 낸 성과를 더 올리지 못했고,
      맞든 틀리든 AI 추천을 받아들일 가능성을 높였다("regardless of its correctness").
      초록 페이지로 확인했다. AI 가 답을 추천하고 그 이유를 설명한 상황이며, 배경만 설명한 상황은 아니다.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  - url: "https://arxiv.org/abs/2401.13835"
    supports: alternative
    claim: >
      Steyvers 외(Nature Machine Intelligence). LLM 설명이 길수록 정확도가 오르지 않아도 사용자의 확신은 올랐다
      ("longer explanations increased user confidence, even when the extra length did not improve answer accuracy").
      모델의 실제 확신 정도에 맞게 설명을 고치면 그 차이가 줄었다. 초록 페이지로 확인했다. 지식 문제를 푸는 과제다.
      [해석] 배경 설명은 짧게 하고, 확인한 것과 짐작한 것을 나눠 적는 쪽을 뒷받침한다.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  - url: "https://ar5iv.labs.arxiv.org/html/2102.09692"
    supports: both
    claim: >
      Buçinca 외(2021, N=199). AI 의견을 바로 보이지 않는 세 방식(사람이 먼저 정하고 나서 보기 · 요청할 때만 보기 · 30초 기다리기)이
      설명만 붙인 방식보다 과신을 줄였다. 한계가 크다 — 유의한 감소는 한 세부 과제(탄수화물 재료 찾기)에서였고 전체로는 유의하지 않았다.
      과신을 가장 많이 줄인 설계가 사용자 평가는 가장 낮았다.
      [해석] 배경을 말할 때 추천을 함께 싣지 않고 사람의 생각을 먼저 듣는 순서를 뒷받침하지만, 번거로움이라는 대가가 있다.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  - url: "https://arxiv.org/abs/2606.22721"
    supports: alternative
    claim: >
      Yu 외(2026-06, arXiv 사전 공개본). 같은 사람이 AI 가 만든 PR 을 거듭 리뷰할수록 승인율이 30.1% 에서 36.8% 로 오르고
      인라인 의견은 22% 줄었다(리뷰어 400명, 리뷰 11,429건). 관찰 연구이고 초록 페이지로 확인했다.
      [해석] 승인 자리마다 같은 꼴의 설명과 확인을 되풀이하면 읽지 않고 넘기게 될 수 있다. 설명 자리를 여럿 두려는 계획에 닿는다.
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conducting-step-2.md"
    anchor: "배경을 붙여 묻는 것은 리더가 정할 질문(흐름 승인 · 감사 · 계획 검토 · 옮긴 질문 · spec 승인)이다 — brainstorming 대화의 질문은 brainstorming 이 정한 모양 그대로다."
    line: 4
    claim: "지금 규칙은 리더 질문에만 배경을 붙이고, 설계 대화(brainstorming)는 바깥 skill 의 모양에 맡긴다. 그래서 설계 대화 앞의 배경은 위 superpowers 첫 메시지 규칙에 달려 있다."
    touches: []
    decides: [OQ4]
  - id: RC2
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "## 보이기"
    line: 151
    claim: "brainstorming 대화는 brainstorming 의 메시지 모양을 따르고, 지휘 소식(상태 · 목록 · 다른 에픽 소식)은 그 메시지에 얹지 않고 따로 된 메시지로 보인다. 배경 설명이 이 「지휘 소식」 에 드는지는 적혀 있지 않다."
    touches: []
    decides: [OQ4]
  - id: RC3
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "리더는 배경을 먼저 쉬운 말로 쓰고 질문만 봐도 결정할 수 있게 묻는다."
    line: 61
    claim: "하위 agent 가 돌려보낸 질문에는 배경을 먼저 쓰는 규칙이 이미 있다. 리더 의견은 선택지 밖 한 줄로 나눈다. 이 절에 사람의 이해를 확인하는 절차는 없다."
    touches: []
    decides: [OQ4]

unanswered: >
  (1) 일의 단위마다 설계 대화 앞에 에이전트가 스스로 배경을 설명하고 멈추는 기성 도구는, 찾아본 범위에서 확인하지 못했다. 없다는 증명은 아니다.
  (2) 설계 대화 «전»의 배경 설명을 직접 시험한 연구도 찾지 못했다. 3번 묶음은 AI 추천이나 답에 붙은 설명, 또는 코드 리뷰를 다룬 연구라 옮겨 쓰려면 짐작이 든다.
  (3) 열지 못한 원문 — AHRQ teach-back 도구(403), 영국 GMC 동의 지침(403), NICE NG197(403), I-PASS 인계 고찰(PMC 브라우저 확인 화면).
  업무 인계의 「받은 사람이 요약해 되말하기」 는 검색 요약으로만 보아 evidence 에 넣지 않았다.
  (4) 「AI 설명이 이해했다는 착각을 키운다」 는 제목의 PsyArXiv 사전 공개본(8psgf)은 본문을 읽지 못해 결과를 확인 못 함.
  (5) Cursor plan mode 는 공식 문서 주소가 다른 도메인으로 넘어가 따라가지 않았다. Codex · Devin · Kiro 문서는 확인 못 함.
```
~~~~~~

### 조사 3 — orchestrator · R2 · 묶음 3
- 확인 RC9 — 확인 — plugins/spec-distill/references/conducting-step-2.md#배경을 붙여 묻는 것은 리더가 정할 질문 — brainstorming 의 질문은 brainstorming 의 모양에 맡긴다
- 확인 RC10 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#보이기 — 지휘 소식은 brainstorming 메시지에 얹지 않고 따로 보인다. 배경 설명이 지휘 소식에 드는지는 적혀 있지 않다
- 확인 RC11 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#사람 자리 — 옮긴 질문에는 배경을 먼저 쓰는 규칙이 있고 이해를 확인하는 절차는 없다
- 웹 원문 확인(2026-12-23) — superpowers 7.1.0 첫 메시지 약 200단어 · 45 CFR 46.116 의 concise and focused · NHS Scotland 의 되묻기 안내 · Vasconcelos 의 읽기 어려운 설명과 과신 · Bansal 의 regardless of its correctness · Steyvers 의 longer explanations · Yu 의 승인율 30.1% → 36.8% · Google 설계문서 글의 objective background facts
- 확인 못 함 — Buçinca 의 유의한 감소가 한 세부 과제에만 있었다는 것과 teach-back 고찰의 19/20 은 본체가 원문에서 다시 보지 않았다
