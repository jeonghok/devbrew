---
type: context-state
seed: docs/superpowers/intent/2026-11-29-obvious-tradeoff-text-intent.md
session_id: ad402c39-0dcd-42eb-a469-247de03db140
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "S1 — 사용자 원문 「얻음 잃음에 대한 내용이 너무 자명한게 나오는 경우가 많음 …」 · S11 「글이 좀 많기도 하고」 · S13 「원문 그대로 보는 방향은 맞지 않아」 · S15 「볼거도 이제 많아져서 이거 다 보기에도 부하가 크고」", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "S19 — 바깥 선례와 맹점 조사에서 나온 위험 넷을 설계 조건으로 받아들임 · S5 · S8 표준 용어 기준", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "S9 — ST1 판정 보완(전제 충돌 0건)", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "S19 — 맹점 조사가 낸 위험의 처분", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "S20 — 열린 질문 넷을 설계 단계에 넘긴다", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "조사가 repo_claims 를 냈다 — 레포 주장의 처분 S 로 닫는다", status: closed, evidence: "S19 — 레포 확인에서 나온 것의 처분 · S2 · S3 · S14", reopened: 0, reopen_log: []}
    - {name: container_delivery, rationale: "공통 지침을 담을 그릇마다 읽히는 시점 · 권한 질문 · 압축 뒤 생존 · 하위 agent 도달이 갈린다(OQ1)", status: closed, evidence: "S2 — 사전 검사 줄에 얹기", reopened: 0, reopen_log: []}
    - {name: removal_map, rationale: "걷어낼 장치의 의존 지도 · 글자로 읽히는 라벨 · 스크립트가 짓는 질문(OQ2)", status: closed, evidence: "S14 · S17 · S20 — 걷어내되 자리별 표는 설계가 만들어 승인받는다", reopened: 0, reopen_log: []}
    - {name: prior_decisions, rationale: "지우려는 규칙에 옛 사용자 결정과 설계 저자 판단이 섞여 있다(OQ2 · OQ5)", status: closed, evidence: "S3 · S9 · S14 · S17 — 옛 결정(추천 표시 규칙 · 추천이 없어도 얻음 · 내줌 · 원문 그대로 보이기)을 다시 정함", reopened: 0, reopen_log: []}
    - {name: terminology_source, rationale: "표준 용어 기준의 원천과 범위(OQ3)", status: closed, evidence: "S5 · S8 — 표준 용어는 공식 이름이나 업계에서 통하는 이름", reopened: 0, reopen_log: []}
    - {name: human_vs_model_text, rationale: "사람에게 보이는 글과 모델이 읽는 산출물의 경계 — 넷째 항목의 범위(OQ6)", status: closed, evidence: "S4 · S8 — seed · brief 도 정리된 글, 지침으로 걸고 칸 검사는 두지 않는다", reopened: 0, reopen_log: []}
    - {name: effect_check, rationale: "나아졌는지를 무엇으로 아는가 — 지금 측정 도구는 글자 유무만 센다", status: closed, evidence: "S20 — 나아졌는지 확인하는 수단을 열린 질문으로 설계에 넘긴다", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 1, repo_researcher: 6, open_researcher: 3}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage-mapper, round: 1, batch: 1, changed: [OQ1, OQ2, OQ5, OQ6], opened: [OQ7], summary: "derived 차원 여덟 제안 · 옛 사용자 결정(D1.1 · D2.6 · D2.10)이 이번 방향으로 재결정됨 · ! 사전 단계는 10-08 에 후보가 아니었음 · seed 의 산문 전용은 의도된 설계"}
    - {n: 2, device: repo-researcher, round: 1, batch: 1, changed: [OQ2], opened: [], summary: "고정 설명 자리와 원문 · 스크립트가 짓는 설명(docreview_ask FIXED_DESC · seed_edit_screen) · 라벨을 글자로 읽는 자리"}
    - {n: 3, device: repo-researcher, round: 1, batch: 1, changed: [OQ2, OQ5], opened: [], summary: "검사 장치(ask_recommendation · ask-sites · 블록 락 · window_phrases · measure_questions)와 규칙이 들어온 이유 · 재지 않은 것"}
    - {n: 4, device: repo-researcher, round: 1, batch: 1, changed: [OQ1], opened: [], summary: "블록 사본 11개(15 아님) · 동기 스크립트 없음 · 10-08 의 복사 이유와 기각 셋 · ! 사전 검사 줄 10곳 · hook 은 PostToolUse 하나"}
    - {n: 5, device: repo-researcher, round: 1, batch: 1, changed: [OQ3], opened: [], summary: "지어낸 낱말 목록과 규모 · 낱말 기준 문장은 하나 · 용어집 없음 · 병기 관행이 자리마다 다름"}
    - {n: 6, device: open-researcher, round: 1, batch: 1, changed: [OQ1], opened: [], summary: "Claude Code 2.1.332 공식 문서 — 압축 뒤 skill 5,000/25,000 · output style force-for-plugin · SessionStart compact · 플러그인 CLAUDE.md 불가 · agent skills 칸"}
    - {n: 7, device: open-researcher, round: 1, batch: 1, changed: [OQ3, OQ4, OQ5, OQ6], opened: [], summary: "바깥 선례 42건 — 선택지 설명 · 추천 표시 · 결정 보조 · 용어 기준 · 목록 대 산문. 가이드끼리 어긋나는 곳 넷"}
    - {n: 11, device: repo-researcher, round: 2, batch: 5, changed: [OQ8], opened: [OQ9], summary: "말하는 방식에 영향을 주는 자리 일곱 종류 — 공통 블록 조항별 · CLAUDE.md 와 docs 규칙 · skill 의 고정 줄과 틀 · 스크립트가 짓는 문장 · 문구를 고정한 테스트 · agent 출력 말투 · hook"}
    - {n: 12, device: orchestrator, round: 2, batch: 6, changed: [OQ3], opened: [], summary: "바깥 지침 인용과 공식 한국어 용어집을 1차 자료로 확인 — 용어집 표제어 대부분이 영어 그대로다"}
    - {n: 13, device: repo-researcher, round: 3, batch: 7, changed: [], opened: [], summary: "원문을 그대로 띄우거나 글이 길어지게 하는 자리 — 플러그인 넷 전부 · 다섯 종류 · 이유가 적힌 자리와 없는 자리"}
    - {n: 14, device: open-researcher, round: 5, batch: 8, changed: [], opened: [], summary: "네이티브 Claude Code 의 기본 동작 — 기본 응답 규칙 원문은 비공개 · 간결함은 내장 스타일 · skill 작성 지침은 Claude 가 이미 아는 것을 적지 말라고 한다"}
    - {n: 15, device: orchestrator, round: 5, batch: 9, changed: [], opened: [], summary: "이 세션의 AskUserQuestion 도구 정의를 관찰 — 추천 첫 자리 · 질문 창만 보고 · 설명 칸의 뜻이 이미 들어 있다"}
    - {n: 16, device: orchestrator, round: 6, batch: 10, changed: [OQ4, OQ7, OQ8], opened: [OQ13], summary: "포화 판정 1 의 빈 곳 넷을 본체가 직접 확인 — 꼬리를 읽는 스크립트는 두 꼬리를 다 받는다 · 화면 글의 양을 재는 도구가 있다 · preview 는 터미널에서 그려진다 · 시스템 프롬프트와 겹치지 않는 조항"}
    - {n: 17, device: orchestrator, round: 6, batch: 11, changed: [OQ7, OQ8, OQ13], opened: [], summary: "포화 판정 2 의 빈 곳 다섯을 본체가 직접 확인 — 도구 설명은 한 달 사이 같다 · 판을 읽는 소비자가 없다 · /doctor prompt-audit 는 2.1.283 부터 있고 skill 폴더도 본다 · 화면 글 기준선이 설계문서에 있다 · 옮긴 질문 길은 preview 를 다루지 않는다"}
    - {n: 8, device: orchestrator, round: 1, batch: 2, changed: [OQ1], opened: [], summary: "공식 문서 아홉 주장을 1차 자료로 다시 확인 · 압축 뒤 다시 붙은 skill 본문이 ! 출력이 든 렌더본임을 이 세션에서 관찰"}
    - {n: 9, device: blind-spot-prober, round: 1, batch: 3, changed: [OQ1, OQ2, OQ3, OQ4], opened: [], summary: "숨은 가정 일곱 · 실패 양식 여섯 — steelman 고정 문장이 사실 설명으로 살아남을 수 있음 · 얻음 칸이 추천 근거 자리였음 · 기록 줄을 글자로 읽는 정규식"}
    - {n: 10, device: steelman-builder, round: 1, batch: 4, changed: [OQ2, OQ4, OQ7], opened: [], summary: "얻음 · 내줌 의무 삭제 방향 — 전제 충돌 0건 · 추천 보완(균형 문장 하나 · steelman 설명을 이번 내용으로 · 재측정 기준의 비율 항목 삭제)"}
  saturation_log:
    - {k: 2, round: 6, verdict: not_saturated, basis: "최근 두 묶음(조사 15 · 16)이 둘 다 열린 결정의 근거를 바꿨다 — 핵심 사실이 본체의 한 세션 관찰 한 번이다", gaps: ["2026-10-28 이 적은 도구 설명과 지금 관찰의 대조(repo-researcher · OQ13 · OQ5 · OQ8)", "판이 바뀐 것을 레포가 알아채는 자리(repo-researcher · OQ13)", "/doctor prompt-audit 가 들어온 판(open-researcher · OQ13 · OQ8)", "화면 글 측정의 기준선(repo-researcher · OQ7 · OQ2)", "preview 칸을 옮긴 질문 길이 다루는가(repo-researcher · OQ4 · OQ2)"], user_choice: S21}
    - {k: 1, round: 6, verdict: not_saturated, basis: "최근 두 묶음(조사 14 · 15)이 둘 다 열린 결정 OQ4 · OQ7 · OQ8 의 근거를 바꿨다", gaps: ["시스템 프롬프트의 응답 글 규칙과 공통 지침 조항의 대조(orchestrator · OQ8)", "6번 조항 구절별 겹침과 꼬리를 글자로 읽는 자리(repo-researcher · OQ2 · OQ5 · OQ8)", "preview 칸이 터미널에서 그려지는 조건(open-researcher · OQ4)", "/doctor prompt-audit 의 유무와 효과를 재는 수단(open-researcher · OQ7 · OQ8)"], user_choice: null}
  open_decisions:
    - id: OQ1
      text: "공통 지침을 어디에 담을까(따로 둔 skill · skill 본문의 ! 사전 단계로 싣기 · CLAUDE.md · output style · hook · 지금의 복사) — 지금 복사 방식의 두 이유(권한 질문 없이 읽힘 · 압축 뒤에도 남음)를 지켜야 하는가"
      dimension: open_questions
      status: resolved
      resolved_by: S2
    - id: OQ2
      text: "꼭 필요한 고정은 자리마다 무엇이고, 지울 장치는 어디까지인가(검사 스크립트 · 테스트 · 질문 자리 전수 목록 · 질문 글을 짓는 스크립트)"
      dimension: open_questions
      status: open
      resolved_by: null
    - id: OQ3
      text: "표준 용어의 기준은 무엇인가"
      dimension: open_questions
      status: resolved
      resolved_by: S8
    - id: OQ4
      text: "고를 근거는 어디에 싣고(질문 글 · 설명 칸) 지침은 어떤 문장인가"
      dimension: open_questions
      status: open
      resolved_by: null
    - id: OQ5
      text: "공통 지침의 다른 조항(추천을 첫 자리에 두고 (권장) 달기 등)도 틀에 맞추느라 모델의 말이 틀어지는가 기준으로 다시 볼 것인가"
      dimension: open_questions
      status: resolved
      resolved_by: S3
    - id: OQ6
      text: "산문보다 정리된 글 선호의 범위는 어디까지인가(seed 같은 산출물의 꼴 포함 여부)"
      dimension: human_vs_model_text
      status: resolved
      resolved_by: S8
    - id: OQ7
      text: "나아졌는지를 무엇으로 확인하는가(미리 보기 말고 재는 수단을 둘지)"
      dimension: effect_check
      status: open
      resolved_by: null
    - id: OQ8
      text: "지금 레포에 있는 것 가운데 모델이 말하는 방식에 영향을 주는 규칙 · 고정 문구 · 검사를 어디까지 걷어낼 것인가"
      dimension: prior_decisions
      status: open
      resolved_by: null
    - id: OQ9
      text: "남이 쓴 글(하위 agent 보고 · 리뷰어 지적 · 스크립트 출력)을 화면에 원문 그대로 띄우는 자리와 화면 글이 길어지는 자리를 어떻게 할 것인가"
      dimension: prior_decisions
      status: resolved
      resolved_by: S14
    - id: OQ10
      text: "화면은 결정하는 데 쓰고 기록은 파일에 둔다를 이번 일의 방향으로 잡을까 — 네이티브 Claude Code 가 이미 하는 것은 다시 만들지 않는다"
      dimension: prior_decisions
      status: resolved
      resolved_by: S17
    - id: OQ13
      text: "네이티브 도구 정의에 기대어 지운 규칙이 Claude Code 판이 바뀔 때 조용히 달라지는 것을 무엇으로 알아챌 것인가"
      dimension: effect_check
      status: open
      resolved_by: null
    - id: OQ11
      text: "조사에서 나온 위험 가운데 설계가 지킬 조건으로 받아들일 것"
      dimension: blind_spot
      status: resolved
      resolved_by: S19
    - id: OQ12
      text: "남은 열린 질문을 설계 단계에 넘길까"
      dimension: open_questions
      status: resolved
      resolved_by: S20
    - id: OQ14
      text: "조사를 여기서 끝낼까"
      dimension: open_questions
      status: resolved
      resolved_by: S21
    - id: OQ15
      text: "devbrew skill 을 쓰지 않는 대화에까지 지침이 닿게 할지와 그 가장 좋은 방향"
      dimension: open_questions
      status: open
      resolved_by: null
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "사전 검사 줄에 얹기 — 공통 지침을 한 곳으로 옮기는 방식(원본 파일 하나를 SKILL.md 의 사전 검사 줄이 불러온다)"
  - id: S3
    source: chosen
    round: 1
    text: "규칙까지 뺀다 — 추천 표시 규칙(첫 자리 · 「(권장)」)을 공통 지침에서도 지우고 도구의 기본 습관에 맡긴다. 목록 · 검사 · 질문 옆 문장도 걷는다"
  - id: S4
    source: verbatim
    round: 1
    text: "2, 글을 정리하는것과 모양에 맞춰진다는 거는 조금 다른거 같아 정리된 글을 만든다는거는 지침으로 줄 수 있는거지 템플릿이 아니자나 맞는지 이야기해줘"
  - id: S5
    source: verbatim
    round: 1
    text: "용어 방향이 일상이인거야? 표준어를 지향하자 했는데."
  - id: S6
    source: verbatim
    round: 1
    text: "그리고 기존에 말을 하는데 영향을 줬던게 있다면 정리를 한번 해야겠네"
  - id: S7
    source: verbatim
    round: 1
    text: "없는거보다 있는게 문제가 되는거니까"
  - id: S8
    source: chosen
    round: 2
    text: "풀이 1 — 표준 용어 · 풀이 2 — 정리된 글 · 풀이 3 — 기존 것 정리 (셋 다 고름: 표준 용어는 공식 이름이나 업계에서 통하는 이름을 뜻하고, 그런 이름이 있으면 새로 지어 옮기지 않고 그대로 쓰며 일상어는 그런 이름이 없을 때만 쓴다 / seed · brief 같은 파일도 정리된 글로 쓰게 하되 지침으로 걸고, 어떤 칸이 있어야 한다는 검사는 두지 않는다 / 지금 레포에 있는 것 가운데 모델이 말하는 방식에 영향을 주는 규칙 · 고정 문구 · 검사를 모두 찾아 정리하고, 없어도 되는 것은 남기지 않고 걷어낸다)"
  - id: S9
    source: chosen
    round: 3
    text: "보완 — 얻음 · 내줌 모양 의무와 검사를 지우는 방향은 두고 셋을 다듬는다(추천 쪽만 좋게 쓰지 않는다는 문장 · steelman 질문 설명을 그때의 내용으로 · 측정 기준의 글자 비율 항목 삭제)"
  - id: S10
    source: verbatim
    round: 3
    text: "지금 이거 원문 뜨는거도 너 생각은 어때 괜찮은거 같아? 이러한 위치가 또 뭐있으려나"
  - id: S11
    source: verbatim
    round: 3
    text: "글이 좀 많기도 하고"
  - id: S12
    source: verbatim
    round: 3
    text: "그리고 steelman만 생각하는거 아니야 다른 것들도 다 조사해"
  - id: S13
    source: verbatim
    round: 3
    text: "다 보이는거도 예전에 만든거인데 이거들은 stale한거라고 생각하고 걷어내자 흔적없이 왜냐면 이제 방식이 변경되었다보니 그리고 모델 성능도 높아졌고 그래서 원문 그대로 보는 방향은 맞지 않아"
  - id: S14
    source: chosen
    round: 4
    text: "풀이 1 — 걷어낸다 · 풀이 2 — 걷지 않는 것 (둘 다 고름: 남이 쓴 글(하위 agent 보고 · 리뷰어 지적 · 스크립트 출력)을 화면에 원문 그대로 띄우게 한 규칙은 낡은 것으로 보고 흔적 없이 걷어내고, 화면에는 모델이 정리해서 보인다 / 사용자의 말을 기록 파일에 글자 그대로 남기는 것과 스크립트가 글자로 읽는 줄은 화면 표시가 아니므로 이번에 걷는 대상이 아니다)"
  - id: S15
    source: verbatim
    round: 4
    text: "볼거도 이제 많아져서 이거 다 보기에도 부하가 크고"
  - id: S16
    source: verbatim
    round: 4
    text: "적절한 방향은 뭥리거 같아"
  - id: S17
    source: verbatim
    round: 5
    text: "1, 네이티브 클로드 코드도 이거를 이미 한다면 우리가 굳이 더 만들필요는 없고 이해하나? 이건 모두에 반영되는거야 "
  - id: S18
    source: verbatim
    round: 5
    text: "이렇게 하면 영향은 어디로 퍼지지"
  - id: S19
    source: chosen
    round: 6
    text: "줄여 옮길 때 뜻 지키기 · 추천이 설득으로 기울지 않기 · 기계가 읽는 글자 그대로 · 정리가 조각 나열이 되지 않기 (넷 다 고름 — 걷어낼 때 설계가 지켜야 할 조건으로 받아들인다)"
  - id: S20
    source: chosen
    round: 6
    text: "이대로 넘긴다 — 자리마다 남기고 지울 것 · 고를 근거를 싣는 자리 · 나아졌는지 확인하는 수단 · 네이티브 Claude Code 와 겹치는 규칙의 대조를 열린 질문으로 설계 단계에 넘긴다"
  - id: S21
    source: chosen
    round: 7
    text: "여기서 끝낸다 — 조사를 마치고 남은 세부는 열린 질문으로 설계에 넘긴다"
  - id: S22
    source: chosen
    round: 8
    text: "나눈다 — 확정 뒤 로드맵 잡기로"
  - id: S23
    source: chosen
    round: 9
    text: "고친다 — 열어 둔다 (리뷰 결정: devbrew skill 을 쓰지 않는 대화에까지 지침이 닿게 하는 것은 지금은 하지 않고, 가장 좋은 방향은 설계에서 다시 본다)"
  - id: S24
    source: chosen
    round: 9
    text: "고친다 — 장단점으로 부른다 (리뷰 결정: 표준 용어 기준대로 장단점 또는 트레이드오프로 부르고 얻는 것 · 내주는 것 줄을 뺀다)"
  - id: S25
    source: chosen
    round: 9
    text: "고친다 — 그 알림은 그대로 둔다 (리뷰 결정: 레포 규칙이 언제나 드러내라고 정한 짧은 알림 — 빠진 검사 · 판정 줄 · 꺼 둔 기능 알림 — 은 걷지 않고 글자 그대로 보인다)"
  - id: S26
    source: chosen
    round: 10
    text: "고친다 — 그 23자리는 남긴다 (리뷰 결정: 걷는 것은 추천을 표시하게 하는 문장과 꼬리를 떼어 읽으라는 문장, 그 목록과 검사로 한정하고, 이 질문에서는 권하지 않는다는 문장은 남기며 그 문장의 꼴을 재는 검사만 걷는다)"
  - id: S27
    source: chosen
    round: 10
    text: "고친다 — 받아들인다고 적는다 (리뷰 결정: skill 의 셸 실행을 정책으로 꺼 둔 환경에서는 공통 지침이 실리지 않는다는 것을 위험 목록에 적고 README 의 전제 조건에 밝힌다)"
  - id: S28
    source: chosen
    round: 11
    text: "고친다 — seed 문법도 연다 (리뷰 결정: seed 도 제목과 목록을 받게 하고, seed 문법과 그 문법을 함께 쓰는 스크립트를 고치는 일을 스크립트가 글자로 읽는 것은 건드리지 않는다는 조건의 예외로 적는다)"
  - id: S29
    source: chosen
    round: 11
    text: "고친다 — 따로 갈라 보안 리뷰 (리뷰 결정: 리뷰어 역할 파일의 문장은 자리별 표에서 따로 갈라 사용자 승인을 받고, 지우는 변경은 보안 리뷰를 거친다)"
  - id: S30
    source: chosen
    round: 11
    text: "열지 않음 (리뷰 추가 라운드를 열지 않는다)"
confirm_repost_count: 0
brief_review_degradations:
  - component: readback
    reason: 냉독 agent 에 파일 도구가 없어 첫 호출이 실패했고, 두 번째 호출은 전문 대신 §0–§3 · §7 만 실었다(§4–§6 · frontmatter 제외 — 길이)
    affected_axis: readback
    verification_status: degraded
---

## 풀린 입력

~~~~
---
type: intent-seed
next_phase: spec-distill:context-build
audit_file: 2026-11-29-obvious-tradeoff-text-intent.audit.md
---

AskUserQuestion 의 선택지 설명에 붙는 얻음 · 내줌이 너무 자명하게 나오는 경우가 많다. 사용자가 처음 짚은 것은 steelman 뒤의 질문이었다 — 유지 · 보완 · 전환 · 보류 네 선택지의 얻음과 내줌이 뻔했다. 그 네 설명은 context-build 의 steelman 참조 파일에 박힌 고정 문구라서, 어떤 방향을 의심했든 같은 글이 나가고 이번 대안이 무엇인지 담지 못한다. 그 위에 shared/style/plain-language.md 를 원본으로 각 SKILL.md 에 복사된 절이 모든 선택지 설명을 얻음 · 내줌 모양으로 강제하고 내줌을 그 선택이 틀렸을 때 원인이 될 것으로 정해 두어, 모델이 그 자리에서 써도 같은 동어반복이 나온다. 이 회의 중에도 편집 처분 질문의 세 선택지가 모두 「내줌: 틀린 편집도 남는다」로 나왔다.

이번 일은 장단점 표기 · 표준 용어 · 고를 근거 셋이고, 셋 다 AskUserQuestion 만이 아니라 공통 지침이며, 공통 지침은 다른 레포에서 devbrew 를 쓰는 소비자에게도 닿는다 (사용자 확인)

사용자는 여기에 넷째 항목으로 산문보다 정리된 글을 더하기로 골랐다. 강제 규칙이 아니라 선호로 넣자고 했다.

사람에게 보이는 글은 산문보다 제목 · 목록 · 계층으로 잘 정리해 쓴다 (사용자 확인)

steelman 질문에서 출발하되 같은 결함이 있는 다른 자리를 찾아 함께 다룬다 (사용자 확인)

선택지 설명은 기본으로 모델이 그 자리에서 쓰고, 꼭 필요한 자리만 고정을 남기며, 나머지 고정 문구와 그것을 지키는 장치는 우회나 새 장치 없이 삭제한다 (사용자 확인)

걷어낼 장치의 기준은 틀에 맞추느라 모델의 행동이나 말이 틀어지는가이고, 잃는 것이 없는 선택지에 내줌을 채우게 하는 것이 그 예다 (사용자 확인)

사용자는 시스템이 실제로 하는 일을 적은 설명(문서 리뷰 엔진의 나중에 정한다 선택지가 그 지적을 더는 승인을 막지 않게 하고 다시 묻지 않는다는 것 같은)과 다음 단계가 글자로 읽는 선택지 라벨은 남기는 쪽을 골랐다. 꼭 필요한 고정이 이 둘뿐인지는 정하지 않았다.

선택지 설명에는 트레이드오프만이 아니라 모델이 전하려는 그 선택지의 뜻과 방향이 들어가야 한다 (사용자 확인)

그래서 사용자는 설명 칸의 규칙을 AskUserQuestion 도구 자신의 정의, 곧 이 선택지가 무슨 뜻이고 고르면 무슨 일이 일어나는지를 쓰고 장단점은 쓸모 있을 때 덧붙이는 쪽으로 돌리는 것을 골랐다. 얻음 · 내줌 모양의 의무와 그것을 세는 검사는 지우고, 추천한 선택지에 단점이 있으면 적는다는 한 줄만 남긴다.

새 규칙에서 장단점을 가리킬 때는 얻음 · 내줌 대신 얻는 것 · 내주는 것이라는 말을 쓴다 (사용자 확인)

규칙 문서와 사용자에게 보이는 글은 지어낸 내부 용어 대신 실재하는 것의 표준 이름(skill · SKILL.md 등)을 쓴다 (사용자 확인)

지어낸 말을 표준 용어로 바꾸는 범위는 레포 전체이고, 플러그인이 다른 레포에서 사용자에게 내는 글도 든다 (사용자 확인)

표준 용어의 기준은 아직 정하지 않았고, 넓힌 범위를 보고 사용자가 다시 정한다 (사용자 확인)

선택지만 보여서는 사용자가 고를 근거가 모자라니, 고를 근거를 함께 주는 것을 전체 지침으로 다루고 그 지침을 skill 로 둘 수 있는지 확인한다 (사용자 확인)

공통 지침은 각 skill 에 복사하지 않고 한 곳에 모듈로 두어 skill 이 비대해지지 않게 한다 (사용자 확인)

devbrew 를 쓰면 결국 지휘자까지 들어가므로 공통 지침이 devbrew skill 밖까지 닿게 할 필요는 일단 없고, 가장 좋은 방향은 더 생각한다 (사용자 확인)

바뀐 뒤 질문이 어떻게 보일지를 사용자에게 미리 보여 준다 (사용자 확인)

미리 보기의 예시는 steelman 밖의 자리까지 넓혀 더 생각한다 (사용자 확인)

지금 공통 지침을 각 SKILL.md 에 복사한 이유는 레포의 2026-10-08 쉬운 말 설계문서에 적혀 있다 — 설치본에서 권한 질문 없이 본문으로 읽히고, 대화가 압축돼도 skill 본문 앞부분에 남는다는 것이다.

다음 컨텍스트 쌓기는 사용자가 더 높은 모델로 돌린다.

다시 검증할 것 — 내줌의 정의가 동어반복의 뿌리라는 것은 Phase 0 이 규칙 문장을 읽고 낸 추론이다. 사용자는 꼭 필요한 고정의 원칙만 골랐고 자리마다 무엇을 남길지는 정하지 않았다. 지어낸 말의 예로 Phase 0 이 든 것(질문 자리 전수 목록의 종류 이름인 꼬리 · 떼기 · 지시 · 비움 · 언급 · 출처꼬리, 문서 리뷰 엔진의 고정 설명과 고정 얻음, 편집 공시의 덩어리)은 레포를 훑어 본 일부일 뿐 전수가 아니다. 추천을 첫 자리에 두고 권장 표시를 다는 규칙처럼 공통 지침의 다른 조항을 같은 기준으로 볼지는 묻지 않았다. 공통 지침을 담을 그릇으로 Phase 0 이 든 후보(따로 둔 skill · skill 본문의 느낌표 사전 단계로 파일 내용을 싣기 · CLAUDE.md · output style · hook)와 각 그릇이 언제 읽히는지, 권한 질문 없이 읽히는지, 압축 뒤에 남는지는 확인하지 않았다. 모듈로 옮겨도 그 두 이유를 잃지 않아야 하는지는 Phase 0 의 생각일 뿐 사용자가 정하지 않았다. 일이 처음보다 커져 에픽 여럿으로 나눌지는 Phase 0 의 제안일 뿐 정하지 않았다. 추천 쪽 단점 한 줄도 모델이 단점이 없다고 여기면 빠질 수 있다. 공통 지침에는 이미 제목과 목록으로 나누라는 줄이 있지만 산문을 피하라고까지는 말하지 않는다는 것, 그리고 seed 자체는 check_seed.py 가 산문 문단만 받는다는 것은 Phase 0 이 본 사실이고, seed 의 꼴까지 넷째 항목의 범위인지는 묻지 않았다.
~~~~

### 조사 6 — open-researcher · R1 · 묶음 1

~~~~~~
```yaml
evidence:
  - url: "https://code.claude.com/docs/en/skills"
    supports: both
    claim: "(a) The ! backtick syntax runs shell commands 'before the skill content is sent to Claude' and the output replaces the placeholder. It runs once, at invocation time, in the session shell's cwd, with a 2-minute timeout. Output is not re-scanned. A failed command (non-zero exit, except exit 1 from search/compare commands) 'aborts the entire skill invocation'. With settings 'disableSkillShellExecution': true, each command is replaced with the literal text '[shell command execution disabled by policy]' and the skill still loads. 'Bundled and managed skills are not affected.' Injected commands skip permission prompts but are checked against permission rules (a deny match aborts). A PreSkillShellCommand hook can refuse them. The page does not say in so many words that ! runs in plugin skills, but it says ${CLAUDE_PLUGIN_ROOT} and ${CLAUDE_PLUGIN_DATA} are 'Substituted only in plugin skills'. For plugin skills ${CLAUDE_SKILL_DIR} is 'the skill's subdirectory within the plugin, not the plugin root'."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332 (the version recorded in plugins/*/dependencies.md)", latest: "2.1.332 (changelog top entry, 2026-11-25)"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: both
    claim: "(b) Frontmatter table: default = user and Claude can invoke, description in context. disable-model-invocation: true = user only, description NOT in context, and the skill is not preloaded into subagents. user-invocable: false = Claude only, hidden from the / menu, description in context. The combined description + when_to_use text is capped at 1,536 characters per skill in the listing (configurable with skillListingMaxDescChars). The whole listing has a budget of 1% of the context window (skillListingBudgetFraction, SLASH_COMMAND_TOOL_CHAR_BUDGET), and descriptions of the least-used skills are dropped first. Supporting files are meant to be referenced from SKILL.md so Claude loads them on demand. The recommendation is to keep SKILL.md under 500 lines. In the fetched text I found no statement that reading a skill's supporting files skips Read permission prompts."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: both
    claim: "(f) After auto-compaction, Claude Code re-attaches the most recent invocation of each skill, 'keeping the first 5,000 tokens of each', with a combined budget of 25,000 tokens. It fills starting from the most recently invoked skill, so 'older skills can be dropped entirely'. Truncation keeps the start of the file, so the most important instructions go near the top. Invoked skill content stays in context across turns and is not re-read. The troubleshooting entry says to invoke the skill again after compaction to restore its full content."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/context-window"
    supports: both
    claim: "(f)(c)(d)(e) 'What survives compaction' table. Output style and system prompt: both still apply. Project-root CLAUDE.md and unscoped rules: re-injected from disk. Skill descriptions: rebuilt and re-injected (needs v2.1.304 or later). Invoked skill bodies: re-injected, capped at 5,000 tokens per skill and 25,000 total, oldest dropped first. Rules with paths: frontmatter and nested CLAUDE.md: reloaded on demand only (they go into message history, so compaction summarizes them away). 'Context that hooks added earlier': summarized with the rest of the conversation, so it is not kept verbatim. SessionStart hooks that match the compact source: Claude Code runs them and adds their output to the compacted context."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/output-styles"
    supports: alternative
    claim: "(c) Plugins can ship output styles in output-styles/ (or via the outputStyles manifest key). They appear in /output-style as <plugin>:<name>. The frontmatter field force-for-plugin is 'Plugin output styles only. Set to true to apply this style automatically whenever the plugin is enabled. Overrides the user's outputStyle setting. If multiple enabled plugins set this, Claude Code uses the first one loaded.' Claude Code sends the active style's instructions with every request. Custom styles drop Claude Code's built-in software-engineering instructions unless keep-coding-instructions: true (that instruction block exists only in the full system prompt, not the shorter one). Output styles apply to the main conversation and to forks, but NOT to other subagents (they run their own system prompt). The page says the style is an instruction Claude follows and enforces nothing. It says CLAUDE.md is the right place for what Claude should know about a project and skills for instructions about one kind of task. Changing the style mid-session has a prompt-cache cost (prompt-caching page, not read). Only one style is active at a time, and a user-chosen non-plugin style is overridden by a force-for-plugin style."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks"
    supports: alternative
    claim: "(d) additionalContext is wrapped in a system reminder and inserted into the conversation where the hook fired. SessionStart and SubagentStart place it at the start of the conversation before the first prompt. UserPromptSubmit places it alongside the submitted prompt. The text of an additionalContext, systemMessage or initialUserMessage string, and plain stdout, is capped at 10,000 characters. Above that, Claude Code saves the output to a file and replaces it with the file path plus a preview of up to 2,000 characters. It does not ask Claude to read the file. PreCompact stdout is exempt from that cap. Plugin hooks live in hooks/hooks.json, merge with user and project hooks, fire from session load without any skill being used, and can be blocked by allowManagedHooksOnly. The SessionStart matcher values are startup, resume, clear, compact, fork. SessionStart hooks re-run on resume. The PreCompact matcher values are manual and auto, and PreCompact stdout becomes instructions for the compaction summary. Reading the full PreCompact section was not completed (the page was cut off at 200,000 characters)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks-guide"
    supports: alternative
    claim: "(d) Section 'Re-inject context after compaction': 'Use a SessionStart hook with a compact matcher to re-inject critical context after every compaction.' Plain text written to stdout is added to Claude's context. Whether a plugin's hooks.json supports this matcher was not shown separately, but plugin hooks use the same shape as settings hooks. An unmatched SessionStart (startup) hook's text is not re-sent after compaction, so a startup hook alone does not survive compaction. A second hook entry with matcher compact is needed."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/components"
    supports: both
    claim: "(e) 'To include instructions in a plugin, write them as a skill. Claude Code doesn't load a CLAUDE.md at the plugin root, and claude plugin validate warns: CLAUDE.md at the plugin root is not loaded as project context.' The same wording is in plugins/manifest-reference (Standard layout). The plugin standard-layout table lists no rules/ directory and no memory component. I found no official plugin-shipped route to put CLAUDE.md, .claude/rules/ or an @import into a consumer's project. A symlink in .claude/rules/ pointing outside the working directory needs external-import approval (memory page). Plugin components: skills, commands, agents, hooks, MCP, LSP, monitors, output-styles, themes, workflows, bin/. Plugin output styles show in /output-style as <plugin>:<name>."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: alternative
    claim: "(e)(f) Project-root CLAUDE.md survives compaction ('Claude re-reads it from disk and re-injects it'). Rules without paths: frontmatter load at launch like .claude/CLAUDE.md. Size guidance: under 200 lines per CLAUDE.md, with a startup warning. @path imports load together with the importing file and 'don't reduce its context cost'. Imports of files outside the working directory need approval in project scope (a dialog once per project), but user-scope ~/.claude/CLAUDE.md and ~/.claude/rules/ imports load without a dialog. This memory path belongs to the user's own project or user files, not to a plugin."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: alternative
    claim: "(h) The frontmatter field skills: preloads the full skill content (not just the description) into the subagent's context at startup, up to the first 32 distinct names. A missing or disabled skill is skipped and logged to the debug log. Plugin subagents ignore hooks, mcpServers and permissionMode, but skills is not on the ignored list. The plugin components page lists skills as supported for plugin agents. A subagent starts with its own isolated context. A non-fork subagent gets its own system prompt, the task message, CLAUDE.md, git status, and preloaded skills. It does not see the conversation or the skills already invoked. The skill content is injected at startup, so it is not affected by the permission prompt for Read. A skill with disable-model-invocation: true cannot be preloaded."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/loading"
    supports: both
    claim: "(g) A marketplace-installed plugin is copied into ~/.claude/plugins/cache/<marketplace>/<plugin>/<version>/ (the default root is ~/.claude/plugins, overridable with CLAUDE_CODE_PLUGIN_CACHE_DIR). ${CLAUDE_PLUGIN_ROOT} points there. --plugin-dir plugins, and plugins in a local-path marketplace, load in place. The cache path is outside the consumer project's working directory. Files outside the plugin directory are not copied, so a path like ../shared does not resolve from a copied plugin, and component paths that escape the plugin root are rejected. This is relevant to how shared/ files get into each plugin (a symlink would need to stay inside the plugin or be a link between plugins in one marketplace). Old version directories are removed 14 days after update."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/permissions"
    supports: both
    claim: "(g) Permission table: read-only tools (file Read, Grep) need no approval 'within the working directory and additional directories'. Anything outside needs approval in manual mode. The permissions page text I scanned gives no exemption for plugin cache or skill directories. Official docs do not say whether a Read of a file inside a plugin skill's directory (versus a path elsewhere in the plugin cache) prompts. The only evidence on this is a local measurement (RC2). I could not confirm the skill-directory versus plugin-cache difference that the order asks about from official sources. The 'Skill' permission rules (Skill(skill:<name>)) govern the Skill tool, not Read."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/changelog"
    supports: both
    claim: "Latest Claude Code at the top of the changelog is 2.1.332 (2026-11-25), the same as the version the repo records (2.1.332, measured 2026-11-26). Only the first ~100,000 of 1.44M characters were read (down to about 2.1.327). In that range I found no entry about force-for-plugin, skill re-attach after compaction, or a plugin-skill read-permission change. 2.1.332 added the PreSkillShellCommand hook event for refusing a skill's inline shell commands. The skills page itself dates the SessionStart compact re-injection of skill descriptions to 2.1.304, skill-name lint to 2.1.233, and the output-style switch applying mid-session to 2.1.251. Older changelog entries were not read."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "2.1.332"}
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| claude-code | 2.1.332 | 2026-11-26 | 기록 | 잰 판을 기록만 한다 |"
    claim: "The Claude Code version this repo records is 2.1.332 (measured 2026-11-26). The same row is in plugin-audit, project-init and quality-gates dependencies.md. The row is record-only, with no minimum. spec-distill also says that the session-record file layout it relies on was checked on 2.1.296 – 2.1.327 only. Docs read in this investigation are for 2.1.332, so used and latest are the same."
    touches: []
    decides: [OQ1]
  - id: RC2
    path: "/Users/jeonghokim/.claude/projects/-Users-jeonghokim-Downloads-devbrew/memory/reference_plugin_cache_read_outside_cwd.md"
    anchor: "측정 (2026-09-12, claude 2.1.268, `--plugin-dir` 없는 기본 헤드리스 세션, `acceptEdits`, cwd = /tmp 스크래치)"
    claim: "Local measurement, not an official source: in a headless session on 2.1.268, a Read by the main agent and by a subagent of a file in the installed plugin cache (~/.claude/plugins/cache/devbrew/spec-distill/2.0.0/references/...) was denied ('you haven't granted it yet', 2 permission_denials). A --plugin-dir path outside cwd gave the same result. Bash calls to plugin scripts were allowed. The interactive case is stated as 'not measured'. The measurement is on 2.1.268, not 2.1.332, so it needs a re-run to know whether it still holds. It is the only evidence in this investigation on the Read-permission question."
    touches: []
    decides: [OQ1]
  - id: RC3
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "<!-- plain-language:begin --> ... <!-- plain-language:end --> (lines 20-33) and the line !`python3 \"${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py\" spec-distill context-build` (line 35)"
    claim: "The current copy: the 'plain language' block is pasted into every user-facing SKILL.md between plain-language:begin/end markers. The same markers are in plugin-audit, project-init, artifact-critique, quality-pipeline, context-build, epic-conductor, intent-sync, reviewing-brief, roadmap-draft and roadmap-status (the grep result was cut at 20 lines, so there may be more). The same SKILL.md already uses the ! dynamic-injection form for entry_preflight.py through ${CLAUDE_SKILL_DIR}, so the ! form is already used in a plugin skill in this repo. The block is about 14 lines of long, dense bullets, and includes the 'recommend first with (권장)' and 'gains/cost one line' rules."
    touches: []
    decides: [OQ1, OQ5]
  - id: RC4
    path: "docs/superpowers/specs/2026-10-08-plain-language-output-design.md"
    anchor: "lines 78-80 (compaction and cache-read facts), line 166, lines 510-513 (rejected alternatives), lines 528-536 (long sessions and the handoff /compact line)"
    claim: "The repo's own recorded reasons for copying: after compaction only the first 5,000 tokens of a skill return (25,000 total across skills), and a plugin-cache reference read by path prompts in the installed plugin (subagents are refused). The same doc rejects 'injecting the rule from a SessionStart hook' with the reason that it would also apply to conversations that do not use devbrew, and notes that the hook exists only in qg and that 'whether it is re-injected after compaction' was unknown at that time. It rejects 'pointing to a shared reference by path' with the reason of the prompt and subagent refusal. It accepts that in a long session with many skills older skills' blocks can be dropped after compaction, and mitigates this with a one-line rule-keeping line in the handoff /compact command. Official docs now show the compact-matcher SessionStart hook route that this design could not confirm."
    touches: []
    decides: [OQ1]
  - id: RC5
    path: "docs/superpowers/intent/2026-11-29-obvious-tradeoff-text-brief-context.state.md"
    anchor: "line 104: '지금 공통 지침을 각 SKILL.md 에 복사한 이유는 레포의 2026-10-08 쉬운 말 설계문서에 적혀 있다 ...' and line 96 (user: not to copy per skill but keep one module)"
    claim: "The context-build state file records the user's confirmed direction that common guidance should be kept in one module instead of copied per skill, and that shared/style/plain-language.md is the original of the pasted blocks. This is a user statement (not a fact claim) that bears on OQ1."
    touches: []
    decides: [OQ1]
unanswered: "Official docs do not say whether a Read of a file inside a plugin skill's own directory skips the permission prompt compared with other plugin-cache paths (no official statement found, only the 2.1.268 headless measurement in RC2, which was not repeated on 2.1.332 or in an interactive session). Also not found: any official plugin mechanism that ships CLAUDE.md, .claude/rules or an @import into a consumer project (the docs say the opposite for a plugin-root CLAUDE.md). The full PreCompact section of the hooks page and older changelog entries (before about 2.1.327) were not read."
```
~~~~~~

### 조사 4 — repo-researcher · R1 · 묶음 1

~~~~~~
repo_claims:
  - id: RC1
    path: "shared/style/plain-language.md"
    anchor: "<!-- plain-language:begin --> … <!-- plain-language:end -->"
    line: 1
    claim: "원본은 shared/style/plain-language.md 이고, 파일 전체가 표시 줄 둘을 포함한 블록 하나다(14줄, 끝 개행 하나). 2026-10-08 설계는 13줄이었고, 지금은 순서 줄·추천과 대가 줄·예외 문장·「얻음 · 내줌」 예시 줄이 늘어 14줄이다. 글자 수는 도구가 없어 재지 못했다. 설계가 «한국어 약 1,200자» 라고 적은 것은 옛 13줄 판이고 지금은 더 길다. shared/style/ 에는 이 파일 하나뿐이다."
    touches: []
    decides: [OQ1]
  - id: RC2
    path: "plugins/*/skills/*/SKILL.md (11개)"
    anchor: "각 SKILL.md 의 H1 바로 다음 `<!-- plain-language:begin -->`"
    claim: "블록을 실제로 싣는 곳은 일반 파일 SKILL.md 11개, 곧 사본 11개다. 15 가 아니다. 설계는 SKILL.md 8개 + commands 7개 = 15 로 적었으나 지금 plugins/*/commands/*.md 는 하나도 없다(Glob 0건). 중간 intent audit 의 «사본 수는 지금 15» 는 낡은 수치다. 11개 목록은 다음과 같다. project-init/skills/project-init · plugin-audit/skills/plugin-audit · quality-gates/skills/{quality-pipeline, artifact-critique} · spec-distill/skills/{context-build, epic-conductor, intent-sync, reviewing-brief, roadmap-draft, roadmap-status, spec-review}. SKILL.md 총 11개이고 전부 블록이 있다(Glob 11 = Grep 11). plugins/**/agents/*.md 에는 블록이 없다(Grep 에서 agents 경로 0건). 블록은 모델이 읽는 SKILL.md 에만 있고 agent 정의와 references 에는 없다. 이 11개는 Grep 으로 셌고 Grep·Glob 은 심볼릭 링크를 건너뛸 수 있다. 다만 SKILL.md 는 전부 plugins/ 아래 일반 파일로 보이고, test_plain_language_block.sh 가 git ls-files 도출 수와 find 수를 같은지 맞춰 본다. 그 밖에 블록 표지를 담은 파일은 설계·계획·interview 기록, 테스트 4개(test_stage_*, test_conducting_interview_stage, test_interview_raw_source_entry), tools/plain-language/token_boundary.py, shared/tests/plain_language_block.py 다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC3
    path: "docs/superpowers/plans/2026-10-08-plain-language-pr1-common.md"
    anchor: "표 행 P2 「블록 동기 스크립트(`sync_plain_language.py`)를 만들지 않는다」"
    claim: "원본을 사본으로 옮기는 상시 스크립트는 없다. 설계 §2 와 Files to Modify 는 shared/style/sync_plain_language.py 를 적었으나, 리뷰 참고 3733b467#r2.1(yagni)과 PR1 계획 P2 가 만들지 않기로 했다. 15곳 삽입은 일회성 스크립트(job tmp)로 했다. 규약은 «정본을 고치면 같은 커밋에서 사본을 함께 고친다». 실제로 shared/style/ 에는 plain-language.md 하나뿐이다. 천장 조건은 «블록 수정이 한 사이클에 두 번 이상 되풀이되거나 대상이 30곳을 넘으면 동기 스크립트를 더한다» 였다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC4
    path: "shared/tests/test_plain_language_block.sh · shared/tests/plain_language_block.py"
    anchor: "plain_language_block.py: check() — `region != canon`, `first != b`, `lines.count(BEGIN)`"
    claim: "검사 테스트는 test_plain_language_block.sh(rc 와 줄 판정은 plain_language_block.py 가 한다)이다. 대상은 git ls-files 로 도출한 'plugins/*/skills/*/SKILL.md' 'plugins/*/commands/*.md' 이고, find 수와 같은지 양의 짝으로 센다(수를 비교). 파일마다 넷을 잰다. ① 표시 줄이 각각 정확히 한 번 ② 시작이 끝보다 앞 ③ 시작 표시 줄이 H1(frontmatter 뒤 첫 `# ` 줄, `##` 제외) 다음의 첫 비어 있지 않은 줄(블록 위치) ④ 시작 줄부터 끝 줄까지를 \\n 으로 이은 문자열 + \"\\n\" 이 정본 파일 전체와 같다(UTF-8 글자열 일치, 블록 안 바이트 일치). 대상 0개면 RED(공허 통과 방지). 정본 자체가 표시 줄 한 쌍으로 시작하고 끝나는지도 본다. 정본 문장을 리터럴로 고정하는 단언도 따로 있다(추천·대가 문장, 예외 문장, 순서 줄, 얻음·내줌 예시 줄, 옛 문구 부재). 이 때문에 블록 문장을 바꾸면 테스트의 리터럴도 함께 바꿔야 한다. 이 테스트 외에 test_stage_prose_trim · test_stage_words · test_conducting_interview_stage · test_interview_raw_source_entry · test_window_phrases · test_charter_citations · test_critiquing_artifacts_skill 이 plain-language 를 언급한다. 이들이 블록의 어느 문장을 고정하는지는 읽지 않았다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC5
    path: "docs/superpowers/specs/2026-10-08-plain-language-output-design.md"
    anchor: "§2 배달과 동일성 (B5) · 「배달 자리에 관한 사실」 · Rejected Alternatives"
    claim: "복사를 고른 이유의 원문은 §2 의 «압축 뒤에도 앞 5,000토큰 안에 남는 자리다. 설치본에서 권한 질문 없이 본문으로 읽힌다.» 이다. 근거 사실 절의 원문은 «압축 뒤 스킬은 앞 5,000토큰만 다시 붙는다(스킬 여럿이면 합계 25,000) — 공식 문서 `skills` 절.», «설치본에서 플러그인 캐시는 작업 디렉토리 밖이라, 경로로 알려 준 reference 를 읽으면 권한 질문이 뜬다. subagent 는 거부된다(brief §5 · 메모리 `reference_plugin_cache_read_outside_cwd`).», «`plugin.json` 에 지시문을 싣는 필드는 없다. 플러그인 출력 스타일은 강제하면 사용자가 고른 스타일을 덮어쓰고, 플러그인 여럿이면 하나만 이긴다.» 이다. 견준 방식과 기각 이유(Rejected Alternatives, B5)는 셋이다. 세션 시작 훅은 «devbrew 를 안 쓰는 대화에도 걸린다. 훅이 qg 에만 있다. 압축 뒤 재주입 여부가 미확인이다». 플러그인 출력 스타일 강제는 «사용자가 고른 스타일을 덮어쓰고, 플러그인 여럿이면 하나만 이긴다». shared reference 를 경로로 알려 주기는 «설치본에서 권한 질문이 뜨고 subagent 는 못 읽는다(RC3 · RC4)». 결정 기록 B5 는 «기각: 세션 시작 훅 · 블록 + 훅». 이 설계의 알려진 한계로 적은 것은 «압축 뒤에는 최근 스킬부터 합계 25,000토큰만 다시 붙는다. 오래된 스킬의 블록은 빠질 수 있다. 블록이 모든 스킬에 있으므로 가장 최근 스킬의 블록이 남는다.» 이다. 이 설계는 «! 사전 단계로 파일 내용을 싣기» 와 «따로 둔 skill» 을 견줘 기각했다는 문장이 없다. 두 방식은 후보로 다뤄지지 않았다. 대가로 설계가 적은 문장은 «블록은 한국어 약 1,200자라 앞 5,000토큰의 적지 않은 부분을 차지한다» 이고, 그래서 PR1 이 tools/plain-language/token_boundary.py 로 경계 밖으로 밀린 절을 쟀다."
    touches: []
    decides: [OQ1]
  - id: RC6
    path: "docs/superpowers/specs/2026-10-08-plain-language-output-design.md ; docs/superpowers/plans/2026-10-08-plain-language-pr1-common.md ; docs/superpowers/interview/2026-10-03-plain-language-output-interview.md"
    anchor: "설계 Context 「배달 자리에 관한 사실」 · 계획 P3 · brief OQ10 / «cc-skills-doc» · 위험 「메인 에이전트는 reference 를 조용히 읽는다 — 틀림」"
    claim: "실측의 성격과 날짜. (a) «압축 뒤 앞 5,000토큰 / 합계 25,000» 은 공식 문서 조사(«cc-skills-doc»)에서 온 문서 사실이고 이 레포에서 측정한 값이 아니다. brief 는 «압축 뒤 재주입 검사가 없어 사라져도 신호가 없다(«cc-skills-doc» · «cc-issue-13919»)» 를 위험으로 적었다. (b) 설치본 권한 질문은 brief 가 «설치본에서 권한 질문이 뜨고 미해결» 로 적었다(RC4 → docs/superpowers/specs/2026-09-14-plugin-root-cwd-fallback-design.md «선재 문제»). 그 설계의 Non-goal 은 «설치본 reference 를 메인 에이전트가 Read 할 때의 권한 질문(cwd 밖 캐시) — 선재 문제, 따로 다룬다» 이다. 즉 이 권한 질문은 이 설계가 새로 잰 것이 아니라 앞 기록 인용이다. 이 문서들에 Claude Code 판 번호는 적혀 있지 않다(Grep 으로 못 찾았다). 압축 뒤 토큰 잔량의 실측은 설계 시점에 없었다. PR1 계획이 토큰 경계를 «근사»로 쟀고 «2026-10-08 모의 실행»에서 critiquing-artifacts 한 곳이 블록 때문에 `## kill switch` 가 새로 밀린다고 했다. 또 «여러 파일의 kill switch · 게이트 절은 블록 없이도 이미 앞 5,000토큰 밖» 이라고 계획 P3 가 적었다. 즉 «앞 5,000토큰 안에 핵심이 남는다» 는 이유는 많은 파일에서 이미 성립하지 않는다. (c) 이 측정의 어떤 것도 지금(2026-11-29) 판으로 재확인되지 않았다."
    touches: []
    decides: [OQ1]
  - id: RC7
    path: "shared/entry/entry_preflight.py ; plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "PREFIX = \"[devbrew-entry]\" · SKILL.md L33 `!`python3 \"${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py\" spec-distill epic-conductor``"
    claim: "skill 본문의 `!` 사전 단계 방식은 이미 쓰인다. 진입 skill 마다 H1·블록 다음에 `!`python3 …/scripts/entry_preflight.py <plugin> <skill>`` 한 줄이 있고, 이 스크립트가 감시줄 `[devbrew-entry] ok|error plugin=… skill=… root=…` 와 `[devbrew-switch]` 줄을 stdout 으로 낸다. 이 방식은 SKILL.md 로드 때 stdout 이 본문 그 자리를 대신하는 것으로 읽힌다(SKILL 의 «이 제목 바로 위, 사전 검사 줄이 남긴 자리를 읽고»). 스크립트는 정본 shared/entry/entry_preflight.py 이고 plugins/<X>/scripts/ 에 심볼릭 링크로 실린다(docs/plugin-authoring.md L20). rc 는 늘 0 이다(rc≠0 이면 플랫폼이 skill 호출 전체를 끊는다). 정책 `disableSkillShellExecution` 이 켜지면 출력이 `[shell command execution disabled by policy]` 가 되고 SKILL 은 그 줄을 보고 멈추도록 정해 둔다. 이 방식으로 «글 내용(규칙 블록)을 싣는» 용도는 레포에 없고, 감시줄이 압축 뒤에도 남는지, 압축 뒤 `!` 가 다시 돌지는 레포 기록으로 확인하지 못했다. 이 줄을 쓰는 SKILL.md 는 10개다(reviewing-brief 제외, plugin-audit · project-init · quality-pipeline · artifact-critique · spec-review · roadmap-status · roadmap-draft · intent-sync · epic-conductor · context-build)."
    touches: []
    decides: [OQ1]
  - id: RC8
    path: "plugins/project-init/hooks/post-tool-use.py ; plugins/*/hooks/hooks.json"
    anchor: "hookSpecificOutput.additionalContext (`\"\\n\\n\".join(model)`) · hooks.json 에 SessionStart 없음"
    claim: "hook 이 additionalContext 로 글을 넣는 자리는 project-init 의 PostToolUse 훅 하나뿐이다. 브랜치 이름 검사가 실행 가능한 수정 명령을 모델 채널로 보낸다(커밋 검사는 사람 채널만). 그 훅은 «공통 글 지침» 을 싣지 않는다. 플러그인 hooks.json 어디에도 SessionStart · UserPromptSubmit · PreCompact 이 없다(Grep 0건, 설계 Rejected Alternatives 가 말한 «훅이 qg 에만 있다» 는 지금 hooks.json 에서 확인되지 않는다. 훅이 다른 파일 구조에 있을 수 있어 «없다» 는 단정하지 않는다). 따라서 «hook 으로 지침 주입» 의 레포 실측 기록은 없다. 메모리 색인에 `reference_hook_additionalcontext_delivery`(배달지는 이벤트마다 다르다) 항목이 있으나 그 본문은 읽지 못했다."
    touches: []
    decides: [OQ1]
  - id: RC9
    path: "plugins/spec-distill/skills/context-build/SKILL.md ; plugins/spec-distill/skills/{intent-sync,reviewing-brief,spec-review}/SKILL.md"
    anchor: "context-build L244-245 「subagent 에 넘기는 플러그인 파일은 경로가 아니라 내용으로 싣는다 — 플러그인 캐시는 사용자 프로젝트 밖이라 subagent 의 Read 가 거부된다」"
    claim: "references/*.md 를 Read 로 읽게 하는 방식과 그 한계가 이미 레포에 있다. context-build 는 research-claims.md 계약을 경로가 아니라 내용(펜스가 stdout 으로 내서 `<claims_contract>` 슬롯에 싣는다)으로 넘긴다. intent-sync L619 · reviewing-brief L487 · spec-review L465 도 프로필을 «경로가 아니라 내용» 으로 싣는다. 이유는 모두 «플러그인 캐시는 사용자 프로젝트 밖이라 subagent 의 Read 가 거부된다». 즉 «subagent 는 읽지 못하므로 내용을 넘긴다» 는 방식이 실사용 중이다. 이 기록들에 판·날짜는 SKILL 본문에 없다. 메인 에이전트의 Read 는 거부가 아니라 권한 질문이 뜬다(RC6 b). 이 repo-researcher 에이전트 자신은 이 프롬프트를 내용으로 받았다."
    touches: []
    decides: [OQ1]
  - id: RC10
    path: "docs/superpowers/specs/2026-08-16-devbrew-weight-reduction-design.md ; docs/superpowers/specs/2026-10-20-dependency-portability-design.md ; shared/README.md"
    anchor: "§16.1 「뒤집힌 기각 — 심볼릭 링크 채택 (2026-08-17)」 · 「설치본 spec-distill 7.3.0 `scripts/docreview_state.py` 는 일반 파일」"
    claim: "shared/ 파일을 심볼릭 링크로 싣는 방식의 설치본 거동 기록이다. 2026-08-17 실측 둘이 있다. ① --plugin-dir 로드에서는 링크가 링크로 유지된 채 대상에 도달했다. ② claude plugin marketplace add + install 로 만든 실제 설치 캐시(`~/.claude/plugins/cache/<marketplace>/<plugin>/<version>/`)에서는 «링크가 아니라, 대상의 실제 내용을 담은 일반 파일» 이 있었다. 즉 «설치 시점에 역참조해 실제 파일로 바꿔 넣는다». 2026-10-20 설계가 설치본 spec-distill 7.3.0 의 scripts/docreview_state.py 가 일반 파일임을 다시 확인했다. shared/README.md 는 «플러그인이 심볼릭 링크로 싣는 파일의 내용은 설치할 때 설치본에 들어간다» 와 «심볼릭 링크는 이 경계 자체를 바꾸지 않는다 — 넘는 시점을 런타임에서 설치 시점으로 옮길 뿐이다» 라고 적는다. 2026-09-21 python-floor 설계는 «물리 사본이어야 한다 — 링크면 .resolve() 가 shared/ 로 풀려» 라는 반례를 둔다. 다만 이 기록은 스크립트·실행 파일 실측이다. 링크로 싣은 마크다운이 SKILL.md 본문으로 읽히는지, 또 SKILL.md 자체를 심볼릭 링크로 만들 때 로더가 어떻게 읽는지는 기록에서 찾지 못했다. 이 레포는 SKILL.md 를 링크가 아니라 사본으로 둔다. Claude Code 판 번호는 그 두 기록에서 확인하지 못했다."
    touches: []
    decides: [OQ1]
  - id: RC11
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md ; plugins/spec-distill/skills/context-build/references/finishing.md ; shared/entry/check_invocation_surface.py"
    anchor: "reviewing-brief SKILL.md L12 `user-invocable: false` · finishing.md L233 `Skill spec-distill:reviewing-brief $PAYLOAD $AUDIT` · check_invocation_surface.py L128 / L185"
    claim: "모델만 부르는 내부 skill 은 레포 전체에서 reviewing-brief 하나뿐이다(Grep `user-invocable` 은 SKILL.md 에서 이 한 건). context-build 의 finishing.md 가 코드 펜스 안의 줄 `Skill spec-distill:reviewing-brief $PAYLOAD $AUDIT` 로 부른다(인자는 «주석이 아니라 호출 라인 위에» 두는 규칙). 이름은 동명사여야 하며 check_invocation_surface.py 가 검사한다. reviewing-brief 도 블록을 싣는다(11개 안). 「Skill 도구로 불러 읽힌다」는 방식의 실측 기록은 설계 문서에서 찾지 못했다. 메모리 색인에 «헤드리스는 Skill 거부는 낡음 — 2.1.325 에서 허용» 이라는 한 구절이 있을 뿐이다. 따로 둔 «공통 지침 skill» 이 압축 뒤에도 남는지, 불러야 읽히는 구조의 비용은 이 레포에 기록이 없다."
    touches: []
    decides: [OQ1]
  - id: RC12
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "## 늘 싣는 것 (항목 3 「같은 skill 그대로」) · ## 세션 담당자 / ### 세션 꼬리 · ## 사람 자리"
    claim: "지휘자의 담당자(따로 띄운 세션 또는 하위 agent)에게 블록이 직접 실리는 곳은 없다. 보내는 글 틀의 «늘 싣는 것» 11개(자리·흐름·같은 skill 그대로·미리 받은 답·임시 폴더·금지·트레일러·마지막 보고·스위트 잠금·판 번호·처분)에 쉬운 말 블록이 없다. 세션 길은 «보낸 글 파일» 에 세션 꼬리를 붙여 쓰고 담당자에게 «이 파일을 읽고 그대로 한다» 한 줄만 건네며, 담당자는 `hc run --bg … claude --model <모델> \"<파일> 를 읽고 그대로 한다.\"` 로 띄운 대화형 claude 세션이다. 그 세션이 같은 skill(항목 3)을 돌면 그 SKILL.md 의 블록이 그 세션 맥락에 들어간다. 그러나 블록 첫 문장이 «지시문·subagent 프롬프트·state 파일에는 적용하지 않는다» 라서 지휘자가 담당자에게 주는 글에는 적용 밖이다. 사람에게 가는 말은 경로가 다르다. 담당자는 사용자에게 직접 묻지 않고 «(a) 쉬운 요약 (b) 원문» 두 부분을 물음 파일로 돌려보내며(세션 꼬리, 사람 자리 절), 지휘자가 «지휘자 skill 의 쉬운 말 규칙 블록» 으로 사용자에게 옮긴다. 이 절은 선택지 수·순서·라벨을 그대로 두고 설명에 원문의 「고르면 무엇이 달라지나」 를 싣고 지휘자 의견은 선택지 밖 한 줄로 쓰고 「(권장)」 꼬리 규칙을 따르는 등 블록의 추천 줄과 맞물려 길게 적혀 있다. 즉 블록의 추천·대가 조항은 conductor-dispatch.md 의 relay 규칙과 예외 문장(옮긴 질문의 선택지 순서와 설명)으로 직접 묶여 있다. agent 정의 13개(plugins/spec-distill/agents/*.md)에 블록은 없다. epic-conductor/references/qg-review.md 도 qg 담당자 프롬프트에 «conductor-dispatch.md 의 늘 싣는 것 가운데 자리·임시 폴더·금지·스위트 잠금 줄» 만 싣는다고 적어 블록은 싣지 않는다."
    touches: []
    decides: [OQ1, OQ5]
unanswered: "글자 수 실측 불가(도구 제한: Read·Grep·Glob 만), 사본 크기는 줄 수(14줄)까지. 압축 뒤 `!` 사전 단계 출력과 Skill 로 불린 skill 본문이 남는지, 설치본 skill 의 `!` 로 읽은 파일에 권한 질문이 뜨는지, 공통 지침 skill 방식은 레포에 실측 기록이 없다. 설계 시점 Claude Code 판 번호도 문서에서 찾지 못했다. hook(SessionStart)이 압축 뒤 재주입되는지도 미확인으로 남아 있다."
~~~~~~

### 조사 2 — repo-researcher · R1 · 묶음 1

~~~~~~
제약 하나를 먼저 밝힌다. 이 세션에는 Bash 가 없어 Grep · Read · Glob 만 썼다. `git ls-files` 와 `git ls-files -s` 로 심볼릭 링크를 직접 확인하지 못했다. 그래서 링크 여부는 아래 RC11 처럼 간접 증거로만 적는다. 목록과 개수는 「얻음」 grep 으로 뽑은 것이다. 길이 때문에 `[Omitted long matching line]` 으로 잘린 줄이 있어, 개수는 «하한» 이다.

```yaml
repo_claims:
  - id: RC1
    path: "shared/tests/fixtures/ask-sites.tsv"
    anchor: "# 질문 자리 목록 — test_ask_recommendation.sh 가 읽는다. 한 줄에 경로<TAB>종류<TAB>앵커<TAB>끝<TAB>덮는 수<TAB>설명 수"
    claim: >
      질문 자리 «전수 목록» 의 정본이다. 183줄이고, 행은 모든 플러그인(spec-distill · quality-gates · project-init ·
      plugin-audit)과 shared/docreview 를 덮는다. 종류는 꼬리 · 지시 · 비움 · 출처꼬리 · 언급 · 떼기 여섯이다.
      「설명 수」 칸은 skill 글이 적은 선택지 설명의 수다. 꼬리 · 출처꼬리 행은 이 칸이 비면 ⑤ 로 막힌다.
      주석에 «설명을 스크립트가 지으면 설명 수 = 0, 그 꼴은 그 스크립트의 테스트가 잰다» 고 적혀 있다.
      → 고정 설명 자리를 전수로 찾으려면 이 tsv 의 설명 수 칸이 가장 빠르다.
    touches: []
    decides: [OQ2]
  - id: RC2
    path: "shared/tests/ask_recommendation.py"
    anchor: "def descriptions(kind, body, descs)"
    claim: >
      이 락(test_ask_recommendation.sh 의 본체)이 고정 설명 꼴을 강제한다. 설명 수 N 인 행은 범위 안에
      `description:` 값 N 개가 있어야 하고, 값마다 「얻음:」 · 「내줌:」 이 있어야 한다. 표 · 문장 꼴이면 「얻음:」 수와
      「내줌:」 수가 각각 N 이어야 한다. 어긋나면 ⑤ 다. `required()` 는 꼬리 행에 「(권장)」 · 「(Recommended)」 꼬리가
      있는지, 지시 행에 DIRECTIVE 문장 「권하는 쪽이 있으면 첫 자리로 옮기고 라벨 끝에 「(권장)」을 단다」 가 있는지,
      떼기 행에 STRIP 문장 「라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다」 가 있는지를 글자로 잰다.
      `check()` 는 `AskUserQuestion` 이 나온 모든 후보 줄이 어느 행에도 덮이지 않으면 ① 로 막는다.
      즉 새 질문 자리를 더하면 tsv 행도 더해야 한다.
    touches: []
    decides: [OQ2]
  - id: RC3
    path: "shared/style/plain-language.md"
    anchor: "모든 선택지의 설명을 「얻음: … · 내줌: …」 한 줄(길어도 세 줄)로 쓰고, 내줌은 그 선택이 틀렸다고 드러날 때 원인이 될 것 하나다."
    claim: >
      공통 지침 원본(6행 근처, 예시는 13행)이다. 같은 단락(「질문 하나에 결정 하나 … 추천이 있으면 그 선택지를 첫 자리에 두고 라벨
      끝에 「(권장)」을 단다 …」)이 아래 skill 들의 SKILL.md 에 «복사본» 으로 그대로 들어 있다. 줄은 plugin-audit 23, project-init 46,
      artifact-critique 51, quality-pipeline 54, context-build 25, epic-conductor 21, intent-sync 21, reviewing-brief 22,
      roadmap-draft 21, roadmap-status 21, spec-review 25 다. 예시 줄(「전: 설명 「더 낫다」 → 후: 「얻음: 겹치는 규칙을
      한 번에 고친다 · 내줌: 일이 커져 설계가 길어진다」」)도 같이 복사된다. 복사본이 원본과 같은지는 shared/tests/test_plain_language_block.sh
      (+ plain_language_block.py)가 잰다. 이 테스트는 이번 조사에서 본문을 읽지 않았다.
    touches: []
    decides: [OQ1, OQ4, OQ5]
  - id: RC4
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "「교체 (권장)」 — 얻음: 새 템플릿의 git 규칙과 문서로 맞춘다 · 내줌: 지금 쓰는 `## Git Workflow` 절과 git 규칙 파일이 새 템플릿으로 바뀐다"
    claim: >
      고정 설명이 가장 많이 박힌 skill 이다(최소 8개 질문 · 21개 설명). 줄 단위로 보면 73-75(교체 / git 규칙은 그대로 두고 헌장만 / 중단),
      83-85(AGENTS.md 로 옮기기 (권장) / CLAUDE.md 에 바로 쓰기 / 중단), 113-115(GitHub Flow · Git Flow · Trunk-based 표),
      131-133(Squash merge (권장) · Merge commit · Rebase), 136-137(더하지 않음 (권장) · 더하기), 144-145(release/v* (권장) · 커스텀 포맷),
      192(이대로 진행 (권장) · 더 묻기), 199-201(건너뛰기 (권장) · 계속 묻기 · 중단)이다. 253행은 grep 에서 잘려 못 읽었다.
      대표 원문은 「Squash merge (권장) — 얻음: PR 하나가 main 에 커밋 하나로 남아 기록이 깔끔하다 · 내줌: 가지 안의 낱개 커밋 기록이
      main 에서 사라진다」 이다. 시스템이 하는 일을 적은 글도 있고(중단 = 「아무 파일도 쓰지 않고 멈춘다」), 일반 문장도 있다
      (「기록이 깔끔하다」). 이 선택 뒤의 구현(Step 2 이후 파일 쓰기)은 읽지 않았다.
    touches: []
    decides: [OQ2]
  - id: RC5
    path: "plugins/plugin-audit/skills/plugin-audit/SKILL.md"
    anchor: "「여섯 축 전부」: 얻음: 여섯 축을 모두 감사해 빠진 축이 없다 · 내줌: 감사자 6 · 반박 최대 6 · codex 6회(설치 시)에 심층검증(지적마다 2회, 상한 없음)까지 가장 크게 돈다"
    claim: >
      plugin-audit 의 고정 설명은 83행(여섯 축 전부 · 축 골라서 · 중단 세 개)과 87행(다시 고르기 · 중단 두 개)이다. 50행은 잘려 못 읽었다.
      「여섯 축 전부」 의 내줌은 감사자 · 반박 · codex 호출 수를 숫자로 적는다. 이 수가 실제 dispatch 와 같은지는 이번에 읽지 않았다.
      「중단」 은 「아무것도 띄우지 않고 실행 디렉토리도 만들지 않는다」 로 적혀 있다.
    touches: []
    decides: [OQ2]
  - id: RC6
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "「지적만 받기로 진행」: 얻음: 모든 대상이 편집 없이 한 라운드 지적을 받는다 · 내줌: 어느 대상도 고쳐지지 않고 커밋도 남지 않는다"
    claim: >
      quality-gates 의 고정 설명은 134행(3개), 182행(실행 · 대상 변경 · 지적만 받기로 바꾸기 · 고치며 돌기로 바꾸기 · 취소, 5개),
      188행(비평자 1명 · 2명 · 3명, 3개), 355행(한 번 더 돌기 · 여기서 끝내기, 2개)이다. 22행은 잘려 못 읽었다.
      quality-pipeline 25행도 잘렸다. 「1명 / 2명 / 3명」 의 얻음 · 내줌은 「라운드마다 3명(codex 를 못 쓰면 2명)」 처럼
      호출 수를 적는다. 이 수가 실제 dispatch 수식과 같은지는 이번에 읽지 않았다. 그 수식은 355행에서
      「비평자 수 + 2(codex 를 못 쓰면 + 1)」 로 나오니 같은 수식을 쓰는 것으로 보인다.
    touches: []
    decides: [OQ2]
  - id: RC7
    path: "plugins/spec-distill/skills/context-build/references/finishing.md"
    anchor: "{label: \"확정하고 끝낸다 (권장)\", description: \"얻음: 확정을 저장하고 커밋해 brief 를 다음 작업의 입력으로 남긴다 · 내줌: 확정 후보에 안 고친 잘못이 있으면 확정으로 굳은 채 커밋된다\"}"
    claim: >
      spec-distill 안에서 고정 설명이 가장 많은 파일이다. 줄은 44-45(spec 하나로 · 나눈다), 309-311(계속 고친다 · 지금 목록으로 확정 · brief 만 종료),
      379-380(참고 전부 보기 · 접은 채로 둔다), 455-457(확정하고 끝낸다 (권장) · 확정 목록 수정 · brief만 종료),
      524-527(확정하고 /compact 후 brainstorming (권장) · /new · 수정 · 종료), 544(분해된 일의 ①② 설명을 「로드맵 잡기를 시작한다」 로 바꿔 쓰는 지시),
      546(둘째 질문의 「얻음: <제안 이유> · 내줌: <그 제안이 틀렸을 때 원인이 될 것 하나>」 틀 + 「brainstorming」 고정 설명)이다.
      같은 skill 의 saturation.md 35-44(연장 · 포화로 보고 종료 · 컨텍스트 쌓기 종료)와 state-file.md 52(이어 감 (권장) · 새로 시작)도 있다.
      대표 원문은 「확정하고 /compact 후 brainstorming (권장)」의 「얻음: 확정을 저장하고 맥락을 비워 brainstorming 을 넓게 시작한다 ·
      내줌: 이 대화의 세부는 요약과 brief 에 적힌 것만 넘어간다」 이다. 한 설명은 일부가 «고르면 도는 일»(저장 · 커밋 · /compact 안내)이고
      일부가 효과 서술(넓게 시작한다)이다.
    touches: []
    decides: [OQ2]
  - id: RC8
    path: "plugins/spec-distill/references/proceed-gate.md"
    anchor: "| ① | 권장 핸드오프 — 맨 `/compact` 와 다음 세션 줄을 노출하고 **턴 종료** | 얻음: 맥락을 비우고 다음 단계를 넓게 시작한다 · 내줌: 이 대화의 세부는 요약과 문서에 적힌 것만 넘어간다 |"
    claim: >
      proceed 게이트 표(34-37행, ①②③④)다. 이 표가 «정본» 이고, 같은 꼴의 표가 skill 안에도 복제돼 있다. intent-sync/SKILL.md 1191-1194 와
      1196(둘째 질문 때 ①② 설명을 「다음 단계」 로 바꿔 쓴다), spec-review/SKILL.md 707-710 이 그것이다. 표의 동작 칸은 시스템이 하는 일
      (「턴 종료」, 「상태 보존하고 종료」)이고, 설명 칸은 그 효과다. 예로 ④ 의 동작은 「멈춤 — 상태 보존하고 종료」, 설명은 「지금 상태를 그대로 둔다 ·
      다음 단계가 시작되지 않고 다시 불러야 이어진다」 다. ③ 은 spec-review 에서 「후속 질문으로 revise per findings / context-build 재진입 /
      사용자 직접 편집 분기」 로 갈라지는데, 설명은 「넘기기 전에 지적대로 설계를 고칠 길이 열린다」 다. 이 ③ 설명은 갈래 이름 없이 한 문장으로 일반화돼 있다.
      proceed-gate.md 45 · 56 · 60행은 잘려 못 읽었다(둘째 질문 · 지휘자 아래 승인 질문으로 추정).
    touches: []
    decides: [OQ2]
  - id: RC9
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "「이 에픽을 멈춘다」: 얻음: 고치지 않은 채 머지되는 일이 없다 · 내줌: 이 에픽이 서고 다시 불러야 이어진다"
    claim: >
      qg-review.md 에는 얻음 · 내줌 설명이 둘 박혀 있다. 246-248(다시 돌려보낸다 · 반박을 받아들이고 남긴 지적으로 적는다 · 이 에픽을 멈춘다)과
      253-255(한 번 더 돌려보낸다 · 남은 지적을 적고 머지 준비로 간다 · 이 에픽을 멈춘다)다. 반면 401행은 「이 질문의 선택지 설명은
      얻음 · 내줌 꼴을 쓰지 않는다 — qg 의 꼴을 따른다」 라고 적어, 얻음 · 내줌 꼴에서 명시적으로 빠진 질문(의도 점검 질문,
      ask-sites.tsv 170행)이 있다. 이 줄은 앞뒤 문맥까지 읽지는 않았다.
      epic-conductor/SKILL.md 97행(읽기만 (권장) · 넘겨받기), conductor-state-branch.md 174행(지운다 · 남겨 둔다 — 설명은 「얻음: … · 내줌: …」 한 줄씩이라고만 쓰고 원문은 없다),
      redecompose.md 60-62(이대로 다시 나눈다 (권장) · 고치기 · 그만둔다), trivia-escape.md 23-24(그대로 (권장) · 전체 과정으로),
      roadmap-draft/SKILL.md 83, spec-review/SKILL.md 651 · 716 · 717, intent-sync/SKILL.md 178-179 · 217 · 547 · 611, reviewing-brief/SKILL.md 172 에도
      같은 꼴이 있다. 이 모두는 skill 글에 «박힌» 설명이다(스크립트가 짓지 않는다).
    touches: []
    decides: [OQ2]
  - id: RC10
    path: "shared/docreview/scripts/docreview_ask.py"
    anchor: "FIXED_DESC = {"
    claim: >
      스크립트가 선택지 설명 문자열을 «지어 내는» 자리(그중 하나)다. 코드 주석은 「고정 설명 — 결과가 정해진 선택지마다 (평문, 얻음 · 내줌).
      문구는 엔진이 그 선택으로 실제로 하는 일이다(`cmd_decide` 의 hold · post 갈래와 `_rg_held_decide`)」 라고 적는다.
      원문 7개 키(평문 | 얻음 · 내줌)는 다음과 같다.
      hold = 「지금 정하지 않는다 — 이 지적은 승인을 더 막지 않고 리뷰가 다시 묻지 않는다」 | 「얻음: 지금 정하지 않고 넘어간다 · 내줌: 이 지적은 승인을 더 막지 않고 리뷰가 다시 묻지 않는다」.
      post_adopt = 「바뀐 글을 받아들인다 — 되돌릴 의무가 끝나고 리뷰가 다시 확인하지 않는다」 | 「얻음: 바뀐 글이 그대로 남는다 · 내줌: 허가 없이 바뀐 글을 받아들여 되돌릴 의무가 끝난다」.
      post_reject = 「바뀐 글을 이전 글로 되돌려야 한다 — 다음 라운드가 확인할 때까지 승인이 막힌다」 | 「얻음: 허가 없이 바뀐 글이 이전 글로 돌아간다 · 내줌: 손으로 되돌려야 하고 다음 라운드가 확인할 때까지 승인이 막힌다」.
      extra_open = 「상한 밖 리뷰를 한 번 더 돈다」 | 「얻음: 고친 글을 리뷰가 한 번 더 본다 · 내줌: 상한 밖 라운드를 한 번 더 돌아 다음 단계가 그만큼 늦어진다」.
      extra_skip = 「추가 라운드를 열지 않는다 — 남은 항목은 이 게이트에서 정한다」 | 「얻음: 리뷰를 이 라운드에서 닫는다 · 내줌: 마지막으로 고친 글은 리뷰가 다시 보지 않는다」.
      to_options = 「추가 라운드 없이 다음 단계 질문으로 간다」 | 「얻음: 리뷰를 닫고 다음 단계 질문으로 간다 · 내줌: 마지막으로 고친 글은 리뷰가 다시 보지 않는다」.
      approve_with_open = 「열린 지적 %d개를 둔 채 다음 단계 질문으로 간다」 | 「얻음: 리뷰를 닫고 다음 단계로 간다 · 내줌: 열린 지적 %d개가 풀리지 않은 채 넘어간다」.
      그 밖의 고정 문구는 KEEP_GAIN = 「지금 글이 그대로 남는다」(「그대로 둔다」 · 「적용하지 않음」 의 얻음 칸), 선택지 라벨
      EXTRA_CHOICES_READY = (「추가 라운드 1회 열기」, 「진행 옵션으로」), EXTRA_CHOICES_OPEN = (「열기」, 「열지 않음」), FIX_CHOICES = (「적용」, 「적용하지 않음」) 이다.
      `fixed_desc_line` 이 「<라벨> = <평문> | <얻음 · 내줌>」 한 줄로 내보낸다(174-176행). `ask_material` 은 그 줄을 「고정 설명: 」 머리로 싣는다(205-206행).
      docreview_state.py 2630-2632 의 `_ASK_FIXED_KEY` 가 결정 종류를 키에 잇는다(pre 는 hold 만, post 는 adopt → post_adopt, reject → post_reject, hold → hold).
      docreview_state.py 2716 은 `fixed_desc_line(APPROVE_WITH_OPEN % n, "approve_with_open", n)` 을 부른다.
      이 설명들이 실제 동작과 같은지는 `cmd_decide` / `_rg_held_decide` 를 읽어 대조하지 않았다. 주석의 주장만 확인했다.
    touches: []
    decides: [OQ2]
  - id: RC11
    path: "shared/docreview/scripts/docreview_ask.py"
    anchor: "plugins/spec-distill/scripts/docreview_ask.py · plugins/quality-gates/scripts/docreview_ask.py (읽힘)"
    claim: >
      원본은 shared/docreview/scripts/docreview_ask.py 한 벌이다. plugins/spec-distill/scripts/docreview_ask.py 와
      plugins/quality-gates/scripts/docreview_ask.py 는 Read 로 읽히고 첫 3줄이 원본과 같다. 그런데 Glob 은 plugins 아래에서 seed_edit_screen.py 만 찾고
      docreview_ask.py 는 못 찾았다. Glob 이 심볼릭 링크를 건너뛰므로 «링크일 가능성이 높다». `git ls-files -s` 의 mode 120000 으로 확정하지는 못했다.
      plugin-audit · project-init 의 scripts/ 에는 `*ask*` 파일이 없다(Glob 0건, 단 이것도 링크를 못 본다).
      plugins/spec-distill/README.md 의 84 · 100행이 이 이름을 언급한다고 grep 은 잡았지만 줄이 잘려 문맥은 못 읽었다.
      그 밖에 이름 언급이 있는 파일은 shared/tests/test_docreview_ask.sh, shared/tests/fixtures/docreview/cases_ask.sh, plugins/spec-distill/tests/test_ask_material_wiring.sh 다.
    touches: []
    decides: [OQ1, OQ2]
  - id: RC12
    path: "plugins/spec-distill/scripts/seed_edit_screen.py"
    anchor: "KEEP_HEAD = \"얻음: 편집이 남는다(%s · 고친 이유(저자가 댐): \""
    claim: >
      이 스크립트도 설명 문자열을 짓는다(spec-distill 에만 있다. Glob 이 찾았으니 실파일로 보인다).
      원문은 다음과 같다.
      KEEP_HEAD = 「얻음: 편집이 남는다(%s · 고친 이유(저자가 댐): 」, KEEP_TAIL = 「) · 내줌: 틀린 편집도 남는다」.
      REVERT_DESC = 「얻음: 기준 사본의 글로 돌아간다 · 내줌: 편집이 고친 것도 사라진다 — 지적을 고친 편집이면 그 지적은 안 고친 채 남는다」.
      MULTI_QUESTION = 「그대로 둘 곳을 고르세요. 고르지 않은 곳은 되돌립니다. 전부 되돌리려면 기타 칸에 적어 주세요.」.
      `keep_desc(v, width)` 는 KEEP_HEAD + 이유 줄(`docreview_advice.clip` 으로 줄임) + KEEP_TAIL 이다(312-317행).
      `build_questions` 는 라벨 「그대로 둔다」 · 「<n>번 그대로 둔다」 와 「되돌린다」 를 짓는다. 추천이면 라벨 끝에 「 (권장)」 을 붙이고
      추천 선택지를 맨 앞으로 옮긴다(326 · 336-341행). 질문 글은 「저자 편집 1곳을 그대로 둘까요?」 이거나
      「편집 <처음>–<끝> 가운데 …」 다(327 · 345행). `_unmark` 는 이유 글 속의 「얻음:」 · 「내줌:」 을 「얻음 :」 · 「내줌 :」 으로 바꿔 설명 꼴이 흐려지지 않게 한다(307-309행).
      글자 핀은 plugins/spec-distill/tests/test_seed_edit_screen.sh 488-519 · 544 에 있다(KEEP_GIVE='내줌: 틀린 편집도 남는다',
      REVERT='얻음: 기준 사본의 글로 돌아간다 · …' 를 assert_eq 로 비교하고, 설명 길이 ≤ 110 도 잰다). ask-sites.tsv 94행의 주석이
      이 스크립트의 설명은 설명 수 0 이고 꼴은 그 테스트가 잰다고 적는다.
    touches: []
    decides: [OQ2]
  - id: RC13
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "답은 라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다. 고른 덩어리는 「그대로 둔다」 로, 같은 질문의 고르지 않은 덩어리는 「되돌린다」 로 옮긴다"
    claim: >
      「고르면 X 가 돈다」 의 사례다. seed_edit_screen 질문에서 «되돌린다» 를 고르면 처분 펜스가 `REVERT_IDS` 에 번호를 모아
      `python3 "$SD/scripts/seed_edit_diff.py" revert "$SEED_BASE" "$SEED_ABS" --ids "$REVERT_IDS"` 를 돌린다(SKILL.md 1006-1049행). 라벨 비교는
      `되돌린다) REVERT_IDS=... ;; "그대로 둔다") : ;;` 의 case 문이다(1024-1025행). 「그대로 둔다」 는 아무것도 하지 않는다(`:`).
      REVERT_DESC 의 「기준 사본의 글로 돌아간다」 는 revert 의 동작과 맞고, 「그대로 둔다」 의 「편집이 남는다」 도 no-op 과 맞는다.
      다만 revert 서브커맨드 본문(seed_edit_diff.py)은 읽지 않았다. 여러 개 고르기(multi)에서는 고르지 않은 덩어리를 되돌림으로 옮기는 규칙이 skill 글에 있다.
      그 규칙이 틀리면 «고르지 않음 = 되돌림» 이 되어 설명과 어긋날 수 있다. 「기타」 가 비었거나 모호하면 처분하지 않고 되묻는다(994행).
    touches: []
    decides: [OQ2, OQ5]
  - id: RC14
    path: "plugins/spec-distill/skills/context-build/references/steelman.md"
    anchor: "「유지」: 얻음: 의심한 방향을 그대로 두고 컨텍스트 쌓기를 잇는다 · 내줌: 대안이 더 맞았다면 대안을 기각한 채 원안이 굳는다"
    claim: >
      의심 게이트 질문(92행, 한 물리 줄)의 설명 원문 네 개다.
      「유지」: 얻음: 의심한 방향을 그대로 두고 컨텍스트 쌓기를 잇는다 · 내줌: 대안이 더 맞았다면 대안을 기각한 채 원안이 굳는다.
      「보완」: 얻음: 방향은 두고 반박된 전제만 버려 고친다 · 내줌: 뿌리가 틀렸다면 덧댄 방향이 그대로 남는다.
      「전환」: 얻음: 대안 쪽으로 방향을 바꿔 컨텍스트 쌓기를 잇는다 · 내줌: 원안을 기각하게 돼, 원안이 맞았다면 그쪽 근거가 버려진다.
      「보류」: 얻음: 아무것도 버리지 않고 대안을 열린 질문으로 남긴다 · 내줌: 방향이 정해지지 않아 뒤 라운드에서 다시 물어야 한다.
      같은 줄에 「보완을 고른 뒤 버릴 것을 되묻는 질문은 내줌에 담지 않는다」 가 있다. 선택지는 「고정 순서」 유지 / 보완 / 전환 / 보류이고
      「추천을 첫 자리로 옮기지 않는다」 이다. 추천은 라벨 뒤 `(builder 추천)` · `(orchestrator 추천)` · `(builder·orchestrator 추천)` ·
      `(builder 추천 · 전제 충돌 없음)` 으로만 표시한다. 「도구·라운드 규약의 `(Recommended)`·`(권장)` 접미사는 붙이지 않는다」.
      이 질문은 선택지 «순서» 와 «추천 표시 꼴» 에서 공통 지침(추천을 첫 자리 + 「(권장)」)과 다르다. 이것이 ask-sites.tsv 40행에서
      「출처꼬리」 종류(앵커 「추천)」)로 따로 잡히는 이유다. 고르면 뒤따르는 일은 같은 파일 100-105행에 있다. verdict 마다
      audit §5 에 `kept` / `switched` / `refined` / `deferred` 항목을 쓰고, 보류는 `- 보류 — … → §3 OQ<k>` 로 §3 OQ 에도 박제한다.
      (87-92 · 100-105 · 129-130행을 읽었다.)
    touches: []
    decides: [OQ2, OQ5]
  - id: RC15
    path: "plugins/spec-distill/tests/test_conducting_interview_stage.sh"
    anchor: "steelman_q=\"$(grep -m1 '^- \\*\\*질문\\*\\*' <<<\"$r3_block\")\""
    claim: >
      의심 게이트 «순서와 추천 표시» 를 글자 핀으로 잡는 테스트다(820-882행). 순서는 AC6(821-826행)이 `유지(kept)` · `보완(refined)` · `전환(switched)` · `보류(deferred)` 와
      `유지 / 보완 / 전환 / 보류` 를 grep -qF 로 잰다. 질문 줄 리터럴 7개는 836-843행이고, 하나는 `**고정 순서** 유지 / 보완 / 전환 / 보류 — 추천을 첫 자리로 옮기지 않는다` 다.
      금지 문장 밖의 `(Recommended)` · `(권장)` 부재 락은 849-852행이고, orchestrator 줄 형식 핀은 855행이다.
      **이 테스트는 얻음 · 내줌 설명 네 개의 글자는 핀하지 않는다.** 이 파일의 grep 으로는 「의심한 방향」 · 「대안이 더 맞았다면」 이 0건이다. 그 글자의 «꼴»
      (설명 수 4 · 얻음 4 · 내줌 4)은 ask_recommendation.py 가 ask-sites.tsv 40행(출처꼬리, 설명 수 4)으로 잰다(RC1 · RC2). 그 밖에 steelman.md 를 읽는 테스트 파일은
      test_end_gates.sh · test_seed_at_path_handoff.sh · test_research_claims_contract.sh · test_interview_raw_source_entry.sh 다.
      이 넷은 steelman.md 를 열기는 하지만 의심 게이트 설명 글자를 핀하는지는 확인하지 않았다. 다른 5개 이상의 `*.sh` 가 같은 줄을 코퍼스로 쓰는지도 전수 확인하지 않았다.
    touches: []
    decides: [OQ2, OQ5]
  - id: RC16
    path: "plugins/spec-distill/scripts/human_lines.py"
    anchor: "def clean_label(text: str) -> str:"
    claim: >
      «라벨을 글자로 읽는» 스크립트 쪽 자리다. `RECOMMENDED_TAILS = ("(권장)", "(Recommended)")`(29행)이고 `clean_label` 은 끝에 이 꼬리가 있으면 떼고 rstrip 한다(144-149행).
      `render` 가 그 이름을 「- <kind> · <date> · 「<label>」 …」 기록 줄로 쓴다(139-141행). `RECOMMENDED = "(권장)"` 은 28행에 있다.
      누가 `clean_label` 을 부르는지는 따라가지 않았다. spec-distill/scripts 에서 「(권장)」 · 「Recommended」 글자를 가진 스크립트는 이 파일과 seed_edit_screen.py 둘뿐이다.
      project-init · plugin-audit · quality-gates 의 스크립트에는 라벨 비교가 없다(plugin-audit/scripts/run-own-tests.sh 의 「권장」 은 timeout 유틸 이야기라 무관).
    touches: []
    decides: [OQ5]
  - id: RC17
    path: "plugins/spec-distill/skills/context-build/references/finishing.md"
    anchor: "끝 질문의 답은 라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다."
    claim: >
      skill «문장» 이 라벨을 글자로 읽는 자리다. 문장은 「라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다」 라고 모델에게 지시한다. 이 문장은 finishing.md 에서
      52 · 382 · 464 · 655행에 있다(246행은 잘려 못 읽었다). 같은 문장이 있는 곳은 아래와 같다.
      saturation.md 35행(「(라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다)」),
      intent-sync/SKILL.md 217 · 611 · 993행, spec-review/SKILL.md 651행(더 있다), roadmap-draft/SKILL.md 83행, trivia-escape.md, redecompose.md, qg-review.md,
      shared/docreview/references/reviewing-document.md 등이다. 비교 대상 이름은 질문마다 다르다. 예로 context-build 의 「확정하고 끝낸다」 · 「확정 목록 수정」 · 「brief만 종료」,
      「계속 고친다(2번 더)」 · 「지금 목록으로 확정」 · 「brief 만 종료」, 「spec 하나로」 · 「나눈다 — 확정 뒤 로드맵 잡기로」,
      intent-sync 의 「감싼다」 · 「멈춘다」 · 「그대로 둔다」 · 「되돌린다」 · 「적용」 · 「적용하지 않음」 이 그렇다.
      shell 의 case 문(RC13의 `되돌린다) … ;; "그대로 둔다") : ;;`)이 스크립트가 라벨 글자로 갈라지는 유일한 확인된 자리다.
      ask-sites.tsv 의 「떼기」 행(RC1)이 «뗀 이름으로 읽는다» 문장이 질문 범위에 있는지를 전수로 잰다.
    touches: []
    decides: [OQ2, OQ5]
unanswered: >
  ① 고정 설명이 «고른 뒤 실제 동작» 과 일치하는지는 RC13(seed_edit 되돌린다)과 RC14(의심 게이트 → audit §5 기록)만 구현까지 읽었다.
  나머지(project-init 21개 · plugin-audit · artifact-critique 13개 · finishing.md · proceed-gate 등)는 설명 원문만 읽었고 선택 뒤 구현은 읽지 않았다.
  ② 줄이 잘려 읽지 못한 곳: plugin-audit/SKILL.md 50, project-init/SKILL.md 253, artifact-critique/SKILL.md 22, quality-pipeline/SKILL.md 25,
  proceed-gate.md 45 · 56 · 60, finishing.md 106 · 246, conducting-manual.md 13, conducting-step-1.md 5, conducting-step-3.md 5 · 9 · 10, context-build/SKILL.md 39,
  intent-sync/SKILL.md 39 · 1198, epic-conductor/SKILL.md 37, reviewing-brief/SKILL.md 271, roadmap-draft/SKILL.md 35 · 134, roadmap-status/SKILL.md 37,
  spec-review/SKILL.md 42 · 291 · 714 · 783, roadmap-draft/references/pr-merge.md 103. 플러그인별 설명 개수는 이 줄들을 뺀 하한이다.
  ③ docreview_ask.py 사본이 심볼릭 링크인지는 git mode 로 확정하지 못했다(Bash 없음).
  ④ docreview_ask.py · docreview_state.py 의 `cmd_decide` / `_rg_held_decide` 본문을 읽어 FIXED_DESC 와 실제 동작을 대조하지 않았다.
```

**나머지를 찾는 grep 식.** 레포 루트에서 돌린다. Grep 도구는 심볼릭 링크를 건너뛰므로 `git grep` 이나 `rg --follow` 를 쓰면 링크도 본다.
- 고정 설명 자리 전수는 `git grep -n "얻음:" -- plugins shared ':!*/tests/*' ':!*CHANGELOG.md'` 이다. 실제 선택지 설명만 고르려면 `description: "얻음` · `— 얻음:` · `「[^」]+」: 얻음:` · `| 얻음:` 꼴을 따로 센다.
- 공통 지침 복사본은 `git grep -n "모든 선택지의 설명을 「얻음" -- plugins shared` 로 센다. 위 RC3 의 11개 skill 과 원본 1개, 합계 12줄이 나와야 한다.
- 스크립트가 짓는 설명은 `git grep -nE "얻음|내줌" -- 'plugins/*/scripts/*' 'shared/*/scripts/*'` 와 `git ls-files -s | grep -E "docreview_ask|seed_edit_screen"` 로 찾고, mode 120000 이면 링크다.
- 라벨을 글자로 읽는 자리는 `git grep -nE "꼬리를 뗀|RECOMMENDED_TAILS|clean_label|\(권장\)" -- plugins shared ':!*/tests/*'` 로 찾고, 셸의 case 라벨 비교는 `git grep -nE "^\s*(\"?[가-힣]+[^)]*\)|[가-힣]+\))" -- 'plugins/*/skills/*/SKILL.md'` 를 보조로 쓴다.
- 질문 자리 전수 목록은 shared/tests/fixtures/ask-sites.tsv 의 행(183줄)이고, 목록에 없는 `AskUserQuestion` 줄은 ask_recommendation.py 가 ① 로 막는다.

**플러그인별 개수.** `git grep -c "얻음"` 에서 CHANGELOG · tests 를 뺀 파일별 개수는 아래와 같다.

| 플러그인 | 파일별 개수 |
|---|---|
| plugin-audit | SKILL.md 5 |
| project-init | SKILL.md 23 |
| quality-gates | artifact-critique 7 · quality-pipeline 3 |
| spec-distill (skills) | context-build SKILL 5 · finishing 17 · saturation 3 · state-file 1 · steelman 1 · epic-conductor SKILL 4 · qg-review 6 · intent-sync 14 · reviewing-brief 4 · roadmap-draft 5 · pr-merge 1 · roadmap-status 3 · spec-review 13 |
| spec-distill (references) | proceed-gate 6 · redecompose 3 · trivia-escape 2 · conducting-manual 1 · conducting-step-1 1 · conducting-step-3 3 · conductor-state-branch 1 |
| spec-distill (scripts) | seed_edit_screen.py 4 |
| shared | docreview_ask.py 8 · plain-language.md 2 · reviewing-document.md 1(줄이 잘려 문맥은 못 읽음) |

위 개수에는 공통 지침 복사본 줄이 섞여 있다. 복사본은 파일마다 두 줄(지침 단락 + 「예) 전: 설명 「더 낫다」」)이다.

**RC3 의 복사본 근거.** 복사본이 두 줄이라는 것은 plugin-audit 23 · 30행, project-init 46 · 53행, context-build 25 · 32행, intent-sync 21 · 28행, spec-review 25 · 32행 등에서 확인했다.

주요 파일 경로(절대):
- /Users/jeonghokim/Downloads/devbrew/shared/tests/fixtures/ask-sites.tsv
- /Users/jeonghokim/Downloads/devbrew/shared/tests/ask_recommendation.py
- /Users/jeonghokim/Downloads/devbrew/shared/style/plain-language.md
- /Users/jeonghokim/Downloads/devbrew/shared/docreview/scripts/docreview_ask.py
- /Users/jeonghokim/Downloads/devbrew/plugins/spec-distill/scripts/seed_edit_screen.py
- /Users/jeonghokim/Downloads/devbrew/plugins/spec-distill/scripts/human_lines.py
- /Users/jeonghokim/Downloads/devbrew/plugins/spec-distill/skills/context-build/references/steelman.md
- /Users/jeonghokim/Downloads/devbrew/plugins/spec-distill/tests/test_conducting_interview_stage.sh
- /Users/jeonghokim/Downloads/devbrew/plugins/spec-distill/tests/test_seed_edit_screen.sh
~~~~~~

### 조사 3 — repo-researcher · R1 · 묶음 1

~~~~~~
```yaml
repo_claims:
  - id: RC1
    path: "shared/style/plain-language.md"
    anchor: "「질문 하나에 결정 하나. … 추천이 없으면 아무 표시도 쓰지 않는다. 질문 없이 한쪽을 권하는 글에는 그 대가를 한 구절 붙인다.」(6행)"
    line: 6
    claim: >
      선택지 규칙 원문 전문(6행): 「질문 하나에 결정 하나. 선택지 이름은 짧은 쉬운 말로, 설명에는 고르면 무엇이 달라지는지만 쓴다. 본문에 없던 주제를 선택지에서 꺼내지 않는다. 추천이 있으면 그 선택지를 첫 자리에 두고 라벨 끝에 「(권장)」을 단다 — 여럿이면 모두. 추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다 — 질문 위 글은 안 보일 수 있다. 모든 선택지의 설명을 「얻음: … · 내줌: …」 한 줄(길어도 세 줄)로 쓰고, 내줌은 그 선택이 틀렸다고 드러날 때 원인이 될 것 하나다. 추천이 없으면 아무 표시도 쓰지 않는다. 질문 없이 한쪽을 권하는 글에는 그 대가를 한 구절 붙인다.」
      내줌의 정의는 이 문장 하나뿐이다 = 「그 선택이 틀렸다고 드러날 때 원인이 될 것 하나」. 「얻음」 은 별도 정의가 없다.
      「표준 용어」 기준을 정한 문장은 이 파일에 없다(Grep 「표준」 미확인 — 이 파일 전문을 읽어 확인: 15줄뿐이고 해당 문장 없음).
    touches: []
    decides: [OQ3, OQ4, OQ5]
  - id: RC2
    path: "shared/style/plain-language.md"
    anchor: "「추천 표시와 대가 표기는 그 자리에서도 이 블록을 따른다 — 옮긴 질문의 선택지 순서와 설명, steelman 질문의 선택지 순서와 출처 표지만 예외다.」(3행) · 예) 전: 설명 「더 낫다」 → 후: 「얻음: 겹치는 규칙을 한 번에 고친다 · 내줌: 일이 커져 설계가 길어진다」(13행)"
    line: 3
    claim: >
      3행은 이 블록의 적용 범위 문장 안에 있다. 「아래 절차가 출력 형식·원문 보존·분량을 따로 정한 자리에서는 그 절차를 따른다. 추천 표시와 대가 표기는 그 자리에서도 이 블록을 따른다 — (예외 둘)」 와 「부른 skill 이 메시지 모양을 정한 대화(예: brainstorming)에서는 그 skill 을 따르고, 이 블록은 낱말에만 적용한다」.
      즉 추천 · 얻음/내줌 은 자리별 절차보다 우선하고, 예외는 옮긴 질문(순서 · 설명)과 steelman(순서 · 출처 표지)뿐이다.
      예시 줄은 13행 하나이며 얻음/내줌 예시는 이것 하나다. 예시 줄 11 · 12행은 다른 규칙(상태 · 이상 없음)의 예다.
      블록은 begin/end 표시 줄(1 · 14행)로 싸여 있다.
    touches: []
    decides: [OQ1, OQ4, OQ5]
  - id: RC3
    path: "shared/tests/ask_recommendation.py"
    anchor: "def check(root, files, sites) · def required(kind, body) · def descriptions(kind, body, descs) · TAIL_RE · GAIN, GIVE = \"얻음:\", \"내줌:\""
    line: 168
    claim: >
      판정 본체(정본 원본, 보통 파일). 입력: 리포 루트 · 후보 파일 목록 · ask-sites.tsv. 출력: `ok …` / `no ①~⑤ <경로>:<줄> …`, rc 0 = 판정 완료, rc 2 = 인자/읽기 실패.
      세는 것: (a) 후보 줄 = 후보 파일에서 문자열 `AskUserQuestion` 이 든 줄. 단위는 줄이 아니라 도구 이름이 나온 자리.
      (b) 질문 행(꼬리 · 지시 · 비움 · 출처꼬리)마다 앵커(파일에서 정확히 1회)부터 `끝`(없으면 앵커가 든 문단)까지를 범위로 잡고 범위 안 자리 수를 「덮는 수」 칸과 비교.
      (c) 종류별 필수 글자: 꼬리 = 정규식 `(?<!「)\((?:권장|Recommended)\)`(범위에 `label:` 키가 있으면 label 값 안에서만 센다), 지시 = 문장 「권하는 쪽이 있으면 첫 자리로 옮기고 라벨 끝에 「(권장)」을 단다」, 비움 = 「추천을 달지 않는다 — 」 가 있고 꼬리는 없음, 출처꼬리 = 「추천)」, 떼기 = 「라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다」.
      (d) 「설명 수」 N(꼬리 · 지시 · 출처꼬리 행에만, 0 이면 보지 않음): label: 꼴이면 `description:` 값이 정확히 N 개이고 값마다 「얻음:」 · 「내줌:」 이 있어야 하고, 표 · 문장 꼴이면 범위 안 「얻음:」 수와 「내줌:」 수가 각각 N. 꼬리 · 출처꼬리 행은 이 칸이 비면 ⑤.
      실패 번호: ① 도구 이름 자리가 어느 행에도 안 덮임 / 질문 행 범위 안 자리 수 ≠ 덮는 수 / 언급 행 줄에 도구 이름이 둘 이상. ② 목록 줄 칸 수 불일치 · 모르는 종류 · 앵커 없음/중복/빈 값 · 끝 없음 · 범위가 다른 질문 행의 앵커를 넘음 · 칸 값이 수가 아님. ③ 종류 필수 글자 없음. ④ 후보 줄 0개(공허한 통과 방지). ⑤ 설명 수 불일치 · 얻음/내줌 누락 · 꼬리/출처꼬리 행의 설명 수 칸 비어 있음.
      세지 않는 것(설계가 스스로 인정): 내줌의 내용이 맞는지 · 문장 표현 · 추천이 옳은지. 글자의 유무와 개수만 본다. label 키 판정은 앞 글자만 보는 정규식이라 우회가 남는다고 코드 주석에 적혀 있다(설계 미룸 표).
    touches: []
    decides: [OQ2, OQ5]
  - id: RC4
    path: "shared/tests/test_ask_recommendation.sh"
    anchor: "derive_git() … FIND_N … assert_contains \"$FX_OUT\" 'no ⑤ doc.md:191 꼬리 「로-질문:」' … python3 ask_recommendation.py \"$ROOT\" \"$LIST\" …/ask-sites.tsv"
    line: 1
    claim: >
      셸 래퍼. 머리 `# guards:` 가 후보 글롭 넷(plugins/*/skills/*.md · plugins/*/references/*.md · plugins/*/agents/*.md · shared/*/references/*.md)과 ask_recommendation.py · ask-sites.tsv · fixtures/ask_recommendation/* 를 덮는다(qg 차등 테스트 선택용).
      하는 일: (1) git ls-files 로 후보 파일을 도출하되 심볼릭 링크는 뺀다(`[ -L ]`) · tests 경로 제외. (2) find 도출 수와 git 도출 수가 같은지(④) · 후보 줄이 0이 아닌지. (3) fixtures/ask_recommendation/{doc.md,sites.tsv,expected.txt} 로 모듈 자체 시험 — 열 경우(꼬리 ok · Recommended ok · label 꼴 얻음/내줌 ok · 표 꼴 ok · 설명 수 빈 행 ⑤ · 떼기 ③ · 출처꼬리 ③ · 언급 둘 ①)와 후보 0 이면 ④ 한 줄. (4) 실제 레포를 실제 ask-sites.tsv 로 돌려 `ok`/`no` 줄마다 한 단언.
      실패하는 때: 후보 파일 `.md` 에서 질문 문구 · 앵커 글자 · 「(권장)」 라벨 · 「얻음:」/「내줌:」 수를 바꾸거나 `AskUserQuestion` 줄을 옮기거나 새로 넣을 때(ask-sites.tsv 가 앵커를 잃거나 덮는 수가 어긋남). 머리 주석의 한계 둘 — 모델이 즉석에서 만드는 질문은 정본 규칙만이 집행 · 도구 이름 없이 문장으로만 묻는 새 질문 자리는 후보로 안 뽑힘.
      test-value-audit 판정: 0.3초 · 「둠」 · 거짓 실패 위험 「높음 — 질문 문구를 다듬거나 AskUserQuestion 줄을 옮기면 ask-sites.tsv 행과 어긋나 깨진다」(verdicts.tsv:278, rows.md:5326).
    touches: []
    decides: [OQ2]
  - id: RC5
    path: "shared/tests/fixtures/ask-sites.tsv"
    anchor: "# 경로	종류	앵커	끝	덮는 수	설명 수 (4행) · 머리 주석 1–6행"
    line: 4
    claim: >
      원본(보통 파일). 6칸 TAB: 경로 · 종류 · 앵커(파일에서 정확히 1회 나오는 한 줄 안 글자) · 끝(비면 앵커가 든 문단) · 덮는 수(질문 행 범위 안 AskUserQuestion 자리 수, 언급 행이 맡은 것 제외, 비면 0) · 설명 수(skill 글이 적은 선택지 설명 개수 — 채우면 설명마다 얻음 · 내줌 확인, 스크립트가 설명을 지으면 0).
      종류 뜻(코드 기준): 꼬리 = 라벨에 「(권장)」/「(Recommended)」 가 박힌 고정 질문(설명 수 필수). 지시 = 권하는 쪽이 그때그때 갈려 지시 문장이 있는 질문. 비움 = 추천을 일부러 비우는 질문(「추천을 달지 않는다 — 」 문구 필수, 라벨 꼬리 금지). 출처꼬리 = steelman 의 「(<누가> 추천)」 표지(설명 수 필수). 언급 = 도구 이름만 말하는 줄 — 도구 자리 하나를 맡고 표시를 요구하지 않음. 떼기 = 고른 라벨로 갈래를 나누는 산문 자리 — 도구 자리를 맡지 않고 「꼬리를 뗀 이름으로 읽는다」 문장만 요구.
      종류별 행 수(내가 파일 4–183행을 손으로 센 값 — 도구가 없어 기계 집계가 아니라 ±몇 줄 오차 가능): 꼬리 약 47 · 지시 약 41 · 떼기 약 35 · 비움 약 23(마지막 「끄던 변수가 켜져 있지만」 9행 포함) · 언급 약 15 · 출처꼬리 1 — 합 약 162행. 행 위 `#` 줄 94행: 스크립트가 선택지 설명을 짓는 묶음 질문은 설명 수 0 이고 그 꼴은 plugins/spec-distill/tests/test_seed_edit_screen.sh 가 잰다.
      소속 플러그인 경로가 가리키는 파일 전부를 이 목록이 손으로 가리키므로, 대상 문서의 질문 자리를 더 · 옮기 · 지우면 이 목록도 같은 변경에서 고쳐야 한다.
    touches: []
    decides: [OQ2]
  - id: RC6
    path: "shared/tests/test_plain_language_block.sh · shared/tests/plain_language_block.py"
    anchor: "REC='추천이 있으면 그 선택지를 첫 자리에 두고 …' · EXC=… · EXA=… · assert_eq \"$(grep -cF -- \"$REC\" …)\" \"1\""
    line: 30
    claim: >
      두 번째 장치. (1) 정본에 REC(추천+얻음/내줌 문장) · EXC(3행 예외) · EXA(예시 줄)가 정확히 1회씩 글자 그대로 있다는 양의 단언, 옛 꼬리 「여럿이면 모두, 이유는」 이 없다는 음의 단언. 이 한 줄을 바꾸면 이 테스트가 실패한다(기본값과 판단으로 문장을 풀어 쓰는 길도 이 락을 같은 커밋에서 뒤집어야 한다).
      (2) plain_language_block.py: 대상 = `plugins/*/skills/*/SKILL.md` + `plugins/*/commands/*.md` 를 git ls-files 로 도출(find 수와 같아야 함, 링크 제외 안 함). 파일마다 begin/end 표시 줄이 각각 정확히 1, 시작이 H1 바로 다음 비어 있지 않은 줄, 표시 줄 사이 바이트가 정본과 같음을 본다. 정본을 한 글자 고치면 현재 SKILL.md 11개가 모두 RED 가 된다.
      현재 SKILL.md 11개(Glob 과 Grep 일치): project-init · context-build · epic-conductor · intent-sync · reviewing-brief · roadmap-draft · roadmap-status · spec-review · artifact-critique · quality-pipeline · plugin-audit. 실제 파일이며 링크가 아님(Glob 이 링크를 건너뛰는데도 11개 모두 잡힘). commands/*.md 는 현재 없다. 설계문서 당시(2026-11-15) 수는 10개.
      동일 파일 1개가 15개 중 0개가 아니라 11개를 감시하며, 이 테스트는 정본이 `shared/` 원본임을 전제하므로 플러그인 쪽 사본은 「링크」가 아니라 바이트 사본이다.
    touches: []
    decides: [OQ1, OQ2]
  - id: RC7
    path: "shared/tests/test_window_phrases.sh · tools/plain-language/window_phrases.txt"
    anchor: "LEFT='제안 선택지의 설명은 「얻음: <제안 이유> · 내줌:' · has shared/style/plain-language.md '추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다 — 질문 위 글은 안 보일 수 있다.'"
    line: 53
    claim: >
      세 번째 장치(「문구 grep」). (1) 부재 — 질문 창 밖을 가리키는 옛 문구 5개(PH_WANT=5, 목록은 tools/plain-language/window_phrases.txt, 「위에 적었다」 포함)가 코퍼스(후보 글롭 넷 + 정본, 링크 제외) 어디에도 없다. 목록 수가 5 에서 줄면 실패. (2) 양의 짝 — 질문 자리 약 17곳에 새 문장이 글자 그대로 있다(정본의 「추천이 있는 질문은 질문 창만 …」 · reviewing-document.md · proceed-gate.md · finishing.md · saturation.md · spec-review · reviewing-brief · intent-sync · quality-pipeline · artifact-critique · redecompose.md 등). 제안 선택지의 「얻음: <제안 이유> · 내줌:」 꼴 문장(LEFT)도 핀한다.
      이 파일의 test-value 판정은 「줄임」(verdicts.tsv:230).
    touches: []
    decides: [OQ2, OQ4]
  - id: RC8
    path: "plugins/spec-distill/tests/test_framing_review_contract.sh · plugins/spec-distill/tests/test_qg_review_reference.sh · plugins/spec-distill/tests/test_request_framing_open.sh · plugins/quality-gates/tests/test_intent_critic.py · shared/tests/test_conducting_lock_targets.sh"
    anchor: "ask-sites.tsv / ask_recommendation.py 를 읽는 자리"
    line: 0
    claim: >
      지우면 함께 깨지는 것(Grep 으로 전수 확인, 심볼릭 링크 건너뜀 주의).
      · test_framing_review_contract.sh:2 `# guards:` 에 ask-sites.tsv 를 싣고 :17 에서 존재 확인, :639–651 에서 intent-sync 행만 떼어 ask_recommendation.py 를 직접 호출하고 「(권장)」 문장을 지우는 변이(AC11)로 실패를 확인한다.
      · test_qg_review_reference.sh:798 `grep -cF` 로 ask-sites.tsv 에 「의도 점검 질문」 행이 정확히 1줄 있어야 한다. :219 · :618 은 앵커/덮는 수 0 을 전제로 한 주석 · 단언.
      · test_request_framing_open.sh:168 awk 로 ask-sites.tsv 에서 「확인 질문을 하나 더 싣습니다」 행의 종류가 「비움」 이어야 한다.
      · test_intent_critic.py:3130 옛 이름 부재 검사의 범위에 ask-sites.tsv 를 포함(파일이 없으면 FileNotFound 로 실패).
      · test_conducting_lock_targets.sh:14 `LOCKS` 에 test_ask_recommendation.sh:emit 이 들어 있다 — 지휘 차례가 이름 붙인 파일 전부가 이 락의 `--emit-scanned` 대상에 있어야 하고 변이 대조(:44–58)도 있다. 이 락을 지우면 이 목록에서 항목을 빼야 한다.
      · 같은 `--emit-scanned` 계약을 test_guards_coverage_bidirectional.sh 가 읽는다고 conducting_lock_targets 주석(:15)이 적었다(그 파일은 본문 미확인).
      CI: `.github/` 는 이 워크트리에 파일이 없다(Glob 0건) — CI 걸음으로 이 테스트를 부르는 워크플로우는 확인되지 않았다. 실행 지점은 설계 문서대로 「qg 차등 테스트가 고를 때와 사람이 돌릴 때」(`# guards:` 글롭으로 선택).
    touches: []
    decides: [OQ2]
  - id: RC9
    path: "plugins/spec-distill/CHANGELOG.md · plugins/spec-distill/README.md · plugins/{plugin-audit,project-init,quality-gates}/CHANGELOG.md · shared/README.md"
    anchor: "CHANGELOG 8.13.0 · 8.20.0 · 9.1.0 항목, README 423행, shared/README.md 37행"
    line: 0
    claim: >
      장치를 언급하는 자리. spec-distill CHANGELOG 8.13.0(2026-10-29) 595행: 「`shared/tests/test_ask_recommendation.sh` 가 질문 자리를 전수로 검사한다. 한계가 둘이다 — 모델이 즉석에서 만드는 질문은 정본 규칙만이 집행한다. 도구 이름 없이 문장으로만 묻는 새 질문 자리는 후보로 뽑히지 않는다」. 8.20.0(2026-11-17) 442 · 451행: 공통 규칙 블록이 「추천에는 내주는 것을 함께 적고, 질문 없이 한쪽을 권하는 글에는 대가 한 구절을 붙인다. 옛 「이유는 질문 위 글에」 문장은 없어졌다」 와 「이 검사가 못 보는 것 셋 …」. 9.1.0 201행: ask-sites.tsv 에 「되돌리기의 두 질문 행이 늘었다」. plugin-audit / project-init / quality-gates CHANGELOG 도 같은 「대가 한 구절」 · 「못 보는 것 셋」 문장(plugin-audit:53–54, project-init:40–41, quality-gates:130–132)을 싣는다. spec-distill README 423행: 「질문 글의 레포 검사(`shared/tests/test_ask_recommendation.sh`)는 글자의 있고 없음만 본다 … 세션 기록 재측정(`tools/plain-language/measure_questions.py`)과 화면 확인이 본다」. shared/README.md:37: `style/` 행이 「정본 … 모든 SKILL.md · 명령 파일에 바이트 그대로 복사된다(대상은 락이 글롭에서 도출). 같음은 tests/test_plain_language_block.sh 가 잰다」.
      CLAUDE.md: 「deprecation window」 는 있으나 이 장치를 이름으로 언급하지 않는다.
    touches: []
    decides: [OQ2]
  - id: RC10
    path: "tools/plain-language/README.md · tools/plain-language/measure_questions.py · tools/plain-language/window_phrases.txt · tools/plain-language/token_boundary.py"
    anchor: "「measure_questions.py <세션 기록 폴더…> [--pairs N]」 · 「고친 뒤(2026-11-15 추천의 대가 설계) 다시 잴 때의 기준」"
    line: 7
    claim: >
      네 번째 장치(레포 밖 실행 불가 — 리포 안에서만 도는 도구, 플러그인에 안 들어감). measure_questions.py 는 세션 기록에서 질문 도구 호출을 직전에 부른 skill 로 나눠 세 값을 낸다: 창 밖 가리키는 문구가 든 질문 수 · 추천 있는 질문 중 모든 설명에 얻음/내줌이 있는 비율 · 리뷰 결정 질문 중 「전문」 줄 비율. 읽기만 하고 결과는 커밋하지 않는다. 재측정 기준(README 8행): 「창 밖을 가리키는 문구가 든 질문 0 · 리뷰 결정 질문의 「전문」 줄 비율 100% · 추천이 있는 질문의 얻음 · 내줌 비율이 PR 본문에 적힌 기준 수보다 높고 … 표본에서 리뷰어가 낸 길이 사라진 질문 0」. token_boundary.py 는 블록이 skill 앞 5,000토큰 경계를 얼마나 미는지 잰다. 고친 뒤 재측정은 설계 미룸 표대로 이 PR 밖이었고 결과가 레포에 남아 있는지는 확인하지 못했다.
    touches: []
    decides: [OQ2]
  - id: RC11
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "## Context / Why — 「사용자는 두 가지를 겪었다. 추천이 붙은 선택지를 고를 때 그 추천을 따르면 무엇을 내주는지 모른 채 골랐다.」"
    line: 43
    claim: >
      이 규칙(얻음/내줌/질문 창만 보고)이 들어온 이유와 측정 근거 원문.
      이유(43–45행): 「추천이 붙은 선택지를 고를 때 그 추천을 따르면 무엇을 내주는지 모른 채 골랐다. 리뷰 뒤에 받는 결정 질문은 선택지 설명에 내용이 없었고, 「위에 적었다」가 가리키는 글이 보이지 않았다.」 그리고 기존 규칙이 「이유는 질문 위 글에」 를 두라고 했고 같은 턴 앞 글이 사라지는 Claude Code 버그(«cc-issue-75182»)가 열려 있어 「사용자가 겪은 원인이 규칙인지, 모델이 앞 글을 쓰지 않은 것인지, 썼는데 사라진 것인지는 가르지 못했다. 어느 쪽이든 질문 창 안에 내용이 있으면 풀린다.」
      측정(49–52행): 리뷰 결정 질문 167개 중 리뷰어 원문과 견줄 수 있던 119개 — 「조건이나 길이 빠진 것이 13개, 뜻이 달라진 것이 6개 … 리뷰어가 낸 두 길 가운데 하나가 선택지에서 사라진 것(12개) … 모델이 스스로 낸 길이 「고친다」 자리에 들어간 것이 3개 … 한 사람이 읽은 판정이고 세션 8개에 몰려 있다」. 길이: 「고치면」 중앙값 191자 · 「그대로 두면」 114자 · 요약 137자 · 질문 본문 중앙값 90자 · 선택지 설명 43자.
      「되풀이」 수치(§3-1, 187행): 「지난 기록에서 「나중에 정한다」 설명은 150개 가운데 129개가 그때그때 지은 되풀이 문장이었다.」 추천 비율(211행): 「리뷰 결정 질문 167개 가운데 145개에 「(권장)」이 붙어 있었다.」
      전제 없는 효과 근거(51행): 「글 규칙만으로 형식 채우기를 줄였다는 측정은 찾지 못했다 … 공시가 오히려 편향을 키웠다는 연구(Cain · Loewenstein · Moore 2005)도 있어, 「대가를 적었다」를 균형의 증거로 치지 않는다.」 내줌 문장 자체(139행): 「이 문장이 효과가 있다는 측정은 없다(Context) — §9 의 재측정이 본다.」 표시 〔내 판단〕 — 「표시는 사용자가 고른 것이 아니라 설계가 채운 것이다. 구현 중 틀린 것으로 드러나면 고치고 알린다.」(114행)
    touches: []
    decides: [OQ4, OQ5, OQ2]
  - id: RC12
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "## Anti-goals · ### §8 지키게 하는 법 · ## 미룸 · ## Rejected Alternatives"
    line: 74
    claim: >
      스스로 적은 위험과 재지 않은 것. Anti-goals(76–81행): 「얻음 · 내줌이 형식만 채운다. 추천 쪽의 내줌은 「시간이 조금 더 든다」이고 다른 쪽의 내줌만 무겁다.」 / 「질문이 길어진다. 설명이 세 줄을 넘치거나 …」. §8 끝(321행): 「이 검사가 못 보는 것: 설명의 내용이 형식 채우기인지, 모델이 그 자리에서 짜는 질문이 규칙을 따랐는지, 줄인 글이 원문과 뜻이 같은지. 셋 다 §9 가 본다.」 미룸 표: 「형식 채우기 자체를 기계로 재는 것 — 설명의 내용을 재는 정적 검사가 없다」 · 「고친 뒤의 재측정 — 새 판을 깔고 리뷰를 몇 번 돌린 뒤에야 수가 나온다」 · 「질문 없는 권고 글에 대가가 붙었는지 확인 — … 정적 검사가 볼 수 없다」(변경 없음 · CHANGELOG 공시) · 「좁은 창의 300자 넘는 설명이 보이는지 — 설명을 세 줄로 묶어 그 길이가 나오지 않는다」 · 「리뷰받은 쪽이 리뷰 결정 질문에 거의 늘 「고친다」를 권하는 것(167개 가운데 145개) — 추천을 달지 말지는 지난 확정의 몫」. Rejected: 「형식 채우기를 금지어 목록(「조금」 · 「약간」)으로 막는다 — 효과를 잰 근거를 찾지 못했고, 공통 규칙이 길어진다. 무엇을 적을지를 정하는 문장 하나로 둔다.」 §3-4 말미: 「리뷰받은 쪽이 자기 글에 대한 지적을 줄인다는 위험(K24)은 남는다.」 Context 53행: 블록 새 문면이 225자 늘고 「실제 `## ` 절 둘이 새로 밀린다」(덧붙임 54행; AC2 주석 — plugin-audit `## pre-1` · artifact-critique `## 루프`).
      Constraints(85행): 「공통 규칙 블록은 진입 SKILL.md 10개에 같은 바이트로 복제돼 있다. 한 글자를 고치면 열 곳이 같은 커밋에서 바뀐다(test_plain_language_block.sh).」 §8(308–319행): 옛 문장을 잠근 테스트 십여 개를 같은 커밋에서 뒤집었다고 적고 §8-2 에서 「부재 락만 있으면 그 절을 통째로 지워도 통과한다」 라며 양의 짝을 둔다. 사용자가 지키게 하는 길로 「규칙과 레포 테스트」를 골랐다(B4, 결정 기록 504행).
      Non-goals(66행): 「실행 중에 질문 도구 호출을 검사하거나 고치는 장치는 만들지 않는다.」
    touches: []
    decides: [OQ2, OQ4, OQ5]
  - id: RC13
    path: "docs/superpowers/specs/2026-10-28-askquestion-recommendation-design.md"
    anchor: "## Context / Why · ### §5 전수 검사 · ## Rejected Alternatives · ## 미룸 · 결정 기록 D5–D8"
    line: 24
    claim: >
      「(권장)」 · 첫 자리 규칙과 ask-sites 전수 검사가 들어온 설계(2026-10-28). 이유(26–30행): 「사용자에게 선택지를 내는 자리 중 추천 표시가 없는 곳이 55곳이다 … 사용자는 인터뷰 끝의 분해 판단 질문에서 터미널 글의 권고(로드맵)를 보고도 선택지에 표시가 없어 반대(spec 하나)를 골랐다(S3 · S8 — 보였는데 놓침).」 원인(28행): 정본 문장은 표기만 정하고 의무를 정하지 않고, 같은 블록 3행의 「아래 절차가 출력 형식을 따로 정한 자리에서는 그 절차를 따른다」 가 지역 규칙에 우선권을 줬다.
      규칙의 꼴(30행): Claude Code 질문 도구가 가진 습관(첫 자리 + 「(Recommended)」 꼬리 «cc-tool-desc»)에 맞췄다. 사용자 경계: 「너무 강제하게 만드는 장치는 만들지 마」 = 「순정 Claude Code 의 동작에 잘못 끼어들어 성능을 해치지 말라」. 그래서 실행 중 훅 없이 레포 테스트만 둔다(Non-goals/Anti-goals 51행). Constraints 59행: 「결정론(막는 검사)은 레포 테스트에만 둔다 — 실행 중 결정론은 보안 · 정확성에만(철학 P8).」 §5 146행: 전수 검사를 리뷰어 대신 쓴 이유 「리뷰어는 diff 의 hunk 만 받고 판정이 흔들린다(RC65 · RC67)」.
      측정 근거는 55곳 외에 없다. 「(권장)」을 그대로 따르는 비율(과의존)은 재지 못했다: 미룸 표 「인터뷰 state 는 고른 라벨만, 지휘 relay 는 git 밖, transcript 는 30일 뒤 삭제 — 가를 바탕 자료가 없다」.
      스스로 적은 한계: §5 144행(즉석 질문 · 도구 이름 없는 문장 질문), 미룸 표 236행 「`label:` 키 자리 판정은 앞 글자만 본다 … 고칠 때마다 한 단계 좁은 우회가 나왔다(qg 반복 1–3, 같은 축 세 번) — 정규식으로 파서를 흉내 내는 층위의 한계라 멈췄다」, 235 · 234행(합계를 맞춘 바꿔치기 · 한 호출에 질문 여럿이면 하나만 꼬리가 있어도 통과). D8: 「꼬리 위치 축에서 막는 지적이 세 번째로 나와 미리 정한 멈춘 조건에 걸렸고, 주장을 보장 범위로 줄이고 남은 우회를 미룸 표에 적었다.」
      Rejected: 「리뷰어 persona 에 추천 표시 검사」 · 「실행 중 PreToolUse 훅으로 강제」 · 「각 질문 자리에 표식 주석 … 모델이 읽는 파일에 토큰이 늘어난다. 목록은 테스트 쪽 파일에 둔다」 · 「정본 블록에 「추천 없음 허용 경우」 목록 싣기 — 모든 SKILL.md 에 복제돼 지시문이 늘고, 모델의 추천 판단을 오히려 흔든다」.
    touches: []
    decides: [OQ2, OQ5]
  - id: RC14
    path: "docs/superpowers/specs/2026-10-08-plain-language-output-design.md"
    anchor: "### 2. 배달과 동일성 (B5) · ## Rejected Alternatives · ## 알려진 한계"
    line: 159
    claim: >
      복사 방식의 두 이유와 대안 기각 원문. 161–166행: 15개 파일의 H1 바로 다음에 블록 복사본을 두는 이유 — 「압축 뒤에도 앞 5,000토큰 안에 남는 자리다. 설치본에서 권한 질문 없이 본문으로 읽힌다.」 배달 사실(78–83행): 「압축 뒤 스킬은 앞 5,000토큰만 다시 붙는다(스킬 여럿이면 합계 25,000)」 · 「설치본에서 플러그인 캐시는 작업 디렉토리 밖이라, 경로로 알려 준 reference 를 읽으면 권한 질문이 뜬다. subagent 는 거부된다」 · 「`plugin.json` 에 지시문을 싣는 필드는 없다. 플러그인 출력 스타일은 강제하면 사용자가 고른 스타일을 덮어쓰고, 플러그인 여럿이면 하나만 이긴다.」
      Rejected(510–513행): 「세션 시작 훅으로 규칙 주입 — devbrew 를 안 쓰는 대화에도 걸린다. 훅이 qg 에만 있다. 압축 뒤 재주입 여부가 미확인이다(B5)」 · 「플러그인 출력 스타일 강제 — 사용자가 고른 스타일을 덮어쓰고 …」 · 「shared reference 를 경로로 알려 주기 — 설치본에서 권한 질문이 뜨고 subagent 는 못 읽는다(RC3 · RC4)」. CLAUDE.md 는 이 설계 §7 에서 별도 편집 대상(범위 문장)이었지만 규칙 블록을 CLAUDE.md 에 싣는 안은 기각 목록에 이름으로 없다 — CLAUDE.md 안은 이 문서가 따로 견주지 않았다.
      알려진 한계(525–538행): 「블록 밖 규칙 준수는 검사하지 않는다(C8). 락은 블록이 제자리에 있는지만 본다」 · 「스킬을 쓰지 않는 대화에는 규칙이 닿지 않는다」 · 「스킬을 여럿 쓴 긴 세션의 압축 … 오래된 스킬의 블록은 빠질 수 있다」. 동기 스크립트(`sync_plain_language.py`)는 설계 본문 181행에 있었으나 리뷰(3733b467#r2.1)에서 yagni 로 지적 — 현재 shared/style/ 에 그 파일이 있는지는 Glob 에서 확인되지 않았다(plain-language.md 만 잡힘).
      블록이 모델이 읽는 것 일반에도 쓰는 질문 규칙: 「Non-goals: 모델이 읽는 지시문을 쉬운 말로 다시 쓰기 — 성능이 우선이다(C17 · D18)」, 「영어를 막거나 글을 검사하는 장치(C7 · C8). 규칙 블록의 동일성 테스트는 「글을 검사」하지 않는다 — 규칙이 제자리에 있는지만 본다」.
    touches: []
    decides: [OQ1, OQ2]
  - id: RC15
    path: "CLAUDE.md"
    anchor: "「기본값과 판단.」 · 「결정론은 보안 · 정확성 게이트에만」 · 「v1.0.0 이상이면 CHANGELOG.md」 · 「Sealed decision」"
    line: 0
    claim: >
      원문. 기본값과 판단(Law 3 블록): 「**기본값과 판단.** 규칙은 「기본은 X, 일의 모양이 다르면 모델이 판단하고 이유를 적는다」로 쓰고 정석 흐름의 의도는 지킨다. 결정론은 보안 · 정확성 게이트에만 — 사람이 정하는 자리를 지키는 관문이 그 게이트다(철학 P8).」
      deprecation: 「제거 전 one-minor deprecation window. 사용자가 명시 결정한 재건은 deprecation 창 없이 제거하고 CHANGELOG Removed 에 적는다. 또 하나의 예외 — 호출 이름(slash 명령 · skill 이름)의 변경·제거는 alias 없이 즉시 하고 major bump 한다. 이 예외는 제3자 설치가 확인되면(외부 이슈 · 설치 보고 · 마켓플레이스 공개 등록) 소멸한다. kill switch 이름은 이 예외에 들지 않는다 — 은퇴시키려면 CHANGELOG `Removed` 와 README 에 공시가 필수다.」 (이 deprecation 문장은 CLAUDE.md 에만 있고 철학 문서에는 「deprecat」 · 「제거 전」 · 「one-minor」 어느 것도 Grep 되지 않았다.)
      판 올림: 「플러그인 X 를 올리는 때는 그 PR 이 ① `plugins/<X>/` 아래 파일 … 을 바꾸거나 ② X 가 심볼릭 링크로 싣는 `shared/` 파일을 바꿀 때다. 그 밖의 변경(`shared/tests/` · `tools/` · `docs/` 처럼 설치본에 실리지 않는 것)으로는 올리지 않는다.」 — 즉 ask_recommendation.py · ask-sites.tsv · tools/plain-language 를 지우는 것만으로는 판을 올리지 않는다. 그러나 SKILL.md 11개의 블록을 고치면 plugins 아래 파일이 바뀌므로 네 플러그인 판을 올려야 한다. 이 레포의 `shared/` 원본을 플러그인이 심볼릭 링크로 싣는지(②)는 Glob/Grep 이 링크를 건너뛰어 이 조사에서 확인하지 못했다.
      Sealed decision: 「앞 단계의 확정이 하류에서 반증됐는데 피벗 경로가 없는 것 … 재발견 금지는 반증 금지가 아니다 — 근거 있는 재결정은 사용자 동의를 받아 허용하고, 임의 변경만 금지한다.」 테스트 기준: 「테스트를 쓰거나 고치거나 지우기 전에 docs/testing.md 를 따른다.」 Self-narrating artifact: 「모델이 읽고 행동하는 산출물 … 이 자기 출처 · 배경 · 존재 정당화를 담는 것」이 금지.
    touches: []
    decides: [OQ2, OQ5]
  - id: RC16
    path: "docs/philosophy/devbrew-harness-philosophy.md"
    anchor: "### P8 — Determinism Economy (Maintain Simplicity)"
    line: 78
    claim: >
      원문. 「결정론 장치는 모델 신뢰가 불충분하고 오류 비용이 높을 때, 즉 load-bearing일 때만 정당하다. 두 방향으로 대칭이다: (제거 방향) 편의·라우팅·NL-의도처럼 구조적 escape hatch가 이미 있는 영역엔 결정론 가드를 쌓지 말고 모델을 신뢰한다. (부과 방향) 결정론은 보안/정확성 게이트(fail-closed)라는 load-bearing 지점에만 정확히 부과한다. (흐름) 규칙은 「기본은 X, 일의 모양이 다르면 모델이 판단하고 이유를 적는다」로 쓴다 … 게이트가 재는 것은 모델이 적은 줄이 아니라 사람이 한 것이다. (재사용) … 작은 변경은 지금처럼 그냥 고친다. (이식성) 레포 전용 값을 박는 것은 이 레포에서만 맞는 결정론이라 다른 레포에서 조용히 틀린다.」 19행: 「개별 임계치·예산·상한은 재평가 대상이다 — 모델이 강해지면 결정론이 사던 것의 값이 달라지기 때문이다(P8).」 P23(66행) 「Decisions Stay Refutable」 도 있다(본문 미정독).
    touches: []
    decides: [OQ2, OQ5]
unanswered: >
  (a) 「표준 용어」 기준을 정한 문장은 이 레포의 규칙 문서에서 찾지 못했다(plain-language.md 에 없음). (b) 설계가 약속한 재측정(measure_questions.py 로 고친 뒤 수치)의 결과가 레포에 남아 있는지, 구현 PR 본문의 기준 수는 이 워크트리에서 확인하지 못했다. (c) Bash 가 없어 symlink 판별 · 줄 수 기계 집계 · CI 워크플로우(.github 는 Glob 0건) 확인은 못 했고, ask-sites.tsv 의 종류별 줄 수는 손으로 센 근사값이다. (d) 플러그인 쪽에 shared/ 원본을 가리키는 심볼릭 링크가 있는지(예: docreview 정본, reviewing-document.md 의 플러그인 쪽 항목)는 Grep/Glob 이 링크를 건너뛰어 결론 내리지 못했다 — 확인된 원본(보통 파일)은 shared/style/plain-language.md · shared/tests/ask_recommendation.py · shared/tests/fixtures/ask-sites.tsv · shared/tests/test_ask_recommendation.sh · shared/tests/test_plain_language_block.sh · shared/tests/plain_language_block.py · shared/tests/test_window_phrases.sh · tools/plain-language/* 이고, SKILL.md 11개는 Glob 으로 잡혀 보통 파일로 보인다.
```

관련 절대 경로(워크트리 루트 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/`):
- `shared/style/plain-language.md`
- `shared/tests/ask_recommendation.py`
- `shared/tests/test_ask_recommendation.sh`
- `shared/tests/fixtures/ask-sites.tsv`
- `shared/tests/test_plain_language_block.sh`
- `shared/tests/plain_language_block.py`
- `shared/tests/test_window_phrases.sh`
- `tools/plain-language/README.md`
- `docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md`
- `docs/superpowers/specs/2026-10-28-askquestion-recommendation-design.md`
- `docs/superpowers/specs/2026-10-08-plain-language-output-design.md`
~~~~~~

### 조사 1 — coverage-mapper · R1 · 묶음 1

~~~~~~
coverage-mapper 첫 dispatch 결과입니다. 계약(`<claims_contract>`)을 받았고, 그 계약대로 주장을 냈습니다.

**확인 범위**
- 읽은 것: seed, audit `## 1`·`## 2`(·`## 3`), «다시 검증할 것» 문단이 가리키는 레포 구현.
- Grep·Glob 은 심볼릭 링크를 건너뜁니다. 그래서 아래의 개수(사본 수, 파일 수)는 모두 하한입니다.

**«다시 검증할 것» 항목별 판정**

| 항목 | 판정 | 근거 |
|---|---|---|
| 내줌 정의가 동어반복의 뿌리 | 그 정의는 사용자 결정이 아니라 11-15 설계 저자의 판단이고, 효과는 잰 적이 없다. 인과는 여전히 측정되지 않았다 | RC2 |
| 질문 자리 목록의 종류 이름(꼬리 등) | 실재한다. 다만 테스트 fixture 와 검사 스크립트 안의 말이라 사용자에게 보이지 않는다 | RC5 |
| 복사본 수 15 | 지금 들어 있는 곳은 SKILL.md 11곳(하한)이다. 15는 10-08 설계 때의 수(skill 8 + 명령 파일 7)다 | RC10 |
| 그릇 후보마다 언제 읽히나 · 권한 질문 없이 읽히나 · 압축 뒤 남나 | 웹 근거로 대부분 확인했다. `!` 출력이 압축 뒤에도 남는지는 미확인 | E1–E4, RC12–14 |
| 제목·목록 줄은 있으나 산문 금지는 없음 · seed 는 산문만 받음 | 둘 다 사실이다. 공통 지침의 적용 범위 문장이 state 파일과 지시문을 빼므로, seed 꼴은 넷째 항목 밖으로 읽힐 수 있다 | RC15, RC16 |

```yaml
derived_dimensions:
  - name: "그릇의 배달 특성 (공통 지침이 언제 · 어디에 실리나)"
    rationale: "OQ1 은 그릇 후보마다 다섯 가지가 갈려야 고를 수 있다 — 읽히는 시점, 권한 질문, 압축 뒤 생존, subagent 에 닿는지, 플러그인끼리 다투는지. 10-08 설계가 hook · output style · 경로 reference 를 기각한 이유 중 하나(압축 뒤 다시 실리는지 미확인)는 지금 공식 문서로 풀린다(SessionStart 의 compact matcher). `!` 사전 단계는 그때 후보에 없었다. 이미 사전 허용된 진입 사전 검사 줄이 있어 새 allowed-tools 줄 없이 실을 수 있다(RC11–RC14, E1–E4)."
  - name: "걷어낼 장치의 의존 지도 (삭제 범위)"
    rationale: "얻음 · 내줌 모양은 규칙 한 줄로 끝나지 않는다. 검사 스크립트, 질문 자리 목록, 동일성 락, 질문 글을 짓는 스크립트 둘(docreview_ask 는 shared 에 있어 세 플러그인에 실림), 측정 도구(measure_questions), 테스트 58개 이상 파일(하한)에 같은 글자가 박혀 있다. 지우는 범위와 판 올림 대상(플러그인 넷)을 먼저 열거해야 OQ2 의 '어디까지'가 정해진다(RC6, RC8, RC9, RC10, RC17)."
  - name: "기계 소비자 계약 (글자로 읽히는 라벨 · 고정 설명)"
    rationale: "사용자는 '다음 단계가 글자로 읽는 라벨'을 남기기로 했다. 그런데 그 소비자 목록은 아무 데도 없다. 확인된 것: 플랫폼이 답을 고른 라벨로 돌려줌(E5), steelman 라벨 → kept/refined/switched 대응(RC7), 엔진 상태어와 measure_questions 의 STATE_WORDS(RC17), '(권장)' 꼬리를 떼고 읽는 STRIP 문장(RC6). 이 목록이 꼭 필요한 고정의 바닥이다."
  - name: "이전 사용자 결정의 재결정 이력"
    rationale: "지우려는 규칙에는 출처가 둘 섞여 있다. 사용자 결정(11-15 D1.1 · D2.6 · D2.10 — 추천이 없어도 얻음 · 내줌, 10-28 '(권장)' 첫 자리, steelman 고정 순서 예외)과 설계 저자의 판단(내줌 정의)이다. 사용자 결정을 뒤집는 것은 근거 · 동의가 필요한 재결정이다(Sealed decision 반대편). 그래서 OQ2 · OQ5 를 물을 때 어느 것이 옛 사용자 결정인지 함께 보여야 한다(RC2–RC4)."
  - name: "스크립트가 짓는 질문의 작성 주체 경계"
    rationale: "'모델이 그 자리에서 쓴다'가 바로 통하지 않는 자리가 있다. docreview_ask.py · seed_edit_screen.py 는 설명을 스크립트 상수로 짓는다. docreview 는 이미 '평문(엔진이 실제로 하는 일) | 얻음 · 내줌' 둘로 나눠 두었고, '고친다' · '그대로 둔다' 설명은 리뷰어가 쓴 칸에서 가져온다. 시스템 동작 사실 설명을 남기고 나머지를 지우는 일이 이 두 스크립트에서 어떤 모양인지가 OQ2 · OQ4 의 실제 작업 단위다(RC8, RC9)."
  - name: "효과 확인 수단 (나아졌는지 어떻게 아나)"
    rationale: "11-15 설계는 내줌 정의의 효과를 재지 않았고 고친 뒤 재측정을 미뤘다. 지금 측정 도구는 얻음 · 내줌이 '있는지'만 세서 동어반복을 못 잰다. 그 측정 항목 자체도 지울 대상이다. 원인 가설 검증과 '바뀐 뒤 미리 보기'를 무엇으로 판정할지가 비어 있다(RC2, RC17)."
  - name: "표준 용어 기준의 원천"
    rationale: "OQ3 의 후보 원천이 레포 안팎에 이미 있다. 레포 안: CLAUDE.md Doc Conventions, 공통 지침의 '지어낸 말' · 언어 줄, docreview 의 쉬운 말 짝 표(STATE_GLOSS — 10-08 이 용어집 문서를 기각하고 렌더 코드 옆 표를 택함). 레포 밖: Claude Code 공식 문서의 용어(skill · hook · output style · subagent, glossary 페이지). 사용자가 '범위를 보고 다시 정한다'고 했으므로, 범위 열거와 함께 원천 후보를 보여야 한다(RC5, RC18)."
  - name: "사람에게 보이는 글과 모델용 산출물의 경계 (넷째 항목 범위)"
    rationale: "공통 지침의 적용 범위 문장은 지시문 · subagent 프롬프트 · state 파일을 뺀다. seed 는 다음 단계가 읽는 산출물이고, check_seed 는 일부러 산문만 받는다(양식화 방지). 사람이 읽기도 하는 산출물(seed · brief · audit)을 넷째 항목에 넣을지가 OQ6 이다. 이 경계는 subagent 출력에도 걸린다 — 공통 지침은 subagent 정의에 없고, AskUserQuestion 은 subagent 에서 쓸 수 없다(RC15, RC16, E5)."
neglect_flag: true
neglected_dimensions:
  - "그릇의 배달 특성 (공통 지침이 언제 · 어디에 실리나)"
  - "기계 소비자 계약 (글자로 읽히는 라벨 · 고정 설명)"
  - "이전 사용자 결정의 재결정 이력"
confidence: 0.7
evidence:
  - url: "https://code.claude.com/docs/en/skills"
    supports: both
    claim: "`!` 명령은 skill 내용이 Claude 에 가기 전에 돌고 출력이 그 자리를 바꾼다. 렌더 중에는 권한 질문을 띄우지 않는다. 권한 규칙이 allow 가 아니면 호출 전체가 중단되므로 allowed-tools 로 사전 허용해야 한다. 명령이 실패해도 호출 전체가 중단된다. 자동 압축 뒤에는 skill 마다 가장 최근 호출의 앞 5,000토큰을 다시 붙인다(합계 25,000, 최근 것부터). 다시 붙는 것이 `!` 출력이 든 렌더본인지는 명시되지 않았다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/skills"
    supports: both
    claim: "보통 세션에서 skill 은 설명만 맥락에 있고 본문은 부를 때 실린다. 따로 둔 skill 은 모델이나 사용자가 부르기 전에는 지침이 실리지 않는다(user-invocable: false 여도 설명만 상주)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/output-styles"
    supports: alternative
    claim: "플러그인은 output-styles/ 로 출력 스타일을 실을 수 있다. force-for-plugin: true 는 사용자의 outputStyle 설정을 덮어쓰고, 여러 플러그인이 설정하면 처음 로드된 하나만 쓰인다. 스타일은 매 요청에 함께 가지만(압축과 무관), 메인 대화와 fork 에만 걸리고 다른 subagent 에는 걸리지 않는다. 문서는 출력 스타일이 '모든 응답'용이고, 한 종류의 일에는 skill 이 맞다고 구분한다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins-reference"
    supports: current
    claim: "플러그인 루트의 CLAUDE.md 는 맥락으로 실리지 않고 validate 가 경고한다. 맥락에 실릴 지침은 skill 에 두라고 한다. plugin.json 에 지시문을 싣는 필드는 없다 — CLAUDE.md 는 소비자 레포에 닿는 그릇이 될 수 없다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks"
    supports: alternative
    claim: "SessionStart matcher 값에 compact 가 있고, 압축 뒤 SessionStart 가 다시 돈다. additionalContext 는 대화 시작에 실린다. 플러그인 hooks/hooks.json 은 사용자 · 프로젝트 hook 과 합쳐진다. 10-08 설계가 hook 을 기각한 이유 중 '압축 뒤 재주입 미확인'은 이것으로 풀린다. 'devbrew 를 안 쓰는 대화에도 걸린다'는 이유는 그대로 남는다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/agent-sdk/user-input"
    supports: current
    claim: "AskUserQuestion 의 답은 질문 글을 키로, 고른 선택지의 label 을 값으로 돌아온다. 그래서 라벨은 플랫폼 설계상 기계가 읽는 값이다. 선택지는 label · description 이고, SDK(TypeScript)는 toolConfig 로 켜는 preview 칸도 둔다(CLI 에서 쓸 수 있는지는 미확인). AskUserQuestion 은 Agent 도구로 띄운 subagent 에서는 쓸 수 없다."
    touches: []
    decides: [OQ2, OQ4, OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "shared/style/plain-language.md"
    anchor: "모든 선택지의 설명을 「얻음: … · 내줌: …」 한 줄(길어도 세 줄)로 쓰고, 내줌은 그 선택이 틀렸다고 드러날 때 원인이 될 것 하나다."
    line: 6
    claim: "공통 지침 한 줄에 네 규칙이 같이 들어 있다 — 얻음 · 내줌 모양 의무, 내줌 정의, '(권장)' 첫 자리 규칙, '질문 창만 보고 고를 수 있게'. 모양 의무만 지우려 해도 같은 줄의 다른 조항(OQ5)을 함께 다시 쓰게 된다. 예시 줄(13행)도 얻음 · 내줌 꼴이다."
    touches: []
    decides: [OQ2, OQ5]
  - id: RC2
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "형식 채우기를 줄이려는 문장이다〔내 판단〕"
    line: 139
    claim: "내줌 정의는 사용자 결정이 아니라 설계 저자의 판단으로 들어왔고, '이 문장이 효과가 있다는 측정은 없다'고 적혀 있다. 고친 뒤 재측정은 '미룸' 표(430행)에 남아 있다. '내줌 정의가 동어반복의 뿌리'라는 인과는 레포 어디에서도 재지 않았다. 다만 그 정의를 지워도 사용자 결정을 뒤집는 것은 아니다."
    touches: []
    decides: [OQ2]
  - id: RC3
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "인터뷰 라운드의 질문은 추천이 없어도 얻음 · 내줌 꼴로 쓴다(사용자 결정 D2.6 · §6)."
    line: 69
    claim: "추천 없이 뜨는 고정 선택지와 인터뷰 라운드 질문에도 얻음 · 내줌을 쓰게 한 것은 옛 사용자 결정(D1.1 · D2.10 · D2.6)이다. 이번 seed 의 '모양 의무를 지운다'는 이 결정들을 재결정하는 것이다. 사용자에게 어느 옛 결정이 바뀌는지 보여야 한다."
    touches: []
    decides: [OQ2, OQ5]
  - id: RC4
    path: "docs/superpowers/specs/2026-10-28-askquestion-recommendation-design.md"
    anchor: "지키게 하는 장치는 정본 규칙 한 줄과 레포 테스트 안의 질문 자리 전수 검사뿐이다"
    line: 11
    claim: "'(권장)' 첫 자리 규칙은 사용자가 정한 것이다(37행 D2 · C3 · D12, 동기는 26행 — 추천을 보고도 표시가 없어 반대쪽을 고른 사례). 지키는 장치는 규칙 한 줄과 질문 자리 전수 검사(ask-sites.tsv)뿐이다. OQ5 로 이 규칙을 다시 보면 옛 사용자 결정의 재결정이 되고, 그 장치도 함께 걸린다."
    touches: []
    decides: [OQ5]
  - id: RC5
    path: "shared/tests/fixtures/ask-sites.tsv"
    anchor: "# 종류: 꼬리 · 지시 · 비움 · 출처꼬리 · 언급 · 떼기."
    line: 2
    claim: "종류 이름 여섯은 실재하는 레포 지어낸 말이다. 다만 사는 곳은 테스트 fixture 주석과 shared/tests/ask_recommendation.py 상수(KINDS 등)이고 사용자 화면에는 나오지 않는다. 표준 용어 범위('사용자에게 보이는 글' + '규칙 문서')에 이것을 넣을지는 기준 결정에 달려 있다. 이 목록 자체가 지울 장치 후보이기도 하다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC6
    path: "shared/tests/ask_recommendation.py"
    anchor: "GAIN, GIVE = \"얻음:\", \"내줌:\""
    line: 31
    claim: "검사가 세 가지를 강제한다. 꼬리 · 지시 · 출처꼬리 행의 설명마다 '얻음:' · '내줌:' 을 센다(DESC_KINDS). 꼬리 행에는 라벨 꼬리 '(권장)' 이 있어야 한다. 떼기 행에는 '라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다' 문장(STRIP)이 skill 글에 글자 그대로 있어야 한다. 얻음 · 내줌 검사와 '(권장)' 검사가 한 스크립트 · 한 목록에 묶여 있어, OQ2 의 삭제가 OQ5 의 장치에 닿는다. STRIP 은 라벨을 글자로 읽는 소비자 쪽 계약이다."
    touches: []
    decides: [OQ2, OQ5]
  - id: RC7
    path: "plugins/spec-distill/skills/context-build/references/steelman.md"
    anchor: "설명은 이렇게 쓴다 — 「유지」: 얻음: 의심한 방향을 그대로 두고 컨텍스트 쌓기를 잇는다"
    line: 92
    claim: "steelman 질문의 네 설명은 고정 문구라서 대안 이름 · 근거를 담지 못한다(seed 주장 확인). 같은 줄에는 남을 만한 고정도 있다 — 고정 순서(사용자가 정한 예외, 10-28 설계 72행), 출처 라벨 '(builder 추천)' 등, 그리고 'kept / refined / switched 는 유지 / 보완 / 전환이다'라는 라벨 대응(기계 쪽 계약)."
    touches: []
    decides: [OQ2]
  - id: RC8
    path: "shared/docreview/scripts/docreview_ask.py"
    anchor: "# 고정 설명 — 결과가 정해진 선택지마다 (평문, 얻음 · 내줌). 문구는 엔진이 그 선택으로 실제로 하는 일이다"
    line: 42
    claim: "문서 리뷰 엔진은 고정 설명을 이미 '평문(엔진이 실제로 하는 일)'과 '얻음 · 내줌 꼴' 둘로 나눠 두었다. 추천이 없으면 평문, 있으면 얻음 · 내줌을 쓴다(shared/docreview/references/reviewing-document.md 43행). '고친다' · '그대로 둔다' 설명은 리뷰어가 쓴 칸에서 오고, '그대로 둔다'의 얻음은 고정(KEEP_GAIN)이다. 사용자가 남기기로 한 '시스템 동작 사실 설명'은 이 평문 쪽에 이미 있다. 지울 것은 꼴 분기와 고정 얻음이다. 이 파일은 shared 라 세 플러그인 설치본에 함께 실린다."
    touches: []
    decides: [OQ2, OQ4]
  - id: RC9
    path: "plugins/spec-distill/scripts/seed_edit_screen.py"
    anchor: "KEEP_TAIL = \") · 내줌: 틀린 편집도 남는다\""
    line: 301
    claim: "이 회의에서 본 동어반복('내줌: 틀린 편집도 남는다')은 모델 글이 아니라 스크립트 상수다. 그래서 '모델이 그 자리에서 쓴다'로 바꾸려면 스크립트가 설명을 짓는 방식 자체를 바꿔야 한다. 고정 설명에는 덩어리 요약 · 고친 이유처럼 내용에서 온 부분도 섞여 있다."
    touches: []
    decides: [OQ2]
  - id: RC10
    path: "shared/tests/plain_language_block.py"
    anchor: "표시 줄 사이(포함) 바이트가 정본과 같다."
    line: 6
    claim: "복사 방식의 동일성 락은 plugins/*/skills/*/SKILL.md 글롭(shared/tests/test_plain_language_block.sh 의 guards)에서 대상을 도출하고, 블록이 H1 바로 다음에 정본과 바이트까지 같게 있어야 한다. Glob 으로 센 SKILL.md 는 11개다(하한 — 링크 skill 폴더는 안 보임). seed 의 15는 10-08 설계 당시 수(skill 8 + 명령 파일 7)다. 모듈로 옮기면 이 락 · 정본 · 동기 스크립트(10-08 설계 §2 의 shared/style/sync_plain_language.py)가 함께 바뀐다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC11
    path: "docs/superpowers/specs/2026-10-08-plain-language-output-design.md"
    anchor: "## Rejected Alternatives"
    line: 508
    claim: "복사를 고른 이유(166행: 압축 뒤 앞 5,000토큰 안, 설치본에서 권한 질문 없이 본문으로 읽힘)와 기각한 그릇 셋이 이미 적혀 있다. 세션 시작 hook — devbrew 안 쓰는 대화에도 걸림, 훅이 qg 에만 있음, 압축 뒤 재주입 미확인. 플러그인 출력 스타일 강제 — 사용자 스타일을 덮어쓰고 하나만 이김. shared reference 를 경로로 알려 주기 — 권한 질문이 뜨고 subagent 는 못 읽음. `!` 사전 단계와 따로 둔 skill 은 그때 후보에 없었다. 같은 문서 '알려진 한계'(528행)는 skill 이 여럿이면 압축 뒤 오래된 skill 의 블록이 빠지고 가장 최근 skill 의 블록만 남는다고 적었다."
    touches: []
    decides: [OQ1]
  - id: RC12
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "!`python3 \"${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py\" spec-distill context-build`"
    line: 35
    claim: "진입 skill 열 곳에는 이미 `!` 사전 검사 줄이 있고, frontmatter allowed-tools 가 그 한 줄을 사전 허용한다(같은 파일 14–15행). 그래서 지침 내용을 이 사전 검사 출력에 실어 '한 곳 모듈 + 권한 질문 없이 렌더'를 만드는 길이 새 허용 줄 없이 열려 있다. 압축 뒤에도 남는지는 E1 대로 미확인이다. 지금 블록(20–33행)은 이 줄 바로 위, H1 다음에 있다."
    touches: []
    decides: [OQ1]
  - id: RC13
    path: "shared/entry/entry_preflight.py"
    anchor: "rc 는 늘 0 이다. rc≠0 이면 플랫폼이 skill 호출 전체를 끊고"
    line: 6
    claim: "사전 검사 스크립트는 실패를 감시줄로 바꿔 rc 0 을 지키고, 형제 모듈을 import 하지 않는다(링크 실행). 지침을 이 출력에 실으면 이 두 제약을 물려받는다. 지침 파일을 못 읽으면 skill 전체를 끊지 말고 알리고 진행해야 한다."
    touches: []
    decides: [OQ1]
  - id: RC14
    path: "CLAUDE.md"
    anchor: "skill 에서는 진입 사전 검사 한 줄의 사전 허용으로만 쓰고 다른 도구를 열거하지 않는다."
    claim: "레포 규칙이 skill 의 allowed-tools 를 진입 사전 검사 한 줄로만 묶는다. 그래서 `!cat <지침 파일>` 같은 둘째 `!` 줄은 이 규칙을 바꾸거나 사전 허용 없이 돌아야 한다(E1: allow 가 아니면 호출 중단). `!` 그릇을 고르면 현실적으로 entry_preflight.py 출력에 얹는 길뿐이다."
    touches: []
    decides: [OQ1]
  - id: RC15
    path: "plugins/spec-distill/scripts/check_seed.py"
    anchor: "문법(산문 문단만)이 받지 않는 줄이 없는지를 본다(부재 검사)."
    line: 5
    claim: "seed 본문은 산문 문단만 받는다. 제목 · 인용 · 목록 · 표 등은 '산문이 아닌 구조'로 거부된다(17–19행). 이것은 우연이 아니다 — payload 가 양식이 되어 내용을 미리 판 구멍 모양으로 강제하는 것을 막으려는 설계이고, tests/test_seed_one_sentence.sh 가 지킨다. 넷째 항목을 seed 꼴까지 넓히면 이 설계 이유와 정면으로 부딪힌다."
    touches: []
    decides: [OQ6]
  - id: RC16
    path: "shared/style/plain-language.md"
    anchor: "지시문·subagent 프롬프트·state 파일에는 적용하지 않는다."
    line: 3
    claim: "공통 지침의 적용 범위는 사용자에게 보이는 글뿐이고 지시문 · subagent 프롬프트 · state 파일은 뺀다. 7행에는 이미 '제목과 목록으로 나누되'가 있지만 산문을 피하라는 말은 없다(seed 주장 확인). 이 범위 문장대로라면, 다음 단계가 읽는 seed 는 넷째 항목 밖으로 읽힐 수 있다. 사용자가 그 경계를 정해야 한다."
    touches: []
    decides: [OQ6]
  - id: RC17
    path: "tools/plain-language/measure_questions.py"
    anchor: "recommended_all_tradeoff: 그 가운데 모든 선택지 설명에 「얻음:」과 「내줌:」이 있다."
    line: 11
    claim: "세션 기록 측정 도구도 얻음 · 내줌 글자가 있는지를 지표로 갖고 있어 삭제 범위에 든다. 엔진 상태어 목록(STATE_WORDS, 31행)은 라벨을 글자로 읽는 또 하나의 소비자다. 이 도구는 동어반복(내용)을 재지 못한다. 그래서 '나아졌는가'를 판정할 수단이 지금 레포에 없다."
    touches: []
    decides: [OQ2]
  - id: RC18
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "STATE_GLOSS = {"
    line: 2177
    claim: "엔진 상태 이름(open_decide 등)을 사람 말('정할 것' 등)로 바꾸는 짝 표가 렌더 코드 옆에 있다. 10-08 설계가 용어집 문서 대신 고른 방식이다(Rejected Alternatives 518행). 표준 용어 기준(OQ3)을 정할 때 이미 있는 '쉬운 말 짝' 자리이고, 이번 범위의 소비자 화면 글이 실제로 나오는 곳이다."
    touches: []
    decides: [OQ3]
  - id: RC19
    path: "plugins/*/agents/*.md"
    anchor: "얻음|내줌 (Grep 0건 — plugins/*/agents/*.md · shared/**/agents/*.md)"
    claim: "리뷰어 persona 파일에는 얻음 · 내줌이 없다(하한 — 링크된 agent 파일은 Grep 이 건너뜀). 걷어내는 일이 보안 민감인 persona 편집으로 번지지 않을 공산이 크다. 삭제 지도를 확정하기 전에 git ls-files 로 링크 포함 재확인이 필요하다."
    touches: []
    decides: [OQ2]
```

**orchestrator 에게 넘기는 메모**
- **neglect 이유:** seed 와 열린 결정은 '장단점 표기'에 쏠려 있습니다. 결정을 바꿀 수 있는데 아직 아무도 보지 않은 차원이 셋입니다.
  - 그릇 실측: OQ1 의 답을 바꿀 수 있습니다. `!` 길이 새로 열려 있고, 10-08 의 hook 기각 이유 하나가 풀렸습니다.
  - 기계 소비자 목록: 꼭 필요한 고정의 바닥입니다.
  - 옛 사용자 결정 이력: OQ2 · OQ5 를 물을 때 무엇을 뒤집는지 보여야 합니다.
- **남은 검증 둘:**
  - 다시 붙는 skill 이 `!` 출력이 든 렌더본인지(E1 미확인).
  - 링크 포함 사본 · 소비자 수. Grep · Glob 이 링크를 건너뛰어 git ls-files 로 다시 세야 합니다.

**참고 파일(절대 경로)**
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/style/plain-language.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/docs/superpowers/specs/2026-10-08-plain-language-output-design.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/docs/superpowers/specs/2026-10-28-askquestion-recommendation-design.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/tests/ask_recommendation.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/tests/fixtures/ask-sites.tsv
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/docreview/scripts/docreview_ask.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/scripts/seed_edit_screen.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/entry/entry_preflight.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/tools/plain-language/measure_questions.py

Sources:
- [Claude Code — Skills](https://code.claude.com/docs/en/skills)
- [Claude Code — Output styles](https://code.claude.com/docs/en/output-styles)
- [Claude Code — Plugin manifest reference](https://code.claude.com/docs/en/plugins-reference)
- [Claude Code — Hooks](https://code.claude.com/docs/en/hooks)
- [Agent SDK — Handle approvals and user input](https://code.claude.com/docs/en/agent-sdk/user-input)
~~~~~~

### 조사 5 — repo-researcher · R1 · 묶음 1

~~~~~~
## 조사 결과 — 레포가 지어낸 이름으로 보이는 낱말과 용어 기준

### 요약
- **낱말을 정하는 문장은 하나뿐이다.** `shared/style/plain-language.md` 4행의 「지어낸 말은 쓰지 않거나 처음 쓸 때 풀어 쓴다」다. 이 문장은 사람에게 보이는 글에만 걸린다. 모델이 읽는 지시문 · subagent 프롬프트 · state 파일은 명시적으로 빠진다.
- **devbrew 용어집은 없다.** 낱말을 검사하는 테스트도 없다.
- **지어낸 낱말 상당수가 사람에게 보이는 글에 나온다.** 스크립트 출력, 질문 창, 그대로 내라고 정한 공시 줄이 그 자리다.
- **영어 병기와 첫 풀이는 자리마다 다르다.**
- 이번 질문에 쓰인 낱말 가운데 「공통 지침」 · 「쉬운 말 절」 · 「의도 싱크」는 플러그인 본문에 없다. 이번 사이클의 문서와 옛 기록에만 있다.

### 셈법과 한계
- 셈은 Grep 결과다. `docs/` · `tests/` · `CHANGELOG.md` 는 따로 적지 않으면 뺐다.
- Grep 은 심볼릭 링크를 건너뛴다. 그래서 모든 수는 **하한**이다.

### 표 A — 사람에게 보이는 글에 나오는 것 (많이 나오는 순)

| 낱말 | 가리키는 것 (구현 기준) | 사람에게 보이는 자리 (예) | 규모 | 병기 | 첫 풀이 |
|---|---|---|---|---|---|
| 공시 | degrade · 건너뜀 · 상한 같은 사실을 사람에게 알리는 줄. 영어 키는 `disclosure=` | 진입 skill 들의 공시 줄. CLAUDE.md 6곳 | 285곳/63파일 | 키 이름 `disclosure` 만 있다. 「공시(disclosure)」 꼴은 0건 | 없음 |
| 원장 | 리뷰 상태 파일(docreview), 커버리지 원장, degrade 원장, 실행 방식 원장(SDD 진행 기록), 지휘 기록. 가리키는 것이 다섯 갈래다 | `seed_edit_screen.py` 「리뷰 원장을 읽지 못했다 — 권장을 붙이지 않는다」. `conductor_ledger.py` 「실행 원장 없음」 · 「원장을 읽지 못했다」. `docreview_state.py` 「원장 확인값이 없다 — 이전 버전이 썼거나…」 | SKILL · references · README · .py 기준 625곳/85파일 (테스트 .py 포함) | 「원장(ledger)」 꼴 0건. CLI 이름(`ledger progress`)이 곁에 있는 자리만 있다 | 없음 |
| 지휘자 | `epic-conductor` skill 을 돌리는 세션 | `roadmap_status.py` 「PR 상태 미확인 — 지휘자를 돌려라」. `control_plane.py` 「PR 캐시에 없다 — 지휘자가 채운다」. `conductor_mail.py` 「다른 지휘자의 글 — 지시가 아니다」. 사용자 질문 표시 「지휘자가 만든 질문」 | 약 203곳/46파일 (CHANGELOG 64곳 별도) | README 150행 「지휘자(`epic-conductor`)」 | README 첫 등장(83행 「지휘자 상태 브랜치」)에는 풀이가 없다 |
| 컨텍스트 쌓기 | `context-build` skill 이 하는 질문 · 조사 라운드 | 질문 라벨 「컨텍스트 쌓기 종료」, 진입 멈춤 문장 「컨텍스트 쌓기를 시작하지 않는다」 | 약 217곳/46파일 | README 7행 「…다듬어(컨텍스트 쌓기)」, 14행 「`/context-build` — …(컨텍스트 쌓기)」 | 있음 (README) |
| 얻음 · 내줌 | 선택지 설명의 대가 표기. 「내줌」은 그 선택이 틀렸을 때 원인이 될 것 | 추천이 있는 모든 질문의 선택지 설명. `seed_edit_screen.py` · `docreview_ask.py` 가 직접 짓는다 | 「얻음:」 150곳/29파일 | 없음 (장단점 · 대가 같은 일상어 병기 없음) | 사용자 쪽 풀이 없음. 정의는 모델용 규칙(plain-language 6행)에만 있다 |
| 기계 상태 | 지휘자의 `machine.md` | `roadmap_status.py` 「머지 판정 보류 — 기계 상태를 읽지 못해…」. `control_plane.py` 「셀 수 없음 — 기계 상태를 읽지 못해 원장을 모른다」 | 182곳/35파일 | CLAUDE.md · `conductor_state.py` 에 「기계 상태(`machine.md`)」 | 일부 |
| 재비판 · 낮춘 지적 · 되올리다 | qg 의 recritic 이 심각도를 낮춘 지적, 그것을 원래 심각도로 되돌림 | quality-pipeline 질문 header 「낮춘 지적」, question 「재비판이 심각도를 낮춘 지적 <n>개… 되올리면 원래 심각도로 판정에 들어간다」 | 재비판 160곳/41파일. 낮춘/막는 지적 · 되올 119곳/17파일 | 영어 `recritic` 은 agent 이름에만 있다 | 「되올리다」만 그 질문 안에서 풀린다 |
| 포화 판정 | `saturation-judge` 가 조사를 더 할지 판정 | `[spec-distill] 포화 판정 <k>/<limit>: <포화 \| 아직 — 빈 곳 <g>개…>`. 라벨 「포화로 보고 종료」 | 약 93곳/11파일 | 영어는 agent 이름 · 환경변수(`SATURATION_LIMIT`)에만 있다 | 없음 |
| 감시줄 | 진입 사전 검사(`entry_preflight.py`)가 skill 첫머리에 내는 한 줄 | 9개 진입 skill 의 멈춤 문장 「사전 검사 결과 없음 — 그 자리에 감시줄이 없다(치환 실패 · 출력 소실)」 | 41곳/13파일 | 없음 | 없음 |
| 덜어 낸 것 | intent-sync 가 seed 를 압축하며 뺀 항목 (audit `## seed 에서 덜어 낸 것` 표) | 게이트 앞 공시 「seed 에서 덜어 낸 것 <N>개 — …」, 선택지 「되살리기」 | 약 39곳/10파일 | 없음 | 일상어에 가깝다 |
| 냉독 | 리뷰 엔진 밖에서 문서를 처음 읽는 사람처럼 되읽는 agent (`seed-readback` · `brief-readback`) | `brief_review_state.py` 의 `SHORT_COMPONENT`: `"readback": "냉독"`. 주석은 「질문의 경고 줄에 싣는 쉬운 말」이고, 그래서 「냉독 못 돎」이 질문에 실린다 | 약 47곳/11파일 | README 42행 「냉독 축(seed-readback)」 | 없음 |
| 덩어리 | 갈래 둘: ① 저자 편집 diff hunk (`said-hunk-<k>`, `hunks` JSON) ② 따로 승인할 수 있는 결정 묶음의 수 (finishing 신호) | ②만 질문에 보인다: 「신호 셋 — 덩어리 <n> · 파일 영역 <n> · 원문 갈래 <n>」 (finishing.md 41행, redecompose.md 57행). ①의 사용자 화면은 「저자 편집 N곳」 · 「편집 1–4」로 이 낱말을 피한다 | 약 70곳/12파일 | hunk 병기 없음 | ②는 finishing.md 32행에 모델용 정의가 있다 |
| 풀린 입력 | `@경로` 인자를 Read 로 풀어 낸 파일 원문 전체 | 주로 모델용 | 35곳/8파일 | 없음 | context-build SKILL 69행에 정의 |
| 끄기 변수 · 머리 메타 | kill switch 환경변수, frontmatter | `entry_preflight.py` 「끄기 변수 표를 읽지 못했다」, 「머리 메타(frontmatter)가 없다」 | — | **「머리 메타(frontmatter)」는 병기한 예** | — |

### 표 B — 모델이 읽는 글 · 내부 식별자에만 있는 것

| 낱말 | 가리키는 것 | 자리 | 규모 |
|---|---|---|---|
| 꼬리 · 지시 · 비움 · 출처꼬리 · 언급 · 떼기 | 질문 자리 종류. `ask_recommendation.py` 의 `KINDS`. 꼬리 = 라벨 끝 「(권장)」을 요구, 떼기 = 「꼬리를 뗀 이름으로 읽는다」 문장을 요구 | `shared/tests/fixtures/ask-sites.tsv` · `test_ask_recommendation.sh` · `ask_recommendation.py` 에만 있다. 「꼬리」는 모델용 문장 「라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다」로 새어 나와 있다 | 그 문장 37곳/16파일 |
| 고정 설명 · 고정 얻음 · 덧줄 · 질문 재료 | `docreview_ask.py` `render_material` 이 모델에게 내는 줄 머리. 「고정 설명」 = 결과가 정해진 선택지의 (평문, 얻음 · 내줌) | 엔진 출력과 `reviewing-document.md` 43행 지시. 사람에게는 이 줄 머리가 가지 않는다 | 10곳/3파일 (+ 테스트 12곳) |
| 처분 | subagent 발견을 누가 어떻게 소비 · 공시하는지 적는 앵커 `**처분** — consumer=…`. intent-sync 에서는 저자 편집을 둘지 되돌릴지도 뜻한다 | CLAUDE.md, plugin-authoring.md 35–37행, dispatch 자리마다 | `**처분** —` 줄 39곳/22파일. 처분 전체 155곳/43파일 |
| 담당자 · 담당자 세션 · 리더 세션 | 지휘자가 일을 보내는 따로 띄운 세션 또는 하위 agent | `conductor-dispatch.md` 3행에 「담당자(따로 띄운 세션 또는 하위 agent)」로 풀려 있다 | 담당자 143곳/23파일. 「담당자 세션」 7곳/5파일 |
| 펜스 | 같은 Bash 호출로 돌리는 코드 블록 | SKILL · references 전반 | 707곳/73파일 |
| 걸음 N · 지휘 순환 | 지휘 절차의 단계 | conducting-*.md | 63곳/17파일 |
| 박제 | brief 에 굳혀 싣는 것 | finishing.md 15곳 등 | 45곳/11파일 |
| 락 | 회귀 테스트 · 고정 검사 | **규칙 문서에 풀이 없이 쓰인다**: CLAUDE.md 28 · 98행, 철학 15 · 35행, plugin-authoring 41 · 58행 | 6곳 |
| 헌장 | project-init 이 만드는 프로젝트 원칙 문서 | project-init SKILL 30곳 | 37곳/5파일 |

**나머지를 찾는 방법**
- 질문 글: `rg -n 'question:|label:|header:' plugins shared -g '!**/tests/**'`
- 스크립트 출력: `rg -n '^[A-Z_]+ = \(?"' plugins/*/scripts shared/*/scripts`, `rg -n 'print\(.*[가-힣]' plugins shared -g '*.py'`
- 그대로 내라고 정한 줄: `rg -n '\[spec-distill\]|\[docreview\]|\[quality-gates\]' plugins shared -g '*.md'`
- 모두 심볼릭 링크를 보려면 `git ls-files` 로 코퍼스를 만든다.

### repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "shared/style/plain-language.md"
    anchor: "지어낸 말은 쓰지 않거나 처음 쓸 때 풀어 쓴다."
    line: 4
    claim: "레포에서 낱말을 정하는 유일한 문장이다. 같은 줄이 「번호·해시·필드 이름·내부 용어는 가리키는 내용을 문장으로 먼저 쓰고 괄호 안에만 둔다」를 함께 정한다. 적용 범위는 3행 「이 절은 사용자에게 보이는 글(답변·보고·질문·선택지·경고·PR 본문·커밋)에만 적용한다. 지시문·subagent 프롬프트·state 파일에는 적용하지 않는다」다. 무엇이 지어낸 말인지, 그 대신 쓸 이름의 기준(플랫폼 공식 이름 · 업계 이름 · 일상어)은 정하지 않는다."
    touches: []
    decides: [OQ3]
  - id: RC2
    path: "CLAUDE.md"
    anchor: "**Korean-primary, English-terms-only.**"
    line: 102
    claim: "Doc Conventions 는 레포 문서의 언어만 정한다. 영어는 식별자 · 고유명사 · 원문 인용 · 「기술 용어 중 자연스러운 한국어 대응이 없는 것」으로 한정한다. 한국어로 지어낸 낱말을 풀거나 병기하라는 조항은 없다. 이어지는 「범위」 줄은 플러그인이 사람에게 내는 글을 plain-language.md 로 넘긴다. 영어를 줄이라는 이 규칙이 ledger→원장 · disclosure→공시 · hunk→덩어리 같은 한국어 낱말을 낳는 쪽으로 작용할 수 있다. 이것은 추론이다."
    touches: []
    decides: [OQ3]
  - id: RC3
    path: "plugins/project-init/templates/project/glossary.md"
    anchor: "프로젝트 고유 도메인 용어. Phase 1에서 용어가 elicit된 경우에만 생성된다."
    claim: "레포에 있는 glossary 는 사용자 프로젝트용 템플릿뿐이다. devbrew 자신의 용어집 · glossary 파일은 없다. 이름에 glossary · 용어 · terms 가 든 파일은 이것과 test_stale_terms.sh · ac8_terms.py 뿐이다. docs/philosophy · plugin-authoring.md 에도 용어 정의 절이 없다."
    touches: []
    decides: [OQ3]
  - id: RC4
    path: "shared/tests/plain_language_block.py"
    anchor: "대상마다 넷을 잰다 — 표시 줄이 각각 정확히 한 번 · … · 표시 줄 사이(포함) 바이트가 정본과 같다."
    claim: "plain-language 규칙을 지키는 테스트는 블록의 바이트 동일성 · 자리만 잰다. 낱말을 검사하는 테스트는 없다. test_window_phrases.sh 는 창 밖을 가리키는 옛 문구 5개의 부재와 새 문장 존재만 본다. test_stale_terms.sh 는 개명 잔존을 막는 락이다. tools/plain-language 의 측정기는 창 밖 문구 · 얻음/내줌 비율 · 「전문」 줄 비율을 잰다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC5
    path: "shared/tests/test_plain_language_block.sh"
    anchor: "새 SKILL.md · 명령 파일이 블록 없이 들어오면 RED 다."
    claim: "규칙 블록은 진입 skill 11개 SKILL.md 에 복사돼 있고 테스트가 정본과의 동일성을 강제한다. 11개는 plugin-audit · project-init · artifact-critique · quality-pipeline · context-build · epic-conductor · intent-sync · reviewing-brief · roadmap-draft · roadmap-status · spec-review 다. 레포는 이 블록을 「사람에게 쓰는 글」(블록 제목) 또는 「쉬운 말 규칙」(epic-conductor SKILL · conductor-dispatch.md)이라 부른다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC6
    path: "docs/superpowers/interview/2026-10-03-plain-language-voice-interview.md"
    anchor: "정의 없이 쓰는 지어낸 말(끈·락·이빨 같은 것)"
    line: 15
    claim: "지어낸 말 조항의 출처 기록이다. 쉬운 말 문제의 원인으로 지어낸 말과 함께 「사용자에게 보이는 문구를 테스트로 고정」 같은 레포 규칙을 꼽았다. 거기서 예로 든 「락」은 지금도 CLAUDE.md(28·98행) · 철학 문서(15·35행) · plugin-authoring.md(41·58행)에 풀이 없이 쓰인다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC7
    path: "shared/tests/ask_recommendation.py"
    anchor: "QUESTION_KINDS = (\"꼬리\", \"지시\", \"비움\", \"출처꼬리\")"
    line: 40
    claim: "질문 자리 종류 이름 여섯(꼬리 · 지시 · 비움 · 출처꼬리 · 언급 · 떼기)은 ask-sites.tsv · test_ask_recommendation.sh · ask_recommendation.py 안에만 있는 내부 식별자다. 사람에게 보이는 글에는 없다. 다만 떼기 종류가 요구하는 문장 「라벨 끝의 「(권장)」 · 「(Recommended)」 꼬리를 뗀 이름으로 읽는다」가 모델용 skill · reference 16파일 37곳에 박혀 있다."
    touches: []
    decides: [OQ2, OQ5]
  - id: RC8
    path: "shared/docreview/scripts/docreview_ask.py"
    anchor: "lines.extend(\"고정 설명: \" + fixed_desc_line(label, key) for label, key in b[\"fixed\"])"
    line: 206
    claim: "「고정 설명」 · 「고정 얻음」 · 「덧줄」은 문서 리뷰 엔진이 모델에게 내는 질문 재료의 줄 머리다. reviewing-document.md 43행이 「그 밖의 선택지는 묶음의 「고정 설명」을 그대로 쓴다」고 지시한다. 사람에게는 줄 머리가 아니라 그 안의 문구(예: 「얻음: 지금 정하지 않고 넘어간다 · 내줌: …」)가 간다. 선택지 설명의 문구를 스크립트가 고정해 둔 자리다."
    touches: []
    decides: [OQ2, OQ4]
  - id: RC9
    path: "shared/style/plain-language.md"
    anchor: "모든 선택지의 설명을 「얻음: … · 내줌: …」 한 줄(길어도 세 줄)로 쓰고, 내줌은 그 선택이 틀렸다고 드러날 때 원인이 될 것 하나다."
    line: 6
    claim: "「얻음 · 내줌」은 사람에게 가장 많이 보이는 지어낸 표지다. 추천이 있는 모든 질문의 설명에 실리고 skill · reference · 스크립트 29파일에 150곳이다. 「얻음:」을 센 수다. 장단점 · 대가 같은 일상어 병기도 사용자 쪽 풀이도 없다. 이 표지가 있는지는 ask_recommendation.py(GAIN, GIVE = \"얻음:\", \"내줌:\")와 test_window_phrases.sh 가 잰다."
    touches: []
    decides: [OQ3, OQ4, OQ5]
  - id: RC10
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "PR_UNCHECKED = \"PR 상태 미확인 — 지휘자를 돌려라\""
    line: 90
    claim: "스크립트가 사람에게 그대로 내는 문자열에 지어낸 낱말이 풀이 없이 들어 있다. 예: roadmap_status.py 「지휘자를 돌려라」 · 「기계 상태를 읽지 못해」(HOLD). control_plane.py 「셀 수 없음 — 기계 상태를 읽지 못해 원장을 모른다」. seed_edit_screen.py 「리뷰 원장을 읽지 못했다 — 권장을 붙이지 않는다」. conductor_ledger.py 「실행 원장 없음」. 9개 진입 skill 의 멈춤 문장 「그 자리에 감시줄이 없다」. saturation.md 「포화 판정 <k>/<limit>」. finishing.md · redecompose.md 의 질문 「신호 셋 — 덩어리 <n> · 파일 영역 <n> · 원문 갈래 <n>」. plain-language 9행은 이런 스크립트 줄을 「그대로 쓰고, 자기 말로 다시 풀거나 덧붙이지 않는다」고 정하므로 모델이 풀어 줄 길도 막혀 있다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC11
    path: "plugins/spec-distill/scripts/brief_review_state.py"
    anchor: "# 질문의 경고 줄에 싣는 쉬운 말 — 열거 밖 값은 원문 그대로 둔다(숨기지 않는다)."
    line: 175
    claim: "「쉬운 말」로 바꾸는 자리가 지어낸 말을 낳는 사례다. 내부 키 readback 을 사용자용 「냉독」으로, unavailable 을 「못 돎」으로 옮겨 경고 줄에 「냉독 못 돎」이 실린다."
    touches: []
    decides: [OQ3]
  - id: RC12
    path: "plugins/spec-distill/README.md"
    anchor: "지휘자(`epic-conductor`)는 fan-out 앞에 규모"
    line: 150
    claim: "병기 관행은 자리마다 다르다. 첫 풀이나 병기가 있는 예: README 7·14행 「(컨텍스트 쌓기)」, README 150행 「지휘자(`epic-conductor`)」(첫 등장 83행엔 없다), entry_preflight.py 「머리 메타(frontmatter)」, CLAUDE.md 「흡수(dedup)와 강제(coercion)」, conductor-dispatch.md 3행 「담당자(따로 띄운 세션 또는 하위 agent)」, CLAUDE.md 「지휘 기계 상태(`machine.md`)」. 병기가 없는 예: 원장(「원장(ledger)」 꼴 0건), 공시(「공시(disclosure)」 0건), 덩어리, 감시줄, 포화 판정, 얻음 · 내줌. 영어 원어는 대개 파일 · agent · CLI 이름(readback, saturation-judge, ledger, hunks)으로만 곁에 있다."
    touches: []
    decides: [OQ3]
  - id: RC13
    path: "plugins/spec-distill/scripts/seed_edit_screen.py"
    anchor: "lines = [\"저자 편집 %d곳 — 달라진 문장만 보입니다\" % len(hunks)]"
    line: 388
    claim: "같은 대상에 내부 낱말과 사용자 화면 낱말이 이미 갈린 자리가 있다. 저자 편집 diff hunk 는 SKILL · 스크립트 · stderr 에서 「덩어리」(약 70곳)인데, 사용자 화면과 질문(header 「저자 편집」, 「편집 1–4」)은 그 낱말을 쓰지 않는다. 같은 「덩어리」가 finishing.md 에서는 「따로 승인할 수 있는 결정 묶음」이라는 다른 뜻으로 질문에 보인다."
    touches: []
    decides: [OQ3]
  - id: RC14
    path: "plugins/spec-distill/CHANGELOG.md"
    anchor: "의도 싱크"
    claim: "이번 질문의 출발 예 가운데 「공통 지침」 · 「쉬운 말 절」은 plugins · shared · 규칙 문서에 0건이다. docs/superpowers/intent/2026-11-29-obvious-tradeoff-text-* 에만 있다(공통 지침 34곳/3파일). 「의도 싱크」는 plugins 에서 CHANGELOG 1곳뿐이고 나머지는 docs 의 옛 인터뷰 · 계획 기록(124곳/27파일)이다. 레포 본문이 이 규칙을 부르는 이름은 「사람에게 쓰는 글」 · 「쉬운 말 규칙」이다."
    touches: []
    decides: [OQ1, OQ3]
unanswered: "④에서 플랫폼 공식 이름(예: Claude Code 문서의 hunk · frontmatter · subagent 대응어)과 대조하는 일은 레포 밖 근거라 하지 않았다. 처음 쓸 때 풀어 쓰는지는 README · 정의 자리에서만 확인했고, 사람에게 보이는 줄마다 확인하지는 않았다."
```

### 근거 파일
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/style/plain-language.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/CLAUDE.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/tests/test_plain_language_block.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/tests/plain_language_block.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/tests/test_window_phrases.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/tests/fixtures/ask-sites.tsv
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/tests/ask_recommendation.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/docreview/scripts/docreview_ask.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/docreview/references/reviewing-document.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/scripts/seed_edit_screen.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/scripts/brief_review_state.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/scripts/roadmap_status.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/scripts/control_plane.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/skills/context-build/references/finishing.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/skills/context-build/references/saturation.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/README.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/project-init/templates/project/glossary.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/docs/superpowers/interview/2026-10-03-plain-language-voice-interview.md
~~~~~~

### 조사 8 — orchestrator · R1 · 묶음 2

- 웹 — https://code.claude.com/docs/en/context-window — 「Invoked skill bodies | Re-injected, capped at 5,000 tokens per skill and 25,000 tokens total; oldest dropped first」 · 「System prompt and output style | Both still apply」 · 「Context that hooks added earlier | Summarized with the rest of the conversation」 · 「SessionStart hooks that match the `compact` source | Claude Code runs them and adds their output to the compacted context」 (1차 · 확인 2026-11-29) [→ OQ1]
- 웹 — https://code.claude.com/docs/en/skills — 「When you or Claude invoke a skill, the rendered `SKILL.md` content enters the conversation as a single message and stays there across later turns.」 · 「Claude Code does not re-read the skill file on later turns」 · 「Each command is replaced with `[shell command execution disabled by policy]` instead of being run.」 · 표 행 `user-invocable: false` — 「Description in context, full skill loads when invoked」. 압축 뒤 다시 붙는 것이 렌더본인지는 그 페이지가 글로 말하지 않는다 (1차 · 확인 2026-11-29) [→ OQ1]
- 웹 — https://code.claude.com/docs/en/output-styles — 「`force-for-plugin` ... Plugin output styles only. Set to `true` to apply this style automatically whenever the plugin is enabled. Overrides the user's `outputStyle` setting. If multiple enabled plugins set this, Claude Code uses the first one loaded.」 · 「Other subagents run their own system prompt, so styles don't change how they respond.」 (1차 · 확인 2026-11-29) [→ OQ1]
- 웹 — https://code.claude.com/docs/en/sub-agents — 「`skills` | ... Skills to preload into the subagent's context at startup. The full skill content is injected, not only the description.」 플러그인 agent 가 이 칸을 지원한다는 문장은 없다 — 무시되는 칸 목록(`hooks` · `mcpServers` · `permissionMode`)에 없을 뿐이다 (1차 · 확인 2026-11-29 · 플러그인 agent 지원은 확인 못 함) [→ OQ1]
- 웹 — https://code.claude.com/docs/en/plugins-reference — 「A `CLAUDE.md` at the plugin root isn't loaded as context, and `claude plugin validate` warns when it finds one. To include instructions that load into Claude's context, put them in a skill.」 (1차 · 확인 2026-11-29) [→ OQ1]
- 웹 — https://code.claude.com/docs/en/hooks-guide — 「Use a `SessionStart` hook with a `compact` matcher to re-inject critical context after every compaction.」 (1차 · 확인 2026-11-29) [→ OQ1]
- 본체 관찰(레포 주장 · 웹 주장 아님) — 이 세션(Claude Code 2.1.332)에서 대화가 압축된 뒤 다시 붙은 intent-sync skill 본문은 첫머리의 쉬운 말 블록과 `[devbrew-entry] ok plugin=spec-distill skill=intent-sync root=…` 줄(= `!` 사전 검사의 출력)을 담고 있었고 뒤쪽은 「skill content truncated for compaction」 으로 잘려 있었다. 다시 붙는 것은 `!` 출력이 든 렌더본이고 앞부분만 남는다 — 관찰 한 번이다.

## R1

### 지금 이해
조사 일곱(여섯 도착 · 바깥 선례 하나는 아직 도는 중)과 본체 확인으로, 공통 지침을 담을 그릇의 사실과 걷어낼 장치의 범위가 잡혔다. 경로 (a) — 레포와 공식 문서에서 확인한 사실이다. 이 라운드의 질문은 경로 (b) 판단이다.
조사 호출 8/60 · 이 라운드 본체 직접 1
줄인 사실 28개

- 대체됨: 공통 지침 블록의 사본이 15곳이다(Phase 0 audit D19) → SKILL.md 11곳이다. 15는 2026-10-08 설계 때의 수(skill 8 + 명령 파일 7)이고 명령 파일은 지금 없다 (조사 4)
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
- 조사가 낸 레포 주장 가운데 위 줄에 싣지 않은 것은 조사 블록에 임시 id 로 남아 있다 — 뒤 라운드에서 쓸 때 확인하고 번호를 붙인다
- 웹 주장(조사 6)은 본체가 공식 문서 여섯 쪽으로 다시 확인했다(조사 8). 플러그인 agent 의 `skills` 칸 지원과, 설치본에서 skill 폴더 안 파일을 Read 할 때 권한 질문이 뜨는지는 확인 못 함이다
- 이번 방향이 바꾸는 옛 사용자 결정: 2026-11-15 의 D1.1 · D2.10 · D2.6(추천이 없어도 얻음 · 내줌). 끝맺음의 확정 확인에서 재결정으로 보인다

### 다음 결정
OQ1: 공통 지침을 어디에 담을까 · 추천: `!` 사전 검사 줄에 얹는다
OQ5: 추천 표시(「(권장)」 · 첫 자리) 쪽 장치도 이번에 걷을까 · 추천: 규칙 한 줄만 남기고 장치는 걷는다
OQ6: 정리된 글 선호의 범위 · 추천: 화면에 보이는 글만

### 질문
이 라운드의 선택지 설명은 얻음 · 내줌 꼴이 아니라 바뀐 뒤의 꼴(이 선택지의 뜻 · 고르면 일어날 일, 얻는 것 · 내주는 것은 있을 때만, 추천 쪽 단점은 적음)로 쓴다 — 사용자가 Phase 0 에서 확인한 「바뀐 뒤 질문이 어떻게 보일지를 미리 보여 준다」 · 「예시는 steelman 밖의 자리까지」 를 따른 것이고, 이 skill 의 라운드 규약(모든 설명을 얻음 · 내줌 한 줄)에서 벗어난 자리다.

- 질문 1(OQ1 · header 「지침 자리」): 공통 지침(지금 SKILL.md 11곳에 14줄씩 복사된 글쓰기 규칙)을 한 곳으로 옮길 때 어느 방식으로 갈까요? 말씀하신 「비대화」가 파일 크기인지, 대화에 실리는 양인지에 따라 갈립니다.
  - 「사전 검사 줄에 얹기 (권장)」 — 원본을 파일 하나로 두고, SKILL.md 마다 이미 있는 사전 검사 한 줄이 그 내용을 불러옵니다. SKILL.md 에서 14줄이 빠지고, 권한 질문 없이 실리며, 압축 뒤에도 skill 앞부분에 남습니다(이번 세션에서 확인). 내주는 것: 대화에 실리는 양은 지금과 같습니다 — 부른 skill 마다 한 번씩 실립니다.
  - 「따로 둔 skill 하나」 — 지침을 skill 하나로 만들고 각 skill 이 첫머리에서 그것을 부릅니다. 세션에 한 번만 실려 대화에 실리는 양이 가장 적습니다. 내주는 것: 모델이 부르는 걸음을 건너뛰면 지침이 없고, 긴 세션이 압축되면 가장 먼저 부른 skill 이라 먼저 빠집니다. 플러그인 넷이 각자 사본을 갖거나 한 플러그인에 기대야 합니다.
  - 「설계에서 재 보고 정한다」 — 지금 정하지 않습니다. 다음 단계가 두 방식을 실제로 돌려 보고 그 결과와 함께 다시 묻습니다.
- 질문 2(OQ5 · header 「추천 표시」): 추천 표시 규칙(추천을 첫 자리에 두고 라벨 끝에 「(권장)」)을 지키게 하는 장치도 이번에 걷을까요? 규칙 자체는 Claude Code 질문 도구가 원래 하는 습관과 같습니다. 장치는 질문 자리 162줄 목록과 검사, 그리고 skill 글의 질문 옆에 박힌 문장 99줄이고, 그 검사는 얻음·내줌 검사와 한 스크립트입니다.
  - 「규칙 한 줄만 남긴다 (권장)」 — 공통 지침에 추천 표시 한 줄만 남기고 목록·검사·질문 옆 문장을 지웁니다. 내주는 것: 어느 질문에서 표시가 빠져도 테스트가 알리지 않습니다.
  - 「추천 표시 장치는 그대로」 — 얻음·내줌 검사만 떼어 내고 추천 표시 검사와 목록은 남깁니다.
  - 「규칙까지 뺀다」 — 공통 지침에서도 추천 표시 줄을 지우고 도구의 기본 습관에 맡깁니다. 한국어 「(권장)」 대신 영어 「(Recommended)」가 섞여 나올 수 있습니다. 답을 글자로 읽는 스크립트는 지금도 두 꼬리를 다 받습니다.
- 질문 3(OQ6 · header 「정리된 글」): 「산문보다 정리된 글」을 어디까지 걸까요? 지금 공통 지침은 화면에 보이는 글에만 걸리고 「제목과 목록으로 나누되」라는 줄이 이미 있습니다. seed 파일은 일부러 산문만 받게 만들어져 있습니다(칸을 미리 파 두면 내용이 칸 모양에 맞춰진다는 이유).
  - 「화면에 보이는 글만 (권장)」 — 답변·보고·질문에 걸고 seed·brief 파일의 꼴은 그대로 둡니다. 내주는 것: seed 파일을 직접 열면 여전히 산문입니다.
  - 「사람이 검토하는 파일까지」 — seed·brief 파일 자체도 제목과 목록으로 쓰게 합니다. seed 의 산문 전용 검사와 그 이유를 다시 설계해야 해서 일이 커집니다.
- 질문 4(OQ3 · header 「용어 범위」): 지어낸 낱말을 표준 이름으로 바꾸는 일을 이번에 어디까지 할까요? (규모와 바깥 지침의 기준 — 이미 있는 이름이 있으면 그 이름, 없으면 일상어, 지어낸 말이 꼭 필요하면 처음 쓸 때 풀이 — 을 질문 글에 실었다)
  - 「화면에 나오는 낱말부터 (권장)」 · 「레포 전체를 한 번에」 · 「기준만 넣고 바꾸기는 다음에」

### 답
→ S2 (질문 1 — 「사전 검사 줄에 얹기 (권장)」 고름)
→ S3 (질문 2 — 「규칙까지 뺀다」 고름)
→ S4 (질문 3 — 직접 적음: 「2, 글을 정리하는것과 모양에 맞춰진다는 거는 조금 다른거 같아 정리된 글을 만든다는거는 지침으로 줄 수 있는거지 템플릿이 아니자나 맞는지 이야기해줘」)
→ S5 (질문 4 — 고른 선택지 없음 · 직접 적음: 「용어 방향이 일상이인거야? 표준어를 지향하자 했는데.」)
→ S6 · S7 (질문 뒤에 물음 없이 보낸 글 둘: 「그리고 기존에 말을 하는데 영향을 줬던게 있다면 정리를 한번 해야겠네」 · 「없는거보다 있는게 문제가 되는거니까」)

### 조사 7 — open-researcher · R1 · 묶음 1

~~~~~~
조사를 마쳤다. 주장은 웹 42건, 레포 5건이다. 모든 주장의 확인한 날은 2026-11-29 이다.

판정하지 않고, 가이드끼리 어긋나는 곳은 아래에 짝으로 적었다.
- 기본 선택과 순서: Microsoft Win32 와 NN/g 는 기본 선택을 권한다. GOV.UK 는 미리 고르지 말라 한다. 순서는 Microsoft 가 「논리 순서, 알파벳 순 비권장」이고 GOV.UK 가 「기본은 알파벳 순」이다.
- 「(Recommended)」 꼬리: Microsoft Win32 와 Codex 가 쓴다. IPDAS 는 결정 보조 자료가 「non-directive」 이기를 요구한다.
- 형식 제약과 성능: 형식 제약이 추론 성능을 떨어뜨린다는 연구(Tam 등)가 있고, 이를 반박하는 글(dottxt)도 있다.
- 정리된 글 대 산문: digital.gov · Microsoft · NN/g 는 목록이 훑어 읽기를 돕는다고 본다. 같은 NN/g · Cloudflare 와 Anthropic 의 claude.ai 시스템 프롬프트는 목록 남용과 문서의 목록 사용을 경계한다.

```yaml
evidence:
  # ── (a) 선택지를 고르게 하는 글 · 추천 · 기본값 ──
  - url: "https://learn.microsoft.com/en-us/windows/win32/uxguide/ctrl-radio-buttons"
    supports: both
    claim: "Microsoft Win32 UX 지침의 라디오 버튼 절. 강하게 권하는 선택지는 라벨에 \"(recommended)\" 를 단다. 보충 설명이 아니라 라벨에 단다. 기본 선택은 첫 선택지로 하고, 그 순서가 논리에 맞지 않으면 예외다. 라벨은 선택지끼리의 차이에 초점을 맞춘다. 설명이 더 필요하면 따로 둔 정적 글로 쓴다. 원문: \"Adding an explanation to one radio button doesn't mean that you have to provide explanations for all the radio buttons ... use explanations only when necessary. Don't merely restate the label for consistency.\" 즉 모든 선택지에 설명을 채우는 것을 요구하지 않고, 일관성만을 위해 채우는 것을 막는다. 순서는 논리 순서(고를 가능성 높은 순 · 쉬운 순 · 위험 적은 순)를 권하고 알파벳 순은 권하지 않는다. 이 지침은 Windows 7 용으로 쓰였고 갱신되지 않았다고 페이지가 밝힌다(페이지 updated_at 2025-03-11)."
    touches: []
    decides: [OQ4, OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://learn.microsoft.com/en-us/windows/win32/uxguide/ctrl-radio-buttons"
    supports: both
    claim: "같은 지침의 Default values 절. 기본 선택은 늘 하나 둔다. 가장 안전하고 사적인 선택지를 고르고, 그것이 따질 거리가 아니면 가능성 높거나 편한 것을 고른다. 예외로 기본 선택을 두지 않는 때가 있다. 안전 · 보안 · 법적 이유로 사용자가 명시적으로 골라야 할 때, 그리고 「The goal is to collect unbiased data. Default values would bias data collection.」 일 때다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://design-system.service.gov.uk/components/radios/"
    supports: alternative
    claim: "GOV.UK Design System 의 라디오 절. 선택지를 미리 고르지 말라(\"Do not pre-select radio options\"). 순서는 기본이 알파벳 순이다. 많이 고르는 순으로 놓으면 도움이 될 수 있지만 그 순서는 \"can reinforce bias in your service\" 라서 조심해 쓴다. 각 선택지의 hint 는 마침표 없는 짧은 한 문장이다. Microsoft Win32 지침(기본 선택을 두고 첫 자리에, 알파벳 순 비권장)과 기본값 · 순서 둘 다에서 어긋난다."
    touches: []
    decides: [OQ4, OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://www.nngroup.com/articles/radio-buttons-default-selection/"
    supports: both
    claim: "NN/g, Kara Pernice, 2014-06-01. 기본 지침은 라디오 하나를 기본으로 선택해 두는 것이다. 가장 많이 원하는 선택지를 알면 미리 고르는 것이 일을 빠르게 하고, 낯선 선택에서 사용자를 돕는다. 반면 \"Default selections can coax people down a particular path\" 이고 넘겨짚은 기본값(presumptuous default)은 피한다. 기본값은 지표 · 과거 주문 · 설문 같은 자료로 정하라고 한다(요약은 WebFetch 의 정리 기준)."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://developer.apple.com/design/human-interface-guidelines/alerts.md"
    supports: both
    claim: "Apple HIG Alerts. 마지막 변경은 2024-02-02 의 「default · Cancel 버튼 지침 보강」이다. 버튼 이름은 누르면 생기는 결과를 한두 낱말로 쓴다. 'OK' 는 정보만 알리는 알림에서만 쓴다. 글과 버튼 이름이 분명하면 버튼을 설명하지 않는다(\"Avoid explaining alert buttons\"). 기본 버튼은 줄의 끝쪽이나 쌓인 버튼의 맨 위에 둔다. 사람들이 Return 으로 넘기지 않고 알림을 읽게 하려면 어떤 버튼도 기본으로 두지 않는다."
    touches: []
    decides: [OQ4, OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://ideas.repec.org/a/cup/bpubpo/v3y2019i02p159-186_00.html"
    supports: alternative
    claim: "Jachimowicz · Duncan · Weber · Johnson (2019), 「When and why defaults influence decisions」, Behavioural Public Policy 3(2):159-186. 연구 58개(n=73,675)를 묶은 메타분석이다. 미리 고른 선택지를 고를 가능성이 커지고, 전체 효과는 d=0.68 이다. 기본값이 선택 설계자의 권유로 읽힐 때(endorsement) 효과가 더 크다. 연구 대부분이 양의 효과지만 유의하지 않은 것도 있고 음의 효과가 둘이다. 초록 수준으로만 확인했다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  # ── (b) 결정 지원 ──
  - url: "https://decisionaid.ohri.ca/IPDAS/PolicyBrief_IPDAS_5.0.pdf"
    supports: both
    claim: "IPDAS 5.0 Policy Brief(2025-03, Stacey 등). 환자용 결정 보조 자료로 인정받는 필수 조건 가운데 다음이 있다. 선택지의 좋은 점(benefits)을 적는다. 나쁜 점(harms)을 적는다. 어떤 좋은 점 · 나쁜 점이 자기에게 가장 중요한지 생각하게 하거나, 결과를 겪는 것이 어떤지 적는다. 편향을 줄이는 핵심 조건은 「Shows negative/positive features of options in a balanced manner (e.g., neutral, unbiased, non-directive, complete)」 이다. 즉 한쪽으로 이끌지 않는다(non-directive)를 요구한다. 바람직한 조건(enhancing)에는 선택지의 좋은 점 · 나쁜 점을 나란히 비교할 수 있게 하는 것과, 무엇이 자기에게 중요한지 가려 보게 하는 명시적 방법이 있다. 새로 낸 조건 가운데 「use evaluative labels」 등 셋은 채택되지 않았다."
    touches: []
    decides: [OQ4, OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://decisionaid.ohri.ca/IPDAS/PolicyBrief_IPDAS_5.0.pdf"
    supports: current
    claim: "같은 문서의 Health literacy 영역(바람직한 조건). 인지 부담을 줄이는 방법으로 「plain language; glossary of key terms; bullet points; simple navigation」 을 든다."
    touches: []
    decides: [OQ3, OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://eprints.whiterose.ac.uk/175152/10/0272989x211035681.pdf"
    supports: both
    claim: "IPDAS Evidence Update 2.0 편집 글(Stacey · Volk, Medical Decision Making 2021;41(7):729-733). 최소한의 결정 보조 자료는 상태 · 결정 · 선택지 · 좋은 점과 나쁜 점을 적고, 어떤 좋은 점과 나쁜 점이 가장 중요한지 가려 보게 돕는다. 처음 체크리스트는 74개 항목을 있음/없음으로 매겼다. 「Given the number of IPDAS items and some challenges with applying the items」 때문에 최소 기준 세트를 따로 만들었다. 항목이 많아 적용하기 어려웠다는 데까지만 말하고, 칸 채우기 자체가 형식이 된다는 주장은 아니다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://pmc.ncbi.nlm.nih.gov/articles/PMC8669108/"
    supports: current
    claim: "Zhao 등(2021, The Breast) 범위 검토의 부록에 IPDASi 항목이 인용되어 있다. 「The DST shows the negative and positive features of options with equal detail」. 같은 검토는 검토한 도구들에서 「Advantages and disadvantages of options were not adequately described」 라고 보고한다. IPDASi 항목을 이 2차 문헌에서 옮겨 읽었다."
    touches: []
    decides: [OQ4]
    source_kind: secondary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://80000hours.org/career-guide/career-decisions/"
    supports: alternative
    claim: "80,000 Hours 진로 결정 안내(2차, 의견 글). 장단점 목록을 비판한다. 장단점 목록은 「encourage you to make a long list of factors but with little prioritisation between them」, 그리고 두 선택지만 나란히 견주게 만든다. 대신 선택지를 더 만들고(좁은 틀은 가장 위험한 편향), 3-7개 기준으로 점수를 매기되 점수를 그대로 따르지 말라고 한다. 장단점 목록 자체를 시험한 연구는 인용하지 않는다(Nutt 1993/1998 등 선택지 수에 관한 연구만 든다)."
    touches: []
    decides: [OQ4]
    source_kind: secondary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://uhra.herts.ac.uk/handle/2299/10294"
    supports: both
    claim: "Option Grid(Elwyn 등 2013). 환자가 자주 묻는 질문을 행으로 두고 선택지를 열로 두어, 한 쪽에서 선택지를 빠르게 견주게 하는 표다. 검색 요약으로만 확인했다. 효과 연구는 읽지 못했다."
    touches: []
    decides: [OQ4]
    source_kind: secondary
    checked_at: "2026-11-29"
    certainty: uncertain
  # ── (c) LLM 에이전트가 묻는 방식 ──
  - url: "https://code.claude.com/docs/en/agent-sdk/user-input"
    supports: both
    claim: "Claude Agent SDK 공식 문서의 AskUserQuestion 질문 형식은 다음과 같다. question(전체 질문 글), header(최대 12자), options(2-4개, 각각 label 과 description, TS 는 preview 선택), multiSelect. 한 번 부를 때 질문은 1-4개다. 'Other' 자유 입력은 클라이언트가 붙인다. 예시 description 은 \"Brief overview\" · \"Full explanation with examples\" 처럼 짧은 구절이다. 추천 표시나 장단점 쓰는 법에 대한 지침은 이 공식 문서에 없다."
    touches: []
    decides: [OQ4, OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "claude-code 2.1.332 (plugins/*/dependencies.md, 2026-11-26 잼)", latest: "claude-code 2.1.332 (npm registry latest)"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/tools-reference"
    supports: both
    claim: "Claude Code 도구 문서의 AskUserQuestion 행: \"Asks multiple-choice questions to gather requirements or clarify ambiguity.\" 답은 선택지를 고르거나 'Other' 행 · 메모 칸에 글로 쓴다. 자동 진행 시간이 있다. 입력 없이 시간이 지나면 이미 고른 선택지를 제출하고, 사용자가 자리를 비웠을 수 있다고 Claude 에 알려 Claude 가 스스로 판단해 진행한다. 백그라운드 세션 · 화면 낭독 모드 · Remote Control 에서는 시간이 돌지 않는다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "claude-code 2.1.332", latest: "claude-code 2.1.332"}
    certainty: confirmed
  - url: "https://dev.to/_94be737e156beb4d74df2/claude-code-tools-deep-dive-1-askuserquestion-4ck1"
    supports: current
    claim: "Claude Code 의 AskUserQuestion 도구 설명(모델이 보는 글)에 \"If you recommend a specific option, make that the first option in the list and add \\\"(Recommended)\\\" at the end of the label\" 이 있다고 커뮤니티 글이 인용한다. 같은 글은 'Other' 를 자동으로 붙이니 넣지 말라는 지시와 \"Use this tool only when you are blocked on a decision that is genuinely the user's to make\" 도 인용한다. 공식 문서에는 이 글이 없다. 어느 판에서 뽑았는지도 밝히지 않는다."
    touches: []
    decides: [OQ5]
    source_kind: secondary
    checked_at: "2026-11-29"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/openai/codex/main/codex-rs/core/src/tools/handlers/request_user_input_spec.rs"
    supports: both
    claim: "OpenAI Codex 공식 저장소의 request_user_input 도구 정의(main 가지). 질문은 \"Prefer 1 and do not exceed 3\" 이고, question 은 \"Single-sentence prompt\", header 는 12자 이하다. options 는 \"Provide 2-3 mutually exclusive choices. Put the recommended option first and suffix its label with \\\"(Recommended)\\\".\" label 은 \"User-facing label (1-5 words)\" 이다. description 은 \"One short sentence explaining impact/tradeoff if selected.\" 이다. 'Other' 는 클라이언트가 붙인다. 추천 첫 자리와 꼬리 표기는 레포의 지금 규칙과 같다. 설명 칸은 「영향/대가 한 문장」으로, 얻음 · 내줌 두 칸으로 가르지 않는다."
    touches: []
    decides: [OQ4, OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "레포가 이 도구를 쓰지 않음 — 해당 없음", latest: "openai/codex main (2026-11-29 읽음)"}
    certainty: confirmed
  - url: "https://cursor.com/docs/agent/planning"
    supports: both
    claim: "Cursor Plan Mode 공식 문서: \"Agent asks clarifying questions to understand your requirements\". 질문의 꼴(객관식 여부) · 추천 표시 · 설명을 쓰는 법은 이 문서에 없다. 2-4개 선택지와 multi-select 가 있다는 것은 포럼 글(2차)에서만 보았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://code.visualstudio.com/docs/copilot/reference/copilot-vscode-features"
    supports: both
    claim: "VS Code(GitHub Copilot)에 '#vscode/askQuestions' 도구(대화형 질문 carousel 로 되묻기)가 있다는 것은 검색 요약에만 나왔다. 이 URL 을 직접 읽었을 때는 그 행이 없었다. 선택지를 쓰는 지침은 찾지 못했다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-11-29"
    certainty: uncertain
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices"
    supports: alternative
    claim: "Anthropic 프롬프트 모범 사례에서 고정 양식 · 예시와 관련된 대목은 넷이다. (1) \"Examples are one of the most reliable ways to steer Claude's output format, tone, and structure.\" (2) 예시는 \"vary enough that Claude doesn't pick up unintended patterns\". (3) \"The formatting style used in your prompt might influence Claude's response style\". 원하는 출력 꼴에 프롬프트 꼴을 맞추라고 한다. (4) 하지 말 것보다 할 것을 말하라(\"Tell Claude what to do instead of what not to do\"). 고정 양식 · 예시가 출력을 그 모양으로 끌어당긴다는 취지에 가장 가까운 1차 문장들이다."
    touches: []
    decides: [OQ5, OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
    supports: alternative
    claim: "Anthropic Skill 작성 모범 사례. \"Match the level of specificity to the task's fragility and variability\". 여러 길이 맞고 맥락에 따라 판단할 일에는 높은 자유(글 지시)를, 깨지기 쉽고 일관성이 중요한 일에는 낮은 자유(정확한 스크립트)를 준다. Template pattern 은 엄격한 꼴(API 응답 · 데이터 형식, \"ALWAYS use this exact template\")과 유연한 꼴(\"Here is a sensible default format, but use your best judgment\")을 가른다. Use consistent terminology 절은 한 개념에 한 낱말을 쓰라고 한다."
    touches: []
    decides: [OQ3, OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
    supports: alternative
    claim: "Anthropic 엔지니어링 글(Effective context engineering). 「right altitude」 를 두 실패 사이에 둔다. 하나는 \"hardcoding complex, brittle logic in their prompts to elicit exact agentic behavior\", 다른 하나는 구체 신호가 없는 막연한 지침이다. 예시는 강하게 권하되 \"stuff a laundry list of edge cases\" 대신 다양하고 대표적인 예시를 고르라고 한다. \"examples are the 'pictures' worth a thousand words\"."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1"
    supports: both
    claim: "Anthropic, Prompting Claude Fable 5.1. Formatting in chat 절: 예전 모델은 대화에서 글머리 · 굵게를 지나치게 썼다. 그래서 많은 프롬프트에 서식을 막는 규칙이 있다. Fable 5.1 은 반대로 머리말 · 목록을 덜 쓴다. 서식을 막는 문구는 지우거나 「언제 서식이 맞는가」 규칙으로 바꾸라고 한다. 예시 규칙은 \"Use lists and bullet points when asked to, or when the content is multifaceted enough that they help with clarity\" 이다. 공통 모범 사례 문서도 서식 억제 블록이 Fable 5.1 에서 \"can suppress structure the content needs\" 라고 적는다. Writing density 절: Fable 5.1 의 산문은 문장이 길고 문단 나눔이 적어 더 빽빽할 수 있다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/release-notes/system-prompts/claude-fable-5-2"
    supports: alternative
    claim: "claude.ai 시스템 프롬프트(Claude Fable 5.2, 2026-11-09 판, Claude Code 가 아니라 claude.ai 앱용)의 lists_and_bullets 절. 서식은 명확성에 필요한 최소로 한다. 목록 · 글머리는 요청이 있거나 내용이 그만큼 여러 갈래일 때만 쓴다. 보고서 · 문서 · 기술 문서 · 설명은 요청이 없으면 글머리 · 번호 목록 없이 산문으로 쓴다. 같은 프롬프트는 질문을 하면 한 응답에 하나를 넘기지 않는다고 적는다. 투표 결정을 도울 때는 사용자가 중시하는 것을 중심으로 정리하고 \"shows where each option fits or cuts against those priorities\" 라고 한다. 법률 · 금융 질문에는 \"confident recommendations\" 대신 스스로 정할 사실 정보를 준다. 사용자가 밝힌 「정리된 글」 선호와는 다른 기본값이다. 사용자 선호를 바로잡을 근거가 아니라, 바깥 기본값이 이렇다는 사실로만 적는다."
    touches: []
    decides: [OQ4, OQ5, OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2408.02442"
    supports: alternative
    claim: "Tam 등(2024), 「Let Me Speak Freely? A Study on the Impact of Format Restrictions on Performance of Large Language Models」, EMNLP 2024 Industry. JSON · XML 같은 형식 제약을 걸면 추론 성능이 떨어지고, 제약이 엄격할수록 더 떨어진다고 보고한다. 먼저 자연어로 답한 뒤 형식으로 옮기는 2단계 완화를 제안한다. 대상은 기계 형식(JSON 등)이다. 선택지 설명 같은 사람 글의 틀에 그대로 옮겨지는지는 이 연구가 보이지 않는다. 검색 요약으로만 확인했다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: uncertain
  - url: "https://blog.dottxt.ai/say-what-you-mean.html"
    supports: both
    claim: "dottxt(Will Kurt) 반박 글 「Say What You Mean」. 구조화 생성이 성능을 해치지 않는다고 주장한다. Tam 등의 차이 대부분은 답을 뽑는 파서 문제라고 본다. 구조화 출력 라이브러리를 파는 회사의 글이다(이해 상충 가능). 검색 요약으로만 확인했다."
    touches: []
    decides: [OQ5]
    source_kind: secondary
    checked_at: "2026-11-29"
    certainty: uncertain
  # ── (d) 용어 기준 ──
  - url: "https://developers.google.com/style/jargon"
    supports: both
    claim: "Google 개발자 문서 스타일 가이드 Jargon 절. jargon(특정 집단의 비유적 전문어, 'solution' · 'workload' 같은 막연한 낱말 포함)을 쓰기 전에 다음 가운데 고른다. 피해서 쓴다. 더 구체적인 낱말로 바꾼다(word list 의 \"Don't use\" 낱말은 지운다). 한 번만 쓰면 쉬운 말로 한 번 풀거나 믿을 만한 정의에 잇는다. 문서 내내 쓰면 처음 쓸 때 정의한다. 코드 관련 jargon 은 코드 서식으로 코드 항목을 직접 가리킬 때만 쓴다. 업계에서 널리 받아들여져 독자가 검색하는 낱말은 쓸 만하다고 덧붙인다. 페이지에 갱신 날짜는 보이지 않았다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://developers.google.com/style/ui-elements"
    supports: current
    claim: "Google 스타일 가이드 UI elements 절. UI 요소는 화면에 보이는 대로의 이름(대소문자 포함)으로 부르고 굵게 쓴다. 버튼은 tooltip 에 보이는 이름으로 쓴다. UI 요소 이름을 영어 동사 · 명사처럼 쓰지 않는다. 공식 기능 · 제품 이름은 굵게 쓰지 않는다. 「제품의 공식 이름을 그대로 쓴다」에 해당하는 기준이다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://learn.microsoft.com/en-us/style-guide/word-choice/use-technical-terms-carefully"
    supports: both
    claim: "Microsoft Writing Style Guide 「Use technical terms carefully」(ms.date 2024-08-26). \"Don't use a technical term when an everyday term will do.\" 정확한 전달에 꼭 필요하면 맥락 안에서 정의한다. 한 번 고른 낱말은 제품 · 문서 전체에 일관되게 쓴다(\"one term, one concept\"). 업계 · 전문가 독자에게는 \"use the words your audience uses\" 하되, 먼저 Microsoft 의 A-Z 낱말 목록과 사전 · 업계 자료로 확인한다. \"Don't create a new term if an existing one serves your purpose\". 새 낱말을 꼭 만들어야 하면 이미 다른 뜻으로 쓰이지 않는지 확인한다. 「일상어 먼저」 · 「독자의 업계 표준어」 · 「지어내지 않음」을 함께 기준으로 삼는다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://learn.microsoft.com/en-us/style-guide/word-choice/avoid-jargon"
    supports: both
    claim: "Microsoft Writing Style Guide 「Avoid jargon」. 더 익숙한 낱말이 있거나, 일부 독자만 아는 낱말이면 jargon 을 쓰지 않는다. jargon 판별 목록: \"If you think a term is jargon, it probably is.\" 약어는 jargon 일 수 있으니 풀어 쓴다. 리뷰어가 의문을 달면 jargon 일 수 있다. CNET · Recode 같은 기술 매체에 쓰이면 기술 독자에게는 대개 괜찮다. 바깥 매체의 쓰임을 「표준」의 시험으로 삼는다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://learn.microsoft.com/en-us/style-guide/word-choice/use-simple-words-concise-sentences"
    supports: current
    claim: "Microsoft Writing Style Guide 「Use simple words, concise sentences」: \"Use one term consistently to represent one concept.\" 뜻이 하나로 분명한 낱말을 고르라고 한다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://cdn.standards.iteh.ai/samples/78907/35c071a9d3bd4608a23200b512460fba/ISO-FDIS-24495-1.pdf"
    supports: both
    claim: "ISO 24495-1:2023 Plain language Part 1(FDIS 표본, 최종본과 문구가 다를 수 있다). 정의는 \"communication in which wording, structure and design are so clear that intended readers can easily find what they need, understand what they find, and use that information\" 이다. 원칙은 넷(relevant · findable · understandable · usable)이다. 5.2.1 은 머리말이 다음에 올 것을 예측하게 돕고 \"especially helpful in documents longer than a few paragraphs\" 라고 한다. 5.2.2 는 가장 중요한 말을 찾기 쉬운 곳, 흔히 처음에 둔다고 한다. 3.2 는 「독자」에 문서를 훑어 특정 정보만 찾는 사람을 넣는다. 서문은 plain language 가 readability 공식 같은 기계적 척도가 아니라 독자가 문서를 얼마나 잘 쓰는지에 초점을 둔다고 밝힌다. 용어 기준인 5.3.2 「Choose familiar words」는 목차에서 제목만 확인했고 본문은 읽지 못했다."
    touches: []
    decides: [OQ3, OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://digital.gov/guides/plain-language/writing/style"
    supports: both
    claim: "미국 plain language 지침은 plainlanguage.gov 에서 digital.gov/guides/plain-language 로 옮겨졌다(옛 주소가 301 로 넘어간다). Style 절의 약어 규칙: 처음 쓸 때 늘 정의한다. 한 문서에 셋 이하, 되도록 둘만 쓴다. 모두가 아는 약어는 설명 없이 쓴다. 가능하면 약어 대신 쉬운 별칭(예: 'the committee')을 쓴다. 옮긴 뒤의 이 하위 페이지들에서 jargon · 전문어 전반을 다루는 문장은 찾지 못했다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://www.nngroup.com/articles/plain-language-experts/"
    supports: current
    claim: "NN/g, Hoa Loranger, 2017-10-08. 과학 · 기술 · 의료 전문가 대상 사용성 연구에서 전문가도 짧고 훑기 쉬운 글을 원했고, 설명 없는 jargon 을 꺼렸다. 공유된 낱말이면 jargon 이 소통을 줄여 줄 수 있으니, 쓰기 전에 독자가 실제로 그 낱말을 아는지 확인하라고 한다."
    touches: []
    decides: [OQ3, OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://kubernetes.io/ko/docs/contribute/localization_ko/"
    supports: both
    claim: "쿠버네티스 한글화 안내(한국어 기술 문서의 공개 지침). 영문 용어를 옮길 때의 우선순위는 한글 단어(순우리말 > 한자어 · 외래어) > 한영 병기(예: 훅(hook)) > 영어 단어(예: Kubelet)다. 다만 자연스럽지 않은 용어를 억지로 고르지 않고, 판단은 한글화 용어집과 기존 번역을 따른다. 한영 병기는 페이지에서 처음 쓸 때 한 번 하고 그 뒤는 한글만 쓴다. 필드 이름 · 파일 이름 · 경로는 독자가 그대로 쓸 가능성이 높아 원문을 둔다. 기능 게이트 이름도 원문을 둔다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://ko.wikisource.org/wiki/%EA%B5%AD%EC%96%B4%EA%B8%B0%EB%B3%B8%EB%B2%95"
    supports: both
    claim: "국어기본법 제14조: 공공기관 등은 공문서를 일반 국민이 알기 쉬운 용어와 문장으로 쓰고 어문규범에 맞추어 한글로 쓴다. 대통령령이 정하는 경우에는 괄호 안에 한자나 외국 글자를 쓸 수 있다. 시행령 제11조는 그 경우를 둘로 든다. 뜻을 정확하게 전달하는 데 필요한 때, 그리고 어렵거나 낯선 전문어 · 신조어를 쓰는 때다. 위키문헌(2차)과 검색 요약으로 읽었다. 국가법령정보센터의 현행 조문은 접속 오류로 확인하지 못했다. 공문서 대상 규범이라 플러그인 글에 바로 적용되는 것은 아니다."
    touches: []
    decides: [OQ3]
    source_kind: secondary
    checked_at: "2026-11-29"
    certainty: uncertain
  # ── (e) 구조화된 글 대 산문 ──
  - url: "https://www.nngroup.com/articles/concise-scannable-and-objective-how-to-write-for-the-web/"
    supports: current
    claim: "NN/g, Morkes & Nielsen(1997 연구). 같은 내용을 통제판(홍보 문체)과 견준 사용성 점수다. 간결판 +58%, 훑기 쉬운 배치(글머리 목록 · 키워드 굵게 · 짧은 단락 · 머리말 더함) +47%, 객관판 +27%, 셋을 합친 판 +124%. 웹 페이지 대상의 오래된 연구다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://www.nngroup.com/articles/presenting-bulleted-lists/"
    supports: both
    claim: "NN/g, Hoa Loranger, 2017-04-09, 「7 Tips for Presenting Bulleted Lists」. 글머리 목록은 훑기를 돕지만 \"too much of a good thing can be harmful\" 이다. 세로 목록은 주의를 끌 항목이 셋 이상일 때 쓰고, 짧은 것은 문장 안에 넣는다. 중첩 목록은 따라가기 어려우니 피한다. 항목은 같은 꼴(병렬)과 비슷한 길이로 쓴다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://learn.microsoft.com/en-us/style-guide/scannable-content/lists"
    supports: current
    claim: "Microsoft Writing Style Guide Lists(ms.date 2023-06-14). 목록은 복잡한 글을 훑기 쉽게 만든다. 항목은 둘 이상 되도록 일곱 이하로, 짧게, 같은 구조로 쓴다. 순서 없는 것은 글머리, 순서 · 우선순위가 있는 것은 번호다. 목록의 목적은 머리말 · 완결된 문장 · 콜론으로 끝나는 구절로 밝힌다. 대화상자의 라디오 · 체크박스 목록도 목록으로 다룬다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://learn.microsoft.com/en-us/style-guide/scannable-content/"
    supports: current
    claim: "Microsoft Writing Style Guide Scannable content(ms.date 2023-06-20). 머리말 · 목록 · 표로 글을 나누어 훑기를 돕는다. 가장 중요한 것을 앞에 둔다. 문단은 3-7줄이 알맞다. 원문 팁: \"When comparing things, use parallel sentence structures to describe each thing.\" 즉 선택지끼리 견줄 때 같은 문장 구조로 쓰라는 뜻이다."
    touches: []
    decides: [OQ4, OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://developers.google.com/style/lists"
    supports: current
    claim: "Google 스타일 가이드 Lists. 대부분 목록 앞에 소개 문장을 둔다. 목록 항목이 완성하는 부분 문장이 아니라 완결된 문장으로 소개한다. 항목이 하나면 목록을 쓰지 않는다. 항목은 같은 구문 구조로 쓴다. 목록 남용 · 길이에 대한 규칙은 이 페이지에 없다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://developers.cloudflare.com/style-guide/style-and-grammar/formatting/structure/lists/"
    supports: alternative
    claim: "Cloudflare 스타일 가이드 Lists. 글머리 목록을 쓰지 말 경우로 둘을 든다. 절차를 적을 때(번호 목록을 쓴다)와 추론 · 이유를 설명할 때다. 이유 설명은 산문이 맡을 일이라는 취지다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://digital.gov/guides/plain-language/design"
    supports: current
    claim: "digital.gov plain language Design 절. 머리말 수준을 일관되게 써서 계층을 만든다. \"Use lists for easy scanning.\" 복잡한 관계는 알맞은 곳에서 표로 분명히 한다. 강조는 중요한 정보에만 쓴다(\"otherwise you'll dilute its impact\"). 목록 · 머리말 남용에 대한 경고는 이 개요 페이지에 없다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "shared/style/plain-language.md"
    anchor: "추천이 있으면 그 선택지를 첫 자리에 두고 라벨 끝에 「(권장)」을 단다 — 여럿이면 모두."
    line: 6
    claim: "지금 공통 지침은 추천 선택지를 첫 자리에 두고 「(권장)」을 단다. 추천이 여럿이면 모두 단다. 추천이 없으면 아무 표시도 쓰지 않는다. 모든 선택지의 설명을 「얻음: … · 내줌: …」 한 줄(길어도 세 줄)로 쓰게 하고, 내줌은 그 선택이 틀렸다고 드러날 때 원인이 될 것 하나다. 추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다. 바깥 사례와 견주면 다음과 같다. Codex 는 첫 자리와 \"(Recommended)\" 꼬리가 같고, 설명은 「영향/대가 한 문장」이다. Microsoft Win32 는 「(recommended)」는 같지만 모든 선택지에 설명을 채우는 것을 요구하지 않는다. 이 견줌은 위 evidence 와 맞대어 본 것이다."
    touches: []
    decides: [OQ4, OQ5]
  - id: RC2
    path: "shared/style/plain-language.md"
    anchor: "지어낸 말은 쓰지 않거나 처음 쓸 때 풀어 쓴다."
    line: 4
    claim: "지금 지침의 용어 기준은 두 갈래다. 지어낸 말은 쓰지 않거나 처음 쓸 때 풀어 쓴다. 번호 · 해시 · 필드 이름 · 내부 용어는 가리키는 내용을 문장으로 먼저 쓰고 괄호 안에만 둔다. 무엇이 「표준 용어」인지(일상어 · 업계어 · 제품 공식 이름 가운데 무엇을 기준으로 할지)는 정하지 않는다. 10행은 「자연스러운 대응어가 없는 기술어는 영어 그대로 둔다」고 따로 적는다."
    touches: []
    decides: [OQ3]
  - id: RC3
    path: "shared/style/plain-language.md"
    anchor: "제목과 목록으로 나누되 표의 칸은 짧게 쓴다. 굵은 글씨는 꼭 필요한 곳에만 쓴다."
    line: 7
    claim: "지금 지침은 사람에게 보이는 글(답변 · 보고 · 질문 · 선택지 · 경고 · PR 본문 · 커밋)에 제목 · 목록으로 나누기를 이미 적용한다. 적용 범위(3행)는 지시문 · subagent 프롬프트 · state 파일을 뺀다. seed 같은 docs 산출물을 따로 언급하지는 않는다."
    touches: []
    decides: [OQ6]
  - id: RC4
    path: "shared/tests/ask_recommendation.py"
    anchor: "GAIN, GIVE = \"얻음:\", \"내줌:\""
    line: 31
    claim: "질문 자리 전수 판정 스크립트가 추천 지시 문구(DIRECTIVE)를 검사한다. 「설명 수」 칸이 채워진 행은 범위에서 description 값 N 개마다, 또는 표 · 문장 꼴이면 범위 전체에서 「얻음:」 · 「내줌:」 수가 N 이어야 하고, 어긋나면 ⑤ 다(docstring 15-18행). 지금 「얻음 · 내줌」 양식과 「(권장)」 꼬리를 기계로 고정하는 자리다."
    touches: []
    decides: [OQ2, OQ5]
  - id: RC5
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| claude-code | 2.1.332 | 2026-11-26 | 기록 | 잰 판을 기록만 한다 |"
    line: 19
    claim: "레포가 잰 Claude Code 판은 2.1.332(2026-11-26 잼)다. plugin-audit · project-init · quality-gates 의 dependencies.md 에도 같은 행이 있다. npm 의 최신 판도 2.1.332 라서, AskUserQuestion 공식 문서 주장의 판 차이는 없다."
    touches: []
    decides: []
unanswered: "확인하지 못한 것은 다음과 같다. Material Design 3 dialogs 지침 본문(JS 렌더링이라 못 읽음). ISO 24495-1 5.3.2 「Choose familiar words」 본문(유료, FDIS 표본은 5.2.2 까지). Claude Code AskUserQuestion 도구 설명의 공식 원문(공식 문서에 없음, 커뮤니티 사본만 봄. tangled.org 사본은 다른 호스트로 넘기는 redirect 라 따르지 않음). Microsoft 한국어 현지화 스타일 가이드 PDF 본문(글을 뽑지 못함). 국립국어원 「공공언어 진단 기준」 원문과 국가법령정보센터 현행 조문(접속 오류). Option Grid 효과 연구. 「장단점 칸을 의무로 두면 형식 채우기가 된다」를 직접 시험한 실증 연구는 찾지 못했다. 가장 가까운 1차 문장은 Microsoft Win32 의 「Don't merely restate the label for consistency」다."
```
~~~~~~

### 조사 9 — blind-spot-prober · R1 · 묶음 3

~~~~~~
blind-spot-prober 결과입니다. 이 컨텍스트 쌓기의 전제 목록에 P 번호가 없어서 모든 `touches` 는 빈 배열입니다. 웹 근거는 모두 2026-11-29 에 확인했습니다.

**레포에서 새로 확인한 것 가운데 가장 무거운 둘**
- 사용자가 든 예(steelman 질문)의 얻음 · 내줌은 모델이 그때그때 쓴 글이 아닙니다. `plugins/spec-distill/skills/context-build/references/steelman.md` 92행에 박힌 고정 문장입니다. 이 문장들은 「시스템이 실제로 하는 일」을 적은 꼴이라, 사용자가 고른 「사실 설명은 남긴다」 기준에 걸리면 바뀐 뒤에도 그대로 살아남을 수 있습니다.
- 2026-11-15 설계문서 136행은 「추천의 이유는 그 선택지의 얻음에 담긴다」고 적었습니다. 즉 얻음은 비어 있는 칸이 아니었습니다. 질문 창만 보고 고르게 하는 규칙이 추천 근거를 싣던 자리였습니다. 얻음을 지우고 셋째 항목(고를 근거)을 새로 더하면 같은 칸이 다른 이름으로 돌아올 수 있습니다.

```yaml
hidden_assumptions:
  - assumption: "자명한 장단점 줄은 「얻음 · 내줌」 꼴을 강제한 탓이다 — 꼴과 검사를 지우면 사라진다"
    why_risky: "사용자가 든 예(steelman 질문)의 선택지 설명은 steelman.md 에 박힌 고정 문장이다. 내용과 상관없이 매번 같은 글이 나와서 자명했다. 게다가 「유지 · 전환」처럼 둘이 맞서는 선택지는 한쪽의 얻음이 곧 다른 쪽의 내줌이라 구조상 자명해진다. 꼴만 지우고 이 고정 문장들을 「동작 사실 설명」으로 분류해 남기면 원인이 그대로 남는다."
    evidence:
      - url: "https://arxiv.org/abs/2408.02442"
        supports: both
        claim: "형식 제약은 추론 품질을 떨어뜨리고, 제약이 엄격할수록 더 떨어진다. 다만 분류 과제에서는 형식이 정확도를 높인다. 설명 칸을 자유롭게 푸는 방향은 맞다. 그러나 라벨 · 꼬리처럼 기계가 읽는 분류형 자리는 고정이 이로운 쪽이다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: "2026-11-29"
        certainty: confirmed
  - assumption: "얻음 칸은 형식 채우기일 뿐이고, 셋째 항목 「고를 근거」는 그와 별개의 새 요구다"
    why_risky: "2026-11-15 설계는 추천의 이유를 얻음에 담게 했다. 질문 창 위의 글은 안 보일 수 있다는 이유였다. 얻음을 지우면 추천 근거가 갈 자리가 사라지고, 셋째 항목이 같은 칸을 다른 이름으로 되살린다. 그러면 「틀에 맞추느라 말이 틀어진다」는 문제가 다시 생긴다. 또 근거를 쓰는 쪽이 추천한 쪽과 같은 모델이라, 근거가 균형 잡힌 정보가 아니라 설득 쪽으로 기운다."
    evidence:
      - url: "https://arxiv.org/abs/2006.14779"
        supports: current
        claim: "AI 설명은 함께 내린 판단의 정확도를 높이지 못했다. 대신 맞든 틀리든 사람이 AI 추천을 받아들일 확률을 높였다(CHI 2021). 추천하는 쪽이 쓴 「고를 근거」는 과신을 키울 수 있다. 추천 쪽 단점 한 줄이 그 균형추라는 점을 시사한다."
        touches: []
        decides: [OQ4]
        source_kind: primary
        checked_at: "2026-11-29"
        certainty: confirmed
  - assumption: "공통 지침을 한 곳에 모듈로 두면 skill 이 무거워지는 문제가 풀린다"
    why_risky: "`!` 사전 단계로 싣는 방식은 skill 을 부를 때마다 같은 글을 컨텍스트에 넣는다. 원본 중복(SKILL.md 11개)은 사라지지만 컨텍스트 비용은 그대로다. 비용이 실제로 줄어드는 길은 따로 둔 skill 을 한 번만 싣는 것뿐인데, 그 길은 압축 뒤 가장 먼저 떨어져 나가고 자동으로 불리지 않을 수 있다. 사용자가 말한 「비대화」가 원본 크기인지 컨텍스트 비용인지 가르지 않으면 고른 방식이 목적을 못 맞춘다."
    evidence:
      - url: "https://code.claude.com/docs/en/skills.md"
        supports: current
        claim: "압축 뒤에는 skill 마다 가장 최근 호출 한 번만 다시 붙고, 각각 앞 5,000토큰이 남는다. 다시 붙는 skill 은 합쳐서 25,000토큰 예산을 나누며, 가장 최근 것부터 채운다. 그래서 한 세션에서 skill 을 많이 불렀다면 오래된 skill 은 통째로 빠질 수 있다. 따로 둔 공통 지침 skill 이 앞에서 한 번만 불리면 지휘자처럼 skill 을 많이 부르는 긴 세션에서 가장 먼저 사라진다."
        touches: []
        decides: [OQ1]
        source_kind: primary
        checked_at: "2026-11-29"
        certainty: confirmed
      - url: "https://scottspence.com/posts/claude-code-skills-dont-auto-activate"
        supports: current
        claim: "Claude Code skill 은 설명과 맞아도 자동으로 불리지 않는 일이 잦다는 공동체 보고가 있다(방법론은 확인 불가). 모델이 부르기를 기대하는 공통 지침 skill 은 빠질 수 있다."
        touches: []
        decides: [OQ1]
        source_kind: secondary
        checked_at: "2026-11-29"
        certainty: uncertain
  - assumption: "`!` 사전 단계에 공통 지침 출력을 얹는 것은 위험 없는 덧붙임이다"
    why_risky: "사전 단계 명령이 0이 아닌 값으로 끝나면 그 줄만이 아니라 skill 전체가 실리지 않는다는 보고가 있다. 공통 지침을 내는 쪽이 실패하면 devbrew skill 10개가 함께 죽는다. 헤드리스에서는 성공으로 보고된다. 내부 skill 인 reviewing-brief 에는 `!` 줄이 아예 없다. 하위 agent 는 `skills:` 로 미리 싣지 않으면 공통 지침을 받지 못한다."
    evidence:
      - url: "https://claudeissues.com/issue/84230-bug-skill-dynamic-context-injection-cmd-failure-semantics-undocumented-non-zero"
        supports: current
        claim: "v2.1.209–2.1.222 에서 `!` 명령이 0이 아닌 값으로 끝나면 skill 전체가 실리지 않았다. 실패했을 때의 동작은 공식 문서에 없다(미러 사이트, 열린 이슈). 관련 이슈로, 헤드리스 `-p` 에서는 사전 단계 실패가 subtype success · num_turns 0 으로 조용히 끝난다."
        touches: []
        decides: [OQ1]
        source_kind: secondary
        checked_at: "2026-11-29"
        certainty: uncertain
  - assumption: "「표준 용어」는 하나로 정해지는 기준이고, 바꾸면 끝난다"
    why_risky: "Claude Code 공식 한국어 용어집은 훅 · 스킬 · 서브에이전트 · 컴팩션처럼 한글로 옮긴 표제어를 쓴다. 반면 레포 CLAUDE.md 는 skill · hook · subagent 를 영어로 두라고 한다. 공식 이름도 시간이 지나면 바뀐다(Headless mode → Non-interactive mode, Slash commands → Commands). 또 소비자 레포의 기록 줄(spec 승인 · 계획 검토 · 걸음 건너뜀)을 정규식이 글자 그대로 읽는다. 용어를 바꾸는 범위에 이 줄들이 들어가면 이미 쌓인 기록을 읽지 못한다."
    evidence:
      - url: "https://code.claude.com/docs/ko/glossary.md"
        supports: both
        claim: "공식 한국어 용어집이 있고 표제어는 한글로 옮겼다(훅 · 스킬 · 서브에이전트 · 컴팩션 · 출력 스타일 · 플러그인). 같은 문서 안에서도 컴팩션과 압축이 섞여 쓰인다. 「더 이상 사용되지 않는 용어」 표는 공식 이름이 바뀐다는 것을 보인다. 기준 후보로는 쓸 수 있지만 고정된 기준은 아니다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: "2026-11-29"
        certainty: confirmed
  - assumption: "넷째 항목(정리된 글)과 둘째 항목의 일부(지어낸 말 금지)는 지금 지침에 없는 새 요구다"
    why_risky: "지금 블록에 이미 「제목과 목록으로 나누되 표의 칸은 짧게 쓴다」와 「지어낸 말은 쓰지 않거나 처음 쓸 때 풀어 쓴다」가 있다. 문제는 규칙이 없는 것이 아니라 지켜지지 않는 것이다. 이를 「선호」로 다시 쓰면 지금보다 약해질 수 있다. 쓰이는 모델(Fable 계열)은 원래 서식을 덜 쓰는 쪽으로 기운다. 반대로 목록을 너무 밀면 이유와 결과의 연결이 끊긴다. 셋째 항목(고를 근거)이 바로 그 연결에 기댄다."
    evidence:
      - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1"
        supports: both
        claim: "Fable 5.1 은 굵은 글씨를 덜 쓰고 제목 · 목록에도 덜 손을 뻗는다. 서식 반대 문구는 지우거나 「내용이 여러 갈래여서 목록이 명확성을 도울 때」처럼 조건을 적은 규칙으로 바꾸라고 권한다. 대화형 · 개인적 교환에서는 평문을 유지하라고 한다."
        touches: []
        decides: [OQ6]
        source_kind: primary
        checked_at: "2026-11-29"
        certainty: confirmed
      - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices"
        supports: current
        claim: "Anthropic 공식 지침은 정보를 고립된 점으로 쪼개지 말고 너무 짧은 bullet 을 연달아 내지 말라고 한다. 프롬프트의 서식이 출력 서식을 끈다(match your prompt style). 정리된 글 선호가 짧은 bullet 나열로 미끄러지면 근거의 인과 연결이 사라질 위험이 있다."
        touches: []
        decides: [OQ6, OQ4]
        source_kind: primary
        checked_at: "2026-11-29"
        certainty: confirmed
  - assumption: "검사 스크립트를 지우면 얻음 · 내줌 개수 검사만 사라진다"
    why_risky: "같은 스크립트(shared/tests/ask_recommendation.py)가 「(권장)」 꼬리와 「꼬리를 뗀 이름으로 읽는다」 문장도 잰다. 지휘자의 사람 확인 게이트는 기록된 라벨에서 꼬리를 떼고 PASS_LABELS 와 글자 그대로 견준다. 스크립트를 통째로 지우면 사용자가 남기기로 한 「라벨」 고정을 지키던 장치까지 함께 사라진다."
    evidence:
      - url: "https://dev.to/_94be737e156beb4d74df2/claude-code-tools-deep-dive-1-askuserquestion-4ck1"
        supports: both
        claim: "AskUserQuestion 도구 프롬프트(역공학, 비공식)는 추천 선택지를 첫 자리에 두고 라벨 끝에 「(Recommended)」를 달게 한다. description 은 「선택지의 뜻 · 장단점」이다. 선택지는 2–4개, 라벨은 1–5단어이고 선택 칸 preview 가 있다. 도구 기본 습관이 영어 꼬리라서, 공통 규칙을 걷으면 「(Recommended)」가 늘어난다. 지금 리더는 두 꼬리를 다 받는다."
        touches: []
        decides: [OQ5, OQ4]
        source_kind: secondary
        checked_at: "2026-11-29"
        certainty: uncertain
failure_modes:
  - mode: "계기가 된 예가 살아남는다 — 바뀐 판에서도 steelman 질문의 선택지 설명이 똑같이 자명하다"
    trigger: "OQ2 에서 steelman.md 92행 같은 고정 설명을 「시스템이 실제로 하는 일을 적은 사실 설명」으로 분류해 남길 때. docreview_ask.py 의 FIXED_DESC 도 같은 처지다."
    evidence:
      - url: "https://arxiv.org/abs/2408.02442"
        supports: both
        claim: "자유로운 설명이 낫다는 근거는 모델이 쓰는 글에만 닿는다. 사람이 박아 둔 고정 문장은 꼴을 지워도 바뀌지 않는다."
        touches: []
        decides: [OQ2]
  - mode: "추천을 따르면 무엇을 내주는지 모른 채 고르는 일이 다시 생긴다(2026-11-15 설계의 원래 사고)"
    trigger: "「추천 쪽에 단점이 있으면 적는다」를 모델이 「단점 없음」으로 자주 판정할 때. 얻음 · 내줌 비율을 재던 measure_questions.py 를 함께 지우면 되돌아왔는지 잴 길도 사라진다."
    evidence:
      - url: "https://arxiv.org/abs/2006.14779"
        supports: current
        claim: "설명은 추천이 맞든 틀리든 수용률을 높인다. 단점 표기가 빠진 추천은 그대로 따라가기 쉽다."
        touches: []
        decides: [OQ2, OQ4]
  - mode: "긴 지휘자 세션에서 압축 뒤 공통 지침이 사라진다"
    trigger: "OQ1 에서 따로 둔 skill 을 고르고, 세션이 그 뒤로 skill 을 여럿 불러 25,000토큰 예산을 넘길 때. 공통 지침 출력이 skill 본문 앞 5,000토큰 밖에 놓여도 같은 일이 생긴다."
    evidence:
      - url: "https://code.claude.com/docs/en/skills.md"
        supports: current
        claim: "다시 붙는 skill 은 가장 최근 것부터 채워지고, 오래된 것은 통째로 빠질 수 있다."
        touches: []
        decides: [OQ1]
  - mode: "공통 지침을 내는 쪽 하나가 실패해 devbrew skill 전체가 안 실린다(헤드리스에서는 성공으로 보고)"
    trigger: "`!` 사전 단계가 공통 지침 파일을 못 찾거나(설치본 경로) python 오류로 0이 아닌 값을 낼 때. entry_preflight.py 에 합쳐 실패 지점이 하나로 묶일 때."
    evidence:
      - url: "https://claudeissues.com/issue/84230-bug-skill-dynamic-context-injection-cmd-failure-semantics-undocumented-non-zero"
        supports: current
        claim: "0이 아닌 값으로 끝나면 skill 전체가 실리지 않는다고 보고됐다(미확정 · 열린 이슈)."
        touches: []
        decides: [OQ1]
  - mode: "소비자 레포에서 사람 확인 게이트가 「근거 없음」 · 「어긋남」으로 잘못 판정한다"
    trigger: "표준 용어로 바꾸는 범위(레포 전체 + 소비자)가 기록 종류(spec 승인 · 계획 검토 · 걸음 건너뜀)나 통과 라벨(승인 — 계획 담당자에게 등)에 닿을 때. 또는 꼬리 검사가 지워진 뒤 라벨 꼴이 흔들릴 때. 옛 글자로 쓰인 기록은 소비자 docs 에 남아 있다."
    evidence:
      - url: "https://code.claude.com/docs/ko/glossary.md"
        supports: both
        claim: "공식 이름도 바뀐다. 따라서 용어 교체는 한 번으로 끝나지 않고, 그때마다 기계가 읽는 글자를 함께 옮겨야 한다."
        touches: []
        decides: [OQ3, OQ2]
  - mode: "「고를 근거」를 질문 창에 실으면서 창이 다시 길어지고 좁은 창에서 잘린다"
    trigger: "OQ4 에서 근거를 설명 칸이나 질문 글에 싣기로 할 때. 사용자는 이미 「질문 창엔 이름 + 질문 한 문장, 근거는 앞 글로」라고 정정한 적이 있다. 2026-11-15 설계의 80×24 화면 확인 항목과도 부딪친다. 이 질문의 후보 둘(질문 글 · 설명 칸)은 도구의 선택 칸 preview 를 견주지 않았다."
    evidence:
      - url: "https://dev.to/_94be737e156beb4d74df2/claude-code-tools-deep-dive-1-askuserquestion-4ck1"
        supports: both
        claim: "선택지는 2–4개이고 라벨은 짧다. preview 는 선택지에 초점이 갈 때만 그려지는 선택 칸이다(역공학, 미확정)."
        touches: []
        decides: [OQ4]
confidence: 0.75
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/context-build/references/steelman.md"
    anchor: "「유지」: 얻음: 의심한 방향을 그대로 두고 컨텍스트 쌓기를 잇는다 · 내줌: 대안이 더 맞았다면 대안을 기각한 채 원안이 굳는다"
    line: 92
    claim: "사용자가 자명하다고 든 steelman 질문의 네 선택지(유지 · 보완 · 전환 · 보류) 설명은 내용과 상관없는 고정 문장이다. 동작을 적은 꼴이라 「사실 설명은 남긴다」 분류에 들어갈 수 있다."
    touches: []
    decides: [OQ2]
  - id: RC2
    path: "plugins/spec-distill/scripts/human_lines.py"
    anchor: "KIND_SPEC, KIND_PLAN, KIND_FLOW, KIND_SKIP = \"spec 승인\", \"계획 검토\", \"흐름 승인\", \"걸음 건너뜀\" / PASS_LABELS / _LINE_RE"
    line: 23
    claim: "기록 종류와 통과 라벨을 정규식과 글자 일치로 읽는다. 표준 용어로 바꾸는 일이 이 글자들에 닿으면 소비자 레포의 기존 기록을 읽지 못한다."
    touches: []
    decides: [OQ3, OQ2]
  - id: RC3
    path: "plugins/spec-distill/scripts/human_lines.py"
    anchor: "RECOMMENDED_TAILS = (\"(권장)\", \"(Recommended)\") / def clean_label"
    line: 29
    claim: "「(권장)」 꼬리는 기계가 읽는 계약이다. conductor_ledger.py 1273행이 clean_label(pick.label) != _pass_label(t) 로 사람 게이트를 판정한다. ask_recommendation.py 를 통째로 지우면 이 계약을 지키던 꼬리 검사도 함께 사라진다."
    touches: []
    decides: [OQ2, OQ5]
  - id: RC4
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "추천의 이유는 그 선택지의 얻음에 담긴다."
    line: 136
    claim: "얻음 칸은 질문 창만 보고 고르게 하는 규칙에서 추천 근거를 싣는 자리로 설계됐다. 지우면 셋째 항목(고를 근거)이 그 자리를 다시 채워야 한다."
    touches: []
    decides: [OQ4]
  - id: RC5
    path: "shared/style/plain-language.md"
    anchor: "제목과 목록으로 나누되 표의 칸은 짧게 쓴다. / 지어낸 말은 쓰지 않거나 처음 쓸 때 풀어 쓴다."
    line: 7
    claim: "넷째 항목(정리된 글)과 둘째 항목의 일부(지어낸 말)는 이미 지금 블록에 있다(4 · 7행). 새 항목이 아니라 지켜지지 않는 기존 규칙을 다시 쓰는 일이다."
    touches: []
    decides: [OQ6, OQ3]
  - id: RC6
    path: "tools/plain-language/README.md"
    anchor: "measure_questions.py … 추천이 있는 질문 가운데 모든 설명에 얻음 · 내줌이 있는 비율"
    line: 7
    claim: "2026-11-15 변경의 효과를 재는 도구가 있고, 재측정 기준도 적혀 있다(8행). 사용자의 관찰은 표본 하나다. 꼴을 지우면 「추천 쪽 단점이 실리는가」를 잴 유일한 계측도 함께 바뀌거나 사라진다. 이 도구도 지울 장치 목록(OQ2)에 들어간다."
    touches: []
    decides: [OQ2]
  - id: RC7
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "user-invocable: false"
    line: 12
    claim: "블록 사본을 가진 SKILL.md 11개 가운데 이 내부 skill 에는 entry_preflight `!` 줄이 없다(검색 결과에 `!` 줄 없음). `!` 사전 단계로 싣는 방식은 이 skill 을 따로 다뤄야 한다."
    touches: []
    decides: [OQ1]
```

**참고한 경로**
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/skills/context-build/references/steelman.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/scripts/human_lines.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/scripts/conductor_ledger.py (1273행)
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/style/plain-language.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/tools/plain-language/README.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/skills/reviewing-brief/SKILL.md

**확인하지 못한 것**
- `!` 사전 단계의 출력이 압축 뒤 다시 붙는 skill 본문(앞 5,000토큰)에 포함되는지는 공식 문서에 명시가 없습니다.
- AskUserQuestion 도구 프롬프트의 원문(description · preview)은 역공학 자료로만 확인했습니다.

Sources:
- [Let Me Speak Freely? (arXiv 2408.02442)](https://arxiv.org/abs/2408.02442)
- [Does the Whole Exceed its Parts? (arXiv 2006.14779)](https://arxiv.org/abs/2006.14779)
- [Claude Code skills 문서](https://code.claude.com/docs/en/skills.md)
- [Claude Code skills don't auto activate](https://scottspence.com/posts/claude-code-skills-dont-auto-activate)
- [`!` injection 실패 동작 이슈(미러)](https://claudeissues.com/issue/84230-bug-skill-dynamic-context-injection-cmd-failure-semantics-undocumented-non-zero)
- [Claude Code 한국어 용어집](https://code.claude.com/docs/ko/glossary.md)
- [Prompting Claude Fable 5.1](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-1)
- [Prompting best practices](https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices)
- [AskUserQuestion deep dive (dev.to)](https://dev.to/_94be737e156beb4d74df2/claude-code-tools-deep-dive-1-askuserquestion-4ck1)
~~~~~~

### 조사 10 — steelman-builder · R1 · 묶음 4

~~~~~~
```yaml
case_for_alternative:
  statement: "모양 의무(「얻음: … · 내줌: …」)와 그 검사는 지우되, 균형은 원칙으로 남긴다. 추천이 있는 질문에서는 추천 쪽과 가장 강한 다른 선택지 둘 다에 그 자리에서 실제로 걸린 대가를 적게 하고, 「쓸모 있을 때만」을 균형의 유일한 규칙으로 두지 않는다."
  strongest: "사용자 goal 은 '고를 수 있는 근거'다. 이 레포가 2026-11-15 에 얻음 · 내줌 꼴을 넣은 본래 이유는 둘이다. ① 추천을 따르면 무엇을 내주는지 모른 채 골랐다(RC6). ② 추천 쪽에만 설득 문장이 붙는 것을 막는다(D21 · Bansal, RC10). Bansal 2021 은 AI 의 설명이 정답 여부와 무관하게 수용률을 올린다고 보였다. 방향이 설명 칸에 모델이 전하려는 '뜻과 방향'(P5)을 더하면 추천 쪽 설득력은 오히려 커진다. 그런데 남는 것은 「단점이 있으면」 조건이 달린 한 줄뿐이다. IPDAS 가 필수 기준으로 둔 것은 '균형 있고 non-directive 한 제시'이지 특정 꼴이 아니다. 그러니 꼴은 버리고 대칭(추천 쪽과 맞수의 실제 대가)은 지키는 것이 근거의 질을 지킨다. 추천 쪽 단점 한 줄이 지침만으로 적힌다는 P4 는 측정된 적이 없다(RC7 · RC8)."
case_for_current:
  strongest: "같은 기준(고를 근거)에서 자명함의 원인은 레포에서 확인된다. ① steelman 질문의 네 설명은 skill 글에 박힌 고정 문구다. 어느 방향을 의심했든 같은 글이 나가고, 내줌이 '맞았다면/틀렸다면 그쪽이 버려진다'는 동어반복이다(RC1). ② 편집 처분의 「내줌: 틀린 편집도 남는다」도 스크립트 상수다(RC2). ③ 내줌의 정의('틀렸다고 드러날 때 원인이 될 것')는 측정 없이 넣은 〔내 판단〕이었다. 그 설계가 Anti-goal 로 경고한 '형식만 채운다'가 그대로 일어났다(RC7). 레포 검사(ask_recommendation.py ⑤)는 skill 파일의 고정 설명에서 「얻음:」 「내줌:」 글자가 있는지만 센다. 모델이 그 자리에서 짜는 질문은 처음부터 보지 않았다(RC5). 그래서 이 검사가 지키는 것은 정확히 자명함을 낳는 고정 문구이고, 지워도 모델이 짜는 질문의 강제력은 줄지 않는다. 외부 근거도 같은 쪽이다. 꼴 제약은 LLM 추론을 깎는다(Tam 2024). Anthropic 은 경직된 규칙보다 이유를 주라고 하고, 예시 하나에 패턴이 굳는 것을 경고한다. 공통 규칙에는 얻음 · 내줌 예시가 하나뿐이다(RC3). Win32 지침은 '일관성을 위해 라벨을 되풀이하지 말고 필요할 때만 설명하라'고 한다. 도구 자신의 예시 설명도 뜻만 적는다. 원래 사용자 문제(추천의 대가를 모름)는 남기는 한 줄이 그대로 받는다."
premise_refutation:
  hits: []
premise_list_challenge: "반증은 없다. 다만 목록에 결함 다섯이 있다. (1) P1 을 셋으로 갈라야 한다. 고정 문구의 동어반복은 레포로 확인된다(RC1 · RC2). 모델이 짜는 질문에서의 꼴 의무와 내줌 정의의 효과는 잰 적이 없다(RC7 · RC8). 또 꼴 자체가 원인은 아니다. 같은 꼴이어도 시스템의 실제 효과를 적은 문서 리뷰 엔진의 고정 설명은 자명하지 않다(RC4). 뿌리는 꼴보다 '내용의 출처'(고정 문구 · 정의가 만든 일반론)다. (2) 빠진 전제가 있다. steelman 질문의 유지 · 보완 · 전환 · 보류는 절차 판정이고, 실질은 질문 위의 두 케이스에 있다. 그 위 글은 사라질 수 있다(2026-11-15 설계 Context 의 cc-issue-75182). 그래서 고정 문구를 지워도 설명이 이번 라운드의 대안 · 전제를 담지 않으면 모델이 써도 다시 일반론이 나온다. 이것이 OQ4(고를 근거를 어디에 싣나)의 핵심이다. (3) 균형 전제가 빠졌다. 2026-11-15 의 '모든 선택지 같은 꼴'은 추천 쪽 설득을 막는 장치였다(D21 · Bansal, RC10). 방향이 이 목적을 버리는지, 꼴 없이 지키는지를 전제로 적어야 한다. IPDAS 는 환자 건강 결정(되돌리기 어렵고 이해관계가 큰)의 표준이다. 꼴이 아니라 균형을 요구하므로 '쓸모 있을 때만'과의 충돌은 꼴이 아니라 대칭의 문제다. (4) P4 가 가장 약하다. 측정이 없다. seed 자신도 '모델이 단점이 없다고 여기면 빠질 수 있다'고 적었다. 다만 모델이 짜는 질문에서는 이미 지침만으로 도는 상태라(RC5) 검사를 지워도 그 자리의 사정은 바뀌지 않는다. (5) P2 의 반례가 있다. 꼴 이전에 모델이 줄인 리뷰 질문 119개 중 리뷰어의 길이 사라진 것이 12개였다(RC9). 다만 그때 고친 수단은 꼴이 아니라 엔진이 사실 재료를 대는 것이었다. 그러니 P2 는 '시스템 사실이 공급될 때'라는 조건이 붙어야 성립한다. 2026-11-15 의 D1.1 · D2.6 · D2.10 을 뒤집는 것은 맞다. 그러나 그 셋은 확정 범위(추천 있는 질문)를 skill 글 길이 · 일관성 때문에 넓힌 결정이었고(RC6), 핵심 문제(추천의 대가)는 남는 한 줄이 받는다. 지금 상태(꼴 + 검사 유지)는 사용자가 「얻음·내줌 기본 + 부드럽게」를 고르지 않아 닫힌 길이다. 근거로 봐도 최선이 아니다 — 그 검사가 지키는 것이 문제의 고정 문구다. 같은 입력을 받은 적은 없다."
recommendation: refined
refined_takes: "방향의 뼈대를 그대로 취한다. 공통 규칙에서 모든 선택지를 얻음 · 내줌 꼴로 쓰라는 의무와 내줌 정의, 얻음 · 내줌 예시 줄을 지운다. ask_recommendation.py 의 ⑤ 판정(descriptions)과 ask-sites.tsv 의 설명 수 칸도 지운다. 동어반복 고정 문구를 지운다: steelman.md 의 네 고정 설명, seed_edit_screen.py 의 KEEP_TAIL · REVERT_DESC 처럼 상황과 무관한 내줌. 설명 칸 규칙은 도구 정의(뜻 + 고르면 무슨 일이 일어나는지)로 돌린다. 추천한 선택지의 단점 한 줄은 남긴다. 사용자가 고른 대로 시스템의 실제 효과를 적은 고정 설명과 다음 단계가 읽는 라벨은 남긴다(RC4). steelman 질문의 설명은 고정 문구 대신 이번 라운드의 대안 statement · 버려질 전제를 담아 모델이 쓰게 한다(장치 없이 steelman.md 문장 하나로)."
refined_drops: "추천 쪽에는 「단점이 있으면」 한 줄만 두고 나머지 균형을 「쓸모 있을 때만」에 맡기는 문면을 버린다. 대신 꼴 없는 한 문장으로 바꾼다 — '추천 쪽만 좋게 쓰지 않는다. 추천의 단점은 이번 상황에서 실제로 걸린 것으로 쓴다'(D21 · Bansal · IPDAS 의 균형 목적을 꼴 없이 지킨다). 검사와 함께 tools/plain-language/README.md 재측정 기준의 '추천 있는 질문의 얻음 · 내줌 비율' 항목도 버린다. 남겨 두면 이번 변경을 퇴보로 센다(RC8). 나아졌는지는 글자 수가 아니라 표본 판정('이 설명만 보고 무엇을 내주는지 아는가')으로 본다 — OQ7."
evidence:
  - url: "https://code.claude.com/docs/en/agent-sdk/user-input"
    supports: alternative
    claim: "AskUserQuestion 의 선택지는 label 과 description 을 갖고, 공식 예시의 description 은 「Brief overview of key points」 「Full explanation with examples」처럼 선택지의 뜻만 적는다. 장단점 꼴을 요구하지 않는다(source_kind: primary · checked_at: 2026-11-29). 「what will happen if chosen」 정의 문구는 공식 페이지에서 원문을 확인하지 못했다(certainty: uncertain)."
    touches: [P5]
    decides: [OQ4]
  - url: "https://learn.microsoft.com/en-us/windows/win32/uxguide/ctrl-radio-buttons"
    supports: alternative
    claim: "「Adding an explanation to one radio button doesn't mean that you have to provide explanations for all the radio buttons ... use explanations only when necessary. Don't merely restate the label for consistency.」 또 「If an option is strongly recommended, add \"(recommended)\" to the label」 — 추천 표시는 라벨에 두는 관행을 지지한다(Windows 7 시기 지침 · primary · 확인 2026-11-29)."
    touches: [P3]
    decides: [OQ4, OQ5]
  - url: "https://arxiv.org/abs/2408.02442"
    supports: alternative
    claim: "Let Me Speak Freely?(EMNLP 2024): 출력 꼴을 제약하면 LLM 의 추론 성능이 눈에 띄게 떨어지고, 제약이 엄할수록 낙폭이 크며, 느슨한 꼴이 낫다. 단, 측정한 것은 JSON · XML 같은 구조 출력과 추론 과제다 — 한 줄 설명 꼴로 옮기는 것은 외삽이다."
    touches: [P1, P2]
    decides: []
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-4-best-practices"
    supports: alternative
    claim: "「Providing context or motivation behind your instructions ... can give Claude more information about your goals」 「Claude can generalize from the explanation.」 예시는 「Diverse ... so Claude doesn't pick up unintended patterns」 — 공통 규칙의 얻음 · 내줌 예시 한 줄은 패턴 고착 위험이 있다. 현행 모델은 지시를 글자 그대로 따르는 쪽(literal instruction following)이다(primary · 확인 2026-11-29)."
    touches: [P1, P2]
    decides: [OQ4]
  - url: "https://misq.umn.edu/pub/skin/frontend/default/misq/pdf/V42I2/14124_RA_VanceJenkins.pdf"
    supports: alternative
    claim: "같은 경고를 되풀이해 보이면 주의 영역 활성이 줄고 3주 현장 연구에서 준수율이 크게 떨어진다. 모양을 바꾼 경고(polymorphic)는 덜 떨어진다 — 라운드마다 같은 고정 문구는 읽히지 않게 된다."
    touches: []
    decides: [OQ2]
  - url: "https://decisionaid.ohri.ca/IPDAS/PolicyBrief_IPDAS_5.0.pdf"
    supports: current
    claim: "IPDAS 5.0 은 선택지의 좋은 점(benefits)과 나쁜 점(harms)을 기술하는 것을 자격 기준으로, 균형 있는(neutral · unbiased · non-directive · complete) 제시를 필수 기준으로 둔다. 나란히 견주게 하는 것(side-by-side)은 권장(enhancing)이다. 대상은 환자 건강 결정이다(PDF 본문을 직접 읽지 못해 검색 발췌와 trigger 인용에 기댄다 — certainty: uncertain)."
    touches: [P3]
    decides: [OQ4]
  - url: "https://arxiv.org/abs/2006.14779"
    supports: both
    claim: "Bansal 외 CHI 2021: AI 의 설명은 정답 여부와 무관하게 사람이 AI 추천을 받아들일 확률을 올렸다. 설명 칸에 모델의 '방향'을 담으면 추천 쪽 설득력이 커진다는 위험을 뜻한다. 추천 쪽 단점 한 줄(방향)과 대칭 꼴(원래 D21) 둘 다 이 위험을 겨냥한다."
    touches: [P4, P5]
    decides: [OQ4]
  - url: "https://pubmed.ncbi.nlm.nih.gov/24470076/"
    supports: current
    claim: "Cochrane 리뷰(Stacey 외 2014): 선택지의 이득과 위해를 체계적으로 보이는 decision aid 는 통상 진료보다 선택지 지식을 높이고 '정보가 부족하다'는 결정 갈등을 줄인다. 다만 확률까지 담은 완결된 자료 이야기이고, 한 줄 라벨 설명 이야기가 아니다. 무엇을 재야 하는지(내주는 것을 아는가)를 정하는 데 쓰인다."
    touches: []
    decides: [OQ7]
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/context-build/references/steelman.md"
    anchor: "설명은 이렇게 쓴다 — 「유지」: 얻음: 의심한 방향을 그대로 두고 컨텍스트 쌓기를 잇는다 · 내줌: 대안이 더 맞았다면 대안을 기각한 채 원안이 굳는다"
    line: 92
    claim: "사용자가 짚은 steelman 질문의 네 설명은 skill 글에 박힌 고정 문구다. 의심 방향 · 대안과 무관하게 같은 글이 나가고, 내줌 넷 모두 '그 선택이 틀렸다면 그쪽이 버려진다'는 동어반복이다. 질문 위의 케이스 내용을 하나도 담지 않는다."
    touches: [P1]
    decides: [OQ2, OQ4]
  - id: RC2
    path: "plugins/spec-distill/scripts/seed_edit_screen.py"
    anchor: "KEEP_TAIL = \") · 내줌: 틀린 편집도 남는다\""
    line: 301
    claim: "편집 처분 질문의 내줌은 스크립트 상수로 고정돼 있다. seed 가 적은 '세 선택지 모두 「내줌: 틀린 편집도 남는다」'의 출처다 — 모델이 쓴 글이 아니라 고정 문구이고, 내줌 정의('틀렸다고 드러날 때의 원인')를 글자 그대로 따른 동어반복이다."
    touches: [P1]
    decides: [OQ2]
  - id: RC3
    path: "shared/style/plain-language.md"
    anchor: "모든 선택지의 설명을 「얻음: … · 내줌: …」 한 줄(길어도 세 줄)로 쓰고, 내줌은 그 선택이 틀렸다고 드러날 때 원인이 될 것 하나다."
    line: 6
    claim: "공통 규칙이 모든 선택지에 꼴을 강제하고 내줌을 '틀렸을 때의 원인'으로 정의한다. 예시는 13행의 하나뿐이다. 잃는 것이 없는 선택지에도 내줌 칸을 채우게 하는 문면이다."
    touches: [P1, P3]
    decides: [OQ4]
  - id: RC4
    path: "shared/docreview/scripts/docreview_ask.py"
    anchor: "# 고정 설명 — 결과가 정해진 선택지마다 (평문, 얻음 · 내줌). 문구는 엔진이 그 선택으로 실제로 하는 일이다"
    line: 42
    claim: "같은 얻음 · 내줌 꼴이어도 엔진의 실제 효과를 적은 고정 설명(예: 「내줌: 이 지적은 승인을 더 막지 않고 리뷰가 다시 묻지 않는다」)은 동어반복이 아니고, 고를 근거가 된다. 자명함의 뿌리가 꼴 자체보다 내용의 출처라는 근거다. 사용자가 남기기로 한 '사실 설명'이 이것이다."
    touches: [P1]
    decides: [OQ2]
  - id: RC5
    path: "shared/tests/ask_recommendation.py"
    anchor: "def descriptions(kind, body, descs):"
    line: 143
    claim: "⑤ 판정은 설명 수 칸이 0 이 아닌 행에서만 「얻음:」 「내줌:」 글자가 있는지 센다. 모델이 그 자리에서 짜는 질문은 0 을 적어 보지 않는다(머리 주석 15–18행). ask-sites.tsv 40행이 steelman.md 를 「출처꼬리 … 1 4」로 묶어 네 고정 설명의 꼴을 요구한다. 곧 이 검사가 지키는 것은 자명함을 낳는 고정 문구이고, 모델이 짜는 질문의 추천 쪽 단점은 지금도 지침만으로 돈다."
    touches: [P4]
    decides: [OQ2]
  - id: RC6
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "추천이 붙은 선택지를 고를 때 그 추천을 따르면 무엇을 내주는지 모른 채 골랐다."
    line: 43
    claim: "원래 사용자 문제는 '추천의 대가'였다. 추천 없는 질문까지 꼴을 넓힌 D1.1 은 '자리마다 설명이 하나라 skill 글이 짧고 꼴이 한결같은 대신'이라는 skill 글 구조상의 이유였다(148행). D2.6 은 앞 글의 트레이드오프 줄을 뺀 뒤 옮길 자리가 없어서였다(289행). 방향이 뒤집는 것은 이 확장이고, 핵심 문제는 남는 한 줄이 받는다."
    touches: [P4]
    decides: []
  - id: RC7
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "「내줌은 그 선택이 틀렸다고 드러날 때 원인이 될 것 하나다」 — 형식 채우기를 줄이려는 문장이다〔내 판단〕."
    line: 139
    claim: "내줌 정의는 측정 없이 설계가 채운 판단이었다(같은 줄 '효과가 있다는 측정은 없다'). 79행 Anti-goal 은 '얻음 · 내줌이 형식만 채운다'를 실패로 명시했고, 지금 사용자가 겪은 것이 그것이다. 51행은 '글 규칙만으로 형식 채우기를 줄였다는 측정은 찾지 못했다'고 적는다 — P4 에도 같은 공백이다."
    touches: [P1, P4]
    decides: [OQ7]
  - id: RC8
    path: "tools/plain-language/README.md"
    anchor: "추천이 있는 질문의 얻음 · 내줌 비율이 PR 본문에 적힌 기준 수보다 높고"
    line: 8
    claim: "남은 재측정 기준은 얻음 · 내줌 글자가 있는 비율을 센다. 내용의 질을 보지 못하고, 이번 변경을 그대로 두면 퇴보로 센다. 고친 뒤의 재측정은 아직 결과가 없다(설계 331행 '이 PR 밖')."
    touches: []
    decides: [OQ2, OQ7]
  - id: RC9
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "가장 흔한 꼴은 리뷰어가 낸 두 길 가운데 하나가 선택지에서 사라진 것(12개)이고"
    line: 49
    claim: "꼴 이전에 모델이 리뷰 결정 질문을 줄여 쓸 때 119개 중 19개가 조건을 빼거나 뜻을 바꿨다. 모델이 그 자리에서 쓰는 설명에도 실패 양식이 있다. 그때 고친 수단은 얻음 · 내줌 꼴이 아니라 엔진이 사실 재료를 대는 것(Approaches 「가」)이었다 — P2 는 '사실이 공급될 때'라는 조건이 붙는다."
    touches: [P2]
    decides: [OQ4]
  - id: RC10
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "「모든 선택지 … 같은 꼴」 — 추천 쪽에만 설득 문장이 붙지 않게 한다(D21 · «bansal-2021»)."
    line: 138
    claim: "'모든 선택지 같은 꼴'의 목적은 추천 쪽 설득 비대칭을 막는 균형이었다. 방향이 꼴을 지울 때 이 목적을 꼴 없이 지킬지 버릴지가 전제 목록에 없다."
    touches: []
    decides: [OQ4]
```

**참고 — orchestrator 용**

- 어느 근거도 P1–P5 문장과 정면으로 부딪치지 않았다. 그래서 `switched` 는 내지 않았다.
- 추천은 `refined` 다. 뼈대는 방향 그대로이고, 다듬는 것은 셋이다.
  - 균형 문장 하나
  - steelman 설명을 이번 라운드 내용으로 쓰게 하는 문장 하나
  - 재측정 기준의 얻음 · 내줌 비율 항목 삭제
  - 셋 다 새 장치가 아니라 문장 · 삭제라서 사용자 제약 「우회나 추가 장치 없이 삭제」와 맞는다.
- ask-sites.tsv 에서 설명 수 칸이 0 이 아닌 행은 grep 으로 36개를 셌다. 하한으로만 읽을 것.
- 웹 근거 가운데 둘은 원문을 직접 확인하지 못해 `certainty: uncertain` 이다.
  - IPDAS 5.0 PDF: 본문을 렌더하지 못했다.
  - AskUserQuestion 의 description 정의 원문: 공식 페이지에서 찾지 못했다.

관련 경로:
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/skills/context-build/references/steelman.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/plugins/spec-distill/scripts/seed_edit_screen.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/style/plain-language.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/docreview/scripts/docreview_ask.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/tests/ask_recommendation.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/shared/tests/fixtures/ask-sites.tsv
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text/tools/plain-language/README.md
~~~~~~

### 조사 12 — orchestrator · R2 · 묶음 6

- 웹 — https://learn.microsoft.com/en-us/windows/win32/uxguide/ctrl-radio-buttons — 「Adding an explanation to one radio button doesn't mean that you have to provide explanations for all the radio buttons. Provide the relevant information in the label if you can, and use explanations only when necessary. Don't merely restate the label for consistency.」 · 「If an option is strongly recommended, add "(recommended)" to the label.」 · 기본 선택을 두지 않는 예외 「The goal is to collect unbiased data. Default values would bias data collection.」 Windows 7 용 지침이고 갱신되지 않았다고 페이지가 밝힌다 (1차 · 확인 2026-11-29) [→ OQ4]
- 웹 — https://design-system.service.gov.uk/components/radios/ — 「Do not pre-select radio options」 · 「Order radio options alphabetically by default.」 · 「However you should do this with extreme caution as it can reinforce bias in your service.」 (1차 · 확인 2026-11-29) [→ OQ5]
- 웹 — https://raw.githubusercontent.com/openai/codex/main/codex-rs/core/src/tools/handlers/request_user_input_spec.rs — 「Put the recommended option first and suffix its label with "(Recommended)".」 · description 은 「One short sentence explaining impact/tradeoff if selected.」 (1차 · 확인 2026-11-29) [→ OQ4]
- 웹 — https://developers.google.com/style/jargon — 「Can you write around the term?」 · 「Can you replace the term with a different, more specific term?」 · 한 번 쓰면 「describe the term in plain language and refer to it in parentheses, or link to a trusted definition」 · 「some jargon is widely understood and accepted by our industry or by the intended audience of a document」 (1차 · 확인 2026-11-29) [→ OQ3]
- 웹 — https://learn.microsoft.com/en-us/style-guide/word-choice/use-technical-terms-carefully — 「Don't use a technical term when an everyday term will do.」 · 「Don't create a new term if an existing one serves your purpose.」 · 「Aim for one term, one concept.」 · 「If you're writing for an industry or profession, use the words your audience uses.」 (1차 · 확인 2026-11-29) [→ OQ3]
- 웹 — https://kubernetes.io/ko/docs/contribute/localization_ko/ — 영문 용어의 우선순위(한글 단어 > 한영 병기 > 영어 단어, 자연스럽지 않은 용어를 무리하게 고르지 않는다)와 「한영 병기는 페이지 내에서 해당 용어가 처음 사용될 때, 1회 적용」 — 페이지가 잘려 추출 요약으로만 확인했다 (1차 · 확인 2026-11-29 · 원문 글자는 확인 못 함) [→ OQ3]
- 웹 — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices — 「Examples are one of the most reliable ways to steer Claude's output format, tone, and structure.」 · 「**Diverse:** Cover edge cases and vary enough that Claude doesn't pick up unintended patterns.」 · 「The formatting style used in your prompt might influence Claude's response style.」 · 「Claude can generalize from the explanation.」 (1차 · 확인 2026-11-29) [→ OQ8]
- 웹 — https://www.nngroup.com/articles/presenting-bulleted-lists/ — 「Bulleted lists attract attention, support scanning, shorten text, and reveal the relationship of items.」 · 「As with any visual design technique, too much of a good thing can be harmful.」 · 「Vertical lists are best when you have three or more items that you want to attract attention to.」 (1차 · 확인 2026-11-29) [→ OQ6]
- 웹 — https://decisionaid.ohri.ca/IPDAS/PolicyBrief_IPDAS_5.0.pdf — PDF 본문을 읽지 못했다. 「balanced manner (e.g., neutral, unbiased, non-directive, complete)」 문구는 확인 못 함이다 (확인 못 함 2026-11-29) [→ OQ4]
- 웹 — https://code.claude.com/docs/ko/glossary — 공식 한국어 용어집이 있다(HTTP 200). 표제어 대부분은 영어 그대로다(Skill · Hook · Subagent · Compaction · Frontmatter · Command · Output style · Session · Tool). 한국어로 옮긴 표제어는 여섯(권한 모드 · 권한 규칙 · 플랜 모드 · 플러그인 · 프로젝트 신뢰 · 프롬프트 인젝션). 본문은 훅 · 스킬 · 서브에이전트 · 컨텍스트 윈도우를 쓰고 컴팩션과 압축이 섞여 있다. 이름이 바뀐 용어 표가 있다(Headless mode → Non-interactive mode · Slash commands → Commands · Custom commands → Skills) (1차 · 확인 2026-11-29) [→ OQ3]
- 웹 — https://arxiv.org/abs/2408.02442 — 「we observe a significant decline in LLMs reasoning abilities under format restrictions.」 · 「stricter format constraints generally lead to greater performance degradation in reasoning tasks.」 대상은 JSON · XML 같은 구조 출력이다. 분류 과제 이야기는 초록에 없다 (1차 · 확인 2026-11-29) [→ OQ2]
- 웹 — https://arxiv.org/abs/2006.14779 — 「explanations increased the chance that humans will accept the AI's recommendation, regardless of its correctness.」 · 「While we observed complementary improvements from AI augmentation, they were not increased by explanations.」 (1차 · 확인 2026-11-29) [→ OQ4]
- 웹 — https://code.claude.com/docs/en/agent-sdk/user-input — 선택지는 `label` 과 `description` 을 갖는다. `description` 의 뜻을 정의한 문장은 없고 예시는 「Brief overview of key points」 · 「Full explanation with examples」 다. 추천 표시나 장단점 쓰는 법은 이 페이지에 없다 (1차 · 확인 2026-11-29) [→ OQ4]

## R2

### 지금 이해
R1 의 답 둘(S4 · S5)이 물음이어서 먼저 답했다 — 경로 (a) 로 확인한 사실로. seed 가 구조를 받지 않는 이유는 둘로 갈린다: 칸 존재 검사를 금지한 이유(양식이 내용을 끌어당김)는 check_seed.py 에 분명하고, 목록을 받지 않는 이유는 seed_body.py 의 한 줄(「목록은 문단을 항목 양식으로 바꾼다」)뿐이다. 용어의 방향은 표준 용어이고 일상어는 표준 이름이 없을 때다. 물음 없이 온 글 둘(S6 · S7)로 조사 하나(말하는 방식에 영향을 주는 것의 목록)를 띄웠다. 이 라운드의 질문은 되묻기(풀이 확인)다.
조사 호출 10/60 · 이 라운드 본체 직접 1
줄인 사실 3개

- 대체됨: Claude Code 공식 한국어 용어집은 훅 · 스킬 · 서브에이전트처럼 한글로 옮긴 표제어를 쓴다(조사 9) → 표제어 대부분은 영어 그대로이고 한글 표기는 본문에 나온다. 옮긴 표제어는 여섯뿐이다 (조사 12)
- 확인 RC29 — 확인 — plugins/spec-distill/scripts/seed_body.py#「**목록을 받지 않는 이유**: seed 템플릿 예시에 목록이 없고, 목록은 문단을 항목 양식으로 바꾼다.」 — seed 가 목록을 받지 않는 이유는 이 한 줄이고, 같은 파일이 「seed 는 다음 세션에 보내는 메시지이지 문서가 아니다」 라고 적는다. 칸 존재 검사 금지(check_seed.py)와는 다른 규칙이다
- 확인 RC30 — 확인 — plugins/spec-distill/scripts/human_lines.py#`KIND_SPEC, KIND_PLAN, KIND_FLOW, KIND_SKIP = "spec 승인", "계획 검토", "흐름 승인", "걸음 건너뜀"` — 기록 종류와 통과 라벨(PASS_LABELS)을 글자 일치로 읽고, conductor_ledger.py 가 `clean_label(pick.label) != _pass_label(t)` 로 사람 확인을 판정한다. 용어를 바꾸는 일이 이 글자에 닿으면 이미 쌓인 기록을 읽지 못한다

### 다음 결정
OQ3: 표준 용어의 기준 · 추천: 없음 — 저자가 쓴 풀이의 확인이다
OQ6: 정리된 글의 범위 · 추천: 없음 — 저자가 쓴 풀이의 확인이다
OQ8: 말하는 방식에 영향을 주는 기존 것의 정리 · 추천: 없음 — 저자가 쓴 풀이의 확인이다

### 질문
방금 답과 말씀을 제가 이렇게 읽었습니다. 맞는 것을 모두 고르세요. 고르지 않은 것은 확정하지 않고 다시 여쭙니다. (여러 개 고르기)
- 「풀이 1 — 표준 용어」 — 하신 말 「용어 방향이 일상이인거야? 표준어를 지향하자 했는데.」 · 제가 읽은 것 「표준 용어는 공식 이름이나 업계에서 통하는 이름을 뜻하고, 그런 이름이 있으면 새로 지어 옮기지 않고 그대로 쓰며 일상어는 그런 이름이 없을 때만 쓴다」
- 「풀이 2 — 정리된 글」 — 하신 말 「2, … 정리된 글을 만든다는거는 지침으로 줄 수 있는거지 템플릿이 아니자나」 · 제가 읽은 것 「seed · brief 같은 파일도 정리된 글로 쓰게 하되 지침으로 걸고, 어떤 칸이 있어야 한다는 검사는 두지 않는다」
- 「풀이 3 — 기존 것 정리」 — 하신 말 「기존에 말을 하는데 영향을 줬던게 있다면 정리를 한번 해야겠네」 · 「없는거보다 있는게 문제가 되는거니까」 · 제가 읽은 것 「지금 레포에 있는 것 가운데 모델이 말하는 방식에 영향을 주는 규칙 · 고정 문구 · 검사를 모두 찾아 정리하고, 없어도 되는 것은 남기지 않고 걷어낸다」

### 답
→ S8 (풀이 1 · 풀이 2 · 풀이 3 모두 고름)

### 조사 11 — repo-researcher · R2 · 묶음 5

~~~~~~
## 조사 결과 — 모델이 사람에게 말하는 방식에 영향을 주는 자리

말의 꼴을 정하는 자리는 일곱 종류 모두에 있습니다. 아래 표에 종류마다 있는 것을 있는 대로 적었고, 좋다 · 나쁘다는 판정하지 않았습니다.

**수에 대한 주의:** Grep · Glob 은 심볼릭 링크를 건너뛸 수 있습니다. 아래 수는 모두 하한입니다. 정확한 수는 각 절 끝의 `git grep` 식으로 다시 세면 됩니다.

---

### (1) 공통 규칙 블록 `shared/style/plain-language.md` — 조항별

- **복사본:** 진입 skill 11개의 H1 바로 다음에 바이트까지 같은 사본이 있습니다(`plugins/*/skills/*/SKILL.md` 11개, `commands/` 는 0개).
- **블록 크기:** 14줄입니다(표시 줄 포함).

| # | 원문(요약 인용) | 시키는 것 | 종류 | 들어온 출처 |
|---|---|---|---|---|
| 3a | 「이 절은 사용자에게 보이는 글(답변·보고·질문·선택지·경고·PR 본문·커밋)에만 적용한다」 | 적용 범위 | 범위 | 설계 `2026-10-08-plain-language-output-design.md` §1(B6) |
| 3b | 「지시문·subagent 프롬프트·state 파일에는 적용하지 않는다」 | 모델용 글은 범위 밖 | 범위 | 같은 설계 · D18(「성능이 우선」) |
| 3c | 「아래 절차가 출력 형식·원문 보존·분량을 따로 정한 자리에서는 그 절차를 따른다」 | 절차가 블록보다 이긴다 | 예외 | 같은 설계 §1 「뜻 둘」(steelman · qg 판정 · verbatim · 저자 편집 공시) |
| 3d | 「추천 표시와 대가 표기는 그 자리에서도 이 블록을 따른다 — 옮긴 질문의 선택지 순서와 설명, steelman 질문의 선택지 순서와 출처 표지만 예외다」 | 3c 의 예외의 예외 | 예외 | spec-distill 8.13.0(권장), 8.20.0(대가) |
| 3e | 「부른 skill 이 메시지 모양을 정한 대화(예: brainstorming)에서는 그 skill 을 따르고, 이 블록은 낱말에만 적용한다」 | 다른 skill 이 모양을 정하면 낱말만 | 예외 | spec-distill 7.4.0(2026-10-19) |
| 4 | 「처음 보는 사람이 한 번에 이해하게 쓴다. 번호·해시·필드 이름·내부 용어는 … 문장으로 먼저 쓰고 괄호 안에만 둔다. 지어낸 말은 쓰지 않거나 처음 쓸 때 풀어 쓴다」 | 내부 기호는 괄호에, 지어낸 말 금지 | 낱말 | 설계 §1(C11 「쉬운 말은 화면에, 번호는 기록에」) |
| 5 | 「순서: 첫 줄에 지금 상태 … 가운데에 이유·근거, 맨 끝에 사용자가 할 일. 할 일은 기본 하나다 — 여럿이거나 함께(병렬로) … 밝히고 … 커밋·PR 본문에는 이 순서를 적용하지 않는다」 | 메시지 순서 · 끝맺음 | 순서 | 설계 §1(「중요한 것은 끝에」), 할 일 여럿 · 병렬은 spec-distill 8.9.1 |
| 6 | 「질문 하나에 결정 하나 … 선택지 이름은 짧은 쉬운 말로 … 본문에 없던 주제를 선택지에서 꺼내지 않는다. 추천이 있으면 … 첫 자리 … 「(권장)」 … 질문 창만 보고 고를 수 있게 … 「얻음: … · 내줌: …」 한 줄(길어도 세 줄) … 추천이 없으면 아무 표시도 … 질문 없이 한쪽을 권하는 글에는 그 대가를 한 구절」 | 질문 · 선택지의 꼴 | 모양 · 분량 · 고정 문구 | 설계 §1 → `2026-10-28-askquestion-recommendation-design.md`(8.13.0) → `2026-11-15-present-tradeoffs-design.md`(8.20.0 · D3.12: 질문 창 · 세 줄은 추천이 있는 질문에만) |
| 7 | 「제목과 목록으로 나누되 표의 칸은 짧게 쓴다. 굵은 글씨는 꼭 필요한 곳에만 쓴다」 | 서식 | 서식 | 설계 Context 표(「굵은 글씨 1,000자당 6.8개」) |
| 8 | 「사용자가 알 필요 없는 글은 쓰지 않는다: 도구 호출 사이의 진행 설명, 전부 정상인 항목의 나열 … 「이상 없음」 한 줄 … 확인하지 못한 것 … 따로 한 줄씩 — 없는 것과 확인 못 한 것은 다르다」 | 분량 · 고정 문구 「이상 없음」 | 분량 · 고정 문구 | 설계 Context 표(진행 설명 약 70%) · CLAUDE.md 처분 규칙 |
| 9 | 「판정·개수·공시 줄은 스크립트가 낸 쉬운 첫 줄을 그대로 쓰고, 자기 말로 다시 풀거나 덧붙이지 않는다. 스크립트·subagent 가 낸 원문은 고치지 않는다 …」 | 스크립트 줄을 고쳐 쓰지 못함 | 고정 문구 | 설계 D15 |
| 10 | 「사용자와 대화하는 언어로 쓴다. 코드·명령·고유명사·자연스러운 대응어가 없는 기술어는 영어 그대로 … 커밋·PR은 그 레포의 규칙을 따르고, 없으면 대화 언어로」 | 언어 | 낱말 | 설계 Context(「영어 위주 최종 보고 147건」) · B2 |
| 11 | 예) `[미적용 fix] 3720b2b7#r1.1` → 「리뷰가 고치라고 한 곳 하나가 아직 안 고쳐졌다(3720b2b7#r1.1)」 | 4번 조항의 전 · 후 | 예시 | 설계 Context 대표 사례 |
| 12 | 예) (codex 정상 · … · ask_open 0건) → 이상 없음 | 8번 조항의 전 · 후 | 예시 | 같음 |
| 13 | 예) 설명 「더 낫다」 → 「얻음: … · 내줌: …」 | 6번 조항의 전 · 후 | 예시 | present-tradeoffs 설계 |

**블록을 잠그는 테스트** — `shared/tests/test_plain_language_block.sh`
- 사본 11개가 바이트 · 위치(H1 바로 다음)까지 같은지 잽니다. 본체는 `plain_language_block.py` 입니다.
- 정본에서 다음 문장을 글자 그대로 고정합니다: 3d · 3e · 5번 조항 · 6번 조항 꼬리 · 8번 조항 꼬리 · 예시 13.
- 옛 문구(「여럿이면 모두, 이유는」 · 「맨 끝에 사용자가 할 일 하나.」 · 「끝에 할 일 하나)」)가 없는지 잽니다.

---

### (2) CLAUDE.md · docs/ 가운데 말의 꼴이나 낱말을 정하는 규칙

| 경로 · 앵커 | 원문 | 정하는 것 |
|---|---|---|
| CLAUDE.md `## Git Workflow` | 「언어: 커밋 메시지의 설명과 PR 본문은 한국어로 쓴다. `type`·`scope` 는 영어다」 | 낱말(언어). 출처: plain-language 설계 §7(B2) |
| CLAUDE.md `## Doc Conventions` | 「Korean-primary, English-terms-only … 영어는 식별자 · 고유명사 · 원문 인용 · 기술 용어 중 자연스러운 한국어 대응이 없는 것에 한정」 | 레포 문서의 낱말 |
| 같은 절 「범위」 | 「위의 영어 범위와 「원문 인용에 풀이를 붙이지 않는다」는 레포 문서의 규칙이다. 플러그인이 실행 중 사람에게 내는 글은 `shared/style/plain-language.md` 를 따른다」 | 두 규칙의 경계. 출처: 설계 §7 |
| 같은 절 `## 목차` | 「~300줄을 넘으면 … `## 목차` 섹션을 두고」 | 문서 서식 |
| CLAUDE.md Forbidden Patterns | Self-narrating artifact · Polite stop(「요약을 narrate」) · Polite handoff(「다음 단계를 narrate만」) | 내용 · 분량(출처 · 정당화 문장 금지, 요약 narrate 금지) |
| CLAUDE.md 「subagent 발견은 처분을 밝힌다」 | `**처분** — consumer=… · fail-… · disclosure=<리터럴>` | 공시 리터럴의 고정 꼴. 집행: `test_dispatch_disposition.sh` |
| CLAUDE.md `cost_class` | 「`high` 는 크게 쓰기 전에 규모 … 를 한 줄로 알리고」 | 분량 · 고정 꼴(한 줄 공시). 집행: `test_cost_disclosure.sh` |
| CLAUDE.md 끄는 길 | 「켜진 끄기 변수는 진입 사전 검사가 skill 첫머리에 한 줄로 보인다」 | 고정 줄 |
| CLAUDE.md Progressive disclosure | 「기계가 내는 안내는 `/plugin:name` 완전명」 | 낱말 |
| CLAUDE.md graceful degradation | 「사용자가 출력에서 fallback이 돌았음을 알 수 있어야 함」 | 내용 |
| CLAUDE.md 메타데이터 | README 「Principles Instantiated」 · CHANGELOG `## [version] — YYYY-MM-DD` + Added/Changed… | 문서 서식 |
| `docs/philosophy/devbrew-harness-philosophy.md` AP2 · P22 · P13 | Polite Stop 「내러티브 요약을 삽입하는 것」 · 규모 「한 줄로 알리고」 · 「켜진 끄기 변수를 모델 판단 밖에서 보인다」 | 분량 · 고정 줄 |
| `docs/git-workflow/commit-conventions.md` `## Rules` | 「Subject line: 명령형 동사 ("add" — "added" 아님), 최대 50자, 마침표 없음」, 예시가 모두 영어 | 낱말 · 분량 |
| `docs/git-workflow/pr-process.md` | PR 본문 틀 `## Summary` / `## Test Plan` · 「명령형 동사: "add"」 · 제목 70자 미만 | 서식 · 낱말 |

**두 규칙이 부딪힙니다(둘 다 적습니다):** CLAUDE.md 는 커밋 설명과 PR 본문을 한국어로 쓰라고 합니다. `docs/git-workflow/` 는 영어 명령형 subject 와 영어 예시를 쓰라고 합니다.

---

### (3) SKILL.md · references 가 사용자에게 내는 글의 모양을 정한 자리

**규모(하한):**
- 「그대로 낸다 · 보인다 · 싣는다 · 쓴다…」 류: plugins 의 SKILL · references 32개 파일에 205자리, shared 의 md 7자리.
  - 많은 곳: quality-pipeline/SKILL 24 · references/intent-critic 20 · epic-conductor/references/qg-review 20 · spec-review 15.
- `[spec-distill] …` 고정 줄(펜스 echo 포함):
  - SKILL: intent-sync 91 · spec-review 83 · reviewing-brief 53 · roadmap-draft 35 · context-build 19 · epic-conductor 12 · roadmap-status 7
  - references: finishing 46 · pr-merge 29 · state-file 18 · redecompose 7
- 「이렇게 쓴다 · 라고 쓴다」 류 지시: 25개 파일 51자리(qg-review 7 · spec-review 6 · artifact-critique 4 · saturation 3 …).
- 질문 자리 전수 목록 `shared/tests/fixtures/ask-sites.tsv`: 약 161행.
  - 많은 곳: project-init 23 · intent-sync 18 · finishing 16 · spec-review 14 · conducting-step-1~6 13 · conducting-manual 9 · saturation 8 · artifact-critique 8.
- 질문을 JS 코드로 적은 블록(`header: "…"`): 7개 파일 11자리(finishing 4 · intent-sync 2 · quality-pipeline · intent-critic · redecompose · trivia-escape · qg-review 각 1).

**대표 자리:**

| 경로 · 앵커 | 원문 | 정하는 것 |
|---|---|---|
| context-build/SKILL.md `## 라운드 규약 — 지금 이해 · 다음 결정 · 질문` | `### 지금 이해` 한두 문장 + 끝줄 «조사 호출 <n>/<limit> · …» / `### 다음 결정` `OQ<n>: … · 추천: …` / `### 질문` 「<라벨>」 — 얻음: … · 내줌: … | 순서 · 모양 · 분량. 「사용자에게 보이는 출력과 state 본문 기록이 같은 형식이다」 |
| 같은 파일 | 「컨텍스트 쌓기 라운드의 질문은 추천이 있든 없든 모든 선택지 설명을 「얻음: … · 내줌: …」 한 줄로 쓴다 … 기계 검사는 없다」 | 공통 블록보다 넓게 적용 |
| context-build/SKILL.md 감시줄 표 | `[spec-distill] context-build 사전 검사 실패 — <reason= 값>. 컨텍스트 쌓기를 시작하지 않는다.` 를 내고 멈춘다 | 고정 멈춤 문장. 진입 skill 9개에 같은 꼴 |
| context-build/SKILL.md 조사 상한 | `[spec-distill] 이 컨텍스트 쌓기는 조사 agent 를 최대 <limit>번까지 부른다(…)` | 고정 공시 줄 |
| context-build/references/steelman.md `#### Step 3 — 4-block 제시` | 현재 이해 / 막힌 결정 / 추천 답안(「builder: …」 / 「orchestrator: …」) + 라벨 `[부착 P<n>]` · `[반증됨]` · `[미확인]`, 끝줄 「근거 N 중 부착 M · 리포 주장 K 중 확인 J」 | 모양 · 고정 문구 |
| 같은 파일 질문 | 「선택지 고정 순서 유지 / 보완 / 전환 / 보류 … `(builder 추천)` … 설명은 이렇게 쓴다 — 「유지」: 얻음: … · 내줌: …」 | 선택지 문구를 글자로 정함 |
| intent-sync/SKILL.md `## 확산` | 「매 라운드는 세 블록으로 사용자에게 보고합니다 — 지금 이해한 작업 / 아직 안 잡힌 것 / 질문」 | 모양 |
| intent-sync/SKILL.md 워크트리 질문 | `header: "워크트리"`, question 문장, 「만들고 시작 (권장)」 · 「현재 디렉토리에서」 와 설명 글자 | 질문 전체를 글자로 정함 |
| intent-sync/SKILL.md `### 확인 질문` | `header: "풀이 확인"` · 「제가 이렇게 읽었습니다. 맞는 것을 고르세요. …」 · 설명 「내가 물은 것 「…」 · 당신이 답한 것 「…」 · 내가 읽은 것 「…」」 | 질문 전체를 글자로 정함 |
| intent-sync/SKILL.md 비밀값 | `비밀값으로 보여 가린 곳 <N>개 — <라벨들>` 한 줄 | 고정 줄 |
| `references/proceed-gate.md` `## Step B` | 선택지 넷 표(얻음 · 내줌 설명 정본) · 「질문 본문에는 결정 하나, 경고 줄 하나, 「전문: <경로>」 한 줄을 둔다」 · 「머리글은 「다음 단계」다」 · 「이상 없음」 / 「경고 없음」 / 「알 수 없음 — <사유>」 | 게이트 앞 글 · 질문의 틀 |
| `shared/docreview/references/reviewing-document.md` | 라벨 = 「상태별 라벨 + `— <replacement 1–5 낱말>`」 · 선택지 설명 규칙 · 「줄일 때의 규칙 넷」 · 「기타 칸의 「전문」」 · 기준 길이 110자 | 질문 · 선택지 문구와 길이 |
| quality-pipeline/SKILL.md 완료 보고 | 「opens — before the table — with one Korean sentence … (e.g. 「qg 가 한 번 보고 끝냈다 — 판정 defect, …」)」 · `## qg 판정 — <verdict>` 머리 | 순서 · 고정 머리 |
| quality-pipeline/SKILL.md `## Publish` 이해글 | 「`## 사람에게 쓰는 글` 을 따르되 아래 네 줄 형식이 먼저다」 `## <이 변경을 한 줄로>` … | PR 코멘트의 꼴 |
| quality-pipeline/references/intent-critic.md | 「질문 창엔 질문 글의 첫 문장(질문 한 문장)만 둔다」 | 분량 |
| `references/brief-handoff.md` | 「사람에게 쓰는 글의 낱말 규칙(번호·해시는 …)을 지키고, 메시지 모양(…)은 brainstorming 을 따른다」 | 다음 세션으로 넘기는 말투 지시 |
| roadmap-status/SKILL.md | 「출력을 고치지 않고 그대로 보인다 … 맨 끝에 할 일 한 줄만 더한다 … 「할 일 없음.」 이라고 쓴다」 | 고정 문구 · 순서 |

**나머지를 찾는 식:**
- `git grep -nE '그대로 (낸다|보인다|내고|보이고|싣는다|쓴다|붙인다)|이렇게 쓴다|라고 쓴다' -- 'plugins/*/skills' 'plugins/*/references' 'shared/*/references'`
- `git grep -n '\[spec-distill\]\|\[quality-gates\]' -- 'plugins/*/skills' 'plugins/*/references'`
- `git grep -n 'header: "' -- plugins shared`

---

### (4) 스크립트가 사람에게 그대로 내는 문장

| 경로 · 앵커 | 대표 원문 | 정하는 것 |
|---|---|---|
| `shared/docreview/scripts/docreview_ask.py` | `SHORT_WARN_HEAD = "리뷰 경고 %d개: %s"` · `KEEP_GAIN` · `FIXED_DESC`(얻음 · 내줌 고정 설명 7종) · `FIX_CHOICES = ("적용", "적용하지 않음")` · `EXTRA_CHOICES_*` · `render_material` 의 「질문 i/n · 본문: · 상태: · 전문: · 선택지: · 고치면 · 그대로 두면 · 덧줄 · 고정 설명」 | 질문 재료(질문 글을 짓는 스크립트) |
| `docreview_state.py` | `CATEGORY_GLOSS` · `_CHOICE_LABEL`(「고친다(채택)」 · 「그대로 둔다(기각)」 · 「나중에 정한다(보류)」 …) · `STATE_GLOSS` · `COUNT_GLOSS` · `APPROVE_WITH_OPEN` · `WRITER_TRUST_NOTICE` · 렌더 첫 줄 「— 이상 없음.」 / 「경고 없음.」 · 「다음: …」 줄 | 판정 · 게이트 줄의 낱말 |
| `plugins/spec-distill/scripts/human_lines.py` | `PASS_LABELS`(「승인 — 계획 담당자에게」 · 「계획대로 구현한다」 · 「설계 없이 진행」 · 「건너뛴다」 · 「다시 시도한다」) · `RECOMMENDED_TAILS` · 판정어 「지남 · 근거 없음 · 어긋남 · 확인 못 함 · 낡음」 | 선택지 라벨이 기계 대조 키가 됨 |
| `control_plane.py` · `roadmap_status.py` | 「검사 불가: …」 · 「경고: …」 · 「고아 발화」 · 「미배정 번호」 (두 파일에 24자리) | 상태 지도의 줄 |
| `shared/entry/entry_preflight.py` | `PREFIX = "[devbrew-entry]"` · 「{SWITCH_PREFIX} 꺼져 있다 — …. 곧 은퇴한다 — 대신: …」 | 감시줄 |
| spec-distill scripts | `[spec-distill]` 줄이 scripts 약 40개 파일에 250자리 이상(state_path 19 · conductor_ledger 16 · merge_check 15 …) | 오류 · 공시 줄 |
| `plugin-audit/scripts/render-audit-report.py` | `plain` 이 있으면 「<plain> (<title> · <id>)」 | 지적 첫 줄 |

**스크립트 줄을 모델이 고쳐 쓰지 못하게 한 문장:**
- 공통 블록 9번 조항.
- `reviewing-document.md` 「「스크립트·subagent 가 낸 원문은 고치지 않는다」의 예외는 이 자리의 두 칸(「고치면」 · 「그대로 두면」)뿐이다」.
- `proceed-gate.md` 「스크립트가 낸 줄은 글자와 개수를 바꾸지 않고」.

**사람이 보는 출력과 프로그램이 읽는 출력의 경계:** plain-language 설계 §3 표에 프로그램이 글자로 읽는 줄 11군데가 있습니다(`verdict:` · 「되돌린다」 · 「그대로 둔다」 선택지 → bash `case` 등).

**나머지를 찾는 식:**
- `git grep -nP '(print|echo|append)\(?.*[\x{AC00}-\x{D7A3}]' -- '*.py' '*.sh' ':!*/tests/*'`

---

### (5) 말의 꼴을 검사로 고정하는 테스트

| 테스트 | 고정하는 것 | 수 |
|---|---|---|
| `shared/tests/test_plain_language_block.sh` | 블록 사본 11개의 바이트 · 위치. 정본 문장 6개 이상 고정. 옛 꼬리 3개가 없는지 | 사본 11 + 단언 약 15 |
| `shared/tests/test_ask_recommendation.sh` + `ask_recommendation.py` + `fixtures/ask-sites.tsv` | `AskUserQuestion` 후보 줄마다 6종류(꼬리 · 지시 · 비움 · 출처꼬리 · 언급 · 떼기)가 요구하는 글자(「(권장)」 · 얻음 · 내줌 수 · 뗌 문장). 한계로 적힌 것: 「모델이 즉석에서 만드는 질문은 정본 규칙만이 집행한다」 | 목록 약 161행 |
| `shared/tests/test_window_phrases.sh` + `tools/plain-language/window_phrases.txt` | 옛 문구 5개(「위에 적었다」 · 「이유는 질문 위 글에」 …)가 없는지, 새 문장 17개가 있는지 | 부재 5 · 양의 짝 17 |
| `plugins/spec-distill/tests/test_plain_gate_templates.sh` | `header: "Proceed"` 금지 · 「다음 단계」 고정 · B-2 질문 줄 · 「게이트 앞 글」 · 「이상 없음 / 경고 없음 / 알 수 없음」 문장 · 질문 본문 규칙 문장을 파일마다 정확히 한 번 | 단언 약 60 |
| `plugins/spec-distill/tests/test_stage_words.sh` | 낱말: 「인터뷰」 · `interview brief` · 홀로 쓰인 interview 가 없는지, 「컨텍스트 쌓기」 · 「로드맵 잡기」 · 「의도 폴더」 … 가 있는지(블록 안은 뺌) | 부재 정규식 3묶음 · 양의 짝 18 |
| `plugins/spec-distill/tests/test_stage_prose_trim.sh` | 옛 설계 번호 · 판 번호 · 날짜 표기가 없는지(AC30), 이유 문장 안에 있던 지시 · 낡은 서술(AC29 · AC31) | 스캐너 1 · has/lacks 약 60 |
| `plugins/spec-distill/tests/test_stale_terms.sh` | 개명 · 삭제된 어휘가 production 에 남지 않는지(「재논쟁 금지」 · 「다시 묻지 않는다」 · 「되비추」 …). 라운드 규약 문구 2개가 있는지 | 낱말 약 30 |
| `shared/tests/test_docreview_golden.sh` + `fixtures/docreview/golden/*.gate.txt` | 게이트 렌더 출력 전문(5 케이스) | 5 |
| `shared/tests/fixtures/docreview/cases_ask.sh` · `cases.sh` | 질문 재료 · 렌더 문구(「얻음:」 9 · 「이상 없음」 14) | — |
| `plugins/spec-distill/tests/test_human_lines.py` | 사람 줄의 꼴 · 통과 라벨 | — |
| `tools/plain-language/measure_questions.py` · `measure_output.py` | 플러그인 밖 측정 도구. 창 밖 문구가 든 질문 수 · 얻음 · 내줌 비율 · 「전문」 줄 비율 · 출력 양. README 에 다시 잴 때의 기준이 적혀 있음 | 측정용(락 아님) |

**겹쳐 고정하는 규모(하한):**
- 「(권장)」 을 고정하는 테스트 파일: 52개
- 「얻음:」: 23개
- 「이상 없음」: 17개

**나머지를 찾는 식:**
- `git grep -lE '\(권장\)|얻음:|이상 없음|경고 없음|header: "' -- '*/tests/*' 'shared/tests'`

---

### (6) agent 정의가 출력의 말투 · 꼴을 정한 자리

| 경로 | 원문 | 정하는 것 |
|---|---|---|
| `shared/docreview/agents/doc-critic.md` · `doc-critic-web.md` · `doc-recritic.md`(+ plugins/spec-distill 사본) | 「`summary`·`if_unfixed`·`replacement` 는 처음 보는 사람이 읽는다 — 내부 번호 없이 쉬운 말로 쓴다」 · 「항목 첫 줄(summary)은 지적 id · AC 번호 · § 같은 내부 기호 없이」 | 낱말 |
| `plugins/quality-gates/agents/security-reviewer.md` · `artifact-critic.md` · `artifact-adversarial.md` · `code-recritic.md` | `plain:` 칸(「one plain sentence for a first-time reader, no internal IDs」), 「No prose narration outside the YAML list」 | 스키마 · 선택 칸 plain |
| `plugins/quality-gates/agents/intent-critic.md` | `question` 「사용자에게 묻는 질문 한 문장. 처음 보는 사람이 읽을 쉬운 말로」 · `why` 한 문장 | 질문 글을 agent 가 지음 |
| `plugins/spec-distill/agents/brief-readback.md` · `seed-readback.md` | 「자유로운 산문으로 말해주세요」 · 「산문으로 답하라」 | 산문 |
| `plugins/spec-distill/agents/relay-checker.md` | 옮긴 질문의 선택지 · 「(권장)」 이 원문과 같은지 대조, 「지휘자가 만든 질문」 표시 | 질문 문구를 검사하는 리뷰어 |
| codex 프롬프트 · Workflow 스키마 | `build_codex_prompt.py` · `build_artifact_codex_prompt.py` · `run_docreview_codex_reviewer.sh`(「write them in plain words」) · `plugin-audit/scripts/audit-workflow.js` `plain` · `codex-prompt-preamble.md` | plain 칸 |
| 나머지 spec-distill agent(coverage-mapper · steelman-builder · repo-researcher …) | `## Output 형식` YAML 스키마 | 스키마(사람용 아님) |

출처: plain-language 설계 §5(B9).

**나머지를 찾는 식:**
- `git grep -nE '처음 보는 사람|plain:|산문|prose' -- 'plugins/*/agents' 'shared/*/agents' 'plugins/*/scripts' 'shared/*/scripts'`

---

### (7) hook 이 모델 문맥에 넣는 글

hook 은 하나뿐입니다: `plugins/project-init/hooks/post-tool-use.py`(PostToolUse, Bash | EnterWorktree).

- **사람 채널(`systemMessage`)**에 내는 한국어 경고:
  - 「project-init: 브랜치 이름이 이름 규칙에 맞지 않는다 — …」
  - 「project-init: 커밋 메시지가 Conventional Commits 형식이 아니다. 형식: <type>(<scope>): <설명> … 제안: …」
  - `[devbrew-switch] 더 듣지 않는다 — …`
- **모델 채널(`additionalContext`)**에는 브랜치 개명 명령만 영어로 넣습니다(「Rename the branch: git branch -m … / Allowed prefixes: …」). 커밋 쪽은 모델 채널에 넣지 않습니다(docstring: 다시 발동할 수 있어서).
- 커밋 꼴은 `type` 영어 정규식만 확인합니다. 설명이 한국어인지는 검사하지 않습니다.
- 말투를 정하는 hook 은 없습니다. hook 이 넣는 글은 위 고정 문구들뿐입니다.

---

```yaml
repo_claims:
  - id: RC1
    path: "shared/style/plain-language.md"
    anchor: "<!-- plain-language:begin --> ## 사람에게 쓰는 글"
    line: 1
    claim: "공통 블록은 범위 문장 하나, 예외 문장 셋(따로 정한 절차 · 추천 · 대가 예외의 예외 · 부른 skill 이 모양을 정한 대화), 불릿 일곱(이해 · 순서 · 질문 · 서식 · 분량 · 스크립트 줄 그대로 · 언어), 예시 셋이다. 진입 skill 11개의 H1 바로 다음에 바이트까지 같은 사본이 있다."
    touches: []
    decides: [OQ8, OQ4, OQ6]
  - id: RC2
    path: "docs/superpowers/specs/2026-10-08-plain-language-output-design.md"
    anchor: "### 1. 규칙 블록 (B6 — 사용자 승인 문장)"
    line: 123
    claim: "블록의 첫 판(불릿 일곱 · 예시 둘)과 들어온 이유가 여기 있다. Context 표의 대표 원인은 진행 설명 약 70%, 엔진 상태 줄로 시작하는 질문 21%, 한 번에 여러 결정 33%, 영어 보고 147건, 굵은 글씨 1,000자당 6.8개다. 이후 판은 CHANGELOG 에 있다(spec-distill 7.4.0 brainstorming 예외, 8.9.1 할 일 여럿 · 병렬, 8.13.0 (권장) 첫 자리, 8.20.0 얻음 · 내줌과 질문 창만 보고)."
    touches: []
    decides: [OQ8]
  - id: RC3
    path: "shared/tests/test_plain_language_block.sh"
    anchor: "REC='추천이 있으면 그 선택지를 첫 자리에 두고"
    line: 30
    claim: "블록 사본 11개의 바이트 · 위치를 잠그고, 정본의 추천 · 대가 · 예외 · 순서 · 이상 없음 문장을 글자 그대로 고정하며, 옛 꼬리가 없는지 잰다. 정본 문장을 바꾸면 이 테스트를 함께 고쳐야 한다."
    touches: []
    decides: [OQ2, OQ8]
  - id: RC4
    path: "shared/tests/fixtures/ask-sites.tsv"
    anchor: "# 질문 자리 목록 — test_ask_recommendation.sh 가 읽는다."
    line: 1
    claim: "AskUserQuestion 자리 약 161행의 전수 목록이다. 행마다 종류(꼬리 · 지시 · 비움 · 출처꼬리 · 언급 · 떼기)와 설명 수(얻음 · 내줌 검사)가 있고 test_ask_recommendation.sh 와 ask_recommendation.py 가 판정한다. 테스트 머리에 「모델이 즉석에서 만드는 질문은 정본 규칙만이 집행한다」는 한계가 적혀 있다."
    touches: []
    decides: [OQ2, OQ8]
  - id: RC5
    path: "shared/docreview/scripts/docreview_ask.py"
    anchor: "FIXED_DESC = {"
    line: 44
    claim: "리뷰 뒤 질문의 재료(본문 · 상태 · 전문 · 선택지 · 고치면 · 그대로 두면 · 덧줄 · 고정 설명)와 선택지 고정 설명의 얻음 · 내줌 문구 7종을 스크립트가 짓는다. reviewing-document.md 8단계와 세 진입 skill 이 「그대로 싣고」라고 지시한다."
    touches: []
    decides: [OQ2, OQ4]
  - id: RC6
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "STATE_GLOSS = {"
    line: 2177
    claim: "게이트 렌더의 사람말 표(CATEGORY_GLOSS · _CHOICE_LABEL · STATE_GLOSS · COUNT_GLOSS · NEXT_MODE_GLOSS · WRITER_TRUST_NOTICE)와 첫 줄 「이상 없음」 / 「경고 없음」을 스크립트가 낸다. _CHOICE_LABEL 은 「동작을 반대로 설명」하지 않도록 상태의 함수로 둔다는 주석이 있다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC7
    path: "plugins/spec-distill/scripts/human_lines.py"
    anchor: "PASS_LABELS = {KIND_SPEC: (\"승인 — 계획 담당자에게\",)"
    line: 26
    claim: "지휘자 승인 · 계획 검토 · 흐름 승인 · 걸음 건너뜀 질문의 선택지 라벨이 사람 줄 대조의 글자 키다(꼬리 「(권장)」 · 「(Recommended)」 는 뗀다). 이 라벨은 기계가 읽으므로 글자를 바꾸면 대조가 달라진다."
    touches: []
    decides: [OQ2]
  - id: RC8
    path: "shared/tests/test_window_phrases.sh"
    anchor: "PH_WANT=5"
    line: 37
    claim: "질문 창 밖을 가리키는 옛 문구 5개가 모델이 읽는 글 전체에 없는지와 새 문장 17개가 자리마다 있는지를 잡는다. 문구 목록은 tools/plain-language/window_phrases.txt 이고, 측정 도구 measure_questions.py 와 함께 읽는다."
    touches: []
    decides: [OQ2, OQ7]
  - id: RC9
    path: "plugins/spec-distill/tests/test_plain_gate_templates.sh"
    anchor: "assert_eq \"$n\" \"0\" \"AC7: 게이트 머리글이 「Proceed」가 아니다\""
    line: 28
    claim: "게이트 질문의 머리글 「다음 단계」, 질문 본문 규칙 문장, 「게이트 앞 글」, 「이상 없음 / 경고 없음 / 알 수 없음」 문장을 파일마다 정확히 한 번 글자로 고정한다(약 60개 단언)."
    touches: []
    decides: [OQ2, OQ8]
  - id: RC10
    path: "plugins/spec-distill/tests/test_stage_words.sh"
    anchor: "STAGE = re.compile("
    line: 46
    claim: "단계를 가리키는 낱말을 검사로 고정한다. 「인터뷰」 · interview brief · 홀로 쓰인 interview 가 spec-distill · qg · docreview 글에 없어야 하고, 「컨텍스트 쌓기」 · 「로드맵 잡기」 · 「의도 폴더」 등 18개가 있어야 한다. test_stale_terms.sh 도 삭제 어휘 약 30개의 부재를 잰다."
    touches: []
    decides: [OQ3, OQ2]
  - id: RC11
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "## 라운드 규약 — 지금 이해 · 다음 결정 · 질문"
    line: 175
    claim: "라운드 출력의 틀(지금 이해 · 다음 결정 · 질문 · 답)을 정하고, 「컨텍스트 쌓기 라운드의 질문은 추천이 있든 없든 모든 선택지 설명을 「얻음: … · 내줌: …」 한 줄로 쓴다 … 기계 검사는 없다」고 공통 블록보다 넓게 건다."
    touches: []
    decides: [OQ4, OQ6]
  - id: RC12
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "매 라운드는 **세 블록**으로 사용자에게 보고합니다 — 지금 이해한 작업 / 아직 안 잡힌 것 / 질문."
    line: 228
    claim: "의도 싱크의 라운드 보고 틀은 세 블록이고, 워크트리 · 풀이 확인 질문은 header · question · 선택지 · 설명을 글자로 정한다. 「질문에도 라운드에도 분량에도 상한이 없습니다」라고도 적는다."
    touches: []
    decides: [OQ6, OQ8]
  - id: RC13
    path: "plugins/spec-distill/references/proceed-gate.md"
    anchor: "질문 본문에는 결정 하나, 경고 줄 하나, 「전문: <경로>」 한 줄을 둔다."
    line: 45
    claim: "승인 게이트의 정본이다. 선택지 넷의 얻음 · 내줌 설명 표, 게이트 앞 글의 「이상 없음 / 경고 없음 / 알 수 없음」, 「스크립트가 낸 줄은 글자와 개수를 바꾸지 않고」, 머리글 「다음 단계」를 정한다."
    touches: []
    decides: [OQ4, OQ2]
  - id: RC14
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "**줄일 때의 규칙 넷**"
    line: 45
    claim: "리뷰 결정 질문의 라벨(상태별 라벨 + 1–5 낱말), 선택지 설명(고치면 · 그대로 두면 칸, 기준 110자), 원문 칸을 줄이는 규칙 넷, 기타 칸의 「전문」을 정한다. 「원문은 고치지 않는다」의 예외를 두 칸으로 한정한다."
    touches: []
    decides: [OQ4]
  - id: RC15
    path: "CLAUDE.md"
    anchor: "언어: 커밋 메시지의 설명과 PR 본문은 한국어로 쓴다. `type`·`scope` 는 영어다"
    claim: "CLAUDE.md 는 커밋 설명 · PR 본문을 한국어로 정하고, Doc Conventions 「범위」가 레포 문서 규칙(Korean-primary · 원문 인용 풀이 금지)과 실행 중 출력 규칙(plain-language.md)을 가른다."
    touches: []
    decides: [OQ3]
  - id: RC16
    path: "docs/git-workflow/commit-conventions.md"
    anchor: "**Subject line**: 명령형 동사 (\"add\" — \"added\" 아님), **최대 50자**, 마침표 없음."
    line: 17
    claim: "커밋 subject 를 영어 명령형 · 50자로 정하고 예시가 모두 영어다. pr-process.md 도 영어 명령형 제목 · Summary/Test Plan 틀을 둔다. CLAUDE.md 의 한국어 규칙(RC15)과 부딪힌다 — 둘 다 적는다."
    touches: []
    decides: [OQ3]
  - id: RC17
    path: "plugins/quality-gates/agents/security-reviewer.md"
    anchor: "plain: <optional — the same finding in one plain sentence a first-time reader understands, no internal IDs>"
    line: 93
    claim: "탐지 리뷰어 · codex 프롬프트 · audit Workflow 스키마는 선택 칸 plain(처음 보는 사람용 한 문장)을 두고, 화면은 그 칸을 먼저 쓴다. 문서 리뷰어 셋은 summary 등을 「쉬운 말로」 쓰게 한다. readback 둘은 「산문으로」 답하게 한다."
    touches: []
    decides: [OQ8]
  - id: RC18
    path: "plugins/project-init/hooks/post-tool-use.py"
    anchor: "out[\"systemMessage\"] = \"\\n\\n\".join(human)"
    line: 668
    claim: "레포의 유일한 hook 이다. 사람 채널에는 한국어 고정 경고를, 모델 채널(additionalContext)에는 영어 개명 명령만 넣는다. 커밋 꼴은 type 영어 정규식만 보고 설명 언어는 검사하지 않는다."
    touches: []
    decides: []
  - id: RC19
    path: "tools/plain-language/README.md"
    anchor: "measure_questions.py <세션 기록 폴더…> [--pairs N]"
    line: 7
    claim: "말의 꼴을 재는 플러그인 밖 도구가 이미 있다. 창 밖 문구가 든 질문 수, 추천이 있는 질문의 얻음 · 내줌 비율, 「전문」 줄 비율, 출력 양을 세션 기록에서 낸다. README 에 다시 잴 때의 기준이 적혀 있다."
    touches: []
    decides: [OQ7]
unanswered: "같은 조항을 몇 번째로 겹쳐 잠그는지 테스트 단언별 전수 표는 만들지 않았다(종류별 대표와 git grep 식으로 갈음). 스크립트 한국어 출력 문자열의 정확한 총수는 세지 않았다(하한만)."
```

**나머지를 찾는 식(종합):**
```
git grep -nE '그대로 (낸다|보인다|내고|보이고|싣는다|쓴다)|이렇게 쓴다|라고 쓴다' -- 'plugins/*/skills' 'plugins/*/references' 'shared/*/references'
git grep -n 'header: "' -- plugins shared
git grep -lE '\(권장\)|얻음:|이상 없음|경고 없음' -- '*/tests/*' 'shared/tests'
git grep -nE '처음 보는 사람|plain:|산문' -- 'plugins/*/agents' 'shared/*/agents'
git grep -nP '(print|echo|append)\(?.*[\x{AC00}-\x{D7A3}]' -- '*.py' '*.sh' ':!*/tests/*'
```
~~~~~~

## R3

### 지금 이해
의심한 방향(얻음 · 내줌 모양 의무와 검사를 지우고 장단점은 쓸모 있을 때만 · 추천 쪽은 단점이 있으면 적는다)에 양쪽 논거를 세웠다(조사 10). trigger 는 바깥 표준(IPDAS)과의 어긋남, 2026-11-15 사용자 결정(D1.1 · D2.6 · D2.10)과의 충돌이다. 본체가 근거를 확인한 결과 전제와 부딪친 근거는 0건이다.
조사 호출 10/60 · 이 라운드 본체 직접 1
줄인 사실 5개

- 확인 RC31 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#「추천이 붙은 선택지를 고를 때 그 추천을 따르면 무엇을 내주는지 모른 채 골랐다.」 — 원래 문제는 추천의 대가였다. 추천 없는 질문까지 꼴을 넓힌 이유는 「자리마다 설명이 하나라 skill 글이 짧고 꼴이 한결같은 대신」(148행)과 앞 글의 트레이드오프 줄을 옮길 자리가 없어서(289행)였다
- 확인 RC32 — 확인 — tools/plain-language/README.md#「추천이 있는 질문의 얻음 · 내줌 비율이 PR 본문에 적힌 기준 수보다 높고」 — 남아 있는 재측정 기준이 얻음 · 내줌 글자 비율을 센다. 그대로 두면 이번 변경을 퇴보로 센다
- 확인 RC33 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#「가장 흔한 꼴은 리뷰어가 낸 두 길 가운데 하나가 선택지에서 사라진 것(12개)」 — 꼴 이전에 모델이 줄여 쓴 리뷰 결정 질문 119개 가운데 19개가 조건을 빼거나 뜻을 바꿨다. 그때 고친 수단은 엔진이 사실 재료를 대는 것이었다
- 확인 RC34 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#「「모든 선택지 … 같은 꼴」 — 추천 쪽에만 설득 문장이 붙지 않게 한다(D21 · «bansal-2021»).」 — 모든 선택지를 같은 꼴로 쓰게 한 목적은 추천 쪽 설득의 비대칭을 막는 것이었다
- 확인 RC35 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#「추천의 이유는 그 선택지의 얻음에 담긴다.」 — 얻음 칸은 추천 근거를 질문 창 안에 싣는 자리였다(136행)
- 조사 10 의 레포 주장 열 개는 모두 확인이다(RC1 · RC12 · RC13 · RC14 · RC15 · RC16 과 위 RC31–RC34 에 해당한다)
- 웹 근거 여덟 가운데 부착 여섯: 다섯은 확인(질문 도구 공식 문서 · Microsoft Win32 · Tam 2024 · Anthropic 프롬프트 지침 · Bansal 2021), IPDAS 5.0 은 PDF 를 읽지 못해 확인 못 함이다. 비부착 둘(MISQ · Cochrane)은 확인하지 않았다

### 다음 결정
OQ2 · OQ4 · OQ7 에 닿는 방향 판정(steelman 절차의 질문 — 추천 표시는 출처 라벨)

### 질문
steelman.md Step 3 의 4-block 으로 보였다(현재 이해 · 막힌 결정 「재검토 사유 없음 — 확인된 전제 충돌 0건」 · 추천 답안 「builder: 보완(refined)」 / 「orchestrator: 보완 — 전제와 부딪친 근거가 없어 방향은 그대로 두되, 「단점이 있으면」 조건 한 줄은 모델이 단점 없음으로 빠져나가기 쉽고, 사용자가 처음 짚은 steelman 질문은 고정 문구만 지워서는 다시 일반론이 나온다」 · builder 의 두 케이스와 전제 목록 이의는 조사 10 블록의 글자 그대로 · 「근거 8 중 부착 5 · 리포 주장 10 중 확인 10」).
선택지 설명은 이 skill 의 고정 문구 대신 이번 내용으로 썼다 — 사용자가 Phase 0 에서 확인한 방향(고정 문구 대신 그 자리의 내용)을 따른 것이고 steelman.md 의 「설명은 이렇게 쓴다」 에서 벗어난 자리다. 선택지 이름과 고정 순서는 그대로다.
질문: 「얻음 · 내줌 모양 의무와 그 검사를 지우고, 장단점은 쓸모 있을 때만 적고, 추천 쪽은 단점이 있으면 적는다」는 방향을 어떻게 할까요? 양쪽 논거를 세워 본 결과 이 방향의 전제와 부딪친 근거는 0건이었고, 다듬을 곳이 셋 나왔습니다.
- 「유지」 — 방향을 지금 그대로 둡니다. 모양 의무와 검사를 지우고, 추천 쪽에는 「단점이 있으면 적는다」 한 줄만 남깁니다. 균형에 대한 문장은 따로 넣지 않습니다.
- 「보완 (builder·orchestrator 추천)」 — 방향은 그대로 두고 셋을 다듬습니다. ① 「단점이 있으면 적는다」를 「추천 쪽만 좋게 쓰지 않는다. 추천의 단점은 이번 상황에서 실제로 걸린 것으로 쓴다」로 바꿉니다. ② steelman 질문의 설명은 고정 문구 대신 그때의 대안과 버려질 전제를 담아 쓰게 합니다. ③ 측정 기준에서 「얻음·내줌 글자 비율」 항목을 지웁니다. 내주는 것: 공통 지침과 steelman 글에 문장이 하나씩 더해집니다.
- 「전환」 — 「쓸모 있을 때만」을 접고 균형을 원칙으로 둡니다. 추천이 있는 질문에서는 추천 쪽과 가장 강한 다른 선택지 둘 다에 실제 대가를 꼭 적게 합니다.
- 「보류」 — 지금 정하지 않고 열린 질문으로 남깁니다.

### 답
→ S9 (「보완 (builder·orchestrator 추천)」 고름)
→ S10 · S11 · S12 (질문 뒤에 물음 없이 보낸 글 셋: 「지금 이거 원문 뜨는거도 너 생각은 어때 괜찮은거 같아? 이러한 위치가 또 뭐있으려나」 · 「글이 좀 많기도 하고」 · 「그리고 steelman만 생각하는거 아니야 다른 것들도 다 조사해」)

### 조사 15 — orchestrator · R5 · 묶음 9

- 본체 관찰(레포 주장 · 웹 주장 아님) — 이 세션(Claude Code 2.1.332)이 모델에게 준 AskUserQuestion 도구 정의에 이미 들어 있는 것: 「Use this tool only when you are blocked on a decision that is genuinely the user's to make」 · 「If you recommend a specific option, make that the first option in the list and add "(Recommended)" at the end of the label」 · 「The user may see only the question dialog … Make each question stand on its own」 · 선택지 description 의 뜻 「Explanation of what this option means or what will happen if chosen. Useful for providing context about trade-offs or implications.」 · label 은 1–5 낱말 · 선택지 2–4개 · 질문 1–4개 · 「Other」 는 자동으로 붙는다 · 선택지 preview 칸(단일 선택 질문에서 견줄 실물을 보일 때). 공통 지침 6번 조항의 「추천은 첫 자리 + 꼬리」 · 「질문 창만 보고 고를 수 있게」 · 「설명에는 고르면 무엇이 달라지는지」 는 이 도구 정의와 같은 내용이다.

## R4

### 지금 이해
R3 뒤에 물음 없이 온 글 셋(S10–S12)을 받아 조사 하나(원문을 그대로 띄우거나 글이 길어지게 하는 자리 전부 — 조사 13)를 띄웠다. 본체의 의견을 물어서 답했다: 왜곡을 막으려는 뜻은 지킬 만하지만 화면에 원문을 통째로 싣는 것이 그 방법일 필요는 없다. 이어 온 글(S13)이 방향을 정했다.
조사 호출 11/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ9: 원문을 그대로 띄우는 자리를 어떻게 할까 · 추천: 없음 — 저자가 쓴 풀이의 확인이다

### 질문
방금 말씀(「다 보이는 것도 예전에 만든 것 … stale 한 거라고 생각하고 걷어내자 흔적없이 … 원문 그대로 보는 방향은 맞지 않아」)을 이렇게 읽었습니다. 맞는 것을 모두 고르세요. (여러 개 고르기)
- 「풀이 1 — 걷어낸다」 — 제가 읽은 것 「남이 쓴 글(하위 agent 보고 · 리뷰어 지적 · 스크립트 출력)을 화면에 원문 그대로 띄우게 한 규칙은 낡은 것으로 보고 흔적 없이 걷어내고, 화면에는 모델이 정리해서 보인다」
- 「풀이 2 — 걷지 않는 것」 — 제가 읽은 것(제 추론입니다) 「사용자의 말을 기록 파일에 글자 그대로 남기는 것과 스크립트가 글자로 읽는 줄은 화면 표시가 아니므로 이번에 걷는 대상이 아니다」

### 답
→ S14 (풀이 1 · 풀이 2 모두 고름)
→ S15 · S16 (질문 뒤에 물음 없이 보낸 글 둘: 「볼거도 이제 많아져서 이거 다 보기에도 부하가 크고」 · 「적절한 방향은 뭥리거 같아」)

## R5

### 지금 이해
S16 이 본체의 의견을 물어서 답했다: 화면은 결정하는 데 쓰고 기록은 파일에 둔다 — 화면에는 상태 한 줄 · 정할 것 · 그 근거만, 조사 원문 · 확인 줄 · 내부 번호는 파일에, 사용자만 정할 수 있는 것만 묻고, 규칙은 틀이 아니라 무엇을 위해 내는가로 쓴다. 내주는 것은 모델이 줄이다 빠뜨린 것을 화면만 봐서는 알 수 없다는 점이다.
조사 호출 11/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ10: 「화면은 결정하는 데 쓰고 기록은 파일에 둔다」를 이번 일의 방향으로 잡을까 · 추천: 이 방향으로 잡는다

### 질문
「화면은 결정하는 데 쓰고 기록은 파일에 둔다」를 이번 일의 방향으로 잡을까요? 화면에는 상태 한 줄 · 정할 것 · 그 근거만 내고, 조사 원문과 확인 줄은 파일에 두며, 사용자만 정할 수 있는 것만 묻는 방향입니다.
- 「이 방향으로 잡는다 (권장)」 — 이번 일의 다섯째 항목으로 넣고, 걷어낼 것을 고를 때의 기준으로도 씁니다. 내주는 것: 모델이 줄이다 빠뜨린 것은 화면만 봐서는 알 수 없고, 의심날 때 파일을 열어야 압니다.
- 「조사 결과를 보고 정한다」 — 지금 돌고 있는 조사가 끝난 뒤, 어떤 자리가 있는지 보고 방향을 정합니다.

### 답
→ S17 (직접 적음: 「1, 네이티브 클로드 코드도 이거를 이미 한다면 우리가 굳이 더 만들필요는 없고 이해하나? 이건 모두에 반영되는거야 」)
→ S18 (질문 뒤에 물음 없이 보낸 글: 「이렇게 하면 영향은 어디로 퍼지지」)

### 조사 14 — open-researcher · R5 · 묶음 8

~~~~~~
```yaml
evidence:
  - url: "https://code.claude.com/docs/en/output-styles"
    supports: both
    claim: "(a) 기본 스타일의 정의. 원문: 'Default means no output style is selected. Claude Code adds no style instructions, and Claude works from Claude Code's standard system prompt, which is written for software engineering tasks.' 그 시스템 프롬프트의 응답 글 세부 규칙(간결함·서식·언어)은 이 페이지에 적혀 있지 않다. 공식 문서가 밝히는 범위는 'standard instructions for completing software engineering tasks'까지다."
    touches: []
    decides: [OQ8, OQ4]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332 (plugins/*/dependencies.md 기록)", latest: "문서가 가리키는 판: Concise 스타일 v2.1.237 이상 · /output-style 명령 v2.1.269 이상 · 스타일 중간 전환 v2.1.251 이상. 최신 upstream 판 번호는 조회하지 않음"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/output-styles"
    supports: both
    claim: "(a) 내장 Concise 스타일이 존재한다는 사실 자체가 '기본은 이보다 길다'는 공식 신호다. 원문: 'Concise | Responses lead with the result and leave out preamble, narration, and recaps | Default responses are longer than you want' 및 'the first sentence of a response states what happened or what the answer is. Claude leaves out the lead-in, the step-by-step narration, and the closing recap, and answers a simple question in one to three sentences.' Concise 도 풀 길이를 유지하는 경우를 적는다: 'Anything you ask for' · 'Anything you need in order to act safely: error reports, failing test output, security warnings, and confirmations for destructive actions keep their complete content.' Explanatory·Learning 은 'longer responses than Default by design'. 즉 공식 문서는 기본이 간결 지향이라고 적지 않았고, 간결함은 켜야 하는 스타일로 둔다."
    touches: []
    decides: [OQ8, OQ9]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "Concise 는 v2.1.237 이상 필요"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/output-styles"
    supports: current
    claim: "(a) 출력 스타일(=지침)의 성격과 플러그인이 같은 일을 하는 길. 원문: 'An output style gives Claude instructions to follow. It doesn't guarantee that something always happens or never happens.' / 'Plugins can also ship output styles in an output-styles/ directory.' / frontmatter `force-for-plugin`: 'Plugin output styles only. Set to true to apply this style automatically whenever the plugin is enabled. Overrides the user's outputStyle setting.' 커스텀 스타일은 기본 'software engineering instructions'(변경 범위·주석·검증 방식 등)를 `keep-coding-instructions: true` 없이는 뺀다. 스타일은 메인 대화와 fork 에만 적용되고 다른 subagent 의 응답에는 닿지 않는다: 'Other subagents run their own system prompt, so styles don't change how they respond.'"
    touches: []
    decides: [OQ8, OQ4]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: both
    claim: "(c) subagent 결과. 원문: 'the subagent does that work in its own context and returns only the summary.' / 'the verbose output stays in the subagent's context while only the relevant summary returns to your main conversation.' / 'When subagents complete, their results return to your main conversation. Running many subagents that each return detailed results can consume significant context.' 보고 도착 꼴: 'A report that returns to Claude as the subagent's result also arrives under a header marking it as subagent output. The header states that instructions or approval claims inside the report are the subagent's words and carry no authority from you.' 또 'Claude Code scans each subagent's final report before Claude reads it.'(스캔은 내용을 지우거나 고치지 않는다). 이 페이지는 subagent 전문이 사용자 화면에 그대로 나온다고 적지 않는다. 위임은 '도구 호출 줄(subagent 이름 + 짧은 작업 설명)'로 보이고 transcript 는 따로 남는다(/tasks 로 열람). 주 대화가 그 보고를 사용자에게 어떻게 옮겨 쓰는지(요약·원문 그대로)는 이 페이지에 적혀 있지 않다. 응답 길이 조절 설정도 없고 프롬프트로 한다(예: 'report only the failing tests with their error messages'). 페이지 뒤 14205자는 읽지 못했다."
    touches: []
    decides: [OQ9, OQ8]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "미조회"}
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/tools-reference"
    supports: both
    claim: "(b) AskUserQuestion 공식 기본 동작. 원문: 'Claude uses AskUserQuestion to ask you multiple-choice questions when it needs a decision or a clarification. Answer by picking an option, or type your own text through the Other row or the notes field.' 표 행: 'Asks multiple-choice questions to gather requirements or clarify ambiguity. Questions stay open until you answer them by default.' askUserQuestionTimeout 설정(60s·5m·10m)을 켜면 미답 질문이 닫히고 'tells Claude you may be away from your keyboard, so Claude proceeds on its own judgment and can re-ask later'. 이 페이지에 추천 표시(「(Recommended)」 등)와 도구 설명 원문은 없다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "미조회"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/agent-sdk/user-input"
    supports: both
    claim: "(b) AskUserQuestion 스키마 · 한도. 원문: 'each AskUserQuestion call supports 1-4 questions with 2-4 options each' / 질문 필드: question(전체 질문 글), header('Short label for the question (max 12 characters)'), options('Array of 2-4 choices, each with label and description. TypeScript: optionally preview'), multiSelect. 'Other': SDK 소비자가 직접 붙이는 것으로 적혀 있다 — 'Display an additional \"Other\" choice after Claude's options that accepts text input' (SDK 앱 쪽 책임. 터미널 Claude Code 의 Other 행은 tools-reference 가 적음). 답은 `answers` 객체: 키=질문 글, 값=고른 label(다중 선택은 배열 또는 ', ' 연결, 자유 입력은 그 글). 선택적 `response` 가 있으면 Claude 는 'The user responded: …'를 받는다. preview: 'toolConfig.askUserQuestion.previewFormat' 이 markdown/html 일 때만 생기고 기본은 없음('Claude does not generate previews'). 'Claude includes preview on options where a visual comparison helps ... and omits it where one wouldn't'. 'For clarifying questions, Claude generates the questions and options.' 제한: 'AskUserQuestion is not currently available in subagents spawned via the Agent tool'. 추천 표시에 관한 공식 문장 없음."
    touches: []
    decides: [OQ4, OQ9]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "SDK preview 일부는 TypeScript 전용 · Agent SDK v0.3.268 이상 언급"}
    certainty: confirmed
  - url: "https://github.com/Piebald-AI/claude-code-system-prompts"
    supports: alternative
    claim: "(b) 도구의 모델용 설명(tool description) 원문은 공식 공개 없음(확인한 문서 범위). 비공식 사본(2차, 역공학 · 설치본 추출)만 있다. Piebald 사본(raw 파일 tool-description-askuserquestion.md)에서 읽은 것은 plan mode 문단뿐이고 기본 본문은 변수 자리(`${ASKUSERQUESTION_BASE_DESCRIPTION}`)로 비어 있었다. 원문: 'Once in plan mode, use this tool to clarify requirements or choose between approaches BEFORE finalizing your plan.' / 'Do NOT use this tool to ask \"Is my plan ready?\", \"Should I proceed?\"...'. 추천 표시·Other 자동 추가 문구는 이 사본에서 확인하지 못했다. 소스 유출 미러(tangled.org)와 DEV 글은 검색 요약만 보았고 열지 않았다 — 인용하지 않는다."
    touches: []
    decides: [OQ4]
    source_kind: secondary
    checked_at: "2026-11-29"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: current
    claim: "(a)(d)(e) 공식 '기본 동작' 선언과 지침 작성 원칙. 원문: 'Claude Code is built in a way that, in most cases, your first plain prompt in a fresh session already does the right thing, without any setup on your part.' / 'This page covers what to do when the defaults aren't enough ... No default can know those things about your project'. 기본 동작 예: 'Claude delegates to subagents and checks in only when it has to' · 'your conversation is compacted automatically before the context window fills.' 지침 최소화: 'Only write down what Claude can't find by reading the repo, or what it would otherwise spend time rediscovering every session.' / 'That means Claude already knows most of what you might be tempted to write down for it.' / '/init ... From there the work is mostly removing lines.' / '/doctor suggests cuts for anything Claude can already work out from the code.' / '/doctor prompt-audit flags instructions that were written for older models'. 'A line like `Always typecheck before you finish` in this file works most of the time, not every time.' 이 페이지가 글의 간결함·서식·언어 기본 동작을 적은 문장은 찾지 못했다."
    touches: []
    decides: [OQ8, OQ2]
    source_kind: primary
    checked_at: "2026-11-29"
    version: {used: "2.1.332", latest: "미조회 (/doctor prompt-audit 가 2.1.332 에 있는지 미확인)"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: both
    claim: "(d) 압축. 원문: 'To keep a long session going without you managing it, your conversation is compacted automatically before the context window fills.' / 'Most current models have a 1M-token window and compaction happens on its own, so running out is rare.' / '/compact with a focus, like /compact keep the API changes and the test commands'. 대화에서 말한 지시는 압축에서 사라질 수 있다 — 'the sentence can get lost when the conversation compacts, so anything that matters belongs in a deny rule.' 압축은 보이는 글의 양(응답 길이)에 대한 규칙이 아니라 컨텍스트 관리 동작으로만 적혀 있다. 긴 출력의 사람 화면 기본 처리에 대한 문장은 찾지 못했다."
    touches: []
    decides: [OQ9, OQ2]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: current
    claim: "(e) CLAUDE.md 작성 지침. 원문: 'Claude treats CLAUDE.md files and auto memory as context. They aren't enforced configuration.' / 'The more specific and concise your instructions, the more consistently Claude follows them.' / 'Size: target under 200 lines per CLAUDE.md file. Longer files consume more context and reduce adherence.' / 'Consistency: if two instructions contradict each other, Claude may pick one arbitrarily.' / '/init ... Refine from there with instructions Claude wouldn't discover on its own.' / '/doctor prompt-audit ... looks for problems such as instructions written for older models, references to files or commands that don't exist, and files that contradict each other.' / 'Structure: group related instructions under markdown headers and bullets. Organized sections are easier for Claude to follow than dense paragraphs.' (사용자 선호 '산문보다 정리된 글'과는 별개의 맥락: 지침 파일 구조에 대한 문장이다.)"
    touches: []
    decides: [OQ8, OQ2, OQ4]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
    supports: current
    claim: "(e) skill 작성 지침. 원문: 'Default assumption: Claude is already very smart. Only add context Claude doesn't already have. Challenge each piece of information: \"Does Claude really need this explanation?\" \"Can I assume Claude has this information?\" \"Does this paragraph justify its token cost?\"' / 'Review for conciseness: Check that Claude A hasn't added unnecessary explanations. Ask: \"Remove the explanation about what win rate means - Claude already knows that.\"' / 평가 먼저: 'Create evaluations BEFORE writing extensive documentation ... Run Claude on representative tasks without a Skill. Document specific failures or missing context ... Write minimal instructions: Create just enough content to address the gaps and pass evaluations.' / 자유도: 'Match the level of specificity to the task's fragility and variability' (취약·일관성 필요하면 고정 문구 — 'Low freedom'). 출력 서식 고정에 대해: 'ALWAYS use this exact template structure' 는 엄격 요건용, 유연하면 'Here is a sensible default format, but use your best judgment'. 'Avoid offering too many options ... Provide a default (with escape hatch)'. 모델별로 시험하라: 'Opus (powerful reasoning): Does the Skill avoid over-explaining?'"
    touches: []
    decides: [OQ8, OQ2, OQ7, OQ4]
    source_kind: primary
    checked_at: "2026-11-29"
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| claude-code | 2.1.332 | 2026-11-26 | 기록 | 잰 판을 기록만 한다 |"
    claim: "레포가 기록한 Claude Code 판은 2.1.332 이고 같은 줄이 plugin-audit · project-init · quality-gates 의 dependencies.md 에도 있다(강도 '기록', 측정일 2026-11-26). 위 evidence 의 version.used 는 이 값이다. 문서가 가리키는 판(Concise v2.1.237+ 등)은 모두 2.1.332 이하라 이 레포 판에서 유효하다. 다만 웹 문서는 오늘 시점 최신 문서이고 2.1.332 시점의 문서 사본이 아니다."
    touches: []
    decides: []
unanswered: "공식 문서에는 기본 시스템 프롬프트의 응답 글 규칙(간결함·서식·언어 맞춤·진행 설명·결과 보고)의 원문이 없다(Default 는 'standard system prompt ... for software engineering tasks'로만 서술). AskUserQuestion 도구 설명 원문 · 추천 표시 · Other 자동 추가 문구, 주 대화가 subagent 보고를 사용자에게 옮겨 쓰는 기본 방식, sub-agents 페이지 뒤쪽 14205자, 최신 upstream 판 번호는 확인하지 못했다. 이 항목들은 공식 자료에 없거나 미조회다."
```
~~~~~~

### 조사 13 — repo-researcher · R3 · 묶음 7

~~~~~~
## 조사 보고 — 사용자 화면 글을 길게 만들거나 남이 쓴 글을 그대로 띄우는 자리

레포 루트: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/obvious-tradeoff-text`. 아래 경로는 모두 이 루트 기준입니다.

**수에 대한 주의 (하한)**
- 모든 수는 Grep 도구로 셌고, `tests/`·`CHANGELOG.md` 는 뺐습니다.
- Grep·Glob 은 심볼릭 링크를 건너뛸 수 있으므로 모든 수는 **하한**입니다.
- 낱말이 맞은 수에는 파일에 쓰는 지시(상태 파일·audit 에 원문 보존)도 섞여 있습니다. 화면 자리인지는 아래 표의 자리들을 직접 읽고 갈랐습니다. 화면 자리만의 수는 따로 세지 않았습니다.
- 판정(좋다·나쁘다·지워야 한다)은 하지 않았습니다.

---

### 0. 규모 (낱말 맞음 수)

(A) 패턴 `그대로 보이|그대로 보인|그대로 싣|글자 그대로 (보|싣|옮)|verbatim` 의 SKILL.md + references 맞음 수:

| 플러그인 | 맞은 수 / 파일 수 | 많은 파일 |
|---|---|---|
| spec-distill | 142 / 27 | finishing.md 18 · reviewing-brief 13 · spec-review 13 · context-build 12 · qg-review.md 11 · conductor-state-branch 9 · epic-conductor 8 · intent-sync 7 · roadmap-draft 7 |
| quality-gates | 38 / 4 | quality-pipeline 19 · intent-critic.md 12 · differential-test.md 6 · artifact-critique 1 |
| plugin-audit | 4 / 1 | |
| project-init | 1 / 1 | |
| shared (tests 제외) | 15 / 5 | reviewing-document.md 8 · docreview_state.py 4 |

- 「게이트 앞 글 · 앞 글에 · 질문 앞 글」 맞음: 67 / 8 파일. intent-sync 30 · finishing 13 · spec-review 11 · reviewing-brief 9.
- 판 찍듯 같은 글이 되풀이되는 자리 셋:
  - 쉬운 말 블록의 「스크립트·subagent 가 낸 원문은 고치지 않는다」 — SKILL.md 11개 모두 + 정본 1.
  - 진입 단계의 「`[devbrew-switch]` 줄들을 고치지 않고 사용자에게 보인다」 — 거의 모든 진입 skill.
  - 의존 확인 표의 「rc 3 — 펜스 출력을 그대로 보이고 멈춘다」 — 진입 skill 10개.

---

### (A) 원문을 그대로 화면에 보이라는 자리 — 대표

| # | 경로 · 원문 인용 | 누구의 글 | 어디에 | 레포가 적은 이유 |
|---|---|---|---|---|
| A1 | `shared/style/plain-language.md` L3·L9, SKILL.md 11개에 바이트 그대로: 「스크립트·subagent 가 낸 원문은 고치지 않는다」 · 「아래 절차가 출력 형식·원문 보존·분량을 따로 정한 자리에서는 그 절차를 따른다」 | 스크립트·subagent | 대화 화면 전반 | 블록 안에는 없음 |
| A2 | `plugins/spec-distill/skills/context-build/references/steelman.md` L89 「`case_for_alternative` 와 `case_for_current` 를 verbatim 으로」 · L94 「builder 출력을 **약화·편집하지 않는다** — verbatim 계약이다」. 같은 말이 `context-build/SKILL.md` L551 에도 있음 | steelman-builder subagent | 대화 화면(4-block) | steelman.md L135 「verbatim pass-through 로 무력화 방지」 |
| A3 | `plugins/spec-distill/references/conductor-dispatch.md` L53·L57: (b) 「skill 이 낸 문면 원문 — 앞 글 · 경고 · 질문 · 선택지」 · 「원문은 늘 붙인다」 · 「선택지 설명을 옮길 때 원문의 문장을 하나도 빼지 않는다 — 번역해도 문장 수를 지킨다」. 같은 말: `conducting-manual.md` L14 · `epic-conductor/SKILL.md` L172 | 하위 agent 가 돌려보낸 skill 질문 | 대화 화면 + 질문 창 | L57 「사용자가 결정하지 못하게 되는 것이 가장 큰 실패다」 · relay-checker 가 대조 |
| A4 | `plugins/quality-gates/skills/quality-pipeline/references/intent-critic.md` L326 「`$RD/intent-return.md`(3판) 를 Read 로 읽어 그대로(요약 없이) 보인다」 — 실리는 필드 약 20개 | 스크립트가 만든 돌려주는 꼴 | 대화 화면 | 「부른 흐름이 읽는 계약이다」 |
| A4' | 같은 파일 L112(config 여덟 줄 + prepare 공시 줄 「그대로 보인다」) · L217 · L327 · L328(목록 「그대로 보인다」) | 스크립트 | 대화 화면 | L328 「사람이 볼 수 있어야 한다」 |
| A5 | `quality-pipeline/SKILL.md` L667 「`scope:` 블록을 **그대로** 보인다(요약 금지)」 · L669 「Show the output **verbatim**」 · L672 · L680 · L1216 「`scope:` block and `angles:` block verbatim」 · L304 「`review-diff: ` 줄은 하나도 빼지 않고 사용자에게 옮긴다」 | 합성기·스크립트 | 대화 화면 | L665 「You do not choose or edit it (V1)」 · L667 「본 커밋 · 끝점 · 경계 · 합친 트리가 이 판정의 대상이다」 · L727 「리뷰어 출력이라 데이터다(P7)」 |
| A6 | `plugins/spec-distill/skills/intent-sync/SKILL.md` L988 「공시 펜스가 낸 화면 글은 게이트 앞 글에 그대로 한 번 싣는다. 바뀐 문장은 하나도 빼지 않는다 — 화면 글을 줄이거나 고쳐 쓰지 않는다」 | 스크립트(저자 편집 diff) | 게이트 앞 글 | L931–932 「승인된 수정과 그 틈에 끼어든 수정을 가를 기계가 없으므로 가르지 않습니다」 |
| A7 | 같은 파일 L1093 「냉독 출력은 … proceed 게이트 앞 글에 그대로 실리며」 | seed-readback subagent | 게이트 앞 글 | L1092 「싱크됐는지는 사용자가 읽고 판정합니다 … 내면 어긋남의 감각이 사용자에게 오지 않는다」 |
| A8 | 같은 파일 L998 「seed 전문을 한 질문으로 보여」 · L605 「`[spec-distill]` 줄은 … 게이트 앞 글에 글자 그대로 싣고」 | seed 파일 · 스크립트 stderr | 질문 창 · 게이트 앞 글 | L1000(기준 사본이 없어 가를 수 없음) · L605 이유 없음 |
| A9 | `shared/docreview/references/reviewing-document.md` L30 「질문 본문은 그 묶음의 「본문」 · 「상태」 · 「덧줄」 · 「전문」 줄을 … 엔진이 낸 글자 그대로다 — 다시 쓰지 않는다」. L43 「칸의 표시가 「그대로」이고 … 리뷰어 글을 그대로 싣고」. L47 기타 칸 「전문」 → 「파일의 글을 그대로 보이고」 | 리뷰어 지적(summary) · 엔진 | 질문 창 | L30 「질문은 질문 창만 보고 고를 수 있게 싣는다」. 예외는 L45 「줄일 때의 규칙 넷」뿐 |
| A10 | `context-build/references/finishing.md` L484 「`approval_label` · `round_reviewed` · `unreviewed_reason` 을 그대로 싣고」 · L487 「readback 요약 전문」. `reviewing-brief/SKILL.md` L777 「마지막 `gate --render` 전문」 · L781 「냉독 요약 전문」 | 엔진 · readback subagent | 게이트 앞 글 | L484 기억으로 라벨을 붙이지 않게 · reviewing-brief L770 「판정은 advisory 다」 |
| A11 | `reviewing-brief/SKILL.md` L277–279 「`advisories` 의 … 줄을 고쳐 쓰지 않고 그대로 사용자에게 보인다」 | check_verbatim_coverage 스크립트 | 대화 화면 | 이유 없음(차단 자리) |
| A12 | `epic-conductor/SKILL.md` L84 「출력은 고치지 않고 그대로 보인다」(sync) · L123 「`규모 —` 줄은 고치거나 풀어 쓰지 않고 그대로 보인다」 · `roadmap-status/SKILL.md` L76 · `conductor-state-branch.md` L21·L24·L72(「낸 차이를 사용자에게 그대로 보이고」) | 스크립트 | 대화 화면 | 이유 없음 |
| A13 | `conducting-team.md` L29 판정 전부 · 설계 대조 · 스위트 대조 · `git diff` · `ledger human-check` 출력을 「고치지 않고 그대로 보인다」 · `conducting-step-5.md` L10 「`ledger human-check` 출력이다(고치지 않는다)」 | 스크립트 · 하위 결과 | 대화 화면 | L10 「하신 적 없는 승인이나 말이 있으면 머지하지 말고 알려 달라」 |
| A14 | `epic-conductor/references/qg-review.md` L164·L184 빠진 채 돌았다는 알림 줄 · `qg-answered-notices.txt` 를 「글자 그대로 보인다」. L179 에픽 의도 줄 「글자 그대로 옮긴다 — 줄이거나 다시 쓰지 않는다」. L203 지적은 `plain`/`summary` — 「지휘자가 다시 쓰지 않는다」 | qg 담당자 · 스크립트 · 로드맵 | 대화 화면 | 이유 없음. 대조점: 판정 줄 원문·공시 줄·거른 질문 목록은 「보관 폴더의 파일로 가리킨다」(L164) |
| A15 | 사용자의 옛 발화를 다시 보이는 자리: `intent-sync/SKILL.md` L269 확인 질문 설명 「내가 물은 것 「…」 · 당신이 답한 것 「<사용자가 한 말>」 · 내가 읽은 것 「…」」. `intent-critic.md` L247 · `qg-review.md` L384 「전에 「<답>」 라고 답하셨는데(<날짜>)」 · 「짓거나 줄이지 않는다」 | 사용자 · 스크립트가 옮긴 글 | 질문 창 · 질문 앞 글 | L258 「풀이는 사용자가 골라야 확인이 됩니다」 · L247 「스크립트가 옮긴 글」 |
| A16 | `spec-review/SKILL.md` L172 번호 대조 줄 「사용자에게 그대로 보이고」 · L600 참고 목록 「출력을 그대로 보인다」 · L678 기각 번호 「펜스 출력 그대로 싣는다」 · L688 로드맵 속 위치 「그대로 싣는다」 | 스크립트 | 2단계 게이트 앞 글 | L676 「정답 출처 대조의 경고다」 · L678 「사용자가 되돌릴 수 있는 결정이다」 |
| A17 | `plugin-audit/SKILL.md` L294 「리포트 앞의 `⚠` 줄을 글자 그대로 한 줄씩 옮긴다」 · L114 hard error 「verbatim surface + abort」 | 스크립트 | 대화 화면 | 이유 없음 |

나머지 오류 전달 자리(stderr·사유 줄 「그대로 보이고 멈춘다」)는 짧은 한 줄짜리가 대부분입니다. `differential-test.md` L49·119·149·194·264, `conductor-state-branch.md` 표 L127·156·165–167, `roadmap-draft/SKILL.md` L80–81·164–168, `redecompose.md` L43·117 등입니다.

---

### (B) 화면에 반드시 내야 하는 덩어리

| # | 경로 · 원문 | 한 번에 나가는 양을 가늠할 사실 |
|---|---|---|
| B1 | `context-build/SKILL.md` L175–195 라운드 규약 `## R<n>` / 지금 이해 / 다음 결정 / 질문 / 답 · L177 「사용자에게 보이는 출력과 state 본문 기록이 같은 형식이다」 | 매 라운드 블록 넷. 지금 이해 끝줄은 「조사 호출 n/limit · 이 라운드 본체 직접 e」 + 「사실로 보고 직접 답한 질문 N개 — 한 줄씩」 + 「밀린 질문 N개 — 한 줄씩」 + 「줄인 사실 N개」 + V1 확인 줄(RC 하나에 한 줄, L223) |
| B2 | `steelman.md` L83–92 Step 3 — 4-block | 블록 넷. 막힌 결정 = 자격 판정 한 줄 + 전제 P1..Pn 「그대로」(L14 「개수 상한은 없다」) + challenge 원문. 추천 답안 = 두 줄 + case 둘 verbatim + evidence·repo_claims 항목마다 라벨 + 마지막 계수 줄 |
| B3 | `intent-sync/SKILL.md` L228 「매 라운드는 **세 블록**으로 사용자에게 보고합니다」 + L256–290 확인 질문 | 풀이마다 선택지, 선택지 설명에 세 줄. 넷씩 나눠 여러 질문 |
| B4 | `plugins/spec-distill/references/proceed-gate.md` L41–45 | 게이트 앞 글 = 판정 결과 + 「degrade 를 하나도 빠뜨리지 않고」. 질문 본문 = 결정 하나 + 경고 줄 하나 + 「전문: <경로>」. 쓰는 skill 은 셋(context-build · spec-review · intent-sync) |
| B5 | `finishing.md` L275–291 B-0 「확정 후보 목록을 **프로즈로** 출력합니다(목록이 길 수 있으므로 …)」 · 공시 다섯 「접지 않습니다」 | 후보마다 한 줄 + 제외 항목마다 한 줄 + §1 줄마다 출처 + 안 올린 발화 하나에 한 줄 + 위험으로 보낸 참고 하나에 한 줄 + seed 문장 줄 |
| B6 | `finishing.md` L481–497 B-2 게이트 앞 목록 다섯 | 리뷰 게이트 결과 · readback 요약 **전문** + gap · 열린 항목·미반영 findings 각각 이유 · 경고 한 줄씩 · 건너뛴 것 N개 한 줄씩(+ 「하게 하려면 기타 칸에 적는다」). 앞에 B-A 참고 목록(≤10줄, 접히면 「참고 전부 보기」 질문) |
| B7 | `intent-sync/SKILL.md` L1232–1241 게이트 앞 공시 · L1116–1127 degrade 행 · L987–996 저자 편집 화면 · L1093 냉독 | 덜어 낸 것 「행마다 한 줄」 + 확인받지 못한 풀이 「전부」 + degrade 「한 줄씩(component · axis · status · reason)」 + 저자 편집 화면 글 전체 + 냉독 산문 전체 + 미커밋 줄 + 비밀값 줄 |
| B8 | `spec-review/SKILL.md` L597–698 2단계 앞 글 | 렌더 첫 줄 + 번호 대조 줄 + 참고 목록 + 기각 번호 수와 목록 + 로드맵 속 위치·이웃 결정 + (접힘이면) 참고 전부 |
| B9 | `reviewing-document.md` L28–30 라운드 게이트 | 렌더 첫 줄을 앞 글에 1회 + 질문을 「`AskUserQuestion` 최대 4개씩 연속 호출」, 질문마다 본문·상태·덧줄·전문 |
| B10 | `quality-pipeline/SKILL.md` Step 4.5 L662–741 + Final verdict L1186–1243 + `intent-critic.md` I6–I7 | scope 블록 · (범위 모드) range-scope · synth 출력 verbatim · 판정 degrade 줄 · 차등 attribution 한 줄씩 · 낮춘 지적 게이트(셋씩 묶음) · 표 · scope/angles 재출력 · verdict 줄 · 로컬 결과 경로 · 고칠 목록 안내 · 게시 마지막 줄 · intent-critic 공시 줄들 + 결과 줄 + return 블록 전체 + 다른 팀 목록 + 거른 질문 목록 · 완료 보고 첫 문장 + 할 일 |
| B11 | `intent-critic.md` L227–239 질문 앞 글 | 맥락 두 줄 + 질문마다 블록(질문 · 왜 묻나 · 직접 확인 줄) + 끝 두 줄. 질문 최대 3 |
| B12 | `qg-review.md` L166–211 결과 글 | 맥락 머리 네 줄 + 알림 줄 + 「다음」 + 지적 목록(막는·제안·낮춘 — 「제안과 낮춘 지적도 한 줄씩 보인다」, 개수 상한 없음) + 「자세히」 |
| B13 | 지휘자 자리 | `conducting-step-5.md` L10–11 「승인 기록 다시 보이기」(받은 승인 · 담당자 세션 사용자 말 「전부」 · qg 답) · `conducting-team.md` L29 PR 전 확인 · `epic-conductor/SKILL.md` L145 「통합 리뷰 지적 전부」 · L164 relay-checker 「옮김 대조 결과 전부(일치 · 어긋남 · 확인 못 함)」 · `conductor-dispatch.md` L42 「판정 목록 · AC 보고를 빠짐없이」 |
| B14 | `roadmap-draft/SKILL.md` L105–118 분해안 표 | 기본 11칸, 조사 에픽이 있으면 17칸 + `roadmap-table:` 목록 |
| B15 | 묶인 보고 꼴(대조용) | `plugin-audit/SKILL.md` L293–296: 첫 줄 + ⚠ 줄 + 리포트 경로 + 할 일. data·journal 경로는 「사용자가 물을 때만」. `artifact-critique/SKILL.md` L365: 첫 줄 + 잔여 + 할 일 |

---

### (C) 분량 — 줄이지 못하게 하거나 상한이 없다는 문장 / 묶는 문장

**줄이지 못하게 · 상한 없음**
- `intent-sync/SKILL.md` L231 「**질문에도 라운드에도 분량에도 상한이 없습니다.**」
- `plugins/spec-distill/references/compression.md` L30–32 「## 상한을 두지 않는다 — 확산에도 분량에도. **짧음은 상한이 아니라 뺄셈의 결과다.**」
- `steelman.md` L14 「개수 상한은 없다」(전제 목록)
- `intent-sync/SKILL.md` L988 「화면 글을 줄이거나 고쳐 쓰지 않는다」
- `qg-review.md` L179 「줄이거나 다시 쓰지 않는다」 · L205 「줄이지 않는다」
- `intent-critic.md` L247 · `qg-review.md` L384 「짓거나 줄이지 않는다」
- `intent-critic.md` L217 「줄이거나 빼지 않는다」(result.md)
- `quality-pipeline/SKILL.md` L667 「(요약 금지)」 · L668 「그대로(요약 없이)」 · L679 「요약·재서술 없이」
- `intent-critic.md` L326 「그대로(요약 없이)」
- `conductor-dispatch.md` L57 「번역해도 문장 수를 지킨다」
- `finishing.md` L282 「접지 않습니다」
- `context-build/SKILL.md` L482 · README L38 재개방·확산 「상한 없음」
- (비용 쪽) `plugin-audit/SKILL.md` L83·L88 · `conductor_sync.py` L55 「상한 없음」

**분량을 묶는 문장**
- `plain-language.md`:
  - 선택지 설명 「얻음 · 내줌」 「한 줄(길어도 세 줄)」
  - 「전부 정상인 항목의 나열」 쓰지 않음 · 「이상 없음」 한 줄
  - 질문 하나에 결정 하나
  - 번호·해시는 「괄호 안에만」
- `context-build/SKILL.md` L183 지금 이해 「한두 문장」 · L177 「줄인 사실 N개 … 출력에는 수만 붙이고 전문은 state … 「전부 보기」라고 하면 그 원문을 그대로 보인다」 · L202 「같은 대가를 질문 앞 글과 질문에 두 번 싣지 않는다」
- `shared/docreview/scripts/docreview_config.py` L68–70:
  - `ASK_WIDTH_DEFAULT = 110`
  - 환경 변수 `DEVBREW_DOCREVIEW_ASK_WIDTH`, 범위 20~500
- `reviewing-document.md`:
  - L41 라벨 「1–5 낱말」 · 「질문 · 선택지 이름에 AC 번호 · 지적 id · § 를 쓰지 않고」
  - L43 「기본 110자」
  - L76–77 advice `--render` 「(≤10줄)」 · cap 기본 8
- `plugins/spec-distill/scripts/seed_edit_screen.py` L304–316 `REASON_MIN = 12` · `keep_desc(width)`
- `intent-critic.md` L223 질문 「최대 3」 · L248 「인용 · 근거 줄 · 근거의 종류 · 정체는 화면에 싣지 않는다」
- `qg-review.md` L164 판정 줄 원문·공시 줄·거른 질문 목록은 「파일로 가리킨다」 · L203 「고치는 법의 첫 문장」 · L211 「맥락 머리는 한 번만」
- `quality-pipeline/SKILL.md` L1186 「경로 목록은 옮기지 않는다」 · L1243 「The counts stay in the verdict line — do not restate them」 · L1265 이해글 「2~3문장」
- `intent-sync/SKILL.md` L1111 「`advisory[]` 원문을 다시 늘어놓지 않는다」 · L1131 「같은 사실을 두 채널에 다른 말로 적지 않습니다」
- `plugin-audit/SKILL.md` L296 data·journal 경로는 「물을 때만」

---

### (D) 같은 내용을 화면에 두 번 내는 자리

- `intent-sync/SKILL.md` L1234 「두 줄류를 사용자에게 보이고, 같은 줄을 게이트 앞 글에도 다시 싣습니다.」
- `saturation.md` L72 「판정마다 사용자에게 한 줄을 그대로 낸다 — 라운드가 이어지면 같은 줄을 그 라운드의 «지금 이해»에도 싣는다」
- `quality-pipeline/SKILL.md` scope 블록이 L667(Step 4.5) 과 L1216(Final verdict) 에서 두 번. 판정도 L1193 표 + L1217 verdict 줄
- `conductor-dispatch.md` L51–57 (a) 쉬운 요약 + (b) 원문 「늘 붙인다」 + 같은 내용의 `AskUserQuestion`
- `finishing.md` L290–291 「`seed-input.md` 가 R1 에서 보인 그 줄을 다시 보입니다」
- `conducting-step-5.md` L10 「승인 기록 다시 보이기」(이미 받은 승인을 머지 앞에 다시)
- `spec-review/SKILL.md` L676 번호 대조 줄을 「게이트 앞 글에 … 그대로 다시 싣고」 + 질문 경고 줄에 `질문 줄:` 글
- `reviewing-document.md` L30 렌더 첫 줄을 앞 글에 1회 + 질문마다 「상태」 줄. `proceed-gate.md` L41–45 앞 글에 degrade 전부 + 질문에 경고 줄(짧은 꼴)
- `finishing.md` L494–497 건너뛴 것 줄 끝에 「(경고에도 있다)」 — 목록 4 와 5 에 같은 부품
- `intent-sync/SKILL.md` L992 「화면 글에는 전문을, 「그대로 둔다」 설명의 얻음에는 … 줄인 것을」
- `intent-sync/SKILL.md` L269 확인 질문 설명에 「내가 물은 것 「<질문 문구>」」(이미 물은 질문을 다시 실음)
- 구조적 원인 문장: `plain-language.md` L6 「추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다 — 질문 위 글은 안 보일 수 있다」

두 번 싣지 말라는 문장: `context-build/SKILL.md` L202 · `intent-sync/SKILL.md` L1111·L1131 · `finishing.md` L503 · `qg-review.md` L211 · `quality-pipeline/SKILL.md` L1243.

---

### (E) 내부 번호 · 식별자를 화면 글에 싣는 자리

- `context-build/SKILL.md` L177–195·L219–225 — 화면 = state 형식이라 `## R<n>` · `OQ<n>:` · `→ S<m>` · `- 확인 RC3 — 확인 — <경로>#<앵커>` 가 화면에 나감
- `steelman.md` L71–91 `재검토 열림 — 전제 P<n> 충돌 확인 <k>건` · `[부착 P<n>]` · `[반증됨]` · 「근거 N 중 부착 M · 리포 주장 K 중 확인 J」
- `finishing.md`:
  - L278 `<id> — <statement> (source, ⟨S<N>⟩)`
  - L284 `§1 <Goal | Non-goal>: <줄> — 출처 ⟨S<n>⟩`
  - L287 `… — S<n> · <한 줄 이유>`
  - L31–34 「숫자마다 근거 번호를 괄호에 붙인다」 `(S1 · S7 / S12)`
- `roadmap-draft/SKILL.md` L107–113 분해안 표의 「배정 번호」 칸(C · D · OQ · RC · ST · «key» · K · S) · 번호 `R0`/`P1`
- `spec-review/SKILL.md` L678 「기각한 번호 … (N18)」 목록 · L727 기타 칸에 번호를 적게 함
- `quality-pipeline/SKILL.md`:
  - L689–691 낮춘 지적 질문 본문 「L1 · L2 · L3」 · 라벨 `"<파일 이름>:<줄> (L<k>)"`
  - L681 `<unit> · NEW_REGRESSION`
- `intent-critic.md` L326 return 블록(`n` · 정체 · `reviewed_head` · `session_dir` · `answered_filtered` · `result_line` …)
- `conductor-dispatch.md` L42·L73 「AC 보고를 빠짐없이」(`AC<번호>: 구현됨 | 미룸 | 빠짐`) · `Ruling:` · `qg-review.md` L177 대상 이름 `R5 …` · `epic-conductor/SKILL.md` L123 규모 줄 `<번호 목록>` · `순서 <번호 → 번호 …>`
- `shared/docreview/scripts/docreview_ask.py` L192 질문 재료 머리 `질문 %d/%d (<id>)`
- `intent-sync/SKILL.md` L990 「<k>번 그대로 둔다」 · L1236 `<번호 · 한 줄 이유>` · L1116 degrade 줄 component · axis · status · reason · `no-state-in-phase-0`

괄호 안에만 두라는 문장: `plain-language.md` L4 · `reviewing-document.md` L41 · `conductor-dispatch.md` L52 「내부 기호는 괄호에만」 · `intent-critic.md` L248.

---

### 나머지를 찾는 git grep 식

공통 꼬리 `-- plugins shared ':!*/tests/*' ':!*CHANGELOG.md'` 를 붙입니다. 단어 경계 `\b` 는 쓰지 않았습니다.

```
# A
git grep -nE '그대로 보이|그대로 보인|그대로 싣|글자 그대로 (보|싣|옮)|verbatim|고치지 않고 (그대로|사용자)|원문은 늘|하나도 빼지 않|요약 (금지|없이)|약화' -- plugins shared ':!*/tests/*' ':!*CHANGELOG.md'
# B
git grep -nE '게이트 앞 글|앞 글에|질문 앞 글|한 줄씩|빠짐없이|하나도 빠뜨리지|접지 않|세 블록|4-block|전부를? 사용자' -- plugins shared ':!*/tests/*' ':!*CHANGELOG.md'
# C 상한 없음
git grep -nE '상한(이|을)? ?(없|두지 않)|줄이지 않|줄이거나|요약하지 않|분량에도|문장 수를 지킨' -- plugins shared ':!*/tests/*' ':!*CHANGELOG.md'
# C 묶음
git grep -nE '한두 문장|길어도 세 줄|기준 길이|ASK_WIDTH|≤10줄|최대 [0-9]|넷까지|전부 보기|낱말|괄호 안에만|괄호에만|물을 때만' -- plugins shared ':!*/tests/*' ':!*CHANGELOG.md'
# D
git grep -nE '다시 싣|다시 보이|다시 보인|같은 줄을|에도 싣|두 번 싣|한 번만 (쓴|싣)|다시 늘어놓지|경고에도 있다' -- plugins shared ':!*/tests/*' ':!*CHANGELOG.md'
# E
git grep -nE '(RC|OQ|ST|AC|S|P|L|K|N)<[a-z번호]+>|⟨S<|\(L<k>\)|N18|배정 번호|AC<번호>|질문 %d/%d' -- plugins shared ':!*/tests/*' ':!*CHANGELOG.md'
# 문구를 박아 둔 락
git grep -nE '원문은 늘 붙인다|하나도 빼지 않|하나도 빠뜨리지 않고|verbatim\|약화|줄인 사실|전부 보기|4-block' -- '*/tests/*'
```

---

```yaml
repo_claims:
  - id: RC1
    path: "shared/style/plain-language.md"
    anchor: "아래 절차가 출력 형식·원문 보존·분량을 따로 정한 자리에서는 그 절차를 따른다 … 스크립트·subagent 가 낸 원문은 고치지 않는다"
    line: 3
    claim: "쉬운 말 블록이 (1) 원문 보존과 (2) 절차가 정한 분량·꼴이 자기 규칙보다 앞선다고 정한다. 이 블록이 SKILL.md 11개에 바이트 그대로 박혀 있고, shared/tests/plain_language_block.py(test_plain_language_block.sh)가 정본과 바이트가 같은지·H1 바로 다음에 있는지를 잰다. 블록 안에는 원문 보존의 이유가 적혀 있지 않다."
    touches: []
    decides: [OQ8, OQ9, OQ2]
  - id: RC2
    path: "shared/style/plain-language.md"
    anchor: "추천이 있는 질문은 질문 창만 보고 고를 수 있게 쓴다 — 질문 위 글은 안 보일 수 있다"
    line: 6
    claim: "질문 창이 혼자 서야 한다는 규칙이 있다. 여러 자리에서 같은 내용이 앞 글과 질문 창에 두 번 실리는 구조의 근거가 이것이다(proceed-gate.md L45 의 「전문: <경로>」 줄, reviewing-document.md L30 의 질문마다 「상태」 줄)."
    touches: []
    decides: [OQ4, OQ9]
  - id: RC3
    path: "plugins/spec-distill/skills/context-build/references/steelman.md"
    anchor: "context-build 는 builder 출력을 **약화·편집하지 않는다** — verbatim 계약이다."
    line: 94
    claim: "steelman-builder 의 case_for_alternative·case_for_current 를 4-block 에 verbatim 으로 싣게 한다. 적힌 이유는 L135 「verbatim pass-through 로 무력화 방지」다. 락 둘이 이 문구를 잡는다 — test_conducting_interview_stage.sh L90, test_steelman_builder_scope.sh L49. 같은 테스트 L641-646 이 steelman.md 에 '4-block'·'막힌 결정' 낱말이 남아 있기를 양성 대조로 요구한다."
    touches: []
    decides: [OQ9, OQ2, OQ8]
  - id: RC4
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "원문은 늘 붙인다 … 선택지 설명을 옮길 때 원문의 문장을 하나도 빼지 않는다 — 번역해도 문장 수를 지킨다."
    line: 57
    claim: "하위 agent 가 돌려보낸 skill 질문은 쉬운 요약 (a) 뒤에 원문 (b) 를 늘 붙이고, 선택지 수·순서·라벨·설명 문장 수를 지키게 한다. 같은 결정이 요약과 원문으로 두 번 나간다. 적힌 이유는 「사용자가 결정하지 못하게 되는 것이 가장 큰 실패다」이고 relay-checker 가 대조한다. 락: test_conductor_dispatch_reference.sh L27·L31, test_conducting_reference.sh L123."
    touches: []
    decides: [OQ9, OQ2]
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/references/intent-critic.md"
    anchor: "결과 줄 뒤에 `$RD/intent-return.md`(3판) 를 Read 로 읽어 그대로(요약 없이) 보인다 … 부른 흐름이 읽는 계약이다."
    line: 326
    claim: "필드 약 20개(정체·reviewed_head·session_dir 등 내부 이름 포함)의 돌려주는 꼴을 사용자 화면에 요약 없이 낸다. 적힌 이유는 사람이 아니라 부른 흐름(qg-review 담당자)이 읽는 계약이라는 것이다 — 화면이 agent 사이의 통로로 쓰인다."
    touches: []
    decides: [OQ9]
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "꼬리의 `scope:` 블록을 **그대로** 보인다(요약 금지) / Then print the last synthesizer output's `scope:` block and `angles:` block verbatim"
    line: 667
    claim: "Step 4.5 가 scope 블록과 합성기 출력을 verbatim 으로 보이고, Final verdict(L1216)가 scope·angles 블록을 다시 verbatim 으로 낸다 — 한 실행에 같은 블록이 두 번 나간다. 이유는 L665 「You do not choose or edit it (V1)」과 L667 「이 판정의 대상이다」다."
    touches: []
    decides: [OQ9]
  - id: RC7
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "**질문에도 라운드에도 분량에도 상한이 없습니다.**"
    line: 231
    claim: "intent-sync 가 분량 상한이 없다고 밝히고(이유: 사용자가 루프의 시계다), compression.md L30-32 가 「상한을 두지 않는다 — 확산에도 분량에도」라고 적는다. 반대로 context-build/SKILL.md L183 은 «지금 이해»를 「한두 문장」으로 묶는다. 상한 없음과 묶음이 단계마다 다르게 적혀 있다."
    touches: []
    decides: [OQ9, OQ8]
  - id: RC8
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "공시 펜스가 낸 화면 글은 게이트 앞 글에 그대로 한 번 싣는다. 바뀐 문장은 하나도 빼지 않는다 — 화면 글을 줄이거나 고쳐 쓰지 않는다."
    line: 988
    claim: "저자 편집 diff 를 줄이지 않고 다 싣게 한다. 적힌 이유는 L931-932 「승인된 수정과 그 틈에 끼어든 수정을 가를 기계가 없으므로 가르지 않습니다」다. 락: test_framing_review_contract.sh L110·L123·L460. 기준 사본이 없으면 L998 이 seed 전문을 한 질문으로 보이게 한다."
    touches: []
    decides: [OQ9, OQ2]
  - id: RC9
    path: "plugins/spec-distill/references/proceed-gate.md"
    anchor: "이번 라운드에 실제로 일어난 **degrade 를 하나도 빠뜨리지 않고** 게이트 앞 글에 쉬운 말로 쓴다 … 질문 본문에는 결정 하나, 경고 줄 하나, 「전문: <경로>」 한 줄을 둔다."
    line: 41
    claim: "세 skill(context-build·spec-review·intent-sync)이 함께 쓰는 게이트 골격이 앞 글에 degrade 전부를, 질문에 짧은 경고 줄을 두게 한다. 적힌 이유는 L54 「degrade 된 리뷰를 감춘 게이트가 두 문서의 불일치보다 나쁘다」다. 「하나도 빠뜨리지 않고」 문구는 test_stage_prose_trim.sh L156 이 잡는다."
    touches: []
    decides: [OQ9, OQ2]
  - id: RC10
    path: "plugins/spec-distill/skills/context-build/references/finishing.md"
    anchor: "게이트를 띄우기 *전에* 확정 후보 목록을 **프로즈로** 출력합니다(목록이 길 수 있으므로 / 함께 보이는 공시 … 접지 않습니다"
    line: 275
    claim: "context-build 끝 게이트 앞에 B-0(후보·제외 한 줄씩 + 공시 다섯, 「접지 않습니다」)과 B-2(리뷰 게이트 결과·readback 요약 전문·열린 항목·경고·건너뛴 것)가 함께 나간다. 블록 수는 열이고 항목 수에는 상한이 없다. 참고 목록만 ≤10줄로 접고 「참고 전부 보기」 질문을 둔다."
    touches: []
    decides: [OQ9]
  - id: RC11
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "사용자에게 보이는 출력과 state 본문 기록이 같은 형식이다 … `줄인 사실 <N>개` … 사용자가 「전부 보기」라고 하면 그 원문을 그대로 보인다."
    line: 177
    claim: "라운드 화면이 상태 파일과 같은 꼴이라 `## R<n>`·`OQ<n>:`·`→ S<m>`·`확인 RC<n>` 같은 내부 번호가 화면에 나간다. 같은 자리가 «지금 이해»를 한두 문장으로 묶고 남는 사실은 수만 보이게 한다(락: test_distortion_devices.sh L185-186)."
    touches: []
    decides: [OQ9]
  - id: RC12
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "질문 본문은 그 묶음의 「본문」 · 「상태」 · 「덧줄」(있을 때) · 「전문」 줄을 이 순서로, 엔진이 낸 글자 그대로다 — 다시 쓰지 않는다."
    line: 30
    claim: "문서 리뷰 엔진의 질문 창에 리뷰어 summary(본문)가 글자 그대로 실린다. 줄여도 되는 예외는 L45 「줄일 때의 규칙 넷」이 정한 두 칸(고치면·그대로 두면)뿐이다. 그 두 칸의 길이는 docreview_config.py 의 ASK_WIDTH_DEFAULT=110(환경 변수, 20~500)로 묶이고, 참고 목록은 ≤10줄·cap 8 로 묶인다."
    touches: []
    decides: [OQ9, OQ2]
  - id: RC13
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "판정 줄 원문 · 공시 줄 · 거른 질문 목록은 보관 폴더의 파일로 가리킨다 … 빠진 채 돌았다는 알림 줄은 파일로 돌리지 않고 화면에 남긴다"
    line: 164
    claim: "같은 qg 결과를 지휘자 쪽에서는 맥락 머리 네 줄 + 지적 한 줄씩 + 「자세히: <경로>」로 보이고, 원문 줄은 파일로 돌린다. quality-pipeline 이 같은 결과를 verbatim 으로 보이는 꼴(RC6)과 꼴이 다르다. 다만 알림 줄·의도 줄·plain 은 이 자리에서도 글자 그대로다."
    touches: []
    decides: [OQ9]
  - id: RC14
    path: "plugins/plugin-audit/skills/plugin-audit/SKILL.md"
    anchor: "첫 줄은 리포트 둘째 줄의 상태 문장을 그대로 쓴다 … 데이터 · 원장 경로는 사용자가 물을 때만 보인다."
    line: 293
    claim: "plugin-audit 의 끝 보고는 상태 한 줄 + ⚠ 줄 + 리포트 경로 + 할 일로 묶여 있고, 긴 내용은 파일(audit.md)로 보낸다."
    touches: []
    decides: [OQ9]
  - id: RC15
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "disclosure=옮김 대조 결과 전부(일치 · 어긋남 · 확인 못 함)를 그 에픽 이름과 함께 사용자에게 보인다"
    line: 164
    claim: "처분 줄이 일치 항목까지 전부 보이게 한다. 같은 SKILL.md 에 박힌 쉬운 말 블록 L27 은 「전부 정상인 항목의 나열」을 쓰지 않는다고 적는다 — 두 문장이 함께 있다. 비슷한 처분 줄: L145 「통합 리뷰 지적 전부」, conductor-dispatch.md L42 「판정 목록 · AC 보고를 빠짐없이」."
    touches: []
    decides: [OQ9, OQ8]
  - id: RC16
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "게이트 직전 검사 넷을 돌기 **전에** 두 줄류를 사용자에게 보이고, 같은 줄을 게이트 앞 글에도 다시 싣습니다."
    line: 1234
    claim: "같은 공시를 두 번 내라는 지시가 글로 적혀 있다. 비슷한 자리: saturation.md L72(판정 한 줄을 «지금 이해»에도 실음), finishing.md L291(R1 줄을 다시 보임), spec-review/SKILL.md L676(번호 대조 줄을 「다시 싣고」)."
    touches: []
    decides: [OQ9]
  - id: RC17
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "배정 번호 — brief 에 쓸 모든 번호(확정 C · D, 열린 질문 OQ, 레포 근거 RC, steelman ST, 웹 «key», 위험 K, 발화 S)를 하나 이상의 에픽에 배정한다."
    line: 113
    claim: "사용자 승인을 받는 분해안 표(11~17칸)에 내부 번호 칸이 있다. 같은 종류: finishing.md L278·L284 의 ⟨S<N>⟩, spec-review/SKILL.md L678 의 (N18), quality-pipeline/SKILL.md L691 의 라벨 (L<k>). 쉬운 말 블록 L4 와 reviewing-document.md L41 은 번호를 괄호 안에만 두라고 적는다."
    touches: []
    decides: [OQ9]
  - id: RC18
    path: "plugins/spec-distill/references/conducting-step-5.md"
    anchor: "승인 기록 다시 보이기: 머지 명령 줄을 내기 전에 그 에픽에서 받은 승인과 담당자 세션에서 들은 사용자 말을 모아 사용자에게 다시 보인다."
    line: 10
    claim: "이미 받은 승인·사용자 말·qg 답을 머지 앞에 「전부」 다시 보이게 한다. 적힌 이유는 끝 문장 「하신 적 없는 승인이나 말이 있으면 머지하지 말고 알려 달라」다. team 형식은 human-check 출력을 「고치지 않는다」."
    touches: []
    decides: [OQ9]
  - id: RC19
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "내가 물은 것 「<질문 문구>」 · 당신이 답한 것 「<사용자가 한 말>」 · 내가 읽은 것 「<풀이 문장>」"
    line: 269
    claim: "확인 질문의 선택지 설명마다 앞서 물은 질문 문구와 사용자의 옛 발화를 다시 싣는다. qg 쪽도 같다 — intent-critic.md L247 과 qg-review.md L384 가 「전에 「<답>」 라고 답하셨는데」를 「짓거나 줄이지 않는다」 조건으로 붙인다."
    touches: []
    decides: [OQ9]
unanswered: "실제 한 번에 화면에 나간 양(줄·글자 수)은 레포가 재지 않아 정적 지시로만 가늠했다. 낱말 맞음 수(185+15)는 심볼릭 링크를 건너뛴 하한이고, 파일 쓰기 지시가 섞여 있어 화면 자리만의 정확한 수는 세지 않았다."
```
~~~~~~

## R6

### 지금 이해
조사 둘이 돌아왔다(조사 13 — 원문을 띄우거나 글이 길어지는 자리 전부 · 조사 14 — 네이티브 Claude Code 의 기본 동작). 「그대로 보인다 · 요약 금지 · 하나도 빼지 않는다」 류 지시는 307곳이다(spec-distill 234 · quality-gates 47 · shared 15 · plugin-audit 10 · project-init 1 — 테스트 · CHANGELOG 제외). 공식 문서는 기본 시스템 프롬프트의 응답 규칙 원문을 공개하지 않고, 간결함은 기본이 아니라 켜야 하는 내장 출력 스타일(Concise)이다. 이 라운드의 질문은 외부 근거 · 맹점 · 레포 주장의 처분과 열린 질문 목록의 확인이다.
조사 호출 12/60 · 이 라운드 본체 직접 1
줄인 사실 7개

- 확인 RC36 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#「**질문에도 라운드에도 분량에도 상한이 없습니다.**」 — 분량에 상한이 없다고 적은 문장이 있다(231행). compression.md 30행도 「상한을 두지 않는다」 고 적는다
- 확인 RC37 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「(요약 금지)」 — qg 가 범위 블록을 요약 없이 보이게 하고(667행) 끝 판정에서 같은 블록을 다시 verbatim 으로 낸다(1216행) — 한 실행에 두 번이다
- 확인 RC38 — 확인 — plugins/quality-gates/skills/quality-pipeline/references/intent-critic.md#「그대로(요약 없이) 보인다」 — 부른 흐름이 읽는 계약이라는 이유로 필드 스무 개쯤의 돌려주는 꼴을 화면에 낸다(326행) — 화면이 agent 사이의 통로로 쓰인다
- 확인 RC39 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#「원문은 늘 붙인다」 — 지휘자가 옮기는 질문은 쉬운 요약 뒤에 원문을 늘 붙이고 문장 수를 지키게 한다(57행). 이유는 「사용자가 결정하지 못하게 되는 것이 가장 큰 실패다」 이고 relay-checker 가 대조한다
- 확인 RC40 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#「같은 줄을 게이트 앞 글에도 다시 싣습니다」 — 같은 공시를 두 번 내라는 지시가 글로 적혀 있다(1234행). 저자 편집 화면 글은 「줄이거나 고쳐 쓰지 않는다」(988행)
- 확인 RC41 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#「사용자에게 보이는 출력과 state 본문 기록이 같은 형식이다」 — 라운드 화면이 상태 파일과 같은 꼴이라 내부 번호(RC · OQ · S)가 화면에 나간다(177행). finishing.md 는 게이트 앞 공시를 「접지 않습니다」(282행)
- 확인 RC42 — 확인 — plugins/plugin-audit/skills/plugin-audit/SKILL.md#「사용자가 물을 때만 보인다」 — 이미 줄여서 내는 자리가 있다: 끝 보고가 상태 한 줄 · 경고 · 리포트 경로 · 할 일이고 긴 내용은 파일로 보낸다(296행). 지휘자의 qg 결과 글도 원문 줄을 「보관 폴더의 파일로 가리킨다」(qg-review.md 156행)
- 조사 13 의 proceed-gate.md 「degrade 를 하나도 빠뜨리지 않고」 인용은 그 글자로 찾지 못했다 — 미확인이라 싣지 않는다
- 이 낱말들(verbatim · 하나도 빼지 않 · 줄인 사실 · 전부 보기 · 4-block 등)이 든 테스트 파일은 172개다(다른 뜻으로 쓴 것이 섞인 수)

### 다음 결정
OQ11: 조사에서 나온 위험 가운데 설계가 지켜야 할 조건으로 받아들일 것 · 추천: 넷 다
OQ12: 남은 열린 질문 넷을 설계 단계에 넘길까 · 추천: 없음 — 목록의 확인이다

### 질문
- 질문 1(header 「지킬 조건」 · 여러 개 고르기): 걷어낼 때 설계가 지켜야 할 조건으로 받아들일 것을 고르세요. 조사(맹점 조사 · 바깥 선례 · 레포 확인)에서 나온 위험 넷입니다. 고르지 않은 것은 조건으로 싣지 않고 참고로만 남깁니다. 넷 다 받기를 권합니다.
  - 「줄여 옮길 때 뜻 지키기」 — 리뷰 지적이나 하위 agent 보고를 정리해 보일 때 조건이나 선택지가 빠지지 않게 합니다. 옛 측정에서 모델이 줄여 옮긴 리뷰 질문 119개 가운데 19개가 조건을 빼거나 뜻을 바꿨습니다. 원문은 파일에 두고 화면에는 경로를 알립니다.
  - 「추천이 설득으로 기울지 않기」 — 추천하는 쪽이 쓴 설명은 맞든 틀리든 따르게 만든다는 연구가 있습니다(Bansal 2021). 추천 쪽만 좋게 쓰지 않고, 추천의 단점은 그 상황에서 실제로 걸린 것으로 쓰게 합니다.
  - 「기계가 읽는 글자 그대로」 — 스크립트가 글자로 읽는 선택지 이름과 기록 줄(「spec 승인」 · 「계획 검토」 등)은 용어를 바꾸거나 글을 줄일 때도 건드리지 않습니다. 다른 레포에 이미 쌓인 기록을 읽지 못하게 되기 때문입니다.
  - 「정리가 조각 나열이 되지 않기」 — 정리된 글이 짧은 항목만 늘어놓는 꼴로 흐르면 이유와 결과의 연결이 끊깁니다. 이유를 설명하는 자리는 문장으로 잇게 합니다.
- 질문 2(header 「열린 질문」): 아래 넷을 열린 질문으로 설계 단계에 넘길까요? ① 자리마다 무엇을 남기고 지울지(표로 만들어 승인받음) ② 고를 근거를 질문 글과 옆 칸 가운데 어디에 실을지 ③ 나아졌는지를 무엇으로 확인할지 ④ 어느 규칙이 네이티브 Claude Code 와 겹치는지 대조(공식 문서가 기본 규칙을 공개하지 않아 실제로 돌려 봐야 함).
  - 「이대로 넘긴다」 — 넷을 열린 질문으로 적고 조사 단계를 마무리합니다.
  - 「지금 더 정할 것이 있다」 — 넘기기 전에 여기서 정하고 싶은 것이 있으면 고르고 기타 칸에 적어 주세요.

### 답
→ S19 (질문 1 — 넷 모두 고름: 줄여 옮길 때 뜻 지키기 · 추천이 설득으로 기울지 않기 · 기계가 읽는 글자 그대로 · 정리가 조각 나열이 되지 않기)
→ S20 (질문 2 — 「이대로 넘긴다」 고름)

### 조사 16 — orchestrator · R6 · 묶음 10

- 확인 RC43 — 확인 — plugins/spec-distill/scripts/human_lines.py#`RECOMMENDED_TAILS = ("(권장)", "(Recommended)")` — 답 라벨을 글자로 읽는 스크립트는 두 꼬리를 다 뗀다. relay-checker 도 두 꼬리를 뗀 라벨로 대조한다(agents/relay-checker.md 33행). seed_edit_screen.py 는 「 (권장)」 꼬리를 스스로 붙이는 스크립트다(326 · 340행) — 추천 표시 규칙을 지워도 이 스크립트가 붙이는 꼬리는 남는다
- 확인 RC44 — 확인 — tools/plain-language/measure_output.py#「사람에게 보이는 글의 양을 고정한 세션 기록 목록에서 잰다」 — 턴당 보이는 글의 중앙값과 p90, 상태 줄로 시작하는 질문 수, 여러 질문을 묶은 호출 수를 세션 기록에서 내는 도구가 레포에 이미 있다. 글자가 있는지가 아니라 양을 잰다
- 본체 관찰(레포 주장 · 웹 주장 아님) — preview 칸: 이 세션(Claude Code 2.1.332 · 터미널)에서 R1 의 단일 선택 질문 둘에 preview 를 실었고 답이 「selected preview: …」 와 함께 돌아왔다. 터미널에서 그려지고 고른 선택지의 preview 가 답에 실린다. 공식 문서의 「기본은 없음」 은 Agent SDK 의 previewFormat 설정 이야기다
- 본체 관찰(레포 주장 · 웹 주장 아님) — `claude doctor --help`(2.1.332)에는 prompt-audit 가 없다. 세션 안 `/doctor` 는 CLI 로 확인할 수 없어 확인 못 함이다
- 본체 관찰(레포 주장 · 웹 주장 아님) — 이 세션의 시스템 프롬프트가 응답 글에 대해 시키는 것(한 세션의 관찰이고 판 · 설정에 따라 다를 수 있다): 화면 글은 GitHub 꼴 마크다운으로 그려진다 · 결과를 있는 그대로 보고한다(실패는 실패로, 건너뛴 걸음은 건너뛰었다고, 끝난 것은 에두르지 않고) · 고를 것이 있으면 망라하지 말고 추천을 낸다 · 묻지 않은 계획 · 분석 문서를 만들지 않는다 · 코드는 파일:줄 로 가리킨다. 다음은 들어 있지 않았다: 첫 줄에 상태 – 끝에 할 일 순서(공통 지침 5번 조항) · 내부 번호를 괄호에 두기와 지어낸 말(4번) · 제목 · 목록 · 굵은 글씨(7번) · 「이상 없음」 한 줄과 진행 설명 금지(8번 — 「결과를 있는 그대로」 만 겹친다) · 스크립트 줄을 그대로 쓰기(9번) · 대화 언어로 쓰기(10번). 6번 조항 가운데 질문 도구 정의에 없는 것: 추천이 여럿이면 모두 표시 · 질문 없는 권고의 대가 한 구절 · 한국어 꼬리

### 조사 17 — orchestrator · R6 · 묶음 11

- 확인 RC45 — 확인 — docs/superpowers/interview/2026-10-27-askquestion-recommendation-interview.md#「Claude Code 질문 도구 설명문 — 추천은 첫 자리 + 라벨 끝 「(Recommended)」」 — 2026-10-27 에 추출본으로 확인한 도구 설명과 2026-11-29 이 세션(2.1.332)의 도구 정의가 같은 내용이다. 한 달 사이 이 문구는 바뀌지 않았다
- 확인 RC46 — 확인 — plugins/spec-distill/dependencies.md#「확인한 판 — Claude Code 2.1.296 – 2.1.327.」 — Claude Code 판은 dependencies.md 에 기록만 되고, 그 값을 읽어 무엇을 하는 스크립트는 없다(scripts · shared/entry 에서 0건). 판이 바뀐 것을 알아채는 장치는 지금 없다
- 확인 RC47 — 확인 — docs/superpowers/specs/2026-10-08-plain-language-output-design.md#「턴당 보이는 글 중앙값 1,075자(p90 5,770)」 — 화면 글의 양에 대한 기준선이 설계문서에 적혀 있다. 그때 쓴 세션 기록 목록은 레포에 없다
- 본체 관찰(레포 주장 · 웹 주장 아님) — 옮긴 질문(relay) 규칙과 스크립트 어디에도 질문 도구의 preview 칸을 다루는 문장이 없다(plugins · shared 에서 0건)
- 웹 — https://code.claude.com/docs/en/memory — 「`/doctor prompt-audit` requires Claude Code v2.1.283 or later.」 · 「By default, the audit covers your CLAUDE.md, CLAUDE.local.md, and AGENTS.md files, plus the rules, skills, commands, subagents, and output styles under `.claude/` and `~/.claude/`. To audit one file or directory instead, pass its path」 · 「looks for problems such as instructions written for older models, references to files or commands that don't exist, and files that contradict each other.」 (1차 · 확인 2026-11-29) [→ OQ8]
- 웹 — https://code.claude.com/docs/en/commands — 「`/doctor [prompt-audit [path]]` | **Skill.** Run a setup checkup …」 · 「The `prompt-audit` subcommand requires Claude Code v2.1.283 or later.」 (1차 · 확인 2026-11-29) [→ OQ8]

## R7

### 지금 이해
포화 판정이 두 번 모두 「아직」이었다(빈 곳 4개 · 5개). 본체가 빈 곳을 직접 확인했다(조사 16 · 17): /doctor prompt-audit 는 2.1.283 부터 있고 skill 폴더를 지정해 돌릴 수 있다 · 질문 도구의 추천 문구는 2026-10-27 기록과 지금이 같다 · Claude Code 판을 읽는 소비자가 없다 · 화면 글의 기준선(턴당 중앙값 1,075자)이 2026-10-08 설계문서에 있다. 큰 방향을 뒤집는 것은 나오지 않았다.
[spec-distill] 포화 판정 2/5: 아직 — 빈 곳 5개, 다음: 2026-10-28 이 적은 도구 설명과 지금 관찰의 대조 · 조사 호출 12/60
조사 호출 12/60 · 이 라운드 본체 직접 2

### 다음 결정
OQ14: 조사를 여기서 끝낼까 · 추천: 여기서 끝낸다

### 질문
조사를 여기서 끝낼까요? 충분한지 보는 판정이 두 번 모두 「아직」이었습니다. 이유는 확인할 때마다 세부가 하나씩 더 드러나서이고, 큰 방향을 뒤집는 것은 나오지 않았습니다. 남은 것은 설계가 실제로 돌려 봐야 아는 것들입니다.
- 「여기서 끝낸다 (권장)」 — 조사를 마치고 일을 나눌지 정하는 단계로 갑니다. 남은 세부는 열린 질문으로 적어 설계에 넘깁니다. 내주는 것: 판정이 「충분하다」를 낸 것이 아니라 사용자 판단으로 끝낸 것으로 기록됩니다.
- 「한 번 더 판정받는다」 — 방금 채운 것까지 넣어 판정을 한 번 더 받습니다(다섯 번 가운데 세 번째). 또 「아직」이면 짚인 곳을 다시 조사합니다.

### 답
→ S21 (「여기서 끝낸다 (권장)」 고름)

## R8

### 지금 이해
조사를 마쳤다(S21). 끝맺음의 분해 판단이다 — 따로 승인할 수 있는 묶음 7(선택지 설명과 추천 표시 · 원문 그대로 보이기와 화면 글 줄이기 · 공통 지침의 자리와 본문 · 표준 용어 · 정리된 글 · 고를 근거를 싣는 질문의 꼴 · 나아졌는지 확인하는 수단), 파일 영역 7(플러그인 넷 · shared · tools · 규칙 문서), 사용자 원문 갈래 7. 권고: 나누는 게 좋아 보인다 — 묶음마다 걸리는 파일과 테스트가 수십에서 수백이다.
조사 호출 12/60 · 이 라운드 본체 직접 0

### 다음 결정
분해 판단 · 추천: 나눈다

### 질문
이 일을 어떻게 진행할까요? 따로 승인할 수 있는 묶음이 7개, 걸리는 파일 영역이 7곳(플러그인 넷 · shared · tools · 규칙 문서), 말씀하신 일의 갈래가 7개입니다.
- 「나눈다 — 확정 뒤 로드맵 잡기로 (권장)」 — 지금까지 정한 것을 결과물 하나로 확정해 커밋한 뒤, 다음 단계(로드맵 잡기)에서 묶음마다 에픽으로 나눠 순서를 정하고 하나씩 승인합니다. 내주는 것: 로드맵과 에픽 파일이 생기고, 묶음끼리 같은 파일을 건드려 순서를 잘 잡아야 합니다.
- 「spec 하나로」 — 결과물 하나를 설계 하나로 바로 넘깁니다. 일곱 묶음이 한 설계에 들어가 승인할 표와 검토할 변경이 매우 커집니다.

### 답
→ S22 (「나눈다 — 확정 뒤 로드맵 잡기로 (권장)」 고름)

## audit §2 대기 줄

- 포화 판정 1: 아직 — 빈 곳 4개
- 포화 판정 2: 아직 — 빈 곳 5개
- 사용자 종료(@S21) — 마지막 판정 아직

## 반대 논거 기록 대기

#### ST1 — 얻음 · 내줌 모양 의무와 검사 삭제

- dispatch 입력: goal = S1 의 두 문장(「얻음 잃음에 대한 내용이 너무 자명한게 나오는 경우가 많음 …」 · 「… 선택지를 보여줘도 내가 선택을 해줄 수 있는 근거로는 아쉬워」) · 전제 P1(틀에 맞추느라 자명해진다 — orchestrator 도출) · P2(모델이 그 자리에서 쓰면 더 쓸모 있다 — S1) · P3(잃는 것이 없는 선택지에 내줌을 채우게 하면 말이 틀어진다 — S1) · P4(추천 쪽 단점은 지침 한 줄로 적힌다 — orchestrator 도출) · P5(설명에는 뜻과 방향이 들어가야 한다 — S1) · 제약 = S1 전량
- trigger: landscape 모순(IPDAS 의 균형 있는 제시 대 「쓸모 있을 때만」) · 기존 사용자 결정과의 충돌(2026-11-15 D1.1 · D2.6 · D2.10)
- builder 출력 verbatim: 위 「### 조사 10 — steelman-builder · R1 · 묶음 4」 블록의 전문
- 게이트-전 확인
  - 리포 주장 RC1(steelman.md 92행) — 확인 · RC2(seed_edit_screen.py KEEP_TAIL) — 확인 · RC3(plain-language.md 6행) — 확인 · RC4(docreview_ask.py 고정 설명) — 확인 · RC5(ask_recommendation.py descriptions · ask-sites 40행) — 확인 · RC6(11-15 설계 43 · 148 · 289행) — 확인 · RC7(11-15 설계 139 · 79 · 51행) — 확인 · RC8(tools/plain-language/README.md 8행) — 확인 · RC9(11-15 설계 49행) — 확인 · RC10(11-15 설계 138행) — 확인
  - 부착 주장: 질문 도구 공식 문서 → P5 확인 · Microsoft Win32 → P3 확인 · Tam 2024 → P1 · P2 확인(JSON · XML 대상이라 외삽이다) · Anthropic 프롬프트 지침 → P1 · P2 확인 · Bansal 2021 → P4 · P5 확인 · IPDAS 5.0 → P3 확인 못 함(PDF 를 읽지 못했다)
  - 전제 충돌(hits) 0건 — 재검토 사유 없음
  - 근거 8 중 부착 5 · 리포 주장 10 중 확인 10
- 사용자 선택 S9: 보완. 버림(builder refined_drops): 추천 쪽에는 「단점이 있으면」 한 줄만 두고 나머지 균형을 「쓸모 있을 때만」에 맡기는 문면, 그리고 재측정 기준의 「추천 있는 질문의 얻음 · 내줌 비율」 항목

## 위험 줄 대기

- 위험 — 실패 양식: 리뷰 지적이나 하위 agent 보고를 줄여 옮기다 조건이나 선택지가 빠진다 — 2026-11-15 설계의 측정에서 모델이 줄여 옮긴 리뷰 결정 질문 119개 가운데 19개가 조건을 빼거나 뜻을 바꿨다(RC33). 사용자 처분 S19: 설계 조건으로 받아들임
- 위험 — 숨은 가정: 추천하는 쪽이 쓴 설명은 맞든 틀리든 추천을 따를 확률을 올린다 — Bansal 2021 과 2026-11-15 설계의 「추천 쪽에만 설득 문장이 붙지 않게」(RC34). 사용자 처분 S9 · S19: 추천 쪽만 좋게 쓰지 않는다는 문장으로 받음
- 위험 — 실패 양식: 용어를 바꾸거나 글을 줄이는 일이 스크립트가 글자로 읽는 선택지 이름 · 기록 줄에 닿으면 다른 레포에 쌓인 기록을 읽지 못한다 — human_lines.py 의 글자 일치(RC30). 사용자 처분 S14 · S19: 건드리지 않는다
- 위험 — 실패 양식: 정리된 글이 짧은 조각 나열로 흐르면 이유와 결과의 연결이 끊긴다 — NN/g 와 Anthropic 프롬프트 지침. 사용자 처분 S19: 설계 조건으로 받아들임
- 위험 — 숨은 가정: 고정 문구를 「시스템이 하는 일을 적은 설명」으로 분류해 남기면 계기가 된 steelman 질문의 문장이 그대로 살아남는다 — steelman.md 의 네 설명(RC15). 사용자 처분 S9: 그때의 대안과 버려질 전제를 담아 쓰게 한다
- 위험 — 숨은 가정: 얻음 칸은 추천의 이유를 질문 창 안에 싣던 자리였다 — 지우면 「고를 근거」가 같은 칸을 다른 이름으로 되살릴 수 있다(RC35). 열린 질문으로 설계에 넘김(S20)
- 위험 — 실패 양식: 사전 검사 줄의 명령이 실패하면 skill 전체가 실리지 않는다는 보고가 있다(2차 자료 · 확인 못 함) — 지금 사전 검사 스크립트는 종료 코드를 늘 0 으로 내게 설계돼 있다(RC5). 지침을 얹어도 이 성질을 지켜야 한다
- 위험 — 실패 양식: 추천 쪽 단점을 모델이 「없음」으로 판정해 빠뜨리고, 글자 비율을 재던 도구를 지우면 되돌아왔는지 잴 길도 사라진다(RC20 · RC32). 열린 질문으로 설계에 넘김(S20)
- 위험 — 숨은 가정: 네이티브 Claude Code 가 이미 한다는 것을 공식 문서로는 확인할 수 없다 — 기본 응답 규칙 원문이 비공개이고 간결함은 기본이 아니라 켜야 하는 내장 스타일이다(조사 14). 열린 질문으로 설계에 넘김(S20)

## 분해안

| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 공통 지침의 자리 | 묶음 | 공통 지침을 원본 파일 하나에 두고 SKILL.md 의 사전 검사 줄이 불러오게 해, 뒤 에픽이 지침을 한 파일에서 고치게 한다 | 한다: 원본 파일 하나를 사전 검사 줄이 불러오게 하기, SKILL.md 11곳의 사본과 사본이 같은지 보는 검사 걷기, 사전 검사 줄이 없는 reviewing-brief 다루기, 사전 검사 스크립트가 종료 코드를 늘 0 으로 내는 성질 지키기, 압축 뒤에도 지침이 남는지 확인하기, 셸 실행을 꺼 둔 환경에서는 지침이 실리지 않는다는 것을 README 전제 조건에 밝히기, devbrew skill 을 쓰지 않는 대화까지 닿게 할지 다시 보기 / 안 한다: 지침 문장의 내용 고치기(뒤 에픽이 한다), 출력 스타일 강제, 플러그인 루트의 CLAUDE.md 에 담기 | 없음 | feature/guideline-single-source | shared/style/, shared/entry/, plugins/spec-distill/skills/, plugins/quality-gates/skills/, plugins/plugin-audit/skills/, plugins/project-init/skills/, plugins/spec-distill/scripts/entry_preflight.py, plugins/quality-gates/scripts/entry_preflight.py, plugins/plugin-audit/scripts/entry_preflight.py, plugins/project-init/scripts/entry_preflight.py, shared/tests/plain_language_block.py, shared/tests/test_plain_language_block.sh, shared/tests/test_entry_preflight.sh, plugins/spec-distill/README.md, plugins/quality-gates/README.md, plugins/plugin-audit/README.md, plugins/project-init/README.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/plugin-audit/CHANGELOG.md, plugins/plugin-audit/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md, plugins/project-init/.claude-plugin/plugin.json | C1 · C2 · C16 · D6 · D13 · D14 · D15 · OQ1 · OQ10 · OQ11 · OQ12 · OQ14 · OQ15 · RC2 · RC4 · RC5 · RC6 · RC7 · RC9 · K8 · K10 · S1 · S2 · S17 · S19 · S20 · S21 · S22 · S23 · S27 · S30 · «cc-context-window» · «cc-hooks-guide» · «cc-output-styles» · «cc-plugins-reference» · «cc-skills» · «cc-sub-agents» | 없음 | 공통 지침 원본 파일 하나와 그것을 싣는 사전 검사 줄 — 뒤 에픽은 그 파일만 고친다 |
| E2 | 선택지 설명과 추천 표시 | 묶음 | 선택지 설명을 틀에 맞추게 하던 의무 · 표시 규칙 · 검사를 걷어, 모델이 그 자리에서 선택지의 뜻과 고르면 일어날 일을 쓰게 한다 | 한다: 얻음 · 내줌 꼴 의무와 그 검사 지우기, 추천 표시 규칙 · 질문 자리 목록 · 검사 · 추천을 표시하게 하는 문장 · 꼬리를 떼어 읽으라는 문장 지우기, 추천 쪽만 좋게 쓰지 않는다는 문장 넣기, skill 글에 박힌 선택지 설명 149개 가운데 남길 것의 기준(시스템이 하는 일을 적은 설명 · 다음 단계가 읽는 라벨 · 이 질문에서는 권하지 않는다는 문장 23자리)을 설계에 적고 그 기준대로 걷기, 지울 테스트는 레포 테스트 기준대로 표를 보여 승인받기, 질문 글을 짓는 스크립트 둘 고치기, steelman 질문의 설명을 그때의 내용으로 쓰게 하기, 측정 기준의 글자 비율 항목 지우기, 바뀐 질문 미리 보이기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: 고를 근거를 싣는 자리 정하기(E3), 스크립트가 글자로 읽는 라벨과 기록 줄 바꾸기, 걷어낸 자리에 새 검사 · 고정 문구 · 표를 넣어 모델의 말을 잡기 | E1 | feature/choice-description-cleanup | shared/style/plain-language.md, shared/docreview/scripts/docreview_ask.py, plugins/spec-distill/scripts/seed_edit_screen.py, plugins/spec-distill/skills/, plugins/quality-gates/skills/, plugins/plugin-audit/skills/, plugins/project-init/skills/, plugins/spec-distill/references/, plugins/spec-distill/agents/relay-checker.md, tools/plain-language/, shared/tests/, plugins/spec-distill/tests/, plugins/quality-gates/tests/, plugins/plugin-audit/tests/, plugins/project-init/tests/, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/plugin-audit/CHANGELOG.md, plugins/plugin-audit/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md, plugins/project-init/.claude-plugin/plugin.json | C1 · C3 · C5 · C16 · D7 · D10 · D11 · D13 · D14 · D17 · D19 · D20 · D22 · OQ2 · OQ5 · OQ10 · OQ11 · OQ13 · RC1 · RC10 · RC11 · RC12 · RC13 · RC14 · RC15 · RC16 · RC18 · RC19 · RC24 · RC30 · RC32 · RC34 · RC43 · RC45 · RC46 · K1 · K2 · K4 · K6 · K9 · K11 · K12 · ST1 · S1 · S3 · S6 · S7 · S9 · S17 · S19 · S24 · S26 · S29 · «anthropic-prompting» · «bansal-2021» · «cc-user-input» · «codex-request-user-input» · «govuk-radios» · «ms-win32-radio» · «tam-2024» | E1 의 공통 지침 원본 파일 | 선택지 설명 문장(뜻과 고르면 일어날 일 · 추천 쪽만 좋게 쓰지 않는다)과 남길 것의 기준 — E3 가 그 위에 근거를 싣는 자리를 정한다 |
| E3 | 공통 글쓰기 규칙 걷기 | 묶음 | 모델이 사용자에게 말하는 방식을 플러그인이 정하지 않고 Claude Code 기본 지침에 맡기도록, 공통 글쓰기 규칙과 그것을 싣는 장치를 걷는다 | 한다: 공통 글쓰기 규칙 파일(「사람에게 쓰는 글」)을 걷기 — 남길 줄이 있는지(이 레포 안쪽 번호와 용어를 풀어 쓴다는 한 줄이 후보)는 설계에서 사용자가 정한다, 사전 검사 스크립트에서 그 파일을 싣는 부분만 떼기(시작 검사 줄과 꺼 둔 기능 알림은 그대로 둔다), 그 규칙을 가리키는 문장과 그 규칙을 글자로 무는 테스트 걷기, CLAUDE.md 와 플러그인 작성 안내에서 「공통 지침을 따르라 · 불러오라」 는 규칙을 걷고 새 방향을 한 줄로 적기(화면 글 지시 · 고정 문구 · 그것을 무는 테스트를 새로 더하지 않는다), README 의 전제 조건 문장 고치기 / 안 한다: 걷어낸 자리에 새 지침 문장이나 장치 넣기, 고를 근거를 싣는 자리를 정하는 지침 만들기(2026-12-09 에 접었다), skill 본문의 화면 글 지시 걷기(E4 · E8 – E11) | E2, E5 | feature/drop-writing-guideline | shared/style/, shared/entry/, plugins/spec-distill/scripts/entry_preflight.py, plugins/quality-gates/scripts/entry_preflight.py, plugins/project-init/scripts/entry_preflight.py, plugins/spec-distill/references/plain-language.md, plugins/quality-gates/references/plain-language.md, plugins/project-init/references/plain-language.md, plugins/spec-distill/skills/, plugins/quality-gates/skills/, plugins/quality-gates/references/, plugins/project-init/skills/, shared/tests/, CLAUDE.md, docs/plugin-authoring.md, plugins/spec-distill/README.md, plugins/quality-gates/README.md, plugins/project-init/README.md, docs/removed-tests.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md, plugins/project-init/.claude-plugin/plugin.json | C3 · C4 · C16 · D13 · D14 · D17 · OQ4 · OQ10 · OQ11 · RC33 · RC35 · RC39 · K1 · K3 · K5 · S1 · S17 · S19 · «bansal-2021» · «cc-user-input» · «ipdas-5» · «ms-win32-radio» | E1 의 공통 지침 원본 파일과 사전 검사 줄, E5 가 머지된 뒤의 그 파일 | 공통 글쓰기 규칙을 싣지 않는 사전 검사 줄과 CLAUDE.md 의 방향 한 줄 — 뒤 에픽은 그 방향대로 skill 본문을 걷는다 |
| E4 | 원문 그대로 보이기와 화면 글 줄이기 | 묶음 | 화면에는 결정에 필요한 것만 정리해 보이고 원문과 기록은 파일에 두게 한다 | 한다: 옛 모델용 지침을 짚는 네이티브 점검을 skill 폴더에 먼저 돌려 보기, 「그대로 보인다 · 요약 금지 · 하나도 빼지 않는다」 류 지시 307곳에서 남길 것의 기준(사용자의 말을 기록 파일에 남기는 것 · 스크립트가 글자로 읽는 줄 · 꼭 드러내야 하는 짧은 알림)을 설계에 적고 그 기준대로 걷기, 같은 글을 두 번 내라는 지시 · 분량에 상한이 없다는 문장 · 화면과 상태 파일이 같은 꼴인 자리 · 화면을 agent 사이의 통로로 쓰는 자리 고치기, 네이티브 Claude Code 와 겹치는 규칙 대조하기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: 사용자의 말을 기록 파일에 남기는 것 · 스크립트가 글자로 읽는 줄 · 레포 규칙이 꼭 드러내라고 정한 짧은 알림 걷기, 걷어낸 자리에 새 장치나 표를 넣어 모델의 말을 잡기 | E1, E2 | feature/screen-text-reduce | shared/style/plain-language.md, shared/docreview/references/, plugins/spec-distill/skills/, plugins/quality-gates/skills/, plugins/plugin-audit/skills/, plugins/project-init/skills/, plugins/spec-distill/references/, plugins/spec-distill/agents/, plugins/spec-distill/templates/, plugins/quality-gates/agents/, plugins/quality-gates/references/, plugins/plugin-audit/agents/, shared/tests/, plugins/spec-distill/tests/, plugins/quality-gates/tests/, plugins/plugin-audit/tests/, plugins/project-init/tests/, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/plugin-audit/CHANGELOG.md, plugins/plugin-audit/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md, plugins/project-init/.claude-plugin/plugin.json, plugins/spec-distill/README.md, docs/removed-tests.md, plugins/spec-distill/scripts/ | C1 · C16 · D10 · D12 · D13 · D14 · D18 · D22 · OQ2 · OQ8 · OQ9 · OQ10 · OQ11 · RC1 · RC24 · RC33 · RC36 · RC37 · RC38 · RC39 · RC40 · RC41 · RC42 · K4 · K5 · S1 · S6 · S7 · S8 · S10 · S11 · S12 · S13 · S14 · S15 · S16 · S17 · S18 · S19 · S25 · S29 · «anthropic-prompting» · «anthropic-skill-best-practices» · «cc-memory» · «cc-output-styles» | E1 의 공통 지침 원본 파일 | 화면에 보일 것과 파일에 둘 것을 가르는 기준, 네이티브 점검 결과 — E6 · E7 이 읽는다 |
| E5 | 정리된 글 | 묶음 | 사람에게 보이는 글이 산문보다 정리된 글로 쓰이게 한다 | 한다: 공통 지침에 정리된 글 문장 넣기(이유를 설명하는 자리는 문장으로 잇는다 포함), seed 의 「다시 검증할 것」 문단을 한 줄에 한 항목으로 쓰게 지침과 템플릿 고치기 / 안 한다: 어떤 칸이 있어야 한다는 검사 두기, seed 문법 열기와 seed 스크립트 고치기, brief 를 쓰는 지침과 템플릿 고치기, 스크립트가 글자로 읽는 것 바꾸기 | E1 | feature/structured-text-guideline | shared/style/plain-language.md, plugins/spec-distill/scripts/check_seed.py, plugins/spec-distill/scripts/seed_body.py, plugins/spec-distill/scripts/seed_provenance.py, plugins/spec-distill/scripts/seed_edit_screen.py, plugins/spec-distill/scripts/build_seed_inline_blob.py, plugins/spec-distill/templates/, plugins/spec-distill/skills/intent-sync/, plugins/spec-distill/skills/context-build/, plugins/spec-distill/references/compression.md, plugins/spec-distill/tests/, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/plugin-audit/CHANGELOG.md, plugins/plugin-audit/.claude-plugin/plugin.json, plugins/project-init/CHANGELOG.md, plugins/project-init/.claude-plugin/plugin.json | C16 · D9 · D13 · D14 · D21 · OQ6 · OQ10 · OQ11 · RC21 · RC22 · RC29 · K7 · S1 · S4 · S8 · S17 · S19 · S28 · «anthropic-prompting» · «nng-bulleted-lists» | E1 의 공통 지침 원본 파일 | 정리된 글 문장 |
| E6 | 문서에 남은 레포 말투 걷기 | 묶음 | skill 과 참고 문서에 남은 이 레포만의 낱말과 말투를 걷어, 모델이 그 말투를 따라 하지 않게 한다 | 한다: E3 · E4 · E8 – E11 이 걷고 남은 문서에서 지어낸 낱말(원장 · 공시 · 기계 상태 · 냉독 등)과 이 레포만의 말투를 공식 이름이나 평범한 말로 바꾸기 — 바꿀 말은 설계에서 보이고 사용자가 확인한다, 플러그인이 다른 레포에서 사용자에게 내는 글(스크립트가 화면에 내는 줄 포함)의 지어낸 낱말을 같은 기준으로 한 번 바꾸기, 장단점을 장단점(또는 트레이드오프)으로 부르기, 문서 문장을 글자로 무는 테스트를 그 문장과 함께 정리하기, 있는 레포 규칙 가운데 네이티브 Claude Code 와 겹치는 것 찾기(E4 가 넘긴 일) / 안 한다: 새 문장 · 규칙 · 용어 기준을 문서나 공통 지침에 더하기(2026-12-09 에 접었다 — 걷어내는 일이고 덧붙이는 일이 아니다), 낱말집 · 용어집 · 낱말 표를 플러그인에 두어 모델의 말을 잡기, 용어를 강제하는 검사 만들기, 스크립트가 글자로 읽는 선택지 이름과 기록 줄 바꾸기 | E2, E3, E4, E5, E8, E9, E10, E11 | feature/standard-terms | plugins/, shared/, tools/, CLAUDE.md, docs/plugin-authoring.md, docs/philosophy/, docs/testing.md, docs/git-workflow/ | C2 · C5 · C16 · D8 · D13 · D14 · OQ3 · OQ10 · OQ11 · RC23 · RC25 · RC26 · RC27 · RC28 · RC30 · K6 · S1 · S5 · S8 · S17 · S19 · S24 · «cc-glossary-ko» · «google-jargon» · «k8s-ko-localization» · «ms-technical-terms» | E3 · E4 · E8 – E11 이 걷어내고 남긴 글과 E4 의 기준 | 말투를 걷은 문서 — E7 이 확인할 때 쓴다 |
| E7 | 나아졌는지 확인하는 수단 | 묶음 | 바뀐 뒤 화면 글과 선택지 설명이 실제로 나아졌는지 잰다 | 한다: 확인 수단 정하기(걷은 뒤 실제 질문과 보고를 뽑아 사용자가 보기 · 화면 글의 양 재기 · skill 없이 대표 과제를 돌려 보기가 후보), 기준선과 견줄 세션 기록 목록 정하기, 남기기로 한 알림(실패 · 빠진 검사 · 경고)이 걷은 뒤에도 나오는지 보기, 추천 쪽 단점이 빠지는지 보는 길 정하기, 공통 글쓰기 규칙을 재던 측정 도구 가운데 쓸모가 없어진 것 정리하기, 바뀐 뒤 다시 재서 결과 남기기, 앞 에픽의 설계문서 미룸 표가 넘긴 손 확인과 테스트 정리 받기(걷은 뒤 실제 화면에서 볼 것 — E3 의 넷 · E4 의 셋 · E5 의 하나, E2 가 넘긴 테스트 단언 둘, 나머지 skill 폴더에 네이티브 점검 돌려 보기) / 안 한다: 글자가 있는지만 세는 검사 되살리기 | E2, E3, E4, E5, E6, E8, E9, E10, E11 | feature/output-improvement-check | tools/plain-language/, shared/tests/test_window_phrases.sh, plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh, plugins/spec-distill/tests/test_ledger_wiring.sh, plugins/spec-distill/tests/test_finish_pr_merge.sh, plugins/spec-distill/tests/test_epic_conductor_skill.sh, docs/removed-tests.md | C1 · C3 · C16 · D13 · D14 · OQ7 · OQ10 · OQ11 · RC20 · RC32 · RC44 · RC47 · K9 · S1 · S9 · S17 · S19 · «anthropic-skill-best-practices» | E3 – E6 · E8 – E11 이 걷어낸 뒤의 글 | 없음 |
| E8 | 지휘 문서의 화면 글 지시 걷기 | 묶음 | 지휘 절차 문서가 지휘자의 질문 · 보고 · 옮긴 질문의 글자와 모양을 정하지 않게 한다 | 한다: 지휘 skill 과 지휘 절차 참고 문서에서 E4 가 걷고 남은 화면 글 지시(미리 적어 둔 질문 문장과 선택지 설명 · 리뷰 결과 글의 틀 · 「첫 줄에 · 앞머리에」 같은 형식 지시 · 멈출 때 내는 고정 문장)를 걷기 — 무엇을 언제 묻고 알리는지는 남기고 글자만 뗀다, 남길 것의 기준(보안과 동의에 닿는 질문 · 스크립트가 글자로 읽는 이름과 줄 · 실패와 경고를 빠뜨리지 않는 것 · 무엇을 언제 묻고 알리는지)을 설계에 적고 자리마다 가르기, 조사에서 가르지 못한 자리(옮긴 질문을 원문과 대조하는 agent · agent 수와 모델 등급과 판 차이를 알리는 줄 등)는 실제 문장을 보이고 사용자가 정하기, 걷는 문장을 글자로 무는 테스트는 표를 보여 승인받고 정리하기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: 걷어낸 자리에 새 문장 · 틀 · 검사를 넣기, 스크립트가 글자로 읽는 이름과 줄 바꾸기, 동작(무엇을 언제 하는가) 바꾸기 | E3, E4 | feature/conductor-text-strip | plugins/spec-distill/skills/epic-conductor/, plugins/spec-distill/references/, plugins/spec-distill/agents/, plugins/spec-distill/templates/team/, plugins/spec-distill/scripts/, plugins/spec-distill/tests/, shared/tests/, docs/removed-tests.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/spec-distill/README.md, plugins/quality-gates/tests/test_agent_model_mutation.sh, docs/plugin-authoring.md | C1 · C16 · D10 · D11 · D12 · D13 · D14 · D17 · D18 · D19 · D20 · D22 · OQ2 · OQ9 · OQ10 · OQ11 · RC1 · RC24 · RC33 · RC39 · K1 · K4 · K5 · S1 · S3 · S6 · S7 · S8 · S13 · S14 · S17 · S19 · S25 · S26 · S29 | E3 의 방향 한 줄과 E4 의 남길 것 기준, 전수 조사 결과(docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/ 의 a1 · a6 · a7 · a9) · E4 를 합친 트리로 2026-12-21 에 다시 센 결과(docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/refresh-2026-12-21/E8.md) | 화면 글 지시를 걷은 지휘 문서 — E6 · E7 이 읽는다 |
| E9 | 앞단 skill 의 화면 글 지시 걷기 | 묶음 | intent-sync · context-build · reviewing-brief 가 질문과 안내의 글자와 모양을 정하지 않게 한다 | 한다: intent-sync · context-build · reviewing-brief skill 과 그 참고 문서 · 템플릿에서 E4 가 걷고 남은 화면 글 지시(질문 라운드와 게이트의 고정 질문 · 게이트 앞 글의 틀 · steelman 질문의 고정 순서와 표시 · 실패 때 내는 고정 문장)를 걷기 — 무엇을 언제 묻고 알리는지는 남기고 글자만 뗀다, 남길 것의 기준(보안과 동의에 닿는 질문 · 스크립트가 글자로 읽는 이름과 줄 · 실패와 경고를 빠뜨리지 않는 것 · 무엇을 언제 묻고 알리는지)을 설계에 적고 자리마다 가르기, 조사에서 가르지 못한 자리(seed 를 산문 문단으로만 쓰게 하는 검사 · 모델이 자기 편집을 스스로 승인하지 않게 하는 질문 · steelman 출력을 그대로 보이는 약속 · 다음 세션에 붙여 넣는 명령 줄 등)는 실제 문장을 보이고 사용자가 정하기, 걷는 문장을 글자로 무는 테스트는 표를 보여 승인받고 정리하기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: 걷어낸 자리에 새 문장 · 틀 · 검사를 넣기, 스크립트가 글자로 읽는 이름과 줄 바꾸기, 동작(무엇을 언제 하는가) 바꾸기 | E3, E4 | feature/front-stage-text-strip | plugins/spec-distill/skills/intent-sync/, plugins/spec-distill/skills/context-build/, plugins/spec-distill/skills/reviewing-brief/, plugins/spec-distill/templates/, plugins/spec-distill/references/, plugins/spec-distill/agents/, plugins/spec-distill/scripts/, plugins/spec-distill/tests/, shared/tests/, docs/removed-tests.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json | C1 · C16 · D10 · D11 · D12 · D13 · D14 · D17 · D18 · D19 · D20 · D22 · OQ2 · OQ9 · OQ10 · OQ11 · RC1 · RC24 · RC33 · RC39 · K1 · K4 · K5 · S1 · S3 · S6 · S7 · S8 · S13 · S14 · S17 · S19 · S25 · S26 · S29 | E3 의 방향 한 줄과 E4 의 남길 것 기준, 전수 조사 결과(docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/ 의 a2 · a3 · a6 · a7 · a9) · E4 를 합친 트리로 2026-12-21 에 다시 센 결과(docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/refresh-2026-12-21/E9.md) | 화면 글 지시를 걷은 앞단 skill — E6 · E7 이 읽는다 |
| E10 | 문서 리뷰와 로드맵 skill 의 화면 글 지시 걷기 | 묶음 | 문서 리뷰 엔진과 spec-review · 로드맵 skill 이 질문과 게이트 글의 글자와 모양을 정하지 않게 한다 | 한다: spec-review · roadmap-draft · roadmap-status skill 과 문서 리뷰 엔진(shared/docreview)의 문서 · 스크립트에서 E4 가 걷고 남은 화면 글 지시(엔진이 낸 글자를 질문에 그대로 싣는 규칙 · 내부 이름을 사람 말로 바꾸는 표 · 질문 글의 길이 재기와 줄이는 규칙 · 실패 때 내는 고정 문장)를 걷기 — 무엇을 언제 묻고 알리는지는 남기고 글자만 뗀다, reviewing-brief 와 context-build skill 에서 엔진의 질문 재료에 기대던 구절도 함께 고치기, 남길 것의 기준(보안과 동의에 닿는 질문 · 스크립트가 글자로 읽는 이름과 줄 · 실패와 경고를 빠뜨리지 않는 것 · 무엇을 언제 묻고 알리는지)을 설계에 적고 자리마다 가르기, 조사에서 가르지 못한 자리(리뷰어에게 지적을 쉬운 말로 쓰게 하는 문장 · 모델이 앞 출력의 글자를 다시 읽어 갈래를 가르는 줄 · 테스트 안내 문서의 「글을 무는 확인」 규칙 등)는 실제 문장을 보이고 사용자가 정하기, 걷는 문장을 글자로 무는 테스트는 표를 보여 승인받고 정리하기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: 걷어낸 자리에 새 문장 · 틀 · 검사를 넣기, 스크립트가 글자로 읽는 이름과 줄 바꾸기, 동작(무엇을 언제 하는가) 바꾸기 | E3, E4, E9 | feature/docreview-text-strip | plugins/spec-distill/skills/spec-review/, plugins/spec-distill/skills/roadmap-draft/, plugins/spec-distill/skills/roadmap-status/, plugins/spec-distill/skills/reviewing-brief/, plugins/spec-distill/skills/context-build/, shared/docreview/, plugins/spec-distill/references/, plugins/spec-distill/agents/, plugins/spec-distill/scripts/, plugins/quality-gates/scripts/, plugins/spec-distill/tests/, plugins/quality-gates/tests/, shared/tests/, docs/testing.md, docs/removed-tests.md, plugins/spec-distill/README.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json | C1 · C16 · D10 · D11 · D12 · D13 · D14 · D17 · D18 · D19 · D20 · D22 · OQ2 · OQ9 · OQ10 · OQ11 · RC1 · RC24 · RC33 · RC39 · K1 · K4 · K5 · S1 · S3 · S6 · S7 · S8 · S13 · S14 · S17 · S19 · S25 · S26 · S29 | E3 의 방향 한 줄과 E4 의 남길 것 기준, 전수 조사 결과(docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/ 의 a4 · a6 · a7 · a8 · a9 · a10) · E4 를 합친 트리로 2026-12-21 에 다시 센 결과(docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/refresh-2026-12-21/E10.md) | 화면 글 지시를 걷은 문서 리뷰 엔진과 skill — E6 · E7 이 읽는다 |
| E11 | quality-gates 의 화면 글 지시 걷기 | 묶음 | quality-gates 가 판정 보고 · 질문 · 알림의 글자와 모양을 정하지 않게 한다 | 한다: quality-gates 의 skill · 참고 문서 · agent 정의 · 스크립트에서 E4 가 걷고 남은 화면 글 지시(빠지거나 실패했을 때 내는 고정 문장 · 「그대로 보인다」 · 질문 틀 · 리뷰어가 쉬운 한 문장을 따로 쓰게 하는 장치)를 걷기 — 걷기 전에 알릴 사실의 목록을 뽑아 남기고 글자만 뗀다, 남길 것의 기준(보안과 동의에 닿는 질문 · 스크립트가 글자로 읽는 이름과 줄 · 실패와 경고를 빠뜨리지 않는 것 · 무엇을 언제 묻고 알리는지)을 설계에 적고 자리마다 가르기, 조사에서 가르지 못한 자리(실행 승인과 낮춘 지적 되올리기 질문의 「추천을 달지 않는다」 · 리뷰어 수와 모델 등급을 알리는 줄 등)는 실제 문장을 보이고 사용자가 정하기, 걷는 문장을 글자로 무는 테스트는 표를 보여 승인받고 정리하기, 리뷰어 역할 파일의 문장은 따로 갈라 승인받고 보안 리뷰 거치기 / 안 한다: project-init 의 화면 글 지시 걷기(사용자가 2026-12-24 에 이 에픽에서 뺐다), 걷어낸 자리에 새 문장 · 틀 · 검사를 넣기, 스크립트가 글자로 읽는 이름과 줄 바꾸기, 동작(무엇을 언제 하는가) 바꾸기 | E3, E4 | feature/qg-text-strip | plugins/quality-gates/skills/, plugins/quality-gates/references/, plugins/quality-gates/agents/, plugins/quality-gates/scripts/, plugins/quality-gates/tests/, shared/codex/, shared/adjudication/, shared/tests/, docs/removed-tests.md, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json, plugins/spec-distill/skills/epic-conductor/references/qg-review.md, plugins/spec-distill/tests/, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, tools/plain-language/test_measure_output.py | C1 · C16 · D10 · D11 · D12 · D13 · D14 · D17 · D18 · D19 · D20 · D22 · OQ2 · OQ9 · OQ10 · OQ11 · RC1 · RC24 · RC33 · RC39 · K1 · K4 · K5 · S1 · S3 · S6 · S7 · S8 · S13 · S14 · S17 · S19 · S25 · S26 · S29 | E3 의 방향 한 줄과 E4 의 남길 것 기준, 전수 조사 결과(docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/ 의 a5 · a6 · a8 · a10) · E4 를 합친 트리로 2026-12-21 에 다시 센 결과(docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/inventory/refresh-2026-12-21/E11.md) | 화면 글 지시를 걷은 quality-gates — E6 · E7 이 읽는다 |

## 생성 기록

- docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E1.md
- docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E2.md
- docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E3.md
- docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E4.md
- docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E5.md
- docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E6.md
- docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E7.md
- docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md
