---
type: context-state
seed: 없음
session_id: ef8f224e-fb84-4dc8-8a69-0195142244b5
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "S1 「#424 이슈 해소하고 닫자」 · S5 「좋아 진행하도록 하고」(설명을 들은 뒤 확인)", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "S9 — wayfinder · rolling-wave · spike 근거를 처분: wayfinder 의 «질문을 적을 수 있는가» 잣대를 취하고 절은 두지 않는다", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "S9 — ST1 verdict: refined", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "모델 판단으로 건너뜀 — 지침 문단 몇 개를 더하는 작은 일이고 나누지 않는다. 반대 논거 점검(ST1)이 미정의 출처 셋 · 막힌 일과 흐린 일의 차이를 이미 드러냈다", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "S11 — OQ1–OQ4 모두 resolved, 남은 열린 질문 없음", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "coverage-mapper 가 repo_claims 를 처음 냈다 — 조사 행위가 이 차원을 함의한다", status: closed, evidence: "S2 · S5 · S9 — 레포 주장 RC1–RC24 를 «지금 이해»와 ST1 에 싣고 그 위에서 고름", reopened: 0, reopen_log: []}
    - {name: assignment_invariant, rationale: "brief 번호(OQ 포함)는 분해안 표의 어느 에픽에 꼭 배정돼야 한다(RC1 · RC2 · RC3) — 못 정한 것을 둘 자리와 이 검사의 관계", status: closed, evidence: "S2 · S5 — 배정 검사는 그대로, OQ 는 조사 에픽에 배정", reopened: 0, reopen_log: []}
    - {name: section_touchpoints, rationale: "로드맵 절을 더하면 생성기 · 렌더러 · 파서 · 온톨로지 · 테스트를 함께 고친다(RC5–RC8)", status: closed, evidence: "S2 · S5 — 템플릿을 바꾸지 않아 생성기 · 파서 · 테스트를 고칠 자리가 없다", reopened: 0, reopen_log: []}
    - {name: graduation_path, rationale: "못 정한 것이 에픽으로 올라가는 계기 — 재분해의 전제는 «경계가 틀렸다는 신호»(RC9 · RC10)", status: closed, evidence: "S10 — 재분해 그대로, 걸음 6 에 지침 한 줄", reopened: 0, reopen_log: []}
    - {name: context_build_measure, rationale: "후보 4 — 조사 agent 는 모두 Bash 가 없다(RC13). 돌려 봐야 아는 사실을 누가 · 어디서 재나", status: closed, evidence: "S3 · S5 — 후보 4 지침을 같은 PR 에, 누가 재는지 묶지 않게(S8)", reopened: 0, reopen_log: []}
    - {name: agent_constraints, rationale: "S5 · S7 — agent 15개의 tools 목록은 옛 격리 지침의 잔재. 풀면 후보 4 의 «본체만 잴 수 있다» 가 바뀐다", status: closed, evidence: "S8 — 따로 일로(이슈 #430)", reopened: 0, reopen_log: []}
    - {name: scope_close, rationale: "요청은 «해소하고 닫자», 이슈는 후보 넷 중 무엇을 할지 정하지 않았다 — 무엇을 하면 닫히나 · 판 올림", status: closed, evidence: "S2 · S5 — 지침만으로 닫는다, 판 올림은 spec-distill 하나", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: scope_close
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 0, steelman_builder: 1, repo_researcher: 0, open_researcher: 0}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage_mapper, round: 1, batch: 1, changed: [], opened: [OQ1, OQ2], summary: "derived 차원 여섯 제안 · 배정 검사가 OQ 를 에픽 밖에 못 두게 한다 · 이슈 수치는 지금 레포와 다르다(9/4/92)"}
    - {n: 4, device: steelman_builder, round: 3, batch: 4, changed: [OQ4], opened: [], summary: "refined — 잣대를 «질문을 적을 수 있는가»로 · P1 충돌(다른 로드맵에 매달린 미정) · 재분해 절차의 무게"}
    - {n: 3, device: orchestrator, round: 2, batch: 3, changed: [OQ3], opened: [], summary: "agent 15개 tools · model 줄과 잠금 테스트 수를 셈 · 이슈 #430 을 만듦"}
    - {n: 2, device: orchestrator, round: 1, batch: 2, changed: [OQ1], opened: [], summary: "V1 확인 · 재분해 83건 제목을 직접 읽어 사유를 어림으로 가름"}
  saturation_log: []
  open_decisions:
    - {id: OQ1, text: "#424 를 닫으려면 로드맵 쪽에서 무엇을 하나(지침만 · 절과 배정 검사까지 · 바꾸지 않고 근거와 함께 닫기)", dimension: scope_close, status: resolved, resolved_by: S5}
    - {id: OQ2, text: "후보 4(컨텍스트 쌓기에서 돌려 봐야 아는 사실을 본체가 작게 잰다)를 이 일에 넣나, 따로 떼나", dimension: context_build_measure, status: resolved, resolved_by: S5}
    - {id: OQ3, text: "agent 제약(tools 목록)을 풀어 기본 상태로 두는 일을 #424 와 함께 하나, 에이전트 정리 일과 묶어 따로 하나", dimension: agent_constraints, status: resolved, resolved_by: S8}
    - {id: OQ4, text: "조사 에픽이 끝나 앞이 보이게 됐을 때 다음 에픽을 올리는 길 — 재분해 절차를 그대로 쓰나, 더 가벼운 길을 두나", dimension: graduation_path, status: resolved, resolved_by: S10}
    - {id: OQ5, text: "맹점 조사를 건너뛰었다 — 이 지침의 숨은 가정과 실패 양식(예: 질문을 적을 수 있는가를 누가 어떻게 가리나)은 설계에서 다시 본다", dimension: blind_spot, status: open, resolved_by: null}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "지침만 (권장) — OQ1: 로드맵 잡기 · 머지 뒤 재평가 자리에 지침 한두 문단, 템플릿 · 검사는 그대로"
  - id: S3
    source: chosen
    round: 1
    text: "함께 넣는다 — OQ2: 후보 4 지침을 컨텍스트 쌓기 skill 에 같은 PR 로"
  - id: S4
    source: verbatim
    round: 1
    text: "나에게 이 이슈에 대해서 설명을 먼저 해줘 내가 이해하고 설계를 할 수 있게"
  - id: S5
    source: verbatim
    round: 2
    text: "좋아 진행하도록 하고 내 생각에 에이전트들에게 너무 제약을 많이 준거 같은데 그걸 다 풀어버리는건 어때 바닐라 즉 디폴트 상태로 두는거지, 나중에 진행할 거지만 devbrew내에서 꼭 필요하지 않은 에이전트들은 없애고 하나의 스킬 모듈 형태나 지침으로 놔두려 하거든"
  - id: S6
    source: verbatim
    round: 2
    text: "너무 유연하지 않은게 있어서"
  - id: S7
    source: verbatim
    round: 2
    text: "그리고 과거 너무 강했던 에이전트 격리 지침들이 있었어서 나온 잔재로 생각해"
  - id: S8
    source: chosen
    round: 2
    text: "따로 일로 (권장) — OQ3: agent 도구 목록 풀기는 새 이슈로 남기고 나중의 agent 정리 일과 묶는다"
  - id: S9
    source: chosen
    round: 3
    text: "보완 (builder·orchestrator 추천) — ST1: 지침만은 그대로, 잣대를 「질문을 지금 적을 수 있는가」로. 적을 수 있으면 막혀도 에픽(경로 예약 「없음」), 적을 수 없으면 막는 앞 에픽 · 결정 기록에 한 줄"
  - id: S10
    source: chosen
    round: 4
    text: "재분해 그대로 (권장) — OQ4: 머지 뒤 재평가가 조사 에픽의 「끝나면 다음 에픽을 올린다」 줄을 읽고 재분해 절차로 간다"
  - id: S11
    source: chosen
    round: 5
    text: "이대로 맞다 — OQ1–OQ4 · ST1 다섯 결정, 남은 열린 질문 없음"
  - id: S12
    source: chosen
    round: 6
    text: "spec 하나로 — 분해 판단: 로드맵 없이 brief 하나 · 설계 하나 · PR 하나로 #424 를 닫는다"
  - id: S13
    source: chosen
    round: 7
    text: "고친다 — 막힘 표시, 풀리면 채움 — brief 리뷰 r1: 경로 예약이 「없음」인 막힌 에픽은 범위 칸에 「막힘 — <무엇> 이 나올 때까지 시작하지 않는다」를 적어 병렬 후보에서 빼고, 막힘이 풀리면 머지 뒤 재평가가 재분해로 경로 예약을 채운다"
  - id: S14
    source: chosen
    round: 7
    text: "고친다 — 에픽 범위 칸에 적기 — brief 리뷰 r1: 결정 기록 길을 빼고, 못 적는 미정은 막는 앞 에픽이나 그 결과에 기대는 가장 가까운 에픽의 범위 「안 한다」 쪽에 한 줄로 적고 열린 질문 번호도 그 에픽에 배정한다. 템플릿 · 검사는 그대로다"
  - id: S15
    source: chosen
    round: 8
    text: "고친다 — 지휘 걸음 3 지침 — brief 리뷰 r2: 병렬 승인 게이트에 「범위 칸에 「막힘 —」 이 있는 에픽은 짝으로 고르지 않고 겹칠까 질문도 안 붙인다」 한 줄. 설계가 다룰 자리가 다섯이 된다. 상태 화면엔 여전히 「준비」 로 뜬다"
  - id: S16
    source: chosen
    round: 9
    text: "고친다 — 「안 한다」 갈래 첫머리 — brief 리뷰 r3: 「막힘 — …」 을 범위의 「안 한다」 갈래 첫머리에 적는다고 정하고, 걸음 3 도 그 갈래에서 찾는다. 템플릿 · 검사 · 생성기는 그대로 둔다"
  - id: S17
    source: chosen
    round: 9
    text: "고친다 — 걸음 3 다음 일 고르기에도 — brief 리뷰 r3: 걸음 3 의 「준비된 에픽마다 설계」 에 「범위에 「막힘 —」 이 있으면 설계를 시작하지 않는다」 한 줄을 더한다. 자리 수는 다섯 그대로이고 걸음 3 안의 줄만 하나 는다. 로드맵 안의 막힘은 의존 칸에 적는 것도 함께 안내한다"
