---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-23-stale-drift-cleanup-intent.md
session_id: 9fe482cf-38c6-4afb-a000-25dcc59d7454
phase: 1
coverage:
  floor:
    root_problem: {status: closed, evidence: "@S1 원문 「갈라지거나 stale한 부분 정리」 · @S3 실제 버그도 함께", reopened: 0, reopen_log: []}
    landscape: {status: closed, evidence: "@S8 기성 도구의 근거를 보고 쓰지 않기로 함", reopened: 0, reopen_log: []}
    skepticism: {status: closed, evidence: "@S13 다시 따져 볼 방향 없음(의심 trigger 0건)", reopened: 0, reopen_log: []}
    blind_spot: {status: closed, evidence: "@S7 숨은 가정과 실패 양식을 받아 안전 규칙 넷을 넣기로 함", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "@S15 @S16 @S17 @S18 — OQ1 – OQ13 모두 답함", reopened: 1, reopen_log: [{round: 5, reason: "새 결정 OQ10–OQ13 이 열렸다", conflicts_with: S13}]}
  derived:
    - {name: known_deferrals, rationale: "이미 적힌 미완 이월을 어디서 받을지", status: closed, evidence: "@S12 @S15 @S16 @S17 @S18", reopened: 1, reopen_log: [{round: 5, reason: "받는 곳이 적힌 미룸도 그 에픽의 범위 글과 어긋난다", conflicts_with: S12}]}
    - {name: irreversible_cleanup, rationale: "되돌릴 수 없는 정리의 안전 조건", status: closed, evidence: "@S5 @S9 묻지 않고 지울 범위와 목록 승인", reopened: 0, reopen_log: []}
    - {name: repair_blast_radius, rationale: "수리의 파급과 묶는 단위", status: closed, evidence: "@S6 @S10", reopened: 0, reopen_log: []}
    - {name: consumer_facing_text, rationale: "소비자에게 나가는 글과 이 레포 사본", status: closed, evidence: "@S2 @S4 동작에 맞춰 문서를 고치고 원칙 번호를 걷음", reopened: 0, reopen_log: []}
    - {name: checker_scope_drift, rationale: "검사 장치 자신의 범위가 낡음", status: closed, evidence: "@S11", reopened: 0, reopen_log: []}
    - {name: evidence_validity, rationale: "발견의 재확인 · 증거 보존 · 유효 기간", status: closed, evidence: "@S7 고치기 직전에 다시 확인하고 처분을 남김", reopened: 0, reopen_log: []}
    - {name: internal_research, rationale: "레포 주장의 처분", status: closed, evidence: "@S3 @S10 @S11 @S12 레포 주장을 영역별 에픽이 받아 처리", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 0, repo_researcher: 52, open_researcher: 1}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage-mapper, round: 1, batch: 1, changed: [OQ1, OQ2, OQ3], opened: [], summary: "coverage-mapper 차원 제안 — 주장 21개"}
    - {n: 2, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher 첫 문서와 규칙 문서 — 주장 26개"}
    - {n: 3, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher project-init 전체 — 주장 20개"}
    - {n: 4, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher quality-gates 문서와 agent — 주장 33개"}
    - {n: 5, device: repo-researcher, round: 1, batch: 1, changed: [OQ2], opened: [OQ4], summary: "repo-researcher quality-pipeline skill — 주장 28개"}
    - {n: 6, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher 문서 리뷰 엔진 — 주장 23개"}
    - {n: 7, device: repo-researcher, round: 1, batch: 1, changed: [OQ2], opened: [OQ4], summary: "repo-researcher quality-gates 스크립트 — 주장 33개"}
    - {n: 8, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher spec-distill 문서와 agent — 주장 18개"}
    - {n: 9, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher 앞단 skill — 주장 26개"}
    - {n: 10, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher 리뷰 skill 둘 — 주장 22개"}
    - {n: 11, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher 지휘 skill 과 참고 파일 — 주장 28개"}
    - {n: 12, device: repo-researcher, round: 1, batch: 1, changed: [OQ2], opened: [OQ4], summary: "repo-researcher 지휘 · 로드맵 스크립트 — 주장 27개"}
    - {n: 13, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher 앞단 · brief 스크립트 — 주장 24개"}
    - {n: 14, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher 옛 형식을 받는 길 — 주장 24개"}
    - {n: 15, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher shared 정본 — 주장 18개"}
    - {n: 16, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher tools 와 테스트 규칙 — 주장 17개"}
    - {n: 17, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [OQ8], summary: "repo-researcher quality-gates 테스트 1/2 — 주장 34개"}
    - {n: 18, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [OQ8], summary: "repo-researcher quality-gates 테스트 2/2 — 주장 32개"}
    - {n: 19, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [OQ8], summary: "repo-researcher spec-distill 테스트 1/4 — 주장 30개"}
    - {n: 20, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [OQ8], summary: "repo-researcher spec-distill 테스트 2/4 — 주장 25개"}
    - {n: 21, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [OQ8], summary: "repo-researcher spec-distill 테스트 3/4 — 주장 26개"}
    - {n: 22, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [OQ8], summary: "repo-researcher spec-distill 테스트 4/4 — 주장 33개"}
    - {n: 23, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [OQ8], summary: "repo-researcher shared 테스트 1/2 — 주장 18개"}
    - {n: 24, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [OQ8], summary: "repo-researcher shared 테스트 2/2 — 주장 31개"}
    - {n: 25, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [OQ5], summary: "repo-researcher 정의 없는 번호와 이름 — 주장 25개"}
    - {n: 26, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher 중복과 갈라진 사본 — 주장 33개"}
    - {n: 27, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher 로드맵 — 주장 21개"}
    - {n: 28, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher 기록물을 가리키는 산 글 — 주장 19개"}
    - {n: 29, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher 환경변수와 설정 키 — 주장 17개"}
    - {n: 30, device: open-researcher, round: 1, batch: 1, changed: [OQ1], opened: [], summary: "open-researcher 바깥 도구에 대한 주장 — 주장 16개"}
    - {n: 31, device: repo-researcher, round: 1, batch: 1, changed: [OQ3], opened: [], summary: "repo-researcher 열린 이슈 26개 — 주장 89개"}
    - {n: 32, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher Claude 메모리 1/2 — 주장 31개"}
    - {n: 33, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "repo-researcher Claude 메모리 2/2 — 주장 30개"}
    - {n: 34, device: repo-researcher, round: 1, batch: 2, changed: [OQ2], opened: [OQ7], summary: "repo-researcher 미룸 1/4 — 주장 19개"}
    - {n: 35, device: repo-researcher, round: 1, batch: 2, changed: [OQ2], opened: [OQ7], summary: "repo-researcher 미룸 2/4 — 주장 12개"}
    - {n: 36, device: repo-researcher, round: 1, batch: 2, changed: [OQ2], opened: [OQ7], summary: "repo-researcher 미룸 3/4 — 주장 19개"}
    - {n: 37, device: repo-researcher, round: 1, batch: 2, changed: [OQ2], opened: [OQ7], summary: "repo-researcher 미룸 4/4 — 주장 19개"}
    - {n: 38, device: blind-spot-prober, round: 2, batch: 3, changed: [OQ1, OQ2, OQ3], opened: [OQ9], summary: "숨은 가정 넷 · 실패 양식 일곱"}
    - {n: 39, device: orchestrator, round: 2, batch: 4, changed: [OQ1], opened: [], summary: "링크 수 · vulture · lychee 1차 자료 확인"}
    - {n: 40, device: repo-researcher, round: 3, batch: 5, changed: [], opened: [], summary: "표본 30건 — 맞음 24 · 일부 6 · 틀림 0, 고치는 법 9건은 바꿔야 함"}
    - {n: 41, device: repo-researcher, round: 3, batch: 5, changed: [], opened: [], summary: "표본 30건 — 맞음 26 · 일부 3 · 틀림 1, 고치는 법 5건은 바꿔야 함"}
    - {n: 42, device: repo-researcher, round: 3, batch: 5, changed: [], opened: [], summary: "최근 PR 본문에서 맡은 곳 없는 일 14건"}
    - {n: 43, device: repo-researcher, round: 3, batch: 5, changed: [], opened: [], summary: "옛 PR 본문에서 맡은 곳 없는 일 11건"}
    - {n: 44, device: orchestrator, round: 3, batch: 6, changed: [], opened: [], summary: "끊긴 상대 링크 0개 · 열린 PR 과의 겹침을 짝 테스트까지 다시 잼 · 판 파일은 모든 PR 이 고침"}
    - {n: 45, device: orchestrator, round: 3, batch: 7, changed: [], opened: [], summary: "PR 없는 진행 중 브랜치와의 겹침 · 머지 직전 판 고르기(#470)"}
    - {n: 46, device: repo-researcher, round: 4, batch: 8, changed: [], opened: [], summary: "닫힌 이슈 #337 · #268 이 받은 66건 — 끝남 42 · 사라짐 8 · #442 가 맡음 4 · 남음 12(10건은 하지 않음으로 닫은 것)"}
    - {n: 47, device: repo-researcher, round: 4, batch: 8, changed: [], opened: [], summary: "닫힌 곳이 받은 PR 본문 줄 앞 절반 — 새로 남은 일 3, 모두 낮음"}
    - {n: 48, device: repo-researcher, round: 4, batch: 8, changed: [], opened: [], summary: "닫힌 곳이 받은 PR 본문 줄 뒤 절반 256건 — 새로 남은 일 6(중간 2)"}
    - {n: 49, device: repo-researcher, round: 4, batch: 8, changed: [], opened: [], summary: "확인 못 함으로 남은 미룸 80건 — 끝남 23 · 떠 있음 28 · 가를 수 없음 8 · 끝까지 못 봄 7"}
    - {n: 50, device: repo-researcher, round: 4, batch: 8, changed: [], opened: [], summary: "고치는 법 되짚기 1/4 (67건) — 없음 45 · 테스트 13 · 설계 6 · 둘 다 3"}
    - {n: 51, device: repo-researcher, round: 4, batch: 8, changed: [], opened: [], summary: "고치는 법 되짚기 2/4 (66건) — 없음 36 · 테스트 11 · 설계 12 · 둘 다 7"}
    - {n: 52, device: repo-researcher, round: 4, batch: 8, changed: [], opened: [], summary: "고치는 법 되짚기 3/4 (39건) — 없음 18 · 테스트 3 · 설계 0 · 둘 다 18"}
    - {n: 53, device: repo-researcher, round: 4, batch: 8, changed: [], opened: [], summary: "고치는 법 되짚기 4/4 (40건) — 없음 21 · 테스트 4 · 설계 2 · 둘 다 13"}
    - {n: 54, device: orchestrator, round: 4, batch: 9, changed: [], opened: [], summary: "묶음 8 의 큰 주장 열둘을 원본에서 확인(RC49–RC60)"}
    - {n: 55, device: repo-researcher, round: 4, batch: 10, changed: [], opened: [], summary: "설계와 부딪히는 24항목의 출처 — 물을 것 1 · 걷을 때만 1 · 둘로 가름 1 · 에픽 설계에서 정함 21"}
    - {n: 56, device: repo-researcher, round: 4, batch: 10, changed: [], opened: [OQ10, OQ11, OQ12], summary: "설계와 부딪히는 37항목의 출처 — 물을 것 7(네 가지) · 에픽 설계에서 정함 25 · 그대로 둠 5"}
    - {n: 57, device: repo-researcher, round: 4, batch: 10, changed: [], opened: [], summary: "원칙 번호 전수 — 산 파일 123개 455줄, 번호를 무는 단언 29자리(docs/archive 는 뺐는데 밝히지 않음)"}
    - {n: 58, device: orchestrator, round: 4, batch: 11, changed: [], opened: [OQ13], summary: "닫힌 처분의 출처 · 열린 PR 여섯의 diff · 동작 결함과 공허 테스트 여섯의 재현(RC61–RC80)"}
    - {n: 59, device: repo-researcher, round: 5, batch: 12, changed: [], opened: [], summary: "지휘 맥락 경제 R5 로 온 일 58건 — 남음 48 · 사라짐 8 · 고쳐짐 1 · 확인 못 함 1, 지금 할 수 있음 27"}
    - {n: 60, device: repo-researcher, round: 5, batch: 12, changed: [], opened: [], summary: "옛 seed 길 — 걷힐 것 코드 약 950줄 · 테스트 약 2,000줄 남짓, raw_source · seed_review_log · 옛 이름 대응은 남김"}
    - {n: 61, device: orchestrator, round: 5, batch: 13, changed: [], opened: [], summary: "R5 로 온 일과 옛 seed 길의 핵심 주장 확인 · 재현 둘(RC81–RC91)"}
    - {n: 62, device: orchestrator, round: 5, batch: 14, changed: [], opened: [], summary: "판정 4 의 빈 곳 넷 — 새 형식 전용 수리 아홉은 E5 앞 · 재기의 뜻은 남음 · E9 는 설계만 승인 · 옮길 테스트 셋(RC92–RC99)"}
    - {n: 63, device: orchestrator, round: 6, batch: 15, changed: [], opened: [], summary: "E5 가 아직 시작 전이라 새 형식 전용 수리 아홉을 먼저 끝낼 수 있음(RC100)"}
  saturation_log:
    - {k: 1, round: 3, verdict: not_saturated, basis: "묶음 4(조사 39)가 OQ1 · OQ9 에 새 근거", gaps: ["열린 PR 과의 겹침 다시 재기", "상대 링크가 실제로 끊겼는지"], user_choice: null}
    - {k: 2, round: 3, verdict: not_saturated, basis: "묶음 5 · 6 이 결정에 닿는 새 사실을 냄", gaps: ["PR 없이 진행 중인 브랜치와의 겹침(OQ9 · OQ2 · orchestrator — 판정 1 과 같은 빈 곳)", "받는 곳이 닫힌 미룸(OQ7 · OQ4 · repo-researcher)", "고치는 법과 설계 · 테스트의 충돌(OQ6 · OQ8 · repo-researcher)", "머지 직전 판 고르기(OQ9 · OQ2 · repo-researcher)"], user_choice: S14}
    - {k: 3, round: 4, verdict: not_saturated, basis: "묶음 8 이 결정의 적용 범위를 바꾸고 새 물음(닫힌 처분을 다시 여는 기준 등)을 열었다. 묶음 9 는 새로움 없음", gaps: ["하지 않음으로 닫힌 처분의 출처와 재현(OQ7 · OQ4 · orchestrator)", "설계와 부딪히는 61항목의 묶음과 결정 출처(OQ6 · OQ8 · OQ5 · repo-researcher)", "원칙 번호를 무는 단언 전수(OQ5 · OQ8 · OQ2 · repo-researcher)", "열린 PR 의 실제 diff(OQ9 · OQ2 · OQ7 · orchestrator)", "동작 결함 재현과 변이(OQ4 · OQ8 · orchestrator)"], user_choice: null}
    - {k: 4, round: 5, verdict: not_saturated, basis: "묶음 12 가 해결된 결정의 범위를 바꿨다. 묶음 13 은 새로움 없음", gaps: ["새 형식에서만 나는 수리 아홉을 누가 받나(OQ10 · OQ7 · orchestrator)", "지울 seed 테스트가 유일한 확인인지(OQ8 · OQ12 · repo-researcher)", "seed 걷기와 E9 의 순서(OQ9 · OQ2 · OQ12 · orchestrator)", "리더 재 보기를 R5 가 받을 수 있는지(OQ11 · orchestrator)"], user_choice: null}
    - {k: 5, round: 6, verdict: not_saturated, basis: "묶음 14 가 새 형식 전용 수리 아홉의 처분과 순서를 정해 OQ10 을 바꿨다. 새 영역은 없음", gaps: ["E5 앞에 아홉을 끝낼 수 있는지(OQ10 · OQ2 · OQ9 · orchestrator)", "아홉을 하나씩 재현해 드문 경우를 가르기(OQ10 · OQ7 · orchestrator — 판정 4 와 같은 빈 곳)"], user_choice: S19}
  open_decisions:
    - {id: OQ1, text: "낡은 곳을 찾거나 고칠 때 기성 도구(링크 검사 · 안 쓰는 코드 검사)를 쓸지", dimension: landscape, status: resolved, resolved_by: S8}
    - {id: OQ2, text: "정비를 몇 개의 에픽과 PR 로 어떻게 나눌지", dimension: repair_blast_radius, status: resolved, resolved_by: S10}
    - {id: OQ3, text: "워크트리 · 브랜치 · 메모리 · 이슈를 지우거나 닫을 때 어디까지 묻지 않고 할지", dimension: irreversible_cleanup, status: resolved, resolved_by: S9}
    - {id: OQ4, text: "조사에서 나온 실제 동작 결함까지 이 로드맵이 고칠지", dimension: root_problem, status: resolved, resolved_by: S3}
    - {id: OQ5, text: "정의가 지워진 원칙 번호(Law · P · AP) 인용을 걷을지 되살릴지", dimension: consumer_facing_text, status: resolved, resolved_by: S4}
    - {id: OQ6, text: "글과 동작이 다를 때 맞는 쪽을 어떻게 정할지(모델 짐작 추천의 재확인)", dimension: root_problem, status: resolved, resolved_by: S2}
    - {id: OQ7, text: "받는 곳이 없거나 받는 에픽의 범위 글에 없는 미룸을 어떻게 정할지", dimension: known_deferrals, status: resolved, resolved_by: S12}
    - {id: OQ8, text: "공허하거나 겹치는 테스트를 어디까지 고치고 지울지", dimension: checker_scope_drift, status: resolved, resolved_by: S11}
    - {id: OQ9, text: "아직 시작하지 않은 에픽이 예약만 해 둔 파일도 기다릴지", dimension: repair_blast_radius, status: resolved, resolved_by: S6}
    - {id: OQ10, text: "여러 설계가 지휘 맥락 경제 R5 로 보낸 작은 수리를 누가 할지", dimension: known_deferrals, status: resolved, resolved_by: S15}
    - {id: OQ11, text: "비우고 이은 리더가 지휘를 잇는지 재 보기로 한 일을 할지", dimension: known_deferrals, status: resolved, resolved_by: S16}
    - {id: OQ12, text: "옛 seed 로 시작하는 길을 지금 끊을지", dimension: known_deferrals, status: resolved, resolved_by: S17}
    - {id: OQ13, text: "CLAUDE.md 첫 원칙과 부딪히는데 하지 않음으로 닫힌 끄기 변수 질문을 다시 열지", dimension: known_deferrals, status: resolved, resolved_by: S18}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "동작에 맞춰 문서를 고친다"
  - id: S3
    source: chosen
    round: 1
    text: "함께 고친다 — 조사에서 나온 실제 버그도 이 정비 로드맵에서"
  - id: S4
    source: chosen
    round: 1
    text: "번호를 걷는다"
  - id: S5
    source: chosen
    round: 1
    text: "안전한 것만 묻지 않고 — 워크트리와 머지된 로컬 브랜치"
  - id: S6
    source: chosen
    round: 2
    text: "열린 PR 의 파일만 기다린다"
  - id: S7
    source: chosen
    round: 2
    text: "넷 다 넣는다 — 고치기 전 재확인 · 설계 먼저 보기 · 지우기 전 로드맵과 브랜치까지 찾기 · 끝의 기준"
  - id: S8
    source: chosen
    round: 2
    text: "쓰지 않는다 — 링크 검사기나 안 쓰는 코드 검사기 같은 기성 도구"
  - id: S9
    source: chosen
    round: 2
    text: "목록을 보고 한 번에 승인 — Claude 메모리와 GitHub 이슈"
  - id: S10
    source: chosen
    round: 3
    text: "영역별로"
  - id: S11
    source: chosen
    round: 3
    text: "고치고, 겹치는 것은 지운다 — 쓸모가 약한 테스트"
  - id: S12
    source: chosen
    round: 3
    text: "이 로드맵이 받아 정한다 — 받는 곳이 없는 미룬 일"
  - id: S13
    source: chosen
    round: 3
    text: "없다, 이대로 간다 — 다시 따져 볼 방향이나 더 정할 것"
  - id: S14
    source: chosen
    round: 4
    text: "한 번 더 조사 — 닫힌 로드맵이 받기로 한 일 · 고치는 법과 설계 · 테스트의 충돌"
  - id: S15
    source: chosen
    round: 5
    text: "이 정비 로드맵이 받는다 — R5 로 미룬 작은 수리. 옛 형식 로드맵을 옮긴 뒤에야 할 수 있는 것만 R5 에 남긴다"
  - id: S16
    source: chosen
    round: 5
    text: "R5 의 재측정 때 함께 — 비우고 이은 리더가 지휘를 잇는지 재기"
  - id: S17
    source: chosen
    round: 5
    text: "지금 끊는다 — 옛 seed 로 컨텍스트 쌓기를 시작하는 길"
  - id: S18
    source: chosen
    round: 5
    text: "다시 열어 고친다 — 끄기 변수 표를 읽지 못했을 때의 질문 문장"
  - id: S19
    source: chosen
    round: 6
    text: "포화로 보고 종료 — 새 형식에서만 생기는 수리 9건은 에픽이 고치기 직전에 재현한다"
  - id: S20
    source: chosen
    round: 7
    text: "나눈다 — 확정 뒤 로드맵 잡기로"
  - id: S21
    source: chosen
    round: 8
    text: "지금 먼저 정리한다 — 안전한 워크트리와 머지된 로컬 브랜치. 로드맵을 기다리지 않는다"
  - id: S22
    source: chosen
    round: 8
    text: "겹치지 않으면 모두 동시에 — 로드맵이 승인된 뒤의 에픽"
  - id: S23
    source: verbatim
    round: 8
    text: "project init을 제거하는건 어때"
  - id: S24
    source: chosen
    round: 9
    text: "통째로 제거한다 — project-init 플러그인"
  - id: S25
    source: chosen
    round: 9
    text: "고친다 — 정비를 먼저 — skill 크기 줄이기 로드맵이 파일을 나누기 전에 겹치는 skill 의 정비를 끝낸다"
  - id: S26
    source: chosen
    round: 9
    text: "고친다 — 틀린 정보는 묻는다 — 「하지 않음」 으로 닫힌 항목 가운데 모델이나 사용자에게 틀린 정보를 주는 것은 목록으로 묻는다"
  - id: S27
    source: chosen
    round: 9
    text: "고친다 — 설계대로면 바로 수리 — 설계와 문서가 같은 말을 하고 코드만 다르면 버그로 보고 묻지 않고 고친다. 설계를 바꿔야 풀리는 것만 모아서 묻는다"
  - id: S28
    source: chosen
    round: 10
    text: "고친다 — 제거 기록 남기기 — 마켓플레이스의 renames 에 project-init 을 null 로 남긴다"
  - id: S29
    source: chosen
    round: 10
    text: "고친다 — 두 로드맵에서 뺀다 — 화면 글 걷기 E11 과 skill 크기 줄이기 E2 에서 project-init 에만 해당하는 일을 걷는다"
  - id: S30
    source: chosen
    round: 10
    text: "고친다 — 둘 다 그대로 정한다 — 이번에 찾은 것마다 고침 · 지움 · 이유를 적고 닫음 가운데 하나로 처리하면 정비가 끝난다. 미룬 일은 새 기능이나 큰 것만 모아 묻는다"
  - id: S31
    source: chosen
    round: 11
    text: "고친다 — 제거가 우선 — 워크트리 · 임시 폴더 정리 설계에서 project-init 안내 셋 · 판 올림 · 그 테스트를 걷고, 압축 알림 훅 설계의 project-init 설명서 수정도 걷는다. 이 레포의 안내와 quality-gates 설명서를 고치는 일은 남긴다"
  - id: S32
    source: chosen
    round: 11
    text: "고친다 — README 도 겹침 — 같은 README 를 고치는 일은 한 에픽에 묶거나 순서를 정하고, 나머지 에픽은 승인 뒤 동시에 진행한다"
  - id: S33
    source: chosen
    round: 11
    text: "열지 않음 — 결과물 리뷰의 추가 라운드"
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
갈라지거나 stale한 부분 정리 조사의 대상은 전부다 이고 전부다를 잘 보기위해 서브에이전트나 담당자를 자원 걱정없이 최대한 부르고 정비를 하도록 하자
~~~

## 문답

### 라운드 1
- Q1 물은 것: 「전부」의 범위 — 레포 파일(코드 · 테스트 · 문서)뿐 아니라 레포 밖의 상태(워크트리 · 브랜치, GitHub 이슈, 이 컴퓨터의 Claude 메모리)도 넣을까
  - 추천: 네, 모두 넣는다 · 근거: 사용자의 말(「전부다」) · 내줌: 메모리와 워크트리 정비는 PR 에 남지 않아 무엇을 바꿨는지 따로 보고해야 한다
  - 답: [추천 수락]
- Q2 물은 것: 문서와 실제 동작이 갈라졌으면 동작을 맞다고 보고 문서를 고칠까 — 승인된 설계와 동작이 다르면 버그일 수 있으니 고치지 않고 모아서 묻는다
  - 추천: 네 · 근거: 모델 짐작 · 내줌: 물을 목록이 생겨 사용자가 답할 시간이 든다
  - 답: [추천 수락]
- Q3 물은 것: 끝난 일의 설계 · 계획 · 조사 문서는 낡은 내용이 있어도 그대로 둘까 — 지금 쓰는 문서나 도구가 읽다가 틀리는 곳만 고친다(예: 형식이 깨진 로드맵)
  - 추천: 네 · 근거: 읽은 사실(R11 설계가 지난 CHANGELOG 항목을 「이력이라 그대로 둔다」고 정함) · 내줌: 49만 줄이 검색에 계속 걸려 모델이 옛 내용을 지금 사실로 읽을 위험이 남는다
  - 답: [추천 수락]
- Q4 물은 것: 조사는 전부 하되, 열린 PR 이나 진행 중인 에픽이 고치는 파일은 그 일이 머지된 뒤에 고칠까
  - 추천: 네 · 근거: 읽은 사실(열린 PR 7개 중 6개가 `plugins/spec-distill` 을 고침) · 내줌: spec-distill 쪽 정비가 늦게 끝난다
  - 답: [추천 수락]
- Q5 물은 것: 이번에는 정비만 하고, 다시 낡지 않게 하는 새 검사나 훅은 만들지 않을까
  - 추천: 네 · 근거: 사용자의 말(앞선 세션의 「장치보다 지침」) · 내줌: 시간이 지나면 다시 낡고 그때 또 정비해야 한다
  - 답: [추천 수락]
- Q6 물은 것: 이 정비를 떠올리게 한 일이 따로 있었나 — 없었다면 모델이나 사용자에게 틀린 정보를 주는 것부터, 중복이나 안 쓰는 코드는 그다음에 고친다
  - 추천: 특별한 계기는 없었고 이 순서로 한다 · 근거: 읽은 사실(`CLAUDE.md` 의 첫 원칙이 「틀린 정보를 넘기지 않는다」) · 내줌: 용량이나 줄 수가 줄어드는 효과는 늦게 보인다
  - 답: [추천 수락]

받은 답:
~~~
yes 그리고 이 로드맵의 목표가 내가 말한게 아니고 내가 말한거 탐색해서 로드맵을 만드는거야
~~~

## 뒤 단계로 넘김
- 낡은 곳을 찾을 때 기성 도구(링크 검사 · 안 쓰는 코드 검사)를 쓸지
- 정비를 몇 개의 에픽과 PR 로 나눌지 — 조사로 전체 양이 나온 뒤

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 추론: 라운드 1 의 덧붙인 말을 「이번 일의 결과물은 정비 자체가 아니라, 전부를 탐색해서 만드는 정비 로드맵이다」로 읽었다. 그래서 라운드 1 의 여섯 답은 로드맵의 에픽들이 따를 규칙으로 본다.
- 추론: 원문의 「담당자」는 따로 띄우는 herdr-core(hc) 세션, 「서브에이전트」는 Agent 도구의 하위 agent 로 읽었다. 수를 아끼지 말라는 말은 조사에 걸린다.
- 읽은 사실(기준 커밋 ae748efc0, 2026-12-23 — 표본이고 전수 조사가 아니다):
  - `README.md` 플러그인 목록에 spec-distill 이 없다. 없는 폴더 `/external_plugins` 를 소개한다. 설치 주소가 `Jeongho-K/devbrew` 인데 원격은 `jeonghok/devbrew` 다.
  - `docs/plugin-authoring.md` 는 `spec-distill:doc-recritic` 을 띄우는 자리에 intent-sync 를 든다. intent-sync 의 리뷰 라운드는 PR #475 에서 걷혔다(`docs/removed-tests.md`).
  - `Law 2` · `P12` 같은 번호를 플러그인 README 와 agent 가 인용한다. 이름에 philosoph · principle 이 든 추적 파일은 옛 계획과 설계 하나씩뿐이다.
  - `docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/roadmap.md` 는 상태 계산(spec-distill 13.5.1)에서 P1 · F1–F7 이 모두 「알 수 없음 · 로드맵 형식 깨짐」이다.
  - 기록물: `docs/archive` 42파일 · `docs/superpowers` 848파일, 합쳐 약 49만 줄.
  - 워크트리 162개(일부 locked), 로컬 브랜치 673개(origin/main 에 들어간 것 646개), 원격 브랜치 341개. `.claude/worktrees` 8.8GB · `.claude/spec-distill` 3.7GB.
  - 열린 이슈 26개. 열린 PR 7개(#495 · #497 · #503 · #504 · #506 · #507 · #508).
  - 끝나지 않은 에픽이 있는 로드맵: conductor-context-economy(E4–E6) · obvious-tradeoff-text(E6–E9) · artifact-dashboard(E1–E5) · qg-rethink(E5) · single-spec-conductor(E1) · skill-size-compaction(E1–E6).
  - 심볼릭 링크를 뺀 `plugins` · `shared` · `tools` 의 추적 파일에 내용이 같은 묶음이 16개 있다. 의도한 사본인지는 보지 않았다.
- 확인 못 함: `Jeongho-K/devbrew` 주소가 지금 레포로 넘겨지는지. 로드맵 「형식 깨짐」의 원인. 워크트리마다 지금 쓰는 세션이 있는지. 끊긴 경로 참조의 실제 수(글자로 찾으면 테스트의 가짜 경로와 다른 레포에 만들 파일의 경로가 섞인다).
- 열린 것: 워크트리 · 브랜치 · 메모리 · 이슈를 지우거나 닫을 때 어디까지 묻지 않고 할지는 정하지 않았다.
~~~~

## 조사 원문

### 조사 1 — coverage-mapper · R1 · 묶음 1
~~~~
조사 주장 계약(`research-claims.md`)은 끝까지 읽었다. 도구는 Read · Grep · Glob · Web 뿐이라 스크립트와 git 은 돌리지 않았다. 「코드로 읽음」 은 실행 확인이 아니다.

## 먼저 볼 것

1. **로드맵 「형식 깨짐」 의 원인은 한 줄이다(코드로 읽음).** `roadmap.md` 125행 `- F5 · 결정 · …` 이다. F5 는 `완료:` 칸이 없어 bundle 블록이고, 해석기는 bundle 블록의 「결정」 기록을 오류로 낸다. 오류가 하나라도 있으면 모든 블록이 「알 수 없음」 이 된다.
2. **`Jeongho-K/devbrew` 는 지금 `jeonghok/devbrew` 페이지로 열린다.** 다만 GitHub 문서에 따르면 계정 이름을 바꾼 경우 옛 이름은 누구나 가져갈 수 있고, 그 사람이 같은 이름의 레포를 만들면 넘김이 끊긴다. 계정 이름 변경이었는지는 확인하지 못했다. README 의 설치 주소라 먼저 고칠 만하다.
3. **`merged` · `dirty=0` 은 지워도 된다는 뜻이 아니다.** 머지된 워크트리 안에 머지 안 된 워크트리가 들어 있고, 무시 파일(`.claude/`)에만 있는 기록도 있다.
4. **이미 적어 두고 고치지 않은 결함의 장부를 맡은 구역이 없다.** 설계문서 62개에 `## 미룸` 절이 있다.

## 제안

```yaml
derived_dimensions:
  - name: "이미 적힌 미완 이월(설계 `## 미룸` · PR 본문 「다음에 넘길 것」)"
    rationale: "COMMON.md 가 끝난 설계의 내용을 세지 않게 해서, 그 안의 아직 열린 이월도 함께 빠진다. 받는 곳이 닫힌 이슈 · 에픽이거나 없는 행이 정비 후보다. (RC1, RC2)"
  - name: "되돌릴 수 없는 정리의 안전 조건(워크트리 · 브랜치 · 로컬 상태)"
    rationale: "겹친 워크트리, 무시 파일에만 있는 기록, 리더 상태 브랜치, 잠금 없는 진행 중 세션 때문에 머지 여부와 dirty 만으로는 가를 수 없다. OQ3 의 답이 이 조건에 달렸다. (RC3-RC7)"
  - name: "수리의 파급과 묶는 단위(판 올림 · 공유 정본 · 글자를 박은 테스트 · 열린 PR)"
    rationale: "구역은 찾기 좋은 단위이지 PR 단위가 아니다. shared 파일 하나가 두 플러그인 판을 올리고, 소개 문구 하나가 세 자리를 함께 바꾼다. (RC8, RC9)"
  - name: "소비자에게 나가는 글과 이 레포의 사본(project-init 틀 · 설치 주소)"
    rationale: "docs/git-workflow 는 project-init 틀에서 나온 글로 보이는데 둘이 이미 다르다. 첫 문서 구역과 project-init 구역이 따로 보면 이 짝을 놓친다. (RC10-RC12)"
  - name: "검사 장치 자신의 범위가 낡음"
    rationale: "없는 폴더를 훑는 검사와 CLAUDE.md 만 보는 인용 검사가 있다. 새 검사를 만들지 않기로 했으니(Q5) 있는 검사가 무엇을 못 보는지가 조사 범위를 정한다. (RC13, RC14)"
  - name: "발견의 재확인 · 증거 보존 · 유효 기간"
    rationale: "agent 30개의 결과는 겹치고 틀린 것이 섞인다. 조사 재료는 무시 폴더에만 있고, 열린 PR 7개가 머지되면 일부 발견은 사실이 아니게 된다. (RC15, RC16)"
neglect_flag: true
neglected_dimensions:
  - "이미 적힌 미완 이월"
  - "되돌릴 수 없는 정리의 안전 조건"
  - "수리의 파급과 묶는 단위"
  - "project-init 틀과 이 레포 git-workflow 문서의 짝"
  - "만드는 곳 · 읽는 곳이 없어진 추적 산출물(docs/qg-intent-answers) — Q3 의 「끝난 일의 문서」 인지 죽은 것인지 정해야 한다 (RC17)"
  - "루트 설정 파일(.gitignore · .devbrew.md · REVIEW.md · pyproject.toml) — 「첫 문서」 구역에 드는지 구역 이름만으로는 알 수 없다"
confidence: 0.8
```

## 「확인 못 함」 네 항목

| 항목 | 결과 | 근거 |
|---|---|---|
| 옛 주소가 넘겨지는지 | 지금은 넘겨진다. 계속된다는 보장은 없다 | evidence 1, 2 · RC12 |
| 「형식 깨짐」 의 원인 | 125행 한 줄. 파일을 다 읽었고 다른 위반은 못 찾았다. 묶음 파일의 `ids:` 는 다 대조하지 않았다 | RC18, RC19 |
| 워크트리마다 쓰는 세션 | 일부만. 잠금 9개가 pid 를 적지만 살아 있는지는 보지 못했다. 잠금 없음도 「안 쓴다」 의 증거가 아니다 | RC5, RC6 |
| 끊긴 경로 참조의 수 | 세지 못했다. 경로가 대부분 백틱이라 링크 검사기로는 거의 안 잡힌다 | RC14, RC20 |

## repo_claims

`.claude/survey-2026-12-23/` 경로는 추적되지 않는 조사 재료다.

```yaml
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-12-19-session-notice-delivery-design.md"
    anchor: "## 미룸"
    line: 334
    claim: "이 설계의 미룸 표는 네 행을 이슈 #492 로 넘긴다. `## 미룸` 으로 시작하는 절이 있는 설계문서는 specs 폴더에 62개다(Grep). 나머지 61개의 행이 열렸는지는 보지 않았다."
    touches: []
    decides: [OQ2]
  - id: RC2
    path: ".claude/survey-2026-12-23/prs/497.md"
    anchor: "## 다음에 넘길 것 (담당자 보고 그대로)"
    line: 91
    claim: "열린 PR #497 본문이 고치지 않고 둔 틀린 문구 · 공허한 테스트 단언을 나열한다(예: test_roadmap_status.sh 의 mut3). 설계 §8.1 의 한 문장이 한 경우에 사실과 다르다고도 적는다."
    touches: []
    decides: [OQ2]
  - id: RC3
    path: ".claude/survey-2026-12-23/worktrees.tsv"
    anchor: ".claude/worktrees/artifact-dashboard/.claude/worktrees/status-board-skeleton"
    line: 159
    claim: "merged · dirty=0 인 `artifact-dashboard`(89행) 안에 NOT-merged 인 `status-board-skeleton`(159행) · `lookout-roadmap-views`(132행)가 있다. 바깥 폴더를 지우면 안쪽 작업 폴더도 사라진다."
    touches: []
    decides: [OQ3]
  - id: RC4
    path: ".gitignore"
    anchor: "/.claude/*"
    line: 219
    claim: "레포 루트 `.claude/` 아래는 `agents/` 만 빼고 무시된다. 워크트리의 그 안 기록은 보통의 git status 에 안 나온다. 실례로 `qg-remove-intent-critic`(merged · dirty=0) 워크트리에 `.claude/qg-remove-intent-critic/ac-report.md` 가 있고, PR #497 본문은 job-guard-rework 의 `.claude/e4-plan6/` 산출물을 근거로 든다."
    touches: []
    decides: [OQ3]
  - id: RC5
    path: ".claude/survey-2026-12-23/worktrees.tsv"
    anchor: "locked claude session"
    line: 108
    claim: "잠긴 워크트리는 9개이고 사유에 세션이나 agent 이름과 pid 가 적혀 있다. `compaction-notice-hook`(152행)은 잠금이 없지만 마지막 날짜가 오늘이고, 그 브랜치는 unmerged-local.tsv 18행에 `ahead 7` 이다."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "docs/plugin-authoring.md"
    anchor: "살아 있는 세션을 「잠근 세션이 끝났다」로 읽었다"
    line: 60
    claim: "잠금 사유의 시작 시각(UTC)을 지역 시각의 ps 출력과 견줘 살아 있는 세션을 끝났다고 잘못 읽은 일이 기록돼 있다. 잠금 판정에 같은 실수를 되풀이할 수 있다."
    touches: []
    decides: [OQ3]
  - id: RC7
    path: "plugins/spec-distill/references/conductor-state-branch.md"
    anchor: "## 끝낼 때(걸음 7)"
    line: 151
    claim: "`conductor/…` 브랜치는 PR 로 머지하지 않는 리더 상태 브랜치다. 지울 때는 `conductor_branch.py delete` 가 센 수를 사용자에게 보이고 확인받게 돼 있다. 머지 안 된 로컬 목록에 7개가 있고, 일반 브랜치 정리로 지우면 이 확인을 건너뛴다."
    touches: []
    decides: [OQ3]
  - id: RC8
    path: "shared/README.md"
    anchor: "여기 파일을 바꾸면 두 플러그인 판을 함께 올린다"
    line: 35
    claim: "`shared/settings/` 의 파일을 고치면 spec-distill 과 quality-gates 의 판을 함께 올려야 한다. 구역별로 PR 을 나누면 같은 판 파일을 여러 PR 이 고친다."
    touches: []
    decides: [OQ2]
  - id: RC9
    path: "shared/tests/test_charter_citations.sh"
    anchor: "설명을 바꾸려면 이 락의 QG_DESC 도 함께 바꾼다"
    line: 270
    claim: "quality-gates 소개 문구는 plugin.json · marketplace.json · 이 테스트의 QG_DESC 세 자리를 함께 바꿔야 통과한다(앞 둘의 같음은 test_plugin_description_parity.sh 가 본다). 글 수리도 테스트 수리를 끌고 온다."
    touches: []
    decides: [OQ2]
  - id: RC10
    path: "docs/git-workflow/branch-strategy.md"
    anchor: "`git rebase`는 절대 안 됨"
    line: 91
    claim: "이 레포는 rebase 를 전면 금지한다. project-init 의 `templates/github-flow/branch-strategy.md` 80행은 「공유된 브랜치는 rebase하지 않는다」 로 좁고, 공유 전 로컬 브랜치는 각자 판단에 맡긴다. 의도한 차이인지는 확인하지 못했다."
    touches: []
    decides: [OQ2]
  - id: RC11
    path: "docs/git-workflow/pr-process.md"
    anchor: "Require status checks to pass before merging"
    line: 66
    claim: "이 레포 문서가 CI 통과 강제를 권장 설정으로 싣지만 레포에 `.github` 폴더가 없다. 61행의 「이 플러그인의 hook」 도 틀의 글 그대로라 이 문서에서는 가리키는 플러그인이 없다."
    touches: []
    decides: [OQ2]
  - id: RC12
    path: "README.md"
    anchor: "\"repo\": \"Jeongho-K/devbrew\""
    line: 15
    claim: "README 15행과 24행이 옛 주소로 설치하라고 안내한다. archive · superpowers 를 뺀 추적 파일에서 옛 주소가 나오는 곳은 이 둘뿐이라 두 줄 수리다."
    touches: []
    decides: [OQ2]
  - id: RC13
    path: "shared/entry/check_invocation_surface.py"
    anchor: "LIVE_PREFIX"
    line: 78
    claim: "호출 표면 검사가 훑는 자리에 `docs/philosophy/` 가 있지만 그 폴더는 지금 없다. shared/tests/test_invocation_surface.sh 170행은 합성 트리로 그 자리를 시험하므로 통과한다. LIVE_TOP 과 LIVE_PREFIX 에 docs/testing.md 는 없다."
    touches: []
    decides: [OQ1]
  - id: RC14
    path: "shared/tests/test_charter_citations.sh"
    anchor: "charter = [\"CLAUDE.md\"]"
    line: 72
    claim: "백틱 경로와 링크 대상이 실재하는지 보는 검사가 이미 있지만 대상 문서는 CLAUDE.md 하나다. skill 의 references 포인터는 test_skill_reference_pointers.sh 가 따로 본다. README · plugin-authoring 의 경로는 이 둘의 대상이 아니다. 한 번 쓰는 조사라면 이 추출 규칙을 다른 문서에 돌려 보는 길이 있다."
    touches: []
    decides: [OQ1]
  - id: RC15
    path: "plugins/spec-distill/references/research-claims.md"
    anchor: "4건 중 3건의 전제가 틀린 것"
    line: 39
    claim: "지난 조사에서 레포로 확인했다고 친 사실 4건 중 3건의 전제가 틀렸고, 경로는 모두 실재했다. 발견을 로드맵에 올리기 전에 반대쪽 사실을 다시 읽는 걸음이 필요하다."
    touches: []
    decides: [OQ2]
  - id: RC16
    path: ".claude/survey-2026-12-23/COMMON.md"
    anchor: "# 전수 조사 — 공통 지시"
    line: 1
    claim: "조사 지시와 재료가 git 이 무시하는 폴더에 있어 워크트리를 지우면 사라진다. 로드맵이 근거로 들 발견 목록은 추적되는 파일로 옮겨야 한다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC17
    path: "plugins/quality-gates/CHANGELOG.md"
    anchor: "남은 `docs/qg-intent-answers/` 는 지워도 된다 — 더 읽지 않는다"
    line: 214
    claim: "추적되는 `docs/qg-intent-answers/` 의 파일 10개는 만들고 읽던 기능이 걷혔고 변경 기록이 지워도 된다고 적는다."
    touches: []
    decides: [OQ2]
  - id: RC18
    path: "docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/roadmap.md"
    anchor: "- F5 · 결정 · 2026-11-25 ·"
    line: 125
    claim: "F5 는 `완료:` 칸이 없고 `묶음: F5.md` 라 bundle 블록인데 「결정」 기록이 붙어 있다. 이 줄이 형식 깨짐의 원인이다. 사용자 결정의 원문이므로 지우지 말고 받는 자리로 옮기는 수리가 맞아 보인다."
    touches: []
    decides: [OQ2]
  - id: RC19
    path: "shared/settings/roadmap_model.py"
    anchor: "블록이라 「%s」 기록을 받지 않는다"
    line: 500
    claim: "parse_roadmap 은 decision 블록이 아닌 블록의 「결정」 기록을 오류로 낸다. plugins/spec-distill/scripts/roadmap_status.py 1327행은 형식이 깨진 로드맵의 모든 블록을 「알 수 없음」 으로 낸다."
    touches: []
    decides: [OQ2]
  - id: RC20
    path: "plugins/spec-distill/README.md"
    anchor: "## Principles Instantiated"
    line: 67
    claim: "살아 있는 문서의 경로는 대부분 마크다운 링크가 아니라 백틱이다. plugins 의 md 에서 CHANGELOG 와 tests 를 빼면 백틱 경로가 든 줄은 약 208줄이고(이 README 만 77줄), 상대 경로 마크다운 링크가 든 줄은 한 자릿수다. 끊긴 수가 아니라 후보의 크기다."
    touches: []
    decides: [OQ1]
  - id: RC21
    path: "docs/plugin-authoring.md"
    anchor: "P8(Determinism Economy) 위반"
    line: 25
    claim: "저술 가이드가 P8 을 근거로 들고 11행에서 README 에 「Principles Instantiated」 절을 필수로 요구하지만, 번호를 정의하던 `docs/philosophy/` 는 지금 없다. 번호를 걷을지 정의를 되살릴지는 문구 수리가 아니라 사용자 결정이다. 진행 중인 `consumer-principles` · `principles-flow` 브랜치와 겹칠 수 있으나 내용은 보지 않았다."
    touches: []
    decides: [OQ2]
```

## evidence

```yaml
evidence:
  - url: "https://github.com/Jeongho-K/devbrew"
    supports: current
    claim: "옛 주소를 열면 jeonghok/devbrew 레포 페이지가 나온다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://docs.github.com/en/account-and-profile/concepts/username-changes"
    supports: alternative
    claim: "계정 이름을 바꾸면 레포 주소가 넘겨지지만 옛 이름은 누구나 가져갈 수 있고, 새 주인이 같은 이름의 레포를 만들면 넘김이 멈춘다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://git-scm.com/docs/git-worktree"
    supports: both
    claim: "worktree remove 는 추적 안 된 파일이나 고친 추적 파일이 있으면 --force 없이는 거절하고, 잠긴 것은 --force 를 두 번 요구한다. 무시 파일을 어떻게 다루는지는 이 문서에 적혀 있지 않다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/lycheeverse/lychee/master/README.md"
    supports: alternative
    claim: "lychee 는 pre · code 구간의 링크를 찾으려면 --include-verbatim 을 켜야 하는 것으로 읽힌다. 기본값은 문서에서 추론했다. 백틱 경로가 대부분인 이 레포에서는 기본 설정으로 얻을 것이 적다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://github.com/jendrikseipp/vulture"
    supports: both
    claim: "vulture 는 파이썬의 동적 성격 때문에 죽은 코드를 놓칠 수 있고 암묵적으로만 불리는 코드를 안 쓴다고 낼 수 있다. 검색 요약으로만 봤다. 셸과 skill 글에서 부르는 것은 파이썬만 읽는 도구로 가릴 수 없다는 것은 내 추론이다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
```

## 열린 결정에 대한 내 의견(제안)

- **OQ1:** 기성 도구는 후보를 뽑는 데 한 번만 쓰고 판정에는 쓰지 않는다. 경로는 RC14 의 추출 규칙을 넓혀 돌리는 쪽이 링크 검사기보다 맞는다.
- **OQ2:** 구역이 아니라 함께 바뀌는 파일(판 올림 단위)과 열린 PR 을 기다리는지로 나눈다. 설치 주소와 125행은 작고 독립이라 먼저 할 수 있다.
- **OQ3:** 묻지 않고 지울 후보는 다음을 모두 만족하는 것으로 좁힌다.
  - 머지됨 · dirty=0 · 잠금 없음
  - 안에 다른 워크트리 없음
  - 무시 파일에 기록 없음
  - `conductor/` 아님
  - 지우기 직전에 다시 확인함

  나머지와 이슈 닫기 · 메모리 지우기는 목록으로 묻는다.

## 못 본 것

- 돌고 있는 agent 30개의 실제 지시와 결과. 「놓친다」 는 받은 구역 이름과 COMMON.md 로만 판단했다.
- pid 가 살아 있는지, 브랜치 내용, 이슈 26개 대부분의 본문(#445 만 읽음), 열린 PR 은 #497 · #504 만 읽음.
- 설치본은 갈라지지 않았다. `~/.claude/plugins/installed_plugins.json` 의 세 플러그인 판이 레포의 plugin.json 과 같다(project-init 6.4.0 · quality-gates 19.11.1 · spec-distill 13.5.1). 이 층은 새 차원으로 올리지 않았다.
~~~~

### 조사 2 — repo-researcher · R1 · 묶음 1
~~~~
구역 「첫 문서와 규칙 문서」 조사 결과다. 항목 26개이고 읽기만 했다(고친 파일 없음). 레포 루트는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이고 아래 경로는 모두 이 루트 상대다. 테스트와 명령은 돌리지 않았다. 「통과한다 · 공허하다」 는 코드를 읽은 판단이다.

```yaml
repo_claims:
  - id: RC1
    path: "README.md"
    anchor: "플러그인 목록 (표)"
    line: 31
    claim: "플러그인 표에 quality-gates · project-init 둘만 있고 spec-distill 이 없다. 두 행의 설명도 지금 소개 문구와 다르다(qg 에 e2e · 게시 없음, project-init 에 헌장 없음)."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: ".claude-plugin/marketplace.json#plugins (셋) ; shared/tests/test_plugin_description_parity.sh (marketplace 와 plugin.json 만 견주고 README 는 안 봄)"
    fix: "표에 spec-distill 을 넣고 세 설명을 marketplace.json 문구에 맞춘다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC2
    path: "README.md"
    anchor: "Jeongho-K/devbrew"
    line: 15
    claim: "마켓플레이스 추가 주소(L15 · L24)가 Jeongho-K/devbrew 인데 이 레포의 원격은 jeonghok/devbrew 다. GitHub 이 옛 이름을 새 이름으로 넘겨 주는지는 확인하지 못했다. 넘겨 주지 않으면 첫 설치 명령이 실패한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 높음
    evidence: "본 checkout 의 .git/config#remote url (github.com/jeonghok/devbrew) ; 설치된 known_marketplaces.json 도 jeonghok/devbrew.git"
    fix: "두 자리를 jeonghok/devbrew 로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC3
    path: "README.md"
    anchor: "구조 — /external_plugins"
    line: 59
    claim: "구조 절이 없는 폴더 /external_plugins 를 든다. 실제로 있는 shared/ · tools/ · docs/ 는 빠져 있다."
    touches: []
    decides: [OQ1]
    kind: 틀린정보
    harm: 낮음
    evidence: "Glob external_plugins/** 0건 ; shared/README.md ; tools/suite/run-all.sh"
    fix: "external_plugins 줄을 지우고 shared/ · tools/ · docs/ 를 적는다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC4
    path: "README.md"
    anchor: "개발 · 검증 절 — uv run -m unittest <module>"
    line: 47
    claim: "개발 절의 테스트 명령은 파이썬 모듈 하나를 돌리는 것뿐이다. 테스트 다수는 .sh 이고 전체 스위트 명령은 .devbrew.md 의 bash tools/suite/run-all.sh 인데 README 에 없다. L54 의 「uv 없으면 degrade」 도 test_grammar_vs_markdown_it.sh 에서는 「확인 못 함(uv 없음)」 으로 끝난다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: ".devbrew.md#test_command ; tools/suite/run-all.sh ; test_grammar_vs_markdown_it.sh#L18-21"
    fix: "개발 절에 전체 스위트 명령을 먼저 적고 unittest 는 한 모듈용이라고 밝힌다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC5
    path: "README.md"
    anchor: "스킬·커맨드가 Bash로"
    line: 44
    claim: "「스킬·커맨드」 라고 쓰지만 이 레포에는 커맨드 층이 없고, 진입 표면 검사의 축 H 가 commands/ 를 금지한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/entry/check_invocation_surface.py#축 H"
    fix: "「스킬이 Bash로」 로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC6
    path: "shared/python/devbrew-python.sh"
    anchor: "DEVBREW_PYTHON_IGNORED"
    line: 110
    claim: "SessionStart 안내를 위한 4단계 갈래(L110–121)와 DEVBREW_PYTHON_IGNORED 를 읽는 훅이 없다(스크립트 주석도 그렇게 적는다). SessionStart 훅은 하나도 없고, README L40–43 과 project-init README L82–83 이 이 빈자리를 설명하고 있다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/project-init/hooks/hooks.json (PostToolUse 하나뿐) ; README.md#L40-43 ; plugins/project-init/README.md#L82-83"
    fix: "갈래와 변수를 걷고 두 README 의 설명을 줄인다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC7
    path: "docs/plugin-authoring.md"
    anchor: "doc-recritic dispatch 자리로 든 intent-sync"
    line: 27
    claim: "doc-recritic 을 띄우는 자리로 intent-sync 를 들지만 그 skill 에는 recritic · subagent_type · docreview 가 0건이다. 실제 자리는 spec-review 와 reviewing-brief 둘이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "shared/tests/model-tier-sites.tsv (doc-recritic 두 줄) ; plugins/spec-distill/skills/spec-review/SKILL.md#L525 ; plugins/spec-distill/skills/reviewing-brief/SKILL.md#L627 ; plugins/spec-distill/README.md#L94"
    fix: "intent-sync 를 reviewing-brief 로 바꾼다"
    size: 한줄
    held_by: "없음 (#506 · #508 이 같은 파일을 고친다. PR 본문에 이 문장 언급은 없고 diff 는 못 봄)"
    확신: 높음

  - id: RC8
    path: "docs/plugin-authoring.md"
    anchor: "Principles Instantiated · P8(Determinism Economy) 위반 · Laws 1–2 · Law 3"
    line: 25
    claim: "Law 1–3 과 P 번호로 규칙을 말하지만 그 정의 문서(docs/philosophy/)가 레포에 없고 CLAUDE.md 에는 원칙이 한 줄뿐이다. README 의 「Principles Instantiated」 절은 필수인데 새 저자가 무엇을 채울지 볼 곳이 없다. 같은 번호를 docs/testing.md L147, .gitignore L216, 세 플러그인 README, 실리는 skill 글도 쓴다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "Glob docs/philosophy/** 0건 ; docs/plugin-authoring.md#L11 · L25 · L33 · L34 ; plugins/quality-gates/skills/quality-pipeline/SKILL.md#L603 (P11) ; plugins/spec-distill/references/compression.md#L70 (P23) ; plugins/spec-distill/references/trivia-escape.md#L3 · L10 (P12) ; plugins/spec-distill/README.md#L69"
    fix: "번호를 걷고 뜻을 문장으로 쓰거나, 살릴 번호의 정의를 한 곳에 둔다(정할 일). 번호가 남아 있는지 보는 test_stage_prose_trim.sh L86 도 함께 본다"
    size: 중간
    held_by: "없음 (이슈 #445 는 원칙이 오가는 길이라 인접)"
    확신: 높음

  - id: RC9
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "CLAUDE.md trivia escape"
    line: 220
    claim: "지금 CLAUDE.md 에 없는 조항을 근거로 인용하는 자리가 여럿이다. 실리는 skill(qg SKILL L220 「trivia escape」), qg README L9 · L25, spec-distill README L82 · L154 · L161, 그리고 검사와 테스트 주석 · 실패 문구가 그렇다. test_changelog_integrity.sh L209 의 「CLAUDE.md 필수 조항」 은 비슷한 문장(판 올림 줄)이 남아 있어 빼도 된다."
    touches: []
    decides: [OQ1]
    kind: 틀린정보
    harm: 중간
    evidence: "CLAUDE.md (28줄, 절은 원칙 · Git Workflow · 플러그인 · 글 넷) ; shared/entry/check_invocation_surface.py#L33 ; shared/tests/test_docreview_agents.sh#L30 ; shared/tests/test_skill_cost_class_place.sh#L3 ; plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh#L42 ; plugins/quality-gates/tests/test_plain_readme.sh#L15 ; plugins/quality-gates/scripts/qg-gc.py#L45"
    fix: "인용을 지우거나 지금 규칙이 있는 자리(docs/plugin-authoring.md 등)로 바꾼다. test_charter_citations.sh 는 CLAUDE.md 가 인용한 것만 보고 반대 방향은 보지 않는다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC10
    path: "docs/git-workflow/commit-conventions.md"
    anchor: "명령형 동사 (\"add\" — \"added\" 아님)"
    line: 17
    claim: "CLAUDE.md 는 커밋 설명과 PR 본문을 한국어로 쓰라 하는데, 「상세」 로 가리킨 문서는 영어 명령형을 요구하고 예시(L25–35, L87–100)도 모두 영어다. pr-process.md L37 도 같다. docs/git-workflow/ 어디에도 한국어 규칙이 없고, PR 제목의 언어는 어느 문서도 말하지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 높음
    evidence: "CLAUDE.md#L15 ; docs/git-workflow/pr-process.md#L37"
    fix: "commit-conventions 의 설명 규칙과 예시를 한국어로 바꾸고 pr-process 에 제목 · 본문 언어를 적는다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC11
    path: "docs/git-workflow/commit-conventions.md"
    anchor: "scope — login · checkout 같은 feature 영역"
    line: 39
    claim: "scope 를 feature 영역(login · checkout)으로 설명하지만 CLAUDE.md 예시와 실제 커밋은 플러그인 · 문서 이름(qg · spec-distill · roadmap · intent)을 쓴다. pr-process.md L21 · L36 의 제목 꼴에는 scope 가 없는데 실제 PR 제목은 쓴다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "CLAUDE.md#L14-15 ; docs/git-workflow/pr-process.md#L21 · L36 ; 최근 커밋 78fedff97 · e1966699a"
    fix: "scope 보기를 이 레포의 이름으로 바꾸고 PR 제목 꼴에 (<scope>) 를 넣는다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC12
    path: "docs/git-workflow/commit-conventions.md"
    anchor: "최대 50자"
    line: 17
    claim: "제목 50자 상한을 적지만 넘는 커밋이 있고(e1966699a 의 로드맵 커밋) 훅은 길이를 보지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/project-init/hooks/post-tool-use.py#COMMIT_MSG_RE"
    fix: "상한을 걷거나 권장으로 낮춘다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC13
    path: "docs/git-workflow/pr-process.md"
    anchor: "Require linear history"
    line: 67
    claim: "기본은 merge commit(L41, CLAUDE.md L16)인데 같은 문서가 squash · rebase 표(L45–47)와 merge commit 을 금지하는 linear history 설정(L67, 선택)을 함께 싣는다. branch-strategy.md L91 은 rebase 를 금지한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "CLAUDE.md#L16 ; docs/git-workflow/branch-strategy.md#L91 ; .claude/survey-2026-12-23/issues/265.md (항목 4 — 지휘 도구는 squash 머지에서 틀린다)"
    fix: "이 레포 문서에서는 merge commit 만 남기고 표와 linear history 줄을 뺀다"
    size: 작음
    held_by: "없음 (#265 항목 4 가 인접)"
    확신: 중간

  - id: RC14
    path: "docs/git-workflow/pr-process.md"
    anchor: "Server-Side Enforcement — 이 플러그인의 hook"
    line: 61
    claim: "틀에서 그대로 옮긴 글이라 「이 플러그인」 이 무엇인지 이 문서에서 알 수 없다(훅은 project-init 의 것). L66 은 CI 의 lint · test · build 통과를 말하지만 .github/ 가 없다. 틀의 같은 줄도 같은 글이라 깔린 레포마다 모호한 지칭이 간다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/project-init/skills/project-init 의 틀 templates/shared/pr-process.md#L61 ; Glob .github/** 0건"
    fix: "「project-init 플러그인의 hook」 으로 바꾸고(틀 포함) CI 줄은 이 레포 문서에서 뺀다. 틀을 고치면 project-init 판을 올린다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC15
    path: "docs/git-workflow/pr-process.md"
    anchor: "PR 본문 틀 — Summary · Test Plan"
    line: 5
    claim: "PR 본문 틀에 docs/testing.md 가 PR 본문에 요구하는 것이 없다. testing.md 는 테스트할 자리 표(L44), 평가 요약 줄 또는 「돌리지 못했다 — 이유」(L45 · L116–117), 승인받은 표(L186)를 요구한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "docs/testing.md#L44 · L45 · L116-117 · L186"
    fix: "틀에 「테스트는 docs/testing.md 가 요구하는 표 · 평가 줄을 적는다」 한 줄을 넣는다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC16
    path: "docs/git-workflow/branch-strategy.md"
    anchor: "STOP, 브랜치 먼저 생성"
    line: 89
    claim: "틀의 새 판을 따라가지 못했다. 틀 L78 은 「생성하거나 worktree 를 만든다」 인데 이 문서에는 worktree 길이 없고, 틀 L70 의 훅 설명도 없다. L39 의 「force-push 금지는 다른 브랜치와 같다」 가 가리키는 다른 브랜치의 금지 문장도 이 문서에서 못 찾았다(이 부분만 확신 중간)."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "project-init 틀 templates/github-flow/branch-strategy.md#L70 · L78. rebase 조항 차이는 의도된 것(test_branch_strategy_rebase_clause.sh)이라 세지 않음"
    fix: "틀의 두 문장을 옮겨 온다"
    size: 한줄
    held_by: "#266 (항목 10)"
    확신: 높음

  - id: RC17
    path: "docs/git-workflow/commit-conventions.md"
    anchor: "FEAT: Add login"
    line: 99
    claim: "나쁜 예 「FEAT: Add login」 의 고친 꼴이 feat(login): add password reset 이라 내용이 달라진다. 틀은 add login page 다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "project-init 틀 templates/shared/commit-conventions.md (같은 예)"
    fix: "고친 꼴을 같은 내용으로 맞춘다(RC10 과 함께)"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC18
    path: "pyproject.toml"
    anchor: "출하 요구사항은 여전히 Python 하나다"
    line: 4
    claim: "주석은 출하 요구사항이 Python 하나라고 하지만 플러그인 의존 표는 git, gh, superpowers, mattpocock-skills, PyYAML 을 든다. 함께 적힌 「Non-goal 6」 은 어느 문서의 것인지 알 수 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/*/dependencies.md"
    fix: "주석을 「개발용 도구 설정. 플러그인 의존은 각 dependencies.md」 로 줄인다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC19
    path: ".gitignore"
    anchor: "/.claude/agents/ 예외 · .worktrees/ · .omx · reference/ · .understand-anything/"
    line: 215
    claim: "L215–220 의 .claude/agents/ 예외는 폴더도 참조도 없다. .omx(L222) · .worktrees/(L225) · .understand-anything/(L228) · reference/(L221)는 .gitignore 밖 참조가 0건이다. L17–21 의 lib/ 무시는 예외가 qg tests/lib 하나뿐이라 다른 플러그인에 새로 만든 lib/ 나 reference/ 파일이 조용히 커밋에서 빠질 수 있다(이 부분은 확신 중간)."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "Glob .claude/agents/** 0건 ; 지금 worktree 자리는 .claude/worktrees/"
    fix: "죽은 줄을 걷고 lib/ · reference/ 는 뿌리로 좁히거나 뺀다. 개인 도구 폴더(.omx 등)는 지우기 전에 쓰는지 묻는다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC20
    path: "docs/qg-intent-answers/"
    anchor: "폴더 전체 (파일 10개)"
    line: 0
    claim: "qg 의 의도 점검 단계가 19.0.0(#372)에서 지워진 뒤 읽는 코드가 없는 기록이다. 이 이름은 test_stage_words.sh 의 금지 낱말과 qg CHANGELOG 에만 나온다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "test_stage_words.sh#금지 낱말 정규식 ; plugins/quality-gates/CHANGELOG.md#19.0.0"
    fix: "docs/archive/ 로 옮기거나 지운다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC21
    path: "shared/entry/check_invocation_surface.py"
    anchor: "LIVE_PREFIX"
    line: 78
    claim: "없는 docs/philosophy/ 를 살아 있는 글 자리로 훑고, test_invocation_surface.sh L170–171 이 그 자리의 변이를 시험한다. test_governance_no_capability_caps.sh L10 과 test_law2_prose.sh L8 의 주석이 드는 docs/handoff/** 도 없다. 반대로 실제 규칙 문서 docs/testing.md 는 LIVE_TOP 에 없어 옛 이름 검사를 받지 않는다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "shared/tests/test_invocation_surface.sh#L170-171 ; Glob docs/philosophy/** · docs/handoff/** 0건"
    fix: "docs/philosophy/ 를 빼고 docs/testing.md 를 넣는다. 변이 시험도 그 자리로 옮긴다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC22
    path: "plugins/quality-gates/tests/test_law2_prose.sh"
    anchor: "AC1 — grep `allowed-tools` / `disallowed-tools` CLAUDE.md"
    line: 86
    claim: "CLAUDE.md 에 옛 문장이 없는지 보는 단언들이 대상 절이 통째로 사라진 뒤에도 남아 늘 통과한다. test_governance_no_capability_caps.sh L105–108 · L148 · L163 도 같은 꼴이다. 옛 문장이 되돌아오는 것을 막는 값은 남아 있어, 지울지는 정할 일이다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "CLAUDE.md (Law 2 · 능력 상한을 말하는 절 없음)"
    fix: "docs/testing.md 의 지우기 절차에 따라 단언을 걷거나 지금 규칙이 있는 문서로 옮긴다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC23
    path: "docs/testing.md"
    anchor: "가짜 응답 도우미"
    line: 80
    claim: "이유 문장이 떠올리는 가짜 응답 도우미(agent_stub.py)는 #352 에서 지워졌다. 규칙 자체는 유효하고 이유만 옛 것일 수 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "docs/removed-tests.md#L112"
    fix: "이유 문장을 지난 일로 고치거나 그대로 둔다"
    size: 한줄
    held_by: "없음"
    확신: 낮음

  - id: RC24
    path: "docs/plugin-authoring.md"
    anchor: "plugins/project-init/ — hooks/, templates/를 shipping"
    line: 34
    claim: "project-init 이 싣는 폴더로 skill · hooks · templates 만 들고 「skill 하나 + hooks-and-templates」 형태라 하지만 scripts/ 도 있다(devbrew-python.sh · entry_preflight.py)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/project-init/scripts/"
    fix: "목록에 scripts/ 를 넣는다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC25
    path: "shared/README.md"
    anchor: "두 락 모두 … 차등 테스트가 고를 때만 돈다"
    line: 23
    claim: "(구역 밖에서 본 것) 락이 차등 테스트가 고를 때만 돈다고 하지만 전체 스위트가 shared/tests/test_*.sh 를 모두 돌린다. L38 의 docreview 「agent 둘 · 스크립트 넷」 도 다르다. agent 는 셋(doc-critic · doc-critic-web · doc-recritic)이고 스크립트는 넷보다 많다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "tools/suite/run-all.sh#L243 ; shared/docreview/"
    fix: "문장을 고치고 개수는 적지 않는다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC26
    path: "plugins/project-init/hooks/post-tool-use.py"
    anchor: "COMMIT_MSG_RE(:33)"
    line: 588
    claim: "(구역 밖에서 본 것) 주석이 COMMIT_MSG_RE 를 33줄로 가리키지만 실제는 53줄이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/project-init/hooks/post-tool-use.py#L53"
    fix: "줄 번호를 빼고 이름만 남긴다"
    size: 한줄
    held_by: "없음"
    확신: 높음

unanswered: "옛 GitHub 이름(Jeongho-K)이 새 이름으로 넘어가는지, /plugin 화면의 메뉴 이름, NOTICE 의 원문 SHA 같은 바깥 사실은 레포로 답할 수 없다"
```

확인하고 맞았던 것:
- `marketplace.json` 의 세 소개 문구는 `plugin.json` 과 같다.
- `.devbrew.md` 의 키와 정규식은 `run-all.sh` 출력 꼴과 맞는다.
- `.python-version` 은 `requires-python` 과 맞는다.
- `docs/testing.md` 가 말하는 `run_evals.py` 의 인자 · 종료 코드 · 요약 줄은 코드와 같다. L76 의 `test_ledger_wiring.sh` 도 있다.
- `docs/plugin-authoring.md` 가 드는 설계문서 둘, 등급 이름, `--leader` 가 실제로 있다.
- 커밋 타입 11개는 훅 정규식과 같다. 브랜치 접두에서는 어긋난 곳을 찾지 못했다.

`REVIEW.md` 를 qg 가 읽지 않는 것은 이미 #277 에 있어 새 항목으로 세지 않았다.

## 못 본 것
- #506 · #508 의 `docs/plugin-authoring.md` diff 는 못 봤다(파일 목록과 본문만 봤다). #506 은 `[모델 등급] …` 줄 꼴을 일부 걷으므로 RC7 의 문단이 머지 뒤 달라질 수 있다.
- 바깥 사실: GitHub 이름 넘김(RC2), `/plugin → Discover` 화면 길(README L24), `claude plugin validate` 의 경고, `docs/testing.NOTICE.txt` 의 원문 SHA · 줄 번호, Conventional Commits 「§1」 인용, 「격리 세션에서 평가 명령이 막힌다」.
- 끝까지 읽지 않은 파일: `docs/removed-tests.md` 178–429행, qg README 261행 뒤, spec-distill README 166행 뒤. RC9 의 인용 자리는 글자 찾기로 모은 것이라 더 있을 수 있다.
- `tools/plain-language/` 와 `test_window_phrases.sh` 가 CLAUDE.md L28(화면 글은 플러그인이 정하지 않는다)과 부딪치는지는 보지 않았다.
- 이 세션에 주입된 CLAUDE.md 는 본 checkout 의 것이라 이 브랜치 파일과 다르다. 주입본은 이 브랜치에 없는 `shared/style/plain-language.md` 를 가리킨다. 조사는 브랜치 파일 기준이다.

## 이 구역 한눈에
1. 규칙 문서의 명령 · 경로 · 코드 설명은 대체로 맞다. 먼저 고칠 것은 README(플러그인 표 · 마켓플레이스 주소 · 없는 폴더)와 plugin-authoring 의 intent-sync 자리다.
2. 문서끼리 가장 크게 다른 곳은 `docs/git-workflow/` 다. project-init 틀의 영어 규칙 · 예시와 squash 안내가 남아 CLAUDE.md 의 한국어 · merge commit 규칙과 부딪친다.
3. CLAUDE.md 를 줄이고 철학 문서를 없앤 뒤, Law · P 번호와 「CLAUDE.md 의 …」 인용이 실리는 skill · README · 테스트에 가리킬 곳 없이 남았다.
~~~~

### 조사 3 — repo-researcher · R1 · 묶음 1
~~~~
경로는 모두 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup/` 기준 상대경로다. 도구가 읽기 · 검색뿐이라 테스트와 훅은 실행하지 않았다. 동작에 대한 말은 모두 코드를 읽고 낸 것이다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/project-init/hooks/post-tool-use.py"
    anchor: "check_branch_name — `shlex.quote(prefixes[0] + '/' + name_part)`"
    line: 543
    claim: "훅이 모델에게 주는 이름 바꾸기 명령은 접두만 붙이고 나머지 이름은 그대로 둔다. 대문자 · `_` · `+` 때문에 어긋난 이름이면 권한 새 이름도 같은 규칙에 어긋난다. `Bad` 에는 `git branch -m Bad feature/Bad` 를 권하고, 그대로 따르면 다음 검사에서 다시 걸려 `git branch -m feature/Bad feature/Bad` 를 권하게 된다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 높음
    evidence: "규칙은 `^(feature|fix|docs|chore)/[a-z0-9][a-z0-9.-]*$|…` 다(docs/git-workflow/branch-strategy.md#Branch Naming Pattern, 틀 셋도 소문자만). 권한 이름을 pattern 으로 다시 확인하는 코드가 없다. plugins/project-init/tests/test_post_tool_use.py 의 test_compound_bad_branch_then_commit_alerts_branch(:459) · test_named_branch_is_handled(:525) · :574 · :583 이 규칙 밖 제안을 정답으로 잠근다. EnterWorktree 이름에 `/` 가 들면 브랜치가 `worktree-a+b` 꼴이라(tests/test_post_tool_use_branch.sh:155-157) 같은 문제가 난다."
    fix: "권할 이름이 pattern 에 맞을 때만 명령을 내고, 아니면 규칙과 허용 접두만 알려 이름은 모델이 짓게 한다. 테스트 기대값도 함께 고친다."
    size: 작음
    held_by: "없음 (#267 은 이웃 문제인 worktree- 접두 안내만 다루고 「둘 다 규칙에 맞는 이름」이라고 적었다)"
    확신: 높음
  - id: RC2
    path: "plugins/project-init/hooks/post-tool-use.py"
    anchor: "모듈 docstring 「would re-fire on the retry without bound」 · validate_commit 주석 「COMMIT_MSG_RE(:33)에 **재발동**한다」"
    line: 589
    claim: "커밋 경고를 모델에게 보내지 않는 이유로 「고친 메시지로 다시 커밋하면 끝없이 다시 걸린다」를 드는데 사실이 아니다. 제안대로 `feat: <첫 줄>` 로 고치면 COMMIT_MSG_RE 에 맞아도 바로 다음 Conventional Commits 검사를 통과해 알림이 나지 않는다. 가리키는 줄 번호 `:33` 도 틀렸다(지금 53)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "같은 파일 validate_commit 의 `if CONVENTIONAL_COMMIT_PATTERN.match(first_line): return None`(:582) · COMMIT_MSG_RE 정의(:53). 같은 근거가 tests/test_post_tool_use.py#test_commit_warning_stays_in_system_message(「자기 정규식에 재발동하므로」, :745)에도 있다. 그 결과 커밋 꼴이 틀려도 모델은 알지 못한다."
    fix: "틀린 근거를 지우고, 커밋 경고를 모델에게도 보낼지 다시 정한다. 동작을 바꾸는 일이라 사용자 결정이 필요하다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "plugins/project-init/hooks/post-tool-use.py"
    anchor: "COMMIT_MSG_RE · HEREDOC_COMMIT_RE · validate_commit 의 `git\\s+merge\\s+.*--no-edit` 갈래"
    line: 53
    claim: "커밋 메시지 검사는 `git commit … -m '…'` 꼴만 본다. `git -C <dir> commit` · `-am` · `--message` · `-F` 는 조용히 지나가고, 같은 명령에 `git merge --no-edit` 이 있으면 검사 전체를 건너뛴다. README 와 SKILL 보고 글은 한계 없이 「자동 검증」이라고 말한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "plugins/project-init/README.md#설치된 Hook(「커밋 메시지 검증은 `Bash` 에서만 한다」뿐이고 브랜치 쪽 한계만 길게 적었다) · 「검증은 … 모든 Bash · EnterWorktree invocation 뒤에 발화해야 한다」 · skills/project-init/SKILL.md:304. 브랜치 쪽은 같은 까닭(명령 글자로는 못 본다)으로 실행 뒤 기록을 보는 방식으로 이미 바뀌었다."
    fix: "README 에 보는 꼴을 적거나, 커밋도 실행 뒤 HEAD 의 메시지로 본다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "Step 3 「**Release branch 명명** — \"release 브랜치 포맷?\"」"
    line: 128
    claim: "Git Flow 를 고르면 release 브랜치 이름 꼴을 묻지만 답이 쓰이는 곳이 없다. 4b 치환 표에 그 자리가 없고 틀은 `release/<version>` · `release/v<version>` 을 고정해 둔다. 「커스텀 포맷」을 골라도 만들어지는 문서는 같다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 중간
    evidence: "SKILL.md#4b: Placeholder 치환(다섯 자리뿐: SCOPE_CONVENTION · MERGE_STRATEGY · BRANCH_PREFIXES · BRANCH_PREFIX_LIST · EXTRA_PREFIX_LIST) · templates/git-flow/branch-strategy.md:43,69. tests/test_command_contract.py#test_release_label 은 선택지 글자만 잠근다."
    fix: "질문을 빼거나, 틀에 치환 자리를 두고 정규식과도 맞춘다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "docs/git-workflow/commit-conventions.md"
    anchor: "## Rules 「명령형 동사 (\"add\" — \"added\" 아님)」 · ## Scope 「**Feature 영역 기준 scope**」 · Good/Bad Examples"
    line: 17
    claim: "이 레포에 설치된 커밋 규칙은 영어 명령형 동사와 `login` · `checkout` 같은 제품 화면 scope 를 가르친다. CLAUDE.md 는 설명을 한국어로 쓰라고 하고 실제 커밋 scope 는 플러그인 · 문서 종류 이름이다. pr-process.md 의 PR 제목 규칙도 영어 동사를 요구한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "CLAUDE.md#Git Workflow 「커밋 메시지의 설명과 PR 본문은 한국어로 쓴다 … `fix(qg): 범위 경고를 쉬운 말로`」 · 최근 PR 제목 `feat(spec-distill): …` · `fix(qg): …` · `docs(roadmap): …`(.claude/survey-2026-12-23/all-prs.tsv) · docs/git-workflow/pr-process.md:37"
    fix: "설치된 두 문서의 언어 규칙 · scope 설명 · 예시를 CLAUDE.md 와 실제 관례에 맞춘다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC6
    path: "docs/git-workflow/branch-strategy.md"
    anchor: "## Rules for Claude 「STOP, 브랜치 먼저 생성」 · 「### Working in a worktree」 끝 문장"
    line: 89
    claim: "설치 뒤 바뀐 github-flow 틀의 두 자리가 이 레포 사본에 없다. main 에서 멈출 때 「하거나 worktree 를 만든다(위)」 가리킴과, 훅이 실행 뒤 무엇을 확인하는지 적은 문장이다. rebase 금지 문장의 차이와 `conductor/` 갈래는 의도한 차이라 세지 않았다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/project-init/templates/github-flow/branch-strategy.md:70,78 ↔ docs/git-workflow/branch-strategy.md:81,89. 의도한 차이의 근거는 tests/test_branch_strategy_rebase_clause.sh 와 test_post_tool_use.py#ThisRepoBranchStrategyTest."
    fix: "worktree 가리킴과 훅 문장을 사본에 옮긴다."
    size: 한줄
    held_by: "#266 (10번 항목 — worktree 가리킴만. 훅 문장은 없음)"
    확신: 높음
  - id: RC7
    path: "plugins/project-init/README.md"
    anchor: "## 아키텍처 트리"
    line: 10
    claim: "트리에 `scripts/` 폴더 전체(devbrew-python.sh · check_deps.py · entry_preflight.py)와 `dependencies.md` · `switches.md` · `tests/test_plain_init_text.py` 가 빠져 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/project-init/{scripts/*,dependencies.md,switches.md,tests/test_plain_init_text.py} 실재. 같은 README :79 · :116 · :117 이 그 파일들을 본문에서 가리킨다."
    fix: "빠진 줄을 더하거나 트리를 폴더 단위로 줄인다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "plugins/project-init/README.md"
    anchor: "## 통합 — commit-commands · superpowers 줄"
    line: 106
    claim: "다른 플러그인이 하지 않는 일을 한다고 적었다. superpowers `using-git-worktrees` 는 `docs/` 의 브랜치 이름 규칙을 읽지 않고, commit-commands 의 `/commit` · `/commit-push-pr` 에는 CLAUDE.md 를 읽으라는 말이 없다(세션에 이미 실린 CLAUDE.md 가 영향을 줄 뿐이다)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "이 기계의 설치본 ~/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/skills/using-git-worktrees/SKILL.md(docs · naming · convention 언급 0, `git worktree add \"$path\" -b \"$BRANCH_NAME\"` 만) · ~/.claude/plugins/marketplaces/claude-plugins-official/plugins/commit-commands/commands/{commit,commit-push-pr}.md"
    fix: "두 줄을 지우거나 「CLAUDE.md 가 세션에 실려 있으면 따른다」로 낮춘다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC9
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "Step 5 「hook이 `Bash` 호출에서 브랜치 이름과 commit 메시지를 자동 검증합니다」"
    line: 304
    claim: "보고 글은 훅이 `Bash` 호출에서만 돈다고 말하지만 훅은 `EnterWorktree` 뒤에도 돌아 브랜치 이름을 본다. 테스트 설명 글에도 같은 옛 사실이 남아 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/project-init/hooks/hooks.json#matcher `Bash|EnterWorktree` · tests/test_command_contract.py:154 「훅은 `Bash` 호출에만 발화하고」, 실패 글 :212"
    fix: "보고 글과 테스트 설명에 EnterWorktree 를 더한다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "plugins/project-init/tests/test_command_contract.py"
    anchor: "test_axis_b_claim_enumerates_no_more_than_the_hook_validates · _shipped_validator_subjects"
    line: 215
    claim: "「보고 글이 훅의 검사 수보다 많이 약속하지 않는다」는 확인이 `validate_*` 함수 수를 센다. 브랜치 검사가 `validate_branch` 를 버리고 `observe_branches` · `check_branch_name` 으로 옮겨 이 수는 이제 1인데 훅은 둘을 검사한다. 보고 글은 「A와 B」 꼴이고 테스트는 ` + ` 로만 쪼개므로 묶음이 늘 1이라, 지금 문장으로는 틀린 약속을 잡지 못한다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "hooks/post-tool-use.py 에 `validate_` 로 시작하는 함수는 validate_commit 하나 · tests/test_post_tool_use.py:231 이 validate_branch 부재를 잠근다 · SKILL.md:304 에 ` + ` 없음"
    fix: "축 B 를 지우고(축 A · C · D 는 남는다), 지운다면 docs/removed-tests.md 에 적는다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC11
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "「`@AGENTS.md` (R-pointer 통과)」 · 「C5 — 기존 R1 size 룰 자기 준수」 · 「AC16 정규화 절차 … 준용」"
    line: 237
    claim: "SKILL 이 이미 지운 docs-lint 훅의 규칙(R-pointer · R1 size)을 있는 것처럼 가리킨다. 설치본에 실리지 않는 옛 설계의 번호(NG7 · AC2 · AC3 · AC7 · AC10 · AC14 · AC16 · AC22 · C5 · C6 · C7 · C9 · §6)도 본문에 남아 있어 읽는 모델이 찾을 곳이 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/project-init/CHANGELOG.md#[3.0.0] Removed 「hooks/docs-lint.py … R1 크기 · … 포인터 drift」 · 자리: SKILL.md:78,136,152,156,164,171,180,231,236,237,250,252,269,274,285. 훅 주석의 `C16` · `N1`(post-tool-use.py:557,589,670)도 같다."
    fix: "규칙 이름 대신 뜻(「정규화하면 `@AGENTS.md` 한 줄」 · 「25줄 안」)만 남기고 번호를 지운다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "plugins/project-init/README.md"
    anchor: "## Principles Instantiated 「다음 devbrew 법칙·원칙을 인스턴스화합니다」 — Law 1 · Law 3 · minimal pointer pattern"
    line: 121
    claim: "Law 1 · Law 3 를 설명하는 곳이 지금 레포에 없다. `docs/philosophy/` 가 없고 CLAUDE.md 에도 Law 가 없는데, README 와 SKILL(「Law 1 게이트」)은 그 이름에 기대 말한다. quality-gates · spec-distill README 와 docs/plugin-authoring.md 도 같다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "Glob docs/philosophy/** 0건 · CLAUDE.md#원칙(항목 하나, Law 없음) · docs/plugin-authoring.md:11 「필수 — \"Principles Instantiated\" 섹션 포함」, :33-34 · shared/entry/check_invocation_surface.py:78 은 없는 `docs/philosophy/` 를 아직 훑는 자리로 든다 · project-init/tests/test_plain_init_text.py#test_principles_heading_is_the_canonical_one 이 제목을 잠근다."
    fix: "Law 이름을 계속 쓸지 레포 전체에서 한 번 정한다(정의를 한 곳에 두거나 이름을 걷거나). project-init 만 따로 고치지 않는다."
    size: 중간
    held_by: "없음"
    확신: 높음
  - id: RC13
    path: "plugins/project-init/README.md"
    anchor: "## 설치된 Hook 끝 항목 「사전 검사 스크립트(`scripts/entry_preflight.py`)나 `python3` 가 없으면 플랫폼이 호출을 끊는다」"
    line: 117
    claim: "진입 skill 의 사실이 훅 설명의 하위 항목으로 들어가 있어 훅 이야기로 읽힌다. 훅은 `entry_preflight.py` 가 없어도 돌고 Python 이 없으면 끊기지 않고 건너뛴다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "hooks/post-tool-use.py#retired_notice(예외면 None) · tests/test_post_tool_use.py#test_table_unreadable_no_suffix 의 「entry_preflight.py 없음」 · scripts/devbrew-python.sh 끝 `exit 0`"
    fix: "그 줄을 Prerequisites 의 「skill 의 셸 실행」 옆으로 옮긴다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC14
    path: "shared/python/devbrew-python.sh"
    anchor: "「# ── 4. … 안내는 SessionStart 에서만」 · DEVBREW_PYTHON_IGNORED · PLUGIN/HOOK 변수"
    line: 110
    claim: "Python 을 못 찾았다는 안내는 `SessionStart` 훅에서만 나가는데 그런 플러그인 훅이 없어 닿지 않는 갈래다. 무시한 경로를 담는 `DEVBREW_PYTHON_IGNORED` 를 읽는 곳도 테스트뿐이다. 파일과 README 둘이 그 사실을 스스로 밝히고, test_python_floor.sh 의 A8 · A14 와 A9 일부가 이 갈래를 잰다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "플러그인 hooks.json 은 plugins/project-init/hooks/hooks.json 하나이고 PostToolUse 만 있다 · README.md:40-43 · plugins/project-init/README.md:82 · shared/tests/test_python_floor.sh:187-207,218-234,263-295"
    fix: "안내 갈래와 환경변수를 테스트와 함께 걷거나, 실제로 도는 자리(PostToolUse)에서 한 번 알릴지 정한다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC15
    path: "plugins/project-init/hooks/post-tool-use.py"
    anchor: "def get_branch_pattern"
    line: 306
    claim: "훅 본체는 `read_branch_rule` 만 쓰고 `get_branch_pattern` 은 부르지 않는다. 부르는 곳은 테스트 둘뿐이다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins 전체 검색 — tests/test_post_tool_use.py(:123–186)와 tests/test_branch_prefix_templates.py:93 만 부른다. spec-distill 의 test_conductor_branch.py:216 은 이미 read_branch_rule 을 쓴다."
    fix: "테스트를 read_branch_rule 로 옮기고 함수를 지운다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC16
    path: "plugins/project-init/tests/test_no_write_matcher_hooks.sh"
    anchor: "A1/A2 python 블록 · A3 「docs-lint.py 부재」"
    line: 9
    claim: "쓰기 도구에 훅이 걸리지 않는지를 두 테스트가 잰다. spec-distill 쪽은 레포 전체를 허용 목록으로 보고, 이쪽은 금지 목록이라 `.*` · `Edit.*` 같은 꼴을 놓쳐 더 약하다. A3 은 지운 파일이 없는지만 보는데, 등록되지 않은 파일은 훅으로 돌지 않는다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh#SAFE_TOOLS · 같은 파일 주석 「denylist 판정에서는 '*' '.*' … 여섯 철자가 전부 GREEN 이었다(실측)」 · 정의역 `plugins/*/hooks/hooks.json`"
    fix: "project-init 쪽을 지우고 docs/removed-tests.md 에 적는다(README 트리 줄도). 지우기 승인이 필요하다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC17
    path: "plugins/project-init/templates/shared/pr-process.md"
    anchor: "## Server-Side Enforcement 「**이 플러그인의 hook은 client-side 검증만**」 · 「**Require linear history** (선택) — merge commit 금지」"
    line: 61
    claim: "사용자 레포에 깔리는 문서가 이름 없이 「이 플러그인」이라고 해 무엇을 가리키는지 알 수 없다. 기본 합치기가 merge commit 이어도 「merge commit 금지」 설정을 (선택) 권장 목록에 그대로 싣는다. 이 레포 설치본도 같다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "docs/git-workflow/pr-process.md:41 「Default: **merge commit**」 ↔ :67 · :61. CLAUDE.md 「PR: merge commit」"
    fix: "「project-init 플러그인의 훅」으로 쓰고, linear history 줄에 「기본이 squash · rebase 일 때」를 단다. 틀과 설치본 둘 다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC18
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "# project-init 첫 문장 「프로젝트의 CLAUDE.md와 docs/ 파일을 생성한다」"
    line: 41
    claim: "첫 문장은 CLAUDE.md 를 만든다고만 하는데, 본문의 기본 길은 AGENTS.md 에 내용을 쓰고 CLAUDE.md 는 한 줄로 그것을 가리키게 한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "같은 파일 Step 4 「**AGENTS.md를 canonical content source로**」(:200) · README.md:54-55"
    fix: "「AGENTS.md(와 그것을 가리키는 CLAUDE.md)와 docs/」로 고친다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC19
    path: "plugins/project-init/templates/git-flow/branch-strategy.md"
    anchor: "「소문자 + 숫자 + 하이픈만 허용.」"
    line: 35
    claim: "같은 줄이 「하이픈만 허용」이라 하고 바로 뒤에 dot 도 된다고 한다. 정규식은 dot 을 받고, 다른 두 틀은 「+ dot만 허용」으로 적혀 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "templates/github-flow/branch-strategy.md:15 · templates/trunk-based/branch-strategy.md:16 · 같은 파일 정규식 `[a-z0-9.-]*`"
    fix: "「+ dot」을 더한다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC20
    path: "README.md"
    anchor: "## 플러그인 목록 · ## 구조 「`/external_plugins`」"
    line: 31
    claim: "(구역 밖에서 본 것) 레포 README 의 플러그인 표에 spec-distill 이 없다. 구조 절이 말하는 `external_plugins` 폴더도 이 트리에 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: ".claude-plugin/marketplace.json 의 plugins 셋(quality-gates · project-init · spec-distill) · Glob external_plugins/** 0건"
    fix: "spec-distill 행을 더하고 없는 폴더 줄을 지운다."
    size: 한줄
    held_by: "없음"
    확신: 높음
unanswered: "테스트가 지금 통과하는지와 훅의 실제 출력은 돌려 보지 못했다"
```

**결함이 아니라고 확인한 것**
- **해석기 사본:** `plugins/project-init/scripts/devbrew-python.sh` 는 `copy-of:` 줄 하나를 빼면 정본 `shared/python/devbrew-python.sh` 와 같다(두 파일을 읽어 견줌). `shared/tests/test_copy_of_contract.sh` 가 바이트로 대조한다.
- **`switches.md`:** README 표와 행이 같고, 훅의 `retired_notice` 가 그 표를 실제로 읽는다.
- **소개 문구:** `plugin.json` 과 `marketplace.json` 이 같다.
- **틀 파일:** 13개 모두 SKILL 4a · 4e 가 읽는다. 부르는 곳 없는 파일은 없다.
- **이미 맡은 PR:** 열린 PR 본문 · 파일 목록에서 `plugins/project-init/**` · `docs/git-workflow/*` 를 고치는 것은 찾지 못했다.

## 못 본 것
- `plugins/project-init/CHANGELOG.md` 는 358줄까지만 읽었다. 그 뒤는 지난 판이라 검색만 했다.
- `shared/tests/test_python_floor.sh` 는 300줄까지만 읽었다.
- `shared/tests/test_copy_of_contract.sh` 와 `test_governance_no_capability_caps.sh` 는 검색 결과만 봤다.
- RC1 에서 이름을 바꾼 뒤 다시 알림이 나는 것은 코드로 따라간 결과다. 실제 레포에서 재현하지 않았다.
- RC8 은 이 기계에 깔린 판(superpowers 7.0.2 등) 기준이다. 다른 판은 보지 않았다.
- EnterWorktree 뒤에 훅이 실제로 불리는지는 README 도 재지 않았다고 적었고, 나도 확인하지 못했다.
- README 의 「16+ 벤더 자동 인식」은 바깥 사실이라 확인하지 않았다(확신: 낮음).

## 이 구역 한눈에
- 가장 급한 것은 훅이다. 규칙에 또 어긋나는 브랜치 이름을 모델에게 권하고(RC1), 커밋 경고를 모델에게 숨기는 근거가 틀렸다(RC2).
- 틀과 이 레포 설치본은 거의 같다. 설치된 커밋 · PR 규칙이 CLAUDE.md 의 한국어 규칙 · 실제 scope 와 갈라졌고(RC5), Git Flow 의 release 질문은 답이 버려진다(RC4).
- 해석기 사본은 정본과 같다. 나머지는 지운 docs-lint · Law · 옛 설계 번호를 가리키는 글과 README 의 작은 어긋남이다.
~~~~

### 조사 4 — repo-researcher · R1 · 묶음 1
~~~~
구역 「quality-gates 문서와 agent」 조사 결과다. 읽기 · 검색만 했고 테스트나 스크립트는 돌리지 않았다. 기준은 quality-gates 19.11.1 이고, `id` 는 임시값이다.
레포 루트: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` (아래 path 는 모두 여기 기준)

```yaml
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/README.md"
    anchor: "「(CLAUDE.md 축 C 한계)」 · 「CLAUDE.md 상태 글머리 ②」"
    line: 9
    claim: "README 9 · 25행과 살아 있는 코드 · skill 이 CLAUDE.md 에 더는 없는 조항을 근거로 든다. 지금 CLAUDE.md 는 28줄이고 절이 원칙 · Git Workflow · 플러그인 · 글 넷뿐이다."
    touches: []
    decides: [OQ1]
    kind: 틀린정보
    harm: 중간
    evidence: "CLAUDE.md#전문(28줄). 같은 뿌리: plugins/quality-gates/skills/quality-pipeline/SKILL.md:220 「CLAUDE.md trivia escape」 · plugins/quality-gates/scripts/qg-gc.py:45 「CLAUDE.md 가 금하는 열거」 · shared/codex/runner_common.sh:65 과 plugins/quality-gates/scripts/runner_common.sh:66 「Loud logging을 동반한 graceful degradation」 · plugins/quality-gates/tests/spike/test_codex_json_extraction.sh:23 · shared/codex/detect_codex.sh:31,49 과 shared/tests/test_copy_of_contract.sh:1164 「CLAUDE.md:48」(48행이 없다). 구역 밖 후보(검색 줄만 봄): shared/docreview/scripts/docreview_route.py:600,764,876,923 · tools/adjudication/check_wiring.py:92,121,218,553 · shared/entry/check_invocation_surface.py:33 · shared/tests/test_adjudication_wiring.sh:32 · shared/tests/test_docreview_agents.sh:30 · shared/tests/test_skill_cost_class_place.sh:3"
    fix: "인용을 지우고 이유만 남기거나, 지금 그 규칙이 있는 문서로 바꾼다. 파일은 있고 조항만 없어서 경로만 보는 링크 검사기로는 잡히지 않는다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC2
    path: "plugins/quality-gates/README.md"
    anchor: "## Principles Instantiated — 「다음 devbrew 법칙·원칙을 인스턴스화합니다」"
    line: 7
    claim: "9–65행이 Law 1/2/3 · P2/P4/P5/P8/P12/P14/P17/P18/P21/P22/P23 · AP5/AP9 · LD3/LD5/LD7 · C4/C6/C66 · G3 를 정의된 원칙처럼 부르지만, 이 번호를 정의하는 살아 있는 문서를 찾지 못했다. 저술 가이드는 여전히 이 절을 필수로 요구한다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 중간
    evidence: "docs/philosophy/** Glob 0건 · CLAUDE.md#원칙(항목 하나, 번호 없음) · docs/plugin-authoring.md:11 「필수 — Principles Instantiated 섹션 포함」, :25 「P8 위반」, :33-34 「Laws 1–2」 「Law 3」 · docs/testing.md:147 「Law 2」 · plugins/quality-gates/tests/test_plain_readme.sh:15 가 제목을 잠근다 · quality-pipeline/SKILL.md:603 도 「P11 … 철학」 을 든다"
    fix: "번호를 걷고 문장만 남길지, 정의를 되살릴지 먼저 정해야 한다. 걷으면 저술 가이드 11행과 제목 락도 함께 고친다."
    size: 큼
    held_by: "#445(원칙을 어디에 둘지 — 이 README 절을 직접 다루는지는 확인 못 함)"
    확신: 높음

  - id: RC3
    path: "plugins/quality-gates/README.md"
    anchor: "「세션 폴더는 `/quality-gates:quality-pipeline` 시작마다 `setup-qg.sh` 가 지우고 다시 만들며」"
    line: 121
    claim: "이 말은 늘 맞지 않는다. 앞 실행이 판정 전에 끊겼거나 문서 비평이 먼저 폴더를 만들었으면, setup 이 `--ensure` 길로 폴더를 그대로 두고 끝나며 TTL GC 도 돌리지 않는다. 545행은 「`result.md` 를 빼고 … 지운다」 고 적어 551행과도 어긋난다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/quality-gates/scripts/setup-qg.sh:267-271(result.md 가 있으면 exit 0) · :306(GC 는 그 뒤) · quality-pipeline/SKILL.md:80-81,87-90(다시 만드는 것은 result.md 에 `## 판정` 이 있을 때뿐). 같은 말을 하는 자리: README.md:16,121,328,449,551 · skills/quality-pipeline/references/state-file-format.md:83,90 · setup-qg.sh:96(--reset 안내) · :100(--gc 안내)"
    fix: "「끝난 실행의 폴더는 다시 만들고, 끊긴 실행이나 문서 비평이 만든 폴더는 이어 쓰며 실행 파일만 지운다. 그때는 GC 가 돌지 않는다」 로 고친다. setup-qg.sh 의 두 안내는 모델에게 가는 글이라 함께 고친다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC4
    path: "plugins/quality-gates/README.md"
    anchor: "「`both` · `review` · `runtime` · `--skip-runtime` 은 제거됐다 — 한 줄 공지 후 그대로 진행한다」"
    line: 325
    claim: "RC3 의 `--ensure` 길에서는 공지가 나오지 않는다. 공지 코드가 그 조기 종료 뒤에 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/scripts/setup-qg.sh:270(exit 0) 과 :324-326(공지)"
    fix: "공지를 조기 종료 앞으로 옮긴다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC5
    path: "plugins/quality-gates/README.md"
    anchor: "`DEVBREW_QUALITY_GATES_GC_VERBOSE`: 「GC sweep 진단을 stderr로」"
    line: 450
    claim: "실제로는 GC 요약이 stdout 으로 나온다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/scripts/qg-gc.py:13 · :117"
    fix: "stderr 를 stdout 으로 고친다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC6
    path: "plugins/quality-gates/README.md"
    anchor: "### Tuning knobs"
    line: 445
    claim: "문서 비평의 라운드 상한 변수 `DEVBREW_QUALITY_GATES_CRITIQUE_MAX_ROUNDS`(기본 5)가 목록에 없다. README 는 상한이 있다고만 하고(15 · 165행) 변수 이름은 적지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "plugins/quality-gates/scripts/artifact_max_rounds.sh:6"
    fix: "Tuning knobs 에 한 줄 더한다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC7
    path: "plugins/quality-gates/README.md"
    anchor: "### Kill switches (보안 컨트롤) — 「아래는 source-of-truth 인벤토리」"
    line: 475
    claim: "끄기 변수 목록이 둘이고 내용이 다르다. 사전 검사가 실제로 읽는 표는 `switches.md` 이고 「끄는 길」 표가 그 사본인데, 정본이라고 적힌 쪽은 은퇴 변수 여섯이 빠진 다른 표다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "shared/entry/entry_preflight.py#table_path · read_table(TABLE_FILE = switches.md) · plugins/quality-gates/switches.md · README.md:425-437 과 :502-522"
    fix: "「정본은 switches.md, 아래는 변수별 자세한 동작」 으로 고친다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC8
    path: "plugins/quality-gates/switches.md"
    anchor: "표 — `DEVBREW_QUALITY_GATES_DISABLE_SPEC_CONFORMANCE` 없음"
    line: 0
    claim: "README 512행은 이 변수를 제거된 끄기 변수로 싣지만 `switches.md` 와 「끄는 길」 표에는 없다. 그래서 켜 두어도 다른 은퇴 변수와 달리 진입 첫머리에 「더 듣지 않는다」 줄이 나오지 않고, codex 러너의 stderr 한 줄로만 알려진다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "shared/entry/entry_preflight.py#switch_lines(표의 행만 본다) · plugins/quality-gates/scripts/run_codex_reviewer.sh:182-184 · README.md:439"
    fix: "switches.md 와 README 표에 은퇴 행을 더하고 러너의 알림을 걷거나, 알림이 갈리는 까닭을 적는다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC9
    path: "plugins/quality-gates/README.md"
    anchor: "「끄면 skill 과 훅이 함께 꺼지고 새 세션부터 먹는다」"
    line: 418
    claim: "같은 README 의 120행 「없음」(설치된 Hook)과 407행 「이 플러그인에는 훅이 없어」 와 어긋난다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/quality-gates/README.md#설치된 Hook"
    fix: "「skill 이 꺼지고」 로 고친다. 다른 플러그인 README 에도 있는 공통 문장인지, 락이 있는지 먼저 본다(확인하지 않았다)."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC10
    path: "plugins/quality-gates/README.md"
    anchor: "## 구조 — 파일 트리"
    line: 69
    claim: "트리가 있는 파일을 많이 빠뜨린다. 판정을 내는 `verdict.py`, 합성기, codex 러너, e2e 스크립트처럼 본문이 여러 번 부르는 파일도 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "scripts/ Glob 대조. 빠진 것: angles.py · artifact_branch_guard.sh · artifact_change_signal.sh · artifact_commit.sh · artifact_max_rounds.sh · artifact_path_auth.py · artifact_stagnation.py · build_artifact_codex_prompt.py · check-review-scope.sh · classify_artifact_target.py · codex-killswitch.conf · codex_prompt_common.py · combine-tips.sh · e2e-state.sh · extract_codex_artifact_yaml.py · gc_common.py · gen_files.py · qg_nonce.py · resolve-topic.sh · review_batches.py · run_artifact_codex_reviewer.sh · run_codex_reviewer.sh · runner_common.sh · synthesize_artifact_findings.py · synthesize_findings.py · verdict.py · with-suite-lock.sh · 링크(model_tier.py · check_deps.py · entry_preflight.py 등). 스크립트 밖: references/e2e.md · references/workspace-convention.md · dependencies.md · switches.md · CHANGELOG.md. Glob 이 링크를 건너뛰므로 이 목록은 하한이다."
    fix: "폴더 단위 설명으로 줄이거나 파일 목록을 걷는다. 손으로 다 채우면 다시 낡는다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC11
    path: "plugins/quality-gates/README.md"
    anchor: "codex_findings_to_yaml.py — 「--emit-keys default|design」"
    line: 96
    claim: "값이 하나 더 있다. 지금은 `default` · `design` · `docreview` 셋이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/codex/codex_findings_to_yaml.py:287-292"
    fix: "`docreview` 를 더하거나 괄호 설명을 지운다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC12
    path: "plugins/quality-gates/README.md"
    anchor: "「로컬 결과(`result.md`)가 세션 폴더 마커 · GC mtime anchor 이고」"
    line: 26
    claim: "GC 는 `result.md` 의 시각만 보지 않는다. 폴더 자신과 그 아래 모든 항목 가운데 가장 새 mtime 을 쓴다. 마커라는 말은 맞다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/gc/gc_common.py#folder_mtime_ns (scripts 쪽은 gc_common.py:124-155)"
    fix: "「GC mtime anchor」 를 지운다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC13
    path: "plugins/quality-gates/README.md"
    anchor: "「cwd 재계산은 frontmatter Forbidden + grep-anchored drift guard 로 mechanically 차단」"
    line: 24
    claim: "금지는 frontmatter 가 아니라 agent 본문의 `## Forbidden` 절에 있다. 본문 지시라서 기계가 막는 장치도 아니다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/agents/security-reviewer.md#Forbidden"
    fix: "「agent 본문의 Forbidden 절과 grep 테스트」 로 고친다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC14
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "「Layer 1 isolation … is now provided by SKILL.md narrow Bash allowlist (this script path only)」"
    line: 15
    claim: "그런 허용 목록은 없다. quality-pipeline SKILL 의 `allowed-tools` 는 `entry_preflight.py` 한 줄뿐이다. 없는 보안 장치를 있다고 적은 주석이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/quality-gates/skills/quality-pipeline/SKILL.md:15-16"
    fix: "Layer 1 문장을 지우고 실제 격리(read-only 샌드박스 · 별도 프로세스)만 남긴다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC15
    path: "plugins/quality-gates/agents/security-reviewer.md"
    anchor: "description 「Phase 1 of the qg review pipeline」 · 본문 「review pipeline Phase 1」"
    line: 3
    claim: "파이프라인에 Phase 가 없다. 지금 이름은 Step 3 의 보안 각도다. 3행과 25행 둘 다 그렇고, qg 의 agents · references · scripts · skills 에서 `Phase <숫자>` 는 이 둘뿐이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "Grep 「Phase [0-9]」 2건 · quality-pipeline/SKILL.md 의 Step 구성"
    fix: "「Phase 1」 을 「보안 각도」 로 바꾼다."
    size: 한줄
    held_by: "없음(#430 은 같은 agent 의 tools 목록)"
    확신: 높음

  - id: RC16
    path: "plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md"
    anchor: "`## 게시` 절에 올 수 있는 줄 목록"
    line: 75
    claim: "`failed: <사유>` 줄이 목록에 없다. 게시 펜스는 `failed:` 줄도 result.md 에 적는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "quality-pipeline/SKILL.md:1594 · README.md:34 (`failed: gh-unavailable` · `gh-unauthenticated` · `no-origin`)"
    fix: "`failed: <사유>` 를 목록에 더한다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC17
    path: "plugins/quality-gates/dependencies.md"
    anchor: "의존 표 (codex · curl · pgrep/ps · 브라우저 MCP 행 없음)"
    line: 0
    claim: "README 402행은 의존마다 없을 때의 동작이 이 문서에 있다고 하지만, README 409행이 드는 `curl` · `pgrep`/`ps` · 브라우저 MCP 와 선택 의존인 codex 의 행이 없다. codex 는 README 「사전 요건」 에도 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "README.md:402,409 · README.md:206 「항상 시도. 없으면 공시만」 · shared/codex/detect_codex.sh 의 not_installed · auth_missing"
    fix: "선택 의존 행을 더한다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC18
    path: "plugins/quality-gates/dependencies.md"
    anchor: "python 행 — 없으면 의존 확인에서 멈춘다"
    line: 10
    claim: "`python3` 가 없으면 의존 확인까지 가지 못한다. 그 앞의 사전 검사 줄이 `python3` 로 돌아 플랫폼이 호출을 끊는다고 README 421행이 적는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "quality-pipeline/SKILL.md:19 · README.md:421"
    fix: "README 421행과 같은 말로 맞춘다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC19
    path: "plugins/quality-gates/.claude-plugin/plugin.json"
    anchor: "description 「runs the tests whose behavior changed」"
    line: 3
    claim: "차등 테스트가 돌리는 것은 「동작이 바뀐 테스트」 가 아니라 「변경에 영향받는 테스트」 다. 동작이 바뀌었는지는 돌린 뒤에야 안다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "README.md:37-40 · :170 「영향분 테스트」 · references/differential-test.md:3. 같은 문장: README.md:3 · .claude-plugin/marketplace.json:11. shared/tests/test_charter_citations.sh:33 부근이 이 설명 글자를 들고 있다"
    fix: "세 곳을 「tests affected by the change」 뜻으로 함께 고치고 락도 맞춘다."
    size: 작음
    held_by: "없음(#495 · #504 · #507 · #508 이 plugin.json 을 건드린다)"
    확신: 중간

  - id: RC20
    path: "plugins/quality-gates/scripts/setup-qg.sh"
    anchor: "「REMOVED (v10): … --plan」"
    line: 148
    claim: "`--plan` 이 없어진 판이 갈린다. 도움말과 16행 주석은 v10, README 330행은 13.0.0 이라 적는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "README.md:330 · setup-qg.sh:16,148 (어느 쪽이 맞는지 CHANGELOG 로 확인하지 않았다)"
    fix: "판 번호를 떼거나 하나로 맞춘다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC21
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "# Quality Gates — In-Turn Orchestrator (v19.0.0)"
    line: 45
    claim: "제목의 판 번호가 지금 판(19.11.1)과 다르다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/.claude-plugin/plugin.json#version"
    fix: "제목에서 판 번호를 뺀다."
    size: 한줄
    held_by: "없음(#508 이 같은 파일을 고친다)"
    확신: 높음

  - id: RC22
    path: "plugins/quality-gates/README.md"
    anchor: "### Codex reviewer cost — 「every non-trivia pipeline run when detected」"
    line: 132
    claim: "trivia 가 아니어도 codex 를 부르지 않는 길이 있다. 문서를 뺀 리뷰 diff 가 비면 리뷰어를 하나도 부르지 않는다고 같은 README 336행이 적는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "README.md:336 · quality-pipeline/SKILL.md:312"
    fix: "「리뷰할 diff 가 있는 실행마다」 로 고친다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC23
    path: "plugins/quality-gates/README.md"
    anchor: "「등급의 모델이 리더의 모델보다 높으면 리더의 모델로 낮춘다」"
    line: 158
    claim: "첫 문장은 일반 규칙인데 같은 문단이 「리더가 Sonnet · Haiku 면 표 그대로 띄운다」 고 한다. 구현이 낮추는 경우는 리더 Opus · 표 Fable 하나뿐이다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "shared/settings/model_tier.py#cap_to_leader"
    fix: "첫 문장을 「리더가 Opus 일 때 Fable 을 Opus 로 낮춘다」 로 좁힌다."
    size: 한줄
    held_by: "#508(같은 주제로 README 를 고친다 — 이 문장을 고치는지는 확인 못 함)"
    확신: 중간

  - id: RC24
    path: "plugins/quality-gates/scripts/verdict.py"
    anchor: "「`--prior` 는 … 옛 호출 길이다 — SKILL 은 더 부르지 않는다」 · `prior_of`"
    line: 11
    claim: "`--prior` 와 `prior_of` 를 부르는 곳은 테스트뿐이다. 코드가 스스로 옛 길이라고 적는다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "verdict.py:131-158,299,333-340,368-369 · quality-pipeline/SKILL.md 의 verdict.py 호출 네 곳과 differential-test.md:275,277,320 에 --prior 없음 · tests/test_e2e_verdict.sh:93-120 · tests/test_v1_verdict_line.sh:100"
    fix: "인자와 함수를 지우고 그 테스트 단언도 걷는다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC25
    path: "plugins/quality-gates/scripts/publish-comment.sh"
    anchor: "Usage: publish-comment.sh --body-file <file> [--base <merge-base sha>]"
    line: 20
    claim: "`--base` 를 주는 호출자를 찾지 못했다. 게시 펜스는 `--body-file` 만 넘기고, qg 폴더 검색에서 쓰는 테스트도 없었다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "quality-pipeline/SKILL.md:1590 · Grep 「--base\\b」 (plugins/quality-gates). 비슷한 후보로 테스트만 쓰는 인자: discover-spec.sh:40 `--base`(README 371 · 390행에 문서화) · e2e-state.sh:218 `--timeout`. 이 둘은 테스트용 손잡이로 쓸모가 있다"
    fix: "publish-comment 의 `--base` 는 지운다. 나머지 둘은 둔다."
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC26
    path: "plugins/quality-gates/references/docreview-profiles/generic.md"
    anchor: "파일 전체 — README 58행 「지금 이 프로필을 읽는 것은 엔진 테스트뿐이다」"
    line: 0
    claim: "설치본에 실리지만 실행 중 읽는 곳이 없다. qg 의 skill · 스크립트에서 이 경로를 부르는 자리가 0건이고, README 도 테스트만 읽는다고 적는다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "Grep 「generic.md|docreview-profiles」: qg 안에서는 README · CHANGELOG · tests/test_codex_profile_arg.sh · tests/test_codex_prompt_untrusted_clause.sh 뿐 (shared/tests 쪽 소비는 README 의 말이고 출력 상한에 걸려 직접 다 보지 못했다)"
    fix: "테스트 fixture 자리로 옮기고 README 58 · 105-106행을 지운다. 문서 비평을 공용 엔진으로 옮길 계획이 살아 있으면 둔다."
    size: 중간
    held_by: "없음"
    확신: 중간

  - id: RC27
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "`review-diff.sh` · `diff-test-results.py` 호출의 `--iter 1`"
    line: 0
    claim: "파이프라인이 한 번 보고 끝나는 흐름이 된 뒤 이 값은 늘 1 이다. 되풀이하던 때의 흔적이고, README 338 · 342행도 `review-i<N>` 으로 적는다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "README.md:15 「한 번 보고 끝나는 흐름이라 되풀이도 상한도 없다」 · quality-pipeline/SKILL.md:96 「review-i1.*」"
    fix: "인자를 걷으려면 파일 이름 규칙과 테스트까지 바뀐다. 문서의 `<N>` 만 1 로 고치는 편이 싸다."
    size: 중간
    held_by: "없음"
    확신: 낮음

  - id: RC28
    path: "plugins/quality-gates/agents/artifact-critic.md"
    anchor: "「emits the §10 Finding YAML」"
    line: 3
    claim: "문서 이름 없이 절 번호만 적어 어느 문서인지 알 수 없다. 옛 설계문서의 절로 보인다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "같은 꼴: agents/artifact-critic.md:45 · agents/artifact-adversarial.md:55 · scripts/synthesize_artifact_findings.py:2 · scripts/artifact_path_auth.py:3 「§7」 · README.md:18 「§6.4.3 P23 재결정」 · README.md:36 「§10 스키마」 · quality-pipeline/SKILL.md:1475 「spec §5」, :1490 「spec §알려진 한계」"
    fix: "절 번호를 지운다. 스키마는 그 자리에 이미 적혀 있다."
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC29
    path: "plugins/quality-gates/README.md"
    anchor: "「P22 generalization (consent gate → progression gate)」 영어 문단"
    line: 27
    claim: "27-31 · 132 · 139-140행이 영어 문장이라 「레포 문서는 한국어로 쓴다」 규칙과 어긋난다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "CLAUDE.md#글"
    fix: "한국어로 옮긴다."
    size: 작음
    held_by: "#266(P22 문단의 문구). 나머지는 없음"
    확신: 높음

  - id: RC30
    path: "plugins/quality-gates/README.md"
    anchor: "## 리뷰어 구성 표 · Principles 의 Law 2 두 줄"
    line: 202
    claim: "리뷰어 표가 SKILL 의 표를 다시 적는다. 원칙 절도 `security-reviewer` 의 `tools:` 허용 목록을 11행과 22행에 두 번 적고, 18 · 59행은 지난 판의 경위를 CHANGELOG 처럼 길게 푼다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "quality-pipeline/SKILL.md:396-405 · README.md:11,18,22,59"
    fix: "22행을 지우고 18 · 59행은 지금 동작만 남긴다. 표는 둬도 된다."
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC31
    path: "plugins/quality-gates/references/e2e.md"
    anchor: "「위 시나리오 수정 갈래」"
    line: 48
    claim: "가리키는 규칙은 위가 아니라 바로 아래 50행에 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/references/e2e.md:50"
    fix: "「위」 를 「아래」 로 고친다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC32
    path: "shared/codex/detect_codex.sh"
    anchor: "「잴 것이다 — 그 파일은 Task 16이 만든다. 이 커밋 시점에는 아직 없다」"
    line: 17
    claim: "구역 밖이지만 qg 가 링크로 싣는 파일이다. 없다고 적은 `shared/tests/test_copy_of_contract.sh` 가 지금 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/tests/test_copy_of_contract.sh:1164 가 읽힌다"
    fix: "「잰다」 로 고치고 Task 문장을 지운다. shared 파일이라 싣는 플러그인의 판이 오른다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC33
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "산출물은 작업 폴더에 두지 않는다(185행) ↔ `verdicts.yaml` · `critic-<i>.yaml` · `codex.yaml`"
    line: 185
    claim: "구역 밖 관찰이다. 산출물을 작업 폴더에 두지 않는다고 적으면서 335행 등은 이 파일들을 상대 경로로 쓴다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/quality-gates/skills/artifact-critique/SKILL.md:335"
    fix: "세션 폴더 경로로 바꿀지 이 skill 을 맡은 조사에서 확인한다."
    size: 작음
    held_by: "없음"
    확신: 낮음
unanswered: "Law · P · LD · C 번호를 걷을지 정의를 되살릴지는 레포가 답하지 않는다(#445 와 닿는다)."
```

## 못 본 것
- 테스트를 하나도 돌리지 않았다. 「락이 있다」 는 말은 글자를 읽은 것이고, 고칠 때 깨질 락을 다 찾은 것이 아니다.
- CHANGELOG 는 최근 다섯 판(19.9.0–19.11.1)이 든 1–120행만 읽었고 따로 적을 어긋남은 찾지 못했다. RC20 의 `--plan` 판 번호는 더 옛 판을 봐야 갈린다.
- PR #504 · #508 은 본문과 파일 목록만 봤다. 두 PR 이 qg README 의 어느 문장을 고치는지는 모른다.
- README 의 실측 문장(Claude Code 2.1.303 에서 `env` 가 실린다 등)은 다시 재지 않았다.
- Grep · Glob 이 심볼릭 링크를 건너뛰므로 「호출자 없음」 과 빠진 파일 목록은 완전하지 않을 수 있다.
- RC1 의 「구역 밖 후보」 는 검색에 걸린 줄만 봤다.

대조했고 맞는 것: 러너 어댑터 9종(#504 가 머지되면 10종이 되고, 그 PR 이 README 와 differential-test.md 를 함께 고친다) · 등급 기본 모델 표 · codex 감지 순서 · resolve-baseline 출력 칸 · Ledger 처분 이름 · 게시 순서와 사유 글자 · 문서 경로 기본값 · 판정 줄 꼴 · 귀속 8종 · 「끄는 길」 표와 switches.md 의 일치 · README 가 드는 테스트 이름.

## 이 구역 한눈에
- 기능 설명은 대체로 구현과 맞다. 가장 넓게 낡은 것은 근거다 — 없어진 CLAUDE.md 조항(RC1)과 정의가 사라진 원칙 번호(RC2).
- 먼저 고칠 것은 세션 폴더 · GC 설명(RC3), 없는 보안 허용 목록 주석(RC14), 끄기 변수 정본 표시(RC7), 빠진 라운드 상한 변수(RC6)다.
- 33건 가운데 대부분이 한 줄이나 작은 수정이다. RC2 만 크고 먼저 결정이 필요하다.
~~~~

### 조사 5 — repo-researcher · R1 · 묶음 1
~~~~
```yaml
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "리뷰 범위: 이번 세션에서 바뀐 파일 <COUNT>개. 브랜치 전체를 보려면 /quality-gates:quality-pipeline branch."
    line: 316
    claim: "기본(session) 범위로 돌 때 사용자에게 내는 줄이 범위를 거꾸로 알린다. 「이번 세션에서 바뀐 파일」 만 봤고 `branch` 가 더 넓다고 읽힌다. plugins/quality-gates/README.md:351 도 「이번 세션에서 바뀐 파일 N개」 라고 적는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 높음
    evidence: "같은 파일 L263 「session = (a)∪(b)∪(c) · branch = (a)」 — session 이 브랜치 커밋 전부에 커밋 안 된 변경과 추적 안 된 파일까지 더한 것이라 branch 보다 넓다. L265 는 세션별 기록에서 범위를 얻지 않는다고 적는다"
    fix: "「브랜치 전체 + 커밋 안 된 변경 N개」 로 바꾸고, `branch` 는 커밋된 것만 볼 때 쓴다고 고친다. README 351 도 함께"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "## e2e 첫 문단 「걷기를 건너뛰고 e2e 칸을 `안 함` 으로 둔 채 E6 만 돈다」"
    line: 973
    claim: "trivia 실행과 걸러진 diff 가 빈 실행도 E6 을 돈다고 적는다. 같은 절의 E6 문단은 그 두 실행만 E6 을 돌지 않는다고 적는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 L1133-1134 「trivia 실행과 걸러진 diff 가 빈 실행만 돌지 않는다」 · L1256 「trivia 실행에는 리뷰 · 차등 · e2e 결과 줄이 없다」 · L1320-1321"
    fix: "L973-974 를 「이 절에 오지 않는다 — Final verdict 의 해당 펜스로 바로 간다」 로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "정의는 Step 4.5 \"Resolved-scope file count\" 참조"
    line: 316
    claim: "`$resolved_scope_file_count` 의 정의가 Step 4.5 에 있다고 가리키지만 Step 4.5 에는 그 제목이 없다. check-review-scope.sh:7 · :53-54 도 같은 옛 자리를 가리키고, 정직-verdict floor 도 Step 4.5 에 있다고 적는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "정의는 SKILL.md L330 (Step 1b), floor 는 L821 (Step 4 의 Verdict inputs 표)"
    fix: "세 자리의 참조를 Step 1b(정의) · Step 4(floor)로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "`$degraded == yes` and `$resolved_scope_file_count == 0` → one advisory"
    line: 868
    claim: "기준선을 풀지 못한 실행의 알림 조건이 파일 수 0 을 요구한다. 그 실행의 `files:` 는 `-` 이고 SKILL 은 이를 0 으로 읽지 말라고 하므로, 글자대로면 알림이 거의 뜨지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 L287 「`-` 를 0 으로 읽지 않고 … Step 4.5 의 degraded 갈래로 싣는다」 · L342-345. plugins/quality-gates/scripts/review-diff.sh 는 기준선이 degraded 면 `files: -` 를 낸다"
    fix: "조건을 「`$degraded == yes` 이고 파일 수를 정할 수 없다(`files: -`)」 로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "철학이 집행 파일로 `run_codex_reviewer.sh`를 명시한다"
    line: 603
    claim: "살아 있지 않은 문서를 근거로 든다. L603-604 는 P11 과 「철학」 문서를, L220 은 「CLAUDE.md trivia escape」 를 가리킨다. 이 파일의 P7 · P8 · P17 · P21 · Law 2 (L51 · 182 · 316 · 920 · 1479 · 1489 · 1626 · 1634-1635)도 정의가 없다. plugins/quality-gates/README.md 곳곳과 security-reviewer.md:66(P21)도 같은 번호를 쓴다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "docs/philosophy/ 가 없다(Glob 0건). CLAUDE.md 에 trivia escape 절도 P 번호도 Law 도 없다. docs(archive · superpowers 제외)에서 Law 2 는 docs/testing.md:147 한 줄뿐이고 정의가 아니다"
    fix: "번호와 철학 인용을 빼고 이유를 그 자리에 한 구절로 쓴다. trivia 는 「CLAUDE.md trivia escape」 괄호를 지운다"
    size: 중간
    held_by: "없음 (이슈 #445 는 원칙의 자리를 다루지만 이 인용들은 적지 않았다)"
    확신: 높음
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md"
    anchor: "`scripts/setup-qg.sh` 가 매 실행 세션 폴더를 새로 만들고"
    line: 83
    claim: "세션 폴더가 매 실행 새로 만들어지고 다음 qg 시작에 지워진다고 적는다(L83 · L90 · L116 끝). 실제로는 `--ensure` 가 있던 폴더를 두고, `## 판정` 이 있을 때만 다시 만든다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "SKILL.md L80-90 의 P2 펜스와 설명 · setup-qg.sh 의 `--ensure` 갈래. 같은 파일 L112 도 「--ensure 로 폴더를 그대로 둘 때도」 라고 적는다"
    fix: "「끝난 실행(`## 판정` 있음)이면 새로 만들고, 아니면 두고 P2 목록만 지운다」 로 고친다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md"
    anchor: "## 게시 … `posted: <url>` · `skipped: <사유>` · `게시 안 함 — …`"
    line: 75
    claim: "`## 게시` 절에 올 수 있는 줄 목록에 `failed: <사유>` 가 빠져 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SKILL.md L1594 가 `failed: ` 를 받고 L1612-1613 이 사유 셋을 적는다. publish-comment.sh 의 `fail` 이 그 줄을 낸다"
    fix: "목록에 `failed: <사유>` 를 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "echo '{\"codex_failed\": true, \"reason\": \"missing_project_dir\"}'"
    line: 159
    claim: "실패 갈래 넷(L159 missing_project_dir · L163 project_dir_unreachable · L168 scratch_dir_uncreatable · L216 prompt_build_failed)이 `codex_failed` 와 `reason` 을 `meta` 아래가 아니라 맨 위에 쓴다. SKILL 대로 `meta.reason` 을 읽으면 사유가 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 머리의 스키마(L30-34, `meta:` 아래)와 L138 · L154 · L286 의 갈래 · SKILL.md L651-655 의 `meta.codex_failed` · `meta.reason`. test_codex_runner_degrade_contract.sh:265 의 정규식은 자리와 따옴표를 가리지 않아 이 차이를 잡지 못한다"
    fix: "네 갈래를 L154 와 같은 `findings: []` + `meta:` 꼴로 맞춘다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC9
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "Layer 1 isolation … SKILL.md narrow Bash allowlist (this script path only)"
    line: 15
    claim: "격리 첫 층이 SKILL 의 Bash 허용 목록(이 스크립트만)이라고 적지만 그런 허용 목록은 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "SKILL.md L15-16 의 `allowed-tools` 는 entry_preflight.py 하나뿐이다. tests/test_skill_bash_allowlist_narrow.sh:13-14 는 「entry exists」 라면서 SKILL 어디든 스크립트 이름이 있으면 통과해, 이 층을 지키지 못한다"
    fix: "머리 주석에서 Layer 1 을 빼고 실제 격리(codex exec -s read-only)만 남긴다. 테스트의 양성 확인도 이름을 고치거나 지운다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "`OUTCOME` 에 `## Final verdict` 표의 결과 칸 값(Outcome)을"
    line: 1510
    claim: "게시 펜스의 `OUTCOME` 은 늘 `finished` 다. 그래서 L1566-1573 의 「게시 안 함 — OUTCOME 이 형식 밖이다」 는 모델이 잘못 옮겨 적었을 때만 닿는다. 결과가 여럿이던 때의 흔적으로 보인다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "같은 파일 L1404 가 결과 칸에 `finished` 를 글자로 박아 찍는다"
    fix: "`OUTCOME` 자리 · case 갈래 · L1510 의 설명을 지운다(그 글자를 확인하는 테스트도 함께)"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC11
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "<!-- trivia-verdict:begin --> · <!-- scope-empty-verdict:begin -->"
    line: 1260
    claim: "결과 줄을 검사하는 약 40줄이 세 펜스(L1194-1250 · L1278-1314 · L1351-1387)에 거의 그대로 되풀이된다. 뒤의 두 펜스는 리뷰 · 차등 · e2e 줄도 받아 검사하지만, 두 실행에는 범위 줄만 온다고 같은 파일이 적어 그 갈래들은 쓰이지 않는다. L1156 · 1158 · 1160 의 「나머지 두 펜스」 칸도 같은 몫이다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "SKILL.md L1256 「리뷰 · 차등 · e2e 결과 줄이 없다」 · L1321 「범위 결과 줄만 넣는다」"
    fix: "검사를 스크립트 하나(예: verdict.py 의 새 입력)로 옮기고, trivia · scope-empty 펜스는 범위 줄만 받게 한다"
    size: 중간
    held_by: "없음 (skill-size-compaction E5 가 이 파일을 나누지만 이 중복은 적지 않았다)"
    확신: 높음
  - id: RC12
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "## D4 기준선 축 — 아직 돌지 않은 unit 만"
    line: 218
    claim: "한 실행이 여러 번 돌던 때의 장치가 남아 있다. 메모는 실행마다 새로 만들어지고 기준선은 한 번만 돌아서, D4 의 `pending` 은 늘 모든 unit 을 낸다. `--iter 1` · `*-i1.*` 이름과 diff-test-results.py:9-10 의 「iteration 사이에 재사용된다」 주석도 같은 흔적이다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "같은 파일 D0(L42-47, memo-init 이 실행마다 새 폴더) · SKILL.md L1660 「한 실행은 한 번 지나고」 · run-test-selection.sh 의 `pending` 은 관측된 행이 있을 때만 unit 을 뺀다"
    fix: "D4 의 `pending` 펜스를 빼고 배정된 unit 을 그대로 돌린다. `--iter` · `pending` 하위 명령을 지울지는 테스트와 함께 따로 정한다"
    size: 중간
    held_by: "없음 (PR #504 가 같은 파일과 run-test-selection.sh 를 고친다)"
    확신: 중간
  - id: RC13
    path: "plugins/quality-gates/scripts/verdict.py"
    anchor: "ap.add_argument(\"--prior\", default=None)"
    line: 299
    claim: "앞 iteration 의 판정을 잇는 `--prior` 를 부르는 곳이 없다. 스크립트 자신도 SKILL 이 더 부르지 않는다고 적는다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins · shared · tools 에서 `--prior` 는 verdict.py 와 테스트(test_e2e_verdict.sh · test_v1_verdict_line.sh · 부재를 확인하는 test_e2e_docs.sh:156) · CHANGELOG 뿐이다. verdict.py:11 「SKILL 은 더 부르지 않는다」"
    fix: "`--prior` · `prior_of()` · 관련 주석(L134 · L333)과 그것만 재는 테스트 줄을 지운다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC14
    path: "plugins/quality-gates/scripts/qg_nonce.py"
    anchor: "split <리뷰 diff> <사본> -- <경로>..."
    line: 7
    claim: "묶음 사본을 만드는 `split` 하위 명령을 테스트만 부른다. 이 일은 `gen_files.py slot --paths-file` 이 한다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "SKILL.md L451 의 나눠 돌림 펜스는 gen_files.py 를 부른다. `split` 호출은 tests/test_qg_nonce.py 뿐이다"
    fix: "`split()` 과 그 테스트를 지운다 — gen_files.py 가 이 모듈의 조각 함수를 들여 쓰는지 먼저 확인한다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC15
    path: "plugins/quality-gates/scripts/angles.py"
    anchor: "FOLDED_PREFIX = \"folded_into:\""
    line: 39
    claim: "각도 상태 `folded_into:<수행자>` 와 자기 판정 검사(`check_self_adjudication`)는 SKILL 이 쓰는 값에서는 걸릴 수 없다. 합성기는 검사를 부르지만 판정 각도는 늘 `filled` 다. angles.py · scope_tuple.py 의 명령줄 진입도 테스트만 부른다."
    touches: []
    decides: [OQ1]
    kind: 공허
    harm: 낮음
    evidence: "SKILL.md L801-810 의 각도 표는 `filled` · `absent*` 만 적고 adjudication 은 「항상 filled」 다. 검사를 부르는 곳은 synthesize_findings.py:1006, `folded_into` 를 쓰는 곳은 tests/test_angle_coverage.sh 뿐이다"
    fix: "모델이 문법 밖 값을 적는 경우의 안전망으로 둘지, `folded_into` 상태를 통째로 걷을지 정한다"
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC16
    path: "plugins/quality-gates/scripts/publish-comment.sh"
    anchor: "Usage: publish-comment.sh --body-file <file> [--base <merge-base sha>]"
    line: 20
    claim: "`--base` 를 넘기는 곳을 찾지 못했다. discover-spec.sh:16 의 `--base` 도 테스트만 쓴다(README.md:371 에는 사용법으로 적혀 있다)."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "SKILL.md L154 · L165 · L1590 과 run_codex_reviewer.sh:187 은 `--base` 없이 부른다. discover-spec 의 `--base` 호출은 tests/test_discover_spec.sh 뿐이고, test_publish* · test_gh* 에는 publish-comment 의 `--base` 가 없다"
    fix: "publish-comment.sh 의 `--base` 를 지운다. discover-spec.sh 쪽은 테스트용이라고 적거나 테스트를 옮기고 지운다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC17
    path: "shared/test-selection/resolve-baseline.sh"
    anchor: "Runtime 게이트는 `same_as_head: yes` 를 \"차등 증거 생성 불가\" 로 읽어 PASS 를 막고"
    line: 30
    claim: "없어진 Runtime 게이트 · Review 게이트를 소비자로 적고, 출력 키 `same_as_head` 가 판정을 막는다고 한다. 지금 이 키를 읽는 곳은 테스트뿐이다. 스크립트가 막는다고 적은 기준선 변조 보호도 이 키로는 돌지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "plugins · shared · tools 에서 `same_as_head` 는 이 파일 · shared/test-selection/README.md:33 · quality-gates README:87 · CHANGELOG · tests/test_resolve_baseline.sh 뿐이다. 같은 트리인지는 diff-test-results.py 의 `same_tree` 가 따로 본다"
    fix: "주석 L18-37 을 지금 소비자에 맞게 줄인다. 키를 지우면 「7키」 계약 테스트와 두 README 도 고친다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC18
    path: "shared/codex/detect_codex.sh"
    anchor: "`shared/tests/test_copy_of_contract.sh` 가 … (Task 16 · 아직 없다)"
    line: 16
    claim: "이미 있는 테스트를 아직 없다고 적는다. L31 · L49 는 「CLAUDE.md:48」 을 근거로 드는데 지금 CLAUDE.md 에는 그 줄이 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/tests/test_copy_of_contract.sh 가 있다. CLAUDE.md 는 48줄이 되지 않고 kill switch 이야기도 없다"
    fix: "L15-17 을 「이 테스트가 확인한다」 로 고치고 CLAUDE.md:48 인용 둘을 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC19
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "(최종 판정 · Stop · 중단)"
    line: 334
    claim: "없어진 「Stop」 선택지를 종료 경로로 적는다. 같은 파일 D7 표(L309)의 머리는 「`verdict.py` 에」 인데 바로 위 글과 SKILL 은 합성기에 싣는다고 한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SKILL.md L955 「(최종 판정 · 중단)」 · L812-818 은 합성기 인자 표다. SKILL 에 Stop 선택지가 없다(L198 · L912 「묻지 않는다」)"
    fix: "「Stop ·」 을 빼고 표 머리를 「합성기에」 로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC20
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "Cache `$changes_exist`, `$branch_ahead_count`, `$worktree_dirty`, `$base`"
    line: 325
    claim: "실행 내내 들고 있으라는 값 가운데 `$branch_ahead_count` · `$worktree_dirty` · `$base` 는 뒤에서 쓰이지 않는다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "이 skill 폴더에서 `branch_ahead_count` · `worktree_dirty` 는 L325 한 번뿐이다. `$base` 도 뒤에서 이 값으로 쓰이지 않는다(차등 절차는 자기 `base` 를 따로 정한다)"
    fix: "`$changes_exist` · `$degraded` · `$degraded_reason` 만 남긴다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC21
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "# Quality Gates — In-Turn Orchestrator (v19.0.0)"
    line: 45
    claim: "제목의 판이 설치본의 판과 다르다. 판을 올릴 때마다 어긋난다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/.claude-plugin/plugin.json 의 version 은 19.11.1. 「v19.0.0」 을 확인하는 다른 자리는 찾지 못했다"
    fix: "제목에서 판을 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC22
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "`stop-failed:` 줄(있으면)을 그대로 공시하고"
    line: 1035
    claim: "`boot rc=5` 갈래가 찾으라는 `stop-failed:` 줄은 나올 수 없다. boot 가 부르는 정리가 출력을 버린다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/scripts/e2e-state.sh:246 · :273 「cmd_stop --dir \"$dir\" >/dev/null 2>&1」, 줄을 내는 자리는 :299 · :309"
    fix: "boot 가 정리의 출력을 보이게 하거나, SKILL 에서 「`stop-failed:` 줄(있으면)」 을 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC23
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "| `auth_missing` | codex auth missing — `codex login` 또는 `CODEX_API_KEY` |"
    line: 616
    claim: "감지기가 받는 인증 길 셋 가운데 `OPENAI_API_KEY` 를 안내하지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "shared/codex/detect_codex.sh 의 인증 확인(79행 부근)이 `OPENAI_API_KEY` 도 받는다"
    fix: "안내에 `OPENAI_API_KEY` 를 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC24
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "test names carry the same numbers"
    line: 1648
    claim: "요구 번호가 테스트 이름에도 있다고 적지만 대부분 그렇지 않다. L1668 의 게시 요구 번호 P1–P7 은 같은 파일의 Preflight P0–P3(L58-148)과 원칙 번호 P3 · P7(L182 · L1476)과 이름이 겹쳐, 「P3」 가 세 가지를 뜻한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "번호를 이름에 담은 테스트는 test_v1_verdict_line.sh · test_v_requirements.sh 정도다. L1664-1675 의 행은 번호가 아니라 다른 이름의 테스트를 적는다"
    fix: "「test names…」 문장을 빼고 게시 요구 번호에 다른 머리글자를 준다(또는 색인 절을 걷는다)"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC25
    path: "plugins/quality-gates/agents/security-reviewer.md"
    anchor: "Phase 1 of the qg review pipeline"
    line: 3
    claim: "지금 파이프라인에 없는 「Phase 1」 을 자기 자리로 적는다(L3 · L25). L121 은 쓰기 도구가 frontmatter 에서 금지됐다고 적는데, 실제로는 허용 목록에 없을 뿐이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SKILL.md 의 단계 이름은 Step 1 · 1b · 1c · 3 · 3.5 · 3.9 · 4 · 4.5 다. 같은 agent 파일 L6 「tools: Read, Grep, Glob」"
    fix: "「Phase 1」 을 빼고 L121 을 「쓰기 도구가 없다」 로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC26
    path: "plugins/quality-gates/scripts/setup-qg.sh"
    anchor: "REMOVED_ARGS 알림 줄(324-326행 부근)"
    line: 324
    claim: "없어진 인자마다 한 줄을 알린다고 도움말이 말하지만, `--ensure` 가 있던 폴더를 발견하면 그 줄을 내기 전에 0 으로 끝난다. 끝나지 않은 앞 실행이 있는 세션에서는 알림이 빠진다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "같은 파일의 `--ensure` 갈래(270행 부근)가 알림보다 앞에서 exit 0 한다"
    fix: "알림을 `--ensure` 갈래 앞으로 옮긴다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC27
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "리터럴 bash 게이트로의 전환은 이 사이클 범위 밖이고"
    line: 608
    claim: "지난 작업의 진행 상태(「이 사이클 범위 밖」)가 실행 지침에 남아 있다. 실행하는 모델이 할 일은 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/tests/test_codex_gate_observation.sh:53 의 원장이 같은 사유(「이 사이클 범위 밖 (설계 §10 미해결 1)」)를 따로 싣는다"
    fix: "L607-609 를 「kill switch 는 DEVBREW_QUALITY_GATES_DISABLE_CODEX=1 이다」 한 줄로 줄인다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC28
    path: "plugins/quality-gates/scripts/synthesize_findings.py"
    anchor: "머리 docstring 의 옵션 목록"
    line: 21
    claim: "머리의 옵션 목록에 `--recritic-slot` 이 없다. SKILL 은 이 옵션을 합성 펜스마다 네 번 넘긴다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SKILL.md L779-780 · L832-833"
    fix: "목록에 한 줄 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음
unanswered: "아래 「못 본 것」 의 스크립트와 SKILL 의 대조는 답하지 못했다. 그 밖의 호출은 읽어서 대조했고 실행해 보지는 않았다."
```

## 못 본 것

- **본문을 읽지 않음**
  - quality-gates `scripts/`: `secret-scan.py` · `qg-gc.py` · `gh-repo.sh` · `seal-worktree.sh` · `combine-tips.sh` · `build_codex_prompt.py`
  - `shared/` 정본: `suite_lock.py` · `compute-test-scope-candidates.py`(감싸는 `.sh` 는 읽음) · `render_disposition.py` · `adjudication.py`
  - `references/recritic-code-profile.md` · `references/review-criteria.md` · `references/workspace-convention.md`
- **일부만 확인(grep)**: `check_deps.py`(하위 명령 · `--need` · 반환값 0/2/3) · `entry_preflight.py`(감시줄 머리 글자) · `doc_paths.py`(출처 값 셋 · 키 이름). SKILL 과 어긋난 것은 보지 못했다.
- **확인 못 한 의심**
  - SKILL L743 의 `입력 실패(주): code-recritic — 끝 값 없음` 글자가 실제 출력과 같은지 확인하지 못했다. 검색 꼴이 거부된 뒤 다시 하지 않았다.
  - RC14: `gen_files.py` 가 `qg_nonce.py` 의 조각 함수를 들여 쓰는지 다시 확인하지 않았다.
  - RC10 · RC11 · RC13–RC17: 지울 때 함께 깨질 테스트를 다 세지 않았다.
- RC18 · RC23 · RC26 · RC28 의 반대쪽 근거는 앞서 파일을 읽은 메모에서 왔고, 보내기 직전에 그 줄을 다시 열지는 않았다. 「부근」 이라 적은 줄번호는 어림이다.
- PR 은 #504 · #508 본문만 읽었다. 나머지 PR 과 이슈는 이 skill 과 관련된 낱말로 찾아보기만 했다.

## 이 구역 한눈에

- 읽은 범위에서 SKILL 과 주 스크립트의 이름 · 하위 명령 · 옵션 · 종료 코드는 대체로 맞는다. 문제는 옛 자리 참조, 여러 번 돌던 때의 흔적, 없어진 원칙 문서 인용에 몰려 있다. 가장 급한 것은 사용자에게 범위를 거꾸로 알리는 RC1 이다.
- 한 줄로 고칠 것이 14건이다. 크기가 있는 것은 RC5(원칙 번호 인용) · RC11(펜스 중복) · RC12(여러 번 돌던 때의 장치) · RC15(각도 상태)다.
- 겹침: skill-size-compaction E5 가 이 SKILL 을 단계 파일로 나눌 예정이라 그 전에 고치면 옮길 글이 준다. PR #508 은 SKILL.md, PR #504 는 differential-test.md 와 run-test-selection.sh 를 고치고 있다.
~~~~

### 조사 6 — repo-researcher · R1 · 묶음 1
~~~~
구역 「문서 리뷰 엔진」 조사 결과. 읽기와 검색만 했고 스크립트 · 테스트는 돌리지 않았다. `path` 는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 기준 상대경로다.

```yaml
repo_claims:
  - id: RC1
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "- seed — 계수만"
    line: 73
    claim: "공유 절차서가 없어진 seed 자리를 지금 자리처럼 말한다. 참고 목록을 부르는 자리로 seed 를 세고(L73), advisory 축이 빈 프로필의 예로 seed 를 들고(L67), 「형제 intent-sync 도 -eq 3 이다」(L23)라고 한다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "docreview-profiles 아래 프로필은 brief.md · design-doc.md · generic.md 셋뿐이다. plugins/spec-distill/skills/intent-sync 에서 docreview_* · -eq 3 검색은 0건이고, codex 는 SKILL.md L24 의 끔 변수 안내에만 나온다."
    fix: "L73 줄을 지우고 L67 의 (seed) 와 L23 마지막 문장을 뺀다."
    size: 한줄
    held_by: "#487 (L23 문장만 이름으로 적혀 있다. L67 · L73 은 적혀 있지 않다)"
    확신: 높음

  - id: RC2
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "CATEGORY_GLOSS / # seed 층 1"
    line: 2126
    claim: "seed 전용 category 넷(unfounded_addition · example_as_requirement · premature_closure · inference_as_decision)의 사람말이 남아 있고, 위 주석은 코퍼스를 「네 프로필(brief · design-doc · seed · generic)」이라 한다. 지금 이 축을 선언하는 배포 프로필은 없다."
    touches: []
    decides: [OQ1, OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "네 이름은 CHANGELOG 를 빼면 이 사전 · shared/tests/fixtures/docreview/seed.md · plugins/spec-distill/tests/test_seed_review_log.sh 에만 나온다. shared/tests/test_docreview_profile_schema.sh L193 은 「여분 사상은 무해하다」며 역방향을 재지 않아 테스트로는 드러나지 않는다."
    fix: "사상 넷을 지우고 주석을 세 프로필로 고친다. seed 축을 쓰는 test_seed_review_log.sh 를 함께 본다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC3
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "_has_advisory_axis"
    line: 2513
    claim: "advisory 축이 빈 프로필(docstring 의 예가 seed)이면 참고 줄을 숨기는 갈래다. 배포 프로필로는 거짓이 되지 않는다. brief · design-doc 는 advisory 축을 남기고, generic 은 must_catch 가 없어 참고 계수 자체가 서지 않는다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "shared/tests/test_docreview_advice.sh#case_advice_seed_gate_no_reference_line · case_advice_seed_gate_profile_yaml_broken 과 test_docreview_mutations.sh (88) 이 seed 사본 fixture 로만 이 갈래를 탄다."
    fix: "갈래와 seed 케이스 · 변이를 함께 지우거나, 일반 규칙으로 남기고 seed 라는 말만 뺀다."
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC4
    path: "shared/docreview/scripts/run_docreview_codex_reviewer.sh"
    anchor: "프로필 넷을 전부 이 러너 하나로 흡수하므로"
    line: 24
    claim: "codex 러너 주석이 배포 프로필을 넷이라 하고(L24 · L271), 빈 layer2 를 허용하는 이유로 seed 를 든다(L397). 빈 layer2 일 때 넣는 「(none — skip layer 2)」 갈래를 타는 배포 프로필은 없다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/tests/test_docreview_profile_schema.sh L70 은 배포 프로필이 정확히 셋이라고 단언한다. shared/tests/test_docreview_codex.sh L147-151 은 층 2 가 빈 프로필이 배포본에 없어 seed 사본을 쓴다고 적는다."
    fix: "주석의 넷을 셋으로 고치고 (seed) 를 뺀다. 빈 layer2 갈래를 남길지는 RC3 과 함께 정한다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC5
    path: "shared/docreview/agents/doc-critic.md"
    anchor: "design doc · context brief · seed · generic doc"
    line: 4
    claim: "탐지 agent 의 description 이 seed 를 검토 대상으로 광고한다. 배포 사본 plugins/spec-distill/agents/doc-critic.md L5 도 같다. generic doc 도 적혀 있지만 이 agent 를 generic 프로필로 부르는 skill 은 없다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "이 agent 를 부르는 skill 은 spec-review 와 reviewing-brief 둘이다. plugins/quality-gates/README.md L58 은 generic 을 읽는 것이 엔진 테스트뿐이라고 적는다. description 은 모델이 agent 를 고를 때 읽는 글이다."
    fix: "정본과 사본의 description 에서 seed 를 뺀다. generic doc 은 RC13 의 결정에 따른다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC6
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "네 자리가 같은 절차를 쓰기 때문에"
    line: 322
    claim: "절차서를 쓰는 자리를 넷이라 하지만 지금은 둘(spec-review · reviewing-brief)이다. docreview_state.py cmd_advice docstring 의 「부르는 자리는 진입 skill 셋이다」(L2795)도 틀렸다. advice 를 부르는 곳은 spec-review 와 context-build 의 finishing.md 둘이다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/skills/spec-review/SKILL.md L642 · L648 과 skills/context-build/references/finishing.md L365 · L371 만 advice 를 부른다. 같은 옛 수가 테스트 주석에도 있다: shared/tests/test_docreview_layer1_wiring.sh L5 · L95(네 자리), shared/tests/test_writer_trust_notice.sh L9 · L66 · L74(진입 skill 셋)."
    fix: "수를 고치거나, 수를 빼고 「여러 자리」로 쓴다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC7
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "전이 규칙의 정본은 plan(2026-09-06-document-review-engine.md)의 D13 표다."
    line: 12
    claim: "모듈 docstring 이 끝난 계획 문서를 전이 규칙의 정본으로 가리키는데, 그 계획의 명세는 코드와 다르다. 계획은 fix --event intent-pass 가 intent_passed 로 옮긴다고 적고, 코드는 그 사건을 언제나 거부한다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "docs/superpowers/plans/2026-09-06-document-review-engine.md L1598 · L1710-1711(T27: intent-pass → intent_passed) 대 docreview_state.py#cmd_fix L1659-1661(intent_pass_removed). D13 표 자체는 칸마다 대조하지 않았다."
    fix: "정본을 코드와 cases.sh 로 바꿔 적거나 그 줄을 지운다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC8
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "서브커맨드: state-dir-for · init · begin-round · exempt-anchors"
    line: 10
    claim: "docstring 의 하위 명령 목록에 실제 명령 여섯이 빠졌다: profile-check · record-findings · declare-related · related-changes · advice-list · gate-rows."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일의 argparse 등록(L2910-2957)에 여섯이 모두 있다."
    fix: "목록을 지우고 --help 를 가리키거나 여섯을 더한다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC9
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "choices=(\"intent-pass\", \"drop\", \"hold\", \"unhold\", \"escalate\")"
    line: 2933
    claim: "fix 명령에 쓰이지 않는 표면이 남아 있다. intent-pass 는 고를 수 있지만 언제나 거부되고, --scope 는 받기만 하고 cmd_fix 가 읽지 않는다. unhold 사건은 절차 글과 테스트 어디에서도 부르지 않는다."
    touches: []
    decides: [OQ1, OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "cmd_fix(L1658-1696)에 a.scope 가 없다. held → pending 은 cmd_ask(L1704-1709)가 직접 한다. --event unhold 검색은 shared/tests 에서 0건, hold · escalate 는 테스트에만 있다. 절차서와 skill 은 사건 이름 없이 「fix 서브커맨드로 반영」이라고만 해서, 모델이 게이트 답을 옮기며 hold · escalate 를 쓸 여지는 남는다."
    fix: "--scope 와 unhold 를 지운다. intent-pass 는 안내 오류로 남길지 정한다(cases.sh L634-641 · L732-739 가 거부를 잰다)."
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC10
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "원장 쓰기 전 확인."
    line: 327
    claim: "spec-review 와 reviewing-brief(L355)가 record-findings · observe-diff 를 「절차서의 원장 쓰기 명령」으로 꼽지만 절차서에는 두 명령이 없다. 지금은 finalize 가 안에서 기록과 관측을 함께 한다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "shared/docreview/references/reviewing-document.md 에 두 이름이 없고 7단계는 「관측은 엔진이 … 계산한다」고 한다. docreview_state.py L1304 · L1782 의 docstring 은 finalize 가 같은 함수를 부른다고 적는다. 그 두 자리를 빼면 plugins 에서 두 명령의 호출은 테스트와 CHANGELOG 밖에 없다."
    fix: "두 skill 의 목록에서 두 이름을 뺀다. 목록 문면을 재는 테스트가 있는지 먼저 본다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC11
    path: "shared/docreview/scripts/docreview_anchor.py"
    anchor: "snapshot · diff · protected · refs 하위 명령"
    line: 227
    claim: "테스트만 부르는 CLI 가 여럿이다: docreview_anchor.py 의 snapshot · diff · protected · refs, docreview_state.py 의 record-findings · exempt-anchors · observe-diff · gate-rows. 배포된 절차가 anchor 쪽에서 부르는 것은 check-intent 하나다."
    touches: []
    decides: [OQ1, OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins(테스트 · CHANGELOG 제외) 검색에서 호출 0건(RC10 의 목록 글만 나온다). shared/tests/fixtures/docreview/cases.sh 는 이 명령들로 상태를 심고 읽어 많이 쓴다. 뒤의 함수는 엔진이 안에서 쓴다."
    fix: "지우기보다 docstring 에 「테스트용」이라고 표시하는 쪽이 싸다. 지우려면 cases.sh 를 크게 고쳐야 한다."
    size: 중간
    held_by: "없음"
    확신: 높음

  - id: RC12
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "--fix-rows / --ask-rows / begin-round --detectors"
    line: 2949
    claim: "ask-material 의 --fix-rows · --ask-rows 와 begin-round 의 --detectors 를 넘기는 skill 이 없다. 절차서 L44 는 --fix-rows 로만 나오는 「적용 / 적용하지 않음」 수정 행을 옵션 언급 없이 설명한다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "spec-review L589 는 --gate-file-result 만 넘기고, 세 옵션은 plugins/spec-distill/skills 에서 0건이다. 쓰는 곳은 shared/tests/fixtures/docreview/cases_ask.sh L244 · L264 와 cases.sh L694 · L4009 등이다. docreview_config.py L3 은 --detectors 를 「진입」 층으로 소개하지만 그 층을 쓰는 자리가 없다."
    fix: "두 행 옵션과 L44 마지막 문장을 함께 지울지 정한다. --detectors 는 CHANGELOG 에 공개한 기능이라 따로 판단한다."
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC13
    path: "plugins/quality-gates/references/docreview-profiles/generic.md"
    anchor: "generic 프로필"
    line: 0
    claim: "quality-gates 는 generic 프로필과 run_docreview_codex_reviewer.sh 를 싣지만 이를 쓰는 skill 이 없다. artifact-critique 는 자기 러너(run_artifact_codex_reviewer.sh)를 쓴다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 중간
    evidence: "plugins/quality-gates/README.md L58 「지금 이 프로필을 읽는 것은 엔진 테스트 … 뿐이다」. 반대 사실: scripts/synthesize_findings.py L498 은 docreview_route 의 extract_block 을, qg_nonce.py · review_batches.py · synthesize_findings.py 는 nofollow_write 를 실제로 쓴다. 엔진 링크 전체가 죽은 것은 아니다. CLAUDE.md 의 판 올림 규칙 때문에 링크로 싣는 shared 파일이 바뀌면 qg 판도 올려야 한다."
    fix: "generic 을 테스트 fixture 로 옮기고 러너 링크를 걷을지, extract_block 을 작은 모듈로 떼어 링크를 더 줄일지 정한다."
    size: 중간
    held_by: "없음"
    확신: 중간

  - id: RC14
    path: "shared/docreview/agents/doc-recritic.md"
    anchor: "이 변경이 도입했는가"
    line: 54
    claim: "재비판 agent 의 선택 입력 diff 와 「이 변경이 도입했는가」 축을 쓰는 호출자가 없다. spec-review L510-513 과 reviewing-brief L612-615 는 「싣는 것은 코드 경로뿐」이라 하지만, 코드 경로는 다른 agent 를 쓴다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "doc-recritic 의 dispatch 는 spec-review L525 · reviewing-brief L627 둘이고 둘 다 <diff> 를 싣지 않는다. 코드 리뷰에는 plugins/quality-gates/agents/code-recritic.md 가 따로 있고 plugins/quality-gates/agents/doc-recritic.md 는 없다."
    fix: "정본 · 사본에서 diff 슬롯과 그 축을 빼고 두 skill 의 슬롯 설명을 줄인다. 슬롯을 재는 테스트를 함께 고친다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC15
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "입력 슬롯 셋: 문서 · prep.json 의 items(출처 라벨 없음) · 프로필"
    line: 26
    claim: "재비판 입력 슬롯을 절차서는 셋에 related-changes 를 더한 것으로, 두 진입 skill 은 다섯(diff 포함)으로 적는다. agent 의 description 은 문서 · finding 목록 · 프로필만 읽는다고 한다(L8-9)."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/skills/spec-review/SKILL.md L510 「입력 슬롯은 다섯」 · shared/docreview/agents/doc-recritic.md L17-34 input_slots 다섯."
    fix: "RC14 로 diff 를 빼면서 넷(related_changes 선택)으로 맞춘다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC16
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "지우지 못하면 `: > codex.yaml` 로 0바이트로 만든다"
    line: 22
    claim: "절차서는 셸 절단으로 codex 산출물을 비우라 하지만 spec-review 의 펜스는 nofollow_write.py empty 로 비운다. 셸 절단은 링크를 따라가므로 글대로 하면 펜스가 피하는 동작이 된다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/skills/spec-review/SKILL.md L393-400 neutralise()."
    fix: "절차서의 명령을 nofollow_write.py empty --out 으로 바꾼다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC17
    path: "shared/README.md"
    anchor: "탐지·재비판 agent 둘, 앵커·라우팅·상태 스크립트 넷"
    line: 38
    claim: "docreview 폴더 소개의 수가 실제와 다르다. agent 는 셋, 스크립트는 여덟(파이썬 일곱 · 셸 하나)이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/docreview/agents/ 에 doc-critic · doc-critic-web · doc-recritic, shared/docreview/scripts/ 에 docreview_{advice,anchor,ask,config,route,state}.py · nofollow_write.py · run_docreview_codex_reviewer.sh."
    fix: "수를 빼고 역할만 적는다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC18
    path: "plugins/spec-distill/scripts/seed_review_log.py"
    anchor: "seed 리뷰가 audit 에 남기는 기록을 읽고 쓴다."
    line: 2
    claim: "seed 리뷰 전용 CLI(user-quotes · check-drops · log · one-line · append-verbatim)를 부르는 skill · reference 가 없다. 모듈의 읽기 함수는 여러 스크립트가 import 하므로 파일 전체가 죽은 것은 아니다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 중간
    evidence: "명령 이름 검색(테스트 · CHANGELOG 제외)은 이 파일과 templates/interview-seed-audit-template.md L33 · L40 · L42 · L69 의 글만 나온다. import 하는 곳은 build_brief_bundle · check_verbatim_coverage · raw_source · record_source · seed_body · seed_provenance · team_write."
    fix: "CLI 와 쓰기 갈래를 걷고, 남는 읽기 함수에 맞춰 docstring 과 이름을 고친다."
    size: 중간
    held_by: "#487 (docstring 만 이름으로 적혀 있다)"
    확신: 중간

  - id: RC19
    path: "plugins/spec-distill/templates/interview-seed-audit-template.md"
    anchor: "## 4. 비평과 냉독 / ## 6. 리뷰 결정"
    line: 65
    claim: "seed audit 템플릿이 걷힌 리뷰 라운드를 지금 절차처럼 적는다. 머리는 source: spec-distill intent-sync 이고, 엔진 산출물을 옮기고 「이 skill 이」 처분을 적는다고 한다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/skills/intent-sync/SKILL.md L255 「기록 말고 다른 산출물(seed · 긴 초안 · 리뷰 결정 절)은 만들지 않는다」. skill · reference 중 이 템플릿을 가리키는 곳은 context-build/references/finishing.md L110 하나이고, 옛 기록의 제목 순서를 고칠 때 보는 자료로 쓴다."
    fix: "옛 기록을 읽기 위한 형식이라고 머리에 적거나 #487 과 함께 걷는다. seed_review_log.py 가 이 파일의 안내 괄호 글자를 그대로 대조한다고 하니(docstring L45-46) 글만 고칠 때도 함께 본다."
    size: 작음
    held_by: "#487 (seed 읽기 걷기. 이 템플릿 이름은 확인한 줄에 없다)"
    확신: 중간

  - id: RC20
    path: "shared/codex/runner_common.sh"
    anchor: "codex_extract_or_fallback"
    line: 176
    claim: "이 함수는 부르는 러너가 없다. 주석이 스스로 「지금 이 함수를 부르는 러너는 없다」, 유일한 호출자 run_seed_codex_reviewer.sh 는 지워졌고 함수 제거는 별도 PR 이라고 적는다."
    touches: []
    decides: [OQ1, OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "이름 검색(plugins · shared · tools)은 정본 · 배포 사본 둘 · CHANGELOG 둘 · plugins/quality-gates/tests/test_codex_extractor_positive_marker.sh 1건뿐이다."
    fix: "정본 · 사본 둘에서 함수를 지우고 테스트의 언급을 고친다."
    size: 작음
    held_by: "없음 (주석이 별도 PR 을 예고하지만 번호는 없다)"
    확신: 높음

  - id: RC21
    path: "shared/gc/gc_common.py"
    anchor: "folder_mtime_ns — 엔진 상태는 세션 폴더의 하위 디렉토리(<sid>/docreview/<문서별>/)에 산다"
    line: 126
    claim: "docstring 이 엔진 원장의 옛 자리를 지금 자리로 적는다. 지금 원장은 세션과 무관한 <root>/.docreview/<이름표>-<해시>/ 에 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "docreview_state.py#STATE_SUBDIR · state_dir_for(L913-935). plugins/spec-distill/scripts/ledger_sweep.py L7 은 docreview/<x>/ 를 「옛 원장」이라 부르며 옮긴다. 옛 폴더가 남아 있을 수 있어 깊이 재는 동작 자체는 틀리지 않다."
    fix: "「옛 엔진 상태가 … 살 수 있다」로 고친다. 정본과 배포본을 함께 본다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC22
    path: "shared/docreview/scripts/docreview_advice.py"
    anchor: "RENDER_CAP = 8 / SUMMARY_WIDTH = 60"
    line: 23
    claim: "기본값이 docreview_config.py 의 DEFAULTS(render_cap 8 · summary_width 60)와 겹친다. RENDER_CAP 은 정의만 있고 엔진 스크립트에서 쓰는 곳이 없다. SUMMARY_WIDTH 는 clip · render_lines 의 인자 기본값이다."
    touches: []
    decides: [OQ1]
    kind: 중복
    harm: 낮음
    evidence: "shared/docreview/scripts/docreview_config.py L13 「한 곳에서 푼다」. RENDER_CAP 의 다른 등장은 환경 변수 이름 DEVBREW_DOCREVIEW_RENDER_CAP 뿐이다."
    fix: "RENDER_CAP 을 지우고 SUMMARY_WIDTH 는 DEFAULTS 에서 가져온다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC23
    path: "shared/docreview/scripts/docreview_route.py"
    anchor: "같은 이름 블록을 합쳤다 / 재비판 블록 %d개"
    line: 1085
    claim: "finalize 가 내는 경고 두 가지에 맞는 쉬운 글이 docreview_state.py 의 WARN_GLOSS 에 없어, 게이트 첫 줄에 원문이 그대로 나온다. 버려지지는 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "docreview_state.py#WARN_GLOSS(L2212-2247)에 두 문장에 맞는 행이 없다(읽어서 확인, 실행하지 않음). spec-review L928 은 경고를 「쉬운 줄로」 싣는다고 한다."
    fix: "WARN_GLOSS 에 두 행을 더한다."
    size: 한줄
    held_by: "없음"
    확신: 낮음
unanswered: "RC9 의 hold · escalate 를 모델이 실제 리뷰에서 게이트 답을 옮기며 부르는지는 레포 글만으로 알 수 없다."
```

맞게 말하는 것으로 확인한 것(고칠 것 없음)
- 절차서의 상태 · 거부 이름이 코드와 맞다: codex_predates_round · round_start_unrecorded · round_start_unreadable · critic_predates_round · critic_dead · finalize_incomplete · unrouted · profile_has_no_defer_target · advice_needs_flag.
- 종료 코드(begin-round 3 · doc_unreadable 2 · critic 사망 4), 재리뷰 상한 2, 줄 수 우선순위(환경 > 프로필 > 8)도 맞다.
- 처분 다섯(decide · ask · fix · defer · drop)이 절차서 · 프로필 · 코드에서 같다.
- artifact-critique 는 이 엔진을 쓰지 않는다. 「spec-review · reviewing-brief 가 rc 3 이면 산출물을 지운다」(L243-246)는 두 skill 의 펜스와 맞고(spec-review L438 · reviewing-brief L450), 이 파일에서 엔진에 관한 틀린 말은 찾지 못했다.

## 못 본 것
- `shared/tests/fixtures/docreview/cases*.sh` 와 변이 매트릭스는 검색으로만 봤다. 지울 때 깨질 테스트 목록은 완전하지 않다.
- spec-distill 의 doc-critic-web · doc-recritic 사본은 `copy-of:` 표시만 확인했고 정본과 글자를 대조하지 않았다.
- 계획 문서의 D13 표는 코드와 칸마다 대조하지 않았다(RC7 은 intent-pass 한 사건으로 확인).
- Grep · Glob 이 심볼릭 링크를 건너뛸 수 있어 「0건」은 일반 파일 기준이다. qg 의 엔진 파일은 docreview_state.py 와 run_docreview_codex_reviewer.sh 둘만 직접 열어 있음을 확인했다.
- 열린 PR 과의 겹침은 조사 폴더의 PR · 이슈 자료를 검색한 범위다. docreview 파일을 만지는 열린 PR 은 찾지 못했다.
- docreview 를 다룬 메모리 몇 개가 낡아 보인다(예: `feedback_docreview_finalize_once.md` — 지금 엔진은 두 번째 finalize 에 앞 보고서를 다시 낸다). 구역 밖이라 주장으로 올리지 않았다. OQ3 에서 메모리를 정리할 때 확인할 거리다.

## 이 구역 한눈에
- 절차서 본문의 명령 · 상태 값 · 처분은 코드와 거의 맞는다. 틀린 곳은 대부분 사라진 seed 자리를 아직 세는 글이다(RC1-RC6 · RC18 · RC19). #487 이 이름으로 적은 것은 그중 일부다.
- 쓰이지 않는 것은 fix 의 옛 사건 · 옵션, 질문 재료 옵션 둘, 재비판의 diff 슬롯, qg 의 generic 프로필과 러너, 호출자 없는 codex 함수다(RC9 · RC12-RC14 · RC20). 테스트 전용 CLI(RC11)는 지우는 값이 비싸다.
- 한 줄 고침은 한 PR 로 묶을 수 있다. 단 shared/docreview 의 배포 파일을 바꾸면 그 파일을 싣는 플러그인(spec-distill, 링크로 싣는 파일이면 quality-gates 도)의 판을 올려야 한다.
~~~~

### 조사 7 — repo-researcher · R1 · 묶음 1
~~~~
조사 구역: quality-gates 스크립트. `plugins/quality-gates/scripts/` 의 73개 가운데 심볼릭 링크가 아닌 43개를 끝까지 읽었다. 읽기와 이름 검색만 했고, 스크립트나 테스트는 돌리지 않았다.

43개 모두 테스트 밖에서 부르는 곳이 있다. 통째로 죽은 스크립트는 없고, 죽은 것은 함수 · 옵션 · 하위 명령 단위다.

```yaml
repo_claims:
  # ── 틀린 정보 · 갈라짐 ──
  - id: RC1
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "echo '{\"codex_failed\": true, \"reason\": \"missing_project_dir\"}'"
    line: 159
    claim: "이른 실패 네 갈래(159 missing_project_dir · 163 project_dir_unreachable · 168 scratch_dir_uncreatable · 216 prompt_build_failed)는 최상위에 codex_failed 를 둔 평면 JSON 을 쓴다. 같은 파일의 머리 스키마(27–34행)와 나머지 실패 갈래(138 · 154 · 286행)는 `findings: []` + `meta:` 중첩이다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "skills/quality-pipeline/SKILL.md#codex 결과 판정(648–656행) 은 `meta.codex_failed` · `meta.reason` 을 읽는다. 평면 꼴이면 「키 부재 → degrade」 로는 가지만, 배너에 실을 meta.reason 자리에 값이 없다. runner_common.sh 머리도 이 러너를 중첩 YAML 계열로 센다"
    fix: "네 갈래를 runner_common.sh 의 write_failclosed 로 바꾼다(형제 docreview 러너가 이미 그렇게 한다)"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "Layer 1 isolation (was: frontmatter disallowedTools) is now provided by SKILL.md narrow Bash allowlist (this script path only)."
    line: 15
    claim: "격리 1층을 SKILL 의 좁은 Bash 허용 목록이 맡는다고 적었지만, SKILL 의 allowed-tools 에는 entry_preflight.py 한 줄뿐이고 이 러너는 없다. 바로 위의 「Replaces agent dispatch (agents/codex-reviewer.md)」 는 지워진 agent 이야기다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "skills/quality-pipeline/SKILL.md#allowed-tools(15–16행). plugins/quality-gates/README.md:21 은 격리를 `codex exec -s read-only` + 별도 프로세스 · 모델 패밀리로만 설명한다"
    fix: "1층 문장을 지우고 실제 격리(-s read-only)만 남긴다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "Tier B: \"codex is unavailable이면 continue without it — scope does not change this\" — floor(A, security-reviewer 등)"
    line: 9
    claim: "사라진 Tier A/B 구조를 SKILL 의 인용처럼 싣는다. 지금 SKILL 에는 Tier 낱말이 없고, codex 는 different-premise 각도다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SKILL.md:591 「If codex is unavailable, continue without it.」 · Step 4 각도 표(806–810행). 같은 옛 이름이 tests/test_codex_dispatch_invariant.sh:2 에도 있다"
    fix: "「different-premise 각도 — 부재는 공시만」 으로 바꾸고 테스트 머리도 함께 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/quality-gates/scripts/runner_common.sh"
    anchor: "source 하지 않는 러너 하나"
    line: 14
    claim: "이 파일을 source 하는 러너는 둘이고 run_artifact_codex_reviewer.sh 는 source 하지 않는다고 적었다. 실제로는 그 러너도 codex_profile_name 을 쓰려고 서브셸에서 source 한다. 스키마가 다르다는 뒤쪽 설명은 맞다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "run_artifact_codex_reviewer.sh:124–137. 정본 shared/codex/runner_common.sh 와 사본 plugins/spec-distill/scripts/runner_common.sh 에도 같은 글이 있다"
    fix: "「평면 YAML 러너는 codex_profile_name 만 쓴다」 로 정본을 고치고 사본 둘을 맞춘다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "plugins/quality-gates/scripts/runner_common.sh"
    anchor: "synthesize_artifact_findings.py:85-93 · codex_findings_to_yaml.py:89-103 · synthesize_findings.py:37-42 · run_codex_reviewer.sh:92"
    line: 21
    claim: "주석의 줄번호 인용 넷이 모두 어긋났다. 지금 자리는 `_is_findings_doc` 96행, `yaml_emit` 113행이다. synthesize_findings.py 37–42행은 import 줄이고, run_codex_reviewer.sh 92행은 경로 절대화 줄이다."
    touches: []
    decides: [OQ1]
    kind: 틀린정보
    harm: 낮음
    evidence: "synthesize_artifact_findings.py:96 · shared/codex/codex_findings_to_yaml.py:113. 같은 부류로 verdict.py:64 의 `shared/tests/assert.sh:95`(field 는 102행), verdict.py:87 의 `diff-test-results.py` `read_text_or_fail4`(75-82행)가 있다. 뒤의 이름은 이제 없고 `read_text`(62–68행)다"
    fix: "줄번호를 빼고 함수 이름만 적는다(정본 + 사본 둘 + verdict.py)"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC6
    path: "plugins/quality-gates/scripts/runner_common.sh"
    anchor: "echo \"[spec-distill] fail-closed YAML 기록 실패: $out ($reason)\""
    line: 99
    claim: "두 플러그인이 같이 싣는 write_failclosed 가 오류 줄에 [spec-distill] 을 박아 둔다. quality-gates 에 실린 docreview 러너가 실패해도 spec-distill 의 오류로 보인다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 66–70행의 _degrade_if_empty 는 태그 대신 경로를 싣는다고 이유까지 적었다. 부르는 곳은 shared/docreview/scripts/run_docreview_codex_reviewer.sh:82"
    fix: "`[devbrew:codex]` 로 맞춘다(정본 + 사본 둘)"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "plugins/quality-gates/scripts/build_codex_prompt.py"
    anchor: "Substitutes into a template using str.replace"
    line: 5
    claim: "docstring 두 자리(5–6행 · 16–19행)가 str.replace 로 바꿔 넣는다고 하지만, 코드는 한 번에 도는 re.sub 이고 코드 주석이 그 까닭까지 적는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 167–185행"
    fix: "docstring 을 「한 번의 re.sub — 앞 칸 내용이 뒤 칸 자리로 다시 바뀌지 않는다」 로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "plugins/quality-gates/scripts/check-review-scope.sh"
    anchor: "consumed by SKILL.md Step 1b → 4.5"
    line: 10
    claim: "정직 판정 바닥(floor)과 「Resolved-scope file count」 정의가 SKILL Step 4.5 에 있다고 세 자리(7 · 10 · 53–54행)에서 말한다. 지금 정의는 Step 1b, 바닥은 Step 4 표의 `--reason scope-empty` 행이고, Step 4.5 에는 degraded 알림만 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SKILL.md:330 · 821 · 868, 요구 표 V7 「Step 1b · Step 4」(1658행). 같은 옛 자리를 SKILL.md:316(「정의는 Step 4.5 \"Resolved-scope file count\" 참조」)과 tests/test_qg_false_clean_floor.sh:5 · 27 도 가리킨다"
    fix: "네 자리의 Step 이름을 1b · 4 로 고친다. SKILL.md:316 은 모델이 읽는 글이라 먼저 고친다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC9
    path: "plugins/quality-gates/README.md"
    anchor: "`DEVBREW_QUALITY_GATES_GC_VERBOSE`: unset (`1`로 설정 시 GC sweep 진단을 stderr로)"
    line: 450
    claim: "README 는 GC 진단이 stderr 로 간다고 하지만 qg-gc.py 는 stdout 에 쓰고, 그 머리 주석도 stdout 이라 한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "scripts/qg-gc.py:13 · 116–117, tests/e2e-scenarios.md:160 도 stdout"
    fix: "README 를 stdout 으로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "plugins/quality-gates/scripts/setup-qg.sh"
    anchor: "두 가지만 한다: 세션 폴더(SID 가드) · 인자 거부."
    line: 3
    claim: "머리 글이 두 가지만 한다고 하지만 잠금 자리 파일(suite-lock-path.txt)도 쓰고, 앞 실행의 e2e 앱도 내리고, TTL GC 도 돌린다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 221–226행 · 298–301행 · 305–306행"
    fix: "머리 글에 세 가지를 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC11
    path: "plugins/quality-gates/scripts/resolve-topic.sh"
    anchor: "소비자(PR4)가 `status:` 를 판정으로 옮긴다"
    line: 13
    claim: "이미 있는 소비자를 앞으로 올 PR4 로 말한다(13 · 199행). 받는 옵션 `--seal <commit>` 은 머리 Subcommands 와 usage 줄(39행)에 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "판정으로 옮기는 곳은 scope_tuple.py#STATUS_TO_REASON 이고, `--seal` 은 같은 파일 42–48행이 받고 topic-head.sh:89 가 쓴다"
    fix: "소비자 이름을 scope_tuple.py 로 적고 usage 에 `[--seal <commit>]` 을 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "plugins/quality-gates/scripts/synthesize_findings.py"
    anchor: "입력(합성):"
    line: 11
    claim: "docstring 의 입력 목록에 `--recritic-slot` 이 빠졌다. SKILL 의 두 합성 펜스가 이 옵션을 네 번씩 넘기고, 재비판자를 죽은 것으로 셀지 이 값이 정한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 910행의 옵션 정의 · SKILL.md:741 · 779–780 · 832–833"
    fix: "목록에 한 줄 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC13
    path: "plugins/quality-gates/scripts/artifact_path_auth.py"
    anchor: "Mirrors the realpath-under-root guard used by the code pipeline SKILL"
    line: 5
    claim: "코드 파이프라인 SKILL 의 realpath 가드를 본떴다고 하지만 그 SKILL 에는 realpath 가드가 없다. 파이프라인은 이제 코드를 고치지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates 를 `realpath` 로 찾으면 skills/ 아래 0건"
    fix: "Mirrors 문장을 지우고 규칙만 남긴다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC14
    path: "plugins/quality-gates/scripts/artifact_max_rounds.sh"
    anchor: "E3 computes this ONCE, puts it in the consent wording"
    line: 3
    claim: "E3 이 라운드 상한을 동의 문구에 싣는다고 하지만, 지금 E3 은 규모를 알리기만 하고 지출 승인을 묻지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "skills/artifact-critique/SKILL.md 의 E3(「지출 승인을 묻지 않는다」)"
    fix: "「알림에 싣고 루프도 같은 값을 쓴다」 로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC15
    path: "plugins/quality-gates/scripts/secret-scan.py"
    anchor: "The orchestrator gates on the literal `scan_ok: yes`"
    line: 5
    claim: "오케스트레이터가 이 줄로 거른다고 하지만, 거르는 것은 게시 스크립트다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "scripts/publish-comment.sh:146–152"
    fix: "주어를 publish-comment.sh 로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC16
    path: "plugins/quality-gates/scripts/codex_prompt_common.py"
    anchor: "grep -l … plugins/*/scripts/"
    claim: "소비자를 찾는 명령으로 적은 grep 에 `-r` 이 없어, 적힌 대로 폴더에 돌리면 파일을 찾지 못한다. runner_common.sh:7 도 같다. build_artifact_codex_prompt.py:17–18 의 「네 빌더」 는 지금 quality-gates 에 둘이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "이 구역의 빌더는 build_codex_prompt.py · build_artifact_codex_prompt.py 둘. 명령은 글만 읽고 판단했고 돌려 보지 않았다"
    fix: "`grep -rl` 로 고치고 빌더 개수를 뺀다(shared 정본부터)"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC17
    path: "plugins/quality-gates/scripts/synthesize_artifact_findings.py"
    anchor: "Schema: see plan Global Constraints \"데이터 계약\""
    line: 31
    claim: "스키마의 출처로 이름 없는 계획 문서를 가리켜 따라갈 수 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "가리키는 파일 이름이 없다"
    fix: "스키마를 이 docstring 에 짧게 적거나 줄을 지운다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  # ── 죽은 것 ──
  - id: RC18
    path: "plugins/quality-gates/scripts/runner_common.sh"
    anchor: "codex_extract_or_fallback()"
    line: 197
    claim: "부르는 곳이 없는 함수다. 파일 스스로 「지금 이 함수를 부르는 러너는 없다 … 지우는 것은 별도 PR」 이라 적어 두었고, 같은 함수가 세 벌 있다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "레포 전체(docs 의 archive · superpowers 제외)를 이름으로 찾으면 정의 셋(shared/codex · quality-gates · spec-distill)과 주석 · CHANGELOG 뿐이다. 118행과 tests/test_codex_extractor_positive_marker.sh:91 의 주석이 이 이름을 가리킨다"
    fix: "정본과 사본 둘에서 지우고 두 주석을 고친다. 188–196행의 「codex exec 를 여기 넣지 않는 까닭」 은 118행이 기대므로 남긴다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC19
    path: "plugins/quality-gates/scripts/verdict.py"
    anchor: "prior_of · --prior"
    line: 131
    claim: "`--prior` 와 prior_of() 는 테스트만 쓴다. docstring 도 「SKILL 은 더 부르지 않는다」 라 적었다. 설명의 「마지막 iteration」 은 없어진 반복 구조의 말이다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "호출은 tests/test_e2e_verdict.sh:93–120 · test_v1_verdict_line.sh:100. test_e2e_docs.sh:156 은 `--prior` 를 문서에서 찾는 낱말 목록에 두었다"
    fix: "옵션 · 함수 · 겹침 검사(333–340행) · 테스트 갈래를 함께 지운다. 테스트 삭제는 docs/testing.md 절차를 따른다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC20
    path: "plugins/quality-gates/scripts/verdict.py"
    anchor: "--excluded 는 받지 않는다 · --iter 는 받지 않는다"
    line: 308
    claim: "없앤 옵션 둘의 이름을 짚어 거절하는 갈래다. 부르는 글이 이 옵션을 더 넘기지 않아 테스트만 지나간다. 지워도 일반 오류로 같은 rc 2 가 난다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "tests/test_v1_verdict_line.sh:152–162 만 쓴다. 317행의 ap.error 가 모르는 인자를 rc 2 로 막는다"
    fix: "두 갈래와 그 단언을 지운다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC21
    path: "plugins/quality-gates/scripts/publish-comment.sh"
    anchor: "[--base <merge-base sha>]"
    line: 20
    claim: "`--base` 를 넘기는 곳이 없다. SKILL 은 `--body-file` 만 넘기고, 이름에 publish 가 든 테스트에도 없다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "SKILL.md:1590 · tests 의 *publish* 파일에서 `--base` 0건"
    fix: "옵션을 지우고 기준은 스크립트가 찾는 길 하나로 둔다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC22
    path: "plugins/quality-gates/scripts/discover-spec.sh"
    anchor: "--intent-out <file> [--base <sha> | --range <start> <end>]"
    line: 16
    claim: "`--base` 는 테스트만 쓴다. SKILL 과 codex 러너는 인자 없이 부르거나 `--range` 만 넘긴다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "SKILL.md:154 · 165, run_codex_reviewer.sh:187. 테스트는 tests/test_discover_spec.sh 여러 줄. README:371 · 390 이 쓰는 법으로 적는다"
    fix: "테스트용 이음매로 남긴다면 머리 글에 그렇게 적고, 아니면 테스트를 origin/HEAD 픽스처로 옮긴 뒤 지운다"
    size: 중간
    held_by: "없음"
    확신: 높음
  - id: RC23
    path: "plugins/quality-gates/scripts/qg_nonce.py"
    anchor: "split <리뷰 diff> <사본> -- <경로>..."
    line: 7
    claim: "`split` 하위 명령은 테스트만 부른다. 칸 사본 나누기는 `gen_files.py slot --paths-file` 이 맡고, 그쪽은 select_chunks 를 바로 쓴다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "tests/test_qg_nonce.py:98–222 뿐. 대체는 SKILL.md:451 · gen_files.py:353. hex · attach · check · check-reviewer 는 SKILL 이 쓴다"
    fix: "split() 과 CLI 갈래를 지우고, select_chunks 의 성질을 재는 시험은 gen_files 쪽으로 옮긴다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC24
    path: "plugins/quality-gates/scripts/scope_tuple.py"
    anchor: "usage: scope_tuple.py <스코프 파일>"
    line: 121
    claim: "명령줄 진입점을 부르는 곳이 테스트에도 없다. 합성기와 테스트는 모듈로 불러온다. angles.py 의 명령줄(`--angles`)은 테스트만 부른다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "synthesize_findings.py:43 · 45 가 import. scope_tuple 은 테스트도 import 만 한다(test_scope_tuple.sh:51). angles 는 test_angle_coverage.sh:487 · 637 · 658 등이 명령으로 부른다"
    fix: "scope_tuple 의 main 은 지운다. angles 의 main 은 테스트 이음매라고 적거나 테스트를 합성기 길로 옮긴다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC25
    path: "plugins/quality-gates/scripts/review-diff.sh"
    anchor: "--iter <N>"
    line: 4
    claim: "반복 번호 옵션인데 파이프라인은 늘 `--iter 1` 이다. 파일 이름 `review-i1.*` 과 qg_nonce.py 의 `review-i1` 고정도 같은 자취다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "SKILL.md:273 한 곳뿐. SKILL.md:9 「looks once」 · V9 「한 실행은 한 번 지나고」. 공유 정본 diff-test-results.py 의 `--iter 1`(differential-test.md:264)도 같은 꼴이다"
    fix: "지우려면 파일 이름 · SKILL · 세션 파일 문서 · 테스트가 함께 바뀐다. 이득이 작아 그대로 두는 것도 맞다"
    size: 큼
    held_by: "없음"
    확신: 중간
  - id: RC26
    path: "plugins/quality-gates/scripts/setup-qg.sh"
    anchor: "REMOVED_ARGS · GONE_ARGS · baseline-cache"
    line: 15
    claim: "v9 · v10 에서 없앤 인자(review · runtime · both · --skip-runtime / branch <name> · --reset · --gc · --pr-url · --plan)의 안내 갈래와 옛 폴더 baseline-cache 예약이 v19 에도 남아 있다. 지금도 동작하는 갈래라, 걷을지는 옛 사용자를 얼마나 볼지에 달렸다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "SKILL.md:45 v19.0.0. SKILL.md:97–99 가 GONE 인자의 동작(한 줄 안내 + exit 2)을 문서로 적는다"
    fix: "걷으면 모르는 인자 오류(154–157행)로 떨어진다. REMOVED_ARGS 는 「그대로 진행」 이 「멈춤」 으로 바뀌므로 동작 변경으로 알린다"
    size: 작음
    held_by: "없음"
    확신: 낮음
  - id: RC27
    path: "plugins/quality-gates/scripts/qg-gc.py"
    anchor: "LEGACY_SESSION_MARKERS = (\"files.md\", \"publish-eligible.md\", \"pipeline.md\", \"runtime-evidence.md\")"
    line: 57
    claim: "4.x · 9.x 가 남긴 폴더를 치우는 표지다. 주석은 「4.x 잔여가 전부 TTL 을 지나간 뒤 지운다」 고 했고 기본 TTL 은 24시간이다. 다만 그 뒤로 qg 를 한 번도 안 돌린 저장소에는 폴더가 남아 있을 수 있다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "같은 파일 40–57행. setup-qg.sh:279 가 이 튜플을 함께 읽는다"
    fix: "걷는 때를 정한다. 지울 때 setup-qg.sh:279 와 테스트를 함께 고친다"
    size: 작음
    held_by: "없음"
    확신: 낮음
  - id: RC28
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "DEVBREW_QUALITY_GATES_DISABLE_SPEC_CONFORMANCE 는 없어졌다"
    line: 182
    claim: "13.0.0 에서 없앤 스위치의 알림이 러너 안에 따로 있고, 은퇴 스위치를 모으는 switches.md 표에는 이 이름이 없다. 은퇴 스위치를 알리는 길이 둘로 갈렸다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/quality-gates/switches.md 표(은퇴 여섯 줄에 없음) · SKILL.md:591 이 이 줄을 따로 옮기라 한다 · README:512"
    fix: "switches.md 에 은퇴 행으로 옮기고 러너 갈래 · SKILL 문장 · 테스트(test_codex_runner_degrade_contract.sh:390–399)를 걷는다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC29
    path: "plugins/quality-gates/scripts/extract_codex_artifact_yaml.py"
    anchor: "{\"msg\": {…}} fallback"
    line: 63
    claim: "docstring 스스로 실제 codex 출력에 없는 꼴이라 한 대체 갈래가 남아 있다. extract_text 는 codex_jsonl.extract_last_agent_message 와 같은 일을 하는데, codex_jsonl.py docstring 이 이미 아는 예외로 적어 두었다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "같은 파일 63–69행 · codex_jsonl.py docstring"
    fix: "codex_jsonl 을 불러 쓰고 대체 갈래를 지운다"
    size: 작음
    held_by: "없음"
    확신: 중간

  # ── 중복 ──
  - id: RC30
    path: "plugins/quality-gates/scripts/review-diff.sh"
    anchor: "is_registered_wt"
    line: 284
    claim: "등록된 git worktree 인지 보는 코드가 둘이고 규칙이 다르다. 여기는 pwd -P 글자 비교뿐이고 목록을 못 얻으면 「등록 안 됨」 이다. qg-worktree.sh 는 같은 파일 비교(-ef)도 하고, 목록 실패를 rc 2 로 가른다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "scripts/qg-worktree.sh#wt_registered_branch"
    fix: "함수 하나를 같이 쓰거나 목록 실패 처리를 맞춘다. 결과가 실제로 달라지는 입력은 재현하지 않았다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC31
    path: "plugins/quality-gates/scripts/publish-comment.sh"
    anchor: "could not resolve to a repository|no such type pullrequest"
    line: 82
    claim: "gh 실패 글을 가르는 정규식과 안내가 discover-spec.sh 와 이 파일에 따로 있다. gh 글이 바뀌면 한쪽만 고쳐질 수 있다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "scripts/discover-spec.sh:223–231. gh 찾기와 origin 은 이미 gh-repo.sh 로 모았다"
    fix: "분류를 gh-repo.sh 로 옮긴다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC32
    path: "plugins/quality-gates/scripts/synthesize_findings.py"
    anchor: "_has_plain"
    line: 346
    claim: "작은 중복 셋이다. _has_plain 이 두 합성기에, 세션 id 문법이 setup-qg.sh:187 과 qg-gc.py:26 에, root_escapes 가 셸(setup-qg.sh:232)과 파이썬(gc_common.py:64)에 있다. 뒤의 둘은 주석이 서로를 가리킨다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "synthesize_artifact_findings.py:107"
    fix: "급하지 않다. _has_plain 만 한 곳으로 모을 만하다"
    size: 작음
    held_by: "없음"
    확신: 높음

  # ── 구역 밖에서 함께 본 것 ──
  - id: RC33
    path: "plugins/quality-gates/tests/e2e-scenarios.md"
    anchor: "Phase 1 · scout · synthesizer · plan-verifier · runtime-verifier"
    line: 47
    claim: "사라진 단계와 agent 이름으로 손 확인 시나리오를 적는다(47 · 56 · 86–131행). 스크립트 43개에는 이런 옛 Phase · 옛 agent 이름이 RC2 의 codex-reviewer.md 말고는 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "SKILL.md#Flow(187–202행)의 지금 단계와 agent(security-reviewer · code-recritic). scripts/ 를 이 이름들로 찾으면 0건"
    fix: "시나리오를 지금 흐름으로 다시 쓰거나 지운다(테스트 구역 조사와 합칠 것)"
    size: 중간
    held_by: "없음"
    확신: 중간
unanswered: "옛 인자 · 옛 표지(RC26 · RC27)를 아직 만나는 사용자나 폴더가 있는지는 레포가 답하지 못한다"
```

## 파일별 부르는 곳 (43개, 테스트 제외)

- **quality-pipeline SKILL 이나 그 reference 가 바로 부름**: check-review-scope.sh · discover-spec.sh · e2e-state.sh · gen_files.py · publish-comment.sh · qg-worktree.sh · qg_nonce.py · render-terminal.py · resolve-range.sh · resolve-topic.sh(detect) · review-diff.sh · review_batches.py · run_codex_reviewer.sh · seal-worktree.sh · setup-qg.sh · synthesize_findings.py · topic-head.sh · verdict.py · with-suite-lock.sh
- **artifact-critique SKILL 이 부름**: artifact_branch_guard.sh · artifact_change_signal.sh · artifact_commit.sh · artifact_max_rounds.sh · artifact_path_auth.py · artifact_stagnation.py · classify_artifact_target.py · run_artifact_codex_reviewer.sh · synthesize_artifact_findings.py
- **다른 스크립트를 거쳐 부름**:
  - 합성기 → angles.py · scope_tuple.py
  - topic-head.sh → combine-tips.sh
  - review-diff.sh → doc_paths.py
  - discover-spec.sh · publish-comment.sh → gh-repo.sh
  - publish-comment.sh → secret-scan.py
  - setup-qg.sh → qg-gc.py → gc_common.py
  - codex 러너 · 추출기 → build_codex_prompt.py · build_artifact_codex_prompt.py · codex_prompt_common.py · codex_jsonl.py · extract_codex_artifact_yaml.py · runner_common.sh
  - detect_codex.sh → codex-killswitch.conf
- **의도한 물리 사본(`copy-of:`, 결함 아님)**: codex_jsonl.py · codex_prompt_common.py · gc_common.py · runner_common.sh. `shared/tests/test_copy_of_contract.sh` 가 정본과 대조한다. 이 넷의 수리는 `shared/` 정본에서 시작하고 spec-distill 사본도 함께 바뀐다.

## 못 본 것

- 심볼릭 링크 30개는 이 구역이 아니라 내용을 조사하지 않았다(정본은 `shared/`). 인용을 확인하려고 `diff-test-results.py` 와 `codex_findings_to_yaml.py` 의 일부만 봤다.
- quality-pipeline SKILL.md 는 1–354행과 425–894행만 이어 읽었다. 나머지는 이름 검색으로만 봤다.
- 아무것도 돌리지 않았다. RC1 의 배너 사유 빠짐, RC16 의 grep 실패, RC30 의 결과 차이는 코드를 읽고 한 판단이다.
- qg-gc.py:62 의 「spec-distill 의 GC 에는 마커 식별이 아예 없다」 는 확인을 끝내지 못했다. `ledger_sweep.py` 에 `STATE_FILE = "docreview-state.md"` 가 있어 의심은 남는다.
- `held_by` 는 `prs/` 와 `issues/` 를 스크립트 이름과 핵심 낱말로 찾아 판단했다. #377 은 같은 파일 몇(synthesize_findings.py · publish-comment.sh · with-suite-lock.sh)을 다루지만 항목이 다르다. 열린 #508 은 quality-pipeline SKILL.md 와 README 를 고치므로 RC8 · RC9 · RC28 과 같은 파일에서 만난다. #504 는 README 를 고쳐 RC9 와 만난다.

## 이 구역 한눈에

통째로 죽은 스크립트는 없다. 죽은 것은 함수 하나(세 벌)와 테스트만 쓰거나 아무도 안 쓰는 옵션 · 하위 명령 몇이고, 대부분의 결함은 머리 주석이 옛 구조를 말하는 것이다.
먼저 볼 것은 셋이다: RC1(codex 이른 실패의 꼴이 달라 사유가 빠짐), RC2(없는 격리층을 있다고 말함), RC8(SKILL 본문까지 옛 Step 을 가리킴).
`harm: 높음` 은 없다. RC4 · RC5 · RC6 · RC18 은 `shared/codex/runner_common.sh` 한 파일이라 한 PR 로 묶을 수 있다.
~~~~

### 조사 8 — repo-researcher · R1 · 묶음 1
~~~~
구역 「spec-distill 문서와 agent」 조사 결과다. 읽기만 했고 고친 것은 없다. 셸이 없어 테스트는 돌리지 않았다.
경로는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 기준 상대경로이고, 줄 번호는 지금 브랜치(78fedff97) 기준이다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/templates/roadmap-template.md"
    anchor: "계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다."
    line: 18
    claim: "team 형식으로 만든 로드맵에도 이 옛 규칙이 그대로 실린다. 17행의 「계획의 설계에 없던 결정」 도 같다. 생성기는 team 일 때 layout 줄을 더하고 8행의 넘김 문장만 바꾼다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/spec-distill/references/conducting-team.md#계획 확인(26행) 「설계에 없던 결정이 없어도 묻는다」 · plugins/spec-distill/scripts/team_write.py#render_team_roadmap(OLD_HANDOFF → TEAM_HANDOFF 치환 하나)"
    fix: "render_team_roadmap 이 17–18행도 team 문장으로 바꾸게 하거나, 틀에서 이 두 줄을 형식에 매이지 않는 가리킴으로 바꾼다"
    size: 작음
    held_by: 없음
    확신: 높음

  - id: RC2
    path: "plugins/spec-distill/README.md"
    anchor: "지휘 절차는 아직 옛 형식(묶음 파일)을 쓰고, 새 형식을 기본으로 켜는 일은 지휘 절차 개편이 합니다"
    line: 194
    claim: "지휘 절차는 이미 team 형식을 다룬다. 아직 사실인 것은 만들 때의 기본값이 옛 형식이라는 부분뿐이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/spec-distill/references/conducting-team.md#3행 · references/conducting.md#47행 · references/epic-handoff.md#20행 · skills/epic-conductor/references/qg-review.md#90–91행이 team 을 지휘한다. 기본값: scripts/roadmap_write.py 의 `--layout` 에 기본값 없음(671행)"
    fix: "「지휘 절차는 두 형식을 다 다룬다. `--layout team` 을 주지 않으면 옛 형식으로 만든다」 로 바꾼다"
    size: 한줄
    held_by: "없음 (#495 · #506 · #507 · #508 이 같은 파일을 고친다 — 충돌 주의)"
    확신: 높음

  - id: RC3
    path: "plugins/spec-distill/README.md"
    anchor: "CLAUDE.md 축 C 한계 / (CLAUDE.md 런타임 상태 & 훅) / **CLAUDE.md 레포 전용 값 금지**"
    line: 82
    claim: "82 · 154 · 161행이 지금 CLAUDE.md 에 없는 절을 출처로 든다. 뿌리가 같은 것으로, 69–162행의 「devbrew 철학」 과 Law · P · AP · C 번호(79행 「철학 P13」, 129행 「philosophy P2」, references/trivia-escape.md 3 · 10행 「philosophy P12」)를 풀어 주는 살아 있는 문서를 찾지 못했다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "CLAUDE.md 의 절은 원칙 · Git Workflow · 플러그인 · 글 넷뿐이다. docs 에서 philosophy 이름의 파일 0건. 번호 정의는 docs/archive 와 플러그인 안의 사용처에서만 나온다. shared/tests/test_charter_citations.sh 는 CLAUDE.md 가 하는 인용만 보고, CLAUDE.md 를 가리키는 인용은 보지 않는다"
    fix: "세 인용은 출처 이름을 떼고 규칙만 남긴다. 번호 체계는 남길지 걷을지 먼저 정한다 — docs/plugin-authoring.md 11행이 「Principles Instantiated」 절을 요구하고 25행이 「P8(Determinism Economy)」 를 출처 없이 쓰므로 함께 고친다. 번호 표기는 plugins · shared · tools 의 73개 파일에 약 305줄 나온다(CHANGELOG · 테스트 포함)"
    size: 중간
    held_by: 없음
    확신: 높음

  - id: RC4
    path: "plugins/spec-distill/templates/interview-seed-audit-template.md"
    anchor: "source: spec-distill intent-sync"
    line: 6
    claim: "이 틀로 문서를 만드는 단계가 없다. 의도 맞추기는 seed 와 seed audit 을 만들지 않는데 틀은 작성 지시를 그대로 싣는다(33행 one-line, 57–60행 지워진 「seed 템플릿」, 67–69행 리뷰 라운드와 append-verbatim, 73행 Phase 0, 79–81행 「이 skill 이」)."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "references/compression.md#65행 「지금 의도 맞추기는 seed 를 만들지 않는다」 · tests/test_intent_sync_wrap.sh#69행이 intent-sync 에 그 낱말을 금지. 살아 있는 쓰임은 제목 순서뿐이다: scripts/seed_review_log.py#AUDIT_HEADINGS · TEMPLATE_PATH, scripts/team_write.py#FRAMING_HEADS, skills/context-build/references/finishing.md#110행"
    fix: "파일은 지우지 않는다. 옛 기록을 읽을 때의 제목 순서와 꼴만 남기고 작성 지시를 걷는다. 이 틀을 읽는 테스트 여럿(test_seed_provenance.sh · test_framing_raw_source.sh · test_request_framing_open.sh · test_seed_at_path_handoff.sh · test_context_worktree_entry.sh · test_stage_prose_trim.sh · test_handover_repairs.sh · test_r2_bypass_residue.py)과 함께 고친다"
    size: 중간
    held_by: 없음
    확신: 높음

  - id: RC5
    path: "plugins/spec-distill/scripts/seed_review_log.py"
    anchor: "argparse.ArgumentParser(prog=\"seed_review_log.py\")"
    line: 354
    claim: "하위 명령(user-quotes · check-drops · log · one-line · append-verbatim)을 부르는 살아 있는 절차가 없다. scripts/seed_provenance.py 의 marks 도 같다. 부르는 것은 테스트와, 명령 둘을 적은 RC4 의 틀뿐이다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "이름으로 찾은 결과(docs/superpowers · docs/archive · CHANGELOG · tests 제외) — 실제 호출은 skills/context-build/references/seed-input.md#52행의 `seed_provenance.py classify` 하나다. seed_review_log 의 함수와 상수는 build_brief_bundle · check_verbatim_coverage · raw_source · record_source · team_write 가 import 한다"
    fix: "모듈은 두고 하위 명령과 marks, 그것만 보는 테스트를 지운다. RC4 와 한 PR 로 한다"
    size: 중간
    held_by: 없음
    확신: 중간

  - id: RC6
    path: "plugins/spec-distill/README.md"
    anchor: "리더 스크립트 둘은 나갑니다"
    line: 166
    claim: "「스크립트 넷 · 리더 스크립트 둘」 셈과 네트워크 설명이 낡았다. 네트워크를 쓰는 스크립트가 여기 적힌 둘보다 많다. 209행 「종료 코드는 둘 다」 의 「둘」 도 가리키는 대상이 사라졌다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "scripts/conductor_branch.py(push · fetch · ls-remote — 618 · 626 · 938 · 1008 · 1031행) · conductor_sync.py#157행 fetch · merge_prep.py#436행 fetch · 644행 gh · lookout_github.py. 같은 README 의 185 · 188행도 merge_prep 과 conductor_sync 가 fetch 한다고 적는다"
    fix: "개수를 빼고 네트워크 사실은 각 스크립트 항목에만 둔다. 209행은 `roadmap_status.py` · `check_bundle_coverage.py` 를 이름으로 적는다"
    size: 작음
    held_by: 없음
    확신: 높음

  - id: RC7
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| PyYAML | 리뷰 상태의 「돌아옴」 은 …"
    line: 11
    claim: "README 441행은 의존마다 없을 때의 동작이 이 문서에 있다고 하지만 codex CLI 와 project-init 이 없다. PyYAML 행도 「돌아옴」 만 적고 문서 리뷰 엔진과 원장 정리의 동작은 빠졌다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "README.md#Prerequisites(445–446 · 452 · 455행) · shared/docreview/scripts/docreview_state.py 의 `pyyaml_missing` 실패(148 · 296 · 325 · 953행) · scripts/ledger_sweep.py#252행"
    fix: "PyYAML 행에 엔진 실패와 「셀 수 없음」 을 더하고 codex · project-init 행을 더한다. 행 이름은 shared/tests/test_check_deps.sh#expected_names 가 정확히 대조하므로 함께 고친다"
    size: 작음
    held_by: "없음 (#495 가 같은 파일을 고친다)"
    확신: 높음

  - id: RC8
    path: "plugins/spec-distill/README.md"
    anchor: "이 플러그인의 agent 열이 frontmatter 에 / `blind-spot-prober.framing` 이 그 하나다"
    line: 83
    claim: "agent 는 열이 아니라 열하나이고(151행은 11종이라고 적는다), 면제 목록에 오른 이 플러그인의 칸은 하나가 아니라 둘이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/agents/ 의 11개 파일이 모두 input_slots 를 선언한다 · tools/adjudication/check_slots.py#EXEMPT_SLOTS 에 `(\"spec-distill:steelman-builder\", \"premises\")` 도 있다"
    fix: "개수를 빼고, 면제 목록은 스크립트를 가리킨다"
    size: 한줄
    held_by: "없음 (#506 이 relay-checker 를 지우면 agent 는 열이 되어 앞 절반은 다시 맞는다. 면제 쪽은 남는다)"
    확신: 높음

  - id: RC9
    path: "plugins/spec-distill/README.md"
    anchor: "두 proceed 게이트(spec-review 의 `## 게이트` 절 · context-build 종료 Step B)"
    line: 149
    claim: "이 정본을 함께 쓰는 게이트는 둘이 아니라 셋이다. 의도 맞추기의 끝 질문이 빠졌다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/references/proceed-gate.md#3–5행이 셋을 든다. 같은 README 의 42 · 138행도 의도 맞추기를 포함한다"
    fix: "「세 게이트」 로 고치고 의도 맞추기를 더한다"
    size: 한줄
    held_by: 없음
    확신: 높음

  - id: RC10
    path: "plugins/spec-distill/README.md"
    anchor: "끄면 skill 과 훅이 함께 꺼지고"
    line: 360
    claim: "이 플러그인에는 훅이 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/ 에 hooks 폴더가 없다 · 같은 README 의 266행 「설치되는 훅이 없다」 와 444행"
    fix: "「끄면 skill 과 agent 가 함께 꺼지고」 로 바꾼다"
    size: 한줄
    held_by: 없음
    확신: 높음

  - id: RC11
    path: "plugins/spec-distill/README.md"
    anchor: "agent의 *물리적* 분리"
    line: 78
    claim: "쓰기 도구 없는 agent 목록이 여덟만 든다. steelman-builder · integration-reviewer · relay-checker 도 쓰기 도구 없는 `tools:` 목록을 갖는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/agents/{steelman-builder,integration-reviewer,relay-checker}.md 의 `tools:`"
    fix: "agent 별 도구 나열을 걷고 `agents/*.md` 의 `tools:` 를 가리킨다"
    size: 한줄
    held_by: "#430(agent 의 `tools:` 제한을 걷는 이슈 — 이 문단 전체가 바뀔 수 있다) · relay-checker 부분은 #506"
    확신: 높음

  - id: RC12
    path: "plugins/spec-distill/README.md"
    anchor: "네 자리에 걸리고 검문소 셋"
    line: 100
    claim: "조사 주장 계약을 받는 agent 는 다섯이라 「네 자리」 와 맞지 않는다. skill 의 자리 나열도 open-researcher 를 빠뜨렸다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "`<claims_contract>` 를 싣는 dispatch — skills/context-build/SKILL.md 의 repo-researcher(297행) · open-researcher(380행) · coverage-mapper(486행 근처) · blind-spot-prober(543행), references/steelman.md#43행. 빠진 나열은 SKILL.md#301행"
    fix: "개수를 빼고 「조사 agent 와 본체의 직접 조사에 걸리고」 로 쓴다. SKILL 301행에 open-researcher 를 더한다"
    size: 한줄
    held_by: 없음
    확신: 중간

  - id: RC13
    path: "plugins/spec-distill/README.md"
    anchor: "검수 걸음의 도구 칸은 쓰기 도구 없는 agent 정의다"
    line: 121
    claim: "기본 걸음표의 검수 도구 칸에는 통합 리뷰어 말고 `quality-gates:quality-pipeline` 도 있다. 이것은 agent 정의가 아니라 skill 이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/references/walk-table.md#검수 행(14행) 「spec-distill:integration-reviewer · quality-gates:quality-pipeline」"
    fix: "「통합 리뷰어는 쓰기 도구가 없다」 로 좁힌다. 112 · 158행에 같은 사실이 이미 있어 줄을 지우는 길도 있다"
    size: 한줄
    held_by: "#506(relay-checker 와 회고 행의 도구를 지우고 README 도 고친다. 이 줄이 어떻게 바뀌는지는 diff 를 보지 못했다)"
    확신: 중간

  - id: RC14
    path: "shared/docreview/agents/doc-critic.md"
    anchor: "Use this agent to review a document (design doc · context brief · seed · generic doc)"
    line: 4
    claim: "seed 리뷰 프로필은 없어졌는데 description 과 엔진 절차가 아직 seed 를 리뷰 대상으로 든다. 자리: 이 정본과 그 사본 plugins/spec-distill/agents/doc-critic.md, shared/docreview/references/reviewing-document.md 67 · 73행."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/CHANGELOG.md#107행(프로필 제거 기록) · 남은 프로필은 plugins/spec-distill/references/docreview-profiles/ 의 brief.md · design-doc.md 와 quality-gates 의 generic.md"
    fix: "「seed」 를 뺀다. 정본과 모든 `# copy-of:` 사본을 함께 고친다. docreview_state.py 2104 · 2126행의 seed 분류는 옛 원장을 읽는 데 쓰이는지 보고 정한다"
    size: 작음
    held_by: 없음
    확신: 높음

  - id: RC15
    path: "plugins/spec-distill/README.md"
    anchor: "## 로드맵 · 에픽 묶음"
    line: 164
    claim: "README 에 Lookout 수집기(`scripts/lookout_*.py` 다섯)가 한 번도 나오지 않는다. 의존 문서는 이 수집기를 설명한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/lookout_{collect,doc,epics,github,sessions}.py · dependencies.md#35–36행"
    fix: "#495 머지 뒤 README 에 한 항목이 들어갔는지 보고, 없으면 더한다"
    size: 한줄
    held_by: "#495(Lookout 화면 — README 와 dependencies.md 를 고친다. 내용은 확인하지 못했다)"
    확신: 중간

  - id: RC16
    path: "plugins/spec-distill/agents/integration-reviewer.md"
    anchor: "Context: the conductor finished the suite comparison for a PR and assembled a review pack."
    line: 10
    claim: "예시는 리더가 묶음을 만들어 부른다고 하지만 지금은 머지 준비 담당자가 부른다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/skills/epic-conductor/SKILL.md#6 절 · README.md#112행 「머지 준비 담당자는 통합 리뷰어를 부르기만 하고」"
    fix: "예시의 the conductor 를 the merge-prep worker 로 바꾼다"
    size: 한줄
    held_by: 없음
    확신: 중간

  - id: RC17
    path: "plugins/spec-distill/templates/roadmap-template.md"
    anchor: "`references/conducting.md` 끝 절 「손으로 따르는 절차」"
    line: 15
    claim: "가리킨 절에는 절차가 없고 conducting-manual.md 를 가리키는 줄만 있어 한 번 더 건너간다. 이 문장은 새 로드맵마다 복사된다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/references/conducting.md#손으로 따르는 절차 → references/conducting-manual.md. 그 제목과 경로 하나는 scripts/conductor_toc.py(28 · 144행)가 읽으므로 지우지 않는다"
    fix: "틀이 `references/conducting-manual.md` 를 바로 가리키게 한다"
    size: 한줄
    held_by: 없음
    확신: 높음

  - id: RC18
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "네 자리가 같은 절차를"
    line: 322
    claim: "문서 리뷰 엔진을 쓰는 자리 수가 낡은 것으로 보인다. README 는 이 플러그인의 자리를 둘(design doc · brief)로 적고 seed 자리는 없어졌다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/README.md#96행 「문서 리뷰 자리(design doc · brief)」 · 397행 「문서 리뷰 엔진 자리 둘 전부」. quality-gates 쪽 자리는 세지 않았다"
    fix: "개수를 뺀다(「여러 자리가」)"
    size: 한줄
    held_by: 없음
    확신: 낮음
```

unanswered: 이 플러그인 안에 Law · P · AP · C 번호를 정의하는 살아 있는 문서가 없다는 것까지 확인했다. 그 체계를 되살릴지 걷을지는 레포가 답하지 않는다.

## 못 본 것
- **테스트:** 하나도 돌리지 못했다. 위 판정은 모두 읽어서 낸 것이다.
- **틀과 검사 스크립트:**
  - brief · audit 틀은 `check_brief.py` 의 규칙(건너뜀 자리, mapper 줄, 포화 줄, `contract: v2`)과 `check_verbatim_coverage.py` 의 종료 코드(0 · 1 · 3 · 4)까지만 맞춰 봤고 어긋남은 없었다. `check_brief.py` 전체를 읽지는 않았다.
  - `templates/team/{INTENT,RULES,HANDBOOK}.md` 는 읽었지만 `team_files.py` · `team_rules.py` · `team_check.py` 의 요구와 칸마다 대조하지 못했다.
- **README 에서 구현까지 내려가지 못한 문장:** 168행의 긴 머지 판정, 182–184 · 187–189행의 종료 코드, 198–200행의 `team_rules` · `start_bundle` · `human-check`, 166행의 gh 를 부르는 원장 명령 다섯, 97행의 엔진 내부 규칙.
- **dependencies.md 의 세션 기록 칸:** `human_lines.py` · `lookout_sessions.py` 와 대조하지 않았다.
- **held_by:** `prs/*.md` 와 `issues/*.md` 를 이 구역의 파일 경로로 찾아 정했다. PR 의 diff 는 볼 수 없었다. #495 · #506 · #507 · #508 이 README 를 고치므로 겹침은 머지 직전에 다시 봐야 한다.
- `plugins/spec-distill/` 에 `herdr/` 폴더는 이 브랜치에 없다(#495 가 더한다).

## 이 구역 한눈에
18건이다. 높음은 없고 중간 4건(RC1 · RC2 · RC3 · RC7), 나머지는 낮음이다. 실행에 닿는 것은 team 로드맵에 틀린 규칙을 복사하는 RC1 이다.
맞는 것: plugin.json 의 판 = CHANGELOG 최신 판, 설정 키 23개 표, 스위치 표 = `switches.md`, 진입 skill 여섯, README 가 이름으로 든 테스트와 reference 파일은 모두 있다.
되풀이되는 원인은 둘이다: 글에 박은 개수(RC6 · RC8 · RC9 · RC12 · RC18)와 없어진 seed 흐름의 흔적(RC4 · RC5 · RC14).
~~~~

### 조사 9 — repo-researcher · R1 · 묶음 1
~~~~
구역 「앞단 skill」 조사 결과다. 레포 뿌리(아래 `path` 의 기준): `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup`
방법: Read · Grep · Glob 만 썼다. 스크립트와 테스트는 하나도 돌리지 않았고, 스크립트 대조는 구현을 읽어서 했다. 바꾼 파일은 없다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "사용자-승인 박제(@사용자 종료 요청) — §Open Questions 참조"
    line: 631
    claim: "사용자가 일찍 끝낼 때 미충족 floor 를 닫는 근거 글에 S 번호가 없다. 이 글자대로 적으면 brief 구조 게이트가 그 행을 실패로 낸다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 높음
    evidence: "scripts/check_brief.py#coverage_anchor_failures(:975-1008) — closed 행의 evidence 에 `S<N>` 이 없으면 `evidence cites no S<N> anchor`. references/finishing.md:135-139 와 templates/interview-audit-template.md:32 는 `사용자-승인 박제(@S12)` 꼴로 맞게 적는다"
    fix: "`사용자-승인 박제(@S<n>)` 로 바꾸고 그 S 가 종료를 요청한 사용자 발화임을 밝힌다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC2
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "읽는 법 목록(「audit · seed → 걸음 2 의 기록 파일 하나」) + 워크트리 절"
    line: 86
    claim: "워크트리 절(:94-185)을 옛 글자 그대로 두고 앞의 대응 목록(:84-92)으로 읽게 한다. 이 파일에 없는 `## 확산`(:96,:101) · `## 1. 원문`(:101) · `## 상태`(:174) · `## 확정 — proceed 게이트`(:175) · audit §5(:179) · `@<seed 경로>`(:177)를 가리키고, 만들지 않는 seed 를 「쓴다」고 적는다(:173,:174,:179). :177 은 다음 세션 명령의 글자라 옮겨 읽지 않으면 틀린 명령이 된다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "같은 파일 :255 「다른 산출물(seed …)은 만들지 않는다」, 실제 절은 걸음 2 · 걸음 5 와 `## 모델의 메모`"
    fix: "워크트리 절을 새 이름으로 고쳐 쓰고 대응 목록을 지운다(글자를 잡는 테스트의 newtext 도 함께)"
    size: 작음
    held_by: "#488 (:169 로 적은 `## 확정` 한 자리만 — 지금 :175)"
    확신: 높음

  - id: RC3
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "framing-web:begin — 「audit ### 이름 조회」"
    line: 274
    claim: "이름 조회 펜스의 표지가 `framing-web` 이고, 출력(:277)은 이 skill 에 없는 「audit ### 이름 조회」 에 적으라고 한다. 바로 위 :272 가 그 말을 `## 모델의 메모` 로 풀어 읽으라고 덧붙인다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 :90 · :272 — 실제 자리는 기록의 `## 모델의 메모`"
    fix: "echo 글과 표지를 새 이름으로 바꾸고 :272 의 풀이를 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC4
    path: "plugins/spec-distill/skills/context-build/references/finishing.md"
    anchor: "종료 driver (파일 머리)"
    line: 7
    claim: "종료 조건을 「포화이거나 사용자 종료」 둘로만 적는다(:7, :12-13). 다른 자리는 「모델 판단으로 건너뜀」 도 받는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "skills/context-build/SKILL.md:622,:637 · references/saturation.md:139-149 · 같은 finishing.md:23 · scripts/check_brief.py#SKIP_LINE_RE(:1545) 가 세 번째 길을 받는다"
    fix: "머리글에 건너뜀을 더하거나, 종료 조건을 한 곳만 두고 나머지는 가리킨다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC5
    path: "plugins/spec-distill/references/proceed-gate.md"
    anchor: "context-build 가 실례다 — `finishing.md` 에 … 「C4 재결정 프로토콜」이라는 별개 이름의 인라인 프로즈"
    line: 171
    claim: "실례로 든 「C4 재결정 프로토콜」 이 finishing.md 에 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill 전체에서 그 말은 proceed-gate 자신 · CHANGELOG.md:6388 · tests/test_conducting_interview_stage.sh:208 주석에만 있다"
    fix: "괄호 속 실례를 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC6
    path: "plugins/spec-distill/references/proceed-gate.md"
    anchor: "세 번째 skill 이 이 계약을 채택하면 같은 요구를 자동으로 받는다"
    line: 156
    claim: "세 번째 채택자를 앞으로 올 일로 말하지만 채택자는 이미 셋이다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "같은 파일 :3-5(「셋째가 그것을 채택했다」) · :178(「세 skill 의」)"
    fix: "「새 skill 이 채택하면」 으로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC7
    path: "plugins/spec-distill/references/trivia-escape.md"
    anchor: "philosophy P12"
    line: 3
    claim: "앞단 글이 정의가 없는 원칙 번호를 근거로 인용한다. trivia-escape:3,:10(philosophy P12) · compression:70(「철학 P23 — Decisions Stay Refutable」) · proceed-gate(P17 · P23 · AP2 · AC19) · intent-sync SKILL:357,:366(AP2 · P23) · context-build SKILL:173,:233,:406,:594(P21 · P23 · P17) · finishing:80,:99,:205,:592,:702 · seed-input:43 · state-file:33 · state-migration:64(P14) · steelman:1,:48(P17 · AP16)."
    touches: []
    decides: [OQ1, OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "이름에 philosophy 가 든 파일이 레포에 없고, 지금 CLAUDE.md 에 Law · P · AP 번호 절이 없다. proceed-gate 의 P23 처럼 그 자리에서 뜻을 함께 적은 곳은 번호만 남는 문제다"
    fix: "번호를 떼고 뜻을 한 구절로 쓴다. 번호 글자를 잡는 테스트가 있는지 먼저 찾는다. plugins/spec-distill/README.md `## Principles Instantiated`(:67-)도 같은 뿌리다(구역 밖)"
    size: 중간
    held_by: "없음"
    확신: 높음

  - id: RC8
    path: "plugins/spec-distill/references/compression.md"
    anchor: "## 덜어 낸 것은 표에 남는다 · ## 확정 표시와 마지막 문단"
    line: 15
    claim: "두 절(:15-23, :54-66)이 지금은 없는 seed 만들기 단계를 설명한다. 이 파일을 읽는 지금 단계는 context-build 의 brief 압축(finishing.md:3)뿐이다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "같은 글 :19-20,:65 「지금 의도 맞추기는 seed 를 만들지 않는다」"
    fix: "두 절을 지우고 brief 쪽 자리(Step B-0 의 「확정으로 올리지 않은 발화」)만 남긴다"
    size: 작음
    held_by: "#487 (옛 seed 정리 — 이 파일을 이름으로 들지는 않는다)"
    확신: 높음

  - id: RC9
    path: "plugins/spec-distill/references/compression.md"
    anchor: "## 문장 하나에 적용하는 세 물음 — 「빼면 표에 남긴다」"
    line: 44
    claim: "세 물음(:44-47)이 뺀 문장을 「표」 에 남기라고 하는데, 그 표는 옛 seed audit 템플릿에만 있다. 지금 brief 압축에는 적을 표가 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "「덜어 낸 것」 은 skills · references · templates 에서 compression.md 와 templates/interview-seed-audit-template.md:51-60 에만 있고 templates/interview-audit-template.md 에는 없다"
    fix: "brief 에서 뺀 것이 남는 실제 자리(audit 의 해당 절)로 바꾸거나 「표에 남긴다」 를 뺀다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC10
    path: "plugins/spec-distill/references/compression.md"
    anchor: "## brief 가 이 계약을 게이트로 집행한다"
    line: 49
    claim: "제목과 본문 첫 문장이 같은 문장이다. finishing.md:5 는 같은 내용을 「오늘부터 context-brief 도 …」 라는 지난 시점 말로 되풀이한다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "skills/context-build/references/finishing.md:5"
    fix: "본문 첫 구절과 finishing 의 「오늘부터」 문장을 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC11
    path: "plugins/spec-distill/skills/context-build/references/steelman.md"
    anchor: "Law 2 분리 reviewer 는 오직 design doc 에만 적용"
    line: 142
    claim: "분리 리뷰어가 설계문서에만 붙는다고 하지만 brief 도 분리 리뷰를 받는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "skills/context-build/references/finishing.md:224(brief 의 「Law 2 분리 리뷰」) · skills/reviewing-brief/SKILL.md:178-179"
    fix: "「brief 와 설계문서에」 로 고치거나 문장을 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC12
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "다른 형태로 치환하면 … 사용자가 Step B에서 판정해야 합니다"
    line: 177
    claim: "허용하지 않는 꼴로 비밀값을 가리면 Step B 에서 사용자가 판정한다고 적었는데, 원문 대조 위반(rc 1)은 그보다 앞선 brief 리뷰 진입 게이트에서 차단된다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "skills/reviewing-brief/SKILL.md:260 「`1` 위반(`missing_ids`/`not_contained`) — 차단」 · scripts/check_verbatim_coverage.py#EXIT_VIOLATION(:95)"
    fix: "「리뷰 진입에서 막힌다」 로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC13
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "Agent({ description: \"Map coverage dimensions\" … })"
    line: 486
    claim: "seed 갈래가 기본값으로 남아 있다. coverage-mapper dispatch 문구가 seed 를 전제하고 기록 갈래는 :451 의 산문이 덮어쓴다. :576,:580 은 지금 단계를 「framing」 으로 부른다. seed 전용 글은 SKILL :60-64,:445,:500-504,:608-617 · seed-input.md 전체 · state-file.md:70-108 · finishing.md:87-112 · worktree-entry.md:36-45,:98-100 에도 있다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "skills/intent-sync/SKILL.md:255 — seed 를 만들지 않는다. 받는 쪽은 아직 옛 seed 를 받으므로 죽은 글은 아니다(README.md:94)"
    fix: "기록 갈래를 기본 문구로 올리고 「framing」 을 새 이름으로 바꾼다. 옛 seed 받기를 끝낼 때 seed 전용 글을 한 번에 지운다"
    size: 큼
    held_by: "#487 (seed 받기 걷기 — dispatch 문구와 「framing」 이름은 이슈에 이름으로 없다)"
    확신: 높음

  - id: RC14
    path: "plugins/spec-distill/scripts/interview_state.py"
    anchor: "sp.add_parser(\"seed-audit-for-session\")"
    line: 341
    claim: "하위 명령 `seed-audit-for-session`(구현 :295-323, docstring :8)을 부르는 skill · agent · 훅 · reference 가 없다. 남은 것은 단위 테스트뿐이다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "skills · agents · hooks · references · templates · shared · tools 에서 이름 검색 0건. 앞단이 부르는 것은 `entry`(context-build SKILL:87)와 `migrate-legacy`(state-file:118)뿐이다"
    fix: "하위 명령과 그 테스트를 지운다"
    size: 작음
    held_by: "#442 (8번 — 근거로 든 `intent-sync/SKILL.md:399-402` 는 지금 375줄짜리 파일에 없다)"
    확신: 높음

  - id: RC15
    path: "plugins/spec-distill/scripts/seed_review_log.py"
    anchor: "CLI — check-drops · append-verbatim · log · one-line · user-quotes"
    line: 354
    claim: "이 CLI 를 부르는 단계가 없다. `seed_provenance.py marks` 와 `raw_source.py first-cell` 도 하위 명령을 부르는 단계가 없다. 세 파일의 다른 함수 · 명령은 살아 있어 파일째 지울 수는 없다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "이름이 남은 곳은 옛 양식 templates/interview-seed-audit-template.md:33,:69 · compression.md:65(「앞 판이 부르던」) · README.md:170 · CHANGELOG · 테스트. 모듈 함수는 raw_source · record_source · build_brief_bundle · check_verbatim_coverage 가 import 한다"
    fix: "쓰이는 함수만 남기고 CLI 갈래 · 테스트 · 글을 지운다"
    size: 중간
    held_by: "#487 (seed_review_log.py 는 docstring 만 이름으로 든다)"
    확신: 중간

  - id: RC16
    path: "plugins/spec-distill/skills/context-build/references/state-migration.md"
    anchor: "기존 필드(`web_*`·`trivia_escape_armed` 등)는 유지"
    line: 41
    claim: "`trivia_escape_armed` 는 스키마(SKILL.md:158)에 있지만 읽거나 바꾸는 코드가 없고, `web_*` 필드는 이 문장 말고는 없다. :5-6 의 「이 릴리스」 · 「직전 릴리스」 도 어느 판인지 알 수 없는 낡은 말이다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "plugins · shared · tools 검색에서 `trivia_escape_armed` 는 SKILL:158 · 이 줄 · tests/fixtures/state-legacy-interview-round.md:9 셋뿐이다"
    fix: "스키마에서 칸을 빼고 이 문장과 시점 말을 고친다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC17
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "steelman trigger 목록"
    line: 596
    claim: "SKILL 은 steelman trigger 를 셋으로 닫아 적고, reference 는 셋이 기본이며 다른 이유도 된다고 적는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "skills/context-build/references/steelman.md:8"
    fix: "SKILL 쪽에 「기본은」 을 더하거나 reference 를 가리킨다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC18
    path: "plugins/spec-distill/skills/context-build/references/steelman.md"
    anchor: "도구 · 라운드 규약의 `(Recommended)`·`(권장)` 접미사"
    line: 102
    claim: "라운드 규약에 추천 접미사가 있는 것처럼 말하지만, 라운드 규약은 화면의 질문에 추천 표시를 두지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "skills/context-build/SKILL.md:181 「화면의 질문에는 표시를 두지 않는다」"
    fix: "「라운드 규약의」 를 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC19
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "`DEVBREW_SPEC_DISTILL_DISABLE_WEB=1`: web landscape(R2) 비활성"
    line: 660
    claim: "스위치 설명이 landscape 만 끈다고 하지만 같은 스위치가 open-researcher · coverage-mapper · 맹점 조사 · steelman 의 웹에도 걸린다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 :344-353 · :458-471 · :528, references/steelman.md:29-45"
    fix: "「이 skill 의 웹 조사 전부」 로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC20
    path: "plugins/spec-distill/skills/context-build/references/state-file.md"
    anchor: "본문의 절은 아래가 전부다"
    line: 125
    claim: "본문 절을 전부 적었다고 하지만 `### 조사 <n> — …` 원문 블록이 목록에 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "skills/context-build/SKILL.md:164 · :428 — 조사 원문을 state 본문 그 블록에 남긴다"
    fix: "목록에 한 줄 더한다"
    size: 한줄
    held_by: "없음"
    확신: 낮음

  - id: RC21
    path: "plugins/spec-distill/skills/context-build/references/finishing.md"
    anchor: "주석 한 줄뿐인 bash 펜스"
    line: 324
    claim: "bash 펜스(:324-326) 안에 주석만 있어 돌릴 것이 없다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "펜스 본문 전체가 주석 한 줄이다"
    fix: "펜스를 풀어 문장으로 적거나 지운다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC22
    path: "plugins/spec-distill/skills/context-build/references/worktree-entry.md"
    anchor: "워크트리 접두 펜스 · 로컬 커밋 펜스"
    line: 51
    claim: "워크트리 펜스 둘(:51-77)이 intent-sync SKILL.md:113-129,:143-154 에도 있다. 앞 펜스는 거의 같은 글자이고, 뒤 펜스는 같은 판정을 `[[ =~ ]]` 와 `case` 로 따로 구현했다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 중간
    evidence: "skills/intent-sync/SKILL.md:113-129 · :143-154"
    fix: "한 스크립트(또는 공유 reference)로 모은다"
    size: 작음
    held_by: "#488 (worktree-entry 의 「언제」 표 겹침만)"
    확신: 중간

  - id: RC23
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다"
    line: 95
    claim: "같은 문단이 이 파일에 아홉 번(:95,:112,:322,:337,:438,:604,:617,:644,:655), intent-sync 에 한 번(:299), roadmap-draft 에 두 번, spec-review 에 한 번 나온다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill 검색 13건. shared/tests/test_plugin_root_no_cwd_fallback.sh · tests/test_conducting_reference.sh · tests/test_review_handoff_order.sh 가 이 말을 담고 있어 의도한 되풀이일 수 있다"
    fix: "skill 마다 한 번만 적고 나머지는 뺀다 — 먼저 위 세 테스트가 자리마다 요구하는지 확인한다"
    size: 작음
    held_by: "없음"
    확신: 낮음

  - id: RC24
    path: "plugins/spec-distill/skills/context-build/references/saturation.md"
    anchor: "모델 판단으로 건너뜀 — 필수 자리 둘 규칙"
    line: 139
    claim: "여러 규칙이 두 곳 이상에 풀어 적혀 있다. (가) 건너뜀과 필수 자리 둘: SKILL :310-311,:419-421,:443,:525,:588 과 이 절. (나) 종료 조건: SKILL :8,:121,:622,:637 · 이 절 · finishing :7,:23 — 여기서 이미 갈라졌다(RC4). (다) 차원 닫힘의 S 규약: SKILL :513-515 · finishing :136-138 — SKILL :631 이 갈라졌다(RC1). (라) `not_chosen` 되묻기: finishing :251-253 · reviewing-brief SKILL :261. (마) 후보 정보 여섯 칸: SKILL :327 · references/existing-first.md."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 중간
    evidence: "각 자리의 줄 번호는 claim 에 적었다. RC1 · RC4 가 되풀이에서 실제로 생긴 갈라짐이다"
    fix: "규칙마다 한 자리를 정본으로 두고 나머지는 한 줄로 가리킨다"
    size: 중간
    held_by: "없음"
    확신: 중간

  - id: RC25
    path: "plugins/spec-distill/skills/context-build/references/worktree-entry.md"
    anchor: "「언제」 표 · baseRef=head 근거 · 「워크트리 없음」 판독"
    line: 98
    claim: "이미 이슈가 쥔 결함이 그대로 남아 있다. 표의 겹치는 행과 「이미 워크트리를 물었다」 의 거짓 경우(#488), :98 의 baseRef=head 근거 · :100 문장 · :38 의 정확 일치 판독이 seed audit 템플릿 :74-75 의 `«워크트리 없음 — <이유>»` 와 어긋남 · finishing 의 「커밋 입력 부재」 문장(지금 :581,:589)(#480)."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: ".claude/survey-2026-12-23/issues/480.md · 488.md. #480 이 적은 줄 번호는 낡았다 — finishing :574·:582 → :581·:589, intent-sync :1180·:1185 → :334·:338"
    fix: "이슈대로 고치고 이슈의 줄 번호를 새로 적는다"
    size: 작음
    held_by: "#480 · #488"
    확신: 중간

  - id: RC26
    path: "plugins/spec-distill/scripts/state_path.py"
    anchor: "usage 문구"
    line: 433
    claim: "usage 가 앞단 펜스들이 부르는 하위 명령 `state-root-for` · `payload-root` · `path-inside` 를 빠뜨린다(구역 밖 파일)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일의 명령 갈래와 skills/reviewing-brief/SKILL.md:483-487 의 호출"
    fix: "usage 에 셋을 더한다"
    size: 한줄
    held_by: "없음"
    확신: 중간
unanswered: "글에 적힌 스크립트 호출이 실제로 도는지는 답하지 못했다 — 인자와 판결 줄을 구현과 글자로만 맞춰 봤다"
```

**스크립트 인터페이스에서 맞는 것(결함 아님)**
- `interview_state.py`: `entry` · `migrate-legacy` 의 옵션과 판결 줄
- `raw_source.py`: `locate` · `place` 의 옵션, 판결 줄, 종료 코드
- `record_source.py`: `place` · `check`
- `state_path.py`: 앞단이 부르는 하위 명령
- `roadmap_write.py check` · `seed_provenance.py classify` · `check_bundle_coverage.py` · `brief_review_state.py short` · `ledger_marker.py`
- `proceed-gate.md:193-196` 이 이름을 댄 테스트 다섯과 `research-claims.md:38` 이 가리키는 archive 문서는 모두 있다.

**열린 PR 과 겹침**: 이 구역에서 열린 PR 이 만지는 파일은 `references/brief-handoff.md` 하나다(#507 · #508).

## 못 본 것
- 실행으로 확인한 것은 없다. RC1 의 게이트 실패도 `coverage_anchor_failures` 를 읽고 낸 결론이다.
- `shared/` 스크립트(`model_tier.py` · `check_deps.py` · `repo_defaults.py` · `workspace.py` · `docreview_state.py`)는 하위 명령 이름과 일부 옵션의 등록만 검색으로 봤다. 판결 줄과 감시줄 글자는 맞춰 보지 않았다.
- 조사 agent 여섯은 입력 칸 이름만 검색으로 봤다. 본문 규칙이 dispatch 글과 맞는지는 읽지 않았다.
- `reviewing-brief/SKILL.md` 는 384-419줄을 읽지 않았고, finishing.md 가 이 파일의 절을 부르는 이름을 하나씩 맞춰 보지는 않았다. `state_path.py` 는 380줄부터만 읽었다.
- RC2 · RC7 · RC22 · RC23 · RC24 의 글자를 잡고 있는 테스트를 전수로 찾지 않았다. 고치기 전에 봐야 한다.
- `proceed-gate.md:80,:95` 의 「경로를 인자로 그대로 받는 진입 skill」 이 어느 skill 인지 글에 이름이 없고 한도 표(:85-89)에도 없다. 받는 쪽을 확인하지 못해 항목으로 세지 않았다.

## 이 구역 한눈에
- 스크립트 이름 · 옵션은 대부분 맞다. 실제 흐름을 막는 것은 RC1 하나다(일찍 끝낸 brief 가 게이트에서 실패한다).
- 가장 큰 덩어리는 옛 seed · framing 흔적이다(RC2 · RC3 · RC8 · RC9 · RC13 · RC14 · RC15). 일부는 #487 · #488 · #442 가 쥐고 있다.
- 나머지는 정의가 사라진 원칙 번호(RC7), 되풀이해 적다가 갈라진 규칙(RC4 · RC24), 한 줄 수리감이다.
~~~~

### 조사 10 — repo-researcher · R1 · 묶음 1
~~~~
조사 구역은 「리뷰 skill 둘」이다. 작업 루트는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이고, 아래 경로는 이 루트 기준 상대경로다. 읽기와 Grep 으로만 확인했다(Bash 가 없어 스크립트를 실행하지 않았다).

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "아니면 그 갈래의 앵커 줄로 고쳐 쓴다"
    line: 262
    claim: "first_cell 차단 행은 복구 길을 둘만 적는다 — 「찾음이면 place, 아니면 그 갈래의 앵커 줄로 고쳐 쓴다」. 구현은 의도 맞추기 기록으로 시작한 결과물의 불일치(record_mismatch)도 같은 사유로 막는데, 그 복구인 `record_source.py place` 가 행에 없다. 원인 설명도 「framing 기록과 다르거나」뿐이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/spec-distill/scripts/check_verbatim_coverage.py#record_cell(343–356) · #FIRST_CELL_RECORD(126–127, 「기록을 손으로 옮기지 않고 record_source.py place 로 다시 싣는다」). 검사 출력에 바른 길이 나오므로 해가 줄어든다. 표만 따르면 손으로 고치게 된다."
    fix: "원인에 「의도 맞추기 기록과 다르다」를, 괄호에 「기록으로 시작했으면 record_source.py place」를 더한다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC2
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "## 진입 검사 · review-entry 펜스"
    line: 49
    claim: "이 펜스가 부르는 review_entry.py 는 은퇴한 스위치를 알릴 뿐이고 정상이면 늘 진행이다. 그런데 스크립트가 깨지면 `DISABLED:entry_check_failed` 로 리뷰 전체를 멈춘다. `DISABLED:<사유>` 는 이제 사유가 하나뿐이다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 중간
    evidence: "plugins/spec-distill/scripts/review_entry.py 머리 docstring · REVIEW_TOKENS · GONE_TOKENS · AUTOREVIEW_VAR(15–20). 은퇴 알림은 둘로 갈려 있다 — 이 토큰들은 switches.md 에 없고, 표의 `spec-distill:review-entry`(switches.md:20)는 바로 앞의 scripts/entry_preflight.py 가 알린다. README.md:415–420 은 이 진입 검사가 알린다고 적는다."
    fix: "은퇴 토큰을 switches.md 표로 옮겨 entry_preflight.py 하나로 알리고, 펜스 · review_entry.py · 그 테스트를 걷는다. 작게는 실패해도 진행하고 알림만 못 했다고 말한다. 걷기 전에 이 장치를 정한 설계 결정을 확인한다(확인하지 않았다)."
    size: 중간
    held_by: "없음"
    확신: 중간

  - id: RC3
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "ask-material --fix-rows / --ask-rows"
    line: 2949
    claim: "두 옵션을 부르는 skill 이 없다. 유일한 호출자였던 intent-sync 펜스가 PR #475 로 걷혔고, 남은 쓰임은 엔진 자체 테스트뿐이다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "`fix-rows|ask-rows` Grep(docs/superpowers · archive 제외): docs/removed-tests.md:397 부근, plugins/spec-distill/tests/test_ask_material_wiring.sh:52(두 SKILL 이 받지 않음을 단언), shared/tests/test_docreview_ask.sh, shared/tests/fixtures/docreview/cases_ask.sh:244–266 이 전부다."
    fix: "옵션 · `_ask_bundles` 의 해당 갈래 · 테스트를 걷는다. 또는 RC4 를 고치는 데 다시 쓴다. 둘을 함께 정한다."
    size: 작음
    held_by: "없음 (이슈 #487 은 같은 뿌리지만 이 옵션을 적지 않았다)"
    확신: 높음

  - id: RC4
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "질문마다 엔진의 질문 재료(ask-material) 한 묶음을 쓴다 · 「적용 / 적용하지 않음」도 같다"
    line: 31
    claim: "절차서는 질문마다 재료 한 묶음이 있고 수정 행도 같다고 한다(31 · 44줄). 두 SKILL 의 펜스는 --fix-rows · --ask-rows 를 넘기지 않으므로, 승인 게이트 1단계에 남은 수정 행과 막지 않는 ask 행에는 묶음이 나오지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "plugins/spec-distill/skills/spec-review/SKILL.md:589 · reviewing-brief/SKILL.md 의 ask-material 펜스(683 부근) · docreview_state.py#cmd_ask_material · #_ask_bundles. 코드를 읽은 결론이고 실행해 보지 않았다."
    fix: "승인 게이트에서 열린 행의 재료도 내게 하거나, 절차서에 「재료가 없는 행은 gate --render 의 글로 짠다」고 적는다."
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC5
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "형제 `intent-sync` 도 `-eq 3` 이다 · 「seed — 계수만」 · 「advisory 축이 공집합인 프로필(seed)」"
    line: 23
    claim: "걷힌 intent-sync · seed 리뷰 자리를 지금 있는 것처럼 말한다. 같은 뿌리의 자리: 절차서 23 · 67 · 73줄, spec-review/SKILL.md:322 「네 자리가 같은 절차를 쓰기 때문에」, shared/docreview/agents/doc-critic.md:4 의 「seed」, run_docreview_codex_reviewer.sh:24 · 271 의 「프로필 넷」, docreview_state.py 2104 · 2126 · 2514 의 seed 주석."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "절차서를 Read 하는 skill 은 둘뿐이다(spec-review:319 · reviewing-brief:344). 배포 프로필은 셋이다 — plugins/spec-distill/references/docreview-profiles/{brief,design-doc}.md · plugins/quality-gates/references/docreview-profiles/generic.md. seed.md 는 shared/tests/fixtures/docreview/ 에만 있다."
    fix: "seed · intent-sync 언급을 걷고 「네 자리」 · 「프로필 넷」을 개수 없는 말로 바꾼다. seed 픽스처와 엔진의 seed 분기는 따로 본다."
    size: 작음
    held_by: "#487 (글자로 적힌 것은 절차서의 「형제 intent-sync 도 -eq 3」 한 자리뿐이고 나머지는 없음)"
    확신: 높음

  - id: RC6
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "상태 디렉토리 도출 줄 묶음 · ledger-guard 긴 줄 · codex-gate 주석"
    line: 179
    claim: "두 SKILL 과 절차서에 같은 블록이 되풀이된다. STATE_DIR 도출 묶음은 spec-review 약 9곳 · reviewing-brief 약 8곳, 표지 확인 긴 줄은 spec-review 4곳(334 · 577 · 640 · 763) · reviewing-brief 2곳 · finishing.md 1곳이다. reviewing-brief 의 `drop_bundle` 함수는 두 번(223 · 298) 나온다. 「4개씩 분할 · 두 단계」 문단은 절차서와 두 SKILL 에, 「라벨의 항목별 내용」 · 선택지 규칙은 절차서와 spec-review(593)에 있다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 중간
    evidence: "shared/docreview/references/reviewing-document.md 28–42줄. spec-review:322 는 「절차를 여기 복사하지 않는다」고 하면서 549–557 · 593줄에서 8단계를 다시 적는다."
    fix: "절차 문단은 절차서 하나에 두고 SKILL 은 가리킨다. 도출 · 표지 확인은 스크립트 한 명령으로 모은다. 사본을 대조하는 테스트가 있는 것은 함께 옮긴다."
    size: 큼
    held_by: "로드맵 docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief E4"
    확신: 높음

  - id: RC7
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "상태 디렉토리는 state_path.py 리졸버(세션)와 엔진의 state-dir-for(문서)로 연다"
    line: 176
    claim: "`## 입력` 의 상태 디렉토리 펜스(179–192)는 바로 다음 ledger-open 펜스(226–272)가 같은 도출 · 같은 종료 안내를 다시 하므로 따로 하는 일이 거의 없다(리졸버 파일 부재 안내만 고유). 이 펜스의 181 · 182줄과 profile-content 펜스의 462 · 463줄은 다른 사본에 있는 `|| true` 가 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "같은 파일 229 · 283–284 · 299–300 · 573–574 · 623–624줄은 `|| true` 가 있다. 387–388줄 주석은 앞 블록의 `set -e` 가 따라올 수 있으니 rc 를 잡으라고 한다."
    fix: "179–192 펜스를 ledger-open 으로 합치고 남는 두 줄에 `|| true` 를 맞춘다."
    size: 작음
    held_by: "skill-size-compaction 로드맵 E4 (겹침 합치기 — `|| true` 차이는 적혀 있지 않다)"
    확신: 높음

  - id: RC8
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "## 프로필"
    line: 307
    claim: "`## 프로필` 펜스(309–312)는 PROFILE 변수만 대입하고 끝난다. Bash 호출마다 새 셸이라 값이 남지 않고, 쓰는 두 펜스(347 · 466)가 각자 다시 대입한다. 따로 돌리면 하는 일이 없다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "같은 파일 345–347줄 주석 「앞 펜스의 대입이 여기로 오지 않는다」. 절차서의 선결 `init --profile` 이 이 값을 쓰므로 경로 안내로서는 뜻이 있다."
    fix: "펜스를 걷고 「프로필은 `${CLAUDE_PLUGIN_ROOT}/references/docreview-profiles/design-doc.md` 로 고정」 한 줄로 바꾼다."
    size: 한줄
    held_by: "skill-size-compaction 로드맵 E4 (적혀 있지는 않다)"
    확신: 중간

  - id: RC9
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "입력 슬롯 셋 … 그 외 아무것도 넣지 않는다"
    line: 26
    claim: "재비판 입력을 절차서는 셋(+있으면 related-changes)이라 하고, 두 SKILL 은 다섯(diff · related_changes 선택)이라 한다. SKILL 은 「diff 를 싣는 것은 코드 경로뿐」이라 하지만 doc-recritic 에 diff 를 싣는 호출자를 찾지 못했다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "spec-review/SKILL.md:510–513 · reviewing-brief/SKILL.md:612 부근 · shared/docreview/agents/doc-recritic.md#input_slots. plugins/quality-gates(CHANGELOG · tests 제외)에는 doc-recritic · doc-critic 언급이 없다. quality-gates 의 `<diff_file>` 은 자기 재비판자의 것이다."
    fix: "diff 슬롯과 「이 변경이 도입했는가」 축을 걷고 세 글을 「문서 · 지적 · 프로필 + 선택 related_changes」로 맞춘다."
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC10
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "지우지 못하면 `: > codex.yaml` 로 0바이트로 만든다"
    line: 22
    claim: "codex 산출물을 비우는 법이 갈라졌다. 절차서는 링크를 따라가는 `: >` 를, 두 SKILL 의 실제 펜스는 링크를 따라가지 않는 `nofollow_write.py empty` 를 쓴다. 절차서대로 손으로 하면 링크가 가리키는 파일을 비울 수 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "spec-review/SKILL.md:396 · reviewing-brief/SKILL.md 의 codex-gate 펜스 · shared/docreview/scripts/nofollow_write.py"
    fix: "절차서 문장을 `nofollow_write.py empty --out` 으로 바꾼다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC11
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "이 파일의 bash 블록은 전부 이 머리의 줄들로 시작하고"
    line: 33
    claim: "사실이 아니다. 여러 블록이 머리 전체를 싣지 않는다 — ledger-open(106)은 degrade 원장 · payload 경로 검사 줄이 없고, 표지 확인(361)은 한 줄뿐이며, codex 펜스(373)는 PR 대신 SD 를 쓴다. 넘겨받기(161) · check_deps(200) · 프로필(272) · model_tier(566 · 590 · 618) · extra-approval(672) · ask-material(683)도 그렇다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 39–52줄(머리)과 107–117 · 362 · 374줄 비교"
    fix: "「머리를 스스로 싣지 않은 블록과 엔진 호출에는 머리를 앞에 붙인다」로 고치고 어느 블록이 스스로 서는지 밝힌다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC12
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "--bundle <에픽 묶음|context brief>"
    line: 13
    claim: "`--bundle` 이 받는 것을 둘로만 적는다(7 · 13 · 132줄). 스크립트는 team 형식 과제 파일(INTENT.md, `type: job`)도 받고 전용 안내를 낸다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/spec_review_bundle.py 의 `type: job` 갈래 · TEAM_NOTICE. 같은 스크립트의 거부 글도 이 종류를 빠뜨린다."
    fix: "세 자리와 스크립트의 거부 글에 「team 과제 파일(INTENT.md)」을 더한다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC13
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "라운드 4 는 사용자가 승인 게이트에서 열어야만 돈다"
    line: 5
    claim: "상한을 바꿀 수 있다고 하면서 「라운드 4 이상」을 고정으로 말한다. 자리: 절차서 5 · 16줄, spec-review:324, reviewing-brief:366, plugins/spec-distill/README.md:153. 같은 절차서 78줄의 「(≤10줄)」도 목록 줄 수 기본값에서만 맞다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "docreview_state.py 의 begin-round 는 라운드가 1+cap 을 넘을 때 승인을 요구한다. cap 은 DEVBREW_DOCREVIEW_REREVIEW_CAP 또는 프로필로 0~10, 목록 줄 수는 100 까지다(docreview_config.py)."
    fix: "「상한을 넘는 라운드(기본값이면 라운드 4부터)」로 쓰고 「(≤10줄)」을 「(기본값이면 10줄 이하)」로 고친다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC14
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "같은 분할이 적용된다**, §6.4"
    line: 33
    claim: "이 문서에 없는 절 번호를 가리킨다. 옛 설계문서의 절 번호가 남은 것으로 보인다."
    touches: []
    decides: [OQ1]
    kind: 틀린정보
    harm: 낮음
    evidence: "문서 제목은 `## 상한` · `## 한 라운드` · `## 배달` · `## degrade` 뿐이고 번호가 없다."
    fix: "「, §6.4」를 지운다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC15
    path: "shared/codex/detect_codex.sh"
    anchor: "그 파일은 Task 16이 만든다. 이 커밋 시점에는 아직 없다."
    line: 17
    claim: "없다고 적은 `shared/tests/test_copy_of_contract.sh` 가 지금 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/tests/test_copy_of_contract.sh (Glob 으로 존재 확인, 내용은 읽지 않았다)"
    fix: "「잴 것이다 — …」를 「잰다」로 바꾼다. 그 테스트가 이 링크를 실제로 재는지 먼저 확인한다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC16
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "머리 docstring 의 서브커맨드 목록"
    line: 10
    claim: "하위 명령 목록이 실제보다 적다. profile-check · record-findings · declare-related · related-changes · advice-list · gate-rows 가 빠졌다. plugins/spec-distill/scripts/state_path.py 의 usage 줄(433)도 세 명령만 적어 state-root-for · path-inside · payload-root 등이 빠졌다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "각 파일의 하위 명령 처리부. 두 SKILL 이 빠진 명령들을 실제로 부른다(spec-review:182 · 184 · 486 · 669)."
    fix: "목록을 채우거나, 목록 대신 파서를 가리킨다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC17
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "원장 쓰기 전 확인 — record-findings · observe-diff"
    line: 326
    claim: "두 SKILL 의 원장 쓰기 명령 목록(spec-review 326–328 · reviewing-brief 354–356)에 어느 절차도 부르지 않는 record-findings · observe-diff 가 있다. 엔진의 exempt-anchors · gate-rows 와 docreview_anchor.py 의 diff · snapshot · protected · refs 하위 명령도 테스트 밖에서 부르는 곳을 찾지 못했다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins · shared 를 이름으로 Grep 했다. 절차서 7단계는 관측을 finalize 안에서 한다. plugins/spec-distill/tests/test_ledger_wiring.sh:132 부근이 이 목록을 파서의 명령과 맞추게 강제한다. 내부 함수로는 쓰일 수 있으니 CLI 입구만 후보다."
    fix: "쓰지 않는 CLI 입구와 테스트를 걷고 목록을 줄인다."
    size: 중간
    held_by: "없음"
    확신: 중간

  - id: RC18
    path: "plugins/spec-distill/scripts/brief_review_state.py"
    anchor: "component `direction_reviewer` · axis `suppression`"
    line: 32
    claim: "허용 값에 남은 direction_reviewer 와 suppression(옛 seed 억제 축)을 기록하라고 하는 글이 없다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "테스트 밖 Grep 에서 쓰는 skill · reference 0. 옛 상태 파일을 읽기 위한 값일 수 있다(확인하지 않았다)."
    fix: "옛 상태 파일 호환이 필요 없으면 두 값을 뺀다."
    size: 작음
    held_by: "없음"
    확신: 낮음

  - id: RC19
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "원장 쓰기 명령 목록의 log-decision"
    line: 355
    claim: "brief 프로필은 결정 기록이 문서 절이 아니라 audit 절이라, 이 자리에서 log-decision 은 늘 profile_decision_log_not_doc_section 으로 거부된다. 목록만 보면 부를 수 있는 명령처럼 읽힌다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "plugins/spec-distill/references/docreview-profiles/brief.md 의 `decision_log: {kind: audit_section}` · docreview_state.py 의 log-decision 거부 사유"
    fix: "「(이 자리에서는 거부된다 — 결정은 decide --log-file 로 audit §8 에 남는다)」를 덧붙이거나 뺀다. 빼려면 RC17 의 대조 테스트도 고친다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC20
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "표지와 원장 열기 — `ledger-open: HELD` 행"
    line: 154
    claim: "순서 서술이 어긋난다. 100–101줄은 원장 열기 펜스를 선결(mkdir · init)과 같은 Bash 호출 앞에 붙이라 하고, 판결 표(154–158)는 HELD 면 진입 게이트로 간다고 한다. 진입 게이트와 번들은 따로 도는 단계다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "spec-review/SKILL.md:276 의 같은 행은 「선결로 간다」다."
    fix: "첫 라운드는 원장 열기 → 진입 게이트 → 번들 → 선결, 다음 라운드는 원장 열기 → 선결처럼 순서를 한 줄로 적는다."
    size: 한줄
    held_by: "없음"
    확신: 낮음

  - id: RC21
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다"
    line: 491
    claim: "지금은 두 SKILL 의 모델 등급 펜스가 같다. 열린 PR #508 이 spec-review 와 model_tier.py 만 고치고 reviewing-brief 는 파일 목록에 없어, 머지 뒤 두 skill 의 안내가 갈라질 수 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: ".claude/survey-2026-12-23/prs/508.md 의 파일 목록 · reviewing-brief/SKILL.md 566 · 590 · 618줄의 같은 펜스"
    fix: "#508 머지 때 reviewing-brief 의 세 펜스에도 같은 변경이 필요한지 본다."
    size: 작음
    held_by: "#508 (원인 쪽, reviewing-brief 는 없음)"
    확신: 낮음

  - id: RC22
    path: "shared/docreview/scripts/run_docreview_codex_reviewer.sh"
    anchor: "트랩 메시지의 `[quality-gates]` 접두"
    line: 92
    claim: "spec-distill 에서 도는 러너가 트랩 메시지에만 `[quality-gates]` 를 붙인다. 같은 파일의 다른 줄은 `[docreview]` 다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "같은 파일의 `[docreview]` 접두 줄들. 이 러너의 배포 호출자는 spec-distill 의 두 리뷰 skill 이다."
    fix: "접두를 `[docreview]` 로 맞춘다."
    size: 한줄
    held_by: "없음"
    확신: 중간

unanswered: "펜스를 실제로 돌린 결과는 답하지 못했다 — 스크립트 대조는 코드를 읽은 것이다."
```

**맞는 것으로 확인한 것** (다시 볼 필요가 적다)
- 두 SKILL 이 부르는 엔진 명령의 이름 · 옵션 · 종료 코드 · 사유 이름은 구현과 맞다. 대상은 docreview_state · docreview_route, ledger_marker · ledger_sweep, state_path, spec_review_bundle, codex 러너 rc 3, detect_codex, model_tier, check_deps, repo_defaults, check_bundle_coverage 다.
- `conductor_ledger.py` 의 `record` · `ask-head` 는 옵션이 있는지까지만 확인했다.
- 두 SKILL 이 가리키는 reference 파일과 finishing.md 의 Step · audit 템플릿 절은 실제로 있다. 없어진 산출물을 가리키는 곳은 찾지 못했다.

## 못 본 것
- `conductor_ledger.py` 는 1–987줄과 파서의 옵션 정의만 봤다. `record` · `ask-head` 의 동작과 출력은 읽지 않았다.
- `shared/settings/roadmap_model.py#approval_date`, `record_source.py` 본문, `doc-critic-web.md`, `redecompose.md`, 지휘 절차 걸음 3, `team-files.md` §5 는 읽지 않았다. 두 SKILL 이 이들을 가리키는 말은 대조하지 못했다.
- 이슈 #266 · #267 은 내용을 읽지 않았다. 이 구역과 겹치는지 모른다.
- 테스트는 이름과 일부만 봤다. 늘 통과하는 테스트가 있는지는 이 구역에서 재지 않았다.
- Grep 은 심볼릭 링크를 건너뛰므로 「부르는 곳 없음」은 plugins · shared 의 실제 파일 기준이다.

## 이 구역 한눈에
- 명령 · 옵션 · 종료 코드는 대체로 맞다. 행동이 틀어질 수 있는 것은 셋이다: 첫 칸 복구 길 누락(RC1), 실패하면 리뷰를 막는 알림용 진입 검사(RC2), 재료가 안 나오는 수정 행(RC4).
- 나머지 큰 뿌리는 걷힌 seed · intent-sync 의 흔적(RC3 · RC5 · RC18)과 절차서 · 두 SKILL 의 되풀이(RC6–RC10)다. 한줄 수정이 많다.
- 되풀이는 skill-size-compaction 로드맵 E4 가 맡는다. 그 밖은 #487(RC5 일부) · #508(RC21) 말고는 맡은 곳이 없다.
~~~~

### 조사 11 — repo-researcher · R1 · 묶음 1
~~~~
기준 절대경로: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup/` (아래 `path` 는 이 자리의 상대경로). `SD` = `plugins/spec-distill`.
Read · Grep · Glob 으로만 조사했다. 명령과 테스트는 돌리지 않았고 고친 파일은 없다.
`held_by` 의 「E5」 · 「E6」 은 로드맵 `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` 의 에픽이다.

```yaml
repo_claims:
  # ── team 형식 지시서가 서로 다르게 말하는 곳 ──
  - id: RC1
    path: "plugins/spec-distill/references/conducting-team.md"
    anchor: "**검수 묶음 보내기.** 걸음 보기의 다음 걸음이 「검수 — 누가 leader」 이면"
    line: 32
    claim: "이 조건은 실제 때와 어긋난다. 걸음 보기는 단계 「구현 중」 에서만 다음=검수 를 낸다. 앞 불릿(31행)대로 받음 줄을 적으면 「구현 끝」 이 되어 지금=검수 · PR 전 확인, 다음=머지로 바뀐다. 글대로 하면 검수 묶음을 보낼 때가 오지 않거나, 구현이 끝나기 전에 조건이 참이 된다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 높음
    evidence: "SD/scripts/walk_table.py#_design_trace (「구현 중」 → Next 검수, 「구현 끝」 → 지금 검수 · 다음 머지) · SD/references/team-files.md 839–840행 표도 코드와 같다"
    fix: "조건을 「지금 걸음에 검수가 있으면(받음 줄을 적은 뒤)」 으로 바꾼다"
    size: 한줄
    held_by: "에픽 E5(범위에 「새 형식 지시서의 검수 묶음 줄」 이 있다. 다만 conducting-team.md 는 E5 경로 예약에 없다)"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/references/conducting-team.md"
    anchor: "**검수 묶음 보내기.** … 그 묶음으로 리뷰어를 띄운다 ↔ **검수 걸음의 머지 준비 담당자.** … 통합 리뷰어 부르기"
    line: 32
    claim: "team 검수에서 통합 리뷰어를 띄우는 쪽이 둘이다. 32행은 리더가 `start_bundle.py --stage review` 묶음으로 띄우고, 33행은 머지 준비 담당자가 부른다. 담당자 틀은 `ledger review-pack` 만 쓰고 시작 묶음을 말하지 않는다. 33행 길로 가면 REVIEW.md 기준이 리뷰어에게 닿지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 높음
    evidence: "SD/scripts/merge_prep.py#FORMAT_TEAM · SD/skills/epic-conductor/references/merge-prep.md#맡는 일 — 처음 2 · SD/references/team-files.md 553행 「닿는 길은 검수 단계의 시작 묶음 하나다」"
    fix: "부르는 쪽을 하나로 정하고, 담당자 쪽이면 merge-prep 의 team 갈래에 검수 시작 묶음을 싣게 한다"
    size: 작음
    held_by: "에픽 E5(일부 — 검수 묶음 줄)"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/references/conducting-team.md"
    anchor: "이 절이 말하지 않은 것은 걸음 2 · 3 · 4 · 5 의 문장 그대로다"
    line: 3
    claim: "team 형식에서 PR 을 언제 여는지 적은 곳이 없다. 이 문장대로면 걸음 4 의 「구현 대조 → write-sections → gh pr create」 를 그대로 해서 검수 앞에 PR 을 연다. 그러나 22행 「PR 이 열리면 … 옮긴다」 와 qg-review.md 「PR 이 아직 열리지 않았으니」, 머지 준비의 `--job --plan`(PR 번호 없음)은 PR 이 검수 뒤라고 전제한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 높음
    evidence: "SD/references/conducting-step-4.md 6행(gh pr create) · conducting-step-5.md 7행 「PR 번호가 없고」 · SD/skills/epic-conductor/references/qg-review.md 341행 · SD/scripts/walk_table.py#_design_trace(PR 이 열리면 지금=머지) · team-files.md 874행은 「PR 은 리더가 연다」 만"
    fix: "conducting-team.md 에 PR 여는 자리(검수를 통과한 뒤)와 걸음 4 에서 team 이 건너뛰는 것을 한 불릿으로 적는다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/references/conducting-step-4.md"
    anchor: "`ledger write-sections --spec <설계문서> --plan <계획> --rulings <판정 파일>`"
    line: 6
    claim: "이 명령은 team 과제에서는 아무것도 쓰지 않고 알림만 낸다. 걸음 4 는 끝에 「team 이면 conducting-team.md 를 따른다」 만 있고, 그 파일은 이 명령을 빼라고 하지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "SD/scripts/conductor_ledger.py#c_write_sections · SD/references/team-files.md 447행"
    fix: "RC3 과 같은 불릿에서 함께 적는다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "plugins/spec-distill/references/conducting-team.md"
    anchor: "PR 전 확인(스위트 대조부터)으로 가기 전에 … gate 를 부르고"
    line: 29
    claim: "스위트 대조가 29행에서는 「PR 전 확인」 걸음에, 33행에서는 「검수」 걸음의 손 일에 들어 있다. 관문을 부르는 자리가 검수 안인지 검수 뒤인지 갈린다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 33행 「그 걸음의 손 일(스위트 대조 · 통합 리뷰 묶음 · 통합 리뷰어 부르기)」"
    fix: "차례를 qg → gate → 머지 준비 담당자 → 검수 결과 파일 → PR 전 확인 으로 한 줄 적는다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC6
    path: "plugins/spec-distill/references/conducting-team.md"
    anchor: "그 줄이 `없음` 이면 담당자를 보내는 걸음이 아니다"
    line: 5
    claim: "거꾸로는 참이 아니다. 설계 · 검수 걸음은 `보낼 인자:` 가 나오지만 「누가」 칸이 leader 라 담당자를 보내지 않는다. 인자가 있으면 보내도 된다고 읽힐 수 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SD/references/walk-table.md 검수 행(누가 = leader · 단계 = review)"
    fix: "「누가 칸이 worker 일 때만 보낸다」 를 더한다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC7
    path: "plugins/spec-distill/references/conducting-step-6.md"
    anchor: "받는 에픽 설계문서 `## 지휘 기록`(넘김 확인 — 그 에픽이 머지 전일 때)"
    line: 3
    claim: "걸음 6 · 7 에 team 갈래가 없다. team 의 넘김 확인은 과제 INTENT.md 결정 기록에 사는데, 글은 옛 형식 자리만 말한다. conducting-team.md 도 걸음 2–5 만 다룬다. 온톨로지의 「넘김 확인 줄」 · 「지휘 기록」 행도 옛 형식만 적는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "SD/scripts/team_files.py#DECISION_KINDS(「넘김 확인」 포함) · SD/references/conducting-team.md 3행 · SD/references/roadmap-ontology.md 34 · 37행"
    fix: "걸음 6 의 기록 칸에 team 자리(INTENT.md 결정 기록)를 더한다"
    size: 작음
    held_by: "#499(넘김 확인 · 끝내기 전 검사를 새 형식으로) · 에픽 E6(걸음 6 · 7 의 승격 부분)"
    확신: 중간
  - id: RC8
    path: "plugins/spec-distill/references/redecompose.md"
    anchor: "`## 분해안` 머리와 열한 칸 표"
    line: 43
    claim: "재분해 절차가 옛 형식 열한 칸 표만 안다(43 · 102행, 새 묶음 파일 `<id>.md` 를 말하는 121행과 §7). 실제 표는 11칸 또는 선택 칸을 더한 17칸이고, team 이면 끝에 「지시 원문 범위」 가 붙는다. team 의 `update` 가 내는 종료 코드 4(손으로 고칠 INTENT.md 가 남음)도 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 높음
    evidence: "SD/scripts/roadmap_render.py#COLUMNS · #EXTRA_COLUMNS · #TEAM_COLUMN · SD/scripts/roadmap_write.py#EXIT_TODO · SD/references/team-files.md 158–175 · 289행"
    fix: "칸 수 대신 「extract 가 낸 표 그대로」 로 쓰고, team 갈래와 종료 코드 4 는 team-files.md 를 가리킨다"
    size: 작음
    held_by: "에픽 E5(「재분해 절차가 새 형식 표를 다루기」). 옛 형식의 17칸 부분은 없음. #506 · #507 이 같은 파일을 고치지만 두 브랜치 모두 「열한 칸」 이 남아 있다"
    확신: 높음
  - id: RC9
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "roadmap_write.py create (--layout 없이 부른다)"
    claim: "team 형식 로드맵을 만드는 문이 skill 에 없고, 이 레포의 로드맵 11개 가운데 `layout:` 을 가진 것은 0개다. 그런데 conducting-team · step-2~5 · dispatch · qg-review · merge-prep · epic-handoff 가 모두 team 갈래를 싣는다. 읽는 쪽은 어느 형식이 지금 것인지, team 이 아직 켜지지 않았는지 알 수 없다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 중간
    evidence: "SD/tests/test_roadmap_draft_skill.sh 65행 `lacks \"$SK\" '--layout'`(일부러 막음) · docs/superpowers/roadmaps/*/roadmap.md 에 layout 머리말 0건 · issues/499.md 「지금 있는 로드맵은 모두 옛 형식이다」"
    fix: "conducting.md 「걸음에 달리지 않은 지시서」 의 team 줄에 「아직 기본이 아니다 — 만드는 길은 team-files.md」 한 구절을 더하거나 E5 를 기다린다"
    size: 한줄
    held_by: "에픽 E5(새 형식을 기본으로 켜기)"
    확신: 높음

  # ── 글과 스크립트가 어긋난 곳 ──
  - id: RC10
    path: "plugins/spec-distill/references/conducting-step-2.md"
    anchor: "기계 상태: `## 기다리는 질문`(에픽 · 기대는 일 · 질문)"
    line: 9
    claim: "걸음 2 가 시키는 `conductor_status.py waiting add` 는 `## 지금 묻는 질문`(에픽 · 종류 · 건 길 · 언제부터 · 세션)에 쓴다. 글이 말하는 `## 기다리는 질문` 은 다른 절이고, 채우는 명령을 적은 글이 없다. 테스트는 그것을 「옛 절」 이라 부른다. 같은 뿌리: step-2 3행 · step-1 5행 「다시 만들 수 있는 것(… 기다리는 질문)」 · qg-review.md 88행 「`## 기다리는 질문` 줄 … 은 다른 자리처럼 적는다」 · roadmap-ontology.md 38행(두 절을 나란히 적음)."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "SD/scripts/conductor_state.py 48행 · 58행 `ASKING = \"지금 묻는 질문\"` · SD/scripts/conductor_status.py 370–392행(모두 cs.ASKING) · 옛 절을 읽는 곳은 SD/scripts/control_plane.py 1517행 하나 · SD/tests/test_conductor_state.py 530행"
    fix: "글을 「지금 묻는 질문」 으로 맞추고, 옛 절과 control_plane 의 그 줄을 걷을지 정한다"
    size: 작음
    held_by: "없음(#506 · #507 브랜치에도 그대로 남아 있다)"
    확신: 높음
  - id: RC11
    path: "plugins/spec-distill/references/conducting-step-6.md"
    anchor: "키는 `conductor_state.confirm_line` 이 만든다"
    line: 8
    claim: "리더가 넘김 확인 줄의 키(해시 8자)를 얻을 명령이 없다. `confirm_line` 은 파이썬 함수이고 부르는 곳은 테스트뿐이며, `conductor_state.py` 의 명령은 `path` · `show` 둘이다. `control_plane.py show` 의 열린 넘김도 키를 보이지 않는다. 온톨로지 34행 「쓰기 `conductor_state.py`」 도 같다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "SD/scripts/conductor_state.py#confirm_line(452행) · SD/scripts/control_plane.py 1481–1484행(받는 쪽 · 항목 · 상태 · 근거만 냄)"
    fix: "키를 짓고 적는 명령을 두고 글이 그 명령을 가리키게 한다"
    size: 작음
    held_by: "#507(`ledger handoff-confirm` 을 더하고 걸음 6 · 온톨로지를 고친다)"
    확신: 높음
  - id: RC12
    path: "plugins/spec-distill/references/roadmap-ontology.md"
    anchor: "쌓인 기록만은 다시 만들 수 없다 — 지우기 전에 커밋한다"
    line: 38
    claim: "`## 에픽 PR` 도 다시 만들 수 없다. 이 줄을 믿으면 에픽 PR 절을 비워도 된다고 읽힌다. 같은 행의 속성 목록에도 `에픽 PR` 이 빠졌다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "SD/references/conducting-step-7.md 8행 「에픽 PR 번호 기록은 다시 만들 수 없고」 · conducting-step-1.md 5행 「`## 에픽 PR` 은 다시 모으지 않고 그대로 둔다」 · SD/README.md 159행 · conductor_state.py#SECTIONS"
    fix: "「쌓인 기록과 에픽 PR 은」 으로 고치고 속성에 에픽 PR 을 더한다"
    size: 한줄
    held_by: "없음(#507 이 이 파일을 고치지만 그 문장은 그대로다)"
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "agent 수는 `8 × 남은 에픽 수` 대략이다"
    line: 108
    claim: "셈에 머지 준비 담당자(에픽 PR 마다 하나, 다시 대조면 더)와 옮김 대조 agent 가 빠졌다. 사용자에게 보이는 규모가 실제보다 작다. 스크립트 상수와 주석도 같은 셈이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SD/scripts/conductor_sync.py 72행 `AGENTS_PER_EPIC = 8` · SD/references/conducting-step-5.md 7행 「에픽 PR 마다 하나 … 큰 작업으로 세어」"
    fix: "9 로 올리고 SKILL · 주석 · 테스트 기대값을 함께 고친다(옮김 대조는 #506 이 없애면 세지 않는다)"
    size: 작음
    held_by: "없음(#506 은 SKILL 의 꼴 설명만 걷는다)"
    확신: 높음
  - id: RC14
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "머지 전 확인은 하위 agent 와 스크립트로"
    line: 6
    claim: "description 이 옛 구조를 말한다. 지금 에픽 PR 의 머지 전 확인은 머지 준비 담당자(herdr-core 가 있으면 세션)가 맡는다. conductor-dispatch.md 의 머리말(3행)과 「무엇으로 돌리나」 표에도 머지 준비 담당자가 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SD/references/conducting-step-5.md 7행 「`hc` 가 있으면 에픽 worktree 에서 세션으로」"
    fix: "description 을 「계획 · 구현 · 머지 준비는 담당자 세션」 으로, dispatch 표에 머지 준비 행을 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  # ── 걸음 지시서끼리 다르거나 빠진 곳 ──
  - id: RC15
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "하위가 돌려보낸 사람 자리를 옮긴 에픽이 끝나면(걸음 6) 아래 자리에서 옮김 대조 agent 를 부른다"
    line: 128
    claim: "걸음 6 지시서에는 옮김 대조가 없고 「부를 skill: 없음」 이다. 걸음표(walk-table.md 17행)는 「회고」 행에 둔다. 또 이미 머지된 설계문서 `## 지휘 기록` 에 어긋남을 적으라는데, 걸음 6 은 머지된 뒤면 쌓인 기록으로 보낸다. 질문 원문과 옮김 기록이 같은 `relay-<번호>.md` 이름 틀을 써서 `relay-*.md` 글롭에 함께 잡힌다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "SD/references/conducting-step-6.md 7–8행 · conducting-step-2.md 3행 · conductor-dispatch.md 의 옮김 기록 이름"
    fix: "#506 이 머지되면 사라진다. 뒤에 남은 「옮김 대조」 낱말만 다시 훑는다"
    size: 한줄
    held_by: "#506(relay-checker 를 없앤다) · #265 항목 2 · 7. #507 브랜치의 conductor-dispatch.md 12 · 25 · 61행에는 아직 「옮김 대조」 가 있어 합친 뒤 확인이 필요하다"
    확신: 높음
  - id: RC16
    path: "plugins/spec-distill/references/conducting-step-2.md"
    anchor: "사용자 몫 감사는 `ledger audit …` — spec 승인 게이트 · 머지 전 확인 · 리더를 다시 불렀을 때"
    line: 5
    claim: "감사를 돌릴 세 때가 여기에만 적혀 있다. 그 때를 맡는 걸음 1 · 3 · 5 지시서에는 감사가 없다. 걸음마다 그 지시서만 읽는 규칙이라 질문이 없을 때는 빠지기 쉽다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "SD/references/conducting.md 5 · 11행(걸음마다 그 지시서만 읽음) · conducting-step-1 · 3 · 5.md 에 `ledger audit` 0건"
    fix: "세 걸음에 「감사 — 걸음 2 의 판단 칸대로」 한 구절씩 더한다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC17
    path: "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md"
    anchor: "동작을 바꾸지 않는 수정은 그 절에 「리뷰 뒤 반영(리뷰 라운드를 거치지 않았다)」 으로 적는다"
    line: 45
    claim: "손 절차 8 에 있는 「모델이 읽는 파일의 문구 수정은 동작을 바꾸는 수정」 규칙이 담당자 틀에 빠졌다. 담당자가 skill · reference 문구 고침을 재리뷰 없이 넘길 수 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "SD/references/conducting-manual.md 걸음 8 · conducting-step-5.md 4행도 PR 단위로는 「모델이 읽는 skill · reference … 는 문서로 치지 않는다」"
    fix: "merge-prep 3 에 그 한 구절을 더한다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC18
    path: "plugins/spec-distill/references/conducting-step-3.md"
    anchor: "리더 세션의 자리 — origin 기본 브랜치에 detached"
    line: 14
    claim: "걸음 3(과 conductor-dispatch.md 34행)은 리더 자리를 기본 브랜치에 detached 라 하고, 손 절차 2 는 메인 체크아웃이라 한다. 두 절차가 일부러 다른지 적혀 있지 않다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "SD/references/conducting-manual.md 걸음 2"
    fix: "손 절차에 「리더 skill 과 자리가 다르다」 를 밝히거나 맞춘다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  # ── 옮겨 간 글 · 번호를 틀리게 가리키는 곳 ──
  - id: RC19
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "`conducting.md` 걸음 5 의 「리뷰 뒤 반영」 과 같은 길이다"
    line: 311
    claim: "본문이 conducting-step-N.md 로 쪼개진 뒤에도 `conducting.md 걸음 N` 을 가리킨다(95행 「걸음 1 의 원천 규칙」 · 311행 · conductor-dispatch.md 143행). 311행은 뜻도 낡았다. 에픽 PR 의 리뷰 뒤 반영은 이제 머지 준비 담당자가 직접 고치는 일이라, qg 되돌리기(구현 담당자에게 돌려보냄)와 같은 길이 아니다."
    touches: []
    decides: [OQ1]
    kind: 틀린정보
    harm: 낮음
    evidence: "SD/references/conducting.md 는 걸음 표만 가진다 · conducting-step-5.md 6행 · merge-prep.md 3"
    fix: "파일 이름을 conducting-step-1.md 등으로 고치고 311행의 「같은 길」 절을 뺀다"
    size: 한줄
    held_by: "없음(#506 · #507 · #508 이 이 파일을 고친다 — 충돌 주의. 그 세 PR 이 이 세 줄을 고치는지는 보지 않았다)"
    확신: 높음
  - id: RC20
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "걸음 1 · 2 · 3 · 6 은 번호가 같다"
    line: 7
    claim: "손 절차 2 는 「에픽과 브랜치」, 걸음 2 는 「사람 몫 모으기」 라 번호는 같아도 내용이 다르다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SD/references/conducting-manual.md 걸음 2 머리 ↔ SD/references/conducting-step-2.md 머리"
    fix: "이 파일이 실제로 부르는 걸음(1 · 4 · 5 · 6 · 7)만 대응을 적는다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC21
    path: "plugins/spec-distill/references/conducting-step-1.md"
    anchor: "작업 목록 구간의 종료 코드 3 · 4 의 뜻은 `<SD>/references/conducting-manual.md` 의 1 과 같다"
    line: 4
    claim: "conducting.md 54행은 손 절차를 「리더 skill 안에서는 따르지 않는다」 고 하는데, 걸음 1 과 redecompose.md 127행(§6)이 그 파일로 보낸다. 종료 코드 뜻 하나를 보려고 손 절차 전체를 읽게 된다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "SD/references/conducting.md#손으로 따르는 절차"
    fix: "3 · 4 의 뜻을 걸음 1 에 한 구절로 적는다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC22
    path: "plugins/spec-distill/references/conducting.md"
    anchor: "걸음마다 다섯 칸(기본값 · 판단 · 부를 skill · 기록 · 기계 상태)"
    line: 5
    claim: "실제 지시서는 「읽을 것」 · 「남기는 것」 을 더해 일곱 칸이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SD/references/conducting-step-1.md ~ -step-7.md 의 첫 두 불릿"
    fix: "일곱 칸으로 고치거나 칸 수를 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC23
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "§10 다음이 §15 · 「R1 의 단계 계산」"
    line: 807
    claim: "절 번호 11–14 가 비고 「시작 묶음」 · 「걸음표」 절에는 번호가 없어 「§N」 으로 가리킬 수 없다. 807행 「R1 의 단계 계산」 은 옛 로드맵의 에픽 번호라 읽는 쪽이 뜻을 알 수 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일의 `##` 머리 목록"
    fix: "번호를 다시 매기지 말고 절 이름으로 가리키게 하고, R1 은 스크립트 이름으로 바꾼다"
    size: 작음
    held_by: "에픽 E5 · E6 이 이 파일을 예약했다(이 항목은 범위에 없다)"
    확신: 중간

  # ── 죽은 것 · 중복 ──
  - id: RC24
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "pr-handoffs"
    line: 2495
    claim: "지시서 어디에서도 부르라고 하지 않는 명령이다. 이름은 스크립트 자신 · 테스트 · README 166행 · CHANGELOG 에만 나온다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "`pr-handoffs` 를 plugins · shared · tools · docs(archive · superpowers 제외)에서 찾음"
    fix: "걸음 5(앞선 인계 보기)에서 부르게 하거나 걷는다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC25
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "roadmap_write.py migrate"
    line: 15
    claim: "옛 로드맵을 옮기는 일회성 명령으로 보이며, 부르는 skill · reference 가 없다. 이름은 README · 테스트(test_roadmap_migrate.py) · CHANGELOG 에만 있다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "이름으로 찾은 결과 skills · references 0건"
    fix: "옮길 옛 로드맵이 남았는지 보고, 없으면 명령과 테스트를 함께 걷는다"
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC26
    path: "plugins/spec-distill/scripts/merged_pr_range.py"
    anchor: "--merge / --head 갈래"
    claim: "글이 부르는 꼴은 `--roadmap --pr` 하나(qg-review.md 69행)이고 `--merge` · `--head` 갈래는 테스트만 쓴다. 비슷한 것으로 `conductor_state.py path/show` · `conductor_toc.py files/step` 명령줄도 글이 부르지 않는다(모듈로는 쓰인다)."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "SD/skills/epic-conductor/references/qg-review.md 69행 · SD/tests/test_merged_pr_range.py · SD/scripts/conductor_sync.py(conductor_toc 를 모듈로 씀)"
    fix: "디버그용으로 남길지 정한다. 급하지 않다"
    size: 작음
    held_by: "없음"
    확신: 낮음
  - id: RC27
    path: "plugins/spec-distill/references/conducting-step-1.md"
    anchor: "이 세션에서 처음 부를 때는 `ledger orphans …` 와 `ledger version …` 의 판 차이를 보인다"
    line: 5
    claim: "맞추기 명령이 이미 하는 일을 손으로 또 시킨다. 4행의 차례에도 「처음일 때만 주인 모를 worktree · 판 차이」 가 들어 있다. 같은 5행의 계획 agent `live-agent` 0 · 1 · 3 문장과 `ledger add` 줄은 conducting-step-3.md 13행과 글자까지 겹친다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "SD/scripts/conductor_sync.py#seg_orphans · #seg_version · SD/references/conducting-step-3.md 13행"
    fix: "명령 구간이 낸 것을 보이라고만 적고, live-agent 규칙은 걸음 3 하나로 모은다"
    size: 작음
    held_by: "#506(판 차이를 따로 알리는 부분만). 나머지는 없음"
    확신: 높음

  # ── 이슈 쪽 ──
  - id: RC28
    path: ".claude/survey-2026-12-23/issues/265.md"
    anchor: "항목별 지금 상태 확인 (2026-11-29) 8번 · 17번"
    line: 54
    claim: "#265 가 「남아 있음」 으로 적은 둘은 이미 풀렸다. 8번(「비었으면」)은 SKILL.md 58행이 「받은 인자가 비었으면」 이고, 17번(「셸은 됨」)은 references · skills 에 0건이다. 2번 · 7번은 #506 이 머지되면 대상이 사라진다."
    touches: []
    decides: [OQ3]
    kind: 틀린정보
    harm: 낮음
    evidence: "SD/skills/epic-conductor/SKILL.md 58행 · `셸은 됨` 찾기 결과 0건"
    fix: "이슈에 풀린 항목을 표시한다"
    size: 한줄
    held_by: "#265"
    확신: 높음
unanswered: "team 형식은 이 레포에서 한 번도 쓰이지 않아, RC1–RC7 이 실제 지휘에서 어떻게 나타나는지는 레포가 답하지 못한다."
```

**확인했지만 결함이 아니었던 것**
- `team_layout.py check` 는 실제로 있는 명령이다(정본 `shared/settings/team_layout.py`).
- `P23` 은 `references/proceed-gate.md` 에 있다.
- `qg_review_state.py` 의 명령 · 인자 · 종료 코드 0–4 · 할 일 꼴 · `record` 칸은 `qg-review.md` 와 맞는다.
- `merge_check.py` 의 종료 코드 0 · 1 · 3 · 4 · 5 · 6 · 7 과 `실패 출력` 줄은 `merge-prep.md` 와 맞는다.
- `pr-record` 의 종료 코드 2 · 3 · 4 · 5, `cleanup` 의 뜻, `conductor_sync.py` 의 구간 차례는 걸음 글과 맞는다.
- 읽은 글에 나온 옵션 이름 가운데 argparse 와 어긋난 것은 찾지 못했다.
- 넘김 글과 담당자 틀의 모델 등급 문장이 겹치는 것은 대조 테스트(`test_model_routing_docs.py` · `test_end_gates.sh`)가 지키는 의도한 사본이라 뺐다.

## 못 본 것
- 본문을 끝까지 읽지 않은 스크립트는 `conductor_branch.py` · `start_bundle.py` · `control_plane.py` · `roadmap_status.py` · `team_status.py` · `conductor_note.py` 다. `conductor-state-branch.md` 의 줄별 종료 코드 표는 `conductor_branch.py` 와 한 줄씩 대조하지 못했다.
- `conductor_ledger.py` 는 1000–1310행과 1790–2535행만 읽었다. `merge_check.py` 는 머리 설명과 종료 코드 줄만 봤다.
- README 166행(`pr-handoffs`)과 `migrate` 를 말하는 README 줄은 이름이 있다는 것만 봤고 문맥은 읽지 않았다.
- 온톨로지의 설정 키 「스물셋」 은 `repo_defaults.py#KEYS` 와 하나씩 세어 맞추지 않았다.
- #506 · #507 · #508 은 PR 본문과 파일 목록, 앞 두 브랜치의 `references/` 에서 핵심어 몇 개만 찾아봤다. diff 전체는 읽지 않았다.
- 이슈는 #265 · #499 만 전문을 읽었고 나머지는 제목과 걸린 줄만 봤다. RC9 의 줄 번호는 다시 확인하지 않아 비웠다.

## 이 구역 한눈에
명령 · 옵션 · 종료 코드는 거의 맞는다. 가장 큰 덩어리는 아직 쓰인 적 없는 team 갈래로, 검수 때 · 통합 리뷰어 · PR 여는 자리가 서로 다르다(RC1–RC3). E5 를 켜기 전에 고칠 것들이다.
지금 쓰는 옛 형식에서 먼저 고칠 것은 `기다리는 질문` 절 이름(RC10) · 온톨로지의 에픽 PR(RC12) · 감사 때(RC16) · 문구 수정 재리뷰 규칙(RC17)이고, 넷 다 맡은 PR 이 없다.
열린 #506 · #507 · #508 이 같은 파일들을 고치고 있어, 그 셋이 머지된 뒤에 이 구역 정비 PR 을 여는 편이 충돌이 적다.
~~~~

### 조사 12 — repo-researcher · R1 · 묶음 1
~~~~
구역 「spec-distill 지휘 · 로드맵 스크립트」 조사 보고. 읽기만 했고, 테스트나 명령은 돌리지 않았다. 작업 뿌리는 /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup 이고, 아래 `path` 는 그 뿌리 기준 상대경로다. 파일 이름만 적은 자리는 모두 `plugins/spec-distill/scripts/` 아래다.

```yaml
repo_claims:
  # ── 틀린 정보: 모델이나 사용자가 읽는 글 ──
  - id: RC1
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "다음 쓰기(`sync` · `send` · `ack` · `waiting`)"
    line: 1023
    claim: "`delete` 가 거절될 때 내는 오류 글 둘(1023 · 1024행)이 다음 쓰기 명령으로 `send` · `ack` 를 든다. 그 명령은 편지(conductor_mail)와 함께 걷혀 지금 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 높음
    evidence: "conductor_status.py#main 의 하위 명령은 sync · show · waiting 뿐이다. CHANGELOG.md:600 이 conductor_mail.py(`send` · `read` · `ack`)를 걷었다고 적는다. tests/test_conductor_branch.py:1113 은 「올리지 못한 커밋」 만 보아 이 글자를 잡지 못한다"
    fix: "두 글에서 `send` · `ack` 를 빼고 지금 있는 쓰기 명령만 든다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/references/conducting-step-6.md"
    anchor: "키는 `conductor_state.confirm_line` 이 만든다"
    line: 8
    claim: "지시서는 넘김 확인 줄의 키(해시 8자)를 파이썬 함수 `confirm_line` 이 만든다고 하는데, 그 함수를 부르는 명령줄이 없고 운영 코드에서 부르는 곳도 없다(테스트 넷뿐). 상태 계산의 넘김 줄에도 키 칸이 없어, 리더는 `python3 -c` 로 직접 부르거나 키를 지어내야 한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 높음
    evidence: "conductor_state.py#main 은 path · show 만 받는다. shared/settings/roadmap_model.py#handoff_rows 의 줄은 item · giver · receiver · spec · state · basis 뿐이고, 같은 파일 #confirmed_keys 는 키가 글자까지 같아야 「확인됨」 으로 센다. references/team-files.md:445 도 `<8자>` 라고만 적는다"
    fix: "키가 든 줄을 내는 명령을 두고 지시서가 그 명령을 가리킨다"
    size: 작음
    held_by: "#507 (PR 본문이 원장 명령 `handoff-confirm` 을 더한다고 적는다. diff 는 보지 못했고, 옛 형식만 대상이라 team 형식은 남을 수 있다)"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "else \"[spec-distill] 로드맵을 쓰지 않았다 — \""
    line: 721
    claim: "거절 머리를 `job sync` 만 따로 두어서 `job new`(과제 폴더) · `original`(원자료 사본) · `extract`(원래 쓰지 않음)의 거절도 모두 「로드맵을 쓰지 않았다」 로 나온다. 실제로 하지 못한 일과 다르다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "같은 파일#COMMANDS · #cmd_job. 모듈 docstring 14 · 16 · 19행이 세 명령의 산출물을 로드맵이 아닌 것으로 적는다"
    fix: "머리를 명령별 표로 두거나 「쓰지 않았다 — 」 처럼 대상을 말하지 않는 글로 바꾼다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/scripts/merge_prep.py"
    anchor: "fill --roadmap R --epic E --branch B --pr N --worktree W"
    line: 9
    claim: "docstring 의 `fill` · `check` 사용법이 `--pr N` 만 들고 team 형식의 `--job J --plan n` 을 빠뜨린다. 보내는 글 이름도 `merge-prep-pr<N>-<k>.md` 하나만 적는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "같은 파일#main 이 `--job` · `--plan` 을 받는다. README.md:185 와 references/conducting-step-5.md:7 은 team 형식이면 `--job` · `--plan` 을 쓰고 이름이 `merge-prep-<과제>-plan<n>…` 이라고 바르게 적는다"
    fix: "docstring 두 줄을 README 185행의 꼴로 맞춘다"
    size: 한줄
    held_by: "없음 (#508 이 같은 파일을 고친다 — 충돌 주의)"
    확신: 높음
  - id: RC5
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "(Task 5~7 이 자원 · 기록 절 · 감사 명령을 더한다)"
    line: 19
    claim: "명령줄 목록에 구현 계획의 자리표가 남아 있다. 그래서 이미 있는 명령 열다섯(resources · cleanup-check · cleanup · orphans · rulings · write-sections · flush · pending · live-agent · pr-handoffs · audit · review-pack · worktree-path · resource-dir · version)과 `record --spec` 꼴이 목록에 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "같은 파일#COMMANDS(2462행부터)"
    fix: "자리표 줄을 지우고 실제 명령을 적거나, 목록을 COMMANDS 의 help 로 옮기고 docstring 은 그것을 가리킨다"
    size: 작음
    held_by: "없음 (#507 이 같은 파일에 명령 셋을 더한다 — 그 뒤에 고치는 편이 낫다)"
    확신: 높음
  - id: RC6
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "뒤 과제가 명령줄 `delete` 를 더한다."
    line: 7
    claim: "docstring 이 이미 있는 `delete` 를 앞으로 더할 것으로 적는다. 11 – 12행의 「가져오는 모듈은 … 뿐이다」 도 `delete()` 안의 `import conductor_status` 를 빠뜨린다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일#delete(987행, 992행에서 conductor_status 를 가져온다) · #main 의 `delete` 하위 명령(1056행)"
    fix: "7행을 지우고 가져오는 모듈 설명에 `delete()` 의 conductor_status 를 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "밖의 git 은 origin 소유자를 읽는 `gh_repo.origin_slug` 의 `git remote get-url` 하나다"
    line: 17
    claim: "모듈 docstring 의 두 문장이 team 형식이 더해지기 전 사실이다. ① 자기 `Git` 밖의 git 은 `repo_defaults` 의 resolve · default_branch 와 team 형식의 `branch_tip.tip` 도 부른다. ② 「구현 중 · 구현 끝은 계획 파일과 설계문서의 구현 대조 절로 센다」 는 옛 형식에만 맞다(team 형식은 결과 파일과 받음 줄로 센다)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "team_status.py 의 docstring · #read_tip · #Reader. README.md:203 이 team 형식 단계는 결과 파일과 받음 줄로 센다고 적는다. 같은 파일 1317행 주석(기계 상태에서 읽는 것은 PR 캐시와 에픽 PR 번호뿐)도 `TRUST` 읽기(47 · 1363행)와 어긋난다"
    fix: "두 문장을 형식별로 갈라 적고 1317행 주석에 확인한 끝을 더한다"
    size: 작음
    held_by: "없음 (#497 · #507 이 같은 파일을 고친다)"
    확신: 높음
  - id: RC8
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "merged_by_tips(머지 커밋) 다음 merged_by_pr"
    line: 784
    claim: "`compute` docstring 은 PR 판정을 `merged_by_pr` 가 한다고 적지만 운영 코드는 `_judge_pr` 를 직접 부른다. `merged_by_pr`(614행)은 테스트만 부르는 껍데기다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "`merged_by_pr` 를 plugins/spec-distill 에서 찾으면 정의 · 이 docstring · tests/test_merged_by_pr.py 뿐이다"
    fix: "docstring 을 `_judge_pr` 로 고치고, 테스트를 `_judge_pr` 로 옮길지 정한다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC9
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "명령줄:"
    line: 5
    claim: "docstring 명령줄에 `check --brief --audit [--plan-table]` 이 통째로 없고, create · update · original · job new 가 받는 `--base` 도 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일#build_parser(673행 check, 672 · 685 · 690 · 697행 --base). skills/roadmap-draft/SKILL.md:114 와 skills/context-build/references/finishing.md:221 이 `check` 를 부른다"
    fix: "`check` 와 `--base` 를 docstring 에 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "형식의 정본은 R0 설계 §3"
    line: 5
    claim: "형식의 정본으로 옛 설계문서를 가리키는데, 지금 표 형식의 선택 칸 여섯 · 「지시 원문 범위」 칸 · 범위 하위 항목은 그 문서에 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "같은 파일#EXTRA_COLUMNS · #TEAM_COLUMN · #scope_lines. docs/superpowers/specs/2026-10-11-roadmap-walking-skeleton-design.md 에서 「선택 칸」 · 「지시 원문 범위」 · 「하위 항목」 · 「layout」 을 찾으면 0건이다. team 형식은 references/team-files.md 에 적혀 있다"
    fix: "정본을 references/team-files.md 와 roadmap_model.py 로 바꿔 가리킨다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC11
    path: "plugins/spec-distill/scripts/team_write.py"
    anchor: "W 에서 Refused · Usage · Txn · run_txn · git_top · rel · read 를 쓴다"
    line: 5
    claim: "모듈 설명의 작은 어긋남 둘. team_write 는 `W.roadmap_layout` 도 쓴다(629 · 791행). job_results.py 6 – 7행은 순환을 피하는 import 가 `main()` 안에 있다고 하는데 실제는 `_check()` 안이다(449 – 451 · 484행)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "team_write.py:629 · 791, job_results.py#_check"
    fix: "두 docstring 의 이름을 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  # ── 죽은 것 ──
  - id: RC12
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "def stamp() -> str:"
    line: 113
    claim: "부르는 곳이 테스트에도 없는 이름 둘과 닿지 않는 갈래 하나다. `merge_check.stamp`, `qg_review_file.HANDLINGS`(57행), 그리고 명령 일곱이 모두 HANDLERS 에 있어 기본값으로 뽑힐 수 없는 `qg_review_state.c_unbuilt`(1300행 · 1582행)."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "qg_review_state.py#COMMANDS 와 #HANDLERS 의 이름 일곱이 같고 argparse 가 그 밖의 명령을 막는다. `stamp` · `HANDLINGS` 는 plugins/spec-distill 의 scripts 와 관련 테스트에서 정의 자리만 나온다"
    fix: "셋을 지운다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/scripts/job_results.py"
    anchor: "def failed_streak("
    line: 346
    claim: "테스트에서만 불리는 함수 · 상수 아홉이다. job_results.failed_streak(운영은 failed_attempts 를 쓴다) · conductor_ledger.version_gap(552행) · gh_repo.slug_from_url(170행) · control_plane.listing(713행) · team_status.own_commits(172행) · team_rules.check_files(210행) · team_rules.head_of(63행) · session_record.find(309행, 모듈 docstring 5행도 소개한다) · human_lines.RECOMMENDED(29행)."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "이름마다 plugins/spec-distill 의 .py · .sh · .md 를 찾았고 scripts 안에는 정의만 있다. 부르는 쪽은 tests/test_team_results.py · test_conductor_ledger.py · test_gh_repo.py · test_team_status 계열 · test_leader_seat.py · test_team_rules.py · test_session_record.py · test_human_lines.py 다"
    fix: "함수를 지우고 테스트를 운영이 부르는 함수로 옮긴다. 테스트를 지우거나 합치는 일은 docs/testing.md 절차를 따른다"
    size: 중간
    held_by: "없음"
    확신: 높음
  - id: RC14
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "\"pr-handoffs\": (c_pr_handoffs,"
    line: 2495
    claim: "어떤 skill · reference 도 시키지 않는 하위 명령 넷이다. `ledger pr-handoffs`(README 는 gh 를 부르는 명령으로만 든다) · `conductor_state.py path|show`(테스트만) · `conductor_toc.py files|step`(README 와 테스트만. 운영은 모듈로 가져다 쓴다) · `roadmap_write.py migrate`(README 와 테스트만)."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "skills · references · agents 의 .md 에서 네 명령의 부름은 0건이다. `conductor_toc.py` 명령줄은 tests/conducting_corpus.sh 와 shared/tests/test_conducting_lock_targets.sh 가 코퍼스를 얻는 데 쓴다"
    fix: "명령마다 사람용 진단으로 남길지 정한다. pr-handoffs 와 migrate 는 걷을 후보, conductor_toc 는 테스트가 기대니 남길 후보다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC15
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "`read_bundle` 은 옛 호출 꼴과 맞추려고 받을 뿐 쓰지 않는다"
    line: 539
    claim: "`migrated_text` 의 둘째 인자는 쓰이지 않는데 유일한 운영 호출자 `cmd_migrate`(585행)가 파일을 읽는 lambda 를 만들어 넘긴다. 맞춰 줄 옛 호출자는 없다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "`migrated_text` 를 부르는 곳은 cmd_migrate 와 tests/test_roadmap_migrate.py 뿐이다"
    fix: "인자를 없애고 호출을 맞춘다. RC14 에서 migrate 를 걷으면 함께 사라진다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC16
    path: "plugins/spec-distill/scripts/lookout_collect.py"
    anchor: "status [--no-github] <폴더>…"
    line: 9
    claim: "Lookout 수집기 다섯 파일(lookout_collect · doc · epics · github · sessions)은 지금 main 에서 부르는 skill · 명령 · 스크립트가 없다. 다섯끼리와 테스트만 부른다. 버려진 것이 아니라 화면이 아직 머지되지 않은 것이다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "plugins · shared · tools 에서 lookout 이 나오는 곳은 다섯 파일 · 테스트 · dependencies.md:35 · CHANGELOG 뿐이고 README 에는 없다. PR #495 가 부르는 화면과 lookout_install.py 를 더한다"
    fix: "지우지 않는다. #495 뒤에 `doc` 명령까지 쓰이는지만 다시 본다"
    size: 한줄
    held_by: "#495 (`doc` 의 소비자는 E1 계획 3 으로 보인다 — 확인하지 못했다)"
    확신: 높음

  # ── 공허 ──
  - id: RC17
    path: "plugins/spec-distill/scripts/control_plane.py"
    anchor: "supported = \"context-state\" in (SCRIPTS / \"state_path.py\").read_text"
    line: 807
    claim: "컨텍스트 쌓기 상태를 지원하는지를 같은 플러그인의 state_path.py 에 글자 `context-state` 가 있는지로 정한다. 두 파일은 늘 함께 실리므로 언제나 참이고, 「이 플러그인 버전은 … 아직 남기지 않는다」 갈래(210행)는 state_path.py 를 읽지 못할 때만 나온다. 그때는 틀린 까닭을 말한다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "state_path.py:14 · 480 에 그 하위 명령이 있다. tests/test_control_plane.py:105 · 207 은 supported=False 를 손으로 넣어 그 갈래를 잰다"
    fix: "supported 판정과 그 갈래를 걷는다"
    size: 작음
    held_by: "없음 (#507 이 같은 파일을 고친다)"
    확신: 높음

  # ── 중복 · 갈라짐 ──
  - id: RC18
    path: "plugins/spec-distill/scripts/job_results.py"
    anchor: "def _check(a) -> int:"
    line: 448
    claim: "레포 · 설정 · 기본 브랜치 · 로드맵 · layout 을 여는 절차가 `team_rules.open_team`(267행)과 `job_results._check`(456 – 480행)에 거의 같은 글자로 두 벌이고, `Usage` · `Unchecked` 예외도 두 벌이다. 로드맵이 없을 때와 읽지 못했을 때의 글은 이미 다르다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "team_rules.py 219행의 절 머리가 「…여는 절차(start_bundle 도 부른다)」 라고 적는다. start_bundle.py:94 는 open_team 을 쓰면서 job_results.Unchecked 를 따로 감싼다"
    fix: "job_results 도 open_team 을 쓴다. 순환 import 때문에 open_team 을 작은 모듈로 떼야 할 수 있다"
    size: 중간
    held_by: "없음"
    확신: 높음
  - id: RC19
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "[sys.executable, str(HERE / \"roadmap_status.py\"), \"--json\", roadmap]"
    line: 558
    claim: "`roadmap_status.py --json` 을 띄워 JSON 을 읽고 실패를 글로 바꾸는 코드가 다섯 자리에 따로 있다. 시간 한도와 오류 글도 제각각이다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "conductor_branch.py:474, conductor_ledger.py:558 · 897, control_plane.py:1004, roadmap_write.py#_status_json. 오류 글은 「상태 계산을 읽지 못했다(rc)」 와 「상태 계산 출력을 읽지 못했다(rc)」 로 갈린다. start_bundle · walk_table 은 `roadmap_status.build` 를 바로 부른다"
    fix: "부르고 읽는 함수 하나를 두고 다섯이 쓴다"
    size: 중간
    held_by: "없음"
    확신: 높음
  - id: RC20
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "def roadmap_paths"
    claim: "기본 브랜치의 로드맵 목록 얻기(ls-tree → tree_entries → find_roadmaps)가 세 자리에 있고, `roadmaps_dir` 를 해결자에서 받아 오류를 바꾸는 코드는 아홉 자리에 있다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "목록: conductor_branch.roadmap_paths · conductor_ledger._default_roadmaps · control_plane.listing_full + candidates. roadmaps_dir: conductor_branch._roadmaps_dir · conductor_ledger._roadmaps_dir · control_plane.roadmaps_dir · workflow_superpowers._place · merge_prep.implement_result · team_write.roadmaps_dir_of · team_check.run · team_rules.open_team · job_results._check"
    fix: "목록 함수 하나와 roadmaps_dir 함수 하나로 모은다. RC18 과 한 묶음이다"
    size: 큼
    held_by: "없음"
    확신: 높음
  - id: RC21
    path: "plugins/spec-distill/scripts/lookout_epics.py"
    anchor: "if line.lstrip().startswith(\"```\"):"
    line: 170
    claim: "백틱 세 개를 만날 때마다 안팎을 뒤집는 펜스 판별이 이슈 #468 의 목록(7개 파일 13곳) 밖에도 하나 더 있다. 그 뒤에 생긴 Lookout 수집기의 `interface_items` 이고, 중첩 펜스에서 받는 것 · 넘기는 것을 잘못 읽을 수 있다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "issues/468 의 목록은 roadmap_model · conductor_ledger · merge_prep · workflow_superpowers · check_bundle_coverage · seed_body · check_invocation_surface 이고 lookout_epics 가 없다. 같은 꼴은 roadmap_model.py#section_lines(758행)에서 본다"
    fix: "#468 의 목록에 이 자리를 더하고 함께 고친다"
    size: 한줄
    held_by: "#468 (이 자리는 목록에 없다)"
    확신: 높음
  - id: RC22
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "if (url[0].lower(), url[1].casefold(), url[2].casefold()) != \\"
    line: 2116
    claim: "`pr-record` 가 레포 같음 비교를 직접 적는다. 같은 규칙의 `gh_repo.same_repo`(375행)가 있고 이 파일은 이미 gh_repo 를 가져온다. `c_flush`(1833행께)와 `c_cleanup`(1250행께)도 `need_holder`(136행)와 같은 검사와 글을 되풀이한다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "gh_repo.py#same_repo · conductor_ledger.py#need_holder"
    fix: "있는 함수를 부른다"
    size: 작음
    held_by: "없음 (#507 이 같은 파일을 고친다)"
    확신: 높음
  - id: RC23
    path: "plugins/spec-distill/scripts/lookout_doc.py"
    anchor: "\"worktree\", \"list\", \"--porcelain\", \"-z\""
    line: 58
    claim: "`git worktree list --porcelain` 을 부르고 읽는 코드가 이 구역에만 다섯 자리다. 줄바꿈으로 나누는 셋과 `-z` 를 쓰는 둘로 갈려 경로에 특수 글자가 있을 때 결과가 다를 수 있다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "conductor_ledger.py:169 · 273, conductor_sync.py:144, lookout_collect.py:106, lookout_doc.py:58. 구역 밖에는 shared/workspace/workspace.py:920 과 plugins/project-init/hooks/post-tool-use.py:134 가 있다"
    fix: "읽는 함수 하나(-z)로 모은다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC24
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "DONE = (\"머지됨\", \"끝남\")"
    line: 79
    claim: "끝난 단계 낱말 쌍이 여섯 파일에 따로 적혀 있다. 시각 꼴 `%Y-%m-%d %H:%M %z` 도 conductor_branch · conductor_ledger · conductor_note · conductor_state · holder_history 가 각자 둔다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "conductor_branch.py:49(DONE_STAGES) · conductor_ledger.py:70 · control_plane.py:54 · roadmap_status.py:79 · roadmap_write.py:374 · shared/settings/roadmap_model.py:743(RECEIVED)"
    fix: "낱말 쌍은 roadmap_model 의 이름 하나를 가져다 쓴다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC25
    path: "plugins/spec-distill/scripts/team_status.py"
    anchor: "_OID_RE = re.compile(r\"[0-9a-f]{40}\")"
    line: 46
    claim: "커밋 번호 꼴이 갈라져 있다. 어떤 파일은 40자만 받고 어떤 파일은 sha256 의 64자도 받는다. 같은 커밋이 team_check · gh_repo 는 지나고 기계 상태 · 확인한 끝 읽기에서는 걸릴 수 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "40자만: conductor_branch.py:86 · conductor_state.py:73 · leader_seat.py:72 · team_status.py:46 · merged_pr_range.py:26. 64자도: gh_repo.py:45 · conductor_status.py:412 · team_check.py:55 · team_files.py:233 · team_write.py:45 · lookout_doc.py:30"
    fix: "정규식 하나를 정본으로 두고 가져다 쓴다. sha256 레포를 받을지 먼저 정한다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC26
    path: "plugins/spec-distill/scripts/walk_table.py"
    anchor: "_task_line"
    line: 293
    claim: "로드맵 밖 과제를 찾고 같은 이름이 둘이면 멈추는 코드와 글이 `start_bundle._task`(192행)와 따로 있다. git 을 부르는 작은 감싸개도 merge_check.git · team_check.git_bytes · roadmap_status.Git · roadmap_draft_entry._git · qg_review_state._git 등 파일마다 있다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "start_bundle.py#_task · walk_table.py#_task_line(walk_table 은 이미 start_bundle 을 가져온다). merge_check.py:108 · qg_review_state.py:116"
    fix: "과제 찾기는 start_bundle 것을 쓴다. git 감싸개는 시간 한도와 허용 목록이 달라 그대로 두는 편이 낫다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC27
    path: "plugins/spec-distill/scripts/conductor_status.py"
    anchor: "LEGACY_SECTION = \"편지\""
    line: 39
    claim: "옛 판이 남긴 꼴을 받는 갈래가 아직 여럿이다. 현황판의 「편지」 절 · conductor_state 의 OldPrRows 와 RETIRED_SECTIONS · ledger_sweep 의 옛 세션 폴더 · legacy_names 가 그렇다. 언제 걷을지 적은 곳은 읽은 범위에서 찾지 못했다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "CHANGELOG.md:600 은 옛 `inbox/` 가 상태 브랜치에 남고 읽지 않는다고 하고, 604행은 옛 현황판 꼴을 받는다고 적는다. 실제로 남은 옛 자료가 있는지는 재지 않았다"
    fix: "남은 옛 자료가 있는지 센 뒤, 없으면 걷는다"
    size: 중간
    held_by: "없음"
    확신: 낮음
unanswered: "옛 형식 이월 갈래(RC27)가 아직 필요한지는 실제 상태 브랜치와 기계 상태를 봐야 안다. 레포 글만으로는 답하지 못한다."
```

## 확인했더니 결함이 아니었던 것

- `control_plane.CODE_STAMP_FILES` 에 state_path · ledger_marker 가 없는 것은 의도다. tests/test_control_plane.py 의 `CodeStampClosure` 가 import 를 따라가 목록을 도출하고, 그 둘을 예외로 적는다.
- `holder_history.state_root` 와 team_status 의 `TRUST_*` · `RULES_BASE_FILE` · `PENDING_FILE` 사본은 대조 테스트가 묶는다(test_human_lines.py:377, test_leader_seat.py:177 · 178 · 408).
- `team_layout.py check` 가 `team_check.run` 을 부르는 것은 사실이다(shared/settings/team_layout.py:302).
- README 108행의 `roadmap_ontology` 는 테스트 파일 이름이고 실제로 있다.
- `qg_review_state.py` 의 `--no-qg` · `--handling-file` · `--legacy-trace`, `merged_pr_range.py`, `gh_repo.py slug` 는 모두 reference 가 부른다. `merged_pr_range.py --merge/--head` 꼴만 테스트에서만 나온다.

## 못 본 것

- 테스트와 명령을 돌리지 못했다. 죽은 것은 이름 찾기로만 판정했다. `getattr` 같은 동적 부름은 따로 찾지 않았고, 아는 예는 `qg_review_state.Recorder.run` 하나다.
- 아홉 이름(RC13)은 plugins/spec-distill 안에서만 찾았다. shared · tools · docs 는 그 이름들로 따로 찾지 않았다. 지우기 전에 한 번 더 찾아야 한다.
- 열린 PR 은 `.claude/survey-2026-12-23/prs/` 의 본문과 파일 목록만 봤다. #497 · #507 · #508 의 diff 가 위 자리를 이미 고쳤는지는 확인하지 못했다. 이슈는 265 · 377 · 457 · 468 · 488 만 끝까지 읽었고 나머지는 제목과 낱말 찾기로만 봤다.
- README 는 155 – 203행만 끝까지 읽었다. 194행의 「지휘 절차는 아직 옛 형식(묶음 파일)을 쓰고」 가 references/conducting-team.md 와 어긋나 보이지만 확인하지 못했다.
- `conductor_state` 의 재수출 이름, `human_lines` 의 render · version, `review_intents` 의 상수는 운영 부름을 하나하나 대조하지 않았다.
- RC20 · RC22 의 일부 줄 번호와 RC26 의 두 함수는 앞서 읽은 기록에서 옮겼고 마지막에 다시 열지 않았다.

## 이 구역 한눈에

- 급한 것은 모델이 읽고 따라 하는 글 둘이다. 없는 명령을 대는 `delete` 오류 글(RC1)과 부를 길이 없는 넘김 확인 키(RC2, #507 이 옛 형식을 맡는 것으로 보인다).
- docstring 낡음(RC4 – RC11)은 대부분 한 줄 고침이고, 죽은 것(RC12 – RC15)은 작다. #495 · #497 · #507 · #508 이 같은 파일을 만지므로 그 뒤에 하는 편이 안전하다.
- 큰 덩이는 로드맵을 여는 절차와 상태 계산 부르기의 중복(RC18 – RC20)이다. 지금 틀린 동작은 찾지 못했으니 따로 나눌 일이다.
~~~~

### 조사 13 — repo-researcher · R1 · 묶음 1
~~~~
레포 루트(아래 `path` 는 모두 여기 기준): `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup`

읽기와 grep 으로만 봤다. 테스트와 스크립트는 돌리지 않았다(실행 도구 없음). 「호출자 없음」 은 plugins · shared · tools 의 글과 코드를 이름으로 찾은 결과다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "`raw-source: NO-FRAMING` 이면 「원자료: 없음」"
    line: 75
    claim: "기록(`intent_record:`)으로 시작한 결과물은 `seed:` 가 `없음` 이라 판결이 늘 NO-FRAMING 이다. 그래서 로드맵 잡기는 의도 맞추기 기록이 있어도 「원자료: 없음」 을 보인다. 같은 뿌리의 자리 둘: `scripts/roadmap_draft_entry.py:230-238` 은 FOUND 일 때만 원자료의 커밋 여부를 본다(기록은 안 본다). `skills/roadmap-draft/references/pr-merge.md:42-53` 의 PR 본문도 framing 기록과 seed 만 이름을 댄다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "기록 칸의 뜻과 NO-FRAMING 판결 — plugins/spec-distill/skills/context-build/references/finishing.md:88 · :614-647(끝맺음 커밋은 기록을 다룬다), scripts/raw_source.py#locate_from_state. roadmap-draft 폴더에는 `intent_record` 언급이 0건"
    fix: "진입 검사가 상태 파일의 `intent_record:` 를 읽어 기록 경로를 보이고 커밋 여부도 본다. SKILL 문장과 PR 본문도 맞춘다"
    size: 작음
    held_by: "없음(#487 · #488 글에 이 자리는 없다)"
    확신: 높음   # 화면 줄과 커밋 검사. 결과물 첫 칸에 기록 전문이 있어 내용 손실은 아니다

  - id: RC2
    path: "plugins/spec-distill/scripts/check_brief.py"
    anchor: "알려진 한계 — 이 검사는 세션 경계까지만 막는다 (interview-level 미봉쇄)"
    line: 331
    claim: "`audit_pairing_errors` docstring(331-344)이 같은 세션의 다른 audit 을 빌리는 구멍이 열려 있고 `payload:` 역참조는 「아무도 읽지 않는다」 · 「스코프 밖」 이라고 말한다. 코드는 두 방법을 모두 이미 집행한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "이름 유도 — 같은 파일#resolve_audit(305-310). payload 역참조 검사 — 같은 함수 본문 365-375"
    fix: "「알려진 한계」 두 문단을 지우고 지금 막는 방법 둘을 한 줄로 적는다"
    size: 작음
    held_by: 없음
    확신: 높음

  - id: RC3
    path: "plugins/spec-distill/scripts/spec_review_bundle.py"
    anchor: "frontmatter type 이 epic-bundle · %s 가 아니다(%s)"
    line: 81
    claim: "`--bundle` 거절 글이 받는 종류를 epic-bundle · context-brief 둘로 댄다. 실제로는 바로 윗줄 조건이 `job`(과제 파일)도 받는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "같은 파일 80줄 `kind != JOB_KIND`, docstring 6 · 13줄의 「과제 파일」"
    fix: "거절 글에 `job` 을 더한다"
    size: 한줄
    held_by: 없음
    확신: 높음

  - id: RC4
    path: "plugins/spec-distill/scripts/check_brief.py"
    anchor: "판독은 끝내기 커밋 펜스가 로드맵 폴더를 도출하는 awk 와 같다"
    line: 1585
    claim: "§7 「분해됨」 판독의 기준을 「끝내기 커밋 펜스의 awk」 라고 댄다. 끝내기 커밋 펜스는 이제 로드맵 폴더를 도출하지 않는다. 같은 말이 있는 자리: `scripts/roadmap_draft_entry.py:67` · `:110`, `tests/test_check_brief.sh:3182`."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "도출은 plugins/spec-distill/skills/roadmap-draft/SKILL.md:188(sed)과 references/pr-merge.md:90(awk)에 있다. finishing.md 에는 §7 을 읽는 펜스가 없고(52줄은 쓰는 쪽), tests/test_finish_pr_merge.sh:33 도 「끝내기 커밋 펜스는 로드맵 폴더를 넣지 않는다」 고 적는다"
    fix: "「로드맵 잡기의 커밋 펜스」 로 고치고 awk 라는 말을 뺀다"
    size: 한줄
    held_by: 없음
    확신: 높음

  - id: RC5
    path: "plugins/spec-distill/scripts/roadmap_draft_entry.py"
    anchor: "def roadmap_path(brief_text: str) -> str:"
    line: 109
    claim: "brief §7 의 `분해됨 — <경로>` 줄을 읽는 구현이 넷이다: `check_brief.payload_is_split`, `roadmap_draft_entry.roadmap_path`, roadmap-draft SKILL 의 sed, pr-merge 의 awk. 서로 같다는 약속은 주석에만 있다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "check_brief.py:1584-1597 · roadmap_draft_entry.py:109-126 · skills/roadmap-draft/SKILL.md:188 · references/pr-merge.md:90"
    fix: "펜스 둘이 파이썬 판독 하나를 부르게 하거나, 넷을 같은 입력으로 견주는 테스트를 둔다"
    size: 작음
    held_by: 없음
    확신: 중간   # 네 자리는 확인했다. 넷을 견주는 테스트가 없다는 것은 끝까지 확인하지 못했다

  - id: RC6
    path: "plugins/spec-distill/scripts/seed_review_log.py"
    anchor: "seed 리뷰가 audit 에 남기는 기록을 읽고 쓴다"
    line: 2
    claim: "하위 명령 다섯(`user-quotes` · `check-drops` · `log` · `one-line` · `append-verbatim`)을 부르는 skill · reference · 스크립트가 없다. 테스트만 부른다. docstring 은 없어진 seed 리뷰와 「이 skill」 의 절차를 지금 동작처럼 말한다. 모듈의 읽기 함수(`read_audit_text` · `section_body` · `heading_structure` · `fold_for_match` · 줄 정규식 등)는 살아 있다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 중간
    evidence: "모듈로 쓰는 곳 — raw_source.py · record_source.py · seed_body.py · seed_provenance.py · team_write.py · build_brief_bundle.py · check_verbatim_coverage.py. CLI 이름은 templates/interview-seed-audit-template.md:33 · :69 의 글에만 나온다. seed 리뷰 프로필 삭제 — plugins/spec-distill/CHANGELOG.md:107"
    fix: "CLI 와 쓰기 함수(`user_quotes` · `check_drops` · `append_under` · `format_host_line` 등)를 걷고 읽기 함수만 남긴다. docstring 도 다시 쓴다"
    size: 중간
    held_by: "#487(docstring 은 이름으로 들었고, CLI 는 「둔 스크립트 안의 의도 맞추기 전용 갈래」 에 해당)"
    확신: 높음

  - id: RC7
    path: "plugins/spec-distill/templates/interview-seed-audit-template.md"
    anchor: "두 칸의 값은 `seed_review_log.py one-line` 을 통과시켜"
    line: 33
    claim: "새로 만들지 않는 seed audit 의 틀인데, 아무도 부르지 않는 명령을 쓰라고 적는다(33 · 69줄). 머리의 `source: spec-distill intent-sync` 와 77-81줄 「이 skill 이 … 적는다」 도 지금 의도 맞추기와 맞지 않는다. 남은 쓰임은 옛 기록의 제목 순서를 고칠 때 보는 본(finishing.md:110)과 `seed_review_log.TEMPLATE_PATH` 의 안내 줄 읽기다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "의도 맞추기는 이제 `type: intent-record` 를 만든다 — skills/context-build/references/record-input.md, references/compression.md:65 「지금 의도 맞추기는 seed 를 만들지 않는다」"
    fix: "#487 에서 틀을 걷는다. 그 전에는 「옛 기록을 읽을 때만 보는 틀」 한 줄을 머리에 둔다"
    size: 작음
    held_by: "#487(「기록 템플릿과 그 테스트」)"
    확신: 높음

  - id: RC8
    path: "plugins/spec-distill/scripts/seed_provenance.py"
    anchor: "marks    <seed> <audit> [--fix]"
    line: 4
    claim: "`marks [--fix]` 를 부르는 곳이 없다. 살아 있는 것은 `classify` 하나다. docstring 대부분은 `marks` 의 규칙이다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "유일한 호출 — skills/context-build/references/seed-input.md:52(`classify`). references/compression.md:65 가 `marks` 를 「앞 판의 의도 맞추기가 부르던」 것이라고 밝힌다"
    fix: "`marks` 와 그 전용 함수 · 테스트를 걷는다"
    size: 중간
    held_by: "#487"
    확신: 높음

  - id: RC9
    path: "plugins/spec-distill/scripts/interview_state.py"
    anchor: "sp.add_parser(\"seed-audit-for-session\")"
    line: 341
    claim: "하위 명령 `seed-audit-for-session` 을 부르는 곳이 없다. 여기서만 쓰는 `shared/settings/legacy_names.py:72#seed_audit_topic` 도 함께 죽었다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "skills · references · templates · shared · tools 에서 이름 0건(스크립트 자신의 8 · 341줄만). `seed_audit_topic` 호출은 interview_state.py:308 하나"
    fix: "하위 명령 · 함수 · 테스트를 걷는다"
    size: 작음
    held_by: "#487(이름은 없음, AC17 갈래)"
    확신: 높음

  - id: RC10
    path: ".claude/survey-2026-12-23/issues/442.md"
    anchor: "### 8. `seed-audit-for-session` 의 rc 1"
    line: 27
    claim: "열린 이슈 두 곳의 글이 낡았다. #442 의 8번은 호출자가 사라진 명령의 rc 를 고치자는 것이라 할 일이 없어졌다. #487 이 고치라고 든 `build_brief_bundle.py` 의 「형제」 주석은 지금 파일에 없다."
    touches: []
    decides: ["OQ3"]
    kind: 틀린정보
    harm: 낮음
    evidence: "#442 8번의 근거 `intent-sync/SKILL.md:399-402` 호출은 없다(RC9). build_brief_bundle.py:14 · :19 는 「지운 seed 번들 조립기」 로 이미 고쳐졌고 파일에 「형제」 가 0건"
    fix: "#442 8번은 RC9 를 걷으며 닫고, #487 목록에서 그 항목을 뺀다"
    size: 한줄
    held_by: "#442 · #487"
    확신: 높음

  - id: RC11
    path: "plugins/spec-distill/scripts/raw_source.py"
    anchor: "raw_source.py first-cell --interview P"
    line: 7
    claim: "하위 명령 `first-cell` 과 `review-block [--with-sections]` 를 부르는 곳이 없다. skill 이 쓰는 것은 `locate` 와 `place` 뿐이다. 함수 `first_cell_item` · `review_block` 은 살아 있다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "`locate` · `place` — finishing.md:98, roadmap_draft_entry.py:192, pr-merge.md:40. `review_block` 함수는 build_brief_bundle.py 가 직접 부른다"
    fix: "두 하위 명령과 docstring 의 해당 줄을 걷는다"
    size: 작음
    held_by: "없음(#487 과 같은 묶음으로 갈 만하다)"
    확신: 높음

  - id: RC12
    path: "plugins/spec-distill/scripts/build_brief_bundle.py"
    anchor: "payload 경로로 `raw_source.locate_from_interview` 의 판결을 받는다"
    line: 8
    claim: "docstring 이 대는 함수를 코드가 부르지 않는다. 코드는 `state_of` 와 `locate_from_state` 를 부른다. `locate_from_interview`(raw_source.py:198)는 테스트만 쓴다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 190-191줄. `locate_from_interview` 사용처는 tests/test_raw_source.py:162 · 335 · 381 뿐"
    fix: "docstring 의 함수 이름을 고친다. 함수는 걷거나 두 호출자가 쓰게 한다"
    size: 한줄
    held_by: 없음
    확신: 높음

  - id: RC13
    path: "plugins/spec-distill/scripts/brief_review_state.py"
    anchor: "두 번째 파이프라인(intent-sync)은 `--ledger-key` 로 자기 원장 줄을 같은 writer 로 쓴다"
    line: 9
    claim: "의도 맞추기는 이 원장을 더는 쓰지 않는다. `--ledger-key`(네 하위 명령), `LEDGER_KEYS` 의 `framing_degradations`(45), 139-145줄의 덧붙이는 갈래는 테스트만 쓴다. 253줄 주석 「훅과 state_path.py 소비자가 읽는 파일」 의 훅도 없다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "`--ledger-key` · `framing_degradations` 가 plugins/*/skills · references · templates · shared · tools 에서 0건. 훅이 없다는 것은 scripts/hook_common.py:8 「훅이 없어진 뒤(6.0.0)」"
    fix: "옵션과 둘째 키를 걷고 docstring 과 주석을 고친다"
    size: 작음
    held_by: "#487(이름은 없음, AC17 갈래)"
    확신: 높음

  - id: RC14
    path: "plugins/spec-distill/scripts/brief_review_state.py"
    anchor: "COMPONENTS = (\"critic\", \"direction_reviewer\", \"codex\","
    line: 32
    claim: "닫힌 열거의 `direction_reviewer`(와 176줄의 「방향 리뷰어」)와 축 `suppression` 을 적는 호출을 찾지 못했다. 지금 방향성은 탐지 리뷰어의 층 1 이다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "skills · references 의 `--component` · `--axis` 글자 검색에 두 값이 없다. 방향성의 자리 — scripts/check_brief.py:20-22"
    fix: "두 값을 열거와 쉬운 말 표에서 뺀다"
    size: 한줄
    held_by: 없음
    확신: 중간   # 변수로 넘기는 자리와 검색 결과에서 잘린 긴 줄은 다 보지 못했다

  - id: RC15
    path: "plugins/spec-distill/scripts/check_brief.py"
    anchor: "CLI subcommands (all print JSON):"
    line: 37
    claim: "skill 이 부르는 것은 `gate` 하나다. `skepticism` · `coverage` · `items` 는 테스트만 부른다. `sections` · `landscape-keys` · `tried-discarded` · `frontmatter` 는 테스트에서도 찾지 못했다. 43줄이 적은 `coverage` 의 출력 꼴에는 실제 키 `anchor_failures` · `anchor_rejects` 가 빠졌다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "호출 — tests/test_check_brief.sh:159 · 228 · 245 · 398 · 407 · 424 등. 실제 키 — check_brief.py:2070-2075"
    fix: "부르지 않는 하위 명령을 걷고, 남기는 것은 「테스트 · 진단용」 으로 적고 출력 꼴을 맞춘다"
    size: 작음
    held_by: 없음
    확신: 중간   # `gate` 만 쓰인다는 것은 높음, 테스트에도 없다는 넷은 중간

  - id: RC16
    path: "plugins/spec-distill/scripts/check_brief.py"
    anchor: "이 파일의 AC 번호는 **그 spec의 §6 표**를"
    line: 5
    claim: "모든 AC 번호가 2026-07-25 설계 하나를 가리킨다고 하지만 파일 안에 다른 설계의 AC 번호가 섞여 있다(228 · 976 · 1401 · 1499줄 부근). 62줄의 「세 소비자」 도 지금보다 적다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "section6 을 import 하는 다른 파일 — scripts/raw_source.py:54 · scripts/seed_review_log.py:72"
    fix: "「따로 밝히지 않은 AC 번호는」 으로 좁히고, 소비자 수를 뺀다"
    size: 한줄
    held_by: 없음
    확신: 중간

  - id: RC17
    path: "plugins/spec-distill/scripts/state_path.py"
    anchor: "usage: state_path.py {state-root|session-id|context-state} …"
    line: 433
    claim: "사용법 줄이 여섯 하위 명령 가운데 셋만 댄다. `path-inside` · `payload-root` · `state-root-for` 가 빠졌고 셋 다 쓰이는 명령이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 docstring 9-30줄, 분기 436 · 494 · 504줄"
    fix: "여섯을 모두 적는다"
    size: 한줄
    held_by: 없음
    확신: 높음

  - id: RC18
    path: "plugins/spec-distill/scripts/state_path.py"
    anchor: "이름은 부르는 쪽이 둘이라 그대로 둔다"
    line: 260
    claim: "`interview_dir()` 를 부르는 코드가 없다. docstring 은 부르는 쪽이 둘이라 하고, 344줄 docstring 도 의도 폴더가 `interview_dir()` 라고 하지만 코드는 361줄에서 `intent_dirs` 를 직접 부른다."
    touches: []
    decides: ["OQ1"]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins · shared · tools 에서 `interview_dir(` 의 코드 언급은 정의와 344줄 docstring 뿐"
    fix: "함수를 지우고 344줄을 `intent_dirs()` 로 고친다"
    size: 한줄
    held_by: 없음
    확신: 높음

  - id: RC19
    path: "plugins/spec-distill/scripts/state_path.py"
    anchor: "def resolve_session_id(payload: dict | None = None)"
    line: 51
    claim: "`payload` 인자는 훅 입력을 받던 자리다. 실제 호출 둘은 모두 `None` 을 넘긴다. 실패 글 「env+payload empty — state write skipped」 도 훅 시절 말이다. 지금 `session-id` 명령은 쓰기를 건너뛰는 것이 아니라 exit 1 로 끝난다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "호출 — state_path.py:475 · conductor_ledger.py:87. 그 밖은 tests/test_session_id_resolution.sh"
    fix: "인자를 걷고 오류 글을 「세션 id 를 환경 변수에서 찾지 못했다」 로 바꾼다"
    size: 작음
    held_by: 없음
    확신: 높음

  - id: RC20
    path: "plugins/spec-distill/scripts/check_bundle_coverage.py"
    anchor: "def origin_rows(spec_text: str):"
    line: 474
    claim: "`origin_rows` 는 정의만 있고 코드와 테스트 어디에서도 부르지 않는다. `table_ids`(212)는 테스트만 부른다. docstring 6-8줄이 내세우는 `--json`(931)도 skill · reference 호출이 없고 테스트만 쓴다."
    touches: []
    decides: ["OQ1"]
    kind: 죽은것
    harm: 낮음
    evidence: "`table_ids` — tests/test_bundle_coverage.sh:102 · tests/test_roadmap_status.sh:1194. `--json` — tests/test_coverage_scope.py:129-138"
    fix: "`origin_rows` 를 지운다. 나머지는 #507 이 머지된 뒤 정한다"
    size: 한줄
    held_by: "#507 이 같은 파일을 고치는 중(이 함수를 다루는지는 확인하지 못함)"
    확신: 높음

  - id: RC21
    path: "plugins/spec-distill/scripts/hook_common.py"
    anchor: "spec-distill 안에 세 벌이 있었고 셋 다 달랐다"
    line: 40
    claim: "훅이 없는데 이름이 hook_common 이고, 담은 것은 함수 하나(`_yaml_scalar`), 소비자도 하나(`brief_review_state.py`)다. docstring 의 근거(`merge_review` · 「두 merge 스크립트」)는 지워진 파일이다. 「사본이 아니다 … 지킬 두 번째 파일이 없다」(4-6줄)도 18-20줄의 「정본과 같은 값이어야 한다」 와 어긋난다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "`merge_review.py` 삭제 — CHANGELOG.md:2551. 같은 상수와 함수 — shared/codex/codex_findings_to_yaml.py:156-173. 두 값의 대조 테스트는 있다 — tests/test_yaml_scalar_single_definition.py:233"
    fix: "함수를 `brief_review_state.py` 로 옮기거나 파일 이름을 바꾸고, 설명은 지금 규칙만 남긴다"
    size: 작음
    held_by: 없음
    확신: 높음

  - id: RC22
    path: "plugins/spec-distill/scripts/seed_body.py"
    anchor: "seed 템플릿 예시에 목록이 없고"
    line: 21
    claim: "문법의 근거로 지워진 seed 템플릿의 예시를 든다(21 · 27 · 51 · 215줄). 2줄은 읽는 곳을 `seed_provenance.py` marks/classify 라고 하는데 `marks` 는 죽었다(RC8)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "`templates/interview-seed-template.md` 삭제 — CHANGELOG.md:107"
    fix: "seed 읽기를 걷을 때 함께 걷는다"
    size: 한줄
    held_by: "#487(「seed 문법」)"
    확신: 높음

  - id: RC23
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "형제 `intent-sync` 도 `-eq 3` 이다"
    line: 23
    claim: "#487 이 「함께 고칠 것」 으로 든 자리 셋이 그대로 남아 있다: 이 줄, `plugins/spec-distill/tests/test_reviewing_spec_residue.sh:10-14`(없는 `test_seed_gate_wiring.sh` 를 가리킴), `plugins/quality-gates/tests/test_codex_gate_observation.sh:272`(`intent-sync` 갈래)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "`test_seed_gate_wiring` 이름은 plugins · shared · tools 의 .sh · .py 에서 그 주석 하나뿐이고, plugins/spec-distill/tests/ 목록에도 그 파일이 없다"
    fix: "#487 에서 셋을 함께 고친다. shared 파일이라 싣는 플러그인의 판 올림이 따라온다"
    size: 작음
    held_by: "#487"
    확신: 높음

  - id: RC24
    path: "shared/test-selection/compute-test-scope-candidates.sh"
    anchor: "compute-test-scope-candidates.sh --emit-guards"
    line: 6
    claim: "`--emit-guards` 를 쓰는 실행 경로가 없다. 테스트 셋만 부른다. 진단용으로 만든 것이라 결함보다는 확인거리다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/quality-gates/tests/test_compute_test_scope_candidates.sh:116 · test_guards_declaration_mapping.sh:76 · shared/tests/test_codex_project_doc_off.sh:186. 도입 이유 — plugins/quality-gates/CHANGELOG.md:3633 「진단 플래그」. `--total` 은 quality-pipeline 의 differential-test.md:142-145 가 쓴다"
    fix: "그대로 두고 도움말에 「진단 · 테스트용」 을 붙인다"
    size: 한줄
    held_by: 없음
    확신: 높음

unanswered: "옛 seed 로 시작하는 길을 실제로 쓰는 곳이 남았는지는 레포만으로 답할 수 없다 — #487 이 「먼저 볼 것」 으로 든 조건이다."
```

**결함을 찾지 못한 파일**
- 실제 호출자가 있다: `check_verbatim_coverage.py` · `record_source.py` · `review_entry.py` · `clear_critic_outputs.sh` · `nofollow_write.py` · `diff-test-results.py` · `skepticism.py`(check_brief 가 import) · `prompt-preamble.md`.
- `render_disposition.py` 는 quality-gates 의 합성기 둘이 쓴다.
- `codex-killswitch.conf` 의 「4개 assertion」 은 `test_codex_copies_agree.sh:245-252` 의 구조(배포 지점 둘 × 자기 · 이웃 변수)와 맞아 보인다. 돌려서 세지는 않았다.
- `shared/test-selection/README.md` 의 줄 참조(`:22` · `:13` · `:15` · `:146`)는 지금 맞다.
- #488 의 스크립트 항목과 #489 는 이미 이슈에 있어 다시 내지 않았다.

## 못 본 것
- 테스트를 돌리지 않았다. 「테스트만 부른다」 는 이름 검색 결과다. 변수로 이름을 조립해 부르는 자리와, 검색 결과에서 잘린 긴 줄 일부는 놓쳤을 수 있다.
- `context-state` 의 `--date` · `--time` · `--cwd` 는 skill 호출에서 보이지 않았지만 테스트 쓰임을 가리지 않아 주장으로 내지 않았다.
- frontmatter 를 읽는 구현이 여러 벌이다(check_brief · brief_review_state · state_path · roadmap_model 등). 차이가 의도인지 대조하지 못했다.
- `review_entry.py` 의 토큰과 `switches.md` 의 대조는 하지 못했다.
- #507 의 diff 가 RC20 의 함수를 건드리는지 확인하지 못했다. 이슈 #468(펜스 판별 13곳)은 `check_bundle_coverage.py` · `seed_body.py` 를 1곳씩 드는데, 그 줄이 지금도 그대로인지는 대조하지 않았다.

## 이 구역 한눈에
죽은 것은 대부분 PR #475 가 남긴 seed 쪽 명령이고(RC6–RC9 · RC13 · RC22 · RC23) #487 하나로 묶인다. `first-cell` · `review-block`(RC11)은 #487 에 이름이 없으니 더해야 한다.
먼저 고칠 것은 셋이다: 로드맵 잡기가 기록을 「원자료: 없음」 으로 보이는 것(RC1), 닫힌 구멍을 열려 있다고 말하는 docstring(RC2), `job` 을 빠뜨린 거절 글(RC3).
나머지는 대부분 한 줄짜리 글 고침과 안 쓰는 함수 · 하위 명령 지우기다. #442 의 8번은 대상이 사라져 닫을 수 있다.
~~~~

### 조사 14 — repo-researcher · R1 · 묶음 1
~~~~
조사 구역은 「옛 형식을 받는 길」이다. Read · Grep · Glob 로만 봤고, 스크립트와 테스트는 돌리지 않았다. 고친 파일은 없다.
레포 루트는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이다. 「이 기계」 는 본 checkout `/Users/jeonghokim/Downloads/devbrew/.claude/` 를 뜻한다.
각 항목의 claim 은 목적 · 들어온 판, evidence 는 만드는 쪽 · 남은 자료, fix 는 걷는 조건이다. 판 날짜는 CHANGELOG 에서 읽었다.

```yaml
repo_claims:
  # ---- 부르는 곳이 없는 것 (먼저 걷을 수 있는 후보) ----
  - id: RC1
    path: "plugins/spec-distill/scripts/interview_state.py"
    anchor: "cmd_seed_audit / 하위 명령 seed-audit-for-session"
    line: 295
    claim: "의도 맞추기가 자기 seed audit 이름을 되찾던 명령이다(6.0.0, 2026-10-15). 13.0.0(2026-12-11)이 seed 를 없앤 뒤 부르는 skill 이 없다. shared/settings/legacy_names.py 의 seed_audit_topic(:72)도 이 명령만 쓴다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins · shared · tools · docs(archive · superpowers 제외)를 이름으로 찾은 결과 정의 · CHANGELOG · 테스트뿐이다(tests/test_interview_state.py:707-858, tests/test_legacy_names.py:49-50)."
    fix: "명령 · seed_audit_topic · 그 테스트를 지운다. 선행 조건 없음. 이슈 #442 의 8번(이 명령의 rc 1 고치기)은 고칠 대상이 없어지므로 함께 닫을 수 있다."
    size: 작음
    held_by: "#442 (8번 — 걷기가 아니라 rc 고치기로 적혀 있다)"
    확신: 높음
  - id: RC2
    path: "plugins/quality-gates/scripts/verdict.py"
    anchor: "`--prior` 는 합성기 출력(`$RV/synth.out`)의 판정을 잇는 옛 호출 길이다 — SKILL 은 더 부르지 않는다"
    line: 11
    claim: "합성기 출력에서 판정을 잇던 옛 호출 길이다(:299 · :322 · :333-338). 자기 주석이 skill 은 부르지 않는다고 적는다. 들어온 판은 확인하지 못했다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "이름으로 찾으면 부르는 곳은 테스트뿐이다 — test_e2e_verdict.sh:93-120 · test_v1_verdict_line.sh:100 · test_e2e_docs.sh:156."
    fix: "`--prior` 와 그 테스트 갈래를 지운다. 선행 조건 없음."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/scripts/conductor_state.py"
    anchor: "from roadmap_model import (  # 옮긴 이름의 옛 자리"
    line: 28
    claim: "roadmap_model 로 옮긴 이름을 옛 자리에서 다시 내보낸다. 이 파일이 스스로 쓰는 것은 EPIC_RE(:186)와 handoff_key(:453)뿐이고, 나머지는 배포 스크립트가 여기서 가져가지 않는다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "scripts 에서 이 이름을 쓰는 곳은 roadmap_model 에서 바로 가져온다(conductor_ledger.py:64-66 · roadmap_status.py:40-42 · team_files.py:20). `cs.<이름>` 꼴은 tests/test_conductor_state.py:378-404 뿐이다. FormatError 의 내부 쓰임은 따로 보지 않았다."
    fix: "테스트를 roadmap_model 로 돌리고 재수출을 지운다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC4
    path: "shared/settings/legacy_names.py"
    anchor: "def head_keys"
    line: 55
    claim: "새 머리 키와 옛 머리 키(`source_intent` · `source_interview`) 쌍을 내는 함수인데 배포 코드가 부르지 않는다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "부르는 곳은 테스트 둘이다 — tests/test_legacy_names.py:62 · tests/test_roadmap_ontology.py:64."
    fix: "RC8 을 손댈 때 함께 지운다. shared 파일이라 spec-distill · quality-gates 두 판이 같이 오른다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "plugins/spec-distill/scripts/seed_provenance.py"
    anchor: "하위 명령 marks"
    line: 278
    claim: "앞 판의 의도 맞추기가 seed 문장 표시를 대조하던 명령이다. 지금 부르는 skill 이 없고 `classify` 만 산다. seed_review_log.py 의 CLI(`one-line` · `append-verbatim` · `log`)도 만드는 skill 이 없는 템플릿 글에서만 나온다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "references/compression.md:65 「앞 판의 의도 맞추기가 부르던 … 지금 의도 맞추기는 seed 를 만들지 않는다」. classify 는 skills/context-build/references/seed-input.md:52 가 부른다. seed_review_log 의 CLI 이름은 templates/interview-seed-audit-template.md:33 · :69 에만 있다. 모듈로서의 seed_review_log 는 raw_source · record_source · check_verbatim_coverage · build_brief_bundle · team_write 가 쓰므로 통째로는 못 걷는다."
    fix: "RC7(seed 읽기 걷기)에 묶는다. 따로 먼저 지워도 된다."
    size: 작음
    held_by: "#487"
    확신: 중간
  - id: RC6
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "cmd_migrate / migrated_text(old_text, read_bundle=None)"
    line: 535
    claim: "한 줄 `- 범위: 한다 … / 안 한다 …` 를 하위 항목 꼴로 바꾸는 일회용 명령이다(7.1.0, 2026-10-17). 부르는 skill · reference 가 보이지 않는다. `read_bundle` 인자는 「옛 호출 꼴과 맞추려고 받을 뿐 쓰지 않는다」."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "`roadmap_write … migrate` 검색은 자기 docstring(:15) · CHANGELOG:1702 · tests/test_roadmap_migrate.py 뿐이다. 레포에 남은 한 줄 범위는 `한다: … / 안 한다: …` 꼴이라(roadmaps/2026-11-14-conductor-context-economy-brief · 2026-11-14-framing-interview-constraint-audit-brief · 2026-11-20-test-method-rework-brief 의 roadmap.md) team_files.py:30 SCOPE_RE 에 맞지 않는다. 코드를 읽으면 이 명령은 그것들을 거절한다(:556). 그 꼴은 지금도 생길 수 있다 — roadmap_render.py:345-350 scope_lines 는 맞지 않는 표 칸을 한 줄 그대로 쓴다. 확인 빈틈: 긴 줄로 잘린 README.md:131 · :193 이 `migrate` 패턴에 걸렸는데 내용을 보지 못했다."
    fix: "README 두 줄을 읽어 권하는 글이 없으면 migrate 와 테스트를 지운다. 남길 거면 `한다:` 꼴도 받게 한다."
    size: 작음
    held_by: "없음"
    확신: 중간

  # ---- 크고 만드는 쪽이 이미 없는 것 ----
  - id: RC7
    path: "plugins/spec-distill/skills/context-build/references/seed-input.md"
    anchor: "seed 입력 규약 (type: intent-seed · 옛 기록은 interview-seed)"
    line: 0
    claim: "의도 맞추기가 만들던 seed 로 컨텍스트 쌓기를 시작하는 길이다. 13.0.0(2026-12-11)이 seed 를 기록 파일(`type: intent-record`)로 바꾸며 받는 쪽만 그대로 뒀다. 이 구역에서 가장 큰 갈래다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 중간
    evidence: "받는 자리: scripts/interview_state.py:226-239(NEW-SEED) · raw_source.py · seed_provenance.py · seed_body.py · seed_review_log.py · templates/interview-seed-audit-template.md(가리키는 곳은 seed_review_log.py:119 와 finishing.md:110 뿐) · context-build/SKILL.md:4,13,60-64,70,75,97,610-614 · finishing.md:87,112,297 · references/compression.md:17,56,65 · README.md:44,77,94,136,138. seed 를 만드는 skill 은 없다. 자료: docs/superpowers/intent 에 intent-seed 8개(2026-11-29 – 12-15), docs/superpowers/interview 에 interview-seed 여러 개. intent-seed 8개는 모두 짝 brief 가 있어 이미 쓰였다. 새 꼴은 실제로 돌았다 — 2026-12-23-skill-size-compaction-intent.md(intent-record)가 brief 와 로드맵까지 갔다."
    fix: "조건: 컨텍스트 쌓기에 아직 넘기지 않은 seed 가 없음(이 레포는 없음, 다른 레포는 모름). team 형식의 framing 원자료 길(team_check · team_write)이 seed audit 을 읽으므로 그쪽을 먼저 정한다. 함께 쓰는 모듈은 남기고 seed 전용 갈래만 걷는다."
    size: 큼
    held_by: "#487 (「새 꼴이 실제로 돈 뒤에 본다」)"
    확신: 높음
  - id: RC8
    path: "shared/settings/legacy_names.py"
    anchor: "OLD_KIND · OLD_HEAD_KEY · OLD_TAIL · OLD_DEFAULT_DIR"
    line: 10
    claim: "9.3.0(2026-11-24)이 `interview-*` 를 `intent-*` · `context-*` 로 바꾸며 옛 종류 글자 · `source_interview` 머리 키 · `-interview` 이름 꼬리 · `docs/superpowers/interview/` 폴더를 계속 읽게 둔 대응표다. 11.1.0(2026-12-01)이 이 길을 남긴다고 다시 적었다. 옛 글자를 쓰는 쪽은 없다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 낮음
    evidence: "자료가 많다: docs/superpowers/interview/ 의 2026-07-26 – 11-20 파일이 모두 옛 종류 글자다. `source_interview:` 는 65개 파일(superpowers/specs 62 · 로드맵 산출물 2 · archive 1)이고 마지막은 2026-11-26-test-prune-design.md 다. `type: interview-state` 상태 파일 8개는 모두 옆에 brief 가 있어 끝난 일이라 이어 갈 후보가 되지 않는다. 쓰는 스크립트: check_brief · check_bundle_coverage · control_plane · interview_state · raw_source · roadmap_draft_entry · roadmap_status(:403 · :765) · spec_review_bundle · state_path · team_check · team_write · repo_defaults."
    fix: "둘로 나눈다. (가) 이어 가기 · 새 seed 받기 · 옛 폴더 경로 검사는 RC7 과 함께 걷을 수 있다. (나) `source_interview` 읽기는 옛 로드맵의 상태를 계산할 때 쓰므로, 그 설계문서들이 archive 로 가거나 머리 키를 한 번에 바꾼 뒤에 걷는다."
    size: 중간
    held_by: "#487 (「옛 이름 읽기」)"
    확신: 높음
  - id: RC9
    path: "shared/settings/repo_defaults.py"
    anchor: "_old_intent_dir / OLD_SETTING_KEY 갈래"
    line: 380
    claim: "레포 설정 `.devbrew.md` 의 옛 키 `interview_dir` 를 읽고 알림을 낸다(9.3.0). 옛 키가 없어도 옛 기본 폴더를 「옛 의도 폴더」 로 늘 돌려주고, check-path 가 거기의 옛 꼴 이름을 받는다(:696-702)."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 낮음
    evidence: "이 레포의 .devbrew.md 에 `interview_dir` 도 `intent_dir` 도 없다. 옛 폴더를 설명하는 글은 finishing.md:52,61,611,653-662 · roadmap-draft/SKILL.md:125,171,186 · pr-merge.md:76-89 · state-file.md:4 · context-build/SKILL.md:130 에 퍼져 있다."
    fix: "조건: 이 플러그인을 쓰는 다른 레포에 `interview_dir` 가 없음(여기서 알 수 없다). 걷을 때 알림이 사라져 조용히 기본 폴더로 가지 않게, 한 판은 모르는 키 오류로 드러나게 한다 — check_layer 가 이미 unknown_key 를 낸다."
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC10
    path: "plugins/spec-distill/scripts/interview_state.py"
    anchor: "legacy_state / cmd_migrate (migrate-legacy, context-state: LEGACY)"
    line: 248
    claim: "5.x 의 `.claude/spec-distill/<세션 id>/state.local.md` 를 docs 로 옮기는 길이다(6.0.0, 2026-10-15). 같은 세션 id 로 다시 들어올 때만 발동한다. 만드는 쪽은 없다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "이 기계의 본 checkout `.claude/spec-distill/<세션>/` 바로 아래와 `.claude/worktrees/*` 에 state.local.md 가 0개다. 나온 것은 지휘 보관 폴더 `conductor/*/files/` 안의 테스트 찌꺼기뿐이고 이 명령은 그 자리를 보지 않는다. 글: state-file.md:15,65-66,77,110-118 · worktree-entry.md:11. 테스트: test_interview_state.py:573-701,820 · test_interview_state_flow.sh:311-314."
    fix: "조건: 두 달 넘은 5.x 인터뷰를 이어 열 사람이 없음. 판결 `LEGACY` · 명령 · 글 · 테스트를 함께 걷는다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC11
    path: "plugins/spec-distill/scripts/ledger_sweep.py"
    anchor: "migrate_old_ledger · migrate_session · sweep_old_sessions · LEGACY_INTERVIEW"
    line: 117
    claim: "옛 `<세션 id>/docreview/` 원장을 `.docreview/<키>/` 로 옮기고 옛 세션 폴더를 치운다(6.0.0). `state.local.md` 가 있는 옛 폴더는 지우지 않고 리뷰 진입마다 「옮기지 않은 옛 인터뷰 기록」 을 알린다. 문서가 사라진 원장 정리(첫 갈래)는 지금도 필요해 이 항목이 아니다."
    touches: []
    decides: [OQ2, OQ3]
    kind: 죽은것
    harm: 낮음
    evidence: "이 기계의 본 checkout 에서 `.claude/spec-distill/*/*.md` 가 0건이라 옛 세션 폴더가 없다. 글: README.md:154,400 · switches.md:23-24."
    fix: "RC10 과 한 PR 로 걷는다. 다른 기계의 옛 폴더를 자동으로 지우게 바꾸지는 않는다(그것은 OQ3 의 물음)."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "plugins/spec-distill/skills/context-build/references/state-migration.md"
    anchor: "state-migration.md 전체 (가리키는 자리: context-build/SKILL.md:647-652)"
    line: 0
    claim: "0.x – 7.x 가 쓴 상태 파일의 옛 키(`coverage_mapper_dispatches` · `blind_spot_dispatches` · `non_user_streak` · `rereview_count` · `interview_round` 등)를 이어 갈 때 옮기는 규칙이다. 5.5.0(2026-10-12) · 7.7.0(2026-10-19) 때 늘었다. saturation.md:53 의 「묶음 표지 없는 옛 블록」 도 같은 뿌리다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "레포의 끝나지 않은 상태 파일은 docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.state.md 하나이고 지금 꼴이다. 옛 상태 파일 8개는 모두 끝난 일이다. 픽스처 tests/fixtures/state-legacy-interview-round.md 가 이 규칙을 잡고 있다."
    fix: "조건: 7.7.0 앞에 시작해 끝나지 않은 상태 파일이 없음(이 레포는 충족). 파일 · SKILL 의 가리킴 · 픽스처를 지운다."
    size: 작음
    held_by: "없음"
    확신: 높음

  # ---- 지휘 기계 상태 · 현황판 ----
  - id: RC13
    path: "plugins/spec-distill/scripts/conductor_state.py"
    anchor: "OLD_PR_CELLS = 4 / class OldPrRows"
    line: 74
    claim: "8.7.0(2026-10-22) 앞 판이 쓴 4칸 PR 캐시 줄을 만나면 멈추고 다시 채우기 절차로 보낸다. 지휘 skill 이 이 드문 경우에 절차 한 절을 쓴다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "이 기계의 machine.md 10개 중 8개의 writer 를 봤다 — 모두 8.25.0 이상이라 4칸 줄을 쓸 수 없다. 나머지 둘은 2026-12-23 로드맵이다. 글: epic-conductor/SKILL.md:80,93-104 · conducting-resume.md:63 · conducting-step-1.md:5. 던지고 받는 자리: conductor_state.py:251-252 · conductor_ledger.py:130."
    fix: "조건: 8.7.0 앞에 시작해 멈춘 로드맵이 다른 기계에 없음. 걷어도 칸 수 오류로 멈추므로 조용히 틀리지 않는다. skill 의 절차 절도 함께 지운다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC14
    path: "plugins/spec-distill/scripts/conductor_state.py"
    anchor: "RETIRED_SECTIONS = (\"레포 설정\", \"시작 승인\") / has_old_repo_settings"
    line: 67
    claim: "기계 상태의 옛 두 절(시작 승인은 8.10.0 2026-10-24, 레포 설정은 8.12.0 2026-10-26 에 은퇴)을 읽고 버리며 알림을 낸다. 그 알림 갈래가 다섯 스크립트에 되풀이된다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "conductor_branch.py:819-832,976-984 · conductor_ledger.py:146-154,977 · leader_seat.py:103-107,663-667 · merge_check.py:807-808 · conductor_sync.py:231 · 글 conductor-state-branch.md:128. 이 기계에서 본 machine.md 8개에 두 절이 0건이고, writer 가 모두 은퇴한 판보다 뒤다."
    fix: "RC13 과 한 PR 로 걷는다. 다시 쓰면 저절로 사라지는 절이라 조건도 같다. `표지 세션` 절이 없는 파일(8개 중 4개)은 실제로 있으므로 OPTIONAL_SECTIONS 는 남긴다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC15
    path: "plugins/spec-distill/scripts/conductor_status.py"
    anchor: "다섯째 자리 「편지」 절을 읽고 버리는 갈래"
    line: 39
    claim: "11.0.0(2026-12-01)이 편지를 걷으면서 옛 STATUS.md 의 「편지」 절을 읽고 버리게 뒀다(:93 · :123-124). 만드는 쪽은 없고, 현황판을 한 번 새로 쓰면 사라진다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "CHANGELOG 11.x 「현황판 읽기가 옛 꼴(다섯째 자리 「편지」 절)도 받아 그 절을 버린다」. 자료는 원격 `conductor/*` 상태 브랜치에 있어 확인하지 못했다. 같은 파일 :51 의 「지휘 세션」 낱말 받기는 13.4.0(2026-12-23)에 막 들어온 것이라 아직 걷을 때가 아니다."
    fix: "조건: 살아 있는 `conductor/*` 브랜치의 STATUS.md 에 「편지」 절이 0건. git 으로 한 번 세면 정해진다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  # ---- 이름이 사실과 어긋난 것 ----
  - id: RC16
    path: "plugins/spec-distill/scripts/merge_prep.py"
    anchor: "FORMAT_OLD · conductor_sync.py LAYOUT_OLD · 글의 「옛 형식」"
    line: 0
    claim: "`layout: team` 이 없는 로드맵을 코드와 글이 「옛 형식」 이라 부르지만, 지금 실제로 쓰는 형식은 이것 하나다. team 형식 로드맵은 레포에 0개이고, 생성기는 `--layout` 을 주지 않으면 오늘도 이 형식을 만든다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "docs 전체에서 `^layout:` 0건, 로드맵 11개 모두 layout 없음(2026-12-23 의 둘 포함). 이슈 #499 「지금 있는 로드맵은 모두 옛 형식이다」, #445 「devbrew 에서는 이 계약이 한 번도 돌지 않는다」. 부르는 자리: shared/settings/team_layout.py:111-116 · qg_review_state.py:6-7 · team-files.md · conducting-team.md · conductor-dispatch.md · conductor-remote.md · conductor-state-branch.md · qg-review.md."
    fix: "「옛 형식」 을 걷을 대상으로 세지 않는다. team 형식을 기본으로 켤지 지휘 맥락 경제 E5 가 정할 때까지 이름만 「기본 형식」 으로 고칠지 정한다."
    size: 중간
    held_by: "#499 · 에픽(2026-11-14-conductor-context-economy-brief E5)"
    확신: 높음

  # ---- 끄기 변수 ----
  - id: RC17
    path: "plugins/quality-gates/switches.md"
    anchor: "은퇴 행 표 — DEVBREW_QUALITY_GATES_DISABLE_SPEC_CONFORMANCE 가 없다"
    line: 0
    claim: "은퇴한 끄기 변수를 알리는 자리가 둘로 갈라졌다. 대부분은 switches.md 표를 진입 검사가 읽어 알리는데, `DEVBREW_QUALITY_GATES_DISABLE_SPEC_CONFORMANCE`(qg 13.0.0, 2026-10-11 에 제거)는 표에 없고 codex 러너가 따로 알린다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 낮음
    evidence: "따로 알리는 자리: quality-gates/scripts/run_codex_reviewer.sh:182-183 · SKILL.md:591 · README.md:512. README 의 표(:428-436)에도 이 행이 없다. spec-distill README.md:417-421 도 표 밖에서 3.0.0 · v0.36.0 · 6.0.0 의 은퇴 이름 다섯 줄을 따로 적는다."
    fix: "표에 은퇴 행 하나를 더하고 러너의 전용 알림 · SKILL 줄을 지운다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC18
    path: "shared/entry/entry_preflight.py"
    anchor: "elif row[\"state\"] == \"은퇴 예정\""
    line: 174
    claim: "켜진 은퇴 변수를 「더 듣지 않는다」 로 알리는 장치다. 옛 이름을 별칭으로 실제로 듣는 곳은 찾지 못했다. spec-distill 의 은퇴는 10.0.0(2026-11-26)부터다. 유예 상태 「은퇴 예정」 을 쓰는 행은 세 플러그인 표에 하나도 없다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 낮음
    evidence: "spec-distill switches.md 은퇴 10행 · quality-gates 6행. project-init switches.md 에서 「은퇴 예정」 은 상태 설명 줄(:8)에만 나온다. shared/tests/test_switch_tables.sh:101-124 가 은퇴 행을 고정한다. 유예 종료 날짜나 판을 적은 갈래는 이 표들에서 보지 못했다."
    fix: "은퇴 행은 꺼 둔 사용자에게 필요한 알림이라 남기되, 몇 판 뒤에 행을 지울지 표에 한 줄로 정한다. 「은퇴 예정」 은 다음 은퇴 때 쓸 단계라 남길지 함께 정한다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC19
    path: "tools/plugin-evals/run_evals.py"
    anchor: "옛 DEVBREW_DISABLE_<플러그인>"
    line: 44
    claim: "평가 도구가 환경에서 옛 어순의 끄기 변수도 다룬다. 이 어순을 읽는 플러그인은 이제 없다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "`DEVBREW_DISABLE_` 는 plugins 에서 CHANGELOG 에만 나온다. tools 쪽은 이 줄과 test_run_evals.py:300 뿐이다."
    fix: "옛 어순 갈래와 테스트 줄을 지운다. 단 이 도구가 설치된 옛 판 플러그인도 재면 남긴다(확인 못 함)."
    size: 한줄
    held_by: "없음"
    확신: 중간

  # ---- qg · 리뷰 엔진 · codex ----
  - id: RC20
    path: "plugins/spec-distill/scripts/qg_review_state.py"
    anchor: "LEGACY_TRACES · LEGACY_SITES · legacy_folders · --legacy-trace"
    line: 54
    claim: "리뷰 상태 파일이 생기기 전에 연 에픽 PR 을 위한 길이다. 옛 PR 본문이나 기록 줄의 흔적이 있으면 PR 전체를 처음부터 리뷰한다고 알린다. 상태 스크립트가 생긴 2026-11-30 무렵 들어온 것으로 보이나 정확한 판은 확인하지 못했다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "코드 :300-321 · :410-429 · :1513, 글 qg-review.md:132 「이 변경 전에 시작한 PR」. 조사 자료의 열린 PR 은 495 · 497 · 503 · 504 · 506 · 507 · 508 로 모두 최근 번호다. qg-review.md:60 의 옛 자리 글자 `merged-pr<번호>` 읽기도 같은 종류다. 락: test_qg_review_reference.sh:691 · test_qg_review_state.py:251-271."
    fix: "조건: 상태 스크립트가 들어오기 전에 연 에픽 PR 이 모두 닫힘(이 레포는 충족으로 보인다). 옵션 · 함수 · 글 · 테스트를 함께 걷는다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC21
    path: "plugins/quality-gates/scripts/qg-gc.py"
    anchor: "LEGACY_SESSION_MARKERS"
    line: 57
    claim: "옛 qg 가 남긴 세션 폴더를 알아보고 치우려고 옛 표지 파일 이름 넷(`files.md` · `publish-eligible.md` · `pipeline.md` · `runtime-evidence.md`)을 계속 센다. 주석이 걷는 조건을 「4.x 잔여가 전부 TTL 을 지나간 뒤」 로 적는다."
    touches: []
    decides: [OQ2, OQ3]
    kind: 죽은것
    harm: 낮음
    evidence: "만드는 쪽 없음(주석 :36 · :54). 5.0.0 은 2026-08-27, 10.0.0 은 2026-10-09 이고 TTL 은 24시간이다. 이 기계의 .claude/quality-gates 와 워크트리에서 그 이름의 파일이 0개다. setup-qg.sh:279 도 목록을 읽는다. baseline-cache 를 세션으로 받지 않는 setup-qg.sh:212 는 이 기계에 그 폴더가 실제로 남아 있어 아직 쓰인다."
    fix: "주석이 적은 조건이 이 기계에서는 찼다. 목록 · setup-qg 참조 · README.md:537 을 걷는다. 오래 안 쓴 다른 기계의 폴더는 저절로 치워지지 않게 된다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC22
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "engine_lines_since 없는 옛 원장 · count_logged 없는 옛 원장 · 판정 \"legacy\""
    line: 520
    claim: "줄 출처 기록이나 계수 기록이 없던 때의 리뷰 원장을 한 번 넘기고 게이트에 공시한다. docreview_config.py:91 은 config 없는 원장을 기본값으로 읽는다. 원장 확인값 관련 변경은 7.5.0(2026-10-19)이고 나머지 도입 판은 확인하지 못했다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 낮음
    evidence: "자리: docreview_state.py:531-537,588,620,660,736-746,855,1091-1092,1959-1968,2009,2792-2794,2877-2886. 이 기계의 .docreview 원장 중 셋만 열어 봤다 — 2026-10-27 원장은 두 이름 가운데 한 줄만 나와 옛 원장일 수 있고, 2026-11-13 과 2026-12-05 는 둘 다 있다."
    fix: "조건: 다시 리뷰할 문서의 원장에 두 키가 모두 있음. 옛 원장은 지우면 라운드 1 부터 다시 세므로, 걷을 때 옛 원장을 깨진 원장으로 막지 말고 새 원장으로 시작하게 한다. shared 라 여러 플러그인 판이 오른다."
    size: 중간
    held_by: "없음"
    확신: 낮음
  - id: RC23
    path: "shared/codex/codex_jsonl.py"
    anchor: "legacy `{\"msg\": {...}}` 형태 / (Codex 0.130+), else use event directly (legacy)"
    line: 13
    claim: "바깥 도구 codex 0.130 앞 판의 평평한 출력 꼴도 읽는다. 우리 옛 꼴이 아니라 사용자가 깐 codex 판에 달린 호환이다. runner_common.sh:111-141 이 옛 `[profiles.<이름>]` 설정을 알리는 것도 같은 종류다(12.11.0, 2026-12-09)."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 낮음
    evidence: "같은 갈래가 codex_findings_to_yaml.py:14 와 quality-gates/scripts/extract_codex_artifact_yaml.py:41,57 에도 있다. 받치는 codex 최소 판을 적은 곳은 찾아보지 않았다."
    fix: "받칠 codex 최소 판을 먼저 정한다. 그 전에는 걷지 않는다 — 걷으면 옛 codex 의 결과가 비어 보일 수 있다."
    size: 작음
    held_by: "없음"
    확신: 중간

  # ---- 옛 brief · 로드맵 문서 읽기 ----
  - id: RC24
    path: "shared/settings/roadmap_model.py"
    anchor: "OLD_HISTORY_RE · RISK_LINE_RE 의 번호 없는 꼴"
    line: 283
    claim: "옛 재분해 이력 한 줄(`- <날짜> · …`, 7.1.0 2026-10-17 앞)과 번호 없는 위험 줄(7.8.0 2026-10-20 앞)을 읽는다. 옛 결과물을 위한 비슷한 갈래가 check_brief.py:1187 · :1356 과 check_verbatim_coverage.py:114 FIRST_CELL_OLD(8.24.0, 2026-11-18)에 있다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 낮음
    evidence: "roadmaps/*/roadmap.md 에 옛 이력 한 줄은 0건이다 — 이 갈래는 레포 자료가 없다. 번호 없는 `- 위험 — 숨은 가정` 줄은 docs/superpowers/interview 의 brief(2026-08 – 10)와 상태 파일에 남아 있고, 2026-12-23 상태 파일도 지금 이 꼴로 쓴다. 그래서 위험 줄 꼴은 상태 파일 쪽에서는 옛 꼴이 아니다."
    fix: "이력 한 줄 갈래는 지금 걷을 수 있다. 번호 없는 위험 줄은 옛 brief 로 로드맵을 다시 계산할 일이 없을 때만 brief 쪽에서 걷고, 상태 파일 쪽은 남긴다."
    size: 작음
    held_by: "없음"
    확신: 중간
unanswered: "다른 레포 · 다른 기계에 옛 설정 키, 넘기지 않은 seed, 5.x 상태 파일이 남아 있는지는 이 레포로 답할 수 없다. 원격 conductor/* 브랜치의 STATUS.md 도 보지 않았다."
```

`shared/entry/check_invocation_surface.py:290-304`(축 I)는 옛 호출 이름을 받는 것이 아니라 살아 있는 글에 남지 못하게 막는 검사라 항목에서 뺐다.

## 못 본 것

- **grep 줄만 보고 구현을 열지 않은 갈래(항목으로 올리지 않음):**
  - `brief_review_state.py:10-11,44,77-93` — 옛 두 키와 `migrated` 열거
  - `review_entry.py:19` — 옛 소비자용 `"1"`
  - `team-files.md:117,771` — 근거 칸 없는 옛 사람 줄
  - `roadmap-draft/SKILL.md:70` — 「옛 흐름에서 승인만 하고 끊긴 표」
  - `human_lines.py:391,677` — 꺼짐일 때 「옛 방식」
- **docreview_state.py(RC22):** 해당 줄 둘레만 읽었고 원장은 셋만 표본으로 봤다.
- **긴 줄로 잘린 글:** spec-distill README.md:94 · 131 · 193 등과 conducting-step-1 · 3 · 4 · 7 의 일부, project-init README.md:112 · SKILL.md:236 은 내용을 보지 못했다.
- **도입 판:** CHANGELOG 의 「옛 · 이월 · 지운다」 검색은 앞 144줄만 읽었다. 판을 적지 못한 갈래(RC2 · RC20 · RC22 일부)는 그 때문이다.
- **심볼릭 링크:** Grep · Glob 은 링크를 건너뛴다. shared 쪽은 정본에서 봤다.
- **열린 PR:** prs/*.md 는 옛 형식 낱말로만 검색했고, 이 갈래들을 걷는 PR 은 나오지 않았다.

## 이 구역 한눈에

선행 조건 없이 걷을 수 있는 죽은 것은 RC1 · RC2 이고(RC3 – RC6 은 작은 확인 뒤), 이 기계에서 자료 0건을 확인한 이월 길은 RC10 – RC14 · RC21 이다.
가장 큰 덩어리는 만드는 쪽이 없어진 seed 읽기(RC7, 이슈 #487)이고, 옛 이름 대응표(RC8)는 `source_interview` 를 쓰는 옛 설계문서 때문에 한 번에는 못 걷는다.
「옛 형식」 로드맵(RC16)은 이름과 달리 지금 쓰는 유일한 형식이라 걷을 대상이 아니다.
~~~~

### 조사 15 — repo-researcher · R1 · 묶음 1
~~~~
구역 「shared 정본」 조사 결과입니다. 읽기와 이름 찾기로만 확인했고, 테스트와 스크립트는 하나도 돌리지 않았습니다. 바꾼 파일은 없습니다.
경로는 모두 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup/` 기준 상대 경로입니다.

```yaml
repo_claims:
  - id: RC1
    path: "shared/README.md"
    anchor: "qg 차등 테스트 실행 공유본(스크립트 넷 · 소비자 규칙은 그 폴더 README)"
    line: 33
    claim: "test-selection 폴더의 스크립트를 넷이라 하고 소비자를 qg 로만 적는다. 실제 스크립트는 다섯이고 spec-distill 도 그 가운데 둘을 싣는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/test-selection/README.md#「qg 차등 테스트가 쓰는 스크립트 다섯의 정본이다」(3행). 실제 파일: run-test-selection.sh · diff-test-results.py · compute-test-scope-candidates.sh · compute-test-scope-candidates.py · resolve-baseline.sh. spec-distill 쪽: plugins/spec-distill/scripts/{run-test-selection.sh,resolve-baseline.sh} 가 Read 로 열린다"
    fix: "수를 다섯으로 고치거나 빼고, 소비자에 spec-distill 을 적는다(폴더 README 3행의 「qg 차등 테스트가 쓰는」 도 같이)"
    size: 한줄
    held_by: "없음(#504 가 shared/test-selection/README.md 를 바꾼다. shared/README.md 는 그 파일 목록에 없다)"
    확신: 높음

  - id: RC2
    path: "shared/README.md"
    anchor: "탐지·재비판 agent 둘, 앵커·라우팅·상태 스크립트 넷, 절차 reference 하나"
    line: 38
    claim: "docreview 폴더를 agent 둘 · 스크립트 넷이라 적었지만 실제는 agent 셋 · 스크립트 여덟이다. reference 하나는 맞다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/docreview/agents/{doc-critic,doc-critic-web,doc-recritic}.md · shared/docreview/scripts/{docreview_advice,docreview_anchor,docreview_ask,docreview_config,docreview_route,docreview_state,nofollow_write}.py + run_docreview_codex_reviewer.sh"
    fix: "수를 빼고 역할만 적거나 지금 수로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC3
    path: "shared/codex/detect_codex.sh"
    anchor: "**잴 것이다 — 그 파일은 Task 16이 만든다. 이 커밋 시점에는 아직 없다.**"
    line: 17
    claim: "배포 링크를 재는 락이 아직 없다고 적었지만 그 파일은 있다. 두 플러그인에 그대로 실리는 파일이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/tests/test_copy_of_contract.sh 가 있고, shared/README.md 「정본과 배포 지점이 같다는 보장」 절이 그것을 지금의 락으로 설명한다"
    fix: "「… 가 잰다」 로 고치고 Task 문장을 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC4
    path: "shared/codex/detect_codex.sh"
    anchor: "보안 컨트롤 훼손이다(CLAUDE.md:48)"
    line: 31
    claim: "지금 CLAUDE.md 에 없는 줄 · 절 · 문구를 근거로 인용하는 주석이 여럿이다. CLAUDE.md 는 28줄이고 kill switch · 「컴포넌트 격리」 · 「Loud logging …」 이 없다. 자리: detect_codex.sh 31 · 49, shared/entry/check_invocation_surface.py 33(CLAUDE.md 컴포넌트 격리), shared/codex/runner_common.sh 65(CLAUDE.md \"Loud logging을 동반한 graceful degradation\")와 그 사본 둘, 구역 밖 테스트 shared/tests/test_copy_of_contract.sh 1164 · test_docreview_agents.sh 30 · test_skill_cost_class_place.sh 3."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "CLAUDE.md 전체(1–28행) — 제목은 원칙 · Git Workflow · 플러그인 · 글 넷뿐"
    fix: "인용을 지우고 이유만 그 자리에 남긴다(또는 지금 있는 문서의 절로 바꾼다)"
    size: 작음
    held_by: "없음(#495 가 check_invocation_surface.py 와 test_skill_cost_class_place.sh 를 바꾸지만, 이 인용을 고치는지는 확인 못 함)"
    확신: 높음

  - id: RC5
    path: "shared/codex/runner_common.sh"
    anchor: "synthesize_artifact_findings.py:85-93 · codex_findings_to_yaml.py:89-103 · synthesize_findings.py:37-42 · run_codex_reviewer.sh:92"
    line: 20
    claim: "줄 번호 인용 넷이 지금 다른 코드를 가리킨다(20 · 37 · 40 · 48행). 두 플러그인의 물리 사본에도 같은 글이 실린다. 26행의 extract_codex_artifact_yaml.py:76 은 맞다."
    touches: []
    decides: [OQ1]
    kind: 틀린정보
    harm: 낮음
    evidence: "synthesize_artifact_findings.py#_is_findings_doc 는 96행 · codex_findings_to_yaml.py#yaml_emit 는 113행부터 · synthesize_findings.py 37–42행은 import 줄 · run_codex_reviewer.sh 92행은 OUTPUT_PATH 절대화 줄"
    fix: "줄 번호를 빼고 함수 이름만 남긴다(정본과 사본 둘을 같이)"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC6
    path: "shared/codex/codex_findings_to_yaml.py"
    anchor: "이 러너는 자기가 선언한 계약을 어겼다 (`tests/test_codex_runner_degrade_contract.sh:43`)"
    line: 383
    claim: "계약 자리로 든 43행은 계약 선언이 아니라, 지워진 run_brief_codex_reviewer.sh 의 옛 결함을 적은 주석 끝줄이다. 경로도 어느 플러그인의 tests/ 인지 적지 않았다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh 40–43행"
    fix: "줄 번호를 지우고 파일 이름만 두거나 인용을 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC7
    path: "shared/codex/runner_common.sh"
    anchor: "codex_extract_or_fallback"
    line: 176
    claim: "부르는 곳이 없는 함수다. 주석 스스로 지금 부르는 러너가 없고 지우는 것은 별도 PR 이라고 적었다. 사본 둘(plugins/{quality-gates,spec-distill}/scripts/runner_common.sh)과 117행 · plugins/quality-gates/tests/test_codex_extractor_positive_marker.sh 91행의 언급이 딸려 있다."
    touches: []
    decides: [OQ1, OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins · shared · tools · docs 이름 찾기 — 정의와 사본 · 주석 · CHANGELOG 뿐. run_codex_reviewer.sh 277행과 run_docreview_codex_reviewer.sh 508행은 codex_findings_to_yaml.py 를 직접 부른다"
    fix: "함수와 그 주석을 정본 · 사본 둘에서 같이 지운다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC8
    path: "plugins/spec-distill/scripts/codex_prompt_common.py"
    anchor: "# copy-of: shared/codex/codex_prompt_common.py"
    line: 1
    claim: "spec-distill 에 실린 이 물리 사본을 import 하는 코드가 spec-distill 에 없다. 쓰던 빌더(build_seed_codex_prompt.py)는 지워졌고, 정본 docstring 도 소비자를 quality-gates 의 빌더 둘로만 적는다."
    touches: []
    decides: [OQ1, OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "`from codex_prompt_common` 은 plugins/quality-gates/scripts/{build_codex_prompt,build_artifact_codex_prompt}.py 뿐. shared/docreview/scripts/run_docreview_codex_reviewer.sh 127행 「이 러너는 그 모듈을 import 하지 않는다」(prompt-preamble.md 만 직접 읽는다). 남은 언급은 plugins/spec-distill/tests/test_review_hook_removed.py 94행의 파일 목록"
    fix: "사본을 지우고 test_review_hook_removed.py 의 목록에서 뺀다. prompt-preamble.md 는 docreview 러너가 쓰므로 남긴다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC9
    path: "shared/codex/codex_findings_to_yaml.py"
    anchor: "DESIGN_KEYS · --emit-keys design"
    line: 67
    claim: "design keyset 을 넘기는 실행 쪽 호출자가 없다. 테스트만 쓴다. 391행의 「두 소비 경로(qg-review 어휘, spec-distill design-doc 어휘)」 도 옛 구성이다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "run_codex_reviewer.sh 277–281행은 --emit-keys 없이(기본값) 부르고 run_docreview_codex_reviewer.sh 508행은 docreview 를 넘긴다. design 은 plugins/spec-distill/tests/test_codex_findings_to_yaml.py 30 · 128 · 319 · 336 · 364행과 CHANGELOG 에만 있다"
    fix: "design 갈래를 지우고 테스트를 docreview · default 로 옮긴다(테스트 정리가 딸린다)"
    size: 중간
    held_by: "없음"
    확신: 높음

  - id: RC10
    path: "plugins/quality-gates/README.md"
    anchor: "--emit-keys default|design"
    line: 96
    claim: "실제로 쓰는 docreview 값이 빠지고 아무도 안 쓰는 design 이 적혀 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/codex/codex_findings_to_yaml.py 292행 {\"design\": DESIGN_KEYS, \"docreview\": DOCREVIEW_KEYS}"
    fix: "default|docreview 로 고친다(RC9 와 같이)"
    size: 한줄
    held_by: "없음(#504 · #508 이 같은 README 를 바꾼다 — 충돌만 주의)"
    확신: 높음

  - id: RC11
    path: "shared/codex/detect_codex.sh"
    anchor: "! -f \"${HOME:-/nonexistent}/.codex/auth.json\""
    line: 79
    claim: "인증 확인은 $HOME/.codex 만 보고 CODEX_HOME 을 읽지 않는다. 같은 폴더의 러너 조각은 CODEX_HOME 을 먼저 본다. CODEX_HOME 에만 로그인해 둔 사용자는 API 키가 없으면 auth_missing 이 되어 codex 리뷰가 빠진다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "shared/codex/runner_common.sh#codex_profile_name 132행 dir=\"${CODEX_HOME:-}\" · plugins/quality-gates/README.md 156행 「CODEX_HOME, 없으면 홈의 .codex」"
    fix: "인증 확인도 CODEX_HOME 을 먼저 보고 없으면 $HOME/.codex 를 본다 + 테스트 하나"
    size: 작음
    held_by: "없음"
    확신: 중간   # 코드 차이는 확인함. codex 가 auth.json 을 CODEX_HOME 에 두는지는 레포 밖 사실이라 확인 못 함

  - id: RC12
    path: "shared/codex/runner_common.sh"
    anchor: "[spec-distill] fail-closed YAML 기록 실패"
    line: 98
    claim: "두 플러그인이 같이 쓰는 코드가 오류 머리에 한쪽 플러그인 이름을 박았다. write_failclosed 는 quality-gates 의 문서 리뷰에서도 [spec-distill] 로, run_docreview_codex_reviewer.sh 92행의 정리 실패 줄은 spec-distill 에서도 [quality-gates] 로 나온다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "write_failclosed 의 호출자는 shared/docreview/scripts/run_docreview_codex_reviewer.sh 82행 하나이고 두 플러그인이 그 러너를 싣는다. 그 러너의 다른 줄은 [docreview], runner_common.sh 69행은 [devbrew:codex] 를 쓴다"
    fix: "98행은 [devbrew:codex], 러너 92행은 [docreview] 로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC13
    path: "shared/entry/check_invocation_surface.py"
    anchor: "LIVE_PREFIX = (\"plugins/\", \"shared/\", \"docs/philosophy/\", \"docs/git-workflow/\")"
    line: 78
    claim: "검사 대상에 든 docs/philosophy/ 폴더가 레포에 없다. 테스트의 해당 사례는 지어낸 파일로만 돈다."
    touches: []
    decides: [OQ1]
    kind: 공허
    harm: 낮음
    evidence: "docs/{philosophy,git-workflow}/** 를 찾으면 docs/git-workflow/ 의 셋만 나온다 · shared/tests/test_invocation_surface.sh 170–171행이 docs/philosophy/x.md 를 만들어 잰다"
    fix: "접두를 빼고 그 테스트 사례를 docs/git-workflow/ 로 옮긴다"
    size: 작음
    held_by: "없음(#495 가 두 파일을 모두 바꾼다. 요약에 이 낱말은 없음 — 충돌 주의)"
    확신: 높음

  - id: RC14
    path: "shared/settings/repo_defaults.py"
    anchor: "read_repo_file · DIR_KEYS · TEXT_KEYS · COUNT_KEYS"
    line: 32
    claim: "read_repo_file(546행)은 부르는 곳이 없다. DIR_KEYS · TEXT_KEYS · COUNT_KEYS(32–34행)는 테스트만 읽고 모듈 안에서도 안 쓴다. 실제 폴더 키 목록은 _FOLDER_KEYS(넷)인데 DIR_KEYS 는 둘이라 뜻도 갈라졌다. shared/settings/legacy_names.py 55행 head_keys() 도 테스트만 쓴다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins · shared · tools 이름 찾기 — plugins/spec-distill/tests/test_roadmap_ontology.py 22 · 63 · 64행, test_model_routing_docs.py 180행, test_legacy_names.py 62행뿐. plugins/quality-gates/scripts/gen_files.py 의 COUNT_KEYS 는 다른 상수다"
    fix: "read_repo_file 은 지운다. 세 상수와 head_keys 는 테스트를 KEYS · ROADMAP_LAYER_KEYS 로 옮긴 뒤 지운다"
    size: 작음
    held_by: "없음(#495 · #507 이 repo_defaults.py 를 바꾼다 — 충돌 주의)"
    확신: 높음

  - id: RC15
    path: "shared/settings/repo_defaults.py"
    anchor: "if mode != \"100644\":"
    line: 532
    claim: "실행 비트가 붙은 .devbrew.md(100755)를 「일반 파일이 아니다 … 링크가 아닌 일반 파일로 커밋한다」 로 거절한다. 원인이 실행 비트라는 말이 없다. 같은 묶음의 로드맵 읽기는 100755 를 일반 파일로 받는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "shared/settings/roadmap_model.py#blob_reader 197행 mode in (\"100644\", \"100755\") · plugins/spec-distill/README.md 342행은 링크와 LFS 포인터만 거절한다고 적는다"
    fix: "100755 도 받거나, 오류 글에 실행 비트를 적는다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC16
    path: "shared/python/devbrew-python.sh"
    anchor: "DEVBREW_PYTHON_IGNORED — 지금 읽는 훅은 없다"
    line: 59
    claim: "$DEVBREW_PYTHON 을 무시한 사실을 환경 변수로만 내보내는데 그것을 읽는 코드가 없다. 다른 Python 이 잡혀 훅이 돌면 사용자는 자기 지정이 무시된 것을 알 수 없다(Python 이 하나도 없을 때의 안내에는 사유가 실린다)."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "plugins · shared · tools · docs 이름 찾기 — 정본 · project-init 사본 · shared/tests/test_python_floor.sh 224행 · CHANGELOG 뿐"
    fix: "변수를 지우거나, project-init 훅이 읽어 한 줄로 알린다(어느 쪽인지는 정할 일)"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC17
    path: "shared/deps/check_deps.py"
    anchor: "`--plugin-root` 는 받되 쓰지 않는다(진입 skill 의 명령 줄이 그대로 넘긴다)"
    line: 9
    claim: "필수 인자(required=True)인데 값을 쓰지 않는다. 진입 skill 열 곳이 뜻 없는 인자를 넘긴다. 코드가 스스로 밝힌 상태다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "check_deps.py 47행 · 호출: project-init 1곳, quality-gates 2곳(artifact-critique · quality-pipeline), spec-distill 7곳(context-build · epic-conductor · intent-sync · reviewing-brief · roadmap-draft · roadmap-status · spec-review)"
    fix: "인자를 지우고 호출 열 곳과 그 글자를 보는 테스트(test_reviewing_brief_skill.sh 125행 등)를 같이 고친다. 이득이 작아 그대로 둘 수도 있다"
    size: 중간
    held_by: "없음"
    확신: 높음

  - id: RC18
    path: "shared/test-selection/compute-test-scope-candidates.py"
    anchor: "support_dirs"
    line: 288
    claim: "「지원 파일 폴더」 와 테스트 이름 꼴 규칙이 세 곳에 따로 구현돼 있다: 이 함수, diff-test-results.py 158행 support_tests_of, run-test-selection.sh 의 awk. 폴더 README 는 같은 규칙이라고 적는다. 셋을 맞대 보는 테스트는 찾지 못했다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "support_dirs · support_tests_of 이름은 두 파일의 정의와 호출에만 나온다(plugins · shared · tools 의 .py · .sh)"
    fix: "같은 입력을 세 곳에 넣어 결과를 맞대는 테스트 하나를 더하거나 한 곳으로 모은다"
    size: 중간
    held_by: "없음(#504 가 run-test-selection.sh 를 바꾼다)"
    확신: 낮음
unanswered: "심볼릭 링크가 정말 링크인지와 어디를 가리키는지, codex 명령 옵션이 지금 codex 판에서 유효한지는 이 도구로 답하지 못했다."
```

## 맞는 것으로 확인한 것
- **설정 키**: 코드의 `KEYS` 23개가 `plugins/spec-distill/README.md` 308–340행의 표와 맞습니다. 이름 · 기본값 · 로드맵 머리말에서 받는지 · 「스물셋」 이라는 수까지 같습니다. quality-gates README 148–154행의 등급 키와 `codex_profile` 도 같습니다. 옛 키 `interview_dir` 설명도 코드와 맞습니다.
- **codex 모델**: 플러그인 코드에 박힌 codex 모델 이름이 없고 추론 강도도 고정하지 않습니다. 그래서 낡은 모델 이름은 없습니다.
- **배포**: `shared/README.md` 의 entry · deps(세 플러그인), workspace · settings · suite-lock(두 플러그인), python(project-init 물리 사본) 줄은 이름으로 확인한 범위에서 맞습니다.
- **아무도 싣지 않는 파일**: 찾지 못했습니다. `check_invocation_surface.py` 는 플러그인이 싣지 않지만 레포 테스트가 씁니다. 사본 단위로 안 쓰이는 것은 RC8 하나입니다.
- **결함으로 세지 않은 중복**: `_yaml_scalar` 두 벌은 `plugins/spec-distill/tests/test_yaml_scalar_single_definition.py` 가 맞대 봅니다.
- `prompt-preamble.md` 의 「빌더 3종」 은 맞습니다(qg 빌더 둘 + docreview 러너 안 빌더).

## 못 본 것
- 심볼릭 링크의 대상과 모드. 정확한 경로가 열리는지만 봤습니다. `git ls-files -s` 나 `shared/tests/test_copy_of_contract.sh` 를 돌리면 확인됩니다.
- `test_copy_of_contract.sh` 643행 뒤는 필요한 줄만 검색으로 봤습니다.
- codex 옵션 `-c 'tools.web_search=false'` 와 `-c 'web_search="disabled"'` 를 함께 넘기는 것이 지금도 필요한지. 레포 밖 사실이라 확인하지 않았습니다.
- 열린 PR 은 `.claude/survey-2026-12-23/prs/` 의 요약과 파일 목록으로만 대조했고 diff 는 보지 못했습니다.

## 이 구역 한눈에
동작 · 출력이 어긋난 것은 셋입니다: codex 인증 확인이 `CODEX_HOME` 을 안 봄(RC11), 오류 머리의 플러그인 이름이 틀림(RC12), 실행 비트 붙은 설정 파일의 거절 사유가 틀림(RC15).
나머지는 README 의 수(RC1 · RC2)와 없는 줄 · 절을 가리키는 주석(RC3–RC6), 안 쓰는 코드(RC7–RC9 · RC14 · RC16)가 대부분입니다.
`shared/codex/` · `shared/settings/` 를 고치면 두 플러그인 판이 함께 오르므로 RC3–RC9 · RC11 · RC12 · RC14 · RC15 를 한 PR 로 묶으면 판을 한 번만 올립니다.
~~~~

### 조사 16 — repo-researcher · R1 · 묶음 1
~~~~
구역 「tools 와 테스트 규칙」 조사 결과입니다. `path` 는 작업 트리 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 기준 상대경로입니다. Read · Grep · Glob 으로만 확인했고, 테스트나 스크립트는 하나도 실행하지 않았습니다.

```yaml
repo_claims:
  - id: RC1
    path: "docs/removed-tests.md"
    anchor: "표의 「지금 지키는 것」 칸 — 파일째 없는 대상"
    line: 46
    claim: "「지금 지키는 것」 이 이미 지워진 테스트 파일을 가리키는 줄이 있고, 그 줄에 정정이 없다. 자리: 46–52 · 54 · 55행(quality-gates 의 test_intent_critic_wiring.sh · test_intent_return.py · test_intent_critic.py · test_intent_handed.py · test_intent_wide.py), 190행(shared/tests/test_plain_language_block.sh), 221–226행과 282행 일부 · 138행 괄호(spec-distill 의 test_framing_review_contract.sh), 228행(test_seed_edit_screen.sh), 27행(test_kill_switches_v060.sh 의 「같은 케이스」. 나란히 든 test_retired_switches_do_not_spare 는 실재)."
    touches: []
    decides: [OQ1, OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일의 뒤 줄이 삭제를 적는다 — 163–166행(#372) · 362행(#459) · 382행 · 378행(#475) · 216행(#375). docs/testing.md:188 은 새 테스트를 쓰기 전에 이 파일을 먼저 보라고 시킨다"
    fix: "262 · 289 · 323 · 350행의 선례처럼 정정 줄을 더하거나, 해당 칸을 「없음(PR #…)」 으로 고친다"
    size: 중간
    held_by: "없음"             # #506 은 줄을 더할 뿐, #488 은 362행 날짜 순서만
    확신: 높음

  - id: RC2
    path: "docs/removed-tests.md"
    anchor: "표의 「지금 지키는 것」 칸 — 파일은 있으나 단언이 없는 대상"
    line: 227
    claim: "가리킨 테스트 파일은 있으나 적힌 단언이 그 안에 없는 줄이 있다. 자리별 내용은 YAML 아래 「RC2 자리」 표에 있다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "각 테스트 파일을 읽거나 grep 해 0건. 지운 PR 줄은 「RC2 자리」 표에 적음"
    fix: "RC1 과 같은 방식으로 정정한다. 306 · 307행은 지운 기록 자체가 없으니 언제 왜 사라졌는지 먼저 확인한다"
    size: 중간
    held_by: "없음"
    확신: 높음

  - id: RC3
    path: "docs/removed-tests.md"
    anchor: "「언제나 지휘자를 부르는 명령 줄」 · 「없을 때 칸이 지휘자 흐름의 멈춤을 말한다」"
    line: 231
    claim: "231행과 356행이 인용한 단언 이름은 지금 「지휘자」 가 「리더」 로 바뀌어 글자로 찾으면 나오지 않는다. 단언 자체는 살아 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_finish_pr_merge.sh:96#「언제나 리더를 부르는 명령 줄」 · plugins/spec-distill/tests/test_superpowers_presence.sh:134#「리더 흐름의 멈춤을 말한다」"
    fix: "두 인용을 지금 이름으로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC4
    path: "docs/removed-tests.md"
    anchor: "표의 날짜 순서"
    line: 185
    claim: "표의 줄이 날짜 순서대로가 아니다(185행의 11-29 가 11-30 뒤, 281행 뒤, 362 · 375행 언저리)."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "docs/removed-tests.md#같은 표의 앞뒤 줄 날짜"
    fix: "순서를 맞추거나 순서를 약속하지 않는다"
    size: 작음
    held_by: "#488"            # 362행 순서만 다룸
    확신: 중간

  - id: RC5
    path: "docs/testing.md"
    anchor: "「스위트」 를 도는 곳으로 드는 72–78행"
    line: 72
    claim: "스위트를 여러 번 언급하면서 돌리는 명령을 적지 않는다. docs 의 살아 있는 문서(archive · superpowers 제외) 어디에도 run-all 언급이 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: ".devbrew.md:2#test_command — bash tools/suite/run-all.sh"
    fix: "명령 한 줄을 적거나 .devbrew.md 의 test_command 를 가리킨다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC6
    path: "tools/plain-language/token_boundary.py"
    anchor: "「넣기 전 파일은 `--base <rev>` 의 git 내용이다」 · --base help「블록을 넣기 전 커밋」"
    line: 48
    claim: "머리 설명과 도움말이 이미 지워진 쉬운말 규칙 「블록」 을 넣는 일을 전제로 쓰여 있다. 또 기준 커밋에 없던 SKILL.md 가 있으면 `git show` 가 check=True 라 예외로 끝난다(코드로 읽은 것, 실행 안 함)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "docs/removed-tests.md:362#(#459 블록 삭제). 스크립트는 살아 있다 — plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:117–124 가 함수를 import 하고 docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/E1–E6.md 가 그 근사값을 쓴다. main() 을 적은 살아 있는 문서는 tools/plain-language/README.md 뿐이다"
    fix: "설명을 「두 커밋 사이 경계 이동」 으로 고치고, 기준에 없는 파일은 그렇다고 알리고 넘어간다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC7
    path: "tools/plain-language/test_measure_output.py"
    anchor: "SKILL 에서 「question: \"qg …\"」 틀을 읽어 재는 테스트의 `for t in tmpl`"
    line: 169
    claim: "quality-pipeline SKILL 에서 틀을 뽑아 재는 반복문인데 맞는 틀이 0개라 단언이 한 번도 돌지 않는다. 테스트 주석은 0개일 수 있다고 스스로 적고 있다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "plugins/quality-gates/skills/quality-pipeline/SKILL.md:882 — question 줄은 「재비판이 …」 하나. 같은 틀을 전제한 설명이 tools/plain-language/measure_output.py:57–60 에도 있다"
    fix: "이 테스트와 measure_output.py 의 해당 갈래를 함께 걷거나, 지금 있는 글로 재게 한다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC8
    path: "tools/plain-language/README.md"
    anchor: "measure_output.py · measure_questions.py 안내(7–8행)"
    line: 7
    claim: "두 측정 스크립트를 부르는 곳은 이 README 와 각자의 테스트뿐이다. 8행은 2026-11-15 재측정 기준을 그대로 두고 있고, 「(권장)」 집계는 추천 장치 삭제(#391) 뒤 쓸모가 줄었다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins · shared · tools · docs(archive · superpowers 제외) 이름 검색. 같은 폴더의 window_phrases.txt 는 shared/tests/test_window_phrases.sh 가 써서 살아 있고, 엔진은 아직 「전문:」 줄을 낸다(shared/docreview/scripts/docreview_ask.py:58–59)"
    fix: "다시 잴 계획이 없으면 두 스크립트와 테스트를 지우고, 있으면 README 의 기준을 고친다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC9
    path: "tools/adjudication/check_slots.py"
    anchor: "「20 개 agent」 · steelman-builder 슬롯 「다섯」 · brief/seed 계열 넷 · 「quality-gates:doc-recritic(copy-of 사본)」"
    line: 26
    claim: "주석의 수와 이름이 지금과 다르다. agent 는 15개(qg 4 · spec-distill 11), steelman-builder 슬롯은 7개이고, brief · draft 태그를 가진 agent 는 없으며, qg 에는 doc-recritic 이 아니라 code-recritic 이 있다. 자리: 26 · 41 · 45 · 48–54 · 82–83행."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/*/agents/*.md 목록과 plugins/spec-distill/agents/steelman-builder.md#input_slots"
    fix: "수를 지우고 이름을 지금 것으로 고친다(면제 수 3 과 BASELINE 은 맞음)"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC10
    path: "plugins/spec-distill/README.md"
    anchor: "agent 열이 frontmatter 에 받는 입력의"
    line: 83
    claim: "agent 가 「열」 이라 하나 지금 11개다. 면제는 blind-spot-prober.framing 「그 하나」 라 하나 spec-distill:steelman-builder.premises 도 면제에 올라 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "tools/adjudication/check_slots.py#EXEMPT_SLOTS · plugins/spec-distill/agents/ 의 파일 11개"
    fix: "수를 빼고 면제 두 개를 적거나 EXEMPT_SLOTS 만 가리킨다"
    size: 한줄
    held_by: "#506"            # relay-checker 를 지워 수가 10이 됨. 면제 문장은 맡은 곳 없음
    확신: 높음

  - id: RC11
    path: "tools/adjudication/check_wiring.py"
    anchor: "reviewing-spec/SKILL.md · 「아홉 자리」 · TERMINAL_CONSUMERS"
    line: 29
    claim: "옛 skill 경로 reviewing-spec 을 설명에 쓰고(29 · 228 · 235–236 · 537행), docreview_route 면제를 「아홉 자리」(27 · 35 · 357 · 540–546 · 566행)와 「열 자리」(155행)로 다르게 말한다. 실제는 10개다. TERMINAL_CONSUMERS(233행)의 사유는 「이 PR(T6b)」 시점의 말로 남아 지금의 실제 사용처를 담지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/skills/spec-review/SKILL.md 가 지금 이름 · plugins/quality-gates/scripts/synthesize_findings.py:498 이 docreview_route 의 extract_block 을 import"
    fix: "이름을 고치고 자리 수를 빼고 사유를 지금 사용처로 바꾼다(EXEMPT_BASELINE 11 은 맞음)"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC12
    path: "tools/adjudication/check_consumed.py"
    anchor: "「소비자 여섯 · 나머지 넷」"
    line: 12
    claim: "원장 소비자 수 설명이 감사 플러그인 삭제 전 것이다. 지금 원장을 import 하는 것은 synthesize_findings.py · synthesize_artifact_findings.py · docreview_route.py(배포 링크 둘)뿐이고, 설명이 있는 세 파일끼리도 수가 다르다. 자리: check_consumed.py 12–19 · 44–47행, shared/tests/test_adjudication_consumed.sh 18–20 · 32–42행, shared/tests/fixtures/adjudication/run_consumed.py 49 · 61행."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "원장 import 를 grep 한 결과. 삭제는 #403"
    fix: "세 파일에서 수를 빼고 「검사가 찾은 소비자」 로 적는다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC13
    path: "shared/tests/test_adjudication_wiring.sh"
    anchor: "「처분 앵커 17 개 중 .py 6 · human 6 · orchestrator 5(65%)」"
    line: 26
    claim: "주석의 앵커 분포가 지금과 다르다. 지금 skills 의 앵커는 19개이고 .py 9 · orchestrator 10 · human 0 이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/*/skills 의 앵커를 grep 으로 셈(#506 이 epic-conductor SKILL:140 의 하나를 없앨 예정)"
    fix: "수를 빼고 까닭만 남긴다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC14
    path: "tools/adjudication/check_names.py"
    anchor: "_REF_GLOBS 와 docstring 의 commands 갈래"
    line: 4
    claim: "plugins/*/commands/ 는 하나도 없고 shared/entry/check_invocation_surface.py 가 그 층을 금지하는데, 다른 검사들은 계속 그 폴더를 훑고 설명한다. 자리: check_names.py 4 · 20 · 32 · 37 · 51행, check_wiring.py:618, token_boundary.py:51, shared/tests 의 test_dispatch_name_defined.sh:12–18(2행 guards 에 없는 글롭을 설명) · test_dispatch_disposition.sh:34, 84 · test_agent_input_slots.sh:14–16 · test_docreview_copy_set.sh:23 · test_plugin_root_no_cwd_fallback.sh:131 · test_skill_body_no_positional_tokens.sh:13, 29, 76."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "shared/entry/check_invocation_surface.py:288#「commands/ 층은 두지 않는다」"
    fix: "금지하는 검사 하나만 남기고 나머지의 글롭과 설명을 걷는다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC15
    path: "tools/suite/run-all.sh"
    anchor: "for f in $(git ls-files 'plugins/*/tests/*.test.mjs')"
    line: 265
    claim: "node 테스트 갈래(3 · 125 · 143–145 · 165 · 180 · 265–272행)가 돌릴 파일이 없다. 레포에 .mjs · .js 가 0개라 이 갈래는 tools/suite/test_suite_{leftovers,only_failed,timing}.py 의 가짜 레포에서만 돈다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "Glob **/*.mjs · **/*.js 0건"
    fix: "node 갈래와 그 테스트 케이스를 걷거나, 앞으로 쓸 것이면 그대로 둔다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC16
    path: "tools/suite/run-all.sh"
    anchor: "find shared/tests plugins/*/tests … · [ -s \"$LIST\" ] && exit 1 || exit 0"
    line: 243
    claim: "찾은 테스트 수를 남기지 않고 종료 코드는 실패 줄이 있는지로만 정한다. 그래서 테스트를 하나도 찾지 못해도 0 으로 끝난다(코드로 읽은 것)."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "tools/suite/run-all.sh:282#종료 코드"
    fix: "찾은 수를 알리고 0개면 실패로 끝낸다"
    size: 작음
    held_by: "#265"            # 항목 6
    확신: 높음

  - id: RC17
    path: "tools/suite/suite_peers.py"
    anchor: "--list · --wait · --interval · 인자 없는 호출"
    line: 109
    claim: "run-all.sh 가 부르는 것은 --stamp 뿐이고, 그것도 SUITE_TIMING_FILE 을 켰을 때만이다. 나머지 호출 꼴은 tools/suite/test_suite_timing.py 만 부르고, SUITE_TIMING_FILE 을 켜라는 살아 있는 문서도 없다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "tools/suite/run-all.sh:92#--stamp"
    fix: "#321 에서 손으로 쓸 계획인지 확인한 뒤, 아니면 --stamp 만 남긴다"
    size: 작음
    held_by: "#321"            # 27행이 「다른 스위트 수는 suite_peers.py 로 센다」 고 언급
    확신: 중간

unanswered: "removed-tests.md 306 · 307행의 pre_write_stop_action · pre_write_stop_resume 단언이 언제 왜 사라졌는지는 문서에서 찾지 못했다(git 이력은 보지 못함)."
```

**RC2 자리** (`docs/removed-tests.md` 행 기준)

| 행 | 가리킨 단언 | 지금 | 지운 기록 |
|---|---|---|---|
| 227 | `test_ledger_wiring.sh` 「drop 검사」 · `final_drops_rc=2` | 0건 | 395행 #475 |
| 305 | `test_framing_raw_source.sh` `overlap_same_question` | 0건 | 410행 #475 |
| 306 · 307 | `pre_write_stop_action` · `pre_write_stop_resume` | 테스트 전체에서 0건 | **없음** |
| 38 | `test_readme_sync.sh` 키워드 열둘 루프 | 끄기 변수 이름 둘만 봄 | 204행 #375 |
| 58 | `test_plain_readme.sh` 행 10 · 26 단언 | 없음 | 172행 #372 |
| 41 | README `DISABLE_DIFFERENTIAL_TEST=1.*e2e 부팅` | SKILL 색인 단언만 남음 | 189행 #362 |
| 217 | `test_pm_interview_entry.sh` 「남긴 AC31 두 단언」 | 옛 폴더 부재 하나만 남고 `next_phase` 단언 없음 | 390행 #475 |
| 192 | `test_entry_preflight.sh` 가 지침이 실리는지 본다 | 그 케이스 없음 | 365행 #459 |
| 285 | `test_window_phrases.sh` 가 계속 문다 | 그 짝 없음 | 363행 #459 |
| 141 | Q3 의도 싱크 단언 | 없음 | 398행 #475 |
| 191 | intent-sync Z 루프 | `z_shapes` 루프 하나만 남음 | 393행 #475 |
| 32 | T15 컴포넌트 이름 단언 | 없음 | 196행 #375 |

**결함 아님으로 확인한 것**
- **tools 를 부르는 곳**
  - `run-all.sh` · `run_unittest_dir.py`: `.devbrew.md` 의 `test_command`, spec-distill 의 `merge_check.py` 와 그 테스트가 쓴다.
  - `tools/adjudication` 스크립트 다섯: `shared/tests` 의 테스트와 `test_slot_files.sh` 가 부른다.
- **docs/testing.md**
  - 본으로 든 `test_ledger_wiring.sh` · `shared/tests/test_charter_citations.sh` 와 `docs/testing.NOTICE.txt` 가 있다.
  - `run_evals.py` 설명(요약 줄 · 종료 코드 · 사본)과 `.gitignore` 의 evals 결과 줄이 맞다.
- **evals**
  - 케이스는 `plugins/spec-distill/tests/evals/` 의 `roadmap-status-arg-accept` · `roadmap-status-arg-reject` 둘이다.
  - 둘 다 실재하는 `skills/roadmap-status/SKILL.md` 「### 2. 지도 내기」 를 가리키고 내용도 맞다. agent 를 가리키는 케이스는 없다.
- **docs/removed-tests.md**: RC1–RC3 에 적지 않은 줄은 가리킨 파일과 단언 이름이 있었다. 뜻까지 맞춰 보지 못한 줄은 아래에 적었다.

## 못 본 것
- **실행으로 확인한 것이 없음**: RC6 의 예외와 RC16 의 종료 코드는 코드로 읽은 것이다.
- **수는 grep 결과**: RC12 · RC13 의 수는 grep 으로 셌고, Grep 은 심볼릭 링크를 건너뛴다.
- **이름만 확인한 removed-tests 단언**: 다음은 뜻까지 맞는지 보지 못했다.
  - `test_brief_agents.sh` L
  - `test_codex_dispatch_invariant` 1 · 2
  - `test_copy_of_contract` (b)
  - `test_reviewing_brief_residue` Q 절
  - `test_agent_frontmatter_keys` L0 · L2 · L3
- **evals 의 Bash**: 케이스의 `allowed_tools` 에 Bash 가 없는데 채점기는 Bash 호출을 센다. 평가 도구가 이를 어떻게 세는지 확인하지 못했다.
- **docs/testing.md:95**: 「실행 비트 있는 .sh 를 차등 테스트가 잡는다」 는 확인하지 못했다.

## 이 구역 한눈에
- 가장 큰 것은 `docs/removed-tests.md` 다. `docs/testing.md` 가 먼저 보라고 시키는데, 「지금 지키는 것」 이 없는 파일(RC1)과 없는 단언(RC2)을 가리키는 줄이 많다.
- `tools/adjudication` 은 모두 쓰이지만 주석의 수와 이름이 옛것이고, 죽은 갈래는 commands 글롭 · node 테스트 · 쉬운말 측정 스크립트다.
- evals 와 `docs/testing.md` 의 규칙은 거의 맞고, 스위트가 테스트를 0개 찾아도 통과하는 문제는 이미 #265 에 있다.
~~~~

### 조사 17 — repo-researcher · R1 · 묶음 1
~~~~
구역 「quality-gates 테스트 앞 절반」 조사 결과다. 테스트는 한 번도 돌리지 않았다(셸 없음). 전부 읽기와 검색으로 확인했다.
워크트리 루트: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup (`path` 는 여기서부터의 상대경로)

```yaml
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/tests/test_plain_readme.sh"
    anchor: "sed -n '2s/^# guards: //p' \"$0\" | tr ' ' '\\n'"
    line: 10
    claim: "`--emit-scanned` 가 읽은 경로가 아니라 자기 `# guards:` 선언을 그대로 되뱉는다. 그래서 선언과 실제를 견주는 락이 이 파일에는 늘 통과한다. 실제로 선언은 README.md 하나인데 본문은 `scripts/review-diff.sh` 의 출력 칸 수(17)와 머리 주석도 잰다 — review-diff.sh 만 바뀌면 `# guards:` 로는 이 테스트가 뽑히지 않는다. 같은 꼴이 test_plain_field_path.sh:10 · test_plain_qg_templates.sh:11 · test_plain_synth_output.sh:12 · test_synthesize_ask_line.sh:14(구역 밖)에도 있다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh:11-12 「선언에서 파일 목록을 도출하면 … 선언의 자기 반복이다」 · test_plain_readme.sh:19-21 이 review-diff.sh 를 읽는다"
    fix: "test_plain_readme.sh 의 선언에 scripts/review-diff.sh 를 더하고, 다섯 파일의 --emit-scanned 가 본문의 경로 변수에서 목록을 내게 한다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC2
    path: "plugins/quality-gates/tests/test_no_secret_prompts.py"
    anchor: "TARGETS = [ ROOT / \"skills/quality-pipeline/SKILL.md\", ] + _REFERENCE_DOCS + _PLUGIN_REFERENCE_DOCS"
    line: 34
    claim: "docstring 은 「SKILL.md and other persona/agent files」 를 훑는다고 하지만 `agents/*.md` 와 `skills/artifact-critique/SKILL.md` 는 대상에 없다. 패턴도 영어 동사(ask|prompt|input|enter|provide|paste|type)만 잡는데 skill 글은 대부분 한국어라, 「API_KEY 를 입력받는다」 같은 지시는 지나간다. 패턴이 무언가를 잡는다는 양성 대조가 없고, 없는 파일은 `continue` 로 조용히 넘긴다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "같은 파일 :3 docstring, :44-47 LEAK_PATTERN, :66-67 · plugins/quality-gates/skills/artifact-critique/SKILL.md 와 agents/ 4개 실재 · docs/testing.md(부재 검사에는 양의 짝)"
    fix: "대상에 agents/*.md 와 skills/*/SKILL.md 를 도출해 넣고, 한국어 꼴과 심은 문장을 잡는 양성 대조를 더한다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC3
    path: "plugins/quality-gates/tests/e2e-scenarios.md"
    anchor: "# Quality-Gates v1.5.0 — E2E Verification Scenarios"
    line: 1
    claim: "손 검증 시나리오 문서가 대부분 없는 동작을 기대값으로 적는다. A/A2 의 `outcome: trivia-skipped` · `trivia_kind`, A3 의 「Gate 1 · Quick depth」, E 의 `NEEDS_RESTART` · `gate2_user_choice`, F 의 고치기 반복, H 의 `model: sonnet` 이 그렇다. 「23 tests pass」 와 「Static Wiring Checks」 블록(없는 agent 파일 다섯을 열고 판 2.2.x 를 기대)은 그대로 돌리면 죽는다. 머리의 역사 표시는 B–F · I 의 scout 서술만 덮는다. 지금도 맞아 보이는 것은 J · V1 · V2 의 1번 · V5 · T-1 정도다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/quality-gates/agents/ 는 4개(artifact-adversarial · artifact-critic · code-recritic · security-reviewer) · SKILL.md 「V9 한 실행은 한 번 지나고 저장소의 코드를 고치지 않는다」 · 읽는 테스트 · 스크립트 없음(baseline_capture_README.md · CHANGELOG · docs/removed-tests.md 만 언급)"
    fix: "지금도 맞는 시나리오만 남기거나 파일째 지운다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC4
    path: "plugins/quality-gates/tests/e2e-scenarios.md"
    anchor: "Automated E2E test harness — would require a Claude Code subprocess invocation pattern that the current toolchain does not standardize"
    line: 194
    claim: "자동 end-to-end 도구가 없다고 하지만 레포에 플러그인 eval 실행기가 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "tools/plugin-evals/run_evals.py 실재"
    fix: "RC3 과 함께 지우거나 tools/plugin-evals 를 가리킨다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC5
    path: "plugins/quality-gates/tests/fixtures/baseline_capture_README.md"
    anchor: "No unattended `/qg` harness exists."
    line: 17
    claim: "끝내 만들지 않은 기준 fixture 의 미룸 메모다. 가리키는 fixture 도 읽는 테스트도 없고, 없는 `/qg` · scout · `phase1_agents` 로 절차를 적는다. e2e-scenarios.md 에서 따왔다는 인용문도 지금 원문과 다르다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "이름 검색에서 CHANGELOG 항목 하나만 나온다 · 지금 진입점은 /quality-gates:quality-pipeline · e2e-scenarios.md:8 은 「Live `/quality-gates:quality-pipeline` runs require …」"
    fix: "파일을 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC6
    path: "plugins/quality-gates/tests/fixtures/security-reviewer/"
    anchor: "clean/diff.patch · sql-concat/diff.patch"
    line: 0
    claim: "두 diff.patch 는 읽는 곳이 없다. 옆의 `expected/sql-concat.schema.yaml` 은 test_security_reviewer_behavior.py 가 열지만, 그 파일에 confidence 키가 없는지만 본다 — 어떤 리뷰 출력과도 견주지 않아 고정 파일이 자기를 검사하는 셈이다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "test_security_reviewer_behavior.py:13 FIXTURE · :29-30 · diff.patch 이름 검색 결과는 docs/superpowers 의 옛 기록 하나뿐"
    fix: "patch 둘을 지운다. schema.yaml 과 그 케이스도 함께 지울지 본다(persona 쪽 케이스 :20 은 남긴다)"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC7
    path: "plugins/quality-gates/tests/mocks/mock-codex-hang.sh"
    anchor: "mock-codex-hang.sh"
    line: 0
    claim: "어디에서도 부르지 않는다. `mock-codex-auth-stderr.sh` · `mock-codex-bad-json.sh` · `mock-codex-exit1.sh` 도 mock 으로 쓰는 테스트가 없고, test_codex_copies_agree.sh 가 spec-distill 의 같은 파일과 글자를 견줄 때만 걸린다. 그 테스트의 묶음 수 하한(5)이 이 셋을 세므로, 쓰지 않는 사본 둘을 서로 맞추려고 남아 있다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "이름 검색(docs/superpowers · docs/archive 제외)에서 CHANGELOG 와 test_codex_copies_agree.sh 만 나온다 · 같은 실패 모양은 test_findings_parser.sh 의 Fixture 3 · 5 · 5b 가 직접 만든다 · 구역 밖의 spec-distill/tests/mocks/mock-codex-valid-json.sh 도 부르는 곳이 없다"
    fix: "hang 을 지운다. 나머지 셋은 두 플러그인에서 함께 지우고 copies_agree 의 하한을 낮춘다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC8
    path: "plugins/quality-gates/tests/test_codex_result_banner.sh"
    anchor: "이 두 서브섹션('Codex skip 안내' / 'codex 결과 판정')은 헤딩이 아니라 '## Review gate' 번호목록 항목(3번) 안에"
    line: 28
    claim: "머리와 창 추출기 주석이 `## Review gate` 번호 목록 · `**Tier C` · `**Step 4.5` 를 지금 SKILL 의 구조로 설명하지만 셋 다 없다. 창의 둘째 종료 후보(`^   \\*\\*`)를 둔 이유도 그 구조에서 왔다. 재는 절 `#### codex 결과 판정` 은 남아 있어 단언 넷은 유효하다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "skills/quality-pipeline/SKILL.md:600 `#### Codex skip 안내` · :643 `#### codex 결과 판정` 은 #### 제목 · 같은 파일에 Review gate · Tier A/B/C 0건 · test_one_pipeline_surface.sh:55 가 그 부재를 잠근다"
    fix: "주석을 지금 구조(#### 제목)로 고치고, 둘째 종료 후보가 필요한지 본다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC9
    path: "plugins/quality-gates/tests/test_codex_dispatch_invariant.sh"
    anchor: "AC2 — codex is a Tier B availability-floor"
    line: 2
    claim: "SKILL 에서 사라진 말 「Tier B」 로 불변식을 부른다. scripts/run_codex_reviewer.sh:9 의 「Tier B」 주석과 harness/test_skill_orchestration_behavior.sh:315 의 「the Review gate」 도 같은 잔재다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "skills/ 전체에 Tier A/B/C · Review gate 0건"
    fix: "「다른 전제 각도(codex)」 로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC10
    path: "plugins/quality-gates/tests/test_gate_era_prose_absent.sh"
    anchor: "소문자 `hard-review gate`(SKILL 의 제거 이력 한 줄)는 다른 말이다"
    line: 8
    claim: "대소문자를 가르는 이유로 든 SKILL 의 `hard-review gate` 줄이 이제 없다. test_one_pipeline_surface.sh:48-50 도 같은 줄(과 CLAUDE.md 의 합의 게이트)을 정규식 경계의 이유로 든다. 두 파일은 SKILL 에 Review gate · Runtime gate 가 없는지도 겹쳐 잰다. :47 의 「critiquing SKILL」 은 옛 이름이다(지금은 artifact-critique)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates 에서 hard-review gate 는 이 두 테스트 주석에만 있다(CHANGELOG 제외) · CLAUDE.md 에 합의 게이트 서술 없음"
    fix: "주석의 이유를 지우고 두 파일의 겹친 토큰을 한쪽으로 모은다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC11
    path: "plugins/quality-gates/tests/test_law2_prose.sh"
    anchor: "(quality-gates/README.md:30). 그 산문이 있는 한 다음 저자가 같은 버그를 재도입한다."
    line: 6
    claim: "머리와 주석의 근거가 낡았다. README:30 의 그 산문은 없고, 「CLAUDE.md의 denylist 단독 금지 같은 정당한 언급」(:75)도 지금 CLAUDE.md 에 없다. 「범위 밖」 으로 든 docs/handoff/ 는 폴더가 없고, 예로 든 runtime-gate.md 도 없다. AC1(:86)은 CLAUDE.md 가 agent 격리를 kebab 키로 적지 않는지 재는데, 지금 CLAUDE.md 는 agent 도구를 아예 말하지 않아 늘 통과한다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "CLAUDE.md · docs/plugin-authoring.md 에 allowedTools · disallowedTools · disallowed-tools 0건 · docs/handoff 폴더 없음 · tools: allowlist 서술은 docs/plugin-authoring.md:17 · :33(AC2 의 양의 짝은 유효)"
    fix: "AC1 을 걷거나 plugin-authoring.md 로 옮기고 머리 주석의 근거를 고친다"
    size: 작음
    held_by: "#430 (tools: 목록을 풀면 이 락도 고치거나 지운다고 적음)"
    확신: 높음

  - id: RC12
    path: "plugins/quality-gates/tests/test_governance_no_capability_caps.sh"
    anchor: "assert_not_contains \"$(cat \"$CLAUDE_MD\")\" '모든 훅에 kill switch'"
    line: 163
    claim: "이름과 머리는 「능력 상한 부재」 인데 본문은 레포 문서 전반의 문구 락 묶음이다(가이드 트리 주석, shared/README 링크 수, 커밋 규칙, intent-sync 문장, 판 올림 규칙). CLAUDE.md 쪽 부재 단언(지출 승인 게이트 · 이름 붙인 예외 · skill 먼저 로드 · kill switch 글머리)은 그 주제 자체가 CLAUDE.md 에서 빠져 사실상 늘 통과한다. 머리가 범위 밖으로 든 docs/handoff/** 도 없다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "CLAUDE.md 는 원칙 한 항목 · Git Workflow · 플러그인 · 글 네 절뿐 · docs/handoff 폴더 없음"
    fix: "CLAUDE.md 의 옛 문구 부재 단언을 걷고, 나머지는 재는 문서 이름으로 파일을 나누거나 이름을 바꾼다"
    size: 중간
    held_by: "#266 (이 파일의 남은 단언을 다룬다 — 이슈가 적은 경로는 shared/tests 다)"
    확신: 중간

  - id: RC13
    path: "plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh"
    anchor: "run_codex_reviewer.sh/run_artifact_codex_reviewer.sh는 `${CLAUDE_PLUGIN_ROOT}`를 가드 없이 참조하므로"
    line: 257
    claim: "「트리거는 러너마다 다르다」 설명이 같은 파일의 다른 자리와 어긋난다. 두 러너는 이제 `:-` 대체값을 갖고(:383 이 그것을 단언), 중단 트리거는 셋 다 SIGTERM(run_until_aborted)이다. docreview 러너를 빈 추출기로 바꿔치기한다는 설명도 실제 C 절과 다르다. :301 · :341 의 「D·E 는 다른 트리거를 쓴다」 도 D · E 가 없어 틀렸다(:354 「D) (없음)」)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 :121-124(트리거를 SIGTERM 으로 바꾼 이유) · :338 · :348 run_until_aborted · :383"
    fix: "255-264 를 「셋 다 SIGTERM」 으로 줄이고 301 · 341 의 괄호를 지운다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC14
    path: "plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh"
    anchor: "no \"FALLBACK: 대입 라인에 fallback 이 없다 (`set -u` 에서 즉사)\""
    line: 385
    claim: "큰따옴표 안의 백틱이 명령 치환으로 돌아, 실패할 때 메시지의 `set -u` 글자가 사라진다(하위 셸에서 돌아 테스트 자체에는 영향이 없다). test_artifact_codex_reviewer.sh:181 도 같다. 두 파일의 `\"\"$tmp/fbbin\"\"` 꼴(:368 이하 · :164 이하)은 따옴표가 엇갈려 $tmp 가 따옴표 밖에 놓인다 — TMPDIR 에 공백이 있으면 깨진다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "test_artifact_codex_reviewer.sh:164-181 같은 블록"
    fix: "백틱을 이스케이프하고 \"$tmp/fbbin\" 으로 고친다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC15
    path: "plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh"
    anchor: "백스톱도 없었다: `test_sandbox_enforced.sh`는 이제 존재하지 않는 `agents/codex-reviewer.md`를 겨냥하고"
    line: 110
    claim: "두 테스트가 백스톱이 못 된다는 설명이 낡았다. test_sandbox_enforced.sh 는 mock codex 의 실제 인자를 관측하고, test_codex_reviewer_frontmatter.sh 는 샌드박스 글자를 더 재지 않는다. :108 의 「위 61행」 도 밀린 줄번호다(지금 약 91행)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "test_sandbox_enforced.sh:4(옛 판정이 영구 RED 였다고 과거로 적음) · :17 codex_observation.sh 사용 · test_codex_reviewer_frontmatter.sh:11-16"
    fix: "110-112 의 문장을 지우고 줄번호 대신 이름으로 가리킨다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC16
    path: "plugins/quality-gates/tests/test_codex_reviewer_frontmatter.sh"
    anchor: "PASS T3-3: codex-reviewer migrated from agent to script; sandbox + kill switch preserved"
    line: 19
    claim: "이름은 frontmatter 인데 그 agent 는 없어졌다. 머리(:3-4)와 PASS 줄은 read-only 샌드박스를 지킨다고 말하지만 본문은 이제 재지 않는다. 남은 것은 없앤 agent 파일의 부재, 러너의 실행 비트, SKILL 어딘가의 kill switch 글자뿐이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "같은 파일 :11-16 이 샌드박스 판정을 test_sandbox_enforced.sh · test_codex_invocation_contract.sh 로 넘겼다고 적는다"
    fix: "PASS 줄과 머리에서 sandbox 를 빼거나, 실행 비트 확인만 다른 러너 테스트로 옮기고 파일을 지운다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC17
    path: "plugins/quality-gates/tests/harness/test_skill_orchestration_behavior.sh"
    anchor: "for pat in 'effective_diff_scope' 'DEVBREW_QUALITY_GATES_DISABLE_SCOPE_REDIRECT' 'scope_signal'; do"
    line: 364
    claim: "오래전에 걷은 표면의 이름 여덟(:353 셋 · :364 셋 · :400 · :433)이 SKILL 에 없는지만 재는 단언이 양의 짝 없이 남아 있다. :437 의 실패 글 「verifier 가 Write 보유」 는 없는 agent 를 현재형으로 말한다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "이 이름들은 plugins/quality-gates 에서 이 테스트와 README:18 한 줄에만 걸린다(CHANGELOG 제외) · agents/ 에 verifier 없음 · docs/testing.md 의 양의 짝 기준"
    fix: "되살아날 길이 없는 부재 단언을 지우고 docs/removed-tests.md 에 적는다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC18
    path: "plugins/quality-gates/tests/test_codex_backward_compat.sh"
    anchor: "실패 원장(codex-blessed-red.txt)의 소비자"
    line: 2
    claim: "원장이 0건이라 셋째 확인은 아무 테스트도 다시 돌리지 않고, 넷째 확인은 이 장치 자신을 가짜 원장으로 시험한다. 장치 전체(약 180줄)가 빈 목록을 위해 돈다. 파일 이름 「backward_compat」 은 하는 일과 맞지 않고, 확인 번호가 3 · 4 부터 시작한다. :29 가 예로 든 test_security_reviewer_kill_switch.sh 는 없다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "plugins/quality-gates/tests/codex-blessed-red.txt 등재 줄 0건 · 이름 검색에서 test_security_reviewer_kill_switch.sh 파일 없음"
    fix: "원장과 이 테스트를 함께 걷거나, 남기면 이름과 예시를 고친다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC19
    path: "plugins/quality-gates/tests/lib/codex_observation.sh"
    anchor: "OBS_REPO=\"${OBS_REPO:-$(cd \"$(dirname \"${BASH_SOURCE[0]}\")/../../..\" && pwd)}\""
    line: 13
    claim: "기본값이 레포 루트가 아니라 plugins/ 로 풀린다(tests/lib 에서는 `..` 가 넷 필요하다). 지금은 쓰는 다섯 곳이 모두 OBS_REPO 를 먼저 넣어 드러나지 않는다. 주석 「호출자(4개 소비자)」(:54)는 지금 다섯이고, spike 가 fixture 를 쓴다는 「:73-76」(:164)도 밀린 줄번호다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "소비자: test_codex_gate_observation · test_codex_invocation_contract · test_codex_runner_degrade_contract · test_sandbox_enforced · spec-distill/tests/test_web_kill_switch.sh(:66 주석이 이 사실을 적음) · spike/test_codex_json_extraction.sh 의 쓰기는 약 184행"
    fix: "`..` 하나를 더하고 개수와 줄번호를 이름으로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC20
    path: "plugins/quality-gates/tests/lib/reconstruct-skill.sh"
    anchor: "quality-pipeline/SKILL.md 가 **또** 쪼개지면(아직 906줄이다)"
    line: 95
    claim: "주석의 실측값이 낡았다. SKILL.md 는 1,600줄이 넘고, 예로 든 `state-file-format.md#history` 링크는 없으며, 「실측 4곳」(:107)인 Read references 줄은 지금 스무 곳 안팎이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "skills/quality-pipeline/SKILL.md 의 V1–V9 표가 1652-1660행에 있다 · `#history` 는 이 주석에만 있다"
    fix: "숫자와 예시를 빼고 규칙만 남긴다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC21
    path: "plugins/quality-gates/tests/test_a20_tool_agnostic_scope.py"
    anchor: "CORPUS_DIRS = (\"skills\", \"commands\", \"agents\", \"hooks\", \"scripts\")"
    line: 298
    claim: "`commands` 와 `hooks` 는 quality-gates 에 없는 폴더라 아무것도 보지 않는다. 반대로 모델이 읽는 플러그인 레벨 `references/` 는 빠져 있어, 거기에 은퇴한 산출물 이름이 돌아와도 잡지 못한다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "plugins/quality-gates 의 폴더는 agents · references · scripts · skills · tests · references/ 에 e2e.md · recritic-code-profile.md · review-criteria.md"
    fix: "commands · hooks 를 빼고 references 를 넣는다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC22
    path: "plugins/quality-gates/tests/test_agent_frontmatter_keys.sh"
    anchor: "실 agent 17개는 전부 plain unquoted 라 이 거절로 잃는 것이 없다."
    line: 453
    claim: "agent 수가 낡았다 — 지금 15개다(quality-gates 4 · spec-distill 11). :417, test_agent_tools_lock_mutation.sh:94 · :162 도 17개라 한다. 같은 mutation 파일 :192 의 「실 agent 2개 모두 `[]`」 도 틀렸다 — `tools: []` 인 agent 는 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/*/agents/*.md 15개 모두 tools: 에 Read, Grep, Glob(다섯은 웹 둘 추가)"
    fix: "숫자를 빼고 「실 agent 는 모두」 로 적는다"
    size: 한줄
    held_by: "#430 (tools: 를 풀면 두 파일이 통째로 바뀐다)"
    확신: 높음

  - id: RC23
    path: "plugins/quality-gates/scripts/verdict.py"
    anchor: "`--prior` 는 합성기 출력(`$RV/synth.out`)의 판정을 잇는 옛 호출 길이다 — SKILL 은 더 부르지 않는다."
    line: 11
    claim: "부르는 skill · 스크립트가 없는 CLI 인자를 테스트만 살려 둔다. test_e2e_verdict.sh:93-120 이 이 인자의 오류 갈래를 십여 개 재고, 구역 밖 test_v1_verdict_line.sh:100 도 쓴다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/quality-gates 의 `--prior` 검색: verdict.py 와 테스트뿐이고 skills/ 에 0건 · test_e2e_docs.sh:156 은 SKILL 의 e2e 절에 없는지까지 잰다"
    fix: "인자와 그 갈래, 해당 케이스를 함께 걷는다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC24
    path: "plugins/quality-gates/tests/test_guards_declaration_mapping.sh"
    anchor: "`# guards:` 선언 축 — 변경 파일의 **확장자와 무관하게** 선언 글롭에 걸리면 그 테스트가 후보에 든다."
    line: 3
    claim: "같은 스크립트(compute-test-scope-candidates.sh)의 `# guards:` 고르기를 test_compute_test_scope_candidates.sh 의 케이스들과 나눠 잰다. 글롭이 걸림 · 글롭 밖은 안 걸림 · --emit-guards 출력은 양쪽에 있고, 이쪽에만 있는 것은 확장자 네 가지와 탭 구분 선언이다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "test_compute_test_scope_candidates.sh 의 case_guards_any_glob_matches · case_emit_guards_only_lists_guards · case_guards_glob_is_not_expanded_on_disk"
    fix: "확장자 · 탭 케이스를 큰 파일로 옮기고 이 파일을 지운다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC25
    path: "plugins/quality-gates/tests/test_discover_spec_keys.sh"
    anchor: "test_discover_spec_keys.sh"
    line: 0
    claim: "discover-spec.sh 의 출력 칸을 test_discover_spec.sh 와 겹쳐 잰다. 따로 있는 것은 칸 집합 전체 일치와 `spec_path` 부재뿐이다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "test_discover_spec.sh 가 같은 스크립트의 spec-trailer 출처와 spec 목록을 잰다"
    fix: "칸 집합 단언을 test_discover_spec.sh 로 옮긴다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC26
    path: "plugins/quality-gates/tests/test_artifact_critic_frontmatter.sh"
    anchor: "test_artifact_critic_frontmatter.sh · test_artifact_adversarial_frontmatter.sh"
    line: 0
    claim: "읽기 전용 `tools:` 와 model 키 부재를 레포 전체 락과 겹쳐 잰다. test_artifact_critique_truths.sh 는 adversarial 의 tools 를, harness/test_skill_orchestration_behavior.sh 는 code-recritic 의 tools 를, test_plain_field_path.sh:39-40 은 security-reviewer · code-recritic 의 tools 를 또 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "test_agent_frontmatter_keys.sh · test_agent_model_unpinned_sweep.sh 가 모든 agent 를 훑는다. 반대 사실: test_agent_model_mutation.sh 가 개별 파일을 변이의 짝으로 일부러 쓴다 — 전부 군더더기는 아니다"
    fix: "agent 마다 고유한 단언만 남기고 tools · model 은 전체 락에 맡긴다"
    size: 작음
    held_by: "#430"
    확신: 낮음

  - id: RC27
    path: "plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh"
    anchor: "test_critiquing_artifacts_skill.sh"
    line: 0
    claim: "파일 이름이 옛 skill 이름(critiquing-artifacts)이다. 지금 skill 은 artifact-critique 다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    fix: "test_artifact_critique_skill.sh 로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC28
    path: "plugins/quality-gates/tests/test_codex_gate_observation.sh"
    anchor: "label `case` 의 `intent-sync` 갈래"
    line: 272
    claim: "같은 파일 :75-76 이 intent-sync 의 codex 게이트를 걷었다고 적는데 라벨 갈래는 남아 닿지 않는다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "같은 파일 :75-76"
    fix: "갈래를 지운다"
    size: 한줄
    held_by: "#487"
    확신: 높음

  - id: RC29
    path: "plugins/quality-gates/tests/spike/test_codex_json_extraction.sh"
    anchor: "(CLAUDE.md \"Loud logging을 동반한 graceful degradation\")"
    line: 23
    claim: "지금 CLAUDE.md 에 없는 문구를 인용한다. :195 의 「Halt before Task 4.」 는 끝난 계획의 단계 번호라 읽는 사람이 무엇을 멈출지 알 수 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "CLAUDE.md 에 Loud logging · graceful degradation 0건"
    fix: "인용을 지우고 실패 글을 「임계 미달」 로 끝낸다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC30
    path: "plugins/quality-gates/tests/test_precheck_retired.sh"
    anchor: "test_precheck_retired.sh"
    line: 0
    claim: "오래전에 지운 pre-pipeline-check.sh 가 돌아오지 않는지만 지키는 파일이다. 「양의 짝」 이라 부른 단언 하나는 실제로는 부재 단언이다. test_agent_color.sh:3-4 의 머리(「T3-1/2/3 refactor 로 scout 등을 지워도 산다」)도 끝난 일을 이유로 든다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "scripts/ 에 pre-pipeline-check.sh 없음 · setup-qg.sh 의 패턴 가드 양성 대조는 따로 있다"
    fix: "지우고 docs/removed-tests.md 에 적거나 양의 짝 표기를 고친다"
    size: 작음
    held_by: "없음"
    확신: 낮음

  - id: RC31
    path: "plugins/quality-gates/tests/test_agent_color.sh"
    anchor: "cwd 기준 상대 경로"
    line: 0
    claim: "레포 루트로 옮기지 않고 상대 경로를 써서 다른 폴더에서 돌리면 실패한다. test_artifact_adversarial_frontmatter · test_artifact_critic_frontmatter · test_artifact_path_auth · test_classify_artifact_target · test_critiquing_artifacts_skill · test_codex_reviewer_frontmatter 도 같다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "구역의 다른 테스트는 BASH_SOURCE 에서 루트를 구한다(예: test_governance_no_capability_caps.sh:12)"
    fix: "머리에 루트로 cd 하는 한 줄을 넣는다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC32
    path: "plugins/quality-gates/tests/test_agent_model_mutation.sh"
    anchor: "변이 대상 relay-checker.md"
    line: 61
    claim: "변이 대상 agent 파일을 바꾸는 일이 이미 열린 PR 에 있다. 새로 다룰 것은 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: ".claude/survey-2026-12-23/prs/506.md:82"
    fix: "#506 에 맡긴다"
    size: 한줄
    held_by: "#506"
    확신: 높음

  - id: RC33
    path: "plugins/quality-gates/tests/test_codex_prompt_untrusted_clause.sh"
    anchor: "emit · check_one 의 셋째 인자 axis"
    line: 0
    claim: "brief 빌더가 없어진 뒤 늘 빈 값만 받는 `axis` 인자가 남아 있다. test_e2e_docs.sh:73 의 주석도 같은 파일이 없다고 단언하는 옛 「리뷰·테스트부터 다시 · Retry」 걷기를 말한다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "test_codex_prompt_untrusted_clause.sh 의 호출이 모두 셋째 인자로 빈 문자열을 넘긴다"
    fix: "인자와 주석을 지운다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC34
    path: "plugins/spec-distill/tests/test_web_kill_switch.sh"
    anchor: "`codex_observation.sh` 의 `:117-165` · `:182`"
    line: 0
    claim: "(구역 밖) 이 구역의 lib 을 줄번호로 가리키는데 밀렸다. obs_known_candidates 는 209-259행, obs_call_count 는 270행 근처다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/tests/lib/codex_observation.sh"
    fix: "줄번호 대신 함수 이름으로 적는다"
    size: 한줄
    held_by: "없음"
    확신: 중간
unanswered: "테스트를 돌리지 않아 지금 통과하는지, 「늘 통과한다」 고 적은 단언이 변이에서 정말 안 걸리는지는 재지 못했다"
```

## 못 본 것

- 지정된 범위의 테스트 파일은 끝까지 읽었다.
- 심볼릭 링크로 실린 대상(`detect_codex.sh` · `compute-test-scope-candidates.*` 등)은 정본이 `shared/` 에 있는지만 봤고 본문은 훑지 않았다. 링크된 파일은 Grep · Glob 이 건너뛰므로 「부르는 곳 없음」 은 그만큼의 하한이다.
- `e2e-scenarios.md:3` 의 「기본 셋 + 조건부 넷 + code-recritic」 이 지금 SKILL 과 맞는지는 대조하지 않았다.
- `held_by` 는 `.claude/survey-2026-12-23/{prs,issues}` 를 테스트 파일 이름 위주로 검색해 채웠다. 열린 로드맵 에픽이 같은 파일을 잡고 있는지는 보지 않았다.
- 구역에서 본 `# guards:` 글롭은 모두 실제 파일에 맞는다. 문제는 글롭이 아니라 RC1 의 자기 반복이다.

## 이 구역 한눈에

- 재는 대상이 통째로 사라진 테스트는 없다. 낡은 것은 주로 머리 주석 · 줄번호 · 개수, 그리고 걷은 이름의 부재 단언이다.
- 먼저 볼 것: RC1(선언을 되뱉는 --emit-scanned), RC2(한국어 글을 못 보는 비밀값 검사), RC21(references 를 빠뜨린 코퍼스), RC16(재지 않는 샌드박스를 지킨다고 말함).
- 바로 지울 후보: RC5 · RC6 의 patch 둘 · RC7 의 hang mock. 내용을 고르고 지울 것: RC3 · RC18 · RC23.
~~~~

### 조사 18 — repo-researcher · R1 · 묶음 1
~~~~
조사 방법: 파일 읽기와 이름 검색만 했다. 테스트는 하나도 실행하지 않았다. 아래 경로는 모두 레포 상대경로이고, 루트는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이다.

```yaml
repo_claims:
  - id: RC1
    path: "shared/test-selection/resolve-baseline.sh"
    anchor: "Runtime 게이트는 `same_as_head: yes` 를 \"차등 증거 …"
    line: 30
    claim: "주석은 Runtime 게이트가 same_as_head 를 읽어 PASS 를 막는다고 말하지만, 그 값을 읽는 스크립트 · skill 이 없다. test_resolve_baseline.sh 의 case_same_as_head_x_worktree_dirty 는 이 없는 규칙의 입력을 지키고, 스스로 「이 규칙을 읽는 스크립트는 아직 없다」고 적는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "same_as_head 가 나오는 곳은 resolve-baseline.sh 자신, 그 테스트(302–334행), 키 목록 둘(plugins/quality-gates/README.md:87, shared/test-selection/README.md:33), CHANGELOG 뿐이다. 짝인 ahead 는 differential-test.md:77 이 쓴다."
    fix: "주석을 지금 사실로 고치고, 케이스는 지우거나 출력 값 확인만 남긴다. 키 자체를 걷을지는 따로 정한다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "plugins/quality-gates/scripts/qg_nonce.py"
    anchor: "split() · CLI 의 split 갈래 · docstring 의 split 줄"
    line: 195
    claim: "split 하위 명령을 부르는 곳이 테스트뿐이다. test_qg_nonce.py 의 98–193행 · 219–225행은 아무도 쓰지 않는 길을 잰다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "SKILL 은 hex · attach · check · check-reviewer 만 부른다. 묶음 칸은 plugins/quality-gates/scripts/gen_files.py:353-354 가 select_chunks 와 attach_body 를 직접 부른다. select_chunks 는 살아 있고 test_qg_nonce.py:203-216 이 잰다."
    fix: "split() · CLI 갈래 · docstring 줄 · 그 테스트를 지운다. 조각 고르기 확인 가운데 남길 것은 select_chunks 직접 호출로 옮긴다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "plugins/quality-gates/tests/test_qg_false_clean_floor.sh"
    anchor: "floor_verdict()"
    line: 29
    claim: "빈 범위 판정을 테스트 안의 함수로 다시 짜서 그 함수를 잰다. 실제 판정(SKILL Step 4 표와 verdict.py)이 바뀌어도 통과한다. 주석의 「Step 4.5 §5.3」 · 「개수는 모델이 말하는 값」도 지금과 다르다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "SKILL 은 Step 1c 에서 review-diff.sh 의 files: 를 쓰고 floor 행은 Step 4 표에 있다. clean_degraded 의 기대(clean + 안내)는 Step 1c 의 degraded → error-axis 와도 다르다. 실제 floor 행은 test_v_requirements.sh case_v7 과 harness/test_skill_orchestration_behavior.sh 가 잰다. 14행은 레포에 없는 메모리 이름 project_qg_scope_capture 를 든다."
    fix: "지우고 docs/removed-tests.md 에 적거나, 판정을 verdict.py 호출로 바꾼다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/quality-gates/agents/security-reviewer.md"
    anchor: "Phase 1 of the qg review pipeline · security specialist for review pipeline Phase 1"
    line: 3
    claim: "agent 설명과 역할 문장이 「Phase 1」을 이름 붙이지만 지금 파이프라인에는 Phase 번호가 없다(Step 이름을 쓴다). test_gate_era_prose_absent.sh:42-45 가 이 옛 낱말을 줄째 고정한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "quality-pipeline SKILL.md 에 「Phase <번호>」 0건. tests/e2e-scenarios.md:3 은 Phase 1/2 를 제거된 표면으로 적는다."
    fix: "Step 3 리뷰어라는 말로 바꾸고 그 락을 함께 고친다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "plugins/quality-gates/tests/test_synthesize_disposition.sh"
    anchor: "`render()` 는 disposition_lines() 를 «두» 자리에서 부른다: :625 … :680"
    line: 98
    claim: "주석은 지적이 없을 때와 있을 때 두 자리에서 처분 줄을 렌더한다고 말하고, 뒤 케이스들의 이유도 거기에 기댄다. 지금은 호출이 한 자리다. 주석이 이름 붙인 「No high-confidence findings」 글도 스크립트에 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/scripts/synthesize_findings.py:786 의 disposition_lines( 한 건뿐."
    fix: "주석과 단언 이름의 「:625 · :680 분기」 설명을 걷는다. 케이스는 살아 있는 동작을 재므로 남긴다. 분기가 하나가 되어 겹치는지는 다시 본다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC6
    path: "plugins/quality-gates/tests/test_synthesize_recritic.sh"
    anchor: "오케스트레이터는 PR4b 부터 켠다 — 이 락은 그 경로를 미리 잰다"
    line: 8
    claim: "머리 주석은 --emit-verdict 를 아직 켜지 않은 경로라 말하고, 본 보고서만 보는 케이스가 「오늘 오케스트레이터가 부르는 모양」이라 한다. 지금 SKILL 의 합성 펜스는 --emit-verdict 를 켠다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "test_verdict_no_reread.sh:312(Step 3.9)와 test_synthesize_pre_merge.py:176(Step 4)이 두 펜스의 --emit-verdict 를 단언한다. 636행 주석도 같은 옛 말이다. B 와 SYNTH(16–17행)는 같은 경로를 가리키는 변수 둘이다."
    fix: "머리 주석과 636행을 지금 말로 고치고 변수를 하나로 합친다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "plugins/quality-gates/tests/e2e-scenarios.md"
    anchor: "Quality-Gates v1.5.0 — E2E Verification Scenarios"
    line: 1
    claim: "없어진 구조를 설명하는 손 확인 문서다. 머리의 「역사 기록」 표시는 B–F · I 에만 걸려 있어, A · A2 · A3 · H 와 Setup 은 지금 사실처럼 읽힌다. 그대로 따라 하면 다른 결과를 본다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "trivia_kind · trivia-skipped 는 레포에서 이 파일에만 있다(지금은 not-certified (trivia)). Static Wiring Checks 의 명령은 없는 agents/scout.md 등을 연다(agents/ 는 넷뿐). 「23 tests pass」 · 「version 2.2.x」 도 옛 값이다. 이 파일을 읽는 테스트는 없다(test_compute_test_scope_candidates.sh:129 · 213 은 가짜 레포에 같은 이름을 만들 뿐). V1 · V2 · V5 · J · T-1 은 지금 동작에 가깝다."
    fix: "살아 있는 시나리오(V1 · V2 · V5 · J · T-1)만 남기거나 파일째 지운다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "plugins/quality-gates/tests/fixtures/baseline_capture_README.md"
    anchor: "AC7 Baseline — Aspirational (Deferred)"
    line: 1
    claim: "찍지 않은 기준선을 왜 미뤘는지 적은 글이다. 가리키는 곳은 CHANGELOG 의 옛 항목뿐이고, 쓰는 테스트가 없다. scout · phase1_agents · /qg 처럼 없어진 것을 근거로 든다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "이름 검색(plugins · shared · tools · docs, archive · superpowers 제외) 결과 plugins/quality-gates/CHANGELOG.md:6166 한 건."
    fix: "지운다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC9
    path: "plugins/quality-gates/tests/mocks/mock-codex-hang.sh"
    anchor: "mock-codex-{hang,auth-stderr,bad-json,exit1}.sh"
    line: 0
    claim: "가짜 codex 넷을 실제 시험 재료로 쓰는 테스트가 없다. hang 은 어디서도 부르지 않는다. 나머지 셋은 test_codex_copies_agree.sh 가 spec-distill 쪽 사본과 출력이 같은지 견줄 때만 쓰인다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "test_codex_copies_agree.sh:269-306 은 두 폴더의 교집합을 돌고 276행이 그룹 수 5 이상을 요구한다. 지금 교집합은 bin-stubs · safe-v1 · auth-stderr · bad-json · exit1 다섯이다. spec-distill 쪽에만 있는 mock-codex-valid-json.sh 도 이름 검색 0건이다."
    fix: "hang(과 spec-distill 의 valid-json)은 지운다. 셋을 양쪽에서 지우려면 바닥 5 를 2 로 함께 고친다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "plugins/quality-gates/tests/test_security_reviewer_behavior.py"
    anchor: "test_v10_fixture_schema_has_no_confidence · FIXTURE"
    line: 13
    claim: "fixture 파일의 키를 테스트 안의 상수와 견줄 뿐이라 agent 나 스크립트가 바뀌어도 통과한다. docstring 은 이것을 integration fixture 라 부르지만 그 재료로 agent 를 돌리는 테스트가 없다. 같은 폴더의 clean/diff.patch · sql-concat/diff.patch 는 아무 테스트도 쓰지 않는다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "fixtures/security-reviewer 를 여는 코드는 이 파일 13행의 expected/sql-concat.schema.yaml 한 곳뿐이다."
    fix: "그 케이스와 fixtures/security-reviewer/ 를 함께 지운다. 같은 파일의 나머지 케이스는 agent 본문을 재므로 남긴다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC11
    path: "plugins/quality-gates/tests/test_skill_codex_skip_prose.sh"
    anchor: "grep -Eq \"\\[quality-gates\\][^\\n]*${r}|Codex skipped[^\\n]*${r}\""
    line: 31
    claim: "grep -E 의 [^\\n] 은 「줄바꿈이 아님」이 아니라 「역슬래시도 글자 n 도 아님」이다. 사유 앞에 n 이 하나라도 든 안내 문장은 이 부재 검사를 빠져나간다. 이 검사에는 「있을 때 잡힌다」는 짝도 없다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "docs/testing.md 는 부재 검사에 양성 짝을 요구한다. 재는 대상(kill_switch · inside_codex_sandbox 는 조용히 지나감)은 SKILL.md:640-641 에 살아 있다. 검사 경로가 레포 루트 상대라 실행 위치에도 기댄다."
    fix: "`.*` 로 바꾸고, 안내 문장을 심은 사본에서 잡히는지 보는 짝을 더한다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC12
    path: "plugins/quality-gates/tests/test_skill_bash_allowlist_narrow.sh"
    anchor: "run_codex_reviewer.sh 양성 검사 · Bash(*) 부재 검사"
    line: 0
    claim: "frontmatter 의 허용 목록을 잰다고 하지만 SKILL 전체를 뒤진다. 본문 언급만으로 양성 검사가 통과하고, 부재 검사는 글자 그대로의 Bash(*) 만 잡는다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "SKILL.md 에서 `Bash(` 가 든 줄은 frontmatter 16행(entry_preflight) 하나다. run_codex_reviewer.sh 는 본문에만 있다."
    fix: "frontmatter 만 떼어 allowed-tools 를 파싱하고, 넓은 꼴(Bash · Bash(bash:*) 등)이 없는지 잰다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC13
    path: "plugins/quality-gates/tests/test_runner_adapters.sh"
    anchor: "case_adapter_count_claims_match"
    line: 77
    claim: "문서의 어댑터 개수를 실제 수와 견주는 검사가, 모델이 읽는 유일한 자리를 보지 못한다. 검색은 한 줄 단위인데 그 문장은 줄이 갈라져 있다. 실제로 견주는 것은 README 두 줄뿐이다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "skills/quality-pipeline/references/differential-test.md:176-177 「어느 러너 어댑터⏎9종도」. 맞는 줄은 plugins/quality-gates/README.md 39 · 92행이고, README 는 docs/testing.md 가 글자 검사 대상에서 뺀다."
    fix: "줄을 펴서 견주거나, 레퍼런스에서 개수를 빼고 이 검사를 지운다."
    size: 작음
    held_by: "없음(#504 가 이 테스트와 differential-test.md 를 바꾸고 러너를 더한다 — 이 빈틈을 고치는지는 확인 못 함. 합친 뒤 개수가 어긋날 수 있다)"
    확신: 높음
  - id: RC14
    path: "plugins/quality-gates/tests/test_readme_scope_reconcile.sh"
    anchor: "len(phase1) · = 12 · subagent fan-out gate 부재 단언"
    line: 0
    claim: "README 에서 오래전에 사라진 문구가 없는지 재는 부재 단언이다. 양성 짝이 없어 늘 통과한다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "docs/testing.md 는 README 를 글자 검사 대상에서 빼고, 부재 검사에 양성 짝을 요구한다."
    fix: "지우고 docs/removed-tests.md 에 적는다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC15
    path: "plugins/quality-gates/tests/test_setup_qg.sh"
    anchor: "runtime_max_resolutions · project_dir: · gate2_iteration: 부재 단언, Case 3"
    line: 34
    claim: "머리 주석은 v1.32.1 상태 스키마를 잰다고 말하지만 지금 기록 파일은 result.md 다. 오래전에 없어진 키와 환경 변수가 흔적이 없는지 재는 단언이라 대상째 사라져 통과한다. test_removed_plan_arg.sh 의 옛 배너(Plan file: · 계획 파일) 부재 확인도 같은 꼴이다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "RUNTIME_MAX_RESOLUTIONS 는 test_one_pipeline_surface.sh:54 의 금지 낱말 목록이 이미 플러그인 표면 전체에서 지킨다. test_removed_plan_arg.sh 의 배너 확인은 같은 파일의 docs/x.md 부재 확인이 덮는다."
    fix: "그 단언들과 Case 3 을 지우고 머리 주석을 고친다."
    size: 작음
    held_by: "없음(#377 은 같은 파일의 mktemp 뒤 cd 가드만 적는다)"
    확신: 중간
  - id: RC16
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "같은 이유로 판정 펜스 앞에서 남아 있는 차등 사본 … 을 먼저 지운다"
    line: 1322
    claim: "한 실행은 한 번 지나는데 여러 번 돌던 때의 장치와 말이 남았다. 이 지우기 펜스는 P2 가 이미 지운 두 파일을 다시 지운다. test_review_scope_composition.sh:166-195(「N>1 의 빈 diff 반복」 · stale-from-iter-1), test_topic_scope_wiring.sh:175 · 250, test_skill_run_contract.sh:77, test_verdict_no_reread.sh:355 · 359, test_review_diff.sh:509-531(--iter 2 · 3)도 같은 옛 말 또는 옛 상황이다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "SKILL.md:83 의 P2 rm 줄이 differential.yaml · differential-not-counted.md 를 지우고 91행이 그것을 밝힌다. plugins/quality-gates/README.md:240 「한 번만 지난다(되돌아가는 반복 · 상한 없음)」."
    fix: "펜스와 그 테스트를 지우고 나머지는 「앞 실행」으로 고친다. --iter 인자를 걷을지는 따로 정한다(파일 이름 review-i1.* 이 여러 곳에 박혀 있다)."
    size: 중간
    held_by: "없음(#508 이 SKILL.md 를 바꾼다 — 이 자리인지는 확인 못 함)"
    확신: 중간
  - id: RC17
    path: "plugins/quality-gates/tests/test_verdict_vocabulary.sh"
    anchor: "case_reason_enum_is_closed_and_accounted 의 주석"
    line: 51
    claim: "주석이 낡고 레포 밖을 가리킨다. 「11 값」 · 「12번째 값을 추가하고」 · 「88개 단언」은 지금 단언(N:12)과 다르고, 83행은 한 사람 컴퓨터의 작업 폴더 절대 경로를 증거로 든다. 사유 없는 not-certified 확인은 두 케이스가 똑같이 한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 129행 「사유 열거는 정확히 열두 값이다」. 중복: case_not_certified_always_has_reason(139)과 case_render_enforces_values_and_reasonless_guard 의 뒤 절반(333)이 같은 render() 호출이다."
    fix: "주석을 「무엇을 재고 무엇을 못 잰다」 몇 줄로 줄이고 절대 경로를 지운다. 겹친 단언은 하나만 남긴다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC18
    path: "plugins/quality-gates/tests/test_qg_gc.py"
    anchor: "test_worktrees_dir_survives_gc 의 주석"
    line: 123
    claim: "주석은 「수정 전에 빨개져야 한다 … 현재 코드에서 삭제된다」고 하지만 코드는 이미 고쳐졌다. 이름으로 든 _within_grace · _folder_mtime_ns 는 gc_common.py 의 within_grace · folder_mtime_ns 로 옮겨졌다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/gc/gc_common.py 의 within_grace · folder_mtime_ns. 지금은 세션 마커로 지킨다."
    fix: "주석을 지금 보호 방식으로 고친다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC19
    path: "plugins/quality-gates/tests/test_qg_gc.py"
    anchor: "test_lock_contention_silent_exit · test_old_folder_removed"
    line: 94
    claim: "이름만 다른 겹침이 있다. 락 경합 때 조용히 끝나는지를 test_lock_contention_silent_exit 와 test_e_root_dir_lock_held_elsewhere_gc_yields_silently(487)가 둘 다 잰다. 옛 pipeline.md 만 있는 폴더를 걷는지는 test_old_folder_removed · test_real_session_folder_still_collected · test_ac28_legacy_pipeline_marker_still_collected 가 셋 다 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "setup 은 지금 result.md 를 쓴다. pipeline.md 는 옛 마커다."
    fix: "각각 하나만 남긴다. 기본 케이스의 마커는 result.md 로 바꾸고 옛 마커는 한 케이스로 둔다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC20
    path: "plugins/quality-gates/tests/test_skill_drop_notice_consumed.sh"
    anchor: "머리 주석 — SKILL 에 알림을 소비하는 분기가 있어야 한다"
    line: 4
    claim: "머리 주석은 SKILL 에 분기가 있어야 한다고 하고, 같은 파일의 뒤 주석(64-69 · 90-93 · 135-137)은 그 분기를 걷었고 지금은 줄을 보이기만 한다고 한다. b1 · c · d3 · d5 는 같은 불릿을 거듭 잰다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "SKILL.md:865 「본 보고서의 판정 degrade 줄은 그대로 보인다」. 7행의 「No high-confidence findings…」 글은 합성기에 없다. 창의 끝 표지 「## Differential test」 는 SKILL.md:938 에 있어 창은 닫힌다."
    fix: "머리 주석을 고치고 겹친 단언을 하나로 줄인다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC21
    path: "plugins/quality-gates/tests/test_security_reviewer_persona.sh"
    anchor: "^tools: Read, Grep, Glob$ 검사 셋 · M7 줄 전체 락"
    line: 51
    claim: "같은 줄을 세 번(51 · 59 · 138) 재고, 68-75행의 부분 글자 락은 78-83행의 줄 전체 락이 모두 덮는다. 145행의 SKILL 문장 확인은 test_skill_run_contract.sh M3(217행)과 겹친다. 옛 문구(Confidence calibration · cutoff 등) 부재 단언에는 짝이 없다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "같은 파일 60행의 웹 도구 부재 확인도 tools 줄 고정이 이미 뜻한다."
    fix: "줄 전체 락만 남기고 나머지를 지운다(보안 갈래의 글자 락은 docs/testing.md 가 허용한다)."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC22
    path: "plugins/quality-gates/tests/test_verdict_vocabulary.sh"
    anchor: "case_synth_ac4_suggestion_only_is_clean · case_synth_ac5_one_important_is_defect · case_synth_lost_findings_is_not_certified"
    line: 393
    claim: "합성기 테스트끼리 같은 입력 · 같은 기대를 되풀이한다. AC4 · AC5 · 항목 소실은 test_synthesize_findings.sh 73-94행과 같다. 모르는 동사 downgrade 는 이 파일의 case_synth_secondary_degrade_does_not_block, test_synthesize_recritic.sh 의 case_unknown_verdict_value_is_coerced_to_confirm · case_downgrade_is_not_a_verb 셋이 잰다. 재비판 응답 파일이 없는 경우는 test_synthesize_recritic.sh 의 case_dead_recritic_is_not_clean · case_primary_death_keeps_not_clean_marker 와 test_v_requirements.sh 의 case_v4 가 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "test_v_requirements.sh 의 V1(열거 밖 사유 exit 4)도 이 파일 case_unknown_reason_is_fail_closed 와 같다. test_v_requirements.sh 는 자기를 「색인이자 마지막 그물」이라 적어 의도한 되풀이일 수 있다."
    fix: "동작마다 주인 파일을 정해 나머지를 지운다. test_v_requirements.sh 를 둘지는 따로 정한다."
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC23
    path: "plugins/quality-gates/tests/test_seal_no_side_effects.sh"
    anchor: "case_no_index_in_tree 「지금은 늘 참이다」"
    line: 47
    claim: "스스로 늘 참이라고 적은 단언이다. 실제 가드는 같은 파일의 case_authoritative_guard_dies_when_index_reachable 이 잰다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "case_seal_succeeds_when_claude_dir_not_ignored 도 같은 부재 확인을 되풀이한다."
    fix: "case_no_index_in_tree 를 지운다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC24
    path: "plugins/quality-gates/tests/test_qg_worktree_helper.sh"
    anchor: "head_rel()"
    line: 71
    claim: "정의만 있고 부르는 곳이 없는 도우미 함수다. 288행이 쓴 range.txt 도 290행이 곧바로 덮어쓴다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "head_rel 이름 검색(plugins/quality-gates) 결과 정의 한 줄뿐."
    fix: "함수와 288행을 지운다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC25
    path: "plugins/quality-gates/tests/test_synthesize_promoted_findings.sh"
    anchor: "adversarial `new_findings:` promotion … never reads agents/adversarial.md"
    line: 2
    claim: "머리 주석이 없어진 agent(adversarial)와 없어진 입력(new_findings 문서)을 대상으로 적는다. 실제로는 재비판자 code-recritic 의 added 를 잰다. 10c · 13 · 15 는 실행 코드 없이 「대상 소멸」 설명만 남은 자리다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/agents/ 에는 adversarial.md 가 없다. test_synthesize_recritic.sh case_adversarial_flag_is_gone 이 --adversarial 을 모르는 인자로 못박는다."
    fix: "머리 주석을 다시 쓰고 빈 케이스 설명 셋을 지운다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC26
    path: "plugins/quality-gates/tests/test_synthesize_artifact_findings.sh"
    anchor: ":151 의 setdefault · :234(new_findings) · key 분기(:306-322) · :113 · :107"
    line: 357
    claim: "테스트 주석이 스크립트의 줄 번호로 근거를 대는데 번호가 어긋났다. test_synthesize_findings_adjudication.py 의 「synthesize_artifact_findings.py:199 에는 L.hold」 · 「:271-277」도 같다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "scripts/synthesize_artifact_findings.py 의 setdefault 는 196, 판정 없음 hold 는 265, source_failed 는 120, 항목 파손 hold 는 126, main 은 363행이다. scripts/synthesize_findings.py 의 항목 파손 hold 는 270행이다."
    fix: "줄 번호를 함수 이름으로 바꾼다. 다른 테스트 주석의 줄 번호도 같이 훑는다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC27
    path: "plugins/quality-gates/tests/test_recritic_code_profile.sh"
    anchor: "머리 주석 — all four `assert_fixed` anchors in this file · 18/18 GREEN · Gates A–D"
    line: 4
    claim: "70줄 넘는 머리 주석이 수리 이력이고 지금 파일과 어긋난다. assert_fixed 는 열 개가 넘고, E 관문이 더해졌고, assert_not_grep 이라 적은 자리는 assert_not_fixed 를 쓴다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일의 본문."
    fix: "무엇을 재는지 몇 줄로 줄인다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC28
    path: "plugins/quality-gates/tests/test_secret_scan_fp.py"
    anchor: "run · scan_ok · blocked · test_real_value_still_blocks · test_mutation_teeth"
    line: 0
    claim: "test_secret_scan.py 와 도우미 셋이 같고 두 케이스가 겹친다(test_real_value_still_blocks 와 test_github_token_blocks, test_function_and_path_pass 와 test_identifier_and_path_pass). test_mutation_teeth 는 변이가 아니라 value_shaped 를 직접 부르는 확인이다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/quality-gates/tests/test_secret_scan.py"
    fix: "한 파일로 합치고 이름을 바로잡는다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC29
    path: "plugins/quality-gates/tests/test_resolve_baseline.sh"
    anchor: "case_detached · case_no_base · case_total"
    line: 0
    claim: "case_detached 는 case_reasons 의 detached 부분과, case_no_base 는 case_no_fallback 과 같은 것을 잰다. case_total 은 이 파일의 대상이 아니라 compute-test-scope-candidates 의 --total 을 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "같은 파일의 case_reasons · case_no_fallback. --total 이 test_compute_test_scope_candidates.sh 에도 있는지는 확인하지 못했다."
    fix: "겹친 둘을 지우고 case_total 은 제 파일로 옮긴다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC30
    path: "plugins/quality-gates/tests/test_v_requirements.sh"
    anchor: "요구 V1~V12(…)를 번호로 잰다"
    line: 2
    claim: "머리말은 V1 부터 V12 까지 잰다고 하지만 V3 · V8 케이스가 없다. 이 파일을 색인으로 읽으면 두 요구가 빠진 것으로 보인다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "실행 목록(155-160행)에 case_v3 · case_v8 이 없다. V3 · V8 은 test_synthesize_findings.sh:85-94 가 잰다."
    fix: "머리말에 V3 · V8 이 사는 파일을 한 줄로 적는다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC31
    path: "plugins/quality-gates/tests/test_utf8_explicit.py"
    anchor: "실제 production 훅을 non-UTF-8 기본 인코딩 아래 돌린다"
    line: 140
    claim: "훅을 돌린다고 적었지만 돌리는 것은 verdict.py 다. 147-162행의 긴 설명도 훅이 stdin 으로 payload 를 받는 상황을 이유로 든다. json import 는 코드에서 쓰지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 22-25행 「옛 운반체였던 SessionStart 훅이 지워졌다」 와 195-215행의 케이스 하나."
    fix: "docstring 을 verdict.py 기준으로 줄이고, stdin 분리 env 와 그 확인 케이스가 필요한지 다시 본다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC32
    path: "plugins/quality-gates/tests/test_publish_surface_removed.sh"
    anchor: "qg 진입이 파이프라인 skill 을 부른다"
    line: 6
    claim: "작은 옛 말 모음이다. 이 머리말은 없어진 commands 층을 전제하고, test_review_scope_composition.sh:271 은 없는 commands 폴더를 2>/dev/null 로 훑고, test_worktree.sh 머리말은 legacy fallback 때문에 HOME 을 격리한다고 적는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates 에 commands/ 폴더가 없다. scripts/setup-qg.sh 에 HOME · legacy 글자가 0건이다."
    fix: "세 자리의 말과 경로를 걷는다."
    size: 한줄
    held_by: "없음"
    확신: 중간
unanswered: "테스트를 돌리지 않아 「늘 통과한다」는 판정은 코드 읽기에서 나온 것이다. test_review_diff.sh 는 대부분 읽지 못했다."
```

## 못 본 것

- **`plugins/quality-gates/tests/test_review_diff.sh`(2306줄)**: 1-75행 · 505-532행과 케이스 이름 목록만 읽었다. 나머지 케이스의 단언, 케이스끼리의 겹침, 주석은 판정하지 못했다.
- **짝끼리 견주지 못한 겹침 의심**
  - `test_runtime_contract_invariance.sh` 의 워크트리 케이스와 `test_qg_worktree_helper.sh` · `test_differential_trees.sh`
  - `test_worktree.sh` T7 과 `test_codex_reviewer_frontmatter.sh`
- **확인하지 못한 주석**: `test_sandbox_enforced.sh` 머리의 줄 번호 인용과 「6개 후보 / 세 러너」 숫자.
- **열린 PR**: `held_by` 는 바뀐 파일 목록과 이름 검색으로만 정했다. PR diff 는 읽지 않았다.
- **`# guards:` 글롭**: 이 구역에서 선언이 있는 테스트의 글롭은 모두 실제 파일에 맞는다. `test_guards_coverage_bidirectional.sh` 를 돌려 확인하지는 않았다.

## 이 구역 한눈에

- 대상이 통째로 사라진 테스트 파일은 읽은 범위에 없다. 문제는 낡은 주석, 짝 없는 부재 단언, 합성기 테스트끼리의 겹침에 몰려 있다.
- 먼저 볼 것: 없는 규칙을 말하는 `same_as_head`(RC1), 자기 함수를 재는 false-clean 테스트(RC3), 정규식이 틀린 codex 안내 검사(RC11), 개수 검사의 빈틈(RC13).
- 바로 걷을 수 있는 재료: `qg_nonce.py split`(RC2), `baseline_capture_README.md`(RC8), `mock-codex-hang.sh`(RC9), 보안 리뷰어 fixture 폴더(RC10).
~~~~

### 조사 19 — repo-researcher · R1 · 묶음 1
~~~~
구역 「spec-distill 테스트 1/4」 조사 결과. 읽기만 했고 테스트는 돌리지 않았다(실행 도구 없음).
레포 루트: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup (아래 `path` 는 레포 상대경로). 줄 번호는 보조다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/tests/grammar_vs_markdown_it_check.py"
    anchor: "docs_of_type / RealBriefs.test_real_briefs / SeedGrammar.test_real_seeds"
    line: 349
    claim: "실제 문서로 문법을 교차 확인하는 검사가 `docs/superpowers/interview/*.md` 와 옛 type `interview-brief` · `interview-seed` 만 고른다. 지금 만드는 `context-brief` 문서는 모두 빠지고, `assertGreater(len(docs), 0)` 은 옛 문서로 계속 통과한다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "docs/superpowers/intent/ 에 `type: context-brief` 문서가 10건 이상(2026-11-29 ~ 2026-12-23), 새 seed 는 `intent-seed`"
    fix: "폴더를 interview · intent 둘로, type 을 새 · 옛 글자 둘 다로 넓힌다. seed 쪽(SeedGrammar)은 #487 에서 seed 읽기를 걷을 때 함께 정한다."
    size: 작음
    held_by: "없음 (seed 쪽만 #487)"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/tests/test_brief_review_state.py"
    anchor: "`--ledger-key` — 두 번째 파이프라인(PR3 intent-sync)이 같은 writer를 / test_suppression_is_a_valid_axis"
    line: 184
    claim: "`--ledger-key framing_degradations` 와 `suppression` 축을 재는 테스트들(171–180 · 184–250 · 319–378행)이 있지만, 그 갈래를 부르는 제품 코드가 없다. 스크립트 docstring 의 「intent-sync 는 `--ledger-key` 로 쓴다」 도 지금 사실이 아니다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 중간
    evidence: "plugins/spec-distill/scripts/brief_review_state.py#LEDGER_KEYS(45행) · AXES(34행) · docstring 9행. `ledger-key` · `framing_degradations` · `suppression` 을 plugins/spec-distill 에서 찾으면 CHANGELOG 를 빼고 이 스크립트, 이 테스트, test_brief_review_short.sh 19행(축 이름을 예시 값으로 씀)뿐. reviewing-brief SKILL 의 호출은 모두 기본 원장"
    fix: "`--ledger-key` · `framing_degradations` · `suppression` 을 테스트와 함께 걷고, test_brief_review_short.sh 의 예시 축을 바꾼다."
    size: 중간
    held_by: "#487 (스크립트에 남은 의도 맞추기 전용 갈래)"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/tests/test_codex_findings_to_yaml.py"
    anchor: "--emit-keys design: test_new_keys_emitted과 같은 이유(실제 배포는"
    line: 120
    claim: "주석은 실제 배포가 design keyset 을 쓴다고 하지만 `--emit-keys design` 을 넘기는 제품 호출이 없다. `DESIGN_KEYS` 와 `codex_extract_or_fallback` 은 부르는 곳이 없는 코드이고, design keyset 은 이 테스트(30 · 128 · 319 · 336 · 364행)만 쓴다."
    touches: []
    decides: [OQ1]
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/codex/codex_findings_to_yaml.py#DESIGN_KEYS(67 · 292행). shared/docreview/scripts/run_docreview_codex_reviewer.sh 508행은 docreview keyset. shared/codex/runner_common.sh 177행 「지금 이 함수를 부르는 러너는 없다」(plugins/{quality-gates,spec-distill}/scripts/runner_common.sh 도 같은 글)"
    fix: "design keyset 과 `codex_extract_or_fallback` 을 걷고 테스트를 docreview · default 로 옮긴다. shared 정본과 두 사본을 같이 바꾸므로 두 플러그인 판을 올려야 한다."
    size: 중간
    held_by: "없음 (runner_common.sh 주석이 「지우는 것은 별도 PR」 이라고만 적음)"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/tests/mocks/mock-codex-valid-json.sh"
    anchor: "mock-codex-valid-json.sh"
    claim: "이 mock 을 쓰는 테스트가 없다. 이웃 `mock-codex-{auth-stderr,bad-json,exit1}.sh` 도 mock 으로 쓰는 테스트는 없고, qg 의 같은 이름 사본과 출력이 같은지 대조하는 곳만 있다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_detect_codex.sh 는 bin-stubs · safe-v1 만 쓴다. plugins/quality-gates/tests/test_codex_copies_agree.sh 269–307행이 두 mocks 폴더의 교집합을 태우며 276행이 5그룹 미만이면 실패한다(지금 bin-stubs · safe-v1 · 이 셋). valid-json 은 qg 에 없어 교집합 밖"
    fix: "valid-json 은 바로 지울 수 있다. 나머지 셋은 qg 쪽 사본과 같이 지우고 test_codex_copies_agree.sh 의 바닥 5 를 2 로 낮춘다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "plugins/spec-distill/tests/fixtures/reviewer-output-mixed.md"
    anchor: "AC2 contract 명세. reviewer가 위 locked-decisions-spec.md에 dispatch될 때"
    line: 3
    claim: "쓰는 테스트가 없는 fixture 다섯: `2026-05-17-test-design-bad.md` · `locked-decisions-spec.md` · `reviewer-output-mixed.md` · `v0.1.x-spec-no-locked.md` · `state-legacy-interview-round.md`(모두 tests/fixtures/)."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "이름으로 레포(docs/archive · docs/superpowers 제외)를 찾으면 CHANGELOG 와 이 파일들 자신뿐. fixture 이름을 변수로 잇는 자리(test_check_brief.sh 629 · 717 · 833행, test_check_verbatim_coverage.sh 88 · 249 · 586행)도 접두가 달라 닿지 않는다"
    fix: "다섯을 지운다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC6
    path: "plugins/spec-distill/tests/fixtures/sweep_anchor_fixtures.py"
    anchor: "1회용 스윕 (v0.57.0)"
    line: 6
    claim: "스스로 1회용이라 적은 스크립트가 fixture 폴더에 남아 있고 부르는 곳이 없다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "이름이 나오는 곳은 plugins/spec-distill/CHANGELOG.md 2780행과 자기 usage 줄뿐"
    fix: "지운다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "plugins/spec-distill/tests/test_blind_spot_prober_frontmatter.sh"
    anchor: "패턴은 test_brief_agents.sh:194의 E10 락을 확장한 것이다"
    line: 37
    claim: "가리키는 줄 번호가 틀렸다. 지금 E10 은 261–268행이고 194행은 M 블록이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_brief_agents.sh#E10"
    fix: "줄 번호를 빼고 「E10」 이름만 남긴다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "plugins/spec-distill/tests/test_compression_adopters.sh"
    anchor: "tests/test_brief_agents.sh F3(`UNTRUSTED_VERBATIM_MARKERS`)"
    line: 31
    claim: "머리 주석이 `test_brief_agents.sh` 의 F3 락을 지금 있는 것처럼 가리키지만 그 블록은 지워졌다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_brief_agents.sh 15–21행 「옛 PRODUCER/F3/F14/F15 블록은 … 전부 제거했다」. 상수를 지금 재는 곳은 shared/tests/test_docreview_profiles.sh · test_brief_bundle.sh RS7"
    fix: "가리키는 곳을 지금 재는 테스트로 바꾸거나 이력 문단(10–53행)을 줄인다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC9
    path: "plugins/spec-distill/tests/test_compression_adopters.sh"
    anchor: "채택자별 while 루프(표면 파일 0건 검사)"
    line: 98
    claim: "98–109행 루프는 채택자의 표면 파일이 0건인지만 보는데, 채택자 목록 자체를 SKILL.md · references 파일에서 뽑으므로 그 실패 갈래에 닿을 수 없다. 통과 줄도 내지 않는다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "같은 파일의 채택자 도출 부분"
    fix: "루프를 지운다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC10
    path: "plugins/spec-distill/tests/test_brief_agents.sh"
    anchor: "task-4-report.md 의 concerns 참조"
    line: 21
    claim: "레포에 없는 작업 기록 파일을 근거로 가리킨다. `test_brief_review_state.py` 237행의 `§task-9-context.md ③` 도 같다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "task-4-report.md · task-9-context.md 이름으로 찾아 파일 0건"
    fix: "두 참조를 지운다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC11
    path: "plugins/spec-distill/tests/test_brief_review_meta.sh"
    anchor: "skills/reviewing-brief/SKILL.md:359는 이 패턴을 이름으로 지목해"
    line: 56
    claim: "주석은 SKILL.md 359행이 「리뷰 라운드 기록」 을 이름으로 기각한다고 하지만 그 문구는 제품에 없다. 그래서 제외 필터(`넣지 않|도입하지 않`)가 거를 것이 없고, 부재 단언은 대상 없이 통과한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "「리뷰 라운드 기록」 을 plugins · shared 에서 찾으면 이 테스트에만 나온다. 81행 E10 도 양의 짝 없이 폴더가 있는지만 확인한다"
    fix: "주석과 제외 필터를 걷고, 단언은 지우거나 양의 짝을 붙인다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "plugins/spec-distill/tests/test_brief_review_ng3.sh"
    anchor: "T12 — check_brief.py 는 brief 파일만 읽는다"
    line: 169
    claim: "`test_check_verbatim_coverage.sh` 의 check_brief_invariant 와 같은 불변식(`state_path` · `user_statements` 부재 + 불변식 문장)을 두 번 잰다. 이쪽은 옛 상태 파일 이름 `state.local.md` 만 찾아 지금 이름 `.state.md` 에 기대는 코드를 못 잡고, 166–167행의 「bare `state` 1건(실측)」 도 지금은 2건이다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_check_verbatim_coverage.sh 715–726행(`.state.md` 를 잰다) · plugins/spec-distill/scripts/check_brief.py 27 · 576행"
    fix: "ng3 의 T12 를 지우고 test_check_verbatim_coverage.sh 하나로 둔다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/tests/test_brief_review_ng3.sh"
    anchor: "개념 별칭 스윕의 루트 목록"
    line: 46
    claim: "부재 스윕이 skills · agents · scripts · templates · shared/settings 만 훑고 `plugins/spec-distill/references/` 를 빠뜨린다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_brief_review_meta.sh 66–75행은 references 를 넣는다"
    fix: "루트에 references 를 더한다."
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC14
    path: "plugins/spec-distill/tests/test_conducting_interview_stage.sh"
    anchor: "`재개방 시 최대 1회`(SKILL.md)·`2회까지`(finishing.md)가 그 자리를 잇는다"
    line: 939
    claim: "단언 범위를 좁힌 이유로 든 두 문구가 제품 어디에도 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill 의 skills · references · agents · scripts · templates 에서 두 문구 0건"
    fix: "주석을 지운다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC15
    path: "plugins/spec-distill/tests/test_conducting_interview_stage.sh"
    anchor: "coverage-mapper redispatch bound (episode-field comparison, scoped assertion below)"
    line: 419
    claim: "417–420행 주석은 episode 필드를 비교하는 재파견 바운드가 있다고 하지만, 같은 파일 337–341행은 그 바운드를 쓰지 않는다며 필드의 부재를 잰다. 95–96행의 줄 번호 `:425` · `:502` 는 옛 위치이고, 108행 「옵션 라벨 4종」 과 달리 126행은 셋을 요구한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 337–341행 · 126행"
    fix: "세 주석을 지금 단언에 맞춘다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC16
    path: "plugins/spec-distill/tests/test_conducting_interview_stage.sh"
    anchor: "SKILL= / CMD= / 파일 이름"
    line: 6
    claim: "파일 이름과 머리말이 옛 skill 이름 conducting-interview 이고 재는 대상은 `skills/context-build` 다. 6행 `SKILL` 과 11행 `CMD` 는 같은 파일을 가리킨다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/skills/context-build/SKILL.md. 파일 이름을 적은 곳: docs/removed-tests.md · plugins/spec-distill/references/proceed-gate.md · 형제 테스트 다섯(test_handover_repairs · test_interview_raw_source_entry · test_interview_state_flow · test_proceed_gate_adopters · test_roadmap_status) · shared/tests/test_presence_corpus_behavior.sh"
    fix: "이름을 바꾸려면 위 참조를 함께 고친다. CMD 는 SKILL 로 합친다."
    size: 중간
    held_by: "없음"
    확신: 높음
  - id: RC17
    path: "plugins/spec-distill/tests/test_conducting_interview_stage.sh"
    anchor: "SKILL_LINE_CAP"
    line: 618
    claim: "618–620행(AC3/C9)과 664행(G7)이 똑같은 SKILL 줄 상한 단언을 두 번 한다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "같은 파일 664행"
    fix: "하나를 지운다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC18
    path: "plugins/spec-distill/tests/test_conducting_interview_stage.sh"
    anchor: "grep -q 'drafting-spec' … AC10: no drafting-spec reference"
    line: 291
    claim: "오래전에 사라진 이름의 부재만 재는 단언이 많다: 291 `drafting-spec`, 311–313 옛 카운터, 339 정체 필드 셋, 345 `pending_locked_decisions`, 642–644 `teach-lite/heavy/beat` 등, 683–702, 753–766, 949–952, 967–970 breadth-keeper, 1101–1106 agents 셋의 `locked_directions`(제품 전체 0건), 1211–1213, 1256–1258. 일부는 양의 짝이 있다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 낮음
    evidence: "docs/testing.md 의 「없어야 한다」 확인에는 「있을 때 잡힌다」 짝을 둔다는 기준"
    fix: "되살아날 길이 없는 이름의 단언을 추려 지우고 docs/removed-tests.md 에 한 줄 남긴다. 자리마다 짝이 있는지 먼저 본다."
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC19
    path: "plugins/spec-distill/tests/test_brief_review_entry.sh"
    anchor: "Task 7(test_reviewing_brief_skill.sh)의 scoped_window()/"
    line: 4
    claim: "`test_reviewing_brief_skill.sh` 의 `scoped_window()` · `fence()` 를 재사용한다고 네 곳(4 · 28 · 49 · 130행)에 적었지만 그 파일에는 두 함수가 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "tests/ 에서 `scoped_window` · `fence()` 가 나오는 14개 파일에 test_reviewing_brief_skill.sh 는 없다"
    fix: "출처 언급을 지운다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC20
    path: "plugins/spec-distill/tests/test_brief_review_entry.sh"
    anchor: "CODEX_DIR_YAML / CODEX_FID_YAML 부재 · A.5 의 brief-critic · merge_brief_review · G1 부재"
    line: 181
    claim: "지워진 옛 리뷰 파이프라인의 이름이 없는지를 여기(181–185 · 189 · 248행)서도 잰다. 그 파일들의 부재는 형제 테스트 둘이 이미 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_brief_codex_axes.sh#GONE · plugins/spec-distill/tests/test_brief_agents.sh#N"
    fix: "이쪽 부재 단언을 지운다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC21
    path: "plugins/spec-distill/tests/test_brief_review_entry.sh"
    anchor: "B-2 게이트 선택지 라벨 셋"
    line: 218
    claim: "B-2 선택지 셋(218–219행), 「B-2 에 AskUserQuestion」(217행), 옛 이름 cross-compact 부재(285행)를 `test_conducting_interview_stage.sh` 도 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_conducting_interview_stage.sh 115 · 126행, 271행(B-4 의 cross-compact 부재)"
    fix: "B-2 게이트 단언을 한 파일에만 둔다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC22
    path: "plugins/spec-distill/tests/test_brief_review_no_external_precondition.sh"
    anchor: "docs/audits 를 빼고 복사한 트리에서 다시 돌린다"
    claim: "「docs/audits 가 없어도 도는가」 를 재는데 그 폴더가 이제 레포에 없어, 빼고 복사한 트리가 원본과 같다. 그 전제로 `test_brief_agents.sh` 를 통째로 다시 돌린다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "docs/audits/*.md 0건. docs/testing.md 는 새 테스트가 다른 테스트를 통째로 다시 돌리지 않게 한다(이 파일은 그 전부터 있던 것)"
    fix: "파일째 지우고 docs/removed-tests.md 에 적는다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC23
    path: "plugins/spec-distill/tests/test_check_brief_frontmatter.py"
    anchor: "check_brief.py 는 :66 에서 `import section6` 를 한다"
    line: 12
    claim: "import 줄은 지금 70행이고, 3–4행의 「interview-brief-*.md 74건」 도 지금은 payload 만 85개 안팎이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/check_brief.py 70행 · plugins/spec-distill/tests/fixtures/interview-brief-*.md"
    fix: "줄 번호와 개수를 뺀다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC24
    path: "plugins/spec-distill/tests/test_check_brief.sh"
    anchor: "행 수는 **리터럴 8** 이다 (축 4값 × {armed, 중화})"
    line: 1086
    claim: "주석은 기대 행 수가 8 이라 하지만 1089행 코드는 12(시작 4 + 종결 2, × 2)를 쓴다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 1089행"
    fix: "주석을 12 와 지금 셈으로 고친다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC25
    path: "plugins/spec-distill/tests/test_brief_no_length_cap.sh"
    anchor: "payload_body_lines_excl_verbatim"
    line: 74
    claim: "같은 옛 함수 이름의 부재를 층 3(74행)과 층 4(83행)에서 두 번 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "같은 파일 83행"
    fix: "하나를 지운다."
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC26
    path: "plugins/spec-distill/tests/test_brief_no_statement_cap.sh"
    anchor: "ok() / no() 자체 정의"
    claim: "이 파일과 `test_brief_bundle.sh` 는 공용 `shared/tests/assert.sh` 대신 ok()/no() 를 스스로 정의한다. 65행은 템플릿 주석 한 줄 전체가 글자까지 같은지 잰다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "shared/tests/assert.sh. docs/testing.md 는 글자 확인을 행동을 정하는 가장 짧은 낱말로 한다"
    fix: "assert.sh 를 쓰고 65행은 짧은 낱말로 줄인다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC27
    path: "plugins/spec-distill/tests/test_brief_verbatim_full.sh"
    anchor: "dup_same / payload_missing / s1_convention"
    claim: "세 사례가 `test_check_verbatim_coverage.sh` 의 U2-T4 · C5 와 같은 검사기 행동을 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_check_verbatim_coverage.sh#U2-T4 · #C5"
    fix: "겹치는 사례만 한쪽으로 모은다. 지우기 전에 입력이 정말 같은지 다시 본다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC28
    path: "plugins/spec-distill/tests/test_blind_spot_prober_frontmatter.sh"
    anchor: "model 키 부재 락"
    claim: "agent frontmatter 의 model 키 부재를 이 파일, `test_brief_agents.sh`, 형제 frontmatter 테스트가 각자 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_brief_agents.sh"
    fix: "모든 agent 를 훑는 단언 하나로 모은다."
    size: 작음
    held_by: "#430 (agent 도구 목록 · 잠금 테스트를 다루는 이웃 이슈, 이 항목을 직접 적지는 않음)"
    확신: 중간
  - id: RC29
    path: "plugins/spec-distill/tests/test_begin_round_snapshot.sh"
    anchor: "shared/tests/fixtures/docreview/seed.md"
    claim: "플러그인이 더는 싣지 않는 seed 프로필의 사본으로 라운드 스냅샷을 잰다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "intent-sync 는 seed 대신 `intent-record` 를 낸다. seed 프로필은 shared/tests/fixtures 에만 남아 있다"
    fix: "#487 에서 지금 쓰는 프로필로 바꾼다."
    size: 작음
    held_by: "#487"
    확신: 중간
  - id: RC30
    path: "plugins/spec-distill/tests/test_check_brief.sh"
    anchor: "audit 앞 다섯 / 5섹션 — §6 은 U2-T2"
    line: 76
    claim: "머리 주석은 audit 절을 다섯 + §6 으로 설명하지만 검사기의 AUDIT_SECTIONS 는 일곱이다. §7(확산 원자료) 제목을 뺐을 때의 사례는 읽은 범위에서 찾지 못했다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/check_brief.py#AUDIT_SECTIONS"
    fix: "1451행 뒤에 §7 사례가 있는지 확인하고, 없으면 더하고 주석을 고친다."
    size: 작음
    held_by: "없음"
    확신: 낮음
unanswered: "RC30 의 §7 제거 사례가 test_check_brief.sh 뒤쪽에 있는지는 확인하지 못했다."
```

## 못 본 것
- `plugins/spec-distill/tests/test_check_brief.sh` 1451–3274행은 절 머리와 「부재/잔존/옛」 줄만 검색으로 봤다. 이 범위의 겹침 · 공허한 단언은 빠졌을 수 있다.
- `fixtures/**` 의 md 본문과 mock 스크립트 본문은 대부분 이름과 쓰는 곳만 확인했다.
- 테스트를 돌리지 않았다. 「늘 통과」 · 「닿을 수 없음」 은 모두 코드를 읽은 판단이다.
- 열린 PR 495 · 497 · 503 · 504 · 506 · 507 · 508 에서 이 구역 파일을 고치는 것은 보지 못했다. 단 507 · 508 은 파일 목록이 잘려 있어 전부 보지 못했다.
- 지우면 안 되는 것 하나: `brief-verbatim-placeholder-state-only.*` 와 짝 state fixture 는 이름으로 찾으면 안 쓰는 것처럼 보이지만 test_check_verbatim_coverage.sh 87 · 248행이 `$pair` 로 이어 쓴다. 안 쓰는 코드 검사 도구(OQ1)도 여기서 오탐을 낼 수 있다.

## 이 구역 한눈에
- 급한 고장은 없다. 해가 「중간」 인 것은 둘: 새 context-brief 를 빼놓는 문법 교차 확인(RC1), 부르는 곳 없는 `--ledger-key` 갈래(RC2, #487).
- 나머지는 낮음: 틀린 주석 · 줄 번호, 안 쓰는 fixture 다섯 · mock · 1회용 스크립트, 옛 이름의 부재 단언, 겹친 단언. mock 셋은 qg 대조 테스트의 바닥 5 와 함께 고쳐야 한다(RC4).
- `# guards:` 를 단 파일은 셋(test_ask_material_wiring · test_brief_codex_axes · test_compression_adopters)이고 글롭은 모두 실제 파일에 맞는다. evals 두 케이스에서는 낡은 곳을 찾지 못했다.
~~~~

### 조사 20 — repo-researcher · R1 · 묶음 1
~~~~
구역 「spec-distill 테스트 2/4」(`test_conducting_loop.sh` ~ `test_job_results.sh`, 58개) 조사 보고다. 읽기만 했고 테스트는 돌리지 않았다(실행 도구 없음). 레포 루트는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이고, 아래 `path` 는 그 아래 상대경로다. 짧게 적은 테스트 이름은 모두 `plugins/spec-distill/tests/` 아래다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/tests/test_finish_pr_merge.sh"
    anchor: "# — roadmap-draft SKILL.md 에서 뽑아 그대로 돌린다"
    line: 3
    claim: "머리 주석이 PR · 머지 · 다시 확인 펜스를 roadmap-draft SKILL.md 에서 뽑는다고 적지만, 실제로는 references/pr-merge.md 에서 뽑는다. SKILL.md 에서 뽑는 것은 커밋 펜스 하나다. 같은 뿌리: 2행 「분해된 인터뷰 끝맺음의 PR 펜스」, test_gh_single_door.sh:170-173(변수 FIN_MD · 라벨 「인터뷰 끝맺음 펜스」 가 pr-merge.md 를 가리킴), test_gh_repo.sh:216 주석 「인터뷰 끝맺음의 PR · 머지 펜스」."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 25행 PR=…/roadmap-draft/references/pr-merge.md, 30-32행 fence \"$PR\". 옮겨 온 사실은 test_finishing_block_scope.py:130-136"
    fix: "주석 · 변수 이름 · 라벨을 pr-merge.md 와 「로드맵 잡기의 PR 펜스」 로 고친다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/tests/test_conducting_loop.sh"
    anchor: "`references/conducting.md` 의 `## 지휘 순환`: 걸음 1~7"
    line: 2
    claim: "머리 주석이 파일을 쪼개기 전의 자리를 적는다. 같은 뿌리: test_conducting_reference.sh:2 · :28 과 「conducting.md: …」 단언 라벨."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "걸음 글은 plugins/spec-distill/references/conducting-step-1..7.md, 손 절차는 conducting-manual.md 에 있고 두 테스트도 그 파일들을 읽는다"
    fix: "주석과 라벨을 지금 파일 이름으로 바꾼다"
    size: 작음
    held_by: "없음(#506 이 두 파일의 다른 행을 고친다)"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/tests/test_intent_layers_release.sh"
    anchor: "# guards: … plugins/quality-gates/README.md"
    line: 2
    claim: "guards 줄과 --emit-scanned(8행)가 plugins/quality-gates/README.md 를 훑는다고 적지만 본문(26-31행)은 두 CHANGELOG 와 spec-distill README 만 읽는다. 이 파일이 재는 것은 이미 나간 판의 CHANGELOG 절 글자와 README 한 낱말뿐이라, 지금 지키는 동작이 없다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "docs/testing.md:61 「사람만 읽는 글(README · CHANGELOG …)은 대상이 아니다」. 같은 부류를 지운 전례는 docs/removed-tests.md:232"
    fix: "지우기 후보 — 표로 사용자 승인을 받고 docs/removed-tests.md 에 한 줄. 남기면 guards 와 emit 에서 qg README 를 뺀다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/tests/test_handoff_kill_switch.sh"
    anchor: "선언은 없는 것보다 나쁘다(CLAUDE.md, P21)"
    line: 11
    claim: "머리 주석(4-21행)이 지금 CLAUDE.md 에 없는 P21 을 인용하고, 끝난 엔진 전환의 과제 번호(T7 · T8 「이 커밋에서」)를 지금 일처럼 적는다. 재는 것은 은퇴한 이름 DEVBREW_SPEC_DISTILL_SKIP_HANDOFF_CHECK 의 부재 하나다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "CLAUDE.md 에서 Law · P21 검색 0건. 그 스위치 이름은 CHANGELOG 와 이 테스트에만 있고, 은퇴 스위치 표(shared/tests/test_switch_tables.sh)에도 없다"
    fix: "주석을 지금 이유 한 줄로 줄인다. 끄는 스위치 갈래라 테스트는 두거나 은퇴 표 쪽으로 옮기는 안을 사용자에게 묻는다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "plugins/spec-distill/tests/test_distortion_devices.sh"
    anchor: "Law 1·2·3 과 kill switch 는 어떤 모드에서도 안 자른다"
    line: 64
    claim: "정의 자리가 없는 원칙 번호를 모델이 읽는 두 프로필에 글자 그대로 남아 있게 잠근다. 번호만 고치면 이 테스트가 실패한다. 이 구역의 같은 뿌리: test_decompose_surface.sh:225 「재결정 규약 (P23)」, test_interview_state_flow.sh:299 「P21 secret placeholder 치환」, test_end_gates.sh:104-106(AP2)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "잠긴 자리는 references/docreview-profiles/brief.md:74 · design-doc.md:91. CLAUDE.md 에 정의가 없고, plugins/spec-distill/README.md:73-80 등은 번호에 짧은 이름만 붙인다"
    fix: "번호 대신 지킬 것을 말로 쓰고, 글자를 재는 테스트를 같은 PR 에서 함께 고친다"
    size: 중간
    held_by: "없음(다른 구역 보고 out/09 · out/25 가 같은 뿌리를 적었다)"
    확신: 중간
  - id: RC6
    path: "plugins/spec-distill/tests/test_context_worktree_entry.sh"
    anchor: "생산자-소비자: 의도 맞추기가 audit §5 에 «워크트리 없음 — …» 를 적는다"
    line: 176
    claim: "라벨은 의도 맞추기가 지금 audit §5 에 거절 기록을 적는다고 하지만, 지금 그 줄은 기록 파일의 「## 모델의 메모」 로 간다. 판정 펜스가 거절을 읽는 갈래(worktree-entry.md:34-40)와 그것을 재는 C5 · C6 · C8 · C9 · C11-C17 칸은 옛 seed 로 시작한 일에서만 닿는다. worktree-entry.md:45 도 「의도 맞추기에서 워크트리를 거절한 기록(그 audit 의 …)」 이라 적는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "skills/intent-sync/SKILL.md:84-92 고쳐 읽기 목록(「audit §5 → 기록의 ## 모델의 메모」). worktree-entry.md:12 — 기록으로 시작한 진입은 이 절차를 따르지 않는다. 179행 · 277행에는 옛 말(audit §5 · 「audit ### 이름 조회」)이 그대로 남아 있고 84-92행 · 272행이 바꿔 읽게 한다"
    fix: "의도 맞추기 워크트리 절을 지금 말로 고쳐 쓰고 고쳐 읽기 목록을 걷는다. 테스트 라벨과 worktree-entry.md:45 에는 「옛 seed 로 시작한 일」 을 밝힌다"
    size: 중간
    held_by: "일부 #480(거절 기록 양식 · 이 테스트의 2행 머리 주석 · 131행) · #488(「이미 워크트리를 물었다」)"
    확신: 높음
  - id: RC7
    path: "plugins/spec-distill/templates/interview-seed-audit-template.md"
    anchor: "## seed 에서 덜어 낸 것"
    line: 55
    claim: "이 틀을 새로 채워 쓰는 단계가 없다. 의도 맞추기는 이제 seed 와 audit 을 만들지 않는다. 그런데 test_framing_raw_source.sh 의 tpl_* 항목 일곱(197행 type 줄 포함)과 그 변이는 이 틀의 「쓰는 법」 설명을 계속 잠근다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "references/compression.md:17-20(「앞 판의 의도 맞추기」), intent-sync SKILL.md:86. 남은 소비자는 finishing.md:110(옛 기록 고치기 안내)과 scripts/seed_review_log.py:83 · :119"
    fix: "옛 기록을 읽는 데 드는 것(제목 줄 · 비밀값 가리기)만 남기고 쓰는 법과 그 단언을 줄이는 안. tpl_redaction 류는 비밀값 갈래라 애매하면 둔다"
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC8
    path: "plugins/spec-distill/scripts/control_plane.py"
    anchor: "interview_files()"
    line: 806
    claim: "같은 플러그인 안 state_path.py 의 글에 \"context-state\" 가 있는지로 지원 여부를 가른다. 함께 배포되므로 늘 참이고, supported 가 거짓인 갈래(196 · 209 · 826-827 · 1274-1307행)는 테스트가 만든 가짜 설치에서만 돈다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "거짓을 만드는 곳은 test_control_plane.sh:18-20 sp_off()(45 · 135 · 352 · 738행에서 사용)와 test_control_plane.py:104 test_unsupported_interview_has_no_segment 뿐"
    fix: "갈래와 sp_off 케이스를 함께 걷는다(테스트 지우기는 승인 표)"
    size: 중간
    held_by: "없음(#507 이 control_plane.py 와 test_control_plane.py 를 고친다 — 충돌 주의)"
    확신: 높음
  - id: RC9
    path: "shared/settings/team_layout.py"
    anchor: "Team.inbox"
    line: 240
    claim: "편지 기능이 걷힌 뒤 운영 코드에서 부르는 곳이 없고 테스트만 부른다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "\\.inbox 검색: 테스트 다섯(test_conductor_branch.py:114 · 496 · 716 · 767 · 768 · 773 · 1038, test_conductor_cross.py:256-258 · 279, test_conductor_status.py:245, test_conductor_sync.py:745, test_team_layout.py:29)과 옛 설계 · 계획뿐. INBOX_DIR(36행)은 conductor_branch.py:206 이 쓴다. 테스트까지 훑는 안 쓰는 코드 검사는 이것을 「쓰임」 으로 셀 수 있다(도구를 돌려 보지는 않았다)"
    fix: "메서드를 지우고, 옛 편지 파일을 심는 테스트는 INBOX_DIR 로 경로를 짓는다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "plugins/spec-distill/tests/test_conductor_state_branch_docs.py"
    anchor: "gone 표 · conductor_mail.py 의 부재"
    line: 100
    claim: "걷힌 편지 기능의 화면 낱말과 파일이 없음만 재는 단언이 여러 파일에 남았다. 그 글을 낼 코드가 없어 늘 통과한다. 자리: 이 파일 86 · 100-109 · 180-181 · 185-186행, test_conductor_cross.py:252 · 307, test_conductor_branch.py:1031 · 1043, test_conductor_state_branch_e2e.sh:71 · 78 · 81, test_conductor_status.py:249."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "scripts/*.py 에 「온 글」 · 「보낸 글」 화면 문자열 0건(conductor_status.py:39 LEGACY_SECTION 은 옛 머리를 읽는 데만 쓴다), CHANGELOG.md:600. 옛 편지 파일이 남아도 이상이 아니라는 동작은 test_conductor_sync.py:606-613 · 739(OldLetters)가 따로 잰다"
    fix: "부재 단언을 지우고 옛 파일 · 옛 머리를 견디는 동작 테스트만 남긴다(승인 표)"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC11
    path: "plugins/spec-distill/tests/test_epic_conductor_skill.sh"
    anchor: "이름 붙인 예외"
    line: 269
    claim: "걷힌 개념 「이름 붙인 예외」 가 CLAUDE.md 와 모든 SKILL.md 에 없음을 잰다(269-279행, 55-58행에서 한 번 더). 257 · 266행 「옛 시작 승인」 과 122-127행의 옛 문장 십여 개도 같은 꼴이다. 289행 SKILL 은 7행 SK 와 같은 값이다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "그 개념을 쓰는 글도 코드도 지금 없다. 이 락에는 grep 실패를 삼켜 빈 목록에서도 통과하는 빈틈이 있다(#266 의 254-255행 항목)"
    fix: "지우기 후보로 표에 올린다"
    size: 작음
    held_by: "일부 #506(옮김 대조 관련 행) · #266(grep 실패 삼킴)"
    확신: 중간
  - id: RC12
    path: "plugins/spec-distill/tests/test_conductor_ledger.py"
    anchor: "class RetiredApproval"
    line: 271
    claim: "없앤 하위 명령이 argparse 의 invalid choice 로 거절되는 것만 잰다. 없는 이름이면 무엇이든 통과한다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "test_conductor_state.py 의 RetiredStartApproval 은 살아 있는 이월 코드를 재므로 다르다. test_conductor_e2e.sh:57 도 같은 명령의 rc 2 를 본다"
    fix: "둘 중 하나만 남기거나 둘 다 지운다"
    size: 작음
    held_by: "일부 #266(e2e 의 L approval 항목 — 이 클래스를 사유 락으로 든다)"
    확신: 중간
  - id: RC13
    path: "plugins/spec-distill/tests/test_end_gates.sh"
    anchor: "AC5: brainstorming 선택지 불릿에 「멈춘다」 가 없다"
    line: 97
    claim: "「멈춘다」 0회 단언의 원래 이유(미커밋이어도 멈추지 않는다)가 바뀌어 지금은 낱말만 잰다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "#480 의 테스트 항목이 같은 말을 한다(그때 98행). 94행 주석은 「턴을 끝낸다」 갈래가 둘이라고 적는다"
    fix: "지우거나 지금 이유를 적는다"
    size: 한줄
    held_by: "#480"
    확신: 높음
  - id: RC14
    path: "plugins/spec-distill/tests/test_end_gates.sh"
    anchor: "옛 문장 부재 단언 묶음"
    line: 39
    claim: "옛 문장이 없음을 재는 단언이 쌓여 있다. 대부분 양성 짝이 있어 공허하지는 않지만, 걷은 문장마다 한 줄씩 는다. 자리: 이 파일 39-40 · 45-54 · 83-92 · 146-148 · 187 · 202 · 206 · 216 · 221 · 233 · 266 · 287-288 · 328-345 · 359 · 371 · 378-379, test_distortion_devices.sh(약 25곳), test_entry_guidance.sh:19 · 26 · 28 · 33-34 · 43-46 · 61-63, test_decompose_surface.sh:71-74 · 79-81 · 99-100 · 104 · 121 · 197-221, test_coverage_mapper_frontmatter.sh:58-65 · 71-72 · 89-90, test_intent_sync_wrap.sh:69, test_context_worktree_entry.sh:145-150 · 175 · 191, test_finish_pr_merge.sh:60 · 62 · 65 · 96-99 · 104-106, test_finish_commit_roadmap.sh:457-459, test_interview_state_flow.sh:26-29 · 115 · 283."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "docs/testing.md 는 글자 확인을 「모델이 따르는 행동 문장의 가장 짧은 낱말」 로 좁히고, 「없어야 한다」 에는 「있을 때 잡힌다」 짝을 요구한다"
    fix: "되돌아올 길이 있는 것만 남기고 나머지는 파일별 표로 승인받아 지운다. 끄는 스위치 · 비밀 · 리뷰어 규칙 행은 뺀다"
    size: 큼
    held_by: "일부 #506(test_end_gates.sh · test_decompose_surface.sh 의 몇 행)"
    확신: 중간
  - id: RC15
    path: "plugins/spec-distill/tests/test_control_plane.sh"
    anchor: "README 의 spec-distill:statusline"
    line: 671
    claim: "원래 「끄는 법」 안내를 재던 단언인데, 그 스위치는 은퇴했고 지금은 README 의 은퇴 표 행이 만족시킨다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "plugins/spec-distill/README.md:380 은퇴 표 행. 은퇴 표는 shared/tests/test_switch_tables.sh:122 가 이미 잰다"
    fix: "이 단언을 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC16
    path: "plugins/spec-distill/tests/test_finish_commit_roadmap.sh"
    anchor: "five_hand … 기본 브랜치 위(5) / 5d. AC9 / detached HEAD(4)"
    line: 136
    claim: "같은 끝내기 커밋 펜스(context-commit)를 test_interview_state_flow.sh 와 나란히 뽑아 같은 거절 갈래를 두 번 돈다. 짝: 기본 브랜치(136-139 ↔ flow 135-139), origin/HEAD 없음(154-158 ↔ flow 179-182), detached(197-198 ↔ flow 212-215), 기본 브랜치 + 커밋 안 된 framing 기록 · seed(187-188 ↔ flow B9 ⑥ 268-274), 원자료까지 다섯 파일 한 커밋(216-218 ↔ flow B9 ③ 246-249). fence() · mk() · runc() 도 거의 같은 사본이다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "두 파일을 모두 열어 견줬다. 기대 글자는 조금 다르다(flow 는 거절 줄 전체, 이쪽은 정렬한 손 목록) — 합칠 때 더 센 쪽을 남겨야 한다"
    fix: "커밋 펜스의 행동은 한 파일로 모으고 다른 쪽의 겹친 칸을 지운다(승인 표)"
    size: 중간
    held_by: "없음(#480 이 flow 148행 근처에 케이스를 더하자고 한다)"
    확신: 높음
  - id: RC17
    path: "plugins/spec-distill/tests/test_human_gate_e2e.sh"
    anchor: "── Verification Plan — 같은 흐름 위에서 ──"
    line: 76
    claim: "끝에서 끝 테스트의 13-16 칸이 test_human_gate.sh 의 칸을 다시 돈다: 설계 본문 고침 → 낡음 → 되돌림(13 ↔ 9 · 10), 미룸 절만 고침(14 ↔ 11), 흐름 승인 없음 · 있음(15 · 16 ↔ 48 · 49), 승인 줄 없음(3 · 6 ↔ 2 · 6). 이음매에서 새로 재는 것은 상태 계산과 human-check 가 함께 바뀌는지다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "두 파일을 끝까지 읽고 견줬다. 관문은 승인 없이 넘어가는 길을 막는 자리라 보안 갈래로 볼 수 있다"
    fix: "애매하면 둔다. 줄인다면 e2e 에서 시작 묶음만 다시 재는 줄만 뺀다"
    size: 작음
    held_by: "없음(#497 이 test_human_gate.sh 를 고친다)"
    확신: 중간
  - id: RC18
    path: "plugins/spec-distill/tests/test_human_judge.py"
    anchor: "for word in (\"repo_defaults\", \"walk_table\", \"os.environ\")"
    line: 755
    claim: "human_lines.py 가 설정 · 걸음표 · 환경을 읽지 않는다는 것을 글자 부재로 재는데, 바로 아래 779행 테스트가 구문 나무로 같은 것을 더 넓게(양성 대조 포함) 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "779행 주석 「글자 부재가 아니라 구문 나무로 본다」, 781행 「글자 부재 락이 놓치는 꼴을 탐침이 본다」"
    fix: "754-756행을 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC19
    path: "plugins/spec-distill/tests/test_conducting_reference.sh"
    anchor: "chain() · PREMERGE"
    line: 240
    claim: "걸음 5 의 차례(PR 새로 읽기 → qg → 관문 → 스위트 대조)를 두 파일이 같은 함수와 같은 목록으로 잰다. `/compact` 부재(124행)와 「압축을 권」(125행)도 test_conducting_loop.sh:169-170 · 173 · 175 · 249 · 256 을 품는다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "test_conducting_loop.sh:22-33 · 74-77 ↔ test_conducting_reference.sh:240-251 · 257-261. 124행은 지휘 문서 전체($CDALL)를 훑는다"
    fix: "차례는 loop 쪽, /compact 부재는 reference 쪽 하나로 남긴다"
    size: 작음
    held_by: "없음(#506 이 두 파일의 다른 행을 고친다)"
    확신: 높음
  - id: RC20
    path: "plugins/spec-distill/tests/test_handoff_design_mode.sh"
    anchor: "must_catch 목록 등호"
    line: 109
    claim: "같은 글을 같은 기대값으로 두 파일이 재는 작은 겹침 묶음이다. (가) design-doc must_catch 전체: 이 파일 109-110 ↔ test_distortion_devices.sh:75. (나) 분해된 일의 리더 줄: test_decompose_surface.sh:124-129 ↔ test_entry_guidance.sh:16-18(같은 awk). (다) 넘김 줄의 「설계문서를 쓰는 크기다 …」: test_epic_handoff.sh:36 · 43-44 ↔ test_handover_repairs.sh:42-47."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "각 짝의 두 파일을 열어 견줬다"
    fix: "짝마다 한쪽만 남긴다"
    size: 작음
    held_by: "없음(#506 · #507 이 test_epic_handoff.sh 를, #506 이 test_decompose_surface.sh 를 고친다)"
    확신: 높음
  - id: RC21
    path: "plugins/spec-distill/tests/test_conductor_branch.py"
    anchor: "CB.GIT_ALLOWED"
    line: 272
    claim: "한 파일 안이나 두 파일 사이에 같은 준비 · 단언 · 정의가 겹쳐 있다: 이 파일 272-273 ↔ 621-622, test_conductor_dispatch_reference.sh 13-15 ↔ 106-108 과 IMPL0(83)/IMPL(93) · SES(123 · 208), test_epic_handoff.sh 80-91 · 137-139 는 136행 등호 안에 듦, OLD_MACHINE 상수(test_conductor_state.py:24-29 ↔ test_conductor_ledger.py:41-46), test_human_record.sh:23 push_main() 은 fixtures/team_repo.sh:115 와 글자가 같음, test_conductor_ledger.py:634 ↔ 805 _listed 두 번 정의."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "각 자리를 읽어 견줬다. _listed 는 몸통까지 같다"
    fix: "뒤쪽 것을 지운다"
    size: 작음
    held_by: "_listed 만 #457, 나머지 없음"
    확신: 높음
  - id: RC22
    path: "plugins/spec-distill/tests/test_fresh_evidence.sh"
    anchor: "SKILL · SCRATCH"
    line: 11
    claim: "만들고 쓰지 않는 변수(11행)와 임시 폴더(24-26행)가 있다. test_decompose_surface.sh:77 과 test_end_gates.sh:365 는 바로 윗줄과 글자가 같은 대체 추출이라 결과가 달라질 수 없다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "같은 파일 안에서 다른 쓰임이 없다"
    fix: "지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC23
    path: "plugins/spec-distill/tests/test_conductor_dispatch_reference.sh"
    anchor: "세션 꼬리 펜스 ↔ 2026-11-22-session-workers-design.md"
    line: 151
    claim: "모델이 쓰는 conductor-dispatch.md 의 세션 꼬리 펜스를 끝난 설계문서와 글자 그대로 대조한다. 살아 있는 글을 고칠 때마다 옛 기록이 기대값이 된다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "#506 이 이 펜스에서 「쉬운」 한 낱말을 빼면서, 옛 설계에서 그 낱말만 떼어 기대값을 만드는 예외를 더한다(prs/506.md 표의 「세션 꼬리 펜스」 행)"
    fix: "대조 대상을 끝난 설계문서에서 떼고, 꼬리가 지킬 행동 낱말 몇 개만 잰다"
    size: 작음
    held_by: "#506 이 기대값만 고친다(옛 설계와의 대조는 남는다)"
    확신: 높음
  - id: RC24
    path: "plugins/spec-distill/tests/test_finishing_block_scope.py"
    anchor: "finishing.md 의 bash 펜스 · 남는 펜스(Step A 5 게이트 · Step A.5 · B-0)"
    line: 0
    claim: "머리 설명이 지금 재는 범위보다 좁다. 이 파일은 redecompose.md · roadmap-draft SKILL · pr-merge.md 도 재고, finishing.md 의 bash 펜스는 열 개다. 같은 꼴: test_dispatch_profile_inline.sh 머리 목록에 Z(203-241행) · W(243-388행) 묶음이 없다. test_finish_commit_roadmap.sh:2-4 는 「커밋 범위와 재분해 표의 자리」 만 적지만 원자료 손 목록(6절) · 의도 맞추기 기록(6c) · 재분해 인자 안전(8절) · 허가 걸음(9절)도 잰다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "finishing.md 의 bash 펜스: 89 · 191 · 209 · 218 · 230 · 324 · 335 · 388 · 422 · 617행"
    fix: "머리 설명을 지금 묶음 이름으로 고치거나, 낡기 쉬운 목록을 뺀다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC25
    path: "plugins/spec-distill/tests/test_intent_sync_blocks.sh"
    anchor: "# guards: … interview_state.py … repo_defaults.py"
    line: 2
    claim: "본문 182행이 scripts/record_source.py 를 실제로 돌리는데 guards 와 --emit-scanned(10-12행)에 그 파일이 없다. 그 스크립트만 바꾸면 이 테스트가 겨냥 대상으로 골라지지 않을 수 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 167 · 182-183행"
    fix: "두 목록에 record_source.py 를 더한다"
    size: 한줄
    held_by: "#488"
    확신: 높음
unanswered: "지금 스위트가 초록인지, 공허하다고 본 단언이 변이에도 통과하는지는 실행하지 않아 답하지 못한다"
```

## 못 본 것
- **일부만 읽은 파일** — 나머지는 이름 · 주석 · 부재 단언만 검색으로 봤다.
  - `test_conductor_ledger.py`: 1-420행
  - `test_conductor_sync.py`: 1-330행
  - `test_control_plane.py`: 클래스 · 테스트 이름만
  - `test_interview_state.py`: 테스트 이름만
  - `test_human_judge.py`: 743-798행
  - `test_finish_pr_merge.sh`: 1-180행
  - `test_job_results.sh`: 절 제목과 부재 단언만
- 위 일곱 파일 안의 겹침은 더 있을 수 있다. #497 본문은 `test_job_results.sh` 751-752 를 「라벨만 다른 같은 단언 둘」 로 적는다(그 브랜치 기준이고 확인하지 못했다).
- `# guards:` 줄이 가리키는 파일은 이 구역에서 모두 실재했다. 글롭과 실제로 읽는 범위의 어긋남은 끝까지 읽은 파일에서만 봤고, RC3 · RC25 두 건이다.
- 줄번호 0 은 정확한 줄을 다시 확인하지 않은 자리다(RC24).
- `held_by` 는 `prs/*.md` · `issues/*.md` 를 테스트 이름과 핵심 낱말로 찾은 결과다. 여섯 개(480 · 457 · 506 앞부분과 표의 관련 행 · 507)만 직접 읽었고 나머지는 검색에 걸린 줄만 봤다.

## 이 구역 한눈에
- 재는 대상이 통째로 사라진 테스트 파일은 읽은 범위에 없다. 해로움이 「중간」 인 것은 RC5(정의 없는 원칙 번호를 글자로 잠금) 하나이고 나머지는 「낮음」 이다.
- 정비감은 셋이다: 걷힌 기능의 부재 단언(RC10-RC15), 같은 펜스 · 같은 글을 두 파일이 재는 겹침(RC16-RC21), 파일을 옮기거나 쪼갠 뒤 안 고친 머리 주석(RC1 · RC2 · RC24).
- 열린 PR 과 파일이 겹친다: #506 은 여덟 파일(loop · reference · dispatch_reference · peer_notice · decompose_surface · end_gates · epic_conductor_skill · epic_handoff), #507 은 다섯, #508 은 end_gates, #497 은 human_gate · job_results. OQ2 의 차례를 정할 때 이 파일들은 그 PR 뒤로 두는 것이 충돌이 적다.
~~~~

### 조사 21 — repo-researcher · R1 · 묶음 1
~~~~
구역 「spec-distill 테스트 3/4」 (`test_leader_seat.py` – `test_reviewing_brief_residue.sh`) 조사 보고.
읽기만 했다. 실행 도구가 없어 테스트를 돌리지 않았다. 「통과한다 · 깨진다」 는 모두 코드를 읽고 한 말이다.
레포 루트: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup`. 아래 `path` · `evidence` 는 이 루트 기준이고, 폴더 없이 적은 테스트 이름은 `plugins/spec-distill/tests/` 아래다.

```yaml
repo_claims:
  # --- 늘 통과하거나 라벨과 다른 것을 재는 단언 ---
  - id: RC1
    path: "plugins/spec-distill/tests/test_request_framing_entry.sh"
    anchor: "commands/request-framing.md 부재 단언(머리 :5 포함)"
    line: 43
    claim: "라벨은 `/intent-sync` 명령 파일이 없다는 것인데 재는 파일은 옛 이름 `commands/request-framing.md` 다. `commands/intent-sync.md` 를 새로 만들어도 통과한다. 같은 부재를 test_stale_terms.sh:290 이 이미 잰다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "plugins/spec-distill/commands/ 폴더 자체가 없다(Glob 0건) · plugins/spec-distill/tests/test_stale_terms.sh#L290"
    fix: "재는 경로를 commands/intent-sync.md 로 바꾸고, 옛 이름 부재는 test_stale_terms.sh 한 곳에 둔다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/tests/test_request_framing_entry.sh"
    anchor: "`^[1-5]\\. ` 개수 5"
    line: 77
    claim: "의도 맞추기 절차를 1–5번 줄 다섯으로 센다. 실제 절차는 여섯이라, 6번이 빠지거나 더 늘어도 통과한다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "plugins/spec-distill/skills/intent-sync/SKILL.md#L171-176(여섯 단계)"
    fix: "번호 줄을 모두 세어 지금 수와 견준다"
    size: 한줄
    held_by: "#490"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/tests/test_review_hook_removed.py"
    anchor: "TestHooksJson.test_no_stop"
    line: 313
    claim: "spec-distill 에 hooks/hooks.json 이 없어 바로 return 한다. 늘 통과한다. 파일 부재는 test_brief_review_meta.sh T18 이 이미 잰다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "레포의 hooks.json 은 셋뿐이고 plugins/spec-distill 아래에는 없다"
    fix: "이 테스트를 지운다(docs/removed-tests.md 기록 · 승인 필요)"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/tests/test_reviewing_brief_residue.sh"
    anchor: "「degrade 원장」 바이트 동일 단언"
    line: 486
    claim: "「degrade 원장」 이라며 옛 자리 `.claude/spec-distill/<sid>/state.local.md` 를 심고 그대로인지 잰다. 지금 degrade 원장은 payload 옆 상태 파일이라, 라벨이 말하는 원장은 이 단언이 지키지 않는다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "같은 파일 :476-477(P6) · :745-749(M3)가 지금 자리를 쓴다. state.local.md 는 산 코드에서 interview_state.py · ledger_sweep.py 가 옛 기록으로만 다룬다"
    fix: "심는 파일을 지금 상태 파일로 바꾸거나, 라벨을 「옛 기록을 건드리지 않는다」 로 고친다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC5
    path: "plugins/spec-distill/tests/test_r2_bypass_residue.py"
    anchor: "2026-10-17-shared-review-engine-devices-design.md `## 미룸` 행"
    line: 30
    claim: "끝난 설계문서의 `## 미룸` 행 글자를 문다(:30, :181-189, :253-256, :355-358, :397-401). 그 문서를 archive 로 옮기면 실패하지 않고 SkipTest 로 조용히 빠진다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "docs/testing.md — 글자 확인은 모델이 읽고 따르는 글만 대상이고 설계 기록은 대상이 아니다"
    fix: "설계문서를 무는 단언을 지운다. 문서를 옮기는 일보다 먼저 한다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC6
    path: "plugins/spec-distill/tests/test_no_wall_clock.sh"
    anchor: "금지 토큰 부재 스캔"
    line: 42
    claim: "부재만 재고 토큰의 양의 짝이 없다. 훑는 파일이 있다는 짝은 있지만, 토큰 식이 깨져 아무것도 못 찾게 돼도 통과한다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "docs/testing.md — 「없어야 한다」 에는 양의 짝을 둔다"
    fix: "금지 토큰을 심은 글에서 식이 잡는지 보는 줄 하나를 더한다"
    size: 한줄
    held_by: 없음
    확신: 낮음

  # --- 머리 주석 · 인용이 지금과 다름 ---
  - id: RC7
    path: "plugins/spec-distill/tests/test_rereview_cap_consistency.sh"
    anchor: "머리 — 「엔진 상수 docreview_state.py REREVIEW_CAP」"
    line: 10
    claim: "머리는 상수의 자리를 docreview_state.py 라 하고 어떤 락도 대조하지 않는다고 적었다. 실제 단언(:35, :83)은 docreview_config.py 의 DEFAULTS 를 잰다. :107 · :119 의 `REREVIEW_CAP = [0-9]+` 는 맞는 자리가 없고, :51 「이 둘은」 의 목록은 셋이며, :24 「자리 셋」 가운데 README 는 자리가 둘이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/docreview/scripts/docreview_state.py#L59 `REREVIEW_CAP = _cfg.DEFAULTS[\"rereview_cap\"]` · shared/docreview/scripts/docreview_config.py#DEFAULTS · plugins/spec-distill/README.md#L96"
    fix: "머리를 지금 자리로 고치고 맞는 데 없는 어휘를 뺀다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC8
    path: "plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh"
    anchor: "CLAUDE.md 「denylist 단독 금지」"
    line: 42
    claim: "CLAUDE.md 의 규칙이라며 인용한 문구가 지금 CLAUDE.md 에도 docs 에도 없다. :130-132 의 양성 대조는 CHANGELOG 에 `spec-write-validator` 가 남아 있어야 통과한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "CLAUDE.md 전문에 문구 없음 · docs/testing.md 는 CHANGELOG 를 확인 대상에서 뺀다"
    fix: "인용을 지우고 까닭을 그 자리에 한 줄로 적는다. 양성 대조는 심은 글로 바꾼다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC9
    path: "plugins/spec-distill/tests/test_overdesign_rubric.sh"
    anchor: "줄번호 인용 세 곳(:158 · :200 · :248)"
    line: 200
    claim: "다른 파일의 줄번호 인용이 낡았다. :200 의 run_docreview_codex_reviewer.sh:434 는 지금 442 부근, :248 의 docreview_state.py:861 은 지금 울타리 계산 함수, :158 의 test_docreview_profiles.sh:47-57 은 지금 40–49 다. 머리 :8-9 는 없앤 상한 이야기라 지금 재는 것과 무관하다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/docreview/scripts/docreview_state.py#L861 부근은 울타리 계산 함수다"
    fix: "줄번호 대신 함수 · 변수 이름으로 가리킨다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC10
    path: "plugins/spec-distill/tests/test_proceed_gate_adopters.sh"
    anchor: "머리 — 「리포 전체에 둘뿐이고」"
    line: 7
    claim: "머리가 인용하는 두 문장(spec-review AC19 「기계적 검증 앵커가 거기 산다」, 정본의 「각 skill 표면에 …」)이 지금 그 파일들에 없다. 「세 번째 채택자가 나와야」(:185-189)라 하지만 intent-sync 가 이미 셋째다. :31 · :171 의 「옵션 ①」 도 없어진 번호다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "채택자 셋 — plugins/spec-distill/skills/context-build/references/finishing.md · skills/intent-sync/SKILL.md · skills/spec-review/SKILL.md"
    fix: "머리를 「채택자 셋을 잰다」 로 줄여 쓴다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC11
    path: "plugins/spec-distill/references/proceed-gate.md"
    anchor: "「세 번째 skill 이 채택하면」"
    line: 156
    claim: "정본(:150-174)은 채택자에게 재는 항목을 넷이라 적는데, 테스트는 다섯째(정본을 읽으라는 Read 줄)도 요구한다. 「세 번째 skill 이 채택하면」 도 이미 일어난 일이다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_proceed_gate_adopters.sh#L209-214"
    fix: "정본에 다섯째 항목을 적고 미래형 문장을 지운다"
    size: 작음
    held_by: 없음
    확신: 중간
  - id: RC12
    path: "plugins/spec-distill/tests/test_research_claims_contract.sh"
    anchor: "「네 dispatch 에 배달」 · 「슬롯이 SKILL.md 2 · steelman.md 1」"
    line: 4
    claim: "머리는 네 곳, :10 은 2+1, :89 는 세 곳이라 적었는데 실제 단언은 SKILL.md 4 + steelman.md 1, 모두 다섯이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 :95-103"
    fix: "수를 빼고 「계약을 싣는 dispatch 마다」 로 쓴다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/tests/test_research_agents_frontmatter.sh"
    anchor: "머리 「두 agent 를 한 루프로 잰다」"
    line: 2
    claim: "지금 재는 agent 는 셋이다(repo-researcher · saturation-judge · open-researcher)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 :102 · :110 · :162"
    fix: "머리의 수를 고치거나 뺀다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC14
    path: "plugins/spec-distill/tests/test_parallel_recommend_docs.sh"
    anchor: "라벨 「PG: 56행 새 문장」"
    line: 73
    claim: "실패 라벨이 proceed-gate.md 56행이라 하지만 그 문장은 지금 62행이다. :38 · :51 · :138-139 는 옮기는 일을 확인하던 일회성 부재 단언이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/references/proceed-gate.md#L62"
    fix: "라벨에서 줄번호를 뺀다"
    size: 한줄
    held_by: 없음
    확신: 높음

  # --- 끝난 일을 지키는 테스트 ---
  - id: RC15
    path: "plugins/spec-distill/tests/test_r2_bypass_residue.py"
    anchor: "seed_provenance.py marks · seed_review_log.py 하위 명령 다섯"
    line: 1
    claim: "부르는 곳이 없는 하위 명령을 시험한다: `seed_provenance.py marks`, `seed_review_log.py` 의 `log` · `append-verbatim` · `one-line` · `user-quotes` · `check-drops`. 테스트 · CHANGELOG 밖의 명령줄 호출은 `seed_provenance.py classify` 하나뿐이다. 두 모듈의 함수는 다른 스크립트가 import 하므로 모듈째로는 죽지 않았다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 중간
    evidence: "plugins/spec-distill/skills/context-build/references/seed-input.md#L52(classify). 이름으로 보아 같은 명령을 시험하는 옆 구역 파일(그쪽 확인 필요): test_seed_provenance.sh · test_seed_review_log.sh · test_seed_trust_boundary.sh · test_seed_cut_table.sh · test_seed_grammar_crosscheck.py"
    fix: "하위 명령을 걷을지 먼저 정하고, 걷으면 스크립트와 테스트를 같은 PR 에서 지운다"
    size: 큼
    held_by: "#487"
    확신: 높음
  - id: RC16
    path: "plugins/spec-distill/tests/test_request_framing_entry.sh"
    anchor: "옛 산출물 이름(seed · audit) 단언과 compression.md 「확정 표시와 마지막 문단」 절"
    line: 63
    claim: "지금 의도 맞추기가 만들지 않는 seed · audit 의 이름과 절차를 문다(:63-67, :73, :91, :132-133). test_request_framing_open.sh:47-49 · :54 는 채우는 단계가 없는 interview-seed-audit-template.md 를 문다. 그래서 옛 글을 걷으려면 이 테스트들이 먼저 막는다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 중간
    evidence: "plugins/spec-distill/skills/intent-sync/SKILL.md#L255(seed · audit 를 만들지 않는다) · #L84-92(옛 이름 번역 목록) · plugins/spec-distill/references/compression.md#L17-23 · #L56 · #L65 · plugins/spec-distill/templates/interview-seed-audit-template.md#L11(아직 현재형 안내)"
    fix: "옛 seed 읽기를 걷는 일과 함께 단언 · 템플릿 · compression 절을 같이 지운다"
    size: 중간
    held_by: "#487"
    확신: 중간
  - id: RC17
    path: "plugins/spec-distill/tests/test_probe_sweep_residue.sh"
    anchor: "머리의 스윕 이력과 양성 대조 :119-131"
    line: 37
    claim: "v0.38.0 에서 끝난 스윕이 빠짐없었는지 재던 테스트다. 머리의 「픽스처 61건」 은 지금 79건이고 「삭제 대상」 이라 적은 test_probe_budget.sh 는 이미 없다. 양성 대조는 픽스처와 CHANGELOG 에 죽은 `probe_count` 류가 남아 있어야 통과하므로, 그 찌꺼기를 치우면 실패한다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "test_probe_budget.sh 는 레포에 없다. 이름은 이 파일의 주석에만 남아 있다"
    fix: "테스트를 지운다(기록 · 승인 필요). 남기려면 양성 대조를 심은 글로 바꾸고 이력을 줄인다"
    size: 작음
    held_by: 없음
    확신: 중간
  - id: RC18
    path: "plugins/spec-distill/tests/test_ledger_sweep.py"
    anchor: "OldGcIgnoresDocreviewTest"
    line: 381
    claim: "옛 커밋에 못박은 일회성 비교가 셋 있다. (1) 여기 :17 · :381-420 은 9b7a5e07 의 옛 GC 스크립트를 꺼내 그 옛 코드가 .docreview 를 안 지우는지 잰다. (2) test_ledger_root.sh:243-263 은 d433cd3b 의 state_path.py 출력과 지금을 견준다. (3) test_review_hook_removed.py:60 은 c7b4f580 을 기준으로 쓴다. 첫째는 지금 코드를 바꿔도 결과가 거의 안 변한다. 셋 다 그 커밋이 없는 얕은 클론에서는 실패한다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "옛 GC(spec-distill-gc.py)는 이미 지워져 지금 트리에 없다"
    fix: "(1)은 지운다. (2)(3)은 기대값을 테스트 안에 글자로 옮기거나 지운다"
    size: 중간
    held_by: 없음
    확신: 중간
  - id: RC19
    path: "plugins/spec-distill/tests/test_review_hook_removed.py"
    anchor: "별칭 금지 목록 · 주석 「(b) 세 자리에서만」"
    line: 255
    claim: "끝난 Stop 훅 제거의 잔존 스캔이다. `구조 검증` · `자동 dispatch` · `mandate` · `born` 같은 일반 낱말을 배포 파일 전체에서 계속 금지해, 무관한 글도 걸릴 수 있다. :255 주석은 면제 자리가 셋이라 하지만 docstring :23-25 는 넷이다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "docstring 의 네 자리 — review_entry.py · test_review_entry.py · test_reviewing_spec_entry_fence.sh · README 은퇴 절"
    fix: "지운 파일 · 심볼 이름만 남기고 일반 낱말 금지는 뺀다"
    size: 중간
    held_by: 없음
    확신: 중간
  - id: RC20
    path: "plugins/spec-distill/tests/test_model_routing_docs.py"
    anchor: "ReviewModelGone · 로드맵 test_command 값"
    line: 113
    claim: "걷어낸 키 `review_model` 의 부재를 레포 전체에서 재고(:113-183), 옛 로드맵 하나의 머리말과 `test_command` 값까지 문다(:28, :145-176). 그 로드맵을 옮기거나 지우면 깨진다. :204-208 의 양성 대조는 자기가 넣은 글이 들어 있는지만 봐서 늘 참이다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/roadmap.md. 옆 구역 test_roadmap_migrate.py:21 · test_roadmap_model.py:23 도 같은 경로를 적고 있다"
    fix: "해결자가 옛 키를 거절하는 시험만 남기고 문서 전체 스캔과 로드맵 값 고정은 뺀다"
    size: 작음
    held_by: "#506 · #508(같은 파일을 만지는 PR, 이 결함을 고치는지는 확인하지 않음)"
    확신: 중간

  # --- 중복 ---
  - id: RC21
    path: "plugins/spec-distill/tests/test_request_framing_entry.sh"
    anchor: "cm_block / record-commit 펜스 실행(B1–B9)"
    line: 160
    claim: "의도 맞추기 기록 커밋 블록을 두 테스트가 따로 뽑아 돌린다. 겹치는 경우: 기록 하나만 커밋 · stage 된 다른 파일 보존 · 이미 커밋됨 · 기본 브랜치 거절 · detached HEAD 거절 · 의도 폴더 밖 거절."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_intent_sync_blocks.sh#L65-121"
    fix: "블록 실행은 test_intent_sync_blocks.sh 에 모으고, 여기만 있는 경우(origin 없음 · git 저장소 아님 · 훅 거절 · add 실패 · trunk)를 옮긴다"
    size: 중간
    held_by: "#488"
    확신: 높음
  - id: RC22
    path: "plugins/spec-distill/tests/test_plain_gate_templates.sh"
    anchor: "꺾쇠 자리표 규칙 단언"
    line: 66
    claim: "다음 단계 줄의 꺾쇠 자리표 규칙을 세 테스트가 잰다. 이 파일의 단락 번호는 ⑥ 다음이 ⑨ 다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_next_session_command.sh#L210-215 · plugins/spec-distill/tests/test_review_handoff_order.sh#L139 · #L347"
    fix: "한 곳만 남긴다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC23
    path: "plugins/spec-distill/tests/test_pm_interview_entry.sh"
    anchor: "commands/interview.md 부재"
    line: 20
    claim: "같은 부재를 test_stale_terms.sh:289 가 잰다. :23 은 라벨이 「re-entry 참조 보존」 인데 `context-build` 낱말이 있는지만 본다. 파일 이름도 옛 skill 이름이다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_stale_terms.sh#L289"
    fix: "부재 단언을 빼고, 남는 단언은 context-build 진입 테스트로 옮긴다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC24
    path: "plugins/spec-distill/tests/test_review_handoff_order.sh"
    anchor: "로드맵 에픽 문단 등호 고정(:281-286) · WANT 스무 문장(:102)"
    line: 281
    claim: "약 1,400자 문단 전체를 등호로 고정하면서 :243-280 이 같은 문단의 조각을 또 문다. :366-372 는 지운 옛 글자의 부재를 20여 개 잰다. 모델 등급 다섯 문장은 test_model_routing_docs.py · test_end_gates.sh 와 셋이 같은 글자를 문다(:80 · :109 주석이 스스로 밝힘). 문장 하나를 고치면 여러 테스트가 함께 깨진다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 중간
    evidence: "docs/testing.md — 모델이 따르는 글의 가장 짧은 낱말만 확인한다"
    fix: "문단 등호 고정과 옛 글자 부재를 빼고 핵심 낱말만 남긴다. 모델 등급 문장은 한 테스트에만 둔다"
    size: 중간
    held_by: "#506 · #508(같은 파일을 만지는 PR, 이 결함을 고치는지는 확인하지 않음)"
    확신: 높음

  # --- 테스트 규칙과 어긋난 글자 고정 · 손 목록 ---
  - id: RC25
    path: "plugins/spec-distill/tests/test_qg_review_reference.sh"
    anchor: "문장 전체 단언 · 옛 문장 부재 단언 · `# Ruling: 옛 문장 그대로`"
    line: 228
    claim: "문장 전체를 무는 단언과 걷어낸 옛 문장의 부재 단언이 수십 개다. 예: :18, :43, :61, :109, :148, :228-248, :266-282, :370, :402-407, :524. README 도 문다(:546-555, :756-759). :562 는 `sed -n 7p` 로 줄번호를 고정한다. `# Ruling:` 주석의 줄번호도 어긋난 곳이 있다(:530 은 「:544 음성」 이라 하지만 실제는 :534). test_qg_review_readable.sh 도 같은 방식이다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "docs/testing.md — 가장 짧은 낱말만, README · CHANGELOG 는 대상 아님"
    fix: "옛 문장 부재와 README 단언을 빼고, 남는 것은 명령 이름 · 판정 줄 같은 짧은 낱말로 줄인다"
    size: 큼
    held_by: "#506(두 파일을 고치는 열린 PR, 이 결함까지 다루는지는 확인하지 않음)"
    확신: 중간
  - id: RC26
    path: "plugins/spec-distill/tests/test_repo_literals.sh"
    anchor: "TARGETS"
    line: 21
    claim: "대상이 손으로 적은 목록이라 뒤에 생긴 리더 쪽 스크립트가 빠져 있다: qg_review_state/file/archive, lookout_*, conductor_state, job_guard, job_results, owner_record 등. 일부러 뺀 것인지는 파일에 적혀 있지 않다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/ 의 실제 파일 목록"
    fix: "목록을 폴더에서 뽑고 뺄 것만 까닭과 함께 적는다"
    size: 작음
    held_by: "#506(같은 줄에서 relay-checker 를 뺀다)"
    확신: 낮음
unanswered: "아래 「못 본 것」 의 파일은 여섯 물음에 끝까지 답하지 못했다. 테스트를 돌리지 않아 지금 통과 여부도 확인하지 못했다."
```

## 못 본 것

- **앞부분이나 일부만 읽음**
  - `test_leader_seat.py`(낱말 검색만), `test_leader_seat_e2e.sh`(1–90), `test_merge_check.sh`(1–110)
  - `test_merged_pr_range.py`(1–70), `test_model_tier.py`(1–110), `test_qg_review_file.py`(1–80)
  - `test_repo_defaults.py`(131–439 빼고 읽음)
  - `test_qg_review_state.py`(1–90), `test_qg_review_state_sweep.py`(1–140)
  - `test_raw_source.py` · `test_raw_source_text.py` · `test_record_source.py` · `test_merge_prep.py`(각 1–90)
  - `test_merged_by_pr.py` · `test_parallel_recommend.py`(각 1–60)
- **본문을 읽지 않음(낱말 검색만)**: `test_lookout_collect.py`, `test_lookout_epics.py`, `test_lookout_github.py`, `test_lookout_sessions.py`
- 위 두 묶음은 거의 다 스크립트를 실제로 돌리는 동작 테스트다. 시험하는 스크립트가 `plugins/spec-distill/scripts/` 에 있는 것은 확인했다. 읽은 범위에서 결함은 찾지 못했지만 「결함 없음」 으로 읽지 말 것.
- **`# guards:`**: 끝까지 읽은 파일에서는 가리키는 경로가 모두 있고 빈 글롭은 없다. guards 머리가 없는 `.sh` 는 `test_ledger_wiring`, `test_qg_review_reference`, `test_research_agents_frontmatter`, `test_repo_defaults_git`, `test_leader_seat_e2e`, `test_merge_check` 다. 머리가 꼭 있어야 하는지는 판정하지 않았다.
- **끝까지 읽고 실을 결함이 없던 파일**
  - `.sh`: `test_legacy_literals`, `test_open_research`, `test_raw_source_profiles`, `test_raw_source_downstream`, `test_record_input_wiring`, `test_readme_sync`, `test_qg_review_state_locks`, `test_ledger_wiring`, `test_repo_defaults_git`, `test_resume_candidate_names`, `test_reviewing_brief_critic_select`
  - `.py`: `test_legacy_names`, `test_legacy_forms`, `test_ledger_marker`, `test_lookout_doc`, `test_plugin_tag`, `test_review_entry`, `test_qg_review_state_walk`
  - `test_next_session_command.sh` 는 RC22 의 중복 상대로만 나온다.

## 이 구역 한눈에

- 재는 대상이 통째로 사라진 테스트 파일은 읽은 범위에 없다. 문제는 끝난 일을 지키는 단언(RC15–RC20)과 문장 전체를 고정한 글 테스트(RC24 · RC25)에 몰려 있다. `harm: 높음` 은 없다.
- 늘 통과하거나 라벨과 다른 것을 재는 단언은 RC1–RC6 이고, 대부분 한 줄이나 작은 고침이다.
- 이미 이슈가 잡은 것은 RC2(#490), RC15 · RC16(#487), RC21(#488)이다. RC20 · RC24 · RC25 · RC26 의 파일은 PR #506 · #508 이 만지고 있어 순서를 맞춰야 한다.
~~~~

### 조사 22 — repo-researcher · R1 · 묶음 1
~~~~
구역 「spec-distill 테스트 4/4」 보고. 레포 루트는 /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup 이고, `path` 칸은 계약대로 repo 상대경로다. 읽기와 검색만 했고 테스트는 하나도 돌리지 않았다. 「늘 통과한다」 는 말은 모두 코드를 읽고 한 판단이다. 아래에서 `T/` 는 `plugins/spec-distill/tests/` 다(claim · evidence 안에서만).

```yaml
repo_claims:
  # ── 산 코드 · 큰 묶음 ──
  - id: RC1
    path: "plugins/spec-distill/scripts/seed_review_log.py"
    anchor: "CLI user-quotes · check-drops · log · one-line · append-verbatim"
    line: 13
    claim: "의도 맞추기가 seed 를 만들지 않게 된 뒤(PR #475) seed_review_log.py 의 CLI 다섯과 seed_provenance.py 의 marks(--fix 포함)를 부르는 skill · reference 가 없다. seed_review_log.py docstring L13-25 는 없는 절차를 현재형으로 말한다. 이 죽은 명령을 재는 테스트: T/test_seed_review_log.sh(345줄 거의 전부) · T/test_seed_trust_boundary.sh(일부) · T/test_seed_provenance.sh(marks 절) · T/test_seed_grammar_crosscheck.py · T/test_seed_cut_table.sh(marks) · T/test_seed_body_placeholder.py(test_marks) · 구역 밖 T/test_r2_bypass_residue.py L129 · 199 · 392."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 중간
    evidence: "references/compression.md:65 「지금 의도 맞추기는 seed 를 만들지 않는다」. 남은 언급은 자기 docstring · compression.md · templates/interview-seed-audit-template.md L33 · 40 · 42 · 69 · 테스트뿐"
    fix: "명령과 그 테스트를 함께 지운다. 살릴 것: seed_provenance.py classify(seed-input.md:52 가 부름)와 라이브러리 함수(read_audit_text · heading_structure · section_body · separator_lines · AUDIT_HEADINGS · fold_for_match 등 — raw_source · record_source · build_brief_bundle · check_verbatim_coverage · team_write · seed_body 가 import). ENGINE_LINE_RE 는 shared/tests/fixtures/docreview/ac15_forge.py 가 쓴다"
    size: 큼
    held_by: "없음"
    확신: 중간   # 「부르는 곳 없음」 은 높음, 지워도 되는지는 중간
  - id: RC2
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "cmd_migrate · migrated_text"
    line: 535
    claim: "migrate 하위 명령(L15 · 535 · 585 · 679 · 713)을 부르는 skill · reference · 도구가 없다. README 와 T/test_roadmap_migrate.py(249줄)만 함께 산다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "언급은 README.md L193(설명) · CHANGELOG L1702 · 테스트뿐. README 를 보고 사용자가 손으로 부를 수는 있다"
    fix: "옛 형식 로드맵을 옮길 일이 더 있는지 정하고, 없으면 명령 · README 줄 · 테스트를 함께 지운다"
    size: 중간
    held_by: "없음"
    확신: 중간

  # ── 이빨이 빠진 단언 ──
  - id: RC3
    path: "plugins/spec-distill/tests/test_roadmap_status.sh"
    anchor: "M3=\"$T/mut3\"; mkdir -p \"$M3\"; cp …"
    line: 1114
    claim: "mut3 변이 사본 목록에 holder_history.py 가 없다. team_status.py 가 맨 위에서 import 하므로 사본은 import 에서 죽고, 「받는 곳 없는 미룸」 경고가 없다는 부재 단언(L1113-1120)은 변이와 무관하게 통과한다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "같은 파일 L1060 의 $M 사본 목록에는 holder_history.py 가 있다 · scripts/team_status.py L17 import"
    fix: "두 사본 목록을 하나로 묶고, 사본이 정상으로 돌았다는 양의 짝(rc · 보고 머리)을 더한다"
    size: 작음
    held_by: "없음"   # .claude/survey-2026-12-23/prs/497.md:106 이 「있던 것」 이라 언급만 함
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/tests/test_stage_read_budget.sh"
    anchor: "기준 1523 · 1587"
    claim: "단계별 읽기 줄 수 상한의 기준이 skill 을 가르기 전 값이다. 지금 값은 intent-sync 375줄, context-build 660+708=1368줄, roadmap-draft 258+243=501줄이라 의도 맞추기 · 로드맵 잡기 상한은 서너 배로 늘어야 붉어진다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "더 촘촘한 상한이 이미 있다: T/test_intent_sync_wrap.sh:30(500줄) · T/test_conducting_interview_stage.sh:617 SKILL_LINE_CAP=668(L618 · L664 에서 두 번 잼)"
    fix: "지우거나 지금 값 기준으로 다시 잡는다"
    size: 작음
    held_by: "없음"   # 가까운 일: 로드맵 2026-12-23-skill-size-compaction(#505 는 머지됨)
    확신: 높음
  - id: RC5
    path: "plugins/spec-distill/tests/test_team_docs.py"
    anchor: "FLOOR = (8, 21, 0) · FORMAT_FLOOR = (8, 15, 0) · version_problems"
    line: 416
    claim: "플러그인 판의 바닥을 재는데 지금 판이 13.5.1 이라 늘 통과하고, 고정된 옛 CHANGELOG 절의 글자도 함께 문다(L416-480). T/test_roadmap_draft_skill.sh L284-293(「판이 9.0.0 이상」 · CHANGELOG 9.0.0 절)도 같은 꼴이다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "plugins/spec-distill/.claude-plugin/plugin.json version 13.5.1 · docs/testing.md(CHANGELOG 는 사람만 읽는 글이라 대상이 아님)"
    fix: "바닥 · 옛 절 단언을 지운다. 남길 값은 「지금 판의 CHANGELOG 머리가 있다」 하나"
    size: 작음
    held_by: "없음"   # #495 · #497 이 test_team_docs.py 를 바꾸는 중이라 충돌 주의
    확신: 높음
  - id: RC6
    path: "plugins/spec-distill/tests/test_stage_split.sh"
    anchor: "interview-pr:begin · interview-merge:begin"
    line: 49
    claim: "끝난 이름 바꾸기의 옛 표지 둘의 부재를 잰다(L49-57). 되돌아올 길이 없고, 같은 낱말은 T/test_stage_words.sh 의 STAGE 정규식이 이미 전역으로 잰다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_stage_words.sh#STAGE"
    fix: "옛 표지 줄을 뺀다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "plugins/spec-distill/tests/test_state_path.sh"
    anchor: "rm -f \"$D\"/2026-10-15-t-*interview*"
    line: 115
    claim: "파일 이름이 context 로 바뀐 뒤 맞는 파일이 없는 정리 줄이다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "같은 테스트가 만드는 파일 이름은 context 꼴이다"
    fix: "글롭을 지금 이름으로 고치거나 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "plugins/spec-distill/tests/test_team_status_stub.sh"
    anchor: "이 판은 …단계를 계산하지 않는다"
    line: 115
    claim: "단계를 세지 않던 임시 판의 멈춤 글이 없는지를 잰다(L115 · L164). 그 임시 판은 끝났고 파일 이름의 _stub 도 옛 뜻이다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "scripts/team_status.py 가 지금은 단계를 센다. 양의 짝은 같은 파일의 다른 단언이 갖는다"
    fix: "두 부재 단언을 빼고, 남는 단언은 test_team_status.sh 로 옮기거나 파일 이름을 바꾼다"
    size: 작음
    held_by: "없음"
    확신: 중간

  # ── 주석 · 메시지가 사실과 다름 ──
  - id: RC9
    path: "plugins/spec-distill/tests/test_reviewing_brief_skill.sh"
    anchor: "막지 않는 것을 막는다고 믿게 만드는 선언은 없는 것보다 나쁘다(CLAUDE.md)"
    line: 299
    claim: "지금 CLAUDE.md 에 없는 규칙을 「(CLAUDE.md)」 로 인용한다. L75 는 실패 메시지라 테스트가 붉어지면 모델이 읽는다. 구역 밖 같은 꼴: T/test_handoff_kill_switch.sh:11 · T/test_check_brief.sh:369 · T/test_conducting_interview_stage.sh:94 · T/test_no_write_matcher_hooks_repo.sh:42."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "CLAUDE.md 전문(원칙 · Git Workflow · 플러그인 · 글)에 cost_class · loud-degradation · graceful degradation · denylist 규칙이 없다"
    fix: "인용 표시를 빼고 이유만 남긴다. 규칙이 다른 문서에 살아 있으면 그 문서를 가리킨다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "plugins/spec-distill/tests/test_steelman_builder_scope.sh"
    anchor: "skills/context-build/SKILL.md 가 아직 alternative_statement 를 이름으로 부르고 있어"
    line: 80
    claim: "옛 토큰 세 개의 부재 단언(L83-86)이 근거로 드는 회귀 경로가 더는 없다. L28 · 78 · 93 · 99 · 111 의 옛 어휘 부재도 같은 성격이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins 전체에서 alternative_statement 는 이 테스트 파일에만 있다"
    fix: "주석과 세 토큰 부재 단언을 뺀다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC11
    path: "plugins/spec-distill/tests/test_stale_terms.sh"
    anchor: "Stop 훅의 발견으로 흡수됐다"
    line: 258
    claim: "지운 두 쓰기 훅의 책임을 Stop 훅이 받았다고 적었으나 이 플러그인에는 훅이 없다. L196 의 「README:50-62 가 이미 그 문체다(삭제 연혁)」 도 틀리다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/hooks/ 에 파일 없음 · README.md L417(Stop 훅은 3.0.0 에서 삭제) · README L50-62 는 지금 흐름 그림이고 연혁은 L410 대"
    fix: "두 주석을 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "plugins/spec-distill/tests/test_web_kill_switch.sh"
    anchor: "프로필 넷(generic·design-doc·seed·brief)"
    line: 89
    claim: "docreview 프로필을 넷이라 하고 seed 를 넣지만 지금은 셋이다(L89-92). L146 의 「표에 이미 있는 여섯 곳」 도 지금 expected_posture 표는 네 이름이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates 의 generic.md 와 plugins/spec-distill/references/docreview-profiles/ 의 brief.md · design-doc.md 뿐, seed.md 없음"
    fix: "개수와 목록을 빼고 「brief 만 web: true」 만 남긴다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/tests/test_reviewing_spec_residue.sh"
    anchor: "test_seed_gate_wiring.sh 의 residue_case 행렬"
    line: 10
    claim: "형제 락으로 가리키는 테스트가 지워졌다. L12-16 의 「형제의 펜스는 …」 비교도 대상이 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "docs/removed-tests.md L380(PR #475)"
    fix: "형제 비교 주석을 뺀다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC14
    path: "plugins/spec-distill/tests/test_reviewing_spec_disclosure.sh"
    anchor: "DEVBREW_SPEC_DISTILL_DISABLE"
    line: 12
    claim: "머리 주석은 이 은퇴한 전역 변수의 이름도 대는지 잰다고 하지만 본문에 그 단언이 없다. L7-9 의 「넷/셋」 개수도 여기 묶여 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "docs/removed-tests.md L21(PR #347) · switches.md L15"
    fix: "그 줄과 개수를 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC15
    path: "plugins/spec-distill/tests/test_roadmap_status.sh"
    anchor: "실데이터 AC2: 묶음 10개의 frontmatter"
    line: 1236
    claim: "라벨은 「묶음 10개」 라 하지만 재는 로드맵 폴더의 R*.md 는 15개다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/ 의 R1 · R2 · R2a · R3-R14"
    fix: "라벨에서 개수를 뺀다(RC20 을 하면 함께 사라진다)"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC16
    path: "plugins/spec-distill/tests/test_seed_review_log.sh"
    anchor: "여섯 제목"
    line: 29
    claim: "감사 파일 제목이 여섯이라고 하지만(L29 · L36) 지금은 일곱이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "scripts/seed_review_log.py#AUDIT_HEADINGS · templates/interview-seed-audit-template.md 의 ## 제목 일곱"
    fix: "개수를 뺀다(RC1 을 하면 함께 사라진다)"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC17
    path: "plugins/spec-distill/tests/test_steelman_builder_scope.sh"
    anchor: "test_brief_agents.sh:194의 E10 락"
    line: 55
    claim: "가리킨 줄번호가 틀리다. T/test_blind_spot_prober_frontmatter.sh L37 도 같다. 두 파일의 E10 단언 둘(상한 표현 · 병렬 금지)은 같은 정규식의 사본이고 재는 agent 만 다르다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "그 락은 지금 T/test_brief_agents.sh L261-266"
    fix: "줄번호 대신 락 이름으로 가리킨다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC18
    path: "plugins/spec-distill/tests/test_roadmap_write.sh"
    anchor: "R1 AC3: 옛 형식 create 의 나무가 변경 전과 바이트가 같다"
    line: 132
    claim: "sha256 핀을 템플릿이 바뀔 때마다 갈아 왔다(「기준 값 갱신」 주석 네 번). 「변경 전과 같다」 는 더 참이 아니고, 지금은 템플릿이 바뀌었다는 것만 알린다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 자리 L132-136 의 갱신 주석"
    fix: "해시 핀을 지우고 필요한 구조만 잰다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC19
    path: "plugins/spec-distill/tests/test_walk_docs.py"
    anchor: "test_old_templates_do_not_change"
    line: 81
    claim: "옛 커밋 3b4e582a 의 틀과 바이트로 견주지만, 틀을 고칠 때마다 replace 를 하나씩 얹어 맞춰 왔다. 이름과 달리 옛 틀은 바뀌어 왔고, 기준 커밋을 못 읽으면 건너뛴다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 함수 L81-105 의 MODEL_LINE · LEADER_LINE · REPORT_NOW · 「리더」 치환"
    fix: "커밋 견줌을 지우고 틀에 꼭 있어야 할 칸만 잰다"
    size: 작음
    held_by: "없음"   # #506 · #508 이 이 파일을 바꾸는 중. 이 함수를 고치는지는 확인하지 않음
    확신: 중간

  # ── 산 문서처럼 재는 옛 자료 · 선언과 본문이 갈라짐 ──
  - id: RC20
    path: "plugins/spec-distill/tests/test_roadmap_status.sh"
    anchor: "── 7. 실데이터 — 이번 일의 로드맵 · 묶음"
    line: 1146
    claim: "끝난 것으로 보이는 로드맵 2026-10-11-persistent-explore-pm-decompose 를 산 문서로 잰다(L1146-1260). L1240 은 겹침 결과 전체를 글자로 박았고, 옛 skill 이름이 stale-terms 락에 걸리지 않게 문자열을 쪼개 적었다(pm-\"\"interview). 같은 로드맵을 읽는 곳: T/test_roadmap_migrate.py:21(LiveRoadmap) · T/test_roadmap_render.py:20(골든 견본 구실은 있음) · T/test_roadmap_model.py:23 · T/test_model_routing_docs.py:28(뒤 둘은 구역 밖, 이름만 확인)."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 낮음
    evidence: "로드맵 파일에서 닫힘 표시를 찾지 못했다. 닫혔다는 근거는 사용자 메모리 한 줄(「앞단 로드맵 · 후속 수리 #337 둘 다 닫힘」)뿐"
    fix: "작은 고정 견본으로 바꾸거나, 합성 재료로 이미 재는 성질이면 절째 지운다"
    size: 중간
    held_by: "없음"   # #507 이 test_roadmap_status.sh 를 바꾸는 중
    확신: 중간
  - id: RC21
    path: "plugins/spec-distill/tests/test_seed_input_provenance.sh"
    anchor: "# guards: … scripts/seed_review_log.py"
    line: 2
    claim: "# guards: 와 --emit-scanned(L15)는 seed_review_log.py 를 읽는다고 하지만 본문은 읽지도 돌리지도 않는다. L11 CI · L12 IV 는 같은 context-build SKILL 을 가리키는 두 변수다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "docs/removed-tests.md L212(PR #375 가 그 단언을 지웠다)"
    fix: "선언에서 그 경로를 빼고 변수를 하나로 합친다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC22
    path: "plugins/spec-distill/tests/test_roadmap_draft_skill.sh"
    anchor: "# guards:"
    line: 2
    claim: "guards 와 --emit-scanned 는 skills · references 만 선언하는데 본문은 README · CHANGELOG · plugin.json · scripts 도 읽는다. 그 파일들만 바뀌면 이 테스트가 후보에서 빠질 수 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "같은 파일 L284-293 · shared/test-selection/compute-test-scope-candidates.py(첫 선언 줄로 후보를 고른다)"
    fix: "RC5 로 README · CHANGELOG 단언을 뺀 뒤 남는 경로를 선언에 더한다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  # ── 중복 ──
  - id: RC23
    path: "plugins/spec-distill/tests/test_seed_at_path_handoff.sh"
    anchor: "압축 꼴 부재 단언"
    line: 99
    claim: "압축 꼴 부재(L99 · 100 · 135 · 136 · 137 · 151 · 153 · 181 · 185 · 229 · 233)를 T/test_stale_terms.sh V15(L403-423)가 전역으로 이미 잰다. L188-192 · 203-206 · 241-243 은 지운 긴 문장의 부재다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_stale_terms.sh#V15"
    fix: "V15 만 남기고 이쪽 부재 단언을 지운다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC24
    path: "plugins/spec-distill/tests/test_saturation_reference.sh"
    anchor: "판정자 조건 · 판정자 투입 · 다시 묻지 않는다 · interview_round"
    line: 161
    claim: "네 옛말의 부재(L161-163)는 T/test_stale_terms.sh V13 · V8 · V7b 가 전역으로 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_stale_terms.sh#V13 · V8 · V7b"
    fix: "세 줄을 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC25
    path: "plugins/spec-distill/tests/test_roadmap_write_check.py"
    anchor: "test_table_defect_stays_unknown_after_ok_risk · test_unreadable_table_unknown"
    line: 215
    claim: "두 테스트가 같은 입력으로 같은 줄을 잰다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "같은 파일 L215 와 L222"
    fix: "하나를 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC26
    path: "plugins/spec-distill/tests/test_session_fixture.py"
    anchor: "test_identifier_keys_pass_and_the_fixtures_are_clean · test_every_string_is_a_placeholder_or_a_fixed_word"
    line: 68
    claim: "픽스처가 깨끗하다는 같은 확인을 두 번 한다(L68-71 · L85-87). T/test_session_record.py 의 test_unlistable_projects_dir_is_not_missing(L62)과 test_unlistable_projects_dir(L68)도 겹친다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "각 파일의 두 함수 본문"
    fix: "각각 하나로 합친다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC27
    path: "plugins/spec-distill/tests/test_reviewing_spec_design_only.sh"
    anchor: "drafting-spec"
    line: 65
    claim: "drafting-spec 부재를 L65 와 L85 에서 두 번 잰다. L58-64 의 re-consensus · mode_b_violation · spec-mode 도 오래전 이름의 부재다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "같은 파일 L58-65 · L85"
    fix: "한 번만 남기고, 돌아올 길이 없는 옛 이름은 지운다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  # ── 옛 이름 ──
  - id: RC28
    path: "plugins/spec-distill/tests/test_roadmap_draft_skill.sh"
    anchor: "unset DEVBREW_SPEC_DISTILL_DISABLE"
    line: 15
    claim: "아무도 읽지 않는 은퇴 변수(일부는 DEVBREW_SPEC_DISTILL_DISABLE_BRIEF_REVIEW 도)를 테스트 머리에서 unset 한다. 구역 안: T/test_state_storage_e2e.sh:9 · T/test_status_split_brief_without_roadmap.sh:13 · T/test_workspace_invariance.sh:17. 구역 밖: T/test_ask_material_wiring.sh:27 · test_context_worktree_entry.sh:10 · test_control_plane.sh:10 · test_default_branch.sh:11 · test_finish_commit_roadmap.sh:11 · test_finish_pr_merge.sh:13 · test_interview_state_flow.sh:8 · test_ledger_wiring.sh:8 · test_resume_candidate_names.sh:16 · test_ledger_sweep.py:23."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "docs/removed-tests.md L21 · switches.md L15. 같은 줄의 DEVBREW_SKIP_HOOKS 는 review_entry.py:33 · shared/entry/entry_preflight.py:24 가 읽으므로 남긴다"
    fix: "은퇴 변수 이름만 뺀다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC29
    path: "plugins/spec-distill/tests/test_start_bundle.sh"
    anchor: "designer · writer 거절"
    line: 215
    claim: "걷은 역할 이름의 거절을 여러 테스트가 되풀이 잰다: T/test_team_sync.sh L271-275 · T/test_team_layout.py L60-62 · T/test_team_rules.py L68 · T/test_team_docs.py L390. 비슷한 지운 이름의 부재: T/test_team_files.py L275-276 · L326-329 · T/test_workflow_superpowers.py L87. 층이 달라 결함인지는 판단거리다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "같은 테스트들이 모르는 값(reviewer · boss 등)의 거절도 이미 잰다"
    fix: "역할 목록 검사 한 곳에만 남긴다"
    size: 작음
    held_by: "없음"
    확신: 낮음
  - id: RC30
    path: "plugins/spec-distill/tests/test_stale_terms.sh"
    anchor: "V10 지운 파일 목록 · V9 · V12 · V14"
    line: 241
    claim: "지운 파일 39개의 부재를 개수 핀과 함께 재고(L241-306), V9 · V12 · V14 도 오래전 어휘의 부재다. 목록은 늘기만 하는 구조다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "docs/removed-tests.md 가 지운 테스트를 이미 기록한다(그 밖의 파일은 아님)"
    fix: "오래된 항목을 내리는 기준을 정하고 줄인다"
    size: 작음
    held_by: "없음"
    확신: 낮음

  # ── 글자를 통째로 무는 단언 ──
  - id: RC31
    path: "plugins/spec-distill/tests/test_roadmap_status.sh"
    anchor: "README 문장 단언"
    line: 358
    claim: "사람만 읽는 README 문장을 글자로 문다(L358-360 · L2138-2152). 같은 꼴: T/test_stage_prose_trim.sh L164-165 · T/test_seed_at_path_handoff.sh L265-266 · 278 · T/test_superpowers_presence.sh L118-124 · T/test_state_dir_writes.sh L610-611 · T/test_team_files.py L72 · 75-76 · T/test_stage_words.sh 의 README 양의 짝."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "docs/testing.md — 글자로 무는 것은 행동을 정하는 문장만, README · CHANGELOG 는 대상이 아님"
    fix: "README 글자 단언을 지운다(이름 목록 대조처럼 어긋남을 잡는 것은 남긴다)"
    size: 작음
    held_by: "없음"   # #506 은 test_superpowers_presence.sh, #507 은 test_roadmap_status.sh 를 바꾸는 중
    확신: 중간
  - id: RC32
    path: "plugins/spec-distill/tests/test_team_docs.py"
    anchor: "Ruling: 옛 문장 그대로"
    line: 237
    claim: "references/team-files.md 의 긴 문장 여럿을 글자 그대로 물고(L237-274 등), 지운 문장의 부재도 많이 잰다(L98-100 · 174 · 178 · 185 · 191 · 233 · 241-244 · 390-392 · 406-407). 모델이 읽는 형식 정본이라 결함인지는 판단거리다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "docs/testing.md 의 「값 대비 비용」"
    fix: "행동을 정하는 줄만 남기고 짧은 낱말 단언으로 줄인다"
    size: 중간
    held_by: "없음"   # #495 · #497 이 같은 파일을 바꾸는 중
    확신: 낮음
  - id: RC33
    path: "plugins/spec-distill/README.md"
    anchor: "P21"
    line: 98
    claim: "P21 이라는 원칙 번호를 L98 · 119 · 136 · 156 에서 저마다 다른 뜻으로 풀어 쓴다(집행 없는 스위치 이름 / STATUS 의 secret / secret 기록과 untrusted input / 링크를 따라 쓰지 않기). T/test_web_kill_switch.sh L398 도 번호를 쓴다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "지금 CLAUDE.md 에 번호 붙은 원칙이 없다. 다른 문서에 번호 정본이 있는지는 찾지 않았다"
    fix: "번호를 빼고 뜻만 남긴다"
    size: 작음
    held_by: "없음"
    확신: 낮음
unanswered: "로드맵 2026-10-11-persistent-explore-pm-decompose 가 닫혔다는 표시는 레포 안에서 찾지 못했다. RC20 을 지워도 되는지는 이 확인에 달려 있다."
```

## 못 본 것
- 테스트 실행: Bash 가 없어 하나도 돌리지 않았다. RC3(mut3 사본이 import 에서 죽음)은 돌려 보면 바로 확인된다.
- 일부만 읽은 파일. 여기에는 못 찾은 결함이 있을 수 있다.
  - test_roadmap_status.sh: 2177줄 가운데 약 750줄을 읽고 나머지는 주석 · 부재 단언만 검색.
  - test_roadmap_write.sh · test_team_status.sh(973줄) · test_team_write.sh(2142줄): 주석 · 부재 단언 검색만.
  - test_team_results.py(442줄): 주석 · 함수 이름 검색만.
- docs/removed-tests.md 는 88행까지만 읽고 뒤는 검색으로 필요한 줄만 봤다.
- 심볼릭 링크인 테스트가 있으면 Glob 에 뜨지 않아 빠졌을 수 있다.
- 열린 PR 이 이 구역 파일을 바꾸는 것: #495(test_team_docs.py) · #497(test_team_docs.py · test_team_write.sh) · #506(test_superpowers_presence.sh · test_walk_docs.py · test_walk_table.py) · #507(test_roadmap_ontology.py · test_roadmap_status.sh · test_team_status.sh) · #508(test_walk_docs.py). 이 PR 들이 위 항목을 고치는지는 따로 대조하지 않았다.

## 이 구역 한눈에
- 읽은 파일의 `# guards:` 글롭은 모두 있는 파일에 맞는다. 선언과 본문이 어긋난 것은 둘(RC21 · RC22)이다.
- 가장 큰 것은 부르는 곳이 없는 seed 명령과 그 테스트 묶음(RC1), 검사가 헛도는 것은 mut3(RC3)이다.
- 나머지는 대부분 한줄 · 작음 크기의 옛 주석 · 옛 이름 부재 · 겹친 단언이라 한 PR 로 묶기 좋다. 다만 열린 PR 다섯과 파일이 겹친다.
~~~~

### 조사 23 — repo-researcher · R1 · 묶음 1
~~~~
레포 루트(절대경로): /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup — 아래 `path` 는 모두 이 루트 기준이다.
읽기 대조만 했다. 테스트는 한 번도 돌리지 않았다(Bash 없음).

```yaml
repo_claims:
  - id: RC1
    path: "shared/tests/fixtures/adjudication/block_disposition_good.py"
    anchor: "block_disposition_good.py"
    line: 1
    claim: "아무도 쓰지 않는 재료다. plugins · shared · tools · docs(archive · superpowers 제외)에서 이 이름을 부르는 곳이 없다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_review_hook_removed.py:83-84 — 짝이던 run_block_disposition_count.py 와 block_disposition_decoy.py 는 삭제 목록에 있고 good 파일만 빠져 남았다"
    fix: "파일을 지우고 그 삭제 목록에 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "shared/tests/test_adjudication_consumed.sh"
    anchor: "소비자 여섯 … 나머지 넷은 0/8·0/8·1/8·1/8"
    line: 32
    claim: "원장 소비자를 여섯이라 적지만 지금은 경로 넷 · 물리 파일 셋이다. 같은 자리: 이 파일 32-42행, tools/adjudication/check_consumed.py 13-19행. shared/tests/fixtures/adjudication/run_consumed.py 49 · 61행은 「다섯」이라 서로도 갈린다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "원장을 import 하는 것은 shared/docreview/scripts/docreview_route.py(두 플러그인이 링크) · synthesize_findings.py · synthesize_artifact_findings.py 뿐"
    fix: "숫자를 글에서 뺀다 — 락이 매 실행 consumers= 를 낸다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "shared/tests/test_adjudication_wiring.sh"
    anchor: "처분 앵커 17 개 중 .py 6 … human 6 · orchestrator 5"
    line: 26
    claim: "이 락이 못 재는 범위를 옛 숫자로 적는다. 지금 plugins/*/{skills,commands,agents} 의 앵커는 19개이고 .py 9 · orchestrator 10 · human 0 이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "**처분** 앵커 전수 — .py: artifact-critique 225·309, quality-pipeline 474·723, reviewing-brief 576·600·628, spec-review 498·526 / orchestrator: quality-pipeline 539, context-build 298·381·487·544, saturation 73, steelman 44, epic-conductor SKILL 140, merge-prep 119, qg-review 217"
    fix: "숫자를 빼고 「소비자가 .py 가 아닌 앵커는 못 잰다」만 남긴다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "tools/adjudication/check_wiring.py"
    anchor: "CLAUDE.md 의 요구(\"판정기가 항목을 버리면 센다\")"
    line: 92
    claim: "지금 CLAUDE.md 에 없는 규정을 CLAUDE.md 의 것으로 인용한다. 구역 안 자리: check_wiring.py 92·121·218·553행, test_adjudication_wiring.sh 32행(「CLAUDE.md 가 그 한계를 규정한다」), shared/adjudication/adjudication.py 111행과 test_adjudication_behavior.sh 177행의 「헌장」. 구역 밖 같은 뿌리: docreview_route.py 600·764·876·923행, shared/codex/detect_codex.sh 31·49행과 shared/tests/test_copy_of_contract.sh 1164행의 「CLAUDE.md:48」, shared/codex/runner_common.sh 65행, plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh 42행의 「denylist 단독 금지」."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "CLAUDE.md 는 원칙 한 항목 · Git · 플러그인 · 글 절뿐이고 48행이 없다. 처분 앵커 규칙은 docs/plugin-authoring.md 36-44행에 있으나, 흡수 · 강제 · degrade 를 세는 규정 문장은 docs/ 바로 아래 문서에서 찾지 못했다"
    fix: "인용을 지금 사는 자리(adjudication.py 머리의 처분 정의)로 바꾸거나 이유만 남긴다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "tools/adjudication/check_wiring.py"
    anchor: "TERMINAL_CONSUMERS — reviewing-spec/SKILL.md 가 consumer= 로 지목하지만"
    line: 228
    claim: "면제 사유가 없는 파일 reviewing-spec/SKILL.md 를 현재형으로 가리킨다(228 · 236행). 면제 자체는 아직 유효하고 사유 글자만 틀렸다. 테스트는 C6 인용 유무만 봐서 못 잡는다. shared/tests/fixtures/docreview/cases.sh 2393행 주석도 옛 이름을 쓴다. 29 · 537행은 과거 커밋 이야기다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "지금 파일은 plugins/spec-distill/skills/spec-review/SKILL.md(앵커 498 · 526행). quality-gates 쪽 docreview_route.py 를 consumer= 로 대는 앵커는 없다"
    fix: "이름을 spec-review · reviewing-brief 로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC6
    path: "tools/adjudication/check_wiring.py"
    anchor: "T6b — `docreview_route.py`의 아홉 자리"
    line: 27
    claim: "같은 파일이 면제 자리를 「아홉」(27 · 34 · 541-546 · 566행, _dedup_by_realpath docstring 356-359행)과 「열 자리」(155행)로 다르게 적는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "EXEMPT 의 docreview_route 항목 10 + dedup 1 = EXEMPT_BASELINE 11"
    fix: "개수를 주석에서 빼고 baseline 상수 하나만 둔다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "shared/tests/test_agent_input_slots.sh"
    anchor: "`commands/*.md` — 단일 `*` 다(`**` 아님)"
    line: 14
    claim: "14-21행이 commands/*.md 선언 꼴을 설명하지만 2행 # guards: 에 그 글롭이 없고 plugins/*/commands/ 도 없다. 같은 뿌리의 빈 글롭: check_slots.py _DISPATCH_GLOBS 둘째(126행), check_wiring.py derive_consumers 의 plugins/*/commands/**/*.md(618행)."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/*/commands/** Glob 0건"
    fix: "주석을 지운다. 글롭은 commands 를 다시 실을 계획이 없으면 함께 지운다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "shared/tests/test_agent_input_slots.sh"
    anchor: "실제로는 dispatch 가 Workflow JS 에 있는 agent 가"
    line: 86
    claim: "unmeasured 가 생기는 이유로 Workflow JS dispatch 를 든다(85-94행, fixtures/adjudication/run_slots.py 32-36행도 같다). 그런 agent 는 이제 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins 아래 *.js 0건, agent 15개 모두 md dispatch 가 있다. docs/removed-tests.md 280행이 .js 갈래 삭제(PR #408)를 적는다. unmeasured 가 실제로 0 인지는 실행하지 않아 모른다"
    fix: "이유를 「dispatch 를 찾지 못한 agent」로 일반화한다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC9
    path: "tools/adjudication/check_slots.py"
    anchor: "quality-gates:doc-recritic"
    line: 48
    claim: "스윕 주석이 옛 상태다. 「20 개 agent」(실제 15), 「steelman-builder 선언 슬롯이 다섯」(실제 7), 「brief/document/draft/seed」 계열(지금 brief · draft 슬롯 없음), 48-54 · 82-83행의 quality-gates:doc-recritic(지금 이름은 code-recritic)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/*/agents/*.md 15개 · steelman-builder.md 의 input_slots 7개 · plugins/quality-gates/agents/code-recritic.md"
    fix: "agent 이름은 고치고 스윕 숫자는 뺀다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "tools/adjudication/check_slots.py"
    anchor: "EXEMPT_SLOTS"
    line: 0
    claim: "슬롯 면제에는 낡음 검사가 없다. agent 나 슬롯이 사라져도 면제가 남고 테스트는 개수 상한만 본다(test_agent_input_slots.sh 117행). 지금 세 항목은 모두 실재한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "형제 tools/adjudication/check_wiring.py 의 EXEMPT 에는 stale_exempt() 가 있다"
    fix: "면제 키가 실재 agent · 슬롯인지 보는 단언을 더한다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC11
    path: "shared/tests/docreview_fixture_corpus.sh"
    anchor: "여섯 락 … 안 읽은 파일 일곱"
    line: 6
    claim: "골든 재료의 개수가 여러 자리에서 낡았다: 이 파일 6-15행(「여섯 락」 「일곱」), test_docreview_golden.sh 5 · 14 · 18 · 25 · 30행(「케이스 셋」 「6파일」 「일곱」), test_docreview_mutations.sh 30행(「일곱」), fixtures/docreview/capture_finalize_golden.sh 3 · 6행(「케이스 셋」), fixtures/docreview/cases_advice.sh 67행(「골든 12파일」)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "fixtures/docreview/golden/ 은 케이스 5 × 산출물 4 = 20 파일. 이 도출기를 부르는 락은 advice · anchor · ask · codex · gate_visibility · golden · intent · mutations · route · state 열"
    fix: "숫자를 빼고 「golden/ 전체」로 적는다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "shared/tests/fixtures/docreview/capture_finalize_golden.sh"
    anchor: "captured:"
    line: 92
    claim: "끝에 내는 captured: 개수가 fin.json 과 state.md 만 센다. gate.json · gate.txt 가 빠져 20개를 쓰고 10이라 알린다(코드로 읽음, 실행 안 함)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 스크립트가 케이스마다 산출물 넷을 쓴다"
    fix: "네 확장자를 모두 센다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC13
    path: "shared/tests/fixtures/docreview/cases.sh"
    anchor: "이 파일을 source 하는 모든 자리"
    line: 20
    claim: "공용 재료 머리의 소비자 목록이 실제보다 적다. cases.sh 는 여섯을 적지만 advice · ask · gate_plain · writer_trust_notice · mutations 도 source 한다. 같은 꼴: presence_corpus.sh 43행 「세 락」(실제 5), test_presence_corpus_behavior.sh 4행(구역 밖), adopter_derivation.sh 22-28행 둘(실제 3), fixtures/docreview/codex-stub.sh 2행 「test_docreview_codex.sh 전용」(quality-gates 테스트 둘도 씀)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "test_docreview_{advice,ask,gate_plain,mutations}.sh · test_writer_trust_notice.sh 의 source 줄; presence_corpus 는 test_brief_review_entry · test_compression_adopters · test_conducting_interview_stage · test_next_session_command · test_proceed_gate_adopters; codex-stub 은 plugins/quality-gates/tests/test_codex_prompt_untrusted_clause.sh · test_nofollow_write"
    fix: "소비자 열거를 지우고 계약만 남긴다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC14
    path: "shared/tests/fixtures/adjudication/consumed_partial.py"
    anchor: "`held` 만 읽는다 — 오늘의 프로덕션과 같은 모양"
    line: 2
    claim: "지금 프로덕션 소비자는 held 만 읽지 않는다. 락이 읽지 않은 필드 0을 요구한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/tests/test_adjudication_consumed.sh 의 unconsumed_total=0 단언"
    fix: "「일부 필드만 읽는 꼴」로 줄인다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC15
    path: "shared/tests/assert.sh"
    anchor: "리포의 모든 셸 테스트가 이것을 source 한다"
    line: 2
    claim: "모든 셸 테스트가 이 헬퍼를 쓰지는 않는다. ok()/no() 를 따로 정의한 테스트가 여덟이다. 같은 머리의 나머지 주장(.gitignore 17 · 20-21행, spec-distill 테스트 하나가 qg lib 를 source)은 지금도 참이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "project-init: test_no_write_matcher_hooks.sh · test_post_tool_use_branch.sh / quality-gates: test_git_derived_scope.sh · test_guards_coverage_bidirectional.sh · test_no_write_matcher_hooks.sh · test_precheck_retired.sh / spec-distill: test_brief_no_statement_cap.sh · test_no_write_matcher_hooks_repo.sh"
    fix: "문장을 「새 셸 테스트는 이것을 source 한다」로 고치거나 여덟을 옮긴다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC16
    path: "shared/tests/fixtures/seamprobe/MEASUREMENT.md"
    anchor: "`quality-gates`·`project-init` 두 훅이 실제로 쓰는 matcher 다"
    line: 24
    claim: "실측 기록이 지금 없는 훅을 현재형으로 말한다. hookprobe/MEASUREMENT.md 4행도 세 플러그인의 hooks.json 과 Write|Edit|MultiEdit matcher 를 현재형으로 적지만, 그쪽은 날짜가 붙은 리포트다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/*/hooks/ 는 project-init 하나뿐"
    fix: "두 문장에 「측정 당시」를 붙인다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC17
    path: "shared/tests/fixtures/hookprobe/hooks/hooks.json"
    anchor: "PostToolUse-NOMATCHER"
    line: 5
    claim: "hookprobe · seamprobe 를 실행하는 테스트는 없다. 손으로 재현하는 실측 도구이고, 테스트 하나가 두 hooks.json 을 면제 대상과 검사 하한 채우기로만 읽는다. 지우면 그 테스트가 깨진다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh 26행(면제) · 107-109행(하한 2 = project-init + seamprobe)"
    fix: "둘지 정한다. 지우려면 그 테스트의 면제 · 하한 · 양성 대조 3 을 함께 고친다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC18
    path: "shared/tests/test_docreview_mutations.sh"
    anchor: "case_AC21_unconsumed_counted · case_reraise_successor_immune_to_recritic"
    line: 296
    claim: "이 두 케이스는 행동 락(state · route)이 부르지 않고 변이 테스트(296 · 415행)에서만 돈다. 변이 테스트가 깨끗한 사본의 통과도 요구하므로 재지기는 한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "형제 case_escalated_unconsumed_counted 는 test_docreview_state.sh 가 부른다"
    fix: "두 케이스를 행동 락 목록에 더한다"
    size: 한줄
    held_by: "없음"
    확신: 중간
unanswered: "흡수 · 강제 · degrade 를 세는 옛 CLAUDE.md 규정이 다른 문서로 옮겨졌는지, 그냥 사라졌는지는 확정하지 못했다(docs 바로 아래와 proceed-gate.md 에서만 찾음)."
```

**문제 없음으로 확인한 것**
- `model-tier-sites.tsv` 19줄은 md 의 `subagent_type:` 자리 19개와 모두 맞는다. 열린 PR #506 이 8행을 지울 예정이다.
- 재료 고아는 RC1 하나다. `fixtures/docreview` · `fixtures/variant_of` · `fixtures/adjudication` 의 나머지는 모두 부르는 테스트가 있다.
- `cases*.sh` 의 케이스 함수는 RC18 의 둘을 빼고 모두 행동 락이 부른다.
- quality-gates 의 `docreview_route.py` 링크는 살아 있다(`synthesize_findings.py` 498행이 `extract_block` 을 쓴다).
- 열린 PR · 이슈 기록에서 `shared/tests/` · 처분 도구 경로와 관련 낱말로 찾았고, 위 항목을 이미 다루는 것은 없었다.

## 못 본 것
- 테스트 실행 결과 전부. 실패 여부와 `unmeasured` · `captured:` 의 실제 값은 모른다.
- 본문을 끝까지 읽지 못한 파일(이름 대조만 함): `fixtures/docreview/cases.sh` 861행 이후, `cases_advice.sh` 351행 이후, `cases_ask.sh` 181행 이후, `mutate_profile_shape.py` 172행 이후, `test_docreview_mutations.sh` 301행 이후. 이 구간의 주석이 낡았는지는 보지 않았다.
- docreview 의 `.txt` · `.md` · `.yaml` 재료, `st_*.py` · `step2_unit.py`, `variant_of/*.md`, seamprobe 의 `commands/*.md` 본문. 쓰이는지만 확인했다.

## 이 구역 한눈에
쓰지 않는 재료는 파일 하나(RC1)뿐이고, 자리 목록 · 면제 목록에 죽은 항목은 없다.
낡은 것은 거의 주석이다: 개수 · 소비자 목록(RC2 · 3 · 6 · 9 · 11 · 13)과 사라진 이름 · 규정 인용(RC4 · 5 · 7 · 8).
먼저 볼 것은 RC4(없는 CLAUDE.md 규정 인용, 구역 밖까지 퍼짐)와 RC5(면제 사유가 없는 파일을 가리킴)다.
~~~~

### 조사 24 — repo-researcher · R1 · 묶음 1
~~~~
# 구역 「shared 테스트 2/2」 조사 결과

읽기와 Grep · Glob 만 썼다. 테스트는 하나도 돌리지 않았다. 레포 뿌리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이고 `path` 는 그 상대 경로다. `held_by: "없음"` 은 `.claude/survey-2026-12-23/{prs,issues}/*.md` 에서 해당 낱말 · 파일 이름을 grep 해 겹치는 항목을 찾지 못했다는 뜻이다.

```yaml
repo_claims:
  - id: RC1
    path: "shared/tests/test_runner_disposition.sh"
    anchor: "여전히 호출자는 0 이라 살아 있는 취약점은 아니지만"
    line: 40
    claim: "공유 docreview codex 러너에 호출자가 없어 살아 있는 취약점이 아니라고 적는다. 지금은 skill 둘이 그 러너를 직접 실행한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "호출 줄 — plugins/spec-distill/skills/spec-review/SKILL.md:427 · plugins/spec-distill/skills/reviewing-brief/SKILL.md:447 (bash \"$SD/scripts/run_docreview_codex_reviewer.sh\" …)"
    fix: "「호출자는 0」 문장을 지우고 부르는 skill 둘을 적는다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC2
    path: "shared/tests/test_runner_disposition.sh"
    anchor: "# guards: plugins/*/scripts/*codex*.sh"
    line: 2
    claim: "이 락은 심볼릭 링크로 배포된 docreview 러너도 모집단에 든다고 하지만, 선언 글롭은 정본 자리(shared/docreview/scripts/)에 맞지 않는다. 정본만 고치면 qg 차등 테스트가 이 락을 고르지 않는다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 중간
    evidence: "후보 계산은 git diff --name-only 의 경로를 글롭에 맞출 뿐 링크를 풀지 않는다 — shared/test-selection/compute-test-scope-candidates.py#candidates (330 · 339 · 366-372행). 다른 락(test_codex_exit_meta.sh:2)은 정본 경로를 선언에 따로 적었다"
    fix: "선언에 shared/docreview/scripts/run_docreview_codex_reviewer.sh 를 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC3
    path: "shared/tests/test_nofollow_write.sh"
    anchor: "파일 머리 — `# guards:` 줄이 없다"
    line: 1
    claim: "`# guards:` 가 없는 셸 테스트 일곱은 대상만 고친 변경에서 차등 테스트의 후보가 되지 않는다: test_check_deps · test_codex_runner_scratch_trap_order · test_entry_dep_needs · test_inline_python_isolated · test_model_tier_sites · test_nofollow_write · test_shell_tests_executable. 이름 대응도 `.py` 소스를 `test_<이름>.py` 로만 찾아 check_deps.py · nofollow_write.py 의 `.sh` 락을 놓친다(test_workspace.py 는 이름으로 잡힌다). 지휘 쪽 전체 스위트에서는 돈다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 중간
    evidence: "shared/test-selection/compute-test-scope-candidates.py#candidates 346-372행(이름 대응은 .py · JS 만, 나머지는 guards). 구역 밖 같은 뿌리: plugins/quality-gates/tests/test_sandbox_enforced.sh 는 「-s read-only 는 codex 격리의 유일한 기둥」(13행)이라면서 선언이 없다"
    fix: "일곱(과 test_sandbox_enforced.sh)에 대상 글롭을 선언하고 --emit-scanned 를 단다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC4
    path: "shared/tests/test_plugin_root_no_cwd_fallback.sh"
    anchor: "N_GUARD_FENCE_MIN=44"
    line: 507
    claim: "「오늘의 수로 핀한 하한」이라 하지만 정본 가드 줄은 지금 약 143개(글자 grep)이고 하한은 44 다. 가드가 백 개 가까이 사라지거나 알아볼 수 없는 꼴로 바뀌어도 통과한다. 축 2 하한도 19 인데 reference 가드 줄은 약 38개다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 중간
    evidence: "plugins/**/*.md 에서 `=\"${CLAUDE_PLUGIN_ROOT}\"; [ -n` 을 grep 하면 SD · QG 142줄 + PI 1줄. 같은 파일 머리말 ⑤(105-106행)가 「핀은 내려가기만 한다 … 영구 여유」 라고 스스로 적는다. 락의 N_GUARD 출력값은 돌리지 않아 모른다"
    fix: "하한을 지금 실측으로 올리거나 머리말이 말한 파일 밖 자리별 원장 + 등호로 바꾼다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC5
    path: "shared/tests/test_plugin_root_no_cwd_fallback.sh"
    anchor: "지금 예약된 이름은 `QG` · `SD` · `PR` · `PA` 이고"
    line: 85
    claim: "실제로 쓰이는 루트 변수는 QG · SD · PI 다. PR · PA 대입은 없어서 「PR 이 장래 거짓 RED 의 1순위」 라는 경고가 빈 경고다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/project-init/skills/project-init/SKILL.md:29 는 `PI=`. plugins/**/*.md 의 루트 가드 줄을 가진 파일은 SD · QG 이고 plugin-audit 은 레포에 없다"
    fix: "이름을 QG · SD · PI 로 고치고 PR 경고를 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC6
    path: "shared/tests/test_invocation_surface.sh"
    anchor: "for p in spec-distill project-init; do"
    line: 501
    claim: "4부 manifest 실측(claude plugin validate --strict)이 quality-gates 를 돌지 않는다. 같은 파일 233행은 「qg 도 예외가 없다 — 보고 모드 폐지」 라고 적고, 빠진 이유는 파일에 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "docs/superpowers/specs/2026-10-09-skill-only-surface-qg-handoff.md:66 — qg 의 따옴표 경고는 #189 로 해소되고 validate --strict 통과라고 적혀 있다. 빼 둘 이유가 사라진 것으로 보인다"
    fix: "목록에 quality-gates 를 더하거나 plugins/*/.claude-plugin 에서 도출한다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC7
    path: "shared/tests/test_docreview_mutations.sh"
    anchor: "case_AC21_unconsumed_counted · case_reraise_successor_immune_to_recritic"
    line: 296
    claim: "이 두 케이스는 변이 매트릭스(296 · 415행)에서만 불리고 어느 동작 락에도 등록돼 있지 않다. 실제로 깨지면 결함이 아니라 「양성대조 실패(계측기 고장)」 로 보고된다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "shared/tests/test_docreview_state.sh:99-100 이 「매트릭스만 부르는 케이스는 동작 락에도 등록한다」 는 규칙을 적는다. 정의는 shared/tests/fixtures/docreview/cases.sh:2927 · 3055"
    fix: "test_docreview_state.sh(또는 route)의 목록에 두 케이스를 더한다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC8
    path: "shared/tests/test_presence_corpus_behavior.sh"
    anchor: "CONSUMERS="
    line: 29
    claim: "presence_corpus.sh 를 쓰는 테스트를 셋으로 적고 그 셋만 돌려 확인한다. 지금은 다섯이라 test_compression_adopters.sh · test_next_session_command.sh 가 헬퍼 호출을 잃어도 이 락이 모른다. 「세 락」 · 「세 소비자」 문구(4 · 7 · 10행 등)와 presence_corpus.sh:44 도 옛 수다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "assert_presence_corpus_skill_owned 호출 다섯 — plugins/spec-distill/tests/ 의 test_brief_review_entry.sh:128 · test_compression_adopters.sh:90 · test_conducting_interview_stage.sh:58 · test_next_session_command.sh:64 · test_proceed_gate_adopters.sh:148"
    fix: "소비자를 헬퍼 호출 grep 으로 도출한다. 지금의 구조적 하한 2 는 새 둘에 안 맞을 수 있다(test_compression_adopters 는 채택자 하한이 1)"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC9
    path: "shared/tests/test_copy_of_contract.sh"
    anchor: "kill switch 는 보안 컨트롤이다(CLAUDE.md:48)"
    line: 1164
    claim: "지금 CLAUDE.md 에 없는 조항을 근거로 인용하는 자리들이다. CLAUDE.md 는 약 35줄이고 kill switch · 컴포넌트 격리 · 플러그인 간 도달 조항이 없다. 자리: test_copy_of_contract.sh:1164 · test_docreview_agents.sh:30 · test_skill_cost_class_place.sh:3 · test_runner_disposition.sh:16-17. 앞 구역의 test_adjudication_wiring.sh:32(「CLAUDE.md 가 그 한계를 규정한다」)도 같다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "CLAUDE.md 의 절은 원칙 · Git Workflow · 플러그인 · 글 넷뿐이다. docs/plugin-authoring.md 에서도 「컴포넌트 격리 · 도달 · kill switch」 grep 0건. 인용 실재 락 test_charter_citations.sh 는 이 주석들을 잡지 않았다"
    fix: "인용을 지우고 이유만 남긴다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC10
    path: "shared/tests/test_skill_reference_pointers.sh"
    anchor: "quality-pipeline SKILL.md 의 `## Runtime gate` 절차를 … `references/runtime-gate.md` 로 쪼갰다"
    line: 8
    claim: "이 락의 존재 이유로 든 파일과 절이 없다. test_copy_of_contract.sh:25 의 「실행 지점은 … Runtime gate 하나다」 도 없어진 게이트 이름을 쓴다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/skills/quality-pipeline/references/ 에는 differential-test.md · state-file-format.md 둘뿐이다"
    fix: "예를 지금 있는 differential-test.md 로 바꾸고 게이트 이름을 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC11
    path: "shared/README.md"
    anchor: "두 락 모두 `/quality-gates:quality-pipeline` 의 차등 테스트가 고를 때만 돈다"
    line: 23
    claim: "test_copy_of_contract · test_no_new_duplication 의 실행 자리가 하나뿐이라고 적지만, 지휘 쪽 머지 전 대조(merge_check.py)도 전체 스위트를 돌린다. test_copy_of_contract.sh:25 의 「하나다」 와 같은 뿌리다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/merge_check.py — test_command 가 있으면 그것, 없으면 찾은 테스트 파일을 돌린다(13 · 595 · 834행)"
    fix: "「차등 테스트와 머지 전 대조에서 돈다」 로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC12
    path: "shared/README.md"
    anchor: "문서 리뷰 엔진 — 탐지·재비판 agent 둘, 앵커·라우팅·상태 스크립트 넷"
    line: 38
    claim: "docreview 구성 수가 옛것이다. 지금은 agent 셋, python 스크립트 일곱과 codex 러너 하나다. 33행 test-selection 「스크립트 넷」 도 파일로는 다섯이다(.sh 와 .py 짝을 하나로 셌을 수 있다)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/docreview/agents/{doc-critic,doc-critic-web,doc-recritic}.md · shared/docreview/scripts/ 의 docreview_{advice,anchor,ask,config,route,state}.py · nofollow_write.py · run_docreview_codex_reviewer.sh"
    fix: "수를 빼고 이름만 적는다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC13
    path: "shared/docreview/scripts/run_docreview_codex_reviewer.sh"
    anchor: "echo \"[quality-gates] 작업 폴더를 지우지 못했다: $SCRATCH\""
    line: 92
    claim: "두 플러그인이 링크해 쓰는 공유 러너가 경고 꼬리표를 quality-gates 로 박아, spec-distill 리뷰 중 난 경고도 quality-gates 의 것으로 보인다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "부르는 쪽은 plugins/spec-distill/skills/spec-review/SKILL.md:427 · reviewing-brief/SKILL.md:447. qg 의 artifact-critique 는 이 러너를 언급만 한다(244행)"
    fix: "꼬리표를 러너 이름으로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC14
    path: "shared/tests/test_dispatch_disposition.sh"
    anchor: "artifact-critique/SKILL.md:194 한 줄이 `adversarial` 과 `artifact-adversarial` 둘 다에 귀속되어 여기서 RED 가 난다"
    line: 172
    claim: "주석의 인용이 여럿 낡았다. 맨 `adversarial` agent 가 없어 그 RED 는 지금 코퍼스에 사례가 없고(93 · 100 · 172행), CHANGELOG.md:1197-1198(102행)은 지금 `## [8.16.0]` 제목 자리이며, proceed-gate.md:34-41 의 「degrade 채널」(261행)은 14 · 55 · 153행에 있다. 「오늘 18/18」(305행)도 지금은 19행이고 doc-critic · doc-recritic 이 두 번씩 dispatch 된다. test_docreview_copy_set.sh:88 도 같은 `adversarial` 예를 쓴다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/agents 는 artifact-adversarial · artifact-critic · code-recritic · security-reviewer 넷 · shared/tests/model-tier-sites.tsv 19행"
    fix: "줄번호와 「오늘」 수를 빼고, 이름 경계 예를 지금 있는 이름이나 합성 예로 바꾼다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC15
    path: "shared/tests/test_dispatch_disposition.sh"
    anchor: "for pat in (\"plugins/*/skills/**/*\", \"plugins/*/commands/**/*\", \"plugins/*/hooks/**/*\")"
    line: 84
    claim: "처분 줄 검사의 코퍼스에 `plugins/*/references/` 가 없다. 등급 락 test_model_tier_sites.sh 는 같은 dispatch 를 references 까지 훑어 두 락의 범위가 다르다. 지금 거기에 subagent_type 펜스는 없어 실제 누락은 없지만, 담당자 틀 conductor-dispatch.md:46 의 처분 줄은 이 락이 보지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "shared/tests/test_model_tier_sites.sh:42-43 의 SCAN 은 references 를 포함한다. conductor-dispatch.md 의 처분 줄은 plugins/spec-distill/tests/test_conductor_dispatch_reference.sh 머리말이 잰다고 적는다"
    fix: "코퍼스에 plugins/*/references/**/* 를 더한다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC16
    path: "shared/tests/test_docreview_copy_set.sh"
    anchor: "plugins/*/commands 글롭 · plugins/*/scripts/*.js 글롭"
    line: 23
    claim: "commands/ 층을 훑는 글롭이 여러 락에 남았는데 그 폴더는 없고, 다른 락이 생기는 것 자체를 막는다. 자리: test_dispatch_disposition.sh:34,84 · test_docreview_copy_set.sh:23,93 · test_plugin_root_no_cwd_fallback.sh:82,131 · test_skill_body_no_positional_tokens.sh:12-13,29,76 · tools/adjudication/check_names.py:32,51 · check_slots.py:126 · check_wiring.py:618. `.js` 글롭(copy_set:24,94 · plugin_root:210)도 맞는 파일이 없다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "Glob plugins/**/*.js 0건, plugins/*/commands 없음. shared/tests/test_invocation_surface.sh:237 축 H 가 commands/ 를 RED 로 막는다. 같은 파일 133행의 「qg 밖 commands/」 문구도 qg 가 예외이던 때의 것이다"
    fix: "commands · .js 글롭을 지우고 133행 문구에서 「qg 밖」을 뺀다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC17
    path: "shared/tests/test_dispatch_name_defined.sh"
    anchor: "27개 `# guards:` 선언"
    line: 6
    claim: "머리말이 선언 줄에 없는 `commands/*.md` 글롭을 설명하고(12-18행), 선언 수도 옛것이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 2행 선언에 commands 가 없다. shared/tests 만 세어도 선언을 가진 파일이 50개다"
    fix: "commands 설명 문단과 개수를 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC18
    path: "shared/tests/test_charter_citations.sh"
    anchor: "UNTRACKED_CITED = ()"
    line: 106
    claim: "면제 목록이 비어 있어 거기 딸린 건너뜀 · 낡음 · 중복 · 「이름 목록과 정확히 같다(0개)」 단언(102-107 · 151-154 · 170-180행)이 늘 통과한다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "같은 파일 106행 — 튜플이 비어 있어 도는 항목이 0"
    fix: "목록과 딸린 갈래를 지운다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC19
    path: "shared/tests/test_charter_citations.sh"
    anchor: "AC20 부재 검사 · FORBID · mk_desc"
    line: 236
    claim: "AC20 의 금지 낱말 검사는 다른 단언과 겹치고(CLAUDE.md 는 갈래 2, 설명 글은 description 같음 검사) 금지 낱말의 양성 대조가 없다. marketplace 에서 읽은 mk_desc 는 비교에 쓰이지 않는다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "shared/tests/test_plugin_description_parity.sh 가 플러그인마다 plugin.json 과 marketplace 의 description 이 같은지 잰다"
    fix: "겹치는 단언과 쓰지 않는 mk_desc 를 지운다"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC20
    path: "shared/tests/test_codex_runner_scratch_trap_order.sh"
    anchor: "shared/codex/run_*.sh"
    line: 43
    claim: "러너를 모으는 pathspec 하나가 아무 파일에도 맞지 않는다. 러너는 plugins/quality-gates/scripts 와 shared/docreview/scripts 에 있다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "shared/codex/ 의 .sh 는 detect_codex.sh · runner_common.sh 둘뿐이다"
    fix: "그 pathspec 을 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC21
    path: "shared/tests/test_assert_behavior.sh"
    anchor: "이 계획의 여러 자리 … Task 16 … Task 35"
    line: 109
    claim: "끝난 계획의 과제 번호로 설명해 지금 무엇을 가리키는지 알 수 없는 주석이다. 여기서 지키는 `  ✗ ` 줄을 지금 읽는 것은 merge_check.py 다. test_model_tier_sites.sh:22-23 의 「그 자리는 과제 8 이 따로 잰다」 도 같다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/merge_check.py:68,75 · 과제 8 에 해당하는 테스트는 plugins/spec-distill/tests/test_model_routing_docs.py:187(conductor-dispatch 「모델 고르기」 절)"
    fix: "과제 번호를 지금 소비자 파일 이름으로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC22
    path: "shared/tests/test_copy_of_contract.sh"
    anchor: "이 리포는 그 패턴을 양방향으로 배포한다(scripts/ 의 소비자가 hooks/ 를 얹는다"
    line: 922
    claim: "scripts/ 가 hooks/ 를 import 경로에 얹는 쪽은 지금 없다. hooks → scripts 한 방향만 남았다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins 의 hooks · scripts 에서 sys.path 삽입을 grep 하면 다른 폴더를 얹는 것은 plugins/project-init/hooks/post-tool-use.py:37 뿐이다. hooks/ 를 가진 플러그인도 project-init 하나다"
    fix: "「한 방향」 으로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC23
    path: "shared/tests/test_docreview_layer1_wiring.sh"
    anchor: "네 자리 · seed · 다섯째 자리"
    line: 4
    claim: "층 1 배선 자리를 넷(seed 포함)으로 적지만(4-6 · 14 · 95행) 배포되는 프로필은 셋이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "docreview-profiles 는 plugins/quality-gates 의 generic.md · plugins/spec-distill 의 brief.md · design-doc.md 셋"
    fix: "수와 seed 언급을 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC24
    path: "shared/tests/test_docreview_golden.sh"
    anchor: "대표 케이스 셋 · 그 일곱"
    line: 5
    claim: "골든 수가 안 맞는다. 「대표 케이스 셋」 · 「그 일곱」 이라지만 케이스는 다섯이고 골든 파일은 스물이다. 같은 낡은 수: test_docreview_golden.sh:25,30 · docreview_fixture_corpus.sh:6(「여섯 락」),8,13 · test_docreview_mutations.sh:30, 그리고 :7(「스크립트 셋을 사본으로」 — 실제는 `*.py` 전부를 복사하고 다섯을 바꾼다)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "test_docreview_golden.sh:42 의 CASES 다섯 · shared/tests/fixtures/docreview/golden/ 파일 20개"
    fix: "수를 지우고 목록 변수를 가리킨다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC25
    path: "shared/tests/test_docreview_agents.sh"
    anchor: "recritic 슬롯 셋(AC9)"
    line: 4
    claim: "머리말은 재비판 agent 의 슬롯을 셋이라 하지만 단언은 「정확히 다섯」(36-38행)이다. 43행도 critic 슬롯을 셋이라 하는데 45행은 넷을 잰다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 36-38 · 45행의 단언"
    fix: "머리말과 43행의 수를 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC26
    path: "shared/tests/test_docreview_agent_fields.sh"
    anchor: "머리말 12-13행 — 사본 코퍼스는 도출한다"
    line: 12
    claim: "코퍼스를 도출한다고 적지만 88-89 · 101-102행은 경로 여섯을 손으로 적어, 새 사본이 생겨도 검사되지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "같은 파일 88-89 · 101-102행의 경로 리터럴"
    fix: "그 자리도 도출하거나 머리말을 고친다"
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC27
    path: "shared/tests/test_python_floor.sh"
    anchor: "plugins/quality-gates/scripts/review-diff.sh:388"
    line: 117
    claim: "같은 관용구의 예로 든 줄번호가 밀렸다. 388행은 링크 이름 검사이고 `|| [ -n \"$line\" ]` 는 405행에 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/scripts/review-diff.sh:405"
    fix: "줄번호를 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC28
    path: "shared/tests/test_no_new_duplication.sh"
    anchor: "부록 A.4 의 knee.py 를 쓴다"
    line: 48
    claim: "문턱을 다시 재라면서 가리키는 knee.py 가 레포에 파일로 없다. 「나머지 네 플러그인」(244-246행)도 지금 플러그인 수(셋)와 맞지 않는 옛 기록이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "Glob **/knee.py 0건. 옛 설계 부록 본문에 코드로 남아 있는지는 열어 보지 않았다"
    fix: "문턱의 근거만 남기고 도구 안내를 지운다"
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC29
    path: "shared/tests/test_skill_reference_pointers.sh"
    anchor: "지금은 이 갈래를 지나는 파일이 없다"
    line: 294
    claim: "entry_preflight.py 를 읽는 갈래를 지나는 파일이 없다고 스스로 적은 죽은 갈래다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "같은 파일 294-297행 주석. 선언(2행)도 이 갈래 때문에 plugins/*/scripts/entry_preflight.py 를 싣는다. 주석 말고 따로 재지 않았다"
    fix: "갈래와 그 글롭을 지운다"
    size: 작음
    held_by: "없음"
    확신: 낮음

  - id: RC30
    path: "shared/tests/test_entry_dep_needs.sh"
    anchor: "진입 skill 표(10행)"
    claim: "진입 skill 목록이나 수를 테스트 넷이 따로 적는다: test_entry_dep_needs.sh(10행) · test_skill_cost_class_place.sh(10행) · test_switch_tables.sh E · E2(9 · 8) · test_invocation_surface.sh(9행). skill 을 더하거나 빼면 여러 자리를 손으로 고쳐야 한다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 낮음
    evidence: "SKILL.md 는 10개(진입 9 + reviewing-brief). PR #495 의 변경 파일 목록에 네 테스트가 함께 들어 있다 — .claude/survey-2026-12-23/prs/495.md:403-406"
    fix: "목록 하나를 두고 나머지는 도출한다. 독립 기대값으로 일부러 따로 둔 것인지 먼저 확인"
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC31
    path: "shared/tests/test_docreview_profiles.sh"
    anchor: "프로필 셋의 frontmatter 가 열 필드 스키마를 지키고"
    line: 4
    claim: "필수 필드만 세는 머리말이고, 선택 필드 must_catch 와 설정 키는 말하지 않는다. 스키마 위반 rc 2 는 test_docreview_profile_schema.sh 와 일부 겹치지만 재는 필드가 달라 결함으로 보지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/docreview/scripts/docreview_state.py:61,66 — PROFILE_FIELDS 와 OPTIONAL_PROFILE_FIELDS"
    fix: "「필수 필드 + 선택 필드」 로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 낮음

unanswered: "테스트를 돌리지 않아 「지금 통과하는가」 는 답하지 못한다. RC4 의 수는 글자 grep 이고 락 자신의 N_GUARD 값이 아니다. RC6 에서 quality-gates 를 뺀 이유는 파일 · 이슈 · PR 사본에서 찾지 못했다."
```

## 이미 다른 곳이 쥔 것 (새 항목으로 세지 않음)

- #266 17행: `shared/tests/test_check_deps.sh:66-69` 의 qgrc 갈래가 「필요」 만 보고 건너뛴다. 4행: `test_docreview_profiles.sh:108-113` 이 「때만 낸다」 를 잠그지 않는다.
- #377: `LC_ALL=en_US.UTF-8` 이면 `test_writer_trust_notice.sh` 가 거짓으로 실패한다.
- #470: `test_version_bump_merge.sh` 를 머지 직전에 돌리는 단계가 없다.
- PR #506 이 고치는 파일: `model-tier-sites.tsv` · `test_model_tier_sites.sh` · `test_variant_of_contract.sh`(하한 18 → 17) · `test_cost_disclosure.sh` · `test_window_phrases.sh`.
- PR #508 은 `test_model_tier_sites.sh` 를, PR #495 는 `test_check_deps.sh` · `test_entry_dep_needs.sh` · `test_invocation_surface.sh` · `test_skill_cost_class_place.sh` · `test_switch_tables.sh` 를 고친다.
- 그래서 RC3 · RC6 · RC16 · RC21 · RC30 은 이 PR 들과 같은 파일을 만진다. 순서를 맞춰야 한다.

## 못 본 것

- `shared/tests/test_workspace.py` — 1555줄 중 머리 170줄과 테스트 이름만 봤다. 단언 본문은 읽지 않았다.
- `shared/tests/fixtures/docreview/cases.sh` · `cases_advice.sh` · `cases_ask.sh` — 정의 이름과 부르는 곳만 대조했다. 케이스 본문은 읽지 않았다.
- `shared/tests/variant_of.py` 본문. `shared/tests/fixtures/` 의 입력 파일이 하나하나 쓰이는지(`hookprobe` · `seamprobe` 는 `test_no_write_matcher_hooks_repo.sh` 가 쓰는 것만 확인).
- `test_docreview_codex.sh:37` 부근의 `runner_common.sh` 사본 설명이 지금도 맞는지.
- `test_invocation_surface.sh:313` 이 가리키는 「qg 핸드오프 보고서 3부」 는 `docs/superpowers/specs/2026-10-09-skill-only-surface-qg-handoff.md` 로 보이나 66행만 봤다.

## 이 구역 한눈에

- 대상이 통째로 사라진 테스트 파일은 못 찾았고, 읽은 `# guards:` 선언 중 아무것에도 안 맞는 글롭도 없었다. 낡은 것은 대부분 주석의 인용 · 수 · 옛 이름이다(harm 낮음).
- 먼저 볼 것은 중간 harm 여섯이다: codex 러너 정본과 `# guards:` 없는 락이 차등 테스트에서 빠짐(RC2 · RC3), 하한이 실제의 1/3(RC4), qg 가 manifest 실측에서 빠짐(RC6), 동작 락에 없는 케이스 둘(RC7), 「호출자 0」(RC1).
- 나머지는 한 줄 · 작은 고침이라 주석 정리 PR 하나로 묶을 만하다. 다만 PR #495 · #506 · #508 과 파일이 겹친다.
~~~~

### 조사 25 — repo-researcher · R1 · 묶음 1
~~~~
조사 구역은 「정의 없는 번호와 이름」이다. Read · Grep · Glob 만 썼고 테스트는 돌리지 않았다. 파일도 고치지 않았다.

자리 수는 **맞은 줄 수**다(CHANGELOG 제외). Grep 이 심볼릭 링크를 건너뛰므로 플러그인 쪽 수는 하한이다. 경로는 모두 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup/` 아래 상대경로다.

## 종류별 표

| 종류 | 자리 수 | 읽는 쪽이 찾을 정의 | 가름 |
|---|---|---|---|
| Law 1/2/3 | plugins 156 · shared 7 · tools 0 · 산 docs 는 `testing.md` · `plugin-authoring.md` · `removed-tests.md` | 정의 본문 없음. README 불릿에 이름만 있음 | 정의가 사라짐 |
| P\<n\> | plugins 565(115 파일) · shared 약 60 · tools 0 | 철학 번호는 정의 문서가 없음. P21 · P23 은 일부 자리에서 뜻을 풀어 씀 | 사라짐 + 충돌 |
| AP\<n\> | qg README 2 · spec-distill README 5 · skill/reference 6 · 나머지 테스트 | 없음. AP2 는 `proceed-gate.md` 가드 1 이 뜻을 풀어 씀 | 사라짐(AP2 는 뜻이 읽힘) |
| LD\<n\> | qg README 4 · project-init 테스트 1 · 나머지 fixture | 옛 인터뷰에만 있고 인터뷰마다 뜻이 다름 | 지난 문서에만 |
| AC\<n\> | plugins 4101(326 파일), 거의 테스트. agent · skill · reference · 틀은 약 24 | 지난 설계문서 | 지난 문서에만 |
| C · D · G · N · NG | 전수로 세지 않음. 대표 자리는 RC8–RC13 | 지난 설계문서 | 지난 문서에만 |
| §\<n\> | agent · skill · reference · 틀 287 | 대부분 brief/audit §0–§7 · team-files § 라 정상. 「설계 §n」 · 「§10」 · 「§6」은 경로 없음 | 일부만 문제 |
| R\<n\> | plugins 1538(175 파일) | qg R1–R24 는 `differential-test.md`, 의례 R1–R5 는 context-build | 충돌 |
| S\<n\> | 따로 세지 않음 | 원문 S1–Sn(틀), project-init S1–S4 · C-S1–C-S3(그 파일 안) | 문제 없음 |
| Phase | 따로 세지 않음 | spec-distill Phase 0/1 · project-init Phase 0/1 은 정의 있음. qg 는 Phase 가 없음 | qg 한 자리가 틀림 |

**모델 행동에 닿는 자리(agent · SKILL · 프로필)**
- **틀린 말이나 풀 수 없는 지시**: RC1(프로필 두 곳) · RC2(보안 리뷰어) · RC3(steelman) · RC4(proceed-gate) · RC5(게시 규칙 P7) · RC6(한 SKILL 안 P 세 갈래)
- **꼬리표뿐이라 뜻은 읽히는 곳**: agent 의 「(Law 2 frontmatter scoping)」류 · 「(P17)」 · 「(P12)」

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/docreview-profiles/design-doc.md"
    anchor: "Law 1·2·3 과 kill switch 는 어떤 모드에서도 안 자른다."
    line: 91
    claim: "문서 리뷰어에게 「Law 1·2·3」을 자르지 말라고 하지만 그 셋을 정의한 산 문서가 없다. brief.md:74 도 같은 문장이고, 이 프로필은 사용자의 다른 레포에서도 리뷰어에게 간다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "CLAUDE.md#원칙 — 원칙 한 줄뿐이고 Law 가 없다. docs/removed-tests.md:243 — 철학 문서가 지워진 기록(PR #390)"
    fix: "번호 대신 지킬 것을 말로 쓴다(예: 질문 단계 게이트 · 쓰는 쪽과 리뷰하는 쪽의 분리 · 교훈 남기기). 글자를 재는 테스트 셋과 함께 바꾼다: test_distortion_devices.sh:64 · test_overdesign_rubric.sh:330 · test_raw_source_profiles.sh:76"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "plugins/quality-gates/agents/security-reviewer.md"
    anchor: "Phase 1 of the qg review pipeline"
    line: 3
    claim: "설명 칸(:3)과 본문 첫 줄(:25)이 자기를 「Phase 1」이라 하지만 지금 파이프라인은 Step 으로 나뉘고 Phase 가 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/tests/e2e-scenarios.md:3 — Phase 1/2 가 없어졌다고 적음. plugins/quality-gates/skills/quality-pipeline/SKILL.md 는 Step 구성"
    fix: "두 줄에서 Phase 1 을 뺀다. 옛 문구를 글자로 붙잡는 test_gate_era_prose_absent.sh:42–45 를 같이 고친다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/skills/context-build/references/steelman.md"
    anchor: "Law 2 분리 reviewer 는 오직 design doc(brainstorming `-design.md`)에만"
    line: 142
    claim: "Law 2 분리 리뷰가 「오직 design doc」에만 적용된다고 하지만, 같은 skill 의 끝맺음은 brief 도 분리 리뷰로 보낸다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "plugins/spec-distill/skills/context-build/references/finishing.md:224#Step A.5 — brief 리뷰 파이프라인 진입 (Law 2 분리 리뷰)"
    fix: "「오직 design doc」을 brief 와 design doc 으로 고치거나, steelman 은 분리 리뷰가 아니라는 말만 남긴다. test_brief_review_ng3.sh:37 의 옛 문구 목록은 이 문장과 글자가 달라 못 잡으니 함께 본다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/references/proceed-gate.md"
    anchor: "재결정 프로토콜」이라는 별개 이름의 인라인 프로즈만 있어도"
    line: 171
    claim: "finishing.md 에 「C4 재결정 프로토콜」이라는 글이 있다고 실례로 들지만 그 글은 이제 없다. finishing.md 는 「재결정 규약」 · 「재결정 자체는 사용자 동의로만 한다(P23)」으로 적는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/skills/context-build/references/finishing.md:205, :555. test_stage_prose_trim.sh:47 은 finishing.md 에 C4 를 금지한다"
    fix: "실례 괄호를 지우거나 지금 문구로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "| P1 · P2 · P3 · P4 · P5 · P6 · P7 게시 sink |"
    line: 1668
    claim: "요구 색인이 P1–P7 의 자리로 publish-comment.sh 와 secret-scan.py 를 대지만, 앞의 것에는 P2 · P7 이 없고 뒤의 것에는 하나도 없다. 본문이 규칙으로 인용하는 P7(:182 · :920 · :1489 · :1635)의 뜻은 「데이터로 다룬다」는 그 문장들에만 있고, P2 의 뜻은 테스트 이름에만 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/scripts/publish-comment.sh:8,39,67,147,190,243 — P1 · P3–P6 만. tests/test_publish_comment_sink.sh:310, :342 — P2 · P7"
    fix: "P1–P7 을 한 줄씩 풀어 쓴 표를 색인 자리에 두거나 번호를 걷고 말로 쓴다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**P3 — intent source"
    line: 148
    claim: "한 SKILL 안에서 P 가 셋을 뜻한다: 준비 단계 P0–P3(:58–148), 게시 요구 P1–P7(:1476 「P3 · AC15」, :1668), 옛 철학 P11 · P17 · P21(:603 · :1479 · :1634). P3 은 의도 찾기이면서 게시 sink 다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 :148 과 :1476 · :1668"
    fix: "준비 단계 이름만 P 로 남기고 게시 요구와 철학 번호는 말로 푼다. 준비 단계 제목(`**P2 — setup.**` 등)은 10개 안팎의 테스트가 awk 로 찾으므로 건드리지 않는 쪽이 싸다"
    size: 중간
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "P11(cross-model adversarial)을 코드로 집행하는 구조 메커니즘**이다 — 철학이"
    line: 603
    claim: "사라진 철학 문서를 지금 있는 것처럼 근거로 드는 글이다. 같은 꼴이 spec-distill README:69 「이 플러그인이 instantiate하는 devbrew 철학」 · :79 「철학 P13」 · :129 「philosophy P2」, trivia-escape.md:3,10 「philosophy P12」, compression.md:70 「철학 P23 — Decisions Stay Refutable」, qg README:7 에 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "docs/removed-tests.md:243. docs/philosophy/ 폴더가 없다"
    fix: "「철학」과 번호를 걷고 그 자리의 뜻만 남긴다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "#### 4e: Project Charter 발행 (§6 state matrix)"
    line: 250
    claim: "지난 설계의 번호가 뜻 없이 남아 있다: §6(:78 · :250 · :274, 표는 4e 자신) · AC2 :152 · AC3 :164 · AC7 :171 · AC10/C9 :180 · AC14 :252,:269 · AC16 :236 · AC22 :231 · NG7 :136 · C6 :156 · C7 :252 · C5 와 「기존 R1 size 룰」 :285. S1–S4 와 C-S1–C-S3 은 파일 안에 정의가 있어 괜찮다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일에 §6 절도 AC · C · NG 목록도 없다"
    fix: "번호만 지운다(뜻은 이미 문장에 있다). 제목 「#### Law 1 구조적 게이트」는 test_command_contract.py:337,470,489,497 이 글자로 잰다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC9
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "§10"
    line: 47
    claim: "지적 꼴을 「§10」으로 부르는데 이 플러그인 어디에도 10절이 없다. 자리는 이 SKILL :47,231,292,297,315(둘은 dispatch 프롬프트 안), artifact-critic.md:3,45, artifact-adversarial.md:55, qg README:36 이다. 꼴 자체는 agent 글에 실려 있다. C7 :247 · AC11 :431 도 풀 곳이 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/agents/artifact-critic.md:45 — 꼴이 그 자리에 있다. 번호의 출처는 docs/archive/specs/2026-07-16-qg-artifact-critique-loop-design.md 로 짐작한다(열어 보지 않음)"
    fix: "「§10」을 「Output format 절」 같은 실제 제목으로 바꾼다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC10
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "spec §알려진 한계"
    line: 1490
    claim: "「spec §5」(:1475) · 「spec §알려진 한계」(:1490)가 어느 문서인지 경로를 대지 않는다. AC9 :169 · C1 :144,:204 도 풀 곳이 없고, AC15(:1476 · :1642 · :1670)는 색인 줄이 뜻을 준다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일의 Requirement index(:1656 부근–1674)에 AC9 · C1 · spec 경로가 없다"
    fix: "한계를 그 자리에 한 줄로 쓰거나 경로를 단다. 「(AC9)」는 test_v_requirements.sh:145 가 글자로 잰다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC11
    path: "plugins/quality-gates/README.md"
    anchor: "CLAUDE.md 축 C 한계"
    line: 9
    claim: "CLAUDE.md 에 없는 것을 가리킨다: :9 「CLAUDE.md 축 C 한계」, :25 「CLAUDE.md 상태 글머리 ②」. 테스트 글도 같다: spec-distill/tests/test_handoff_kill_switch.sh:11 「(CLAUDE.md, P21)」, quality-gates/tests/test_plain_readme.sh:15 「CLAUDE.md: 원칙 절은 …」."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "CLAUDE.md — 절은 원칙 · Git Workflow · 플러그인 · 글 넷뿐이고 해당 말이 없다"
    fix: "CLAUDE.md 인용을 지우고 한계 · 상태 규칙을 그 자리에서 말한다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "plugins/quality-gates/README.md"
    anchor: "Principles Instantiated"
    line: 7
    claim: "사라진 철학 번호(P2 · P4 · P5 · P8 · P12 · P14 · P17 · P18 · P21 · P22 · P23, former AP5/AP9, C66)와 지난 설계 번호(LD3 :37 · LD5 :41 · LD7 :49,:65 · C4 :61 · G3 :60 · §6.4.3 :18 · C1 :23 · 「Law 1=E3」 :36)가 원칙 절에 섞여 있다. LD 번호는 옛 인터뷰마다 뜻이 달라 번호만으로는 찾을 수 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "docs/archive/interview/ 의 2026-07-08 · 2026-07-12 · 2026-07-20 · 2026-07-26 파일이 저마다 다른 LD3 을 정의한다"
    fix: "원칙 절을 하는 일 중심으로 다시 쓰거나 번호를 걷는다. 제목은 test_plain_readme.sh:15 가 잰다"
    size: 중간
    held_by: "없음"
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/agents/blind-spot-prober.md"
    anchor: "대안 옹호자(그건 steelman-builder — R6 분리)"
    line: 42
    claim: "spec-distill 의 지침 글에 풀 수 없는 번호가 남아 있다. blind-spot-prober 는 R6(:42 · :97, 의례는 R1–R5 뿐) · AC4 :92 · C5 :95, proceed-gate.md 는 AC19 :119, interview-audit-template.md 는 D1 :11 · AC3 :17 · AC4 :42 · N2 :136, spec-review/SKILL.md 는 N18 :683, README 는 C4 :144 · R10 :88 이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/skills/context-build/SKILL.md:561–572 — 의례는 R1–R5. test_stage_prose_trim.sh 의 번호 검사는 이 파일들을 보지 않는다(:10–19)"
    fix: "번호를 지우고, 번호 검사의 대상 파일에 이들을 넣을지 정한다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC14
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "R1 의 단계 계산"
    line: 807
    claim: "지난 로드맵의 에픽 번호 R1 로 지금 코드의 동작을 가리킨다. 이 문서의 절 번호는 §10 다음이 §15 로 건너뛰어 §11–§14 가 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일의 제목 목록 — §11–§14 없음"
    fix: "R1 을 스크립트나 함수 이름으로 바꾼다. 절 번호는 인용하는 곳이 많으면 그대로 둔다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC15
    path: "shared/codex/runner_common.sh"
    anchor: "설계 §6.2"
    line: 14
    claim: "shared 코드가 「설계 §n」을 문서 경로 없이 인용한다. 자리는 codex_findings_to_yaml.py:38,64,69,290 · detect_codex.sh · runner_common.sh:14,24 · codex_prompt_common.py:38 · docreview_route.py · docreview_state.py(여럿) · run_docreview_codex_reviewer.sh 와 모델이 읽는 reviewing-document.md:33 「§6.4」다. 같은 「설계 §6.2」가 파일에 따라 다른 설계문서를 가리키는 것으로 보인다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "shared/README.md:12 — §16.1 에는 문서 경로를 적었다. codex_findings_to_yaml.py:69 의 §6.2 는 문서 리뷰 엔진 설계 쪽으로 읽힌다"
    fix: "주석의 「설계 §n」을 지우거나 파일 머리에 설계문서 경로를 한 번 적는다. reviewing-document.md 의 §6.4 는 지운다"
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC16
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "D13"
    line: 12
    claim: "shared 의 코드 · 테스트 주석에 작업 중에만 뜻이 있던 번호가 남아 있다(Park P1 · P3 · P10, D-U3, Ruling 26/29, Task 3c R42/R43, R54, R70, 계획 P6 · P9 · P11, C16, D16, D24). D13 은 계획 파일 이름을 함께 적어 찾을 수 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/tests/fixtures/docreview/cases.sh:1685,1698 · shared/tests/test_docreview_procedure_paths.sh:6 · test_docreview_profile_schema.sh:5 — 번호만 있고 문서가 없다"
    fix: "그 파일을 다른 일로 고칠 때 이유 문장만 남기고 번호를 뺀다"
    size: 큼
    held_by: "없음"
    확신: 중간
  - id: RC17
    path: "shared/codex/prompt-preamble.md"
    anchor: "P21"
    line: 14
    claim: "P21 이 자리마다 다른 것을 뜻한다: 신뢰하지 않는 입력(여기 · qg README:33,63), 비밀값을 옮기지 않기(context-build/SKILL.md:173 · quality-pipeline/SKILL.md:1634), kill switch 는 보안 장치(reviewing-brief/SKILL.md:370 · spec-review/SKILL.md:339,371 · reviewing-document.md:20), 경로 대신 파일 이름만(check_brief.py:16,281), 네트워크 유출 막기(security-reviewer.md:66)."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "위 자리들의 문장끼리 서로 다르다. 묶어 줄 정의 문서가 없다"
    fix: "글에서는 뜻을 직접 쓴다. codex_prompt_common.py 의 P21_PREAMBLE_PATH 같은 코드 이름은 둬도 해가 없다"
    size: 중간
    held_by: "없음"
    확신: 높음
  - id: RC18
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "R2 의 landscape 확인"
    line: 458
    claim: "R 이 13줄 사이에서 라운드 번호(:445 「R1 첫 질문」 · :447 「R2 전에」)와 의례 번호(:458 · :561–572)로 쓰인다. finishing.md 도 :10–12(의례)와 :297(라운드)이 갈린다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 :445 · :447 과 :458 · :561"
    fix: "의례를 이름(landscape 확인 등)으로 부르고 R 은 라운드에만 쓴다. :458 문장은 test_stage_prose_trim.sh:105 가 글자로 잰다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC19
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**R1 (Law 2):**"
    line: 1626
    claim: "qg 안에서 R 과 E 가 겹친다. R1–R6 은 SKILL 의 규칙이면서 differential-test.md 의 R1–R24 이기도 하고(R4 가 한쪽은 비밀값, 한쪽은 종료 코드), E1–E3 은 요구(:97 · :1640 · :1665–1667)이면서 e2e 걸음 E0–E6(:1644 · :1671–1674)이다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md — R1–R24 정의(폴더 위치는 앞서 본 기억이라 확인 필요)"
    fix: "SKILL 규칙의 번호를 말로 바꾸거나 접두를 달리한다. test_v_requirements.sh:80,82 가 「**R1 (Law 2):**」와 V9 줄을 글자로 잰다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC20
    path: "plugins/spec-distill/agents/steelman-builder.md"
    anchor: "P1"
    line: 66
    claim: "전제 번호 P1..Pn(:66 · :92 · :102)과 사라진 철학 번호 P17(:51) · P12(:140)가 한 agent 글에 같은 꼴로 있다. 출력의 touches 칸이 전제 P<n> 을 받으므로 P17 이 전제 번호로 읽힐 여지가 있다. blind-spot-prober.md:36 P17 · :107 P12, coverage-mapper.md:112 P12 도 같고, roadmap-draft/SKILL.md:95 는 P1 을 에픽 번호로 쓴다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/agents/blind-spot-prober.md:67 — `touches: []  # 전제 P<n>`"
    fix: "agent 글에서 「(P17)」 · 「(P12)」 꼬리표를 지운다. 문장 뜻은 그대로다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC21
    path: "plugins/spec-distill/agents/doc-critic.md"
    anchor: "Law 2"
    line: 8
    claim: "agent 13개가 「Law 2」 꼬리표를 단다. spec-distill 은 blind-spot-prober:20 · coverage-mapper:32,49 · doc-critic:8 · doc-critic-web:10 · doc-recritic:10 · integration-reviewer:8 · open-researcher:24 · relay-checker:8 · repo-researcher:20 · saturation-judge:21 · steelman-builder:34, qg 는 artifact-critic:27 · code-recritic:8 이고, security-reviewer:67 은 「Law 2 self-approval surface」다. 대부분 읽기 전용이라는 말이 곁에 있어 행동은 틀리지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "정의 문서 없음(RC1 과 같음)"
    fix: "「읽기 전용(쓰기 도구 없음)」으로 바꾼다. test_code_recritic_frontmatter.sh:83 이 「(Law 2)」를 잰다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC22
    path: "docs/plugin-authoring.md"
    anchor: "Laws 1–2를 embody"
    line: 33
    claim: "플러그인을 만드는 사람이 읽는 안내가 Laws 1–2(:33) · Law 3(:34)로 본보기를 설명한다. docs/testing.md:147 에도 Law 가 있다. 셋 다 정의로 가는 길이 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "CLAUDE.md — 이 안내를 가리키지만 Law 는 없다"
    fix: "쓰는 쪽과 리뷰하는 쪽을 나눈다 등 뜻으로 바꾼다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC23
    path: "plugins/spec-distill/tests/test_stage_prose_trim.sh"
    anchor: "철학 번호가 하나도 없다 — 지우기가 넘쳤다"
    line: 86
    claim: "이 테스트는 앞단 글에 P17 · P21 · P23 중 하나가 **남아 있어야** 통과한다(:85–86). 철학 번호를 모두 걷으면 빨개지므로 걷는 PR 이 이 단언을 함께 바꿔야 한다. 옛 번호 금지 검사(:46–50)는 다섯 파일과 roadmap-draft 만 봐서 agent · proceed-gate · 틀 · 다른 플러그인의 같은 번호는 통과한다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 중간
    evidence: "정의 문서가 사라졌는데(docs/removed-tests.md:243) 번호를 「살아 있는 것」으로 지킨다"
    fix: "남김 단언을 뺀다. 번호를 걷는 PR 과 같은 PR 에서 한다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC24
    path: "plugins/spec-distill/tests/test_readme_sync.sh"
    anchor: "Law 2"
    line: 175
    claim: "번호를 글자로 재는 나머지 테스트다. AP2: test_end_gates.sh:104–106 · test_request_framing_entry.sh:154–156 · test_review_handoff_order.sh:357. README: 이 파일 :132(AP9) · :175(Law 2) · test_brief_review_meta.sh:18(Law 2) · test_rereview_cap_consistency.sh(AP16) · quality-gates/tests/test_governance_no_capability_caps.sh:144(spec-distill README 의 Law 1). 한계 문장: shared/tests/test_writer_trust_notice.sh:96–102(P21 · P14)."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 낮음
    evidence: "README 와 SKILL 의 해당 번호가 정의 없이 테스트로만 고정된다"
    fix: "글을 바꾸는 PR 에서 단언도 뜻을 재도록 바꾸거나 지운다"
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC25
    path: "shared/entry/check_invocation_surface.py"
    anchor: "docs/philosophy/"
    line: 78
    claim: "산 글 목록(LIVE_PREFIX)에 없는 폴더 docs/philosophy/ 가 남아 있고, test_invocation_surface.sh:170–171 이 그 폴더를 꾸며 이 줄만 시험한다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "docs/philosophy/ 없음. CHANGELOG 와 지난 문서를 빼면 이 이름은 이 두 파일에만 있다"
    fix: "목록의 항목과 시험 두 줄을 함께 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음
unanswered: "지난 설계 번호마다 그 설계문서에 실제 정의가 있는지는 대조하지 않았다"
```

**문제로 세지 않은 것(파일 안에 정의가 있음)**
- qg D0–D8 · differential-test 의 R1–R24
- tools 의 C6(1)/C6(2): `tools/adjudication/cite.py:4`
- P23: `proceed-gate.md:134` 「재결정 규약」
- brief/audit §0–§7
- `shared/python/devbrew-python.sh` 의 C3/C4/C6/C7/D26: 곁에 뜻이 있음

## 못 본 것
- `shared/tests/test_charter_citations.sh` 는 전체를 읽지 않았다. 예전에 철학 문서를 훑던 테스트라 일부가 공허할 수 있다(확신 낮음).
- `quality-pipeline/SKILL.md` :190–1465 와 `artifact-critique/SKILL.md` 는 검색에 걸린 줄 위주로 봤다. `test_stage_prose_trim.sh` 말고는 테스트도 그렇다.
- `plugins/*/scripts` 의 D · C · G · N 번호와 심볼릭 링크 파일은 전수로 보지 않았다. AC 4101줄 · R 1538줄은 수만 셌고 하나씩 가르지 않았다.
- spec-distill README 의 긴 줄(:78 · :82 · :90 · :94 · :98 · :105 · :109 · :149 · :151)과 `spec-review/SKILL.md:772` 는 검색 결과에서 본문이 생략돼 내용을 못 봤다.
- `test_writer_trust_notice.sh` 의 P14 · P21 이 철학 번호인지 다른 계획의 번호인지 확인하지 못했다.
- 열린 PR · 이슈는 번호로 검색만 했다. PR 495 · 497 · 506 · 507 · 508 에 걸린 것은 자기 설계의 AC 라 이 일과 겹치지 않아 보인다. 이슈 266(:10)은 이미 없는 P13 · Law 3 문구를 전제로 해 낡았을 수 있다. 이슈 445 는 이 번호들로 검색해 0건이었고 본문은 읽지 않았다.

## 이 구역 한눈에
가장 큰 뿌리는 지워진 철학 문서다. Law · P · AP 번호가 agent · SKILL · README · 테스트에 남았고, 먼저 고칠 곳은 RC1 · RC3 · RC7 · RC11 · RC22 다.
나머지는 지난 설계 번호의 꼬리표(대부분 번호만 지우면 됨)와 한 파일 안의 P · R · E 충돌(RC6 · RC18 · RC19)이다.
번호를 걷는 PR 은 그 글자를 재는 테스트를 같은 PR 에서 바꿔야 한다. 특히 `test_stage_prose_trim.sh:85–86` 은 철학 번호가 남아 있기를 요구한다.
~~~~

### 조사 26 — repo-researcher · R1 · 묶음 1
~~~~
읽기만 했다. 돌린 테스트나 스크립트는 없고 바꾼 파일도 없다. `path` 는 레포 상대경로이고, 레포 루트는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이다.

세 락이 이미 막는 것:
- `test_no_new_duplication.sh`: `plugins/` · `shared/` 의 **서로 다른 파일**에 20줄 이상 완전히 같은 블록이 있으면 실패한다. fixtures · mocks · harness 는 뺀다.
- `test_copy_of_contract.sh`: 심볼릭 링크, `copy-of:` 사본의 바이트 동일, import 형제 사본을 본다.
- `test_variant_of_contract.sh`: `doc-critic-web` 한 쌍을 본다.

아래는 그 밖에서 찾은 것이다.

```yaml
repo_claims:
  # ── 틀린 동작이나 틀린 글로 이어지는 갈라짐 ──
  - id: RC1
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "def _section_span(lines, heading, own=False)"
    line: 1338
    claim: "문서에 줄을 써넣는 쪽(`append_under_heading` · `engine_append`)과 절 본문을 읽는 `section_body` 는 코드 펜스를 보지 않고 제목을 찾는다. 펜스 안의 `# 주석` 줄에서 절이 끝난 것으로 보거나 펜스 안의 같은 제목을 절로 잡아, 엔진 줄이 펜스 안에 들어갈 수 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 `parse_sections`(388)는 펜스 안을 건너뛴다. shared/tests 의 test_docreview_*.sh 에서 `_section_span` · `append_under_heading` · `section_body` 이름은 0건이다. 코드로 읽은 결과이고 재현은 하지 않았다."
    fix: "`_section_span` 도 `parse_sections` 와 같은 펜스 판별로 제목을 찾게 하고, 펜스 안 `#` 줄이 든 재료를 테스트에 더한다"
    size: 작음
    held_by: "없음 (#468 의 목록에 없는 자리)"
    확신: 높음
  - id: RC2
    path: "shared/settings/section6.py"
    anchor: "_scan_fences_full · FENCE_RE (주석 「펜스 인식은 이 모듈의 FENCE_RE 하나다」)"
    line: 44
    claim: "펜스 판별이 여러 벌이고 규칙이 다르다. (1) 정본은 CommonMark 규칙이다. (2) `strip().startswith('```')` 토글: merge_prep `unfenced`(393) · `_review_places`(527), workflow_superpowers `task_text`(42), lookout_epics `interface_items`(163). (3) 열 0 에서 열고 `strip()=='```'` 로 닫기: merge_prep `_split_sections`(89) · `parse_result`(370). (4) docreview_state `parse_sections`(388)는 글자 종류만 맞으면 닫아, 네 개짜리 펜스가 안쪽 세 개짜리에서 닫힌다. (5) conductor_ledger `handoff_section`(475) · `carried`(494)는 펜스를 보지 않는다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "issues/468.md 는 7개 파일 13곳을 적었다. lookout_epics · docreview_state · handoff_section · carried 는 그 목록에 없다. merge_prep 은 한 파일 안에서 (2)와 (3)이 갈리고, workflow_superpowers 는 같은 파일의 `_fenced`(31)를 두고 다시 짰다."
    fix: "#468 을 할 때 빠진 네 곳을 목록에 더하고 모두 section6 의 스캐너를 부르게 한다"
    size: 중간
    held_by: "#468 (이웃 #489 · #442). lookout_epics.py 는 PR #495, merge_prep.py 는 PR #508 이 함께 고치는 파일"
    확신: 높음
  - id: RC3
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "echo '{\"codex_failed\": true, \"reason\": \"missing_project_dir\"}' > \"$OUTPUT_PATH\""
    line: 159
    claim: "실패 넷(missing_project_dir 159 · project_dir_unreachable 163 · scratch_dir_uncreatable 168 · prompt_build_failed 216)은 맨 위 칸 JSON 으로 쓰고, 나머지 실패는 `findings: []` + `meta:` 로 쓴다. 한 러너가 두 꼴을 낸다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 머리말 30–34 는 꼴이 `meta.codex_failed` 라고 한다. quality-pipeline/SKILL.md 651–656 은 `meta.codex_failed` 와 `meta.reason` 만 읽는다. 그래서 이 넷은 「키 부재」(셋째 단계)로 떨어지고, degrade 는 되지만 사유 자리를 못 찾는다. shared/codex/runner_common.sh 30–36 은 중첩 꼴 하나로 못박았다고 한다. test_codex_runner_degrade_contract.sh 265 의 정규식은 두 꼴을 다 받아 못 잡는다."
    fix: "네 줄을 이미 싣고 있는 `write_failclosed \"$OUTPUT_PATH\" <사유>` 로 바꾼다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC4
    path: "shared/docreview/scripts/run_docreview_codex_reviewer.sh"
    anchor: "echo \"[quality-gates] 작업 폴더를 지우지 못했다: $SCRATCH\""
    line: 92
    claim: "두 플러그인이 함께 싣는 스크립트가 한쪽 이름을 박아 경고한다. 문서 리뷰 러너는 spec-distill 에서 돌아도 `[quality-gates]` 라고 하고, `runner_common.sh` 98 의 `write_failclosed` 는 누가 부르든 `[spec-distill]` 라고 한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 러너의 다른 줄은 모두 `[docreview]` 다(54 · 58 · 76 · 79). runner_common.sh 66–68 은 태그 대신 경로를 싣는다고 스스로 정했다."
    fix: "러너는 `[docreview]`, runner_common 은 `[devbrew:codex]` 로 맞춘다(runner_common 은 사본 둘도 함께)"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC5
    path: "plugins/spec-distill/scripts/gh_repo.py"
    anchor: "resolve_ssh_host · gh_slug (docstring 「규칙은 quality-gates 의 gh-repo.sh 와 같다」)"
    line: 131
    claim: "origin 에서 gh 레포 이름을 얻는 구현이 둘이고 규칙이 다르다. gh-repo.sh 69 는 https 꼴에서도 `*.github.com` 을 `github.com` 으로 바꾸는데 gh_repo.py 는 SSH 꼴에서만 바꾼다. 호스트 글자 검사는 sh 가 모든 호스트에, py 는 SSH 별칭에만 한다. `ssh -G` 시간 상한은 py 만 5초다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "plugins/quality-gates/scripts/gh-repo.sh 64–69. `https://www.github.com/o/r` 이면 두 플러그인이 다른 이름을 쓴다. 두 구현을 맞대는 테스트는 없고, 두 플러그인의 test_gh_repo.sh 어디에도 `www.github.com` 이 없다."
    fix: "정본 하나를 shared/ 에 두거나 같은 입력 표를 두 구현에 돌리는 대조 테스트를 둔다. 그 전까지는 docstring 의 「같다」 를 고친다"
    size: 중간
    held_by: 없음
    확신: 높음
  - id: RC6
    path: "plugins/quality-gates/tests/test_gh_repo.sh"
    anchor: "SSH 별칭 풀기 · 호스트 글자 검사는 이 스크립트만 한다"
    line: 3
    claim: "지금은 spec-distill 의 `gh_repo.resolve_ssh_host` 도 SSH 별칭을 풀고 글자를 검사한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/gh_repo.py#resolve_ssh_host (128)"
    fix: "「이 스크립트만」 을 지우고 짝 구현을 가리킨다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC7
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "Git.is_ancestor"
    line: 157
    claim: "조상 판정에서 `rc == 0` 만 보아 git 오류를 「조상 아님」 으로 읽는다. `team_check.is_ancestor`(69)도 같다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "branch_tip.py `_is_ancestor`(50)는 rc 가 0 · 1 밖이면 `Unmeasured` 를 올린다. CLAUDE.md 원칙은 확인하지 못한 것을 확인하지 못했다고 넘기라고 한다."
    fix: "세 자리가 rc 0 · 1 · 그 밖을 가르는 함수 하나를 쓰게 한다"
    size: 작음
    held_by: "없음 (두 파일 모두 PR #497 이 고치는 중)"
    확신: 높음
  - id: RC8
    path: "shared/settings/repo_defaults.py"
    anchor: "_read_blob"
    line: 532
    claim: "같은 로드맵 파일을 두 읽기가 다르게 받는다. `_read_blob` 은 모드 100644 만 받고 `roadmap_model.blob_reader`(197)는 100755 도 받는다. 실행 비트가 붙은 로드맵은 목록에는 뜨고 설정 해결에서 멈춘다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "shared/settings/roadmap_model.py#blob_reader (197)"
    fix: "받는 모드를 한 상수로 둔다"
    size: 한줄
    held_by: "없음 (repo_defaults.py 는 PR #495 도 고친다)"
    확신: 높음

  # ── 틀린 글 ──
  - id: RC9
    path: "shared/README.md"
    anchor: "두 락 모두 `/quality-gates:quality-pipeline` 의 차등 테스트가 고를 때만 돈다"
    line: 23
    claim: "지금은 `tools/suite/run-all.sh` 가 shared/tests 의 test_*.sh 를 모두 돌리므로 「고를 때만」 이 아니다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "tools/suite/run-all.sh 243 `find shared/tests plugins/*/tests -name 'test_*.sh'`, .devbrew.md 2 `test_command: bash tools/suite/run-all.sh`"
    fix: "문장을 지우거나 스위트가 돌린다고 고친다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC10
    path: "shared/README.md"
    anchor: "문서 리뷰 엔진 — 탐지·재비판 agent 둘, 앵커·라우팅·상태 스크립트 넷"
    line: 38
    claim: "개수가 틀렸다. 지금은 agent 셋(doc-critic · doc-critic-web · doc-recritic), 스크립트 여덟이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/docreview/scripts/ 에 docreview_{advice,anchor,ask,config,route,state}.py · nofollow_write.py · run_docreview_codex_reviewer.sh"
    fix: "개수를 빼고 하는 일만 적는다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC11
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "# Quality Gates — In-Turn Orchestrator (v19.0.0)"
    line: 45
    claim: "제목의 판이 설치 판과 다르다. SKILL.md 가운데 판을 적은 곳은 여기뿐이고, plugins · shared · tools 의 py · sh 에서 이 글자를 재는 곳은 찾지 못했다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/.claude-plugin/plugin.json 4 `19.11.1`"
    fix: "제목에서 판을 뺀다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC12
    path: "shared/codex/detect_codex.sh"
    anchor: "보안 컨트롤 훼손이다(CLAUDE.md:48)"
    line: 31
    claim: "CLAUDE.md 에 없는 문장을 근거로 인용한다. 자리: detect_codex.sh 31 · 49, shared/tests/test_copy_of_contract.sh 1164, shared/codex/runner_common.sh 65(사본 둘 포함)의 「Loud logging을 동반한 graceful degradation」, qg tests/spike/test_codex_json_extraction.sh 23."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "CLAUDE.md 에서 「kill switch」 · 「보안 컨트롤」 은 0건이다. 지금 글에 「Loud logging」 문장도 없다."
    fix: "인용을 지우고 이유만 남긴다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC13
    path: "shared/codex/runner_common.sh"
    anchor: "codex_findings_to_yaml.py:89-103 · synthesize_findings.py:37-42 · run_codex_reviewer.sh:92 · synthesize_artifact_findings.py:85-93"
    line: 37
    claim: "주석의 줄 번호 인용 넷이 모두 다른 자리를 가리킨다."
    touches: []
    decides: [OQ1]
    kind: 틀린정보
    harm: 낮음
    evidence: "`yaml_emit` 은 113, synthesize_findings 의 findings · verdicts 읽기는 95 · 121, run_codex_reviewer.sh 92 는 경로 절대화 줄, `_is_findings_doc` 은 96 이다."
    fix: "줄 번호를 빼고 함수 이름만 적는다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC14
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "뒤 과제가 명령줄 `delete` 를 더한다."
    line: 7
    claim: "이미 끝난 일을 앞으로 할 일로 적은 머리말이다. conductor_ledger.py 19 의 「(Task 5~7 이 자원 · 기록 절 · 감사 명령을 더한다)」 도 같다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "conductor_branch.py 987 `def delete` · 1056 `add_parser(\"delete\")`, conductor_ledger.py 2165 `def c_audit`"
    fix: "두 줄을 지운다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC15
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "이 파일의 bash 블록은 전부 이 머리의 줄들로 시작하고"
    line: 33
    claim: "사실이 아니다. 의존 확인(201) · 프로필(273) · ledger-guard(361) · codex(374, `SD=` 로 시작) 펜스는 그 머리로 시작하지 않는다. 루트 변수도 한 파일에서 `PR` 과 `SD` 둘이다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "같은 파일 201 · 273 · 361 · 374. tests/test_reviewing_brief_skill.sh 353–416 은 정한 블록만 머리 동일을 잰다."
    fix: "「전부」 를 실제 규칙으로 고치고 루트 변수를 하나로 맞춘다"
    size: 작음
    held_by: "없음 (이웃 #400 · #267)"
    확신: 높음
  - id: RC16
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "「이렇게 읽는다」 번역표와 그 뒤 워크트리 절"
    line: 84
    claim: "94–185 의 워크트리 절이 이 파일에 없는 절과 산출물(`## 확산` 1번 · `## 1. 원문` · `## 상태` · `## 확정 — proceed 게이트` · audit · seed)로 말하고, 84–92 의 번역표로 메운다. 같은 질문 절차가 context-build/references/worktree-entry.md 에 새 이름으로 또 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/spec-distill/skills/context-build/references/worktree-entry.md#질문. 옛 글자는 test_intent_sync_wrap.sh · test_request_framing_entry.sh · test_context_worktree_entry.sh(152 · 176 · 190)가 문다."
    fix: "절을 지금 이름으로 고쳐 쓰고 번역표를 걷는다. 테스트도 함께 고친다"
    size: 중간
    held_by: "이웃 #480 · #487"
    확신: 높음
  - id: RC17
    path: "plugins/spec-distill/scripts/check_brief.py"
    anchor: "frontmatter 키를 읽는 곳은 **여기 하나**다"
    line: 251
    claim: "같은 플러그인에 머리말을 따로 읽는 곳이 여럿이다. 「이 스크립트 안에서」 라는 뜻이면 맞지만 글은 범위를 적지 않았다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "RC20 의 자리들"
    fix: "범위를 적는다"
    size: 한줄
    held_by: 없음
    확신: 중간
  - id: RC18
    path: "shared/tests/test_plugin_root_no_cwd_fallback.sh"
    anchor: "지금 예약된 이름은 `QG` · `SD` · `PR` · `PA`"
    line: 85
    claim: "목록이 낡았다. project-init SKILL.md 는 `PI` 를 쓰고, `PA` 를 대입하는 SKILL.md · reference 는 없다. 코퍼스 글롭 `plugins/*/commands/*.md` 도 맞는 파일이 0개다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/project-init/skills/project-init/SKILL.md 29. references 의 루트 대입은 `QG=` · `SD=` 뿐이다(grep)."
    fix: "주석을 지금 이름으로 고치고 commands 글롭을 뺀다"
    size: 한줄
    held_by: 없음
    확신: 높음

  # ── 공허해진 것 · 죽은 것 ──
  - id: RC19
    path: "shared/tests/test_plugin_root_no_cwd_fallback.sh"
    anchor: "N_GUARD_FENCE_MIN=44"
    line: 507
    claim: "「오늘의 수로 핀한 하한」 이라는데 지금 루트 가드 줄은 143곳이다(SKILL.md 105 · reference 38). 100곳 가까이가 다른 꼴로 바뀌어 다른 축의 눈에서 빠져도 이 하한은 통과한다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "정본 가드 문장 grep 결과 19개 파일 143곳. 락이 펜스를 세는 방식과 단위가 다를 수 있다. 같은 파일 105 가 「핀은 내려가기만 한다」 는 한계를 스스로 적었다."
    fix: "하한 대신 파일별 원장과 등호로 바꾼다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC20
    path: "shared/settings/roadmap_model.py"
    anchor: "def frontmatter · def unquote"
    line: 61
    claim: "머리말 읽기가 여러 벌이고 규칙이 다르다. 본문을 본 것: roadmap_model `frontmatter`(같은 키는 첫 값, 안 닫히면 빈 값), repo_defaults `strict_frontmatter`(169, 중복 키 오류), check_brief `frontmatter_value`(248, 중복 거부), check_verbatim_coverage(157) · brief_review_state(67)(`---` 로 시작하기만 하면 받고 `\\n---` 에서 닫음), docreview_state `_split_frontmatter`(124) · `_after_frontmatter`(380, 앞뒤 공백 허용), conductor_state `parse_machine`(219). def 줄만 본 것: build_brief_bundle 82, seed_body 214, state_path 301, check_invocation_surface 97, entry_preflight 95, lookout_epics 143. 따옴표 벗기기도 다섯 벌이고 roadmap_model `unquote`(78)와 team_layout `_unquote`(69)는 글자까지 같다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 낮음
    evidence: "작은 함수라 20줄 락에 안 걸린다. run_docreview_codex_reviewer.sh 의 `_parse_frontmatter` 는 PyYAML 없이 돌려야 한다는 이유와 게이트 대조 테스트가 있어 의도한 별도 구현이다."
    fix: "먼저 글자까지 같은 `unquote` 를 합친다. 나머지는 엄격한 것과 느슨한 것 둘로 줄일 수 있는지 자리마다 본다"
    size: 중간
    held_by: 없음
    확신: 중간
  - id: RC21
    path: "shared/codex/runner_common.sh"
    anchor: "codex_extract_or_fallback"
    line: 196
    claim: "부르는 곳이 없다. 주석이 스스로 「지금 이 함수를 부르는 러너는 없다 … 지우는 것은 별도 PR 이다」 라고 적었다. 사본 둘에도 실려 배포된다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins · shared · tools 의 sh · py 를 이름으로 찾으면 정의 셋과 주석(test_codex_extractor_positive_marker.sh 91 포함)뿐이다. docs 는 이 이름으로 찾지 않았다."
    fix: "정본과 사본 둘에서 함수와 주석을 지운다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC22
    path: "plugins/quality-gates/tests/mocks/mock-codex-hang.sh"
    anchor: "mock-codex-*.sh (qg 넷 · spec-distill 넷)"
    line: 0
    claim: "가짜 codex 파일 여덟 개를 codex 대신 쓰는 테스트가 없다. auth-stderr · bad-json · exit1 세 쌍은 두 플러그인의 내용이 같은데, 이것을 읽는 곳은 두 사본이 같은지 재는 락뿐이다. qg 의 hang 과 spec-distill 의 valid-json 은 한쪽에만 있어 그 락도 보지 않는다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "테스트들은 mocks/{safe-v1,bin-stubs,capture-codex} 만 쓴다. test_codex_copies_agree.sh 276 의 하한 5 가 bin-stubs · safe-v1 과 이 셋을 센 수라, 지우면 이 하한도 2 로 내려야 한다."
    fix: "여덟 파일을 지우고 하한을 함께 고친다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC23
    path: "shared/tests/test_no_new_duplication.sh"
    anchor: "git ls-files 'plugins/*' 'shared/*'"
    line: 0
    claim: "`tools/` 가 코퍼스 밖이고 같은 파일 안의 되풀이를 보지 않는다. 20줄 미만이거나 한 글자라도 다르게 다시 짠 것도 못 본다. 아래 중복 항목이 모두 이 틈에 있다. 머리말 가까이 48줄은 「부록 A.4 의 knee.py」 를 쓰라고 하는데 어느 문서의 부록인지는 확인하지 못했다."
    touches: []
    decides: [OQ1]
    kind: 공허
    harm: 낮음
    evidence: "RC24 · RC25 · RC26 · RC27"
    fix: "`tools/*` 를 코퍼스에 더한다. 다시 짠 구현은 이 락으로 못 잡으므로 정본 함수 쪽에서 줄인다"
    size: 작음
    held_by: 없음
    확신: 높음

  # ── 따로 짠 같은 일 ──
  - id: RC24
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "drop_bundle() · `## 입력` 머리"
    line: 223
    claim: "경로 절대화 · 세션 · ROOT · STATE_DIR · DEGRADE_FALLBACK_FILE 로 된 12줄 안팎의 머리가 펜스마다 되풀이된다(40 · 83 · 212 · 287 · 480 · 521, 일부만은 107 · 162 · 387 · 684). `drop_bundle()` 은 223–230 과 298–305 에 같은 글자로 두 번 있다. spec-review 도 session-id · state-dir-for 줄을 열 곳쯤 되풀이한다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 낮음
    evidence: "새 셸마다 변수가 비어 되풀이한 것이고 test_reviewing_brief_skill.sh 353–416 이 같은지 잰다. 갈라지지는 않았고 부피가 문제다. 480 · 521 · 684 는 grep 줄로만 봤다."
    fix: "머리를 한 번에 내는 스크립트 하나로 옮긴다"
    size: 중간
    held_by: "이웃 #400 · #267"
    확신: 높음
  - id: RC25
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def write_atomic"
    line: 441
    claim: "원자 쓰기가 따로 아홉 벌이고 지키는 것이 다르다. 모드 보존: conductor_ledger 441 · raw_source 396 · roadmap_write 115 · docreview_state 1365. 보존하지 않음: conductor_state `save` 420 · control_plane `save_cache` 968(mkstemp 그대로), ledger_marker 37 · interview_state 267(0644 고정), nofollow_write 53(umask). ledger_marker `_atomic_write` 만 실패해도 임시 파일을 지우지 않고, `os.write` 를 한 번만 불러 짧은 쓰기를 확인하지 않는다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 낮음
    evidence: "아홉 곳의 본문을 읽었다. roadmap_write 119 주석은 짧은 쓰기를 막은 까닭을 적는다."
    fix: "shared/ 에 정본 하나(모드 보존 · 짧은 쓰기 · 정리)를 두고 옮긴다. 급하면 ledger_marker 의 임시 파일 정리만 먼저 고친다"
    size: 중간
    held_by: 없음
    확신: 높음
  - id: RC26
    path: "plugins/spec-distill/scripts/control_plane.py"
    anchor: "git_env · fetch_stamp"
    line: 605
    claim: "git 실행 감싸개가 15벌 이상이고 시간 상한과 환경이 제각각이다. 상한: merge_prep 419 는 120초, roadmap_draft_entry 40 은 30초, branch_tip 38 · merged_pr_range 31 · team_check 32 · roadmap_status 103 · conductor_ledger 93 은 없음. control_plane 은 roadmap_status 와 같은 환경 변수 넷을 다시 적었고 `fetch_stamp`(639)도 roadmap_status `fetched_at`(303)과 같은 논리다. 최상위 폴더 찾기도 일곱 벌 안팎이다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 낮음
    evidence: "lookout_collect 57 · lookout_doc 39 · lookout_epics 47 의 `_git` 은 def 줄 둘레만 보면 거의 같다. 이 차이가 실제로 문제를 낸 것이 RC7 이다."
    fix: "환경 · 시간 상한 · 종료 코드 가르기를 가진 실행 함수 하나로 새 코드부터 모은다"
    size: 큼
    held_by: "없음 (PR #495 · #497 · #508 이 같은 파일들을 고친다)"
    확신: 높음
  - id: RC27
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "git symbolic-ref"
    line: 114
    claim: "기본 브랜치를 한 파일 안에서 두 방법으로 찾는다. intent-sync 114 와 worktree-entry.md 67 은 맨 `git symbolic-ref`, 같은 파일의 337 과 30 은 `repo_defaults.py default-branch --check-remote` 다. epic-conductor/references/merge-prep.md 55 도 맨 명령이고 redecompose.md 25 는 `--check-remote` 없이 부른다. 스크립트에서는 merge_prep `current_ends`(432)가 origin/HEAD 가 없을 때 고치는 법 없이 git 오류만 낸다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "정본: shared/settings/roadmap_model.py 729–730 `DEFAULT_REF` · repo_defaults.py 464 `default_branch`. 그 밖에 다시 적은 곳: workspace.py 712, qg artifact_branch_guard.sh 18 · resolve-range.sh 110 · review-diff.sh 637, resolve-baseline.sh 63, compute-test-scope-candidates.py 280, project-init post-tool-use.py 45. project-init 과 workspace 는 repo_defaults 를 싣지 않아 따로 둘 이유가 있다."
    fix: "spec-distill 문서 펜스와 merge_prep 을 해결자 호출로 맞춘다"
    size: 작음
    held_by: "이웃 #480. 문서 쪽은 PR #506(merge-prep.md · redecompose.md), merge_prep.py 는 PR #508"
    확신: 높음
  - id: RC28
    path: "plugins/spec-distill/scripts/conductor_state.py"
    anchor: "acquire · release · takeover"
    line: 369
    claim: "세션 표지의 잡기 · 놓기 · 넘겨받기를 ledger_marker.py 의 `cmd_*`(47–97)와 거의 같은 논리로 다시 짰다. `_read_line` · `_atomic_write` 만 같은 것을 쓴다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/ledger_marker.py 47–97"
    fix: "값을 돌려주는 함수를 ledger_marker 에 두고 명령줄 쪽은 출력만 맡는다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC29
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def now() · def _now_stamp()"
    line: 105
    claim: "한 기계 상태 파일에 시각 꼴이 둘이다. PR 절의 「확인한 때」 는 시간대가 없고(`now()`, 2045 · 2144) 표지 이력 · 신뢰 · 질문 절은 `±HHMM` 이 있다. 읽는 쪽 꼴과는 맞아 지금 깨지는 곳은 없다. 다만 상태 브랜치로 다른 시간대의 기계와 나누면 PR 확인 때가 어긋나게 읽힌다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "conductor_state.py `_check_row` 197 · 206 · 213 은 시간대를 요구하고 PR 절은 꼴을 재지 않는다. control_plane.py 226 `PR_STAMP_FORMAT` 은 시간대 없는 꼴이다."
    fix: "PR 절도 시간대를 적고 읽는 쪽이 두 꼴을 받게 한다"
    size: 작음
    held_by: 없음
    확신: 중간
  - id: RC30
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "DONE = (\"머지됨\", \"끝남\")"
    line: 70
    claim: "작은 규칙과 상수도 따로 적혀 있다. 끝난 단계 묶음 네 벌(conductor_ledger 70 · conductor_branch 49 · roadmap_model 743 · roadmap_status 79). worktree 목록 해석 네 벌(conductor_ledger 168 · 273, workspace.py 690 둘레, post-tool-use 128). 브랜치 규칙 정규식 두 벌(conductor_branch 318 · post-tool-use 298). 사용자 설정 폴더 두 벌(repo_defaults 570 · session_record 63). 표 칸 가르기 세 벌(check_bundle_coverage 180 · roadmap_render 71 · walk_table 65)."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "지금은 값이 서로 같다. 뒤 둘(정규식 · 설정 폴더)은 배포 경계 때문에 따로 둔다고 주석이 밝히지만 두 구현을 맞대는 테스트는 찾지 못했다. roadmap_render · walk_table 은 def 줄만 봤다."
    fix: "끝난 단계 상수는 roadmap_model 의 것을 가져다 쓴다. 나머지는 손댈 때 합친다"
    size: 작음
    held_by: 없음
    확신: 중간
  - id: RC31
    path: "plugins/spec-distill/references/conducting-manual.md"
    anchor: "레포마다 다른 값은 박지 않고 읽는다"
    line: 7
    claim: "손으로 따르는 절차가 conducting.md 와 걸음 지시서의 규칙을 긴 문단으로 다시 적는다. 이 줄은 conducting.md 16 과 같은 문단인데 manual 에만 「없으면 superpowers 기본 폴더 … 레포 설정 파일에 올리자고 알린다」 가 더 있다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/references/conducting.md 16. manual 은 14줄까지만 읽어 다른 갈라짐은 확인하지 못했다."
    fix: "manual 은 다른 점만 적고 나머지는 conducting.md 를 가리킨다"
    size: 중간
    held_by: "PR #506 · #507 이 두 파일을 모두 고친다"
    확신: 중간
  - id: RC32
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "진입 단계 표의 넷째 행"
    line: 30
    claim: "감시줄 표 넷째 행의 「정책 설정과는 무관하다.」 가 여섯 SKILL.md 에는 있고 quality-pipeline 30 · artifact-critique 29 · epic-conductor 31 에는 없다. 진입 단계 블록에서 찾은 유일한 갈라짐이다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "있는 곳: context-build 33 · intent-sync 33 · roadmap-draft 29 · roadmap-status 31 · spec-review 34 · project-init 24. test_entry_dep_needs.sh 는 ok 줄과 rc 3 행만, test_switch_tables.sh E · E2 는 첫 문단과 질문만 잰다."
    fix: "아홉 곳을 한 글로 맞춘다"
    size: 한줄
    held_by: "없음 (epic-conductor SKILL.md 는 PR #506 이 고친다)"
    확신: 높음
  - id: RC33
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "루트 미해석 가드의 복귀 문장 꼬리"
    line: 165
    claim: "대부분의 가드에 붙은 복귀 문장이 165 · 489 · 517 · 735 · 829 · 889 에는 없다. 리뷰 없이 끝나는 출구에 붙인다는 규칙이라 의도일 수 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "489 · 517 은 모델 등급 펜스, 735 뒤는 승인 뒤로 보인다. 165 의 본문은 읽지 않았다. test_plugin_root_no_cwd_fallback.sh 는 꼬리가 있어도 없어도 받는다."
    fix: "165 가 리뷰 전 출구인지 보고 맞으면 꼬리를 붙인다"
    size: 한줄
    held_by: 없음
    확신: 낮음
unanswered: "락이 지금 통과하는지, copy-of 사본의 바이트와 심볼릭 링크가 온전한지는 재지 못했다(실행 도구가 없다). RC1 · RC5 도 코드로만 읽었고 재현하지 않았다."
```

**(가) 사본**
- `copy-of:` 물리 사본은 12개다: project-init 의 `devbrew-python.sh`, 두 플러그인의 `codex_jsonl.py` · `codex_prompt_common.py` · `gc_common.py` · `runner_common.sh`, spec-distill 의 agent 셋. 정본은 모두 `shared/` 에 있고 락의 대상이다.
- 표시 없이 내용이 같은 파일은 `mock-codex-*` 세 쌍만 찾았다(RC22). 이름이 겹치는 파일 위주로 봤고 전체 해시 대조는 아니다.
- 이름이 같은 `hookprobe` 와 `seamprobe` 의 `dump.py` 는 다른 구현이다. project-init 의 세 전략 템플릿은 전략마다 달라야 하는 글이라 결함으로 세지 않았다.

**(나) 되풀이 블록**
- 루트 미해석 가드는 19개 파일 143곳이 정본 문장과 맞고, 갈라진 자리는 복귀 꼬리(RC33)뿐이다.
- 모델 등급 펜스 · 의존 확인 펜스 · 루트 변수 안내 문장은 전용 락이 지키고, 갈라진 자리는 보지 못했다. quality-pipeline 357–362 의 다른 꼴은 `test_skill_run_contract.sh` 가 따로 잠근 의도다.
- project-init 에 「계속할까?」 질문이 없는 것도 `test_switch_tables.sh` 271–274 가 잠근 의도다.

## 못 본 것
- **def 줄이나 grep 으로만 본 것**: `state_path.frontmatter_scalars`, `seed_body.frontmatter_problems`, `build_brief_bundle.redact_frontmatter`, `lookout_*` 의 `_git`, `roadmap_render._split_row`, `walk_table`, `conductor_toc`, `qg_review_archive.sections`, `merge_check.stamp` 와 `suite_lock.stamp`(같은 구현으로 보임).
- **일부만 읽은 것**: SKILL.md 가운데 reviewing-brief 391줄 뒤, spec-review 136줄 뒤, quality-pipeline 111줄 뒤, context-build 117줄 뒤, roadmap-draft 91줄 뒤. `conducting-manual.md` 15줄 뒤.
- **확인하지 못한 의심**
  - `qg_review_state._write`(379)와 `qg_review_file.write_review`(291)가 원자 쓰기인지.
  - `roadmap_draft_entry` 가 「커밋 펜스의 awk 와 같은 규칙」 이라 적은 것(65 · 109)을 맞대는 테스트가 있는지.
  - `run_artifact_codex_reviewer.sh` 와 `run_codex_reviewer.sh` 는 산출물을 `: >` 로 비워 링크를 따라가는데 문서 리뷰 러너는 `nofollow_write.py` 를 쓴다. qg 쪽을 일부러 뺀 것인지 모른다.
- `held_by: 없음` 은 `issues/` · `prs/` 를 낱말로 찾아 나오지 않았다는 뜻이다. 이슈와 PR 본문을 모두 읽지는 않았다.

## 이 구역 한눈에
- 표시된 사본과 SKILL.md 의 큰 되풀이 블록은 전용 락이 있고 거의 갈라지지 않았다. 갈라짐은 20줄 락이 못 보는 「같은 일을 다시 짠 작은 구현」 에 몰려 있다.
- 먼저 고칠 것은 RC1(문서 리뷰 엔진이 펜스를 안 보고 줄을 써넣음), RC3(codex 실패 산출물의 꼴이 둘), RC5(gh 레포 이름 규칙이 둘), RC7(git 오류를 「조상 아님」 으로 읽음)이다.
- 한 줄 수리(RC4 · RC6 · RC9–RC11 · RC14 · RC17 · RC18 · RC32)는 PR 하나로 묶을 만하고, 큰 중복(RC20 · RC25 · RC26)은 열린 PR #495 · #497 · #508 과 파일이 겹치니 그 뒤가 낫다.
~~~~

### 조사 27 — repo-researcher · R1 · 묶음 1
~~~~
레포 뿌리: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` (아래 `path` 는 이 뿌리 기준 상대경로)

방법: 읽기 · 검색만 했다. 상태 계산 스크립트나 테스트를 돌린 것은 없다. (가)의 원인도 파서 코드와 로드맵 글을 눈으로 견준 결과다.

줄임말: `RM/` = `docs/superpowers/roadmaps/`, `SPECS/` = `docs/superpowers/specs/`. `path` 칸에는 온 경로를 적었다.

```yaml
repo_claims:
  # ── (가) 형식 깨짐 ──
  - id: RC1
    path: "docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/roadmap.md"
    anchor: "- F5 · 결정 · 2026-11-25 · 「PR 332 가 한 판 더 두지 않고 지운 옛 스크립트 하위 명령과 인자를 어떻게 할까요?」"
    line: 125
    claim: "에픽 여덟이 모두 「로드맵 형식 깨짐」 으로 나오는 원인은 이 한 줄이다. 「결정」 줄은 결정 블록만 받는데 F5 는 `묶음: F5.md` 이고 `완료` 칸이 없는 묶음 블록이다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "shared/settings/roadmap_model.py#parse_roadmap 498–501행 — (종류 == 결정) 과 (블록 == decision) 이 다르면 오류. 오류가 하나라도 있으면 plugins/spec-distill/scripts/roadmap_status.py 의 build 가 `_unknown_blocks(…, \"로드맵 형식 깨짐\")` 로 모든 블록을 알 수 없음으로 낸다. 로드맵 열한 개의 `결정|머지` 줄을 모두 찾아 견줬고, 나머지(P3 · P4 · F1 · E0 · E4 · E2 · E3)는 모두 `완료: 결정 기록` 블록이다. 다른 형식 위반은 눈으로 찾지 못했다."
    fix: "125행을 결정 기록에서 빼고 F5 설계문서의 `## 지휘 기록` 으로 옮긴다. 고친 뒤 상태 계산을 한 번 돌려 확인한다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  # ── 여러 로드맵에 걸친 틀린 정보 ──
  - id: RC2
    path: "docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md"
    anchor: "`DEVBREW_SPEC_DISTILL_DISABLE=1` 로 꺼 두면 spec-distill 전체(리뷰 · 상태 계산 포함)가 꺼진다"
    line: 102
    claim: "은퇴한 끄기 변수로 플러그인 전체가 꺼진다는 문장이 로드맵 여섯의 `## 지휘 절차` 에 남아 있다. 도는 로드맵은 이것과 지휘 맥락 경제(:149) 둘이고, 끝난 것은 2026-10-11(:233) · framing(:112) · qg-epic(:94) · test-method(:66) 다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/spec-distill/CHANGELOG.md 686행 부근 「대신: Claude Code 의 플러그인 끄기」(PR #347). plugins/spec-distill/templates/roadmap-template.md:15 에서는 이미 빠졌다. 옛 로드맵 줄을 견주던 테스트 갈래도 2026-12-02 PR #375 로 지워져(docs/removed-tests.md:199) 고쳐도 걸리는 테스트를 찾지 못했다."
    fix: "도는 로드맵 둘의 안내 줄을 지금 템플릿 문장으로 바꾼다. 끝난 넷은 기록으로 둘지 정한다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  # ── (나) 끝나지 않은 에픽 ──
  - id: RC3
    path: "docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md"
    anchor: "- 브랜치: feature/single-spec-conductor"
    line: 18
    claim: "E1 은 PR 둘로 나뉘는데 브랜치가 하나만 적혀 있다. 이대로 #507 이 머지되면 절반만 끝난 E1 이 머지됨으로 계산된다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 높음
    evidence: ".claude/survey-2026-12-23/prs/503.md — 둘째 브랜치 `feature/single-spec-conductor-entry` 와 새 파일 셋(deferral.py · deferrals.md · single-roadmap.md)의 예약을 더한다"
    fix: "#503 을 #507 보다 먼저 머지한다."
    size: 한줄
    held_by: "#503"
    확신: 높음

  - id: RC4
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E5 — 새 형식 켜기와 받는 길 · 「나누지 않는 일을 리더로 넘기기(로드맵 없이 과제 폴더 하나로 받는 길과 보내는 쪽의 끝)」"
    line: 100
    claim: "이 범위는 single-spec-conductor E1(하나짜리 일의 지휘자 길)과 겹친다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 중간
    evidence: "#503 이 E5 에서 옛 형식 몫을 빼고 이슈 #499 가 넘긴 새 형식 몫을 넣는다. 2026-12-23-single-spec-conductor/roadmap.md:16 도 #499 를 가리킨다."
    fix: "#503 머지로 풀린다."
    size: 한줄
    held_by: "#503"
    확신: 높음

  - id: RC5
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md"
    anchor: "### E5 — 탐지 교체와 남은 기능의 처분 · 「- 의존: E4」 · 「순서 이유: 교체는 재기의 결과가 있어야 설계할 수 있다」"
    line: 72
    claim: "이 로드맵만 읽으면 E4 가 머지됐으니 E5 를 지금 시작할 수 있다. 상대 로드맵은 E5 가 skill-size-compaction E5 뒤에 온다고 적는데 이 로드맵에는 그 말이 없다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 높음
    evidence: "2026-12-23-skill-size-compaction-brief/roadmap.md:56 「qg 다시 짜기 로드맵의 E5 가 이 에픽 뒤에 한다」 · :111 K18 · E5.md:252. 이 로드맵에서 `2026-12-23` · `skill-size` 를 찾으면 0건이다. 두 에픽은 같은 `quality-pipeline/SKILL.md` 와 `qg-review.md` 를 고친다."
    fix: "qg-rethink E5 의 「안 한다」 에 「막힘 — skill-size-compaction E5 머지」 를 적는다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC6
    path: "docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md"
    anchor: "### E9 — 「조사에서 가르지 못한 자리(seed 를 산문 문단으로만 쓰게 하는 검사 · 모델이 자기 편집을 스스로 승인하지 않게 하는 질문 · …)」"
    line: 78
    claim: "E9 이 사용자가 정할 자리로 든 넷 가운데 「자기 편집 승인 질문」 은 이미 사라졌다. seed 검사는 `check_seed.py` 가 지워지고 옛 seed 를 읽는 함수만 남았다. 같은 글이 E9.md:22 에도 있다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "같은 로드맵의 inventory/refresh-2026-12-21/E9.md:595–618. `check_seed` · `seed_edit_screen` 은 plugins · shared · tools 에서 CHANGELOG 와 테스트에만 나온다. 의도 맞추기를 다시 지은 #475 의 결과다."
    fix: "E9 범위에서 사라진 항목을 빼고, seed 읽기 걷기는 이슈 #487 을 가리킨다."
    size: 작음
    held_by: "obvious-tradeoff-text E9 · #487"
    확신: 높음

  - id: RC7
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md"
    anchor: "### E1 — 경로 예약: plugins/spec-distill/scripts/roadmap_status.py, …, plugins/spec-distill/README.md"
    line: 20
    claim: "예약 여섯 파일에 E1 이 실제로 만들고 고치는 자리가 없다. `scripts/lookout_*.py`, 화면 폴더 `plugins/spec-distill/herdr/lookout/`, 여는 skill, `shared/settings/repo_defaults.py` 가 빠졌다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "기본 브랜치에 lookout_collect · doc · epics · github · sessions.py 다섯이 이미 있다(#477). 열린 PR #495 가 나머지를 더한다."
    fix: "로드맵 수정 PR 에서 E1 예약에 그 자리를 더한다. 계획 3(`feature/lookout-roadmap-views`)이 아직 남아 있다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC8
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "R5 경로 예약의 `plugins/spec-distill/scripts/conductor_mail.py` · E4 경로 예약의 `docs/superpowers/roadmaps/designer/`, `docs/superpowers/roadmaps/writer/`"
    line: 142
    claim: "도는 에픽의 예약에 없어진 경로가 있다 — R5(:142)의 conductor_mail.py, E4(:93)의 designer/ · writer/. obvious-tradeoff-text E6(:58)의 `docs/philosophy/` 도 없다."
    touches: []
    decides: [OQ1, OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "conductor_mail 은 #360, designer · writer 는 #473, docs/philosophy 는 #390 이 지웠다. Glob 0건이고 `RM/` 에는 leader/ · worker/ 만 있다. E4 의 둘은 그 에픽이 스스로 지운 것이라 남아도 해가 거의 없다."
    fix: "다음 로드맵 수정 PR 에서 R5 와 E6 의 없는 경로를 뺀다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC9
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md"
    anchor: "### E4 — 「리뷰어를 세션으로 옮길지 확인 뒤 사용자와 정하기(품질 게이트 담당자도 함께)」"
    line: 45
    claim: "품질 게이트 담당자를 세션으로 옮기는 일을 두 로드맵이 받고 있다. 지휘 맥락 경제의 E2 설계는 같은 일을 R5 로 넘겼다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 중간
    evidence: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md:530 「품질 게이트 담당자를 세션으로 … | R5 |」. R5 의 범위 문장에는 이 항목이 없고 「안 한다: 새 기능」 이다."
    fix: "한쪽으로 정하고 다른 쪽 줄에 그 로드맵을 적는다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC10
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "「보내는 글 틀을 쪼갤지 … | R5 |」 · 「품질 게이트 절차 파일(79KB)을 자리별로 쪼갤지 … | R5 |」"
    line: 532
    claim: "R5 로 넘긴 두 행(:532 · :533)을 skill-size-compaction 이 새로 맡았다. 넘긴 쪽 표는 아직 R5 라 열린 넘김으로 남는다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 중간
    evidence: "2026-12-23-skill-size-compaction-brief/roadmap.md:55(E5 「qg-review.md 나누기」) · :65(E6 「conductor-dispatch.md 를 다시 재고 넘으면 … 나누기」)"
    fix: "두 행의 이유 칸에 새 로드맵이 맡았다고 적고 R5 가 받지 않음을 밝힌다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC11
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E6 — 원칙이 내려가고 올라가는 길 · 「devbrew 의 CLAUDE.md 원칙을 HANDBOOK 으로 옮기기」"
    line: 112
    claim: "skill-size-compaction E1 은 CLAUDE.md 에 원칙 한 줄을 더하고, 이 에픽은 그 원칙들을 HANDBOOK 으로 옮긴다. 둘 다 CLAUDE.md 와 docs/plugin-authoring.md 를 예약했는데 이 블록에는 상대 로드맵이 적혀 있지 않다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 낮음
    evidence: "2026-12-23-skill-size-compaction-brief/roadmap.md:15 가 「원칙을 옮길 로드맵 … 에 알리기」 를 범위에 둔다. 알리는 일은 계획돼 있고 아직 하지 않았다."
    fix: "E6 에 새 원칙 한 줄도 옮길 대상이라고 적는다."
    size: 한줄
    held_by: "skill-size-compaction E1"
    확신: 중간

  - id: RC12
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "「옮긴 질문의 선택지 이름을 줄이지 않는다는 문장 … | E4 |」"
    line: 539
    claim: "지휘 맥락 경제 E4 의 계획 4(`feature/team-layout-wording`, PR 없음)는 옮긴 질문의 글자를 지키라는 문장을 더하려 한다. 열린 PR #506 은 옮긴 질문을 대조하는 agent 를 지우고 지휘 문서의 화면 글 지시를 걷는다. 방향이 부딪힐 수 있다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: ".claude/survey-2026-12-23/prs/506.md(relay-checker 삭제) · 지휘 맥락 경제 roadmap.md:89 「옮긴 질문의 선택지 이름을 줄이지 않는다는 문장 … 계획 4」 · :93 예약의 relay-checker.md"
    fix: "계획 4 설계 대화에서 #506 뒤에도 그 문장이 필요한지 먼저 묻는다."
    size: 한줄
    held_by: "#506 · 지휘 맥락 경제 E4"
    확신: 낮음

  # ── (다) 넘김 ──
  - id: RC13
    path: "docs/superpowers/specs/2026-12-08-qg-generated-files-design.md"
    anchor: "## 미룸 — 받는 곳 E4 인 다섯 행"
    line: 404
    claim: "qg-rethink E1 이 E4 로 넘긴 다섯(접근 3 · codex 와 재비판 입력 나누기 · 크기 숫자 셋 · 해시 lock 파일 · 묶음 수 상한)은 정해지지 않았다. E4 가 머지돼 상태 계산은 「처리됨」 으로 낸다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "2026-12-07-qg-rethink-brief/replay-results.md:305 「이 측정은 다섯 가운데 어느 것도 정할 만큼 재지 못했다 … E5 설계의 첫 걸음에서 사용자와 정한다」. E5.md:266 의 「받는 것」 에는 다섯이 없다. shared/settings/roadmap_model.py#handoff_rows 는 받는 에픽이 머지되면 「처리됨」 을 낸다."
    fix: "받는 곳을 E5 로 바꾸고 E5 범위에 「E1 이 넘긴 다섯을 받을지 정하기」 를 더한다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC14
    path: "docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md"
    anchor: "「화면 글 지시 두 문장(`skills/spec-review/SKILL.md` …) … | 로드맵 `2026-11-29-obvious-tradeoff-text-brief` 의 E10 |」"
    line: 572
    claim: "받는 곳 칸이 다른 로드맵을 글로 가리켜 상태 계산은 「받는 곳 없음」 으로 낸다. 받는 E10 의 범위와 묶음에는 이 넘김이 이름으로 적혀 있지 않다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 낮음
    evidence: "shared/settings/roadmap_model.py#receiver_ok — 같은 로드맵의 에픽 번호나 `#<숫자>` 만 받는다. E10 범위는 spec-review skill 을 통째로 들어 실제 일은 덮일 가능성이 크다."
    fix: "E10 의 「받는 것」 에 이 두 문장을 한 줄로 적는다."
    size: 한줄
    held_by: "obvious-tradeoff-text E10"
    확신: 중간

  - id: RC15
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### R5 — 이전 · 재측정 · 「한다: 설계문서 지휘 기록 · 에픽 묶음 이전, 도는 로드맵 이전, 옛 장치 정리, 재측정 비교, … / 안 한다: 새 기능」"
    line: 138
    claim: "앞 에픽 설계 일곱이 R5 를 받는 곳으로 적은 미룸 행이 44개 이상인데 R5 의 범위는 그 행들을 받는다고 적지 않는다. 다른 서버 길 재기, 상태 브랜치 스크립트의 가장자리 수리 같은 것은 지금 범위로는 받기 어렵다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "docs/superpowers/specs/ 의 2026-11-19-conductor-state-branch(422–450행 가운데 20) · 2026-11-14-team-file-contract(8) · 2026-11-29-mail-retire(332–337, 6) · 2026-11-24-leader-step-guides(529–533, 5) · 2026-11-18-conductor-walk-gates(2 이상) · 2026-11-22-session-workers(2) · 2026-11-25-team-layout-repairs(567, 1 — 「범위를 넓히는 재분해가 필요하다」 고 스스로 적음)"
    fix: "R5 설계 전에 행을 모아 받기 · 하지 않기 · 이슈로 가른 뒤 범위를 고친다."
    size: 중간
    held_by: "지휘 맥락 경제 R5"
    확신: 중간

  - id: RC16
    path: "docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md"
    anchor: "「CLAUDE.md 「런타임 상태」 의 수명 목록에 … 상태 브랜치가 없다 | R5」 · 「형제 스크립트에 남은 … `conductor_mail.py` | R5」 · 「… STATUS · 편지 · 받음 줄을 찾지 못한다 | R5」"
    line: 431
    claim: "R5 로 넘긴 행 가운데 대상이 사라진 것이 있다. :431 은 없는 절을 고치라 하고, :444 는 세 스크립트 중 하나가 없으며, :437 은 편지 부분이 없다. 묶음 R5.md:62 의 OQ46(편지함 발신 확인)도 「열림」 으로 남아 있다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 중간
    evidence: "CLAUDE.md 의 절은 원칙 · Git Workflow · 플러그인 · 글 넷뿐이다. 편지 장치는 #360 이 걷었다."
    fix: ":431 과 OQ46 은 대상 없음으로 닫고, :437 · :444 는 남은 부분만 남긴다."
    size: 작음
    held_by: "지휘 맥락 경제 R5"
    확신: 높음

  - id: RC17
    path: "plugins/spec-distill/references/conducting-step-6.md"
    anchor: "「이미 머지됐으면 `ledger add --section \"쌓인 기록\"` 으로 쌓아 다음 로드맵 수정 PR 본문 `## 지휘 기록` 절에 싣는다」"
    line: 8
    claim: "받는 에픽이 이미 머지된 넘김은 확인 줄을 PR 본문에 남기게 하는데, 상태 계산은 받는 쪽 설계문서의 확인 줄만 읽는다. 그래서 확인해도 「처리됨 — 확인 전」 에 머문다. 레포 설계문서 전체에서 넘김 확인 줄은 한 파일의 2건뿐이다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 중간
    evidence: "shared/settings/roadmap_model.py#handoff_rows(records 는 받는 에픽 설계문서의 `## 지휘 기록`) · `넘김 확인 ·` 검색 결과는 SPECS/2026-10-17-epic-conductor-design.md 하나. PR 본문에 남은 확인 줄은 세지 않았다."
    fix: "확인을 계산이 읽는 자리에 남기게 하거나, 「확인 전」 표시를 걷을지 정한다."
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC18
    path: ".claude/survey-2026-12-23/issues/321.md"
    anchor: "「지휘 로드맵이 맡을 에픽을 정한다」"
    line: 37
    claim: "테스트 방식 로드맵이 지휘 로드맵으로 넘긴 「스위트 잠금을 레포에 하나로」 는 받은 에픽이 없다. 지휘 맥락 경제 로드맵에 #321 이 나오지 않는다."
    touches: []
    decides: [OQ2, OQ3]
    kind: 갈라짐
    harm: 낮음
    evidence: "로드맵 열한 개에서 `#321` 은 2026-11-29-issue-337-followup-brief/roadmap.md:88 에만 나온다. 이슈의 2026-11-29 상태 확인도 「받은 에픽은 찾지 못했다」 다."
    fix: "R5 가 받을지, 이슈로만 둘지 정한다."
    size: 한줄
    held_by: "#321"
    확신: 중간

  # ── (라) HANDBOOK · leader · worker ──
  - id: RC19
    path: "docs/superpowers/roadmaps/leader/CLAUDE.md"
    anchor: "## 할 일 (leader/CLAUDE.md · worker/CLAUDE.md · HANDBOOK.md 셋)"
    line: 1
    claim: "세 파일을 싣는 것은 team 형식의 시작 묶음인데, 이 레포에는 `layout: team` 인 로드맵이 하나도 없다. 지금 devbrew 의 지휘에서는 묶음을 거쳐 읽히지 않는다. 버릴 것은 아니고 E5 가 켜기를 기다리는 상태다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 낮음
    evidence: "`^layout:` 검색이 docs/superpowers/roadmaps 전체에서 0건. 읽는 코드는 plugins/spec-distill/scripts/start_bundle.py:105(role_doc). 이슈 #445 도 같은 사실을 적었다. test_team_docs.py · test_team_files.py · test_merge_prep.py 가 레포의 사본이나 틀을 읽으므로 지우면 테스트가 깨진다."
    fix: "지우지 않는다. E5 로 켜기 전까지 규칙을 여기에만 적지 않는다."
    size: 한줄
    held_by: "지휘 맥락 경제 E5 · E6 · #445"
    확신: 높음

  - id: RC20
    path: "docs/superpowers/roadmaps/worker/CLAUDE.md"
    anchor: "- 본 테스트 실패 이름은 결과 파일에 `본 실패: <이름>` 줄로, 쓴 미리 받은 답은 `미리 받은 답: <자리> — <답>` 줄로 「끝」 줄 앞에 적는다."
    line: 15
    claim: "이 줄은 두 줄을 줄 머리에 써야 한다는 것, 이름을 러너가 낸 글자 그대로 적어야 한다는 것, 적을 것이 없을 때의 꼴을 말하지 않는다. 글대로 `미리 받은 답: 없음` 을 쓰면 결과 파일이 거절된다. 틀 role-worker.md 도 같다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md:575–577. 켜진 team 로드맵이 없어 지금 겪는 일꾼은 없다."
    fix: "E4 계획 4 에서 틀 · 사본 · start_bundle.py 의 문장을 함께 고친다."
    size: 작음
    held_by: "지휘 맥락 경제 E4 계획 4 (feature/team-layout-wording, PR 없음)"
    확신: 높음

  # ── 구역 밖에서 걸린 것 ──
  - id: RC21
    path: "plugins/spec-distill/README.md"
    anchor: "**Graceful degradation with loud logging (CLAUDE.md 런타임 상태 & 훅)**"
    line: 154
    claim: "README 가 지금 CLAUDE.md 에 없는 절을 근거로 인용한다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "CLAUDE.md 에 「런타임 상태」 0건. 절은 원칙 · Git Workflow · 플러그인 · 글뿐이다."
    fix: "괄호 인용을 뺀다."
    size: 한줄
    held_by: "없음"
    확신: 높음
unanswered: "RC1 을 고친 뒤 상태 계산이 실제로 풀리는지(실행 도구 없음), 끝난 로드맵의 넘김이 PR 본문에서 확인됐는지는 답하지 못했다."
```

## 확인했으나 결함이 아닌 것
- **틀과 사본:** `leader/CLAUDE.md` · `worker/CLAUDE.md` · `HANDBOOK.md` 를 `plugins/spec-distill/templates/team/` 의 틀과 나란히 읽었고 글이 같았다. 의도한 사본이다. 리더 문서의 규칙(비우기 권하기 · 한 문장짜리 작은 고침 · `team_rules.py check`)은 참고 파일에도 같은 말이 있다. #506 이 leader 쪽 틀과 사본을 함께 고친다.
- **`references/conducting.md` 끝 절 「손으로 따르는 절차」:** 로드맵과 템플릿의 가리킴은 유효하다. 그 절이 `conducting-manual.md` 를 다시 가리킨다.
- **skill-size-compaction E2–E6 의 `경로 예약: 없음`:** 「막힘 —」 줄이 있는 에픽의 정해진 꼴이다(`conducting-step-3.md` · `conducting-step-6.md`).
- **로드맵 템플릿의 낱말:** 이미 「리더」 로 바뀌었다.
- **과제의 에픽 목록에 더할 것:** obvious-tradeoff-text 는 E10 · E11 도 끝나지 않았고 PR 이 없다. E8 은 #506 으로 열려 있다.

## 못 본 것
- 스크립트와 테스트를 돌리지 않았다. RC1 의 묶음 머리말 검사(`collect_assigned`)와 위험 번호 대조가 따로 오류를 내는지 모른다.
- 끝난 로드맵 넷(2026-10-11 · qg-epic · test-method · issue-337)은 결정 기록 · 예약 · 넘김 줄만 검색했고 전문은 읽지 않았다.
- 미룸 표는 설계문서의 받는 곳 칸을 검색해 봤다. `2026-11-18-conductor-walk-gates-design.md` 는 477행까지만 봐서 RC15 의 수는 하한이다.
- PR 본문의 넘김 확인 줄은 세지 않았다. `prs/495.md` 는 앞 절반만 읽었다.
- `conducting-team.md` 와 `team-files.md` 는 일부 절만 읽었다. 결과 파일 형식(§5)과 worker 문서의 낱낱 대조는 E4 설계의 미룸 표에 기댔다.

## 이 구역 한눈에
- 형식 깨짐은 결정 기록 한 줄(framing 로드맵 125행)이 원인이고, 지금 가장 급한 것은 #503 을 #507 보다 먼저 머지하는 일이다.
- 로드맵끼리 서로의 순서와 몫을 모른다 — qg-rethink E5 의 순서, 품질 게이트 담당자, 참고 파일 쪼개기가 두 로드맵에 걸쳐 있다.
- 넘김은 R5 에 44행 넘게 쌓였고 일부는 대상이 사라졌다. HANDBOOK · leader · worker 는 틀과 같지만 team 형식을 켠 로드맵이 없어 아직 쓰이지 않는다.
~~~~

### 조사 28 — repo-researcher · R1 · 묶음 1
~~~~
레포 루트: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup (아래 path 는 이 루트 기준). 읽기만 했고 테스트는 돌리지 않았다(Bash 없음).

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/README.md"
    anchor: "이 플러그인이 instantiate하는 devbrew 철학."
    line: 69
    claim: "Law 1–3 · P<n> · AP<n> 의 정의 문서가 지워졌는데 산 글이 그 번호를 규칙의 근거로 든다. 이름만 남고 뜻을 찾을 자리가 없다. 자리: spec-distill README(69–138) · quality-gates README(16–64) · quality-pipeline/SKILL.md(51 · 603 「철학이 …」 · 1479 P17 · 1626 · 1634 P21) · artifact-critique/SKILL.md(48 · 377 · 444) · project-init/SKILL.md(88 · 136 · 180 「Law 1 구조적 게이트」) · trivia-escape.md(3 · 10 「philosophy P12」) · compression.md:70(「철학 P23」) · proceed-gate.md(15 · 117 · 130 · 134) · redecompose.md:3 · context-build/SKILL.md(9 · 122 · 173 · 594) · 두 플러그인의 agent 정의 · docs/testing.md:147 · shared/codex/prompt-preamble.md · shared/README.md:30. 넓은 정규식으로 센 상한은 CHANGELOG · 테스트를 넣어 143개 파일 609줄이고, 무관한 매치가 섞여 있다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "docs/philosophy/ 에 파일이 없다. docs/removed-tests.md:243 「PR #390 이 철학 문서와 그 받는 단언을 함께 지웠다」. 지금 CLAUDE.md 에는 「원칙」 한 줄뿐이고 번호 정의가 없다. docs/superpowers/specs/2026-12-05-issue-337-prose-repairs-design.md:28 · :40 이 이 문제를 적고 Non-goal 로 넘겼다."
    fix: "번호를 뜻으로 바꾸거나(예: 「쓴 쪽이 승인하지 않는다」) 지운다. 모델이 읽는 SKILL · reference · agent 부터 하고 README 는 뒤에 한다. 번호를 무는 테스트(RC3)를 같은 PR 에서 고친다."
    size: 큼
    held_by: "없음"
    확신: 높음

  - id: RC2
    path: "plugins/spec-distill/references/docreview-profiles/design-doc.md"
    anchor: "Law 1·2·3 과 kill switch 는 어떤 모드에서도 안 자른다."
    line: 91
    claim: "리뷰어가 받는 프로필이 「Law 1·2·3」 을 잘라선 안 되는 것으로 지시하지만 그 셋이 무엇인지 프로필에도 레포에도 정의가 없다. 같은 문장이 docreview-profiles/brief.md:74 에도 있다. RC1 과 같은 뿌리지만 판정에 쓰이는 지시라 따로 적는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "docs/philosophy/ 없음 · CLAUDE.md 에 Law 정의 없음"
    fix: "Law 셋을 그 자리에서 뜻으로 풀어 쓴다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC3
    path: "plugins/spec-distill/tests/test_stage_prose_trim.sh"
    anchor: "철학 번호 P17 · P21 · P23 이 남아 있는지 보는 단언"
    line: 86
    claim: "정의가 사라진 번호가 산 글에 남아 있어야 통과하는 테스트가 있어 RC1 을 고치면 붉어진다. quality-gates/tests/test_plain_readme.sh:15 도 `## Principles Instantiated` 제목을 「레포 규칙 이름」 이라며 요구한다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "정의 문서가 PR #390 으로 삭제됨. docs/removed-tests.md:267 은 test_plain_readme.sh 15행 단언을 일부러 남겼다고 적는다."
    fix: "번호 대신 지킬 뜻을 무는 단언으로 바꾸거나, docs/testing.md 의 승인 절차로 지운다."
    size: 작음
    held_by: "없음"
    확신: 중간

  - id: RC4
    path: "docs/plugin-authoring.md"
    anchor: "P8(Determinism Economy) 위반이다"
    line: 25
    claim: "플러그인을 만들 때 읽으라는 지침이 없는 P8 을 금지 근거로 들고(25), 정의가 사라진 「Laws 1–2를 embody」 · 「Law 3를 embody」(33–34)와 README 의 「Principles Instantiated」 절(11)을 요구한다. 새 플러그인 작성자는 이 요구를 채울 근거를 찾을 수 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "docs/philosophy/ 없음. docs/superpowers/intent/2026-12-06-model-routing-brief-context.state.md:247 「철학 문서는 삭제됐으니 그 인용은 현재 근거가 못 된다」"
    fix: "25행은 뜻으로 풀고, 11 · 33–34행 요구는 지울지 뜻으로 바꿀지 정한다."
    size: 작음
    held_by: "없음 — #506 이 같은 파일을 고친다(어느 줄인지는 확인하지 못했다). 지휘 맥락 경제 E6 · R5 도 이 파일을 예약했다"
    확신: 높음

  - id: RC5
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "- spec: docs/superpowers/specs/2026-12-19-principles-flow-design.md"
    line: 117
    claim: "도는 로드맵의 E6 이 가리키는 설계문서가 이 트리(main 기준)에 없다. 머지되지 않은 feature/principles-flow 브랜치에만 있고 열린 PR 도 없다. 그 브랜치나 워크트리를 정리하면 에픽의 설계가 사라진다."
    touches: []
    decides: [OQ3]
    kind: 틀린정보
    harm: 높음
    evidence: "docs/superpowers/specs/ Glob 에 없음. .claude/survey-2026-12-23/unmerged-local.tsv:11 과 unmerged-remote.tsv:9 에 그 브랜치가 미머지로 있음. memory/project_principles_flow_445_waits_e4.md:11 이 설계와 계획이 그 브랜치에 있다고 적음(브랜치 안은 직접 보지 못했다)."
    fix: "feature/principles-flow 를 브랜치 · 워크트리 정리 대상에서 뺀다. 설계 · 계획만 먼저 main 에 올릴지는 사용자가 정한다."
    size: 작음
    held_by: "지휘 맥락 경제 E6 (#445)"
    확신: 높음

  - id: RC6
    path: "docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md"
    anchor: "- spec: docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md"
    line: 21
    claim: "이 로드맵의 E1 설계문서도 이 트리에 없다. 열린 PR #507 이 그 파일을 싣고 있어 머지되면 풀린다."
    touches: []
    decides: [OQ3]
    kind: 틀린정보
    harm: 낮음
    evidence: ".claude/survey-2026-12-23/prs/507.md 파일 목록 · issues/499.md:23 「아직 머지 전」"
    fix: "따로 고치지 않는다. #507 머지 전에는 feature/single-spec-conductor 를 지우지 않는다."
    size: 한줄
    held_by: "#507"
    확신: 높음

  - id: RC7
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "형식의 정본은 R0 설계 §3"
    line: 5
    claim: "로드맵 형식의 정본으로 2026-10-11 설계 §3 을 들지만 그 절은 옛 형식이다. 설계문서 머리를 `source_interview:` 로 적고(지금은 `source_intent:`), 크기 · 병렬 · 순서 이유 · 근거 · 흐름 · 산출물 칸과 `layout: team` 이 없다. spec-distill README:209 「형식은 … §3 에 있습니다」 도 같고, 설치본에는 docs/superpowers/ 가 없어 그 경로를 열 수 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "roadmap_render.py 의 BUNDLE_FORMAT(386행 근처)은 source_intent 를 쓴다. references/roadmap-ontology.md:43 은 team 형식의 정본을 references/team-files.md 로 적는다. 칸 규칙은 roadmap_model.py 의 REQUIRED · FORBIDDEN 이다."
    fix: "두 자리 모두 references/roadmap-ontology.md · references/team-files.md · roadmap_model.py 를 가리키게 바꾼다."
    size: 한줄
    held_by: "없음 — README 는 #506 · #507 도 고친다(이 줄인지는 확인하지 못했다)"
    확신: 높음

  - id: RC8
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "전이 규칙의 정본은 plan(2026-09-06-document-review-engine.md)의 D13 표다."
    line: 12
    claim: "문서 리뷰 엔진의 머리말이 옛 계획의 D13 표를 정본이라 하지만, 지금 규칙은 같은 파일의 「상태 축의 정본」(1135) · 「선택지 축의 정본」(1190)에 있고 D13 과 다르다. D13 T39 의 승인 조건은 셋인데 GATE_ROWS 는 blocked_expired · escalated_fix 도 막는다. D13 에서 expired 는 끝이지만 코드는 expired 에서 다시 채택 · 거절을 받는다. 테스트 머리말(shared/tests/test_docreview_state.sh:4 · test_docreview_route.sh:4)도 D13 번호를 든다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "shared/docreview/scripts/docreview_state.py#GATE_ROWS · #_decide_choices_for 와 docs/superpowers/plans/2026-09-06-document-review-engine.md 의 D13 표(T22 · T26 · T39)"
    fix: "머리말이 같은 파일의 두 정본 표를 가리키게 하고 D13 은 유래로만 적는다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC9
    path: "shared/entry/check_invocation_surface.py"
    anchor: "2026-10-09 skill-only-surface 설계 §4 를 기준으로 드는 머리말 · 338행"
    line: 2
    claim: "진입 표면 검사가 옛 설계 §4 를 기준으로 들지만 값은 나중 결정으로 바뀌었다. §4 는 사용자 전용 = {plugin-audit, project-init} · `cost_class` 를 허용 키에 넣음 · 새 이름 다섯인데, 코드는 USER_ONLY = {project-init} · cost_class 는 metadata 아래 · ENTRY_SKILLS 아홉이다. 옛 설계를 따라 고치면 되돌리게 된다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일의 USER_ONLY · ENTRY_SKILLS 상수와 docs/superpowers/specs/2026-10-09-skill-only-surface-design.md §4. plugin-audit 은 docs/superpowers/specs/2026-12-05-remove-plugin-audit-design.md 로 지워졌다."
    fix: "「기준은 이 파일의 상수다」 로 바꾸고 설계는 유래로 낮춘다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  - id: RC10
    path: "shared/entry/check_invocation_surface.py"
    anchor: "LIVE_PREFIX"
    line: 78
    claim: "검사 대상 접두사에 없는 폴더 docs/philosophy/ 가 남아 있다. shared/tests/test_invocation_surface.sh:170–171 도 그 폴더에 옛 이름을 심는 변이를 돌린다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "docs/philosophy/ Glob 결과 0건"
    fix: "접두사를 빼고 변이 자리를 docs/git-workflow/ 로 옮긴다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC11
    path: "shared/codex/detect_codex.sh"
    anchor: "보안 컨트롤 훼손이다(CLAUDE.md:48)"
    line: 31
    claim: "산 코드의 주석이 지금 CLAUDE.md 에 없는 줄이나 절을 근거로 든다. 자리: detect_codex.sh:31 · 49 · shared/tests/test_copy_of_contract.sh:1164(CLAUDE.md:48) · docreview_route.py:764 · 876 · 923(「강제는 계수하되 소실이 아니다」 · 「흡수(dedup)…」) · tools/adjudication/check_wiring.py:553 · check_invocation_surface.py:33(「컴포넌트 격리」) · test_no_write_matcher_hooks_repo.sh:42(「denylist 단독 금지」) · test_adjudication_wiring.sh:32 · spec-distill README:82(「CLAUDE.md 축 C 한계」). 기록물이 아니라 CLAUDE.md 를 가리키지만 PR #390 이라는 같은 뿌리다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "CLAUDE.md 전문 — 원칙 한 줄 · Git Workflow · 플러그인 · 글뿐이고 48행이 없다"
    fix: "인용을 떼고 규칙의 뜻만 남긴다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC12
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "(spec §5) · (spec §알려진 한계)"
    line: 1475
    claim: "모델이 실행 중 읽는 skill 이 문서 이름 없이 「spec §5」(1475) · 「spec §알려진 한계」(1490)를 가리킨다. 어느 설계인지 알 수 없고 설치본에는 설계 폴더도 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/quality-gates/tests/test_differential_procedure.sh:105 는 차등 절차 문서에 § 가리킴을 금지한다. SKILL.md 에는 같은 금지가 적용되지 않는다."
    fix: "괄호를 지우거나 그 내용을 한 줄로 푼다."
    size: 한줄
    held_by: "없음 — skill-size-compaction 로드맵이 이 SKILL 을 다룬다(이 줄을 고치는지는 확인하지 못했다)"
    확신: 중간

  - id: RC13
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "문서 이름 없는 「설계 §N」 인용"
    claim: "많은 스크립트 주석이 어느 설계인지 밝히지 않고 「설계 §N」 만 적는다. 한 파일에 두세 설계의 절 번호가 섞인 곳도 있다(docreview_state.py 의 §6.4 · §8.2 와 §3-1 · §3-2, check_brief.py). 다른 자리: docreview_route.py · run_docreview_codex_reviewer.sh · shared/codex/{codex_findings_to_yaml.py, detect_codex.sh, runner_common.sh, codex_prompt_common.py, prompt-preamble.md} · team_layout.py · qg scripts(angles · verdict · scope_tuple · gen_files · review_batches · synthesize_findings · secret-scan 「design §7」 · check-review-scope.sh 「design v2.7.0 §5.2」 · publish-comment.sh 등) · spec-distill scripts(conductor_* · human_lines · start_bundle · team_status · merge_prep · check_verbatim_coverage 등) · tools/adjudication · 테스트 머리말 약 150곳. 날짜만 적은 「설계 2026-09-21 §6.2」 는 같은 날짜 설계가 둘 넘어 못 가른다."
    touches: []
    decides: [OQ1]
    kind: 틀린정보
    harm: 낮음
    evidence: "2026-09-21 설계로 designer-lens · python-floor · qg-target-derived 가 있다. 이름을 적은 인용은 모두 파일까지 닿았고 이름 없는 것만 닿지 못한다. 링크가 아니라 글이라 링크 검사 도구로는 걸리지 않을 것이다(내 추론)."
    fix: "고치는 파일부터 파일명을 붙이거나 이유를 풀고 번호를 뗀다. 한 번에 다 고치지 않는다."
    size: 큼
    held_by: "없음"
    확신: 중간

  - id: RC14
    path: "plugins/spec-distill/tests/test_conductor_dispatch_reference.sh"
    anchor: "AC4: 세션 꼬리 펜스가 설계 §3 과 글자 그대로"
    line: 153
    claim: "산 지시서(conductor-dispatch.md)의 세션 꼬리가 끝난 설계(2026-11-22-session-workers §3)의 펜스와 글자까지 같아야 통과한다. 지시서를 고치려면 옛 설계를 고치거나 예외를 붙여야 하고, 실제로 열린 PR #506 이 기대값에서 낱말 하나를 떼는 예외를 더한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: ".claude/survey-2026-12-23/prs/506.md:143 「기대값에서 「(a) 쉬운 요약」 의 「쉬운」 하나만 뗀다」"
    fix: "기대값을 테스트 재료로 옮기거나 뜻을 무는 확인으로 바꾸고 옛 설계 대조를 끊는다."
    size: 작음
    held_by: "없음 — #506 은 예외만 더한다"
    확신: 높음

  - id: RC15
    path: "plugins/spec-distill/tests/test_roadmap_status.sh"
    anchor: "실데이터 — 이번 일의 로드맵 · 묶음(R0 AC1 · AC2 · AC3)"
    line: 1146
    claim: "테스트 여럿이 기록 폴더의 실제 파일을 입력이나 기대값으로 읽어, 그 기록을 옮기거나 지우면 붉어지거나 건너뛴다. 자리: test_roadmap_status.sh(1149–1260, 로드맵 · interview · spec) · test_bundle_coverage.sh:99 · test_conductor_dispatch_reference.sh:151 · test_r2_bypass_residue.py:30(설계가 없으면 건너뛰는 단언이 있다) · test_model_routing_docs.py:28 · test_roadmap_migrate.py:21 · test_roadmap_model.py:23 · test_roadmap_render.py:20 · test_research_claims_contract.sh:112 · test_stage_words.sh:115."
    touches: []
    decides: [OQ3]
    kind: 갈라짐
    harm: 중간
    evidence: "test_r2_bypass_residue.py#deferral_row 는 `SPEC.exists()` 가 거짓이면 SkipTest 를 낸다. test_roadmap_status.sh:1252–1253 은 interview 와 spec 을 cp 한다."
    fix: "기록을 archive 로 옮기거나 지우기 전에 이 목록부터 재료 사본으로 끊는다."
    size: 중간
    held_by: "없음 — R5(이전 · 재측정)가 docs/superpowers/specs/ 와 roadmaps/ 를 예약했다"
    확신: 높음

  - id: RC16
    path: "docs/superpowers/specs/2026-08-16-devbrew-weight-reduction-design.md"
    anchor: "§4.1 — 완료분을 docs/archive/ 아래로"
    line: 316
    claim: "끝난 기록을 docs/archive 로 옮긴다는 규칙은 이 끝난 설계의 §4.1 · §4.2 에만 있다. CLAUDE.md · docs/*.md · docs/git-workflow 에는 없다. 그 뒤로 지켜지지 않아 archive 의 가장 늦은 파일 날짜는 2026-08-09 이고, 2026-08-16 이후 끝난 설계 · 계획 · 인터뷰는 모두 docs/superpowers/ 에 남아 있다."
    touches: []
    decides: [OQ2, OQ3]
    kind: 갈라짐
    harm: 낮음
    evidence: "docs/archive/{interview,plans,specs} Glob 전체 목록. CLAUDE.md 와 docs 의 산 문서를 「docs/archive」 · 「완료분」 으로 찾아 0건."
    fix: "둘 중 하나로 정한다 — 옮기기를 그만두고 superpowers 를 기록 자리로 두거나, 규칙을 산 문서에 적고 옮긴다. 옮기면 RC15 가 먼저다."
    size: 중간
    held_by: "없음"
    확신: 높음

  - id: RC17
    path: "docs/superpowers/interview/2026-07-26-qg-impact-driven-qa-runtime-interview.md"
    anchor: "name: qg-impact-driven-qa-runtime"
    line: 2
    claim: "같은 이름의 기록이 docs/archive/interview/ 와 docs/superpowers/interview/ 두 곳에 있다. 앞 25줄과 빈 줄 아닌 줄 수(148)가 같다."
    touches: []
    decides: [OQ3]
    kind: 중복
    harm: 낮음
    evidence: "docs/archive/interview/2026-07-26-qg-impact-driven-qa-runtime-interview.md. check_brief.py:1187 과 test_check_brief.sh:1919 는 archive 사본의 155행을 인용한다."
    fix: "전체 diff 로 같음을 확인한 뒤 superpowers 쪽을 지운다."
    size: 한줄
    held_by: "없음"
    확신: 중간

  - id: RC18
    path: "docs/qg-intent-answers"
    anchor: "20261201T133228Z-e824e363c691.md 등 10개 파일"
    claim: "이 폴더를 읽거나 쓰는 코드는 지금 plugins · shared · tools 에 없다. 다만 skill-size-compaction 로드맵의 묶음 여섯(E1.md:155 · E2:147 · E3:149 · E4:146 · E5:168 · E6:126)과 그 intent · context 기록이 e824e363c691 파일을 근거로 인용한다. 그 파일은 있고 내용도 맞다. 폴더를 통째로 지우면 도는 로드맵의 근거가 끊긴다."
    touches: []
    decides: [OQ3]
    kind: 죽은것
    harm: 중간
    evidence: "plugins/quality-gates/CHANGELOG.md:214 「남은 docs/qg-intent-answers/ 는 지워도 된다 — 더 읽지 않는다」. 산 코드 쪽 언급은 test_stage_words.sh:66 의 옛 이름 정규식뿐이다."
    fix: "인용된 한 파일만 남기고 아홉을 지우거나, 그 로드맵이 끝난 뒤 통째로 지운다."
    size: 작음
    held_by: "없음"
    확신: 높음

  - id: RC19
    path: "shared/settings/legacy_names.py"
    anchor: "DEFAULT_DIR · OLD_DEFAULT_DIR"
    claim: "interview 와 intent 가 둘 다 있는 것은 결함이 아니라 개명의 흔적이다. 새 기록은 docs/superpowers/intent/ 에 `-intent` · `-context` 이름으로 쓰고, 옛 docs/superpowers/interview/ 와 `-interview` 이름, 옛 키 interview_dir 는 읽기만 한다. interview 의 마지막 파일은 2026-11-20, intent 의 첫 파일은 2026-11-29 다. 이 까닭은 코드와 spec-distill README:336 에 있고 docs/ 의 산 문서에는 「interview/ 의 새 이름」(docs/removed-tests.md:412) 한 구절뿐이다. 결함 분류에 딱 맞지 않아 kind 는 가장 가까운 값이다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md(개명한 설계). 도는 로드맵 2026-11-14-conductor-context-economy-brief 의 source_brief 가 interview/ 를 가리킨다."
    fix: "그대로 둔다. 합치려면 도는 로드맵의 source_brief 와 RC15 의 테스트가 먼저 바뀌어야 한다."
    size: 중간
    held_by: "없음"
    확신: 높음
unanswered: "이름을 적은 기록물 인용은 모두 파일이 있었다(예외 RC5 · RC6). 절 안의 내용이 지금도 맞는지는 위에 적은 것과 자주 인용되는 설계 몇 편만 열어 보았고, 이름 없는 「설계 §N」(RC13)은 어느 문서인지 정해지지 않아 (나) · (다)를 가르지 못했다."
```

## 확인했고 결함이 아닌 것
- 파일과 절 제목이 있음: plugin-authoring.md:25 → 2026-09-06 agent-model-unpin §A(근거 내용도 맞음) · shared/README.md:12 → weight-reduction §16.1 · check_slots.py:74 → steelman-goal-fit §6.7 · model_tier.py:9 와 model-tier-sites.tsv:1 → model-routing §5.
- plugin-authoring.md:60 → tmp-cleanup-leaks §2 에 「잠금」 규칙이 있다.
- 두 테스트가 가리키는 plugin-root-cwd-fallback 의 「실측」 은 제목이 아니라 본문 굵은 글(87행)로 있다.
- seamprobe/MEASUREMENT.md:22 가 가리키는 agent-transparency-design.md:361 은 그 줄이 맞다.
- 도는 로드맵 가운데 지휘 맥락 경제(roadmap · E5 · R3 · R5) · artifact-dashboard · qg-rethink · skill-size-compaction 이 적은 기록 경로는 RC5 말고 끊긴 것을 찾지 못했다(파일 목록과 눈으로 대조). HANDBOOK 에는 기록 경로가 없다.

## 못 본 것
- 브랜치 안의 파일(feature/principles-flow 의 설계 · 계획)은 보지 못했다. 메모리와 PR 목록으로만 안다.
- 어느 로드맵이 진행 중인지 상태 계산으로 확인하지 못했다. 열린 PR 과 본문으로 짐작했다. obvious-tradeoff-text-brief 묶음 안의 인용은 전수 대조하지 않았다.
- RC13 의 자리마다 어느 설계인지, 그 결정이 뒤집혔는지는 가르지 않았다. 뒤집힘을 확인한 것은 RC7 · RC8 · RC9 다.
- check_brief.py 머리말의 AC 목록이 archive 설계 §6 과 지금 동작에 맞는지는 의심만 있고 확인하지 못했다(`확신: 낮음`).
- research-claims.md:38 이 인용하는 archive 기록은 파일이 있는 것만 보았고 「4건 중 3건」 수치는 열어 보지 않았다.
- 이슈 #445 등 이슈 본문 대부분은 낱말 검색만 했다.

## 이 구역 한눈에
- 이름을 적은 인용은 거의 다 닿는다. 큰 문제는 지워진 철학 문서 · 옛 CLAUDE.md 를 가리키는 번호 인용(RC1–RC4 · RC11)과 옛 설계를 「정본」 이라 부르는 세 곳(RC7–RC9)이다.
- 지우기 전에 볼 것: feature/principles-flow 는 도는 에픽의 설계가 있는 곳이고(RC5), qg-intent-answers 한 파일은 도는 로드맵의 근거이며(RC18), 기록 파일을 읽는 테스트가 열 개 안팎이다(RC15).
- archive 규칙은 끝난 설계에만 있고 2026-08 이후 지켜지지 않는다. interview · intent 두 폴더는 의도한 개명 흔적이다.
~~~~

### 조사 29 — repo-researcher · R1 · 묶음 1
~~~~
레포 루트: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup`. 아래 경로는 모두 여기 기준 상대경로다. Read · Grep · Glob 만 썼다. 테스트는 돌리지 않았고 파일도 바꾸지 않았다.

## 판정 요약

- **「더 듣지 않는다」 변수**: `switches.md` 셋의 은퇴 행 18개는 모두 실제로 무시된다. 끄는 코드가 없고, `shared/tests/test_switch_tables.sh` 의 F 절이 그 부재를 지킨다. `entry_preflight.py` 는 알림만 내고 막지 않는다. 표 밖의 은퇴 이름(`…DISABLE_SPEC_CONFORMANCE` · `…SKIP_AUTOREVIEW` · 옛 훅 토큰 여섯)도 알림만 내고 아무것도 끄지 않는다.
- **문서에 있는데 읽는 코드가 없는 것**: 살아 있는 스위치 가운데는 없다. `…SPEC_DISTILL_GC_VERBOSE` 는 README 가 「읽는 곳이 없다」고 바르게 적었다.
- **코드가 읽는데 README · switches 에 없는 것**: `…CRITIQUE_MAX_ROUNDS`(RC3) · `…SKIP_VC_ONCE`(RC4) · `…SPEC_DISTILL_SESSION_ID`(RC5).
- **기본값**: 환경변수와 설정 키의 기본값은 견준 자리에서 모두 맞다. 뜻이 갈린 것은 RC1 · RC2 다.
- **별칭**: 살아 있는 것은 설정 키 `interview_dir` → `intent_dir` 하나다. 걷을 조건은 찾지 못했다(RC10).

## 표 1 — `DEVBREW_*` 환경변수

qg = `plugins/quality-gates`, sd = `plugins/spec-distill`, pi = `plugins/project-init`. 「표」는 그 플러그인의 `switches.md` 와 README 의 같은 표다.

| 이름 | 읽는 코드 | 문서 | 테스트 |
|---|---|---|---|
| `DEVBREW_QUALITY_GATES_DISABLE_CODEX` | qg `scripts/codex-killswitch.conf` → `shared/codex/detect_codex.sh:60` | qg 표 · README:506, quality-pipeline SKILL:1620, artifact-critique SKILL | `test_detect_codex.sh`, `test_switch_tables.sh` |
| `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST` | `shared/test-selection/run-test-selection.sh:372`, qg `scripts/e2e-state.sh:39` | qg 표 · sd 표 · README:513, SKILL:1621 | `test_run_test_selection.sh`, `test_e2e_state.sh` |
| `DEVBREW_QUALITY_GATES_DISABLE_PUBLISH` | qg `scripts/publish-comment.sh:40` | qg 표, SKILL:1622 | `test_publish_comment_sink.sh` |
| `DEVBREW_QUALITY_GATES_DISABLE_SPEC_CONFORMANCE` | qg `scripts/run_codex_reviewer.sh:182`(알림만) | README:512 「제거됨(13.0.0)」. 표에는 없음 | `test_codex_runner_degrade_contract.sh` |
| `DEVBREW_QUALITY_GATES_CRITIQUE_MAX_ROUNDS` | qg `scripts/artifact_max_rounds.sh:6`(5, 0~10) | 이름이 적힌 자리 없음 | `test_artifact_bounds.sh` |
| `DEVBREW_QUALITY_GATES_DOC_PATHS` | qg `scripts/doc_paths.py` | README:447 · 452-468 | `test_doc_paths.py`, `test_review_diff.sh` |
| `DEVBREW_QUALITY_GATES_E2E_BOOT_TIMEOUT` | qg `scripts/e2e-state.sh:210`(90) | README:448 · 495, SKILL:1011 | `test_e2e_state.sh` |
| `DEVBREW_QUALITY_GATES_TTL_HOURS` | qg `scripts/qg-gc.py:92` → `shared/gc/gc_common.py`(24) | README:436 · 449 | `test_qg_gc.py` |
| `DEVBREW_QUALITY_GATES_GC_VERBOSE` | qg `scripts/qg-gc.py:75,116-117`(stdout) | README:450 「stderr로」 | `test_qg_gc.py` |
| `DEVBREW_SPEC_DISTILL_DISABLE_CODEX` | sd `scripts/codex-killswitch.conf` → `detect_codex.sh` | sd 표 · README:397, 리뷰 SKILL 둘 | `test_detect_codex.sh` 등 |
| `DEVBREW_SPEC_DISTILL_DISABLE_WEB` | sd `scripts/check_brief.py:93`, `shared/docreview/scripts/run_docreview_codex_reviewer.sh:475`, SKILL 펜스(context-build · intent-sync · reviewing-brief) | sd 표 · README:401-411, `existing-first.md:11`(글뿐이라고 README 가 밝힘) | `test_web_kill_switch.sh`, `test_check_brief.sh` |
| `DEVBREW_SPEC_DISTILL_RESEARCH_LIMIT`(60) · `…SATURATION_LIMIT`(5) | sd `skills/context-build/references/saturation.md:16-21` 펜스 | README:398-399, context-build SKILL | `test_saturation_reference.sh`, `test_open_research.sh` |
| `DEVBREW_SPEC_DISTILL_TTL_HOURS`(24) | sd `scripts/ledger_sweep.py:254` | README:381-382 · 400 | `test_ledger_sweep.py` |
| `DEVBREW_SPEC_DISTILL_SESSION_ID` | sd `scripts/state_path.py:58` | reviewing-brief SKILL:308 만 | `test_session_id_resolution.sh` |
| `DEVBREW_SPEC_DISTILL_SKIP_VC_ONCE` | reviewing-brief SKILL:239-248 펜스 | 같은 SKILL:255 만 | `test_check_verbatim_coverage.sh`, `test_reviewing_brief_skill.sh` |
| `DEVBREW_SPEC_DISTILL_SKIP_AUTOREVIEW` | sd `scripts/review_entry.py:48`(알림만) | README:420. 표에는 없음 | `test_review_entry.py` |
| `DEVBREW_SPEC_DISTILL_GC_VERBOSE` | 없음 | README:421 「읽는 곳이 없다」(맞음) | — |
| `DEVBREW_DOCREVIEW_DETECTORS` · `REREVIEW_CAP` · `RENDER_CAP` · `SUMMARY_WIDTH` · `ASK_WIDTH`(1 · 2 · 8 · 60 · 110) | `shared/docreview/scripts/docreview_config.py` | sd README:272-284(값 · 범위 일치) | `shared/tests/fixtures/docreview/cases*.sh` |
| `DEVBREW_PYTHON` | `shared/python/devbrew-python.sh:55` | 루트 README:44, pi README:84 | `test_python_floor.sh`, `test_post_tool_use.py` |
| `DEVBREW_PYTHON_IGNORED` | 읽는 곳 없음(내보내기만, 같은 파일:60) | 그 파일의 주석만 | `test_python_floor.sh` 에 이름이 나옴 |
| `DEVBREW_SKIP_HOOKS` | `shared/entry/entry_preflight.py`(알림), sd `scripts/review_entry.py:33`(알림), `tools/plugin-evals/run_evals.py:37`(넘기기) | 표 셋(은퇴 토큰) | `test_switch_tables.sh`, `test_entry_preflight.sh`, `test_review_entry.py` |
| 그 밖의 은퇴 행(통째 끄기 셋 등) | 끄는 코드 없음 | 표 셋 | `test_switch_tables.sh`, `test_entry_preflight.sh` |
| 옛 `DEVBREW_DISABLE_<플러그인>` | 읽는 코드 없음. `run_evals.py:44-45` 가 평가 세션에 넘기기만 함 | 그 파일의 주석 | `test_run_evals.py:300` |

`DEVBREW_PATH_EOF` 같은 heredoc 구분자와 `measure_output.py` 의 상수 `DEVBREW_PLUGINS` 는 환경변수가 아니라 뺐다.

## 표 2 — 그 밖의 환경변수

| 이름 | 읽는 코드 | 비고 |
|---|---|---|
| `SPEC_DISTILL_MERGE_CHECK_FREE_BYTES` | sd `scripts/merge_check.py:197,215` | 주석이 시험용이라고 밝힘 |
| `SUITE_ONLY_FAILED_FILE` | `merge_check.py:80` 이 건네고 `tools/suite` 가 읽음 | 내부 약속 |
| `SUITE_TIMING_FILE` · `SUITE_PEERS_PS_FILE` | `tools/suite` | 이 레포 도구용 |
| `DOCREVIEW_CODEX_PARSED_OUT` | `shared/docreview/scripts/run_docreview_codex_reviewer.sh:391` | 테스트 관찰용 |
| `CODEX_HOME` | `shared/codex/runner_common.sh:132` | `detect_codex.sh` 는 보지 않음(RC9) |
| `CODEX_API_KEY` · `OPENAI_API_KEY` · `CODEX_SANDBOX` · `CODEX_SESSION_ID` | `shared/codex/detect_codex.sh:66,79` | |
| `CLAUDE_CODE_SESSION_ID` · `CLAUDE_CONFIG_DIR` | qg-gc · setup-qg · `state_path.py` / `repo_defaults.py:573` · session_record · statusline | 플랫폼 변수 |
| `HC_TERMINAL_ID` | sd `scripts/conductor_note.py:135` | `conductor-dispatch.md:17` |

## 표 3 — 설정 키(23개)

정본은 `shared/settings/repo_defaults.py` 의 `KEYS`, 문서는 sd README:308-332 와 qg README:148-154 다. 이름 · 기본값 · 받는 층을 견주었고 어긋난 것은 없다.

| 키 | 쓰는 코드 |
|---|---|
| `specs_dir` | `roadmap_status.py`, `check_bundle_coverage.py` |
| `plans_dir` | `roadmap_status.py`, `lookout_epics.py` |
| `roadmaps_dir` | `control_plane.py`, `conductor_branch.py`, `conductor_ledger.py`, `team_*.py` 등 |
| `intent_dir`(옛 이름 `interview_dir`) | `state_path.py` |
| `test_command` · `test_failure_pattern` | `merge_check.py` |
| `parallel_default` | `control_plane.py`, `roadmap_status.py` |
| `branch_prefix` | `references/redecompose.md:27` 등 SKILL · 참고 문서의 펜스 |
| `shared_files` | `roadmap_status.py`, `conductor_status.py` |
| `rules_budget` · `handbook_budget` | `team_rules.py` |
| `walk_table` | `walk_table.py:157` |
| `human_gate` | `conductor_ledger.py` |
| `state_branch` | `conductor_branch.py:348-354` |
| `model_*` 넷 · `effort_*` 넷 | `shared/settings/model_tier.py` |
| `codex_profile` | `model_tier.py codex-profile` ← `shared/codex/runner_common.sh` |

쓰는 코드의 파일은 따로 적지 않았으면 `plugins/spec-distill/scripts/` 아래다. 주된 테스트는 `test_repo_defaults.py`, `test_repo_defaults_git.sh`, `test_model_tier.py`, `test_human_gate.sh`, `test_walk_table.py`, `test_team_rules.sh`, `test_codex_profile_arg.sh` 다.

## 주장

```yaml
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/README.md"
    anchor: "`DEVBREW_QUALITY_GATES_GC_VERBOSE`: unset (`1`로 설정 시 GC sweep 진단을 stderr로)"
    line: 450
    claim: "GC 진단이 stderr 로 나간다고 적혀 있지만 코드는 stdout 에 쓴다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/scripts/qg-gc.py#docstring(13) 과 116-117 의 print, plugins/quality-gates/tests/e2e-scenarios.md:160 도 stdout"
    fix: "README 의 stderr 를 stdout 으로 고친다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC2
    path: "plugins/quality-gates/README.md"
    anchor: "`env` 칸의 값이 Bash 로 도는 스크립트에 닿는지는 재지 않았다"
    line: 420
    claim: "끄기 변수 안내는 설정 `env` 칸의 값이 스크립트에 닿는지 재지 않았다고 한다. 같은 README 465 는 `env` 가 세션 환경 변수로 실린다고 실측 기록을 댄다. 같은 문장이 spec-distill README:362 와 project-init README:90 에도 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "plugins/quality-gates/README.md:464-465 「실측: Claude Code 2.1.303 … 헤드리스 실행 각 한 번 — 대화형 세션은 재지 않았다」"
    fix: "세 README 의 문장을 그 실측 범위(헤드리스만 쟀다)에 맞춘다. 그 실측이 Bash 스크립트까지 본 것인지 먼저 확인한다"
    size: 작음
    held_by: 없음
    확신: 중간
  - id: RC3
    path: "plugins/quality-gates/scripts/artifact_max_rounds.sh"
    anchor: "DEVBREW_QUALITY_GATES_CRITIQUE_MAX_ROUNDS"
    line: 6
    claim: "문서 비평의 라운드 상한(기본 5, 0~10)을 바꾸는 변수인데 README 「Tuning knobs」 · switches.md · SKILL 어디에도 이름이 없다. artifact-critique SKILL:149-156 은 「env clamp, 기본 5」 라고만 한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "plugins/quality-gates/README.md#Tuning knobs(447-450) 에는 변수 넷만 있다"
    fix: "Tuning knobs 에 이름 · 기본값 · 범위 한 줄을 더한다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "DEVBREW_SPEC_DISTILL_SKIP_VC_ONCE"
    line: 239
    claim: "검사 하나를 건너뛰는 변수(audit 에 증거 줄이 함께 있어야 한다)인데 README 「스위치 목록」 과 switches.md 에 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/README.md#스위치 목록(397-411), plugins/spec-distill/switches.md 에 이름이 없다"
    fix: "README 스위치 목록에 조건과 함께 한 줄 적는다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC5
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "세션 id 미해석 — DEVBREW_SPEC_DISTILL_SESSION_ID 로 명시하라"
    line: 308
    claim: "SKILL 은 이 변수로 세션 id 를 주라고 안내하는데 코드 주석은 test override 라고 부르고, README 에는 이름이 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/state_path.py:58 — CLAUDE_CODE_SESSION_ID 보다 먼저 읽는다"
    fix: "정식 변수면 주석을 고치고 README 에 적는다. 시험용이면 SKILL 의 안내를 바꾼다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC6
    path: "plugins/spec-distill/scripts/review_entry.py"
    anchor: "REVIEW_TOKENS · GONE_TOKENS · AUTOREVIEW_VAR"
    line: 15
    claim: "은퇴 이름을 알리는 길이 셋으로 갈려 있다. switches.md 와 entry_preflight 가 하나, 이 스크립트(토큰 여섯과 SKIP_AUTOREVIEW)가 둘, qg run_codex_reviewer.sh:182(SPEC_CONFORMANCE)가 셋이다. 뒤 둘의 이름은 switches.md 에 없어 spec-review 를 부르거나 codex 러너가 돌 때만 알려지고, 걷을 조건도 찾지 못했다."
    touches: []
    decides: []
    kind: 중복
    harm: 중간
    evidence: "shared/entry/entry_preflight.py 는 switches.md 의 행만 읽는다. plugins/spec-distill/README.md:415-420, plugins/quality-gates/README.md:512"
    fix: "그 이름들을 switches.md 의 은퇴 행으로 옮기거나 알림째 걷는다. test_review_entry.py · test_review_hook_removed.py(RETIRED_LITERALS) · test_reviewing_spec_entry_fence.sh · test_codex_runner_degrade_contract.sh 를 함께 고쳐야 한다"
    size: 중간
    held_by: 없음
    확신: 높음
  - id: RC7
    path: "plugins/spec-distill/README.md"
    anchor: "`DEVBREW_SPEC_DISTILL_SKIP_AUTOREVIEW=1` (v0.36.0) — 읽는 곳이 없다"
    line: 420
    claim: "「읽는 곳이 없다」 고 하지만 review_entry.py:48 이 알림을 내려고 읽는다. 그 알림 글(50) 도 「읽는 곳이 없어」 라고 한다. 아무것도 끄지 않는다는 뜻은 맞다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/review_entry.py:48 `os.environ.get(AUTOREVIEW_VAR) == \"1\"`"
    fix: "「아무것도 끄지 않는다」 로 고친다. test_review_entry.py:51 이 알림 글자를 문다. RC6 과 함께 하면 사라진다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC8
    path: "plugins/quality-gates/README.md"
    anchor: "끄면 skill 과 훅이 함께 꺼지고 새 세션부터 먹는다"
    line: 418
    claim: "qg 와 spec-distill(README:360)은 훅이 없는데 「skill 과 훅이 함께 꺼진다」 고 적는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/quality-gates/README.md:407 「이 플러그인에는 훅이 없어」, plugins/spec-distill/README.md:266 「설치되는 훅이 없다」, hooks.json 은 plugins/project-init/hooks/ 에만 있다"
    fix: "두 README 에서 「과 훅」 을 뺀다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC9
    path: "shared/codex/detect_codex.sh"
    anchor: "! -f \"${HOME:-/nonexistent}/.codex/auth.json\""
    line: 79
    claim: "로그인 확인은 `$HOME/.codex/auth.json` 만 보는데 러너의 프로필 확인은 `CODEX_HOME` 을 먼저 본다. API 키 변수 없이 `CODEX_HOME` 을 옮겨 쓰면 auth_missing 으로 codex 리뷰가 빠진다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "shared/codex/runner_common.sh:132-133 `dir=\"${CODEX_HOME:-}\"`, plugins/quality-gates/README.md:156 「codex 설정 폴더(`CODEX_HOME`, 없으면 홈의 `.codex`)」"
    fix: "79 도 `${CODEX_HOME:-$HOME/.codex}/auth.json` 을 보게 하고 test_detect_codex.sh 에 케이스를 더한다"
    size: 작음
    held_by: 없음
    확신: 중간   # 코드 두 자리는 읽었다. codex 가 auth.json 을 CODEX_HOME 에 두는지는 확인하지 않았다
  - id: RC10
    path: "shared/settings/legacy_names.py"
    anchor: "OLD_SETTING_KEY = \"interview_dir\""
    line: 29
    claim: "레포 설정의 옛 키 `interview_dir` 는 새 키가 없을 때 `intent_dir` 값이 되고 알림이 난다. 이 별칭과 같은 모듈의 옛 폴더 · 옛 이름 갈래를 언제 걷을지는 코드와 README:336 에서 찾지 못했다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "shared/settings/repo_defaults.py:221, 287-292, 380-400. 명령 인자 `get/check-path interview_dir` 는 PR #366 에서 이미 지웠다(docs/removed-tests.md:155-162)"
    fix: "걷을 조건을 정해 legacy_names.py 머리에 적는다. 옛 기록을 읽는 폴더와 설정 키 별칭은 따로 정할 수 있다"
    size: 작음
    held_by: 없음   # 이슈 #442 가 interview_dir 이름을 언급하지만 이 조건은 다루지 않는다
    확신: 높음
  - id: RC11
    path: "shared/python/devbrew-python.sh"
    anchor: "DEVBREW_PYTHON_IGNORED=\"$IGNORED\"; export DEVBREW_PYTHON_IGNORED"
    line: 60
    claim: "내보내기만 하고 읽는 훅이 없다. 같은 파일 48 · 59 의 주석도 그렇게 말한다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "이름 검색에서 이 스크립트(와 project-init 링크) · test_python_floor.sh · project-init CHANGELOG 만 나온다"
    fix: "내보내기와 주석을 지우거나 post-tool-use.py 가 읽어 알리게 한다. 지우면 무시된 DEVBREW_PYTHON 을 알 길이 없는 상태가 굳는다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC12
    path: "tools/plugin-evals/run_evals.py"
    anchor: "옛 `DEVBREW_DISABLE_<플러그인>` 을 넘기는 정규식"
    line: 44
    claim: "평가 세션에 옛 통째 끄기 이름을 넘기지만 plugins · shared · tools 에 그 이름을 읽는 코드가 없다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "이름 검색 결과가 run_evals.py 와 test_run_evals.py:300 뿐이다"
    fix: "정규식과 그 테스트 줄을 함께 걷는다. 옛 판 플러그인을 평가하려고 남긴 것인지 먼저 확인한다"
    size: 작음
    held_by: 없음
    확신: 중간
  - id: RC13
    path: "plugins/quality-gates/README.md"
    anchor: "아래는 source-of-truth 인벤토리"
    line: 475
    claim: "이 절이 끄기 변수의 정본이라고 하지만, 도구가 읽고 테스트가 README 표와 맞춰 보는 정본은 switches.md 다. 이 절에는 표의 은퇴 행이 없고, 표에 없는 SPEC_CONFORMANCE 가 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "docs/plugin-authoring.md:13, shared/tests/test_switch_tables.sh C 절, plugins/quality-gates/README.md:425-437 · 512"
    fix: "「변수마다 자세한 동작」 으로 바꾸고 정본은 위 표(switches.md)라고 적는다"
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC14
    path: "shared/tests/test_switch_tables.sh"
    anchor: "A~F 절"
    claim: "표에 있는 이름만 코드와 견주므로, 코드가 새로 읽는 `DEVBREW_*` 가 문서에 없어도 잡지 않는다. RC3 · RC4 · RC5 가 그렇게 남았다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "RC3 · RC4 · RC5 의 이름이 이 테스트에 없다"
    fix: "코드가 읽는 `DEVBREW_*` 이름을 뽑아 README 나 switches.md 에 있는지 보는 검사 하나를 더한다. 시험용 변수의 예외 처리가 필요하다"
    size: 작음
    held_by: 없음
    확신: 중간
  - id: RC15
    path: "shared/codex/detect_codex.sh"
    anchor: "그 파일은 Task 16이 만든다. 이 커밋 시점에는 아직 없다"
    line: 17
    claim: "머리 주석이 `test_copy_of_contract.sh` 가 아직 없다고 하지만 있다. 31 · 49 줄과 `shared/tests/test_copy_of_contract.sh:1164` 의 `CLAUDE.md:48` 인용도 지금 루트 CLAUDE.md 와 맞지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/tests/test_copy_of_contract.sh 실재. 지금 루트 CLAUDE.md 에는 보안 컨트롤 · kill switch 를 다루는 문장이 없다"
    fix: "주석을 현재형으로 고치고 줄 번호 인용을 뺀다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC16
    path: "shared/codex/runner_common.sh"
    anchor: "codex_extract_or_fallback() — 「지금 이 함수를 부르는 러너는 없다」"
    line: 196
    claim: "부르는 곳이 없는 함수가 두 플러그인에 링크로 실려 있다. 구역 밖이지만 읽다가 보였다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "이름 검색에서 이 파일(과 링크 둘) · test_codex_extractor_positive_marker.sh:91 의 주석만 나온다"
    fix: "함수와 계약 주석, 테스트 주석의 언급을 함께 지운다"
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC17
    path: "README.md"
    anchor: "플러그인 표"
    line: 31
    claim: "루트 README 의 플러그인 표에 quality-gates · project-init 만 있고 spec-distill 이 없다. 구역 밖이지만 읽다가 보였다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "plugins/spec-distill/ 실재"
    fix: "표에 한 줄 더한다"
    size: 한줄
    held_by: 없음
    확신: 높음
unanswered: "옛 키 별칭(interview_dir)을 언제 걷기로 했는지, 설정 `env` 실측이 Bash 로 도는 스크립트까지 본 것인지는 찾은 범위에서 답이 없다."
```

`decides` 는 모두 비웠다. 열린 결정 OQ1~OQ3 에 직접 닿는 주장이 없다. `held_by` 는 `.claude/survey-2026-12-23/` 의 PR · 이슈 사본을 이름으로 찾아 본 결과다.

## 못 본 것

- 테스트를 돌리지 않았다. 「테스트」 칸은 그 이름이 나오는 파일이고, 테스트가 실제로 결함을 잡는지는 보지 않았다.
- 설정 키를 쓰는 코드는 이름 검색으로 채웠다. 검색 결과 296줄 가운데 215줄까지 읽었으니 빠진 자리가 있을 수 있다. `branch_prefix` 의 다른 펜스는 하나하나 열지 않았다.
- `conducting-manual.md:11,20` · `roadmap-ontology.md:24` · `team-files.md:185,395` 등 긴 줄은 검색에서 생략돼 설정 키 문장을 견주지 못했다.
- spec-distill README 80-224줄은 검색으로만 보았다.
- 표 2 의 플랫폼 · 외부 도구 변수(`GH_*`, `XDG_CONFIG_HOME`, `PYTHONPYCACHEPREFIX`, `POETRY_*`)는 읽는 자리만 확인하고 문서와 견주지 않았다.

## 이 구역 한눈에

- 은퇴한 끄기 변수는 모두 실제로 무시되고, 설정 키 23개는 코드와 README 가 맞는다.
- 먼저 볼 것은 동작에 닿는 RC9(`CODEX_HOME`)와 사용자가 이름을 알 길이 없는 RC3 이다. 나머지는 대부분 한 줄에서 작은 문서 수정이다.
- 구조로 손볼 것은 은퇴 알림이 세 길로 갈린 RC6 하나이고, 옛 키 별칭(RC10)은 걷을 조건부터 정해야 한다.
~~~~

### 조사 30 — open-researcher · R1 · 묶음 1
~~~~
# 조사 — 바깥 도구에 대한 주장이 지금도 참인가 (2026-12-23)

**근거의 한계**
- 웹 확인은 대부분 WebFetch 로 했고, 긴 페이지는 앞 10만 자만 읽었거나 요약으로 받았다. 요약으로만 본 것은 claim 에 「요약」 이라고 적었다.
- 테스트 · 스크립트 · 기성 도구는 하나도 돌리지 않았다. 「이 레포에서 잡는다 / 못 잡는다」 는 도구 문서와 레포 grep 에서 낸 추론이다.
- 플러그인 캐시는 읽혔다: superpowers 7.0.2 · mattpocock-skills 1.3.1 · pr-review-toolkit 1.0.1. plugin-dev · commit-commands 는 캐시에 없어 공식 저장소로 봤다. herdr-core 는 웹에서만 봤다.
- 레포는 Claude Code · codex · superpowers 판을 핀하지 않는다. `used` 는 레포 글이 「확인한 판」 으로 적은 값이거나 설치본이다.

```yaml
evidence:
  # --- Claude Code ---
  - url: "https://code.claude.com/docs/en/code-review-local"
    supports: alternative
    claim: "로컬 `/code-review` 는 origin 기본 브랜치의 루트 REVIEW.md 를 따른다(v2.1.333 이상). 하위 폴더 REVIEW.md 는 대상 없이 또는 커밋 범위로 부를 때 v2.1.334 이상에서 따른다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "2026-11-14 확인(판 안 적힘)", latest: "2.1.357"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: alternative
    claim: "주 대화뿐 아니라 하위 agent 도 하위 agent 를 띄운다(기본 3층까지). 모델 순서는 호출 인자 → 정의의 model(inherit 포함) → CLAUDE_CODE_SUBAGENT_MODEL → 주 대화 모델(중첩이면 띄운 agent 의 모델)이다. AskUserQuestion 은 모든 하위 agent 에서 빠진다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/tools-reference"
    supports: both
    claim: "EnterWorktree 의 path: 처음 들어갈 때는 `.claude/worktrees/` 밖의 worktree 도 사용자 승인 뒤 들어간다. worktree 안에서는 path 꼴만 되고 대상은 `.claude/worktrees/` 아래여야 한다. `isolation: worktree` 같은 고정 자리 하위 agent 도 같다고 적혀 있다. blockWritesOutsideWorkingDirectories 가 켜지면 도구가 없거나 거절된다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks"
    supports: alternative
    claim: "PostToolUse 는 도구 호출이 «성공한» 뒤에 불린다. 실패는 PostToolUseFailure 로 가고 EndConversation 은 둘 다 건너뛴다. EnterWorktree 를 이름으로 말하는 문장은 읽은 범위(앞 10만 자)에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/host-marketplace#share-files-within-a-marketplace-with-symlinks"
    supports: both
    claim: "캐시로 복사할 때 링크 대상이 플러그인 안이면 링크로 남기고, 같은 마켓플레이스의 다른 자리면 내용으로 풀고, 마켓플레이스 밖이면 건너뛴다. 로컬 경로로 설치한 플러그인은 플러그인 안 링크만 남기고 나머지는 건너뛴다. 같은 페이지는 공유 폴더 마켓플레이스의 상대경로 플러그인은 복사하지 않고 그 자리에서 읽는다고도 적는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/settings"
    supports: current
    claim: "worktree 안의 세션은 메인 체크아웃 루트의 `.claude/settings.local.json` 을 쓴다. README 셋의 문장과 맞다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/settings-reference"
    supports: alternative
    claim: "`env` 는 모든 세션과 그 하위 프로세스에 환경 변수를 준다(색인 줄의 요약 — 본문 절은 못 읽었다). 설정 페이지는 프로젝트 파일의 env 대부분이 폴더 신뢰 뒤에 먹는다고 적는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/components"
    supports: alternative
    claim: "args 없는 훅 command 는 셸로 돌므로 `${CLAUDE_PLUGIN_ROOT}` 경로를 큰따옴표로 감싸라고 한다. manifest 문서는 감싸지 않으면 validate 가 경고하고 `--strict` 는 실패로 친다고 적는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory#agents-md"
    supports: both
    claim: "v2.1.277 부터 작업 폴더와 그 위에 CLAUDE.md · CLAUDE.local.md 가 없으면 AGENTS.md 를 바로 읽는다. `@AGENTS.md` 한 줄짜리 CLAUDE.md 는 그대로 둬도 되고 그것뿐이면 지워도 된다. AGENTS.md 를 바로 못 읽는 세션이 있으면 남기라고 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "레포에 안 적힘", latest: "2.1.357"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/install"
    supports: alternative
    claim: "마켓플레이스 추가는 `/plugin marketplace add owner/repo` 이고 확인 · 관리는 Marketplaces 탭이다. Discover 탭은 이미 등록된 마켓플레이스의 플러그인을 보이는 자리다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: current
    claim: "skill frontmatter 표는 20칸이고 check_invocation_surface.py 의 SKILL_KEYS 와 이름이 모두 같다. 모르는 칸은 오류 없이 무시한다(요약)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "2.1.294(레포 실측)", latest: "2.1.357"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/agent-view"
    supports: current
    claim: "`claude agents --json` 은 문서에 있다. cwd · kind 는 늘 있고 pid 는 프로세스가 살아 있을 때, sessionId 는 정해졌을 때만 있다(요약). spec-distill dependencies.md 가 읽는 네 칸과 맞다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "2.1.346", latest: "2.1.357"}
    certainty: confirmed
  # --- 다른 플러그인 · codex · gh · herdr ---
  - url: "https://github.com/obra/superpowers/releases/tag/v7.1.0"
    supports: both
    claim: "설치본은 7.0.2, 최신은 7.1.0(12-12)이다. 7.1.0 에서도 마무리 메뉴 3번 「Keep the branch as-is」, 원장 `progress.md`, `Ruling:` 줄, `Task <N>: complete (commits …)`, `### Task N:`, 기본 계획 폴더, 모델 등급 낱말은 그대로다(요약). 레포가 기대는 꼴은 깨지지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "7.0.2(설치본)", latest: "7.1.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/obra/superpowers/v7.1.0/skills/brainstorming/SKILL.md"
    supports: alternative
    claim: "7.1.0 의 brainstorming 은 작은 변경이면 설계문서와 계획을 건너뛴다. 첫 메시지 모양도 바뀌었다 — 스펙이 없으면 설계가 기대는 사실 한둘을 묻는다(요약). 레포 brief-handoff.md:13 이 「설계문서를 쓰는 크기다」 로 앞의 갈래를 막는다. conducting-step-3.md:6 의 「열린 문장 질문 하나」 는 7.0.2 기준 서술이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "7.0.2", latest: "7.1.0"}
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/commit-commands/commands/commit-push-pr.md"
    supports: alternative
    claim: "/commit · /commit-push-pr 본문에는 CLAUDE.md 를 읽거나 커밋 규칙 · PR 틀을 따르라는 지시가 없다. 후자는 main 이면 브랜치를 만들고 커밋 하나 · push · `gh pr create` 를 한 메시지에서 하고 다른 도구를 쓰지 말라고 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/contents/plugins/plugin-dev/skills"
    supports: current
    claim: "plugin-dev 에 plugin-structure · skill-development · agent-development · hook-development · mcp-integration 과 commands/create-plugin.md 가 있다. docs/plugin-authoring.md:46-51 의 이름이 모두 맞다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/auth"
    supports: alternative
    claim: "codex 로그인은 `auth.json`(CODEX_HOME 아래, 기본 ~/.codex)이나 OS 자격 저장소에 남는다. `cli_auth_credentials_store` 값은 file · keyring · auto · ephemeral 이다. 기본값은 읽은 범위에 안 적혀 있다(요약)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "레포에 핀 없음", latest: "rust-v0.180.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/non-interactive-mode"
    supports: both
    claim: "`codex exec` 의 인증 변수로 CODEX_API_KEY 를 적는다. OPENAI_API_KEY 가 exec 에 먹는다는 문장은 없다(요약)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://learn.chatgpt.com/docs/config-file/config-advanced"
    supports: current
    claim: "0.134.0 부터 프로필은 `<이름>.config.toml` 이고 옛 `[profiles.<이름>]` 표는 읽지 않는다. `-p` · `-s read-only` · `-C` · `--json` · `web_search` 의 disabled/cached 값과 기본 cached · `tools.web_search` 불리언 · `project_doc_max_bytes` 모두 지금 공식 문서에 있다. 러너의 옵션과 qg README:156 이 맞다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "레포에 핀 없음", latest: "rust-v0.180.0"}
    certainty: confirmed
  - url: "https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/incorporating-changes-from-a-pull-request/merging-a-pull-request"
    supports: alternative
    claim: "PR 이 머지된 뒤 그 head 브랜치를 지우면, 그 브랜치를 바탕으로 둔 열린 PR 의 바탕을 GitHub 가 머지된 PR 의 바탕으로 자동으로 바꾼다고 적는다. 레포 문장 · 메모리의 실측(닫혔고 다시 못 열었다)과 충돌한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://cli.github.com/manual/gh_repo_view"
    supports: current
    claim: "`gh repo view` 는 -R 이 없고 레포를 자리 인자로 받는다. `gh auth status` 는 --active · --hostname 을 받는다. gh_repo.py · publish-comment.sh 의 서술과 맞다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-core"
    supports: current
    claim: "hc 의 run(--bg · --name · --cwd · --on · --outlive-parent) · ls · send · wait · --skill 이 README 에 있다. rm · kill · exec · file · keys · machine ls · HC_TERMINAL_ID 는 context7 사본(2차)에서만 봤다. `run --label` 과 `wait --timeout` 은 어느 쪽에서도 찾지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  # --- OQ1: 기성 도구 ---
  - url: "https://github.com/lycheeverse/lychee"
    supports: alternative
    claim: "링크 검사(Rust). Apache-2.0 또는 MIT · 최신 0.24.2(2026-05-01) · 마지막 push 2026-12-21. 로컬 파일 링크 · `--offline` · `--include-fragments` 를 지원한다. pre/code 안은 `--include-verbatim` 을 켜야 찾는다. 추론: 이 레포에서는 `[글](경로)` 꼴만 잡는다. 플래그를 켜도 백틱 안 맨 경로를 링크로 볼지는 문서에 없다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "없음", latest: "0.24.2"}
    certainty: uncertain
  - url: "https://github.com/tcort/markdown-link-check"
    supports: alternative
    claim: "링크 검사(Node). ISC · 최신 3.15.0 · 마지막 push 2026-10-22 · 보관 안 됨. 상대 파일 링크와 앵커를 기본으로 보는지는 README 에 분명히 적혀 있지 않다. 추론: 백틱 경로는 대상이 아니다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "없음", latest: "3.15.0"}
    certainty: uncertain
  - url: "https://github.com/remarkjs/remark-validate-links"
    supports: alternative
    claim: "로컬 전용 링크 검사(Node). MIT · 최신 13.1.0 · 마지막 push 2025-02-21(뜸하다). 로컬 파일 링크와, CLI 에서는 다른 md 의 제목 앵커까지 본다. 외부 URL 은 안 본다. 추론: 링크 꼴에는 가장 맞지만 백틱 경로는 못 본다. 한국어 제목 앵커는 재지 않았다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "없음", latest: "13.1.0"}
    certainty: uncertain
  - url: "https://github.com/DavidAnson/markdownlint"
    supports: alternative
    claim: "글 꼴 검사(Node). MIT · markdownlint-cli2 최신 0.25.0. MD051(같은 문서 앵커) · MD042(빈 링크) · MD052 · MD053(참조 정의)을 본다. 상대경로 파일이 있는지 보는 규칙은 README 에 없다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "없음", latest: "cli2 0.25.0"}
    certainty: confirmed
  - url: "https://github.com/jendrikseipp/vulture"
    supports: alternative
    claim: "Python 안 쓰는 코드(파일 사이 이름 대조). MIT · 최신 2.16(2026-03-25) · 마지막 push 2026-12-10. 함수 · 클래스 · 변수 · import 와 도달 못 하는 코드를 확신도와 함께 낸다. 함수의 확신도는 60% 다. 범위를 무시하고 이름만 견주며 간접 호출은 거짓 양성이 된다(화이트리스트로 거른다). 추론: SKILL.md 나 셸에서 부르는 스크립트는 파일째 죽었는지 알 수 없고, 테스트를 함께 넣으면 테스트만 부르는 함수가 산 것으로 보인다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "없음", latest: "2.16"}
    certainty: confirmed
  - url: "https://github.com/albertas/deadcode"
    supports: alternative
    claim: "Python 안 쓰는 코드 찾기 · 고치기. AGPL-3.0 · 마지막 push 2026-12-21 · 별 180(vulture 5061). 무엇을 더 잡는지는 확인하지 못했다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://docs.astral.sh/ruff/rules/unused-import/"
    supports: alternative
    claim: "ruff 는 MIT · 최신 0.17.8(2026-12-17). F401 은 안 쓰는 import 를 잡는다. 파일을 넘는 안 쓰는 함수를 잡는지는 이 페이지에 없다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "없음(pyproject · uv.lock 에서 못 찾음)", latest: "0.17.8"}
    certainty: confirmed
  - url: "https://www.shellcheck.net/wiki/SC2329"
    supports: alternative
    claim: "shellcheck 는 GPL-3.0 · 최신 v0.12.0(2026-12-03). SC2329 는 불리지 않는 함수를 알리지만 `exit` 로 끝나지 않는 스크립트에는 내지 않고(source 될 수 있어서) trap 으로 부르는 함수는 놓칠 수 있다. 추론: runner_common.sh 처럼 source 되는 공유 파일의 죽은 함수는 못 잡는다. 레포에는 이미 `# shellcheck` 지시 주석이 여러 곳 있다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "지시 주석만 있고 판 핀 없음", latest: "0.12.0"}
    certainty: confirmed

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "## §8 REVIEW.md — 「로컬 `/code-review` 는 읽지 않는다」"
    line: 551
    claim: "공식 문서(2026-11-14 확인)를 대며 로컬 `/code-review` 는 REVIEW.md 를 읽지 않는다고 단정한다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "https://code.claude.com/docs/en/code-review-local — v2.1.333 부터 루트, v2.1.334 부터 하위 폴더 REVIEW.md 도 따른다"
    fix: "「로컬 `/code-review` 도 origin 기본 브랜치의 루트 파일을 따른다(v2.1.333 이상)」 로 고치고 확인 날짜를 새로 적는다."
    size: 한줄
    held_by: "없음(열린 #497 이 같은 파일을 고친다 — 이 문장을 고치는지는 확인 못 함)"
    확신: 높음
  - id: RC2
    path: "plugins/quality-gates/README.md"
    anchor: "아키텍처 메모 — 왜 오케스트레이션이 skill 에 있는가"
    line: 176
    claim: "「Claude Code는 skill만 `Agent()`의 `subagent_type`을 쓸 수 있다」 를 구조의 이유로 든다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "https://code.claude.com/docs/en/sub-agents — 주 대화와 하위 agent(기본 3층)가 Agent 를 쓴다"
    fix: "이유를 지금 참인 것(리더 세션이 순서와 판정을 쥐고 테스트를 직접 돌린다)으로 바꾸거나 그 문장을 지운다."
    size: 한줄
    held_by: "없음(열린 #504 · #508 이 같은 파일을 고친다)"
    확신: 높음
  - id: RC3
    path: "shared/codex/detect_codex.sh"
    anchor: "# 4. Auth check"
    line: 79
    claim: "변수 둘이 없고 `$HOME/.codex/auth.json` 이 없으면 auth_missing 으로 codex 를 뺀다. 자격을 OS 저장소에 두거나 CODEX_HOME 을 옮긴 사용자는 로그인돼 있어도 리뷰가 빠진다. OPENAI_API_KEY 만으로 통과시키는 것도 exec 문서로는 뒷받침되지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "https://learn.chatgpt.com/docs/auth(keyring · auto · CODEX_HOME) · https://learn.chatgpt.com/docs/non-interactive-mode(CODEX_API_KEY) · 같은 레포 shared/codex/runner_common.sh:132 는 CODEX_HOME 을 먼저 본다"
    fix: "CODEX_HOME 을 먼저 보고, auth.json 이 없으면 「없음」 으로 단정하지 말고 codex 자신의 로그인 확인에 묻거나 「확인 못 함」 으로 넘긴다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC4
    path: "plugins/spec-distill/references/conducting-step-3.md"
    anchor: "하위 agent 의 자리 「경로 지정 들어가기는 격리 agent 도 거절된다」 · 옮겨 가는 길 「하니스 worktree 폴더 밖의 worktree 등」"
    line: 14
    claim: "격리 agent 는 경로를 줘도 다른 worktree 로 못 옮긴다고 적는다(2026-10-15 · 10-18 실측). 8행과 conducting-manual.md:12 는 하니스 폴더 밖 worktree 로는 옮겨 갈 수 없는 것으로 적는다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "https://code.claude.com/docs/en/tools-reference#enterworktree-tool-behavior — 격리 agent 도 `.claude/worktrees/` 아래면 path 꼴이 되고, 폴더 밖도 처음 들어갈 때는 사용자 승인 뒤 된다. 레포 실측과 충돌하며 어느 쪽이 지금 동작인지 재지 않았다."
    fix: "지금 판에서 한 번 다시 재고 날짜 · 판과 함께 고친다. 폴더 밖은 「승인을 받으면 된다」 로."
    size: 작음
    held_by: "없음(열린 #506 이 두 파일을, #507 이 conducting-manual.md 를 고친다)"
    확신: 중간
  - id: RC5
    path: "plugins/spec-distill/references/conducting-step-5.md"
    anchor: "쌓인 PR 「바탕 브랜치를 지우면 위 PR 이 닫히고 다시 열 수 없다」"
    line: 10
    claim: "쌓인 PR 의 바탕 브랜치를 지우면 위 PR 이 닫힌다고 조건 없이 단정한다. conducting-manual.md:23 에도 같은 문장이 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "GitHub 문서(merging-a-pull-request)는 머지 뒤 지우면 바탕을 자동으로 바꾼다고 적는다. 반대쪽: `.claude/survey-2026-12-23/memory/feedback_stacked_pr_base_deletion.md` 는 `gh pr merge --squash --delete-branch` 로 닫히고 다시 못 연 실례를 적는다. 둘 다 남긴다."
    fix: "지우기 전에 바탕을 바꾸라는 지시는 어느 쪽이든 안전하니 두고, 이유만 「닫힌 적이 있다 — 문서는 자동으로 바꾼다고 한다」 로 낮춘다."
    size: 한줄
    held_by: "없음(열린 #507 이 두 파일을, #506 이 manual 을, #508 이 step-5 를 고친다)"
    확신: 낮음
  - id: RC6
    path: "plugins/quality-gates/README.md"
    anchor: "끄는 길 2 「`env` 칸의 값이 Bash 로 도는 스크립트에 닿는지는 재지 않았다」"
    line: 420
    claim: "재지 않았다고 하는데 같은 파일 464-465 는 `env` 가 세션 환경 변수로 실린다는 실측(2.1.303 · 헤드리스)을 댄다. 같은 문장이 spec-distill README:362 · project-init README:90 에도 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "https://code.claude.com/docs/en/settings-reference — env 는 세션과 그 하위 프로세스에 준다. 프로젝트 파일의 env 는 대부분 폴더 신뢰 뒤에 먹는다"
    fix: "세 README 에서 그 문장을 빼고 「공식 문서 기준 하위 프로세스에 닿는다 · 프로젝트 파일은 폴더 신뢰 뒤」 로 바꾼다."
    size: 작음
    held_by: "없음(다른 조사 out/29.md 도 갈라짐을 냈다)"
    확신: 높음
  - id: RC7
    path: "README.md"
    anchor: "마켓플레이스 등록 「/plugin → Discover → Add marketplace」 · 플러그인 목록 · 구조 「/external_plugins」"
    line: 24
    claim: "등록 길을 Discover 탭으로 안내한다. 플러그인 표(31-34행)에 spec-distill 이 없고, 59행의 external_plugins 폴더도 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "https://code.claude.com/docs/en/plugins/install(`/plugin marketplace add` · Marketplaces 탭) · .claude-plugin/marketplace.json(플러그인 셋) · Glob external_plugins/** 0건"
    fix: "등록을 `/plugin marketplace add <owner>/devbrew` 한 줄로 바꾸고, 표에 spec-distill 을 더하고, external_plugins 줄을 지운다."
    size: 작음
    held_by: "없음(표 · 폴더는 out/03.md · out/29.md 와 겹친다)"
    확신: 중간
  - id: RC8
    path: "plugins/project-init/README.md"
    anchor: "## 통합 — commit-commands · superpowers 줄"
    line: 106
    claim: "`/commit` · `/commit-push-pr` 이 CLAUDE.md 규칙을 읽어 메시지 꼴에 적용하고, using-git-worktrees 가 docs/ 의 브랜치 이름 규칙을 따른다고 적는다. docs/git-workflow/pr-process.md:77 과 틀 templates/shared/pr-process.md:77 도 `/commit-push-pr` 을 권한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "commit-commands 두 명령 본문에 그런 지시가 없다(PR 틀을 읽으라는 말도 없다). superpowers 7.0.2 using-git-worktrees 본문은 폴더 선호만 읽고 브랜치 이름 규칙은 말하지 않는다. 세션이 이미 실은 CLAUDE.md 를 모델이 따를 수는 있다."
    fix: "「세션에 실린 CLAUDE.md 를 모델이 따른다」 로 낮추거나 두 줄을 지운다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC9
    path: "plugins/project-init/README.md"
    anchor: "설치된 Hook 「PostToolUse 가 모든 도구 호출 뒤에 불린다고 적는다」"
    line: 113
    claim: "훅 문서가 모든 호출 뒤라고 적는다고 옮겼다. 112행도 「모든 Bash · EnterWorktree invocation 뒤에 발화해야 한다」 로 적는다. 문서대로면 `git checkout -b X && 실패하는 명령` 처럼 실패로 끝난 호출은 이 훅이 보지 못한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "https://code.claude.com/docs/en/hooks — 성공한 뒤에만 불리고 실패는 PostToolUseFailure. hooks.json 에는 PostToolUse 뿐이다"
    fix: "「성공한 호출 뒤」 로 고치고 실패한 호출은 검사 밖이라고 적는다. PostToolUseFailure 를 등록할지는 따로 정한다."
    size: 한줄
    held_by: "없음(#265 는 이름 있는 EnterWorktree 의 다른 문제다)"
    확신: 높음
  - id: RC10
    path: "plugins/project-init/hooks/hooks.json"
    anchor: "command — `/bin/sh ${CLAUDE_PLUGIN_ROOT}/scripts/devbrew-python.sh …`"
    line: 10
    claim: "셸 꼴 명령에 따옴표 없는 `${CLAUDE_PLUGIN_ROOT}` 가 둘 있다. shared/tests/test_invocation_surface.sh:312-313 은 이 경고를 「선재」 로 면제한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "https://code.claude.com/docs/en/plugins/components — 큰따옴표로 감싸라. 설치 경로에 빈칸이 있으면 훅이 깨진다(추론)"
    fix: "두 자리를 `\\\"${CLAUDE_PLUGIN_ROOT}/…\\\"` 로 감싸고 테스트의 면제를 함께 걷는다."
    size: 작음
    held_by: "없음(면제 주석은 qg 핸드오프 보고서 3부의 행이라고만 한다)"
    확신: 높음
  - id: RC11
    path: "shared/README.md"
    anchor: "배포되는 것 — 「설치 시점에 링크가 실제 내용으로 역참조된다」"
    line: 12
    claim: "조건 없이 적혀 있다(suite-lock/README.md:12 · test-selection/README.md:3 도). GitHub 로 등록한 마켓플레이스에서는 맞고, 로컬 경로 설치는 문서상 다르다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "https://code.claude.com/docs/en/plugins/host-marketplace — 로컬 경로 설치는 플러그인 밖 링크를 건너뛴다. 그 자리에서 읽는 경우라면 링크가 그대로 산다"
    fix: "정본 한 곳에 「깃으로 받은 마켓플레이스에서」 를 붙이고 나머지 둘은 그곳을 가리킨다."
    size: 한줄
    held_by: "없음(열린 #504 가 shared/test-selection/README.md 를 고친다)"
    확신: 중간
  - id: RC12
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "「싣지 않으면 … 하위 agent 는 리더의 모델로 뜬다」"
    line: 23
    claim: "하위 agent 기본 모델 설정을 빠뜨렸다. qg README:141 과 docs/plugin-authoring.md:25 는 그 설정이 세션 모델보다 앞이라고 바르게 적는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "https://code.claude.com/docs/en/sub-agents — agent 정의 → CLAUDE_CODE_SUBAGENT_MODEL → 주 대화 모델"
    fix: "「agent 정의의 모델, 없으면 하위 agent 기본 모델 설정이나 리더의 모델」 로 고친다."
    size: 한줄
    held_by: "없음(열린 #506 · #508 이 같은 파일을 고친다)"
    확신: 높음
  - id: RC13
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "「CLAUDE.md를 `@AGENTS.md` thin pointer로 발행한다 (Codex/Cursor 등 16+ 벤더 호환 …)」"
    line: 200
    claim: "Claude Code 가 AGENTS.md 를 읽게 하려고 한 줄짜리 CLAUDE.md 를 만든다(295행 · README:54-55 도). v2.1.277 부터는 없어도 읽는다. 「16+ 벤더」 는 agents.md 가 이름을 든 도구 23개(요약)와 모순되지 않는다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "https://code.claude.com/docs/en/memory#agents-md — 한 줄 포인터는 둬도 되고 지워도 된다"
    fix: "틀린 것은 아니다. 포인터를 계속 만들지 정하고, 만든다면 이유를 「바로 못 읽는 판 · 세션 대비」 로 적는다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC14
    path: "plugins/quality-gates/tests/e2e-scenarios.md"
    anchor: "## Setup (once) — `pr-review-toolkit`, `feature-dev`, and `superpowers`"
    line: 17
    claim: "qg 가 부르지 않는 feature-dev 설치를 요구하고, 옛 브랜치 · 「23 tests pass」 · v1.5.0 시나리오를 따라 하라고 한다. 머리말은 B–F · I 의 scout 서술만 역사라고 밝힌다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/quality-gates/tests/test_review_scope_composition.sh:271-272(feature-dev:code-architect 를 부르는 표면 0) · README:219 의 요구 목록에 feature-dev 가 없음을 test_readme_scope_reconcile.sh:28 이 지킨다"
    fix: "지금 도는 시나리오(T-1 · V1 · V2 · V5)만 남기고 나머지는 지운다."
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC15
    path: "plugins/project-init/README.md"
    anchor: "은퇴 표 — `disableAllHooks`(모든 플러그인의 훅과 설정에 직접 적은 훅이 함께 꺼진다)"
    line: 98
    claim: "예외를 적지 않는다. 조직 관리 설정의 훅은 이 키로 꺼지지 않고, 이 키는 사용자 상태줄도 함께 끈다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "https://code.claude.com/docs/en/hooks · https://code.claude.com/docs/en/settings-reference(훅 · 사용자 상태줄 · @ 파일 제안 명령을 한 번에 끈다)"
    fix: "「관리 설정의 훅은 빼고 — 상태줄도 꺼진다」 를 덧붙인다."
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC16
    path: "plugins/"
    anchor: "마크다운의 경로 표기 — grep 집계"
    line: 0
    claim: "plugins 아래 md 에서 `[글](상대경로)` 꼴은 8개 파일 11줄(CHANGELOG 3줄 포함)이다. 백틱 안 경로(`/` 와 .md · .py · .sh · .json · .tsv 가 든 꼴)는 skills · references · README 만 세도 40개 파일 344줄이다. Grep 은 심볼릭 링크를 건너뛰므로 하한이다."
    touches: []
    decides: [OQ1]
    kind: 공허
    harm: 낮음
    evidence: "결함이 아니라 OQ1 의 근거다. 링크 문법만 보는 도구의 대상은 이 레포 경로 언급의 작은 일부다."
    fix: "없음 — 도구를 고를 때 쓴다."
    size: 한줄
    held_by: "없음"
    확신: 중간

unanswered: "격리 agent 의 EnterWorktree 경로 지정 · 쌓인 PR 의 바탕 삭제 결과는 문서와 레포 실측이 갈려 남긴다. hc 의 `run --label` · `wait --timeout`, mattpocock-skills 최신 판, 심볼릭 링크 agent 가 dispatch 되지 않는다는 주장은 확인 못 함."
```

## OQ1 — 근거 요약(결정은 하지 않음)

| 무엇 | 기성 도구가 잡는 것 | 이 레포에서 남는 빈 곳 |
|---|---|---|
| 끊긴 경로 | remark-validate-links · lychee: `[글](경로)` 와 앵커 | 백틱 경로 · `<SD>/` · `${CLAUDE_PLUGIN_ROOT}/` 자리표 · 글 속 절 이름 인용 |
| Python 죽은 코드 | vulture: 파일을 넘는 후보 · ruff F401: import | SKILL.md · 셸에서만 부르는 스크립트의 생사 · 테스트만 부르는 함수 |
| 셸 죽은 코드 | shellcheck SC2329: `exit` 로 끝나는 스크립트의 안 불리는 함수 | source 되는 공유 파일. 예: runner_common.sh 의 codex_extract_or_fallback(주석이 부르는 러너가 없다고 스스로 밝힌다 — out/29.md 도 냈다) |

## 맞다고 확인한 것(다시 볼 필요 없음)

- docs/plugin-authoring.md: 10행 validate 경고 · 25행 모델 순서 · 46-51행 plugin-dev 이름
- CLAUDE.md: 판 문자열로 갱신을 알아챈다. 단 로컬 경로 마켓플레이스는 그 자리에서 읽어 판과 무관하다.
- 레포가 부르는 superpowers · grilling · pr-review-toolkit 이름은 모두 있다.
- brief-handoff.md:19 의 모델 등급 낱말, 마무리 메뉴 3번, workflow_superpowers.py 가 읽는 계획 · 원장 꼴
- codex 러너의 옵션과 프로필 자리(0.134.0 이상 기준), gh 의 `-R` · `--active` · `--hostname`
- conducting-manual.md:12 「백그라운드 agent 에는 질문 도구가 없다」 — 하위 agent 모두가 그렇다. worktree 안에서 새 worktree 를 못 만든다는 문장도 맞다.
- security-reviewer.md:58 의 `$0–$9`, disableSkillShellExecution 이 넣는 글

## 못 본 것

- hooks 문서의 뒤쪽 20만 자, settings-reference 본문 절, sub-agents · skills 의 끝부분.
- spec-distill README:232 「메인 statusLine 은 플러그인이 못 켠다」 — 뒷받침하거나 뒤집는 문장을 찾지 못했다. 262행에 대해 문서가 말하는 것은 새 갱신이 오면 도는 스크립트를 취소한다는 데까지이고, 자식 프로세스는 말하지 않는다.
- dependencies.md 의 세션 기록 칸들(문서에 없다고 스스로 적음)과 `installPath` 실측의 재확인.
- vulture · deadcode 의 PyPI 페이지는 열리지 않아 GitHub API 로 대신했다. deadcode 의 최신 판은 모른다.
- 열린 PR 은 바뀐 파일 목록만 봤다. diff 가 위 문장들을 이미 고쳤는지는 모른다.
- 테스트 폴더의 주석은 일부만 훑었다.

## 이 구역 한눈에

바깥 도구의 이름 · 옵션은 대부분 지금도 맞다. 낡은 것은 「왜 이렇게 했나」 를 설명하는 문장에 몰려 있다.
근거가 가장 뚜렷한 것은 RC1(REVIEW.md) · RC2(skill 만 Agent) · RC9(PostToolUse 는 성공 뒤만)이고, 동작에 닿는 것은 RC3(codex 로그인 확인)이다.
RC1 · RC2 · RC4 · RC5 · RC11 · RC12 의 파일은 열린 PR(#497 · #504 · #506 · #507 · #508)이 함께 고치고 있어 순서를 정할 때 봐야 한다.
~~~~

### 조사 31 — repo-researcher · R1 · 묶음 1
~~~~
# 구역 「열린 이슈 26개」 조사 결과

읽는 법
- 기준은 워크트리 HEAD 78fedff97 이다. 읽기와 찾기만 했고 테스트는 돌리지 않았다.
- 경로 줄임: `SD/` = `plugins/spec-distill/`, `QG/` = `plugins/quality-gates/`. 그 밖은 레포 루트 기준이다.
- 고쳐졌거나 대상이 사라진 항목은 `kind: 죽은것` 으로 적었다. 코드 결함이 아니라 「이슈에 남은 낡은 줄」 이라는 뜻이고, 고칠 일은 이슈에서 지우는 것이다.
- claim 머리의 번호는 이슈 코멘트의 표 번호다. 표가 없는 이슈는 본문 순서다.
- `decides`: 닫기 · 지우기는 OQ3, 묶음 · 겹침은 OQ2.

```yaml
repo_claims:
# ---- #265 (21항목: 남음 11 · 고쳐짐 6 · 확인 못 함 4)
- {id: RC1, path: SD/tests/test_conducting_loop.sh, anchor: "GUARD_RE", line: 241, claim: "#265 1 — 그대로. 계획 agent 중복 방지 락이 문구만 보고, 살아 있는 agent 행의 칸 순서와 relay 거르기는 잠그지 않는다.", touches: [], decides: [OQ2], kind: 공허, harm: 낮음, evidence: "SD/tests/test_conducting_loop.sh#GUARD_RE 241-247 은 정규식 한 줄 대조", fix: "relay 몫은 #506 머지 뒤 빼고, 칸 순서만 실행으로 재거나 닫는다", size: 작음, held_by: "#506(relay 몫만)", 확신: 높음}
- {id: RC2, path: SD/references/conducting-step-2.md, anchor: "relay-<순번>.md", line: 3, claim: "#265 2 — 그대로. 질문 원문과 옮김 기록이 같은 이름 틀을 써서 대조 글롭에 섞인다(conducting-step-4.md:3 도 같다).", touches: [], decides: [OQ2], kind: 갈라짐, harm: 중간, evidence: "SD/references/conductor-dispatch.md#relay-<번호>.md 61,63 · SD/skills/epic-conductor/SKILL.md:128 글롭 relay-*.md", fix: "#506 이 옮김 대조를 지우면 사라진다. 머지 뒤 확인하고 뺀다", size: 한줄, held_by: "#506", 확신: 높음}
- {id: RC3, path: SD/scripts/conductor_ledger.py, anchor: "status --porcelain --untracked-files=all", line: 235, claim: "#265 3 — 그대로. 작업 트리를 지우기 전 확인이 git 이 무시하는 파일(.env 등)을 보이지 않는다.", touches: [], decides: [OQ3], kind: 갈라짐, harm: 높음, evidence: "SD/references/conductor-remote.md:63 의 확인은 --ignored 를 쓴다", fix: "cleanup-check 도 무시된 파일을 알림으로 낸다", size: 작음, held_by: "#265", 확신: 높음}
- {id: RC4, path: SD/scripts/conductor_ledger.py, anchor: "merge-base --is-ancestor", line: 2298, claim: "#265 4 — 그대로. squash · rebase 로 머지한 브랜치를 조상 여부만으로 갈라 열린 에픽으로 본다.", touches: [], decides: [], kind: 틀린정보, harm: 낮음, evidence: "CLAUDE.md#Git Workflow 는 merge commit 만 쓴다 — 이 레포에서는 드러나지 않는다", fix: "PR 캐시의 머지 상태를 함께 보거나 한계로 적는다", size: 작음, held_by: "#265", 확신: 높음}
- {id: RC5, path: shared/settings/roadmap_model.py, anchor: "APPROVAL_YES", line: 738, claim: "#265 5 — 그대로. 승인 줄 판독에 「승인됐」 축약이 없고 날짜 정규식(:298)의 \\d 는 전각 숫자도 받는다.", touches: [], decides: [], kind: 틀린정보, harm: 낮음, evidence: "shared/settings/roadmap_model.py#APPROVAL_YES", fix: "축약 하나를 더하거나 항목을 닫는다", size: 한줄, held_by: "#265", 확신: 높음}
- {id: RC6, path: tools/suite/run-all.sh, anchor: "[ -s \"$LIST\" ] && exit 1 || exit 0", line: 282, claim: "#265 6 — 그대로. 전체 실행이 찾은 테스트 수를 내지 않아, 찾기가 0건이어도 통과로 끝날 수 있다.", touches: [], decides: [], kind: 공허, harm: 높음, evidence: "tools/suite/run-all.sh 235-282 에 셈 줄 없음(일부만 도는 모드에만 있다)", fix: "찾은 파일 수를 내고 0이면 실패로 끝낸다", size: 작음, held_by: "#265", 확신: 높음}
- {id: RC7, path: SD/skills/epic-conductor/SKILL.md, anchor: "걸음 6", line: 128, claim: "#265 7 — 그대로. SKILL 은 옮김 대조를 걸음 6 에 두는데 conducting-step-6.md · step-7.md 어디에도 그 걸음이 없다.", touches: [], decides: [OQ2], kind: 갈라짐, harm: 중간, evidence: "SD/references/conducting-step-6.md 에 옮김 · relay 0건", fix: "#506 이 대조를 지우면 사라진다", size: 한줄, held_by: "#506", 확신: 높음}
- {id: RC8, path: SD/scripts/conductor_ledger.py, anchor: "c_drop", line: 1003, claim: "#265 9 — 그대로. drop --where 글= 에 에픽 한정이 없어 다른 에픽의 같은 글 행까지 지운다.", touches: [], decides: [], kind: 틀린정보, harm: 중간, evidence: "SD/scripts/conductor_ledger.py#c_drop 1003-1029", fix: "여러 에픽에 걸리면 멈추고 행을 보인다", size: 작음, held_by: "#265 (#507 이 같은 파일을 고친다)", 확신: 높음}
- {id: RC9, path: SD/tests/test_roadmap_status.sh, anchor: "읽기 전용 AST 락", claim: "#265 14 — 그대로. 읽기 전용 락에 __dict__ 우회 갈래가 없다.", touches: [], decides: [], kind: 공허, harm: 낮음, evidence: "같은 파일에 __dict__ 0건", fix: "실제 위험이 없으면 닫는다", size: 작음, held_by: "#265", 확신: 높음}
- {id: RC10, path: shared/settings/roadmap_model.py, anchor: "짧게 읽음", line: 206, claim: "#265 15 — 그대로. 「짧게 읽음」 이 개체 없음(<blob> missing)까지 덮어 원인이 틀리게 나온다.", touches: [], decides: [], kind: 틀린정보, harm: 낮음, evidence: "SD/scripts/control_plane.py:740 이 missing 줄을 건너뛴다", fix: "missing 을 따로 말한다", size: 작음, held_by: "#265", 확신: 중간}
- {id: RC11, path: SD/references/conductor-dispatch.md, anchor: "전체 스위트는 잠금 아래 끝에 한 번", line: 42, claim: "#265 18 — 그대로. 병렬이 많아도 담당자마다 전체 스위트를 돌린다(:176, :205 도 같다). #405 · #479 와 같은 뿌리다.", touches: [], decides: [OQ2], kind: 중복, harm: 낮음, evidence: "issues/405.md · 479.md 가 같은 대기 시간을 다룬다", fix: "#405 · #479 와 한 묶음으로 옮긴다", size: 중간, held_by: "#405 · #479", 확신: 높음}
- {id: RC12, path: SD/skills/epic-conductor/SKILL.md, anchor: "받은 인자가 비었으면", line: 58, claim: "#265 8 · 12 · 13 · 17 · 19 · 21 — 고쳐짐. 8 · 17 은 PR #448, 13 은 PR #395/#433, 12 는 커밋 4ff932bc, 19 는 e9bc4060, 21 은 PR #367(conducting-resume.md).", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "SD/tests/test_roadmap_status.sh:28 gc.auto=0 · SD/references/conductor-dispatch.md:38 레포 밖 임시 자리 · SD/scripts/branch_tip.py", fix: "이슈에서 여섯 항목을 지운다", size: 한줄, held_by: "없음", 확신: 높음}
- {id: RC13, path: SD/references/conducting.md, anchor: "알림 도구", line: 50, claim: "#265 10 · 11 · 16 · 20 — 확인 못 함. 10 · 11 은 실측이 필요하고, 16 은 단언별 대조를 못 했고, 20 은 어느 호출 자리인지 특정되지 않는다.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "issues/265.md 코멘트도 같은 넷을 「확인 못함」 으로 둔다", fix: "11월부터 증상이 없으면 닫을 후보로 사용자에게 올린다", size: 작음, held_by: "#265", 확신: 낮음}

# ---- #266 (24항목: 남음 6 · 고쳐짐 6 · 대상 소멸 10 · 특정 불가 2)
- {id: RC14, path: QG/tests/test_governance_no_capability_caps.sh, anchor: "파일 전체", claim: "#266 1 · 2 · 3 · 6 · 7 · 13 — 대상 소멸. 철학 문서 폴더와 P13 · 목차 · AC5 · U6 단언이 없다(PR #390).", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "docs/philosophy 폴더 없음 · docs/removed-tests.md:237,266", fix: "이슈에서 지운다", size: 한줄, held_by: "없음", 확신: 높음}
- {id: RC15, path: shared/tests/test_docreview_profiles.sh, anchor: "required_sections 단언", line: 107, claim: "#266 4 · 5 · 8 · 15 · 16 · 18 — 고쳐짐. 4 · 5 · 15 · 16 · 18 은 #337 로드맵 E7(PR #395 · #433)이 맡았다. 8 도 지금 코드에 chore/x 대조가 있다.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "SD/tests/test_epic_conductor_skill.sh:122-144,277 · test_conductor_e2e.sh:54,77 · test_critiquing_artifacts_skill.sh:46-47 · plugins/project-init/tests/test_post_tool_use.py:798", fix: "이슈에서 지운다(5 의 대상은 #506 이 삭제한다)", size: 한줄, held_by: "없음", 확신: 중간}
- {id: RC16, path: shared/deps/check_deps.py, anchor: "measure 하위 명령 없음", claim: "#266 14 · 17 · 21 · 22 — 대상 소멸. 판 재기는 PR #453 으로, plugin-audit 은 PR #403 으로 없어졌다.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "check_deps.py 에 measure 0건 · test_check_deps.sh 에 qgrc 0건 · plugins/ 에 plugin-audit 없음", fix: "이슈에서 지운다", size: 한줄, held_by: "없음", 확신: 높음}
- {id: RC17, path: SD/references/docreview-profiles/design-doc.md, anchor: "처분 안내", line: 119, claim: "#266 9 — 그대로. 빠진 절은 fix/ask 라 하고(:119) 수용 기준 · 목표를 바꾸면 decide 라 해(:123), 그 절이 빠졌을 때의 처분이 갈린다.", touches: [], decides: [], kind: 갈라짐, harm: 중간, evidence: "SD/references/docreview-profiles/design-doc.md:123", fix: "어느 줄이 이기는지 한 마디 더한다", size: 한줄, held_by: "#266", 확신: 중간}
- {id: RC18, path: docs/git-workflow/branch-strategy.md, anchor: "STOP, 브랜치 먼저 생성", line: 89, claim: "#266 10 — 그대로. 이 줄이 worktree 로 시작하는 길을 가리키지 않는다.", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "SD/skills/context-build/references/worktree-entry.md 는 워크트리로 시작한다", fix: "「브랜치나 worktree」 로 넓힌다", size: 한줄, held_by: "#266", 확신: 중간}
- {id: RC19, path: SD/skills/epic-conductor/SKILL.md, anchor: "하나면 그것", line: 65, claim: "#266 12 — 그대로. 남은 하나가 「검사 불가」 로드맵일 때 고를지 말하지 않는다.", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "같은 파일 §2 에 그 경우의 갈래 없음", fix: "한 구절을 더하거나 모델 판단으로 두고 닫는다", size: 한줄, held_by: "#266", 확신: 중간}
- {id: RC20, path: SD/tests/test_conductor_ledger.py, anchor: "test_claim_takeover_release_still_work", line: 281, claim: "#266 19 — 일부만. release 의 rc 와 출력 글만 보고 푼 뒤의 상태는 보지 않는다.", touches: [], decides: [], kind: 공허, harm: 낮음, evidence: "같은 테스트 281-287", fix: "상태 단언 한 줄을 더한다", size: 한줄, held_by: "#266", 확신: 높음}
- {id: RC21, path: shared/tests/test_cost_disclosure.sh, anchor: "코퍼스 SKILL.md", line: 13, claim: "#266 20 — 그대로. 지출 승인 재유입 락이 SKILL.md 만 보고 references 는 보지 않는다.", touches: [], decides: [], kind: 공허, harm: 낮음, evidence: "같은 파일 :2,13-14", fix: "지킬 뜻이 남았는지 먼저 정한다", size: 작음, held_by: "#266", 확신: 높음}
- {id: RC22, path: QG/README.md, anchor: "P22 generalization", line: 27, claim: "#266 24 — 그대로이고 뿌리가 더 크다. 정의하던 철학 문서가 없는데 원칙 번호(P#, Law N) 인용이 plugins 의 테스트 · CHANGELOG 밖 53파일 264줄에 남아 있다.", touches: [], decides: [OQ2], kind: 틀린정보, harm: 중간, evidence: "docs/philosophy 없음 · 많은 곳: QG/README.md 34줄, SD/README.md 63줄, quality-pipeline SKILL.md 29줄 · SD/README.md:129 와 SD/references/trivia-escape.md:3,10 은 philosophy 를 이름으로 인용", fix: "번호를 빼고 뜻만 남기는 일을 한 PR 로 한다", size: 큼, held_by: "#266(README 한 줄만). 나머지는 없음", 확신: 높음}
- {id: RC23, path: shared/entry/check_invocation_surface.py, anchor: "LIVE_PREFIX", line: 78, claim: "#266 24 와 같은 뿌리 — 검사 대상 목록에 없는 폴더 docs/philosophy/ 가 남아 있고 테스트가 그것을 잠근다.", touches: [], decides: [OQ2], kind: 죽은것, harm: 낮음, evidence: "docs/philosophy 폴더 없음 · shared/tests/test_invocation_surface.sh:170-171", fix: "접두와 짝 단언을 함께 뺀다", size: 작음, held_by: "없음", 확신: 높음}
- {id: RC24, path: docs/superpowers/specs/2026-10-23-rules-docs-cleanup-design.md, anchor: "## 미룸", claim: "#266 11 · 23 — 무엇을 가리키는지 특정되지 않는다(메모 위치 · CHANGELOG 짧은 줄). 둘 다 끝난 일의 기록이다.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "issues/266.md 코멘트도 「특정되지 않는다」", fix: "닫는다", size: 한줄, held_by: "없음", 확신: 중간}

# ---- #267 (16항목 + 코멘트 2)
- {id: RC25, path: shared/codex/codex_findings_to_yaml.py, anchor: "STDERR_KINDS", line: 191, claim: "#267 1 — 그대로. AuthenticationError · unauthorized_client · token_expired 는 인증 실패로 판정되는데 사유는 other 로 나온다. :192 주석 「모두 받는다」 도 틀렸다.", touches: [], decides: [], kind: 갈라짐, harm: 중간, evidence: "같은 파일 #AUTH_ERROR_RE 56-60", fix: "분류가 AUTH_ERROR_RE 를 그대로 쓴다", size: 작음, held_by: "#267", 확신: 높음}
- {id: RC26, path: shared/test-selection/compute-test-scope-candidates.sh, anchor: "지원 파일", line: 20, claim: "#267 2 · 4 · 7 · 13 — 고쳐짐. 2 는 #346(#474 · #500 보강), 4 는 #452 묶음과 #346 경로 전달, 7 은 #346 응답 사본 대조, 13 은 커밋 4a94603a.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "QG/scripts/review_batches.py · quality-pipeline SKILL.md 544-580", fix: "이슈에서 지운다(4 는 크기 상한만 없다)", size: 한줄, held_by: "없음", 확신: 높음}
- {id: RC27, path: QG/skills/quality-pipeline/SKILL.md, anchor: "codex 와 재비판은 나누지 않는다", line: 419, claim: "#267 3 · 8 · 15 — 할 일 아님. 3 은 plugin-audit 삭제(#403), 15 는 고치기 반복 삭제로 대상이 없고, 8 은 「나누지 않는다」 로 정해졌다.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "SKILL.md:419 · plugins/ 에 plugin-audit 없음", fix: "이슈에서 지운다", size: 한줄, held_by: "없음", 확신: 높음}
- {id: RC28, path: QG/skills/quality-pipeline/SKILL.md, anchor: "나란히 부른다", line: 419, claim: "#267 5 · 6 — 그대로. 동시 agent 대기열도, 큰 실행 전 범위를 고르는 질문도 없다. 묶음(#452)이 생겨 필요는 줄었다.", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "QG/scripts 에 대기열 없음", fix: "묶음이 생긴 뒤에도 겪는지 보고 닫을지 정한다", size: 중간, held_by: "#267", 확신: 중간}
- {id: RC29, path: SD/skills/intent-sync/SKILL.md, anchor: "워크트리 걸음", line: 171, claim: "#267 9 + 코멘트 1 — 그대로. 격리 세션에서 묶인 펜스가 거부되는 문제를 푸는 러너가 없다. #400 과 같은 뿌리다.", touches: [], decides: [OQ2], kind: 중복, harm: 중간, evidence: "issues/400.md 가 같은 펜스를 글로 걷을지 묻는다", fix: "#400 으로 합친다", size: 큼, held_by: "#400", 확신: 중간}
- {id: RC30, path: QG/skills/quality-pipeline/SKILL.md, anchor: "multiSelect: true", line: 885, claim: "#267 10 — 꼴은 그대로지만 부딪히는 답을 다루는 규칙(:893, :895)이 생겨 문제는 거의 풀렸다. #361 첫째와 겹친다.", touches: [], decides: [OQ3], kind: 중복, harm: 낮음, evidence: "같은 파일 876-898", fix: "#361 로 합치고 뺀다", size: 한줄, held_by: "#361 · 말투 걷기 E11", 확신: 중간}
- {id: RC31, path: QG/skills/quality-pipeline/references/state-file-format.md, anchor: "판정 보고서 꼴", line: 13, claim: "#267 11 — 그대로. 판정 보고서에 요약 절이 없다. 지휘 쪽 qg-review.md 「결과 글」 이 일부를 대신한다.", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "같은 파일 13-79", fix: "필요한지 다시 정한다", size: 작음, held_by: "#267", 확신: 중간}
- {id: RC32, path: QG/scripts/doc_paths.py, anchor: "(\"README*\", \"CHANGELOG*\")", line: 36, claim: "#267 12 — 그대로. 끝난 설계 · 계획 문서가 기본으로 리뷰 diff 에 든다.", touches: [], decides: [], kind: 갈라짐, harm: 중간, evidence: "이번 조사의 COMMON.md 도 끝난 설계 · 계획 문서를 역사로 보고 세지 않는다", fix: "이 레포의 문서 경로 설정에 더할지 정한다", size: 작음, held_by: "#267", 확신: 높음}
- {id: RC33, path: SD/skills/epic-conductor/references/qg-review.md, anchor: "로드맵 단위 qg 리뷰는 없다", line: 66, claim: "#267 14 · 16 — 전제가 거의 사라졌다. 로드맵 전체 qg 가 없어졌고 고침 길은 「되돌리기」 절에 있다. 크기 라우팅 문장은 어디에도 없다.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "같은 파일 ## 되돌리기 · :276", fix: "닫을 후보. 16 은 사용자가 승인한 항목이라 닫기 전에 묻는다", size: 한줄, held_by: "#267", 확신: 중간}
- {id: RC34, path: SD/skills/intent-sync/SKILL.md, anchor: "브랜치 이름 바꾸기", line: 171, claim: "#267 코멘트 2 — 그대로. 하니스의 worktree-<이름> 브랜치에 훅과 skill 이 다른 이름을 권한다.", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "plugins/project-init/hooks 에 worktree- 0건", fix: "훅이 worktree- 접두를 떼고 권한다", size: 작음, held_by: "#267", 확신: 높음}

# ---- #277 · #321 · #361
- {id: RC35, path: REVIEW.md, anchor: "# REVIEW", claim: "#277 할 일 둘 — 그대로. 레포 맨 위에 REVIEW.md 가 있고 spec-distill 은 싣지만 quality-gates 리뷰어는 읽지 않는다. 하위 폴더 것도 정해지지 않았다.", touches: [], decides: [OQ2], kind: 갈라짐, harm: 중간, evidence: "QG/ 에 REVIEW.md 0건 · shared/settings/team_layout.py · SD/references/conducting-team.md:21", fix: "qg 재검토 E5 에 붙일지 따로 할지 정한다", size: 중간, held_by: "#277", 확신: 높음}
- {id: RC36, path: shared/suite-lock/suite_lock.py, anchor: "lock_path", line: 47, claim: "#321 — 그대로. 잠금 자리가 로드맵마다 달라 두 로드맵이 같은 기계에서 스위트를 겹쳐 돌릴 수 있다.", touches: [], decides: [OQ2], kind: 갈라짐, harm: 중간, evidence: "lock_path(machine_dir) 47-49", fix: "#405 · #479 와 한 묶음으로 본다", size: 작음, held_by: "#321", 확신: 높음}
- {id: RC37, path: QG/skills/quality-pipeline/SKILL.md, anchor: "낮춘 지적 질문", line: 876, claim: "#361 첫째 — 그대로. 낮춘 지적 질문 글은 말투 걷기 로드맵 E11 의 범위에 든다.", touches: [], decides: [OQ2], kind: 중복, harm: 낮음, evidence: "docs/superpowers/roadmaps 의 2026-11-29 말투 걷기 로드맵 E11 · #267 10", fix: "E11 에 맡기고 #267 10 을 여기로 합친다", size: 작음, held_by: "말투 걷기 E11", 확신: 중간}
- {id: RC38, path: QG/scripts/publish-comment.sh, anchor: "게시", claim: "#361 둘째 — 그대로. 게시 쪽 요구를 다룬 변경을 찾지 못했다.", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "quality-pipeline SKILL.md ## Publish", fix: "E11 뒤 남은 몫만 다시 적는다", size: 작음, held_by: "#361", 확신: 중간}

# ---- #377
- {id: RC39, path: shared/suite-lock/suite_lock.py, anchor: "describe", line: 93, claim: "#377 여섯의 1 — 그대로. 잠금 자리에 .DS_Store 같은 것이 있으면 describe 가 가르지 않고, 보내기 전 확인은 안 잡힌 것으로 읽는다.", touches: [], decides: [], kind: 틀린정보, harm: 중간, evidence: "SD/skills/epic-conductor/references/qg-review.md:80 「주인 기록 없는 잠금」", fix: "잠금 꼴이 아닌 것을 따로 말한다", size: 작음, held_by: "#377", 확신: 높음}
- {id: RC40, path: QG/scripts/with-suite-lock.sh, anchor: "2>/dev/null", line: 35, claim: "#377 여섯의 2 · 3 — 그대로. 겹침 기록 쓰기 실패와 옛 지적 목록 지우기 실패를 알리지 않는다.", touches: [], decides: [], kind: 틀린정보, harm: 낮음, evidence: "QG/scripts/synthesize_findings.py:882-885 except OSError: pass", fix: "실패 사유 한 줄을 낸다", size: 작음, held_by: "#377", 확신: 높음}
- {id: RC41, path: shared/test-selection/run-test-selection.sh, anchor: "unittest_probe", line: 461, claim: "#377 여섯의 4 — 그대로. 탐침에 시간 한도가 없고 적힌 한계가 남아 있다.", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "같은 파일 461-503", fix: "#504 머지 뒤 시간 한도만 볼지 정한다", size: 작음, held_by: "#377 (#504 가 같은 파일)", 확신: 높음}
- {id: RC42, path: QG/tests/test_heredoc_nonce.sh, anchor: ".strip()", line: 85, claim: "#377 여섯의 5 — 그대로. here-doc 끝 줄 비교가 strip 이고 test_slot_files.sh:623 은 $RD/ 표기만 본다.", touches: [], decides: [], kind: 공허, harm: 낮음, evidence: "QG/tests/test_slot_files.sh:623", fix: "끝 줄을 글자 그대로 견준다", size: 작음, held_by: "#377", 확신: 높음}
- {id: RC43, path: QG/scripts/publish-comment.sh, anchor: "--paginate", line: 183, claim: "#377 여섯의 6 — 그대로지만 쪽을 다 읽어 결과는 맞다.", touches: [], decides: [OQ3], kind: 공허, harm: 낮음, evidence: "이슈 글도 「결과는 맞다」", fix: "닫는다", size: 한줄, held_by: "#377", 확신: 중간}
- {id: RC44, path: SD/skills/epic-conductor/references/qg-review.md, anchor: "--suite-lock '<경로>'", line: 14, claim: "#377 호출 줄 인용 — 그대로. 경로에 작은따옴표가 든 경우를 말하지 않는다(:17 도 같다).", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "같은 파일 :14,17", fix: "닫을 후보(드문 경로)", size: 한줄, held_by: "#377", 확신: 높음}
- {id: RC45, path: SD/skills/epic-conductor/references/qg-review.md, anchor: "asked 자리 칸", line: 345, claim: "#377 R9 미룸 다섯 — asked 자리 칸은 그대로(같은 이름이면 -2 를 붙인다). 나머지 넷은 개별 확인 못 함.", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "SD/scripts/qg_review_state.py:297 asked 면 대상 없이 이름만 낸다", fix: "넷은 #506 · #507 머지 뒤 다시 본다", size: 작음, held_by: "#377", 확신: 낮음}
- {id: RC46, path: SD/skills/epic-conductor/references/qg-review.md, anchor: "보내기 전 확인", line: 80, claim: "#377 통합 리뷰 인계 둘 — 잠금 주인이 quality-gates 인 경우를 가르지 않는 것은 그대로. scope-empty 이름이 실제와 다른지는 확인 못 함.", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "QG/scripts/verdict.py:31 의 주석과 SKILL.md:821 의 쓰임은 있다", fix: "주인을 함께 보인다", size: 작음, held_by: "#377", 확신: 중간}
- {id: RC47, path: SD/tests/test_leader_seat.py, anchor: "test_columns_match_the_machine_state", line: 176, claim: "#377 흔들린 테스트 둘 — plugin-audit 것은 소멸(#403). 이 테스트는 남아 있으나 흔들린 원인이 풀렸는지 확인 못 함.", touches: [], decides: [], kind: 죽은것, harm: 낮음, evidence: "plugins/ 에 plugin-audit 없음", fix: "다시 흔들리지 않으면 뺀다", size: 한줄, held_by: "#377", 확신: 낮음}
- {id: RC48, path: tools/suite/run-all.sh, anchor: "로케일 고정 없음", claim: "#377 로케일 — 그대로. LC_ALL=en_US.UTF-8 이면 한글 절 머리를 awk 로 뽑는 락이 거짓으로 실패한다고 이슈가 적었고, 러너도 테스트도 로케일을 고정하지 않는다.", touches: [], decides: [], kind: 틀린정보, harm: 중간, evidence: "run-all.sh · assert.sh · 이슈가 든 세 테스트에 LC_ALL 0건(실패는 다시 재지 않음)", fix: "러너에서 LC_ALL=C 를 고정한다", size: 한줄, held_by: "#377", 확신: 중간}
- {id: RC49, path: QG/tests/test_setup_qg.sh, anchor: "|| exit 1", line: 27, claim: "#377 R8 둘 — mktemp 뒤 cd 가드는 고쳐짐(PR #443 으로 추정). unclaimed 관찰은 확인 못 함.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "test_setup_qg.sh:27", fix: "앞 항목을 지운다", size: 한줄, held_by: "없음", 확신: 중간}
- {id: RC50, path: docs/superpowers/roadmaps/2026-11-14-qg-epic-roadmap-intent-review-brief/end-checks.md, anchor: "손 확인", claim: "#377 손 확인 셋 — 했다는 기록을 찾지 못했다. R4 · R6 열 행은 이슈 스스로 할 일 없음이라 적었다.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "issues/377.md 끝 절", fix: "그동안의 PR 게시와 지휘 리뷰를 증거로 닫을지 묻는다", size: 작음, held_by: "#377", 확신: 낮음}
- {id: RC51, path: docs/qg-intent-answers, anchor: "20261130T154505Z-6a4d3401dda8.md", claim: "#377 과 인접(이슈에 없음) — 걷힌 의도 답 기록의 폴더가 남아 있다.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "의도 점검은 PR #372 로 걷혔다", fix: "archive 로 옮기거나 지운다", size: 작음, held_by: "없음", 확신: 중간}

# ---- #400 · #405 · #430
- {id: RC52, path: SD/skills, anchor: "bash 펜스", claim: "#400 — 결정하지 않은 물음이다. 의도 맞추기 몫은 PR #475 가 다시 지으며 줄였고, 나머지는 skill 크기 로드맵 E3–E5 와 말투 E9–E11 에 닿는다.", touches: [], decides: [OQ2], kind: 중복, harm: 낮음, evidence: "docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief", fix: "#267 9 를 여기로 합치고 에픽 설계의 입력으로 쓴다", size: 큼, held_by: "skill 크기 E3–E5(인접)", 확신: 중간}
- {id: RC53, path: tools/suite/run-all.sh, anchor: "전체 실행 고리", line: 235, claim: "#405 — 그대로. 테스트를 하나씩 차례로 돌린다.", touches: [], decides: [OQ2], kind: 중복, harm: 낮음, evidence: "병렬 갈래 없음. 있는 것은 SUITE_ONLY_FAILED_FILE", fix: "#479 · #321 · #265 18 과 묶는다", size: 중간, held_by: "#405", 확신: 높음}
- {id: RC54, path: QG/agents/security-reviewer.md, anchor: "tools:", claim: "#430 — 그대로. agent 15개(QG 4 · SD 11) 모두 tools 를 좁혀 둔다. #506 이 relay-checker 를 지우면 14개다. 이 수는 이슈 글과 지금 맞다.", touches: [], decides: [OQ2], kind: 죽은것, harm: 중간, evidence: "CLAUDE.md 에 격리 지침 없음", fix: "사용자 결정(security-reviewer 웹 금지)을 다시 묻고 한 PR 로 한다", size: 중간, held_by: "#430", 확신: 높음}

# ---- #442 · #489
- {id: RC55, path: shared/settings/section6.py, anchor: "ambiguities", line: 200, claim: "#442 1 — 그대로. 펜스 안 「## 제목」 줄이 있으면 관대 · 엄격 종결이 갈려 §6 이 모호로 막힌다.", touches: [], decides: [], kind: 갈라짐, harm: 중간, evidence: "END_LOOSE_RE(펜스 무시) 와 END_STRICT_RE(펜스 밖만) 비교 217-226", fix: "위조 방지와 함께 설계한다(보안 경계)", size: 중간, held_by: "#442", 확신: 높음}
- {id: RC56, path: shared/settings/brief_body.py, anchor: "anchor_lines", line: 565, claim: "#442 2 = #489 — 그대로이고 두 이슈가 같은 문제다. 펜스 안 줄도 ANCHOR_LINE_RE 에 맞으면 앵커로 센다.", touches: [], decides: [OQ2, OQ3], kind: 중복, harm: 중간, evidence: "in_fence 는 HTML · 문자 참조 검사에만 쓰이고 앵커 판독(556-571)에는 쓰이지 않는다", fix: "#489 를 #442 로 합쳐 닫는다", size: 중간, held_by: "#442 · #489", 확신: 높음}
- {id: RC57, path: SD/scripts/interview_state.py, anchor: "_SAFE_REL", line: 32, claim: "#442 4 — 그대로. 경로에 + @ ( ~ 가 들면 이어 갈 후보에서 빠진다. stderr 로 알리지만 결과는 새로 시작이다.", touches: [], decides: [], kind: 갈라짐, harm: 중간, evidence: "resume_candidates 147-153 이 머리 확인보다 먼저 거른다", fix: "이름 검사를 머리 일치 뒤로 옮기고 REJECT 로 멈춘다", size: 작음, held_by: "#442", 확신: 높음}
- {id: RC58, path: SD/scripts/interview_state.py, anchor: "seed-audit-for-session", line: 295, claim: "#442 8 — 전제가 사라졌다. rc 1 겹침은 코드에 남았지만 이 하위 명령을 부르는 skill 이 없고 테스트만 부른다.", touches: [], decides: [OQ2], kind: 죽은것, harm: 낮음, evidence: "plugins 에서 이 이름은 스크립트 · test_interview_state.py · CHANGELOG 뿐", fix: "고치지 말고 #487 에서 명령째 걷는다", size: 작음, held_by: "#487", 확신: 높음}

# ---- #445 · #450 · #451 · #456 · #499
- {id: RC59, path: CLAUDE.md, anchor: "## 원칙", claim: "#445 — 진행 중. 지휘 맥락 경제 로드맵 E6(원칙 길)이 받았고 설계 PR #493 이 있다.", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "docs/superpowers/roadmaps 의 지휘 맥락 경제 E6", fix: "E6 머지로 닫는다", size: 중간, held_by: "지휘 맥락 경제 E6", 확신: 중간}
- {id: RC60, path: docs/superpowers/roadmaps, anchor: "Lookout 로드맵 2026-12-06 E1", claim: "#450 · #451 · #456 — 그대로. Lookout 후속 기능이고 시작 조건인 E1 이 아직 안 끝났다(#477 머지, #495 열림, 셋째 PR 남음).", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "prs/495.md", fix: "정비에서 뺀다", size: 큼, held_by: "Lookout 로드맵", 확신: 중간}
- {id: RC61, path: docs/superpowers/roadmaps, anchor: "지휘 맥락 경제 E5", claim: "#499 — 진행 중. E5 가 받는다(열린 PR #503 이 로드맵에 적는다).", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "prs/503.md", fix: "E5 머지로 닫는다", size: 중간, held_by: "지휘 맥락 경제 E5 · #503", 확신: 높음}

# ---- #457
- {id: RC62, path: shared/test-selection/run-test-selection.sh, anchor: "준비 명령의 임시 자리(#392)", line: 359, claim: "#457 1 — 그대로로 보인다. TMPDIR 을 준비 명령에만 바꾸고 러너의 uv run(:121)에는 주지 않는다. 잠금 파일이 실제로 남는지는 재지 못했다.", touches: [], decides: [], kind: 죽은것, harm: 낮음, evidence: "359-361 주석이 까닭(소켓 경로 길이)을 적는다", fix: "일부러 둔 것이므로 닫을지 정한다", size: 작음, held_by: "#457", 확신: 중간}
- {id: RC63, path: SD/references/conducting-step-3.md, anchor: "ledger cleanup-check", line: 14, claim: "#457 2 문서 셋 — 걸음 3 과 4 가 같은 정리를 다른 명령으로 말하고, 걸음 6 에 「지우는 worktree 안에 서 있지 않는다」 가 없다. 계획 문서 줄은 역사라 할 일이 아니다.", touches: [], decides: [], kind: 갈라짐, harm: 중간, evidence: "SD/references/conducting-step-4.md:7 · conducting-step-6.md:4", fix: "걸음 3 · 6 이 걸음 4 의 줄을 가리킨다", size: 한줄, held_by: "#457", 확신: 높음}
- {id: RC64, path: SD/scripts/conductor_ledger.py, anchor: "_note_outer_live_lock", line: 1079, claim: "#457 2 ledger 코드 다섯 — 그대로. 생존 확인 예외를 죽음으로 읽음(:1079-1082) · 잠금 푼 뒤 실패해도 되걸지 않음(:1109-1125) · traceback 없음(:1227) · 처분 대상에 준 --unlock 무시(:1268-1271) · finally 가 첫 원인을 가림(:1262-1263).", touches: [], decides: [], kind: 틀린정보, harm: 중간, evidence: "처음 것은 확인 못 한 것을 「죽음」 으로 넘겨 CLAUDE.md#원칙 과 어긋난다", fix: "첫째와 둘째를 먼저 고친다", size: 작음, held_by: "#457 (#507 이 같은 파일)", 확신: 높음}
- {id: RC65, path: SD/tests/test_conductor_ledger.py, anchor: "_listed", line: 634, claim: "#457 2 테스트 다섯 — 그대로. _listed 가 두 번 정의됨(:634, :805) · 경로 횟수를 셈(:675) · 태그와 원격 브랜치 시험 없음 · merge_check 의 free_bytes 시험 없음 · 에픽 정리가 작업 worktree 를 두는지 보는 시험 없음(EpicCleanup setUp :3732).", touches: [], decides: [], kind: 공허, harm: 낮음, evidence: "SD 에서 free_bytes 는 merge_check.py:213,227 뿐. 마지막 것은 클래스 앞부분만 읽었다", fix: "둘째 정의를 지우고 시험을 더한다", size: 작음, held_by: "#457", 확신: 중간}
- {id: RC66, path: SD/scripts/conductor_ledger.py, anchor: "cleanup", claim: "#457 3 — 확인 못 함. 실제 지휘에서 cleanup 이 도는 것을 본 기록을 찾지 못했다.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "issues/457.md 3절", fix: "지금 지휘 중인 세션에 한 번 묻고 닫는다", size: 한줄, held_by: "#457", 확신: 낮음}

# ---- #468 · #470 · #479
- {id: RC67, path: shared/settings/roadmap_model.py, anchor: "``` 토글", line: 239, claim: "#468 — 그대로이고 한 곳 늘었다. 펜스를 ``` 로 뒤집어 읽는 자리: roadmap_model.py:239,714,758 · conductor_ledger.py:328 · check_bundle_coverage.py:223 · lookout_epics.py:170(새로) · merge_prep.py:96,374,398,534 · seed_body.py:141 · workflow_superpowers.py:35,46 · check_invocation_surface.py:247.", touches: [], decides: [OQ2], kind: 중복, harm: 중간, evidence: "제대로 읽는 판독기도 셋으로 갈렸다 — section6.py _FenceScanner · docreview_state.py:377 FENCE_RE · team_files.py:315", fix: "판독기 하나를 shared 에 두고 모두 부른다", size: 중간, held_by: "#468", 확신: 높음}
- {id: RC68, path: CLAUDE.md, anchor: "판 올림", claim: "#470 — 그대로이고 지금도 일어난다. 열린 #504 · #506 · #507 이 모두 spec-distill 13.6.0 이고, #504 · #507 은 모두 quality-gates 19.12.0 이다.", touches: [], decides: [OQ2], kind: 갈라짐, harm: 높음, evidence: "prs/504.md · 506.md · 507.md. 같은 판으로 올린 줄은 충돌 없이 합쳐진다", fix: "정비 PR 을 여러 개 열기 전에 먼저 정한다", size: 중간, held_by: "#470", 확신: 높음}
- {id: RC69, path: SD/references/conducting-step-5.md, anchor: "머지 하나씩", line: 12, claim: "#479 — 그대로. 하나 머지할 때마다 남은 것을 다시 대조한다. 후보 4 는 #470 과 같다.", touches: [], decides: [OQ2], kind: 중복, harm: 낮음, evidence: "issues/405.md · 470.md · 321.md", fix: "#405 · #470 · #321 과 묶어 설계한다", size: 중간, held_by: "#479", 확신: 높음}

# ---- #480 (14 + 끝 절 2)
- {id: RC70, path: SD/skills/context-build/references/finishing.md, anchor: "커밋 입력 부재", line: 581, claim: "#480 1 · 2 · 3 — 그대로. 파일이 없을 때도 「자리표를 채워」 라 하고(:581, :589), 나눈 일 칸에는 다시 돈다는 말이 없고(:605), 커밋 없음 줄이 한 줄 안에서 부딪친다(:612, :677).", touches: [], decides: [], kind: 틀린정보, harm: 중간, evidence: "같은 파일 :622 펜스는 파일이 없을 때도 같은 줄을 낸다", fix: "이슈의 제안 문장대로 고친다", size: 작음, held_by: "#480", 확신: 높음}
- {id: RC71, path: SD/skills/context-build/references/worktree-entry.md, anchor: "새 워크트리는 origin 기준", line: 98, claim: "#480 4 — 그대로. worktree.baseRef=head 설정이면 틀린 근거다. 5 는 고쳐진 것으로 보인다(:100).", touches: [], decides: [], kind: 틀린정보, harm: 낮음, evidence: "issues/480.md 4 · 5", fix: "「커밋하지 않은 파일이 없다」 로 바꾼다", size: 한줄, held_by: "#480", 확신: 중간}
- {id: RC72, path: SD/skills/intent-sync/SKILL.md, anchor: "git rev-parse --show-toplevel 2>/dev/null", line: 334, claim: "#480 6 · 7 — 그대로. git 이 거부한 것까지 「git 저장소가 아니다」 · 「detached HEAD」 로 알린다(finishing.md:630, worktree-entry.md:27, intent-sync:338 도).", touches: [], decides: [], kind: 틀린정보, harm: 중간, evidence: "CLAUDE.md#원칙 「확인하지 못한 것은 확인하지 못했다고」", fix: "2>/dev/null 을 뗀다", size: 작음, held_by: "#480", 확신: 높음}
- {id: RC73, path: docs/superpowers/specs/2026-12-15-branch-safe-handoff-design.md, anchor: "바뀌는 동작 E", line: 237, claim: "#480 8 · 9 — 할 일 아님 후보. 끝난 일의 설계 · 계획 문서다.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "COMMON.md 「세지 않는 것」", fix: "닫는다", size: 한줄, held_by: "없음", 확신: 중간}
- {id: RC74, path: SD/tests/test_context_worktree_entry.sh, anchor: "양성 짝", line: 131, claim: "#480 11 · 13 · 14 — 그대로. 로컬 커밋 수 펜스를 실행하는 시험이 없고, 앞 루프 설정에 기대고(:131-133), 머리 주석(:2-3)에 잠그는 것이 다 적혀 있지 않다.", touches: [], decides: [], kind: 공허, harm: 낮음, evidence: "같은 파일에 그 펜스 실행 없음", fix: "시험 하나와 주석 두 줄", size: 작음, held_by: "#480", 확신: 높음}
- {id: RC75, path: SD/tests/test_finish_commit_roadmap.sh, anchor: "기록만 바뀐 경우", line: 316, claim: "#480 10 · 12 · 끝 절 — 10 은 기록만 바뀐 경우가 생겨 일부 고쳐짐(seed 경우는 확인 못 함). 12 는 까닭 주석이 있어 풀린 것으로 보인다. 템플릿 문구는 사라졌고 9차 테스트 빈틈은 확인 못 함.", touches: [], decides: [], kind: 공허, harm: 낮음, evidence: "SD/tests/test_end_gates.sh:94-97 · SD/templates 에 «<이유>» 문구 없음", fix: "10 의 seed 경우만 남긴다(#487 로 seed 를 걷으면 그것도 사라진다)", size: 작음, held_by: "#480", 확신: 중간}

# ---- #487
- {id: RC76, path: SD/scripts/seed_body.py, anchor: "seed 읽기 모듈", claim: "#487 걷을 것 — 그대로. seed_body.py · seed_provenance.py · seed_review_log.py · seed-input.md · interview-seed-audit-template.md 와 테스트가 모두 있다. 의도 맞추기는 더는 seed 를 만들지 않는다.", touches: [], decides: [OQ2], kind: 죽은것, harm: 중간, evidence: "모두 죽은 것은 아니다 — build_brief_bundle.py:53 · record_source.py 가 seed_review_log 를 쓴다. interview_state.py 의 seed 갈래(226-239)도 살아 있다", fix: "옛 seed 파일을 쓰는 곳이 남았는지 확인하고, 함께 쓰는 함수를 옮긴 뒤 걷는다", size: 큼, held_by: "#487", 확신: 높음}
- {id: RC77, path: shared/docreview/references/reviewing-document.md, anchor: "형제 `intent-sync` 도 `-eq 3` 이다", line: 23, claim: "#487 낡은 글 — 넷은 그대로: 이 줄 · seed_review_log.py:2 머리말 · test_reviewing_spec_residue.sh:10 이 없는 test_seed_gate_wiring.sh 를 가리킴 · QG/tests/test_codex_gate_observation.sh:272 의 intent-sync 갈래.", touches: [], decides: [OQ2], kind: 틀린정보, harm: 중간, evidence: "test_seed_gate_wiring.sh 파일 없음 · 의도 맞추기는 codex 리뷰를 돌지 않는다", fix: "네 자리를 한 번에 지운다(#487 을 기다릴 까닭이 없다)", size: 작음, held_by: "#487", 확신: 높음}
- {id: RC78, path: SD/scripts/build_brief_bundle.py, anchor: "지운 seed 번들 조립기", line: 14, claim: "#487 낡은 글 나머지 셋 — build_brief_bundle.py 의 「형제」 주석은 고쳐짐. 옛 type 이름(interview-state) 픽스처는 많이 남아 있으나 일부러 옛 꼴을 재는 것과 가르지 못했다. seed 칸과 기록 칸이 함께 있을 때의 대조는 확인 못 함.", touches: [], decides: [], kind: 갈라짐, harm: 낮음, evidence: "SD/tests 에서 type: interview-state 찾기", fix: "#487 때 함께 본다", size: 작음, held_by: "#487", 확신: 낮음}
- {id: RC79, path: SD/skills/intent-sync/SKILL.md, anchor: "옛 이름 대응 목록", line: 84, claim: "#487 과 같은 뿌리(이슈에 없음) — 본문이 없는 절과 옛 이름(## 확산 · ## 상태 · audit · seed)을 말하고 대응 목록으로 푼다(:96-103, :173-179, :277). worktree-entry.md:36-38,45 는 더는 만들지 않는 audit 「## 5. degrade」 를 읽는다.", touches: [], decides: [OQ2], kind: 틀린정보, harm: 높음, evidence: "SD/skills/intent-sync/SKILL.md 84-92 가 옛 이름을 새 자리로 옮겨 읽으라고 한다", fix: "본문을 새 이름으로 고치고 대응 목록을 지운다", size: 중간, held_by: "없음(#488 이 한 줄만)", 확신: 중간}

# ---- #488 (약 50항목 — 대표만 대조)
- {id: RC80, path: SD/skills/intent-sync/SKILL.md, anchor: "## 확정 — proceed 게이트", line: 175, claim: "#488 셋째 실행 — 그대로. 없는 절을 가리킨다. RC79 의 한 조각이다.", touches: [], decides: [], kind: 틀린정보, harm: 중간, evidence: "같은 파일에 그 절 없음 · :89 가 대응으로 푼다", fix: "「걸음 5 의 handoff 직전 커밋」 으로 바꾼다", size: 한줄, held_by: "#488", 확신: 높음}
- {id: RC81, path: SD/scripts/record_source.py, anchor: "main", line: 307, claim: "#488 스크립트 — 셋은 그대로: argparse 오류가 [record_source] 꼴이 아님(:312-315) · 상태 파일 경로 식이 team_write.py:223,259 두 곳 · framing_notice 머리말 「표지는 그대로 적되」(team_write.py:266). with_note 는 S1 이 없을 때 거절을 낸다. 나머지는 확인 못 함.", touches: [], decides: [], kind: 중복, harm: 낮음, evidence: "record_source.py#with_note 202-203", fix: "다음에 그 파일을 고칠 때 함께 한다", size: 작음, held_by: "#488", 확신: 중간}
- {id: RC82, path: SD/scripts/interview_state.py, anchor: "nongit_record_reason", line: 81, claim: "#488 git 실패 사유 — 그대로. worktree_root 의 답만 믿어, git 이 답하지 못한 때도 「다른 작업 트리」 · 「git 이 아닌 폴더」 라고 단정할 수 있다.", touches: [], decides: [], kind: 틀린정보, harm: 중간, evidence: "foreign_tree_reason 99-115 에 git 실패 갈래 없음(worktree_root 의 실패 처리는 이슈 글에 기댐)", fix: "「작업 트리를 확인하지 못했다」 를 따로 낸다(#480 6 · 7 과 같은 뿌리)", size: 작음, held_by: "#488", 확신: 중간}
- {id: RC83, path: SD/tests/test_state_dir_writes.sh, anchor: "sha_of", line: 20, claim: "#488 테스트 — 확인한 넷은 그대로: 안 쓰는 sha_of 와 guards 선언 없음 · test_ask_material_wiring.sh:52,116 의 「(양의 짝)」 라벨 · test_intent_sync_blocks.sh:2 guards 에 record_source.py 없음 · 같은 파일에 커밋 실패(pre-commit) 시험 없음.", touches: [], decides: [OQ1], kind: 죽은것, harm: 낮음, evidence: "sha_of 는 정의 한 줄뿐", fix: "한 줄짜리만 고르고 나머지는 닫는다", size: 작음, held_by: "#488", 확신: 높음}
- {id: RC84, path: docs/removed-tests.md, anchor: "2026-12-12 줄", line: 359, claim: "#488 기록 순서 — 그대로. 12-12 줄(359-374)이 12-10 줄(375-411)보다 앞에 있다.", touches: [], decides: [OQ3], kind: 갈라짐, harm: 낮음, evidence: "docs/removed-tests.md 359-413", fix: "병합 순이 규칙이라고 한 줄 적거나 닫는다", size: 한줄, held_by: "#488", 확신: 높음}
- {id: RC85, path: SD/references/docreview-profiles/brief.md, anchor: "그 글의 집은 framing 기록 파일이다", line: 105, claim: "#488 글 — 넷은 그대로: 이 줄이 기록 첫 칸에 안 맞음 · 두 프로필에 「뒤 라운드의 답이 이긴다」 없음 · record-input.md:22 끝 말 · :30 「작업 트리 안에서」. README 의 「판을 대조해 멈춘다」 는 사라져 고쳐짐.", touches: [], decides: [], kind: 틀린정보, harm: 중간, evidence: "같은 파일 :101 은 첫 칸이 의도 맞추기 기록일 수 있다고 한다 · SD/README.md:441", fix: "프로필 두 문장을 고친다", size: 작음, held_by: "#488", 확신: 높음}
- {id: RC86, path: SD/skills/context-build/references/worktree-entry.md, anchor: "언제", line: 9, claim: "#488 main 합친 뒤 리뷰 — 「언제」 표의 겹친 두 행은 그대로(:9-12). 같은 절의 나머지와 경로 절 넷 · 품질 게이트 테스트 제안은 개별 대조 못 함.", touches: [], decides: [OQ3], kind: 중복, harm: 낮음, evidence: "issues/488.md 의 미룬 이유가 「동작은 옳다」", fix: "남길 것 몇 개만 추려 다시 적고 닫는다", size: 작음, held_by: "#488", 확신: 낮음}

# ---- #490 · #492
- {id: RC87, path: SD/tests/test_request_framing_entry.sh, anchor: "grep -cE '^[1-5]\\. '", line: 77, claim: "#490 — 그대로. 절차는 여섯 걸음인데 다섯까지만 세어, 여섯째가 지워지거나 바뀌어도 통과한다.", touches: [], decides: [], kind: 공허, harm: 낮음, evidence: "SD/skills/intent-sync/SKILL.md 171-176", fix: "[1-6] 과 6 으로 바꾼다", size: 한줄, held_by: "#490", 확신: 높음}
- {id: RC88, path: SD/references/conducting.md, anchor: "받음 확인 목록", line: 18, claim: "#492 글 넷 — 셋은 그대로(「끝났다」 :21 · 「보고」 :24 · 「받는 쪽」 :25). 낱말 맞춤은 「리더」 로 고쳐짐(#496).", touches: [], decides: [], kind: 갈라짐, harm: 중간, evidence: "같은 파일 18-25", fix: "세 칸을 한 번에 고친다. #506 · #507 이 같은 파일을 고치니 그 뒤에 한다", size: 작음, held_by: "#492", 확신: 높음}
- {id: RC89, path: docs/superpowers/specs/2026-12-19-session-notice-delivery-design.md, anchor: "## Constraints", claim: "#492 실측 둘은 확인 못 함(재 본 기록 없음). 설계문서 보강 셋은 끝난 일의 문서라 할 일이 아닌 후보다.", touches: [], decides: [OQ3], kind: 죽은것, harm: 낮음, evidence: "COMMON.md 「세지 않는 것」", fix: "보강 셋은 닫고 실측 둘만 남긴다", size: 한줄, held_by: "#492", 확신: 중간}
unanswered: "실측이 필요한 항목(#265 10 · 11, #377 손 확인 셋 · unclaimed · 흔들린 테스트, #457 1 · 3, #492 실측 둘)은 레포만으로 답하지 못한다. #488 의 약 50항목은 대표만 대조했다."
```

## 못 본 것
- 테스트를 돌리지 않았다. 「고쳐짐」 은 코드가 있다는 뜻이고 통과를 확인한 것이 아니다.
- #265 16 · 20, #266 11 · 23: 단언별로 대조하지 못했거나 이슈 글이 대상을 특정하지 않는다.
- #377: R9 미룸 다섯 가운데 넷과 scope-empty 이름 문제.
- #480: 10 의 seed 경우와 9차 테스트 빈틈. #457: PR #443 본문의 다른 미룬 제안 넷.
- #450 · #451 · #456 은 시작 조건만 보고 세부 항목은 코드와 견주지 않았다.
- 고친 PR 번호 가운데 「추정」 이라 적은 것(#443)은 커밋으로 확인하지 못했다.

## 이 구역 한눈에
- 지금 통째로 닫을 수 있는 이슈는 #489 하나다(#442 2 와 같은 문제). #265 · #266 · #267 은 절반 넘게 끝났거나 대상이 사라져, 남은 줄만 새로 적고 닫는 편이 낫다.
- 정비와 같은 뿌리는 넷이다: 없는 원칙 번호 인용(#266 24), 걷다 만 seed 와 옛 절 이름(#487 · #488 · #442 8), 펜스 판독기 중복(#468 · #442 · #489), 실패를 다른 사실로 알리는 줄(#480 6 · 7 · #457 · #488).
- 순서: 판 올림 충돌(#470)이 열린 PR 셋에서 이미 일어나고 있어 정비 PR 을 나누기 전에 정해야 한다. 지휘 문서 항목은 #506 · #507 머지 뒤에 한다.

| 이슈 | 남은 항목 | 닫아도 되는가 | 이 정비와 같은 뿌리인가 |
|---|---|---|---|
| #265 | 11 (+확인 못 함 4) | 추려서 다시 적고 닫기. #506 이 머지되면 2 · 7 이 빠진다 | 일부(3 · 6 · 9) |
| #266 | 6 (+특정 불가 2) | 추려서 다시 적고 닫기 | 예 — 24 번(원칙 번호) |
| #267 | 8 (+전제가 거의 사라진 2) | 추려서 다시 적고 닫기. 16 은 먼저 묻기 | 일부(1 · 12) |
| #277 | 2 | 아니오 | 아니오(기능) |
| #321 | 1 | #405 · #479 와 합칠 수 있음 | 아니오 |
| #361 | 2 | 아니오 — 첫째는 말투 E11 | 아니오 |
| #377 | 10 (+확인 못 함 10) | 추려서 다시 적고 닫기 | 일부(잠금 알림 · 로케일) |
| #400 | 1 (물음) | 에픽 설계 입력으로 넘기면 닫기 가능 | 인접 |
| #405 | 1 | 아니오 — #479 와 묶음 | 아니오 |
| #430 | 1 | 아니오 — 사용자 결정 필요 | 예(옛 지침의 흔적) |
| #442 | 3 (8 은 #487 로) | 아니오 | 일부(8 · 펜스) |
| #445 | 1 | E6 머지로 닫힘 | 아니오 |
| #450 | 전부 | 아니오 — Lookout E1 대기 | 아니오 |
| #451 | 전부 | 아니오 — Lookout E1 대기 | 아니오 |
| #456 | 전부 | 아니오 — Lookout E1 대기 | 아니오 |
| #457 | 12 (+확인 못 함 2) | 아니오 | 일부(걸음 3 · 4 · 6 문장) |
| #468 | 1 (자리 8파일) | 아니오 | 예(중복) |
| #470 | 1 | 아니오 — 먼저 정할 것 | 예(진행 순서) |
| #479 | 1 | 아니오 — #405 · #470 · #321 과 묶음 | 아니오 |
| #480 | 9 (+일부 · 확인 못 함 2) | 아니오. 5 · 8 · 9 · 12 는 뺄 수 있음 | 예(틀린 문장 · 사유) |
| #487 | 5 (+확인 못 함 2) | 아니오 | 예 — 가장 큰 덩어리 |
| #488 | 확인한 것 14 (나머지 대조 못 함) | 추려서 다시 적고 닫기 | 예 |
| #489 | 0 (#442 2 와 같음) | 예 — #442 로 합치기 | 예(펜스) |
| #490 | 1 (한 줄) | 고치고 닫기 | 예(공허) |
| #492 | 3 (+실측 2) | 아니오. 설계문서 셋은 뺄 수 있음 | 일부 |
| #499 | 1 | E5 머지로 닫힘 | 아니오 |
~~~~

### 조사 32 — repo-researcher · R1 · 묶음 1
~~~~
이 컴퓨터의 Claude 메모리를 조사한 보고다. 이 레포가 공개라서 원문을 싣지 않는다 — 원문은 이 컴퓨터의 `.claude/survey-2026-12-23/out/32.md`(git 이 무시하는 자리)에만 있다. 주장 31개. 개인 내용을 뺀 요약: 모델 고르기 메모리 넷이 레포 정본과 반대로 말하고, 이미 고쳐진 함정의 우회를 시키는 줄 · 없는 파일을 가리키는 색인 줄 · 겹치는 메모리가 있다.
~~~~

### 조사 33 — repo-researcher · R1 · 묶음 1
~~~~
이 컴퓨터의 Claude 메모리를 조사한 보고다. 이 레포가 공개라서 원문을 싣지 않는다 — 원문은 이 컴퓨터의 `.claude/survey-2026-12-23/out/33.md`(git 이 무시하는 자리)에만 있다. 주장 30개. 개인 내용을 뺀 요약: 모델 고르기 메모리 넷이 레포 정본과 반대로 말하고, 이미 고쳐진 함정의 우회를 시키는 줄 · 없는 파일을 가리키는 색인 줄 · 겹치는 메모리가 있다.
~~~~

### 조사 34 — repo-researcher · R1 · 묶음 2
~~~~
조사 범위: `deferral-1.tsv` 의 설계문서 15개, `## 미룸` 행 277개를 모두 읽었다. 읽기와 검색만 했고 파일은 바꾸지 않았다.

표의 첫 칸 숫자는 그 설계문서의 줄 번호다. 근거에 커밋이 있으면 그 표가 스스로 「끝냄」 이라 적은 것이고, git 으로 대조하지는 못했다. 코드를 직접 읽은 자리는 경로를 적었다.

## 1. 표

### D1 `2026-10-15-numbered-handoff-coverage-design.md` (2행)
| 줄 | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 354 | 지휘 절차 갱신(--bundle · --plan · --impl) | 끝남 | #223 · #226 |
| 355 | epic-handoff.md 읽기를 지휘자 skill 로 | 끝남 | #226, `references/conducting-step-3.md` |

### D2 `2026-10-17-epic-conductor-design.md` (36행)
| 줄 | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 514 | qg 범위 입력 · 문서 경로 · 여러 설계문서 | 끝남 | #234 |
| 515 | 테스트 스크립트 셋을 shared 로 | 끝남 | #225 |
| 516 | 흐름 · 산출물 칸, 다음 세션 줄 | 끝남 | #235 · #237 |
| 517 | 레포 전용 값 · gh · superpowers 강등 | 끝남 | #249 · #251 |
| 518 | 지출 조항 · Law 1 중간 단계 | 끝남 | #255 · #256 |
| 519 | 사용자 원칙을 CLAUDE.md · 철학 문서로 | 끝남(뒤에 걷힘) | #229, 철학 문서는 #390 이 삭제 |
| 520–525 | 기본 브랜치 모름 · PR 번호 보이기 · 버전 확인 · 단계마다 새 agent · brainstorming 판단 · worktree 떠나기 | 끝남 | #226 |
| 526 · 527 | 엔진 억제 장치 · 게이트 쉬운 말 | 끝남 | #231 · #234 |
| 528–534 | R5 범위 재분해 · 재분해 이력 · 실행 방식 · AC15 · 승인 줄 꼴 · 넘김 줄 · `--impl` 받는 곳 | 끝남 | #224 · #226 |
| 535 | 계획 agent 중복 락 · relay 이름 틀 | 맡은 곳 있음(남음) | #265, `test_conducting_loop.sh:240-247` |
| 536 | worktree 지우기 전 ignored 파일 보이기 | 맡은 곳 있음(남음) | #265, `conductor_ledger.py#dirty_lines` |
| 537 | squash 머지의 조상 판정 | 맡은 곳 있음(남음) | #265, `conductor_ledger.py:2298` |
| 538 | 손으로 쓴 승인 줄 축약 | 맡은 곳 있음(남음) | #265, `roadmap_model.py#APPROVAL_YES` |
| 539 | merge_check 기계 상태 | 끝남 | #260 |
| 540 | run-all 증인 | 맡은 곳 있음(남음) | #265, `tools/suite/run-all.sh` |
| 541 | ① 걸음 6 의 옮김 대조 줄 | 맡은 곳 있음(남음) | #265 · 열린 #506 |
| 541 | ② 「비었으면」 문구 | 끝남 | #448 |
| 541 | ③ `drop --where 글=` 이 다른 에픽 행까지 지움 | 맡은 곳 있음(남음) | #265, `conductor_ledger.py#c_drop` |
| 541 | ④ 하위 agent 가 메인 `.claude` 를 읽는지 | 확인 못 함(미측정) | #265 |
| 542 | 알림 도구 문면 / 본체에 있는지 실측 | 문면 끝남 / 실측 확인 못 함 | `conducting.md:50` / #265 |
| 543–546 | 리뷰 게이트 용어 · worktree 격리 · stacked PR · 과제 이음매 | 끝남 | #227 |
| 547 · 549 | 넘김 줄 원칙 5 · 상한 문장 음의 락 | 끝남 | #233 |
| 548 | 인터뷰 끝 brainstorming 줄 알림 | 끝남 | #235 · #237 |

### D3 `2026-10-17-shared-review-engine-devices-design.md` (34행)
| 줄 | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 416 | README · CHANGELOG 낡은 개념 | 끝남 | #229 |
| 417 | 링크 공유 · 경로 이식 | 끝남 | #249 |
| 418 | persona 편집 문면 | 끝남 | #255 |
| 419 | copy_of_contract 오탐 | 끝남 | 9be978f5 |
| 420 · 421 | P1b/P2 순서 락 · 같은 이름 블록 락 | 끝남 | 7a77eb4c · a1b3b45d |
| 422 | 라우터 합침 빈틈 넷 | 끝남 | bb5571fd · 8a10e4a7 · 6b507700 |
| 423 | 호출 표면 락 | 끝남 | 9c3372e4 |
| 424 · 425 · 426 | setup-qg critique 안내 · artifact-critique 문면 · CHANGELOG | 끝남 | 7a77eb4c · 807f177c · 5d1796b0 |
| 427 · 428 | 공유본 넷 링크 · qg 새 진입 이름 | 끝남 | #226 · #234 |
| 429 · 431 · 432 | 엔진 밖 원장 쓰기 · quote 출처 · seed audit 제목 | 끝남(한계 공시) | 45ebad11 |
| 430 | begin-round 스냅숏 | 끝남 | d8d3be44 |
| 433 | 보안 제안 넷 | 끝남 | 9a95c253 등 |
| 434–437 | 보호 울타리 · 표 행 손 고침 · 닫힌 뒤 결정 줄 · log-decision 표지 | 끝남 | caca02f4 · 80bb435a · 8d7f9176 · 4cb02179 |
| 438 · 439 | critic 비움 링크 · `set -C` 시험 | 끝남 | dc8ed7f7 |
| 440–442 | project-init S4 셋 | 끝남 | 00507112 |
| 443 | plugin-audit kill switch 정규식 | 끝남(대상도 소멸) | 0318c135, #403 |
| 444 | docreview 결함 셋(finalize 두 번 · 복수 앵커 · `§`) | 끝남(코드 확인) | `docreview_route.py#cmd_finalize` · `#_anchor_count` · `#_engine_slug` |
| 445 · 446 | 대안 비교 축 · 철학 P3 문장 | 끝남(철학 문서는 소멸) | 6140a579, #390 |
| 447 | finding_id 충돌 | 끝남(코드 확인) | `synthesize_findings.py#finding_id` |
| 448 · 449 | qg 판정 상태 위치 · e2e 시나리오 상한 | 끝남 | 31a18dcc · 90449ca0 |

### D4–D8
| 문서 · 줄 | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| D4 `2026-10-19-interview-open-research` 395 · 396 | 첫 dispatch 문구 · 묶음 표지 꼴 | 끝남 | 227943db |
| D4 397 · 398 | 조사 에픽 종류 · `«»` 판독 | 끝남 | 28c05063 · 9a4d4234 |
| D4 399 · 400 | critic 비움 · 기본 브랜치 맞추기 | 끝남 | dc8ed7f7 · 8b558ce0 · 533cb2ba |
| D4 401–403 | check_brief 대조 · 번들 링크 쓰기 · V1 줄 자리 | 끝남 | #247 |
| D5 `2026-10-19-principles-docs-cleanup` 237 | R9 행 | 끝남 | #255 · #256 |
| D5 238 · 239 | R8 행 · R5 후속 행 | 끝남 | #251 · #227 |
| D5 240 · 241 | R2a 행 · 철학 P3 문장 | 끝남 | #231/#234 · #242(문서는 #390 이 삭제) |
| D5 242 · 243 | R10 행 · finishing.md 행 | 끝남 | #235 · #237 |
| D5 244 | epic-handoff 원칙 5 | 끝남 | #233 |
| D6 `2026-10-20-dependency-portability` 453 | 의존 · degrade 문장 | 끝남 | #255 |
| D6 454 | qg 판정 상태 · 중첩 레포 | 끝남 | #243 |
| D6 455 | AC29 픽스처 | 끝남 | #251 |
| D6 456–458 | strict_frontmatter · pathspec 글자 · 같은 키 둘 | 끝남 | #254 |
| D6 459 | superpowers 판 확인 | 끝남(뒤에 걷힘) | #254 → #316 · #453 |
| D6 460–465 | 작은 동작 빈틈 · 문구와 테스트 빈틈 · 읽기 전용 락 여덟 · 옛 브랜치 나이 · 한계 공시 문면 · put_snap 서브셸 | 끝남 | #254 |
| D7 `2026-10-20-review-engine-leftovers` 448 · 452 | 엔진 밖 원장 쓰기 둘 | 끝남(한계 공시) | #252 |
| D7 449 | extra-approval 옛 꼴 | 끝남 | 68a41ab5 |
| D7 450 · 451 | 원장 열기 cwd · `create --approval` 셸 샘 | 끝남 | #247 |
| D7 453 | 제목 바꿈 정체 추적 | 필요 없어짐 | 그 행 「R8 받지 않음」 |
| D8 `2026-10-21-interview-gate-leftovers` 405 · 406 | Write 도구의 링크 따라가기 · 다시 심는 링크 | 끝남(한계 공시) | #252 |

### D9 `2026-10-23-r8-device-leftovers-design.md` (9행)
| 줄 | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 597 · 598 | README Law 3/P23 줄 · pr-record 명령 | 끝남 | #254 |
| 599 | `ledger roadmaps` 줄 꼴 | 끝남 | 6e1cabef |
| 600 | 머지 판정 문장을 규칙 문서에 | 필요 없어짐 | 철학 P5 에 실렸으나 #390 이 문서를 삭제. 지금은 지휘 지시서에 있다 |
| 601 | 옛 PR 번호 기록 | 끝남 | #257 |
| 602 | test_coverage_scope 예약 | 끝남 | 5e0f1490 |
| 603 | 어긋난 Files to Modify 문장 | 필요 없어짐 | 지난 설계의 글 |
| 604 | `pr-refresh --reset` | 끝남 | 601행에 기록 |
| 605 | 작은 보강 묶음 | 맡은 곳 있음 | #265. `__dict__` 우회 · 「짧게 읽음」 은 남음, gc.auto 끝남, 나머지 확인 못 함 |

### D10 `2026-10-23-rules-docs-cleanup-design.md` (11행)
| 줄 | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 664–666 | qg 의존 행 · R9 예약 · 훅 문장 | 끝남 | c4f419e4 · 901e69c2 · 7fb52f94 |
| 667 | 호출 표면 락 RED | 끝남 | #262 |
| 668 · 669 | redecompose 문구 · 테스트 이름 둘 | 끝남 | 4f40ef05 · 5e98eedc |
| 670 | 락 강화 후보(계획 1) | 대부분 끝남 | #266 → #395 · #433. 대상 소멸 #390, 한 항목(7)은 확인 못 함 |
| 671 | 문면 후속(계획 1) | 맡은 곳 있음 | #266-10 · 12 남음, 9 대체로 풀림, 13 소멸, 11 확인 못 함 |
| 672 | `check_deps measure` 문구 | 필요 없어짐 | #453(measure 없음) |
| 673 | 락 강화 후보(계획 2) | 맡은 곳 있음 | #266-20 만 남음(`test_cost_disclosure.sh:13-14`) |
| 674 | 문면 후속(계획 2) | 맡은 곳 있음 | #266-24 남음, 21 · 22 는 #403 으로 소멸, 23 확인 못 함 |

### D11 `2026-10-25-epic-parallel-recommend-design.md` (7행)
받는 곳 「spec-distill 후속 수리 PR」 은 번호가 없다. 이 이름을 받는 이슈 · 로드맵을 찾지 못했다.
| 줄 | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 270 | 설계 먼저 커밋 + squash 에픽이 intents.md 에서 빠짐 | 떠 있음 | `review_intents.py#_by_docs` |
| 271 | origin 소유자 모름 + 캐시 없음 + 브랜치 삭제 → 「준비」 | 떠 있음 | `roadmap_status.py:1048` · `#merged_by_git` |
| 272 | `show --tasks` 가 설정 경고를 안 보임 | 떠 있음 | `control_plane.py#tasks_output` |
| 273 | 기준 커밋 찾기가 이름 바꿈을 안 따라감 | 떠 있음 | `review_intents.py#_base` |
| 274 | 「끝남」 에픽이 「열림」 으로 표시 | 떠 있음 | `review_intents.py#_section` |
| 275 | 구절 단위 락 | 필요 없어짐 | #435 · `docs/testing.md` |
| 276 | D2.6 질문 수 등 | 필요 없어짐 | 모델 판단에 맡긴 자리 |

### D12 `2026-10-28-askquestion-recommendation-design.md` (13행)
| 줄 | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 226 · 227 | 과의존 측정 · 즉석 질문 꼬리 | 필요 없어짐 | #391 이 규칙과 락을 걷음 |
| 228 | relay-checker 5번 | 필요 없어짐 | #391. agent 자체는 열린 #506 이 지움 |
| 229–237 | ignored md 세기 · 언급 행 · 원칙 4 문장 · 마크다운 꼴 · qg SUGGESTION 9 · 합계 · 한 호출 여러 질문 · label 판정 · fixture | 필요 없어짐 | `test_ask_recommendation.sh` 없음(#391) |
| 238 | 손 확인 | 필요 없어짐 | #391 |

### D13 `2026-11-14-qg-intent-critic-design.md` (17행)
| 줄 | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 394 | 고치기 반복 걷기 | 끝남 | #326 |
| 395–404 | 지휘자 자동 호출 · 「잘못 골랐다」 행선 둘 · 안 묻은 질문 · 답 자리 · 손 확인 · HEAD 원문 · 거른 질문 · per_adapter · 두 커밋 테스트 | 필요 없어짐 | #372 가 단계를 삭제 |
| 405 | 게시 펜스 `grep -qx` | 끝남 | `quality-pipeline/SKILL.md:1528-1551` |
| 406 | e2e-record 덧붙음 | 끝남 | #326, SKILL.md:83 |
| 407–409 | review-mode · 돌려주는 꼴 · 답 입력 갈래 | 필요 없어짐 | #372 |
| 410 | 「two places only」 · I1 · 「게시된 판정」 | 끝남 | SKILL.md:51-54 |

### D14 `2026-11-14-qg-wide-walk-design.md` (25행)
| 줄 | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 394–396 | 로드맵 리뷰 질문 · 조언자 부르기 · 다른 팀 INTENT.md | 필요 없어짐 | #372 |
| 397 | qg 본문 · README 겹침 | 끝남 | 순서대로 머지 |
| 398–403 | 인터뷰 문서 표시 · 손 확인 · 첫 문장 · 자기 로드맵 줄 · 추적 파일 문장 · 상한 | 필요 없어짐 | #372 |
| 404 | P0 `project_dir` 문장 | 끝남 | SKILL.md:58-59 |
| 405 · 410 · 418 | README · 스위치 문장 | 필요 없어짐 | README 에 intent-critic 0건, `switches.md:19` 「은퇴」 |
| 406 · 407 · 409 · 411–416 | 다른 팀 읽기 · 입력 공시 · 트리 소실 · 테스트 틈 · YAML 머리 · 꺼짐 행 · D24 · `--origin` · 돌려주는 꼴 | 필요 없어짐 | #372 · #377 |
| 408 | 칸 표지 흉내 | 끝남 | #346(칸을 경로로) |
| 417 | 전역 스위치 | 끝남 | #347 |

### D15 `2026-11-14-team-file-contract-design.md` (85행)
| 줄 | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 654 | 새 형식 기본 켜기 / 글 틀 · 마지막 보고 | 맡은 곳 있음 / 끝남 | E5 / #312 · #322 |
| 655 · 657 | 단계 이름과 관문 · 원자료 대응표 먼저 | 끝남 | #305 · #312 |
| 656 | 일꾼이 규칙 파일을 못 고치게 | 받을 때 거절은 끝남, 띄울 때 막기는 필요 없어짐 | #370 `job_guard.py` |
| 658 · 689 · 701 | 에픽 세션 · 모델 지침 · 실행기 모으기 | 끝남 | #322 · #411 |
| 659 | 팀 안 세션 메시지 | 끝남 | #306 → #360 이 편지 걷음, 세션 길 #322 · #485 |
| 660 · 662 · 706 · 713 · 718 | 상태 브랜치 · STATUS/inbox · 규칙 커밋 칸 · R3 넘김 · 낡음 판정 | 끝남 | #306 · #314 |
| 680 · 690 · 692 · 719 | 현황 잔여 · 단순 작업 PR 단계 · Ruling 변환기 · 낡음 건너뜀 | 끝남(설계 기록 기준, 코드 개별 확인 안 함) | #306 · #314 |
| 661 · 673 · 687 · 688 | 로드맵 밖 과제의 알림 · 술어 둘 · 현황 끝 줄 | 맡은 곳 있음 | E5 |
| 663 · 714 · 717 | mod 화면 · R4 넘김 · 메일 알림 | 필요 없어짐 | 사용자 2026-11-20 「R4는 일단 빼자」 |
| 664 | `original` 먼저 부르는 순서 / 승인 화면에 원문 보이기 | 끝남 / 확인 못 함 | #323 / — |
| 665 · 666 · 671 | 끝맺음 커밋 범위 · 재분해 종료 코드 4 · 과제 브랜치 INTENT 읽기 | 맡은 곳 있음 | E5 |
| 667 | 지휘자 → 리더 낱말 | 끝남 | #496 |
| 668 | `create` 순서 | 끝남(켤 자리는 E5) | #323 |
| 669 · 677 · 678 · 681 · 682 · 696 | 대체 대조 · 절대 경로 · 계획 2 잔여 · 얕은 클론 · 통합 리뷰 넷 · framing audit | 끝남 | #290 · #298 |
| 670 | 계획 1 잔여와 정본 글 | 끝남(한 자리 남음) | `team-files.md:807`, RC13 |
| 672 · 675 · 676 | 출처 audit 경로 · paths 겹침 · ledger 둘 | 끝남 | #370 |
| 679 | 계획 2 잔여 R2 몫 | 대부분 끝남(하위 항목 전부를 보지는 않음) | #370 |
| 674 · 686 · 703 | spec-review 글 · 넘김 줄 AC 보고 · REVIEW.md 잇기 | 맡은 곳 있음 | E4 계획 4 |
| 683 · 694 · 729 · 735 | 판 올림 머지 · audit/review-pack · 스위트 재실행 · 반려 기준 | 끝남 | #396 등. 재실행 비용은 #479 가 열림 |
| 684 | 기본 브랜치에서 막는 검사 / 첫 커밋 절차 글 | 끝남 / 맡은 곳 있음 | `team_write.py:54` / E5 |
| 685 | 기록 줄 꼴 | 끝남 | E2 설계 §1.8 |
| 691 · 693 · 695 · 697 · 710 · 726 · 736 · 737 | 출처 어긋남 · 덧붙이기 검사 · merge 안 고침 · autocrlf · 역할 폴더 · `..` 팀 이름 · 승격 후보 · 옮긴 brief | 끝남 | #370, `team_layout.py:89` · `team_rules.py:341` |
| 698 · 707 · 708 · 711 · 715 | 폴더 옮김 · 옛 형식 이전 · 출처 없는 구간 · intent/ 쓰기 · R5 넘김 | 맡은 곳 있음 | R5(708 은 범위와 부딪힘, RC15) |
| 699 · 709 | 단순 작업 자리 · 지휘 절차 절 글 | 맡은 곳 있음 | E5 |
| 700 · 704 · 724 | 규칙 골라 싣기 · 검수 답 전문 · REVIEW.md 바뀜 알림 | 필요 없어짐 | E4 설계 §5 |
| 702 | 리뷰어 프로필 과제 파일 모드 | 일부 끝남(#486), 나머지 맡은 곳 있음 | E4 계획 4 |
| 705 | qg 가 REVIEW.md 읽기 | 맡은 곳 있음 | #277 |
| 712 · 716 · 720 · 721 · 727 | R2 넘김 · 대장 항목 · 머지된 에픽 묶음 · 종료 코드 먼저 · 물음 돌려보내기 | 끝남 | #305 · #312 |
| 722 · 723 · 725 · 730–733 | 조상 판정 · 파일 이름 · task 수 · 브랜치 읽는 세 곳 · 검수 이름 · 맞추는 명령 · 다시 보낸 역할 | 끝남 | #486 |
| 728 | epic-handoff 3행 문장 | 끝남 | B-3 문구 없음 |
| 734 | 역할 문서 락 / HANDBOOK 쌍 | 끝남 / 맡은 곳 있음 | — / E4 계획 4 |
| 738 | 출처 검사를 지나가는 두 길 | 맡은 곳 있음 | #370 머지, 나머지 열린 #497 |

## 2. repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/review_intents.py"
    anchor: "_section"
    line: 156
    claim: "통합 리뷰 묶음 intents.md 가 MERGED 만 가려, 설계 흐름이 아닌 「끝남」 에픽을 「열림」 으로 보인다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/spec-distill/scripts/roadmap_status.py#DONE — 머지됨 · 끝남을 함께 끝으로 센다"
    fix: "끝남도 끝난 표시로 가른다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/scripts/control_plane.py"
    anchor: "tasks_output"
    line: 483
    claim: "`show --tasks` 는 설정 경고(shared_files 가 깨져 기본 셋으로 셈)를 내지 않아, 작업 목록만 보는 리더는 겹침 계산이 기본값인 것을 모른다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 show_text(:433)는 경고를 낸다"
    fix: "경고를 표준 오류로 낸다(작업 줄 꼴은 그대로)"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/scripts/review_intents.py"
    anchor: "_base"
    line: 34
    claim: "기준 커밋 찾기가 --diff-filter=A 만 써서 설계문서 이름 바꿈을 따라가지 않는다. 첫 줄 경고는 낸다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 낮음
    evidence: "같은 파일 _by_docs 는 -M · AR 로 이름 바꿈을 따라간다"
    fix: "_by_docs 와 같은 규칙을 쓴다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "merged_by_git"
    line: 544
    claim: "같은 부류의 드문 틈 둘. (가) origin 소유자를 못 읽고 PR 캐시가 없으면 브랜치를 지운 머지 에픽이 「준비」 가 된다. (나) 설계를 기본 브랜치에 먼저 커밋하고 squash 하면 intents.md 에서 빠진다(review_intents.py#_by_docs)."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 낮음
    evidence: "roadmap_status.py:929 가 「머지 메시지는 세지 않았다 — 사유」 정보 줄은 낸다"
    fix: "단계를 「알 수 없음」 으로 낼지 정하거나, 고치지 않기로 하고 닫는다"
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC5
    path: ".claude/survey-2026-12-23/issues/265.md"
    anchor: "이슈 #265"
    claim: "본문과 댓글이 2026-11-29 판이라 이미 끝난 8 · 12 · 13 · 17 · 19 · 21 을 남은 일로 적는다. 남은 것은 1 · 2 · 3 · 4 · 5 · 6 · 7 · 9 · 14 · 15 · 18 이고, 10 · 11 · 16 · 20 은 확인하지 못했다."
    touches: []
    decides: [OQ2, OQ3]
    kind: 틀린정보
    harm: 중간
    evidence: "epic-conductor/SKILL.md:58 · conductor-dispatch.md:38 · test_roadmap_status.sh:28 · branch_tip.py · conducting-resume.md"
    fix: "남은 것만 다시 적는다"
    size: 작음
    held_by: "#265"
    확신: 높음
  - id: RC6
    path: ".claude/survey-2026-12-23/issues/266.md"
    anchor: "이슈 #266"
    claim: "24항목 가운데 확실히 남은 것은 10 · 12 · 20 · 24 뿐이다. 3 · 13 · 14 · 21 · 22 는 대상이 사라졌고, 9 는 대체로 풀렸고, 7 · 11 · 23 은 확인하지 못했다."
    touches: []
    decides: [OQ2, OQ3]
    kind: 틀린정보
    harm: 중간
    evidence: "#390 · #403 · #453 이 대상을 지웠고 #395 · #433 이 락을 고쳤다"
    fix: "남은 넷만 정비 묶음에 넣고 이슈를 닫거나 다시 적는다"
    size: 작음
    held_by: "#266"
    확신: 중간
  - id: RC7
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "걸음 6"
    line: 128
    claim: "옮김 대조를 「걸음 6」 에서 한다고 가리키지만 conducting-step-6 · step-7 어디에도 그 일이 없다. 지시서만 따르면 대조가 돌지 않는다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "옮김 대조를 말하는 곳은 walk-table.md:17 · conductor-dispatch.md:61 · 이 SKILL 뿐"
    fix: "#506 머지로 relay-checker 와 함께 지워지는지 확인한다. 안 들어가면 step-6 에 한 줄 더한다"
    size: 한줄
    held_by: "#506"
    확신: 높음
  - id: RC8
    path: "plugins/spec-distill/references/conducting-step-2.md"
    anchor: "relay-<순번>.md"
    line: 3
    claim: "받은 질문 원문(relay-<순번>.md, step-2:3,5 · step-4:3)과 옮김 기록(relay-<번호>.md, conductor-dispatch.md:61,63)이 같은 이름 틀이라 섞이고 번호가 겹칠 수 있다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/references/conductor-dispatch.md:61"
    fix: "한쪽 이름을 바꾼다. #506 뒤에도 남는지 먼저 본다"
    size: 작음
    held_by: "#265"
    확신: 중간
  - id: RC9
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "dirty_lines"
    line: 235
    claim: "worktree 를 지우기 전 확인이 git 이 무시하는 파일(.env · 로컬 메모)을 보이지 않는다. 따르면 알림 없이 잃는다."
    touches: []
    decides: [OQ2, OQ3]
    kind: 갈라짐
    harm: 높음
    evidence: "plugins/spec-distill/references/conductor-remote.md:63 — 다른 서버 길은 --ignored 로 본다"
    fix: "--ignored 를 더해 따로 한 줄로 보인다. 이번 정비에서 worktree 를 지울 때도 손으로 확인한다"
    size: 작음
    held_by: "#265"
    확신: 높음
  - id: RC10
    path: "tools/suite/run-all.sh"
    anchor: "전체 실행 갈래"
    line: 235
    claim: "전체 실행이 찾은 테스트 수를 남기지 않아, 찾기가 실패하면 아무것도 돌리지 않고 「새 실패 없음」 이 될 수 있다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 중간
    evidence: "일부 실행 갈래(:218)에만 센 수가 있다"
    fix: "찾은 수를 찍고 0 이면 실패로 끝낸다"
    size: 작음
    held_by: "#265"
    확신: 중간
  - id: RC11
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "c_drop"
    line: 1003
    claim: "#265 에 남은 작은 동작 틈 묶음. drop --where 글= 이 다른 에픽의 같은 글 행까지 지움 · squash 머지 조상 판정(:2298) · 승인 줄 「승인됐」 미인식(roadmap_model.py#APPROVAL_YES) · 「짧게 읽음」 이 missing 도 덮음(roadmap_model.py:206) · 계획 agent 중복 락이 글자만 봄(test_conducting_loop.sh:240) · 읽기 전용 락의 __dict__ 우회."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "이슈 #265 의 1 · 4 · 5 · 9 · 14 · 15"
    fix: "c_drop 은 에픽으로 좁히고, 나머지는 받을지 버릴지 한 번에 정한다"
    size: 중간
    held_by: "#265"
    확신: 중간
  - id: RC12
    path: "plugins/quality-gates/README.md"
    anchor: "P22 generalization (consent gate → progression gate)"
    line: 27
    claim: "Law · P22 · P23 번호(:10-14 · :22-27 · :36 · :58-64 · :224)와 「CLAUDE.md 상태 글머리 ②」(:25)를 정의 없이 인용한다. 정의하던 철학 문서와 CLAUDE.md 절은 없다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "CLAUDE.md 에 그 절 없음, docs/philosophy/ 없음(#390)"
    fix: "번호를 떼고 동작만 남긴다"
    size: 중간
    held_by: "#266(24번, :27 만)"
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "R1 의 단계 계산"
    line: 807
    claim: "형식 정본에 devbrew 로드맵의 에픽 번호가 남아, 다른 레포에서 읽으면 뜻이 없다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 낮음
    evidence: "team-file-contract 설계 미룸 670행 — 「(R3)」 · 「이 판」 글은 이미 0건"
    fix: "「단계 계산(team_status.py)」 으로 바꾼다"
    size: 한줄
    held_by: "없음(파일은 E4 계획 4 · E5 예약)"
    확신: 높음
  - id: RC14
    path: "plugins/spec-distill/references/epic-handoff.md"
    anchor: "git 이 추적하지 않는 파일"
    line: 24
    claim: "team 넘김 줄이 AC 보고를 git 이 추적하지 않는 파일에 적으라 한다. 이대로 하면 결과 대조가 AC 줄을 찾지 못해 거절한다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "결과 대조는 결과 파일의 AC<n>: 줄만 읽는다(team-file-contract 설계 미룸 686행)"
    fix: "결과 파일의 AC 줄로 바꾸고 test_epic_handoff.sh 표 한 행을 맞춘다"
    size: 작음
    held_by: "E4 계획 4(아직 PR 없음)"
    확신: 높음
  - id: RC15
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "R5 범위 「안 한다: 새 기능」"
    line: 138
    claim: "R5 가 새 기능을 안 한다고 적지만 여러 설계(상태 브랜치 · 편지 걷기 · E2 · E4 · 이 묶음의 708행)가 스크립트 동작 수리를 R5 로 넘겼다. R5 설계에서 받지 않으면 주인이 없어진다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "E4 설계 미룸 567행 — 「범위를 넓히는 재분해가 필요」"
    fix: "재분해로 R5 범위를 넓히거나 따로 묶는다"
    size: 중간
    held_by: "R5(범위 미정)"
    확신: 높음
  - id: RC16
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "E5 경로 예약"
    line: 104
    claim: "E5 가 받기로 한 일의 파일(roadmap-status/SKILL.md · control_plane.py · conductor_ledger.py · redecompose.md)이 E5 예약에 없다. 그 사이 roadmap-status/SKILL.md:61 은 막힘 · 받음 없음 같은 「정보:」 알림이 떠 있어도 「할 일 없음.」 으로 끝난다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "team-file-contract 설계 미룸 666 · 673 · 687 · 688행"
    fix: "E5 시작 전에 예약을 넓힌다"
    size: 작음
    held_by: "E5"
    확신: 높음
  - id: RC17
    path: "shared/docreview/scripts/docreview_route.py"
    anchor: "주석의 CLAUDE.md 규칙 인용"
    line: 764
    claim: "주석이 #390 이 지운 CLAUDE.md 규칙(「강제는 계수하되 소실이 아니다」 · 「흡수(dedup)…」)을 인용한다(:764 · :876 · :923). test_no_write_matcher_hooks_repo.sh:42 도 같다. check_invocation_surface.py:78 LIVE_PREFIX 는 없는 docs/philosophy/ 를 훑는다(픽스처 test_invocation_surface.sh:170)."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "CLAUDE.md 에 그 문장 없음, docs/philosophy/ 파일 0건"
    fix: "출처 표시를 떼고 이유만 남긴다. LIVE_PREFIX 와 픽스처에서 폴더를 뺀다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC18
    path: "docs/git-workflow/branch-strategy.md"
    anchor: "STOP, 브랜치 먼저 생성"
    line: 89
    claim: "#266 에 남은 작은 셋. 이 줄이 :68 worktree 절을 가리키지 않음 · epic-conductor/SKILL.md:65 「하나면 그것」 이 혼자인 「검사 불가」 로드맵을 고를지 안 적음 · test_cost_disclosure.sh:13 코퍼스가 SKILL.md 만 봄."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 낮음
    evidence: "이슈 #266 의 10 · 12 · 20"
    fix: "앞의 둘은 한 줄씩 더하고, 20 은 references 까지 넓힐지 정한다"
    size: 작음
    held_by: "#266"
    확신: 중간
  - id: RC19
    path: ".claude/survey-2026-12-23/memory/feedback_docreview_finalize_once.md"
    anchor: "메모리 네 파일과 두 색인 줄"
    claim: "고쳐진 결함을 살아 있다고 적은 메모리 넷 — feedback_docreview_finalize_once(앞 절반만) · reference_docreview_multi_anchor_edit_scope · reference_docreview_reviewer_anchor_section_sign(「근본 수정 미착수」) · reference_qg_synth_finding_id_collision(「미해결」). 따르면 원장을 손으로 고치거나 리뷰어 이름에 접미사를 붙이는 필요 없는 우회를 한다."
    touches: []
    decides: [OQ3]
    kind: 틀린정보
    harm: 높음
    evidence: "docreview_route.py#cmd_finalize(둘째 호출은 앞 보고를 다시 냄) · #normalize(복수 앵커는 보류로 거름, § 는 _engine_slug 가 뗌) · synthesize_findings.py#finding_id(요약 해시 포함)"
    fix: "셋은 지우고 finalize 메모리는 「state 를 손으로 다시 쓰지 말 것」 만 남긴다. MEMORY.md 와 reference_devbrew_internals_index.md 의 줄도 함께"
    size: 작음
    held_by: "없음"
    확신: 높음
unanswered: "#265 의 10 · 11 · 16 · 20, #266 의 7 · 11 · 23, D15 664행의 분해 승인 화면에 원문 보이기는 레포만 읽어서는 정하지 못했다."
```

## 못 본 것
- 커밋 해시와 머지 여부는 git 으로 대조하지 못했다. 설계 표의 「끝냄」, `all-prs.tsv`, 저장된 이슈 · PR 본문 기준이다. 특히 D3 · D4 · D6 의 끝남 행은 444 · 447 을 빼면 대부분 코드를 하나씩 열지 않았다.
- D15 의 680 · 690 · 692 · 719 는 뒤 설계의 기록만 보았고, 679 는 묶음 안의 항목을 모두 보지는 않았다.
- 테스트는 돌리지 않았다. RC10 과 RC11 은 코드를 읽은 결과이고 재현하지 않았다.
- `issue-337-closing-accounts` 와 큰 기록 표 둘(rows-a · rows-c)의 뒷부분은 읽지 않았다.

## 이 구역 한눈에
- 277행 대부분은 끝났거나 필요 없어졌다. 맡은 곳이 전혀 없는 것은 D11 의 다섯뿐이다(RC1–RC4). 받는 곳을 번호 없이 「후속 수리 PR」 이라 적은 탓이다.
- 낡은 것은 맡은 쪽에 몰려 있다. 이슈 #265 · #266 은 끝난 항목을 남은 일로 적고, 메모리 넷은 고쳐진 결함의 우회를 시킨다.
- 먼저 볼 것은 RC9(worktree 를 지울 때 ignored 파일을 잃음)와 RC19, 그리고 R5 · E5 로 넘겼지만 범위나 예약에 없는 일(RC15 · RC16)이다.
~~~~

### 조사 35 — repo-researcher · R1 · 묶음 2
~~~~
# 끝난 설계문서 11개의 `## 미룸` — 지금 상태

경로는 모두 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup/` 아래다. 고친 파일은 없다.

**근거의 세기**
- `[코드]`: 지금 파일을 직접 읽거나 grep 으로 확인했다.
- `[표]`: 받은 쪽 설계문서의 처분 표나 PR 제목으로만 확인했다. 코드는 열지 않았다.

**약칭**
- FS = `docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md` §5 표
- E1d = `…/2026-11-22-session-workers-design.md`
- E2d = `…/2026-11-24-leader-step-guides-restart-design.md`
- E3d = `…/2026-11-29-mail-retire-remote-spawn-design.md`
- E4d = `…/2026-11-25-team-layout-repairs-design.md`
- R4d = `…/2026-11-22-qg-review-only-design.md` 의 미룬 행 대조
- CE = `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md` (도는 중. E4 의 #497 과 계획 4, 그리고 E5 · E6 · R5 가 남았다)
- OT = `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md`
- SC = `docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md`

## (1) 표

### A. 2026-11-15-chunk-approval-screen
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| A1 문장 하나씩 되돌리기 | 필요 없어짐 | FS 235행 「닫는다 — 하지 않는다」 [표] |
| A2 화면이 댄 지적을 공시 걸음이 기록 | 필요 없어짐 | 같은 행. `shared/docreview` 에 「저자 편집 · 지적 없이」 0건 [코드] |

### B. 2026-11-15-existing-framework-first
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| B1 설계 리뷰의 웹 대조 다시 열기 | 떠 있음(조건부) | 「놓친 사례가 나오면」 연다. 사례가 있었는지는 확인 못 함 |
| B2 의존 표의 superpowers 판 다시 재기 | 필요 없어짐 | `plugins/spec-distill/dependencies.md` 표가 「이름 · 없을 때」 두 칸뿐이다 [코드] |
| B3 가져온 절의 상류 따라가기 | 떠 있음(선택) | 설계가 「안 따라가도 깨지지 않는다」 로 둠 |
| B4 공개 저장소 둘의 보안 조사 | 필요 없어짐 | 설계의 받는 곳 칸이 「해당 없음」 |
| B5 CHANGELOG 의 「옛 괄호…」 문장 좁히기 | 필요 없어짐 | 지난 판 CHANGELOG(1132행) |
| B6 문단 창 · 항목 창의 끝 표지 단언 | 떠 있음 | `test_conducting_interview_stage.sh:627` · `test_handoff_design_mode.sh:89` 의 awk 창. 끝 표지를 따로 무는 단언은 grep 에서 못 봄 [코드] |
| B7 묻는 구절을 한 리터럴로 | 떠 있음 | `USED=` 사본 셋 그대로: `test_conductor_dispatch_reference.sh:95` · `test_end_gates.sh:126` · `test_review_handoff_order.sh:345` [코드] |
| B8 가져온 영어 절의 어긋남 셋 | 떠 있음 | `references/existing-first.md:85 · 100 · 105` 에 셋 다 있음 [코드] |
| B9 군말 셋 | 떠 있음(취향) | 둘 남음: `docreview-profiles/design-doc.md:107` · `context-build/SKILL.md:337` [코드]. 「지금처럼」 은 못 찾음 |
| B10 여섯 칸의 자리 적기 | 끝남 | `context-build/SKILL.md:327` [코드] · #339 |

### C. 2026-11-15-front-stage-exit
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| C1 작은 일을 리더로 | 맡은 곳 있음 | #507 · 이슈 #499 · CE E5 · #503 |
| C2 옆 로드맵이 넘긴 넷 | 순서 · 자리는 끝남, 켜기는 맡은 곳 있음 | FS 237행 · CE E5 「켤 자리 넷」 |
| C3 「사용자 선호:」 라벨 | 끝남 | #339. spec-distill 에 그 글자 0건 [코드] |
| C4 「나눈 일」 의 선 | 필요 없어짐 | FS 240행 [표] |
| C5 넘김 지시 파일을 첨부로 | 맡은 곳 있음 | CE E5 범위 글자 |
| C6 묻지 않은 다섯(OQ35) | 필요 없어짐 | FS 242행 「그대로 둔다」 [표] |

### D. 2026-11-15-present-tradeoffs
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| D1 고친 뒤 재측정 | 맡은 곳 있음 | OT E7 「바뀐 뒤 다시 재서 결과 남기기」. 지금까지 잰 기록은 못 찾음 |
| D2 좁은 창 300자(OQ13) | 필요 없어짐 | 설계가 이미 그 길이가 나오지 않는다고 적음 |
| D3 질문 없는 권고 글의 대가 | 필요 없어짐 | 「변경 없음」 · #391 |
| D4 외부 skill 질문 | 필요 없어짐 | 범위 밖 |
| D5 형식 채우기를 기계로 재기 | 필요 없어짐 | 꼴 의무를 #391 · #459 가 걷음 [표] |
| D6 거의 늘 「고친다」 를 권함 | 필요 없어짐 | #391 이 추천 표시 규칙을 걷음 [표] |
| D7 인터뷰 라운드 양식의 압축 경계 | 맡은 곳 있음 | SC E3(context-build 나누기) |
| D8 기타 칸에 답하면 질문이 사라진다는 보고 | 확인 못 함 | 하니스 동작이다. 레포에 추적 기록 없음 |
| D9 저자 편집 처분 질문의 글자 자리 | 필요 없어짐 | #383. `shared/docreview` 에 0건 [코드] |
| D10 plugin-audit `## pre-1` | 필요 없어짐 | #403 |
| D10 artifact-critique `## 루프` | 맡은 곳 있음(일부) | SC E2 가 그 skill 을 맡되 「루프 절 옮기기」 는 안 한다고 적음 |
| D11 반복 게이트의 「막는 지적 0개」 | 필요 없어짐 | #326. qg `skills/` 에 그 게이트 글자 0건 [코드] |
| D12 「전문 줄 100%」 기준에 닿을 수 없음 | 맡은 곳 있음(넓게) | OT E7 「측정 도구 가운데 쓸모가 없어진 것 정리」. 기준은 `tools/plain-language/README.md:8` 에 그대로 [코드] |

### E. 2026-11-15-qg-return-contract
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| E1 에픽 · 로드맵 리뷰의 질문 보관 | 필요 없어짐 | #372 가 의도 점검을 지움. 스크립트 없음 [코드] |
| E2 범위 모드 답 기록 | 필요 없어짐 | 같음 |
| E3 README 의 돌려주는 꼴 · 스위치 행 | 끝난 뒤 대상 사라짐 | R4d 32행 · #372 |
| E4 칸 표지 흉내 막기 | 끝남 | #346. `quality-gates/scripts/gen_files.py` · `qg_nonce.py` [코드: 존재] |
| E5 시간 한도 요약 줄 | 필요 없어짐 | 이슈 #377 「대상 없음」 |
| E6 정체 틀린 답 머리 | 필요 없어짐 | #372 |
| E7 `session_dir` 접기 | 필요 없어짐 | #372 |
| E8 브랜치 목록을 못 읽은 사유 | 필요 없어짐 | 이슈 #377 |
| E9 `record` 실패 표시 | 필요 없어짐 | #372 |

### F. 2026-11-15-rules-toward-official
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| F1 판 올림 빠뜨림 알리기 | 맡은 곳 있음 | 이슈 #470 |
| F2 번호를 머지할 때 매기기 | 맡은 곳 있음 | 이슈 #470 |
| F3 `version` · `description` 없는 플러그인을 락이 받게 | 떠 있음(조건부) | `shared/tests/test_plugin_description_parity.sh:48` 이 description 부재를 가른다. 지금 플러그인 셋은 모두 `version` 이 있음 [코드] |
| F4 agent `cost_class` 자리 | 떠 있음(공식 칸 대기) | `plugins/*/agents/*.md` 맨 위 키 그대로 [코드] |
| F5 CLAUDE.md 런타임 절 · 감사 앵커 | 필요 없어짐 | #390 · #403. 지금 CLAUDE.md 에 그 절 없음 [코드] |
| F6 철학 문서의 P8 밖 훑기 | 끝난 뒤 대상 사라짐 | FS 245행 · #390 |
| F7 저술 가이드를 팀 구조에 | 맡은 곳 있음 | CE R5 범위 글자 |
| F8 감사 검사 · 파서 지적 둘 | 필요 없어짐 | #403 |
| F8 `integrity` 부재 범위 | 대상 사라짐 | `test_governance_no_capability_caps.sh` 에 그 낱말 0건 [코드] |
| F8 링크 수 갈래 | 필요 없어짐 | official-switches 설계 259행 「닫는다」. 코드는 같은 테스트 193행에 그대로 |
| F8 부정 꼬리 | 떠 있음 | I7 과 같은 일 |

### G. 2026-11-16-raw-source-canon
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| G1 앞단이 원자료를 의도 폴더에 직접 쓰기 | 맡은 곳 있음 | CE R5 · `R5.md` OQ47 |
| G2 결과물을 의도 폴더에 | 맡은 곳 있음 | 같음 |
| G3 생성기가 원자료 모듈을 쓰기 | 필요 없어짐 | FS 503행 「하지 않음」 · #472 [표] |
| G4 원자료 사본의 원문 절 겹침 | 대체로 끝남 | `scripts/team_write.py:248-251` 이 brief 와 겹치는 audit 구간을 뺀다 [코드]. 옛 framing 기록과의 겹침은 확인 못 함 |
| G5 로드맵 없는 일의 원자료 자리 | 맡은 곳 있음 | CE E5 「과제 폴더 하나로」 |
| G6 두 단계 모두 원자료 읽기 | 끝남 | FS 247행 [표] |
| G7 묻지 않은 여섯 | 필요 없어짐 | FS 242행 [표] |
| G8 계획 2 몫 | 끝남 | #303 |
| G9 부르는 자리의 주의 셋 | 끝남 · 대상 사라짐 | 「방금 확정한 요청」 0건 [코드] · #475 |
| G10 사본이 framing 리뷰 결정 문구를 안 옮김 | 필요 없어짐 | `intent-sync/SKILL.md:255` 가 리뷰 결정 절을 만들지 않음 [코드] |
| G11 커밋 펜스 거절 · 「세 경로를 보입니다」 | 끝남 | FS 248행. 그 글자 0건 [코드] |
| G12 §6 표시 규칙 | 끝남 | FS 249행 [표] |
| G13 brief 프로필 문장 | 끝남(`\uXXXX` 는 하지 않음) | #339 · #472 [표] |
| G14 번들 표지 대조 | 필요 없어짐 | FS 251행 「남는 한계」 [표] |
| G15 구조 거절의 남은 것 | 끝남(사유 낱말 시험은 그대로 둠) | FS 255행 · #472 · #395 [표] |
| G16 약한 락 다섯 | 끝남(④ 는 안 함) | FS 502행 · #395 · #433 [표] |
| G17 「사용자 원문 인용 S(S1 과…)」 | 끝남 | `context-build/SKILL.md:513 · 568` 에 단서 [코드] |
| G18 `seed:` 포함 검사 · 링크 | 끝남 | FS 254행 · #339 [표] |
| G19 비밀값 답 · 「검사 없이 계속」 · agent 데이터 문장 | 첫째는 닫음, 나머지 끝남 | #339 · #380 [표] |
| G20 NO-FRAMING seed 갈래 | 하나 끝남, 나머지 맡은 곳 있음 | FS 252행 · 이슈 #487(seed 갈래 걷기) |

### H. 2026-11-18-conductor-walk-gates (441–479행 차례)
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| H1 마지막 보고를 결과 파일로 | 끝남 | #322. `conducting-team.md` 「보내기」 [코드] |
| H2 기본으로 켜기 / 넘김 줄 · `--bundle` | 맡은 곳 있음 | CE E5 / E4 계획 4 |
| H3 도구로 막기 | 끝남(받을 때 거절하는 꼴) | #370 · `scripts/job_guard.py`. 띄울 때 막기는 안 함 |
| H4 세션 따로 띄우기 | 끝남 | #322 |
| H5 모델 고르기 · codex 한곳 | 끝남 | #322 · #411 |
| H6 규칙 골라 싣기 · 묶음 예산 | 필요 없어짐(지금) | E4d §5 「안 함」 |
| H7 검수자 답 전문 · REVIEW.md 알리기 | 필요 없어짐 | E4d c2a · c2c 「안 함」 |
| H7 검수 결과 파일 이름 | 끝남 | #486 |
| H7 구현 중 REVIEW.md · 과제 파일 모드 | 맡은 곳 있음 | E4 계획 4 |
| H8 켜기 전 작은 것 묶음 | 끝남, 일부 맡은 곳 있음 | #370 · #486 · #497 [표] |
| H9 `job new` · paths · 출처 줄 · 사본 | 끝남 | #370 · #473 |
| H9 단순 작업 자리 · 절차 글 | 맡은 곳 있음 | CE E5 |
| H10 「리더」 낱말 | 끝남 | #496 |
| H10 재분해 표 · INTENT 읽기 · 지휘 절차 절 · 넘김 줄 | 맡은 곳 있음 | CE E5 |
| H11 audit · review-pack 등 | 끝남 | #396 · E2d §4.7 [표] |
| H12 로드맵 밖 과제 알림 · 술어 · 끝 줄 | 맡은 곳 있음 | CE E5 범위 글자 |
| H13 누가 칸의 실행기 | 끝남 | #322 |
| H14 담당자 세션의 사용자 말을 사람 줄로 | 끝남(꼴을 바꿔) | #322 [표] |
| H15 작업 방식 skill 이름 걷기 | 문장 끝남, 진입 검사는 맡은 곳 있음 | #341 / R5 |
| H16 걸음마다 지시서 | 끝남 | #341. `conducting-step-*.md` [코드] |
| H17 옛 승인 줄 옮기기 | 맡은 곳 있음 | R5 |
| H18 다른 기계의 사람 줄 근거 대조 | 필요 없어짐 | E3d 「하지 않음」 |
| H19 담당자가 물음을 직접 파일로 | 끝남 | #322 |
| H19 옮김 대조 | 맡은 곳 있음(흔들림) | E4 계획 4 c3a. 열린 #506 이 `relay-checker` 를 지움 |
| H19 친 말 대조 | 필요 없어짐 | E4d c3b |
| H20 막힘 되풀이 멈춤 | 끝남 | #322 |
| H21 PR 전 확인을 스크립트로 | 일부 끝남, 나머지 필요 없어짐 | #396 · 사용자 「의도다」 |
| H22 단계마다 읽을 것 | 끝남 | #341 |
| H23 옛 형식에 관문 | 맡은 곳 있음 | R5 |
| H24 쌓는 줄의 꼴 | 끝남 | #341 |
| H25 skill 아닌 물음의 옮김 기록 | 끝남 | #322 |
| H26 기록 읽기 비용 · 알림 · 안 읽는 칸 | 첫째는 재고 닫음, 나머지 끝남 | #427 |
| H27 `human_gate` 읽기 한 곳 | 끝남 | `repo_defaults.human_gate_on` 을 `conductor_ledger.py:804` · `team_status.py:239` 가 부름 [코드] |
| H28 다른 저장소의 `human_gate` ref | 끝남 | E3d §2.2 · #374 |
| H29–H31 로드맵 속 위치 줄 · 거짓 막힘 · 흐름 승인 다시 묻기 | 끝남 | #427 [표] |
| H32 새 세션의 물러선 답 | 끝남 | #427 · `scripts/holder_history.py` |
| H33 `--stage` · `--plan` 싣기 | 끝남 | `conducting-team.md` 5행 「보낼 인자:」 [코드] · #486 |
| H34–H36 하위 제목 표 · 건너 머지 · 계획 n/m | 끝남 | #486 [표] |
| H37 결과 대조 · 검수 묶음 보내기 | 끝남 | `conducting-team.md` 31–32행 [코드] |
| H38 기준 커밋 핀 걷기 | 맡은 곳 있음(R5) | `tests/test_walk_docs.py:25` 에 핀 그대로 [코드] |
| H39 계획 2 리뷰 잔여 | 일부 끝남, 나머지 맡은 곳 있음 | E4 계획 4 |

### I. 2026-11-18-official-switches-state (399–414행 차례)
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| I1 다시 못 만드는 기계 상태 기록을 docs 로 | 떠 있음 | 설계가 「받은 자리는 찾지 못했다」 로 둠. CE R5 범위에도 없음 |
| I2 스위트 대조 사본을 `.claude/worktrees/` 로 | 필요 없어진 듯(확신 중간) | 사본은 아직 기계 상태 폴더의 `merge-check/run-*` 이다(`merge_check.py:814 · 822`) [코드]. 옮기라던 규칙 절이 #390 으로 CLAUDE.md 에서 사라졌고, CLAUDE.md · `docs/*.md` · `docs/git-workflow/` 에 예외 구절 0건 |
| I3 값 변수 21개를 공식 설정으로 | 떠 있음(공식 길 대기) | 설계 401행 |
| I4 캐시를 데이터 폴더에 | 필요 없어짐 | 그런 캐시 없음(설계 402행) |
| I5 자기 사본 정의 맞추기 | 끝남 | 868d561a |
| I6 다른 세션 접미 테스트 | 끝남 | #395 |
| I7 부분 문자열 단언 관행 | 떠 있음 | 받는 곳 없이 둠. 이슈 #266 과 겹칠 수 있음 |
| I8 `disableAllHooks` 칸 | 끝남 | #472 |
| I9 「꺼짐」 확인 | 끝남 | #341 |
| I10 G1 멈춤 갈래의 복귀 문장 | 필요 없어짐 | #448 「하지 않음」 |
| I11 project-init README 훅 절 | 끝남 | #448 |
| I12–I14 감사 검사 셋 | 필요 없어짐 | #403 |
| I15 끈 효과 손 확인 뒤 단서 문장 지우기 | 필요 없어짐(확인 전까지 문장 유지) | #448 |
| I16 표를 못 읽었을 때의 질문 글 | 필요 없어짐 | #472 「하지 않음」 |

### J. 2026-11-19-conductor-state-branch (422–454행 차례)
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| J1 팀 안 세션 메시지 | 끝남 | #322 |
| J2 · J3 편지 감시 · 새 턴 확인 | 필요 없어짐 | 사용자 「편지는 필요 없어」 · #360 |
| J4 「나를 기다리는 리더」 줄 | 맡은 곳 있음 | CE E5 범위 글자 |
| J5 다른 기계의 같은 로드맵 막기 | 필요 없어짐 | E3d 「하지 않음」 |
| J6 옛 형식 대기 줄 · 규칙 | 맡은 곳 있음 | R5 |
| J7 「리더」 낱말 | 끝남 | #496 |
| J8 `conductor/` 접두 | 맡은 곳 있음(R5, 표에만) | 접두 그대로(`conductor_branch.py:83`) [코드] |
| J9 구현 리뷰 잔여 | 맡은 곳 있음(R5, 표에만) | — |
| J10 CLAUDE.md 수명 목록 | 필요 없어짐 | 절이 사라짐 [코드] |
| J11 기계용 출력 | 필요 없어짐 | 「만들지 않기로」 |
| J12 캐시 열쇠 · J13 술어 셋 | 맡은 곳 있음 | CE E5 범위 글자 |
| J14 옛 「질문 창」 줄 | 끝남 | #367 |
| J15 로드맵 밖 질문이 한 줄로 합쳐짐 | 맡은 곳 있음(R5) | 뒤쪽 절반은 E1d 372행이 닫음 |
| J16 폴더를 옮기면 STATUS 못 찾음 | 맡은 곳 있음(R5) | 편지 · 받음 줄 몫은 #360 으로 사라짐 |
| J17 `dependencies.md` 의 project-init 행 | 맡은 곳 있음(R5) | 행은 지금도 없음 [코드]. 미룬 이유이던 「판 칸」 은 사라짐 |
| J18–J22 다시 얹기 · 규칙 두 배 · 동시 호출 · 첫 `rules-add` · 가리기 꼴 | 맡은 곳 있음(R5, 표에만) | — |
| J23 작업 폴더 기준 git 호출 셋 | 맡은 곳 있음(R5, 표에만) | `conductor_mail.py` 는 없어져 둘만 남음 [코드: 파일 없음] |
| J24 · J25 크기 한도 · 꼴 틀린 pending | 맡은 곳 있음(R5, 표에만) | — |
| J26 「과제 폴더 없음」 | 맡은 곳 있음 | CE E5. 글자는 `control_plane.py:290` |
| J27 · J28 꼴 틀린 브랜치 수 · 갈라짐 때 `add` | 맡은 곳 있음(R5, 표에만) | — |
| J29 `rules-branch` 의 닫힌 이름 꼴 | 맡은 곳 있음(R5, 표에만) | `conductor-state-branch.md:50` 에 제한 그대로 [코드] |
| J30 다른 서버의 거짓 「묶음 낡음」 | 필요 없어짐 | E3d: 리더가 이 기계에서 묶음을 돌려 나름 [표] |
| J31 심은 `확인` 줄 | 필요 없어짐 | E3d 「하지 않음」 [표] |
| J32 team 절이 `confirm` 을 가리키기 | 끝남 | `conducting-team.md` 34행 「남의 고침 확인」 [코드] |
| J33 역할 문서의 `rules_at` | 끝남 | `templates/team/role-worker.md:3` 「두 커밋과 규칙을 읽은 커밋」 [코드] |

### K. 2026-11-20-conductor-qg-entry (584–602행 차례)
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| K1 qg 답 입구 | 필요 없어짐 | #372 |
| K2 지적을 고치는 길 | 끝남 | #326 · `qg-review.md` `## 되돌리기` |
| K3 다른 팀 읽기가 INTENT.md 를 | 필요 없어짐 | `other_teams.py` 없음 [코드] |
| K4 · K5 답 머리 · `record` 실패 | 필요 없어짐 | 이슈 #377 |
| K6 낮춘 지적 되올리기 | 끝남(꼴은 이슈 #361 이 다시 봄) | `quality-pipeline/SKILL.md:882` [코드] |
| K7 스위트 잠금 | 끝남 | #346 · `with-suite-lock.sh` |
| K8 범위 비교 | 필요 없어짐 | R4d 20행 「하지 않음」 |
| K9 잔손질 여섯 | 끝남(항목별 코드는 확인 못 함) | R4d 21행 · #326 |
| K10 기다리는 질문 읽는 명령 | 끝남 | R4d 22행 [표] |
| K11 옮김 대조가 못 보는 relay 파일 | 끝남 | R4d 23행 [표]. 대조 agent 는 열린 #506 이 지움 |
| K12 · K13 걸러진 「잘못 골랐다」 · 다른 팀 근거 | 끝난 뒤 대상 사라짐 / 필요 없어짐 | #372 |
| K14 README 의 범위 동작 | 끝난 뒤 대상 사라짐 | R4d 26행 · #372 |
| K15–K18 다시 보내기 · 표지 · 줄 지우기 · 「도는 중」 | 끝남 | R4d 27–30행 · #357 `qg_review_state.py` [표] |
| K19 보관 폴더의 절대경로 | 끝남 | R4d 31행 · #326 · #357 [표] |

## (2) 떠 있는 것과 남은 자리

```yaml
repo_claims:
  - id: RC1
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### R5 — 이전 · 재측정 / 범위"
    line: 138
    claim: "conductor-state-branch 미룸 표가 R5 로 넘긴 작은 수리 열몇 행(J8 · J9 · J15–J25 · J27–J29)과 walk-gates 의 기준 커밋 핀(H38) · 진입 검사(H15)가 R5 범위 글에도 R5.md 에도 없다. 설계문서 표에만 있어 R5 설계가 그 표를 열지 않으면 빠진다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md#미룸 (429–450행) · docs/superpowers/specs/2026-11-18-conductor-walk-gates-design.md#미룸 478행"
    fix: "R5 범위에 「두 설계문서 미룸 표에서 받는 곳이 R5 인 행」 한 구절과 경로를 더한다(로드맵 재분해 절차로)"
    size: 작음
    held_by: "에픽 CE R5 (범위에 글자가 없음)"
    확신: 높음
  - id: RC2
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### R5 / 경로 예약 … plugins/spec-distill/scripts/conductor_mail.py"
    line: 142
    claim: "아직 시작하지 않은 R5 의 경로 예약에 #360 이 지운 conductor_mail.py 가 남아 있다. 같은 줄의 CLAUDE.md · dependencies.md · shared/deps/check_deps.py 는 예약한 이유(런타임 상태 절 · 판 칸)가 사라졌다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/ 에 conductor_mail.py 없음 · CLAUDE.md 에 런타임 상태 절 없음 · plugins/spec-distill/dependencies.md#spec-distill 의존 (칸이 이름 · 없을 때 둘)"
    fix: "conductor_mail.py 를 빼고 나머지 셋은 R5 설계 때 필요를 다시 본다. 82 · 130행(E3 · R3)은 머지된 에픽의 기록이라 둔다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/R5.md"
    anchor: "## 7. 인터페이스 / 받는 것: R1–R3 · E1–E5 결과"
    line: 202
    claim: "R5 묶음의 「받는 것」 에 E6 이 없다. 로드맵은 R5 의 의존에 E6 을 넣었다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 낮음
    evidence: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#R5 의존 줄(139행)"
    fix: "「E1–E6 결과」 로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/R5.md"
    anchor: "공통 목표 「현황과 토큰이 mod 로 늘 보인다」 · D31 confirmed"
    line: 48
    claim: "R5 묶음이 현황 mod 와 편지함 감시를 확정된 결정으로 싣는다. 같은 파일의 범위 줄은 mod 를 「만들지 않는다」 고 하고 편지 장치는 #360 이 걷었다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "같은 파일 22행 「안 한다: 새 기능 · 현황 · 감시 mod」 · docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E3 「편지를 걷기」"
    fix: "D31 과 그 공통 목표 줄에 「뒤집힘 — 2026-11-20 · #360」 을 단다. brief 에서 만든 묶음이라 고칠 자리는 지휘 절차에 맞춘다"
    size: 작음
    held_by: "에픽 CE R5 (「하지 않기로 한 것」 으로 적을 몫)"
    확신: 중간
  - id: RC5
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E4 / 경로 예약 … plugins/spec-distill/agents/relay-checker.md"
    line: 93
    claim: "E4 계획 4 는 옮김 대조(relay-checker)가 물음 파일을 읽게 고칠 예정인데 열린 PR #506 이 그 agent 를 지운다. #506 이 머지되면 그 몫과 예약이 빈다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: ".claude/survey-2026-12-23/prs/506.md · docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md c3a · 지금은 plugins/spec-distill/agents/relay-checker.md 가 있음"
    fix: "#506 머지 뒤 계획 4 설계 대화에서 c3a 와 예약을 뺀다"
    size: 작음
    held_by: "#506 · 에픽 CE E4 계획 4"
    확신: 중간
  - id: RC6
    path: "tools/plain-language/README.md"
    anchor: "고친 뒤(2026-11-15 추천의 대가 설계) 다시 잴 때의 기준"
    line: 8
    claim: "「리뷰 결정 질문의 전문 줄 비율 100%」 기준이 그대로다. 측정기는 상태어로 시작하는 라벨이 있으면 리뷰 결정으로 세므로 qg 의 다른 「그대로 둔다」 질문도 분모에 들 수 있고, 지금 엔진의 「적용 / 적용하지 않음」 질문은 세지 못한다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 낮음
    evidence: "tools/plain-language/measure_questions.py#STATE_WORDS(30행) · shared/docreview/scripts/docreview_ask.py#FIX_CHOICES(52행) · plugins/quality-gates/skills/quality-pipeline/SKILL.md 895행"
    fix: "OT E7 에서 기준 줄과 STATE_WORDS 를 함께 고치거나 측정기를 걷는다. window_phrases.txt 는 shared/tests/test_window_phrases.sh 가 읽어 함께 지우면 안 된다"
    size: 작음
    held_by: "에픽 OT E7 (「쓸모가 없어진 측정 도구 정리」)"
    확신: 중간
  - id: RC7
    path: "plugins/spec-distill/references/existing-first.md"
    anchor: "Exact match, well-maintained, MIT/Apache | **Adopt** — install and use directly"
    line: 85
    claim: "가져온 영어 절의 판정표가 「바로 설치해 쓴다」 고 말한다. 넘김 줄과 컨텍스트 쌓기는 레포 밖 것을 사용자 승인 뒤에만 쓰라고 한다. 짝 없이 남은 「Quick Mode」(105행)와 격리한 pip 확인(100행)도 그대로다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "plugins/spec-distill/skills/context-build/SKILL.md#있는 것 먼저 「바깥 것은 사용자 검토 뒤에만 쓴다」(328행) · plugins/spec-distill/references/brief-handoff.md 12행"
    fix: "85 · 86행에 승인 뒤라는 말을 넣고 Quick Mode 제목을 바꾼다. 제자리 수정은 existing-first.NOTICE.txt 에도 적는다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC8
    path: "docs/superpowers/specs/2026-11-18-official-switches-state-design.md"
    anchor: "지휘 기계 상태에서 다시 만들 수 없는 기록(에픽 PR 번호 · 쌓인 기록)을 docs 로 옮길지"
    line: 399
    claim: "이 일을 받은 로드맵 · 이슈가 없다. git 이 무시하는 기계 상태에만 있는 기록이라 그 폴더를 지우면 잃을 수 있다."
    touches: []
    decides: [OQ2, OQ3]
    kind: 공허
    harm: 중간
    evidence: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#R5 범위에 없음 · plugins/spec-distill/scripts/state_path.py#state_root_for_common (상태 루트 = <본 레포>/.claude/spec-distill)"
    fix: "CE R5 의 범위에 물음으로 싣거나 하지 않기로 닫는다. 정리에서 .claude/spec-distill 을 지울 때는 이 기록을 먼저 본다"
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC9
    path: "docs/superpowers/specs/2026-11-18-official-switches-state-design.md"
    anchor: "규칙 락 전반의 부분 문자열 단언"
    line: 405
    claim: "부분 문자열 단언은 뒤에 부정을 붙여도 통과한다는 관행 문제가 받는 곳 없이 남았다. rules-toward-official 미룸의 「부정 꼬리」 와 같은 일이다."
    touches: []
    decides: [OQ1, OQ2]
    kind: 공허
    harm: 낮음
    evidence: "docs/superpowers/specs/2026-11-15-rules-toward-official-design.md#미룸 276행"
    fix: "이슈 #266 에 합칠지 본다. 레포 전체를 고치는 일로 열지는 권하지 않는다"
    size: 큼
    held_by: "없음 (#266 과 겹칠 수 있음 — 확인 필요)"
    확신: 낮음
  - id: RC10
    path: "plugins/spec-distill/tests/test_end_gates.sh"
    anchor: "USED='설계문서 ## 있는 것 검토 절이 고른 것을 실제로 썼는지"
    line: 126
    claim: "같은 구절의 사본이 테스트 셋에 따로 있어 한 글과 그 테스트만 함께 바꾸면 어긋남이 지나간다. 문단 · 항목 창을 뜨는 awk 둘은 끝 표지가 사라지면 창이 파일 끝까지 넓어지는데 그것을 무는 단언을 못 봤다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_conductor_dispatch_reference.sh:95 · test_review_handoff_order.sh:345 · test_conducting_interview_stage.sh:627 · test_handoff_design_mode.sh:89"
    fix: "그 테스트를 다음에 고칠 때 함께 한다. 따로 열 값은 작다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC11
    path: "shared/tests/test_plugin_description_parity.sh"
    anchor: "elif not (d.get(\"description\") or \"\").strip():"
    line: 48
    claim: "저술 가이드는 plugin.json 의 필수 키가 name 하나라고 하는데 이 락은 description 이 없는 플러그인을 따로 가른다. 지금 그런 플러그인은 없어 드러나지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "docs/plugin-authoring.md 10행 「필수 키는 name 하나」"
    fix: "처음 그런 플러그인을 만드는 PR 에서 고친다. 지금 할 일은 아니다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC12
    path: ".claude/survey-2026-12-23/issues/377.md"
    anchor: "plugins/plugin-audit/tests/test_run_own_tests.py 흔들림 항목"
    claim: "열린 이슈 #377 의 후보 가운데 plugin-audit 테스트 항목은 #403 이 플러그인째 지워 대상이 없다. (path 는 조사 사본이고 고칠 자리는 GitHub 이슈 #377 이다)"
    touches: []
    decides: [OQ3]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/ 에 plugin-audit 없음 · docs/removed-tests.md 262행"
    fix: "이슈에서 그 항목에 줄을 긋는다"
    size: 한줄
    held_by: "#377"
    확신: 높음
unanswered: "기타 칸 답이 사라진다는 보고(D8)와 웹 대조를 다시 열 사례가 있었는지(B1)는 레포가 답하지 못한다"
```

아래 떠 있는 항목은 지금 고칠 틀린 글이 없어 주장으로 내지 않았다.
- **조건을 기다리는 것:** B1, B3, I3(공식 설정 길), F4(공식 agent 칸).
- **취향에 가까운 것:** B9.

## 못 본 것
- `[표]` 로 적은 행은 코드로 다시 확인하지 않았다. 특히 K9 의 잔손질 여섯과 H8 묶음은 항목별로 보지 않았다.
- PR 의 실제 diff 는 보지 못했다. 도구가 Read · Grep · Glob 뿐이라 PR 제목, 설계문서의 처분, 지금 파일로 판단했다.
- R5 로 넘어간 J18–J29 의 결함이 지금도 재현되는지는 돌려 보지 않았다. 「맡은 곳 있음」 은 넘긴 곳이 있다는 뜻이다.
- I2 에서 예외 구절이 없다는 것은 CLAUDE.md, `docs/*.md`, `docs/git-workflow/` 만 훑은 결과다.
- Grep · Glob 은 심볼릭 링크를 건너뛴다. 「0건」 은 정본 파일 기준이다.

## 이 구역 한눈에
- 미룬 일은 대부분 끝났거나 대상이 사라졌다. 크게 지운 PR(#360 편지 · #372 의도 점검 · #390 철학 문서와 CLAUDE.md 절 · #403 plugin-audit)이 많은 행을 닫았다.
- 가장 큰 구멍은 CE R5 다. 넘겨받은 작은 수리 열몇 행이 로드맵 · 묶음 글에 없고, 묶음에는 뒤집힌 결정이 확정으로 남아 있다(RC1–RC4).
- 맡은 곳 없이 지금 고칠 만한 것은 RC7(「바로 설치」 문구)과 RC8(기계 상태에만 있는 기록) 둘이다. 나머지는 작거나 조건을 기다린다.
~~~~

### 조사 36 — repo-researcher · R1 · 묶음 2
~~~~
# 끝난 설계문서의 `## 미룸` 절 조사 — deferral-3.tsv (문서 13개)

읽기만 했다. 테스트는 돌리지 않았다. 13개 문서의 `## 미룸` 절을 모두 읽었다.

표에서 쓰는 줄임
- **CCE** = `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md`
- **「#377 대상 없음」** = 이슈 #377 본문이, PR #372 가 의도 점검 · 답 기록을 걷어내 대상이 사라졌다고 적은 것
- **「문서」** = 그 설계문서의 행이 스스로 적은 결과를 옮긴 것(코드는 따로 확인하지 않음). 표시가 없는 PR 번호는 `all-prs.tsv` 의 머지 여부와 설계 · 로드맵 글로 맞췄다. 코드까지 읽은 것은 `파일:줄` 을 적었다.

## (1) 표

### D1 `docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md`
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 | 나누지 않는 일을 리더로 넘기기 | 맡은 곳 있음 | CCE E5. 옛 형식 몫은 single-spec-conductor E1 로 옮기는 중(PR #503 · #507) |
| 2 | 새 형식 켜기와 켤 때의 일 · 함께 넓힐 글 셋 | 맡은 곳 있음 | CCE E5 「켤 자리 넷」 |
| 3 | 넘김 지시 파일을 첨부로 넘길지 | 맡은 곳 있음 | CCE E5 범위 |
| 4 | 저술 가이드를 팀 구조에 맞추기 | 맡은 곳 있음 | CCE R5 범위 |
| 5 | brief-readback 문법 | 끝남 | 문서(b6cf673a), 대상은 뒤에 #359 가 지움 |
| 6 | 설계 걸음 번호와 skill 머리 번호의 대응 | 맡은 곳 있음(이름만) | 받는 곳 E5 의 범위에는 이 말이 없다. 대응은 지금도 맞다(`skills/roadmap-draft/SKILL.md` 1~7절) |
| 7 | 의도 폴더 바로 아래인지 일찍 보기 | 끝남 | 문서(c8264c5f) |
| 8 · 10 | M2 「옛」 · M4 f-string | 끝남 | 문서 · #395 |
| 9 · 12 · 15 · 16 | M3 · M6 · 머리 키 빈 값 · 따옴표 친 빈 값 | 필요 없어짐(하지 않기로) | 문서 · #472. 15의 qg 쪽은 #372 로 대상 없음 |
| 11 · 14 | M5 링크 · M9 예시 이름 | 필요 없어짐(하지 않기로) | 문서 · #448 |
| 13 | M7 `roadmap_folder_name` | 끝남 | #472, 코드에 그 이름 없음 |
| 17 · 7절 realpath(31) | coverage-mapper G2 · realpath | 끝남 | 문서(2d0b5509 · c2732577) |
| 18 · 23 · 24 · 26 · 30 | 옛 번호 · 경고 표 문장 · 글 다듬기 다섯 · rc 3 라벨 · STOP 행 문장 | 끝남 | 문서 · #448 · #395 |
| 19 | 거부 말 꼬리표 | 끝남 | #472 · #448. `check_brief.py` 의 N1a 류는 주석 · docstring 에만 남음 |
| 20 | CLAUDE.md 「인터뷰 brief」 | 필요 없어짐 | #390 |
| 21 · 27 · 29 · 34 | 이유 문장 열넷 · 링크의 짧은 창 · `\uXXXX` 구별 · `_framing_from_state` | 필요 없어짐(하지 않기로) | 문서 · #380 · #472 |
| 22 · 33 · 37 · 38 | 락 맹점 · 약한 락 다섯 · 부분 문자열 락 · gen_brief 소음 | 끝남(33의 ④와 시험 다섯은 하지 않기로) | 문서 · #433 · #395 · #368 |
| 25 | raw_source locate | ① 끝남, ②③④ 하지 않기로 | 문서 · #448 |
| 28 · 35 | 절대경로 노출 · 데이터 문장 | 끝남 | #380 |
| 32 · 36 | 7절 판정 남은 것 · 종료 2 차례 | 끝남(32의 나머지는 하지 않기로) | #472 |

### D2 `docs/superpowers/specs/2026-11-21-suite-time-cut-design.md`
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 · 2 · 4 | 느린 넷 · python 묶음 · 엔진 케이스 묶기 | 끝남(시간 목표 미달은 #405) | #350 · #363 · #355 · #351 · #389 |
| 3 | 함께 돌리기 · 닿는 테스트만 | 맡은 곳 있음 | #405 |
| 5 | 로드맵마다 따로인 스위트 잠금 | 맡은 곳 있음 | #321 열림. `shared/suite-lock/suite_lock.py` `lock_path` 가 지금도 로드맵 기계 상태 폴더에서 도출 |
| 6 | 돌린 테스트 수 세기 · 지움과 고침 가르기 | 지움 기록은 끝남, 수 세기는 확인 못 함 | `docs/testing.md:187` · `docs/removed-tests.md` |
| 7 | 늘 실패하는 열 개 | 끝남 | #327 |
| 8 | 이름을 못 뽑아 기준을 전부 돈 대조의 「고쳐짐 0개」 | **떠 있음** | `merge_check.py:478–498`. 받는 곳 #324 는 닫힌 PR → RC1 |
| 9 | 죽은 대조의 git 밖 `merge-check-*` 치우기 | **떠 있음** | `merge_check.py:350` · `conductor_ledger.py:1277–1302` → RC2 |
| 10 | conducting.md 142행 문장 | **떠 있음**(자리 옮김) | `conducting-manual.md:20` → RC3 |
| 11 | 러너 버림 알림이 목록 줄을 그대로 싣기 | **떠 있음** | `tools/suite/run-all.sh:186–213` → RC4 |
| 12 | tools/suite 시험 문턱 · 모듈 키 · 알림 개수 · 기록 이름 | **떠 있음**(문턱만 확인) | `test_suite_timing.py:479–491` → RC5. 나머지 셋은 확인 못 함 |
| 13 | backward_compat fd 3 · 안쪽 표지 | 끝남 | `test_codex_backward_compat.sh:19–22` · `:67–69` |
| 14 | 품질 게이트 선택 지적 열넷 | 확인 못 함 | 내용이 PR #324 본문에만 있다. #387 이 일부를 다룬 것으로 보인다 |
| 15 | 기준 러너가 목록을 버린 알림을 대조에 보이기 | **떠 있음** | `merge_check.py:474–477` → RC4 |
| 16 | python 시험의 임시 폴더 | 끝남 | #355 · #437 |
| 17 | resource-dir tmp 가 작업 트리 안 | 시험 쪽은 끝남 | #388. 대상 시험은 #403 이 삭제. 자리는 그대로(`conductor_ledger.py:2383`). 비슷한 관찰이 #265 에 있다 |
| 18 | test_hook_output_schema NG9 재판정 | 끝남(지움) | 파일 없음. 계획 `2026-11-29-test-prune-spec-distill.md` 과제 14 |
| 19 | codex 파서의 깨진 바이트를 meta 에 | **떠 있음** | `shared/codex/codex_findings_to_yaml.py:296` · `:301` → RC6 |
| 20 | test_merge_check 19 · 19b 품질 셋 | 끝남 | `test_merge_check.sh:924` · `:928–933` · `:962–965` |

### D3 `docs/superpowers/specs/2026-11-22-qg-readable-review-design.md`
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 · 2 | 넘겨받은 답 · 답 파일의 진위 | 필요 없어짐 | #372 |
| 3 | 화면 꼴 · 답 잇기 손 확인 | 화면 꼴 끝남, 답 잇기는 필요 없어짐 | qg 로드맵 `end-checks.md` 4 |
| 4 · 5 · 7 · 9 | 의도 출처 · 돌려주는 꼴 · `--answered` 빈칸 · `read_handed` | 필요 없어짐 | #377 대상 없음. 코드에 그 인자 없음 |
| 6 | asked 뒤 좁은 재리뷰의 시작 커밋 | 끝남 | #357. `qg_review_state.py:261–291` 이 상태 파일에서 정한다 |
| 8 · 10 · 11 · 12 · 13 · 15 · 18 · 19 | 전에 한 답 · asked_before 락 · 열쇠 겹침 · 승인 기록에 질문 싣기 · 앞 답 빼기 · `## ` 든 답 · 같은 알림 반복 · 「잘못 골랐다」 목록 | 필요 없어짐 | #372(12의 걸음은 #484). 남은 낱말은 부재를 확인하는 테스트뿐 |
| 14 | 판정 전에 목록 파일을 쓰는 것 | 끝남 | `synthesize_findings.py:1027–1029` |
| 16 | 보내기 전 끊김이 「돌아오지 못한 리뷰」 가 되는 것 | 끝남으로 보임(확신 중간) | #357 의 상태 파일. 그 문구가 skills · references · scripts 에 없다. 그 장면은 직접 따라가지 않았다 |
| 17 | result.md 절 이름 · 키 락 | 끝남 | `test_qg_review_state_locks.sh` `lock_qg_file_shape` |
| 20 | 여러 줄 지적을 지휘 기록에 | 끝남 | `qg-review.md:282` |
| 21 | `## 판정` 없는 result.md 의 사유 문장 | 끝남 | `qg-review.md:300` |

### D4 `docs/superpowers/specs/2026-11-22-qg-review-only-design.md`
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 · 5 · 7 · 11 | 답 자리 · 과제 폴더 읽기 · 다른 팀 근거 · 재리뷰의 의도 점검 건너뛰기 | 필요 없어짐 | #372 |
| 2 | 답을 알게 하는 입구 | 필요 없어짐 | 지었다가 #372 가 걷음 |
| 3 · 4 · 6 · 8 · 9 · 10 | 정체 틀린 답 · record 실패 · 로컬 인용 · 링크 거부 줄 · 브랜치 사유 · 「좁게 본다」 | 필요 없어짐 | #377 대상 없음 |
| 12 | 머지 앞 한 바퀴 손 확인 | 끝남 | `end-checks.md` 2 |
| 13 | 격리 설치 손 확인 | 맡은 곳 있음 | #377(`end-checks.md` 3) |
| 14 | asked 뒤 자동 머지 앞 리뷰 | 끝남 | #357 · `qg_review_state.py:252–276` |
| 15 | 합쳐지기 전 막는 지적 목록 | 끝남 | #331 · `findings-pre-merge.yaml` |
| 16 · 17 · 18 · 19 | 게시 검사 · 칸 표지 흉내 · 공유 잠금 · 고정 끝 표지 | 끝남 | #346 · `qg_nonce.py` · `with-suite-lock.sh` |
| 20 | `--iter` 와 `i<N>` 없애기 | **떠 있음**(받지 않기로 정함, 잔재 남음) | → RC7 |

### D5 `docs/superpowers/specs/2026-11-22-qg-security-findings-design.md`
받는 곳 「로드맵 끝의 후속 PR」 에 맞는 PR 을 `all-prs.tsv` 에서 찾지 못했다.
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 | 재지 못할 때 「이 기계가 쓴 고침」 목록 싣기 | **떠 있음** | `leader_seat.py:551–571` → RC8 |
| 2 | 접기 문장에 「확인할 끝이 나왔으면」 조건 | **떠 있음** | `conducting-step-5.md:11` → RC9 |
| 3 | 단언 셋 | 확인 못 함 | 받는 PR 없음 |
| 4 | 작은 것 모음 | **떠 있음**(하나만 확인) | `team_check.py:119` `_SRC_FOREIGN[2]` 의 출력을 재는 테스트가 없다. `test_team_docs.py:277` 은 글자만 본다 → RC10. 나머지는 확인 못 함 |
| 5 | `확인` 줄 심기 막기 | 필요 없어짐(하지 않기로) | `2026-11-29-mail-retire-remote-spawn-design.md:228`(사용자 2026-11-29) |
| 6 | 결과물을 옮긴 로드맵의 출처 | 끝남(글 + 거절 문구) | D12 문서의 b20 · #370 |
| 7 | 출처 검사를 지나가는 두 길 | 끝남(하나는 하지 않기로) | b21 · #370. 덮어쓴 파일 쪽은 PR #497 |
| 8 | 선택 지적 열둘 | **떠 있음**(하나만 확인) | `team_status.py:172` `own_commits` → RC11. 나머지는 확인 못 함 |

### D6 `docs/superpowers/specs/2026-11-22-session-workers-design.md`
E4 로 간 행은 `2026-11-25-team-layout-repairs-design.md` 의 「행 대조 · 다」 로 가렸다.
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 | 도구로 막기 | 끝남(받을 때 거절), 띄울 때 막기는 하지 않기로 | c1 · #370 |
| 2 | 검수 쪽 다섯 | 갈림: 이름 · 시도 번호 끝남(#486), 전문 · 알리기 하지 않기로, REVIEW.md 잇기 · 과제 파일 모드는 맡은 곳 있음 | c2a~c2e · E4 계획 4 |
| 3 | 물음 원문 대조 · 친 말 대조 | 앞은 맡은 곳 있음(E4 계획 4), 뒤는 하지 않기로 | c3a · c3b |
| 4 · 5 | 세션 기록 읽기 · 물러선 답 | 끝남 | c4 · c5 · #427 |
| 6 | 본 실패 · 미리 받은 답 줄 | 끝남 | #486 · `team-files.md:332` |
| 7 | 만나는 자리 셋 | 둘은 끝남(#486), 다시 승인 문장과 일꾼 틀 글은 맡은 곳 있음 | c7 · E4 계획 4 |
| 8 · 9 | 다른 서버의 관문 설정 · 파일 창구 | 끝남 | `conductor-remote.md:25` · `:39–41` |
| 10 | herdr-core 판을 재는 행 | 필요 없어짐 | #453 이 최소 판 검사를 걷음 · `dependencies.md:16` |
| 11 · 12 · 13 · 14 | 끊고 잇기의 담당자 · 새 주소 · 넘겨받은 리더 · 절차서 쪼갤 때의 자리 | 끝남으로 보임(확신 중간) | E2 #341 · #367 · #396 · `conducting-resume.md`. 행마다 대조하지는 않았다 |
| 15 | 로드맵 밖 과제 질문이 한 줄로 합쳐짐 | **떠 있음**(이름만 R5) | CCE R5 범위에 없고 「안 한다: 새 기능」 → RC12 |
| 16 | 시작 고정 비용 재기 | 맡은 곳 있음 | CCE R5 「재측정 비교」 |

### D7 `docs/superpowers/specs/2026-11-24-conductor-qg-review-edges-design.md`
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 | AC22 PR 본문 | 끝남 | #357 |
| 2~7 | R7c 칸 글 · 까닭 7 글 · 제안 고르기 · 닫힌 뒤 커밋 · asked 대상 없음 · 질문 글 다름 | 맡은 곳 있음 | #377 |
| 8 | review-diff 의 `findings-pre-merge.yaml` | 끝남 | `review-diff.sh:258` |
| 9 | ISO 시각 | 필요 없어짐 | #377 |

### D8 `docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md`
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1~6 · 15 | 재분해 표 · 밖 과제 알림 · 기다리는 리더 줄 · 캐시 열쇠 · 술어 셋 · 과제 폴더 없음 · 검수 묶음 줄 | 맡은 곳 있음 | CCE E5 「행 일곱」 |
| 7 | 진입 검사의 작업 방식 skill 이름 걷기 | **떠 있음**(이름만 R5) | RC12. R5 의 「옛 장치 정리」 에 들 수는 있다 |
| 8 | qg 담당자를 세션으로 | **떠 있음**(이름만 R5) | RC12 |
| 9 | 손 절차와 걸음 지시서의 겹침 | **떠 있음**(이름만 R5) | RC13 |
| 10 | 보내는 글 틀 쪼개기 | 맡은 곳 있음 | skill-size-compaction E6(`conductor-dispatch.md`) |
| 11 | qg 절차 파일 쪼개기 | 맡은 곳 있음 | skill-size-compaction E5(`qg-review.md` 나누기) |
| 12 · 13 · 18 | 차례 파서 경로 · 파서 시험 · AC21 셋째 줄 | 끝남(엄한 자리는 그대로 두기로) | 문서 · #396 |
| 14 | AC7 확인 넓히기 | 필요 없어짐(되돌림) | 문서, 사용자 2026-12-09 |
| 16 | AC18 · AC20 · AC35 · AC36 재기와 걸어 보기 | **떠 있음** | 문서 760행 「아직 재지 않음」 → RC14 |
| 17 | 선택지 이름을 줄이지 않는다는 문장 | 맡은 곳 있음 | E4 계획 4. PR #506 이 지휘 문서의 화면 글 지시를 걷고 있어 방향이 부딪칠 수 있다 |
| 19 | `merge_prep.py check` 가 담당자 파일을 믿음 | **떠 있음**(이름만 R5) | RC12. 한계는 `conducting-step-5.md:9` 에 공시 |

### D9 `docs/superpowers/specs/2026-11-24-qg-planted-text-suite-lock-design.md`
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 | 게시 앞 확인 손 확인 | 맡은 곳 있음 | #377(`end-checks.md` 1) |
| 2 | 나머지 새 흐름 손 확인 | 끝남 | `end-checks.md` 5 |
| 3 · 5 · 6 · 7 · 8 · 9 | 잠금 보기 · 겹침 기록 · 지우기 실패 · unittest 탐침 · 락 빈틈 · 게시 목록 쪽 크기 | 맡은 곳 있음 | #377 |
| 4 | 호출 줄 인용 | 절반은 맡은 곳 있음, `--answered` 몫은 필요 없어짐 | #377 |
| 10 | 의도 출처 무해화 | 필요 없어짐 | #372 |

### D10 `docs/superpowers/specs/2026-11-24-test-criteria-rules-design.md`
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 · 2 | E3 계획에서 볼 둘 · 알림 글의 E3 행 | 끝남 | #338 |
| 3 | 알림 글의 E4 행 | 끝남 | test-method-rework E4, 로드맵 닫힘(#406) |

### D11 `docs/superpowers/specs/2026-11-25-prose-guard-devices-design.md`
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 | 평가의 흔들림과 값 재기 | **떠 있음**(평가 케이스를 더할 때만) | D13-4 가 「없음」 으로 다시 넘김 → RC15 |
| 2 | 글자 확인 전환 고르기 | 필요 없어짐 | test-prune 이 평가 케이스를 더하지 않기로 함 |
| 3 | 가짜 응답 도우미 테스트 판정 | 확인 못 함 | `test_security_reviewer_behavior.py` 는 남아 있고 진단 행(`rows.md:3112`)은 있으나 E4 의 최종 판정을 못 찾음 |
| 표 밖 | E3 경로 예약 맞추기 | 필요 없어짐 | 로드맵 닫힘 |

### D12 `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md`
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 | 켜기 · 단순 작업 자리 · `job new` 글 | 맡은 곳 있음 | CCE E5 |
| 2 | 다른 기계의 물러선 답 | **떠 있음**(이름만 R5) | RC12 |
| 3 · 5 | 출처 내용 검사 · 결과 대조 결정 셋 | 맡은 곳 있음 | PR #497 |
| 4 · 6 · 8 · 9 | 머지 전 스위트 대조 | 끝남 | #370 · #427 · #473 · #486 |
| 7 | spec-review 화면 글 두 문장 | 맡은 곳 있음 | obvious-tradeoff E10 |
| 10 · 11 · 12 · 14 | 줄 머리 글 · 글자 그대로 글 · `없음` 처리 · 꼴 틀린 줄 | 맡은 곳 있음 | E4 계획 4(`feature/team-layout-wording`, 열린 PR 없음) |
| 13 | merge-prep.md 세 자리 | 맡은 곳 있음 | 같은 계획. 코드는 그대로다(`merge-prep.md:39` · `:43` · `:51–59`) |

### D13 `docs/superpowers/specs/2026-11-26-test-prune-design.md`
대부분 받는 곳이 「없음 — 다음에 그 파일을 고치는 일」 이다.
| # | 미룬 일 | 가름 | 근거 |
|---|---|---|---|
| 1 | tools/suite 시험 · qg 지적 | **떠 있음** | D2-12 · 14 와 같음 → RC5 |
| 2 | plugin-evals 의 qg 제안 | 확인 못 함 | 제안 내용이 이 문서에 없다 |
| 3 | 러너 버림 알림 · 기준 사본 알림 | **떠 있음** | RC4 |
| 4 | 평가 흔들림 | **떠 있음**(조건부) | RC15 |
| 5 · 6 · 38 | 「둠」 재판정 · 20초 미만 83개 · 함께 돌리기 | 맡은 곳 있음 | #405(5 · 6 은 사용자가 다시 정할 때) |
| 7 | `_r1_save` 의 `$$` | **떠 있음**(병행으로 나눌 때만) | `cases.sh:254` → RC15 |
| 8 | 복사본과 새 원장이 같은지 확인 | **떠 있음**(약함) | `cases.sh:322–411` 에 그 이름의 케이스 없음 → RC15 |
| 9 | `dmc` 를 안 지움 | 끝남 | `cases.sh:708` |
| 10 | 끝난 뒤 다시 재기 | 끝남 | #406 · #405 |
| 11 | test_roadmap_status 의 실패를 삼키는 쓰기 | **떠 있음**(확신 중간) | `test_roadmap_status.sh:2009` 의 양성 대조는 삼키지 않는 쓰기만 본다 → RC16 |
| 12 | `_has_kind` 의 꼴 못 읽은 줄 테스트 | 확인 못 함 | 코드 갈래는 `conductor_ledger.py:1732`. 테스트에서 이름으로 찾지 못했으나 `test_human_gate.sh` 의 장면을 다 읽지 않았다 |
| 13 | test_team_status 의 trap | **떠 있음** | `:9` · `:971` 은 정상 끝만 되돌린다. `:888` 은 `T` 가 바뀐 채 끝날 수 있다 → RC16 |
| 14 | removed-tests 칸 구분자 | **떠 있음**(기계로 읽을 때만) | `docs/removed-tests.md:83` → RC15 |
| 15 | test_agent_color 의 `$2` | **떠 있음** | `plugins/quality-gates/tests/test_agent_color.sh:16` → RC16 |
| 16 | findings_parser Fixture 4 의 깃발 | 거의 끝남 | 같은 사유의 깃발을 Fixture 5b 가 잰다(`:72–75`) |
| 17 · 36 | 판정 표 글 보정 · 셈 착오 | 필요 없어짐 | 닫힌 로드맵의 기록 |
| 18 | entry_safety E6 구성원 하나 | 확인 못 함 | 파일을 열지 않았다 |
| 19 | `visible` 이스케이프 꼴 | 확인 못 함 | 사용자가 「영향 작음」 으로 둠 |
| 20 | `is_registered_wt` 의 `pwd -P` 시험 | 확인 못 함 | 코드는 `review-diff.sh:285–292`, 시험은 읽지 않았다 |
| 21 | test_plain_qg_templates 의 낡은 주석 | **떠 있음** | `:59` → RC17 |
| 22 | test_control_plane 의 `show` 상한 | **떠 있음** | `:481` → RC16 |
| 23 | test_handover_repairs 의 선언 | **떠 있음** | `:2` · `:15` → RC18 |
| 24 | #404 덧붙임 | 끝남 | #435, N18 은 #396 |
| 25 | test_qg_review_readable 의 긴 문장 | 맡은 곳 있음(대부분) | PR #506 이 그 파일의 단언을 줄이고 있다 |
| 26 | test_brief_line_readers 50행의 거르기 | **떠 있음**(좋은 고침 없음) | `:162` → RC15 |
| 27 | test_overdesign_rubric 의 줄 번호 인용 | **떠 있음** | `:158` → RC17 |
| 28 | test_docreview_codex 의 가짜 codex 자리 | **떠 있음** | `:51–54` → RC19 |
| 29 | cases_ask 템플릿 알림 | **떠 있음**(그렇게 부르는 러너 없음) | `:147` → RC15 |
| 30 | `_ASK_UNITS_PY` 상태 공유 | **떠 있음**(조건부) | `:72` → RC15 |
| 31 | test_docreview_codex 의 회차 꼬리표 | **떠 있음** | `:373` · `:511–512` · `:532–544` → RC17 |
| 32 · 33 · 34 | plugin-audit 테스트 셋 | 필요 없어짐 | #403 이 플러그인을 삭제 |
| 35 | copy_of_contract 1b 가 사본 이름 사라짐을 못 잡음 | 확인 못 함 | 1b 를 읽지 않았다 |
| 37 | 이력 주석 | **떠 있음** | `test_dispatch_disposition.sh:219` · `test_copy_of_contract.sh:1166` · `:1196` → RC17 |

## (2) repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "_compare_command — res[\"base_run\"] = \"full\""
    line: 480
    claim: "합친 사본이 실패했는데 실패 이름을 뽑지 못하면 기준 사본을 전부 돌지만 fixed_unmeasured 를 채우지 않는다. 그 길에서는 fixed 가 늘 비어 report 가 재지 않은 것을 「기본 브랜치에만 있는 실패(고쳐짐) 0개」 로 낸다."
    touches: []
    decides: [OQ2]
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/spec-distill/scripts/merge_check.py#_compare_command(478–498) · #report(719–724) · docs/superpowers/specs/2026-11-21-suite-time-cut-design.md#미룸(받는 곳 #324 는 닫힌 PR)"
    fix: "합친 쪽 이름을 뽑지 못한 길에서도 fixed_unmeasured 에 까닭을 넣는다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "_merge_copy · c_orphans"
    line: 1277
    claim: "스위트 대조는 사본마다 임시 폴더 merge-check-<사본>-* 를 git 밖 임시 자리에 만들고 스스로 끝날 때만 지운다. 강제로 죽은 대조가 남긴 폴더를 찾거나 치우는 코드는 plugins/spec-distill/scripts 에 없다. orphans 는 git worktree 만 센다."
    touches: []
    decides: [OQ3]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/merge_check.py#side_tmps(350) · #drop_tmps · conductor_ledger.py#c_orphans(1285–1302) · 이슈 #457 에도 이 항목은 없다"
    fix: "죽은 실행의 merge-check-* 를 목록으로 보이거나 치우는 길을 내거나, 두기로 정한다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC3
    path: "plugins/spec-distill/references/conducting-manual.md"
    anchor: "합친 사본)와 기본 브랜치 사본에서 그 레포의 스위트를 돌려 합친 사본을 먼저 돌리고"
    line: 20
    claim: "손 절차의 스위트 대조 문장은 앞 구절이 두 사본을 다 돈다고 읽히고 뒤에서 실패가 있을 때만 기준을 돈다고 말한다. 그 절약이 테스트 명령 경로의 것이고 탐지 경로는 두 사본을 다 돈다는 구별도 없다. 옛 conducting.md 142행의 문제가 쪼갠 뒤 이 파일에 남았다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "plugins/spec-distill/references/conducting-manual.md#20 · merge_check.py 머리 docstring(21–22) · test_merge_check.sh 장면 20(깨끗한 대조에서 두 사본이 한 번씩 돎)"
    fix: "앞 구절에서 「기본 브랜치 사본에서」 를 빼고 탐지 경로는 두 사본을 다 돈다고 가른다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC4
    path: "tools/suite/run-all.sh"
    anchor: "only_drop \"대상 경로 꼴이 아닌 줄이 있다\" \"$o_bad\""
    line: 213
    claim: "러너가 목록을 버릴 때 합친 쪽 실패 이름 줄을 알림에 그대로 싣는다. 줄 머리에 묶이지 않은 실패 패턴이면 기준 쪽 실패로 읽힐 수 있다(지금 설정에서는 닿지 않는다고 설계가 적음). merge_check.py 는 러너가 목록을 버리고 전부 돈 것을 모른 채 「목록으로 건네 돌렸다」 고만 보고한다(474–477)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "tools/suite/run-all.sh#only_drop(186–213) · merge_check.py#_compare_command(471–477) · test-prune 설계 미룸 3행(받는 곳 없음)"
    fix: "목록 줄 대신 줄 번호를 싣는다. 대조 쪽은 러너가 목록을 따랐는지 모른다고 밝힌다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "tools/suite/test_suite_timing.py"
    anchor: "assertLess(secs[\"pkg/tests/test_b.py\"], 0.25)"
    line: 479
    claim: "tools/suite 시험이 실제 초의 위쪽 문턱(0.25 · 0.65초)에 기대, 기계가 바쁘면 새 실패로 뜰 수 있다. 미룸이 두 번 넘어와 지금은 받는 곳이 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "tools/suite/test_suite_timing.py#479 · #481 · #491 · test-prune 설계 미룸 1행"
    fix: "위쪽 문턱을 넉넉히 늘리거나 상대 비교로 바꾼다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC6
    path: "shared/codex/codex_findings_to_yaml.py"
    anchor: "sys.stdin.buffer.read().decode(\"utf-8\", errors=\"replace\")"
    line: 296
    claim: "codex 출력의 깨진 바이트를 대체 글자로 바꾸고 그 사실을 결과 meta 에 남기지 않는다. 지적 글이 바뀌어 읽혀도 부르는 쪽은 모른다. 설계는 형제 추출기 둘도 같다고 적었다(그 둘은 확인하지 않음)."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "shared/codex/codex_findings_to_yaml.py#296 · #301 · suite-time-cut 설계 미룸(「받을 에픽이 없다」)"
    fix: "대체가 일어났으면 meta 에 한 칸을 남긴다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "--iter · review-i1"
    line: 273
    claim: "반복이 사라진 뒤에도 qg 는 늘 1 인 번호를 나른다. review-diff.sh 의 --iter 와 diff-test-results.py 의 --iter, 파일 이름 i<N> 이고 SKILL.md 에만 review-i1 이 수십 번 나온다. 2026-11-24 에 받지 않기로 정한 잔재다."
    touches: []
    decides: [OQ2]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/quality-gates/scripts/review-diff.sh#4 · #76–103 · shared/test-selection/diff-test-results.py#243 · plugins/spec-distill/scripts/merge_check.py#609 · qg-review-only 설계 미룸 마지막 행"
    fix: "skill-size-compaction E5 가 SKILL.md 를 나눌 때 함께 걷을지 정한다. 따로 하면 같은 글을 두 번 고친다"
    size: 큼
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "plugins/spec-distill/scripts/leader_seat.py"
    anchor: "_foreign_report — 재지 못했으면 빈 목록"
    line: 551
    claim: "남의 고침을 재지 못하면 「이 기계가 쓴 것으로 적힌 고침」 목록이 빈 채로 나간다. 그 보고대로 confirm --confirmed 를 부르면 그 고침이 보이지 않은 채 접힌다. 설계가 후속 PR 로 넘겼으나 그런 PR 을 찾지 못했다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/leader_seat.py#_foreign_report(558–571) · #confirm(622–631) · qg-security-findings 설계 미룸 1행 · 결정 기록 145행"
    fix: "재지 못한 갈래에서 목록을 가르지 못했다고 밝히거나 씀 커밋도 싣는다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC9
    path: "plugins/spec-distill/references/conducting-step-5.md"
    anchor: "사용자가 머지를 정하면 그 출력의 「확인할 끝」 으로"
    line: 11
    claim: "confirm 은 남의 고침도 목록도 없으면 「확인할 남의 고침이 없다」 만 내고 확인할 끝을 내지 않는다. 지시서는 그 끝이 늘 있는 것처럼 --confirmed 를 부르라고 한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/scripts/leader_seat.py#confirm(626–630) · conducting-step-5.md#11"
    fix: "「그 출력에 확인할 끝이 있으면」 을 넣는다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "plugins/spec-distill/scripts/team_check.py"
    anchor: "_SRC_FOREIGN"
    line: 119
    claim: "출처 커밋이 기준 · HEAD 밖이고 기준도 모를 때의 문장(_SRC_FOREIGN[2])이 실제로 나오는지 재는 테스트가 없다. 문서와 글자가 같은지만 본다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "team_check.py#354–363 · test_team_docs.py#277 · test_team_write.sh#1031 · #2006(앞 두 문장만 잰다)"
    fix: "기준을 모르는 장면 하나를 더하거나 두기로 정한다"
    size: 작음
    held_by: "없음(같은 파일을 PR #497 이 고치는 중)"
    확신: 중간
  - id: RC11
    path: "plugins/spec-distill/scripts/team_status.py"
    anchor: "def own_commits"
    line: 172
    claim: "own_commits 는 테스트만 부른다. plugins · shared · tools 를 이름으로 찾아 부르는 곳이 test_leader_seat.py 두 줄뿐이다. 제품 코드는 split_edits 를 바로 쓴다."
    touches: []
    decides: [OQ1]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_leader_seat.py#146 · #151 · leader_seat.py#557 · #649"
    fix: "지우고 테스트는 split_edits 의 뒤쪽을 보게 한다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### R5 — 이전 · 재측정"
    line: 136
    claim: "끝난 설계 셋이 받는 곳을 R5 로 적은 다섯이 R5 범위에 없다. 로드맵 밖 과제 질문 합쳐짐 · 진입 검사의 skill 이름 걷기 · qg 담당자를 세션으로 · merge_prep check 가 담당자 파일을 믿는 것 · 다른 기계의 물러선 답이다. R5 는 「안 한다: 새 기능」 이라 그대로면 사라진다. 경로 예약에는 이미 없는 conductor_mail.py 도 있다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "roadmap.md#R5(138 · 142) · session-workers 설계 393행 · leader-step-guides 설계 529 · 530 · 541행 · team-layout-repairs 설계 미룸 2행"
    fix: "R5 범위에 올릴 것과 버릴 것을 사용자에게 한 번에 묻고 재분해로 적는다"
    size: 작음
    held_by: "없음(PR #507 은 앞으로 미루는 것의 받는 곳을 강제한다. 이 다섯을 다루는지는 확인하지 못했다)"
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/references/conducting-manual.md"
    anchor: "8. **머지 전 확인.**"
    line: 18
    claim: "손 절차가 걸음 지시서와 같은 규칙을 거의 같은 문장으로 두 벌 갖는다(머지 하나씩 · 머지 큐 · 쌓인 PR 등). 설계는 겹침을 17~28% 로 쟀고 줄이는 일을 R5 로 넘겼으나 R5 범위에 없다."
    touches: []
    decides: [OQ2]
    kind: 중복
    harm: 중간
    evidence: "conducting-manual.md#23–25 와 conducting-step-5.md#10 · #12–13 · leader-step-guides 설계 531행"
    fix: "손 절차를 남길지 먼저 정하고, 남기면 걸음 지시서를 가리키게 줄인다"
    size: 중간
    held_by: "없음(PR #506 · #507 이 같은 파일들을 고치는 중)"
    확신: 높음
  - id: RC14
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "AC18 · AC20 · AC36 은 머지 뒤 새 세션에서 잰다(아직 재지 않음)"
    line: 760
    claim: "E2 의 목표였던 「비우고 이은 리더가 지휘를 장악하는가」 를 재는 걸어 보기(AC18 · AC20 · AC36)를 쟀다는 기록이 없다. 받는 곳 E2 의 계획 넷은 모두 머지됐다. AC35 도 결과를 찾지 못했다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "그 문서 538행 · 760행 · 902행 · 907행. 로드맵 폴더에서 그 AC 를 말하는 파일은 PR 367 리뷰 하나뿐"
    fix: "R5 재측정에 올리거나 재지 않기로 정한다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC15
    path: "docs/superpowers/specs/2026-11-26-test-prune-design.md"
    anchor: "## 미룸"
    line: 258
    claim: "조건이 와야 문제가 되는 떠 있는 항목 여덟이다. 평가 흔들림 재기 · cases.sh:254 의 $$ · 복사본과 새 원장의 같음 확인 · removed-tests.md:83 구분자 · test_brief_line_readers.py:162 거르기 · cases_ask.sh:147 알림 · cases_ask.sh:72 상태 공유, 그리고 D11 의 같은 평가 행이다. 지금 판정을 그르치는 것은 없다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 낮음
    evidence: "shared/tests/fixtures/docreview/cases.sh#_r1_save · cases_ask.sh#ask_units_ready · #ask_prep_template_on · 설계 265 · 268 · 269 · 275 · 287 · 290 · 291행"
    fix: "버림으로 한 번에 정하거나 그 자리 주석 한 줄로 조건만 남긴다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC16
    path: "plugins/spec-distill/tests/test_control_plane.sh"
    anchor: "out=\"$(show)\""
    line: 481
    claim: "테스트의 약한 자리 넷이다. ① 파이프 상태 파일을 두고 show 를 시간 상한 없이 불러, 회귀가 나면 실패 대신 멈춘다. ② test_roadmap_status.sh 의 읽기 전용 행동 검사는 실패를 삼키는 쓰기를 못 잡는다. ③ test_team_status.sh:888 이 중간에 끝나면 바깥 임시 폴더가 남는다. ④ quality-gates 의 test_agent_color.sh:16 은 color 줄의 둘째 낱말만 봐 뒤에 글이 붙어도 지나간다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "test_control_plane.sh#476–483(바로 위 statusline 은 timed 15 로 감쌈) · test_roadmap_status.sh#2009–2010 · test_team_status.sh#9 · #888 · #971 · plugins/quality-gates/tests/test_agent_color.sh#16"
    fix: "① timed 15 로 감싼다 ② 실패를 삼키는 변이를 더한다 ③ trap 이 처음 폴더를 지우게 한다 ④ 줄 전체를 견준다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC17
    path: "shared/tests/test_dispatch_disposition.sh"
    anchor: "spec-distill/CHANGELOG.md:1197-1198 의 실패"
    line: 102
    claim: "테스트 주석의 낡은 인용과 이력 꼬리표다. 줄 번호 인용이 틀린 곳: 이 파일 102(CHANGELOG 1197 은 지금 8.16.0 머리) · 172(artifact-critique/SKILL.md:194 는 지금 290 · 308 쪽) · 261(proceed-gate.md:34-41 은 지금 55 쪽), test_overdesign_rubric.sh:158(47-57 은 지금 41–49), test_brief_review_meta.sh:56(SKILL.md:359 는 지금 615), test_copy_of_contract.sh:1164(CLAUDE.md:48 — 지금 CLAUDE.md 에 그 규칙이 없다). 이력 꼬리표: 이 파일 219 · test_copy_of_contract.sh:1166 · 1196 · test_docreview_codex.sh:373 · 511–512 · 532–544. test_plain_qg_templates.sh:59 는 칸 행의 글자를 case_gate_rows_one_pass 가 잰다고 하나 그쪽은 선택지 낱말로 잰다."
    touches: []
    decides: [OQ1, OQ2]
    kind: 틀린정보
    harm: 낮음
    evidence: "각 자리와 대상 파일을 대조함 · plugins/quality-gates/tests/test_e2e_docs.sh#case_gate_rows_one_pass(338–359)"
    fix: "줄 번호를 제목이나 문장 인용으로 바꾸고 회차 꼬리표를 뺀다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC18
    path: "plugins/spec-distill/tests/test_handover_repairs.sh"
    anchor: "FILES=( … plugins/spec-distill/scripts/build_brief_bundle.py"
    line: 15
    claim: "guards 선언(2행)과 FILES 가 build_brief_bundle.py 를 지킨다고 하나 본문은 그 파일을 읽지 않는다. 그 파일을 고친 사람이 이 테스트가 지킨다고 잘못 안다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "test_handover_repairs.sh 전문을 읽음(그 이름은 2행과 15행에만 있다)"
    fix: "두 자리에서 그 경로를 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC19
    path: "shared/tests/test_docreview_codex.sh"
    anchor: "ln -sf \"$FX/codex-stub.sh\" \"$TMPD/binstub/codex\""
    line: 52
    claim: "가짜 codex 자리를 만드는 mkdir · ln 이 실패해도 멈추지 않는다(set -e 없음). 실패하면 뒤 실행이 PATH 의 실제 codex 를 부를 수 있다. 머리 주석은 실제 codex 를 절대 부르지 않는다고 약속한다. 설계는 이 파일을 고칠 때 가장 먼저 하라고 적었다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "shared/tests/test_docreview_codex.sh#4–5 · #15 · #50–54 · test-prune 설계 289행"
    fix: "두 줄 뒤에 || exit 1 을 붙인다"
    size: 한줄
    held_by: "없음"
    확신: 높음
unanswered: "선택 지적 목록이 PR 본문에만 있는 행(D2-14 · D5-3 · D5-4 일부 · D5-8 일부 · D13-2)은 레포 글로 가르지 못했다"
```

## 못 본 것
- **PR 본문**: #324 · #327 · #330 의 본문은 받은 자료에 없다. 거기에만 적힌 선택 지적은 항목별로 가르지 못했다.
- **PR #507 의 설계문서와 `deferrals.md`**: 이 브랜치에 없다. single-spec-conductor E1 범위에 「이미 묻힌 15줄 정리(§4)」 가 있고 PR 본문에 「받는 곳이 없는 9개를 정한다」 가 남아 있다. 그 15줄이 위 「떠 있음」 과 겹치는지 확인하지 못했다. 고치기 전에 그 브랜치의 §4 를 먼저 봐야 한다.
- **D1**: 대부분 그 문서가 행마다 적은 결과를 옮겼다. 코드로 다시 본 것은 6 · 13 · 19 뿐이다.
- **D6 의 11~14, D3 의 16**: 에픽 머지와 관련 파일까지만 봤다.
- **D13 의 12 · 18 · 19 · 20 · 35, D11 의 3**: 해당 테스트나 최종 판정을 끝까지 읽지 않았다.
- 실행이 필요한 것(문턱의 흔들림 · 남은 임시 폴더의 실제 수)은 재지 않았다.

## 이 구역 한눈에
- 큰 항목은 대부분 끝났거나 맡은 곳이 있고, 의도 점검(#372)과 plugin-audit(#403)이 걷히며 대상이 사라진 것도 많다. 떠 있는 것은 작은 것 위주다.
- 먼저 볼 것은 RC19(실제 codex 를 부를 수 있음) · RC1(재지 않은 것을 0개로 보고) · RC12(R5 라고 적혔으나 R5 범위에 없는 다섯) · RC14(E2 의 걸어 보기 기록 없음)다.
- 떠 있게 된 까닭은 받는 곳 칸이다. 「다음에 그 파일을 고치는 일」 · 「로드맵 끝의 후속 PR」 · 닫힌 PR 번호 · 범위에 없는 에픽 이름이었다. 앞으로의 것은 PR #507 이 막으려 하고, 이미 쌓인 것은 한 번에 정해야 한다.
~~~~

### 조사 37 — repo-researcher · R1 · 묶음 2
~~~~
# `## 미룸` 조사 결과 — deferral-4 (설계문서 23개, 절을 모두 읽음)

경로의 기준은 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이다. 설계문서는 `docs/superpowers/specs/` 아래에 있다. 도구가 Read · Grep · Glob 뿐이라 테스트 실행 · git · GitHub 조회는 하지 않았다. 「끝남」 가운데 근거가 PR 번호뿐인 행은 `all-prs.tsv` 의 머지 표시까지만 본 것이다. 코드로 본 행에는 자리를 적었다.

로드맵 줄임말은 이렇다.
- **경제** = `2026-11-14-conductor-context-economy-brief`
- **글** = `2026-11-29-obvious-tradeoff-text-brief`
- **qg** = `2026-12-07-qg-rethink-brief`
- **보드** = `2026-12-06-artifact-dashboard-brief`

## 1. 표

### D1 `2026-11-29-mail-retire-remote-spawn-design.md` (받는 곳은 모두 경제 R5)
R5 는 아직 살아 있다. 그러나 R5 의 범위 글과 경로 예약에 이 여섯과 `conductor-remote.md` 가 없고, 「안 한다」 갈래에 「새 기능」이 있다. 그래서 여섯 모두 「떠 있음(R5 로 적혔으나 R5 글에 없음)」 으로 갈랐다 → RC1 · RC2 · RC3.

| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 서버 붙은 환경에서 재고 「돌려 보지 않았다」 줄 고치기 | 떠 있음 | 줄이 `conductor-remote.md` 3행에 그대로 있다 |
| 맞추기가 `hc ls` 에 안 뜨는 다른 서버 담당자 줄을 지우라 할 수 있음 | 떠 있음 | `conducting-step-1.md` 「세션 담당자의 원천」 |
| 세션 꼬리의 team 형식 멈춤 문장이 다른 서버 담당자에게도 감 | 떠 있음 | `conductor-dispatch.md` 129행, 예외 없음 |
| 둘째 이후 물음 파일을 그 서버에서 찾는 명령 없음 | 떠 있음 | `conductor-remote.md` `## 파일이 닿는 길` |
| 거둔 뒤 담당자가 쓴 파일 · 상태 루트 · 브랜치가 남음 | 떠 있음 | 같은 파일 `## 적기와 거두기` 3 「리더가 쓴 그 경로들뿐」 |
| 그 서버의 같은 이름 낡은 로컬 브랜치면 틀린 커밋에서 worktree | 떠 있음 | 같은 파일 `## 띄우기 전 확인과 멈춤` 6 |

### D2 `2026-11-30-guideline-single-source-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| `test_plain_language_block.sh` 지침 문장 확인 정리 | 필요 없어짐 | 파일이 없다. #459 가 지침을 걷었다 |
| `token_boundary.py` 측정 본체 · README | 맡은 곳 있음 | 글 E7(파일은 남아 있다) |
| 「규칙 블록」 부름말 | 끝남 | CHANGELOG 밖에는 `test_plain_qg_templates.sh:41` 의 단언 이름 하나뿐이다 |
| AC13 스위트 대조 | 끝남(PR 머지 표시까지만) | #368 |

### D3 `2026-11-30-handoff-compact-placement-design.md` (뒤 여섯의 받는 곳은 번호 없는 「후속 이슈」)
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| AC5 로드맵 머지 뒤 `/compact` 두 줄 | 필요 없어짐 | #386 · #385 |
| 격리 설치 걸어 보기(사용자 손) | 확인 못 함 | #369 머지. 했는지 기록을 찾지 못했다 |
| intent-sync 선택지 괄호 「아래 표 ③/④」 | 끝남 | 그 글이 없다(#475 가 다시 씀) |
| 미커밋 갈래의 시점 · `git commit` 실패 말 | 끝남 | `intent-sync/SKILL.md` 329행 「게이트 앞 글에는 적지 못한다」, 347행 |
| spec-commit 펜스의 논리 경로(/var) 경우 | 떠 있음(테스트만) | `path-inside` 는 cwd 접두를 푼다. 그 칸의 테스트는 못 찾았다 → RC12 |
| context-commit 「이미 커밋됨」 판결 | 끝남 | `finishing.md` 676–678행 `done_note` |
| 낡은 글 「다음 세션 첫 턴」(README · seed-input · 템플릿) | 끝남 | 그 자리들에 남지 않았다 |
| finishing 끝내기 커밋의 죽은 「나눈 일이면」 조건 | 떠 있음 | `finishing.md` 607행 → RC11 |
| 기본 브랜치에서 spec 승인은 늘 REFUSED | 필요 없어짐 | 동작은 그대로다(`spec-review/SKILL.md` 906행). intent-sync · finishing 도 같은 규칙이라 레포 공통 동작이 됐다. 뒤집은 결정을 본 것은 아니고 내 읽기다 |

### D4 `2026-11-30-legacy-names-law1-word-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| AC5 removed-tests 의 PR 번호 | 끝남 | `docs/removed-tests.md` 151–162행 「PR #366」 |
| AC7 Law1 낱말 | 필요 없어짐 | 대상이 #390 으로 사라졌다 |
| AC8 스위트 대조 | 끝남(PR 머지 표시까지만) | #366 |

### D5 · D22
`2026-11-30-merge-continue-conducting-design.md` 와 `2026-12-19-issue-337-closing-accounts-design.md` 는 미룬 것이 없다.

### D6 `2026-12-01-issue-337-security-repairs-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| ③ `check_verbatim_coverage` 기록 읽기의 링크 틈 | 필요 없어짐 | 그 절이 처분(하지 않음)으로 닫았다 |

### D7 `2026-12-03-choice-description-cleanup-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 「추천이 있는 질문은 질문 창만 보고…」 근거 자리 | 필요 없어짐 | #459 |
| `reviewing-document.md` · `e2e.md` 그 밖의 화면 글 | 맡은 곳 있음 | #484 로 일부 끝남. 나머지는 글 E10 · E11 |
| `tools/plain-language/` 남은 기준 · 재는 수단 | 맡은 곳 있음 | 글 E7 |
| AC12 손 확인 | 확인 못 함 | #391 머지 |
| AC14 스위트 대조 | 끝남(PR 머지 표시까지만) | #391 |
| 「그만둠」 · 「머지」 권함 단언 둘 | 맡은 곳 있음 | 글 E7 「E2 가 넘긴 테스트 단언 둘」. `test_ledger_wiring.sh:39` · `test_finish_pr_merge.sh:38` 에 남아 있다 |
| 부재 리터럴 「꼬리를 더해도 되는 두 경우」 | 맡은 곳 있음 | 글 E7 경로 예약. `test_epic_conductor_skill.sh:125` |
| 설계 글자 | 끝남 | #391(설계문서가 고쳤다고 적음) |

### D8 `2026-12-03-drop-compact-suggestions-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 표지 「다음 세션 줄 — ①/② 공통」 | 끝남(PR 머지 표시까지만) | #381 → #462 |
| 에픽 승인 줄을 안 남김 | 끝남 | #382 → #471. `spec-review/SKILL.md` 의 `roadmap-approval` 펜스 |

### D9 `2026-12-05-issue-337-prose-repairs-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| RC29 · 32 · 33 · 40 · 73 · 74 · 75 · 76 · 106 · 111 · 118 · 119 | 필요 없어짐 | 절 안에서 처분으로 닫음 |
| RC195 | 끝남 | 이미 고침(2adef62b1) |
| RC43 `N1a·N1b·N2` 꼬리표 | 끝남. 한 자리 남음 | #472. 템플릿 136행에 「(N2)」 → RC13 |
| RC100 `blob_rc == 2` 괄호 | 끝남(글이 있는 것만 봄) | #472. `reviewing-brief/SKILL.md` 335–339행 |
| RC104 `disableAllHooks` 설명 | 끝남 | project-init `README.md:98` · `switches.md:13` 이 같은 글 |

### D10 `2026-12-05-issue-337-test-locks-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 266-3 | 필요 없어짐 | 대상 사라짐(#390) |
| RC62 · RC63 · 266-19 | 끝남 | #368 · #359 · 99d7bb051 |
| RC91 · RC93–97 | 필요 없어짐 | 처분으로 닫음 |
| RC36 `test_legacy_names.py` 따옴표 빈 값 | 필요 없어짐 | D21 에서 「하지 않는다」 |

### D11 `2026-12-05-screen-text-reduce-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 네이티브 점검이 짚은 것(판 숫자 · 이력 · 대문자 · 설계 해설) | 맡은 곳 있음(간접) | 글 E4 묶음의 넘기는 것 「네이티브 점검 결과 — E6 · E7 이 읽는다」. 「고친다」 는 말은 E6 범위에 없다 |
| 나머지 skill 폴더 점검 | 맡은 곳 있음 | 글 E7 범위에 명시 |
| 판 바뀜을 알아채는 수단 | 맡은 곳 있음(약함) | 설계는 E7 로 보냈으나 E7 범위에 이 구절은 없다 |
| 옮기다 조건이 빠지는지 재기 | 맡은 곳 있음 | 글 E7 |
| 스크립트 화면 글 길이 | 필요 없어짐 | 「하지 않음」 결정 |
| 네이티브와 겹치는 규칙 찾기 | 맡은 곳 있음 | 글 E6 범위에 명시 |
| 담당자가 리뷰 상태 파일을 고치는 것 | 끝남(공시로 닫음) | spec-distill `README.md:437` |
| 손 확인 셋 | 맡은 곳 있음 | 글 E7 「E4 의 셋」 |

### D12 `2026-12-05-structured-text-guideline-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 모델이 고친 지침을 따르는지 보기 | 맡은 곳 있음 | 글 E7 「E5 의 하나」. 볼 지침 자체는 #459 가 걷었다 |
| 스크립트 화면 글 | 필요 없어짐 | 「하지 않음」 |

### D13 `2026-12-06-model-routing-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 머리 `[spec-distill]` · 출처 줄 새기 | 끝남 | #429. `shared/settings` 에 그 글자가 없다 |
| 사용자 설정에 머리말 없음 | 끝남 | `repo_defaults.py` `read_user_file` |
| 레포 밖 출처 라벨 / 등급 모듈 중복 / 문서 codex 러너가 알림 없이 `-p` 뺌 / `codex_profile 을 읽지 못해` 줄 보이기 / 없는 프로필 이름 | 끝남(PR 머지 표시까지만) | #429 |
| `HOME` 없음 예외 | 끝남 | `user_settings_path` |
| `-` 로 시작하는 값 | 끝남 | `_user_layer_value` 의 정규식 |
| 락의 틈 여럿(ConductorModelSection 포함) | 떠 있음 | → RC14 |
| 옛 키 부재 확인 합치기 | 끝남 | #415 |
| `team_layout.py check` 가 `team_check` 를 못 찾음 | 끝남 | #418 → #425. `team_layout.py` 288–302행 |
| 사용자 설정을 열 수 없는 갈래 · `CLAUDE_CONFIG_DIR` 고정 | 떠 있음(앞의 것). 뒤의 것은 확인 못 함 | → RC15 |

### D14 `2026-12-08-intent-sync-rethink-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| seed 읽기 걷기 · 옛 절차를 말하는 shared 글 | 맡은 곳 있음 | #487 |
| 다른 skill 의 셸 블록 | 맡은 곳 있음 | #400 |
| 기록 갈래의 작은 것 모든 행(스크립트 · 경로 · 테스트 · 글 · 리뷰마다) | 맡은 곳 있음 | #488 |
| 사람이 답하는 한 번(AC14) | 확인 못 함 | PR #475 Test Plan. 머지됐고 결과 기록은 찾지 못했다 |
| brief 문법이 펜스 안을 앵커로 읽음 | 맡은 곳 있음 | #489 |
| `test_request_framing_entry.sh` = 5 단언 | 맡은 곳 있음 | #490 |

### D15 `2026-12-08-qg-generated-files-design.md`
E4 는 다섯을 재려 했으나 정하지 못했다. `replay-results.md` 305행이 「E5 가 받을지 · 새 에픽으로 둘지 · 하지 않을지는 E5 설계의 첫 걸음에서 사용자와 정한다」 고 넘겼다. qg E4 · E5 의 범위 글에는 여섯 모두 없다 → RC4.

| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 기준 커밋 내용으로 생성 파일 가리기 / 입력 묶음 / 크기 숫자 셋 / 해시 lock 파일 / 묶음 수 상한 | 맡은 곳 있음(약함) | `replay-results.md` 265–269 · 305행 |
| 재비판에 뺀 파일 목록과 diff 경로 넘기기 | 떠 있음 | 설계는 E5 로 보냈으나 위 넘김 다섯에도 E5 범위에도 없다 |

### D16 `2026-12-09-hc-workspace-convention-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| #393 정리 | 끝남 | #446 |
| 이 Mac 을 뿌리로 옮기기(AC19) | 떠 있음 | 이 레포가 아직 `~/Downloads/devbrew` 에 있다. 뿌리 키는 못 봤다 → RC16 |
| `get_root` 절대경로 확인 | 떠 있음 | 코드 그대로 → RC5 |
| `admin_name` 구분 · 경고 문구 | 떠 있음 | → RC6 |
| `drop_copy` 안내 · docstring | 떠 있음 | → RC7 |
| 원격 접속 실패 구분 / `ws_record` rc / `collect` 사유 | 떠 있음 | → RC8 · RC9 |
| 시험 빈 곳 · 시험 품질(두 행) | 떠 있음 | → RC17 |
| 주석 · 약속 문서 사실 맞추기 | 떠 있음(시간 수치는 적혀 있음) | → RC5 · RC18 |

「후속 PR」 일곱 행은 번호 없이 남았다. 이슈 #457 은 다른 목록이라 이 일곱이 들어 있지 않다.

### D17 `2026-12-09-roadmap-unsettled-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| agent 도구 목록 풀기 | 맡은 곳 있음 | #430 |
| AC11 `Closes #424` | 끝남(PR 머지 표시까지만) | #436 |
| 작은 지적: 로드맵 안 막힘이 풀렸는데 재분해가 빠질 때 | 떠 있음 | → RC10 |
| 작은 지적: 「준비된 다음 에픽」 셈 | 떠 있음 | → RC10 |
| 작은 지적: 테스트 범위 세 항목 꼴 · team 걸음표 문면 · 손 절차의 건너뛴 이유 자리 · 레포 밖 도구 RC 경로 | 확인 못 함 | 본문이 PR #436 에만 있다. 받는 이슈 · 에픽은 찾지 못했다 |

### D18 `2026-12-09-tmp-cleanup-leaks-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 이미 쌓인 것 정리(사용자 확인 뒤) | 확인 못 함 | 기계 상태를 볼 도구가 없다. OQ3 에 닿는다 |
| 자리 통일 · 읽기 화면에 보이기 | 끝남 | #447. `workspace.py` `list` 와 `nested_in` 칸 |
| 중첩 금지 | 필요 없어짐 | 뒤에 정한 모양은 막지 않고 보이는 것이다. `conducting-step-3.md` 는 격리 세션의 안쪽 worktree 를 허용한다 |

### D19 `2026-12-10-drop-writing-guideline-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 실제 화면에서 넷 보기 | 맡은 곳 있음 | 글 E7 |
| 남은 측정 도구 · `test_window_phrases.sh` | 맡은 곳 있음 | 글 E7 |
| `redecompose.md` 「다음 할 일을 말하고(기본 하나…)」 | 맡은 곳 있음 | 글 E10. 133행에 남아 있고, #506 본문에 이 문장을 고친다는 말은 없다 |
| 「배경을 먼저 쉬운 말로 쓰고」 | 맡은 곳 있음 | 글 E8, PR #506(열림) |
| docreview agent 셋 「내부 번호 없이 쉬운 말로」 | 맡은 곳 있음 | 글 E10. `shared/docreview/agents/*` 에 남아 있다 |
| E4 계획의 규칙 파일 가리킴 / 「공통 지침」 자리 / 통합 리뷰 자리(세 행) | 필요 없어짐 | E4 가 #484 로 머지됐다. 고칠 대상이 지난 계획 · 설계다 |
| 「줄일 때의 규칙 넷」 앞머리 인용과 그 단언 | 끝남 | 「낸 원문은 고치지 않는다」 가 plugins · shared · tools 에 없다 |
| 「내부 기호는 괄호에만」 · `## 보이기` | 맡은 곳 있음 | PR #506 |
| `token_boundary.py` `--base` 도움말 | 맡은 곳 있음 | 글 E7 |
| 「AC7(양성)」 라벨 · 지나는 파일 없는 갈래 | 맡은 곳 있음 | 글 E10. `test_plain_gate_templates.sh` 58–64행, `test_skill_reference_pointers.sh` 293–297행 |

### D20 `2026-12-10-lookout-status-board-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 목표 절 / 짧은 이름 / 구조 그림 / 기준별 상태 | 맡은 곳 있음 | 보드 E3 「문서 약속 넷」 |
| 스펙 · 묶음 · 로드맵의 빈 칸(세 행) | 맡은 곳 있음 | 보드 E3 「빈 칸 여섯」 |
| 받는 것 · 넘기는 것을 읽기 좋은 꼴로 | 떠 있음(E3 로 적혔으나 E3 글에 없음) | → RC19 |
| team 형식 보이기 / 태스크 진행 / 여러 머신 | 맡은 곳 있음 | #450 / #456 / #451 |
| herdr 설치 / 화면 답 / 모델 · 강도 견주기 | 맡은 곳 있음 | 보드 E2 / E4 / E5 |
| GitHub 질의 실패 브랜치 / 머지 수 초과 / 옛 질문 창 | 맡은 곳 있음 | 보드 E1, PR #495(열림). 앞의 둘은 본문에서 봤다. 셋째는 #495 를 407행 중 204행까지만 읽어 못 봤다 |
| `.git` 읽기 · 본문 상한 | 맡은 곳 있음 | 보드 E1 계획 3 |

### D21 `2026-12-12-issue-337-script-repairs-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| RC26 · 27 · 30 · 35 · 36 · 77 · 82 · 84 · 86 · 87 · 98 · 112 · 120 · 121 · 123 | 필요 없어짐 | 「하지 않는다」 로 닫음 |
| RC108 · 109 · 110 · 117 / RC34 | 필요 없어짐 | 대상 사라짐(#403 / #372) |
| RC198 | 끝남 | #440 |

### D23 `2026-12-19-session-notice-delivery-design.md`
| 미룬 일 | 가름 | 근거 |
|---|---|---|
| 인용 근거 / 권한 갈래 답장 실측 / 위험 목록 / 확인 출처 | 맡은 곳 있음 | 넷 다 #492 |

## 2. repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conductor-remote.md"
    anchor: "이 파일은 서버가 붙은 환경에서 돌려 보지 않았다"
    line: 3
    claim: "다른 서버 길의 미룬 일 여섯을 설계가 R5 로 보냈다. R5 의 범위 글과 경로 예약은 이 일도 이 파일도 싣지 않는다. 남은 틈은 재 보지 않은 것, 둘째 이후 물음 파일을 찾는 명령 없음, 담당자가 쓴 파일 · 상태 루트 · 브랜치가 거둔 뒤 남음, 시작 묶음을 돌리지 않는 담당자에게도 가는 멈춤 문장이다(나머지 둘은 RC2 · RC3)."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md 의 R5 블록 · docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md#미룸 · conductor-dispatch.md 129행"
    fix: "R5 범위에 넣거나 이슈로 옮긴다"
    size: 작음
    held_by: "없음(설계는 R5 를 댄다)"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/references/conducting-step-1.md"
    anchor: "표에 있는데 원천에 없는 줄은 지우고 그 일의 결과 파일이 있는지 본다"
    line: 8
    claim: "원천은 하니스 목록과 `hc ls` 의 내 자식 둘이다. 다른 서버 담당자가 `hc ls` 에 뜨지 않는다면 도는 담당자의 줄을 지우게 된다. 같은 불릿의 다른 서버 예외는 결과 파일을 가져오는 일만 말하고 줄 지우기는 말하지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md#미룸 둘째 행. 다른 서버 자식이 `hc ls` 에 뜨는지는 아무도 재지 않았다"
    fix: "worktree 칸이 `<서버>:<경로>` 인 줄은 지우지 않고 알리게 한다"
    size: 한줄
    held_by: "없음(설계는 R5 를 댄다)"
    확신: 낮음
  - id: RC3
    path: "plugins/spec-distill/references/conductor-remote.md"
    anchor: "git worktree add <그 서버의 worktree> <브랜치>"
    line: 30
    claim: "걸음 4 는 그 서버가 받아 온 브랜치 끝을 확인한다. 걸음 6 은 브랜치 이름으로 worktree 를 만들어, 그 서버에 같은 이름의 낡은 로컬 브랜치가 있으면 확인한 끝이 아닌 커밋에서 시작한다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 `## 띄우기 전 확인과 멈춤` 4 · 설계문서 미룸 여섯째 행(담당자의 ff 맞추기가 메운다고 적음)"
    fix: "만든 뒤 HEAD 가 확인한 커밋인지 한 번 본다"
    size: 한줄
    held_by: "없음(설계는 R5 를 댄다)"
    확신: 중간
  - id: RC4
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md"
    anchor: "E5 블록의 범위"
    line: 0
    claim: "E1 이 미룬 여섯 가운데 다섯은 E4 결과 문서가 E5 설계의 첫 걸음으로 넘겼지만 E5 범위 글에는 없다. 여섯째(재비판에 뺀 파일 목록 넘기기)는 그 다섯에도 들지 않는다. 지금도 재비판은 문서 경로를 뺀 diff 만 받는다."
    touches: []
    decides: [OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "같은 폴더 replay-results.md 305행 「E1 이 넘긴 다섯 줄」 · docs/superpowers/specs/2026-12-08-qg-generated-files-design.md#미룸 · plugins/quality-gates/skills/quality-pipeline/SKILL.md 313행"
    fix: "E5 범위에 여섯을 한 줄로 적거나 이슈로 옮긴다"
    size: 한줄
    held_by: "qg 로드맵 E5(다섯만, 결과 문서를 통해)"
    확신: 중간
  - id: RC5
    path: "shared/workspace/workspace-convention.md"
    anchor: "| `root [--on <서버>]` | 뿌리를 절대경로로 낸다. |"
    line: 20
    claim: "`get_root` 는 git 설정 값을 확인도 풀이도 하지 않고 그대로 낸다. 손으로 적은 `~/workspace` 나 상대경로면 절대경로가 아닌 값이 나오고, 목록은 「뿌리 폴더가 없다」 로 읽는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "shared/workspace/workspace.py#get_root (129–140행) · #_repos_under. `set-root` 만 절대경로로 바꾼다"
    fix: "`get_root` 에서 절대경로가 아니면 사유와 함께 실패로 낸다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC6
    path: "plugins/spec-distill/scripts/owner_record.py"
    anchor: "관리 이름을 잡지 못해 경로로 짐작한다"
    line: 30
    claim: "이름을 못 잡았을 때의 경고가 「주인 기록을 지우지 못했다 — 계속한다: …경로로 짐작한다」 로 나온다. 아직 지우기를 해 보기 전이고 뒤의 짐작이 성공할 수 있어 틀린 말이 된다. git 읽기 실패와 「맨 위 아님」 은 둘 다 None 이라 갈리지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "owner_record.py#_warn · shared/workspace/workspace.py#admin_name (307–310행)"
    fix: "이 자리 전용 문구를 쓰고 `admin_name` 이 실패 사유를 함께 낸다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "일회용 사본을 git 으로 지우지 못해 폴더만 지웠다"
    line: 266
    claim: "`rmtree(ignore_errors=True)` 뒤 폴더가 남았는지 보지 않고 「폴더만 지웠다」 고 말하며 prune 을 안내한다. docstring 의 「rmtree 뒤 prune」 도 사실이 아니다 — 함수는 prune 을 하지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "merge_check.py#drop_copy 257–269행. 바로 아래 줄은 `not d.exists()` 를 확인한다"
    fix: "폴더가 남았으면 남았다고 알리고, prune 안내는 지웠을 때만 낸다. docstring 을 고친다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "plugins/spec-distill/references/conductor-remote.md"
    anchor: "레포가 아니면(명령이 실패하면) 그 자리에 받아 올지 사용자에게 한 번 묻는다"
    line: 24
    claim: "`hc exec … rev-parse` 가 실패하면 모두 「레포가 아니다」 로 읽고 clone 할지 묻는다. 서버 접속 실패도 같은 길로 가서 사용자에게 틀린 까닭으로 묻게 된다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md#미룸 297행 · 대조: workspace.py#_origin_of 는 「not a git repository」 만 레포 아님으로 센다"
    fix: "「not a git repository」 일 때만 묻고, 그 밖의 실패는 사유를 알리고 멈춘다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC9
    path: "shared/workspace/workspace.py"
    anchor: "except OSError: here = None"
    line: 1010
    claim: "뿌리가 없고 지금 폴더도 읽지 못하면 `collect` 가 까닭 없이 빈 목록을 낸다. 같은 뿌리의 틈이 `qg-worktree.sh` `ws_record` 에도 있다 — 하위 명령이 아무 글 없이 실패하면 경고의 사유가 비고 종료 코드도 실리지 않는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "workspace.py#collect 1006–1013행 · plugins/quality-gates/scripts/qg-worktree.sh#ws_record 102–103행"
    fix: "사유 칸에 지금 폴더를 못 읽은 것을 적고, 빈 사유면 rc 를 싣는다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "plugins/spec-distill/references/conducting-step-3.md"
    anchor: "로드맵 안의 막힘은 의존 칸이 맡으므로 이 확인을 하지 않는다"
    line: 5
    claim: "막힘 줄을 지우는 자리는 걸음 6 의 재평가 하나다. 거기서 빠지면 의존이 다 풀려도 줄이 남아 있는 한 그 에픽을 계속 건너뛴다. 또 「준비된 다음 에픽」 으로 비우기를 가르는 자리 둘은 막힌 에픽을 빼라고 하지 않는다. 걸음 1 의 채우기와 병렬 질문은 뺀다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "conducting-step-6.md 4행 · conducting-step-3.md 13행 「보내기」 · conducting-resume.md 27행 · 대조 conducting-step-1.md 13행. 미룬 자리: docs/superpowers/specs/2026-12-09-roadmap-unsettled-design.md#미룸 204행"
    fix: "의존이 모두 머지됐는데 막힘 줄이 남은 에픽을 알리고, 「준비된 다음 에픽」 에서 막힌 에픽을 뺀다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC11
    path: "plugins/spec-distill/skills/context-build/references/finishing.md"
    anchor: "B-1 끝 질문의 「확정하고 끝낸다」 는 확정 반영 · 게이트 재실행 통과 · 나눈 일이면 위험 번호 검사 통과 뒤"
    line: 607
    claim: "나눈 일에서는 B-1 의 첫 선택지가 「확정하고 이어서 로드맵 잡기」 로 바뀌어 「확정하고 끝낸다」 가 뜨지 않는다. 그래서 이 구절의 「나눈 일이면」 조건은 설 일이 없다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "같은 파일 468행 · docs/superpowers/specs/2026-11-30-handoff-compact-placement-design.md#미룸 240행"
    fix: "그 구절에서 「나눈 일이면 …」 을 뺀다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC12
    path: "plugins/spec-distill/tests/test_spec_review_commit_fence.sh"
    anchor: "spec-commit 펜스 테스트"
    line: 0
    claim: "논리 경로(링크로 들어온 cwd, macOS 의 /var)로 설계문서를 넘기는 경우를 도는 칸을 찾지 못했다. 같은 꼴의 context-commit 펜스에는 그 칸이 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "plugins/spec-distill/tests/test_interview_state_flow.sh 198행 · 펜스 자체는 state_path.py#physical_cwd_prefix 로 cwd 접두를 푼다"
    fix: "논리 경로 칸 하나를 더하거나 하지 않기로 정한다"
    size: 작음
    held_by: "없음"
    확신: 낮음
  - id: RC13
    path: "plugins/spec-distill/templates/interview-audit-template.md"
    anchor: "집합 포함 검사(N2)이므로"
    line: 136
    claim: "꼬리표 `N1a` · `N1b` · `N2` 를 화면 글에서 걷은 뒤에도 템플릿 주석에 `N2` 가 남았다. 지금 읽는 쪽은 무엇을 가리키는지 알 수 없다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/spec-distill/CHANGELOG.md 167행(꼬리표를 뗐다)"
    fix: "「(N2)」 를 지운다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC14
    path: "plugins/spec-distill/tests/test_model_routing_docs.py"
    anchor: "ConductorModelSection.test_absent_positive_control"
    line: 204
    claim: "글을 끼워 넣은 뒤 그 글이 있는지 보는 양성 대조라 구성상 늘 참이고, 판정기의 이빨을 재지 않는다. 설계가 「후속 테스트 정리」 로 보낸 락의 틈 여럿 가운데 하나이고, 받는 이슈나 에픽을 찾지 못했다. 나머지 틈(줄 중간 `model:` 키 등)은 이번에 하나씩 확인하지 않았다."
    touches: []
    decides: [OQ2]
    kind: 공허
    harm: 낮음
    evidence: "같은 파일 204–208행 · docs/superpowers/specs/2026-12-06-model-routing-design.md#미룸 310행"
    fix: "docs/testing.md 절차로 지울지 고칠지 정한다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC15
    path: "plugins/spec-distill/tests/test_repo_defaults.py"
    anchor: "사용자 설정 층 시험"
    line: 700
    claim: "사용자 설정 자리에 폴더가 있거나 권한이 없을 때의 갈래(`read_user_file` 의 `except OSError`)를 도는 시험을 이 파일과 test_model_tier.py 에서 찾지 못했다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "shared/settings/repo_defaults.py#read_user_file 591–592행 · 설계문서 미룸 318행"
    fix: "폴더를 둔 경우 하나를 더하거나 하지 않기로 정한다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC16
    path: "docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md"
    anchor: "이 Mac 을 workspace 뿌리로 옮기기(AC19)"
    line: 293
    claim: "레포를 workspace 뿌리로 옮기는 손일이 끝나지 않은 것으로 보인다. 지금 레포가 아직 Downloads 아래에 있다. 사용자가 하지 않기로 했는지는 기록을 찾지 못했다."
    touches: []
    decides: [OQ3]
    kind: 갈라짐
    harm: 낮음
    evidence: "이 작업 폴더의 경로(~/Downloads/devbrew/.claude/worktrees/…) · 설계의 뿌리는 ~/workspace(번호 대조 «tcc»)"
    fix: "사용자에게 아직 할 일인지 묻는다"
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC17
    path: "shared/tests/test_workspace.py"
    anchor: "ListTests.test_sessions_from_process"
    line: 1187
    claim: "이 시험은 이 기계에 떠 있는 모든 claude 를 함께 읽고 원천이 `ok` 이기를 바란다. 다른 claude 의 작업 폴더를 못 읽으면 코드와 상관없이 RED 가 된다. 이웃 시험은 `fake_ps_path` 로 좁힌다. 시험 빈 곳도 남았다 — `terminals` 목록이 없는 `hc ls` 출력을 넣는 시험을 찾지 못했고, 머리 글에 레포를 새로 세우는 이유가 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "같은 파일 1187–1198 · 1443–1458행 · workspace.py#process_cwds · #hc_sessions 589–591행 · 설계문서 미룸 298–299행"
    fix: "`fake_ps_path` 를 쓰고 빈 갈래를 더할지 정한다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC18
    path: "shared/workspace/workspace.py"
    anchor: "_repos_under docstring 「뿌리를 못 읽으면 (None, 사유)」 · _dirty_cell 「(리뷰 재현)」"
    line: 661
    claim: "주석과 약속 문서가 코드와 조금씩 어긋난 채 남았다. `_repos_under` docstring 은 뿌리 폴더가 없을 때의 `([], 사유)` 갈래를 말하지 않는다. `_dirty_cell` 에는 출처를 알 수 없는 「(리뷰 재현)」 이 있다. 약속 문서의 「빈 출력과 rc 0 으로 없음을 내지 않는다」 는 `disown` 이 줄 없이 rc 0 을 내는 경우와 부딪힌다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "workspace.py 667–668 · 827 · 530–531행 · shared/workspace/workspace-convention.md 31 · 57행 · 설계문서 미룸 300행"
    fix: "세 문장을 코드에 맞춘다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC19
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md"
    anchor: "약속 넷"
    line: 305
    claim: "설계는 「받는 것 · 넘기는 것을 화면이 읽기 좋은 꼴로」 를 E3 로 보내며 문서 약속 넷에 하나를 더 넘긴다고 적었다. E3 묶음은 아직 「약속 넷」 이라 이 다섯째가 보이지 않는다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "docs/superpowers/specs/2026-12-10-lookout-status-board-design.md#미룸 432행"
    fix: "E3 의 받는 것에 다섯째를 더한다"
    size: 한줄
    held_by: "보드 로드맵 E3(글에는 없음)"
    확신: 중간
unanswered: "사용자 손 확인(#369 · #391 · #475)을 실제로 했는지, PR #436 본문의 작은 지적 가운데 넷의 내용, 이미 쌓인 임시 폴더의 지금 양은 레포가 답하지 못한다"
```

충돌로 둘 다 두는 것: D1 여섯은 설계문서가 「받는 곳 R5」 라고 적었고 R5 글은 받지 않는다. `conducting-step-1.md` 13행은 리더가 설계문서 `## 미룸` 에서 이 로드맵이 받는 행을 찾아 채우게 하므로, 글에 없어도 R5 리더가 집어 갈 길은 있다.

## 못 본 것

- **실행**: 테스트 · git 이력 · 기계 상태(임시 폴더 · worktree · `devbrew.workspaceRoot` 값)를 보지 않았다.
- **머지된 PR 본문**: 없어서 #429 · #436 · #475 등은 제목과 지금 코드로만 판단했다. D13 의 #429 항목 다섯은 코드를 하나씩 열지 않았다.
- **PR #495**: 407행 가운데 204행까지만 읽었다.
- **D13 의 락 틈 목록**: ConductorModelSection 만 직접 봤다.
- **「없다」 고 쓴 시험 빈 곳(RC12 · RC15 · RC17)**: 낱말 검색으로 본 것이라 다른 이름의 시험이 있을 수 있다.
- **Grep · Glob 은 심볼릭 링크를 건너뛴다**: 「없음」 은 정본 쪽 기준이다.

## 이 구역 한눈에

- 미룬 일 대부분은 끝났거나 이슈 · 에픽에 실려 있다. 떠 있는 것은 받는 곳을 번호 없이 적은 자리(「후속 PR」 · 「후속 이슈」 · 「PR 본문」 · 「후속 테스트 정리」)와, 에픽을 댔지만 그 에픽 글이 받지 않은 자리(D1 여섯 · D15 의 하나 · D20 의 하나)에 몰려 있다.
- 가장 큰 덩어리는 D16 의 「후속 PR」 일곱 행이다. 코드에 그대로 남았고, 그 가운데 RC5–RC8 은 모델이나 사용자에게 틀린 까닭을 넘길 수 있다.
- 열린 PR #507 이 받는 곳 없는 미룸을 막는 장치를 더하지만 앞으로의 것에만 서므로, 여기 떠 있는 것은 따로 옮겨야 한다.
~~~~

### 조사 38 — blind-spot-prober · R1 · 묶음 3
~~~~
조사 주장 계약을 받아 읽었다. 도구는 읽기 · 검색 · 웹뿐이라 git · 테스트 · 스크립트는 돌리지 않았다. 「직접 읽음」 은 이 트리의 파일을 내가 연 것이고, 추론에는 추론이라고 적었다. 웹 출처는 요약기를 거쳐 읽었다. 열한 개를 냈고 각 목록 안에서 중요한 것부터다.

## 먼저 볼 것 셋
1. **사용자 결정 4(도는 에픽이 고치는 파일은 머지 뒤에)를 글자대로 지키면 정비할 파일이 거의 남지 않는다.** 도는 말투 걷기 로드맵의 E6 이 `plugins/ · shared/ · tools/ · CLAUDE.md · docs/…` 를 통째로 예약했고, 다른 에픽 여덟이 끝난 뒤에야 시작한다.
2. **「워크트리 131개는 머지됨 · 변경 없음 · 잠금 없음」 은 지울 목록이 아니다.** 내가 표를 세어 보니 131에 본 checkout, 오늘 날짜의 비교용 워크트리, 안에 미머지 워크트리를 품은 것이 들어 있다.
3. **사용자 결정 2(동작에 맞춰 문서를 고친다)를 기본으로 돌리면 결함이 문서로 굳을 수 있다.** 조사 양식에는 「승인된 설계와 다른가」 를 적는 칸이 없어, 물어야 할 항목이 묻지 않는 쪽으로 섞인다.

```yaml
hidden_assumptions:
  - assumption: "「도는 에픽이 고치는 파일만 뒤로 미룬다」 고 하면 지금 고칠 파일이 넉넉히 남고, 겹침은 로드맵의 경로 예약으로 알 수 있다."
    why_risky: "양쪽으로 틀린다. (가) 말투 걷기 E6 의 예약이 산 파일 거의 전부라, 글자대로면 정비가 E6 뒤로 밀린다. E6 은 문서 말투와 문장을 무는 테스트를 정리하는 일이라 이 정비와 범위도 겹친다. (나) skill-size-compaction E2–E6 은 예약이 「없음」 인데 skill 과 참고 파일을 나눌 예정이다. 예약만 보면 안 겹친다고 나온다. (다) 해가 높은 항목도 미뤄진다. 워크트리를 지우기 전 확인의 결함은 conductor_ledger.py 에 있고, 이 파일은 지휘 맥락 경제 E4 가 예약했다. 「틀린 정보부터」(결정 6)와 「머지 뒤에」(결정 4)가 부딪치는데 어느 쪽이 이기는지 정해져 있지 않다. (RC1, RC2, RC3)"
    evidence:
      - url: "https://abseil.io/resources/swe-book/html/ch22.html"
        supports: current
        claim: "한 변경의 파일 수가 늘수록 머지 충돌 확률이 커진다. 큰 변경은 프로젝트 경계와 소유 규칙에 따라 따로 낼 수 있는 조각으로 나눈다."
        touches: []
        decides: [OQ2]
        source_kind: secondary
        checked_at: "2026-12-23"
        certainty: confirmed

  - assumption: "「머지된 커밋 위 · 바뀐 파일 없음 · 잠금 없음」 이면 묻지 않고 지워도 되는 워크트리다."
    why_risky: "지우면 되돌릴 수 없는 것이 섞여 있다. 표에서 그 조건을 센 131행에는 본 checkout(115행), 오늘 날짜의 비교용 워크트리(133 · 135 · 139 · 140행), 안에 미머지 워크트리가 있는 바깥 폴더(67행 안에 70행, 89행 안에 132 · 159행)가 들어 있다. 135행은 잠긴 agent 워크트리 안에 있다. 비교용 워크트리가 지금 쓰이는지는 확인하지 못했다. 이제 막 main 에서 딴 워크트리도 커밋이 없으면 「머지됨」 으로 보인다(추론). git 의 안전 확인은 무시된 파일을 보지 않는데, 이 레포는 `.claude/` 를 agents 만 빼고 무시하고 안쪽 워크트리와 실행 기록이 거기 산다. (RC4, RC5)"
    evidence:
      - url: "https://github.com/git/git/commit/cc73385cf6c5c229458775bc92e7dbbe24d11611"
        supports: current
        claim: "worktree remove 를 만든 커밋 글은 추적 안 된 파일과 스테이지된 항목은 지우기를 막지만 「Ignored files are not precious」 라고 적는다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed
      - url: "https://mergify.com/blog/the-day-my-ai-agent-deleted-29-git-worktrees"
        supports: current
        claim: "실제 사고. 「나머지도 정리할까」 에 「그래」 라고 답하자 agent 가 --force 반복문으로 쓰던 워크트리 약 29개를 지웠고 커밋 안 된 작업을 잃었다. 글쓴이는 무엇이 낡았는지 보는 것으로 알고 승인했다. 넓은 승인과 목록 없는 일괄 삭제가 원인이다."
        touches: []
        decides: [OQ3]
        source_kind: secondary
        checked_at: "2026-12-23"
        certainty: confirmed

  - assumption: "문서와 동작이 다르면 동작이 맞고, 승인된 설계와 다른 경우는 따로 가려내 물을 수 있다."
    why_risky: "가려낼 재료가 조사에 없다. 공통 지시는 끝난 설계문서의 내용을 세지 않게 했고, 결과 양식에도 「설계와 다른가」 칸이 없다. 그래서 갈라짐 207 · 틀린 정보 370 가운데 물어야 할 것이 몇인지 지금은 모른다. 실례로, 워크트리를 지우기 전 확인이 원격 절차는 `--ignored` 를 쓰고 로컬 스크립트는 쓰지 않는다. 「동작에 맞춘다」 를 기계로 적용하면 문서에서 `--ignored` 를 빼게 되고 데이터를 잃는 쪽이 정답이 된다. OQ4 를 「결함은 안 고친다」 로 정하면 이런 항목이 글 수리로 바뀌어 들어올 위험이 더 크다. (RC6, RC7)"
    evidence:
      - url: "https://ar5iv.labs.arxiv.org/html/2409.10781"
        supports: current
        claim: "앞선 연구(Tan 등)의 분류를 인용해 글과 코드의 어긋남을 둘로 가른다. 글이 맞고 코드가 벗어난 「Bug」 와, 글이 지금 코드와 안 맞는 「Bad Comment」 다. 어긋남만으로 어느 쪽이 틀렸는지 정해지지 않는다."
        touches: []
        decides: [OQ4]
        source_kind: secondary
        checked_at: "2026-12-23"
        certainty: confirmed

  - assumption: "agent 37개가 「확신: 높음」 으로 낸 주장 약 967개는 에픽과 PR 의 크기를 정할 만큼 맞다."
    why_risky: "확신은 낸 agent 가 스스로 매긴 값이고, 본체가 다시 확인한 것은 수십 개다. 내가 연 보고서 여럿이 테스트를 돌리지 않았다고 적으니, 「늘 통과한다」 「부르는 곳이 없다」 는 읽고 낸 판단이다. 틀린 비율을 모르는 채 갈래별 개수로 에픽을 나누면 크기와 순서가 함께 틀린다. 같은 모델이 같은 지시를 읽었으므로 여러 agent 가 같은 말을 해도 독립된 확인이 아니다. 이 레포의 지난 조사에서도 확인된 사실로 친 4건 중 3건의 전제가 틀렸다. (RC8)"
    evidence:
      - url: "https://arxiv.org/html/2604.19049v1"
        supports: current
        claim: "여러 agent 가 낸 결함 후보 약 171개 중 약 79%가 반박 단계에서 떨어졌다. 없는 취약점을 검토자 열이 만장일치로 인정했고 실제 실행 한 번이 뒤집었다. 거꾸로 만장일치로 버린 것이 진짜 결함이기도 했다. 보안 결함 찾기의 단독 저자 사전 논문이라 비율을 이 조사에 그대로 옮길 수는 없다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed

failure_modes:
  - mode: "로드맵이 긴 발견 목록이 되고, 고칠 차례가 왔을 때는 목록이 낡아 있다. 정비 로드맵이 스스로 낡은 문서가 된다."
    trigger: "주장을 에픽마다 줄 번호째 나눠 싣고 뒤 에픽을 몇 주 뒤에 시작할 때. 조사 기준은 커밋 78fedff97 하나인데, PR 표에는 12-23 하루에 머지된 PR 만 여섯이고 열린 것이 일곱이다. 에픽을 시작할 때 다시 확인하는 걸음과 「이미 사라짐」 으로 닫는 길이 없으면 없는 결함을 고치거나 새 글을 되돌린다. (RC9)"
    evidence:
      - url: "https://cacm.acm.org/?p=106093"
        supports: current
        claim: "Facebook 의 정적 분석 사례. 같은 분석이라도 결함 목록을 작업 흐름 밖에서 한꺼번에 준 때는 고친 비율이 0%, 코드 리뷰 때 준 때는 70%였다. 검색 요약으로만 봤고 본문은 열지 못했다. 사람 개발자의 사례라 agent 가 고치는 이 경우에 그대로 맞는지는 모른다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: uncertain

  - mode: "정비 PR 끼리, 또 열린 PR 과 같은 판 번호로 올라가 설치본 사용자가 수리를 받지 못한다."
    trigger: "정비를 작은 PR 여럿으로 나눠 나란히 열 때. 플러그인 파일을 건드리는 PR 마다 판을 한 번 올리고, `shared/settings` 하나를 고치면 두 플러그인 판이 함께 오른다. 같은 판으로 올린 줄은 충돌 없이 합쳐진다. 잡는 테스트는 있으나 최신 main 을 합친 뒤 돌려야 하고 그 단계도 CI 도 없다(이슈 #470). 거꾸로 PR 을 크게 묶으면 첫 가정의 겹침이 커진다 — 두 압력이 반대로 당긴다. (RC10)"
    evidence: []

  - mode: "원칙 번호를 한꺼번에 걷다가 보안 확인을 약하게 만들거나 테스트를 무더기로 붉게 한다."
    trigger: "번호를 낡은 글로만 볼 때. 번호는 세 가지로 쓰인다. (가) 뜻 없는 인용. (나) 이름표 — `P21_PLACEHOLDER_RE` 와 사용자에게 내는 판정 글. (다) 테스트가 글자로 무는 대상 — 「Law 2」 가 README 에 있어야 통과, P17 · P21 · P23 이 남아 있어야 통과. docs/testing.md 도 보안 갈래를 「tools: allowlist(Law 2)」 로 적는다. 되살리는 쪽도 비어 있지 않다. 지휘 맥락 경제 E6 이 CLAUDE.md 의 원칙을 HANDBOOK 으로 옮기기로 하고 CLAUDE.md · plugin-authoring.md 를 예약했으므로, 그 전에 정의를 새로 쓰면 원칙의 자리가 셋이 된다(추론). (RC11, RC12)"
    evidence: []

  - mode: "「아무도 안 부른다」 고 지운 것이 실제로는 불리고 있었거나 곧 불릴 것이다."
    trigger: "부르는 곳을 이름 찾기만으로 판정할 때. 조사 지시는 docs/superpowers 를 통째로 빼고 찾게 했는데, 도는 로드맵이 그 아래에 있다. 머지 전 브랜치만 부르는 것도 있다 — Lookout 수집기 다섯은 화면이 아직 머지되지 않아 부르는 곳이 없다. 이 레포는 skill 글이 스크립트를 부르므로, 한 언어만 읽는 기성 도구는 이런 호출을 보지 못한다(추론). (RC13)"
    evidence:
      - url: "https://engineering.fb.com/2023/10/24/developer-tools/automating-dead-code-cleanup/"
        supports: current
        claim: "Meta 의 죽은 코드 자동 삭제에서 동적 참조를 잘못 읽어 틀린 삭제가 나왔고 일부는 운영까지 갔다. 그래서 의존 그래프에 실행 기록과 글자 찾기를 더하고, 잘못 지우는 것보다 덜 지우는 쪽을 골랐다."
        touches: []
        decides: [OQ1]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed

  - mode: "공허한 테스트 정리가 사용자 승인에서 막히거나, 승인이 훑어보기가 된다."
    trigger: "공허 100건과 글 수리에 딸린 테스트를 여러 PR 로 나눌 때. docs/testing.md 는 PR 하나를 묶음 하나로 보고, 지우기 전에 다섯 칸 표를 사용자에게 보여 승인받게 한다. 문장을 무는 테스트가 많아 글 수리 PR 도 이 절차에 걸린다. 「대상 선언이 없는 194개」 를 공허의 증거로 읽으면 멀쩡한 테스트까지 표에 오른다 — 선언이 없는 것과 지키는 것이 없는 것은 다르다. 묻는 횟수를 에픽 나누기에 넣지 않으면 일정이 여기서 선다. (RC14)"
    evidence: []

  - mode: "메모리를 고치다가 되돌릴 수 없게 잃거나, 도는 다른 세션의 행동을 중간에 바꾼다."
    trigger: "메모리를 레포 파일처럼 다룰 때. 메모리 폴더는 PR 도 git 이력도 없고, 같은 레포의 모든 워크트리가 하나를 함께 쓴다. 다른 세션이 같은 때에 줄을 더할 수도 있다. 지금 있는 사본은 이 워크트리의 git 이 무시하는 폴더에만 있어, 정리하면서 이 워크트리를 지우면 사본도 사라진다. 공개 레포라 로드맵 · PR 에 내용을 옮겨 적는 것도 사고다(상태 파일은 이미 원문을 뺐다). (RC5, RC15)"
    evidence:
      - url: "https://code.claude.com/docs/en/memory"
        supports: current
        claim: "자동 메모리는 레포마다 하나이고 모든 워크트리와 하위 폴더가 함께 쓴다. 세션이 시작될 때 MEMORY.md 의 앞 200줄 또는 25KB 까지만 실린다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed

  - mode: "정비가 끝나기 전에 같은 종류의 낡음이 다시 쌓여, 끝났는지 말할 수 없다."
    trigger: "여러 세션이 날마다 머지하는 동안 새 검사 없이(결정 5) 몇 주에 걸쳐 고칠 때. 결정 5 를 뒤집자는 말이 아니다. 끝의 기준이 「낡은 곳 0」 이면 닿을 수 없고, 「조사 때 찾은 것 가운데 확인된 것의 처분」 이면 닿을 수 있다. 지금 framing 에는 끝의 기준이 없다. 있는 검사도 범위가 좁다 — 경로가 실재하는지 보는 검사는 CLAUDE.md 만 본다(조사 01번의 RC14, 나는 확인하지 않았다)."
    evidence:
      - url: "https://abseil.io/resources/swe-book/html/ch15.html"
        supports: current
        claim: "걷어내는 일에서 되돌아감 막기는 자주 빠지는 부분이고, 없으면 옮기는 동안 새 사용이 계속 늘어난다. 다 걷었는지만을 진척의 잣대로 삼지 말고 중간 목표를 두라고 권한다."
        touches: []
        decides: [OQ2]
        source_kind: secondary
        checked_at: "2026-12-23"
        certainty: confirmed

confidence: 0.8

repo_claims:
  - id: RC1
    path: "docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md"
    anchor: "### E6 — 문서에 남은 레포 말투 걷기"
    line: 52
    claim: "E6 의 경로 예약은 plugins/ · shared/ · tools/ · CLAUDE.md · docs/plugin-authoring.md · docs/philosophy/ · docs/testing.md · docs/git-workflow/ 이고, 의존은 E2 · E3 · E4 · E5 · E8 · E9 · E10 · E11 이다. 범위에 문장을 글자로 무는 테스트 정리가 들어 있다. 직접 읽음."
    touches: []
    decides: [OQ2]
  - id: RC2
    path: "docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md"
    anchor: "- 경로 예약: 없음"
    line: 30
    claim: "E2–E6 의 경로 예약이 모두 「없음」 인데, 범위는 artifact-critique · context-build · spec-review · reviewing-brief · quality-pipeline · team-files.md 등을 나누거나 옮기는 것이다. 직접 읽음."
    touches: []
    decides: [OQ2]
  - id: RC3
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E4 — 새 형식 켜기 전 수리"
    line: 87
    claim: "E4 의 경로 예약(93행)에 conductor_ledger.py · conducting-team.md · spec-distill README 등이 있다. 조사에서 해가 높다고 나온 항목 일부가 이 파일들에 있다. 직접 읽음."
    touches: []
    decides: [OQ2, OQ4]
  - id: RC4
    path: ".claude/survey-2026-12-23/worktrees.tsv"
    anchor: "2026-12-12	merged	main	dirty=0	-	/Users/jeonghokim/Downloads/devbrew"
    line: 115
    claim: "164행 중 merged 135, 그중 잠긴 4를 빼면 131이고 본 checkout 이 이 안에 든다. 오늘 날짜의 비교용 워크트리(133 · 135 · 139 · 140행)와, 미머지 워크트리를 품은 67행(안에 70행) · 89행(안에 132 · 159행)도 든다. 직접 셈. 추적되지 않는 조사 재료다."
    touches: []
    decides: [OQ3]
  - id: RC5
    path: ".gitignore"
    anchor: "/.claude/*"
    line: 219
    claim: "레포 루트의 .claude/ 아래는 agents/ 만 빼고 무시된다. 안쪽 워크트리, 실행 기록, 이번 조사 원문과 메모리 사본이 모두 여기 있어 보통의 git status 에 나오지 않는다. 직접 읽음."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def dirty_lines"
    line: 232
    claim: "지우기 전 확인은 `status --porcelain --untracked-files=all` 로 보고 SDD 작업 폴더만 따로 알린다. 그 밖의 무시된 파일은 알리지 않는다. 원격 절차(plugins/spec-distill/references/conductor-remote.md:63)는 같은 확인에 `--ignored` 를 쓴다. 둘 다 직접 읽음."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC7
    path: ".claude/survey-2026-12-23/COMMON.md"
    anchor: "## 세지 않는 것"
    line: 12
    claim: "끝난 설계문서의 내용은 세지 않게 했고, 결과 칸(kind · harm · evidence · fix · size · held_by · 확신)에 승인된 설계와 다른지를 적는 자리가 없다. harm 「높음」 의 정의도 「읽고 틀린 행동을 한다」 라 글 기준이다 — 동작 결함이 낮게 매겨졌을 수 있으나 그런 실례는 확인하지 못했다. 직접 읽음."
    touches: []
    decides: [OQ2, OQ4]
  - id: RC8
    path: "plugins/spec-distill/references/research-claims.md"
    anchor: "4건 중 3건의 전제가 틀린 것"
    claim: "지난 조사에서 레포로 확인했다고 친 사실 4건 중 3건의 전제가 틀렸고, 넷 다 실재하는 파일을 가리켰다. 받은 계약 전문에서 읽음."
    touches: []
    decides: [OQ2]
  - id: RC9
    path: ".claude/survey-2026-12-23/all-prs.tsv"
    anchor: "#505	MERGED	2026-12-23T10:21:13Z"
    line: 4
    claim: "2026-12-23(UTC)에 머지된 PR 이 여섯(#496 · #498 · #500 · #501 · #502 · #505)이고 열린 PR 이 일곱이다. 표의 앞 60행에서 직접 셈."
    touches: []
    decides: [OQ2]
  - id: RC10
    path: "shared/README.md"
    anchor: "여기 파일을 바꾸면 두 플러그인 판을 함께 올린다"
    line: 35
    claim: "shared/settings 의 파일 하나를 고치는 PR 은 spec-distill 과 quality-gates 두 판을 올린다. 열린 PR 끼리 판이 겹치는 문제는 이슈 #470 에 열려 있다. 직접 읽음."
    touches: []
    decides: [OQ2]
  - id: RC11
    path: "plugins/spec-distill/tests/test_stage_prose_trim.sh"
    anchor: "AC30(양의 짝): 철학 번호(P17 · P21 · P23)가 남아 있다"
    line: 86
    claim: "번호가 하나도 없으면 실패하는 단언이다. test_brief_review_meta.sh:18 도 README 에 「Law 2」 가 있어야 통과한다. scripts/check_verbatim_coverage.py 는 P21 을 식별자(P21_PLACEHOLDER_RE)와 판정 글에 쓰고 그 테스트가 「P21」 글자를 찾는다. 모두 검색 결과의 줄로 확인."
    touches: []
    decides: [OQ5]
  - id: RC12
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E6 — 원칙이 내려가고 올라가는 길"
    line: 110
    claim: "이 에픽은 CLAUDE.md 의 원칙을 HANDBOOK 으로 옮기기로 하고 CLAUDE.md · docs/plugin-authoring.md · HANDBOOK.md 를 예약했다. E4 가 다 머지된 뒤에 시작한다. 직접 읽음."
    touches: []
    decides: [OQ5, OQ2]
  - id: RC13
    path: ".claude/survey-2026-12-23/COMMON.md"
    anchor: "「부르는 곳 없음」은 plugins · shared · tools · docs(archive · superpowers 제외)를 이름으로 찾아 보고 말한다."
    line: 8
    claim: "죽은 것의 판정 범위에서 docs/superpowers 전체가 빠져 도는 로드맵의 언급이 보이지 않는다. out/12.md:222 는 Lookout 수집기 다섯의 부르는 곳이 없는 까닭을 화면이 아직 머지되지 않아서라고 적는다. 직접 읽음."
    touches: []
    decides: [OQ1]
  - id: RC14
    path: "docs/testing.md"
    anchor: "PR 하나가 묶음 하나이고 승인도 한 번이다."
    line: 183
    claim: "테스트를 지우거나 합치거나 줄이려면 다섯 칸 표를 먼저 만들어 사용자 승인을 받은 뒤 커밋하고, 옮겨지지 않고 사라진 확인은 removed-tests.md 에 남긴다. 겹침은 상대 테스트를 열어 본 것만 인정한다. 직접 읽음."
    touches: []
    decides: [OQ2]
  - id: RC15
    path: "docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.state.md"
    anchor: "이 레포가 공개라서 원문을 싣지 않는다"
    line: 12414
    claim: "메모리 조사 둘의 원문은 상태 파일에서 뺐고 이 컴퓨터의 무시된 폴더에만 있다고 적는다. 직접 읽음."
    touches: []
    decides: [OQ3]
```

## 확인하지 못한 것
- 비교용 워크트리(133 · 135 · 139 · 140행)를 지금 쓰는 세션이 있는지.
- 바깥 워크트리를 지울 때 안쪽 워크트리까지 사라지는지. git 이 무시된 파일을 막지 않는다는 근거에서 나온 추론이다.
- 이슈를 닫는 쪽의 위험. 자동 닫기 연구를 찾았지만 외부 기여자가 많은 프로젝트의 이야기라 근거로 싣지 않았다.
- 갈라짐 207건 가운데 승인된 설계와 다른 것의 수.
- 웹 근거가 빈 셋(판 번호 · 원칙 번호 · 테스트 승인)은 레포 근거만 있다.
~~~~

## R1

### 지금 이해
조사 37번이 주장 967개를 냈다(구역이 겹쳐 두 번 센 것이 있다). 해 높음 22 · 중간 242 · 낮음 682 · 등급을 못 읽은 것 21. 약 다섯에 하나는 이슈 · PR · 에픽이 이미 맡는다. 본체가 직접 확인한 것은 아래와 압축 전 확인분이고 나머지는 미확인이다.
원칙 번호는 PR #390 이 정의 문서를 지우며 알고 남겨 둔 것이다.
조사를 함께 띄운 까닭: 사용자가 「전부」 를 「자원 걱정없이 최대한」 보자고 했고 구역끼리 기대지 않는다.
SKILL 에서 벗어난 것 둘: 조사 계약을 agent 에게 내용이 아니라 레포 안 경로로 넘겼다(설치본과 바이트까지 같음). 메모리 조사 둘(32 · 33)의 원문은 공개 레포라 싣지 않았다.
모델 짐작 추천을 수락한 답: 1개(문서와 동작이 다를 때) — OQ6 으로 다시 확인한다.
조사 호출 38/60 · 이 라운드 본체 직접 1

- 확인 RC1 — 확인 — README.md#플러그인 표 — spec-distill 이 없고, 없는 `/external_plugins` 와 옛 설치 주소를 적는다 [RC1 → OQ2]
- 확인 RC2 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#316행 범위 알림 — 기본(session) 범위가 branch 보다 좁다고 거꾸로 알린다(README 351행도) [RC2 → OQ4]
- 확인 RC3 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#delete 거절 글(1023–1024) — 없는 명령 send · ack 를 댄다 [RC3 → OQ4]
- 확인 RC4 — 확인 — plugins/spec-distill/scripts/conductor_state.py#confirm_line — 운영 코드 · 명령에서 부르는 곳이 없다 [RC4 → OQ4]
- 확인 RC5 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#dirty_lines — git 이 무시하는 파일을 보이지 않는다 [RC5 → OQ3, OQ4]
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#c_drop — 칸 값만 보아 다른 에픽의 같은 행도 지운다 [RC6 → OQ4]
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/review_intents.py#_section — 「머지됨」만 끝으로 보아 「끝남」 에픽을 「열림」으로 적는다 [RC7 → OQ4]
- 확인 RC8 — 확인 — plugins/spec-distill/scripts/merge_check.py#_compare_command — 합친 사본과 기준 사본이 둘 다 이름 없이 실패한 갈래에서만 재지 않은 것을 「고쳐짐 0개」 로 낸다(기준 사본이 통과한 갈래의 0 은 잰 값이다 — 조사 40 으로 고쳐 적음) [RC8 → OQ4]
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/merge_check.py#drop_copy — rmtree 실패를 확인하지 않고 「폴더만 지웠다」 고 말한다 [RC9 → OQ4]
- 확인 RC10 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#Git.is_ancestor — git 오류를 「조상 아님」으로 읽는다 [RC10 → OQ4]
- 확인 RC11 — 확인 — shared/docreview/scripts/docreview_state.py#_section_span — 코드 펜스 안의 # 주석을 절의 끝으로 본다(재현함) [RC11 → OQ4]
- 확인 RC12 — 확인 — tools/suite/run-all.sh#282행 — 찾은 테스트가 0개여도 rc 0 이다(코드로 확인, 돌려 보지 않음). 목록을 받아 도는 부분 실행은 0개가 정상일 수 있어 전체 실행만 해당한다 [RC12 → OQ4]
- 확인 RC13 — 확인 — plugins/project-init/hooks/post-tool-use.py#543행 — Bad 에 feature/Bad 를 권해 권한 이름도 규칙에 어긋난다 [RC13 → OQ4]
- 확인 RC14 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#사용자-승인 박제(@사용자 종료 요청) — 이 글자대로 적으면 check_brief.py 가 실패로 낸다 [RC14 → OQ4]
- 확인 RC15 — 확인 — plugins/spec-distill/references/conducting-team.md#32행 — 「다음 걸음이 검수」 조건이 walk_table.py 와 어긋나고 통합 리뷰어를 부르는 쪽이 둘이다 [RC15 → OQ2]
- 확인 RC16 — 확인 — plugins/spec-distill/references/redecompose.md#43 · 102행 — 「열한 칸」 이라 하나 코드의 표는 선택 칸과 team 칸이 더 있다 [RC16 → OQ2]
- 확인 RC17 — 확인 — plugins/spec-distill/references/existing-first.md#85 · 86행 — 「바로 설치해 쓴다」 가 context-build SKILL 328행의 「사용자 검토 뒤에만」 과 어긋난다 [RC17 → OQ2]
- 확인 RC18 — 확인 — docs/git-workflow/commit-conventions.md#17행 — 영어 명령형을 요구해 CLAUDE.md 의 한국어 규칙과 부딪힌다 [RC18 → OQ2]
- 확인 RC19 — 확인 — docs/plugin-authoring.md#11행 Principles Instantiated — 정의 없는 원칙 번호 절을 필수로 요구한다 [RC19 → OQ5]
- 확인 RC20 — 확인 — plugins/spec-distill/tests/test_roadmap_status.sh#mut3 사본 — holder_history 가 없어 import 에서 죽고 부재 단언이 늘 통과한다(다시 돌려 확인) [RC20 → OQ8]
- 확인 RC21 — 확인 — plugins/quality-gates/tests/test_qg_false_clean_floor.sh#floor_verdict — 실제 판정이 아니라 테스트 안의 함수를 잰다 [RC21 → OQ8]
- 확인 RC22 — 확인 — shared/tests/test_docreview_codex.sh#51–52행 — 가짜 codex 자리를 만드는 두 줄이 실패해도 멈추지 않는다 [RC22 → OQ8]
- 확인 RC23 — 확인 — docs/testing.md## guards: 선언 — 셸 테스트 315개 중 194개에 선언이 없다(세어 확인) [RC23 → OQ8]
- 확인 RC24 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### R5 — 다른 설계가 R5 로 넘긴 conductor-remote 수리가 R5 글에 0건이고 경로 예약에 없는 conductor_mail.py 가 있다 [RC24 → OQ7]
- 확인 RC25 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md#305행 — E1 이 넘긴 다섯을 E5 설계 첫 걸음에서 정한다고 적는다 [RC25 → OQ7]
- 확인 RC26 — 확인 — .claude-plugin/marketplace.json#열린 PR 의 판 — #504 · #506 · #507 이 모두 spec-distill 13.6.0 이다(각 브랜치의 plugin.json 에서 읽음) [RC26 → OQ2]
- 확인 RC27 — 반증 — CLAUDE.md#없는 plain-language.md 를 가리킨다는 보고 — 본 checkout 에 그 파일이 있다 [RC27 → 없음]
- 확인 RC28 — 확인 — docs/testing.md#git worktree list 로 잰 값 — 본 checkout 을 뺀 깨끗 · 머지됨 · 잠금 없음 워크트리 127개, 그중 18개에 git 밖 기록, .env 꼴 파일 0개 [RC28 → OQ3]

### 다음 결정
OQ6: 글과 동작이 다를 때 맞는 쪽 · 추천: 동작에 맞춰 글을 고친다
OQ4: 실제 동작 결함까지 이 로드맵이 고칠지 · 추천: 함께 고친다
OQ5: 원칙 번호 인용 · 추천: 번호를 걷는다
OQ3: 묻지 않고 지울 범위 · 추천: 안전한 것만 묻지 않고

### 질문
네 질문을 함께 물었다(서로 기대지 않음).
1. 문서와 동작이 다를 때 맞는 쪽 — 「동작에 맞춰 문서를 고친다」 · 「피해가 큰 것은 건마다 묻는다」 · 「문서를 맞다고 보고 동작을 고친다」
2. 실제 버그 — 「함께 고친다」 · 「피해가 큰 것만 고친다」 · 「이슈로만 남긴다」
3. 원칙 번호 — 「번호를 걷는다」 · 「뜻을 적은 짧은 표를 되살린다」 · 「그대로 둔다」
4. 워크트리 · 머지된 로컬 브랜치 — 「안전한 것만 묻지 않고」 · 「전부 목록을 보고 정한다」 · 「이번에는 지우지 않는다」

### 답
→ S2 · S3 · S4 · S5

### 조사 39 — orchestrator · R2 · 묶음 4
- 확인 RC29 — 확인 — docs/plugin-authoring.md#상대 링크 — 산 md 의 상대 링크는 11파일 20줄이다(앞 조사의 8파일 11줄은 더 좁게 센 값) [RC29 → OQ1]
- 확인 RC30 — 확인 — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md#### E6 — plugins/ · shared/ · tools/ 와 규칙 문서를 통째로 예약했고 다른 에픽 여덟에 의존한다 [RC30 → OQ9]
- 확인 RC31 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#경로 예약 — E2–E6 의 예약이 「없음」 이다 [RC31 → OQ2]
- 확인 RC32 — 확인 — plugins/spec-distill/tests/test_stage_prose_trim.sh#AC30 — P17 · P21 · P23 이 하나도 없으면 실패한다. 번호를 걷으면 테스트도 함께 바뀐다 [RC32 → OQ2]
- 확인 RC33 — 확인 — plugins/spec-distill/.claude-plugin/plugin.json#version — main 이 13.6.0 이 됐고 열린 #506 · #507 도 13.6.0 이다 [RC33 → OQ2]
- 확인 RC34 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#열린 PR — 주장의 path 를 열린 PR 다섯의 파일과 견주면 겹침 241 · 겹치지 않음 665(메모리 조사 둘 제외) [RC34 → OQ9]
- 웹 — https://github.com/jendrikseipp/vulture — 정적 분석이라 암묵적으로 불리는 코드를 안 쓰는 것으로 잘못 낼 수 있고 함수 · 변수의 확신은 60% 다 (1차 · 확인 2026-12-23) [→ OQ1]
- 웹 — https://github.com/lycheeverse/lychee — 최신 0.24.2, Apache-2.0 (1차 · 확인 2026-12-23) [→ OQ1]

## R2

### 지금 이해
맹점 조사가 사용자 결정 4(도는 에픽이 고치는 파일은 머지 뒤)를 글자대로 지키면 문서 말투 에픽 E6 의 예약 때문에 정비가 거의 전부 밀린다고 냈고, 예약은 맞다(RC30). 열린 PR 만 따지면 겹치는 주장은 약 넷 중 하나다(RC34).
기성 도구는 산 문서의 상대 링크가 20줄뿐이라 얻는 것이 작고, 안 쓰는 코드 검사는 skill 글과 셸의 호출을 보지 못한다.
R1 뒤 #503 · #504 가 머지됐다.
조사 호출 38/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ9: 기다리는 범위 · 추천: 열린 PR 의 파일만 기다린다
OQ1: 기성 도구 · 추천: 쓰지 않는다
맹점 처분(blind_spot) · 추천: 안전 규칙을 넣는다
OQ3: 이슈 · 메모리 · 추천: 메모리와 이슈 모두 목록을 보이고 한 번에 승인

### 질문
네 질문을 함께 물었다.
1. 기다리는 범위 — 「열린 PR 의 파일만 기다린다」 · 「열린 PR 과 작업 중인 브랜치」 · 「예약한 에픽까지 모두 기다린다」
2. 안전 규칙 넷 — 「넷 다 넣는다」 · 「피해가 큰 것에만 넣는다」 · 「넣지 않는다」
3. 기성 도구 — 「쓰지 않는다」 · 「후보를 찾는 데 한 번만 쓴다」
4. 메모리 · 이슈 — 「목록을 보고 한 번에 승인」 · 「확실한 것은 묻지 않고」 · 「이슈만 정리한다」

### 답
→ S6 · S7 · S8 · S9

## 위험 줄 대기
- 위험 — 숨은 가정: 진행 중 에픽의 예약까지 기다리면 고칠 파일이 거의 남지 않는다 — 문서 말투 E6 이 산 파일 거의 전부를 예약했다(@S6 으로 열린 PR 만 기다림)
- 위험 — 숨은 가정: 머지됨 · 변경 없음 · 잠금 없음이면 지워도 된다고 본다 — 본 checkout, 쓰는 중인 비교용 워크트리, 안에 다른 워크트리를 품은 것이 섞여 있고 git 은 무시된 파일을 막지 않는다
- 위험 — 숨은 가정: 문서와 다르면 동작이 맞다 — 워크트리 지우기 확인처럼 문서 쪽이 더 안전한 자리가 있다(@S7 설계 먼저 보기)
- 위험 — 숨은 가정: 조사 주장이 에픽 크기를 정할 만큼 맞다 — 본체가 다시 확인한 것은 수십 건이고 틀린 보고도 있었다
- 위험 — 실패 양식: 로드맵이 긴 발견 목록이 되어 고칠 차례에는 목록이 낡는다 — 하루에 PR 여섯이 머지됐다
- 위험 — 실패 양식: 정비 PR 끼리나 열린 PR 과 같은 판으로 올라 설치본이 수리를 받지 못한다 — 이슈 #470
- 위험 — 실패 양식: 원칙 번호를 한꺼번에 걷다가 보안 확인이 약해지거나 테스트가 무더기로 실패한다 — 번호가 있어야 통과하는 단언이 있다
- 위험 — 실패 양식: 부르는 곳이 없다고 지운 것이 도는 로드맵이나 머지 전 브랜치에서 불린다 — Lookout 수집기 다섯
- 위험 — 실패 양식: 테스트 정리가 승인에서 막히거나 승인이 훑어보기가 된다 — docs/testing.md 는 PR 마다 표와 승인을 요구한다
- 위험 — 실패 양식: 메모리를 되돌릴 수 없게 잃거나 도는 다른 세션의 행동을 바꾼다 — git 이력이 없고 모든 워크트리가 함께 쓴다(@S9)
- 위험 — 실패 양식: 새 검사 없이 몇 주에 걸쳐 고치는 동안 다시 낡아 끝났다고 말할 수 없다 — 끝의 기준을 이번에 찾은 것의 처리로 둔다(@S7)

## R3

### 지금 이해
기다림은 열린 PR 의 파일로 좁혔고(S6 이 기록의 라운드 1 Q4 답 「진행 중인 에픽이 고치는 파일」 을 대신한다), 안전 규칙 넷과 도구 없음이 정해졌다.
받는 곳이 없는 미룸은 두 무리다 — 다른 설계가 지휘 맥락 경제 R5 로 넘겼으나 R5 글에 없는 것 스물 안팎(조사 34 – 37 기준, 본체는 일부만 확인), 받는 곳 칸이 「후속 PR」 이나 닫힌 PR 번호인 것. #507 이 이 가운데 15줄을 맡는다.
테스트 쪽 발견은 plugins/spec-distill/tests 128 · quality-gates/tests 68 · shared/tests 54 다.
의심 trigger 는 0건이다 — 바깥 근거와 부딪힌 방향이 없고, 사용자 제약과의 충돌은 S6 이 풀었다.
조사 호출 38/60 · 이 라운드 본체 직접 0
- 확인 RC35 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#머지가 거절됐고 — PR 을 다시 읽지 못한 것(pr 이 빈 값)도 「거절됐고 달라졌다」 로 낸다 [RC35 → OQ4]
- 확인 RC36 — 확인 — plugins/quality-gates/scripts/verdict.py#new_failures — 차등 결과가 없을 때의 기본값이 0 이라 재지 않은 것과 잰 0 이 같다(코드로 읽음) [RC36 → OQ4]
- 확인 RC37 — 확인 — plugins/spec-distill/scripts/conductor_state.py#ledger_rulings — splitlines 로 나눠 U+2028 같은 글자가 든 판정 줄이 잘린다(코드로 읽음) [RC37 → OQ4]
- 확인 RC38 — 확인 — plugins/spec-distill/references/conducting-manual.md#gh pr list --state all --head — 레포를 지정하지 않는다 [RC38 → OQ7]
- 확인 RC39 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#--leader — 따옴표 안내가 없어 `--leader Opus 5.6` 이 종료 코드 2 로 끝난다(돌려 봄). 열린 #508 의 바뀐 줄에도 그 안내가 없다 [RC39 → OQ7]
- 확인 RC40 — 반증 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#PR= — 그 자리는 플러그인 루트 변수로 PR 을 여러 번 쓰고, 조사 24 의 주장은 쓰는 곳이 없다는 것이었다 [RC40 → OQ8]
- 확인 RC41 — 확인 — shared/codex/runner_common.sh#grep -l runner_common.sh — 재귀 grep 은 심볼릭 링크를 건너뛴다(작은 폴더로 돌려 봄). 주장이 권한 -r 로도 고쳐지지 않는다 [RC41 → OQ4]
- 확인 RC42 — 미확인 — plugins/quality-gates/scripts/qg-worktree.sh#clear_stale_copy — 다른 저장소의 worktree 를 지울 수 있다는 것은 코드로만 읽었고 재현하지 않았다. 그 이름의 자리에 있어야 해 드물다 [RC42 → OQ4]

### 다음 결정
OQ2: 나누는 기준 · 추천: 영역별로
OQ8: 테스트 · 추천: 고치되 겹치는 것은 지운다
OQ7: 받는 곳 없는 미룸 · 추천: 이 로드맵이 받아 정한다
방향 · 남은 것 확인(skepticism · open_questions) · 추천: 없음 — 사용자가 고른다

### 질문
네 질문을 함께 물었다.
1. 나누는 기준 — 「영역별로」 · 「피해 순서로」 · 「종류별로」
2. 쓸모가 약한 테스트 — 「고치고, 겹치는 것은 지운다」 · 「늘 통과하는 것만 고친다」 · 「다른 정비에 걸리는 것만」
3. 받는 곳이 없는 미룬 일 — 「이 로드맵이 받아 정한다」 · 「원래 로드맵에 돌려준다」 · 「전부 목록으로 여쭙다」
4. 다시 따져 볼 방향 — 「없다, 이대로 간다」 · 「새 검사 금지를 다시 본다」 · 「지난 기록물을 다시 본다」

### 답
→ S10 · S11 · S12 · S13

### 조사 40 — repo-researcher · R3 · 묶음 5
~~~~
작업 트리: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup (아래 경로는 모두 이 트리 기준 상대경로)

확인 방법: 읽기와 검색만 했다. 테스트와 스크립트는 돌리지 않았으므로, 동작에 관한 말은 코드를 읽고 판단한 것이다.
줄임: `SD/` = plugins/spec-distill/, `QG/` = plugins/quality-gates/, `PI/` = plugins/project-init/, `specs/` = docs/superpowers/specs/, `roadmaps/` = docs/superpowers/roadmaps/

## ① 표

| 표본 | 판정 | 해 | 고치는 법 | 근거 |
|---|---|---|---|---|
| 25-RC16 | 맞음 | 그대로 | 맞음 | shared/docreview/scripts/docreview_state.py:12(D13 만 계획 이름 있음)·181·1141·1788·1917·2071·2211·2554, docreview_route.py:446(P9), shared/tests/test_docreview_procedure_paths.sh:6 |
| 28-RC9 | 맞음 | 그대로 | 맞음(338행의 출력 글도 함께) | shared/entry/check_invocation_surface.py:2·20-31·33·338 대 specs/2026-10-09-skill-only-surface-design.md:192-196 |
| 37-RC11 | 맞음 | 그대로 | 맞음 | SD/skills/context-build/references/finishing.md:607 대 :468·471(나눈 일은 이 선택지 대신 로드맵 잡기) |
| 05-RC17 | 맞음 | 그대로 | 맞음(단 `ahead` 설명은 남긴다. differential-test.md:77 이 쓴다) | shared/test-selection/resolve-baseline.sh:18-37. `same_as_head` 를 읽는 곳은 테스트뿐. 같은 트리 판단은 diff-test-results.py:174·259 |
| 03-RC11 | 맞음 | 그대로 | 맞음 | PI/skills/project-init/SKILL.md:237·285, PI/CHANGELOG.md:303(docs-lint 제거), hooks/post-tool-use.py:557·589·670 |
| 08-RC11 | 맞음 | 그대로 | 맞음 | SD/README.md:78 은 여덟만. SD/agents/steelman-builder.md:5 · integration-reviewer.md:13 · relay-checker.md:14 도 쓰기 도구 없음 |
| 26-RC18 | 맞음 | 그대로 | 맞음 | shared/tests/test_plugin_root_no_cwd_fallback.sh:85-86·131. plugins 안 `PA=` · `$PA` 0건, `plugins/*/commands/**` 0개, PI SKILL.md:30 이 `$PI` |
| 36-RC1 | 일부만 맞음 | 내림(낮음) | 바꿔야 함 — 승인된 판단과 부딪히니 사용자 결정이 먼저이고, 고쳐도 기준 사본까지 실패한 갈래에만 | SD/scripts/merge_check.py:478-501·719-724. :496 갈래(기준 사본이 통과)의 0개는 실제로 잰 0. specs/2026-11-21-suite-time-cut-design.md:397(L16, 「사람이 정한다」) |
| 29-RC11 | 맞음 | 그대로 | 맞음(지우면 A9 의 사유 단언을 남기기로 한 specs/2026-12-09-drop-version-floors-design.md:328 Ruling 9 도 뒤집는다) | shared/python/devbrew-python.sh:48·59-60. 이름 검색에서 읽는 산 코드는 shared/tests/test_python_floor.sh:224 뿐 |
| 36-RC13 | 일부만 맞음 | 그대로 | 맞음(R5 「옛 장치 정리」 몫으로) | SD/references/conducting-manual.md:23-25 대 conducting-step-5.md:10·12·13. 「R5 범위에 없다」 는 틀림: roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md:138 |
| 15-RC17 | 맞음 | 그대로 | 맞음 | shared/deps/check_deps.py:9·47, 호출 열 곳(PI 1 · QG 2 · SD 7), SD/tests/test_reviewing_brief_skill.sh:125 |
| 06-RC13 | 맞음 | 내림(낮음 — README 가 이미 밝힌다) | 맞음(정할 거리. QG/tests/test_codex_profile_arg.sh 가 이 링크를 쓴다) | QG/README.md:58. skill 의 호출 0건, artifact-critique SKILL.md:244 는 언급뿐 |
| 06-RC1 | 맞음 | 그대로 | 맞음 | shared/docreview/references/reviewing-document.md:23·67·73. 배포 프로필은 brief · design-doc · generic 셋 |
| 25-RC8 | 맞음(03-RC11 과 같은 결함) | 그대로 | 맞음 | PI/skills/project-init/SKILL.md:78·250·274·285, PI/tests/test_command_contract.py:337·470 이 제목 글자를 잰다 |
| 22-RC4 | 맞음 | 그대로 | 바꿔야 함 — 지우지 말고 지금 값으로 다시 잡는다. 지우면 finishing.md · roadmap-draft 몫의 상한이 없어지는 것으로 보인다(다른 상한은 intent-sync 500 · context-build SKILL 668 만 찾음) | SD/tests/test_stage_read_budget.sh:16-17. 줄 수 375 · 1368 · 501 일치 |
| 03-RC5 | 맞음 | 그대로 | 맞음 | docs/git-workflow/commit-conventions.md:17·39·89-100, pr-process.md:37 대 CLAUDE.md 「Git Workflow」 |
| 17-RC31 | 맞음 | 그대로 | 맞음 | QG/tests/test_agent_color.sh:10. 나머지 여섯도 cd 없음. tools/suite/run-all.sh:13 이 루트로 옮겨 스위트에서는 안 드러남 |
| 06-RC19 | 맞음 | 그대로 | 맞음 | SD/templates/interview-seed-audit-template.md:6·67-69·79-81 대 intent-sync SKILL.md:255. SD/scripts/seed_review_log.py:45-46·119 가 이 파일을 읽음 |
| 16-RC16 | 맞음(전체 실행일 때) | 그대로 | 바꿔야 함 — 「0개면 실패」 는 전체 실행에만. 부분 실행은 0개가 정상일 수 있다 | tools/suite/run-all.sh:235-282, 부분 실행은 :207·218, specs/2026-11-21-suite-time-cut-design.md:205 |
| 28-RC11 | 맞음 | 그대로 | 맞음(자리가 더 있다: RC4) | shared/codex/detect_codex.sh:31·49, docreview_route.py:764·876·923, SD/tests/test_no_write_matcher_hooks_repo.sh:42. CLAUDE.md 는 28줄 |
| 27-RC15 | 맞음(내 셈으로는 46행. 몇 행은 지금 범위의 「이전」 에도 든다) | 그대로 | 맞음(범위를 넓히는 것은 사용자에게 묻는다) | 같은 economy roadmap.md:138, specs/2026-11-25-team-layout-repairs-design.md:567 |
| 11-RC23 | 일부만 맞음 | 그대로 | 바꿔야 함(일부) — :807 은 괄호에 `team_status.Reader.progress` 가 이미 있으니 「R1 의」 만 뗀다 | SD/references/team-files.md:557 은 「## §9 시작 묶음」 으로 번호가 있다. 11–14 가 빈 것(:636→:854), 걸음표에 번호 없음(:789)은 맞음 |
| 04-RC4 | 맞음 | 그대로 | 바꿔야 함 — 그냥 앞으로 옮기면 앞 실행이 끝난 세션에서 공지가 두 번 난다 | QG/scripts/setup-qg.sh:267-271·324-326. quality-pipeline SKILL.md:80-81 이 setup 을 두 번 부를 수 있음. QG/tests/test_setup_qg.sh:94 는 「정확히 한 줄」 |
| 22-RC29 | 일부만 맞음 | 그대로 | 바꿔야 함 — test_team_layout.py:60 은 남긴다 | SD/tests/test_team_layout.py:60 은 거절이 아니라 「걷은 이름을 팀 · 과제 이름으로 다시 받는다」 를 잰다. 거절은 test_start_bundle.sh:215 · test_team_sync.sh:271 · test_team_rules.py:68 |
| 14-RC16 | 맞음 | 그대로 | 바꿔야 함 — 「걷을 대상으로 세지 않는다」 는 맞음. 「기본 형식」 으로 이름만 바꾸면 E5 가 새 형식을 기본으로 켤 때 다시 틀려진다 | docs 에 `^layout:` 0건, 로드맵 11개. SD/scripts/roadmap_write.py:671, merge_prep.py:69, economy roadmap.md:98-100(E5) |
| 17-RC26 | 일부만 맞음 | 그대로 | 바꿔야 함 — model 단언만 전체 락에 맡길 수 있다(변이 테스트의 짝도 함께 고친다). tools 의 정확한 목록 단언은 남긴다 | QG/tests/test_agent_frontmatter_keys.sh:55 는 금지 이름 일곱만 막고 WebFetch · WebSearch 가 없다. 개별 테스트 :9-12 는 `Read, Grep, Glob` 전체 일치. test_agent_model_mutation.sh:24-34·68-76 |
| 18-RC16 | 맞음 | 그대로 | 맞음 | quality-pipeline SKILL.md:83·91 대 :1322-1329. differential-test.md:93 도 지움. QG/README.md:240 「한 번만 지난다」 |
| 27-RC16 | 맞음 | 그대로 | 맞음 | specs/2026-11-19-conductor-state-branch-design.md:431·437·444. `conductor_mail*` 파일 0개. economy R5.md:62 의 OQ46 「열림」 |
| 27-RC6 | 맞음 | 그대로 | 맞음(로드맵 범위 고침은 재분해 절차와 사용자 승인) | roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md:78, E9.md:22, inventory/refresh-2026-12-21/E9.md:595-618 |
| 13-RC16 | 일부만 맞음 | 그대로 | 바꿔야 함(일부) — AC 문장 좁히기는 맞음. 소비자 수는 빼지 않아도 된다 | SD/scripts/check_brief.py:4-8 대 :228·976·1023·1401·1500. :62-64 의 「세 소비자」 는 정규식을 따로 갖던 옛 사정의 서술 |

## ② 수

- 판정: 맞음 24 · 일부만 맞음 6 · 틀림 0 · 확정 못 함 0
- 해: 그대로 28 · 내림 2(36-RC1, 06-RC13) · 올림 0
- 고치는 법: 맞음 21 · 바꿔야 함 9(그 가운데 11-RC23 · 13-RC16 은 일부만)

## ③ 까닭

- **일부만 맞음 여섯은 핵심은 맞고 곁들인 말이 틀렸다.**
  - 있는 것을 없다고 함: 11-RC23(§9 번호), 36-RC13(R5 의 「옛 장치 정리」)
  - 다른 것을 같다고 봄: 22-RC29(받음을 거절로), 17-RC26(금지 목록 검사를 정확한 목록 검사로)
  - 갈래나 때를 놓침: 36-RC1(실제로 잰 0 까지 「늘」 에 넣음), 13-RC16(옛 서술을 지금 셈으로 읽음)
- **판정보다 고치는 법이 더 자주 어긋난다.** 적힌 대로 하면 새 문제가 나는 것은 04-RC4(공지 두 번), 16-RC16(부분 실행이 실패로 바뀜), 22-RC29 · 17-RC26 · 22-RC4(다른 데서 재지 않는 검사가 사라짐)다.
- **승인된 설계와 부딪히는 것은 36-RC1 하나다**(L16). 29-RC11 은 지우는 쪽을 고르면 Ruling 9 와 부딪힌다. 「문서를 동작에 맞추라」 고 했는데 실은 동작이 틀린 경우는 이 30건에서 찾지 못했다.

## ④ repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "shared/docreview/scripts/run_docreview_codex_reviewer.sh"
    anchor: "배포 프로필 넷과"
    line: 271
    claim: "주석이 배포 프로필을 넷이라 하지만 지금은 brief · design-doc · generic 셋이다. 06-RC1 과 같은 뿌리(걷힌 seed 프로필)다."
    touches: []
    decides: []
  - id: RC2
    path: "tools/suite/run-all.sh"
    anchor: "only_present"
    line: 207
    claim: "목록을 받아 도는 부분 실행은 그 트리에 없는 테스트를 건너뛴다. 새 테스트만 고른 기준 사본에서는 대상 0개가 정상이라, 0개를 일괄 실패로 바꾸면 merge_check 의 대조가 깨질 수 있다(코드로 읽은 것)."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "\"$QG/scripts/setup-qg.sh\" --ensure --session-id \"<session-id>\" $ARGUMENTS || exit"
    line: 80
    claim: "P2 는 --ensure 로 setup 을 부르고, result.md 에 「## 판정」 이 있으면 같은 $ARGUMENTS 로 한 번 더 부른다(81행). 제거된 인자의 공지가 빠지는 것은 판정 없는 result.md 가 이미 있을 때뿐이다."
    touches: []
    decides: []
  - id: RC4
    path: "tools/adjudication/check_wiring.py"
    anchor: "그런데도 CLAUDE.md 의 요구(\\\"판정기가 항목을 버리면 센다\\\")를"
    line: 92
    claim: "지금 CLAUDE.md 에 없는 규칙을 근거로 드는 자리가 28-RC11 의 목록보다 많다. 이 파일 92 · 121 · 218행, shared/codex/runner_common.sh:65, shared/docreview/scripts/docreview_route.py:600, shared/tests/test_docreview_agents.sh:30, test_runner_disposition.sh:17, test_skill_cost_class_place.sh:3. 92 · 121행은 주석이 아니라 문자열이며, 화면에 나가는지는 확인하지 못했다."
    touches: []
    decides: []
  - id: RC5
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "지휘자 없이 도는 흐름을 남길지는 옛 장치를 정리하는 에픽이 정한다"
    line: 484
    claim: "손 절차(conducting-manual.md)를 남길지는 옛 장치를 정리하는 에픽의 몫이고, economy 로드맵 R5 범위(roadmap.md:138)에 「옛 장치 정리」 가 있다. 같은 설계 541행도 R5 로 넘긴 행인데 27-RC15 의 목록(529–533)에는 빠졌다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/quality-gates/tests/test_agent_frontmatter_keys.sh"
    anchor: "FORBIDDEN_NAMED=\"Write Edit MultiEdit NotebookEdit Agent Bash Monitor\""
    line: 55
    claim: "전체 agent 락의 금지 목록에는 WebFetch · WebSearch 가 없다. 문서 비평 agent 둘에 웹 도구가 더해지는 것은 이 목록으로는 걸리지 않고, 정확한 목록을 재는 개별 테스트가 잡는다."
    touches: []
    decides: []
  - id: RC7
    path: "docs/superpowers/specs/2026-12-09-drop-version-floors-design.md"
    anchor: "Ruling 9"
    line: 328
    claim: "DEVBREW_PYTHON_IGNORED 의 사유 글자를 재는 A9 단언을 남기기로 정해 두었다. 이 변수를 지우면 shared/tests/test_python_floor.sh 의 그 단언과 이 판단을 함께 바꿔야 한다."
    touches: []
    decides: []
unanswered: "없음 — 다만 테스트를 돌리지 않아 04-RC4 · 16-RC16 · 36-RC1 의 동작은 코드로 읽은 것이다."
```
~~~~

### 조사 41 — repo-researcher · R3 · 묶음 5
~~~~
표본 30개를 모두 원본 파일과 견줬다. Read · Grep · Glob 으로만 봤고, 테스트나 명령은 돌리지 않았다. 바꾼 파일은 없다.
트리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이다. 아래 경로는 모두 이 뿌리에서 상대로 적었다.

## ① 표

| 표본 | 판정 | 해 | 고치는 법 | 근거 |
|---|---|---|---|---|
| 28-RC14 | 맞음 | 그대로 | 맞음. 승인 설계 AC4(2026-11-22-session-workers-design.md:295)는 글자 일치를 요구하지 않아 대조를 끊어도 된다 | plugins/spec-distill/tests/test_conductor_dispatch_reference.sh:150-153 이 설계 펜스와 assert_eq |
| 18-RC13 | 맞음 | 내림(낮음). 지금 적힌 수 9 는 맞다 | 맞음. 지우면 docs/removed-tests.md 에 적는다 | test_runner_adapters.sh:84 는 한 줄 grep, differential-test.md:176-177 은 줄이 갈림. README.md:39·92 만 걸린다 |
| 05-RC14 | 맞음 | 그대로 | 맞음. 조각 함수들은 gen_files.py:353 이 쓰니 남긴다. test_qg_nonce.py:105-222 의 경로 따옴표 케이스는 옮긴다 | qg_nonce.py:195·347. quality-pipeline SKILL.md:451 은 `gen_files.py slot` 을 부른다 |
| 22-RC32 | 맞음 | 그대로 | 맞음. docs/testing.md:189 절차를 따른다 | plugins/spec-distill/tests/test_team_docs.py:237-274 외 적힌 줄 전부 |
| 06-RC2 | 맞음 | 그대로 | 맞음. shared/tests/fixtures/docreview/cases*.sh 도 seed 픽스처를 쓰니 함께 본다 | docreview_state.py:2103-2128. 배포 프로필은 generic · brief · design-doc 셋 |
| 27-RC12 | 맞음 | 그대로 | 맞음 | 2026-11-24-leader-step-guides-restart-design.md:539, conductor-economy roadmap.md:89·93, prs/506.md:8·34 |
| 04-RC14 | 맞음 | 그대로 | 맞음 | run_codex_reviewer.sh:15-16. quality-pipeline SKILL.md:15-16 의 허용은 entry_preflight 한 줄 |
| 09-RC7 | 맞음 | 내림(낮음). 대개 뜻이 옆에 있다 | **바꿔야 함.** 번호를 무는 테스트가 있다: test_stage_prose_trim.sh:85-86(P17·P21·P23 이 남아야 통과), test_interview_state_flow.sh:299, test_check_verbatim_coverage.sh:115-135, test_brief_no_statement_cap.sh:65, test_decompose_surface.sh:225, test_end_gates.sh:104. 이 단언을 풀지가 먼저다 | trivia-escape.md:3·10, compression.md:70. philosophy 파일 0건 |
| 05-RC28 | 맞음 | 그대로 | 맞음 | synthesize_findings.py:11-23 에 없고 :910 에 옵션이 있다 |
| 37-RC10 | 맞음(로드맵 안의 막힘에 한해) | 그대로 | **바꿔야 함.** 승인 설계 2026-12-09-roadmap-unsettled-design.md:90-92 가 「로드맵 안의 막힘은 의존 칸이 맡는다」 로 정했다. 알림을 더하려면 사용자 결정이 먼저다. 「준비된 다음 에픽」 에서 빼는 절반은 맞다 | conducting-step-3.md:5·13, conducting-resume.md:27, conducting-step-6.md:4 |
| 03-RC2 | 맞음 | 그대로 | 맞음(사용자 결정 필요). 같은 근거가 2026-09-02-seam-channel-verification-design.md:174·778 에도 있다 | plugins/project-init/hooks/post-tool-use.py:53·582·587-590 |
| 07-RC16 | 일부만 맞음 | 그대로 | **바꿔야 함.** `grep -rl` 은 재귀 중 심볼릭 링크를 따라가지 않아 링크로 깔린 러너를 놓친다. `plugins/*/scripts/*` 처럼 파일을 넘겨야 한다 | codex_prompt_common.py:3, runner_common.sh:6. 「네 빌더」 는 과거 서술(build_artifact_codex_prompt.py:17-18) |
| 07-RC32 | 일부만 맞음 | 그대로 | 맞음 | synthesize_findings.py:346, synthesize_artifact_findings.py:107. 가리킴은 setup-qg.sh:185·230 쪽에만 있다 |
| 20-RC9 | 맞음 | 그대로 | 맞음 | shared/settings/team_layout.py:240. `.inbox(` 는 plugins · shared · tools 에서 테스트만 부른다 |
| 37-RC2 | 맞음(조건부: 다른 서버 자식이 `hc ls` 에 뜨는지는 아무도 재지 않음) | 그대로 | 맞음. 2026-11-29-mail-retire-remote-spawn-design.md:333 이 「설계에 없는 동작」 이라 미뤘으니 그 받는 곳과 맞춘다 | conducting-step-1.md:8 |
| 07-RC9 | 맞음 | 그대로 | 맞음 | quality-gates README.md:450 과 qg-gc.py:13·117 |
| 05-RC3 | 맞음 | 내림(낮음). 정의가 14줄 아래에 있다 | 맞음. check-review-scope.sh:10 도 함께 | quality-pipeline SKILL.md:316·330·821, check-review-scope.sh:7·53-54 |
| 19-RC21 | 일부만 맞음 | 그대로 | 맞음(B-2 단언만). 285행은 남긴다 | test_brief_review_entry.sh:285 는 CI_FILES 전체, test_conducting_interview_stage.sh:271 은 B-4 블록만 본다 |
| 24-RC5 | **틀림** | 그대로 | **바꿔야 함.** PA 만 PI 로 고치고 PR 경고는 남긴다 | reviewing-brief/SKILL.md:40 `PR="${CLAUDE_PLUGIN_ROOT}"` 외 여러 줄. project-init SKILL.md:29 는 PI |
| 24-RC25 | 맞음 | 그대로 | 맞음 | shared/tests/test_docreview_agents.sh:4·36-38·43·45 |
| 15-RC14 | 맞음 | 그대로 | 맞음 | repo_defaults.py:32-34·546, legacy_names.py:55. artifact-dashboard 로드맵 E5.md:78 은 TEXT_KEYS 를 근거로 인용만 한다 |
| 18-RC6 | 맞음 | 그대로 | 맞음 | test_synthesize_recritic.sh:8-10·16-17·636. SKILL.md:781·834 가 `--emit-verdict` 를 켠다 |
| 02-RC6 | 맞음 | 그대로 | **바꿔야 함.** SessionStart 안내는 승인 설계 2026-09-21-python-floor-and-uv-design.md:339(AC7)·:519(D26)가 정했고, README.md:42 는 「남아 있다」 고 적는다. 사용자 결정이 먼저이고, test_python_floor.sh A8 · A9 · A14 도 함께 걷어야 한다 | devbrew-python.sh:48-49·59-60·115-121, hooks.json 은 PostToolUse 하나 |
| 03-RC20 | 맞음 | 그대로 | 맞음 | README.md:31-34·59, marketplace.json:10·16·22, external_plugins 0건 |
| 27-RC13 | 맞음(E4 머지는 결과 문서가 이 트리에 있는 것으로만 봄) | 그대로 | 맞음. E5 의 범위 정본은 roadmap.md:70 이라, 거기에 더하는 것은 사용자 결정이다 | 2026-12-08-qg-generated-files-design.md:404-407·409, replay-results.md:305, E5.md:266, roadmap_model.py:839-840 |
| 28-RC12 | 맞음 | 내림(낮음). 행동은 같다 | 맞음 | quality-pipeline SKILL.md:1475·1490, test_differential_procedure.sh:105 |
| 04-RC5 | 맞음(07-RC9 와 같은 자리, 같은 사실) | 그대로 | 맞음 | README.md:450 과 qg-gc.py:13·117 |
| 14-RC18 | 맞음 | 그대로 | 맞음. 행을 지울 때는 test_switch_tables.sh:100-125 기대값과 README 표를 함께 고친다. 훅도 은퇴 행을 읽는다(post-tool-use.py:611) | entry_preflight.py:174. 「은퇴 예정」 행 0건 |
| 03-RC10 | 맞음 | 그대로 | 맞음. 전제 단언(202-204행)과 도우미 `_shipped_validator_subjects` 도 함께 지운다 | plugins/project-init/tests/test_command_contract.py:215-222, project-init SKILL.md:304 |
| 34-RC8 | 맞음 | 그대로 | 맞음. 이미 알려져 #265 로 미룬 일이다. #506 은 대조 agent 를 지우므로 그 뒤 남는 것은 번호 겹침이다 | conducting-step-2.md:3·5, conductor-dispatch.md:61·63, 2026-10-17-epic-conductor-design.md:535 |

## ② 수

- **판정:** 맞음 26 · 일부만 맞음 3 · 틀림 1 · 확정 못 함 0. 07-RC9 와 04-RC5 는 같은 결함이라, 서로 다른 결함은 29개다.
- **해:** 그대로 26 · 내림 4(18-RC13 · 09-RC7 · 05-RC3 · 28-RC12) · 올림 0.
- **고치는 법:** 맞음 25 · 바꿔야 함 5(09-RC7 · 37-RC10 · 07-RC16 · 24-RC5 · 02-RC6).

## ③ 까닭

- **틀림(24-RC5):** 「없다」 고 한 `PR=` 대입이 reviewing-brief SKILL 에 여럿 있다. 이름을 끝까지 찾지 않은 부재 주장이다.
- **일부만 맞음(07-RC16 · 07-RC32 · 19-RC21):** 핵심 사실은 맞지만 곁가지가 지나쳤다. 과거 서술을 지금 수로 읽었고, 한쪽만 가리키는 주석을 「서로」 라 했고, 범위가 다른 두 단언을 같다고 봤다.
- **고치는 법이 어긋난 다섯:** 09-RC7 은 지금 있는 테스트와, 37-RC10 · 02-RC6 은 승인된 설계와 부딪힌다. 07-RC16 은 제안한 명령이 여전히 링크를 놓치고, 24-RC5 는 필요한 경고를 지운다.

## ④ repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "shared/codex/runner_common.sh"
    anchor: "grep -l runner_common.sh plugins/*/scripts/"
    line: 6
    claim: "소비자를 찾는 명령이 폴더를 넘겨 파일을 찾지 못한다. -r 을 붙여도 링크로 깔린 러너는 놓쳐, 9-11행의 「링크를 따라가 두 경로로 잡는다」 와 맞지 않는다(글로 판단, 돌려 보지 않음)."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "PR=\"${CLAUDE_PLUGIN_ROOT}\""
    line: 40
    claim: "플러그인 루트 변수로 PR 이 실제로 쓰인다. shared/tests/test_plugin_root_no_cwd_fallback.sh:85 의 이름 목록에서 틀린 것은 PA(실제는 PI)뿐이다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/tests/test_stage_prose_trim.sh"
    anchor: "철학 번호(P17 · P21 · P23)가 남아 있다"
    line: 85
    claim: "원칙 번호가 남아 있어야 통과하는 단언이 있다. 앞단 글에서 번호를 걷으면 붉어진다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/agents/blind-spot-prober.md"
    anchor: "정의 없는 P 번호 인용"
    line: 36
    claim: "정의 없는 원칙 번호가 09-RC7 이 세지 않은 자리에도 있다: 이 파일 36 · 107, coverage-mapper.md:112, steelman-builder.md:51 · 140, reviewing-brief SKILL.md:370 · 724, spec-review SKILL.md:339 · 371 · 785 · 786 · 792."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/quality-gates/scripts/check-review-scope.sh"
    anchor: "consumed by SKILL.md Step 1b → 4.5"
    line: 10
    claim: "05-RC3 과 같은 옛 Step 4.5 가리킴이 이 줄에도 하나 더 있다."
    touches: []
    decides: []
  - id: RC6
    path: "docs/superpowers/specs/2026-09-02-seam-channel-verification-design.md"
    anchor: "커밋 경고를 모델에게 보내지 않는 「재발동」 근거"
    line: 778
    claim: "03-RC2 가 틀렸다고 한 「재발동」 근거가 승인된 설계(174 · 778행)에도 있다. 동작을 바꾸면 설계와 달라진다."
    touches: []
    decides: []
  - id: RC7
    path: "plugins/spec-distill/scripts/conductor_sync.py"
    anchor: "견줄 줄"
    line: 450
    claim: "스크립트는 목록에 이름이 없는 줄을 「견줄 줄」 로만 내고 지우라고 하지 않는다. 지우라는 말은 conducting-step-1.md:8 에만 있다."
    touches: []
    decides: []
  - id: RC8
    path: "docs/superpowers/specs/2026-12-08-qg-generated-files-design.md"
    anchor: "qg_nonce.py split 을 그대로 쓴다"
    line: 277
    claim: "설계는 split 을 그대로 쓴다고 적었지만, 지금 칸 사본 펜스(quality-pipeline SKILL.md:449-451)는 gen_files.py slot 을 쓴다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "`project-init` 플러그인 hook이 `Bash` 호출에서 브랜치 이름과 commit 메시지를 자동 검증합니다"
    line: 304
    claim: "완료 보고는 훅이 Bash 호출에서만 돈다고 말하지만 hooks.json:6 의 matcher 는 Bash|EnterWorktree 다. tests/test_command_contract.py:154 의 「Bash 호출에만 발화」 와 212행 실패 문구도 같은 옛 말이다."
    touches: []
    decides: []
unanswered: "다른 서버 담당자가 `hc ls` 에 뜨는지(37-RC2), E4 의 머지 상태와 이슈 #265 가 지금 열려 있는지는 이 트리만으로 알 수 없다."
```
~~~~

### 조사 42 — repo-researcher · R3 · 묶음 5
~~~~
# pr-leftovers-1.md(#502 – #346) 조사 — 미룬 일 가운데 맡은 곳 없이 남은 것

경로는 모두 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup/` 기준이다. 파일은 1–1274줄 끝까지 읽었다. 테스트와 명령은 하나도 돌리지 않았다(읽기 도구만 있었다). 아래 판단은 코드를 읽은 것이다.

## ① 센 수

단위는 「PR 하나가 미룬 일 한 묶음」 이다. 줄 단위로 센 것이 아니라 손으로 묶은 것이라, 「떠 있음」 말고는 어림수다.

| 갈래 | 수 | 예 |
|---|---|---|
| 끝남 | 약 20 | #474 후속 1–4 → #500. #486 의 부분 문자열 대조. #427 의 계획 번호 없는 알림 줄. #374 빈 파일 관문. #360 secret 문장 락 |
| 사라짐 | 약 7 | #372 의도 점검, #403 plugin-audit, #390 철학 문서, #459 규칙 파일, 닫힌 #365 |
| 맡은 곳 있음(out/ 의 앞 조사와 겹친 것 포함) | 약 22 | #485 → #492. #346 · #378 → #377. #446 · #443 → #457. #475 → #487–#490. #440 → #442. #502 의 「비교 못 한 사실이 안 옮겨짐」 → 열린 #508. 쓰지 않는 mock-codex → out/17 · 18 · 19 · 26 |
| 하지 않기로 함(사용자 결정이거나 PR 이 그대로 두기로 적음) | 약 8 | #496 이 닫은 #396 의 셋. #471 · #465 · #466 의 공시한 한계. #403 의 산문 끄기 변수 확인(`docs/removed-tests.md:263` 에 사용자 승인) |
| **떠 있음** | **14** | 아래 ② |
| 확인 못 함 | 9 | 아래 ③ |

「끝남」 의 일부는 코드가 아니라 뒤 PR 의 글로 판단했다(#462→#463, #385→#381/#382, #410→#401, #384 N10–N25→#404/#435 등).

높음은 없다. 중간 둘은 모두 #502 가 「미룬 사소한 지적」 으로 남긴 것이다. 열린 #508 이 같은 파일을 고치지만 본문은 이 둘을 말하지 않는다. #508 의 diff 는 보지 못했으니, 고치기 전에 그 브랜치를 먼저 확인해야 한다.

## ② 떠 있는 것

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "--leader 리더 모델(보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름)을 붙여 읽어"
    line: 164
    claim: "넘김 글이 `--leader` 값에 따옴표를 치라고 말하지 않는다. `Opus 5.6` 처럼 띄어 쓴 이름을 그대로 붙이면 인자 해석이 실패하고, 글의 「읽지 못하면 두 칸을 빼고」 를 따라 등급 모델과 추론 강도가 빠진 채 뜬다. 같은 뿌리: 같은 파일 181 · 207행, brief-handoff.md:20, epic-handoff.md:7 · 24."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "shared/settings/model_tier.py:88 은 값 하나를 받는 argparse 옵션이라 남는 `5.6` 은 모르는 인자(종료 코드 2)가 된다. PR #502 도 종료 코드 2 라고 적었다. 같은 파일 23행과 context-build/SKILL.md:287 의 펜스는 따옴표를 쓴다. 값이 `opus` 한 낱말이면 문제가 없다."
    fix: "여섯 자리의 `--leader 리더 모델` 을 따옴표 친 꼴로 바꾼다."
    size: 작음
    held_by: "없음. 열린 #508 이 같은 파일을 고친다"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "올리지 않고 막힌 것을 보이며 더 높은 모델을 쓸지 사용자에게 묻는다"
    line: 164
    claim: "하위 agent 로도 보내는 계획 · 구현 · team 틀이 담당자에게 「사용자에게 묻는다」 고 시킨다. 같은 파일 26행의 규칙은 「담당자는 멈춰 돌려보낸다」 이고, 백그라운드 agent 에는 질문 도구가 없다. 같은 뿌리: 181 · 207행."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "conducting-manual.md:12 「백그라운드 agent 에는 질문 도구가 없다」. 구현 틀(175행)과 team 틀(201행)에는 사람 자리에서 돌려보내라는 줄이 있어 덜하다. 계획 틀(162행)은 writing-plans 끝의 질문만 말한다."
    fix: "세 틀의 끝 문장을 「멈추고 리더에게 돌려보낸다」 로 바꾼다. 사용자가 보는 세션이 읽는 brief-handoff.md 는 그대로 둔다."
    size: 작음
    held_by: "없음. #508 은 Sonnet · Haiku 리더일 때 묻는 조건만 고친다고 적었다"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "## 늘 싣는 것"
    line: 32
    claim: "보내는 글에 늘 싣는 열한 항목에 리더 모델이 없다. 26행은 「보내는 글마다 그 줄을 싣는다」 고 한다. 지금 틀에는 줄이 있으니, 틀 없이 글을 짜거나 새 틀을 만들 때만 빠진다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "34–44행 열한 항목을 읽었다. 틀의 157 · 172 · 200행에는 `리더 모델:` 줄이 있다."
    fix: "목록에 한 항목을 더하거나 26행을 가리킨다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "rm -f \"$RD/run-tmp.txt\""
    line: 79
    claim: "실행 임시 폴더를 지우지 못해도 그 경로 기록은 지워, 남은 폴더를 다시 찾을 수 없다. 383행은 기록을 새 경로로 덮어써, 한 실행에서 펜스가 두 번 돌면 첫 폴더를 잊는다. 같은 뿌리: 1450행."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "79 · 1450행에서 `rm -rf … && echo` 뒤의 `rm -f` 는 앞의 성패와 무관하게 돈다. 375행은 끊겨 남은 것을 「다음 실행의 P2 가 지운다」 고 하지만, 기록이 세션 폴더에 있어 같은 세션의 다음 실행만 지운다. PR #437 이 남겼다."
    fix: "폴더가 사라졌을 때만 기록을 지우고, 새로 만들기 전에 앞 기록의 폴더를 지운다. 375행에 「같은 세션의」 를 넣는다."
    size: 작음
    held_by: "없음(#457 에도 없다)"
    확신: 높음
  - id: RC5
    path: "tools/suite/test_mktemp_template.py"
    anchor: "find_bare_mktemp"
    line: 47
    claim: "템플릿 없는 mktemp 를 막는 락이 네 꼴을 놓친다: `-td` · `-tx.XXX` 묶음 옵션, `/tmp` 를 박은 템플릿, 줄 이음 `mktemp \\`, 파이썬 목록 `[\"mktemp\", …]`. 한글이 든 경로의 파일도 말없이 건너뛴다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "63행 정규식은 `t` 로 끝나는 옵션만 잡고 `/tmp` 를 보지 않는다. 24행 WORD 는 앞 글자 따옴표를, 29행 ARG 는 `\\` 를 받지 않는다. 70행은 `git ls-files -s` 를 `-z` 없이 읽어 따옴표로 감싼 경로가 74–77행 접두 검사에서 떨어진다(PR 때 해당 파일 0개). PR #437."
    fix: "네 꼴을 예시와 함께 더하고 `ls-files -z` 로 읽는다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC6
    path: "tools/suite/run-all.sh"
    anchor: "tmp_close"
    line: 59
    claim: "테스트가 자기 임시 폴더를 지우거나 잠그면 남긴 것 0개로 세어 깨끗하다고 본다. 폴더 만들기 실패와 SIGTERM 정리 갈래에는 테스트가 없다고 PR 이 적었다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "`n=\"$(ls -Aq -- \"$TD\" | wc -l …)\"` 는 ls 가 실패해도 0 이다. 테스트가 없다는 쪽은 PR #437 의 글이고 테스트 파일을 열어 확인하지 않았다."
    fix: "ls 가 실패하면 「세지 못했다」 는 FAILED 줄을 낸다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC7
    path: "plugins/quality-gates/tests/test_compute_test_scope_candidates.sh"
    anchor: "support_expands_path_dirs"
    line: 153
    claim: "바뀐 소스에서 `foo_test.py` · `bar.spec.ts` 이름의 테스트를 찾는 규칙과, `# guards:` 를 머리 30줄에서만 읽는 규칙을 직접 확인하는 케이스를 찾지 못했다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "규칙은 shared/test-selection/compute-test-scope-candidates.py:354 · 357 · 206. 테스트에서 `_test.py` 는 0건이고 `.spec.` 은 폴더 넓히기 케이스(128 · 153행)뿐이다. PR #474 가 함께 남긴 bash 실패 · python3 없음은 지금 테스트가 있다(957–987행)."
    fix: "이름 두 꼴과 31줄째 선언의 케이스를 더한다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC8
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "cmd_create"
    line: 290
    claim: "옛 team 형식을 깐 레포에 `designer/CLAUDE.md` 가 남은 채 `designer` 라는 팀을 만들면 거절하지 않는 것으로 읽힌다. 그러면 옛 역할 문서가 새 팀 폴더의 CLAUDE.md 로 남는다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "319–322행은 자기가 쓸 파일만 이미 있는지 본다. 뒤의 team 나무 검사(`_check_team_tree`)가 잡는지는 보지 못했다. PR #473 은 「E5 가 본다」 고 넘겼지만 conductor-context-economy 로드맵의 E5.md 범위 줄에 이 항목이 없다. 이 레포에는 그 폴더가 없다."
    fix: "E5 범위에 한 줄 올리거나, 낯선 CLAUDE.md 가 있으면 알린다."
    size: 작음
    held_by: "PR 글로만 E5. 에픽 범위 글에는 없음"
    확신: 중간
  - id: RC9
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "돌려 봐야 아는 사실"
    line: 281
    claim: "잰 결과를 레포 주장으로 실을 때 경로는 「돌린 파일」 이라고만 한다. gh 나 claude 처럼 레포 밖 도구를 쟀을 때 무엇을 경로로 적을지 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "references/research-claims.md:45 는 path 없는 주장을 금지한다. PR #436 이 남겼고 out/37.md:166 이 「확인 못 함」 으로 둔 항목이다."
    fix: "레포 밖 도구면 경로에 무엇을 적는지 한 구절 더한다."
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC10
    path: "plugins/spec-distill/references/conducting-team.md"
    anchor: "지휘 절차의 문장과 걸음표가 다르면 걸음표를 따른다"
    line: 5
    claim: "막힌 에픽을 건너뛰는 규칙은 걸음 3 지시서에만 있어, 이 문장이 그 규칙까지 덮는다고 읽힐 수 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "이 파일에 막힌 에픽을 말하는 줄이 없다. 3행의 「말하지 않은 것은 걸음 2 · 3 · 4 · 5 의 문장 그대로다」 가 막아 주므로 해석의 여지일 뿐이다. PR #436 · out/37.md:166."
    fix: "막힌 에픽 규칙은 걸음표와 무관하게 지킨다는 구절을 더한다."
    size: 한줄
    held_by: "없음"
    확신: 낮음
  - id: RC11
    path: "plugins/spec-distill/tests/test_finish_pr_merge.sh"
    anchor: "REAL_MKTEMP=\"$(command -v mktemp \"${TMPDIR:-/tmp}/tmp.XXXXXX\")\""
    line: 186
    claim: "일괄 치환이 `command -v mktemp` 에까지 템플릿을 붙였다. 둘째 인자는 뜻이 없고, PR 은 bash 에서 우연히 맞는다고 적었다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "그 줄을 읽었다. PR #437."
    fix: "템플릿 인자를 뺀다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "plugins/quality-gates/tests/test_detect_codex.sh"
    anchor: "=== Case 2: installed + auth + safe version ==="
    line: 19
    claim: "최소 판 검사는 #453 이 걷어냈는데 제목이 아직 「safe version」 을 조건으로 말한다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 낮음
    evidence: "19행을 읽었다. PR #453 「Case 2 의 제목이 낡았다」."
    fix: "제목에서 「safe version」 을 뺀다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/tests/test_qg_review_state.py"
    anchor: "test_render_refuses_approval_kind"
    line: 1458
    claim: "두 테스트의 작은 흠이다. 이 테스트의 종류 이름 단언은 거절 사유가 아니라 사용법 줄로도 통과한다. `test_walk_table.py:271` 의 `PrCacheReason.setUpClass` 는 준비 중 실패하면 임시 폴더를 남긴다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "앞은 1459–1462행(종료 코드 2 와 stderr 의 이름 셋만 본다)과 PR #484 의 글이다. 뒤는 272행에서 만든 폴더를 tearDownClass 에서만 지운다. unittest 는 setUpClass 가 실패하면 tearDownClass 를 부르지 않는다. PR #486."
    fix: "거절 문장 자체를 확인한다. 폴더는 `addClassCleanup` 으로 지운다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC14
    path: "tools/plugin-evals/run_evals.py"
    anchor: "PROVIDER_VARS"
    line: 47
    claim: "평가 실행기가 넘기는 공급자 변수에 Vertex 의 `GOOGLE_CLOUD_QUOTA_PROJECT` · `GCLOUD_PROJECT` 와 Foundry 의 `DEFAULT_IDENTITY_CLIENT_ID` 가 없다. 그 변수에 기대는 환경에서는 평가가 인증에 실패할 수 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "50–56행을 읽었다. PR #349 는 사용자 승인으로 거기서 멈추며 남겼다고 적었으므로 「하지 않기로 함」 으로 세어도 된다. 실제로 실패하는지는 확인하지 않았다."
    fix: "이름 셋을 더하거나, 하지 않기로 했다고 적어 닫는다."
    size: 한줄
    held_by: "없음"
    확신: 중간
unanswered: "아래 ③ 의 아홉 묶음은 남아 있는지 가리지 못했다"
```

## ③ 못 본 것

**확인 못 한 아홉 묶음**
- #484: `test_conducting_loop.sh` 가 관문 문장 앞뒤에 덧붙인 변이를 못 잡는다는 것
- #464: Step 3.5 대조 펜스의 `fail: 읽지 못함` 단언. 같은 글자를 보는 단언은 `test_slot_files.sh:527` 과 `test_qg_nonce.py:283` 에 있으나, 그 펜스를 보는지는 가리지 못했다.
- #453: 픽스처 PATH 의 `/bin` 가정, 의존 표 이름을 두 테스트가 무는 것, 훅 해석기 테스트 A9
- #437: codex 러너 정리 테스트의 약한 칸, 자기 TMPDIR 를 쓰는 테스트 셋, 임시 폴더 기록 관련 빈 칸 셋
- #443: 테스트 빈틈. #457 이 「PR #443 본문에 있다」 고만 가리킨다.
- #436: 걸음 3 의 병렬 질문 문구가 모호하다는 제안
- #486: 과제별로 미룬 Minor 들. 뽑은 줄에 개수만 있고 내용이 없다.
- #367: `test_conductor_sync.py` 가 느리다는 것
- #347: 옛 사본 자리를 손으로 지우는 안내

**방법의 한계**
- PR 본문 원문이 아니라 뽑은 줄만 봤고, 긴 줄은 잘려 있었다.
- 열린 PR 은 `prs/` 의 본문과 파일 목록만 봤다. diff 는 없다.
- `pr-leftovers-2.md` 는 맡은 범위가 아니라 읽지 않았다.
- Grep 은 심볼릭 링크를 건너뛴다. 공유 스크립트는 `shared/` 의 정본에서 봤다.
~~~~

### 조사 43 — repo-researcher · R3 · 묶음 5
~~~~
레포 루트(모든 `path` 의 기준): `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup/`
읽은 자료: `.claude/survey-2026-12-23/pr-leftovers-2.md` 전체와 out/34–37. 도구가 Read · Grep · Glob 뿐이라 명령 · 테스트는 돌리지 않았다. 아래 주장은 모두 코드를 읽은 결과이고, 재현한 것은 없다.

## ① 센 수

이번에 코드나 문서를 직접 열어 가른 것만 셌다. 닫힌 로드맵(#337 · R1–R14)으로 넘긴 행은 묶음으로만 봐서 수에 넣지 않았다. 설계 미룸 표나 E4 · E5 · R5 범위로 간 것도 뺐다.

| 갈래 | 수 | 비고 |
|---|---|---|
| 끝남 | 26 | |
| 대상이 사라짐 | 6묶음 | 의도 점검 agent · plugin-audit · 추천 표시와 글 지침 · 철학 문서 · qg 고치기 반복 질문 · 업그레이드 24시간 창 |
| 맡은 곳 있음 | 9 | #267 둘 · #265 · #442 셋 · #321 · #468 · #377 |
| 떠 있음 | 11 | 아래 RC1–RC11. RC11 은 실측 전이라 의심 수준이다 |
| 확인 못 함 | 약 15 | ③ 에 적음 |

## ② 떠 있는 것

RC1 은 해의 크기로 맨 앞이지만 일어날 가능성은 매우 낮다. 실제로 먼저 볼 만한 것은 RC2 · RC3 · RC4 다.
`held_by: 없음` 은 열린 이슈 · 열린 PR · 로드맵 · 설계문서를 검색해 못 찾았다는 뜻이다. 열린 PR 은 전문을 읽지 않았다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/scripts/qg-worktree.sh"
    anchor: "wt_registered_branch · holds_branch · clear_stale_copy · remove"
    line: 125
    claim: "사본 폴더를 치울 때 이 레포의 `git worktree list` 만 본다. 다른 저장소의 worktree 가 `.claude/worktrees/qg-(base|head)-<sid8>` 자리에 있으면 등록 안 된 폴더로 보고, 브랜치를 쥐고 있어도 `rm -rf` 까지 간다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 높음
    evidence: "같은 파일 43–63 · 125–145 · 287–291. 미룬 자리: PR #301(pr-leftovers-2.md 723행). 재현하지 않았다. 그 이름의 자리에 남의 worktree 가 있어야 하므로 매우 드물다."
    fix: "폴더의 `.git` 파일이 다른 저장소를 가리키면 지우지 않고 알린다"
    size: 작음
    held_by: "없음 (out/07.md 의 같은 파일 항목은 등록 판별이 두 벌이라는 다른 문제)"
    확신: 중간
  - id: RC2
    path: "plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md"
    anchor: "none \"머지가 거절됐고(위 사유) PR 이 물을 때와 달라졌다"
    line: 191
    claim: "머지 명령이 실패한 뒤 PR 을 다시 읽는 일까지 실패하면(`pr=\"\"`), 확인하지 못한 것을 「거절됐고 · 달라졌다」 로 단정하고 `roadmap-merge: NONE` 과 「머지하지 않았다」 를 낸다. 실제로는 머지됐을 수 있다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "191–193행. 200행의 다시 확인 펜스는 판결 줄이 없을 때만 돌아 이 경우를 못 잡는다. 235행 펜스는 같은 상황을 「PR 상태를 읽지 못했다」 로 제대로 가른다. CLAUDE.md 「원칙」 과 어긋난다. 미룬 자리: PR #291(886행)"
    fix: "`pr` 이 비면 「머지됐는지 확인하지 못했다」 로 따로 낸다"
    size: 작음
    held_by: "없음 (받기로 한 F5 → #337 은 닫혔다)"
    확신: 높음
  - id: RC3
    path: "plugins/quality-gates/scripts/verdict.py"
    anchor: "reasons, defect, new_failures = list(args.reason), False, 0"
    line: 360
    claim: "차등 테스트를 재지 않은 실행(kill switch · error-axis)도 판정 줄에 「차등 새 실패 0」 으로 나온다. 판정이 `defect` 면 머리에 사유가 붙지 않아, PR 코멘트의 한 줄만으로는 재지 않았다는 사실을 알 수 없다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "360행 기본값 0 → `--emit-args --reason …` 이 `--new-failures 0` 을 낸다. 호출: SKILL.md:968(kill-switch) · references/differential-test.md:320(error-axis). render_line 236–245 는 not-certified 일 때만 사유를 붙인다. README:353 도 「새 실패 수」 로만 설명한다. 미룬 자리: PR #200(1623행)"
    fix: "재지 않았으면 그 칸을 「안 잼」 으로 낸다. 판정 줄 꼴이 바뀌므로 그 줄을 읽는 쪽과 테스트를 함께 본다"
    size: 작음
    held_by: "없음 (#361 은 낮춘 지적 질문과 게시 꼴만 다룬다)"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/scripts/conductor_state.py"
    anchor: "for l in text.splitlines() if workflow_superpowers.ruling_said(l)"
    line: 447
    claim: "`Ruling` 줄을 `splitlines()` 로 나눠, U+2028 같은 줄 나눔 글자가 든 판정 줄이 중간에서 잘린다. 뒤 조각은 `Ruling` 줄이 아니라서 알림 없이 빠진다."
    touches: []
    decides: []
    kind: 틀린정보
    harm: 중간
    evidence: "같은 꼴: scripts/conductor_ledger.py:1818 · harvest 427–438. PR #339(84행)는 실제로 일어나 설계문서 R14 줄을 손으로 채웠다고 적는다. 드문 일이다."
    fix: "`split(\"\\n\")` 으로 나누거나, 그런 글자가 든 줄을 알리고 거절한다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "plugins/quality-gates/scripts/secret-scan.py"
    anchor: "KNOWN_PATTERNS · normalize"
    line: 52
    claim: "게시 전 비밀값 검사가 코드 펜스와 백틱만 걷고 원문 글자를 본다. HTML 주석 · 굵게 표시 · HTML 엔티티로 쪼갠 키는 검사를 지나가지만 렌더되면 이어져 보인다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "20–55행. publish-comment.sh:155 의 태그 차단은 이미지 · 동영상 류만 막아 `<!-- -->` · 엔티티 · `**` 는 통과한다. README:34 · 182 에도 이 한계 공시가 없다. PR #196(1658–1659행)은 `<input>` · `<object>` · `<iframe>` 도 남겼으나 GitHub 이 그 URL 을 불러오는지는 확인된 적이 없다."
    fix: "검사 전에 주석 · 강조 · 엔티티를 푼 글도 함께 검사하거나, 한계를 README 에 적는다"
    size: 중간
    held_by: "없음 (PR 본문의 「다음 사이클」 뿐)"
    확신: 높음
  - id: RC6
    path: "plugins/spec-distill/references/conducting-manual.md"
    anchor: "gh pr list --state all --head <브랜치>"
    line: 21
    claim: "앞 PR 의 인계 절을 찾는 이 명령만 레포를 명시하지 않는다. fork 나 원격이 여럿인 레포에서는 다른 레포를 읽어 인계 절을 놓칠 수 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 15행은 `gh pr create -R \"$(python3 \"<SD>\"/scripts/gh_repo.py slug)\"` 로 명시한다. 미룬 자리: PR #274(1108행)"
    fix: "15행과 같은 `-R` 을 붙인다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "plugins/spec-distill/references/redecompose.md"
    anchor: "§7 「그만둔다」 갈래"
    line: 134
    claim: "§2 가 먼저 로드맵 브랜치와 전용 worktree 를 만드는데, 「그만둔다」 갈래는 그것을 치우라는 말이 없다. §7 의 `check_bundle_coverage.py <묶음>` 도 어느 사본의 묶음인지 말하지 않는다."
    touches: []
    decides: []
    kind: 공허
    harm: 낮음
    evidence: "§2(21행) 대 §7(134행). 미룬 자리: PR #212(1535–1536행)"
    fix: "그만둘 때 브랜치 · worktree 를 치우는 한 줄과, 검사할 묶음이 어느 사본인지 적는다"
    size: 한줄
    held_by: "없음. 열린 PR #506 · #507 이 같은 파일을 고치므로 합칠 때 겹친다"
    확신: 높음
  - id: RC8
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "묶음 낡음을 재지 못했다"
    line: 720
    claim: "코드는 머리를 읽지 못한 결과 파일에 implement 자리에서도 「묶음 낡음을 재지 못했다 — 머리를 읽지 못했다」 를 낸다. 문서의 사유 목록에는 이 사유가 없고, 그런 implement 파일은 재지 않는다고 적혀 있다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 낮음
    evidence: "720–721행 대 scripts/team_status.py:425–431. 미룬 자리: PR #298"
    fix: "문서 사유 목록에 「머리를 읽지 못했다」 를 더하고 721행을 코드에 맞춘다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC9
    path: "plugins/quality-gates/scripts/qg-worktree.sh"
    anchor: "memo-init · memo-drop"
    line: 309
    claim: "qg 실행이 끝나기 전에 죽으면 `${TMPDIR:-/tmp}/qg-memo.XXXXXX` 폴더가 남고, 다음 실행의 시작 정리가 이것을 치우지 않는다."
    touches: []
    decides: []
    kind: 죽은것
    harm: 낮음
    evidence: "309–338행. SKILL 의 시작 정리는 `qg-run.` 폴더만 본다. 미룬 자리: PR #200(1624행)"
    fix: "시작 정리가 오래된 `qg-memo.*` 도 치운다"
    size: 작음
    held_by: "없음 (#457 의 1번은 uv 잠금 파일이라 다르다)"
    확신: 중간
  - id: RC10
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "bundle_parts · _section4_index"
    line: 415
    claim: "RC · ST 로 끌어온 원문 줄과 `- K<n> — …` 줄은 글자가 달라 `dict.fromkeys` 가 합치지 못해, 같은 위험이 묶음에 두 번 실린다. `_section4_index`(311행)는 §4 본문 들여쓰기를 공백 두 칸으로 다시 써 원문 바이트가 남지 않는다."
    touches: []
    decides: []
    kind: 중복
    harm: 낮음
    evidence: "415–418행 · 311행. 미룬 자리: PR #344(15 · 18 · 20행) · PR #217(1503–1505행)"
    fix: "K 번호로 겹침을 거르고, §4 는 원문 들여쓰기를 그대로 둔다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC11
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "project_doc_max_bytes=0"
    line: 251
    claim: "codex 리뷰는 AGENTS.md 를 끄지만, 신뢰된 프로젝트의 `.codex/config.toml` 이 리뷰 설정에 닿는지는 재지 않았고 그 사실을 알리는 곳도 없다. 실제로 닿는지는 모른다."
    touches: []
    decides: []
    kind: 공허
    harm: 중간
    evidence: "251–261행. 같은 꼴: run_artifact_codex_reviewer.sh:155 · shared/docreview/scripts/run_docreview_codex_reviewer.sh:493. README 의 config.toml 언급은 사용자 codex 폴더뿐이다. 미룬 자리: PR #243(1298행)"
    fix: "한 번 실측해, 닿으면 끄고 못 끄면 README 에 적는다"
    size: 작음
    held_by: "없음"
    확신: 낮음
unanswered: "RC1 · RC2 · RC4 는 실제로 돌려 본 결과가 없고, RC11 은 codex 실측 없이는 결함인지 알 수 없다. 아래 ③ 의 약 15개는 남아 있는지 가리지 못했다."
```

## ③ 못 본 것

**남아 있는지 가리지 못한 항목**
- 원문이 이 트리에 없거나 내용이 특정되지 않음
  - #201 제안 24개, #341 제안 5–14(보관 사본에만 있음)
  - #260 남긴 제안 넷, #206 셋, #291 의 나머지 작은 지적
  - SDD 장부에만 있는 지적, qg 코멘트의 「제외 패치」
- 코드를 끝까지 따라가지 않음
  - #327 timeout 을 뺀 링크 폴더 중복과 merge_check 까닭 갈래
  - #319 사본 계약 락의 임포트 술어 소비자, #338 평가 케이스
  - #298 `team_rules.py` 의 `--ref` 길 U+FFFD 판정, #283 `FRAMING_HEADS` 대 `AUDIT_HEADINGS`
  - #290 얕은 클론 가드 열쇠, #274 「직접 머지」 뒤 지휘자 진입의 origin 먼저 받기
  - #211 Popen 취소 창과 첫 installPath, #200 탭 · 개행이 든 경로
- 도구로 볼 수 없음: #203 · #201 의 실행 비트

**조사 범위의 한계**
- 열린 PR 일곱(495 · 497 · 503 · 504 · 506 · 507 · 508)은 검색만 했다. RC1–RC11 을 고치는 줄은 안 나왔지만 전문은 읽지 않았다.
- 닫힌 로드맵으로 넘긴 행은 하나씩 확인하지 않았다. RC2 처럼 받은 곳이 닫혔는데 남은 것이 더 있을 수 있다.

**곁다리(PR 미룸이 아님)**
- `plugins/quality-gates/tests/e2e-scenarios.md:92` 가 사라진 Gate 2 반복 질문(Retry / Proceed / Stop · `max_gate2_iterations=5`)을 적고 있다. out/07 · 17 · 18 이 같은 파일을 다루지만 이 줄까지 잡았는지는 확인하지 않았다.
~~~~

### 조사 44 — orchestrator · R3 · 묶음 6
- 확인 RC43 — 확인 — docs/plugin-authoring.md#상대 링크 — 기록물과 CHANGELOG 를 뺀 md 의 상대 링크 27개(앞의 20줄보다 넓게, 심볼릭 링크 경로와 CLAUDE.md 까지 셈)를 하나씩 열었다. 끊긴 것 0개다. 이 레포에 없는 둘은 plugins/project-init/templates/project/agents-md-section.md 9행의 것으로, 다른 프로젝트에 복사해 쓰는 템플릿이다. 앵커 둘도 있다 [RC43 → OQ1]
- 확인 RC44 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#열린 PR — 열린 PR 다섯(#495 · #497 · #506 · #507 · #508)의 파일을 다시 받아 path 가 있는 주장 946개(중복 포함, 메모리 조사 둘과 표본 재확인 둘 제외)와 견줬다. 보고에 줄여 쓴 경로(SD/ · QG/ · PI/)도 풀어서 셌다. 고칠 파일이 직접 겹침 251, 이름으로 찾은 짝 테스트까지 넣으면 286, 겹치지 않음 660 [RC44 → OQ9]
- 확인 RC45 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#지휘 영역 — 영역별 겹침(짝 테스트 포함): 지휘 170 가운데 117(피해 높음 · 중간은 57 가운데 43), 앞단 · 리뷰 232 가운데 45, 품질 게이트 210 가운데 62, shared · tools 197 가운데 23, 첫 문서 · 레포 규칙 64 가운데 12, 로드맵 · 기록물 50 가운데 27, project-init 23 가운데 0. 영역은 경로의 낱말로 나눈 어림이다. 통째로 막힌 영역은 없고 지휘가 가장 많이 막혔다 [RC45 → OQ2 · OQ9]
- 확인 RC46 — 확인 — plugins/spec-distill/.claude-plugin/plugin.json#version — 열린 PR 다섯이 모두 이 파일과 plugins/spec-distill/CHANGELOG.md 를 고치고, 셋(#495 · #507 · #508)은 quality-gates 의 같은 두 파일도 고친다. 이 둘까지 기다릴 파일로 치면 두 플러그인의 수리가 전부 막힌다. CLAUDE.md 의 판 올림 규칙은 PR 마다 판을 올리게 하므로 이 두 파일은 어느 PR 이나 함께 고친다 [RC46 → OQ9]

### 조사 45 — orchestrator · R3 · 묶음 7
- 확인 RC47 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#브랜치 — PR 없이 진행 중인 브랜치 여덟(compaction-notice-hook · conductor-epic-briefing · conductor-resource-use · consumer-principles · epic-context-carryover · front-stage-text-strip · lookout-roadmap-views · principles-flow)이 main 과 다르게 고친 파일과 주장 946개를 견줬다. 겹침 100, 그중 열린 PR 과는 겹치지 않아 새로 막히는 것 10이다. 겹침은 consumer-principles 94 · lookout-roadmap-views 6 이고 나머지 여섯은 0이다. 아직 고치지 않은 예약은 세지 않았다 [RC47 → OQ9]
- 확인 RC48 — 확인 — shared/tests/test_version_bump_merge.sh#판 겹침 — 같은 판으로 합쳐진 변경을 잡는 테스트는 있지만 최신 main 을 합친 뒤 돌려야 잡힌다(이슈 #470 의 글). 머지 직전에 판을 다시 정하는 걸음은 산 문서에서 찾지 못했다. 이슈 #470 에는 판을 머지 직전에 고른다는 사용자 결정(2026-12-16)이 적혀 있고 아직 열려 있다 [RC48 → OQ9 · OQ2]

## R4

### 지금 이해
포화 판정이 두 번 「아직」 이었다. 둘째가 짚은 넷 가운데 PR 없이 진행 중인 브랜치와의 겹침(RC47)과 머지 직전 판 고르기(RC48)는 본체가 확인했고 정한 것은 그대로다. 남은 둘은 닫힌 로드맵이 받기로 한 일과, 고치는 법이 승인된 설계 · 테스트와 부딪히는지다.
판정자와 본체의 표시가 다르다 — 판정자는 조사 40–44 가 OQ4 · OQ6 · OQ7 · OQ8 · OQ9 를 바꿨다고 보았고 본체 기록은 비어 있다. 멈춤은 판정자를 따랐다.
조사 호출 42/60 · 이 라운드 본체 직접 2

묶음 8 을 받은 뒤: 피해 높음 · 중간이고 표본에 없던 주장 212건 가운데 92건(테스트만 31 · 설계만 20 · 둘 다 41)은 적힌 대로 고치면 설계나 테스트와 부딪힌다(글자 대조, 테스트는 돌리지 않음, 같은 일이 여러 번 적힌 것 포함). 정한 것은 그대로이고, 에픽마다 고치기 전에 그 설계와 테스트를 먼저 찾는다.
닫힌 곳이 받은 일은 대부분 끝났다. #337 · #268 에서 남은 12건 중 10건은 하지 않음으로 정하고 닫은 것이라, 다시 열지는 사용자에게 묻는다.
조사 호출 50/60 · 이 라운드 본체 직접 3
- 확인 RC49 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#철학 번호 P · AP · Law 는 남긴다 — 주장과 일치. S4(번호를 걷는다)가 더 늦은 사용자 결정이라 이 설계와 AC30 을 뒤집는다 [→ OQ5]
- 확인 RC50 — 확인 — docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md#받는 쪽이 옛 seed 를 읽는 길은 이번에 걷지 않는다 — 주장과 일치. 옛 seed 를 걷는 일은 후속(#487)으로 미뤘다 [→ OQ6]
- 확인 RC51 — 확인 — docs/superpowers/specs/2026-11-22-qg-review-only-design.md#는 그대로 둔다. Task 13 Step 2 — 주장과 일치. e2e-scenarios.md 를 지우거나 줄이려면 이 Ruling 을 다시 정해야 한다 [→ OQ8]
- 확인 RC52 — 확인 — shared/codex/codex_findings_to_yaml.py#|401|403|forbidden|unauthor|credential|quota|billing|subscription|expired) — 주장과 일치. 인증 정규식이 quota 를 받아, 적힌 고치는 법대로면 한도 초과가 auth 로 바뀔 수 있다 [→ OQ4]
- 확인 RC53 — 확인 — shared/entry/entry_preflight.py#켜진 끄기 변수가 있는지 알 수 없다 — 주장과 일치. 진입 skill 의 질문은 같은 때에도 「끄던 변수가 켜져 있지만」 이라고 단정한다. 하지 않음(E6 · #472)으로 닫은 항목이다 [→ OQ7]
- 확인 RC54 — 확인 — plugins/spec-distill/scripts/merge_check.py#("unittest", re.compile(r"^(?:FAIL|ERROR): (.+)$", re.M)) — 주장과 일치. ERROR: 진단 줄이 실패 이름으로 세지고 test_merge_check.sh 의 기대값이 그것을 굳혀 두었다 [→ OQ4]
- 확인 RC55 — 확인 — plugins/spec-distill/skills/context-build/references/saturation.md#컨텍스트 쌓기 중에는 audit 파일이 없다 — 주장과 일치. SKILL 은 mapper 를 못 띄운 사유를 그때 audit §2 에 적으라고 한다 [→ OQ4]
- 확인 RC56 — 확인 — docs/superpowers/specs/2026-10-17-epic-conductor-design.md#이미 머지됐으면 다음 로드맵 수정 PR 본문의 `## 지휘 기록` 절에 적는다 — 주장과 일치. 27-RC17 은 문서와 설계가 같고 동작만 다르다 — 모아서 묻는다 [→ OQ6]
- 확인 RC57 — 확인 — plugins/spec-distill/scripts/roadmap_draft_entry.py#결과물 §7 의 로드맵 자리를 확인하지 못했거나 꼴에 맞지 않다 — 주장과 일치. 폴더가 링크를 거쳐 거절돼도 결과물 탓으로 읽힌다. 하지 않음으로 닫은 항목이다 [→ OQ7]
- 확인 RC58 — 확인 — plugins/spec-distill/scripts/workflow_superpowers.py#for raw in ledger_text.splitlines(): — 주장과 일치. RC37 과 같은 줄 나눔이 한 자리 더 있다 [→ OQ4]
- 확인 RC59 — 확인 — plugins/spec-distill/scripts/raw_source.py#링크이거나 작업 트리 밖인 seed · 기록 파일을 옆 생성기는 따라 읽고 — 주장과 일치. roadmap_write.rel 은 트리 밖이면 Usage 로 멈춘다 [→ OQ7]
- 확인 RC60 — 확인 — docs/superpowers/specs/2026-12-05-remove-plugin-audit-design.md#은 레포 규칙 이름이라 그대로 둔다 — 주장과 일치. Principles Instantiated 절의 제목은 남기고 번호만 걷으면 부딪히지 않는다 [→ OQ5]

### 다음 결정
조사를 더 할지 · 추천: 없음 — 되풀이된 빈 곳이라 사용자가 고른다

### 질문
조사를 한 번 더 할까요, 아니면 여기서 끝내고 로드맵으로 갈까요?
「한 번 더 조사」 — 안 본 두 가지를 조사 agent 로 확인한다
「포화로 보고 종료」 — 안 본 둘은 「확인 못 함」 으로 적고 에픽 설계 때 본다
「컨텍스트 쌓기 종료」 — 충분하다는 판단 없이 끝낸다

### 답
→ S14

### 조사 46 — repo-researcher · R4 · 묶음 8
~~~~
# 닫힌 이슈 #337 · #268 이 받기로 한 일 — 지금 남은 것

뿌리: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` (아래 `path` 는 모두 이 뿌리 기준). 코드 · 문서를 읽기만 했다. 테스트 · 명령은 돌리지 않았다.

## 센 수

항목 66 = #337 표 39행 + #337 표 밖 16(C01–C16) + #268 13행 − 겹침 2(C15=268-7, C16=268-11).

| 가름 | 수 | 풀이 |
|---|---|---|
| 끝남 | 42 | 고친 자리를 확인 33 · 고치지 않고 닫음(결함이 아니거나 의도로 받아들임) 9 |
| 대상이 사라짐 | 8 | |
| 다른 곳이 맡음 | 4 | 모두 #442 |
| 떠 있음 | 12 | 고쳤다는데 한 자리 남음 1 · 「하지 않음」 으로 닫혔지만 현상이 코드에 있음 10 · 받는 곳을 정하지 않음 1 |
| 확인 못 함 | 0 | 항목 통째는 없음. 갈래 둘(502 ④ · C14 의 걸어 보기)은 「못 본 것」 |

가른 규칙(내 판단): 이슈는 「하지 않음」 으로 닫은 항목이 많은데 다섯 갈래에 그 꼴이 없다. 지금도 틀린 정보나 틀린 동작이 나올 수 있으면 「떠 있음」 으로 두고 처분 기록을 evidence 에 적었다. 그렇지 않으면 「끝남(두기로)」 다. **떠 있음 10개는 이미 하지 않기로 닫힌 것이라, 다시 열지는 새 결정이다.** 누가 정했는지는 장부에 495 둘째 갈래만 나온다(처분은 설계자가 냈고 사용자가 받음). 나머지는 에픽 번호만 적혀 있다.

## 항목별 가름

번호는 옛 설계문서 표의 줄 번호다(477–507 앞단 설계 · 404–414 스위치 설계).

| 항목 | 가름 | 연 자리 |
|---|---|---|
| 477 | 끝남 | `test_stage_words.sh` OLD_WINDOW=10. 받은 줄 수 출력만은 두기로 |
| 478 | 끝남(두기로) | 옛 키 알림 반복 · Python 길의 알림 버림은 그대로(`state_path.py#intent_dirs`). 틀린 말은 아님 |
| 479 | 끝남 | `test_legacy_literals.sh` 가 ast 로 읽음 |
| 480 | 끝남(두기로) | `raw_source.py#_chain` 이 링크 · 트리 밖을 거름 |
| 481 | **떠 있음** | RC4 |
| 482 | 끝남 | 함수 없음 |
| 483 | **떠 있음** | RC5 |
| 484 | **떠 있음** | RC6(quality-gates 쪽은 대상 사라짐) |
| 485 | 대상이 사라짐 | 맞출 짝인 quality-gates 시험이 없어짐. `test_legacy_names.py` 에 그 사례는 지금도 없음 |
| 487 | 끝남 | `v0.22.0` 은 일부러 둠 |
| 488 | **떠 있음** | RC2 — 고쳤다고 적혔으나 템플릿 한 자리 남음 |
| 489 (E1 설계 AC7 포함) | 대상이 사라짐 | `CLAUDE.md` 에 그 절 없음 |
| 490 | 끝남(두기로) | 열넷 가운데 열은 남아 있고, 넷(9 · 11 · 13 · 14번)은 intent-sync 를 다시 쓰며 없어짐 |
| 491 | 끝남 | `test_stage_prose_trim.sh:144`. `handoff` 단언은 그 표가 없어짐 |
| 492 | 대상이 사라짐 | intent-sync 에 그 경고 표 없음 |
| 493 | 끝남 | 다섯 자리 확인. `test_check_brief.sh:76` 본문 주석의 「audit 5섹션」 은 실제로 도는 다섯을 말해 결함으로 세지 않음 |
| 494 | **떠 있음** | ① 고침 · ② 두기로(같은 degrade 줄 겹침) · ③ RC9 · ④ RC8 |
| 495 | **떠 있음** | 첫 갈래 고침 · 둘째 RC7 |
| 496 | 끝남(두기로) | 받아들인 짧은 창 |
| 497 | 끝남 | `inside_root` 사유에 절대경로 없음 |
| 498 | **떠 있음** | RC10 |
| 499 | 끝남 | `roadmap-draft/SKILL.md` STOP 행에 우선 문장 |
| 501 | 끝남 | `_check_path` 로 묶음. 나머지 셋은 두기로 |
| 502 | 끝남 | ② ⑤ 는 `test_reviewing_brief_residue.sh:635–660` 확인. ① ③ 은 장부 기록을 따름 |
| 503 | **떠 있음** | RC3 |
| 504 · 505 | 끝남 | `coverage-mapper.md:68` · `reviewing-brief/SKILL.md:336` |
| 506 · 507 | 끝남 | 약한 확인 없음 · 리다이렉트 차례 고침 |
| 404 | 끝남 | `case_branch_holding_other_session_name_worktree` |
| 406 · 409 | 끝남 | project-init `switches.md:13` · README 훅 절 |
| 407 | 대상이 사라짐 | 장부 기록(PR #341). 그 시험 파일은 다시 열지 않음 |
| 408 | **떠 있음** | RC11 |
| 410 · 411 · 412 | 대상이 사라짐 | `plugins/plugin-audit` 없음 |
| 413 | 끝남(두기로) | 「재지 않았다」 는 지금도 사실. 손 확인 뒤 지울 문장 |
| 414 | **떠 있음** | RC1 |
| C01 · C05 | 끝남 | 옛 하위 명령 · 옛 키 인자 없음 |
| C02 | **떠 있음** | RC13(여섯 가운데 399 · 401 · 405) |
| C03 | 끝남 | `test_switch_tables.sh:363–385` 가 이름의 꼴까지 견줌 |
| C04 · C13 | 끝남 | 스위치 설계 582행 |
| C06 | 대상이 사라짐 | plugin-audit |
| C07 | **떠 있음** | RC12 |
| C08 | 끝남 | intent-sync 가 git 최상위 기준 절대경로를 씀 |
| C09 | 끝남(두기로) | `find_specs` 393–394행. 설계가 정한 동작 |
| C10 · C12 | 끝남(두기로) | 거절 글 말투 · CHANGELOG 날짜 차례 |
| C11 | 끝남 | 훅을 말하던 구절 없음 |
| C14 | 끝남 | `pr-merge.md:3–15` |
| 268-1 · 2 · 4 · 8 | 다른 곳이 맡음(#442) | 이슈 본문에 원문 그대로 있음. **8번은 전제가 사라짐** — 부르는 skill 이 없다(out/31 RC58 · 09 · 13 · 14 가 이미 냄, 걷는 일은 #487) |
| 268-3 · 5a · 5b · 6b · 7 · 9 · 10 · 11 | 끝남 | `gh_repo.py#resolve_ssh_host` · `test_brief_body.py:640–696` · `test_resume_candidate_names.sh:64–96` · `count_logged_corrupt` · `context-build/SKILL.md:428` · `roadmap_status.py:213–217` · `test_bundle_coverage.sh:213` · raw docstring 셋 |
| 268-6a | 끝남(두기로) | `cmd_advice` docstring 이 겹침을 택한다고 밝힘 |

## 떠 있음과 곁에서 나온 것

RC1–RC13 이 위의 떠 있음 12항목이다(494 가 둘로 나뉨). RC14 · RC15 는 66에 세지 않은 곁가지다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "질문 `끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면 이 skill 이 그대로 돈다"
    line: 20
    claim: "끄기 변수 표를 읽지 못했을 때도 같은 질문이 떠서, 확인하지 못한 것을 「끄던 변수가 켜져 있다」 고 단정한다. 같은 문장이 진입 skill 여덟에 있다: spec-distill 의 context-build · epic-conductor · intent-sync · roadmap-draft · roadmap-status · spec-review, quality-gates 의 artifact-critique · quality-pipeline."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 중간
    evidence: "shared/entry/entry_preflight.py#unreadable_line 은 「켜진 끄기 변수가 있는지 알 수 없다」 를 낸다. CLAUDE.md 「원칙」 과 어긋난다. 스위치 설계 414행 · E6(PR #472)이 「화면 글을 다듬지 않는다」 로 하지 않음 처분. out/35 는 이 행을 따로 내지 않았다"
    fix: "표를 읽지 못한 갈래의 질문을 「끄기 변수가 켜져 있는지 확인하지 못했다」 로 가른다. 글자를 무는 shared/tests/test_switch_tables.sh:240–285(Q · 절 E2)도 같은 커밋에서 고친다. 두 플러그인 판 올림"
    size: 중간
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/templates/interview-audit-template.md"
    anchor: "집합 포함 검사(N2)이므로"
    line: 136
    claim: "거부 말에서 걷은 꼬리표 N2 가 템플릿 주석에 남아, 읽는 쪽이 풀 곳이 없다."
    touches: []
    decides: [OQ7]
    kind: 죽은것
    harm: 낮음
    evidence: "앞단 설계 488행은 「고침」 이라 적었다. out/37 RC13 과 같다. check_brief.py 의 docstring · 주석에도 같은 꼬리표가 있으나 화면에 나가지 않는다"
    fix: "「(N2)」 를 지운다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/scripts/raw_source.py"
    anchor: "링크이거나 작업 트리 밖인 seed · 기록 파일을 옆 생성기는 따라 읽고 이 모듈은 LOST 로 읽는다."
    line: 33
    claim: "머리 글의 「작업 트리 밖인 기록 파일을 옆 생성기는 따라 읽는다」 가 틀렸다. 옆 생성기도 트리 밖이면 멈춘다. 다른 것은 트리 안을 가리키는 링크뿐이다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 낮음
    evidence: "team_write.py#_framing_from_state 150행이 roadmap_write.py#rel(96–100행)을 거치고, rel 은 realpath 가 트리 밖이면 Usage 로 멈춘다. test_raw_source.py#test_documented_difference_link_seed 도 트리 안 링크만 문다. 앞단 503행 처분 글은 「작업 트리 밖의 기록 파일은 거절한다」 라고 맞게 적었다. out/36 은 문서만 보고 「필요 없어짐」 으로 갈랐다"
    fix: "33행을 「작업 트리 안을 가리키는 링크인 seed · 기록 파일은 옆 생성기가 따라 읽고 이 모듈은 LOST 로 읽는다. 트리 밖이면 둘 다 받지 않는다」 로 고친다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/scripts/control_plane.py"
    anchor: "old_rel.strip(\"/\") != new_rel.strip(\"/\")"
    line: 815
    claim: "새 · 옛 의도 폴더의 겹침을 글자로만 견줘, 대소문자만 다른 설정 값이면 macOS 에서 같은 상태 파일을 두 번 센다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 낮음
    evidence: "interview_state.py#_candidate_dirs(128–137행)는 같은 일을 realpath 로 겹침을 뺀다. 앞단 481행 · E6 이 「사례 없는 드문 설정」 으로 하지 않음 처분"
    fix: "os.path.samefile 로 같은 폴더를 한 번만 읽는다(realpath 는 대소문자를 합치지 못할 수 있어 확인 필요)"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC5
    path: "plugins/spec-distill/templates/interview-audit-template.md"
    anchor: "payload: <YYYY-MM-DD>-<kebab-topic>-context.md"
    line: 3
    claim: "예시 이름이 새 꼴(-context)로 고정돼, 옛 꼴(-interview) 상태 파일에서 이어 쓰면 틀린 이름을 베끼게 된다. 자리: audit 템플릿 3 · 17행, interview-brief-template.md 10행."
    touches: []
    decides: [OQ7]
    kind: 틀린정보
    harm: 낮음
    evidence: "이어 가기는 옛 꼴 이름도 받는다(interview_state.py#resume_candidates 의 state_suffixes). 앞단 483행 · E5 가 「구조 게이트가 잡는다」 로 하지 않음 처분"
    fix: "「<줄기>」 자리표로 바꾼다. 앞선 수용 기준과 그 확인을 함께 봐야 한다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC6
    path: "shared/settings/legacy_names.py"
    anchor: "return fm.get(HEAD_KEY) or fm.get(OLD_HEAD_KEY) or \"\""
    line: 52
    claim: "새 키의 값이 `~` · `null` 처럼 YAML 로는 값 없음인 글자면 그 글자를 경로로 고르고 옛 키를 보지 않는다."
    touches: []
    decides: [OQ7]
    kind: 틀린정보
    harm: 낮음
    evidence: "test_legacy_names.py:31–36 은 빈 문자열만 잰다. 앞단 484행 · E6 이 「정상 흐름에서 생기지 않는다」 로 하지 않음 처분"
    fix: "그대로 두기를 권한다. 고친다면 값 없음 글자를 빈 값으로 본다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "사유가 분해됨 줄의 로드맵 경로나 자리면 결과물 쪽 결함이다"
    line: 65
    claim: "로드맵 폴더의 부모가 링크라서 거절돼도 결과물 탓으로 읽혀, 그 길로는 풀리지 않는 두 길(spec 하나로 · 새 컨텍스트 쌓기)을 권한다. 같은 칸 끝의 「길 둘은 결과물의 글 자체가 틀렸을 때만 보인다」 와도 어긋난다. 둘째 자리는 같은 파일 258행."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 중간
    evidence: "roadmap_draft_entry.py:260–266 이 path-inside 거절을 「결과물 §7 의 로드맵 자리…」 사유로 싣는다. 앞단 495행 둘째 갈래 · E8 이 「사례 없음, 사유에 링크가 보인다」 로 하지 않음 처분(처분은 설계자, 사용자가 받음)"
    fix: "STOP 행과 되돌아가는 길에 「사유가 링크를 거친다는 것이면 레포 배치 문제다 — 사유만 보이고 멈춘다」 를 더한다. 글자를 무는 시험 확인 필요"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "plugins/spec-distill/scripts/raw_source.py"
    anchor: "except ValueError as exc:   # StateUnreadable · SectionsUnreadable · PlaceRefused · 인자 꼴"
    line: 504
    claim: "`is_file()` 이 권한 없음 · 너무 긴 이름에서 OSError 를 내면 잡지 못해, 약속한 `[raw_source] …` 한 줄 대신 traceback 으로 끝난다. is_file 자리: 120 · 129 · 181 · 436 · 469행."
    touches: []
    decides: [OQ4, OQ7]
    kind: 갈라짐
    harm: 낮음
    evidence: "같은 파일 머리 글 16 · 22행은 읽지 못함을 종료 코드 2 와 한 줄로 약속한다. Python 판에 따라 is_file 이 예외를 삼킬 수 있어 재현이 필요하다. 앞단 494행 ④ · E6 이 「사례 없음」 으로 하지 않음 처분"
    fix: "main 의 except 에 OSError 를 더해 같은 한 줄과 rc 2 로 끝낸다"
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC9
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "나눈 일) 아무것도 건너뛰지 않는다 — 구조 게이트가 그 규칙을 받친다"
    line: 179
    claim: "구조 게이트는 건너뜀 줄이 적혀 있을 때만 막는다. 나눈 일에서 codex 를 이유만 적어 건너뛰고 줄을 남기지 않으면 펜스도 게이트도 잡지 않는다."
    touches: []
    decides: [OQ7]
    kind: 공허
    harm: 낮음
    evidence: "check_brief.py#skip_split_failures(1602–1608행)는 건너뜀 줄이 없으면 빈 목록이다. codex 펜스(436–444행)는 §7 을 보지 않는다. 앞단 494행 ③ · E5 가 「이미 받친다」 로 하지 않음 처분"
    fix: "펜스에서 나눈 일이면 model_skip 을 거절하거나, 문장을 「적힌 건너뜀 줄은 구조 게이트가 막는다」 로 좁힌다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "plugins/spec-distill/references/docreview-profiles/brief.md"
    anchor: "원문의 그 자리에는 그 글자 하나가 있고, 사용자가 그 여섯 글자를 친 것이 아니다"
    line: 100
    claim: "사용자가 원문에 `\\u2028` 같은 여섯 글자를 직접 쳤어도 리뷰어에게 「친 것이 아니다」 라고 단정한다. 번들은 둘을 구별하지 않는다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 낮음
    evidence: "build_brief_bundle.py#escape_breaks 는 역슬래시를 먼저 이스케이프하지 않는다(앞단 498행의 지적, docstring 137–140행). 바꾼 부분이 있으면 stderr 에 개수 한 줄을 낸다(153–156행). E6 이 「사례 없음」 으로 하지 않음 처분"
    fix: "문장을 「대개 … 적은 것이다. 사용자가 그 꼴을 친 것과는 구별되지 않는다」 로 낮춘다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC11
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "물을 수 없거나 답이 없으면 멈춘다"
    line: 27
    claim: "끄기 변수 질문에서 멈추는 갈래에만 복귀 문장(「리뷰 없이 끝났다 — … 사용자에게 검토를 요청하라」)이 없다. 화면 없는 실행에서 멈추면 brainstorming 이 리뷰 요청 없이 나아갈 수 있다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 갈라짐
    harm: 중간
    evidence: "같은 파일 32–34 · 46–47행의 다른 멈춤은 모두 복귀 문장을 단다. 스위치 설계 408행 · E5 가 「화면 글 지시를 새로 더하지 않는다」 로 하지 않음 처분. 이 문장은 다음 단계를 부르는 모델이 읽는 지시라 다시 볼 만하다"
    fix: "멈출 때 「위와 같은 복귀 문장을 낸다」 를 더한다. test_switch_tables.sh 절 E2 가 그 줄 전체를 물고 있어 RC1 과 한 커밋으로 묶는다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC12
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "## 진입 게이트 — 매 라운드, 번들보다 먼저"
    line: 190
    claim: "이 skill 에는 사전 검사 줄이 없어, 모델이 새 세션에서 brief 리뷰를 바로 돌리면 은퇴한 끄기 변수를 켜 둔 사용자에게 묻지 않고 codex(웹 검색 켜짐)로 내용을 보낸다."
    touches: []
    decides: [OQ7]
    kind: 갈라짐
    harm: 중간
    evidence: "switches.md:15 · 17 이 DEVBREW_SPEC_DISTILL_DISABLE · …_DISABLE_BRIEF_REVIEW 를 은퇴로 적는다. 진입 skill 여덟은 물어본다. 줄이는 사정: user-invocable: false 이고 정상 길은 context-build 의 진입 질문을 거친다. 이슈 #337 C07 · E5 가 「앞선 설계가 받아들인 한계」 로 하지 않음 처분"
    fix: "그대로 둘지 사용자에게 확인한다. 고친다면 같은 사전 검사 줄을 단다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC13
    path: "docs/superpowers/specs/2026-11-18-official-switches-state-design.md"
    anchor: "지휘 기계 상태에서 다시 만들 수 없는 기록(에픽 PR 번호 · 쌓인 기록)을 docs 로 옮길지"
    line: 399
    claim: "이슈를 닫으며 받는 곳을 정하지 않은 미룸 셋이 그대로다: 399 기계 상태에만 있는 기록 · 401 값 변수 21개를 공식 설정 길로(공식 길 대기) · 405 부분 문자열 단언."
    touches: []
    decides: [OQ7]
    kind: 공허
    harm: 중간
    evidence: "399 = out/35 RC8, 405 = out/35 RC9, 401 = out/35 I3. 같은 묶음의 400 · 402 는 옮기라던 규칙이 산 문서에 없어 할 일이 사라졌다. 다만 402 의 근거 「지금 그런 캐시가 없다」(out/35 I4 도 같은 말)는 틀렸다 — control_plane.py:18 이 `<git 공용 디렉토리>/devbrew/control-plane.json` 캐시를 쓴다"
    fix: "399 만 받을지 정한다. 정리에서 .claude/spec-distill 을 지우기 전에 이 기록을 먼저 본다. 401 · 405 는 두기를 권한다"
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC14
    path: "plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md"
    anchor: "none \"머지가 거절됐고(위 사유) PR 이 물을 때와 달라졌다"
    line: 193
    claim: "머지 명령이 실패한 뒤 PR 상태도 읽지 못하면, 확인하지 못한 것을 「거절됐고 달라졌다」 로 단정한다. 「읽은 것: 읽지 못함」 이 괄호에 붙지만 앞 문장은 단정이다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 중간
    evidence: "out/42 RC2 와 같다(지금 코드에서 다시 확인). #337 로 넘겼다고 하나 이슈 본문 · 댓글 · 장부에 이 항목이 없다 — 넘김이 실리지 않았다"
    fix: "`pr` 이 비면 「머지됐는지 확인하지 못했다」 로 가른다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC15
    path: "plugins/spec-distill/tests/test_team_coverage.sh"
    anchor: "chmod 000 \"$W/$J3/design.md\""
    line: 161
    claim: "268-10 이 고친 것과 같은 결함이 다른 시험에 있다. root 로 돌면 chmod 000 이 읽기를 막지 못해 실패한다. 둘째 자리: plugins/quality-gates/tests/test_detector_failure_e2e.sh:190."
    touches: []
    decides: [OQ4]
    kind: 갈라짐
    harm: 낮음
    evidence: "test_bundle_coverage.sh:213 은 `id -u` 로 건너뛴다. 두 자리 둘레에는 가드가 없다. 앞 조사 out/ 에 chmod 000 을 짚은 줄은 없다"
    fix: "같은 `id -u` 가드를 단다"
    size: 작음
    held_by: "없음"
    확신: 중간
unanswered: "하지 않음 처분 10개를 이 정비가 다시 열지는 레포가 답하지 않는다. 누가 정했는지도 495 둘째 갈래 밖은 장부에 에픽 번호만 있다."
```

## 못 본 것

- **돌려 본 것 없음.** RC4(대소문자 겹침)와 RC8(Python 판에 따른 예외)은 재현이 필요하다.
- **502 ④**(뒤집기에 약한 부분 문자열 락)는 어느 확인인지 정본에 없어 찾을 수 없다. 502 ① ③ 과 407 은 장부 기록을 따랐고 시험 자리를 다시 열지 않았다.
- **C14 의 실제 걸어 보기**(볼 것 셋이 화면에 보였는지)는 닫을 때도 「확인하지 못함」 이었고 코드로는 알 수 없다.
- **지휘 도중의 멈춤 둘**은 사용자가 #337 에 넣지 않기로 해(S12) 세지 않았다. 옆 로드맵이 실제로 고쳤는지는 보지 않았다.
- 일부만 읽은 것: `check_brief.py`(나머지는 검색으로 봄), E5 설계 244–439행, E6 설계 306–368행.
- 앞단 표의 받는 곳 없는 아홉 행(470–476 · 486 · 500)은 #337 몫이 아니라 보지 않았다.

## 이 구역 한눈에

- 「머지됨」 이라 적힌 고침은 거의 사실이다. 고쳤다는데 남은 것은 템플릿의 「(N2)」 한 자리(RC2)뿐이다.
- 먼저 볼 것은 RC1 · RC7 · RC11 · RC14 다. 앞의 셋은 「하지 않음」 으로 닫혔고, RC1 · RC7 · RC14 는 `CLAUDE.md` 의 「틀린 정보를 넘기지 않는다」 원칙과 부딪힌다.
- 한 줄로 끝나는 것은 RC2 · RC3 · RC8 · RC10 이고, RC6 · RC13 의 401 · 405 는 그대로 두기를 권한다.
~~~~

### 조사 47 — repo-researcher · R4 · 묶음 8
~~~~
닫힌 곳이 받았는데 아직 남은 일은 새로 셋이고, 셋 다 해가 낮다. 앞 조사가 이미 낸 주장 21개도 같은 부류다.
읽기만 했고(Read · Grep · Glob), 테스트와 명령은 돌리지 않았으며 바꾼 파일은 없다.

## 가른 수

줄이 아니라 일 단위로 셌다. 재료 253쌍을 줄마다 갈래로 매긴 표는 만들지 않았으므로 줄 단위 수는 낼 수 없다.

| 갈래 | 수 | 내용 |
|---|---|---|
| 떠 있음 — 새로 냄 | 3 | 아래 RC1–RC3 |
| 떠 있음 — 앞 조사가 이미 냄 | 주장 21개 | 35-RC1 · 35-RC2 · 36-RC5 · 36-RC6 · 36-RC7 · 36-RC8~11 · 36-RC12 · 36-RC14 · 37-RC1~3 · 37-RC13 · 41-RC4 · 41-RC8 · 42-RC1 · 42-RC2 · 42-RC4 · 42-RC8 |
| 끝남 / 하지 않기로 함 | 세지 않음 | 근거는 아래 「끝남으로 본 자리」 |
| 대상이 사라짐 | 세지 않음 | 아래 「사라짐으로 본 자리」 |
| 열린 곳이 맡음 | 세지 않음 | 지휘 맥락 경제 로드맵의 E4(계획 4) · E5 · R5 로 간 것(#374 · #396 · #311 · #317 · #340 · #342 관련 줄), 이슈 #377 로 간 것(#353 · #357 의 R10 몫) |
| 확인 못 함 | 2묶음 | 「못 본 것」의 첫 두 줄 |
| 일이 아닌 줄 | 세지 않음 | 재분해 설명 · 지휘 기록 · 옮김 대조 · 구현 대조 숫자 · PR 요약문 |

**끝남으로 본 자리**
- PR #298 → R2
  - 경고 채널: `plugins/spec-distill/skills/spec-review/SKILL.md` 693 · 700 · 939행
  - 시작 묶음 종료 코드 1/3: `plugins/spec-distill/references/conducting-team.md` 28행
  - `candidates` 는 규칙 파일이 없으면 종료 1: `team_rules.py` 341–344행
  - spec-review 진입 문단의 주어: `plugins/spec-distill/references/team-files.md` 759행. 지금은 「승인 때 이웃 과제의 결정(`neighbors`)은」으로 주어가 있다.
- PR #305 → R2 계획 2: 받음 줄의 낡음을 본문 비교로 바꿨다(`team-files.md` 688행).
- PR #299 → F3 둘째 계획: 「남는 한계」 문장이 고쳐졌다(`docs/superpowers/specs/2026-11-16-raw-source-canon-design.md` 322행).
- PR #301 → F7 둘째 판
  - 리뷰 엔진의 사유 글자: `shared/docreview` 스크립트에 남은 「kill switch」 두 줄은 웹 끄기 자리다. 모델 판단 건너뜀 자리에서는 찾지 못했다.
  - 브랜치를 쥔 `qg-base-…` worktree: `review-diff.sh` 293행이 세션 사본으로 치지 않는다.
- PR #319: `tools/suite/suite_peers.py` 115행이 `--interval` 0 이하를 거절한다. `run_unittest_dir.py` 22–40행이 임포트 실패와 `__file__` 없는 모듈을 다룬다.
- PR #322 → E2: 담당자에게 새 리더 주소를 알리는 약속은 하지 않기로 했다(`docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md` 60 · 482행).
- PR #326 → E2: team 형식의 qg 답 자리는 `conducting-team.md` 22행이 검수 결과 파일로 정한다.
- PR #346 → R9: `state-file-format.md` 의 `findings-pre-merge.yaml` 두 문단은 서로 다른 것을 말한다(97행 생명주기, 101–104행 쓰는 때와 키).
- PR #352: 제거 기록 열두 줄(`docs/removed-tests.md` 84–95행)이 남은 e2e 대표 넷도 함께 댄다.
- PR #388: 256행이 테스트가 물지 않는 구절을 「없음 — 받아들임」으로 적는다. `test_plain_init_text.py` 43–53행과 맞는다.
- 이슈 #337: 앞단 설계 `2026-11-20-front-stage-restructure-design.md` 468–507행에 행마다 결과가 적혀 있다.

**사라짐으로 본 자리**
- PR #357 → R10, 「qg 가 기록 파일의 `roadmap:` 을 따라간다」 전제: 로드맵 단위 qg 리뷰가 없어졌다(`qg-review.md` 66행).
- PR #326, 「잘못 골랐다」 뒤 재승인: spec-distill 의 skill · reference · 스크립트에 그 글자가 없다.
- PR #299 의 framing skill 지적 셋: `request-framing` skill 이 없다.
- `test_stage_prose_trim.sh` 의 「맞다 / 아니다」 구절: spec-distill 어디에도 없다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/team_rules.py"
    anchor: "return _Loaded(text, int(out.strip()), \"\\ufffd\" in text)"
    line: 264
    claim: "같은 규칙 파일을 작업 폴더에서 읽을 때와 커밋(`--ref` · 기본 브랜치)에서 읽을 때 판정이 다르다. 커밋 길은 U+FFFD 글자가 있기만 하면 깨진 글자로 치므로, 그 글자를 정당하게 담은 올바른 UTF-8 파일도 「UTF-8 아님」 어긋남이 된다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 낮음
    evidence: "read_loaded 244–264행. 작업 폴더 길은 253행 `_from_bytes` 가 바이트 해석 실패만 본다. PR #298 이 R2 로 넘겼다(closed-receivers-1.md 440행). docs/superpowers/specs 에서 FFFD 처분 0건. out/42.md 190행은 따라가지 않은 항목으로만 적어 새로 셌다. 돌려 보지는 않았다."
    fix: "커밋 길도 git 에서 원 바이트를 읽어 `_from_bytes` 로 판정한다"
    size: 작음
    held_by: "없음 — 받은 R2 는 닫혔다"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/tests/test_team_rules.py"
    anchor: "def side_effects(source: str) -> list:"
    line: 129
    claim: "두 스크립트가 파일을 쓰지 않는다고 지키는 검출기가 네 꼴을 놓친다. `from os import replace` 뒤 맨 이름 호출, `import os as o` 뒤 `o.replace`, `os.open`, 모드를 변수로 넘긴 `open` 이다. 이 꼴로 쓰기가 들어와도 테스트는 통과한다."
    touches: []
    decides: [OQ7]
    kind: 공허
    harm: 낮음
    evidence: "129–154행을 읽어 확인: `open` 은 상수 모드만 보고, `_OS_ONLY` 는 `os` 라는 이름에 붙은 호출만 본다. 양성 대조(164–171행)에도 네 꼴이 없다. PR #298 이 R2 로 넘겼다(closed-receivers-1.md 438행 묶음, 원문은 pr-leftovers-2.md 768행). PR 본문은 그때 두 스크립트가 통과한다고 적었다."
    fix: "네 꼴을 검출기와 양성 대조에 더한다. 또는 그 한계를 받아들인다고 테스트에 적는다"
    size: 작음
    held_by: "없음 — 받은 R2 는 닫혔다"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/tests/test_saturation_reference.sh"
    anchor: "saturation_reference.sh 문장 핀 — 앞단에 알리기 전에는 남긴다"
    line: 154
    claim: "PR #384 의 표가 이 테스트의 문장 핀 일부를 앞단 로드맵에 알리기 전까지 남긴다고 했다. 앞단 로드맵은 닫혔고, 레포의 plugins · shared · docs 에는 알렸다거나 처분했다는 글이 없다."
    touches: []
    decides: [OQ7]
    kind: 공허
    harm: 낮음
    evidence: "closed-receivers-1.md 50행(표 39행, 「알림 후보 :154–156」). 지금 154–156행은 state-migration 문장 부재 · 상한 값 펜스 · 이중 종료 주석이다. PR #384 때의 154–156행과 같은 자리인지는 확인하지 못했다."
    fix: "그 핀을 docs/testing.md 기준으로 보고 남길지 지울지 정한다"
    size: 한줄
    held_by: "없음 — 알릴 앞단 로드맵이 닫혔다"
    확신: 낮음
unanswered: "재료 253쌍의 줄 단위 갈래 수, 그리고 아래 확인 못 한 두 묶음"
```

## 못 본 것
- PR #341 이 계획 2 · 3 · 4 로 넘긴 제안 5–14: 원문이 보관 사본에만 있어 확인 못 함.
- PR #327 이 넘긴 `merge_check.py` 항목: 코드를 열지 않았다. out/36.md 의 표에 기대야 한다.
- 에픽이 닫혔다는 판단은 앞 조사(out/35 · 36)와 PR 제목에 기댔다. `roadmap.md` 에는 상태 칸이 없고(스크립트가 git 에서 계산), 나는 그 스크립트를 돌리지 않았다.
- PR #322 의 단언 공백(「다음에 이 문서를 고치는 PR」)은 받는 곳이 닫힌 에픽이 아니라 세지 않았고, 지금 테스트로 메워졌는지도 보지 않았다.
- PR #298 의 `team_write.py` `job sync` docstring 긴 줄은 취향이라 주장으로 내지 않았고, 지금 줄도 열지 않았다.
- PR #301 본문의 작은 지적 가운데 끄기 변수 표가 FIFO 이거나 `plugin:` 줄이 둘인 경우는 `shared/entry/entry_preflight.py` 79–107행에 막는 코드가 없다. 받는 곳이 적히지 않았고 재료에도 없어 세지 않았다.

## 이 구역 한눈에
닫힌 에픽이 받은 일은, 열어 본 자리에서는 대부분 끝났거나 대상이 사라졌다.
새로 나온 셋 가운데 실제 동작 결함은 RC1 하나이고 드문 입력에서만 난다.
더 무거운 남은 일은 앞 조사가 이미 낸 쪽에 있다: 42-RC1(남의 저장소 worktree 삭제)과 42-RC4(U+2028 에서 `Ruling` 잘림).
~~~~

### 조사 48 — repo-researcher · R4 · 묶음 8
~~~~
레포 뿌리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이고, 아래 경로는 모두 그 기준 상대경로다. 읽기만 했다. 테스트 · git · GitHub 는 돌리지 못했다.

**결론:** 새로 찾은 떠 있음은 여섯이다. 다섯은 PR #290 의 「잔여」 가 R2 로 넘긴 것이고(R2 는 머지됨), 하나는 #216 이 받는 곳 없이 적은 「후속」 이다. 크게 깨지는 동작은 없고, 대부분 사유나 부재를 틀리게 말하는 글이다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/spec_review_bundle.py"
    anchor: "neighbors — `과제 폴더가 있는 이웃 에픽 없음` · `설계문서가 있는 이웃 에픽 없음`"
    line: 163
    claim: "로드맵 형식이 깨지면 이웃을 셀 수 없는데도 「이웃 에픽의 결정 — … 이웃 에픽 없음」 이라고 확인하지 않은 부재를 단정한다. 상태 계산이 깨진 로드맵의 블록을 `deps: []` · `specs: []` 로 채우기 때문이다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 중간
    evidence: "roadmap_status.py#_unknown_blocks(1263-1273)와 build(1326-1328), spec_review_bundle.py 145-163 · 185. 바로 앞에 「로드맵 상태 검사 불가 n개 — 위 단계가 틀릴 수 있다」 줄(152-153)이 나와 완화된다. 모르는 layout 은 이미 「셀 수 없음」 으로 낸다(159-160). 넘긴 곳: PR #290 잔여 「Task 12 범위 밖」 → R2(머지됨). CLAUDE.md 원칙 「확인하지 못한 것은 확인하지 못했다고」 와 어긋난다."
    fix: "format_errors 가 있으면 끝 줄을 「이웃 에픽의 결정 — 셀 수 없음: <사유>」 로 낸다(두 형식 모두)"
    size: 작음
    held_by: 없음
    확신: 높음

  - id: RC2
    path: "plugins/spec-distill/scripts/job_results.py"
    anchor: "_ac_check — `범위를 정할 수 없다 — %s 의 task 절에 설계문서의 AC 가 없다`"
    line: 144
    claim: "설계문서의 수용 기준 절은 있는데 AC 항목이 하나도 없으면, 계획이 있는 과제에는 원인이 계획의 task 절에 있다고 말한다. 같은 원인이 계획 없는 과제에서는 검사 불가가 아니라 거절로 갈린다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 중간
    evidence: "job_results.py 134-150: 절 없음은 unknown(3), 빈 절 + 계획은 145행 unknown(3), 빈 절 + 계획 없음은 149행 problems(1). check_bundle_coverage.py#acceptance_ids(294-304)는 절이 없을 때만 None 이고 빈 절은 [] 다. 넘긴 곳: PR #290 잔여 「Task 5: AC 절이 비면 rc 1 · 없으면 rc 3 · … 엇갈린 사유」 → R2(머지됨)."
    fix: "acs 가 빈 목록이면 계획을 읽기 전에 「설계문서의 수용 기준 절에 AC 항목이 없다」 로 따로 가르고 종료 코드를 하나로 맞춘다"
    size: 작음
    held_by: 없음
    확신: 높음

  - id: RC3
    path: "plugins/spec-distill/scripts/job_results.py"
    anchor: "NOT_A_FILE · _read — `git.failures.append(NOT_A_FILE % path)`"
    line: 102
    claim: "경로가 폴더나 서브모듈인 경우를 git 실패 목록에 넣어, 상태 계산이 「git 읽기 실패 — 파일이 아닌 경로다(블롭이 아니다): …」 로 보인다. git 은 실패하지 않았다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 낮음
    evidence: "job_results.py 36 · 98-102, roadmap_status.py 1375 · 1396 · 1433 이 failures 전부에 「git 읽기 실패 — 」 를 붙인다. 검사 불가라는 판정 자체는 맞다. 넘긴 곳: PR #290 잔여 「Task 7」 → R2(머지됨)."
    fix: "블롭이 아닌 경우를 git.failures 와 다른 목록에 담거나, 머리를 붙이는 쪽에서 이 줄을 가른다"
    size: 작음
    held_by: 없음
    확신: 높음

  - id: RC4
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "Source.absent — `return not Path(self.root, path).exists()`"
    line: 347
    claim: "docstring 은 「없다고 확인됐는가」 라고 하는데 작업 트리를 읽을 때는 `exists()` 의 반대일 뿐이다. 매달린 심볼릭 링크처럼 자리는 있는데 읽지 못하는 것도 「확인된 없음」 이 된다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 낮음
    evidence: "읽는 쪽은 job_folder(1439-1443: 확인하지 못하면 None 이라고 약속), team_status.py#_absent(296-300), 결정 기록 읽기(366-371: 없음이면 빈 글). `--roadmap-file` 로 작업 트리를 읽을 때만 닿는다. 같은 플러그인 team_write.py:360 은 os.path.lexists 를 쓴다. 넘긴 곳: PR #290 잔여 「Task 8: … 작업 트리 쪽 「확인된 없음」 의 링크 · EACCES」 → R2(머지됨). 권한 오류 때의 동작은 돌려 보지 못했다."
    fix: "작업 트리 갈래를 os.path.lexists 로 묻고, 권한 오류는 거짓(확인하지 못함)으로 돌려준다"
    size: 한줄
    held_by: 없음
    확신: 중간

  - id: RC5
    path: "plugins/spec-distill/scripts/check_bundle_coverage.py"
    anchor: "UNKNOWN_LAYOUT = \"모르는 형식 — %s 머리말 %s: %s (아는 값: %s)\""
    line: 66
    claim: "「모르는 형식」 글이 네 곳에 따로 적혀 있다. 같은 파일의 `table_rows` 와 `_origin_lines` 도 표를 읽는 뼈대가 겹친다. 넘긴 글이 「세 벌」 이라 한 것이 지금은 넷이다."
    touches: []
    decides: [OQ7]
    kind: 중복
    harm: 낮음
    evidence: "check_bundle_coverage.py:66 · conductor_ledger.py:766(글자 같음) · roadmap_status.py:1313 · roadmap_write.py:278(글이 조금 다름). 표 뼈대는 check_bundle_coverage.py 186 · 439. 넘긴 곳: PR #290 잔여 「Task 11 … team_layout 의 함수 하나로」 → R2(머지됨). out/26.md:429 의 「표 칸 가르기 세 벌」 과 이웃한 중복이지만 같은 항목은 아니다."
    fix: "team_layout 에 문구 함수 하나를 두고 네 곳이 부른다"
    size: 작음
    held_by: 없음
    확신: 높음

  - id: RC6
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "## 6. 커밋 — 「생성이 rc 0 으로 끝난 뒤 한 번 돌린다」"
    line: 171
    claim: "생성이 실패했을 때 커밋하지 않는 것은 지금도 글로만 지킨다. 커밋 펜스는 로드맵 폴더 · 형식 · 브랜치만 보고 직전 생성의 성공 여부는 보지 않는다. 그래서 미리 있던 로드맵이 새 분해안과 어긋난 채 커밋될 수 있다."
    touches: []
    decides: [OQ7]
    kind: 공허
    harm: 낮음
    evidence: "154행 · 158행(실패하면 미리 있던 파일은 그대로 · 커밋 펜스를 돌리지 않는다), 펜스 173-220 에 생성 결과 검사 없음. 넘긴 곳: PR #216 「후속 — R4 이음매 남은 것」. 이 줄은 받는 곳을 적지 않았으므로 「닫힌 곳이 받은 일」 은 아니다. 실제로 일어난 기록은 찾지 못했다."
    fix: "받아들이고 닫거나, 커밋 펜스가 상태 파일의 승인된 표와 로드맵 블록 번호를 견주게 한다"
    size: 작음
    held_by: 없음
    확신: 중간
unanswered: "PR 줄만으로 무엇을 고치라는 것인지 알 수 없는 조각 여섯과, 열린 PR #497 · #506 · #507 · #508 이 위 여섯 자리를 이미 고치는지는 레포 안에서 답하지 못했다."
```

## 갈래별 수

재료 512줄은 「머리 줄 + 본문 줄」 256쌍이다. 쌍마다 하나로 갈랐고, 한 쌍에 일이 여럿이면 가장 덜 끝난 쪽으로 셌다. 예외로 본문 66(현황 줄 머리 등)은 E5 가 맡은 조각이 있어 「열린 곳이 맡음」 에 넣었다. 손으로 센 수라 한둘은 틀릴 수 있다.

| 갈래 | 수 |
|---|---|
| 끝남 | 118 |
| 일이 아닌 줄(머리글 · 상태 설명 · 이미 한 일의 기록) | 94 |
| 열린 곳이 맡음(E4 계획 4 · E5 · R5 · #265 · #266) | 20 |
| 떠 있음 | 10 (새것 6 · 이미 낸 것 4) |
| 받은 에픽이 「하지 않는다」 로 닫음 | 8 |
| 대상이 사라짐 | 3 |
| 확인 못 함 | 3 |
| 합 | 256 |

- **이미 낸 떠 있음 넷(새 수에서 뺌)**
  - #274 의 「지휘 절차서 PR 목록 호출이 레포를 명시하지 않음」: out/42 RC6
  - #217 의 `roadmap_render` 작은 것 둘: out/42 RC10
  - #210 근처 「메모가 임시 폴더에 남음」 공시: out/42 RC9
  - #290 Task 12 의 `--bundle` 거절 글이 `job` 을 빠뜨림(`spec_review_bundle.py:81`): out/13 RC3, out/10 RC12 의 evidence. 34–42 밖이지만 같은 자리라 새것으로 세지 않았다. 받는 곳은 닫힌 R2 다.
- **「하지 않는다」 로 닫힌 여덟**
  - E4 설계 §5 「안 함」(`docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md`) 다섯: `\r` · 겹친 키, 펜스 닫힘의 둘째 정의, `_outside_fences`, `--roadmap-file` 갈림, `_has_path`
  - F5 설계 235 · 242행(`docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md`) 셋: 문장 하나씩 되돌리기 등
  - 다시 열려면 그 결정을 뒤집는 일이 된다.
- **확인 못 함 셋**은 #290 잔여의 Task 9 두 줄과 Task 11 의 둘째 표 줄이다.

## 못 본 것

- 「끝남」 118 가운데 코드로 직접 연 것은 #290 · #283 잔여와 #274 · #255 · #244 · #243 · #241 · #217 · #216 · #198 · M4/M5 다. 나머지, 곧 옛 로드맵 R0–R14 의 미룸과 qg 로드맵 R1–R5 의 미룸은 설계 표의 「끝냄」 표시와 out/34 · out/35 의 판정에 기댔다. qg 쪽 「끝남」 에는 대상이 사라진 것도 섞여 있다.
- 무엇을 고치라는 것인지 줄만으로 알 수 없던 조각 여섯(모두 #290 잔여): 「검사 불가」 첫 줄 두 꼴, ` plan %d` 글자, 번호 casefold 와 기본 브랜치 이름, 얕은 클론 픽스처의 종료 코드 단언, 순서 단언, ZWSP · 대시 하나짜리 구분 행.
- PR 본문은 기계로 뽑은 줄만 봤다. 이슈 번호나 에픽 이름이 없는 미룸은 이 재료에 없다.

## 이 구역 한눈에

- 닫힌 에픽이 받은 일은 대부분 끝났거나 닫혔다. 새는 자리는 PR #290 의 「잔여」 로, 본문에만 「R2」 로 적고 설계 `## 미룸` 표에는 묶음 한 행으로 올린 조각들이 뒤 에픽 E4 의 행 대조에서 빠졌다.
- 고친다면 RC1 · RC2 가 먼저다. RC3 · RC4 와 `spec_review_bundle.py:81` 은 같은 파일 묶음의 한 줄 – 작은 수리라 함께 가기 쉽다.
- RC5 는 중복 정리이고, RC6 은 고칠지 받아들일지부터 정해야 한다.
~~~~

### 조사 49 — repo-researcher · R4 · 묶음 8
~~~~
# 「확인 못 함」 으로 남은 미룸의 지금 상태

뿌리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이고, 아래 경로는 모두 이 뿌리 기준입니다. 테스트나 명령은 하나도 돌리지 않았고, 모든 판정은 코드를 읽고 내린 것입니다.

## 가른 수

| 상태 | 수 | 항목 |
|---|---|---|
| 끝남 | 23 | #200 탭 · 개행 경로 / #283 / #290 / #327 까닭 갈래 · 시간 제한 링크 폴더 / #274 / #436 / #347 / #453 머리 주석 / #260 잠금 rc 3 안내 · 원장 traceback · 못 옮긴 잠금 / #206 대기 블록 위치 · 「사용자 종료」 줄 중복 / #291 B-S 머리 · README와 의존 표 / 36의 #324 모듈 키와 알림 개수 · D11-3 / 37의 #429 다섯 |
| 대상이 사라짐 | 1 | #291 「선택지는 셋이다」 8칸 단언 |
| 일부러 둠 · 해 없음 | 4 | #453 `/bin` 가정과 A9 / D13-19 `visible`(사용자가 「영향 작음」) / #443 설계 §1.3 문장(역사) / #291 건너뜀 이유 heredoc |
| 다른 곳이 맡음 | 9 | 아래 목록 |
| 떠 있음 | 28 | 아래 RC1–RC21에 묶음 |
| 가를 수 없음(원문 없음) | 8 | 「못 본 것」 |
| 끝까지 못 봄 | 7 | 「못 본 것」 |

「다른 곳이 맡음」 아홉은 맡은 곳이 세 종류입니다.
- **있는 테스트가 문다**: #464(`test_qg_nonce.py` · `test_slot_files.sh`), #203 · #201 실행 비트(`shared/tests/test_shell_tests_executable.sh`).
- **열린 이슈가 가리킨다**: #443 캐시를 못 옮길 때의 알림(#457 §1).
- **앞 조사가 이미 냈다**(새로 받을 곳이 정해진 것은 아닙니다): #327 깨진 바이트(36-RC6), #437 폴더 생성 실패와 신호(41-RC6), #437 지우기 실패 기록(41-RC4), #291 머지 뒤 읽기 실패(42-RC2), `e2e-scenarios.md:92`(18-RC7), 37의 락 틈 목록(37-RC14).

## 떠 있음

RC1–RC5는 동작이나 넘기는 정보의 결함, RC6 · RC7은 닫아도 될 만한 것, RC8 뒤는 테스트입니다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "KNOWN_SHAPES 의 (\"unittest\", re.compile(r\"^(?:FAIL|ERROR): (.+)$\", re.M))"
    line: 66
    claim: "이름 규칙을 안 정한 test_command 길과 탐지 길의 unittest 러너에서, `ERROR: <진단 글>` 줄이 실패한 테스트 이름으로 세진다. 그런 줄이 합친 쪽 출력에만 있으면 없는 「새 실패」 가 나올 수 있다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 중간
    evidence: "plugins/spec-distill/tests/test_merge_check.sh:507 이 `unittest ['b', 'diag']` 를 기대값으로 굳혀 두었다. 셸 탐지 길만 RUNNER_SHAPES(75행)로 고쳐졌다. 이 레포는 .devbrew.md 의 test_failure_pattern 을 정해 두어 걸리지 않는다. 다른 레포에서 난다(PR #260)."
    fix: "unittest 꼴을 `이름 (모듈.클래스…)` 까지 요구하는 정규식으로 좁히고 507행 기대값을 고친다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "mapper dispatch 실패 때 「audit §2 Budget 에 적는다」"
    line: 453
    claim: "coverage-mapper 를 못 띄운 사유를 그 순간 audit §2 에 적으라고 하지만, 컨텍스트 쌓기 중에는 audit 파일이 없다. 상태 파일에도 사유를 둘 칸이 없어, 세션이 끊기면 사유가 사라지고 마무리가 기억으로 적게 된다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 갈라짐
    harm: 중간
    evidence: "같은 지시가 SKILL.md:261 · 495–498 에도 있다. references/saturation.md:6 「컨텍스트 쌓기 중에는 audit 파일이 없다」. 상태 스키마(SKILL.md:133–161)는 `coverage_mapper: 0` 숫자뿐이다. references/finishing.md:143–147 이 나중에 그 줄을 쓴다(PR #206)."
    fix: "그 순간 상태 파일에 사유를 적고 마무리가 audit 로 옮기게 한다(SKILL.md:169 의 「장치 이름은 mapper 줄 밖에 쓰지 않는다」 규칙과 맞춘다)."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/scripts/team_rules.py"
    anchor: "return _Loaded(text, int(out.strip()), \"\\ufffd\" in text)"
    line: 264
    claim: "커밋에서 읽는 길(`--ref` · 기본 브랜치)은 글에 U+FFFD 가 있기만 하면 UTF-8 이 아니라고 알린다. 그 글자가 정당하게 든 올바른 파일도 어긋남이 되고, 작업 폴더에서 읽을 때와 판정이 다르다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 낮음
    evidence: "작업 폴더 길은 _from_bytes(173–177)로 실제 decode 실패만 본다. 193–194행이 bad 를 NOT_UTF8 줄로 낸다(PR #298)."
    fix: "`git cat-file blob` 의 바이트를 받아 _from_bytes 로 읽는다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/README.md"
    anchor: "상태줄 스크립트의 installPath 를 고르는 `head -n 1`"
    line: 240
    claim: "상태줄 예시가 설치 기록의 첫 installPath 만 쓴다. 한 플러그인이 여러 범위(사용자 · 프로젝트)에 깔려 있으면 지금 세션이 쓰지 않는 판을 부를 수 있다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 틀린정보
    harm: 낮음
    evidence: "README.md:240 의 명령(PR #211). 설치 기록에 여러 줄이 실제로 생기는지는 재지 않았다. README 는 열린 PR #495 · #506 · #507 · #508 도 고치지만 이 줄을 맡는다는 말은 찾지 못했다."
    fix: "지금 프로젝트에 맞는 기록을 고르거나, 여러 개면 첫째를 쓴다고 밝힌다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC5
    path: "plugins/spec-distill/scripts/control_plane.py"
    anchor: "run_bounded 의 Popen(..., start_new_session=True) 와 deadline.procs.add(proc) 사이"
    line: 563
    claim: "자식을 띄운 뒤 목록에 올리기 전(563–571행)에 SIGTERM · SIGHUP 이 오면 _cancel 이 그 자식을 모른 채 끝난다. 새 세션으로 띄운 자식이라 혼자 남을 수 있다."
    touches: []
    decides: [OQ4, OQ7]
    kind: 공허
    harm: 낮음
    evidence: "_cancel(1580–1586)은 등록된 procs 만 끝낸다(PR #211). 창이 매우 좁고 재현하지 않았다. 열린 PR #507 이 같은 파일을 고치므로 차례를 맞춘다. 그 PR 글에 이 함수 이야기는 없다."
    fix: "띄우기와 등록 사이에 두 신호를 막아 두거나, 드물다고 보고 닫는다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC6
    path: "plugins/spec-distill/skills/context-build/references/saturation.md"
    anchor: "$((10#$lim))"
    line: 16
    claim: "상한 환경 변수에 20자리 안팎의 수를 넣으면 셸 정수가 넘친다. 엉뚱한 큰 수로 돌거나, 「양의 정수가 아니다」 라는 틀린 까닭으로 60이 된다."
    touches: []
    decides: [OQ7]
    kind: 틀린정보
    harm: 낮음
    evidence: "saturation.md:16–21 에 자릿수 확인이 없다(PR #206)."
    fix: "닫기를 권한다(그런 값을 적을 사람이 없다). 고친다면 자릿수를 먼저 본다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "tools/suite/run-all.sh"
    anchor: "chmod -R u+rwx -- \"$TD\""
    line: 37
    claim: "해가 보이지 않는 손질 둘이다. (가) macOS chmod 는 `--` 를 파일 이름으로 읽어 rc 1 을 내지만 결과를 쓰지 않는다. (나) 원장의 실행 폴더 정리가 앞에서 링크를 거절한 경로를 한 번 더 resolve 한다."
    touches: []
    decides: [OQ7]
    kind: 중복
    harm: 낮음
    evidence: "(가) run-all.sh:37 · 65(PR #437). chmod 의 동작은 돌려 보지 않았다. (나) plugins/spec-distill/scripts/conductor_ledger.py:1173, 링크 거절은 1160, 종류 확인은 1163(PR #260)."
    fix: "(가) `--` 를 뺀다. (나) 닫는다."
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC8
    path: "plugins/spec-distill/tests/test_conductor_sync.py"
    anchor: "SyncRepo.setUpClass"
    line: 88
    claim: "하위 클래스 약 15개가 저마다 원격 · 클론 · 커밋 · 머지를 새로 만든다. PR #367 은 이 파일이 약 200초, 부하 때 557초라고 적었다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 중복
    harm: 낮음
    evidence: "88–142행. docs/superpowers/plans/2026-11-29-leader-step-guides-plan2.md:358 은 「줄이기 다시 미룸(E2 계획 4)」. 이슈 #405 는 스위트 전체 시간을 다루지만 이 파일을 이름으로 들지 않는다."
    fix: "견본 레포를 한 번 만들고 클래스마다 복사한다(test_human_gate.sh 의 repo_copy 방식)."
    size: 중간
    held_by: "없음 (#405 가 넓게 겹침)"
    확신: 중간
  - id: RC9
    path: "plugins/quality-gates/tests/test_run_test_selection.sh"
    anchor: "case_setup_tmp_in_tree_gitdir · com.apple.python 부재 단언"
    line: 780
    claim: "#443 이 남긴 빈틈 셋이다. (가) 준비 단계의 TMPDIR 이 러너로 새지 않는지 재지 않는다. (나) 캐시 부재 단언은 macOS 시스템 Python 에서만 실패할 수 있다. (다) merge_check.py 의 select() 가 캐시 환경을 넘기는 줄을 지워도 잡는 테스트가 없다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "(가) 780–789 (나) 741 · 762 (다) plugins/spec-distill/scripts/merge_check.py:512, tests/test_merge_check.sh:986–999 의 pyc_probe 는 run_command 만 본다. 열린 PR #504 도 이 테스트 파일을 고친다."
    fix: "러너가 받은 TMPDIR 단언, 어느 환경에서나 재는 캐시 위치 단언, select 길의 프로브를 하나씩 더한다."
    size: 작음
    held_by: "#457 (§1 이 PR #443 본문의 「테스트 빈틈 4개」 를 가리키기만 함 — 이 셋이 그 안에 드는지는 본문이 없어 확인 못 함)"
    확신: 높음
  - id: RC10
    path: "plugins/quality-gates/tests/test_codex_runner_scratch_cleanup.sh"
    anchor: "abort 칸"
    line: 72
    claim: "#437 의 빈칸 셋이다. (가) 중단 칸이 중단 사유를 확인하지 않아 다른 까닭으로 끝나도 통과한다. (나) 임시 폴더 정리 테스트에 RV 기록 쓰기 실패 칸이 없다. (다) 같은 테스트에 P2 줄의 `qg-run.` 가드 칸이 없다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "(가) 72–98. shared/tests/abort_trigger.sh:17–19 는 쓰는 쪽이 사유를 단언하라고 적었다. 103–132 의 잠금 중단에는 있다. (나)(다) tests/test_run_tmp_cleanup.sh 에 없음, 대상은 skills/quality-pipeline/SKILL.md:383 · 79."
    fix: "사유 단언을 더하고, 두 칸을 test_run_tmp_cleanup.sh 에 넣는다(41-RC4 와 함께)."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC11
    path: "plugins/quality-gates/tests/test_runner_adapters.sh"
    anchor: "머리의 자기 TMPDIR 설정"
    line: 9
    claim: "테스트 셋이 자기 TMPDIR 을 만들고 끝에 통째로 지운다. 대상 스크립트가 임시 파일을 남겨도 run-all.sh 의 남긴 것 검사가 보지 못한다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "test_runner_adapters.sh:9–12 · plugins/quality-gates/tests/test_run_test_selection.sh:10–13 · plugins/spec-distill/tests/test_grammar_vs_markdown_it.sh:14–17(PR #437)."
    fix: "지우기 전에 대상 스크립트가 남긴 이름이 없는지 단언한다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "plugins/spec-distill/tests/test_merge_check.sh"
    anchor: "7b(381–389) · chmod 555 케이스(435)"
    line: 381
    claim: "#260 의 테스트 빈틈 둘이다. (가) 실패 이름 속 사본 경로를 지우는 처리를 --test-command 길로만 재고 탐지 길은 재지 않는다. (나) 권한을 막아 실패를 만드는 테스트들은 root 로 돌면 막히지 않는데 가드가 없다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "(가) scripts/merge_check.py:632–634. (나) 435행과 test_reviewing_brief_residue.sh · test_reviewing_spec_residue.sh · test_state_dir_writes.sh · test_team_coverage.sh:161 · test_human_record.sh:116. 가드는 test_bundle_coverage.sh:212–214 · test_seed_provenance.sh:484 에만 있다."
    fix: "(가) 탐지 길 케이스 하나를 더한다. (나) 있는 가드 꼴을 옮겨 쓰거나 root 로 돌 일이 없다고 보고 닫는다."
    size: 작음
    held_by: "없음 (qg 의 같은 문제는 #377 이 적음)"
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/tests/evals/roadmap-status-arg-reject/prompt.md"
    anchor: "토큰 셋 케이스"
    line: 0
    claim: "로드맵 인자 거절 평가가 토큰이 셋인 경우만 잰다. 셸 글자가 든 인자와 `-` 로 시작하는 인자의 케이스가 없다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "prompt.md 전체(PR #338). `-` 로 시작하는 인자는 scripts/control_plane.py:1610–1612 가 rc 2 로 막는다."
    fix: "셸 글자 케이스 하나를 더한다. `-` 쪽은 스크립트 거절로 갈음해도 된다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC14
    path: "plugins/spec-distill/tests/test_conducting_loop.sh"
    anchor: "GATE_GO · gate_rc1"
    line: 373
    claim: "관문 문장을 부분 글자로만 확인한다. 그 앞뒤에 「급하면 그냥 간다」 같은 조건을 푸는 문장을 덧붙여도 통과한다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "373–390(PR #484). 이슈 #265 의 1번은 같은 파일의 다른 락(183–189)이다. 열린 PR #506 이 이 파일을 고치지만 글에 나온 것은 걸음 1 의 다른 단언이다."
    fix: "그 문장이 든 줄을 통째로 견주거나, 글자 락의 한계로 보고 닫는다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC15
    path: "shared/tests/test_copy_of_contract.sh"
    anchor: "$IMPSCAN 의 임포트 술어"
    line: 784
    claim: "임포트를 찾는 술어의 세 갈래(`import a.b` · `from .<mod>` · `from . import <mod>`)를 재는 입력이 없다. PR #319 도 이 갈래를 쓰는 실제 파일이 없다고 적어, 갈래가 깨져도 통과한다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "784–825"
    fix: "세 갈래를 담은 합성 .py 로 양성 대조를 더한다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC16
    path: "plugins/spec-distill/tests/test_review_handoff_order.sh"
    anchor: "bh_items · 문장 수 20"
    line: 77
    claim: "#291 의 남은 둘이다. (가) 지시 파일 테스트가 `- ` 줄만 읽어, 불릿이 아닌 줄로 더해진 지시를 세지 못한다. (나) check_brief.py 의 coverage 하위 명령은 gate 가 하는 검사 일부를 내지 않는다. 배포 글은 이 명령을 부르지 않는다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "(가) 77 · 145 · 170–171. (나) plugins/spec-distill/scripts/check_brief.py:2050–2077, 부르는 곳은 tests/test_check_brief.sh:229–250 뿐이다. 열린 PR #506 · #508 이 (가) 의 파일을 고친다."
    fix: "(가) 절 전체의 문장을 센다. (나) 하위 명령과 그 테스트를 지우거나 진단용이라고 적는다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC17
    path: "plugins/quality-gates/tests/test_entry_safety_e1_e6.sh"
    anchor: "E6"
    line: 354
    claim: "리뷰 중 남의 레포 훅을 돌리지 않는지를 브랜치 하나로만 잰다. 형제 브랜치를 합치는 길에서도 훅이 꺼지는지는 재지 않는다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "354–383 은 topicA 하나뿐이다. D13-18, 받는 곳 「없음 — 표 밖 강화」(그 설계 279행). 안전 요구라 테스트 가운데 먼저 볼 만하다."
    fix: "브랜치 둘을 합치는 케이스에 같은 훅 표지 단언을 더한다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC18
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "_has_kind 의 `line is None` 갈래"
    line: 1732
    claim: "관문이 켜진 채 꼴을 못 읽은 계획 검토 줄이 있을 때의 갈래를 재는 테스트를 찾지 못했다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "tests/test_human_gate.sh 묶음 O(449–474)는 날짜가 깨진 줄을 관문을 끈 채로만 잰다. 이 갈래는 1782행에서 gate_on 일 때만 쓰인다(D13-12). 열린 PR #497 이 이 테스트 파일을 고친다."
    fix: "묶음 O 에서 관문을 끄기 전에 human-check 를 한 번 불러 「줄 없음」 이 나오지 않는지 단언한다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC19
    path: "plugins/quality-gates/scripts/review-diff.sh"
    anchor: "is_registered_wt 의 `pwd -P`"
    line: 285
    claim: "경로 중간에 심볼릭 링크가 있는 worktree 를 등록된 것으로 알아보는 처리에 테스트가 없다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "285–299. tests/test_review_diff.sh:889–935 의 worktree 는 모두 실제 폴더다(D13-20, 받는 곳 없음)."
    fix: "링크를 거친 경로의 worktree 케이스를 하나 더한다."
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC20
    path: "shared/tests/test_copy_of_contract.sh"
    anchor: "축 1b"
    line: 658
    claim: "공유 정본의 사본 파일 이름을 바꾸면 검사 후보가 줄기만 한다. 개수 하한이 1 이라 빠진 것을 잡지 못한다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "658–717(D13-35, 받는 곳 없음). 다른 사본이 임포트하는 사본이 사라지는 것은 축 1c 가 잡는다."
    fix: "정본 이름과 그것을 부르는 플러그인에서 기대 사본 목록을 만들어 견준다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC21
    path: "plugins/spec-distill/tests/test_leader_seat.py"
    anchor: "class Confirm"
    line: 580
    claim: "D5-3 의 단언 셋이 아직 없다. 낡은 끝을 명령줄로 불러 1 이 나는 것, 보고와 --confirmed 사이에 든 새 `씀`, 대기 줄에 남의 고침과 내 고침이 함께 있을 때의 rules-reset 이다."
    touches: []
    decides: [OQ7, OQ8]
    kind: 공허
    harm: 낮음
    evidence: "첫째는 함수로만 잰다(594–602). reset 테스트 622 · 643 은 대기 줄에 한쪽만 심는다. docs/superpowers/specs/2026-11-22-qg-security-findings-design.md:122 의 받는 곳 「로드맵 끝의 후속 PR」 은 찾지 못했다."
    fix: "Confirm 클래스에 셋을 더한다. 동작은 그때 실험으로 확인했다고 적혀 있어 닫아도 된다."
    size: 작음
    held_by: "없음"
    확신: 중간
unanswered: "원문이 트리에 없는 여덟 묶음은 가르지 못했고, 일곱 묶음은 끝까지 보지 못했다(아래)."
```

`held_by: 없음` 은 `.claude/survey-2026-12-23/prs` 와 `issues` 에서 파일 · 함수 이름으로 찾아 맡는다는 글이 없었다는 뜻입니다. 이름 없이 뭉뚱그려 맡은 글은 놓쳤을 수 있습니다.

## 못 본 것

**가를 수 없음(필요한 것)**
- #486 과제별 Minor: 개수만 있습니다. SDD 원장이나 마지막 리뷰 원문이 필요합니다.
- #201 제안 24: 그때 합성기 출력 #10–#33이 필요합니다.
- #341 제안 5–14: 보관 사본 `qg-E2-recheck-pr341-2026-11-27-2` 의 지적 목록이 필요합니다. 트리의 리뷰 파일에는 「선택 9」 라는 수와 질문만 있습니다.
- SDD 장부 지적과 qg 코멘트의 「제외 패치」: GitHub PR 코멘트(#259 · #261 · #263 등)와 작업 폴더 원장이 필요합니다.
- #324 선택 지적 열넷과 #327 · #330 의 나머지: PR 본문이 필요합니다.
- D5-8 선택 지적 열둘: 설계 127행에는 예시만 있습니다. 그 리뷰의 결과 파일이나 PR 본문이 필요합니다.
- D13-2 plugin-evals qg 제안: 그 qg 결과 파일이 필요합니다.
- #507 §4의 15줄: 그 PR의 브랜치가 필요합니다.

**끝까지 못 봄(이 트리에서 이어 볼 수 있음)**
- D5-4 작은 것(같은 설계 123행)
- 35의 K9 잔손질 여섯과 H8 묶음: #326 · #370 · #486의 머지 표시까지만 봤습니다.
- D6의 11–14
- 34의 D3 · D4 · D6 「끝남」 행과 D15의 679행
- #324 기록 파일 이름
- #453 의존 표 이름을 두 테스트가 함께 무는 것이 겹침인지

끝남으로 센 #429 다섯은 코드에서 처리를 확인했지만, 갈래마다 테스트가 있는지는 보지 않았습니다.

## 이 구역 한눈에

- 동작이나 넘기는 정보의 결함은 다섯(RC1–RC5)이고, 먼저 고칠 것은 RC1(없는 「새 실패」)과 RC2(사유가 사라짐)입니다.
- 테스트 쪽은 대부분 단언 한두 개로 끝나는 빈틈입니다. RC17은 안전 요구라 먼저 볼 만하고, 크기가 중간인 것은 RC8뿐입니다.
- 닫아도 될 것은 RC6과 RC7의 (나)이며, RC5 · RC12의 (나) · RC14 · RC21도 닫기를 고를 수 있습니다.
~~~~

### 조사 50 — repo-researcher · R4 · 묶음 8
~~~~
# fixes-1.md 67개 — 「고치는 법」 이 설계 · 테스트와 부딪히는가

- 뿌리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이고, 아래 경로는 모두 이 뿌리 기준이다.
- 읽기(Read · Grep)만 했다. 테스트는 하나도 돌리지 않았다. 「붉어진다」 는 단언 글을 읽고 낸 판단이다.

표에서 줄여 쓴 경로:

| 줄임 | 실제 경로 |
|---|---|
| `QG/` | `plugins/quality-gates/` |
| `SD/` | `plugins/spec-distill/` |
| `SKILL` | `plugins/quality-gates/skills/quality-pipeline/SKILL.md` |
| `specs/` | `docs/superpowers/specs/` |

## 먼저 볼 것

1. **31-RC22(원칙 번호 걷기)는 승인된 설계와 정면으로 부딪힌다.**
   - `specs/2026-11-20-front-stage-restructure-design.md:221` 은 「철학 번호 P · AP · Law 는 남긴다」 이고, AC30(:371)도 같다.
   - `SD/tests/test_stage_prose_trim.sh:86` 은 앞단 글에서 P17 · P21 · P23 이 모두 사라지면 붉어진다.
   - 이 로드맵의 S4 「번호를 걷는다」 가 더 늦은 사용자 결정이다. 다만 S4 의 기록에서 AC30 을 뒤집는다는 말은 보지 못했다.
2. **24-RC2 는 적힌 대로 선언만 더하면 붉어진다.** `--emit-scanned` 도 정본 경로를 내야 한다.
3. **31-RC25 는 적힌 대로 하면 `quota exceeded` 가 `auth` 로 바뀐다.** `AUTH_ERROR_RE` 에 quota · billing · subscription 이 들어 있다.
4. **26-RC2 는 `docreview_state.py` 가 section6 을 불러오는 순간 격리 사본 테스트 여섯 자리가 깨질 수 있다.**

## ① 표

| 항목 | 바꾸는 것 | 부딪힘 | 근거 |
|---|---|---|---|
| 02-RC9 | 글만 | 없음 | `SKILL:220` 의 글자를 무는 테스트를 못 찾았다. `QG/tests/test_changelog_integrity.sh:209` 는 실패 문구일 뿐이다 |
| 04-RC1 | 글만 | 없음 | `QG/README.md:9` · `:25` 의 인용을 무는 테스트가 없다 |
| 04-RC2 | 글만 | 테스트 | `QG/tests/test_plain_readme.sh:15` 가 `^## Principles Instantiated$` 를 문다. `docs/plugin-authoring.md:11` 도 그 절을 필수로 적는다. 제목을 남기고 번호만 걷으면 부딪히지 않는다 |
| 04-RC3 | 글만 | 없음 | 함께 고칠 자리: `QG/scripts/setup-qg.sh:96` · `:100`, README:16 · 121 · 545 · 551 |
| 04-RC6 | 글만 | 없음 | `QG/tests/test_artifact_bounds.sh:11-26` 이 기본 5, 0~10 을 확인해 적을 값과 맞다. 29-RC3 과 같은 일 |
| 04-RC7 | 글만 | 없음 | README:475 는 `switches:begin/end` 표지 밖이라 `shared/tests/test_switch_tables.sh` 가 보지 않는다 |
| 05-RC1 | 글만 | 테스트 | `QG/tests/test_plain_qg_templates.sh:52` 가 `리뷰 범위: 이번 세션` 을 문다. SKILL:316 · README:351 을 함께 고친다 |
| 05-RC2 | 글만 | 테스트 | `QG/tests/test_verdict_no_reread.sh:387` 이 「건너뛰고 e2e 칸을 `안 함` 으로 둔 채 E6 만 돈다」 줄 수를 2 로 문다. SKILL:973 을 고치면 1 이 된다 |
| 05-RC4 | 글만(모델이 읽는 조건) | 없음 | SKILL:868. `test_qg_false_clean_floor.sh:33` 이 옛 조건을 베껴 두었다(18-RC3 과 함께) |
| 05-RC5 | 글만 | 테스트 | `QG/tests/test_security_reviewer_persona.sh:140` 이 `(P21)` 까지 문다. `test_v_requirements.sh:80` 은 색인 줄의 `Law 2` 를 문다(SKILL:1660 을 걷을 때만) |
| 05-RC6 | 글만 | 없음 | state-file-format.md:83 · 90 · 116. `test_artifact_slots.sh:212` 는 `artifact-critique/` 만 문다 |
| 05-RC8 | 동작 | 없음 | 07-RC1 · 26-RC3 과 같은 일. 네 사유를 이 러너에서 무는 테스트가 없다. 표 아래 「함께 볼 것」 참고 |
| 05-RC9 | 글만 | 없음 | 07-RC2 와 같다. 러너 머리 14-18행 |
| 06-RC5 | 글만 | 없음 | 변형 계약 · agent 테스트가 description 의 seed 를 물지 않는다. `shared/docreview/references/reviewing-document.md:67` · `:73` 도 seed 를 자리로 적는다 |
| 06-RC7 | 글만 | 없음 | 28-RC8 과 같은 줄(`docreview_state.py:12`)인데 가리킬 정본이 다르다. 하나로 정한다 |
| 07-RC1 | 동작 | 없음 | 05-RC8 과 같다 |
| 07-RC2 | 글만 | 없음 | 05-RC9 와 같다 |
| 07-RC4 | 글만 | 없음 | `runner_common.sh` 정본과 플러그인 사본 둘을 함께 고친다. `shared/tests/test_copy_of_contract.sh` 가 사본을 견준다 |
| 07-RC33 | 테스트 문서를 지움 · 고침 | 설계 | `specs/2026-11-22-qg-review-only-design.md:553` · `:573` Ruling 「R6 `tests/e2e-scenarios.md` … 그대로 둔다」 |
| 10-RC4 | 동작 또는 글 | 테스트 | `SD/tests/test_ask_material_wiring.sh:52` 가 두 skill 에 `--fix-rows` 가 없음을 문다. 글로 적는 둘째 방법은 부딪히지 않는다 |
| 15-RC4 | 글만 | 없음 | `runner_common.sh:65` 는 사본 둘과 함께 |
| 15-RC11 | 동작 | 테스트 | `QG/tests/test_detect_codex.sh:37` · `SD/tests/test_detect_codex.sh:26` 이 HOME 만 바꾼다. CODEX_HOME 에 로그인한 기계에서만 붉어지므로 `CODEX_HOME=` 을 비운다. 29-RC9 와 같다 |
| 15-RC12 | 동작(오류 글) | 없음 | `runner_common.sh:98` 과 사본 둘, `run_docreview_codex_reviewer.sh:92` |
| 17-RC1 | 테스트를 고침 | 없음 | 선언과 `--emit-scanned` 를 같이 고치면 `test_guards_coverage_bidirectional.sh` 와 맞다 |
| 17-RC2 | 테스트를 넓힘 | 없음 | 영어 꼴은 넓힌 대상에서 SKILL:1634(허용되는 부정문) 하나만 걸린다. 한국어 꼴은 재지 않았다 |
| 17-RC3 | 테스트 문서를 지움 · 고침 | 설계 | 07-RC33 과 같다 |
| 17-RC16 | 테스트를 고침 또는 지움 | 없음 | 머리만 고치면 부딪히지 않는다. 지우면 README:21 의 이름과 kill switch 글자 확인을 옮길 자리가 필요하고, OQ8 승인 표에 올린다 |
| 17-RC21 | 테스트 범위를 바꿈 | 없음 | `QG/references/` 에 은퇴 이름 넷이 0건이라 넣어도 붉어지지 않는다 |
| 18-RC1 | 글, 테스트 케이스를 지움 | 없음 | 두 값은 따로 재어진다: same_as_head 는 `test_resolve_baseline.sh:251-264`, worktree_dirty 는 `test_check_review_scope.sh:53` · `:86`. 지우면 OQ8 표에 올린다. v10 의 R13(`specs/2026-10-08-qg-v10-rebuild-design.md:438`)은 `test_diff_test_results.py:256` 이 두 트리가 같은지로 잰다 |
| 18-RC3 | 테스트를 지움 또는 고침 | 테스트 | README:18 이 이 테스트를 regression 으로 든다. 둘째 방법은 그대로는 안 된다: verdict.py 는 `scope-empty` 를 받기만 하고 계산하지 않는다(판단은 SKILL:821 표). 지우면 README:18 · `docs/removed-tests.md` · OQ8 표 |
| 18-RC7 | 테스트 문서를 지움 · 고침 | 설계 | 07-RC33 과 같다 |
| 18-RC11 | 테스트를 고침 | 없음 | 바꾼 정규식을 SKILL 에 대 보니 0건이다 |
| 18-RC12 | 테스트를 고침 | 테스트 | frontmatter 의 allowed-tools 는 entry_preflight 한 줄뿐이다. 그것만 읽으면 `test_skill_bash_allowlist_narrow.sh:14` 의 `run_codex_reviewer.sh` 확인이 붉어져 함께 바꾼다 |
| 24-RC1 | 글만 | 없음 | `shared/tests/test_runner_disposition.sh:40-41` 주석 |
| 24-RC2 | 테스트 선언 | 테스트 | `--emit-scanned`(:100-106)는 `plugins/…` 링크 경로만 낸다. 정본 글롭만 더하면 `test_guards_coverage_bidirectional.sh:91-101` 이 「아무것도 안 덮는다」 로 붉어진다 |
| 24-RC3 | 테스트 선언 | 없음 | `--emit-scanned` 는 본문보다 먼저 끝나야 한다. 아니면 커버리지 락이 스위트를 통째로 돌린다(`test_guards_declaration_mapping.sh:11-13`) |
| 24-RC4 | 테스트를 조임 | 없음 | 26-RC19 와 같다. 하한 값은 설계가 계획에 맡겼다(`specs/2026-09-14-plugin-root-cwd-fallback-design.md:354`). 파일 머리 109-110행은 원장 + 등호를 「층위 교체(후속)」 로 적는다. 하한이 세는 것은 가드 줄이 아니라 가드를 지나는 펜스다(:498-511) |
| 24-RC6 | 테스트를 넓힘 | 없음 | `specs/2026-10-09-skill-only-surface-qg-handoff.md:66` 은 qg 가 2.1.295 에서 통과했다고 적는다. 지금 판으로는 돌리지 않았다 |
| 24-RC7 | 테스트 등록 | 없음 | `test_docreview_state.sh:100` · `:112` 에 같은 까닭의 등록 선례가 있다 |
| 25-RC6 | 글만 | 없음 | SKILL:1476 · 1479 · 1668 의 글자를 무는 테스트가 없다. 준비 단계 제목은 남긴다 |
| 25-RC7 | 글만 | 없음 | 항목이 든 줄의 「철학」 글자를 무는 단언이 없다. 앞단 다섯 파일로 넓히면 31-RC22 와 같은 충돌이 난다 |
| 25-RC11 | 글만 | 없음 | 두 테스트 글은 라벨 · 주석이다 |
| 26-RC1 | 동작 | 없음 | `docreview_state.py:1338`. 무는 단언을 못 찾았다. 펜스로 감싼 문서를 쓰는 `cases.sh:840-853` · `:989-997` 은 고친 뒤 꼭 돌린다 |
| 26-RC2 | 동작 | 테스트 | `docreview_state.py` 는 지금 `docreview_config` 만 불러온다. section6 을 더하면 두 파일만 복사하는 자리가 깨진다: `shared/tests/fixtures/docreview/cases.sh:4609` · `cases_advice.sh:526` · `cases_ask.sh:304` · `:414`, `SD/tests/test_reviewing_spec_entry_fence.sh:309` · `test_reviewing_spec_residue.sh:108`. `test_reviewing_brief_residue.sh:109` 의 목록도 본다 |
| 26-RC3 | 동작 | 없음 | 05-RC8 과 같다 |
| 26-RC19 | 테스트를 조임 | 없음 | 24-RC4 와 같다 |
| 28-RC8 | 글만 | 없음 | 06-RC7 과 같은 줄. 테스트 머리말 둘은 주석이다 |
| 29-RC2 | 글만 | 설계 | `specs/2026-11-18-official-switches-state-design.md:152` 가 「이 레포에서 재지 않았다 … README 는 확인하는 법을 함께 적는다」 로 정했다. README:465 의 실측이 Bash 스크립트까지 본 것인지는 확인하지 못했다 |
| 29-RC3 | 글만 | 없음 | 04-RC6 과 같다 |
| 29-RC9 | 동작 | 테스트 | 15-RC11 과 같다. `specs/2026-12-07-model-routing-followups-design.md:145` 의 CODEX_HOME 우선과는 맞다 |
| 31-RC22 | 글만 | 둘 다 | 설계: 「먼저 볼 것」 1. 번호를 무는 단언은 표 아래 목록 |
| 31-RC25 | 동작 | 테스트 | `QG/tests/test_codex_exit_meta.sh:108-110` 이 `quota exceeded` → `quota` 를 문다. auth 가 목록 맨 앞이라 `auth` 로 바뀐다. quota 갈래를 앞에 두거나 낱말을 뺀다 |
| 31-RC32 | 설정 | 없음 | `specs/2026-10-17-shared-review-engine-devices-design.md:177` 이 레포가 `.claude/settings.json` 의 env 로 빼는 길을 허용한다. 값은 기본 목록을 통째로 대신하므로 `README*` · `CHANGELOG*` 도 적는다. 기본 목록 자체를 바꾸면 이 설계와 부딪힌다 |
| 31-RC36 | 동작 | 설계 | `specs/2026-11-24-qg-planted-text-suite-lock-design.md:87` 이 로드맵 사이 겹침 막기를 하지 않는 것으로 두고, :301 이 「로드맵마다 하나」 로 적는다. :87 은 테스트 묶음 쪽 몫으로 넘긴다 |
| 31-RC39 | 동작(보이는 글) | 설계 | 같은 설계 AC16(:347)과 미룸 표(:525) 「보이는 글을 바꾸면 … 정본의 겉(AC16)이 바뀐다」. 그 표가 #377 로 넘겼으니 승인만 받으면 된다. `SD/tests/test_suite_lock.py:245` 는 빈 잠금 글만 문다 |
| 31-RC54 | 동작(agent 도구) | 둘 다 | 설계 `specs/2026-10-17-shared-review-engine-devices-design.md:181` 「`tools:` allowlist 와 웹 금지는 그대로」, :81. 테스트 `test_security_reviewer_persona.sh:59` · `:140`, `test_code_recritic_frontmatter.sh:20`, `test_plain_field_path.sh:39-40`, `QG/tests/harness/test_skill_orchestration_behavior.sh:232` |
| 31-RC55 | 동작(보안 경계) | 테스트 | `SD/tests/test_check_brief.sh:1061-1062`(펜스 안 `## 7.` 은 막혀야 한다), `test_brief_body.py:664`, `test_brief_bundle.sh:202-223` |
| 31-RC56 | 이슈 정리뿐 | 없음 | `specs/2026-12-08-intent-sync-rethink-design.md:551` 이 받는 곳을 #489 로 적는다. #442 로 합치면 가리킴이 끊긴다. 실제로 고칠 때는 `test_brief_body.py:72` 가 붉어질 수 있다 |
| 31-RC67 | 동작 | 없음 | 찾은 펜스 케이스는 단순한 세 글자 펜스라 CommonMark 판독으로도 같다(`test_roadmap_model.py:218`, `test_workflow_superpowers.py:36-39`, `test_merge_prep.py:421` · `:1004` · `:1028`). 일부만 봤다(④) |
| 31-RC77 | 글만, 테스트 갈래 | 없음 | `reviewing-document.md:23` 의 그 문장을 무는 테스트가 없다. `test_codex_gate_observation.sh:272` 는 발견된 라벨만 거르는 목록이다 |
| 34-RC12 | 글만 | 없음 | 제목 `## Principles Instantiated` 는 남긴다(04-RC2) |
| 36-RC19 | 테스트를 조임 | 없음 | `specs/2026-11-26-test-prune-design.md:289` 가 이 수리를 가장 먼저 하라고 적는다 |
| 37-RC5 | 동작 | 없음 | `shared/tests/test_workspace.py` 에서 본 뿌리 값은 모두 절대경로다. `shared/workspace/workspace.py:129` |
| 42-RC1 | 동작 | 없음 | `test_qg_worktree_helper.sh:154-157` 은 `.git` 없는 폴더를 지우는 것만 문다. 다른 저장소만 거르면 통과한다 |
| 42-RC3 | 동작 | 둘 다 | 설계 `specs/2026-10-08-qg-v10-rebuild-design.md:332` 가 「차등 새 실패 K」 꼴을 정했다. 테스트 `test_v1_verdict_line.sh:91` · `:93` · `:172`, `test_verdict_no_reread.sh:287` · `:290` · `:295` · `:354` · `:359` · `:362`, `test_review_scope_composition.sh:163`. verdict.py:226-245 도 정수만 받는다 |
| 42-RC5 | 동작 또는 글 | 없음 | `test_secret_scan.py` · `test_secret_scan_fp.py` 에 HTML 주석 · 강조 · 엔티티 케이스가 0건이다. 글로 가면 README:184-194 |
| 42-RC11 | 실측 뒤 동작 또는 글 | 없음 | 설계 · README 의 `config.toml` 언급은 프로필 이야기뿐이고 이 물음을 정한 문장은 없다 |

**31-RC22 의 번호를 글자로 무는 단언**

- `QG/tests/`
  - `test_security_reviewer_persona.sh:140`
  - `test_code_recritic_frontmatter.sh:83`
  - `test_v_requirements.sh:80`
  - `test_governance_no_capability_caps.sh:144`
- `SD/tests/`
  - `test_stage_prose_trim.sh:86`
  - `test_decompose_surface.sh:225`(제목 `## 재결정 규약 (P23)`)
  - `test_brief_review_meta.sh:18`
  - `test_readme_sync.sh:132` · `:175`
  - `test_roadmap_status.sh:2151`
  - `test_check_verbatim_coverage.sh:89` · `:255`
  - `test_brief_review_ng3.sh:58`
  - `test_distortion_devices.sh:64`
  - `test_overdesign_rubric.sh:330`
- `shared/tests/test_writer_trust_notice.sh:96`

**05-RC8 · 07-RC1 · 26-RC3 에서 함께 볼 것**

- `write_failclosed`(`shared/codex/runner_common.sh:86-101`)는 `exit_code` 를 쓰지 않는다. 러너 머리의 스키마에는 그 칸이 있다.
- 쓰기에 실패하면 rc 1 을 낸다. 형제 러너처럼 `|| exit 3` 을 붙여야 rc 3 계약이 지켜진다(`run_docreview_codex_reviewer.sh:82`).
- 오류 머리가 `[spec-distill]` 로 나온다. 15-RC12 와 함께 고친다.

## ② 센 수

| 부딪힘 | 개수 | 항목 |
|---|---|---|
| 없음 | 45 | 표 참고 |
| 테스트 | 13 | 04-RC2 · 05-RC1 · 05-RC2 · 05-RC5 · 10-RC4 · 15-RC11 · 18-RC3 · 18-RC12 · 24-RC2 · 26-RC2 · 29-RC9 · 31-RC25 · 31-RC55 |
| 설계 | 6 | 07-RC33 · 17-RC3 · 18-RC7 · 29-RC2 · 31-RC36 · 31-RC39 |
| 둘 다 | 3 | 31-RC22 · 31-RC54 · 42-RC3 |
| 못 봄 | 0 | 일부만 본 것은 ④ |

**글이 아니라 동작을 고쳐야 하는 것: 16개**(같은 일을 묶으면 12가지)

- 05-RC8 = 07-RC1 = 26-RC3
- 15-RC11 = 29-RC9
- 26-RC2 = 31-RC67(대상 목록은 일부만 겹친다)
- 15-RC12 · 26-RC1 · 31-RC25 · 31-RC36 · 31-RC39 · 31-RC55 · 37-RC5 · 42-RC1 · 42-RC3

이 수에 넣지 않은 것:
- 고르는 길에 따라 동작이 바뀌는 것: 10-RC4 · 42-RC5 · 42-RC11
- 사용자 결정이 먼저인 것: 31-RC54
- 적힌 고치는 법이 이슈 정리뿐인 것: 31-RC56

**답을 받은 결정에 닿는 것**

- OQ6(설계와 다르면 모아서 묻는다): 위 「설계」 와 「둘 다」 9개. e2e-scenarios.md 셋을 하나로 묶으면 물을 것은 7가지다.
- OQ8(지우기는 표로 승인): 07-RC33 = 17-RC3 = 18-RC7, 17-RC16, 18-RC1, 18-RC3 — 지우는 길을 고를 때만.

## ③ repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-11-22-qg-review-only-design.md"
    anchor: "R6 `tests/e2e-scenarios.md`(스스로 legacy 라 적고 아무도 읽지 않는 옛 Gate-2 수동 시나리오)는 그대로 둔다"
    line: 553
    claim: "e2e-scenarios.md 를 그대로 두기로 한 Ruling 이 있다(:573 에도). 07-RC33 · 17-RC3 · 18-RC7 의 「남길 것만 남기거나 파일째 지운다」 와 부딪힌다."
    touches: []
    decides: []
  - id: RC2
    path: "docs/superpowers/specs/2026-11-18-official-switches-state-design.md"
    anchor: "`env` 칸의 값이 Bash 로 도는 스크립트에 닿는지는 이 레포에서 재지 않았다"
    line: 152
    claim: "README 가 재지 않았다고 적고 확인하는 법을 함께 적기로 정했다. 29-RC2 가 문장을 실측 범위로 바꾸면 이 결정이 바뀐다."
    touches: []
    decides: []
  - id: RC3
    path: "docs/superpowers/specs/2026-11-24-qg-planted-text-suite-lock-design.md"
    anchor: "다른 로드맵의 전체 스위트와 겹치는 것 막기 — 잠금이 로드맵마다 따로다"
    line: 87
    claim: "로드맵 사이 겹침 막기를 이 설계가 하지 않는 것으로 두고 테스트 묶음을 맡은 쪽의 몫으로 넘겼다. 잠금 폴더도 로드맵마다 하나로 정했다(:301). 31-RC36 은 이 자리를 바꾼다."
    touches: []
    decides: []
  - id: RC4
    path: "docs/superpowers/specs/2026-11-24-qg-planted-text-suite-lock-design.md"
    anchor: "보이는 글을 바꾸면 지휘자가 읽는 정본의 겉(AC16)이 바뀐다"
    line: 525
    claim: "describe · show 의 글을 바꾸지 않은 까닭이 AC16(:347)이고, 받는 곳을 #377 로 적었다. 31-RC39 는 그 미룸을 받는 일이라 승인을 얹어야 한다."
    touches: []
    decides: []
  - id: RC5
    path: "docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md"
    anchor: "철학 번호 P · AP · Law 는 남긴다"
    line: 221
    claim: "앞단 글 줄이기에서 철학 번호를 남기기로 했고 AC30(:371)도 「철학 번호는 남는다」 다. 31-RC22 와 부딪힌다. 이 로드맵의 S4 「번호를 걷는다」 가 더 늦은 결정이다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/tests/test_stage_prose_trim.sh"
    anchor: "AC30: 철학 번호가 하나도 없다 — 지우기가 넘쳤다"
    line: 86
    claim: "앞단 다섯 파일과 roadmap-draft 폴더에서 P17 · P21 · P23 이 모두 사라지면 붉어진다. 31-RC22 와 함께 고쳐야 한다."
    touches: []
    decides: []
  - id: RC7
    path: "docs/superpowers/specs/2026-10-17-shared-review-engine-devices-design.md"
    anchor: "`tools:` allowlist 와 웹 금지는 그대로."
    line: 181
    claim: "보안 리뷰어의 도구 목록과 웹 금지를 유지하기로 했다. :81 은 security-reviewer 웹 금지를 유지할 안전장치로 든다. 31-RC54 는 이 결정을 다시 묻는 일이다."
    touches: []
    decides: []
  - id: RC8
    path: "plugins/quality-gates/tests/test_security_reviewer_persona.sh"
    anchor: "would create an exfiltration channel \\(P21\\)"
    line: 140
    claim: "웹 금지의 근거 문장까지 문다. :59 는 tools 줄을 문다. 31-RC54 와 05-RC5 를 하면 붉어진다."
    touches: []
    decides: []
  - id: RC9
    path: "docs/superpowers/specs/2026-10-08-qg-v10-rebuild-design.md"
    anchor: "차등 새 실패 K"
    line: 332
    claim: "판정 줄의 꼴을 정한 자리다. 42-RC3 의 「안 잼」 은 숫자 칸에 글자를 넣어 이 꼴을 바꾼다."
    touches: []
    decides: []
  - id: RC10
    path: "plugins/quality-gates/tests/test_v1_verdict_line.sh"
    anchor: "차등 새 실패"
    line: 91
    claim: "판정 줄의 「차등 새 실패 <수>」 를 글자로 문다. test_verdict_no_reread.sh 와 test_review_scope_composition.sh:163 도 같다. 42-RC3 과 함께 고쳐야 한다."
    touches: []
    decides: []
unanswered: "README:465 의 env 실측이 Bash 스크립트까지 본 것인지(29-RC2), codex 가 프로젝트의 .codex/config.toml 을 읽는지(42-RC11), 지금 claude CLI 로 qg 가 validate --strict 를 통과하는지(24-RC6)는 레포 글로 답할 수 없다"
```

## ④ 못 본 것

통째로 못 본 항목은 없다. 아래는 일부만 본 것이다.

- **31-RC67**
  - `conductor_ledger.py` · `check_bundle_coverage.py` · `seed_body.py` 는 테스트에서 펜스 글자만 찾아봤다. 앞의 둘은 `.py` 테스트만 봤다.
  - `check_invocation_surface.py` 의 펜스 케이스는 열지 않았다.
  - 이 스크립트들을 따로 복사해 돌리는 테스트가 section6 을 함께 복사하는지도 다 보지 않았다.
- **17-RC1**: `test_plain_field_path.sh` · `test_plain_synth_output.sh` · `test_synthesize_ask_line.sh` 는 선언과 `--emit-scanned` 줄만 봤다. 본문이 실제로 여는 파일은 보지 않았다.
- **17-RC2**: 새로 넣을 한국어 꼴이 지금 skill 글에 걸리는지 재지 않았다.
- **설계를 낱말로만 찾고 0건이었던 것**: 10-RC4(`--fix-rows` 부재의 바탕), 31-RC55(종결 규칙), 42-RC1, 42-RC5. 다른 낱말로 적힌 결정이 있을 수 있다.
- **04-RC3**: v10 설계에 관련 문장이 있는지 확인하지 않았다.
- **열린 PR**: 항목 글이 든 #495 · #506 · #508 의 내용은 이 트리에 없어 보지 않았다.
~~~~

### 조사 51 — repo-researcher · R4 · 묶음 8
~~~~
# fixes-2.md 66개 — 「고치는 법」 과 설계 · 테스트의 부딪힘

- 표의 상대경로는 뿌리 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup/` 기준이다.
- 줄임: `SD` = `plugins/spec-distill`, `T` = `plugins/spec-distill/tests`, `SP` = `docs/superpowers/specs`, `CE` = `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief`, `E2설계` = `SP/2026-11-24-leader-step-guides-restart-design.md`, `수리설계` = `SP/2026-11-25-team-layout-repairs-design.md`.
- 읽기와 검색만 했다. 테스트는 돌리지 않았다. 열린 PR(#497 · #503 · #506 · #507 · #508 등)의 내용은 이 트리에서 볼 수 없었다.
- 「없음」 은 찾은 범위에서 무는 설계 · 테스트가 없었다는 뜻이다. 조건이 있으면 근거 칸에 적었다.

## ① 표

| 항목 | 바꾸는 것 | 부딪힘 | 근거 |
|---|---|---|---|
| 08-RC1 | 동작(생성기) 또는 글(틀) | 테스트 | 틀 17–18행을 바꾸는 길은 `T/test_decompose_surface.sh:175` 와 `T/test_entry_guidance.sh:15,24` 가 문다. `render_team_roadmap`(`SD/scripts/team_write.py:284-293`)이 바꾸는 길은 물리지 않는다 |
| 11-RC1 | 글만 | 설계 | `E2설계:141` 이 지금 조건 「다음 걸음이 「검수 — 누가 leader」 일 때」 를 글자로 정했다. 옛 조건을 무는 테스트는 없다. `T/test_walk_docs.py:177-179` 의 「검수 묶음」 등은 남겨야 한다 |
| 11-RC2 | 글만(틀 포함) | 둘 다 | `E2설계:232,244,250` 은 담당자가 부른다고 정했다(리더 쪽을 고르면 어긋난다). 담당자 쪽을 골라 32행을 지우면 `E2설계:141` 과 `T/test_walk_docs.py:177` 에 걸린다. `T/test_merge_prep.py:1307-1309` 는 `merge_prep.py fill` 줄이 하나여야 한다 |
| 11-RC3 | 글만 | 없음 | 불릿을 더하는 것은 막히지 않는다. `E2설계:256` 이 team 결과 파일을 PR 번호 대신 과제 · 계획 번호로 적어 「검수 뒤 PR」 과 맞는다 |
| 11-RC5 | 글만 | 없음 | 차례가 `E2설계:242,244` 와 맞는다. `T/test_conducting_loop.sh:373-386` 의 관문 문장은 그대로 두고, 「rc 1 이면」 꼴로 쓰지 않는다 |
| 11-RC7 | 글만 | 없음 | 자리 이름만 더하면 된다. 「team 형식 로드맵이면 … conducting-team.md 를 따른다」 문장은 걸음 1 · 6 · 7 에 금지다(`T/test_walk_docs.py:164-165`). 온톨로지의 「넘김 확인 줄」 · 「지휘 기록」 행도 함께 고칠 자리다 |
| 11-RC8 | 글만 | 테스트 | `T/test_finish_commit_roadmap.sh:392,421` 이 「열한 칸 표」 가 든 자리표 글자를 바꿔 끼운다. 설계는 이 일을 E5 로 보냈다(`E2설계:523`) |
| 11-RC9 | 글만 | 테스트 | 차례 줄은 파서가 읽는다. `SD/scripts/conductor_toc.py:134-137` 은 마지막 ` — ` 뒤가 경로 하나여야 받는다. 구절을 경로 뒤에 붙이면 `TocError` 로 맞추기 명령까지 멈춘다. 경로 앞에 넣으면 된다 |
| 11-RC10 | 글만 + (정하면) 동작 | 둘 다 | 글 맞춤은 자유롭다. 옛 절을 걷는 쪽만 부딪힌다: `SP/2026-11-19-conductor-state-branch-design.md:345`(AC6), `T/test_conductor_state.py:524-530`, `T/test_conductor_status.py:366-378`, `T/test_control_plane.py:944-969` |
| 11-RC11 | 동작 | 테스트 | `T/test_roadmap_ontology.py:43` 이 쓰는 주인을 `conductor_state.py`(`confirm_line`)로 박았다. 명령을 원장에 두고 온톨로지 칸을 바꾸면 함께 고친다. 지시서가 부르는 이름은 `COMMANDS` 에 있어야 한다(`T/test_conducting_loop.sh:274-295`) |
| 11-RC12 | 글만 | 없음 | `T/test_roadmap_ontology.py:105-119` 는 칸 수와 토큰만 본다. `T/test_conducting_reference.sh:326-342` 는 고침과 같은 쪽이다 |
| 11-RC15 | 글 · agent 삭제(#506) | 둘 다 | 옮김 대조 삭제가 `수리설계:462`(AC31) · `E2설계:127`, 그리고 `T/test_epic_conductor_skill.sh:97-146` · `T/test_conductor_dispatch_reference.sh:35,113,159` 와 부딪힌다. #506 이 테스트를 함께 고치는지는 못 봤다 |
| 11-RC16 | 글만 | 없음 | `E2설계:125`(공통 문단은 한 곳, 나머지는 가리킴)와 맞는다. 80자 넘는 같은 문장을 두 지시서에 넣지 않는다(`T/test_conducting_loop.sh:537`) |
| 11-RC17 | 글만 | 없음 | 구절을 더하는 것은 막히지 않는다. 「종료 코드 1(새 실패)」 줄은 하나로 둔다(`T/test_merge_prep.py:1363-1375`) |
| 12-RC1 | 동작(오류 글) | 없음 | `send` · `ack` 를 요구하는 테스트가 없다. `T/test_conductor_state_branch_docs.py:102` 는 두 이름을 금지한다 |
| 12-RC2 | 동작 | 테스트 | 11-RC11 과 같다 |
| 12-RC3 | 동작(오류 글) | 테스트 | `T/test_team_sync.sh:218` 이 `job new` 의 「로드맵을 쓰지 않았다」 를 양성 대조로 박았다. `T/test_team_write.sh:717,1654,1657` 은 `update` 의 머리를 요구한다. 설계 `수리설계:182` 는 명령별 머리 쪽이다. 대상을 말하지 않는 글로 바꾸면 두 파일이 다 깨진다 |
| 12-RC4 | 글만(주석) | 없음 | docstring 을 무는 테스트가 없다 |
| 12-RC5 | 글만(주석) | 없음 | 위와 같다. 자리표는 `SD/scripts/conductor_ledger.py:19` |
| 12-RC7 | 글만(주석) | 없음 | 무는 테스트가 없다 |
| 12-RC10 | 글만(주석) | 없음 | 옛 정본 가리킴을 무는 테스트가 없다(검색함) |
| 13-RC1 | 동작 + 글 | 없음 | 조건: 첫 줄 `raw-source: NO-FRAMING` 과 `seed: 없음` 은 그대로 두고 기록 줄을 따로 낸다. 판결을 바꾸면 `T/test_raw_source.py:152-157` 과 `SP/2026-12-08-intent-sync-rethink-design.md:225` 에 걸린다. 기록 경로는 `SD/scripts/record_source.py:90` 이 이미 읽는다 |
| 22-RC3 | 테스트를 세게 | 없음 | `T/test_roadmap_status.sh:1058-1060` 에는 `holder_history` 가 있고 `:1114-1116` 에는 없다 |
| 26-RC7 | 동작 | 테스트 | `T/test_roadmap_status.sh:1071,1075,1079` 의 변이가 `if tip and not git.is_ancestor(tip, main):` 등 코드 글자에 매인다. `T/test_merged_by_pr.py:191` 은 `is_ancestor(a,b)` 를 흉내 낸다. 메서드 이름과 부르는 줄을 두고 속만 바꾸면 지난다 |
| 27-RC1 | 글만(로드맵 기록) | 없음 | 125행이 F5 의 「결정」 줄인 것을 확인했다. 이 로드맵을 읽는 테스트는 없다 |
| 27-RC2 | 글만(로드맵 기록) | 설계 | `E2설계:137` 「커밋된 로드맵의 문장은 … 고치지 않는다」 · `:283` 「커밋된 로드맵은 고치지 않는다」. 다만 둘은 손 절차 가리킴과 낱말 이야기다. 끄기 변수 문장을 직접 정한 것은 아니다. 테스트는 틀만 본다(`T/test_entry_guidance.sh:21`) |
| 27-RC3 | 머지 순서 | 없음 | 파일 고침이 아니다. PR 내용은 못 봤다 |
| 27-RC4 | 머지 순서 | 없음 | 위와 같다 |
| 27-RC5 | 글만(로드맵) | 없음 | 무는 테스트가 없다. 범위 고침이라 재분해 절차와 사용자 승인이 든다(`SD/references/roadmap-ontology.md:18`) |
| 27-RC7 | 글만(로드맵) | 없음 | 위와 같다 |
| 27-RC9 | 글만(로드맵) | 설계 | `E2설계:530` 은 사용자 결정(2026-11-24 「뒤로 넘긴다 (권장)」)으로 R5 에 보냈다. `docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md:45` 도 「품질 게이트 담당자도 함께」 로 범위에 넣었다. 어느 쪽을 골라도 승인된 글 하나를 바꾼다 |
| 27-RC10 | 글만(설계 표) | 없음 | 이유 칸에 재분해를 덧붙이는 것은 같은 표의 관례다(`E2설계:523`). 받는 곳 칸이 R5 로 남으면 계산에는 계속 열린 넘김이다 |
| 27-RC17 | 동작 또는 글 | 둘 다 | 설계 `SP/2026-10-17-epic-conductor-design.md:190` 이 「이미 머지됐으면 다음 로드맵 수정 PR 본문」 으로 정했다. 「처리됨」 을 걷으면 `T/test_roadmap_status.sh:1561,1572` · `T/test_conductor_state.py:379` 가 깨진다 |
| 27-RC20 | 글만(틀 · 시작 묶음) | 테스트 | `T/test_team_files.py:57,61-66` 이 지금 문장을 글자로 문다. 설계와는 맞는다. 다만 `수리설계:575-577,579` 는 문장을 계획 4 앞 설계 대화에서 정하라고 했다 |
| 28-RC5 | 정리 대상에서 빼기 | 없음 | 파일 고침이 아니다 |
| 28-RC7 | 글만 | 없음 | `SD/README.md:209` 와 `SD/scripts/roadmap_render.py:5` 를 무는 테스트가 없다 |
| 28-RC15 | 테스트의 입력 | 없음 | 고치는 법이 그 테스트들을 바꾸는 일이다. `T/test_roadmap_status.sh:1146-1260` 은 「실데이터」 를 재는 단언이라, 사본으로 바꾸면 재는 뜻이 달라진다 |
| 31-RC2 | #506 의 삭제 | 둘 다 | 11-RC15 와 같다 |
| 31-RC3 | 동작 | 없음 | 조건: 알림만 내고 rc 는 0 으로 둔다. 설계 `SP/2026-10-17-epic-conductor-design.md:536` 이 #265 로 미룬 일이다 |
| 31-RC7 | #506 의 삭제 | 둘 다 | 11-RC15 와 같다 |
| 31-RC8 | 동작 | 없음 | 지금 `drop` 테스트(`T/test_conductor_ledger.py:139-143,3490-3497,3596`)는 한 에픽뿐이다. `--where` 는 칸 하나만 받아, 멈추기만 하면 그 줄을 지울 길이 없다. 에픽을 좁히는 인자가 함께 든다 |
| 31-RC63 | 글만 | 없음 | 걸음 3 · 4 · 6 의 글자 락(`T/test_conducting_loop.sh:42-71`)을 남기면 된다 |
| 31-RC64 | 동작 | 없음 | 첫째와 둘째를 무는 테스트를 찾지 못했다. `SD/scripts/conductor_ledger.py:1079-1082,1109-1125` 를 확인했다. `may_unlock` 은 이미 예외를 「못 푼다」 로 읽는다(`T/test_conductor_ledger.py:3697-3698`) |
| 31-RC88 | 글만 | 설계 | 세 줄이 승인된 글과 거의 같다: `SP/2026-12-19-session-notice-delivery-design.md:97,100,101`. 고치는 법이 새 글을 적지 않아 뜻이 바뀌는지는 가리지 못했다. 무는 테스트는 없다 |
| 34-RC1 | 동작 | 없음 | 「열림」 을 요구하는 테스트(`T/test_parallel_recommend.py:411-415,573-621`)에 「끝남」 은 없다. `_section` 말고도 `MERGED` 만 보는 자리가 둘 더 있다(`SD/scripts/review_intents.py:129,200`) |
| 34-RC7 | #506 의 삭제 | 둘 다 | 11-RC15 와 같다. #506 이 안 들어가 걸음 6 에 한 줄 더하는 길은 물리지 않는다 |
| 34-RC9 | 동작 | 없음 | 31-RC3 과 같다 |
| 34-RC11 | 동작 | 없음 | `c_drop` 만 봤다(31-RC8 과 같다). 나머지 다섯은 고침이 정해지지 않아 견주지 못했다 |
| 34-RC14 | 글만 | 테스트 | `T/test_epic_handoff.sh:30,100-136` 이 team 줄을 치환 표로 바이트 대조한다. 고치는 법이 이미 표 한 행을 든다 |
| 34-RC15 | 글만(로드맵) | 설계 | `CE/roadmap.md:138` 「안 한다: 새 기능」. 범위는 재분해와 사용자 승인으로만 바꾼다 |
| 34-RC16 | 글만(로드맵) | 없음 | 예약 넓히기는 `E2설계:523-528` 이 E5 로 보낸 일과 맞는다. 재분해 절차가 든다 |
| 35-RC1 | 글만(로드맵) | 설계 | 34-RC15 와 같은 줄 |
| 35-RC4 | 글만(묶음) | 없음 | `CE/R5.md:48` 의 D31 과 `:22` 의 「만들지 않는다」 가 한 파일에서 어긋난다. 고침은 사용자 결정 쪽이다. 묶음은 생성기가 주인이라 손으로 고칠지는 절차를 따른다 |
| 35-RC5 | 글만(로드맵 · 계획) | 설계 | `수리설계:247,381,462` 가 c3a 를 계획 4 의 몫과 AC31 로 승인했다. 빼려면 설계도 고친다 |
| 36-RC12 | 글만(로드맵) | 설계 | 34-RC15 와 같은 줄. `CE/roadmap.md:142` 에 없는 `conductor_mail.py` 가 있는 것도 확인했다 |
| 36-RC14 | 글만(기록) | 설계 | `E2설계:410,412,436,437,538` 이 재서 지휘 기록에 적기로 하고 받는 곳을 E2 로 적었다. 「재지 않기로」 를 고르면 AC18 · AC35 · AC36 을 거둔다. AC20 만 「못 쟀으면 못 쟀다고」 를 받는다 |
| 37-RC1 | 글만(로드맵 · 이슈) | 설계 | 34-RC15 와 같은 줄. 이슈로 옮기면 R5 범위와는 부딪히지 않지만 `SP/2026-11-29-mail-retire-remote-spawn-design.md:332-337` 의 받는 곳을 고친다 |
| 37-RC3 | 글만(지시) | 설계 | 같은 설계 `:337` 이 「막으려면 새 멈춤 조건이 든다」 며 R5 로 미뤘다. 글자 락(`T/test_conductor_dispatch_reference.sh:168-191,222-238`)은 「끝 커밋이 리더가 올린」 을 다시 쓰지 않으면 지난다 |
| 37-RC4 | 글만(로드맵 · 이슈) | 없음 | qg E5 의 「안 한다」(`docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md:71`)에 겹치는 말이 없다. 재분해 절차가 든다 |
| 37-RC7 | 동작 | 없음 | `SD/scripts/merge_check.py:257-269` 의 문장을 무는 테스트가 없다 |
| 37-RC8 | 글만(지시) | 설계 | `SP/2026-12-09-hc-workspace-convention-design.md:111` 은 「그 자리에 레포가 없으면 받아 올지 묻는다」 다. 「not a git repository」 일 때로만 좁히면 폴더가 아예 없는 경우가 빠질 수 있다. `hc exec` 이 그때 내는 글은 재지 못했다 |
| 41-RC1 | 글만 | 테스트 | 같은 문장을 `T/test_model_routing_docs.py:256-259,317-341` · `T/test_walk_docs.py:27-39` · `T/test_end_gates.sh:133` · `shared/tests/test_model_tier_sites.sh:412` 가 글자로 문다. 자리는 여섯이 아니라 일곱이다. `SD/skills/spec-review/SKILL.md` 가 빠졌다. 설계(`SP/2026-12-23-leader-model-cap-design.md:48`)는 이미 따옴표 꼴이다 |
| 41-RC2 | 글만 | 테스트 | 끝 문장을 일곱 자리 모두에서 같게 문다(`T/test_model_routing_docs.py:266-268` · `T/test_walk_docs.py:37-39` · `T/test_end_gates.sh:136`). 세 틀만 바꾸려면 락을 자리별로 가른다. 설계 `SP/2026-12-23-leader-model-cap-design.md:67` 은 고침 쪽이다 |
| 42-RC2 | 동작 | 없음 | 조건: 마지막 줄 `roadmap-merge: NONE` 은 둔다. 머지 실패 뒤 읽기까지 실패하는 경우의 테스트는 없다. 다시 확인 펜스에 같은 꼴의 문장이 있다(`T/test_finish_pr_merge.sh:703-707`) |
| 42-RC4 | 동작 | 없음 | `SD/scripts/conductor_state.py:447`. 줄 나눔 글자를 쓰는 테스트는 못 찾았다. 실행 원장을 읽는 `SD/scripts/workflow_superpowers.py:97` 도 `splitlines()` 다 |
| 42-RC6 | 글만 | 없음 | 21행의 `gh pr list` 에 `-R` 이 없는 것을 확인했다. 무는 테스트가 없다 |

## ② 수

| 부딪힘 | 수 |
|---|---|
| 없음 | 36 |
| 설계 | 12 |
| 테스트 | 11 |
| 둘 다 | 7 |
| 못 봄 | 0 |
| 합 | 66 |

**주장대로면 글이 아니라 동작을 고쳐야 하는 것: 17개(같은 일을 묶으면 14)**
- 08-RC1(생성기를 고르는 경우) · 12-RC1 · 12-RC3 · 13-RC1 · 26-RC7 · 27-RC17 · 31-RC64 · 34-RC1 · 37-RC7 · 42-RC2 · 42-RC4
- 11-RC11 = 12-RC2
- 31-RC3 = 34-RC9
- 31-RC8 = 34-RC11 의 `c_drop` 부분

**답(OQ6)에 닿는 것**
- 27-RC17 은 「글을 동작에 맞춘다」 로 풀리지 않는다. 글과 승인된 설계가 같고 동작만 다르다. 모아서 물을 몫이다.

**고치는 법에 빠진 것**
- 11-RC9: 구절의 자리(경로 앞이어야 한다)
- 31-RC8: 에픽을 좁히는 인자
- 34-RC1: `MERGED` 만 보는 자리 둘
- 37-RC8: 폴더가 없는 경우
- 41-RC1: 일곱째 자리
- 42-RC4: `workflow_superpowers.py:97`

## ③ repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "결과 대조 · 받음 줄 걸음과, 다음 걸음이 「검수 — 누가 leader」 일 때의 검수 묶음 보내기"
    line: 141
    claim: "11-RC1 — 바꾸려는 조건이 승인된 설계 §1.7 의 글자다."
    touches: []
    decides: [OQ6]
  - id: RC2
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "그 걸음의 손 일(스위트 대조 · 통합 리뷰 묶음 · 통합 리뷰어 부르기)만 머지 준비 담당자가 한다"
    line: 244
    claim: "11-RC2 — 설계는 team 형식에서도 담당자가 통합 리뷰어를 부른다고 정했다. 리더 쪽을 고르면 어긋난다. 같은 설계 141행은 리더 지시서에 검수 묶음 보내기도 두라고 해, 32행을 지우는 것도 걸린다."
    touches: []
    decides: []
  - id: RC3
    path: "docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md"
    anchor: "기계 상태에 지금 있는 「기다리는 질문」 절은 바뀌지 않는다."
    line: 345
    claim: "11-RC10 — AC6 이 옛 절을 그대로 두기로 했다. 글 맞춤은 괜찮고 옛 절을 걷는 쪽만 부딪힌다."
    touches: []
    decides: [OQ6]
  - id: RC4
    path: "docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md"
    anchor: "옮김 대조가 「받은 원문」 칸이 물음 파일의 경로이면 그 파일을 원문으로 읽고"
    line: 462
    claim: "11-RC15 · 31-RC2 · 31-RC7 · 34-RC7 · 35-RC5 — AC31(조각 c3a, 계획 4 의 몫)이 옮김 대조가 남아 있는 것을 전제한다. #506 이 그 agent 를 지우면 이 수용 기준과 247 · 381행도 고쳐야 한다."
    touches: []
    decides: []
  - id: RC5
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "로드맵 틀과 커밋된 로드맵의 문장은 1.2 의 끝 절 덕에 고치지 않는다."
    line: 137
    claim: "27-RC2 — 커밋된 로드맵의 안내 줄을 고치지 않기로 했다(283행도 같다). 손 절차 가리킴과 낱말에 대한 결정이며 끄기 변수 문장을 직접 말하지는 않는다."
    touches: []
    decides: []
  - id: RC6
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "| 품질 게이트 담당자를 세션으로 |"
    line: 530
    claim: "27-RC9 — 사용자 2026-11-24 「뒤로 넘긴다 (권장)」 로 R5 가 받는다. artifact-dashboard 로드맵 45행도 같은 일을 범위에 넣어, 한쪽으로 정하면 승인된 글 하나를 바꾼다."
    touches: []
    decides: []
  - id: RC7
    path: "docs/superpowers/specs/2026-10-17-epic-conductor-design.md"
    anchor: "이미 머지됐으면 다음 로드맵 수정 PR 본문의 `## 지휘 기록` 절에 적는다"
    line: 190
    claim: "27-RC17 — 확인을 PR 본문에 남기는 것이 승인된 설계다. 계산이 읽는 자리로 옮기면 이 문장을 바꾼다."
    touches: []
    decides: [OQ6]
  - id: RC8
    path: "docs/superpowers/specs/2026-12-19-session-notice-delivery-design.md"
    anchor: "상태가 없는 턴 끝 알림 · 「끝났다」 알림은 받음이 아니다."
    line: 97
    claim: "31-RC88 — 고치려는 세 줄(받음 · 보고 · 받는 쪽)이 승인된 글(97 · 100 · 101행)과 거의 같다."
    touches: []
    decides: []
  - id: RC9
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "안 한다: 새 기능 · 현황 · 감시 mod"
    line: 138
    claim: "34-RC15 · 35-RC1 · 36-RC12 · 37-RC1 — 승인된 R5 범위가 새 기능을 하지 않는다고 적는다. 동작 수리를 R5 에 올리려면 재분해와 사용자 승인으로 범위를 바꾼다."
    touches: []
    decides: []
  - id: RC10
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "맞추기 끝까지의 맥락 토큰과 읽은 절차 글 바이트 재기(AC35) · 장악을 걸어 보기로 확인하기(AC36)"
    line: 538
    claim: "36-RC14 — 설계는 AC18 · AC20 · AC35 · AC36 을 재서 지휘 기록에 적기로 하고 받는 곳을 E2 로 적었다. R5 로 옮기거나 재지 않기로 하면 이 행과 수용 기준을 바꾼다."
    touches: []
    decides: []
  - id: RC11
    path: "docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md"
    anchor: "막으려면 새 멈춤 조건이 든다. 담당자의 ff 맞추기가 메운다"
    line: 337
    claim: "37-RC3 — 낡은 로컬 브랜치 문제를 알고 R5 로 미뤘다. 지금 확인을 더하면 미룬 멈춤 조건을 넣는 일이다."
    touches: []
    decides: []
  - id: RC12
    path: "docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md"
    anchor: "그 자리에 레포가 없으면 받아 올지 한 번 묻고, 승낙하면 받아 온 뒤 띄운다(C4)."
    line: 111
    claim: "37-RC8 — 묻는 조건은 「그 자리에 레포가 없음」 이다. 「not a git repository」 로만 좁히면 폴더가 아예 없는 경우를 묻지 않고 멈출 수 있다."
    touches: []
    decides: []
unanswered: "열린 PR(#503 · #506 · #507 · #508 · #497)이 실제로 무엇을 바꾸는지와, 그 서버에 폴더가 없을 때 hc exec 이 내는 글은 이 트리로 답하지 못한다."
```

## ④ 못 본 것

- 표에 `못 봄` 은 없다. 일부만 본 항목은 셋이다.
  - 34-RC11: `c_drop` 밖의 다섯(squash 조상 판정 · 「승인됐」 · 「짧게 읽음」 · 계획 agent 중복 락 · `__dict__` 우회)
  - 31-RC64: 셋째부터 다섯째까지(고치는 법이 앞의 둘만 다룬다)
  - 27-RC1: F5 설계문서를 열지 않았다
- 11-RC15 · 27-RC3 · 27-RC4 · 31-RC2 · 31-RC7 · 34-RC7 · 35-RC5 는 PR 이 머지되면 풀린다는 항목이다. 그 PR 의 diff 는 보지 못했다.
- 부딪힘은 테스트의 글을 읽고 판단했다. 고친 뒤 표에 적은 테스트를 돌려 확인해야 한다.
~~~~

### 조사 52 — repo-researcher · R4 · 묶음 8
~~~~
# fixes-3.md 39개 — 「고치는 법」 이 부딪히는 곳

작업 트리: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup`. 아래 경로는 모두 이 뿌리 기준이다.
- `spd` = `plugins/spec-distill`, `specs` = `docs/superpowers/specs`, `D1208` = `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md`
- 읽기만 했고 테스트는 하나도 돌리지 않았다. 「붉어진다」 는 단언 글자를 읽고 낸 추론이다.

## ① 표

| 항목 | 바꾸는 것 | 부딪힘 | 근거 |
|---|---|---|---|
| 02-RC1 | 글만 | 없음 | 루트 README 표를 무는 단언을 못 찾았다. `shared/entry/check_invocation_surface.py:77` 은 README 를 옛 이름 스캔 대상으로만 본다 |
| 02-RC2 | 글만 | 없음 | 두 주소 글자를 plugins · shared · tools · specs · .claude-plugin 에서 찾아 0건 |
| 02-RC4 | 글만 | 없음 | `specs/2026-12-09-drop-version-floors-design.md:194` AC9 는 README 의 다른 문장(「알림 없이 건너뛴다」)만 정한다 |
| 02-RC7 | 글만 | 없음 | **고치는 법을 고쳐야 한다.** `docs/plugin-authoring.md:27` 은 이미 spec-review · reviewing-brief · intent-sync 셋을 적는다. 글자대로 바꾸면 reviewing-brief 가 두 번 나온다. intent-sync 를 빼는 것이 맞다. `plugins/quality-gates/tests/test_governance_no_capability_caps.sh:134-140,178,181-185` 가 무는 글자는 남긴다 |
| 02-RC8 | 글(번호 체계) | 둘 다 | 설계 `specs/2026-10-08-plain-language-output-design.md:330` 이 「Principles Instantiated」 절과 형식을 유지하라고 한다. 번호를 무는 테스트는 표 아래 「번호를 무는 테스트」 |
| 02-RC10 | 글만 | 없음 | `test_governance_no_capability_caps.sh:190-191` 이 무는 SemVer 줄은 남긴다. project-init 의 틀 `templates/shared/commit-conventions.md` 는 다른 레포용이라 함께 한국어로 바꾸지 않는다 |
| 02-RC13 | 글만 | 없음 | `test_branch_strategy_rebase_clause.sh` 는 branch-strategy.md 만 본다. 단 같은 조사의 다른 고치는 법(`docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.state.md:1088-1096`)은 linear history 줄을 **남기고** 조건을 단다. 둘 중 하나를 골라야 한다 |
| 02-RC15 | 글만 | 없음 | PR 본문 틀을 무는 단언을 못 찾았다 |
| 03-RC1 | 동작 | 테스트 | `plugins/project-init/tests/test_post_tool_use.py:391,459,525,574,583,729` · `test_post_tool_use_branch.sh:66` 이 옛 권고 이름을 문다. :391 은 셸 따옴표 보호를 재므로 지우지 말고, 새 이름이 규칙에 맞는 예로 옮긴다. `hooks/post-tool-use.py:502` `_judge` 는 모델 몫이 None 이면 일찍 돌아가 다른 알림까지 빠지므로 글을 비우지 말고 바꾼다 |
| 03-RC3 | 글만(README 안) / 동작(HEAD 안) | 없음 | README 에 한계를 적는 안 기준이다. SKILL 보고 글(:304)까지 고치면 `test_command_contract.py:206-241` 의 줄 수 · 묶음 수 · 「그 둘이 이 hook이 검사하는 전부입니다」 를 지켜야 한다. 틀 셋의 `agents-md-section.md` 도 같은 말을 한다. HEAD 안을 고르면 `test_post_tool_use.py` 의 커밋 케이스에 닿는다 |
| 03-RC4 | 동작(질문) | 둘 다 | 테스트 `plugins/project-init/tests/test_command_contract.py:455-457` 이 `release/v*` 줄을 요구한다. 로드맵 재고표 `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/a5-qg.md:59` 는 「줄임 · 동작은 남김」 이다(승인된 설계가 아니라 재고표다). SKILL.md:134 「(release 브랜치 질문 포함)」 도 함께 고친다 |
| 06-RC10 | 글만 | 없음 | 목록 글자를 재는 테스트가 없다. `spd/skills/spec-review/SKILL.md:327` · `spd/skills/reviewing-brief/SKILL.md:355` 둘 다 고친다 |
| 06-RC18 | 동작(CLI 걷기) | 둘 다 | D1208:286 이 `seed_review_log.py` 를 「둔다」 고 하고, :538 이 전용 갈래를 #487 로 미뤘다. 테스트: `test_seed_review_log.sh` · `test_r2_bypass_residue.py:129,199,366-392` · `test_seed_grammar_crosscheck.py:309-310,388-389` · `test_seed_provenance.sh`. 이름을 바꾸면 import 하는 스크립트 일곱과 `test_begin_round_snapshot.sh:236` 도 고친다 |
| 08-RC2 | 글만 | 없음 | 자리는 `spd/README.md:194` 「지휘 절차는 아직 옛 형식(묶음 파일)을 쓰고 …」. spd 의 tests · references · skills 에서 「지휘 절차는」 을 찾아 0건. :185 · :203 의 「옛 형식」 문장은 다른 말이라 그대로 둔다 |
| 08-RC3 | 글(출처 셋 + 번호 체계) | 둘 다 | 출처 셋(82 · 154 · 161행)만 떼면 부딪힘이 없다(인용 글자를 테스트에서 찾아 0건). 번호를 걷으면 02-RC8 과 같은 설계 · 테스트에 걸린다. `references/compression.md:70` 「철학 P23」 이 빠져 있다 |
| 08-RC7 | 글(표) | 테스트 | `shared/tests/test_check_deps.sh:30,39` 가 행 이름을 등호로 대조한다. 고치는 법이 든 이 자리 말고 `test_python_floor.sh:687` · `test_superpowers_presence.sh:91-134` · `test_stage_prose_trim.sh:166-168` 도 표를 읽는다. 설계 `specs/2026-12-09-drop-version-floors-design.md:95` 는 칸을 「이름 · 없을 때」 둘로 정했고 행 더하기는 막지 않는다 |
| 09-RC1 | 글만 | 없음 | `test_conducting_interview_stage.sh:463-495` 는 `(@S<n>)` 를 붙여도 통과할 꼴이다. `finishing.md:139` · `test_check_brief.sh:1487` 의 꼴과 맞아진다 |
| 09-RC2 | 글만 | 둘 다 | D1208:122 가 워크트리 질문을 「그대로 두는 절」 로 정했다. 테스트: `test_request_framing_entry.sh:73,77,91,132,133` · `test_intent_sync_wrap.sh:21-24,67-68` · `test_context_worktree_entry.sh:152,176,190`(이름 바꾸기 줄 · 「audit §5 에 «워크트리 없음 …»」 · 멈춤 문장). audit §5 글자는 `worktree-entry.md:34-39` 의 판정 펜스가 찾는 기록의 출처라 함께 본다 |
| 09-RC4 | 글만 | 없음 | 「머리글에 건너뜀을 더한다」 안 기준이다. `test_saturation_reference.sh:109` 의 「마지막 포화 판정이 «포화»」 는 남긴다. 「한 곳만 두고 가리킨다」 안은 같은 파일 :109,157-159,196 이 붉어진다 |
| 09-RC9 | 글만 | 둘 다 | `specs/2026-10-15-distill-distortion-devices-design.md:259` AC2 가 세 물음에 「빼면 표에 남긴다」 를 요구한다. `test_distortion_devices.sh:17-20` 이 그 글자를 3회 이상 요구한다 |
| 09-RC13 | 글(dispatch 문구 포함) | 둘 다 | D1208:482 AC12(옛 seed 는 지금과 같게 돈다) · :255(기록일 때도 칸 이름은 그대로) · :538. 테스트: `test_conducting_interview_stage.sh:1287-1296` 이 mapper 펜스에 `<seed>` · `<reverify>` 를 요구한다. 칸 이름과 seed 갈래를 남기고 순서 · 설명만 바꾸면 피할 수 있다. 「framing」 이름은 :576 탐색 경계 문장이 같은 테스트 :1243-1248 에 물려 있다 |
| 09-RC22 | 동작(스크립트로 모음) | 둘 다 | D1208:122 「그대로 두는 절」. `specs/2026-12-15-branch-safe-handoff-design.md:186` 도 intent-sync 절의 접두 펜스 · 로컬 커밋 메모를 「그대로 따른다」 고 한다(사본을 두라는 말로까지 읽을지는 정할 일). 테스트: `test_context_worktree_entry.sh:113-137` 이 두 skill 에서 펜스를 뽑아 돌리고, `test_request_framing_entry.sh:75,84,95,101-129` 는 base 펜스를 돌린다 |
| 09-RC24 | 글만 | 둘 다 | `specs/2026-11-15-front-stage-exit-design.md:185` AC9 는 skill 글 셋이 건너뜀 규칙을 적게 한다. `test_saturation_reference.sh:187-206` 이 SKILL · finishing 문장, 「**건너뜀.**」 한 번, 가리키는 줄 넷을 센다. (가)는 이미 「SKILL 이 정본, 네 곳이 가리킴」 구조다. 걸리지 않는 (다) · (라) · (마)부터가 안전하다. skill-size 로드맵 E3 이 같은 파일을 나눈다 |
| 10-RC1 | 글만 | 없음 | 그 행을 무는 테스트를 못 찾았다. `test_check_verbatim_coverage.sh:852` 의 출력은 이미 `record_source.py place` 를 말한다 |
| 10-RC2 | 동작 | 둘 다 | 두 안 모두 걸린다. `specs/2026-09-10-spec-review-hook-removal-design.md:213-218` 이 실패를 끔으로 정했고 :477 은 「작게는」 안(실패해도 진행)을 이름으로 기각했다. `specs/2026-10-09-skill-only-surface-design.md:269` AC3 은 펜스 유지다. 다만 기각 이유(끈 스위치를 무시할 수 있다)는 지금 `review_entry.py` 가 끄기 판정을 하지 않아 사라졌다. 테스트: `test_review_entry.py` · `test_reviewing_spec_entry_fence.sh:56-` · `test_review_hook_removed.py:127,333,413`. 빠진 자리: `spd/README.md:154` 「끔으로 친다(fail-closed)」 |
| 10-RC6 | 글 + 동작 | 둘 다 | skill-size 로드맵 E4(`roadmap.md:45-46`)가 이 일을 맡고 다른 로드맵 에픽 셋의 머지 전에는 시작하지 않는다. SKILL 에서 펜스를 뽑아 돌리는 테스트가 있다(예: `test_distortion_devices.sh:128`). 전수는 못 봄 |
| 13-RC2 | 글만(docstring) | 없음 | `spd/tests/*.sh` 에서 「알려진 한계」 · 「아무도 읽지 않는다」 를 찾았고 이 docstring 을 무는 것은 없다 |
| 13-RC3 | 동작(거절 글) | 테스트 | `test_spec_review_bundle.sh:74` · `test_team_review_entry.sh:56` 이 「epic-bundle · context-brief 가 아니다(…)」 를 문다 |
| 13-RC6 | 동작(CLI 걷기) | 둘 다 | 06-RC18 과 같은 일이다. 걷을 함수 넷은 scripts 안에서 `seed_review_log.py` 자신만 부른다(다른 파일 0건). 목록에 `one_line` 이 빠졌다. `interview-seed-audit-template.md:33,69` 가 `one-line` · `append-verbatim` 을 이름으로 댄다 |
| 14-RC7 | 동작 | 둘 다 | D1208:482 AC12 · :538(「새 꼴이 실제로 돈 뒤에 본다」 → #487). `team_write.py:41` 이 `seed_review_log.AUDIT_HEADINGS` 를 쓴다 |
| 16-RC1 | 글만 | 없음 | `docs/removed-tests.md` 를 읽는 테스트가 없다(`specs/2026-11-30-legacy-names-law1-word-design.md:261` 도 그렇게 적는다) |
| 16-RC2 | 글만 | 없음 | 위와 같다 |
| 19-RC1 | 테스트를 넓힘 | 없음 | `grammar_vs_markdown_it_check.py:352,366-367`. 막는 설계는 못 찾았다. 넓히면 새 문서가 문법 대조에서 실패할 수 있는데 돌려 보지 못했다. 같은 파일 읽기 도우미(:352)를 seed 쪽(:446)도 쓰므로 폴더를 넓히면 seed 대조에도 닿는지 본다 |
| 19-RC2 | 동작 + 테스트를 지움 | 둘 다 | `specs/2026-08-23-request-framing-design.md:519` 가 `--ledger-key` · `suppression` 을 정했다(그 소비자는 이미 없다). D1208:538 이 남은 갈래 걷기를 #487 로 미뤘다. 테스트: `test_brief_review_state.py:171-250,319-378` · `test_brief_review_short.sh:19` |
| 20-RC5 | 글 + 테스트를 고침 | 둘 다 | `specs/2026-11-16-raw-source-canon-design.md:205` 가 이 보호 줄을 글자로 인용하고 약하게 하지 않는다고 한다(번호만 뜻으로 바꾸는 것이 약화인지는 정할 일). 고치는 법에 빠진 테스트: `test_raw_source_profiles.sh:76` · `test_overdesign_rubric.sh:330`. 프로필은 brief.md · design-doc.md 둘 |
| 21-RC1 | 테스트를 고침(강화) | 없음 | `test_request_framing_entry.sh:43-45`. 옛 이름 부재는 `test_stale_terms.sh:290` 이 실제로 잰다. 그 목록은 개수 39 로 잠겨 있으니(:299) 항목은 건드리지 않는다 |
| 21-RC15 | 동작 + 테스트를 지움 | 둘 다 | 06-RC18 과 같은 근거. `seed_provenance.py` 도 D1208:286 의 「둔다」 목록에 있고, `marks` 는 `test_seed_grammar_crosscheck.py` 의 교차 대조가 쓴다 |
| 21-RC16 | 테스트를 지움 | 둘 다 | D1208:286 이 기록 템플릿 · `compression.md` 를 「둔다」 고 하고 :482 AC12 는 옛 seed 동작 단언을 고치지 말라고 한다. 대상: `test_request_framing_entry.sh:63-67,73,91,132-133` · `test_request_framing_open.sh:47-49,54` |
| 21-RC24 | 테스트를 느슨하게 함 | 둘 다 | `specs/2026-12-15-spec-review-roadmap-approval-line-design.md:66` 이 「문단 전문 핀 · 순서」 를 테스트할 자리로 정했고, `specs/2026-12-10-drop-writing-guideline-design.md:180` 은 넘김 지시의 문장이 빠지거나 더해지면 잡게 한다. 테스트 주석(:281-284)은 핀을 빼면 뒤집는 문장이 끼어도 통과한다고 적는다. 핀을 남기고 :243-280 조각을 빼는 쪽은 이 설계들과 덜 부딪힌다. 어느 쪽이든 OQ8 의 표 승인이 든다 |

**번호를 무는 테스트**(02-RC8 · 08-RC3 · 20-RC5 에 함께 닿는다)
- spec-distill: `test_brief_review_meta.sh:18`, `test_readme_sync.sh:132,175`, `test_rereview_cap_consistency.sh`(AP16), `test_distortion_devices.sh:64`, `test_raw_source_profiles.sh:76`, `test_overdesign_rubric.sh:330`, `test_decompose_surface.sh:225`, `test_end_gates.sh:104`, `test_request_framing_entry.sh:154`, `test_review_handoff_order.sh:357`, `test_stage_prose_trim.sh:86`
- quality-gates: `test_governance_no_capability_caps.sh:144`, `test_security_reviewer_persona.sh:140`, `test_code_recritic_frontmatter.sh:83`, `test_v_requirements.sh:80,82`
- project-init: `test_command_contract.py:337,470`

## ② 센 수

| 부딪힘 | 개수 | 항목 |
|---|---|---|
| 없음 | 18 | 02-RC1 · 2 · 4 · 7 · 10 · 13 · 15, 03-RC3, 06-RC10, 08-RC2, 09-RC1 · 4, 10-RC1, 13-RC2, 16-RC1 · 2, 19-RC1, 21-RC1 |
| 테스트 | 3 | 03-RC1, 08-RC7, 13-RC3 |
| 설계 | 0 | |
| 둘 다 | 18 | 02-RC8, 03-RC4, 06-RC18, 08-RC3, 09-RC2 · 9 · 13 · 22 · 24, 10-RC2 · 6, 13-RC6, 14-RC7, 19-RC2, 20-RC5, 21-RC15 · 16 · 24 |
| 못 봄 | 0 | |

「없음」 가운데 03-RC3 · 09-RC4 는 고치는 법에 안이 둘이고, 표에 적은 안을 고를 때만 「없음」 이다.

**주장대로면 글이 아니라 동작을 고쳐야 하는 것: 4개**
- 03-RC1 — 훅이 모델에게 틀린 이름 바꾸기 명령을 준다
- 03-RC4 — 답이 쓰이지 않는 질문을 한다
- 10-RC2 — 알림 스크립트가 깨지면 리뷰 전체가 멈춘다. 승인된 설계가 정한 동작이라 OQ6 에 따라 모아서 물을 항목이다
- 13-RC3 — 스크립트의 거절 글이 실제 조건과 다르다

03-RC3 은 HEAD 안을 고를 때만 여기에 든다.

**묶어서 볼 것**
- 06-RC18 · 13-RC6 · 21-RC15 는 같은 일이다. 14-RC7 · 19-RC2 · 21-RC16 과 09-RC13 의 끝 절반까지 모두 D1208:538 이 #487 로 미룬 것이고, 조건은 「새 꼴이 실제로 돈 뒤에 본다」 이다.
- 02-RC8 · 08-RC3 · 20-RC5 는 번호 체계를 남길지 걷을지 하나로 정해진다.

## ③ repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-10-08-plain-language-output-design.md"
    anchor: "「Principles Instantiated」 절과 그 형식은 유지한다(`CLAUDE.md` 필수 절)."
    line: 330
    claim: "02-RC8 · 08-RC3 — 플러그인 README 의 Principles Instantiated 절과 형식을 유지하기로 했다. 번호를 걷는 안과 부딪힌다."
    touches: []
    decides: []
  - id: RC2
    path: "docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/a5-qg.md"
    anchor: "\"release 브랜치 포맷?\" `release/v*` · 커스텀 포맷 | 3 | 줄임 | 동작은 남김"
    line: 59
    claim: "03-RC4 — 로드맵 재고표는 이 질문의 글을 줄이되 동작은 남긴다고 처분했다. 질문을 빼는 안과 부딪힌다."
    touches: []
    decides: []
  - id: RC3
    path: "docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md"
    anchor: "**둔다** — 받는 쪽 · brief 리뷰 · 로드맵이 함께 쓰는 것: `seed_review_log.py` · `raw_source.py` · `seed_provenance.py`"
    line: 286
    claim: "06-RC18 · 13-RC6 · 21-RC15 · 21-RC16 — 두 스크립트와 기록 템플릿 · compression.md 를 두기로 했다. CLI · 템플릿을 걷는 안과 부딪힌다."
    touches: []
    decides: []
  - id: RC4
    path: "docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md"
    anchor: "받는 쪽의 seed 읽기 걷기 — seed 입력 규약 · 문장 분류기 · seed 문법 · 옛 이름 읽기 · 기록 템플릿과 그 테스트, 둔 스크립트 안의 의도 맞추기 전용 갈래(AC17)"
    line: 538
    claim: "06-RC18 · 13-RC6 · 14-RC7 · 19-RC2 · 21-RC15 · 21-RC16 · 09-RC13 — 이 걷기는 「새 꼴이 실제로 돈 뒤에 본다」 는 이유로 이슈 487 로 미뤄졌다."
    touches: []
    decides: []
  - id: RC5
    path: "docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md"
    anchor: "**AC12** `type: intent-seed`(옛 이름 포함)로 부른 컨텍스트 쌓기는 지금과 같게 돈다"
    line: 482
    claim: "09-RC13 · 14-RC7 · 21-RC16 — 옛 seed 진입은 지금과 같게 돌고, 옛 seed 경로의 동작 단언은 고치지 않은 채 통과해야 한다."
    touches: []
    decides: []
  - id: RC6
    path: "docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md"
    anchor: "그대로 두는 절: 사전 검사 줄 · 진입 단계(감시줄 판독 · 의존 확인 · `@경로` 풀기 · 가벼운 일 판정) · 워크트리 질문."
    line: 122
    claim: "09-RC2 · 09-RC22 — 의도 맞추기의 워크트리 절을 그대로 두기로 했다. 고쳐 쓰거나 펜스를 스크립트로 옮기는 안과 부딪힌다."
    touches: []
    decides: []
  - id: RC7
    path: "docs/superpowers/specs/2026-10-15-distill-distortion-devices-design.md"
    anchor: "AC2 `compression.md` 의 세 물음에 「빼면 표에 남긴다」가 있고"
    line: 259
    claim: "09-RC9 — 수용 기준이 그 글자를 요구한다. 빼거나 자리를 바꾸는 안과 부딪힌다."
    touches: []
    decides: []
  - id: RC8
    path: "docs/superpowers/specs/2026-11-15-front-stage-exit-design.md"
    anchor: "AC9 — skill 글 셋(인터뷰 본문 · 포화 판정 reference · 결과물 리뷰)이 건너뜀 규칙을 적고"
    line: 185
    claim: "09-RC24 — 건너뜀 규칙은 세 글이 각각 적기로 했다. 한 자리만 정본으로 두고 나머지를 한 줄로 줄이는 안의 (가)와 부딪힌다."
    touches: []
    decides: []
  - id: RC9
    path: "docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md"
    anchor: "**진입 검사 실패는 끔으로 친다(fail-closed).**"
    line: 213
    claim: "10-RC2 — 스크립트 실패 때 리뷰를 멈추는 것은 승인된 동작이다. 적힌 이유는 끈 스위치를 무시할 수 있다는 것이다."
    touches: []
    decides: []
  - id: RC10
    path: "docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md"
    anchor: "진입 검사 실패 시 리뷰 진행(fail-open)"
    line: 477
    claim: "10-RC2 — 고치는 법의 「작게는 실패해도 진행」 안은 이 설계가 이름으로 기각한 안이다."
    touches: []
    decides: []
  - id: RC11
    path: "docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md"
    anchor: "둘에 겹치는 설명 합치기"
    line: 45
    claim: "10-RC6 — 로드맵 E4 가 이 일을 맡고, 46행은 다른 로드맵의 E9 · E10 과 single-spec-conductor E1 머지 전에는 시작하지 않는다고 한다."
    touches: []
    decides: []
  - id: RC12
    path: "docs/superpowers/specs/2026-08-23-request-framing-design.md"
    anchor: "**degrade 원장 writer 를 framing 이 재사용한다.** `--ledger-key` 인자"
    line: 519
    claim: "19-RC2 — `--ledger-key` · `framing_degradations` · `suppression` 은 이 설계가 더한 것이다."
    touches: []
    decides: []
  - id: RC13
    path: "docs/superpowers/specs/2026-11-16-raw-source-canon-design.md"
    anchor: "판정 규칙과 보호 줄(「Law 1·2·3 과 kill switch 는 어떤 모드에서도 안 자른다」)은 약하게 하지 않는다"
    line: 205
    claim: "20-RC5 — 두 프로필의 이 줄은 약하게 하지 않기로 했다. 번호를 뜻으로 바꾸는 것이 약화인지는 이 문장만으로 정해지지 않는다."
    touches: []
    decides: []
  - id: RC14
    path: "docs/superpowers/specs/2026-12-15-spec-review-roadmap-approval-line-design.md"
    anchor: "`plugins/spec-distill/tests/test_review_handoff_order.sh`(문단 전문 핀 · 순서)"
    line: 66
    claim: "21-RC24 — 로드맵 에픽 문단의 전문 핀과 순서 확인을 이 테스트의 몫으로 정했다. 문단 등호 고정을 빼는 안과 부딪힌다."
    touches: []
    decides: []
  - id: RC15
    path: "docs/superpowers/specs/2026-12-10-drop-writing-guideline-design.md"
    anchor: "문장이 빠지거나 차례가 바뀌거나 더해지면 잡는다"
    line: 180
    claim: "21-RC24 — brainstorming 지시 절의 문장 전수 · 차례 확인을 이 테스트에 두기로 했다. 핵심 낱말만 남기는 안과 부딪힌다."
    touches: []
    decides: []
unanswered: "번호 체계를 남길지 걷을지, 10-RC2 의 설계 이유가 사라진 뒤에도 끔으로 칠지는 레포가 답하지 않는다."
```

## ④ 못 본 것
- 테스트를 돌리지 않았다. 특히 19-RC1 은 넓힌 코퍼스가 통과하는지 모른다.
- 10-RC6: 두 SKILL 에서 펜스를 뽑는 테스트의 전수 목록.
- 09-RC24: (다) · (라) · (마)의 글자를 무는 테스트는 항목별로 찾지 않았다.
- 21-RC24: 모델 등급 다섯 문장을 세 테스트가 나눠 무는 것을 따로 정한 설계가 있는지(`specs/2026-12-06-model-routing-design.md` 는 검색에 걸린 줄만 봤다).
- 16-RC1 · 16-RC2: 정정할 줄마다의 사실은 다시 확인하지 않았다.
- 열린 PR #495 · #506 · #507 · #508 의 diff. 08-RC2 · 08-RC7 · 02-RC7 · 21-RC24 와 같은 파일을 만진다고 fixes-3.md 가 적는다.
- 설치본이 바뀌는 항목(훅 · skill · 스크립트 · reference)은 그 플러그인의 판 올림이 따른다. 10-RC2 를 `shared/entry/entry_preflight.py` 로 옮기면 그 파일을 링크로 싣는 플러그인 셋이 모두 해당한다.
~~~~

### 조사 53 — repo-researcher · R4 · 묶음 8
~~~~
fixes-4.md 40개를 모두 봤다. 부딪힘은 없음 21 · 테스트 4 · 설계 2 · 둘 다 13이고, 못 봄은 없다.

- 테스트는 돌리지 않았다(도구가 읽기뿐). 모든 판정은 글자 대조다.
- 뿌리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이다. 아래 경로는 이 기준 상대경로다.
- 줄임: SD = `plugins/spec-distill`, T = `SD/tests`, QG = `plugins/quality-gates`, SP = `docs/superpowers/specs`.

## 먼저 볼 것

- **26-RC5 는 docstring 만 고치면 안 된다.** 승인된 설계 `SP/2026-12-09-issue-268-close-design.md:55-59` 가 「선례와 같은 규칙을 따른다」 로 정했다. 두 구현이 다른 것은 코드가 설계를 덜 따른 것이라, 「같다」 를 지우면 설계와 어긋난다(OQ6).
- **31-RC68 은 방향이 이미 정해졌다.** #470 본문에 사용자 결정 2026-12-16 「판은 머지 직전에 고른다」 가 있어, 남은 것은 결정이 아니라 구현이다.
- **31-RC72 는 `2>/dev/null` 을 떼는 것만으로 안 끝난다.** 「git 저장소가 아니다」 라는 틀린 결론 줄이 그대로 나오고, 그 줄이 다음 단계를 부르는 근거다(`finishing.md:580`).
- **같은 일이 두 번 적혔다.** 25-RC1 = 28-RC2, 31-RC6 = 34-RC10. 31-RC76 은 22-RC1 을, 31-RC79 는 26-RC16 · 31-RC80 을 품는다. 25-RC22 는 28-RC4 와 겹친다.
- **34-RC6 과 31-RC17 이 어긋난다.** #266 의 9 를 한쪽은 「대체로 풀렸다」, 한쪽은 「그대로」 라 한다. 지금 프로필 `:119` 와 `:123` 의 어긋남은 글에 남아 있다.
- **#506 과 같은 파일이라 순서를 정해야 한다.** 21-RC25(테스트 두 파일), 25-RC22 · 28-RC4(`docs/plugin-authoring.md`).

## ① 표

| 항목 | 바꾸는 것 | 부딪힘 | 근거 |
|---|---|---|---|
| 21-RC25 | 테스트를 지움/느슨하게 | 둘 다 | 파일 스스로 `# Ruling: 옛 문장 그대로` 로 긴 단언을 남겼다(`T/test_qg_review_reference.sh:32-37,153-157,193-217`). `SP/2026-11-26-test-prune-design.md:464` 「조건 · 대상 절을 잃는 단언은 옛 글자로 둔다」. README 단언(:546-555, :756-759)과 `:562` 는 #506 승인 표에 없다. 지우려면 표 승인과 `docs/removed-tests.md` 기록이 든다 |
| 22-RC1 | 동작 + 테스트를 지움 | 둘 다 | `SP/2026-12-08-intent-sync-rethink-design.md:286,508-511` 이 `seed_review_log.py` 를 그대로 둔다고 했다. AC12(`:482`)는 옛 seed 단언을 유지한다. 후속은 #487. 빠진 짝: `SD/templates/interview-seed-audit-template.md:33,69` · `SD/references/compression.md:65` · `finishing.md:110,112` · `T/test_team_write.sh` · `T/test_r2_bypass_residue.py` |
| 22-RC9 | 글만 | 없음 | 다섯 자리 모두 주석이나 실패 메시지다. 빠진 짝: `T/test_reviewing_brief_skill.sh:299` 도 같은 인용이다 |
| 23-RC4 | 글만 | 없음 | 문구를 무는 테스트를 못 찾았다. 단 `check_wiring.py:92,121` 은 면제 사유 문자열 안이라 `C6(n)` 번호와 본문 40자를 남긴다(`shared/tests/test_adjudication_wiring.sh:151-155`). `runner_common.sh` 는 사본 둘(QG · SD 의 `scripts/`)도 같이, `shared/` 를 고치면 싣는 플러그인 판도 올린다 |
| 23-RC5 | 글만 | 없음 | 테스트는 C6 번호와 분량만 본다. `:29,537` 은 과거 이야기라 둔다. `tools/plain-language/test_measure_output.py:225` 의 옛 이름은 입력값이라 건드리지 않는다 |
| 25-RC1 | 글만(리뷰어 지시) | 둘 다 | `SP/2026-11-16-raw-source-canon-design.md:205` 보호 줄을 「약하게 하지 않는다」. 테스트 셋: `T/test_raw_source_profiles.sh:76` · `T/test_overdesign_rubric.sh:330` · `T/test_distortion_devices.sh:64` |
| 25-RC3 | 글만 | 없음 | 문장을 무는 테스트도, 이 문장을 정한 설계도 못 찾았다. `T/test_brief_review_ng3.sh:26,37` 의 옛 문구는 글자가 다르다 |
| 25-RC18 | 글만 | 테스트 | `T/test_stage_prose_trim.sh:105-123` 이 「R2 의 landscape 확인으로 갈음하지 않는다」 문장 전체와 자리를 보안 갈래로 문다. `T/test_conducting_interview_stage.sh:646,793,891` 도 R3 이름에 기댄다. 빠진 짝: `SD/agents/steelman-builder.md:43,139` |
| 25-RC22 | 글만 | 없음 | Laws 문구를 무는 테스트를 못 찾았다. 33행의 `` `agents/`, `references/`, `scripts/`, `skills/`를 shipping `` 은 `QG/tests/test_governance_no_capability_caps.sh:159` 가 무니 남긴다 |
| 25-RC23 | 테스트를 지움/느슨하게 | 둘 다 | `SP/2026-11-20-front-stage-restructure-design.md:221,371` AC30 「철학 번호는 남는다 … 양의 짝이 있다」. `SP/2026-11-24-test-criteria-rules-design.md:231` 은 이 테스트를 다시 가르려면 사용자에게 묻는다고 했다. 테스트는 `T/test_stage_prose_trim.sh:85-86` |
| 26-RC5 | 글만(docstring) · 테스트 추가 | 없음 | 두 선택지 모두 깨는 테스트를 못 찾았다. 동작을 맞추는 쪽이 설계와 맞다(위 「먼저 볼 것」). 빠진 짝: `QG/tests/test_gh_repo.sh:3` 「SSH 별칭 풀기 · 호스트 글자 검사는 이 스크립트만 한다」 도 이제 틀렸다 |
| 26-RC16 | 글만 + 테스트 | 둘 다 | `SP/2026-12-08-…:122` 워크트리 절은 「그대로 두는 절」. `T/test_request_framing_entry.sh:73-91,131-133` · `T/test_context_worktree_entry.sh:152,176,190` 이 옛 이름을 문다. `:132` 의 5,000토큰 제약도 다시 재야 한다 |
| 28-RC1 | 글만(넓음) | 둘 다 | 위 AC30. 번호를 무는 테스트가 여럿이다: `T/test_readme_sync.sh:40-44,132,172-178` · `T/test_stage_prose_trim.sh:86` · `QG/tests/test_v_requirements.sh:80-82,152` · `plugins/project-init/tests/test_command_contract.py:337,470,497` · `T/test_proceed_gate_adopters.sh:177-207` · `T/test_end_gates.sh:104` · `T/test_decompose_surface.sh:225` · `QG/tests/test_governance_no_capability_caps.sh:144` |
| 28-RC2 | 글만(리뷰어 지시) | 둘 다 | 25-RC1 과 같은 일 |
| 28-RC4 | 글만(규칙) | 둘 다 | 11행을 지우는 갈래만 부딪힌다. `SP/2026-12-05-remove-plugin-audit-design.md:116` 이 `## Principles Instantiated` 단언을 「레포 규칙 이름이라 그대로 둔다」 고 했고 `QG/tests/test_plain_readme.sh:15` 가 문다. 25 · 33 · 34행만 고치면 없음 |
| 28-RC18 | 파일을 지움 | 없음 | 지울 아홉의 이름은 docs · plugins · shared · tools 에서 이 정비의 상태 파일 한 줄에만 있다. `SP/2026-11-30-qg-remove-intent-critic-design.md:72` 도 「지워도 된다」. `2026-12-05-remove-plugin-audit` 의 「고치지 않는다」 는 그 PR 의 범위다 |
| 29-RC6 | 동작 | 둘 다 | `SP/2026-09-10-spec-review-hook-removal-design.md:223-242,337-340`(AC5 — 은퇴 스위치 일곱의 알림). 적힌 넷 말고 `shared/tests/test_switch_tables.sh:100-137`(행 기대값) · `:298-361`(은퇴 행 이름이 코드에 남으면 실패) · `:365-378` 도 깨진다. `switches.md` 에 옮기면 `T/test_review_hook_removed.py:125-130` 의 면제 파일에도 더해야 한다 |
| 29-RC17 | 글만 | 없음 | 루트 README 표를 무는 테스트가 없다. `shared/tests/test_invocation_surface.sh` 는 옛 이름만 막는다 |
| 31-RC6 | 동작 | 둘 다 | `SP/2026-11-21-suite-time-cut-design.md:108`(값이 없으면 「지금과 글자까지 같은 동작」) · `:305` · `:334`(AC24). `tools/suite/test_suite_only_failed.py:137,203` 은 목록 모드 0개를 정상으로 문다. 출력에 수를 더하면 `test_suite_timing.py` · `test_suite_leftovers.py` 의 빈 출력 단언도 깨진다. 0 실패는 전체 모드에만 건다 |
| 31-RC17 | 글만 | 테스트 | `shared/tests/test_docreview_profiles.sh:108-109` 가 119행 줄 전체를 「승인된 글자」 로 문다. 한 마디를 123행(처분 안내)에 넣으면 무는 테스트를 못 찾았다. 설계는 이 일을 #266 에 넘겼다(`SP/2026-10-23-rules-docs-cleanup-design.md:671`) |
| 31-RC29 | 이슈 글만 | 없음 | 단 #400 은 「정해진 것은 없다」 는 방향 물음이고 격리 세션의 펜스 거부는 안 적혀 있다. 합칠 때 증상을 옮겨 적어야 한다 |
| 31-RC35 | 정하기 | 없음 | `SP/2026-11-14-team-file-contract-design.md:56,705` 이 #277 에 넘겼다. qg 재검토 E5 의 `REVIEW.md` 언급(`E5.md:96-97,140`)은 `/code-review` 조사 글이고 이 일을 받은 줄이 아니다 |
| 31-RC48 | 동작 | 없음 | #377 이 C 에서는 통과한다고 적었다. 자기 로케일을 정하는 테스트는 제 값을 따로 준다 |
| 31-RC57 | 동작 | 테스트 | `T/test_resume_candidate_names.sh:38-46` 은 나쁜 이름과 좋은 이름이 같은 seed 를 가리킬 때 `ASK` 와 좋은 후보만 기대한다. REJECT 로 멈추면 깨진다(보안 갈래). 빠진 짝: `state-file.md:60`. #442 는 설계가 필요한 일이라 적었다. 좋은 후보가 함께 있을 때를 먼저 정한다 |
| 31-RC68 | 정하기 | 없음 | 정한 방향을 구현할 때는 `shared/tests/test_changelog_integrity.sh:235-265`(`## [Unreleased]` 가 형식 위반, 맨 위 판 = plugin.json) · `CLAUDE.md` 판 올림 줄 · `docs/git-workflow/commit-conventions.md:61` 을 함께 고친다 |
| 31-RC70 | 글만 | 테스트 | `T/test_end_gates.sh:91` 이 「커밋 입력 부재」 줄이면 자리표를 채워 펜스를 다시 돈다는 글을 문다 |
| 31-RC72 | 동작 | 없음 | 관련 테스트는 마지막 줄이나 포함만 본다. 빠진 짝: `roadmap-draft/SKILL.md:184,203` · `roadmap-draft/references/pr-merge.md:27,29,131,133,210,212` · `spec-review/SKILL.md:892,904` |
| 31-RC76 | 동작 + 테스트를 지움 | 둘 다 | 설계 `:52` 가 후속으로 미뤘고 `:265` · AC12(`:482`)는 옛 seed 로 시작하는 길을 지키라 한다. 걷으면 `T/test_interview_state.py` 의 seed 케이스와 seed 테스트 여럿이 함께 간다 |
| 31-RC79 | 글만 + 펜스 | 둘 다 | 26-RC16 과 같은 설계 `:122`. `worktree-entry.md:36-45` 의 옛 audit 읽기는 옛 seed 길(AC12)이라 #487 과 함께만 걷을 수 있다 |
| 31-RC80 | 글만 | 설계 | 설계 `:122` 의 「그대로 두는 절」 안이다. 문장 자체를 무는 테스트는 못 찾았다. #488 도 이 규칙과 견줘 정하라 한다 |
| 31-RC82 | 동작 | 없음 | 지금 REJECT 문구(`T/test_interview_state.py:372,390,424,490`)는 git 이 답한 경우라 남는다. `worktree_root` 는 (루트, git 여부) 둘을 돌려주고 여러 자리가 둘로 받으니 따로 낸 함수가 안전하다. `SP/2026-12-15-branch-safe-handoff-design.md:244` 「재현되지 않은 방어는 넣지 않는다」 는 다른 일의 범위지만 결이 같다 |
| 31-RC85 | 글만(리뷰어 지시) | 없음 | 더할 글은 설계 `:247` · `record-input.md:18` 과 같은 뜻이다. 기존 문구(`T/test_raw_source_profiles.sh:55-79` · `T/test_record_input_wiring.sh:86-99` · `T/test_handover_repairs.sh:198-206`)는 지우지 말고 덧붙인다. 적힌 법은 주장 넷 중 프로필 둘만 다루고 `record-input.md:22,30` 이 빠졌다 |
| 34-RC2 | 동작 | 없음 | `SP/2026-10-25-epic-parallel-recommend-design.md:272` 가 줄 모양 때문에 후속 PR 로 미뤘고, 표준 오류로 내면 그 이유를 지킨다. `T/test_control_plane.py:302-342` 의 입력에는 설정 경고가 없다 |
| 34-RC5 | 이슈 글만 | 없음 | 레포 글자가 아니다 |
| 34-RC6 | 이슈 글만 | 없음 | 레포 글자가 아니다. 31-RC17 과 어긋남만 먼저 푼다 |
| 34-RC10 | 동작 | 둘 다 | 31-RC6 과 같은 일 |
| 34-RC19 | 글만(메모리) | 없음 | 레포 밖 파일이다 |
| 35-RC7 | 글만 | 설계 | `SP/2026-11-15-existing-framework-first-design.md:146` 이 판정표와 빠른 길을 「둔다」, `:423` 은 이 어긋남을 알고 「제자리 수정을 늘리면 상류와 견줄 줄이 는다」 는 이유로 미뤘다. AC5(`:353`)와 `:155` 는 고지 파일에 적으면 허용한다. 글자를 무는 테스트는 못 찾았다. 승인 뒤라는 말은 우리 절 `existing-first.md:31,35` 에 이미 있다 |
| 35-RC8 | 정하기 | 없음 | 설계 `SP/2026-11-18-official-switches-state-design.md:399` 가 받는 곳을 비워 두기로 정했고 그 표의 받는 곳 칸이 이미 맥락 경제 로드맵을 가리킨다. 채우면 그 행도 고친다 |
| 37-RC6 | 동작(경고 글) | 없음 | `SP/2026-12-09-hc-workspace-convention-design.md:295` 가 같은 수리를 후속 PR 로 미뤘다. 지킬 것: 경고는 한 줄(`T/test_conductor_ledger.py:909`), `workspace.admin_name` 은 이름 문자열을 돌려준다(`shared/tests/test_workspace.py:577`). 사유를 함께 내려면 돌려주는 꼴을 바꾸지 말고 따로 낸다. 같은 경고 글: `QG/scripts/qg-worktree.sh:103` |

## ② 센 수

- 없음 21 · 설계 2 · 테스트 4 · 둘 다 13 · 못 봄 0 (합 40).
- 주장대로면 동작이 틀려 동작을 고쳐야 하는 것: 9항목(같은 일을 합치면 8). 26-RC5 · 31-RC6 · 34-RC10 · 31-RC48 · 31-RC57 · 31-RC72 · 31-RC82 · 34-RC2 · 37-RC6.
- 그 가운데 적힌 법에 글만 고치는 선택지가 있는 것은 26-RC5 하나다.
- 29-RC6 은 틀린 동작이 아니라 알림 길을 합치는 정리라 넣지 않았다.

## ③ repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-11-26-test-prune-design.md"
    anchor: "조건 · 대상 절을 잃는 단언은 옛 글자로 둔다"
    line: 464
    claim: "21-RC25 와 부딪힌다. 줄이면 조건이나 대상을 잃는 단언은 긴 글자로 남기는 것이 사용자가 받은 규칙이다. test_qg_review_reference.sh 의 Ruling 주석 자리들이 같은 꼴이다."
    touches: []
    decides: []
  - id: RC2
    path: "docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md"
    anchor: "받는 쪽이 옛 seed 를 읽는 길은 이번에 걷지 않는다 — 후속 이슈로 넘긴다"
    line: 52
    claim: "22-RC1 · 31-RC76 과 부딪힌다. seed 스크립트와 옛 seed 진입 단언(AC12, 482행)을 남기기로 했고, 걷는 일은 후속(#487)이다."
    touches: []
    decides: []
  - id: RC3
    path: "docs/superpowers/specs/2026-11-16-raw-source-canon-design.md"
    anchor: "Law 1·2·3 과 kill switch 는 어떤 모드에서도 안 자른다"
    line: 205
    claim: "25-RC1 · 28-RC2 와 부딪힌다. 이 보호 줄은 약하게 하지 않는다고 정했다. 뜻으로 풀 때 보호 범위가 줄면 안 된다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/tests/test_raw_source_profiles.sh"
    anchor: "PROTECT = \"Law 1·2·3 과 kill switch 는 어떤 모드에서도 안 자른다.\""
    line: 76
    claim: "25-RC1 · 28-RC2 와 부딪힌다. brief 프로필 본문에 이 문장 전체가 있어야 통과한다."
    touches: []
    decides: []
  - id: RC5
    path: "docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md"
    anchor: "철학 번호는 남는다"
    line: 371
    claim: "25-RC23 · 28-RC1 과 부딪힌다. AC30 은 앞단 파일에 철학 번호가 남고 양의 짝 단언이 있을 것을 요구한다."
    touches: []
    decides: []
  - id: RC6
    path: "docs/superpowers/specs/2026-11-24-test-criteria-rules-design.md"
    anchor: "다시 가르려면 사용자에게 묻는다."
    line: 231
    claim: "25-RC23 과 부딪힌다. test_stage_prose_trim.sh 는 테스트 정리 대상에서 뺐다."
    touches: []
    decides: []
  - id: RC7
    path: "docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md"
    anchor: "그대로 두는 절"
    line: 122
    claim: "26-RC16 · 31-RC79 · 31-RC80 과 부딪힌다. 의도 맞추기의 워크트리 질문 절은 글자 그대로 두기로 했다."
    touches: []
    decides: []
  - id: RC8
    path: "plugins/spec-distill/tests/test_context_worktree_entry.sh"
    anchor: "audit §5 에 «워크트리 없음 — <거절|EnterWorktree 부재>»"
    line: 176
    claim: "26-RC16 · 31-RC79 와 부딪힌다. 옛 이름(audit §5)이 든 글을 문다."
    touches: []
    decides: []
  - id: RC9
    path: "docs/superpowers/specs/2026-12-05-remove-plugin-audit-design.md"
    anchor: "은 레포 규칙 이름이라 그대로 둔다."
    line: 116
    claim: "28-RC4 의 11행 요구를 지우는 갈래와 부딪힌다. Principles Instantiated 절 단언을 남기기로 했다."
    touches: []
    decides: []
  - id: RC10
    path: "docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md"
    anchor: "은퇴 스위치 일곱(토큰 여섯 + `SKIP_AUTOREVIEW=1`)이 각각 사용자의 토큰을 이름으로 대는 advisory 를"
    line: 337
    claim: "29-RC6 과 부딪힌다. 알림째 걷으면 AC5 를 거스르고, 표로 옮기면 알림을 내는 자리가 바뀐다."
    touches: []
    decides: []
  - id: RC11
    path: "shared/tests/test_switch_tables.sh"
    anchor: "기대값에 없는 행이다"
    line: 135
    claim: "29-RC6 과 부딪힌다. switches.md 에 행을 더하면 기대값 표를 함께 고쳐야 하고, 은퇴 행 이름이 코드에 남아도 실패한다. 고치는 법의 테스트 목록에 빠져 있다."
    touches: []
    decides: []
  - id: RC12
    path: "docs/superpowers/specs/2026-11-21-suite-time-cut-design.md"
    anchor: "없는 대상의 줄은 건너뛴다"
    line: 334
    claim: "31-RC6 · 34-RC10 을 모든 모드에 걸면 부딪힌다. 실패만 다시 돌리는 목록 모드에서는 대상 0개가 정상이다."
    touches: []
    decides: []
  - id: RC13
    path: "tools/suite/test_suite_only_failed.py"
    anchor: "(0, \"\", PARTIAL % 0, [])"
    line: 137
    claim: "31-RC6 · 34-RC10 과 부딪힌다. 목록 모드의 대상 0개를 종료 코드 0 으로 문다."
    touches: []
    decides: []
  - id: RC14
    path: "docs/superpowers/specs/2026-11-15-existing-framework-first-design.md"
    anchor: "제자리 수정을 늘리면 상류와 견줄 줄이 는다"
    line: 423
    claim: "35-RC7 과 부딪힌다. 판정표의 바로 설치 문구 · Quick Mode · 격리한 pip 확인을 알고 미뤘다."
    touches: []
    decides: []
  - id: RC15
    path: "docs/superpowers/specs/2026-11-15-existing-framework-first-design.md"
    anchor: "계획이 더 고쳐야 한다고 보면 고지 파일에 줄 단위로 적는다."
    line: 155
    claim: "RC14 와 반대쪽 근거다. 고지 파일에 적으면 제자리 수정을 더할 수 있어 35-RC7 이 허용되는 길이 있다."
    touches: []
    decides: []
unanswered: "35-RC7 은 같은 설계 안에 미룬 이유(RC14)와 허용하는 길(RC15)이 함께 있어 레포만으로 어느 쪽인지 정해지지 않는다."
```

## ④ 못 본 것과 한계

- 못 본 항목은 없다. 「없음」 은 테스트에서 글자를 찾아본 결과이고 돌려 본 것이 아니다.
- 긴 줄이 생략돼 못 읽은 곳: `SP/2026-12-08-intent-sync-rethink-design.md:547`(워크트리 절 관련 미룸 행), `SP/2026-11-21-suite-time-cut-design.md:581`(로케일 관련).
- 23-RC4 와 28-RC1 의 주장 칸은 fixes-4.md 에서 글자가 잘려 있다. 잘린 뒤의 자리는 확인하지 못했다.
- 28-RC1 의 테스트 목록은 찾은 것만이다. 빠진 것이 더 있을 수 있다.
- #506 은 PR 본문 사본만 읽었고 실제 변경 내용은 보지 못했다.
- GitHub 이슈의 지금 상태는 보지 않았다. `.claude/survey-2026-12-23/` 의 사본 기준이다.
~~~~

### 조사 54 — orchestrator · R4 · 묶음 9
- 확인 RC49 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#철학 번호 P · AP · Law 는 남긴다 — 주장과 일치. S4(번호를 걷는다)가 더 늦은 사용자 결정이라 이 설계와 AC30 을 뒤집는다 [→ OQ5]
- 확인 RC50 — 확인 — docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md#받는 쪽이 옛 seed 를 읽는 길은 이번에 걷지 않는다 — 주장과 일치. 옛 seed 를 걷는 일은 후속(#487)으로 미뤘다 [→ OQ6]
- 확인 RC51 — 확인 — docs/superpowers/specs/2026-11-22-qg-review-only-design.md#는 그대로 둔다. Task 13 Step 2 — 주장과 일치. e2e-scenarios.md 를 지우거나 줄이려면 이 Ruling 을 다시 정해야 한다 [→ OQ8]
- 확인 RC52 — 확인 — shared/codex/codex_findings_to_yaml.py#|401|403|forbidden|unauthor|credential|quota|billing|subscription|expired) — 주장과 일치. 인증 정규식이 quota 를 받아, 적힌 고치는 법대로면 한도 초과가 auth 로 바뀔 수 있다 [→ OQ4]
- 확인 RC53 — 확인 — shared/entry/entry_preflight.py#켜진 끄기 변수가 있는지 알 수 없다 — 주장과 일치. 진입 skill 의 질문은 같은 때에도 「끄던 변수가 켜져 있지만」 이라고 단정한다. 하지 않음(E6 · #472)으로 닫은 항목이다 [→ OQ7]
- 확인 RC54 — 확인 — plugins/spec-distill/scripts/merge_check.py#("unittest", re.compile(r"^(?:FAIL|ERROR): (.+)$", re.M)) — 주장과 일치. ERROR: 진단 줄이 실패 이름으로 세지고 test_merge_check.sh 의 기대값이 그것을 굳혀 두었다 [→ OQ4]
- 확인 RC55 — 확인 — plugins/spec-distill/skills/context-build/references/saturation.md#컨텍스트 쌓기 중에는 audit 파일이 없다 — 주장과 일치. SKILL 은 mapper 를 못 띄운 사유를 그때 audit §2 에 적으라고 한다 [→ OQ4]
- 확인 RC56 — 확인 — docs/superpowers/specs/2026-10-17-epic-conductor-design.md#이미 머지됐으면 다음 로드맵 수정 PR 본문의 `## 지휘 기록` 절에 적는다 — 주장과 일치. 27-RC17 은 문서와 설계가 같고 동작만 다르다 — 모아서 묻는다 [→ OQ6]
- 확인 RC57 — 확인 — plugins/spec-distill/scripts/roadmap_draft_entry.py#결과물 §7 의 로드맵 자리를 확인하지 못했거나 꼴에 맞지 않다 — 주장과 일치. 폴더가 링크를 거쳐 거절돼도 결과물 탓으로 읽힌다. 하지 않음으로 닫은 항목이다 [→ OQ7]
- 확인 RC58 — 확인 — plugins/spec-distill/scripts/workflow_superpowers.py#for raw in ledger_text.splitlines(): — 주장과 일치. RC37 과 같은 줄 나눔이 한 자리 더 있다 [→ OQ4]
- 확인 RC59 — 확인 — plugins/spec-distill/scripts/raw_source.py#링크이거나 작업 트리 밖인 seed · 기록 파일을 옆 생성기는 따라 읽고 — 주장과 일치. roadmap_write.rel 은 트리 밖이면 Usage 로 멈춘다 [→ OQ7]
- 확인 RC60 — 확인 — docs/superpowers/specs/2026-12-05-remove-plugin-audit-design.md#은 레포 규칙 이름이라 그대로 둔다 — 주장과 일치. Principles Instantiated 절의 제목은 남기고 번호만 걷으면 부딪히지 않는다 [→ OQ5]

### 조사 55 — repo-researcher · R4 · 묶음 10
~~~~
# 부딪힘 24항목 — 정한 사람과 뒤집힘

뿌리: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` (아래 경로는 모두 이 뿌리 기준)
줄임: SP = `docs/superpowers/specs/`, QG = `plugins/quality-gates/`, SD = `plugins/spec-distill/`, T = `SD/tests/`
S 번호는 이 로드맵의 결정이다(`docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.state.md:98-110`, 모두 `source: chosen`).
읽기만 했다. 테스트는 돌리지 않았다.

**결론:** 꼭 물을 것은 31-RC54 하나다. 29-RC6 은 알림을 걷으려 할 때만 묻는다. 21-RC25 는 둘로 갈라 한쪽은 그대로 둔다. 나머지 21개는 에픽 설계에서 정할 수 있다.

## ① 묶음 표

| 묶음 | 항목 | 설계 문장 자리 | 정한 사람 · 근거 | 뒤집혔나 | 이유가 지금 서나 | 권함 |
|---|---|---|---|---|---|---|
| A e2e 시나리오 | 07-RC33 = 17-RC3 = 18-RC7 | `SP/2026-11-22-qg-review-only-design.md:553`(:573 되풀이) 「Ruling: R6 `tests/e2e-scenarios.md`… 그대로 둔다」 | **설계자**. `## 판정`(구현 원장)의 줄이다. 같은 절 R12 에는 「사용자 답 2026-11-22」 가 있는데 R6 에는 없고 D1–D33 에도 없다 | 일부. 2026-11-26 시나리오 L · V6 을 지웠다(`docs/removed-tests.md:40`, PR #347). 2026-12-23 S11 「고치고, 겹치는 것은 지운다」 | 「읽는 자리가 없다」 는 서지만 지우는 쪽을 받친다. 낡은 것: A/A2/A3 `trivia_kind`, E `NEEDS_RESTART`, H, 「23 tests pass」, Static Wiring. 살아 보이는 것: V1 · V2 · V5 · J · G | **에픽 설계에서 정함**. 지우는 시나리오는 OQ8 표 승인과 `removed-tests.md` 기록이 든다. `QG/tests/fixtures/baseline_capture_README.md:17,43` 이 이 파일을 인용한다 |
| B 설정 `env` 가 Bash 에 닿는가 | 29-RC2 | `SP/2026-11-18-official-switches-state-design.md:152` 「이 레포에서 재지 않았다」(:385) | **설계자**의 사실 서술. :413 · :529 의 사용자 답은 `claude plugin disable` 단서 이야기다 | 결정이 아니라 사실이 틀렸다. `docs/superpowers/plans/2026-10-19-r2a-plan3-qg-devices-range-persona.md:456-460` 이 먼저 재게 했다. 결과는 레포 밖 `/Users/jeonghokim/.claude/sdd-mirror/r2a-plan3/settings-env-measure.md`(2.1.303 헤드리스, 두 설정 파일 모두 「실린다」) | 서지 않는다. `QG/README.md:464-465` 는 이미 실측을 적어 :420 과 어긋난다 | **에픽 설계에서 정함**. `QG/README.md:420` · `SD/README.md:362` · `plugins/project-init/README.md:90` 에 「헤드리스에서 쟀고 대화형은 재지 않았다」 까지만 적는다 |
| C 원칙 번호 | 31-RC22 = 28-RC1 ⊃ 25-RC23 | `SP/2026-11-20-front-stage-restructure-design.md:221` 「철학 번호 P · AP · Law 는 남긴다」, AC30(:371) | 번호를 남기는 것은 **설계자**의 괄호. 사용자가 고른 D5(:97)는 「옛 설계 번호를 걷어내」 까지다. 25-RC23 의 테스트는 **사용자**: `SP/2026-11-24-test-criteria-rules-design.md:231` 「다시 가르려면 사용자에게 묻는다」, D1.1(:465) | **뒤집혔다**: S4 「번호를 걷는다」(2026-12-23) | 서지 않는다. 번호를 정의하던 철학 문서가 PR #390 으로 없어졌다 | **에픽 설계에서 정함**. 다시 묻지 않는다. `T/test_stage_prose_trim.sh:85-86` 은 OQ8 표에 이름으로 올린다 |
| C2 보호 줄 | 25-RC1 = 28-RC2 | `SP/2026-11-16-raw-source-canon-design.md:205` 「약하게 하지 않는다」. 뿌리는 `SP/2026-09-21-designer-lens-review-design.md:370` | **설계자**. 두 설계의 결정 기록에 이 줄을 정한 사용자 답이 없다(앞 문장의 근거는 「RC11 반영」 :388) | 번호는 S4 가 걷는다. 보호 범위를 뒤집은 결정은 없다 | 보호하는 이유는 선다. 번호의 뜻만 사라졌다 | **에픽 설계에서 정함**. `SD/references/docreview-profiles/design-doc.md:91` · `brief.md:74` 의 번호를 뜻으로 풀고 범위는 줄이지 않는다. 테스트 셋(`T/test_raw_source_profiles.sh:76` · `test_overdesign_rubric.sh:330` · `test_distortion_devices.sh:64`)을 함께 고친다 |
| C3 README 의 원칙 절 | 28-RC4 | `SP/2026-12-05-remove-plugin-audit-design.md:116` 「레포 규칙 이름이라 그대로 둔다」 | **설계자**(파일 처리 줄) | 아니다. S4 는 번호만 다룬다 | 순환이다. 기댄 규칙이 `docs/plugin-authoring.md:11` 이고 그 줄이 바로 이 항목의 대상이다 | **에픽 설계에서 정함**. 제목은 남기고 번호만 풀면 부딪히지 않는다. #506 이 같은 파일을 고친다 |
| D 옛 seed 읽기 걷기 | 22-RC1 ⊂ 31-RC76 | `SP/2026-12-08-intent-sync-rethink-design.md:52` 「이번에 걷지 않는다 — 후속 이슈로 넘긴다」, :265 · :286 · AC12(:482) | **사용자**: B5(:741) 「C. 의도 맞추기만, 나머지는 후속 이슈 (권장)」. AC12 등은 그 범위를 푼 설계자 글 | 뒤집히지 않았다. 결정이 후속(#487)에서 걷는 것을 전제한다 | 「새 꼴이 실제로 돈 뒤에 본다」 는 조건은 일부 찼다. 새 꼴 기록이 둘 있다. `intent/` 의 옛 seed 여덟은 모두 컨텍스트 상태 파일이 이미 있다 | **에픽 설계에서 정함**. 걷기는 B5 의 후속이라 뒤집기가 아니다. 22-RC1(부르는 곳 없는 명령)은 먼저 뗄 수 있다. 지우는 테스트는 OQ8 표 승인 |
| D2 의도 맞추기의 워크트리 절 | 26-RC16 = 31-RC79 ⊃ 31-RC80 | 같은 설계 :122 「그대로 두는 절」 | **설계자**. 사용자가 확인한 B6(:742)은 흐름이지 절의 글자가 아니다 | 아니다. B14(기록으로 시작하면 워크트리를 다시 묻지 않음)는 지킨다 | 약하다. `SD/skills/intent-sync/SKILL.md:84-92` 가 옛 이름을 새 이름으로 읽는 대응 목록을 따로 싣는다 | **에픽 설계에서 정함**. 동작은 두고 이름만 고친다. `worktree-entry.md:36-45` 의 옛 audit 읽기는 D 와 함께만 걷는다. 테스트: `T/test_request_framing_entry.sh:73-91,131-133` · `T/test_context_worktree_entry.sh:152,176,190` |
| E 은퇴 이름 알림 | 29-RC6 | `SP/2026-09-10-spec-review-hook-removal-design.md:223-242`, AC5(:337-340) | **사용자**: D3(:522) 「은퇴 토큰 advisory」, D9(:528) 「advisory 만」. 뒤에 더한 토큰 넷은 지휘자 판단(:542). SPEC_CONFORMANCE 알림은 **알 수 없음** | 오히려 다시 확인됐다: `SP/2026-11-18-official-switches-state-design.md:523` D3.5 「알림은 남기고 권하는 길 고치기 (권장)」 | 형식상 선다. 걷을 조건은 어느 문서에도 없다 | 표로 옮기면 **에픽 설계에서 정함**, 걷으면 **물을 것** |
| F 보안 리뷰어의 도구 | 31-RC54 | `SP/2026-10-17-shared-review-engine-devices-design.md:81,181`. 원 결정은 `SP/2026-08-02-harness-capability-suppression-sweep-design.md:118-121` | **사용자**: C3 「사용자 결정 (2026-08-02 …)」, :461-463 「사용자가 미추가를 선택했다」 | 뒤집히지 않았다. 2026-12-09 사용자가 제약을 다 풀자는 방향을 말하고 따로 일로 뺐다(`docs/superpowers/intent/2026-12-09-roadmap-unsettled-section-context.md:189-196` → #430) | 선다. 코드를 읽는 agent 가 웹도 쓰면 밖으로 새는 길이 생긴다. 재검토 조건은 밖으로 보내지 않는 읽기 전용 CVE 조회(LB-4 :615-623) | **물을 것** |
| G 로드맵 사이 스위트 잠금 | 31-RC36 | `SP/2026-11-24-qg-planted-text-suite-lock-design.md:87` · :301 | 「하지 않는다」 는 **설계자**(범위 글). `SP/2026-11-19-conductor-state-branch-design.md:165` 도 「작성자 제안」 | 하려는 쪽이 사용자다: `SP/2026-11-21-suite-time-cut-design.md:513` B5 「지휘 로드맵에 넘긴다 (권장)」(2026-11-22) → #321 | 「다른 쪽 몫」 이라는 이유가 돌고 돈다. 두 설계가 서로 넘겨 받은 에픽이 없다 | **에픽 설계에서 정함**. S12 로 받을 수 있다. 겹침이 느리게 한다는 실측은 #321 에 없어 줄 서는 시간만 늘 수 있다 |
| H 잠금 보기의 글 | 31-RC39 | 같은 설계 AC16(:347), 미룸(:525) → #377 | **설계자** | R10 을 접으며(:554, 2026-12-03 사용자 「접는다 (권장)」) #377 로 넘어갔다 | AC16 은 그 PR 의 범위 약속이라 다 썼다 | **에픽 설계에서 정함**. 보이는 글만 바꾸고 종료 코드는 둔다 |
| I 판정 줄의 새 실패 수 | 42-RC3 | `SP/2026-10-08-qg-v10-rebuild-design.md:332` 「차등 새 실패 K」 | 한 줄로 싣는 것은 **사용자**(`docs/superpowers/interview/2026-10-03-qg-v10-rebuild-interview.md:253` D24 ⟨S21⟩). 칸의 꼴은 **설계자** | 아니다. 칸은 이미 바뀐 적이 있다(`SP/2026-11-22-qg-review-only-design.md:279` AC5) | 한 줄이라는 이유는 선다. 재지 않은 것을 0 으로 적을 이유는 어디에도 없다 | **에픽 설계에서 정함**. e2e 칸이 이미 「안 함」 을 글자로 낸다(`QG/scripts/verdict.py:42`). CLAUDE.md 원칙과도 맞는다 |
| J qg-review 글자 단언 | 21-RC25 | `SP/2026-11-26-test-prune-design.md:464` 「옛 글자로 둔다」 | (가) 긴 단언(`# Ruling: 옛 문장 그대로`)은 **사용자**: :454 「그대로 받는다 (권장)」(2026-12-05). (나) 옛 문장 부재 · README 단언(:546-555, :756-759) · :562 줄번호 고정은 정한 사용자 답이 없다 | (가) 아니다. S11 은 겹치는 것을 지우는 결정이다. (나) 해당 없음 | (가) 선다. 줄이면 조건 · 대상 절을 잃는다고 적었다 | (가) **그대로 둠** · (나) **에픽 설계에서 정함**(OQ8 표). #506 · #509 가 같은 파일을 고친다 |
| K 스위트가 찾은 수 | 31-RC6 = 34-RC10 | `SP/2026-11-21-suite-time-cut-design.md:108` · :120 · AC24(:334) | **설계자**. :108 은 시간 기록 변수의 부작용이 없다는 약속이다. AC24 의 사용자 답(D1.5 · D2.7)은 실패 목록을 못 읽을 때의 이야기다 | 아니다 | 이 결함과는 다른 이야기다 | **에픽 설계에서 정함**. 0개 실패는 전체 모드에만 걸고, 수는 표준 오류로 낸다(부분 모드가 이미 그렇다: `tools/suite/run-all.sh:218`) |
| L 가져온 영어 절 | 35-RC7 | `SP/2026-11-15-existing-framework-first-design.md:146`, 미룸(:423) | 가져와 얹는 꼴은 **사용자**(D23 · S20, :514). 이 세 어긋남을 미룬 것은 **설계자**(:423 에 사용자 답 없음) | 아니다. D1.3(:465)은 반대 지시가 남으면 제자리에서 고친 선례다 | 약하게 선다(상류와 견줄 줄이 는다). `SD/references/existing-first.md:31,35` 가 우리 절이 앞선다고 이미 푼다 | **에픽 설계에서 정함**. 85 · 86 · 105행만 고치고 고지 파일에 적는다(:155 가 허용). 100행의 `-I` 는 `shared/tests/test_inline_python_isolated.sh` 때문에 넣은 것이라 두어야 한다 |

## ② 센 수

- 항목 24 · 묶음 15
- 정한 사람(부딪히는 문장 기준): 설계자 18 · 사용자 6(25-RC23 의 테스트 · 22-RC1 · 31-RC76 · 29-RC6 · 31-RC54 · 21-RC25 의 긴 단언). 알 수 없음은 29-RC6 안의 SPEC_CONFORMANCE 알림 한 조각이다
- 이미 뒤집힘: 원칙 번호를 남긴다는 결정(31-RC22 · 28-RC1 · 25-RC23). 25-RC1 · 28-RC2 는 번호 부분만
- 권함: 물을 것 1(31-RC54) · 걷을 때만 물을 것 1(29-RC6) · 둘로 가름 1(21-RC25) · 에픽 설계에서 정함 21. 통째로 그대로 둘 항목은 없다

## ③ 사용자에게 물을 목록

1. **31-RC54** — 보안 리뷰어에게 웹 도구를 주지 않는다는 2026-08-02 결정을, agent 도구 제한을 푸는 일(#430)에서 어떻게 할지 정한다.
   - (가) 보안 리뷰어만 지금대로 두고 나머지 agent 의 제한을 푼다
   - (나) 보안 리뷰어까지 모두 푼다
   - (다) 이 로드맵에서는 하지 않고 #430 에 둔다
   - 참고: 막은 이유(코드가 밖으로 나갈 길)는 지금도 선다. 사용자는 12-09 에 「따로 일로 (권장)」 를 골랐다.
2. **29-RC6, 알림을 걷고 싶을 때만** — 없어진 옛 스위치 이름을 쓰는 사람에게 띄우는 알림을 계속 둘지 정한다.
   - (가) `SD/switches.md` 의 은퇴 행으로 옮겨 남긴다(지금 결정을 지키므로 이 길이면 묻지 않아도 된다)
   - (나) spec-distill 의 옛 이름 일곱은 걷고 SPEC_CONFORMANCE 알림만 남긴다(그 변수로 의도 글을 codex 에 보내지 않던 사람에게, 이제 보낸다고 알리는 것이다)
   - (다) 모두 걷는다

따로 묻지 않고 **OQ8 테스트 승인 표에 올릴 것**: `T/test_stage_prose_trim.sh:85-86`(사용자가 다시 물으라고 한 테스트) · 21-RC25 의 (나) · A 에서 지울 시나리오 · D 의 seed 테스트.

## ④ repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-11-22-qg-review-only-design.md"
    anchor: "Ruling: R6 `tests/e2e-scenarios.md`"
    line: 553
    claim: "e2e-scenarios.md 를 그대로 둔다는 판정은 구현 원장의 줄이고 사용자 답 표시가 없다. 이유는 「읽는 자리가 없다」 이다."
    touches: []
    decides: [OQ8]
    kind: 죽은것
    harm: 중간
    evidence: "같은 절 R12 에는 사용자 답이 적혀 있고 R6 에는 없음. docs/removed-tests.md:40 이 L · V6 삭제를 적음"
    fix: "죽은 시나리오를 표로 승인받아 지우고 산 것만 남긴다"
    size: 중간
    held_by: "설계자 판정"
    확신: 높음
  - id: RC2
    path: "docs/superpowers/specs/2026-11-18-official-switches-state-design.md"
    anchor: "이 레포에서 재지 않았다"
    line: 152
    claim: "설정의 env 값이 Bash 스크립트에 닿는지 재지 않았다고 적었지만, 앞선 계획이 Bash 로 재게 했고 레포 밖 기록에 「실린다」 가 남아 있다."
    touches: []
    decides: [OQ6]
    kind: 틀린정보
    harm: 중간
    evidence: "docs/superpowers/plans/2026-10-19-r2a-plan3-qg-devices-range-persona.md:456-460, plugins/quality-gates/README.md:464-465"
    fix: "README 셋을 헤드리스 실측과 그 한계로 고친다"
    size: 작음
    held_by: "설계자 서술"
    확신: 중간
  - id: RC3
    path: "docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md"
    anchor: "철학 번호 P · AP · Law 는 남긴다"
    line: 221
    claim: "번호를 남긴다는 말은 설계자의 괄호이고, 사용자가 고른 D5 는 옛 설계 번호를 걷는 것까지다. 2026-12-23 의 S4 가 이를 뒤집었다."
    touches: []
    decides: [OQ5]
    kind: 갈라짐
    harm: 중간
    evidence: "같은 문서 :97 · :371, 이 로드맵 상태 파일 :100"
    fix: "번호를 뜻으로 푼다"
    size: 중간
    held_by: "설계자 결정(뒤집힘)"
    확신: 높음
  - id: RC4
    path: "docs/superpowers/specs/2026-11-24-test-criteria-rules-design.md"
    anchor: "다시 가르려면 사용자에게 묻는다"
    line: 231
    claim: "사용자가 2026-11-24 에 정한 테스트 범위라, test_stage_prose_trim.sh 의 번호 단언을 바꾸려면 사용자 승인이 든다."
    touches: []
    decides: [OQ5, OQ8]
    kind: 갈라짐
    harm: 낮음
    evidence: "D1.1 :465, plugins/spec-distill/tests/test_stage_prose_trim.sh:85-86"
    fix: "OQ8 승인 표에 이름으로 올린다"
    size: 한줄
    held_by: "사용자 결정"
    확신: 높음
  - id: RC5
    path: "docs/superpowers/specs/2026-11-16-raw-source-canon-design.md"
    anchor: "약하게 하지 않는다"
    line: 205
    claim: "보호 줄을 약하게 하지 않는다는 문장은 그 PR 의 편집 범위를 묶은 설계자 글이다. 번호를 뜻으로 풀어도 보호 범위가 같으면 어긋나지 않는다."
    touches: []
    decides: [OQ5]
    kind: 갈라짐
    harm: 중간
    evidence: "뿌리 SP/2026-09-21-designer-lens-review-design.md:370, 산 글 design-doc.md:91 · brief.md:74"
    fix: "번호를 뜻으로 풀고 테스트 셋을 함께 고친다"
    size: 작음
    held_by: "설계자 결정"
    확신: 중간
  - id: RC6
    path: "docs/superpowers/specs/2026-12-05-remove-plugin-audit-design.md"
    anchor: "레포 규칙 이름이라 그대로 둔다"
    line: 116
    claim: "Principles Instantiated 제목을 두는 근거가 plugin-authoring.md:11 의 규칙 하나이고, 그 줄이 고칠 대상이라 근거가 순환한다."
    touches: []
    decides: [OQ5]
    kind: 갈라짐
    harm: 낮음
    evidence: "docs/plugin-authoring.md:11,25,33,34"
    fix: "제목은 남기고 번호만 푼다"
    size: 작음
    held_by: "설계자 결정"
    확신: 중간
  - id: RC7
    path: "docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md"
    anchor: "이번에 걷지 않는다 — 후속 이슈로 넘긴다"
    line: 52
    claim: "옛 seed 읽기를 남긴 것은 사용자가 고른 B5 의 범위다. 후속 #487 에서 걷는 것을 전제하므로 걷어도 뒤집기가 아니다."
    touches: []
    decides: [OQ8]
    kind: 죽은것
    harm: 중간
    evidence: "B5 :741, AC12 :482. docs/superpowers/intent 의 옛 seed 여덟은 모두 컨텍스트 상태 파일이 있고, 새 꼴 기록은 둘 있음"
    fix: "부르는 곳 없는 명령부터 떼고, 쓰는 곳을 확인한 뒤 읽기 길을 걷는다"
    size: 큼
    held_by: "사용자 결정(미루는 순서)"
    확신: 높음
  - id: RC8
    path: "docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md"
    anchor: "그대로 두는 절"
    line: 122
    claim: "워크트리 절을 그대로 둔 것은 설계자 글이고, 사용자가 확인한 B6 은 흐름이다. 지금 skill 은 옛 이름을 읽는 대응 목록을 따로 싣는다."
    touches: []
    decides: [OQ6]
    kind: 갈라짐
    harm: 높음
    evidence: "B6 :742, plugins/spec-distill/skills/intent-sync/SKILL.md:84-92"
    fix: "절의 이름을 새 기록 이름으로 고치고 대응 목록을 걷는다"
    size: 중간
    held_by: "설계자 결정"
    확신: 높음
  - id: RC9
    path: "docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md"
    anchor: "은퇴 토큰 advisory"
    line: 522
    claim: "은퇴 이름을 알리는 것은 사용자 결정 D3 · D9 이고, 2026-11-18 설계의 D3.5 에서 사용자가 알림을 남기기로 다시 골랐다. 걷을 조건은 찾지 못했다."
    touches: []
    decides: [OQ6]
    kind: 갈라짐
    harm: 낮음
    evidence: "같은 문서 :528, SP/2026-11-18-official-switches-state-design.md:523"
    fix: "switches.md 은퇴 행으로 옮긴다. 걷으려면 묻는다"
    size: 중간
    held_by: "사용자 결정"
    확신: 높음
  - id: RC10
    path: "docs/superpowers/specs/2026-08-02-harness-capability-suppression-sweep-design.md"
    anchor: "C3 — 사용자 결정 (2026-08-02, 이 세션에서 확정)"
    line: 118
    claim: "security-reviewer 에 웹 도구를 더하지 않는 것은 사용자 결정이다. 뒤에 제약을 다 풀자는 방향이 나와 #430 으로 넘어갔지만 이 결정을 뒤집은 기록은 없다."
    touches: []
    decides: [OQ6]
    kind: 갈라짐
    harm: 중간
    evidence: ":461-463, :615-623, docs/superpowers/intent/2026-12-09-roadmap-unsettled-section-context.md:189-196"
    fix: "사용자에게 묻는다"
    size: 큼
    held_by: "사용자 결정"
    확신: 높음
  - id: RC11
    path: "docs/superpowers/specs/2026-11-21-suite-time-cut-design.md"
    anchor: "지휘 로드맵에 넘긴다 (권장)"
    line: 513
    claim: "로드맵 사이 스위트 겹침 막기는 사용자가 지휘 로드맵으로 넘긴 일이다. 하지 않는다고 적은 쪽은 설계자의 범위 글이고, 받은 에픽이 없다."
    touches: []
    decides: []
    kind: 갈라짐
    harm: 중간
    evidence: "SP/2026-11-24-qg-planted-text-suite-lock-design.md:87,301, shared/suite-lock/suite_lock.py:47-49, 이슈 #321"
    fix: "이 로드맵이 받을지 정하고, 받으면 잠금 자리를 기계 하나로 합친다"
    size: 중간
    held_by: "설계자 글 · 사용자 결정(넘김)"
    확신: 중간
  - id: RC12
    path: "docs/superpowers/specs/2026-11-24-qg-planted-text-suite-lock-design.md"
    anchor: "spec-distill 쪽 명령줄 · 종료 코드 · 기존 테스트가 그대로다"
    line: 347
    claim: "잠금 보기의 글을 두게 한 AC16 은 그 PR 의 범위 약속이고, 고치는 일은 #377 로 미뤄 두었다."
    touches: []
    decides: [OQ6]
    kind: 틀린정보
    harm: 중간
    evidence: "미룸 :525"
    fix: "꼴이 아닌 잠금 파일을 빈 잠금과 다른 글로 낸다"
    size: 작음
    held_by: "설계자 결정"
    확신: 높음
  - id: RC13
    path: "docs/superpowers/specs/2026-10-08-qg-v10-rebuild-design.md"
    anchor: "차등 새 실패 K"
    line: 332
    claim: "판정을 한 줄로 싣는 것은 사용자 결정 D24 이고 칸의 꼴은 설계자가 정했다. 재지 않았을 때 0 으로 적는다는 결정은 찾지 못했다."
    touches: []
    decides: [OQ6]
    kind: 틀린정보
    harm: 중간
    evidence: "docs/superpowers/interview/2026-10-03-qg-v10-rebuild-interview.md:253, plugins/quality-gates/scripts/verdict.py:42,226-260"
    fix: "재지 않았으면 그 칸에 안 잼으로 낸다"
    size: 중간
    held_by: "설계자 결정(칸의 꼴)"
    확신: 중간
  - id: RC14
    path: "docs/superpowers/specs/2026-11-26-test-prune-design.md"
    anchor: "그대로 받는다 (권장)"
    line: 454
    claim: "줄이면 조건이나 규칙 절반을 잃는 긴 단언을 옛 글자로 남긴 것은 2026-12-05 사용자 답이다. 옛 문장 부재 · README 단언 · 줄번호 고정은 여기에 들지 않는다."
    touches: []
    decides: [OQ8]
    kind: 공허
    harm: 중간
    evidence: ":456-458, :464, plugins/spec-distill/tests/test_qg_review_reference.sh:546-555,562,756-759"
    fix: "긴 단언은 두고 나머지를 OQ8 표에 올린다"
    size: 중간
    held_by: "사용자 결정(긴 단언만)"
    확신: 높음
  - id: RC15
    path: "docs/superpowers/specs/2026-11-21-suite-time-cut-design.md"
    anchor: "값이 없으면 지금과 글자까지 같은 동작이다"
    line: 108
    claim: "이 문장은 시간 기록 변수에 부작용이 없다는 약속이고, 찾은 대상이 0개일 때를 정한 글이 아니다."
    touches: []
    decides: [OQ6]
    kind: 공허
    harm: 중간
    evidence: ":120, :334, tools/suite/run-all.sh:218 이 부분 모드의 대상 수를 표준 오류로 냄"
    fix: "전체 모드에서 0개면 실패하고 수를 표준 오류로 낸다"
    size: 작음
    held_by: "설계자 결정"
    확신: 높음
  - id: RC16
    path: "docs/superpowers/specs/2026-11-15-existing-framework-first-design.md"
    anchor: "가져온 영어 절의 남은 어긋남"
    line: 423
    claim: "세 어긋남을 알고 미룬 것은 설계자다. 같은 설계가 고지 파일에 줄 단위로 적으면 제자리 수정을 허용하므로 고쳐도 뒤집기가 아니다."
    touches: []
    decides: [OQ6]
    kind: 갈라짐
    harm: 낮음
    evidence: ":155, :353, :465, plugins/spec-distill/references/existing-first.md:31,35,85,86,105"
    fix: "85 · 86 · 105행만 고치고 고지 파일에 적는다. 100행은 둔다"
    size: 작음
    held_by: "설계자 미룸"
    확신: 높음
unanswered: "29-RC2 가 대화형 세션에서도 같은지, SPEC_CONFORMANCE 알림을 누가 정했는지는 레포로 답하지 못했다."
```

## ⑤ 못 본 것

- 29-RC2 실측은 레포 밖 파일이고 헤드리스만 쟀다. 모델이 값을 꾸몄을 가능성도 그 기록이 배제하지 않는다.
- 사용자 답의 원문(git 밖 지휘 기록)은 열지 않았다. 설계문서가 인용한 줄로 갈랐다.
- D 의 옛 seed 여덟은 `docs/superpowers/intent/` 의 `type: intent-seed` 줄만 센 것이다. 다른 브랜치와 다른 레포의 seed, 진행 중인 재개는 보지 않았다.
- I: qg 다시 짜기 로드맵은 `roadmap.md` 와 에픽 파일의 grep 결과 일부만 봤다. 판정 줄을 숫자로 푸는 코드도 `SD/scripts` grep 의 앞부분에서만 찾았고 나오지 않았다. 고치기 전에 전부 확인해야 한다.
- J · C3: #506 · #509 는 diff 의 grep 줄로만 봤다. 머지 뒤 줄번호가 달라진다.
- D2: skill 크기 로드맵(`docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md:32-40`)의 E3 도 intent-sync 를 고칠 수 있다. 경로 예약은 「없음」 이고 다른 로드맵의 머지를 기다린다. 워크트리 절까지 옮길지는 적혀 있지 않다.
- G: #321 을 지금 받은 에픽이 있는지는 이슈 코멘트(2026-11-29)와 상태 파일로만 봤다.

## 이 구역 한눈에

- 부딪힘 대부분은 그 PR 의 범위를 묶은 설계자 문장이라 에픽이 다시 정할 수 있다.
- 사용자 결정이 실제로 막는 것은 보안 리뷰어의 웹 금지, 은퇴 이름 알림 걷기, qg-review 의 긴 단언 셋이다.
- 원칙 번호는 이미 뒤집혔으니 다시 묻지 말고, 사용자가 이름을 댄 테스트 하나만 승인 표에 올린다.
~~~~

### 조사 56 — repo-researcher · R4 · 묶음 10
~~~~
# 부딪힘 37개 — 누가 정했나 · 뒤집혔나 (지휘 · 로드맵 · 앞단 · 첫 문서)

뿌리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이고 경로는 모두 그 아래 상대경로다. Read · Grep · Glob 만 썼고, 고친 파일과 돌린 테스트는 없다.

줄임:
- `SP` = docs/superpowers/specs
- `SD` = plugins/spec-distill
- `CE` = docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief
- `E2설계` = SP/2026-11-24-leader-step-guides-restart-design.md
- `수리설계` = SP/2026-11-25-team-layout-repairs-design.md
- `D1208` = SP/2026-12-08-intent-sync-rethink-design.md
- `HR` = SP/2026-09-10-spec-review-hook-removal-design.md
- `상태설계` = SP/2026-11-19-conductor-state-branch-design.md

**한눈에**
- 사용자에게 물을 것은 넷이다(항목 7개): R5 범위 · 품질 게이트 담당자의 받는 로드맵 · E2 걸어 보기 · 옛 seed 진입을 끊는 때.
- 특히 보라고 한 10-RC2 · 27-RC17 · 11-RC10 · 37-RC3 은 설계자 결정이라 묻지 않아도 된다. 27-RC17 은 #507 의 diff 를 먼저 봐야 한다.
- R5 의 「새 기능은 안 한다」 는 모델 글이다. 반면 그 R5 로 보낸 행 일부는 사용자가 받아들인 것이다.

## ① 묶음 표

### 지휘 · 로드맵

| 묶음 · 항목 | 설계 문장 | 정한 사람과 근거 | 뒤집힘 | 이유가 지금 서는가 | 권함 |
|---|---|---|---|---|---|
| **R5 범위** 34-RC15 · 35-RC1 · 36-RC12 · 37-RC1 | `CE/roadmap.md:138` 「안 한다: 새 기능 · 현황 · 감시 mod」 | 「새 기능」 은 설계자. 그 줄의 사용자 인용 「R4는 일단 빼자」 는 mod 에만 붙는다. 아래 「R5 행의 출처」 참고 | 뒤집은 글은 못 찾음. S12(2026-12-23)는 받는 곳이 **없는** 미룸만 말하고, 이 행들은 R5 라는 이름이 있다 | 범위 글과 미룸 표가 서로 어긋난다. 범위 변경은 재분해와 사용자 승인으로만 한다 | **물을 것** |
| **품질 게이트 담당자를 세션으로** 27-RC9 | `E2설계:530` → R5 · `docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md:45` → 그 로드맵 E4 | 앞은 사용자(2026-11-24 「뒤로 넘긴다 (권장)」). 뒤는 사용자 S33(확인 뒤 정한다)에서 나왔으나, 「품질 게이트 담당자도」 는 모델 메모가 넓힌 것이다(그 brief :340 「S10 의 라벨은 리뷰어만 말한다」) | 뒤가 더 늦지만(12-06) 앞을 바꾼다고 적은 글은 없다 | 미룬 이유(옆 로드맵이 그 파일을 고치는 중)는 지금 다시 재지 않았다 | **물을 것** |
| **E2 걸어 보기** 36-RC14 | `E2설계:412,437,538,760` | 재는 기준은 설계자(작성자 제안 21, :614). 목표 「장악」 은 사용자. 재기 전에 머지해도 된다는 것도 사용자(「의도다」, `CE/reviews/2026-12-01-E2-premerge-pr367.md:35`) | 재지 않기로 한 글은 없음. :760 「아직 재지 않음」 이 마지막 기록 | 받는 곳 E2 의 계획은 모두 머지돼 잴 주체가 없다. R5 범위에는 「재측정 비교」 가 있다 | **물을 것** |
| **넘김 확인** 27-RC17 | `SP/2026-10-17-epic-conductor-design.md:190` → `SD/references/conducting-step-6.md:8` | 설계자. 결정 기록(370–426행)에 이 문장의 사용자 답이 없다. 리뷰 참고 `b4c01ceb#r3.1`(:578)이 같은 구멍을 이미 짚었고, 처분은 못 찾음 | main 에서는 아니다. 열린 #507 이 `handoff-confirm` · `finish-check` · `unconfirmed_before` 를 더한다 | 안 선다. 계산은 받는 설계문서의 확인 줄만 읽어(`shared/settings/roadmap_model.py:836-840`) PR 본문의 줄은 닿지 않는다 | **에픽 설계에서 정함** — #507 머지 뒤 남은 틈만 |
| **「기다리는 질문」 절** 11-RC10 | `상태설계:138` · AC6 :345 | 설계자. :138 「그 절은 그대로 둔다(작성자 제안)」, :503 도 작성자 제안 목록에 넣는다 | 절을 걷는 결정은 없음. 의도 점검 질문을 이 절에 적던 쓰임은 그 기능과 함께 걷혔다(`SP/2026-11-30-qg-remove-intent-critic-design.md:96`) | 일부 선다. 뜻이 다른 두 절이다(미뤄 둔 질문의 본문 / 지금 띄운 질문). `control_plane.py:1517` 이 아직 옛 절을 읽는다 | **에픽 설계에서 정함** — 글에 「지금 묻는 질문」 을 더하는 것이 먼저. 걷기는 AC6 과 테스트 셋을 함께 바꾼다 |
| **검수 묶음** 11-RC1 | `E2설계:141` | 설계자(R2 넘김의 반영 :506) | 아니다. E5 가 「검수 묶음 줄」 을 맡음(`CE/roadmap.md:100`) | 안 선다. 실제 걸음 보기의 때와 다르다 | **에픽 설계에서 정함** — E5 와 맞춘다 |
| **통합 리뷰어를 띄우는 쪽** 11-RC2 | `E2설계:232,244,250` · :141 | 설계자(:244 「(작성자 제안)」, 제안 19). 머지 준비 담당자가 맡는 큰 틀은 사용자 「제안대로 가자」(:583) | 아니다 | 담당자 쪽은 선다. 리더 쪽 문장이 남은 것이다 | **에픽 설계에서 정함** — 담당자 쪽으로 맞추면 사용자 결정과도 맞다 |
| **옮김 대조 삭제** 11-RC15 · 31-RC2 · 31-RC7 · 34-RC7 | `E2설계:127` | 설계자 | 열린 #506 이 `relay-checker` 를 지운다. 지울 테스트 표는 사용자가 승인했다(2026-12-23, 조사 사본 prs/506.md:57) | #506 이 머지되면 대상이 없어진다 | **그대로 둠** — #506 머지를 기다린다. 머지되지 않으면 다시 연다 |
| 같은 뿌리 35-RC5 | `수리설계:211,247,381,462` | 설계자(계획 4 의 c3a · AC31 뒤 절반) | 위와 같음 | 위와 같음 | **에픽 설계에서 정함** — 머지 뒤 E4 계획 4 에서 c3a · AC31 의 그 절반 · 경로 예약을 뺀다 |
| **은퇴한 끄기 변수** 27-RC2 | `E2설계:137,280,283`(커밋된 로드맵은 고치지 않는다) | 설계자 | 정비 의도 기록 라운드 1 Q3(사용자): 지금 쓰는 글이 읽다가 틀리는 곳은 고친다 | 그 문장은 손 절차 · 낱말 얘기였고 끄기 변수 얘기가 아니다 | **에픽 설계에서 정함** — 도는 둘만 고치고 끝난 넷은 둔다 |
| **지휘자끼리 알림** 31-RC88 | `SP/2026-12-19-session-notice-delivery-design.md:97,100,101` | 내용은 사용자(brief 의 D 번호, 같은 문서 :126 · :129 · :133 의 「고친다(채택)」 등). 글자는 구현에 맡김(:93, :236) | 아니다. #492 로 간 것은 참고 넷(:338-341) | 선다 | **에픽 설계에서 정함** — 뜻을 그대로 두고 풀어 쓰는 것만. 뜻이 바뀌면 물을 것 |
| **다른 서버의 낡은 브랜치** 37-RC3 | `SP/2026-11-29-mail-retire-remote-spawn-design.md:337` | 설계자(계획 2 과제 4 리뷰). 결정 기록의 사용자 줄에 없음 | 아니다 | 반쯤 선다. ff 문장이 담당자 글 틀에 있다(`conductor-dispatch.md:156,171,199`). 뒤처진 브랜치는 맞춰지고, 갈라졌으면 담당자가 멈춰 보고한다. 「새 멈춤 조건이 든다」 는 약하다 — `conductor-remote.md:21` 이 이미 실패하면 멈춘다 | **에픽 설계에서 정함** — 만든 뒤 HEAD 한 번 보기 |
| **레포 없음 읽기** 37-RC8 | `SP/2026-12-09-hc-workspace-convention-design.md:111` | 사용자 — C4 ☑ confirmed(그 brief :189) | 앞 결정(2026-11-29 「멈추고 알리는게 맞아」)을 C4 가 뒤집었다. 그 뒤는 없음 | 선다. C4 는 「레포가 없으면」 이지 「접속이 안 되면」 이 아니다 | **에픽 설계에서 정함** — 접속 실패만 갈라내면 C4 와 맞다. 폴더가 아예 없는 경우는 계속 묻는다 |

**R5 행의 출처**
- 상태 브랜치 미룸 표에서 새로 올린 행의 받는 곳(R5 열하나 포함)은 사용자가 2026-11-21 「그래」 로 받아들였다(`상태설계:548`). 같은 줄이 「예약 밖 행은 그 에픽의 설계 전에 재분해로 넓힌다」 고도 적는다.
- 머지 준비 대조가 담당자 파일을 믿는 행도 사용자 답이다(2026-12-07 「길 3 …」, `E2설계:541`).
- 진입 검사에서 skill 이름 걷기는 작성자 제안이다(`E2설계:529`).
- 다른 서버 길의 여섯은 리더와 리뷰가 올렸다(`SP/2026-11-29-mail-retire-remote-spawn-design.md:332-337`).

### 앞단 · 첫 문서

| 묶음 · 항목 | 설계 문장 | 정한 사람과 근거 | 뒤집힘 | 이유가 지금 서는가 | 권함 |
|---|---|---|---|---|---|
| **옛 seed 진입 끊기** 14-RC7 | `D1208:286`(「둔다」) · AC12 :482 · :538 | 범위는 사용자(:84 · :741 — C 「새 꼴이 실제로 돈 뒤 seed 읽기를 걷는 이슈를 연다」). 둘 파일 목록은 설계자 | 아니다. #487 을 하는 것은 그 결정의 **이행**이다 | 조건은 찼다(아래 「옛 seed」) | **물을 것** — 다른 레포에 남은 옛 seed 는 레포로 알 수 없다 |
| **옛 seed 뒤따르는 걷기** 06-RC18 = 13-RC6 = 21-RC15 · 21-RC16 · 09-RC13 뒤 절반 | 위와 같음 | 위와 같음 | 위와 같음 | 위와 같음 | **에픽 설계에서 정함** — 14-RC7 의 답을 따른다. 09-RC13 앞 절반(기록 갈래를 기본으로 · 「framing」 이름)은 먼저 할 수 있다 |
| **framing 원장 인자** 19-RC2 | `SP/2026-08-23-request-framing-design.md:519` | 알 수 없음(정한 사람 표시를 못 찾음) | D1208 뒤 의도 맞추기가 seed 를 만들지 않는다 | 안 선다. `SD` 안에서 `--ledger-key` 를 쓰는 곳은 그 스크립트와 자기 테스트뿐이다 | **에픽 설계에서 정함** — seed 답과 따로 걷을 수 있다 |
| **진입 검사 실패를 끔으로** 10-RC2 | `HR:213-218,477` | 설계자 — :536 「오케스트레이터가 정하고 사용자에게 알린 것」 아래 :546 | 직접 뒤집은 글은 못 찾음. 끄기 변수는 뒤에 은퇴했다(`SD/CHANGELOG.md:685,691,699`). `SP/2026-10-09-skill-only-surface-design.md:269` AC3 은 펜스를 「유지」 한다 | 안 선다. 이유가 「끈 스위치를 무시할 위험」 인데 `review_entry.py` 는 이제 은퇴 알림만 내고 「리뷰는 늘 진행된다」 고 적는다 | **에픽 설계에서 정함** — 진행 + 사유 알림으로. 자리는 spec-review SKILL.md:61,68,82,88,109 와 `SD/README.md:154` |
| **원칙 번호** 02-RC8 · 08-RC3 | `SP/2026-10-08-plain-language-output-design.md:330`(「Principles Instantiated」 절 유지) | 알 수 없음(결정 기록 B1–B10 을 열지 않음) | S4(사용자 2026-12-23 「번호를 걷는다」)가 더 늦다 | 절 이름은 두고 번호만 걷으면 부딪히지 않는다 | **에픽 설계에서 정함** — OQ5 로 이미 해결 |
| 20-RC5 | `SP/2026-11-16-raw-source-canon-design.md:205` | 설계자(사용자 결정 B5 는 :206 의 문장에만 붙는다) | 위와 같음 | 보호하는 뜻은 선다 | **에픽 설계에서 정함** — 「Law 1·2·3」 을 뜻으로 풀고 보호 규칙은 그대로. 리뷰어 프로필이라 보안 리뷰 대상 |
| **의도 맞추기 워크트리 절** 09-RC2 · 09-RC22 | `D1208:122` · `SP/2026-12-15-branch-safe-handoff-design.md:57,186` | 글자를 두는 것은 설계자. 같은 방식으로 가는 것은 사용자(「intent sync처럼 가자」, 뒤 문서 :41) | 아니다 | 흐름은 선다. 글자를 못 고칠 이유는 없다 | **에픽 설계에서 정함** — 질문과 승낙 절차는 바꾸지 않는다 |
| **압축 세 물음** 09-RC9 | `SP/2026-10-15-distill-distortion-devices-design.md:259` AC2 | 원칙은 사용자(B1 「깎은 것을 공시 · 되살리기 (권장)」, :318). 문장은 설계자(:90) | D1208 뒤 seed 를 만들지 않는다 | 안 선다. 「표」 는 옛 seed 의 audit 표다(`SD/references/compression.md:15-21`) | **에픽 설계에서 정함** — 표만 지우지 말고 「덜어 낸 것을 보인다」 는 B1 의 자리를 brief 쪽으로 잇는다 |
| **건너뜀 규칙의 겹침** 09-RC24 | `SP/2026-11-15-front-stage-exit-design.md:185` AC9 | 설계자. 건너뛰기를 허용하는 방향은 사용자(:24) | 아니다. skill-size 로드맵 E3 이 같은 파일을 나눈다 | 겹쳐 적을 이유는 못 찾음 | **에픽 설계에서 정함** — E3 과 순서를 맞춘다 |
| **리뷰 SKILL 둘의 겹침** 10-RC6 | `docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md:45-46` | 설계자(로드맵 전체에 사용자 「승인」) | 아니다 | 선다. 그 E4 가 「겹치는 설명 합치기」 를 맡고, 다른 머지 셋(E9 · E10 · single-spec E1)을 기다린다 | **그대로 둠** — 그 E4 의 일 |
| **넘김 지시 전문 핀** 21-RC24 | `SP/2026-12-15-spec-review-roadmap-approval-line-design.md:66` · `SP/2026-12-10-drop-writing-guideline-design.md:180` | 설계자(앞 문서의 사용자 「그래」 는 team 형식을 뺀 것에만 붙는다) | OQ8 이 더 늦다(겹치는 것은 표로 승인받아 지운다) | 핀의 이유(뒤집는 문장이 끼는 것을 잡는다)는 선다 | **에픽 설계에서 정함** — 핀은 남기고 겹치는 조각만 OQ8 표에 올린다 |
| **release 이름 질문** 03-RC4 | `docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/a5-qg.md:59` | 설계자(조사 agent 의 재고표 — 승인된 결정이 아님) | 12-21 재조사도 「줄임」 그대로(`inventory/refresh-2026-12-21/E11.md:66`) | 안 선다. 「동작은 남김」 인데 답을 쓰는 동작이 없다 | **에픽 설계에서 정함** — 답을 쓰게 하거나 질문을 뺀다. 사용자가 보는 질문이 바뀌니 설계 대화에서 한 번 보인다 |

**옛 seed — 조건과 남은 곳**
- 새 꼴(`type: intent-record`)로 시작한 컨텍스트 쌓기가 둘 있다. skill-size-compaction 은 로드맵까지 머지됐고(102c727b7), stale-drift-cleanup 은 진행 중이다.
- 이 레포의 `intent-seed` 여덟은 모두 이미 쓰였다. 대응하는 상태 파일의 `seed:` 가 하나씩 가리킨다.
- 받는 길은 아직 산다: `SD/skills/context-build/SKILL.md:60,70,75,610` · `references/seed-input.md` · `references/finishing.md:87`.
- 다른 기능도 seed 모듈에 기댄다. `raw_source.py` · `record_source.py` · `build_brief_bundle.py` · `check_verbatim_coverage.py` · `team_write.py` 가 `seed_review_log` 를 import 한다. 그래서 모듈을 통째로 지울 수 없고, 쓰이지 않는 명령만 걷을 수 있다.

## ② 센 수

- 권함: 물을 것 7 · 에픽 설계에서 정함 25 · 그대로 둠 5 = 37
  - 물을 것: 34-RC15 · 35-RC1 · 36-RC12 · 37-RC1 · 27-RC9 · 36-RC14 · 14-RC7
  - 그대로 둠: 11-RC15 · 31-RC2 · 31-RC7 · 34-RC7 · 10-RC6
- 정한 사람: 사용자 3 · 섞임 10 · 설계자 21 · 알 수 없음 3 = 37
  - 사용자: 27-RC9 · 37-RC8 · 31-RC88(내용)
  - 섞임(고른 방향은 사용자, 부딪히는 문장은 설계자): 35-RC1 · 36-RC12 · 06-RC18 · 13-RC6 · 14-RC7 · 21-RC15 · 21-RC16 · 09-RC13 · 09-RC9 · 09-RC22
  - 알 수 없음: 02-RC8 · 08-RC3 · 19-RC2
- 더 늦은 결정이 이미 답을 준 것: 원칙 번호 셋(S4) · 27-RC2(Q3) · 21-RC24(OQ8)

## ③ 사용자에게 물을 것 (넷)

1. **R5 범위**(34-RC15 · 35-RC1 · 36-RC12 · 37-RC1) — 여러 설계가 R5 로 보낸 작은 수리를 누가 하나.
   - 가. R5 범위를 재분해로 넓힌다. 2026-11-21 에 받아들인 처분(`상태설계:548`)과 맞다. R5 는 E1–E6 이 다 끝나야 시작하므로 늦다.
   - 나. 이 정비 로드맵이 지금 고칠 수 있는 것을 받고, 옛 형식 이전에 매인 행만 R5 에 둔다. 빠르지만 지휘 스크립트를 고치는 E4 · E5 와 파일이 겹친다.
   - 다. GitHub 이슈로 옮기고 R5 표에서 뺀다.
2. **품질 게이트 담당자를 세션으로 옮길지**(27-RC9) — 두 로드맵 중 어디서 정하나.
   - 가. artifact-dashboard E4. 리뷰어를 옮길지와 함께 정한다. 더 늦은 결정 S33 과 같은 자리다.
   - 나. 지휘 맥락 경제 R5(2026-11-24 의 답 그대로).
   - 어느 쪽이든 다른 쪽 줄에는 맡은 로드맵을 적는다.
3. **E2 의 걸어 보기**(36-RC14: AC18 · AC20 · AC35 · AC36) — 비우고 이은 리더가 지휘를 장악하는지 재는 일을 어떻게 하나.
   - 가. R5 의 「재측정 비교」 에 올린다.
   - 나. 지금 새 세션에서 한 번 잰다.
   - 다. 재지 않기로 하고 그렇게 적어 닫는다.
4. **옛 seed 진입**(14-RC7. 나머지 seed 항목이 이 답을 따른다) — 이 레포의 조건은 찼는데 지금 끊나.
   - 가. 지금 끊는다. 다른 레포에 아직 넘기지 않은 옛 seed 가 있으면 새 판에서 이어지지 않는다.
   - 나. 진입은 두고 쓰이지 않는 명령과 글만 걷는다.
   - 다. 한 판 동안 알린 뒤 끊는다.

## ④ repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md"
    anchor: "진입 검사 실패는 끔으로(fail-closed)"
    line: 546
    claim: "진입 검사 실패를 끔으로 친 것은 오케스트레이터가 정하고 사용자에게 알린 항목이다. 든 이유는 끈 스위치를 무시할 위험이다."
    touches: []
    decides: [OQ6]
    kind: 갈라짐
    harm: 중간
    evidence: "536행 머리 「오케스트레이터가 정하고 사용자에게 알린 것」 아래의 행이다"
    fix: "검사 실패면 사유를 알리고 리뷰를 진행한다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/scripts/review_entry.py"
    anchor: "정상 실행은 항상 rc 0 이고 리뷰는 늘 진행된다"
    claim: "이 스크립트는 은퇴 알림만 내고 끄는 판정이 없다. 실패를 끔으로 치는 이유였던 스위치가 사라졌는데 spec-review SKILL.md:109 와 README:154 는 여전히 끔으로 친다."
    touches: []
    decides: [OQ6]
    kind: 죽은것
    harm: 중간
    evidence: "SD/CHANGELOG.md:685,691,699 가 끄기 변수와 review-entry 토큰의 은퇴를 적는다"
    fix: "RC1 과 함께 SKILL 펜스 · README · 테스트를 맞춘다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "shared/settings/roadmap_model.py"
    anchor: "def handoff_rows"
    line: 836
    claim: "넘김은 받는 에픽 설계문서의 지휘 기록에 확인 줄이 있을 때만 「확인됨」 이다. 걸음 6 이 이미 머지된 에픽의 확인을 PR 본문에 적게 해 계산이 읽지 못한다."
    touches: []
    decides: [OQ6]
    kind: 갈라짐
    harm: 중간
    evidence: "SD/references/conducting-step-6.md:8 · SP/2026-10-17-epic-conductor-design.md:578 의 리뷰 참고 b4c01ceb#r3.1"
    fix: "#507 머지 뒤 handoff-confirm 이 추적 문서에 쓰는지 보고 남은 틈만 고친다"
    size: 작음
    held_by: "PR #507(부분)"
    확신: 높음
  - id: RC4
    path: "docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md"
    anchor: "그 절은 그대로 둔다(작성자 제안)"
    line: 138
    claim: "옛 「기다리는 질문」 절을 두는 것은 작성자 제안이고 사용자 결정이 아니다. 그 절은 미뤄 둔 질문의 본문을 싣는, 뜻이 다른 절이다."
    touches: []
    decides: [OQ6]
    kind: 갈라짐
    harm: 중간
    evidence: "503행이 「지금 묻는 질문」 절을 작성자 제안에 넣는다. control_plane.py:1517 이 옛 절을 읽는다"
    fix: "걸음 2 글에 「지금 묻는 질문」 을 더한다. 옛 절을 걷을지는 에픽 설계가 정한다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC5
    path: "docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md"
    anchor: "미룸 표의 받는 곳은 지휘자 제안대로 둔다"
    line: 548
    claim: "새 미룸 행 열넷(R5 열하나)의 받는 곳과, 예약 밖 행은 그 에픽의 설계 전에 재분해로 넓힌다는 것을 사용자가 2026-11-21 「그래」 로 받아들였다."
    touches: []
    decides: [OQ7]
    kind: 갈라짐
    harm: 중간
    evidence: "같은 줄 끝 「사용자 「그래」(물은 것 — … 「제안대로」 권장 …)」"
    fix: "물을 것 1 의 답대로 R5 범위와 맞춘다"
    size: 작음
    held_by: "CE R5(범위 글에 없음)"
    확신: 높음
  - id: RC6
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "안 한다: 새 기능 · 현황 · 감시 mod"
    line: 138
    claim: "R5 의 「새 기능」 제외에는 사용자 인용이 없다. 인용 「R4는 일단 빼자」 는 mod 에만 붙는다."
    touches: []
    decides: [OQ7]
    kind: 갈라짐
    harm: 중간
    evidence: "RC5 의 결정과 어긋난다. 142행 경로 예약에는 이미 없는 conductor_mail.py 가 있다"
    fix: "재분해로 범위와 예약을 고친다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC7
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "품질 게이트 담당자를 세션으로"
    line: 530
    claim: "이 일은 사용자가 2026-11-24 「뒤로 넘긴다 (권장)」 로 미뤘고 표의 받는 곳은 R5 다."
    touches: []
    decides: [OQ7]
    kind: 중복
    harm: 중간
    evidence: "RC8 과 같은 일이다"
    fix: "물을 것 2 의 답대로 한쪽으로 정한다"
    size: 한줄
    held_by: "CE R5 · artifact-dashboard E4"
    확신: 높음
  - id: RC8
    path: "docs/superpowers/intent/2026-12-06-artifact-dashboard-brief-context.md"
    anchor: "S10 의 라벨은 리뷰어만 말한다"
    line: 340
    claim: "더 늦은 로드맵의 E4 도 품질 게이트 담당자를 범위에 넣었다. 사용자가 고른 S33 은 리뷰어에 대한 것이고 담당자까지 넓힌 것은 모델 메모다."
    touches: []
    decides: [OQ7]
    kind: 중복
    harm: 중간
    evidence: "그 로드맵 roadmap.md:45 「품질 게이트 담당자도 함께」"
    fix: "RC7 과 같다"
    size: 한줄
    held_by: "artifact-dashboard E4"
    확신: 높음
  - id: RC9
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/reviews/2026-12-01-E2-premerge-pr367.md"
    anchor: "- 답: 의도다"
    line: 35
    claim: "사용자는 걸어 보기를 재기 전에 계획 2 를 머지해도 된다고 답했다. 재지 않기로 한 것은 아니다."
    touches: []
    decides: [OQ7]
    kind: 공허
    harm: 중간
    evidence: "E2설계:538 · :760 「머지 뒤 새 세션에서 잰다(아직 재지 않음)」"
    fix: "물을 것 3 의 답대로 받는 곳을 옮기거나 닫는다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "docs/superpowers/specs/2026-11-29-mail-retire-remote-spawn-design.md"
    anchor: "담당자의 ff 맞추기가 메운다"
    line: 337
    claim: "그 서버의 낡은 로컬 브랜치 문제를 R5 로 미룬 것은 리뷰 뒤 리더의 판단이고 사용자 줄에 없다. 뒤처진 브랜치는 담당자 글의 ff 로 맞춰지고, 갈라졌으면 담당자가 멈춘다."
    touches: []
    decides: [OQ7]
    kind: 갈라짐
    harm: 낮음
    evidence: "SD/references/conductor-dispatch.md:156,171,199 · conductor-remote.md:21,27,30"
    fix: "worktree 를 만든 뒤 HEAD 가 확인한 커밋인지 본다"
    size: 한줄
    held_by: "CE R5(범위 글에 없음)"
    확신: 중간
  - id: RC11
    path: "docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.md"
    anchor: "confirmed **C4**"
    line: 189
    claim: "다른 기계에 레포가 없으면 받아 올지 한 번 묻는 것은 사용자가 확정했다. 접속 실패를 같은 길로 보내라는 뜻은 없다."
    touches: []
    decides: [OQ6]
    kind: 갈라짐
    harm: 중간
    evidence: "conductor-remote.md:24 는 「레포가 아니면(명령이 실패하면)」 으로 모든 실패를 묶는다"
    fix: "접속 실패를 갈라 사유를 알리고 멈춘다. 폴더가 없는 경우는 계속 묻는다"
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md"
    anchor: "사용자가 C 를 골랐다(2026-12-08)"
    line: 84
    claim: "새 꼴이 실제로 돈 뒤 seed 읽기를 걷는 이슈를 여는 것이 사용자 선택이다. #487 을 하는 것은 그 결정의 이행이고, 286행의 「둔다」 는 그때 범위의 설계자 목록이다."
    touches: []
    decides: [OQ6, OQ7]
    kind: 죽은것
    harm: 중간
    evidence: "새 꼴로 시작한 일 둘. 이 레포의 intent-seed 여덟은 모두 쓰였다"
    fix: "물을 것 4 의 답을 받고 #487 을 이 로드맵에서 한다"
    size: 큼
    held_by: "이슈 #487"
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/scripts/brief_review_state.py"
    anchor: "LEDGER_KEYS = (KEY_DEGRADE, \"framing_degradations\")"
    line: 45
    claim: "framing 원장 인자를 쓰는 곳은 플러그인 안에서 이 스크립트와 자기 테스트뿐이다."
    touches: []
    decides: [OQ8]
    kind: 죽은것
    harm: 낮음
    evidence: "SD 전체에서 ledger-key · framing_degradations 를 찾으면 스크립트 · 테스트 · CHANGELOG 만 나온다"
    fix: "인자와 suppression 축을 걷고, 지울 테스트는 OQ8 표에 올린다"
    size: 작음
    held_by: "없음"
    확신: 중간
  - id: RC14
    path: "plugins/spec-distill/references/compression.md"
    anchor: "## 덜어 낸 것은 표에 남는다"
    line: 15
    claim: "세 물음이 말하는 「표」 는 옛 seed 의 audit 표다. 지금 의도 맞추기는 seed 를 만들지 않아 그 표도 새로 생기지 않는다."
    touches: []
    decides: [OQ6]
    kind: 죽은것
    harm: 중간
    evidence: "44-47행의 「빼면 표에 남긴다」 셋. SP/2026-10-15-distill-distortion-devices-design.md:318 B1 은 사용자 결정이다"
    fix: "덜어 낸 것을 보이는 지금의 자리로 문장을 바꾸고 test_distortion_devices.sh:17-20 을 맞춘다"
    size: 작음
    held_by: "없음"
    확신: 높음
unanswered: "다른 레포에 아직 넘기지 않은 옛 seed 가 있는지, #507 이 넘김 확인을 어느 추적 문서에 쓰는지, 미룸 표 R5 행 가운데 어느 것이 옛 형식 이전에 매여 있는지는 이 트리로 답하지 못한다."
```

## ⑤ 못 본 것

- #506 · #507 의 diff 가 이 트리에 없어 조사 사본(prs/506.md · 507.md)의 본문만 읽었다. #507 이 27-RC17 을 다 푸는지는 확인하지 못했다.
- E2설계 750–790행은 찾기로 일부만 봤다. 걸어 보기 기록이 다른 자리에 있는지도 전부 훑지 않았다.
- `SP/2026-10-08-plain-language-output-design.md` 의 결정 기록 B1–B10 과 skill-only-surface AC3 의 정한 사람은 열지 않았다.
- `SP/2026-11-18-official-switches-state-design.md` 는 진입 검사를 말하는 줄만 봤다. 거기서 실패 처리를 다시 정한 글은 찾지 못했다.
- `hc exec` 이 접속 실패와 폴더 없음에서 각각 무엇을 내는지는 돌려 봐야 안다(37-RC8 을 고칠 때 필요하다).
- 옮김 대조 묶음과 10-RC6 의 「그대로 둠」 은 #506 과 skill-size E4 가 실제로 머지된다는 전제다.
~~~~

### 조사 57 — repo-researcher · R4 · 묶음 10
~~~~
# 원칙 번호 인용 전수 조사

뿌리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이다. 아래 경로는 모두 이 뿌리 기준이다.
줄임: SD = `plugins/spec-distill`, QG = `plugins/quality-gates`, PI = `plugins/project-init`.
Grep 과 Read 만 썼다. 테스트는 하나도 돌리지 않았다. 「붉어진다」 는 단언 글을 읽고 낸 추론이다.
수는 맞은 **줄** 수다. 한 줄에 번호가 여럿이어도 1로 센다.

## 먼저 알 것
- 산 파일의 인용은 **455줄, 123파일**이다. 테스트가 아닌 글이 286줄, 테스트가 169줄이다.
- 번호 글자를 실제로 무는 테스트는 **29자리, 21파일**이다. 코드 이름 `P21_PLACEHOLDER_RE` 만 무는 자리는 따로 6곳이다.
- 원칙 번호 자체를 금지하는 테스트는 없다. 반대로 `SD/tests/test_stage_prose_trim.sh:85–86` 은 번호가 **남아 있어야** 통과한다.
- 플러그인을 넘나들며 번호를 무는 테스트는 둘이다. QG 의 `test_governance_no_capability_caps.sh:144` 는 SD README 를, shared 의 `test_writer_trust_notice.sh` 도 SD README 를 문다.
- 앞선 설계 하나가 「철학 번호는 남긴다」 고 적었다(`docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md:221`, `:371` AC30). OQ5 가 이것을 뒤집으니 새 설계에 밝혀야 한다.

## ① 부류별 수

테스트가 아닌 글(줄마다 부류 하나):

| 영역 | 파일 | 줄 | 뜻 없는 인용 | 번호가 뜻을 진 것 | 식별자 | 보안 보호 줄 |
|---|---|---|---|---|---|---|
| SD README | 1 | 68 | 54 | 4 | 5 | 5 |
| SD 그 밖 | 32 | 97 | 46 | 12 | 23 | 16 |
| QG README | 1 | 33 | 23 | 5 | 0 | 5 |
| QG 그 밖 | 12 | 46 | 16 | 7 | 20 | 3 |
| PI | 2 | 9 | 3 | 5 | 1 | 0 |
| shared | 10 | 28 | 18 | 1 | 7 | 2 |
| docs | 2 | 4 | 1 | 3 | 0 | 0 |
| `.gitignore` | 1 | 1 | 0 | 1 | 0 | 0 |
| 합 | 61 | 286 | 161 | 38 | 56 | 31 |

- 「식별자」 에는 테스트가 글자로 무는 불릿 머리도 넣었다.
- 이 가름은 내 판단이다. 특히 「뜻 없는 인용」 과 「뜻을 진 것」 의 경계가 그렇다.

테스트:

| 영역 | 파일 | 줄 |
|---|---|---|
| SD/tests | 35 | 111 |
| QG/tests | 22 | 37 |
| PI/tests | 1 | 4 |
| shared/tests | 4 | 17 |

- 무는 자리를 뺀 나머지는 주석, 통과 · 실패 메시지, 변수 이름이다.
- shared 17줄 가운데 셋은 원칙 인용이 아니다. `test_charter_citations.sh:239–240` 은 정규식을 설명하는 예문이고, `fixtures/hookprobe/MEASUREMENT.md:32` 는 측정 기록이다.

0건인 곳: `CLAUDE.md`, 루트 `README.md`, `tools/`, `.github/`, `.claude-plugin/`.

번호 없이 이름만 부르는 자리:
- SD README:67 · 69 · 71 · 124 · 146
- QG README:5 · 7 · 31 · 33 · 225
- PI README:119
- `docs/plugin-authoring.md:11` 은 「Principles Instantiated」 절을 필수라고 적는다.
- `shared/entry/check_invocation_surface.py:78` 은 없는 폴더 `docs/philosophy/` 를 훑는다. `shared/tests/test_invocation_surface.sh:170–171` 이 그 자리를 시험한다.

걸러 낸 다른 뜻:

| 부류 | 줄 수 |
|---|---|
| QG 준비 단계 P0–P3(셸 변수 포함) | 약 188 |
| QG 게시 요구 P1–P7(`SKILL.md:1635` 의 `P7` 포함) | 약 36 |
| QG 계획 · 결정 번호 | 7 |
| SD 전제 · 에픽 · 계획 번호(테스트 아닌 글) | 11 |
| SD tests 의 로드맵 · 전제 · 케이스 번호 | 약 233 |
| shared 의 계획 번호(웹 스위치 요구 `P11` 포함) | 28 |

지난 기록 3줄도 뺐다. `docs/qg-intent-answers/20261130T154505Z-94ffc42f1aa9.md` 2줄과 `docs/removed-tests.md:232` 다.

## ② 번호를 무는 테스트

번호만 걷으면 모두 붉어진다.

| 자리 | 무는 글자 | 읽는 글 |
|---|---|---|
| QG/tests/test_security_reviewer_persona.sh:140 | `would create an exfiltration channel \(P21\)` | QG/agents/security-reviewer.md:66 |
| QG/tests/test_code_recritic_frontmatter.sh:83 | `파일을 고치지 않는다(Law 2).` | QG/agents/code-recritic.md:8 |
| QG/tests/test_v_requirements.sh:80 | V9 색인 줄 전체(`… · Law 2 \|`) | QG/skills/quality-pipeline/SKILL.md:1660 |
| 같은 파일:82 | `**R1 (Law 2):**` (:83 이 붉고, :85 부재 단언은 공허해진다) | 같은 SKILL:1626 |
| QG/tests/test_governance_no_capability_caps.sh:144 | `**Law 1 (Clarity Before Code)**` | **SD** README:73 |
| PI/tests/test_command_contract.py:337 · 470 · 497 | `#### Law 1 구조적 게이트` (`section()` 은 표지가 딱 하나가 아니면 예외를 낸다) | PI/skills/project-init/SKILL.md:180 |
| SD/tests/test_stage_prose_trim.sh:85–86 | P17 · P21 · P23 중 하나가 남아 있음 | 앞단 다섯 파일 |
| SD/tests/test_brief_review_meta.sh:18 | `Law 2` | SD README 의 Principles 절 |
| SD/tests/test_readme_sync.sh:132 (→153–162) | `**AP9 (Subagent spray)**` | SD README:151 |
| 같은 파일:175 | `^- \*\*Law 2` 불릿 | SD README:90 |
| SD/tests/test_brief_review_ng3.sh:58 | `Law 2 (분리 리뷰\|separated review).*` | SD/scripts/check_brief.py:20 |
| SD/tests/test_distortion_devices.sh:64 | `Law 1·2·3 과 kill switch 는 …` | 프로필 brief.md:74, design-doc.md:91 |
| SD/tests/test_overdesign_rubric.sh:330 | `Law 1·2·3` | 같은 두 프로필 |
| SD/tests/test_raw_source_profiles.sh:76 (→102, 변이 138) | 보호 문장 전체 | brief.md:74 |
| SD/tests/test_decompose_surface.sh:225 (→226 · 227) | `## 재결정 규약 (P23)` | SD/references/proceed-gate.md:134 |
| SD/tests/test_end_gates.sh:104 (→105 · 106) | `- **AP2 polite-stop 금지**` | finishing.md:702 |
| SD/tests/test_request_framing_entry.sh:154 (→155 · 156) | `- **polite stop 금지 (AP2)**` | intent-sync/SKILL.md:357 |
| SD/tests/test_review_handoff_order.sh:357 | `**polite stop 금지 (AP2)**` | spec-review/SKILL.md:786 |
| SD/tests/test_check_verbatim_coverage.sh:89 · 255 · 689, 변이 앵커 315 | 출력의 `P21 placeholder 관여(…)` / `P21` | check_verbatim_coverage.py:535 |
| SD/tests/test_brief_no_statement_cap.sh:65 | `# 모델이 쓴 요약. P21 secret placeholder 치환` (등호로 견줌) | SD/templates/interview-brief-template.md:22 |
| SD/tests/test_interview_state_flow.sh:299 | `P21 secret placeholder 치환을 적용한 뒤 그대로 적는다` | context-build/references/state-file.md:33 |
| SD/tests/test_roadmap_status.sh:2151 (→2152) | 한계 절에서 `P21` 이 든 줄의 위치 | SD README:435 |
| shared/tests/test_writer_trust_notice.sh:96 · 97 | 한계 불릿 두 줄 전체 `(P21)` · `(P14)` | **SD** README:435 · 436 |

`P21_PLACEHOLDER_RE` 이름을 바꿀 때만 붉어지는 자리(6곳):
- SD/tests/test_check_verbatim_coverage.sh:128 · 143
- SD/tests/test_brief_body.py:616
- SD/tests/test_framing_raw_source.sh:59
- SD/tests/grammar_vs_markdown_it_check.py:423 · 427

### 번호가 없어야 통과하는 테스트

| 자리 | 없어야 하는 글자 | 걷은 뒤 |
|---|---|---|
| PI/tests/test_command_contract.py:489 | `abort(Law 1 게이트 실패)` | 공허해진다. 뜻 낱말로 바꾼다 |
| SD/tests/test_brief_review_ng3.sh:37 | 별칭 `design doc만 Law 2` | 공허해진다. 뜻 낱말로 바꾼다 |
| shared/tests/test_writer_trust_notice.sh:100 · 101 (→106) | 번호가 든 불릿 머리 둘이 `### Principles 흡수` 에 없음 | 머리 글자를 README 와 함께 바꾸지 않으면 공허해진다 |

`test_stage_prose_trim.sh:46–52` 의 금지 정규식은 설계 번호만 막고 P · AP · Law 는 살아 있는 것으로 친다. 번호가 다시 들어오는 것을 막으려면 이 자리를 뒤집는 것이 가장 가깝다.

### 앞선 목록 바로잡기
앞선 목록에 있으나 번호를 물지 않는 것(주석 · 메시지 · 변수 이름뿐):
- SD/tests: test_proceed_gate_adopters.sh:177–207, test_rereview_cap_consistency.sh, test_readme_sync.sh:42–59, test_conducting_interview_stage.sh:284 · 1044 · 1301, test_brief_review_entry.sh:279–286
- QG/tests: test_v_requirements.sh:152, test_plain_field_path.sh:38–40

앞선 목록 어디에도 없던 것:
- 무는 테스트: test_brief_no_statement_cap.sh:65, test_interview_state_flow.sh:299, test_check_verbatim_coverage.sh:128 · 143 · 315 · 689, test_brief_body.py:616, test_framing_raw_source.sh:59, grammar_vs_markdown_it_check.py:423 · 427, test_writer_trust_notice.sh:97 · 100 · 101
- 부재 쪽: PI test_command_contract.py:489
- 글과 코드: `.gitignore`:216, QG/scripts/angles.py:193 · 201, resolve-topic.sh:121 · 178 · 212, artifact_branch_guard.sh:44, artifact_max_rounds.sh:13, shared/codex/codex_findings_to_yaml.py:393, shared/codex/prompt-preamble.md:14

## ③ 고칠 글 전수 표

### 번호가 뜻을 진 것 (38줄)

| 자리 | 지금 | 권하는 말 |
|---|---|---|
| SD steelman.md:140 · 142 · 143 | `Law 2 경계`, `Law 2 분리 메커니즘`, `Law 1급 skepticism 의례` | 「분리 리뷰 경계」, 「쓰는 쪽과 리뷰하는 쪽을 나누는 장치」, 「방향을 먼저 분명히 하는 의심 단계」. :142 의 「오직 design doc」 은 사실과 다르다. brief 도 분리 리뷰를 받는다(finishing.md:224–226) |
| SD check_brief.py:10 · 19 · 289 · 321 · 435 | `Law 1` 게이트 / 종료 판정 | 「구조 게이트」, 「컨텍스트 쌓기 종료 판정」 |
| SD check_brief.py:20 | `Law 2 분리 리뷰` | 「분리 리뷰」 (ng3:58 과 함께) |
| SD context-build/SKILL.md:9 · 122, finishing.md:226 | `Law 1 구조 게이트` / 자기검사 | 「구조 게이트」 / 「구조 자기검사」 |
| SD README:79 · 129 · 135 · 149 | `철학 P13`, `P2 … 위 Law 1`, `(Law 3)`, `게이트 P17 우회` | 「훅은 집행, skill 은 능력」, 「코드보다 방향 먼저」, 「배운 것을 쌓는다」, 「사용자가 정하는 게이트를 우회」 |
| QG quality-pipeline/SKILL.md:51 · 1626 · 1660 | `Law 2 (Writer ≠ Reviewer)`, `R1 (Law 2)`, 색인 `Law 2` | 「쓰는 쪽과 리뷰하는 쪽을 나눈다」, 색인은 `Rules R1` |
| 같은 SKILL:603 | `P11(cross-model adversarial)을 코드로 집행 … 철학이` | 「다른 모델의 교차 검토를 코드로 집행하는 장치」. 「철학이 … 명시한다」 는 가리킬 문서가 없다 |
| QG artifact-critique/SKILL.md:48 · 377 | `(Law 2)` | 「쓰는 쪽은 리뷰하지 않는다」 |
| QG angles.py:193 | `Law 2` 검사 | 「저자와 리뷰어 분리 검사」 |
| QG README:10 · 36 · 40 · 61 · 224 | `Law 2 구멍`, `Law 1=… P18=…`(번호가 칸 이름), `아래 P4 줄` 둘, `P22 anti-corollary` | 칸마다 뜻 이름을 쓰고, 「아래 P4 줄」 은 「아래 e2e 걷기 줄」 로 |
| PI SKILL.md:88 · 136 · 173 · 252 · 269 | `Law 1 게이트` | 「필수 항목 게이트」 (제목 :180 과 함께) |
| shared/codex/codex_findings_to_yaml.py:393 | `(Law 3)` | 「같은 실수를 락으로 남긴다」 |
| docs/plugin-authoring.md:25 · 33 · 34 | `P8(Determinism Economy) 위반`, `Laws 1–2`, `Law 3` 를 embody | 「모델이 고를 일을 하니스가 정하는 것이다」, 「쓰는 쪽과 리뷰하는 쪽을 나눈다」, 「배운 것을 규칙으로 쌓는다」. :33 의 `agents/, references/, scripts/, skills/` 구절은 QG governance 테스트:159 가 무니 남긴다 |
| .gitignore:216 | `what makes Law 2 physical` | `what physically keeps reviewers from writing` |

### 식별자 (56줄)

| 이름이나 글 | 자리 | 함께 바꿀 곳 |
|---|---|---|
| `P21_PREAMBLE_PATH`, `P21_MARKER_RE`, `load_p21_preamble` | shared/codex/codex_prompt_common.py:12 · 40 · 41 · 65 · 66 | 물리 사본 둘(QG · SD `scripts/codex_prompt_common.py`:13 · 41 · 42 · 66 · 67), QG 빌더 둘 |
| 자리표 `{{P21_PREAMBLE}}` 와 오류 줄 「P21 프리앰블을 읽을 수 없다 / 비어 있다」 | build_artifact_codex_prompt.py:23 · 53 · 90 · 93 · 99 · 103, build_codex_prompt.py:42 · 69 · 155 · 158 · 174 · 183 | 이 이름을 무는 테스트 0건 |
| `P21_PLACEHOLDER_RE` | shared/settings/brief_body.py:467 · 483, SD check_verbatim_coverage.py:110 · 521 · 522, seed_body.py:24 · 40 · 170 | ② 의 이름 테스트 6곳 |
| 출력 「P21 placeholder 관여」 | check_verbatim_coverage.py:535 | 같은 이름의 테스트:89 · 255 · 315 · 689 |
| 출력 「Law 2 위반이다 (AC10a)」 | QG angles.py:201 | 무는 테스트 없음 |
| 화면 줄 「… (Law 1)」 | SD reviewing-brief/SKILL.md:234 | 무는 테스트 없음 |
| 제목 | proceed-gate.md:109 · 134, intent-sync:366, context-build SKILL:561 · 594, steelman.md:1, finishing.md:224, artifact-critique:444, PI SKILL:180, SD README:71 | proceed-gate:134 와 PI:180 만 번호째 물린다. 나머지는 앞부분만 물리거나 물리지 않는다 |
| 물리는 불릿 머리와 문장 | finishing:702, intent-sync:357, spec-review:786, code-recritic.md:8, SD README:73 · 90 · 151 · 436 | ② 의 짝 |

코드 이름은 그대로 둬도 동작에 해가 없다. 「번호를 걷는다」 에 코드 이름이 드는지는 호출자가 정할 일이다.

### 보안 보호 줄 (31줄)

| 자리 | 권하는 글 | 보호가 줄지 않는 까닭 |
|---|---|---|
| 프로필 brief.md:74, design-doc.md:91 「Law 1·2·3 과 kill switch 는 어떤 모드에서도 안 자른다.」 | 「방향을 먼저 분명히 하는 단계 · 쓰는 쪽과 리뷰하는 쪽의 분리 · 배운 것을 남겨 쌓는 장치 · kill switch 는 어떤 모드에서도 안 자른다.」 | 세 Law 의 이름(Clarity Before Code, Writer ≠ Reviewer, Compounding)이 하나씩 대응한다. 뒤 구절은 글자 그대로다. 괄호 보기를 넣지 않아 범위가 좁아지지 않는다. 지금은 번호를 풀어 줄 문서가 없다 |
| QG security-reviewer.md:66 · 67 | `(P21)` 과 `Law 2` 만 뗀다(:67 은 `self-approval surface`) | 웹을 주지 않는 까닭과 CRITICAL 규칙이 문장 안에 다 있다 |
| QG quality-pipeline/SKILL.md:1634 | `**R4 (secret):**` | 규칙 문장은 그대로다 |
| 치환 지시: context-build SKILL:173 · 406, finishing:80 · 99, state-file:33, 템플릿 brief:22 · 116, audit:125 | 「P21 secret placeholder 치환」 → 「secret placeholder 치환」 | 치환 토큰 집합은 정규식이 정하고 바뀌지 않는다 |
| reviewing-brief:370, spec-review:339 · 371, shared/docreview/references/reviewing-document.md:20 | 「kill switch 는 보안 컨트롤」, 「보안 컨트롤 위반」 | 까닭이 같은 문장에 있다 |
| check_brief.py:16 · 281 · 708 | 「P21 계보」 → 「신뢰 경계 밖 입력」 | 코드 동작은 그대로다 |
| shared/codex/prompt-preamble.md:14 | `**Untrusted data.**` | 데이터를 지시로 읽지 말라는 문장은 그대로다. codex 프롬프트 락은 `(P21)` 을 물지 않는다 |
| SD README:98 · 119 · 136 · 156 · 435, QG README:19 · 33 · 34 · 63 · 65 | 머리의 번호만 뗀다 | 불릿 본문이 보호 내용을 말한다 |

첫 줄은 `docs/superpowers/specs/2026-11-16-raw-source-canon-design.md:205` 가 글자로 인용하며 「약하게 하지 않는다」 고 정한 문장이다. 뜻이 같아도 글자가 바뀌니 새 설계에 밝히고, 테스트 셋(distortion:64, overdesign:330, raw_source:76)을 같은 커밋에서 고친다.

## ④ 뜻 없는 인용 — 파일별 줄 수 (161)
- **SD (100)**
  - README 54
  - agents 17: blind-spot-prober 3, coverage-mapper 3, steelman-builder 3, 나머지 여덟 파일 1씩
  - references: proceed-gate 6, trivia-escape 2, compression 1, redecompose 1
  - scripts: codex_prompt_common 5, check_verbatim_coverage 2
  - context-build: SKILL 2, finishing 3, seed-input 1, state-migration 1, steelman 1
  - reviewing-brief 2, spec-review 2
- **QG (39)**
  - README 23, artifact-critic 1, quality-pipeline SKILL 2(:316 · :1479)
  - scripts: codex_prompt_common 5, resolve-topic.sh 3, build_artifact_codex_prompt 2, build_codex_prompt 1, artifact_branch_guard.sh 1, artifact_max_rounds.sh 1
- **PI (3)**: README 3
- **shared (18)**: run_docreview_codex_reviewer.sh 7, codex_prompt_common 5, docreview/agents 셋 1씩, README 1, prompt-preamble 1, brief_body 1
- **docs (1)**: testing.md 1

## ⑤ 한 PR 과 영역별로 나누기

나눌 때 갈라지면 붉어지는 자리:

| 묶음 | 까닭 |
|---|---|
| SD README:73 과 QG test_governance:144 | QG 테스트가 SD 글을 문다 |
| SD README:435 · 436 과 shared test_writer_trust_notice.sh, SD test_roadmap_status.sh:2151 | shared 테스트가 SD 글을 문다 |
| shared codex_prompt_common.py 와 QG · SD 물리 사본 | `shared/tests/test_copy_of_contract.sh` 가 정본과 견준다 |
| shared/docreview/agents 셋과 SD/agents 사본 셋 | 위와 같다 |
| `P21_PLACEHOLDER_RE`(이름을 바꿀 때만) | shared 정의를 SD 스크립트와 테스트가 쓴다 |

- **한 PR**: 위 묶음이 저절로 맞는다. 대신 455줄에 QG · SD · PI 판을 함께 올려야 하고, 보안 문장이 기계적인 삭제 사이에 묻힌다.
- **영역별**: PI, docs + `.gitignore`, QG, SD + shared 로 나눌 수 있다. PI 와 docs 는 다른 영역과 얽히지 않는다.
  - SD README:73 을 바꾸는 PR 이 QG test_governance:144 도 고친다. 테스트 파일이라 QG 판은 올리지 않는다.
  - shared 의 정본을 바꾸는 PR 은 사본을 같이 고치고, 그 파일을 싣는 플러그인의 판을 올린다.
  - `test_stage_prose_trim.sh:86` 은 앞단 파일들에서 번호가 모두 사라질 때에야 붉어진다. SD 첫 PR 에서 먼저 고치는 편이 안전하다.

## ⑥ repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/tests/test_stage_prose_trim.sh"
    anchor: "AC30(양의 짝): 철학 번호(P17 · P21 · P23)가 남아 있다"
    line: 86
    claim: "앞단 파일에 원칙 번호가 하나도 없으면 실패한다 — 번호를 걷는 결정과 정면으로 부딪힌다"
    touches: []
    decides: [OQ5, OQ8]
    kind: 갈라짐
    harm: 높음
    evidence: "85행이 P17·P21·P23 을 모으고 86행이 비면 no"
    fix: "방향을 뒤집어 P·AP·Law 재유입을 막는 단언으로 바꾼다"
    size: 작음
    held_by: "docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md AC30"
    확신: 높음
  - id: RC2
    path: "plugins/quality-gates/tests/test_governance_no_capability_caps.sh"
    anchor: "spec-distill README Law 1 이 같은 사실"
    line: 144
    claim: "QG 테스트가 SD README 의 `**Law 1 (Clarity Before Code)**` 줄을 문다"
    touches: []
    decides: [OQ2, OQ5, OQ8]
    kind: 갈라짐
    harm: 중간
    evidence: "grep -F 로 plugins/spec-distill/README.md 를 읽는다"
    fix: "SD README:73 을 바꾸는 PR 에서 함께 고친다"
    size: 한줄
    held_by: "자기 자신"
    확신: 높음
  - id: RC3
    path: "shared/tests/test_writer_trust_notice.sh"
    anchor: "**한계 — 상태 폴더 쓰기의 링크 (P21)**"
    line: 96
    claim: "shared 테스트가 SD README 한계 불릿 두 줄을 번호째 문다. 머리만 안 고치면 106행 부재 단언이 공허해진다"
    touches: []
    decides: [OQ2, OQ5, OQ8]
    kind: 갈라짐
    harm: 중간
    evidence: "96·97 줄 전체, 100·101 머리, 106 부재 단언"
    fix: "README 435·436 과 네 줄을 같은 커밋에서 고친다"
    size: 작음
    held_by: "자기 자신"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/references/docreview-profiles/brief.md"
    anchor: "Law 1·2·3 과 kill switch 는 어떤 모드에서도 안 자른다."
    line: 74
    claim: "번호를 떼면 보호 대상이 사라지는 보안 문장이다(design-doc.md:91 도 같다)"
    touches: []
    decides: [OQ5, OQ8]
    kind: 죽은것
    harm: 높음
    evidence: "세 Law 의 뜻을 풀어 주는 문장이 두 프로필 안에 없다"
    fix: "③ 의 보안 표 첫 줄"
    size: 작음
    held_by: "test_distortion_devices.sh:64, test_overdesign_rubric.sh:330, test_raw_source_profiles.sh:76"
    확신: 높음
  - id: RC5
    path: "docs/superpowers/specs/2026-11-16-raw-source-canon-design.md"
    anchor: "판정 규칙과 보호 줄(「Law 1·2·3 과 kill switch 는 어떤 모드에서도 안 자른다」)은 약하게 하지 않는다"
    line: 205
    claim: "보호 문장을 글자로 인용해 약하게 하지 않기로 정했다"
    touches: []
    decides: [OQ5]
    kind: 갈라짐
    harm: 중간
    evidence: "205행 원문"
    fix: "새 설계에 글자는 바꾸고 범위는 그대로임을 밝힌다"
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC6
    path: "docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md"
    anchor: "철학 번호 P · AP · Law 는 남긴다"
    line: 221
    claim: "앞단 정리 설계가 원칙 번호를 남기기로 했다(371행 AC30 도 같다)"
    touches: []
    decides: [OQ5]
    kind: 갈라짐
    harm: 중간
    evidence: "221·371행 원문"
    fix: "새 설계가 이 결정을 뒤집는다고 적는다"
    size: 한줄
    held_by: "test_stage_prose_trim.sh:85–86"
    확신: 높음
  - id: RC7
    path: "plugins/project-init/tests/test_command_contract.py"
    anchor: "section(self.text, \"#### Law 1 구조적 게이트\", \"### Step 4:\")"
    line: 470
    claim: "제목의 번호를 걷으면 이 표지를 쓰는 세 자리가 예외로 깨지고, 489행 부재 단언은 공허해진다"
    touches: []
    decides: [OQ5, OQ8]
    kind: 갈라짐
    harm: 중간
    evidence: "section() 은 표지 수가 1이 아니면 AssertionError"
    fix: "SKILL:180 제목, 337·470·497, 489 를 함께 바꾼다"
    size: 작음
    held_by: "자기 자신"
    확신: 높음
  - id: RC8
    path: "plugins/spec-distill/skills/context-build/references/steelman.md"
    anchor: "Law 2 분리 reviewer 는 오직 design doc"
    line: 142
    claim: "분리 리뷰가 design doc 에만 적용된다고 적지만, finishing.md:224–226 은 brief 도 분리 리뷰로 넘긴다"
    touches: []
    decides: [OQ5]
    kind: 틀린정보
    harm: 중간
    evidence: "finishing.md Step A.5 가 payload 를 reviewing-brief 로 넘긴다"
    fix: "번호를 걷으며 「오직 design doc」 도 고친다"
    size: 한줄
    held_by: "없음 — test_brief_review_ng3.sh:37 별칭은 글자가 달라 못 잡는다"
    확신: 높음
  - id: RC9
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "P11(cross-model adversarial)을 코드로 집행하는 구조 메커니즘"
    line: 603
    claim: "「철학이 집행 파일로 run_codex_reviewer.sh 를 명시한다」 고 하지만 그 철학 문서가 레포에 없다"
    touches: []
    decides: [OQ5]
    kind: 죽은것
    harm: 중간
    evidence: "docs/philosophy 폴더가 없다"
    fix: "「다른 모델의 교차 검토를 코드로 집행하는 장치」 로 바꾸고 철학 문장을 뺀다"
    size: 한줄
    held_by: "찾지 못함"
    확신: 중간
  - id: RC10
    path: "shared/codex/codex_prompt_common.py"
    anchor: "P21_PREAMBLE_PATH"
    line: 40
    claim: "정본을 바꾸면 QG·SD 물리 사본 둘도 바꿔야 하고, 이름까지 바꾸면 QG 빌더 둘도 따라간다"
    touches: []
    decides: [OQ2, OQ5]
    kind: 중복
    harm: 낮음
    evidence: "두 사본의 13·41·42·66·67행에 같은 이름이 있다"
    fix: "주석의 번호만 걷고 이름은 두거나, 다섯 파일을 한 커밋에서 바꾼다"
    size: 작음
    held_by: "shared/tests/test_copy_of_contract.sh"
    확신: 높음
  - id: RC11
    path: "shared/entry/check_invocation_surface.py"
    anchor: "LIVE_PREFIX"
    line: 78
    claim: "없는 폴더 docs/philosophy/ 를 산 자리로 훑는다"
    touches: []
    decides: [OQ5]
    kind: 죽은것
    harm: 낮음
    evidence: "그 폴더가 레포에 없고, 테스트는 임시 폴더에 만들어 시험한다"
    fix: "항목과 test_invocation_surface.sh:170–171 을 함께 뺀다"
    size: 작음
    held_by: "shared/tests/test_invocation_surface.sh:170–171"
    확신: 중간
  - id: RC12
    path: "docs/plugin-authoring.md"
    anchor: "필수 — \"Principles Instantiated\" 섹션 포함"
    line: 11
    claim: "새 플러그인 README 에 이 절을 필수로 요구한다. 번호만 걷고 절을 남기면 이 줄과 제목 테스트들은 그대로 통과한다"
    touches: []
    decides: [OQ5]
    kind: 갈라짐
    harm: 낮음
    evidence: "제목을 무는 곳: QG test_plain_readme.sh:15, PI test_plain_init_text.py:72, SD test_readme_sync.sh:22, test_brief_review_meta.sh:16"
    fix: "절은 두고 번호만 걷거나, 절까지 걷으면 네 테스트와 이 줄을 함께 바꾼다"
    size: 작음
    held_by: "위 네 테스트"
    확신: 높음
```

## ⑦ 못 본 것
- 테스트를 돌리지 않았다. ② 는 고친 뒤 실제로 돌려 확인해야 한다.
- 심볼릭 링크 목록을 도구로 확인하지 못했다. `shared/` 정본과 물리 사본으로 셌고, 링크로 실리는 자리는 따로 세지 않았다.
- 번호 없이 이름만 남은 말(「polite stop」, 「사용자 주권」 등)은 세지 않았다.
- 걸러 낸 수 가운데 「약」 이 붙은 것은 한 줄씩 다시 세지 않은 값이다.
- 권하는 글은 다른 테스트가 새 글자를 막는지까지 맞춰 보지 않았다.
- `docs/superpowers/` 와 CHANGELOG 는 과제대로 뺐다.

## 이 구역 한눈에
- 뜻 없는 인용 161줄은 번호만 떼면 된다. 손이 가는 것은 뜻을 진 38줄, 보안 31줄, 무는 테스트 29자리다.
- 먼저 고칠 곳은 `test_stage_prose_trim.sh:86` 과 두 프로필의 보호 문장이다.
- 영역별로 나누면 SD README 를 무는 QG · shared 테스트가 다른 PR 로 갈라지지 않게 묶어야 한다.

unanswered: "코드 이름(P21_*)까지 걷을지, 「Principles Instantiated」 절을 남길지는 레포가 답하지 않는다"
~~~~

### 조사 58 — orchestrator · R4 · 묶음 11
- 확인 RC61 — 확인 — docs/superpowers/specs/2026-12-12-issue-337-script-repairs-design.md#드문 경우에 대한 대비 — 아홉 — 하지 않음으로 닫힌 것은 대부분 사용자가 2026-12-05 · 12-09 · 12-12 에 정했다(PR #448 · #472 의 처분 표). 끄기 변수 질문 글도 같은 설계가 닫았다 [→ OQ13]
- 확인 RC62 — 확인 — shared/entry/entry_preflight.py#def unreadable_line — 표를 읽지 못한 때에도 진입 skill 여덟의 질문은 「끄던 변수가 켜져 있지만」 으로 시작한다 — CLAUDE.md 첫 원칙과 부딪힌다 [→ OQ13]
- 확인 RC63 — 확인 — plugins/quality-gates/tests/test_skill_codex_skip_prose.sh#silent_reasons=(kill_switch inside_codex_sandbox) — 복제한 사본에서 돌림: 그대로 rc 0 · 앞에 n 이 없는 안내 문장 rc 1 · n 이 있는 안내 문장 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC64 — 확인 — plugins/quality-gates/tests/test_skill_bash_allowlist_narrow.sh#PASS AC44: Bash allowlist narrow — 사본에서 allowed-tools 에 Bash 를 더해도 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC65 — 확인 — plugins/spec-distill/tests/test_request_framing_entry.sh#명령 파일이 없다 (skill 이 진입점) — 사본에서 commands/intent-sync.md 를 만들어도 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC66 — 확인 — plugins/quality-gates/tests/test_no_secret_prompts.py#LEAK_PATTERN — 사본에서 영어 문장은 rc 1, 한국어 문장과 agent 파일의 영어 문장은 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC67 — 확인 — plugins/quality-gates/tests/test_a20_tool_agnostic_scope.py#CORPUS_DIRS — 사본에서 은퇴 이름을 SKILL 에 심으면 rc 1, references 에 심으면 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC68 — 확인 — tools/suite/run-all.sh#[ -s "$LIST" ] && exit 1 || exit 0 — 테스트가 하나도 없는 임시 레포에서 전체 실행이 rc 0 으로 끝난다 [→ OQ4]
- 확인 RC69 — 확인 — plugins/spec-distill/scripts/conductor_state.py#def ledger_rulings — U+2028 이 든 Ruling 줄을 넣어 돌리니 그 뒤 글이 사라졌다. workflow_superpowers.ledger_lines 도 같다 [→ OQ4]
- 확인 RC70 — 확인 — plugins/spec-distill/scripts/raw_source.py#except ValueError as exc: — Python 3.9.6 에서 is_file 이 긴 이름(errno 63) · 막힌 폴더(errno 13)에 OSError 를 낸다. 사용자가 하지 않기로 한 드문 경우다 [→ OQ7]
- 확인 RC71 — 확인 — shared/codex/codex_findings_to_yaml.py#STDERR_KINDS — quota exceeded 를 넣어 돌리니 지금은 quota 로 맞게 나뉜다. 고칠 때 이 동작을 지킨다 [→ OQ4]
- 확인 RC72 — 확인 — plugins/spec-distill/references/conducting-step-6.md#넘김 — 열린 PR 여섯(#495 · #497 · #506 · #507 · #508 · #509)의 diff 가 그 줄을 바꾸는 주장은 963건 중 25건이다. 27-RC17 은 #507 의 handoff-confirm 이 받는 설계문서에 적게 해 풀릴 것으로 본다 [→ OQ9]
- 확인 RC73 — 확인 — docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md#끈 스위치를 무시할 위험이 자동 리뷰 한 번을 잃는 비용보다 크다 — 진입 검사 실패를 끔으로 친 것은 모델이 정하고 알린 항목이고, 이유이던 스위치는 은퇴했다 — 에픽 설계에서 정한다 [→ OQ6]
- 확인 RC74 — 확인 — docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md#미룸 표의 받는 곳은 지휘자 제안대로 둔다 — R5 로 보낸 행 열하나는 사용자가 2026-11-21 「그래」 로 받아들였다 [→ OQ10]
- 확인 RC75 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#안 한다: 새 기능 — 그 R5 의 범위 글은 새 기능을 하지 않는다고 적어 위와 어긋난다 [→ OQ10]
- 확인 RC76 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/reviews/2026-12-01-E2-premerge-pr367.md#- 답: 의도다 — 재기 전에 머지해도 된다는 답이고, 재지 않기로 한 것은 아니다 [→ OQ11]
- 확인 RC77 — 확인 — docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md#사용자가 C 를 골랐다(2026-12-08) — 옛 seed 를 걷는 일은 후속 이슈(#487)로 미룬 사용자 선택이다 [→ OQ12]
- 확인 RC78 — 확인 — docs/superpowers/specs/2026-08-02-harness-capability-suppression-sweep-design.md#C3 — 사용자 결정 (2026-08-02 — 보안 리뷰어에 웹 도구를 주지 않는 것은 사용자 결정이고 제한을 푸는 일은 #430 에 따로 있다 — 이 로드맵에서 열지 않는다 [→ OQ7]
- 확인 RC79 — 확인 — docs/superpowers/specs/2026-11-26-test-prune-design.md#그대로 받는다 (권장) — qg-review 의 긴 단언을 남긴 것은 사용자 답이라 그대로 둔다 [→ OQ8]
- 확인 RC80 — 확인 — plugins/spec-distill/skills/context-build/references/steelman.md#Law 2 분리 reviewer 는 오직 design doc — brief 도 분리 리뷰를 받으므로 틀린 문장이다 [→ OQ5]

## R5

### 지금 이해
설계와 부딪히던 61항목의 출처를 가렸다 — 대부분 모델이 정한 글이라 에픽 설계가 다시 정할 수 있고, 사용자만 정할 수 있는 것이 넷 남았다.
하지 않음으로 닫힌 처분은 대부분 사용자가 정한 것이라 다시 열지 않는 것이 기본이다. 첫 원칙과 부딪히는 끄기 변수 질문 하나만 묻는다.
묻지 않고 기본으로 둔 것: 보안 리뷰어의 웹 도구는 #430 에 둔다 · 품질 게이트 담당자를 세션으로 옮길지는 더 늦은 결정인 artifact-dashboard E4 에서 정한다 · 은퇴 이름 알림은 남긴다.
원칙 번호는 산 파일 123개 455줄이고, 번호를 무는 단언 29자리는 글과 같은 커밋에서 고친다(조사가 docs/archive 를 뺐다고 밝히지 않아 본체가 셈으로 확인했다 — 그 폴더에 532줄).
→ open_questions 재개방: 새 결정 넷(OQ10–OQ13)이 「더 정할 것 없음」 과 어긋난다. known_deferrals 재개방: 받는 곳이 적힌 미룸도 범위 글과 어긋난다.
판정자와 본체의 표시가 다르다 — 판정자는 조사 46 이 OQ7, 50–53 이 OQ4 · OQ5 · OQ6 · OQ7 · OQ8 을 바꿨다고 보았고 본체 기록은 비어 있다. 멈춤은 판정자를 따랐다.
조사 호출 53/60 · 이 라운드 본체 직접 4
[spec-distill] 포화 판정 3/5: 아직 — 빈 곳 5개, 다음: 「하지 않음」 으로 닫힌 10개의 출처와 재현 · 조사 호출 50/60
- 확인 RC61 — 확인 — docs/superpowers/specs/2026-12-12-issue-337-script-repairs-design.md#드문 경우에 대한 대비 — 아홉 — 하지 않음으로 닫힌 것은 대부분 사용자가 2026-12-05 · 12-09 · 12-12 에 정했다(PR #448 · #472 의 처분 표). 끄기 변수 질문 글도 같은 설계가 닫았다 [→ OQ13]
- 확인 RC62 — 확인 — shared/entry/entry_preflight.py#def unreadable_line — 표를 읽지 못한 때에도 진입 skill 여덟의 질문은 「끄던 변수가 켜져 있지만」 으로 시작한다 — CLAUDE.md 첫 원칙과 부딪힌다 [→ OQ13]
- 확인 RC63 — 확인 — plugins/quality-gates/tests/test_skill_codex_skip_prose.sh#silent_reasons=(kill_switch inside_codex_sandbox) — 복제한 사본에서 돌림: 그대로 rc 0 · 앞에 n 이 없는 안내 문장 rc 1 · n 이 있는 안내 문장 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC64 — 확인 — plugins/quality-gates/tests/test_skill_bash_allowlist_narrow.sh#PASS AC44: Bash allowlist narrow — 사본에서 allowed-tools 에 Bash 를 더해도 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC65 — 확인 — plugins/spec-distill/tests/test_request_framing_entry.sh#명령 파일이 없다 (skill 이 진입점) — 사본에서 commands/intent-sync.md 를 만들어도 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC66 — 확인 — plugins/quality-gates/tests/test_no_secret_prompts.py#LEAK_PATTERN — 사본에서 영어 문장은 rc 1, 한국어 문장과 agent 파일의 영어 문장은 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC67 — 확인 — plugins/quality-gates/tests/test_a20_tool_agnostic_scope.py#CORPUS_DIRS — 사본에서 은퇴 이름을 SKILL 에 심으면 rc 1, references 에 심으면 rc 0 — 못 잡는다 [→ OQ8]
- 확인 RC68 — 확인 — tools/suite/run-all.sh#[ -s "$LIST" ] && exit 1 || exit 0 — 테스트가 하나도 없는 임시 레포에서 전체 실행이 rc 0 으로 끝난다 [→ OQ4]
- 확인 RC69 — 확인 — plugins/spec-distill/scripts/conductor_state.py#def ledger_rulings — U+2028 이 든 Ruling 줄을 넣어 돌리니 그 뒤 글이 사라졌다. workflow_superpowers.ledger_lines 도 같다 [→ OQ4]
- 확인 RC70 — 확인 — plugins/spec-distill/scripts/raw_source.py#except ValueError as exc: — Python 3.9.6 에서 is_file 이 긴 이름(errno 63) · 막힌 폴더(errno 13)에 OSError 를 낸다. 사용자가 하지 않기로 한 드문 경우다 [→ OQ7]
- 확인 RC71 — 확인 — shared/codex/codex_findings_to_yaml.py#STDERR_KINDS — quota exceeded 를 넣어 돌리니 지금은 quota 로 맞게 나뉜다. 고칠 때 이 동작을 지킨다 [→ OQ4]
- 확인 RC72 — 확인 — plugins/spec-distill/references/conducting-step-6.md#넘김 — 열린 PR 여섯(#495 · #497 · #506 · #507 · #508 · #509)의 diff 가 그 줄을 바꾸는 주장은 963건 중 25건이다. 27-RC17 은 #507 의 handoff-confirm 이 받는 설계문서에 적게 해 풀릴 것으로 본다 [→ OQ9]
- 확인 RC73 — 확인 — docs/superpowers/specs/2026-09-10-spec-review-hook-removal-design.md#끈 스위치를 무시할 위험이 자동 리뷰 한 번을 잃는 비용보다 크다 — 진입 검사 실패를 끔으로 친 것은 모델이 정하고 알린 항목이고, 이유이던 스위치는 은퇴했다 — 에픽 설계에서 정한다 [→ OQ6]
- 확인 RC74 — 확인 — docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md#미룸 표의 받는 곳은 지휘자 제안대로 둔다 — R5 로 보낸 행 열하나는 사용자가 2026-11-21 「그래」 로 받아들였다 [→ OQ10]
- 확인 RC75 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#안 한다: 새 기능 — 그 R5 의 범위 글은 새 기능을 하지 않는다고 적어 위와 어긋난다 [→ OQ10]
- 확인 RC76 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/reviews/2026-12-01-E2-premerge-pr367.md#- 답: 의도다 — 재기 전에 머지해도 된다는 답이고, 재지 않기로 한 것은 아니다 [→ OQ11]
- 확인 RC77 — 확인 — docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md#사용자가 C 를 골랐다(2026-12-08) — 옛 seed 를 걷는 일은 후속 이슈(#487)로 미룬 사용자 선택이다 [→ OQ12]
- 확인 RC78 — 확인 — docs/superpowers/specs/2026-08-02-harness-capability-suppression-sweep-design.md#C3 — 사용자 결정 (2026-08-02 — 보안 리뷰어에 웹 도구를 주지 않는 것은 사용자 결정이고 제한을 푸는 일은 #430 에 따로 있다 — 이 로드맵에서 열지 않는다 [→ OQ7]
- 확인 RC79 — 확인 — docs/superpowers/specs/2026-11-26-test-prune-design.md#그대로 받는다 (권장) — qg-review 의 긴 단언을 남긴 것은 사용자 답이라 그대로 둔다 [→ OQ8]
- 확인 RC80 — 확인 — plugins/spec-distill/skills/context-build/references/steelman.md#Law 2 분리 reviewer 는 오직 design doc — brief 도 분리 리뷰를 받으므로 틀린 문장이다 [→ OQ5]
(답 뒤 조사 묶음 12 · 13 의 확인)
- 확인 RC81 — 확인 — plugins/spec-distill/scripts/interview_state.py#INTENT_SEED) — 복제한 사본에서 이 갈래만 떼고 실제 seed 로 entry 를 돌리니 NEW-SEED 대신 NEW 가 나왔다 — 거절 줄이 함께 필요하다 [→ OQ12]
- 확인 RC82 — 확인 — plugins/spec-distill/scripts/record_source.py#import seed_review_log as srl — 새 기록 길이 raw_source 와 seed_review_log 를 import 한다 — 두 파일은 통째로 지울 수 없다 [→ OQ12]
- 확인 RC83 — 확인 — plugins/spec-distill/tests/test_resume_candidate_names.sh#interview-seed — 후보 이름의 셸 명령이 돌지 않는지 보는 테스트가 seed 로 시작한다 — 기록 진입으로 옮긴 뒤 지운다 [→ OQ8]
- 확인 RC84 — 확인 — plugins/spec-distill/scripts/seed_provenance.py#def classify — 부르는 비테스트 자리는 seed-input.md 하나다 [→ OQ12]
- 확인 RC85 — 확인 — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md#### E9 — 앞단 skill 의 화면 글 지시 걷기 — context-build · scripts · tests 를 경로 예약해 seed 걷기와 겹친다 [→ OQ9]
- 확인 RC86 — 확인 — shared/settings/roadmap_model.py#def receiver_ok — 받는 곳은 같은 로드맵의 에픽 번호나 #숫자만 받는다 — 이 정비 로드맵 이름으로 바꿔 적으면 받는 곳 없음이 된다 [→ OQ10]
- 확인 RC87 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#def _state_tails — 브랜치 목록을 못 읽어도 빈 목록이라 꼴 틀린 브랜치 0 으로 나온다 [→ OQ10]
- 확인 RC88 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#ABSOLUTE_RE — 사본에서 돌림: 공백 · 여는 괄호 뒤 절대경로는 잡고 - ; > | · 뒤는 놓친다 [→ OQ10]
- 확인 RC89 — 확인 — plugins/spec-distill/scripts/conductor_status.py#row["에픽"] == epic and row["종류"] == kind — 로드맵 밖 과제는 에픽 칸이 모두 같아 같은 종류의 질문 줄이 하나로 합쳐진다 [→ OQ10]
- 확인 RC90 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#장악을 걸어 보기로 확인하기(AC36) — 리더 재 보기 행의 받는 곳은 R5 가 아니라 E2 다 — 고쳐야 R5 가 찾는다 [→ OQ11]
- 확인 RC91 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#R5 — 로드맵 폴더 전체에 layout: 줄이 0건이라 새 형식 로드맵이 없다 — 새 형식에서만 나는 수리 아홉은 지금 겪는 곳이 없다 [→ OQ10]
[spec-distill] 포화 판정 4/5: 아직 — 빈 곳 4개, 다음: 새 형식에서만 나는 수리 아홉을 누가 받는지 · 조사 호출 55/60
판정자는 조사 55 – 60 이 해결된 결정의 범위를 바꿨다고 보았고 본체 기록의 changed 는 비어 있다. 멈춤은 판정자를 따랐다.
- 확인 RC92 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#- 의존: R1, R2, R3, E1, E2, E3, E4, E5, E6 — R5 는 새 형식을 켜는 E5 뒤에 온다. 새 형식에서만 나는 수리 아홉을 R5 에 두면 켠 뒤 R5 까지 실제로 겪는다 — @S15 의 글자대로 이 로드맵이 받고 E5 가 머지되기 전에 끝낸다. 사용자는 2026-11-25 에도 켜기 전에 고치자고 했다 [→ OQ10]
- 확인 RC93 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E4 — 새 형식 켜기 전 수리 — E4 의 범위는 미룸 표의 받는 곳이 E4 인 행이고 그 경로 예약에 leader_seat.py · conductor_branch.py 가 없어 아홉은 E4 의 몫이 아니다 [→ OQ10]
- 확인 RC94 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#재측정 비교 — 리더 재 보기를 R5 로 옮기면 E1–E6 이 끝난 뒤에 재게 된다. 그때의 리더가 마지막 꼴이라 견줄 값(33만 토큰 · 174KB)과의 비교는 여전히 뜻이 있다 [→ OQ11]
- 확인 RC95 — 확인 — docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md#옛 이름 읽기 — #487 의 걷을 것 가운데 옛 이름 읽기와 기록 템플릿은 끝난 옛 brief 를 읽는 데 쓰여 남긴다. 나머지를 걷고 이유를 적어 #487 을 닫는 안을 이슈 목록에 올린다 [→ OQ12]
- 확인 RC96 — 확인 — docs/superpowers/specs/2026-12-23-front-stage-text-strip-design.md(feature/front-stage-text-strip 4cfe8c84f)#읽는 길은 이슈 #487 이 받는다 — E9 브랜치에는 오늘 승인된 설계만 있고 PR 이 없다. 그 설계는 옛 seed 읽는 길을 건드리지 않지만 같은 글(state-file · seed-input · worktree-entry)을 고친다 — 시작할 때 E9 의 PR 이 열려 있으면 기다린다 [→ OQ9]
- 확인 RC97 — 확인 — plugins/spec-distill/tests/test_raw_source_text.py#test_review_block_refuses_planted_decision_heading — 남는 읽는 쪽에 심은 리뷰 결정 제목 · 순서 어긋남 · 들여 쓴 제목의 거절을 이미 잰다 — test_seed_trust_boundary.sh 의 그 몫은 겹친다 [→ OQ8]
- 확인 RC98 — 확인 — plugins/spec-distill/tests/test_raw_source.py#def test_audit_unreadable — 사본에서 「읽지 못함」 을 「없음」 으로 바꾸니 SeedMode 만 실패하고 InterviewMode 는 통과했다 — 이 사례와 빈 type · 다른 이름 꼴 사례를 상태 파일 길로 옮긴 뒤 SeedMode 를 지운다 [→ OQ8]
- 확인 RC99 — 확인 — plugins/spec-distill/tests/test_seed_review_log.sh## guards: plugins/spec-distill/scripts/seed_review_log.py — 남는 파일 seed_review_log.py 를 이름으로 지키는 테스트는 셋이고 둘은 지울 후보라, 이 파일의 선언을 남겨야 한다 [→ OQ8]

### 다음 결정
OQ10: 여러 설계가 R5 로 보낸 작은 수리를 누가 할지 · 추천: 없음 — 사용자 우선순위다
OQ11: 이은 리더 재 보기를 할지 · 추천: 없음 — 사용자 우선순위다
OQ12: 옛 seed 로 시작하는 길을 지금 끊을지 · 추천: 없음 — 다른 레포에 남은 것은 사용자만 안다
OQ13: 끄기 변수 질문을 다시 열지 · 추천: 없음 — 사용자가 닫은 것이다

### 질문
여러 설계가 지휘 맥락 경제 로드맵의 R5 로 미룬 작은 수리 서른 건쯤을 누가 할까요?
「이 정비 로드맵이 받는다」 — 지금 고칠 수 있는 것은 여기서 고치고, 옛 형식 로드맵을 옮긴 뒤에야 할 수 있는 것만 R5 에 남긴다
「R5 의 범위를 넓힌다」 — 2026-11-21 에 받아들인 대로 R5 가 모두 한다
「이슈로 옮긴다」 — 어느 로드맵도 맡지 않는다
비우고 새로 이은 리더 세션이 지휘를 제대로 잇는지 재 보기로 했던 일을 어떻게 할까요?
「R5 의 재측정 때 함께」 · 「이 로드맵에서 한 번 잰다」 · 「재지 않고 닫는다」
의도 맞추기의 옛 결과 파일(seed)로 컨텍스트 쌓기를 시작하는 길을 어떻게 할까요?
「지금 끊는다」 — 읽는 코드 · 글 · 테스트를 함께 걷는다 · 「길은 두고 안 쓰는 것만 걷는다」 · 「한 판 동안 알린 뒤 끊는다」
끄기 변수 표를 읽지 못했을 때도 「끄던 변수가 켜져 있지만」 이라고 묻는 문장을 고칠까요?
「다시 열어 고친다」 — 표를 읽지 못했을 때는 읽지 못했다고 묻게 바꾼다 · 「닫은 대로 둔다」

### 답
→ S15 · S16 · S17 · S18

### 조사 59 — repo-researcher · R5 · 묶음 12
~~~~
# 「지휘 맥락 경제」 로드맵의 R5 로 보낸 일 — 전수와 지금 상태

작업 뿌리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이고, 아래 경로는 모두 이 뿌리 기준이다. 읽기와 검색만 했다. 테스트와 스크립트는 돌리지 않았다.

**결론**
- R5 로 온 일은 58건이다. 미룸 표가 56행이고, 본문에만 적힌 것이 2건이다.
- 48건이 남아 있다. 그 가운데 로드맵 이전을 기다리지 않고 할 수 있는 것은 27건이다.
- 27건 가운데 9건은 새 형식(team)에서만 문제가 된다. 새 형식 로드맵이 0개라 지금 겪는 사람은 없다. 3건은 다른 로드맵이 이미 맡았다.

**줄임말**
- `SP/` = `docs/superpowers/specs/`
- `CE/` = `docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/`
- `SD/` = `plugins/spec-distill/`

**어느 R5 인가**
- 대상은 `CE/roadmap.md:136` 의 「R5 — 이전 · 재측정」 이다.
- 이름만 같은 두 R5 는 뺐다.
  - `2026-10-11-persistent-explore-pm-decompose` 의 R5: `SP/2026-10-*` 의 R5 행과 이슈 265.
  - `2026-11-14-qg-epic-roadmap-intent-review-brief` 의 R5: `SP/2026-11-20-conductor-qg-entry-design.md` 등과 이슈 377.

**도는 로드맵의 형식**
- `^layout:` 검색이 roadmaps 폴더 전체에서 0건이다. 로드맵 11개가 모두 옛 형식이다.
- 도는 것으로 본 여섯: 2026-11-14-conductor-context-economy, 2026-11-29-obvious-tradeoff-text, 2026-12-06-artifact-dashboard, 2026-12-07-qg-rethink, 2026-12-23-skill-size-compaction, 2026-12-23-single-spec-conductor.
- 「돈다 · 끝났다」 구분은 앞 조사(`out/27.md`)와 로드맵 글에 기댔다. 상태 계산은 돌리지 않았다.

## ① 전수 표

**칸 읽는 법**
- **때**
  - `지금`: 이전과 무관하게 할 수 있다.
  - `지금(team)`: 고칠 수 있지만 새 형식에서만 나는 일이다.
  - `R5`: 이전 자체이거나, 이전 · 새 형식 켜기 뒤여야 한다.
  - `재측정`: R5 의 다시 재기와 함께 한다.
  - `닫기`: 할 일이 없다.
- **정한 사람**: 「사용자」 는 답이 적혀 있는 것, 「설계」 는 설계자나 리뷰가 낸 제안이다.
- **PR**: 그 일을 하는 PR 은 하나도 찾지 못했다. 적은 번호는 같은 파일을 바꾸는 PR 이다. diff 여섯의 파일 목록으로 견줬다.

### 가. `SP/2026-11-14-team-file-contract-design.md`

| # | 줄 | 무엇 | 정한 사람 | 상태 · 근거 | 때 · 까닭 | PR | 성격 |
|---|---|---|---|---|---|---|---|
| 1 | 663 | 과제 폴더 · 진행을 mod 로 보이기 | 사용자 「R4는 일단 빼자」 | 사라짐(만들지 않기로) | 닫기 | 없음 | 새 기능 |
| 2 | 698 | 폴더나 기록을 옮기면 INTENT.md 의 `roadmap:` 과 출처 줄이 깨짐 | 설계 | 남음 — `SD/scripts/team_check.py:263` 이 경로 글자를 견준다 | R5 · 옮길 때만 난다 | #497 | 결함 수리 |
| 3 | 707 | 옛 묶음 · 지휘 기록 · 도는 로드맵 이전, 폴더를 `roadmaps/` 로 | 사용자(B16) | 남음 — `layout:` 0건 | R5 · 이전 자체 | 없음 | 큰 재설계 |
| 4 | 708 | `original.md` 가 출처 없는 구간을 받기 | 리뷰 제안, 사용자 「의도다」(`SP/2026-11-22-qg-security-findings-design.md:35`) | 남음 — `SD/scripts/team_files.py:637` 이 구간 밖 줄을 형식 오류로 낸다 | R5 · 새 형식의 꼴을 여는 일 | 없음 | 큰 재설계 |
| 5 | 711 | brief · audit 를 `intent/` 에 바로 쓰기, 키 이름 | 설계 | 반만 남음 — 키는 `source_intent` 로 바뀜(`SD/references/brief-handoff.md:9`), 쓸 자리는 그대로 | R5 · 최종 집을 정해야 한다 | 없음 | 큰 재설계 |
| 6 | 714 | 원자료 대조표의 R4 몫 | 사용자(R4 뺌) | 사라짐 | 닫기 | 없음 | 새 기능 |
| 7 | 715 | 원자료 대조표의 R5 몫(F167 · F175 · F206) | 설계 | 확인 못 함 — 항목별로 견주지 않았다 | R5 · 설계의 첫 입력 | 없음 | 큰 재설계 |
| 8 | 717 | 멈추면 메일로 알리기 | 사용자(R4 뺌) | 사라짐 | 닫기 | 없음 | 새 기능 |

### 나. `CE/token-baseline.md`

| # | 줄 | 무엇 | 정한 사람 | 상태 | 때 · 까닭 | PR | 성격 |
|---|---|---|---|---|---|---|---|
| 9 | 346 | 같은 규칙으로 다시 재고 비교 | 설계 | 남음 | 재측정 | 없음 | 측정 |
| 10 | 347 | 에픽 · 브랜치 단위 기준선 | 설계 | 남음 | 재측정 · 과제 폴더 구조에 맞춘 귀속 규칙이 필요 | 없음 | 측정 |
| 11 | 349 | 절차서를 쪼갠 뒤 읽는 비용의 차이 | 설계 | 남음 — 쪼개기는 끝남(`SD/references/conducting-step-1.md` 등) | 지금 · 조건이 이미 섰다 | 없음 | 측정 |
| 12 | 350 | 실시간 토큰 표시 | 사용자(R4 뺌) | 사라짐 | 닫기 | 없음 | 새 기능 |
| 13 | 351 | codex 호출 토큰 | 설계 | 남음 | 재측정 | 없음 | 측정 |
| 14 | 352 | security-guidance 가 띄운 세션의 비용 | 설계 | 남음 | 재측정 | 없음 | 측정 |
| 15 | 353 | 하니스 누계와 줄 합의 차이 원인 | 사용자 「R5 재측정이 받는다 (권장)」(:357) | 남음 | 재측정 | 없음 | 측정 |

### 다. `SP/2026-11-18-conductor-walk-gates-design.md`

| # | 줄 | 무엇 | 정한 사람 | 상태 · 근거 | 때 · 까닭 | PR | 성격 |
|---|---|---|---|---|---|---|---|
| 16 | 457 | 옛 승인 줄 옮기기, 근거 없는 옛 줄 처리 | 설계 | 남음 | R5 · 이전 | 없음 | 큰 재설계 |
| 17 | 463 | 옛 형식에 관문 걸기 | 사용자 「새 형식에서만」 | 남음 | R5 · 옮기면 저절로 걸린다 | 없음 | 큰 재설계 |
| 18 | 478 | 테스트의 기준 커밋 핀 걷기 | 설계 | 남음 — `SD/tests/test_walk_docs.py:25` `BASE = "3b4e582a"`, :81–105 | 지금 · 테스트만 고친다 | #506 · #508 이 바로 그 비교를 고친다 | 글 정리 |

### 라. `SP/2026-11-19-conductor-state-branch-design.md`

이 표의 받는 곳은 지휘자 제안이고, 사용자가 2026-11-21 「그래」 로 받아들였다(:548). 행마다 다르면 따로 적었다.

| # | 줄 | 무엇 | 상태 · 근거 | 때 · 까닭 | PR | 성격 |
|---|---|---|---|---|---|---|
| 19 | 423 | 편지함 감시 · 시작 요약 등(사용자 「빼」) | 사라짐 — 편지는 #360 이 걷음 | 닫기 | 없음 | 새 기능 |
| 20 | 424 | 새 턴 감시의 발신 확인 | 사라짐(위와 같음) | 닫기 | 없음 | 새 기능 |
| 21 | 427 | 옛 형식 대기 줄 · 규칙을 상태 브랜치로 | 남음 — `SD/scripts/leader_seat.py#_pending_team` 은 team 만 받는다 | R5 · 옮기면 저절로 된다 | 없음 | 큰 재설계 |
| 22 | 429 | `conductor/` 접두를 바꿀지 | 남음 — `conductor_branch.py:83-85` 등 | 지금 · 다만 도는 상태 브랜치 이름이 바뀐다. E2 설계는 conductor 이름을 바꾸지 않기로 했다 | 없음 | 큰 재설계 |
| 23 | 430 | 계획 1 · 2 리뷰의 작은 잔여 묶음 | 남음(일부) — 끝난 단계 락 등은 해결(`SD/tests/test_conductor_branch.py:1496`). 나머지는 테스트 보강 · 글 다듬기(설계 :682–695, 계획 2 :1539) | 지금 · 급한 것 없음 | #506 이 문서 일부 | 글 정리 |
| 24 | 431 | CLAUDE.md 「런타임 상태」 에 상태 브랜치 더하기 | 사라짐 — CLAUDE.md 에 그 절이 없다 | 닫기 | 없음 | 글 정리 |
| 25 | 432 | 현황의 기계용 출력 · 캐시(사용자 R4 뺌) | 사라짐(만들지 않기로) | 닫기 | 없음 | 새 기능 |
| 26 | 437 | 폴더를 옮기면 STATUS 를 못 찾음 | 남음(편지 몫은 사라짐) — `conductor_branch.py#roadmap_name` 이 폴더 이름을 쓴다 | R5 · 옮길 때만 난다 | 없음 | 결함 수리 |
| 27 | 438 | `dependencies.md` 에 project-init 행 없음 | 남음 — `SD/dependencies.md:8-16`. 미룬 까닭이던 「판 칸」 은 사라졌다(표가 두 칸) | 지금 · `shared/tests/test_check_deps.sh:30` 의 이름 목록도 함께 고친다 | #495 가 두 파일을 다 바꾼다 | 글 정리 |
| 28 | 439 | 올리기 실패 뒤 자기 커밋이 「남의 고침」 이 됨 | 남음 — `#_replay`(707–738), `leader_seat.py#settle` | 지금(team) | 없음 | 결함 수리 |
| 29 | 440 | 같은 규칙 사본이 만나면 줄이 두 배 | 남음 — `#_line_edit`(680), `leader_seat.py#_base_commit` | 지금(team) | 없음 | 결함 수리 |
| 30 | 441 | 동시에 부르면 종료 코드 2 인데 커밋이 남음 | 남음 — `#_undo_write`(791) | 지금(team) · 밀리초 창 | 없음 | 결함 수리 |
| 31 | 442 | 규칙 파일이 없으면 첫 `rules-add` 가 「갈라짐」 | 남음 — `leader_seat.py:282` | 지금(team) | 없음 | 결함 수리 |
| 32 | 443 | 가리기가 `-` · `;` · `>` 등 뒤의 절대경로를 놓침 | 남음 — `conductor_branch.py:226` `ABSOLUTE_RE` | 지금 · 현황은 원격에 올라간다 | 없음 | 결함 수리 |
| 33 | 444 | 하위 폴더에서 부르면 git 경로가 어긋남 | 하나만 남음 — `conductor_status.py:525` 의 `ls-tree` 에 `--full-tree` 가 없다. `conductor_mail.py` 는 없고, `conductor_ledger.py:2520` 은 `--root` 가 없으면 레포 뿌리로 간다 | 지금 · 한 줄 | 없음(#507 은 ledger 의 다른 자리) | 결함 수리 |
| 34 | 445 | `confirm` · `pending` 출력에 크기 한도 없음 | 남음 — `leader_seat.py#confirm` | 지금(team) | 없음 | 결함 수리 |
| 35 | 446 | 확인받은 꼴 틀린 `pending.md` 줄이 안 보임 | 남음 — `leader_seat.py#pending_rows` | 지금(team) | 없음 | 결함 수리 |
| 36 | 448 | 목록을 못 읽어도 「꼴 틀린 브랜치 0」 | 남음 — `conductor_branch.py:397-406` | 지금 | 없음 | 결함 수리 |
| 37 | 449 | 갈라지면 대기 줄 `add` 가 1, 새 클론은 기계 상태로 감 | 남음 — `leader_seat.py#_read_tip` · `#pending_on_branch` | 지금(team) | 없음 | 결함 수리 |
| 38 | 450 | `rules-branch` 가 `+` · `@` · 한글 이름을 거절 | 남음 — `leader_seat.py:73-74`. 제한은 문서에 적혀 있다(`conductor-state-branch.md:50`) | 지금(team) | #506 이 문서만 | 결함 수리 |

### 마. 담당자 세션 · 걸음 지시서 · team 수리 설계

| # | 자리 | 무엇 | 정한 사람 | 상태 · 근거 | 때 · 까닭 | PR | 성격 |
|---|---|---|---|---|---|---|---|
| 39 | `SP/2026-11-22-session-workers-design.md:393` | 로드맵 밖 과제 여럿의 질문이 한 줄로 합쳐짐 | 지휘자 제안(:511) | 남음 — `conductor_status.py:369-375` · 387–392 | 지금 | 없음 | 결함 수리 |
| 40 | 같은 문서 :394 | 세션 시작 고정 비용 비교 | 지휘자 제안 | 남음 | 재측정 | 없음 | 측정 |
| 41 | `SP/2026-11-24-leader-step-guides-restart-design.md:529` | 진입 검사에서 작업 방식 skill 이름 걷기 | 작성자 제안 | 이미 고쳐짐 — `SD/skills/epic-conductor/SKILL.md:48` 은 `superpowers:` 접두만 본다. superpowers 가 없으면 멈추는 것은 남아 있다 | 닫기 | #506 이 그 줄 | 글 정리 |
| 42 | :530 | 품질 게이트 담당자를 세션으로 | 사용자 「뒤로 넘긴다 (권장)」 | 남음 | 지금 · artifact-dashboard E4 도 범위에 두었다(그 `roadmap.md:45`) | 없음 | 큰 재설계 |
| 43 | :531 | 손 절차와 걸음 지시서의 겹침, 손 절차를 남길지 | 작성자 제안 | 남음 — `SD/references/conducting-manual.md:23-25` 와 `conducting-step-5.md:10·12·13` | 지금 · 남길지부터 정한다 | #506 · #507 · #508 | 글 정리 |
| 44 | :532 | 보내는 글 틀 쪼갤지 | 작성자 제안 | 남음 | skill-size-compaction E6 이 맡음(그 `roadmap.md:65`) | #506 · #508 | 글 정리 |
| 45 | :533 | 품질 게이트 절차 파일 쪼갤지 | 설계 | 남음 | skill-size-compaction E5 가 맡음(:55) | #506 – #509 | 글 정리 |
| 46 | :541 | 머지 준비 대조가 담당자가 쓴 파일을 믿음 | 사용자 2026-12-07 「길 3 …(설계 그대로)」 | 남음(공시됨) — `SD/scripts/merge_prep.py:55` | 지금 · 새 구조를 돌려 본 기록으로 다시 판단하기로 했다 | #508 | 큰 재설계 |
| 47 | `SP/2026-11-25-team-layout-repairs-design.md:567` | 다른 기계에서 고른 물러선 답 보기 | 설계(「R5 설계 때 사용자에게 묻는다」) | 남음 — `SD/scripts/holder_history.py#holders` 는 그 기계의 상태만 읽는다 | R5 · 새 형식 전용 | 없음(#497 은 문서만) | 새 기능 |

### 바. `SP/2026-11-29-mail-retire-remote-spawn-design.md`

받는 곳은 모두 구현 담당자가 정했다(:488). 사용자 답은 없다. 등록된 서버가 있어야 겪는 일이다.

| # | 줄 | 무엇 | 상태 · 근거 | 때 · 까닭 | PR | 성격 |
|---|---|---|---|---|---|---|
| 48 | 332 | 다른 서버 길을 실제로 재기 | 남음 — `SD/references/conductor-remote.md:3` 이 「돌려 보지 않았다」 고 공시 | 조건부 · 설계 때 등록된 서버가 없었다 | 없음 | 측정 |
| 49 | 333 | 맞추기가 다른 서버 담당자 줄을 지우라고 할 수 있음 | 남음 — `conducting-step-1.md:8` 「원천에 없는 줄은 지우고」. 스크립트는 「견줄 줄」 까지만 낸다(`conductor_sync.py:450`) | 지금 · 한 문장 | #506 | 결함 수리 |
| 50 | 334 | team 멈춤 문장이 다른 서버 담당자에게도 감 | 남음 — `conductor-dispatch.md:129`, `conductor-remote.md:38` | 지금(team) | #506 · #508 | 글 정리 |
| 51 | 335 | 둘째 물음 파일을 찾는 명령 없음 | 남음 — `conductor-remote.md:39-40` | 지금 | 없음 | 결함 수리 |
| 52 | 336 | 거둔 뒤 서버에 파일 · 상태 루트 · 브랜치가 남음 | 남음 — 같은 파일 :62–66 | 지금 | 없음 | 결함 수리 |
| 53 | 337 | 낡은 로컬 브랜치에서 worktree 가 생김 | 남음 — 같은 파일 :27 · :30 | 지금 | 없음 | 결함 수리 |

### 사. 앞단 로드맵이 보낸 것 · 본문에만 있는 것

| # | 자리 | 무엇 | 정한 사람 | 상태 · 근거 | 때 · 까닭 | PR | 성격 |
|---|---|---|---|---|---|---|---|
| 54 | `SP/2026-11-16-raw-source-canon-design.md:340` | 원자료를 의도 폴더에 직접 쓰기 | 사용자(길 1) | 남음 — 4번과 한 일 | R5 | 없음 | 큰 재설계 |
| 55 | 같은 문서 :341 | 결과물을 의도 폴더에 쓰기 | 「R5 설계 대화에서 사용자가 정한다」 | 남음 — 5번과 한 일 | R5 | 없음 | 큰 재설계 |
| 56 | `SP/2026-11-20-front-stage-restructure-design.md:473` | 저술 가이드를 팀 구조에 맞추기 | 사용자 「싣자」(`CE/roadmap.md:225`) | 남음 — `docs/plugin-authoring.md` 에 팀 구조 글이 없다 | R5 · 새 형식을 켠 뒤라야 맞는 글이 된다 | #506 · #508 | 글 정리 |
| 57 | 같은 문서 :445 (본문) | 옛 기록을 새 이름 · 폴더로 옮기기 | 사용자 「의도다」(:684) | 남음 — `docs/superpowers/interview/` 가 그대로다. R5 범위 글에는 없다 | R5 · 도는 로드맵이 그 폴더를 가리킨다 | 없음 | 큰 재설계 |
| 58 | `SP/2026-11-24-leader-step-guides-restart-design.md:474` (본문) | 리더 맥락을 다시 재기 | 설계 | 남음 | 재측정 | 없음 | 측정 |

**일이 아니라 파일 겹침만 적은 자리(세지 않음)**
- `SP/2026-11-24-leader-step-guides-restart-design.md:454·456·459·462·465`
- `SP/2026-11-20-front-stage-restructure-design.md:328`
- `SP/2026-11-15-existing-framework-first*:256`, `SP/2026-11-24-test-criteria-rules*:227·297`, `SP/2026-11-26-test-prune*:253`, `SP/2026-11-30-legacy-names*:42`, `SP/2026-12-05-issue-337*:67`, `SP/2026-12-19-issue-337*:310`

## ② 센 수 (합 58)

| 상태 | 수 | 행 |
|---|---|---|
| 남음(일부만 남은 것 포함) | 48 | 나머지 전부 |
| 대상이 사라짐 · 만들지 않기로 함 | 8 | 1 · 6 · 8 · 12 · 19 · 20 · 24 · 25 |
| 이미 고쳐짐 | 1 | 41 |
| 확인 못 함 | 1 | 7 |

| 때 | 수 | 행 |
|---|---|---|
| 지금 가능 | 27 | 아래에서 가름 |
| R5(이전 · 새 형식 뒤) | 14 | 2 · 3 · 4 · 5 · 7 · 16 · 17 · 21 · 26 · 47 · 54 · 55 · 56 · 57 |
| 재측정과 함께 | 7 | 9 · 10 · 13 · 14 · 15 · 40 · 58 |
| 서버가 있어야 함 | 1 | 48 |
| 닫기만 | 9 | 사라짐 8 + 고쳐짐 1 |

「지금 가능」 27건을 가르면 이렇다.
- **작은 수리 7:** 18 · 23 · 27 · 32 · 33 · 36 · 39
- **다른 서버 지시서 4:** 49 · 51 · 52 · 53
- **새 형식에서만 나는 것 9:** 28 · 29 · 30 · 31 · 34 · 35 · 37 · 38 · 50
- **다른 로드맵이 맡은 것 3:** 42 · 44 · 45
- **먼저 정할 것이 있는 것 3:** 22 · 43 · 46
- **측정 1:** 11

| 성격 | 수 |
|---|---|
| 결함 수리 | 18 |
| 큰 재설계 결정 | 13 |
| 글 정리 | 10 |
| 측정 | 9 |
| 새 기능 | 8 |

## ③ 주장

```yaml
repo_claims:
  # 결정과 어긋나거나 결정을 옮길 때 걸리는 사실
  - id: RC1
    path: "shared/settings/roadmap_model.py"
    anchor: "def receiver_ok(receiver, epic_ids)"
    line: 746
    claim: "미룸 표의 받는 곳은 같은 로드맵의 에픽 번호나 `#<숫자>` 만 인정된다. R5 를 이 정비 로드맵의 이름이나 에픽으로 바꿔 적으면 상태 계산이 「받는 곳 없음」 으로 낸다."
    touches: []
    decides: [OQ7, OQ10]
    kind: 갈라짐
    harm: 중간
    evidence: "코드 직접 읽음. #507 은 `새 에픽` 과 답 줄 있는 `버림` 을 더하지만(diffs/507.diff:2010) 다른 로드맵 이름은 여전히 받지 않는다."
    fix: "넘긴 행은 이슈 번호로 적거나, #507 뒤에 `버림` 과 답 줄로 닫는다."
    size: 작음
    held_by: "#507"
    확신: 높음
  - id: RC2
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "맞추기 끝까지의 맥락 토큰과 읽은 절차 글 바이트 재기(AC35) · … 계획 2 몫 — 같은 터미널에서 비우고 이은 뒤 …"
    line: 538
    claim: "OQ11 의 대상 행은 받는 곳이 R5 가 아니라 E2 로 적혀 있다. 고치지 않으면 R5 리더가 자기 몫을 찾을 때 이 행이 나오지 않는다."
    touches: []
    decides: [OQ11]
    kind: 갈라짐
    harm: 중간
    evidence: "표 직접 읽음. 리더는 `## 미룸` 에서 이 로드맵이 받는 행을 찾는다(conducting-step-1.md:13). E2 가 머지됐다는 것은 앞 조사에 기댔다."
    fix: "받는 곳을 R5 로 바꾸고 재측정 때 함께 잰다고 적는다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC3
    path: "docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md"
    anchor: "미룸 표의 받는 곳은 지휘자 제안대로 둔다(새 행 열넷 — R5 열하나 …) … 사용자 「그래」"
    line: 548
    claim: "상태 브랜치 행을 R5 가 받는 것은 사용자가 2026-11-21 에 받아들인 배치다. OQ10 은 이 답을 바꾸는 결정이다."
    touches: []
    decides: [OQ10]
    kind: 갈라짐
    harm: 낮음
    evidence: "결정 줄 직접 읽음."
    fix: "행을 옮길 때 새 결정과 날짜를 이유 칸에 적는다."
    size: 한줄
    held_by: "없음"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/scripts/leader_seat.py"
    anchor: "_need_team · _pending_team — 규칙 사본과 대기 줄은 team 형식만"
    line: 128
    claim: "작은 수리 가운데 아홉(설계 :439 · :440 · :441 · :442 · :445 · :446 · :449 · :450 과 remote-spawn 설계 :334)은 새 형식에서만 난다. 새 형식 로드맵이 0개라 지금은 아무도 겪지 않는다."
    touches: []
    decides: [OQ7, OQ10]
    kind: 공허
    harm: 낮음
    evidence: "코드 직접 읽음. roadmaps 폴더에서 `^layout:` 0건. OQ10 의 「작은 수리는 받는다」 와 OQ7 의 「조건이 와야 문제인 것은 닫는다」 가 이 아홉에서 갈린다."
    fix: "둘 중 어느 쪽을 적용할지 정한다. 고친다면 새 형식을 켜는 E5 앞이 때다."
    size: 중간
    held_by: "없음"
    확신: 중간
  - id: RC5
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "품질 게이트 담당자를 세션으로 · 보내는 글 틀을 쪼갤지 · 품질 게이트 절차 파일(79KB)을 자리별로 쪼갤지"
    line: 530
    claim: "세 행은 이미 다른 로드맵의 범위에 있다. :530 은 artifact-dashboard E4, :532 는 skill-size-compaction E6, :533 은 같은 로드맵 E5 다. 정비 로드맵이 받으면 세 곳이 겹친다."
    touches: []
    decides: [OQ10]
    kind: 중복
    harm: 중간
    evidence: "2026-12-06-artifact-dashboard-brief/roadmap.md:45 · 2026-12-23-skill-size-compaction-brief/roadmap.md:55 · :65"
    fix: "세 행의 이유 칸에 맡은 로드맵을 적고 R5 와 정비 로드맵 둘 다에서 뺀다."
    size: 한줄
    held_by: "artifact-dashboard E4 · skill-size-compaction E5 · E6"
    확신: 높음
  - id: RC6
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "진입 검사에서 작업 방식 skill 이름을 걷기 … 옛 형식을 옮긴 뒤에 걷는다"
    line: 529
    claim: "이전 뒤에 하기로 한 일인데 이미 끝나 있다. 진입 검사는 skill 이름을 들지 않고 `superpowers:` 접두만 본다."
    touches: []
    decides: [OQ10]
    kind: 죽은것
    harm: 낮음
    evidence: "SD/skills/epic-conductor/SKILL.md:48. superpowers 가 없으면 멈추는 동작은 남아 있어, 그것까지 걷는 뜻이었다면 반만 끝난 것이다."
    fix: "끝난 것으로 닫는다."
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC7
    path: "docs/superpowers/specs/2026-11-14-team-file-contract-design.md"
    anchor: "만들지 않기로 한 것으로 적는다"
    line: 663
    claim: "받는 곳이 R5 로 남은 행 가운데 여덟은 할 일이 없다. 사용자가 만들지 않기로 했거나 대상이 없어졌다."
    touches: []
    decides: [OQ7]
    kind: 죽은것
    harm: 중간
    evidence: "이 문서 :663 · :714 · :717, token-baseline.md:350, state-branch 설계 :423 · :424 · :431 · :432. CLAUDE.md 에 「런타임 상태」 절이 없다."
    fix: "여덟 행을 이유와 함께 닫는다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC8
    path: "docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md"
    anchor: "옮기는 일은 옆 로드맵 R5 의 몫이다"
    line: 445
    claim: "옛 인터뷰 기록 옮기기는 본문에만 R5 몫으로 적혀 있고 미룸 표와 R5 범위 글에는 없다. 표만 훑으면 빠진다."
    touches: []
    decides: [OQ10]
    kind: 갈라짐
    harm: 중간
    evidence: "CE/roadmap.md:138 의 범위는 지휘 기록 · 묶음 · 도는 로드맵 이전이다. 사용자는 「의도다」 로 답했다(이 문서 :684)."
    fix: "R5 범위에 한 줄 더하거나 하지 않기로 닫는다."
    size: 한줄
    held_by: "없음"
    확신: 높음

  # 지금 남아 있고 지금 고칠 수 있는 것
  - id: RC9
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "_state_tails — if rc == 0"
    line: 400
    claim: "브랜치 목록을 읽지 못하면 빈 목록이 되어 「꼴 틀린 상태 브랜치 0」 으로 낸다. 못 읽은 것과 없는 것이 구별되지 않는다."
    touches: []
    decides: [OQ10]
    kind: 틀린정보
    harm: 중간
    evidence: "코드 직접 읽음. bad_state_names → conductor_status.py:614 · 789. CLAUDE.md 첫 원칙과 어긋난다."
    fix: "읽지 못함을 따로 돌려주고 `show` 가 그 줄을 내게 한다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC10
    path: "plugins/spec-distill/scripts/conductor_status.py"
    anchor: "version_claims — git.run_err(\"ls-tree\", \"-r\", \"-z\", \"--name-only\", main)"
    line: 525
    claim: "하위 폴더에서 부르면 그 폴더의 판 파일만 보게 된다. 미룸 행이 든 세 스크립트 가운데 지금 문제로 남은 것은 이것 하나다."
    touches: []
    decides: [OQ10]
    kind: 틀린정보
    harm: 낮음
    evidence: "`--full-tree` 가 없고 `--root` 기본값이 `.` 다. conductor_mail.py 는 없고, conductor_ledger.py:2520 은 레포 뿌리로 올라간다. 지휘 절차는 뿌리에서 부르므로 손으로 부를 때만 난다. 동작은 돌려 보지 않았다."
    fix: "`--full-tree` 를 더한다."
    size: 한줄
    held_by: "없음"
    확신: 중간
  - id: RC11
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "ABSOLUTE_RE"
    line: 226
    claim: "`-` · `;` · `>` · 세로 막대 같은 글자 바로 뒤의 절대경로는 꼴로 가리지 않는다. 현황판은 원격에 올라간다."
    touches: []
    decides: [OQ10]
    kind: 공허
    harm: 중간
    evidence: "정규식 직접 읽음. 이 기계의 레포 뿌리 · 홈 · 상태 루트는 conductor_status.py#private_roots 가 글자로 따로 가린다."
    fix: "앞 글자 목록에 빠진 구분 글자를 더하고 한글 낱말 사이 `/` 는 계속 지나가게 확인한다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC12
    path: "plugins/spec-distill/scripts/conductor_status.py"
    anchor: "waiting_add — if row[\"에픽\"] == epic and row[\"종류\"] == kind"
    line: 371
    claim: "로드맵 밖 과제 여럿이 같은 종류의 질문을 걸면 한 줄로 합쳐지고, 하나에 답하면 함께 내려간다. 옛 형식에서도 난다."
    touches: []
    decides: [OQ10]
    kind: 틀린정보
    harm: 중간
    evidence: "로드맵 밖은 모두 같은 값(cs.ASK_NO_EPIC)을 쓴다. waiting_clear(387)도 같은 열쇠다."
    fix: "줄에 과제 이름을 실어 열쇠에 넣는다. 기계 상태의 칸이 바뀌므로 옛 줄 읽기도 본다."
    size: 중간
    held_by: "없음"
    확신: 높음
  - id: RC13
    path: "plugins/spec-distill/tests/test_walk_docs.py"
    anchor: "BASE = \"3b4e582a\" · test_old_templates_do_not_change"
    line: 25
    claim: "옛 커밋의 글과 바이트로 견주는 테스트라, 틀을 고칠 때마다 치환 줄을 덧대야 한다. 얕은 클론에서는 건너뛴다."
    touches: []
    decides: [OQ10]
    kind: 공허
    harm: 중간
    evidence: "81–105행 직접 읽음. 열린 #506 과 #508 이 둘 다 이 비교에 맞추는 줄을 고친다(diffs/506.diff:3389 · diffs/508.diff:591)."
    fix: "두 PR 이 머지된 뒤 기준 커밋 비교를 걷는다."
    size: 작음
    held_by: "#506 · #508"
    확신: 높음
  - id: RC14
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| 이름 | 없을 때 |"
    line: 8
    claim: "project-init 이 의존 표에 없다. README 는 선택 의존으로 적어 둘이 갈린다. 미룬 까닭이던 「판 칸」 은 표에서 사라져 지금 더할 수 있다."
    touches: []
    decides: [OQ10]
    kind: 갈라짐
    harm: 낮음
    evidence: "README.md:452. shared/tests/test_check_deps.sh:30 이 행 이름을 못 박아 함께 고쳐야 한다. #495 가 두 파일에 herdr-app 을 더한다."
    fix: "#495 뒤에 행과 테스트의 이름 목록을 함께 더한다."
    size: 작음
    held_by: "#495(같은 파일)"
    확신: 높음
  - id: RC15
    path: "plugins/spec-distill/references/conducting-step-1.md"
    anchor: "세션 담당자의 원천 — 표에 있는데 원천에 없는 줄은 지우고"
    line: 8
    claim: "다른 서버 담당자가 `hc ls` 에 안 뜨면 이 문장대로 살아 있는 담당자의 줄을 지울 수 있다. 실제로 안 뜨는지는 재지 못했다."
    touches: []
    decides: [OQ10]
    kind: 틀린정보
    harm: 낮음
    evidence: "conductor_sync.py:450 은 「견줄 줄」 만 낸다. 같은 불릿 끝에 다른 서버 줄의 꼴(`<서버>:<경로>`)이 있지만 지우기에서 빼지 않는다."
    fix: "worktree 칸이 `<서버>:` 로 시작하는 줄은 지우지 않고 그 서버에서 확인한다고 적는다."
    size: 한줄
    held_by: "#506(같은 파일)"
    확신: 중간
  - id: RC16
    path: "plugins/spec-distill/references/conductor-remote.md"
    anchor: "## 띄우기 전 확인과 멈춤 · ## 파일이 닿는 길 · ## 적기와 거두기"
    line: 30
    claim: "빈칸 셋이 남아 있다. worktree 를 만들 때 낡은 로컬 브랜치를 보지 않고, 둘째 물음 파일을 찾는 명령이 없으며, 거둔 뒤 남는 담당자 파일 · 상태 루트 · 브랜치를 말하지 않는다."
    touches: []
    decides: [OQ7, OQ10]
    kind: 공허
    harm: 낮음
    evidence: "27 · 30행, 39–40행, 62–66행 직접 읽음. 다른 서버를 쓸 때만 난다."
    fix: "세 문장을 더하거나, 서버를 쓰기 전에는 문제가 아니라고 적고 닫는다."
    size: 작음
    held_by: "없음"
    확신: 높음
  - id: RC17
    path: "plugins/spec-distill/references/conducting-manual.md"
    anchor: "머지 하나씩 · 머지 큐 · 쌓인 PR"
    line: 23
    claim: "손 절차와 걸음 5 지시서에 거의 같은 문단이 둘씩 있어 한쪽만 고치면 갈라진다. 손 절차를 남길지는 정해지지 않았다."
    touches: []
    decides: [OQ10]
    kind: 중복
    harm: 중간
    evidence: "conducting-step-5.md:10 · 12 · 13 과 나란히 읽음. 로드맵마다 `## 지휘 절차` 가 손 절차를 가리킨다."
    fix: "남길지 먼저 사용자에게 묻고, 남기면 걸음 지시서를 가리키게 줄인다."
    size: 중간
    held_by: "#506 · #507(손 절차) · #508(걸음 5)"
    확신: 높음
  - id: RC18
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/token-baseline.md"
    anchor: "지휘 절차서를 쪼갠 뒤 읽는 비용의 차이 재기"
    line: 349
    claim: "절차서를 쪼개는 일은 끝나 이 측정은 이전을 기다리지 않아도 된다. 다만 skill-size-compaction E6 이 지휘 참고 파일을 또 나누면 값이 바뀐다."
    touches: []
    decides: [OQ10, OQ11]
    kind: 갈라짐
    harm: 낮음
    evidence: "SD/references/conducting-step-1.md – 7.md 가 있다."
    fix: "R5 재측정에 묶어 한 번에 재는 편이 낭비가 적다."
    size: 작음
    held_by: "없음"
    확신: 중간
unanswered: "원자료 대조표 R5 몫 세 항목(F167 · F175 · F206)의 지금 상태와, 상태 브랜치 리뷰 잔여(23번) 목록의 항목별 상태는 답하지 못했다."
```

**결정별로 보면**
- **OQ7:** 바로 닫을 행이 아홉이다. 사라진 여덟과 이미 고쳐진 하나(41)다.
- **OQ10:** 틀렸다는 사실은 없다. 다만 새 형식에서만 나는 아홉은 OQ7 의 「조건이 와야 문제인 것」 에도 든다. 어느 쪽을 따를지 정해야 한다.
- **OQ11:** 맞는 방향이다. 대상 행의 받는 곳이 E2 라 R5 로 고쳐야 이어진다.

## 못 본 것
- 결함 행은 코드를 읽어 판단했다. 재현은 하지 않았다.
- 23번 잔여 목록에서 직접 확인한 것은 끝난 단계 락과 접두 상수뿐이다. 구현 원장(`.superpowers/sdd/…`)은 열지 않았다.
- `CE/framing-ledger.md` 의 R5 몫은 항목별로 견주지 않았다.
- PR 겹침은 diff 여섯의 파일 목록과 일부 hunk 로 봤다. #503 과 #504 는 diff 가 없어 파일 단위로 보지 못했다.
- 에픽이 머지됐는지와 어느 로드맵이 도는지는 앞 조사에 기댔다.
- 44 · 45번 파일의 지금 크기는 재지 않았다.

## 이 구역 한눈에
- R5 로 온 58건 가운데 48건이 남아 있고, 진짜로 이전을 기다리는 것은 14건이다. 9건은 닫기만 하면 된다.
- 지금 가능한 27건 중 겪을 수 있는 작은 수리는 7건 안팎이다. 먼저 볼 것은 RC9(못 읽음을 0 으로 냄) · RC11(경로 가리기) · RC12(질문 줄 합침)다.
- 행을 옮길 때는 받는 곳 칸이 다른 로드맵 이름을 받지 않는다는 것(RC1)을 먼저 풀어야 한다.
~~~~

### 조사 60 — repo-researcher · R5 · 묶음 12
~~~~
# 옛 seed 로 컨텍스트 쌓기를 시작하는 길을 끊을 때 — 걷히는 것과 남는 것

작업 뿌리는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/stale-drift-cleanup` 이다. 아래 경로는 이 뿌리 기준이고, `SD/` 는 `plugins/spec-distill/` 이다. Read · Grep · Glob 만 썼다. 테스트와 스크립트는 돌리지 않았고 바꾼 파일은 없다. 줄 수 가운데 「약」 은 어림이다.

**결론**
- 끊을 수 있다. 다만 「seed 를 읽는 코드」 전부가 아니라 「seed 로 시작하는 갈래 + 부르는 곳이 없는 갈래」 만 걷힌다.
- `raw_source.py` 와 `seed_review_log.py` 는 파일째 지울 수 없다. 새 기록 길(`record_source.py`)이 둘을 import 한다.
- 결정(OQ12)이 틀렸다는 사실은 없다. 이슈 #487 의 「걷을 것」 은 OQ12 보다 넓고, 그중 「옛 이름 읽기」 · 「기록 템플릿」 을 걷으면 옛 파일이 깨진다(RC5 · RC6).

## ① 자리 표

| # | 경로 · 자리 | 가름 | 부르는 곳 | 줄 수 |
|---|---|---|---|---|
| 1 | `SD/scripts/interview_state.py` `cmd_entry` 의 `INTENT_SEED` 갈래(226–239)와 `resume_candidates` 의 기본값 `key="seed"` | (가) | `context-build/SKILL.md` 3.6 펜스(87행) | 14 |
| 2 | `SD/scripts/raw_source.py` `locate_from_seed`(138~) · CLI `locate --seed` | (가) | `state-file.md:89` · `worktree-entry.md:35` 펜스 둘뿐 | 약 8 |
| 3 | `SD/scripts/seed_body.py` 전체 | (가) | `seed_provenance.py` 만(그 밖은 테스트) | 258 |
| 4 | `SD/scripts/seed_provenance.py` `classify` | (가) | `seed-input.md:52` 만 | 파일 356(5번 포함) |
| 5 | 같은 파일 `marks` · `--fix` | (마) | 스킬에서 부르는 곳 0. `compression.md:65` 가 옛 집행으로 언급 | 위에 포함 |
| 6 | `SD/skills/context-build/references/seed-input.md` 전체 | (가) | `SKILL.md:614` · `finishing.md:297` | 53 |
| 7 | `context-build/SKILL.md` seed 자리: description 4–5 · 인자 힌트 13 · 60–64 · 70 과 75 의 seed 절반 · 97 · 486 의 seed 전제 · 608–617 절 | (가) | 본문 | 약 25 |
| 8 | `references/state-file.md` 의 NEW-SEED 줄 · 「원자료 — 판결 뒤」 의 `SEED_ABS` 절반(85–95) | (가) | `SKILL.md` 3.6 | 약 25 |
| 9 | `references/worktree-entry.md` 9 · 18 · 26 · 34–40 · 45 · 98–100(seed 복사, 거절 기록 읽기) | (가) | `SKILL.md:101` | 약 20 |
| 10 | `SD/README.md` 44 · 77 · 138 · 170 의 seed 문장, `agents/coverage-mapper.md:58`, `references/fresh-evidence.md:9` 괄호 | (가), 문장만 | 글 | 약 8곳 |
| 11 | `interview_state.py` `cmd_seed_audit`(295–323)과 파서 · docstring, `shared/settings/legacy_names.py` `seed_audit_topic`(72~) | (마) | 스킬에서 0. 테스트만 | 약 37 + 8 |
| 12 | `SD/scripts/seed_review_log.py` CLI 다섯(`user-quotes` · `check-drops` · `log` · `one-line` · `append-verbatim`)과 도우미(218–466) | (마) | 스킬에서 0. 틀 `interview-seed-audit-template.md:33 · 69` 의 글과 테스트만 | 약 250 |
| 13 | `raw_source.py` CLI `first-cell` · `review-block`(434–468). 함수 `review_block` 은 남긴다 | (마) | `test_raw_source_text.py` 와 README 만 | 약 30 |
| 14 | `SD/references/compression.md` 17–22 · 56–65 의 옛 seed 문단 | (마)에 가까움 | `finishing.md:3` 이 파일을 읽게 함 | 약 15 |
| 15 | `SD/scripts/record_source.py` 전체, `references/record-input.md` | (나) | `finishing.md` · `check_verbatim_coverage.record_cell` · `team_write` · 진입 | 326 · 47 |
| 16 | `raw_source.py` 싣기 함수(`anchor_line` · `_fence` · `_block` · `placed_text` · `_write_atomic` · `state_of` 등)와 NO-FRAMING 판결 | (나) | `record_source.py` · `finishing.md` Step A 3 · `pr-merge.md:40` · `roadmap_draft_entry.py:192` | — |
| 17 | `seed_review_log.py` `LINE_BREAK_CHARS` · `separator_lines` · `read_audit_text` | (나)(다) | `record_source.py:156` · `build_brief_bundle.py:141 · 206` · `check_verbatim_coverage.py:379` | — |
| 18 | `legacy_names.seed_topic` | (나), 이름만 seed | `interview_state.py:218`(기록 갈래) | — |
| 19 | `interview_state.py` `tree_rel` · `seed_rel` · `_candidate_dirs` · `resume_candidates` 본체 | (나) | 기록 갈래 199–225 | — |
| 20 | `interview_state.py` `cmd_migrate --seed` · `seed_value` | (다) | `state-file.md:118` | — |
| 21 | `raw_source.py` `locate_from_state` 의 FOUND/LOST · `_solved_input_is_seed` · `section_texts` · `load_blocks` · `decision_lines` · `review_block` · `place` | (다) | 원문 완전성 검사 · 리뷰 번들 · `finishing.md` · `reviewing-brief/SKILL.md:314` | — |
| 22 | `seed_review_log.py` `AUDIT_HEADINGS` · `section_body` · `heading_*` · `duplicate_headings` · `ENGINE_LINE_RE` · `HOST_LINE_RE` | (다) | `raw_source.py:249–347` · `team_write.py:41` | — |
| 23 | `check_verbatim_coverage.py` `first_cell`(359–393) | (다). 안의 `record_cell`(343–356)은 (나) | `reviewing-brief` 검사표 `first_cell` 행 | 약 35 |
| 24 | `build_brief_bundle.py` `raw_source_block`(187–212) · `--raw-audit` | (다) | `reviewing-brief/SKILL.md` | 약 26 |
| 25 | `team_write.py` `_framing_from_state` · `_framing_parts` · `framing_pair` · `--framing-audit`, `team_check.py:126 · 153` | (다) | `roadmap_write.py original` · `create --layout team` | 약 100 |
| 26 | `team_write.py` 표지 `framing audit 없음` · `_record_started` | (나) | 기록으로 시작한 brief(`team-files.md:219`) | — |
| 27 | `roadmap_draft_entry.py:230–238`, `roadmap-draft/references/pr-merge.md:36–53 · 85–89` | (다) | 로드맵 잡기 | 약 25 |
| 28 | `finishing.md` 87 · 98–100 · 109–112 · 296–302 와 커밋 펜스의 RAW_A/RAW_S(632–671) | (다) | Step A · 끝내기 커밋 | 약 50 |
| 29 | `templates/interview-seed-audit-template.md` | (다) | `finishing.md:110`(구조 고침의 본), `AUDIT_HEADINGS` 대조 | — |
| 30 | `legacy_names.py` 의 옛 종류 이름 · `state_suffixes` · `siblings` · 설정 키 | (다) | 거의 모든 읽는 쪽 | 89 |
| 31 | `state_path._slot_problem` | (나)(다) | 새 상태 파일 자리 | — |
| 32 | `coverage-mapper` 의 칸 이름 `seed` · `reverify`, `SKILL.md:445 · 451` | (라). 기록 전문이 이 칸에 실린다 | dispatch | — |
| 33 | `team_write.seed_common` · `seed_gitattributes`, `state-migration.md` 의 「seed」 | (라), 「깐다 · 채운다」 뜻 | — | — |
| 34 | `intent-sync/SKILL.md` 86 · 91 · 173–179 의 `audit·seed` 낱말 | (라)에 가까움. 84행의 대응표로 기록을 뜻함 | 걸음 1 | — |
| 35 | `shared/settings/brief_body.py:6 · 473` 의 `seed_body` 주석 | 글만. 3번을 지우면 거짓 인용이 됨 | — | 2 |

## ② 가름별 수와 걷히는 줄 수

- 위 표의 행 수(겹친 행은 앞 가름으로 셈): (가) 9 · (마) 5 · (나) 7 · (다) 10 · (라) 3 · 글만 1.
- 코드: 약 **950줄**(`seed_body` 258 + `seed_provenance` 356 + `seed_review_log` 약 250 + 나머지 약 90).
- 글: 약 **150줄**.
- 테스트: 약 **2,000–2,400줄**. 통째로 지우는 여섯이 1,575줄이다.
- (가)만 걷고 (마)를 남기면 코드는 약 640줄이다. `marks` 가 (가)와 같은 파일이라 함께 간다.

**(나) · (다)를 잘못 걷으면 깨지는 것**
1. 1번 갈래만 떼고 거절을 두지 않으면 옛 seed 진입이 244행의 `NEW` 로 떨어진다. 그러면 모델이 줄인 글이 사용자의 첫 요청으로 다뤄진다. 상태 파일에 `seed: 없음` 과 seed 전문이 함께 남으면 끝맺음의 `_solved_input_is_seed` 가 LOST 로 읽는다. `REJECT` 와 사유 한 줄이 필요하다는 근거다.
2. 16 · 17번을 지우면 `record_source.py` 가 import 에서 죽어 새 기록 길도 멈춘다.
3. 21–25번을 지우면 `seed:` 가 적힌 옛 brief 의 재리뷰와 team 형식 로드맵 만들기가 깨진다.
4. 30번을 지우면 `interview-*` 종류의 옛 brief 와 상태 파일을 아무 도구도 알아보지 못한다.

**기존 파일의 실제 상태**
- 이 레포에서 `seed:` 가 `없음` 이 아닌 상태 파일은 14개다(`docs/superpowers/intent/` 8 · `docs/superpowers/interview/` 6). 14개 모두 짝 brief 가 있어 끝난 일이다.
- 다른 워크트리에서는 `principles-flow` 의 2026-12-17 상태 파일 하나를 더 찾았고, 그것도 brief 가 있다.
- 그래서 seed 로 시작해 진행 중인 일은 찾은 범위에서 0건이다. 20 · 28번의 「진행 중 이어 가기」 몫은 지금 쓰는 곳이 없고, 21–25번의 「끝난 brief 재리뷰」 몫은 14개가 대상이다.
- 새 꼴은 이미 돌았다. `2026-12-23-skill-size-compaction` 이 `intent-record` 로 시작해 brief 까지 갔다(#487 「먼저 볼 것」 의 조건).

## ③ 테스트 표

| 테스트(`SD/tests/`) | 처리 후보 | 근거 · 주의 |
|---|---|---|
| `test_seed_provenance.sh`(565) | 통째로 지움 | `seed_provenance` 만 잰다. `docs/removed-tests.md:212 · 375` 의 「지금 지키는 것」 이 이 파일을 가리킨다 |
| `test_seed_grammar_crosscheck.py`(398) | 통째로 지움 | seed 문법 · `marks` · `user-quotes`. `removed-tests.md:386` 이 가리킨다 |
| `test_seed_trust_boundary.sh`(445) | 통째로 지움, **보안 갈래** | 아래 「따로 볼 것」 1 |
| `test_seed_body_placeholder.py`(51) | 통째로 지움, **비밀값** | seed 본문이 가림 표시를 받는지. 앞의 crosscheck 를 import 한다 |
| `test_seed_cut_table.sh`(76) | 통째로 지움 | `marks` · `classify` 와 `section_body` 한 줄 |
| `test_seed_input_provenance.sh`(40) | 통째로 지움 | seed-input 절의 글. `removed-tests.md:236` 이 가리킨다 |
| `test_seed_review_log.sh`(344) | 대부분 지우고 일부 남김 | 남길 것: `AUDIT_HEADINGS` = 틀(29–36), 엔진이 쓴 결정 줄을 파서가 읽는 왕복(274–331). 왕복은 `check-drops` · `user-quotes` 로 재고 있어 `raw_source.decision_lines` 로 바꿔야 한다. `test_begin_round_snapshot.sh:236` 이 이 파일 이름을 양의 짝으로 문다 |
| `test_seed_at_path_handoff.sh`(280) | **일부만 고침**(이름은 seed 지만 대부분 넘김 계약) | seed 몫은 62–63 · 73 · 266 · 269–277. 나머지는 intent-sync 의 넘김과 `proceed-gate.md` 정본 |
| `test_interview_state.py`(864) | 일부 | `SeedAuditTest`(706–768) · 824 · 853 과 `NEW-SEED` 진입 사례를 지운다. 후보 거르기 사례는 기록 진입으로 옮긴다(아래 2). `MigrateTest` 는 둔다 |
| `test_resume_candidate_names.sh`(106) | 고침, **보안 갈래** | 시작 파일을 seed 에서 기록으로 바꾼다(아래 2) |
| `test_raw_source.py`(394) | 일부 | `SeedMode`(63–123)만. `InterviewMode` 와 `ParityWithTeamWrite` 는 둔다 |
| `test_raw_source_text.py`(479) | 일부 | `--seed` 두 줄(384 · 387). 13번까지 걷으면 `first-cell` · `review-block` 사례를 함수 호출로 바꾼다 |
| `test_r2_bypass_residue.py`(486) | 일부 | seed 를 재는 클래스는 지운다. `InlineCodeHeading` 의 brief 쪽과 `AuditWholeBodySubsetRules` 는 둔다 |
| `grammar_vs_markdown_it_check.py`(563) · `test_grammar_vs_markdown_it.sh` | 일부 | `SeedGrammar`(406–480 언저리)와 `# guards:` 의 `seed_body.py` |
| `test_context_worktree_entry.sh`(198) | 일부 | C5 · C6 · C8 · C9 · C11–C17 과 「4」 의 seed 복사 |
| `test_interview_raw_source_entry.sh`(261) · `test_framing_raw_source.sh`(199) · `test_conducting_interview_stage.sh`(1264–1318) · `test_distortion_devices.sh`(93 · 107 · 111) | 일부 | `seed-input.md` 와 `SEED_ABS` 를 무는 줄 |
| `test_interview_state_flow.sh`(48 · 77) · `test_state_storage_e2e.sh`(61 · 171) | 일부 | 시작을 기록으로 바꾼다 |
| `shared/tests/fixtures/docreview/ac15_forge.py` · `ac15_ident.py` | 12번 폭에 따라 | `ENGINE_LINE_RE` · `COUNT_LINE_RE` 를 import 한다. `COUNT_LINE_RE` 를 지우면 공용 리뷰 엔진 테스트가 깨진다 |
| `test_record_source.py` · `test_record_input_wiring.sh` · `test_brief_bundle.sh` · `test_first_cell_check.py` · `test_first_cell_finishing.sh` · `test_raw_source_downstream.sh` · `test_raw_source_profiles.sh` · `test_team_write.sh` · `test_team_files.py` · `test_legacy_*` · `test_finish_*` · `test_check_verbatim_coverage.sh` · `test_dispatch_profile_inline.sh` | 그대로 둠 | (나)(다) 동작을 잰다. 마지막 것의 seed 는 (라)다 |

**따로 볼 것 — 지울 후보가 재는 보안 동작**
1. `test_seed_trust_boundary.sh`
   - 풀이 줄 위조와 확인 표시 변형(132–240)은 분류기와 함께 사라지는 동작이다.
   - 심은 `## 6` 절과 기록 줄 위조(259–431)는 남는 읽는 쪽(`review_block`)에도 해당한다. 그쪽은 `test_raw_source_text.py` 의 `test_review_block_refuses_planted_decision_heading` · `…_ambiguous_structure` · `test_line_separator_is_not_a_structure_refusal` 이 재는 것으로 보인다. 이름과 줄만 봤고 본문 대조는 하지 않았다.
2. **옮기지 않으면 빠지는 것.** 이어 갈 후보에서 링크인 후보를 빼는 확인(`test_interview_state.py:146–169 · 209–233`)과, 후보 파일 이름에 심은 셸 명령이 돌지 않는지(`test_resume_candidate_names.sh`)가 모두 seed 진입으로 구동된다. 거르는 코드 `resume_candidates` 는 기록 길이 계속 쓴다. 기록 진입 테스트 이름 목록에는 링크 후보 사례가 없다.
3. `test_raw_source.py` 의 `SeedMode` 에만 있어 보이는 것: `audit_type_empty_value` · `audit_unreadable` · `odd_name`. `_chain` 은 상태 파일 길도 쓰므로 `InterviewMode` 로 옮길지 볼 자리다.

`docs/testing.md:142–158` 은 경로 · 비밀 · 비신뢰 입력 확인에 「못 대면 지운다」 와 「글자에 묶였으면 줄인다」 를 쓰지 않는다. 지우기 표에 보안 확인의 줄 범위도 적게 한다(183–187).

## 설계 · 이슈가 적은 범위와 조건

- 설계 `docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md`:
  - 52 · 82행: 받는 쪽 걷기는 후속 이슈로 미룬다. 사용자가 C 안을 골랐다.
  - 81행: 한 번에 걷으면 「brief 리뷰 · 로드맵 초안 · 원문 대조 검사 · 팀 파일이 함께 쓰는 모듈을 건드려 변경이 몇 배」, 진행 중인 seed 가 확인 표시를 잃는다.
  - 286 · 288행: 둔 스크립트 목록, `marks` 같은 갈래는 후속이 걷는다.
  - 482행 AC12: 옛 seed 진입은 「지금과 같게」. OQ12 가 뒤집는 문장이다.
- #487: 걷을 것 여섯(seed 입력 규약 · 문장 분류기 · seed 문법 · 옛 이름 읽기 · 기록 템플릿과 그 테스트 · 의도 맞추기 전용 갈래)과 함께 고칠 낡은 글 목록. 조건은 「옛 seed 로 시작하는 길을 쓰는 곳이 남아 있는지부터 확인」 이다.
- #488: git 밖의 옛 seed 진입에서 `seed:` 값이 어긋날 수 있다는 항목은 진입을 끊으면 없어진다. 나머지는 기록 갈래라 남는다.
- #442 항목 8(`seed-audit-for-session` 의 rc 1): 11번을 걷으면 없어진다.
- #480: `worktree-entry.md:97 · 99` 와 거절 기록 양식 항목이 9번과 같은 자리다.
- #475 는 이슈 폴더에 없다. #487 의 출처 PR 이라 설계문서와 `removed-tests.md` 로 봤다.

## 겹침

- 열린 PR 여섯 가운데 (가) · (마)의 스크립트나 `context-build/` 를 바꾸는 것은 없다(diff 파일 목록 기준).
- 닿는 것: `plugin.json` 은 여섯 모두, `README.md` 는 495 · 506 · 507 · 508 · 509. `team-files.md` · `team_check.py` · `test_team_write.sh` 는 497, `docs/removed-tests.md` 는 506 이다.
- 로드맵 `2026-11-29-obvious-tradeoff-text-brief` 의 **E9** 는 `context-build/` · `intent-sync/` · `reviewing-brief/` · `templates/` · `references/` · `scripts/` · `tests/` 를 경로 예약했다(82행). 가장 큰 겹침이다. 범위에 「seed 를 산문 문단으로만 쓰게 하는 검사」 도 있다(78행).
- 로드맵 `2026-12-23-skill-size-compaction-brief` 의 **E3** 는 `context-build` 와 `finishing.md` 를 나눈다. E9 · E10 과 `2026-12-23-single-spec-conductor` E1 의 머지 전에는 시작하지 않는다(`E3.md:22`). 경로 예약은 「없음」 이다. seed 글을 먼저 걷으면 E3 가 나눌 글이 줄어든다.
- `legacy_names.py` · `brief_body.py` 를 고치면 spec-distill 과 quality-gates 판을 함께 올려야 한다(`shared/README.md:35`).

## ④ repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/interview_state.py"
    anchor: "if arg and kind_matches((frontmatter_scalars(arg) or {}).get(\"type\"), INTENT_SEED)"
    line: 226
    claim: "옛 seed 로 시작하는 판결은 이 갈래 하나에서 나온다. 갈래만 지우면 seed 진입이 244행의 NEW 로 떨어져, 모델이 줄인 글이 새 요청으로 다뤄진다."
    touches: []
    decides: [OQ12]
    kind: 틀린정보
    harm: 높음
    evidence: "갈래 뒤에 seed 를 거르는 줄이 없다. 읽어서 확인했고 돌려 보지는 않았다."
    fix: "갈래를 REJECT 와 사유 한 줄로 바꾼다."
    size: 작음
    held_by: "#487"
    확신: 높음
  - id: RC2
    path: "plugins/spec-distill/scripts/record_source.py"
    anchor: "import raw_source as rs · import seed_review_log as srl"
    line: 48
    claim: "새 기록 길이 raw_source 의 싣기 함수와 seed_review_log.separator_lines 를 쓴다. 두 파일은 통째로 지울 수 없다."
    touches: []
    decides: [OQ12]
    kind: 갈라짐
    harm: 높음
    evidence: "record_source.py:48 · 50 · 156"
    fix: "두 파일은 남기고 안의 (가) · (마) 갈래만 걷는다."
    size: 중간
    held_by: "#487"
    확신: 높음
  - id: RC3
    path: "plugins/spec-distill/scripts/seed_provenance.py"
    anchor: "classify · marks"
    line: 278
    claim: "classify 를 부르는 곳은 seed-input.md 52행 하나이고 marks 를 부르는 스킬은 없다. seed_body.py 의 소비자도 이 파일뿐이라 둘은 파일째 걷힌다."
    touches: []
    decides: [OQ12]
    kind: 죽은것
    harm: 낮음
    evidence: "plugins/spec-distill 의 비테스트 참조 grep"
    fix: "seed-input.md 와 함께 세 파일을 지우고 brief_body.py:6 · 473 의 주석을 고친다."
    size: 큼
    held_by: "#487"
    확신: 높음
  - id: RC4
    path: "plugins/spec-distill/scripts/seed_review_log.py"
    anchor: "sp.add_parser(\"user-quotes\") … \"append-verbatim\""
    line: 356
    claim: "CLI 다섯은 지금 어느 스킬도 부르지 않는다. 다만 ENGINE_LINE_RE · COUNT_LINE_RE 는 shared/tests/fixtures/docreview/ac15_*.py 가 import 한다."
    touches: []
    decides: [OQ12]
    kind: 죽은것
    harm: 낮음
    evidence: "skills · references · agents grep 0건. 틀의 글 두 곳과 테스트만 남음"
    fix: "CLI 와 도우미 약 250줄을 걷되 두 정규식의 쓰임을 먼저 정한다."
    size: 중간
    held_by: "#487"
    확신: 높음
  - id: RC5
    path: ".claude/survey-2026-12-23/issues/487.md"
    anchor: "옛 이름 읽기 · 기록 템플릿과 그 테스트"
    line: 8
    claim: "이슈 #487 은 옛 이름 읽기와 기록 템플릿까지 걷을 것으로 적는다. OQ12(시작하는 길)보다 넓다."
    touches: []
    decides: [OQ12, OQ2]
    kind: 갈라짐
    harm: 중간
    evidence: "이슈 본문 8행과 설계문서 538행이 같은 글자다."
    fix: "에픽 범위에 옛 이름 읽기와 기록 템플릿은 남긴다고 적을지 정한다."
    size: 한줄
    held_by: "#487"
    확신: 높음
  - id: RC6
    path: "shared/settings/legacy_names.py"
    anchor: "kind_matches · state_suffixes · siblings"
    line: 43
    claim: "옛 이름 대응은 끝난 옛 brief 와 상태 파일을 읽는 도구 대부분이 쓴다. 걷으면 docs/superpowers/interview/ 의 기존 파일을 알아보지 못한다."
    touches: []
    decides: [OQ12]
    kind: 갈라짐
    harm: 높음
    evidence: "check_brief · check_bundle_coverage · control_plane · spec_review_bundle · team_check · repo_defaults 가 부른다."
    fix: "seed_audit_topic 만 걷고 나머지는 남긴다."
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC7
    path: "docs/superpowers/intent/"
    anchor: "^seed: docs/superpowers/"
    line: 3
    claim: "seed 로 시작한 상태 파일 14개(intent 8 · interview 6)에 모두 짝 brief 가 있다. 이 레포에 seed 로 시작해 진행 중인 일은 없다."
    touches: []
    decides: [OQ12]
    kind: 죽은것
    harm: 낮음
    evidence: "상태 파일 머리 grep 과 같은 줄기 brief 목록 대조. 다른 워크트리는 principles-flow 하나를 더 찾았고 brief 가 있다."
    fix: "없음 — 걷는 폭을 정하는 사실이다."
    size: 한줄
    held_by: 없음
    확신: 중간
  - id: RC8
    path: "plugins/spec-distill/scripts/check_verbatim_coverage.py"
    anchor: "def first_cell · record_cell"
    line: 359
    claim: "끝난 옛 brief 의 재리뷰는 framing 기록을 읽는다. 기록으로 시작한 brief 의 첫 칸 대조도 같은 함수 안에서 불려, 통째로 걷으면 새 길의 record_mismatch 확인도 사라진다."
    touches: []
    decides: [OQ12]
    kind: 갈라짐
    harm: 높음
    evidence: "343–393행. build_brief_bundle.raw_source_block 과 team_write.framing_pair 도 옛 brief 를 위해 framing 기록을 읽는다."
    fix: "남긴다."
    size: 한줄
    held_by: 없음
    확신: 높음
  - id: RC9
    path: "plugins/spec-distill/tests/test_interview_state.py"
    anchor: "_candidate_with_sibling_link · test_linked_candidate_is_not_offered"
    line: 146
    claim: "이어 갈 후보의 링크 거르기 확인이 seed 진입으로만 구동된다. seed 갈래를 걷으며 함께 지우면, 기록 길이 계속 쓰는 거르기의 확인이 없어진다."
    touches: []
    decides: [OQ12, OQ8]
    kind: 공허
    harm: 높음
    evidence: "146–169 · 209–233행. 기록 진입 테스트 이름에 링크 후보 사례가 없다. test_resume_candidate_names.sh:34–35 도 seed 로 시작한다."
    fix: "시작 파일을 intent-record 와 intent_record: 칸으로 바꿔 옮긴다."
    size: 중간
    held_by: 없음
    확신: 높음
  - id: RC10
    path: "plugins/spec-distill/tests/test_seed_at_path_handoff.sh"
    anchor: "seed `@경로` 핸드오프"
    line: 4
    claim: "이름은 seed 지만 대부분 의도 맞추기의 넘김과 proceed-gate.md 정본을 잰다. 통째로 지울 후보가 아니다."
    touches: []
    decides: [OQ8, OQ12]
    kind: 갈라짐
    harm: 중간
    evidence: "seed 몫은 62–63 · 73 · 266 · 269–277행이다."
    fix: "그 줄만 고치고 파일 이름을 바꿀지 정한다."
    size: 작음
    held_by: "#487"
    확신: 높음
  - id: RC11
    path: "docs/removed-tests.md"
    anchor: "지금 지키는 것: plugins/spec-distill/tests/test_seed_provenance.sh"
    line: 212
    claim: "212 · 236 · 375 · 386 · 387행의 「지금 지키는 것」 이 이번에 지울 후보 테스트를 가리키거나 그 케이스에 기댄다. 지우면 그 칸이 낡는다."
    touches: []
    decides: [OQ8]
    kind: 틀린정보
    harm: 낮음
    evidence: "각 행의 글"
    fix: "새 삭제 줄에 앞 줄의 지킴이가 사라졌음을 함께 적는다."
    size: 작음
    held_by: 없음
    확신: 높음
  - id: RC12
    path: "plugins/spec-distill/scripts/interview_state.py"
    anchor: "def cmd_seed_audit"
    line: 295
    claim: "seed-audit-for-session 을 부르는 스킬이 없다. 걷으면 이슈 #442 의 항목 8 도 함께 없어진다."
    touches: []
    decides: [OQ12]
    kind: 죽은것
    harm: 낮음
    evidence: "비테스트 참조는 자기 docstring 과 CHANGELOG 뿐"
    fix: "명령 · 파서 · legacy_names.seed_audit_topic · SeedAuditTest 를 걷는다."
    size: 작음
    held_by: "#442"
    확신: 높음
  - id: RC13
    path: "docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md"
    anchor: "### E9 — 앞단 skill 의 화면 글 지시 걷기"
    line: 82
    claim: "E9 가 context-build · templates · references · scripts · tests 를 경로 예약해 seed 걷기와 같은 자리를 바꾼다. skill-size 로드맵 E3 는 E9 · E10 뒤에야 시작한다."
    touches: []
    decides: [OQ2, OQ12]
    kind: 갈라짐
    harm: 중간
    evidence: "82행의 경로 예약과 2026-12-23-skill-size-compaction-brief/E3.md:22"
    fix: "seed 걷기 에픽의 순서를 E9 와 맞춘다."
    size: 한줄
    held_by: "obvious-tradeoff E9"
    확신: 높음
  - id: RC14
    path: "docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md"
    anchor: "**AC12**"
    line: 482
    claim: "설계의 AC12 는 옛 seed 진입이 지금과 같게 돈다고 적는다. OQ12 는 이 기준을 뒤집는다."
    touches: []
    decides: [OQ12]
    kind: 갈라짐
    harm: 낮음
    evidence: "52 · 82 · 538행이 걷기를 #487 로 미뤘으므로 순서가 정해진 뒤집기다."
    fix: "새 설계에 AC12 를 대신한다고 적는다."
    size: 한줄
    held_by: "#487"
    확신: 높음
unanswered: "레포 밖 소비자가 옛 seed 로 진행 중인 일을 갖고 있는지는 레포로 답할 수 없다."
```

## ⑤ 못 본 것

- 테스트를 돌리지 않았다. 갈래를 떼면 `NEW` 로 떨어진다는 것은 코드를 읽은 결론이다.
- 테스트 가운데 전문을 읽은 것은 `test_seed_trust_boundary.sh` · `test_seed_at_path_handoff.sh` · `test_seed_input_provenance.sh` · `test_seed_review_log.sh` 넷이다. 나머지는 이름 · 제목 · grep 줄로 갈랐다.
- 설계문서 321행 뒤는 seed 와 미룸을 grep 한 줄만 봤다.
- 다른 워크트리의 상태 파일 찾기는 이미 아는 날짜 앞머리를 뺀 grep 이다. 같은 날짜의 다른 주제는 놓쳤을 수 있다.
- `docs/superpowers/interview/` 의 옛 seed 마다 이어진 brief 가 있는지는 하나씩 대조하지 않았다.
- E9 · E10 이 지금 어디까지 갔는지, #497 의 `team-files.md` · `team_check.py` 변경이 framing 줄과 겹치는지는 보지 않았다.
- 지울 테스트의 `# guards:` 가 어떤 파일의 유일한 대상인지는 확인하지 않았다.
- Grep 은 심볼릭 링크를 건너뛴다. 부르는 곳 수는 하한이다.

## ⑥ 이 구역 한눈에

- 걷히는 것은 seed 진입 갈래 · 분류기 · seed 문법 · 부르는 곳 없는 CLI 이고, 코드 약 950줄과 테스트 약 2,000줄 남짓이다. `raw_source.py` · `seed_review_log.py` · 옛 이름 대응은 새 기록 길과 끝난 brief 14개 때문에 남는다.
- 꼭 함께 할 일은 둘이다. 옛 seed 를 알아보고 멈추는 거절 한 줄을 두고, 이어 갈 후보의 링크 · 이름 거르기 테스트를 기록 진입으로 옮긴다.
- 진행 중인 seed 일은 찾은 범위에 없어 지금 끊어도 된다. 화면 글 로드맵 E9 가 같은 폴더를 예약해 두어 순서를 맞춰야 한다.
~~~~

### 조사 61 — orchestrator · R5 · 묶음 13
- 확인 RC81 — 확인 — plugins/spec-distill/scripts/interview_state.py#INTENT_SEED) — 복제한 사본에서 이 갈래만 떼고 실제 seed 로 entry 를 돌리니 NEW-SEED 대신 NEW 가 나왔다 — 거절 줄이 함께 필요하다 [→ OQ12]
- 확인 RC82 — 확인 — plugins/spec-distill/scripts/record_source.py#import seed_review_log as srl — 새 기록 길이 raw_source 와 seed_review_log 를 import 한다 — 두 파일은 통째로 지울 수 없다 [→ OQ12]
- 확인 RC83 — 확인 — plugins/spec-distill/tests/test_resume_candidate_names.sh#interview-seed — 후보 이름의 셸 명령이 돌지 않는지 보는 테스트가 seed 로 시작한다 — 기록 진입으로 옮긴 뒤 지운다 [→ OQ8]
- 확인 RC84 — 확인 — plugins/spec-distill/scripts/seed_provenance.py#def classify — 부르는 비테스트 자리는 seed-input.md 하나다 [→ OQ12]
- 확인 RC85 — 확인 — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md#### E9 — 앞단 skill 의 화면 글 지시 걷기 — context-build · scripts · tests 를 경로 예약해 seed 걷기와 겹친다 [→ OQ9]
- 확인 RC86 — 확인 — shared/settings/roadmap_model.py#def receiver_ok — 받는 곳은 같은 로드맵의 에픽 번호나 #숫자만 받는다 — 이 정비 로드맵 이름으로 바꿔 적으면 받는 곳 없음이 된다 [→ OQ10]
- 확인 RC87 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#def _state_tails — 브랜치 목록을 못 읽어도 빈 목록이라 꼴 틀린 브랜치 0 으로 나온다 [→ OQ10]
- 확인 RC88 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#ABSOLUTE_RE — 사본에서 돌림: 공백 · 여는 괄호 뒤 절대경로는 잡고 - ; > | · 뒤는 놓친다 [→ OQ10]
- 확인 RC89 — 확인 — plugins/spec-distill/scripts/conductor_status.py#row["에픽"] == epic and row["종류"] == kind — 로드맵 밖 과제는 에픽 칸이 모두 같아 같은 종류의 질문 줄이 하나로 합쳐진다 [→ OQ10]
- 확인 RC90 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#장악을 걸어 보기로 확인하기(AC36) — 리더 재 보기 행의 받는 곳은 R5 가 아니라 E2 다 — 고쳐야 R5 가 찾는다 [→ OQ11]
- 확인 RC91 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#R5 — 로드맵 폴더 전체에 layout: 줄이 0건이라 새 형식 로드맵이 없다 — 새 형식에서만 나는 수리 아홉은 지금 겪는 곳이 없다 [→ OQ10]

### 조사 62 — orchestrator · R5 · 묶음 14
- 확인 RC92 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#- 의존: R1, R2, R3, E1, E2, E3, E4, E5, E6 — R5 는 새 형식을 켜는 E5 뒤에 온다. 새 형식에서만 나는 수리 아홉을 R5 에 두면 켠 뒤 R5 까지 실제로 겪는다 — @S15 의 글자대로 이 로드맵이 받고 E5 가 머지되기 전에 끝낸다. 사용자는 2026-11-25 에도 켜기 전에 고치자고 했다 [→ OQ10]
- 확인 RC93 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E4 — 새 형식 켜기 전 수리 — E4 의 범위는 미룸 표의 받는 곳이 E4 인 행이고 그 경로 예약에 leader_seat.py · conductor_branch.py 가 없어 아홉은 E4 의 몫이 아니다 [→ OQ10]
- 확인 RC94 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#재측정 비교 — 리더 재 보기를 R5 로 옮기면 E1–E6 이 끝난 뒤에 재게 된다. 그때의 리더가 마지막 꼴이라 견줄 값(33만 토큰 · 174KB)과의 비교는 여전히 뜻이 있다 [→ OQ11]
- 확인 RC95 — 확인 — docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md#옛 이름 읽기 — #487 의 걷을 것 가운데 옛 이름 읽기와 기록 템플릿은 끝난 옛 brief 를 읽는 데 쓰여 남긴다. 나머지를 걷고 이유를 적어 #487 을 닫는 안을 이슈 목록에 올린다 [→ OQ12]
- 확인 RC96 — 확인 — docs/superpowers/specs/2026-12-23-front-stage-text-strip-design.md(feature/front-stage-text-strip 4cfe8c84f)#읽는 길은 이슈 #487 이 받는다 — E9 브랜치에는 오늘 승인된 설계만 있고 PR 이 없다. 그 설계는 옛 seed 읽는 길을 건드리지 않지만 같은 글(state-file · seed-input · worktree-entry)을 고친다 — 시작할 때 E9 의 PR 이 열려 있으면 기다린다 [→ OQ9]
- 확인 RC97 — 확인 — plugins/spec-distill/tests/test_raw_source_text.py#test_review_block_refuses_planted_decision_heading — 남는 읽는 쪽에 심은 리뷰 결정 제목 · 순서 어긋남 · 들여 쓴 제목의 거절을 이미 잰다 — test_seed_trust_boundary.sh 의 그 몫은 겹친다 [→ OQ8]
- 확인 RC98 — 확인 — plugins/spec-distill/tests/test_raw_source.py#def test_audit_unreadable — 사본에서 「읽지 못함」 을 「없음」 으로 바꾸니 SeedMode 만 실패하고 InterviewMode 는 통과했다 — 이 사례와 빈 type · 다른 이름 꼴 사례를 상태 파일 길로 옮긴 뒤 SeedMode 를 지운다 [→ OQ8]
- 확인 RC99 — 확인 — plugins/spec-distill/tests/test_seed_review_log.sh## guards: plugins/spec-distill/scripts/seed_review_log.py — 남는 파일 seed_review_log.py 를 이름으로 지키는 테스트는 셋이고 둘은 지울 후보라, 이 파일의 선언을 남겨야 한다 [→ OQ8]

### 조사 63 — orchestrator · R6 · 묶음 15
- 확인 RC100 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E5 — 새 형식 켜기와 받는 길 — E5 는 브랜치도 PR 도 없고 의존하는 E4 는 여섯 브랜치 가운데 넷만 머지됐다(#497 열림 · team-layout-wording 시작 전). 새 형식 전용 수리 아홉을 먼저 끝낼 시간이 있다. E5 의 순서 이유에 이 정비를 기다린다고 더한다 [→ OQ10]

## R6

### 지금 이해
새 형식에서만 나는 수리 아홉은 E5 보다 먼저 끝낼 수 있다. 아홉을 하나씩 재현하지는 않았다 — 앞 판정과 같은 빈 곳이라 사용자에게 물었다.
조사 호출 55/60 · 이 라운드 본체 직접 1
[spec-distill] 포화 판정 5/5: 아직 — 빈 곳 2개, 다음: E5 앞에 아홉을 끝낼 수 있는지 · 조사 호출 55/60
- 확인 RC100 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E5 — 새 형식 켜기와 받는 길 — E5 는 브랜치도 PR 도 없고 의존하는 E4 는 여섯 브랜치 가운데 넷만 머지됐다(#497 열림 · team-layout-wording 시작 전). 새 형식 전용 수리 아홉을 먼저 끝낼 시간이 있다. E5 의 순서 이유에 이 정비를 기다린다고 더한다 [→ OQ10]

### 다음 결정
없음(반복 빈 곳의 처리만 묻는다) · 추천: 없음 — 멈춤은 사용자가 정한다

### 질문
새 형식에서만 생기는 수리 9건을 지금 하나씩 재현해 볼까요, 아니면 조사를 끝내고 로드맵으로 갈까요?
「포화로 보고 종료」 — 9건은 지휘 영역 에픽이 고치기 직전에 재현하고 드문 경우는 이유를 적고 닫는다
「한 번 더 조사」 — 사본에서 재현해 가른다
「컨텍스트 쌓기 종료」 — 조사가 충분하다는 판단 없이 끝낸다

### 답
→ S19

## R7

### 지금 이해
신호 셋: 따로 승인할 수 있는 덩어리 8 · 파일 영역 6 · 사용자 원문 갈래 3. 여섯 영역이 저마다 다른 PR 과 테스트에 묶여 있어 한 설계에 담기 어렵다.
조사 호출 55/60 · 이 라운드 본체 직접 0

### 다음 결정
없음(분해 판단) · 추천: 나눈다

### 질문
신호 셋 — 덩어리 8 · 파일 영역 6 · 원문 갈래 3. 이 정비를 어떻게 진행할까요?
「나눈다 — 확정 뒤 로드맵 잡기로」 — 결과물을 확정하고 커밋한 뒤 에픽 표를 짜서 승인받는다
「spec 하나로」 — 로드맵 없이 설계문서 하나로 간다

### 답
→ S20

## R8

### 지금 이해
사용자가 병렬로 더 할 것과 미리 정할 것을 물었다. 이슈와 메모리의 정리 목록 초안을 agent 둘에게 맡겼다(조사 밖의 일이라 조사 수에 세지 않는다).

### 다음 결정
워크트리 정리 시점 · 에픽 동시 진행 수 · project-init 커밋 경고 · project-init release 질문

### 답
→ S21 · S22 · S23(되물음). release 질문은 답이 없었고 S24 로 물을 까닭이 없어졌다.

## R9

### 지금 이해
project-init 을 없애면 빠지는 것과 남는 것을 확인했다. 플러그인 4,629줄, 조사 주장 20건, 훅을 가진 플러그인은 이것뿐이다. 안전한 워크트리 15개와 머지된 로컬 브랜치 601개를 지웠다. 앞서 말한 「최대 109개」 는 `.claude` 안의 기록을 뺀 수였고, 102개는 git 밖 기록이 있어 남겼다.
본체가 새로 본 발견: 테스트 여럿이 실제 리뷰 원장 자리(`.claude/spec-distill/.docreview`)에 시험용 폴더를 남긴다. 778개 가운데 읽지 못한 것이 725개이고, 리뷰를 열 때마다 그 이름이 모두 한 줄로 나온다. 정비 로드맵의 공용 엔진 영역에 넣는다.

### 다음 결정
project-init 제거 · 결과물 리뷰 1라운드의 결정 셋

### 답
→ S24 · S25 · S26 · S27

## R10

### 지금 이해
결과물 리뷰 2라운드에서 Claude 와 codex 가 함께 봤다. 지적 16건 가운데 3건은 재비판이 뺐다. 공식 문서에서 마켓플레이스의 제거 기록(`renames` 의 null)을 확인했다. 워크트리 정리는 다른 세션(conductor-resource-use)과 겹쳐 이 세션은 멈췄다.

### 다음 결정
project-init 제거 기록 · 두 로드맵의 project-init 몫 · 정비의 끝과 미룬 일을 묻는 범위

### 답
→ S28 · S29 · S30

## R11

### 지금 이해
결과물 리뷰 3라운드에서 지적 아홉이 남았고 상한에 닿았다. 로드맵의 겹침 계산이 README 를 세지 않는 것을 코드에서 확인했다(`shared/settings/repo_defaults.py` 의 SHARED_FILES). 리더 둘에게 project-init 제거와 순서를 알렸다. 화면 글 걷기 E11 은 project-init 을 아직 고치지 않았고, skill 크기 줄이기 E2–E6 은 시작 전이다. 그쪽은 E2–E6 의 순서를 「먼저 줄이기 → 본문에는 흐름만 → 나머지만 파일로」 로 바꿔, 중복 걷기가 이 정비와 겹칠 수 있다.
- 확인 RC101 — 확인 — .claude/spec-distill/.docreview#probe-topic-intent — 원장 폴더 778개 가운데 읽지 못한 것 725개. 이름이 plugins/spec-distill/tests/test_state_dir_writes.sh 등의 시험용 이름과 같다

### 다음 결정
project-init 안내 문서 · README 겹침 · 추가 리뷰

### 답
→ S31 · S32 · S33

## audit §2 대기 줄
- 포화 판정 1: 아직 — 빈 곳 2개
- 포화 판정 2: 아직 — 빈 곳 4개
- 포화 판정 2: 아직 — 반복 빈 곳 재조사(@S14)
- 포화 판정 3: 아직 — 빈 곳 5개
- 포화 판정 4: 아직 — 빈 곳 4개
- 포화 판정 5: 아직 — 빈 곳 2개
- 포화 판정 5: 사용자 판단 포화(@S19) — 반복 빈 곳

## 분해안

| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 | 크기 | 병렬 | 순서 이유 | 근거 | 흐름 | 산출물 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 판을 머지 직전에 고르기 | 묶음 | 정비 PR 이 여럿 열려도 같은 판으로 합쳐지지 않아, 고친 것이 설치본에 빠짐없이 닿는다 | 한다 브랜치에서는 CHANGELOG 의 `Unreleased` 에만 적고 머지 직전 main 을 합친 뒤 「main 의 판 + 1」 을 적는 작은 스크립트(이슈 #470) · 그 순서에 맞게 CLAUDE.md 와 커밋 · PR 규칙, 지휘 문서 고치기 · 판을 보는 테스트 둘 맞추기 / 안 한다 자동 릴리스 도구 · 머지를 막는 훅 | 없음 | feature/version-at-merge | CLAUDE.md, docs/git-workflow/commit-conventions.md, docs/git-workflow/pr-process.md, plugins/quality-gates/tests/test_governance_no_capability_caps.sh, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/references/conductor-state-branch.md, shared/tests/test_changelog_integrity.sh, shared/tests/test_version_bump_merge.sh, tools/release/ | C3 · D7 · D8 · D27 · D33 · OQ2 · OQ9 · RC33 · RC46 · RC48 · K9 · S1 · S6 · S22 · S30 · «survey» | 없음 | 판을 적는 순서와 스크립트 | 작음 | 없음(순서 첫째) | 다른 정비 PR 이 모두 판을 올린다 | 이슈 #470 · 사용자가 2026-12-16 에 정한 방향 | 없음 | 없음 |
| E2 | 첫 문서와 레포 규칙 | 묶음 | 레포를 처음 읽는 사람과 모델이 README · CLAUDE.md · 규칙 문서에서 맞는 사실만 읽는다 | 한다 README 의 플러그인 표 · 설치 주소 · 없는 폴더 고치기 · 커밋 규칙의 영어 명령형을 한국어 규칙에 맞추기 · 저술 가이드의 필수 절에서 원칙 번호 걷기 · shared/README 고치기 · 이 문서들의 문장을 보는 테스트가 원칙 번호에 기대지 않게 하기 · 메모리의 규칙 하나를 저술 가이드로 옮기기(`records-result.md` 의 「메모리」) / 안 한다 플러그인 README 둘 · project-init 줄 지우기(E3) · 끝난 설계문서 | E1 | feature/stale-first-docs, feature/stale-first-docs-tests | .gitignore, CLAUDE.md, README.md, REVIEW.md, docs/git-workflow/branch-strategy.md, docs/git-workflow/commit-conventions.md, docs/git-workflow/pr-process.md, docs/plugin-authoring.md, docs/removed-tests.md, docs/testing.md, plugins/quality-gates/tests/test_governance_no_capability_caps.sh, shared/README.md, shared/tests/test_charter_citations.sh, shared/tests/test_plugin_description_parity.sh | C3 · D5 · D6 · D7 · D8 · D9 · D10 · D11 · D13 · D14 · D16 · D24 · D25 · D27 · D33 · D35 · OQ1 · OQ2 · OQ5 · OQ6 · OQ9 · RC1 · RC18 · RC19 · RC23 · RC43 · RC60 · K1 · K2 · K8 · K10 · K23 · S1 · S2 · S3 · S4 · S6 · S7 · S8 · S10 · S20 · S22 · S27 · S30 · S32 · «lychee» · «remark-links» · «survey» | 판을 적는 순서(E1) · 고칠 때 함께 볼 앞선 결정 3건(E8 — `records-result.md` 처분표의 「넘김 E2」 행) | 번호에 기대지 않는 README 문장 검사 | 발견 65건(중복 포함) — 피해 높음 3 · 중간 16 | E4 · E5 · E6 · E7 · E8 | CLAUDE.md 와 커밋 규칙을 E1 이 먼저 고친다 | 02 · 25 · 28 조사 | 없음 | 없음 |
| E3 | project-init 제거 | 묶음 | 쓰지 않기로 한 플러그인이 설치본과 다른 플러그인의 글 · 테스트에 남지 않는다 | 한다 플러그인 폴더와 마켓플레이스 항목 지우기 · `renames` 에 null 로 제거 기록 · 이름을 적은 첫 문서와 공용 진입 검사, 테스트 고치기 · 그 공용 파일에서 나온 발견 함께 고치기 · project-init 을 걷기로 한 네 곳이 정말 걷혔는지 다시 보기(`records-result.md` 의 「새로 본 것」) / 안 한다 `docs/git-workflow/` 지우기(spec-distill 이 브랜치 규칙으로 읽는다) · spec-distill README 와 지휘 스크립트의 언급(E6 · E7 이 이름 없이 고쳐 쓴다) · 받아 둔 설치 파일의 강제 삭제(설계에서 묻는다) | E1, E2 | feature/remove-project-init | .claude-plugin/marketplace.json, CLAUDE.md, README.md, docs/git-workflow/pr-process.md, docs/plugin-authoring.md, docs/removed-tests.md, plugins/project-init/, plugins/quality-gates/tests/test_governance_no_capability_caps.sh, plugins/quality-gates/tests/test_utf8_explicit.py, plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh, shared/README.md, shared/entry/check_invocation_surface.py, shared/python/, shared/tests/fixtures/hookprobe/, shared/tests/fixtures/seamprobe/, shared/tests/test_changelog_integrity.sh, shared/tests/test_check_deps.sh, shared/tests/test_entry_dep_needs.sh, shared/tests/test_entry_preflight.sh, shared/tests/test_inline_python_isolated.sh, shared/tests/test_invocation_surface.sh, shared/tests/test_python_floor.sh, shared/tests/test_skill_cost_class_place.sh, shared/tests/test_switch_tables.sh | C3 · D13 · D27 · D28 · D31 · D32 · D33 · D34 · D35 · OQ2 · RC13 · K11 · K20 · K21 · K22 · S1 · S7 · S22 · S23 · S24 · S28 · S29 · S30 · S31 · S32 · «survey» | 판을 적는 순서(E1) · 번호에 기대지 않는 첫 문서 검사(E2) · 고칠 때 함께 볼 앞선 결정 1건(E8 — `records-result.md` 처분표의 「넘김 E3」 행) | 플러그인 둘만 남은 공용 테스트 | 발견 46건(중복 포함) — 피해 높음 1 · 중간 7 | E4 · E5 · E6 · E7 · E8 | 첫 문서 넷과 그 테스트를 E2 와 함께 고친다 | 03 조사 · 이름을 적은 산 파일 찾기 | 없음 | 없음 |
| E4 | 품질 게이트 | 묶음 | 품질 게이트가 재지 않은 것을 사실로 알리지 않고, 테스트가 실제로 틀린 것을 잡는다 | 한다 리뷰 범위 알림 · 재지 않은 새 실패 수 · 설명서 고치기 · 원칙 번호 걷기 · 늘 통과하는 테스트 고치고 겹치는 것은 표로 승인받아 지우기 · 이슈 #267 · #377 · #266 가운데 이 영역 몫 · 고칠 때 앞선 결정 함께 보기(`records-result.md` 처분표의 「넘김 E4」 행) / 안 한다 탐지 리뷰어 바꾸기 · 보안 리뷰어에 웹 주기(#430) · 끄기 변수 질문(E9) · 죽은 e2e 시나리오는 앞선 결정을 다시 물은 뒤에만 | E1 | feature/stale-quality-gates, feature/stale-quality-gates-cleanup | plugins/quality-gates/README.md, plugins/quality-gates/agents/, plugins/quality-gates/dependencies.md, plugins/quality-gates/references/, plugins/quality-gates/scripts/angles.py, plugins/quality-gates/scripts/artifact_branch_guard.sh, plugins/quality-gates/scripts/artifact_max_rounds.sh, plugins/quality-gates/scripts/artifact_path_auth.py, plugins/quality-gates/scripts/build_artifact_codex_prompt.py, plugins/quality-gates/scripts/build_codex_prompt.py, plugins/quality-gates/scripts/check-review-scope.sh, plugins/quality-gates/scripts/discover-spec.sh, plugins/quality-gates/scripts/doc_paths.py, plugins/quality-gates/scripts/e2e-state.sh, plugins/quality-gates/scripts/extract_codex_artifact_yaml.py, plugins/quality-gates/scripts/publish-comment.sh, plugins/quality-gates/scripts/qg-gc.py, plugins/quality-gates/scripts/qg-worktree.sh, plugins/quality-gates/scripts/qg_nonce.py, plugins/quality-gates/scripts/resolve-topic.sh, plugins/quality-gates/scripts/review-diff.sh, plugins/quality-gates/scripts/run_codex_reviewer.sh, plugins/quality-gates/scripts/scope_tuple.py, plugins/quality-gates/scripts/secret-scan.py, plugins/quality-gates/scripts/setup-qg.sh, plugins/quality-gates/scripts/synthesize_artifact_findings.py, plugins/quality-gates/scripts/synthesize_findings.py, plugins/quality-gates/scripts/verdict.py, plugins/quality-gates/scripts/with-suite-lock.sh, plugins/quality-gates/skills/, plugins/quality-gates/switches.md, plugins/quality-gates/tests/codex-blessed-red.txt, plugins/quality-gates/tests/e2e-scenarios.md, plugins/quality-gates/tests/fixtures/, plugins/quality-gates/tests/harness/, plugins/quality-gates/tests/lib/, plugins/quality-gates/tests/mocks/, plugins/quality-gates/tests/spike/, plugins/quality-gates/tests/test_a20_tool_agnostic_scope.py, plugins/quality-gates/tests/test_agent_color.sh, plugins/quality-gates/tests/test_agent_frontmatter_keys.sh, plugins/quality-gates/tests/test_agent_model_mutation.sh, plugins/quality-gates/tests/test_agent_tools_lock_differential.sh, plugins/quality-gates/tests/test_agent_tools_lock_mutation.sh, plugins/quality-gates/tests/test_angle_coverage.sh, plugins/quality-gates/tests/test_artifact_bounds.sh, plugins/quality-gates/tests/test_artifact_codex_reviewer.sh, plugins/quality-gates/tests/test_artifact_critic_frontmatter.sh, plugins/quality-gates/tests/test_artifact_slots.sh, plugins/quality-gates/tests/test_code_recritic_frontmatter.sh, plugins/quality-gates/tests/test_codex_backward_compat.sh, plugins/quality-gates/tests/test_codex_copies_agree.sh, plugins/quality-gates/tests/test_codex_dispatch_invariant.sh, plugins/quality-gates/tests/test_codex_gate_observation.sh, plugins/quality-gates/tests/test_codex_prompt_untrusted_clause.sh, plugins/quality-gates/tests/test_codex_result_banner.sh, plugins/quality-gates/tests/test_codex_reviewer_frontmatter.sh, plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh, plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh, plugins/quality-gates/tests/test_codex_runner_scratch_cleanup.sh, plugins/quality-gates/tests/test_compute_test_scope_candidates.sh, plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh, plugins/quality-gates/tests/test_detect_codex.sh, plugins/quality-gates/tests/test_detector_failure_e2e.sh, plugins/quality-gates/tests/test_diff_test_results.py, plugins/quality-gates/tests/test_differential_procedure.sh, plugins/quality-gates/tests/test_discover_spec.sh, plugins/quality-gates/tests/test_discover_spec_keys.sh, plugins/quality-gates/tests/test_e2e_docs.sh, plugins/quality-gates/tests/test_e2e_state.sh, plugins/quality-gates/tests/test_e2e_verdict.sh, plugins/quality-gates/tests/test_entry_safety_e1_e6.sh, plugins/quality-gates/tests/test_gate_era_prose_absent.sh, plugins/quality-gates/tests/test_gh_repo.sh, plugins/quality-gates/tests/test_guards_declaration_mapping.sh, plugins/quality-gates/tests/test_heredoc_nonce.sh, plugins/quality-gates/tests/test_law2_prose.sh, plugins/quality-gates/tests/test_no_secret_prompts.py, plugins/quality-gates/tests/test_one_pipeline_surface.sh, plugins/quality-gates/tests/test_plain_field_path.sh, plugins/quality-gates/tests/test_plain_qg_templates.sh, plugins/quality-gates/tests/test_plain_readme.sh, plugins/quality-gates/tests/test_plain_synth_output.sh, plugins/quality-gates/tests/test_precheck_retired.sh, plugins/quality-gates/tests/test_publish_comment_sink.sh, plugins/quality-gates/tests/test_publish_pipeline_wiring.sh, plugins/quality-gates/tests/test_publish_surface_removed.sh, plugins/quality-gates/tests/test_qg_critique_routing.sh, plugins/quality-gates/tests/test_qg_false_clean_floor.sh, plugins/quality-gates/tests/test_qg_gc.py, plugins/quality-gates/tests/test_qg_nonce.py, plugins/quality-gates/tests/test_qg_worktree_helper.sh, plugins/quality-gates/tests/test_range_wiring.sh, plugins/quality-gates/tests/test_readme_scope_reconcile.sh, plugins/quality-gates/tests/test_recritic_code_profile.sh, plugins/quality-gates/tests/test_removed_plan_arg.sh, plugins/quality-gates/tests/test_resolve_baseline.sh, plugins/quality-gates/tests/test_review_diff.sh, plugins/quality-gates/tests/test_review_scope_composition.sh, plugins/quality-gates/tests/test_run_test_selection.sh, plugins/quality-gates/tests/test_run_tmp_cleanup.sh, plugins/quality-gates/tests/test_runner_adapters.sh, plugins/quality-gates/tests/test_sandbox_enforced.sh, plugins/quality-gates/tests/test_seal_no_side_effects.sh, plugins/quality-gates/tests/test_secret_scan.py, plugins/quality-gates/tests/test_secret_scan_fp.py, plugins/quality-gates/tests/test_security_reviewer_behavior.py, plugins/quality-gates/tests/test_security_reviewer_persona.sh, plugins/quality-gates/tests/test_setup_qg.sh, plugins/quality-gates/tests/test_skill_bash_allowlist_narrow.sh, plugins/quality-gates/tests/test_skill_codex_skip_prose.sh, plugins/quality-gates/tests/test_skill_drop_notice_consumed.sh, plugins/quality-gates/tests/test_skill_orchestration.sh, plugins/quality-gates/tests/test_skill_run_contract.sh, plugins/quality-gates/tests/test_slot_files.sh, plugins/quality-gates/tests/test_synthesize_artifact_findings.sh, plugins/quality-gates/tests/test_synthesize_disposition.sh, plugins/quality-gates/tests/test_synthesize_findings.sh, plugins/quality-gates/tests/test_synthesize_findings_adjudication.py, plugins/quality-gates/tests/test_synthesize_pre_merge.py, plugins/quality-gates/tests/test_synthesize_promoted_findings.sh, plugins/quality-gates/tests/test_synthesize_recritic.sh, plugins/quality-gates/tests/test_topic_boundary.sh, plugins/quality-gates/tests/test_v1_verdict_line.sh, plugins/quality-gates/tests/test_v_requirements.sh, plugins/quality-gates/tests/test_verdict_no_reread.sh, plugins/quality-gates/tests/test_verdict_vocabulary.sh, plugins/quality-gates/tests/test_with_suite_lock.sh, plugins/quality-gates/tests/test_worktree.sh, shared/worktree/qg-worktree.sh | C3 · D5 · D7 · D8 · D9 · D10 · D11 · D13 · D14 · D16 · D17 · D18 · D24 · D25 · D27 · D29 · D33 · D35 · OQ2 · OQ4 · OQ5 · OQ6 · OQ7 · OQ8 · OQ9 · RC2 · RC36 · RC51 · RC64 · RC66 · K1 · K2 · K4 · K7 · K8 · K10 · K14 · K19 · K23 · S1 · S2 · S3 · S4 · S6 · S7 · S8 · S10 · S11 · S12 · S20 · S22 · S25 · S27 · S30 · S32 · «survey» | 판을 적는 순서(E1) · 고칠 때 함께 볼 앞선 결정 9건(E8 — `records-result.md` 처분표의 「넘김 E4」 행) | 고친 두 skill 의 글 · 처분 기록(E9) | 발견 210건(중복 포함) — 피해 높음 2 · 중간 44 | E2 · E3 · E5 · E6 · E7 · E8 | skill 크기 줄이기 E5 가 이 뒤에 나눈다 | 04 · 05 · 07 · 17 · 18 조사 | 없음 | 없음 |
| E5 | 공용 엔진과 전체 테스트 실행기 | 묶음 | 두 플러그인이 함께 쓰는 리뷰 엔진 · codex 연결 · 테스트 실행기가 틀린 결과를 내지 않는다 | 한다 코드 블록 안의 # 을 절 끝으로 읽는 버그 · 테스트가 실제 리뷰 기록 폴더에 시험용 폴더를 남기는 것 · 테스트 0개를 성공으로 끝내는 전체 실행 · codex 오류 분류 · 로드맵마다 따로인 테스트 잠금(이슈 #321) · 원칙 번호 걷기 · 늘 통과하는 테스트 · 설계문서의 `## 미룸` 안에 붙는 참고 표(`records-result.md` 의 「새로 본 것」 — 쓰는 쪽. E7 과 함께 어느 쪽을 고칠지 정한다) / 안 한다 엔진의 규칙과 상한 바꾸기 · 공용 설정(E6 · E7) · 코드 블록 판별 이슈 #468(E7) | E1 | feature/stale-shared-engine, feature/stale-shared-engine-text | plugins/quality-gates/scripts/codex_prompt_common.py, plugins/quality-gates/scripts/gc_common.py, plugins/quality-gates/scripts/runner_common.sh, plugins/spec-distill/agents/doc-critic-web.md, plugins/spec-distill/agents/doc-critic.md, plugins/spec-distill/agents/doc-recritic.md, plugins/spec-distill/scripts/codex_prompt_common.py, plugins/spec-distill/scripts/gc_common.py, plugins/spec-distill/scripts/ledger_sweep.py, plugins/spec-distill/tests/test_begin_round_snapshot.sh, plugins/spec-distill/tests/test_ledger_sweep.py, plugins/spec-distill/tests/test_reviewing_brief_residue.sh, plugins/spec-distill/tests/test_reviewing_spec_residue.sh, plugins/spec-distill/tests/test_state_dir_writes.sh, pyproject.toml, shared/codex/, shared/deps/, shared/docreview/, shared/gc/, shared/suite-lock/, shared/test-selection/, shared/tests/assert.sh, shared/tests/docreview_fixture_corpus.sh, shared/tests/fixtures/adjudication/, shared/tests/fixtures/docreview/, shared/tests/presence_corpus.sh, shared/tests/test_adjudication_consumed.sh, shared/tests/test_adjudication_wiring.sh, shared/tests/test_agent_input_slots.sh, shared/tests/test_assert_behavior.sh, shared/tests/test_codex_runner_scratch_trap_order.sh, shared/tests/test_copy_of_contract.sh, shared/tests/test_cost_disclosure.sh, shared/tests/test_dispatch_disposition.sh, shared/tests/test_dispatch_name_defined.sh, shared/tests/test_docreview_agent_fields.sh, shared/tests/test_docreview_agents.sh, shared/tests/test_docreview_codex.sh, shared/tests/test_docreview_copy_set.sh, shared/tests/test_docreview_golden.sh, shared/tests/test_docreview_layer1_wiring.sh, shared/tests/test_docreview_mutations.sh, shared/tests/test_docreview_procedure_paths.sh, shared/tests/test_docreview_profile_schema.sh, shared/tests/test_docreview_state.sh, shared/tests/test_model_tier_sites.sh, shared/tests/test_no_new_duplication.sh, shared/tests/test_nofollow_write.sh, shared/tests/test_plugin_root_no_cwd_fallback.sh, shared/tests/test_presence_corpus_behavior.sh, shared/tests/test_runner_disposition.sh, shared/tests/test_shell_tests_executable.sh, shared/tests/test_skill_reference_pointers.sh, shared/tests/test_variant_of_contract.sh, shared/tests/test_workspace.py, shared/workspace/, tools/adjudication/, tools/plain-language/README.md, tools/plain-language/token_boundary.py, tools/plugin-evals/, tools/suite/ | C3 · D5 · D7 · D8 · D9 · D10 · D11 · D13 · D14 · D16 · D17 · D18 · D24 · D25 · D27 · D33 · OQ1 · OQ2 · OQ4 · OQ5 · OQ6 · OQ8 · OQ9 · RC11 · RC68 · RC71 · RC101 · K1 · K2 · K4 · K7 · K8 · K10 · K11 · K14 · S1 · S2 · S3 · S4 · S6 · S7 · S8 · S10 · S11 · S12 · S20 · S22 · S27 · S30 · «survey» · «vulture» | 판을 적는 순서(E1) · 고칠 때 함께 볼 앞선 결정 6건(E8 — `records-result.md` 처분표의 「넘김 E5」 행) | 처분 기록(E9) | 발견 161건(중복 포함) — 피해 높음 1 · 중간 31 | E2 · E3 · E4 · E6 · E7 · E8 | 열린 PR 과 겹치는 발견이 0건이라 바로 고칠 수 있다 | 06 · 15 · 16 · 23 · 24 조사 | 없음 | 없음 |
| E6 | 앞단과 문서 리뷰 skill | 묶음 | 의도 맞추기부터 로드맵 잡기까지의 글과 스크립트가 지금 동작과 맞고, 옛 seed 길이 남지 않는다 | 한다 옛 seed 로 시작하는 길 끊기(거절 줄 두기 · 남길 확인 세 사례 옮긴 뒤 테스트 지우기 · 이슈 #487) · 적으라는 대로 적으면 검사가 실패하는 글 고치기 · spec-distill README 와 리뷰 프로필 고치기 · 원칙 번호 걷기 · 이슈 #488 · #490 · #480 · 다시 본 「하지 않음」 가운데 E6 몫과 메모리의 규칙 하나 옮기기(`records-result.md` 의 「다시 본 「하지 않음」」 · 「메모리」) / 안 한다 끝난 옛 brief 를 읽는 옛 이름과 기록 템플릿 지우기 · 끄기 변수 질문(E9) · skill 파일 나누기 | E1 | feature/stale-front-stage, feature/stale-front-stage-text | docs/removed-tests.md, plugins/spec-distill/README.md, plugins/spec-distill/agents/blind-spot-prober.md, plugins/spec-distill/agents/coverage-mapper.md, plugins/spec-distill/agents/open-researcher.md, plugins/spec-distill/agents/repo-researcher.md, plugins/spec-distill/agents/saturation-judge.md, plugins/spec-distill/agents/steelman-builder.md, plugins/spec-distill/dependencies.md, plugins/spec-distill/references/compression.md, plugins/spec-distill/references/docreview-profiles/, plugins/spec-distill/references/existing-first.md, plugins/spec-distill/references/proceed-gate.md, plugins/spec-distill/references/research-claims.md, plugins/spec-distill/references/trivia-escape.md, plugins/spec-distill/scripts/brief_review_state.py, plugins/spec-distill/scripts/build_brief_bundle.py, plugins/spec-distill/scripts/check_brief.py, plugins/spec-distill/scripts/check_verbatim_coverage.py, plugins/spec-distill/scripts/hook_common.py, plugins/spec-distill/scripts/interview_state.py, plugins/spec-distill/scripts/raw_source.py, plugins/spec-distill/scripts/record_source.py, plugins/spec-distill/scripts/review_entry.py, plugins/spec-distill/scripts/roadmap_draft_entry.py, plugins/spec-distill/scripts/roadmap_render.py, plugins/spec-distill/scripts/roadmap_write.py, plugins/spec-distill/scripts/seed_body.py, plugins/spec-distill/scripts/seed_provenance.py, plugins/spec-distill/scripts/seed_review_log.py, plugins/spec-distill/scripts/spec_review_bundle.py, plugins/spec-distill/scripts/state_path.py, plugins/spec-distill/scripts/user_words_model.py, plugins/spec-distill/skills/context-build/, plugins/spec-distill/skills/intent-sync/, plugins/spec-distill/skills/reviewing-brief/, plugins/spec-distill/skills/roadmap-draft/, plugins/spec-distill/skills/spec-review/, plugins/spec-distill/switches.md, plugins/spec-distill/templates/interview-audit-template.md, plugins/spec-distill/templates/interview-brief-template.md, plugins/spec-distill/templates/interview-seed-audit-template.md, plugins/spec-distill/templates/roadmap-template.md, plugins/spec-distill/tests/fixtures/brief-closing-irrelevant.md, plugins/spec-distill/tests/fixtures/brief-closing-saturation.md, plugins/spec-distill/tests/fixtures/brief-verbatim-p21-laundering.md, plugins/spec-distill/tests/fixtures/interview-brief-na-tried.md, plugins/spec-distill/tests/fixtures/interview-brief-review-only-no-reject.md, plugins/spec-distill/tests/fixtures/interview-brief-review-record-malformed.md, plugins/spec-distill/tests/fixtures/interview-brief-steelman-empty.md, plugins/spec-distill/tests/fixtures/interview-brief-v2-valid.md, plugins/spec-distill/tests/fixtures/reviewer-output-mixed.md, plugins/spec-distill/tests/grammar_vs_markdown_it_check.py, plugins/spec-distill/tests/mocks/, plugins/spec-distill/tests/test_blind_spot_prober_frontmatter.sh, plugins/spec-distill/tests/test_brief_agents.sh, plugins/spec-distill/tests/test_brief_bundle.sh, plugins/spec-distill/tests/test_brief_line_readers.py, plugins/spec-distill/tests/test_brief_no_length_cap.sh, plugins/spec-distill/tests/test_brief_no_statement_cap.sh, plugins/spec-distill/tests/test_brief_review_entry.sh, plugins/spec-distill/tests/test_brief_review_meta.sh, plugins/spec-distill/tests/test_brief_review_ng3.sh, plugins/spec-distill/tests/test_brief_review_no_external_precondition.sh, plugins/spec-distill/tests/test_brief_review_short.sh, plugins/spec-distill/tests/test_brief_review_state.py, plugins/spec-distill/tests/test_brief_verbatim_full.sh, plugins/spec-distill/tests/test_check_brief.sh, plugins/spec-distill/tests/test_check_brief_frontmatter.py, plugins/spec-distill/tests/test_check_verbatim_coverage.sh, plugins/spec-distill/tests/test_codex_findings_to_yaml.py, plugins/spec-distill/tests/test_compression_adopters.sh, plugins/spec-distill/tests/test_conducting_interview_stage.sh, plugins/spec-distill/tests/test_context_worktree_entry.sh, plugins/spec-distill/tests/test_decompose_surface.sh, plugins/spec-distill/tests/test_distortion_devices.sh, plugins/spec-distill/tests/test_finish_commit_roadmap.sh, plugins/spec-distill/tests/test_finish_pr_merge.sh, plugins/spec-distill/tests/test_finishing_block_scope.py, plugins/spec-distill/tests/test_framing_raw_source.sh, plugins/spec-distill/tests/test_fresh_evidence.sh, plugins/spec-distill/tests/test_grammar_vs_markdown_it.sh, plugins/spec-distill/tests/test_handoff_design_mode.sh, plugins/spec-distill/tests/test_handoff_kill_switch.sh, plugins/spec-distill/tests/test_intent_layers_release.sh, plugins/spec-distill/tests/test_intent_sync_blocks.sh, plugins/spec-distill/tests/test_interview_raw_source_entry.sh, plugins/spec-distill/tests/test_interview_state.py, plugins/spec-distill/tests/test_interview_state_flow.sh, plugins/spec-distill/tests/test_ledger_root.sh, plugins/spec-distill/tests/test_legacy_names.py, plugins/spec-distill/tests/test_overdesign_rubric.sh, plugins/spec-distill/tests/test_plain_gate_templates.sh, plugins/spec-distill/tests/test_pm_interview_entry.sh, plugins/spec-distill/tests/test_proceed_gate_adopters.sh, plugins/spec-distill/tests/test_r2_bypass_residue.py, plugins/spec-distill/tests/test_raw_source.py, plugins/spec-distill/tests/test_raw_source_profiles.sh, plugins/spec-distill/tests/test_raw_source_text.py, plugins/spec-distill/tests/test_readme_sync.sh, plugins/spec-distill/tests/test_request_framing_entry.sh, plugins/spec-distill/tests/test_request_framing_open.sh, plugins/spec-distill/tests/test_rereview_cap_consistency.sh, plugins/spec-distill/tests/test_research_agents_frontmatter.sh, plugins/spec-distill/tests/test_research_claims_contract.sh, plugins/spec-distill/tests/test_resume_candidate_names.sh, plugins/spec-distill/tests/test_review_entry.py, plugins/spec-distill/tests/test_review_hook_removed.py, plugins/spec-distill/tests/test_reviewing_brief_skill.sh, plugins/spec-distill/tests/test_reviewing_spec_design_only.sh, plugins/spec-distill/tests/test_reviewing_spec_disclosure.sh, plugins/spec-distill/tests/test_reviewing_spec_entry_fence.sh, plugins/spec-distill/tests/test_roadmap_draft_entry.py, plugins/spec-distill/tests/test_roadmap_draft_skill.sh, plugins/spec-distill/tests/test_roadmap_ontology.py, plugins/spec-distill/tests/test_roadmap_render.py, plugins/spec-distill/tests/test_roadmap_write.sh, plugins/spec-distill/tests/test_roadmap_write_check.py, plugins/spec-distill/tests/test_saturation_reference.sh, plugins/spec-distill/tests/test_seed_at_path_handoff.sh, plugins/spec-distill/tests/test_seed_body_placeholder.py, plugins/spec-distill/tests/test_seed_cut_table.sh, plugins/spec-distill/tests/test_seed_grammar_crosscheck.py, plugins/spec-distill/tests/test_seed_input_provenance.sh, plugins/spec-distill/tests/test_seed_provenance.sh, plugins/spec-distill/tests/test_seed_review_log.sh, plugins/spec-distill/tests/test_seed_trust_boundary.sh, plugins/spec-distill/tests/test_skepticism_module.sh, plugins/spec-distill/tests/test_spec_review_bundle.sh, plugins/spec-distill/tests/test_spec_review_commit_fence.sh, plugins/spec-distill/tests/test_stage_prose_trim.sh, plugins/spec-distill/tests/test_stage_read_budget.sh, plugins/spec-distill/tests/test_stage_split.sh, plugins/spec-distill/tests/test_stale_terms.sh, plugins/spec-distill/tests/test_state_path.sh, plugins/spec-distill/tests/test_state_storage_e2e.sh, plugins/spec-distill/tests/test_steelman_builder_scope.sh, plugins/spec-distill/tests/test_web_kill_switch.sh, shared/settings/brief_body.py, shared/settings/legacy_names.py, shared/settings/section6.py, shared/tests/test_docreview_profiles.sh | C3 · D5 · D7 · D8 · D9 · D10 · D11 · D13 · D14 · D16 · D17 · D18 · D21 · D24 · D25 · D27 · D29 · D33 · D35 · OQ2 · OQ4 · OQ5 · OQ6 · OQ8 · OQ9 · OQ12 · RC32 · RC40 · RC49 · RC77 · RC80 · RC81 · RC82 · RC95 · RC96 · RC98 · K1 · K2 · K4 · K7 · K8 · K10 · K12 · K13 · K14 · K19 · K23 · S1 · S2 · S3 · S4 · S6 · S7 · S8 · S10 · S11 · S12 · S17 · S20 · S22 · S25 · S27 · S30 · S32 · «survey» | 판을 적는 순서(E1) · 다시 열기로 한 닫힌 항목(E8) · 고칠 때 함께 볼 앞선 결정 31건(E8 — `records-result.md` 처분표의 「넘김 E6」 행) | 고친 README 와 앞단 skill 의 글 · 처분 기록(E9) | 발견 273건(중복 포함) — 피해 높음 9 · 중간 66 | E2 · E3 · E4 · E5 · E7 · E8 | skill 크기 줄이기 E3 · E4 가 이 뒤에 나눈다. E2 의 둘째 PR 뒤에 시작한다 | 08 · 09 · 10 · 13 · 14 · 19 · 20 · 55 조사 | 없음 | 없음 |
| E7 | 지휘 문서와 스크립트 | 묶음 | 지휘자가 없는 명령을 권하거나 확인하지 못한 것을 사실로 말하지 않고, 남의 기록을 지우지 않는다 | 한다 새 형식에서만 생기는 수리 9건을 재현해 먼저 고치기 · R5 로 미뤄진 작은 수리 · 거절 글의 없는 명령 · 지우지 못한 사본 · git 오류를 다르게 읽는 것 · 잘리는 판정 줄 · 현황판의 절대경로 · 지휘 문서끼리 어긋난 곳 · 원칙 번호 걷기 · 이슈 #265 · #457 · #492 · #468 · 상태 도구의 판 번호 줄로 판을 정하라는 `conducting-step-5.md` 의 문장 고치기(E1 설계가 넘김 — PR #507 머지 뒤) · 다시 본 「하지 않음」 가운데 E7 몫과 `## 미룸` 안에 붙는 참고 표의 읽는 쪽(`records-result.md` 의 「다시 본 「하지 않음」」 · 「새로 본 것」) / 안 한다 새 기능 · 옛 형식 로드맵 옮기기와 재측정(지휘 맥락 경제 R5) · team-files.md 와 conductor-dispatch.md 나누기 · Lookout 화면 | E1 | feature/stale-conducting, feature/stale-conducting-cleanup | plugins/spec-distill/agents/integration-reviewer.md, plugins/spec-distill/references/conducting-manual.md, plugins/spec-distill/references/conducting-step-1.md, plugins/spec-distill/references/conducting-step-2.md, plugins/spec-distill/references/conducting-step-3.md, plugins/spec-distill/references/conducting-step-4.md, plugins/spec-distill/references/conducting-step-5.md, plugins/spec-distill/references/conducting-step-6.md, plugins/spec-distill/references/conducting-team.md, plugins/spec-distill/references/conducting.md, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/references/conductor-remote.md, plugins/spec-distill/references/conductor-state-branch.md, plugins/spec-distill/references/epic-handoff.md, plugins/spec-distill/references/redecompose.md, plugins/spec-distill/references/roadmap-ontology.md, plugins/spec-distill/references/team-files.md, plugins/spec-distill/references/user-words.md, plugins/spec-distill/scripts/branch_tip.py, plugins/spec-distill/scripts/check_bundle_coverage.py, plugins/spec-distill/scripts/conductor_branch.py, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/scripts/conductor_state.py, plugins/spec-distill/scripts/conductor_status.py, plugins/spec-distill/scripts/control_plane.py, plugins/spec-distill/scripts/gh_repo.py, plugins/spec-distill/scripts/job_results.py, plugins/spec-distill/scripts/leader_seat.py, plugins/spec-distill/scripts/lookout_collect.py, plugins/spec-distill/scripts/lookout_doc.py, plugins/spec-distill/scripts/lookout_epics.py, plugins/spec-distill/scripts/merge_check.py, plugins/spec-distill/scripts/merge_prep.py, plugins/spec-distill/scripts/merged_pr_range.py, plugins/spec-distill/scripts/owner_record.py, plugins/spec-distill/scripts/qg_review_state.py, plugins/spec-distill/scripts/review_intents.py, plugins/spec-distill/scripts/roadmap_status.py, plugins/spec-distill/scripts/rules_copy.py, plugins/spec-distill/scripts/start_bundle.py, plugins/spec-distill/scripts/team_check.py, plugins/spec-distill/scripts/team_rules.py, plugins/spec-distill/scripts/team_status.py, plugins/spec-distill/scripts/team_write.py, plugins/spec-distill/scripts/user_words.py, plugins/spec-distill/scripts/walk_table.py, plugins/spec-distill/scripts/workflow_superpowers.py, plugins/spec-distill/skills/epic-conductor/, plugins/spec-distill/tests/evals/, plugins/spec-distill/tests/fixtures/sweep_anchor_fixtures.py, plugins/spec-distill/tests/fixtures/team_repo.sh, plugins/spec-distill/tests/test_bundle_coverage.sh, plugins/spec-distill/tests/test_conducting_loop.sh, plugins/spec-distill/tests/test_conducting_reference.sh, plugins/spec-distill/tests/test_conductor_branch.py, plugins/spec-distill/tests/test_conductor_cross.py, plugins/spec-distill/tests/test_conductor_dispatch_reference.sh, plugins/spec-distill/tests/test_conductor_ledger.py, plugins/spec-distill/tests/test_conductor_state.py, plugins/spec-distill/tests/test_conductor_state_branch_docs.py, plugins/spec-distill/tests/test_conductor_status.py, plugins/spec-distill/tests/test_conductor_sync.py, plugins/spec-distill/tests/test_control_plane.sh, plugins/spec-distill/tests/test_coverage_scope.py, plugins/spec-distill/tests/test_end_gates.sh, plugins/spec-distill/tests/test_epic_conductor_skill.sh, plugins/spec-distill/tests/test_handover_repairs.sh, plugins/spec-distill/tests/test_human_gate_e2e.sh, plugins/spec-distill/tests/test_human_judge.py, plugins/spec-distill/tests/test_job_results.sh, plugins/spec-distill/tests/test_leader_seat.py, plugins/spec-distill/tests/test_merge_check.sh, plugins/spec-distill/tests/test_model_routing_docs.py, plugins/spec-distill/tests/test_no_wall_clock.sh, plugins/spec-distill/tests/test_parallel_recommend_docs.sh, plugins/spec-distill/tests/test_probe_sweep_residue.sh, plugins/spec-distill/tests/test_qg_review_reference.sh, plugins/spec-distill/tests/test_qg_review_state.py, plugins/spec-distill/tests/test_repo_defaults.py, plugins/spec-distill/tests/test_repo_literals.sh, plugins/spec-distill/tests/test_review_handoff_order.sh, plugins/spec-distill/tests/test_roadmap_migrate.py, plugins/spec-distill/tests/test_roadmap_model.py, plugins/spec-distill/tests/test_roadmap_status.sh, plugins/spec-distill/tests/test_session_fixture.py, plugins/spec-distill/tests/test_start_bundle.sh, plugins/spec-distill/tests/test_team_coverage.sh, plugins/spec-distill/tests/test_team_docs.py, plugins/spec-distill/tests/test_team_files.py, plugins/spec-distill/tests/test_team_rules.py, plugins/spec-distill/tests/test_team_status.sh, plugins/spec-distill/tests/test_team_status_stub.sh, plugins/spec-distill/tests/test_team_sync.sh, plugins/spec-distill/tests/test_team_tasks.sh, plugins/spec-distill/tests/test_team_write.sh, plugins/spec-distill/tests/test_user_words.py, plugins/spec-distill/tests/test_walk_docs.py, plugins/spec-distill/tests/test_workflow_superpowers.py, shared/settings/repo_defaults.py, shared/settings/roadmap_model.py, shared/settings/team_layout.py | C3 · D5 · D7 · D8 · D9 · D10 · D11 · D13 · D14 · D16 · D17 · D18 · D19 · D23 · D24 · D25 · D27 · D29 · D33 · OQ2 · OQ4 · OQ5 · OQ6 · OQ7 · OQ8 · OQ9 · OQ10 · RC3 · RC5 · RC9 · RC10 · RC20 · RC45 · RC69 · RC86 · RC87 · RC88 · RC89 · RC91 · RC92 · K1 · K2 · K4 · K5 · K6 · K7 · K8 · K10 · K11 · K14 · K19 · S1 · S2 · S3 · S4 · S6 · S7 · S8 · S10 · S11 · S12 · S15 · S19 · S20 · S22 · S25 · S27 · S30 · «survey» | 판을 적는 순서(E1) · 다시 열기로 한 닫힌 항목(E8) · 고칠 때 함께 볼 앞선 결정 15건(E8 — `records-result.md` 처분표의 「넘김 E7」 행) · 상태 도구의 판 번호 줄로 판을 정하라는 `conducting-step-5.md` 의 문장(E1) | 고친 지휘 문서 · 처분 기록(E9) | 발견 214건(중복 포함) — 피해 높음 8 · 중간 60 | E2 · E3 · E4 · E5 · E6 · E8 | 열린 PR #495 의 파일은 머지 뒤에(#507 · #509 는 2026-12-24 에 머지됐다), 새 형식 9건은 지휘 맥락 경제 E5 의 머지 전에 고친다 | 11 · 12 · 21 · 22 · 54 조사 | 없음 | 없음 |
| E8 | 로드맵 · 이슈 · 메모리 · 남은 브랜치 | 묶음 | 도는 로드맵과 이슈, Claude 메모리가 이미 끝났거나 틀린 일을 가리키지 않는다 | 한다 이슈 26개와 메모리 165개의 처분 목록을 보여 한 번에 승인받고 승인한 것만 바꾸기(메모리는 먼저 백업) · 「하지 않음」 으로 닫힌 것 가운데 틀린 정보를 주는 항목 묻기 · 남은 이름 있는 로컬 브랜치 묻기 · 꼴이 깨졌거나 어긋난 로드맵 고치기 · 지휘 맥락 경제 E5 가 새 형식 9건(E7)을 기다린다고 적기 · 가를 수 없는 미룬 일은 「확인 못 함」 으로 옮기기 / 안 한다 메모리 내용을 레포에 커밋하기 · 워크트리와 임시 폴더 정리(conductor-resource-use 설계) · 끝난 설계문서 다시 쓰기 | 없음 | feature/stale-records | docs/qg-intent-answers/, docs/superpowers/specs/2026-12-08-qg-generated-files-design.md, docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md, docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/roadmap.md, docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md, docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md, docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md, docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md, docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md, docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md | C1 · C3 · D4 · D6 · D12 · D15 · D18 · D19 · D20 · D26 · D30 · D32 · D33 · D34 · OQ3 · OQ7 · OQ11 · RC24 · RC27 · RC28 · RC30 · RC44 · RC47 · RC61 · RC74 · RC90 · RC100 · K3 · K6 · K15 · K16 · K18 · K22 · S1 · S5 · S9 · S12 · S15 · S16 · S21 · S26 · S29 · S30 · S31 · «survey» | 없음 | 다시 열기로 한 항목(해당 영역 에픽이 받는다) | 발견 146건(중복 포함) — 피해 높음 5 · 중간 49 | 모두 | 플러그인을 고치지 않아 E1 을 기다리지 않는다 | 27 · 28 · 31 – 37 · 41 – 46 조사 | 조사 — 목록을 보여 한 번에 승인받고, 승인한 것만 바꾼 뒤 결과를 적는다 | docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/records-result.md |
| E9 | 마무리 | 묶음 | 영역을 걸친 문장이 한꺼번에 맞고, 이번에 찾은 것이 하나도 처리되지 않은 채 남지 않는다 | 한다 끄기 변수 표를 읽지 못했을 때의 질문을 진입 skill 여덟과 그 테스트에서 한 PR 로 고치기 · 두 플러그인의 테스트가 함께 보는 README 의 원칙 번호 걷기 · 찾은 것마다 고침 · 지움 · 이유 적고 닫음이 적혔는지 세기 · 이 로드맵이 받은 이슈 닫기 · 다시 본 「하지 않음」 가운데 E9 몫(`records-result.md`) · 이 레포를 workspace 뿌리로 옮기는 손일(돌고 있는 세션이 없을 때 사용자와 함께) · E8 이 열린 PR 때문에 기다리게 둔 화면 글 로드맵의 글 다섯 건 고치기(`records-result.md` 의 「기다림」 행) · 화면 글 로드맵이 지우기로 한 `tools/plain-language/` 가 정말 지워졌는지 보기 / 안 한다 새로 찾기 · 새 검사 만들기 | E2, E3, E4, E5, E6, E7, E8 | feature/stale-closing | docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E10.md, docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E9.md, docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md, plugins/quality-gates/skills/artifact-critique/SKILL.md, plugins/quality-gates/skills/quality-pipeline/SKILL.md, plugins/quality-gates/tests/test_governance_no_capability_caps.sh, plugins/spec-distill/README.md, plugins/spec-distill/skills/context-build/SKILL.md, plugins/spec-distill/skills/epic-conductor/SKILL.md, plugins/spec-distill/skills/intent-sync/SKILL.md, plugins/spec-distill/skills/roadmap-draft/SKILL.md, plugins/spec-distill/skills/roadmap-status/SKILL.md, plugins/spec-distill/skills/spec-review/SKILL.md, plugins/spec-distill/tests/test_roadmap_status.sh, shared/entry/entry_preflight.py, shared/tests/test_switch_tables.sh, shared/tests/test_writer_trust_notice.sh | C1 · C2 · C3 · D11 · D22 · D23 · D29 · D33 · D35 · OQ2 · OQ5 · OQ13 · RC62 · K10 · K17 · K19 · K23 · S1 · S4 · S13 · S14 · S18 · S19 · S25 · S30 · S32 · S33 · «survey» | E2 – E8 의 처분 기록 | 없음 | 발견 2건(중복 포함) — 피해 높음 0 · 중간 1 | 없음(순서 마지막) | 여러 영역의 파일을 함께 고친다 | OQ13 · 53 조사의 짝 표 | 없음 | 없음 |

고친 횟수: 0
승인: 「승인」

경로 근거(2026-12-24 origin/main 1f26c55e0 을 합친 사본에서 확인):
- E1 — CLAUDE.md 23행 판 올림 규칙 · commit-conventions.md 61행 · conductor-dispatch.md 43행. `Unreleased` 는 산 파일에 아직 0건이다. 새 스크립트의 자리는 설계에서 정한다
- E2 — README.md 32–34행(spec-distill 줄 없음) · 59행(없는 폴더) · commit-conventions.md 17행 · plugin-authoring.md 11행
- E3 — project-init 이름을 적은 산 파일을 찾기로 전수 확인했다. 그 가운데 spec-distill README 218 · 342 · 451행과 지휘 스크립트의 언급은 E6 · E7 이 고친다
- E4 — verdict.py `new_failures_of` · quality-pipeline SKILL 의 `Scope transparency` 문단 · 원칙 번호가 든 파일 찾기
- E5 — docreview_state.py `_section_span` · run-all.sh 끝 줄 · 리뷰 기록 폴더를 쓰는 테스트 다섯
- E6 — interview_state.py 226 · 236행 · context-build SKILL 630행 · seed 스크립트 셋 1,080줄
- E7 — conductor_branch.py 226 · 1023행 · merge_check.py `drop_copy` · roadmap_status.py `is_ancestor` · conductor_state.py 447행 · workflow_superpowers.py 97행
- E8 — framing 로드맵 125행 · leader-step-guides 설계의 AC36 줄
- E9 — 끄기 변수 질문이 든 SKILL 여덟과 test_switch_tables.sh 245행 · README 434 · 435행과 test_writer_trust_notice.sh 96 – 102행 · test_roadmap_status.sh 2151행
조사 뒤 머지된 PR 이 발견 222건이 가리키는 파일 46개를 고쳤다. 이미 고쳐진 것이 섞여 있어 에픽마다 고치기 직전에 다시 확인한다.
동시에 가는 에픽(E2 · E4 · E5 · E6 · E7 · E8)끼리는 README 까지 세어 경로 예약이 겹치지 않는다. 겹침은 순서를 정한 짝(E1 · E3 · E9 와 나머지)에만 있다. 판 번호 파일 · CHANGELOG · docs/removed-tests.md 에 줄을 더하는 것은 세지 않았다.
다른 로드맵과의 겹침: 화면 글 걷기 E9 – E11(진행 중, PR 전)이 E4 · E5 · E6 과, 지휘 맥락 경제 E4 의 `feature/team-layout-wording` · E5 · E6 이 E7 과, skill 크기 줄이기 E2 – E6 이 E4 · E6 · E7 · E9 와 겹친다. PR 이 열린 것만 기다린다.
대화에서 온 근거: E3 — 워크트리 정리 · 화면 글 걷기 · skill 크기 줄이기 세션이 각자의 범위에서 project-init 몫을 뺐다고 알려 왔다
대화에서 온 근거: E8 — 이슈와 메모리의 처분 목록 초안이 레포 밖에 있다. 메모리 목록은 커밋하지 않는다

## 생성 기록

- docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E1.md
- docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E2.md
- docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E3.md
- docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E4.md
- docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E5.md
- docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E6.md
- docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E7.md
- docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E8.md
- docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/E9.md
- docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md
