---
type: context-state
seed: docs/superpowers/intent/2026-12-07-qg-rethink-intent.md
session_id: 08788bdb-5e1f-4d35-b586-d8effd475aef
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "S1 — 「qg의 경우 지금 내가 직접 만든 부분이 많은데 근본적으로 다시 봐보도록 하자」 · 「외부의 플러그인 플랫폼 스킬 등 그대로 가져올만한 완성도 높고 관리되고 있는게 있는지 봐보자」", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "S2 — 바깥 조사 결과를 「부분 대체로 받는다」 로 처분", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "S6 — 반대 논거 절차 ST1 의 판정 「보완」", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "S7 — 숨은 가정 조사의 위험 네 묶음을 모두 설계 조건으로 넘긴다", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "S12 — 설계로 넘길 열린 질문 여섯이 맞다 · S13 — 보안 리뷰어 · e2e 걷기는 설계가 다시 본다 · S16 — 최소 판 · 결과 파일 칸 질문 둘을 설계로 넘길 열린 질문에 더한다", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "조사가 레포 주장을 냈다 — 레포 주장의 처분으로 닫는다", status: closed, evidence: "S8 — 레포에서 확인한 사실을 결과물의 근거로 싣는다", reopened: 0, reopen_log: []}
    - {name: "입력 계약", rationale: "재검토의 계기다. 생성 파일 · 큰 diff 를 리뷰 입력에서 어떻게 다루는지가 지금 구현과 바깥 후보를 견주는 같은 축이다(coverage-mapper 제안 1)", status: closed, evidence: "S9 — 생성 파일은 자동으로 빼고 알린다", reopened: 0, reopen_log: []}
    - {name: "결합 범위", rationale: "qg 를 바꾸거나 없애도 지휘자의 호출 꼴 · 결과 파일 계약 · 공유 코드가 함께 움직인다. 유지 부담 계산은 이 결합을 넣어야 맞다(coverage-mapper 제안 2)", status: closed, evidence: "S7 — 지휘자가 읽는 결과 파일 · 재비판 · 차등 테스트를 옮기는 동안 지킬 것으로 못박는다", reopened: 0, reopen_log: []}
    - {name: "기능 대체 지도", rationale: "남길 넷 말고도 보안 fail-closed · e2e 걷기 · 비밀값 스캔 · 범위 모드 · 조건부 리뷰어가 있고 그 처분을 아무도 묻지 않았다(coverage-mapper 제안 3 · 6 일부)", status: closed, evidence: "S13 — 비밀값 스캔 · 범위 모드만 못박고 보안 리뷰어 · e2e 걷기는 설계가 다시 본다 · S6 — 조건부 리뷰어는 견주는 탐지 자리에 든다", reopened: 0, reopen_log: []}
    - {name: "후보 자격 잣대", rationale: "관리 주체 · 과금 · 실행 위치 · 사용 기록 전송 기준에 걸리는 실례가 이미 있다. 잣대를 정하지 않으면 후보 판정이 매번 달라진다(coverage-mapper 제안 4 · 5)", status: closed, evidence: "S3 · S4 — 클라우드 단계는 빼고 superpowers 는 걸리지 않는다 · S7 — 관리 여부를 최근 활동으로도 본다 · S10 — 전송은 자기 호출에서 끄고 나머지는 안내", reopened: 0, reopen_log: []}
    - {name: "범위 · 산출물", rationale: "문서 비평 skill 을 넣는지, 산출물이 표인지 구현까지인지, 한 번에 옮기는지가 정해지지 않았다(coverage-mapper 제안 7 · 8)", status: closed, evidence: "S5 — 코드 리뷰만 다룬다 · S11 — 확실한 수리 먼저, 재기는 따로 · S14 — codex 전송 끄기는 부르는 세 자리 모두", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 1, repo_researcher: 2, open_researcher: 8}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage-mapper, round: 1, batch: 1, changed: [], opened: [OQ1, OQ5, OQ6, OQ7, OQ8, OQ9], summary: "derived 차원 여덟 제안 · seed 다시 검증할 것의 레포 항목 확인 — 경고 문구는 qg 글자에 없고 생성 파일 탈출구 둘이 통하지 않는다"}
    - {n: 2, device: open-researcher, round: 1, batch: 1, changed: [], opened: [OQ2, OQ4], summary: "Claude Code 기본 리뷰 기능의 오늘 판 사실 — 로컬 /code-review · ultra 과금과 한도 · 관리형 리뷰 · Workflow · 사용 기록 전송"}
    - {n: 3, device: open-researcher, round: 1, batch: 1, changed: [], opened: [OQ4], summary: "네 기능별 바깥 후보 — codex-plugin-cc · code-review 플러그인 · claude-security · 차등 테스트와 출처 가림은 대응물 없음"}
    - {n: 4, device: open-researcher, round: 1, batch: 1, changed: [], opened: [OQ3, OQ8], summary: "이미 기대는 여섯의 소유자 종류 · 커밋 분포 · 최신 판 · 사용 기록 전송과 끄는 설정"}
    - {n: 5, device: repo-researcher, round: 1, batch: 1, changed: [], opened: [], summary: "레포의 바깥 의존 선언 자리와 없을 때 동작 · qg 를 부르고 산출물을 읽는 자리 전부"}
    - {n: 6, device: orchestrator, round: 1, batch: 2, changed: [], opened: [], summary: "결정에 닿는 웹 주장을 공식 문서 원문 · 로컬 마켓플레이스 사본으로 다시 확인 — ultra 과금 · REVIEW.md 문서 어긋남 · codex-plugin-cc 상태"}
    - {n: 7, device: blind-spot-prober, round: 1, batch: 3, changed: [OQ6, OQ7, OQ8, OQ9], opened: [OQ10], summary: "숨은 가정 일곱 · 실패 양식 여섯 — 잡종 파이프라인 · 고정할 수 없는 상류 · 측정 없는 보존 목록"}
    - {n: 8, device: orchestrator, round: 2, batch: 4, changed: [OQ6], opened: [], summary: "조사 7 의 레포 주장 셋 확인 · 기본 리뷰의 출력 꼴과 스스로 시작 · REVIEW.md 지원(2.1.334) 원문 확인"}
    - {n: 9, device: steelman-builder, round: 2, batch: 5, changed: [OQ5, OQ6, OQ7, OQ9, OQ10], opened: [], summary: "부분 대체의 양쪽 논거 — 추천 보완. PR 코멘트 절반은 게시 순서와 충돌, 탐지 절반은 유지 부담 득실이 없고 품질은 미확인"}
    - {n: 10, device: orchestrator, round: 2, batch: 6, changed: [OQ10], opened: [], summary: "조사 9 의 레포 주장 여덟과 부착 근거 일곱 확인 — changelog 2.1.328 · 2.1.329 · 2.1.333–2.1.337 원문"}
    - {n: 11, device: orchestrator, round: 3, batch: 7, changed: [OQ8], opened: [OQ11, OQ12], summary: "gh · codex 의 사용 기록 전송과 끄는 설정을 공식 문서 원문으로 확인 — codex 기본값은 확인 못 함"}
    - {n: 12, device: open-researcher, round: 6, batch: 8, changed: [OQ17], opened: [OQ21], summary: "codex 는 기본으로 사용 기록을 보낸다 — 지표와 분석 이벤트 두 길, 설정 하나로 꺼지고 호출 한 번에 넘길 수 있다. 레포의 codex 호출 세 자리는 넘기지 않는다"}
    - {n: 13, device: open-researcher, round: 6, batch: 8, changed: [OQ13, OQ18], opened: [], summary: "과거 PR 로 리뷰 도구를 견주는 공개 방법 — 정답 만드는 길 넷 · 한 저장소의 실무 · 부품 하나만 뺀 실험은 찾지 못함"}
    - {n: 14, device: open-researcher, round: 6, batch: 8, changed: [OQ14], opened: [], summary: "탐지 리뷰어 후보 다섯의 내용 변경과 이슈 응답 · 「관리된다」 를 재는 공개 잣대"}
    - {n: 15, device: open-researcher, round: 6, batch: 8, changed: [OQ15], opened: [], summary: "생성 파일을 알아보는 표지 셋과 신뢰 구분 · qg 가 경로를 빼는 자리와 판정 선례 둘"}
    - {n: 16, device: open-researcher, round: 6, batch: 8, changed: [OQ20], opened: [], summary: "자체 보안 리뷰어 · 앱 걷기의 크기와 동작 · 기본 /security-review · claude-security · /run · /verify 의 문서 사실"}
    - {n: 17, device: repo-researcher, round: 6, batch: 8, changed: [OQ13, OQ16, OQ18], opened: [], summary: "레포에 남은 qg 실행 기록과 셀 수 있는 것 · 2026-10-09 재생 기록 · Claude Code 판은 기록만 되고 신호가 없다"}
    - {n: 18, device: orchestrator, round: 6, batch: 8, changed: [OQ17], opened: [], summary: "codex 기본 전송 문장과 코드 두 줄 · 설정 우선순위 · pr-review-toolkit 커밋 목록을 원문으로 확인"}
  saturation_log:
    - k: 1
      round: 5
      verdict: not_saturated
      basis: "최근 두 묶음(묶음 6 · 묶음 7)이 모두 결정을 움직였다 — 조사 11 이 전송 끄기 결정의 근거를 대고 codex 기본 전송 질문을 열었고, 조사 10 이 changelog 원문으로 앞 주장을 확정 · 정정했다. 조사 4 의 codex 기본 전송 원문과 그 질문의 「확인 못 함」 이 어긋난다"
      gaps:
        - {kind: confirm, may_change: [OQ17, OQ8], device: orchestrator, opens: "없음", look_at: "codex 기본 전송 문장을 공식 문서 원문으로 다시 열고 보내는 칸을 확인한다"}
        - {kind: confirm, may_change: [OQ8, OQ17], device: open-researcher, opens: "자기 호출 덮어쓰기만으로 못 끄는 전송이 남으면 「끄고 못 끄면 뺀다」 를 codex 에 적용할지", look_at: "호출 한 번의 덮어쓰기로 analytics · otel · feedback 전송이 꺼지는가"}
        - {kind: explore, may_change: [OQ13, OQ18], device: open-researcher, opens: "없음", look_at: "과거 PR 로 리뷰 구성을 견주는 방법론과 레포 안에서 정답으로 쓸 PR"}
        - {kind: explore, may_change: [OQ14, OQ13], device: open-researcher, opens: "없음", look_at: "탐지 리뷰어 대체 후보를 같은 활동 잣대로 놓고 본다"}
        - {kind: explore, may_change: [OQ15], device: repo-researcher, opens: "뺀 생성 파일이 있을 때 판정을 clean 으로 둘지 · 공시만 할지", look_at: "생성 파일을 알아보는 표지와 레포에서 거를 자리"}
        - {kind: explore, may_change: [OQ20], device: steelman-builder, opens: "없음", look_at: "자체 보안 리뷰어 · e2e 걷기를 바깥 기본 기능과 나란히 본다"}
        - {kind: explore, may_change: [OQ16, OQ18], device: repo-researcher, opens: "없음", look_at: "다시 볼 때와 효과 측정에 쓸 레포 안 기록"}
      user_choice: null
    - k: 2
      round: 6
      verdict: not_saturated
      basis: "최근 두 묶음(묶음 7 · 묶음 8)이 모두 결정을 바꿨고 실패한 조사가 없다 — 묶음 8 은 열린 결정을 모두 움직였고 codex 기본 전송 질문을 해결로 이끌었으며 끄는 범위 질문을 열었다"
      gaps:
        - {kind: confirm, may_change: [OQ17, OQ21, OQ10], device: orchestrator, opens: "codex 호출 한 번에서 끌 수 없는 전송(관리 설정 받기 · 카탈로그)이 있으면 codex 자리를 남기는가", look_at: "설치된 codex 로 실제로 돌려, 끄는 설정을 넘겼을 때 남는 요청이 있는지 확인한다"}
        - {kind: confirm, may_change: [OQ20, OQ18], device: repo-researcher, opens: "없음", look_at: "범위 모드가 아닌 qg 실행 기록에서 e2e 칸 값과 보안 리뷰어가 낸 살아남은 지적 수를 센다"}
        - {kind: confirm, may_change: [OQ13, OQ18], device: repo-researcher, opens: "없음", look_at: "되돌림 · 수정 커밋을 qg 가 리뷰한 PR 과 짝지어 세고, 두 구성을 가를 수 있는 표본 크기인지 본다"}
        - {kind: confirm, may_change: [OQ15], device: repo-researcher, opens: "리뷰 대상 변경이 스스로 단 생성 표지를 믿는가", look_at: "리뷰 diff 가 어느 쪽 .gitattributes 를 읽는지와 기준 커밋의 속성만 읽는 길"}
        - {kind: confirm, may_change: [OQ14], device: steelman-builder, opens: "걸린 탐지 리뷰어를 qg 안으로 들여와 직접 관리하는가", look_at: "리뷰어 본문을 들여와 직접 관리하는 갈래와 기본 리뷰로 바꾸는 갈래의 가장 강한 논거를 견준다"}
        - {kind: explore, may_change: [OQ16], device: open-researcher, opens: "없음", look_at: "바깥 신호(배포 태그 갈림 · changelog 빈도 · 판 붙임 커밋)가 다시 볼 때의 계기가 될 수 있는지"}
        - {kind: explore, may_change: [], device: repo-researcher, opens: "codex · gh 판 바닥을 보안 권고에 맞춰 올리는가", look_at: "판 바닥과 차단 목록이 정해진 근거와 이번 재검토 범위인지"}
      user_choice: S15
  open_decisions:
    - {id: OQ1, text: "재검토 범위 — 코드 리뷰 파이프라인만인가, 문서 비평 skill(artifact-critique)까지인가", dimension: "범위 · 산출물", status: resolved, resolved_by: S5}
    - {id: OQ2, text: "기본 리뷰의 클라우드 단계(ultra)를 후보에서 빼는가", dimension: "후보 자격 잣대", status: resolved, resolved_by: S3}
    - {id: OQ3, text: "superpowers 를 「개인 혼자 관리」 로 보는가", dimension: "후보 자격 잣대", status: resolved, resolved_by: S4}
    - {id: OQ4, text: "바깥 조사 결과를 어떻게 받는가 — 통째 교체는 없고 탐지 리뷰 · PR 코멘트 자리만 기본 리뷰가 후보", dimension: landscape, status: resolved, resolved_by: S2}
    - {id: OQ5, text: "사용자가 남길 넷으로 짚지 않은 기능(보안 fail-closed · e2e 걷기 · 비밀값 스캔 · 범위 모드 · 조건부 리뷰어)의 처분", dimension: "기능 대체 지도", status: resolved, resolved_by: S13}
    - {id: OQ6, text: "생성 파일 · 큰 diff 를 리뷰 입력에서 어떻게 다뤄야 하는가", dimension: "입력 계약", status: resolved, resolved_by: S9}
    - {id: OQ7, text: "이 재검토의 산출물 모양과 옮겨 가는 길", dimension: "범위 · 산출물", status: resolved, resolved_by: S11}
    - {id: OQ8, text: "사용 기록 전송을 끄는 일을 플러그인이 대신 하는가, 사용자 환경 설정으로 안내하는가", dimension: "후보 자격 잣대", status: resolved, resolved_by: S10}
    - {id: OQ9, text: "다른 플러그인이 기대는 qg 의 계약(호출 꼴 · 결과 파일 글자 · 공유 코드)을 그대로 지키는가, 함께 바꾸는가", dimension: "결합 범위", status: resolved, resolved_by: S7}
    - {id: OQ10, text: "부분 대체 방향을 유지 · 보완 · 전환 · 보류 가운데 무엇으로 두는가", dimension: skepticism, status: resolved, resolved_by: S6}
    - {id: OQ11, text: "숨은 가정 조사가 낸 위험 가운데 무엇을 설계 조건으로 넘기는가", dimension: blind_spot, status: resolved, resolved_by: S7}
    - {id: OQ12, text: "레포에서 확인한 사실을 결과물의 근거로 싣는가", dimension: internal_research, status: resolved, resolved_by: S8}
    - {id: OQ13, text: "탐지 구성을 견줄 과거 PR 을 어떻게 고르고 무엇으로 「더 낫다」 를 가리는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ14, text: "「최근 활동」 잣대를 얼마로 보고 무엇을 활동으로 세는가 — 그 잣대에 걸리는 탐지 리뷰어(pr-review-toolkit)를 그대로 둘지, 바꾼다면 무엇으로 바꿀지", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ15, text: "생성 파일(사용자가 본 「상세본 통합 html」 같은 것)을 기준 커밋 쪽의 어떤 규칙(경로 · 이름 규칙 · 속성 파일 · 크기)으로 알아보는가 — 뺀 파일이나 「생성 파일로 보임」 표시만 단 파일이 있을 때 판정을 어떻게 내는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ16, text: "기본 리뷰를 다시 볼 때를 언제로 잡는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ17, text: "codex 가 기본으로 사용 기록을 보내는가 · 무엇을 보내는가", dimension: open_questions, status: resolved, resolved_by: S14}
    - {id: OQ18, text: "남길 기능의 효과를 잰 결과가 낮게 나오면 「남길 넷」 을 다시 여는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ19, text: "설계로 넘길 열린 질문 목록(OQ13–OQ18)이 맞는가", dimension: open_questions, status: resolved, resolved_by: S12}
    - {id: OQ20, text: "자체 보안 리뷰어와 e2e 걷기를 남길지 · 바깥 것과 견줄지 · 덜어 낼지", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ21, text: "devbrew 가 부르는 codex 호출 세 자리(qg 코드 리뷰 · qg 산출물 비평 · spec-distill 문서 리뷰) 가운데 어디까지 사용 기록 전송을 끄는가", dimension: "범위 · 산출물", status: resolved, resolved_by: S14}
    - {id: OQ22, text: "codex · gh 의 최소 판을 보안 권고에 맞춰 올리는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ23, text: "qg 결과 파일에 codex 실행 여부와 도구 판을 적는 칸을 더하는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ24, text: "생성 파일이 아닌 큰 diff 가 리뷰 입력을 채울 때 어떻게 다루는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ25, text: "superpowers 의 시각 보조 화면이 판 번호와 함께 로고 이미지를 불러오는 것을 끄는가 — 끈다면 devbrew 가 끄는가, 사용자에게 끄는 법을 안내하는가", dimension: open_questions, status: open, resolved_by: null}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "「부분 대체로 받는다 (권장)」 — 탐지 리뷰 · PR 코멘트는 기본 리뷰를 후보로, 차등 테스트 · 재비판 · 판정 줄 · codex 러너는 남길 것으로 두고 설계로 넘긴다"
  - id: S3
    source: chosen
    round: 1
    text: "「뺀다 (권장)」 — 기본 리뷰의 클라우드 단계(ultra)를 후보에서 뺀다"
  - id: S4
    source: chosen
    round: 1
    text: "「걸리지 않는다 (권장)」 — superpowers 는 「개인 혼자 관리」 기준에 걸리지 않는 것으로 본다"
  - id: S5
    source: chosen
    round: 1
    text: "「코드 리뷰만 (권장)」 — 문서 비평 skill(artifact-critique)은 이번 재검토에 넣지 않는다"
  - id: S6
    source: chosen
    round: 2
    text: "「보완 (builder·orchestrator 추천)」 — PR 코멘트는 qg 에 남기고, 탐지는 같은 과거 PR 에 두 구성을 돌려 견준 뒤 정한다"
  - id: S7
    source: chosen
    round: 3
    text: "「상류가 바뀐다 (권장)」 · 「효과를 잰 적 없다 (권장)」 · 「옮기는 중에 깨진다 (권장)」 · 「멈춘 상류가 통과한다 (권장)」 — 위험 네 묶음을 모두 설계가 반드시 다뤄야 할 조건으로 넘긴다"
  - id: S8
    source: chosen
    round: 3
    text: "「싣는다 (권장)」 — 레포에서 직접 확인한 사실을 결과물의 근거로 싣는다"
  - id: S9
    source: chosen
    round: 3
    text: "「자동으로 빼고 알린다 (권장)」 — 생성 파일은 설치한 레포가 적지 않아도 리뷰 입력에서 빼고 무엇을 뺐는지 결과에 남긴다"
  - id: S10
    source: chosen
    round: 3
    text: "「자기 호출은 끄고 나머지는 안내 (권장)」 — qg 가 부르는 codex · gh 호출은 전송을 끄고, 사용자가 직접 쓰는 쪽은 끄는 법을 안내한다"
  - id: S11
    source: chosen
    round: 4
    text: "「확실한 수리 먼저, 재기는 따로 (권장)」 — 생성 파일 빼기 · 전송 끄기를 먼저 하고, 과거 PR 로 재는 일은 따로 한다"
  - id: S12
    source: chosen
    round: 4
    text: "「맞다 (권장)」 — 설계로 넘길 열린 질문 여섯(OQ13–OQ18)이 맞다"
  - id: S13
    source: chosen
    round: 5
    text: "「스캔 · 범위 모드만 못박는다 (권장)」 — 비밀값 스캔 · 범위 모드는 남길 것으로 못박고, 보안 리뷰어 · e2e 걷기는 설계가 다시 본다"
  - id: S14
    source: chosen
    round: 6
    text: "「세 자리 모두 끈다 (권장)」 — devbrew 가 부르는 codex 호출 세 자리(qg 코드 리뷰 · qg 산출물 비평 · spec-distill 문서 리뷰) 모두에서 사용 기록 전송을 끈다"
  - id: S15
    source: chosen
    round: 7
    text: "「포화로 보고 종료 (권장)」 — 지금까지 확인한 것으로 결과물을 쓰고, 남은 확인은 위험과 열린 질문으로 설계에 넘긴다"
  - id: S16
    source: chosen
    round: 7
    text: "「둘 다 더한다 (권장)」 — codex · gh 의 최소 판을 보안 권고에 맞춰 올리는가, qg 결과 파일에 codex 실행 여부와 도구 판을 적는 칸을 더하는가를 설계로 넘길 열린 질문에 더한다"
  - id: S17
    source: chosen
    round: 8
    text: "「나눈다 — 확정 뒤 로드맵 잡기로 (권장)」 — 이 일을 덩어리로 나눠 로드맵 잡기에서 에픽마다 따로 승인한다"
  - id: S18
    source: chosen
    round: 9
    text: "「고친다 — devbrew 전체 gh 호출 (권장)」 — 「자기 호출」을 devbrew 전체로 읽고 지금 글자를 둔다"
  - id: S19
    source: chosen
    round: 9
    text: "「고친다 — 기준 커밋 규칙만 믿는다 (권장)」 — 자동 판정에 기준 커밋 쪽 규칙만 쓰고, 변경이 붙인 표지로만 걸린 파일은 「생성 파일로 보임」 표시만 단다"
  - id: S20
    source: chosen
    round: 9
    text: "「고친다 — 쓰는 모델 제공자는 제외 (권장)」 — 「제3자 서버」를 이미 계정으로 쓰는 모델 제공자(Anthropic · OpenAI) 밖의 서버로 정의해 codex 는 남는다"
  - id: S21
    source: chosen
    round: 9
    text: "「고친다 — 「만」을 두고 근거를 단다 (권장)」 — 기준을 「Claude Code 안에서 부를 수 없고 밖에서만 도는 것」으로 읽어 codex CLI 는 걸리지 않는다"
  - id: S22
    source: chosen
    round: 10
    text: "「고친다 — 안내 글 명령에도 붙인다 (권장)」 — 모델이 안내 글을 읽고 치는 gh 명령도 devbrew 호출로 보고 명령마다 끄는 설정을 붙인다. 직접 치는 gh 는 안 건드린다"
confirm_repost_count: 0
brief_review_degradations: []
---

## 풀린 입력

~~~~
---
type: intent-seed
next_phase: spec-distill:context-build
audit_file: 2026-12-07-qg-rethink-intent.audit.md
---

devbrew 의 품질 게이트 플러그인 quality-gates(줄여서 qg)를 근본적으로 다시 본다. 계기는 사용자가 qg 를 돌리다 본 말이다 — 상세본 통합 HTML 같은 생성 파일이 diff 에 섞이면 리뷰어 입력 한도를 잡아먹는다는 것. 사용자는 이것이 qg 가 네이티브가 아니어서 생기는 일인지 물었고, qg 에는 자기가 직접 만든 부분이 많으니 근본적으로 다시 보자고 했다. 생성 파일 경고는 devbrew 가 아니라 devbrew 를 설치해 쓰는 다른 레포에서 봤다. (사용자 확인)

사용자는 함께, 바깥의 플러그인, 플랫폼, 스킬 같은 것 가운데 그대로 가져올 만큼 완성도가 높고 관리되고 있는 것이 있는지 보자고 했다. 이쪽은 발전이 빠르니 특히 오늘 기준으로 봐야 한다고 했다. 이 회의는 그 말을 모델의 기억이 아니라 조사하는 날의 실제 판과 자료로 확인하라는 뜻으로 읽었다.

qg 를 다시 보는 이유는 유지 부담, 가장자리 사고, 시간과 비용, 리뷰 품질 넷 모두다. (사용자 확인) 네 가지 불편이 서로 부딪치면 유지 부담 줄이기가 먼저다. (사용자 확인) 바깥 것이 충분하면 qg 플러그인 자체를 없애는 것까지 연다. (사용자 확인) 없애는 쪽으로 가면 qg 를 부르는 쪽인 로드맵 지휘의 머지 전 확인까지 손봐야 해 일이 커진다는 대가는 그 선택지의 설명에 적혀 있었다.

다른 모델 계열의 눈, 차등 테스트, 출처 가린 재비판, 판정 한 줄과 PR 코멘트는 기능으로 남아야 하고, 그 기능을 지금 구현보다 완성도 높게 해 주는 바깥 것이 있으면 구현은 그것으로 바꾼다. (사용자 확인) 선택지의 설명으로는, 다른 모델 계열의 눈은 Claude 말고 다른 계열의 모델도 같은 변경을 보는 것이고(설명에는 지금 구현인 codex 로 적혀 있었다), 차등 테스트는 기준 브랜치에서도 깨지던 테스트를 빼고 이 변경이 새로 깨뜨린 것만 가리는 것이며, 출처 가린 재비판은 누가 낸 지적인지 모르는 채 다시 판정해 틀린 지적을 거르는 것이다.

바깥 후보에서 따로 돈 내는 서비스, 코드를 제3자 서버로 보내는 것, Claude Code 밖에서 도는 것, 개인 혼자 관리하는 것은 처음부터 뺀다. (사용자 확인) 바깥 것이 사용 기록을 밖으로 보내면 그 기능을 꺼서 쓰고, 끌 수 없는 것은 뺀다. (사용자 확인) 개인 혼자 관리하는 것을 뺀다는 기준은 devbrew 가 이미 기대고 있는 바깥 것에도 같이 적용해 조사에서 함께 거르고, 걸린 것을 바꿀지는 그 결과를 보고 정한다. (사용자 확인) 선택지의 설명으로는, 따로 돈 내는 서비스는 지금 쓰는 Claude 와 codex 구독 말고 새 유료 구독이 필요한 것이고, 제3자 서버는 Anthropic 과 OpenAI 말고 다른 회사의 서버이며, Claude Code 밖에서 도는 것은 GitHub 앱이나 CI 에서만 도는 것이다.

생성 파일이 리뷰 diff 에 섞이는 문제는 따로 먼저 고치지 않고 이번 재검토에 묶는다. (사용자 확인)

아래 여덟 문단은 이 회의가 seed 에서 덜어 냈다가 사용자가 게이트에서 되살리기를 고른 것이다. 레포에서 읽은 사실은 이 회의가 읽은 날의 것이라 조사하는 날에 다시 확인한다.

레포에서 읽은 qg 의 지금 크기는 판 19.1.0 기준으로 이렇다. 실행 절차 글인 quality-pipeline 의 SKILL.md 가 1,618줄이고 artifact-critique 의 SKILL.md 가 455줄이다. 스크립트는 68개인데 실파일이 41개 8,158줄이고 spec-distill 과 나눠 쓰는 shared 링크가 27개 12,133줄이다. agent 는 넷(security-reviewer, code-recritic, artifact-critic, artifact-adversarial)으로 382줄이고, 테스트는 165개 31,906줄이며, hooks 는 없다.

레포에서 읽은 리뷰 diff 조립은 이렇다. review-diff.sh 한 곳이 diff 를 한 파일로 조립해 리뷰어에게 경로로 넘긴다. 빼는 것은 셋으로, 문서 경로(기본은 README 와 CHANGELOG 이고 환경 변수로 바꾼다), 바이너리, qg 자기 산출물이다. 통합 HTML, lock 파일, minified 파일 같은 생성 파일을 거르는 장치는 없고, linguist-generated 표시나 제외 pathspec 을 쓰는 자리도 없다. 크기 대응은 절차 글 한 줄뿐인데, diff 가 한 리뷰어에게 너무 크면 모델 판단으로 파일 묶음으로 나눠 같은 리뷰어를 나란히 부른다는 것이다. codex 호출에는 시간 상한이 없다.

바깥에 맡긴 것은 pr-review-toolkit 의 리뷰어 다섯(code-reviewer 는 항상 부르고 나머지 넷은 조건부다), codex CLI, gh 다. Claude Code 기본 code-review 명령이나 Workflow 를 쓰는 자리는 없고, feature-dev 와 superpowers 의 agent 를 부르는 자리도 없다. 직접 만든 장치는 범위 계산(약 810줄), 리뷰 diff 조립(약 760줄), 재비판 agent, 판정 종합(약 1,730줄), 차등 테스트(약 1,290줄, shared), 워크트리 격리와 봉인(약 520줄), 스위트 잠금(약 360줄, shared), 비밀값 스캔(152줄), PR 코멘트 게시(약 250줄), codex 러너(약 900줄), e2e 상태(372줄)다.

최근 설계 문서의 흐름은 v10 재건(10월 8일, 한 번 실행이 리뷰와 차등 테스트와 e2e 와 PR 코멘트까지 간다), 리뷰 전념(11월 22일, 고치지 않는다), 의도 점검 단계 제거(11월 30일, 판 19.0.0), 모델 등급 넷(12월 7일, 판 19.1.0) 순서이고, 줄이는 쪽으로 가는 중이라고 이 회의는 읽었다.

관련 열린 이슈는 418번(unittest 어댑터가 맡지 못하는 테스트), 409번(세션 id 가 바뀌면 판정 줄이 쌓임), 405번(스위트 시간이 90분을 넘음), 392번(codex 리뷰어가 임시 폴더를 남김), 377번과 361번(낮춘 지적 되올리기 질문과 PR 코멘트 꼴), 321번(스위트 잠금 하나로), 277번(REVIEW.md 를 검수 기준으로), 267번이다. 재검토 결과에 따라 흡수되거나 뜻이 없어질 수 있다.

이 세션에 이미 깔려 있는 후보는, 평가하지 않은 채 이름만 적으면, Claude Code 기본 code-review 명령(강도 단계가 있다), security-review 명령, simplify 명령, code-review 플러그인, pr-review-toolkit, superpowers 의 requesting-code-review, mattpocock-skills 의 code-review, claude-approvals 다.

사용자의 평소 선호로 이 회의 밖 기록에 적혀 있는 것은 장치보다 지침, 있는 것은 다시 짓지 말고 링크, 하니스는 수단이라는 것이다. 이 회의에서 사용자가 한 말은 아니다.

이 회의는 워크트리의 feature/qg-rethink 브랜치에서 진행했고 질문 라운드는 넷(질문 여덟, 확인 셋)이었다.

다시 검증할 것 — 그 경고 문구는 qg 글자에 없고 숫자로 된 입력 한도도 없어서, 실행 중 모델이 쓴 말이고 원인은 리뷰 diff 를 한 파일로 조립하는 스크립트가 생성 파일을 거르지 않는 것이라고 이 회의는 읽었지만 추측이다. 그 다른 레포의 이름과 문제의 생성 파일은 물었지만 받지 못했다. Claude Code 기본 리뷰 기능이 생성 파일을 더 잘 다루는지는 확인하지 않았다. 재검토의 범위가 코드 리뷰 파이프라인까지인지, 같은 플러그인에 든 문서 비평 스킬까지인지는 묻지 않았다 — 사용자의 말이 코드 리뷰 쪽을 가리킨다고 이 회의가 읽었을 뿐이다. 리뷰어 조율은 바깥 것으로 바뀔 가능성이 크고 차등 테스트와 다른 모델 계열과 PR 게시는 바깥에 같은 것이 있는지가 관건이라는 것은 이 회의의 짐작이다. 개인 관리 제외 기준이 이미 쓰는 것에 닿으면 설계와 계획과 구현 단계가 기대는 superpowers 가 걸릴 수 있는데, 그것이 개인 관리인지는 확인하지 않았다. 기본 리뷰 기능에 따로 과금되는 단계가 있는지는 확인하지 않았다 — 오늘 판의 자료로 확인하고, 있으면 돈 내는 서비스 기준에 걸리는지 사용자에게 묻는다. 무엇을 관리되고 있다고 볼지의 잣대와 이 일이 끝났을 때의 산출물 모양은 정하지 않았다.
~~~~

### 조사 1 — coverage-mapper · R1 · 묶음 1

~~~~
coverage-mapper 첫 dispatch 결과다. 계약은 받았다. 열린 결정(`<open_decisions>`)이 비어 있어서 모든 `decides` 는 `[]` 이고, 전제 P<n> 도 받지 않아서 모든 `touches` 는 `[]` 다.

## «다시 검증할 것» 가운데 레포로 확인한 항목

| 항목 | 레포 판정 | 근거 id |
|---|---|---|
| 경고 문구가 qg 글자에 있는가 | 없다. tests 를 뺀 qg 파일에서 0건이다. Grep 은 심볼릭 링크를 건너뛰므로 링크로 싣는 shared 파일은 이 검색에 들지 않았다 | RC4 |
| 숫자로 된 입력 한도가 있는가 | 리뷰어 입력의 상한은 없다. 숫자 상수 둘(500 · 65536)이 있지만 ARG_MAX 를 피하려고 git 인자를 묶는 크기일 뿐이다 | RC4 |
| 리뷰 diff 조립이 생성 파일을 거르는가 | 거르지 않는다. 더 나아가 지금 있는 탈출구 둘 다 생성 파일에 통하지 않는다. 환경 변수 패턴은 `.html` 같은 파일을 뺄 수 없고, `.gitattributes -diff` 를 쓰면 실행이 clean 이 아니게 된다 | RC1 · RC2 · RC3 · RC5 |
| codex 시간 상한 | 러너에는 상한이 없다. 그런데 감지기는 아직 `timeout` 바이너리를 요구해서, 그 바이너리가 없으면 codex 를 건너뛴다 | RC6 |
| 문서 비평 스킬(artifact-critique)의 자리 | quality-gates 안에 독립된 루프로 있다. 코드 파이프라인과는 모델 등급 · codex 감지 · 처분 회계를 나눠 쓴다. spec-distill 은 이 스킬을 부르지 않고 다른 문서 리뷰 엔진(shared/docreview)을 쓴다. 그래서 devbrew 에는 문서 비평 엔진이 둘 있다 | RC12 |
| superpowers 가 개인 관리인가 | 레포로는 확인할 수 없다. 웹 2차 자료에는 개인(Jesse Vincent)과 회사(Prime Radiant)가 함께 적혀 있어 판정은 불확실하다 | E6 |
| 기본 리뷰 기능에 따로 과금되는 단계가 있는가 | 있다. 오늘 공식 문서 기준으로 `/code-review ultra` 는 계정당 한 번 주는 무료 3회 뒤 한 번에 약 $5–25 를 usage credits 로 낸다. 기본(로컬) `/code-review` 는 플랜 사용량에 든다. seed 의 규칙대로 사용자에게 물어야 할 항목이다 | E1 · E2 |
| 기본 리뷰 기능이 생성 파일을 더 잘 다루는가 | 로컬 `/code-review` 문서에는 생성 파일을 거르는 장치가 없다. 읽는 것은 CLAUDE.md 뿐이고 REVIEW.md 는 읽지 않는다. 생성 파일 건너뛰기는 GitHub 에서 도는 관리형 Code Review 의 REVIEW.md 기능인데, 이것은 「Claude Code 밖」 이라 제외 기준에 걸린다. ultrareview 는 기본 500파일 · 8,000줄을 넘는 diff 를 거부한다 | E1 · E2 · E3 |

```yaml
derived_dimensions:
  - name: "생성 파일 · 큰 diff 의 입력 계약"
    rationale: "재검토의 계기다. review-diff.sh 는 생성 파일을 거르지 않는다. 사용자가 바꿀 수 있는 유일한 길(DEVBREW_QUALITY_GATES_DOC_PATHS)은 문서 확장자만 뺄 수 있어 HTML · lock · minified 파일에 통하지 않는다(RC1). .gitattributes -diff 로 내용을 지우면 실행이 not-clean(error-axis)이 된다(RC3). 바깥 후보도 각자 한계가 있다. 로컬 /code-review 는 REVIEW.md 를 읽지 않는다(E1). ultrareview 는 500파일 · 8,000줄에서 거부한다(E2). REVIEW.md 로 건너뛰는 기능은 GitHub 서비스에만 있다(E3). 후보마다 생성 파일을 어떻게 다루는지가 같은 축의 비교 칸이어야 한다."
  - name: "소비자 · 공유 코드와의 결합(없앨 때 함께 움직이는 범위)"
    rationale: "qg 를 없애도 코드가 같이 사라지지 않는다. 지휘자는 range 모드와 --suite-lock 꼴로 qg 를 부른다(RC8). qg_review_archive.py 는 result.md 와 findings-pre-merge.yaml 의 파일 계약을 읽는다(RC9). 차등 테스트 스크립트와 스위트 잠금은 spec-distill merge_check 와 함께 쓰는 shared 코드이고 kill switch 이름에 qg 가 박혀 있다(RC10). devbrew 의 플러그인을 가로지르는 락은 qg 차등 테스트가 고를 때만 돈다(RC11). project-init 템플릿도 qg 를 안내한다(RC15). 유지 부담을 줄이는 효과는 이 결합을 빼고 계산해야 맞다."
  - name: "기능 단위 대체 지도(남길 넷 + 사용자가 짚지 않은 기능)"
    rationale: "사용자가 남길 기능으로 고른 넷 말고도 qg 에는 기능이 있다. 보안 리뷰어의 fail-closed(빠지면 판정이 angle-absent), e2e 앱 걷기, 비밀값 스캔, 범위 모드(session · branch · paths · topic · range), 조건부 전문 리뷰어 다섯이다(RC14). 이것들이 어디로 갈지는 아무도 묻지 않았다. 바깥 후보에는 겹치는 부분이 있다. 기본 /code-review 는 --comment 로 PR 인라인 코멘트를 달고 범위를 커밋 구간으로 받는다(E1). codex-plugin-cc 는 /codex:review --base 와 adversarial-review 를 준다(E4). 차등 테스트와 출처 가린 재비판은 바깥 대응물을 찾지 못했다(이번 조사 범위 안에서)."
  - name: "후보 자격 잣대(관리됨 · 개인 관리 · 과금 · 실행 위치 · 텔레메트리)의 운용 정의"
    rationale: "seed 는 잣대를 정하지 않았다. 그런데 걸리는 실례가 이미 있다. ultrareview 는 usage credits 로 따로 과금되고, Anthropic 클라우드에 레포 묶음을 올린다(E2). 제3자 서버는 아니지만 'Claude Code 밖' 인지가 애매하다. superpowers 는 개인과 회사가 섞인 관리 형태다(E6). 이미 기대는 바깥 것의 목록도 흩어져 있다. superpowers · pr-review-toolkit · herdr-core 는 dependencies.md 에 있고, codex CLI 는 dependencies.md 에 없다(RC13). 잣대를 먼저 적지 않으면 후보 판정이 매번 달라진다."
  - name: "텔레메트리 · 비필수 트래픽 끄기와 그 대가"
    rationale: "사용자 원칙은 '끄고 못 끄면 뺀다' 다. 지금 codex 러너는 web_search 는 끄지만 analytics 를 끄는 설정은 넘기지 않는다(RC7). codex 에는 analytics.enabled 키가 있고 otel 은 사용자 수준 설정에서만 바뀐다(E5). 끄기 자체가 기능을 끄기도 한다. CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC 을 켜면 ultrareview 의 PR 게시가 막힌다(E2). 후보마다 '끌 수 있는가' 와 '끄면 무엇을 잃는가' 가 따로 필요하다."
  - name: "가장자리 사고 원장(현 구현의 실패 모드 vs 바깥 것의 실패 모드)"
    rationale: "재검토 이유 넷 가운데 하나가 가장자리 사고다. 확인한 실례가 있다. 감지기는 timeout 바이너리를 요구하는데 러너는 그것을 쓰지 않는다(RC6, 낡은 게이트). 큰 diff 대응은 모델이 판단해 나눠 돌리는 것뿐이다(RC5). seed 에 적힌 열린 이슈(#409 · #392 · #405)도 같은 축이다. 바깥 후보의 실패 모드도 같은 표에 올려야 비교가 된다. ultrareview 는 거부하거나 세션이 끝나면 게시가 사라진다(E2). codex-plugin-cc 의 review gate 는 사용량을 빠르게 소진한다(E4)."
  - name: "범위 경계 — artifact-critique 처분"
    rationale: "재검토 범위가 문서 비평까지인지는 묻지 않았다. 레포로 보면 artifact-critique 는 독립 루프다. agent 둘, 별도 합성기, 별도 codex 러너가 있고, spec-distill 은 이것을 부르지 않으며 다른 문서 리뷰 엔진(shared/docreview)을 쓴다(RC12). qg 를 없애는 선택지를 열었으니, 이 스킬을 옮길지 · 없앨지 · docreview 와 합칠지가 범위 질문으로 떠야 한다."
  - name: "이행 경로 · 산출물 모양"
    rationale: "산출물 모양(부품별 유지 · 교체 표인지, 교체 구현까지인지)이 정해지지 않았다. spec-distill dependencies.md 는 qg 판(19.0.0 · 18.1.0)에 따라 동작이 갈린다고 적는다(RC13). 판 올림 규칙과 설치본 갱신까지 걸리므로 단계적으로 옮길지 한 번에 바꿀지가 별도 축이다."
neglect_flag: true
neglected_dimensions:
  - "소비자 · 공유 코드와의 결합(없앨 때 함께 움직이는 범위)"
  - "기능 단위 대체 지도 — 보안 fail-closed · e2e 걷기 · 비밀값 스캔 · 범위 모드"
  - "텔레메트리 · 비필수 트래픽 끄기와 그 대가"
confidence: 0.7
evidence:
  - url: "https://code.claude.com/docs/en/code-review-local.md"
    supports: alternative
    claim: "로컬 /code-review 는 세션 안에서 돌고 플랜 사용량에 든다. 대상은 PR · 브랜치 · 경로 · 커밋 구간이다. --comment 로 GitHub PR 에 인라인 코멘트를 단다. CLAUDE.md 만 따르고 REVIEW.md 는 읽지 않는다. 생성 파일을 거르는 장치는 문서에 없다. 번들 skill 이라 같은 이름의 skill 로 바꿔 끼울 수 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/ultrareview.md"
    supports: alternative
    claim: "ultrareview 는 Anthropic 클라우드에서 여러 agent 가 돌고 찾은 것을 검증하는 리뷰다(research preview). 무료 3회는 계정당 한 번만 주고, 그 뒤에는 한 번에 약 $5–25 를 usage credits 로 낸다. 브랜치 리뷰는 레포 묶음을 올린다. 기본 500 changed files · 8,000 changed lines 를 넘는 diff 는 거부한다. CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC 을 켜면 PR 게시가 막힌다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/code-review-customize.md"
    supports: both
    claim: "생성 파일 · lock 파일을 건너뛰는 방법(REVIEW.md 의 Do not report)은 GitHub 에서 도는 관리형 Code Review 서비스에만 있다. 로컬 /code-review 는 REVIEW.md 를 읽지 않는다. 이슈 #277(REVIEW.md 를 검수 기준으로)과도 닿는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex-plugin-cc/HEAD/README.md"
    supports: alternative
    claim: "OpenAI 공식 Claude Code 플러그인이다. /codex:review 와 /codex:adversarial-review 는 읽기 전용이고, --base <ref> 와 background 실행을 받는다. ChatGPT 구독(무료 포함)이나 API 키와 Node 18.18+ 가 필요하다. README 에는 텔레메트리 · 라이선스 · 생성 파일 · 크기 한도 언급이 없다. 선택 기능인 review gate(Stop hook)는 사용량을 빠르게 소진할 수 있다고 경고한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://developers.openai.com/codex/config-reference"
    supports: current
    claim: "codex 설정에 analytics.enabled 불리언이 있다. 설정하지 않으면 클라이언트 기본값을 쓴다(기본값이 무엇인지는 결과에 없었다). otel 키는 프로젝트 .codex/config.toml 에서는 무시되고 사용자 수준 설정에서만 먹는다. -c 로 한 번만 덮어쓸 수 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://ossinsight.io/analyze/obra/superpowers"
    supports: both
    claim: "superpowers 는 Jesse Vincent(obra)와 Prime Radiant 가 만들었다고 2차 자료에 적혀 있다(MIT, 상용 지원은 Prime Radiant). 공식 관리자 목록은 찾지 못했다. 개인 관리인지는 1차 자료로 다시 확인해야 한다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://claude.com/plugins/pr-review-toolkit"
    supports: current
    claim: "pr-review-toolkit 은 anthropics/claude-plugins-official 에서 배포되는 Anthropic 플러그인이다. 개인 관리 기준에는 걸리지 않을 공산이 크다. 다만 agent 파일을 직접 확인하지는 않았다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/scripts/doc_paths.py"
    anchor: "DOC_EXTS = (\".md\", \".markdown\", \".rst\", \".txt\", \".adoc\") · def select"
    line: 38
    claim: "select() 는 패턴에 맞더라도 is_doc_file 이 참이고 모델이 읽는 파일이 아닐 때만 뺀다(185행). 나머지는 kept 로 남긴다. 그래서 사용자가 DEVBREW_QUALITY_GATES_DOC_PATHS 에 '*.html' · '*.lock' 을 넣어도 통합 HTML · lock · minified 파일은 리뷰 diff 에 그대로 남는다. 지금 있는 설정 탈출구는 생성 파일에 통하지 않는다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/quality-gates/scripts/review-diff.sh"
    anchor: "제외를 pathspec 으로 빼지 않는다"
    line: 548
    claim: "리뷰 diff 에서 빠지는 것은 셋뿐이다. doc_paths.py 가 고른 문서 경로, git 이 바이너리로 본 경로, untracked 인 qg 자기 산출물(QG_NAMES 허용 목록)이다. 생성 파일 · linguist-generated · 제외 pathspec 을 쓰는 자리는 없다. 제외 pathspec 은 일부러 쓰지 않았다고 주석에 적혀 있다(폴더 아래 경로까지 빠지는 문제 때문)."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "바이너리로 보여 내용 없이 든 바뀐 경로)이 있다 — 기준선이 없는 것이 아니다"
    line: 282
    claim: "생성 파일을 .gitattributes 의 -diff · binary 로 표시하면 review-diff.sh 의 say_binary 가 '리뷰하지 않았다' 로 세고 degraded: yes 를 낸다. SKILL 은 이 경우 Step 4 에 --reason error-axis 를 싣고 그 실행을 clean 으로 보고하지 않는다(292 · 778행). 생성 파일을 내용 없이 빼는 유일한 길이 판정을 not-clean 으로 만든다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/quality-gates/scripts/review-diff.sh"
    anchor: "KEEP_BATCH_N=500 · KEEP_BATCH_CHARS=65536"
    line: 134
    claim: "plugins/quality-gates(tests 제외)에서 '입력 한도|input limit|context limit|생성 파일|linguist-generated|generated' 를 Grep 하면 0건이다. Grep 은 심볼릭 링크를 건너뛰므로 shared 링크 대상은 이 검색에 들지 않았다. 숫자 상수는 이 둘뿐인데, 주석대로 ARG_MAX 를 피하려고 git diff 인자를 나누는 묶음 크기이고 리뷰어 입력의 상한이 아니다. 경고 문구와 입력 한도는 qg 글자에 없다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "diff 가 한 리뷰어에게 너무 크면 파일 묶음으로 나눠 같은 리뷰어를 나란히 부를 수 있다(나눠 돌림)"
    line: 403
    claim: "크기 대응은 모델이 판단해 파일 묶음으로 나눠 돌리는 것뿐이다. 언제 나눌지 정하는 결정론적 기준은 없다. 묶음 하나라도 두 번 실패하면 그 리뷰어 전체가 실패이고, 보안이면 fail-closed 다(474행)."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "Direct codex invocation — no per-call timeout (hang risk accepted"
    line: 240
    claim: "codex 호출에는 시간 상한이 없다. 그런데 shared/codex/detect_codex.sh(85–91행)는 아직 gtimeout|timeout 이 없으면 skip_reason: timeout_binary_missing 을 낸다. 그러면 SKILL 595행대로 codex 가 '모델 다양성 없음' 으로 건너뛰어진다. 쓰지 않는 도구를 요구하는 낡은 게이트이고, 가장자리 사고의 실례다."
    touches: []
    decides: []
  - id: RC7
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "-c 'tools.web_search=false' \\ -c 'web_search=\"disabled\"'"
    line: 254
    claim: "codex 러너는 웹 검색은 명시적으로 끄지만 analytics · otel 을 끄는 설정은 넘기지 않는다. 레포의 plugins · shared 에서 analytics|DISABLE_TELEMETRY|NONESSENTIAL_TRAFFIC|telemetry 를 Grep 하면 plugins/quality-gates/tests/e2e-scenarios.md 한 곳에만 나온다. 텔레메트리를 끄는 일은 지금 구현에도 없다."
    touches: []
    decides: []
  - id: RC8
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "/quality-gates:quality-pipeline range <시작 커밋>..<끝 커밋> --suite-lock '<스위트 잠금 경로>'"
    line: 14
    claim: "지휘자는 에픽 PR 머지 앞마다 qg 를 range 모드와 --suite-lock 으로 부른다. qg 가 깔려 있지 않으면 '품질 게이트 없이 간다' 로 건너뛰고 gate · next · render 에 --no-qg 를 넘긴다(21–23행). 대체 후보는 커밋 구간 범위와 공유 스위트 잠금 자리를 받아야 이 호출부를 그대로 둘 수 있다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/scripts/qg_review_archive.py"
    anchor: "RESULT_NAME = \"result.md\" · PRE_MERGE_NAME = \"findings-pre-merge.yaml\""
    line: 17
    claim: "지휘자의 머지 앞 상태 기계(qg_review_state.py)는 보관 폴더의 result.md(판정 · 범위 · 고칠 목록)와 findings-pre-merge.yaml 두 파일만 읽어 결과를 옮긴다. 대화나 PR 본문은 보지 않는다. qg 를 바꾸면 이 파일 계약도 바뀌거나 어댑터가 필요하다."
    touches: []
    decides: []
  - id: RC10
    path: "shared/test-selection/README.md"
    anchor: "차등 테스트를 끄는 변수는 어느 플러그인에서 불러도 `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 이다"
    line: 9
    claim: "차등 테스트 스크립트 넷은 shared 정본이다. spec-distill merge_check.py 도 run-test-selection.sh · diff-test-results.py 를 직접 쓴다(merge_check.py 50–51행). 그러니 qg 를 없애도 차등 테스트 코드는 spec-distill 쪽에 남는다. qg 이름이 kill switch 와 행 표지(#qg-assign · #qg-rows)에 박혀 있다."
    touches: []
    decides: []
  - id: RC11
    path: "shared/README.md"
    anchor: "두 락 모두 `/quality-gates:quality-pipeline` 의 차등 테스트가 고를 때만 돈다"
    line: 23
    claim: "devbrew 의 플러그인을 가로지르는 락(test_copy_of_contract.sh · test_no_new_duplication.sh)을 돌리는 자리가 qg 차등 테스트뿐이다. qg 는 리뷰 도구이면서 devbrew 자체 테스트 실행의 일부이기도 하다."
    touches: []
    decides: []
  - id: RC12
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "Critique → revise → re-critique loop for one or more NON-CODE artifacts"
    line: 4
    claim: "artifact-critique 는 코드가 아닌 산출물을 비평 → 수정 → 재비평하는 독립 루프다. agent 는 artifact-critic · artifact-adversarial, 합성기는 synthesize_artifact_findings.py, codex 러너는 run_artifact_codex_reviewer.sh 를 따로 쓴다(238 · 284행). 코드 파이프라인과는 model_tier.py(220행), codex 감지, shared adjudication(synthesize_artifact_findings.py 40행 import)을 나눠 쓴다. spec-distill 의 tests 밖 파일은 artifact-critique 를 참조하지 않는다(Grep 0건). spec-distill 은 따로 shared/docreview 엔진(doc-critic · doc-recritic)을 쓴다(shared/README.md 38행). 문서 비평 엔진이 둘 있다."
    touches: []
    decides: []
  - id: RC13
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| superpowers | 7.0.2 | 2026-11-29 | 알림 |"
    line: 18
    claim: "개인 관리 기준을 적용할 '이미 기대는 바깥 것' 이 여러 파일에 흩어져 있다. superpowers 는 알림 강도(없으면 지휘자가 진입에서 멈춘다), herdr-core hc 는 권장(34행)이다. qg 쪽 dependencies.md 18행에는 pr-review-toolkit 이 기록 강도로 있다. codex CLI 는 어느 dependencies.md 에도 없고 실행 중 detect_codex.sh 로만 확인한다. 같은 파일 19행에는 spec-distill 이 qg 판(19.0.0 · 18.1.0)에 따라 동작이 갈린다는 사실도 있다."
    touches: []
    decides: []
  - id: RC14
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "| 정확성 | `pr-review-toolkit:code-reviewer` | 항상 |"
    line: 382
    claim: "탐지 구성은 pr-review-toolkit 리뷰어 다섯(code-reviewer 는 항상, 나머지 넷은 조건부)과 자체 security-reviewer 다. 보안 각도는 fail-closed 라서 빠지면 not-certified(angle-absent) 다(474행). 출처 가린 재비판은 자체 agent code-recritic 이 맡는다(agents/code-recritic.md 38행 '출처를 모르는 재비판자'). 보안 fail-closed · e2e 걷기(1614–1618행) · 비밀값 스캔은 사용자가 남길 넷에 들지 않았고, 어떻게 처분할지 묻지 않았다."
    touches: []
    decides: []
  - id: RC15
    path: "plugins/project-init/templates/shared/pr-process.md"
    anchor: "**quality-gates** (설치 시): PR 을 연 뒤 `/quality-gates:quality-pipeline` 을 직접 실행하면"
    line: 78
    claim: "project-init 이 다른 레포에 깔아 주는 PR 절차 템플릿이 qg 를 안내한다. qg 를 바꾸거나 없애면 devbrew 를 설치해 쓰는 다른 레포의 문서에도 영향이 간다."
    touches: []
    decides: []
```

## orchestrator 에게 남기는 메모

- **neglect_flag 를 true 로 낸 근거.** 원장의 focused_dimension 은 null 이다. 이 플래그는 원장이 한 차원에 몰려서가 아니라 seed 자체의 기울기 때문에 켰다. seed 는 '바깥 대체 후보 찾기' 쪽으로 기울어 있고, 위 세 차원(소비자 · 공유 코드 결합, 짚지 않은 기능, 텔레메트리 대가)을 언급하지 않는다. 이것을 neglect 로 볼지는 orchestrator 가 판단한다.
- **사용자에게 물어야 할 것 하나.** `/code-review ultra` 가 따로 과금된다는 것을 오늘 1차 자료로 확인했다(E2). seed 의 규칙대로 이것이 「따로 돈 내는 서비스」 기준에 걸리는지 물어야 한다. 함께 물을 것이 있다. 레포 묶음을 Anthropic 클라우드에 올리는 것이 「Claude Code 밖」 에 드는가.
- **RC4 의 한계.** 검색 도구가 심볼릭 링크를 건너뛰므로 '0건' 은 하한이다. shared 링크 대상까지 확정하려면 `git ls-files` 기반으로 한 번 더 확인해야 한다.

## 읽은 파일

- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/docs/superpowers/intent/2026-12-07-qg-rethink-intent.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/review-diff.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/doc_paths.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/run_codex_reviewer.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/shared/codex/detect_codex.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/skills/quality-pipeline/SKILL.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/skills/artifact-critique/SKILL.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/spec-distill/skills/epic-conductor/references/qg-review.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/spec-distill/scripts/qg_review_archive.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/shared/README.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/shared/test-selection/README.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/spec-distill/dependencies.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/dependencies.md
~~~~

### 조사 5 — repo-researcher · R1 · 묶음 1

~~~~
**조사 범위와 한계**
- 구현 본문을 읽고 적었다. 목차와 description 만 보고 적은 주장은 없다.
- 심볼릭 링크로 실린 파일은 `shared/` 원본을 직접 읽었다. 읽은 원본은 `shared/deps/check_deps.py`, `shared/codex/detect_codex.sh`, `shared/codex/runner_common.sh`, `shared/python/devbrew-python.sh`, `shared/suite-lock/README.md`, `shared/settings/repo_defaults.py` 다.
- 레포 전체 `cat`/`ls` 는 하지 못했다. 이 세션에 Bash 가 없어 Grep · Glob · Read 만 썼다. 링크 파일 수는 하한이다.
- `awk` · `sed` · `mktemp` 같은 표준 유닉스 도구는 이름별로 모으지 않았다. 아래 외부 목록은 플러그인 문서나 코드가 의존으로 이름을 대는 것이다.
- `plugin.json` 3개와 `.claude-plugin/marketplace.json` 에는 `dependencies` 키가 없다. 스스로 선언하지 않는다고 밝힌 곳은 spec-distill README Prerequisites 의 superpowers 줄이다.
- `touches` 와 `decides` 는 받은 열린 결정이 없어 모두 빈 배열이다.

```yaml
repo_claims:
  # ===== (1) 의존을 선언하는 자리 =====
  - id: RC1
    path: "shared/deps/check_deps.py"
    anchor: "def entry / def _measure_row / FIXES / STRENGTHS = (\"멈춤\", \"알림\", \"기록\")"
    line: 230
    claim: >
      의존 판독의 공통 구현이다. 플러그인마다 scripts/check_deps.py 링크로 실린다.
      `entry --need` 는 표의 최소 판과 지금 판을 견준다. `멈춤` 행이 없거나 낮거나 판을 못 뽑으면 `[devbrew-deps] 멈춤` 줄을 내고 rc 3 이다.
      `알림` 행은 알리고 진행하고, `기록` 행은 적기만 한다.
      재는 이름은 python · python-hook · git · gh · claude-code(`claude --version`) · PyYAML · superpowers(skill 기준 폴더 경로의 `superpowers/<판>/skills` 에서 판을 읽음) · quality-gates(옆 플러그인의 plugin.json 판)다.
      FIXES 에 설치 안내 문구가 있는 것은 python · git · gh 셋뿐이다.
    touches: []
    decides: []
  - id: RC2
    path: "plugins/quality-gates/dependencies.md"
    anchor: "| 이름 | 최소 판 | 잰 날짜 | 강도 | 없을 때 | 표 (python · git · gh · claude-code · pr-review-toolkit)"
    line: 14
    claim: >
      quality-gates 의 의존 표다. python · git · gh 는 `멈춤` 이다.
      gh 는 quality-pipeline 진입에서 멈춘다. 게시 전에 인증을 확인하고(`gh auth status --active --hostname`), 실패하면 `failed: gh-unauthenticated` 로 알린다.
      SSH 꼴 origin 은 `ssh -G` 로 별칭을 풀고, ssh 가 없으면 멈춘다.
      claude-code 는 `기록` 이다. pr-review-toolkit 은 판 칸이 `—` 인 `기록` 행이다. 없으면 그 리뷰어를 건너뛰고 나머지로 진행한다.
      codex · curl · pgrep · 브라우저 MCP 는 이 표에 없고 README 와 SKILL 에만 있다.
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/dependencies.md"
    anchor: "의존 표: python · PyYAML · git · gh · superpowers · quality-gates · claude-code, 그리고 `## 세션 기록` · `## 권장 도구`"
    line: 14
    claim: >
      spec-distill 의 의존 표다.
      python · git · gh 는 `멈춤` 이다. gh 는 지휘자 · 로드맵 흐름에서 멈추고, 로드맵 잡기 끝맺음의 PR 열기 · 머지는 건너뛴 뒤 직접 하라고 알린다.
      PyYAML 은 `알림` 이다. 없으면 리뷰 상태의 「돌아옴」 이 합치기 전 지적 목록 대신 result.md 의 고칠 목록에서 옮겨지고, 그렇다고 알린다.
      superpowers 는 `알림` 이다. 없으면 컨텍스트 쌓기는 brief 까지 만들고 끝 질문으로 끝내며(brainstorming 으로 넘기지 않는다), 지휘자는 진입에서 멈춘다. 로드맵 잡기는 superpowers 없이도 돈다.
      quality-gates 는 `알림` 이다(최소 19.0.0). 없으면 지휘자의 qg 자리 둘이 「품질 게이트 없이 간다」를 알리고 진행한다.
      깔린 qg 가 19.0.0 보다 낮으면 qg 가 옛 판의 조언 단계를 그대로 돌리는데 지휘자는 그 결과를 읽지 않아 비용만 든다.
      깔린 qg 가 18.1.0 보다 낮으면 `--suite-lock` 을 모르는 인자로 보고 시작에서 멈춘다.
      `## 세션 기록` 절은 Claude Code 세션 기록 파일의 칸(isSidechain · AskUserQuestion · toolUseResult · permissionDecision · entrypoint · timestamp)에 기댄다고 적는다. 확인한 판은 2.1.296–2.1.327 이고 `check_deps.py` 가 재지 않는다.
      `## 권장 도구` 절은 herdr-core(`hc`)를 권장으로 적는다. 없으면 하위 agent 길로 돈다.
    touches: []
    decides: []
  - id: RC4
    path: "plugins/project-init/dependencies.md"
    anchor: "| python | … | python-hook | … | claude-code |"
    line: 14
    claim: >
      project-init 은 python(진입 멈춤) · python-hook(바닥 미만이면 훅이 알림 없이 자기만 건너뜀) · claude-code(기록) 셋만 적는다. gh 와 git 은 쓰지 않는다고 README 가 밝힌다.
      진입 SKILL 은 `check_deps.py entry --need python` 으로 확인한다(`plugins/project-init/skills/project-init/SKILL.md:30`).
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/README.md"
    anchor: "## Prerequisites (superpowers · quality-gates · project-init · gh CLI · herdr-core · codex CLI)"
    line: 434
    claim: >
      README 의 요구 사항 절이다. 줄마다 선언과 없을 때 동작을 적는다.
      superpowers(외부): 없으면 context-build 는 brief 를 완료하고 끝 질문(확정하고 끝낸다 · 확정 목록 수정 · brief만 종료)으로 끝낸다. 지휘자와 손 절차는 진입에서 멈춘다. plugin.json `dependencies` 로 선언하지 않는 이유는 「없으면 이 플러그인 전체가 꺼져 컨텍스트 쌓기도 돌지 않는다」 다.
      quality-gates(optional): 지휘자가 담당자를 시켜 `/quality-gates:quality-pipeline range <시작>..<끝> --suite-lock '<경로>'` 를 부른다. 없으면 자리마다 알리고 진행한다.
      project-init(optional): 지휘자 상태 브랜치를 만들기 전에 `docs/git-workflow/branch-strategy.md` 의 이름 정규식을 읽는다. 문서가 없으면 그대로 만든다.
      gh CLI(필수): PR 캐시 채우기 · 머지됨 판정 · 로드맵 끝맺음 PR. 없으면 gh 를 쓰는 진입에서 멈춘다.
      herdr-core(권장): 없으면 하위 agent 로 돈다. 판은 재지 않는다.
      codex CLI(optional): 문서 리뷰 엔진 라운드의 병렬 co-reviewer 다. 없거나 auth 가 없으면 Claude-only 로 degrade 하고 알린다. kill switch 는 `DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1` 이다.
      PyYAML 은 Python 3 줄 안에 적혀 있다.
      이 플러그인에는 훅이 없다.
    touches: []
    decides: []
  - id: RC6
    path: "plugins/quality-gates/README.md"
    anchor: "## 사전 요건 / **Prerequisites (optional dependency):** pr-review-toolkit"
    line: 396
    claim: >
      gh CLI(필수) · ssh(SSH 꼴 origin 일 때만) · Python 3 · e2e 용 `curl` · `pgrep` / `ps` · 브라우저 자동화 MCP(있으면 좋고, 없으면 그 시나리오는 걸을 도구가 없다고 판정 줄에 남는다)를 적는다.
      pr-review-toolkit 은 표(405–410줄)와 217–219줄 모두에 optional 로 적혀 있다. 미설치면 그 리뷰어가 unavailable 로 degrade 하고 loud log 를 남기며 계속한다. security-reviewer 와 code-recritic 은 영향이 없다.
      codex 의 전제는 이 절이 아니라 SKILL 의 codex 절(RC12)과 kill switch 표에 있다.
    touches: []
    decides: []
  - id: RC7
    path: "plugins/project-init/README.md"
    anchor: "## 통합 (commit-commands · superpowers · quality-gates) / ## Prerequisites"
    line: 106
    claim: >
      「다른 플러그인과 함께 동작」 이라고 commit-commands(`/commit` · `/commit-push-pr` 이 CLAUDE.md 룰을 읽음) · superpowers(`using-git-worktrees` 가 docs 의 브랜치 규칙을 따름) · quality-gates(`/quality-gates:quality-pipeline` 수동 기동)를 적는다.
      이 플러그인이 그것들을 부르는 코드는 찾지 못했다. 설명만 있고 실행 의존은 아니다.
      훅은 `devbrew-python.sh` 로 Python 3.12 이상을 찾고, 못 찾으면 훅을 건너뛴다(`plugins/project-init/hooks/hooks.json`, `shared/python/devbrew-python.sh` 의 FLOOR_MAJOR/MINOR).
    touches: []
    decides: []

  # ===== (1) superpowers =====
  - id: RC8
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "### 1.5 의존 확인 / `superpowers 확인 — skill 목록에 superpowers: 로 시작하는 skill 이 하나도 없으면 …`"
    line: 39
    claim: >
      지휘자 진입은 `check_deps.py entry --need python,git,gh` 를 돈다. superpowers 는 이 펜스가 아니라 skill 목록에서 `superpowers:` 로 시작하는 skill 이 하나라도 있는지로 확인한다.
      하나도 없으면 `[spec-distill] epic-conductor 멈춤 — superpowers 가 필요하다 — Claude Code 의 /plugin 에서 superpowers 를 설치한 뒤 다시 부른다` 를 내고 멈춘다.
      손 절차 `references/conducting-manual.md:6` 도 같은 문장으로 시작 전에 멈춘다.
      `check_deps.py entry` 의 `--need` 에는 superpowers 와 quality-gates 가 어느 SKILL 에도 들어 있지 않다. 두 행은 `measure` 가 판을 기록할 때만 쓰인다.
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "### 6. 통합 리뷰어 — `REVIEW_REQUEST` 는 superpowers:requesting-code-review 의 리뷰 요청 틀(code-reviewer.md)을 이 PR 로 채운 글"
    line: 124
    claim: >
      superpowers:requesting-code-review 의 `code-reviewer.md` 틀에서 무엇을 · 왜 · 범위 칸만 빌려 채운다. 그 skill 이 스스로 부르는 agent 는 부르지 않는다.
      실제 리뷰는 `spec-distill:integration-reviewer`(Read · Grep · Glob 만 가짐)를 센 등급으로 부른다.
      superpowers 가 없으면 진입 단계(RC8)에서 이미 멈추므로 이 자리에 오지 못한다.
    touches: []
    decides: []
  - id: RC10
    path: "plugins/spec-distill/references/"
    anchor: "superpowers:* 부르는 자리 — conducting-manual.md:12-26 · conducting-step-3.md:16 · conducting-step-4.md:12 · conducting-step-5.md:6-16 · conductor-dispatch.md:50,153 · walk-table.md:7-13 · brief-handoff.md:16 · epic-handoff.md:7,24"
    line: 0
    claim: >
      지휘 절차가 이름으로 부르는 superpowers skill 은 열한 개다.
      brainstorming · writing-plans · using-git-worktrees · dispatching-parallel-agents · subagent-driven-development · executing-plans · systematic-debugging · requesting-code-review · receiving-code-review · verification-before-completion · finishing-a-development-branch.
      모두 skill 이름 글자가 절차 문서에 박혀 있고 코드가 호출하는 것은 없다. 모델이 Skill 도구로 부른다.
      없을 때는 지휘자가 시작 전에 멈춘다(RC8). 단계 중간에 일부 skill 만 없을 때의 대체 동작은 문서에 없다.
      `conductor-dispatch.md:50` 은 finishing-a-development-branch 의 머지 메뉴에서 「브랜치 그대로 두기」(3번)를 고르는 조건이고, 이 메뉴의 글자(번호)에 기댄다.
    touches: []
    decides: []
  - id: RC11
    path: "plugins/spec-distill/skills/context-build/references/finishing.md"
    anchor: "#### B-1 — superpowers 가용성 분기 / 규약의 거처 (brainstorming 운반 문장)"
    line: 442
    claim: >
      context-build 와 roadmap-draft 는 brief 를 `Skill superpowers:brainstorming` 으로 넘기는 운반 문장을 만든다(finishing.md:563, roadmap-draft/SKILL.md:250). `references/brief-handoff.md` 를 읽으라는 지시가 문장에 든다.
      superpowers 가 없으면 B-1 로 간다. 크래시나 spec-mode 대체는 금지이고, 선택지 셋의 끝 질문 「확정하고 끝낸다 · 확정 목록 수정 · brief만 종료」 를 띄운다. 나눈 일이면 첫 선택지가 「확정하고 이어서 로드맵 잡기」 로 바뀐다.
      `spec-review` SKILL 의 `description` 도 brainstorming 직후 · writing-plans 직전에 쓰라고 한다(`skills/spec-review/SKILL.md:4-5`).
      「이 에픽 다시 설계」 갈래는 Skill superpowers:brainstorming 을 다시 시작한다(같은 파일 713줄).
    touches: []
    decides: []
  - id: RC12
    path: "plugins/spec-distill/scripts/workflow_superpowers.py"
    anchor: "TASK_HEAD = \"### Task\" · _COMPLETE_RE = Task ([0-9]+): complete · _COMMITS_RE · RULING_MARK"
    line: 23
    claim: >
      코드가 superpowers 산출물의 글자 모양을 직접 읽는 자리다. superpowers 계획의 `### Task` 머리와 SDD 원장의 `Task N: complete` · `commits <a>..<b>` · `Ruling:` 줄을 읽는다. `check_bundle_coverage.py` · `job_results.py` · `start_bundle.py` · `team_files.py` · `team_write.py` · `conductor_state.py` 가 이 모듈을 쓴다.
      superpowers 판이 이 모양을 바꾸면 파싱이 조용히 비거나 어긋날 수 있다. 판 감지나 degrade 는 없다.
      `shared/settings/repo_defaults.py:23-25` 는 superpowers 의 기본 폴더(`docs/superpowers/specs/` · `docs/superpowers/plans/` · SDD 작업 폴더 `.superpowers/sdd/`)를 글자로 박는다. 이 기본값은 레포 설정으로 바꿀 수 있다.
    touches: []
    decides: []

  # ===== (1) pr-review-toolkit =====
  - id: RC13
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "| 정확성 | `pr-review-toolkit:code-reviewer` | … 시작 구성 표 / `subagent_type: \"pr-review-toolkit:<리뷰어>\"` / `If pr-review-toolkit is not installed, continue and print …`"
    line: 380
    claim: >
      외부 리뷰어 다섯을 `Agent({subagent_type: \"pr-review-toolkit:<리뷰어>\"})` 로 부른다: code-reviewer(항상) · pr-test-analyzer(테스트 파일 변경) · silent-failure-hunter(에러 처리 변경) · type-design-analyzer(새 타입) · comment-analyzer(주석 대량 변경). 조건은 SKILL 표에 있다.
      호출마다 등급 모듈(센 바닥)의 model · effort 를 싣고, 그 플러그인 정의의 `model:` 을 덮는다(508–516줄).
      미설치면 `> [quality-gates] specialist <X> unavailable (<plugin> 미설치) — degraded coverage` 를 찍고 계속한다.
      실패한 리뷰어는 한 번 다시 부르고, 두 번째도 실패하면 끝 줄에 `실패: <리뷰어>` 로 알리고 판정을 막지 않는다. 처분은 `fail-open · disclosure=실패` 다(518–521줄).
      보안 리뷰어(`quality-gates:security-reviewer`)는 같은 플러그인의 것이고 fail-closed 다. 두 번 실패하면 `security: absent(source-failed)` 로 `not-certified (angle-absent)` 가 된다(474줄).
      표 아래 문장에서 「이 세션에서 쓸 수 있는 다른 읽기 전용 리뷰 agent」 를 근거를 적어 더할 수 있다. 설치된 다른 플러그인에 따라 달라지는 동적 의존이다.
    touches: []
    decides: []

  # ===== (1) codex =====
  - id: RC14
    path: "shared/codex/detect_codex.sh"
    anchor: "emit_skip 'kill_switch' | 'inside_codex_sandbox' | 'not_installed' | 'auth_missing' | 'timeout_binary_missing' | 'version_unreadable' | 'known_bad_version' | 'version_below_floor'"
    line: 59
    claim: >
      codex 가용성 판정의 정본이다. 항상 rc 0 이고, 쓸 수 없으면 `codex_available: false` 와 `skip_reason:` 을 낸다. 판정은 이 순서다.
      kill switch 변수(`codex-killswitch.conf` 에서 읽음)가 1 이면 끈다.
      `CODEX_SANDBOX` 나 `CODEX_SESSION_ID` 가 있으면 재귀 방지로 끈다.
      `command -v codex` 가 절대경로를 못 내면 `not_installed`, `CODEX_API_KEY` · `OPENAI_API_KEY` · `~/.codex/auth.json` 이 모두 없으면 `auth_missing` 이다.
      `gtimeout` 이나 `timeout` 이 없으면 `timeout_binary_missing`, 버전에서 semver 를 못 읽으면 `version_unreadable` 이다.
      0.120.0–0.120.2 는 `known_bad_version`, 0.118.0 미만은 `version_below_floor` 다(stdin prompt `codex exec -` 가 0.118.0 에서 생겼다).
      quality-gates 와 spec-distill 의 `scripts/detect_codex.sh` 는 이 파일의 상대 링크이고, 형제 파일 `codex-killswitch.conf` 만 플러그인마다 다르다.
      codex 호출 자리는 셋이다. `plugins/quality-gates/scripts/run_codex_reviewer.sh:249` 와 `run_artifact_codex_reviewer.sh:139` 는 `codex exec -` 를 부르고, `shared/docreview/scripts/run_docreview_codex_reviewer.sh:489` 도 같다.
      러너는 `codex_profile` 설정이 있으면 `-p` 로 넘기고(`shared/codex/runner_common.sh:103-125`), 설정을 못 읽어도 codex 실행을 막지 않는다.
    touches: []
    decides: []
  - id: RC15
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**다른 전제 각도 — codex (사용 가능하면 부른다).** … `[quality-gates] codex 리뷰 미실행 (<사유>) — 이 리뷰에는 모델 다양성이 없었다 (degraded).`"
    line: 563
    claim: >
      `detect_codex.sh` 가 참이면 `run_codex_reviewer.sh <diff> <project_dir> <산출물> [--range <start> <end>]` 를 부른다.
      거짓이면 사유를 `[quality-gates] codex 리뷰 미실행 (<사유>) — 이 리뷰에는 모델 다양성이 없었다 (degraded).` 로 보이고 계속한다. codex 는 보조라서 판정을 막지 않는다.
      러너는 `codex_failed: true` YAML 을 써서 fail-open 으로 degrade 한다. 러너 헤더에 `consumer=orchestrator · fail-open · disclosure=banner` 라고 적혀 있다.
      러너가 rc 3 으로 끝나면(산출물 경로에 못 씀) 호출자가 산출물을 지운 뒤 읽는다.
      `artifact-critique` 도 같은 방식으로 codex 를 조건부로 부른다(`plugins/quality-gates/skills/artifact-critique/SKILL.md:208-261`). 못 쓰면 비평자만으로 돌고, 감지기 실행 자체가 실패하면 「미가용」 이 아니라 감지기가 안 돈 것으로 따로 알린다.
      끄는 길은 `DEVBREW_QUALITY_GATES_DISABLE_CODEX=1` 이다.
    touches: []
    decides: []
  - id: RC16
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "DETECT_OUT=\"$(bash \"$SD/scripts/detect_codex.sh\")\" || true  (spec-review:403 · reviewing-brief:418 · intent-sync:656)"
    line: 403
    claim: >
      spec-distill 의 문서 리뷰 엔진 세 진입(spec-review · reviewing-brief · intent-sync)이 같은 `detect_codex.sh` 로 codex 를 병렬 co-reviewer 로 조건부로 부른다.
      러너는 `shared/docreview/scripts/run_docreview_codex_reviewer.sh` 다. 없으면 Claude-only 로 degrade 하고 loud advisory 를 낸다. kill switch 는 `DEVBREW_SPEC_DISTILL_DISABLE_CODEX` 다(README:449).
    touches: []
    decides: []

  # ===== (1) gh · git · ssh · hc =====
  - id: RC17
    path: "plugins/spec-distill/scripts/gh_repo.py"
    anchor: "STOP_NO_GH · gh_exe() · stop_for() · docstring `spec-distill 의 스크립트와 문서 bash 펜스가 gh 를 부르는 한 곳`"
    line: 38
    claim: >
      spec-distill 이 gh 를 부르는 단일 자리다. `gh` 가 없으면 `GhStop(\"gh 가 없다 — devbrew 는 gh 를 필수로 쓴다. https://cli.github.com 에서 설치한다\")` 로 rc 3 멈춤이다.
      인증 실패는 `gh auth login --hostname <host>` 안내, GitHub 이 아닌 origin 은 「origin 이 GitHub 인 레포만 지원한다」 로 멈춘다.
      호출마다 `-R <host>/<owner>/<repo>` 를 origin 에서 도출해 붙인다. `GH_REPO` · `GH_HOST` 가 설정돼 있으면 알림만 낸다.
      하위 명령은 slug · pr-number · pr-open · pr-create · pr-identity · merge-ways · pr-checks · pr-merge 다.
      `conductor_ledger.py` 의 `pr-handoffs` · `audit` · `review-pack` · `pr-refresh` · `pr-record` 도 gh 를 부른다(README:165).
      지휘 절차서가 글로 적은 PR 열기도 gh 를 직접 부른다(`conducting-step-4.md:6`).
      머지 큐나 보호 규칙은 `gh` 로 원격에서 읽고, 읽지 못하면 없는 것으로 보고 알린다(`conducting-step-5.md:13`).
    touches: []
    decides: []
  - id: RC18
    path: "plugins/quality-gates/scripts/gh-repo.sh"
    anchor: "exit 4 — gh 가 없다 · exit 3 — origin 이 없거나 … `ssh -G` 로 풀지 못했다"
    line: 24
    claim: >
      quality-gates 의 gh 입구다. gh 가 없으면 rc 4, origin 을 못 읽거나 ssh 가 없어 SSH 꼴 호스트를 못 풀면 rc 3 이다.
      gh 를 실제로 쓰는 곳은 `discover-spec.sh:220` 의 `gh pr view` 와 `publish-comment.sh` 의 `gh auth status` · `gh pr view` · `gh api` · `gh pr comment` 다.
      인증 실패는 `failed: gh-unauthenticated` 또는 `skipped:` 줄로 알린다.
      `/quality-gates:artifact-critique` 는 gh 를 쓰지 않아 진입이 `--need python,git` 만이다(SKILL:35).
    touches: []
    decides: []
  - id: RC19
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**hc 가 있다는 것.** … 둘 중 하나라도 없으면 하위 agent 길로 간다"
    line: 17
    claim: >
      herdr-core(`hc`)는 `$HC_TERMINAL_ID` 가 있고 `hc` 명령이 있을 때만 쓴다. 하나라도 없으면 「herdr 가 없어 하위 agent 로 보낸다」 를 한 줄 알리고 하위 agent 로 보낸다. 설치를 요구하거나 멈추지 않는다.
      hc 를 쓰는 곳은 `hc run --bg --json …` 로 세션 띄우기(91줄), `hc send` 로 답 · 고침 보내기(134줄), `hc ls --json --all` 로 살아 있는 담당자 읽기(`scripts/conductor_sync.py:479-491`, `shutil.which(\"hc\")` 없으면 「hc 없음」 구간 건너뜀), `hc rm` 으로 끝난 터미널 치우기다.
      hc 명령 문법은 매번 `hc --skill` 에서 읽는다고 적어 판 고정이 없다.
      hc 가 있는데 세션으로 못 보내면 하위 agent 로 곧장 가지 않고 `AskUserQuestion` 으로 묻는다(19줄).
    touches: []
    decides: []

  # ===== (1) 웹 도구 · MCP · 패키지 · 기타 =====
  - id: RC20
    path: "plugins/spec-distill/agents/open-researcher.md"
    anchor: "tools: Read, Grep, Glob, WebSearch, WebFetch (open-researcher · coverage-mapper · blind-spot-prober · steelman-builder · doc-critic-web)"
    line: 5
    claim: >
      웹 도구는 Claude Code 내장 WebSearch · WebFetch 를 agent `tools:` 에 선언한 것이고, 외부 패키지나 MCP 가 아니다. 쓰는 agent 는 open-researcher · coverage-mapper · blind-spot-prober · steelman-builder · doc-critic-web(공유 정본 `shared/docreview/agents/doc-critic-web.md` 사본)이다.
      kill switch `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1` 이면 orchestrator 가 dispatch 직전에 `web_disabled: true` 를 실어 codebase 근거만 쓰게 하고 `[spec-distill] web 비활성 — coverage-mapper가 codebase 근거만 사용` 을 낸다(`context-build/SKILL.md:436-441`).
      steelman 은 web 이 없으면 게이트 실패로 떨어뜨리지 않고 `steelman 자동 생략` advisory 후 수동 의심 게이트로 바꾼다(`context-build/references/steelman.md:134-140`).
    touches: []
    decides: []
  - id: RC21
    path: "plugins/quality-gates/references/e2e.md"
    anchor: "**걸을 도구** — `웹 UI` 는 이 세션의 도구 목록에 페이지를 열고 접근성 트리 스냅숏을 돌려주는 브라우저 자동화 도구가 있을 때만 걷는다"
    line: 27
    claim: >
      MCP 서버는 이름으로 박혀 있지 않다. e2e 의 웹 UI 시나리오가 세션 도구 목록(지연 로드 목록 포함)에서 브라우저 자동화 도구를 찾고, 없으면 그 시나리오에 `걸을 도구 없음` 을 표시한다.
      같은 동작을 API 로 확인할 수 있으면 그 시나리오를 따로 만든다. API 는 `curl` 로 `127.0.0.1` 의 승인된 포트만 부른다.
      남은 앱 정리는 `plugins/quality-gates/scripts/e2e-state.sh` 의 `ps -o lstart=` 와 `pgrep -g` 다.
    touches: []
    decides: []
  - id: RC22
    path: "plugins/quality-gates/scripts/synthesize_findings.py"
    anchor: "import yaml  (39줄, try/except 없음)"
    line: 39
    claim: >
      PyYAML 의존의 강도가 자리마다 다르다. `synthesize_findings.py:39` 와 `synthesize_artifact_findings.py:37` 는 모듈 최상단 `import yaml` 이고 try/except 가 없다. PyYAML 이 없으면 합성 단계가 ImportError 로 죽는다. 이 의존은 quality-gates `dependencies.md` 표에 행이 없다.
      반면 `shared/docreview/scripts/docreview_state.py:32-35` 는 `try: import yaml / except ImportError: yaml = None`, `plugins/spec-distill/scripts/qg_review_archive.py:55-61` 은 `_load_yaml()` 이 None 을 낸다. 이쪽은 degrade 한다.
      spec-distill 은 PyYAML 이 없으면 합치기 전 목록 대신 result.md 의 고칠 목록으로 옮기고 `알림 · PyYAML 이 없다 …` 를 낸다.
      `extract_codex_artifact_yaml.py:29` 도 `import yaml` 이다.
    touches: []
    decides: []
  - id: RC23
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 세션 기록"
    line: 22
    claim: >
      외부 의존 하나가 더 있다. Claude Code 가 쓰는 세션 기록 파일(`~/.claude/projects` 아래)을 읽고(대화 내용은 옮기지 않는다), team 형식 로드맵의 사람 줄을 가른다. 문서에 없는 칸이라 판에 따라 바뀔 수 있다.
      바뀌면 판정이 「확인 못 함」 이 되고 지나가는 자리에서 멈춘다. 여는 길은 레포 설정 `human_gate: 끔` 이다.
      재지 못한 것 셋(훅이 채운 답 · 터미널 밖 entrypoint · 글쇠 주입)을 스스로 적어 두었다. 읽는 코드는 `plugins/spec-distill/scripts/session_record.py` 다.
    touches: []
    decides: []

  # ===== (2) qg 를 부르거나 산출물을 읽는 자리 =====
  - id: RC24
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "## 호출 줄 — `/quality-gates:quality-pipeline range <시작 커밋>..<끝 커밋> --suite-lock '<스위트 잠금 경로>'`"
    line: 9
    claim: >
      qg 를 부르는 유일한 문장이다. skill 이름은 `quality-gates:quality-pipeline`, 인자는 `range <시작>..<끝>` 과 `--suite-lock '<경로>'`(늘 붙임)다.
      지휘 세션은 qg skill 을 직접 부르지 않는다. 자리마다 담당자 하나를 `Agent(subagent_type: \"general-purpose\", isolation: \"worktree\", run_in_background: true)` 로 보내 Skill 도구로 부르게 한다(`### 보내는 글` 196줄 · `### 보내기` 213–225줄).
      「skill 목록에 `quality-gates:quality-pipeline` 이 없으면」 알리고 건너뛴다. 이것이 qg 설치 여부의 유일한 검사다. 건너뛴 사실은 `--no-qg` 로 `gate` · `next` · `render` 에 넘긴다(스크립트는 skill 목록을 못 보기 때문).
      qg 가 「모르는 인자」 라고 멈추면 멈춘 줄이 이름으로 든 인자와 그 값(`--suite-lock '…'` 통째)을 빼고 한 번만 다시 부른다. 「두 번 부르지 않는다」 의 유일한 예외다.
      이 규칙은 qg 의 `setup-qg.sh` 가 모르는 인자에서 `❌ 모르는 인자다(Unknown argument): <인자>` 를 내고 exit 2 로 끝나는 것(`plugins/quality-gates/scripts/setup-qg.sh:155-169`)에 기댄다.
      담당자 마지막 보고에는 qg 가 낸 범위 공시 줄 · 판정 줄 · 겹침 줄 · 「빠지거나 줄어든 채 돌았다」 알림을 글자 그대로 옮기게 한다(201줄).
      자리는 둘이다. 머지 앞(에픽 PR 마다 자동, 첫 리뷰 · 좁은 재리뷰)과 이름으로 청함이다.
    touches: []
    decides: []
  - id: RC25
    path: "plugins/spec-distill/scripts/qg_review_archive.py"
    anchor: "def read_archive / _verdict / _range / sections — RESULT_NAME = \"result.md\", PRE_MERGE_NAME = \"findings-pre-merge.yaml\""
    line: 160
    claim: >
      spec-distill 이 qg 산출물을 읽는 코드다. 읽는 파일은 보관 폴더(담당자가 qg 세션 폴더에서 셸 복사한 것)의 `result.md` 와 `findings-pre-merge.yaml` 둘뿐이다.
      `result.md` 에서는 `## ` 머리로 자른 절 이름 `판정` · `범위` · `고칠 목록` 과 그 안의 `### 막는 지적` · `### 차등 회귀` 를 이름으로 읽는다.
      `## 판정` 에서는 `verdict: ` · `reason: ` · `reasons: [a, b]` 줄과 `qg: ` 로 시작하는 줄(판정 줄)을 읽는다. `## 범위` 에서는 `start: ` · `end: ` 를 읽는다.
      판정이 없으면 `qg 가 끝까지 돌지 못했다 — 보관한 결과에 판정이 없다` 이고, start · end 가 호출 줄의 커밋과 앞 8자로 다르면 `결과가 보낸 범위의 것이 아니다(…)` 다. 둘 다 「얻지 못함」 으로 가려 관문을 닫는다.
      `verdict: not-certified` 에 사유가 `trivia` · `scope-empty` 뿐이면 「리뷰할 것 없음」, 그 밖의 사유가 하나라도 있으면 `qg 가 인증하지 못했다 — <사유>` 로 「얻지 못함」 이다.
      막는 지적은 `findings-pre-merge.yaml` 의 `findings[]` 에서 `severity` 가 CRITICAL · IMPORTANT 인 것이다(`file` · `line` · `summary` · `proposed_fix` 칸). 파일이 없거나 PyYAML 이 없으면 result.md 의 고칠 목록 `- ` 줄로 대신한다.
      qg 쪽이 이 계약을 알고 있다. `plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md:9-11` 에 「이 이름을 바꾸면 그쪽도 함께 바꾼다」 가 적혀 있다.
    touches: []
    decides: []
  - id: RC26
    path: "plugins/quality-gates/scripts/verdict.py"
    anchor: "def render / def render_line — `verdict: ` · `reason: ` · `reasons: [..]` 와 판정 줄 `qg: <verdict>[ (<reason>)] · 막는 지적 N · 선택 N · 차등 새 실패 N[ · e2e …] · <sha>`"
    line: 204
    claim: >
      spec-distill 이 읽는 글자의 생산자다. `## 판정` 의 `verdict:` 값은 `clean` · `defect` · `not-certified` 이고, `not-certified` 면 `reason:` 과 선택적 `reasons: [..]` 가 붙는다.
      판정 줄은 `qg: …` 로 시작하는 한 줄이다. `qg_review_state.py` 가 판정 줄을 상태 파일의 `판정 줄` 칸에 글자 그대로 보관한다(`qg_review_file.py:100,205,417`).
      결과 글의 「인증 못 함(<사유>)」 꼬리는 판정 줄이 `qg: not-certified (<사유>)` 로 시작하는지에 기댄다(`qg-review.md:245,303`).
      qg 의 마지막 보고와 PR 코멘트는 같은 판정 줄을 싣는다.
    touches: []
    decides: []
  - id: RC27
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "## 머지 앞 리뷰 상태 / **관문.** / ## 돌아왔을 때 / ### 결과 글 / ## 되돌리기"
    line: 86
    claim: >
      qg 산출물을 쓰는 절차 규칙이다. 지휘자는 옮겨진 `result.md` 의 `## 판정` · `## 범위` 와 담당자 마지막 보고만 읽고 qg 의 다른 파일과 qg 본문은 읽지 않는다(293줄). 예외는 셋이다.
      첫째는 보고 없이 다시 들어왔을 때(50줄 — `### 차등 회귀` 와 `findings-pre-merge.yaml` 읽기). 둘째는 제안을 고르거나 낮춘 지적을 되올릴 때, 셋째는 지적을 후속 PR 이나 지휘 기록에 올릴 때다. 둘째와 셋째는 원문을 `findings-pre-merge.yaml`(없으면 result.md 의 그 줄)에서 읽는다.
      담당자 보고에서 지적 항목의 `plain` · `summary` · `proposed_fix` · `lowered` · `lowered_from` · `lowered_reason` · `severity` 칸과 result.md 의 `### 막는 지적` · `### 제안` · `## 낮춘 지적` · `### 차등 회귀`(「새로 깨진 테스트: <이름>」)를 읽는다.
      종료 코드는 qg 의 것이 아니라 `qg_review_state.py` 의 것이다: 0 됨 · 1 관문 닫힘 · 2 부른 꼴 틀림 · 3 읽기/쓰기 불가 · 4 받지 않음. 머지 준비는 `gate` rc 0 일 때만 간다.
      qg 가 결과를 못 냈거나 범위가 다르면 「얻지 못함」 → 관문 까닭 3(지적 목록을 얻지 못함) → 질문 「다시 보낸다 · 리뷰 없이 머지 준비로 간다 · 이 에픽을 멈춘다」 로 간다.
      막는 지적은 qg 를 다시 돌리지 않고 구현 길로 돌려보낸 뒤 좁은 재리뷰(PR 당 두 번까지)로 본다.
    touches: []
    decides: []
  - id: RC28
    path: "plugins/spec-distill/scripts/qg_review_state.py"
    anchor: "GATE_OPEN_NO_QG = \"관문 · 열림 — qg 리뷰 없음(quality-gates 가 설치돼 있지 않다)\" · NO_QG_LINE · open/send/back/record/next/gate/render"
    line: 883
    claim: >
      qg 와의 접점 코드다. qg 를 직접 부르지 않고 qg 설치 여부는 `--no-qg` 인자로만 받는다(883, 1034, 1349줄).
      상태 파일에는 호출 범위 · 판정 줄 · 막는 지적 · 처리 · 사용자 답이 쌓이고, PR 본문 `## qg 리뷰` 절은 `render --kind pr-body` 가 짓는다(1414–1420줄: `- 호출 · <자리> · <시작>..<끝>` · `- 판정 · <판정 줄>`).
      `qg_review_file.py` 가 상태 파일 꼴을, `qg_review_archive.py`(RC25)가 보관 폴더를 읽는다.
      이 PR 본문 절이 `ledger` 의 「쌓인 기록」 절 이름 `qg 리뷰` 와 자리 글자(`premerge-pr<번호>` · `recheck-pr<번호>` · `asked`, 옛 `merged-pr<번호>`)로 구분되어 로드맵 수정 PR 에 실린다(`conducting-step-6.md:7`, `conducting-step-7.md:5`).
    touches: []
    decides: []
  - id: RC29
    path: "plugins/spec-distill/references/"
    anchor: "conducting.md:20,30 · conducting-manual.md:9,19 · conducting-step-1.md:8,10-11 · conducting-step-4.md:6 · conducting-step-5.md:2-4,10,16-17 · conducting-resume.md:75 · conducting-team.md:22,29 · walk-table.md:14 · roadmap-ontology.md:38 · team-files.md:545"
    line: 0
    claim: >
      지휘 절차 글이 qg 를 가리키는 자리 목록이다. 모두 `skills/epic-conductor/references/qg-review.md` 를 읽으라고 넘기거나 `qg_review_state.py` 명령을 부르라고 한다.
      conducting.md:20 은 사용자가 이름을 대며 리뷰를 청하면 어느 걸음에서든 qg-review.md 의 「이름으로 청함」 줄을 따르게 한다. 30줄 걸음표는 걸음 5 의 읽을 것에 qg-review.md 를 둔다.
      conducting-manual.md:19(손 절차 8)와 conducting-step-5.md:4 는 에픽 PR 이면 스위트 대조 앞에서 `qg_review_state.py gate` 를 부르고 rc 0 일 때만 머지 준비로 가게 한다.
      conducting-step-1.md:10 은 매 맞추기마다 `next` 를 부른다. conducting-step-1.md:11 은 `ledger suite-lock` 줄을 상태 말할 때 함께 보이라고 한다.
      conducting-step-1.md:8 과 conducting-resume.md:75 는 qg 담당자와 돌려보낸 구현 담당자를 다시 보내지 않고 `next` 의 할 일대로 한다.
      conducting-step-5.md:10 은 승인 기록 다시 보이기에서 `render --kind approval` 글을 그대로 싣는다.
      conducting-step-5.md:16 은 「품질 게이트는 qg-review.md 의 담당자가 부른다」 라고 적는다.
      conducting-team.md:22 는 team 형식 검수 걸음에서 같은 스크립트와 상태 파일(대상 `<과제>-plan<n>`, `--job-dir`)을 쓴다. 검수 결과 파일에는 `render --kind team-fence` 글을 싣고, PR 이 열리면 본문 `## qg 리뷰` 로 옮긴다.
      conducting-team.md:29 는 PR 전 확인 앞에서 `gate` 를 부른다.
      walk-table.md:14 는 검수 행의 도구 칸에 `spec-distill:integration-reviewer · quality-gates:quality-pipeline` 을 적는다.
      team-files.md:545 는 qg 에는 시작 묶음 내용이 닿지 않는다고 적는다.
      roadmap-ontology.md:38 은 공유 스위트 잠금 경로를 qg 호출 줄에 싣는다고 적는다.
    touches: []
    decides: []
  - id: RC30
    path: "shared/suite-lock/README.md"
    anchor: "## 바꿀 때 — `run` 이 표준 출력에 내는 글도 계약이다 — `[suite-lock] 잡았다 — ` · `[suite-lock] 풀었다 — ` · `[suite-lock] 잠금을 잡지 못했다 — `"
    line: 15
    claim: >
      qg 와 spec-distill 이 같이 쓰는 잠금의 글자 계약이다. 정본 `shared/suite-lock/suite_lock.py` 를 두 플러그인이 `scripts/suite_lock.py` 링크로 싣는다.
      명령줄 `show` · `run` 과 종료 코드(run 은 명령의 종료 코드 · 75 바쁨 · 3 쓸 수 없음 · 2 사용법)는 두 플러그인이 기댄다.
      qg 쪽은 `plugins/quality-gates/scripts/with-suite-lock.sh:50-77` 이 `python3 suite_lock.py run --lock <경로> --owner quality-gates --wait 0 -- …` 를 돌리고, 위 세 줄 머리의 글자로 명령 출력을 가르며 겹침 줄의 주인 · 잡은 시각을 읽는다. 잠금 경로는 `setup-qg.sh --suite-lock` 이 세션 폴더의 `suite-lock-path.txt` 에 남긴 것이다(`setup-qg.sh:76-89,219-223`). 이 줄이 없으면 명령만 돌린다.
      spec-distill 쪽은 `conductor_ledger.py suite-lock --roadmap` 이 경로 · 주인 · 잡은 시각을 내고(2137줄), `merge_check.py:7,141` 이 같은 잠금으로 스위트 대조를 막는다.
      qg 는 잠금이 잡혀 있으면 기다리지 않고 겹침 줄(`- 겹침: 차등 테스트가 다른 전체 테스트와 겹쳐 돌았다 — …`, result.md `## 차등 테스트` 절)을 내며 잠금 없이 돈다. 지휘자는 그 줄을 그대로 보인다(`qg-review.md:84`, `conducting-step-5.md:6`).
      글자를 바꾸면 겹침 줄의 주인 칸이 「잠금을 쓸 수 없었다」 로 떨어진다고 README 가 적는다.
    touches: []
    decides: []
  - id: RC31
    path: "plugins/spec-distill/scripts/conductor_sync.py"
    anchor: "AGENTS_PER_EPIC = 8  # 계획 1 · 구현 1 · 통합 리뷰 1 · qg 담당자 3(머지 앞 1 · 좁은 재리뷰 기본 2) · spec 리뷰 한 라운드의 리뷰어 2"
    line: 72
    claim: >
      지휘자의 규모 공시가 qg 담당자를 에픽당 3 으로 센다(머지 앞 1 + 좁은 재리뷰 기본 2). `SKILL.md` 4절의 규모 줄도 같은 숫자를 쓴다. qg 담당자 수가 바뀌면 이 상수와 SKILL 문장을 함께 고쳐야 한다.
      `README.md:350` 은 레포 `.gitignore` 에 `.claude/worktrees/` 를 더하지 않으면 qg 가 그 아래 worktree 를 「추적 안 되는 중첩 레포」 로 보고 리뷰하지 않아 판정이 degraded 가 된다고 적는다(2026-10-21 실측). qg 의 동작에 대한 spec-distill 문서의 가정이다.
    touches: []
    decides: []
  - id: RC32
    path: "docs/git-workflow/pr-process.md"
    anchor: "- **quality-gates** (설치 시): PR 을 연 뒤 `/quality-gates:quality-pipeline` 을 직접 실행하면 … 새 코멘트 하나(이해글 + 판정 줄)를 남긴다"
    line: 78
    claim: >
      docs/ 의 절차 문서 가운데 qg 를 부르는 곳은 이 한 줄이다. 사용자가 PR 을 연 뒤 skill 을 손으로 부른다고 안내만 하고, 읽는 코드나 판정 줄 글자에 기대지 않는다.
      같은 글이 project-init 템플릿 `plugins/project-init/templates/shared/pr-process.md:78` 로 설치 대상 레포에 쓰인다. project-init README:111 도 같은 안내다.
      `docs/plugin-authoring.md:28,34` 는 qg 를 reference 구현으로 가리키고 「리뷰어 모델: …」 알림 줄을 언급한다. 읽는 쪽 의존은 아니다.
      `docs/testing.md` 와 `docs/removed-tests.md` 는 qg 테스트 이름을 언급하는 기록이다.
    touches: []
    decides: []
  - id: RC33
    path: "tools/plain-language/measure_questions.py"
    anchor: "tools/plain-language/test_measure_output.py:175-182 (quality-pipeline SKILL 의 `question: \"qg …\"` 틀을 정규식으로 읽음) · tools/adjudication/check_slots.py · check_wiring.py"
    line: 0
    claim: >
      플러그인 밖 레포 도구가 qg 파일을 읽는 자리다. 플러그인이 아니고 실행 중 의존도 아니지만 qg 를 고칠 때 깨질 수 있다.
      `test_measure_output.py:175-182` 는 `plugins/quality-gates/skills/quality-pipeline/SKILL.md` 를 읽어 `^\\s*question: \"(qg [^\"\\n]*)\"` 틀을 뽑는다.
      `tools/plain-language/measure_output.py:58-74` 는 옛 qg 질문 문구 정규식(`qg 반복 \\d+: ` · `qg 가 최대 \\d+번 반복했다`)을 금지 목록으로 가진다.
      `tools/adjudication/check_slots.py` · `check_wiring.py` 는 `quality-gates:artifact-adversarial` · `plugins/quality-gates/scripts/synthesize_findings.py` · `docreview_route.py` 경로를 이름으로 건다.
    touches: []
    decides: []

unanswered: "레포 문서와 코드로 확정하지 못한 것은 셋이다. (a) 지휘자·로드맵 절차에서 superpowers skill 이 일부만 없을 때(예: 이름이 바뀐 경우)의 대체 동작은 문서에 없다. 진입이 `superpowers:` 접두 skill 존재만 본다. (b) quality-gates 의 PyYAML 모듈 최상단 import 는 의존 표에 행이 없고 없을 때의 동작도 문서에 없다. 코드는 ImportError 로 죽는 모양이다. (c) 플러그인 스크립트가 쓰는 표준 유닉스 도구(awk · sed · mktemp · shasum 등) 전수는 조사하지 않았다. 세션에 Bash 가 없어 심볼릭 링크 전수와 실행 확인도 못 했다."
```
~~~~

### 조사 2 — open-researcher · R1 · 묶음 1

~~~~
요약

- 오늘(2026-12-07) 공식 문서 · npm 레지스트리 · 공식 저장소를 직접 열어 확인했다. Claude Code 최신 판은 2.1.337(2026-12-04)이다. npm `stable` 태그는 2.1.332 를 가리키고, 레포가 `plugins/*/dependencies.md` 에 적어 둔 판도 2.1.332 다.
- 주문에 든 이름은 거의 다 오늘 문서에 있다: `/code-review`(+`/review` 별칭, 강도 low · medium · high · xhigh · max · ultra, 플래그 `--fix` · `--comment` · `--max-findings` · `--post`) · `/security-review` · `/simplify` · Workflow 도구(dynamic workflows) · `/ship` · `/steward` · `/claude-approvals` · managed Code Review · PR Steward · Claude Approvals · Claude Ship · GitHub Actions 연동.
- 주문 원문의 「steward」 는 둘로 갈린다. 로컬 skill `/steward` 와 조직용 에이전트 PR Steward 는 서로 다른 것이다.
- 생성 파일(번들 HTML · lock 파일 · minified · linguist-generated)을 내장 기능이 자동으로 빼거나 따로 다룬다는 말은 어느 문서에서도 찾지 못했다. 있는 것은 두 가지다:
  - managed Code Review 는 `REVIEW.md` 에 사람이 「건너뛸 경로」 를 적는 방식을 안내한다.
  - ultrareview 는 크기 한도가 있다(기본 500 파일 · 8,000 줄).
- 서로 어긋나는 문서가 있다. code-review-local 페이지는 로컬 `/code-review` 가 REVIEW.md 를 읽지 않는다고 쓴다. 그런데 changelog 2.1.334 는 로컬 `/code-review` 에 폴더 단위 REVIEW.md 지원을 더했다고 쓴다. 둘 다 아래에 실었다.
- 열린 결정 목록이 비어 있어서 모든 항목의 `decides` 를 빈 배열로 두었다. 전제 목록도 주어지지 않아 `touches` 도 빈 배열이다.

```yaml
evidence:
  # ── 판 · 날짜 ──
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: both
    claim: "changelog 맨 위 판은 2.1.337(2026-12-04)이다. 그 앞은 2.1.336 · 2.1.335(2026-12-03), 2.1.334(2026-12-01)다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332 (plugins/quality-gates/dependencies.md 기록)", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://registry.npmjs.org/@anthropic-ai/claude-code"
    supports: both
    claim: "npm dist-tags 는 latest=2.1.337 · next=2.1.337 · stable=2.1.332 다. 최신과 안정이 갈린다(어느 쪽을 쓸지는 고르지 않는다)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337 (stable 2.1.332)"}
    certainty: confirmed

  # ── 1. 무엇이 있는가 ──
  - url: "https://code.claude.com/docs/en/commands.md"
    supports: alternative
    claim: |
      명령 표 원문은 `/code-review [low|medium|high|xhigh|max|ultra] [--fix] [--comment] [--max-findings n|all|default] [pr#|branch|path]` 이고 bundled Skill 로 표시돼 있다.
      - 정확성 버그를 리뷰한다. 모델 · 강도에 따라 정리(cleanup)도 본다.
      - `--fix` 는 고친다. `--comment` 는 GitHub PR 이나 GitLab MR 에 올린다(GitLab 은 v2.1.257 이상).
      - `ultra` 는 클라우드 리뷰다. `--post` 는 ultra 일 때만 쓰이고 v2.1.227 이상이 필요하다.
      - 별칭은 `/review` 다. `/ship:review` 도 `/code-review` 의 별칭이다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/commands.md"
    supports: alternative
    claim: |
      `/security-review` 는 명령 표에 Skill 표시가 없는 내장 명령이다.
      - 현재 브랜치와 origin 기본 브랜치 사이의 diff 를 보안 취약점(injection · auth · data exposure) 관점으로 분석한다.
      - `origin` remote 가 있어야 한다.
      skills.md 에는 `/init` · `/security-review` 가 Skill 도구로도 불린다고 적혀 있다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/commands.md"
    supports: alternative
    claim: |
      `/simplify [target]` 는 bundled Skill 이다.
      - 리뷰 agent 넷이 병렬로 돈다. 맡은 축은 기존 헬퍼 재사용 · 단순화 · 효율 · 추상화 수준이다.
      - 정리만 하고 고친 것을 바로 적용한다. 정확성 버그는 보지 않는다.
      code-review-local 페이지에 따르면 v2.1.147 전에는 지금의 `/code-review` 가 `/simplify` 라는 이름이었다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/commands.md"
    supports: alternative
    claim: |
      그 밖에 리뷰 · 검증 · PR 에 닿는 내장 명령은 다음과 같다.
      - `/verify`: Skill. 앱을 빌드 · 실행해서 확인하고, 테스트 · 타입검사에 기대지 않는다.
      - `/run` · `/run-skill-generator`: Skill.
      - `/batch`: Skill. 5–30 단위 병렬, worktree 마다 subagent 가 테스트를 돌리고 PR 을 연다.
      - `/autofix-pr`: 클라우드 세션.
      - `/install-github-app`
      - `/ship [level] [pr] [+bot]` · `/steward [pr] [+bot]`: Skill.
      - `/claude-approvals`: Skill. v2.1.331 이상과 feature-flag fetching 이 필요하다.
      - `/ultrareview`: `/code-review ultra` 의 별칭.
      - `/deep-research`: bundled Workflow.
      - `/workflows` · `/workflow-authoring`
      폐기된 것: `/pr-comments` 는 v2.1.91 에서, `/ultraplan` 은 시점 표기 없이 Removed.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/llms.txt"
    supports: both
    claim: "문서 색인에 리뷰 · PR 묶음이 있다: Claude Ship · Code Review(6쪽) · PR Steward(5쪽) · Claude Approvals(7쪽) · /ship and /steward(2쪽) · On-demand reviews(code-review-local · ultrareview) · Security scans · Run Claude in your own CI(GitHub Actions · GitLab CI/CD). Security scans 의 security-guidance · claude-security 는 색인 설명상 플러그인이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── 2. diff 를 정하는 법 · 생성 파일 · 크기 한도 ──
  - url: "https://code.claude.com/docs/en/code-review-local"
    supports: alternative
    claim: |
      로컬 `/code-review` 의 대상:
      - 대상을 주지 않으면 브랜치가 upstream 보다 앞선 커밋과 커밋 안 된 변경을 본다. upstream 이 없으면 `main` 이나 직전 커밋과 견준다.
      - 대상은 PR 번호 · 브랜치 · 경로 · 리비전 범위(`HEAD~15..HEAD` · `main...my-feature`)로 줄 수 있다.
      생성 파일 · lock 파일 · minified · linguist-generated 를 빼는 규칙, 크기 한도, 나눠 읽기 규칙은 이 페이지에서 찾지 못했다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/ultrareview"
    supports: both
    claim: |
      ultrareview 의 diff 와 한도:
      - 기본은 현재 브랜치 대 기본 브랜치(커밋 안 된 것 · staged 포함)이고, 브랜치 · 커밋 · 태그를 base 로 줄 수 있다.
      - 브랜치 리뷰는 저장소 상태를 묶어 클라우드 sandbox 로 올린다. PR 모드는 github.com 에서 복제하고 로컬에서는 아무것도 올리지 않는다.
      - 크기 한도는 기본 500 changed files · 8,000 changed lines 다. 넘으면 거절하고, 줄이 가장 많이 바뀐 파일들을 이름으로 보인다. 값은 바뀔 수 있다.
      생성 파일을 빼거나 따로 다루는 규칙은 찾지 못했다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/code-review-customize.md"
    supports: current
    claim: |
      managed Code Review 는 생성 파일을 자동으로 빼지 않는다. 사람이 REVIEW.md 에 「Do not report」 를 적는 방식을 안내한다.
      - 예시 원문: 'Generated files under `src/gen/` and any `*.lock` file'
      - 「common candidates are generated code, lockfiles, and vendored dependencies」 라고 쓴다.
      - 경로 · 파일 제외와 nit 상한은 보호된 기본 브랜치의 REVIEW.md 일 때만 지킨다.
      - 하위 폴더 REVIEW.md 는 `generated` · `vendor` · `node_modules` 같은 이름의 폴더 안이면 적용하지 않는다. 이것은 리뷰 대상 제외가 아니라 지침 파일을 적용하지 않는 규칙이다.
      linguist-generated(.gitattributes) 에 대한 언급은 찾지 못했다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/code-review-troubleshooting.md"
    supports: current
    claim: "managed Code Review 문제 해결 페이지에 PR 크기 한도 · 큰 PR 나눠 읽기 · 생성/lock 파일 처리 항목은 없다. 문서에서 찾지 못함."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/commands.md"
    supports: both
    claim: "`/security-review` 의 diff 기준은 「your branch and origin's default branch」 다. 생성 파일 처리와 크기 한도는 문서에서 찾지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── 3. 검증의 모양 ──
  - url: "https://code.claude.com/docs/en/code-review-local"
    supports: current
    claim: |
      로컬 `/code-review` 가 하는 것:
      - 터미널에서는 forked/background subagent 하나로 돈다. `-p` 나 Agent SDK 에서는 foreground 로 돈다.
      - 결과는 대화 글로, 호스트가 요청하면 ReportFindings 도구로 낸다. 지적 상한은 기본 32 다(`--max-findings`).
      - `--comment` 는 GitHub PR 에 inline 코멘트로, GitLab MR 에는 `glab` 으로 note 하나로 올린다.
      문서에서 찾지 못한 것: 여러 리뷰어를 쓰는지, 지적을 다시 판정하는 단계가 있는지, 테스트를 돌리는지(기준선 대비 포함), 통과 · 막힘 판정 한 줄을 내는지.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/ultrareview"
    supports: alternative
    claim: |
      ultrareview 는 리뷰어 agent 무리(fleet)가 병렬로 돌고, 낸 지적마다 「independently reproduced and verified」 를 거친다.
      - 결과는 세션 알림, 또는 `claude ultrareview` 의 stdout(`--json` 은 bugs.json 원본)이다.
      - 종료 코드: 0 은 완료(지적이 있든 없든), 1 은 실패 · 중단 · 시간 초과, 130 은 Ctrl-C. 지적 유무로 통과 · 막힘을 가르는 판정 한 줄은 없다.
      - `--post` 를 주면 github.com PR 에 사용자 계정으로 plain comment 하나를 단다. review 도 approval 도 아니다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337 (--post 는 2.1.227+, --trust-workspace 는 2.1.309+)"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/code-review.md"
    supports: alternative
    claim: |
      managed Code Review 의 흐름:
      - 네 단계다. Find(여러 agent 병렬) → Verify(false positive 거르기) → Rank(중복 제거 · 심각도) → Post(inline 코멘트 + 요약 + check run 'Claude Code Review').
      - 「without building or running your code」, 즉 테스트를 돌리지 않는다.
      - 「Code Review chooses the Claude models … admin settings don't offer a model choice」
      - 리뷰만으로는 승인하지도 막지도 않는다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/code-review-pull-requests.md"
    supports: both
    claim: |
      managed Code Review 의 check run 결과는 늘 neutral 이다(또는 skipped). GitHub 는 둘 다 required check 통과로 센다.
      스크립트로 판정을 내려면 Details 마지막 줄 `<!-- bughunter-severity: {"nit":1,"normal":2,"pre_existing":0} -->` 를 파싱하고 normal>0 이면 job 을 실패시키라고 안내한다. 이 줄이 없으면 「no verdict」 로 다루라고 한다.
      심각도는 셋이다: Important · Nit · Pre-existing.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/approvals.md"
    supports: alternative
    claim: |
      Claude Approvals 는 PR check 'Claude Approvals' 하나로 누가 더 승인해야 하는지 알린다(public beta).
      - `.claude/approvals.yml` 정책을 따르고, classifier `claude/code_review` 로 Code Review 결과를 쓸 수 있다.
      - required check 로 만들고 enforce 해야 merge 를 막는다.
      - 정책 조건은 CI 결과를 읽지 못한다(「keep CI as its own required check」).
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/ship-command.md"
    supports: alternative
    claim: |
      `/ship` 의 흐름:
      - 커밋 → push → PR 열기 → `/code-review` 로 리뷰(강도 기본 high) → watch.
      - watch 는 실패 check · 충돌 · 리뷰 코멘트 · 자기 리뷰 지적에 고친 커밋을 push 하고 실패 check 를 다시 돌린다. watch 중에는 브랜치의 프로그램(테스트 등)을 실행한다.
      - 리뷰 요약 코멘트를 하나 올릴 수 있다.
      - merge · approve · auto-merge · force-push 는 막는다.
      - 기준 브랜치와 견줘 새로 깨진 것만 가리는 차등 테스트는 문서에서 찾지 못했다.
      - v2.1.330 이상과 gh 2.63 이상이 필요하다. `ship-local` · `steward` skillOverrides 나 CLAUDE_CODE_DISABLE_SHIP 로 끈다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337 (/ship 은 2.1.330+, 일부 동작은 2.1.331+)"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/workflows.md"
    supports: both
    claim: |
      Workflow 의 구조:
      - JavaScript 스크립트로 subagent 를 조율한다: `agent()` · `pipeline()` · `parallel()` · `phase()` · `log()` · `args`.
      - agent 마다 schema(JSON 출력)를 줄 수 있고, 스크립트가 단계별 모델을 고를 수 있다. 「independent agents adversarially review each other's findings」 같은 품질 패턴을 공식 사용 예로 든다.
      - 리뷰 전용 bundled workflow 는 없다(bundled 는 `/deep-research` 하나).
      한도와 제약:
      - 동시 agent 기본 16(최대 256) · 실행당 agent() 1,000 · parallel/pipeline 항목 4,096.
      - 스크립트 자체는 파일시스템 · 셸에 닿지 못하고, 실행 중 사용자 입력도 받지 못한다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/gateways.md"
    supports: current
    claim: "「Anthropic … doesn't support routing Claude Code to non-Claude models through any gateway」. Claude 가 아닌 다른 회사 모델을 내장 리뷰 기능에 섞는 공식 길은 문서에서 찾지 못했다. managed Code Review 도 모델을 고를 수 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-code-security-review/main/README.md"
    supports: both
    claim: |
      공식 저장소 anthropics/claude-code-security-review 의 README 는 `/security-review` 가 이 GitHub Action 과 「same security analysis capabilities」 를 준다고 쓴다.
      Action 의 모양:
      - PR 의 바뀐 파일만 본다. `exclude-directories` 입력이 있다.
      - false positive 를 거르는 단계가 있다(`claude_api_client.py`).
      - 줄 단위 review comment 를 단다(`comment-pr` 기본 true).
      - 출력은 findings-count · results-file 뿐이다.
      생성 파일 처리와 판정 한 줄은 언급이 없다. 기본 모델 표기는 Opus 4.1 이고, README 가 오래됐을 수 있다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-review"
    supports: both
    claim: |
      GitHub Actions 문서의 리뷰 예시는 내장 skill 이 아니라 공식 마켓 플러그인 `code-review@claude-plugins-official` 을 설치해서 쓴다.
      README 기준 그 플러그인은:
      - 4개 agent(CLAUDE.md 준수 2 · 버그 1 · git blame 1)를 쓴다.
      - 지적마다 confidence scorer 가 점수를 매기고 기본 80 미만은 버린다.
      - `--comment` 를 주면 PR 코멘트를 단다.
      생성 파일 언급은 없다. 이것은 플러그인이므로 「플러그인 설치 없이」 범주 밖이다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── 4. 도는 자리 · 돈 · 코드가 가는 곳 ──
  - url: "https://code.claude.com/docs/en/code-review-local"
    supports: current
    claim: "로컬 `/code-review` 는 모든 플랜에서 쓸 수 있다. 「counts toward your plan's usage or API billing the same way the rest of the session does」, 즉 따로 과금되는 단계가 없다. `/ship` · `/steward` 도 「run in your session … counts against your usage」 다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/ultrareview"
    supports: current
    claim: |
      ultrareview 는 Anthropic 클라우드 sandbox 에서 돈다. 「premium feature that bills against usage credits rather than your plan's included usage」 다.
      - Pro · Max · Ultra 에 계정당 한 번 무료 3회가 있고, 다시 채워지지 않는다.
      - 그 뒤는 리뷰당 보통 $5–$25 의 usage credits 다. 클라우드 세션이 시작되면 센다.
      - usage credits 가 켜져 있지 않으면 실행을 막는다.
      - claude.ai 로그인이 필요하다. Bedrock · Vertex · Foundry · ZDR · HIPAA · CMEK 에서는 못 쓰고 로컬 리뷰로 대신한다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/code-review-costs.md"
    supports: current
    claim: |
      managed Code Review 는 「billed on token usage through usage credits, separately from your plan's included usage」 다. 리뷰당 정액은 없다.
      - 조직에 청구된다.
      - Team · Enterprise 전용이고 Owner 가 켠다.
      - 기본값 「After every push」 는 push 마다 비용이 곱해진다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/claude-ship.md"
    supports: current
    claim: |
      Claude Ship(Code Review · PR Steward · Claude Approvals)은 Team · Enterprise 전용이다.
      - 「Each agent is billed on token usage through your organization's usage credits, separately from your plan's included usage」
      - Approvals 는 observe mode 에서도 과금된다.
      - 안정 단계: Code Review 는 GA, PR Steward · Approvals 는 public beta.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/pr-steward.md"
    supports: current
    claim: "PR Steward 는 클라우드 세션에서 Claude GitHub App 으로 동작한다. 조직 usage credits 를 토큰 단위로 쓰고, 따로 정하기 전에는 지출 상한이 없다. 로컬 `/steward` 와는 다르다(로컬은 사용자 자신의 사용량)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/workflows.md"
    supports: both
    claim: |
      dynamic workflows 는 모든 유료 플랜 · API · Bedrock · Vertex · Foundry 에서 쓸 수 있다. Pro 는 `/config` 에서 켠다.
      - 로컬 런타임에서 돌고 플랜 사용량에 포함된다(「Runs count toward your plan's usage and rate limits」). 별도 과금 단계는 문서에 없다.
      - `disableWorkflows` 나 CLAUDE_CODE_DISABLE_WORKFLOWS=1 로 끈다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/github-actions.md"
    supports: both
    claim: "claude-code-action@v1 은 사용자의 CI runner 에서 돈다. API 키로 토큰 과금하거나 CLAUDE_CODE_OAUTH_TOKEN 으로 구독을 쓴다. GitHub Actions minutes 는 따로 든다. 리뷰 workflow 는 inline 코멘트, 지적이 없으면 요약 코멘트 하나를 단다(v2.1.229 이상)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/data-usage.md"
    supports: both
    claim: |
      코드가 가는 곳:
      - 로컬 실행은 프롬프트 · 출력을 모델 공급자(Anthropic API 또는 설정된 Bedrock · Vertex · Foundry)로 보낸다.
      - 클라우드 세션은 Anthropic 관리 VM 에 저장소를 복제한다.
      - `/feedback` 내용은 Google Cloud Storage 에 저장되고, 선택하면 공개 저장소에 GitHub issue 가 생긴다.
      ultrareview PR 게시는 Anthropic API 가 사용자의 GitHub 계정으로 올린다(ultrareview 페이지).
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── 5. 텔레메트리 ──
  - url: "https://code.claude.com/docs/en/data-usage.md"
    supports: both
    claim: |
      운영 텔레메트리는 두 종류다.
      - Metrics: 지연 · 신뢰성 · 사용 패턴을 「to Anthropic and to third-party logging infrastructure」 로 보낸다. 코드 · 프롬프트 · 파일 경로는 넣지 않는다. 끄는 법은 `DISABLE_TELEMETRY=1`.
      - Error reports: 「a third-party error tracking service」 로 보낸다. Pro · Max · Ultra 로그인, v2.1.198 이상, Claude API 직결일 때만 켜진다. 끄는 법은 `DISABLE_ERROR_REPORTING=1`.
      한꺼번에 끄기와 그 밖의 끄기:
      - `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 로 비필수 통신을 다 끈다. 이것과 DISABLE_TELEMETRY 는 feature-flag 평가도 끈다.
      - `DISABLE_FEEDBACK_COMMAND=1` · `CLAUDE_CODE_DISABLE_FEEDBACK_SURVEY=1` 도 있다.
      - WebFetch 도메인 검사(호스트명만 api.anthropic.com 으로)는 `skipWebFetchPreflight: true` 로만 끈다.
      - Bedrock · Vertex · Foundry 에서는 metrics · error reports · feedback 이 기본 꺼짐이다.
      리뷰 기능별로 텔레메트리가 따로 있다는 문서는 찾지 못했다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/monitoring-usage.md"
    supports: both
    claim: "OpenTelemetry 내보내기는 `CLAUDE_CODE_ENABLE_TELEMETRY=1` 일 때만 켜지고, 사용자가 정한 collector 로 간다(기본 꺼짐). skill 사용은 `skill.name` · `command_name` 속성에 남을 수 있다. 다만 `/code-review` 가 어느 칸에 찍히는지는 이 페이지에서 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/code-review-local"
    supports: both
    claim: "v2.1.246 전에는 Claude 가 `/code-review` 를 스스로 시작하는 것이 Anthropic 에서 가져오는 feature flag 로 정해졌다. `/claude-approvals` · `/skill-doctor` 등은 지금도 feature-flag fetching 이 필요하다(commands.md). 그래서 텔레메트리를 끄면(DISABLE_TELEMETRY) 일부 기능이 사라질 수 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── 6. 안정 단계 · 최근 변경 ──
  - url: "https://code.claude.com/docs/en/ultrareview"
    supports: current
    claim: "「Ultrareview is a research preview feature. The feature, pricing, and availability may change」. 선호하는 호출은 `/code-review ultra` 이고, `/ultrareview` 는 계정에 열려 있을 때의 별칭이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: both
    claim: |
      최근 `/code-review` 변경:
      - 2.1.334: 「Added folder-level REVIEW.md support to /code-review: local reviews also follow REVIEW.md files in folders above a committed change」
      - 2.1.335: no-target 일 때 「REVIEW.md wasn't followed」 오표시를 고쳤다.
      - 2.1.336: /code-review 가 150,000 bytes 를 넘는 REVIEW.md 규칙 등을 건너뛰던 것을 고쳤다.
      이 기록은 code-review-local 페이지의 「It doesn't read REVIEW.md」 · code-review-customize 의 「/code-review … reads your CLAUDE.md files and not REVIEW.md」 와 어긋난다. 둘 다 1차 자료이고, 어느 쪽이 맞는지 고르지 않는다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/commands.md"
    supports: both
    claim: |
      판 표기로 본 최근 추가:
      - `--max-findings`: v2.1.288+ (code-review-local)
      - GitLab `--comment`: v2.1.257+
      - `/ship`: v2.1.330+
      - `/claude-approvals`: v2.1.331+
      - `/workflow-authoring`: v2.1.248+
      - Claude 의 `/code-review` 자동 시작이 플래그에서 풀린 것: v2.1.246
      개명 · 폐기:
      - `/simplify` 에서 `/code-review` 로 개명: v2.1.147 전
      - `/pr-comments` 폐기: v2.1.91
      - `/ultraplan` 폐기: 판 표기 없음
      - `/extra-usage` 에서 `/usage-credits` 로 개명
      `/ship` · workflows 페이지에서 preview · beta 표시는 찾지 못했다. 정식인지는 문서에 적혀 있지 않다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ── 7. 플러그인 · skill 이 그 위에 얹는 공식 길 ──
  - url: "https://code.claude.com/docs/en/code-review-local"
    supports: both
    claim: |
      「/code-review is a bundled skill … there is no SKILL.md file on disk to open or edit」. 문서가 공식으로 안내하는 길은 다음과 같다.
      - 프로젝트 · 개인 skill 이름을 `code-review` 로 지어 대체한다.
      - 리뷰어 subagent · skill 을 직접 쓴다.
      - Claude 가 평문 요청이나 세션 예약 작업에서 스스로 `/code-review` 를 부를 수 있다. `skillOverrides: {"code-review": "user-invocable-only"}` 로 막는다.
      - `-p` 나 Agent SDK 로 foreground 실행하면 결과가 응답에 실린다(text · JSON).
      - 클라우드 리뷰를 스크립트에서 돌리려면 `claude ultrareview` 를 쓴다(`claude -p '/code-review ultra'` 는 결과를 기다리지 않는다).
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills.md"
    supports: both
    claim: |
      bundled skill 은 prompt 기반이고, Claude 가 일부를 자동으로 부른다.
      - 이름이 같으면 사용자 skill 이 bundled skill 을 대체한다(예로 든 것은 `doctor`).
      - skill 을 여럿 쌓을 때 forked subagent 로 도는 `/code-review` 를 만나면 확장이 거기서 끝난다. `-p` · SDK 에서는 첫 skill 만 로드한다.
      - 「By default, Claude can invoke any skill that doesn't have disable-model-invocation: true」
      - workflow 의 agent 가 forked skill 을 부르면 결과를 기다려 받는다.
      skill 본문이 다른 skill 이나 bundled skill 을 부른다는 명시적 문장은 찾지 못했다.
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/workflows.md"
    supports: both
    claim: "플러그인은 `workflows/` 폴더나 manifest 의 `workflows` 칸으로 workflow 를 배포할 수 있다(`/<plugin>:<name>` 으로 불린다). `-p` · Agent SDK 에서는 `Workflow` 허용 규칙 등이 있어야 시작된다. `ultracode` 키워드는 `-p` 프롬프트에서는 workflow 를 띄우지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/github-actions.md"
    supports: both
    claim: "claude-code-action 의 `prompt` 는 skill 호출을 받는다. 레포 skill 은 `/skill-name`, 플러그인 skill 은 `plugins` 입력으로 설치한 뒤 `/plugin:skill` 로 부른다. 그래서 플러그인 skill 을 CI 에서 헤드리스로 돌리는 공식 길이 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code"
    supports: both
    claim: "도움말 문서(마지막 수정 2026-10-30): `/security-review` 는 Pro · Max · Ultra 를 포함한 모든 Claude Code 사용자와 API Console 사용자가 쓸 수 있다. 세션 안에서 설명을 낸다. GitHub Action 판은 PR 에 inline 코멘트를 단다. diff 를 정하는 법과 과금은 이 문서에 적혀 있지 않다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed

repo_claims:
  - id: RC1
    path: "plugins/quality-gates/dependencies.md"
    anchor: "| claude-code | 2.1.332 | 2026-11-26 | 기록 | 잰 판을 기록만 한다 |"
    line: 17
    claim: "레포가 기록한 Claude Code 판은 2.1.332 다(기록만 하고 최소 판으로 강제하지 않는다). project-init · spec-distill 의 dependencies.md 에도 같은 판이 있다. 오늘 npm stable 과 같고 latest(2.1.337)보다 다섯 판 낮다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "One pipeline, one verdict — scope, reviewers against one criteria block and the intent source, a framing-blind re-critique, a differential test against the baseline (always)"
    line: 6
    claim: "자체 파이프라인의 부품은 범위 계산 · 리뷰어 여럿 · framing-blind 재비판 · 기준선 대비 차등 테스트(항상) · 선택적 e2e · 판정 한 줄(`clean` · `defect` · `not-certified (<사유>)`) · 열린 PR 에 코멘트 하나 게시다. 코드를 고치지 않는다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "| 다른 모델 계열 | codex 러너 | 항상 시도 |"
    line: 384
    claim: "시작 구성에 다른 모델 계열(codex 러너)을 「항상 시도」 로 둔다. 내장 리뷰 기능에는 Claude 가 아닌 모델을 섞는 공식 길이 문서에 없다(위 gateways · code-review evidence)."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "| 정확성 | `pr-review-toolkit:code-reviewer` | 항상 |"
    line: 382
    claim: "정확성 · 테스트 품질 · 조용한 실패 · 타입 설계 · 주석 리뷰어는 외부 플러그인 pr-review-toolkit 의 agent 이고, 보안 · 재비판은 자체 agent(quality-gates:security-reviewer · code-recritic)다. dependencies.md 18행에 따르면 pr-review-toolkit 이 없으면 그 리뷰어를 건너뛴다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "바뀐 경로 <이름> 는 바이너리로 보여(.gitattributes 의 -diff · binary 이거나 NUL 바이트) 리뷰 diff 에 내용이 없어 리뷰하지 않았다"
    line: 289
    claim: "자체 리뷰 diff(review-diff.sh)는 두 가지를 따로 다룬다: 문서 경로(doc_paths.py)는 빼고, .gitattributes 의 -diff · binary 나 NUL 바이트로 바이너리로 보이는 경로는 「리뷰하지 않았다」 로 공시한다. quality-gates 플러그인 전체에서 linguist-generated · generated · minified 를 Grep 해 보니 처리 코드는 0건이었다(lockfile 은 e2e.md 의 앱 실행 산출물 문맥에만 나온다). 생성 파일 전용 처리는 자체 파이프라인에도 없다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "agent 계열은 `security-reviewer` · `code-recritic` are read-only (`tools: Read, Grep, Glob`)"
    line: 52
    claim: "Law 2(Writer ≠ Reviewer): 자체 리뷰어는 도구를 Read · Grep · Glob 로 묶은 읽기 전용 agent 다. 내장 Workflow 의 agent() 문서에는 agent 마다 도구를 묶는 칸이 없다. 문서는 schema · model · stallMs · label 을 보이고, agent type 은 prompt-cache 문단에만 나온다. 도구를 묶을 수 있는지는 문서에서 확인하지 못했다(uncertain)."
    touches: []
    decides: []

unanswered: "다음은 문서에서 찾지 못했거나 확인하지 못했다. (1) errors.md 의 「Diff is too large for ultrareview」 절 원문은 페이지가 커서(656k자) 읽지 못했다 — 거절 시 생성 파일을 빼라는 안내가 있는지 미확인이다. (2) 로컬 /code-review 의 내부 구성(리뷰어 수 · 재판정 단계 · 테스트 실행)은 문서에 없다 — bundled skill 본문이 디스크에 없어 레포에서 볼 수도 없다. (3) /ship · dynamic workflows 가 정식인지 미리 보기인지 문서 표시를 찾지 못했다. (4) changelog 전체(1.5MB)는 앞 100k자(2.1.334–2.1.337)만 읽어 그보다 이른 추가 · 개명 이력은 commands · code-review-local 의 판 표기에만 기댔다. (5) workflow agent() 에 도구 범위를 줄 수 있는지는 Agent SDK 레퍼런스(typescript.md#workflow)를 읽지 않아 미확인이다."
```

출처
- [Review locally with /code-review](https://code.claude.com/docs/en/code-review-local)
- [Find bugs with ultrareview](https://code.claude.com/docs/en/ultrareview)
- [Commands](https://code.claude.com/docs/en/commands.md)
- [Code Review](https://code.claude.com/docs/en/code-review.md)
- [Customize Code Review](https://code.claude.com/docs/en/code-review-customize.md)
- [Code Review costs and usage](https://code.claude.com/docs/en/code-review-costs.md)
- [Read and request reviews on a pull request](https://code.claude.com/docs/en/code-review-pull-requests.md)
- [Troubleshoot Code Review](https://code.claude.com/docs/en/code-review-troubleshooting.md)
- [/ship and /steward](https://code.claude.com/docs/en/ship-command.md)
- [Claude Ship](https://code.claude.com/docs/en/claude-ship.md)
- [PR Steward](https://code.claude.com/docs/en/pr-steward.md)
- [Claude Approvals](https://code.claude.com/docs/en/approvals.md)
- [Dynamic workflows](https://code.claude.com/docs/en/workflows.md)
- [Skills](https://code.claude.com/docs/en/skills.md)
- [GitHub Actions](https://code.claude.com/docs/en/github-actions.md)
- [Gateways](https://code.claude.com/docs/en/gateways.md)
- [Model configuration](https://code.claude.com/docs/en/model-config.md)
- [Data usage](https://code.claude.com/docs/en/data-usage.md)
- [Monitoring](https://code.claude.com/docs/en/monitoring-usage.md)
- [Changelog](https://code.claude.com/docs/en/changelog.md)
- [Docs index](https://code.claude.com/docs/llms.txt)
- [npm registry](https://registry.npmjs.org/@anthropic-ai/claude-code)
- [claude-code-security-review README](https://raw.githubusercontent.com/anthropics/claude-code-security-review/main/README.md)
- [claude-plugins-official code-review](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/code-review)
- [Support: Automated security reviews](https://support.claude.com/en/articles/11932705-automated-security-reviews-in-claude-code)

읽은 레포 파일
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/dependencies.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/skills/quality-pipeline/SKILL.md (1–309행 · 376–391행만 읽음)
~~~~

### 조사 4 — open-researcher · R1 · 묶음 1

~~~~
## 조사 결과: devbrew 가 기대는 바깥 것 6가지의 관리 주체와 사실 (확인한 날 2026-12-07)

주문의 열린 결정 목록이 비어 있어서 모든 주장의 `decides` 는 `[]` 다. 「개인인가 조직인가」 는 판정하지 않았고, 저장소 소유자 종류 · 커밋 분포 · 회사 표기를 나란히 적었다.

### 대상 확정과 한눈 요약

| 대상 | 저장소 · 배포처 | 소유자 종류 | 최근 6개월 커밋 (상위 비중) | 최신 판 · 날짜 | 이 레포가 쓰는 판 | 사용 기록 전송과 끄는 설정 |
|---|---|---|---|---|---|---|
| superpowers | github.com/obra/superpowers · 공식 마켓플레이스가 SHA 를 고정해 실음 | User(개인 계정 obra) · README 에 「Jesse Vincent and the rest of the folks at Prime Radiant」 | 176건, obra 138건(78%) · arittr 32건(18%) | v7.0.2 · 2026-11-03 | 7.0.2 | 있음. 브레인스토밍 화면이 primeradiant.com 로고를 판 번호와 함께 불러온다. `SUPERPOWERS_DISABLE_TELEMETRY` · `DISABLE_TELEMETRY` · `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` 중 하나로 끈다 |
| pr-review-toolkit | anthropics/claude-plugins-official `/plugins/pr-review-toolkit` | Organization(Anthropic) · 「Anthropic team members」가 만든다고 적혀 있음 | 이 폴더는 6개월에 1건(2026-10-26, 「Claude」 계정) | 1.0.1 · 릴리스 없음 | 1.0.1 | 플러그인 자체의 전송은 없음. Claude Code 본체 규칙을 따른다 |
| codex CLI | github.com/openai/codex | Organization(OpenAI) · 바깥 PR 을 받지 않음 | 6169건, 상위 jif-oai 1175건(19%) | 0.174.0 · 2026-12-04 | 바닥 0.118.0(설치 판은 확인 못 함) | 있음. 기본으로 익명 사용 · 상태 데이터를 OpenAI 로 보낸다. `[analytics] enabled = false`, 필요하면 `otel.metrics_exporter = "none"` 로 끈다 |
| gh | github.com/cli/cli | Organization(cli, GitHub 직원 「hubber」가 새 명령을 냄) | 1362건, 상위 BagToad 343건(25%) | v2.106.1 · 2026-12-04 | 2.88.1(2026-11-26 잰 판) | v2.91.0(2026-04)부터 기본으로 켜짐. `GH_TELEMETRY=false` · `DO_NOT_TRACK=true` · `gh config set telemetry disabled` 로 끈다 |
| mattpocock-skills | github.com/mattpocock/skills · 공식 마켓플레이스가 SHA 를 고정해 실음 | User(개인 계정 mattpocock) | 492건, mattpocock 445건(90%) | v1.3.2 · 2026-10-29 | 설치 1.3.1 · docs/testing.md 는 v1.3.2 원문을 옮겨 실음 | 원격 호출 코드는 못 찾음(확인 범위는 README · skills 폴더 grep) |
| code-review · feature-dev | anthropics/claude-plugins-official `/plugins/*` (code-review 의 다른 사본이 anthropics/claude-code 에도 있음) | Organization(Anthropic) | code-review 2건 · feature-dev 1건(둘 다 2026-10-26) | 둘 다 1.0.1 | 1.0.1 · 1.0.1 | 플러그인 자체의 전송은 없음 |

### 두 기준에 닿는 사실

- **개인 소유 계정인 것은 둘이다:** superpowers 와 mattpocock-skills.
  - superpowers 는 소유자가 개인 계정이고 커밋도 한 사람에 쏠려 있다. 다만 README 가 회사 Prime Radiant 를 만든 쪽으로 적고, 평가 저장소가 그 회사 조직(prime-radiant-inc, 2026-01 생성) 아래 있다. 소유가 조직으로 옮겨진 흔적은 없다.
  - mattpocock-skills 는 개인 계정에 커밋 90% 가 한 사람이다. 회사가 맡는다는 표기는 못 찾았고, 마켓플레이스에 「Anthropic verified」 표시도 없다.
  - 이 레포 안에서 둘의 자리는 다르다. superpowers 는 spec-distill 의 의존이고 지휘 절차가 그 skill 들을 부른다. mattpocock-skills 는 실행 의존이 아니라 testing.md 에 옮겨 실은 글의 출처일 뿐이다.
- **사용 기록 전송을 끌 수 없는 것은 이번에 못 찾았다.** superpowers · codex · gh 는 전송이 기본으로 켜져 있지만 셋 다 끄는 설정이 공식 문서나 원문에 있다. 지금 레포의 스크립트 · 플러그인 어디에도 이 끄는 설정을 다루는 자리는 없다.

### 그 밖에 결정에 쓰일 만한 사실

- **gh:** 잰 판 2.88.1 은 사용 기록 전송이 들어오기(2.91.0) 전 판이다. 최근 1년 보안 권고 가운데 고친 판이 2.92~2.106 인 것들보다도 낮다.
- **codex:**
  - 판 바닥 0.118.0 은 CVE-2026-19591 · CVE-2026-19592 의 영향 판(0.72/0.102 ~ 0.130, 0.131.0 에서 고침) 안에 든다.
  - 리뷰 러너는 analytics 를 끄는 `-c` 인자를 넘기지 않는다.
  - 열린 이슈가 29,538건이다.
- **pr-review-toolkit:**
  - agent 여섯 모두 `tools:` 줄이 없어 쓰기를 포함한 모든 도구를 물려받는다.
  - 생성 파일을 빼는 처리도, 지적을 다시 확인하는 단계도 없다. code-reviewer 는 자기 확신 점수 80 이상만 내도록 걸러낼 뿐이다.
  - 이 플러그인을 말하는 이슈 23건 가운데 최신 10건이 모두 열려 있다. 예: silent-failure-hunter 머리말의 YAML 오류.
- **superpowers 의 requesting-code-review:** `git diff BASE..HEAD` 로 diff 를 얻고 생성 파일은 빼지 않는다. 리뷰어 틀 안에 재검증 단계는 없고, 지적을 받는 쪽 skill(receiving-code-review)이 「VERIFY」 를 지시한다.
- **code-review 플러그인:** 찾은 지적마다 별도 agent 가 다시 확인하는 단계가 있다(5단계).

```yaml
evidence:
  # ---------- superpowers ----------
  - url: "https://api.github.com/repos/obra/superpowers"
    supports: both
    claim: "superpowers 저장소는 obra/superpowers, owner.type=User(개인 계정). 별 334,228 · 포크 29,943 · MIT · 2025-10-09 생성 · pushed_at 2026-11-28 · archived=false. full_name 이 요청 경로와 같아 이름 바뀜 · 옮김 흔적 없음."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/obra/superpowers"
    supports: both
    claim: "README 「Superpowers is built by Jesse Vincent and the rest of the folks at Prime Radiant.」 기업용 상업 지원 문의처는 sales@primeradiant.com. 행동 강령은 「Prime Radiant Community Code of Conduct」. 새 skill 기여는 대체로 받지 않고, 남이 낸 이슈를 고치는 agent 작성 PR 은 관리자가 요청하지 않으면 받지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/orgs/prime-radiant-inc"
    supports: both
    claim: "Prime Radiant 는 GitHub Organization(prime-radiant-inc, 2026-01-07 생성, 공개 저장소 66, 공개 멤버 목록 비어 있음). superpowers README 가 평가 하니스를 prime-radiant-inc/superpowers-evals 에서 가져온다고 적는다. 회사가 superpowers 관리자를 고용한다는 명시 문장은 primeradiant.com 첫 화면에서 못 찾음."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://api.github.com/search/commits?q=repo:obra/superpowers+author-date:>2026-06-07"
    supports: both
    claim: "기본 브랜치 기준 최근 6개월(2026-06-07 이후) 커밋 176건, author:obra 138건(78%), author:arittr 32건(18%), 나머지 소수(예: Ada Sen). 최근 3개월(2026-09-07 이후) 기본 브랜치 커밋 6건. 브랜치 이름에 codex/pri-1367 같은 내부 이슈 번호 꼴이 보이나 무엇인지는 확인 못 함. 전체 기여자 상위 15명 중 obra 529/639(82.8%)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/obra/superpowers/releases"
    supports: both
    claim: "최신 릴리스 v7.0.2(2026-11-03). 최근 3개월 릴리스: v6.4.1(09-19) · v6.4.2(09-25) · v7.0.0(10-10) · v7.0.1(10-21) · v7.0.2(11-03). 모든 릴리스 작성자 obra. 열린 이슈 217건(PR 제외), 2026-09-07 이후 닫힌 이슈 151건."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "7.0.2", latest: "7.0.2"}
    certainty: confirmed
  - url: "https://claude.com/plugins/superpowers"
    supports: both
    claim: "공식 Claude 마켓플레이스 등재, 설치 수 1,009,371(Installs), 「Anthropic verified」 표시. 공식 마켓플레이스 marketplace.json 은 superpowers 를 url 소스 github.com/obra/superpowers.git, sha 22f0b463…(설치본과 같은 커밋)으로 고정해 싣는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/obra/superpowers#visual-companion-telemetry"
    supports: alternative
    claim: "사용 기록: brainstorming 의 선택 기능(시각 보조 화면)이 기본으로 primeradiant.com 의 로고 이미지를 superpowers 판 번호(?v=)와 함께 불러온다. 프로젝트 · 프롬프트 · 에이전트 정보는 싣지 않는다고 적혀 있다. 끄기: SUPERPOWERS_DISABLE_TELEMETRY 를 참 값으로. DISABLE_TELEMETRY · CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC 도 따른다. 설치본 7.0.2 의 skills/brainstorming/scripts/server.cjs 106–112행 구현이 같은 세 변수를 검사한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "7.0.2", latest: "7.0.2"}
    certainty: confirmed
  - url: "https://api.github.com/repos/obra/superpowers/security-advisories"
    supports: current
    claim: "저장소 보안 권고 0건(빈 배열). 유료: README 는 기업용 상업 지원을 따로 안내하나 skill 자체는 MIT 무료. 코드가 가는 서버: skill 은 Claude Code 안에서 돌아 Claude Code 가 쓰는 모델 제공자로 간다(로고 요청 제외)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  # ---------- pr-review-toolkit / code-review / feature-dev ----------
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/README.md"
    supports: current
    claim: "anthropics/claude-plugins-official(Organization, Apache-2.0, 별 49,351, 2025-11-20 생성, 설명 「Official, Anthropic-managed directory」). README: 「/plugins - Internal plugins developed and maintained by Anthropic」, 「Plugins in /plugins are developed by Anthropic team members.」 pr-review-toolkit · code-review · feature-dev 는 marketplace.json 에서 ./plugins/<이름> 경로 소스, author Anthropic. homepage 의 anthropics/claude-plugins-public 주소는 API 에서 claude-plugins-official 로 풀린다(이름 바뀜으로 보이나 확인 못 함)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/commits?path=plugins/pr-review-toolkit"
    supports: both
    claim: "pr-review-toolkit 폴더 커밋은 모두 7건. 2025-11-20 noahzweben(첫 뼈대) → 2025-12 noahzweben 2건 → 2026-02-04 dicksontsai(머리말 YAML 수정) → 2026-02-20 Claude(Apache 2.0 LICENSE) → 2026-04-28 blois(agent 예시를 산문으로) → 2026-10-26 Claude(판 명시). 최근 6개월 1건, 릴리스 · CHANGELOG 없음. 옮김: 2025-10-08 anthropics/claude-code 에 묶여 들어왔다가(ashwin-ant) 2026-10-26 claude-code 쪽 사본을 지우고 claude-plugins-official 에서 설치하도록 바뀜(commit 10a5141: 「Most plugins here are stale copies of what is developed in claude-plugins-official.」)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "1.0.1", latest: "1.0.1"}
    certainty: confirmed
  - url: "https://claude.com/plugins/pr-review-toolkit"
    supports: current
    claim: "pr-review-toolkit 설치 수 114,856, Anthropic verified. code-review 438,525, feature-dev 256,017(각 claude.com/plugins/<이름>, Anthropic verified)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/search/issues?q=repo:anthropics/claude-plugins-official+pr-review-toolkit+is:issue"
    supports: alternative
    claim: "pr-review-toolkit 을 말하는 이슈 23건, 최신 10건이 모두 open. 예: #7178(silent-failure-hunter 가 다른 코드베이스의 로깅 · 에러 ID 규칙을 박아 둠, 2026-11-19), #4726 · #6261(silent-failure-hunter 머리말 YAML 이 엄격한 파서에서 깨짐), #6770(저장소의 frontmatter CI 가 한동안 아무것도 검사하지 않았음), #4785(code-simplifier 가 돌리지 않은 검증 결과를 단정), #4235(feature-dev agent 셋이 tools: 에 Bash 가 없어 git diff 를 돌리라는 지시를 따를 수 없음). 저장소 전체는 열린 이슈 1,129 · 닫힌 이슈 260."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/commits?path=plugins/code-review"
    supports: both
    claim: "claude-plugins-official 의 code-review 커밋 6건(마지막 2026-10-26 「bring in the newer command from anthropics/claude-code」 · 「add version 1.0.1」). anthropics/claude-code 의 plugins/code-review 는 2025-10-24 whyuan-cc 가 만들고 2025-12~2026-03 fvolcic · km-anthropic · bcherny 등이 고쳤으며, 2026-10-26 aef1f31 「Install code-review from claude-plugins-official too」. feature-dev 는 claude-plugins-official 커밋 5건, 마지막 2026-10-26."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "code-review 1.0.1 · feature-dev 1.0.1", latest: "1.0.1 · 1.0.1"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/data-usage"
    supports: both
    claim: "Claude Code 플러그인(pr-review-toolkit · code-review · feature-dev · superpowers · mattpocock-skills)이 실린 Claude Code 본체: 프롬프트와 출력(코드 포함)은 모델 제공자(Anthropic 등)로 간다. 지표는 Claude API 에서 기본 켜짐, DISABLE_TELEMETRY=1 로 끈다(코드 · 프롬프트 · 경로는 싣지 않는다고 적힘). 에러 보고는 DISABLE_ERROR_REPORTING=1. 전부는 CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC. WebFetch 도메인 검사와 공식 마켓플레이스 자동 설치는 이 변수로 꺼지지 않고 따로 끈다(skipWebFetchPreflight · CLAUDE_CODE_DISABLE_OFFICIAL_MARKETPLACE_AUTOINSTALL)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://claude.com/docs/plugins/submit"
    supports: both
    claim: "Anthropic verified 는 제출물이 받는 기본 자동 검사 위에 품질 · 안전 관점의 추가 검토를 받았다는 표시이고, Anthropic 은 검토에 한계가 있으니 믿는 개발자의 플러그인만 깔라고 적는다(검색 결과 요약으로 읽음, 페이지 원문은 열지 않음). claude-plugins-official README 도 「Anthropic does not control what MCP servers, files, or other software are included in plugins」 라고 적는다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
  # ---------- codex ----------
  - url: "https://api.github.com/repos/openai/codex"
    supports: current
    claim: "openai/codex, owner.type=Organization(OpenAI), Apache-2.0, 별 137,522, 포크 21,770, 2025-04-13 생성, pushed_at 2026-12-07. 기여자 상위 계정 다수가 -oai 꼴(jif-oai · etraut-openai · pakrym-oai 등). docs/contributing.md: 「We do not accept external code contributions or pull requests.」, 코드 변경은 Codex 팀이 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/search/commits?q=repo:openai/codex+author-date:>2026-06-07"
    supports: current
    claim: "최근 6개월 커밋 6,169건, 상위 jif-oai 1,175건(19%). 열린 이슈 29,538건(is:issue 검색). 릴리스: 0.131.0(2026-05-18), 0.140.0(06-15), 0.160.0(10-01), 최신 안정 0.174.0(2026-12-04). 10-01~12-04 사이 minor 판 14개(대략 주 1회), 0.175/0.176 alpha 태그가 이어 나옴. 판 번호가 0.x 다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "바닥 0.118.0(설치 판은 레포에서 확인 못 함)", latest: "0.174.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-advanced.md"
    supports: alternative
    claim: "「By default, Codex periodically sends a small amount of anonymous usage and health data back to OpenAI.」 끄기: [analytics] enabled = false(내장 statsig 지표 내보내기를 끔). 직접 설정한 OTLP 지표까지 끄려면 otel.metrics_exporter = \"none\". OTel 로그 내보내기는 기본 꺼짐. config-reference: feedback.enabled 기본 true(/feedback 제출), 프로젝트 쪽 .codex/config.toml 의 otel 은 무시되므로 사용자 설정에 둘 것. (developers.openai.com/codex/config-* 가 308 로 이 주소로 옮겨짐)"
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "확인 못 함", latest: "0.174.0 시점 문서"}
    certainty: confirmed
  - url: "https://github.com/openai/codex"
    supports: current
    claim: "README: 로컬에서 돈다(「runs locally on your computer」). 로그인은 ChatGPT 계정(Plus · Pro · Business · Edu · Enterprise 요금제에 포함) 또는 API 키(별도 설정). 즉 따로 무료는 아니고 ChatGPT 요금제나 API 과금이 든다. 모델 호출로 코드 · 프롬프트가 OpenAI 서버로 간다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://openai.com/security/advisories/cve-2026-19591/"
    supports: alternative
    claim: "최근 1년 Codex CLI 보안 권고: CVE-2026-19591(저장소 지시로 PowerShell 을 거쳐 git 명령이 승인 없이 실행, 영향 0.72.0–0.130.0) · CVE-2026-19592(공격자의 로컬 git 설정이 filesystem monitor 프로그램을 실행, 영향 0.102.0–0.130.0). 둘 다 0.131.0 에서 고침, CVE 레코드 2026-09-01, openai.com 게시 2026-10-30, 심각도 표기 없음. 그 밖에 GHSA-xrxf-jgv3-qmrm/CVE-2025-61260(Critical, 프로젝트 로컬 MCP 설정으로 코드 실행, ≤0.23.0, GHSA 게시 2026-04-14), CVE-2025-59532(High, 2025-09, 0.39.0 에서 고침, 1년 밖)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "바닥 0.118.0", latest: "0.174.0"}
    certainty: confirmed
  # ---------- gh ----------
  - url: "https://api.github.com/repos/cli/cli"
    supports: current
    claim: "cli/cli, owner.type=Organization(cli), MIT, 별 47,565, 2019-10-03 생성. README 에 새 명령을 내려는 「hubber」(GitHub 직원) 안내가 있고 문서가 docs.github.com 에 있다. 최근 6개월 커밋 1,362건, 상위 BagToad 343건(25%). 전체 상위 기여자 mislav · BagToad · williammartin · babakks 등. 최신 v2.106.1(2026-12-04), v2.106.0(11-25), v2.105.0(11-18) — 대략 주 1회. 열린 이슈+PR 1,165."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.88.1", latest: "2.106.1"}
    certainty: confirmed
  - url: "https://blog.github.com/changelog/2026-04-22-github-cli-opt-out-usage-telemetry/"
    supports: alternative
    claim: "「With the release of v2.91.0, GitHub CLI sends pseudonymous usage telemetry.」 기본으로 켜지고 사용자가 끈다. 끄기: export GH_TELEMETRY=false · export DO_NOT_TRACK=true · gh config set telemetry disabled(환경 변수가 설정값보다 앞섬). GH_TELEMETRY=log 는 보내지 않고 stderr 로 보여 준다. docs.github.com 문서: 보내는 예시는 OS · 아키텍처 · CLI 판 · 명령과 플래그 · 기기 식별자 · 시각이고, GitHub Enterprise Server 대상이면 수집하지 않는다. 확장 · Copilot CLI 는 이 설정 밖이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.88.1(2.91.0 이전 판)", latest: "2.106.1"}
    certainty: confirmed
  - url: "https://api.github.com/repos/cli/cli/security-advisories"
    supports: alternative
    claim: "최근 1년(2025-12-07 이후) gh 보안 권고는 적어도 19건이고 대부분 Low. High 1건: CVE-2026-48501(인증 헤더가 TUF 미러로 감, 2026-05-27, 2.93.0 에서 고침). Medium: CVE-2026-59831(codespace jupyter 명령 실행, 2.96.0) · CVE-2026-64654(터미널 이스케이프 주입, 2.97.0) · GHSA-39wj-f2f4-978v(심볼릭 링크로 대상 밖에 쓰기, 2.102.0). 2026-11-25 Low 7건은 2.106.0 에서 고침. 응답이 잘려 나머지 건수는 확인 못 함. gh 는 무료이고 GitHub 서버와 통신한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.88.1", latest: "2.106.1"}
    certainty: uncertain
  # ---------- mattpocock-skills ----------
  - url: "https://api.github.com/repos/mattpocock/skills"
    supports: alternative
    claim: "mattpocock/skills, owner.type=User(개인 계정), MIT, 별 341,698, 포크 29,006, 2026-02-03 생성, pushed_at 2026-12-07. 기여자 상위: mattpocock 542 · claude 15 · github-actions[bot] 9 · TESTPERSONAL 8(mattpocock 94.4%). 최근 6개월 커밋 492건, author:mattpocock 445건(90%). 최근 3개월 136건. README 는 개인의 skill 모음(「My agent skills that I use every day」)이고 aihero.dev 뉴스레터로 연결된다. 회사가 맡는다는 표기는 못 찾음."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/mattpocock/skills/releases"
    supports: both
    claim: "최신 v1.3.2(2026-10-29), v1.3.1 · v1.3.0(2026-10-04), v1.2.x(2026-08), v1.0.0(2026-06-17). 대부분 github-actions[bot] 이 게시. 열린 이슈 204, 2026-09-07 이후 닫힌 이슈 588. 저장소 보안 권고 0건. 공식 마켓플레이스 marketplace.json 은 sha 49dd158…(=1.3.1)로 고정해 upstream v1.3.2 보다 한 판 뒤. GitHub 화면에 「Only collaborators can create PRs」 표시(UI 에서 읽음)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "설치 1.3.1 · testing.md 출처 v1.3.2", latest: "1.3.2"}
    certainty: confirmed
  - url: "https://claude.com/plugins/mattpocock-skills"
    supports: alternative
    claim: "공식 마켓플레이스 등재(설치 명령 mattpocock-skills@claude-plugins-official), 설치 수 1,745, 「Anthropic verified」 표시 없음(같은 페이지의 다른 플러그인에만 있음). 별 수와 설치 수의 차이가 커서 수치는 페이지 요약에서 읽은 값으로만 둔다. 사용 기록 전송 코드는 README · 설치본 skills 폴더 grep 에서 못 찾음."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/dependencies.md"
    anchor: "| gh | 2.88.1 | 2026-11-26 | 멈춤 |"
    line: 16
    claim: "qg 는 gh 를 멈춤 강도로 의존하고, 잰 최소 판은 2.88.1(2026-11-26)이다. 이 판은 gh 사용 기록 전송이 들어온 2.91.0 보다 낮다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/quality-gates/dependencies.md"
    anchor: "| pr-review-toolkit | — | — | 기록 |"
    line: 18
    claim: "pr-review-toolkit 은 판을 재지 못하는 외부 플러그인이라 기록 강도로 적혀 있고, 없으면 그 리뷰어를 건너뛴다(optional)."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "| 정확성 | `pr-review-toolkit:code-reviewer` | 항상 |"
    line: 382
    claim: "qg 는 pr-review-toolkit 의 code-reviewer 를 항상 부르고, pr-test-analyzer · silent-failure-hunter · type-design-analyzer · comment-analyzer 는 조건부로 부른다(385–388행). 외부 리뷰어는 subagent_type 「pr-review-toolkit:<리뷰어>」 로 띄운다(508행)."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/dependencies.md"
    anchor: "| superpowers | 7.0.2 | 2026-11-29 | 알림 |"
    line: 18
    claim: "spec-distill 은 superpowers 7.0.2 를 알림 강도로 의존한다. 없으면 컨텍스트 쌓기는 brief 까지만 가고 지휘자는 진입에서 멈춘다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/references/conducting-step-5.md"
    anchor: "부를 skill: `superpowers:systematic-debugging` · `superpowers:requesting-code-review`(틀) · `superpowers:receiving-code-review` · `superpowers:verification-before-completion`"
    line: 16
    claim: "지휘 절차는 superpowers 의 skill 넷을 부른다. qg-review.md 316행도 고침을 superpowers:receiving-code-review 로 받는다고 적는다."
    touches: []
    decides: []
  - id: RC6
    path: "shared/codex/detect_codex.sh"
    anchor: "CODEX_VERSION_FLOOR='0.118.0'"
    line: 122
    claim: "codex 판 바닥은 0.118.0 이고, 0.120.0/1/2 만 known-bad 로 막는다(110–111행). 바닥과 차단 목록 어느 쪽도 CVE-2026-19591/19592 영향 범위(~0.130.0)를 막지 않는다."
    touches: []
    decides: []
  - id: RC7
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "codex exec - \\ -C \"$PROJECT_DIR\" -s read-only … -c 'project_doc_max_bytes=0' -c 'tools.web_search=false' -c 'web_search=\"disabled\"' --json"
    line: 249
    claim: "codex 러너는 읽기 전용 샌드박스 · 웹 끔 인자만 넘기고 analytics.enabled 나 otel.metrics_exporter 를 건드리지 않는다. plugins/ · shared/ 전체에서 analytics · telemetry · NONESSENTIAL · SUPERPOWERS_DISABLE 를 다루는 자리는 없다(grep 결과 e2e-scenarios.md 의 무관한 한 줄뿐)."
    touches: []
    decides: []
  - id: RC8
    path: "plugins/quality-gates/README.md"
    anchor: "`DEVBREW_QUALITY_GATES_DISABLE_CODEX=1` | codex 리뷰(`scripts/run_codex_reviewer.sh`) 완전 skip"
    line: 502
    claim: "qg 는 codex 리뷰를 통째로 끄는 스위치만 두고, codex 로 보내는 의도 본문만 따로 끄는 스위치는 없다(391–392행)."
    touches: []
    decides: []
  - id: RC9
    path: "docs/testing.NOTICE.txt"
    anchor: "저장소: https://github.com/mattpocock/skills / 경로: skills/engineering/tdd/ (플러그인 mattpocock-skills 판 1.3.2)"
    line: 4
    claim: "mattpocock-skills 는 실행 의존이 아니라 docs/testing.md 의 TDD 부분을 옮겨 온 원문 출처다(커밋 d1478fc, 태그 v1.3.2, MIT 전문 첨부). plugins/ 아래에서 mattpocock · feature-dev 를 부르는 자리는 없다(CHANGELOG · tests 제외 grep)."
    touches: []
    decides: []
  - id: RC10
    path: "docs/superpowers/intent/2026-12-07-qg-rethink-intent.md"
    anchor: "Claude Code 기본 code-review 명령이나 Workflow 를 쓰는 자리는 없고, feature-dev 와 superpowers 의 agent 를 부르는 자리도 없다."
    line: 25
    claim: "의도 seed 는 qg 가 바깥에 맡긴 것을 pr-review-toolkit 리뷰어 다섯 · codex CLI · gh 로 적는다. code-review · feature-dev 플러그인은 이 세션에 깔린 후보로만 이름이 나온다(31행)."
    touches: []
    decides: []
  # --- 리뷰 diff 얻기 · 생성 파일 · 재검증 (설치본 원문; 레포 밖 경로라 절대경로로 적음) ---
  - id: RC11
    path: "/Users/jeonghokim/.claude/plugins/cache/claude-plugins-official/pr-review-toolkit/1.0.1/agents/code-reviewer.md"
    anchor: "By default, review unstaged changes from `git diff`. The user may specify different files or scope to review."
    line: 21
    claim: "pr-review-toolkit code-reviewer(model: opus)는 기본으로 git diff(unstaged)를 보고, 범위는 부르는 쪽이 정한다. 생성 파일 · lock · minified 를 빼는 처리는 agent 여섯 어디에도 없다. 재검증 단계는 없고, 자기 확신 점수 「Only report issues with confidence ≥ 80」 으로 걸러낼 뿐이다(41행). agent 여섯 모두 tools: 줄이 없어 모든 도구를 물려받는다. 나머지 넷은 model: inherit, code-simplifier 는 opus. 명령 /review-pr 은 git diff --name-only 와 gh pr view 로 범위를 잡고 결과를 모으기만 하며 재검증 단계가 없다(commands/review-pr.md 30–33행, 57–63행)."
    touches: []
    decides: []
  - id: RC12
    path: "/Users/jeonghokim/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/skills/requesting-code-review/code-reviewer.md"
    anchor: "git diff --stat [BASE_SHA]..[HEAD_SHA] / git diff [BASE_SHA]..[HEAD_SHA]"
    line: 29
    claim: "superpowers requesting-code-review 는 general-purpose 하위 agent 에게 BASE/HEAD SHA 를 주고 리뷰어가 직접 git diff 를 돌린다. 생성 파일을 빼는 처리는 없고, diff 가 크면 「review it in passes yourself」 라고 하며 하위 agent 분할은 금지한다(56–61행). 리뷰어 틀 안에 재검증 단계는 없다. 리뷰어가 버린 판단 목록(Declined to judge)을 실행자가 판정하게 하고(45–48행), 받는 쪽 skill receiving-code-review 가 「VERIFY: Check against codebase reality」 를 지시한다(SKILL.md 21행)."
    touches: []
    decides: []
  - id: RC13
    path: "/Users/jeonghokim/.claude/plugins/cache/claude-plugins-official/code-review/1.0.1/commands/code-review.md"
    anchor: "5. For each issue found in the previous step by agents 3 and 4, launch parallel subagents to validate the issue."
    line: 56
    claim: "code-review 플러그인(명령 /code-review)은 PR 단위로 gh pr diff/view 를 쓰고(allowed-tools, 2행), bug agent 둘이 찾은 지적마다 검증 agent 를 띄워 확인되지 않은 지적을 거른다(56–58행). 생성 파일을 빼는 처리는 없다. --comment 일 때만 PR 에 인라인 코멘트를 단다(64행). feature-dev 의 code-reviewer 는 tools: 에 Bash 가 없는데 본문은 git diff 를 지시한다(agents/code-reviewer.md 4·13행, 업스트림 이슈 #4235 와 같은 내용)."
    touches: []
    decides: []
unanswered: "superpowers 관리자를 Prime Radiant 가 고용하는지 적힌 1차 자료 · codex 와 gh 의 실제 설치 판 · superpowers dev 브랜치를 넣은 최근 3개월 커밋 수 · 공식 마켓플레이스 Anthropic verified 기준 페이지 원문은 확인 못 함"
~~~~

### 조사 3 — open-researcher · R1 · 묶음 1

~~~~
## 조사 보고: Claude Code 안에서 쓰는 코드 리뷰 · 검증용 바깥 플러그인 · skill (2026-12-07 확인)

모두 오늘 직접 연 자료입니다. `decides` 는 모두 빈 배열입니다. `<open_decisions>` 가 비어 있어서 연결할 OQ 가 없습니다. 전제 P 목록도 받지 못해 `touches` 도 비웠습니다.

`supports` 는 계약 정의대로 붙였습니다.
- **current**: 이 기능은 바깥 것이 대신하지 못한다는 사실
- **alternative**: 바깥 것이 대신할 수 있다는 사실

```yaml
evidence:
  # ── A. Anthropic 공식 마켓플레이스 ─────────────────────────────
  - url: "https://github.com/anthropics/claude-plugins-official"
    supports: both
    claim: "공식 마켓플레이스 저장소. 소유자는 anthropics 조직, 별 49.4k, 라이선스 Apache-2.0. README 에 따르면 외부 플러그인은 claude.ai/directory/manage 로 제출하고, 이 저장소 PR 은 보지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/.claude-plugin/marketplace.json"
    supports: both
    claim: "marketplace.json 의 리뷰 · 검증 관련 항목. Anthropic 작성: code-review, pr-review-toolkit, feature-dev, security-guidance, claude-security, code-modernization, math-olympiad. 외부 회사: coderabbit, greptile, qodo, sonarqube, semgrep, aikido, jfrog, aws-agents-for-devsecops, snowflake-cortex-code, mergify. 외부 개인: superpowers(obra). codex 나 OpenAI 를 이름이나 설명에 담은 항목은 0건이다(약 316개 항목을 두 번에 나눠 읽음)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/code-review/commands/code-review.md"
    supports: alternative
    claim: "code-review 플러그인 v1.0.1 의 명령 원문. 단계는 다음과 같다. Haiku 가 건너뛸지 검사한다 → CLAUDE.md 를 찾는다 → Sonnet 이 요약한다 → 병렬 에이전트 4개(Sonnet 2개는 CLAUDE.md 준수, Opus 2개는 버그 · 보안 · 논리)가 찾는다 → 'For each issue found ... by agents 3 and 4, launch parallel subagents to validate the issue' 로 확인한다 → 확인에 실패한 지적은 버린다. --comment 를 주면 `gh pr comment`(요약)와 `mcp__github_inline_comment__create_inline_comment`(인라인)로 게시한다. 테스트는 돌리지 않는다. 생성 파일을 빼는 처리는 원문에 없다. 확인 에이전트에게 누가 낸 지적인지 가리라는 지시도 원문에 없다. 'Pre-existing issues' 는 거짓 양성 목록의 한 줄로만 나온다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/commits?path=plugins/code-review&per_page=10"
    supports: both
    claim: "code-review 플러그인의 최근 커밋은 2026-10-26('bring in the newer command from anthropics/claude-code', 'add version 1.0.1')이다. 그 전 커밋은 2026-02-20 이다. 설치 수는 claude.com 목록 기준 438,525, 'Anthropic verified' 표시가 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://claude.com/plugins/code-review"
    supports: both
    claim: "claude.com 플러그인 목록의 설치 수(단위: Installs). code-review 438,525 · pr-review-toolkit 114,856 · feature-dev 256,017 · security-guidance 241,800 · superpowers 1,009,371 · greptile 56,611 · coderabbit 32,361 · claude-security 8,580(이것만 'In beta'). 모두 'Anthropic verified' 표시. 플러그인마다 claude.com/plugins/<이름> 페이지를 따로 열어 읽었다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/pr-review-toolkit/commands/review-pr.md"
    supports: current
    claim: "pr-review-toolkit 의 review-pr: `git diff --name-only` · git status 로 바뀐 파일을 잡고, 기준 브랜치는 정하지 않는다. 에이전트는 6개다(code-reviewer · pr-test-analyzer · comment-analyzer · silent-failure-hunter · type-design-analyzer · code-simplifier). 독립 재검증 단계 없음, PR 게시 없음, 생성 파일 제외 없음. pr-test-analyzer 원문은 테스트를 실행하지 않고 커버리지만 정적으로 읽는다('Focus on behavioral coverage'). 플러그인 경로의 최근 커밋은 2026-10-26(판 문자열만 바꿈)과 2026-04-28 이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/feature-dev/agents/code-reviewer.md"
    supports: current
    claim: "feature-dev 의 code-reviewer 에이전트 frontmatter 는 model: sonnet, tools 에 Bash 가 없다(BashOutput · KillShell 만 있음). 기본 범위는 unstaged `git diff` 다. 0–100 점을 매겨 80 이상만 보고한다. 별도 재검증, 테스트 실행, PR 게시는 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/security-guidance/README.md"
    supports: current
    claim: "security-guidance 의 세 층: 편집 때 정규식 경고, Stop 훅 diff 리뷰(최신 Opus 한 번 호출), 커밋 · 푸시 리뷰어(Agent SDK, 처음 쓸 때 pip 로 설치). 찾은 지적을 확인하는 단계는 원문에 없다. 데이터는 기본으로 api.anthropic.com 에 가고, Bedrock · Vertex · Foundry · 게이트웨이로 바꿀 수 있다. 끄는 환경 변수: SECURITY_GUIDANCE_DISABLE=1 · ENABLE_CODE_SECURITY_REVIEW=0 등. 'The plugin sends them nowhere itself' — 사용 지표는 플러그인이 직접 보내지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/claude-security/README.md"
    supports: both
    claim: "claude-security(Anthropic, 마켓플레이스 'In beta'): 변경분 스캔(브랜치 diff · PR diff) 뒤, 지적마다 반증을 맡은 독립 검증자에게 넘긴다('independent verifiers whose job is to disprove it'). 사용 횟수를 Claude Code 텔레메트리로 보내며 DISABLE_TELEMETRY=1 로 끈다. 기본으로 격리 없이 사용자 권한으로 돈다. 결과는 비결정적이다. 최근 커밋은 2026-11-25(v0.13.1)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/claude-security/agents/scan-verifier.md"
    supports: both
    claim: "scan-verifier 원문: 'try to disprove it', 'You are one voter on this finding... the panel's arithmetic is done outside every model'. 찾은 쪽의 신원을 가린다는 문장은 없다. 'the evidence the reporter cited' 라는 말로 보아 보고자가 든 근거가 검증자에게 전달된다. 보안 지적 전용이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/plugins/claude-security/CI.md"
    supports: both
    claim: "claude-security 의 GitHub Actions 모드: PR 마다 코멘트 리뷰를 하나 단다(승인 · 변경 요청은 안 함). fail_on 으로 막는 체크가 된다. GitHub.com 과 GitHub 호스트 Linux 러너만 지원하고, 머지 큐 · push 이벤트는 지원하지 않는다. 생성 파일 제외는 원문에 없다. (실제로 연 주소: https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/claude-security/CI.md)"
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/math-olympiad/README.md"
    supports: both
    claim: "math-olympiad(Anthropic)의 검증자는 'sees only the clean proof, never the reasoning trace' — 풀이 과정을 가린다. 만든 쪽 신원을 가리는지는 언급이 없다. 코드 리뷰용이 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── B. Claude Code 에 들어 있는 리뷰 · 관리형 서비스 ─────────────
  - url: "https://code.claude.com/docs/en/code-review-local"
    supports: alternative
    claim: "/code-review(별칭 /review)는 Claude Code 에 들어 있는 bundled skill 이다('there is no SKILL.md file on disk'). 모든 플랜에서 쓰고 세션 사용량으로 센다. 대상은 브랜치 · PR 번호 · 범위 · 경로를 받는다. --comment 는 GitHub PR 인라인 코멘트로 게시한다(GitLab 은 glab 으로 노트 하나). 그 밖에 --fix · --max-findings(v2.1.288+), effort 단계가 있다. CLAUDE.md 는 따르고 REVIEW.md 는 읽지 않는다. 같은 이름의 프로젝트 skill 로 덮어쓸 수 있다. 테스트 실행, 기준 대비 테스트 비교, 생성 파일 제외에 대한 언급은 없다. 다른 회사 모델은 쓰지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "레포에서 Claude Code 판을 읽지 못함", latest: "문서가 v2.1.227 · v2.1.257 · v2.1.288 · v2.1.309 를 기능별 최소 판으로 적음"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/ultrareview"
    supports: both
    claim: "ultrareview(/code-review ultra)는 research preview 다. Anthropic 클라우드 샌드박스에서 돌며 'every reported finding is independently reproduced and verified' 라고 적혀 있다. claude.ai 로그인이 필요하고 Bedrock · Vertex · Foundry · ZDR · HIPAA · CMEK 에서는 쓸 수 없다. 무료 3회 뒤로는 사용 크레딧으로 과금하며, 리뷰 한 번에 보통 $5–25 다. 브랜치 모드는 저장소를 클라우드로 올린다. diff 상한은 기본 500파일 · 8,000줄. --post 는 PR 에 일반 코멘트 하나를 사용자 GitHub 계정으로 다는데, 게시는 Anthropic API 가 한다. `claude ultrareview` 서브커맨드는 rc 0/1/130 이고 --json 을 지원한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/code-review"
    supports: both
    claim: "관리형 Code Review 는 Team · Enterprise 플랜용이다. Claude GitHub App 으로 Anthropic 인프라에서 돈다. 'a verification step checks findings ... before they're reported'. 인라인 코멘트 + 요약 + 'Claude Code Review' 체크 런을 단다. 'without building or running your code' — 코드를 빌드 · 실행하지 않는다. 모델은 고를 수 없다(Claude 만). ZDR · HIPAA · CMEK 에서는 쓸 수 없다. 세션 밖(GitHub 앱)에서 돈다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/code-review-customize"
    supports: both
    claim: "관리형 Code Review 는 REVIEW.md 에 'Generated files under `src/gen/` and any `*.lock` file' 같은 제외 지시를 적어 생성 파일 지적을 끌 수 있다. 다만 기본 브랜치가 보호되어 있어야 경로 제외가 적용된다. 로컬 /code-review 는 REVIEW.md 를 읽지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-code-action"
    supports: both
    claim: "anthropics/claude-code-action: anthropics 조직, 별 10,229, 열린 이슈 973, MIT, 마지막 push 2026-12-05. GitHub Actions(CI) 에서 돈다. 세부 기능 원문은 읽지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-code-security-review"
    supports: both
    claim: "anthropics/claude-code-security-review(GitHub Action): 별 7,292, MIT, 마지막 push 2026-02-11(최근 3개월 push 없음), archived 아님. CI 전용이다. 원문은 읽지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── C. OpenAI 공식 codex 연동 ──────────────────────────────────
  - url: "https://github.com/openai/codex-plugin-cc"
    supports: alternative
    claim: "OpenAI 의 공식 Claude Code 플러그인 'codex'(openai 조직). 별 35.8k, 포크 2.5k, 열린 이슈 299, 열린 PR 252, Apache-2.0. 설치: `/plugin marketplace add openai/codex-plugin-cc` → `/plugin install codex@openai-codex`. 따로 런타임을 두지 않고, 로컬 전역 `codex` 바이너리와 Codex app server 를 감싼다. ~/.codex/config.toml 설정과 인증을 그대로 쓴다. ChatGPT 구독(Free 포함) 또는 OpenAI API 키, Node 18.18 이상이 필요하고 'Usage will contribute to your Codex usage limits'. Anthropic 공식 마켓플레이스에는 올라 있지 않다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "레포는 플러그인 미사용 — codex CLI 를 직접 감쌈(바닥 0.118.0)", latest: "플러그인 1.0.6"}
    certainty: confirmed
  - url: "https://api.github.com/repos/openai/codex-plugin-cc/commits?per_page=15"
    supports: both
    claim: "최근 커밋 날짜: 2026-07-08(bryane-oai, 'Remove shell expansion for git commands (#447)'), 2026-06-23(v1.0.5, /codex:transfer), 2026-04-18(v1.0.4), 2026-04-08(v1.0.3). 2026-07-08 이후 커밋이 없으므로 최근 3개월(9–12월) 커밋은 0건이다. 릴리스는 모두 dkundel-openai 가 게시했다. 커밋 작성자는 -oai 접미 계정 여럿과 외부 기여자 여럿이다. 열린 이슈에 대한 응답은 rate limit(HTTP 403/429)으로 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/README.md"
    supports: alternative
    claim: "명령: /codex:review(Codex 의 기본 리뷰, 읽기 전용, 대상은 작업 트리 또는 --base <ref>, 초점 지시를 받지 않음), /codex:adversarial-review(초점 글을 받는 반박형 리뷰, 읽기 전용), /codex:rescue(작업 위임, 변경 가능), /codex:transfer, status · result · cancel. 리뷰 게이트(Stop 훅, 끄고 켜는 설정)는 'can create a long-running Claude/Codex loop and may drain usage limits quickly' 라고 경고한다. 데이터 · 텔레메트리 절은 따로 없다. PR 게시 기능은 원문에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/plugins/codex/scripts/lib/git.mjs"
    supports: both
    claim: "git.mjs 원문: 브랜치 모드는 `merge-base HEAD <base>` 로 `${mergeBase}..HEAD` 범위를 쓰고 커밋된 변경만 본다. git 은 shell:false 로 돈다. untracked 는 `ls-files --others --exclude-standard` 로 모으고 24KB 초과 · 바이너리 · 디렉터리는 뺀다. 파일 2개 이하이면서 256KB 이하일 때만 diff 를 프롬프트에 싣고, 넘으면 'self-collect'(리뷰어가 읽기 전용 git 으로 직접 diff 를 본다)로 간다. 추적 파일에는 생성 파일 · lockfile 제외 규칙이 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/plugins/codex/scripts/codex-companion.mjs"
    supports: both
    claim: "review 는 app server 의 기본 리뷰를 부른다(대상 { type: 'uncommittedChanges' } 또는 { type: 'baseBranch' }). 이 파일에서는 샌드박스 값을 지정하지 않는다. adversarial-review 는 prompts/adversarial-review 템플릿과 `sandbox: \"read-only\"`, schemas/review-output.schema.json 으로 돈다. 이 파일 자체에는 네트워크 · 분석 · GitHub 게시 코드가 없다(lib/codex.mjs 등은 열어 보지 않았다)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/plugins/codex/schemas/review-output.schema.json"
    supports: alternative
    claim: "adversarial-review 의 출력 스키마는 verdict enum [approve, needs-attention], summary, findings[severity critical|high|medium|low, file, line_start, line_end, confidence 0–1, recommendation], next_steps 로 이루어진다. 판정 한 줄에 해당하는 필드가 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/openai/codex-plugin-cc/security-advisories"
    supports: both
    claim: "codex-plugin-cc 에 게시된 GitHub 보안 권고는 0건(빈 배열)이다. v1.0.6 의 'Remove shell expansion for git commands' 수정 내용은 PR 본문을 열지 못해(403) 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://learn.chatgpt.com/docs/cli/reference"
    supports: both
    claim: "Codex CLI 공식 레퍼런스: `codex review` 는 'Stable' 이고, 플래그는 --uncommitted · --base <branch> · --commit <SHA> · PROMPT(- 이면 stdin) · --trust · --strict-config 다. 'The `codex mcp-server` command and standalone `codex-mcp-server` binary have been removed' — Codex 를 MCP 서버로 붙이는 길은 없어졌고, 문서는 app server 를 대신 가리킨다. (developers.openai.com/codex/config-reference.md 가 308 로 learn.chatgpt.com 으로 넘어가 거기서 읽었다.)"
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "레포 러너는 `codex exec -` 를 쓰고 바닥 0.118.0", latest: "npm @openai/codex 0.174.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-reference.md"
    supports: both
    claim: "Codex 설정 레퍼런스: `analytics.enabled` 는 'Enable or disable analytics for this machine or profile' 이고 설정하지 않으면 클라이언트 기본값을 따른다(기본값이 무엇인지는 적혀 있지 않다). `otel.metrics_exporter` 는 'The default, `statsig`, follows `analytics.enabled`'. 따라서 codex CLI 를 감싸는 쪽은 레포 자체 러너든 codex-plugin-cc 든 같은 분석 설정을 물려받고, analytics.enabled=false 로 끌 수 있다. `feedback.enabled` 의 기본값은 true(/feedback 제출)다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://registry.npmjs.org/@openai/codex/latest"
    supports: both
    claim: "@openai/codex 최신판은 0.174.0, 라이선스 Apache-2.0."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "바닥 0.118.0(레포에 고정된 판 없음)", latest: "0.174.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/sendbird/cc-plugin-codex/main/README.md"
    supports: current
    claim: "sendbird/cc-plugin-codex(Sendbird 조직, Apache-2.0)는 방향이 반대다. Codex 안에서 Claude Code 를 리뷰어로 부른다('Codex stays in charge of the thread'). Claude Code 안에서 다른 회사 모델을 부르는 길은 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── D. 그 밖의 다른 회사 모델로 리뷰 ────────────────────────────
  - url: "https://api.github.com/repos/BeehiveInnovations/pal-mcp-server"
    supports: alternative
    claim: "PAL MCP(옛 이름 Zen MCP). BeehiveInnovations 조직 소유, 별 11,885, 열린 이슈 158, 마지막 push 2026-11-23. 기여 수는 guidedways 709건으로 압도적이고, 다음은 PatrykIti 93 · github-actions 92 · 그 밖 30건 이하다. 조직 이름이지만 실제 기여는 한 사람에 몰려 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/BeehiveInnovations/pal-mcp-server/main/README.md"
    supports: alternative
    claim: "PAL README: Gemini · OpenAI · OpenRouter · Azure · X.AI · DIAL · Ollama 가운데 .env 에 키가 있는 제공자를 켠다. 그래서 OpenRouter 등 제3자 서버로 코드가 갈 수 있다. clink 는 Codex CLI · Gemini CLI 를 하위 에이전트로 띄운다. codereview(여러 단계, 두 번째 모델에게 넘김) · consensus · precommit 도구가 있다. precommit 이 테스트를 돌리는지는 원문에 없다. 텔레메트리 언급은 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/BeehiveInnovations/pal-mcp-server/main/LICENSE"
    supports: both
    claim: "GitHub API 는 PAL 라이선스를 SPDX NOASSERTION 으로 표시한다. 파일은 Apache 2.0 본문이지만 요약 도구가 '파생물 고지 면제' 괄호 추가와 2조 허락 문구가 표준과 다르다고 보고했다. 원문 대조를 직접 하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://github.com/gemini-cli-extensions/code-review"
    supports: current
    claim: "Google 의 code-review 확장은 Gemini CLI 안에서 도는 것이고 Claude Code 플러그인이 아니다. 검색에서 Claude Code 용 Google 공식 플러그인은 찾지 못했다. Gemini CLI 를 감싼 Claude Code 플러그인(m-ghalib/gemini-plugin-cc · abiswas97/gemini-plugin-cc 등)은 개인 저장소다. 검색 요약에는 Gemini CLI 가 Antigravity CLI 로 넘어갔다는 정보도 있다(2차, 확인 안 함)."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ── E. 외부 회사 리뷰 서비스 플러그인(공식 마켓플레이스 등재) ─────
  - url: "https://raw.githubusercontent.com/coderabbitai/skills/main/README.md"
    supports: current
    claim: "coderabbit 플러그인(coderabbitai 조직, 별 236, MIT, push 2026-12-04). 로컬 리뷰는 CodeRabbit CLI 와 그 계정 로그인이 필요하고 'selected changes and required repository context to CodeRabbit' 을 보낸다(제3자 서버). 원격 MCP 도 있다. 자동 훅은 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://www.coderabbit.ai/pricing"
    supports: current
    claim: "CodeRabbit 가격: Essentials $30 · Team $60 · Advanced $90(사용자 1명당 월, 연간 결제 시 20% 할인). 무료는 공개 저장소 오픈소스 플랜뿐이다. CLI 의 무료 한도는 페이지에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/greptileai/skills/main/README.md"
    supports: current
    claim: "greptile 플러그인(greptileai 조직, 별 451, MIT, push 2026-12-04)은 Greptile MCP 서버와 CLI(greptile login)를 묶는다. 코드는 Greptile 서비스로 간다고 짐작되지만 README 에 명시는 없다. 가격 페이지에는 Starter 무료(개발자 1명, 월 50 크레딧), Pro 는 크레딧당 $1 로 적혀 있다(https://www.greptile.com/pricing)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ── F. 차등 테스트 ─────────────────────────────────────────────
  - url: "https://github.com/seanjohnson-dev/baseline"
    supports: alternative
    claim: "baseline(Claude Code 플러그인 + CLI): 실패한 테스트마다 NEW · PRE-EXISTING · FLAKY · ENVIRONMENT · UNKNOWN 으로 가른다. 실패한 테스트만 작업 트리와 '임시 detached git worktree' 의 기준 커밋에서 각각 여러 번 다시 돌린다. 지원 러너: pytest · vitest · jest · node --test · go test · cargo test · rspec. 'Baseline itself makes no network calls'. 개인 계정(User), 별 1, 만든 날 2026-10-28, 마지막 push 2026-11-10, MIT. 작성자 스스로 비공개 프로젝트 2개와 작은 Python 프로젝트 몇 개에서만 시험했다고 적었다. 플러그인 원문(skill · hook)은 읽지 않고 README 만 읽었다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/EnricoMi/publish-unit-test-result-action"
    supports: current
    claim: "EnricoMi/publish-unit-test-result-action: 개인 계정, 별 757, Apache-2.0, push 2026-12-01. GitHub Action(CI 전용)이다. compare_to_earlier_commit(기본 true)으로 앞선 커밋과 테스트 결과를 견준다(README 조각으로 확인). 기준 커밋을 어떻게 고르는지는 확인하지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://docs.mergify.com/cli/agents"
    supports: current
    claim: "mergify 플러그인(공식 마켓플레이스 등재, Mergify 회사)은 mergify CLI 를 몬다. Test Insights(현 이름 Test Engine)의 flaky 판정 · 격리용이며 Mergify SaaS 데이터를 쓴다. 기준 대 변경 실행 비교 기능인지는 확인하지 못했다(검색 요약만 봄)."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ── G. 재판정 · 출처 가리기 · skill 모음 ─────────────────────────
  - url: "https://raw.githubusercontent.com/obra/superpowers/main/skills/receiving-code-review/SKILL.md"
    supports: current
    claim: "superpowers 의 receiving-code-review 는 'VERIFY: Check against codebase reality' 로 지적을 코드에 대어 확인하라고 한다. 그러나 출처를 가리지 않고 오히려 출처를 판단에 쓴다: 'External feedback - be skeptical, but check carefully', 사용자 피드백은 신뢰한다. requesting-code-review 는 general-purpose 하위 에이전트에 BASE_SHA..HEAD_SHA 를 준다. 재검증 · PR 게시 · 테스트 실행 단계는 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "7.0.2(레포 기록 docs/superpowers/intent/2026-12-06-model-routing-brief-context.state.md 의 설치 경로)", latest: "7.0.2(main 의 .claude-plugin/plugin.json)"}
    certainty: confirmed
  - url: "https://api.github.com/repos/obra/superpowers"
    supports: both
    claim: "superpowers: 개인 계정(obra), 별 334,228, 열린 이슈 390, MIT, push 2026-11-28. 기여 수는 obra 529 · arittr 79 · 그 밖 8건 이하다. claude.com 목록 설치 수 1,009,371, 'Anthropic verified'."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/skills/contents/skills"
    supports: current
    claim: "anthropics/skills(조직, 별 205,366, push 2026-12-04)의 skills/ 아래 19개 가운데 코드 리뷰 skill 은 없다. webapp-testing · skill-creator 는 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/giftedprocrastinator/judge-skill"
    supports: current
    claim: "judge-skill: 새로 띄운 격리 하위 에이전트가 저장소 · diff · 주장만 보고 판정한다(검색 요약 기준). 별 1, 2026-07-14 에 한 번 push 하고 끝. 계정 종류는 Organization 이다. 원문은 읽지 않았다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://github.com/wan-huiyan/agent-review-panel"
    supports: current
    claim: "agent-review-panel: 리뷰어 4–6명 토론 → 판정자, blind final scoring, P0/P1 검증 단계가 있다(검색 요약 기준). 개인 계정, 별 39, push 2026-09-22, MIT. 원문은 읽지 않았다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain

repo_claims:
  - id: RC1
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "codex exec - \\ -C \"$PROJECT_DIR\" -s read-only ... -c 'web_search=\"disabled\"' --json"
    line: 249
    claim: "레포의 다른 계열 리뷰어는 codex-plugin-cc 를 쓰지 않는다. `codex exec -` 를 stdin 프롬프트 · read-only 샌드박스 · 웹 검색 끔 · project_doc_max_bytes=0 · --json 으로 직접 부르고, 추론 강도는 고정하지 않고 사용자 codex 설정을 따른다(233–236행 주석)."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "| `version_below_floor` | version_below_floor — stdin prompt(`codex exec -`)는 0.118.0 이상이 필요하다 |"
    line: 597
    claim: "레포가 요구하는 codex CLI 의 바닥판은 0.118.0 이다. 레포에 고정된 판은 없다(시험용 mock 만 0.117.0 · 0.145.0 을 흉내 낸다)."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "익명화 전 목록(`$RV/findings.yaml`)과 대응표(`$RV/recritic-map.json`)는 `$RV` 에만 둔다 — 재비판자가 읽기 도구로 닿으면 누가 낸 지적인지 모른다는 전제가 깨진다."
    line: 684
    claim: "재비판은 `synthesize_findings.py prepare` 로 익명화한 지적 목록과 raw diff(커밋 메시지 없음)만 받는다. 출처 대응표는 재비판자가 닿지 않는 폴더에 둔다. 바깥 후보(code-review 플러그인 · claude-security scan-verifier · superpowers)의 원문에는 지적의 출처를 가린다는 문장이 없었다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "# 차등 테스트 절차 — 이번 변경이 닿는 테스트를 기준선 트리와 HEAD 트리에서 각각 돌려 짝짓는다"
    line: 1
    claim: "레포의 차등 테스트는 기준선 트리와 HEAD 트리에서 영향 테스트를 돌려 짝짓는다. 기준선은 merge_base · topic 경계 · 범위의 시작 커밋 가운데 하나다(D0). 기준선에서 돌지 못한 것은 baseline-unrunnable 로 남긴다(R3). 바깥 후보 가운데 같은 일을 하는 것은 개인 저장소 baseline(별 1)뿐이었다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/quality-gates/scripts/review-diff.sh"
    anchor: "review-i<N>.diff       문서 경로를 뺀 diff — 리뷰어가 받는 것"
    line: 23
    claim: "레포의 리뷰 diff 는 doc_paths.py 로 문서 경로를 빼고, 바이너리 · 중첩 레포 · 선언되지 않은 gitlink 는 '리뷰하지 않음'으로 알리며 degraded: yes 로 표시한다. doc_paths.py 에 generated · linguist · lock 문자열은 0건이다. 생성 파일만 따로 빼는 규칙은 이 두 파일에서 보이지 않는다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/quality-gates/scripts/publish-comment.sh"
    anchor: "# publish-comment.sh — qg 게시의 유일한 sink. gh 쓰기는 이 파일에만 있다(AC15)."
    line: 2
    claim: "PR 코멘트 게시는 로컬 세션의 gh 로 하고, origin 을 밝혀(-R) 이 한 파일에서만 한다."
    touches: []
    decides: []
unanswered: "codex-plugin-cc 의 열린 이슈 · PR 대응(GitHub API 403/429), PR #447 본문, lib/codex.mjs 의 네트워크 동작, baseline 플러그인의 skill · hook 원문, judge-skill · agent-review-panel · gemini-plugin-cc 원문, Codex analytics 기본값, Greptile · CodeRabbit CLI 사용분 과금 방식, 레포가 쓰는 Claude Code 판 — 모두 확인하지 못함"
```

### 네 기능별 사실 대조

판단이 아니라 위에서 읽은 원문을 기능별로 모은 것입니다.

**(가) 다른 회사 모델의 눈**
- Claude Code 안에서 이것을 하는 공식 길은 OpenAI 의 `openai/codex-plugin-cc`(v1.0.6) 하나였습니다.
  - Anthropic 공식 마켓플레이스에는 없습니다.
  - 마지막 커밋은 2026-07-08 이고, 최근 3개월 커밋은 0건입니다.
  - 열린 이슈 299개, 열린 PR 252개입니다.
  - 추적 파일의 생성 파일 · lockfile 제외 규칙이 없습니다.
- Codex 를 MCP 서버로 붙이는 길(`codex mcp-server`)은 Codex 공식 문서에 「removed」로 적혀 있습니다.
- PAL MCP 도 같은 일을 하지만 기여가 한 사람에게 몰려 있고, OpenRouter 등 제3자 제공자로 코드가 갈 수 있습니다.
- Google 공식 Claude Code 플러그인은 찾지 못했습니다.
- codex CLI 를 감싸는 쪽은 레포 자체 러너든 플러그인이든 `analytics.enabled` · statsig 지표 설정을 똑같이 물려받습니다. 이 설정은 끌 수 있습니다.

**(나) 차등 테스트**
- 이 일을 하는 Claude Code 플러그인은 `seanjohnson-dev/baseline` 하나만 찾았습니다.
  - 개인 계정이고 별 1, 2026-10-28 에 만들어졌습니다.
- 그 밖에 찾은 것은 CI 전용 Action(EnricoMi, 개인 계정)과 SaaS 인 Mergify 입니다.
- Anthropic 의 리뷰 도구들은 원문에 「테스트를 돌리지 않는다」고 적혀 있습니다: code-review 플러그인, 관리형 Code Review, pr-review-toolkit 의 pr-test-analyzer.

**(다) 출처 가린 재비판**
- 지적을 다시 확인하는 단계가 있는 것:
  - code-review 플러그인
  - claude-security(보안 지적만)
  - 관리형 Code Review
  - ultrareview(재현 검증)
- 이 가운데 지적의 출처를 가린다고 명시한 원문은 찾지 못했습니다.
  - 가장 가까운 것은 math-olympiad 입니다. 검증자에게 풀이 과정을 가리지만, 코드 리뷰용이 아닙니다.
- superpowers 의 receiving-code-review 는 반대로 출처를 판단 근거로 씁니다.

**(라) 판정 한 줄과 PR 코멘트**
- PR 게시를 하는 것:
  - Claude Code 에 들어 있는 `/code-review --comment`(인라인 코멘트)
  - code-review 플러그인의 `--comment`(`gh pr comment` 와 인라인 MCP 도구)
  - ultrareview `--post`(일반 코멘트 하나, 게시는 Anthropic API 가 함)
- 판정 필드가 있는 것: codex-plugin-cc 의 adversarial-review 출력 스키마(`approve` | `needs-attention`). 다만 이 플러그인은 PR 에 게시하지 않습니다.

### 제외 기준과 맞대 본 사실

| 후보 | 해당하는 사실 |
| --- | --- |
| codex-plugin-cc | ChatGPT 구독(Free 포함) 또는 OpenAI API 키가 필요하고 Codex 사용 한도에서 깎입니다. 코드는 OpenAI 로만 갑니다. |
| ultrareview | 무료 3회 뒤 사용 크레딧으로 과금합니다(따로 유료). 클라우드에서 돌고 research preview 입니다. |
| 관리형 Code Review | Team · Enterprise 플랜에서만 씁니다. Claude Code 밖(GitHub 앱)에서 돕니다. |
| claude-code-action · claude-code-security-review · claude-security CI 모드 · EnricoMi Action | CI 에서 돕니다(Claude Code 밖). |
| CodeRabbit · Greptile · Qodo · Mergify | 코드나 테스트 데이터가 제3자 서버로 갑니다. CodeRabbit · Greptile 은 유료 플랜이 있습니다. |
| PAL MCP | 제공자에 따라 제3자 서버로 갑니다. 기여가 한 사람에게 몰려 있습니다. |
| superpowers · baseline · gemini-plugin-cc 류 · judge-skill · agent-review-panel | 개인이 관리합니다. |
| claude-security | 사용 횟수를 텔레메트리로 보냅니다. `DISABLE_TELEMETRY=1` 로 끌 수 있습니다. |

### 찾았지만 열어 보지 못한 것

- spiralhouse/cycletime 의 baseline-check skill: skills.lc 검색 요약만 봤습니다.
- qodo-skills 원문.
- sonarqube 플러그인 원문.
- aws-agents-for-devsecops 의 code review 부분.
- snowflake-cortex-code 의 리뷰 명령.
- alirezarezvani/claude-skills 의 adversarial-reviewer.
- poteto adversarial-review.
- basicmachines-co 의 Adversarial Code Review(Claude 와 Codex 가 서로 반박하는 방식).
- skills-hub 의 github review-pr.
- wshobson/agents 등 큰 에이전트 모음: 검색에도 넣지 않았습니다.
- claude.com/plugins 652개 가운데 처음 25개만 목록으로 봤습니다. 나머지는 marketplace.json 으로 대신 훑었습니다.

### 찾지 못한 곳(「없음」의 범위)

- **codex · OpenAI 플러그인**: Anthropic 공식 marketplace.json 전체(두 번에 나눠 읽음)에 없습니다.
- **리뷰 skill**: anthropics/skills 의 skills/ 목록에 없습니다.
- **Google 공식 Claude Code 플러그인**: 웹 검색 한 번에서 찾지 못했습니다.
- **출처를 가리는 재판정**: 웹 검색 한 번, 그리고 위에서 원문을 읽은 Anthropic · superpowers 의 리뷰 skill · agent 에서 찾지 못했습니다.

### 레포 파일 경로

- `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/run_codex_reviewer.sh`
- `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/review-diff.sh`
- `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/publish-comment.sh`
- `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/skills/quality-pipeline/SKILL.md`
- `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/skills/quality-pipeline/references/differential-test.md`
~~~~

### 조사 6 — orchestrator · R1 · 묶음 2

- 웹 — 기본 리뷰의 클라우드 단계(ultra)는 「a premium feature that bills against usage credits rather than your plan's included usage」 다. 무료 3회는 계정당 한 번이고 그 뒤 「typically $5 to $25 in usage credits」. 브랜치 리뷰는 레포 묶음을 Anthropic 클라우드에 올린다. 기본 500 changed files · 8,000 changed lines 를 넘으면 거절한다. 「research preview」 — https://code.claude.com/docs/en/ultrareview (1차 · 확인 2026-12-07) [→ OQ2]
- 웹 — 로컬 `/code-review` 는 「counts toward your plan's usage or API billing the same way the rest of the session does」. 묶음 skill 이라 디스크에 본문이 없고 같은 이름의 skill 로 바꿔 끼울 수 있다. `--comment` 는 GitHub PR 에 인라인 코멘트로 올린다. 이 페이지에 생성 파일 · lock 파일 · 크기 한도 · 나눠 읽기 · 여러 리뷰어 · 재검증 · 테스트 실행 언급은 없다. 「It doesn't read `REVIEW.md`」 — https://code.claude.com/docs/en/code-review-local (1차 · 확인 2026-12-07) [→ OQ4]
- 웹 — changelog 2.1.337(2026-12-04): 「Fixed `/code-review` skipping some REVIEW.md rules: past 150,000 bytes, in folders with brackets or parentheses in their name, and sometimes in every folder of a large repository」. 위 페이지의 「It doesn't read REVIEW.md」 와 어긋난다. 2.1.333 · 2.1.334 항목의 글자는 확인 못 함 — https://code.claude.com/docs/en/changelog (1차 · 확인 2026-12-07) [→ OQ6]
- 웹 — openai/codex-plugin-cc: 소유 openai, Apache-2.0, 별 35.8k, 열린 이슈 299 · 열린 PR 252, 가장 새 커밋 2026-07-08. `/codex:review` 는 읽기 전용이고 「It is not steerable and does not take custom focus text」. 리뷰 게이트는 「may drain usage limits quickly」. README 에 텔레메트리 · 데이터 수집 언급 없음 — https://github.com/openai/codex-plugin-cc (1차 · 확인 2026-12-07) [→ OQ4]
- 로컬 — 이 기기에 받아 둔 공식 마켓플레이스 목록(316 항목, 파일 날짜 2026-12-06)에 codex · OpenAI 연동 플러그인은 없다(낱말이 걸린 셋은 설명에 OpenAI 를 언급할 뿐이다). code-review · pr-review-toolkit · feature-dev · claude-security · security-guidance 의 author 는 Anthropic 이고, superpowers · mattpocock-skills 는 바깥 저장소를 커밋 해시로 고정해 싣는다 — ~/.claude/plugins/marketplaces/claude-plugins-official/.claude-plugin/marketplace.json [→ OQ3 · OQ4]
- 로컬 — 이 기기의 Claude Code 판은 2.1.337 이다(`claude --version`). 레포의 의존 표가 적은 판은 2.1.332 다 [→ 없음]
- 하니스 — 이 세션의 skill 목록과 세션 지침은 기본 리뷰의 max · ultra 단계를 사용자가 명시로 청할 때만 쓰게 하고, ultra 는 사용자가 치는 줄로만 시작되며 과금된다고 적는다 [→ OQ2]

### 조사 7 — blind-spot-prober · R1 · 묶음 3

~~~~
```yaml
hidden_assumptions:
  - assumption: "생성 파일 경고는 qg 가 「네이티브가 아니어서」 생긴 결함이고, 네이티브로 옮기면 사라진다"
    why_risky: "기본 /code-review 공식 문서에도 생성 파일 제외 · 크기 한도 언급이 없다. 원인이 '비네이티브'가 아니라 'diff 에 잡음이 섞이면 모든 LLM 리뷰가 나빠진다'는 보편 문제라면, 교체는 문제를 고치지 않고 qg 안에 있던 '조립 단계에서 거를 수 있는 손잡이'만 잃는다. 그러면 OQ6 이 교체 결정에 숨어서 답 없이 닫힌다. 게다가 경고 문구는 모델이 그 자리에서 쓴 것이고 레포 · 파일 이름도 없어서, 실제 피해가 재현된 적은 없다."
    evidence:
      - url: "https://code.claude.com/docs/en/code-review-local"
        supports: current
        claim: "기본 /code-review 문서가 다루는 것은 대상 · effort · --fix/--comment · --max-findings · ultra 이고, 생성 파일 제외나 diff 크기 처리는 적혀 있지 않다"
        touches: []
        decides: [OQ6, OQ4]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed
      - url: "https://trychroma.com/research/context-rot"
        supports: both
        claim: "18개 모델에서 입력이 길어질수록 성능이 불안정해진다. 이것은 리뷰 도구가 네이티브든 아니든 잡음 섞인 긴 diff 가 품질을 떨어뜨린다는 쪽을 뒷받침한다"
        touches: []
        decides: [OQ6]
        source_kind: primary
        checked_at: "2026-12-07"
      - url: "https://arxiv.org/html/2510.05381v1"
        supports: both
        claim: "관련 근거를 완벽히 찾은 상태에서도 입력 길이만으로 성능이 13.9–85% 떨어진다(코딩 과제 포함)"
        touches: []
        decides: [OQ6]
        source_kind: primary
        checked_at: "2026-12-07"

  - assumption: "기본 /code-review 는 고정된 기능이라 '탐지 리뷰 · PR 코멘트 자리'를 맡기면 유지 부담이 줄어든다"
    why_risky: "이 명령은 묶음 skill 이라 본문이 디스크에 없어 판을 고정하거나 테스트할 수 없다. 2026년 한 해에만 동작이 여러 번 바뀌었다: 이름 변경, 별칭 통합, 스스로 시작하는 기능 플래그, '버그와 CLAUDE.md 위반만'으로 좁힘. 동작이 모델과 effort 에 따라 달라진다고 문서 스스로 적는다. 유지 부담이 사라지는 게 아니라 '고정할 수 없는 상류를 따라가는 부담'으로 바뀌고, 상류가 바뀌어도 레포 락 테스트는 그것을 못 본다."
    evidence:
      - url: "https://code.claude.com/docs/en/code-review-local"
        supports: current
        claim: "'Depending on your model and effort level, the review also covers…' · 'there is no SKILL.md file on disk' · v2.1.147 전에는 /simplify 였고 v2.1.246 전에는 원격 feature flag 가 스스로 시작할지를 정했다"
        touches: []
        decides: [OQ4, OQ7]
        source_kind: primary
        checked_at: "2026-12-07"
        version: {used: "2.1.337", latest: "2.1.337"}
        certainty: confirmed
      - url: "https://www.memorylake.ai/en/blogs/claude-code-code-review-bugs-only"
        supports: current
        claim: "2.1.328 changelog 인용: 'Changed /code-review on most models to report only bugs and CLAUDE.md violations' — 범위가 조용히 좁혀졌고 로컬 문서는 그 뒤에도 옛 범위를 적고 있다고 한다"
        touches: []
        decides: [OQ4]
        source_kind: secondary
        checked_at: "2026-12-07"
        certainty: uncertain

  - assumption: "'남길 넷'(다른 모델 계열 · 차등 테스트 · 출처 가린 재비판 · 판정 줄)은 효과가 이미 증명된 기능이라 형태만 옮기면 된다"
    why_risky: "넷 모두 측정이 아니라 기능 체크리스트로 보존 대상이 됐다. 외부 연구는 엇갈린다. 다른 계열 모델이 코드에서는 같은 모델 재검토보다 못하거나 거짓 양성만 더한다는 결과가 있고, 출처 가리기는 어떤 영역에서는 자기 선호 편향의 일부만 줄인다. 가치가 없는 기능을 보존 조건으로 박으면 사용자 1순위인 유지 부담이 그대로 남는다. 반대로 가치가 큰 기능은 바깥 대응물이 없다는 이유로 '집에 남는 덩어리'가 된다."
    evidence:
      - url: "https://arxiv.org/pdf/2610.01471"
        supports: current
        claim: "교차 모델 검토의 이득은 과제에 따라 다르다. 코드 중심에서는 같은 모델 검토(F1 40.7%)가 교차 모델(37.2%)보다 나았다"
        touches: []
        decides: [OQ4, OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: uncertain
      - url: "https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/"
        supports: alternative
        claim: "공급자를 섞은 여러 리뷰어가 단일 모델보다 recall 이 높았다(약 61% → 66%, 벤더 자료)"
        touches: []
        decides: [OQ4]
        source_kind: secondary
        checked_at: "2026-12-07"
      - url: "https://arxiv.org/pdf/2611.18616"
        supports: current
        claim: "의료 평가에서 모델 정체를 가려도 자기 선호 편향이 약 8%만 줄었다. 편향은 '자기 모델 알아보기'보다 '자기 출력과 닮은 것을 선호'에 가깝다"
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: uncertain
      - url: "https://arxiv.org/html/2512.05379v1"
        supports: both
        claim: "표면 단서를 흔들면 자기 선호가 줄지만, 의역으로 정체 단서를 다 없애면 효과가 뒤집힌다. 출처 가리기의 효과는 구현 방식에 크게 달려 있다"
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"

  - assumption: "'리뷰 품질'은 qg 와 바깥 후보를 나란히 놓고 읽으면 비교할 수 있다"
    why_risky: "실제 PR 에서 최고 모델의 F1 이 0.066 이었다는 측정이 있다. 리뷰 품질은 기본값이 매우 낮고 설정에 따라 크게 흔들리는 양이다. 같은 데이터로 재지 않으면 '어느 쪽이 완성도가 높은가'는 문서와 별 개수의 인상 비교가 되고, 사용자가 물은 '완성도 더 높은 것'에 답할 수 없다. 공개 벤치마크는 GitHub 에 설치되는 도구를 전제해서 로컬 skill 비교에 바로 쓰기도 어렵다."
    evidence:
      - url: "https://arxiv.org/abs/2606.15689"
        supports: both
        claim: "실제 PR 만으로 최고 모델 F1 = 0.066. 작은 모델(Haiku 4.5)이 큰 모델(Sonnet 4.6)보다 꾸준히 나았다"
        touches: []
        decides: [OQ4, OQ7]
        source_kind: primary
        checked_at: "2026-12-07"
      - url: "https://github.com/withmartian/code-review-benchmark"
        supports: both
        claim: "공개(MIT) 코드 리뷰 벤치마크가 precision · recall 을 잰다. 다만 PR 50개를 GitHub 조직에 fork 해 도구를 설치하는 방식이라 로컬 skill 에는 그대로 맞지 않는다"
        touches: []
        decides: [OQ7]
        source_kind: primary
        checked_at: "2026-12-07"

  - assumption: "회사 소유면 관리되고 있고, 개인 소유면 위험하다(소유 주체를 유지의 대리 지표로 쓴다)"
    why_risky: "framing 이 확인한 사실부터 이 대리 지표와 어긋난다. OpenAI 조직의 codex 플러그인은 최근 석 달 커밋이 0이고 열린 이슈 299 · PR 252 이다. Anthropic 의 pr-review-toolkit 은 6개월에 커밋 1건이다. 반대로 개인 소유인 superpowers 는 활발하다. 소유 기준으로 거르면 OQ3 이 '이름표' 문제로 닫히고, 실제 위험(멈춘 상류)은 회사 이름 뒤로 통과한다."
    evidence:
      - url: "https://github.com/openai/codex-plugin-cc"
        supports: current
        claim: "OpenAI 조직, Apache-2.0, 별 35.8k 인데 열린 이슈 299 · 열린 PR 252, 커밋 29개 — 회사 소유라도 받아 주는 흐름이 막혀 있을 수 있다"
        touches: []
        decides: [OQ3, OQ4]
        source_kind: primary
        checked_at: "2026-12-07"

  - assumption: "사용 기록 전송은 변수나 설정 하나로 끌 수 있고, 한 번 꺼 두면 꺼진 채로 남는다"
    why_risky: "gh 는 2.91.0 에서 기본값이 '켜짐'으로 바뀌었고 확장 기능은 끄는 변수의 범위 밖이다. codex 의 analytics 기본값은 문서로 확정되지 않았다. 플러그인이 자기 하위 프로세스에 변수를 넣어도 사용자가 직접 쓰는 gh · codex 는 그대로 보낸다. 판이 오를 때 새 전송 경로가 생기면 '끔' 확인이 썩는다. OQ8 을 '플러그인이 대신 끈다'로 고르면 다 꺼졌다는 거짓 안도를 준다."
    evidence:
      - url: "https://github.blog/changelog/2026-04-22-github-cli-opt-out-usage-telemetry"
        supports: current
        claim: "gh v2.91.0 부터 사용 기록이 기본으로 켜져 있고 GH_TELEMETRY=false · DO_NOT_TRACK 으로 끈다"
        touches: []
        decides: [OQ8]
        source_kind: primary
        checked_at: "2026-12-07"
      - url: "https://docs.github.com/en/github-cli/github-cli/github-cli-telemetry"
        supports: current
        claim: "확장 기능은 자체 수집을 할 수 있고 gh 의 끄기가 그것을 막지 않는다. 환경 변수가 설정값보다 우선한다"
        touches: []
        decides: [OQ8]
        source_kind: primary
        checked_at: "2026-12-07"
      - url: "https://developers.openai.com/codex/config-reference"
        supports: current
        claim: "codex config.toml 에 analytics.enabled 가 있고 설정하지 않으면 클라이언트 기본값을 따른다(이 조사에서 기본값 확인 못 함)"
        touches: []
        decides: [OQ8]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: uncertain

  - assumption: "'오늘 기준' 조사 한 번으로 내린 결론이 실행 기간 동안 유효하다"
    why_risky: "기본 리뷰 명령만 봐도 몇 주 단위로 범위와 이름이 바뀐다. 오늘 '대응물 없음'이던 자리가 다음 달에 생길 수 있고, 오늘 후보였던 동작이 좁혀질 수도 있다. 다시 볼 때를 정하지 않은 교체 표는 OQ7 의 산출물을 금방 낡게 만든다."
    evidence:
      - url: "https://code.claude.com/docs/en/code-review-local"
        supports: both
        claim: "문서 안의 판 표시만 해도 v2.1.147 · v2.1.223 · v2.1.227 · v2.1.246 · v2.1.257 · v2.1.288 로 기능 변화가 이어진다"
        touches: []
        decides: [OQ7, OQ4]
        source_kind: primary
        checked_at: "2026-12-07"

failure_modes:
  - mode: "잡종 파이프라인 — 탐지는 기본 /code-review, 차등 테스트 · 재비판 · 판정 줄은 qg 에 남아 둘을 잇는 접착 코드가 새로 생기고, 유지 부담이 오히려 늘어난다"
    trigger: "OQ4 를 '탐지 · PR 코멘트 자리만 교체'로 받으면서 남길 넷을 집에 두기로 할 때. 기본 리뷰는 -p 실행에서 결과를 '응답 속 글'로 낸다(구조화 목록은 그것을 요청하는 호스트에서만). 그래서 qg 의 재비판 · 판정이 먹을 구조로 바꾸는 파서를 새로 짓고 지켜야 한다. 사용자 메모리에 '흉내 파서 · 본문 추출기가 조용히 깨진다'는 기록이 여럿 있다."
    evidence:
      - url: "https://code.claude.com/docs/en/code-review-local"
        supports: current
        claim: "'Claude reports the findings as text in the reply … In a -p run with text or JSON output' · ReportFindings 도구는 호스트가 요청할 때만, 기본 상한은 32개(--max-findings)"
        touches: []
        decides: [OQ4, OQ9]
        source_kind: primary
        checked_at: "2026-12-07"
        certainty: confirmed

  - mode: "상류의 조용한 범위 축소 — Claude Code 자동 업데이트 하나로 탐지 범주가 빠져도 레포 테스트는 계속 GREEN"
    trigger: "탐지를 묶음 skill 에 맡겼는데 2.1.328 같은 범위 변경이 들어올 때. 본문이 디스크에 없어서 락이나 변이로 잡을 대상이 없다"
    evidence:
      - url: "https://www.memorylake.ai/en/blogs/claude-code-code-review-bugs-only"
        supports: current
        claim: "2.1.328 에서 대부분의 모델에서 버그와 CLAUDE.md 위반만 보고하도록 좁혔다는 changelog 인용"
        touches: []
        decides: [OQ4]
        source_kind: secondary
        checked_at: "2026-12-07"
        certainty: uncertain

  - mode: "차등 테스트를 'CI 나 기준선 실패 무시'로 대체해 진짜 회귀를 놓친다"
    trigger: "바깥에 대응물이 없다는 이유로 차등 테스트를 단순 재실행이나 '기준에서도 깨지면 무시'로 줄일 때. 불안정한 테스트를 통째로 무시하면 진짜 회귀를 크게 놓친다는 실측이 있다. 반대로 지키려면 가장 손이 많이 가는 부분(1,290줄 · 공유 코드)이 집에 남는다"
    evidence:
      - url: "https://arxiv.org/pdf/2401.15788"
        supports: current
        claim: "Chromium CI 9개월 분석: 불안정한 테스트의 실패를 모두 무시했다면 진짜 회귀의 76% 를 놓쳤을 것이다"
        touches: []
        decides: [OQ4, OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
      - url: "https://cs.cornell.edu/~legunsen/pubs/BellETAL18DeFlaker.pdf"
        supports: both
        claim: "기본 재실행 방식은 불안정한 실패의 23% 만 확인했다. 변경 커버리지를 쓴 차등 방식은 95.5% 를 확인했다 — 차등 판별의 질은 구현에 달렸다"
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"

  - mode: "다른 계열 리뷰어는 남기고 출처 가린 재비판을 빼서 거짓 양성이 늘어난다"
    trigger: "교체 과정에서 재비판 단계(바깥 대응물 없음)가 떨어져 나가고 탐지 결과의 합집합만 남을 때. 여러 LLM 을 섞으면 recall 은 조금 오르고 잡음은 같이 오른다는 측정이 있다"
    evidence:
      - url: "https://arxiv.org/pdf/2509.01494"
        supports: both
        claim: "서로 다른 LLM 리뷰를 모으면 recall 이 오르지만, 가장 큰 recall 이득은 같은 모델 여러 번 모으기에서 나왔다"
        touches: []
        decides: [OQ4, OQ5]
        source_kind: primary
        checked_at: "2026-12-07"
      - url: "https://arxiv.org/html/2601.19072"
        supports: current
        claim: "환각된 리뷰 코멘트가 개발자 신뢰를 깎는다. 이것을 거르는 판정기가 따로 필요하다"
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: "2026-12-07"

  - mode: "qg 를 없애거나 결과 글자를 바꿨더니 에픽 지휘자의 머지 관문이 전부 닫힌다(fail-closed 연쇄)"
    trigger: "OQ9 를 정하지 않고 qg 제거나 결과 형식 변경을 진행할 때. 지휘자는 result.md 의 '## 판정' 절과 범위 · 고칠 목록 글자로 '얻음/얻지 못함'을 가린다. 판정 절이 없으면 '셀 수 없음'이 되고 머지 앞 관문이 닫힌다"
    evidence:
      - url: "https://www.hyrumslaw.com/"
        supports: current
        claim: "사용자가 충분히 많으면 계약에 적힌 것과 상관없이 관찰 가능한 모든 동작에 누군가가 기댄다 — 결과 파일의 글자가 사실상 API 다"
        touches: []
        decides: [OQ9, OQ7]
        source_kind: secondary
        checked_at: "2026-12-07"
        certainty: uncertain

  - mode: "'다른 모델 계열의 눈'이 구독 한도로 자주 꺼지는데, 그것이 평소 상태라는 사실이 보존 결정에 반영되지 않는다"
    trigger: "codex 쪽 한도가 소진된 채 리뷰가 돌 때. 이번 의도 싱크 자체가 codex 3회 호출 전부 quota 로 실패했다. 기능은 '남긴다'고 정했지만 실제 가동률은 아무도 재지 않았다"
    evidence: []

confidence: 0.7

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/qg_review_archive.py"
    anchor: "읽는 파일은 보관 폴더의 둘뿐이다 — `result.md`(판정 · 범위 · 고칠 목록)"
    line: 5
    claim: "에픽 지휘자가 qg 결과를 파일 글자로 읽는다. 판정이 없으면 NO_VERDICT('qg 가 끝까지 돌지 못했다'), 범위가 어긋나면 OTHER_RANGE 로 '얻지 못함'이 된다. qg 를 없애거나 결과 꼴을 바꾸면 이 파서와 관문이 같이 바뀌어야 한다"
    touches: []
    decides: [OQ9, OQ7]
  - id: RC2
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "codex exec - \\ … -c 'web_search=\"disabled\"'"
    line: 249
    claim: "qg 의 codex 호출은 -c 로 웹 검색을 명시적으로 끄지만 analytics 는 끄지 않는다. quality-gates 안에 analytics · telemetry · DO_NOT_TRACK · GH_TELEMETRY 를 설정하는 자리가 없다(grep 결과는 테스트 문서 한 줄뿐). 같은 -c 방식으로 끌 수는 있지만, 그러면 '플러그인이 대신 끈다'는 선택(OQ8)이 이 호출에만 닿고 사용자의 다른 codex · gh 사용에는 닿지 않는다"
    touches: []
    decides: [OQ8]
  - id: RC3
    path: "docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md"
    anchor: "## 5. degrade — 「codex 리뷰어가 세 라운드 모두 돌지 못했다 — 사용 한도 초과」"
    line: 352
    claim: "이번 재검토의 의도 싱크에서 다른 계열 리뷰어가 3회 호출 모두 quota 로 실패했다. '다른 모델 계열의 눈'을 남길 기능으로 정할 때 가용성(한도에 따른 결손)이 비교 항목에 들어가야 한다는 레포 안 사례다. (이 호출은 qg 가 아니라 spec-distill docreview 의 codex 경로다)"
    touches: []
    decides: [OQ4, OQ5]
```

이 framing 에서 가장 무게 있는 위험 셋:
1. **잡종화.** 탐지만 기본 명령으로 바꾸고 남길 넷을 집에 두면, 결과가 글로만 나오는 명령과 구조가 필요한 판정을 잇는 접착 코드가 새로 생긴다. 사용자 1순위인 유지 부담을 거꾸로 키울 수 있다.
2. **고정할 수 없는 상류.** 기본 리뷰 명령은 본문이 디스크에 없고, 2026년 한 해에만 범위가 여러 번 바뀌었다. 판을 고정하거나 테스트할 수 없다.
3. **측정 없는 보존 목록.** 남길 넷 가운데 다른 계열 리뷰어와 출처 가리기는 외부 근거가 엇갈린다. 리뷰 품질 비교를 같은 데이터로 재는 길이 없으면 '완성도가 더 높은가'에 답할 수 없다.

OQ6(생성 파일)은 '비네이티브라서'가 원인이라는 전제가 틀리면 교체 결정 안에서 답 없이 닫힐 위험이 있다. 그래서 교체 여부와 따로 다루는 편이 안전하다. 방향은 사용자가 정한다.

확인하지 못한 것:
- codex analytics 의 기본값(문서에서 확정 못 함).
- 2.1.328 범위 축소는 2차 자료의 changelog 인용이다(공식 changelog 원문은 직접 확인 못 함).
- 교차 모델 F1 수치는 프리프린트다.
- Hyrum's law 출처는 개념 인용이다.
- 마지막 failure mode(codex 가동률)는 웹 근거 없이 RC3 에만 기댄다.

관련 파일(절대 경로):
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/spec-distill/scripts/qg_review_archive.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/run_codex_reviewer.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md

Sources:
- [Claude Code — Review locally with /code-review](https://code.claude.com/docs/en/code-review-local)
- [MemoryLake — code-review bugs only (2.1.328)](https://www.memorylake.ai/en/blogs/claude-code-code-review-bugs-only)
- [Chroma — Context Rot](https://trychroma.com/research/context-rot)
- [Context Length Alone Hurts LLM Performance](https://arxiv.org/html/2510.05381v1)
- [When Does a Second Model Help? Cross-Model Review](https://arxiv.org/pdf/2610.01471)
- [GitHub — More agents, fewer blind spots](https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/)
- [Self-Preference in Medical LLM Evaluation](https://arxiv.org/pdf/2611.18616)
- [Mitigating Self-Preference by Authorship Obfuscation](https://arxiv.org/html/2512.05379v1)
- [Bigger Isn't Always Better (arXiv 2606.15689)](https://arxiv.org/abs/2606.15689)
- [withmartian/code-review-benchmark](https://github.com/withmartian/code-review-benchmark)
- [openai/codex-plugin-cc](https://github.com/openai/codex-plugin-cc)
- [GitHub CLI opt-out usage telemetry](https://github.blog/changelog/2026-04-22-github-cli-opt-out-usage-telemetry)
- [GitHub CLI telemetry docs](https://docs.github.com/en/github-cli/github-cli/github-cli-telemetry)
- [Codex Configuration Reference](https://developers.openai.com/codex/config-reference)
- [230,439 Test Failures Later (flaky classifiers)](https://arxiv.org/pdf/2401.15788)
- [DeFlaker](https://cs.cornell.edu/~legunsen/pubs/BellETAL18DeFlaker.pdf)
- [SWR-Bench](https://arxiv.org/pdf/2509.01494)
- [HalluJudge](https://arxiv.org/html/2601.19072)
- [Hyrum's Law](https://www.hyrumslaw.com/)
~~~~

### 조사 8 — orchestrator · R2 · 묶음 4

- 웹 — 기본 `/code-review` 는 터미널 세션과 `-p` 실행 모두에서 「Claude reports the findings as text in the reply」. 「In a host application that requests the findings list, such as the desktop app, Claude reports the review's findings through the `ReportFindings` tool instead.」 「Where the review reports through the findings tool, the limit is 32.」 — https://code.claude.com/docs/en/code-review-local (1차 · 확인 2026-12-07) [→ OQ9]
- 웹 — 「Claude can start `/code-review` on its own, without you typing the command」(말로 청할 때 · 예약 작업). 예약 작업은 클라우드 단계를 시작하지 못한다. `skillOverrides` 의 `"code-review": "user-invocable-only"` 로 막을 수 있다 — https://code.claude.com/docs/en/code-review-local (1차 · 확인 2026-12-07) [→ OQ7]
- 웹 — 「Depending on your model and effort level, the review also covers reuse, simplification, and efficiency cleanups.」 「The command was named `/simplify` before v2.1.147, when it applied fixes by default.」 「Before v2.1.246, Claude started `/code-review` on its own only where a feature flag fetched from Anthropic turned it on.」 그 밖의 판 표시: v2.1.227(`--post`) · v2.1.257(GitLab `--comment`) · v2.1.288(`--max-findings`) — https://code.claude.com/docs/en/code-review-local (1차 · 확인 2026-12-07) [→ OQ7]
- 웹 — changelog 2.1.334(2026-12-01) 원문: 「Added folder-level REVIEW.md support to `/code-review`: local reviews also follow REVIEW.md files in folders above a committed change」. 2.1.333 항목(「local reviews now follow the root REVIEW.md on your repository's default branch」)은 요약으로만 봤다 — 원문 확인 못 함 — https://code.claude.com/docs/en/changelog (1차 · 확인 2026-12-07) [→ OQ6]
- 웹 — changelog 2.1.328 의 「Changed `/code-review` on most models to report only bugs and CLAUDE.md violations」 는 요약으로만 봤다 — 원문 확인 못 함. 이 세션의 skill 목록이 `/code-review` 를 「correctness bugs (plus broken CLAUDE.md rules and cleanups where the model's recipe covers them; see /simplify)」 로 적어 같은 쪽을 가리킨다 — https://code.claude.com/docs/en/changelog (1차 · 확인 2026-12-07) [→ OQ7]

### 조사 9 — steelman-builder · R2 · 묶음 5

~~~~
```yaml
case_for_alternative:
  statement: "탐지 리뷰 자리(지금은 pr-review-toolkit agent 다섯)를 기본 /code-review 로 바꾸고, 차등 테스트 · 출처 가린 재비판 · 판정 한 줄 · codex 러너는 qg 에 남긴다."
  strongest: "goal 은 「완성도 높고 관리되고 있는 것을 오늘 기준으로」 찾는 것이다. 지금 탐지 리뷰를 맡은 pr-review-toolkit 은 내용이 2026-04-28 이후 바뀌지 않았다(10월 커밋은 판 번호만 달았다). 기본 /code-review 는 Anthropic 이 판마다 손보고, 범위 모드에 필요한 리비전 범위(`HEAD~15..HEAD` · `main...feature`)를 대상으로 받는다. 자기 문맥을 따로 가진 subagent 로 돌고, 2.1.328 부터는 지적마다 Important · Pre-existing · Nit 을 달고 고칠 방법을 붙인다. 걱정한 「새 파서」는 필요 없다. qg 는 지금도 외부 리뷰어가 낸 글을 모델이 YAML 로 옮긴다(SKILL.md 「Their output is prose; you convert each finding to a YAML item.」). 그래서 출처만 바뀌고 접착 코드는 늘지 않는다. 에픽 지휘자와 맺은 계약(result.md · 합치기 전 YAML)도 qg 가 계속 쓰므로 바뀌지 않는다. 생성 파일 문제에는 REVIEW.md 라는 본래 기능의 길이 생겼다(2.1.333 · 2.1.334)."
case_for_current:
  strongest: "P1(유지 부담이 먼저)으로 재면 이 교체가 줄이는 「직접 만든 양」은 거의 없다. 바뀌는 탐지 리뷰어는 원래 바깥 것(pr-review-toolkit)이었다. qg 가 직접 만든 부분은 그대로 남는다. 보안 리뷰어, codex 러너, 리뷰어마다 같은 diff 를 끝까지 읽었는지 확인하는 칸 사본과 끝 값 대조, 판정 엔진이 그렇다. 대신 판을 고정할 수 없고 본문도 볼 수 없는 상류를 따라가야 한다. 이 상류는 2.1.328 에서 2.1.336 사이(몇 주)에만 리뷰 범위를 「버그 · CLAUDE.md 위반만」으로 좁혔다. 대상 없는 기본 범위를 바꿨다. 「여러 커밋 브랜치에서 diff 를 잃는」 결함과 「PR 대신 체크아웃된 브랜치를 말없이 리뷰한」 결함을 고쳤다. REVIEW.md 를 넣고 바로 두 번 고쳤다. 공식 문서는 아직 「It doesn't read REVIEW.md」라고 적어 changelog 와 어긋난다. /code-review 는 대상 글만 받고 자기 diff 를 스스로 만든다. 그래서 qg 는 리뷰어가 무엇을 읽었는지 확인하지도 막지도 못한다. 생성 파일 거르기, 의도 싣기, 끝 값 대조가 모두 닿지 않는다. 상류가 조용히 엉뚱한 입력을 읽어도 qg 의 판정 한 줄은 그것을 모른 채 clean 으로 남을 수 있다. 이런 어긋남은 코드 줄 수로 잡히지 않는 유지 부담이다."
premise_refutation:
  hits: [P5, P6, P7]
  why: |
    P5 (「PR 코멘트 자리는 기본 /code-review 가 후보」):
      - 공식 문서(code-review-local)를 보면 `--comment` 는 리뷰가 낸 지적을 리뷰 단계 안에서 PR 인라인 코멘트로 바로 올린다.
      - qg 의 PR 코멘트는 재비판 · 차등 테스트 · 판정을 거친 뒤 쓰는 판정 글이다(SKILL.md `## Publish` 「판정이 무엇이든 … 그 판정을 그대로 게시한다」). 게시 통로는 secret-scan · kill switch · 중복 확인을 거치는 유일한 통로 publish-comment.sh 하나다(머리 주석 「qg 게시의 유일한 sink」).
      - 따라서 `--comment` 를 쓰면 재비판 전의 걸러지지 않은 지적이 secret-scan 을 거치지 않고 PR 에 붙는다. PR 코멘트 자리는 탐지 자리와 묶일 수 없고 판정 뒤에 와야 한다.
      - 탐지 절반은 이 충돌에 걸리지 않는다.
    P6 (「구현을 바깥 것으로 바꾸면 직접 만든 양이 줄어 유지 부담이 준다」):
      - 바뀌는 대상이 직접 만든 것이 아니다. SKILL.md Step 3 구성표의 탐지 자리 다섯은 `pr-review-toolkit:*` 다.
      - 직접 만든 탐지 자리(보안 · codex · 칸 사본 대조)는 남는다.
      - 상류 changelog 2.1.328–2.1.336 은 범위 · 출력 꼴 · 대상 해석 · REVIEW.md 동작을 거듭 바꿨다. 판을 고정할 수 없는 의존이 따라가는 일을 새로 만든다.
      - 이 교체에서는 P6 의 「직접 만든 양이 준다」는 전건이 성립하지 않는다.
    P7 (「기본 /code-review 는 지금 탐지 리뷰보다 완성도가 높거나 같다」):
      - changelog 2.1.328 원문: 「Changed `/code-review` on most models to report only bugs and CLAUDE.md violations」. 지금 구성의 조용한 실패 · 테스트 품질 · 타입 설계 · 주석 자리가 맡는 범위가 빠진다.
      - 「여러 agent + 오탐 검증」은 Anthropic 블로그가 관리형 GitHub 서비스(이번 후보에서 뺀 클라우드 쪽)에 대해 쓴 말이다. 로컬 명령의 문서에는 재검증 언급이 없다.
      - 같은 PR 에서 견준 비교 근거는 찾지 못했다. 그래서 「같거나 높다」는 확인되지 않았고, 적어도 범위 쪽에서는 반대 근거가 있다.
premise_list_challenge: |
  전제 목록이 빠뜨린 것:
  - 입력 통제가 빠졌다. 판정 not-certified 는 「리뷰어가 무엇을 읽었는가」를 qg 가 안다는 것에 기댄다. 그 장치가 칸 사본 · 끝 값 대조 · 거른 diff 다. /code-review 는 대상 글만 받으므로 이 전제를 깬다. 지금 목록의 어느 전제도 이것을 묻지 않는다.
  - 전제 P6 은 「직접 만든 양」과 「유지 부담」을 같은 것으로 본다. 판을 고정할 수 없는 상류를 따라가는 부담을 재는 전제가 없다.
  - P5 는 의존 순서가 다른 두 자리를 한 묶음으로 둔다. 탐지는 재비판 앞이고, PR 코멘트는 판정 뒤다.
  trigger 의 두 근거:
  - (1) 「글로만 나오는 결과를 잇는 새 파서」는 사실과 다르다. qg 는 지금도 외부 리뷰어의 글을 모델이 YAML 로 옮긴다(SKILL.md 520행). 새 코드는 들지 않는다.
  - (2) 상류를 따라가는 부담은 changelog 원문으로 뒷받침된다.
  기타:
  - 생성 파일(OQ6): /code-review 를 쓰면 거르는 일을 qg 의 diff 조립에서 할 수 없다. 설치해 쓰는 각 레포의 REVIEW.md 로 넘어가는데, 그 기능은 생긴 지 몇 판 되지 않았고 문서와 changelog 가 어긋난다.
  - 반복 입력이라는 느낌은 없다.
recommendation: refined
refined_takes: "차등 테스트 · 출처 가린 재비판 · 판정 한 줄 · codex 러너를 qg 에 남긴다. 탐지 자리에서는 기본 /code-review 를 후보로 둔다. 지금처럼 모델이 글을 YAML 로 옮기고, 범위 모드는 리비전 범위를 대상으로 넘긴다. 쓸지 말지는 같은 과거 PR 몇 건에 지금 구성과 /code-review 를 함께 돌려 견준 뒤 정한다. 쓴다면 result.md 에 그 실행의 Claude Code 판을 남겨 상류가 바뀐 것을 판정과 맞춰 볼 수 있게 한다."
refined_drops: "PR 코멘트 자리를 /code-review --comment 로 바꾸는 것은 뺀다. 게시는 판정 뒤에 publish-comment.sh 로 하는 길 하나로 둔다. P7 을 전제로 두는 것과, 부분 대체가 유지 부담을 줄인다는 기대(P6)를 이 방향의 근거로 쓰는 것도 뺀다. 생성 파일 거르기를 /code-review 의 REVIEW.md 에 맡기는 것도 뺀다. qg 의 diff 조립에서 거르는 길(예: linguist-generated 표지)은 OQ6 에서 따로 정한다."
evidence:
  - url: "https://code.claude.com/docs/en/code-review-local.md"
    supports: alternative
    claim: "/code-review 는 PR 번호 · 브랜치 · 경로 · 리비전 범위를 대상으로 받는다. 터미널에서는 자기 문맥을 가진 forked subagent 로 돌고, 지적을 답글의 글로 낸다."
    touches: [P5]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/code-review-local.md"
    supports: current
    claim: "`--comment` 는 리뷰의 지적을 PR 인라인 코멘트로 올리고, 이 일은 리뷰 단계 안에서 일어난다(「With `--fix` or `--comment`, Claude applies or posts the findings as part of the review」). 판정 뒤 게시와 순서가 맞지 않는다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/code-review-local.md"
    supports: current
    claim: "공식 문서는 「It doesn't read `REVIEW.md`」라고 적어 changelog 2.1.333 · 2.1.334 와 어긋난다. 대상 뒤 글은 모두 대상으로 읽히므로 의도나 거른 diff 를 넘길 칸이 없다. 추론 강도를 적지 않으면 지난 세션에 쓴 값을 다시 쓴다."
    touches: [P6, P7]
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: both
    claim: "2.1.328: 「Changed `/code-review` on most models to report only bugs and CLAUDE.md violations; run `/simplify` for reuse, simplification and efficiency cleanups」(범위가 좁아짐). 같은 판에서 지적마다 Important · Pre-existing · Nit 을 다는 꼴로 바뀌었다(YAML 로 옮기기는 쉬워짐)."
    touches: [P7]
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: current
    claim: "2.1.329 는 대상 없는 /code-review 의 기본 범위를 바꾸고 「losing the diff on multi-commit branches」를 고쳤다. 2.1.328 바로 위 판은 「sometimes reviewing the checked-out branch instead of the pull request without saying so」를 고쳤다. 상류가 말없이 엉뚱한 입력을 리뷰한 일이 있었다."
    touches: [P6, P7]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: both
    claim: "REVIEW.md 지원이 2.1.333(루트)에 들어왔고 2.1.334(폴더 단위)에서 넓어졌다. 이어 2.1.335 · 2.1.336 에서 두 번 고쳐졌다(「skipping some REVIEW.md rules: past 150,000 bytes …」). 생성 파일을 빼는 본래 기능의 길은 생겼지만 아직 자리잡지 않았다."
    touches: [P6]
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://github.com/anthropics/claude-plugins-official/commits/main/plugins/pr-review-toolkit"
    supports: alternative
    claim: "pr-review-toolkit 의 마지막 내용 변경은 2026-04-28(agent 예시 문구)이다. 2026-10-26 커밋은 판 번호를 다는 일이었다. 지금 탐지 리뷰어는 사실상 멈춰 있다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://github.com/anthropics/claude-code/commits/main/plugins/pr-review-toolkit"
    supports: alternative
    claim: "옛 자리(claude-code 레포)의 pr-review-toolkit 폴더에는 커밋이 둘뿐이다(2025-10 묶음 · 2026-10 마켓플레이스 이전)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://claude.com/blog/code-review"
    supports: current
    claim: "「dispatches a team of agents … verify bugs to filter out false positives」는 GitHub App 으로 켜는 관리형 Code Review 서비스에 대한 설명이다(2026-03-09). 로컬 /code-review 에 그런 재검증이 있다는 근거는 아니다."
    touches: [P7]
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github"
    supports: current
    claim: ".gitattributes 의 linguist-generated 는 생성 파일을 표시하는 널리 쓰이는 관례다. diff 를 스스로 조립하는 쪽이라면 이 표지를 읽어 생성 파일을 뺄 수 있다. git CLI 자체는 이 표지를 무시한다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-07"
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "Their output is prose; you convert each finding to a YAML item."
    line: 520
    claim: "지금도 외부 탐지 리뷰어의 출력은 글이고, 모델이 YAML 지적으로 옮긴다. /code-review 의 글 출력도 같은 길로 받을 수 있어 새 파서가 들지 않는다."
    touches: [P6]
    decides: [OQ7]
  - id: RC2
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "### Step 3 — reviewers · 시작 구성 표(정확성 · 보안 · 다른 모델 계열 · 테스트 품질 · 조용한 실패 · 타입 설계 · 주석 · 재비판)"
    line: 380
    claim: "탐지 자리 다섯은 이미 바깥 것(`pr-review-toolkit:*`)이다. 직접 만든 탐지 자리는 보안 리뷰어와 codex 러너다. 부분 대체로 줄어드는 직접 만든 양은 리뷰어를 부르는 펜스 정도다."
    touches: [P6]
    decides: [OQ5]
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "`FILTERED_DIFF` = the content of `${TOP}/.claude/quality-gates/<session-id>/review-i1.diff` … 보안 · 외부 리뷰어에게는 위 두 칸의 글 대신 이 경로가 간다"
    line: 356
    claim: "qg 는 리뷰어에게 자기가 조립한 diff 와 의도를 칸 사본으로 주고, qg_nonce.py check 로 끝까지 읽었는지 확인한다. /code-review 는 대상만 받고 diff 를 스스로 만들므로 이 통제와 diff 단계의 생성 파일 거르기가 닿지 않는다."
    touches: []
    decides: [OQ6]
  - id: RC4
    path: "plugins/quality-gates/scripts/publish-comment.sh"
    anchor: "publish-comment.sh — qg 게시의 유일한 sink. gh 쓰기는 이 파일에만 있다(AC15)."
    line: 2
    claim: "PR 게시는 kill switch · 인증 · 열린 PR 확인 · secret-scan · 길이 · 중복 확인을 거치는 통로 하나다. `/code-review --comment` 는 이 통로를 거치지 않는 두 번째 게시 길이 된다."
    touches: [P5]
    decides: []
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "## Publish — 「판정이 무엇이든(막는 지적이나 차등 결함으로 끝난 `defect` 도) 그 판정을 그대로 게시한다.」"
    line: 1431
    claim: "qg 의 PR 코멘트는 이 실행의 결과(지적 · 차등 테스트 · 고칠 목록)에서 판정 뒤에 쓴다. 탐지 단계의 지적을 그대로 올리는 것과는 쓰는 자리와 내용이 다르다."
    touches: [P2, P5]
    decides: []
  - id: RC6
    path: "plugins/spec-distill/scripts/qg_review_archive.py"
    anchor: "읽는 파일은 보관 폴더의 둘뿐이다 — `result.md`(판정 · 범위 · 고칠 목록)"
    line: 5
    claim: "에픽 지휘자는 qg 가 쓰는 result.md 와 합치기 전 지적 YAML(severity)만 읽는다. 탐지 출처를 바꿔도 qg 가 이 두 파일을 계속 쓰면 계약은 그대로다."
    touches: []
    decides: [OQ9]
  - id: RC7
    path: "plugins/quality-gates/scripts/synthesize_findings.py"
    anchor: "def anonymize(findings) — `agent`·`sources`·`confidence` 는 싣지 않는다"
    line: 384
    claim: "재비판자는 file · line · severity · summary 를 가진 익명 목록을 받는다. /code-review 의 Important · Pre-existing · Nit 을 이 severity 로 옮기는 대응표는 설계에서 정해야 한다(특히 Pre-existing 의 자리)."
    touches: []
    decides: [OQ7]
  - id: RC8
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**범위 모드면**(세션 폴더에 `range-scope.txt` 가 있으면) … 게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다"
    line: 1433
    claim: "지휘자가 부르는 범위 모드에는 PR 코멘트가 없다. /code-review 가 리비전 범위를 대상으로 받으므로 탐지 자리는 범위 모드에도 맞출 수 있다. 다만 PR 코멘트를 바꾸는 이득은 범위 모드에서 0 이다."
    touches: [P5]
    decides: [OQ9]
```

## 정리
- 방향 안의 두 절반은 결과가 다르다.
  - **PR 코멘트 절반**은 전제 P5 와 부딪친다. `--comment` 는 재비판 전의 지적을 올리고, 게시 통로 publish-comment.sh 의 secret-scan 도 거치지 않는다.
  - **탐지 절반**은 유지 부담으로는 거의 득실이 없다. 걱정한 접착 코드는 이미 있어서 새로 들지 않는다. 남는 이유는 리뷰 품질과 상류가 관리된다는 점뿐이다.
  - 그 품질(P7)은 확인되지 않았다. 2.1.328 에서 범위가 좁아진 것은 오히려 반대 근거다.
- 그래서 추천은 refined 다.
  - 탐지 자리는 과거 PR 에 두 구성을 함께 돌려 견준 뒤 정한다.
  - PR 코멘트는 qg 에 남긴다.
- 확인하지 못한 것:
  - changelog 2.1.328 바로 위 판(결함을 고친 세 줄)의 판 번호. 본문 조각에 판 머리가 없었다.
  - 2.1.328 보다 앞선 판의 /code-review 관련 줄. 전문을 다 읽지 않았다.
  - 로컬 /code-review 의 실제 품질. 같은 PR 로 비교한 실측은 없다.
- 참조 파일 경로:
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/skills/quality-pipeline/SKILL.md
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/publish-comment.sh
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/synthesize_findings.py
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/spec-distill/scripts/qg_review_archive.py
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md

Sources:
- [Review locally with /code-review](https://code.claude.com/docs/en/code-review-local.md)
- [Claude Code changelog](https://code.claude.com/docs/en/changelog.md)
- [pr-review-toolkit commits (claude-plugins-official)](https://github.com/anthropics/claude-plugins-official/commits/main/plugins/pr-review-toolkit)
- [pr-review-toolkit commits (claude-code)](https://github.com/anthropics/claude-code/commits/main/plugins/pr-review-toolkit)
- [Bringing Code Review to Claude Code](https://claude.com/blog/code-review)
- [Customizing how changed files appear on GitHub](https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github)
- [Key Updates in Claude Code v2.1.333 (Classmethod)](https://dev.classmethod.jp/en/articles/20261201-cc-updates-v2-1-333/)
~~~~

### 조사 10 — orchestrator · R2 · 묶음 6

- 웹 — 「A target can be a pull request number, a branch name, a file path, or a Git revision range.」 예: `/code-review HEAD~15..HEAD` · `/code-review main...my-feature`. 「**Without `ultra`**: everything left is the review target, even when it starts with another command name.」 — https://code.claude.com/docs/en/code-review-local (1차 · 확인 2026-12-07) [→ OQ9]
- 웹 — 「With `--fix` or `--comment`, Claude applies or posts the findings as part of the review, and you may be asked to approve its edits.」 이 페이지에 지적 재검증 · 여러 리뷰어 · 테스트 실행 언급은 없다(「as a background subagent」 하나) — https://code.claude.com/docs/en/code-review-local (1차 · 확인 2026-12-07) [→ OQ7]
- 웹 — changelog 2.1.328 원문: 「Changed `/code-review` on most models to report only bugs and CLAUDE.md violations; run `/simplify` for reuse, simplification and efficiency cleanups」 · 「Changed `/code-review` to mark each finding Important, Pre-existing or Nit on most models, and to end each summary with a suggested fix」 — https://code.claude.com/docs/en/changelog (1차 · 확인 2026-12-07) [→ OQ5]
- 웹 — changelog 2.1.329 원문: 「Changed `/code-review` with no target on most models to review the whole branch against the default branch, and fixed it losing the diff on multi-commit branches」 · 「Fixed `/code-review <pr number>` sometimes reviewing the checked-out branch instead of the pull request without saying so: it now reads the pull request with `gh pr diff`, or says when it can't」 — https://code.claude.com/docs/en/changelog (1차 · 확인 2026-12-07) [→ OQ7]
- 웹 — changelog 원문: 2.1.333 「Added REVIEW.md support to `/code-review`: local reviews now follow the root REVIEW.md on your repository's default branch」 · 2.1.334 폴더 단위 지원 · 2.1.335 「Fixed `/code-review` with no target printing "REVIEW.md wasn't followed" in repos where only folders untouched by the committed changes have a REVIEW.md」 · 2.1.337 규칙 건너뜀 수정. 2.1.336 에는 REVIEW.md 줄이 없다(조사 9 는 2.1.335 · 2.1.336 으로 적었다) — https://code.claude.com/docs/en/changelog (1차 · 확인 2026-12-07) [→ OQ6]
- 웹 — 「When a PR is opened, Code Review dispatches a team of agents. The agents look for bugs in parallel, verify bugs to filter out false positives, and rank bugs by severity.」 는 GitHub App 으로 켜는 관리형 서비스의 설명이다(2026-03-09) — https://claude.com/blog/code-review (1차 · 확인 2026-12-07) [→ 없음]
- 웹 — pr-review-toolkit 폴더 커밋 일곱: 가장 새 것은 2026-10-26 「Give ten plugins explicit versions」, 그 앞은 2026-04-28 「Replace transcript-style agent examples with prose trigger descriptions」 — https://github.com/anthropics/claude-plugins-official/commits/main/plugins/pr-review-toolkit (1차 · 확인 2026-12-07) [→ OQ5]
- 하니스 — 이 세션의 지적 보고 도구 정의가 지적 등급을 important · pre_existing · nit 셋으로 받는다. changelog 2.1.328 의 등급 줄과 같다 [→ OQ7]

### 조사 11 — orchestrator · R3 · 묶음 7

- 웹 — 「With the release of v2.91.0, GitHub CLI sends pseudonymous usage telemetry to help us improve the product.」 끄는 길 셋: `export GH_TELEMETRY=false` · `export DO_NOT_TRACK=true` · `gh config set telemetry disabled` — https://github.blog/changelog/2026-04-22-github-cli-opt-out-usage-telemetry (1차 · 확인 2026-12-07) [→ OQ8]
- 웹 — 「These extensions may collect their own usage data and are not controlled by opting out.」 「The environment variables take precedence over the configuration value.」 GitHub Enterprise Server 대상이면 수집하지 않는다 — https://docs.github.com/en/github-cli/github-cli/github-cli-telemetry (1차 · 확인 2026-12-07) [→ OQ8]
- 웹 — codex `analytics.enabled`: 「Enable or disable analytics for this machine or profile. Setting this to `false` disables the built-in Statsig metrics exporter. Explicit OTLP metrics exporters remain active. When unset, the client default applies.」 기본값은 적혀 있지 않다. `otel.metrics_exporter` 의 기본 `statsig` 는 이 값을 따른다. 프로젝트 안 `.codex/config.toml` 의 `otel` 은 무시된다 — https://learn.chatgpt.com/docs/config-file/config-reference (1차 · 확인 2026-12-07) [→ OQ8]
- 웹 — codex 설정은 한 번의 호출에 `-c`/`--config` 로 덮을 수 있고 우선순위가 가장 높다(「CLI flags and `--config` overrides」). 어떤 데이터를 누구에게 보내는지 적은 자리는 확인 못 함 — https://learn.chatgpt.com/docs/config-file/config-basic (1차 · 확인 2026-12-07) [→ OQ8]

### 조사 12 — open-researcher · R6 · 묶음 8

~~~~
## 조사 결과 — codex 의 사용 기록 전송과 호출 한 번에서 끄는 길 (2026-12-07)

### 요지
- **기본으로 보낸다.** 공식 문서 원문은 「By default, Codex periodically sends a small amount of anonymous usage and health data back to OpenAI.」 이다.
- **`codex exec` 의 기본값은 코드에서 확인했다.** `DEFAULT_ANALYTICS_ENABLED: bool = true` 이다. 0.118.0 과 0.174.0 두 판 모두 같다.
- **보내는 길은 두 갈래다.**
  - Statsig 지표: OTLP/HTTP JSON 으로 `https://ab.chatgpt.com/otlp/v1/metrics` 에 보낸다.
  - 분석 이벤트: `{base_url}/codex/analytics-events/events` 로 보낸다.
- **둘 다 `analytics.enabled=false` 로 꺼진다.**
- **`-c` 로 호출 한 번만 끌 수 있다.** 문서상 명령줄 덮어쓰기가 가장 높은 우선순위다.
- **지금 레포의 codex 호출 세 자리는 모두 이 설정을 넘기지 않는다.** 그래서 이미 정한 「플러그인이 부르는 codex 호출은 전송을 끈다」 는 지금 구현에 닿아 있지 않다.

### 판 정보
- **레포가 쓰는 판**: 고정하지 않는다. 바닥만 둔다(`shared/codex/detect_codex.sh` 의 `CODEX_VERSION_FLOOR='0.118.0'`, 0.120.0–0.120.2 는 막음). 설치된 판은 확인하지 못했다 — 이 조사에서는 명령을 실행할 수 없었다.
- **최신 upstream**: `rust-v0.174.0`. 2026-12-04 공개(GitHub releases/latest API).
- **공식 문서 주소**: `developers.openai.com/codex/config-*` 가 308 로 `learn.chatgpt.com/docs/config-file/*` 로 옮겨진다. 옮겨진 주소(같은 OpenAI 문서)를 직접 읽었다.
- **문서 판**: 문서 페이지에는 판 번호나 갱신 날짜가 없다.

```yaml
evidence:
  - url: "https://learn.chatgpt.com/docs/config-file/config-advanced"
    supports: current
    claim: "Metrics 절 원문: 「By default, Codex periodically sends a small amount of anonymous usage and health data back to OpenAI.」 「These metrics don't contain any personally identifiable information (PII).」 「Metrics collection is independent of OTel log/trace export.」 「To disable analytics and the built-in `statsig` metrics exporter, set the analytics flag in your config:」 뒤에 `[analytics]` / `enabled = false` 예시. 「To disable a custom OTLP metrics exporter as well, set `otel.metrics_exporter = \"none\"`.」 지표마다 기본 맥락 칸 `auth_mode` · `model` · `app.version` 이 붙는다(요약으로 읽음). 페이지에 판 번호나 갱신 날짜는 없다. 원래 주소 developers.openai.com/codex/config-advanced 는 308 로 이 주소로 옮겨진다."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "고정 안 함 · 바닥 0.118.0(설치 판 확인 못 함)", latest: "0.174.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-advanced"
    supports: current
    claim: "OTel 로그 내보내기: 「Disabled by default; opt in via `[otel]`:」 「If `exporter = \"none\"` Codex records events but sends nothing.」 예시 블록의 기본값은 exporter \"none\", log_user_prompt false, environment \"dev\"이고, 사용자 프롬프트는 명시적으로 켜지 않으면 가려진다(요약으로 읽음). 프로젝트 설정: 「Codex ignores the following keys in project-local `.codex/config.toml` and prints a startup warning when it sees them:」 목록에 `otel` 이 들어 있고, 「Set provider, notification, and telemetry keys in your user-level `~/.codex/config.toml`」. 관리 설정: 「Administrators can enforce the exporters and individual logging settings in `requirements.toml`」."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "고정 안 함 · 바닥 0.118.0", latest: "0.174.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-advanced"
    supports: current
    claim: "Feedback: 「By default, local clients let users send feedback from `/feedback`.」 「To disable feedback uploads across the ChatGPT desktop app, Codex CLI, and IDE extension on a machine, update your config:」 뒤에 `[feedback]` / `enabled = false` 예시. 한 번만 덮어쓰기: 「You can edit `~/.codex/config.toml` or override configuration for a single run from the CLI:」 「Use `-c` / `--config` when you need to override an arbitrary key.」 키는 점 표기를 받고 값은 TOML 로 읽는다(요약으로 읽음)."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-basic"
    supports: current
    claim: "설정 우선순위 원문: 「Codex resolves values in this order (highest precedence first):」 1 「CLI flags and `--config` overrides」 2 「Project config files: `.codex/config.toml`, ordered from the project root down to your current working directory」(closest wins; trusted projects only) 3 「Profile files selected with `--profile profile-name` (`~/.codex/profile-name.config.toml`)」 4 「User config: `~/.codex/config.toml`」 5 「Cloud-managed `config.toml` defaults, when delivered for the signed-in workspace」 6 「System config (if present): `/etc/codex/config.toml` on Unix」 7 「Built-in defaults」. 이 목록에 환경 변수 자리는 없다."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-reference"
    supports: current
    claim: "analytics.enabled: 「Enable or disable analytics for this machine or profile.」 「Setting this to `false` disables the built-in Statsig metrics exporter. Explicit OTLP metrics exporters remain active.」 「When unset, the client default applies.」(기본값 숫자는 문서에 없다). feedback.enabled: 「Enable feedback submission via `/feedback` across local clients (default: true).」 otel.metrics_exporter: 「The default, `statsig`, follows `analytics.enabled`.」 「Set to `none` to disable metrics export.」 check_for_update_on_startup: 「Check for Codex updates on startup (set to false only when updates are centrally managed).」 문서에 기본값은 적혀 있지 않다. features.remote_plugin: 「Enable the remote plugin catalog (stable; on by default).」 페이지는 매우 길고(약 16만 자), 앞 10만 자만 읽었다."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "고정 안 함 · 바닥 0.118.0", latest: "0.174.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/exec/src/lib.rs"
    supports: current
    claim: "codex exec 의 analytics 기본값은 코드에 있다. `const DEFAULT_ANALYTICS_ENABLED: bool = true;` 이고, 이 값을 `codex_core::otel_init::build_provider(&config, env!(\"CARGO_PKG_VERSION\"), None, DEFAULT_ANALYTICS_ENABLED)` 에 넘긴다. 시작 때 `record_process_start(otel.as_ref(), \"codex_exec\")` · `install_sqlite_telemetry(...)` 를 부른다. 같은 파일에 ChatGPT 인증으로 작업공간 관리 설정을 받는 `managed_config_bundle_loader_for_storage(...)` 호출이 있다. 주석은 「API keys cannot fetch workspace-managed configuration.」 이다."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "0.118.0 판에서도 같은 상수가 true(rust-v0.118.0/codex-rs/exec/src/lib.rs, 테스트 exec_defaults_analytics_to_enabled)", latest: "rust-v0.174.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/core/src/otel_init.rs"
    supports: current
    claim: "지표 내보내기는 이렇게 정해진다. 설정값이 Statsig 이고 `!config.analytics_enabled.unwrap_or(default_analytics_enabled)` 이면 `OtelExporter::None` 이 된다. 주석 원문은 「Analytics consent controls the built-in exporter, not explicit OTLP collectors.」 이다. 로그(`otel.exporter`)와 추적(`otel.trace_exporter`)은 analytics 와 무관하게 설정값을 그대로 따른다."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "확인 못 함", latest: "rust-v0.174.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/config/src/types.rs"
    supports: current
    claim: "OtelConfig 의 Default 구현: `exporter: OtelExporterKind::None`, `trace_exporter: OtelExporterKind::None`, `metrics_exporter: OtelExporterKind::Statsig`, `log_user_prompt: false`, environment \"dev\". 필드 주석: 「Metrics exporter. Defaults to `statsig`, which follows `analytics.enabled`.」"
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "확인 못 함", latest: "rust-v0.174.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/otel/src/config.rs"
    supports: current
    claim: "Statsig 지표가 가는 곳: `STATSIG_OTLP_HTTP_ENDPOINT = \"https://ab.chatgpt.com/otlp/v1/metrics\"`. `statsig-api-key` 헤더에 소스에 박힌 클라이언트 키를 싣고, 프로토콜은 OtlpHttp JSON 이다. `cfg!(debug_assertions)` 빌드(소스 디버그 빌드)에서만 None 으로 바뀌므로 배포된 릴리스 빌드는 보낸다."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "확인 못 함", latest: "rust-v0.174.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/analytics/src/client.rs"
    supports: current
    claim: "OTel 지표와 따로 분석 이벤트 클라이언트가 있다(AnalyticsEventsClient)."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "확인 못 함", latest: "rust-v0.174.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/analytics/src/client.rs"
    supports: current
    claim: "분석 이벤트 클라이언트의 세부. 보내는 곳: `format!(\"{base_url}/codex/analytics-events/events\")`. 켜짐 조건: `queue: (analytics_enabled != Some(false)).then(...)` — 설정하지 않으면(None) 켜지고 `Some(false)` 일 때만 꺼진다. 인증별 동작: API 키 인증이면 `events.retain(TrackEventRequest::can_send_with_api_key_auth)` 로 플러그인 id 가 있는 이벤트만 남기고, codex 백엔드를 쓰지 않는 인증이면 보내지 않는다. 기본 base_url(ChatgptBaseUrl::Default)이 실제로 어느 주소인지는 확인 못 함."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "확인 못 함", latest: "rust-v0.174.0"}
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/app-server/src/analytics_utils.rs"
    supports: current
    claim: "exec 가 쓰는 in-process app-server 는 `analytics_events_client_from_config` 로 `config.analytics_enabled` 를 그대로 `AnalyticsEventsClient::new_with_runtime(...)` 에 넘긴다. 따라서 `-c analytics.enabled=false` 가 config 에 들어가면 이벤트 큐도 꺼진다(코드 흐름에서 미룬 것)."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/app-server/src/in_process.rs"
    supports: current
    claim: "in-process 시작은 `start_statsig(..., StatsigSurface::Exec, HostIdentity::ServingAccount { default_analytics_enabled: true })` 를 부르고, 끝날 때 `analytics_events_flush_client.flush().await` 를 부른다. 원문 주석: 「Covers both bounded runtime drains plus the analytics client's 25-second best-effort flush.」(SHUTDOWN_ACK_TIMEOUT 35초)"
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/analytics/src/events.rs"
    supports: current
    claim: "보내는 이벤트 종류와 칸: TrackEventRequest 변형은 ThreadInitialized · TurnEvent · CommandExecution · McpToolCall · WebSearch · FileChange · AcceptedLineFingerprints · PluginUsed 등 35개다. TurnEvent 칸은 thread_id · session_id · turn_id · model · model_provider · sandbox_policy · reasoning_effort · approval_policy · 도구 호출 수 · 토큰 수(input/output/cached/reasoning) · 단계별 소요 ms · 오류 종류 · HTTP 상태 등이다. 프롬프트 글이나 명령 글 칸은 보이지 않는다. CommandExecution 에는 `script_path: Option<String>` 파일 경로 칸이 있다. CriticalPathEventParams 와 AcceptedLineFingerprints 의 내용은 확인 못 함."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/core/src/statsig.rs"
    supports: current
    claim: "start_statsig(Statsig 판정 받기)는 `Feature::StatsigGates` 가 켜져 있고 빌드에 클라이언트 키가 있을 때만 돈다. features/src/lib.rs 에서 StatsigGates 는 `stage: Stage::UnderDevelopment, default_enabled: false` 이므로 기본으로는 이 받아오기가 돌지 않는다. 켜지면 exposure logging 은 `analytics_enabled.unwrap_or(default)` 를 따른다."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/core/src/config/mod.rs"
    supports: current
    claim: "Config 필드 주석과 기본값. analytics_enabled: 「When `false`, disables OpenAI analytics across Codex product surfaces on this machine.」 「Voluntarily left as Optional because the default value might depend on the client.」 값은 `cfg.analytics.as_ref().and_then(|a| a.enabled)` 이다. feedback_enabled: 「When `false`, disables feedback uploads and background Guardian review retention.」 값은 `.unwrap_or(true)` 이다. check_for_update_on_startup 은 `cfg.check_for_update_on_startup.unwrap_or(true)` 이다. ConfigRequirements(관리 요구사항)에도 `otel` · `feedback` · `check_for_update_on_startup` 칸이 있다."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/tui/src/updates.rs"
    supports: current
    claim: "업데이트 확인은 tui 크레이트에 있다(`#![cfg(not(debug_assertions))]`). 묻는 곳은 `https://api.github.com/repos/openai/codex/releases/latest`, Homebrew 는 `https://formulae.brew.sh/api/cask/codex.json`, npm 레지스트리다. 조건은 `!config.check_for_update_on_startup || is_source_build_version(...)` 이면 건너뛰는 것이고, 캐시 기준으로 약 20시간에 한 번 확인한다. exec/src/lib.rs 와 cli/src/main.rs 의 Exec 분기에서는 업데이트 확인 호출을 찾지 못했다. 다만 두 파일 모두 끝부분(각각 약 2.5천 자 · 8.3만 자)은 읽지 못했으므로 「exec 는 업데이트를 확인하지 않는다」 는 미확정이다."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://learn.chatgpt.com/docs/config-file/environment-variables"
    supports: current
    claim: "공식 환경 변수 페이지에는 12개가 있다(CODEX_HOME · CODEX_API_KEY · RUST_LOG 등). analytics · 지표 · otel · feedback · 업데이트 확인을 끄는 변수는 없다(DO_NOT_TRACK · CODEX_DISABLE_* 언급 없음). 원문: 「This page lists stable public environment variables that Codex reads directly.」 따라서 문서상 환경 변수로 끄는 길은 확인 못 함이다."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/cli/src/main.rs"
    supports: current
    claim: "Exec 분기는 `prepend_config_flags(&mut exec_cli.config_overrides, root_config_overrides.clone())` 로 루트 `-c` 를 합친 뒤 `codex_exec::run_main` 을 부른다. 서브커맨드 뒤의 `-c` 가 루트 `-c` 보다 우선한다. `codex app-server` 는 「Analytics are disabled by default for app-server. Users have to explicitly opt in」 이다(exec 와 기본값이 다르다)."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/openai/codex/discussions/8291"
    supports: current
    claim: "메인테이너가 2025-12-18 에 올린 공지: 「Analytics will default to **enabled**, except in jurisdictions where opt-out is required by law.」 「Analytics will **not include any PII**」. 2026-01-11 답글은 대화형 동의 창을 넣지 않고 opt-out 을 유지한다고 했다. 관할 지역별 예외가 코드에 어떻게 구현됐는지는 확인 못 함."
    touches: []
    decides: [OQ17]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://coralogix.com/docs/integrations/ai-observability/openai/codex-cli/"
    supports: alternative
    claim: "2차 자료. requirements 스키마에는 otel 키가 없어서 exporter 를 강제할 수 없고, managed defaults 로만 [otel] 을 둘 수 있으며 사용자가 바꿀 수 있다고 쓴다. 공식 문서의 「Administrators can enforce the exporters ... in `requirements.toml`」, 그리고 코드의 ConfigRequirements 에 `otel` 칸이 있는 것과 충돌한다. 둘 다 낸다."
    touches: []
    decides: [OQ17]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "codex exec - \\"
    line: 249
    claim: "코드 리뷰 codex 호출이 넘기는 것: `-C \"$PROJECT_DIR\" -s read-only`, 사람이 설정했을 때만 `-p <profile>`, `-c 'project_doc_max_bytes=0' -c 'tools.web_search=false' -c 'web_search=\"disabled\"' --json`. 넘기지 않는 것: analytics.enabled · otel.exporter · otel.trace_exporter · otel.metrics_exporter · feedback.enabled · check_for_update_on_startup. 환경 변수는 따로 설정하지 않고 물려받는다."
    touches: []
    decides: [OQ17]
  - id: RC2
    path: "plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh"
    anchor: "codex exec - \\"
    line: 139
    claim: "산출물 비평 codex 호출도 RC1 과 같은 인자 묶음이다(-C · -s read-only · 선택 -p · project_doc_max_bytes=0 · 웹 끔 둘 · --json). 전송을 끄는 -c 는 없다."
    touches: []
    decides: [OQ17]
  - id: RC3
    path: "shared/docreview/scripts/run_docreview_codex_reviewer.sh"
    anchor: "codex exec - \\"
    line: 489
    claim: "spec-distill 의 intent-sync · reviewing-brief · spec-review 가 `bash \"$SD/scripts/run_docreview_codex_reviewer.sh\"` 로 부르는 문서 리뷰 호출이다. plugins/spec-distill/scripts/ 쪽 파일도 489행에 같은 본문이 있다(shared 정본을 가리키는 링크로 보임). 인자는 -C · -s read-only · 선택 -p · project_doc_max_bytes=0 · \"${WEB_ARGS[@]}\"(기본은 웹 끔, 프로필 web:true 이고 kill switch 가 꺼져 있으면 `tools.web_search=true` · `web_search=\"live\"`) · --json 이다. 전송을 끄는 -c 는 없다."
    touches: []
    decides: [OQ17]
  - id: RC4
    path: "shared/codex/detect_codex.sh"
    anchor: "CODEX_VERSION=\"$(\"$TIMEOUT_BIN\" 5 codex --version"
    line: 101
    claim: "shared/codex/ 아래에서 codex 를 실행하는 자리는 이 `codex --version` 탐지 하나뿐이다. runner_common.sh 는 주석으로 「`codex exec` 호출은 여기 넣지 않는다」 고 적는다. 판 바닥은 `CODEX_VERSION_FLOOR='0.118.0'` 이고 0.120.0–0.120.2 는 막는다. 인증은 CODEX_API_KEY · OPENAI_API_KEY · ~/.codex/auth.json 중 하나만 있으면 통과한다. 어느 인증이냐에 따라 분석 이벤트 범위가 달라진다(evidence: API 키면 플러그인 이벤트만)."
    touches: []
    decides: [OQ17]
  - id: RC5
    path: "shared/codex/runner_common.sh"
    anchor: "codex_profile_name()"
    line: 110
    claim: "`-p` 로 넘기는 프로필 이름은 사람이 설정에 적은 `codex_profile` 일 때만 생긴다. 문서상 프로필 파일은 사용자 설정 위, 프로젝트 설정과 `-c` 아래다. 그래서 러너가 `-c analytics.enabled=false` 를 넘기면 프로필 · 사용자 설정 · 프로젝트 설정의 analytics 값보다 앞선다(문서 우선순위에서 미룬 것)."
    touches: []
    decides: [OQ17]
unanswered: "아래는 확인하지 못했다. (1) 명령줄 -c 로 otel.exporter · otel.trace_exporter · otel.metrics_exporter 를 \"none\" 으로 덮어쓰면 사용자 설정의 내보내기가 실제로 꺼지는지 — 문서는 프로젝트 설정에서만 otel 을 무시한다고 하고 CLI 층은 말하지 않는다. 설정 로더 코드는 core/src/config_loader/mod.rs 경로가 404 라 못 읽었다. requirements.toml 로 강제된 exporter 를 -c 가 이기는지도 미확정이다. (2) 환경 변수로 끄는 길 — 공식 페이지에는 없다. (3) exec 가 업데이트 확인 · 원격 플러그인 카탈로그 · 모델 카탈로그(api_key_model_discovery 기본 켜짐)를 시작 때 받는지 — 업데이트 확인은 tui 크레이트에만 보였지만 exec/cli 파일 끝부분을 다 읽지 못했다. 작업공간 관리 설정 받기는 ChatGPT 인증일 때 일어나는 것으로 보이고, 끄는 설정은 찾지 못했다. (4) 분석 이벤트의 기본 base_url 실제 주소, CriticalPathEventParams · AcceptedLineFingerprints 의 내용, 관할 지역별 opt-out 예외의 구현. (5) 사용자 기기에 설치된 codex 판 — 이 조사에서는 명령을 실행할 수 없었다. 참고: developers.openai.com 의 308 은 같은 OpenAI 문서 도메인(learn.chatgpt.com)으로 가는 이동이라 그 주소를 직접 읽었다."
```

### 출처
- [Codex Advanced Configuration](https://learn.chatgpt.com/docs/config-file/config-advanced) (developers.openai.com/codex/config-advanced 에서 308 으로 옮겨짐)
- [Codex Config Basics](https://learn.chatgpt.com/docs/config-file/config-basic)
- [Codex Configuration Reference](https://learn.chatgpt.com/docs/config-file/config-reference)
- [Codex Environment variables](https://learn.chatgpt.com/docs/config-file/environment-variables)
- [openai/codex Discussion #8291 Codex Client Analytics](https://github.com/openai/codex/discussions/8291)
- 코드 (태그 rust-v0.174.0):
  - [exec/src/lib.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/exec/src/lib.rs)
  - [core/src/otel_init.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/core/src/otel_init.rs)
  - [config/src/types.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/config/src/types.rs)
  - [otel/src/config.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/otel/src/config.rs)
  - [analytics/src/client.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/analytics/src/client.rs)
  - [analytics/src/events.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/analytics/src/events.rs)
  - [app-server/src/analytics_utils.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/app-server/src/analytics_utils.rs)
  - [app-server/src/in_process.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/app-server/src/in_process.rs)
  - [core/src/statsig.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/core/src/statsig.rs)
  - [features/src/lib.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/features/src/lib.rs)
  - [core/src/config/mod.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/core/src/config/mod.rs)
  - [tui/src/updates.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/tui/src/updates.rs)
  - [cli/src/main.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/cli/src/main.rs)
- 코드 (태그 rust-v0.118.0): [exec/src/lib.rs](https://raw.githubusercontent.com/openai/codex/rust-v0.118.0/codex-rs/exec/src/lib.rs)
- [GitHub releases/latest API](https://api.github.com/repos/openai/codex/releases/latest)
- 2차 자료: [Coralogix — Codex CLI](https://coralogix.com/docs/integrations/ai-observability/openai/codex-cli/)

### 읽은 레포 파일
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/run_codex_reviewer.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/shared/docreview/scripts/run_docreview_codex_reviewer.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/spec-distill/scripts/run_docreview_codex_reviewer.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/shared/codex/detect_codex.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/shared/codex/runner_common.sh
~~~~

### 조사 13 — open-researcher · R6 · 묶음 8

~~~~
```yaml
# 조사일 2026-12-07. 모든 읽기는 WebFetch/WebSearch 로 한 것이며, 각 항목의 "본 범위" 에 원문을 읽었는지 초록만 봤는지 적었다.
# 인용문은 도구가 돌려준 영어 원문을 그대로 옮겼다. 뒷받침 범위는 항목마다 다르다. 이 조사 도구는 페이지를 모델로 요약해서 돌려주므로 인용문도 한 번 걸러진 것일 수 있다. 쪽 원문 대조는 본체가 한다.
# 레포 판 대조: 주문이 웹 조사라 version.used 는 비워 둔다.
# 이 조사로 확인된 한계: 논문 · 블로그 상당수가 2026-10~12 발행이다. 발표일은 해당 페이지가 적은 것을 따랐다.

evidence:
  # ===== 찾을 것 1. 공개 벤치마크 =====
  - url: "https://github.com/withmartian/code-review-benchmark"   # README 원문은 raw.githubusercontent.com/withmartian/code-review-benchmark/main/README.md 로도 읽음
    supports: both
    claim: >
      Martian Code Review Bench 는 정답 만드는 법이 둘이다.
      (오프라인) 사람이 검증한 golden comment — 오픈소스 5개 프로젝트(Sentry · Grafana · Cal.com · Discourse · Keycloak)의 PR 50건, 173건의 지적.
      원문: "50 PRs from 5 major open-source projects, each with human-verified golden comments". 맞대기는 모델 판정 — "An LLM judge matches each tool's review against the golden comments"
      (판정 모델 셋: Claude Opus 4.5 · GPT-5.2 · Claude Sonnet 4.5, 질문은 "do these describe the same underlying issue?", 중복 지적은 합쳐서 벌점 없음).
      (온라인) 정답 = 머지된 PR 에서 리뷰 봇이 코멘트한 뒤 개발자가 실제로 고친 것.
      원문: "The LLM reads the post-review commits and identifies what the developer actually fixed after the bot commented."
      세는 것: 오프라인 정밀도 = 골든과 맞은 도구 코멘트 / 도구 코멘트 전체, 재현율 = 프로필 안 골든 중 찾은 수 / 프로필 안 골든 전체. 온라인 정밀도 = 실제 수정과 맞은 봇 제안 / 전체 제안, 재현율 = 봇이 잡은 실제 수정 / 실제 수정 전체. F-beta 가중(0.5–3.0) 과 범주 프로필(Strict/Core/All). 지적당 비용은 이 저장소에서 확인 못 함.
      스스로 적은 한계: "Static datasets risk training data leakage — tools may have seen these PRs during training."; "Different LLM judges can score differently."(판정 모델별로 결과 보관, 상위 5개 도구는 세 판정에서 같음); 고정 50건만으로는 실제 성능을 보이기에 모자라 온라인으로 교차 확인; 비공개 설치는 셀 수 없음.
      본 범위: README 본문(두 번 읽음, 두 번 모두 같은 내용). 갱신 날짜는 페이지에 없음("© 2026 GitHub, Inc." 만).
    touches: []
    decides: [OQ13, OQ18]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://arxiv.org/abs/2509.01494"   # 본문은 https://arxiv.org/html/2509.01494 를 읽음(130,973자 중 앞 100,000자만 읽음)
    supports: both
    claim: >
      SWR-Bench. v1 2025-09-01, v2 2026-06-05(PACMSE 3 FSE, DOI 10.1145/3808144).
      정답 = SWE-Bench 의 파이썬 오픈소스 12개 프로젝트 PR 의 "리뷰 타임라인"(제목 · 설명 · 개발자-리뷰어 토론 · 커밋 메시지)에서 LLM(Gemini-2.5-Pro)이 뽑은 change-action.
      change-action 은 "a complete directive that specifies the location(s) of the issue" 로 정의. 같은 추출을 세 번 돌려 세 번 모두 일치한 PR 만 남기고, PR 마다 주석자 두 명이 독립으로 확인(Cohen's Kappa 66.08).
      SZZ 의 쓰임: "to identify issues that might have been missed by human reviewers but were fixed in later commits" — 즉 머지 뒤 수정 커밋으로 「사람이 놓친 결함」 을 찾는 데 쓰지만, 그런 PR 은 데이터에서 «뺀다». "solely as a supplementary heuristic to improve dataset completeness", "We acknowledge that SZZ has known limitations in precision and recall".
      맞대기: 모델 판정. "It compares each extracted predicted change-action against the PR's set of ground truth change-actions." / "The LLM determines, for each ground truth change-action, whether it has been successfully 'hit'." 판정과 사람 판단의 일치는 초록에서 ~90.
      세는 것: TP · FP · FN → 정밀도 · 재현율 · F1, 그리고 변경 PR / 깨끗한 PR 구분 정확도. 비용은 확인 못 함.
      표본: 1,000건 = 변경 PR 500 + 깨끗한 PR 500(깨끗한 PR 은 변경 PR 통계에 맞춰 층화 추출).
      한계: 「Limitations」 절은 없고 §6 Threats to Validity — 내부(구현 버그 · 수동 확인의 정확도), 외부(LLM · ACR 도구 · 고른 프로젝트의 질), 구성(「the accuracy and reliability of our objective LLM-based evaluation method」 가 주된 위협).
      여러 번 리뷰를 모으는 Self-Agg: Gemini-2.5-Flash n=10 에서 F1 21.91%(PR-Review 기준선보다 43.67% 상승), Gemini-2.5-Pro n=5 에서 23.84%, n=5 이후는 이득이 줄어듦.
      본 범위: 초록 쪽 + HTML 앞 100,000자(§3 · §6 포함). 나머지 30,973자는 못 읽음.
    touches: []
    decides: [OQ13, OQ18]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://github.com/ZZR0/SWRench"
    supports: both
    claim: >
      SWR-Bench 공개 저장소. 데이터는 swr_datasets_d5c5.jsonl, 1,000건 = 변경 500 + 깨끗한 PR 500, 12개 저장소. 변경 항목마다 change_introducing(도입 커밋) · change_discussion(리뷰어 코멘트) · change_resolve_info(수정 커밋) 필드.
      pyszz_v2/ 에 「SZZ-based bug-inducing commit detection for fix-commit mining」. 평가 스크립트 swrbench/evaluation_struct.py 는 LLM 판정(구조화 JSON 출력)으로 PR 단위(변경/깨끗 분류)와 지점 단위(TP/FP/FN) 지표를 둘 다 낸다.
      README 에 한계 절은 없음. 데이터 · 평가 재현엔 추가 데이터 디렉터리와 API 키가 필요하다고만 적음.
      본 범위: README 요약만(스크립트 코드는 안 읽음).
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  - url: "https://arxiv.org/abs/2610.13668"   # 본문은 https://arxiv.org/html/2610.13668 읽음(107,010자 중 앞 100,000자 + offset 40,000 이후 읽음)
    supports: both
    claim: >
      CRBugBench(2026-10-09 제출). 정답을 «머지 뒤 수정 커밋» 에서 만드는 공개 방법.
      머지 전 버그: 머지된 PR 의 리뷰 스레드를 뽑아 결정론적 필터 + 저장소당 90 스레드 층화 추출 → LLM 이 비버그(스타일 · 테스트 · nit) 제거 → 865건.
      머지 뒤 버그: 수정 PR 과 닫힌 이슈를 모아 저장소당 PR 200건 표집 → LLM 이 비버그 제거 → SZZ 로 버그를 심은 PR 을 찾음("the one accounting for the largest share of blamed lines" 를 주된 도입자로) → LLM 이 SZZ 잡음 점검 → 736쌍 → 설명이 빈약한 이슈를 최종 걸러 689쌍.
      각 과제 = 도입 PR 의 base 커밋 Docker 스냅샷, 뒤의 참조는 제거해 누설 방지. 인터넷 제한 + 부정행위 금지 프롬프트.
      사람 확인: 40건 표본 중 37건 유효(92.5%, Wilson 95% CI 80.1–97.4%).
      맞대기: LLM 판정단(gpt-5.5 · claude-opus-4.8 · gemini-3.1-flash) 다수결. 사람-LLM 일치 κ=0.89, 판정 간 Fleiss κ=0.95(각 40건).
      세는 것: 주 지표 recall@k(k=1,3,5,10 — 정답 버그가 상위 k개 지적 안에 드는 과제 비율). 보조: 비용 · 토큰 · 지연 · 리뷰 길이. 정밀도는 주 지표가 아님.
      표본: 공개 1,000과제 / 98 저장소 + 비공개 800과제(산업 모노레포 둘). 머지 전/후 비율은 채굴된 모집단에서 약 49.7% / 50.3% 라고 한 검색 요약이 있음(원문 숫자 직접 확인은 못 함).
      한계(원문 Threats): 구성 — 「known bugs 의 재현율」 이지 리뷰의 전반적 쓸모가 아님, LLM 판정 신뢰; 내부 — "Ground truth may be wrong or unsolvable despite filtering", 에이전트가 확률적, 회귀 추정은 연관이지 인과 아님; 외부 — 성숙한 인기 오픈소스에 치우침.
    touches: []
    decides: [OQ13, OQ18]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://arxiv.org/abs/2611.26942"   # 본문은 https://arxiv.org/html/2611.26942 읽음(145,092자 중 앞 100,000자)
    supports: both
    claim: >
      CodeReviewBench(2026-11-20 제출, Martian 온라인 벤치마크의 논문판으로 보임 — 같은 곳인지는 확인 못 함). 정답 = 개발자가 봇 제안에 따라 움직였는가.
      원문: "if a developer acts on a bot's suggestion, we treat it as useful; if they ignore it, we do not." / "post-review commits and comments constitute the developer's response." 머지된 PR 만 쓴다.
      맞대기: LLM 이 봇 제안과 개발자 행동을 뽑아 같은 PR 안에서 맞댐. 부분 일치도 TP("a suggestion that caught part of a real problem counts as a true positive").
      세는 것: PR 별 정밀도 · 재현율의 매크로 평균, 기본 F1(F0.5 · F2 도 보고). 표본: 18개 도구, 500K+ PR(공개 GitHub 이벤트 스트림에서 매일 채굴).
      사람 검증: 맞댐 판정과 전문가 일치 85.6%(κ=0.71); 리뷰 당시 사람 정확도와 자동 정밀도의 순위 상관 Spearman ρ=0.688, p=0.019(11개 도구).
      한계(원문): "Revealed preferences are an imperfect proxy for review quality." / "issues missed by both developer and reviewer are never counted." / 쓸모 있지만 무시된 제안은 "is scored identically to a wrong one"(§8). 사람 조사에서 봇 코멘트의 약 60.7% 가 리뷰 당시 실제 이슈로 판정. 그 밖에 판정 분산 · 도구 자기선택 · 공개 저장소만이라 기업 일반화 불가.
    touches: []
    decides: [OQ13, OQ18]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://blog.github.com/ai-and-ml/github-copilot/reviewbench-an-open-benchmark-for-ai-code-review/"
    supports: both
    claim: >
      GitHub ReviewBench(2026-10-05). 정답 후보를 여러 출처에서 모은다: 사람 리뷰어 · 후속 커밋에서 추론한 이슈 · 결정론적 분석 도구 · 여러 프런티어 LLM. 순서는 "Gather candidate findings from diverse sources" → "Semantically deduplicate overlapping findings" → "Validate findings under a shared rubric". 채점자는 Claude Sonnet 5, "applying a consistent evaluation rubric".
      맞대는 방식(matcher)은 글에 설명이 없음("the judge, and matcher" 를 판으로 고정한다고만).
      세는 것: 6개 지표 두 갈래 — grounded(기존 골드 라벨만) 와 augmented(골드에 없는 지적도 평가) 의 정밀도 · 재현율 · F1. 머리 비교는 "use grounded recall". Fβ 의 β 조절 가능.
      표본: 공개 오픈소스 PR 219건 / 187 저장소 / 19개 언어(공개 시험 25건, 최종 실행 219건 3회), 사람 선임 엔지니어 판단과 96.6% 일치.
      한계: 한계 절 없음("known threats to validity" 를 공개한다고만). augmented 재현율은 도구 발견에 따라 분모가 늘어난다. PR 크기를 일부러 중간 · 꼬리 쪽으로 치우쳐 뽑음.
    touches: []
    decides: [OQ13, OQ18]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://github.com/JPHutchins/code-review/issues/282"
    supports: alternative
    claim: >
      ReviewBench 에 대한 제3자 비판(2026-10-06 발행). 주요 지적: (1) 저장소별 환경을 선언할 길이 없어 "a bug the reviewer proved by running code could be scored as an unverifiable false positive" — 테스트를 돌려 확인하는 리뷰어는 이 벤치마크에서 불리하다. (2) 문서가 "the definitive test" 라 부르는 leave-one-out 절제 실험은 METHODOLOGY.md 에 「Extension」 으로만 있고 결과가 공개되지 않았다고 작성자가 봄 — 골든 진짜 양성의 46% 가 한 모델에서 나왔다는 우려. (3) "It would score Claude Code driven by our prompt, not the code-review product."
      본 범위: 이슈 본문 요약. 이 이슈의 주장은 한 사람의 주장이며 메인테이너 답은 못 봄.
    touches: []
    decides: [OQ13, OQ18]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain

  - url: "https://ironbee.ai/blog/the-honest-raw-llm-code-review-benchmark"
    supports: both
    claim: >
      Martian 오프라인 50건 셋을 다시 쓴 제3자 측정(2026-10-19). 21개 모델 · 최대 세 노력 수준 · 각 3회, 7,980건 리뷰(글 안에서 구성 수가 58 / 52 로 어긋나 정확한 수는 불분명). 판정: 판정 모델이 중복을 묶은 뒤 모든 골든-지적 쌍을 맞대고, 다른 모델 계열 판정 셋의 다수결. 주 점수 F2("recall weighted four times as much as precision"), 지적당이 아니라 PR 당 목록가 비용($0.06 ~ $0.14 대, 전체 2,060건 한 번 약 $350).
      글이 스스로 적은 한계: "Read precision as a lower bound"(골드에 없는 진짜 버그는 FP 로 계산, 표본 FP 의 약 3분의 1 이 쓸모 있었음); 신뢰구간이 각 방향 약 4~10점; 프롬프트 · 도구 없음; 중립 프롬프트 대조에서 한 모델이 6.4점 움직임; 공개 PR 이라 학습 노출 가능.
      벤더가 아닌지는 확인 못 함.
    touches: []
    decides: [OQ13, OQ18]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://luxor.ai/benchmarks/code-reviewer"   # tenki.cloud/benchmarks/code-reviewer 가 여기로 302
    supports: alternative
    claim: >
      Martian 셋 위의 벤더 자체 벤치마크(발행일 없음, "2026"). 정답: "Every pull request contains a real, merged bug-fix from an open-source codebase." — 수정 이전 diff 를 도구에 재생해 122개 진짜 버그(50 PR, 5 저장소, 7 도구, 350 리뷰). 「잡았다」 의 기준: "a line-level comment pinpoints the faulty code and explains its impact", 3 판정 LLM 다수결. 지적 단위로 잡은 비율(재현율) · 정밀도 · F1 보고. 한계: 한계 절 없음, 평가 대상 도구 중 하나의 자기 사이트, 비용 없음, 모든 도구가 기본 설정.
      본 범위: 페이지 본문. (이 페이지에 AI 에게 스킬 파일을 받아 설치 스크립트를 돌리라는 글이 있었으나 따르지 않음.)
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://codeant.ai/blogs/ai-code-review-benchmark-results-from-200-000-real-pull-requests"
    supports: both
    claim: >
      CodeAnt(참가 벤더)가 쓴 Martian 설명. 온라인 정답에 "No curated answer key" — 코멘트 뒤 개발자가 코드를 고쳤는가("Did the developer modify the code after the comment?"). 온라인 표본 200,000+ PR(2026-01~02), 오프라인 50건. 한계(원문 취지): 오프라인 골드는 처음에 Augment · Greptile 의 데이터셋에서 만들어져 그 도구들이 노린 버그 범주를 반영; 골드에 빠진 진짜 이슈가 FP 로 계산됨. 발행일이 페이지 안에서 어긋남(front-matter 2026-12-07 · 바이라인 2026-03-17). 글쓴이가 참가자임.
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain

  - url: "https://qodo.ai/blog/how-we-built-a-real-world-benchmark-for-ai-code-review"
    supports: alternative
    claim: >
      Qodo 벤치마크(2026-02-04, 벤더 자체). 정답을 «심은 결함» 으로 만든다: 머지된 오픈소스 PR 에 LLM 으로 규칙 위반을 넣고 "an additional 1-3 functional/logical bugs are injected", 변형된 PR 전부를 이중 검증하고 자연 발생 이슈는 수동으로 목록에 추가. 맞대기: LLM 판정, 두 조건 — "The comment text accurately describes the underlying issue." + "The localization (the file and line number reference) is correct". 표본: 100 PR / 580 이슈 / 8 저장소 / 7 언어, 8개 도구 비교, Qodo F1 60.1%. 글은 "recall is fundamentally constrained by ..." 외에 한계 절이 없고, 정밀도는 사후 필터로 조절 가능하다고 적음. GitLab 이슈 분석은 심은 버그가 대부분 한 파일 안에 국한된다고 지적(2차 요약 — 해당 이슈 원문은 못 읽음).
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://www.augmentcode.com/guides/deep-code-review-recall-vs-precision"
    supports: alternative
    claim: >
      Augment 자체 벤치마크("Published December 11, 2025, updated June 18, 2026"). Martian 과 같은 5개 프로젝트의 50 PR. 정답: "Golden comments a competent human reviewer would catch, corrected by hand" — Augment 가 공개 골든을 «확장 · 수정한 뒤» 자기 제품을 채점했다고 스스로 적음("read with that first-party involvement in view"). 한계: 50건 단일 스냅샷, 어느 도구도 못 잡은 결함 유형(파일 간 논리 · 구조)은 표에 안 보임. 모드 간(heavy 대 기본) 비교는 없음.
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://arxiv.org/abs/2603.23448"
    supports: alternative
    claim: >
      c-CRAB(2026-03-24 제출, v3 2026-04-07). 사람 리뷰 코멘트를 «실행 가능한 시험» 으로 바꿔, 에이전트가 낸 리뷰가 그 시험을 통과시키는지로 채점. PR-agent · Devin · Claude Code · Codex 가 과제의 "only around 40%" 만 해결. 표본 수 · 정확한 지표 정의는 초록 페이지에서 확인 못 함.
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  - url: "https://github.com/rigour-labs/driftbench/pull/1"
    supports: alternative
    claim: >
      머지 뒤 수정을 «놓친 결함» 정답으로 쓰는 공개 구현. SZZ 로 라벨: 머지 뒤 수정 커밋이 어떤 PR 이 쓴 줄을 바꾸면 git blame 으로 그 PR 이 버그를 도입한 것으로 센다(리뷰어에 의존하지 않음). 표본: 리뷰 봇이 실제로 리뷰한 머지 PR 300건·875 CodeRabbit 줄 코멘트, 커밋에 고정해 한 번 채굴. 맞대기: 도구 코멘트-버그 일대일(전부 줄 긋기로 점수 못 따게). 지표: 나중에 고쳐진 버그의 재현율, hit rate(정밀도 하한), 손 라벨 정밀도, PR 당 코멘트 수 — 모두 PR 에 대한 95% 부트스트랩 구간. 한계(원문 취지): SZZ 는 커밋 메시지에 수정 표시가 없는 수정을 놓치고 리팩터링을 버그로 셈; "a correct comment about a bug nobody later fixed counts against a tool"; 손 확인 표본은 아직 «pending».
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ===== 찾을 것 2. 저장소 하나가 자기 과거 PR 로 두 구성을 견줄 때 =====
  - url: "https://ideas.fin.ai/p/from-ai-code-review-to-pr-approval"
    supports: both
    claim: >
      Fin 의 실무 글(2026-12-03). 표본: "Early on we curated ground truth on several dozen PRs – that became our “golden” dataset." — 정확한 수는 안 적음. 고르는 법: "PRs that were reverted and/or rolled back in production are a great source of good candidates with real issues." 상태 복원: PR 상태(제목 · 설명 포함)를 "the point where it still had a known issue" 로 되돌림. 라벨: 사람 또는 agent 가 PR 마다 진짜 양성 · 거짓 양성을 기록, 백테스트는 LLM 판정이 출력을 정답과 의미로 비교. 두 구성 비교의 주의: "a dataset built from model X’s false positives can make model Y look cleaner while missing the new noise it adds." / "Don’t stop at backtests: They are great for recall but less reliable for precision." 그래서 프롬프트 · 모델 변경은 PR 트래픽을 반반 나눈 A/B 를 거친다. 사례: 기준 6.1 과 처리 6.2 백테스트에서 "the newer model surprisingly performed worse on precision while being clearly better on recall."
    touches: []
    decides: [OQ13, OQ18]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://github.com/melodic-software/claude-code-plugins/issues/12939"
    supports: both
    claim: >
      되돌림(revert)을 정답으로 쓰는 공개 설계와 첫 실행(발행 2026-11-03, 닫힘 2026-11-04). 되돌림 찾기: "a `revert:` or `revert(<scope>):` subject, or a `This reverts commit <sha>` body line, resolved to the merged pull request"; 되돌림이 깔끔히 적용 안 되거나 원본이 더한 줄을 건드리지 않으면 건너뜀. 첫 실행은 되돌림이 원본을 PR 번호로만 가리켜서 쌍이 0건이었고 탐지를 넓혀야 했음. 채점: "a case counts as caught when that lane posts a finding on a line the revert later changed." 한계(실행 기록): "A hit means the reply cited a reverted line, not that it found the reason for the revert."; 파일 전체 · 큰 되돌림은 어떤 인용도 맞게 만듦; 케이스당 1회라 반복하면 뒤집힐 수 있음; 첫 실행 11/16, 1.3MB 케이스를 뺀 뒤 기준선 10/15. 원문: "Comparing two totals is sounder than reading one."
    touches: []
    decides: [OQ13, OQ18]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://github.com/solarssk/admitto/pull/1492"
    supports: both
    claim: >
      작은 공개 저장소의 수동 백테스트(2026-09-29 머지). 입력은 케이스 목록(PR · base SHA · head SHA)과 변형(v1 또는 v2). 각 케이스를 base 커밋 코드로 체크아웃해 "so later fixes cannot leak in". 목적: "run the same reviewer on historical states of past PRs and compare it with the defects that are already known." 정답은 다른 리뷰어(Codex)의 지적. 결과: 8건 PR 모두 승인, Codex 가 찾은 진짜 결함 12건 중 0건 지적. 한계(원문): 케이스당 한 번이라 "a rough signal", "Codex is a differently tuned reviewer, so the two sets of defects will not overlap fully", 실행 한 번이 실제 리뷰 한 번만큼의 비용.
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://dev.to/codejs_8314/deciding-if-ai-code-review-fits-your-repo-a-throwaway-experiment-that-costs-nothing-4d60"
    supports: alternative
    claim: >
      한 저장소의 사용자 방법 가이드(글쓴이 말로 MonkeyCode 홍보용, 연도 표시 없음). 표본 고르기: 최근 머지 12건(git log --since="6 weeks ago" --merges), 250줄 넘는 diff 는 제외. 모델 출력을 보기 «전에» 사람 리뷰어가 짚은 것과 뒤따른 수정 여부를 적는다("Looking at model output first will contaminate your memory of what humans actually said."). 지적마다 hit · noise · echo · gap(뒤따른 수정이 드러낸, 모델이 놓친 진짜 이슈) 중 하나로 표시. 기준은 미리 정한다(hit rate PR 당 ≥ 0.5 이고 noise ≤ hit). 통계적 표본 크기는 다루지 않음 — 12건 예시는 회의용 한 문장일 뿐 검증된 발견이 아니라고 구분. diff 만 보는 리뷰는 생성 코드 · 잠금 파일 · 마이그레이션에서 나빠진다고 경고.
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://www.anthropic.com/research/statistical-approach-to-model-evals"
    supports: both
    claim: >
      작은 표본에서 차이를 읽는 1차 자료(2024-11-19, 논문 arXiv 2411.00640 은 2024-11-01 제출 — 논문 PDF 는 압축 스트림이라 못 읽고 블로그판만 읽음). 권고 4: "Paired-difference analysis thus represents a “free” variance reduction technique that is very well suited for AI model evals." 권고 5: 문항이 많지 않으면 구간이 넓어 "small differences will likely go undetected"; 필요한 문항 수는 power analysis 로. 권고 3: 연쇄 추론 평가는 같은 모델에서 답을 여러 번 다시 뽑아 문항별 평균을 점수로.
    touches: []
    decides: [OQ13, OQ18]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://arxiv.org/pdf/2609.35815"
    supports: alternative
    claim: >
      소표본 AI 평가 통계 논문(evalstats). 검색 요약만 읽음 — 본문 · 초록 페이지는 안 열었음. 요약이 전한 내용: 이진 쌍비교는 LLM 판정이 끼면 McNemar 대신 PPI 보정 쌍 시험을 쓴다; 판정 재실행은 분산을 더하므로 소표본 추정이 낙관적일 수 있다. 관련 검색 결과로 McNemar 정확 이항(불일치 쌍 25 미만) · 쌍 부트스트랩 구간을 쓰는 도구(evalci, abeval)와 CLT 구간이 소표본에서 틀린다는 2025 논문(arXiv 2503.01747)이 나왔으나 원문 미확인.
    touches: []
    decides: [OQ13, OQ18]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain

  - url: "https://cursor.com/blog/building-bugbot"
    supports: alternative
    claim: >
      Cursor Bugbot 의 «해결률»(2026-01-15, 벤더 1차). 원문: "It uses AI to determine, at PR merge time, which bugs were actually resolved by the author in the final code." PR 작성자와 표본을 확인해 LLM 이 거의 다 맞게 분류했다고 적음. 효과 보고는 정성적: 병렬 8회 · 무작위 diff 순서 · 여러 회가 같은 이슈를 지적해야 남김, 검증 모델로 거짓 양성 거름 — 각각의 단독 효과 수치는 없음. "Many changes, surprisingly, regressed our metrics." 해결률 52% → 70%+, 큰 실험 40건. 이 지표는 개발자가 고친 비율이라 놓친 결함의 재현율이 아님.
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ===== 찾을 것 3. 부품 절제 실험 =====
  - url: "https://arxiv.org/html/2610.13668"
    supports: both
    claim: >
      CRBugBench 가 가장 가까운 공개 절제 설계다. 고정: 모델 gpt-5.6-sol xhigh, 기본 단일 에이전트 루프, 프롬프트 · 과제 환경("holding the prompt and task environment fixed"), 판정단. 바꾼 것: 조율 방식 — self-refine("a second agent to improve the reviews from the first pass"), 후보 앙상블 3 · 5개, «서로 다른 모델» 앙상블, 하위 agent. 결과(표 3, 기준선 대비 증감, comment recall@5 / 비용): 기준 65.6 / $1.50; self-refine +1.4 / +1.6; Ensemble@3 +2.4 / +3.6; Ensemble@5 +4.7 / +6.6; Ensemble@3(다른 모델) +1.2 / +4.1; 하위 agent −3.7 / +3.7. (표기 단위가 같지 않을 수 있어 원문 표 확인 필요 — 본체가 쪽 원문 대조.) 글: "multi-agent setups provide smaller improvements (+2.8% on average" and "(3.68x)" 비용; 결론 "Comprehensive prompting is more cost-effective and performant compared to multi-agents for code review." 같은 표에서 다른 모델 앙상블이 같은 모델 앙상블보다 재현율 이득이 작았음(+1.2 대 +2.4) — 계열이 다르면 이득이 더 크다는 가정과 어긋나는 한 점 자료. 다른 절제: 프롬프트 기본 대 「comprehensive」 (탐색 유도는 최대 5.8% 향상, 비용 10% 증가라고 초록), 추론 노력 low/medium/max, harness(claude-code 대 copilot-cli, copilot-cli 1.0.74 고정). 시드 · 과제 집합이 구성마다 같은지는 원문에서 확인 못 함. 재검증 단계 · 테스트 실행을 뺀 절제는 이 논문에 없음.
    touches: []
    decides: [OQ18]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  - url: "https://arxiv.org/abs/2610.36010"   # 본문 https://arxiv.org/html/2610.36010
    supports: alternative
    claim: >
      CIVER(2026-10-26 제출)는 «재검증 층» 을 다룬다. 검색 요약의 수치("거짓 양성이 PR 당 2.14 → 1.65, 리뷰 PR 당 코멘트 6.0")는 본문에서 못 확인함. 본문에서 확인한 절제는 모듈이 아니라 «학습 목적함수» 를 하나씩 빼는 것(표 7: Classification Only, −Target-Response, −Causal Specificity 등)이라 「재검증 단계 유무」 절제가 아니다. 고정: 사전학습 모델은 동결("All pretrained models remain frozen"), 리뷰어 gpt-5.6, 저장소 단위 70/10/20 분할. 정답: 실행 가능한 결함-수정 쌍(SWE-Review-Bench). 벤치마크 크기는 못 확인.
    touches: []
    decides: [OQ18]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  - url: "https://www.augmentcode.com/guides/ai-code-review-accuracy"
    supports: alternative
    claim: >
      재검증 · 필터 단계의 효과를 직접 잰 코드 리뷰 절제는 찾지 못했다. 시도한 곳: 「verifier pass · 다른 모델 계열 · 테스트 실행」 검색 3회, Cursor · Augment · Qodo · CIVER · OpenCodeReview(arXiv 2608.09290, 초록만 — 절제 수치 없음) · FactReview(논문 심사용이라 코드 리뷰 아님). 이 URL 은 검색 결과 제목만 보았고 열지 않았다. 가까운 간접 자료: Qodo 「Extended」 대 「Default」(Default 79% 정밀도 · 60% 재현율, Extended 79% · 71% — DEV 글의 2차 인용이고 Qodo 1차 논문은 못 읽음); 취약점 탐지 쪽에서 다른 모델 계열 검증자가 정밀도 52.6% → 62.9%, 재현율 100% 유지(코드 리뷰 아님, 검색 요약만). 재검증이 정밀도를 올린다는 주장은 대개 제품 글의 서술이고 «뺀 구성과 같은 표본에서 견준 표» 는 확인 못 함.
    touches: []
    decides: [OQ18]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain

repo_claims: []

unanswered: >
  (a) 재검증 단계 · 다른 모델 계열 리뷰어 · 테스트 실행 각각을 «같은 PR 표본에서 하나만 빼서» 견준 코드 리뷰 절제는 확인 못 함 — 가장 가까운 것은 CRBugBench 조율 방식 절제(다른 모델 앙상블 포함)와 ReviewBench 비판 이슈가 말한 미공개 leave-one-out. 찾은 곳: arXiv 초록 · 본문, 공식 블로그(GitHub · Cursor · Qodo · Augment), GitHub 저장소 README · 이슈 3회 이상의 웹 검색.
  (b) 한 저장소가 자기 PR 로 두 구성을 견줄 때의 «표본 크기 기준» 은 공개된 코드 리뷰 전용 기준을 못 찾음 — 위 소표본 통계 자료(Anthropic 블로그 · evalstats 요약)는 일반 AI 평가 것이다.
  (c) 읽지 못한 부분: SWR-Bench HTML 뒤쪽 30,973자, CodeReviewBench HTML 뒤쪽 45,092자, CRBugBench 뒤쪽 7,010자, Qodo 1차 논문, Anthropic 논문 PDF 원문. Martian 저장소의 갱신 날짜와 지적당 비용은 확인 못 함. 2차 요약 도구가 돌려준 일부 수치(49.7%/50.3% 등)는 원문 대조 전이라 uncertain 이다.
  (d) 여러 arXiv 번호 · 모델명(예: 2610.* · 2611.*)이 발표일 바로 근처이거나 이후로 보이는 것이라 서지 정보를 이 도구 응답에 의존했다. 쪽 원문 확인은 본체의 V1 몫이다.
~~~~

### 조사 14 — open-researcher · R6 · 묶음 8

~~~~
evidence:
  # ===== 1. 다섯 대상: 커밋 (anthropics/claude-plugins-official, GitHub REST API, 확인 2026-12-07) =====
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/commits?path=plugins/pr-review-toolkit&per_page=100"
    supports: current
    claim: "pr-review-toolkit 경로 커밋은 7건뿐이다. 내용 변경은 2건이다. (a) 82d0412, 2026-02-04, 'Fix YAML frontmatter parsing errors in agent description fields', code-simplifier.md 의 description 을 YAML 블록 스칼라로 바꾼 서식 변경이다. (b) ce721c1, 2026-04-28, 'Replace transcript-style agent examples with prose trigger descriptions', 에이전트 4개(code-reviewer · pr-test-analyzer · type-design-analyzer · comment-analyzer)의 description 을 산문으로 바꾸고 'When to invoke' 절을 더했다. 마지막 내용 변경은 ce721c1 이고 오늘(2026-12-07)까지 223일이다. 최근 6개월(2026-06-07 이후) 내용 변경은 0건, 최근 12개월(2025-12-07 이후)은 2건이다. 센 것에서 뺀 커밋: 30202c7 (2026-10-26, 'Give ten plugins explicit versions', 모든 패치가 판 문자열만, 커밋 본문으로 확인) · aecd4c8 (2026-02-20, LICENSE) · 19a119f (2025-12-13, plugin.json 의 author 만) · 22d3def · 4ca561f (2025-11 초기 골격). 이 플러그인은 anthropics/claude-code 에 먼저 있었고(f7ab5c7 2025-10-08) 거기서는 2026-10-26 의 10a5141 로 빠졌다. claude-code 쪽 경로 이력은 그 둘뿐이라 거기에 따로 쌓인 내용 변경은 없다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/commits/ce721c1"
    supports: current
    claim: "ce721c1 (2026-04-28, Pete Blois) 은 pr-review-toolkit 에이전트 4개와 plugin-dev 의 agent-development 스킬 파일 5개를 고친 10파일 +279/-625 변경이다. 본문은 라우팅이 달라지지 않는다고 적는다. 이 플러그인의 마지막 내용 변경이다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/commits/30202c7"
    supports: current
    claim: "30202c7 (2026-10-26) 는 14개 파일에서 판 문자열만 바꾼다. 커밋 본문은 'Without a version, every commit to this repository counts as a new version of a plugin, so users get no-op updates ... a change to these plugins reaches existing installs only when its version is bumped.' 이다. 열 플러그인(pr-review-toolkit · feature-dev 포함)에 판이 처음 붙었다. 이 저장소에서 판이 없으면 모든 커밋이 새 판으로 센다는 뜻이라, 판 번호만 바꾼 커밋을 활동으로 세지 않아야 한다는 근거가 된다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/commits?path=plugins/code-review&per_page=100"
    supports: current
    claim: "code-review 경로 커밋은 6건이다. 이 저장소에서 따로 쌓인 내용 변경은 0건이다. c905cd8 (2026-10-26) 'code-review: bring in the newer command from anthropics/claude-code' 는 다른 저장소에서 옮겨 온 커밋이라 주문 규칙대로 뺐다. 9780cf4 (2026-10-26) 'add version 1.0.1' 은 판 번호만, aecd4c8 (2026-02-20) 은 LICENSE, 19a119f (2025-12-13) 는 author 만이다. 옮겨 온 커밋은 command 한 파일과 README 를 고친 +90/-60 이고, 본문은 인라인 리뷰 코멘트 · --comment 플래그 · 버그 찾기 전담 agent 를 더한다고 적는다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-code/commits?path=plugins/code-review&per_page=100"
    supports: current
    claim: "옮겨 오기 전 원본(anthropics/claude-code 의 plugins/code-review)의 마지막 내용 변경은 db8834b (2026-03-12) 'feat(code-review): pass confirmed=true when posting inline comments' 이다. 같은 경로에 2025-10-24 의 첫 추가부터 2026-02-11 · 2026-01 · 2025-12 에 걸쳐 내용 커밋이 잦았다. 마지막 줄 aef1f31 (2026-10-26) 'Install code-review from claude-plugins-official too' 가 원본 쪽에서 이쪽으로 이사했음을 보인다. 쪽수가 잘려 25건까지만 읽었다. 이 목록에서 내용 커밋은 2025-10-24 ~ 2026-03-12 사이에 몰려 있다. 2026-06-07 이후 내용 변경은 보이지 않는다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/commits?path=plugins/feature-dev&per_page=100"
    supports: current
    claim: "feature-dev 경로 커밋은 5건이다. 내용 변경은 0건이다. 30202c7 (판) · aecd4c8 (LICENSE) · 19a119f (author) · 22d3def · 4ca561f (2025-11-20 초기 골격)뿐이다. 그 안의 agents/code-reviewer.md 파일 경로 이력도 4ca561f 하나뿐이라, 이 저장소 안에서 code-reviewer agent 가 고쳐진 적은 없다. 원본(anthropics/claude-code, plugins/feature-dev)에는 5cff787 (2025-10-09) 추가, 00f53cb (2025-10-09) 'fix: agent model idenitifer names', cabd74f (2025-10-17) 문서 커밋이 있고 그 뒤로는 10a5141 (2026-10-26) 이사뿐이다. 00f53cb 가 code-reviewer.md 를 건드렸는지는 열어 보지 않았다. 최근 6개월 · 12개월 내용 변경은 0건 · 0건이다. 마지막 내용 변경은 이 저장소 기준 2025-11-20 (382일 전, 복사본 추가)이고, 원본 기준으로는 2025-10-09 쪽이다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/commits?path=plugins/claude-security&per_page=100"
    supports: current
    claim: "claude-security 경로 커밋은 12건이고 전부 2026-07-22 ~ 2026-11-25 사이다. 이 가운데 동작이나 프롬프트를 바꾼 내용 커밋은 8건이다. 4b3d2a2 (07-22, 0.10.0 첫 추가) · 8aa2f06 (08-17, '0.10.1-rc7 (#5403)') · 1247e88 (08-21, 'v0.10.2', CRITICAL 등급 추가) · 9518f7a (08-24, 'v0.10.2.3', 스킬 job 두 파일의 중단 안내문) · f85f7cf (09-01, 'v0.11.0', 에이전트 · 훅 · SARIF id 변경) · ca08d5e (09-25, 'v0.12.0 (#6310)') · beb1e2b (11-24, 'v0.13.0', 변경줄 약 42,855) · bd81c1a (11-25, 'v0.13.1', --provider 옵션 등). 뺀 커밋은 4건이다. cf7e67d (08-18, plugin.json 의 0.10.1-rc7 → 0.10.1 만) · de90047 (08-12, README 설치 안내) · 1da4bcb (11-24) · 795e7de (11-25) 는 CI.md 의 예시 8줄에서 @RELEASE_COMMIT 을 뗀 문서 변경이다. 8aa2f06 과 4b3d2a2 는 내용을 열어 보지 않고 제목과 PR 번호로 내용 커밋이라 봤다. 마지막 내용 변경은 bd81c1a (2026-11-25, 12일 전), 최근 6개월 · 12개월 내용 변경은 둘 다 8건이다. 제목이 판 번호인 커밋이 많지만 판 번호만 바꾼 것은 cf7e67d 하나였다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/commits/bd81c1a"
    supports: current
    claim: "bd81c1a 'Claude Security Plugin - v0.13.1' (2026-11-25, 9파일 +122/-23) 는 plugin.json 만 판 번호이고 cli.py (+93) 가 새 --provider · --model-base-url 옵션과 route() 검사를 더하는 동작 변경이다. 즉 판 번호가 제목에 있어도 내용 커밋이다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/commits?per_page=30"
    supports: current
    claim: "같은 저장소 전체는 매우 활발하다. 최신 커밋이 2026-12-06 의 PR 병합이다. 2026-12-04 하루에 mhegazy 의 sg-* 병합 PR 10여 건이 몰려 있는데, 제목이 'security-guidance: ...' 이거나 보안 가이던스 관련이다. 즉 저장소 전체의 활동과 다섯 대상의 활동은 다르다. 이 쪽수는 잘려 22건만 읽었다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/releases?per_page=5"
    supports: current
    claim: "이 저장소에는 GitHub 릴리스가 없다(빈 배열)."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/contents/plugins/pr-review-toolkit"
    supports: current
    claim: "디렉터리 목록으로 본 CHANGELOG 파일: pr-review-toolkit (LICENSE · README.md · .claude-plugin · agents · commands) · code-review (LICENSE · README.md · .claude-plugin · commands) · feature-dev (LICENSE · README.md · .claude-plugin · agents · commands) · claude-security (LICENSE · NOTICE.md · README.md · SECURITY.md · CI.md · TUI.md · ATTACK-SURFACE.md 등) 모두 CHANGELOG 파일이 없다. 변경 기록은 커밋 이력과 plugin.json 의 version 뿐이다. 판이 붙은 날: 열 플러그인은 2026-10-26 부터(30202c7), claude-security 는 0.10.0 부터. 이 목록들은 각각 별도 호출로 읽었고 claude-security 외 셋은 같은 모양이다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ===== 1. 다섯 대상: 열린 이슈와 관리자 응답 =====
  - url: "https://api.github.com/search/issues?q=repo:anthropics/claude-plugins-official+is:issue+%22pr-review-toolkit%22+in:title&sort=created&order=desc&per_page=30"
    supports: current
    claim: "제목에 pr-review-toolkit 이 든 이슈 11건 전부가 열려 있다(#7178 2026-11-19 · #4726 2026-07-31 · #3923 · #2538 · #2429 · #2020 · #1900 · #1816 · #1517 · #498 2026-03-03 · #319 2026-02-01). 댓글이 있는 것(#7178 1건 · #4726 2건 · #1900 2건 · #1816 2건 · #319 3건)의 작성자를 모두 열어 보니 author_association 이 전부 NONE 이고 관리자로 보이는 계정이 없다. 따라서 관리자 응답 0/11, 응답까지 걸린 시간은 '없음'이다. 가장 오래된 #319 는 2026-02-01 부터 307일, 가장 최근 #7178 은 18일째 응답 없다. #7178 의 유일한 댓글(2026-11-30)은 '이 플러그인을 자기 도구로 리뷰해 본 적 있느냐'는 외부 사용자의 물음이다. 조건 한계: 관리자가 댓글 대신 커밋으로 처리했을 수도 있으나 위 커밋 이력에 이 이슈들을 고친 흔적은 없다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/repos/anthropics/claude-plugins-official/issues/4235/comments"
    supports: current
    claim: "feature-dev 이슈 #4235 ('all three agents omit Bash from tools: — code-reviewer is instructed to run git diff but cannot', 2026-07-18) 는 열려 있다. 댓글 3건 전부 같은 외부 사용자 한 명(NONE)이 썼다. 그가 낸 PR #4236 은 '이 저장소는 Anthropic 팀원의 기여만 받는다'며 자동으로 닫혔다고 적었고, 2026-08-22 댓글에서 2026-08-21 에 플러그인이 자동 갱신된 뒤에도 재현된다고 적었다. 관리자 응답 없음. feature-dev 이슈 전체는 4건(#4235 · #3571 · #383 2026-02-13 · #163 2026-01-07) 모두 열려 있고 관리자 응답 0건이다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://api.github.com/search/issues?q=repo:anthropics/claude-plugins-official+is:issue+%22code-review%22+in:title&sort=created&order=desc&per_page=30"
    supports: current
    claim: "제목에 code-review 가 든 이슈는 23건이고 19건만 읽었다(쪽수 잘림). 읽은 19건 중 16건 열림 · 3건 닫힘이다. 최근 열린 것 #7278 (2026-12-03, --comment 경로가 등록되지 않은 MCP 서버를 부른다) · #6931 (2026-10-28) · #6352 · #6026 · #5596 은 댓글 0건이다. 댓글 있는 #1853 의 1건은 외부 사용자(NONE)이다. 닫힌 3건은 #5910 (올린 지 8분 뒤 reporter 본인 tpalanques 가 not_planned 로 닫음) · #666 (pseidemann 이 4개월 뒤 not_planned 로 닫음) · #645 (올린 지 18초 뒤 닫힘)로, 관리자 응답으로 보이지 않는다. #1708 · #423 의 댓글 1건씩은 열어 보지 않았다. 관리자 응답을 확인한 건수는 0이다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://api.github.com/search/issues?q=repo:anthropics/claude-plugins-official+is:issue+%22claude-security%22+in:title&sort=created&order=desc&per_page=30"
    supports: current
    claim: "제목에 claude-security 가 든 이슈는 16건이고 13건만 읽었다. 최근 열린 것 #7276 (2026-12-03, 토큰 과다) · #7254 (2026-12-01, HTTP 400, 댓글 3건 모두 올린 이) · #7253 (2026-12-01, Windows 에서 python3) · #7223 (2026-11-25, v0.13.0 GitHub Action 이 HTTP 400) · #6606 · #4854 · #4428 · #4415 는 열려 있고, 관리자 응답을 가진 것이 없다(댓글 있는 #7254 · #4415 는 외부 사용자). 대조: 같은 저장소의 security-guidance (다른 플러그인, 다섯 대상 아님) 이슈는 빨리 닫힌다. #7242 는 2026-11-29 → 12-04 (5일), #7136 은 11-16 → 11-18, #7043 은 11-09 → 11-11, #6995 · #6996 은 11-04 → 11-05 이다. 관리자 응답이 플러그인마다 다르다는 뜻이다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain

  # ===== 1. Claude Code 기본 /code-review (공식 changelog) =====
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: current
    claim: "공식 changelog 는 버전마다 날짜가 있다. 기본 /code-review 는 2.1.147 (2026-05-21) 에서 '/simplify' 를 개명해 생겼다('Renamed /simplify to /code-review. It now reports correctness bugs at a chosen effort level ...'). 가장 최근 /code-review 변경은 2.1.337 (2026-12-04) 'Fixed /code-review skipping some REVIEW.md rules ...' 이고, 3일 전(2.1.334 2026-12-01)에는 폴더 단위 REVIEW.md 지원이 더해졌다. 같은 줄을 말한 버전을 날짜와 함께 읽었다. 2026-06-07 이후(최근 6개월) /code-review 를 언급하는 버전은 최소 25개다. 2.1.337 12-04 · 335 12-03 · 334 12-01 · 333 11-30 · 329 11-19 · 328 11-19 · 316 10-31 · 311 10-26 · 309 10-22 · 296 10-09 · 290 10-05 · 288 10-02 · 274 09-17 · 257 09-01 · 246 08-25 · 232 08-13 · 223 08-06 · 218 07-22 · 216 07-20 · 215 07-19 · 206 07-09 · 202 07-06 · 196 06-29 · 186 06-22 · 172 06-10. 최근 12개월은 위 25개에 2.1.154 (05-28) · 152 (05-27) · 147 (05-21) 을 더한 28개이고, 그 앞은 명령이 /simplify 이름이었다(2.1.63 의 /simplify). 한계: 이 수는 1.58M 자 쪽을 100,000자씩 끊어 읽은 하한이고 끊긴 자리의 항목이 빠졌을 수 있다. 같은 버전의 여러 줄은 한 건으로 셌다. 판 번호만 바꾼 변경이 없는 장부라 '내용 변경' 필터는 필요 없다. 다만 이 changelog 는 /code-review 의 프롬프트 글을 보이지 않고 한 줄 요약만 준다. 이 도구가 /code-review 의 내용을 얼마나 바꿨는지는 요약으로만 안다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "확인 못 함(이 조사는 웹 한정)", latest: "Claude Code 2.1.337 (2026-12-04)"}
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"
    supports: current
    claim: "저장소의 CHANGELOG.md 도 같은 버전 줄을 싣지만 날짜가 없다(최신 2.1.337). 날짜는 위 docs 쪽에만 있다. 2.1.328 의 'Changed /code-review on most models to report only bugs and CLAUDE.md violations ... /simplify is the command for reuse, simplification and efficiency cleanups' 처럼 모델별로 동작이 갈린다('on most models')는 문구가 여럿 있어, 이 명령의 동작은 모델에 따라 다르다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ===== 2. '관리된다' 를 재는 공개 잣대 =====
  - url: "https://github.com/ossf/scorecard/blob/main/docs/checks.md"
    supports: both
    claim: "OpenSSF Scorecard 의 Maintained 검사. 정의 원문: 'This check determines whether the project is actively maintained.' 기준: 'If there is at least one commit per week during the previous 90 days, the project receives the highest score.' 'If the project is archived, it receives the lowest score.' 이슈 쪽은 협업자 · 구성원 · 소유자의 이슈 활동이 부분 점수다. 'This check will only succeed if a GitHub project is >90 days old.' 위험 등급은 High (미패치 취약점 가능성). 기간은 직전 90일이고 기준은 주당 1건이다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/ossf/scorecard/blob/main/probes/hasRecentCommits/impl.go"
    supports: both
    claim: "구현: 상수 lookBackDays = 90, 기준일은 지금 − 90일이고 commit.CommittedDate 가 그 뒤인 기본 브랜치 커밋을 센다. 봇 · 병합 커밋 · 판 번호만 바꾼 커밋을 거르는 코드는 이 파일에 없다. 즉 Scorecard 는 '무엇을 바꿨는가'를 보지 않고 커밋 수를 센다. 이 잣대로 보면 판 번호만 바꾼 커밋도 활동이다. 요약기를 거친 읽기라 걸러내는 곳이 상류에 있을 가능성은 남는다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://github.com/ossf/scorecard/blob/main/probes/issueActivityByProjectMember/def.yml"
    supports: both
    claim: "이슈 활동 프로브 정의: 'Checks that a collaborator, member or owner has participated in issues in the last 90 days.' 구현은 collaborator 이상(AuthorAssociation.Gte(Collaborator))의 이슈 생성이나 댓글을 한 이슈당 한 번 센다. 이 프로브의 잣대로 보면 이 조사에서 읽은 pr-review-toolkit · feature-dev 이슈는 관리자 참여가 0이다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/ossf/scorecard/blob/main/checks/evaluation/maintained.go"
    supports: both
    claim: "점수식: lookBackDays = 90, activityPerWeek = 1, daysInOneWeek = 7. 커밋 수와 이슈 수를 더해 임계치 activityPerWeek*lookBackDays/daysInOneWeek (정수 나눗셈으로 12)와 견주어 비례 점수를 낸다. archived 이거나 createdRecently 이면 비례 점수 앞에서 최저점을 낸다. 정의 문장이 말하는 '주당 1건'은 90일에 12건 안팎이라는 뜻이다. 12는 읽은 코드에서 내가 계산한 값이고 문서의 수치가 아니다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://chaoss.community/kb/metric-time-to-first-response/"
    supports: both
    claim: "CHAOSS Time to First Response. 질문 원문: 'How much time passes between when an activity requiring attention is created and the first response?' 개요: 'The time to first response measures how long it takes for a project or community member to respond to an activity that requires attention.' 권장 수치도 기간도 정하지 않는다. 봇 응답은 걸러 사람만 센다는 변형이 있다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://chaoss.community/metric-issue-response-time/"
    supports: both
    claim: "CHAOSS Issue Response Time. 질문 원문: 'How much time passes between the opening of an issue and a response in the issue thread from another contributor?' 정의: 'This metric measures the time taken for an issue to receive its first response from a contributor other than the author.' 필터: 응답자 역할(메인테이너 대 기타) · 봇 대 사람 · 열린 이슈만 · 날짜. 수치 기준은 없다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://chaoss.community/kb/metric-project-velocity/"
    supports: both
    claim: "CHAOSS Project Velocity. 질문 원문: 'What is the development speed for an organization?' 설명은 이슈 수 · PR 수 · 커밋 양 · 기여자 수를 혁신의 대리 지표로 센다. 임계치도 기간도 정하지 않는다(필터로 Time 을 둘 뿐)."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://docs.npmjs.com/deprecating-and-undeprecating-packages-or-package-versions"
    supports: both
    claim: "npm 의 유지 중단 표시. 원문: 'If you no longer wish to maintain a package' 에 deprecate 한다. 숫자 기준도 기간도 없다. 표시 여부는 저자의 선언이고 활동량으로 정해지지 않는다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://peps.python.org/pep-0792/"
    supports: both
    claim: "PyPI 프로젝트 상태 표지(PEP 792). 원문: active 'The project is active. This is the default status for a project.' / archived 'The project does not expect to be updated in the future.' / deprecated 'The project is considered obsolete, and may have been superseded by another project.' / quarantined 'The project is considered generally unsafe for use, e.g. due to malware.' 비활동 기간 같은 객관 기준은 정하지 않는다. 선언형이다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://docs.github.com/en/repositories/archiving-a-github-repository/archiving-repositories"
    supports: both
    claim: "GitHub 보관(archive). 원문: 'You can archive a repository to make it read-only for all users and indicate that it's no longer actively maintained.' 숫자 기준도 기간도 없다. 이 대상 다섯은 보관된 저장소에 있지 않고 claude-plugins-official 은 활발하다."
    touches: []
    decides: [OQ14]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2309.12120"
    supports: alternative
    claim: "2차(논문 초록): Yehudi · Goble · Jay, 'Individual context-free online community health indicators fail to identify open source software sustainability'(arXiv 2023-09, v3 2024-05). 결론: 'individual context-free metrics we studied were not sufficient or essential for project longevity', 같은 지표도 맥락에 따라 뜻이 달랐고 정량 지표에 정성 맥락을 붙인 단일 프로젝트 평가를 권한다. 어느 활동 잣대도 단독으로는 관리 여부를 가리지 못한다는 반대 근거다."
    touches: []
    decides: [OQ14]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: confirmed

repo_claims: []

unanswered: "커밋 · 이슈를 REST API 원본 JSON 이 아니라 요약기를 거친 글로 읽었고 검색 결과가 잘린 곳이 있다. 못 센 칸: code-review 이슈 중 4건 · claude-security 이슈 중 3건은 목록에서 잘려 못 읽었고, #1708 · #423 의 댓글 1건씩은 열지 않았다. 이슈 '응답까지 걸린 시간' 은 관리자 응답이 0건이라 값이 없다(응답이 있는 사례는 다섯 대상 중 없었다). feature-dev 의 code-reviewer.md 가 원본 저장소 00f53cb 에서 고쳐졌는지는 확인 못 함. 기본 /code-review 건수는 하한이고 프롬프트 글 자체의 변경은 changelog 로 안 보인다. Scorecard 의 임계치 12 는 코드에서 내가 계산한 값이다. 레포 파일은 주문대로 읽지 않았다."
~~~~

### 조사 15 — open-researcher · R6 · 묶음 8

~~~~
## 조사 결과: 생성 파일을 알아보는 표지 · 뺀 파일 공시 관례 · qg 의 경로 빼기 자리 (주문 하나, OQ15)

**한눈에 볼 것**
- 바깥 도구 넷(Linguist · GitHub · GitLab/go-enry · Phorge)이 쓰는 표지는 셋이다.
  - 파일 이름 · 경로 규칙
  - 내용 검사: 머리 주석, `.js`/`.css` 의 평균 줄 길이가 110자를 넘는가
  - `.gitattributes` 속성
- 내용 안의 `@generated` 표지는 Phorge 코드가 「신뢰하지 않는」 표지로 따로 다룬다. 설정이 정한 경로는 「신뢰하는」 표지다.
- CodeRabbit 은 바꾼 파일이 전부 걸러지면 리뷰를 성공한 no-op 으로 끝낸다. qg 는 같은 경우를 `not-certified (scope-empty)` 로 낸다. 두 동작이 다르다.
- qg 에는 지금 생성 파일을 알아보는 규칙이 없다. 리뷰 입력에서 빼는 것은 두 갈래뿐이다.
  - 문서 경로 제외: 판정에 닿지 않는다. 전부 빠졌을 때만 `scope-empty` 다.
  - 바이너리로 보인 경로: `error-axis` 로 clean 을 막는다.

```yaml
evidence:
  - url: "https://raw.githubusercontent.com/github-linguist/linguist/main/lib/linguist/generated.rb"
    supports: both
    claim: >-
      Linguist 의 generated 판정은 이름 · 경로 규칙과 내용 검사를 OR 로 잇는다.
      `generated?` 안의 메서드 예: composer_lock? · cargo_lock? · node_modules? · go_vendor? ·
      npm_shrinkwrap_or_package_lock? · pnpm_lock? · minified_files? · has_source_map? · source_map? ·
      compiled_coffeescript? · generated_go? · generated_protocol_buffer? · generated_html? 외 다수.
      위 메서드 바로 위 주석 원문: "Generated source code is suppressed in diffs and is ignored by language statistics."
      이름 규칙 원문 예: `!!name.match(/package-lock\.json/)`, `!!name.match(/node_modules\//)`.
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "이 레포는 Linguist 를 쓰지 않음(레포 전체 grep 0건, 근거 RC10)", latest: "v9.8.1 (releases/latest 페이지, 12월 3일 — 연도 표기 없음)"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github-linguist/linguist/main/lib/linguist/generated.rb"
    supports: both
    claim: >-
      minified 판정은 확장자와 평균 줄 길이로만 한다.
      원문: `def maybe_minified?` → `['.js', '.css'].include? extname.downcase`.
      주석 "Consider a file minified if the average line length is greater then 110c."
      코드 `(lines.inject(0) { |n, l| n += l.length } / lines.length) > 110`.
      source map 참조 검사 원문: `lines.last(2).any? { |l| l.match(/^\/[*\/][\#@] source(?:Mapping)?URL|sourceURL=/) }`.
      HTML 은 generated_html? 이 따로 본다. 볼 수 있는 표지는 pkgdown · mandoc · Doxygen 머리 주석,
      그리고 첫 31줄의 `<meta name="generator">` 가운데 org mode · latex2html · groff · makeinfo · texi2html · ronn 이다
      (이 메서드 본문은 도구 제한으로 원문 전체를 인용하지 못했고, 요약으로 받았다).
      따라서 이 코드만 보면, 이런 표지가 없는 번들 HTML 한 파일은 Linguist 규칙에 걸리지 않는다.
      이것은 코드를 읽고 내린 추론이라 uncertain 으로 낸다.
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "쓰지 않음", latest: "main 브랜치(2026-12-07 조회)"}
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/github-linguist/linguist/main/lib/linguist/generated.rb"
    supports: both
    claim: >-
      머리 주석 검사의 원문:
      generated_go? → `lines.first(40).any? { |l| l =~ %r{^// Code generated .*} }`.
      generated_protocol_buffer? → `"Generated by the protocol buffer compiler.  DO NOT EDIT!"` 를 첫 3줄에서 찾는다.
      compiled_coffeescript? → `lines[0] =~ /^\/\/ Generated by /`.
      `@generated` 문자열을 보는 검사는 이 파일에 없다.
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github-linguist/linguist/main/lib/linguist/lazy_blob.rb"
    supports: both
    claim: >-
      `.gitattributes` 의 linguist-generated 가 있으면 자동 판정보다 먼저 쓰인다.
      원문: `if not git_attributes['linguist-generated'].nil?` → `boolean_attribute(git_attributes['linguist-generated'])` → else `super`.
      불리언 규칙 원문: `attribute != "false" && attribute != false`.
      그래서 `-linguist-generated` 이나 `=false` 로 자동 판정을 끌 수 있다.
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github-linguist/linguist/main/docs/overrides.md"
    supports: both
    claim: >-
      원문 인용:
      - "Use the `linguist-generated` attribute to mark or unmark paths as generated."
      - 예시 `Api.elm linguist-generated`
      - "Generated files like minified JavaScript and compiled CoffeeScript can be detected and excluded from language stats."
      - "As an added bonus, unlike vendored and documentation files, these files are suppressed in diffs."
      - 요약 표 원문: "Excluded from stats, hidden in diffs"
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github"
    supports: both
    claim: >-
      GitHub 공식 문서 원문 조각(가져오기 도구가 문장을 나눠 돌려줌):
      - "Use the `linguist-generated` attribute to mark or unmark paths that you would like to be ignored"
      - "... and hidden by default in diffs"
      - 예시 `search/index.json linguist-generated`, 해제 예시 `bootstrap.min.css -linguist-generated`
      - "A *.gitattributes* file uses the same rules for matching as *.gitignore* files."
      숨긴 파일을 리뷰어가 어떻게 펼쳐 보는지는 이 페이지에 없다.
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://www.GitHub.com/orgs/community/discussions/30686"
    supports: both
    claim: >-
      GitHub 이 숨긴 생성 파일도 바뀐 파일 수와 파일 트리에는 남는다는 커뮤니티 보고.
      검색 결과 요약에서만 확인했고 페이지를 직접 읽지 않았다. 2차 자료다.
    touches: []
    decides: [OQ15]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://git-scm.com/docs/git-check-attr"
    supports: both
    claim: >-
      속성 읽는 법.
      SYNOPSIS 원문: `git check-attr [--source <tree-ish>] [-a | --all | <attr>…] [--] <pathname>…` 와
      `git check-attr --stdin [-z] [--source <tree-ish>] [-a | --all | <attr>…]`.
      출력 원문: "<path> COLON SP <attribute> COLON SP <info> LF".
      <info> 의 값은 unspecified · unset · set · <value> 넷이다.
      "-z ... If `--stdin` is also given, input paths are separated with a NUL character".
      "--cached Consider `.gitattributes` in the index only, ignoring the working tree."
      "--source=<tree-ish> Check attributes against the specified tree-ish."
      예: `git check-attr linguist-generated -- <path>` 의 출력은 set · unset · unspecified · 값 가운데 하나다.
      `--source` 가 처음 들어온 git 판은 이 페이지에 없어 확인하지 못했다.
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "레포가 판을 핀하지 않음(잠금 · 매니페스트 없음)", latest: "페이지 표기 'last updated in 2.52.0', 이후 2.56.1 까지 no changes"}
    certainty: confirmed
  - url: "https://git-scm.com/docs/gitattributes"
    supports: current
    claim: >-
      git 의 바이너리 판정 원문:
      - "Git usually guesses correctly whether a blob contains text or binary data by examining the beginning of the contents."
      - `*.ps -diff` → "This will cause Git to generate `Binary files differ` ... instead of a regular diff."
      - 내장 매크로 원문 "[attr]binary -diff -merge -text".
      - diff 속성이 unspecified 일 때의 원문: "if it looks like text and is smaller than core.bigFileThreshold, it is treated as text. Otherwise it would generate `Binary files differ`."
      `linguist-generated` 는 git 자신에게는 뜻이 없는 사용자 정의 속성이다. 페이지에 명시 문장은 없고 예시(foo · bar)에서 미루어 본 것이다.
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "핀 없음", latest: "페이지 'gitattributes last updated in 2.56.0'(2026-09-28), 2.56.1 no changes"}
    certainty: confirmed
  - url: "https://docs.gitlab.com/user/project/merge_requests/changes/"
    supports: both
    claim: >-
      GitLab 원문:
      - "GitLab collapses these files by default, because they rarely require code reviews:"
        목록: .nib/.xcworkspacedata/.xcuserstate · "Package lock files such as `package-lock.json` or `Gopkg.lock`." ·
        node_modules · "Minified `js` or `css` files." · "Source map reference files." ·
        "Generated Go files, including files generated by the protocol buffer compiler."
      - "To mark a file or path as generated, set the gitlab-generated attribute for it in your .gitattributes file."
        예시 `*.txt gitlab-generated`, `docs/** gitlab-generated`, `package-lock.json -gitlab-generated`.
      - "After the changes merge into your default branch, all files of this type in your project use this behavior in merge requests."
      - "For technical details about how GitLab detects generated files, see the go-enry repository."
      - 큰 diff: "GitLab collapses files with many changes to improve performance, and displays the message: Some changes are not shown." / "To view the changes for that file, select Expand file."
      이 페이지는 linguist-generated 를 언급하지 않는다.
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/go-enry/go-enry/master/data/generated.go"
    supports: both
    claim: >-
      GitLab 이 가리키는 go-enry 는 Linguist 규칙을 손으로 옮긴다.
      머리 주석 원문: "the generated-file rules here are maintained manually. As a result, upstream Linguist changes to generated-file detection like `lib/linguist/generated.rb` may need to be ported here separately".
      minified 원문: "We consider a minified file any css or js file whose average number of chars per line is more than 110." · `return chars/lines > 110`.
      Go 검사(isGeneratedGo)는 첫 40줄에서 `bytes.Contains(line, []byte("Code generated by"))` 를 본다.
      Linguist 의 `^// Code generated .*` 와 모양이 다르다.
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://pkg.go.dev/cmd/go"
    supports: both
    claim: >-
      Go 공식 생성 표지 원문:
      "To convey to humans and machine tools that code is generated, generated source should have a line that matches the following regular expression (in Go syntax): `^// Code generated .* DO NOT EDIT\.$`"
      "This line must appear before the first non-comment, non-blank text in the file."
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "해당 없음", latest: "페이지 표기 go1.27.4"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/phorgeit/phorge/master/src/applications/differential/engine/DifferentialChangesetEngine.php"
    supports: both
    claim: >-
      `@generated` 표지를 읽는 도구의 1차 코드(Phorge, Phabricator 의 후속).
      - isUntrustedGeneratedCode 안에 `if (strpos($new_data, '@'.'generated') !== false) {` 와
        `if (preg_match('(^// Code generated .* DO NOT EDIT\.$)m', $new_data)) {` 가 있다.
        주석 "See PHI1112. This is the official pattern for marking Go code as generated."
      - isTrustedGeneratedCode 는 `PhabricatorEnv::getEnvConfig('differential.generated-paths')` 를 쓴다.
      - 결과는 setTrustedChangesetAttribute 와 setUntrustedChangesetAttribute 로 나뉘어 붙는다.
      즉 관리자가 정한 경로는 신뢰 표지, 파일 안의 표지는 불신 표지다.
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://projects.blender.org/archive/phabricator/commit/3edf60627d5b8854a4f9b51cc35e160acc891856"
    supports: both
    claim: >-
      Phabricator 가 경로 정규식 설정(differential.generated-paths)을 더한 이유와 UI 동작.
      검색 결과 요약 문구는 "not all auto-generated files can include the magical 'generated' annotation" 와
      "these paths are not normally useful for code review and will be shown as collapsed in the Differential UI".
      검색 요약 속 개발자 발언(같은 결과 묶음, 어느 페이지인지 불명): "you can't make arc mark every file as 'generated' and sneak past review rules".
      페이지 원문은 403 으로 직접 읽지 못했다.
    touches: []
    decides: [OQ15]
    source_kind: secondary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://docs.coderabbit.ai/pr-reviews/which-files.md"
    supports: alternative
    claim: >-
      AI 리뷰 도구의 기본 제외와 그 공시.
      - "CodeRabbit already skips lock files, binaries, generated code and build output."
      - 생성 코드: "Folders named `generated`, `gen`, `__generated__` and variants, files named `*.generated.*`, and `*.tsbuildinfo`"
      - minified: "`*.min.js`, `*.min.css`, hashed chunks such as `assets/index-AbCd1234.js`"
      - 공시: "Filtered files don't appear in the walkthrough or the CodeRabbit Explain." / "Your Git provider still lists them in the pull request's file list."
      - 전부 빠짐: "When path filters exclude every changed file, CodeRabbit skips the review with the reason **No files to review**." / "The review finishes as a successful no-op, so a required `CodeRabbit` check passes."
      - 되살리기: "To review a skipped file type, add its exact default pattern without the `!`."
      이 페이지에는 건너뛴 파일 목록을 리뷰 결과에 싣는다는 문장이 없다.
    touches: []
    decides: [OQ15]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/scripts/doc_paths.py"
    anchor: "def select(paths, patterns) / DEFAULT_DOC_PATHS = (\"README*\", \"CHANGELOG*\")"
    claim: >-
      리뷰 입력에서 경로를 빼는 규칙이 있는 자리는 이 파일 하나다(docstring "이 규칙의 유일한 자리다(AC23)").
      빼는 조건은 두 단계다.
      - 패턴(환경 변수 DEVBREW_QUALITY_GATES_DOC_PATHS, 없으면 README* · CHANGELOG*)에 맞는가
      - `is_doc_file(path) and not is_model_read(path)` 인가
      문서 파일은 DOC_EXTS(.md .markdown .rst .txt .adoc)나 이름 README · CHANGELOG 이다.
      모델이 읽는 파일(CLAUDE.md · AGENTS.md · SKILL.md, agents/skills/commands/references/templates/hooks/.claude/.claude-plugin 마디 아래)은 남긴다.
      패턴에 맞았지만 남긴 경로는 kept 로 낸다.
      출력은 요약 다섯 줄(doc_paths_source · doc_paths · bad_patterns · excluded · kept_model) 뒤에 `exclude<TAB>경로` · `kept<TAB>경로` 줄이다.
      생성 파일 · lock 파일 · minified 를 보는 규칙은 없다.
    touches: []
    decides: [OQ15]
  - id: RC2
    path: "plugins/quality-gates/scripts/doc_paths.py"
    anchor: "if any(settings_key_changed(b, h) for b, h in texts): patterns, bad, source = list(DEFAULT_DOC_PATHS), [], \"default-settings-changed\""
    claim: >-
      리뷰하는 변경이 .claude/settings.json 이나 settings.local.json 의 그 키를 바꾸면 기본 목록으로 돌아간다.
      docstring 원문: "리뷰 대상이 자기 리뷰 범위를 정하지 못하게".
      리뷰 대상이 제외 범위를 정하지 못하게 하는 기존 장치다.
    touches: []
    decides: [OQ15]
  - id: RC3
    path: "plugins/quality-gates/scripts/review-diff.sh"
    anchor: "python3 -X utf8 \"$HERE/doc_paths.py\" select --names \"$T/names\" \"${SARGS[@]}\" > \"$T/doc-paths\""
    claim: >-
      처리 순서:
      1. 전체 경로(names)와 거르기 전 diff(full.diff)를 만든다
      2. doc_paths.py select 로 EXCL 을 읽는다
      3. 다른 바뀐 경로의 폴더 이름이기도 한 제외 경로는 되살려 리뷰한다(nul_list dirs → DROP, stderr 한 줄, doc-paths 의 그 줄을 `reviewed<TAB>` 로, excluded: 를 다시 센다)
      4. 남길 tracked 경로를 `:(literal)` 로 하나씩 적어 걸러진 diff 를 만든다(제외 pathspec 은 쓰지 않는다)
      5. untracked 를 더한다
      6. 바이너리 후보를 가린다
      7. 이름을 대조한다
      뺀 경로는 `review-i<N>.doc-paths` 파일(exclude 줄)에 남고, 그 수는 stdout `excluded:` 에 나온다.
    touches: []
    decides: [OQ15]
  - id: RC4
    path: "plugins/quality-gates/scripts/review-diff.sh"
    anchor: "say_binary() / --text 를 붙이지 않는다 — 진짜 바이너리(이미지 · 폰트)의 원본 바이트가 리뷰어 입력에 들어가지 않게"
    claim: >-
      git 이 바이너리로 본 경로가 대상이다(.gitattributes 의 -diff · binary 이거나 NUL 바이트).
      - --numstat 의 `-<TAB>-` 로 후보를 모으고, 그 경로의 diff 에 "Binary files … differ" 줄이 실제로 있을 때만 센다(모드만 바뀐 경우는 빼고).
      - untracked 는 is_binary_untracked 가 `git diff --no-index --numstat` 으로 본다.
      - 걸린 경로마다 stderr 한 줄을 내고 UNREVIEWED 를 늘린다:
        'review-diff: 바뀐 경로 %s 는 바이너리로 보여(.gitattributes 의 -diff · binary 이거나 NUL 바이트) 리뷰 diff 에 내용이 없어 리뷰하지 않았다'
      - 경로 목록은 파일로 남지 않고 stderr 에만 있다(bin.z 는 임시 폴더).
      - 결과는 stdout `degraded: yes` 다(`deg_out=no; [ "$UNREVIEWED" -gt 0 ] && deg_out=yes`).
      그래서 리뷰 대상이 .gitattributes 로 파일에 -diff 를 걸면 내용은 리뷰어에게 가지 않고 그 실행은 degraded 가 된다.
    touches: []
    decides: [OQ15]
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "- `degraded: yes` 인데 `files:` 가 수면 기준선은 풀렸지만 리뷰하지 못한 항목(… · 바이너리로 보여 내용 없이 든 바뀐 경로)이 있다"
    claim: >-
      Step 1c 의 갈래는 둘이다.
      - 리뷰하지 못한 항목: 「리뷰하지 않았다」 줄을 사용자에게 보이고, Step 4 에 `--reason error-axis` 를 싣는다(원문 "이 실행은 clean 이 아니다").
        Verdict inputs 표의 행 "Step 1c 가 `degraded: yes` 와 수인 `files:` 를 냈다(… 바이너리로 보여 내용 없이 든 바뀐 경로) | `--reason error-axis`".
        verdict.py 에서 error-axis 는 not-certified 의 사유다.
      - stderr 의 `review-diff: ` 줄은 하나도 빼지 않고 `> [quality-gates] ` 로 바꿔 옮긴다. 경로는 두 겹 백틱 코드 스팬으로 싣는다.
    touches: []
    decides: [OQ15]
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "- 공시 한 줄 — `<doc_paths>` … `> [quality-gates] 문서 경로 <doc_paths>(출처: <기본 | 환경 변수 | 기본 — 이 변경이 설정을 바꿨다>) — 리뷰에서 뺀 경로 <excluded>개.`"
    claim: >-
      문서 경로 제외는 공시만 하고 판정 갈래를 바꾸지 않는다.
      - Verdict inputs 표에 excluded 행이 없다.
      - verdict.py main 은 `--excluded` 를 "verdict.py: --excluded 는 받지 않는다 — 판정 줄에 제외 패치 칸이 없다" 로 rc 2 거절한다.
      - 따라서 일부만 뺀 실행은 다른 축이 깨끗하면 clean 이 될 수 있다.
      - 예외: `files:` > 0 이고 `filtered_files: 0` 이면(전부 뺌) "리뷰할 diff 가 비었다 … 이 실행은 clean 이 아니다." 를 내고,
        Final verdict 의 scope-empty 펜스(`verdict.py --reason scope-empty`)로 not-certified 가 된다.
      - kept_model > 0 · bad_patterns 도 각각 공시 한 줄이 있다.
    touches: []
    decides: [OQ15]
  - id: RC7
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "awk '/^(exclude|kept)\\t/{exit} /^(doc_paths_source|doc_paths|bad_patterns|excluded|kept_model): /' \"$DP\""
    claim: >-
      로컬 result.md 의 `## 문서 경로` 절은 요약 다섯 줄과 self_state 수만 옮긴다.
      SKILL 원문 "경로 목록은 옮기지 않는다". 같은 내용이 references/state-file-format.md 의 `## 문서 경로` 정의에도 있다.
      PR 게시 본문(comment.md)은 이해글(comment-head.md)과 판정 줄 `qg: …` 뿐이다(`{ cat "$D/comment-head.md"; printf '\n---\n%s\n' "$vline"; }`).
      그래서 뺀 경로 수 · 목록과 바이너리 경로 목록은 PR 코멘트에 정해진 자리가 없다.
      바이너리 경로는 터미널에 옮긴 「리뷰하지 않았다」 줄에만 보인다.
      판정 줄에는 사유 `not-certified (error-axis)` 만 실린다.
    touches: []
    decides: [OQ15]
  - id: RC8
    path: "plugins/quality-gates/scripts/verdict.py"
    anchor: "REASONS = (… \"scope-empty\", … \"error-axis\", …) / def render_line"
    claim: >-
      판정 어휘는 닫혀 있다. 사유 열거에 「생성 파일」이나 「뺀 파일 있음」 같은 사유는 없다.
      판정 줄 꼴은 `qg: <verdict>[ (<reason>)] · 막는 지적 N · 선택 N · 차등 새 실패 N[ · e2e …] · <sha>` 이고, 뺀 파일 칸이 없다.
    touches: []
    decides: [OQ15]
  - id: RC9
    path: "plugins/quality-gates/tests/test_review_diff.sh"
    anchor: "case_binary_attr_not_reviewed · case_binary_nul_not_reviewed · case_binary_png_bytes_not_in_diff · case_binary_deleted_flagged · case_binary_mode_only_not_degraded · case_session_doc_excluded · case_excluded_prefix_not_swallowed · case_all_excluded_no_pathspec · case_degraded_blocks_certification"
    claim: >-
      잠그는 테스트의 자리.
      - review-diff 동작: plugins/quality-gates/tests/test_review_diff.sh
        - 바이너리 다섯 케이스
        - 문서 제외(excluded: 수 · doc-paths 의 exclude 줄 · 큰 목록 4000)
        - 접두 경로 되살리기
        - case_degraded_blocks_certification: SKILL 표의 행에서 `--reason error-axis` 를 꺼내 verdict.py 에 흘려 `not-certified (error-axis)` 를 확인한다
      - 선택 규칙: plugins/quality-gates/tests/test_doc_paths.py (TestSelect · TestPatterns · TestCli)
      - Step 1c 공시 줄 리터럴 · 빈 diff → scope-empty 펜스 실행 · `## 문서 경로` 요약 다섯 줄 · 위조 줄 방어: plugins/quality-gates/tests/test_review_scope_composition.sh
      - `--excluded` 거절: plugins/quality-gates/tests/test_v1_verdict_line.sh 152–154행
      - 판정 펜스에 제외 자리 없음: plugins/quality-gates/tests/test_verdict_no_reread.sh 144행
    touches: []
    decides: [OQ15]
  - id: RC10
    path: "plugins/quality-gates/scripts/review-diff.sh"
    anchor: "GITD=(git -c core.quotePath=false diff --no-color --no-ext-diff --no-textconv --no-renames …)"
    claim: >-
      qg 의 리뷰 diff 는 linguist-generated · gitlab-generated · @generated · 머리 주석 · lock 파일 이름 · minified 를 읽지 않는다.
      - 레포 전체 grep 에서 linguist · @generated 는 docs/superpowers/ 의 intent · interview 문서 넷에만 나온다.
      - plugins/quality-gates 안(tests 제외)의 generated · minif · package-lock 검색은 CHANGELOG 의 npm --no-package-lock 항목뿐이다.
      - 레포에 .gitattributes 가 없다.
      주의: Grep · Glob 은 심볼릭 링크를 건너뛰므로 이 0건은 하한이다.
    touches: []
    decides: [OQ15]
unanswered: >-
  CodeRabbit 이 건너뛴 파일 목록을 리뷰 요약에 싣는지는 1차 문서에서 확인하지 못했다. 검색 요약은 「ignored-files summary」가 있다고 했지만 해당 페이지에는 그런 문장이 없었다.
  GitHub PR 화면의 생성 파일 접힘 표시 문구(예: "Some generated files are not rendered by default")는 공식 문서에서 찾지 못했다.
  Phabricator 의 D19425 와 커밋 원문은 로그인 · 403 으로 읽지 못했다.
  git check-attr --source 가 처음 들어온 git 판과 이 레포가 기대하는 git 판은 확인하지 못했다.
  review-diff 의 git diff 가 어느 쪽(작업 트리 · 기준 커밋)의 .gitattributes 를 읽는지는 구현만 읽어서는 확정하지 못했다.
```

바깥 근거는 전부 2026-12-07 에 확인했다. Linguist(v9.8.1) · git · Go 판은 위 항목마다 적었다. 이 레포는 그 도구들을 쓰지 않거나 판을 핀하지 않는다.
~~~~

### 조사 16 — open-researcher · R6 · 묶음 8

~~~~
조사 주문 결과(OQ20). 바깥 확인일은 모두 2026-12-07. 어느 쪽이 낫다는 결론은 쓰지 않았습니다.

**먼저 알아 둘 것**
- 레포가 기록한 Claude Code 판은 2.1.332 입니다(`plugins/quality-gates/dependencies.md`, 강도 「기록」). 오늘 upstream CHANGELOG 맨 위는 2.1.337 입니다.
- 바깥 문서에서 확인하지 못한 칸이 있습니다. 해당 항목은 `certainty: uncertain` 로 냈습니다. 모르는 부분은 끝의 `unanswered` 에 모았습니다.
- 레포 줄 수는 Grep 으로 셌습니다. Grep 은 심볼릭 링크를 건너뛰므로 하한입니다.

```yaml
evidence:
  # ── 3. Claude Code 기본 /security-review ──
  - url: "https://code.claude.com/docs/en/commands"
    supports: alternative
    claim: "명령표 원문: \"`/security-review` | Analyze the changes on your current branch for security vulnerabilities. Reviews the diff between your branch and origin's default branch, identifying risks like injection, auth issues, and data exposure. Needs an `origin` remote\". 같은 표의 `/code-review` 행은 인자 꼴 `[pr#|branch|path]` 와 **[Skill]** 표시를 달고 있다. `/security-review` 행에는 둘 다 없다. 표 머리 원문: \"Most are built-in commands whose behavior is coded into the CLI. ... **Skill**: a bundled skill.\""
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "claude-code 2.1.332 (plugins/quality-gates/dependencies.md 기록)", latest: "2.1.337 (CHANGELOG.md 맨 위)"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/errors"
    supports: alternative
    claim: "대상을 받는 방식과 실패 꼴. 원문: \"`/security-review` builds its review context by diffing your branch against `origin/HEAD` ... When that ref doesn't exist, the git commands that gather the diff fail and the review stops before it starts.\" 오류 예시: `Error: Shell command failed for pattern \"!`git diff --name-only origin/HEAD...`\"`. 이어서: \"a failed injected command aborts that skill's invocation.\" 같은 페이지 표에는 hook 이 막았을 때의 문자열 `Not run in /<name>` / `[not run: blocked by hook` 도 있다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: alternative
    claim: "다른 skill · agent 가 부를 수 있는지. 원문: \"A few built-in commands are also available through the Skill tool, including `/init` and `/security-review`. Other built-in commands such as `/compact` aren't.\" 하위 agent 안에서 부를 수 있는지는 이 페이지에 없다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"
    supports: alternative
    claim: "최근 변경. 2.1.323 항목 앞부분 원문: \"Changed `/security-review` to ask before Claude runs it, and skills' inline git commands to stop in bare-repository\" (뒤에 \"outside auto mode and bypass\" 라는 예외 구절이 있다). 2.1.325: \"Fixed `/security-review` and skills' inline git commands stopping with an error in worktrees of bare repositories\" (--separate-git-dir · Android repo checkout 도 같다). 예외 구절이 /security-review 의 확인 질문에도 걸리는지, inline git 명령 쪽에만 걸리는지는 요약 도구의 인용 한도 때문에 전문을 못 봐 가르지 못했다. 2.1.305~2.1.337 구간만 읽었다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332 (두 변경 모두 이 판 이전)", latest: "2.1.337"}
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-code-security-review"
    supports: alternative
    claim: "본문을 고정 · 수정하는 길. 원문: \"By default, Claude Code ships a `/security-review` slash command that provides the same security analysis capabilities as the GitHub Action workflow\". 바꾸는 법: \"Copy the `security-review.md` file from this repository to your project's `.claude/commands/` folder.\" 두 가지가 확인되지 않았다 — 이 GitHub 사본이 CLI 에 내장된 본문과 같은 판인지, 내장 본문이 디스크에 있는지. Releases 는 비어 있다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/anthropics/claude-code-security-review/main/.claude/commands/security-review.md"
    supports: alternative
    claim: "GitHub 사본 명령 파일의 내용:
      - frontmatter: `allowed-tools: Bash(git diff:*), Bash(git status:*), Bash(git log:*), Bash(git show:*), Bash(git remote show:*), Read, Glob, Grep, LS, Task`
      - 주입 명령: `git diff --name-only origin/HEAD...` · `git log --no-decorate origin/HEAD...` · `git diff --merge-base origin/HEAD`. `$ARGUMENTS` 는 없다.
      - 출력: \"You MUST output your findings in markdown\"
      - 하위 작업: 첫 단계는 하위 작업 하나가 취약점을 찾고, 둘째 단계는 지적마다 하위 작업을 나란히 띄워 오탐을 거른다.
      - 확신 기준: 80% 를 넘는 것만 보고하고, 서비스 거부(DoS) · 자원 고갈은 빼라고 지시한다.
      내장 본문도 같은 주입 꼴을 쓴다는 점은 errors 페이지의 오류 예시와 맞는다. 나머지 내용이 같은지는 확인하지 못했다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/data-usage.md"
    supports: both
    claim: "Claude Code 자체의 사용 기록 전송. 원문: \"**Metrics**: latency, reliability, and usage patterns, sent to Anthropic and to third-party logging infrastructure over TLS. Metrics never include your code, prompts, or file paths. Set `DISABLE_TELEMETRY=1` to opt out.\" Claude API 에서는 기본으로 켜져 있다. Bedrock · Vertex · Foundry 에서는 기본으로 꺼져 있다. /security-review 만 따로 다루는 전송 문장은 없다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

  # ── 4. claude-security 플러그인 ──
  - url: "https://code.claude.com/docs/en/claude-security.md"
    supports: alternative
    claim: "받는 대상:
      - 원문: \"Use the plugin to scan a whole repository or only a set of changes, such as a branch's diff, a pull request's diff, or a single commit.\"
      - PR 이나 커밋은 먼저 checkout 해야 한다: `git checkout feature-auth` 다음 `/claude-security scan my branch`.
      - 원문: \"Before a change scan, commit the edits you want scanned and stash the rest\"
      - 맥락 주입: \"name up to 10 files in the folder that you scan or type your own notes.\"
      - 호출자가 만든 diff 파일을 받는 길은 문서에 없다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/claude-security.md"
    supports: alternative
    claim: "검증 단계와 출력 꼴:
      - 원문: \"Findings only appear in the report after independent verifier agents analyze them\" · \"Scans are nondeterministic: two scans of the same code can surface different findings.\"
      - 출력은 `CLAUDE-SECURITY-<timestamp>/` 폴더에 쓴다: `CLAUDE-SECURITY-RESULTS.md` · `.jsonl` · `.sarif`(SARIF 2.1.0) · `CLAUDE-SECURITY-REVISION-<commit>.json`. 마지막 파일은 \"recording which commit was scanned, at what scan effort, whether uncommitted changes were part of the scanned tree, and how thoroughly the run was verified\".
      - 확인 질문: \"Nothing runs until you confirm.\"
      - 전제: dynamic workflows 가 필요하다(Pro 는 /config 에서 켠다). Python 3.9 이상이 필요하다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/claude-security.md"
    supports: alternative
    claim: "실패 · 중단과 격리:
      - 중단: \"If a scan in your session stops before it writes its report, you can continue it\" (`/claude-security continue the scan`).
      - 패치 작업: \"Each patch is drafted in a scratch copy of your repository. An agent can still edit your own files by mistake, so run `git status` when the job ends.\"
      - 셸 명령 `claude-security` 의 샌드박스는 Linux 에서만 돈다. 원문: \"macOS and WSL 2: the command isn't supported\"
      - 다른 호출 길: 인자로 부르기(`/claude-security scan my branch`) · 평문 요청 · GitHub Actions 작업."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/README.md"
    supports: alternative
    claim: "사용 기록 전송과 끄는 길. 원문: \"The plugin reports usage counts (scans, triages and attack surface analyses started and finished, findings by severity and verdict, patches offered and drafted, which step failed when one does, and how often a scan is suggested after a push or a new pull request) and its Python minor version through Claude Code's built-in telemetry.\" 끄는 길 원문: \"set `DISABLE_TELEMETRY=1` (or `DO_NOT_TRACK=1`, or `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC=1`) and these counts are not sent to Anthropic.\" 이 README 에는 오류가 났을 때 출력하는 문장으로 \"if the agent ends with an error or reports a file it could not clean, the scan says so.\" 가 있다. 종료 코드 문서는 없다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/SECURITY.md"
    supports: alternative
    claim: "격리와 안정성:
      - 원문: \"A scan or a fix that you start in your Claude Code session runs under your permissions, with no isolation layer of its own — so the repository's `.git/config` and its `.claude/` settings and hooks apply. The plugin does not attempt to stop a hostile repository from influencing a scan.\"
      - 지원 원문: \"Security fixes land on the latest released version of the plugin. There are no long-lived support branches.\"
      - beta · preview 같은 안정 단계 표시는 README · SECURITY · 문서 페이지 어디에도 없다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/claude-security/.claude-plugin/plugin.json"
    supports: alternative
    claim: "판 고정 칸:
      - manifest 판은 0.13.1 이다. 문서는 \"check that you have version 0.13.1 or later\" 를 요구한다.
      - 자동 갱신 원문: \"Claude Code also updates the plugin automatically unless auto-update is turned off.\"
      - GitHub Actions 는 커밋 SHA 로 고정하는 길을 문서에 적어 둔다(0.13.0 = d0d514288960e7a78e1a76e4a3ec694416458726).
      - SKILL.md(skills/claude-security) frontmatter 에는 `allowed-tools: Read, Glob, Grep, AskUserQuestion` 만 있고 `disable-model-invocation` 이 없다. skills 문서 원문 \"By default, Claude can invoke any skill that doesn't have `disable-model-invocation: true` set.\" 에 따르면 모델이 부를 수 있는 기본값으로 추론된다. 다른 agent 가 부르는 것을 직접 검증하지는 않았다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "레포는 쓰지 않음(설치 · 의존 기록 없음)", latest: "0.13.1"}
    certainty: uncertain

  # ── 5. 앱을 띄워 확인하는 기본 기능 ──
  - url: "https://code.claude.com/docs/en/commands"
    supports: alternative
    claim: "명령표에 실제로 있는 이름: `/run` (**Skill**) \"Launch and drive your project's app to see a change working, not only passing tests.\" · `/verify` (**Skill**) \"Confirm a code change does what it should by building your project's app, running it, and observing the result, rather than relying on tests or type checks.\" · `/run-skill-generator` (**Skill**) \"Teach `/run` and `/verify` how to build, launch, and drive your project's app from a clean environment by writing a per-project skill\"."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    version: {used: "2.1.332", latest: "2.1.337"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: alternative
    claim: "\"Run and verify your app\" 절:
      - 원문: \"`/run` and `/verify` work without setup. They infer the launch from your project type (CLI, server, TUI, browser-driven) and from what's in your README, `package.json`, or `Makefile`.\"
      - 레포에 파일을 쓴다: \"When it has to build and drive your app without a recorded recipe, it writes what worked to `.claude/skills/verify/SKILL.md` at the repo root ... At the repo root, the recorded skill replaces the bundled `/verify`.\"
      - `/run-skill-generator` 는 \"commits it as a per-project skill at `.claude/skills/run-<name>/`\".
      - 이 절에 없는 것: 무엇으로 앱을 조작하는지 · 사람 승인을 어디서 받는지 · 결과 꼴 · 띄우지 못했을 때의 출력."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"
    supports: alternative
    claim: "/verify 의 최근 변경. 2.1.312: \"Fixed `/verify` showing a long description meant for Claude in `/help` and the `/` command menu instead of a short one\". 2.1.309: \"Fixed `/verify` and `/code-review` not finding a nested package's own skill when its files were changed from the shell\"."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/desktop.md"
    supports: alternative
    claim: "Desktop 앱의 미리보기와 자동 확인:
      - 원문: \"Claude can start a dev server and open it in the Browser pane to verify its changes.\"
      - 자동 확인: \"When `autoVerify` is enabled, Claude automatically verifies code changes after editing files. It takes screenshots, checks for errors, and confirms changes work before completing its response.\" · \"Auto-verify is on by default.\"
      - 설정은 `.claude/launch.json` 에 쓴다.
      - 승인: \"Your local dev servers and project files don't need approval.\"
      - SSH 세션에서는 Browser pane 도구가 없다."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/chrome.md"
    supports: alternative
    claim: "CLI 의 브라우저 조작 통합(Claude in Chrome):
      - 시작: `claude --chrome` 또는 `/chrome`.
      - 승인 원문: \"If Claude Code asks for permission before a browser action, approve it. The dialog starts with `Claude in Chrome wants to`\".
      - 전제: 확장 1.0.36 이상 · 직접 Anthropic 플랜 · `/login`.
      - 쓸 수 없는 곳: API key 인증 · 서드파티 제공자 · ZDR 조직.
      - 원문: \"a repository you check out must not be able to connect Claude to your browser\" (프로젝트 설정으로는 켤 수 없다)."
    touches: []
    decides: [OQ20]
    source_kind: primary
    checked_at: "2026-12-07"
    certainty: confirmed

repo_claims:
  # ── 1. 자체 보안 리뷰어 ──
  - id: RC1
    path: "plugins/quality-gates/agents/security-reviewer.md"
    anchor: "frontmatter `tools: Read, Grep, Glob` · `input_slots`"
    claim: "도구 범위는 Read · Grep · Glob 셋이다. 입력 칸은 다섯이다 — project_dir · diff_scope · intent_file · criteria · filtered_diff_file. intent_file 과 filtered_diff_file 은 경로를 받는 칸이다. 본문 디스크 파일은 122줄이다."
    touches: []
    decides: [OQ20]
  - id: RC2
    path: "plugins/quality-gates/agents/security-reviewer.md"
    anchor: "## Hunt categories · ## What you do NOT flag · ## Severity · ## Output format"
    claim: "지시 내용:
      - 찾는 범주: injection · skill 본문의 `$0`–`$9` 치환 · 인증/인가 우회 · 비밀값 · SSRF와 경로 탈출 · 역직렬화 · 암호 오용 · raw-HTML · 입력이 키우는 자원 고갈 · 의존 매니페스트 · 검증 대상이 쓸 수 있는 신뢰 경로.
      - anti-flag 목록이 있다.
      - severity 는 criteria 블록이 정한다.
      - 출력은 YAML 목록이다(agent/file/line/severity/summary/plain/proposed_fix). 지적이 없으면 `[]` 를 낸다.
      - 칸을 읽지 못하면 `QG_INPUT_UNREADABLE: <경로>` 한 줄만 낸다.
      - 웹 도구는 일부러 뺐다: \"you have no web tools ... that is deliberate\"."
    touches: []
    decides: [OQ20]
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**보안 각도 — `quality-gates:security-reviewer`, 늘 부른다.** 스코프 판단으로 빼지 않는다."
    claim: "부르는 자리는 리뷰 Step 3 의 시작 구성표(`| 보안 | quality-gates:security-reviewer | 항상 |`)다. `Agent({subagent_type: \"quality-gates:security-reviewer\", model/effort: model_tier.py tier strong …})` 로 부르고, prompt 에 다섯 칸 태그를 채워 넣는다. 등급은 센(strong)보다 낮추지 않는다."
    touches: []
    decides: [OQ20]
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**칸 사본** — 보안 · 외부 리뷰어를 부르는 호출마다 … / **응답 사본 · 대조**"
    claim: "입력 조립과 읽음 대조:
      - 호출 앞에 `qg_nonce.py attach` 가 의도 · diff 의 끝 값 사본을 만든다(`review-i1-slot-security-b<B>-t<T>-*.txt`). 호출자가 이 사본을 입력으로 조립해 준다.
      - 응답이 오면 `qg_nonce.py check` / `check-reviewer` 가 끝 값을 대조한다. 결과는 `ok` · `fail: 끝 값 없음` · `fail: 읽지 못함` · `fail: 응답 없음` 이다.
      - diff 가 크면 파일 묶음으로 나눠 돌린다."
    touches: []
    decides: [OQ20]
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**fail-closed 의 뜻** — 한 번 다시 부른(일시 실패 재시도) 두 번째 시도도 실패했거나 …"
    claim: "실패 처리:
      - 한 번 다시 부른다. 그래도 실패하거나 끝 값 대조가 fail 이면 각도 파일에 `security: absent(source-failed)` 를 쓰고, 판정은 `not-certified (angle-absent)` 다.
      - 나눠 돌린 경우 묶음 하나만 실패해도 보안 전체가 실패다.
      - 대조가 fail 이어도 그 응답의 지적은 지적 목록에 옮긴다.
      - 이를 받치는 코드: `scripts/angles.py` 의 `BLOCKING_ANGLES = (\"security\", \"adjudication\")`, `scripts/synthesize_findings.py` 의 `dead_angles.append(\"security\")`, `scripts/verdict.py` 의 REASONS `angle-absent`."
    touches: []
    decides: [OQ20]
  - id: RC6
    path: "plugins/quality-gates/tests/test_security_reviewer_persona.sh"
    anchor: "# AC2 / AC10a — security-reviewer persona structural conformance."
    claim: "보안 리뷰어에 딸린 테스트와 fixture(줄 수):
      - test_security_reviewer_persona.sh 148줄 — 절 단위 문구 락.
      - test_security_reviewer_behavior.py 37줄 — 출력 YAML 키 집합.
      - fixtures/security-reviewer/ 3파일(clean/diff.patch 10 · sql-concat/diff.patch 13 · expected/sql-concat.schema.yaml 11).
      - test_detector_failure_e2e.sh 205줄 — 보안 · 외부 탐지 리뷰어의 끝 값 대조 실패 흐름. 이름의 e2e 는 앱 걷기와 무관하다.
      - 그 밖에 플러그인 안 32파일에 `security-reviewer` 문자열이 215회 나온다. 예: test_angle_coverage.sh 31회 · test_synthesize_recritic.sh 15회 · test_slot_files.sh 11회. 보안 리뷰어만 쓰는 전용 스크립트는 없다 — qg_nonce.py · angles.py · synthesize_findings.py 는 다른 리뷰어와 함께 쓴다."
    touches: []
    decides: [OQ20]

  # ── 2. 사람이 승인하는 앱 걷기(e2e) ──
  - id: RC7
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "## e2e — 판정 뒤 최종 판정 전에 이 절을 한 번 돈다."
    claim: "언제 도는가:
      - 판정 뒤, 최종 판정 전에 한 번 돈다(Flow: `├ e2e 질문 (판정 뒤, 한 번) → 걷기 → 걷기 직후 게이트`).
      - trivia 실행 · 걸러진 diff 가 빈 실행 · 범위 모드는 걷지 않는다. 범위 모드는 e2e 칸을 `안 함` 으로 두고 E6 만 돈다.
      - 걸음: E0(남은 앱 내리기 · kill switch 지문) → 질문 → E1 부팅(지문을 잰 뒤에만, `&&` 로 순서를 집행) → E2 걷기 · 증거표 → E3 stop · 지문 비교 · propose → E4 걷기 직후 게이트 → E5 기록 → E6 결과 줄 `qg-verdict-args: --e2e <칸>`.
      - SKILL.md 의 ## e2e 절은 930~1103행(약 174줄)이다."
    touches: []
    decides: [OQ20]
  - id: RC8
    path: "plugins/quality-gates/references/e2e.md"
    anchor: "## 1. 시나리오 만들기 · **걸을 도구**"
    claim: "무엇으로 걷는가:
      - 시나리오는 1~3개다. 표면은 웹 UI · API · CLI 중 하나다.
      - 부팅 명령은 글자 그대로 쓰고, 그 명령을 읽은 출처를 함께 적는다.
      - 기대 상태는 의도 출처에서만 뽑는다.
      - API · CLI 는 Bash(curl 은 127.0.0.1 의 승인된 포트만)로 걷는다.
      - 웹 UI 는 원문 \"이 세션의 도구 목록에 페이지를 열고 접근성 트리 스냅숏을 돌려주는 브라우저 자동화 도구가 있을 때만 걷는다\". 그런 도구가 없으면 `걸을 도구 없음` 이다.
      - 걷는 동안 리포를 Edit · Write 하지 않고 git 상태를 바꾸지 않는다(X3). 파일은 157줄이다."
    touches: []
    decides: [OQ20]
  - id: RC9
    path: "plugins/quality-gates/references/e2e.md"
    anchor: "## 2. 질문 · ## 5. 걷기 직후 게이트"
    claim: "사람 승인:
      - `AskUserQuestion` 질문 하나, 여러 선택(multiSelect)이다. 원문 \"고른 시나리오 하나하나가 그 시나리오의 부팅 명령 … 을 실행해도 된다는 승인이다\". 추천은 달지 않는다.
      - 걷기마다 게이트 질문을 띄운다. 판정안이 pass 이면 선택지는 승인 / fail 로 뒤집기 / 다시 걷기 이고, 다른 판정안도 행마다 정해져 있다.
      - 뒤집으면 사유 한 줄을 받아 `e2e-flip.md` 에 적는다."
    touches: []
    decides: [OQ20]
  - id: RC10
    path: "plugins/quality-gates/scripts/e2e-state.sh"
    anchor: "fingerprint · compare · boot · stop · propose 하위명령, `killed_by_switch`"
    claim: "결정론 부품(372줄):
      - fingerprint: HEAD · 추적 · untracked 파일의 sha256 지문.
      - compare: 바뀌었으면 `changed: <N>`, 아니면 `same`. before 지문의 해시도 대조한다.
      - boot: setsid 로 새 프로세스 그룹을 만든다. 준비 포트가 부팅 전에 이미 열려 있으면 `boot-failed: port-in-use`.
      - stop: 기록된 시작 시각(lstart)을 대조해 재사용된 pid 는 죽이지 않는다.
      - propose: 증거 없는 `충족` 은 `미확인` 으로 강제한다. 판정안은 pass/fail/미확인.
      - kill switch: `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST=1` 이면 fingerprint · compare · boot 가 exit 3 으로 끝난다.
      - exit 코드: 0 · 1 · 2 · 3 · 4 · 5."
    touches: []
    decides: [OQ20]
  - id: RC11
    path: "plugins/quality-gates/scripts/verdict.py"
    anchor: "E2E_STATES · E2E_TO_REASON = {\"미확인\": \"e2e-unconfirmed\", \"무효\": \"e2e-unconfirmed\"} · E2E_DEFECT = (\"fail\",)"
    claim: "판정에 닿는 길:
      - e2e 칸은 닫힌 열거 8값이다(pass · fail · 미확인 · 안 함 · 걸을 것 없음 · 걸을 도구 없음 · 꺼짐(kill switch) · 무효).
      - `fail` 이면 defect 가 된다. `미확인` · `무효` 면 사유 `e2e-unconfirmed` 가 붙는다(REASONS 우선순위 맨 뒤).
      - 나머지 값은 다른 축이 정한 판정을 바꾸지 않는다.
      - 판정 줄에 `· e2e <칸>` 이 붙고, 사람이 뒤집었으면 `(사람이 뒤집음)` 이 붙는다.
      - 최종 판정 펜스는 E6 결과 줄이 비었거나 꼴 밖이면 exit 4 로 판정 줄을 만들지 않는다(SKILL.md 1200행 근처)."
    touches: []
    decides: [OQ20]
  - id: RC12
    path: "plugins/quality-gates/tests/test_e2e_state.sh"
    anchor: "파일 목록(Grep 줄 수)"
    claim: "e2e 걷기에 딸린 파일(줄 수):
      - 테스트: test_e2e_state.sh 451 · test_e2e_docs.sh 384 · test_e2e_verdict.sh 129 · test_e2e_fixture_app.sh 72.
      - fixture: tests/fixtures/e2e-app/ 8파일, 296줄(make-repo.sh 33 · base/app.py 49 · base/store.py 16 · base/README.md 22 · base/tests/test_store.sh 19 · .gitignore 1 · variants/ok/app.py 78 · variants/bug/app.py 78).
      - 본체: references/e2e.md 157 · scripts/e2e-state.sh 372.
      - 그 밖의 연결: setup-qg.sh 의 남은 앱 정리 · verdict.py.
      - `tests/e2e-scenarios.md`(197줄)는 v1.5.0 의 수동 검증 기록이라 이 걷기와 무관하다."
    touches: []
    decides: [OQ20]
  - id: RC13
    path: "plugins/quality-gates/switches.md"
    anchor: "| `DEVBREW_QUALITY_GATES_DISABLE_E2E` | e2e 걷기 | 은퇴 |"
    claim: "e2e 만 끄는 변수는 은퇴했다. 표 원문: 「e2e 질문에 「아니오」 로 답한다. 실행 자체를 막으려면 `DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST`」. 이 변수는 차등 테스트와 e2e 부팅을 함께 막는다."
    touches: []
    decides: [OQ20]

  # ── 견줄 칸 공통(레포) ──
  - id: RC14
    path: "plugins/quality-gates/.claude-plugin/plugin.json"
    anchor: "\"version\": \"19.1.0\""
    claim: "판 고정: 보안 리뷰어 본문(agents/security-reviewer.md)과 e2e 규칙(references/e2e.md · scripts/e2e-state.sh)은 플러그인 폴더의 디스크 파일이다. quality-gates 19.1.0 판에 함께 묶인다. 의존 판은 `dependencies.md` 에 기록한다(claude-code 2.1.332 「기록」, pr-review-toolkit 「—」)."
    touches: []
    decides: [OQ20]
  - id: RC15
    path: "plugins/quality-gates"
    anchor: "Grep (?i)telemetry|analytics|사용 기록 → tests/e2e-scenarios.md:190 한 건만"
    claim: "사용 기록 전송: 플러그인 안에 사용 기록을 보내는 코드나 문서는 없다. 걸린 한 건은 과거 문서의 「Live cost telemetry … deferred」 문장이다. Grep 은 심볼릭 링크를 건너뛰므로 shared/ 로 링크된 파일은 이 검색 밖이다."
    touches: []
    decides: [OQ20]

unanswered: "1) 내장 /security-review 의 본문이 디스크에 있는지, 내용이 GitHub 사본과 같은지(출력 꼴 · 인자 유무 포함)는 공식 문서로 확인하지 못했다. 2) 2.1.323 변경의 「auto mode · bypass 예외」 가 /security-review 의 확인 질문에도 걸리는지는 전문을 보지 못해 모른다. CHANGELOG 는 2.1.305~2.1.337 구간만 읽었다. 3) 하위 agent 가 /security-review 나 /claude-security 를 부를 수 있는지는 문서에 없다. 4) /run · /verify 가 무엇으로 앱을 조작하는지, 사람 승인을 어디서 받는지, 결과 꼴, 띄우지 못했을 때의 출력은 공식 문서에 없다. 검색 요약의 「/verify 는 사용자가 부를 때만 돈다」 는 문서 원문에서 찾지 못했다. 5) /security-review · /run · /verify 의 안정 단계 표시와 claude-security 의 종료 코드 문서는 찾지 못했다."
```

Sources:
- [Commands — Claude Code Docs](https://code.claude.com/docs/en/commands)
- [Errors — /security-review fails without origin/HEAD](https://code.claude.com/docs/en/errors)
- [Skills — Claude Code Docs](https://code.claude.com/docs/en/skills)
- [Claude Code CHANGELOG.md](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)
- [anthropics/claude-code-security-review](https://github.com/anthropics/claude-code-security-review)
- [security-review.md (GitHub 사본)](https://raw.githubusercontent.com/anthropics/claude-code-security-review/main/.claude/commands/security-review.md)
- [Data usage — Claude Code Docs](https://code.claude.com/docs/en/data-usage.md)
- [Scan your codebase for vulnerabilities (claude-security)](https://code.claude.com/docs/en/claude-security.md)
- [claude-security README](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/README.md)
- [claude-security SECURITY.md](https://github.com/anthropics/claude-plugins-official/blob/main/plugins/claude-security/SECURITY.md)
- [claude-security plugin.json](https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/claude-security/.claude-plugin/plugin.json)
- [Desktop application — Preview your app](https://code.claude.com/docs/en/desktop.md)
- [Use Claude Code with Chrome](https://code.claude.com/docs/en/chrome.md)
- [Best practices for Claude Code](https://code.claude.com/docs/en/best-practices)
- [Building verification loops in Claude Code with skills (2차)](https://claude.com/resources/articles/building-verification-loops-in-claude-code-with-skills)

관련 레포 파일(절대 경로):
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/agents/security-reviewer.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/skills/quality-pipeline/SKILL.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/references/e2e.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/e2e-state.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/verdict.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/angles.py
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/switches.md
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/dependencies.md
~~~~

### 조사 17 — repo-researcher · R6 · 묶음 8

~~~~
repo_claims:
  - id: RC1
    path: "docs/superpowers/roadmaps/*/reviews/*.md"
    anchor: "- qg 판정: <판정 줄> (13번째 줄, frontmatter type: roadmap-review)"
    claim: "추적되는 qg 실행 기록은 로드맵 폴더 6곳의 reviews/ 에 37건 있다(conductor-context-economy 11 · framing-interview-constraint-audit 14 · qg-epic-roadmap-intent-review 5 · test-method-rework 2 · issue-337-followup 3 · obvious-tradeoff-text 2). 모두 같은 꼴이다. 머리말(roadmap · epic · site · reviewed_base/head)이 있고, `- qg 판정:` 줄에 판정 줄 원문, `- 보관 사본:` 줄, 그 뒤 intent-critic 질문 절이 온다. 판정 줄로 세면 clean 5 · defect 26 · not-certified 6이다(silent-drop 5 · scope-empty 1 — roadmap-end). 그래서 통과가 아닌 실행은 37건 중 32건이다. 차등 새 실패가 0이 아닌 것은 1건이다(2026-11-25-E3-premerge-pr338 「차등 새 실패 2」). 37건 모두 「e2e 안 함」이다. 이 파일에는 codex 실행 여부, 재비판 기각 · 낮춤 수, 바깥 도구 판이 없다."
    touches: []
    decides: [OQ13, OQ18, OQ20]
  - id: RC2
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "끝내기 전에 qg 세션 폴더의 result.md · findings-pre-merge.yaml(있으면)을 <보관 폴더> 로 셸 복사한다."
    line: 199
    claim: "지휘자는 qg 를 돌릴 때마다 result.md 를 보관 폴더로 복사한다. 실제 사본은 메인 체크아웃의 `.claude/spec-distill/conductor/<로드맵>/files/report/qg-<에픽>-<자리>-<날짜>/result.md` 에 있다. 이 자리는 .gitignore 214–219행(`.claude/` · `/.claude/*`)이 막아 추적되지 않는다. 같은 길의 테스트 픽스처 사본 1건(obvious-tradeoff-text/files/tmp/e2e-impl/…/qg-A1-premerge-pr12-2000-01-01-1)을 빼면 102건이다(2026-11-22 ~ 2026-12-07). 그중 1건(test-method-rework/qg-E4-recheck-pr387-2026-12-05-3)은 머리말과 `# qg result` 뿐이고 판정이 없다. 조사 도구 주의: Grep 은 gitignore 를 따라 이 폴더를 디렉토리째 찾으면 0건을 낸다. 파일마다 따로 찾아야 잡힌다."
    touches: []
    decides: [OQ13, OQ18]
  - id: RC3
    path: "(untracked) /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/*/files/report/qg-*/result.md"
    anchor: "## 판정 절의 `qg: …` 줄과 `reasons: […]` 줄"
    claim: "판정이 있는 보관 사본 101건을 파일마다 세었다. defect 70 · clean 20 · not-certified 11이고, not-certified 는 silent-drop 10 · scope-empty 1(qg-roadmap-end-2026-11-29)이다. 따라서 (d) 통과가 아닌 실행은 81/101건이다. (c) 차등 새 실패가 0이 아닌 실행은 qg-E3-premerge-pr338-2026-11-25(「차등 새 실패 2」) 1건뿐이다. `reasons:` 에 angle-absent 가 있는 실행은 5건이다(E4-premerge-pr388 · E4-premerge-pr387 · E2-premerge-pr391-2 · E3-recheck-pr374-2026-12-05 · E2-recheck-pr396-2026-12-07-2). 그중 두 건은 설계문서 지휘 기록에 「재비판은 … 적용되지 않았다」로 적혀 있다(docs/superpowers/specs/2026-11-26-test-prune-design.md 463 · 467행). 101건 모두 「e2e 안 함」이다. 같은 파일에 `## 판정` 이 두 번 쌓인 경우는 없었다."
    touches: []
    decides: [OQ13, OQ18, OQ20]
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "printf '\\n## 지적\\n\\n'; … sed -n '/^| 심각도 |/,/^$/p' \"$SYN\" … printf '\\n## 낮춘 지적\\n\\n'"
    line: 1374
    claim: "result.md 의 `## 지적` 에는 합성기 출력(synth.out)의 지적 표만 들어가고, `## 낮춘 지적` 에는 낮춘 표만 들어간다. 합성기가 내는 처분 줄 「**처분:** 수용 · 기각 · 억제 · 흡수 · 미판정」(shared/adjudication/render_disposition.py:39)과 `lowered:` · `angles:` 블록은 실행 임시 폴더 $RV 에만 남는다. 따라서 (b) 중 재비판의 「낮춤」은 result.md 에서 셀 수 있다. `## 낮춘 지적` 표의 `| L<k> |` 행이고, 같은 지적이 `## 지적` 에 `SUGGESTION (lowered)` 로 다시 나온다. 「기각(reject)」 수는 result.md 에서 셀 수 없다. findings-pre-merge.yaml 도 재비판 처분을 반영한 뒤의 목록이다(state-file-format.md:89). 보관 사본 101건의 낮춘 지적은 32건 실행에서 모두 68행이다. 가장 많은 것은 qg-R1-asked-2026-11-22-pr290 의 L1–L10 이다. 사용자가 되올린 행은 이유 칸 머리에 「(사용자가 되올림)」이 붙는다."
    touches: []
    decides: [OQ18]
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md"
    anchor: "## 형식 — `## 판정` · `## 범위` · `## 문서 경로` · `## 지적` · `## 낮춘 지적` · `## 고칠 목록` · `## 차등 테스트` · `## e2e` · `## 뒤집기` · `## 게시`"
    line: 15
    claim: "result.md 형식에는 codex 실행 여부 칸도 바깥 도구 판 칸도 없다. 머리말은 session_id · started_at 뿐이다. codex 를 건너뛰거나 실패하면 사용자 화면의 배너로만 알린다(SKILL.md 「Codex skip 안내」 578–605행: `[quality-gates] codex 리뷰 미실행 (<사유>) — 이 리뷰에는 모델 다양성이 없었다 (degraded).`, 「codex 결과 판정」 625–642행). 각도 상태 `different-premise: absent(...)` 는 $RV/angles.txt 에 쓰인다(752–769행). 그런데 angles.py:26–30 의 BLOCKING_ANGLES 에서 different-premise 가 빠져 있어 판정 사유에도 실리지 않는다. 따라서 (a) codex 가 돌지 못한 실행은 result.md 로 셀 수 없다. 대리 지표로 `## 지적` 의 「낸 곳」 칸에 codex-reviewer 가 있는 보관 사본은 15건이다. 이는 codex 가 돌아 지적이 살아남은 하한일 뿐이고, 없다고 해서 codex 가 안 돈 것은 아니다."
    touches: []
    decides: [OQ16, OQ18]
  - id: RC6
    path: "docs/superpowers/specs/*-design.md (## 지휘 기록)"
    anchor: "「codex 는 사용 한도로 돌지 못했다(모델 다양성 없음)」 · 「codex 한도로 못 돎」 (예: 2026-11-26-test-prune-design.md:449–471, 2026-11-24-leader-step-guides-restart-design.md:690 · 740 · 753)"
    claim: "codex 가 돌지 못한 사실이 추적되는 자리에 남는 곳은 설계문서 `## 지휘 기록` 의 사람이 쓴 줄뿐이다. qg-review.md:56 의 「쌓인 기록」이 `ledger flush` 로 옮겨 온 줄에 지휘자가 덧붙인 글이다. 판정 줄과 함께 「codex … 한도/돌지 못/못 돎」이 같은 줄에 있는 것을 정규식 두 개로 찾으니 34줄(파일 15개)이 나왔다. 「codex 돌았다」 류는 5줄이다(suite-time-cut 565 · qg-readable-review 470 · conductor-qg-review-edges 636 · test-prune 456 등). 사유는 거의 다 사용 한도(quota)다. 칸이 아니라 자유 글이라 낱말 선택에 따라 수가 바뀌는 하한이다. 설계문서 판정 줄 전체는 139줄(34개 파일)이고 보관 사본과 겹친다."
    touches: []
    decides: [OQ18]
  - id: RC7
    path: "docs/superpowers/intent/*.audit.md · docs/superpowers/interview/*.audit.md"
    anchor: "`- degrade: …` 줄 또는 `## 5. degrade` 절"
    claim: "문서 리뷰 엔진(docreview · brief 리뷰)의 실행 기록은 audit 문서의 `- degrade:` 줄과 `## 5. degrade` 절에 자유 글로 남는다. 상태 파일의 degrade 원장(brief_review_degradations · framing_degradations)은 Phase 0 에서 no-state-in-phase-0 으로 아예 없는 경우가 많다. 그런 audit 이 「이 줄이 유일한 기록」이라고 적는다. codex 실패를 적은 예: 2026-10-08-skill-only-surface(사용량 한도) · 2026-10-11-persistent-explore-pm-decompose(codex 부재) · 2026-11-14-framing-interview-constraint-audit-brief(세 라운드 exit_nonzero) · 2026-11-14-framing-interview-constraint-audit(1라운드 한도) · 2026-11-15-existing-framework-first-brief(3라운드) · 2026-11-15-present-tradeoffs-brief(2라운드, state.md:366 원장에 component: codex 로도 있음) · 2026-11-29-issue-337-followup-brief-context(1·2·4라운드) · 2026-11-29-obvious-tradeoff-text-brief-context(세 라운드 quota) · 2026-12-06-model-routing-brief-context(exit_nonzero) · 2026-12-07-qg-rethink-intent(세 라운드 quota, 호출 3회 전부 실패). 재비판 기각 수는 몇 audit 에만 표로 있다. 예: 2026-09-21-designer-lens-review-interview.audit.md:111–115 의 「라운드별 요약」(라운드 3: 7 confirm · 9 reject). 꼴이 하나로 정해져 있지 않아 기계적으로 셀 수 없다."
    touches: []
    decides: [OQ18]
  - id: RC8
    path: "docs/superpowers/specs/2026-10-09-qg-v10-c2-replay-record.md"
    anchor: "## 2차 — 단서 제거 · 「재비판자 판정은 8건 합계 confirm 73 · raise 5 · reject 1 · lower 1 · 추가 0 이다.」"
    line: 103
    claim: "고친 커밋 8개를 되돌린 diff 로 리뷰 층을 다시 돌려 「잡았나」를 잰 기록이 있다(2026-10-09). 1차는 고친 커밋의 주석 · 테스트가 보여 답이 샜다고 스스로 기록으로만 남겼다. 2차에서는 트리를 F^ 로 두고 F 가 더한 주석과 테스트를 뺐다. 판정 기준은 「살아남은 막는 지적이 같은 파일에서 같은 실패 기제를 짚었나」다. 결과는 8/8, 하위 결함으로는 19/20이다. 0f795b50 은 codex 혼자 잡았다(109행). 리뷰어마다 「잡은 자리」 칸이 있어 구성별 기여를 가를 수 있다. 재현 입력은 레포에 남기지 않았다(73행)."
    touches: []
    decides: [OQ13]
  - id: RC9
    path: "shared/deps/check_deps.py"
    anchor: "def entry(...) — `if row[\"strength\"] == \"멈춤\": … elif row[\"strength\"] == \"알림\": … else: passed.append((name, have))`"
    line: 336
    claim: "강도 「기록」(STRENGTHS 35행)인 행은 entry 에서 판이 낮거나 없어도 멈춤 · 알림 줄을 내지 않고 통과 목록에 넣는다. 게다가 entry 를 부르는 진입 펜스는 모두 `--need` 에 python · git · gh 만 싣는다(quality-pipeline SKILL.md:36, artifact-critique:35, spec-distill 진입 여섯, project-init). 그래서 claude-code 행은 진입에서 아예 확인되지 않는다. 설치된 판이 적어 둔 판과 달라도 어디에도 신호가 나가지 않는다. claude-code 를 재는 곳은 `measure` 뿐이다(239–240행 `claude --version`). measure 는 표의 `최소 판` · `잰 날짜` 칸을 지금 깔린 판으로 다시 쓴다(286–308행)."
    touches: []
    decides: [OQ16]
  - id: RC10
    path: "plugins/quality-gates/dependencies.md"
    anchor: "| claude-code | 2.1.332 | 2026-11-26 | 기록 | 잰 판을 기록만 한다 |"
    line: 17
    claim: "qg 의 claude-code 행은 2.1.332(2026-11-26 잼) · 강도 기록이다. 같은 표의 pr-review-toolkit 행은 `— | — | 기록` 이고 「외부 플러그인이라 판을 재지 못한다 — 없으면 이 리뷰어를 건너뛰고 나머지로 진행한다」다(18행). codex 행은 표에 없다. codex 판의 바닥(0.118.0)과 known-bad(0.120.0/1/2)는 shared/codex/detect_codex.sh 가 따로 잡는다. spec-distill(20행: 2.1.332 · 2026-11-30)과 project-init(16행: 2.1.332 · 2026-11-26)도 같은 기록 행을 둔다. 갱신 절차는 각 파일 8행 「판 칸은 플러그인 폴더에서 `python3 scripts/check_deps.py measure --plugin-root .` 가 쓴다 — 손으로 고치지 않는다」 한 문장과 docs/plugin-authoring.md:12 의 트리 주석뿐이다. 언제 다시 잴지(판 올림마다 등)는 적혀 있지 않다."
    touches: []
    decides: [OQ14, OQ16]
  - id: RC11
    path: "docs/superpowers/specs/2026-10-20-dependency-portability-design.md"
    anchor: "| `claude --version` ≠ 실행 중인 판 | 뺌 — 플러그인 자기 판으로 판정하고 Claude Code 판은 기록만 | §5 |"
    line: 216
    claim: "Claude Code 판을 「기록만」 하기로 한 설계 근거다. `claude --version` 이 실행 중인 판과 다를 수 있어 판정에서 뺐다. 실행 판 대조는 플러그인 자기 판(plugin.json)과 conductor_ledger.version_report 가 맡는다(168행). 의존 표의 Claude Code 행도 「확인하는 진입: — · 잰 판을 기록만」이다(165행)."
    touches: []
    decides: [OQ16]
  - id: RC12
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 세션 기록 — 「확인한 판 — Claude Code 2.1.296 – 2.1.327.」 · 「바뀌면 판정이 「확인 못 함」 이 되고 지나가는 자리에서 멈춘다」"
    line: 27
    claim: "Claude Code 판 변화가 동작 신호로 이어지는 자리는 하나뿐이다. team 형식의 사람 줄 판정이 문서에 없는 세션 기록 칸에 기대므로, 칸이 바뀌면 「확인 못 함」으로 닫혀 그 자리에서 멈춘다. 판 숫자를 견주는 것이 아니라 칸 모양으로 드러난다. 이 절은 check_deps.py 가 재지 않는다(24행)."
    touches: []
    decides: [OQ16]
  - id: RC13
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "{ cat \"$D/comment-head.md\"; printf '\\n---\\n%s\\n' \"$vline\"; } > \"$D/comment.md\""
    line: 1531
    claim: "result.md(1364–1389행이 쓰는 절)에도 PR 코멘트(이해글 + 판정 줄)에도 그 실행의 Claude Code 판 · codex 판 · 바깥 리뷰어 플러그인(pr-review-toolkit) 판 · qg 자기 판을 싣는 칸이 없다. detect_codex.sh 는 `codex_version:` 을 stdout 으로 내지만(145행) 모델이 읽는 출력이고 result.md 로 옮기지 않는다. 판이 남는 곳은 지휘자가 설계문서 지휘 기록에 손으로 적은 몇 줄뿐이다. 예: 2026-11-24-qg-planted-text-suite-lock-design.md:541 「qg 15.3.2」 · :549 「깔린 quality-gates 17.1.0」, 2026-11-26-test-prune-design.md:456 「19.0.1」."
    touches: []
    decides: [OQ16]
  - id: RC14
    path: "(untracked) …/files/report/qg-E2-premerge-pr341-2026-11-26/result.md"
    anchor: "| 심각도 | 위치 | 내용 | 낸 곳 | — 낸 곳 값 type-design-analyzer · code-reviewer · silent-failure-hunter · comment-analyzer · pr-test-analyzer"
    line: 39
    claim: "보관 사본의 `## 지적` 표 「낸 곳」 칸에는 지적을 낸 리뷰어 이름이 실린다. 합친 지적은 쉼표로 여럿이 실린다(예: 「comment-analyzer, pr-test-analyzer, silent-failure-hunter」). 그래서 살아남은 지적을 리뷰어별로 셀 수 있다. 기각된 지적은 표에 없으므로 리뷰어별 「낸 수」가 아니라 「살아남은 수」다. 이번 조사에서는 codex-reviewer 만 세었고(RC5), 나머지 리뷰어별 수는 세지 않았다."
    touches: []
    decides: [OQ13, OQ14, OQ20]
unanswered: "(a) codex 가 돌지 못한 실행 수는 qg result.md 로 셀 수 없다. 남는 곳은 설계문서 지휘 기록 · audit 의 자유 글뿐이고 하한이다. (b) 재비판 「기각」 수는 qg 보관물에 남지 않는다($RV 임시 폴더에만 있다). docreview 쪽은 audit 마다 꼴이 달라 전수로 세지 않았다. 보관 사본의 리뷰어별(보안 리뷰어 포함) 살아남은 지적 수도 세지 않았다."
~~~~

### 조사 18 — orchestrator · R6 · 묶음 8

- 웹 — 「By default, Codex periodically sends a small amount of anonymous usage and health data back to OpenAI.」 끄는 예시는 `[analytics]` 아래 `enabled = false` 다. 「To disable a custom OTLP metrics exporter as well, set `otel.metrics_exporter = "none"`.」 「Use `-c` / `--config` when you need to override an arbitrary key.」 서로 다른 두 번의 가져오기가 같은 문장을 돌려줬다 — 다만 긴 쪽이라 가져오기 도구가 뽑아 준 글이고 쪽 전체의 글자 대조는 아니다 — https://learn.chatgpt.com/docs/config-file/config-advanced (1차 · 확인 2026-12-07) [→ OQ17]
- 웹 — 설정 우선순위 목록의 첫 줄이 「CLI flags and `--config` overrides」 이고, 그 아래로 프로젝트 설정 · 프로필 파일 · 사용자 설정 · 클라우드 관리 기본값 · 시스템 설정 · 내장 기본값 순이다(가져오기 도구가 뽑아 준 글) — https://learn.chatgpt.com/docs/config-file/config-basic (1차 · 확인 2026-12-07) [→ OQ17]
- 웹 — 코드 원문 `const DEFAULT_ANALYTICS_ENABLED: bool = true;` 가 `codex_core::otel_init::build_provider(&config, env!("CARGO_PKG_VERSION"), /*service_name_override*/ None, DEFAULT_ANALYTICS_ENABLED,)` 의 마지막 인자로 넘어간다(파일 앞 39,905자를 글자 그대로 읽음 · 뒤쪽은 읽지 못함) — https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/exec/src/lib.rs (1차 · 확인 2026-12-07) [→ OQ17]
- 웹 — 코드 원문 `queue: (analytics_enabled != Some(false)).then(|| {` 가 두 자리에 있다 — 설정하지 않으면 분석 이벤트 큐가 생기고 `Some(false)` 일 때만 생기지 않는다(파일 전체를 글자 그대로 읽음) — https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/analytics/src/client.rs (1차 · 확인 2026-12-07) [→ OQ17]
- 웹 — pr-review-toolkit 경로 커밋은 일곱이다: 2026-10-26 「Give ten plugins explicit versions」 · 2026-04-28 「Replace transcript-style agent examples with prose trigger descriptions」 · 2026-02-20 「Add Apache 2.0 LICENSE files to all internal plugins」 · 2026-02-04 「Fix YAML frontmatter parsing errors in agent description fields」 · 2025-12-13 · 2025-12-02 · 2025-11-20. 본체가 저장소 API 로 직접 받은 목록이다 — https://api.github.com/repos/anthropics/claude-plugins-official/commits?path=plugins/pr-review-toolkit (1차 · 확인 2026-12-07) [→ OQ14]
- 하니스 — 이 세션(Claude Code 2.1.337)의 skill 목록에 `security-review` 와 `run`(「Launch and drive this project's app to see a change working」)이 있다. `verify` 라는 이름은 이 세션의 목록에 없다 [→ OQ20]

## R1

### 지금 이해

경로 (a) — 레포와 1차 자료에서 확인한 사실이다. 조사 다섯을 한 묶음으로 띄웠다 — 차원 제안, Claude Code 기본 리뷰 기능, 바깥 플러그인 · skill, 이미 기대는 것의 관리 주체, 레포의 바깥 의존과 qg 를 부르는 자리는 서로 기대지 않는 질문이다. 그 뒤 숨은 가정 조사(blind-spot-prober) 하나를 따로 띄웠다(묶음 3, 결과 대기).

- 계기의 원인 — 사용자가 본 경고 문구는 qg 의 글자에 없다. 모델이 그 자리에서 쓴 문장이다(RC4). qg 의 리뷰 diff 조립은 문서 확장자 경로 · 바이너리 · qg 자기 산출물만 빼고 생성 파일을 거르지 않는다(RC2). 사용자가 쓸 수 있는 길 둘은 생성 파일에 통하지 않는다 — 문서 경로 환경 변수는 문서 확장자만 빼고(RC1), `.gitattributes` 의 `-diff` 는 그 실행을 「인증 못 함」 으로 만든다(RC3). 큰 diff 대응은 모델 판단으로 나눠 돌리는 것뿐이다(RC5).
- 기본 리뷰도 생성 파일을 스스로 빼지 않는다 — 로컬 `/code-review` 의 문서에 생성 파일 제외 · 크기 한도가 없다. 사람이 `REVIEW.md` 에 건너뛸 경로를 적는 길은 GitHub 에서 도는 관리형 리뷰의 것으로 문서에 적혀 있는데, 2.1.337 changelog 는 로컬 `/code-review` 의 `REVIEW.md` 규칙 수정을 적는다. 로컬에서 그 길이 통하는지는 확인 못 함이다.
- 통째로 대신할 바깥 것은 없다 — 기능별로 보면:
  - 탐지 리뷰 · PR 코멘트: Claude Code 기본 `/code-review`(세션 사용량 · `--comment` 로 PR 인라인 코멘트)가 후보다. 본문을 볼 수 없는 묶음 skill 이고, 여러 리뷰어 · 재검증 · 테스트 실행은 문서에 없다.
  - 다른 모델 계열의 눈: OpenAI 공식 플러그인(codex-plugin-cc)이 있으나 가장 새 커밋이 2026-07-08 이고 열린 이슈 299 · 열린 PR 252 다. 같은 codex 바이너리를 감싼다. Anthropic 공식 마켓플레이스에는 codex 연동이 없고, Claude 가 아닌 모델을 기본 리뷰에 섞는 공식 길도 문서에 없다.
  - 차등 테스트: 같은 일을 하는 바깥 것은 개인 저장소 하나(별 1)와 CI 전용 Action · SaaS 뿐이다. Anthropic 의 리뷰 도구들은 테스트를 돌리지 않는다고 적는다.
  - 출처 가린 재비판: 지적을 다시 확인하는 단계는 Anthropic 의 code-review 플러그인 · claude-security(beta · 보안 지적만) · 관리형 리뷰 · ultra 에 있다. 지적의 출처를 가린다고 적은 원문은 찾지 못했다.
  - 판정 한 줄: 내는 바깥 것을 찾지 못했다.
- 제외 기준에 걸리는 것 — 기본 리뷰의 클라우드 단계(ultra)는 무료 3회 뒤 한 번에 $5–25 를 따로 내고 레포 묶음을 Anthropic 클라우드에 올리며, 모델이 스스로 부를 수 없다. 관리형 Code Review · PR Steward · Approvals 는 Team · Enterprise 전용이고 세션 밖(GitHub 앱)에서 돌며 따로 과금된다. CodeRabbit · Greptile 등은 코드를 제3자 서버로 보낸다. PAL MCP · baseline 등은 개인 관리다.
- 이미 기대는 것의 관리 주체 — pr-review-toolkit · code-review · feature-dev 는 Anthropic 조직, codex CLI 는 OpenAI 조직, gh 는 GitHub 다. superpowers 는 개인 계정 소유이고 최근 6개월 커밋의 78% 가 한 사람, 18% 가 둘째 사람이며, README 는 회사(Prime Radiant)가 만든다고 적고 공식 마켓플레이스에 verified 로 올라 있다(설치 약 100만). mattpocock-skills 는 개인 계정이지만 실행 의존이 아니라 `docs/testing.md` 에 옮겨 실은 글의 출처다(RC63).
- 사용 기록 전송 — superpowers(로고 요청에 판 번호) · codex CLI · gh(2.91.0 부터)가 기본으로 보내고 셋 다 끄는 설정이 있다. 끌 수 없는 것은 찾지 못했다. 지금 qg 와 레포 어디에도 그것을 끄는 자리는 없다(RC7 · RC61).
- qg 는 혼자 서 있지 않다 — 에픽 지휘자가 qg 를 커밋 범위 모드와 스위트 잠금 인자로 부르고(RC8 · RC45), 결과 파일의 절 이름과 판정 줄 글자를 읽는다(RC9 · RC46 · RC47). 차등 테스트 스크립트와 스위트 잠금은 두 플러그인이 함께 쓰는 공유 코드다(RC10 · RC51). 레포의 플러그인을 가로지르는 락은 qg 차등 테스트가 고를 때만 돈다(RC11). project-init 템플릿이 다른 레포에 qg 를 안내한다(RC15).
- 사용자가 「남길 넷」 으로 짚지 않은 qg 기능이 있다 — 보안 리뷰어 fail-closed, 사람이 승인하는 e2e 걷기, 게시 전 비밀값 스캔, 범위 모드, 조건부 전문 리뷰어(RC14).
- 문서 비평 skill(artifact-critique)은 qg 안의 독립 루프이고 spec-distill 은 그것을 부르지 않는다. 레포에 문서 비평 엔진이 둘 있다(RC12).
- 지금 부르는 바깥 리뷰어(pr-review-toolkit)는 최근 6개월 커밋이 1건이고, qg 가 부르는 리뷰어 다섯 모두 도구 제한 줄이 없으며 재검증 단계가 없다(RC65).
- 대체됨: 「감지기가 쓰지 않는 timeout 도구를 요구한다」(조사 1) → 감지기가 그 도구로 codex 판 확인을 5초로 묶는다. 남는 사실은 「timeout 이 없는 기기에서는 codex 리뷰가 통째로 빠진다」 다 (RC6 반증)
- 대체됨: 「로컬 /code-review 는 REVIEW.md 를 읽지 않는다」(공식 문서 페이지 · 조사 1 · 3) → changelog 2.1.337 이 로컬 /code-review 의 REVIEW.md 규칙 수정을 적어 지금 판은 읽는 것으로 보인다. 문서끼리 어긋나 「확인 못 함」 으로 둔다 (조사 2 · 조사 6)
- 대체됨: 「기본 리뷰 기능에 따로 과금되는 단계가 있는지 확인하지 않았다」(seed 다시 검증할 것) → 클라우드 단계가 사용 크레딧으로 따로 과금된다 (조사 2 · 조사 6)
- 대체됨: 「superpowers 가 개인 관리인지 확인하지 않았다」(seed 다시 검증할 것) → 개인 계정 소유 · 한 사람 78% · 회사 표기 · verified (조사 4)
- derived 차원 admit — coverage-mapper 가 제안한 여덟을 다섯으로 묶어 원장에 올렸다: 입력 계약(생성 파일 · 큰 diff), 결합 범위(소비자 · 공유 코드), 기능 대체 지도(남길 넷 + 짚지 않은 기능), 후보 자격 잣대(관리 주체 · 과금 · 실행 위치 · 사용 기록 전송), 범위 · 산출물(문서 비평 skill 처분 · 산출물 모양 · 옮겨 가는 길). 「가장자리 사고 원장」 은 blind_spot 차원이 맡아 따로 올리지 않았다. 레포 주장이 처음 나와 internal_research 도 올렸다.
- root_problem 은 원자료(S1)의 사용자 원문으로 닫았다.

조사 호출 6/60 · 이 라운드 본체 직접 1

사실로 보고 직접 답한 질문 2개 — 「네이티브가 아니어서 이런가」 → 아니다. 원인은 qg 의 리뷰 diff 조립에 생성 파일을 빼는 길이 없다는 것이고, 기본 리뷰도 생성 파일을 스스로 빼지 않는다 · 「mattpocock-skills 가 개인 관리 기준에 걸리는가」 → 실행 의존이 아니라 옮겨 실은 글의 출처다
밀린 질문 6개 — 레포 조사 결과의 처분(internal_research) · 짚지 않은 기능의 처분(OQ5) · 생성 파일을 어떻게 다뤄야 하는가(OQ6) · 산출물 모양과 옮겨 가는 길(OQ7) · 사용 기록 전송을 누가 끄는가(OQ8) · 다른 플러그인이 기대는 계약을 지키는가(OQ9)
줄인 사실 73개

- 확인 RC1 — 확인 — plugins/quality-gates/scripts/doc_paths.py#def select — 185행이 문서 확장자(DOC_EXTS 다섯)이고 모델이 읽는 파일이 아닐 때만 뺀다. 패턴에 `*.html` 을 넣어도 kept 로 남는다. 주장과 일치 (조사 1 RC1)
- 확인 RC2 — 확인 — plugins/quality-gates/scripts/review-diff.sh#제외를 pathspec 으로 빼지 않는다 — 548행 주석과 QG_NAMES 허용 목록(231행~)을 읽었다. 생성 파일 · linguist 를 다루는 자리가 없다. 주장과 일치 (조사 1 RC2)
- 확인 RC3 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#바이너리로 보여 내용 없이 든 바뀐 경로 — 282 · 289 · 292행과 778행(`--reason error-axis`)을 읽었다. `-diff` 로 내용을 빼면 그 실행은 clean 이 되지 못한다. 주장과 일치 (조사 1 RC3)
- 확인 RC4 — 확인 — plugins/quality-gates/scripts/review-diff.sh#KEEP_BATCH_N=500 — 133–135행 주석대로 git 인자 길이용 묶음 크기다. `git grep`(심볼릭 링크 대상인 shared 포함)으로 「입력 한도」 · 「linguist」 · 「잡아먹」 0건, 「생성 파일」 은 테스트 docstring 1건뿐. 경고 문구는 qg 글자에 없다. 주장과 일치 — 조사가 남긴 「링크 대상 미확인」 한계는 본체가 shared 까지 훑어 닫았다 (조사 1 RC4)
- 확인 RC5 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#나눠 돌림 — 403행(크면 파일 묶음으로 나눠 부를 수 있다)과 474행(보안 fail-closed)을 읽었다. 나눌 기준 수치는 없다. 주장과 일치 (조사 1 RC5)
- 확인 RC6 — 반증 — shared/codex/detect_codex.sh#timeout_binary_missing — 러너에 호출 시간 상한이 없다는 것(run_codex_reviewer.sh 240행)과 감지기가 timeout 바이너리를 요구한다는 것(85–93행)은 맞다. 그러나 「쓰지 않는 도구를 요구하는 낡은 게이트」 라는 주장은 틀렸다 — 감지기 101행이 그 바이너리로 `codex --version` 판 확인을 5초로 묶는다(84행 주석 「hung version probe」). 남는 사실은 「timeout 이 없는 기기에서는 codex 리뷰가 통째로 빠진다」 다 (조사 1 RC6)
- 확인 RC7 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#tools.web_search=false — 249–259행 호출에 analytics · otel 을 끄는 설정이 없다. plugins · shared 의 `analytics` · `DISABLE_TELEMETRY` · `NONESSENTIAL_TRAFFIC` 0건. 주장과 일치 (조사 1 RC7)
- 확인 RC8 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#호출 줄 — 14행 호출 꼴, 21–23행 미설치 시 건너뜀과 `--no-qg`. 주장과 일치 (조사 1 RC8)
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/qg_review_archive.py#RESULT_NAME — 17–18행 두 파일 이름, 160–194행 read_archive 가 그 둘만 읽는다. 주장과 일치 (조사 1 RC9)
- 확인 RC10 — 확인 — shared/test-selection/README.md#DEVBREW_QUALITY_GATES_DISABLE_DIFFERENTIAL_TEST — 9행, merge_check.py 50–52행이 같은 스크립트를 쓴다. 두 플러그인의 run-test-selection.sh 는 같은 대상을 가리키는 링크다(git mode 120000 · 같은 blob). 주장과 일치 (조사 1 RC10)
- 확인 RC11 — 확인 — shared/README.md#두 락 모두 — 23행. 주장과 일치 (조사 1 RC11)
- 확인 RC12 — 확인 — plugins/quality-gates/skills/artifact-critique/SKILL.md#Critique → revise → re-critique — 4행 설명, 220 · 238 · 284행, synthesize_artifact_findings.py 37–41행. plugins/spec-distill 전체에서 `artifact-critique` 0건(테스트 포함). shared/README.md 38행 docreview. 주장과 일치 (조사 1 RC12)
- 확인 RC13 — 확인 — plugins/spec-distill/dependencies.md#superpowers — 18 · 19 · 34행, quality-gates/dependencies.md 18행. 세 dependencies.md 어디에도 `codex` 가 없다. 주장과 일치 (조사 1 RC13)
- 확인 RC14 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#시작 구성 — 380–389행 표, 474행, agents/code-recritic.md 38행, 1611행(secret-scan) · 1614–1618행(e2e). 주장과 일치 (조사 1 RC14)
- 확인 RC15 — 확인 — plugins/project-init/templates/shared/pr-process.md#quality-gates (설치 시) — 78행. docs/git-workflow/pr-process.md 78행과 같은 글. 주장과 일치 (조사 1 RC15)
- 확인 RC16 — 확인 — plugins/quality-gates/dependencies.md#claude-code — 17행 2.1.332 · 기록. 주장과 일치 (조사 2 RC1)
- 확인 RC17 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#One pipeline, one verdict — 6–8행 설명. 주장과 일치 (조사 2 RC2)
- 확인 RC18 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#다른 모델 계열 — 384행 「codex 러너 · 항상 시도」. 주장과 일치 (조사 2 RC3)
- 확인 RC19 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#정확성 — 382–389행. RC14 와 같은 자리. 주장과 일치 (조사 2 RC4)
- 확인 RC20 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#바이너리로 보여 — 289행. RC3 · RC4 와 같은 결론. 주장과 일치 (조사 2 RC5)
- 확인 RC21 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Law 2 (Writer ≠ Reviewer) — 51–52행, 두 agent 의 `tools: Read, Grep, Glob`. 레포 쪽 주장과 일치. Workflow agent 에 도구 범위를 줄 수 있는지는 조사도 「확인 못 함」 으로 냈다 (조사 2 RC6)
- 확인 RC22 — 확인 — shared/deps/check_deps.py#def entry — 35행 강도 셋, 40–44행 FIXES 가 python · git · gh 셋, 230행 · 311행. 주장과 일치 (조사 5 RC1)
- 확인 RC23 — 확인 — plugins/quality-gates/dependencies.md#의존 표 — 14–18행. codex · PyYAML 행이 없다. 주장과 일치 (조사 5 RC2)
- 확인 RC24 — 확인 — plugins/spec-distill/dependencies.md#의존 표 — 14–20 · 22–34행. 주장과 일치 (조사 5 RC3)
- 확인 RC25 — 확인 — plugins/project-init/dependencies.md#python-hook — 14–16행, SKILL.md 30행. 주장과 일치 (조사 5 RC4)
- 확인 RC26 — 확인 — plugins/spec-distill/README.md#Prerequisites — 434–449행. 주장과 일치 (조사 5 RC5)
- 확인 RC27 — 확인 — plugins/quality-gates/README.md#사전 요건 — 396–410 · 217–219행. 주장과 일치 (조사 5 RC6)
- 확인 RC28 — 확인 — plugins/project-init/README.md#통합 — 108–111행, hooks.json 10행. 「부르는 코드가 없다」 는 부재 주장은 따로 훑지 않았다 (조사 5 RC7)
- 확인 RC29 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#superpowers 확인 — 39 · 48행, conducting-manual.md 6행. 세 플러그인 skill 의 `--need` 열 곳 어디에도 superpowers · quality-gates 가 없다. 주장과 일치 (조사 5 RC8)
- 확인 RC30 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#통합 리뷰어 — 124행. 주장과 일치 (조사 5 RC9)
- 확인 RC31 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#머지 메뉴 — spec-distill 의 references · skills 에서 이름으로 불리는 superpowers skill 은 열한 개다(`git grep -o` 로 셈). 50행은 그 메뉴의 「3번」 에 기댄다. 주장과 일치 (조사 5 RC10)
- 확인 RC32 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#B-1 — superpowers 가용성 분기 — 442–444 · 563행, roadmap-draft/SKILL.md 250행. 713행과 spec-review 설명은 따로 읽지 않았다 (조사 5 RC11)
- 확인 RC33 — 확인 — plugins/spec-distill/scripts/workflow_superpowers.py#TASK_HEAD — 23–27행, 쓰는 모듈 여섯, shared/settings/repo_defaults.py 23–25행. 주장과 일치 (조사 5 RC12)
- 확인 RC34 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#subagent_type: "pr-review-toolkit:<리뷰어>" — 405–407 · 507–521행. 주장과 일치 (조사 5 RC13)
- 확인 RC35 — 확인 — shared/codex/detect_codex.sh#emit_skip — 59–122행 판정 순서와 바닥 0.118.0, 호출 자리 셋(249 · 139 · 489행), runner_common.sh 103–125행, 두 플러그인의 codex-killswitch.conf 와 감지기 링크. 주장과 일치 (조사 5 RC14)
- 확인 RC36 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#다른 전제 각도 — codex — 563–570행, 러너 4행 처분, artifact-critique 208 · 237 · 260행. 주장과 일치 (조사 5 RC15)
- 확인 RC37 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md#DETECT_OUT — 403 · 418 · 656행, README 449행. 주장과 일치 (조사 5 RC16)
- 확인 RC38 — 확인 — plugins/spec-distill/scripts/gh_repo.py#STOP_NO_GH — 38행, 110행. 주장과 일치. 하위 명령 목록은 따로 세지 않았다 (조사 5 RC17)
- 확인 RC39 — 확인 — plugins/quality-gates/scripts/gh-repo.sh#gh 가 없다 — 24–27행 rc 4, discover-spec.sh 220행, publish-comment.sh 15 · 70행, artifact-critique 35행. 주장과 일치 (조사 5 RC18)
- 확인 RC40 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#hc 가 있다는 것 — 17 · 19 · 91 · 134행, conductor_sync.py 479–491행. 주장과 일치 (조사 5 RC19)
- 확인 RC41 — 확인 — plugins/spec-distill/agents/open-researcher.md#tools: — 5행과 웹 도구를 쓰는 agent 다섯, context-build SKILL 의 web 비활성 줄. steelman.md 134–140행은 따로 읽지 않았다 (조사 5 RC20)
- 확인 RC42 — 확인 — plugins/quality-gates/references/e2e.md#걸을 도구 — 27–29행, e2e-state.sh 306–308행. 주장과 일치 (조사 5 RC21)
- 확인 RC43 — 확인 — plugins/quality-gates/scripts/synthesize_findings.py#import yaml — 39행(보호 없음), synthesize_artifact_findings.py 37행, extract_codex_artifact_yaml.py 29행, docreview_state.py 32–35행 · qg_review_archive.py 55–61행(보호 있음). qg 의존 표에 PyYAML 행 0건. 주장과 일치 (조사 5 RC22)
- 확인 RC44 — 확인 — plugins/spec-distill/dependencies.md#세션 기록 — 22–30행. 주장과 일치 (조사 5 RC23)
- 확인 RC45 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#호출 줄 — 9–23 · 194–202 · 213–224행, setup-qg.sh 155행. 주장과 일치 (조사 5 RC24)
- 확인 RC46 — 확인 — plugins/spec-distill/scripts/qg_review_archive.py#def read_archive — 64–194행 전부를 읽었다. 절 이름 · 칸 이름 · 판정 갈래가 주장대로다. state-file-format.md 9–11행. 주장과 일치 (조사 5 RC25)
- 확인 RC47 — 확인 — plugins/quality-gates/scripts/verdict.py#def render_line — 204–245행. qg_review_file.py 의 「판정 줄」 칸은 205 · 269 · 417행이다(조사의 100행은 아니다 — 내용은 같다). qg-review.md 245 · 303행 (조사 5 RC26)
- 확인 RC48 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#머지 앞 리뷰 상태 — 50 · 88 · 293행. 주장과 일치. 종료 코드 표는 따로 읽지 않았다 (조사 5 RC27)
- 확인 RC49 — 확인 — plugins/spec-distill/scripts/qg_review_state.py#GATE_OPEN_NO_QG — 883행 · 1414행. `--no-qg` 인자 자리는 1563 · 1565 · 1568행이다(조사의 줄 번호와 다르다 — 내용은 같다) (조사 5 RC28)
- 확인 RC50 — 확인 — plugins/spec-distill/references/#qg-review.md 를 가리키는 자리 — references 에서 `qg-review.md` 12줄 · `qg_review_state.py` 10줄. walk-table · roadmap-ontology · team-files 세 자리는 따로 읽지 않았다 (조사 5 RC29)
- 확인 RC51 — 확인 — shared/suite-lock/README.md#바꿀 때 — 17–18행, with-suite-lock.sh 50–77행, setup-qg.sh 221–223행, merge_check.py 141–154행. 주장과 일치 (조사 5 RC30)
- 확인 RC52 — 확인 — plugins/spec-distill/scripts/conductor_sync.py#AGENTS_PER_EPIC — 72행, README 350행. 주장과 일치 (조사 5 RC31)
- 확인 RC53 — 확인 — docs/git-workflow/pr-process.md#quality-gates (설치 시) — 78행, project-init README 111행, docs/plugin-authoring.md 34행(조사의 28행에는 그 이름이 없다) (조사 5 RC32)
- 확인 RC54 — 확인 — tools/plain-language/test_measure_output.py#question: "(qg — 175–182행, measure_output.py 61–74행, tools/adjudication 의 qg 경로 30줄. 주장과 일치 (조사 5 RC33)
- 확인 RC55 — 확인 — plugins/quality-gates/dependencies.md#gh — 16행 2.88.1 · 멈춤. 주장과 일치 (조사 4 RC1)
- 확인 RC56 — 확인 — plugins/quality-gates/dependencies.md#pr-review-toolkit — 18행. 주장과 일치 (조사 4 RC2)
- 확인 RC57 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#정확성 — 382–388 · 508행. 주장과 일치 (조사 4 RC3)
- 확인 RC58 — 확인 — plugins/spec-distill/dependencies.md#superpowers — 18행. 주장과 일치 (조사 4 RC4)
- 확인 RC59 — 확인 — plugins/spec-distill/references/conducting-step-5.md#부를 skill — 16행, qg-review.md 316행. 주장과 일치 (조사 4 RC5)
- 확인 RC60 — 확인 — shared/codex/detect_codex.sh#CODEX_VERSION_FLOOR — 122행 0.118.0, 110–111행 known-bad 셋. 레포 쪽 주장과 일치. 보안 권고의 영향 판 범위는 웹 주장이라 본체가 따로 확인하지 않았다 (조사 4 RC6)
- 확인 RC61 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#codex exec - — 249–259행. RC7 과 같은 결론. 주장과 일치 (조사 4 RC7)
- 확인 RC62 — 확인 — plugins/quality-gates/README.md#DEVBREW_QUALITY_GATES_DISABLE_CODEX — 502행 · 391–392행. 주장과 일치 (조사 4 RC8)
- 확인 RC63 — 확인 — docs/testing.NOTICE.txt#저장소 — 4–6행. plugins 에서 `mattpocock` 0건, `feature-dev` 는 CHANGELOG · tests 뿐. 주장과 일치 (조사 4 RC9)
- 확인 RC64 — 확인 — docs/superpowers/intent/2026-12-07-qg-rethink-intent.md#기본 code-review 명령이나 Workflow — 25행. 주장과 일치 (조사 4 RC10)
- 확인 RC65 — 확인 — ~/.claude/plugins/cache/claude-plugins-official/pr-review-toolkit/1.0.1/agents/code-reviewer.md#By default, review unstaged changes — 4행 model: opus, 21행, 41행. qg 가 부르는 리뷰어 다섯 모두 `tools:` 줄이 없다(code-simplifier 와 review-pr 명령은 따로 읽지 않았다). 주장과 일치 (조사 4 RC11)
- 확인 RC66 — 확인 — ~/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/skills/requesting-code-review/code-reviewer.md#git diff — 29–30행, 54–61행(하위 agent 금지 · 크면 스스로 나눠 본다), receiving-code-review/SKILL.md 21행. 같은 설치본의 brainstorming/scripts/server.cjs 106–112행이 primeradiant.com 로고 주소와 끄는 변수 셋을 둔다. 주장과 일치 (조사 4 RC12)
- 확인 RC67 — 확인 — ~/.claude/plugins/cache/claude-plugins-official/code-review/1.0.1/commands/code-review.md#launch parallel subagents to validate — 2행, 56–58행, 64행. 주장과 일치. feature-dev 쪽은 따로 읽지 않았다 (조사 4 RC13)
- 확인 RC68 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#codex exec - — 249–259행 호출 꼴, 233–236행(추론 강도를 고정하지 않는다). 주장과 일치 (조사 3 RC1)
- 확인 RC69 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#version_below_floor — 597행, tests/mocks 의 0.117.0 · 0.145.0. 주장과 일치 (조사 3 RC2)
- 확인 RC70 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#익명화 전 목록 — 667행 prepare, 680–685행(raw diff 만 · 대응표는 재비판자가 닿지 않는 폴더). 레포 쪽 주장과 일치. 바깥 후보에 출처 가림이 없다는 부분은 웹 주장이다 (조사 3 RC3)
- 확인 RC71 — 확인 — plugins/quality-gates/skills/quality-pipeline/references/differential-test.md#차등 테스트 절차 — 1–12행(제목과 3행 설명이 조사에서는 한 줄로 합쳐져 있었다 — 내용은 같다), 72행 기준선 커밋. 주장과 일치 (조사 3 RC4)
- 확인 RC72 — 확인 — plugins/quality-gates/scripts/review-diff.sh#review-i<N>.diff — 23행. RC1 · RC2 와 같은 결론. 주장과 일치 (조사 3 RC5)
- 확인 RC73 — 확인 — plugins/quality-gates/scripts/publish-comment.sh#qg 게시의 유일한 sink — 2–6행. 주장과 일치 (조사 3 RC6)

### 다음 결정
OQ4: 바깥 조사 결과를 어떻게 받는가 · 추천: 부분 대체로 받는다
OQ2: 기본 리뷰의 클라우드 단계(ultra)를 후보에서 빼는가 · 추천: 뺀다
OQ3: superpowers 를 「개인 혼자 관리」 로 보는가 · 추천: 걸리지 않는 것으로 본다
OQ1: 재검토 범위가 문서 비평 skill 까지인가 · 추천: 코드 리뷰 파이프라인만

### 질문
경로 (b) — 판단.

1. 바깥 조사 결과, qg 를 통째로 대신할 것은 없었고 탐지 리뷰와 PR 코멘트 자리만 Claude Code 기본 리뷰(/code-review)가 후보입니다. 이 결과를 어떻게 받을까요?
   - 「부분 대체로 받는다 (권장)」 — 얻음: 탐지 리뷰 · PR 코멘트는 기본 리뷰를 후보로, 차등 테스트 · 재비판 · 판정 줄 · codex 러너는 남길 것으로 두고 설계로 넘긴다 · 내줌: qg 를 없애는 길은 이번 근거로는 닫힌다
   - 「더 찾아본다」 — 얻음: 아직 열어 보지 못한 후보 열 곳 남짓을 더 본다 · 내줌: 조사가 한 바퀴 더 돌고, 남은 것은 대부분 개인 저장소라 기준에 걸릴 공산이 크다
   - 「바깥 것 없이 간다」 — 얻음: 바깥 판이 바뀌어도 흔들리지 않는다 · 내줌: 직접 만든 양이 그대로라 유지 부담이 줄지 않는다
2. 기본 리뷰의 클라우드 단계(ultra)는 무료 3회 뒤 한 번에 $5–25 를 따로 내고, 레포를 Anthropic 클라우드에 올립니다. 후보에서 뺄까요?
   - 「뺀다 (권장)」 — 얻음: 「따로 돈 내는 것은 뺀다」 는 기준을 그대로 지킨다. 사람이 직접 칠 때만 시작돼 파이프라인 부품으로는 어차피 못 쓴다 · 내줌: 지적마다 재현해 확인하는 가장 깊은 리뷰를 잃는다
   - 「손으로 부르는 길로만 남긴다」 — 얻음: 큰 변경 때 사람이 따로 부를 수 있다고 문서에 남긴다 · 내줌: 기준에 예외가 하나 생긴다
3. superpowers 는 개인 계정 소유이고 커밋의 78% 가 한 사람이지만, 둘째 기여자와 회사 표기가 있고 공식 마켓플레이스 verified 입니다. 「개인 혼자 관리」 기준에 걸린다고 볼까요?
   - 「걸리지 않는다 (권장)」 — 얻음: 지휘 절차가 부르는 skill 열한 개를 그대로 쓴다 · 내줌: 사실상 한 사람이 끌고 있어 그 사람이 손을 놓으면 멈춘다
   - 「걸린다 — 따로 다룬다」 — 얻음: 기준을 글자대로 지키고 대체 검토를 별도 일로 남긴다 · 내줌: 숙제가 하나 늘고 당장은 그대로 쓴다
   - 「걸린다 — 이번에 함께」 — 얻음: 한 번에 정리한다 · 내줌: 재검토가 qg 밖(지휘 절차)으로 커진다
4. 이번 재검토에 문서 비평 skill(artifact-critique)도 넣을까요? 계기와 남길 기능 넷은 모두 코드 리뷰 쪽입니다.
   - 「코드 리뷰만 (권장)」 — 얻음: 일이 한 덩어리로 남는다 · 내줌: 문서 비평 엔진이 둘(artifact-critique · spec-distill 의 문서 리뷰)인 채로 남는다
   - 「문서 비평까지」 — 얻음: 엔진 둘을 하나로 줄일지 함께 정한다 · 내줌: 일이 커져 나눠야 할 수 있다

### 답
1. 바깥 조사 결과 — 「부분 대체로 받는다 (권장)」 → S2
2. 클라우드 단계 — 「뺀다 (권장)」 → S3
3. superpowers — 「걸리지 않는다 (권장)」 → S4
4. 범위 — 「코드 리뷰만 (권장)」 → S5

## R2

### 지금 이해

경로 (a) — 숨은 가정 조사(조사 7)와 반대 논거 조사(조사 9)의 결과를 레포와 공식 문서 원문으로 확인했다.

- 숨은 가정 조사가 위험 열셋(숨은 가정 일곱 · 실패 양식 여섯)을 냈다. `## 위험 줄 대기` 에 적었고 처분은 다음 라운드에 묻는다.
- 그 가운데 「부분 대체가 유지 부담을 오히려 늘린다」 는 지적이 사용자의 「유지 부담 줄이기가 먼저」 와 부딪쳐 반대 논거 조사를 띄웠다(ST1).
- 반대 논거 조사의 결론은 보완이다. 부분 대체의 두 절반이 결과가 다르다.
  - PR 코멘트 절반 — 기본 리뷰의 `--comment` 는 리뷰 단계 안에서 지적을 바로 올린다. qg 는 재비판 · 차등 테스트 · 판정 뒤에 비밀값 스캔을 거쳐 한 통로로만 게시한다(RC80 · RC81). 둘은 순서가 맞지 않는다.
  - 탐지 절반 — 유지 부담으로는 득실이 거의 없다. 바뀌는 탐지 자리 다섯은 이미 바깥 것(pr-review-toolkit)이고(RC78), 걱정한 새 파서는 필요 없다(qg 는 지금도 바깥 리뷰어의 글을 모델이 YAML 로 옮긴다 — RC77). 남는 이유는 리뷰 품질과 상류가 관리된다는 점인데, 품질은 견준 근거가 없고 2.1.328 에서 보고 범위가 좁아졌다.
- 조사가 빠졌다고 짚은 전제 — 입력 통제. qg 는 리뷰어에게 자기가 조립한 diff 를 주고 끝까지 읽었는지 확인한다(RC79). 기본 리뷰는 대상만 받고 diff 를 스스로 만들어 이 확인과 diff 단계의 생성 파일 거르기가 닿지 않는다.
- 에픽 지휘자와의 계약은 탐지 출처를 바꿔도 qg 가 결과 파일 둘을 계속 쓰면 그대로다(RC82). 범위 모드에는 PR 코멘트가 없다(RC84).
- 대체됨: 「로컬 /code-review 가 REVIEW.md 를 읽는지 확인 못 함」(R1) → 2.1.333(루트) · 2.1.334(폴더)에서 지원이 들어왔고 2.1.335 · 2.1.337 에서 고쳐졌다. 공식 문서 페이지가 낡았다 (조사 8 · 조사 10)
- 대체됨: 「부분 대체는 글로 나온 지적을 구조로 바꾸는 파서를 새로 만든다」(조사 7) → qg 는 지금도 바깥 리뷰어의 글을 모델이 YAML 로 옮긴다. 새 코드는 들지 않는다 (조사 9 · RC77)
- 대체됨: 「탐지 리뷰 · PR 코멘트 자리는 기본 리뷰가 후보」(R1) → `--comment` 는 재비판 · 판정 앞에서 지적을 올려 qg 의 게시 순서와 맞지 않는다. 후보로 남는 것은 탐지 자리뿐이다 (조사 9 · RC80 · RC81)
- 대체됨: 「구현을 바깥 것으로 바꾸면 직접 만든 양이 준다」(전제 P6) → 이 교체에서 바뀌는 탐지 자리 다섯은 이미 바깥 것이라 직접 만든 양이 거의 줄지 않는다 (조사 9 · RC78)
- 확인 RC74 — 확인 — plugins/spec-distill/scripts/qg_review_archive.py#읽는 파일은 보관 폴더의 둘뿐이다 — 5–6행, 21–22행(판정 없음 · 다른 범위 사유), 165 · 172 · 174행(「얻지 못함」 으로 돌려준다). 주장과 일치 (조사 7 RC1)
- 확인 RC75 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#codex exec - — 249–259행(웹 검색만 설정으로 끈다). plugins/quality-gates 전체에 analytics · GH_TELEMETRY · DO_NOT_TRACK 0건, telemetry 는 tests/e2e-scenarios.md 190행 한 줄(비용 기록 이야기)뿐. 주장과 일치 (조사 7 RC2)
- 확인 RC76 — 확인 — docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md### 5. degrade — 352행 「codex 리뷰어가 세 라운드 모두 돌지 못했다 — 사용 한도 초과」. 그 호출이 qg 가 아니라 spec-distill 문서 리뷰의 codex 경로라는 단서까지 주장과 일치 (조사 7 RC3)
- 확인 RC77 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Their output is prose; you convert each finding to a YAML item. — 520행. 주장과 일치 (조사 9 RC1)
- 확인 RC78 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md### Step 3 — reviewers — 380–389행 구성표: `pr-review-toolkit:*` 다섯, 자체 보안 리뷰어, codex 러너, 자체 재비판. 주장과 일치 (조사 9 RC2)
- 확인 RC79 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`FILTERED_DIFF` — 356–357행(칸 사본 경로를 준다), 523행 「응답 사본 · 대조」, 536 · 550행 `qg_nonce.py check` · `check-reviewer`. 주장과 일치 (조사 9 RC3)
- 확인 RC80 — 확인 — plugins/quality-gates/scripts/publish-comment.sh#qg 게시의 유일한 sink — 2–5행(kill switch → 인증 → 열린 PR → secret-scan → 길이 → 이미 단 댓글 확인), 146행 secret-scan 호출. 주장과 일치 (조사 9 RC4)
- 확인 RC81 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md### Publish — 1422행 제목, 1431행 「판정이 무엇이든 … 그 판정을 그대로 게시한다」. 주장과 일치 (조사 9 RC5)
- 확인 RC82 — 확인 — plugins/spec-distill/scripts/qg_review_archive.py#읽는 파일은 보관 폴더의 둘뿐이다 — 5–6행. RC74 와 같은 자리. 주장과 일치 (조사 9 RC6)
- 확인 RC83 — 확인 — plugins/quality-gates/scripts/synthesize_findings.py#def anonymize — 384–401행. 익명 목록의 칸은 f · file · line · disposition · summary 이고 등급(severity)은 `disposition` 칸으로 실린다(조사는 칸 이름을 severity 로 적었다 — 내용은 같다). 주장과 일치 (조사 9 RC7)
- 확인 RC84 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#범위 모드면 — 1433–1435행 「게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다」. 주장과 일치 (조사 9 RC8)

조사 호출 7/60 · 이 라운드 본체 직접 2

밀린 질문 7개 — 위험 열셋의 처분(blind_spot) · 레포 조사 결과의 처분(internal_research) · 짚지 않은 기능의 처분(OQ5) · 생성 파일을 어떻게 다뤄야 하는가(OQ6) · 산출물 모양과 옮겨 가는 길(OQ7) · 사용 기록 전송을 누가 끄는가(OQ8) · 다른 플러그인이 기대는 계약(OQ9)
줄인 사실 11개

### 다음 결정
OQ10: 부분 대체 방향을 유지 · 보완 · 전환 · 보류 가운데 무엇으로 두는가 (반대 논거 절차 ST1 의 질문 — 추천 표기는 그 절차를 따른다)

### 질문
경로 (b) — 판단. 반대 논거 절차(ST1)의 질문.

현재 이해
- 의심 방향: 탐지 리뷰와 PR 코멘트 자리를 기본 /code-review 로 바꾸고 차등 테스트 · 재비판 · 판정 줄 · codex 러너는 qg 에 남긴다(부분 대체).
- trigger: 기존 사용자 제약과의 충돌 — 유지 부담 줄이기가 먼저인데 부분 대체가 유지 부담을 줄이지 못하거나 늘릴 수 있다.

막힌 결정
- 재검토 열림 — 전제 P5 · P6 · P7 충돌 확인 3건
- 전제 목록 P1–P7 과 builder 의 premise_list_challenge 원문은 `## 반대 논거 기록 대기` 의 ST1 블록에 그대로 있다.

추천 답안
- builder: refined(보완)
- orchestrator: 보완 — PR 코멘트 절반은 qg 의 게시 순서와 맞지 않아 빼야 하고, 탐지 절반은 유지 부담 근거가 무너졌으니 품질을 견줘 본 뒤 정하는 후보로만 둔다.
- 근거 10 중 부착 7 · 리포 주장 8 중 확인 8

질문 — 부분 대체 방향을 어떻게 둘까요? 유지 = 탐지와 PR 코멘트 둘 다 기본 리뷰 후보로 둔다 · 보완 = PR 코멘트는 qg 에 남기고, 탐지는 같은 과거 PR 에 두 구성을 돌려 견준 뒤 정한다 · 전환 = 탐지도 바꾸지 않고 지금 구성을 둔다.
- 「유지」 — 얻음: 의심한 방향을 그대로 두고 컨텍스트 쌓기를 잇는다 · 내줌: 대안이 더 맞았다면 대안을 기각한 채 원안이 굳는다
- 「보완 (builder·orchestrator 추천)」 — 얻음: 방향은 두고 반박된 전제만 버려 고친다 · 내줌: 뿌리가 틀렸다면 덧댄 방향이 그대로 남는다
- 「전환」 — 얻음: 대안 쪽으로 방향을 바꿔 컨텍스트 쌓기를 잇는다 · 내줌: 원안을 기각하게 돼, 원안이 맞았다면 그쪽 근거가 버려진다
- 「보류」 — 얻음: 아무것도 버리지 않고 대안을 열린 질문으로 남긴다 · 내줌: 방향이 정해지지 않아 뒤 라운드에서 다시 물어야 한다

### 답
「보완 (builder·orchestrator 추천)」 → S6

## R3

### 지금 이해

경로 (a) — 숨은 가정 조사(조사 7)가 낸 위험 열셋의 처분을 묻는다. 사용 기록 전송 사실은 공식 문서 원문으로 확인했다(조사 11).

- 부분 대체는 「보완」 으로 정해졌다(S6). PR 코멘트는 qg 에 남고, 탐지 자리는 같은 과거 PR 에 두 구성을 돌려 견준 뒤 정한다.
- 위험 열셋 가운데 「잡종 파이프라인」 은 반대 논거 절차에서 다뤘다. 나머지는 네 묶음과 따로 묻는 둘(생성 파일 · 사용 기록 전송)로 나뉜다.
  - 상류가 바뀐다 — 기본 리뷰는 본문을 볼 수 없고 몇 주 사이에 범위 · 대상 해석이 바뀌었다. 오늘의 결론도 낡는다.
  - 남길 기능의 효과를 잰 적이 없다 — 다른 모델 계열 · 출처 가리기의 효과는 바깥 연구가 엇갈리고(조사만 봄 — 본체가 논문 원문을 확인하지 않았다), codex 는 한도로 꺼지는 일이 있다(RC76).
  - 옮기는 중에 깨진다 — 지휘자가 읽는 결과 파일(RC74), 재비판 단계, 차등 테스트가 옮기는 동안 떨어져 나갈 수 있다.
  - 멈춘 상류가 회사 이름으로 통과한다 — 지금 쓰는 탐지 리뷰어(pr-review-toolkit)는 2026-04-28 뒤로 내용이 바뀌지 않았고, OpenAI 공식 플러그인은 2026-07-08 뒤로 커밋이 없다.
- 사용 기록 전송 — gh 는 v2.91.0 부터 보내고 환경 변수나 설정으로 끈다(환경 변수가 이긴다. 확장 기능은 끄기 밖이다). codex 는 `analytics.enabled` 를 `false` 로 두면 내장 지표 전송이 꺼지고, 호출 한 번에 `-c` 로 덮을 수 있다. codex 의 기본값과 무엇을 보내는지는 확인 못 함이다. qg 는 지금 어느 것도 끄지 않는다(RC75).
- 생성 파일 — qg 가 diff 를 직접 조립하므로 조립 단계에서 거를 수 있다. 지금은 거르는 길이 없다(RC2).

조사 호출 7/60 · 이 라운드 본체 직접 1

밀린 질문 4개 — 짚지 않은 기능의 처분(OQ5) · 산출물 모양과 옮겨 가는 길(OQ7) · 다른 플러그인이 기대는 계약(OQ9) · 열린 질문 목록 확인
줄인 사실 4개

### 다음 결정
OQ11: 숨은 가정 조사가 낸 위험 가운데 무엇을 설계 조건으로 넘기는가 · 추천: 네 묶음 모두
OQ12: 레포에서 확인한 사실을 결과물의 근거로 싣는가 · 추천: 싣는다
OQ6: 생성 파일 · 큰 diff 를 리뷰 입력에서 어떻게 다뤄야 하는가 · 추천: 자동으로 빼고 알린다
OQ8: 사용 기록 전송을 끄는 일을 플러그인이 대신 하는가, 사용자 환경 설정으로 안내하는가 · 추천: 자기 호출은 끄고 나머지는 안내

### 질문
경로 (b) — 판단. 서로 기대지 않는 결정 넷을 함께 묻는다.

1. 숨은 가정 조사가 낸 위험 가운데, 설계가 반드시 다뤄야 할 조건으로 넘길 묶음을 고르세요. 고르지 않은 것은 기록만 남습니다. (여럿 고름)
   - 「상류가 바뀐다 (권장)」 — 얻음: 기본 리뷰를 쓰게 되면 실행한 판을 결과에 남기고 다시 볼 때를 정하는 것이 설계 조건이 된다 · 내줌: 조건이 하나 늘어 설계가 길어진다
   - 「효과를 잰 적 없다 (권장)」 — 얻음: 탐지를 견주는 과거 PR 실행에서 재비판 · 다른 모델 계열 · 차등 테스트가 판정을 얼마나 바꾸는지도 함께 잰다 · 내줌: 재는 일이 늘고, 결과가 「남길 넷」 을 다시 열 수 있다
   - 「옮기는 중에 깨진다 (권장)」 — 얻음: 지휘자가 읽는 결과 파일 · 재비판 · 차등 테스트를 옮기는 동안 지킬 것으로 못박는다 · 내줌: 한 번에 크게 바꾸는 길이 막힌다
   - 「멈춘 상류가 통과한다 (권장)」 — 얻음: 「관리된다」 를 소유만이 아니라 최근 활동으로도 본다 · 내줌: 지금 쓰는 탐지 리뷰어(4월 뒤 내용 변경 없음)도 걸려 대체를 정해야 한다
2. 레포에서 직접 확인한 사실 84개(조사가 틀린 1개는 바로잡음)를 결과물의 근거로 실을까요?
   - 「싣는다 (권장)」 — 얻음: 설계가 같은 자리를 다시 조사하지 않는다 · 내줌: 오늘 본 줄 번호라 코드가 바뀌면 낡는다
   - 「핵심을 보고 정한다」 — 얻음: 결정에 닿는 사실 열 개 남짓을 화면으로 보고 정한다 · 내줌: 라운드가 하나 더 든다
3. 생성 파일(HTML 번들 같은 것)이 리뷰 diff 에 섞일 때 qg 가 어떻게 하길 바라시나요?
   - 「자동으로 빼고 알린다 (권장)」 — 얻음: 설치한 레포가 아무것도 적지 않아도 생성 파일이 리뷰 입력에서 빠지고, 무엇을 뺐는지 결과에 남는다 · 내줌: 생성 파일로 잘못 본 손코드가 리뷰 없이 지나갈 수 있다
   - 「레포가 적은 것만 뺀다」 — 얻음: 무엇이 빠지는지 레포가 정해 잘못 빠지는 일이 없다 · 내줌: 적지 않은 레포는 지금처럼 섞인다
   - 「빼지 않고 크기만 알린다」 — 얻음: 리뷰 범위가 줄지 않는다 · 내줌: 리뷰어 입력이 계속 생성 파일로 찬다
4. codex · gh 가 사용 기록을 밖으로 보내는 것을 누가 끌까요?
   - 「자기 호출은 끄고 나머지는 안내 (권장)」 — 얻음: qg 가 부르는 codex · gh 호출은 전송이 꺼진 채 돌고, 사용자가 직접 쓰는 쪽은 끄는 법을 안내받는다 · 내줌: 안내를 따르지 않으면 직접 쓰는 쪽은 계속 보낸다
   - 「안내만 한다」 — 얻음: 플러그인이 남의 도구 설정을 건드리지 않는다 · 내줌: qg 가 부르는 호출도 사용자가 끄기 전까지 보낸다
   - 「사용자 설정까지 바꾼다」 — 얻음: 한 번에 다 꺼진다 · 내줌: 플러그인이 사용자의 전역 설정 파일을 고친다

### 답
1. 위험 처분 — 「상류가 바뀐다 (권장)」 · 「효과를 잰 적 없다 (권장)」 · 「옮기는 중에 깨진다 (권장)」 · 「멈춘 상류가 통과한다 (권장)」 → S7
2. 레포 사실 — 「싣는다 (권장)」 → S8
3. 생성 파일 — 「자동으로 빼고 알린다 (권장)」 → S9
4. 사용 기록 — 「자기 호출은 끄고 나머지는 안내 (권장)」 → S10

## R4

### 지금 이해

경로 (a) — 새 조사는 없다. 앞 라운드의 답으로 닫힌 것과 남은 것을 정리했다.

- 위험 네 묶음이 모두 설계 조건이 됐다(S7): 기본 리뷰를 쓰면 실행한 판을 남기고 다시 볼 때를 정한다 · 과거 PR 실행에서 남길 기능이 판정을 얼마나 바꾸는지도 잰다 · 지휘자가 읽는 결과 파일 · 재비판 · 차등 테스트는 옮기는 동안 지킨다 · 「관리된다」 를 최근 활동으로도 본다.
- 다른 플러그인이 기대는 계약(OQ9)은 S7 의 「옮기는 동안 지킬 것으로 못박는다」 로 정해졌다 — 지킨다.
- 레포 사실은 결과물의 근거로 싣는다(S8). 생성 파일은 자동으로 빼고 무엇을 뺐는지 알린다(S9). 사용 기록 전송은 qg 가 부르는 호출에서 끄고 나머지는 안내한다(S10).
- 사용자가 짚지 않은 qg 기능 가운데 둘은 앞의 답에 이미 묶여 있다. 비밀값 스캔은 게시 통로 안에 있고(RC80) 게시는 qg 에 남는다(S6). 범위 모드는 지휘자가 부르는 길이고(RC8 · RC45) 그 계약은 지킨다(S7). 조건부 리뷰어 넷은 탐지 자리라 견주는 대상에 든다(S6). 남는 것은 자체 보안 리뷰어와 사람이 승인하는 e2e 걷기다.
- 일이 세 갈래로 갈린다: 확실한 수리(생성 파일 빼기 · 전송 끄기), 재기(과거 PR 로 탐지 구성과 남길 기능의 효과를 잰다), 잰 결과에 따른 교체 · 덜어 내기.
- 설계로 넘길 열린 질문 여섯을 발급했다(OQ13–OQ18).

조사 호출 7/60 · 이 라운드 본체 직접 0

사실로 보고 직접 답한 질문 1개 — 「다른 플러그인이 기대는 계약을 지키는가」(OQ9) → S7 이 정했다: 지킨다

### 다음 결정
OQ5: 사용자가 남길 넷으로 짚지 않은 기능의 처분 · 추천: 비밀값 스캔 · 범위 모드는 남길 것으로 못박고 보안 리뷰어 · e2e 걷기는 설계에서 다시 정한다
OQ7: 이 재검토의 산출물 모양과 옮겨 가는 길 · 추천: 확실한 수리 먼저, 재기는 따로
OQ19: 설계로 넘길 열린 질문 목록(OQ13–OQ18)이 맞는가 · 추천: 맞다

### 질문
경로 (b) — 판단. 서로 기대지 않는 결정 셋을 함께 묻는다.

1. 「남길 넷」 밖의 qg 기능 가운데, 남길 것으로 못박을 것을 고르세요. 고르지 않은 것은 남길지 덜어 낼지 설계에서 다시 정합니다. (여럿 고름)
   - 「비밀값 스캔 (권장)」 — 얻음: PR 에 올리기 전 비밀값 검사가 조건으로 남는다 · 내줌: 게시 통로를 바깥 것으로 바꾸는 길이 막힌다
   - 「범위 모드 (권장)」 — 얻음: 지휘자가 커밋 범위로 qg 를 부르는 길이 그대로 남는다 · 내줌: 범위 다섯 가지를 다루는 코드가 그대로 남는다
   - 「보안 리뷰어」 — 얻음: 보안 리뷰가 실패하면 통과시키지 않는 지금 동작이 조건으로 남는다 · 내줌: 기본 보안 리뷰(/security-review)와 견줘 볼 기회가 없다
   - 「e2e 걷기」 — 얻음: 사람이 승인하는 앱 걷기가 남는다 · 내줌: 거의 쓰지 않는 기능이라면 그 코드와 테스트가 계속 남는다
2. 일의 순서를 어떻게 잡을까요? 확실한 수리 = 생성 파일 빼기 · 전송 끄기, 재기 = 과거 PR 로 탐지 구성과 남길 기능의 효과 재기.
   - 「확실한 수리 먼저, 재기는 따로 (권장)」 — 얻음: 계기가 된 불편이 재는 일을 기다리지 않고 먼저 풀린다 · 내줌: 잰 결과로 그 자리가 다시 바뀌면 수리한 것을 또 손본다
   - 「재기 먼저, 한꺼번에」 — 얻음: 잰 결과를 보고 한 번에 고친다 · 내줌: 생성 파일 불편이 재는 일이 끝날 때까지 남는다
   - 「재기만 하고 나머지는 그 뒤에 정한다」 — 얻음: 이번 일이 작게 끝난다 · 내줌: 수리도 교체도 다음 일로 밀린다
3. 설계로 넘길 열린 질문 여섯이 맞나요? 견줄 PR 을 고르는 법과 「더 낫다」 의 기준 · 활동 잣대와 걸린 탐지 리뷰어의 대체 · 생성 파일을 알아보는 법과 뺐을 때의 판정 · 기본 리뷰를 다시 볼 때 · codex 가 기본으로 사용 기록을 보내는지 · 잰 결과가 낮으면 「남길 넷」 을 다시 여는지.
   - 「맞다 (권장)」 — 얻음: 이 여섯이 열린 채로 설계에 넘어간다 · 내줌: 빠진 질문이 있으면 설계가 그것을 추측으로 메운다
   - 「더할 것이 있다」 — 얻음: 빠진 질문을 지금 적어 넣는다 · 내줌: 라운드가 하나 더 든다

### 답
1. 남길 기능 — (답 없음 — 고른 것이 없다)
2. 일의 순서 — 「확실한 수리 먼저, 재기는 따로 (권장)」 → S11
3. 열린 질문 — 「맞다 (권장)」 → S12

## R5

### 지금 이해

경로 (a) — 새 조사는 없다. 앞 라운드에서 「남길 넷」 밖 기능을 고르는 질문에 고른 것이 없이 돌아왔다. 고르지 않은 것인지 답하지 않은 것인지 가를 수 없어 다시 묻는다.

- 일의 순서는 확실한 수리 먼저, 재기는 따로로 정해졌다(S11). 설계로 넘길 열린 질문 여섯은 맞다고 확인됐다(S12).
- 비밀값 스캔과 범위 모드는 앞 답에 이미 묶여 있다 — 게시는 qg 에 남고(S6) 지휘자가 읽는 계약은 지킨다(S7).

조사 호출 7/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ5: 사용자가 남길 넷으로 짚지 않은 기능의 처분 · 추천: 비밀값 스캔 · 범위 모드만 못박는다

### 질문
경로 (b) — 판단. 되묻기.

「남길 넷」 밖 기능(비밀값 스캔 · 범위 모드 · 보안 리뷰어 · e2e 걷기)을 고르는 질문에 고른 것이 없었습니다. 어떻게 읽을까요?
- 「비밀값 스캔 · 범위 모드만 못박는다 (권장)」 — 얻음: 앞 답(게시는 qg 에 남긴다 · 지휘자 계약은 지킨다)과 맞는 둘이 조건으로 굳고, 보안 리뷰어 · e2e 걷기만 설계가 다시 본다 · 내줌: 그 둘을 덜어 내는 길이 닫힌다
- 「넷 다 설계에서 다시 정한다」 — 얻음: 어느 것도 미리 못박지 않는다 · 내줌: 앞 답에 이미 묶인 둘까지 설계에서 다시 논의된다
- 「넷 다 못박는다」 — 얻음: 지금 기능이 모두 조건으로 남는다 · 내줌: 보안 리뷰어 · e2e 걷기를 견주거나 덜어 낼 기회가 없다

### 답
「스캔 · 범위 모드만 못박는다 (권장)」 → S13

## R6

### 지금 이해

경로 (a) — 포화 판정 1 이 낸 빈 곳 일곱을 조사 여섯(묶음 8)과 본체 직접 확인으로 봤다.

[spec-distill] 포화 판정 1/5: 아직 — 빈 곳 7개, 다음: codex 가 기본으로 사용 기록을 보낸다는 공식 문서 문장을 원문으로 다시 열고, 보내는 칸이 무엇인지 확인한다 · 조사 호출 7/60

- 판정자가 본 조사별 영향과 본체가 적어 둔 표시가 다르다 — 판정자는 조사 1–6 도 결정을 움직였다고 봤고 본체는 「바꾼 결정 없음」 으로 적었다. 멈춤은 판정자의 것을 따랐다.
- 앞 라운드들의 「조사 호출 8/60」 은 잘못 센 것이고 7 이 맞다. 기록을 고쳤다.
- 조사 여섯을 한 묶음으로 함께 띄웠다 — 빈 곳 일곱이 서로 기대지 않는 질문이다. 보안 리뷰어 · 앱 걷기 대조는 양쪽 논거가 아니라 사실 대조라 만든 조사로 보냈다.

codex 의 사용 기록 전송(OQ17 · OQ8)
- codex 는 기본으로 사용 기록을 보낸다 — 공식 문서 문장과 `codex exec` 코드의 기본값 상수(0.174.0 · 0.118.0 모두 true)가 같다. 코드 두 줄은 본체가 원문으로 확인했다(조사 18).
- 보내는 길은 둘이다 — 지표(ab.chatgpt.com 의 OTLP 주소)와 분석 이벤트. 둘 다 `analytics.enabled=false` 로 꺼지고, 호출 한 번에 `-c` 로 넘기면 다른 설정보다 앞선다(문서의 우선순위 목록).
- 분석 이벤트의 칸은 스레드 · 세션 · 턴 id, 모델, 토큰 수, 단계별 소요 시간, 오류 종류 등이다. 프롬프트 글 칸은 보이지 않고 명령 실행 이벤트에 파일 경로 칸(`script_path`)이 있다(조사만 봄 — 본체가 그 파일을 확인하지 않았다).
- OTel 로그 · 추적 내보내기는 기본으로 꺼져 있고, 피드백 올리기는 사용자가 `/feedback` 을 쓸 때다.
- 확인 못 함 — `codex exec` 가 시작할 때 업데이트를 확인하는지 · ChatGPT 로그인일 때 작업공간 관리 설정을 받아 오는 요청 · 사용자 설정에 적힌 OTLP 내보내기를 `-c` 가 덮는지 · 환경 변수로 끄는 길(공식 환경 변수 목록에 없다).
- devbrew 가 codex 를 부르는 자리는 셋이고(qg 코드 리뷰 · qg 산출물 비평 · 문서 리뷰 엔진) 셋 다 전송을 끄는 설정을 넘기지 않는다(RC85 · RC86 · RC87). 문서 리뷰 엔진의 호출은 shared 에 있고 spec-distill 이 링크로 싣는다.
- 판정 1 이 조건부로 짚은 질문(호출에서 못 끄는 전송이 남으면 codex 를 빼는가)은 열리지 않는다 — 확인된 두 길은 꺼진다. 확인 못 한 요청은 위험 줄로 보낸다.

과거 PR 로 견주는 방법(OQ13 · OQ18)
- 공개 벤치마크가 정답을 만드는 길은 넷이다 — 사람이 검증한 골든 코멘트 · 리뷰 뒤 개발자가 실제로 고친 것 · 머지 뒤 수정 커밋에서 결함을 들인 PR 을 거슬러 찾기 · 심은 결함. 지적과 정답을 맞대는 일은 거의 다 모델 판정이고, 판정 모델에 따라 점수가 달라진다고 스스로 적는다(조사만 봄).
- 한 저장소가 자기 PR 로 견줄 때 공개된 실무 — 되돌린 PR 을 후보로 삼는다 · 그 PR 의 base 커밋으로 체크아웃해 뒤의 수정이 새지 않게 한다 · 모델 출력을 보기 전에 정답을 먼저 적는다 · 케이스당 한 번은 거친 신호다. 같은 PR 에 두 구성을 돌리는 쌍 비교가 분산을 줄인다(조사만 봄).
- 부품 하나만 빼서 같은 표본으로 견준 코드 리뷰 실험(재검증 단계 · 다른 모델 계열 · 테스트 실행)은 찾지 못했다. 가장 가까운 한 논문에서는 다른 모델을 섞은 묶음의 이득이 같은 모델 묶음보다 작았다(한 점 자료 · 조사만 봄).
- 레포에 재생 기록이 하나 있다 — 2026-10-09 에 고친 커밋 8개를 되돌린 diff 로 리뷰 층을 다시 돌려 8건 중 8건(하위 결함 20건 중 19건)을 잡았고, 한 건은 codex 혼자 막는 지적으로 냈다. 1차는 고친 커밋의 주석 · 테스트가 답을 흘렸다고 스스로 적었고, 재현 입력은 남기지 않았다(RC122).
- 레포 이력(본체가 직접 셈) — 2026-06-07 이후 머지 704건 · `fix/` 브랜치 머지 51건 · 되돌림 5건.
- 보관된 qg 실행 결과가 102건 있다(2026-11-22 – 2026-12-07) — 메인 체크아웃의 git 이 무시하는 폴더에만 있다(RC116). 추적되는 리뷰 기록은 37건이다(RC115). 판정이 있는 101건은 defect 70 · clean 20 · not-certified 11 이고, 차등 테스트가 새 실패를 낸 실행은 1건, 낮춘 지적은 32건 실행에 68행, 살아남은 지적의 낸 곳에 codex 가 있는 실행은 15건이다(RC117 · RC118 · RC119 — 본체가 다시 세어 같은 수).
- 그 기록으로 셀 수 없는 것 — codex 가 돌지 못한 실행 수(결과 파일에 칸이 없다 · 설계문서의 자유 글에만 남는다)와 재비판이 기각한 지적 수(실행 임시 폴더에만 남는다).

탐지 리뷰어 후보의 활동(OQ14)
- pr-review-toolkit — 커밋 일곱 가운데 내용을 바꾼 것은 둘이고 마지막이 2026-04-28 이다(223일 전). 제목에 이름이 든 이슈 11건이 모두 열려 있고 관리자 응답이 없다(이슈는 조사만 봄 · 커밋 목록은 본체 확인).
- code-review 플러그인 — 이 저장소에서 쌓인 내용 변경이 없다(2026-10-26 은 다른 저장소에서 옮겨 온 커밋). feature-dev — 내용 변경이 없고, 리뷰 agent 가 Bash 없이 git diff 를 돌리라는 지시를 받는다는 이슈가 응답 없이 열려 있다(조사만 봄).
- claude-security — 내용 커밋 8건, 마지막 2026-11-25. 기본 `/code-review` — 최근 6개월 changelog 에서 25개 판 이상이 이 명령을 고쳤다(하한 · 조사만 봄).
- 공개 잣대 — OpenSSF Scorecard 의 Maintained 는 직전 90일에 주당 커밋 1건과 관리자의 이슈 참여를 보고, 커밋이 무엇을 바꿨는지는 보지 않는다. CHAOSS 는 재는 법만 정하고 수치 기준이 없다. npm · PyPI · GitHub 보관은 저자의 선언이다(조사만 봄).

생성 파일을 알아보는 표지와 레포의 자리(OQ15)
- 바깥 도구가 쓰는 표지는 셋이다 — 이름 · 경로 규칙, 내용 검사(머리 주석 · `.js`/`.css` 의 평균 줄 길이 110자), `.gitattributes` 속성(`linguist-generated` — `git check-attr` 로 읽는다). 표지가 없는 번들 HTML 한 파일은 이 규칙들에 걸리지 않는 것으로 보인다(조사의 추론).
- 파일 안 표지를 「신뢰하지 않는 표지」 로, 관리자가 정한 경로를 「신뢰하는 표지」 로 가르는 도구가 있다(Phorge · 조사만 봄).
- qg 에는 뺀 것을 다루는 선례가 둘 있다 — 문서 경로 제외는 알리기만 하고 판정을 바꾸지 않으며(전부 빠지면 `not-certified (scope-empty)`), 바이너리로 보인 경로는 `error-axis` 로 clean 을 막는다(RC93 · RC95). 리뷰 대상이 제외 설정을 바꾸면 기본 목록으로 돌아가는 장치가 있다(RC91).
- 판정 어휘는 닫혀 있고 뺀 파일 칸이 없으며, PR 코멘트에는 뺀 경로를 실을 자리가 없다(RC96 · RC97). 레포에 `.gitattributes` 가 없다(RC99).

자체 보안 리뷰어 · 앱 걷기와 기본 기능(OQ20)
- 기본 `/security-review` — origin 기본 브랜치와의 diff 만 보고 인자를 받지 않는다. origin/HEAD 가 없으면 시작 전에 멈춘다. 2.1.323 부터 실행 전에 묻는다. 본문이 디스크에 있는지는 확인 못 함(조사만 봄).
- claude-security 0.13.1 — 브랜치 · PR · 커밋을 스캔하고 독립 검증자를 거친다. 같은 코드에 결과가 달라질 수 있다고 적고, 확인 뒤에만 돌며, dynamic workflows 가 필요하다. 호출자가 만든 diff 를 받는 길은 문서에 없다(조사만 봄).
- 앱을 띄워 확인하는 기본 기능 — `/run` · `/verify` · `/run-skill-generator` 가 문서에 있고 설정 없이 돈다고 적는다. 기록한 방법을 레포의 `.claude/skills/` 에 쓴다. 사람 승인 자리 · 결과 꼴 · 띄우지 못했을 때의 출력은 문서에 없다(조사만 봄). 이 세션의 목록에는 `run` 과 `security-review` 가 있다(조사 18).
- 자체 보안 리뷰어는 122줄이고 도구는 읽기 셋, 늘 부르며 실패하면 `not-certified (angle-absent)` 다(RC100 · RC102 · RC104). 앱 걷기는 SKILL 절 약 174줄 · 규칙 157줄 · 스크립트 372줄 · 테스트 1,036줄 · fixture 296줄이다(RC106 · RC111).
- 보관된 101건 실행은 모두 「e2e 안 함」 이다(RC117) — 지휘자가 부른 실행은 범위 모드라 구조상 걷지 않는다(RC106).

다시 볼 때와 판 기록(OQ16)
- Claude Code 판은 의존 표에 「기록」 으로만 있고 진입에서 확인되지 않아, 깔린 판이 달라져도 신호가 없다(RC123 · RC124). 결과 파일과 PR 코멘트에 그 실행의 Claude Code · codex · 리뷰어 플러그인 판을 싣는 칸이 없다(RC127).

- 대체됨: codex 가 기본으로 사용 기록을 보내는지는 공식 문서에서 확인 못 함 → 기본으로 보낸다 — 공식 문서 문장과 `codex exec` 코드의 기본값이 같다 (조사 12 · 조사 18)
- 대체됨: 남길 기능의 효과를 잰 적이 없다 → 리뷰 층 전체로는 한 번 잰 기록이 있다(2026-10-09 · 고친 커밋 8건 재생) — 부품을 하나씩 빼서 잰 적은 없다 (조사 17)
- 대체됨: pr-review-toolkit 은 최근 6개월에 커밋 1건이 있다 → 그 1건은 판 문자열만 바꿨고 내용 변경은 0건이다 — 마지막 내용 변경은 2026-04-28 (조사 14 · 조사 18)

- 확인 RC85 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \`(249행) — 넘기는 설정은 project_doc_max_bytes · 웹 끔 둘 · --json 이고 전송을 끄는 설정이 없다
- 확인 RC86 — 확인 — plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh#`codex exec - \`(139행) — 같은 인자 묶음이고 전송을 끄는 설정이 없다
- 확인 RC87 — 확인 — shared/docreview/scripts/run_docreview_codex_reviewer.sh#`codex exec - \`(489행) — 전송을 끄는 설정이 없다. plugins/spec-distill/scripts/ 의 같은 이름은 이 파일을 가리키는 링크다
- 확인 RC88 — 확인 — shared/codex/detect_codex.sh#`codex --version`(101행) — 판 바닥 0.118.0(122행) · 0.120.0–0.120.2 막음(110행) · 인증 셋 중 하나(79행). runner_common.sh 는 `codex exec` 를 두지 않는다고 적는다(109행)
- 확인 RC89 — 확인 — shared/codex/runner_common.sh#`codex_profile_name()`(110행) — 프로필 이름은 사람이 설정에 적었을 때만 생긴다. 「`-c` 가 프로필보다 앞선다」 는 문서의 우선순위에서 미룬 것이고 실행으로 재지 않았다
- 확인 RC90 — 확인 — plugins/quality-gates/scripts/doc_paths.py#`def select`(177행) — 경로를 빼는 규칙은 이 파일 하나이고 기본 패턴은 README* · CHANGELOG*(36행), 문서 형식이면서 모델이 읽는 파일이 아닐 때만 뺀다(185행). 생성 파일 규칙은 없다
- 확인 RC91 — 확인 — plugins/quality-gates/scripts/doc_paths.py#`default-settings-changed`(241행) — 리뷰하는 변경이 그 설정 키를 바꾸면 기본 목록으로 돌아간다. 머리 주석이 「리뷰 범위를 정하지 못하게」 라고 적는다(7행)
- 확인 RC92 — 확인 — plugins/quality-gates/scripts/review-diff.sh#`doc_paths.py" select`(426행) — 경로 목록 → 제외 고르기 → 접두 경로 되살리기 → 남길 경로를 `:(literal)` 로 적어 diff 만들기 → 바이너리 가리기 순서다. 뺀 수는 stdout `excluded:` 에 나온다(151행)
- 확인 RC93 — 확인 — plugins/quality-gates/scripts/review-diff.sh#`say_binary`(463행) — 「Binary files … differ」 줄이 실제로 있을 때만 세고(618–622행), 걸리면 `degraded: yes` 를 낸다(662행). `--text` 를 붙이지 않는다(130행)
- 확인 RC94 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「바이너리로 보여 내용 없이 든 바뀐 경로」(282 · 778행) — 리뷰하지 못한 항목이 있으면 `--reason error-axis` 를 싣는다
- 확인 RC95 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「리뷰에서 뺀 경로」(293행) — 문서 경로 제외는 공시 한 줄이고, 전부 빠지면 「리뷰할 diff 가 비었다」 로 scope-empty 로 간다(297행). verdict.py 는 `--excluded` 를 받지 않는다(308–309행)
- 확인 RC96 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「경로 목록은 옮기지 않는다」(1355행) — 결과 파일의 문서 경로 절은 요약 줄만 옮기고, PR 코멘트는 이해글과 판정 줄뿐이다(1531행)
- 확인 RC97 — 확인 — plugins/quality-gates/scripts/verdict.py#`REASONS`(26–39행) — 사유는 열둘로 닫혀 있고 생성 파일 · 뺀 파일을 뜻하는 사유가 없다
- 확인 RC98 — 확인 — plugins/quality-gates/tests/test_review_diff.sh#`case_binary_attr_not_reviewed()`(126행) — 바이너리 · 문서 제외 · 인증 막기 케이스가 이 파일에 있고(222 · 783 · 1267행), `--excluded` 거절은 test_v1_verdict_line.sh 152–154행, 판정 펜스의 제외 자리 부재는 test_verdict_no_reread.sh 144행이 잠근다
- 확인 RC99 — 확인 — plugins/quality-gates/scripts/review-diff.sh#`GITD=(`(136행) — plugins · shared 의 추적 파일에 linguist · @generated 가 0건이고 qg 스크립트 · skill 에 minif · package-lock 이 0건이다. 추적되는 `.gitattributes` 는 없다
- 확인 RC100 — 확인 — plugins/quality-gates/agents/security-reviewer.md#`tools: Read, Grep, Glob`(6행) — 입력 칸은 다섯이고(7행 아래) 파일은 122줄이다
- 확인 RC101 — 확인 — plugins/quality-gates/agents/security-reviewer.md#`## Hunt categories`(53행) — 읽지 못하면 `QG_INPUT_UNREADABLE:` 한 줄만 낸다(36 · 92행). 웹 도구가 없다는 문장이 의존 매니페스트 항목에 있다(66행)
- 확인 RC102 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「늘 부른다」(448행) — 구성표의 보안 행이 「항상」 이다(383행)
- 확인 RC103 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「**칸 사본**」(409행) — 호출 앞에 `qg_nonce.py attach` 가 사본을 만들고(418–419행) 응답은 `check-reviewer` 가 대조한다(550행)
- 확인 RC104 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#「**fail-closed 의 뜻**」(474행) — 두 번째 시도도 실패하면 `security: absent(source-failed)` 이고 판정은 `not-certified (angle-absent)` 다. angles.py 30행 · synthesize_findings.py 1009행 · verdict.py 33행이 받친다
- 확인 RC105 — 확인 — plugins/quality-gates/tests/test_security_reviewer_persona.sh#파일 줄 수 — 148 · 37 · 205줄과 fixture 세 파일이 맞다. `security-reviewer` 문자열은 본체가 세면 추적 파일 31개 · 203줄이다(주장은 32개 · 215회 — 세는 단위가 다르다)
- 확인 RC106 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`## e2e`(930행) — 절은 930행에서 E6 결과 줄 펜스(1100행) 뒤까지이고, 최종 판정 펜스는 그 줄이 비면 exit 4 다(1200행). 범위 모드는 걷지 않은 실행으로 E6 만 돈다(1120행)
- 확인 RC107 — 확인 — plugins/quality-gates/references/e2e.md#「걸을 도구」(27행) — API · CLI 는 Bash 로, 웹 UI 는 접근성 트리 스냅숏을 주는 브라우저 도구가 있을 때만 걷는다(28–30행). 파일은 157줄이다
- 확인 RC108 — 확인 — plugins/quality-gates/references/e2e.md#「승인이다」(54행) — 고른 시나리오가 부팅 명령 실행의 승인이고 추천을 달지 않는다(57행). 게이트 선택지는 판정안마다 정해져 있고(105–107행) 뒤집으면 `e2e-flip.md` 에 적는다(154행)
- 확인 RC109 — 확인 — plugins/quality-gates/scripts/e2e-state.sh#`cmd_propose`(315행) — 하위명령 다섯(363행) · 포트가 이미 열려 있으면 `boot-failed: port-in-use`(240행) · 새 세션으로 띄움(248행) · 시작 시각 대조(294–297행) · kill switch 면 exit 3(21 · 57행). 파일은 372줄이다
- 확인 RC110 — 확인 — plugins/quality-gates/scripts/verdict.py#`E2E_STATES`(42–43행) — 여덟 값이고 `fail` 만 defect(46행), 미확인 · 무효는 사유 `e2e-unconfirmed`(45행)다
- 확인 RC111 — 확인 — plugins/quality-gates/tests/test_e2e_state.sh#파일 줄 수 — 451 · 384 · 129 · 72줄, fixture 여덟 파일 296줄, e2e.md 157줄, e2e-state.sh 372줄, e2e-scenarios.md 197줄이 모두 맞다
- 확인 RC112 — 확인 — plugins/quality-gates/switches.md#`DEVBREW_QUALITY_GATES_DISABLE_E2E`(18행) — 은퇴 행이고 실행을 막으려면 차등 테스트 끄기 변수를 쓰라고 적는다
- 확인 RC113 — 확인 — plugins/quality-gates/.claude-plugin/plugin.json#`"version": "19.1.0"`(4행) — 의존 표의 claude-code 행은 2.1.332 · 기록, pr-review-toolkit 행은 판 없이 기록이다(dependencies.md 17–18행)
- 확인 RC114 — 확인 — plugins/quality-gates#telemetry · analytics 검색 — 추적 파일에 telemetry 는 tests/e2e-scenarios.md 190행 한 건이고 analytics 는 0건이다
- 확인 RC115 — 확인 — docs/superpowers/roadmaps/*/reviews/*.md#`- qg 판정:` — 추적되는 기록 37건(로드맵 여섯), 판정은 defect 26 · clean 5 · not-certified 6(silent-drop 5 · scope-empty 1), 차등 새 실패가 0 이 아닌 것 1건, 37건 모두 「e2e 안 함」 — 본체가 다시 세어 같은 수
- 확인 RC116 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#「셸 복사한다」(199행) — 보관 사본은 메인 체크아웃의 `.claude/spec-distill/conductor/` 아래에 있고 `.gitignore` 219행이 막는다. result.md 는 102건이고 한 건은 판정이 없다
- 확인 RC117 — 확인 — (추적 안 됨) 메인 체크아웃 `.claude/spec-distill/conductor/*/files/report/qg-*/result.md`#`qg:` 줄 — 101건이 defect 70 · clean 20 · not-certified 11(silent-drop 10 · scope-empty 1), 차등 새 실패 1건, angle-absent 5건, 모두 「e2e 안 함」, 판정이 겹쳐 쌓인 파일 없음 — 본체가 다시 세어 같은 수. 설계문서 두 줄의 「재비판은 … 적용되지 않았다」 도 그 자리에 있다(test-prune-design 463 · 467행)
- 확인 RC118 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`printf '\n## 지적\n\n'`(1374행) — 결과 파일에는 지적 표와 낮춘 표만 옮긴다(1374–1375행). 처분 줄은 render_disposition.py 39행이 내고 결과 파일로 가지 않는다. 낮춘 지적은 32건 실행 68행이다(본체 셈)
- 확인 RC119 — 확인 — plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md#`session_id` · `started_at`(17–18행) — 머리말은 그 둘뿐이고 codex 실행 여부 · 도구 판 칸이 없다. codex 를 건너뛰면 화면 배너로만 알리고(SKILL.md 605행), 다른 모델 계열 각도는 판정을 막는 집합에 없다(angles.py 26–30행). 낸 곳에 codex 가 있는 보관 사본은 15건이다(본체 셈)
- 확인 RC120 — 확인 — docs/superpowers/specs/2026-11-26-test-prune-design.md#「codex 는 사용 한도로 돌지 못했다」(458 · 463 · 467 · 469 · 470행) — 설계문서 지휘 기록에 자유 글로 남는다. 줄 수는 낱말에 따라 달라지는 하한이다 — 본체의 정규식으로는 판정 줄 45줄 가운데 못 돎 32줄(파일 14개) · 돌았다 5줄(주장은 34줄 · 파일 15개 · 5줄)
- 확인 RC121 — 미확인 — docs/superpowers/intent/*.audit.md · docs/superpowers/interview/*.audit.md#`- degrade:` — 든 예 가운데 이번 의도 싱크의 기록 한 건만 앞서 확인했다(RC76). 나머지 목록과 재비판 기각 표는 다시 열어 보지 않았다
- 확인 RC122 — 확인 — docs/superpowers/specs/2026-10-09-qg-v10-c2-replay-record.md#「confirm 73 · raise 5 · reject 1 · lower 1」(103행) — 8건 중 8건 · 하위 결함 20건 중 19건(107행), 한 건은 codex 단독(109행), 재현 입력은 남기지 않았다(73 · 131행)
- 확인 RC123 — 확인 — shared/deps/check_deps.py#`if row["strength"] == "멈춤":`(336행) — 「기록」 행은 판이 달라도 통과 목록으로 간다(340–341행). qg 진입은 `--need python,git,gh` 만 싣는다(SKILL.md 36행). claude 판을 재는 곳은 measure 다(240행)
- 확인 RC124 — 확인 — plugins/quality-gates/dependencies.md#`| claude-code | 2.1.332 | 2026-11-26 | 기록 |`(17행) — spec-distill(20행) · project-init(16행)도 같은 기록 행이다. 판 칸은 measure 가 쓴다는 문장뿐이고(8행) 언제 다시 잴지는 적혀 있지 않다
- 확인 RC125 — 확인 — docs/superpowers/specs/2026-10-20-dependency-portability-design.md#「Claude Code 판은 기록만」(216행) — `claude --version` 이 실행 중인 판과 다를 수 있어 판정에서 뺐다. 실행 판 대조는 플러그인 자기 판이 맡는다(168행)
- 확인 RC126 — 확인 — plugins/spec-distill/dependencies.md#「확인한 판 — Claude Code 2.1.296 – 2.1.327.」(27행) — 세션 기록 칸이 바뀌면 「확인 못 함」 으로 멈춘다(29행). check_deps.py 가 재지 않는다(24행)
- 확인 RC127 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`comment-head.md"; printf`(1531행) — 결과 파일과 PR 코멘트에 도구 판 칸이 없다. detect_codex.sh 는 `codex_version:` 을 stdout 으로만 낸다(145행). 설계문서의 손으로 적은 판 줄은 한 건만 봤다(test-prune-design 456행 「19.0.1」)
- 확인 RC128 — 확인 — (추적 안 됨) 메인 체크아웃 `…/files/report/qg-E2-premerge-pr341-2026-11-26/result.md`#`| 심각도 | 위치 | 내용 | 낸 곳 |`(39행) — 지적 표에 낸 곳 칸이 있다

조사 호출 13/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ21: devbrew 가 부르는 codex 호출 세 자리 가운데 어디까지 사용 기록 전송을 끄는가 · 추천: 세 자리 모두 끈다
OQ17: codex 가 기본으로 사용 기록을 보내는가 · 무엇을 보내는가 · 추천: 없음 — 사실로 확인돼 위 결정의 답으로 함께 닫는다

### 질문
경로 (b) — 판단.

codex 는 기본으로 사용 기록을 OpenAI 로 보내고, 부를 때 설정 하나를 넘기면 꺼집니다. devbrew 가 codex 를 부르는 자리는 셋입니다(qg 코드 리뷰 · qg 산출물 비평 · spec-distill 문서 리뷰). 어디까지 끌까요?
- 「세 자리 모두 끈다 (권장)」 — 얻음: devbrew 가 부르는 codex 는 어디서든 사용 기록을 보내지 않는다 · 내줌: 코드 리뷰만 다루기로 한 범위가 spec-distill 과 공유 스크립트까지 넓어져 그 플러그인도 판을 올린다
- 「qg 두 자리만 끈다」 — 얻음: 이번 일이 qg 플러그인 안에 머문다 · 내줌: 문서 리뷰가 부르는 codex 는 계속 사용 기록을 보낸다
- 「코드 리뷰 한 자리만 끈다」 — 얻음: 「코드 리뷰만」 으로 정한 범위 그대로다 · 내줌: 산출물 비평과 문서 리뷰가 부르는 codex 는 계속 사용 기록을 보낸다

### 답
「세 자리 모두 끈다 (권장)」 → S14

## R7

### 지금 이해

경로 (a) — 새 조사는 없다. 포화 판정 2 가 「아직」 을 냈고 빈 곳 하나가 앞 판정과 겹친다.

[spec-distill] 포화 판정 2/5: 아직 — 빈 곳 7개, 다음: 설치된 codex 로 실제로 돌려, 끄는 설정을 넘겼을 때 남는 요청이 있는지 확인한다 · 조사 호출 13/60

- codex 를 부르는 세 자리 모두에서 사용 기록 전송을 끈다(S14).
- 겹친 빈 곳 — 생성 파일 표지를 믿을 수 있는가(닿는 결정 OQ15 · 장치 레포 조사). 판정 1 과 닿는 결정 · 장치가 같다. 규약대로 혼자 다시 돌리지 않고 묻는다.
- 나머지 빈 곳 여섯 — codex 를 실제로 돌려 남는 요청 확인 · 범위 모드가 아닌 실행의 앱 걷기 사용 수 · 견줄 표본의 크기 · 탐지 리뷰어를 들여와 직접 관리하는 갈래 대 기본 리뷰 · 다시 볼 때의 바깥 신호 · codex 와 gh 의 최소 판.
- 판정이 새로 짚은 질문 둘 — ① codex 의 최소 판 0.118.0 이 보안 수정(0.131.0) 전 판이고 gh 의 잰 판 2.88.1 도 보안 수정 판(2.93.0)보다 낮다(조사 4 — 조사만 봄). 이를 다루는 결정이 없다. ② qg 결과 파일에 codex 가 돌았는지 · 어느 도구 판이었는지 칸이 없어 지금 기록으로는 구성별 효과를 가를 수 없다(RC119 · RC127).
- 판정자가 본 조사별 영향과 본체 표시가 다르다 — 판정자는 조사 17 이 OQ20 도 움직이고 결과 파일 칸 질문을 열었다고 봤고, 조사 18 은 OQ20 을 움직였다고 봤다(본체는 OQ17). 멈춤은 판정자의 것을 따랐다.

조사 호출 13/60 · 이 라운드 본체 직접 0

### 다음 결정
결정 번호 없음 — 포화 판정 2 의 겹친 빈 곳 처분 · 추천: 포화로 보고 종료
결정 번호는 답을 받은 뒤 붙인다 — 판정이 새로 짚은 질문 둘을 설계로 넘길 열린 질문에 더하는가 · 추천: 둘 다 더한다

### 질문
경로 (b) — 판단. 서로 기대지 않는 결정 둘을 한 번에 묻는다.

1. 두 번째 판정도 「아직」 이고, 빈 곳 일곱 가운데 하나(생성 파일 표지를 믿을 수 있는가)가 앞 판정과 겹칩니다. 어떻게 할까요?
   - 「포화로 보고 종료 (권장)」 — 얻음: 지금까지 확인한 것으로 결과물을 쓰고, 남은 확인(codex 를 실제로 돌려 보기 · 표본 크기 · 표지 신뢰)은 위험과 열린 질문으로 설계에 넘긴다 · 내줌: 남은 확인 가운데 하나가 정한 것을 뒤집으면 설계에서 되돌아와야 한다
   - 「한 번 더 조사」 — 얻음: 빈 곳 일곱을 한 묶음 더 조사해 확인한 뒤 판정을 다시 받는다 · 내줌: 조사 여섯 번쯤과 판정 한 번이 더 들고, 판정이 또 「아직」 을 낼 수 있다
   - 「컨텍스트 쌓기 종료」 — 얻음: 여기서 멈춘다 · 내줌: 결과물을 완성하지 않아 설계로 넘길 정리된 글이 없다
2. 판정이 새로 짚은 질문 둘을 설계로 넘길 열린 질문에 더할까요? ① codex · gh 의 최소 판을 보안 권고에 맞춰 올리는가 ② qg 결과 파일에 codex 실행 여부와 도구 판을 적는 칸을 더하는가
   - 「둘 다 더한다 (권장)」 — 얻음: 조사에서 드러난 두 사실(최소 판이 보안 수정 전 판 · 지금 기록으로는 구성을 가를 수 없음)을 설계가 다룬다 · 내줌: 열린 질문이 여섯에서 여덟으로 늘어 설계가 길어진다
   - 「기록 칸만 더한다」 — 얻음: 재기에 바로 닿는 것만 넘긴다 · 내줌: 최소 판 문제는 이번 일에서 다뤄지지 않는다
   - 「더하지 않는다」 — 얻음: 열린 질문이 여섯 그대로다 · 내줌: 두 사실이 설계에 닿지 않을 수 있다

### 답
1. 겹친 빈 곳 처분 — 「포화로 보고 종료 (권장)」 → S15
2. 새로 짚은 질문 둘 — 「둘 다 더한다 (권장)」 → S16 (OQ22 · OQ23 으로 연다)

## R8

### 지금 이해

경로 (a) — 새 조사는 없다. 끝맺음의 분해 판단이다.

- 따로 승인할 수 있는 덩어리 5 — 생성 파일 자동 제외와 알림(S9 · OQ15 · RC90) / codex · gh 사용 기록 전송 끄기와 안내(S10 · S14 · RC85 · RC86 · RC87) / codex · gh 최소 판 올리기(OQ22 · RC60 · RC55) / 과거 PR 로 재기와 결과 파일 기록 칸(S6 · S11 · OQ13 · OQ18 · OQ23 · RC119 · RC122) / 잰 결과에 따른 탐지 리뷰어 교체, 보안 리뷰어 · 앱 걷기 처분(OQ14 · OQ16 · OQ20 · RC78)
- 파일 영역 4 — plugins/quality-gates/ ← RC85 · RC90 · RC119 / shared/ ← RC87 · RC60 / plugins/spec-distill/ ← RC116 · RC74 / docs · project-init 안내 ← RC53 · RC15
- 사용자 원문 갈래 4 — S1 · S2 · S6 / S1 · S9 / S10 · S14 / S11
- 권고: 나누는 게 좋아 보인다 — 수리 먼저 · 재기는 따로(S11)로 이미 정했고, 교체 덩어리는 재기 결과가 나와야 설계할 수 있다.

조사 호출 13/60 · 이 라운드 본체 직접 0

### 다음 결정
결정 번호 없음 — 분해 판단(spec 하나로 · 나눈다) · 추천: 나눈다

### 질문
경로 (b) — 판단.

신호 셋 — 덩어리 5 · 파일 영역 4 · 원문 갈래 4. 이 일을 어떻게 진행할까?
- 「나눈다 — 확정 뒤 로드맵 잡기로 (권장)」 — 얻음: brief 를 확정해 커밋한 뒤 로드맵 잡기에서 에픽 표를 짜 덩어리마다 따로 승인한다 — 수리 둘은 먼저 가고 교체는 재기 결과를 본 뒤 설계한다 · 내줌: 작은 일이면 로드맵과 묶음 파일만 늘려 과하게 나눈 셈이 된다
- 「spec 하나로」 — 얻음: brief 하나를 brainstorming 하나로 바로 넘겨 빨리 시작한다 · 내줌: 따로 승인할 덩어리가 있어도 한 설계에 묶여 뒤늦게 쪼개야 한다

### 답
「나눈다 — 확정 뒤 로드맵 잡기로 (권장)」 → S17

## R9

### 지금 이해

결과물 리뷰 1라운드의 게이트다(컨텍스트 쌓기 라운드가 아니다 — 새 조사는 없다). 리뷰가 정할 것 넷과 고칠 곳 여덟을 냈다.

- 고칠 곳 가운데 하나가 열린 질문을 더했다 — OQ6 의 답(S9)은 생성 파일만 다뤄, 생성 파일이 아닌 큰 diff 를 OQ24 로 열었다.
- OQ14 · OQ15 의 문구를 고쳤다 — OQ14 는 교체를 전제하지 않게, OQ15 는 사용자가 본 예와 기준 커밋 쪽 규칙을 담게.

### 다음 결정
결정 번호 없음 — 리뷰 엔진의 결정 넷(D1.1 · D1.2 · D1.3 · D1.4, audit §8)

### 질문
경로 (b) — 판단. 리뷰 엔진의 게이트 질문 넷(본문은 엔진의 질문 재료 그대로 — 전문은 리뷰 원장의 gate-r1.md).

### 답
1. gh 전송 범위 — 「고친다 — devbrew 전체 gh 호출 (권장)」 → S18
2. 생성 파일 — 「고친다 — 기준 커밋 규칙만 믿는다 (권장)」 → S19
3. 제3자 기준 — 「고친다 — 쓰는 모델 제공자는 제외 (권장)」 → S20
4. 밖에서만 — 「고친다 — 「만」을 두고 근거를 단다 (권장)」 → S21

## R10

### 지금 이해

결과물 리뷰 2라운드의 게이트다(새 조사는 없다). 1라운드에 정한 넷은 반영이 확인됐고, 리뷰가 정할 것 하나와 고칠 곳 다섯을 냈다. 재비판이 지적 하나를 기각했다.

- 고칠 곳 가운데 하나가 열린 질문을 더했다 — superpowers 의 로고 불러오기를 끄는가(OQ25).
- OpenAI 의 codex 플러그인을 「기준에 걸려 뺀 것」 에서 후보 쪽 [중립] 으로 옮겼다 — 사용자 기준 넷에 걸리지 않는다.

### 다음 결정
결정 번호 없음 — 리뷰 엔진의 결정 하나(D2.5, audit §8)

### 질문
경로 (b) — 판단. 리뷰 엔진의 게이트 질문 하나(본문은 엔진의 질문 재료 그대로 — 전문은 리뷰 원장의 gate-r2.md).

### 답
gh 경계 — 「고친다 — 안내 글 명령에도 붙인다 (권장)」 → S22

## 위험 줄 대기

- 위험 — 숨은 가정: 생성 파일 문제가 기본 리뷰로 옮기면 사라진다고 본다. 기본 리뷰 문서에도 생성 파일 제외 · 크기 한도가 없고, 입력이 길어지면 성능이 떨어진다는 측정은 도구를 가리지 않는다. 교체 결정 안에서 이 문제가 답 없이 닫힐 수 있다 — https://code.claude.com/docs/en/code-review-local · https://trychroma.com/research/context-rot · https://arxiv.org/html/2510.05381v1
- 위험 — 숨은 가정: 기본 리뷰는 고정된 기능이라 맡기면 유지 부담이 준다고 본다. 본문이 디스크에 없어 판을 고정하거나 테스트할 수 없고, 2026년에 이름 · 스스로 시작하는 방식 · 보고 범위가 바뀌었다. 유지 부담이 「고정할 수 없는 상류를 따라가는 부담」 으로 바뀐다 — https://code.claude.com/docs/en/code-review-local · https://code.claude.com/docs/en/changelog
- 위험 — 숨은 가정: 남길 넷은 효과가 증명된 기능이라 형태만 옮기면 된다고 본다. 넷 모두 측정이 아니라 기능 목록으로 보존 대상이 됐고, 다른 계열 리뷰어와 출처 가리기의 효과는 바깥 연구가 엇갈린다 — https://arxiv.org/pdf/2610.01471 · https://github.blog/ai-and-ml/github-copilot/more-agents-fewer-blind-spots-inside-github-copilot-code-review/ · https://arxiv.org/pdf/2611.18616 · https://arxiv.org/html/2512.05379v1
- 위험 — 숨은 가정: 리뷰 품질은 qg 와 바깥 후보를 나란히 읽으면 견줄 수 있다고 본다. 같은 데이터로 재지 않으면 「어느 쪽이 완성도가 높은가」 는 문서와 별 개수의 인상 비교가 된다 — https://arxiv.org/abs/2606.15689 · https://github.com/withmartian/code-review-benchmark
- 위험 — 숨은 가정: 회사 소유면 관리되고 개인 소유면 위험하다고 본다. 조직 소유인 codex 플러그인은 다섯 달째 커밋이 없고 개인 계정인 superpowers 는 활발하다. 소유로 거르면 멈춘 상류가 회사 이름 뒤로 통과한다 — https://github.com/openai/codex-plugin-cc
- 위험 — 숨은 가정: 사용 기록 전송은 설정 하나로 끄면 꺼진 채로 남는다고 본다. gh 는 판이 오르며 기본값이 켜짐으로 바뀌었고 확장 기능은 끄는 변수 밖이다. 플러그인이 자기 하위 프로세스에서만 끄면 사용자가 직접 쓰는 gh · codex 는 그대로 보낸다 — https://github.blog/changelog/2026-04-22-github-cli-opt-out-usage-telemetry · https://docs.github.com/en/github-cli/github-cli/github-cli-telemetry · https://developers.openai.com/codex/config-reference
- 위험 — 숨은 가정: 오늘 한 번 조사한 결론이 실행 기간 동안 유효하다고 본다. 기본 리뷰만 해도 몇 주 단위로 범위와 이름이 바뀐다. 다시 볼 때를 정하지 않은 교체 표는 금방 낡는다 — https://code.claude.com/docs/en/code-review-local
- 위험 — 숨은 가정: 생성 파일 표지는 믿을 수 있다고 본다. 파일 안 표지와 `.gitattributes` 속성은 리뷰 대상 변경이 스스로 붙일 수 있어, 표지만 믿고 빼면 리뷰 대상이 자기 리뷰 범위를 정한다. 문서 경로 제외에는 이를 막는 장치가 이미 있다 — https://raw.githubusercontent.com/phorgeit/phorge/master/src/applications/differential/engine/DifferentialChangesetEngine.php · plugins/quality-gates/scripts/doc_paths.py(RC91)
- 위험 — 숨은 가정: 호출에 끄는 설정 하나를 넘기면 codex 가 밖으로 내는 요청이 모두 꺼진다고 본다. 확인된 것은 지표와 분석 이벤트 둘이고, 시작할 때의 업데이트 확인 · 로그인한 작업공간의 관리 설정 받기 · 사용자 설정에 적힌 내보내기를 덮는지는 확인하지 못했다 — https://learn.chatgpt.com/docs/config-file/config-advanced · https://raw.githubusercontent.com/openai/codex/rust-v0.174.0/codex-rs/tui/src/updates.rs
- 위험 — 숨은 가정: 과거 PR 을 다시 돌리면 깨끗한 정답이 나온다고 본다. 고친 커밋의 주석 · 테스트가 답을 흘리고(레포의 첫 재생이 그랬다), 정답 목록에 없는 진짜 지적은 거짓 양성으로 세지며, 모델이 맞대면 판정 모델에 따라 점수가 달라진다 — docs/superpowers/specs/2026-10-09-qg-v10-c2-replay-record.md(RC122) · https://github.com/withmartian/code-review-benchmark · https://ideas.fin.ai/p/from-ai-code-review-to-pr-approval
- 위험 — 실패 양식: 잡종 파이프라인. 탐지는 기본 리뷰, 차등 테스트 · 재비판 · 판정 줄은 qg 에 남아 둘을 잇는 접착 코드(글로 나온 지적을 구조로 바꾸는 파서)가 새로 생기고 유지 부담이 오히려 는다 — https://code.claude.com/docs/en/code-review-local
- 위험 — 실패 양식: 상류의 조용한 범위 축소. Claude Code 자동 업데이트 하나로 탐지 범주가 빠져도 레포 테스트는 계속 통과한다. 본문이 디스크에 없어 락이나 변이로 잡을 대상이 없다 — https://code.claude.com/docs/en/changelog
- 위험 — 실패 양식: 차등 테스트를 단순 재실행이나 「기준에서도 깨지면 무시」 로 줄여 진짜 회귀를 놓친다. 반대로 지키면 가장 손이 많이 가는 부분이 집에 남는다 — https://arxiv.org/pdf/2401.15788 · https://cs.cornell.edu/~legunsen/pubs/BellETAL18DeFlaker.pdf
- 위험 — 실패 양식: 교체 과정에서 재비판 단계가 떨어져 나가고 탐지 결과의 합집합만 남아 거짓 양성이 는다 — https://arxiv.org/pdf/2509.01494 · https://arxiv.org/html/2601.19072
- 위험 — 실패 양식: qg 를 없애거나 결과 파일의 글자를 바꿨더니 에픽 지휘자의 머지 관문이 전부 닫힌다. 지휘자는 결과 파일의 판정 절이 없으면 「얻지 못함」 으로 읽는다 — plugins/spec-distill/scripts/qg_review_archive.py(RC74) · https://www.hyrumslaw.com/
- 위험 — 실패 양식: 다른 모델 계열의 눈이 구독 한도로 자주 꺼지는데 그 가동률이 보존 결정에 들어가지 않는다. 이번 의도 싱크에서도 codex 호출 3회가 모두 한도로 실패했다 — docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md(RC76)
- 위험 — 실패 양식: 재기 전에 재료가 사라진다. 보관된 qg 실행 결과 102건이 git 이 무시하는 정리 대상 폴더에만 있고, 결과 파일에는 codex 가 돌았는지 · 어느 도구 판이었는지 칸이 없어 남아 있어도 구성별로 가를 수 없다 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md(RC116) · plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md(RC119)

## 반대 논거 기록 대기

#### ST1 — 부분 대체(탐지 리뷰 · PR 코멘트만 기본 리뷰로)

dispatch 입력
- 의심 방향: 탐지 리뷰와 PR 코멘트 게시 자리는 Claude Code 기본 리뷰 명령(/code-review)으로 바꾸고, 차등 테스트 · 출처 가린 재비판 · 판정 한 줄 · codex 러너는 qg 에 남긴다.
- trigger: 기존 사용자 제약과의 충돌 — 유지 부담 줄이기가 먼저인데(S1), 맹점 조사(조사 7)는 부분 대체가 접착 코드와 고정할 수 없는 상류를 더해 유지 부담을 줄이지 못하거나 늘릴 수 있다고 본다.
- goal: S1 — 「qg의 경우 지금 내가 직접 만든 부분이 많은데 근본적으로 다시 봐보도록 하자 그리고 외부의 플러그인 플랫폼 스킬 등 그대로 가져올만한 완성도 높고 관리되고 있는게 있는지 봐보자 특히 오늘 기준으로 봐야해 이쪽의 발전은 빠르니까」
- 전제 목록:
  - P1: 불편(유지 부담 · 가장자리 사고 · 시간과 비용 · 리뷰 품질)이 서로 부딪치면 유지 부담 줄이기가 먼저다. (S1 — 사용자가 고른 풀이 1 · 5)
  - P2: 다른 모델 계열의 눈, 차등 테스트, 출처 가린 재비판, 판정 한 줄과 PR 코멘트는 기능으로 남아야 한다. (S1 — 사용자가 고른 풀이 2)
  - P3: 그 기능을 지금 구현보다 완성도 높게 해 주는 바깥 것이 있으면 구현은 그것으로 바꾼다. (S1 — 사용자가 고른 풀이 2)
  - P4: 바깥 후보에서 따로 돈 내는 서비스, 코드를 제3자 서버로 보내는 것, Claude Code 밖에서 도는 것, 개인 혼자 관리하는 것은 뺀다. (S1 — 사용자가 고른 풀이 6 · S3)
  - P5: 탐지 리뷰와 PR 코멘트 자리는 기본 /code-review 가 후보이고, 차등 테스트 · 재비판 · 판정 줄 · codex 러너는 남길 것이다. (S2)
  - P6: 구현을 바깥 것으로 바꾸면 직접 만든 양이 줄어 유지 부담이 준다. (orchestrator 도출)
  - P7: 기본 /code-review 는 지금 qg 의 탐지 리뷰(pr-review-toolkit agent 다섯)보다 완성도가 높거나 같다. (orchestrator 도출)
- 제약 S-id 범위: S1–S5

builder 출력 (verbatim)

~~~~
```yaml
case_for_alternative:
  statement: "탐지 리뷰 자리(지금은 pr-review-toolkit agent 다섯)를 기본 /code-review 로 바꾸고, 차등 테스트 · 출처 가린 재비판 · 판정 한 줄 · codex 러너는 qg 에 남긴다."
  strongest: "goal 은 「완성도 높고 관리되고 있는 것을 오늘 기준으로」 찾는 것이다. 지금 탐지 리뷰를 맡은 pr-review-toolkit 은 내용이 2026-04-28 이후 바뀌지 않았다(10월 커밋은 판 번호만 달았다). 기본 /code-review 는 Anthropic 이 판마다 손보고, 범위 모드에 필요한 리비전 범위(`HEAD~15..HEAD` · `main...feature`)를 대상으로 받는다. 자기 문맥을 따로 가진 subagent 로 돌고, 2.1.328 부터는 지적마다 Important · Pre-existing · Nit 을 달고 고칠 방법을 붙인다. 걱정한 「새 파서」는 필요 없다. qg 는 지금도 외부 리뷰어가 낸 글을 모델이 YAML 로 옮긴다(SKILL.md 「Their output is prose; you convert each finding to a YAML item.」). 그래서 출처만 바뀌고 접착 코드는 늘지 않는다. 에픽 지휘자와 맺은 계약(result.md · 합치기 전 YAML)도 qg 가 계속 쓰므로 바뀌지 않는다. 생성 파일 문제에는 REVIEW.md 라는 본래 기능의 길이 생겼다(2.1.333 · 2.1.334)."
case_for_current:
  strongest: "P1(유지 부담이 먼저)으로 재면 이 교체가 줄이는 「직접 만든 양」은 거의 없다. 바뀌는 탐지 리뷰어는 원래 바깥 것(pr-review-toolkit)이었다. qg 가 직접 만든 부분은 그대로 남는다. 보안 리뷰어, codex 러너, 리뷰어마다 같은 diff 를 끝까지 읽었는지 확인하는 칸 사본과 끝 값 대조, 판정 엔진이 그렇다. 대신 판을 고정할 수 없고 본문도 볼 수 없는 상류를 따라가야 한다. 이 상류는 2.1.328 에서 2.1.336 사이(몇 주)에만 리뷰 범위를 「버그 · CLAUDE.md 위반만」으로 좁혔다. 대상 없는 기본 범위를 바꿨다. 「여러 커밋 브랜치에서 diff 를 잃는」 결함과 「PR 대신 체크아웃된 브랜치를 말없이 리뷰한」 결함을 고쳤다. REVIEW.md 를 넣고 바로 두 번 고쳤다. 공식 문서는 아직 「It doesn't read REVIEW.md」라고 적어 changelog 와 어긋난다. /code-review 는 대상 글만 받고 자기 diff 를 스스로 만든다. 그래서 qg 는 리뷰어가 무엇을 읽었는지 확인하지도 막지도 못한다. 생성 파일 거르기, 의도 싣기, 끝 값 대조가 모두 닿지 않는다. 상류가 조용히 엉뚱한 입력을 읽어도 qg 의 판정 한 줄은 그것을 모른 채 clean 으로 남을 수 있다. 이런 어긋남은 코드 줄 수로 잡히지 않는 유지 부담이다."
premise_refutation:
  hits: [P5, P6, P7]
  why: |
    P5 (「PR 코멘트 자리는 기본 /code-review 가 후보」):
      - 공식 문서(code-review-local)를 보면 `--comment` 는 리뷰가 낸 지적을 리뷰 단계 안에서 PR 인라인 코멘트로 바로 올린다.
      - qg 의 PR 코멘트는 재비판 · 차등 테스트 · 판정을 거친 뒤 쓰는 판정 글이다(SKILL.md `## Publish` 「판정이 무엇이든 … 그 판정을 그대로 게시한다」). 게시 통로는 secret-scan · kill switch · 중복 확인을 거치는 유일한 통로 publish-comment.sh 하나다(머리 주석 「qg 게시의 유일한 sink」).
      - 따라서 `--comment` 를 쓰면 재비판 전의 걸러지지 않은 지적이 secret-scan 을 거치지 않고 PR 에 붙는다. PR 코멘트 자리는 탐지 자리와 묶일 수 없고 판정 뒤에 와야 한다.
      - 탐지 절반은 이 충돌에 걸리지 않는다.
    P6 (「구현을 바깥 것으로 바꾸면 직접 만든 양이 줄어 유지 부담이 준다」):
      - 바뀌는 대상이 직접 만든 것이 아니다. SKILL.md Step 3 구성표의 탐지 자리 다섯은 `pr-review-toolkit:*` 다.
      - 직접 만든 탐지 자리(보안 · codex · 칸 사본 대조)는 남는다.
      - 상류 changelog 2.1.328–2.1.336 은 범위 · 출력 꼴 · 대상 해석 · REVIEW.md 동작을 거듭 바꿨다. 판을 고정할 수 없는 의존이 따라가는 일을 새로 만든다.
      - 이 교체에서는 P6 의 「직접 만든 양이 준다」는 전건이 성립하지 않는다.
    P7 (「기본 /code-review 는 지금 탐지 리뷰보다 완성도가 높거나 같다」):
      - changelog 2.1.328 원문: 「Changed `/code-review` on most models to report only bugs and CLAUDE.md violations」. 지금 구성의 조용한 실패 · 테스트 품질 · 타입 설계 · 주석 자리가 맡는 범위가 빠진다.
      - 「여러 agent + 오탐 검증」은 Anthropic 블로그가 관리형 GitHub 서비스(이번 후보에서 뺀 클라우드 쪽)에 대해 쓴 말이다. 로컬 명령의 문서에는 재검증 언급이 없다.
      - 같은 PR 에서 견준 비교 근거는 찾지 못했다. 그래서 「같거나 높다」는 확인되지 않았고, 적어도 범위 쪽에서는 반대 근거가 있다.
premise_list_challenge: |
  전제 목록이 빠뜨린 것:
  - 입력 통제가 빠졌다. 판정 not-certified 는 「리뷰어가 무엇을 읽었는가」를 qg 가 안다는 것에 기댄다. 그 장치가 칸 사본 · 끝 값 대조 · 거른 diff 다. /code-review 는 대상 글만 받으므로 이 전제를 깬다. 지금 목록의 어느 전제도 이것을 묻지 않는다.
  - 전제 P6 은 「직접 만든 양」과 「유지 부담」을 같은 것으로 본다. 판을 고정할 수 없는 상류를 따라가는 부담을 재는 전제가 없다.
  - P5 는 의존 순서가 다른 두 자리를 한 묶음으로 둔다. 탐지는 재비판 앞이고, PR 코멘트는 판정 뒤다.
  trigger 의 두 근거:
  - (1) 「글로만 나오는 결과를 잇는 새 파서」는 사실과 다르다. qg 는 지금도 외부 리뷰어의 글을 모델이 YAML 로 옮긴다(SKILL.md 520행). 새 코드는 들지 않는다.
  - (2) 상류를 따라가는 부담은 changelog 원문으로 뒷받침된다.
  기타:
  - 생성 파일(OQ6): /code-review 를 쓰면 거르는 일을 qg 의 diff 조립에서 할 수 없다. 설치해 쓰는 각 레포의 REVIEW.md 로 넘어가는데, 그 기능은 생긴 지 몇 판 되지 않았고 문서와 changelog 가 어긋난다.
  - 반복 입력이라는 느낌은 없다.
recommendation: refined
refined_takes: "차등 테스트 · 출처 가린 재비판 · 판정 한 줄 · codex 러너를 qg 에 남긴다. 탐지 자리에서는 기본 /code-review 를 후보로 둔다. 지금처럼 모델이 글을 YAML 로 옮기고, 범위 모드는 리비전 범위를 대상으로 넘긴다. 쓸지 말지는 같은 과거 PR 몇 건에 지금 구성과 /code-review 를 함께 돌려 견준 뒤 정한다. 쓴다면 result.md 에 그 실행의 Claude Code 판을 남겨 상류가 바뀐 것을 판정과 맞춰 볼 수 있게 한다."
refined_drops: "PR 코멘트 자리를 /code-review --comment 로 바꾸는 것은 뺀다. 게시는 판정 뒤에 publish-comment.sh 로 하는 길 하나로 둔다. P7 을 전제로 두는 것과, 부분 대체가 유지 부담을 줄인다는 기대(P6)를 이 방향의 근거로 쓰는 것도 뺀다. 생성 파일 거르기를 /code-review 의 REVIEW.md 에 맡기는 것도 뺀다. qg 의 diff 조립에서 거르는 길(예: linguist-generated 표지)은 OQ6 에서 따로 정한다."
evidence:
  - url: "https://code.claude.com/docs/en/code-review-local.md"
    supports: alternative
    claim: "/code-review 는 PR 번호 · 브랜치 · 경로 · 리비전 범위를 대상으로 받는다. 터미널에서는 자기 문맥을 가진 forked subagent 로 돌고, 지적을 답글의 글로 낸다."
    touches: [P5]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/code-review-local.md"
    supports: current
    claim: "`--comment` 는 리뷰의 지적을 PR 인라인 코멘트로 올리고, 이 일은 리뷰 단계 안에서 일어난다(「With `--fix` or `--comment`, Claude applies or posts the findings as part of the review」). 판정 뒤 게시와 순서가 맞지 않는다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/code-review-local.md"
    supports: current
    claim: "공식 문서는 「It doesn't read `REVIEW.md`」라고 적어 changelog 2.1.333 · 2.1.334 와 어긋난다. 대상 뒤 글은 모두 대상으로 읽히므로 의도나 거른 diff 를 넘길 칸이 없다. 추론 강도를 적지 않으면 지난 세션에 쓴 값을 다시 쓴다."
    touches: [P6, P7]
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: both
    claim: "2.1.328: 「Changed `/code-review` on most models to report only bugs and CLAUDE.md violations; run `/simplify` for reuse, simplification and efficiency cleanups」(범위가 좁아짐). 같은 판에서 지적마다 Important · Pre-existing · Nit 을 다는 꼴로 바뀌었다(YAML 로 옮기기는 쉬워짐)."
    touches: [P7]
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: current
    claim: "2.1.329 는 대상 없는 /code-review 의 기본 범위를 바꾸고 「losing the diff on multi-commit branches」를 고쳤다. 2.1.328 바로 위 판은 「sometimes reviewing the checked-out branch instead of the pull request without saying so」를 고쳤다. 상류가 말없이 엉뚱한 입력을 리뷰한 일이 있었다."
    touches: [P6, P7]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://code.claude.com/docs/en/changelog.md"
    supports: both
    claim: "REVIEW.md 지원이 2.1.333(루트)에 들어왔고 2.1.334(폴더 단위)에서 넓어졌다. 이어 2.1.335 · 2.1.336 에서 두 번 고쳐졌다(「skipping some REVIEW.md rules: past 150,000 bytes …」). 생성 파일을 빼는 본래 기능의 길은 생겼지만 아직 자리잡지 않았다."
    touches: [P6]
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://github.com/anthropics/claude-plugins-official/commits/main/plugins/pr-review-toolkit"
    supports: alternative
    claim: "pr-review-toolkit 의 마지막 내용 변경은 2026-04-28(agent 예시 문구)이다. 2026-10-26 커밋은 판 번호를 다는 일이었다. 지금 탐지 리뷰어는 사실상 멈춰 있다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://github.com/anthropics/claude-code/commits/main/plugins/pr-review-toolkit"
    supports: alternative
    claim: "옛 자리(claude-code 레포)의 pr-review-toolkit 폴더에는 커밋이 둘뿐이다(2025-10 묶음 · 2026-10 마켓플레이스 이전)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://claude.com/blog/code-review"
    supports: current
    claim: "「dispatches a team of agents … verify bugs to filter out false positives」는 GitHub App 으로 켜는 관리형 Code Review 서비스에 대한 설명이다(2026-03-09). 로컬 /code-review 에 그런 재검증이 있다는 근거는 아니다."
    touches: [P7]
    decides: []
    source_kind: primary
    checked_at: "2026-12-07"
  - url: "https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github"
    supports: current
    claim: ".gitattributes 의 linguist-generated 는 생성 파일을 표시하는 널리 쓰이는 관례다. diff 를 스스로 조립하는 쪽이라면 이 표지를 읽어 생성 파일을 뺄 수 있다. git CLI 자체는 이 표지를 무시한다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-07"
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "Their output is prose; you convert each finding to a YAML item."
    line: 520
    claim: "지금도 외부 탐지 리뷰어의 출력은 글이고, 모델이 YAML 지적으로 옮긴다. /code-review 의 글 출력도 같은 길로 받을 수 있어 새 파서가 들지 않는다."
    touches: [P6]
    decides: [OQ7]
  - id: RC2
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "### Step 3 — reviewers · 시작 구성 표(정확성 · 보안 · 다른 모델 계열 · 테스트 품질 · 조용한 실패 · 타입 설계 · 주석 · 재비판)"
    line: 380
    claim: "탐지 자리 다섯은 이미 바깥 것(`pr-review-toolkit:*`)이다. 직접 만든 탐지 자리는 보안 리뷰어와 codex 러너다. 부분 대체로 줄어드는 직접 만든 양은 리뷰어를 부르는 펜스 정도다."
    touches: [P6]
    decides: [OQ5]
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "`FILTERED_DIFF` = the content of `${TOP}/.claude/quality-gates/<session-id>/review-i1.diff` … 보안 · 외부 리뷰어에게는 위 두 칸의 글 대신 이 경로가 간다"
    line: 356
    claim: "qg 는 리뷰어에게 자기가 조립한 diff 와 의도를 칸 사본으로 주고, qg_nonce.py check 로 끝까지 읽었는지 확인한다. /code-review 는 대상만 받고 diff 를 스스로 만들므로 이 통제와 diff 단계의 생성 파일 거르기가 닿지 않는다."
    touches: []
    decides: [OQ6]
  - id: RC4
    path: "plugins/quality-gates/scripts/publish-comment.sh"
    anchor: "publish-comment.sh — qg 게시의 유일한 sink. gh 쓰기는 이 파일에만 있다(AC15)."
    line: 2
    claim: "PR 게시는 kill switch · 인증 · 열린 PR 확인 · secret-scan · 길이 · 중복 확인을 거치는 통로 하나다. `/code-review --comment` 는 이 통로를 거치지 않는 두 번째 게시 길이 된다."
    touches: [P5]
    decides: []
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "## Publish — 「판정이 무엇이든(막는 지적이나 차등 결함으로 끝난 `defect` 도) 그 판정을 그대로 게시한다.」"
    line: 1431
    claim: "qg 의 PR 코멘트는 이 실행의 결과(지적 · 차등 테스트 · 고칠 목록)에서 판정 뒤에 쓴다. 탐지 단계의 지적을 그대로 올리는 것과는 쓰는 자리와 내용이 다르다."
    touches: [P2, P5]
    decides: []
  - id: RC6
    path: "plugins/spec-distill/scripts/qg_review_archive.py"
    anchor: "읽는 파일은 보관 폴더의 둘뿐이다 — `result.md`(판정 · 범위 · 고칠 목록)"
    line: 5
    claim: "에픽 지휘자는 qg 가 쓰는 result.md 와 합치기 전 지적 YAML(severity)만 읽는다. 탐지 출처를 바꿔도 qg 가 이 두 파일을 계속 쓰면 계약은 그대로다."
    touches: []
    decides: [OQ9]
  - id: RC7
    path: "plugins/quality-gates/scripts/synthesize_findings.py"
    anchor: "def anonymize(findings) — `agent`·`sources`·`confidence` 는 싣지 않는다"
    line: 384
    claim: "재비판자는 file · line · severity · summary 를 가진 익명 목록을 받는다. /code-review 의 Important · Pre-existing · Nit 을 이 severity 로 옮기는 대응표는 설계에서 정해야 한다(특히 Pre-existing 의 자리)."
    touches: []
    decides: [OQ7]
  - id: RC8
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**범위 모드면**(세션 폴더에 `range-scope.txt` 가 있으면) … 게시 안 함 — 범위 모드라 PR 코멘트를 달지 않는다"
    line: 1433
    claim: "지휘자가 부르는 범위 모드에는 PR 코멘트가 없다. /code-review 가 리비전 범위를 대상으로 받으므로 탐지 자리는 범위 모드에도 맞출 수 있다. 다만 PR 코멘트를 바꾸는 이득은 범위 모드에서 0 이다."
    touches: [P5]
    decides: [OQ9]
```

## 정리
- 방향 안의 두 절반은 결과가 다르다.
  - **PR 코멘트 절반**은 전제 P5 와 부딪친다. `--comment` 는 재비판 전의 지적을 올리고, 게시 통로 publish-comment.sh 의 secret-scan 도 거치지 않는다.
  - **탐지 절반**은 유지 부담으로는 거의 득실이 없다. 걱정한 접착 코드는 이미 있어서 새로 들지 않는다. 남는 이유는 리뷰 품질과 상류가 관리된다는 점뿐이다.
  - 그 품질(P7)은 확인되지 않았다. 2.1.328 에서 범위가 좁아진 것은 오히려 반대 근거다.
- 그래서 추천은 refined 다.
  - 탐지 자리는 과거 PR 에 두 구성을 함께 돌려 견준 뒤 정한다.
  - PR 코멘트는 qg 에 남긴다.
- 확인하지 못한 것:
  - changelog 2.1.328 바로 위 판(결함을 고친 세 줄)의 판 번호. 본문 조각에 판 머리가 없었다.
  - 2.1.328 보다 앞선 판의 /code-review 관련 줄. 전문을 다 읽지 않았다.
  - 로컬 /code-review 의 실제 품질. 같은 PR 로 비교한 실측은 없다.
- 참조 파일 경로:
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/skills/quality-pipeline/SKILL.md
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/publish-comment.sh
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/quality-gates/scripts/synthesize_findings.py
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/plugins/spec-distill/scripts/qg_review_archive.py
  - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/qg-rethink/docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md

Sources:
- [Review locally with /code-review](https://code.claude.com/docs/en/code-review-local.md)
- [Claude Code changelog](https://code.claude.com/docs/en/changelog.md)
- [pr-review-toolkit commits (claude-plugins-official)](https://github.com/anthropics/claude-plugins-official/commits/main/plugins/pr-review-toolkit)
- [pr-review-toolkit commits (claude-code)](https://github.com/anthropics/claude-code/commits/main/plugins/pr-review-toolkit)
- [Bringing Code Review to Claude Code](https://claude.com/blog/code-review)
- [Customizing how changed files appear on GitHub](https://docs.github.com/en/repositories/working-with-files/managing-files/customizing-how-changed-files-appear-on-github)
- [Key Updates in Claude Code v2.1.333 (Classmethod)](https://dev.classmethod.jp/en/articles/20261201-cc-updates-v2-1-333/)
~~~~

게이트-전 확인
- 리포 주장 RC1 → RC77 — 확인 — SKILL.md 520행
- 리포 주장 RC2 → RC78 — 확인 — SKILL.md 380–389행 구성표
- 리포 주장 RC3 → RC79 — 확인 — SKILL.md 356–357 · 523 · 536 · 550행
- 리포 주장 RC4 → RC80 — 확인 — publish-comment.sh 2–5 · 146행 [부착 P5 — 충돌 확인]
- 리포 주장 RC5 → RC81 — 확인 — SKILL.md 1422 · 1431행 [부착 P2 · P5 — P5 충돌 확인]
- 리포 주장 RC6 → RC82 — 확인 — qg_review_archive.py 5–6행
- 리포 주장 RC7 → RC83 — 확인 — synthesize_findings.py 384–401행(등급은 disposition 칸)
- 리포 주장 RC8 → RC84 — 확인 — SKILL.md 1433–1435행 [부착 P5]
- 리포 주장 RC1 · RC2 의 부착 P6 — 확인 — 탐지 자리 다섯이 이미 바깥 것이라 「직접 만든 양이 준다」 와 충돌
- evidence 1 (대상 · subagent · 글 출력) [부착 P5] — 확인 — 공식 문서 원문
- evidence 2 (`--comment` 는 리뷰 단계 안에서 올린다) [부착 P5] — 확인 — 공식 문서 원문. P5 의 PR 코멘트 절반과 충돌
- evidence 3 (문서는 REVIEW.md 를 안 읽는다고 적음 · 대상 뒤 글은 모두 대상) [부착 P6 · P7] — 확인 — 공식 문서 원문(ultra 일 때는 긴 글이 메모가 된다는 예외가 있다)
- evidence 4 (2.1.328 범위 좁힘 · 등급 셋) [부착 P7] — 확인 — changelog 원문. P7 과 충돌
- evidence 5 (2.1.329 기본 범위 변경 · diff 소실 수정 · 체크아웃된 브랜치를 말없이 리뷰한 결함 수정) [부착 P6 · P7] — 확인 — changelog 2.1.329 원문
- evidence 6 (REVIEW.md 지원 2.1.333 · 2.1.334 · 뒤이은 수정 둘) [부착 P6] — 확인 — changelog 원문. 수정이 든 판은 2.1.335 · 2.1.337 이다(조사는 2.1.336 으로 적었다)
- evidence 9 (여러 agent + 오탐 검증은 관리형 서비스 설명) [부착 P7] — 확인 — 블로그 원문(2026-03-09)
- 전제 충돌 판정: P5 · P6 · P7 충돌 확인 3건 → 재검토 열림
- 근거 10 중 부착 7 · 리포 주장 8 중 확인 8

사용자 선택
- S6 — 보완(refined). builder 추천도 refined 라 「버림」 은 builder 의 refined_drops 에서 온다.
- 취함(refined_takes): 차등 테스트 · 출처 가린 재비판 · 판정 한 줄 · codex 러너를 qg 에 남긴다. 탐지 자리에서는 기본 /code-review 를 후보로 두고, 같은 과거 PR 몇 건에 지금 구성과 /code-review 를 함께 돌려 견준 뒤 정한다. 쓴다면 결과 파일에 그 실행의 Claude Code 판을 남긴다.
- 버림(refined_drops): PR 코멘트 자리를 /code-review --comment 로 바꾸는 것 · P7 을 전제로 두는 것과 부분 대체가 유지 부담을 줄인다는 기대(P6)를 근거로 쓰는 것 · 생성 파일 거르기를 /code-review 의 REVIEW.md 에 맡기는 것.
- 결과물 §5 줄: `- 기각 — PR 코멘트 자리를 /code-review --comment 로 바꾸는 것 · 부분 대체가 유지 부담을 줄인다는 근거(P6 · P7) · 생성 파일 거르기를 REVIEW.md 에 맡기는 것 → 게시는 판정 뒤 한 통로여야 하고, 바뀌는 탐지 자리는 이미 바깥 것이며, 기본 리뷰의 품질은 견준 적이 없다 — verdict: refined — ST1 — 부착 7/10`

## audit §2 대기 줄

- 포화 판정 1: 아직 — 빈 곳 7개
- 포화 판정 2: 아직 — 빈 곳 7개
- 포화 판정 2: 사용자 판단 포화(@S15) — 반복 빈 곳

## 분해안

| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 | 크기 | 병렬 | 순서 이유 | 근거 | 흐름 | 산출물 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 생성 파일 빼기 | 묶음 | 생성 파일이 리뷰 입력을 채워 리뷰가 얕아지는 일을, 설치한 레포가 따로 적지 않아도 qg 가 스스로 막는다 | 한다 기준 커밋 쪽 규칙으로 생성 파일을 알아봐 리뷰 입력에서 빼고 무엇을 뺐는지 결과에 남기기 · 변경이 스스로 붙인 표지로만 걸린 파일에는 표시만 달기 · 뺀 파일이 있을 때의 판정 정하기 · 생성 파일이 아닌 큰 diff 를 어떻게 다룰지 정하기 / 안 한다 탐지 리뷰어 교체 · 문서 비평 skill · 결과 파일의 도구 판 칸 | 없음 | feature/qg-generated-files | plugins/quality-gates/scripts/doc_paths.py, plugins/quality-gates/scripts/review-diff.sh, plugins/quality-gates/scripts/verdict.py, plugins/quality-gates/skills/quality-pipeline/SKILL.md, plugins/quality-gates/tests/test_doc_paths.py, plugins/quality-gates/tests/test_review_diff.sh | C1 · C4 · C5 · C6 · C8 · D13 · D15 · D16 · D18 · D22 · OQ1 · OQ6 · OQ7 · OQ11 · OQ15 · OQ24 · RC4 · RC46 · RC90 · RC91 · RC94 · RC95 · RC97 · RC99 · K1 · K8 · K15 · S1 · S5 · S7 · S9 · S11 · S17 · S19 · «coderabbit-which-files» · «linguist-generated-rb» · «phorge-changeset-engine» · «레포» | 없음 | 결과 파일에 뺀 파일 · 표시만 단 파일을 적는 줄의 꼴, 판정 사유를 더했다면 그 글자(E3 · 지휘자가 읽는 쪽) | 중간 | E2 와 병렬 | 사용자가 정한 순서의 「확실한 수리」 — 재검토의 계기가 된 문제다 | 없음 | 없음 | 없음 |
| E2 | 전송 끄기와 codex 판 검사 지우기 | 묶음 | devbrew 가 부르는 codex · gh 가 사용 기록을 밖으로 보내지 않게 하고, 사용자가 직접 쓰는 쪽은 끄는 법을 알린다 | 한다 codex 호출 세 자리에 끄는 설정 넘기기 · devbrew 스크립트와 안내 글의 gh 호출에 끄는 설정 붙이기 · 사용자가 직접 쓰는 codex · gh 를 끄는 법 안내 · codex 의 판 검사(최소 판 · 알려진 고장 판) 지우기 · superpowers 의 로고 불러오기를 끌지 정하기 / 안 한다 사용자가 직접 쓰는 codex · gh 의 설정을 대신 바꾸기 · 결과 파일의 도구 판 칸 · 의존 표의 판 제약(E6) | 없음 | feature/telemetry-off | plugins/quality-gates/scripts/run_codex_reviewer.sh, plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh, shared/docreview/scripts/run_docreview_codex_reviewer.sh, shared/codex/runner_common.sh, shared/codex/detect_codex.sh, plugins/quality-gates/scripts/publish-comment.sh, plugins/quality-gates/scripts/discover-spec.sh, plugins/spec-distill/scripts/gh_repo.py, plugins/spec-distill/scripts/conductor_ledger.py, plugins/spec-distill/references/conducting-manual.md, plugins/spec-distill/references/conducting-step-4.md, plugins/spec-distill/references/existing-first.md, plugins/spec-distill/references/conducting-step-5.md, plugins/project-init/templates/shared/pr-process.md | C1 · C5 · C6 · C7 · D12 · D13 · D15 · D17 · D18 · D20 · D21 · D25 · OQ1 · OQ3 · OQ7 · OQ8 · OQ11 · OQ17 · OQ21 · OQ22 · OQ25 · RC6 · RC55 · RC58 · RC60 · RC85 · RC86 · RC87 · RC89 · K6 · K9 · S1 · S4 · S5 · S7 · S10 · S11 · S14 · S16 · S17 · S18 · S22 · «codex-config-advanced» · «codex-repo» · «gh-telemetry-docs» · «openai-cve-2026-19591» · «superpowers» · «레포» | 없음 | codex · gh 호출에 붙이는 끄는 설정의 꼴과 올린 최소 판(E4 의 재기 실행이 그 위에서 돈다) | 중간 | E1 · E6 과 병렬 | 사용자가 정한 순서의 「확실한 수리」 — 재기가 codex 를 여러 번 부르기 전에 꺼 둔다 | 없음 | 없음 | 없음 |
| E3 | 결과 파일 기록 칸 | 묶음 | qg 실행 결과를 나중에 구성별로 가를 수 있게, 결과 파일에 codex 가 돌았는지와 도구 판을 남긴다 | 한다 결과 파일에 codex 실행 여부와 도구 판 칸을 더할지와 그 꼴 정하기 · PR 코멘트에도 실을지 정하기 / 안 한다 지휘자가 읽는 판정 절의 글자 바꾸기 · 과거 PR 로 재기 · 생성 파일 줄 | 없음 | feature/qg-result-record | plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md, plugins/quality-gates/skills/quality-pipeline/SKILL.md, plugins/spec-distill/scripts/qg_review_archive.py | C1 · C5 · C6 · D13 · D15 · D18 · OQ1 · OQ7 · OQ9 · OQ11 · OQ23 · RC8 · RC46 · RC74 · RC116 · RC119 · RC127 · K15 · K17 · S1 · S5 · S7 · S11 · S16 · S17 · «레포» | E1 이 결과 파일에 더한 줄의 꼴(E1 이 먼저 머지되면) | 결과 파일에 더한 칸의 이름과 꼴(E4 가 재기 실행을 구성별로 가를 때 읽는다) | 작음 | E1 · E2 와 병렬 — 다만 E1 과 같은 절차 글을 고친다 | 재기 전에 칸이 있어야 재기 실행과 그 뒤의 실행을 구성별로 가른다 | 없음 | 없음 | 없음 |
| E4 | 과거 PR 로 재기 | 묶음 | 탐지 구성을 바꿀지 정할 근거를, 인상이 아니라 같은 과거 PR 에 두 구성을 돌린 결과로 만든다 | 한다 견줄 과거 PR 과 「더 낫다」 의 기준을 사용자와 정하기 · 지금 탐지 구성과 기본 리뷰의 로컬 단계를 같은 PR 에 돌려 견주기 · 보관된 실행 결과를 재료로 남기기 · 다른 모델 계열의 눈과 재비판의 효과를 잴 수 있는 만큼 재기 · 재현 입력 남기기 / 안 한다 잰 결과에 따른 교체 · 플러그인 코드 바꾸기 | E1, E2, E3 | feature/qg-replay-measure | docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md | C1 · C2 · C5 · C6 · D10 · D13 · D14 · D15 · D18 · OQ1 · OQ7 · OQ10 · OQ11 · OQ12 · OQ13 · OQ18 · OQ19 · RC76 · RC115 · RC116 · RC117 · RC120 · RC121 · RC122 · K3 · K4 · K10 · K16 · K17 · ST1 · S1 · S2 · S5 · S6 · S7 · S8 · S11 · S12 · S17 · «anthropic-statistical-evals» · «code-review-local» · «fin-pr-approval» · «review-benchmarks» · «레포» | E1 의 생성 파일 빼기 · E2 의 끄는 설정 · E3 의 기록 칸이 든 qg | 구성별로 잰 결과와 재현 입력(E5 가 교체 · 처분을 정하는 근거) | 큼 | 없음 | 사용자가 정한 순서 「확실한 수리 먼저, 재기는 따로」 — 수리가 든 qg 로 재야 기준선이 흔들리지 않는다 | 없음 | 조사 — 견줄 과거 PR 과 정답 기준을 사용자와 정한 뒤 두 구성을 같은 PR 에 돌려 결과와 재현 입력을 남긴다 | docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md |
| E5 | 탐지 교체와 남은 기능의 처분 | 묶음 | 잰 결과로 탐지 자리를 그대로 둘지 바꿀지 정하고, 자체 보안 리뷰어와 앱 걷기를 남길지 덜어 낼지 정해 유지 부담을 줄인다 | 한다 탐지 리뷰어 구성 정하기(그대로 · 기본 리뷰 · 그 밖) · 「최근 활동」 잣대 정하기 · 자체 보안 리뷰어와 앱 걷기의 처분 · 기본 리뷰를 다시 볼 때 정하기 · 잰 결과가 낮을 때 남길 넷을 다시 열지 정하기 / 안 한다 PR 코멘트 게시를 기본 리뷰로 옮기기 · 비밀값 스캔과 범위 모드 덜어 내기 · 문서 비평 skill · 기본 리뷰의 클라우드 단계 | E4 | feature/qg-detector-rework | plugins/quality-gates/skills/quality-pipeline/SKILL.md, plugins/quality-gates/agents/security-reviewer.md, plugins/quality-gates/dependencies.md, shared/deps/check_deps.py, plugins/spec-distill/skills/epic-conductor/references/qg-review.md | C1 · C2 · C3 · C5 · C6 · C9 · D10 · D11 · D12 · D13 · D14 · D15 · D18 · D19 · D23 · D24 · OQ1 · OQ2 · OQ3 · OQ4 · OQ5 · OQ7 · OQ9 · OQ10 · OQ11 · OQ14 · OQ16 · OQ18 · OQ19 · OQ20 · RC8 · RC10 · RC12 · RC14 · RC63 · RC65 · RC74 · RC77 · RC78 · RC80 · RC81 · RC84 · RC100 · RC104 · RC106 · RC111 · RC113 · RC123 · RC124 · K2 · K5 · K7 · K11 · K12 · K13 · K14 · K15 · ST1 · S1 · S2 · S3 · S5 · S6 · S7 · S11 · S12 · S13 · S15 · S17 · S20 · S21 · «baseline-repo» · «cc-commands» · «claude-code-security-review» · «claude-plugins-official» · «claude-security-readme» · «code-review-local» · «code-review-plugin» · «coderabbit-pricing» · «codex-plugin-cc» · «ossf-scorecard-checks» · «pr-review-toolkit-commits» · «ultrareview» · «레포» | E4 의 구성별 잰 결과와 재현 입력 | 없음 | 큼 | 없음 | 교체는 재기의 결과가 있어야 설계할 수 있다 | 없음 | 없음 | 없음 |
| E6 | 판 제약 걷어내기 | 묶음 | devbrew 가 기대는 도구 · 플러그인에 판 제약을 두지 않는다 — 확인한 적 없는 「필요 판」 을 알리는 틀린 정보를 없애고, 없으면 설치하라고 알리는 것만 남긴다 | 한다 의존 표의 최소 판 · 잰 날짜 칸과 판을 견주는 진입 검사 지우기 · 판을 재는 명령 지우기 · 「모든 실패에 대비하지 않는다 — 안 되면 모델이 대처한다」 를 플러그인 작성 문서에 원칙으로 적기 / 안 한다 codex 의 판 검사(E2) · 없을 때 설치하라고 알리는 것 없애기 · 결과 파일의 도구 판 칸(E3) | 없음 | feature/drop-version-floors | shared/deps/check_deps.py, plugins/quality-gates/dependencies.md, plugins/spec-distill/dependencies.md, plugins/project-init/dependencies.md, docs/plugin-authoring.md | C1 · C5 · OQ22 · RC55 · S1 · S16 · «레포» | 없음 | 의존 표와 의존 확인 스크립트의 새 꼴(E5 가 그 두 파일을 고칠 때 그 위에서 한다) | 중간 | E1 · E2 · E3 과 병렬 | 사용자가 2026-12-09 E2 설계 대화에서 정했다 — 판 제약은 틀린 정보를 준다 | 없음 | 없음 | 없음 |

고친 횟수: 0

승인: 「승인」

## 생성 기록

- docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E1.md
- docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E2.md
- docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E3.md
- docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E4.md
- docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E5.md
- docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md
