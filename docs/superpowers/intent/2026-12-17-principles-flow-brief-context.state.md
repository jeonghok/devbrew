---
type: context-state
seed: docs/superpowers/intent/2026-12-15-principles-flow-intent.md
session_id: c73f734b-e502-43af-9449-9469d4c6afa0
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "S1", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "S5", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "S8", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "S6", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "S13", reopened: 0, reopen_log: []}
  derived:
    - {name: worker_load_map, rationale: "일꾼 길(세션 · 하위 agent · 리더 · 압축 뒤)마다 어느 CLAUDE.md 사본이 실리는가 — 정본 자리를 정하는 전제", status: closed, evidence: "S9", reopened: 1, reopen_log: [{round: 3, reason: "agents dispatched by a worker do not receive the start bundle (RC25)", conflicts_with: S2}]}
    - {name: target_repo_portability, rationale: "플러그인 동작이므로 CLAUDE.md 없음 · AGENTS.md · 크기 · .claude 쓰기 경계에서도 성립해야 한다", status: closed, evidence: "S5", reopened: 0, reopen_log: []}
    - {name: rule_write_promotion_trigger, rationale: "규칙 쓰기 · 승격 후보 보기를 지휘 걸음의 어느 자리에서 누가 부르나, 반례 관문을 우회한 길을 막을까", status: closed, evidence: "S10", reopened: 0, reopen_log: []}
    - {name: running_worker_resync, rationale: "「묶음 낡음」 이 CLAUDE.md 를 보지 않음 · 걸음 6 계기 · 있는 전달 길(hc send · task 경계 merge)", status: closed, evidence: "S7", reopened: 0, reopen_log: []}
    - {name: installed_repo_migration, rationale: "틀은 없을 때만 깔린다 — 이미 깐 레포 · devbrew 자신에 어떻게 옮기나", status: closed, evidence: "S11 · S14", reopened: 1, reopen_log: [{round: 6, reason: "S12(devbrew 원칙을 HANDBOOK 으로) 가 앞선 사용자 결정 B31(HANDBOOK 은 틀과 같은 글)과 부딪힌다 — RC36", conflicts_with: S12}]}
    - {name: prior_decisions_alignment, rationale: "E4 · E5 · PR #455 · K2 · OQ40 · D33 · .claude/rules 비목표와의 정합", status: closed, evidence: "S3 · S4", reopened: 0, reopen_log: []}
    - {name: internal_research, rationale: "레포 주장(repo_claims) 첫 산출 — 조사 행위가 함의", status: closed, evidence: "S6", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: open_questions
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 1, repo_researcher: 3, open_researcher: 1}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage_mapper, round: 1, batch: 1, changed: [], opened: [OQ1, OQ2, OQ3], summary: "derived 차원 여섯 제안 · 다시 검증할 것 다섯을 레포 주장 RC1–RC14 로 확인 · 웹 근거 여섯(1차, 본체가 web-fetch 로 다시 확인)"}
    - {n: 2, device: orchestrator, round: 2, batch: 3, changed: [OQ1], opened: [], summary: "실측 RC15 — 하위 agent 는 리더 세션 시작 때 CLAUDE.md 사본을 받는다"}
    - {n: 3, device: open_researcher, round: 2, batch: 4, changed: [], opened: [OQ4, OQ6], summary: "바깥 선례 — 지시 파일은 시작 때 한 번 · 필수 규칙은 버전 관리 지시 파일 · 실행 중 재적재 장치 없음 · 플러그인 뿌리 CLAUDE.md 안 실림"}
    - {n: 4, device: blind_spot_prober, round: 2, batch: 4, changed: [], opened: [OQ4, OQ5, OQ6], summary: "숨은 가정 일곱 · 실패 양식 다섯 — 옛판·새판 겹침 · 승격 계산 맹점 · 계기 감지 없음 · 대상 레포 지시 파일 자리 다양"}
    - {n: 5, device: orchestrator, round: 2, batch: 5, changed: [], opened: [], summary: "웹 근거 재확인 · 레포 주장 RC16–RC19 확인"}
    - {n: 6, device: steelman_builder, round: 3, batch: 6, changed: [], opened: [OQ7, OQ8, OQ9], summary: "양쪽 논거 — 추천 보완(refined) · 전제 P5 충돌 · 빠진 전제 다섯"}
    - {n: 7, device: orchestrator, round: 3, batch: 7, changed: [], opened: [], summary: "실측 RC28 — 하위 폴더에서 시작한 세션은 위 CLAUDE.md 의 @가져오기를 펼치지 않는다(2.1.348) · 레포 주장 RC21–RC27 · 웹 근거 재확인"}
    - {n: 8, device: orchestrator, round: 6, batch: 8, changed: [], opened: [], summary: "실측 RC29 · RC30 — @가져오기가 AGENTS.md 배치 둘과 하위 agent 에서도 펼쳐진다"}
    - {n: 9, device: repo_researcher, round: 6, batch: 9, changed: [OQ9, OQ12, OQ14, OQ18], opened: [OQ19], summary: "PR #455 · E4 대조 — HANDBOOK 을 틀과 같은 글로 두는 앞선 결정 B31 과 S12 가 부딪힌다 · OQ41 · OQ48 은 E4 가 닫았다 · 승격 후보는 출처 수를 센다"}
    - {n: 10, device: repo_researcher, round: 6, batch: 9, changed: [OQ12], opened: [], summary: "되풀이된 교훈 표본 14묶음 — 글자가 같은 것 0 · 로드맵을 넘는 것 12 · 후보 계산은 0줄"}
    - {n: 11, device: repo_researcher, round: 6, batch: 9, changed: [OQ16], opened: [], summary: "받은 고침 줄은 세션 길에만 있고 스크립트가 읽지 않는다 · 묶음을 다시 받아 맞추면 묶음 낡음이 사라진다"}
    - {n: 12, device: orchestrator, round: 6, batch: 10, changed: [OQ13], opened: [], summary: "실측 RC62 — 옛 글과 새 글이 겹치면 문장 없이도 새 글을 따랐다(짧은 맥락)"}
  saturation_log:
    - {k: 1, round: 5, verdict: not_saturated, basis: "묶음 6(조사 6)이 결정을 바꾸고 열었다 · PR #455 와 E4 의 바뀐 파일 꼴을 어느 조사도 열어 보지 않았다", gaps: [{device: orchestrator, may_change: [OQ7, OQ8, OQ10], look_at: "@가져오기 실제 배치 실측"}, {device: repo-researcher, may_change: [OQ12, OQ14, OQ15, OQ18], look_at: "PR #455 diff 와 E4 남은 계획 대조"}, {device: orchestrator, may_change: [OQ13], look_at: "옛판 · 새판 겹침 실측"}, {device: repo-researcher, may_change: [OQ11, OQ12], look_at: "지난 로드맵에서 되풀이된 교훈 세기"}, {device: repo-researcher, may_change: [OQ16], look_at: "메시지가 닿고 반영된 흔적"}], user_choice: null}
    - {k: 2, round: 6, verdict: not_saturated, basis: "묶음 9 가 OQ12 · OQ14 · OQ15 · OQ16 · OQ17 · OQ18 을 바꾸고 OQ19 를 열었다 · 묶음 10 이 OQ13 을 바꿨다", gaps: [{device: orchestrator, may_change: [OQ13], look_at: "긴 맥락 · 압축 뒤 · 판단 규칙 · 부모 사본 하위 agent 에서 겹침 실측"}, {device: steelman-builder, may_change: [OQ12], look_at: "계산을 넓힌다 대 리더 판단을 앞에"}, {device: repo-researcher, may_change: [OQ18, OQ14, OQ15], look_at: "PR #455 머지 뒤 E4 계획 · 설계"}, {device: orchestrator, may_change: [OQ16], look_at: "SendMessage · hc send 배달 실측"}, {device: open-researcher, may_change: [OQ15, OQ17], look_at: "아래 agent 에 넘길 줄을 고르는 바깥 사례"}], user_choice: S15}
  open_decisions:
    - {id: OQ1, text: "내려가는 길을 어느 일꾼 길까지 덮나 — 세션 길(에픽 브랜치 사본) · 하위 agent 길(리더 세션 사본)", dimension: worker_load_map, status: resolved, resolved_by: S2}
    - {id: OQ2, text: "앞선 로드맵의 결정(시작 묶음으로 싣기 D14 · D33, .claude/rules 를 만들지 않는다)을 이번 일의 테두리로 그대로 따를까", dimension: prior_decisions_alignment, status: resolved, resolved_by: S3}
    - {id: OQ3, text: "역할을 둘로 줄이는 PR #455 의 결과(leader · worker)를 전제로 설계할까", dimension: prior_decisions_alignment, status: resolved, resolved_by: S4}
    - {id: OQ4, text: "레포 전체 원칙의 정본을 HANDBOOK 과 CLAUDE.md 중 어디에 모을까", dimension: landscape, status: resolved, resolved_by: S5}
    - {id: OQ5, text: "맹점 조사가 짚은 위험 가운데 설계가 다룰 것", dimension: blind_spot, status: resolved, resolved_by: S6}
    - {id: OQ6, text: "도는 일꾼에게 새 원칙을 무엇으로 전할까 — 메시지 · 멈추고 다시 보내기 · 다음 경계에서", dimension: running_worker_resync, status: resolved, resolved_by: S7}
    - {id: OQ7, text: "정본을 HANDBOOK 으로 둔 결정을 유지 · 보완 · 전환 · 보류 중 무엇으로 할까", dimension: skepticism, status: resolved, resolved_by: S8}
    - {id: OQ8, text: "담당자가 다시 띄우는 구현 · 리뷰 agent 에게도 원칙을 내려보낼까", dimension: worker_load_map, status: resolved, resolved_by: S9}
    - {id: OQ9, text: "무엇이 HANDBOOK 으로 가고 무엇이 지시 파일에 남는가 — devbrew 의 CLAUDE.md 원칙을 이번 일에서 옮길까, 가져오는 줄은 누가 넣나", dimension: installed_repo_migration, status: resolved, resolved_by: S12}
    - {id: OQ10, text: "@가져오기 줄을 대상 레포의 지시 파일에 누가 넣나 — 플러그인이 사용자 확인 뒤 · 안내만", dimension: installed_repo_migration, status: resolved, resolved_by: S11}
    - {id: OQ11, text: "리더가 승격 후보를 언제 보나 — 에픽 머지 때마다 · 로드맵 끝에 · 규칙을 쓸 때마다", dimension: rule_write_promotion_trigger, status: resolved, resolved_by: S10}
    - {id: OQ12, text: "승격 후보를 무엇으로 고르나 — 글자 같음 · 한 팀만 세는 계산을 넓힐지, 리더 판단을 앞에 두고 계산은 돕게 할지", dimension: rule_write_promotion_trigger, status: open, resolved_by: null}
    - {id: OQ13, text: "옛 글과 새 글이 겹칠 때 묶음의 글이 앞선다는 문장을 어디에 어떤 꼴로 두나", dimension: worker_load_map, status: open, resolved_by: null}
    - {id: OQ14, text: "원칙이 쌓일 때 묶음의 크기와 고르기를 어떻게 하나 — E4 의 OQ41 · OQ48 과 함께", dimension: prior_decisions_alignment, status: open, resolved_by: null}
    - {id: OQ15, text: "담당자가 아래 agent 에게 넘길 관련 줄을 고르는 기준은 무엇인가", dimension: worker_load_map, status: open, resolved_by: null}
    - {id: OQ16, text: "도는 일꾼에게 메시지로 무엇을 보내고, 받는 쪽이 놓친 것을 리더가 어떻게 아나", dimension: running_worker_resync, status: open, resolved_by: null}
    - {id: OQ17, text: "#444 원칙의 산문을 HANDBOOK 한 줄 꼴로 옮길 때 무엇이 남고 무엇이 빠지나", dimension: installed_repo_migration, status: open, resolved_by: null}
    - {id: OQ18, text: "E4 와 PR #455 가 머지된 뒤 바뀐 파일 꼴에서 이 결정들이 그대로 서는가", dimension: prior_decisions_alignment, status: open, resolved_by: null}
    - {id: OQ19, text: "devbrew 의 HANDBOOK 이 플러그인 틀과 달라져도 되나 — 앞선 결정 B31 과 이번 S12 · S10 의 충돌", dimension: installed_repo_migration, status: resolved, resolved_by: S14}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "두 길 다 (권장) — 세션 길과 하위 agent 길 모두 기본 브랜치의 최신 원칙을 받게 한다"
  - id: S3
    source: chosen
    round: 1
    text: "그대로 둔다 (권장) — 시작 묶음으로 싣기 · .claude/rules 안 만듦을 테두리로 둔다"
  - id: S4
    source: chosen
    round: 1
    text: "역할 수와 무관하게 (권장) — 원칙이 역할 문서에 기대지 않게 설계한다"
  - id: S5
    source: chosen
    round: 2
    text: "HANDBOOK 으로 (권장) — 레포 전체 원칙의 정본을 HANDBOOK 으로 모은다"
  - id: S6
    source: chosen
    round: 2
    text: "옛판·새판 겹침, 승격 계산 맹점, 변경 감지 없음, 원칙이 쌓여 준수 하락 — 설계가 다룰 위험 넷 모두"
  - id: S7
    source: chosen
    round: 2
    text: "메시지로 알린다 (권장) — 리더가 바뀐 원칙 줄을 세션 길은 hc send, 하위 agent 길은 SendMessage 로 보낸다"
  - id: S8
    source: chosen
    round: 3
    text: "보완 (builder·orchestrator 추천) — 정본은 HANDBOOK 하나로 두고, 팀 밖 세션에 닿는 범위를 레포 맨 위에서 시작한 Claude Code 세션으로 적고, 지시 파일이 늘 CLAUDE.md 라는 가정을 버리고, 겹치면 묶음의 글이 이긴다고 밝힌다"
  - id: S9
    source: chosen
    round: 4
    text: "관련 줄만 넘긴다 (권장) — 담당자가 아래 agent 에게 보내는 글에 그 일에 닿는 원칙 줄을 골라 싣는다"
  - id: S10
    source: chosen
    round: 4
    text: "에픽이 머지될 때마다 (권장) — 지휘 걸음 6(머지 뒤)에서 리더가 승격 후보를 본다"
  - id: S11
    source: chosen
    round: 4
    text: "묻고 넣는다 (권장) — HANDBOOK 을 처음 깔 때 넣을 파일과 줄을 보이고 사용자가 좋다고 하면 같은 PR 에 넣는다"
  - id: S12
    source: chosen
    round: 4
    text: "이번에 옮긴다 (권장) — devbrew CLAUDE.md 「원칙」 절을 HANDBOOK 줄 꼴로 옮기고 그 자리에 가져오는 줄을 둔다"
  - id: S13
    source: chosen
    round: 5
    text: "이대로 넘긴다 — 열린 질문 일곱을 설계 단계로 넘긴다"
  - id: S14
    source: chosen
    round: 6
    text: "달라져도 된다 (Recommended) — devbrew 의 HANDBOOK 에 devbrew 만의 원칙을 담아 플러그인 틀과 달라지게 한다"
  - id: S15
    source: chosen
    round: 7
    text: "충분하다고 보고 끝낸다 (Recommended) — 반복 빈 곳(OQ13)과 나머지 넷을 설계의 입력으로 넘기고 결과 문서로 간다"
  - id: S16
    source: chosen
    round: 7
    text: "spec 하나로 — 이 일을 설계문서 하나로 진행하고 로드맵을 만들지 않는다"
  - id: S17
    source: chosen
    round: 8
    text: "고친다 — 압축 뒤 묶음 다시 받기 — 일꾼 지침에 「압축 뒤에는 시작 묶음을 다시 받는다」 한 줄을 더해 있는 경로를 쓰고, 「앞선다」 가 먹히는지는 설계 때 잰다"
  - id: S18
    source: chosen
    round: 9
    text: "고친다 — 설계 질문으로 넘기기 — 아직 머지되지 않은 규칙 고침을 후보 검토에 넣을지와 늦게 머지된 규칙을 언제 다시 볼지를 승격 후보 열린 질문에 더한다"
  - id: S19
    source: chosen
    round: 9
    text: "고친다 — 설계 질문으로 넘기기 — 재개 때 걸음 6 목록에서 빠진 에픽의 승격 확인을 어떻게 지킬지를 열린 질문에 더한다"
  - id: S20
    source: chosen
    round: 9
    text: "고친다 — 로드 조건을 범위에 — 팀 밖 세션의 범위를 HANDBOOK 을 가져오는 지시 파일이 실제로 로드되는 세션으로 적고, AGENTS.md 자동 로드가 꺼진 경우 등을 밝힌다"
  - id: S21
    source: chosen
    round: 9
    text: "고친다 — 최신 확인 뒤 다시 받기 — 압축 뒤에는 일꾼 저장소에서 기본 브랜치 최신 상태를 확인하고 묶음을 다시 받는다. 확인하지 못하면 새 원칙을 받았다고 보지 않는다"
  - id: S22
    source: chosen
    round: 9
    text: "고친다 — HANDBOOK 틀에 둔다 — 다시 받으라는 줄을 플러그인이 까는 HANDBOOK 틀에 두어 압축 뒤 디스크에서 다시 실리게 한다"
  - id: S23
    source: chosen
    round: 10
    text: "고친다 — 목표 줄을 레포 맨 위에서 시작하고 HANDBOOK 을 가져오는 지시 파일이 실제로 로드되는 세션까지로 고치고, AGENTS.md 자동 로드가 꺼졌거나 다른 지시 파일이 앞서는 경우를 적는다"
  - id: S24
    source: chosen
    round: 10
    text: "고친다 — 범위로 적고 설계 때 잰다 — 가져오는 줄이 들어가 있고 로드되는 세션에서만 압축 뒤 다시 실린다고 적고, 가져온 HANDBOOK 의 압축 뒤 재로드를 설계 때 1차 실측한다"
  - id: S25
    source: chosen
    round: 10
    text: "고친다 — 있는 레포에도 보여 주고 넣기 — 이미 HANDBOOK 이 있는 레포에는 가져오는 줄을 보여 주는 자리에서 이 줄도 보여 주고 좋다고 하면 넣으며, devbrew HANDBOOK 에는 이번 PR 에서 넣는다"
confirm_repost_count: 0
brief_review_degradations: []
---

## 풀린 입력

~~~~
---
type: intent-seed
next_phase: spec-distill:context-build
audit_file: 2026-12-15-principles-flow-intent.audit.md
---

spec-distill 의 team 형식 로드맵에는 원칙과 규칙이 사는 자리(로드맵 폴더의 HANDBOOK.md, 팀마다의 RULES.md, 역할 문서)와 그 사이 계약(시작 묶음, 승격)이 있다. devbrew 에서는 그와 별도로 레포 맨 위 CLAUDE.md 에 원칙 절이 따로 생겼다. 그런데 원칙이 일꾼에게 제때 내려가지 않고, 팀에서 나온 규칙이 전체 원칙으로 올라가지도 않는다. 원칙의 자리도 CLAUDE.md 와 HANDBOOK.md 둘로 갈라져 서로를 가리키지 않는다.

다른 세션이 이슈로 남긴 확인은 이렇다. 시작 묶음은 역할 문서와 규칙을 기준 커밋에서 싣지만 레포 CLAUDE.md 는 싣지 않아서, 일꾼은 가지를 딴 날의 CLAUDE.md 사본을 읽는다. 기본 브랜치의 새 원칙은 열린 에픽 브랜치에 그 브랜치가 기본 브랜치를 합칠 때에야 닿는데, 그 합치기는 에픽이 머지될 때만 돌아서 로드맵 밖 PR 로 들어온 원칙은 다음 에픽 머지까지 기다린다. 팀 규칙을 쓰는 걸음도 지휘 걸음에 없다(리더 역할 문서의 한 줄뿐이다). 승격 후보를 내는 명령은 있지만 그것을 부르는 리더 걸음이 없고, HANDBOOK.md 는 머리말뿐이다. 최근 레포 원칙 하나(장치는 모델에게 틀린 정보를 넘기지 않는다)는 HANDBOOK 의 반례 확인을 거치지 않고 CLAUDE.md 로 바로 들어갔다 — 자리가 둘인 것 자체가 증상이다.

이번 일은 원칙이 일꼾에게 내려가는 길, 팀 규칙이 전체 원칙으로 올라가는 길, 원칙의 자리를 하나로 모으는 것 셋을 모두 푼다. (사용자 확인)

이번 일은 team 형식 로드맵의 길만 고치고 옛 형식의 보내는 글과 지휘 걸음은 고치지 않는다. (사용자 확인)

이 일은 devbrew 레포의 설정이 아니라 다른 레포에서도 도는 spec-distill 플러그인의 동작을 바꾸는 일이다. (사용자 확인)

원칙의 정본 자리는 지금 정하지 않고 컨텍스트 쌓기의 조사 뒤에 정한다. (사용자 확인)

기본 브랜치에 새 원칙이 머지되면 이미 일하는 일꾼에게도 리더가 그 원칙을 전하는 길을 둔다. (사용자 확인) 지금 형식 정본에서는 이미 일하는 일꾼에게 「묶음 낡음」 알림이 뜨고, 급하면 리더가 그 일꾼을 멈추고 다시 보낸다 — 다만 다시 보내기로는 시작 묶음에 실리는 것만 닿고, 지금은 레포 CLAUDE.md 원칙이 묶음에 실리지 않는다.

devbrew 는 다음 로드맵부터 team 형식을 쓰고, 이 일을 실제로 돌려 보는 확인은 그때 한다. (사용자 확인)

자리와 계약을 자세히 적으면 이렇다. 팀 규칙은 팀 폴더의 RULES.md 와 상태 브랜치의 규칙 사본(rules-add, rules-drop 명령이 고친다)에 있고, 역할 문서는 로드맵 폴더의 역할 폴더 안 CLAUDE.md 다. 시작 묶음(start_bundle.py)은 역할 문서, RULES.md, HANDBOOK.md 를 기준 커밋에서 읽어 싣는데, 일꾼 worktree 의 낡은 사본을 피하려는 설계다(형식 정본 team-files.md 의 9절과 15절). 승격은 team_rules.py candidates 가 출처가 둘 이상인 규칙을 후보로 내면 리더가 반례를 보고 HANDBOOK 으로 옮기는 PR 을 여는 길이다(같은 파일 7절). 이 시작 묶음은 team 형식에서만 돌고, 2026-12-10 의 기본 브랜치에는 team 형식 로드맵이 하나도 없어 devbrew 에서는 이 계약이 한 번도 돌지 않았다.

이슈는 해결 방안 후보 넷을 적었고 정하지 않았다 — 원칙의 정본 자리를 하나로 모으기(HANDBOOK 을 CLAUDE.md 원칙 절로 합치거나 CLAUDE.md 가 HANDBOOK 을 가리키게), 시작 묶음에 기준 커밋의 CLAUDE.md 원칙 절을 싣기, 기본 브랜치에 원칙이나 규칙 파일이 바뀌면 열린 에픽 브랜치에 알리기(지휘 걸음 6 의 합치기 계기를 넓히기), 지휘 걸음(예를 들어 에픽 머지 뒤 걸음 6 이나 7)에 규칙 쓰기와 승격 후보 보기를 한 줄로 두기. 이 넷은 이슈가 낸 후보일 뿐 사용자가 고른 것이 아니다.

이 회의의 저자는 정본을 CLAUDE.md 원칙 절에 두는 쪽이 낫다고 봤다 — Claude Code 가 모든 세션과 worktree 에서 저절로 읽으니 실어 나를 장치가 거의 필요 없고, HANDBOOK 은 없애거나 승격 목적지를 CLAUDE.md 로 바꾸며, 남는 낡은 사본 문제는 지휘 걸음 한 줄(기본 브랜치의 원칙이 바뀌면 열린 브랜치에 합치기)로 풀 수 있다는 것이다. 사용자는 이 의견을 고르지 않고 정본 자리를 조사 뒤에 정하기로 했다 — 저자의 의견이지 결정이 아니다.

관련 자료는 이슈 444(레포 CLAUDE.md 에 원칙을 더한 일), 이슈 393(이 확인이 나온 작업), 그리고 이슈 445 본문 끝에 붙은 세션 링크다 — 링크는 audit 의 덜어 낸 것 표에 남긴다.

이 일은 현재 진행 중인 팀 형식 수리 단계(conductor-context-economy 로드맵의 E4)가 끝난 뒤에 진행한다 — 그 수리가 같은 파일을 고치기 때문이다.

다시 검증할 것 — 이슈의 사실(시작 묶음이 CLAUDE.md 를 싣지 않는다, 승격을 부르는 걸음이 없다, HANDBOOK 이 비었다)은 2026-12-10 의 기본 브랜치를 본 것이라 지금 다시 봐야 한다.
하위 agent 길의 일꾼이 레포 CLAUDE.md 를 받는지는 아무도 실측하지 않았다.
플러그인은 대상 레포의 CLAUDE.md 꼴을 모르므로, 정본을 CLAUDE.md 에 두면 기계가 그 파일의 어디를 읽고 쓸지가, HANDBOOK 에 두면 Claude Code 가 저절로 읽지 않는 파일을 일꾼에게 어떻게 닿게 할지가 갈림길일 수 있다 — 저자의 추론이다.
정본이 정해진 뒤 devbrew 자신의 CLAUDE.md 원칙과 HANDBOOK 을 이번 일에서 함께 옮길지는 사용자에게 묻지 않았다.
도는 일꾼에게 무엇으로 전할지(세션 길, 하위 agent 길)는 정하지 않았다.
~~~~