confirm_repost_count: 0
brief_review_degradations: []
---

## 풀린 입력

~~~~
#424 이슈 해소하고 닫자
~~~~

## R1

### 지금 이해
이슈 #424 의 「이미 있는 것」·「없는 것」은 레포와 맞다. 다만 빈도 근거는 약하다 — 재분해 이력 92건 중 9건은 생성기가 넣는 「처음 로드맵」이고, 남은 83건을 제목으로 가르면 대부분이 설계 승인 뒤 경로 예약 · 브랜치 맞춤이며, 뒤에서 드러난 사실(측정 · 설계 대화 · 크기)로 에픽을 가르거나 바꾼 것은 어림으로 10건 안팎이다(test-method E4 71.5분 측정 · issue-337 E4 결정 에픽화 · conductor-economy E4/E5 가르기 등). 문제 꼴의 실제 사례는 qg-rethink 의 E5 — 조사 에픽 E4 의 결과에 기대면서 범위 · 경로 예약까지 다 잘려 있다. 기계 쪽으로는 brief 의 열린 질문(OQ)도 분해안 표의 어느 에픽에 꼭 배정돼야 하고 빠지면 FAIL 이다 — 단 조사 에픽에 배정할 수 있어서 «둘 자리가 아예 없다»는 아니다(path a).
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/roadmap_model.py#def brief_universe — §0 OQ 를 non_s 에 넣는다
- 확인 RC2 — 확인 — plugins/spec-distill/scripts/roadmap_write.py#def check_counts — 미배정이면 roadmap-table: FAIL, rc 1
- 확인 RC3 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#배정 번호 — OQ 까지 하나 이상의 에픽에 배정하라고 지시
- 확인 RC4 — 확인 — plugins/spec-distill/templates/roadmap-template.md### 에픽 — 2단계 절 다섯, 못 정한 것의 절 없음
- 확인 RC5 — 미확인 — plugins/spec-distill/scripts/roadmap_model.py#HISTORY_HEAD_RE — 파서가 절 안의 ### 만 읽는지 정규식 본문을 읽지 않았다
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#_span(lines, "## 에픽") — 생성기 · 렌더러가 절 이름을 직접 써서 범위를 자른다
- 확인 RC7 — 확인 — plugins/spec-distill/references/roadmap-ontology.md#| 로드맵 | — 로드맵 속성 넷과 갱신 길(재분해 · 로드맵 수정 PR)
- 확인 RC8 — 미확인 — plugins/spec-distill/tests/test_roadmap_model.py#roadmap-template — 테스트 목록만 받았고 단언 본문을 읽지 않았다
- 확인 RC9 — 확인 — plugins/spec-distill/references/redecompose.md### 1. 신호 — 재분해는 경계가 틀렸다는 근거로 온다(목록은 닫혀 있지 않다)
- 확인 RC10 — 확인 — plugins/spec-distill/references/conducting-manual.md#6. **머지 뒤.** — 바뀔 때만 재분해 → 승인 → 로드맵 수정 PR
- 확인 RC11 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md#### E5 — E4(흐름: 조사) 결과에 기대는 E5 가 범위 · 경로 예약까지 잘려 있다
- 확인 RC12 — 확인 — docs/superpowers/roadmaps/*/roadmap.md### 재분해 이력 — 로드맵 9 · 흐름 조사 4 · ### 92(처음 로드맵 9)
- 확인 RC13 — 확인 — plugins/spec-distill/agents/repo-researcher.md#tools: Read, Grep, Glob — agent 11개 모두 Bash 없음
- 확인 RC14 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#조사 에픽은 종류 「묶음」 — 조사 에픽 자리 있음
조사 호출 1/60 · 이 라운드 본체 직접 2

### 다음 결정
OQ1: #424 를 닫으려면 로드맵 쪽에서 무엇을 하나 · 추천: 지침만
OQ2: 후보 4 를 이 일에 넣나, 따로 떼나 · 추천: 없음 — 후보 4 는 다른 skill(context-build) 이고 무게를 사용자가 가늠할 일

### 질문
(아래 대화의 질문 원문과 같다)

### 답
→ S2 (OQ1) · S3 (OQ2) · S4 (설명 요청 — 두 답은 설명 뒤 다시 확인한다. OQ1 · OQ2 는 아직 open 으로 둔다)

### 조사 1 — coverage_mapper · R1 · 묶음 1
```yaml
derived_dimensions:
  - name: "번호 배정 불변식 — brief 의 열린 결정(OQ)을 에픽에 꼭 배정해야 하는 규칙과 「아직 못 정한 것」 의 관계"
    rationale: "에픽을 처음에 다 잡게 만드는 장치는 템플릿 절이 없다는 것보다 이 기계 검사 쪽이다. brief §0 의 OQ 번호는 brief_universe 의 non_s 에 들어가고, 분해안 표에서 하나라도 배정되지 않으면 check_counts → roadmap-table FAIL 이 된다(RC1 · RC2). SKILL 도 「모든 번호를 하나 이상의 에픽에 배정한다」 고 적는다(RC3). 그래서 질문이 또렷하지 않은 OQ 도 지금은 반드시 어느 에픽 안으로 잘려 들어간다. 후보 1(절 추가)만 하고 이 검사를 그대로 두면 새 절이 비어 있거나, OQ 를 둘 자리가 두 군데가 된다. 새 절을 배정처로 인정할지, 셈을 어떻게 할지, 졸업한 뒤 번호를 어떻게 옮길지를 정해야 한다."
  - name: "로드맵 절 하나를 더할 때 고칠 자리 — 생성기 · 파서 · 화면 · 온톨로지 · team 형식 · 락"
    rationale: "로드맵 절은 템플릿 글만이 아니다. 템플릿(RC4)의 자리표시는 roadmap_write · roadmap_render 가 채우고, roadmap_model 은 절 단위로 읽는다(RC5 · RC6). 그 밖에 roadmap-ontology 의 로드맵 속성 목록(RC7), team 형식 템플릿, 템플릿을 참조하는 테스트 9개(RC8)가 있다. 정본에 「사실마다 주인은 하나」 라 적혀 있으므로 새 절의 주인과 갱신 경로(로드맵 수정 PR 인지, 재분해 절차인지)도 정해야 한다."
  - name: "졸업 경로 — 못 정한 항목이 에픽으로 올라가는 계기와 절차의 무게"
    rationale: "후보 3은 「있는 재평가 · 재분해 자리를 쓴다」 이다. 그런데 재분해 절차의 전제는 「에픽 경계가 틀렸다는 신호」 이고(RC9), 사용자 승인과 로드맵 수정 PR 을 거친다. 머지 뒤 재평가도 「바뀔 때만」 재분해로 간다(RC10). 미리 예정된 졸업(조사가 끝나서 앞이 보이게 된 것)이 이 신호 정의에 드는지, 아니면 더 가벼운 길이 필요한지가 정해지지 않았다. wayfinder 는 이것을 「ticket 해소 → 앞의 fog 를 새 ticket 으로」 라는 기본 흐름으로 둔다(E1)."
  - name: "기준값 실측 — 재분해 가운데 뒤늦은 조사 · 비교 · 환경 확인이 원인인 비율"
    rationale: "이슈의 빈도 근거가 지금 레포와 맞지 않고, 하나는 따져 보면 아무것도 말해 주지 않는다(RC11 · RC12). 생성기가 모든 로드맵에 「### <날짜> · 처음 로드맵」 항목을 넣으므로 「모두 재분해 이력에 항목이 있다」 는 늘 참이다. 이 이슈가 막으려는 사유의 비율은 이슈 스스로 「세지 않은 것」 이라 적었다. 이 수가 후보 1–3 의 무게를 정한다."
  - name: "컨텍스트 쌓기의 실측 갈래(후보 4) — 누가 · 어떤 권한으로 · 어느 자리에서 재나"
    rationale: "조사 agent 11개의 tools 에 모두 Bash 가 없다(RC13). 그래서 「돌려 봐야 아는 사실」 은 본체만 잴 수 있다. 후보 4는 로드맵 절(후보 1–3)과 다른 skill(context-build)을 고치는 일이어서 별도 차원이다. 이 이슈 안에서 함께 닫을지, 따로 떼어 낼지도 열려 있다."
  - name: "범위 · 닫기 조건 · 판 올림"
    rationale: "사용자 요청은 「해소하고 닫자」 인데, 이슈는 후보 넷 가운데 무엇을 할지 「정하지 않았다」. 어느 묶음을 하면 닫히는지가 첫 결정이다. 후보 1–3은 plugins/spec-distill/ 아래 파일을 바꾸므로 CLAUDE.md 의 판 올림 규칙과 CHANGELOG 적기가 따라온다."
neglect_flag: false
neglected_dimensions: []
confidence: 0.75
evidence:
  - url: "https://raw.githubusercontent.com/octopus117/mattpocock-skills-adapt/main/skills/wayfinder/SKILL.md"
    supports: alternative
    claim: "wayfinder 지도의 절은 Destination · Notes · Decisions so far · Not yet specified · Out of scope 다섯이다. Not yet specified 는 「in-scope fog you can't ticket yet; graduates as the frontier advances」 이고, 「Don't pre-slice the fog into ticket-sized pieces」, 「Resolving a ticket clears the fog ahead of it, graduating whatever's now specifiable into fresh tickets」 다. 단 이것은 포크(adapt) 사본이다. 원본 레포와 이슈가 적은 판 1.3.1 은 확인하지 못했다(이 사본에는 판 표기가 없다)."
    touches: []
    decides: []
    source_kind: "third-party fork of SKILL.md"
    checked_at: "2026-12-09"
    certainty: medium
repo_claims:
  - {id: RC1, path: "plugins/spec-distill/scripts/roadmap_model.py", anchor: "def brief_universe", line: 635, claim: "brief §0 의 결정 번호(OQ)를 decision_entries 로 읽어 non_s(배정해야 할 번호 집합)에 넣는다(646행). 위험 K · RC · 웹 key 도 같은 집합에 든다.", touches: [], decides: []}
  - {id: RC2, path: "plugins/spec-distill/scripts/roadmap_write.py", anchor: "def check_counts", line: 602, claim: "non_s 가운데 분해안 표의 어느 에픽에도 없는 번호는 unassigned 가 되고, cmd_check 가 「roadmap-table: FAIL 미배정 <n>」 을 내며 rc 1 을 돌려준다(649–659행). 그래서 지금은 OQ 를 에픽 밖에 둘 길이 기계적으로 없다.", touches: [], decides: []}
  - {id: RC3, path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md", anchor: "배정 번호 — brief 에 쓸 모든 번호(확정 C · D, 열린 질문 OQ, …)를 하나 이상의 에픽에 배정한다", line: 98, claim: "분해안 표 지침이 열린 질문 OQ 까지 하나 이상의 에픽에 배정하라고 지시한다.", touches: [], decides: []}
  - {id: RC4, path: "plugins/spec-distill/templates/roadmap-template.md", anchor: "## 에픽 / ## 지휘 절차 / ## 결정 기록 / ## 재분해 이력 / ## 위험 번호표", line: 10, claim: "템플릿의 2단계 절은 에픽 · 지휘 절차 · 결정 기록 · 재분해 이력 · 위험 번호표 다섯이고, 못 정한 것을 두는 절은 없다. 이슈의 「없는 것」 첫 항목이 맞다.", touches: [], decides: []}
  - {id: RC5, path: "plugins/spec-distill/scripts/roadmap_model.py", anchor: "HISTORY_HEAD_RE / BLOCK_HEAD_RE / section_body(text, \"## 에픽\")", line: 431, claim: "에픽 블록과 재분해 이력은 각 절 안에서만 `### ` 머리를 읽는다(282 · 294 · 431–445행). 그래서 새 2단계 절 안의 `### ` 는 에픽으로 잘못 읽히지 않는다. 다만 새 절을 기계가 읽게 하려면 파서를 새로 더해야 한다.", touches: [], decides: []}
  - {id: RC6, path: "plugins/spec-distill/scripts/roadmap_render.py", anchor: "_span(lines, \"## 재분해 이력\")", line: 504, claim: "생성기와 렌더러는 절 이름을 직접 써서 범위를 자른다(`## 에픽` 457 · 471행, `## 재분해 이력` 504행, roadmap_write.py 260 · 544행). 새 절에 자리표시를 두면 이 경로를 함께 고쳐야 한다.", touches: [], decides: []}
  - {id: RC7, path: "plugins/spec-distill/references/roadmap-ontology.md", anchor: "| 로드맵 | 계획 | 레포 상대 경로 | 에픽 · 결정 기록 · 재분해 이력 · 위험 번호표 |", line: 18, claim: "온톨로지는 로드맵 속성과 각 사실의 주인 · 갱신 경로를 정본으로 적는다. 에픽 경계는 재분해 절차로, 결정 기록은 로드맵 수정 PR 로 고친다. 새 절에도 이 행과 주인 규칙이 필요하다.", touches: [], decides: []}
  - {id: RC8, path: "plugins/spec-distill/tests/test_roadmap_model.py", anchor: "roadmap-template · {{HISTORY}} · {{RISKS}} 참조", claim: "템플릿이나 그 자리표시를 참조하는 테스트가 있다: test_roadmap_model.py · test_roadmap_status.sh · test_entry_guidance.sh · test_end_gates.sh · test_decompose_surface.sh · test_control_plane.sh · test_conductor_ledger.py. 절을 더하면 이들을 다시 확인해야 한다. 이 파일들의 단언 본문은 읽지 않았다(목록만 확인).", touches: [], decides: []}
  - {id: RC9, path: "plugins/spec-distill/references/redecompose.md", anchor: "하류가 에픽 경계가 틀렸다는 신호를 내면 … 사용자 승인 뒤에만 다시 나눈다", line: 3, claim: "재분해는 「경계가 틀렸다는 근거」 를 신호로 삼고(11행 「목록은 닫혀 있지 않다」), 지휘 세션의 머지 뒤 재평가도 그 신호 자리 가운데 하나다(17행). 이슈의 「재분해는 신호가 난 뒤에만 돈다」 가 맞다.", touches: [], decides: []}
  - {id: RC10, path: "plugins/spec-distill/references/conducting-manual.md", anchor: "6. **머지 뒤.** 에픽이 머지될 때마다 남은 에픽을 재평가하고, 바뀔 때만 … 재분해 절차로", line: 16, claim: "머지 뒤 재평가가 있고, 바뀔 때만 재분해 → 사용자 승인 → 로드맵 수정 PR 로 간다. 이슈의 「이미 있는 것」 셋째 항목이 맞다.", touches: [], decides: []}
  - {id: RC11, path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md", anchor: "### E5 — 탐지 교체와 남은 기능의 처분 / 순서 이유: 교체는 재기의 결과가 있어야 설계할 수 있다", line: 75, claim: "실제 사례다. E4 가 조사 에픽(62행 「흐름: 조사」)인데, 그 결과에 기대는 E5 가 처음부터 범위 · 경로 예약까지 다 잘린 에픽으로 적혀 있다. 이슈의 문제 꼴과 같다.", touches: [], decides: []}
  - {id: RC12, path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md", anchor: "- 흐름: 조사 — 백업 기록에서 로드맵 세션을 골라 지휘 · 하위로 갈라 집계", line: 25, claim: "지금 worktree 의 숫자는 이슈와 다르다. roadmap.md 는 9개(이슈는 7개)다. 「흐름: 조사」 를 쓴 로드맵은 4개다(conductor-context-economy · framing-interview · test-method-rework · qg-rethink. 이슈는 3개). 날짜 붙은 `### ` 재분해 이력 머리는 92개(이슈는 89개)다. 9개 로드맵이 모두 「### <날짜> · 처음 로드맵」 항목을 1개씩 가지므로, 처음 로드맵을 뺀 재분해는 최대 83건이고 그것도 7개 로드맵에만 있다. artifact-dashboard 와 qg-rethink 에는 처음 항목뿐이다. 「모두 항목이 있다」 는 생성기 때문에 늘 참이다.", touches: [], decides: []}
  - {id: RC13, path: "plugins/spec-distill/agents/repo-researcher.md", anchor: "tools: Read, Grep, Glob", line: 5, claim: "spec-distill agent 11개의 tools 에 모두 Bash 가 없다(open-researcher · blind-spot-prober 등은 Read, Grep, Glob, WebSearch, WebFetch). 이슈의 「조사 agent 는 모두 읽기 전용」 이 맞다. 돌려 봐야 아는 사실은 본체만 잴 수 있다.", touches: [], decides: []}
  - {id: RC14, path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md", anchor: "조사 에픽은 종류 「묶음」에 `흐름` 「조사 — <단계 한 줄>」", line: 101, claim: "조사 에픽 자리가 있다. 이슈의 「이미 있는 것」 첫 항목이 맞다. 조사 · 측정 · 결정 같은 비설계 에픽이 있으면 선택 칸 여섯을 더해 열일곱 칸 표를 쓴다(100행).", touches: [], decides: []}
```
요약(원문): 가장 큰 발견(RC1–RC3) — 에픽을 처음에 다 잡게 만드는 것은 「절이 없다」 보다 OQ 미배정을 FAIL 로 막는 기계 검사다. 이슈 주장 검증 — 맞음: RC4 · RC9 · RC10 · RC13 · RC14 / 지금 레포와 다름: 9 / 4 / 92(이슈는 7 / 3 / 89) / 늘 참이라 근거가 못 됨: 「모든 로드맵에 재분해 항목이 있다」 / 새로 찾은 사례: qg-rethink E5(RC11). 확인하지 못한 것: RC8 테스트 7개의 단언 본문 · wayfinder 원본 레포와 판 1.3.1(포크 사본 하나만 읽음).

### 조사 2 — orchestrator · R1 · 묶음 2
- 확인 RC1 … RC14 (위 «지금 이해» 의 확인 줄 그대로)

## R2

### 지금 이해
S5 로 OQ1(지침만) · OQ2(후보 4 함께)를 확인했다. 레포 안 agent 는 15개(quality-gates 4 · spec-distill 11)이고 모두 tools 목록이 있다 — 읽기 셋만 10개, 웹 둘을 더한 것 5개, model 줄은 없다. tools 줄 · 「읽기 전용」 글을 잠그는 테스트 파일이 두 플러그인에 30개 안팎 있다. 과거 사용자 결정 하나와 닿는다 — security-reviewer 에 웹을 주지 않기로 했다(전체 소스를 읽는 agent 의 바깥 송신 걱정). 재비판 · 포화 판정 agent 의 «앞 판단을 모른 채 본다»는 넘기는 입력으로 지키는 것이라 도구를 풀어도 지침으로 남길 수 있다.
조사 호출 1/60 · 이 라운드 본체 직접 2

### 다음 결정
OQ3: agent 제약 풀기를 #424 와 함께 하나, 따로 하나 · 추천: 따로 일로

### 질문
(대화의 질문 원문과 같다)

### 답
→ S8

## R3

### 지금 이해
반대 논거 점검(ST1)을 돌렸다 — builder 추천 refined, 재검토 열림 — 전제 P1 충돌 확인 1건.
- 확인 RC15 — 확인 — plugins/spec-distill/scripts/roadmap_write.py#def check_counts — 번호가 어느 에픽 행에든 실리면 통과(합집합)
- 확인 RC16 — 확인 — plugins/spec-distill/scripts/roadmap_model.py#def field_list — 「없음」은 빈 목록, 묶음 종류도 경로 예약 「없음」 가능
- 확인 RC17 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#에픽마다 고칠 자리를 코드에서 열어 확인하고 — 모든 에픽에 경로 예약을 채우라는 지시
- 확인 RC18 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md#### E5 — 범위는 결정 목록, 미리 채워진 것은 경로 예약
- 확인 RC19 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### 2026-11-22 · E1 에서 새 형식을 기본으로 켜기와 — 다른 로드맵의 아직 없는 글에 매달린 미정
- 확인 RC20 — 확인 — docs/superpowers/roadmaps/2026-11-14-qg-epic-roadmap-intent-review-brief/roadmap.md#### 2026-11-24 · R8 에서 옆 로드맵의 과제 폴더 구조 — 아직 없는 바깥 구조에 기댄 일을 넣었다 뺌
- 확인 RC21 — 확인 — docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md#### 2026-11-22 · E4 가 E1 이 넘긴 — 실측 71.5분이 범위를 바꿈
- 확인 RC22 — 확인 — plugins/spec-distill/references/redecompose.md#2. 지금 표 — 재분해는 전용 작업 공간 브랜치에서 시작해 로드맵 수정 PR 까지
- 확인 RC23 — 확인 — plugins/spec-distill/references/conducting-manual.md#6. **머지 뒤.** — 졸업 길은 지금 재분해 하나
- 확인 RC24 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#(부재) 실측 지침 — 「실측|돌려 보|재 보|측정」 0건
웹 주장 7건은 본체가 다시 열지 않았다 — 확인 못 함.
조사 호출 2/60 · 이 라운드 본체 직접 1

### 다음 결정
ST1 게이트(유지 / 보완 / 전환 / 보류)

### 질문
(대화의 질문 원문과 같다)

### 답
→ S9

## R4

### 지금 이해
졸업 길은 지금 재분해 절차 하나(RC22 · RC23) — 전용 브랜치 → 생성기 → 로드맵 수정 PR → 사용자 머지. 걸음 6 의 재평가가 이미 그 입구다.
조사 호출 2/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ4: 졸업 길 · 추천: 재분해 그대로

### 질문
(대화의 질문 원문과 같다)

### 답
→ S10

## R5

### 지금 이해
결정 다섯(OQ1–OQ4 · ST1)이 모두 정해졌다. 손댈 곳은 spec-distill 하나.
조사 호출 2/60 · 이 라운드 본체 직접 0

### 다음 결정
열린 질문 목록 확인 · 추천: 없음 — 확인 질문

### 질문
(대화의 질문 원문과 같다)

### 답
→ S11

## audit §2 대기 줄
- 모델 판단으로 건너뜀 — 포화 판정: 지침 문단 몇 개를 더하는 작은 일이고 나누지 않는다. 결정 다섯이 모두 사용자 답으로 닫혔고 남은 열린 질문이 없다
- 모델 판단으로 건너뜀 — 맹점 조사: 지침 문단 몇 개를 더하는 작은 일이고 나누지 않는다. 반대 논거 점검(ST1)이 미정의 출처 셋과 막힌 일 · 흐린 일의 차이를 이미 드러냈다
- 모델 판단으로 건너뜀 — 재비판: 라운드 2 · 3 의 방향 지적은 본체가 인용된 코드를 직접 열어 확인하고 사용자 결정으로 보냈고, 나머지는 원문 대조가 바로 되는 글 고침이다(라운드 1 재비판은 돌았다)
- 모델 판단으로 건너뜀 — codex: codex 사용 한도가 라운드 1 에서 소진됐다(2026-12-10 17:17 해제) — 다시 불러도 같은 실패로 끝난다

## 반대 논거 기록 대기

#### ST1 — 「지침만」 vs wayfinder 의 절
- dispatch 입력: goal S1 · 전제 P1–P4(P1 · P2 · P3 orchestrator 도출, P4 S2 · S5 · S7) · 제약 S1–S8 · 열린 결정 OQ4
- builder 출력: 대화의 steelman-builder hand-back 원문 그대로(case_for_alternative · case_for_current · premise_refutation hits [P1] · premise_list_challenge (1)–(6) · recommendation refined · refined_takes · refined_drops · evidence 7 · repo_claims 10)
- 게이트-전 확인: 리포 주장 10 중 확인 10(RC15–RC24) · 웹 7건 확인 못 함 · 부착 확인 0/7 · P1 충돌은 RC19 · RC20 으로 확인 → 재검토 열림 — 전제 P1 충돌 확인 1건
- 사용자 선택: S9 — 보완

## 위험 줄 대기
