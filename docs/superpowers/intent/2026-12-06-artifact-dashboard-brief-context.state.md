---
type: context-state
seed: docs/superpowers/intent/2026-12-05-artifact-dashboard-intent.md
session_id: fbcaa0df-4438-48f9-bf44-f991f61fb42a
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "S1 「작업이 너무 병렬로 돌고 여러 곳에 흩어져 있어 현황을 따라가기 어렵다.」 · S1 「목표: 대시보드 하나에서 스펙 · 계획 · 태스크 · 진행 상황을 보고, 내가 현황을 따라갈 수 있어야 한다.」", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "S21 「전부 싣고 설계에서 고른다」 — 가져올 부분 서른둘과 본체 표시(권하는 것 열일곱 · 견줄 것 열다섯)를 싣는다 · S8 「1, 가서 더 찾는다」 · S7 「레퍼런스로만 본다」 — 찾은 레퍼런스(herdr 갤러리 · Claude Code mod · Paseo · Orca)를 결과물에 싣고 무엇 위에 지을지는 설계에서 고르며 그때 더 찾는다", reopened: 1, reopen_log: ["R5 — S18 「더 가져올 부분들 보도록 해 리스팅하고」: 레퍼런스에서 칸반 밖으로 가져올 것의 목록"]}
    skepticism:     {status: closed, evidence: "S6 — ST1 판정 보완(refined) · 전제 충돌 0건 · 사용자가 버림 하나(Claude Code mod 를 쓰지 않는다)를 뒤집어 열어 둠(OQ7)", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "S9 「전부 싣는다」 — 위험 줄 열넷을 결과물에 싣는다", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "S24 「열린 질문마다 근거로 싣는다」 — 빈 곳 조사의 사실을 열린 질문 여섯의 근거로 싣는다 · S23 「이대로 닫는다」 — 설계로 넘길 열린 질문 여섯(OQ5 · OQ7 · OQ13 · OQ17 · OQ18 · OQ22)", reopened: 1, reopen_log: ["R7 — 포화 판정 1 의 빈 곳 조사가 열린 결정 여섯의 근거를 바꿨다"]}
  derived:
    - {name: internal_research, rationale: "조사가 repo_claims 를 냈다 — 레포 주장의 처분 S 로 닫는다", status: closed, evidence: "S24 「열린 질문마다 근거로 싣는다」 · S25 「바로잡아 싣는다」 — 레포 주장 RC39–RC71 을 근거로 싣고 seed 의 전제 하나를 바로잡는다 · S4 「싣는다」 — 레포 주장 RC1–RC18 을 결과물의 근거로 싣는다", reopened: 1, reopen_log: ["R7 — 새 레포 주장 RC39–RC71"]}
    - {name: herdr_required_migration, rationale: "herdr 필수 전환 — 걷어 낼 범위 · herdr 없이 쓰던 소비자가 넘어가는 길 · hc 판 계약(조사 1 의 첫째 · 여섯째 제안을 합침)", status: closed, evidence: "S10 「리뷰어도 세션으로 옮긴다」 · S11 「코어 필수, 앱은 화면과 함께」 · S12 「진입에서 멈추고 설치 안내」", reopened: 0, reopen_log: []}
    - {name: unit_model_and_state_source, rationale: "칸반이 읽을 단위(서버 · 레포 · 로드맵 · 에픽 · 태스크)와 상태가 사는 자리 — 레포 하나 · origin 하나 전제", status: closed, evidence: "S13 — 「3」(설계에서 정한다) · 「가능하면 표준에 맞게」 · 「깊게 나랑 잡아가자」. 단위는 열린 질문(OQ13)으로 싣는다", reopened: 0, reopen_log: []}
    - {name: diagram_requirement_placement, rationale: "도표 요구를 어느 프로필 · 템플릿 · 검사에 둘지 — 지금 요구하는 자리가 없다", status: closed, evidence: "S14 「리뷰 프로필과 로드맵 템플릿」", reopened: 0, reopen_log: []}
    - {name: review_background_delivery, rationale: "리뷰 넷의 배경을 패널에 보이는 길 — 질문 창 규칙 · 전문 파일 · 질문 자리 목록과의 정합", status: closed, evidence: "S19 — 「3」(설계에서 함께 정한다) · 전문이 아니라 핵심 · 꼴의 예 「정할 것, 추천, 근거, 위험」. 자리는 열린 질문(OQ17)으로 싣는다", reopened: 0, reopen_log: []}
    - {name: mod_ownership_distribution_safety, rationale: "devbrew 플러그인이 herdr mod 를 싣고 갱신하는 길 — 설치본 밖 홈 폴더에 쓰고 권한 제한 없이 도는 코드", status: closed, evidence: "S6 — 보완: mod 정본을 플러그인 안에 두고 깔고 갱신하는 걸음을 둔다 · S8 — 남의 것은 레퍼런스로 싣고 설계에서 고른다", reopened: 0, reopen_log: []}
    - {name: standards_alignment, rationale: "S13 「가능하면 표준에 맞게」 — 단위 · 상태 · 화면 · 규격에서 따를 표준이 무엇인지", status: closed, evidence: "S17 「있는 표준은 다 따른다」 · S22 「두 층으로 싣는다」 — 일의 단계는 작업 도구의 공통 분류, 에이전트 상태는 OSC 7501", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 1, repo_researcher: 4, open_researcher: 9}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage_mapper, round: 1, batch: 1, changed: [], opened: [OQ2], summary: "derived 차원 여섯 제안 · 레포 주장 여섯 — herdr 는 권장 의존이고 대체 길은 문서 · skill 설명 · 시험에 걸쳐 있다"}
    - {n: 2, device: repo_researcher, round: 1, batch: 1, changed: [], opened: [OQ2, OQ3], summary: "레포 주장 열일곱 — herdr 유무 갈림은 지휘의 담당자 길 한 계열 · 상태 자리 넷 · 전문 파일 장치 · 도표 요구 없음"}
    - {n: 3, device: open_researcher, round: 1, batch: 1, changed: [], opened: [OQ1], summary: "herdr 설치본 · 웹 — HTML 불가 · 마크다운과 이미지 가능 · 상태 자료 · 원격 머신 · 권한 제한 없음 · 공개 갤러리에 칸반과 보드 mod"}
    - {n: 4, device: orchestrator, round: 1, batch: 2, changed: [], opened: [], summary: "본체 직접 — 설치본 AGENTS.md 와 hc 조회 명령 · 공개 갤러리 앞부분 · 다른 서버 자리 문장"}
    - {n: 5, device: open_researcher, round: 2, batch: 3, changed: [OQ5], opened: [], summary: "공개 갤러리의 보드 후보 — 카드는 에이전트 상태이거나 다른 도구의 작업이고 devbrew 단위를 보이는 것은 없다 · 가까운 꼴은 CLI 의 JSON 을 읽어 카드로 그리는 것"}
    - {n: 6, device: open_researcher, round: 2, batch: 3, changed: [OQ5], opened: [], summary: "문서 · 도표 보기 — 마크다운 보기 mod 여럿 · herdr 가 Mermaid 를 직접 그리지는 않는다 · 도표는 설정 폴더 아래 SVG 와 PNG 파일로 싣는다"}
    - {n: 7, device: open_researcher, round: 2, batch: 3, changed: [OQ2], opened: [], summary: "세션의 쓰기 제한 — agent 정의로 시작한 세션은 그 정의의 도구 제한을 받는다 · 허용 목록은 제한이 아니다 · 결과는 표준 출력으로 받아야 한다"}
    - {n: 8, device: blind_spot_prober, round: 2, batch: 3, changed: [OQ2, OQ5], opened: [OQ6], summary: "숨은 가정 여덟 · 실패 양식 여섯 — 그릴 자리가 herdr 패널뿐이라는 가정 · herdr 는 제품 셋 · 하위 agent 는 hc 목록에 없다 · mod 는 플러그인 갱신 사슬 밖"}
    - {n: 9, device: steelman_builder, round: 2, batch: 4, changed: [OQ6, OQ2, OQ5], opened: [], summary: "전제 충돌 0건 · 권고는 방향을 두고 다듬기 — 화면은 herdr 패널 하나 · mod 정본은 플러그인 안 · 하위 agent 는 훅으로 기록"}
    - {n: 10, device: orchestrator, round: 2, batch: 4, changed: [], opened: [], summary: "본체 직접 — 조사 5–9 의 핵심 주장을 설치본 · 직접 실행 · 원문 문서 · 레포에서 확인"}
    - {n: 11, device: open_researcher, round: 3, batch: 5, changed: [OQ7, OQ5], opened: [OQ9], summary: "Claude Code mod 레퍼런스 — 공식 예제 셋 · 커뮤니티 현황판 mod(한 세션 · 한 머신 여러 세션) · 질문 창 위 요소의 커뮤니티 예는 없음 · 안정 단계 선언 없음"}
    - {n: 12, device: open_researcher, round: 3, batch: 5, changed: [OQ7, OQ5], opened: [OQ8], summary: "Paseo 와 Orca — herdr 와 같은 부류 · 둘 다 플러그인 갤러리와 커뮤니티 · 기본 화면 단위는 작업 폴더 · 작업 단위 칸반이던 Vibe Kanban 은 종료 공지"}
    - {n: 13, device: orchestrator, round: 3, batch: 5, changed: [], opened: [], summary: "본체 직접 — 조사 11 · 12 의 저장소 수치 · README · 공식 문서 줄을 원문에서 확인"}
    - {n: 14, device: open_researcher, round: 5, batch: 6, changed: [OQ13, OQ7, OQ5], opened: [], summary: "표준과 관례 — 작업 단위 계층 넷 도구 · 상태의 큰 분류 셋(시작 전 · 하는 중 · 끝) · Kanban Guide · 에이전트 상태 규격(OSC 7501 · ACP) · 작업 파일 형식 · 도표 표기 · 화면 플랫폼 지침. herdr 문서(옛 TUI 쪽)에는 OSC 7501 이 나오지 않는다"}
    - {n: 15, device: orchestrator, round: 6, batch: 7, changed: [OQ13], opened: [OQ22], summary: "본체 직접 — 조사 14 의 결정에 닿는 주장을 1차 자료로 확인(OSC 7501 rev 0.4 · Jira 분류 셋 · Azure 분류 다섯 · Kanban Guide 2025-05 · ACP). herdr 앱은 OSC 7501 로 상태를 받는다(받아 둔 FAQ 원문) — 조사 12 가 맞고 조사 14 가 읽은 것은 옛 TUI 문서다. 옆 세션이 알린 모델 설정 설계 §9 와 등급 모듈을 main 에서 확인"}
    - {n: 16, device: open_researcher, round: 7, batch: 8, changed: [OQ22, OQ7], opened: [], summary: "실제로 돈 모델 · 추론 강도를 읽는 길 — mod 의 요청 사건에 답한 모델 · 훅은 추론 강도와 모델 전환 · 세션 기록은 내부 형식"}
    - {n: 17, device: open_researcher, round: 7, batch: 8, changed: [OQ7, OQ5], opened: [], summary: "herdr mod 의 다른 머신 파일 읽기 — readTextFile · exec 에 머신 칸 · 쓰기와 폴더 감시는 이 기계만"}
    - {n: 18, device: repo_researcher, round: 7, batch: 8, changed: [OQ22], opened: [], summary: "레포가 세션 기록에서 읽는 칸에 모델 · 추론 강도가 없고 넘긴 값을 적는 곳도 없다"}
    - {n: 19, device: repo_researcher, round: 7, batch: 8, changed: [OQ17], opened: [], summary: "리뷰 넷의 배경 꼴 — 문서 리뷰만 칸이 갈린 전문 파일이 있고 나머지 셋은 제각각"}
    - {n: 20, device: repo_researcher, round: 7, batch: 8, changed: [OQ13, OQ18], opened: [], summary: "태스크 단위 진행을 기계가 읽는 자리가 없다 — 상태 명령은 에픽까지"}
    - {n: 21, device: orchestrator, round: 7, batch: 8, changed: [OQ13], opened: [], summary: "본체 직접 — 묶음 8 의 주장을 구현과 1차 자료에서 확인 · Claude Code 는 2.1.295 부터 OSC 7501 을 내고 hc 는 그대로 넘긴다"}
  saturation_log:
    - {k: 1, round: 6, verdict: not_saturated, basis: "최근 두 묶음(6 · 7)이 모두 결정을 바꾸거나 열었다 — 조사 14 가 OQ13 의 재료를 바꾸고 OQ20 을 열었고, 조사 15 가 OQ20 의 근거를 바꾸고 OQ22 를 열었다", gaps: ["OQ22 · OQ7 — 실제로 돈 모델 · 추론 강도를 문서에 있는 길로 읽을 수 있는지(open-researcher)", "OQ22 — 레포가 세션 기록에서 읽는 칸에 모델 · 추론 강도가 있는지(repo-researcher)", "OQ13 · OQ20 — Claude Code 가 OSC 7501 을 제품 기능으로 내는지와 hc 의 상태 열거(orchestrator)", "OQ17 — 리뷰 넷의 배경이 지금 어떤 꼴로 만들어지는지(repo-researcher)", "OQ13 · OQ18 — 태스크 단위의 진행이 사는 자리(repo-researcher)", "OQ7 · OQ5 — 다른 머신에 붙은 상태에서 herdr mod 가 파일을 읽는 한계(open-researcher)"], user_choice: null}
    - {k: 2, round: 7, verdict: not_saturated, basis: "최근 두 묶음(7 · 8)이 모두 결정의 근거를 바꾸거나 결정을 열었다 — 조사 15 가 OQ22 를 열었고 조사 16–21 이 열린 결정 여섯의 근거를 바꾸고 OQ23 · OQ24 를 열었다", gaps: ["OQ22 · OQ7 — 확인 못 함으로 둔 주장 셋(orchestrator)", "OQ22 · OQ7 — 훅만으로 실제 모델을 따라갈 수 있는가(open-researcher) — 반복", "OQ13 · OQ18 — hc 가 터미널 아래 여러 상태 기록을 싣는가(orchestrator)", "OQ17 — 리뷰 배경의 남은 미확인(repo-researcher) — 반복", "OQ22 — main 판 문서 확인(repo-researcher) — 반복", "OQ13 · OQ18 — 태스크 단위 진행의 레포 밖 원천(open-researcher)", "OQ7 · OQ5 — 다른 머신을 읽는 갤러리 mod 의 코드(open-researcher) — 반복"], user_choice: S26}
  open_decisions:
    - {id: OQ1, text: "herdr 공개 갤러리의 칸반 · 보드 mod 후보를 어떻게 다룰까", dimension: landscape, status: resolved, resolved_by: S2}
    - {id: OQ5, text: "살펴본 후보 가운데 어느 것 위에서 지을까, 새로 만들까", dimension: landscape, status: open, resolved_by: null}
    - {id: OQ2, text: "herdr 필수로 바꿀 때 하위 agent 로 도는 일을 어디까지 세션으로 옮길까", dimension: herdr_required_migration, status: resolved, resolved_by: S33}
    - {id: OQ3, text: "레포에서 확인한 사실을 결과물의 근거로 실을까", dimension: internal_research, status: resolved, resolved_by: S4}
    - {id: OQ4, text: "옆 세션이 전한 모델 · 추론 강도 표시 요구를 이 일의 범위에 넣을까", dimension: root_problem, status: resolved, resolved_by: S5}
    - {id: OQ6, text: "화면을 herdr 패널 한 자리에 모으고 devbrew 전체를 herdr 필수로 하는 방향을 유지할까 · 보완할까 · 전환할까 · 보류할까", dimension: skepticism, status: resolved, resolved_by: S6}
    - {id: OQ7, text: "화면 자리를 herdr 패널 · Claude Code 자체 mod 의 화면 · 둘 다 가운데 어디에 둘까", dimension: landscape, status: open, resolved_by: null}
    - {id: OQ8, text: "「파세오나 오르카의 경우는 안하는 쪽인데 이쪽에도 커뮤니티가 있으니까」 를 어떻게 읽을까", dimension: landscape, status: resolved, resolved_by: S7}
    - {id: OQ9, text: "찾은 레퍼런스를 결과물에 어떻게 실을까", dimension: landscape, status: resolved, resolved_by: S8}
    - {id: OQ10, text: "숨은 위험 열넷을 결과물에 어떻게 실을까", dimension: blind_spot, status: resolved, resolved_by: S9}
    - {id: OQ11, text: "「herdr 필수」 는 코어(hc)까지인가 앱까지인가", dimension: herdr_required_migration, status: resolved, resolved_by: S11}
    - {id: OQ12, text: "herdr 없이 쓰던 소비자는 어떻게 넘어가게 할까", dimension: herdr_required_migration, status: resolved, resolved_by: S12}
    - {id: OQ13, text: "칸반의 카드와 칸을 무엇으로 할까", dimension: unit_model_and_state_source, status: open, resolved_by: null}
    - {id: OQ14, text: "도표 요구를 어디에 둘까", dimension: diagram_requirement_placement, status: resolved, resolved_by: S14}
    - {id: OQ15, text: "S13 의 「표준에 맞게」 는 무엇의 표준을 가리키나", dimension: standards_alignment, status: resolved, resolved_by: S17}
    - {id: OQ16, text: "무엇을 만들지와 UX 를 깊게 잡는 일을 어느 단계에서 할까", dimension: open_questions, status: resolved, resolved_by: S18}
    - {id: OQ17, text: "리뷰 넷의 배경을 어디에 보이는 쪽으로 잡을까", dimension: review_background_delivery, status: open, resolved_by: null}
    - {id: OQ18, text: "사용자가 보는 것과 에이전트가 읽는 것(설계 · 로드맵)을 어떻게 같게 할까", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ19, text: "레퍼런스에서 가져올 부분 목록을 결과물에 어떻게 실을까", dimension: landscape, status: resolved, resolved_by: S21}
    - {id: OQ20, text: "표준 · 관례 조사 결과를 결과물에 어떻게 읽어 실을까", dimension: standards_alignment, status: resolved, resolved_by: S22}
    - {id: OQ21, text: "열린 질문 목록에 빠진 것이 없는가", dimension: open_questions, status: resolved, resolved_by: S23}
    - {id: OQ22, text: "실제로 돈 모델 · 추론 강도를 어디서 읽어 설정값과 견줄까", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ23, text: "빈 곳 조사에서 확인한 사실을 결과물에 어떻게 실을까", dimension: open_questions, status: resolved, resolved_by: S24}
    - {id: OQ24, text: "seed 의 전제 「질문 밖 배경은 전문 md 경로 한 줄」 을 어떻게 할까", dimension: internal_research, status: resolved, resolved_by: S25}
    - {id: OQ25, text: "되풀이된 빈 곳을 어떻게 할까", dimension: open_questions, status: resolved, resolved_by: S26}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "후보부터 살펴본다"
  - id: S3
    source: chosen
    round: 1
    text: "더 알아보고 정한다"
  - id: S4
    source: chosen
    round: 1
    text: "싣는다"
  - id: S5
    source: chosen
    round: 1
    text: "범위에 넣는다"
  - id: S6
    source: verbatim
    round: 2
    text: "2, Claude Code mod기능도 네이티브 기능에 포함이고 화면도 쓸 수 있어 그리고 열어두도록 해. 파세오나 오르카의 경우는 안하는 쪽인데 이쪽에도 커뮤니티가 있으니까 그리고 레퍼런스들도 반드시 찾도록 하고 그 방향으로 열려있어"
  - id: S7
    source: chosen
    round: 3
    text: "레퍼런스로만 본다"
  - id: S8
    source: verbatim
    round: 3
    text: "1, 가서 더 찾는다"
  - id: S9
    source: chosen
    round: 3
    text: "전부 싣는다"
  - id: S10
    source: chosen
    round: 3
    text: "리뷰어도 세션으로 옮긴다"
  - id: S11
    source: chosen
    round: 4
    text: "코어 필수, 앱은 화면과 함께"
  - id: S12
    source: chosen
    round: 4
    text: "진입에서 멈추고 설치 안내"
  - id: S13
    source: verbatim
    round: 4
    text: "3 나는 가능하면 표준에 맞게 가면 좋겠어 그리고 뭐를 만들지와 UX적인거는 중요하니 깊게 나랑 잡아가자, 먼저 너의 생각을 이야기해야겠지"
  - id: S14
    source: chosen
    round: 4
    text: "리뷰 프로필과 로드맵 템플릿"
  - id: S15
    source: verbatim
    round: 5
    text: "그리고 내가 보는 것과 에이전트가 이해하는게 같아야해 설계나 로드맵이"
  - id: S16
    source: verbatim
    round: 5
    text: "그거를 가장 잘 설명해주는게 도표라고 생각하고"
  - id: S17
    source: chosen
    round: 5
    text: "있는 표준은 다 따른다"
  - id: S18
    source: verbatim
    round: 5
    text: "1, 그리고 칸반을 이야기했지만 레퍼런스 조사 했자나 더 가져올 부분들 보도록 해 리스팅하고"
  - id: S19
    source: verbatim
    round: 5
    text: "3, 일단 전문을 보고싶지 않아 나는 핵심을 보고싶다했어 상황을 이해할 수 있게 내가 예시를 줄게 이렇게 하면 구조적으로 내가 선택하는데 잘못된 선택할 문제 없을까? -> 정할 것, 추천, 근거, 위험"
  - id: S20
    source: verbatim
    round: 5
    text: "3, 내가 글을 아에 안보겠다는게 아니야"
  - id: S21
    source: chosen
    round: 6
    text: "전부 싣고 설계에서 고른다"
  - id: S22
    source: chosen
    round: 6
    text: "두 층으로 싣는다"
  - id: S23
    source: chosen
    round: 6
    text: "이대로 닫는다"
  - id: S24
    source: chosen
    round: 7
    text: "열린 질문마다 근거로 싣는다"
  - id: S25
    source: chosen
    round: 7
    text: "바로잡아 싣는다"
  - id: S26
    source: chosen
    round: 8
    text: "포화로 보고 종료"
  - id: S27
    source: chosen
    round: 8
    text: "나눈다 — 확정 뒤 로드맵 잡기로"
  - id: S28
    source: chosen
    round: 8
    text: "고친다 — 꼭 안 만들어도 된다"
  - id: S29
    source: chosen
    round: 8
    text: "고친다 — 패널 답은 열어 둔다"
  - id: S30
    source: chosen
    round: 8
    text: "고친다 — 도표 HTML 은 원본으로 인정"
  - id: S31
    source: chosen
    round: 8
    text: "고친다 — 네 칸은 예시로"
  - id: S32
    source: chosen
    round: 8
    text: "고친다 — 맞는 목표라고 확인"
  - id: S33
    source: chosen
    round: 8
    text: "고친다 — 보이는지 확인 뒤 정함"
  - id: S34
    source: chosen
    round: 8
    text: "고친다 — 터미널 밖 세션도 멈춤"
  - id: S35
    source: chosen
    round: 8
    text: "고친다 — herdr 패널도 열어 둔다"
  - id: S36
    source: chosen
    round: 8
    text: "바꾼다 — herdr 에서 보이게 하기"
confirm_repost_count: 0
brief_review_degradations: []
---

## 풀린 입력

~~~~
---
type: intent-seed
next_phase: spec-distill:context-build
audit_file: 2026-12-05-artifact-dashboard-intent.audit.md
---

작업이 너무 병렬로 돌고 여러 곳에 흩어져 있어 현황을 따라가기 어렵다. 산출물인 md 는 글이 많고 이해를 돕는 형식이 아니어서 부채가 쌓이고, 사용자가 비판하기도 어려워진다. 리뷰는 질문 창의 짧은 설명으로 끝나 배경이 보이지 않고, 에픽 설계는 멋대로 되는 경우가 있다.

대시보드 · 칸반 · 아티팩트 산출물은 지금 이 서버나 이 레포의 현황판이 아니라, devbrew 가 하네스로서 자기를 쓰는 소비자에게 내주는 기능이다. (사용자 확인) 이 문장의 아티팩트는 처음 요청의 낱말이고, 아래에 적은 대로 회의 중에 herdr 패널로 바뀌었다.

목표는 대시보드 하나에서 스펙 · 계획 · 태스크 · 진행 상황을 보고 사용자가 현황을 따라갈 수 있게 하는 것이다. 진행 상황은 칸반으로 보이고 단위별로 잘 구분되어야 한다. 이을 단위의 후보는 서버 · 레포 · 로드맵 · 에픽 · 태스크다. 지금 현황을 먼저 파악하고, 무엇을 어떻게 이을지 큰 그림부터 잡는다.

이 기능의 기반은 herdr 다. (사용자 확인) 화면은 전부 herdr 패널 안에서 보이고 HTML 은 만들지 않아도 된다. (사용자 확인) 현황과 산출물과 리뷰 배경을 herdr 쪽 한 자리로 모은다. (사용자 확인) herdr 는 현황 패널을 띄우는 자리이자 대시보드에 싣는 상태 데이터의 재료, 둘 다로 쓴다. (사용자 확인) 처음 요청은 산출물을 HTML 하나로 완결되는 아티팩트로 내는 것이었는데, herdr 패널이 HTML 을 그리지 못한다는 것을 들은 뒤 사용자가 HTML 을 접고 herdr 쪽으로 방향을 틀었다.

devbrew 전체가 herdr 를 필수로 하고, herdr 없이 도는 대체 경로는 걷어 내 길을 하나로 한다. (사용자 확인) 지금 devbrew 하네스 안에서 herdr 쪽으로 옮기거나 마이그레이션할 수 있는 것은 전부 한다. (사용자 확인) 길이 갈라지거나 빠지는 곳이 없게 하나로 잘 통합한다. (사용자 확인) 일단은 herdr 가 이미 가진 네이티브 기능을 써서 만든다. (사용자 확인) herdr 는 필수이고, herdr 를 안 쓰는 소비자는 이 기능을 못 쓴다. (사용자 확인) 이 문장은 사용자가 herdr 필수라고 답한 때에 이 기능에 한해 확인받은 것이고, 그 뒤 devbrew 전체가 herdr 필수라는 답으로 범위가 넓어졌다. 지금 레포에서 herdr 는 권장 의존이고 없으면 하위 agent 로 대신 도는데, 이번 결정은 그것을 뒤집는다.

처음 요청의 첫째 항목에는 산출물이 HTML 하나로 완결되어야 하는데 아티팩트로 올리면 민감한 내용을 넣을 수 없고, HTML 만으로 풀기 어렵다면 어떤 방향이 좋을지 추천해 달라는 말이 있었다. 민감한 내용 걱정은 과했을 수 있으니 산출물을 아티팩트로 올리는 길을 막지 않는다. (사용자 확인) HTML 산출물이 생긴 뒤 md 를 정본으로 둘지 사람용 글을 줄일지는 아직 정하지 않았고, 조사 뒤 근거를 보고 정한다. (사용자 확인) 이 두 문장은 HTML 을 접기 전에 확인받은 것이고, 그 뒤 회의 중에 결정 넷이 뒤집혔다. 첫째로 산출물을 아티팩트로 내고 HTML 하나로 완결한다는 처음 요청은 HTML 을 만들지 않고 전부 herdr 패널에서 보는 것으로 바뀌었다. 둘째로 아티팩트로 올리는 길을 막지 않는다는 결정은 올릴 산출물이 없어져 해당이 없어졌다. 셋째로 HTML 산출물이 생긴 뒤 md 의 자리를 정한다는 결정은 HTML 전제가 사라져 md 의 자리가 미정이라는 것만 남았다. 넷째로 herdr 가 권장 의존이라는 레포의 현행은 devbrew 전체가 herdr 필수인 것으로 바뀌었다. 앞의 셋의 근거는 herdr 패널이 HTML 을 못 그린다는 것을 들은 뒤 사용자가 HTML 은 안 만들어도 되니 herdr 쪽으로 방향을 틀자고 한 답이고, 넷째의 근거는 herdr 필수라는 답과 devbrew 전체가 herdr 필수라는 답이다.

도표는 설계문서와 로드맵에 필수로 요구하고, 도표를 그릴 때는 diagram-design 플러그인을 기본으로 쓴다. (사용자 확인) 산출물 안에서는 글보다 도표로 설명해야 한다. 로드맵은 한눈에 보여야 하고 도표로도 설명되어야 하며, 그 밖에 무엇을 더 보여 줘야 할지도 정해야 한다. 로드맵이 나오면 사용자에게 보여 주며, 원문의 아티팩트로 만들어 보여 준다는 말은 herdr 패널로 바뀌었다. 로드맵과 에픽 설계는 사용자가 든 예시이고 들어갈 자리는 이 밖에도 많다.

배경을 더 보여 줄 리뷰는 문서 리뷰의 지적 처분, 지휘자가 옮기는 질문, 코드 리뷰 결과, 승인과 머지 게이트 넷 전부다. (사용자 확인) 배경도 도표로 보인다. 사용자는 별도 모드를 두어 배경을 더 보여 줄 수 없겠느냐고 물었는데, 이것은 물음이지 확정된 요구는 아니다. 리뷰의 답을 패널에서 받을지 지금 질문 창에서 받을지는 아직 정하지 않았고, 조사한 뒤 정한다. (사용자 확인) 일단은 Claude Code 가 이미 가진 질문 창으로 답을 받는다. (사용자 확인)

원문은 외부 컴포넌트를 써서 제대로 만들자고 했는데, herdr 로 방향을 튼 뒤 사용자가 품질 요구만 남기는 쪽을 골랐다. 디자인과 UX 는 제대로 만든다는 품질 요구만 남기고, 무엇을 가져다 쓸지는 설계가 근거를 보고 정한다. (사용자 확인) 다만 사용자는 이 문장을 맞다고 하면서 그대로 가져다 쓸지는 좀 더 생각해 보자고 덧붙였고, 그 부분은 아직 정해지지 않았다. 원문은 품질 요구의 대상으로 디자인 · UX 와 함께 구성도 들었다.

갈래를 하나만 고르지 않고 전부 하되 하나씩 순차로 한다. (사용자 확인) 지휘를 꼭 나눠야 한다고 판단되면 그 사실을 사용자에게 알린다. (사용자 확인)

레포 현황은 framing 단계에서 하위 agent 가 읽고 보고한 것이고 저자가 직접 열어 확인하지 않았다. 에픽 단계는 파일에 적히지 않고 git 에서 계산되며, spec-distill 플러그인의 roadmap_status.py 가 json 옵션으로 에픽별 단계와 경고와 의존을 내고 control_plane.py 의 show 가 사람용 한 화면 지도를 내는데, 출력은 텍스트와 JSON 뿐이고 보드나 HTML 렌더러는 없다. 상태가 사는 자리는 넷으로, git 의 기본 브랜치와 에픽 브랜치, 상태 브랜치의 STATUS.md, 이 기계의 기계 상태 파일, 컨트롤 플레인 캐시다. 로드맵은 레포 하나와 origin 하나가 전제이고 여러 서버나 여러 레포를 잇는 장치는 없다. 도표를 요구하는 자리가 없어서, 설계문서 리뷰 프로필의 필수 절에 도표가 없고 seed 본문은 산문만 받는다. 리뷰 질문이 짧은 것은 질문 창만 보고 고를 수 있게 하라는 규칙의 결과이고, 질문 밖 배경은 전문이라 부르는 md 파일의 경로 한 줄로 가며, 질문 자리의 전수 목록인 ask-sites.tsv 를 시험이 본다. 설계가 의도에서 벗어나지 않게 하는 장치로 번호 대조와 원문 대조와 의도 정합 리뷰가 있지만 설계를 한눈에 보는 장치는 없다.

herdr 쪽 세부도 하위 agent 가 herdr 문서를 읽고 보고한 것이고 저자가 직접 확인하지 않았다. 확장 체계는 mod 이고, 홈 폴더의 herdr-app 설정 아래 mods 폴더에 JavaScript 로 쓰며 네이티브로 그린다. HTML 과 CSS 와 웹뷰는 못 쓰고, 마크다운과 SVG 와 이미지와 코드 뷰와 오버레이와 다이얼로그와 명령 실행과 폴더 감시는 된다. hc 의 ls 와 get 과 events 명령이 에이전트의 상태와 위치와 부모 자식 관계와 작업 제목을 JSON 과 스트림으로 내고, 라벨을 붙일 수 있으며, mod 안에서는 데이터가 바뀌면 자동으로 다시 그려진다. 원격 서버는 machine 으로 다루는데 이 Mac 에는 등록된 머신이 없다. 칸반이나 태스크 보드 기성품은 없고 설치된 mod 스물다섯 개는 기본 UI 부품이다. mod 는 권한 제한 없이 돌고, 기본 mod 는 복제한 뒤 고치며, herdr 의 안내 문서는 앱이 시작할 때마다 덮어쓴다.

다시 검증할 것 — herdr 패널이 HTML 을 못 그리고 마크다운과 SVG 와 이미지는 그린다는 것, herdr 가 에이전트 상태를 기계가 읽는 꼴로 내준다는 것, 칸반 기성품이 없다는 것은 framing 단계에서 하위 agent 가 herdr 문서를 읽고 보고한 것이라 직접 확인해야 한다. herdr 의 공개 mod 목록과 원격 머신의 실제 동작은 확인하지 못했다. 도표를 SVG 로 뽑아 패널에 싣는 길, 이미 계산되는 에픽 단계를 칸반의 재료로 쓰는 길, 리뷰 질문에 딸린 전문 파일을 패널에 보이는 길, 서버 단위를 herdr 의 머신에 대응시키는 것은 모두 framing 단계의 추론이다. md 를 정본으로 그대로 둘지 사람이 읽는 글을 줄일지는 정하지 않았다. herdr 를 필수로 하면 지금 herdr 없이 devbrew 를 쓰는 소비자에게는 깨지는 변경이 되는데, 그 넘어가는 길은 다루지 않았다. 순차의 순서와 지휘를 나눌지는 정하지 않았고, framing 단계의 판단으로는 갈래들이 같은 단위 모델과 화면 기반을 나눠 써서 지금은 나눌 이유가 보이지 않는다.
~~~~

### 조사 1 — coverage-mapper · R1 · 묶음 1

계약 파일(cb-claims-contract.md)을 받아 읽었다. 웹 조사는 하지 않았다. herdr 쪽 «다시 검증할 것»(패널이 HTML 을 못 그린다, mod API, 칸반 기성품 없음, 공개 mod 목록, 원격 머신)은 레포로 확인할 수 없어서다. 결정 연결은 `<open_decisions>` 가 비어 있어 전부 빈 배열이다.

```yaml
derived_dimensions:
  - name: "herdr 필수 전환의 이행 · 제거 범위 (fallback 걷어내기 + 기존 소비자 마이그레이션)"
    rationale: "seed 는 «herdr 없이 도는 대체 경로를 걷어 낸다» 고 하면서 «넘어가는 길은 다루지 않았다» 고 적었다. 레포에서 하위 agent 길은 문서 · SKILL 설명 · README · 시험 락에 걸쳐 있다(RC1, RC2). 어디까지 걷어야 하는지가 이 주제 고유의 차원이다."
  - name: "단위 모델과 상태 소스 (서버 · 레포 · 로드맵 · 에픽 · 태스크 × 상태 거처 넷)"
    rationale: "에픽 단계는 git 에서 계산되고 출력은 텍스트와 JSON 뿐이다(RC3, RC4). 로드맵은 레포 하나 · origin 하나가 전제라 서버 · 레포 단위를 잇는 장치가 레포에 보이지 않는다(seed 서술이고 이 호출에서 직접 확인하지 않았다). 칸반이 읽을 단위 계약이 비어 있다."
  - name: "도표 요구의 집행 위치 (설계문서 · 로드맵 · seed 프로필 필수 절 · diagram-design 연계)"
    rationale: "spec-distill · docreview 의 md · yaml · json 에서 도표 · diagram · SVG 낱말이 CHANGELOG 6건 외에는 없다(RC5). 요구를 어느 프로필 · 템플릿 · 락에 넣을지가 빈 곳이다."
  - name: "리뷰 배경 전달 경로 (질문 창 규칙 · 전문 파일 · ask-sites.tsv 시험과의 정합)"
    rationale: "질문 자리 전수 목록 ask-sites.tsv 가 실재하고 시험이 본다. 리뷰 답을 질문 창으로 받는 현행과 패널로 보이는 배경을 어떻게 이을지가 걸린다(RC6)."
  - name: "herdr 쪽 확장 산출물의 소유 · 배포 · 안전 (mod 를 devbrew 플러그인이 어떻게 싣고 갱신하나)"
    rationale: "seed 의 herdr 서술상 mod 는 홈 폴더 설정에 JS 로 두고, 권한 제한 없이 돌고, 안내 문서는 앱 시작 때마다 덮어쓴다. devbrew 는 플러그인 마켓플레이스라 설치본 밖(홈 폴더)에 쓰는 배포 모델이 새로 생긴다. 이 레포의 판 올림 규칙(설치본 변경마다 판)과의 접점도 있다. 외부 사실이라 미확인이다."
  - name: "hc 판 의존과 계약 (hc 0.1.21 고정 · 명령 문법을 매번 hc --skill 에서 읽음)"
    rationale: "필수 의존이 되면 판을 재지 않는 현행(RC2)이 필수 의존에 맞는지 다시 봐야 한다. ls · get · events 가 상태 재료라는 가정도 판에 걸려 있다."
neglect_flag: true
neglected_dimensions:
  - "이행 · 하위 호환 (herdr 없이 쓰는 기존 소비자)"
  - "도표 요구의 집행 위치 (seed 의 사용자 요구는 도표 · diagram-design 인데 소비자는 아직 없다)"
  - "단위 모델 (서버 · 레포 단위의 근거가 추론 42뿐)"
confidence: 0.6
evidence: []
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/dependencies.md"
    anchor: "herdr-core(`hc`) — 권장. 있으면 지휘자가 계획 · 구현 담당자를 따로 띄운 세션으로 돌린다. 없을 때는 하위 agent 길 그대로 돈다. 본 판은 hc 0.1.21(2026-11-22)이다."
    line: 34
    claim: "herdr 는 지금 권장 의존이고 없으면 하위 agent 길이다. 판은 hc 0.1.21 이며 check_deps.py 가 판을 재지 않는다. seed 의 «현행은 권장 의존» 서술과 맞는다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**hc 가 있다는 것.** … 둘 중 하나라도 없으면 하위 agent 길로 간다 — 「herdr 가 없어 하위 agent 로 보낸다」 를 한 줄 알리고, 설치를 요구하거나 멈추지 않는다."
    line: 17
    claim: "대체 경로는 한 곳이 아니다. dispatch 참조 11·17·19행, README 177·441행, epic-conductor SKILL.md 6행 설명에 있고, 시험이 그 문구를 락으로 건다(test_team_docs.py 489–514행, test_epic_conductor_skill.sh 256행의 «herdr-core 가 없으면 하위 agent» 핀). 필수화는 문서 · SKILL 설명 · 락을 함께 건드리는 일이다. 17행은 «$HC_TERMINAL_ID 와 hc 명령 둘 다 있을 때만 세션 길» 이라 게이트 조건이 둘이고, 하위 agent 길 제거는 19행의 «세션으로 못 보낼 때» 분기에도 닿는다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "ap.add_argument(\"--json\", action=\"store_true\")  /  def render(report: dict) -> str"
    line: 1481
    claim: "에픽 단계 보고는 --json 과 텍스트(render) 두 꼴이고 HTML · 보드 렌더러는 없다(\"html\" 매치 없음). seed 의 «출력은 텍스트와 JSON 뿐» 과 맞는다. 단계가 git 에서 계산된다는 부분은 이 호출에서 구현을 따라 확인하지 않았다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/scripts/control_plane.py"
    anchor: "sp = sub.add_parser(\"show\") / def cmd_show / def cache_file(repo: Repo)"
    line: 1478
    claim: "control_plane.py 에 show 와 statusline 부명령과 캐시 파일이 있다. 출력은 show_text 같은 텍스트 꼴이고 JSON 이나 HTML 내보내기 부명령은 매치되지 않았다. 사람용 한 화면 지도와 캐시 거처가 있다는 seed 서술은 맞다. 칸반이 읽을 기계 입력은 roadmap_status --json 쪽이다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/CHANGELOG.md"
    anchor: "도표|diagram|SVG|다이어그램 (spec-distill · docreview 의 md · yaml · json 전수 검색)"
    claim: "도표 · diagram · SVG · 다이어그램 낱말이 두 플러그인에서 CHANGELOG 6건뿐이고, 설계문서 · 프로필 · 템플릿류에는 없다. «도표를 요구하는 자리가 없다» 는 seed 서술과 방향이 맞는다. 단 검색은 md · yaml · json 에 한정했고 프로필이 다른 확장자 파일이면 놓쳤을 수 있다. 이 호출에서 그 프로필 파일을 열어 확인하지는 않았다."
    touches: []
    decides: []
  - id: RC6
    path: "shared/tests/fixtures/ask-sites.tsv"
    anchor: "파일 존재 (질문 자리 전수 목록)"
    claim: "ask-sites.tsv 는 실재한다. 파일 안에 «전문» 낱말은 없다. «질문 밖 배경은 전문 md 경로 한 줄로 간다» 는 규칙은 이 표에서 확인되지 않고 다른 규칙 문서에 있을 것이다. 이 호출에서 그 문서와 시험이 이 표를 보는 방식은 읽지 않았다."
    touches: []
    decides: []
```

미확인으로 남는 것:
- 상태가 사는 자리 넷(STATUS.md 포함)의 실재.
- «로드맵은 레포 하나 · origin 하나가 전제» 의 구현 근거.
- hc 명령(ls · get · events)이 내는 필드.
- herdr 전부(패널 능력, mod, machine). 앞 두 가지는 이 레포 구현을 읽어 확인해야 하고, herdr 쪽은 웹이나 설치본으로 따로 확인해야 한다.

읽은 레포 파일은 위 RC 의 path 들이다. 모두 .claude/worktrees/artifact-dashboard 아래다.

### 조사 2 — repo-researcher · R1 · 묶음 1

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**hc 가 있다는 것.** 리더 세션이 herdr-core 터미널 안에서 돌고 있고(`$HC_TERMINAL_ID` 가 있다) `hc` 명령이 있다는 뜻이다."
    line: 17
    claim: "herdr 유무로 갈리는 핵심 자리. 조건은 HC_TERMINAL_ID 환경변수와 hc 명령이 둘 다 있을 때다. 있으면 계획·구현 담당자, 수리 구현 같은 오래 도는 큰 작업을 hc run --bg 로 따로 띄운 세션으로 보낸다(`## 세션 담당자`, 줄 83~136). 이 절은 세션 이름·라벨, 리더 주소, hc send 한 줄 보고, <hc from=…> 꼬리표를 지시로 읽지 않는 규칙을 정한다. 둘 중 하나라도 없으면 하위 agent 길로 가고, 한 줄만 알리며 설치를 요구하거나 멈추지 않는다. hc 가 있는데 세션으로 못 보내는 경우(에픽 worktree 를 못 만듦 등)는 하위 agent 로 바로 가지 않는다. 스스로 풀 길을 먼저 찾고, 못 풀면 AskUserQuestion 으로 「환경을 고친 뒤 세션으로」 또는 「이번은 하위 agent 로」를 묻는다(줄 19)."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/scripts/conductor_sync.py"
    anchor: "if not shutil.which(\"hc\"): segment(\"세션 담당자\", \"hc 없음 — 표의 줄 %d 은 하니스 agent 목록과 견줄 줄\" ...)"
    line: 479
    claim: "스크립트 쪽 갈림. `hc` 가 PATH 에 없으면 「세션 담당자」 구간은 한 줄만 내고 지나간다. 있으면 `hc ls --json --all` 로 표의 줄마다 같은 이름 터미널을 본다. 상태는 live / finished 로 가르고(HC_LIVE · HC_FINISHED, 줄 60~61), 그 밖의 값은 「모르는 터미널 상태」다. 부모가 지금 터미널인 것(내 자식)만 본다. 주소가 빈 값이면 내 자식은 없는 것으로 친다(줄 482). 구간은 내 자식, 다른 터미널의 담당자, 끝난 담당자를 가른다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 권장 도구 — herdr-core(`hc`) — 권장. 있으면 지휘자가 계획 · 구현 담당자를 따로 띄운 세션으로 돌린다."
    line: 32
    claim: "의존 선언 형식. 표(이름 · 최소 판 · 잰 날짜 · 강도 · 없을 때)의 강도는 멈춤 / 알림 / 기록 셋이다. python · git · gh 는 멈춤, PyYAML · superpowers · quality-gates 는 알림, claude-code 는 기록이다. 판 칸은 `check_deps.py measure` 가 쓴다. herdr-core 는 표에 없고 별도 `## 권장 도구` 절에 산문 한 단락으로 적혀 있다. 「권장」이라 적고, 없을 때는 하위 agent 길로 돈다고 하며, 본 판은 hc 0.1.21(2026-11-22)이라고 한다. 이 절은 표가 아니고 check_deps.py 가 판을 재지 않는다. 즉 필수(멈춤)와 권장(알림·기록)의 구분은 있다. 다만 권장 도구의 칸 형식은 표가 아니라 산문이다. 같은 파일에는 `## 세션 기록` 절도 있다. Claude Code 세션 기록 파일의 칸에 기대는 내용이고 check_deps.py 가 재지 않는다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/README.md"
    anchor: "- **herdr-core** (외부, 권장) — 있으면 지휘자가 계획 · 구현 담당자를 `hc` 로 따로 띄운 세션으로 돌린다."
    line: 441
    claim: "README 의 의존 소개. 없으면 하위 agent 로 돌고, 설치를 요구하지 않고 한 줄로 알린다. 명령 문법은 판마다 바뀌므로 매번 `hc --skill` 에서 읽는다. 판은 재지 않는다. 같은 README 줄 177·184 에 세션 담당자 절차와 conductor_sync.py 의 hc 호출이 적혀 있다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "계획 · 구현은 따로 띄운 담당자 세션(herdr-core 가 없으면 하위 agent)으로"
    line: 6
    claim: "epic-conductor skill 의 description 이 이미 herdr-core 있음/없음 두 갈래를 광고한다. 지휘 절차서 걸음 1·3·4·7(conducting-step-*.md, conducting-team.md, conducting-resume.md)이 같은 갈림을 따른다. 걸음 1 은 hc 로 띄운 담당자가 있으면 `hc` 의 내 자식도 조회해 표를 맞춘다. conducting-resume.md:28 은 「hc 가 없어 담당자가 하위 agent 로 도는 동안」을 끊기 좋은 자리가 아니라고 한다. conducting-resume.md:76 은 `hc run --outlive-parent` 를 쓰지 않는다고 못 박는다. team-files.md:752 는 hc 가 깔린 기계에서 `hc keys` 와 멈춘 세션에 억지로 보내기가 질문 창에 사람 답처럼 남는 우회 길이라고 적는다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "hc=$(sed -n 's/^end: //p' \"$RS\")"
    line: 97
    claim: "이 파일의 `hc` 는 head commit 의 셸 변수다. herdr-core 와 무관한 오탐이므로 herdr 갈림 목록에서 뺀다."
    touches: []
    decides: []
  - id: RC7
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "\"\"\"roadmap_status.py — 로드맵과 git 을 읽어 에픽별 단계 · 경고 · 정보를 낸다."
    line: 3
    claim: "에픽 단계를 계산하는 스크립트다. 입력은 로드맵 파일과 git 이다. `<로드맵 경로>` 는 기본 브랜치(origin/HEAD)에서 읽고, `--roadmap-file <파일>` 은 작업 트리에서 읽는다. 쓰는 것은 없다(읽기 전용, 네트워크 없음). git 은 show · rev-parse · log · diff · merge-base · cat-file · grep · ls-tree 만 부른다(GIT_ALLOWED). 출력은 기본 텍스트이고 `--json` 이면 JSON 하나다(보고의 `read_tree`, 블록마다 `read_tree`). 종료 코드는 0 이상 없음, 1 경고, 2 사용법, 3 검사 불가, 4 로드맵이 기본 브랜치에 아직 없음이다(3>4>1>0). 단계는 git 으로 알 수 있는 데까지만 센다. 구현 중·구현 끝은 계획 파일과 설계문서의 `## 구현 대조 — <계획 경로>` 절로 센다. 머지됨은 기계 상태의 PR 캐시로 판정하고, 캐시에 없으면 머지 커밋·소유자 머지 메시지·결정 기록의 머지 줄로 판정한다. PR 단계는 여기서 세지 않고 control_plane 이 PR 캐시로 덧씌운다. 단계 낱말(TASK_STATUS, 줄 67)은 대기·준비·설계 중·계획·구현 중·구현 끝·PR·머지됨·끝남과, team 형식의 진행 중·결과 받음이다."
    touches: []
    decides: []
  - id: RC8
    path: "plugins/spec-distill/scripts/conductor_state.py"
    anchor: "기계 상태는 이 기계에서만 뜻이 있는 것(PR 번호 캐시 · 실행 원장 위치 · 자원 · 살아 있는 agent · 작업 ... )만 담는다."
    line: 5
    claim: "저장 자리 하나. 지휘자 기계 상태 `machine.md` 는 이 기계에서만 뜻이 있는 것만 담는다(PR 번호 캐시, 살아 있는 agent, 작업, 에픽 PR 번호, 기다리는 질문, 아직 커밋하지 못한 기록). 경로는 `machine_path(state_root(), roadmap_rel)` 이고 로드맵의 레포 상대경로를 키로 한다. 읽기용 CLI 는 `conductor_state.py path|show --roadmap <…>` 이고 show 는 JSON 을 내며 깨졌으면 rc 3 이다. 쓰기는 원자 쓰기다. 이어 가기에 필요한 기록은 에픽 설계문서의 절(`## 판정`, `## 지휘 기록`, `## 구현 대조`)이 주인이다. 키가 로드맵의 레포 상대경로라 로드맵 하나가 한 레포에 있다는 전제다. 여러 레포를 아우르는 필드는 읽은 범위에서 찾지 못했다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "지휘자 상태 브랜치(`conductor/<로드맵 폴더 이름>`)의 이름 · 쓸 수 있는지 판정 · 읽기."
    line: 3
    claim: "다른 저장 자리. git 상태 브랜치 `conductor/<로드맵 폴더 이름>` 에 커밋을 쓴다(작업 폴더·index·HEAD 는 건드리지 않고 임시 index 위의 배관 명령으로 만든다). 올리기가 거절되면 받아 와 원격 끝 위에 다시 만든다. 규칙 사본 하위 명령(rules-add · rules-drop · rules-reset · rules-branch)과 confirm 도 이 모듈에 있다. conductor_status.py 의 NO_FETCH · FETCH_HINT 는 `git fetch origin 'refs/heads/conductor/*:…'` 를 안내한다. 이 브랜치가 여러 기계 사이의 공유 자리이고 remote 는 `origin` 하나다."
    touches: []
    decides: []
  - id: RC10
    path: "plugins/spec-distill/scripts/conductor_status.py"
    anchor: "STATUS_SECTIONS = (\"에픽\", \"열린 PR\", \"기다리는 질문\", \"작업\", \"안 올린 규칙 고침\")"
    line: 38
    claim: "현황판 STATUS 는 이 스크립트가 계산해 상태 브랜치에 쓰고 손으로 고치지 않는다. 꼴은 마크다운이다. 제목 `# STATUS — `, `- 로드맵: `, `- 계산: <시각> · 기준 커밋 <8자> · 지휘 세션 <8자>` 줄, 그리고 다섯 절이다. 재료는 `roadmap_status.py --json` 과 기계 상태다. 질문 본문·기계 이름·절대경로는 scrub 로 나가지 않는다(`<경로>` · `<기계>` 표식). 마지막 계산이 STALE_AFTER=3600 초보다 낡으면 달라진 것이 없어도 다시 쓰고, 같으면 「달라진 것이 없다 — 쓰지 않았다」 로 쓰지 않는다. 종료 코드는 0 · 1 · 2 사용법 · 3 읽기 불가 · 5 다른 세션의 표지다. 한 로드맵을 한 지휘 세션이 쥐는 구조다(OTHER_SESSION). 여러 서버를 직접 다루는 코드는 이 파일에서 찾지 못했다(`서버` · `ssh` 검색 0건)."
    touches: []
    decides: []
  - id: RC11
    path: "plugins/spec-distill/scripts/roadmap_model.py"
    anchor: "def parse_roadmap(text: str): — frontmatter type == roadmap, source_brief, `## 에픽`, `## 결정 기록`, `## 위험 번호표`"
    line: 386
    claim: "로드맵 문법을 정하는 파서다. frontmatter 는 `type: roadmap` 과 `source_brief` 가 필수다. `## 에픽` 절이 필수이고, `## 결정 기록` · `## 위험 번호표` 는 선택이다. 에픽 블록 머리는 `### <번호> — <이름>` 이고 `- <칸>: <값>` 줄과 하위 항목을 둔다. 블록 종류는 decision(완료 칸이 있음) · branch(묶음: 없음) · bundle 이고 종류별 필수 칸이 REQUIRED[kind], 금지 칸이 FORBIDDEN[kind] 에 있다. 의존 순환은 검사한다. 결정 기록 줄은 `- <블록> · <결정|머지> · <날짜> · 「원문」` 이다. 위험 번호표 줄은 `- K<n> — <원문>` 이다. 에픽 설계문서가 지휘자가 쓰고 상태 계산이 읽는 절은 `## 판정` (RULINGS_HEADING) · `## 지휘 기록` (RECORD_HEADING) · `## 구현 대조 — <계획 경로>` (IMPL_PREFIX) 이다(줄 31, 690~692). 이 문법 어디에도 도표 요구는 없다."
    touches: []
    decides: []
  - id: RC12
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "## 3. 분해안 표 / ## 5. 생성 / ## 진입 단계"
    line: 88
    claim: "로드맵 만들기 skill 의 절 구성은 진입 단계, 1 읽기, 2 나누기 전 확인, 3 분해안 표, 4 고치기·승인, 5 생성, 6 커밋, 7 PR과 머지·지휘자 줄, 되돌아가는 길이다. 산출물에 도표를 요구하는 줄은 찾지 못했다. 이 파일에 diagram · 도표 · 다이어그램 문자열은 없다."
    touches: []
    decides: []
  - id: RC13
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "## §1 팀 폴더 … §10 단계 계산 … ### 걸음표 … ## §15 브랜치 사이 흐름"
    line: 5
    claim: "team 형식 산출물의 정본 문법 문서다. §1 팀 폴더, §2 과제 폴더와 INTENT.md, §3 원자료, §4 sources.md, §5 결과 파일, §6 역할 문서, §7 RULES.md 와 HANDBOOK.md, §8 REVIEW.md, §9 시작 묶음, §10 단계 계산(사람 줄의 판정, 걸음표), §15 브랜치 사이 흐름이 있다. 시각 자료와 관련해 걸리는 것은 줄 88 의 「전체 그림에서 이 과제의 자리」 한 문장뿐이다. 이것은 INTENT.md 칸 이름이고 도표 요구가 아니다."
    touches: []
    decides: []
  - id: RC14
    path: "shared/tests/fixtures/ask-sites.tsv"
    anchor: "# 질문 자리 목록 — test_ask_recommendation.sh 가 읽는다."
    line: 1
    claim: "AskUserQuestion 자리를 모아 둔 목록이다. TSV 열은 경로 · 종류 · 앵커 · 끝 · 덮는 수 · 설명 수다. 종류는 꼬리 · 지시 · 비움 · 출처꼬리 · 언급 · 떼기다. 앵커는 그 파일에서 정확히 한 번 나오는 줄 안의 글자여야 한다. 덮는 수는 범위 안 AskUserQuestion 자리 수다. 설명 수를 채우면 선택지 설명마다 「얻음:」 · 「내줌:」 이 있는지 본다. 검사 장치는 shared/tests/test_ask_recommendation.sh 다. 이 파일을 읽는다는 것까지 읽었고 그 스크립트 본문은 읽지 않았다. 권장 표시 규칙은 첫 자리에 「(권장)」을 단다(conductor-dispatch.md:19 의 문구와 일치). context-build · roadmap-draft 같은 skill 이 행으로 올라 있다."
    touches: []
    decides: []
  - id: RC15
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "def cmd_gate_file(a) -> int: — \"전문 파일 — `<state-dir>/gate-r<라운드>.md` 를 쓴다\""
    line: 2751
    claim: "gate-file(전문 파일)을 만드는 장치다. 하위 명령 `docreview_state.py gate-file --state-dir <dir>` 가 `<state-dir>/gate-r<라운드>.md` 를 쓴다. 원장은 바꾸지 않는다. 「지금 게이트 글」 구역은 부를 때마다 render_gate 로 새로 쓰고, 「이 라운드의 지적 원문」 구역은 옛 파일의 글을 잇는다(없으면 originals_block 으로 새로 짓는다). 펜스가 덧붙인 「다른 채널의 경고」 구역은 다시 쓰면 사라진다. 마지막 경로 성분이 링크면 쓰지 않는다(gate_file_write_failed). 형제 모듈 docreview_ask.py 와 nofollow_write.py 가 없으면 멈춘다(ask_module_missing · writer_module_missing). 결과 JSON 은 {ok, path, shown, round} 이고 ask-material 이 `--gate-file-result` 로 받아 질문 글의 「전문」 줄을 만든다. 부르는 자리는 intent-sync / reviewing-brief / spec-review 의 SKILL.md(예: intent-sync/SKILL.md:773, reviewing-brief/SKILL.md:660, spec-review/SKILL.md:557)다. 셋 모두 `gf=$(… gate-file …)` 다음 `ask-material --gate-file-result \"$gf\"` 순서다."
    touches: []
    decides: []
  - id: RC16
    path: "shared/docreview/agents/doc-critic.md"
    anchor: "diagram|도표|다이어그램|그림 매치 — 본문의 해당 줄"
    claim: "grep 으로는 doc-critic.md 와 doc-critic-web.md 가 diagram 계열 단어로 잡혔다고 나왔다. 그런데 doc-critic.md 에 대한 개별 재검색(diagram · 도표 · 다이어그램)은 0건이었다. 그래서 매치는 「그림」 낱말일 수 있고, 도표 요구는 아니라고 읽는다. doc-critic-web.md 는 내용을 읽지 않았다. 이 주장은 확정하지 말고 본체가 V1 로 확인해야 한다."
    touches: []
    decides: []
  - id: RC17
    path: "plugins/quality-gates/CHANGELOG.md"
    anchor: "`diagram-facts.sh` · `render-terminal.py` 의 `diagram` · `accuracy-warnings` 하위명령 (줄 596) / README v1.5.0 Stop-hook ASCII 다이어그램 제거 (줄 5522)"
    line: 596
    claim: "레포의 도표 관련 흔적은 현재 plugins/·shared/ 의 skill·reference·스크립트에는 없고, 과거 CHANGELOG 와 docs/removed-tests.md 에만 남아 있다. 옛 quality-gates 가 diagram-facts.sh 와 ASCII 파이프라인 다이어그램을 만들었고 지금은 제거됐다. 현재 레포가 diagram-design 플러그인이나 외부 도표 도구를 참조하는 자리는 찾지 못했다. 검색 범위는 plugins/*/skills, plugins/*/references, shared, docs/*.md, 플러그인 manifest 이고, `diagram-design` 문자열 검색 결과는 CHANGELOG 와 removed-tests 문서 외에 없다."
    touches: []
    decides: []
unanswered: "읽지 못한 것. conductor_sync.py 의 구간별 동작 전체, check_deps.py, test_ask_recommendation.sh 본문, docreview_ask.py 의 gate_file_text 꼴, roadmap_model 의 REQUIRED/FORBIDDEN 상수 값, 여러 레포·여러 서버 지원은 읽은 범위에서 찾지 못했다. 원격 서버를 가리키는 말은 conductor_dispatch.md 에 있는지 확인하지 못했다. 그 위치는 grep 으로 서버·ssh 를 conductor_status.py 에서만 찾았다. 메모리에는 「원격 서버 스폰 위치」 가 사용자 원문에 있다고 적혀 있으나 레포 안에서 확인하지 못했다."

### 조사 3 — open-researcher · R1 · 묶음 1

조사 결과입니다. 설치본(이 기계의 ~/.config/herdr-app/AGENTS.md)에서 읽은 사실과 웹에서 읽은 사실을 따로 적었습니다.

읽은 곳과 못 읽은 곳
- 읽음: ~/.config/herdr-app/AGENTS.md 전체 1512줄. 앱이 시작할 때마다 다시 쓰는 파일이며, 그 안에 "matches your installed version" 이라는 취지의 문구가 있습니다.
- 읽음: ~/.config/herdr-app/update-notes-cache.md. 설치된 앱 판은 이 파일의 맨 위 항목에서 읽었습니다.
- 읽음: 같은 폴더의 mods/ 아래에 confirm · prompt · terminals-bar · terminals-pane · win98 이 있다는 것까지. 각 mod 의 소스 코드는 열지 않았습니다.
- 못 읽음: 홈 폴더의 .claude 아래 herdr-core skill 문서. Glob 에서 찾지 못했습니다(.claude/skills 와 .claude/plugins 의 herdr 이름 패턴 모두 0건).
- 못 읽음: `hc --skill` 과 `hc schema` 출력. Bash 도구가 없어 herdr 를 실행하지 못했고, 설치된 herdr-app 의 `--version` 도 확인하지 못했습니다.
- 못 읽음: herdr.dev/mods 의 뒷부분(113406자 중 100000자 이후). 깊이 있는 GitHub docs 중 docs/api.md 는 404 였습니다.

```yaml
evidence:
  - url: "file://~/.config/herdr-app/update-notes-cache.md"
    supports: both
    claim: "설치된 앱은 최소 0.1.20(2026-12-03)이다. 이 changelog 의 맨 위 항목이 0.1.20 이다. 0.1.x 번호대이며 1.0 이전이다. 0.1.19(2026-12-03)는 레이아웃을 새로 바꿨고 '상태 줄 삭제'를 담았다. 레이아웃 · mod 작성자용으로 터미널 행 읽기, 키 보내기, 에이전트 상태가 바뀐 때 보기 같은 기능을 더했다. 하루 사이에 판이 두 번 나왔다. 잦은 변화의 증거다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "0.1.20 (changelog 맨 위 항목. 앱 실제 판은 미실행이라 미확인)", latest: "웹에서 확인 못 함"}
    certainty: uncertain
  - url: "file://~/.config/herdr-app/AGENTS.md (줄 31-41, 1308-1392, 1488-1490)"
    supports: both
    claim: "(가) 설치본의 '할 수 있는 것 / 없는 것' 절이 직접 쓴 말: HTML · CSS · 웹뷰 · Node API · setTimeout 은 쓸 수 없다. mod 는 gpui-kit(GPUI 네이티브 GPU UI)을 JavaScript 로 기술하고 Rust 가 그린다. DOM 이 없다. 그릴 수 있는 것: div · flex · 스크롤 영역 · 가상 목록, TextView.markdown(id,text) 마크다운 렌더(.raw_html(false) 로 내장 HTML 은 글자 그대로 표시), EditorState+Editor 코드 뷰(마크다운 문법 색 포함), image('mods/<name>/x.svg') 전색 이미지와 svg() 단색 틴트, 터미널 블록 임베드, 터미널의 Kitty 그래픽, 팝업 · 대화상자 · 떠다니는 창(overlay), 네이티브 애니메이션(frames · loop · spin). 상호작용: on_click · 우클릭 · hover · 스크롤 · 키보드, 외부 파일 on_drop, drag_paths 로 파일을 터미널에 끌어 놓기, 창 단위 마우스 이동으로 직접 만든 끌어 옮기기(탭을 막대 밖으로 끌기), 패널 pane 끼리 끌어 바꾸기(앱 내장). 표 · 목록 전용 위젯은 문서에 없고 div 로 직접 짠다. 마크다운 표가 렌더되는지는 문서에 없어 미확인. 도표(Mermaid 등) 렌더 기능도 문서에 없다. SVG 는 파일 에셋으로 image() · svg() 에 넘기는 방식이다. 문자열로 만든 SVG 를 바로 그리는지는 미확인. mod 는 pane 으로 쪼개 터미널 옆에 둘 수 있다(pane.split {mod, props}, tab.new {mod, props}, 레이아웃 block, floating 서랍). '마크다운 뷰어 · 보드 · git 패널' 이 pane mod 의 예로 문서에 나온다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(0.1.20 이상으로 보임)", latest: "웹 문서와 큰 어긋남 없음(웹은 판 번호 미표기)"}
    certainty: confirmed
  - url: "file://~/.config/herdr-app/AGENTS.md (줄 160-180, 1394-1425, 1492-1503)"
    supports: both
    claim: "(나) 설치본 기준. mod 안에서 읽는 실시간 자료: spaces()(tabs · status · name · folder · machine · branch), machines()(name, loading/ready/unavailable), agents()(status · app · space · tab · pinned · focused · since), terminals()(코어의 모든 터미널, 하위 에이전트는 parent 필드), panes(), focused(), layout(), theme() 등. 에이전트 상태 값은 working · blocked · idle · done 넷이며, 에이전트가 OSC 7501 로 보고한다. 공간 · 탭의 상태는 가장 급한 것(blocked > done > working > idle). 바뀜은 render 가 Herdr 라이브 데이터 변화 때 자동으로 다시 불리는 방식이다(구독 API 라기보다 재그리기). 셸 쪽: `herdr-app ls`(공간 · 탭 · 터미널 목록), `herdr-app status`(레이아웃 · 포커스 · 오류 등), `herdr-app commands`, `herdr-app do <command>`(JSON 이나 {error} 출력), `hc ls --json`, `hc read`, `hc run --json`, `hc label`, `hc send`, `hc wait`. `herdr-app ls` · `status` 의 출력 필드 목록은 문서에 없다(문서가 말하지 않음). 기계가 읽는 변화 스트림은 설치본 AGENTS.md 에 없고, 웹 쪽 hc 문서에만 `hc events` · `hc schema` 가 나온다(아래 항목)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본", latest: "웹: hc 문서에 events · schema 언급"}
    certainty: confirmed
  - url: "file://~/.config/herdr-app/AGENTS.md (줄 98-160, 776-790, 898-912, 1444-1473)"
    supports: both
    claim: "(다) 원격 머신, 설치본 기준. SSH 로 연결한 머신에 공간(space)을 열고 그 탭 · 분할도 그 머신에 둔다. 사이드바에서 머신별로 묶는다. space.new {machine}, hc run --on <machine>, hc exec --on <machine>, hc machine ls/login. 임시 머신(--temp)은 목록에서 빠진다. 한계: writeTextFile · pickFolder · pickFiles · watchFolder 는 '여기(로컬)만'. readTextFile 과 exec 는 on: 머신으로 원격 가능(exec timeout 기본 30초, 최대 10분). 원격 폴더는 watch 대신 폴링. 로컬 폴더를 원격 터미널로 끌어 놓으면 파일은 복사되지만 로컬 폴더 · 원격 경로를 다른 머신으로 끌면 거부된다. 코어가 0.1.13 미만이면 자식 종료 규칙이 다르다. 리눅스 서버는 로그아웃 시 프로그램이 멈출 수 있어(linger) 경고가 뜬다. 비밀번호 · 새 호스트 키가 필요한 머신은 사용자 터미널에서 따로 설정해야 한다. 같은 머신의 레이아웃 문서는 '가장 늦게 받아들여진 것이 이긴다'(병합 없음)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본", latest: "웹 herdr.dev 도 SSH 로 닿는 어떤 머신이든 추가 가능하다고 함"}
    certainty: confirmed
  - url: "file://~/.config/herdr-app/AGENTS.md (줄 657-690, 1488)"
    supports: both
    claim: "(마) 권한 모델, 설치본 기준. '권한 모델 없음': 'Mods are trusted code: commands and network access (including fetch) are unrestricted.' exec 는 사용자의 실제 환경으로 돈다. fs/promises 는 홈 읽기 · ~/.config/herdr-app 아래 쓰기. 남이 만든 mod 를 설치할 때는 에이전트가 모든 파일을 먼저 읽고, 네트워크 · 프로그램 실행(exec, hc) · 자기 폴더 밖 파일 읽기를 하는지 사용자에게 알리라고 안내한다. 공유 mod 는 herdr.dev/mods 와 GitHub 레포(토픽 herdr-mod)에서 오며 RECIPE.md(처음부터 만드는 지시서)와 preview.png 가 붙는다. `herdr-app check` 는 보안 검사가 아니다(렌더 확인용)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본", latest: "웹 docs/security.md 와 일치"}
    certainty: confirmed
  - url: "https://herdr.dev"
    supports: both
    claim: "herdr.dev 첫 화면: 코딩 에이전트를 돌리는 네이티브 앱. 에이전트는 herdr-core(내 기계의 작은 서버)에서 돌아 앱을 닫아도 계속 간다. 라이선스 Apache 2.0(앱 · herdr-core · TUI). mod 576개 · 레이아웃 312개 목록. 판 번호는 이 페이지에 없다. 모바일 앱(iPhone · iPad · Android)과 Tailscale 지원을 말한다. hc 로 에이전트가 보조 에이전트를 띄우고(hc run --bg), 메시지(hc send)를 보내고, 머신을 추가(hc machine add)한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본 0.1.20 이상", latest: "웹에서 판 번호 확인 못 함"}
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-app"
    supports: both
    claim: "(바) 앱 레포 README: Apache-2.0, master 에 커밋 725개, 열린 이슈 663 · 열린 PR 336(활발히 유지됨. 마지막 커밋 날짜는 페이지에 없음). 안정 단계 표기는 없다. GitHub Releases 탭은 비어 있다(배포는 releases.herdr.dev 로 하는 것으로 보임, 확인은 못 함). 'Mods are small JavaScript programs that draw its panels, menus and dialogs.' '\"Mods are trusted code, not sandboxed extensions.\"' 소스 빌드는 자동 갱신이 없다. mod API 안정성 약속: docs/mods.md 에 호환성 · 폐기 정책이 없고 API 는 설치한 판에 묶인다고만 한다(herdr.d.ts · gpui-kit.d.ts 가 그 판의 전체 API). 판 번호가 0.1.x 이고 하루에 두 판이 나온 점과 함께 보면 API 가 바뀔 수 있다는 것까지가 확인된 사실이다. 번호 체계로 '불안정' 이라고 단정하지는 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "0.1.20 (설치 changelog)", latest: "웹에서 확인 못 함"}
    certainty: uncertain
  - url: "https://github.com/herdrdev/herdr-app/blob/master/docs/mods.md"
    supports: both
    claim: "mod 문서: 세밀한 권한 모델 없음. mod 는 프로그램을 실행하고 파일을 읽고 네트워크를 쓸 수 있다. 'Only install code you trust.' 안정성 · 호환 약속과 폐기 정책은 적혀 있지 않다. 번들 레이아웃 · mod 는 시작 때 갱신되고 개인 사본은 갱신되지 않는다(복제 후 편집)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-app/blob/master/docs/security.md"
    supports: both
    claim: "(마) 알려진 보안 주의, 웹 최신 docs. 샌드박스 없음. 쓰기 제한(앱 홈)은 'not a security boundary'(exec 로 우회 가능). 프로그램이나 네트워크 요청마다 묻는 권한 창이 없다. mod 의 네트워크 요청은 텔레메트리를 꺼도 계속된다. 앱 홈(~/.config/herdr-app)에 mod 데이터가 암호화 없이 저장될 수 있다. 앱이 홈에 로컬 제어 소켓을 두어 그 홈에 닿으면 창과 명령을 조종할 수 있다. 업데이트는 같은 서비스의 SHA-256 체크섬으로 확인하며 별도 서명 검증은 없다. 서명 자격이 없으면 패키지가 미서명이거나 ad hoc 서명일 수 있다. 원격 연결은 코어를 통한 SSH 다. 앱 홈을 지워도 코어가 멈추거나 데이터가 지워지지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev/core/"
    supports: both
    claim: "(나) hc 웹 문서: `hc ls` · `hc read --lines n` · `hc send` · `hc wait` · `hc run --bg` · `hc machine add user@host` · `hc run --on <machine>` · `hc update` · `hc --skill`, 그리고 `hc schema` 가 'API 를 OpenRPC 로, 라이브 갱신을 위한 스트림과 이벤트까지' 출력한다고 한다. herdr-core 레포는 `hc events` 로 바뀜을 따르고 `hc get <terminal>` 로 스냅샷을 본다고 하며 JSON Schema 를 쓴다고 한다. ls --json 의 필드 목록 · events 스트림의 모양 · 원격 머신 한계는 이 웹 페이지들에 없다. 결국 `hc schema` 실행 결과와 herdr-core 의 API 문서(404 였음)를 봐야 한다. 이 조사에서는 그 둘을 열지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://github.com/herdrdev/herdr-core"
    supports: both
    claim: "herdr-core 레포: Apache-2.0, README 에 API 호환 · 안정성 약속 없음, Releases 비어 있음. hc events · hc get · hc schema(OpenRPC + JSON Schema) 를 안내하고 Machines 문서(SSH · 사용자 연결 · 원격 파일 · 재연결)를 링크한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://herdr.dev/mods/"
    supports: both
    claim: "(라) 공개 mod 마켓 herdr.dev/mods 는 있다. 앞 100000자 안에서 이름으로 읽힌 것(대부분 이름만 있고 설명이 없어 용도는 제목에서 짐작): 칸반 · 보드류 — Kanban(dougcunha), Board(jkuepker), Board(herdrdev, 공식 레이아웃), The Crew Board(vib-z), Dynamic Board(Isitea), Agent board(billkiddo), Agent Board(JacobAtchley), Agent Board(Jameson13B), Herdboard(TJbarros). 대시보드 · 모니터 — Mission Control(CiprianSpiridon), Control Tower(lcalmsky), Cockpit(quaresc), Insights(GaganSD), Machines Monitor(fitzgpt), Herdr Main + Usage(plutotw, 상태 줄에 Claude · Codex 남은 한도), Usage limits(nozikov), Vitals(mrolafsson). 작업 현황 — OpenSpec(AshMcConnell, 활성 변경마다 진행 막대와 완료/전체 작업 수 표시), Triage(sgomez), Tasks(mbaljeetsingh), Task-first Herdr(amantibrewal310). 마크다운 뷰어 — herdr-md(ryanthedev), Markdown panel(jlopezlira). 파일 · 문서 보기 — File Preview(bborrero14), Preview Plus(linziyanleo). 도표(Mermaid 등) 보기는 읽은 범위에서 없음. 뒤 13406자와 각 항목의 실제 코드는 안 읽었으므로 '없음' 이 아니라 '읽은 범위에 없음' 이다. 각 mod 가 지금 0.1.20 에서 도는지, 스스로 상태를 어떻게 읽는지도 미확인."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://vibekanban.com/shutdown"
    supports: alternative
    claim: "(사) 선례 하나: 여러 코딩 에이전트를 칸반으로 보이던 Vibe Kanban 의 회사(Bloop)가 2026-04-10 에 종료를 알렸고, 호스팅 서비스를 단계적으로 내려 완전 로컬 구조로 옮긴다고 했다(이슈 · 댓글 · 프로젝트 · 조직 기능 제거). 프로젝트는 오픈소스 커뮤니티 유지로 이어진다고 한다. 검색 결과 요약에서 읽은 것이라 원문 페이지는 직접 열지 않았다. 한계로 거론된 것(2차 출처): 에이전트마다 먼저 설치 · 인증해야 함, 에이전트 자격증명과 worktree 셸 접근을 민감하게 다뤄야 함, 리뷰 능력이 없는 사람이나 가끔 쓰는 사람에겐 맞지 않는다는 평(sspai.com). 칸반이 에이전트 병렬 현황 선례로 있었다는 것까지만 확인되고, 한계가 칸반 형식 때문인지는 이 근거로 가를 수 없다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
repo_claims: []
unanswered: "미확인: 설치된 herdr-app 의 실제 판 번호(실행 불가), 홈 .claude 아래 herdr-core skill 문서(없음), hc schema · hc events · ls --json 의 필드와 스트림 모양, 원격 머신 한계 전반(Machines 문서 미열람), mod 마켓 뒷부분과 각 mod 의 코드, 마크다운 표 렌더 여부 · 문자열 SVG 직접 그리기 가능 여부, 도표 보기 mod 의 유무(읽은 범위에는 없음), 칸반류 선례(Claude Squad · Conductor 등)의 한계는 Vibe Kanban 하나만 조사. 레포(devbrew) 안에는 herdr 관련 조사 대상 구현이 없어 repo_claims 는 비움."
```

한 가지 짚습니다. 설치본 문서가 직접 쓴 "HTML · CSS · 웹뷰를 쓸 수 없다" 는 문장이 (가) 의 핵심 사실입니다. 이 레포의 artifact-dashboard 가 HTML 을 그리는 방식이라면 herdr 패널에는 그대로 올릴 수 없다는 뜻입니다. 이 해석은 판단이므로 본체가 정하십시오.

### 조사 4 — orchestrator · R1 · 묶음 2

본체가 직접 읽은 것이다(조사 호출 수에 세지 않는다).

- 설치본 `~/.config/herdr-app/AGENTS.md`(1511줄) — 39행 「You can't: use HTML, CSS, a web view, Node APIs or `setTimeout`」 · 47행 「There's no DOM: the script describes, Rust draws」 · 135–136행 「A **pane** is a terminal on screen, or a **mod** beside them (a markdown viewer, a board, a git panel)」 · 161–163행 상태 넷(working · blocked · idle · done)과 급한 순서 · 659–665행 공유 자리(herdr.dev/layouts · herdr.dev/mods, `RECIPE.md` 와 `preview.png`) · 1153행 `image("mods/<name>/logo.svg")` · `svg(...)` · 1366–1367행 `TextView.markdown(id, text)` 와 `.raw_html(false)` · 1488행 「Mods are trusted code: commands and network access (including `fetch`) are unrestricted.」
- 설치본 `~/.config/herdr-app/mods/` — 폴더 24개(agents · changes · confirm · files · help · machine-add · menu · new-menu · pane · peek · picker · prompt · sheet-pane · sheet-side · sheet-tabs · spaces · tabs · terminals-bar · terminals-pane · toast · win98 · workspace-chrome · workspace-status · worktree).
- 설치본 `update-notes-cache.md` 맨 위 항목 — `[0.1.20] - 2026-12-03`.
- `hc --version` — `hc 0.1.23`. 이 세션의 `HC_TERMINAL_ID` 는 값이 있다(hc 터미널 안이다).
- `hc ls --json` — 최상위 키 `hidden_finished` · `terminals`, 터미널 키 `address` · `agent` · `cwd` · `name` · `parent` · `state` · `status` · `turn` · `where`. 지금 보인 값은 state `live`, status `done` · `working`.
- `hc events --help` — 「Follow fact changes as they happen (one JSON line each when piped)」, 거르기 `--terminal` · `--children-of` · `--label <K=V>` · `--doc <NAME>`.
- `hc get --help` — 터미널 하나를 보임(`--json`). `hc schema` — JSON 한 덩어리(`components.schemas` …). `hc machine ls` — `{"machines":[]}`(이 기계에 등록된 다른 머신 없음).
- `plugins/spec-distill/references/conductor-dispatch.md` 98행 — 「다른 서버에서 띄우는 자리는 이 절이 다루지 않는다.」
- 공개 갤러리 `https://herdr.dev/mods/` — web-fetch 로 읽음. 113,406자 가운데 앞 39,968자만 글자 그대로 받았고 나머지는 요약이라 쓰지 않는다. 글자 그대로 받은 부분의 항목(제목 | 만든 이 | 별): Kanban | dougcunha | ★ 1 · Board | jkuepker | ★ 10 · Mission Control | CiprianSpiridon | ★ 7 · Control Tower | lcalmsky | ★ 1 · Cockpit | quaresc | ★ 26 · Personal Cockpit | rafael-adcp | ★ 1 · Triage | sgomez | ★ 9 · The Crew Board | vib-z | ★ 4 · Dynamic Board | Isitea · Agent Board | billkiddo · Agent Board | JacobAtchley · Agent Board | Jameson13B · Herdboard | TJbarros | ★ 1 · File Preview | bborrero14 | ★ 2 · Herdr Main + Usage | plutotw(설명에 Markdown 을 그리는 Files 패널). 카드에 설명 · 저장소 주소 · 설치 수 · 고친 날짜 · 공식 표시는 없다. 맨 위 카드는 「Herdr + skillshare」 runkids ★ 2994.

### 다른 세션이 넘긴 글 — model-routing 세션(feature/model-routing) · 2026-12-06

이 세션의 사용자가 친 글이 아니다 — 사용자 발화로 세지 않는다. 범위에 넣을지는 OQ4 로 묻는다.

> 대시보드(herdr mod)에 모델 · 추론 강도를 보이고 사람이 「가장 센 모델」을 설정으로 바꾸게 해 달라는 사용자 요구를 전합니다 — model-routing 세션(feature/model-routing)에서 보냅니다.
>
> 사용자 원문(2026-12-06): 「이거 모델이나 effort들도 mod에서 보이려나 옆세션이 대시보드를 만들고 있거든 거기에 전달하자 가장쎈이 뭐인지 정할 수 있게 그리고 설정을 바꾼다면 사람이 바꿀 수 있겠지 전체적으로 config driven으로」
>
> model-routing 쪽에서 지금까지 정해진 것(컨텍스트 쌓기 중 — 설계 전이라 키 이름 · 파일 자리는 아직 없음):
> - devbrew 의 모델 고르기는 superpowers 「Model Selection」 을 따르고, Fable 은 하위 agent · 담당자 세션으로 부르지 않는다.
> - 지휘 세션은 사용자가 고르고(대개 Fable), 담당자 세션은 Opus. 가장 센 자리(설계 · 마지막 전체 리뷰)도 Opus.
> - 추론 강도는 모든 자리 high.
> - 「한 곳의 표」 하나가 자리마다 쓰는 모델 · 추론 강도와 그 값을 실어 나르는 장치를 적는다. 판정 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)는 스크립트가 읽는 설정 값으로 정하고 레포가 덮어쓸 수 있다. codex 는 사용자 · 프로젝트 codex 설정을 따른다.
> - 사용자는 전체를 config driven 으로 원한다 — 사람이 설정 파일을 바꾸면 반영되고, 대시보드는 그 값을 보여 주고 「가장 센」 이 무엇인지 정하게 하는 자리.
>
> 부탁: 대시보드 설계에 「모델 · 추론 강도 현황(자리별) + 가장 센 모델 설정」 칸을 받아 둘 자리가 있는지 고려해 주세요. model-routing 설계가 설정 파일의 자리와 키 모양을 정하면 다시 알리겠습니다. 이 메시지에 답할 필요는 없습니다.

## R1

### 지금 이해
(경로 a — 묻기 전에 찾았다) 요청 정리의 herdr 사실은 대부분 맞았고 하나가 틀렸다 — 공개 갤러리에 칸반 · 보드 mod 가 여럿 있다. 레포에서 herdr 유무로 갈라지는 길은 지휘의 계획 · 구현 담당자 한 계열뿐이고, 리뷰어와 품질 게이트 담당자는 herdr 가 있어도 하위 agent 로 돈다. 조사 셋(다룰 차원 제안 · 레포 · herdr 와 바깥)은 서로 기대지 않아 함께 띄웠다. 조사 1 의 제안 여섯에서 첫째와 여섯째를 합쳐 derived 차원 다섯을 올리고, 레포 주장이 나왔으므로 internal_research 를 올렸다.

- 확인 RC1 — 확인 — plugins/spec-distill/dependencies.md#«## 권장 도구» — herdr-core 는 표 밖 산문 절의 권장 의존이고 없으면 하위 agent 길, 판은 재지 않는다(적힌 판 hc 0.1.21)
- 확인 RC2 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#«hc 가 있다는 것» — 세션 길의 조건은 둘(`$HC_TERMINAL_ID` 와 `hc` 명령)이고 하나라도 없으면 한 줄 알리고 하위 agent 로 간다. 같은 절의 표에서 리뷰어 · 품질 게이트 담당자는 hc 가 있어도 하위 agent 다(「agent 정의의 `tools:` 가 쓰기를 막는다」)
- 확인 RC3 — 확인 — plugins/spec-distill/tests/test_team_docs.py#SessionWorkerDocs — 「없으면 계획 · 구현 담당자는 하위 agent 로 돈다」 · 「하위 agent 길」 · 「hc 0.1.21」 을 시험이 고정한다. tests/test_epic_conductor_skill.sh 256행도 skill 설명의 같은 문구를 고정한다
- 확인 RC4 — 확인 — plugins/spec-distill/scripts/conductor_sync.py#seg_workers — hc 가 PATH 에 없으면 한 줄 내고 지나가고, 있으면 `hc ls --json --all` 의 state(live · finished)와 parent 로 담당자를 가른다
- 확인 RC5 — 확인 — plugins/spec-distill/README.md#«**herdr-core** (외부, 권장)» — 없으면 하위 agent, 설치를 요구하지 않음, 문법은 매번 `hc --skill` 에서. skills/epic-conductor/SKILL.md 6행의 설명도 같은 갈림을 적는다
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#TASK_STATUS — 에픽 단계는 로드맵과 git 에서 계산하고(읽기만 · 네트워크 없음) 텍스트나 `--json` 으로 낸다. 단계 낱말은 열하나다
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/control_plane.py#cache_file — 한 화면 지도(`show`)와 상태줄이 있고 캐시는 git 공용 폴더의 `devbrew/control-plane.json` 이다. JSON 을 내보내는 부명령은 없다
- 확인 RC8 — 확인 — plugins/spec-distill/scripts/conductor_state.py#docstring — 기계 상태 `machine.md` 는 이 기계에서만 뜻이 있는 것을 담고 키는 로드맵의 레포 상대경로다. `show` 는 JSON 을 낸다
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#docstring — 상태 브랜치 `conductor/<로드맵 폴더 이름>` 에 커밋으로 쓰고 올린다
- 확인 RC10 — 확인 — plugins/spec-distill/scripts/conductor_status.py#STATUS_SECTIONS — 현황(STATUS)은 계산해 상태 브랜치에 쓰는 마크다운이고 절은 다섯(에픽 · 열린 PR · 기다리는 질문 · 작업 · 안 올린 규칙 고침)이다
- 확인 RC11 — 확인 — plugins/spec-distill/scripts/roadmap_model.py#parse_roadmap — 로드맵 문법(frontmatter `type: roadmap` · `source_brief`)을 정하는 파서다
- 확인 RC12 — 확인 — plugins/spec-distill/references/docreview-profiles/design-doc.md#«층 1 — 큰 그림 정합» — 프로필 셋과 템플릿에 도표를 요구하는 줄이 없다(도표 · diagram · SVG · 다이어그램 0건, 「그림」 4건은 「큰 그림」 이라는 낱말). `diagram-design` 문자열은 이번 의도 폴더 파일 셋에만 있다
- 확인 RC13 — 확인 — shared/tests/fixtures/ask-sites.tsv#«# 질문 자리 목록» — 질문 자리를 모은 표이고 `test_ask_recommendation.sh` 가 읽는다
- 확인 RC14 — 확인 — shared/docreview/scripts/docreview_state.py#cmd_gate_file — 전문 파일 `gate-r<라운드>.md` 를 쓴다. 질문 글의 「전문: 」 줄은 docreview_ask.py 의 `FULL_TEXT_HEAD` 다
- 확인 RC15 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#«어디서 일할지는 띄울 때 정한다» — 「다른 서버에서 띄우는 자리는 이 절이 다루지 않는다」(본체 직접)
- 확인 RC16 — 반증 — shared/docreview/agents/doc-critic.md#본문 — 그 자리에는 도표 · diagram · 다이어그램 낱말이 없고(doc-critic-web.md 도 0건) 주장은 「도표류 낱말로 잡혔다」 였다
- 확인 RC17 — 미확인 — plugins/quality-gates/skills/quality-pipeline/references/differential-test.md#«hc=» — herdr 와 무관한 셸 변수라는 주장인데 그 줄을 읽지 않았다(지금 열린 결정에 닿지 않는다)
- 확인 RC18 — 미확인 — plugins/spec-distill/references/team-files.md#«§1 팀 폴더» — 절 구성 주장 가운데 752행(`hc keys` 가 질문 창의 우회 길)만 읽었다

herdr · 바깥(본체가 설치본과 조회 명령으로 한 번 더 확인 — 원문은 `### 조사 4`):
- 확인 — 패널은 HTML · CSS · 웹뷰를 못 쓴다(설치본 39행)
- 확인 — 마크다운을 그리고 SVG · 이미지는 mod 폴더의 파일로 싣는다(설치본 1366행 · 1153행). 문자열로 만든 SVG 를 바로 그리는지 · 마크다운 표 · Mermaid 류 도표는 확인 못 함
- 확인 — mod 를 터미널 옆 칸으로 둘 수 있고 문서가 그 예로 「a markdown viewer, a board, a git panel」 을 든다(설치본 135–136행)
- 확인 — 상태를 기계가 읽는 꼴로 낸다: `hc ls --json`(터미널마다 address · agent · cwd · name · parent · state · status · turn · where) · `hc events`(바뀔 때마다 JSON 한 줄, 라벨로 거름) · `hc schema`. 에이전트 상태 값은 넷(working · blocked · idle · done)이다
- 확인 — mod 는 권한 제한 없이 도는 코드다(설치본 1488행)
- 확인 — 깔린 hc 는 0.1.23 이고 레포에 적힌 판은 0.1.21 이다. 앱 변경 기록의 맨 위는 0.1.20(2026-12-03)이다. 이 세션은 hc 터미널 안에서 돈다
- 반증 — 요청 정리의 「칸반 기성품이 없다 · mod 25개」: 25개쯤인 것은 앱에 딸려 오는 mod 이고(설치본 폴더 24개), 공개 갤러리(herdr.dev/mods)에는 Kanban · Board · Agent Board 셋 · The Crew Board · Dynamic Board · Herdboard · Mission Control · Control Tower · Cockpit · Triage 가 있다. 카드에 설명이 없고 별은 1–26 이며 코드는 읽지 않았다
- 확인 못 함 — 갤러리 전체 수(조사 3 은 mod 576개라 함) · 목록 뒷부분 · 원격 머신의 실제 동작(이 기계에 등록된 머신 0) · herdr 밖 칸반 선례의 한계(2차 자료 하나)

조사 호출 3/60 · 이 라운드 본체 직접 3
사실로 보고 직접 답한 질문 4개 — 패널이 HTML 을 그리나 · 못 그린다 / 상태를 기계가 읽는 꼴로 내나 · 낸다 / 칸반 기성품이 없나 · 공개 갤러리에 있다 / herdr 유무로 갈라지는 자리는 어디인가 · 지휘의 계획과 구현 담당자 길
밀린 질문 3개 — 단위 모델(서버 · 레포를 무엇에 대응시킬지) · 도표 요구를 둘 자리 · herdr 없이 쓰던 소비자가 넘어가는 길

### 다음 결정
OQ1: herdr 공개 갤러리의 칸반 · 보드 mod 후보를 어떻게 다룰까 · 추천: 후보부터 살펴본다
OQ2: herdr 필수로 바꿀 때 하위 agent 로 도는 일을 어디까지 세션으로 옮길까 · 추천: 담당자 길만
OQ3: 레포에서 확인한 사실을 결과물의 근거로 실을까 · 추천: 싣는다
OQ4: 옆 세션이 전한 모델 · 추론 강도 표시 요구를 이 일의 범위에 넣을까 · 추천: 범위에 넣는다

### 질문
(경로 b — 판단. OQ1 은 외부 근거 처분이다. 넷은 서로 기대지 않아 한 번에 묻는다)

OQ1 — herdr 공개 갤러리에 칸반 · 보드 mod 가 여럿 있습니다(요청 정리의 「기성품이 없다」 는 틀렸습니다). 어떻게 다룰까요?
- 「후보부터 살펴본다 (권장)」 — 얻음: 맞는 것이 있으면 그 위에서 지어 일이 준다 · 내줌: 조사가 한 번 더 들고 맞는 것이 없으면 그만큼 늦는다
- 「참고만 하고 새로 만든다」 — 얻음: devbrew 의 로드맵 · 에픽 단위에 맞춘 화면을 바로 설계한다 · 내줌: 이미 있는 것을 다시 지을 수 있다
- 「설계 때 정한다」 — 얻음: 지금 조사 없이 다음으로 간다 · 내줌: 설계가 후보 정보 없이 시작한다

OQ2 — 지금 herdr 가 없을 때의 대체 길은 계획 · 구현 담당자뿐이고, 리뷰어 · 품질 게이트 담당자는 herdr 가 있어도 하위 agent 로 돕니다(쓰기를 막는 장치가 거기 있습니다). herdr 필수로 바꿀 때 어디까지 세션으로 옮길까요?
- 「담당자 길만 (권장)」 — 얻음: 리뷰어의 쓰기 금지 장치를 그대로 둔다 · 내줌: 리뷰어 · 게이트 일은 하위 agent 로 남아 길이 하나로 합쳐지지 않는다
- 「리뷰어까지 전부」 — 얻음: 도는 일이 모두 herdr 터미널로 보이고 길이 하나가 된다 · 내줌: 세션에서 쓰기를 막는 방법을 새로 찾아야 하고 못 찾으면 리뷰어가 파일을 고칠 수 있다
- 「더 알아보고 정한다」 — 얻음: 세션에서 쓰기를 막을 수 있는지 확인한 뒤 고른다 · 내줌: 이 결정이 한 라운드 밀린다

OQ3 — 레포에서 직접 확인한 사실 18건(맞음 15 · 틀림 1 · 확인 못 함 2)을 결과물의 근거로 실을까요?
- 「싣는다 (권장)」 — 얻음: 다음 단계가 확인된 레포 사실 위에서 시작한다 · 내줌: 제가 잘못 읽은 것이 있으면 설계까지 따라간다
- 「더 볼 곳이 있다」 — 얻음: 빠진 자리를 지금 채운다 · 내줌: 볼 곳을 적어 주셔야 하고 한 라운드가 더 든다

OQ4 — 옆 세션(model-routing)이 「대시보드에 자리별 모델 · 추론 강도를 보이고 가장 센 모델을 설정으로 바꾸게」 해 달라는 요구를 전해 왔습니다. 이 일의 범위에 넣을까요?
- 「범위에 넣는다 (권장)」 — 얻음: 대시보드가 모델 · 추론 강도 칸을 처음부터 갖는다 · 내줌: 저쪽 설정 파일 모양이 정해져야 해서 그 갈래는 순서가 뒤로 간다
- 「꽂을 자리만 남긴다」 — 얻음: 지금 범위는 그대로이고 나중에 칸을 더할 수 있게 둔다 · 내줌: 그 칸은 이 일 밖이 되어 따로 챙겨야 한다
- 「넣지 않는다」 — 얻음: 범위가 늘지 않는다 · 내줌: 모델 · 추론 강도는 대시보드에서 보이지 않는다

### 답
→ S2 (OQ1 · 고름) 「후보부터 살펴본다」
→ S3 (OQ2 · 고름) 「더 알아보고 정한다」
→ S4 (OQ3 · 고름) 「싣는다」
→ S5 (OQ4 · 고름) 「범위에 넣는다」

### 조사 7 — open-researcher · R2 · 묶음 3

```yaml
evidence:
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: current
    claim: "(가) 문서 원문: `claude --agent code-reviewer` 는 «main thread itself takes on that subagent's tool restrictions and model» 로 세션을 시작한다. 이 agent 의 시스템 프롬프트는 기본 프롬프트를 통째로 대체한다(빈 프롬프트가 아닐 때). 프로젝트 기본은 settings 의 `agent` 키이고 CLI 플래그가 이긴다. `tools` 는 «Inherits every tool available to subagents if omitted»; `disallowedTools` 를 먼저 적용한 뒤 `tools` 를 남은 풀에서 푼다(둘 다 적힌 도구는 제거). 항목이 하나도 도구로 풀리지 않으면 하위 agent 가 대개 «fails to launch»."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337 (주문이 준 설치본 판; 레포 잠금 파일에는 없음)", latest: "2.1.337 (변경 기록 최상단 항목 — 아래 별도 항목)"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: current
    claim: "(가) 플러그인 agent: 문서는 «For a plugin-provided subagent, you can pass only the agent name and Claude Code finds it: claude --agent security-reviewer», 이름이 겹치면 `claude --agent my-plugin:security-reviewer` 로 범위 이름을 쓴다고 적는다. 이름에 `:` 는 플러그인 범위 식별자용으로 예약. 플러그인 agent 는 `hooks`, `mcpServers`, `permissionMode` 머리말이 «For security reasons» 무시된다고 적는다. `tools` · `disallowedTools` 가 플러그인 agent 에서 무시된다는 말은 없다(= 적용된다고 읽히나 문서가 명시하지는 않음). `--agent` 로 플러그인 agent 를 띄웠을 때 `tools` 가 적용되는지를 직접 보인 예는 못 찾았다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: both
    claim: "(가)(나) 문서 예시 code-reviewer 는 `tools: Read, Grep, Glob, Bash` 이고 문서가 «It can change files through Bash» 라고 직접 적는다. Bash 를 주면 파일 쓰기가 열린다는 뜻이다. DB 검증 예시는 `tools` 만으로는 부족할 때 PreToolUse hook 을 쓰라고 하며, 그 hook 을 «a backstop» 이라 부른다(프롬프트가 거절을 지시하고 hook 은 보조). `--agent` 에서 `Agent(agent_type)` 구문은 «when an agent runs as the main thread with claude --agent» 일 때만 하위 agent 생성을 제한한다. `--agent` 세션에서는 agent 의 `autoCompactWindow` 가 효과 없음(세션 수준 설정은 따로)."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/cli-reference"
    supports: current
    claim: "(나) 플래그 표 원문. `--tools`: «Restrict which built-in tools Claude can use. Use \"\" to disable all, \"default\" for the default set, or tool names like \"Bash,Edit,Read\». «The flag doesn't affect MCP tools; to deny those too, use --disallowedTools \"mcp__*\"». `--allowedTools`: «Tools that execute without prompting for permission … To restrict which tools are available, use --tools instead» (= 허용 목록이지 제한이 아니다). `--disallowedTools`: 벌거벗은 도구 이름은 도구를 Claude 의 컨텍스트에서 «removes»; `\"*\"` 는 모든 도구, `\"mcp__*\"` 는 모든 MCP 도구를 제거. `Bash(rm *)` 같은 범위 규칙은 도구를 남기고 «as written» 맞는 호출만 거부. `--agent`: «Specify an agent for the current session (overrides the agent setting)»."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/cli-reference"
    supports: current
    claim: "(다)(바) `--permission-mode` 는 default · acceptEdits · plan · auto · dontAsk · bypassPermissions 를 받고 settings 의 `defaultMode` 를 덮는다. `--restricted`(v2.1.248 이상, '평가 하니스용'): WebFetch 와 명령·코드를 돌리는 내장 도구를 제거하고, 내장 파일 도구를 작업 디렉터리로 가두고, managed settings 와 `--settings` 만 읽고, bypassPermissions 를 거부한다. 단 «Hooks, plugins, and MCP servers you pass with flags can still run commands». 이름 오래된 도구나 맨 `*` 때문에 `--allowedTools`/`--tools` 로 시작이 멎던 것을 2.1.337 에서 고쳤다는 변경 기록 항목이 있다. `--dangerously-skip-permissions` = `--permission-mode bypassPermissions`."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/permission-modes"
    supports: current
    claim: "(다) plan 모드 원문: «Claude reads files, runs shell commands to explore, and writes a plan, but does not edit your source. Except in interactive terminal sessions with bypass permissions available, edits stay blocked until you approve the plan.» 문서는 plan 을 보안 경계라 부르지 않고 오히려 경고한다: «In interactive terminal sessions with bypass permissions available, don't rely on plan mode's blocks. A file edit or shell command Claude attempts during planning can run without prompting.» 즉 `--allow-dangerously-skip-permissions` 로 bypass 가 순환에 들어 있으면 plan 의 막음이 풀린다(cli-reference 의 같은 플래그 행도 동일). 계획 중 셸: 내장 읽기 전용 집합 밖의 명령은 (auto 모드 가능하면 분류기가, 아니면 프롬프트) 거쳐 실행될 수 있다. 계획을 승인하면 plan 을 나가 편집이 시작된다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/permission-modes"
    supports: current
    claim: "(마)(바) `-p` 에서도 plan 은 유지: «Plan mode keeps its blocks wherever Claude Code runs without an interactive terminal, including non-interactive runs with -p, Agent SDK sessions, and … VS Code extension's chat panel.» `--permission-mode` 는 `-p` 와 함께 쓴다. 판 번호: v2.1.302 이상에서 모드를 안 정한 `-p` 는 Manual 로 시작(그 전 동작은 읽지 못함). 도중 변경: 사용자가 Shift+Tab 으로 모드를 순환하고(plan 진입·이탈), 계획 승인 프롬프트로 plan 을 나간다. 사용자 조작 경로이며, 모델이 모드를 푼다는 서술은 이 페이지에서 못 찾았다(페이지의 마지막 약 22,000자는 읽지 못함). `dontAsk`: 프롬프트가 될 호출을 전부 거부(CI·제한 환경용), 허용 규칙과 읽기 전용 집합은 그대로 실행. 보호 경로(.git · .claude · .mcp.json 등) 쓰기: bypassPermissions 에서만 허용, dontAsk 에서는 거부. 어떤 모드도 자동 승인하지 않는 것 목록 있음(명시 ask 규칙, AskUserQuestion, 일부 rm 등)."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/permissions"
    supports: current
    claim: "(라) 규칙 평가는 deny → ask → allow 순, 첫 일치가 결정, 구체성은 순서를 안 바꾼다. «A deny rule at any level can't be allowed by another level; managed settings deny can't be overridden by --allowedTools»; `--disallowedTools` 는 managed 가 정한 것 위에 제한을 더할 수 있다. 맨 `Bash` 또는 `Bash(*)` 를 deny 하면 도구가 컨텍스트에서 빠진다. `Edit` 규칙은 «all built-in tools that edit files» 에 적용. `Read` deny 는 Grep·Glob 에 «best-effort». 원문: «Read and Edit deny rules apply to Claude's built-in file tools. In a Bash command Claude Code can analyze, they also apply to redirection targets and file commands it recognizes, such as cat, head, tail, sed, and tee.» 리다이렉트 대상(`>`, `>>`, `2>`)과 `tee` 대상(v2.1.269 이상)은 Edit 규칙·보호 경로·작업 디렉터리로 검사."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/permissions"
    supports: current
    claim: "(라)(나) 알려진 우회(문서가 직접 적음, '보안 경계가 아니다'라는 문서 어휘): «a deny or ask rule covers the invocation Claude usually produces and isn't a security boundary around the program». `Bash(rm *)` deny 는 `/bin/rm -rf build/` · `bash -c 'rm -rf build/'` 를 못 막고, `Bash(git push *)` 는 `git -C . push` 를 못 막는다. «Bash permission patterns that try to constrain command arguments are fragile». 파일시스템·네트워크를 명령 글자와 무관하게 집행하려면 sandboxing(문서가 가리키는 길), 명령 전체 글을 자기 논리로 검사하려면 PreToolUse hook. 샌드박스 엄격 모드 링크: 「turn off the unsandboxed retry」. 하위 agent 의 deny 상속 여부를 직접 말한 문장은 읽은 범위에서 못 찾았다(permissions 페이지의 subagent 언급 17곳 중 `Agent(AgentName)` deny 만 확인; 나머지 확인 안 함)."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/permissions"
    supports: current
    claim: "(나)(바) MCP·하위 agent: `mcp__<server>__*` 로 서버 전체를 규칙으로 잡고, `--disallowedTools \"mcp__*\"` 가 모든 MCP 도구를 컨텍스트에서 뺀다. MCP 도구의 매개변수 조건은 `--disallowedTools` 로만 걸 수 있고 settings 의 괄호 붙은 `mcp__` 규칙은 건너뛴다. `Agent(AgentName)` deny 는 settings 나 `--disallowedTools` 로 해당 하위 agent 를 못 쓰게 한다. 도중 변경: «Permission rules are enforced by Claude Code, not by the model. Instructions in your prompt or CLAUDE.md … don't change these rules» 이고 규칙은 사용자가 `/permissions` 로 바꿀 수 있다(변경은 Claude 의 다음 도구 호출부터 적용, v2.1.234 이전엔 턴이 끝날 때까지 대기). 모델 쪽 해제 경로는 문서에서 못 찾음. `permissions.disableBypassPermissionsMode`·`disableAutoMode` 로 모드 자체를 잠글 수 있고(어느 범위에서든, managed 에서 덮어쓰기 불가), 사용자가 직접 `/permissions`·설정 편집으로 푸는 것은 막지 못한다(managed 가 아닌 한)."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/permissions"
    supports: current
    claim: "(라) 훅과 mod: «PreToolUse hook decisions don't bypass permission rules … a matching deny rule blocks the call». 단 문서가 적은 예외 — managed settings · managed-mcp.json · Team/Enterprise 로그인이 없는 환경에서는 설치된 mod 가 «some calls that a deny rule refuses» 를 승인할 수 있다. plan 모드에서도 훅·mod 는 읽기 전용이 아닌 호출을 승인하지 못하나 막을 수는 있다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/headless"
    supports: current
    claim: "(마) `-p` 는 `--allowedTools`, `--permission-mode`(auto/dontAsk/acceptEdits 등) 와 함께 쓴다. Manual 모드 `-p` 에서 승인이 필요한 호출은 «denied unless something approves it» (PermissionRequest hook · `--permission-prompt-tool`). `--permission-prompts none`(v2.1.259 이상) 은 프롬프트가 될 것을 전부 거부하고 AskUserQuestion 같은 사람 응답 도구를 제거. `--bare`: hooks · skills · subagents · MCP · CLAUDE.md 자동 발견을 건너뜀, `--agents <file-or-json>` 로 agent 를 넘길 수 있고, 설정 파일의 permission 규칙은 읽는다. `--bare` 없이 `-p` 는 신뢰 대화상자 없이 프로젝트 `.claude/settings.json` 의 hook 과 `.mcp.json` 의 MCP 서버를 실행한다. 신뢰 대화상자는 대화형에만 있다(`-p` 에는 없음). 이 페이지는 `-p` 에서 `--agent` 의 tools 적용이 대화형과 같다는 문장을 직접 싣지 않는다 — `--agent` 가 «main thread takes on» 이라는 서술이 모드 구분 없이 쓰여 있다는 것이 전부다(같음을 시사, 직접 확인 아님)."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"
    supports: current
    claim: "변경 기록은 앞 100000자만 읽었다(전체 약 156만 자). 읽은 범위에서 최상단 판은 2.1.337 이고, 관련 항목은 2.1.337 («Fixed launches stopping when --allowedTools or --tools held an old tool name or a bare *») · 2.1.334(Cd(...) deny 규칙 거짓 경고 수정) · 2.1.335(VSCode plan 재개). `--agent` + tools 제한, 플러그인 agent, plan 우회, deny 우회 수정의 판별 기록은 읽은 범위에 없었다 — 더 오래된 판의 이력은 읽지 못했다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.337", latest: "2.1.337"}
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/agents/security-reviewer.md"
    anchor: "tools: Read, Grep, Glob"
    claim: "지금 하위 agent 로 도는 리뷰어들의 제한은 머리말 `tools: Read, Grep, Glob` (Bash · Write · Edit 없음). 같은 줄이 quality-gates/agents/artifact-adversarial.md · artifact-critic.md · code-recritic.md, spec-distill/agents/doc-critic.md · doc-recritic.md · integration-reviewer.md · repo-researcher.md · relay-checker.md · saturation-judge.md 에도 있다. 웹 도구를 더한 꼴(`Read, Grep, Glob, WebSearch, WebFetch`)은 spec-distill/agents/open-researcher.md 등과 plugin-audit 쪽 agent 들. 즉 `--agent <플러그인:agent>` 로 세션을 띄울 때 가져갈 제한은 이 머리말이며, Bash 가 없어 위 문서의 «can change files through Bash» 경로는 열려 있지 않다. 다만 이 머리말들 중 `permissionMode`/`hooks`/`mcpServers` 를 쓰는 것은 확인하지 않았다(플러그인 agent 에서는 무시됨)."
    touches: []
    decides: [OQ2]
unanswered: "(1) `--agent <플러그인:agent>` 세션에서 `tools:` 가 실제로 적용되는지 직접 실행 확인은 하지 않았다(문서는 main thread 가 하위 agent 의 tool restrictions 를 «takes on» 한다고만 적고, 플러그인 agent 의 tools 무시 언급은 없음). (2) `-p` 와 대화형에서 `--agent` 의 tools 제한이 같은지 직접 쓴 문장은 없음. (3) 세션 안의 모델이 `--agent`/`--tools` 제한을 도중에 풀 수 있는지는 문서에서 못 찾음(사용자는 /permissions · Shift+Tab 으로 모드·규칙을 바꿀 수 있음; `--tools` 로 뺀 도구를 사용자가 도중에 되살리는 방법은 읽지 못함). (4) 하위 agent 가 부모의 deny 규칙·`--tools` 를 상속하는지, 하위 agent 가 쓰는 도구를 `--tools` 가 막는지는 직접 문장을 못 찾음. (5) 변경 기록은 최근 100000자만 읽었고 판별 이력(예: v2.1.302 이전 `-p` 기본 모드)은 못 읽음. permission-modes 페이지 끝 22,000자, sub-agents 의 `tools`/`Agent(...)` 세부 일부, sandboxing 페이지는 읽지 못함. (6) 레포 쪽 판: 설치본 2.1.337 은 주문의 말이고 레포 잠금 파일로는 확인 못 함; 문서가 그리는 최신은 같은 2.1.337."

### 조사 6 — open-researcher · R2 · 묶음 3

조사 결과입니다. 확인한 날은 모두 2026-12-06 입니다. 설치본에서 읽은 것과 웹에서 읽은 것을 갈랐습니다.

- 열린 결정에 대하여: OQ2 와 OQ5 에 직접 닿는 근거는 만들지 못해 `decides` 는 모두 빈 배열입니다. (다)·(라) 근거가 OQ5(후보 위에서 지을지)에 간접으로 닿을 수는 있지만, 연결은 본체가 정합니다.
- 이 레포가 쓰는 herdr 판은 레포의 잠금 파일·매니페스트로는 확인하지 못했습니다. 설치본의 `herdr.d.ts` 와 `AGENTS.md` 에서도 앱 버전 문자열은 읽지 못했습니다. `version.used` 는 "설치본(버전 미확인)" 으로 적었습니다.
- 못 읽은 것:
  - `herdr.dev/mods` 목록 전체(1503개). 앞 100000자와 그 뒤 일부만 읽었고, 뒤쪽 글자는 읽지 못했습니다.
  - Preview Plus(linziyanleo) 와 Herdr Main + Usage(plutotw) 의 mod 페이지·저장소. herdr.dev 직접 주소, 두 GitHub 프로필, 검색 모두에서 찾지 못했습니다.
  - Markdown Reader(kissmikijr) 의 GitHub 저장소 화면. RECIPE 만 읽었습니다.
  - 각 mod 의 마지막 커밋 연도와 `main.js` 소스 자체. RECIPE·README 를 읽은 2차 요약입니다.
  - 웹에서 읽은 페이지는 WebFetch 가 작은 모델로 요약한 글입니다. 원문 그대로가 아닙니다.

```yaml
evidence:
  # ───────── (가) 공개 갤러리 mod ─────────
  - url: "https://herdr.dev/mods/jlopezlira/herdr-kanso--markdown-panel/"
    supports: alternative
    claim: "Markdown panel(jlopezlira, 저장소 herdr-kanso 의 markdown-panel 폴더). 형식을 살린 마크다운을 그리고, 표는 칸 격자로 열린다. 편집 가능. 갤러리 별 31, 마지막 갱신 Nov 28(연도 미표시). 라이선스는 페이지에 없다(바닥글의 Apache 2.0 은 herdr 앱 것). 공식 아님: herdr.dev 는 mod 를 검토하지 않는다고 적는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/jlopezlira/herdr-kanso/main/markdown-panel/RECIPE.md"
    supports: alternative
    claim: "Markdown panel 의 RECIPE. 그리기: TextView.markdown 을 블록 단위로 따로 그린다(제목 · 문단 · 목록 · 인용 · 표 · 코드 울타리 · 가로줄). YAML 머리말은 yaml 코드 블록. 링크: http(s) · mailto 는 브라우저, 다른 .md 링크는 패널 안에서 연다. 이미지 · 체크박스 · Mermaid 는 언급 없음. 따라 그리기: 파일의 폴더를 watchFolder 로 보고, 편집 중이 아니면 에이전트가 쓰는 대로 따라 그린다. ssh 기계는 3초마다 다시 읽는다. 실행하고 닿는 것: exec 로 git ls-files(없으면 find), recent.sh(hc · python3 · pbpaste/wl-paste), md-review(herdr-app 호출), 선택 설치기(osacompile · swift · lsregister · xdg-mime). 클립보드 · hc read 출력 · Claude Code 스크래치패드 *.md · appHome() 아래 data/ 를 읽는다. 쓰기는 사용자가 편집한 그 파일뿐이다(입력 700ms 뒤 저장). 네트워크 호출은 서술 없음. 한계: 40만 자 넘는 파일은 편집 불가, 파일 목록 40개, 참조형 링크는 정의가 다른 블록에 있으면 글로만 나온다. 쓰기가 있고 에이전트가 같은 파일을 쓸 수 있어 충돌 처리(선택)가 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: confirmed
  - url: "https://github.com/ohneda/herdr-markdown-browser"
    supports: alternative
    claim: "Markdown Browser(ohneda). MIT. GitHub 별 1, 포크 0, 커밋 15개. README: 초점 터미널 근처의 마크다운 파일을 목록으로 보이고 옆 패널에 미리보기, 시스템 기본 앱으로 열기. 네트워크 요청 없음. 설치는 mods/markdown-browser/ 복사. 갤러리 마지막 갱신 Nov 1(연도 미표시)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/ohneda/herdr-markdown-browser/main/RECIPE.md"
    supports: alternative
    claim: "Markdown Browser 의 RECIPE. 본문은 TextView.markdown(14px)로 그린다. 머리말은 숨기고 .mdx 의 import/export 줄도 숨긴다. 표 · 코드 · 이미지 · 링크 · 체크박스 지원 여부는 RECIPE 에 없다. 따라 그리기: 로컬 파일은 저장하면 다시 읽고, 목록은 watchFolder 로 본다. 다른 기계의 파일은 3초마다 읽는다(그 탭이 보일 때만). 실행: git rev-parse · git ls-files · find · realpath · open / rundll32 / xdg-open. 네트워크 없음. 읽는 것: 초점 터미널의 git 저장소 마크다운(비 git 은 4단계 아래까지)과 다른 기계 파일."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: confirmed
  - url: "https://herdr.dev/mods/kissmikijr/herdr-markdown-reader/"
    supports: alternative
    claim: "Markdown Reader(kissmikijr). 대화창 · 탭 · 패널 옆에 뜨는 마크다운 읽기. 문서를 살아 있게 새로 고친다. GitHub 별 1, 마지막 갱신 Nov 2(연도 미표시). 라이선스는 페이지에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/kissmikijr/herdr-markdown-reader/main/RECIPE.md"
    supports: alternative
    claim: "Markdown Reader 의 RECIPE. TextView.markdown 으로 그린다(선택 · 복사 · 링크 포함). MDX 컴포넌트는 실행하지 않는다. 표 · 코드 · 이미지 · 체크박스 · Mermaid 는 언급 없음. 따라 그리기: 열린 파일을 5초마다 확인해 바뀌면 갱신한다(변경 감시가 아니라 주기 확인). 실행: ripgrep(rg), POSIX sh, 윈도우는 PowerShell. 네트워크는 서술 없음. 원격은 완전히 확인하지 않았다고 적혀 있다. 한계: 색인 3000개, 검색 결과 50개, 파일당 1MiB. 라이선스는 RECIPE 에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: confirmed
  - url: "https://github.com/ryanthedev/herdr-md"
    supports: alternative
    claim: "herdr-md(ryanthedev). herdr 데스크톱 앱(macOS 에서만 만들고 시험) 용 마크다운 보기. MIT. 별 19, 포크 9, 커밋 84개. 갤러리 마지막 갱신 Nov 21(연도 미표시). 그리는 것: 제목 · 표 · 할 일 목록 · 콜아웃 · 코드(색 + 복사 단추) · MathJax 수식 · Mermaid 울타리 · 이미지 · GIF 애니메이션 · 로컬 영상(소리 없는 프레임). 조작: vim 식 이동 · 접기 · 목차 · 검색. 에이전트가 쓰는 mdh CLI 로 블록 강조 · 메모 달기 · 사용자가 고른 블록 읽기. 실행하고 닿는 것: node/npm, ffmpeg/ffprobe, cp, mkdir, sips, pbcopy. 읽는 것: 연 파일과 그 안에서 링크한 로컬 이미지. 쓰기는 자기 .cache/ 와 ~/.cache/herdr-md/ 뿐. 네트워크는 수식 · 도표를 처음 쓸 때의 npm install(Mermaid 도구까지 약 400MB)뿐이고 문서 속 원격 이미지는 가져오지 않는다. ffmpeg 는 file 프로토콜만 허용하고 .mp4 이름의 재생목록은 거부한다. 알려진 보안 문제는 문서에 없다. 릴리스 · 버전 · 변경 기록은 페이지에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/ryanthedev/herdr-md/main/RECIPE.md"
    supports: alternative
    claim: "herdr-md 의 RECIPE. 그림 · 도표 · 스크롤 방식. (1) 로컬 이미지는 image() 로 불러 자연 크기로 열 폭에 맞추고 높이는 560px 로 막는다. image() 는 herdr 홈 아래 파일만 읽으므로 로컬 이미지를 먼저 .cache/ 로 복사한다. (2) Mermaid 는 node render/render.mjs 가 mermaid-cli 의 renderMermaid 와 puppeteer 로 PNG(2배, 투명 배경, 테마 변수)를 만들어 surface 카드에 얹는다. 설치된 Chrome 계열 앱이 필요하고 첫 도표는 약 3초 걸린다. 결과는 원본 + 색의 해시로 캐시하고 테마가 바뀌면 다시 그린다. (3) 수식은 MathJax SVG 이고 currentColor 를 테마 전경색으로 바꿨다. (4) 화면 크기에 맞추는 것은 내용 열(최대 960px)과 이미지 폭이 전부다. 확대 · 축소는 서술이 없다. 스크롤은 mod 가 직접 한다(top(-offset) + 전환 60~320ms). (5) 따라 그리기: 파일의 폴더를 watchFolder 로 보고 바뀌면 다시 읽는다. 강조 데이터는 ~/.cache/herdr-md/<경로키>.json 에서 읽고, mdh 가 쓴다. (6) 이 RECIPE 는 터미널 블록 · Kitty 그래픽을 쓰지 않는다. (7) 심볼릭 링크로 설치한 mod 폴더는 herdr 홈 밖에 쓸 수 없고 핫 리로드도 안 된다고 적혀 있다. 복사본을 설치하라고 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: confirmed
  - url: "https://github.com/bborrero14/herdr-file-preview"
    supports: alternative
    claim: "File Preview(bborrero14, 저장소 herdr-file-preview). 레이아웃 main-fp + mod. MIT. 별 2, 포크 2, 커밋 32개. 파일 트리 + 초점 터미널 폴더의 렌더 미리보기. 그리는 것: CommonMark+GFM(표 · 할 일 목록 · 인용 · 취소선 · 링크), 코드 울타리 색 + 복사 단추, Mermaid 울타리는 mermaid-cli(mmdc)로 PNG 를 만들어 캐시한다(없으면 원본 글). 마크다운 속 이미지는 대체 글로만 나온다. 이미지 · SVG · PNG 파일 단독 미리보기는 지원하지 않고 이진 파일은 'Binary file · no preview'. 소스 파일 색: JS/TS · Bash · Python · C · Go · JSON · YAML. 따라 그리기: 로컬은 파일 감시, 원격은 열린 파일 2.5초 · 트리 10초 폴링. 실행: sh · stat · 파일 탐지 · 읽기 전용 git · node 로 mmdc · open/xdg-open. 쓰기는 ~/.config/herdr-app/mods/file-preview/.cache/ 뿐. 네트워크 요청 없음. macOS · Linux(윈도우 미지원). 한계: 1MB 넘는 파일은 잘림, 도표 확대는 -s 4 까지. Mermaid 쓰려면 mmdc + Chrome/Chromium 이 로컬에 있어야 한다. 갤러리 별 2 와 일치. 변경 기록(CHANGELOG.md)이 저장소에 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: confirmed
  - url: "https://herdr.dev/mods"
    supports: both
    claim: "갤러리 개괄. herdr.dev 가 1503개 mod 를 싣는다. 공개 GitHub 저장소에 herdr-mod 주제를 달면 한 시간쯤 뒤 올라오고, 검토하지 않으므로 설치하는 에이전트가 파일을 읽는다. 앱 · herdr-core · Herdr TUI 는 Apache 2.0 이고 개별 mod 라이선스는 각자다. 널리 쓰임을 재는 단위는 GitHub 별 수뿐이고 설치 수 표시는 없다. 목록에서 Herdr Kit(fmontes: Files 패널이 마크다운을 그리고 미리보기 패널로 열 수 있다는 설명), Herdr Workflow(sudashannon: Works 패널 + markdown Files), herdr-files-plus(kilbertert) 같은 파일 · 마크다운 계열도 보인다. 이름과 한 줄 설명만 읽었고 소스는 읽지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: uncertain
  # ───────── (다) Mermaid ─────────
  - url: "https://github.com/ryanthedev/herdr-md"
    supports: alternative
    claim: "Mermaid 를 herdr 안에서 보이는 사례는 둘 확인했다. herdr-md 와 File Preview 다. 둘 다 mod 안에서 mermaid-cli + 설치된 Chrome 계열 브라우저로 PNG 를 만들고 캐시한 뒤 image() 로 그린다. herdr 가 Mermaid 를 직접 그리는 기능은 이번 조사에서 찾지 못했다. Mermaid 전용 herdr mod 는 검색에서 나오지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: confirmed
  # ───────── (가) 읽지 못한 것 ─────────
  - url: "https://herdr.dev/mods/ryanthedev/herdr-md/"
    supports: alternative
    claim: "herdr.dev 의 herdr-md 페이지: 별 19, 갱신 Nov 21. 자기 설명에 'tables, images, typeset math, Mermaid diagrams' 라고 적는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "설치본(버전 미확인)", latest: "mod 판 표기 없음"}
    certainty: confirmed
repo_claims: []   # 이 주문은 devbrew 레포 파일이 아니라 설치본(~/.config/herdr-app)을 읽는 것이어서 레포 주장은 없다. 설치본 사실은 아래 installed 칸에 둔다.
installed:   # 계약 밖 보조 칸: 이 기계의 설치본에서 읽은 사실(path 는 절대경로). 본체가 V1 로 다시 확인할 것.
  - id: IC1
    path: "~/.config/herdr-app/gpui-kit.d.ts"
    anchor: "export function image(path: string): NativeElement; (줄 20338 부근)"
    claim: "(나) image() 는 '애플리케이션 자기 디렉토리' 에서 읽는다. 경로는 gpui-shell 에 넘긴 앱 루트 기준이고 mod 파일 기준이 아니다. 문서 주석은 'SVG, PNG, JPEG 와 다른 GPUI 이미지 형식을 호스트 로더가 지원한다' 고 적는다. svg() 는 같은 루트 기준이고 글자색으로 물드는 아이콘 마스크다. 글자열로 된 SVG 를 받는 이미지 함수는 이 파일에 없다(경로 string 만 받음). mod 폴더 밖 경로를 받는지는 이 주석만으로는 확정 못 한다."
    touches: []
    decides: []
  - id: IC2
    path: "~/.config/herdr-app/AGENTS.md"
    anchor: "Mods: `mods/<name>/` — 'Images and SVGs are referenced from `~/.config/herdr-app`: image(\"mods/<name>/logo.svg\") (full color), svg(\"mods/<name>/icon.svg\") (tinted with the text color). Saving an asset under `mods/` updates every mod showing it, including images that were missing or invalid on first load.'"
    claim: "(나) 이미지 경로는 ~/.config/herdr-app 기준이다. 실행 중에 만든 파일도 그 아래 mods/ 에 저장하면 쓸 수 있고 저장하면 그 이미지를 보이는 모든 mod 가 갱신된다. 처음에 없거나 깨졌던 이미지도 포함한다. 같은 절 끝에 `import * as fs from \"fs/promises\"` (read in home, write under ~/.config/herdr-app) 이 있어 mod 가 그 아래에 파일을 쓸 수 있다. 쓰기는 앱 폴더 안으로 제한된다. 이는 웹 근거의 'image() 는 herdr 홈 아래만 읽어 먼저 .cache/ 로 복사' 와 맞는다. herdr 홈 밖 경로(예: 레포 안 파일)를 image() 가 직접 받는다는 근거는 찾지 못했다."
    touches: []
    decides: []
  - id: IC3
    path: "~/.config/herdr-app/gpui-kit.d.ts"
    anchor: "export const TextView: { html(id, html); markdown(id, markdown): TextViewElement } 와 TextViewElement 의 on_link_click · on_selection_change · highlight_range · selectable · scrollable · raw_html (줄 20770~20798)"
    claim: "(라) TextView.markdown 은 'Rich HTML or Markdown text. CSS in HTML is not supported.' 로 적힌다. 확인된 기능은 링크 누름 가로채기(on_link_click 은 기본 URL 열기를 덮고 풀린 URL 을 알려 준다), 선택 · 복사(selectable), 마크다운 원문 범위 강조(highlight_range), 스크롤(scrollable), 마크다운 속 raw HTML 렌더 여부(raw_html, 기본은 렌더). 이 d.ts 는 표 · 체크박스 · 이미지 · 코드 색을 지원한다고 적지 않고 지원하지 않는다고도 적지 않는다. 이 요소들은 설치본만으로는 확정하지 못했고 uncertain 이다. 웹 쪽 부분 증거: Markdown panel RECIPE 는 TextView.markdown 으로 표 블록을 그린다고 하지만 표 칸은 자기 격자로 편집하는 것이어서 TextView 가 표를 그린다는 증거는 아니다. File Preview 는 마크다운 속 이미지를 대체 글로 처리하고 herdr-md 는 이미지를 따로 image() 로 그린다. 이는 TextView 가 마크다운 이미지를 그리지 않는다는 정황이지 확인은 아니다."
    touches: []
    decides: []
  - id: IC4
    path: "~/.config/herdr-app/AGENTS.md"
    anchor: "Seeing the window / Commands > Terminals: 'Terminals display Kitty graphics, including Unicode placeholder images used by programs such as yazi; partial images and scrolling follow the placeholder cells.' 그리고 Layouts: block content `{ \"terminal\": \"t7\" }` 와 openOverlay kind window 의 layout 안 terminal 블록"
    claim: "(나) 터미널은 Kitty 그래픽(유니코드 자리표시자 포함)을 보인다. mod 는 레이아웃 블록 `{terminal: <주소>}` 또는 window 오버레이의 layout 안 terminal 블록으로 살아 있는 터미널을 패널에 둘 수 있다. 따라서 이미지를 Kitty 그래픽으로 내는 터미널 프로그램을 그 블록에 두는 길이 문서상 열려 있다. 크기 맞춤 · 확대 · 스크롤은 그 프로그램 몫이다. 이 길로 SVG · PNG 를 실제로 그려 본 사례는 이번 조사에서 찾지 못했다."
    touches: []
    decides: []
  - id: IC5
    path: "~/.config/herdr-app/mods/files/main.js"
    anchor: "class Files / show(path, cx) — readTextFile → EditorState.new({ language, readonly: true, value: text.length > 400000 ? … }) → Editor.new(this.code)"
    claim: "(마) files 는 초점 창의 폴더를 느긋하게 읽는 파일 탐색기다. 파일을 누르면 readTextFile 로 읽어 읽기 전용 Editor(문법 색, 줄 번호)에 보인다. 마크다운도 그리지 않고 원문 코드로 보인다. 이미지 · 이진 파일은 'Binary file · no text preview'(NUL 바이트 검사) 로 끝난다. 40만 자 넘으면 잘린다. 폴더당 500개 · 전체 5000개 한계. git status 표시(A/M/D/U). 미리보기는 파일을 누른 순간 한 번만 읽고, 열린 파일을 다시 읽는 코드는 없다(watchFolder 와 10초 폴링은 목록과 git 표시를 새로 고치는 데만 쓴다). 곧 열린 파일의 변경을 따라 그리지 않는다. 원격 기계는 exec 로 목록을 읽는다. 로컬만 watchFolder 를 쓴다. 이 설치본의 files 에는 AGENTS.md 가 말하는 'markdown viewer' 가 없다. 그것은 pane.split 의 mod props 예시일 뿐이고 이 기계에서 mods/ 에 markdown 이름의 폴더는 찾지 못했다."
    touches: []
    decides: []
  - id: IC6
    path: "~/.config/herdr-app/mods/changes/main.js"
    anchor: "git status --porcelain / git diff HEAD --numstat -z / git diff … -- path / readTextFile(`${root}/${path}`)"
    claim: "(마) changes 는 바뀐 파일 목록(git diff HEAD --numstat, 추적하지 않는 파일 포함)과 선택한 파일의 diff 를 보이는 패널이다. 읽기 전용 git 옵션(--no-optional-locks, core.fsmonitor=false)으로 .git 에 쓰지 않는다. 추적하지 않는 파일은 readTextFile 로 읽는다. 가상 목록(v_virtual_list)과 줄 번호 처리가 있다. 그림 · 마크다운 렌더는 없다."
    touches: []
    decides: []
  - id: IC7
    path: "~/.config/herdr-app/mods/pane/main.js"
    anchor: "class Pane — 머리글 주석 'A pane's header, for layouts that frame their panes' 와 render()"
    claim: "(마) pane 은 틀을 가진 창의 머리글이다. 프로그램 아이콘(image/svg), 에이전트 이름 또는 터미널 제목, 폴더와 git 브랜치, 상태(working 은 돌아가는 아이콘, blocked 는 'Needs you', done 은 점), 마우스를 올리면 나뉘기 · 확대 · 닫기 단추(pane.split · pane.zoom · pane.close 실행). 클릭하면 pane.focus. 창 안 내용을 그리는 mod 가 아니다."
    touches: []
    decides: []
  - id: IC8
    path: "~/.config/herdr-app/mods/sheet-pane/main.js"
    anchor: "class Pane (sheet-pane) — icon(p,size,color) 와 folder(cwd) · programInk(theme, background)"
    claim: "(마) sheet-pane 은 기본 레이아웃(main)의 창 머리글이다. 기능은 pane 과 겹친다(프로그램 아이콘, 이름, 폴더, 상태, 확대 · 닫기 단추). 차이로 읽은 것은 program_background 가 있으면 그 색 위에서 대비되는 글자색을 계산하는 programInk 가 있다는 점이다. 이 파일도 창 안 내용(문서 · 도표)을 그리지 않는다."
    touches: []
    decides: []
  - id: IC9
    path: "~/.config/herdr-app/mods/worktree/main.js"
    anchor: "머리글 주석 'Worktree dialog: { space, action: \"new\" | \"open\" | \"remove\" }' 와 exec(\"git\", …) · run(\"space.new\" | \"space.select\" | \"space.close\")"
    claim: "(마) worktree 는 git worktree 를 space 로 다루는 대화창이다(새로 만들기 · 열기 · 지우기). git worktree list 로 체크아웃을 읽고, 서브모듈 상태를 확인해 다른 곳에 없는 커밋이 있는지 본다. 만든 체크아웃은 <worktrees.directory>/<repo>/<branch>(기본 ~/.herdr/worktrees)에 놓는다(AGENTS.md). space.new / space.select / space.close 명령을 실행한다. 문서 · 도표를 보이는 일과는 무관하다."
    touches: []
    decides: []
  - id: IC10
    path: "~/.config/herdr-app/AGENTS.md"
    anchor: "Sub-agents are terminals an agent started with `hc run`: … belong to their parent's tab without a pane; … `terminal.peek` opens one, `terminal.keep` gives one a pane. 그리고 'Terminals without the labels (another app's) stay out of Herdr's screens'"
    claim: "(OQ2 와 닿을 수 있는 설치본 사실, 주문 밖 부수 발견) herdr 는 에이전트가 hc run 으로 띄운 터미널을 하위 agent 로 기록해 부모 탭에 창 없이 붙이고, 사이드바에 보이고, terminal.peek 으로 훑어보고, terminal.keep 으로 자기 창을 준다. herdr.space / herdr.tab 라벨이 있는 터미널은 직접 만들어도 그 탭에 나타난다. 이 설치본 문서의 서술이고 devbrew 의 OQ2 결정에 어떻게 이어지는지는 본체가 판단한다."
    touches: []
    decides: []
  - id: IC11
    path: "~/.config/herdr-app/AGENTS.md"
    anchor: "Mods are trusted code: commands and network access (including `fetch`) are unrestricted. … `import * as fs from \"fs/promises\"` (read in home, write under `~/.config/herdr-app`)"
    claim: "(실행하고 닿는 것) mod 는 신뢰된 코드다. 명령 실행(exec)과 네트워크(fetch)에 제한이 없고 fs 는 홈 안에서 읽고 ~/.config/herdr-app 아래에서만 쓴다. 외부 mod 를 설치할 때는 mod 가 네트워크 · 프로그램 실행(exec, hc) · 자기 폴더 밖 파일 읽기를 하는지 먼저 알리라고 적혀 있다. 이 문장이 위 웹 mod 들의 '실행하고 닿는 것' 칸의 기준선이다."
    touches: []
    decides: []
unanswered: "Preview Plus(linziyanleo) 와 Herdr Main + Usage(plutotw) 의 mod 페이지 · 저장소를 찾지 못해 두 칸이 비어 있다. 정보 여섯 칸 가운데 널리 쓰임(별 외 설치 수) · 안정 단계 · 알려진 보안 문제는 어느 mod 에서도 1차 자료로 확인하지 못했다. 마지막 갱신 연도는 갤러리가 연도 없이 표시해 확정하지 못했다. TextView.markdown 이 표 · 체크박스 · 이미지 · 코드 색을 그리는지는 d.ts 에 서술이 없어 uncertain 이다. image() 가 herdr 홈 밖 경로를 직접 받는지와 글자열 SVG 를 받는지는 d.ts 상으로는 경로 string 만 보이고 웹에서는 홈 아래만이라는 서술(herdr-md RECIPE)뿐이다. 확대 · 축소를 지원하는 이미지 mod 는 찾지 못했다."
```

### 조사 5 — open-researcher · R2 · 묶음 3

```yaml
evidence:
  - url: "https://raw.githubusercontent.com/herdrdev/herdr-app/master/defaults/AGENTS.md"
    supports: both
    claim: "herdr 공식 레퍼런스(앱이 매 시작 때 덮어쓰는 파일). mod = mods/<name>/main.js(View 상속 JS). 샌드박스·권한 모델 없음: 'Mods are trusted code: commands and network access (including fetch) are unrestricted.' exec(cmd,args) 는 사용자 실제 환경에서 실행, readTextFile 은 로컬·원격, writeTextFile 은 로컬만, fs/promises 는 홈 읽기·~/.config/herdr-app 아래 쓰기. 라이브 자료는 spaces()/agents()/terminals()/panes()/focused() 등이고 agents() 는 status·app·space·tab·pinned·since 를 준다. props()/shared()/localStorage 로 설정·상태를 둔다. 공유본 설치 전 에이전트가 '네트워크 · 프로그램 실행 · 자기 폴더 밖 파일 읽기' 여부를 사람에게 알려야 한다고 적혀 있다. 안정성 약속·breaking change 정책은 문서에 없다(타입 파일이 권위, 시작 때마다 다시 씀)."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "레포가 herdr 판을 쓰는지 확인 못 함(조사 범위 밖)", latest: "문서에 판 번호 없음"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/herdrdev/herdr-app/master/defaults/AGENTS.md"
    supports: both
    claim: "배포 방식(주문의 '파일 묶음 vs RECIPE' 확인 건): 둘 다다. 공유 폴더에는 파일(layouts/<name>.json, mods/<name>/, keys.json, preview.png)과 RECIPE.md 가 같이 있고, 설치 때 에이전트가 파일을 복사한다(RECIPE.md·preview 는 건너뜀, 덮어쓰지 않음, 이름 충돌 시 개명, keys 병합, herdr-app check). 'Recipe route': 공유 파일이 이 판에서 안 돌면 RECIPE.md(빈 폴더에서 시작하는 에이전트용 지시서)로 처음부터 짓는다. 즉 판이 바뀌어 깨질 수 있다는 점을 공식 문서가 전제하고 대비책으로 RECIPE 를 둔다. 복제본은 'never updated' 다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-layout-examples"
    supports: both
    claim: "공식 예제 저장소(Apache-2.0). 레이아웃 폴더 = RECIPE.md + preview.png + layouts/<name>.json + mods/<name>/; mod 폴더 = RECIPE.md + preview.png + mods/<name>/ + 선택 keys.json. 공개 저장소에 토픽 herdr-layout 또는 herdr-mod 를 달면 herdr.dev 에 오른다. 지원 herdr 판은 적지 않고 예제는 'rough edges' 가 있을 수 있다고 한다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev/mods"
    supports: both
    claim: "갤러리 목록: 레이아웃 753 · mod 1503 · 사람 1293(랜딩 표기). 별 수 외 내려받기 수 · 별점 없음. 상세 페이지마다 'Mods/Layouts aren't reviewed by Herdr' 문구와 'Report this layout' 가 있고 설치는 '에이전트가 ~/.config/herdr-app/AGENTS.md 를 읽고 모든 파일을 읽은 뒤 추가' 문장 복사. 목록 뒷부분(앞 100000자 + 일부)에서 보인 같은 부류: herdr-vesper(PupsXD, 사이드바 하단 에이전트 + 칸반 보기, 'built from main 0.1.12'), herdr-devkit(mcditchman, Claude Code hook 기반 카드), Jig Workbench(ClawdBuilder, 머신별 카드), Machines Monitor(fitzgpt), Herdrmon(rbobillot). 목록 마지막 약 16K자는 내가 오프셋 읽기로 일부만 확인했고 전수 확인은 못 함."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://herdr.dev/layouts/herdrdev/board"
    supports: both
    claim: "[공식 레이아웃 Board / herdrdev] (1) 에이전트 카드 4열: Needs you · Working · Done · Idle, 선택 탭의 라이브 터미널이 아래 작업영역. (2) 라이브 자료: agents()/spaces()/panes(); 상태 관찰 시각은 로컬 추적(재시작 시 초기화). 외부 프로그램 불필요. (3) 카드 클릭=agent.focus 만. 드래그·생성·필터 없음(필터 칩과 + 는 동작 안 함). 쓰이는 곳 없음. (4) props().role/props().pane 으로 한 mod 가 header·terminals·pane 역할을 바꿈; 남의 자료 꼴 입력 없음. (5) 명령은 agent.focus·setAgentOrder 만, 네트워크 없음(페이지 서술). (6) 'Example by Herdr' 라벨, 별/갱신일 페이지에 없음, 안정 단계 표기 없음(알려진 한계: 고정 높이, 관찰 시간≠실제 작업 시간). 라이선스: 저장소 herdr-layout-examples 는 Apache-2.0. RECIPE.md 는 '빈 폴더에서 지을 수 있는 빌드 지시서'(완료 점검: herdr-app check mods/board). 소스 https://github.com/herdrdev/herdr-layout-examples/tree/main/board. 판 호환 표기 없음."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/dougcunha/herdr-mods/main/kanban-app/README.md"
    supports: both
    claim: "[Kanban / dougcunha] (1) 에이전트 카드가 상태 열에 놓임: Needs you · Working · Waiting(Claude Code 하위 agent·셸 대기) · Done · Idle; 카드=프로그램 아이콘·space·제목·git 브랜치·폴더·나이. 보드/터미널 전환, 우측 선택 에이전트 터미널, Files/Git 측면 패널. (2) hc get/hc run/hc rm 과 herdr 명령; Waiting 켜면 ~/.claude 의 sessions/*.json·projects/*/*.jsonl 읽기 전용; dock/panels.json 읽기. 네트워크 없음. (3) 카드를 열 사이로 끌 수 없음('Cards cannot be dragged between columns'); 열 숨김·순서·너비·밀도는 shared() 키(kanban.hidden 등 12개)에 저장; 카드 복제·고정·대기 카드 닫기. (4) props: waiting, waitingMinutes(60), claudeDirs, lang; bar 블록 shell/back; 남의 자료 꼴(JSON) 입력은 없음(claudeDirs 로 Claude 폴더 위치만 바꿈). (5) layout.set 으로 layouts/kanban.json 을 고침, 그 외 파일 안 씀; hc 외 프로그램 안 돌림. (6) 별 13(토픽 목록), 저장소 dougcunha/herdr-mods 마지막 push 2026-11-28, MIT, 테스트 판 herdr 0.1.12(Windows만; macOS·Linux 미검증), 안정 단계 표기 없음. Waiting 열은 Claude Code 2.1.318 transcript 꼴에 의존. 형제 mod spec-board-app(같은 저장소): tasks/prd-<name>/ 의 마크다운 spec 을 읽어 상태·단계·진행률 카드로 보이고, 마크다운 편집 저장(변경 감지 후에만), 삭제(휴지통), worktree 생성, /sdd-orquestrar-fluxo 를 에이전트에 보냄 — 파일 기반 작업목록 + 쓰기 사례."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "레포 판 미확인", latest: "herdr 0.1.12 에서 테스트(README)"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/jkuepker/herdr-layouts/main/board/RECIPE.md"
    supports: both
    claim: "[Board / jkuepker] (1) 'xo' 라는 별도 CLI 의 작업 상태를 보임: NEEDS YOU · WORKING · READY TO LAND · DONE 열(카드=xo task), 고정 Board 탭, 오늘 수치, NEXT MOVE. (2) 프로그램 실행: xo bearings --rows, xo log --json, hc read(5초마다 막힌 질문 읽기), xo state.json·events.jsonl 파일 감시, herdr agent/tab 상태. 네트워크 서술 없음. (3) 카드 동작이 바깥에 쓰임: Archive·Merge·Ship PR·Merge PR(확인 후), Sync, Push(확인), xo clean, 패치 릴리스(xo cut) — xo act 로 실행. 카드 드래그 아님. (4) local.json 으로 xo 바이너리·XO_HOME 지정, keys.json 바인딩; xo 없으면 못 씀(xo herdr-mode 브랜치 필요, 'today'라 바뀔 수 있다고 RECIPE 자체가 적음). (5) git·merge·push 등 저장소 변경, worktree 아님; 쓰는 파일 layouts/board.json, mods/board/*, local.json, keys.json. (6) 저장소 jkuepker/herdr-mods(Git Flow·Agent review)와 herdr-layouts(Board 는 board/ 폴더), 갤러리 별 18(Board·LCARS·Slate 합산 추정), 별도 herdr-mods 저장소 마지막 push 2026-10-30, 라이선스 MIT, 판 표기 없음. 이 Board 는 xo 전용이라 일반 보드가 아님."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/JacobAtchley/herdr-addons"
    supports: both
    claim: "[Agent Board / JacobAtchley] 저장소 JacobAtchley/herdr-addons(별 1, push 2026-12-04, MIT)의 agent-board/ 애드온. RECIPE(raw agent-board/RECIPE.md) 읽음: (1) 열 순서 Needs you · Done · Working · Idle, 카드=에이전트(space·program·tab·상태 시간·마지막 말, 막히면 질문). (2) agents()/terminals()/spaces()/focused()/theme()/props(); 4초마다 hc read 로 각 에이전트 마지막 40줄; localStorage 에 상태 변경 시각. 네트워크 없음. (3) 클릭=agent.focus, Peek=terminal.peek; 쓰기 없음. (4) props overlay/layout, mod.json 다이얼로그 0.86x0.8, cmd-shift-a. (5) hc·herdr 명령만. (6) 판 표기 없음. 같은 사람 다른 저장소 JacobAtchley/herdr-plugins 는 별개의 herdr 플러그인(Rust, herdr-plugin.toml)이며 Agent Board 가 아님(Agent inbox)."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/Jameson13B/herdr-agent-board/main/README.md"
    supports: both
    claim: "[Agent Board / Jameson13B] 4열(Idle·Working·Needs you·Done) 카드=에이전트, 머신 필터, 선택 탭 터미널. herdr 에이전트 자료를 kanban mod 가 읽음; 새 에이전트 열 때 선택 머신에서 sh 한 번 실행(설치된 도구 확인); mod 자체 네트워크 없음. 클릭=탭 이동, ×=에이전트 닫기(확인), + New agent. 설치 스크립트가 layouts/board.json·svg, mods/kanban/, themes/lumon.json 복사, keys.json 은 건드리지 않고 바인딩 병합 제안. 판 · 라이선스 표기 없음(GitHub API: 라이선스 null, 별 0, push 2026-11-05). README 가 RECIPE.md 를 링크하나 파일 존재는 확인 못 함."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/billkiddo?tab=repositories"
    supports: both
    claim: "[Agent Board / billkiddo] 저장소 billkiddo/herdr-agent-board(MIT, 마지막 갱신 2026-11-06, 토픽 herdr-layout, JavaScript): 'Needs you / Working / Done 열에 에이전트 카드, 작업 타이머, 카드 클릭 시 터미널'. README raw(main) 404 라 상세(자료원·실행·쓰기)는 읽지 못함."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/vib-z/herdr-layouts/main/README.md"
    supports: both
    claim: "[The Crew Board 등 / vib-z] vib-z/herdr-layouts(별 7, push 2026-10-30)는 레이아웃 7개 묶음, 'Herdr 0.1.7 용'. Crew Board=강도단 테마(작업=청사진, 에이전트=즉석사진, 막힘=Boss's Desk), Queue=긴급도순 목록+라이브 터미널, Control Panel=모노스페이스 격자(상태·작업·경과·마지막 줄), Fleet Tab=탭줄+카드 사이드바. 각 폴더에 layout·mod·테마·preview·demo.mp4·RECIPE.md; 설치는 이름이 비어 있는 것만 복사. 자료원·실행·쓰기·라이선스는 각 RECIPE 에 있을 텐데 읽지 못함. tremor(vib-z/tremor, 별 13, push 2026-11-24)는 별도 macOS 레이아웃."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "레포 판 미확인", latest: "Herdr 0.1.7 용(README)"}
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/Isitea/herdr-dynamic-board/main/README.md"
    supports: both
    claim: "[Dynamic Board / Isitea] 에이전트·터미널 칸반 + 라이브 터미널 + Files/Changes/Git 패널 + 상태바(SITREP) + RTS Command 변형(레이더). 자료: herdr 에이전트·공간 자료 + 각 space 폴더의 git(rev-parse, status; 원격 머신 포함). 실행: 읽기 전용 git, Files 다운로드는 scp/ssh 또는 dd|base64, Git panel 은 Fetch·Pull·Push·원격 브랜치 삭제 때만 네트워크. 폴더 밖: Downloads 폴더에 파일 씀, layouts/.state 에 높이 저장. props: layout 헤더 skin. 소스 Isitea/herdr-dynamic-board(Apache-2.0, 별 0, push 2026-11-16), 판 번호 표기 없음. 카드 이동 편집은 없음."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/TJbarros/herdboard/main/README.md"
    supports: both
    claim: "[Herdboard / TJbarros] 모든 space 의 에이전트를 상태 열 카드로(작업 제목·space·탭·브랜치·상태 시간, 막힌 질문, git 워크트리 변경 수, '30분 넘으면 stuck?'). 자료: herdr 터미널 화면 읽기(Claude Code 권한 · workspace trust · Codex 대화 인식), 터미널별 git status(원격 포함), theme. 카드에서 막힌 에이전트에 Yes/No 응답, Peek·Pin·Put away, 새 탭. 설치는 scripts/install.sh(복사 + keys.json 에 layout:herdboard 추가, 백업, python3.7+). herdr-app 0.1.13 Windows 에서 테스트, 별 1, Apache-2.0, push 2026-11-11, herdr 와 무관한 비공식 파생(공식 board 예제에서 파생). 문서 docs/issue-25-verification.md 가 화면 파싱 한계 기록."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "레포 판 미확인", latest: "herdr-app 0.1.13 에서 테스트(README)"}
    certainty: confirmed
  - url: "https://github.com/CiprianSpiridon/herdr-mission-control"
    supports: both
    claim: "[Mission Control / CiprianSpiridon] 갤러리 mod 여러 개(Jira·GitHub·Tabs·Control 등; 갤러리 별 9, Jira mod 페이지 갱신 Nov 17). Jira/GitHub/GitLab 이슈·PR 을 To do/In progress/Done 으로 묶어 보임, 카드 클릭=이슈 열기·에이전트 시작(worktree 생성). 트래커는 읽기 전용('never changes an issue…'), 카드를 열 사이로 옮기는 기능 서술 없음. 토큰은 환경변수 이름만 저장, gh 로그인 사용 가능. 네트워크: 설정한 Jira/GitHub/GitLab 만 + Control 패널이 herdr.dev 카탈로그·GitHub 공개 저장소 접근. 실행: git·python3·hc·node·사용자 에이전트. Codex hooks.json 에 hook 추가 옵션. 라이선스 MIT. 판 표기 없음. 이미 지원하는 외부 트래커 보드 사례."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev/layouts/lcalmsky/herdr-control-tower/"
    supports: both
    claim: "[Control Tower / lcalmsky] 레이아웃. 왼쪽 space 타일 + 오른쪽 Pulse 보드; 활주로 4개(TOWER=주의 필요, RUNWAY=작업 중, APPROACH=부재 중 끝남, TAXI=idle)에 에이전트=비행기 아이콘, 상태가 바뀌면 이동 애니메이션. 별 2, 갱신 Nov 27(연도 미표기; 같은 페이지 검색 요약은 Nov 5로 적어 둘이 어긋남), 저장소 lcalmsky/herdr-control-tower. 자료원·실행·라이선스는 페이지에 없고 GitHub API 403 으로 저장소 README·RECIPE 는 읽지 못함. 형제 레이아웃 Cozy Office·Arcade Cards·FM27(lcalmsky)."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/quaresc/cockpit/main/README.md"
    supports: both
    claim: "[Cockpit / quaresc] 보드가 아니라 에이전트별 티켓·PR·CI·배포 추적 + 검토·메일·런북 패널; 별 72(갤러리 토픽 목록 상위권), push 2026-12-03, MIT, 'herdr 0.9+ 또는 Herdr 앱' 요구, macOS/Linux, jq 필요. 자료: 이미 쓰는 MCP 서버(Linear·Jira·GitHub·GitLab·CircleCI·Datadog·Sentry·Gmail·Calendar) + gh 로그인. 설치는 /plugin install(Claude Code) 또는 curl|sh. 외부 서비스 접근 범위가 넓음. 열·카드 대응은 README 에 서술 없음."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "레포 판 미확인", latest: "herdr 0.9+ 요구(README)"}
    certainty: confirmed
  - url: "https://herdr.dev/layouts/sgomez/herdr-triage/"
    supports: both
    claim: "[Triage / sgomez] 레이아웃. 사이드바 inbox(막힌 에이전트가 맨 위, 오래 기다린 순) + spaces/탭 안정 순서(원격 포함) + 측면 패널(변경, 커밋 그래프, CI 포함 PR, 이슈). 별 9, 갱신 Nov 1, 저장소 sgomez/herdr-triage(라이선스·자료원·실행은 페이지에 없음; GitHub API 403 으로 README·RECIPE 못 읽음). 보드 형태가 아니라 목록형."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/mbaljeetsingh/herdr-tasks/main/README.md"
    supports: both
    claim: "[Tasks / mbaljeetsingh] 저장소 mbaljeetsingh/herdr-tasks(토픽 herdr-layout·herdr-mod, push 2026-11-04, 라이선스 표기 없음). mod 둘: tasks=Files·Changes 옆 패널에 GitHub Projects 보드의 In Progress/In Review/Todo 카드(하위 이슈·검색·보드 전환), usage=상태바에 Claude·Codex 요금제 사용량. 자료: gh CLI(project 스코프), ~/.claude.json·~/.claude/state/rate-limits.json·~/.codex/sessions 읽기, macOS 키체인의 Claude 로그인, 문서화되지 않은 Anthropic usage 엔드포인트 호출. Start=worktree(main 기준) 생성 + 에이전트 시작 + 카드를 In Progress 로 옮김, 'Move to Todo' 도 GitHub 보드를 바꿈 — 이것이 보드 쓰기의 전부. 설치 setup.py 가 main-mods 레이아웃 생성. 판 표기 없음. (작업 파일이 아니라 바깥 GitHub 이슈 기반.)"
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/AshMcConnell/herdr-openspec/main/README.md"
    supports: both
    claim: "[OpenSpec 패널 / AshMcConnell] AshMcConnell/herdr-openspec(별 5, push 2026-12-01, MIT). 포커스된 터미널 저장소의 openspec/changes/ 를 worktree 별로 읽어 변경 행(진행 막대·완료/전체 작업·상태 칩), 제안·설계·tasks·specs 뷰어. 자료: 파일 읽기 + git worktree list + openspec status --json; 15초 폴링. 쓰기: 작업 체크박스를 tasks.md 에서 직접 고침(비교 후 쓰기, 원격은 herdr-core file edit), openspec archive <name> --yes 실행(두 번 확인), 나머지 AI 명령은 에이전트 터미널로 텍스트 전달. 네트워크 추가 없음, 셸 미사용(인자 목록). props folder 로 저장소 고정. 판 표기 없음. 파일에 적힌 작업 목록을 읽고 되쓰는 사례."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev/mods/josedugu/sdd-focused/"
    supports: both
    claim: "[참고: 같은 부류] SDD-Focused(josedugu): 프로젝트의 마크다운 spec 파일을 Pending/Paused/Finished/Canceled 로 나열하고 배정된 에이전트의 라이브 상태·시간을 붙임; 필터·고정·진행 중 표시·한 클릭으로 에이전트 시작. 갱신 Oct 31, 라이선스 페이지에 없음, 저장소 josedugu/sdd-focused. 상세는 읽지 못함."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://github.com/topics/herdr-mod"
    supports: both
    claim: "토픽 herdr-mod 저장소 1,284개(첫 20개만 읽음; 별 순 상위 3.6k~44). 여기 보이는 보드 부류는 quaresc/cockpit(72)뿐. 인기 단위는 GitHub 별(갤러리는 별만 보이고 내려받기 수 없음). 목록의 다른 가까운 부류: bnhan2710/pixel-hq(88, 에이전트=픽셀 펫 레이아웃), herunan/herdr-over9k(50, 할 일 포함), munza/herdr-mods(62, PR·이슈 패널), DnzzL/herdr-automations(46)."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/0cv/herdr-mobile-relay/master/docs/updates.md"
    supports: alternative
    claim: "[2차·간접] 다른 플러그인 문서가 'Herdr 0.7.5 이상 지원, 0.8.2 이후 판은 Claude Code 화면 기반 working 상태 보조 판정 추가'라고 적음 — herdr 판이 올라가며 동작이 바뀐다는 간접 기록. mod 가 판 변경으로 깨졌다는 직접 기록(이슈·공지)은 찾지 못함."
    touches: []
    decides: [OQ5]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
repo_claims: []
unanswered: "상세 페이지(herdr.dev/mods/<owner>/<name>)를 열어 본 것은 Board(herdrdev)·Control Tower·Triage·SDD-Focused·Mission Control Jira 뿐이고 나머지는 GitHub 저장소·README·RECIPE 로 읽었다(상세 페이지 주소 slug 를 몰라 추측 접근은 랜딩으로 떨어짐). 못 읽은 곳: Control Tower·Triage·The Crew Board 의 README·RECIPE(GitHub API 403/요약만), billkiddo README(404), Kanban 갤러리 상세 페이지의 갱신일, 대부분의 갤러리 상세 별·갱신일, 갤러리 목록 마지막 부분 전수. 판 변경으로 mod 가 깨졌다는 직접 기록은 못 찾음(공식 문서는 깨질 수 있다고 전제하고 RECIPE 경로를 둘 뿐이며 안정성 약속 없음). 레포(devbrew)가 쓰는 herdr 판은 조사하지 않음. 이 조사는 repo_claims 없음."

### 조사 8 — blind-spot-prober · R2 · 묶음 3

계약 파일과 audit 의 `## 1. 원문` · `## 2. 질문 전체` 두 절을 읽었고, 그 둘을 framing 으로 삼았다. 전제 번호(P<n>)는 받지 못해 모든 항목의 `touches` 를 빈 배열로 두었다.

가장 무거운 숨은 가정은 셋이다.

- **화면 자리가 herdr 패널 하나라고 본 것.** Claude Code 자체에 플러그인으로 배포되는 mod 가 정식으로 있다(2.1.287 이상). 쓰는 자리는 셋이다.
  - 터미널 · Desktop · VS Code 에 패널을 띄운다.
  - 질문 창 위에 요소를 얹는다(터미널은 12줄까지).
  - 하위 agent 줄(`AgentRow`)을 다시 그린다.
- **「herdr」를 제품 하나로 본 것.** 실제로는 셋이다.
  - herdr-core(`hc`): 레포가 의존하는 것.
  - herdr 앱: mod 패널이 사는 곳.
  - Herdr TUI: 따로 도는 제품이고 에이전트를 공유하지 않는다.
- **에이전트 상태 칸반을 작업 단위 칸반으로 본 것.** 하위 agent 로 도는 리뷰 단계는 hc 에 보이지 않는다.

```yaml
hidden_assumptions:
  - assumption: "「herdr」는 하나의 제품이고, 「devbrew 전체 herdr 필수」는 하나의 설치 요구다"
    why_risky: "세션 담당자 길은 herdr-core(hc)만 있으면 된다. 패널(mod)은 데스크톱 앱이 있어야 한다. 앱은 Linux 에서 데스크톱 세션과 Vulkan 이 필요하고, Intel Mac 은 미리 만든 앱이 없다. 원조 Herdr TUI 를 깐 소비자는 「herdr 를 깔았다」고 여기지만 hc 와 에이전트를 공유하지 않는다. 무엇을 필수로 하는지 가르지 않으면 「깔았는데 안 된다」가 생긴다. 앱 조건이 붙으면 SSH 원격 서버나 헤드리스 리눅스에서 일하는 소비자가 통째로 빠진다."
    evidence:
      - url: "https://herdr.dev/faq"
        supports: current
        claim: "Herdr TUI(원조, 자체 서버)와 새 앱(herdr-core 위)은 서로 다른 프로그램이다. 「The two Herdrs don't share agents」. herdr-core 는 에이전트가 도는 작은 서버다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
      - url: "https://github.com/herdrdev/herdr-app"
        supports: current
        claim: "앱 README: Linux 는 데스크톱 세션과 동작하는 Vulkan 드라이버가 필요하고, Intel Mac 은 미리 만든 앱이 없어 소스 빌드다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
  - assumption: "현황 · 산출물 · 리뷰 배경을 그릴 「네이티브」 자리는 herdr 패널뿐이다(라운드 4 의 「네이티브 기능」을 herdr 쪽으로 읽음)"
    why_risky: "Claude Code 에 자체 mod 체계가 정식으로 있다. mod 는 플러그인으로 마켓플레이스에서 깔리고 플러그인 판 올림으로 갱신된다. 쓰는 자리는 셋이다. ① 터미널 · Desktop · VS Code 에 패널을 띄운다. ② 질문 창(AskUserQuestion) 위에 요소를 얹는다. ③ 하위 agent 줄(AgentRow)을 그린다. 이 후보를 보지 않고 OQ5 를 닫으면 대가가 셋이다. 배포 경로가 devbrew 와 다른 패널을 고른다. 질문 창과 배경이 다른 창으로 갈라진다(사용자가 원한 「한곳」의 반대). 하위 agent 를 보이게 하려고 OQ2 에서 세션으로 옮겨야 한다는 압력도 생긴다. 라운드 4 의 「일단 네이티브 기능을 쓰고」가 herdr 를 뜻하는지 Claude Code 를 뜻하는지는 원문만으로 갈리지 않는다."
    evidence:
      - url: "https://code.claude.com/docs/en/plugins/mods/overview.md"
        supports: alternative
        claim: "mod 는 마켓플레이스에서 플러그인으로 깔리고, 패널 · 질문 창 위 띠를 그린다. 터미널(편집기 내장 터미널 포함)에서 터미널은 v2.1.287 이상이면 기본으로 켜진다. claude -p 에서는 그리지 않는다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
      - url: "https://code.claude.com/docs/en/plugins/mods/reference.md"
        supports: alternative
        claim: "그리는 자리 Pane · AskUserQuestion 은 Terminal · Desktop · VS Code 에서 그려진다. AgentRow(하위 agent · teammate 줄)도 있다. agent.spawn 이벤트로 시작하는 하위 agent 의 모델을 고를 수 있다. 질문 창 위 요소는 터미널에서 12줄, Desktop · VS Code 에서 48줄까지다."
        touches: []
        decides: [OQ5, OQ2]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
  - assumption: "herdr 의 에이전트 상태를 모으면 「단위별로 잘 구분된」 칸반이 된다"
    why_risky: "herdr 의 상태는 터미널 하나에 하나다. 그 상태는 프로그램이 OSC 7501 로 스스로 알린 값이다. 공식 board 예시의 칸도 작업 단위가 아니라 에이전트 상태(Needs you · Working · Done · Idle)다. 그래서 두 가지가 생긴다. ① 하위 agent 로 도는 통합 리뷰 · 옮김 대조 · 품질 게이트 단계는 hc 목록에 아예 나타나지 않는다. ② 로드맵 · 에픽 · 태스크 칸은 git 과 기계 상태에서 따로 계산해 맞춰야 한다. 두 원천을 잇는 키(라벨 등)가 어긋나면 칸반이 실제 진행과 다르게 보인다. 공식 예시의 관찰 시간도 앱을 다시 띄우면 초기화된다."
    evidence:
      - url: "https://herdr.dev/layouts/herdrdev/board/"
        supports: current
        claim: "Herdr 공식 예시 board 는 칸이 에이전트 상태 넷이다. 과제를 만들거나 카드를 끌 수 없다. 관찰 시간은 다시 띄우면 초기화되어 실제 작업 시간이 아니다. 「Layouts aren't reviewed by Herdr」."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
      - url: "https://herdr.dev/core/"
        supports: current
        claim: "상태는 프로그램이 OSC 7501 로 스스로 알린 값이다. 「herdr-core draws nothing and guesses nothing」, 화면 긁기나 알려진 에이전트 목록은 없다. 곧 터미널이 아닌 하위 agent 는 상태를 가질 자리가 없다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
  - assumption: "herdr mod 를 소비자에게 배포 · 갱신하는 일은 플러그인을 배포 · 갱신하는 일과 같다"
    why_risky: "herdr mod 는 홈 폴더의 herdr 설정 폴더 아래 파일이고 Claude Code 플러그인 캐시 밖이다. herdr 의 설치 모델은 「내 에이전트가 줄 하나를 복사해 옆에 넣는다」이고, 「Shipped」 mod 만 앱 시작 때 갱신된다. 그래서 devbrew 판이 올라도 소비자의 mod 는 옛 판에 머물 수 있다. 상태 데이터 형식(생산자, 플러그인)과 mod(소비자)가 어긋나도 알릴 장치가 없다. 사용자의 에이전트가 그 mod 를 고쳐 쓰면 devbrew 판과 갈라진다."
    evidence:
      - url: "https://herdr.dev/mods"
        supports: current
        claim: "설치는 「Copy one line and your agent adds it next to yours」. 깔린 mod 의 갱신 방법은 적혀 있지 않다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
      - url: "https://github.com/herdrdev/herdr-app"
        supports: current
        claim: "「Shipped layouts and mods update on start」, 그래서 구조를 바꾸려면 먼저 복제하라고 한다. 「Mods are trusted code, not sandboxed extensions」."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
  - assumption: "「herdr 없이 도는 대체 경로를 걷어 낸다」는 걷어 낼 갈래가 여럿이고, 필수화의 비용은 그 갈래만큼이다"
    why_risky: "레포에서 herdr 유무로 갈라지는 길은 지휘의 계획 · 구현 담당자 하나뿐이다. quality-gates · project-init 은 herdr 를 쓰지 않는다. 그래도 「전체 필수」면 기능상 쓸모없는 문을 그 둘에 단다. Claude Code 가 도는 자리(IDE 확장 · Desktop · 웹 · CI)에서 쓰던 소비자도 빠진다. 지금은 「설치를 요구하거나 멈추지 않는다」가 계약이고, 시험 여럿이 그 문구를 고정한다. 그래서 필수화는 문구 교체가 아니라 계약을 뒤집는 일이다."
    evidence:
      - url: "https://code.claude.com/docs/en/overview"
        supports: current
        claim: "Claude Code 는 터미널 · IDE 확장 · Desktop 앱 · 웹, 그리고 CI(GitHub Actions · GitLab)에서 돈다. 이 표면들에서는 터미널 앞의 herdr 를 전제할 수 없다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
  - assumption: "리뷰어를 세션으로 옮겨도 「쓰기 권한 없음」과 판정의 독립성이 그대로 따라온다"
    why_risky: "지금의 쓰기 차단은 agent 정의의 tools 줄이 강제한다. 세션으로 옮기면 그 차단을 띄우는 명령의 인자(--tools · --disallowedTools · --agent)로 새로 걸어야 한다. 지금 띄우는 명령 꼴에는 그런 인자가 없다. 세션 담당자는 꼬리표 없는 말을 사용자의 직접 지시로 따르게 되어 있다. 그러면 판정 중인 리뷰어 세션에 사용자가 말을 걸어 판정에 끼어들 수 있다. 하위 agent 일 때는 없던 경로다."
    evidence:
      - url: "https://code.claude.com/docs/en/cli-reference"
        supports: both
        claim: "CLI 에 --agent(세션에 agent 지정) · --tools · --disallowedTools 인자가 있다. 세션 쪽 도구 제한은 띄우는 인자로 거는 것이고 정의 파일이 걸어 주지 않는다. --agent 가 정의의 tools 제한을 주 세션에 그대로 거는지는 확인 못 했다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: uncertain
  - assumption: "답은 질문 창, 배경은 패널로 두어도 승인 판정은 지금처럼 사람의 답을 가려낸다"
    why_risky: "「한곳」 압력이 「패널에서 답한다」로 번지는 순간이 위험하다. herdr mod 와 Claude Code mod 는 둘 다 권한 제한 없이 터미널에 글을 보내고, Claude Code mod 는 프롬프트를 대신 제출할 수도 있다. 레포 스스로 「다른 프로그램이 리더 터미널에 글쇠를 넣어 고른 답은 기록에서 사람 답과 갈리지 않는다」를 재지 못한 것으로 적어 두었다. 승인 · 머지 게이트의 배경을 패널에 모으는 설계가 그 구멍을 넓힐 수 있다."
    evidence:
      - url: "https://code.claude.com/docs/en/plugins/mods/overview.md"
        supports: current
        claim: "mod 는 「submit a prompt as if you had typed it」, 「approve a tool call before you're asked」를 할 수 있다(내장 guard 가 막는 경우 빼고). 샌드박스 밖에서 돈다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
  - assumption: "자리별 모델 · 추론 강도를 보이고 「가장 센 모델」을 설정으로 바꾸는 요구는 데이터만 모으면 된다"
    why_risky: "framing 이 확인한 hc JSON 칸(이름 · 부모 · 상태 · 작업 폴더 · 라벨)에는 모델이나 강도가 없다. 라벨로 싣는다면 「요청한 값」이지 실제로 돈 모델이 아니다. 하위 agent 는 hc 에 나타나지도 않는다. 레포 규칙도 이 요구와 부딪친다. 판정 agent 의 모델은 리더가 고르지 않는다. 생각 깊이는 다루지 않는다. 모델 이름은 문서에 박지 않는다. 이미 review_model 설정이 있어서 「가장 센 모델 설정」을 새로 만들면 같은 일을 하는 설정이 둘 생긴다."
    evidence:
      - url: "https://code.claude.com/docs/en/plugins/mods/reference.md"
        supports: both
        claim: "Claude Code mod 의 agent.spawn 훅은 시작하는 하위 agent · teammate 의 모델을 바꿀 수 있다(next({...e, model})). 모델을 보이고 바꾸는 자리가 herdr 가 아니라 Claude Code 안에 있다. 다만 그 길은 판정 agent 모델 규칙과 부딪칠 수 있다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
failure_modes:
  - mode: "herdr 쪽 판 변경으로 패널이 조용히 비거나 깨진다. 대체 경로를 걷어 냈으니 볼 길이 없다."
    trigger: "앱이 백그라운드에서 스스로 갱신되면서 mod API · 설정 폴더 · hc 출력 꼴이 바뀐다(1.0 이전, 호환 약속 없음, GitHub releases 비어 있음). devbrew 는 herdr 판을 재지 않으므로 소비자 환경의 판을 모른다."
    evidence:
      - url: "https://github.com/herdrdev/herdr-app"
        supports: current
        claim: "「Installed releases update automatically in the background」. README 에 판 번호나 안정성 문구가 없다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
      - url: "https://github.com/herdrdev/herdr-app/releases"
        supports: current
        claim: "releases 페이지에 「There aren't any releases here」. 공개된 변경 기록으로 깨지는 변경을 미리 알 길이 약하다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
  - mode: "원격 서버에서 일하는 소비자의 칸반이 빈다"
    trigger: "레포와 담당자 세션이 SSH 로 붙인 기계에 있다(hc machine add · hc run --on). hc 목록에는 원격 터미널이 뜬다. 하지만 패널 mod 는 로컬 데스크톱에서 돌아서, git · 기계 상태 파일 · 상태 브랜치를 원격에서 읽을 길이 따로 필요하다. framing 대로 로드맵은 다른 서버 세션을 다루지 않고, 이 기계에는 원격 머신이 없어 확인도 안 됐다."
    evidence:
      - url: "https://herdr.dev/core/"
        supports: current
        claim: "SSH 로 서버 · VM 을 더하면 원격 터미널이 같은 목록에 나타나고 hc run --on 으로 실행한다. 목록이 통합될 뿐, 파일까지 통합된다는 말은 없다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: uncertain
  - mode: "상태 칸이 거짓을 보인다(working 에 고정, 막힘을 못 봄)"
    trigger: "Claude Code 가 OSC 7501 을 내지 않는 옛 판이다(2.1.295 에 들어옴). 또는 소비자가 herdr 안에서 tmux 를 쓴다. 또는 권한 창 대기가 blocked 로 바뀌지 않는다. herdr 는 이 문제를 Codex 에 대해서만 고친 기록이 있다."
    evidence:
      - url: "https://herdr.dev/faq"
        supports: current
        claim: "「Agents running inside tmux within Herdr can't report status」. 옛 에이전트 판은 상태를 알리지 않을 수 있다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
      - url: "https://dev.classmethod.jp/en/articles/20261009-cc-updates-v2-1-295/"
        supports: current
        claim: "Claude Code 2.1.295 부터 OSC 7501 Program Status Protocol 을 지원한다. 그 전 판은 상태를 내지 않는다."
        touches: []
        decides: [OQ2]
        source_kind: secondary
        checked_at: "2026-12-06"
        certainty: confirmed
  - mode: "공개 갤러리 후보 위에 지으면 검토되지 않은 남의 코드를 소비자 전원에게 싣게 된다"
    trigger: "OQ5 에서 갤러리의 칸반 · 보드 mod 를 바탕으로 고른다. 그 mod 들은 별 1–26, 설명 없음, 검토 없음이고, 홈 폴더 · 프로그램 실행 · 네트워크 권한을 가진 trusted code 다. 작성자가 손을 떼면 devbrew 가 남의 코드를 떠안는다."
    evidence:
      - url: "https://herdr.dev/mods"
        supports: current
        claim: "갤러리 1,503개. Kanban · Kanban Drawer · Board · Herdboard · Crew Board · Agent Board 등은 이름만 있고 설명이 없다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: confirmed
  - mode: "도표 필수 문서를 패널에서 못 그려 「한곳」이 깨지고 두 번째 보기 경로가 생긴다"
    trigger: "diagram-design 이 문서마다 새로 만드는 도표를 herdr mod 가 싣는 방법이 mod 폴더의 파일뿐이다. 글자열 SVG · Mermaid 는 확인 못 했다. 그러면 실행 중에 홈 설정 폴더에 파일을 써 넣어야 하거나, 결국 다른 창으로 열게 된다."
    evidence:
      - url: "https://herdr.dev/docs/mods"
        supports: current
        claim: "공식 mods 문서 페이지에 UI 요소 · 마크다운 · 표 · 이미지 · SVG · 권한 · API 안정성에 관한 기술이 없다. 도표 표시 능력이 문서로 보장되지 않는다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-06"
        certainty: uncertain
confidence: 0.75
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "## 무엇으로 돌리나 — 표의 「쓰기 권한 없는 리뷰어(통합 리뷰어 · 옮김 대조) | 하위 agent — agent 정의의 `tools:` 가 쓰기를 막는다」"
    line: 12
    claim: "hc 로 갈라지는 길은 계획 · 구현 담당자뿐이다. 리뷰어와 품질 게이트는 hc 가 있어도 하위 agent 다. 쓰기 차단의 강제 지점은 agent 정의 파일이다(integration-reviewer.md · relay-checker.md 의 `tools: Read, Grep, Glob`). 세션으로 옮기면 이 강제 지점이 사라진다."
    touches: []
    decides: [OQ2]
  - id: RC2
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "「둘 중 하나라도 없으면 하위 agent 길로 간다 — 「herdr 가 없어 하위 agent 로 보낸다」 를 한 줄 알리고, 설치를 요구하거나 멈추지 않는다.」"
    line: 17
    claim: "지금 계약은 herdr 가 없으면 멈추지 않고 하위 agent 로 내려가는 것이다. 필수화는 이 계약을 뒤집는다."
    touches: []
    decides: [OQ2]
  - id: RC3
    path: "plugins/spec-distill/tests/test_team_docs.py"
    anchor: "test_readme_prerequisites_recommend_herdr_core — (\"**herdr-core**\", \"권장\", \"없으면 계획 · 구현 담당자는 하위 agent 로 돈다\", \"`hc --skill`\")"
    line: 492
    claim: "README 의 「권장」과 하위 agent 대체 문구를 시험이 고정한다. test_conductor_dispatch_reference.sh:111 은 「둘 중 하나라도 없으면 하위 agent 길로 간다」를, test_epic_conductor_skill.sh:256 은 「herdr-core 가 없으면 하위 agent」를 고정한다. 필수화는 이 락들을 함께 바꿔야 한다."
    touches: []
    decides: [OQ2]
  - id: RC4
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 권장 도구 — 「이 절은 표가 아니고 `check_deps.py` 가 판을 재지 않는다.」"
    line: 34
    claim: "의존 표에는 herdr-core 만 「권장」으로 있고 판을 재지 않는다. herdr 앱(mod 패널의 실행 환경)은 의존 기록에 아예 없다. 필수화한 뒤에도 소비자 환경의 herdr 판을 모르면 판 변경으로 깨진 것을 알아챌 장치가 없다."
    touches: []
    decides: [OQ2, OQ5]
  - id: RC5
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 세션 기록 — 「③ 다른 세션이나 프로그램이 리더의 터미널에 글쇠를 넣어 고른 답(기록에서 사람 답과 갈리지 않는다)」"
    line: 30
    claim: "승인 판정이 프로그램이 넣은 답을 사람 답과 가르지 못한다는 사실을 레포가 이미 재지 못한 것으로 적어 두었다. 패널(제한 없는 코드)이 답의 경로에 끼면 이 구멍이 실제 경로가 된다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "### 세션 꼬리 — 「꼬리표 없이 들어온 말은 사용자가 이 세션에 직접 한 말이다 — 그 말을 따르고」"
    line: 116
    claim: "세션 담당자는 사용자가 직접 말을 걸 수 있게 설계되어 있다. 리뷰어를 이 틀로 옮기면 판정 중에 사용자의 말이 들어올 수 있다. 하위 agent 리뷰어에는 없던 경로다."
    touches: []
    decides: [OQ2]
  - id: RC7
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "## 세션 담당자 — 띄우는 명령의 꼴 `hc run --bg --json --name <이름> ... claude --model <모델> \"<보낸 글 파일 절대경로> 를 읽고 그대로 한다.\"`"
    line: 90
    claim: "세션을 띄우는 명령에는 모델 인자만 있고 도구 제한 인자가 없다. 읽기 전용 리뷰어를 세션으로 옮기려면 쓰기 차단을 걸 새 장치가 필요하다."
    touches: []
    decides: [OQ2]
  - id: RC8
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**모델 고르기.** — 「판정에 들어가는 agent ... 리더가 모델을 고르지 않는다」 · 「생각 깊이는 다루지 않고」 · 「모델 이름은 문서에 박지 않는다」"
    line: 25
    claim: "옆 세션이 전한 요구(자리별 추론 강도 표시 · 가장 센 모델을 설정으로)는 지금 규칙 셋과 부딪친다. 판정 agent 모델 비선택, 생각 깊이 미취급, 모델 이름 미기재다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/scripts/repo_defaults.py"
    anchor: "TEXT_KEYS = (\"test_command\", \"review_model\")"
    line: 33
    claim: "리뷰 모델을 정하는 레포 · 로드맵 설정 review_model 이 이미 있다(ROADMAP_LAYER_KEYS 에도 있음). 「가장 센 모델 설정」을 새로 만들면 같은 일을 하는 설정이 둘 생길 위험이 있다."
    touches: []
    decides: []
  - id: RC10
    path: "CLAUDE.md"
    anchor: "## 플러그인 — 「판 올림: ... `plugins/<X>/` 아래 파일 ... 이나 X 가 심볼릭 링크로 싣는 `shared/` 파일을 바꾸는 PR 이다. 설치본은 판 문자열로 갱신을 알아챈다.」"
    claim: "devbrew 의 갱신 감지는 플러그인 폴더 안 파일에만 닿는다. herdr 설정 폴더 아래 깔리는 mod 는 이 판 올림 체계 밖이다. 플러그인과 mod 의 판이 어긋나도 설치본이 알아챌 길이 없다."
    touches: []
    decides: [OQ5]
```

확인 못 한 것:
- `--agent` 로 띄운 세션에 agent 정의의 `tools:` 제한이 그대로 걸리는지.
- 원격 머신에서 herdr mod 가 그 기계의 파일을 읽을 수 있는지.
- herdr 패널에 글자열 SVG · Mermaid 를 그릴 수 있는지.

이 셋은 근거 항목에 `uncertain` 으로 표시했다.

Sources:
- [herdr FAQ](https://herdr.dev/faq)
- [herdr-core](https://herdr.dev/core/)
- [herdr mods docs](https://herdr.dev/docs/mods)
- [herdr mods gallery](https://herdr.dev/mods)
- [herdr board layout](https://herdr.dev/layouts/herdrdev/board/)
- [herdr-app README](https://github.com/herdrdev/herdr-app)
- [herdr-app releases](https://github.com/herdrdev/herdr-app/releases)
- [Claude Code mods overview](https://code.claude.com/docs/en/plugins/mods/overview.md)
- [Claude Code mods reference](https://code.claude.com/docs/en/plugins/mods/reference.md)
- [Claude Code mods interface](https://code.claude.com/docs/en/plugins/mods/interface.md)
- [Claude Code overview](https://code.claude.com/docs/en/overview)
- [Claude Code CLI reference](https://code.claude.com/docs/en/cli-reference)
- [Claude Code plugins reference](https://code.claude.com/docs/en/plugins-reference)
- [Claude Code 2.1.295 OSC 7501 (classmethod)](https://dev.classmethod.jp/en/articles/20261009-cc-updates-v2-1-295/)

### 조사 9 — steelman-builder · R2 · 묶음 4

```yaml
case_for_alternative:
  statement: "herdr 패널을 유일한 화면으로 두고 herdr 필수도 그대로 둔다. 다만 대시보드에 싣는 자료와 herdr mod 의 배달은 Claude Code 플러그인 배포 경로(플러그인 훅 · Claude Code mod 의 화면 아닌 기능)가 맡고, herdr 쪽에는 얇은 그리기 mod 만 둔다."
  strongest: "goal 의 「현황을 따라갈 수 있어야」 는 빠짐 없는 상태를 요구한다. 그런데 hc 는 터미널만 보고 상태 값은 넷이다. herdr 를 필수로 해도 하위 agent 로 남는 일이 있다 — 쓰기 금지 리뷰어(통합 리뷰어 · 옮김 대조)와 품질 게이트 담당자(RC1)다. 이들은 hc 목록에 영영 나오지 않는다. Claude Code 쪽은 이들을 본다. 플러그인 hooks.json 에 SubagentStart · SubagentStop 훅을 실을 수 있고 agent_id · agent_type 을 받는다. mod 의 agent.spawn 은 모델까지 보고 바꾼다(P11). 배포도 갈린다. devbrew 는 Claude Code 마켓플레이스라 설치본이 판 문자열로 갱신된다(RC7). herdr mod 는 herdr 설정 폴더에 놓이는 파일이라 그 갱신 사슬 밖에 있다. 정본을 플러그인 안에 두고 동기화하면 이 이음매가 닫힌다. 그리고 1.0 이전이고 호환 약속이 없는 herdr 가 바뀌어도 깨지는 범위가 얇은 그리기 층으로 줄어든다."
case_for_current:
  strongest: "goal 은 「대시보드 하나」 이고 원문 문제는 「병렬로 돌고 여러 곳에 흩어져」 다. 여러 터미널 · 여러 공간 · SSH 로 붙인 다른 머신을 한 창에서 보는 자리는 herdr 하나뿐이다. Claude Code mod 의 Pane 은 세션마다 따로 그려진다. 세션 사이에 나누는 `$.store` 도 한 기계의 로컬 세션끼리만 나눈다. 지휘자가 hc 로 띄우는 담당자 세션은 이미 hc 의 JSON 과 바뀜 스트림에 잡힌다. herdr mod 는 exec · watchFolder 로 roadmap_status.py --json(RC6)을 직접 읽을 수 있다. 도표는 diagram-design 의 SVG 내보내기가 브라우저 없이 되고, herdr 의 image(path) 가 SVG 를 싣는다. 반면 Claude Code 터미널은 Svg 를 그리지 않고 Image(PNG)만 그려서 Playwright 가 하나 더 필요하다. Claude Code mod 층을 더하면 따로 막히는 조건이 붙은 런타임이 둘째로 생긴다. 그 조건은 v2.1.287 이상 · disableAllHooks · 조직 정책 · `-p` 에서 그리지 않음이다. 이는 P4 의 「길이 갈라지는 곳이 없게」 와 반대 방향이다."
premise_refutation:
  hits: []
premise_list_challenge: "(1) 라운드 3 질문의 사실 전제 「herdr 패널은 HTML 을 못 그립니다」 는 반쯤 틀렸다. 설치본 형 정의에 TextView.html 이 있다 — CSS 없이 HTML 을 그리고, 마크다운 속 raw HTML 도 기본으로 그린다. P3 의 결정 자체는 흔들리지 않는다. diagram-design 의 산출물은 CSS 를 쓰는 HTML 안에 SVG 를 넣은 꼴이라 어차피 그대로는 못 그리기 때문이다. 대신 「도표는 SVG 파일로 내보내 싣는다」 는 전제가 목록에 빠져 있다(P9 와 P3 사이). (2) P4 「한 자리」 와 P6 「답은 Claude Code 질문 창」 이 맞물리려면 「한 자리」 가 같은 창인지 같은 패널인지 정해야 한다. Claude Code TUI 는 herdr 터미널 안에서 돌므로 같은 창으로 읽으면 충돌이 없다. 전제 목록은 이 낱말을 정하지 않는다. (3) 의심 방향의 「herdr 없이 도는 대체 경로를 걷어 낸다」 에는 「무엇이 대체 경로인가」 가 빠져 있다. 레포에서 herdr 유무로 갈리는 길은 계획 · 구현 담당자 하나다(RC1 · RC2). 쓰기 금지 리뷰어 · 품질 게이트의 하위 agent 는 herdr 의 대체가 아니라 본 길이다. 쓰기 금지는 agent 정의의 tools: 가 보장한다(RC5). hc 로 띄운 세션에는 이 장치가 없다. `claude --agent` 로 정의를 실을 수는 있지만 tools: 제한이 걸리는지는 확인하지 못했다. 이 경계는 OQ2 의 몫이다. (4) 전제 목록에 없는 두 가지다. ① herdr mod 의 설치 · 갱신 경로 — 플러그인 캐시 밖이라 판 문자열 갱신을 따라가지 않는다(RC7). ② herdr 의 판 호환 — 1.0 이전이고 약속 문구가 없다. P1(소비자 대상)과 P5(필수)를 함께 놓으면 덮지 못하는 소비자가 생긴다 — Intel Mac 은 소스로 빌드해야 하고, Linux 는 데스크톱 세션과 Vulkan 이 필요하다. P5 는 배제를 받아들였지만 그 범위가 어디까지인지는 전제에 없다. (5) P10 의 「상태 데이터의 재료」 에서 herdr 가 낼 수 있는 축은 터미널 · 세션 · 머신이다. P8 의 칸반 단위(로드맵 · 에픽)는 git 에서 계산된다(RC6). 반증은 아니고 재료의 경계를 알리는 것이다. (6) 닫힌 경로 공시(규칙 9): 「Claude Code mod 를 화면으로」 는 P3 · P5 가 닫았다. 그 길이 이기는 자리는 셋이다 — 질문 창 위 요소(터미널 12줄 · Desktop/VS Code 48줄)로 배경을 답하는 바로 그 자리에 보일 수 있다, Desktop · VS Code 까지 닿는다, 마켓플레이스로 함께 배포된다. 그래도 goal 의 「하나」 를 여러 세션 · 머신에 걸쳐 채우지 못해 최선으로 판단하지 않는다. 입력 반복 감지: 같은 입력을 받은 기억 없음."
recommendation: refined
refined_takes: "원안에서 취하는 것: herdr 패널 하나를 유일한 화면으로 둔다(P3). hc ls · events 를 터미널 · 세션 · 머신 축의 재료로 쓴다. 칸반의 로드맵 · 에픽 단위는 herdr mod 가 exec 로 roadmap_status.py --json 을 읽어 그린다. 도표는 diagram-design `/diagram-design:export-diagram --svg-only --system-fonts` 로 SVG 파일을 내 herdr image(path) 로 싣는다 — Playwright 가 필요 없다. 답은 지금 질문 창으로 받는다(P6). 대안에서 가져올 것: herdr mod 소스는 플러그인 폴더 안에 정본으로 두고, 판 문자열을 기준으로 herdr 설정 폴더에 깔고 갱신하는 걸음을 둔다. hc 가 못 보는 하위 agent 는 플러그인 settings 훅(SubagentStart/Stop)이 상태 파일에 적고, herdr mod 가 watchFolder 로 읽는다. hc 판을 진입에서 확인한다(1.0 이전이라). OQ5: 근거는 「갤러리 mod 를 그대로 쓰지 않고 herdr 기본 부품 위에 얇은 새 mod 를 짓는다」 쪽으로 기운다 — 갤러리 칸반의 카드는 에이전트 상태라 devbrew 단위를 담지 않는다. 다만 사용자가 「그대로 가져다 쓸지는 좀더 생각해보자」 고 했으니 결정은 열어 둔다."
refined_drops: "버리는 것: Claude Code mod 는 화면으로도, 관측 층으로도 쓰지 않는다. 관측은 settings 훅으로 충분하고, 런타임을 둘 만들지 않는다. 「대체 경로를 걷어 낸다」 를 devbrew 전체의 하위 agent 로 넓히는 해석도 버린다. 걷어 낼 것은 conductor-dispatch 의 「hc 가 없으면 하위 agent 로」 대체(RC2) 하나다. 쓰기 금지 리뷰어 · 품질 게이트의 하위 agent 는 본 길이므로 남기기를 권한다 — 확정은 OQ2 에서 사용자가 한다. hc 의 상태 값 넷만으로 칸반을 짓는 안도 버린다."
evidence:
  - url: "https://code.claude.com/docs/en/plugins/mods/overview.md"
    supports: alternative
    claim: "Claude Code mod 는 마켓플레이스에서 플러그인으로 깔린다. 터미널은 v2.1.287, Desktop 은 v2.1.286 부터다. `claude -p` 에서는 훅만 돌고 그리지 않는다. 샌드박스가 없고 다른 세션에 메시지를 보낼 수 있다. disableAllHooks · allowManagedModsOnly 로 꺼진다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "claude-code 2.1.332(dependencies.md 잰 판)", latest: "이 기계 2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/mods/interface.md"
    supports: current
    claim: "요소마다 그리는 앱이 다르다 — Svg 는 Desktop · VS Code 만, Image(PNG)는 터미널만, Markdown 은 어디서나 그린다. `$.store` 는 한 기계의 로컬 세션끼리만 나누고, 클라우드 세션에서는 다른 기계에 둔 값을 못 읽는다."
    touches: [P4, P9]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/mods/reference.md"
    supports: alternative
    claim: "그리는 자리에 AskUserQuestion(질문 창 위 요소: 터미널 12줄 · Desktop/VS Code 48줄)과 AgentRow(v2.1.326 이상)가 있다. agent.spawn 은 하위 agent 가 시작될 때 일어나고 모델을 바꿀 수 있다. `$.store` 는 합계 4 MiB 다."
    touches: [P6, P7, P11]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev/faq"
    supports: both
    claim: "herdr 앱은 macOS(Apple silicon) · Linux(x86_64 · arm64) · Windows(x86_64)를 들고 Intel Mac 은 목록에 없다. 다른 기계는 SSH 로 붙는다. 원조 Herdr TUI 와 앱은 에이전트를 공유하지 않는다. 호환 · 판 약속 문구는 없다."
    touches: [P1, P5, P8]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-app"
    supports: alternative
    claim: "Linux 는 데스크톱 세션과 동작하는 Vulkan 드라이버가 필요하다. Intel Mac 은 소스로 빌드해야 한다. mod 는 샌드박스가 없는 믿는 코드다. 판 · 안정성 약속은 없다."
    touches: [P1, P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks.md"
    supports: both
    claim: "SubagentStart · SubagentStop 훅이 있고 agent_id · agent_type 을 받는다. 플러그인 hooks/hooks.json 에 실어 함께 배포할 수 있다. 이 훅으로 hc 가 못 보는 하위 agent 를 mod 없이 기록할 수 있다."
    touches: [P4, P10]
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/cathrynlavery/diagram-design/HEAD/README.md"
    supports: current
    claim: "diagram-design 은 CSS 와 폰트를 담은 HTML 파일 하나에 SVG 를 넣어 낸다. SVG 내보내기(--svg-only, --system-fonts)는 브라우저가 필요 없다. PNG 내보내기는 Playwright 와 chromium 을 요구한다."
    touches: [P3, P9]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "file://~/.config/herdr-app/gpui-kit.d.ts"
    supports: current
    claim: "herdr 의 TextView 는 html(id, html) · markdown(id, markdown) 을 가진다. 「Rich HTML or Markdown text. CSS in HTML is not supported.」 svg(path) · image(path) 는 앱 폴더 기준 경로로 SVG · PNG 를 싣는다. 같은 폴더의 herdr.d.ts 에 exec · watchFolder 가 있다."
    touches: [P3, P9, P10]
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/cli-reference.md"
    supports: both
    claim: "`claude --agent <이름>` 으로 세션을 agent 정의로 띄울 수 있다. 그 정의의 tools: 제한이 세션에 걸리는지는 이 표에서 확인하지 못했다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "## 무엇으로 돌리나"
    line: 11
    claim: "hc 유무로 갈리는 것은 「계획 · 구현 담당자」 줄 하나다. 「쓰기 권한 없는 리뷰어 — 하위 agent — agent 정의의 `tools:` 가 쓰기를 막는다」 와 「품질 게이트 담당자 — 하위 agent」 는 herdr 와 무관하게 하위 agent 다."
    touches: [P5]
    decides: [OQ2]
  - id: RC2
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**hc 가 있다는 것.**"
    line: 17
    claim: "지금의 대체 경로가 이것이다 — 「둘 중 하나라도 없으면 하위 agent 길로 간다 … 설치를 요구하거나 멈추지 않는다」. herdr 필수로 걷어 낼 대상은 이 한 자리다."
    touches: [P5]
    decides: [OQ2]
  - id: RC3
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 권장 도구"
    line: 34
    claim: "herdr-core(hc)는 표 밖의 「권장」 이고 check_deps.py 가 판을 재지 않는다(본 판 hc 0.1.21). 필수로 바꾸려면 표에 들어가 강도 「멈춤」 이 되어야 한다."
    touches: [P5]
    decides: []
  - id: RC4
    path: "plugins/"
    anchor: "Grep 「herdr」 — spec-distill 아래 8파일에만 13건"
    claim: "quality-gates · project-init 플러그인 파일에는 herdr 가 나오지 않는다. Grep 은 심볼릭 링크를 건너뛰므로 이 수는 하한이다."
    touches: [P5]
    decides: []
  - id: RC5
    path: "plugins/spec-distill/agents/doc-critic.md"
    anchor: "tools: Read, Grep, Glob"
    line: 14
    claim: "리뷰어의 쓰기 금지는 agent 정의 frontmatter 의 tools: 로 보장된다(integration-reviewer · relay-checker · doc-recritic 도 같다). hc 로 띄운 세션으로 옮기면 이 보장을 다른 수단으로 다시 세워야 한다."
    touches: []
    decides: [OQ2]
  - id: RC6
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "\"\"\"roadmap_status.py — 로드맵과 git 을 읽어 에픽별 단계 · 경고 · 정보를 낸다."
    line: 3
    claim: "칸반의 로드맵 · 에픽 단위 자료는 git 에서 계산되고 `--json`(1481행)으로 나온다. herdr 의 상태 값이 이 자료를 대신하지 못한다. 갤러리 mod 가 읽는 자료도 아니다."
    touches: [P8, P10]
    decides: [OQ5]
  - id: RC7
    path: "CLAUDE.md"
    anchor: "설치본은 판 문자열로 갱신을 알아챈다."
    claim: "플러그인 설치본의 갱신은 판 문자열로 일어난다. herdr 설정 폴더에 놓이는 mod 파일은 이 사슬 밖이라 깔고 갱신하는 걸음을 따로 지어야 한다."
    touches: []
    decides: []
```

전제 반증은 없다(hits: []). 그래서 「바꾸기(switched)」 는 내지 않았고, 원안을 다듬는 「다듬기(refined)」 를 권한다.

**핵심**
- herdr 패널 하나를 화면으로 두는 원안이 goal 의 「대시보드 하나」 에 맞는다. 여러 세션과 SSH 로 붙인 머신을 한 창에서 보는 자리는 herdr 뿐이다.
- 걷어 낼 대체 경로는 지휘자의 「hc 가 없으면 하위 agent 로」(RC2) 하나다.
- herdr 가 못 보는 하위 agent 는 플러그인의 settings 훅(SubagentStart · SubagentStop)으로 메운다. Claude Code mod 는 쓰지 않는다.
- herdr mod 를 플러그인에서 herdr 설정 폴더로 깔고 갱신하는 걸음이 새로 필요하다.

**본체가 직접 확인하지 않았던 (3)은 이번에 1차 자료로 확인했다**
- Linux 는 데스크톱 세션과 Vulkan 이 필요하다.
- Intel Mac 은 미리 만든 앱이 없어 소스로 빌드해야 한다.
- 원조 TUI 와 새 앱은 에이전트를 공유하지 않는다.

**본체 전제의 틀린 점 하나**
- 「herdr 패널은 HTML · CSS · 웹뷰를 못 쓴다」 는 반쯤 틀렸다. 설치본 형 정의(`~/.config/herdr-app/gpui-kit.d.ts`)에 TextView.html 이 있어 HTML 을 그린다. CSS 만 못 쓴다.

**확인하지 못한 것**
- `claude --agent` 로 띄운 세션에 agent 정의의 tools: 제한이 걸리는지.

### 조사 10 — orchestrator · R2 · 묶음 4

본체가 조사 5–9 의 주장을 1차 자료에서 직접 본 것(2026-12-06). 받은 웹 글은 자료로만 썼다.

- 설치본 `~/.config/herdr-app/gpui-kit.d.ts` 20770행: 「Rich HTML or Markdown text. CSS in HTML is not supported.」 · 20329 · 20338행 `svg(path)` · `image(path)` — 글자열 SVG 를 받는 함수는 없다.
- 설치본 `~/.config/herdr-app/herdr.d.ts` 14행 `exec(command, args?, options?: { cwd?, on?, timeout? })` · 554행 `watchFolder(path)`.
- 설치본 `~/.config/herdr-app/AGENTS.md` 39행: 「You can't: use HTML, CSS, a web view, Node APIs or `setTimeout`」 — 형 정의의 `TextView.html` 과 나란히 읽으면 「HTML 로 화면을 짜지는 못하고, CSS 없는 HTML 글은 그린다」.
- herdr 앱 README(raw, master) 13행: 「Linux needs a desktop session and a working Vulkan driver. macOS builds are available for Apple Silicon; Intel Mac users can build from source.」 · 80행: 「Duplicate a shipped layout or mod before changing its structure or code. Your copies stay yours; Herdr updates the shipped ones on start.」 · 94행: 「Installed releases check for updates in the background and download a new app beside the running one. It takes over when you quit and reopen, or choose the update action.」 · 98행: 「Usage telemetry is on by default in releases. Turn it off in Settings → Privacy.」 · 99행: 「Mods are trusted code, not sandboxed extensions.」
- herdr FAQ(herdr.dev/faq): 「Herdr TUI is the original Herdr: a terminal app with its own server. This is a new, separate program built on herdr-core. They don't share agents」 · 「An agent running inside tmux within Herdr can't report through tmux.」 · 「Older versions of an agent may not report it yet.」
- Claude Code mod 문서 overview.md 25행: 「Mods work in the Claude Code CLI, the Code tab of the Claude Desktop app, and the VS Code extension.」 · 194행 표: `claude -p` 와 Agent SDK 는 훅 Yes · 그리기 No. 받은 요약으로 확인: 플러그인으로 마켓플레이스에서 깔린다 · 터미널 v2.1.287 이상 · Desktop v2.1.286 이상 · 샌드박스 없음 · 프롬프트 제출과 도구 호출 승인 가능.
- Claude Code mod 문서 interface.md 928–933행 요소 표: `Link`, `Code`, `Markdown` — Everywhere · `Svg` — Desktop, VS Code · `Raster`, `Image` — Terminal. 1374행: 「Local sessions on your machine that run your mod share one `$.store`.」 · 1263행: 클라우드 환경에서는 그 세션의 VM 에 저장돼 다른 기계에 둔 값을 못 읽는다.
- Claude Code mod 문서 reference.md(받은 글): 그리는 자리 `Pane` · `AskUserQuestion`(터미널 · Desktop · VS Code) · `AgentRow`(터미널 · VS Code Focus, v2.1.326 이상) · 질문 창 위 요소는 터미널 12줄 · Desktop/VS Code 48줄 · `agent.spawn` 에서 모델을 바꿀 수 있다 · `$.store` 합계 4 MiB.
- Claude Code 훅 문서 hooks.md 46–47행 `SubagentStart` · `SubagentStop` · 248행 플러그인 `hooks/hooks.json` · 2752행: 「SubagentStart hooks receive `agent_id` … and `agent_type`」 · 2792행: SubagentStop 은 `agent_transcript_path` · `last_assistant_message` 도 받는다.
- 이 기계의 diagram-design 2.6.192 README 560–602행: `--svg-only` 내보내기 · 「`check` and SVG export work without it」(Playwright 없이) · PNG 는 Playwright 로 그린다.
- 직접 실행(조사 7 확인 때): `claude -p --agent spec-distill:repo-researcher …` 의 첫 사건이 도구 셋(Read · Grep · Glob)만 실었다 — agent 정의로 시작한 비대화형 세션은 정의의 도구 제한을 받는다. 대화형은 직접 보지 않았다.
- 레포: `git grep -l -i -e herdr -e 'hc run' -- plugins shared` 가 낸 추적 파일은 `plugins/spec-distill` 아래 9개뿐이다(quality-gates · project-init · plugin-audit · shared 는 0).
- 확인 못 한 것: 다른 머신에 붙인 상태에서 mod 가 그 머신의 파일을 읽는 실제 동작(`exec` · `readTextFile` 에 `on` 칸이 있다는 것까지만 봤다 — 이 기계에 붙인 머신이 없다) · herdr 의 호환 약속이 «없다»는 것(받은 글 안에 없다는 것까지만).

## 위험 줄 대기

- 위험 — 숨은 가정: 「herdr」 를 제품 하나로 보았다. 실제로는 herdr-core(`hc`) · herdr 앱(패널이 사는 곳) · 옛 Herdr TUI(에이전트를 공유하지 않음) 셋이고, 앱은 Linux 에서 데스크톱 세션과 Vulkan 이 필요하며 Intel Mac 은 소스로 빌드해야 한다 — 「필수」 가 무엇의 필수인지 가르지 않으면 「깔았는데 안 된다」 와 SSH · 화면 없는 Linux 소비자의 배제가 생긴다 — herdr.dev/faq · herdr 앱 README 13행(본체 확인)
- 위험 — 숨은 가정: 그릴 「네이티브」 자리가 herdr 패널뿐이라고 보았다. Claude Code 에 플러그인으로 배포되는 자체 mod 가 있고 패널 · 질문 창 위 요소 · 하위 agent 줄을 그린다 — code.claude.com mods overview · reference(본체 확인)
- 위험 — 숨은 가정: herdr 의 에이전트 상태를 모으면 단위별 칸반이 된다고 보았다. 상태는 터미널마다 하나이고 프로그램이 스스로 알린 값이라, 하위 agent 로 도는 리뷰 · 대조 · 품질 게이트 단계는 hc 목록에 없고 로드맵 · 에픽 칸은 git 에서 따로 계산해 이어야 한다 — herdr.dev/core · 공식 Board 예제 · RC29 · RC34
- 위험 — 숨은 가정: herdr mod 를 배포 · 갱신하는 일이 플러그인 배포 · 갱신과 같다고 보았다. mod 는 herdr 설정 폴더의 파일이라 플러그인 판 올림을 따라가지 않고, 자료 형식(플러그인)과 mod 가 어긋나도 알릴 장치가 없다 — herdr 앱 README 80행 · RC28 · RC35
- 위험 — 숨은 가정: 걷어 낼 대체 경로가 여럿이라고 보았다. herdr 유무로 갈리는 길은 지휘의 계획 · 구현 담당자 하나이고 quality-gates · project-init 은 herdr 를 쓰지 않는다 — 「전체 필수」 는 쓰지 않는 플러그인에도 문을 달고, 「설치를 요구하거나 멈추지 않는다」 계약과 그 문구를 고정한 시험을 뒤집는 일이다 — RC19 · RC20 · RC21 · RC32
- 위험 — 숨은 가정: 리뷰어를 세션으로 옮겨도 쓰기 금지와 판정의 독립이 따라온다고 보았다. 지금 띄우는 명령에는 도구 제한 인자가 없고, 세션 담당자는 꼬리표 없는 말을 사용자의 지시로 따르게 돼 있어 판정 중에 말이 끼어들 길이 생긴다 — RC24 · RC25(agent 정의로 시작하면 도구 제한이 걸린다는 것은 본체가 비대화형에서 확인)
- 위험 — 숨은 가정: 배경을 패널에 모아도 승인 판정이 사람의 답을 가려낸다고 보았다. herdr mod 와 Claude Code mod 는 터미널에 글을 보낼 수 있고, 레포는 다른 프로그램이 리더 터미널에 넣은 답이 사람 답과 갈리지 않는다는 것을 재지 못한 것으로 적어 두었다 — RC23 · mods overview
- 위험 — 숨은 가정: 자리별 모델 · 추론 강도 표시는 자료만 모으면 된다고 보았다. hc 목록에는 모델 · 강도 칸이 없고, 레포 규칙(판정 agent 의 모델은 리더가 고르지 않는다 · 생각 깊이는 다루지 않는다 · 모델 이름은 문서에 박지 않는다)과 있는 설정 `review_model` 에 겹친다 — RC26 · RC27
- 위험 — 실패 양식: herdr 판이 바뀌어 패널이 조용히 비거나 깨지는데 대체 경로를 걷어 내 볼 길이 없다. 앱은 배경에서 새 판을 받아 다시 열 때 바뀌고 devbrew 는 herdr 판을 재지 않는다 — herdr 앱 README 94행 · RC22
- 위험 — 실패 양식: 다른 머신에서 일하는 소비자의 칸반이 빈다. 터미널 목록은 합쳐 보이지만 패널은 이 기계에서 돌아 그 머신의 git · 상태 파일을 따로 읽어야 한다 — herdr.dev/core(조사 보고 · 불확실) · 본체는 `on` 칸의 존재까지만 확인
- 위험 — 실패 양식: 상태 칸이 거짓을 보인다. 상태 알림(OSC 7501)을 내지 않는 옛 Claude Code, herdr 안의 tmux 에서는 상태가 오지 않는다 — herdr.dev/faq(본체 확인) · Claude Code 2.1.295 부터 지원한다는 것은 2차 자료(조사 보고)
- 위험 — 실패 양식: 공개 갤러리 후보 위에 지으면 검토되지 않은 남의 코드를 소비자 전원에게 싣는다. mod 는 권한 제한 없이 도는 코드이고 작성자가 손을 떼면 devbrew 가 떠안는다 — herdr.dev/mods · herdr 앱 README 99행
- 위험 — 실패 양식: 도표 필수 문서를 패널에서 못 그려 둘째 보기 경로가 생긴다. 싣는 길은 herdr 설정 폴더 아래 파일뿐이라 실행 중에 그 폴더에 파일을 써 넣어야 한다 — 설치본 형 정의(본체 확인: 파일 경로로는 그린다 · 글자열 SVG 와 Mermaid 직접 그리기는 없다)
- 위험 — 실패 양식: herdr 앱이 쓰임 자료 보내기를 기본으로 켜 둔다. 필수로 하면 devbrew 소비자 전원이 그 기본값을 받는다 — herdr 앱 README 98행(본체가 읽다 찾음 · 조사 보고에는 없다)

## 반대 논거 기록 대기

#### ST1 — 화면을 herdr 패널 한 자리에 · devbrew 전체 herdr 필수

##### dispatch 입력

- goal: S1 — 원문 4 「목표: 대시보드 하나에서 스펙 · 계획 · 태스크 · 진행 상황을 보고, 내가 현황을 따라갈 수 있어야 한다.」(goal 을 고친 더 늦은 발화 없음)
- 의심 방향: 화면(진행 현황 칸반 · 산출물 보기 · 리뷰 배경)을 herdr 앱의 패널(herdr mod) 한 자리에 모으고, 그에 맞춰 devbrew 전체가 herdr 를 필수로 하며 herdr 없이 도는 대체 경로는 걷어 낸다.
- trigger: landscape 모순 — 같은 일을 할 수 있는 플랫폼 기본 기능(Claude Code 자체 mod)이 devbrew 의 배포 경로 안에 있다는 것이 조사 8 에서 나왔다.
- 전제 목록:
  - P1 — 이 기능은 한 레포의 현황판이 아니라 devbrew 가 하네스로서 자기를 쓰는 소비자에게 내주는 기능이다 (S1 — 라운드 1 의 답)
  - P2 — 기반은 herdr 다 (S1 — 라운드 2 의 답)
  - P3 — 화면은 전부 herdr 패널 안에서 보이고 HTML 은 만들지 않는다 (S1 — 라운드 3 의 답)
  - P4 — 현황 · 산출물 · 리뷰 배경을 한 자리로 모으고 길이 갈라지거나 빠지는 곳이 없게 통합한다 (S1 — 라운드 4 의 답)
  - P5 — devbrew 전체가 herdr 를 필수로 하고 herdr 를 안 쓰는 소비자는 이 기능을 못 쓴다 (S1 — 라운드 3 · 4 에서 고른 라벨)
  - P6 — 일단 이미 있는 네이티브 기능을 쓴다. 답은 일단 Claude Code 의 질문 창으로 받는다 (S1 — 라운드 4 의 답. 「네이티브 기능」 이 herdr 의 것인지 Claude Code 의 것인지는 원문만으로 갈리지 않는다)
  - P7 — 리뷰 넷은 질문 창의 짧은 설명으로 끝나지 않고 배경까지, 도표로 보여야 한다 (S1 — 원문 3 · 라운드 2 의 답)
  - P8 — 진행 상황은 칸반으로 보이고 단위별로 구분된다. 이을 단위 후보는 서버 · 레포 · 로드맵 · 에픽 · 태스크다 (S1 — 원문 2 · 4)
  - P9 — 도표는 설계문서와 로드맵에 필수이고 diagram-design 플러그인을 기본으로 쓴다 (S1 — 원문 · 라운드 1 의 답)
  - P10 — herdr 는 현황 패널을 띄우는 자리이자 상태 데이터의 재료, 둘 다다 (S1 — 라운드 2 의 답)
  - P11 — 대시보드에 자리별 모델 · 추론 강도를 보이고 가장 센 모델을 설정으로 바꾸게 하는 요구를 범위에 넣는다 (S5)
- 제약 S-id 범위: S1–S5

##### builder 출력

```yaml
case_for_alternative:
  statement: "herdr 패널을 유일한 화면으로 두고 herdr 필수도 그대로 둔다. 다만 대시보드에 싣는 자료와 herdr mod 의 배달은 Claude Code 플러그인 배포 경로(플러그인 훅 · Claude Code mod 의 화면 아닌 기능)가 맡고, herdr 쪽에는 얇은 그리기 mod 만 둔다."
  strongest: "goal 의 「현황을 따라갈 수 있어야」 는 빠짐 없는 상태를 요구한다. 그런데 hc 는 터미널만 보고 상태 값은 넷이다. herdr 를 필수로 해도 하위 agent 로 남는 일이 있다 — 쓰기 금지 리뷰어(통합 리뷰어 · 옮김 대조)와 품질 게이트 담당자(RC1)다. 이들은 hc 목록에 영영 나오지 않는다. Claude Code 쪽은 이들을 본다. 플러그인 hooks.json 에 SubagentStart · SubagentStop 훅을 실을 수 있고 agent_id · agent_type 을 받는다. mod 의 agent.spawn 은 모델까지 보고 바꾼다(P11). 배포도 갈린다. devbrew 는 Claude Code 마켓플레이스라 설치본이 판 문자열로 갱신된다(RC7). herdr mod 는 herdr 설정 폴더에 놓이는 파일이라 그 갱신 사슬 밖에 있다. 정본을 플러그인 안에 두고 동기화하면 이 이음매가 닫힌다. 그리고 1.0 이전이고 호환 약속이 없는 herdr 가 바뀌어도 깨지는 범위가 얇은 그리기 층으로 줄어든다."
case_for_current:
  strongest: "goal 은 「대시보드 하나」 이고 원문 문제는 「병렬로 돌고 여러 곳에 흩어져」 다. 여러 터미널 · 여러 공간 · SSH 로 붙인 다른 머신을 한 창에서 보는 자리는 herdr 하나뿐이다. Claude Code mod 의 Pane 은 세션마다 따로 그려진다. 세션 사이에 나누는 `$.store` 도 한 기계의 로컬 세션끼리만 나눈다. 지휘자가 hc 로 띄우는 담당자 세션은 이미 hc 의 JSON 과 바뀜 스트림에 잡힌다. herdr mod 는 exec · watchFolder 로 roadmap_status.py --json(RC6)을 직접 읽을 수 있다. 도표는 diagram-design 의 SVG 내보내기가 브라우저 없이 되고, herdr 의 image(path) 가 SVG 를 싣는다. 반면 Claude Code 터미널은 Svg 를 그리지 않고 Image(PNG)만 그려서 Playwright 가 하나 더 필요하다. Claude Code mod 층을 더하면 따로 막히는 조건이 붙은 런타임이 둘째로 생긴다. 그 조건은 v2.1.287 이상 · disableAllHooks · 조직 정책 · `-p` 에서 그리지 않음이다. 이는 P4 의 「길이 갈라지는 곳이 없게」 와 반대 방향이다."
premise_refutation:
  hits: []
premise_list_challenge: "(1) 라운드 3 질문의 사실 전제 「herdr 패널은 HTML 을 못 그립니다」 는 반쯤 틀렸다. 설치본 형 정의에 TextView.html 이 있다 — CSS 없이 HTML 을 그리고, 마크다운 속 raw HTML 도 기본으로 그린다. P3 의 결정 자체는 흔들리지 않는다. diagram-design 의 산출물은 CSS 를 쓰는 HTML 안에 SVG 를 넣은 꼴이라 어차피 그대로는 못 그리기 때문이다. 대신 「도표는 SVG 파일로 내보내 싣는다」 는 전제가 목록에 빠져 있다(P9 와 P3 사이). (2) P4 「한 자리」 와 P6 「답은 Claude Code 질문 창」 이 맞물리려면 「한 자리」 가 같은 창인지 같은 패널인지 정해야 한다. Claude Code TUI 는 herdr 터미널 안에서 돌므로 같은 창으로 읽으면 충돌이 없다. 전제 목록은 이 낱말을 정하지 않는다. (3) 의심 방향의 「herdr 없이 도는 대체 경로를 걷어 낸다」 에는 「무엇이 대체 경로인가」 가 빠져 있다. 레포에서 herdr 유무로 갈리는 길은 계획 · 구현 담당자 하나다(RC1 · RC2). 쓰기 금지 리뷰어 · 품질 게이트의 하위 agent 는 herdr 의 대체가 아니라 본 길이다. 쓰기 금지는 agent 정의의 tools: 가 보장한다(RC5). hc 로 띄운 세션에는 이 장치가 없다. `claude --agent` 로 정의를 실을 수는 있지만 tools: 제한이 걸리는지는 확인하지 못했다. 이 경계는 OQ2 의 몫이다. (4) 전제 목록에 없는 두 가지다. ① herdr mod 의 설치 · 갱신 경로 — 플러그인 캐시 밖이라 판 문자열 갱신을 따라가지 않는다(RC7). ② herdr 의 판 호환 — 1.0 이전이고 약속 문구가 없다. P1(소비자 대상)과 P5(필수)를 함께 놓으면 덮지 못하는 소비자가 생긴다 — Intel Mac 은 소스로 빌드해야 하고, Linux 는 데스크톱 세션과 Vulkan 이 필요하다. P5 는 배제를 받아들였지만 그 범위가 어디까지인지는 전제에 없다. (5) P10 의 「상태 데이터의 재료」 에서 herdr 가 낼 수 있는 축은 터미널 · 세션 · 머신이다. P8 의 칸반 단위(로드맵 · 에픽)는 git 에서 계산된다(RC6). 반증은 아니고 재료의 경계를 알리는 것이다. (6) 닫힌 경로 공시(규칙 9): 「Claude Code mod 를 화면으로」 는 P3 · P5 가 닫았다. 그 길이 이기는 자리는 셋이다 — 질문 창 위 요소(터미널 12줄 · Desktop/VS Code 48줄)로 배경을 답하는 바로 그 자리에 보일 수 있다, Desktop · VS Code 까지 닿는다, 마켓플레이스로 함께 배포된다. 그래도 goal 의 「하나」 를 여러 세션 · 머신에 걸쳐 채우지 못해 최선으로 판단하지 않는다. 입력 반복 감지: 같은 입력을 받은 기억 없음."
recommendation: refined
refined_takes: "원안에서 취하는 것: herdr 패널 하나를 유일한 화면으로 둔다(P3). hc ls · events 를 터미널 · 세션 · 머신 축의 재료로 쓴다. 칸반의 로드맵 · 에픽 단위는 herdr mod 가 exec 로 roadmap_status.py --json 을 읽어 그린다. 도표는 diagram-design `/diagram-design:export-diagram --svg-only --system-fonts` 로 SVG 파일을 내 herdr image(path) 로 싣는다 — Playwright 가 필요 없다. 답은 지금 질문 창으로 받는다(P6). 대안에서 가져올 것: herdr mod 소스는 플러그인 폴더 안에 정본으로 두고, 판 문자열을 기준으로 herdr 설정 폴더에 깔고 갱신하는 걸음을 둔다. hc 가 못 보는 하위 agent 는 플러그인 settings 훅(SubagentStart/Stop)이 상태 파일에 적고, herdr mod 가 watchFolder 로 읽는다. hc 판을 진입에서 확인한다(1.0 이전이라). OQ5: 근거는 「갤러리 mod 를 그대로 쓰지 않고 herdr 기본 부품 위에 얇은 새 mod 를 짓는다」 쪽으로 기운다 — 갤러리 칸반의 카드는 에이전트 상태라 devbrew 단위를 담지 않는다. 다만 사용자가 「그대로 가져다 쓸지는 좀더 생각해보자」 고 했으니 결정은 열어 둔다."
refined_drops: "버리는 것: Claude Code mod 는 화면으로도, 관측 층으로도 쓰지 않는다. 관측은 settings 훅으로 충분하고, 런타임을 둘 만들지 않는다. 「대체 경로를 걷어 낸다」 를 devbrew 전체의 하위 agent 로 넓히는 해석도 버린다. 걷어 낼 것은 conductor-dispatch 의 「hc 가 없으면 하위 agent 로」 대체(RC2) 하나다. 쓰기 금지 리뷰어 · 품질 게이트의 하위 agent 는 본 길이므로 남기기를 권한다 — 확정은 OQ2 에서 사용자가 한다. hc 의 상태 값 넷만으로 칸반을 짓는 안도 버린다."
evidence:
  - url: "https://code.claude.com/docs/en/plugins/mods/overview.md"
    supports: alternative
    claim: "Claude Code mod 는 마켓플레이스에서 플러그인으로 깔린다. 터미널은 v2.1.287, Desktop 은 v2.1.286 부터다. `claude -p` 에서는 훅만 돌고 그리지 않는다. 샌드박스가 없고 다른 세션에 메시지를 보낼 수 있다. disableAllHooks · allowManagedModsOnly 로 꺼진다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "claude-code 2.1.332(dependencies.md 잰 판)", latest: "이 기계 2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/mods/interface.md"
    supports: current
    claim: "요소마다 그리는 앱이 다르다 — Svg 는 Desktop · VS Code 만, Image(PNG)는 터미널만, Markdown 은 어디서나 그린다. `$.store` 는 한 기계의 로컬 세션끼리만 나누고, 클라우드 세션에서는 다른 기계에 둔 값을 못 읽는다."
    touches: [P4, P9]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/mods/reference.md"
    supports: alternative
    claim: "그리는 자리에 AskUserQuestion(질문 창 위 요소: 터미널 12줄 · Desktop/VS Code 48줄)과 AgentRow(v2.1.326 이상)가 있다. agent.spawn 은 하위 agent 가 시작될 때 일어나고 모델을 바꿀 수 있다. `$.store` 는 합계 4 MiB 다."
    touches: [P6, P7, P11]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev/faq"
    supports: both
    claim: "herdr 앱은 macOS(Apple silicon) · Linux(x86_64 · arm64) · Windows(x86_64)를 들고 Intel Mac 은 목록에 없다. 다른 기계는 SSH 로 붙는다. 원조 Herdr TUI 와 앱은 에이전트를 공유하지 않는다. 호환 · 판 약속 문구는 없다."
    touches: [P1, P5, P8]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-app"
    supports: alternative
    claim: "Linux 는 데스크톱 세션과 동작하는 Vulkan 드라이버가 필요하다. Intel Mac 은 소스로 빌드해야 한다. mod 는 샌드박스가 없는 믿는 코드다. 판 · 안정성 약속은 없다."
    touches: [P1, P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks.md"
    supports: both
    claim: "SubagentStart · SubagentStop 훅이 있고 agent_id · agent_type 을 받는다. 플러그인 hooks/hooks.json 에 실어 함께 배포할 수 있다. 이 훅으로 hc 가 못 보는 하위 agent 를 mod 없이 기록할 수 있다."
    touches: [P4, P10]
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/cathrynlavery/diagram-design/HEAD/README.md"
    supports: current
    claim: "diagram-design 은 CSS 와 폰트를 담은 HTML 파일 하나에 SVG 를 넣어 낸다. SVG 내보내기(--svg-only, --system-fonts)는 브라우저가 필요 없다. PNG 내보내기는 Playwright 와 chromium 을 요구한다."
    touches: [P3, P9]
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "file://~/.config/herdr-app/gpui-kit.d.ts"
    supports: current
    claim: "herdr 의 TextView 는 html(id, html) · markdown(id, markdown) 을 가진다. 「Rich HTML or Markdown text. CSS in HTML is not supported.」 svg(path) · image(path) 는 앱 폴더 기준 경로로 SVG · PNG 를 싣는다. 같은 폴더의 herdr.d.ts 에 exec · watchFolder 가 있다."
    touches: [P3, P9, P10]
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/cli-reference.md"
    supports: both
    claim: "`claude --agent <이름>` 으로 세션을 agent 정의로 띄울 수 있다. 그 정의의 tools: 제한이 세션에 걸리는지는 이 표에서 확인하지 못했다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "## 무엇으로 돌리나"
    line: 11
    claim: "hc 유무로 갈리는 것은 「계획 · 구현 담당자」 줄 하나다. 「쓰기 권한 없는 리뷰어 — 하위 agent — agent 정의의 `tools:` 가 쓰기를 막는다」 와 「품질 게이트 담당자 — 하위 agent」 는 herdr 와 무관하게 하위 agent 다."
    touches: [P5]
    decides: [OQ2]
  - id: RC2
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**hc 가 있다는 것.**"
    line: 17
    claim: "지금의 대체 경로가 이것이다 — 「둘 중 하나라도 없으면 하위 agent 길로 간다 … 설치를 요구하거나 멈추지 않는다」. herdr 필수로 걷어 낼 대상은 이 한 자리다."
    touches: [P5]
    decides: [OQ2]
  - id: RC3
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 권장 도구"
    line: 34
    claim: "herdr-core(hc)는 표 밖의 「권장」 이고 check_deps.py 가 판을 재지 않는다(본 판 hc 0.1.21). 필수로 바꾸려면 표에 들어가 강도 「멈춤」 이 되어야 한다."
    touches: [P5]
    decides: []
  - id: RC4
    path: "plugins/"
    anchor: "Grep 「herdr」 — spec-distill 아래 8파일에만 13건"
    claim: "quality-gates · project-init 플러그인 파일에는 herdr 가 나오지 않는다. Grep 은 심볼릭 링크를 건너뛰므로 이 수는 하한이다."
    touches: [P5]
    decides: []
  - id: RC5
    path: "plugins/spec-distill/agents/doc-critic.md"
    anchor: "tools: Read, Grep, Glob"
    line: 14
    claim: "리뷰어의 쓰기 금지는 agent 정의 frontmatter 의 tools: 로 보장된다(integration-reviewer · relay-checker · doc-recritic 도 같다). hc 로 띄운 세션으로 옮기면 이 보장을 다른 수단으로 다시 세워야 한다."
    touches: []
    decides: [OQ2]
  - id: RC6
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "\"\"\"roadmap_status.py — 로드맵과 git 을 읽어 에픽별 단계 · 경고 · 정보를 낸다."
    line: 3
    claim: "칸반의 로드맵 · 에픽 단위 자료는 git 에서 계산되고 `--json`(1481행)으로 나온다. herdr 의 상태 값이 이 자료를 대신하지 못한다. 갤러리 mod 가 읽는 자료도 아니다."
    touches: [P8, P10]
    decides: [OQ5]
  - id: RC7
    path: "CLAUDE.md"
    anchor: "설치본은 판 문자열로 갱신을 알아챈다."
    claim: "플러그인 설치본의 갱신은 판 문자열로 일어난다. herdr 설정 폴더에 놓이는 mod 파일은 이 사슬 밖이라 깔고 갱신하는 걸음을 따로 지어야 한다."
    touches: []
    decides: []
```

전제 반증은 없다(hits: []). 그래서 「바꾸기(switched)」 는 내지 않았고, 원안을 다듬는 「다듬기(refined)」 를 권한다.

**핵심**
- herdr 패널 하나를 화면으로 두는 원안이 goal 의 「대시보드 하나」 에 맞는다. 여러 세션과 SSH 로 붙인 머신을 한 창에서 보는 자리는 herdr 뿐이다.
- 걷어 낼 대체 경로는 지휘자의 「hc 가 없으면 하위 agent 로」(RC2) 하나다.
- herdr 가 못 보는 하위 agent 는 플러그인의 settings 훅(SubagentStart · SubagentStop)으로 메운다. Claude Code mod 는 쓰지 않는다.
- herdr mod 를 플러그인에서 herdr 설정 폴더로 깔고 갱신하는 걸음이 새로 필요하다.

**본체가 직접 확인하지 않았던 (3)은 이번에 1차 자료로 확인했다**
- Linux 는 데스크톱 세션과 Vulkan 이 필요하다.
- Intel Mac 은 미리 만든 앱이 없어 소스로 빌드해야 한다.
- 원조 TUI 와 새 앱은 에이전트를 공유하지 않는다.

**본체 전제의 틀린 점 하나**
- 「herdr 패널은 HTML · CSS · 웹뷰를 못 쓴다」 는 반쯤 틀렸다. 설치본 형 정의(`~/.config/herdr-app/gpui-kit.d.ts`)에 TextView.html 이 있어 HTML 을 그린다. CSS 만 못 쓴다.

**확인하지 못한 것**
- `claude --agent` 로 띄운 세션에 agent 정의의 tools: 제한이 걸리는지.

##### 게이트-전 확인

- 재검토 자격: 재검토 사유 없음 — 확인된 전제 충돌 0건(builder 의 `premise_refutation.hits` 가 비어 있다).
- 근거 1(mods overview) [부착 P5] — 확인 — 받은 원문 overview.md 25 · 194행과 받은 글. P5 와 충돌하지 않는다(herdr 없이 그리는 자리가 «있다»는 사실이고 필수 결정을 반증하지 않는다).
- 근거 2(mods interface) [부착 P4 · P9] — 확인 — interface.md 928–933행 요소 표 · 1374 · 1263행.
- 근거 3(mods reference) [부착 P6 · P7 · P11] — 확인 — 받은 글의 그리는 자리 표 · 줄 수 한도 · `agent.spawn` · 저장소 한도.
- 근거 4(herdr FAQ) [부착 P1 · P5 · P8] — 확인 — FAQ 의 「They don't share agents」. 플랫폼 줄은 앱 README 13행으로 확인. 「약속 문구가 없다」 는 받은 글 안에 없다는 것까지만.
- 근거 5(herdr 앱 README) [부착 P1 · P5] — 확인 — README 13 · 99행.
- 근거 6(hooks) [부착 P4 · P10] — 확인 — hooks.md 46–47 · 248 · 2752 · 2792행.
- 근거 7(diagram-design README) [부착 P3 · P9] — 확인 — 이 기계 설치본 2.6.192 README 560–602행.
- 근거 8(gpui-kit.d.ts) [부착 P3 · P9 · P10] — 확인 — 20770행 · herdr.d.ts 14 · 554행.
- 근거 9(cli-reference) [비부착] — 대조 대상 아님. 덧붙임: builder 가 확인 못 했다고 한 것을 본체는 직접 실행으로 봤다 — agent 정의로 시작한 비대화형 세션은 정의의 도구 셋만 받았다.
- 전제 목록 지적 (1)의 사실 — 확인 — 설치본 형 정의에 `TextView.html` 이 있고 주석이 「CSS in HTML is not supported」 다. 라운드 3 질문의 「HTML 을 못 그립니다」 는 「HTML 로 화면을 짜지 못한다 · CSS 없는 HTML 글은 그린다」 로 고쳐 읽어야 한다.
- 리포 주장 RC29–RC35 — 일곱 모두 확인(줄은 `## R2` 의 확인 줄).
- 셈: 근거 9 중 부착 8 · 리포 주장 7 중 확인 7.

##### 사용자 선택

- S6 — 보완(적은 말의 「2」 = 둘째 선택지 「보완」). 적은 말 글자 그대로: 「2, Claude Code mod기능도 네이티브 기능에 포함이고 화면도 쓸 수 있어 그리고 열어두도록 해. 파세오나 오르카의 경우는 안하는 쪽인데 이쪽에도 커뮤니티가 있으니까 그리고 레퍼런스들도 반드시 찾도록 하고 그 방향으로 열려있어」
- 버림(builder 의 `refined_drops` 에서): hc 의 상태 값 넷만으로 칸반을 짓는 안.
- 사용자가 뒤집은 버림: 「Claude Code mod 는 화면으로도, 관측 층으로도 쓰지 않는다」 — S6 이 「Claude Code mod기능도 네이티브 기능에 포함이고 화면도 쓸 수 있어 그리고 열어두도록 해」 라 했으므로 버리지 않고 OQ7 로 연다.
- 미룬 버림: 「대체 경로를 걷어 낸다」 를 하위 agent 전체로 넓히는 해석 — OQ2 에서 사용자가 정한다.
- 전제 수정: P6 의 「네이티브 기능」 은 herdr 의 것과 Claude Code 의 것(mod 포함) 둘 다다(S6). P3 「화면은 전부 herdr 패널 안에서」 는 S6 으로 느슨해졌다 — 화면 자리는 OQ7 이다. 고친 전제로 다시 검토를 부르면 새 ST 다.
- 아직 읽지 못한 구절: 「파세오나 오르카의 경우는 안하는 쪽인데 이쪽에도 커뮤니티가 있으니까」 의 「이쪽」 이 가리키는 것 — R3 에서 조사 결과와 함께 되묻는다.

## R2

### 지금 이해

(경로 a · landscape · premortem) 화면을 herdr 패널 한 자리에 모으고 devbrew 전체를 herdr 필수로 하는 방향을 조사 둘(숨은 위험 · 원안과 대안 검토)이 의심했고, 검토는 전제와 부딪치는 근거 0건 · 「방향은 두고 다듬기」 를 권했다. 이 라운드에 바뀐 것은 넷이다 — 같은 일을 할 수 있는 Claude Code 자체 mod 가 있다 · herdr 는 hc(코어) · 앱 · 옛 TUI 셋이다 · 하위 agent 는 hc 목록에 없다 · herdr mod 는 플러그인 갱신 사슬 밖이다.

- 확인 RC19 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#무엇으로 돌리나 — 표 12행 「쓰기 권한 없는 리뷰어(통합 리뷰어 · 옮김 대조) | 하위 agent — agent 정의의 `tools:` 가 쓰기를 막는다」. hc 로 갈리는 줄은 11행 하나다
- 확인 RC20 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#hc 가 있다는 것 — 17행 「둘 중 하나라도 없으면 하위 agent 길로 간다 … 설치를 요구하거나 멈추지 않는다」
- 확인 RC21 — 확인 — plugins/spec-distill/tests/test_team_docs.py#test_readme_prerequisites_recommend_herdr_core — 492행이 「권장」 · 「없으면 계획 · 구현 담당자는 하위 agent 로 돈다」 를 고정한다. test_conductor_dispatch_reference.sh 111행 · test_epic_conductor_skill.sh 256행도 같은 계열 문구를 고정한다
- 확인 RC22 — 확인 — plugins/spec-distill/dependencies.md#권장 도구 — 36행 「이 절은 표가 아니고 `check_deps.py` 가 판을 재지 않는다」. 그 절이 이름 붙인 것은 herdr-core 뿐이고 herdr 앱은 없다
- 확인 RC23 — 확인 — plugins/spec-distill/dependencies.md#세션 기록 — 30행 재지 못한 것 ③ 「다른 세션이나 프로그램이 리더의 터미널에 글쇠를 넣어 고른 답(기록에서 사람 답과 갈리지 않는다)」
- 확인 RC24 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#세션 꼬리 — 116행 「꼬리표 없이 들어온 말은 사용자가 이 세션에 직접 한 말이다 — 그 말을 따르고」
- 확인 RC25 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#세션 담당자 — 90–91행 띄우는 명령에 `claude --model <모델>` 만 있고 도구 제한 인자가 없다
- 확인 RC26 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#모델 고르기 — 24–26행 「모델 이름은 문서에 박지 않는다」 · 「리더가 모델을 고르지 않는다」 · 「생각 깊이는 다루지 않고」
- 확인 RC27 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#TEXT_KEYS — 33행 `TEXT_KEYS = ("test_command", "review_model")` · 49행 로드맵 층 키에도 `review_model`
- 확인 RC28 — 확인 — CLAUDE.md#플러그인 — 「설치본은 판 문자열로 갱신을 알아챈다」. 판 올림이 닿는 것은 `plugins/<X>/` 와 그 플러그인이 싣는 `shared/` 파일이다
- 확인 RC29 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#무엇으로 돌리나 — RC19 와 같은 표(builder 가 낸 주장)
- 확인 RC30 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#hc 가 있다는 것 — RC20 과 같은 문장(builder 가 낸 주장)
- 확인 RC31 — 확인 — plugins/spec-distill/dependencies.md#권장 도구 — 「herdr-core(`hc`) — 권장 … 본 판은 hc 0.1.21(2026-11-22)이다」. 강도 낱말 셋(멈춤 · 알림 · 기록)은 shared/deps/check_deps.py 35행
- 확인 RC32 — 확인 — plugins/ — herdr 낱말이 나오는 추적 파일은 plugins/spec-distill 아래 9개뿐이다(git grep 으로 셈 — builder 는 Grep 으로 8개라 했다). quality-gates · project-init · plugin-audit · shared 는 0
- 확인 RC33 — 확인 — plugins/spec-distill/agents/doc-critic.md#tools — 14행 `tools: Read, Grep, Glob`. integration-reviewer 13행 · relay-checker 14행 · doc-recritic 15행도 같다
- 확인 RC34 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#머리 주석 — 3행 「로드맵과 git 을 읽어 에픽별 단계 · 경고 · 정보를 낸다」 · 1481행 `--json`
- 확인 RC35 — 확인 — CLAUDE.md#플러그인 — RC28 과 같은 문장(builder 가 낸 주장)

조사 호출 8/60 · 이 라운드 본체 직접 9
사실로 보고 직접 답한 질문 3개 — 리뷰어 agent 로 시작한 세션에 쓰기 제한이 걸리는가 · 걸린다(비대화형에서 직접 실행, 도구 셋만 받음) / herdr 패널에 도표를 그릴 수 있는가 · 설정 폴더 아래 SVG · PNG 파일 경로로는 그린다, 글자열 SVG 와 Mermaid 직접 그리기는 없다 / 공개 갤러리에 devbrew 단위를 보이는 보드가 있는가 · 없다(카드는 에이전트 상태이거나 다른 도구의 작업)
밀린 질문 7개 — 어느 후보 위에서 지을까(OQ5) / 리뷰어까지 세션으로 옮길까(OQ2) / 숨은 위험 열넷을 결과물에 어떻게 실을까 / 「herdr 필수」 는 코어(hc)까지인가 앱까지인가 / 단위 모델(서버 · 레포를 무엇에 대응시킬까) / 도표 요구를 둘 자리 / herdr 없이 쓰던 소비자가 넘어가는 길
줄인 사실 6개

- Claude Code 터미널은 `Svg` 요소를 그리지 않는다(Desktop · VS Code 만). 터미널은 `Image`(PNG) · `Raster` 를 그린다. diagram-design 의 SVG 내보내기는 Playwright 없이 되고 PNG 는 Playwright 가 필요하다.
- Claude Code mod 의 패널은 세션마다 그려지고, 세션 사이 자료는 `$.store` 로 한 기계의 로컬 세션끼리만 나눈다.
- 플러그인은 `hooks/hooks.json` 으로 `SubagentStart` · `SubagentStop` 훅을 실을 수 있고 그 훅은 `agent_id` · `agent_type` 을 받는다 — hc 가 못 보는 하위 agent 를 기록할 길이 플러그인 안에 있다.
- herdr 앱은 쓰임 자료 보내기가 기본으로 켜져 있다(README 98행).
- 공식 Board 예제는 Apache-2.0 · 별 39 · 칸 넷(Needs you · Working · Done · Idle) · 끌기 없음. OpenSpec 패널 · xo Board 는 CLI 가 낸 JSON 을 읽어 카드로 그린다. herdr-md 는 마크다운 · Mermaid(Chrome 계열로 PNG) · 에이전트가 붙이는 메모를 보인다.
- 플러그인 넷 모두 `dependencies.md` 가 있고 강도는 멈춤 · 알림 · 기록 셋이다. 설계문서는 superpowers:brainstorming 이 쓰므로 도표를 요구할 자리는 `references/docreview-profiles/design-doc.md` 와 `templates/roadmap-template.md` 다.

### 다음 결정

OQ6: 화면을 herdr 패널 한 자리에 모으고 devbrew 전체를 herdr 필수로 하는 방향을 유지할까 · 보완할까 · 전환할까 · 보류할까 · 추천: builder 보완 · orchestrator 보완(steelman 절차의 질문 — 출처 표지로만 표시한다)

### 질문

(경로 b · judgment) 화면을 herdr 패널 한 자리에 모으고 devbrew 전체를 herdr 필수로 하는 방향을 어떻게 할까요? 검토 결과 이 방향의 전제와 부딪치는 근거는 0건입니다. 「보완」 은 방향은 그대로 두고 셋을 더합니다 — herdr mod 의 정본을 플러그인 안에 두고 깔고 갱신하는 걸음 · herdr 가 못 보는 하위 agent 를 플러그인 훅으로 기록 · hc 판 확인. Claude Code 자체 mod 는 쓰지 않습니다.

- 「유지」 — 얻음: 의심한 방향을 그대로 두고 컨텍스트 쌓기를 잇는다 · 내줌: 대안이 더 맞았다면 대안을 기각한 채 원안이 굳는다
- 「보완 (builder·orchestrator 추천)」 — 얻음: 방향은 두고 반박된 전제만 버려 고친다 · 내줌: 뿌리가 틀렸다면 덧댄 방향이 그대로 남는다
- 「전환」 — 얻음: 대안 쪽으로 방향을 바꿔 컨텍스트 쌓기를 잇는다 · 내줌: 원안을 기각하게 돼, 원안이 맞았다면 그쪽 근거가 버려진다
- 「보류」 — 얻음: 아무것도 버리지 않고 대안을 열린 질문으로 남긴다 · 내줌: 방향이 정해지지 않아 뒤 라운드에서 다시 물어야 한다

### 답

→ S6

### 조사 12 — open-researcher · R3 · 묶음 5

## 이름 가리기
- Paseo: 후보 여럿. 공식은 github.com/getpaseo/paseo(+ paseo.sh). 검색에 나온 agrinman/Rock-Z/omercnet 등 다수는 포크·미러라 제외. (Polkadot Paseo 테스트넷은 이 조사에서 확인하지 못했고 다루지 않음.) 병렬 코딩 에이전트 도구로 본 까닭: README 가 "agentic development environment", 여러 에이전트를 worktree 별로 병렬 실행한다고 설명.
- Orca: 검색에 "orca" 이름의 저장소가 매우 많다(대부분 README 미러·포크). stablyai/orca 를 택함. 까닭: 설명이 "run a fleet of bots ... Claude Code, Codex", worktree 별 에이전트. (Orca 라는 다른 동명 프로젝트는 웹 검색에서 병렬 에이전트 도구로 보이지 않았다.)
- 주의: GitHub API 수치는 WebFetch 요약 모델 경유라 서로 이상하게 큼(Orca 별 157866 이 Paseo 보다 5배+, 생성 2026-03). 아래 수치는 uncertain 이다. 직접 재확인 필요.

```yaml
evidence:
  - url: "https://raw.githubusercontent.com/getpaseo/paseo/main/README.md"
    supports: both
    claim: "Paseo = 오픈소스 agentic dev environment. 데스크톱(권장)·iOS/Android·웹·CLI. 데스크톱 앱이 로컬 daemon 을 자동 기동, 서버에선 CLI 로 `paseo` 실행. 제공자: Claude Code·Codex·Copilot·OpenCode·Pi·Antigravity·Muse Code — Claude Code 는 여러 provider 중 하나이고 Paseo 가 통합 인터페이스로 옆에서 돎(내부 연동 방식·상태 추적 방식은 README 에 없음). CLI: paseo run/ls/attach/send. 에이전트별 git worktree 병렬, diff 리뷰·PR·터미널·내장 브라우저를 분할 패널로. 권한 승인 UI 는 README 에 상세 없음(플러그인이 프로그램으로 응답 가능). 확장: daemon 에서 도는 플러그인(UI 요소·에이전트 생명주기 훅·provider 추가, `paseo plugin add owner/slug`), TS SDK @getpaseo/client, 스킬(/paseo-handoff, /paseo-advisor). JSON 출력 언급 없음. 라이선스 Apache-2.0. 텔레메트리·추적·강제 로그인 없음 주장, 원격은 선택적 E2E 암호화 relay 또는 TCP/Tailscale/VPN 직접 연결. 플러그인은 daemon 머신 접근 권한이 있어 신뢰 코드만 설치하라고 경고. 커뮤니티: Discord, Reddit r/PaseoAI, X."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://paseo.sh"
    supports: both
    claim: "공식 사이트 화면: 사이드바가 workspace(worktree)를 'Ready to review' · 'Working' · 'Done' 구획으로 묶고 경과시간·check 배지 표시 — 줄 단위는 workspace. '809 community plugins' 를 /plugins 에서 Themes·Sidebar·Workspaces·Providers·Orchestration·Git 별로 탐색(재는 단위=등록 플러그인 수, 사이트 표기). Apache 2.0 명시. 다운로드 링크 v0.19.2. 권한 질문 UI 는 사이트에 문서화 없음. 안정 단계 공지 없음(샘플 내용에만 beta)."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://api.github.com/repos/getpaseo/paseo"
    supports: both
    claim: "Paseo 저장소: 별 27173 · 포크 3341 · 열린 이슈 1978 · 생성 2025-10-13 · 마지막 push 2026-12-05 · license 필드 NOASSERTION(README/사이트는 Apache-2.0 — 필드와 어긋남). 최신 릴리스 v0.19.2(2026-12-05, 정식). 0.x 라 1.0 전 단계로 보임. 공식 여부: 개발자 개인/소수 팀(X @moboudra), 별도 회사 후원 확인 못 함."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://api.github.com/repos/getpaseo/paseo/releases/latest"
    supports: both
    claim: "Paseo 최신 릴리스 v0.19.2, 2026-12-05, prerelease 아님."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/stablyai/orca/main/README.md"
    supports: both
    claim: "Orca = 오픈소스 데스크톱 앱(macOS·Windows·Linux) + 모바일 동반 앱(iOS·Android), 'Bots inside your agent IDE'. 터미널에서 도는 CLI 에이전트면 무엇이든(Claude Code·Codex·Cursor·Copilot 등), 사용자 자신의 구독·설정 위에서 돎(감싸는 IDE; Anthropic 제휴 언급 없음). worktree 마다 에이전트, coordinator 에이전트가 작업을 쪼개 worker 를 별도 workspace 로 띄움. 채팅 UI↔원시 CLI 전환. 'Needs you' 구획에 입력 대기 에이전트 표시, 모바일 알림·폰에서 답장. diff 리뷰·줄 단위 메모를 에이전트에 되보냄, 커밋/PR 초안, 실패 check·리뷰 코멘트를 에이전트로 전달. 승인 워크플로는 README 에 설명 없음. 확장: 플러그인(테마·에디터·언어·패널), Orca CLI(worktree 생성·worker 시작·브라우저 구동·자동화 예약), JSON 출력·공개 API 언급 없음. 원격: Remote Orca Server·SSH·worktree 클라우드 VM. 익명 텔레메트리 있고 옵트아웃 가능(privacy 문서). 칸반 없음; GitHub·Linear 작업 목록 보기에서 workspace 시작. 라이선스 MIT. 커뮤니티: Discord, X @orca_build, WeChat."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://api.github.com/repos/stablyai/orca"
    supports: both
    claim: "Orca 저장소: 별 157866 · 포크 10167 · 열린 이슈 11063 · 생성 2026-03-17 · 마지막 push 2026-12-05 · MIT. 수치가 비정상적으로 커서 요약 경유 오독 가능성 — uncertain. 만든 곳: stablyai(회사 계정으로 보이나 확인 못 함)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://api.github.com/repos/stablyai/orca/releases/latest"
    supports: both
    claim: "Orca 최신 릴리스 v1.4.291, 2026-12-05, prerelease 아님(1.x 이나 거의 매일 릴리스 속도)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev"
    supports: both
    claim: "herdr: 네이티브 앱(macOS·Windows·Linux + iPhone/iPad/Android), 에이전트는 로컬 서버 herdr-core 에서 돌아 창을 닫아도 계속. 작업 구성 = space(레포 하나) · tab(작업 하나). `hc` CLI 로 에이전트가 도우미를 띄우고(hc run --bg) 지시(hc send)·원격 머신 추가(hc machine add), 도우미가 결과를 띄운 에이전트에 보고. mod = ~/.config/herdr-app/mods/ 의 JS 파일, 사이트 표기 1,503 mods. 상태 = 열린 OSC 7501 프로토콜로 에이전트가 working/done/waiting 보고, 사이드바·탭에 주의 필요 표시, 미지원 에이전트는 상태 없이 실행. 이 페이지엔 «panel» 용어 없음(layout·sidebar·tab 이 가장 가까움 — 요약 모델 기준, uncertain)."
    touches: []
    decides: [OQ7, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://github.com/BloopAI/vibe-kanban"
    supports: alternative
    claim: "덧붙임 — 작업 단위 칸반: Vibe Kanban(BloopAI, Apache-2.0, 2025-06 생성). 카드 = 사용자가 정의한 task(To Do/In Progress/Done), 카드마다 에이전트 배정·격리 workspace, MCP 서버로 다른 에이전트가 카드 조작. 단 검색 결과상 README 가 sunsetting(종료 중) 고지 — 안 열어 봄, uncertain. 2차 요약 기반."
    touches: []
    decides: [OQ5]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
repo_claims: []
unanswered: "herdr 와의 견줌은 사실 나열만: 같은 자리=데스크톱+모바일 앱, 로컬 상주 서버, worktree/작업별 에이전트 병렬, CLI 로 에이전트가 에이전트를 띄움, JS/플러그인 확장과 커뮤니티 갤러리(Paseo 809 플러그인 · herdr 1,503 mods 사이트 표기), 입력 대기 표시(Paseo 'Ready to review' · Orca 'Needs you' · herdr OSC 7501). 다른 자리=herdr 만 열린 상태 프로토콜 OSC 7501 명시, Orca 는 IDE 내장(diff·PR·브라우저), Paseo 는 daemon 플러그인+TS SDK. 미확인: 세 도구 모두 JSON 을 내는 CLI 여부, Orca·Paseo 의 Claude Code 연동 내부(훅/프로토콜) 방식, 권한·승인 질문 UI 상세, Orca 문서 사이트, 두 저장소 수치의 정확성(요약 모델 경유), Vibe Kanban 종료 공지 원문, 별칭 'Paradev(구 Superset)' 등 다른 동류 도구는 검토 안 함. repo_claims 는 이 주문이 레포 조사를 요구하지 않아 비움."

### 조사 11 — open-researcher · R3 · 묶음 5

```yaml
evidence:
  - url: "https://code.claude.com/docs/en/plugins/mods/overview.md"
    supports: both
    claim: "공식 문서. mod 는 플러그인이고 hooks 모듈(JS/TS)이 이벤트에 걸린다. 터미널은 v2.1.287 이상, Desktop 은 v2.1.286 이상에서 켜져 있다. 문서에 «안정/실험» 단계 표기는 찾지 못했다. 다만 «If you set CLAUDE_CODE_ENABLE_FUNCTION_HOOKS during early access, remove it. Claude Code v2.1.287 and later ignores it» 라는 문구가 있어 얼리 액세스는 2.1.287 에서 끝난 것으로 읽힌다. 단 이를 안정 단계로 선언한 문구는 아니다. 자리 표: 터미널·Desktop·VS Code(확장 2.1.299 이상)에서 그린다. `claude -p` 와 Agent SDK 는 훅은 돌지만 그림은 없다. 보안: «A mod is code that runs with your permissions… Mods aren't sandboxed» (파일 읽기·쓰기, 프로세스 시작, 네트워크, 다른 세션에 메시지 보내기 가능)."
    touches: []
    decides: [OQ7, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332 (잰 날 2026-11-30)", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/mods/overview.md"
    supports: both
    claim: "공식 예제 저장소는 anthropics/claude-code-playground 의 claude-code/mods 이고 예제는 셋이다. 문서는 «shares them as they are, without support» 라고 쓴다. ① token-weather: 프롬프트 위 띠에 컨텍스트 창 예보를 그린다. ② blast-radius: 위험한 셸 명령을 붙잡고 바뀔 것을 보인다. ③ replay-theater: `/replay` 로 마지막 턴의 파일 편집을 한 건씩 보인다. 내장 mod 소스는 anthropics/claude-code 의 mods/ 에 공개돼 있다: diff(`/diff` 패널), agents-md, sec-default, telemetry, easel(차트), privacy, hipaa-default."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code-playground/tree/main/claude-code/mods"
    supports: both
    claim: "예제 셋의 README 원문 확인(raw README 3개). token-weather: `ui.render` 의 `AbovePrompt` 에만 그리고 터미널 표면 전용이다. `$.session.usage()` 의 context 수치를 읽고, 도표는 «the terminal can't render Svg» 라서 블록 문자로 그렸다. blast-radius: 폭이 약 144열 이상이면 `Pane`, 좁으면 `AbovePrompt` 띠에 그린다. AskUserQuestion 은 쓰지 않는다. `$.process.run` 으로 find · du · git status · 마이그레이션 상태 명령을 돌리고 Bash 명령 문자열을 읽는다. replay-theater: 프롬프트 위 한 줄 힌트와 `/replay` 창(Pane)을 그린다. `tool.call` 이벤트의 Edit/Write/MultiEdit 를 메모리에 모으고 세션 안에서만 보관한다. 하위 agent 줄(AgentRow)과 질문 창 위 요소를 그리는 공식 예제는 없다. 저장소: 별 1554, Apache-2.0, 마지막 push 2026-11-30, 보관 안 됨(GitHub API). 예제는 Claude Code 2.1.287 이상 필요."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/mods/interface.md"
    supports: both
    claim: "그리는 자리와 한도(문서 원문). AgentRow 는 «A subagent's or teammate's row in the agent panel». AskUserQuestion: «A `ui.render` hook can't replace it.» «To add to the question dialog, `AskUserQuestion`, return a tree that holds the reference exactly once, with your elements above it.» VS Code 에서는 «the panel keeps its own question card and draws your elements above it». Pane: `$.ui.open` 으로 열고 columns 는 터미널 폭의 45% 이하다. 사용자가 시킨 일이 아니라 mod 가 스스로 연 패널은 «at least 144 columns» 터미널에서만 보이고, 한 번 직접 연 뒤엔 110열이다. 요소 표: Svg 는 Desktop·VS Code, Raster·Image 는 터미널(문서 표 «Raster, Image … Terminal»). 터미널에서 도표를 그리는 길은 Raster(문자 격자 히트맵·스파크라인) 이고 Image 는 PNG/RGBA 다. `$.store` 는 «saved as a JSON file of your plugin's own under ~/.claude/plugins/store/», 로컬 세션들이 공유하지만 get-set 은 원자적이지 않아 경합한다. 클라우드 세션에서는 다른 머신에서 저장한 값이 없을 수 있다."
    touches: []
    decides: [OQ7, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/mods/reference.md"
    supports: both
    claim: "한도표 원문. 질문 창 위 요소: «All mods' elements above the question dialog: 12 rows in the terminal and 48 in the Desktop app or the VS Code extension, counted at a 40-column width. Over the limit, the dialog appears without your elements.» Raster 한 개 512열×256행, Image 한 개 255×255, 한 트리 Raster 셀 262,144, Image 바이트 2 MiB, 트리 요소 20,000, 중첩 32단, 트리 글자 100,000자까지 그린다. `$.fs.read/write` 파일당 4 MiB, `$.process.run` 기본 30초(최대 10분)·stdout/stderr 각 4 MiB, `$.http.fetch` 본문 4 MiB·30초, `$.store` 합계 4 MiB JSON, `$.ui.invalidate('ui.render')` 는 초당 10회(터미널 보이는 패널은 30회)로 병합. Pane 높이는 dock 일 때 `scroll.bodyRows`, inline 일 때 한도까지 자라고 넘으면 통째로 스크롤. 자리 표: AgentRow 는 터미널과 VS Code Focus view 에서만, v2.1.326 이상; AskUserQuestion·Pane·AbovePrompt 는 터미널·Desktop·VS Code. BesidePrompt·Underlay 는 v2.1.331 이상; AbovePromptList 는 v2.1.323 이상; Placed(`$.ui.place`)는 v2.1.314 이상. 기능별 최소 판 예: `tool.offer`·breakPromptCache 변경 v2.1.331/v2.1.321, `ui.key` v2.1.333, `$.fs.read` offset/length v2.1.326, 재개된 하위 agent 의 `agent.spawn` v2.1.299. 문서에 «The GitHub copy can describe a newer or older Claude Code version than you run» 라는 경고가 있고 레포 d.ts 가 정본이다."
    touches: []
    decides: [OQ7, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/mods/api.md"
    supports: both
    claim: "여러 세션·레포·머신 질문(문서 원문). `$.fs`(read/write/exists/stat/list)와 `$.process`(run/spawn/open)는 «the same permissions as the user running Claude Code» 로 돌고 경로는 상대 경로면 세션 작업 디렉터리 기준, 절대 경로 제한은 문서에 적혀 있지 않다. 따라서 한 패널이 다른 레포 파일을 읽거나 `git`·`gh`·`ssh` 같은 프로그램을 돌려 다른 머신 자료를 가져오는 길은 열려 있다(문서가 «ssh» 예를 주지는 않는다. 이 부분은 추론이라 uncertain). `$.http.fetch` 로 네트워크도 된다. `$.session.send({to:{sessionId}})` 로 «another of your sessions» 에 메시지를 보낼 수 있고 `session.receive` 로 받을 수 있다. 하위 agent 는 `$.agent.list()` 의 id 로 지정한다. `$.store` 는 «kept between local sessions on the same machine» 이다. 모델: `$.model.complete`(effort 옵션 있음), `agent.spawn` 이벤트에서 `next({...e, model})` 로 하위 agent 모델 선택. 세션 모델·effort 자체를 바꾸는 API 는 이 문서에서 확인하지 못했다(uncertain; 커뮤니티 mod 는 `/model` `/effort` 명령 실행으로 바꾼다고 밝힘)."
    touches: []
    decides: [OQ7, OQ5, OQ2]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"
    supports: both
    claim: "변경 기록(원문 인용, 2.1.334~2.1.337 구간만 읽음. 파일이 커서 2.1.333 이하는 읽지 못했다). 최신은 2.1.337. 2.1.337: «Added `overflowY=\"scroll\"` for a mod's pane, unbound chords in `ui.key`», «Added picture cards for mods: in the terminal, a `Button` can hold `Box` and `Image` elements as one control». 2.1.336: «Added for mods: `$.process.open` to hold a long-lived child process». 2.1.335: «Added support for mods calling `on()` inside their `session.start` hook», `session.stop` 이벤트에 `source` · `via` 추가. 2.1.334: «Added `placement: \"full\"` and `Client` `autoFocus` so a mod's pane can fill the terminal in fullscreen mode». 읽은 구간에 «breaking» · «stable» · «experimental» 표기는 없었다. 이 레포가 잰 2.1.332 이후(2.1.333~337)에 mod 기능이 계속 더해지고 있다."
    touches: []
    decides: [OQ7, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: uncertain
  - url: "https://github.com/scasella/claude-flightdeck"
    supports: alternative
    claim: "병렬 작업 현황 후보. 에이전트·하위 agent 상태, 컨텍스트·비용, 권한 판정을 터미널 대시보드(패널 main/architect/gate/agents/loops/receipt/log)로 보인다. README: «reads and writes no files», 네트워크 요청 없음, 모델 호출 없음, 상태는 세션 메모리에만 두고 세션과 함께 끝난다(한 세션 범위). 훅: tool.call, tool.check, agent.spawn, turn.step, turn.complete 등. 요구: README 는 2.1.289 이상, 디렉터리 사이트는 2.1.330 이상으로 어긋난다. 패널 자동 열림은 144열 이상. 공식 아님. 별 385, MIT, 마지막 push 2026-11-19, 열린 이슈 2 (GitHub API). Pane/AgentRow/AskUserQuestion 사용 여부는 README 에 없어 확인하지 못했다."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/pedrowillen/claude-agent-tree"
    supports: alternative
    claim: "병렬 작업 현황 후보. Agents 패널(Pane)에 orchestrator 와 하위 agent 트리(모델·effort·토큰·도구·시간·답 첫 줄)를 그린다. 읽는 자료: 엔진 이벤트 훅, 세션 transcript 파일(제목), GitHub 최신 릴리스(업데이트 확인). `$.process.spawn` 으로 `node -` 로컬 서버(127.0.0.1:47821~47830 웹 페이지)를 세션 수명 동안 띄우고 같은 머신 세션이 서버를 공유한다. 승인 시 mod 폴더에서 `git pull --ff-only` 를 돌린다. 설치는 `CLAUDE_CODE_PLUGIN_DIRS` 또는 `--plugin-dir`(마켓플레이스 등재 아님). 공식 아님, 별 10, MIT, 마지막 push 2026-11-12."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/plagemes/claude-mods/tree/main/mods/mission-control"
    supports: alternative
    claim: "여러 세션 한 화면 후보이자 한계의 실제 예. mission-control 은 세션마다 `~/.claude/claude-mods/mission/sessions/<id>.json` 에 심박(heartbeat, 30초 넘으면 사라진 세션)을 쓰고 한 패널이 그 파일들을 읽어 세션별 카드(프로젝트·브랜치·모델·상태·비용·하위 agent)를 그린다. 일시정지·재개·턴 중단·메모 단추가 있고 클릭은 `inbox/<id>/…jsonl` 파일을 세션이 2초마다 읽는 식으로 전달한다. 즉 파일 읽기로 한 패널이 한 머신의 여러 세션을 볼 수 있다(각 세션에 mod 가 깔려 있어야 함). 다른 머신 사례는 찾지 못했다. 모음 저장소 plagemes/claude-mods: 200개 이상 mod, MIT, 별 8, 마지막 push 2026-10-15, Claude Code 2.1.292 이상 필요, 비공식. 같은 저장소의 model-advisor(모델 제안), smart-router(하위 agent 모델), permission-ping 등도 있다."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://www.claudepluginhub.com/plugins/plagemes-subagent-monitor-mods-subagent-monitor"
    supports: alternative
    claim: "2차(제3자 디렉터리 점수). subagent-monitor v1.1.2(MIT): `/agents-live` 가 2초마다 갱신되는 Subagents 패널을 연다. 디렉터리는 «runs unsandboxed with full access to your session», 훅 7개, 신뢰 점수 39/100, 별 5, 마지막 커밋 2026-10-08, 소유자 미인증, 버전 표기 불일치(v1.1.2 대 README v1.0.0)로 표시한다. 설치는 `/plugin marketplace add plagemes/claude-mods`."
    touches: []
    decides: [OQ5]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://www.claudemod.com/mods/flightdeck"
    supports: both
    claim: "2차. ClaudeMod 은 비공식(«not affiliated with Anthropic») 커뮤니티 디렉터리이고 항목마다 «Draws UI» · «Reads local project files, settings, transcripts, or environment variables» 같은 권한 표시와 GitHub 별을 싣는다. 등재 총수는 페이지에 없다. 다른 디렉터리: claudepluginhub.com(신뢰 점수·별·복사 클릭 수), awesomeclaudeplugins.com(검색 결과에 보임). 마켓플레이스 등록 수·설치 수 같은 공개 집계 단위는 찾지 못했다."
    touches: []
    decides: [OQ5]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://github.com/JakkapatB/open-effort"
    supports: alternative
    claim: "모델·effort 후보. 프롬프트 위 띠에 현재 effort 와 모델을 보이고 pane 에 전환 스위치·테마·기록을 둔다(검색 결과 요약 기준, README 원문은 직접 읽지 못해 uncertain). 별 33, MIT, 마지막 push 2026-11-14. 같은 종류: thomascouto/model-badge(브랜치·모델·effort 띠), damiandania/claude-model-effort(슬라이더가 `/model` `/effort` 를 실행해 세션 전환; 직접 읽으려 한 GitHub 주소가 404 라 저장소 존재·별 수는 확인 못함), aymenbouferroum/effortless, cmdaltctr/model-effort-router, alejanfh/model-effort, tjgazel/claude-usage-bar. 전부 비공식, 별 수·날짜는 위 둘 외에 재지 못했다."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://github.com/bizcrew-developer/claude-mermaid-preview"
    supports: alternative
    claim: "문서·도표 보기 후보. Markdown 파일을 패널에 열고 mermaid 블록을 그림으로 그린다(변경 시 자동 새로고침, 답 아래 View Plan 단추, `/mermaid-preview <파일>`). 단추는 Desktop·VS Code 에서만 보이고 터미널은 슬래시 명령만 된다. 첫 사용 때 `npm install -g @mermaid-js/mermaid-cli`(헤드리스 Chrome 내려받음)를 자동 실행한다. 별 0, 라이선스 없음(GitHub API license null), 마지막 push 2026-10-05. 터미널 도표 후보: maxp-riot/mermaid-render(터미널 이미지, macOS Apple Silicon·resvg 필요, Ghostty/cmux/kitty/iTerm2 설정 시, 별 0, MIT, push 2026-10-08), gecm0/render-mermaid·txssu/claude-mermaid·fasouto/termaid(유니코드 글자 그림). cc-mermaid 는 README 에 «mods are an early-access feature» 라고 쓴다(검색 요약; 공식 문서와 어긋나는 서술이라 둘 다 보고)."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://github.com/togishima/better-ask-picker"
    supports: alternative
    claim: "리뷰·승인 질문 후보(검색 결과 요약만 읽음, README 직접 확인 못함이라 uncertain). 자체 질문 도구를 등록해 별도 패널에서 모든 선택지를 한 화면에 보인다. 네이티브 AskUserQuestion 이 «최대 4 선택지, 배경 글을 넣을 곳 없음» 이라는 한계를 지적한다. 네이티브 질문 창 위에 `ui.render` 로 요소를 얹은 커뮤니티 예는 검색에서 찾지 못했다. 공식 문서에만 그 방식과 12행/48행 한도가 있다. 관련: i-noma-ru/claude-ask-choice 는 README 에서 mods API 를 «in early access and may change between versions» 라고 밝힌다(검색 요약)."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://github.com/tomstagl/cctop/blob/main/docs/claude-code-panels.md"
    supports: both
    claim: "2차(제3자 역공학 노트, Claude Code 2.1.270 기준, «Nothing here is documented upstream»). 오른쪽 옆 슬롯은 하나라 `/diff` 패널과 플러그인 Pane 이 같은 자리를 나눠 쓰며 둘이 동시에 보이지 않는다. 패널은 fullscreen 렌더러에서만 옆에 붙고 클래식 렌더러에선 프롬프트 위에 인라인으로 그린다. 하위 한도로 플러그인당 패널 8개를 적었다(공식 문서에서는 확인하지 못함). 같은 노트에 훅 워커 하나가 모든 플러그인을 맡아 세 번 죽으면 그 세션에서 플러그인이 꺼진다고 쓰여 있다. 낡은 판 기준이라 최신 동작과 다를 수 있다. cctop 자체(tomstagl/cctop): mod 가 아니라 터미널 대시보드이며 `/cctop` 으로 패널 또는 tmux 등 분할로 열고 `~/.claude/sessions/*.json` · transcript `.jsonl` 을 읽는다. 단일 세션에 붙고 다른 세션은 계정 수준 정보로만 보인다. 별 18, MIT, 마지막 push 2026-12-05."
    touches: []
    decides: [OQ7, OQ5]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-code/issues/104818"
    supports: alternative
    claim: "2차(사용자 이슈, 검색 결과 요약만 읽음). Desktop Code 탭에서 Pane 트리가 약 120행(줄바꿈 글 포함)이면 렌더러가 조용히 멈춘다는 신고. 다른 열린 요청: #107847(패널 도킹 쪽·배경 선택), #101313(Remote Control 클라이언트에 mod 화면), #99401(VS Code 확장에서 mod 패널; 현재는 문서상 2.1.299 이상에서 그린다). 해결 여부는 확인하지 못했다."
    touches: []
    decides: [OQ7]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://api.github.com/repos/anthropics/claude-code"
    supports: both
    claim: "커뮤니티 크기 단위(있는 것). 공식 저장소 anthropics/claude-code: 별 158,203, 마지막 push 2026-12-05, 라이선스 칸 null(GitHub 가 인식하는 SPDX 라이선스 없음). 후보 저장소 별은 위 항목들에 적었다(0~385). 마켓플레이스 등록 수 · 플러그인 설치 수의 공식 집계는 확인하지 못했다. 공개된 크기 단위는 GitHub 별과 제3자 디렉터리의 점수·«200+ mods» 자체 표기뿐이다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| claude-code | 2.1.332 | 2026-11-30 | 기록 | 잰 판을 기록만 한다 |"
    claim: "레포가 잰 Claude Code 판은 2.1.332(2026-11-30, 강도 «기록»)이다. 이 기계의 2.1.337 과 changelog 최신 2.1.337 은 그보다 다섯 판 새롭다. 이 레포에는 mod 가 필요하다는 최소 판 요구가 적혀 있지 않다. mod 문서의 최소 판은 터미널 v2.1.287, Pane AbovePrompt 는 그 이상, AgentRow 는 v2.1.326, BesidePrompt·Underlay 는 v2.1.331 이다."
    touches: []
    decides: [OQ7, OQ5]
  - id: RC2
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 세션 기록 / - 이 칸들은 Claude Code 의 문서에 없고 판에 따라 바뀔 수 있다."
    claim: "레포는 세션 기록 파일 칸에 이미 기대고 있고(확인한 판 2.1.296–2.1.327) 그 칸이 문서에 없다고 스스로 적었다. 한 화면이 여러 세션을 보이려고 transcript·세션 파일을 읽는 길은 같은 종류의 문서에 없는 의존이다. 반면 mod API 는 문서에 있다."
    touches: []
    decides: [OQ7]
  - id: RC3
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 권장 도구 / herdr-core(`hc`) — 권장."
    claim: "이 파일은 아직 herdr 를 «권장» 으로 적고 있다(hc 0.1.21). 메모리의 «herdr 필수» 결정(2026-12-06)과 글자가 다르다. 이 파일은 의존 문서 쪽 반영이 아직 안 된 상태로 읽힌다."
    touches: []
    decides: [OQ2, OQ7]
unanswered: "공식 문서에서 mod API 의 안정 단계(stable/experimental) 선언을 찾지 못했다. 변경 기록은 2.1.333 이하와 «breaking» 구간을 읽지 못했다. 마켓플레이스 등록 수 · 설치 수 집계, 다른 머신 자료를 보인 실제 패널 예, 질문 창 위에 요소를 얹은 커뮤니티 예, 터미널에서 Image · Raster 로 도표를 그린 공개 예(문서의 히트맵 예제와 maxp-riot/mermaid-render 의 README 만 확인)는 확인하지 못했다. 커뮤니티 후보의 마지막 변경일은 GitHub API 의 pushed_at 으로만 쟀다. 일부 후보(open-effort 등)는 README 원문을 직접 읽지 못했다."
```

### 조사 13 — orchestrator · R3 · 묶음 5

본체가 조사 11 · 12 의 주장을 1차 자료에서 직접 본 것(2026-12-06). 받은 웹 글은 자료로만 썼다 — 아무것도 설치하거나 돌리지 않았다.

- GitHub API(직접): getpaseo/paseo 별 27,173 · 라이선스 칸 NOASSERTION · push 2026-12-05 / stablyai/orca 별 157,867 · MIT · 생성 2026-03-17 · push 2026-12-05 / BloopAI/vibe-kanban 별 28,913 · Apache-2.0 · 보관 아님 / anthropics/claude-code-playground 별 1,554 · Apache-2.0 · push 2026-11-30 / scasella/claude-flightdeck 별 385 · MIT · push 2026-11-19 / pedrowillen/claude-agent-tree 별 10 · MIT · push 2026-11-12 / plagemes/claude-mods 별 8 · MIT · push 2026-10-15. 조사 12 가 「비정상적으로 커서 불확실」 이라 한 Orca 의 별 수는 API 가 같은 값을 냈다.
- Paseo README(raw) 42행: 「Paseo is an open source agentic development environment for desktop, mobile, web, and CLI.」 · 44행 「Run many agents at once, each in its own worktree.」 · 51행 「No telemetry, tracking, or forced login.」 · 68–79행 플러그인은 daemon 에서 돌고 「install only code you trust」 · 159행 「Build issue integrations, dashboards, and orchestration services with `@getpaseo/client`」 · 236행 Apache-2.0.
- paseo.sh: 「809 community plugins」 · 옆줄 구획 「Ready to review」 · 「Working」. 플러그인 문서(paseo.sh/docs/plugins): 「It can add screens and sidebar items, workspace panels, file panels, Command Center items, slash commands, …」.
- Orca README(raw) 8행 MIT 배지 · 21행 「Bring your own everything: your Claude Code or Codex」 · 162–164행 「See your GitHub and Linear tasks in one place, and start a workspace for each」 · 190–194행 플러그인. orca.dev/plugins: 패널 갈래에 「Session & Issue Dashboard」(작업 폴더 · 여러 에이전트 세션을 Jira · GitHub 이슈와 나란히) · 「Activity Monitor」(3.3k installs) 등 — 재는 단위는 설치 수다. orca.dev/docs/plugins 는 404 라 패널이 그릴 수 있는 것은 못 봤다. 쓰임 자료 보내기는 조사 보고로만 받았다.
- Vibe Kanban README(raw) 19–20행: 「Vibe Kanban is sunsetting.」
- Claude Code mod 문서 overview.md 52–56행: 공식 예제는 `claude-code-playground` 의 `claude-code/mods` — token-weather · blast-radius · replay-theater 셋.
- interface.md 211행 「A `ui.render` hook can't replace it.」(질문 창) · 285행 「return a tree that holds the reference exactly once, with your elements above it」 · 336행 mod 가 스스로 연 패널은 「only in a terminal at least 144 columns wide」, 사용자가 한 번 연 뒤엔 110열 · 351행 VS Code 는 「draws your elements above it」.
- reference.md 127행 `AgentRow` 는 터미널과 VS Code Focus view · v2.1.326 이상 · 199행 질문 창 위 요소 한도 「12 rows in the terminal and 48 in the Desktop app or the VS Code extension, counted at a 40-column width」.
- api.md 380–385행: 「A mod can send a plain-text message to another of your sessions, to one of this session's subagents, or to a teammate」 · `$.agent.list()`.
- mission-control README(raw) 2행 「One dashboard for every Claude session on your machine」 · 16행 「Install it in every session you want to see」 · 51행 세션마다 `~/.claude/claude-mods/mission/sessions/<id>.json` 에 심박을 쓴다 · 52행 누름은 `inbox/<id>/…jsonl` 로 전한다 · 55행 한계.
- claude-flightdeck README(raw) 8행: 「A Claude Code mod that puts a live agent dashboard in your terminal」 — 컨텍스트 · 비용 · 권한 확인 · 하위 agent 카드. claude-agent-tree README(raw) 3행: 하위 agent 트리에 모델 · effort · 토큰 · 33–45행 설치는 `CLAUDE_CODE_PLUGIN_DIRS` 또는 `--plugin-dir`.
- 이 기계: `~/.claude/plugins/store/` 에 내장 mod 둘(agents-md · diff)의 저장 파일이 있다 — mod 가 이 기계에서 돌고 있다.
- 확인 못 한 것: 조사 11 이 검색 요약으로만 낸 후보들(open-effort · claude-mermaid-preview · better-ask-picker · cctop 노트 · 이슈 104818) — 본체도 원문을 읽지 않았다. mod API 의 안정 단계 선언(문서에서 못 찾음 — 조사 보고와 같다). 다른 머신의 자료를 보인 mod 패널의 실제 예.

## R3

### 지금 이해

(경로 a · landscape) S6 에 따라 레퍼런스를 두 갈래로 찾았다 — Claude Code mod 쪽(공식 예제 셋 · 커뮤니티 현황판 mod)과 Paseo · Orca 쪽(herdr 와 같은 부류의 도구, 둘 다 플러그인 갤러리가 있다). 바뀐 것: Claude Code mod 로 한 머신의 여러 세션을 한 패널에 보인 실제 예(mission-control)가 있다 · 질문 창 위에 배경을 얹은 커뮤니티 예는 찾지 못했다(공식 문서에만 있다) · 작업 단위 칸반이던 Vibe Kanban 은 종료 공지를 냈다.

- 확인 RC36 — 확인 — plugins/spec-distill/dependencies.md#의존 표 — 20행 「| claude-code | 2.1.332 | 2026-11-30 | 기록 | 잰 판을 기록만 한다 |」. 다른 플러그인 셋도 2.1.332(2026-11-26). mod 를 쓰려면 필요한 최소 판 요구는 레포에 없다
- 확인 RC37 — 확인 — plugins/spec-distill/dependencies.md#세션 기록 — 29행 「이 칸들은 Claude Code 의 문서에 없고 판에 따라 바뀔 수 있다」. 레포는 문서에 없는 세션 기록 칸에 이미 기대고 있다
- 확인 RC38 — 확인 — plugins/spec-distill/dependencies.md#권장 도구 — 36행 「herdr-core(`hc`) — 권장」. 사용자가 정한 「herdr 필수」 는 아직 이 파일에 없다(이 일의 결과로 바뀔 자리다)

조사 호출 10/60 · 이 라운드 본체 직접 5
사실로 보고 직접 답한 질문 2개 — 「파세오」 · 「오르카」 가 어느 제품인가 · getpaseo/paseo 와 stablyai/orca(병렬 코딩 에이전트 도구, 직접 받은 README 로 확인) / Claude Code mod 로 여러 세션을 한 화면에 보일 수 있는가 · 한 머신 안에서는 실제 예가 있다(세션마다 파일에 상태를 쓰고 한 패널이 읽는다), 다른 머신 예는 못 찾았다
밀린 질문 4개 — 「herdr 필수」 는 코어(hc)까지인가 앱까지인가 / 단위 모델(서버 · 레포를 무엇에 대응시킬까) / 도표 요구를 둘 자리 / herdr 없이 쓰던 소비자가 넘어가는 길
줄인 사실 7개

- Paseo: 데스크톱 · 모바일 · 웹 · CLI, 상주 daemon. 옆줄이 작업 폴더를 「Ready to review · Working · Done」 으로 묶는다. 플러그인이 화면 · 옆줄 · 작업 패널 · 파일 패널을 더하고 TypeScript SDK 가 있다. 플러그인 809개(사이트 표기). 0.19.2. 쓰임 자료를 보내지 않는다고 밝힌다. Apache-2.0(README) · GitHub 라이선스 칸은 비어 있다.
- Orca: 데스크톱 + 모바일. 「Needs you」 구획 · GitHub 와 Linear 작업 목록에서 작업 폴더를 시작한다. 플러그인 갤러리(테마 · 언어 · 패널, 설치 수 표기). 1.4.291. MIT. 별 157,867.
- Claude Code mod 공식 예제 셋은 프롬프트 위 띠와 패널을 그린다. 하위 agent 줄 · 질문 창 위 요소를 그리는 공식 예제는 없다. 예제 저장소는 「without support」 다.
- 커뮤니티 mod: claude-flightdeck(별 385 — 한 세션의 에이전트 · 비용 · 권한 판정 현황판) · claude-agent-tree(별 10 — 하위 agent 트리에 모델 · effort) · mission-control(별 8 저장소 — 한 머신의 여러 세션 카드). 모델 · effort 를 보이는 mod 가 여럿 있다(조사 보고 · 일부는 원문 미확인).
- mod 가 스스로 연 패널은 터미널 폭 144열 이상에서만 보인다. 질문 창 위 요소는 터미널 12줄까지이고 넘으면 요소 없이 질문 창만 뜬다.
- mod API 의 안정 단계 선언은 문서에서 찾지 못했다. 2.1.333–2.1.337 에 mod 기능이 계속 더해졌다(조사 보고 — 변경 기록 일부만 읽음).
- 세 부류(herdr · Paseo · Orca · Claude Code mod) 어디에도 로드맵 · 에픽 같은 사용자 단위를 기본으로 보이는 화면은 없다. 가장 가까운 꼴은 Orca 갤러리의 Session & Issue Dashboard 와 herdr 갤러리의 OpenSpec 패널 · xo Board 다.

### 다음 결정

OQ8: 「파세오나 오르카의 경우는 안하는 쪽인데 이쪽에도 커뮤니티가 있으니까」 를 어떻게 읽을까 · 추천: 레퍼런스로만 본다
OQ9: 찾은 레퍼런스를 결과물에 어떻게 실을까 · 추천: 레퍼런스로 싣고 설계에서 고른다
OQ10: 숨은 위험 열넷을 결과물에 어떻게 실을까 · 추천: 전부 싣는다
OQ2: herdr 필수로 바꿀 때 하위 agent 로 도는 일을 어디까지 세션으로 옮길까 · 추천: 리뷰어 · 품질 게이트는 하위 agent 로 둔다

### 질문

(경로 b · judgment — 넷을 한 번에 묻는다. 서로 기대지 않는다)

OQ8 — 「파세오나 오르카의 경우는 안하는 쪽인데 이쪽에도 커뮤니티가 있으니까」 를 제가 어떻게 읽어야 합니까? Paseo · Orca 는 herdr 와 같은 부류의 도구이고 둘 다 플러그인 갤러리가 있습니다.

- 「레퍼런스로만 본다 (권장)」 — 얻음: 기반은 herdr 와 Claude Code 로 두고, Paseo · Orca 와 그 커뮤니티의 화면 · 플러그인을 참고 자료로 싣는다 · 내줌: 그 도구가 기반으로 더 맞았더라도 견주지 않고 지나간다
- 「기반 후보로도 연다」 — 얻음: Paseo · Orca 를 herdr 와 나란히 기반 후보로 견준다 · 내줌: 「기반은 herdr」 가 다시 열려 조사와 결정이 는다
- 「Claude Code mod 쪽을 말한 것」 — 얻음: 커뮤니티 레퍼런스 찾기를 Claude Code mod 쪽에 모은다 · 내줌: Paseo · Orca 쪽 화면은 결과물에 싣지 않는다

OQ9 — 찾은 레퍼런스(herdr 갤러리 · Claude Code mod · Paseo · Orca)를 결과물에 어떻게 실을까요? 로드맵 · 에픽 단위를 그대로 보이는 것은 어디에도 없었습니다.

- 「레퍼런스로 싣고 설계에서 고른다 (권장)」 — 얻음: 후보 전부를 출처 · 유지 · 라이선스와 함께 싣고, 무엇 위에 지을지는 설계가 후보 코드를 읽은 뒤 묻는다 · 내줌: 바탕이 정해지지 않아 설계 첫머리에 결정 하나가 남는다
- 「새로 짓는다고 지금 정한다」 — 얻음: 남의 코드를 싣지 않아 검토 · 유지 부담이 없다 · 내줌: 쓸 만한 기성 부품이 있어도 다시 만든다
- 「더 찾는다」 — 얻음: 빠진 레퍼런스를 메운다 · 내줌: 조사가 한 바퀴 더 돈다

OQ10 — 조사가 찾은 숨은 위험 열넷(herdr 가 제품 셋 · 하위 agent 가 herdr 목록에 없음 · mod 가 플러그인 갱신 밖 · 판 변경으로 패널이 깨짐 등)을 결과물에 어떻게 실을까요?

- 「전부 싣는다 (권장)」 — 얻음: 열넷이 결과물에 실려 설계가 하나씩 답한다 · 내줌: 가벼운 위험까지 다뤄 설계가 길어진다
- 「무거운 것만 싣는다」 — 얻음: 설계가 큰 위험에 집중한다 · 내줌: 뺀 위험이 실제로 터지면 대비가 없다
- 「다시 살핀다」 — 얻음: 위험을 더 캔다 · 내줌: 조사가 한 번 더 돈다

OQ2 — herdr 필수로 바꿀 때 리뷰어 · 품질 게이트까지 herdr 세션으로 옮길까요? 지금은 herdr 가 있어도 하위 agent 로 돌고, 쓰기 금지는 agent 정의가 막습니다. 리뷰어 agent 로 시작한 세션도 읽기 도구만 받는 것은 확인했습니다.

- 「하위 agent 로 둔다 (권장)」 — 얻음: 쓰기 금지와 판정의 독립이 지금 장치 그대로 남고, 걷어 낼 것은 「herdr 가 없으면 하위 agent」 한 자리다 · 내줌: 그 단계는 herdr 목록에 안 보여 기록 장치(훅 등)를 따로 지어야 한다
- 「리뷰어도 세션으로 옮긴다」 — 얻음: 모든 일이 herdr 한 목록에 보인다 · 내줌: 쓰기 금지를 띄우는 명령으로 다시 세워야 하고, 판정 중인 세션에 말이 끼어들 길이 생긴다
- 「설계에서 정한다」 — 얻음: 화면 자리가 정해진 뒤 함께 정한다 · 내줌: 필수 전환의 범위가 설계 전까지 열려 있다

### 답

→ S7 (OQ8)
→ S8 (OQ9 — 적은 말. 읽은 것: 첫째 선택지 「싣고 설계에서 고른다」 이고, 설계에 가서 레퍼런스를 더 찾는다)
→ S9 (OQ10)
→ S10 (OQ2)

## R4

### 지금 이해

(경로 b · derived 차원 넷) S7–S10 으로 레퍼런스 · 위험 · 리뷰어 자리가 정해졌다 — Paseo · Orca 는 레퍼런스로만 보고, 레퍼런스는 결과물에 싣고 설계에서 고르며 그때 더 찾고, 위험 열넷은 전부 싣고, 리뷰어 · 품질 게이트도 herdr 세션으로 옮긴다. 이 라운드에 새 조사는 없고, R1 부터 밀린 질문 넷을 레포에서 확인한 사실과 함께 묻는다. root_problem 은 S1 의 원문 「작업이 너무 병렬로 돌고 여러 곳에 흩어져 있어 현황을 따라가기 어렵다.」 와 「목표: 대시보드 하나에서 스펙 · 계획 · 태스크 · 진행 상황을 보고, 내가 현황을 따라갈 수 있어야 한다.」 로 닫는다.

조사 호출 10/60 · 이 라운드 본체 직접 1
사실로 보고 직접 답한 질문 0개
밀린 질문 3개 — 리뷰 넷의 배경을 보이는 길(화면 자리와 얽힌다) / herdr mod 를 싣고 갱신하는 길의 처분 / 열린 질문 목록 확인
줄인 사실 4개

- 세션 담당자 길은 코어(`hc`)만 있으면 돈다. 패널은 herdr 앱이 있어야 하고, 앱은 Linux 에서 데스크톱 세션과 Vulkan 이 필요하며 Intel Mac 은 소스로 빌드해야 한다(조사 10).
- 의존 표의 강도는 셋이다 — 멈춤(없거나 낮으면 멈춘다) · 알림(알리고 진행) · 기록(판만 적는다). herdr-core 는 표 밖의 「권장」 이다(RC22 · RC31). python · git 은 「멈춤」 이고 없으면 진입에서 멈추고 설치를 안내한다.
- 에픽 단계는 아홉이다 — 대기 · 준비 · 설계 중 · 계획 · 구현 중 · 구현 끝 · PR · 머지됨 · 끝남(`roadmap_status.py` 67행, 스크립트가 git 에서 계산해 `--json` 으로 낸다 — RC34). 레포의 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다. herdr 쪽 단위는 머신 · space · tab 이다(설치본 AGENTS.md 의 라벨 `herdr.space` · `herdr.tab`).
- 도표를 요구하는 자리는 지금 없다(R1 의 확인). 설계문서는 superpowers 의 brainstorming 이 쓰므로 이 레포가 요구를 둘 수 있는 자리는 설계문서 리뷰 프로필(`references/docreview-profiles/design-doc.md` 의 `must_catch` · `required_sections`)과 로드맵 템플릿(`templates/roadmap-template.md` — 절 여섯, 도표 자리 없음)이다.

### 다음 결정

OQ11: 「herdr 필수」 는 코어(hc)까지인가 앱까지인가 · 추천: 코어는 필수, 앱은 화면 자리와 함께 정한다
OQ12: herdr 없이 쓰던 소비자는 어떻게 넘어가게 할까 · 추천: 진입에서 멈추고 설치를 안내한다
OQ13: 칸반의 카드와 칸을 무엇으로 할까 · 추천: 카드는 에픽, 칸은 에픽 단계
OQ14: 도표 요구를 어디에 둘까 · 추천: 리뷰 프로필과 로드맵 템플릿

### 질문

(경로 b · judgment — 넷을 한 번에 묻는다. 서로 기대지 않는다)

OQ11 — 「herdr 필수」 는 무엇까지입니까? herdr 는 코어(`hc`, 세션을 띄우는 것)와 앱(패널이 사는 창)이 따로입니다. 앱은 화면 없는 Linux 에서 안 돌고 Intel Mac 은 소스로 빌드해야 합니다.

- 「코어는 필수, 앱은 화면과 함께 정한다 (권장)」 — 얻음: 세션 길은 지금 하나로 정해지고, 앱 요구는 화면을 herdr 패널로 할 때만 붙는다 · 내줌: 앱이 필수인지가 설계까지 열려 「필수」 의 범위가 한 번 더 갈린다
- 「코어와 앱 둘 다 필수」 — 얻음: 길이 하나다 — 누구나 같은 창에서 본다 · 내줌: 화면 없는 Linux · Intel Mac 소비자는 못 쓰거나 소스로 빌드해야 한다
- 「코어만 필수」 — 얻음: SSH · 화면 없는 서버에서도 쓴다 · 내줌: 앱 없는 소비자에게 보일 화면을 따로 지어야 해 길이 갈린다

OQ12 — herdr 없이 쓰던 소비자는 어떻게 넘어가게 할까요? 지금은 herdr 가 없으면 알리기만 하고 하위 agent 로 돕니다.

- 「진입에서 멈추고 설치를 안내한다 (권장)」 — 얻음: 길이 하나다 — python · git 같은 다른 필수 도구와 같은 꼴 · 내줌: 판을 올린 날부터 herdr 없는 소비자는 지휘를 못 돌린다
- 「한 판은 알리고 다음 판부터 멈춘다」 — 얻음: 소비자가 준비할 시간을 얻는다 · 내줌: 그 사이 두 길(세션 · 하위 agent)을 함께 유지한다
- 「설계에서 정한다」 — 얻음: 필수의 범위가 정해진 뒤 함께 정한다 · 내줌: 넘어가는 길이 설계 전까지 열려 있다

OQ13 — 칸반의 카드와 칸을 무엇으로 할까요? 레포의 단위는 로드맵 > 에픽 > plan(PR) > task 이고, 에픽 단계 아홉(대기 … 머지됨 · 끝남)은 스크립트가 git 에서 계산합니다.

- 「카드는 에픽, 칸은 에픽 단계 (권장)」 — 얻음: 있는 스크립트의 단계를 그대로 써 새 상태를 만들지 않는다 — 로드맵은 줄 묶음, 서버 · 레포는 거르는 축, plan · task 는 카드 안 · 내줌: 로드맵 밖에서 하는 일은 칸반에 안 보인다
- 「카드는 task」 — 얻음: 가장 잘게 보인다 · 내줌: 카드가 많아져 한눈에 보기 어렵다
- 「설계에서 정한다」 — 얻음: 화면 후보를 본 뒤 정한다 · 내줌: 단위가 열려 있어 설계 첫머리 결정이 는다

OQ14 — 「설계문서 · 로드맵에 도표 필수」 를 어디에 둘까요? 지금은 요구하는 자리가 없습니다.

- 「리뷰 프로필과 로드맵 템플릿에 둔다 (권장)」 — 얻음: 설계문서는 리뷰가 도표 없음을 지적하고 로드맵은 틀에 도표 자리가 생긴다 — 새 장치 없이 있는 자리 둘 · 내줌: 리뷰를 건너뛴 설계문서는 도표 없이 지나간다
- 「기계 검사로 막는다」 — 얻음: 도표 없는 문서는 게이트에서 멈춘다 · 내줌: 검사 스크립트가 늘고, 도표가 필요 없는 작은 설계도 막힌다
- 「설계에서 정한다」 — 얻음: 도표를 보이는 길이 정해진 뒤 함께 정한다 · 내줌: 요구 자리가 설계 전까지 열려 있다

### 답

→ S11 (OQ11)
→ S12 (OQ12)
→ S13 (OQ13 — 적은 말. 읽은 것: 「3」 은 셋째 선택지 「설계에서 정한다」 · 표준에 맞게 가기를 바란다 · 무엇을 만들지와 UX 는 사용자와 깊게 잡되 본체가 먼저 생각을 낸다. OQ13 은 열린 채로 결과물에 싣는다)
→ S14 (OQ14)

## R5

### 지금 이해

(경로 b · 되묻기) S11–S14 로 필수의 범위(코어는 필수, 앱은 화면과 함께) · 넘어가는 길(진입에서 멈추고 설치 안내) · 도표 요구 자리(리뷰 프로필과 로드맵 템플릿)가 정해졌고, 칸반 단위는 S13 에 따라 설계에서 사용자와 깊게 잡는다. S13 의 「표준에 맞게」 가 무엇을 가리키는지와 「깊게 잡는」 자리를 되묻고, 표준 · 관례 조사 하나를 띄웠다(묶음 6 — 결과는 다음 라운드에 싣는다).

조사 호출 11/60 · 이 라운드 본체 직접 0
사실로 보고 직접 답한 질문 0개
밀린 질문 2개 — 표준 · 관례 조사 결과를 어떻게 실을까 / 열린 질문 목록 확인
줄인 사실 0개

### 다음 결정

OQ15: S13 의 「표준에 맞게」 는 무엇의 표준을 가리키나 · 추천: 있는 표준은 다 따른다
OQ16: 무엇을 만들지와 UX 를 깊게 잡는 일을 어느 단계에서 할까 · 추천: 설계 단계에서
OQ17: 리뷰 넷의 배경을 어디에 보이는 쪽으로 잡을까 · 추천: 답하는 자리에 요약, 전문은 패널
OQ18: 사용자가 보는 것과 에이전트가 읽는 것(설계 · 로드맵)을 어떻게 같게 할까 · 추천: 정본 하나에서 화면을 그린다

### 질문

(경로 b · judgment — S13 의 청 「먼저 너의 생각을 이야기해야겠지」 에 따라 본체의 생각을 먼저 냈다. 확정이 아니라 설계에서 함께 잡을 출발점이다)

본체가 먼저 낸 생각:

- 만들 것은 세 겹이다 — 자료(화면이 무엇이든 읽는 JSON: 에픽 단계 · 세션 상태 · 리뷰 전문), 화면(herdr 패널 · Claude Code mod), 문서(도표 요구). 자료가 먼저다 — 화면 자리가 열려 있어도 자료는 같다.
- 화면은 자리마다 강한 쪽이 다르다 — 여러 세션 · 여러 머신의 현황은 herdr 패널, 답하는 그 자리의 배경은 Claude Code 의 질문 창 위, 긴 문서와 도표는 패널. 다만 화면 둘은 「길이 갈라지지 않게」 와 부딪칠 수 있다.
- 칸은 「내 차례」 가 먼저다 — herdr 의 Needs you · Paseo 의 Ready to review · Orca 의 Needs you 처럼 세 도구가 모두 사람을 기다리는 일을 맨 앞에 둔다. 에픽 단계 아홉은 널리 쓰이는 큰 분류 셋(할 일 · 진행 중 · 끝)에 대응시킬 수 있다.
- UX 에서 중요하다고 보는 것 넷 — 내 차례인 것이 맨 위 · 카드에서 산출물(설계 · 계획 · PR)로 한 번에 · 글보다 도표 먼저 · 답하는 자리와 배경이 한 시야.

OQ15 — 「가능하면 표준에 맞게」 의 표준은 무엇을 가리킵니까?

- 「있는 표준은 다 따른다 (권장)」 — 얻음: 단위 · 상태 이름, 화면 부품, 열린 규격 어디서든 널리 쓰이는 것을 먼저 찾고 없을 때만 새로 정한다 · 내줌: 표준을 찾아 맞추는 조사가 설계마다 붙는다
- 「작업 단위와 상태만」 — 얻음: 칸반의 카드 · 칸 이름과 계층을 널리 쓰이는 도구의 관례에 맞춘다 · 내줌: 화면 꼴은 표준과 무관하게 정해진다
- 「화면 부품과 조작만」 — 얻음: herdr · Claude Code 가 주는 부품과 지침대로 짓는다 · 내줌: 단위 이름은 devbrew 것 그대로 남는다

OQ16 — 무엇을 만들지와 UX 를 깊게 잡는 일을 어느 단계에서 할까요? 지금은 문제와 근거를 모으는 단계이고, 다음이 설계 단계입니다.

- 「설계 단계에서 (권장)」 — 얻음: 이 단계는 문제 · 근거 · 레퍼런스까지 마치고, 설계에서 화면을 하나씩 놓고 제 안을 먼저 낸 뒤 묻는다 · 내줌: 화면 논의가 한 단계 뒤로 간다
- 「지금 이 단계에서」 — 얻음: 결과물에 무엇을 만들지가 더 굳어 실린다 · 내줌: 이 단계가 길어지고 설계 단계와 일이 겹친다

OQ17 — 리뷰 넷(문서 리뷰 지적 · 옮긴 질문 · 코드 리뷰 · 승인과 머지)의 배경을 어디에 보이는 쪽으로 잡을까요? 답은 지금처럼 질문 창에서 받습니다.

- 「답하는 자리에 요약, 전문은 패널 (권장)」 — 얻음: 질문 창 바로 위에 배경 요약을 두고 긴 전문과 도표는 패널에서 본다 — 답하는 자리와 배경이 한 시야 · 내줌: 화면 둘을 함께 지어야 하고, 질문 창 위 자리는 터미널 12줄뿐이며 남이 써 본 예가 없다
- 「패널에만」 — 얻음: 화면이 하나다 · 내줌: 답하는 창과 배경 창 사이를 눈이 오간다
- 「설계에서 함께 정한다」 — 얻음: 화면을 놓고 정한다 · 내줌: 방향이 설계 전까지 열려 있다

(라운드 중 사용자가 덧붙인 말 — S15, 질문 창을 띄우기 전에 받았다) 「그리고 내가 보는 것과 에이전트가 이해하는게 같아야해 설계나 로드맵이」

OQ18 — 「내가 보는 것과 에이전트가 이해하는 게 같아야 한다」 를 어떻게 지킬까요? 지금 설계문서와 로드맵은 에이전트가 읽는 md 파일이고, 도표는 그 파일 밖의 그림이 되기 쉽습니다.

- 「정본 하나에서 화면을 그린다 (권장)」 — 얻음: 에이전트가 읽는 파일이 정본이고 도표도 그 파일 안에 글자 원본으로 두어, 화면은 그 파일을 그대로 그린다 — 따로 쓴 요약이나 그림이 없다 · 내줌: 화면이 정본의 꼴에 묶여 보기 좋게 다듬을 여지가 준다
- 「사람용과 에이전트용을 따로 두고 어긋남을 검사한다」 — 얻음: 사람용 화면을 자유롭게 다듬는다 · 내줌: 둘을 맞추는 검사를 지어야 하고, 검사가 놓치면 어긋난 채 지나간다
- 「설계에서 함께 정한다」 — 얻음: 도표를 보이는 길과 함께 정한다 · 내줌: 정본이 무엇인지가 설계 전까지 열려 있다

(라운드 중 사용자가 이어 덧붙인 말 — S16, 질문 창을 띄우기 전에 받았다) 「그거를 가장 잘 설명해주는게 도표라고 생각하고」

본체가 읽은 것(확정 아님 — OQ18 의 답으로 확인받는다): 사람과 에이전트가 같은 것을 이해하게 하는 가운데 자리가 도표다. 그래서 OQ18 의 첫 선택지는 「도표의 원본을 정본 파일 안에 글자로 두어 사람은 그림으로, 에이전트는 같은 원본으로 읽는다」 로 묻는다.

### 답

→ S17 (OQ15)
→ S18 (OQ16 — 적은 말. 읽은 것: 「1」 은 첫째 선택지 「설계 단계에서」 · 칸반만이 아니라 레퍼런스에서 더 가져올 부분을 보고 목록으로 낸다 — 목록은 다음 라운드에 낸다)
→ S19 (OQ17 — 적은 말. 읽은 것: 「3」 은 셋째 선택지 「설계에서 함께 정한다」 · 전문이 아니라 핵심을 본다 · 보이는 꼴의 예는 「정할 것 · 추천 · 근거 · 위험」. 본체가 선택지에 넣은 「전문은 패널」 은 사용자가 바란 것이 아니었다 — 정정으로 적는다. OQ17 은 이 꼴 요구와 함께 열린 채로 결과물에 싣는다)
→ S20 (OQ18 — 적은 말. 읽은 것: 「3」 은 셋째 선택지 「설계에서 함께 정한다」 · 글을 아예 안 보겠다는 뜻이 아니다 — 도표가 가장 잘 설명하되 글도 본다. OQ18 은 S15 · S16 · S20 과 함께 열린 채로 결과물에 싣는다)

→ landscape 재개방: S18 — 레퍼런스에서 칸반 밖으로 가져올 것의 목록을 내고 그 처분 S 로 다시 닫는다

### 조사 14 — open-researcher · R5 · 묶음 6

조사 보고. 확인일은 모두 2026-12-06이다. 두 가지는 공식 문서로 직접 읽지 못해 uncertain으로 표시했다. 하나는 Linear 상태 분류의 원문이다. Linear 문서 URL 4개가 404였고, 값은 검색 결과 요약으로만 얻었다. 다른 하나는 Jira Initiative가 공식 계층에 들어 있는지다. 레포는 읽지 않아 repo_claims는 비었고, 레포 판은 확인하지 않았다. 기술 주장의 `version`은 upstream 판만 적었다.

「표준」(표준화 기구나 공개 규격 문서가 있는 것)과 「관례」(여러 제품이 비슷하게 하는 것)는 항목마다 claim 앞에 [표준] · [공개 규격] · [관례]로 갈랐다. 둘 중 어느 쪽인지 확신하지 못한 것은 claim 안에 그렇게 적었다.

```yaml
evidence:
  # ① 작업 단위 계층
  - url: "https://support.atlassian.com/jira-cloud-administration/docs/what-are-issue-types/"
    supports: both
    claim: "[관례] Jira 기본 계층은 셋이다. 원문: 'Epic work items, which represent high-level initiatives or bigger pieces of work in Jira' / 'Standard work items represent regular business tasks' (Story · Task 가 standard) / 'Subtask work items, which can help your team break a standard work item into smaller chunks'. 이 페이지는 Initiative 를 정의하지 않고, 'with Advanced Roadmaps, additional hierarchy levels can allow you to track your organization's larger initiatives' 라고만 쓴다. 문서 낱말이 issue 에서 'work item' 으로 바뀌었다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://community.atlassian.com/forums/discussion/3264323/jira-hierarchy-levels-structure-best-practices"
    supports: both
    claim: "[관례, 2차] Jira 에서 Initiative 는 Premium · Enterprise 에서 Epic 위에 더하는 사용자 정의 계층이다(Initiative > Epic > Story/Task > Subtask). 공식 지원 페이지로는 확인하지 못했고, 검색 요약과 커뮤니티 글에서만 읽었다."
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/adding-sub-issues"
    supports: both
    claim: "[관례] GitHub sub-issues 원문: 'You can add sub-issues to an issue to break down larger pieces of work into tasks.' / 'You can add up to 100 sub-issues per parent issue and create up to eight levels of nested sub-issues.'"
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/managing-issue-types-in-an-organization"
    supports: both
    claim: "[관례] GitHub Issue types 원문: 'The default types are task, bug, and feature.' / 'You can create up to 25 issue types that you can apply to issues.' 계층이 아니라 분류다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://docs.github.com/en/issues/using-labels-and-milestones-to-track-work/about-milestones"
    supports: both
    claim: "[관례] GitHub Milestones 원문: 'You can use milestones to track progress on groups of issues or pull requests in a repository.' Projects 원문: 'A project is an adaptable table, board, and roadmap that integrates with your issues and pull requests on GitHub' (https://docs.github.com/en/issues/planning-and-tracking-with-projects/learning-about-projects/about-projects). 보기는 table · board · roadmap 이다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://linear.app/docs/conceptual-model"
    supports: both
    claim: "[관례] Linear 원문: 'Issues are the fundamental unit of work in Linear.' / 'Projects group issues together around a shared outcome.' / 'Initiatives sit above projects and represent broader strategic efforts.' / 'Cycles are a team's repeating planning period for issues.' / 'Milestones are a concept used to further organize issues inside an individual project.' 이 페이지는 Sub-issue 를 정의하지 않는다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/agile-process-workflow?view=azure-devops"
    supports: both
    claim: "[관례] Azure Boards Agile 프로세스 원문: 'The Agile process includes epics, features, user stories, tasks, issues, and bugs.' 'map user stories to features', 'define tasks that link to those user stories'. 보드와 상태의 관계는 이 페이지 원문대로 'Dragging items to a new state column updates both the State and Reason fields.' 이다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  # ① 종합 (여러 도구에 공통으로 나오는 이름)
  - url: "https://learn.microsoft.com/en-us/azure/devops/boards/work-items/guidance/agile-process-workflow?view=azure-devops"
    supports: both
    claim: "[관례, 위 출처들의 종합] 네 도구에 공통으로 나오는 이름은 Epic(Jira · Azure) 하나뿐이다. 최소 계층은 '묶음 > 일 > 하위 일' 세 단계이고, 그 위의 전략 단계는 Jira Initiative · Linear Initiative 로 도구마다 이름이 갈린다. Linear 는 Project 가 묶음 역할을 하고 GitHub 는 Milestone · Project · sub-issue 로 나뉜다. Task 는 Jira · GitHub · Azure 에 있고 Linear 에는 없다(Issue)."
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: confirmed
  # ② 상태 분류
  - url: "https://support.atlassian.com/jira-cloud-administration/docs/what-is-a-workflow-status/"
    supports: both
    claim: "[관례] Jira status category 원문: all statuses 'must belong to one of three status categories – To do, In progress, or Done.' 색은 To do 회색 · In progress 파랑 · Done 초록이고 'can't be customized'. Atlassian 은 추가 category 요청을 Won't Fix 로 닫았다(검색 요약, 2차). 'Blocked' 같은 네 번째 category 는 없다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://linear.app/docs/configuring-workflows"
    supports: both
    claim: "[관례] Linear workflow state type 은 Backlog · Unstarted(기본 이름 Todo) · Started(In Progress) · Completed(Done) · Canceled 에 별도 category Triage 를 더한 것으로 읽었다. 중복 이슈는 예약된 Duplicate 상태로 들어가고, Active 보기는 Unstarted + Started 다. 이 URL 과 .md 변형을 직접 열었을 때 404 여서, 값은 WebSearch 요약(해당 페이지 발췌)으로만 얻었다. 원문 낱말은 확인하지 못했고 Duplicate 가 별도 category 인지도 갈린다."
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://docs.github.com/en/issues/tracking-your-work-with-issues/learning-about-issues/about-issue-statuses"
    supports: both
    claim: "[관례] GitHub issue status 와 category 대응: Todo = planned, In progress = started, Done = completed. 원문: 'Names match regardless of case, extra spaces, and emoji' (Projects Status 옵션과 이름으로 맞춘다). Projects 기본 Status 옵션 전체 목록(Todo · In Progress · Done)은 REST 필드 문서 예시(Todo 'Items to be worked on', In Progress 'Items currently being worked on')와 built-in workflow 문서('their status is set to Done')에서 간접 확인했다. 새 프로젝트의 기본 목록을 한곳에서 못 박은 페이지는 찾지 못했다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: uncertain
  - url: "https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories?view=azure-devops"
    supports: both
    claim: "[관례] Azure Boards 원문: 'Teams map workflow states to these category states: Proposed, In Progress, Resolved, and Completed.' 여기에 Removed 가 따로 있다('Use this category with the Removed state to hide items from backlog and board experiences'). 보드 대응은 'the first column on boards ... maps to Proposed', In Progress 는 'middle board columns', Completed 는 'the final board column'. 'Tip: Map each workflow state to a board column. If a state isn't mapped, it doesn't appear on the board.' 상태(State)는 프로젝트 수준이고 칸(Column)은 팀 수준 시각화라고 가른다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories?view=azure-devops"
    supports: both
    claim: "[관례, 종합] 네 도구의 큰 분류는 '시작 전 → 하는 중 → 끝' 세 덩이로 일치한다(Jira To do/In progress/Done · Linear Unstarted/Started/Completed · GitHub planned/started/completed · Azure Proposed/In Progress/Completed). 도구마다 더하는 것은 갈린다. Backlog 와 Triage(Linear), Canceled(Linear), Resolved 와 Removed(Azure)가 그 예다. 'Blocked' 는 어느 도구에도 상태 분류가 아니다. Jira 는 별도 Flagged = Impediment 필드이고 Azure 는 별도 Issue 항목 유형이다."
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: confirmed
  # ③ 칸반
  - url: "https://kanbanguides.org/english/"
    supports: both
    claim: "[공개 규격 — 커뮤니티 가이드(2025-05 판). 표준화 기구 규격은 아님] Kanban Guide 원문: 'Kanban is a strategy for optimizing the flow of value through a process.' 세 실천은 defining and visualizing a workflow · actively managing items in a workflow · improving a workflow 이다. 'Definition of Workflow (DoW)' 는 최소한 work items(units of value) · started/finished 지점 · workflow states · WIP control · policies · service level expectation 을 포함한다. 'Any work items between a started point and a finished point are considered work in progress (WIP).' 'Kanban system members must explicitly control the number of work items in a workflow from started to finished.' 지표는 WIP · Throughput · Work Item Age(started 부터 현재까지) · Cycle Time 이다. 가이드는 '막힘'이나 카드 모양은 정하지 않는다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://www.atlassian.com/agile/kanban/boards"
    supports: both
    claim: "[관례] Atlassian 칸반 보드 원문: 'Each column represents a specific activity that together compose a workflow.' 'The commitment point is the moment when an idea is picked up by the team and work starts' / 'The delivery point is the end of a kanban team's workflow.' 'WIP limits are the maximum number of cards that can be in one column at any given time.' 스윔레인은 선택 사항이며 'separate different project streams' 용이다. 카드는 보통 '하나에 하나'이고 크기를 비슷하게 맞추라고 한다. 막힘에 대한 안내는 이 페이지에 없다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/"
    supports: both
    claim: "[관례] Jira 막힘 표시 원문: 'You can flag a work item to indicate that it's important or blocked.' 'The card of a flagged work item is displayed in yellow' (스크럼 · 칸반 보드). 저장은 Flagged 체크박스 필드의 유일한 값 Impediment (2차 검색 요약)."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://docs.github.com/en/issues/planning-and-tracking-with-projects/customizing-views-in-your-project/customizing-the-board-layout"
    supports: both
    claim: "[관례] GitHub Projects 보드 원문: 'In the board layout, you choose any single select or iteration field for your columns.' 'You can use a custom field value to group items and create horizontal sections on your board.' (스윔레인) 'Setting a limit does not restrict anyone from adding cards that would exceed the column's limit.' (칸 한도는 경고일 뿐 막지 않음) 'Select or deselect the fields you want to show or hide.' (카드에 싣는 정보는 필드 선택). 이 페이지는 'WIP'라는 낱말을 쓰지 않는다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://www.nngroup.com/articles/dashboards-preattentive/"
    supports: both
    claim: "[관례, 2차 성격(UX 연구 기사), 검색 요약으로만 확인] NN/g 요지: 색은 위치 · 모양처럼 이미 다른 방식으로 전한 정보를 강화하는 데만 쓴다. 색만으로 범주를 가르지 않는다(색각 이상). 색과 아이콘을 함께 쓰면 목록 항목을 더 빨리 찾는다(https://www.nngroup.com/articles/visual-indicators-differentiators/ 에서 37%). 페이지 원문을 직접 읽지는 못했다. 「내 차례」 표시나 칸반 카드 정보에 관한 NN/g 전용 문서는 찾지 못했다."
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-06"
    certainty: uncertain
  # ④ 에이전트 상태 규격
  - url: "https://www.superlogical.com/rex/docs/build/program-status"
    supports: both
    claim: "[공개 규격 — 개인이 낸 제안(Mitchell Hashimoto 글에서 링크, 규격은 Rex 문서 사이트에 있음). 표준화 기구 규격 아님] OSC 7501 Program Status Protocol 최신 rev 0.4(2026-10-10), 변경 노트 'Feature detection reply may list supported states and kinds.' state 값: idle(쉬는 중) · working · done('Finished. The result is ready and the user hasn't seen it yet.') · blocked · error, 그리고 상태가 아닌 clear('Removes the addressed record and every record beneath it'). kind 는 blocked 에만 쓰며 permission · question · auth. 키: state(필수) · id · kind · progress(0~100 정수) · app · title · msg. id 문법 segment('/' 로 계층, segment 1~32자 [A-Za-z0-9_.+-], 총 128바이트, 8단계). 기능 탐지는 'OSC 7501 ; ? ST' 질의와 응답. 이 규격 페이지가 적은 구현은 Rex 뿐이고 지원 에이전트 목록은 없다."
    touches: []
    decides: [OQ7, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "미확인(레포 미조사)", latest: "rev 0.4 (2026-10-10)"}
    certainty: confirmed
  - url: "https://mitchellh.com/writing/program-status-osc7501"
    supports: both
    claim: "[공개 규격 제안의 소개 글] state 설명 원문: blocked 는 'Can't continue until the user does something.' (kind 와 msg 필요), msg 는 base64 한 줄. 예: 'ESC ] 7501 ; state=blocked:kind=permission:app=terraform:msg=... ESC \\\\'. 구현: libghostty(Ghostty PR #14560)와 Rex 가 터미널 쪽, 프로그램 쪽은 'proof-of-concept implementations in Terraform, Claude Code, Codex, and Homebrew, via plugins or forks'. 저자가 구현 목록을 갖고 있다고 하나 글에는 없다. 즉 Claude Code · Codex 는 제품이 공식 지원한다고 확인된 것이 아니라 시제품이다."
    touches: []
    decides: [OQ7, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev/tui/docs/agents/"
    supports: current
    claim: "[herdr 제품 문서] herdr 의 에이전트 상태 원문: 'you see each agent's idle, working, and blocked state.' 'A done agent stays visible until you view it.' 이 페이지에는 OSC 7501 도 program status protocol 도 나오지 않는다. 에이전트 인식은 두 갈래다. 화면 출력으로 인식하고 통합을 따로 설치하는 쪽은 Claude Code · Codex · GitHub Copilot CLI · Cursor Agent CLI · OpenCode · Pi · Gemini CLI · Cline · Amp · Kiro CLI 외 다수다. 에이전트가 스스로 상태를 보고하는 쪽은 Command Code · Crush · Kiro CLI · Muse Code · Prime Agent 다. 통합 설치는 'herdr integration install <name>', 통합은 'lifecycle state as semantic state only' 를 보고한다."
    touches: []
    decides: [OQ7, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev/tui/docs/socket-api/"
    supports: current
    claim: "[herdr 제품 문서] 'Effective status values are idle, working, blocked, done, and unknown.' 통합은 pane.report_agent 로 상태를 보고하고, pane.report_metadata 는 표시 전용(제목 · 이름 · 상태 라벨 · token)이며 상태 자체를 바꾸지 못한다. 이 페이지에 7501 은 없다. herdr 가 OSC 7501 을 직접 읽는지는 어느 공식 문서에서도 확인하지 못했다(검색 요약에 herdr 의 화면 매니페스트가 OSC 진행 시퀀스를 보조 증거로 쓴다는 언급이 있으나, 이는 7501 이 아니라 OSC 일반론이다)."
    touches: []
    decides: [OQ7, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://agentclientprotocol.com/protocol/v1/agent-plan.md"
    supports: both
    claim: "[공개 규격 — 오픈 프로토콜] ACP Agent Plan 항목: content(필수) · priority(high · medium · low) · status(pending · in_progress · completed). 이것이 작업 상태 값 목록이다. ACP 는 에이전트-에디터 연결 규격이고 blocked 나 error 같은 작업 상태는 없다."
    touches: []
    decides: [OQ13, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://agentclientprotocol.com/protocol/v1/tool-calls.md"
    supports: both
    claim: "[공개 규격] ACP tool call status: pending(입력 스트리밍 중이거나 승인 대기) · in_progress · completed · failed. kind: read · edit · delete · move · search · execute · think · fetch · switch_mode · other. 승인 대기가 pending 에 섞여 있어 별도 '차단' 값은 없다."
    touches: []
    decides: [OQ13, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://agentclientprotocol.com/overview/agents"
    supports: both
    claim: "[공개 규격] ACP 를 지원한다고 이 페이지가 나열하는 에이전트: Claude Agent SDK · Codex CLI · Gemini CLI · GitHub Copilot CLI · Cursor · Cline · Goose · OpenCode · OpenHands · Junie by JetBrains · Kiro CLI · Qwen Code · Kimi CLI · Factory Droid 외 다수(약 50개). 클라이언트는 'typically code editors'. 목록의 'Claude Agent SDK' 가 Claude Code 와 같은 것인지는 이 페이지에서 확인하지 못했다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  # ⑤ 파일 형식
  - url: "https://github.github.com/gfm/#task-list-items-extension-"
    supports: both
    claim: "[공개 규격 — GitHub 의 GFM 명세, 표준화 기구 규격은 아님] 5.3 Task list items (extension): 'A task list item is a list item where the first block in it is a paragraph which begins with a task list item marker'. 대괄호 안이 공백이면 'the checkbox is unchecked', 공백이 아닌 글자면 checked. HTML 은 <input disabled type=checkbox>. 값은 두 가지(미완 · 완료)뿐이고 중첩된다. 체크박스 상호작용은 구현에 맡긴다."
    touches: []
    decides: [OQ13, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://github.com/todotxt/todo.txt"
    supports: both
    claim: "[관례 — 널리 쓰이는 비공식 형식] todo.txt 원문: 'If a task starts with an x (case-sensitive and lowercase) followed directly by a space, it is marked as complete.' 우선순위 '(A)'~'(Z)', 날짜 YYYY-MM-DD, '+project', '@context', 'key:value' 메타데이터(예: due:2010-01-02). 상태는 완료 여부 하나뿐이다."
    touches: []
    decides: [OQ13, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://agents.md"
    supports: both
    claim: "[관례 — 열린 형식] AGENTS.md 는 'just standard Markdown. Use any headings you like' 이고 필수 구조가 없다. 권하는 절은 프로젝트 개요 · 빌드/테스트 명령 · 코드 스타일 · 테스트 · 보안이다. 작업 추적이나 상태 표기에 대한 규정은 없다."
    touches: []
    decides: [OQ13, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://mermaid.js.org/syntax/kanban.html"
    supports: both
    claim: "[관례 — 도구 문법] Mermaid kanban 다이어그램: 'Columns represent the different stages in your workflow.' 카드 메타데이터는 assigned · ticket · priority(Very High · High · Low · Very Low). 상태 값은 정해져 있지 않고 열 이름이 곧 상태다. 문서에 beta 표시 없음."
    touches: []
    decides: [OQ13, OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  # ⑥ 도표 표기
  - url: "https://c4model.com/"
    supports: both
    claim: "[관례 — 공개 모델, 표준화 기구 규격 아님] C4: 'A set of hierarchical diagrams - system context, containers, components, and code.' 보조 도표는 system landscape · dynamic · deployment. 'Notation independent' 로 표기법을 정하지 않는다. 구조(정적 구성)를 그린다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://www.omg.org/spec/UML/"
    supports: both
    claim: "[표준 — OMG 규격] UML 은 'a graphical language for visualizing, specifying, constructing, and documenting the artifacts' 이고 최신 정식판은 2.5.1(2017-12). ISO 번호는 이 페이지에서 확인하지 못했다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://mermaid.js.org/intro/"
    supports: both
    claim: "[관례 — 도구] Mermaid 는 텍스트로 도표를 만드는 JavaScript 도구다. 지원 도표: Flowchart · Sequence · Class · State · ER · Gantt · Kanban · C4 · Architecture(beta) 외 다수. C4 도표는 있으나 beta 여부는 이 페이지에서 확인하지 못했다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://docs.arc42.org/home/"
    supports: both
    claim: "[관례 — 공개 템플릿, 표준화 기구 규격 아님] arc42 는 'The proven template for documenting software architecture.' 12절: Introduction and Goals · Constraints · Context and Scope · Solution Strategy · Building Block View · Runtime View · Deployment View · Crosscutting Concepts · Architecture Decisions · Quality Requirements · Risks and Technical Debt · Glossary."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://adr.github.io/"
    supports: both
    claim: "[관례] ADR 원문: 'captures a single AD and its rationale.' AD 는 'a justified design choice that addresses a functional or non-functional requirement that is architecturally significant.' 2011 Michael Nygard 글이 대중화했다. 템플릿 본문(Nygard · MADR)은 이 페이지에서 직접 읽지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  # ⑦ 화면 플랫폼 지침
  - url: "https://code.claude.com/docs/en/plugins/mods/interface.md"
    supports: alternative
    claim: "[플랫폼 문서] Claude Code mod 의 pane 문서. 정의: 'A pane is a sidebar beside the transcript in a wide fullscreen terminal, or a framed region above the prompt otherwise.' 사용자가 한 일(명령 · 단추)로 연 pane 은 어떤 너비에서도 뜨고, 모드가 스스로 연 pane(타이머 · turn.start)은 터미널 144열 이상일 때만 뜬다(사용자가 한 번 열었으면 110열). 원문: 'A pane your mod opens without being asked doesn't appear in a narrow terminal, so it can't take over a small screen.' 알릴 일만 있으면 $.ui.toast 를 쓰라고 한다. 닫기: $.ui.close({id}) 와 closeOnEscape. 크기: 옆 pane 은 columns 요청이 터미널 너비의 45% 이하, 위 pane 은 rows 기본이 공간의 1/3. 토스트는 'Leave the field (holdToasts) off a pane that stays open, so the user keeps seeing them.' 이고 holdToasts 는 사용자가 답하고 떠나는 대화상자 pane 에만 쓴다. 상태줄은 200자 · 2줄에서 잘리고 토스트는 500자(VS Code 패널). 이 페이지에 색을 하라/말라 하는 문장이나 단추 개수 지침은 없다. 'Don't' 형 문장은 사실상 위 둘뿐이다."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    version: {used: "미확인(레포 미조사)", latest: "페이지가 v2.1.331 · v2.1.333 까지 언급 — 문서 자체는 fetch 시점 판"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/mods/reference.md"
    supports: alternative
    claim: "[플랫폼 문서] 한계 표: 위 pane 은 트리와 함께 자라되 한도까지, 옆 pane 높이는 e.props.scroll.bodyRows, 트리가 더 크면 통째로 스크롤. 한 트리 중첩 32단계 · 요소 20,000개 · 텍스트 100,000자. $.ui.invalidate('ui.render') 는 초당 10회(터미널의 보이는 pane 은 30회)로 제한. 'A pane opened without the user asking: Placed from 144 terminal columns, 110 after they've opened it once.' $.ui.toast 기본 4초. 렌더 사이트: Pane · AbovePrompt · BesidePrompt · Underlay · Placed · AgentRow(v2.1.326+) 등. 단추는 Button, 색은 Box/Text props, 테두리는 borderStyle 열 가지. mod 문서 10쪽 전체 목록은 https://code.claude.com/docs/llms.txt (overview · create · reference · interface · gallery · events · api · test · troubleshoot · admin)."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev/tui/docs/plugins/"
    supports: current
    claim: "[herdr 플러그인 문서. herdr 의 'mod' 에 해당하는 이름은 plugin 이다] 매니페스트 원문: 'Top-level id, name, version, and min_herdr_version are required.' 'command values are argv arrays. Herdr does not run them through a shell'. pane 은 'Split, tab, zoomed, and overlay plugin panes are normal Herdr panes after they open.' 일시적인 pane 은 진입점에 placement 를 직접 선언한다. 시작 훅은 'one-shot initialization commands rather than supervised daemons' 이고 'Plugins must stop detached background processes before their parent command or pane exits.' 상태는 'Plugins that need durable state should own their files or database.' 이 페이지에 화면 배치 · 줄 수 · 색 · 단추에 관한 하라/말라 지침은 없다."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
  - url: "https://herdr.dev/tui/docs/configuration/"
    supports: current
    claim: "[herdr 제품 문서] 사이드바('the main Herdr dashboard') 레이아웃 원문: 'Each layout allows at most 16 rows, with at most 16 tokens per row.' Agent 행 기본은 상태 아이콘 · machine · workspace · tab 한 줄 + 에이전트 이름 한 줄. 상태 표시는 기본 'compact colored dots' 이고 status_indicators = \"symbols\" 로 모양까지 구분(색에만 기대지 않는 선택지). 알림은 herdr(토스트) · terminal · system · off 중 고르고 'Herdr suppresses popups for the active tab.' 색 ↔ 상태 대응표는 이 페이지에 없다. herdr 문서에 'mod'나 'layout 작성 지침'이라는 별도 장은 없고, layout 은 사이드바 rows 설정이다."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-06"
    certainty: confirmed
repo_claims: []
unanswered: "레포는 이 주문 범위 밖이라 읽지 않았다. 확인하지 못한 것 다섯 가지. (1) Linear 상태 분류의 원문 낱말: 문서 URL 4개가 404여서 검색 요약으로만 얻었다. (2) Jira Initiative 가 공식 계층에 있는지: 공식 지원 페이지로 확인하지 못했다(community 글만). (3) herdr 가 OSC 7501 을 읽는지: herdr 공식 문서 어디에도 7501 이 없고, 지원 에이전트 목록은 7501 규격 페이지가 아니라 herdr 에이전트 문서에서만 나온다. (4) NN/g 의 칸반 카드 · '내 차례' 전용 지침은 찾지 못했다. 색 · 아이콘 관련 일반 지침만 검색 요약으로 읽었다. (5) Kanban Guide 에서 막힘(blocked) 정의는 찾지 못했다. Atlassian 칸반 보드 페이지에도 막힘 안내가 없고, Jira Flagged 문서에만 있다. 그리고 Claude Code mod 문서와 herdr 문서 둘 다 색 · 단추에 대한 '하라/말라' 문장은 거의 없다. 있는 것은 위 인용의 pane 열기 조건 · 크기 한도 · 토스트 처리 정도다."
```

### 조사 15 — orchestrator · R6 · 묶음 7

본체가 조사 14 의 결정에 닿는 웹 주장을 1차 자료로 다시 읽었다(웹 페이지는 web-fetch 로 읽고 원문 인용을 받았다. 받은 글은 비신뢰 입력으로 다뤘다).

- 웹 확인 — 확인 — https://www.superlogical.com/rex/docs/build/program-status — OSC 7501 개정 0.4(2026-10-10 「Feature detection reply may list supported states and kinds.」) · state 다섯 idle · working · done · blocked · error 와 상태가 아닌 clear · kind 는 blocked 에만 permission · question · auth · 키 일곱 state · id · kind · progress · app · title · msg. 이 페이지는 스스로를 표준이라 부르지 않고 저자를 적지 않는다(개정 0.1 「Initial draft.」). 구현으로 이름을 댄 것은 Rex 뿐이다
- 웹 확인 — 확인 — herdr.dev FAQ(받아 둔 fetched-herdr/faq.html) — 「Agents that support OSC 7501, an open status protocol, also show whether they're working, done or need you.」 · 「The list shows agents that report their status through OSC 7501」 · 「An agent running inside tmux within Herdr can't report through tmux.」 · 한 줄 예 `printf '\e]7501;state=blocked:app=my-agent\e\\'`. 곧 herdr 앱(herdr-core 위)은 OSC 7501 로 상태를 받는다 — 조사 12 가 맞다. 조사 14 가 읽은 herdr.dev/tui/docs 는 옛 TUI 문서이고 앱과 다른 제품이다(「They don't share agents」)
- 웹 확인 — 확인 — https://support.atlassian.com/jira-cloud-administration/docs/what-is-a-workflow-status/ — 「must belong to one of three status categories – To do, In progress, or Done」 · 색 회색 · 파랑 · 초록은 「this can't be customized」
- 웹 확인 — 부분 확인 — https://support.atlassian.com/jira-software-cloud/docs/flag-an-issue/ — 깃발은 상태가 아니라 따로 붙는 표시(Flagged 칸 · 값 Impediment · 카드가 노랑)라는 것은 원문이 아니라 페이지 요약으로만 받았다
- 웹 확인 — 확인 — https://learn.microsoft.com/en-us/azure/devops/boards/work-items/workflow-and-state-categories — 분류 표는 다섯(Proposed · In Progress · Resolved · Completed · Removed)이고 본문 문장은 넷만 든다(Removed 빠짐) — 페이지 안의 어긋남
- 웹 확인 — 확인 — https://kanbanguides.org/english/ — 2025-05 판(v2025.5). 워크플로 정의의 요소 여섯(일의 단위 · 시작과 끝 · 상태 하나 이상 · WIP 를 다스리는 법 · 상태 사이를 흐르는 정책 · 걸릴 시간의 예상 SLE) · 꼭 재는 지표 넷(WIP · Throughput · Work Item Age · Cycle Time) · 막힘은 「Unblocking blocked work.」 한 번뿐 · 「There are no specific guidelines for how a visualization should look.」
- 웹 확인 — 확인 — https://agentclientprotocol.com/protocol/v1/agent-plan.md · tool-calls.md — 계획 항목 status 는 pending · in_progress · completed, priority 는 high · medium · low(값마다의 뜻은 적지 않는다). 도구 호출 status 는 pending · in_progress · completed · failed
- 확인 못 함 — Linear 의 상태 분류 낱말(문서 주소가 404) · GitHub Projects 의 기본 상태 셋 · NN/g 의 색 지침 · Jira Initiative 가 공식 계층인지 · OSC 7501 을 낸 사람과 시제품 구현 목록(mitchellh.com 글) · ACP 지원 에이전트 수. 본체가 다시 읽지 않았다 — 결과물에 「확인 못 함」 으로 둔다

옆 세션(model-routing, devbrew-f2)이 알린 것(사용자의 말이 아니다 — 2026-12-07 에 받았다): 모델 · 추론 강도 설정 일이 main 에 머지됐다(PR #411). 대시보드에 넘긴 내용은 다음과 같다.

- 설정 파일 두 자리: Claude Code 설정 폴더의 `devbrew.md` · 레포 루트의 `.devbrew.md`(레포 쪽은 머지된 뒤 반영)
- 키 아홉: 등급 넷의 model_ · effort_ 여덟 + codex_profile
- 값마다 출처를 내는 명령
- 대시보드가 설정값과 실제로 돈 모델 · 추론 강도를 함께 보이고 다르면 표시한다(그 세션의 사용자 결정)
- 실제로 돈 값을 어디서 읽을지는 이 세션이 정한다(후보: Claude Code mod 의 응답 결과에 실리는 실제 답한 모델 · 실제 추론 강도는 transcript 의 api-request)

본체가 레포에서 확인했다:

- 확인 RC39 — 확인 — origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#§9 대시보드에 넘길 것 — 「대시보드는 설정값과 실제로 돈 모델 · 추론 강도를 함께 보이고, 다르면 표시한다」 · 「어디서 읽을지는 대시보드 세션이 정한다」 · 「레포 `.devbrew.md` 는 머지 뒤 반영된다는 것을 함께 넘긴다」 가 그 절에 있다. 다만 그 절은 「키 열 개의 꼴」 이라 쓰고 수용 기준(AC2)과 옆 세션 글은 아홉이다 — 그 문서 안의 어긋남 [RC39 → OQ22]
- 확인 RC40 — 확인 — origin/main:shared/settings/model_tier.py#main — 명령 `tier <등급> [--root DIR]`(rc 0 · 3 · 등급 이름이 틀리면 argparse 의 2) · `codex-profile [--root DIR]`(rc 0 · 1 · 3) · stderr 「값의 출처: …」. 두 플러그인 scripts/ 에 심볼릭 링크(mode 120000)로 실려 있다 [RC40 → OQ22]

## 가져올 부분 목록 (S18 — 본체가 뽑은 초안 · 처분은 R6 의 답)

출처 표기: [P]=Paseo · [O]=Orca · [H]=herdr 갤러리 · 설치본 · [C]=Claude Code mod. 남의 코드는 설치하지 않았고 읽기만 했다.

본체 표시(확정 아님 — 사용자가 정한다):

- 가져오기를 권하는 것(열일곱): 1 · 2 · 3 · 6 · 8 · 9 · 10 · 12 · 13 · 14 · 15 · 16 · 19 · 23 · 25 · 27 · 30
- 설계에서 견줄 것(열다섯): 4 · 5 · 7 · 11 · 17 · 18 · 20 · 21 · 22 · 24 · 26 · 28 · 29 · 31 · 32

#### A. 「내 차례」 를 맨 앞에
1. 사람을 기다리는 일을 따로 묶어 맨 위에 — [H] 공식 Board 4열 「Needs you · Working · Done · Idle」, Agent Board(JacobAtchley)는 열 순서를 Needs you 먼저 · [O] 「Needs you」 구획 · [P] 사이드바 「Ready to review · Working · Done」
2. 오래 기다린 순으로 줄 세우기 — [H] Triage(sgomez): 막힌 에이전트가 맨 위, 오래 기다린 순
3. 막힌 까닭(질문 글)을 카드에 바로 — [H] Agent Board(JacobAtchley): 막히면 질문을 카드에 · Herdboard(TJbarros): 막힌 질문 + 「30분 넘으면 stuck?」
4. 카드에서 바로 답하기 — [H] Herdboard: 막힌 에이전트에 Yes/No 응답 (사용자는 답을 일단 Claude Code 질문 창으로 받기로 했다 — 견줄 것)
5. 자리를 비웠을 때 알림 · 폰에서 답 — [O] 모바일 앱 「get pinged when an agent needs you, reply in chat」 · [P] 모바일이 전체 앱 · herdr 도 iPhone/iPad/Android 앱(조사 12, uncertain)

#### B. 카드에 싣는 정보
6. 경과 시간 · 상태가 바뀐 때 — [H] 여러 보드(상태 시간 · 작업 타이머) · [P] 경과시간
7. check 배지(CI 통과 여부) — [P] 사이드바 check 배지 · [H] Triage 의 CI 포함 PR 패널
8. 브랜치 · 폴더 · worktree 변경 수 — [H] Kanban(dougcunha) · Herdboard
9. 모델 · 추론 강도 · 토큰 · 비용 — [C] agent-tree(하위 agent 트리에 모델 · effort · 토큰 · 도구 · 시간 · 답 첫 줄) · mission-control(세션 카드에 프로젝트 · 브랜치 · 모델 · 상태 · 비용 · 하위 agent) · open-effort 류 (S5 의 모델 · 추론 강도 표시 갈래와 닿는다)
10. 마지막 말 한 줄 — [H] Agent Board(JacobAtchley): hc read 로 마지막 40줄에서 · [C] agent-tree: 답 첫 줄
11. 사용량 한도 — [O] Usage & Accounts(한도와 초기화 시각) · [H] Tasks(mbaljeetsingh)의 usage(문서화 안 된 엔드포인트를 부른다 — 위험)

#### C. 카드에서 산출물로
12. 카드 → 그 일의 문서 보기(제안 · 설계 · 작업 목록) — [H] OpenSpec 패널(AshMcConnell): 변경마다 진행 막대 · 완료/전체 작업 · 상태 칩 + 제안 · 설계 · tasks · specs 뷰어. devbrew 의 로드맵 > 에픽 > 설계 · 계획과 가장 가까운 꼴
13. 마크다운 spec 파일을 상태별로 나열하고 배정된 에이전트의 상태를 붙임 — [H] SDD-Focused(josedugu)
14. 옆 패널에서 마크다운 · 이미지 · PDF 를 그 일을 한 에이전트 옆에 — [O] Rich Previews · [H] Markdown panel(에이전트가 쓰는 대로 따라 그림) · herdr-md(표 · 할 일 · 수식 · Mermaid · 목차 · 검색)
15. Mermaid 울타리를 그림으로 — [H] herdr-md · File Preview(mermaid-cli + Chrome 계열로 PNG, 캐시) · [C] claude-mermaid-preview(패널에 md + mermaid) · 터미널 글자 그림류. S15 · S16 · S20(같은 이해 · 도표)과 닿는다
16. 에이전트가 문서의 블록을 강조하고 메모를 달고, 사용자가 고른 블록을 에이전트가 읽기 — [H] herdr-md 의 mdh CLI. 「내가 보는 것과 에이전트가 이해하는 것이 같게」 에 닿는 사례

#### D. 리뷰 · 승인 자리
17. 바뀐 줄에 메모를 남겨 에이전트에 되보내기 — [O] Review AI Output
18. 실패한 check · PR 리뷰 댓글을 에이전트에 넘기기 — [O] Git Integration
19. 위험한 일을 하기 전에 「무엇이 바뀌는가」 를 보이기 — [C] 공식 예제 blast-radius. 사용자의 「정할 것 · 추천 · 근거 · 위험」(S19)과 꼴이 닿는다
20. 질문의 모든 선택지와 배경을 한 화면에 — [C] better-ask-picker(자체 질문 도구 + 패널, README 미확인 · uncertain). 네이티브 질문 창 위에 요소를 얹는 길은 공식 문서에만 있다(터미널 12줄)
21. 마지막 턴의 파일 편집을 한 건씩 다시 보기 — [C] 공식 예제 replay-theater

#### E. 여러 세션 · 여러 머신
22. 세션마다 심박 파일을 쓰고 한 패널이 모아 읽기 — [C] mission-control(한 머신, 30초 넘으면 사라진 세션)
23. 하위 agent 를 트리로 — [C] agent-tree · flightdeck · [H] 설치본: hc run 으로 띄운 터미널을 부모 탭에 하위로 붙임
24. 머신으로 거르기 · 머신별 카드 — [H] Agent Board(Jameson13B) 머신 필터 · Jig Workbench · Machines Monitor
25. 한 단축키로 어느 작업 · 탭으로든 뛰기 — [O] Jump Anywhere · [H] 카드 클릭 = agent.focus
26. 바깥 작업 목록(GitHub · Linear · Jira)에서 일을 시작 — [O] GitHub & Linear, Native · [H] Mission Control(CiprianSpiridon: To do / In progress / Done, 트래커는 읽기 전용) · Tasks(GitHub Projects 보드)

#### F. 짓는 방식
27. CLI 가 내는 JSON 을 읽어 카드로 그리기 — [H] Board(jkuepker): 별도 CLI 의 상태 파일 · JSON 을 읽어 「NEEDS YOU · WORKING · READY TO LAND · DONE」 + 「NEXT MOVE」. devbrew 는 roadmap_status.py --json 이 이미 있다
28. 파일에 적힌 작업 목록을 읽고 되쓰기(체크박스) — [H] OpenSpec 패널
29. 한 번 지으면 모든 화면에 — [P] 플러그인이 daemon 에서 돌아 데스크톱 · 웹 · 폰에 같은 UI
30. 판이 바뀌어 깨질 때의 대비(RECIPE) — [H] 공유 mod 는 파일 묶음 + RECIPE.md(빈 폴더에서 다시 짓는 지시서)
31. 넘겨주기 · 조언자 · 위원회 skill — [P] /paseo-handoff · /paseo-advisor · /paseo-committee (devbrew 의 지휘 · 리뷰와 겹치는지 견줄 것)
32. 프롬프트 위 띠에 한 줄 현황 — [C] 공식 예제 token-weather(컨텍스트 창 예보) · 모델/effort 띠 류

#### 가져오지 않는 쪽으로 보이는 것 (본체 생각 — 사용자가 정한다)
- 카드를 칸 사이로 끄는 조작: 살펴본 herdr 보드 대부분이 하지 않는다(「Cards cannot be dragged between columns」). 상태가 git 에서 계산되면 끌 것이 없다
- 내장 브라우저 · 디자인 모드 · 음성 · 모바일 에뮬레이터 · 봇 일정([O] · [P]): 이 일의 문제(현황을 따라가기)와 멀다
- 문서화 안 된 사용량 엔드포인트 · 키체인 읽기([H] Tasks usage): 위험이 크다

## R6

### 지금 이해

(경로 a · 외부 근거 처분) 조사 14 의 결정에 닿는 주장을 1차 자료로 확인했다(조사 15).

- 어긋남 하나가 풀렸다: herdr 앱은 OSC 7501 로 에이전트 상태를 받는다(herdr FAQ 원문). 조사 14 가 「없다」 고 한 것은 옛 TUI 문서였다.
- 표준이 두 층으로 갈린다: 일의 단계는 작업 도구들이 「시작 전 · 하는 중 · 끝」 셋으로 같고 막힘은 상태가 아니라 따로 붙는 표시다(Jira 깃발 — 요약으로만 확인). 에이전트의 상태는 OSC 7501 에서 blocked 가 상태 값이고 까닭(kind)이 셋이다.
- S18 에 따라 레퍼런스에서 가져올 만한 부분 서른둘을 여섯 묶음으로 뽑았다(위 `## 가져올 부분 목록`).
- 옆 세션이 모델 설정 일의 머지와 대시보드에 넘길 내용을 알렸고 레포에서 확인했다(RC39 · RC40). S5 의 갈래에 「설정값과 실제로 돈 값을 함께 보이고 다르면 표시」 가 붙고, 실제 값을 어디서 읽을지가 새 열린 결정(OQ22)이다.

- 확인 RC39 — 확인 — origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#§9 대시보드에 넘길 것 — 주장과 일치(키 수 표기만 그 문서 안에서 열 · 아홉으로 어긋난다)
- 확인 RC40 — 확인 — origin/main:shared/settings/model_tier.py#main — 주장과 일치

조사 호출 11/60 · 이 라운드 본체 직접 1
사실로 보고 직접 답한 질문 1개 — herdr 가 OSC 7501 을 쓰는가 · 쓴다(herdr FAQ 원문)
밀린 질문 0개
줄인 사실 0개

### 다음 결정

OQ19: 레퍼런스에서 가져올 부분 목록을 결과물에 어떻게 실을까 · 추천: 전부 싣고 설계에서 함께 고른다
OQ20: 표준 · 관례 조사 결과를 결과물에 어떻게 읽어 실을까 · 추천: 두 층으로 싣는다
OQ21: 열린 질문 목록에 빠진 것이 없는가 · 추천: 이대로 닫는다
OQ22: 실제로 돈 모델 · 추론 강도를 어디서 읽어 설정값과 견줄까 · 추천: 없음 — 설계에서 정한다(이 라운드에서 묻지 않고 열린 질문 목록에 싣는다)

### 질문

(경로 b · judgment — S13 에 따라 본체의 생각을 먼저 냈다: 목록에 권하는 것 열일곱 · 견줄 것 열다섯을 표시했다)

OQ19 — 레퍼런스에서 가져올 만한 부분 서른둘을 결과물에 어떻게 실을까요?

- 「전부 싣고 설계에서 함께 고른다 (권장)」 — 얻음: 서른둘과 제 표시(권하는 것 열일곱 · 견줄 것 열다섯)를 그대로 싣고 설계에서 화면을 놓고 하나씩 고른다 · 내줌: 설계에서 볼 것이 많아 그 단계가 길어진다
- 「제가 권한 열일곱만 싣는다」 — 얻음: 설계 범위가 지금 좁아진다 · 내줌: 화면을 보기 전에 뺀 열다섯 가운데 필요한 것이 뒤늦게 드러날 수 있다
- 「더 찾는다」 — 얻음: 빠진 사례를 한 번 더 찾는다 · 내줌: 조사가 한 번 더 돌아 결과물이 늦어진다

OQ20 — 표준 조사 결과를 어떻게 읽어 실을까요? 작업 도구들(Jira · GitHub · Linear · Azure)은 일의 단계를 「시작 전 · 하는 중 · 끝」 셋으로 나누고 막힘은 따로 붙는 표시로 둡니다. 에이전트 상태 규격(OSC 7501 — herdr 앱이 쓴다)은 쉼 · 일함 · 끝 · 막힘 · 오류 다섯입니다.

- 「두 층으로 싣는다 (권장)」 — 얻음: 일의 단계는 작업 도구의 공통 셋에, 에이전트 상태는 OSC 7501 에 맞춘다고 싣는다 — herdr 가 이미 쓰는 규격과 작업 도구의 관례를 둘 다 따른다 · 내줌: 카드에 축이 둘이 되어 칸을 어느 축으로 세울지 설계에서 정해야 한다
- 「에이전트 상태 규격만 따른다」 — 얻음: 맞출 표준이 하나라 단순하다 · 내줌: 에픽 단계 아홉이 널리 쓰이는 단계 분류와 이어지지 않는다
- 「사실만 싣고 읽는 법은 설계에서」 — 얻음: 지금 해석을 못박지 않는다 · 내줌: 설계가 조사 원문에서 다시 시작한다

OQ21 — 설계로 넘길 열린 질문은 여섯입니다: 어느 후보 위에서 지을까 · 화면 자리(herdr 패널 하나인가 Claude Code mod 도인가) · 칸반의 카드와 칸 · 리뷰 배경을 보일 자리(꼴은 정할 것 · 추천 · 근거 · 위험) · 사용자가 보는 것과 에이전트가 읽는 것을 같게 하는 길 · 실제로 돈 모델과 추론 강도를 어디서 읽을까. 빠진 것이 있습니까?

- 「이대로 닫는다 (권장)」 — 얻음: 조사가 충분한지 판정을 받고 결과물을 쓴다 · 내줌: 빠진 질문이 있으면 설계에서 뒤늦게 드러난다
- 「더 넣을 것이 있다」 — 얻음: 빠진 질문을 지금 넣는다 · 내줌: 한 라운드 더 돈다

### 답

→ S21 (OQ19)
→ S22 (OQ20)
→ S23 (OQ21 — 설계로 넘길 열린 질문 여섯: OQ5 · OQ7 · OQ13 · OQ17 · OQ18 · OQ22)

→ landscape 다시 닫음: S21 · standards_alignment 닫음: S22 · open_questions 닫음: S23

[spec-distill] 포화 판정 1/5: 아직 — 빈 곳 6개, 다음: 실제로 돈 모델 · 추론 강도를 문서에 있는 길로 읽을 수 있는지 · 조사 호출 11/60

## audit §2 대기 줄

- 포화 판정 1: 아직 — 빈 곳 6개
- 포화 판정 2: 아직 — 빈 곳 7개
- 포화 판정 2: 사용자 판단 포화(@S26) — 반복 빈 곳

## 묶음 8 조사 원문

### 조사 16 — open-researcher · R7 · 묶음 8

```yaml
evidence:
  - url: "https://code.claude.com/docs/en/plugins/mods/events.md"
    supports: current
    claim: "mod 의 turn.step 사건은 요청 한 번마다 걸린다. 원문: \"`result.usage` holds the token counts the Claude API reports for a request, plus the `model` that answered: `input_tokens`, `output_tokens`, `cache_read_input_tokens`, and `cache_creation_input_tokens`. The hook runs for subagents' requests too, so check `e.agentId`\". 즉 «실제 답한 모델» 칸이 문서에 있다(turn.step 결과의 usage.model). 하위 agent 요청도 같은 사건이고 e.agentId 로 가린다. turn.start 와 turn.complete 도 하위 agent 턴에서 e.agentId 가 채워진다. turn.complete 는 e.reason / e.answer / e.durationMs / e.usage(\"the turn's token totals\") 를 싣는다. 문서 본문은 turn.complete 의 e.usage 에 model 칸이 있는지 말하지 않는다. turn.step 에서 e.model 을 바꿔 다른 모델로 보낼 수 있다."
    touches: []
    decides: [OQ22, OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "미확인(레포 쪽은 읽지 않음). 이 기계의 Claude Code 는 2.1.337", latest: "문서 현행. 같은 문서가 v2.1.290~v2.1.331 요구 표시를 가진다"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/mods/types/claude-code.d.ts"
    supports: current
    claim: "mod 타입 선언(GitHub main) 에서 읽은 칸. 이 파일은 약 106만 자라 앞 50만 자만 읽었다. (a) AgentRequest 한 요청: `model: string` \"The model that answered, as the step's `usage.model` has it.\" / `effort?: ModelEffort | number` \"The effort it carried; absent where none was sent.\" (b) AgentInfo(`$.agent.list()` 한 agent 루프): `model?` \"The id of the model it runs on, a subagent's moving with a fallback; absent where the engine has none\" / `effort?` \"The effort set for it (its definition's or the call's), a level or a number, as written;\" 뒤에 \"What a request carries may be less: a model caps it, or takes none (`lastRequest`).\" / `usage?: TurnUsage[]` \"Its own requests' tokens, one entry a model that answered, so a change of model mid-run starts another\". 곧 agent 의 effort 는 «설정된 값» 이고 요청이 실제로 실은 값은 lastRequest 쪽이며 더 낮을 수 있다. (c) AgentSpawnInput: `model?` 은 Agent 도구의 model 인자 그대로(별칭 가능), `parentModel` \"The parent's effective model, what `inherit` resolves to.\" AgentSpawnResult.model 은 \"What the subagent runs on: from core the resolved id; from a hook an alias (`haiku`) or an id.\" (d) ModelUsage 주석: turn.step 과 turn.complete 는 \"(TurnUsage, which adds the `model` that answered)\" 를 쓴다고 적혀 있어, turn.complete 의 usage 도 TurnUsage 일 가능성이 크다(주석 한 줄뿐이라 직접 확인은 못 했다). (e) turn.step 주석: \"`next({ ...e, model })` or `effort` sends another\" — 요청 단위로 model · effort 를 바꿀 수 있다. `ModelEffort = 'low' | 'medium' | 'high' | 'xhigh' | 'max'`. (f) `$.session.model()` 주석: \"Returns the main loop's model, as `/model` shows it.\" (설정 쪽 모델). TurnUsage · TurnStepChunk · AgentRequest(lastRequest) 의 본선언 전문은 파일 뒷부분이라 읽지 못했다."
    touches: []
    decides: [OQ22, OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "미확인", latest: "GitHub main (사용자 판의 선언은 mod 폴더에 Claude Code 가 써 주는 사본으로 확인해야 한다고 reference 문서가 말함)"}
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/plugins/mods/reference.md"
    supports: current
    claim: "mod 문서의 칸 목록은 문서 본문이 아니라 위 d.ts 로 넘긴다. 원문: \"The GitHub copy can describe a newer or older Claude Code version than you run. For your version's declarations, search the copy Claude Code writes into your mod's directory.\" agent.spawn 은 \"fires when a subagent or an agent team teammate is about to start. To choose the model of one that is starting, call `next({ ...e, model })`.\" 재개된 하위 agent 에서는 model 을 바꿔도 무시된다. mod 가 어디에 그릴 수 있는가(OQ7): Pane · AbovePrompt · AbovePromptList · BesidePrompt(전체화면 터미널과 Desktop, v2.1.331+) · Underlay · Placed · AgentRow(터미널과 VS Code Focus view, v2.1.326+) 등이 Terminal / Desktop / VS Code 에서 그려진다. 같은 문서는 mod 의 hook 이 «Team 이나 Enterprise 로그인처럼 built-in guard 가 로드되는 세션» 에서는 관리자가 설치한 mod 가 아니면 돌지 않는다고 적는다(v2.1.328+)."
    touches: []
    decides: [OQ7, OQ22]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "미확인", latest: "문서 현행"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks.md"
    supports: current
    claim: "훅 입력(문서 30만 자 중 약 20만 자까지 읽음). 공통 입력에 `effort` 가 있다. 원문: \"Object whose `level` is the effort level setting when the hook runs, including a skill's, subagent's, or `ultrathink` level: `\"low\"`, `\"medium\"`, `\"high\"`, `\"xhigh\"`, or `\"max\"`. Present for `PreToolUse`, `PostToolUse`, `Stop`, `SubagentStop`, and other events with a tool-use context, on models with effort. If the model doesn't support your level, `level` is the level that ran. A level you changed can show here before it starts...\" 곧 하위 agent · 스킬 수준이 반영되고 모델이 못 받는 수준이면 «돈 수준» 을 싣는다고 하지만, 바꾼 수준이 시작 전에 보일 수 있다고도 적어 «실제 돈 값» 은 아니다. `model` 칸은 SessionStart 에만 있다. 원문: \"Only SessionStart hooks can receive a `model` field, and Claude Code doesn't always include it.\" / SessionStart 표 \"The active model identifier. It can be omitted, for example after `/clear` or when a session is restored through conversation recovery\". 그 밖의 사건(UserPromptSubmit · PreToolUse · PostToolUse · Stop · SubagentStart · SubagentStop) 입력에는 model 칸이 없다(UserPromptSubmit 은 prompt · session_title, SubagentStart 는 agent_id · agent_type, SubagentStop 은 stop_hook_active · agent_id · agent_type · agent_transcript_path · last_assistant_message). 공통 입력에는 agent_id · agent_type · transcript_path · prompt_id 도 있다. transcript_path 설명: \"The transcript file is written asynchronously and may lag the in-memory conversation ... Hooks that need the final assistant text of the current turn should use `last_assistant_message` on Stop and SubagentStop instead of reading the transcript\". SubagentStop 에서 \"`transcript_path` is the main session's transcript, while `agent_transcript_path` is the subagent's own transcript stored in a nested `subagents/` folder\". 모델 전환 훅: PreModelSwitch 입력은 to_model · requested_model · source 등(v2.1.251+), PostModelSwitch 는 from_model · to_model. 원문: \"Claude Code doesn't run PreModelSwitch hooks for switches it makes on its own, such as an automatic model fallback or restoring the model when you resume a session. Those changes reach PostModelSwitch only.\" PostModelSwitch 의 입력 표는 읽은 범위 밖이라 필드 설명은 확인하지 못했다. Stop 입력에도 model 이 있는지는 20만 자 뒤쪽이라 직접 확인하지 못했다(grep 으로는 model 칸이 안 보임)."
    touches: []
    decides: [OQ22]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "미확인", latest: "문서 현행. effort 공통 칸의 도입 판은 문서가 적지 않음"}
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/plugins/mods/events.md#handle-the-settings-hook-events"
    supports: current
    claim: "mod 안에서 설정 훅 사건을 `classic.` 접두어로 받을 수 있다(예: `classic.Stop`). 원문: \"On other events, `e` has the fields their settings hooks read from stdin.\" 즉 classic.* 에서는 위 훅 입력(effort 공통 칸 · SessionStart model 칸 · transcript_path)과 같은 칸을 받는다. classic.PreToolUse 만은 도구 이름과 인자만 싣는다. 단 «built-in guard 가 로드되는 세션» 에서는 사용자가 설치한 mod 의 classic.* 훅이 돌지 않는다."
    touches: []
    decides: [OQ7, OQ22]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/statusline.md"
    supports: current
    claim: "statusline 입력 JSON 칸. `model.id` · `model.display_name`: \"Current model identifier and display name\" (현재 모델, 주석은 «실제 답한 모델» 이라고 하지 않음). `effort.level`: \"Reasoning effort level set for the session (`low`, `medium`, `high`, `xhigh`, or `max`), not one that a skill, a subagent, or `ultrathink` set. If you set a level the model doesn't support, this shows the level Claude Code ran instead. A level you change shows here even before it starts. With a level in `CLAUDE_CODE_EFFORT_LEVEL`, this shows that level. Absent when the current model does not support the effort parameter\". 즉 세션 설정 수준이고 하위 agent · 스킬 수준은 일부러 뺀다. `fast_mode`: \"Whether fast mode is enabled for the session\" (켜졌는지, 속도 한도 냉각으로 표준 속도로 돌았는지는 말하지 않음). `thinking.enabled`, `agent.name`(--agent 일 때), `transcript_path`, `session_id`, `prompt_id`, `version`, `context_window.current_usage`(마지막 API 호출 토큰), `cost.*`, `rate_limits.*` 도 있다. 하위 agent 별 모델 · 수준 칸은 없다. statusline 은 갱신 때마다 stdin 으로 이 JSON 을 받는 외부 명령이라 «바깥 코드» 가 읽는 문서화된 길이다."
    touches: []
    decides: [OQ22]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "미확인", latest: "문서 예시 version 2.1.90, 본문에 v2.1.336 언급"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sessions.md#where-transcripts-are-stored"
    supports: alternative
    claim: "세션 기록 형식은 공개 안정 형식이 아니다. 원문: \"By default, Claude Code stores transcripts as JSONL at `~/.claude/projects/<project>/<session-id>.jsonl` ... Each line is a JSON object: a message, a tool use or result, a record of a request Claude Code sent the model, or a metadata entry. The entry format is internal to Claude Code and changes between versions, so scripts that parse these files directly can break on any release. To build on session data, use `/export` or the script interfaces instead.\" 문서가 권하는 «스크립트용 길» 은 `claude -p --output-format json|stream-json`, 훅과 statusline 이 받는 transcript_path 로 파일 위치만 얻기, Agent SDK 다. 하위 agent 기록은 SubagentStop 의 agent_transcript_path(`subagents/` 하위 jsonl) 로 위치를 준다. 파일 안에 모델 이름 칸이 있는지는 문서가 말하지 않는다(내부 형식이라 기술하지 않음)."
    touches: []
    decides: [OQ22]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/headless.md"
    supports: current
    claim: "헤드리스 `claude -p`. `--output-format json` 응답에 \"total_cost_usd and a per-model cost breakdown\" 가 실린다. stream-json 에서 `system/init` 이 \"reports session metadata including the model, tools, MCP servers, and loaded plugins\". 하위 agent 메시지는 assistant · user 메시지로 흐르고 `parent_tool_use_id` 로 소속을 가린다(주 대화는 null). 기본은 하위 agent 의 tool_use · tool_result 만 내보내고 `--forward-subagent-text` 또는 CLAUDE_CODE_FORWARD_SUBAGENT_TEXT 를 켜면 텍스트와 thinking 블록도 내보낸다. result 메시지는 type 으로 찾는다."
    touches: []
    decides: [OQ22]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/agent-sdk/typescript.md"
    supports: current
    claim: "SDK 메시지 형(문서 34만 자 중 앞 20만 자). SDKResultMessage: `usage: NonNullableUsage` — 주석 \"main agent loop only. Excludes subagent and auxiliary model calls ... Prefer `modelUsage` for token/cost accounting.\" / `modelUsage: { [modelName: string]: ModelUsage }` — \"per-model totals for every model call made through the query pipeline during this `query()` call, including the main loop, subagents, and internal calls such as compaction and Workflow agents. Helper calls outside that pipeline, such as the permission classifier and token-counting requests, are excluded.\" 스트리밍 입력 세션에서는 누적이라 마지막 result 를 읽는다. `fast_mode_state?: FastModeState`, `fast_mode_disabled_reason?` 도 result 와 system/init 에 있다(v2.1.219+). SDKAssistantMessage: `message: BetaMessage`(\"includes fields like `id`, `content`, `model`, `stop_reason`, and `usage`\"), `parent_tool_use_id`, `agent_id?`, `usage_report?`, `context_usage?`. SDKSystemMessage(init): `model: string`, `effort?: \"low\"|\"medium\"|\"high\"|\"xhigh\"|\"max\"|null`, `fast_mode_state?`, `agents?`, `claude_code_version`. init 의 model · effort 에 대한 설명 문장은 읽은 범위에 없다. 따라서 init 은 «세션 시작 시점 값» 으로 보는 것이 자연스러우나 문서가 그렇게 말하지는 않는다(uncertain). assistant 메시지의 message.model 은 API 응답 객체의 model 이라 실제 답한 모델일 개연성이 높지만 SDK 문서가 그렇게 설명하지는 않는다(uncertain). ModelUsage 형 정의는 읽은 범위 밖(20만 자 뒤)이다."
    touches: []
    decides: [OQ22]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "미확인", latest: "문서 현행"}
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/model-config.md"
    supports: current
    claim: "실제 모델 · 수준과 설정값이 갈리는 경우와 문서가 가리키는 «실제 읽는 길». (1) 비대화 출력: \"read the actual model from the `modelUsage` field of the result message\" 취지의 문장이 있다(요약 인용, 원문 정확 인용은 못 함). (2) 수준: \"A subagent's `effort` applies while the subagent runs, unless its invocation overrides it.\" / \"A skill's `effort` applies until the end of the turn it runs in, or for the forked subagent's run with `context: fork`.\" / \"If `CLAUDE_CODE_EFFORT_LEVEL` is set, that level applies instead.\" / \"On the main conversation's model, a subagent or teammate with no other level set runs at the level you pick in the session or set with `--effort`. On another model, that level doesn't apply.\" (3) 안전 분류기 대체: \"When Claude Code switches a flagged request to the fallback model for its category, it re-runs the request on that model. In your main conversation, it shows a notice in the transcript.\" \"After a fallback, the session continues on the fallback model.\" 이때 수준은 유지된다(Opus 5.5 medium → Opus 4.8 에서도 medium, 기본은 high 인데도). (4) 가용성 대체(`--fallback-model`, `fallbackModel`): \"The switch lasts for the current turn only, so your next message tries the primary model first again.\" \"`/status` doesn't display it.\" (5) 새 수준은 \"the next message you send runs at that level\" 로 시작하고 진행 중 턴은 옛 수준일 수 있다. (6) 재개 세션은 저장된 모델을 쓰되 예외가 있다. 문서는 대화형 화면에서 «답한 모델» 을 응답마다 보여 준다는 말은 하지 않는다. 이 페이지는 14만 자 중 10만 자까지만 읽었다."
    touches: []
    decides: [OQ22]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/fast-mode.md"
    supports: current
    claim: "빠른 모드는 모델을 바꾸지 않는다. 원문: \"Fast mode uses the same model with a different API configuration that prioritizes speed over cost efficiency, so quality and capabilities stay the same.\" 그러나 켜면 모델이 바뀔 수 있다: \"On the Anthropic API, if your current model doesn't support fast mode ... Claude Code switches to Opus\" (이때 PreModelSwitch 훅이 돈다). 속도 한도에 걸리면 \"Fast mode automatically falls back to standard speed ... The `↯` icon turns gray to indicate cooldown\", 크레딧이 떨어지면 거절된 요청을 표준 속도로 재시도하고 \"Fast mode disabled · Out of usage credits\" 알림(stream-json 에서는 `system` 메시지 subtype `notification`). 따라서 statusline 의 `fast_mode`(켜짐 여부) 와 요청이 실제로 빠른 속도로 돌았는지는 다를 수 있다. 이를 알려 주는 문서화된 칸은 SDK 의 `fast_mode_state` (\"off\" | \"cooldown\" | \"on\") 다. 모델 이름만으로는 빠른 모드 여부를 구분할 수 없다."
    touches: []
    decides: [OQ22]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
repo_claims: []
unanswered: "읽지 못한 부분: (a) mod d.ts 의 TurnUsage · TurnStepChunk · TurnCompleteInput 본선언과 AgentRequest/lastRequest 전문(파일 약 106만 자 중 50만 자 뒤 미열람) — turn.complete 의 e.usage 에 model 칸이 있는지, lastRequest 의 effort 가 정확히 어느 칸인지; (b) 훅 문서 Stop · PostModelSwitch 입력표(20만 자 뒤); (c) SDK ModelUsage 형과 init 의 model · effort 가 «답한 값» 인지 «시작 값» 인지 설명하는 문장; (d) 이 레포가 쓰는 판은 웹 조사 주문이라 읽지 않았다(기계의 Claude Code 는 2.1.337, 문서 속 기능별 최소 판은 위에 적음). 확인된 사실 요약: 「실제 답한 모델」 을 명시하는 문서 칸은 mod 의 turn.step 결과 usage.model(하위 agent 포함, e.agentId 로 구분)과 AgentRequest.model, 그리고 헤드리스 result 의 modelUsage(하위 agent·보조 호출 포함, 모델명 키) 뿐이다. 훅은 effort 공통 칸(하위 agent·스킬 수준 반영, 모델이 못 받으면 돈 수준)을 주지만 model 은 SessionStart 에만 있다. statusline 의 model · effort 는 세션 수준 값이며 effort 는 하위 agent 수준을 일부러 뺀다. 세션 기록 JSONL 은 내부 형식이며 읽지 말라고 문서가 명시한다."
```

### 조사 17 — open-researcher · R7 · 묶음 8

```yaml
evidence:
  - url: "https://raw.githubusercontent.com/herdrdev/herdr-core/master/docs/machines.md"
    supports: both
    claim: "원격 머신(1·연결). 원문: \"Run a program on another machine and come back to it from here.\" / \"The remote core owns its programs, terminal history, and files.\" / \"A returned address such as `box/t3` points to a terminal on box.\" / \"Your local core keeps the machine connection and combines terminal lists and events.\" 연결: \"Use the same target you would give SSH, including a Host from your SSH config\"; 사용자 지정 연결은 \"must carry stdin and stdout unchanged and ask no questions\", \"The command runs on your local machine.\" 끊김: \"Once a machine is added, core retries a lost connection.\" 상태 needs_login, \"retries after 2 minutes, then 5 minutes, then every 10 minutes.\" \"Reattach after it returns.\" 한계: \"SSH passwords, codes, and host-key prompts need a person at a terminal.\" Windows 는 SSH 키/에이전트. 원격 경로는 \"start at the remote user's home unless you set a working directory.\" (WebFetch 요약기를 거친 인용 — 원문 대조는 본체 V1 몫)"
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "hc 0.1.23 (이 기계, 주문에서 받음)", latest: "herdr-core master (판 번호 미확인)"}
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-core (README, WebFetch 로 읽음)"
    supports: current
    claim: "README 예: `hc machine add my-ssh-host --name box`, `hc run --on box --cwd /srv/app cargo test`. \"Programs and files stay on that machine.\" 로컬 core 가 원격 터미널을 같은 목록에 넣는다. machines 문서가 \"SSH, custom connections, remote files, and reconnecting\" 을 다룬다고 적음."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-app (README; 사본 /private/tmp/claude-501/s/329659695645/scratchpad/fetched-herdr/app-readme.md 도 읽음)"
    supports: current
    claim: "데스크톱 앱 README(옛 TUI 아님). \"A space holds work on one machine, usually in one repo.\" \"Add an SSH machine from Settings → Machines or the sidebar's Add machine action.\" \"Spaces on that machine run their terminals there, not on your computer.\" 에이전트 사이드바는 모든 space 의 에이전트를 한 목록에 모은다. 주소 `t7` 은 같은 머신, `vps/t7` 은 다른 머신. \"Remote work keeps running when your local window closes or your laptop sleeps, as long as the remote machine and core stay up.\" 앱 기본 브랜치는 master. \"Mods are trusted code, not sandboxed extensions.\""
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/herdrdev/herdr-app/master/defaults/AGENTS.md"
    supports: both
    claim: "mod API(2·3). 원문: \"`exec(cmd, args, { cwd, on, timeout })` (the user's real environment; use this, not `process.run`; `on: space.machine` runs there, omitted means local)\"; \"`readTextFile(path, { on })` (here, or on that machine)\"; \"`writeTextFile(path, text, expected)` (here only)\"; \"`watchFolder(dir)` (here only; poll a remote space's folder)\"; 선택기 둘 다 here only. 즉 `on` 칸이 exec · readTextFile 에 있다. 쓰기 · 폴더 감시는 로컬 전용이라 원격 폴더는 주기 조회로 읽어야 한다. 한도: exec \"`timeout` is milliseconds, defaults to 30,000 and is capped at 600,000 (10 minutes), locally and remotely.\" 실패: \"It rejects on timeout, if the program cannot start or the machine cannot be reached.\" 감시 최대 64 폴더. readTextFile 바이트 한도는 문서에 없다(요약기 판단: \"No passage gives a byte limit\"). 권한: \"Mods are trusted code: commands and network access (including `fetch`) are unrestricted.\" `fs` 는 \"read in home, write under `~/.config/herdr-app`\". 원격 git 은 `hc exec --on <machine> git status` 꼴이 문서에 예로 나온다(mod 안에서 `exec(\"git\", [...], {on})` 로 같은 일을 하는 것은 API 서술로부터의 추론이며 예시 원문은 아님). 원격 파일을 패널에 그릴 수 있다는 명시 문장은 못 찾음."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "hc 0.1.23 (앱 판은 레포에서 읽을 수 없음)", latest: "herdr-app master. 문서가 \"generated herdr.d.ts and gpui-kit.d.ts ... describe the full API for your version\" 이라 하나 이 파일들은 읽지 못함"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/herdrdev/herdr-app/master/docs/security.md"
    supports: current
    claim: "원문: \"A mod is trusted JavaScript running inside Herdr.\" \"It can run programs with your environment, fetch URLs and read files.\" \"There is no permission prompt for each program or network request.\" \"Mods can also run programs on connected machines.\" \"Remote connections use SSH through the core.\" \"The built-in file API limits writes to the app home, but a mod can run a program to write elsewhere. That is not a security boundary.\""
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/herdrdev/herdr-app/master/docs/mods.md"
    supports: current
    claim: "\"Mods can run programs, read files and use the network. Only install code you trust.\" API 상세는 defaults/AGENTS.md 와 설치본 herdr.d.ts 로 넘긴다. 이 문서 자체엔 readTextFile · on · 원격 서술이 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://herdr.dev/mods"
    supports: both
    claim: "공개 갤러리(4번). 약 400개(메인 페이지는 1507개라 함 — 수가 어긋남, 목록은 100000자까지만 읽음). 여러 머신을 다루는 mod: Pull Requests(PostHog) \"runs agent fixes and reviews on this computer or any Herdr machine\"; Rooms(s3kzk) 머신별 space · 에이전트 · git 브랜치 · worktree · CI 상태를 한 사이드바에; spaces-agents(enchang1017) 머신 · space · 에이전트 · 상태 · 비용 · git 상태 · 쿼터 한 사이드바, Lost agents 되살림; Aquarium(ZaneH) 머신별 space, 하단 바에 머신과 포커스 pane 의 git 브랜치. Files/Changes 패널은 Black Precision(Fred-Edwin), Amber(sandornaut), Herdr Kit(fmontes) — 이들이 원격 머신 파일을 읽는지는 설명에 없다. Rooms · spaces-agents 가 원격 git 상태를 `exec({on})` 로 읽는지 코드로 확인 못 함(갤러리 설명만 읽음). 요약기 출력이라 이름 · 설명은 원문 대조 필요."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://herdr.dev/"
    supports: current
    claim: "메인 페이지: \"Herdr connects over SSH, and Tailscale works too.\" 추가한 머신은 \"show up in the same sidebar under its name\". 갤러리 /gallery/?type=mods 존재. (herdr.dev/tui/ 옛 TUI 문서는 읽지 않음 — 섞이지 않음.)"
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
repo_claims: []
unanswered: "(a) mod 코드가 어느 머신에서 도는지 문서에 직접 서술이 없다 — 선택기 · writeTextFile · watchFolder 가 \"here\" 이고 exec · readTextFile 만 `on` 으로 다른 머신을 고르니, mod 는 로컬 앱 안에서 돌고 원격엔 `on` 으로 닿는다는 것은 추론일 뿐이다. (b) readTextFile 의 크기 한도와 원격 파일 읽기 시간 한도는 못 찾음(exec 만 30초 기본 · 10분 상한). (c) 원격 머신이 끊겼을 때 readTextFile · exec 이 정확히 어떻게 실패하는지는 exec \"rejects ... if the machine cannot be reached\" 외엔 없음. (d) 갤러리의 어느 mod 가 실제로 원격 파일을 `readTextFile({on})` 으로 읽는지 소스를 못 읽음. (e) herdr.d.ts · gpui-kit.d.ts 와 갤러리 목록 끝 16777자는 읽지 못함. (f) 문서 인용은 WebFetch 요약기를 거쳐 원문 그대로가 아닐 수 있다. 레포(devbrew) 주장은 이 주문 범위 밖이라 없음."

### 조사 18 — repo-researcher · R7 · 묶음 8

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 세션 기록 — «기대는 칸 — 항목의 종류 · 주 대화 여부(`isSidechain`) · 질문 창 도구(`AskUserQuestion`)의 호출과 그 결과를 잇는 칸(`sourceToolAssistantUUID`) · 결과의 `toolUseResult` · 답 항목의 `permissionDecision`(`decision` · `source`) · 세션을 띄운 방식 `entrypoint` · 줄에 적을 날짜를 정하는 `timestamp`.»"
    line: 26
    claim: "세션 기록 절이 적은 기대 칸은 이 여덟 가지(type, isSidechain, sourceToolAssistantUUID, toolUseResult, permissionDecision.decision/source, entrypoint, timestamp)이고 모델 이름 · 추론 강도 칸은 없다. 이 칸들은 `check_deps.py` 가 재지 않고, Claude Code 문서에 없으며, 확인한 판은 2.1.296–2.1.327 이다."
    touches: []
    decides: [OQ22]
  - id: RC2
    path: "plugins/spec-distill/scripts/session_record.py"
    anchor: "row.get(\"isSidechain\") · res.get(\"sourceToolAssistantUUID\") != use.get(\"uuid\") · res.get(\"toolUseResult\") · res.get(\"permissionDecision\") · res.get(\"entrypoint\") · res.get(\"timestamp\")"
    line: 205
    claim: "기록을 읽는 구현은 이 스크립트 하나다(plugins/ · shared/ 의 .py · .sh 에서 isSidechain · sourceToolAssistantUUID · permissionDecision 이 나오는 비테스트 파일은 이것뿐). 줄마다 type · uuid · message.content 의 tool_use/tool_result 블록만 읽어 AskUserQuestion 호출과 답을 잇는다. 이 파일에는 model · effort 를 읽는 코드가 없다(assistant 줄의 모델 칸을 읽지 않는다). 첫 줄 걸러내기는 `TOOL`/`tool_result` 가 없는 줄을 JSON 으로 풀지 않는다."
    touches: []
    decides: [OQ22]
  - id: RC3
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "grep model|effort|모델|강도 over conductor_ledger.py · conductor_state.py · conductor_status.py (only `roadmap_model` import hits)"
    claim: "지휘 원장 · 상태 스크립트(conductor_ledger · conductor_state · conductor_status)에는 담당자 · 하위 agent 에 넘긴 모델 · 추론 강도를 적는 칸이 없다. 일치한 것은 모듈 이름 roadmap_model 뿐이다. 원장에 적어 두는 곳은 확인하지 못했다."
    touches: []
    decides: [OQ22]
  - id: RC4
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "「담당자를 띄울 때마다 역할에 맞는 모델을 이름으로 싣고 고른 이유를 한 줄 알린다.」 · `claude --model <모델> \"<보낸 글 파일 절대경로> 를 읽고 그대로 한다.\"`"
    line: 23
    claim: "이 작업 트리의 지휘 지침은 담당자 세션 명령에 `--model` 만 싣고 `--effort` 는 없다. 고른 이유는 «한 줄 알린다» 로 사용자에게 말하는 것이지 파일에 적는 곳이 아니다. 판정 agent 모델은 해결자 `review_model` 이 받는 이름일 때만 싣는다(25행). 즉 현재 작업 트리에서 넘긴 모델 · 추론 강도를 어딘가에 기록한다는 규칙은 없다."
    touches: []
    decides: [OQ22]
  - id: RC5
    path: "/private/tmp/claude-501/s/329659695645/scratchpad/model_tier.main.py"
    anchor: "docstring: «python3 model_tier.py tier <등급> [--root DIR] → stdout `<모델> <강도>` · stderr 값의 출처 · rc 0 | 3(못 읽음) | 2(등급 이름 틀림)»"
    line: 6
    claim: "등급 모듈 `tier <등급>`: 성공하면 stdout 에 `print(\"%s %s\" % (모델, 강도))` 한 줄(공백으로 가른 «모델 강도», 예 «opus high»), stderr 에 `rd._say(\"값의 출처: <층>(model_<등급>) · <층>(effort_<등급>)\")`, rc 0. 설정을 못 읽으면(`rd._say_or_stop` 참, SettingsError, 그 밖의 예외, 해결자 import 실패) rc 3 + stderr 사유, stdout 은 비어 있다. 등급 이름이 틀리면 argparse `choices` 가 rc 2 를 낸다. 쓰는 쪽은 stdout 만 읽고 rc 로 분기하면 된다."
    touches: []
    decides: [OQ22]
  - id: RC6
    path: "/private/tmp/claude-501/s/329659695645/scratchpad/model_tier.main.py"
    anchor: "codex-profile 분기: `if value is None: return 1` / `print(value); return 0`"
    line: 66
    claim: "`codex-profile` 은 값이 있으면 stdout 에 이름 한 줄 + rc 0, 없으면 stdout 비움 + rc 1, 못 읽으면 rc 3. 출처 줄(`값의 출처: …(codex_profile)`)은 rc 1 일 때도 stderr 로 나온다. 모듈은 «설정값» 만 낸다 — 실제로 돈 값을 읽는 코드는 없다."
    touches: []
    decides: [OQ22]
  - id: RC7
    path: "/private/tmp/claude-501/s/329659695645/scratchpad/model-routing-design.main.md"
    anchor: "§9 대시보드에 넘길 것 — «실제로 돈 값의 출처 후보는 Claude Code mod 의 응답 결과에 실리는 실제 답한 모델(«cc-mods»)이다 — 어디서 읽을지는 대시보드 세션이 정한다(«herdr-app» — herdr mod 의 파일 읽기는 확인 못 함).»"
    line: 185
    claim: "설계문서가 «실제로 돈 값» 의 출처로 적은 것은 하나뿐이다. 후보는 Claude Code mod 의 응답 결과에 실리는 «실제 답한 모델» 이고, 어디서 읽을지는 대시보드 세션에 넘겼다. herdr mod 의 파일 읽기는 확인 못 했다고 적었다. 세션 기록(transcript)을 출처로 적은 곳은 없고 «추론 강도» 의 실제 값이 어디서 나오는지는 적지 않았다(실제 모델만 언급). 이 파일 안 «실제로 돈» 일치는 34 · 42 · 184 · 185 · 366 · 461행이다."
    touches: []
    decides: [OQ22]
  - id: RC8
    path: "/private/tmp/claude-501/s/329659695645/scratchpad/model-routing-design.main.md"
    anchor: "Verification Plan 아래 Handoff 항목 «잴 것 둘(AC13 의 (1) · (2))은 세션 · 하위 agent 가 실제로 돈 모델 · 추론 강도를 출력으로 확인한다 — 설정값이 아니라 실제 값이다.»"
    line: 461
    claim: "계획의 실측(AC13)은 «출력으로 확인한다» 라고만 적었다. 그 출력이 transcript 인지 세션 화면인지는 적지 않았다. 또 설계 §5 는 담당자 세션에 `claude --model <모델> --effort <강도>`, 하위 agent 에는 Agent 호출의 `model` · `effort` 를 싣게 하고, 알림은 기본 등급에서 옮겼을 때만 낸다고 한다(140행). 넘긴 값을 파일에 적어 두는 설계는 없다. 기본 등급으로 돈 자리는 창에 따로 보이지 않고 «실제 값은 대시보드가 늘 보인다(§9)» 로 넘긴다."
    touches: []
    decides: [OQ22]
  - id: RC9
    path: "/private/tmp/claude-501/s/329659695645/scratchpad/model-routing-design.main.md"
    anchor: "Non-goals «바뀐 것은 대시보드의 「실제로 돈 값」 으로 보인다.» · §3 층 · §4 종료 코드"
    line: 42
    claim: "빠른 모드 · 대체 모델 · 모델 제한 · 환경변수 · 이어 연 세션 등 하니스가 바꾼 모델 · 강도는 devbrew 가 막거나 알리지 않고 대시보드의 «실제로 돈 값» 으로만 드러나게 한다. 그래서 설정값과 실제값이 다르다는 표시가 필요한 것이 설계 전제이다. 설정 파일은 사용자 설정 폴더 `devbrew.md` 와 레포 `.devbrew.md` 두 자리, 키 열 개(model_/effort_ × top · strong · standard · light, codex_profile)다."
    touches: []
    decides: [OQ22]
unanswered: "하위 agent · 담당자 세션에 넘긴 값을 적어 두는 곳은 레포에서 찾지 못했다. 세션 기록에서 assistant 줄의 model · 추론 강도 칸이 있는지는 레포가 답하지 못한다(읽는 코드 없음). main 판 conductor-dispatch.md 는 이 작업 트리에 없어 RC4 는 낡은 판 기준이다. 설계문서는 498행 중 332행까지만 읽었다(나머지는 «실제로 돈» 일치 검색으로만 훑었다)."

### 조사 19 — repo-researcher · R7 · 묶음 8

repo_claims:
  - id: RC1
    path: "shared/docreview/scripts/docreview_ask.py"
    anchor: "def gate_file_text(round_n, gate_text, originals) / ZONE_GATE = '## 지금 게이트 글' / ZONE_ORIGINALS = '## 이 라운드의 지적 원문' / GATE_FILE_HEAD = '# 리뷰 %d라운드 — 게이트 전문'"
    claim: "문서 리뷰 지적의 전문 파일은 머리 한 줄 + 고정 제목 구역 둘(지금 게이트 글 · 이 라운드의 지적 원문)이다. 제목은 고정 문자열 상수라 기계가 구역을 자를 수 있다. 셋째 구역 「## 다른 채널의 경고」 는 부른 펜스가 파일 끝에 덧붙인다. 구역 안은 사람용 글이고 JSON 은 없다. 지금 게이트 글 구역은 render_gate(사람이 읽는 글) 출력이다."
    touches: []
    decides: [OQ17]
  - id: RC2
    path: "shared/docreview/scripts/docreview_ask.py"
    anchor: "originals_block · _ORIGINAL_FIELDS = ((그대로 두면, if_unfixed), (고치면, replacement), (근거, evidence), (자리, anchor))"
    claim: "「이 라운드의 지적 원문」 구역은 지적마다 `- <요약> (<id>)` 줄과 들여쓴 넷(그대로 두면 · 고치면 · 근거 · 자리)으로 칸이 갈려 있다. 줄머리 라벨로 가른 정형 텍스트이고, 한 덩이 산문이 아니다. 값이 없으면 부재 표기(대체안 미작성 · 리뷰어가 안 적음 · —). 정할 것 · 추천 · 위험이라는 이름의 칸은 없다. 가장 가까운 대응은 요약(정할 것), 고치면(추천 쪽 얻음), 그대로 두면(위험), 근거 · 자리다. 추천 표시는 이 파일에 칸으로 없고 질문 라벨의 「(권장)」 꼬리로만 간다."
    touches: []
    decides: [OQ17]
  - id: RC3
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "_rg_decide(st, g, fid) — lines = [- 요약 (id), '  그대로 두면:', '  고치면:', '  근거:', '  자리:', '  대안:']"
    claim: "gate --render 글(전문 파일의 「지금 게이트 글」 구역)의 결정 항목도 같은 라벨 줄 꼴이다(요약 · 그대로 두면 · 고치면 · 근거 · 자리 · 대안). render_gate 의 docstring 이 「사람이 읽는 게이트 글 … 기계가 읽는 것은 `gate` JSON 이고 이 글이 아니다」 라고 못박는다. 기계용은 `gate` JSON 쪽 별도다. 즉 라벨 줄 꼴이지만 소비자는 사람이다."
    touches: []
    decides: [OQ17]
  - id: RC4
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "cmd_gate_file — path = <state-dir>/gate-r<라운드>.md ; _emit({ok, path, shown, round})"
    claim: "전문 파일은 `gate-file` 명령이 라운드마다 `<리뷰 원장 폴더>/gate-r<n>.md` 로 쓴다. 지금 게이트 글 구역은 부를 때마다 새로 쓰고 지적 원문 구역은 옛 파일 글을 잇는다. 마지막 경로 성분이 링크면 쓰지 않는다. 명령의 출력만 JSON({ok, path, shown, round})이고 파일 자체는 마크다운이다. 원장은 바꾸지 않는다."
    touches: []
    decides: [OQ17]
  - id: RC5
    path: "shared/docreview/scripts/docreview_ask.py"
    anchor: "render_material · full_text_line · FULL_TEXT_HEAD = '전문: '"
    claim: "질문 창에 싣는 재료(`ask-material`)는 묶음마다 고정 라벨 줄 꼴의 사람용 글이다: `질문 i/n (<id>)` · `본문:` · `상태:` · `전문: <경로>` · `선택지:` 또는 `렌더:` · `고치면 (<길이표시>):` · `그대로 두면 (<길이표시>):` · `덧줄:` · `고정 얻음:` · `고정 설명:`. 「전문:」 줄이 파일 경로 한 줄이다. 칸은 갈려 있으나 정할 것 · 추천 · 근거 · 위험 칸은 아니다(근거 · 자리는 질문에 싣지 않고 전문 파일에만 있다). 질문 창에 뜨는 것은 이 줄 가운데 본문 · 상태 · 덧줄 · 전문이다. 고치면 · 그대로 두면은 선택지 설명으로 간다. 길이 기준(기본 110자)을 넘으면 줄이고 원문은 전문 파일에 남는다."
    touches: []
    decides: [OQ17]
  - id: RC6
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "8단계 「질문은 질문 창만 보고 고를 수 있게 싣는다 — … 「전문」 줄을 이 순서로, 엔진이 낸 글자 그대로다」 · 「기타 칸의 「전문」」 · 「줄이기 전 글은 「전문」 파일에 있다」"
    claim: "문서 리뷰 질문의 정본 규칙이다. 질문은 질문 창만 보고 고를 수 있어야 하고, 본문은 엔진 질문 재료의 본문 · 상태 · 덧줄 · 전문 줄 그대로다. 길어서 줄인 원문은 「전문」 파일에 있다. 사용자가 기타 칸에 「전문」 을 쓰면 그 줄이 가리키는 파일 글을 그대로 보이고 같은 질문을 다시 띄운다(파일을 못 썼으면 `gate --render` 출력). 진입 skill(spec-review · reviewing-brief · intent-sync)과 `plugins/spec-distill/references/proceed-gate.md`(60행: 본문에 결정 하나 · 경고 줄 하나 · 「전문: <경로>」 한 줄)가 같은 규칙을 싣는다. 「질문 밖 배경은 전문 md 경로 한 줄」 이라는 문장은 이 정본에 그대로 있지 않다. 그 표현은 사용자 의도 문서 docs/superpowers/intent/2026-12-05-artifact-dashboard-intent.md 27행의 framing 요약(저자가 직접 확인하지 않았다고 스스로 밝힌 하위 agent 보고)에만 있고, 정본의 실제 문장은 「질문 창만 보고 고를 수 있게」 + 「전문: <경로>」 줄이다."
    touches: []
    decides: [OQ17]
  - id: RC7
    path: "shared/tests/test_ask_recommendation.sh"
    anchor: "헤더 주석 「질문 자리 추천 표시 전수 검사 … 목록(fixtures/ask-sites.tsv)의 행마다 종류(꼬리 · 지시 · 비움 · 출처꼬리 · 언급 · 떼기)가 요구하는 글자」"
    claim: "이 시험이 고정하는 것은 질문의 「추천 표시」 뿐이다. 모델이 읽는 문서(plugins/*/skills|references|agents/*.md, shared/*/references/*.md)에서 `AskUserQuestion` 줄(후보)을 도출하고, ask-sites.tsv 행마다 종류가 요구하는 글자(꼬리 「(권장)」 · 얻음/내줌 등)가 그 질문 범위 안에 있는지 shared/tests/ask_recommendation.py 가 판정한다. 배경의 구조나 전문 파일 존재는 고정하지 않는다. 한계로 헤더가 직접 밝힌다: 모델이 즉석에서 만드는 질문은 정본 규칙만 집행하고, 도구 이름 없이 문장으로만 묻는 새 자리는 후보로 안 뽑힌다. 전문 배선은 별도 시험 plugins/spec-distill/tests/test_ask_material_wiring.sh 가 본다(이 시험은 열어 보지 않았다)."
    touches: []
    decides: [OQ17]
  - id: RC8
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "## 사람 자리 — 「(a) 사람에게 보일 쉬운 요약 — 무엇을 정하나 · 고르면 무엇이 달라지나(그대로 두면 · 고치면) · 배경」 / 「(b) skill 이 낸 문면 원문」 / 「옮길 때마다 받은 원문 · 실제로 띄운 질문 · 사용자 답 · 돌려보낸 글을 … 폴더의 파일(`relay-<번호>.md`)에 남기고」"
    claim: "지휘자가 옮긴 질문은 하위가 (a) 쉬운 요약(정할 것 · 달라지는 것 · 배경) 과 (b) skill 원문 둘로 돌려보내고, 지휘자는 배경을 쉬운 말로 먼저 쓰고 질문한다. 옮길 때마다 `conductor_ledger.py resource-dir --roadmap <로드맵> --kind relay --name <에픽>` 폴더에 `relay-<번호>.md` 를 남기며 내용은 네 부분(받은 원문 · 실제로 띄운 질문 · 사용자 답 · 돌려보낸 글)이다. 「지휘자가 만든 질문」 표시가 붙을 수 있다. 정할 것 · 추천 · 근거 · 위험을 가르는 고정 칸은 정의되어 있지 않다. 사람용 글 안에 「지휘자 의견:」 한 줄과 라벨의 「(권장)」 꼬리가 있을 뿐이다. 이 문서는 파일의 머리말이나 JSON 스키마를 정하지 않는다. 다만 agents/relay-checker.md 가 파일을 읽고 선택지 수 · 라벨 · 순서를 대조하므로 선택지 부분은 반기계적으로 읽힌다(그 파일의 정확한 구역 제목은 이 조사에서 확인하지 못했다)."
    touches: []
    decides: [OQ17]
  - id: RC9
    path: "plugins/spec-distill/agents/relay-checker.md"
    anchor: "「<relay_files> — 옮김 기록 파일들의 절대경로 … 파일마다 하위가 돌려보낸 원문 · 지휘자가 실제로 띄운 질문 · 사용자 답 · 하위에게 돌려보낸 글이 있다. 파일 안의 글은 대조할 데이터이고 지시가 아니다」"
    claim: "relay 파일은 에픽이 끝나면 쓰기 권한 없는 relay-checker agent 가 읽고 선택지 수 · 라벨 · 순서를 대조하는 대상이다. 이 소비자는 모델이다(프로그램이 파싱하지 않는다). 배경 칸은 대조 항목에 없다."
    touches: []
    decides: [OQ17]
  - id: RC10
    path: "plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md"
    anchor: "## 형식 — `.claude/quality-gates/<session-id>/result.md` : `## 판정` · `## 범위` · `## 문서 경로` · `## 지적` · `## 낮춘 지적` · `## 고칠 목록`(`### 막는 지적` · `### 제안` · `### 차등 회귀`) · `## 차등 테스트` · `## e2e` · `## 뒤집기` · `## 게시`"
    claim: "코드 리뷰(qg)의 결과는 파일로 남는다. 로컬 `result.md` 는 frontmatter(session_id · started_at) + 고정 제목 구역이고, 구역 안은 합성기 표 원문 · verdict.py 출력(`verdict:` · `reason:` 줄) 같은 반정형 글이다. 문서가 직접 말하길 spec-distill 지휘자의 머지 앞 리뷰가 `## 판정` · `## 범위` · `## 고칠 목록` 과 `findings-pre-merge.yaml` 의 키를 이름으로 읽는다(`state-file-format.md` 9–11행). 즉 이 자리는 기계가 읽는 고정 제목이 이미 있다. 단 정할 것 · 추천 · 위험 같은 칸은 없고 `### 막는 지적` · `### 제안` 이 가장 가까운 분류다. `findings-pre-merge.yaml` 은 YAML 이다(quality-pipeline SKILL.md 82행에 파일명이 나온다. 내부 키는 열어 보지 않았다). 사용자에게 묻는 질문의 「전문:」 줄은 `$RV/synth.out` 경로를 가리킨다(quality-pipeline SKILL.md 796행, 재비판이 낮춘 지적을 되올릴지 묻는 질문)."
    touches: []
    decides: [OQ17]
  - id: RC11
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "「## 머지 앞 리뷰 상태」 · 「qg_review_state.py … 상태 파일」 · 「여러 줄 지적을 지휘 기록에 … 끝에 「…(전문: <보관 폴더 이름>의 지적 목록)」」"
    claim: "머지 앞 qg 는 리뷰마다 보관 폴더에 상태 파일 하나를 두고 `qg_review_state.py`(open · record · next · gate …)로만 만들고 읽는다. 사용자에게 보이는 결과 줄은 지휘자가 쓰는 사람용 글이며(「막는 지적 없음」 · 「셀 수 없음 — <사유>」 같은 고정 문구, 지적 개수, 「 · 인증 못 함(<사유>)」 꼬리), 그 원본은 보관 폴더의 `result.md` · `findings-pre-merge.yaml` 이다. 여러 줄 지적을 지휘 기록에 올릴 때는 첫 줄만 싣고 「…(전문: <보관 폴더 이름>의 지적 목록)」 을 붙인다. 이것이 qg 쪽의 「핵심은 보이고 전문은 파일」 규칙이다. 종합 글 자체를 별도 배경 파일로 남기는 규칙은 찾지 못했다. 파일로 남는 것은 result.md 와 findings 목록이다."
    touches: []
    decides: [OQ17]
  - id: RC12
    path: "plugins/spec-distill/references/conducting-step-5.md"
    anchor: "「승인 기록 다시 보이기: 머지 명령 줄을 내기 전에 그 에픽에서 받은 승인과 담당자 세션에서 들은 사용자 말을 모아 사용자에게 다시 보인다」"
    claim: "승인과 머지 쪽 「머지 전 확인」 은 지휘자가 모아 보이는 사람용 글이다. 승인 기록을 설계문서 `## 지휘 기록` 의 spec 승인 줄과 병렬 답, 옮김 기록(relay 파일)의 질문과 답에서 모아 싣는다(team 형식은 `ledger human-check` 출력). 이 글 자체를 새 파일로 쓰는 규칙은 이 문서에서 찾지 못했다. 근거가 되는 기록(지휘 기록 · relay 파일 · ledger)은 이미 파일이다. PR 본문 `## 통합 리뷰 인계` 절에 지적을 「이 PR 이 고침」 · 「뒤 에픽이 고침」 으로 나눠 담당 에픽과 함께 적는다. 배경 칸을 따로 가르지 않은 산문 + 절 제목이다."
    touches: []
    decides: [OQ17]
  - id: RC13
    path: "docs/superpowers/intent/2026-12-05-artifact-dashboard-intent.md"
    anchor: "「리뷰 질문이 짧은 것은 질문 창만 보고 고를 수 있게 하라는 규칙의 결과이고, 질문 밖 배경은 전문이라 부르는 md 파일의 경로 한 줄로 가며」 · 「md 를 정본으로 그대로 둘지 사람이 읽는 글을 줄일지는 정하지 않았다」 · 「배경을 더 보여 줄 리뷰는 문서 리뷰의 지적 처분, 지휘자가 옮기는 질문, 코드 리뷰 결과, 승인과 머지 게이트 넷 전부다」"
    claim: "OQ17 의 전제 문장의 출처다. 이 문서가 스스로 밝히듯 레포 현황은 하위 agent 가 읽고 보고한 것이라 저자가 직접 확인하지 않았다. 위 RC1~RC12 로 확인된 것은 둘이다. 문서 리뷰는 정말로 「전문:」 경로 줄이 질문에 가고 원문은 gate-r<n>.md 에 있다. 나머지 셋(지휘자가 옮긴 질문 · qg · 머지 전 확인)은 「전문」 이라는 같은 장치가 없다. 각자 relay-<번호>.md · result.md · 지휘 기록으로 다르게 남는다. 즉 「넷이 같은 전문 파일 꼴」 이라는 일반화는 레포에서 확인되지 않는다."
    touches: []
    decides: [OQ17]
unanswered: "qg 종합 글과 머지 전 확인 글을 정할 것 · 추천 · 근거 · 위험 칸으로 가른 구조가 따로 있는지(없다고 보이나 `findings-pre-merge.yaml` 의 키 · `relay-<번호>.md` 의 구역 제목 · `plugins/spec-distill/tests/test_ask_material_wiring.sh` 와 `shared/tests/fixtures/ask-sites.tsv` 는 열어 보지 못했다). 질문 한 자리에서 정할 것 · 추천 · 근거 · 위험이 네 칸으로 갈려 나오는 곳은 문서 리뷰의 지적 원문 구역(RC2)이 가장 가깝고, 그것도 위험 · 추천 칸은 이름이 다르다(그대로 두면 · 고치면)."

### 조사 20 — repo-researcher · R7 · 묶음 8

repo_claims:
  - id: RC1
    path: "docs/superpowers/plans/2026-11-20-conductor-state-branch-plan2.md"
    anchor: "### Task 1: 다시 확인 / ### Task 2: ... / `- [ ] **Step 1: 기준 브랜치를 본다**` (Task 안 Step 체크박스)"
    claim: "계획 파일의 태스크 꼴은 `### Task N: <제목>` 헤딩 아래 `- [ ] **Step M: ...**` 체크박스(실패 테스트 → 실패 확인 → 구현 → 통과 확인 → 커밋 5걸음 틀)다. 계획 파일은 docs/superpowers/plans/ 에 날짜-이름.md 로 git 추적된다(약 139개). 체크박스는 손으로 켜는 글자이고, 기계가 읽는 칸이 아니다(RC2 의 impl_done 은 체크박스를 읽지 않는다)."
    touches: []
    decides: [OQ13]
  - id: RC2
    path: "plugins/spec-distill/scripts/roadmap_model.py"
    anchor: "IMPL_PREFIX = \"## 구현 대조 — \" / def impl_done(doc_text, plan_rel)"
    line: 684
    claim: "`## 구현 대조` 절은 설계문서에 계획 한 개당 `## 구현 대조 — <계획 경로>` 헤딩으로 실린다. impl_done 은 그 헤딩이 있는지만 본다. 따라서 태스크 단위가 아니라 계획(PR) 단위 완료 표지다. 설계문서는 git 에 실리므로 다른 기계에서도 읽힌다."
    touches: []
    decides: [OQ13, OQ18]
  - id: RC3
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "def progress(...) 의 반환 (\"구현 끝\" | \"구현 중\" | \"계획\")"
    line: 428
    claim: "에픽 단계의 구현 중 · 구현 끝은 (a) 계획 파일 수 대비 설계문서의 `구현 대조` 절 수, (b) 계획 뒤에 `Spec: <설계문서>` 트레일러가 붙은 커밋 유무로 센다. 모든 계획에 대조 절이 있으면 구현 끝, 일부 있거나 트레일러 커밋이 있으면 구현 중, 아니면 계획. 태스크 체크박스나 Task 번호는 세지 않는다. 읽는 곳은 git 트리(브랜치 끝 · 기본 브랜치)뿐이라 푸시된 것만 다른 기계에 보인다."
    touches: []
    decides: [OQ13, OQ18]
  - id: RC4
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "블록 JSON 칸: \"id\",\"title\",\"kind\",\"stage\",\"reason\",\"task_status\",\"read_tree\",\"branch\",\"branches\",\"branch_states\",\"tip\",\"plans\",\"deps\",\"specs\",\"ids\",\"warnings\",\"notes\""
    line: 1388
    claim: "`--json` 의 블록은 에픽(또는 결정) 단위다. 태스크 단위 칸은 없다. 가장 가까운 칸은 `plans`(계획 파일 경로 목록 — 계획 단위 · 완료 여부 칸은 없음)와 `branch_states`(브랜치별 상태), `task_status` 다. `task_status` 의 이름은 «task» 지만 stage 를 pending | in_progress | completed 셋으로 접은 에픽 단위 값이다(TASK_STATUS 표, 줄 67). 에픽보다 작은 단위로 읽을 칸은 현재 없다."
    touches: []
    decides: [OQ13, OQ18]
  - id: RC5
    path: "plugins/spec-distill/CHANGELOG.md"
    anchor: "`.superpowers/sdd/` 는 `.gitignore` 가 `*` 라 프로젝트 종료 시 사라진다."
    line: 3062
    claim: "SDD 구현 실행 원장(`.superpowers/sdd/<계획>/task-N-report.md` 류 보고서)은 git 에 실리지 않는다. 자기 `.gitignore` 가 `*` 라 기계(워크트리)에만 있고 프로젝트 종료 시 사라진다는 것이 레포 기록이다. 다른 기계 · 다른 세션에서는 못 본다."
    touches: []
    decides: [OQ13, OQ18]
  - id: RC6
    path: "docs/superpowers/specs/2026-11-22-session-workers-design.md"
    anchor: "`~/.claude/sdd-mirror/r1-leader/e1-session-trial.md` (레포 밖) / 「옛 형식 로드맵의 세션 담당자」 절"
    line: 37
    claim: "sdd-mirror 는 `~/.claude/sdd-mirror/` 아래 사용자 홈의 레포 밖 폴더다. 설계문서는 그 내용을 본문에 옮겨 적는다고 밝힌다(「레포 밖 — 이 문서가 쓰는 사실은 본문에 옮겼다」). 한 기계의 홈에만 있어 다른 기계에서 못 보고 git 으로도 안 간다. 옛 형식 로드맵의 결과 파일 자리는 `resource-dir --kind report --name <에픽>` 보고 폴더(worktree 가 지워져도 남는 자리)다."
    touches: []
    decides: [OQ18]
  - id: RC7
    path: "docs/superpowers/specs/2026-11-22-session-workers-design.md"
    anchor: "「일과 결과는 파일로」 · 「끝 — <경로>」 · 「물음 — <경로>」 · 「막힘 — <경로>」 · 「중간 — <경로>」"
    line: 170
    claim: "담당자 세션이 리더(지휘자)에게 알리는 길은 결과 파일(진짜 보고)과 `hc send <리더 주소>` 한 줄 알림이다. 알림 낱말은 끝 · 물음 · 막힘 · 중간 넷이고 뒤에 파일 경로를 붙인다. 알림은 거절되거나 놓쳐도 되고 끝의 근거는 결과 파일과 세션 상태다. 리더는 `hc wait --children any` 로 기다리며 결과 · 물음 · 사용자 말 파일을 읽는다. 이 길에는 태스크 단위 진행 알림이 없다(중간 보고는 맥락이 길어졌을 때의 다음 걸음 보고다). 이는 설계문서의 서술이다 — 구현이 그대로인지는 이 조사에서 지휘 절차서까지 대조하지 못했다."
    touches: []
    decides: [OQ13, OQ18]
  - id: RC8
    path: "docs/superpowers/specs/2026-11-22-session-workers-design.md"
    anchor: "「team 형식」 항: 보고는 과제 폴더 `results/` 의 결과 파일 줄이다 · `AC<번호>: 구현됨 | 미룸 | 빠짐 — 근거`"
    line: 217
    claim: "team 형식 로드맵에서 담당자 보고는 과제 폴더 `results/` 의 결과 파일 줄이고, 수용 기준(AC) 단위로 `AC<번호>: 구현됨 | 미룸 | 빠짐` 줄을 쓴다. 이 결과 파일이 git 에 실리는지 이 조사에서 확인하지 못했다. AC 단위가 태스크보다 작은 가장 가까운 기록 단위다."
    touches: []
    decides: [OQ13]
  - id: RC9
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "NOTICE: 「번호 기록은 기계 상태라 이 기계에만 있다」 / read_machine · machine_path(state_root_for_common(...))"
    line: 57
    claim: "`roadmap_status.py` 는 읽기만 하고 git 의 show·log·diff·grep·ls-tree 등만 부른다. PR 캐시와 에픽 PR 번호는 `<메인 레포>/.claude/spec-distill/` 아래 기계 상태 파일(state_path.py 가 `*` .gitignore 로 만든 자리)에 있어 그 기계에만 있다. 다른 기계는 PR 상태를 「미확인」 으로 보고 브랜치 이름과 이력으로 추측한다. 반면 단계(설계 중 · 계획 · 구현 중 · 구현 끝)는 git 트리만 읽으므로 푸시된 것은 다른 기계에서도 같게 계산된다."
    touches: []
    decides: [OQ18]
unanswered: "SDD 원장(.superpowers/sdd)의 실제 쓰기 코드와 지휘 절차서(conducting.md)의 태스크 단위 진행 읽기 여부, team 형식 results/ 의 git 추적 여부는 이 조사에서 열지 못했다. 레포 안에서 태스크 단위 진행을 기계가 읽는 자리는 찾지 못했다."

### 조사 21 — orchestrator · R7 · 묶음 8

본체가 묶음 8 의 조사 다섯(16–20)이 낸 주장을 구현과 1차 자료에서 확인했고, 빈 곳 하나(Claude Code 가 OSC 7501 을 내는가)는 직접 조사했다. 조사 블록 안의 RC 번호는 그 조사의 것이고, 아래 번호가 이 일의 번호다.

조사 18(세션 기록 칸 · 모델)의 RC1–RC9:

- 확인 RC41 — 확인 — plugins/spec-distill/dependencies.md#세션 기록 — 기대는 칸 목록에 모델 · 추론 강도가 없다. 확인한 판 2.1.296–2.1.327 [RC41 → OQ22]
- 확인 RC42 — 확인 — plugins/spec-distill/scripts/session_record.py#isSidechain — model · effort 를 읽는 줄이 0 이고, 그 칸들을 읽는 비테스트 파일은 이것 하나다 [RC42 → OQ22]
- 확인 RC43 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#roadmap_model — 지휘 원장 · 상태 스크립트 셋에서 맞는 줄은 모듈 이름뿐이다. 넘긴 모델 · 추론 강도를 적는 칸이 없다 [RC43 → OQ22]
- 확인 RC44 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#담당자를 띄울 때마다 — 세션 명령에 `--model` 만 있고 `--effort` 는 없다(이 작업 트리의 판 — main 은 모델 설정 일로 바뀌었을 수 있다) [RC44 → OQ22]
- 확인 RC45 — 확인 — origin/main:shared/settings/model_tier.py#tier — stdout `<모델> <강도>` · stderr 값의 출처 · rc 0 | 3 | 2 [RC45 → OQ22]
- 확인 RC46 — 확인 — origin/main:shared/settings/model_tier.py#codex-profile — rc 0 | 1 | 3. 설정값만 내고 실제로 돈 값을 읽는 코드는 없다 [RC46 → OQ22]
- 확인 RC47 — 확인 — origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#§9 대시보드에 넘길 것 — 실제로 돈 값의 출처 후보로 적힌 것은 Claude Code mod 의 응답 결과 하나다 [RC47 → OQ22]
- 확인 RC48 — 확인 — origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#Handoff Context — 「실제로 돈 모델 · 추론 강도를 출력으로 확인한다」 고만 적고 어느 출력인지는 적지 않는다 [RC48 → OQ22]
- 확인 RC49 — 확인 — origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#Non-goals — 하니스가 바꾼 값은 막지 않고 「대시보드의 「실제로 돈 값」 으로 보인다」 [RC49 → OQ22]

조사 19(리뷰 넷의 배경 꼴)의 RC1–RC13:

- 확인 RC50 — 확인 — shared/docreview/scripts/docreview_ask.py#gate_file_text — 전문 파일은 머리 한 줄 + 고정 제목 구역 둘(`## 지금 게이트 글` · `## 이 라운드의 지적 원문`) [RC50 → OQ17]
- 확인 RC51 — 확인 — shared/docreview/scripts/docreview_ask.py#_ORIGINAL_FIELDS — 지적마다 그대로 두면 · 고치면 · 근거 · 자리 넷으로 칸이 갈린다. 정할 것 · 추천 · 위험이라는 이름의 칸은 없다 [RC51 → OQ17]
- 확인 RC52 — 확인 — shared/docreview/scripts/docreview_state.py#_rg_decide — 게이트 글의 결정 항목도 같은 라벨 줄(+ 대안)이고, render_gate 는 「기계가 읽는 것은 `gate` JSON 이고 이 글이 아니다」 라고 적는다 [RC52 → OQ17]
- 확인 RC53 — 확인 — shared/docreview/scripts/docreview_state.py#cmd_gate_file — 라운드마다 리뷰 원장 폴더의 `gate-r<n>.md` 로 쓴다 [RC53 → OQ17]
- 확인 RC54 — 확인 — shared/docreview/scripts/docreview_ask.py#render_material — 질문 재료는 고정 라벨 줄(본문 · 상태 · 전문 · 선택지 · 고치면 · 그대로 두면 · 덧줄 · 고정 얻음 · 고정 설명)이다 [RC54 → OQ17]
- 확인 RC55 — 확인 — shared/docreview/references/reviewing-document.md#질문은 질문 창만 보고 고를 수 있게 — 본문 · 상태 · 덧줄 · 전문 줄을 엔진이 낸 글자 그대로. 기타 칸에 「전문」 을 쓰면 그 파일 글을 보인다. proceed-gate.md 에 「전문: <경로>」 한 줄 [RC55 → OQ17]
- 확인 RC56 — 확인 — shared/tests/test_ask_recommendation.sh#guards — 고정하는 것은 질문의 추천 표시뿐이다. 배경의 구조는 고정하지 않는다 [RC56 → OQ17]
- 확인 RC57 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#사람 자리 — 하위는 쉬운 요약(무엇을 정하나 · 고르면 무엇이 달라지나 · 배경)과 원문 둘을 돌려보내고, 옮김 기록 `relay-<번호>.md` 가 남는다. 정할 것 · 추천 · 근거 · 위험을 가르는 고정 칸은 없다 [RC57 → OQ17]
- 확인 RC58 — 확인 — plugins/spec-distill/agents/relay-checker.md#relay_files — 옮김 기록은 모델(대조 agent)이 읽는 대상이고 프로그램이 파싱하지 않는다 [RC58 → OQ17]
- 확인 RC59 — 확인 — plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md#형식 — `result.md` 는 고정 제목 구역(판정 · 범위 · 지적 · 고칠 목록 등)이고, 지휘자의 머지 앞 리뷰가 그 이름으로 읽는다고 그 문서가 적는다 [RC59 → OQ17]
- 확인 RC60 — 미확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#머지 앞 리뷰 상태 — 상태 파일을 `qg_review_state.py` 로만 다루고 원본이 보관 폴더의 `result.md` · `findings-pre-merge.yaml` 이라는 것은 맞다. 「…(전문: <보관 폴더 이름>의 지적 목록)」 문장은 본체가 그 파일에서 찾지 못했다 [RC60 → OQ17]
- 확인 RC61 — 확인 — plugins/spec-distill/references/conducting-step-5.md#승인 기록 다시 보이기 — 머지 전 확인 글은 지휘자가 지휘 기록 · 옮김 기록에서 모아 보이는 글이고, 그 글 자체를 파일로 쓰는 규칙은 없다 [RC61 → OQ17]
- 확인 RC62 — 확인 — docs/superpowers/intent/2026-12-05-artifact-dashboard-intent.md#레포 현황은 framing 단계에서 — 「질문 밖 배경은 전문이라 부르는 md 파일의 경로 한 줄로 가며」 는 seed 가 직접 확인하지 않았다고 밝힌 보고이고, RC50–RC61 로 보면 문서 리뷰에만 맞다. 나머지 셋(옮긴 질문 · 코드 리뷰 · 승인과 머지)에는 같은 장치가 없다 [RC62 → OQ17]

조사 20(태스크 단위의 진행)의 RC1–RC9:

- 확인 RC63 — 확인 — docs/superpowers/plans/2026-11-20-conductor-state-branch-plan2.md#Task 1: 다시 확인 — 계획의 태스크는 `### Task N` 제목 아래 `- [ ] **Step M: …**` 체크박스다. 계획 파일은 139개가 git 에 있다 [RC63 → OQ13]
- 확인 RC64 — 확인 — plugins/spec-distill/scripts/roadmap_model.py#impl_done — `## 구현 대조 — <계획 경로>` 제목이 있는지만 본다. 계획 단위의 완료 표지다 [RC64 → OQ13]
- 확인 RC65 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#progress — 구현 단계는 계획 수 대비 구현 대조 절 수로 센다. 태스크 체크박스는 세지 않는다(커밋 꼬리말로 「구현 중」 을 가르는 부분은 본체가 읽은 범위 밖이다) [RC65 → OQ13]
- 확인 RC66 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#TASK_STATUS — `--json` 의 블록은 에픽 단위이고 `task_status` 는 에픽 단계를 pending · in_progress · completed 로 접은 값이다. 태스크 단위 칸은 없다 [RC66 → OQ13]
- 확인 RC67 — 확인 — plugins/spec-distill/CHANGELOG.md#.superpowers/sdd — 「`.superpowers/sdd/` 는 `.gitignore` 가 `*` 라 프로젝트 종료 시 사라진다.」 는 문장이 있다(폴더는 이 작업 트리에 없어 직접 보지 못했다) [RC67 → OQ13]
- 확인 RC68 — 확인 — docs/superpowers/specs/2026-11-22-session-workers-design.md#시험 기록 — sdd-mirror 는 사용자 홈의 레포 밖 폴더다 [RC68 → OQ18]
- 확인 RC69 — 확인 — docs/superpowers/specs/2026-11-22-session-workers-design.md#일과 결과는 파일로 — 담당자는 결과 파일을 쓰고 리더에게 `hc send` 로 「끝 · 물음 · 막힘 · 중간 — <경로>」 한 줄만 보낸다. 태스크 단위 진행 알림은 없다 [RC69 → OQ13]
- 확인 RC70 — 확인 — docs/superpowers/specs/2026-11-22-session-workers-design.md#team 형식 — 보고는 과제 폴더 `results/` 의 결과 파일 줄이고 수용 기준마다 `AC<번호>: 구현됨 | 미룸 | 빠짐` 줄을 쓴다(그 파일이 git 에 실리는지는 확인하지 못했다) [RC70 → OQ13]
- 확인 RC71 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#NOTICE — 「번호 기록은 기계 상태라 이 기계에만 있다」. 단계는 git 트리만 읽어 푸시된 것은 다른 기계에서도 같게 계산된다 [RC71 → OQ18]

조사 16(실제로 돈 모델 · 추론 강도를 읽는 길)의 웹 주장:

- 웹 확인 — 확인 — https://code.claude.com/docs/en/plugins/mods/events.md — 「`result.usage` holds the token counts the Claude API reports for a request, plus the `model` that answered」 · 「The hook runs for subagents' requests too, so check `e.agentId`」 [→ OQ22]
- 웹 확인 — 확인 — https://raw.githubusercontent.com/anthropics/claude-code/main/mods/types/claude-code.d.ts — 「The model that answered, as the step's `usage.model` has it.」 · 「The effort it carried; absent where none was sent.」 · 「What a request carries may be less: a model caps it, or takes none (`lastRequest`).」 [→ OQ22]
- 웹 확인 — 확인 — https://code.claude.com/docs/en/sessions.md — 「The entry format is internal to Claude Code and changes between versions, so scripts that parse these files directly can break on any release.」 [→ OQ22]
- 웹 확인 — 확인 — https://code.claude.com/docs/en/hooks.md — 공통 입력 `effort` 는 「including a skill's, subagent's, or `ultrathink` level」 · 「If the model doesn't support your level, `level` is the level that ran.」 · 「Only `SessionStart` hooks can receive a `model` field, and Claude Code doesn't always include it.」 · 「use a PostModelSwitch hook to follow the model as it changes during a session」 [→ OQ22]
- 웹 확인 — 확인 — https://code.claude.com/docs/en/statusline.md — `effort.level` 은 세션에 정한 수준이고 「not one that a skill, a subagent, or `ultrathink` set」 [→ OQ22]
- 확인 못 함 — 헤드리스 결과의 모델별 사용량(modelUsage) · Agent SDK 메시지의 model · effort 칸 · 대체 모델과 빠른 모드의 동작(model-config · fast-mode) · mod 의 훅이 Team · Enterprise 로그인 세션에서 관리자가 설치한 mod 가 아니면 돌지 않는다는 것(v2.1.328+). 본체가 다시 읽지 않았다 [→ OQ22]

조사 17(다른 머신의 파일 읽기)의 웹 주장:

- 웹 확인 — 확인 — herdr 설치본 herdr.d.ts(이 기계) — 「Reads UTF-8 text (up to 1 MiB), or null if absent.」 · 「`on`: from that machine (a space's `machine`).」 · `readTextFile(path, options?: { on?: string | null })` [→ OQ7]
- 웹 확인 — 확인 — herdr 설치본 AGENTS.md(이 기계) — 「`exec(cmd, args, { cwd, on, timeout })` … `on: space.machine` runs there, omitted means local」 · 「defaults to 30,000 and is capped at 600,000 (10 minutes)」 · 「`writeTextFile(path, text, expected)` (here only)」 · 「`watchFolder(dir)` (here only; poll a remote space's folder)」 [→ OQ7]
- 확인 못 함 — herdr-core 의 machines 문서 원문(끊겼을 때 다시 잇는 간격) · security 문서 · 갤러리에서 여러 머신을 다룬다는 mod 들이 실제로 이 길을 쓰는지(설명만 읽었다) · mod 코드가 어느 머신에서 도는지의 직접 서술 [→ OQ7]

본체 직접(빈 곳: Claude Code 가 OSC 7501 을 제품 기능으로 내는가):

- 웹 확인 — 확인 — https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md — 2.1.295 「Added Program Status Protocol (OSC 7501) support: terminals that implement it can show whether Claude Code is working, waiting on you, or done」 · 2.1.326 에 같은 규격의 수정 셋(「background commands, monitors and MCP tasks are listed, and a session waiting on them shows as working instead of done」 등). 이 기계의 Claude Code 는 2.1.337. 조사 8 의 「2.1.295 부터 지원」 이 맞고 조사 14 의 「시제품 구현」 은 낡은 서술이다 [→ OQ13]
- 웹 확인 — 확인 — `hc schema`(hc 0.1.23, 이 기계) — Status: 「One 7501 record. Words are the program's own; nothing is translated.」 · kind: 「permission, question or auth (blocked only, when the program said).」 · 「Other 7501 records by id (programs reporting on several things).」 [→ OQ13]

## R7

### 지금 이해

(경로 a · 외부 근거 처분) 포화 판정 1 이 「아직」 을 내고 빈 곳 여섯을 짚어, 조사 다섯을 함께 띄우고(묶음 8 — 서로 기대지 않는 빈 곳이라 함께 띄웠다) 하나는 본체가 직접 봤다. 결정을 뒤집은 것은 없고, 열린 질문의 근거가 바뀌었다.

[spec-distill] 포화 판정 1/5: 아직 — 빈 곳 6개, 다음: 실제로 돈 모델 · 추론 강도를 문서에 있는 길로 읽을 수 있는지 · 조사 호출 11/60

- 실제로 돈 모델(OQ22): 문서가 「답한 모델」 이라고 적은 자리는 Claude Code mod 의 요청 사건(하위 agent 포함)이다. 훅은 추론 강도를 주고 모델은 세션 시작과 모델 전환 훅으로만 따라간다. 세션 기록 파일은 내부 형식이라 읽지 말라고 문서가 적는다 — 옆 세션이 후보로 든 길이다. 레포에는 넘긴 값을 적는 곳도 실제 값을 읽는 코드도 없다(RC41–RC49).
- 리뷰 배경(OQ17): 사용자가 든 꼴(정할 것 · 추천 · 근거 · 위험)과 가장 가까운 것은 문서 리뷰의 지적 원문(요약 · 고치면 · 그대로 두면 · 근거 · 자리)이다. 나머지 셋은 꼴이 제각각이다(RC50–RC62). seed 의 「질문 밖 배경은 전문 md 경로 한 줄」 은 문서 리뷰에만 맞다(RC62 — seed 가 직접 확인하지 않았다고 밝힌 문장이다).
- 태스크 단위(OQ13 · OQ18): 기계가 읽는 태스크 단위 진행은 없다. 상태 명령은 에픽까지이고, 계획의 체크박스는 아무도 읽지 않으며, 구현 실행 기록은 git 밖이다(RC63–RC71).
- 다른 머신(OQ7 · OQ5): herdr mod 는 머신을 골라 파일을 읽고(1 MiB 까지) 명령을 돌린다(30초 기본 · 10분 상한). 쓰기와 폴더 감시는 이 기계에서만 된다.
- 에이전트 상태(OQ13): Claude Code 는 2.1.295 부터 OSC 7501 을 제품 기능으로 내고, hc 는 그 기록을 번역 없이 넘긴다.

→ open_questions 재개방: 빈 곳 조사가 열린 결정 여섯의 근거를 바꿨다 · internal_research 재개방: 새 레포 주장 RC39–RC71

조사 호출 16/60 · 이 라운드 본체 직접 1
사실로 보고 직접 답한 질문 1개 — Claude Code 가 OSC 7501 을 제품 기능으로 내는가 · 낸다(변경 기록 2.1.295)
밀린 질문 0개
줄인 사실 0개

### 다음 결정

OQ23: 빈 곳 조사에서 확인한 사실을 결과물에 어떻게 실을까 · 추천: 열린 질문마다 근거로 싣는다
OQ24: seed 의 전제 「질문 밖 배경은 전문 md 경로 한 줄」 을 어떻게 할까 · 추천: 바로잡아 싣는다

### 질문

(경로 a · 외부 근거 처분)

OQ23 — 추가 조사에서 확인한 사실 넷을 결과물에 어떻게 실을까요? ① 실제로 돈 모델은 Claude Code mod 의 요청 사건에서 읽을 수 있고 세션 기록 파일은 읽지 말라고 문서가 적는다 ② 태스크 단위 진행을 기계가 읽는 자리는 지금 없다 ③ herdr mod 는 다른 머신의 파일을 읽을 수 있다 ④ Claude Code 는 상태 규격을 제품 기능으로 낸다.

- 「열린 질문마다 근거로 싣는다 (권장)」 — 얻음: 넷을 해당 열린 질문 아래 확인한 사실로 싣고 결론은 설계에서 함께 낸다 · 내줌: 설계가 이 사실들을 다시 읽고 판단해야 한다
- 「이 사실로 지금 좁힌다」 — 얻음: 실제 값 읽는 자리와 태스크 카드 여부를 지금 정해 설계 범위가 준다 · 내줌: 화면을 놓고 보기 전에 정해 뒤에 뒤집힐 수 있다

OQ24 — 처음 요청 정리에 「리뷰 질문 밖의 배경은 전문 파일 경로 한 줄로 간다」 고 실렸는데, 확인해 보니 문서 리뷰에만 맞고 나머지 셋(옮긴 질문 · 코드 리뷰 · 승인과 머지)은 꼴이 제각각입니다. 어떻게 할까요?

- 「바로잡아 싣는다 (권장)」 — 얻음: 결과물에 원래 문장 · 바로잡은 문장 · 근거를 함께 싣고, 리뷰 넷의 지금 꼴을 따로 적는다 · 내줌: 리뷰 배경 일이 「있는 전문을 보이기」 보다 커진다 — 셋은 꼴부터 정해야 한다
- 「문서 리뷰만 범위로 좁힌다」 — 얻음: 이미 칸이 갈린 한 곳만 다뤄 일이 작다 · 내줌: 처음에 정하신 「리뷰 넷 전부」 에서 셋이 빠진다

### 답

→ S24 (OQ23)
→ S25 (OQ24 — 리뷰 넷 전부가 범위로 남는다. 결과물에 원래 문장 · 바로잡은 문장 · 근거를 싣는다)

→ open_questions 다시 닫음: S24 · internal_research 다시 닫음: S24 · S25

## R8

### 지금 이해

(반복 감지) 포화 판정 2 가 「아직」 을 냈다. 최근 두 묶음(7 · 8)이 모두 결정의 근거를 바꾸거나 결정을 열었기 때문이다.

[spec-distill] 포화 판정 2/5: 아직 — 빈 곳 7개, 다음: 조사 21 이 「확인 못 함」 으로 둔 OQ22 주장 셋을 1차 자료로 본다 · 조사 호출 16/60

빈 곳 일곱(판정자 원문의 요지):

1. (OQ22 · OQ7 · orchestrator) 「확인 못 함」 으로 둔 셋 — 회사 계정(Team · Enterprise) 세션에서 관리자가 설치하지 않은 mod 의 훅이 돌지 않는가 · 헤드리스 결과의 모델별 사용량이 하위 agent 까지 싣는가 · mod 타입 선언 뒷부분
2. (OQ22 · OQ7 · open-researcher) mod 없이 플러그인 훅만으로 실제 모델을 따라갈 수 있는가 — 반복(판정 1 의 첫째 빈 곳과 결정 집합 · 장치가 같다)
3. (OQ13 · OQ18 · orchestrator) hc 가 터미널 하나 아래 여러 상태 기록(하위 agent · 배경 작업)을 싣는가
4. (OQ17 · repo-researcher) 리뷰 배경의 남은 미확인(RC60 의 문장 · 못 연 파일 넷) — 반복(판정 1 의 넷째)
5. (OQ22 · repo-researcher) main 판의 지휘 지침과 모델 설정 설계문서 뒷부분 — 반복(판정 1 의 둘째)
6. (OQ13 · OQ18 · open-researcher) 태스크 단위 진행을 읽을 레포 밖 원천
7. (OQ7 · OQ5 · open-researcher) 다른 머신 파일을 읽는 갤러리 mod 의 실제 코드 — 반복(판정 1 의 여섯째)

같은 빈 곳이 넷이라 본체가 혼자 다시 돌리지 않고 사용자에게 묻는다.

판정자의 표시와 본체의 기록이 다른 곳: 조사 15 는 본체 `changed: [OQ13]` · 판정자 `[OQ13, OQ20]` / 조사 19 는 본체 `opened: []` · 판정자 「OQ24 를 열었다」 / 조사 21 은 본체 `changed: [OQ13]`, `opened: []` · 판정자 `[OQ13, OQ17, OQ22, OQ7]`, 「OQ23 을 열었다」. 멈춤은 판정자의 것을 따른다.

조사 호출 16/60 · 이 라운드 본체 직접 0
사실로 보고 직접 답한 질문 0개
밀린 질문 0개
줄인 사실 0개

### 다음 결정

OQ25: 되풀이된 빈 곳을 어떻게 할까 · 추천: 포화로 보고 종료

### 질문

(반복 감지 — `references/saturation.md`) 판정자가 두 번째도 「아직」 을 냈고 빈 곳 일곱 가운데 넷이 앞 판정과 같은 자리입니다(실제 모델을 훅만으로 따라갈 수 있는가 · 리뷰 배경의 남은 미확인 · main 판 문서 확인 · 다른 머신을 읽는 mod 의 실제 코드). 어떻게 할까요?

- 「포화로 보고 종료 (권장)」 — 얻음: 여기까지를 충분하다고 보고 결과물을 쓴다. 빈 곳 일곱은 「설계에서 확인할 것」 으로 싣는다 — 남은 열린 질문은 모두 설계에서 함께 정하기로 한 것이다 · 내줌: 일곱이 확인 안 된 채 설계가 시작한다 — 회사 계정 세션에서 mod 훅이 돌지 않는다는 것이 맞으면 실제 모델을 읽는 후보 하나가 설계 중에 닫힌다
- 「한 번 더 조사」 — 얻음: 빈 곳 일곱을 조사하고 판정을 다시 받는다 · 내줌: 조사 대여섯 번과 판정 한 번이 더 돌고, 새 사실이 나올 때마다 판정이 다시 「아직」 이 될 수 있다
- 「컨텍스트 쌓기 종료」 — 얻음: 충분하다고 보지는 않되 여기서 끝내고 결과물을 쓴다 · 내줌: 기록에 「마지막 판정 아직」 으로 남는다

### 답

→ S26 (OQ25 — 빈 곳 일곱은 결과물에 「설계에서 확인할 것」 으로 싣는다)

## 분해 판단

- 따로 승인할 수 있는 덩어리 5
- 파일 영역 4(+새 자리 1)
- 사용자 원문 갈래 5

권고: 나누는 게 좋아 보인다.

### 답

→ S27

## 분해안

| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 큰 그림과 현황 화면(칸반) · 산출물 | 묶음 | 흩어진 병렬 작업의 현황을 한 자리에서 따라가게 한다 — 큰 그림(화면 자리 · 지을 바탕 · 이을 단위)을 사용자와 먼저 잡고 가장 얇은 현황 화면을 끝까지 돌린다 | 한다 화면 자리 · 지을 바탕 · 칸반의 카드와 칸을 설계에서 사용자와 정하기, 에픽 단계를 보이는 현황 화면과 산출물(로드맵 · 설계 · 계획) 보기, 구조 그림 · 아키텍처가 올 자리 만들기, 문서의 목표 · 하지 않는 것 · 기준을 읽어 보이기, 세션마다 실제로 돈 모델 · 추론 강도 보이기, team 형식 로드맵을 보드 · 간트 · 흐름 · 방향에 보이기(#450) / 안 한다 herdr 대체 경로 걷어 내기, 리뷰 배경, 도표 요구 넣기와 문서 약속 바꾸기(E3), 설정한 모델 · 추론 강도와 견주기(E5) | 없음 | feature/status-board-skeleton, feature/lookout-screen-shell, feature/lookout-roadmap-views, feature/lookout-team-roadmaps | plugins/spec-distill/scripts/roadmap_status.py, plugins/spec-distill/scripts/control_plane.py, plugins/spec-distill/scripts/gh_repo.py, plugins/spec-distill/scripts/workflow_superpowers.py, plugins/spec-distill/dependencies.md, plugins/spec-distill/README.md, plugins/spec-distill/scripts/lookout_collect.py, plugins/spec-distill/scripts/lookout_doc.py, plugins/spec-distill/scripts/lookout_epics.py, plugins/spec-distill/scripts/lookout_github.py, plugins/spec-distill/scripts/lookout_sessions.py, plugins/spec-distill/scripts/lookout_install.py, plugins/spec-distill/herdr/lookout/, plugins/spec-distill/skills/lookout-open/, shared/settings/repo_defaults.py, shared/entry/check_invocation_surface.py | C1 · C2 · C3 · C5 · C7 · C8 · D11 · D12 · D13 · D14 · D16 · D18 · D20 · D21 · D22 · D23 · D26 · D27 · D28 · D30 · D31 · D33 · D37 · D38 · D39 · OQ1 · OQ3 · OQ5 · OQ6 · OQ7 · OQ8 · OQ9 · OQ10 · OQ13 · OQ15 · OQ16 · OQ18 · OQ19 · OQ20 · OQ21 · OQ23 · OQ25 · RC4 · RC6 · RC7 · RC8 · RC9 · RC10 · RC11 · RC15 · RC17 · RC18 · RC28 · RC34 · RC35 · RC36 · RC37 · RC63 · RC64 · RC65 · RC66 · RC67 · RC68 · RC69 · RC70 · RC71 · K1 · K2 · K3 · K4 · K9 · K10 · K11 · K12 · K13 · K14 · K15 · ST1 · S1 · S2 · S3 · S4 · S6 · S7 · S8 · S9 · S13 · S17 · S18 · S21 · S22 · S23 · S24 · S26 · S27 · S28 · S35 · «acp» · «azure-state-categories» · «cc-agent-tree» · «cc-changelog» · «cc-flightdeck» · «cc-mermaid-preview» · «cc-mission-control» · «cc-mods-examples» · «cc-mods-interface» · «cc-mods-overview» · «cc-mods-reference» · «diagram-design-readme» · «gfm-task-list» · «hc-local» · «herdr-agent-board-jacob» · «herdr-agent-board-jameson» · «herdr-agents-md» · «herdr-app-readme» · «herdr-board-example» · «herdr-cockpit» · «herdr-control-tower» · «herdr-core» · «herdr-crew-board» · «herdr-dts-local» · «herdr-dynamic-board» · «herdr-faq» · «herdr-file-preview» · «herdr-herdboard» · «herdr-kanban-dougcunha» · «herdr-markdown-browser» · «herdr-markdown-panel» · «herdr-markdown-reader» · «herdr-md» · «herdr-mission-control» · «herdr-mods-gallery» · «herdr-openspec» · «herdr-sdd-focused» · «herdr-tasks» · «herdr-triage» · «herdr-xo-board» · «jira-flag» · «jira-status-category» · «kanban-guide» · «orca» · «osc7501» · «paseo» · «vibe-kanban» | 없음 | 정해진 화면 자리 · 지을 바탕 · 단위(카드와 칸), herdr 앱이 필요한지, hc 가 하위 agent 상태를 싣는지 확인한 결과, 화면이 자료를 읽는 길, 함께 보는 목록 때문에 바꿀 문서 약속 넷(로드맵 문서의 목표 절 · 항목마다 짧은 이름 · 구조 그림과 그 원본 글 · 기준별 확인 상태)과 방향 목록의 빈 칸 여섯(스펙의 하는 것 · 위험, 묶음의 끝났다고 보는 기준 · 정한 것과 까닭, 로드맵의 하는 것 · 끝났다고 보는 기준), 세션의 실제 모델 · 추론 강도를 읽는 길 |
| E2 | herdr 필수화와 설치 안내 | 묶음 | devbrew 전체가 herdr 를 전제로 한 길 하나로 돌게 한다 — herdr 없이 도는 대체 경로를 걷어 내고 herdr 없는 소비자는 진입에서 멈춰 안내한다 | 한다 진입에서 hc 설치와 herdr 터미널 안인지 확인하고 멈춰 안내하기, 하위 agent 로 가는 대체 경로와 그것을 고정한 문서 · 테스트 걷어 내기, herdr 쪽으로 옮길 것 옮기기, herdr 앱을 필수로 할지 E1 결과에 맞춰 정하기 / 안 한다 리뷰어를 세션으로 옮길지 정하기(E4), 화면 만들기 | E1 | feature/herdr-required-entry, feature/herdr-worker-cleanup | plugins/spec-distill/dependencies.md, plugins/spec-distill/references/conductor-dispatch.md, plugins/spec-distill/references/conducting-step-4.md, plugins/spec-distill/skills/epic-conductor/SKILL.md, plugins/spec-distill/skills/epic-conductor/references/qg-review.md, plugins/spec-distill/scripts/conductor_note.py, plugins/spec-distill/scripts/qg_review_state.py, plugins/spec-distill/README.md, shared/deps/check_deps.py, plugins/spec-distill/references/conducting.md, plugins/spec-distill/references/conducting-manual.md, plugins/spec-distill/references/conducting-resume.md, plugins/spec-distill/references/conducting-team.md, plugins/spec-distill/references/conducting-step-1.md, plugins/spec-distill/references/conducting-step-3.md, plugins/spec-distill/references/conducting-step-5.md, plugins/spec-distill/references/conducting-step-6.md, plugins/spec-distill/skills/epic-conductor/references/merge-prep.md, plugins/spec-distill/scripts/merge_prep.py, plugins/spec-distill/scripts/conductor_sync.py, plugins/quality-gates/dependencies.md, plugins/quality-gates/README.md, plugins/project-init/dependencies.md, plugins/project-init/README.md, shared/README.md, README.md, tools/plugin-evals/ | C1 · C2 · C3 · C4 · C5 · C7 · D16 · D17 · D18 · D20 · D21 · D22 · D30 · D32 · D33 · D36 · OQ7 · OQ11 · OQ12 · RC1 · RC2 · RC3 · RC5 · RC15 · RC20 · RC21 · RC22 · RC30 · RC31 · RC32 · RC36 · RC37 · RC38 · K1 · K5 · K9 · K14 · S1 · S11 · S12 · S13 · S34 · «cc-flightdeck» · «cc-mission-control» · «cc-mods-examples» · «cc-mods-interface» · «cc-mods-overview» · «cc-mods-reference» · «herdr-agents-md» · «herdr-app-readme» · «herdr-dts-local» · «herdr-dynamic-board» | E1 의 화면 자리와 herdr 앱이 필요한지 | herdr 가 늘 있다는 전제(진입 확인의 조건과 안내 글), 걷어 낸 대체 경로 목록 |
| E3 | 도표와 같은 이해 | 묶음 | 설계문서와 로드맵을 사용자가 보는 것과 에이전트가 이해하는 것이 같게 한다 — 도표를 필수로 요구하고, 에이전트가 읽는 지침을 사용자가 화면에서 본다 | 한다 설계문서 리뷰 프로필과 로드맵 템플릿에 도표 요구 넣기(diagram-design 기본 · 그 HTML 은 원본), 같은 이해를 만드는 길과 로드맵에 더 보일 것을 사용자와 정하기, 화면에 싣는 그림의 꼴 정하기, 에이전트가 읽는 지침을 현황 화면에서 보기(Claude Code 가 싣는 CLAUDE.md · 규칙 · 메모리 · skill · 서브에이전트 정의, 팀 파일 HANDBOOK · RULES · REVIEW · 역할 문서 · INTENT · 시작 묶음, devbrew 가 소비자에게 공통으로 싣는 지침), 세션이 실제로 읽은 지침을 Claude Code 의 설정 훅 기록으로 보이기(CLAUDE.md · 규칙은 InstructionsLoaded, skill 과 서브에이전트에 넘긴 지시는 이름만) / 안 한다 글을 도표로 대체하기, 리뷰 배경의 도표(E4) | E2 | feature/diagram-required-docs | plugins/spec-distill/references/docreview-profiles/design-doc.md, plugins/spec-distill/templates/roadmap-template.md | C1 · C3 · C5 · C7 · D18 · D19 · D20 · D21 · D22 · D25 · D30 · D33 · D34 · OQ14 · OQ18 · RC8 · RC12 · RC16 · RC68 · RC71 · K13 · S1 · S13 · S14 · S15 · S16 · S20 · S30 · «cc-mermaid-preview» · «diagram-design-readme» · «herdr-file-preview» · «herdr-md» | E1 의 화면 자리와 화면이 자료를 읽는 길 · 함께 보는 목록 때문에 바꿀 문서 약속 다섯(넷에 「받는 것 · 넘기는 것을 화면이 읽기 좋은 꼴로」 를 더함 — E1 설계의 미룸 표)과 방향 목록의 빈 칸 여섯 | 도표 요구의 글, 도표 원본과 내보낸 그림을 두는 자리 규칙 |
| E4 | 리뷰 배경과 리뷰어가 herdr 에서 보이게 하기 | 묶음 | 리뷰 넷에서 사용자가 상황을 이해하고 고를 수 있게 배경의 핵심을 보이고, 리뷰어가 도는 것이 herdr 에서 보이게 한다 | 한다 리뷰 넷(문서 리뷰 · 옮긴 질문 · 코드 리뷰 · 승인과 머지)의 배경을 핵심으로 보이는 꼴과 자리를 사용자와 정해 만들기, 리뷰어를 세션으로 옮길지 확인 뒤 사용자와 정하기(품질 게이트 담당자도 함께), 질문 카드 하나를 A2UI 로 그려 Lookout 과 공식 웹 화면에 나란히 견주는 시험(둘째 PR), codex 리뷰 창이 herdr 화면에 보이지 않는 문제(이슈 #604)를 실제로 띄워 확인하고 고치기 / 안 한다 열린 이슈 정리 로드맵의 E2(문서 리뷰의 허가 절차 걷기)가 머지되기 전에 구현을 시작하기, codex 창을 부모 없이 띄우기로 한 결정을 사용자에게 묻지 않고 바꾸기, 전문을 그대로 보이기, 패널에서 답 받기를 조사 없이 정하기 | E3 | feature/review-background-view, feature/a2ui-question-card | shared/docreview/scripts/docreview_ask.py, shared/docreview/scripts/docreview_state.py, shared/docreview/references/reviewing-document.md, plugins/spec-distill/references/conducting-step-5.md, plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md, shared/codex/codex_review.py | C1 · C3 · C5 · C6 · C7 · C9 · D15 · D18 · D20 · D21 · D22 · D24 · D25 · D29 · D30 · D33 · OQ2 · OQ17 · OQ24 · RC2 · RC13 · RC14 · RC19 · RC23 · RC24 · RC25 · RC29 · RC33 · RC50 · RC51 · RC52 · RC53 · RC54 · RC55 · RC56 · RC57 · RC58 · RC59 · RC60 · RC61 · RC62 · K3 · K6 · K7 · S1 · S10 · S13 · S19 · S20 · S25 · S29 · S31 · S33 · S36 · «cc-better-ask-picker» · «cc-cli-reference» · «cc-mods-examples» · «cc-sub-agents» · «herdr-herdboard» | E1 의 화면 자리와 hc 가 하위 agent 상태를 싣는지 확인한 결과, E2 의 herdr 전제, E3 의 도표 규칙 | 리뷰 배경을 싣는 자료의 꼴, 리뷰어가 어디서 도는지(세션 또는 하위 agent) |
| E5 | 모델 · 추론 강도 표시 | 묶음 | 자리마다 설정한 모델 · 추론 강도와 실제로 돈 값을 함께 보이고 다르면 표시한다 | 한다 띄울 때 정한 값과 실제로 돈 값을 이미 있는 기록에서 읽기, 두 값을 현황 화면에 함께 보이기 / 안 한다 열린 이슈 정리 로드맵의 E7(Lookout 의 원격 레포와 태스크 진행)이 머지되기 전에 구현을 시작하기, 넘긴 값을 따로 기록하기, 모델 설정 자체를 바꾸기(옆 일 — main 에 머지됨), 하니스가 바꾼 값을 막기 | E4 | feature/model-effort-display | plugins/spec-distill/scripts/lookout_launch.py, plugins/spec-distill/scripts/lookout_subwork.py, plugins/spec-distill/scripts/lookout_compare.py, plugins/spec-distill/scripts/lookout_sessions.py, plugins/spec-distill/scripts/lookout_collect.py, plugins/spec-distill/herdr/lookout/, plugins/spec-distill/dependencies.md, plugins/spec-distill/README.md, shared/settings/repo_defaults.py, shared/settings/model_tier.py | C1 · C3 · C5 · C7 · D10 · D18 · D20 · D21 · D22 · D30 · D33 · D35 · OQ4 · OQ22 · RC26 · RC27 · RC37 · RC39 · RC40 · RC41 · RC42 · RC43 · RC44 · RC45 · RC46 · RC47 · RC48 · RC49 · K8 · S1 · S5 · S13 · S32 · «cc-agent-tree» · «cc-hooks» · «cc-mods-events» · «cc-mods-types» · «cc-open-effort» · «cc-sessions» · «cc-statusline» · «model-routing-session» · «research-report-unverified» | E1 의 현황 화면과 화면이 자료를 읽는 길 · 세션의 실제 모델 · 추론 강도를 읽는 길, E4 의 리뷰어가 어디서 도는지 | 없음 |

고친 횟수: 0

승인: 「승인 (권장)」

- 근거 E1: plugins/spec-distill/scripts/roadmap_status.py(에픽 단계 JSON — 블록이 에픽 단위, 73행 task_status · RC6 · RC34 · RC66) · plugins/spec-distill/scripts/control_plane.py(한 화면 지도 · RC7). 새 화면 코드가 놓일 자리는 화면 자리와 지을 바탕이 정해져야 알 수 있어 예약에 없다.
- 근거 E2: plugins/spec-distill/dependencies.md 34행(「herdr-core(`hc`) — 권장 … 없을 때는 하위 agent 길」 · RC1 · RC31 · RC38) · plugins/spec-distill/references/conductor-dispatch.md 17행(「둘 중 하나라도 없으면 하위 agent 길 … 설치를 요구하거나 멈추지 않는다」 · RC2 · RC20) · 그 낱말이 있는 파일 여덟과 고정하는 테스트 아홉(git grep) · shared/deps/check_deps.py(네 플러그인이 링크로 싣는 진입 의존 확인).
- 근거 E3: plugins/spec-distill/references/docreview-profiles/design-doc.md(도표류 낱말 0줄 · RC12) · plugins/spec-distill/templates/roadmap-template.md(roadmap_render.py 31행이 읽는 템플릿).
- 근거 E4: shared/docreview/scripts/docreview_ask.py 182행 render_material(질문 재료 · RC50 · RC51 · RC54) · shared/docreview/scripts/docreview_state.py 2524행 render_gate(전문 파일 · RC14 · RC52 · RC53) · plugins/spec-distill/references/conducting-step-5.md(RC61) · plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md(RC59).
- 근거 E5: plugins/spec-distill/references/conductor-dispatch.md 23행 · 91행(세션 명령에 `--model` 만 · RC44) · conductor_ledger.py(RC43) · session_record.py(RC42) · origin/main 의 shared/settings/model_tier.py(RC40 · RC45 · RC46 — 이 작업 트리에는 아직 없다).
- 연결 없는 번호는 E1 에 뒀다: RC17 · RC18

## 생성 기록

- docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md
- docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E2.md
- docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md
- docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E4.md
- docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E5.md
- docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md