## 조사 원문

### 조사 1 — coverage_mapper · R1 · 묶음 1

~~~~
```yaml
derived_dimensions:
  - name: "일꾼 길별 지시 파일 적재 지도 (세션 길 · 하위 agent 길 · 리더 세션 · 압축 뒤)"
    rationale: "정본을 어디에 둘지는 일꾼이 어느 사본을 저절로 싣는지에 달려 있다. 저자는 '정본을 CLAUDE.md 에 두면 저절로 읽힌다'는 의견을 냈는데, 그 의견은 이 지도가 정한다. 문서와 레포를 대조해 보면 길마다 싣는 사본이 다르다. (1) 세션 길은 hc run --cwd <에픽 worktree> 로 뜬다(RC8). 그래서 에픽 브랜치의 CLAUDE.md, 곧 가지를 딴 날의 낡은 사본을 싣는다. (2) 하위 agent 길은 isolation: worktree 로 띄운다(RC8). 문서에 따르면 이 길은 지시 파일을 자기 worktree 가 아니라 메인 대화(리더 세션)에서 가져오고, worktree 뿌리의 CLAUDE.md 는 브랜치에서 달라도 싣지 않는다(E1). 그러면 일꾼이 받는 것은 리더 세션이 시작할 때 읽은 사본이다. (3) 프로젝트 뿌리의 CLAUDE.md 는 /compact 뒤 디스크에서 다시 읽힌다(E4). 이 셋은 아직 실측하지 않았다."
  - name: "대상 레포 이식성 (CLAUDE.md 가 없을 때 · AGENTS.md · 크기 상한 · 플러그인 쓰기 경계)"
    rationale: "사용자가 '플러그인 동작'을 골랐으므로 정본 자리는 어느 레포에서나 성립해야 한다. 레포에 있는 선례와 경계는 넷이다. (1) 플러그인은 이미 대상 레포의 CLAUDE.md 를 절로 가르지 않고 통째로 읽는다. 파일이 없으면 한 줄로 대신한다(RC10). (2) 플러그인에는 CLAUDE.md 에 쓰는 코드가 없다. (3) 생성기는 .claude/ 아래에 쓰지 않는다(RC12). (4) 문서상 CLAUDE.md 의 권장 크기는 200줄 아래다. AGENTS.md 로 대신하는 레포도 있다(E4 · E5). 플러그인이 CLAUDE.md 를 쓰는 길을 고르면 새 종류의 쓰기가 생긴다."
  - name: "규칙 쓰기 · 승격의 계기와 주인 (지휘 걸음 안의 자리 · 사람 확인 · 반례 관문 우회)"
    rationale: "지휘 걸음에는 규칙을 쓰거나 승격 후보를 부르는 자리가 지금도 없다. 있는 것은 리더 역할 틀의 두 줄(쓰기 · check)뿐이고, candidates 를 부르는 곳은 없다(RC2). 그리고 #444 는 반례 확인을 거치지 않고 정본 후보 자리로 곧장 들어갔다(RC4). 그래서 '어느 자리에 들어오든 반례 확인을 거치게 할 것인가'는 자리 정하기와 따로 판정할 차원이다."
  - name: "낡음 감지와 도는 일꾼에게 다시 전하기 (「묶음 낡음」 이 보는 범위 · 걸음 6 의 합치기 계기 · 도는 중 전달 경로)"
    rationale: "사용자는 '도는 일꾼에게도 전한다'를 골랐다. 그런데 「묶음 낡음」 이 보는 파일은 역할 문서 · HANDBOOK · REVIEW · RULES 이고 CLAUDE.md 는 들지 않는다(RC7). 걸음 6 의 합치기는 에픽이 머지될 때만 돈다(RC6). 도는 중인 일꾼에게 닿는 길은 이미 둘 있다. 세션 길의 hc send 와, 하위 agent 에게 '다음 task 경계에서 merge 하라'고 전하는 길이다(RC13). 새 장치를 만들기 전에 이 둘이 어디까지 닿는지부터 볼 차원이다."
  - name: "이미 깐 레포로 옮기기 (틀은 없을 때만 깔린다 · devbrew 자신에 적용 · 판 올림)"
    rationale: "역할 문서 틀과 HANDBOOK 틀은 파일이 없을 때만 깔리고, 있으면 바이트를 바꾸지 않는다. '이미 깐 레포는 손으로 더한다'는 문장도 있다(RC11). 그러면 리더 역할 틀에 승격 걸음을 넣는 수리는 이미 설치된 레포에 닿지 않는다. devbrew 자신의 CLAUDE.md 원칙 절과 비어 있는 HANDBOOK 을 함께 옮길지도 아직 묻지 않았다(RC3 · RC4)."
  - name: "도는 수리(E4 · E5 · PR #455)와 앞선 결정(K2 · OQ40 · D33 · .claude/rules 를 만들지 않는다)과의 정합"
    rationale: "conductor-context-economy 로드맵은 이미 같은 물음을 조사했고 결정까지 냈다(RC9). 위험 K2 는 '역할 CLAUDE.md · 경로 조건 규칙이 일꾼에게 실린다'를 숨은 가정으로 짚었다. OQ40 은 '격리 worktree 하위 agent 에는 .claude/rules 가 실리지 않으므로 시작 묶음에 골라 싣는다'로 닫혔다. 비목표로 '.claude/rules 를 만들지 않는다'도 있다. E4 에는 열린 OQ48(조건 고르기 스크립트를 지금 만들지 미룰지)이 있고, PR #455 는 역할을 넷에서 둘로 줄인다. 다시 재기보다 먼저 이 결정들을 인용하고 충돌을 볼 차원이다."
neglect_flag: false
neglected_dimensions: []
# focused_dimension 이 null 인 첫 dispatch 라 좁게 파고든 것 때문에 방치된 차원은 없다.
# 다만 seed 자체가 'CLAUDE.md 인가 HANDBOOK 인가' 둘 중 하나로 짜여 있다. 그 틀 밖에 있는 '일꾼 길별 적재 지도'와 '틀 전파(이미 깐 레포)'는 seed 에 거의 없다.
confidence: 0.75
evidence:
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: alternative
    claim: "자기 worktree 에서 도는 하위 agent 는 처음 싣는 지시 파일을 자기 worktree 가 아니라 메인 대화에서 가져온다. worktree 가 기본 자리(.claude/worktrees/)에 있으면 그 worktree 뿌리의 CLAUDE.md 와 .claude/rules/ 는 브랜치에서 달라도 싣지 않는다. 그래서 하위 agent 길의 일꾼이 받는 원칙은 리더 세션의 사본이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: both
    claim: "하위 agent 의 worktree 는 기본값('fresh')이 원격 기본 브랜치에서 갈라진다. worktree.baseRef 에 브랜치 이름은 줄 수 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents.md"
    supports: both
    claim: "사용자 정의 하위 agent 는 기본으로 메인 대화가 싣는 CLAUDE.md 계층 전부를 싣는다(AGENTS.md 포함). Explore · Plan · web-fetch 와 omitClaudeMd 를 켠 agent 는 싣지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: both
    claim: "CLAUDE.md 안의 @path 가져오기는 가리킨 파일을 CLAUDE.md 와 함께 맥락에 싣는다. 그래서 'CLAUDE.md 가 HANDBOOK 을 가리키게' 하면 HANDBOOK 을 저절로 싣는 기술적 길이 된다. 다만 맥락 비용은 줄지 않고, 경로는 그 작업 폴더(브랜치 사본) 기준으로 풀린다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: both
    claim: "프로젝트 뿌리의 CLAUDE.md 는 /compact 뒤 디스크에서 다시 읽혀 다시 실린다. 파일마다 200줄 아래를 권하고, 200K 맥락 창에서는 파일 하나가 40,000자를 넘으면 경고가 뜬다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: alternative
    claim: "Claude Code 는 CLAUDE.md 대신 레포의 AGENTS.md 를 프로젝트 지시로 읽을 수 있다. 그래서 대상 레포의 지시 파일이 늘 CLAUDE.md 라고 가정할 수 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
repo_claims:
  # «다시 검증할 것» 1: 이슈의 사실 셋(2026-12-10 기준) — 지금도 맞다
  - id: RC1
    path: "plugins/spec-distill/scripts/start_bundle.py"
    anchor: "def rules_block"
    line: 107
    claim: "시작 묶음은 지금도 레포 CLAUDE.md 를 싣지 않는다. 싣는 것은 역할 문서(role_block), 팀 RULES.md 와 HANDBOOK(rules_block 이 team_layout.handbook 을 기준 커밋에서 읽음), 검수 단계의 REVIEW.md(_review_block)다. scripts/ 안에서 CLAUDE.md 를 읽는 곳은 build_seed_inline_blob.py 하나뿐이다. 이슈 본문은 확인 1번에서 '역할 문서 · 규칙 · REVIEW.md 만'이라 적었는데, HANDBOOK 도 rules_block 으로 실린다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/templates/team/role-leader.md"
    anchor: "규칙을 쓰고, 반증됐거나 낡은 규칙은 지운다."
    line: 16
    claim: "규칙 쓰기와 승격을 부르는 지휘 걸음은 지금도 없다. references/conducting*.md 와 skills/epic-conductor/** 에서 team_rules · candidates · rules-add · HANDBOOK · 승격을 찾으면 0건이다. 리더 역할 틀에 두 줄(쓰기 · 'team_rules.py check')만 있고 candidates 는 어디서도 부르지 않는다. rules-add 절차는 conductor-state-branch.md 에 있다. 걸음 5 는 그 문서를 '안 올린 규칙 고침을 올릴 때'만 읽는다(conducting-step-5.md 2행)."
    touches: []
    decides: []
  - id: RC3
    path: "docs/superpowers/roadmaps/HANDBOOK.md"
    anchor: "# HANDBOOK"
    line: 1
    claim: "HANDBOOK.md 는 지금도 제목과 운영 원칙 한 줄('잘못 쌓인 맥락은 없는 것보다 나쁘다 …')뿐이고 승격된 규칙 줄은 0이다."
    touches: []
    decides: []
  - id: RC4
    path: "CLAUDE.md"
    anchor: "## 원칙"
    claim: "devbrew CLAUDE.md 에는 원칙 절(장치는 모델에게 틀린 정보나 불필요한 오류를 넘기지 않는다)이 있다. 그러나 'HANDBOOK' 이나 'roadmaps/' 를 말하는 곳은 0건이다. 그 원칙 줄에는 HANDBOOK 줄의 필수 칸인 '반례 확인:' 이 없다."
    touches: []
    decides: []
  - id: RC5
    path: "docs/superpowers/roadmaps"
    anchor: "^layout: team"
    claim: "docs/superpowers/roadmaps 아래에 머리말이 'layout: team' 인 로드맵은 지금도 0건이다. 그래서 devbrew 에서는 시작 묶음이 아직 한 번도 돌지 않았다. Grep 은 심볼릭 링크를 건너뛰므로 이 수는 하한이다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/references/conducting-team.md"
    anchor: "지휘 순환 걸음 2 · 3 · 4 · 5 는 이 절을 따른다"
    line: 3
    claim: "team 형식이 바꾸는 것은 걸음 2–5 뿐이다. 걸음 6 은 conducting-step-6.md 4행의 '머지를 확인하면 … 열린 에픽 브랜치마다 다시 대조한다'가 형식과 상관없이 정한다. 그래서 기본 브랜치의 새 원칙은 team 형식에서도 에픽이 머지될 때에만 열린 브랜치에 들어간다."
    touches: []
    decides: []
  # «다시 검증할 것» 2: 하위 agent 길의 일꾼이 레포 CLAUDE.md 를 받는가
  - id: RC7
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "| 역할 문서 · HANDBOOK.md · REVIEW.md | 기본 브랜치(PR) |"
    line: 845
    claim: "§15 표에서 「묶음 낡음」 이 보는 파일은 역할 문서 · HANDBOOK · REVIEW · RULES 이고 CLAUDE.md 행은 없다. 858행은 '퍼지는 길은 시작 묶음 하나다 … 급하면 리더가 그 일꾼을 멈추고 다시 보낸다'이다. 그래서 CLAUDE.md 원칙이 바뀌어도 지금은 낡음 신호가 나지 않는다."
    touches: []
    decides: []
  - id: RC8
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "## 늘 싣는 것 — 1. 자리"
    line: 33
    claim: "하위 agent 길은 isolation: \"worktree\" 로 띄운 agent 가 자기 worktree 에서 git switch --ignore-other-worktrees <에픽 브랜치> 로 브랜치를 바꿔 선다. 지휘자 자신의 worktree 는 origin 기본 브랜치에 detached 로 둔다. 세션 길은 91–92행의 'hc run … --cwd <에픽 worktree 절대경로> claude …' 다. 이것을 문서(E1)와 맞추면 이렇게 된다. 하위 agent 일꾼은 리더 세션이 시작할 때 실은 CLAUDE.md 를 받고, 세션 일꾼은 에픽 브랜치의 사본을 받는다. 두 길이 받는 사본이 다르다. 문서 대조만 했고 실측하지 않았다. 이슈의 '아무도 실측하지 않았다'는 지금도 맞다."
    touches: []
    decides: []
  - id: RC9
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "K2 — 위험 — 숨은 가정: 역할 폴더 CLAUDE.md · 경로 조건 규칙이 일꾼에게 실린다"
    line: 276
    claim: "앞선 로드맵이 이미 이 적재 함정을 조사했다. 정리된 사실은 'on-demand · 하위 agent 미상속 · 격리 worktree 미적재(조사 3 · 20)'이고, 대응은 '시작 묶음(D14 · D33)'이다. 같은 결론이 docs/superpowers/interview/2026-11-14-conductor-context-economy-brief-interview.md 의 OQ40(462행 «cc-worktrees» '[피함]')에 있다. E1.md 38행에는 비목표 '.claude/rules 경로 조건 규칙을 만들지 않는다'가 있다. 이번 일의 선택지는 이 결정들과 부딪히는지 먼저 대조해야 한다."
    touches: []
    decides: []
  # «다시 검증할 것» 3: 플러그인은 대상 레포의 CLAUDE.md 꼴을 모른다
  - id: RC10
    path: "plugins/spec-distill/scripts/build_seed_inline_blob.py"
    anchor: "CLAUDE_MD_ABSENT = \"레포 CLAUDE.md 없음\""
    line: 88
    claim: "플러그인에는 대상 레포의 CLAUDE.md 를 읽는 선례가 이미 있다. 절이나 꼴을 가정하지 않고 통째로 싣고(145–146행), 파일이 없으면 '레포 CLAUDE.md 없음' 한 줄로 채운다. 파일이 있는데 파일이 아니면 rc 2 다. 반대로 CLAUDE.md 에 쓰는 코드는 scripts/ 어디에도 없다. 정본을 CLAUDE.md 에 두고 기계가 거기에 쓰면 처음 생기는 종류의 쓰기다."
    touches: []
    decides: []
  - id: RC12
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "대상 레포의 `.claude/` 아래에는 쓰지 않고"
    line: 45
    claim: "team 생성기는 대상 레포의 .claude/ 아래에 쓰지 않는다. --out 이나 roadmaps_dir 에 .claude 가 있으면 거절한다. 그래서 정본을 .claude/rules 로 두는 길은 이 경계 및 RC9 의 비목표와 함께 막혀 있다."
    touches: []
    decides: []
  # «다시 검증할 것» 4: devbrew 자신의 CLAUDE.md 원칙과 HANDBOOK 을 함께 옮길지 — 이미 깐 레포로의 전파
  - id: RC11
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "틀이 바뀌었으므로 이미 깐 레포는 그 줄을 손으로 더한다"
    line: 538
    claim: "역할 문서 틀과 HANDBOOK 틀은 파일이 없을 때만 깔리고 있으면 바이트를 바꾸지 않는다(482행, scripts/team_write.py 284행 docstring). 그래서 리더 역할 틀에 승격 · 규칙 쓰기 걸음을 더하거나 HANDBOOK 틀을 바꿔도 이미 깐 레포와 devbrew 의 docs/superpowers/roadmaps/ 사본에는 닿지 않는다. 손으로 옮기는 일이 남는다."
    touches: []
    decides: []
  # «다시 검증할 것» 5: 도는 일꾼에게 무엇으로 전할지 — 지금 있는 길
  - id: RC13
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "답과 방향 고침은 `hc send <이름> \"<한 줄>\"` 로 보낸다 — 담당자가 도는 중에도 닿는다"
    line: 134
    claim: "세션 길에는 도는 중인 담당자에게 닿는 길(hc send)이 이미 있다. 그 줄은 '메시지에만 있는 지시는 다음 담당자에게 닿지 않는다'고도 적는다. 하위 agent 길에는 conducting-step-6.md 5행의 '다음 task 경계에서 merge 하라고 그 agent 에 전한다'가 있다. 다만 이 길은 걸음 6, 곧 에픽 머지 때만 쓰인다. 도는 일꾼에게 전하는 수단으로 이 두 길을 다시 쓸 수 있는지가 먼저 볼 후보다."
    touches: []
    decides: []
  # 도는 수리와의 겹침
  - id: RC14
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/E4.md"
    anchor: "OQ48 [열림] — D33 의 고르기 스크립트를 지금 만들까, 팀 목록이 커질 때까지 미룰까"
    line: 47
    claim: "E4 에는 시작 묶음에 규칙을 골라 싣는 일(D33 확정, 42행)과 열린 OQ41 · OQ48 이 있다. 시작 묶음에 CLAUDE.md 원칙을 싣는 안은 바로 이 묶음 조립 코드와 묶음 바이트 예산을 바꾼다. team-files.md 468행은 아직 역할을 넷(leader · designer · writer · worker)으로 적는다. 역할을 둘로 줄이는 PR #455 가 머지되면 역할 문서 자리와 틀이 바뀐다."
    touches: []
    decides: []
```

Sources:
- [Claude Code — Run parallel sessions with worktrees](https://code.claude.com/docs/en/worktrees)
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents.md)
- [Claude Code — How Claude remembers your project (memory)](https://code.claude.com/docs/en/memory)
~~~~

### 조사 1 확인 — orchestrator · R1 · 묶음 2

- 웹 근거 1차 재확인(web-fetch 로 세 쪽을 다시 읽음 — 조사 agent 다섯이 아니라 상한에 세지 않음): worktrees 쪽 원문 「A subagent in its own worktree takes the instruction files it [starts with] from your main conversation, not from its worktree. When that worktree is in the default location under `.claude/worktrees/`, the subagent also doesn't load the `CLAUDE.md` file or `.claude/rules/` directory at the worktree's root …」 · memory 쪽 「Project-root CLAUDE.md survives compaction: after `/compact`, Claude re-reads it from disk」 · 「Relative paths resolve relative to the file containing the import」 · 「By default, Claude reads `AGENTS.md` only when you have no `CLAUDE.md` or `CLAUDE.local.md`」. 기본 자리 밖 worktree 와 general-purpose · fork 의 적재는 쪽에 적혀 있지 않다.

## R1

### 지금 이해
이슈의 사실 셋(시작 묶음이 CLAUDE.md 를 싣지 않음 · 규칙 쓰기와 승격을 부르는 지휘 걸음 없음 · HANDBOOK 비었음)은 오늘 기본 브랜치에서도 맞다. 하나만 고친다 — 시작 묶음은 HANDBOOK 도 싣는다. 일꾼 길마다 받는 CLAUDE.md 가 다르다: 세션 길은 에픽 브랜치 사본(가지 딴 날), 하위 agent 길은 리더 세션이 시작할 때 실은 사본(Claude Code 문서). 앞선 로드맵이 같은 함정을 위험 K2 로 짚고 「시작 묶음으로 싣는다(D14 · D33)」 · 「.claude/rules 를 만들지 않는다」 로 정했다. 경로 (a).
조사 호출 1/60 · 이 라운드 본체 직접 1
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/start_bundle.py#def rules_block — 역할 문서 · RULES · HANDBOOK · REVIEW 를 싣고 CLAUDE.md 는 싣지 않는다(이슈 확인 1 의 「REVIEW.md 만」 은 HANDBOOK 을 빠뜨렸다)
- 확인 RC2 — 확인 — plugins/spec-distill/templates/team/role-leader.md#규칙을 쓰고, 반증됐거나 낡은 규칙은 지운다. — conducting*.md · epic-conductor 에 team_rules · candidates · 승격 0건, 리더 틀 두 줄뿐
- 확인 RC3 — 확인 — docs/superpowers/roadmaps/HANDBOOK.md## HANDBOOK — 제목과 운영 원칙 한 줄뿐, 승격된 규칙 0
- 확인 RC4 — 확인 — CLAUDE.md### 원칙 — HANDBOOK · roadmaps/ · 반례 언급 0
- 확인 RC5 — 확인 — docs/superpowers/roadmaps#^layout: team — git grep 0건(추적 파일 기준)
- 확인 RC6 — 확인 — plugins/spec-distill/references/conducting-team.md#지휘 순환 걸음 2 · 3 · 4 · 5 는 이 절을 따른다 — 걸음 6 의 합치기는 형식과 무관하게 머지 때만
- 확인 RC7 — 확인 — plugins/spec-distill/references/team-files.md#| 역할 문서 · HANDBOOK.md · REVIEW.md | 기본 브랜치(PR) | — 「묶음 낡음」 표에 CLAUDE.md 행 없음 · 퍼지는 길은 시작 묶음 하나
- 확인 RC8 — 미확인 — plugins/spec-distill/references/conductor-dispatch.md### 늘 싣는 것 — 1. 자리 — 두 길의 자리(isolation worktree + git switch · hc run --cwd 에픽 worktree)는 확인했다. 「하위 agent 일꾼은 리더 세션 사본을 받는다」 는 문서 대조의 추론이고 실측하지 않았다
- 확인 RC9 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#K2 — 위험 — 숨은 가정 — K2 · 대응 시작 묶음(D14 · D33), E1 비목표 .claude/rules
- 확인 RC10 — 확인 — plugins/spec-distill/scripts/build_seed_inline_blob.py#CLAUDE_MD_ABSENT — 통째로 읽고 없으면 한 줄, CLAUDE.md 에 쓰는 코드 없음
- 확인 RC11 — 확인 — plugins/spec-distill/references/team-files.md#틀이 바뀌었으므로 이미 깐 레포는 그 줄을 손으로 더한다 — 틀은 없을 때만 깔린다(482행)
- 확인 RC12 — 확인 — plugins/spec-distill/references/team-files.md#대상 레포의 `.claude/` 아래에는 쓰지 않고 — 생성기가 .claude 경로를 거절
- 확인 RC13 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#hc send — 도는 담당자에게 닿는 길, 하위 agent 는 걸음 6 의 task 경계 merge 전달
- 확인 RC14 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/E4.md#OQ48 [열림] — D33 확정 · OQ41 · OQ48 열림, team-files.md 468행은 역할 넷
사실로 보고 직접 답한 질문 1개 — 이슈 확인 1 과 「자리와 계약」 이 싣는 파일을 다르게 적은 것 · 지금 코드는 HANDBOOK 과 REVIEW 를 둘 다 싣는다(RC1)

### 다음 결정
OQ1: 내려가는 길을 어느 일꾼 길까지 덮나 · 추천: 두 길 다
OQ2: 앞선 결정(시작 묶음으로 싣기 · .claude/rules 안 만듦)을 테두리로 따를까 · 추천: 그대로 따른다
OQ3: PR #455 의 역할 둘을 전제로 설계할까 · 추천: 역할 수와 무관하게

### 질문
판단 질문 셋(경로 b) — 서로 기대지 않아 한 호출에 묶음.
1. 원칙이 일꾼에게 내려가는 길을 어느 일꾼 길까지 고칠까요? 세션 길(herdr)은 에픽 브랜치의 낡은 CLAUDE.md 를, 하위 agent 길은 리더 세션이 시작할 때 실은 CLAUDE.md 를 받습니다(후자는 문서 기준 · 실측 전).
「두 길 다 (권장)」 — 세션 길과 하위 agent 길 모두 기본 브랜치의 최신 원칙을 받게 한다. 플러그인이 두 길을 다 쓰므로 빈틈이 없지만, 하위 agent 길은 실측이 먼저 필요하다.
「세션 길만」 — herdr 세션 담당자가 기본이므로 그 길만 고친다. 하위 agent 길(herdr 가 없는 레포)은 리더 세션 사본에 기대어 남는다.
「실측 뒤 정함」 — 두 길이 실제로 어느 사본을 받는지 먼저 재고 그 결과로 정한다. 이번 조사에서 실측 한 번이 더 든다.
2. 앞선 로드맵이 정한 「시작 묶음으로 싣는다」 · 「.claude/rules 를 만들지 않는다」 를 이번 일의 테두리로 그대로 둘까요?
「그대로 둔다 (권장)」 — 원칙도 시작 묶음 같은 있는 길로 싣는 쪽에서 후보를 찾는다. 앞선 조사와 충돌이 없고 후보가 좁아진다.
「다시 연다」 — .claude/rules 나 CLAUDE.md @가져오기 같은 Claude Code 기본 기능도 후보로 다시 본다. 앞선 결정을 뒤집을 수 있어 그 로드맵과 맞춰 볼 일이 늘어난다.
3. 역할을 leader · worker 둘로 줄이는 PR #455 는 아직 열려 있습니다. 이 일의 설계는 역할 수를 어떻게 전제할까요?
「역할 수와 무관하게 (권장)」 — 원칙이 역할 문서에 기대지 않게 설계한다. PR #455 가 언제 어떻게 머지돼도 다시 짜지 않는다.
「둘을 전제」 — PR #455 가 머지된다고 보고 leader · worker 두 역할 문서에 맞춰 설계한다. PR #455 가 바뀌면 다시 본다.
「지금 넷 기준」 — 지금 기본 브랜치의 역할 넷(leader · designer · writer · worker)에 맞춘다. PR #455 가 머지되면 고쳐야 한다.

### 답
→ S2 · S3 · S4

### 조사 2 — orchestrator · R2 · 묶음 3

- 확인 RC15 — 확인 — CLAUDE.md#- 판 올림 — 실측(2026-12-17): 작업 폴더 CLAUDE.md 끝에 임시 표지 「측정 표지: PRINCIPLES-PROBE-30ec14e5」 를 커밋하지 않고 덧붙인 뒤 하위 agent 둘을 띄웠다. 비격리 agent(같은 작업 폴더) — 시작 지시문에 표지 없음, 디스크 30행에는 있음. 격리 agent(isolation worktree, origin/main bcfeeccd1 에서 갈라진 새 worktree) — 시작 지시문에 표지 없음, 디스크에도 없음. 양성 대조: 비격리 agent 가 시작 지시문의 CLAUDE.md 에서 「- 판 올림」 줄을 글자 그대로 옮겼다. 결론: 하위 agent 는 띄울 때 디스크를 다시 읽지 않고 리더 세션이 시작(또는 압축)할 때 실은 CLAUDE.md 사본을 받는다. 격리 agent 가 리더 사본을 받았는지 자기 worktree 사본을 받았는지는 두 사본이 같아 가르지 못했다(문서는 리더 사본이라 한다). 표지는 git checkout HEAD -- CLAUDE.md 로 걷었다.

### 조사 3 — open_researcher · R2 · 묶음 4

~~~~
## 조사 결과: 바깥 도구가 원칙을 일꾼에게 전하는 방식 · 승격 · 도는 일꾼에게 알리기

열린 결정 목록이 비어 있어서 모든 `decides` 는 `[]` 입니다. 전제 P<n> 도 주어지지 않아 `touches` 도 모두 `[]` 입니다.

### 세 줄 요약 (판정 아님)
- **(1) 원칙 전하기:** 조사한 도구는 모두 지시 파일을 세션·실행이 시작될 때 한 번 싣습니다. Claude Code 는 하위 agent 를 다르게 다룹니다. 하위 agent 가 자기 worktree 에서 돌아도 지시 파일은 그 worktree 가 아니라 **띄운 쪽 대화의 것**을 씁니다. 반면 Copilot 코드 리뷰는 **PR head 브랜치**의 지시 파일을 읽습니다. 사본을 고르는 기준이 도구마다 반대입니다.
- **(2) 승격:** 자동으로 적는 기억 기능이 여럿이고, 사람 확인 없이 적는 경우가 흔합니다.
  - 확인 없이 적는 곳: Claude Code auto memory, Codex memories, Copilot cloud agent · 코드 리뷰의 기억.
  - 확인을 받는 곳: Copilot 앱 · CLI 대화형 세션.
  - 세 공식 문서(Claude Code · Codex · Copilot)가 같은 선을 긋습니다. 「반드시 지킬 규칙은 버전 관리되는 지시 파일에, 기억은 보조로」.
  - 바깥 문서에서는 기억을 지시 파일로 올리는 단계가 자동화된 예를 찾지 못했습니다. 지시 파일 고침은 사람 요청이나 PR(사람 리뷰어 지정)로 이뤄집니다.
- **(3) 도는 일꾼에게 알리기:** Codex 문서는 「낡아 보이면 재시작하라」고만 말하고, 실행 중 다시 싣는다는 문서는 어느 도구에서도 찾지 못했습니다. Claude Code 에서 확인된 길은 셋입니다.
  - 압축 뒤 레포 뿌리 CLAUDE.md 를 디스크에서 다시 읽습니다.
  - 다른 세션에 평문 메시지를 보낼 수 있습니다(cross-session messaging, agent teams 메일함). 받는 쪽은 이를 사용자 지시가 아닌 다른 세션의 글로 받습니다.
  - 훅으로는 일부만 됩니다. `SessionStart`(compact) · `SubagentStart` 는 맥락을 넣을 수 있지만, `FileChanged` · `InstructionsLoaded` 는 맥락을 넣지 못합니다.
- **레포 안:** 지금 spec-distill team 형식은 HANDBOOK · 역할 문서 · RULES 를 시작 묶음에 통째로 싣습니다. 도는 일꾼에게는 닿지 않는다고 스스로 밝히고 「묶음 낡음」 알림만 냅니다. 이 묶음과 낡음 비교 대상에 **레포 뿌리 CLAUDE.md 는 없습니다**.

### 이 레포가 쓰는 Claude Code 판
- 레포에 판을 고정한 곳은 없습니다.
- `plugins/spec-distill/dependencies.md` 23행에 「확인한 판 — Claude Code 2.1.296 – 2.1.327」 이 적혀 있습니다. 세션 기록 칸에 대해 잰 범위이지 핀이 아닙니다.
- 지난 컨텍스트 쌓기 기록(`docs/superpowers/intent/*.state.md`)에는 이 기계의 2.1.332 · 2.1.337 이 남아 있습니다. 지금 이 세션의 판은 확인하지 못했습니다.
- 최신 upstream 은 npm `@anthropic-ai/claude-code` latest = **2.1.350** 입니다(2026-12-17 확인).

```yaml
evidence:
  # ── Claude Code: 지시 파일 적재 시점 ──
  - url: "https://code.claude.com/docs/en/memory"
    supports: both
    claim: "CLAUDE.md 는 세션 시작 때 읽는다 — 「Claude reads them at the start of every session」. 작업 폴더와 그 위의 CLAUDE.md · CLAUDE.local.md 는 시작 때 싣고, 하위 폴더의 것은 그 폴더의 파일을 읽거나 쓸 때 싣는다(on demand). `paths` 없는 .claude/rules/*.md 는 시작 때 .claude/CLAUDE.md 와 같은 우선으로 싣는다. CLAUDE.md 내용은 시스템 프롬프트가 아니라 그 뒤의 user message 로 들어가며 강제 설정이 아니다(막으려면 PreToolUse 훅)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    version: {used: "레포 핀 없음 — dependencies.md 확인 판 2.1.296–2.1.327", latest: "2.1.350"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/context-window"
    supports: both
    claim: "압축 뒤 표: 「Project-root CLAUDE.md and unscoped rules — Reloaded from disk」 · auto memory 도 디스크에서 다시 싣는다. paths 규칙과 하위 CLAUDE.md 는 다시 on demand. 훅이 앞서 넣은 맥락은 요약에 묻히고, `compact` 소스에 맞는 SessionStart 훅은 다시 돌아 출력이 붙는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    version: {used: "레포 핀 없음", latest: "2.1.350"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: both
    claim: "세션 도중 CLAUDE.md 를 고쳤을 때 압축 전에 다시 싣는다는 문장은 공식 문서에서 찾지 못했다. 문서가 말하는 다시 싣기는 세션 시작 · 압축 · 하위 폴더 on demand 뿐이다. '도중 고침이 반영되지 않는다'는 단정도 문서에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/memory"
    supports: both
    claim: "AGENTS.md 는 v2.1.277 부터 직접 읽는다. 기본값(claude-md-or-agents-md)은 작업 폴더나 그 위에 CLAUDE.md · CLAUDE.local.md 가 있으면 AGENTS.md 를 읽지 않는다. 같이 읽으려면 Project instructions 설정을 claude-md-and-agents-md 로 바꾸거나 CLAUDE.md 에 @AGENTS.md import 를 둔다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    version: {used: "레포 핀 없음", latest: "2.1.350"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins-reference"
    supports: both
    claim: "「A CLAUDE.md at the plugin root isn't loaded as context, and claude plugin validate warns when it finds one. To include instructions that load into Claude's context, put them in a skill.」 — 플러그인은 CLAUDE.md 로 늘 실리는 지시를 싣지 못한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed

  # ── Claude Code: 하위 agent · teammate · worktree 가 받는 것 ──
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: both
    claim: "fork 아닌 하위 agent 는 새 맥락으로 시작하지만 메인 대화가 싣는 CLAUDE.md 계층 전부(~/.claude/CLAUDE.md · 프로젝트 규칙 · CLAUDE.local.md · 관리 정책 · AGENTS.md)를 받는다. 기본 Explore · Plan · web-fetch agent 는 건너뛴다. 정의 frontmatter `omitClaudeMd: true` 로 뺄 수 있다(v2.1.271+). fork 는 부모의 시스템 프롬프트 · 도구 · 대화 이력을 그대로 받는다. 정의 파일을 고치면 「the next delegation uses the updated definition」 — 도는 실행은 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    version: {used: "레포 핀 없음", latest: "2.1.350"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: both
    claim: "「A subagent in its own worktree takes the instruction files it starts with from your main conversation, not from its worktree.」 기본 자리(.claude/worktrees/) worktree 에서는 그 worktree 뿌리의 CLAUDE.md · .claude/rules/ 를 「even if those differ on the worktree's branch」 싣지 않는다. 하위 agent worktree 의 기본 가지 출발점은 원격 기본 브랜치(worktree.baseRef 'fresh')이고 'head' 로 바꿀 수 있다. Desktop 앱 worktree 세션은 설정 · 훅 · skill 을 main checkout 뿌리에서 읽지만 CLAUDE.md · .claude/rules/ 는 worktree 에서 싣는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    version: {used: "레포 핀 없음", latest: "2.1.350"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: both
    claim: "`claude --worktree` 나 직접 만든 worktree 에서 별도 세션을 띄우면, 그 세션은 자기 작업 폴더(= worktree 의 checkout)와 그 위에서 CLAUDE.md 를 싣는다(memory 문서의 일반 규칙). 사람이 띄운 별도 세션과 하위 agent 는 읽는 사본이 다르다. 문서에는 이 대비를 한 문장으로 적은 곳이 없고 두 문서를 맞춰 읽은 것이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/agent-teams"
    supports: both
    claim: "agent teams 는 실험 기능이고 기본은 꺼져 있다(CLAUDE_CODE_EXPERIMENTAL_AGENT_TEAMS=1). teammate 는 띄울 때 일반 세션과 같은 프로젝트 맥락(CLAUDE.md · MCP · skill)을 싣고, 리더 대화 이력은 넘어가지 않으며 spawn 프롬프트를 받는다. 소통은 ~/.claude/teams/{team}/inboxes/{agent}.json 메일함 메시지 · 공유 task list. TeammateIdle · TaskCreated · TaskCompleted 훅(exit 2 로 막고 피드백). 프로젝트 쪽 팀 설정 파일은 없다. 도는 teammate 에게 규칙 변경을 다시 싣는 장치는 문서에 없고, 메시지로 지시를 더하는 것만 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    version: {used: "레포 핀 없음", latest: "2.1.350"}
    certainty: confirmed

  # ── Claude Code: 도는 세션에 알리기 ──
  - url: "https://code.claude.com/docs/en/cross-session-messaging"
    supports: alternative
    claim: "v2.1.224+(macOS · Linux)에서 기본으로 켜져 있다. SendMessage · ListAgents 로 같은 기계의 다른 세션에 평문을 보내고, 받는 세션은 도구 호출 사이 또는 idle 이면 새 차례로 읽는다. 「Coordinate parallel worktrees: … Claude can tell the other sessions what landed.」 받는 쪽은 다른 세션에서 온 글로 표시해 받는다. 승인으로 세지 않고, 안의 명령(/compact 등)을 실행하지 않으며, 권한 프롬프트는 그대로 뜬다. crossSessionInbound accept|hold|refuse. bypass 권한 세션은 기본으로 hold 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    version: {used: "레포 핀 없음", latest: "2.1.350"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks"
    supports: both
    claim: "InstructionsLoaded: CLAUDE.md · .claude/rules 가 실릴 때 발화한다(load_reason: session_start | nested_traversal | path_glob_match | include | compact). 막지 못하고 맥락도 못 넣으며 관찰 · 감사용이다. FileChanged(SessionStart 의 watchPaths 로 감시): 결정 제어 없음, 부수효과용. 맥락을 넣을 수 있다는 서술은 읽은 범위에 없다. ConfigChange: 설정 · skills 변경 시 발화하고 reload 를 막을 수 있으나 additionalContext 는 없다. SessionStart(startup|resume|clear|compact|fork) · SubagentStart 는 additionalContext 로 맥락을 넣는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    version: {used: "레포 핀 없음", latest: "2.1.350"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks.md"
    supports: both
    claim: "FileChanged 절 본문(기본 감시 파일 · 출력이 Claude 맥락에 닿는지)은 이번에 읽은 범위(문서 30만 자 중 0–20만)에 없어 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: uncertain

  # ── Claude Code: 자동 기억(사람 확인) ──
  - url: "https://code.claude.com/docs/en/memory"
    supports: both
    claim: "auto memory 는 로컬 세션에서 기본으로 켜져 있다. Claude 가 스스로 판단해 ~/.claude/projects/<project>/memory/ 에 적는다(사람 확인 단계 언급 없음). 같은 git 레포의 모든 worktree 가 한 디렉터리를 공유하고, 기계 로컬이다. 시작 때 MEMORY.md 앞 200줄 · 25KB 를 싣는다. 「Claude skips … anything your CLAUDE.md files already say」. CLAUDE.md 에 넣으려면 「ask Claude directly, like "add this to CLAUDE.md"」 — 기억에서 CLAUDE.md 로 올리는 자동 단계는 없다. /doctor prompt-audit 는 고칠 것을 제안만 하고 「nothing in your files changes until you ask Claude to apply them」."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    version: {used: "레포 핀 없음", latest: "2.1.350"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: both
    claim: "하위 agent 의 `memory` 칸(user | project → .claude/agent-memory/<name>/ | local)은 그 agent 가 스스로 읽고 쓰는 영구 디렉터리다. 사람 승인 단계는 문서에 없다. auto memory 가 꺼지면 효과가 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed

  # ── OpenAI Codex / AGENTS.md ──
  - url: "https://learn.chatgpt.com/docs/agent-configuration/agents-md"
    supports: both
    claim: "(developers.openai.com/codex/guides/agents-md 에서 308 로 옮겨진 공식 문서) 「Codex builds an instruction chain when it starts (once per run; in the TUI this usually means once per launched session)」. 도중 반영 서술은 없고 「If instructions look stale, restart Codex in the target directory」. 순서는 전역 ~/.codex(AGENTS.override.md 우선) → git 뿌리에서 cwd 로 내려가며 디렉터리마다 override → AGENTS.md → fallback 이름이다. 가까운 것이 뒤에 붙어 이긴다. project_doc_max_bytes 기본 32 KiB. worktree 별 사본 선택 서술은 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/agent-configuration/subagents.md"
    supports: both
    claim: "Codex 하위 agent 는 기본으로 켜져 있다(agents.enabled 기본 true). 부모의 권한 · provider · MCP · skill · sandbox 를 물려받고, custom agent 는 developer_instructions 로 핵심 지시를 정한다. 하위 agent 가 AGENTS.md 를 받는지, worktree 를 따로 쓰는지는 문서에 없다. 도는 하위 agent 는 '직접 steer' 하라고만 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: uncertain
  - url: "https://learn.chatgpt.com/docs/customization/memories.md"
    supports: both
    claim: "Codex memories 는 로컬에서 기본으로 꺼져 있다. 켜면 idle 된 지난 대화에서 백그라운드로 자동 생성되고, 기억마다 확인받는 단계는 문서에 없다. 저장은 ~/.codex(memories_v2/). 「Keep required team guidance in AGENTS.md or checked-in documentation. Treat memories as a helpful recall layer, not as the only source for rules that must always apply.」"
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://agents.md/"
    supports: both
    claim: "AGENTS.md 는 Linux Foundation 산하 Agentic AI Foundation 이 관리하는 열린 형식이다. 중첩 파일은 「The closest AGENTS.md to the edited file wins; explicit user chat prompts override everything」. 「Treat AGENTS.md as living documentation」 — 사람이 유지하는 문서로 서술하고, agent 가 스스로 고치라는 지침은 없다. 다시 싣는 시점 서술도 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed

  # ── GitHub Copilot ──
  - url: "https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions"
    supports: both
    claim: "파일 이름: .github/copilot-instructions.md(레포 전체) · .github/instructions/*.instructions.md(applyTo 글롭, excludeAgent) · AGENTS.md(어디든, 가장 가까운 것이 이김) 또는 뿌리의 CLAUDE.md · GEMINI.md. 코드 리뷰는 지시를 「from the head branch (the branch with your changes), not the base branch」 에서 읽는다. cloud agent 에게 copilot-instructions.md 를 만들게 하면 draft PR 을 열고 사람을 리뷰어로 붙인다(머지 전 리뷰 의무를 명시하지는 않음)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent"
    supports: both
    claim: "cloud agent 는 「works against the repository and branch you provided」. 어느 브랜치의 지시 파일을 읽는지는 이 페이지에 없다. 도는 세션 steer 는 같은 세션을 여러 클라이언트에서, CLI 세션은 remote control 로 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: uncertain
  - url: "https://docs.github.com/en/copilot/concepts/agents/copilot-memory"
    supports: both
    claim: "Copilot Memory 는 「Copilot creates memories itself」. 승인은 표면마다 다르다 — Copilot 앱 · CLI 대화형 세션은 승인을 물을 수 있고 「Copilot cloud agent and Copilot code review do not ask for this approval」. 레포 사실은 협업자와 공유되고 인용(citations)을 달아, 쓸 때 「checks the fact's citations against the current branch」 로 아직 맞는지 판단한다(시스템 보장이 아니므로 늘 지킬 규칙은 custom instructions 로). 만료 기본 90일, 소유자가 7–180일로 설정, upvote 때 리셋."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-memory"
    supports: both
    claim: "(위와 충돌) 검색 결과 요약에 따르면 GitHub 문서 다른 페이지와 VS Code 문서는 '쓰이지 않은 기억은 28일 뒤 자동 삭제, 검증 · 사용 시 리셋' 이라 한다. 이 페이지는 직접 열지 않았다 — 90일 서술과 충돌하며, 어느 쪽이 지금 유효한지 고르지 않는다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-17"
    certainty: uncertain

  # ── Cursor(현 Grok Build 표기) ──
  - url: "https://docs.grok.com/build/agents-window/rules.md"
    supports: both
    claim: "(cursor.com/docs/rules.md 가 308 로 옮긴 곳 — 문서는 제품명을 Grok Build 로 쓰고 경로는 .cursor/rules 그대로) 규칙 넷: Project(.cursor/rules, 버전 관리) · User · Team(대시보드, 관리자가 필수로 하면 끌 수 없음) · AGENTS.md(중첩은 부모와 합쳐지고 구체적인 것이 우선). 우선은 Team → Project → User. 적용 꼴은 Always Apply · Apply Intelligently · 파일 글롭 · 수동 @. 「When applied, rule contents are included at the start of the model context.」 `/create-rule` 로 Agent 가 규칙 파일을 만들어 .cursor/rules 에 저장한다 — 사람 승인 단계 언급 없음. cloud agent · worktree 가 어느 사본을 쓰는지는 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: uncertain   # 브랜드 이전(cursor.com → docs.grok.com) 경위를 1차로 확인하지 못함. 내용 자체는 공식 도메인의 리다이렉트 대상에서 읽음
  - url: "https://forum.cursor.com/t/alwaysapply-true-rules-and-cursorrules-both-silently-treated-as-requestable-instead-of-auto-injected-cursor-3-0-16-macos/157431"
    supports: both
    claim: "사용자 보고: Cursor 3.0.16 에서 alwaysApply 규칙이 조용히 requestable 로 취급돼 자동으로 실리지 않았고, 3.2 에서 고친다고 했다(검색 요약으로만 봄)."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-17"
    certainty: uncertain

  # ── Aider · OpenHands · 오케스트레이터 ──
  - url: "https://aider.chat/docs/usage/conventions.html"
    supports: both
    claim: "conventions 파일은 `/read CONVENTIONS.md` · `aider --read` · .aider.conf.yml 의 `read:` 로 싣고 「marked as read-only, and cached if prompt caching is enabled」. aider 가 스스로 고치거나 다시 싣는 서술은 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://docs.openhands.dev/overview/skills.md"
    supports: both
    claim: "OpenHands 는 AGENTS.md 를 늘 실리는 층으로 쓴다 — 「Full content is included in the initial system prompt」(CLAUDE.md · GEMINI.md 변형도 받음). 옛 .openhands/microagents/repo.md 도 같은 역할이다(docs.all-hands.dev). skill 은 trigger · paths 로 대화당 한 번 넣는다. agent 가 AGENTS.md 를 자동으로 고치거나 하위 agent 에게 넘기는 서술은 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://www.conductor.build/docs/guides/git-worktrees/run-claude-code-with-git-worktrees"
    supports: both
    claim: "Conductor(Claude Code · Codex 를 worktree 마다 돌리는 Mac 앱)는 workspace 를 origin 에서 fetch 한 기본 브랜치로 만든다. 어느 CLAUDE.md 사본을 쓰는지, 병렬 workspace 사이 규칙 공유, 도는 agent 갱신에 대한 서술은 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://dev.to/stevengonsalvez/claude-squad-run-multiple-ai-agents-in-parallel-without-the-mess-1hfl"
    supports: both
    claim: "claude-squad 는 tmux + worktree 를 자동으로 만들고 지우는 데 그친다. 검색으로 본 오케스트레이터 글(claude-squad · Conductor · code-conductor)에서 레포 규칙을 도는 일꾼에게 퍼뜨리는 기능은 찾지 못했다. code-conductor 는 설치 때 CLAUDE.md 에 절을 끼워 넣는다(검색 요약)."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-17"
    certainty: uncertain

repo_claims:
  - id: RC1
    path: "CLAUDE.md"
    anchor: "## 원칙 — 「장치는 모델에게 틀린 정보나 불필요한 오류를 넘기지 않는다.」"
    claim: "레포 뿌리 CLAUDE.md 에 레포 전체 원칙 절이 있다(지금 한 항목). Claude Code 는 이 파일을 세션 시작 · 압축 뒤에 싣고, 하위 agent 에게도 싣는다(omitClaudeMd 나 내장 Explore · Plan 제외)."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "| `HANDBOOK.md` | 반례를 확인하고 승격한 규칙 | 리더(PR) | 기본 브랜치 |"
    line: 30
    claim: "team 형식에서 팀 간 공통 규칙의 정본은 `<roadmaps_dir>HANDBOOK.md`(기본 브랜치)이고, 쓰는 사람은 리더(PR)다. 이 레포의 사본 docs/superpowers/roadmaps/HANDBOOK.md 는 머리말 한 줄뿐이고 규칙 줄은 0개다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/scripts/team_rules.py"
    anchor: "def candidates(rules: list) -> list: — return [r for r in rules if len(r.sources) >= 2]"
    line: 155
    claim: "승격 후보는 기계가 고른다(`출처` 가 둘 이상인 RULES.md 줄). 반례 확인과 HANDBOOK 으로 옮기는 PR 은 리더가 하고, 「머지는 사용자가 하므로 그 자리가 사람 확인이다」(team-files.md §7 운영 · 승격)."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/scripts/start_bundle.py"
    anchor: "def rules_block(git, base: Base) -> tuple: — (base.team.rules, …), (handbook, base.commit, …)"
    line: 107
    claim: "시작 묶음은 팀 RULES.md 와 공통 HANDBOOK.md 를 기준 커밋(origin/HEAD) 등에서 통째로 싣고, 역할 문서(<roadmaps_dir><역할>/CLAUDE.md)도 기준 커밋의 내용으로 싣는다(role_block). 레포 뿌리 CLAUDE.md 는 싣지 않는다 — 그 전달은 Claude Code 의 적재에 맡겨져 있다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "**퍼지는 길은 시작 묶음 하나다.** … 이미 일하는 일꾼에게는 닿지 않으므로 현황이 「묶음 낡음」 을 알린다(§10). 급하면 리더가 그 일꾼을 멈추고 다시 보낸다."
    line: 858
    claim: "도는 일꾼에게 새 규칙을 실시간으로 넣는 장치는 없다. 현황이 알리고, 리더가 멈추고 다시 보내는 것이 정해진 길이다. 일꾼 작업 폴더의 같은 경로 파일은 '가지를 딴 날의 사본' 이라 읽지 않는다고 명시한다(§9 · §15)."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/scripts/team_status.py"
    anchor: "def stale(self, tip: str, block: dict) -> list: — checks = [(team.rules, …), (team_layout.handbook(roadmaps_dir), at, self.main), (team_layout.role_doc(roadmaps_dir, result.role), at, self.main)]"
    line: 435
    claim: "「묶음 낡음」 은 결과 파일 머리의 bundle_at(· rules_at) 때 글과 지금 글을 세 파일(팀 RULES.md · HANDBOOK.md · 그 일꾼의 역할 문서)에서만 견준다. 레포 뿌리 CLAUDE.md 가 바뀌어도 이 알림은 뜨지 않는다. 알림이 종료 코드를 바꾸지 않는다(docstring)."
    touches: []
    decides: []
  - id: RC7
    path: "docs/superpowers/roadmaps/worker/CLAUDE.md"
    anchor: "- 받은 규칙은 쓰기 전에 지금도 맞는지 확인한다."
    line: 4
    claim: "역할 문서는 파일 이름이 CLAUDE.md 이고 레포 안 docs/superpowers/roadmaps/<역할>/ 에 있다. Claude Code 규칙상 하위 폴더 CLAUDE.md 는 그 폴더의 파일을 읽거나 쓸 때 on demand 로 실린다(memory 문서). 시작 묶음의 명시적 전달과 별개로, 그 폴더를 건드린 세션에 자동으로 실릴 수 있다 — 이 레포에서 실측하지는 않았다."
    touches: []
    decides: []
  - id: RC8
    path: "plugins/spec-distill/dependencies.md"
    anchor: "- 확인한 판 — Claude Code 2.1.296 – 2.1.327."
    line: 23
    claim: "레포에 Claude Code 판 핀은 없고, 세션 기록 칸을 잰 판 범위만 적혀 있다. 지금 세션의 판은 레포에서 알 수 없다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "- **리더가 쓰는 자리.** … 기본 브랜치에 닿는 것은 규칙 고침뿐이다 — `rules-branch` 가 … PR 로 올린다. 그 머지가 사람 확인이다."
    line: 854
    claim: "팀 RULES.md 고침은 리더 상태 브랜치(conductor/<로드맵>) 사본에 먼저 쌓이고, 기본 브랜치로 가는 길은 rules-branch PR 의 사람 머지뿐이다. 상태 브랜치의 남의 고침은 `conductor_branch.py confirm` 으로 사용자가 확인하기 전에는 쓰지 않는다."
    touches: []
    decides: []

unanswered: |
  - Claude Code 가 세션 도중(압축 전) 고친 레포 뿌리 CLAUDE.md 를 다시 싣는지: 문서에 서술이 없어 확인하지 못했다. 실측이 필요하다.
  - FileChanged 훅의 기본 감시 파일과 출력이 맥락에 닿는지: hooks 문서의 해당 절(20만 자 이후)을 읽지 못했다.
  - Codex 하위 agent 가 AGENTS.md 를 받는지 · worktree 를 따로 쓰는지: 문서에 없다.
  - Copilot cloud agent 가 어느 브랜치의 지시 파일을 읽는지: 문서에 없다.
  - Copilot Memory 만료 90일 · 28일 충돌: 28일 쪽 페이지를 직접 열지 않았다.
  - Cursor 문서가 docs.grok.com 으로 옮겨진 경위(브랜드 이전)를 1차로 확인하지 못했다.
  - 오케스트레이터(claude-squad · Conductor 등)에서 규칙을 퍼뜨리는 1차 서술은 찾지 못했다.
  - 이 세션이 실제로 쓰는 Claude Code 판은 레포에서 확인되지 않는다.
```

Sources:
- [Claude Code — memory](https://code.claude.com/docs/en/memory)
- [Claude Code — sub-agents](https://code.claude.com/docs/en/sub-agents)
- [Claude Code — worktrees](https://code.claude.com/docs/en/worktrees)
- [Claude Code — agent teams](https://code.claude.com/docs/en/agent-teams)
- [Claude Code — hooks](https://code.claude.com/docs/en/hooks)
- [Claude Code — context window](https://code.claude.com/docs/en/context-window)
- [Claude Code — cross-session messaging](https://code.claude.com/docs/en/cross-session-messaging)
- [Claude Code — plugins reference](https://code.claude.com/docs/en/plugins-reference)
- [npm @anthropic-ai/claude-code latest](https://registry.npmjs.org/@anthropic-ai/claude-code/latest)
- [Codex — AGENTS.md](https://learn.chatgpt.com/docs/agent-configuration/agents-md)
- [Codex — subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents.md)
- [Codex — memories](https://learn.chatgpt.com/docs/customization/memories.md)
- [agents.md](https://agents.md/)
- [GitHub — repository custom instructions](https://docs.github.com/en/copilot/how-tos/configure-custom-instructions/add-repository-instructions)
- [GitHub — about cloud agent](https://docs.github.com/en/copilot/concepts/agents/cloud-agent/about-cloud-agent)
- [GitHub — Copilot Memory](https://docs.github.com/en/copilot/concepts/agents/copilot-memory)
- [GitHub — Copilot Memory (prompting-and-context, 28일 서술 출처 후보)](https://docs.github.com/en/copilot/concepts/prompting-and-context/copilot-memory)
- [Cursor/Grok Build — rules](https://docs.grok.com/build/agents-window/rules.md)
- [Cursor forum — alwaysApply 보고](https://forum.cursor.com/t/alwaysapply-true-rules-and-cursorrules-both-silently-treated-as-requestable-instead-of-auto-injected-cursor-3-0-16-macos/157431)
- [Aider — conventions](https://aider.chat/docs/usage/conventions.html)
- [OpenHands — skills](https://docs.openhands.dev/overview/skills.md)
- [OpenHands — repo microagent (옛)](https://docs.all-hands.dev/usage/prompting/microagents-repo)
- [Conductor — worktrees](https://www.conductor.build/docs/guides/git-worktrees/run-claude-code-with-git-worktrees)
- [claude-squad 소개(2차)](https://dev.to/stevengonsalvez/claude-squad-run-multiple-ai-agents-in-parallel-without-the-mess-1hfl)

Repo files read (absolute):
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/CLAUDE.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/docs/superpowers/roadmaps/HANDBOOK.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/docs/superpowers/roadmaps/worker/CLAUDE.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/team-files.md (§1 · §7 · §9 · §15)
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/scripts/start_bundle.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/scripts/team_status.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/scripts/team_rules.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/scripts/team_layout.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/dependencies.md
~~~~

### 조사 5 — orchestrator · R2 · 묶음 5

- 웹 근거 본체 재확인(web-fetch, 상한에 세지 않음): memory 원문 「if two instructions contradict each other, Claude may pick one arbitrarily.」 · 「Claude treats CLAUDE.md files and auto memory as context. They aren't enforced configuration.」 · plugins-reference 원문 「A `CLAUDE.md` at the plugin root isn't loaded as context … To include instructions that load into Claude's context, put them in a skill.」 · hooks: SubagentStart · SessionStart 의 additionalContext 는 요약으로만 봄(원문 미독 — 확인 못 함), 격리 worktree 에서 SubagentStart 발화 여부 문서에 없음, FileChanged 맥락 도달 확인 못 함.
- 이 기계의 Claude Code 판: 2.1.348(claude --version).
- 확인 RC16 — 확인 — plugins/spec-distill/scripts/team_status.py#def stale — 「묶음 낡음」 은 팀 RULES.md · HANDBOOK.md · 그 일꾼의 역할 문서만 견준다(384–390행 docstring). CLAUDE.md 는 견주지 않는다.
- 확인 RC17 — 확인 — plugins/spec-distill/references/team-files.md#「같은 규칙 글」 은 태그를 뺀 규칙 글이 앞뒤 공백을 떼고 글자가 같은 것이다 — 승격 후보의 겹침 판정은 글자 같음뿐이다(501행).
- 확인 RC18 — 확인 — plugins/spec-distill/scripts/team_rules.py#def _candidates — 한 팀의 RULES.md(op.team.rules)만 읽어 출처 둘 이상인 줄을 낸다(338–350행). 팀 · 로드맵을 넘는 되풀이는 세지 않는다.
- 확인 RC19 — 확인 — plugins/spec-distill/references/team-files.md#합치기 · 나이로 넘기기 · 새 규칙 맨 위는 하지 않는다 — RULES 8KB · HANDBOOK 16KB 가 기본 예산이고 근거 측정은 없다고 적혀 있다(519행). 시작 묶음이 둘을 통째로 싣는다.
### 조사 4 — blind_spot_prober · R2 · 묶음 4

~~~~
blind-spot-prober 결과 — 이슈 #445 (원칙이 일꾼에게 내려가지도, 전체 원칙으로 올라가지도 않는다)

사전 알림
- 받은 열린 결정 목록(`<open_decisions>`)이 비어 있다. 그래서 모든 항목의 `decides` 는 `[]` 다.
- framing 에 전제 P 번호가 없다. 그래서 `touches` 도 모두 `[]` 다.
- `supports` 는 이렇게 매겼다.
  - `current`: framing 이 지금 기우는 방향(이슈의 해결 후보 · 저자 의견 · 시작 묶음 중심의 계약)의 위험을 보이는 근거다.
  - `alternative`: 그 반대쪽 길의 사례다.
- 읽은 구현:
  - `start_bundle.py` 의 `rules_block` · `open_base`
  - `team_rules.py` 의 `candidates` · `_candidates`
  - `team-files.md` §7 · 45행 · 845–858행
  - `conducting-step-6.md`
  - 틀 `role-leader.md` · `HANDBOOK.md`
  - 레포 `CLAUDE.md`
  - `build_seed_inline_blob.py`

```yaml
hidden_assumptions:
  - assumption: "CLAUDE.md 의 「원칙」 과 HANDBOOK 의 규칙 줄은 같은 종류라서, 자리를 하나로 모으는 일은 합치기로 끝난다"
    why_risky: "HANDBOOK 줄은 형식이 기계로 검사된다. 한 줄에 하나씩 `- [태그] 글 · 출처: · 확인: · 반례 확인:` 꼴이어야 하고 `team_rules.py check` 가 이를 본다. #444 의 원칙은 여러 문장으로 된 산문이고 이 칸들이 없다. HANDBOOK 으로 합치면 검사에서 어긋나고, CLAUDE.md 로 합치면 플러그인이 대상 레포마다 꼴이 다른 CLAUDE.md 를 파싱하고 검사해야 한다. 고치는 범위도 다르다. CLAUDE.md 는 빌드 명령 · 깃 규칙 · 코딩 규칙이 섞인, 팀이 함께 쓰는 프로젝트 파일이다. 「자리 하나」 가 실제로는 「두 종류를 한 파일에 섞기」 가 되어 승격 계약(반례 확인)이 무력해질 수 있다."
    evidence:
      - url: "https://code.claude.com/docs/en/memory"
        supports: current
        claim: "프로젝트 CLAUDE.md 는 빌드 · 테스트 명령, 코딩 표준, 아키텍처 결정, 이름 규칙, 흔한 작업 흐름을 담는, 버전 관리로 팀이 함께 쓰는 지시 파일이다. 승격된 규칙만 두는 자리가 아니다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-17
        certainty: confirmed
  - assumption: "「레포 CLAUDE.md」 는 대상 레포마다 뿌리에 있는 파일 하나이고, 그 글을 읽으면 원칙 전부를 얻는다"
    why_risky: "이 일은 다른 레포에서도 도는 플러그인 동작이다. Claude Code 의 프로젝트 지시가 사는 자리는 여럿이다. `./CLAUDE.md` 말고도 `./.claude/CLAUDE.md` 가 있고, CLAUDE.md 가 없으면 AGENTS.md 를 읽는다. `@path` 가져오기는 4단까지 재귀하고 경로는 그 파일 기준으로 풀린다. CLAUDE.local.md 와 하위 폴더 CLAUDE.md 도 있다. 시작 묶음이 기준 커밋의 `CLAUDE.md` 원문을 그대로 실으면 세 경우에 원칙을 잃는다. `.claude/CLAUDE.md` 를 쓰는 레포에서는 0, AGENTS.md 를 쓰는 레포에서도 0이 된다. 가져오기를 쓰는 레포에서는 `@...` 줄만 남는다. 다 맞추려면 플러그인이 Claude Code 의 읽는 규칙을 다시 구현해야 하고, Claude Code 판이 바뀔 때마다 어긋난다."
    evidence:
      - url: "https://code.claude.com/docs/en/memory"
        supports: current
        claim: "프로젝트 지시는 `./CLAUDE.md` 나 `./.claude/CLAUDE.md` 에 있다. CLAUDE.md 가 없으면 AGENTS.md 를 대신 읽는다. 가져온 파일은 가져온 파일 기준의 상대 경로로 최대 4단까지 재귀한다. CLAUDE.md 가 AGENTS.md 로 가는 심볼릭 링크인 구성도 안내된다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-17
        certainty: confirmed
  - assumption: "시작 묶음에 기준 커밋의 원칙을 더 실으면 일꾼은 새 원칙을 따른다"
    why_risky: "두 길 모두 Claude Code 가 이미 CLAUDE.md 하나를 실어 둔 상태다. 세션 길에는 에픽 브랜치의 사본이 실린다. 하위 agent 길에는 리더 세션이 시작(또는 압축)할 때의 사본이 실린다. 묶음이 기준 커밋판을 더 실으면 한 맥락에 같은 「원칙」 절의 옛판과 새판이 함께 놓인다. 공식 문서는 서로 어긋나는 지시가 있으면 Claude 가 어느 쪽을 임의로 고를 수 있다고 한다. 「새 원칙이 이긴다」 는 보장이 없다. 같은 글이 두 번 실려 맥락 비용도 든다."
    evidence:
      - url: "https://code.claude.com/docs/en/memory"
        supports: current
        claim: "두 지시가 서로 어긋나면 Claude 는 하나를 임의로 고를 수 있다. CLAUDE.md 는 system prompt 뒤의 사용자 메시지로 전달되어 엄격한 준수가 보장되지 않는다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-17
        certainty: confirmed
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: current
        claim: "하위 agent 는 주 대화가 싣는 CLAUDE.md 계층 전부를 받는다. 내장 Explore · Plan 과 `omitClaudeMd: true` 인 정의는 CLAUDE.md 없이 시작한다. 규칙이 하위 agent 에 꼭 닿아야 하면 위임 프롬프트에 다시 적으라고 권한다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-17
        certainty: confirmed
  - assumption: "도는 일꾼의 브랜치에 기본 브랜치를 합치면(디스크의 파일이 바뀌면) 그 일꾼에게 새 원칙이 닿는다"
    why_risky: "실측 결과, 세션 도중에 바뀐 CLAUDE.md 는 맥락에 다시 실리지 않았다. 공식 문서상 다시 읽는 때는 압축(/compact) 때뿐이고, 뿌리 CLAUDE.md 를 디스크에서 다시 읽는다. 「다음 task 경계에서 merge 하라」 는 파일만 바꾸고 맥락은 그대로 둔다. 그러다 압축이 일어나는 순간 일하던 도중에 원칙이 조용히 바뀐다. 언제 바뀌는지 리더도 일꾼도 모른다. 격리 worktree 하위 agent 가 압축할 때 어느 디스크 경로를 다시 읽는지는 확인하지 못했다."
    evidence:
      - url: "https://code.claude.com/docs/en/memory"
        supports: current
        claim: "프로젝트 뿌리의 CLAUDE.md 는 압축을 견딘다. /compact 뒤 디스크에서 다시 읽어 세션에 다시 넣는다. 하위 폴더 CLAUDE.md 와 paths 규칙은 필요할 때 다시 실린다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-17
        certainty: confirmed
  - assumption: "`team_rules.py candidates`(출처 둘 이상)를 지휘 걸음에서 부르기만 하면 올라가는 길이 돈다"
    why_risky: "후보 계산에는 구조적 맹점이 둘 있다. 첫째, 「같은 규칙」 판정은 태그를 뺀 글자가 똑같은지만 본다. 모델 리더가 같은 교훈을 다른 말로 적으면 새 줄이 되고, 출처가 2에 닿지 않는다. 둘째, `_candidates` 는 한 팀의 RULES.md 만 읽는다. 다른 팀 · 다른 로드맵에서 되풀이된 교훈은 세지 않는다. 그러면 「부르는 걸음」 을 더해도 늘 「승격 후보 없음」 이 나온다. 조직의 교훈 기록 일반에서도 같은 실패가 보고된다. 적는 데까지는 되지만 다시 쓰는 데서 끊긴다."
    evidence:
      - url: "https://arxiv.org/abs/2510.04618"
        supports: current
        claim: "ACE(ICLR 2026)는 진화하는 playbook 의 실패 양식으로 brevity bias 와 context collapse 를 든다. 2차 해설에 따르면 항목별 delta 편집과, 의미 임베딩으로 겹침을 거르는 정리 단계로 대응한다. 글자 같음만으로는 겹침을 잡지 못한다는 쪽의 근거다."
        touches: []
        decides: []
        source_kind: primary
        certainty: uncertain
      - url: "https://www.projectmanagement.com/articles/261723/where-do-lessons-go-to-die-"
        supports: current
        claim: "많은 조직이 교훈을 적절히 적어 두지만, 그것을 배우고 지금의 프로젝트에 다시 쓰는 데서 실패한다."
        touches: []
        decides: []
        source_kind: secondary
        certainty: uncertain
  - assumption: "일꾼에게 더 많은 원칙이 닿을수록 원칙이 더 잘 지켜진다"
    why_risky: "세 문제를 다 풀면 지금 크기에 더해 묶음에 실리는 양이 는다. 지금도 시작 묶음은 RULES(8KB)와 HANDBOOK(16KB)을 조건 고르기 없이 통째로 싣는다. 여기에 CLAUDE.md 원칙과 승격분이 더해진다. 형식 정본은 합치기 · 나이로 넘기기를 하지 않는다고 정해 두었다. 그래서 규칙은 단조롭게 쌓인다. 지시가 늘고 맥락이 길어지면 지시 준수가 떨어진다는 측정이 있다. 원칙을 「닿게」 하는 장치가 그 원칙들 각각이 지켜질 가능성을 낮출 수 있다."
    evidence:
      - url: "https://arxiv.org/abs/2507.11538"
        supports: current
        claim: "지시 밀도를 10개에서 500개로 올리면 최상위 모델도 준수율이 떨어진다(최고 밀도에서 약 68%로 보고됨, 수치 재확인 필요). 앞쪽 지시를 더 따르는 쏠림도 관찰됐다."
        touches: []
        decides: []
        source_kind: primary
        certainty: uncertain
      - url: "https://research.trychroma.com/context-rot"
        supports: current
        claim: "입력이 길어지고 주제가 비슷한 방해 글이 늘수록 18개 모델 모두 성능이 덜 믿을 만해진다."
        touches: []
        decides: []
        source_kind: primary
        certainty: confirmed
      - url: "https://code.claude.com/docs/en/memory"
        supports: current
        claim: "CLAUDE.md 파일 하나는 200줄 아래를 목표로 하라. 길수록 맥락을 더 쓰고 준수가 떨어진다. 가져오기는 맥락 비용을 줄이지 않는다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-17
        certainty: confirmed
  - assumption: "새 원칙이 기본 브랜치에 머지된 것을 리더가 알아챈다"
    why_risky: "「도는 일꾼에게도 전한다」 는 리더가 계기를 알아채야 돈다. 그런데 리더 자신의 CLAUDE.md 도 세션을 시작할 때의 사본이다. 「묶음 낡음」 이 지켜보는 파일 목록에 CLAUDE.md 는 없다. #444 처럼 원칙은 로드맵 밖 PR 로 들어온다. 계기를 감지하는 장치가 없으면 전하는 길을 만들어도 발화하지 않는다. 발화해도 hc send 같은 도중 메시지는 받는 agent 가 무시할 수 있다. 다중 agent 실패 분류에 「다른 agent 의 입력을 무시함」 이 독립 양식으로 있다."
    evidence:
      - url: "https://arxiv.org/abs/2503.13657"
        supports: current
        claim: "MAST 분류(14개 실패 양식)는 agent 간 어긋남 범주에 「Ignored Other Agent's Input」 과 정보 누락을 둔다. 저자들은 이 실패들이 모델 능력만으로는 풀리지 않는 구조적 문제라고 본다."
        touches: []
        decides: []
        source_kind: primary
        certainty: confirmed
failure_modes:
  - mode: "원칙을 전하려고 기본 브랜치를 열린 에픽 브랜치에 합치는 계기를 넓히자, 합치기가 잦아져 재리뷰 · 충돌이 늘어난다"
    trigger: "걸음 6 의 merge 계기를 「기본 브랜치의 원칙 · 규칙 파일이 바뀌면」 으로 넓혔을 때. 원칙 PR 하나가 원칙과 무관한 코드 변경까지 모든 열린 에픽 브랜치로 끌어들인다. 되돌리기 중인 브랜치에 합치면 좁은 재리뷰를 처음부터 다시 본다."
    evidence:
      - url: "https://docs.kernel.org/6.12/maintainer/rebasing-and-merging.html"
        supports: current
        claim: "커널 메인테이너 지침은 back-merge 를 거의 언제나 피하라고 하고, Linus 는 불필요한 back-merge 보다 merge 충돌을 낫게 본다. 꼭 해야 하면 임의 커밋이 아닌 잘 알려진 안정 지점으로 하고 이유를 남기라고 한다."
        touches: []
        decides: []
        source_kind: primary
        certainty: confirmed
  - mode: "승격 목적지를 대상 레포의 CLAUDE.md 로 두자 플러그인의 쓰기가 막히거나 남의 파일을 고친다"
    trigger: "대상 레포의 CLAUDE.md 가 AGENTS.md 로 가는 심볼릭 링크인 경우(공식 문서가 안내하는 구성), 또는 `.claude/CLAUDE.md` 에 있는 경우. Edit · Write 는 심볼릭 링크를 거쳐 쓰지 않는다. 생성기는 `.claude` 경로 성분과 심볼릭 링크 폴더를 거절한다. 플러그인에 CLAUDE.md 를 쓰는 선례도 없다."
    evidence:
      - url: "https://code.claude.com/docs/en/memory"
        supports: current
        claim: "`ln -s AGENTS.md CLAUDE.md` 구성에서 Edit · Write 도구는 심볼릭 링크를 거쳐 쓰기를 거절하고 링크 대상을 고치라고 안내한다. Windows 클론에서는 그 링크가 한 줄짜리 파일이 된다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-17
        certainty: confirmed
  - mode: "CLAUDE.md 가 저절로 실리니 장치가 거의 필요 없다(저자 의견)는 길이 일부 일꾼에게 아무것도 전하지 못한다"
    trigger: "일꾼이 내장 Explore · Plan 이거나, 사용자 · 다른 플러그인이 `omitClaudeMd: true` 로 정의한 agent 일 때. 또는 격리 worktree 가 에픽 브랜치가 아니라 기본 브랜치에서 갈라질 때. 이때 원칙은 리더의 위임 글에 다시 적어야만 닿는다."
    evidence:
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: alternative
        claim: "`omitClaudeMd` 정의와 내장 Explore · Plan 은 CLAUDE.md 없이 시작한다. `isolation: worktree` 는 기본으로 부모 세션의 HEAD 가 아니라 기본 브랜치에서 갈라진다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-17
        certainty: confirmed
  - mode: "올라가기 걸음이 생겨도 HANDBOOK 이 계속 비거나, 반대로 거르지 않은 채 쌓여 집단 맥락이 낡는다"
    trigger: "글자가 같은 줄만 같은 규칙으로 세고 한 팀 안에서만 센다. 그래서 출처가 둘 이상인 후보가 거의 나오지 않는다(빈 쪽). 이를 보완하려고 리더 재량 승격을 넓히면 반례 확인 없이 쌓이고, 나이로 넘기기가 없어 낡은 줄이 남는다(쌓이는 쪽)."
    evidence:
      - url: "https://arxiv.org/abs/2510.04618"
        supports: both
        claim: "자기 개선 맥락은 다시 쓸 때 세부가 깎이는 context collapse 와 겹침 누적을 함께 겪는다. ACE 는 delta 편집과 주기적 겹침 정리로 둘을 다룬다."
        touches: []
        decides: []
        source_kind: primary
        certainty: uncertain
  - mode: "아직 바뀌는 team 형식 위에 설계해, 검증 때(다음 team 로드맵)는 이미 파일 꼴이 달라져 있다"
    trigger: "E4 계획 2/4 머지, 역할을 둘로 줄이는 PR #455, E5 켜기 대기 상태에서 같은 파일(시작 묶음 · 역할 문서 틀 · HANDBOOK · team-files.md)을 고친다. 실제로 돌려 보는 확인은 devbrew 의 다음 team 로드맵까지 미뤄져, 그때까지 이 일이 효과를 내는지 알리는 신호가 없다."
    evidence: []
confidence: 0.75
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/start_bundle.py"
    anchor: "def rules_block"
    line: 107
    claim: "시작 묶음은 팀 RULES.md(규칙 커밋)와 HANDBOOK.md(기준 커밋)의 글을 통째로 싣는다. CLAUDE.md · AGENTS.md 를 읽는 코드가 없다. 그러니 CLAUDE.md 를 더하면 Claude Code 가 이미 실은 사본과 겹친다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "「같은 규칙 글」 은 태그를 뺀 규칙 글이 앞뒤 공백을 떼고 글자가 같은 것이다"
    line: 501
    claim: "겹침 판정이 글자가 같은지만 본다. 같은 교훈을 다른 말로 쓰면 새 줄이 되어 출처가 쌓이지 않는다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/scripts/team_rules.py"
    anchor: "def _candidates"
    line: 338
    claim: "`candidates` 는 `op.team.rules`, 곧 한 팀의 RULES.md 만 읽어 출처가 둘 이상인 줄을 낸다. 팀 · 로드맵을 넘는 되풀이는 세지 않는다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "합치기 · 나이로 넘기기 · 새 규칙 맨 위는 하지 않는다"
    line: 519
    claim: "RULES 8KB · HANDBOOK 16KB 가 기본 예산이고 근거가 되는 측정은 없다. 두 파일이 시작 묶음에 통째로 실린다. 합치기 · 나이로 넘기기가 없어 규칙은 지우기 전까지 쌓인다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "틀이 바뀌었으므로 이미 깐 레포는 그 줄을 손으로 더한다"
    line: 538
    claim: "리더의 할 일을 역할 문서 틀에 더하는 고침은 이미 깐 레포에 닿지 않는다. 지휘 걸음 고침을 틀에만 두면 플러그인 동작으로 퍼지지 않는다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/references/conducting-step-6.md"
    anchor: "그 사이 합친 커밋은 좁은 재리뷰를 처음부터 다시 보게 한다"
    line: 5
    claim: "걸음 6 의 합치기는 되돌리기 중인 브랜치의 재리뷰를 처음부터 다시 하게 만든다. 합치는 계기를 넓히면 이 비용이 원칙 PR 마다 든다."
    touches: []
    decides: []
  - id: RC7
    path: "CLAUDE.md"
    anchor: "## 원칙"
    line: 5
    claim: "devbrew 의 #444 원칙은 여러 문장의 산문이다. `출처:` · `확인:` · `반례 확인:` 칸이 없어 HANDBOOK 줄 형식(team-files.md 495–500행)을 통과하지 못한다. 두 자리의 글은 꼴이 다르다."
    touches: []
    decides: []
  - id: RC8
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "대상 레포의 `.claude/` 아래에는 쓰지 않고"
    line: 45
    claim: "생성기는 `.claude` 경로 성분과 심볼릭 링크 폴더를 거절한다. `.claude/CLAUDE.md` 를 쓰는 레포나 CLAUDE.md 가 심볼릭 링크인 레포에서 CLAUDE.md 를 목적지로 삼는 쓰기는 이 테두리와 부딪힌다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "| 역할 문서 · HANDBOOK.md · REVIEW.md | 기본 브랜치(PR) |"
    line: 845
    claim: "「묶음 낡음」 이 지켜보는 파일은 역할 문서 · HANDBOOK · REVIEW · RULES 다. CLAUDE.md 는 이 목록에 없다. 로드맵 밖 PR 로 들어온 원칙 변경을 리더에게 알리는 신호가 없다."
    touches: []
    decides: []
  - id: RC10
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "퍼지는 길은 시작 묶음 하나다"
    line: 858
    claim: "도는 일꾼에게 있는 길은 「묶음 낡음」 알림과 멈추고 다시 보내기다. 다시 보내도 묶음에 실리는 것만 닿는다."
    touches: []
    decides: []
  - id: RC11
    path: "docs/superpowers/intent/2026-12-15-principles-flow-intent.audit.md"
    anchor: "### 라운드 4"
    line: 100
    claim: "team 형식은 아직 수리 중이고(E4 계획 2/4 머지 · 역할 둘 PR #455 열림 · E5 대기), 이 일과 같은 파일을 고친다. 설계 대상의 파일 꼴이 이 일의 착수 전에 바뀐다."
    touches: []
    decides: []
```

요약 — 가장 강한 premortem 세 가지
1. **한 맥락에 옛판과 새판의 원칙이 같이 놓인다.**
   - 두 길 모두 Claude Code 가 이미 CLAUDE.md 사본을 실어 둔다. 거기에 시작 묶음이 기준 커밋판을 더 실으면 두 판이 함께 놓인다.
   - 공식 문서는 어긋나는 지시 가운데 하나를 임의로 고를 수 있다고 한다.
   - 그러니 「묶음에 CLAUDE.md 싣기」 만으로는 새 원칙이 이긴다는 보장이 없다.
2. **올라가기 엔진(`candidates`)이 이름만 있을 수 있다.**
   - 글자가 같은 줄만 겹침으로 세고, 한 팀 안에서만 센다.
   - 그래서 지휘 걸음에 부르는 자리를 더해도 늘 「승격 후보 없음」 이 나올 공산이 크다.
3. **「도는 일꾼에게도」 의 계기와 수단이 둘 다 비어 있다.**
   - 계기: 리더 자신도 낡은 사본을 보고, 「묶음 낡음」 은 CLAUDE.md 를 지켜보지 않는다.
   - 수단: 파일을 합쳐도 맥락은 바뀌지 않다가, 압축 때 조용히 바뀐다.

덧붙여 짚을 위험
- 대상 레포마다 지시 파일의 자리가 다르다(`.claude/CLAUDE.md` · AGENTS.md · `@` 가져오기 · 심볼릭 링크). 플러그인 동작으로 바꾸는 이 일에서는 이것이 정본 자리를 정하는 데 직접 걸린다.
- 원칙이 쌓일수록 지시 준수가 떨어진다는 측정이 있다.
- 합치는 계기를 넓히면 재리뷰 비용이 늘고, 커널 지침은 back-merge 를 피하라고 한다.

확인하지 못한 것
- 격리 worktree 하위 agent 가 압축할 때 어느 경로의 CLAUDE.md 를 다시 읽는지.
- IFScale 의 정확한 수치(68%)와 ACE 의 의미 기반 겹침 정리 방식. 둘 다 2차 요약으로만 봤다.

Sources:
- [Claude Code — How Claude remembers your project](https://code.claude.com/docs/en/memory)
- [Claude Code — Subagents](https://code.claude.com/docs/en/sub-agents)
- [Agentic Context Engineering (arXiv 2510.04618)](https://arxiv.org/abs/2510.04618)
- [How Many Instructions Can LLMs Follow at Once? (arXiv 2507.11538)](https://arxiv.org/abs/2507.11538)
- [Chroma — Context Rot](https://research.trychroma.com/context-rot)
- [Why Do Multi-Agent LLM Systems Fail? (arXiv 2503.13657)](https://arxiv.org/abs/2503.13657)
- [Linux kernel — Rebasing and merging](https://docs.kernel.org/6.12/maintainer/rebasing-and-merging.html)
- [ProjectManagement.com — Where do lessons go to die](https://www.projectmanagement.com/articles/261723/where-do-lessons-go-to-die-)
~~~~

### 조사 6 — steelman_builder · R3 · 묶음 6

~~~~
```yaml
case_for_alternative:
  statement: "레포 전체 원칙의 정본을 레포 뿌리 지시 파일(CLAUDE.md 「원칙」 절)로 모으고, 승격 목적지도 그 절로 하며, 시작 묶음은 기준 커밋의 그 절을 싣는다."
  strongest: |
    내려가기 — 뿌리 CLAUDE.md 는 장치 없이 닿는 범위가 가장 넓다. 모든 세션이 시작할 때 싣고, 하위 agent 는 주 대화의 CLAUDE.md 계층을 받고, /compact 뒤에는 디스크에서 다시 실린다.
    시작 묶음은 묶음 명령을 직접 돌린 담당자에게만 닿는다. 그 담당자가 다시 띄우는 과제 구현 · 리뷰 agent 는 묶음을 돌리지 않는다. team 보내는 글의 틀도 그 agent 들에게 넘길 것으로 잠금 줄 · 임시 폴더 · 락 줄만 적고 규칙은 적지 않는다(RC25). CLAUDE.md 에 두면 그 아래 agent 까지 원칙이 닿는다(사본은 그 담당자 세션이 시작할 때의 것).
    자리 하나로 — 정본이 곧 실리는 파일이라 「가리키는 줄」 이 필요 없다. 하위 폴더에서 세션을 시작해도 본문이 실린다. 위 폴더 CLAUDE.md 의 @가져오기는 그때 펼쳐지지 않는 버그가 열려 있다(#78697).
    올라가기 — 승격 PR 이 고치는 파일이 사람들이 이미 원칙을 넣는 파일(#444)과 같아진다. 원칙이 로드맵 밖 PR 로 들어와도 자리가 둘로 갈라지지 않는다.
case_for_current:
  strongest: |
    자리 하나로 — HANDBOOK 은 이미 team 형식의 공통 규칙 정본이고, 낡은 사본을 피하는 장치가 그 경로에 다 걸려 있다. 시작 묶음이 기준 커밋에서 싣고(RC21), 「묶음 낡음」 이 바뀜을 재고(RC22), 결과 대조가 과제 브랜치의 무단 고침을 거절한다(RC23). CLAUDE.md 로 옮기면 이 셋을 꼴을 모르는 파일의 한 절 위에 다시 지어야 한다.
    다른 레포에서도 — 플러그인은 대상 레포의 지시 파일이 어디인지 모른다. 같은 마켓플레이스의 project-init 이 기본으로 AGENTS.md 를 정본으로 쓰고 CLAUDE.md 는 `@AGENTS.md` 한 줄로 바꾼다(RC26). 그 레포에는 원칙을 쓸 「CLAUDE.md 의 절」 이 없다. HANDBOOK 의 경로는 설정 키 하나에서 나온다.
    올라가기 — 출처 · 확인 · 반례 확인 칸을 줄마다 기계가 검사한다(RC24). 여러 지시가 섞인 CLAUDE.md 에서는 이 검사가 성립하기 어렵다.
    바깥 선례 — trigger 의 모순은 생각보다 작다. Codex 문서는 필수 지침을 「AGENTS.md or checked-in documentation」 에 두라고 하고, HANDBOOK 은 커밋된 문서다. Claude Code 는 @가져오기 파일을 시작 때 CLAUDE.md 와 함께 싣는다. OpenAI 는 하나의 큰 AGENTS.md 가 실패해 AGENTS.md 를 목차로, docs/ 를 정본으로 두고 검사를 기계로 돌렸다고 적는다. 「정본은 docs/ 파일, 지시 파일은 그것을 싣는 입구」 는 이 선례와 같은 모양이다.
premise_refutation:
  hits: [P5]
  why: |
    P5 는 팀 밖 세션이 「CLAUDE.md 가 HANDBOOK 을 가리키거나 @가져오기로 싣는 줄을 통해 원칙을 본다」 고 한다. 두 갈래 모두 근거와 부딪친다.
    (1) 「가리키는」 갈래 — https://code.claude.com/docs/en/memory 는 다른 파일을 읽으라고 말로만 적은 CLAUDE.md 에 대해 「Claude sees `AGENTS.md` only if it decides to open the file」 이라 한다. 가리키는 줄은 읽을지를 모델에게 맡기므로 「본다」 를 보장하지 못한다.
    (2) 「@가져오기」 갈래 — https://github.com/anthropics/claude-code/issues/78697 (열림, reproduced 라벨). 하위 폴더에서 시작한 세션은 위 폴더 CLAUDE.md 의 본문만 싣고 @가져오기를 펼치지 않는다. Anthropic 쪽이 2.1.233 에서 재현했고, 2.1.311 에서는 승인 창이 먼저 떴다는 보고가 있다. 레포 뿌리에서 시작한 세션에서는 펼쳐진다.
    반증의 범위 — (1) 은 가리키기만으로는 모자란다는 것이고, (2) 는 하위 폴더에서 시작한 세션에 한한다. 「레포 뿌리에서 시작한 Claude Code 세션은 @가져오기로 원칙을 본다」 로 좁히면 P5 는 선다. 이 기계의 판(2.1.348)에서 (2) 는 재지 않았다.
    S5(HANDBOOK 정본) 자체를 뒤집는 근거는 아니다. P1 · P2 · P3 · P4 와 직접 충돌하는 근거는 찾지 못했다.
premise_list_challenge: |
  빠진 전제 다섯과 trigger 의 흠 하나다.
  1. 일꾼이 띄운 agent — 「일꾼」 을 묶음을 직접 돌린 담당자로만 세고 있다. 담당자가 띄우는 과제 구현 · 리뷰 agent 에게는 묶음의 규칙이 닿지 않고, 보내는 글의 틀에도 넘기라는 말이 없다(RC25). 내려가기가 여기까지인지 정해야 한다.
  2. @가져오기와 겹침 — @가져오기를 두면 세션 길 일꾼은 에픽 브랜치의 옛 HANDBOOK 을 시작 때 싣고, 묶음으로 새 HANDBOOK 을 또 받는다. /compact 뒤에는 뿌리 CLAUDE.md 가 디스크의 옛 사본에서 다시 실리고 앞 대화는 요약된다. S6 의 「옛판·새판 겹침」 은 HANDBOOK 을 골라도 사라지지 않고, P5 를 살릴수록 커진다. 대안도 같은 문제를 갖는다.
  3. @가져오기 줄을 누가 넣나 — 생성기는 역할 문서 · HANDBOOK · RULES 만 깔고, 이 줄을 대상 레포의 지시 파일에 넣는 주체가 전제에 없다. project-init 을 거친 레포에서는 그 파일이 AGENTS.md 다. Codex 의 AGENTS.md 문서에는 @가져오기 지원이 적혀 있지 않다.
  4. 「원칙」 의 경계 — devbrew CLAUDE.md 의 나머지 절(git 흐름 · 판 올림 · 글)도 지켜야 할 규칙이다. 무엇이 HANDBOOK 줄이고 무엇이 지시 파일에 남는지 정하지 않으면 다음 원칙이 다시 CLAUDE.md 로 들어가 P1 이 깨진다.
  5. P4 의 조건 — 형식 검사는 team 로드맵을 인자로 받아야 돌고, 아니면 사용법 오류다(RC24). devbrew 에는 지금 team 로드맵이 없어 원칙만 고치는 로드맵 밖 PR 에서는 검사를 돌릴 수 없다. `- [` 로 시작하지 않는 산문은 세지도 검사하지도 않아, 산문 원칙을 그대로 붙이면 검사를 조용히 지나간다(RC27). 첫 team 로드맵이 생기면 앞의 것은 풀리므로 반증으로 세지 않았다.
  trigger 의 흠 — 「공식 문서가 저절로 실리는 지시 파일에 두라 한다」 는 Codex 쪽에서는 「또는 checked-in documentation」 까지다. Copilot 쪽은 이번에 확인하지 않았다.
recommendation: refined
refined_takes: |
  정본은 HANDBOOK 하나(S5 그대로) · 줄 꼴과 반례 확인 칸 · 예산 · 시작 묶음이 기준 커밋의 글을 싣는 길 · 「묶음 낡음」 · 과제 브랜치 무단 고침 거절.
  팀 밖 세션은 지시 파일(CLAUDE.md, 또는 그것이 가리키는 AGENTS.md)의 @가져오기 한 줄로 싣고, 닿는 범위를 「레포 뿌리에서 시작한 Claude Code 세션」 으로 적는다.
  옛판·새판이 겹칠 때 어느 글이 이기는지(묶음의 기준 커밋 글)를 묶음 쪽에서 말한다.
refined_drops: |
  P5 의 「가리키는 줄」 을 원칙이 닿는 길로 세는 것.
  「어느 세션이든 @가져오기로 본다」 는 범위 없는 주장.
  대상 레포의 지시 파일이 늘 CLAUDE.md 라는 가정.
  CLAUDE.md 「원칙」 절에 HANDBOOK 과 같은 원칙의 글을 함께 남겨 두는 것(P1).
evidence:
  - url: "https://code.claude.com/docs/en/memory"
    supports: current
    claim: "「Imported files are expanded and loaded into context alongside the CLAUDE.md that references them.」 — @가져오기로 실은 HANDBOOK 은 시작 때 CLAUDE.md 와 함께 실린다. 같은 쪽은 가져오기가 맥락 비용을 줄이지 않는다고도 적는다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: alternative
    claim: "AGENTS.md 를 읽으라고 말로만 적은 CLAUDE.md 는 「Claude sees `AGENTS.md` only if it decides to open the file」 — 가리키기만으로는 실리지 않는다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/78697"
    supports: alternative
    claim: "하위 폴더에서 시작하면 위 폴더 CLAUDE.md 의 본문만 실리고 @가져오기는 펼쳐지지 않는다. 열림 · reproduced, 2.1.233 에서 재현, 2.1.311 에서는 승인 창이 뜨는 변형 보고. 이 기계의 2.1.348 에서는 재지 않았다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/customization/memories.md"
    supports: current
    claim: "「Keep required team guidance in `AGENTS.md` or checked-in documentation.」 — 필수 지침의 자리로 커밋된 문서도 받는다. trigger 의 모순을 약하게 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://openai.com/index/harness-engineering/"
    supports: current
    claim: "하나의 큰 AGENTS.md 는 실패했다고 적고, AGENTS.md 를 목차로, 구조를 갖춘 docs/ 를 정본(system of record)으로 두고, 전용 린터와 CI 로 문서 구조를 검사했다."
    touches: [P1, P4]
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals"
    supports: both
    claim: "통과율 — 문서 없음 53%, skill 기본 53%, skill + 명시 지시 79%, AGENTS.md 색인 100%. 늘 실리는 글이 불러야 실리는 글을 이겼다(대안 쪽). 다만 AGENTS.md 에 든 것은 전문이 아니라 별도 파일을 가리키는 8KB 색인이었다(원안 쪽 — 늘 실리는 색인이 있으면 가리키기도 통했다)."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: alternative
    claim: "하위 agent 는 주 대화가 싣는 CLAUDE.md 계층을 받는다(Explore · Plan · web-fetch · omitClaudeMd 는 예외). 묶음을 돌리지 않는 아래 agent 에게도 CLAUDE.md 의 원칙은 닿는다. 빠지는 agent 에게 꼭 닿아야 할 규칙은 위임 글에 다시 적으라고 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/context-window"
    supports: alternative
    claim: "압축 뒤 뿌리 CLAUDE.md 는 디스크에서 다시 실리고 대화는 요약으로 바뀐다. CLAUDE.md 에 둔 원칙은 압축을 넘기지만, 에픽 브랜치에서는 그 사본이 옛판이라 묶음으로 받은 새판보다 오래 남을 수 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/agent-configuration/agents-md"
    supports: alternative
    claim: "Codex 는 폴더마다 AGENTS.override.md · AGENTS.md · 설정한 대체 이름만 찾고 「Filenames not on this list are ignored for instruction discovery」. @가져오기 지원은 이 쪽에 적혀 있지 않다. HANDBOOK 은 그대로는 Codex 세션에 저절로 실리지 않는다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2602.11988"
    supports: both
    claim: "레포 지시 파일은 성공률을 높이지 못하고 추론 비용을 20% 넘게 올렸으며, 사람이 쓰는 파일은 최소 요구만 적으라고 권한다. 어느 쪽이든 원칙을 모든 세션에 통째로 싣는 비용을 가리킨다. 검색 결과의 초록 요약으로만 봤고 본문은 읽지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-17"
    certainty: uncertain
repo_claims:
  - id: RC21
    path: "plugins/spec-distill/scripts/start_bundle.py"
    anchor: "def rules_block"
    line: 107
    claim: "HANDBOOK 은 이미 기준 커밋에서 통째로 실린다. 원칙을 HANDBOOK 줄로 옮기면 새로 보내는 담당자에게는 코드를 더하지 않고 닿는다. CLAUDE.md 는 싣지 않는다."
    touches: [P3]
    decides: []
  - id: RC22
    path: "plugins/spec-distill/scripts/team_status.py"
    anchor: "checks = [(team.rules, rules_from, lead), (team_layout.handbook(roadmaps_dir), at, self.main),"
    line: 435
    claim: "「묶음 낡음」 은 HANDBOOK 의 그때 글과 지금 기본 브랜치 글을 견준다. 원칙이 로드맵 밖 PR 로 HANDBOOK 에 들어와도 도는 일꾼의 낡음이 잡힌다. CLAUDE.md 는 견주지 않는다."
    touches: []
    decides: []
  - id: RC23
    path: "plugins/spec-distill/scripts/job_guard.py"
    anchor: "paths = [team.rules, team_layout.handbook(team.roadmaps_dir), jobs] + tpl"
    line: 140
    claim: "결과 대조는 과제 브랜치가 HANDBOOK 을 고친 것을 거절한다. CLAUDE.md 는 이 목록에 없어, 정본을 CLAUDE.md 로 두면 일꾼의 원칙 고침을 잡는 자리가 없다."
    touches: []
    decides: []
  - id: RC24
    path: "plugins/spec-distill/scripts/team_rules.py"
    anchor: "def open_team"
    line: 267
    claim: "규칙 검사는 `--roadmap` 이 필수이고 그 로드맵이 `layout: team` 이 아니면 사용법 오류로 끝난다. 검사가 돌면 HANDBOOK 줄의 출처 · 확인 · 반례 확인 칸이 비었는지 본다(`_rule`). `docs/superpowers/roadmaps/` 에서 줄 머리 `layout: team` 을 찾으면 0건이라 devbrew 에서는 지금 HANDBOOK 만 따로 검사할 길이 없다."
    touches: [P4]
    decides: []
  - id: RC25
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "### team 형식 — 계획 · 구현 담당자"
    line: 187
    claim: "team 보내는 글은 담당자에게 시작 묶음을 첫 걸음으로 돌리게 하지만, 담당자가 띄우는 과제 구현 · 리뷰 agent 에게 규칙이나 HANDBOOK 을 넘기라는 줄은 없다. 넘기라고 적은 것은 잠금 줄과 락 범위 줄이다."
    touches: []
    decides: []
  - id: RC26
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "**AGENTS.md를 canonical content source로**, **CLAUDE.md를 `@AGENTS.md` thin pointer로** 발행한다"
    line: 200
    claim: "project-init 은 기본으로 CLAUDE.md 를 `@AGENTS.md` 한 줄로 만든다(사용자가 「CLAUDE.md 에 바로 쓰기」 를 고르면 예외). 그 레포에서는 「CLAUDE.md 의 원칙 절」 이 정본 자리로 성립하지 않고, @가져오기 줄을 넣을 자리도 AGENTS.md 가 된다."
    touches: [P2, P5]
    decides: []
  - id: RC27
    path: "plugins/spec-distill/scripts/team_rules.py"
    anchor: "def parse_rules"
    line: 142
    claim: "`- [` 로 시작하지 않는 줄은 규칙으로 읽지 않고 어긋남도 내지 않는다. 산문 원칙을 HANDBOOK 에 그대로 옮기면 칸 검사를 받지 않은 채 묶음에 실린다. 계약을 쓰려면 한 줄 꼴로 바꿔야 한다."
    touches: [P4]
    decides: []
```
~~~~

### 조사 7 — orchestrator · R3 · 묶음 7

- 확인 RC21 — 확인 — plugins/spec-distill/scripts/start_bundle.py#def rules_block — HANDBOOK 은 이미 기준 커밋에서 통째로 실리고 CLAUDE.md 는 싣지 않는다
- 확인 RC22 — 확인 — plugins/spec-distill/scripts/team_status.py#checks = [(team.rules, rules_from, lead), (team_layout.handbook(roadmaps_dir), at, self.main), — HANDBOOK 의 그때 글과 지금 기본 브랜치 글을 견준다
- 확인 RC23 — 확인 — plugins/spec-distill/scripts/job_guard.py#paths = [team.rules, team_layout.handbook(team.roadmaps_dir), jobs] + tpl — 결과 대조가 지키는 경로에 HANDBOOK 이 있고 CLAUDE.md 는 없다
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/team_rules.py#def open_team — 검사는 --roadmap 이 필수(313행)이고 team 형식 로드맵을 연다. devbrew 에는 team 로드맵이 없다(RC5)
- 확인 RC25 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#### team 형식 — 계획 · 구현 담당자 — 담당자가 띄우는 agent 에게 싣으라는 것은 락 범위 줄과 잠금 줄뿐이고, 그 절에 HANDBOOK · RULES 는 0건
- 확인 RC26 — 확인 — plugins/project-init/skills/project-init/SKILL.md#**AGENTS.md를 canonical content source로**, **CLAUDE.md를 `@AGENTS.md` thin pointer로** 발행한다 — 200행
- 확인 RC27 — 확인 — plugins/spec-distill/scripts/team_rules.py#def parse_rules — `- [` 로 시작하는 줄만 규칙으로 읽는다
- 확인 RC28 — 확인 — CLAUDE.md#- 판 올림 — 실측(2026-12-17, Claude Code 2.1.348): 작업 폴더 CLAUDE.md 끝에 본문 표지와 `@docs/superpowers/intent/probe-import-tmp.md`(가져올 파일에 다른 표지)를 임시로 넣고 `claude -p … --model sonnet --no-session-persistence` 를 두 자리에서 두 번씩 돌렸다. 레포 맨 위 — 두 표지 모두 보임(2/2). 하위 폴더 plugins — 본문 표지만 보이고 가져온 표지는 없음(2/2). 앞서 임시 레포에서 잰 실행은 본문 표지도 안 보여(양성 대조 실패) 버렸다. 표지와 파일은 걷었다
- 웹 근거 재확인(web-fetch): https://code.claude.com/docs/en/memory — 「Claude sees `AGENTS.md` only if it decides to open the file」 · 「Imported files are expanded and loaded into context alongside the CLAUDE.md that references them.」 확인 · https://github.com/anthropics/claude-code/issues/78697 — 열림, reproduced 확인 · https://openai.com/index/harness-engineering/ — 네 주장 확인 · https://vercel.com/blog/agents-md-outperforms-skills-in-our-agent-evals — 53 · 53 · 79 · 100%, 색인 확인 · https://learn.chatgpt.com/docs/agent-configuration/agents-md — @가져오기 언급 없음은 확인, 「Filenames not on this list are ignored …」 인용은 원문을 보지 못해 확인 못 함

### 조사 8 — orchestrator · R6 · 묶음 8

실측 — 버리는 worktree(origin/main 사본)에서 HANDBOOK 끝에 표지 글자를 붙이고 `claude -p`(sonnet)로 지시 파일에서 본 표지를 그대로 옮기게 했다. 본문 표지가 양성 대조다.

- 확인 RC29 — 확인 — docs/superpowers/roadmaps/HANDBOOK.md#HANDBOOK — 레포 맨 위에서 시작한 세션은 세 배치에서 모두 HANDBOOK 표지를 봤다(각 2/2): CLAUDE.md 가 `@docs/superpowers/roadmaps/HANDBOOK.md` · CLAUDE.md 가 `@AGENTS.md` 이고 AGENTS.md 안에 그 줄 · CLAUDE.md 없이 AGENTS.md 안에 그 줄
- 확인 RC30 — 확인 — docs/superpowers/roadmaps/HANDBOOK.md#HANDBOOK — 첫 배치의 세션이 띄운 하위 agent(general-purpose, 격리 없음)도 본문 표지와 HANDBOOK 표지를 둘 다 봤다(2/2 · 부모가 준 글에는 표지가 없었다)

### 조사 9 — repo_researcher · R6 · 묶음 9

~~~~
repo_claims 는 이 워크트리의 지금 코드와 `.probe-pr455.diff` 를 직접 읽은 것이다. 읽기 도구만 써서 git 이력, PR 의 실제 상태, 테스트 실행은 보지 않았다.

**먼저 볼 것**
- PR #455 의 diff 는 로드맵 글 셋(roadmap.md, E4.md, E5.md)만 고친다. 코드와 설계문서는 건드리지 않는다.
- E4 의 남은 계획 넷은 계획 문서가 이 트리에 없다. 새로 든 둘(team-roles-two, job-guard-rework)은 설계 절도 없다. 그래서 「그 뒤」 판단은 계획 글이 아니라 범위 글과 설계 §3 · §4 에서 나온 것이다.
- 질문의 전제 둘이 코드와 다르다. (6)은 글자 같은 줄이 아니라 `출처` 수로 후보를 센다(RC12). (4)는 `--roadmap` 만이 아니라 그 로드맵이 team 형식이기를 요구한다(RC9).
- 결정에 가장 크게 닿는 것은 RC6 이다. devbrew 의 HANDBOOK.md 는 플러그인 틀과 같은 글로 둔다는 사용자 결정(B31)이 있고, E4 마지막 계획이 그 바이트 같음 락을 더한다.

**대조표 — 지금 사실이 E4(계획 여섯) · E5 뒤에도 서는가**

| # | 지금 코드 | 그 뒤 | 근거 |
|---|---|---|---|
| 1 | 맞다. 기준 커밋(기본 브랜치)에서 통째로 싣는다. team 형식 로드맵에서만 돈다 | 그대로 설 것으로 보인다. E4 가 고르기와 묶음 예산을 「안 한다」 에 둔다. start_bundle.py 의 다른 자리는 바뀐다 | RC1 · RC2 · RC3 · RC4 |
| 2 | 맞다. 셋을 견준다. 「끝」 줄이 없는 결과 파일만 보고 review 는 뺀다 | 견주는 셋을 바꾸는 계획 글은 없다. 역할은 둘로 준다 | RC7 |
| 3 | 맞다. 레포 안의 HANDBOOK 틀도 지킨다 | 다시 짓는 범위에 규칙 파일 행은 없다. 계획이 없어 확정하지 못했다 | RC8 |
| 4 | 맞다. team 형식이어야 한다 | 바꾸는 계획 없음. 역할 값 검사만 좁아진다 | RC9 · RC10 |
| 5 | 맞다. 규칙을 넘기라는 줄이 없다 | 마지막 계획은 검수 기준(REVIEW.md)만 더한다. 규칙 줄은 어느 계획에도 없다 | RC11 |
| 6 | 절반만 맞다. 한 팀 RULES.md 만 보지만 세는 것은 `출처` 수다 | 바꾸는 계획 없음 | RC12 |
| 7 | 규칙, 승격, HANDBOOK 걸음이 없다 | E4 · E5 예약에 없다. E2 계획 4 가 낱말만 고친다 | RC13 |

**OQ41 · OQ48** — 여섯 계획 어디에도 들지 않고 빠진다(RC4 · RC5).
- OQ41: 설계가 「기각」 으로 닫았다. 다시 적는 자리는 고르기를 켤 때 정하고, 단위는 UTF-8 바이트로 이미 정해졌다.
- OQ48: 「미룬다」 로 닫았다.
- 켜는 조건: 규칙 파일이 예산을 넘거나, 잘못 닿아 일꾼을 오도한 첫 규칙이 나올 때.
- 받는 에픽은 없다. 묶음 E4.md 는 둘을 아직 [열림] 으로 적고 있고 PR #455 도 그 줄을 고치지 않는다.

**남은 계획 가운데 이 파일들을 고치는 것**

순서는 PR #455 의 브랜치 줄이다. 파일은 설계 `## Files to Modify` 와 경로 예약에서 왔고, 「추정」 은 내가 코드에서 이끌어 낸 것이다.

| 계획(브랜치) | 닿는 파일 |
|---|---|
| E4 셋째 team-roles-two (새로 듦, 파일 목록 없음) | 예약에 `roadmaps/designer/` · `writer/` 가 더해짐. 추정: `shared/settings/team_layout.py` 의 ROLES, `templates/team/`, team-files.md, 역할을 무는 테스트 |
| E4 넷째 result-and-walk-repairs (옛 계획 3) | start_bundle.py · team_status.py · job_results.py · walk_table.py · team-files.md · conducting-team.md · role-worker 틀과 사본 |
| E4 다섯째 job-guard-rework (새로 듦, 파일 목록 없음) | job_guard.py 와 출처 검사. 추정: team_check.py |
| E4 여섯째 team-layout-wording (옛 계획 4) | conductor-dispatch.md · conducting-team.md · HANDBOOK 바이트 같음 락 |
| E5 team-layout-default | roadmap_write.py · team_write.py · team_layout.py · team-files.md. 일곱 자리의 파일은 예약에 없다 |
| E2 계획 4 leader-wording (같은 로드맵, 계획 문서 없음) | conducting-step-6.md · conductor-dispatch.md 의 낱말 |
| artifact-dashboard E2 · E5 (다른 로드맵) | conductor-dispatch.md 를 예약함 |

E4 의 브랜치 줄에서 team_rules.py 를 고치기로 적힌 남은 계획은 찾지 못했다. 설계에서 그 파일을 고치는 것은 계획 1 이고 이미 머지됐다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/start_bundle.py"
    anchor: "def rules_block — \"팀 규칙 파일 · 공통 규칙 파일의 글을 통째로 싣는다\""
    line: 107
    claim: "HANDBOOK 은 base.commit(기본 브랜치 커밋)에서, 팀 RULES.md 는 base.rules_commit 에서 읽어 글 전부를 싣는다. 조건으로 거르지 않는다. 예산을 넘으면 알림 한 줄을 내고 그대로 싣고, 파일이 없으면 알림만 낸다."
    touches: []
    decides: [OQ14, OQ18]
  - id: RC2
    path: "plugins/spec-distill/scripts/team_rules.py"
    anchor: "open_team — \"team 형식 로드맵이 아니다\""
    line: 299
    claim: "시작 묶음은 open_team 을 거치므로 머리말이 layout: team 인 로드맵에서만 나온다. docs/superpowers/roadmaps 아래 roadmap.md 가운데 그 표시가 있는 것은 찾지 못했고 팀 RULES.md 파일도 없다. 그래서 지금 이 레포의 로드맵에서는 HANDBOOK 이 묶음으로 일꾼에게 닿지 않는다. 새 형식을 기본으로 켜는 것은 E5, 옛 로드맵을 옮기는 것은 R5 의 범위다."
    touches: []
    decides: [OQ18]
  - id: RC3
    path: "docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md"
    anchor: "#### 3.3 시작 묶음"
    line: 184
    claim: "E4 가 start_bundle.py 에 남긴 고침은 구현 묶음의 `쓸 것` 아래 두 줄, 검수 묶음의 `쓸 것`, 없는 계획 브랜치의 멈춤 문구다(역할이 다른 이어 쓰기는 §3.2). 규칙을 싣는 부분은 들어 있지 않다. 옛 계획 3 의 몫이고 PR #455 뒤로는 브랜치 줄의 넷째다."
    touches: []
    decides: [OQ14, OQ18]
  - id: RC4
    path: "docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md"
    anchor: "### §5 하지 않는 것 — a3 \"규칙 줄을 조건으로 골라 싣기 · 묶음 전체 예산\""
    line: 216
    claim: "고르기와 묶음 전체 예산은 하지 않는다. 켜는 조건은 규칙 파일이 예산을 넘거나, 잘못 닿아 일꾼을 오도한 첫 규칙이 나올 때다(사용자 결정 B17). 근거 하나가 「규칙 줄이 지금도 0개다」 인데, 원칙을 HANDBOOK 에 넣으면 그 근거는 사실이 아니게 된다. 켜는 조건 둘은 그것만으로 차지 않는다. §5 는 이 표를 「미룸이 아니다 — 받는 곳이 없다」 고 적는다. PR #455 의 고친 범위 글도 이 항목을 「안 한다」 에 그대로 둔다."
    touches: []
    decides: [OQ14, OQ18]
  - id: RC5
    path: "docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md"
    anchor: "## 번호 대조 — OQ41 · OQ48 행"
    line: 509
    claim: "OQ41 은 기각이다 — 다시 적는 자리는 고르기를 켤 때 정하고(지금은 결과 파일 머리가 규칙을 읽은 커밋만 적는다) 예산 단위는 UTF-8 바이트로 정해져 있다. OQ48 은 「팀 목록이 커질 때까지 미룬다」 로 반영이다. 묶음 파일 E4.md §3 은 둘을 여전히 [열림] 으로 적고 PR #455 는 그 줄을 고치지 않는다."
    touches: []
    decides: [OQ14, OQ18]
  - id: RC6
    path: "docs/superpowers/specs/2026-11-14-team-file-contract-design.md"
    anchor: "B31 — \"devbrew 의 역할 문서 넷과 HANDBOOK.md 는 플러그인 틀과 같은 글로 둔다\""
    line: 819
    claim: "사용자 결정 B31 이 devbrew 의 HANDBOOK.md 를 플러그인 틀(plugins/spec-distill/templates/team/HANDBOOK.md)과 같은 글로 둔다고 정했다. 지금 두 파일은 글이 같고(제목과 머리말 한 줄, 규칙 줄 0개) 그것을 재는 락은 역할 문서에만 있다. E4 설계 §4 b19 와 AC34 가 HANDBOOK 한 쌍의 바이트 같음 락을 마지막 계획에서 더한다. 그 뒤 devbrew 원칙을 레포의 HANDBOOK.md 에만 넣으면 락이 붉어지고, 틀에도 넣으면 새로 까는 소비자 레포에 devbrew 원칙이 실린다. 틀은 배포 파일이라 판도 올려야 한다."
    touches: []
    decides: [OQ17, OQ18]
  - id: RC7
    path: "plugins/spec-distill/scripts/team_status.py"
    anchor: "def stale — checks = [(team.rules, …), (team_layout.handbook(…), …), (team_layout.role_doc(…), …)]"
    line: 384
    claim: "단계 · 계획마다 가장 새 결과 파일 가운데 「끝」 줄이 없는 것만 보고 RULES · HANDBOOK · 그 역할 문서의 글을 견줘 다르면 알림 줄에 바뀐 파일 경로를 싣는다. 어느 규칙 줄이 바뀌었는지는 말하지 않는다. review 단계와 REVIEW.md 는 보지 않는다(사용자 결정 B29). 도는 일꾼에게 보내지 않고 그 블록의 notes 에만 쌓인다. 남은 E4 계획이 team_status.py 를 고치지만(막힘 파일 알림 · 조상 판정 머리) 견주는 셋을 바꾸는 글은 찾지 못했다."
    touches: []
    decides: [OQ16, OQ18]
  - id: RC8
    path: "plugins/spec-distill/scripts/job_guard.py"
    anchor: "def _protected — paths = [team.rules, team_layout.handbook(team.roadmaps_dir), jobs] + tpl"
    line: 133
    claim: "team 형식 과제 브랜치에 HANDBOOK 사본이나 레포 안의 그 틀을 고친 변경이 남으면 결과 대조가 거절한다. 되돌려서 남은 변경이 없으면 받고 알린다. 그래서 원칙을 넣는 일은 과제 브랜치가 아닌 곳에서 해야 한다. PR #455 가 더한 다시 짓기의 범위는 「결정 기록 판정과 출처 내용 검사」 이고 규칙 파일 행은 이름이 없다. 설계와 계획이 아직 없어 그대로 남는다고 확정하지 못했다."
    touches: []
    decides: [OQ18]
  - id: RC9
    path: "plugins/spec-distill/scripts/team_rules.py"
    anchor: "build_parser — p.add_argument(\"--roadmap\", required=True)"
    line: 313
    claim: "check 와 candidates 둘 다 --roadmap 이 필수이고 그 로드맵이 team 형식이 아니면 사용법 오류(2)다. 팀 RULES.md 가 없는 것도 어긋남으로 센다. HANDBOOK 하나만 검사하는 길이 없어, team 로드맵이 없는 지금은 HANDBOOK 에 넣은 줄의 꼴과 예산을 이 명령으로 검사할 수 없다. 이것을 바꾸는 남은 계획은 찾지 못했다."
    touches: []
    decides: [OQ17, OQ18]
  - id: RC10
    path: "shared/settings/team_layout.py"
    anchor: "ROLES = (\"leader\", \"designer\", \"writer\", \"worker\")"
    line: 26
    claim: "규칙 줄의 `조건: 역할=` 값 검사(team_rules._conditions), start_bundle 의 --role 선택지, 결과 파일 role 검사가 모두 이 상수를 읽는다. 역할이 둘로 줄면 역할=designer · writer 인 규칙 줄은 「조건 역할 의 값이 아니다」 어긋남이 된다. HANDBOOK 줄의 역할 조건은 leader · worker 만 쓰면 앞뒤로 선다. test_team_rules.py 의 `worker|writer` 단언도 바뀐다."
    touches: []
    decides: [OQ17, OQ18]
  - id: RC11
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "### team 형식 — 계획 · 구현 담당자 (펜스)"
    line: 187
    claim: "이 펜스가 담당자가 띄우는 agent 에게 넘기라고 하는 것은 코퍼스 락 줄과 스위트 잠금 줄 · 경로다. 모델 등급은 호출 칸에 싣게 한다. 묶음의 규칙이나 HANDBOOK 줄을 넘기라는 문장은 없다. E4 설계 §4(c2b, AC32)는 과제 리뷰와 마지막 전체 리뷰 agent 에게 검수 기준 파일을 싣는다는 문장을 마지막 계획에서 더한다. 관련 줄을 넘기는 문장을 넣으면 그 자리와 겹친다."
    touches: []
    decides: [OQ15, OQ18]
  - id: RC12
    path: "plugins/spec-distill/scripts/team_rules.py"
    anchor: "def candidates — \"출처가 둘 이상인 규칙 줄\""
    line: 155
    claim: "승격 후보는 한 팀 RULES.md 에서 `출처:` 조각이 둘 이상인 줄이다. 글자가 같은지는 보지 않고 다른 팀의 RULES.md 도 읽지 않는다. 글자 같음은 check 쪽의 일이고 그 팀 RULES.md 와 HANDBOOK 사이(와 각 파일 안)에서만 본다. 그래서 두 팀에 따로 적힌 같은 규칙은 출처가 하나씩이면 후보로 나오지 않는다. references 의 지휘 걸음 문서(con*.md)에서 candidates 를 부르라는 자리는 찾지 못했다."
    touches: []
    decides: [OQ12]
  - id: RC13
    path: "plugins/spec-distill/references/conducting-step-6.md"
    anchor: "### 6. 머지 뒤 — 기본값"
    line: 4
    claim: "머지 뒤 걸음은 열린 브랜치 다시 대조 · 남은 에픽 재평가와 재분해 · worktree 와 임시 폴더 정리 · 기다리던 구현 보내기 · 넘김 확인이다. 이 파일에 「규칙」 · RULES · HANDBOOK 이 한 번도 나오지 않아, 에픽이 머지될 때마다 승격 후보를 보는 걸음은 새로 넣어야 한다. 이 파일은 E4 · E5 의 경로 예약에 없고(PR #455 뒤에도) E2 와 E3 이 예약하고 있다."
    touches: []
    decides: [OQ12, OQ18]
  - id: RC14
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "AC30 — \"「지휘자」 와 「지휘 세션」 이 0 건이다\""
    line: 427
    claim: "E2 계획 4(feature/leader-wording)가 규칙 문서 전반의 낱말을 바꾼다. 계획 문서가 없고 conducting-step-6.md 와 conductor-dispatch.md 에 「지휘자」 가 남아 있어 아직 하지 않은 일로 보인다. 두 파일에 문장을 더하면 이 계획과 같은 줄에서 부딪힐 수 있다."
    touches: []
    decides: [OQ18]
  - id: RC15
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "\"퍼지는 길은 시작 묶음 하나다.\""
    line: 858
    claim: "형식 정본은 규칙이 시작 묶음으로만 닿고, 이미 일하는 일꾼에게는 닿지 않으며, 급하면 멈추고 다시 보낸다고 적는다. 도는 일꾼에게 메시지로 알리기로 하면 이 문장을 고쳐야 한다. 이 파일은 E4 와 E5 가 함께 예약하고 있다."
    touches: []
    decides: [OQ16, OQ18]
  - id: RC16
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "받은 고침 줄 — \"받은 고침 · <YYYY-MM-DD HH:MM> · …\""
    line: 128
    claim: "세션 담당자에게는 도는 중의 고침을 hc send 로 보내고, 담당자가 결과 파일에 `받은 고침` 한 줄을 적으며, 리더는 다음에 돌아올 때 그 줄이 없으면 닿지 않은 것으로 보는 길이 이미 있다. team 형식에서는 결과 대조가 읽지 않는 글이라 기계가 빠짐을 알리지 않는다. 이 절은 세션 담당자 길의 것이다."
    touches: []
    decides: [OQ16]
  - id: RC17
    path: "docs/superpowers/intent/.probe-pr455.diff"
    anchor: "+- 브랜치: feature/team-layout-repairs, feature/human-line-sessions, feature/team-roles-two, feature/result-and-walk-repairs, feature/job-guard-rework, feature/team-layout-wording"
    line: 39
    claim: "PR #455 는 E4 브랜치를 넷에서 여섯으로 늘리고, 역할 둘로 줄이기와 결과 대조 다시 짓기를 범위에 더하고, 경로 예약에 designer/ · writer/ 폴더를 더한다. E5 는 「역할 문서 넷」 이 「둘」 로만 바뀐다. 범위 글의 「계획 4」(옮긴 질문의 선택지 이름)는 그대로라 여섯 계획의 번호와 어긋난다. 이 트리의 설계 §6 도 아직 계획 넷이다."
    touches: []
    decides: [OQ18]
unanswered: "PR #455 가 머지됐는지와 최신 diff 인지, team-roles-two · job-guard-rework 가 어느 줄을 고칠지(설계 · 계획이 이 트리에 없다), #444 의 원칙 산문(이 질문의 읽을 것에 없어 열지 않았다), OQ13 의 문장을 둘 자리 — 레포에서 확정하지 못했다."
```

관련 파일(모두 /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/ 아래)
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/scripts/start_bundle.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/scripts/team_rules.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/scripts/team_status.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/scripts/job_guard.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/shared/settings/team_layout.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/conductor-dispatch.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/conducting-step-6.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/team-files.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/tests/test_team_files.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/docs/superpowers/roadmaps/HANDBOOK.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/docs/superpowers/specs/2026-11-14-team-file-contract-design.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md
~~~~

본체 확인(임시 번호 → 전체 번호):

- 확인 RC31 — 확인 — plugins/spec-distill/scripts/start_bundle.py#rules_block — RC1: 기준 커밋에서 HANDBOOK · RULES 를 통째로 싣는다
- 확인 RC32 — 확인 — plugins/spec-distill/scripts/team_rules.py#open_team — RC2 · RC9: `--roadmap` 필수이고 team 형식이 아니면 사용법 오류. docs/superpowers/roadmaps 의 `layout: team` 은 0건
- 확인 RC33 — 확인 — docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md#3.3 시작 묶음 — RC3: 남은 고침에 규칙 싣기는 없다
- 확인 RC34 — 확인 — docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md#§5 하지 않는 것 — RC4: 고르기와 묶음 전체 예산은 사용자 결정 B17 로 미룸. 켜는 조건은 예산 초과 또는 잘못 닿아 오도한 첫 규칙
- 확인 RC35 — 확인 — docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md#번호 대조 — RC5: OQ41 기각 · OQ48 미룸으로 답함. E4.md 는 둘을 아직 [열림] 으로 적는다
- 확인 RC36 — 확인 — docs/superpowers/specs/2026-11-14-team-file-contract-design.md#B31 — RC6: 사용자 결정(2026-11-16) 「역할 문서 넷과 HANDBOOK.md 는 플러그인 틀과 같은 글로 둔다」. 지금 두 파일은 바이트까지 같고, E4 설계 §4(b19 · AC34)가 HANDBOOK 한 쌍의 바이트 같음 락을 마지막 계획에서 더한다
- 확인 RC37 — 확인 — plugins/spec-distill/scripts/team_status.py#stale — RC7: 견주는 셋은 RULES · HANDBOOK · 역할 문서
- 확인 RC38 — 확인 — plugins/spec-distill/scripts/job_guard.py#_protected — RC8: 과제 브랜치에 남은 HANDBOOK 고침을 거절한다. 다시 짓기 뒤에도 그런지는 미확인(계획이 아직 없다)
- 확인 RC39 — 확인 — shared/settings/team_layout.py#ROLES — RC10: 지금 역할 값은 leader · designer · writer · worker
- 확인 RC40 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#team 형식 — 계획 · 구현 담당자 — RC11: 규칙을 아래 agent 에 넘기라는 문장은 없다
- 확인 RC41 — 확인 — plugins/spec-distill/scripts/team_rules.py#candidates — RC12: 세는 것은 글자 같음이 아니라 한 줄의 `출처` 수(둘 이상)다. RC17 · RC18 을 적을 때의 「글자 같음만 센다」 는 정확하지 않았다 — 글자 같음은 check 의 겹침 알림 쪽이다
- 확인 RC42 — 확인 — plugins/spec-distill/references/conducting-step-6.md#6. 머지 뒤 — 기본값 — RC13: HANDBOOK · RULES · 규칙이라는 낱말 0건
- 확인 RC43 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#AC30 — RC14: 「지휘자」 낱말을 0건으로 만드는 계획이 남아 있고 걸음 6 에 1곳 · 보내는 글 문서에 18곳 남았다
- 확인 RC44 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/E4.md#E4 — RC17: PR #455 diff 가 E4 브랜치를 여섯으로 늘린다. diff 는 로드맵 글 셋만 고친다
- RC15 · RC16 은 조사 11 의 RC58 · RC52 와 같은 자리라 거기서 확인했다

### 조사 10 — repo_researcher · R6 · 묶음 9

~~~~
레포 뿌리: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow` (아래 path 는 모두 여기 기준)

## 답
- 같은 내용이 되풀이된 교훈 묶음을 표본에서 14개 찾았다. 12개는 로드맵을 넘었고 2개는 한 로드맵 안에서만 나왔다.
- 따로 적힌 교훈이 글자까지 같은 경우는 0건이다. 글자가 같은 것은 모두 복사이거나 같은 발화의 인용이었다.
- `candidates` 를 표본에 대면 후보는 0줄이다. 코드를 읽고 낸 판단이고 명령은 돌리지 않았다(Bash 도구 없음).

## 표본
- **모집단:** `## 지휘 기록` 절 47개(specs 45 · roadmaps 2). 로드맵 묶음은 9개다.
- **표본:** 16절 · 로드맵 8개. 15절은 전문을 읽었다. `2026-11-24-leader-step-guides-restart-design.md` 는 711행에서 시작하는 절 가운데 760–817행만 읽었다.
- **고른 법:** 로드맵마다 하나 이상을 노린 편의 표본이다(무작위 아님).
- **빠진 로드맵:** artifact-dashboard. 지휘 기록 절을 찾지 못했다.
- **표본 밖 보강:** 묶음 1 · 2 · 5 · 10 · 11 에는 grep 으로 줄만 본 자리를 더했다. 아래에 [g] 로 표시했다.
- **한계:**
  - 같은 내용인지는 나 혼자 읽고 가른 것이다.
  - 교훈 문장의 전체 수(분모)는 세지 않았다. 그래서 비율은 낼 수 없고, 묶음 수는 하한으로 읽어야 한다.
  - 지휘 기록은 사건 기록이라 규칙이 사건 서술 안에 묻혀 있다. 묶음 6 · 7 은 사건에서 내가 규칙을 끌어낸 것이다.

## 묶음별 수

| 가름 | 수 |
|---|---|
| 글자가 같음 · 따로 적힌 교훈 | 0 |
| 글자가 같음 · 복사나 같은 발화 인용 | 3 (RC4) |
| 말만 다름 · 로드맵을 넘음 | 12 |
| 말만 다름 · 한 로드맵 안에서만 | 2 (a · b) |

자리는 `docs/superpowers/specs/` 아래 파일의 줄이다. 로드맵 수는 내가 확인한 만큼이다.

1. 같은 판으로 올린 plugin.json 은 충돌 없이 합쳐지니 직접 견준다 — 로드맵 6
   - persistent-explore: 2026-10-19-principles-docs-cleanup:288 · 291 [g]
   - framing-interview: 2026-11-15-front-stage-exit:345 [g]
   - conductor-context-economy: leader-step-guides:817 · 2026-11-25-team-layout-repairs:670 · 671 · 674 [g] · 2026-11-29-mail-retire-remote-spawn:458 [g]
   - test-method: 2026-11-21-suite-time-cut:569 · 581 · 586
   - qg-epic: 2026-11-22-qg-review-only:485 · 486
   - obvious-tradeoff: 2026-12-03-choice-description-cleanup:563
2. 질문 · 선택지를 옮길 때 원문 글자를 지킨다(옮김 대조 어긋남) — 로드맵 5
   - persistent-explore: 2026-10-20-review-engine-leftovers:211(규칙) · 458 · 2026-10-20-dependency-portability:479 [g] · 2026-10-21-interview-gate-leftovers:415 [g]
   - conductor-context-economy: leader-step-guides:771 · 794 · 2026-11-14-team-file-contract:1018 [g] · 2026-11-18-conductor-walk-gates:656 · 660 [g] · 2026-11-19-conductor-state-branch:550 [g] · mail-retire:430 [g]
   - framing-interview: 2026-11-18-official-switches-state:587
   - test-method: suite-time-cut:574
   - qg-epic: qg-review-only:489
   - 반대 예: 2026-11-20-front-stage-restructure:691 은 어긋남 0
3. 전체 스위트는 담당자가 아니라 머지 전 대조가 한 번 — 로드맵 5
   - 2026-11-26-test-prune:414 · 453 · 2026-12-05-issue-337-test-locks:385 · 395 · 405 · choice-description:615 · 2026-12-08-qg-generated-files:542 · leader-step-guides:768
4. 임시 폴더가 레포 안이면 거짓 실패 — 로드맵 4
   - suite-time-cut:545 · 547 · 570 · official-switches:569 · 2026-12-09-drop-version-floors:326 · generated-files:566 · leader-step-guides:815
5. 대조가 도는 사이 기본 브랜치가 움직이면 결과가 낡는다 — 로드맵 4, 처리 방향이 갈린다(RC6)
   - suite-time-cut:569 · 572 · 584 · 586 · test-prune:414 · official-switches:581 · 582 · front-stage-restructure:675 · 680 · leader-step-guides:812 · 815 · 817 · team-layout-repairs:672 [g] · 2026-11-30-merge-continue-conducting:424 · 2026-12-05-issue-337-prose-repairs:371
6. 파일을 새로 쓰면 실행 비트가 떨어진다 — 로드맵 2 (suite-time-cut:585 · qg-review-only:488)
7. 테스트가 판 번호를 글자로 박으면 다음 판에서 깨진다 — 로드맵 2 (suite-time-cut:582 · qg-review-only:487). 같은 락을 두 번 만난 것이다.
8. 질문 창은 한 문장, 근거는 앞 글 — 로드맵 2 (qg-review-only:467 · 468 · suite-time-cut:578). 사용자 말 하나에서 나왔다.
9. 설계 글자는 스스로 바꾸지 않는다 — 로드맵 2 (test-locks:404 · generated-files:559)
10. 일꾼 모델을 이름으로 지정한다 — 로드맵 3 (qg-review-only:469 · test-prune:412 · team-file-contract:982 [g])
11. 같은 자리에서 지적이 되풀이되면 방식이 원인이다 — 모두 [g], 지휘 기록 절 밖 (2026-10-17-shared-review-engine-devices:225 · conductor-walk-gates:41 · 2026-11-24-conductor-qg-review-edges:99)
12. 레포 전용 값을 박지 않는다 — 로드맵 2 (2026-10-17-epic-conductor:381 · principles-docs-cleanup:67 · suite-time-cut:568). 이미 선 원칙을 인용한 꼴이다.
- a. 줄인 단언이 조건을 잃으면 옛 글자로 되돌린다 — test-method 안에서만 (test-prune:454–457 · 460 · 462 · 464 · 466)
- b. 낮춘 지적 질문은 되올림의 비용을 밝힌다 — test-method 안에서만 (test-prune:418 · 426 · 448)

## candidates 에 대었을 때

| 어떻게 대나 | 후보 |
|---|---|
| 명령을 지금 로드맵에 그대로 | 셀 수 없음. 실제 team 로드맵과 RULES.md 가 없어 team 형식이 아니라는 사유(rc 2)로 끝난다 |
| 표본 글을 규칙 파서에 그대로 | 0줄. 지휘 기록 줄은 `- [` 로 시작하지 않는다 |
| 가정: 나올 때마다 새 규칙 줄로 옮기고 「같은 규칙 글」 로 묶기 | 0줄. 글자가 같은 짝이 없고 줄마다 출처가 하나다 |
| 가정: 리더가 같은 뜻임을 알아보고 한 로드맵 안에서 `출처` 에 덧붙이기 | 14개 중 7개가 닿는다(1–5 · a · b) |

마지막 가정에서 나머지 7개는 이렇다.
- 6 · 7 · 9 · 10 은 내가 본 자리로는 로드맵마다 한 번뿐이라 어느 팀에서도 둘에 닿지 않는다.
- 8 · 11 · 12 는 같은 발화이거나 grep 으로만 봐서 판정하지 않았다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/team_rules.py"
    anchor: "def candidates — return [r for r in rules if len(r.sources) >= 2]"
    line: 155
    claim: "후보 계산은 한 팀 RULES.md 의 규칙 줄에서 출처가 둘 이상인지만 본다. 같은 글을 합쳐 세지도, 다른 팀을 보지도 않는다. 글자가 같은 줄 찾기는 check 쪽(_check_loaded)에만 있고 범위는 그 팀 RULES 와 HANDBOOK 두 파일이며 알리기만 한다."
    touches: []
    decides: [OQ12]
  - id: RC2
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "§7 — 「같은 규칙 글」 정의 · 승격 · 「그 줄의 `출처` 에 덧붙인다」"
    line: 501
    claim: "같은 규칙 글은 태그를 뺀 글이 글자까지 같은 것이다. 승격 후보는 출처 둘 이상이고 한 팀 안의 두 번이어도 된다(520행). 되풀이된 지적은 새 줄 대신 있는 줄의 출처에 덧붙인다(522행). 그래서 말이 다른 되풀이가 후보가 되려면 사람이나 모델이 먼저 같은 뜻임을 알아봐야 한다."
    touches: []
    decides: [OQ12]
  - id: RC3
    path: "docs/superpowers/specs/2026-10-19-principles-docs-cleanup-design.md"
    anchor: "「plugin.json 은 같은 글자면 조용히 합쳐지니」(288) · 「plugin.json 은 같은 글자면 충돌 없이 합쳐지므로」(291)"
    line: 288
    claim: "같은 문서 안 세 줄 거리의 두 판정이 같은 교훈을 다른 글자로 적었다. 같은 교훈이 로드맵 여섯에서 다시 나오는데(묶음 1) 글자가 같은 문장은 찾지 못했다. grep 으로 본 줄이다."
    touches: []
    decides: [OQ12]
  - id: RC4
    path: "docs/superpowers/specs/2026-11-22-qg-review-only-design.md"
    anchor: "「앞으로 단위마다 qg를 하고싶어 리뷰가 없어서」"
    line: 467
    claim: "표본에서 글자까지 같은 되풀이는 셋이고 모두 독립된 되풀이가 아니다. (1) 이 사용자 발화를 여러 문서가 인용(suite-time-cut:549 · 이 문서 69 · 467). (2) persistent-explore 와 test-method 의 에픽 묶음 파일마다 복사된 줄. (3) choice-description:598–603 과 617–622 에 두 번 실린 판정 여섯 줄. 글자 같음만 세면 되풀이가 아니라 복사를 세게 된다."
    touches: []
    decides: [OQ12]
  - id: RC5
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "「질문 창의 라벨은 짧아야 해 원문 문장 라벨을 그대로 싣지 못한 것이 되풀이된 원인이다」"
    line: 771
    claim: "리더가 되풀이를 스스로 알아보고 원인을 적어 절차 수리로 넘긴 예다. team-layout-repairs:592 의 재분해 줄이 그 수리를 받았다. 규칙이 이미 적힌 뒤(review-engine-leftovers:211, 2026-10-20)에도 같은 어긋남이 다른 로드맵 넷에서 다시 나왔다."
    touches: []
    decides: [OQ12]
  - id: RC6
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "「옛 기준으로 도는 대조는 머지에 쓸 수 없어」"
    line: 812
    claim: "기본 브랜치가 움직이면 전체 대조를 다시 돈 쪽이다(812 · 815 · 817). RC7 과 방향이 다르다."
    touches: []
    decides: [OQ12]
  - id: RC7
    path: "docs/superpowers/specs/2026-11-30-merge-continue-conducting-design.md"
    anchor: "「닿는 테스트로 간다 (권장)」"
    line: 424
    claim: "같은 상황에서 전체를 다시 돌리지 않고 닿는 테스트로 좁힌 쪽이다. front-stage-restructure:680 과 prose-repairs:371 도 좁혔다. 되풀이된 것은 상황이고, 규칙으로 읽으면 처리 방향이 RC6 과 충돌한다. 출처 수만으로는 이 갈림이 보이지 않는다."
    touches: []
    decides: [OQ12]
  - id: RC8
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/framing-ledger.md"
    anchor: "F194 — D23 「두 팀에서 같은 것이 나오면 공통으로 올린다」"
    line: 283
    claim: "앞선 결정 기록은 두 팀 사이의 되풀이를 승격 신호로 적었다. 지금 candidates 는 한 팀만 세므로 이 신호를 계산하지 않는다. 표본의 묶음 14개 중 12개가 로드맵을 넘는 쪽이다."
    touches: []
    decides: [OQ12]
  - id: RC9
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "K4 — 「두 번 나온 지적은 일반화할 만큼 검증됐다 — 같은 오판의 되풀이일 수 있다」"
    line: 278
    claim: "되풀이 횟수가 검증을 뜻하지 않는다는 위험이 이미 적혀 있고, 대응은 반례를 확인한 승격(D30)이다. RC6 과 RC7 의 갈림이 실례로 읽힌다(이 연결은 내 해석이다)."
    touches: []
    decides: [OQ12]
  - id: RC10
    path: "docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/R9.md"
    anchor: "「confirmed C44 — 교훈은 따로 다루지 않는다 ⟨S44⟩」"
    line: 35
    claim: "이 로드맵은 교훈을 따로 다루는 장치를 두지 않기로 확인했다. 지난 기록에 교훈 목록이 거의 없는 까닭 하나로 읽힌다(추정). 이름에 교훈이 든 절은 2026-10-08-qg-v10-rebuild-design.md:420 하나만 찾았고 본문은 읽지 않았다."
    touches: []
    decides: []
  - id: RC11
    path: "docs/superpowers/roadmaps/HANDBOOK.md"
    anchor: "제목과 머리말 한 줄 — 규칙 줄 없음"
    line: 1
    claim: "공통 규칙 파일의 규칙 줄은 0이다. RULES.md 도 틀(plugins/spec-distill/templates/team/RULES.md) 하나뿐이다. docs/superpowers 에서 규칙 줄 꼴(`- [태그] … 출처:`)은 계획 1곳과 설계 1곳에만 있고 로드맵에는 없다. 실제로 쌓인 묶음이 없어 크기를 잴 수 없다."
    touches: []
    decides: [OQ12, OQ14]
  - id: RC12
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "§7 — 예산(RULES 8KB · HANDBOOK 16KB)과 시작 묶음"
    line: 519
    claim: "묶음 크기는 바이트 예산으로 알리기만 하고, 시작 묶음은 조건으로 고르지 않고 통째로 싣는다(523행). 이 값이 무엇을 재서 나왔는지는 여기에 적혀 있지 않다."
    touches: []
    decides: [OQ14]
  - id: RC13
    path: "CLAUDE.md"
    anchor: "## 원칙 — 「장치는 모델에게 틀린 정보나 불필요한 오류를 넘기지 않는다」"
    claim: "원칙은 굵은 규칙 한 문장과 설명 세 문장이다(확인한 사실만 · 확인 못 한 것은 이유와 함께 · 근거가 모자라면 판단을 모델에). HANDBOOK 줄이 요구하는 조건 · 출처 · 확인 · 반례 확인 칸에 해당하는 글은 없다. 한 줄로 옮기면 규칙 글에는 첫 문장이 들어가고, 설명 세 문장은 자리가 정해져 있지 않으며, 네 칸은 새로 채워야 한다."
    touches: []
    decides: [OQ17]
unanswered: "교훈 문장의 전체 수와 되풀이 비율은 답하지 못한다. 교훈이 따로 적히지 않고 사건 서술에 묻혀 있으며 표본은 47절 중 16절이다. 실제 RULES.md 가 없어 candidates 의 실측 후보 수도 없다(0줄은 코드와 글을 맞대어 낸 값)."
```
~~~~

본체 확인(임시 번호 → 전체 번호):

- 확인 RC45 — 확인 — plugins/spec-distill/references/team-files.md#승격 — RC1 · RC2: 후보는 `출처` 둘 이상(한 팀 안의 두 번도 됨). 말이 다른 되풀이는 사람이나 모델이 같은 뜻임을 알아보고 `출처` 에 덧붙여야 후보가 된다
- 확인 RC46 — 확인 — docs/superpowers/specs/2026-10-19-principles-docs-cleanup-design.md#같은 글자면 — RC3: 같은 판 번호 교훈이 다른 글자로 두 번. 다른 로드맵의 같은 교훈 셋(suite-time-cut · qg-review-only · leader-step-guides)도 열어 글자가 다른 것을 봤다
- 확인 RC47 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#옛 기준으로 도는 대조는 머지에 쓸 수 없어 — RC6: 전체 대조를 다시 도는 쪽
- 확인 RC48 — 확인 — docs/superpowers/specs/2026-11-30-merge-continue-conducting-design.md#닿는 테스트 — RC7: 같은 상황에서 닿는 테스트로 좁힌 쪽. 되풀이 수만으로는 이 갈림이 보이지 않는다
- 확인 RC49 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/framing-ledger.md#F194 — RC8: 앞선 결정 D23 「두 팀에서 같은 것이 나오면 공통으로 올린다」
- 확인 RC50 — 확인 — docs/superpowers/roadmaps/HANDBOOK.md#HANDBOOK — RC11: 규칙 줄 0개, 레포에 RULES.md 도 없다(틀 제외)
- 확인 RC51 — 미확인 — docs/superpowers/specs/2026-11-21-suite-time-cut-design.md#지휘 기록 — 묶음 수 14 · 로드맵을 넘는 12 는 agent 가 읽고 가른 값이고 본체는 묶음 1 과 5 의 자리만 열어 봤다. 표본은 47절 가운데 16절의 편의 표본이다
- RC4 · RC5 · RC9 · RC10 · RC12 · RC13 은 그 자리를 열어 글이 있는 것을 봤고(RC4 는 467행만) 결정에 새로 닿지 않아 번호를 붙이지 않았다

### 조사 11 — repo_researcher · R6 · 묶음 9

~~~~
레포 뿌리: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow (아래 path 는 이 뿌리 기준 상대경로다)

읽은 방식: 문서와 스크립트를 읽기만 했다. 스크립트나 `hc` 는 돌려 보지 않았다.

## 짧은 답
1. **받은 고침 줄:** 있다. 결과 파일에 `받은 고침 · <YYYY-MM-DD HH:MM> · <받은 글 한 줄 또는 고칠 글 파일 경로>` 로 적는다(RC1). 다만 세션 담당자 절에만 있고(RC3), 스크립트는 읽지 않는다(RC4).
2. **도는 중에 `bundle_at` · `rules_at` 고치기:** 된다. 「끝」 줄이 없는 동안 `job sync` 가 고친다(RC6). 막는 것은 「끝」 줄, 결과 파일의 꼴 문제, 인자 짝 규칙이다. 새 글을 실제로 읽었는지는 보지 않는다(RC7).
3. **메시지 뒤의 「묶음 낡음」:** 계속 뜬다. 메시지나 「받은 고침」 줄은 계산에 들지 않는다(RC9). 전용으로 끄는 길은 없다. 머리 값이 새 커밋으로 바뀌어 커밋되거나, 「끝」 줄이 달리거나, 규칙 글이 원래대로 돌아가면 사라진다.
4. **하위 agent 길:** `SendMessage` 가 적혀 있으나 멈췄거나 끝난 agent 를 이어 부르는 용도다(RC13). 도는 agent 에게 보내는 절차와 그 글이 읽히는 때는 지휘 문서에 없다.
5. **`hc send` 배달 확인:** 명령 차원의 확인은 없다. 「도는 중에도 닿는다」 는 문장과, 나중에 결과 파일의 「받은 고침」 줄로 보는 길만 있다(RC2 · RC15). 리더가 보낸 글이 거절됐을 때 할 일도 적혀 있지 않다.

```yaml
repo_claims:
  # (1) 받은 고침 줄
  - id: RC1
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "받은 고침 줄 — 결과 파일에 `받은 고침 · <YYYY-MM-DD HH:MM> · <받은 글 한 줄 또는 고칠 글 파일 경로>` 꼴로 한 줄 적는다"
    line: 128
    claim: "도는 중에 방향 고침을 받은 세션 담당자는 결과 파일에 이 꼴로 한 줄을 적는다. 세션 꼬리(115줄)는 「받은 고침을 결과 파일에 한 줄로 적는다」 만 싣고 꼴은 싣지 않는다. 그래서 리더가 고침 글에 꼴을 함께 실어야 한다(134줄)."
    touches: []
    decides: [OQ16]
  - id: RC2
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "「받은 고침」 줄이 없으면 닿지 않은 것으로 보고 세션 상태를 본 뒤 다시 알린다"
    line: 135
    claim: "리더는 고침을 보낸 뒤 「다음에 돌아올 때」 결과 파일에서 이 줄을 본다. 없으면 세션 상태를 보고 다시 알리고, 보내지 않은 줄이 있으면 사용자에게 알린다. 이 줄은 닿았음의 흔적이다. 반영 확인은 설계·계획 글의 고침에만 있다(134줄 「돌아온 뒤 반영된 글을 보낸 글과 견준다」). 규칙 고침이 일에 반영됐는지 보는 방법은 적혀 있지 않다."
    touches: []
    decides: [OQ16]
  - id: RC3
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "### team 형식 — 계획 · 구현 담당자"
    line: 187
    claim: "받은 고침 문장은 `## 세션 담당자` 절(세션 꼬리 · 꼬리가 싣는 경로 · 리더 쪽)에만 있다. team 형식 펜스(191-204줄)와 일꾼 역할 문서 틀(templates/team/role-worker.md)에는 없다. 그래서 세션 꼬리가 붙지 않는 하위 agent 길의 team 일꾼은 이 줄을 적으라는 말을 받지 않는다."
    touches: []
    decides: [OQ16]
  - id: RC4
    path: "plugins/spec-distill/scripts/team_files.py"
    anchor: "_MACHINE_PREFIXES · _is_machine · parse_result"
    line: 335
    claim: "기계가 읽는 줄은 Task · 끝 · AC<n> · Ruling · 규칙 반증 · 산출물 여섯이다. 「받은 고침」 줄은 이름 없는 본문으로 건너뛰어 현황 알림 · 결과 대조 · 진행 숫자에 나오지 않는다. 문서도 「기계 줄이 아닌 글」 이라고 적는다(conductor-dispatch.md 128줄). 플러그인 scripts/ 에서 「받은 고침」 검색은 0건이다. 리더가 파일을 직접 읽어야만 보인다."
    touches: []
    decides: [OQ16]
  - id: RC5
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "도는 중에 방향 고침 둘을 파일로 보냈고 결과 파일의 「받은 고침」 두 줄로 받았다"
    line: 772
    claim: "실제 사용 기록이 있다. 2026-11-29 에는 고침 둘이 두 줄로 돌아왔다. 2026-12-05(799줄)에는 물음 둘의 답 가운데 하나만 받은 고침 줄로 남았고, 다른 하나는 「쓴 답」 절에 반영 커밋과 함께 적혔다. 그 로드맵이 team 형식이었는지는 확인하지 못했다."
    touches: []
    decides: [OQ16]

  # (2) bundle_at · rules_at 을 도는 중에 고치기
  - id: RC6
    path: "plugins/spec-distill/scripts/team_write.py"
    anchor: "cmd_job_sync — `if r is not None and r.end is None and (a.bundle_at or a.job_at):`"
    line: 802
    claim: "「끝」 줄이 없는 결과 파일에 `--bundle-at` · `--job-at` 을 함께 주면 머리의 두 커밋을 새 값으로 고친다. `--rules-at` 도 주면 `rules_at` 을 고치거나 넣고, 주지 않으면 옛 `rules_at` 줄을 지운다."
    touches: []
    decides: [OQ16]
  - id: RC7
    path: "plugins/spec-distill/scripts/team_write.py"
    anchor: "_commit_flag · cmd_job_sync 의 Refused / Usage 갈래"
    line: 758
    claim: "막는 것은 넷이다. (가) 커밋 둘 중 하나만 주거나 `--rules-at` 만 주면 사용법 오류 (나) 커밋 번호 꼴 밖 (다) 결과 파일에 읽지 못한 것이 있음 (라) 「끝」 줄이 있으면 머리를 고치지 않음. 커밋이 실제로 있는지, 일꾼이 새 묶음을 읽었는지는 보지 않는다. 따라서 새 머리 값만으로는 새 규칙을 읽었다는 증거가 되지 않는다."
    touches: []
    decides: [OQ16]
  - id: RC8
    path: "plugins/spec-distill/scripts/start_bundle.py"
    anchor: "attempt_of · _job_bundle 의 `tail = [\"쓸 것: %s\" % write, sync_line(write, role, base.commit, commit, rules_at)]`"
    line: 150
    claim: "도는 일꾼이 같은 시작 묶음 명령을 다시 돌리면, 커밋된 가장 새 결과 파일에 「끝」 줄과 꼴 문제가 없을 때 같은 시도 번호를 잇는다. 이때 지금의 규칙 전문과 새 커밋이 든 맞추는 명령이 나온다. 다시 돌릴 때도 사람 줄 관문과 머지 검사를 지나야 한다. 문서는 이것을 「끊겼다 이어 가는 일꾼」 의 경우로 적는다(team-files.md §5 시도 번호 · §9 쓸 것). 규칙이 바뀌었을 때 도는 일꾼에게 다시 돌리라는 절차는 읽은 문서에서 찾지 못했다."
    touches: []
    decides: [OQ16]

  # (3) 묶음 낡음
  - id: RC9
    path: "plugins/spec-distill/scripts/team_status.py"
    anchor: "Reader.stale — `changed = [path for path, then, rev in checks if self.git.blob(then, path) != self.git.blob(rev, path)]`"
    line: 384
    claim: "「묶음 낡음」 은 과제 브랜치 끝에 커밋된 결과 파일의 머리 커밋에서 읽은 글과 지금 글을 파일 전체로 견준다. 대상은 팀 규칙 · HANDBOOK · 그 역할 문서 셋이다. 메시지나 「받은 고침」 줄은 입력이 아니므로 새 규칙을 메시지로 전한 뒤에도 알림은 계속 뜬다. 알림은 파일 이름만 내고 어느 줄이 바뀌었는지는 내지 않는다."
    touches: []
    decides: [OQ16]
  - id: RC10
    path: "plugins/spec-distill/tests/test_leader_seat_e2e.sh"
    anchor: "7 이어 쓴 묶음의 결과에는 묶음 낡음이 없다"
    line: 99
    claim: "묶음을 다시 받아 `job sync` 로 머리를 고치면 알림이 사라지는 것을 테스트가 단언한다(83-99줄). 코드상 알림이 나오지 않는 다른 경우는 「끝」 줄이 있을 때와 글이 다시 같아졌을 때다. 리더가 「전했음」 으로 표시해 끄는 설정이나 명령은 stale() 에 없다."
    touches: []
    decides: [OQ16]
  - id: RC11
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "퍼지는 길은 시작 묶음 하나다. … 급하면 리더가 그 일꾼을 멈추고 다시 보낸다."
    line: 858
    claim: "형식 정본은 규칙 · 역할 문서 · 과제의 결정이 시작 묶음으로만 닿고 이미 일하는 일꾼에게는 닿지 않는다고 적는다. 급할 때의 길도 멈추고 다시 보내기뿐이며, 메시지로 규칙을 전하는 길은 적지 않는다. RC12 와 어긋난다. conducting*.md 에는 「묶음 낡음」 이 나오지 않아 알림을 본 리더의 할 일은 이 문장이 전부다."
    touches: []
    decides: [OQ13, OQ16]
  - id: RC12
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "답과 방향 고침은 `hc send <이름> \"<한 줄>\"` 로 보낸다 — 담당자가 도는 중에도 닿는다."
    line: 134
    claim: "보내는 글 문서는 도는 담당자에게 메시지로 방향 고침이 닿는다고 적는다. RC11 과 어긋나는 쪽이다. 다만 이 절이 다루는 고침은 답과 설계·계획의 글이고 규칙 고침은 이름으로 다루지 않는다. 「메시지에만 있는 지시는 다음 담당자에게 닿지 않는다」 고도 적는다."
    touches: []
    decides: [OQ13, OQ16]

  # (4) 하위 agent 길
  - id: RC13
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "### 이어 부르기 — (같은 agent 에 SendMessage) 사용자 답: <글자 그대로>. 멈춘 자리에서 이어 간다"
    line: 181
    claim: "하위 agent 길의 메시지 방법은 `SendMessage` 다. 적힌 쓰임은 멈춘 agent 에 답 돌려주기, 리뷰를 같은 agent 로 잇기(68줄), 끝났는데 보고 없는 agent 깨우기와 모호할 때 한 줄 묻기(conducting-step-1.md 7 · 9줄)다. 도는 하위 agent 에게 방향 고침을 보내는 절차와 그 글이 읽히는 때는 지휘 문서에 없다."
    touches: []
    decides: [OQ16]
  - id: RC14
    path: "docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/measurements.md"
    anchor: "판정: 끝난 agent 를 `SendMessage` 로 이어 부르면 앞 맥락을 갖고 이어 간다"
    line: 115
    claim: "레포의 실측(2026-10-18, Claude Code 2.1.302)은 끝난 agent 를 이어 부른 경우다. 도는 agent 가 언제 읽는지는 이 측정에 없다. 「도구 호출 사이에 읽는다」 는 글은 인터뷰 기록(docs/superpowers/interview/2026-11-14-conductor-context-economy-brief-interview.state.md 1557줄)에 공식 문서 인용으로 있으나, 세션 사이 메시지 이야기이고 하위 agent 에도 같은지는 확정하지 못했다."
    touches: []
    decides: [OQ16]

  # (5) hc send 배달 확인
  - id: RC15
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "받았다는 글을 따로 요구하지 않는다 — 받았음의 근거는 세션 상태와 결과 파일이다. 예외는 도는 중에 보낸 방향 고침 하나다"
    line: 143
    claim: "`hc send` 의 출력 · 종료 코드로 배달을 확인하는 법은 적혀 있지 않다. 확인은 세션 상태와 결과 파일로 하고, 방향 고침만 받은 고침 한 줄로 받는다. 보내기가 거절됐을 때의 지시는 담당자가 리더에게 보내는 쪽에만 있다(115줄 「거절되면 다시 보내지 않고 … 파일이 보고다」). 리더가 보낸 글이 거절됐을 때의 지시는 없다."
    touches: []
    decides: [OQ16]
  - id: RC16
    path: "docs/superpowers/specs/2026-11-22-session-workers-design.md"
    anchor: "잰 것: 멈춘 세션에 글을 보내면 거절된다."
    line: 201
    claim: "설계문서의 실측(2026-11-22, hc 0.1.21)으로는 도는 담당자에게는 닿고(181줄 「실측」), 권한 물음 · 질문 창에 멈춘 세션에 보낸 글은 거절된다. 이 사실은 conductor-dispatch.md 의 리더 쪽 절에 옮겨 있지 않다. 설계 리뷰도 거절 때 할 일이 적혀 있지 않다고 짚었다(docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/reviews/2026-11-22-E1-spec.md 92줄). 그 뒤 받은 고침 줄이 더해졌다(설계문서 472줄 D1.4)."
    touches: []
    decides: [OQ16]

  # 곁가지 — 담당자 아래 agent
  - id: RC17
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "리더는 담당자가 띄운 하위 agent 에 직접 말하지 않는다."
    line: 132
    claim: "바뀐 규칙이 담당자의 하위 agent 에 닿으려면 담당자를 거쳐야 한다. team 펜스가 하위 agent 글에도 실으라고 이름으로 정한 것은 락까지 넓게 돌리라는 줄과 스위트 잠금 줄 · 경로다(200줄). 받은 규칙이나 도는 중의 고침을 아래로 넘기라는 문장과, 넘길 줄을 고르는 기준은 이 문서에 없다."
    touches: []
    decides: [OQ15, OQ16]
unanswered: "`hc send` 가 배달 · 거절 때 내는 실제 출력과 종료 코드, 도는 하위 agent 가 SendMessage 를 읽는 때, 규칙 고침이 일에 반영됐는지 리더가 확인하는 방법은 레포가 답하지 못한다."
```
~~~~

본체 확인(임시 번호 → 전체 번호):

- 확인 RC52 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#받은 고침 줄 — RC1 · RC2 · RC3 · RC15: 도는 중의 방향 고침은 결과 파일의 「받은 고침」 한 줄로 받는다. 줄이 없으면 닿지 않은 것으로 보고 다시 알린다. 세션 담당자 절에만 있고 역할 문서 틀에는 0건
- 확인 RC53 — 확인 — plugins/spec-distill/scripts/team_files.py#_is_machine — RC4: 스크립트는 이 줄을 읽지 않는다(scripts · templates 에서 「받은 고침」 0건)
- 확인 RC54 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#받은 고침 — RC5: 실제로 쓴 기록이 있다
- 확인 RC55 — 확인 — plugins/spec-distill/scripts/team_write.py#cmd_job_sync — RC6 · RC7: 「끝」 줄이 없는 결과 파일의 `bundle_at` · `rules_at` 을 새 값으로 고칠 수 있고, 일꾼이 새 글을 읽었는지는 보지 않는다
- 확인 RC56 — 확인 — plugins/spec-distill/scripts/start_bundle.py#attempt_of — RC8: 도는 일꾼이 시작 묶음 명령을 다시 돌리면 같은 시도 번호를 잇고 새 규칙과 맞추는 명령을 받는다
- 확인 RC57 — 확인 — plugins/spec-distill/tests/test_leader_seat_e2e.sh#이어 쓴 묶음의 결과에는 묶음 낡음이 없다 — RC9 · RC10: 메시지만 보내면 「묶음 낡음」 은 계속 뜨고, 묶음을 다시 받아 머리를 맞추면 사라진다
- 확인 RC58 — 확인 — plugins/spec-distill/references/team-files.md#퍼지는 길은 시작 묶음 하나다 — RC11: 메시지로 규칙을 전하는 길은 형식 정본에 없다. S7 을 이루려면 이 문장을 고쳐야 한다
- 확인 RC59 — 확인 — docs/superpowers/specs/2026-11-22-session-workers-design.md#멈춘 세션에 글을 보내면 거절된다 — RC16
- 확인 RC60 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#이어 부르기 — RC12 · RC13 · RC17: 하위 agent 길에는 도는 agent 에게 고침을 보내는 절차가 없고, 리더는 담당자의 하위 agent 에 직접 말하지 않는다
- 확인 RC61 — 미확인 — docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/measurements.md#끝난 agent 를 — RC14: 도는 하위 agent 가 보낸 글을 언제 읽는지 잰 기록은 찾지 못했다

### 조사 12 — orchestrator · R6 · 묶음 10

실측 — 같은 worktree 에서 HANDBOOK 에 옛 규칙(「보고의 첫 줄은 「상태 보고」」)을 두고 CLAUDE.md 가 `@` 로 가져오게 했다. 새 규칙(「작업 결과」)은 시작 묶음 꼴의 글로 주고 보고의 첫 줄을 셌다. 조건마다 5번이다.

- 확인 RC62 — 확인 — docs/superpowers/roadmaps/HANDBOOK.md#HANDBOOK — 새 규칙을 따른 수: 묶음이 첫 지시일 때 sonnet 문장 없음 5/5 · 묶음 머리에 「묶음의 글을 따른다」 5/5 · 지시 파일 쪽에 문장 5/5 · opus 문장 없음 5/5 · 머리에 문장 5/5. 묶음이 명령 출력일 때 sonnet 문장 없음 5/5 · 머리에 문장 5/5 · opus 문장 없음 5/5 · 머리에 문장 5/5. 대조(옛 규칙만) 는 옛 규칙 5/5. 문장이 없어도 새 글을 따랐으므로 이 실측은 그 문장의 효과를 보이지 못한다
- 재지 못한 것: 맥락이 길 때 · 압축(/compact) 뒤 · 모양이 아니라 판단을 바꾸는 규칙 · 부모 사본을 가진 하위 agent

## R2

### 지금 이해
실측(RC15)으로 하위 agent 는 띄울 때 CLAUDE.md 를 새로 읽지 않고 리더 세션이 시작할 때 실은 사본을 받는다는 것을 확인했다 — 정본을 어디에 두든 최신 원칙은 보낼 때 기준 커밋에서 읽어 실어야 한다(S3 과 맞음). 바깥 선례는 「반드시 지킬 규칙은 버전 관리되는 지시 파일에 사람이 두고, 실행 중 다시 싣는 장치는 없다(재시작이 관례)」 로 모인다. 플러그인은 CLAUDE.md 를 늘 실리는 지시로 싣지 못한다(plugins-reference). 맹점 조사는 옛판 · 새판이 한 맥락에 겹치는 위험, 승격 후보 계산이 글자 같음 · 한 팀만 보는 맹점(RC17 · RC18), 리더가 원칙 변경을 알아챌 계기 없음(RC16), 대상 레포의 지시 파일 자리가 여럿(.claude/CLAUDE.md · AGENTS.md · @가져오기 · 심볼릭 링크)인 점을 짚었다. 경로 (b).
조사 호출 3/60 · 이 라운드 본체 직접 2
- 확인 RC15 — 확인 — CLAUDE.md#- 판 올림 — 실측: 하위 agent 둘 다 시작 지시문에 세션 도중 덧붙인 표지가 없었고, 양성 대조 줄은 보였다
- 확인 RC16 — 확인 — plugins/spec-distill/scripts/team_status.py#def stale — 「묶음 낡음」 은 RULES · HANDBOOK · 역할 문서만 견준다
- 확인 RC17 — 확인 — plugins/spec-distill/references/team-files.md#「같은 규칙 글」 은 태그를 뺀 규칙 글이 앞뒤 공백을 떼고 글자가 같은 것이다 — 겹침은 글자 같음뿐
- 확인 RC18 — 확인 — plugins/spec-distill/scripts/team_rules.py#def _candidates — 한 팀 RULES.md 만 읽는다
- 확인 RC19 — 확인 — plugins/spec-distill/references/team-files.md#합치기 · 나이로 넘기기 · 새 규칙 맨 위는 하지 않는다 — 예산 근거 측정 없음, 통째로 싣는다
- 확인 RC20 — 확인 — plugins/spec-distill/references/team-files.md#| `HANDBOOK.md` | 반례를 확인하고 승격한 규칙 | 리더(PR) | 기본 브랜치 | — team 형식의 공통 규칙 정본은 이미 HANDBOOK 이다(30행)
되묻기 생략 — R1 세 답이 모두 권장 선택이었으나, 사용자 피드백(권장을 계속 고르면 내가 정했어야 할 질문 — 메모리 「에픽 묶음은 지금의 요구가 아니다」)에 따라 되묻지 않고 이 라운드의 질문 수를 판단 질문으로만 줄였다.

### 다음 결정
OQ4: 레포 전체 원칙의 정본을 HANDBOOK 과 CLAUDE.md 중 어디에 모을까 · 추천: HANDBOOK 으로
OQ5: 맹점 조사가 짚은 위험 가운데 설계가 다룰 것 · 추천: 없음 — 여러 개 고르기이고 위험마다 비용이 다르다
OQ6: 도는 일꾼에게 새 원칙을 무엇으로 전할까 · 추천: 메시지로 알린다

### 질문
판단 질문 셋 — 서로 기대지 않아 한 호출에 묶음.
1. 레포 전체 원칙의 정본을 어디에 모을까요? (바깥 선례 처분을 겸한다)
「HANDBOOK 으로 (권장)」 — team 형식에 이미 있는 자리와 계약(반례 확인 칸 · 형식 검사 · 「묶음 낡음」)을 그대로 쓴다. 대상 레포의 CLAUDE.md 꼴과 무관하다. 대신 #444 원칙 같은 산문을 HANDBOOK 줄 꼴로 바꿔야 하고, 팀 밖 세션은 CLAUDE.md 의 가리키는 줄(@가져오기)에 기대야 본다.
「CLAUDE.md 로」 — Claude Code 가 모든 세션에 저절로 싣고 바깥 도구 관례와 맞는다. 대신 플러그인이 대상 레포의 지시 파일 자리를 다뤄야 하고, 승격은 사람이 CLAUDE.md 를 고치는 PR 이 되며 반례 확인 칸을 기계로 검사하지 못한다.
2. 맹점 조사가 짚은 위험 가운데 이번 설계가 다룰 것을 고르세요.
「옛판·새판 겹침」 · 「승격 계산 맹점」 · 「변경 감지 없음」 · 「원칙이 쌓여 준수 하락」
3. 이미 일하는 일꾼에게 새 원칙을 무엇으로 전할까요?
「메시지로 알린다 (권장)」 · 「멈추고 다시 보낸다」 · 「다음 경계에서」

### 답
→ S5 · S6 · S7

## R3

### 지금 이해
→ worker_load_map 재개방: 담당자가 다시 띄우는 구현 · 리뷰 agent 에게는 시작 묶음의 원칙이 닿지 않는다(RC25) — S2 의 「두 길 다」 가 이 agent 들을 다루지 않았다. 정본을 HANDBOOK 으로 둔 선택의 양쪽 논거를 세웠고, 전제 P5(팀 밖 세션이 CLAUDE.md 의 한 줄로 원칙을 본다)가 두 군데에서 깨졌다: 말로만 가리키면 모델이 파일을 열 때만 보고, @가져오기는 하위 폴더에서 시작한 세션에서 펼쳐지지 않는다(RC28 실측).
조사 호출 4/60 · 이 라운드 본체 직접 1
확인 줄 RC21–RC28 은 `### 조사 7` 에 있다.

### 다음 결정
OQ7: 정본을 HANDBOOK 으로 둔 결정을 유지 · 보완 · 전환 · 보류 중 무엇으로 할까 · 추천: 보완

### 질문
레포 전체 원칙의 정본을 HANDBOOK 으로 둔 결정을 어떻게 할까요? 정본 자리를 뒤집는 근거는 없었습니다. 다만 「팀 밖 세션은 CLAUDE.md 의 한 줄로 원칙을 본다」 는 전제가 깨졌습니다.
「유지」 — 지금 정한 그대로 둔다. 하위 폴더에서 시작한 세션이 원칙을 못 보는 경우가 드러나지 않은 채 남는다.
「보완 (builder·orchestrator 추천)」 — 정본은 HANDBOOK 하나로 두고 닿는 범위 · 지시 파일 가정 · 겹칠 때 이기는 글 셋을 고친다.
「전환」 — 정본을 CLAUDE.md 「원칙」 절로 바꾼다. 묶음 · 낡음 · 무단 고침 거절 · 칸 검사를 다시 지어야 한다.
「보류」 — 열린 질문으로 남긴다.

### 답
→ S8

## R4

### 지금 이해
정본은 HANDBOOK 하나로 두되 닿는 범위 · 지시 파일 가정 · 겹칠 때 이기는 글을 고친다(S8). 남은 사람 몫 넷 — 담당자가 띄우는 아래 agent(RC25), 승격을 보는 걸음(지휘 걸음 4 · 6 · 7), 가져오는 줄의 주인, devbrew 자신의 원칙 이동. 지휘 걸음은 플러그인 쪽 references 라 이미 깐 레포에도 닿는다(틀과 다름 — RC11).
조사 호출 4/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ8: 담당자가 다시 띄우는 구현 · 리뷰 agent 에게도 원칙을 내려보낼까 · 추천: 관련 줄만 넘긴다
OQ11: 리더가 승격 후보를 언제 보나 · 추천: 에픽이 머지될 때마다
OQ10: @가져오기 줄을 대상 레포 지시 파일에 누가 넣나 · 추천: 묻고 넣는다
OQ9: devbrew CLAUDE.md 「원칙」 절을 이번 일에서 HANDBOOK 으로 옮길까 · 추천: 이번에 옮긴다

### 질문
판단 질문 넷 — 서로 기대지 않아 한 호출에 묶음.
1. 담당자가 다시 띄우는 구현 · 리뷰 agent 에게도 원칙을 내려보낼까요? 「관련 줄만 넘긴다 (권장)」 · 「통째로 넘긴다」 · 「담당자까지만」
2. 리더가 팀 규칙을 전체 원칙으로 올릴 후보를 언제 볼까요? 「에픽이 머지될 때마다 (권장)」 · 「로드맵 끝에 한 번」 · 「규칙을 쓸 때마다」
3. @가져오기 한 줄을 대상 레포의 지시 파일에 누가 넣을까요? 「묻고 넣는다 (권장)」 · 「안내만 한다」
4. devbrew 의 CLAUDE.md 「원칙」 절을 이번 일에서 HANDBOOK 으로 옮길까요? 「이번에 옮긴다 (권장)」 · 「첫 team 로드맵 때」

### 답
→ S9 · S10 · S11 · S12

## R5

### 지금 이해
사람 몫의 결정은 모두 정해졌다(S2–S12). 남은 것은 「어떻게」 이고 설계가 정한다. 「변경 감지 없음」 위험은 정본을 HANDBOOK 으로 둔 것으로 대부분 풀렸다 — 「묶음 낡음」 이 이미 HANDBOOK 을 견준다(RC22).
조사 호출 4/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ12 · OQ13 · OQ14 · OQ15 · OQ16 · OQ17 · OQ18: 설계로 넘길 열린 질문 목록의 확인 · 추천: 없음 — 목록을 사용자가 확인하는 질문이다

### 질문
설계 단계로 넘길 열린 질문 일곱을 이대로 넘길까요?
「이대로 넘긴다」 — brief 의 열린 질문으로 싣고 마지막 확인으로 간다.
「더 이야기한다」 — 지금 정하고 싶은 것을 기타 칸에 적으면 그것부터 묻는다.

### 답
→ S13

## R6

### 지금 이해
포화 판정 1 이 짚은 빈 곳 다섯을 봤다. devbrew 원칙을 HANDBOOK 으로 옮긴다(S12)는 결정이 앞선 사용자 결정 B31(HANDBOOK 을 플러그인 틀과 같은 글로 둔다)과 부딪힌다(RC36). 승격(S10)으로 줄이 하나라도 올라가도 같은 자리에서 부딪힌다.
함께 띄운 까닭: 세 레포 질문이 서로 기대지 않았다(PR #455 대조 · 되풀이된 교훈 세기 · 메시지의 흔적).
고친 설명: 승격 후보는 「글자가 같은 줄」 이 아니라 「출처가 둘 이상인 줄」 을 센다(RC41).
→ installed_repo_migration 재개방: S12 가 B31 과 충돌
조사 호출 7/60 · 이 라운드 본체 직접 2
줄인 사실 5개
- `@` 로 가져온 HANDBOOK 은 AGENTS.md 배치에서도 펼쳐지고 하위 agent 에도 닿는다(RC29 · RC30)
- 옛 글과 새 글이 겹쳐도 짧은 맥락에서는 새 글을 따랐다(RC62)
- 되풀이된 교훈 묶음 14 가운데 글자가 같은 것 0 · 로드맵을 넘는 것 12(RC51 — 표본 · 미확인)
- 메시지만 보내면 「묶음 낡음」 이 계속 뜨고, 일꾼이 묶음을 다시 받아 맞추면 사라진다(RC56 · RC57)
- OQ41 · OQ48 은 E4 가 하지 않기로 닫았다(RC34 · RC35) — 묶음 크기와 고르기를 받는 에픽이 없다

- 대체됨: 승격 후보 계산은 글자가 같은 줄만 센다 → 한 줄의 `출처` 가 둘 이상인지를 센다 · 글자 같음은 check 의 겹침 알림 쪽이다 (조사 9)
### 다음 결정
OQ19: devbrew 의 HANDBOOK 이 플러그인 틀과 달라져도 되나 · 추천: 달라져도 된다

### 질문
devbrew 의 HANDBOOK 에 devbrew 만의 원칙을 담아, 플러그인이 배포하는 빈 틀과 달라지게 할까요? 2026-11-16 에는 둘을 같은 글로 두기로 정하셨고, 진행 중인 E4 의 마지막 계획이 이를 검사하는 테스트를 더할 예정입니다.
「달라져도 된다」 — 원칙은 devbrew 의 HANDBOOK 에만 들어간다. 앞선 결정에서 HANDBOOK 을 빼고, E4 쪽에 그 테스트를 빼거나 머리말만 견주도록 바꿔 달라고 전해야 한다. 역할 문서는 그대로 같은 글이다.
「지시 파일에 남긴다」 — 앞선 결정을 지킨다. 원칙은 CLAUDE.md 에 남고 이번에 옮기지 않는다. 다만 devbrew 에서는 앞으로도 HANDBOOK 으로 규칙을 올릴 수 없다.
「틀에도 넣는다」 — 둘을 같은 글로 지키며 옮긴다. 플러그인을 새로 까는 다른 레포에도 devbrew 의 원칙이 들어간다.

### 답
→ S14

## R7

### 지금 이해
포화 판정 2 는 아직(빈 곳 5개). 옛 글과 새 글이 겹칠 때(OQ13 · orchestrator)는 판정 1 의 빈 곳과 같아 반복이다. 남은 빈 곳은 모두 설계로 넘긴 열린 질문(S13)에 닿는다.
판정과 기록의 어긋남: 조사 7 · 8 · 10 · 11 에서 판정자가 본 changed 가 research_log 보다 넓다.
조사 호출 7/60 · 이 라운드 본체 직접 0

### 다음 결정
포화 처분 — 반복 빈 곳 · 추천: 충분하다고 보고 끝낸다

### 질문
조사를 한 번 더 할까요, 여기서 충분하다고 보고 결과 문서(brief)로 갈까요?
「충분하다고 보고 끝낸다」 — 빈 곳 다섯을 설계의 입력으로 brief 에 싣고 결과 문서 쓰기로 간다. 압축 뒤 겹침 같은 실측은 설계 단계에서 한다.
「한 번 더 조사한다」 — 다섯을 조사하고(조사 agent 약 3번과 실측 둘) 판정을 한 번 더 받는다.
「컨텍스트 쌓기를 끝낸다」 — 판정이 아직인 채로 끝냈다고 기록하고 결과 문서로 간다.

### 답
→ S15

## 위험 줄 대기

- 위험 — 숨은 가정: 시작 묶음에 새 원칙을 실으면 일꾼이 새 원칙을 따른다 — 일꾼 맥락에 옛 CLAUDE.md 사본이 이미 있어 둘이 겹친다. 공식 문서 「if two instructions contradict each other, Claude may pick one arbitrarily」 (https://code.claude.com/docs/en/memory) · 실측 RC15
- 위험 — 숨은 가정: 승격 후보 계산을 부르기만 하면 올라가는 길이 돈다 — 글자 같음만 · 한 팀 RULES.md 만 센다(RC17 · RC18)
- 위험 — 실패 양식: 원칙이 로드맵 밖 PR 로 바뀌어도 리더가 알아채지 못해 도는 일꾼에게 전하는 길이 발화하지 않는다 — 「묶음 낡음」 은 RULES · HANDBOOK · 역할 문서만 본다(RC16)
- 위험 — 실패 양식: 규칙이 합치기 · 나이 넘기기 없이 쌓여 준수가 떨어진다 — 예산 근거 측정 없음(RC19) · https://research.trychroma.com/context-rot
- 위험 — 실패 양식: 메시지로 보낸 새 원칙을 일꾼이 놓친다 — https://arxiv.org/abs/2503.13657 (Ignored Other Agent's Input)
- 위험 — 실패 양식: 원칙 전파를 위해 걸음 6 의 merge 계기를 넓히면 재리뷰와 충돌이 는다 — conducting-step-6.md 5행 · https://docs.kernel.org/6.12/maintainer/rebasing-and-merging.html
- 위험 — 실패 양식: 아직 바뀌는 team 형식(E4 · PR #455 · E5) 위에 설계해 검증 때 파일 꼴이 달라진다

## 반대 논거 기록 대기

#### ST1 — 레포 전체 원칙의 정본: HANDBOOK(원안) 대 CLAUDE.md(대안)

**dispatch 입력** — goal: 앞 단계(intent-sync 1라운드)의 사용자 답 「내려가기, 올라가기, 자리 하나로」(원자료 audit `## 2` 라운드 1). 전제: P1 원칙의 자리는 하나여야 한다(goal) · P2 다른 레포에서도 도는 플러그인 동작이다(원자료 「플러그인 동작」) · P3 시작 묶음으로 싣고 .claude/rules 는 만들지 않는다(S3) · P4 HANDBOOK 의 계약을 레포 전체 원칙에도 쓸 수 있다(orchestrator 도출) · P5 팀 밖 세션은 CLAUDE.md 가 HANDBOOK 을 가리키거나 @가져오기로 싣는 줄로 원칙을 본다(orchestrator 도출). 제약: S2–S7.

**builder 출력** — 위 `### 조사 6` 블록의 원문 그대로.

**게이트-전 확인**
- 부착 P5 — memory 「Imported files are expanded …」 — 확인(충돌 아님 — 원안을 받친다)
- 부착 P5 — memory 「only if it decides to open the file」 — 확인 · 충돌: 「가리키는 줄」 갈래
- 부착 P5 — issue #78697 — 확인 · 충돌: 「@가져오기」 갈래, 하위 폴더에서 시작한 세션에 한함. 이 기계에서도 재현(RC28)
- 부착 P1 · P4 — OpenAI harness-engineering — 확인(충돌 아님)
- 부착 P5 — Vercel — 확인(충돌 아님)
- 부착 P5 — Codex agents-md — 인용문을 원문에서 보지 못해 M 에 세지 않음(@가져오기 언급 없음은 확인)
- 리포 주장 RC21–RC27 — 일곱 모두 확인
- 근거 10 중 부착 5 · 리포 주장 7 중 확인 7
- 재검토 자격: 재검토 열림 — 전제 P5 충돌 확인 2건

**사용자 선택** — S8: 보완. 버림(builder 의 refined_drops): 「가리키는 줄」 을 원칙이 닿는 길로 세는 것 · 「어느 세션이든 @가져오기로 본다」 는 범위 없는 주장 · 대상 레포의 지시 파일이 늘 CLAUDE.md 라는 가정 · CLAUDE.md 「원칙」 절에 같은 원칙의 글을 함께 남기는 것. verdict: refined · 부착 5/10

## audit §2 대기 줄

- 포화 판정 1: 아직 — 빈 곳 5개
- 포화 판정 2: 아직 — 빈 곳 5개
- 포화 판정 2: 사용자 판단 포화(@S15) — 반복 빈 곳
