---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-29-open-issue-cleanup-intent.md
session_id: 9a94f2b0-82ba-4e68-8e2d-3c978aa08064
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "@S1 — 의도 맞추기 기록의 원문 절과 받은 답", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "@S4 — 외부 선례 무관", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "§5 검토 — steelman 0건", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "@S7", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "@S8", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "레포 주장을 산출했다", status: closed, evidence: "@S7", reopened: 0, reopen_log: []}
    - {name: closing_evidence, rationale: "이슈마다 남은 항목과 닫는 증거가 정해져야 로드맵이 끝난다", status: closed, evidence: "@S2 · @S3 · @S5 · @S6", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 0, repo_researcher: 0, open_researcher: 0}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage-mapper, round: 1, batch: 1, changed: [], opened: [OQ1, OQ2], summary: "PR 4개 표에 자리가 없는 이슈 열셋, 허가 절차의 경계, 겹치는 로드맵 셋을 냈다"}
    - {n: 2, device: blind-spot-prober, round: 2, batch: 2, changed: [OQ2], opened: [OQ4, OQ5, OQ6], summary: "숨은 가정 다섯 · 실패 양식 일곱. 무엇이면 끝인지로 묻기, 엔진을 고칠 로드맵 셋의 차례, 원문 보호는 허가와 다른 장치"}
    - {n: 3, device: orchestrator, round: 2, batch: 3, changed: [], opened: [], summary: "맡기로 한 다섯 항목의 지금 코드 자리. 정비 로드맵은 하나도 고치지 않았고 #265 · #266 은 나중에 끝나는 쪽이 닫는다"}
    - {n: 4, device: orchestrator, round: 3, batch: 4, changed: [OQ10], opened: [], summary: "넘긴 질문 넷의 코드를 읽었다. 원격 머신은 등록돼 있고 닿지 않는 상태라 OQ10 의 전제를 고쳤다"}
  saturation_log:
    - {k: 1, round: 2, verdict: not_saturated, basis: "최근 두 묶음이 모두 결정을 바꿨고 OQ8 · OQ9 · OQ10 을 직접 본 조사가 없다", gaps: ["OQ8 · repo-researcher", "OQ9 · repo-researcher", "OQ10 · repo-researcher", "OQ7 · repo-researcher", "OQ2 · orchestrator", "OQ1 OQ6 · orchestrator"], user_choice: S9}
  open_decisions:
    - {id: OQ1, text: "이 로드맵이 어느 이슈까지 맡는가", dimension: closing_evidence, status: resolved, resolved_by: S2}
    - {id: OQ2, text: "정비 로드맵 E7 이 고치지 않고 닫기로 한 #265 의 10 · 11 · 16 · 20번과 #266 의 12번을 이 로드맵이 맡는가", dimension: closing_evidence, status: resolved, resolved_by: S3}
    - {id: OQ3, text: "이 단계에서 외부 선례를 찾는가", dimension: landscape, status: resolved, resolved_by: S4}
    - {id: OQ4, text: "동작을 먼저 정해야 하는 이슈(#442 #451 #456, #267 · #377 의 큰 항목)는 무엇이면 끝인가", dimension: closing_evidence, status: resolved, resolved_by: S5}
    - {id: OQ5, text: "돌려서 확인할 이슈에서 문제가 재현되지 않으면 어떻게 하는가", dimension: closing_evidence, status: resolved, resolved_by: S6}
    - {id: OQ6, text: "맹점 조사가 낸 위험을 로드맵의 규칙으로 받는가", dimension: blind_spot, status: resolved, resolved_by: S7}
    - {id: OQ7, text: "문서 리뷰에서 허가 절차 말고 남은 멈추는 질문까지 줄이는가와 그 기준(다른 세션이 전한 말이라 직접 확인이 필요하다)", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ8, text: "#590 의 1번 — 마지막 codex 답이 실패했을 때 앞서 받은 지적을 넣고 실패를 알리는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ9, text: "#377 — 막는 지적이 없거나 사용자가 지적을 남기기로 해서 닫힌 리뷰 뒤에 올라온 커밋을 머지 관문이 어떻게 다루는가, 리뷰 없이 가기로 한 뒤나 리뷰가 도는 중에 제안을 고를 수 있게 하는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ10, text: "#451 — 원격 확인을 무엇으로 하는가(등록된 머신 `air` 가 지금 닿지 않는다)", dimension: open_questions, status: resolved, resolved_by: S10}
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "①②③ 모두 (Recommended) — 코드를 고치거나 걷어내면 닫히는 것 · 직접 돌려 보고 결과를 적어야 닫히는 것 · 동작을 먼저 함께 정해야 하는 것을 모두 이 로드맵이 맡는다"
  - id: S3
    source: chosen
    round: 1
    text: "맡아서 해결 (Recommended) — #265 의 10 · 11 · 16 · 20번과 #266 의 12번"
  - id: S4
    source: chosen
    round: 1
    text: "외부 선례 무관 (Recommended) — 레포 안의 결함을 고치고 걷어내는 일이라 지금은 찾지 않는다. 필요한 에픽만 설계할 때 찾는다"
  - id: S5
    source: chosen
    round: 2
    text: "구현해서 머지까지 (Recommended) — 동작을 먼저 정해야 하는 이슈는 설계를 함께 정하고 만들어 머지한 뒤 닫는다"
  - id: S6
    source: chosen
    round: 2
    text: "잰 것을 적고 닫기 (Recommended) — 무엇을 몇 번 돌릴지 먼저 정해 돌리고, 조건과 결과를 이슈에 적고 닫는다. 나중에 실제로 생기면 다시 연다"
  - id: S7
    source: chosen
    round: 2
    text: "다섯 다 두기 (Recommended) — (1) 고치기 직전에 코드를 다시 확인한다 (2) 문서 리뷰 엔진은 이 로드맵이 먼저 고치고 다른 두 로드맵이 그 뒤에 고치며, 사용자 원문을 못 고치게 하는 보호는 남긴다 (3) 이슈는 모든 항목이 끝난 것을 확인한 뒤 사용자 승인을 받아 닫고, PR 에 자동으로 닫는 말을 쓰지 않는다 (4) 지휘 도구의 결함을 새로 찾아도 이 로드맵에 더하지 않는다 (5) 에픽은 되도록 적게 나눈다. 로드맵 문서에만 적고 레포의 지침이나 장치는 바꾸지 않는다"
  - id: S8
    source: chosen
    round: 2
    text: "이대로 넘기기 (Recommended) — 넷(문서 리뷰에 남은 멈추는 질문과 그 기준 · #590 의 1번 · #377 의 새 커밋 · #451 의 확인 방법)을 열린 질문으로 적고 해당 에픽의 설계 대화에서 정한다"
  - id: S9
    source: chosen
    round: 3
    text: "여기서 마치기 (Recommended) — 판정이 「아직」 인 채로 조사를 마쳤다고 기록에 남긴다. 남은 넷은 에픽마다 설계할 때 코드를 다시 확인하고 정한다"
  - id: S10
    source: chosen
    round: 3
    text: "그때 켜 두겠음 (Recommended) — #451 을 확인할 차례에 맥북에어를 켜 달라고 말하면 켜 둔다"
  - id: S11
    source: chosen
    round: 3
    text: "나눈다 — 로드맵 잡기로 (Recommended) — 지금까지의 내용을 문서로 확정한 뒤 에픽 표를 만들어 승인받는다. 에픽은 열 개보다 적게 묶는다"
  - id: S12
    source: chosen
    round: 4
    text: "여기서 해결 (Recommended) — 다섯을 그대로 맡고, 정비 로드맵이 먼저 닫지 않게 한다는 것을 문서에 적는다. 「맡은 곳이 없는」 이라는 말은 사실대로 고친다."
  - id: S13
    source: chosen
    round: 4
    text: "여기가 먼저 (Recommended) — #451 · #456 을 E5 앞에 하고 대시보드 로드맵에 알린다. 지금 그쪽 E1 이 같은 파일을 고치고 있어 E1 의 머지는 기다린다(E1 조건은 리뷰어가 아니라 제가 더한 것)."
  - id: S14
    source: chosen
    round: 4
    text: "원문은 막고 되돌리기 (Recommended) — 사용자 원문이 바뀌면 승인을 막고 되돌리게 한다. 보이기만 하는 것은 목표 · 범위 같은 절에만 적용한다."
  - id: S15
    source: chosen
    round: 4
    text: "확인 둘은 여기서 (Recommended) — 글 세 칸은 E7 이 고치고, 재 보는 일 둘은 이 로드맵이 맡는다. 정비 로드맵에 알리고 나눠 맡는 이슈로 적는다."
  - id: S16
    source: chosen
    round: 4
    text: "알리고 예약하기 (Recommended) — 에픽 표를 승인받으면 곧바로 두 로드맵의 리더에게 순서를 알리고, 엔진 에픽에 고칠 폴더를 예약으로 적는다."
  - id: S17
    source: chosen
    round: 4
    text: "한 번 정하면 안 묻기 (Recommended) — 이미 고치기로 하신 보호 절은 다음 라운드에 다시 묻지 않게 이 부분도 함께 손본다. 처음 한 번은 묻는다."
  - id: S18
    source: chosen
    round: 4
    text: "게시도 skill 로 (Recommended) — 둘째 항목도 이 로드맵이 해결한다. 어떤 skill 로 할지는 그 에픽의 설계 대화에서 정한다."
  - id: S19
    source: chosen
    round: 5
    text: "남은 것도 해결 (Recommended) — 두 부분을 걷은 뒤 남는 항목도 이 로드맵이 해결한다. 먼저 재현해 보고, 재현되지 않으면 정하신 대로 잰 것을 적고 끝낸다. 일이 꽤 는다."
  - id: S20
    source: chosen
    round: 5
    text: "덧붙인 말을 뺀다 (Recommended) — 「새로 찾은 지휘 도구의 결함을 고치는 일」 만 범위 밖으로 남긴다. 이슈에 적힌 확인은 범위 안이다."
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
각 이슈 중 지금 진행 가능한거를 최대한 닫으려 함 그 중 너무 과한 이슈의 경우는 진행 안하고 닫거나 내용을 축소 시키거나 오히려 관련 장치나 글을 제거하는 방향으로 가자
~~~

## 문답

### 라운드 1
- Q1 물은 것: 실제로 겪은 문제와 사용자에게 틀린 정보를 보이는 문제만 고치고, 드문 경우와 테스트 빈틈은 이유를 적고 닫을까. 고칠 것은 #544(다른 지적이 하나로 합쳐져 빠짐 · 같은 지적이 여러 번 세어짐 · 안 돌린 테스트가 「새 실패 0」 으로 나옴 · 끄기 스위치 설명이 틀림) · #558(답을 기록하는 명령의 따옴표 둘, 1 · 2번) · #559(리뷰를 중간에 멈추면 「리뷰 중」 표시가 남음, 3번) · #590(마지막 codex 호출이 실패하면 앞서 받은 지적도 빠짐, 1번) · #277(리뷰어에게 `REVIEW.md` 가 있으면 읽으라는 한 문장)만 남는다. #555 · #578 · #594 는 고치지 않고 닫는다
  - 추천: 네 · 근거: 사용자의 말 · 단점: 옛 git 에서 나오는 틀린 안내(#594)처럼 드물지만 진짜인 결함이 남는다
  - 답: [추천 수락]
- Q2 물은 것: 작업 없이 이유만 적고 닫을까 — 이미 됐거나 맡은 곳이 있는 #445(PR #536, 나머지는 지휘 맥락 경제 E6) · #479(PR #553 · #580) · #400(skill 크기 로드맵), 지켜보기만 하는 #511 · #541 · #591 · #492(겪으면 새로 연다), 새 기능 #456
  - 추천: 네 · 근거: 읽은 사실 · 단점: 지켜보던 것을 잊을 수 있다
  - 답: [추천 수락]
- Q3 물은 것: 정비 로드맵 E9 가 닫기로 한 것 가운데, 그 리더에게 알린 뒤 필요한 PR 이 모두 머지된 8개(#267 · #377 · #480 · #487 · #488 · #490 · #513 · #519)는 여기서 바로 닫고, 아직 PR 을 기다리는 5개(#265 · #266 · #457 · #468 · #510)는 E9 에 맡길까
  - 추천: 네 · 근거: 읽은 사실(E9 설계문서) · 단점: 5개는 #584 와 E9 의 뒤 PR 이 머지될 때까지 열려 있다. #488 의 작은 제안 약 40개는 하나씩 확인하지 않고 한꺼번에 「하지 않음」 으로 적는다
  - 답: [추천 수락]
- Q4 물은 것: #361 — 코드 리뷰에서 재비판이 심각도를 낮춘 지적을 되올릴지 묻는 질문과 그 처리 절차를 없애고 결과의 제안 목록에만 보일까. 같은 이슈의 「게시를 skill 로」 는 하지 않고 닫는다
  - 추천: 네 · 근거: 읽은 사실(질문이 어디서 왜 나왔는지 두 번 되물은 기록) · 단점: 잘못 낮춘 지적을 버튼으로 되돌릴 수 없어 목록을 보고 직접 고치라고 해야 한다. 「게시를 skill 로」 는 사용자가 직접 낸 의견이었다
  - 답: [추천 수락]
- Q5 물은 것: #582 · #559 — 문서 리뷰가 지적과 무관하게 바뀐 절을 다음 라운드에 묻는 질문과 허가 절차를 없애고 「지적 없이 바뀐 절」 목록만 알릴까
  - 추천: 네 · 근거: 읽은 사실(고치겠다고 답한 것을 라운드마다 다시 물은 재현 기록) · 단점: 리뷰 중에 엉뚱한 절이 바뀌어도 멈추지 않으니 목록을 직접 봐야 한다. 엔진과 테스트를 꽤 많이 고친다
  - 답: [추천 수락]
- Q6 물은 것: #542 — 작은 문제들은 고치지 않고, 이슈가 「덜어낼 후보」 로 적은 두 부분(승인 커밋을 이력에서 찾는 것 · 확인 안 된 줄을 참고 절에 뒀다 되돌리는 것)을 걷어낸 뒤 닫을까. 하신 말을 다음 에픽 설계로 잇는 기능은 남긴다
  - 추천: 네 · 근거: 사용자의 말 · 단점: 머지된 지 나흘 된 기능이라 두 부분이 정말 필요 없는지 써 본 기록이 없다
  - 답: [추천 수락]
- Q7 물은 것: 장치는 지금대로 두고 이슈만 닫을까 — #430(agent 의 도구 제한) · #442(사용자 원문의 위조 방지 규칙)
  - 추천: 네 · 근거: 읽은 사실 · 단점: 조사 agent 는 계속 명령을 직접 돌려 보지 못하고, 일부 원문은 글자 그대로 실리지 못한다
  - 답: [추천 수락]
- Q8 물은 것: #451(여러 머신의 같은 레포를 Lookout 에서 하나로 보이기)은 닫지 않고 열어 둘까. 대시보드와 지휘 로드맵이 맡은 #450 · #499 · #530 도 그대로 둔다
  - 추천: 네 · 근거: 사용자의 말(2026-12-10 「이거 해소 필요해」) · 단점: 열린 이슈가 4개 더 남는다
  - 답: [추천 수락]
- Q9 물은 것: 앞으로 드문 경우와 테스트 빈틈은 이슈로 만들지 않고 PR 에 「하지 않음」 으로만 적게 지침 한 문단을 고칠까
  - 추천: 네 · 근거: 모델 짐작 · 단점: 작은 제안은 나중에 PR 본문을 뒤져야 찾을 수 있다
  - 답: [추천 수락]

받은 답:
~~~
yes
~~~

### 라운드 2
- Q1 물은 것: 문서 리뷰의 되묻기를 걷은 뒤, 지적 없이 바뀐 목표 · 범위 · 제약 · 수용 기준 같은 절을 A(승인을 물을 때 목록 맨 위에 바뀐 내용과 함께 알리기만 한다)와 B(이런 절만 계속 묻는다) 중 어느 쪽으로 할까
  - 추천: A · 근거: 읽은 사실(되묻기는 2026-09-06 사용자 결정을 지키려고 만든 장치다) · 단점: 목록을 안 보고 승인하면 지나간다
  - 답: [추천 수락]
- Q2 물은 것: 문서 리뷰의 허가 절차를 통째로 걷을까, 질문만 끌까. 이슈 21개를 설계 승인 뒤 바로 닫는 차례표도 함께 보였다
  - 추천: 통째로 걷기 · 근거: 읽은 사실 · 단점: 고치기로 한 것을 빠뜨려도 엔진이 알려 주지 않는다
  - 답: [직접 말함]

받은 답:
~~~
a
~~~

~~~
하지 않음으로 하는게 아니라 해야지, 너는 이슈를 해결하라고 시작한건데,
~~~

### 라운드 3
- Q1 물은 것: 이슈 38개를 모두 해결해서 닫는 것을 기본으로 바꾼 묶음표(이미 해결됨 8 · 다른 로드맵이 하는 중 10 · 바로 고칠 결함과 테스트 8 · 걷어내며 해결 5 · 직접 돌려서 확인 3 · 설계 대화가 필요 4)를 보이고, 문서 리뷰(#582 · #559)의 허가 절차를 통째로 걷을까
  - 추천: 통째로 걷기 · 근거: 읽은 사실 · 단점: 고치기로 한 것을 빠뜨려도 엔진이 알려 주지 않는다
  - 답: [추천 수락]

받은 답:
~~~
그래
~~~

### 라운드 4
- Q1 물은 것: 파일이 풀리는 차례로 PR 4개로 나누는 순서로 첫 PR 의 설계문서를 쓸까
  - 추천: 그 순서로 쓰기 · 근거: 읽은 사실 · 단점: 한 이슈가 여러 PR 에 걸쳐 늦게 닫힌다
  - 답: [추천 수락]
- Q2 물은 것: 첫 PR 설계대로 75개를 고치고, 테스트 4개를 지우고, 네 가지는 뺄까
  - 추천: 그대로 하기 · 근거: 읽은 사실 · 단점: 뺀 네 가지는 고쳐지지 않는다
  - 답: [추천 수락]
- Q3 물은 것: D5 를 뒤로 미룬 구현 계획대로 시작할지와, 구현 방법(Native · Subagent-driven)
  - 추천: Native · 근거: 읽은 사실 · 단점: 중간에 독립된 검토가 없다
  - 답: [직접 말함]

받은 답:
~~~
이슈를 닫는걸 하고 있는거지? 다른걸 하는게 아니라 지침을 바꾸는거하는거도 아니고

그래 그 순서로 설계문서 써줘

그래

그래 적절한 방식으로 그리고 로드맵 방식을 한번 타야겠는데
~~~

## 뒤 단계로 넘김
- 없음

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 추론: 「yes」 를 아홉 질문의 추천을 모두 받은 것으로 읽었다. 정한 것을 이슈 38개로 풀면 이렇다.
  - 지금 닫기 21개 — 됨 · 맡은 곳 있음: #267 #377 #400 #445 #479 #480 #487 #488 #490 #513 #519 / 하지 않음: #430 #442 #456 #492 #511 #541 #555 #578 #591 #594
  - 고치거나 걷어낸 뒤 닫기 8개 — #277 #361 #542 #544 #558 #559 #582 #590
  - 정비 로드맵 E9 에 맡기기 5개 — #265 #266 #457 #468 #510
  - 열어 두기 4개 — #450 #451 #499 #530
- 추론: 라운드 1 의 첫 문장은 수를 「지금 26개 · 고친 뒤 7개 · 나머지 5개」 로 잘못 말했다. 이슈별 처분은 질문의 글 그대로이고 바른 수는 위와 같다.
- 추론: Q1 의 #559 는 3번(표시 해제)만 고친다. 1 · 2번은 Q5 의 허가 절차를 걷으면 사라지고, 나머지는 하지 않음으로 닫는다. #590 의 2 – 5번, #558 의 3 · 5 · 6번, #544 의 나머지 작은 것 둘(외부 리뷰어에게 작업 폴더를 고치지 말라는 말 · 끝 값 대조)도 하지 않음이다.
- 읽은 사실(`origin/main` `02294756c`, 2026-12-29):
  - 정비 로드맵 E9 의 설계(`docs/superpowers/specs/2026-12-28-stale-closing-design.md`, 브랜치 `feature/stale-closing`, PR #601)가 받은 이슈 18개의 처분 표를 갖고 있다. 이슈 · 폴더 정리 목록은 아직 승인 전이라고 적혀 있었다.
  - #544 · #558 · #578 · #594 의 주요 항목은 코드에 그대로 남아 있다. #559 의 「원장 정리의 출력이 너무 길다」 와 「`.git` 이 링크인 레포」 는 이미 고쳐졌다.
  - 의도 기록은 줄마다 빈칸 넷을 들여 실려 `## 제목` 줄이 #442 의 1번에 걸리지 않는다(`plugins/spec-distill/scripts/record_source.py`).
  - agent 14개가 모두 `tools:` 목록을 갖고 있다. 다섯은 웹 도구가 있다.
- 읽은 사실(겹침): `feature/quality-pipeline-compaction` 이 `quality-pipeline/SKILL.md` 와 `verdict.py` 를 고친다(#361 · #544). #584 가 `user_words.py` · `user-words.md` · `deferrals.md` 를 고친다(#542 · #558 의 2번 · Q9). #601 이 `docreview_state.py` 의 주석과 `spec-review/SKILL.md` 를 고친다(#582 · #559). skill 크기 로드맵 E4 와 대시보드 E4 도 문서 리뷰 엔진을 고칠 예정이다.
- 열린 것: PR 을 몇 개로 나누고 어떤 차례로 할지. 전에 정한 규칙(정비 로드맵 S6 「열린 PR 의 파일만 기다린다」)대로면 겹치지 않는 #558 의 1번 · #590 이 먼저다.
- 열린 것: E9 의 리더 세션에 8개를 여기서 닫는다고 알리는 일은 아직 하지 않았다. 이슈는 하나도 닫거나 고치지 않았다.
- 확인 못 함: 이슈의 작은 항목 하나하나가 지금도 남아 있는지. 주요 항목만 코드와 대조했다. E9 의 8개에 필요한 PR 이 모두 머지됐다는 것은 E9 설계문서의 표와 머지 목록으로 보았고 고친 코드는 다시 읽지 않았다.
- 확인 못 함: Q5 에서 걷는 범위가 `docreview_state.py` 의 어디까지인지.
- 추론(라운드 2 뒤): 라운드 2 의 둘째 답은 라운드 1 의 Q1 · Q2 · Q7 · Q9 에서 「하지 않음」 으로 닫기로 한 것을 뒤집는다. 위의 이슈별 목록 가운데 「하지 않음」 은 더는 쓰지 않는다. 기본은 고치는 것이다. 허가 절차를 통째로 걷을지는 이 답으로 정해졌다고 읽지 않았다.
- 추론(라운드 3 뒤): 묶음마다의 이슈 — 이미 해결됨 #267 #377 #479 #480 #487 #490 #513 #519 / 다른 로드맵이 하는 중 #265 #266 #400 #445 #450 #457 #468 #499 #510 #530 / 바로 고칠 결함과 테스트 #488 #541 #555 #558 #559 #578 #590 #594 / 걷어내며 해결 #277 #361 #542 #544 #582 / 직접 돌려서 확인 #492 #511 #591 / 설계 대화가 필요 #430 #442 #451 #456. 라운드 1 의 Q9(작은 것은 이슈로 만들지 않는 지침)는 만들지 않는다.
- 정정(항목마다 코드와 대조한 뒤): 라운드 3 의 「이미 해결됨 8개」 는 틀렸다. PR 이 머지된 것만 보고 항목까지 끝났다고 여겼다. 남은 것 없이 닫을 수 있는 것은 #490 하나다. #479 는 「다시 합칠 때 실제로 겹친 횟수」 재기가 남았고, #267 · #377 · #480 · #487 · #513 · #519 는 남은 항목이 있어 고치는 묶음으로 옮긴다. #267 의 큰 항목은 따로 묻는다.
- 정정(같은 때): #430 은 다른 세션의 감사가 맡는다. 여기서는 설계하지 않는다.
- 열린 것: E9 의 리더 세션에 위 여섯 이슈를 「하지 않음」 으로 닫지 말아 달라고 알렸다. 답은 아직 받지 않았다.
- 읽은 사실(다른 세션이 전한 말, 2026-12-29): 문서 리뷰의 되묻기와 남은 멈추는 질문은 여기서 한 번에 끝내기로 사용자가 정했다고 한다. 전한 기준은 이렇다 — 질문은 대부분 멈추지 않는 상기로 바꾸고, 목표나 범위가 사용자의 말과 달라질 때 · 기능이나 성능이 달라질 때 · 되돌리기 어려운 일 · 보안과 동의만 멈춰서 묻는다. 이 세션에서 직접 들은 말은 아니다. 문서 리뷰 설계를 승인받을 때 함께 확인한다.
- 읽은 사실: 정비 로드맵의 리더가 #267 · #377 · #480 · #487 · #488 · #513 · #519 와 #510 의 1 · 2번을 여기서 맡는 것을 그쪽 사용자 창에서 승인받았다고 알려 왔다.
- 추론(라운드 4 뒤): 마지막 답을 「첫 PR 의 구현을 시작하고, 방법은 모델이 고르고, 전체 일은 로드맵으로 진행한다」 로 읽었다. 첫 PR 은 별도 워크트리의 담당자가 구현하고, 로드맵은 이 기록에서 컨텍스트 쌓기로 시작한다.
- 읽은 사실: 첫 PR 의 설계는 `docs/superpowers/specs/2026-12-29-open-issue-fixes-1-design.md`, 계획은 `docs/superpowers/plans/2026-12-29-open-issue-fixes-1.md` 다. 둘 다 이 브랜치에 있다.
~~~~

## audit §2 대기 줄

- 포화 판정 1: 아직 — 빈 곳 6개
- 사용자 종료(@S9) — 마지막 판정 아직

### 조사 1 — coverage-mapper · R1 · 묶음 1

~~~~
```yaml
derived_dimensions:
  - name: "이슈 항목 단위의 처분과 닫힘 증거"
    rationale: "이 로드맵의 목표는 이슈를 닫는 것인데 지금 단위는 이슈 번호다. 메모가 '이미 해결됨' 분류를 스스로 고쳤고(RC1), 4-PR 표에는 #277 #361 #442 #451 #456 #479 #490 #492 #511 #542 #544 #582 #591 의 자리가 없다(RC2). 이슈 글 자체가 낡은 항목도 있다(RC3, RC4). 이슈 → 남은 항목 → 에픽/PR → 닫는 증거의 대응이 없으면 빠진 항목과 이미 없는 항목을 가르지 못한다. 로드맵의 에픽 칸에는 닫을 이슈를 적는 자리가 없다(RC5)."
  - name: "다른 로드맵 · 열린 브랜치와의 소유권과 파일이 풀리는 차례"
    rationale: "같은 이슈 여럿이 stale-drift 로드맵의 E4 · E6 · E7 에 배정돼 있고 E9 가 닫기까지 맡는다(RC6). 문서 리뷰 엔진은 skill-size E4 와 artifact-dashboard E4 도 고친다(RC7, RC8). skill-size E4 는 경로 예약이 '없음' 이라 도구의 겹침 계산에 나오지 않는다(RC7). 겹침 계산은 한 로드맵 안의 블록만 보고, 로드맵 사이의 기다림은 산문으로만 적는다(RC9). 누가 고치고 누가 닫는지, 무엇이 머지돼야 시작하는지를 에픽마다 정해야 한다."
  - name: "문서 리뷰 허가 절차 제거의 실제 경계와 제거 뒤의 상태 전이"
    rationale: "메모의 '확인 못 함' 항목이다. docreview_state.py 안에서 끝나지 않고 route · anchor · 절차 글 · 소비 skill 둘 · fixture 까지 닿는다(RC10~RC18). 호출만 지우면 세 가지가 깨진다. (1) 채택한 결정이 승인을 계속 막는다(RC11, RC12). (2) 진행이 0 으로 남아 '진전 없음' 이 거짓으로 설 수 있다(RC13). (3) 보호 절 지적의 decide 승격이 남으면 질문이 오히려 는다(RC14). 불변 절(brief §6 사용자 원문)과 결정 기록의 울타리를 함께 걷는지는 따로 정할 일이다(RC16)."
  - name: "멈추는 질문의 범위와 그 기준의 출처"
    rationale: "문서 리뷰 재질문을 없애는 것은 이 세션에서 받은 답이지만, 남은 멈춤 질문까지 한 번에 정리하라는 말과 네 가지 기준은 다른 세션이 옮긴 말이고 메모도 직접 들은 말이 아니라고 적었다(RC19). 같은 기록의 라운드 4 답은 '지침을 바꾸는거하는거도 아니고' 다. 어느 질문까지가 이슈 해결이고 어디부터 새 정책인지 경계가 필요하다. #361 이 여기에 걸린다: 질문 하나가 아니라 판정 펜스와 두 플러그인의 기록 형식에 묶여 있다(RC20, RC21)."
  - name: "걷어내는 장치가 지키던 것과 테스트 삭제 승인"
    rationale: "걷어내는 묶음은 결함 수정과 위험이 다르다. 얼림 · 허가는 '목표 · 범위 · AC 를 바꾸는 수정은 사용자 결정 뒤' 라는 2026-09-06 설계를 집행한다(RC22). #542 쪽에는 '누가 한 말인지 확인되지 않은 줄' 을 표에서 빼는 신뢰 확인이 붙어 있고, 걷을 수 있는 승인 커밋 대조와는 코드가 갈린다(RC23, RC24). 테스트를 지우려면 표를 사용자에게 보이고 승인받아야 하므로(RC25) 에픽마다 사용자 승인 지점이 하나 더 생긴다."
  - name: "고칠 코드가 정해지지 않은 이슈의 증거와 종료 조건"
    rationale: "직접 돌려 확인할 #492 #511 #591, 겹친 횟수를 재야 하는 #479, 설계 대화가 필요한 #442 #451 #456, 큰 항목을 따로 물어야 하는 #267 은 PR 머지로 닫히지 않는다(RC1, RC26). 무엇을 돌려 어떤 결과면 닫는지, 재현되지 않으면 어떻게 하는지, 설계 대화의 산출물이 무엇인지가 없으면 로드맵이 끝나지 않는다."
  - name: "에픽 수와 PR 마다 드는 확인 비용"
    rationale: "PR 마다 전체 테스트와 순서 목록을 거치고, 심볼릭 링크로 싣는 shared 파일을 바꾸는 PR 은 전체 테스트를 건너뛸 수 없다(RC27). 문서 리뷰 엔진은 그 shared 파일이다. 이미 승인된 첫 PR 과 4-PR 표를 에픽으로 옮길 때 이슈별로 쪼갤지 파일이 풀리는 때로 묶을지가 비용을 정한다. 사용자 원문의 '너무 과한 이슈는 축소하거나 제거' 와도 닿는다."

neglect_flag: true
neglected_dimensions:
  - "고칠 코드가 정해지지 않은 이슈의 증거와 종료 조건"
  - "이슈 항목 단위의 처분과 닫힘 증거"
  - "다른 로드맵 · 열린 브랜치와의 소유권과 파일이 풀리는 차례"
confidence: 0.75

evidence: []

repo_claims:
  - id: RC1
    path: "docs/superpowers/intent/2026-12-29-open-issue-cleanup-intent.md"
    anchor: "## 모델의 메모"
    line: 119
    claim: "앞의 '이미 해결됨' 분류를 고쳐, 남은 일 없이 닫을 수 있는 것은 #490 뿐이고 #479 는 실제로 겹친 횟수를 재야 하며 #267 의 큰 항목은 따로 묻는다고 적었다."
    touches: []
    decides: []
  - id: RC2
    path: "docs/superpowers/specs/2026-12-29-open-issue-fixes-1-design.md"
    anchor: "4-PR 표(PR 1~4 와 닫는 이슈)"
    line: 40
    claim: "표는 #519 #555 #578 / #590 / #541 #558 #594 / #480 #487 #488 #513 #559 와 뒤 설계로 미룬 #267 #377 을 배치한다. #277 #361 #442 #451 #456 #479 #490 #492 #511 #542 #544 #582 #591 의 자리는 없다."
    touches: []
    decides: []
  - id: RC3
    path: "docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.state.md"
    anchor: "#442 의 8번 항목 · #487 의 build_brief_bundle.py 「형제」 주석 항목"
    line: 5205
    claim: "이전 조사가 #442 의 8번은 호출자가 없어져 대상이 없고 #487 의 해당 주석도 이미 없다고 기록했다. 이슈 글의 항목을 그대로 과제로 옮길 수 없다. (이전 조사의 기록이며 이번에 이슈 본문과 대조하지는 않았다.)"
    touches: []
    decides: []
  - id: RC4
    path: "plugins/quality-gates/scripts/verdict.py"
    anchor: "new_failures_value"
    line: 136
    claim: "잰 수가 0 이면 `unmeasured`, 원인이 있으면 `<n>-partial` 을 내고 화면 줄은 「안 잼」 · 「확인 못 한 것 있음」 으로 쓴다. 메모가 '코드에 그대로' 라고 한 #544 의 '안 돌린 테스트가 새 실패 0 으로 나옴' 은 이 경로에서 적어도 일부 처리돼 있다. 돌린 파일 안에서 건너뛴 테스트의 경우는 확인하지 못했다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/references/roadmap-ontology.md"
    anchor: "에픽의 칸 목록"
    line: 19
    claim: "에픽의 칸에 그 에픽이 닫는 이슈를 적는 칸이 없다."
    touches: []
    decides: []
  - id: RC6
    path: "docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md"
    anchor: "E9 — 이 로드맵이 받은 이슈 닫기"
    line: 129
    claim: "E4(57행)가 #267 #377 #266 일부, E6(85행)이 #487 #488 #490 #480, E7(99행)이 #265 #457 #492 #468 을 맡고 E9 가 받은 이슈 닫기를 맡는다. 새 로드맵의 대상과 #267 #377 #480 #487 #488 #490 #492 가 겹친다."
    touches: []
    decides: []
  - id: RC7
    path: "docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md"
    anchor: "E4 — reviewing-brief 와 두 skill 이 함께 쓰는 엔진"
    line: 42
    claim: "문서 리뷰 엔진과 spec-review 를 고치는 에픽인데 경로 예약이 '없음' 이고, '안 한다' 에 리뷰어 · 상한 · 판정 기준 바꾸기를 적었다. E5(52행)는 quality-pipeline 을 고치지만 예약 목록에 verdict.py 가 없다."
    touches: []
    decides: []
  - id: RC8
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md"
    anchor: "E4 의 경로 예약"
    line: 42
    claim: "`docreview_ask.py` · `docreview_state.py` · `reviewing-document.md` 를 예약했다. 허가 절차 제거와 같은 파일이다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "overlaps"
    line: 1186
    claim: "겹침 계산은 한 로드맵의 블록 사이에서만 한다. 이 파일에서 「막힘」 을 읽는 코드는 grep 에 나오지 않았으므로 다른 로드맵을 기다린다는 말은 산문으로만 남는다."
    touches: []
    decides: []
  - id: RC10
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "exempt_scopes"
    line: 885
    claim: "라운드 사이 변경을 면제할 범위를 허가 앵커 · 관련 절 · 적용된 fix 범위 · 결정 기록 판정으로 만든다. 허가를 걷으면 `round_diff`(935행) · `cmd_declare_related`(1513행) · `cmd_related_changes`(1557행) · `revert_hit`(1598행) · `cmd_decide` 의 되돌리기 허가(1610행) · `_log_verdicts`(655행)가 함께 걸린다."
    touches: []
    decides: []
  - id: RC11
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "GATE_ROWS"
    line: 1189
    claim: "채택만 된 결정(`adopted`)은 승인을 막는 행이다. 적용되지 않은 fix, 만료, escalated 행도 같은 표에 있다."
    touches: []
    decides: []
  - id: RC12
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "observe_ledger"
    line: 1820
    claim: "`adopted` 를 `applied`/`expired` 로, `intent_passed` 를 `applied` 로 옮기는 자리다. 얼림 비교와 함께 이것까지 걷으면 채택한 결정이 막는 상태에서 나오지 못한다. 걷을 것은 '허가 없는 변경을 질문으로 만드는 일' 이고 '적용됐는지 관측하는 일' 은 대체물이 있어야 한다."
    touches: []
    decides: []
  - id: RC13
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "g[\"stagnation\"]"
    line: 2097
    claim: "stagnation 은 2라운드 이상 · 열린 계보가 앞 라운드와 같음 · progress 0 일 때 서고, 서면 `approval_gate_open`(2104행)이 열린다. progress 는 observe_ledger 의 관측으로 오르므로 관측을 걷으면 거짓으로 설 수 있다."
    touches: []
    decides: []
  - id: RC14
    path: "shared/docreview/scripts/docreview_route.py"
    anchor: "_permit_covers"
    line: 248
    claim: "보호 절의 지적은 이번 라운드 허가가 그 앵커를 덮지 않으면 decide 로 승격된다(`_classify_items`, 812행). 허가만 없애고 승격을 남기면 이미 채택한 절의 지적이 라운드마다 다시 질문이 된다."
    touches: []
    decides: []
  - id: RC15
    path: "shared/docreview/scripts/docreview_route.py"
    anchor: "_auto_decides"
    line: 823
    claim: "`frozen_change` 질문은 diff 에서 여기서 만들어진다(838~846행). 같은 함수가 escalated 와 만료 재상정 질문도 만들고, `_decision_footprint`(701행)는 모순 판정에 허가의 앵커를 쓴다. '되묻기' 의 발생 자리는 state 가 아니라 route 다."
    touches: []
    decides: []
  - id: RC16
    path: "plugins/spec-distill/references/docreview-profiles/brief.md"
    anchor: "immutable: [\"^6\\\\.\"]"
    line: 6
    claim: "brief 는 §6 을 불변, §1 을 보호로 둔다. design-doc 프로필은 불변이 없고 보호 제목 여섯이다. 라운드 2 의 답은 목표 · 범위 · 제약 · 수용 기준 절을 두고 받은 것이라 brief 의 불변 절까지 뜻하는지는 그 답에서 나오지 않는다."
    touches: []
    decides: []
  - id: RC17
    path: "shared/docreview/scripts/docreview_anchor.py"
    anchor: "cmd_check_intent"
    line: 129
    claim: "계약이 둘이다. `--decision-id` 갈래(168~183행)는 허가를 읽고, fix 갈래는 불변 · 보호 · 범위 밖을 거부해 escalated 로 보낸다. 앞 갈래만 허가 절차에 속한다."
    touches: []
    decides: []
  - id: RC18
    path: "shared/tests/fixtures/docreview/cases.sh"
    anchor: "case_T18_adopt_issues_permit"
    line: 419
    claim: "허가 · 얼림 · 재상정을 재는 케이스가 AC38 묶음(453~1174 · 4498~4712행), `case_T35_frozen_change_auto_decide`(2297행) 등으로 많고 golden 과 변이 테스트도 있다. 소비 쪽은 reviewing-document.md 96~101행, spec-review SKILL.md 387 · 652 · 654행, reviewing-brief SKILL.md 556 · 644행이다."
    touches: []
    decides: []
  - id: RC19
    path: "docs/superpowers/intent/2026-12-29-open-issue-cleanup-intent.md"
    anchor: "## 모델의 메모"
    line: 122
    claim: "남은 멈춤 질문을 여기서 한 번에 정리하라는 말과 멈출 때의 기준은 다른 세션이 옮긴 것이고 이 세션에서 직접 들은 말이 아니라, 설계 승인 때 확인한다고 적었다."
    touches: []
    decides: []
  - id: RC20
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "낮춘 지적 질문과 판정 펜스의 QG_ARGS_RR"
    line: 1155
    claim: "낮춘 지적 질문(846~903행)의 답은 판정 펜스(1155~1241행)와 R24 표(1596행)까지 이어진다. #361 을 걷으면 판정 인자와 `synthesize_findings.py` 의 `--restore-lowered`(848행)도 정리 대상이다."
    touches: []
    decides: []
  - id: RC21
    path: "plugins/spec-distill/scripts/qg_review_state.py"
    anchor: "PICK_KINDS = (\"고른 제안\", \"되올린 지적\")"
    line: 95
    claim: "spec-distill 이 qg 의 「되올린 지적」 을 기록 종류로 읽는다(1037~1047행, `qg_review_file.py` 58행의 FINDING_KINDS 도). #361 은 두 플러그인에 걸친다."
    touches: []
    decides: []
  - id: RC22
    path: "docs/superpowers/specs/2026-09-06-document-review-redesign-design.md"
    anchor: "C2 · D12"
    line: 98
    claim: "목표 · 범위 · 제약 · Non-goal · 아키텍처 · trade-off · AC 를 바꾸는 수정은 사용자 결정 뒤에 한다는 결정이 얼림(461~462행)과 허가(489~495행)의 근거다. 걷으면 이 결정을 바꾸거나 다른 방법으로 지켜야 한다."
    touches: []
    decides: []
  - id: RC23
    path: "plugins/spec-distill/scripts/user_words.py"
    anchor: "_droppable"
    line: 1333
    claim: "승인 커밋 대조(`_approval_commits` 911행 · `_approved_with` 924행)는 빼기(drop)의 이 함수에서만 쓰인다. `design_state`(866행)는 더하기에도 쓰이므로 함께 지울 수 없다."
    touches: []
    decides: []
  - id: RC24
    path: "plugins/spec-distill/scripts/user_words_model.py"
    anchor: "hold_unconfirmed"
    line: 762
    claim: "하신 말인지 확인되지 않은 줄을 표에서 빼 `## 참고` 로 옮긴다. 승인 커밋 대조와 별개의 신뢰 확인이라 #542 를 줄일 때 따로 판단해야 한다."
    touches: []
    decides: []
  - id: RC25
    path: "docs/testing.md"
    anchor: "지우기 · 합치기 · 줄이기의 승인과 기록"
    line: 183
    claim: "테스트를 지우거나 줄이기 전에 다섯 칸 표를 사용자에게 보이고 승인받은 뒤 `docs/removed-tests.md` 에 남긴다. 보안 갈래(143~159행)는 변이와 양성 대조를 요구한다."
    touches: []
    decides: []
  - id: RC26
    path: "docs/superpowers/intent/2026-12-29-open-issue-cleanup-intent.md"
    anchor: "## 모델의 메모"
    line: 118
    claim: "마지막 묶음에서 #492 #511 #591 은 '직접 돌려 확인', #430 #442 #451 #456 은 '설계 대화' 로 나뉘었다. #430 은 120행에서 다른 세션의 감사가 맡는다고 적었다."
    touches: []
    decides: []
  - id: RC27
    path: "plugins/spec-distill/references/merge-order.md"
    anchor: "전체 테스트를 건너뛰는 기준 2"
    line: 156
    claim: "함께 싣는 shared 파일이나 글롭을 바꾸는 PR 은 전체 테스트를 건너뛸 수 없다. 문서 리뷰 엔진을 고치는 PR 은 모두 여기에 든다."
    touches: []
    decides: []
  - id: RC28
    path: "plugins/quality-gates/scripts/synthesize_findings.py"
    anchor: "dedup"
    line: 313
    claim: "`(file, line, severity)` 가 같으면 첫 지적의 본문만 남겨 같은 자리의 다른 결함이 합쳐진다. 되올린 지적은 이 합치기를 지나지 않는다(318행). #544 의 이 부분은 지금 코드에 남아 있다."
    touches: []
    decides: []
  - id: RC29
    path: "plugins/spec-distill/agents/coverage-mapper.md"
    anchor: "tools:"
    claim: "agent 파일 14개가 모두 `tools:` 를 갖고 웹 도구는 5개(blind-spot-prober · coverage-mapper · doc-critic-web · open-researcher · steelman-builder)에만 있다(두 플러그인을 grep 한 결과). 메모 111행의 '14개' 와 맞는다."
    touches: []
    decides: []
```

**neglect 판단**
- 원장의 `focused_dimension` 은 null 이라, 한 차원에 집중해서 생긴 방치는 아닙니다.
- 신호를 켠 까닭은 자료가 허가 제거와 코드 수정에 몰려 있기 때문입니다. 표에 자리가 없는 이슈, 돌려서 확인할 이슈, 소유권은 거의 다뤄지지 않았습니다.

**「확인 못 함」 항목의 답**
- 허가 절차 제거의 범위: 위 RC10~RC18 이 답입니다. `docreview_state.py` 하나로 끝나지 않습니다.
- 이슈의 작은 항목이 지금도 있는지: 일부만 확인했습니다. #544 는 하나가 남아 있고(RC28) 하나는 적어도 일부 처리돼 있습니다(RC4). #442 와 #487 은 대상이 없어진 항목이 하나씩 있다고 이전 기록에 있습니다(RC3). 나머지는 이슈마다 다시 대조해야 합니다.

**확인하지 못한 것**
- GitHub 이슈 본문을 읽지 않았습니다. 이슈 내용은 레포 문서에 적힌 것으로만 판단했습니다.
- #584 · #601 과 compaction 브랜치들의 실제 변경은 읽지 못했습니다. 겹침은 메모(112행)와 로드맵 글이 근거입니다.
- `spec-review/SKILL.md` 는 1~336행과 560~669행만 읽었고 나머지는 grep 으로만 봤습니다.
- #277 의 `REVIEW.md` 를 qg 리뷰어가 읽는지는 결론을 내지 못했습니다.
- 테스트나 스크립트는 돌리지 않았습니다. RC12~RC14 의 '걷으면 깨진다' 는 코드를 읽고 낸 판단입니다.
- 웹 조사는 하지 않았습니다. 제안한 차원의 근거가 모두 레포 안에 있어서입니다.
~~~~

## R1

### 지금 이해
레포에서 확인했다. 승인받은 PR 4개 표에는 #277 #361 #442 #451 #456 #479 #492 #511 #542 #544 #582 #591 의 자리가 없다(#490 은 남은 일이 없다). 문서 리뷰의 허가 절차는 `docreview_state.py` 하나가 아니라 route · anchor · 절차 글 · 소비 skill 둘 · fixture 까지 닿는다. 채택한 결정이 적용됐는지 보는 일까지 걷으면 승인이 막힌 채 남으므로, 걷는 설계에 그 대체가 들어야 한다. 같은 엔진을 skill 크기 로드맵 E4 와 대시보드 로드맵 E4 도 고친다. `origin/main` 은 #603 이 머지돼 `8dd5cbbf9` 가 됐다.
조사 호출 2/60 · 이 라운드 본체 직접 0
밀린 질문 1개 — 맹점 조사가 낸 위험을 어떻게 다룰지(조사가 도는 중)

- 확인 RC1 — 확인 — docs/superpowers/intent/2026-12-29-open-issue-cleanup-intent.md### 모델의 메모 — 주장과 일치
- 확인 RC2 — 확인 — docs/superpowers/specs/2026-12-29-open-issue-fixes-1-design.md#4-PR 표(PR 1~4 와 닫는 이슈) — 주장과 일치
- 확인 RC3 — 확인 — docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.state.md##442 의 8번 항목 · #487 의 build_brief_bundle.py 「형제」 주석 항목 — 이전 조사의 기록이 그렇게 적었다는 것까지만 맞다. 이슈 본문과는 대조하지 않았다
- 확인 RC4 — 확인 — plugins/quality-gates/scripts/verdict.py#new_failures_value — 잰 수가 0 이면 `unmeasured` 를 낸다. 돌린 파일 안에서 건너뛴 테스트의 경우는 이 자리로 알 수 없다
- 확인 RC5 — 확인 — plugins/spec-distill/references/roadmap-ontology.md#에픽의 칸 목록 — 주장과 일치
- 확인 RC6 — 확인 — docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md#E9 — 이 로드맵이 받은 이슈 닫기 — 주장과 일치
- 확인 RC7 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#E4 — reviewing-brief 와 두 skill 이 함께 쓰는 엔진 — 주장과 일치
- 확인 RC8 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#E4 의 경로 예약 — 주장과 일치
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#overlaps — 주장과 일치
- 확인 RC10 — 확인 — shared/docreview/scripts/docreview_state.py#exempt_scopes — 주장과 일치
- 확인 RC11 — 확인 — shared/docreview/scripts/docreview_state.py#GATE_ROWS — 주장과 일치
- 확인 RC12 — 확인 — shared/docreview/scripts/docreview_state.py#observe_ledger — `adopted` 를 `applied` · `expired` 로 옮기는 자리가 여기다. 걷으면 막힌다는 것은 코드를 읽은 판단이고 돌려 보지 않았다
- 확인 RC13 — 확인 — shared/docreview/scripts/docreview_state.py#g["stagnation"] — 진행 0 이고 열린 계보가 같으면 선다. 걷으면 거짓으로 선다는 것은 코드를 읽은 판단이다
- 확인 RC14 — 확인 — shared/docreview/scripts/docreview_route.py#_permit_covers — 허가가 앵커를 덮지 않으면 보호 절 지적을 decide 로 올린다. 라운드마다 되묻는다는 것은 코드를 읽은 판단이다
- 확인 RC15 — 확인 — shared/docreview/scripts/docreview_route.py#_auto_decides — 주장과 일치
- 확인 RC16 — 확인 — plugins/spec-distill/references/docreview-profiles/brief.md#immutable: ["^6\\."] — 주장과 일치
- 확인 RC17 — 확인 — shared/docreview/scripts/docreview_anchor.py#cmd_check_intent — 주장과 일치
- 확인 RC18 — 확인 — shared/tests/fixtures/docreview/cases.sh#case_T18_adopt_issues_permit — 주장과 일치
- 확인 RC19 — 확인 — docs/superpowers/intent/2026-12-29-open-issue-cleanup-intent.md### 모델의 메모 — 주장과 일치
- 확인 RC20 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#낮춘 지적 질문과 판정 펜스의 QG_ARGS_RR — 주장과 일치
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/qg_review_state.py#PICK_KINDS = ("고른 제안", "되올린 지적") — 주장과 일치
- 확인 RC22 — 확인 — docs/superpowers/specs/2026-09-06-document-review-redesign-design.md#C2 · D12 — 주장과 일치
- 확인 RC23 — 확인 — plugins/spec-distill/scripts/user_words.py#_droppable — 주장과 일치
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/user_words_model.py#hold_unconfirmed — 주장과 일치
- 확인 RC25 — 확인 — docs/testing.md#지우기 · 합치기 · 줄이기의 승인과 기록 — 주장과 일치
- 확인 RC26 — 확인 — docs/superpowers/intent/2026-12-29-open-issue-cleanup-intent.md### 모델의 메모 — 주장과 일치
- 확인 RC27 — 확인 — plugins/spec-distill/references/merge-order.md#전체 테스트를 건너뛰는 기준 2 — 주장과 일치
- 확인 RC28 — 확인 — plugins/quality-gates/scripts/synthesize_findings.py#dedup — 주장과 일치
- 확인 RC29 — 확인 — plugins/spec-distill/agents/coverage-mapper.md#tools: — 주장과 일치

### 다음 결정
OQ1: 이 로드맵이 어느 이슈까지 맡는가 · 추천: 남은 이슈 모두
OQ2: 맡은 곳이 없는 다섯 항목을 이 로드맵이 맡는가 · 추천: 맡기
OQ3: 이 단계에서 외부 선례를 찾는가 · 추천: 외부 선례 무관

### 질문
Q1(OQ1) 이 로드맵이 어느 이슈까지 맡을까. 첫 PR(#519 #555 #578)과 다른 로드맵이 하는 중인 이슈(#400 #445 #450 #457 #468 #499 #530 등)는 빠진다. ① 코드를 고치거나 걷어내면 닫히는 것(#277 #361 #480 #487 #488 #513 #541 #542 #544 #558 #559 #582 #590 #594) ② 직접 돌려 보고 결과를 적어야 닫히는 것(#479 #492 #511 #591) ③ 동작을 먼저 함께 정해야 하는 것(#442 #451 #456, #267 과 #377 의 큰 항목)
「①②③ 모두」 — 남은 이슈가 모두 닫히는 것이 로드맵의 끝. ③ 은 설계 대화가 들어 가장 오래 간다
「①②만」 — 빨리 끝나지만 ③ 의 이슈 다섯이 열린 채 남는다
「①만」 — 가장 가볍고 이슈 아홉이 열린 채 남는다
Q2(OQ2) 맡은 곳이 없는 작은 항목 다섯(#265 의 10 · 11 · 16 · 20번, #266 의 12번)을 이 로드맵이 맡을까. 정비 로드맵은 하지 않는 까닭을 적고 닫기로 두었다
「맡아서 해결」 — 10 · 11번은 재서 적고, 16번은 대조하고, 12번은 한 구절을 더한다. 20번은 자리를 다시 찾고 못 찾으면 그때 묻는다
「정비 로드맵에 두기」 — 까닭만 적고 닫힌다
Q3(OQ3) 로드맵을 짜는 이 단계에서 바깥 사례를 웹으로 찾아볼까
「외부 선례 무관」 — 필요한 에픽만 설계할 때 찾는다
「지금 찾아보기」 — 조사 몇 번이 더 든다

### 답
→ S2 · S3 · S4

### 조사 2 — blind-spot-prober · R2 · 묶음 2

~~~~
# 맹점 조사 — 열린 이슈 정리 로드맵

**framing 의 사실 넷이 레포와 다르다. 질문을 만들기 전에 먼저 보기를 권한다.**
1. OQ2 의 「맡은 곳이 없다」: 다섯 항목 모두 정비 로드맵 E7 의 처분표에 「닫음」 과 이유가 이미 적혀 있다(RC1 · RC2).
2. 「겹침 계산은 한 로드맵 안에서만 본다」: `roadmap_status.py` 의 `overlaps` 는 그렇다. 다만 `conductor_status.py show` 가 로드맵 사이의 겹침을 따로 계산한다(RC3). 문제는 상대 로드맵의 예약 칸이 비어 있는 것이다(RC4).
3. 「PR 머지만으로 닫히지 않는다」: 맞다. 다만 PR 이 중심이 아닌 에픽을 담는 `흐름:` · `산출물:` 칸이 이미 있고 쓴 선례도 있다(RC6).
4. 「테스트를 지울 때마다 승인이 따로 든다」: 규칙은 PR 마다 표 하나, 승인 한 번이다. 첫 PR 은 설계 승인에 얹었다(RC10).

**확인 범위**
- 이 워크트리의 파일만 읽었다. 스크립트는 돌리지 않았다.
- GitHub 이슈 본문, `origin/main` 의 지금 상태, PR #584 · #601 · #602 의 내용은 보지 못했다. 처분표와 로드맵 글이 그 뒤 바뀌었을 수 있다.
- 전제 번호(P)를 받지 않아 `touches` 는 모두 비웠다.

```yaml
hidden_assumptions:
  - assumption: "#265 의 10·11·16·20번과 #266 의 12번은 맡은 곳이 없다(OQ2 의 전제)"
    why_risky: >
      E7 이 이미 조사해 「닫음」 으로 적었다. 새로 맡으면 같은 조사를 되풀이하고, 정비 로드맵 E9 가 같은 이슈를 닫는 일과 부딪힌다.
      다만 다섯의 성격이 다르다. 10·11·20 은 「확인했다 / 문장이 없어졌다 / 이미 적혀 있다」 라 할 일이 없다는 쪽이다.
      16(테스트의 작은 보강)과 #266 의 12번(모델이 판단할 수 있다)은 사실상 「하지 않음」 이라,
      사용자의 뒤 답 「하지 않음으로 하는게 아니라 해야지」 와 어긋날 수 있다.
      그래서 물을 것은 「다섯을 맡나」 가 아니라 「16번과 12번을 고치나」 로 줄어든다.
    evidence: []               # 근거는 RC1 · RC2

  - assumption: "이슈 분류(코드로 고칠 것 / 돌려 볼 것 / 설계할 것)가 에픽을 나눌 만큼 정확하다"
    why_risky: >
      같은 기록에서 「이미 해결됨 8개」 가 「#490 하나」 로 뒤집혔다. 정비 로드맵의 표본 60건도 9건이 일부만 맞고 1건이 틀렸고,
      고치는 법은 14건을 바꿔야 했다. 에픽 크기와 순서를 이 분류로 굳히면 도중에 다시 나누게 된다.
    evidence:
      - url: "https://nextjs.org/blog/how-we-closed-1500-github-issues"
        supports: current
        claim: "Next.js 는 활동이 없다는 신호로 닫다가 남겼어야 할 이슈까지 닫았다고 적는다. 뒤에는 연결된 수정이 실제로 들어갔는지 보고, 필요할 때 여러 판에서 재현했다"
        touches: []
        decides: [OQ1]
        source_kind: primary
        checked_at: "2026-12-29"
        certainty: confirmed

  - assumption: "직접 돌려 확인할 이슈(#492 #511 #591)도 한 번 돌려 보면 닫을 수 있다"
    why_risky: >
      드물게 나는 문제는 재현되지 않은 것과 없어진 것이 다르다. 닫는 조건(몇 번 · 어떤 조건 · 얼마 동안)을 먼저 정하지 않으면
      에픽이 끝나지 않거나, 약한 근거로 닫고 다시 열린다.
    evidence:
      - url: "https://nextjs.org/blog/how-we-closed-1500-github-issues"
        supports: current
        claim: "재현에 실패한 것만으로는 닫으라고 권하지 않고, 지금의 강한 근거와 반대 근거가 없음을 함께 요구했다"
        touches: []
        decides: [OQ1]
        source_kind: primary
        checked_at: "2026-12-29"
        certainty: confirmed

  - assumption: "에픽을 여럿으로 나누면 이슈가 더 빨리 닫힌다"
    why_risky: >
      막는 것은 구현 속도가 아니라 다른 브랜치의 머지, 사용자의 설계 · 테스트 삭제 · 머지 승인, PR 마다의 전체 테스트일 수 있다.
      설계 대화는 한 번에 한 에픽씩이라(RC9) 에픽 수가 곧 사용자의 질문 횟수다. 나누어도 병렬 이득이 없으면
      「가능한 가볍게」 원칙만 어긴다.
    evidence:
      - url: "https://arxiv.org/html/2603.21489v2"
        supports: current
        claim: "일꾼 수를 늘려도 성능이 계속 오르지 않았다(Commit0-Lite 는 4까지 오르고 8에서 내려감). 여러 agent 는 늘 API 비용이 더 들었고 실제 걸린 시간은 크게 줄지 않았다. 너무 잘게 나누면 통합과 충돌 해결 비용이 생긴다"
        touches: []
        decides: [OQ1]
        source_kind: primary
        checked_at: "2026-12-29"
        certainty: confirmed   # 다만 벤치마크 과제의 결과다. 이 레포의 지휘 방식을 잰 것이 아니다
      - url: "https://addyosmani.com/blog/agentic-code-review/"
        supports: current
        claim: "생성은 싸졌고 믿을지 판단하는 리뷰가 병목이라고 본다. Faros AI 자료로 리뷰 시간 중앙값 441.5% 증가를 인용한다"
        touches: []
        decides: [OQ1]
        source_kind: secondary
        checked_at: "2026-12-29"
        certainty: uncertain   # 업체 자료의 재인용. 원 보고서는 보지 않았다

  - assumption: "「허가 절차를 통째로 걷는다」 의 경계가 분명하다"
    why_risky: >
      허가(permit)는 엔진의 면제 계산 · 되돌리기 관측 · 결정 기록 줄 판정에 함께 얽혀 있다. 같은 자리에 사용자 원문 절과
      결정 기록 절을 지키는 울타리도 있다(RC7). 사용자가 승인한 것은 되묻기와 허가를 걷는 것이고,
      원문을 못 고치게 하는 보호까지 걷는다고 물은 기록은 없다. 함께 지우면 승인 범위를 넘는다.
      의도 기록도 걷는 범위를 「확인 못 함」 으로 남겨 두었다.
    evidence: []               # 근거는 RC7 · RC8. 웹에서 직접 맞는 사례를 찾지 못했다

failure_modes:
  - mode: "두 로드맵이 서로의 머지를 기다리며 멈춘다"
    trigger: >
      skill 크기 로드맵 E4 는 「같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생기면 그 머지를 기다린다」 고 적었다.
      이 로드맵이 문서 리뷰 엔진을 예약하고 브랜치를 만든 뒤 「E4 를 기다린다」 로 두면 양쪽이 기다린다.
      엔진을 고칠 셋(이 일 · skill 크기 E4 · 화면 E4)의 순서를 시작 전에 한 줄로 정해야 한다.
    evidence:
      - url: "https://flaviocopes.com/parallel-agent-conflicts/"
        supports: current
        claim: "여럿이 읽는 공용 부분은 그것을 쓰는 작업과 나란히 고치지 말고, 먼저 기본 브랜치에 넣은 뒤 갈라져 나오라고 권한다"
        touches: []
        decides: [OQ1]
        source_kind: secondary
        checked_at: "2026-12-29"
        certainty: confirmed

  - mode: "허가를 걷은 엔진 위에서 다른 로드맵의 설계가 헛것이 된다. git 충돌 없이 합쳐져도 동작이 깨질 수 있다"
    trigger: >
      skill 크기 E4 는 라운드 재진입과 겹치는 설명 합치기를, 화면 E4 는 docreview_state.py 와 docreview_ask.py 를 다룬다.
      어느 쪽이든 허가가 있는 엔진을 전제로 설계를 먼저 승인받으면 다시 해야 한다.
    evidence:
      - url: "https://flaviocopes.com/parallel-agent-conflicts/"
        supports: current
        claim: "두 브랜치가 충돌 없이 합쳐졌는데 합친 테스트가 깨진 재현을 보인다. git 은 줄만 견주고, 브랜치의 통과는 출발한 옛 main 에 대해서만 맞다"
        touches: []
        decides: [OQ1]
        source_kind: secondary
        checked_at: "2026-12-29"
        certainty: confirmed

  - mode: "겹침 화면이 「닿는 것 없음」 이라고 해서 안심하고 시작한다"
    trigger: >
      skill 크기 로드맵 E2·E3·E4·E6 의 경로 예약이 「없음」 이다. 로드맵 사이의 예약 겹침은 예약 칸끼리만 견주므로
      엔진 충돌이 거기에 나오지 않는다. 상대가 브랜치를 만들어 파일을 바꾼 뒤에야 「바꾼 파일」 겹침으로 보인다.
      이 로드맵이 기본 브랜치에 머지되기 전에는 `show` 의 계산 자체가 되지 않는다.
    evidence: []               # 근거는 RC3 · RC4

  - mode: "여러 항목이 든 이슈가 PR 하나로 통째로 닫힌다. 또는 에픽은 모두 머지됐는데 이슈가 열려 있다"
    trigger: >
      항목 일부만 고친 PR 본문이나 커밋에 `Fixes #267` 같은 말을 쓴다. 반대로, 로드맵의 끝은 에픽의 머지로 계산되고
      이슈의 상태는 보지 않는다. #267 · #377 처럼 여러 PR 에 걸친 이슈에서 난다.
      첫 PR 은 머지 뒤 댓글로 남기는 방식이라 안전하다(그 설계의 AC5). 뒤 에픽도 같은 방식인지 정해야 한다.
    evidence:
      - url: "https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/linking-a-pull-request-to-an-issue"
        supports: current
        claim: "닫는 낱말로 이은 PR 이나 커밋이 기본 브랜치에 머지되면 그 이슈는 자동으로 닫힌다"
        touches: []
        decides: [OQ1]
        source_kind: primary
        checked_at: "2026-12-29"
        certainty: confirmed

  - mode: "로드맵이 긴 항목 목록이 되어 고칠 차례에는 낡아 있다"
    trigger: >
      항목마다의 고치는 법까지 로드맵이나 묶음에 미리 적고, 앞 브랜치를 며칠 기다린다.
      정비 로드맵은 이 양식을 위험 K8 로 적었다(조사 하루 동안 PR 여섯이 머지됨).
      그쪽 E7 은 고치기 직전에 자리를 다시 본다는 규칙을 두었다.
    evidence: []               # 근거는 RC5

  - mode: "방식을 시험하는 일과 이슈를 닫는 일이 섞여, 로드맵 자체가 목적이 된다"
    trigger: >
      지휘 도중 드러난 지휘 도구의 결함을 이 로드맵의 에픽으로 더한다.
      사용자는 이미 「이슈를 닫는걸 하고 있는거지? 다른걸 하는게 아니라」 라고 확인했다.
      「에픽에 닫을 이슈 칸이 없다」 는 관찰을 칸을 새로 만드는 일로 바꾸는 것이 첫 유혹이다. 범위 줄에 번호를 적은 선례가 있다(RC6).
    evidence:
      - url: "https://arxiv.org/html/2603.21489v2"
        supports: current
        claim: "믿을 만한 조율 없이 병렬만 늘리면 성능이 좋아지지 않고 안정성이 떨어진다고 적는다"
        touches: []
        decides: [OQ1]
        source_kind: primary
        checked_at: "2026-12-29"
        certainty: confirmed

  - mode: "설계 대화가 필요한 이슈(#442 #451 #456, #267·#377 의 큰 항목)가 로드맵의 끝을 붙잡는다"
    trigger: >
      코드 수리와 새 기능을 끝 조건 하나로 묶는다. #456 은 앞 기록에서 새 기능으로, #451 은 열어 두기로 했던 것이다.
      넣더라도 이 이슈들의 끝을 「설계 승인」 으로 볼지 「구현 머지」 로 볼지 먼저 정하지 않으면 로드맵이 닫히지 않는다.
    evidence:
      - url: "https://www.productplan.com/blog/backlog-bankruptcy"
        supports: alternative
        claim: "가까운 계획에 없는 것은 목록에서 덜어 내자는 쪽의 글이다. 사용자의 「하지 않음으로 하는게 아니라」 와는 반대 방향이라 견줄 자료로만 싣는다"
        touches: []
        decides: [OQ1]
        source_kind: secondary
        checked_at: "2026-12-29"
        certainty: uncertain   # 검색 요약만 읽었고 원문은 열지 않았다

confidence: 0.75

repo_claims:
  - id: RC1
    path: "docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/conducting-result.md"
    anchor: "31-RC13"
    line: 117
    claim: "#265 의 10·11·16·20 은 「닫음」 이다. 10: 다른 작업 폴더의 하위 agent 가 메인 체크아웃의 .claude 파일을 읽을 수 있음을 확인. 11: 해당 문장이 없어짐. 16: 테스트의 작은 보강이고 틀린 동작이 나온 적 없음. 20: 자리 둘을 찾았고 실패하면 멈추라고 이미 적혀 있음. 「까닭을 이슈에 적고 닫는다」 고 적혀 있다. 이슈에 실제로 적었는지는 확인하지 못했다"
    touches: []
    decides: [OQ2]
  - id: RC2
    path: "docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/conducting-result.md"
    anchor: "31-RC19"
    line: 115
    claim: "#266 의 12번도 「닫음」 이다. 이유는 사유를 함께 보이라고 이미 적혀 있어 모델이 판단할 수 있다는 것이다. 지금 epic-conductor/SKILL.md 65행에도 「검사 불가」 줄의 사유를 함께 보이라는 문장이 있고, 그것이 유일한 로드맵일 때 고를지는 적혀 있지 않다"
    touches: []
    decides: [OQ2]
  - id: RC3
    path: "plugins/spec-distill/scripts/conductor_status.py"
    anchor: "cross_view"
    line: 646
    claim: "내 로드맵과 끝나지 않은 다른 로드맵 사이에서 경로 예약 겹침(reserve_overlaps)과 열린 브랜치가 함께 바꾼 파일(changed_overlaps)을 계산한다. 로드맵 글은 기본 브랜치에서 읽고, 내 로드맵이 기본 브랜치에 없으면 오류로 멈춘다"
    touches: []
    decides: [OQ1]
  - id: RC4
    path: "docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md"
    anchor: "### E4 — 문서 리뷰 skill 둘"
    line: 42
    claim: "첫째 PR 의 범위에 「두 skill 이 함께 쓰는 엔진」 이 있는데 경로 예약은 「없음」 이다(E2·E3·E6 도 없음). 같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생기면 그 머지를 기다린다고 적혀 있다. 반면 화면 로드맵 E4 는 docreview_state.py · docreview_ask.py 를 예약했다"
    touches: []
    decides: [OQ1]
  - id: RC5
    path: "docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md"
    anchor: "K8 — 위험 — 실패 양식: 로드맵이 긴 발견 목록이 되어 고칠 차례에는 목록이 낡는다"
    line: 187
    claim: "비슷한 정비 로드맵이 겪은 위험을 적어 두었다. K1(표본 60건: 맞음 50 · 일부만 9 · 틀림 1, 고치는 법 14건 변경), K7(그대로 고치면 승인된 설계나 테스트와 부딪히는 것으로 보이는 92건), K8(조사 하루에 PR 여섯 머지), K14(테스트 정리가 승인에서 막히거나 승인이 훑어보기가 된다)"
    touches: []
    decides: [OQ1]
  - id: RC6
    path: "docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md"
    anchor: "### E8 — 로드맵 · 이슈 · 메모리 · 남은 브랜치"
    line: 110
    claim: "`흐름: 조사 — …` 와 `산출물: …/records-result.md` 로 목록과 승인이 중심인 에픽을 둔 선례다. E4·E6·E7 은 다룰 이슈 번호를 「한다」 줄에 적었다. conducting-step-3.md 의 「판단」 줄도 조사 · 측정 · 결정은 다른 흐름으로 승인받아 두 칸에 적으라고 한다. 새 칸 없이도 이슈 번호와 PR 이 중심이 아닌 일을 담을 수 있다"
    touches: []
    decides: [OQ1]
  - id: RC7
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "exempt_scopes"
    line: 885
    claim: "면제 계산 한 함수에 permit 처리와 울타리(사용자 원문 · 결정 기록 · 미룸 절은 어떤 범위로도 면제되지 않음)가 함께 있다. _log_verdicts(655행)도 결정 기록 줄을 판정하며 원복 permit 을 읽는다. scope_problem(753행)은 permit 과 일반 fix 가 함께 쓰는 원문 보호다. permit 만 떼려면 이 셋을 갈라야 한다"
    touches: []
    decides: [OQ1]
  - id: RC8
    path: "shared/tests/fixtures/docreview/cases.sh"
    anchor: "permit"
    claim: "permit · check-intent · declare-related 가 든 줄이 이 파일에만 194개, shared/tests 전체로 19파일 263개다. 허가를 걷는 일은 테스트 삭제표가 크게 딸려 오므로 다른 작은 수리와 한 PR 에 섞지 않는 것이 안전하다(줄 수이고 테스트 수가 아니다)"
    touches: []
    decides: [OQ1]
  - id: RC9
    path: "plugins/spec-distill/references/conducting-step-3.md"
    anchor: "이 세션이 한 번에 한 에픽씩, 의존 사슬의 앞쪽부터 직접 한다"
    line: 4
    claim: "brainstorming 질문 · 설계 점검 질문 · spec 승인은 리더 세션이 에픽 하나씩 차례로 한다. 에픽을 늘리면 구현은 겹칠 수 있어도 사용자가 답하는 단계는 차례로 늘어난다"
    touches: []
    decides: [OQ1]
  - id: RC10
    path: "docs/testing.md"
    anchor: "PR 하나가 묶음 하나이고 승인도 한 번이다."
    line: 185
    claim: "테스트를 지우는 승인은 테스트마다가 아니라 PR 마다 표 하나로 한 번이다. 첫 PR 설계의 「지우는 테스트」 절은 「이 설계를 승인하면 아래 넷을 지우는 것도 승인한 것이다」 로 설계 승인에 얹었다"
    touches: []
    decides: [OQ1]
```

**사용자에게 물을 때 갈리는 자리**
- **OQ1:** 이슈 종류보다 「무엇이면 끝인가」 로 묻는 편이 낫다. 코드 수리는 머지, 돌려 볼 것은 미리 정한 조건의 확인 결과, 설계할 것은 설계 승인까지인지 구현까지인지다.
- **OQ2:** 이미 조사된 결과를 보이고, 16번과 #266 의 12번을 고칠지만 물으면 된다. E9 가 같은 이슈를 닫기로 했으니 그쪽 리더와 맞춰야 한다.
- **OQ 목록에 없지만 먼저 정할 것 둘:** 문서 리뷰 엔진을 고칠 세 로드맵의 순서, 그리고 허가를 걷을 때 사용자 원문 보호를 남기는지.

**웹 근거의 한계**
- 이슈를 한꺼번에 정리하다 회귀가 났다는 사례는 찾지 못했다.
- 승인 절차를 걷은 뒤 생긴 소프트웨어 사고의 사례도 찾지 못했다. 그 두 위험은 레포 근거로만 적었다.
~~~~

### 조사 3 — orchestrator · R2 · 묶음 3

- 확인 RC30 — 확인 — plugins/spec-distill/references/conducting.md#알림 도구(`PushNotification`) — #265 의 11번: 「보고 있으면 보내지 않는다」 문장은 없고 도구가 없을 때 할 일이 적혀 있다. 지휘 세션 본체에 도구가 있는지는 재지 않았다
- 확인 RC31 — 확인 — plugins/spec-distill/skills/context-build/references/worktree-entry.md#EnterWorktree(name=<kebab-topic>) — #265 의 20번 자리는 여기와 intent-sync SKILL.md 의 「승낙 시 절차」 둘이다. 1 이나 2 가 실패하면 멈추라고 적혀 있고, 방금 만든 작업 트리인지 보는 검사는 없다
- 확인 RC32 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#하나면 그것 — #266 의 12번: 남은 하나가 「검사 불가」 일 때 고를지 적혀 있지 않다
- 확인 RC33 — 미확인 — plugins/spec-distill/references/conducting-step-3.md#옮겨 가는 길 — #265 의 10번: 다른 작업 폴더의 하위 agent 가 메인 체크아웃의 `.claude` 파일을 읽을 수 있다는 정비 로드맵 E7 의 기록(conducting-result.md 31-RC13)을 읽기만 했고 다시 재지 않았다

### 조사 4 — orchestrator · R3 · 묶음 4

- 확인 RC44 — 확인 — plugins/quality-gates/skills/artifact-critique/SKILL.md#이번 라운드의 마지막 판결이 `DONE` 이거나 — 마지막 판결이 FAILED 면 원문이 있어도 실패로 알리고 codex 의 목록을 싣지 않는다. 앞선 DONE 의 원문에서 다시 옮기는 길은 목록이 깨졌을 때만 있다
- 확인 RC45 — 확인 — plugins/quality-gates/scripts/artifact_round.sh#merge — `--codex` 를 받을 때만 codex 의 목록을 병합에 싣는다. 싣는지는 skill 의 글이 정한다
- 확인 RC46 — 확인 — plugins/spec-distill/scripts/qg_review_state.py#reasons — 관문을 닫는 까닭을 고르면서 git 상태를 쓰지 않는다(`del git_state`). 막는 지적 없이 닫힌 리뷰 뒤의 새 커밋은 까닭에 들지 않는다
- 확인 RC47 — 확인 — plugins/spec-distill/references/conducting-step-5.md#관문(`gate`)→ 스위트 대조 · 통합 리뷰 · 리뷰 뒤 반영 — 관문을 지난 뒤에도 정해진 순서대로 커밋이 더 생긴다. 새 커밋이면 모두 막는 규칙은 이 순서와 부딪힌다
- 확인 RC48 — 확인 — plugins/spec-distill/herdr/lookout/sessions.js#repoRef — 레포를 머신 이름과 git 공용 폴더로 가린다. 수집기는 레포마다 `github_url` 도 낸다
- 확인 RC49 — 확인 — docs/superpowers/specs/2026-12-10-lookout-status-board-design.md#다른 머신의 레포로 본다(AC8) — `hc machine ls` 로 재니 머신 하나(`air`)가 등록돼 있고 상태는 unreachable(ssh 시간 초과)이다
- 확인 RC50 — 확인 — shared/docreview/scripts/docreview_state.py#GATE_ROWS — 승인을 막는 줄은 다섯이다. 허가 절차에서 나오는 것(반영 대기 · 만료 · 상향된 고치기)을 빼면 사용자가 정할 지적과 반영하지 않은 고치기가 남는다. 막는 물음은 라운드 질문만 연다(brief 리뷰 1라운드에서 바로잡음)
- 확인 RC51 — 확인 — shared/docreview/scripts/docreview_route.py#_auto_decides — 지적 없이 바뀐 절 · check-intent 거부 · 채택 후 미적용 셋을 스스로 질문으로 올린다. 보호 절 승격은 `_classify_items` 에 따로 있어 허가를 걷어도 남는다(brief 리뷰 1라운드에서 바로잡음)
- 확인 RC52 — 확인 — plugins/spec-distill/skills/context-build/references/worktree-entry.md#1 이나 2 가 실패하면 다음으로 가지 않고 — 브랜치 이름을 바꾸기 전에 방금 만든 워크트리인지 보는 걸음이 없다(#265 의 20번에 고칠 것이 있다)
- 확인 RC53 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#하나면 그것 — 셀 수 없는 줄 하나뿐일 때 할 일이 적혀 있지 않다(#266 의 12번에 고칠 것이 있다)

## 위험 줄 대기

- 위험 — 숨은 가정: 이슈의 분류가 에픽을 나눌 만큼 정확하다고 본다. 같은 기록에서 「이미 해결됨 8개」 가 하나로 뒤집혔고, 정비 로드맵의 표본 60건도 9건이 일부만 맞고 1건이 틀렸다. 고치기 직전에 항목을 다시 확인한다 — RC38
- 위험 — 숨은 가정: 허가 절차를 걷는 경계가 분명하다고 본다. 같은 함수에 사용자 원문과 결정 기록 절을 지키는 보호가 함께 있다 — RC40
- 위험 — 숨은 가정: 에픽을 여럿으로 나누면 더 빨리 끝난다고 본다. 설계 대화는 한 번에 한 에픽씩이라 에픽 수만큼 사용자가 답할 일이 는다 — RC42
- 위험 — 실패 양식: 문서 리뷰 엔진을 고칠 로드맵 셋이 서로의 머지를 기다리며 멈추거나, 걷기 전 엔진을 전제로 한 설계가 헛것이 된다 — RC37 · RC8
- 위험 — 실패 양식: 겹침 화면에 나오지 않는다고 안심하고 시작한다. 상대 로드맵의 예약 칸이 비어 있다 — RC36 · RC37
- 위험 — 실패 양식: 항목 일부만 고친 PR 이 닫는 낱말로 이슈를 통째로 닫거나, 에픽은 모두 머지됐는데 이슈가 열려 있다 — RC5
- 위험 — 실패 양식: 로드맵이 긴 항목 목록이 되어 고칠 차례에는 낡아 있다 — RC38
- 위험 — 실패 양식: 지휘 방식을 써 보는 일이 섞여, 지휘 도구의 결함을 이 로드맵의 에픽으로 더하게 된다 — RC39
- 위험 — 실패 양식: 설계 대화가 필요한 이슈의 끝을 정하지 않아 로드맵이 닫히지 않는다 — RC26

## R2

### 지금 이해
맹점 조사의 주장 열을 코드와 맞춰 보았다. 바로잡은 것: 로드맵 사이의 겹침은 계산하지 않는다고 적었으나, `conductor_status.py` 의 `cross_view` 가 계산한다. 다만 skill 크기 로드맵의 예약 칸이 비어 있어 문서 리뷰 엔진의 겹침은 나오지 않는다. #511 은 다음 에픽의 설계를 시작할 때 보는 일이라 이 로드맵의 첫 설계 대화에서 확인된다. 의심할 방향은 나오지 않았다.
조사 호출 2/60 · 이 라운드 본체 직접 1
사실로 보고 직접 답한 질문 1개 — #265 의 20번 자리는 어디인가: 워크트리를 만드는 절차 두 곳

- 확인 RC34 — 확인 — docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/conducting-result.md#31-RC13 — 원격 브랜치 `origin/feature/stale-conducting-team-fixes` 의 글로 확인했다
- 확인 RC35 — 확인 — docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/conducting-result.md#31-RC19 — 위와 같다
- 확인 RC36 — 확인 — plugins/spec-distill/scripts/conductor_status.py#cross_view — 다른 로드맵과의 예약 겹침과 바꾼 파일 겹침을 계산한다. RC9 는 `roadmap_status.py` 의 `overlaps` 에만 맞는 말이다
- 확인 RC37 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#### E4 — 문서 리뷰 skill 둘 — 엔진을 고치는데 경로 예약은 「없음」 이고, 같은 파일을 예약한 다른 로드맵에 브랜치가 생기면 그 머지를 기다린다
- 확인 RC38 — 확인 — docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md#K8 — 위험 — 실패 양식 — 주장과 일치
- 확인 RC39 — 확인 — docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/roadmap.md#### E8 — 로드맵 · 이슈 · 메모리 · 남은 브랜치 — 이슈 번호를 「한다」 줄에 적은 선례가 있다
- 확인 RC40 — 확인 — shared/docreview/scripts/docreview_state.py#scope_problem — 원문 · 결정 기록 절의 보호가 허가와 일반 fix 에 함께 쓰인다
- 확인 RC41 — 확인 — shared/tests/fixtures/docreview/cases.sh#permit — 다시 세어 이 파일 194줄, shared/tests 전체 19파일 263줄
- 확인 RC42 — 확인 — plugins/spec-distill/references/conducting-step-3.md#이 세션이 한 번에 한 에픽씩, 의존 사슬의 앞쪽부터 직접 한다 — 주장과 일치
- 확인 RC43 — 확인 — docs/testing.md#PR 하나가 묶음 하나이고 승인도 한 번이다. — 주장과 일치

### 다음 결정
OQ4: 동작을 먼저 정해야 하는 이슈는 무엇이면 끝인가 · 추천: 구현해서 머지까지
OQ5: 재현되지 않으면 어떻게 하는가 · 추천: 잰 것을 적고 닫기
OQ6: 맹점 조사가 낸 위험을 로드맵의 규칙으로 받는가 · 추천: 다섯 규칙 받기
OQ7 · OQ8 · OQ9 · OQ10: 에픽 설계로 넘길 열린 질문의 목록이 맞는가 · 추천: 이대로 넘기기

### 질문
Q1(OQ4) 동작을 먼저 함께 정해야 하는 이슈(#442 #451 #456, #267 · #377 의 큰 항목)는 무엇이 되면 끝난 것으로 볼까
「구현해서 머지까지」 — 설계를 함께 정하고 만들어 머지한 뒤 닫는다. 로드맵이 가장 오래 걸린다
「설계 승인까지」 — 구현은 다음 일로 남고 이슈가 열린 채 남는다
Q2(OQ5) 직접 돌려서 확인할 이슈(#479 #492 #591, #265 의 10 · 11번)에서 문제가 재현되지 않으면 어떻게 할까
「잰 것을 적고 닫기」 — 드문 문제는 놓칠 수 있다
「상황을 만들어서라도 확인」 — 더 확실하지만 시험 장치를 만드는 일이 는다
「열어 두기」 — 로드맵이 끝나도 몇 개가 열려 있다
Q3(OQ6) 맹점 조사가 낸 위험을 막으려고 이 로드맵 안에서만 지킬 규칙 다섯을 둘까(다섯의 글은 S7)
「다섯 다 두기」 — 로드맵 문서에만 적는다. 다른 두 로드맵의 리더에게 엔진을 고칠 차례를 알려 맞춘다
「일부만 두기」 — 뺄 번호를 적는다
「두지 않기」 — 가장 가볍고, 차례와 닫는 방식을 에픽마다 정한다
Q4(OQ7 – OQ10) 넷은 지금 정하지 않고 해당 에픽을 설계할 때 물을까
「이대로 넘기기」 — 로드맵의 열린 질문으로 적는다
「지금 정할 것이 있음」 — 먼저 정할 번호나 더할 질문을 적는다

### 답
→ S5 · S6 · S7 · S8

## R3

### 지금 이해
포화 판정 1 은 「아직」 이었다. 빈 곳 여섯을 본체가 직접 읽었다. 넘긴 질문 넷은 모두 고를 길이 정해지지 않은 결정이고, 고르는 데 필요한 사실은 아래에 있다. #265 의 20번과 #266 의 12번에는 고칠 것이 있다. 문서 리뷰 엔진을 고칠 다른 두 로드맵의 에픽은 원격에 브랜치가 없다. 판정자의 표시와 조사 기록의 `changed` 가 조사 1 · 2 에서 다르다 — 판정자는 OQ1 · OQ4 · OQ5 도 바뀐 것으로 봤다.
조사 호출 2/60 · 이 라운드 본체 직접 1
- 대체됨: 원격 머신이 등록되지 않은 환경이다 → 머신 하나(`air`)가 등록돼 있고 지금 닿지 않는다 (조사 4)

- 확인 RC44 — 확인 — plugins/quality-gates/skills/artifact-critique/SKILL.md#이번 라운드의 마지막 판결이 `DONE` 이거나 — 마지막 판결이 FAILED 면 원문이 있어도 실패로 알리고 codex 의 목록을 싣지 않는다. 앞선 DONE 의 원문에서 다시 옮기는 길은 목록이 깨졌을 때만 있다
- 확인 RC45 — 확인 — plugins/quality-gates/scripts/artifact_round.sh#merge — `--codex` 를 받을 때만 codex 의 목록을 병합에 싣는다. 싣는지는 skill 의 글이 정한다
- 확인 RC46 — 확인 — plugins/spec-distill/scripts/qg_review_state.py#reasons — 관문을 닫는 까닭을 고르면서 git 상태를 쓰지 않는다(`del git_state`). 막는 지적 없이 닫힌 리뷰 뒤의 새 커밋은 까닭에 들지 않는다
- 확인 RC47 — 확인 — plugins/spec-distill/references/conducting-step-5.md#관문(`gate`)→ 스위트 대조 · 통합 리뷰 · 리뷰 뒤 반영 — 관문을 지난 뒤에도 정해진 순서대로 커밋이 더 생긴다. 새 커밋이면 모두 막는 규칙은 이 순서와 부딪힌다
- 확인 RC48 — 확인 — plugins/spec-distill/herdr/lookout/sessions.js#repoRef — 레포를 머신 이름과 git 공용 폴더로 가린다. 수집기는 레포마다 `github_url` 도 낸다
- 확인 RC49 — 확인 — docs/superpowers/specs/2026-12-10-lookout-status-board-design.md#다른 머신의 레포로 본다(AC8) — `hc machine ls` 로 재니 머신 하나(`air`)가 등록돼 있고 상태는 unreachable(ssh 시간 초과)이다
- 확인 RC50 — 확인 — shared/docreview/scripts/docreview_state.py#GATE_ROWS — 승인을 막는 줄은 다섯이다. 허가 절차에서 나오는 것(반영 대기 · 만료 · 상향된 고치기)을 빼면 사용자가 정할 지적과 반영하지 않은 고치기가 남는다. 막는 물음은 라운드 질문만 연다(brief 리뷰 1라운드에서 바로잡음)
- 확인 RC51 — 확인 — shared/docreview/scripts/docreview_route.py#_auto_decides — 지적 없이 바뀐 절 · check-intent 거부 · 채택 후 미적용 셋을 스스로 질문으로 올린다. 보호 절 승격은 `_classify_items` 에 따로 있어 허가를 걷어도 남는다(brief 리뷰 1라운드에서 바로잡음)
- 확인 RC52 — 확인 — plugins/spec-distill/skills/context-build/references/worktree-entry.md#1 이나 2 가 실패하면 다음으로 가지 않고 — 브랜치 이름을 바꾸기 전에 방금 만든 워크트리인지 보는 걸음이 없다(#265 의 20번에 고칠 것이 있다)
- 확인 RC53 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#하나면 그것 — 셀 수 없는 줄 하나뿐일 때 할 일이 적혀 있지 않다(#266 의 12번에 고칠 것이 있다)

### 다음 결정
조사를 마칠지(판정은 「아직」) · 추천: 여기서 마치기
OQ10: #451 의 원격 확인을 무엇으로 하는가 · 추천: 맥북에어
이 일을 나눌지 · 추천: 나눈다

### 질문
Q1 조사를 여기서 마칠까
「여기서 마치기」 — 판정이 「아직」 인 채로 마쳤다고 기록에 남긴다
「더 조사하기」 — 조사를 두 번 이상 더 하고 판정을 다시 받는다
Q2(OQ10) #451 을 확인할 때 맥북에어를 쓸 수 있을까
「그때 켜 두겠음」 — 실제 원격 환경에서 도는지 본다
「맥북에어는 쓸 수 없음」 — 꾸민 자료로만 확인하고 실제 원격은 확인하지 못했다고 이슈에 적는다
「설계할 때 정하기」 — 열린 질문으로 둔다
Q3 여러 에픽으로 나눌까, 설계 하나로 할까(덩어리 10 · 고칠 곳 3 · 요청 갈래 2)
「나눈다 — 로드맵 잡기로」 — 에픽마다 설계 승인이 한 번씩 필요하다
「설계 하나로」 — 설계가 커지고 다른 로드맵을 기다리는 항목 때문에 전체가 늦어진다

### 답
→ S9 · S10 · S11

## R4

### 지금 이해
brief 리뷰 1라운드의 게이트다. 지적 12건 가운데 사용자가 정할 것이 7건, 글만 고칠 것이 5건이었다. codex 는 사용 한도로 돌지 못했다.

### 질문
문서 리뷰의 게이트 질문 7개. 전문은 리뷰 원장의 `gate-r1.md` 에 있고 결정은 audit §8 에 있다.

### 답
→ S12 · S13 · S14 · S15 · S16 · S17 · S18

## R5

### 지금 이해
brief 리뷰 2라운드의 게이트다. 지적 6건 가운데 사용자가 정할 것이 2건, 글만 고칠 것이 4건이었다. codex 는 사용 한도로 돌지 못했다. #542 에는 작은 문제 20개와 뒤에 할 일 5개가 남아 있다.

### 질문
문서 리뷰의 게이트 질문 2개. 전문은 리뷰 원장의 `gate-r2.md` 에 있고 결정은 audit §8 에 있다.

### 답
→ S19 · S20

## 분해안

| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 | 크기 | 병렬 | 순서 이유 | 근거 | 흐름 | 산출물 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 직접 돌려서 확인할 것 | 묶음 | 돌려 봐야 끝낼 수 있는 이슈를 재고, 재현되지 않으면 잰 조건과 결과를 적어 닫는다 | 한다: #479 의 재 볼 것 둘(PR #605 가 머지되면 바뀐 절차를 기준으로 잰다) · #492 의 재 보는 일 둘 · #591 · #265 의 10 · 11번 · #511(이 로드맵의 첫 설계 대화에서 본다) · 무엇을 몇 번 돌릴지 먼저 정하고 재기 / 안 한다: #492 의 글 세 칸(정비 로드맵 E7 이 고친다) · 재현된 문제를 여기서 고치기 | 없음 | feature/issue-measurements | docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E1-measurements.md | C1, C2, C3, C4, D4, D8, D10, D11, D12, OQ1, OQ3, OQ6, RC2, RC5, RC26, RC38, RC39, RC42, K1, K3, K6, K7, K8, «repo», S1, S2, S4, S7, S8, S9, S11, D5, D7, D16, OQ2, OQ5, RC4, RC30, RC33, S3, S6, S12, S15 | 정비 로드맵 E7 의 #492 글 세 칸이 끝났다는 알림 | 재현된 문제와 재현 방법 — 지휘 도구 쪽은 E5, 문서 비평 쪽은 E3. 닫는 책임: #479 · #511 · #591. #265 와 #492 는 정비 로드맵과 나누므로 나중에 끝나는 쪽이 닫는다 | 작음 | 모두와 함께 갈 수 있다 | 기다리는 것이 없다 | RC30 · RC33 · #479 · #492 · #511 · #591 의 본문 | 조사 — 돌릴 것과 횟수를 정하고 재서 결과를 적는다 | docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E1-measurements.md |
| E2 | 문서 리뷰의 허가 절차 걷기 | 묶음 | 문서 리뷰가 이미 정한 것을 되묻지 않게 하고 사용자 원문은 계속 지킨다 | 한다: #582 · #559 의 문서 리뷰 절차 다섯과 「없는 결정 id」 와 다른 세션의 답을 내는 wait · #542 가운데 같은 절의 지적이 하나만 보이는 것 · 채택한 결정이 승인을 막은 채 남지 않게 하기 · 고치기로 한 보호 절을 다시 묻지 않게 승격과 범위 검사 두 자리를 함께 고치기 / 안 한다: 막힘 — PR #601 머지가 나올 때까지 시작하지 않는다(설계는 먼저 할 수 있다. reviewing-brief 의 글은 feature/front-stage-compaction 머지도 기다린다) · 사용자 원문 보호와 보호 절을 처음 한 번 묻는 것 걷기 · 반영을 확인해 알리는 일을 다시 만들기 | 없음 | feature/docreview-permit-removal | shared/docreview/, shared/tests/fixtures/docreview/, plugins/spec-distill/skills/spec-review/, plugins/spec-distill/skills/reviewing-brief/, plugins/spec-distill/references/docreview-profiles/ | C1, C2, C3, C4, D4, D8, D10, D11, D12, OQ1, OQ3, OQ6, RC2, RC5, RC26, RC38, RC39, RC42, K1, K3, K6, K7, K8, «repo», S1, S2, S4, S7, S8, S9, S11, D1, D9, D14, D17, D18, OQ7, RC12, RC36, RC37, RC40, RC50, RC51, K2, K4, K5, S14, S16, S17 | PR #601 머지 알림. 첫 PR 머지 뒤 이 묶음에 남은 항목 대조 결과 | 걷은 뒤의 엔진 — skill 크기 로드맵 E4 와 대시보드 로드맵 E4 가 그 위에서 고친다. 설계문서 경로와 머지를 두 리더에게 알린다. 닫는 책임: #582. #559 는 남은 항목을 E3 · E4 로 넘긴다 | 큼 | E3 과 함께 갈 수 있다 | 다른 두 로드맵이 이 머지를 기다린다 | RC12 · RC40 · RC50 · RC51 · docreview_state.py 의 GATE_ROWS | 없음 | 없음 |
| E3 | 리뷰 스크립트의 결함 | 묶음 | 문서 비평과 codex 리뷰, 테스트 도구가 일부를 읽지 못해도 나머지를 잃거나 틀리게 알리지 않는다 | 한다: #590 · #559 의 codex 실행과 복사본 항목과 호출 수집기 가운데 첫 PR 뒤에 남은 것 · #594 의 작은 것 11 · 16번과 둘째 댓글 5 · 7번 · #488 의 7 · 11 · 25 · 30번 · #513 의 test_workspace 항목 · resolve-baseline 의 repo-unreadable / 안 한다: 막힘 — PR #601 머지가 나올 때까지 시작하지 않는다 · 문서 리뷰 엔진(E2) · quality-pipeline 의 글(E4) · #604 | 없음 | feature/review-script-fixes | 없음 | C1, C2, C3, C4, D4, D8, D10, D11, D12, OQ1, OQ3, OQ6, RC2, RC5, RC26, RC38, RC39, RC42, K1, K3, K6, K7, K8, «repo», S1, S2, S4, S7, S8, S9, S11, OQ8, RC44, RC45, S20 | PR #601 머지 알림. 첫 PR 머지 뒤 이 묶음에 남은 항목 대조 결과. E1 이 재현한 문서 비평 문제 | #559 · #594 · #488 · #513 에서 고친 항목 목록 — E4 · E5 · E6 이 닫을 때 쓴다. 닫는 책임: #590 | 보통 | E2 와 함께 갈 수 있다 | PR #601 이 같은 테스트 파일을 고친다 | RC44 · RC45 · #590 본문 | 없음 | 없음 |
| E4 | 품질 리뷰의 질문 · 게시 · 판정 | 묶음 | 품질 리뷰가 뜻을 알기 어려운 질문을 하지 않고, 다른 지적을 합치거나 리뷰받지 않은 커밋을 지나치지 않는다 | 한다: #361(되올림 질문과 처리 절차 없애고 제안 목록에 보이기 · 게시를 skill 로) · #377 의 남은 항목 · #544 · #277 · #559 의 quality-pipeline 과 artifact-critique 항목 · 옛 기록을 읽는 기능과 제안 고르기를 어디까지 남길지 설계에서 정하기 / 안 한다: 막힘 — feature/quality-pipeline-compaction 과 feature/qg-review-split 머지가 나올 때까지 시작하지 않는다 · 범위 모드(E8) · 판정 기준과 게시 통제를 느슨하게 하기 | 없음 | feature/qg-questions-and-publish | 없음 | C1, C2, C3, C4, D4, D8, D10, D11, D12, OQ1, OQ3, OQ6, RC2, RC5, RC26, RC38, RC39, RC42, K1, K3, K6, K7, K8, «repo», S1, S2, S4, S7, S8, S9, S11, D2, D6, D19, OQ4, OQ9, RC28, RC46, RC47, K9, S5, S18 | skill 크기 로드맵 E5 의 두 PR 머지 알림. E2 · E3 이 끝낸 #559 항목 | 바뀐 리뷰 흐름과 게시 skill — E8 이 그 위에서 고친다. 닫는 책임: #361 · #377 · #544 · #277 · #559 | 큼 | E5 · E6 · E7 과 함께 갈 수 있다. qg_review_state.py 와 qg-review.md 는 E5 와 시작 전에 맞춘다 | 같은 글을 skill 크기 로드맵이 줄이고 나누는 중이다 | RC28 · RC46 · RC47 · qg_review_state.py 의 PICK_KINDS | 없음 | 없음 |
| E5 | 지휘 도구의 결함과 하신 말 잇기 줄이기 | 묶음 | 지휘 스크립트와 글이 확인하지 않은 것을 단정하지 않고, 하신 말 잇기는 필요한 부분만 남는다 | 한다: #558 · #594 의 나머지 · #510 의 1 · 2번 · #488 의 5 · 6 · 37 · 38번 · #266 의 12번 · #265 의 16번 · #542(두 부분 걷기와 남는 항목. 재현되지 않으면 잰 것을 적고 끝낸다) · E1 이 재현한 지휘 도구 문제 / 안 한다: 막힘 — PR #584 와 정비 로드맵 E7 묶음 머지가 나올 때까지 시작하지 않는다 · #510 의 3 · 4번(정비 로드맵 E9 가 고친다) · 새로 찾은 지휘 도구 결함 · 말을 잇는 기능 걷기 | 없음 | feature/conducting-tool-fixes, feature/user-words-trim | 없음 | C1, C2, C3, C4, D4, D8, D10, D11, D12, OQ1, OQ3, OQ6, RC2, RC5, RC26, RC38, RC39, RC42, K1, K3, K6, K7, K8, «repo», S1, S2, S4, S7, S8, S9, S11, D3, D5, D7, D20, OQ2, RC32, S3, S12, S19 | PR #584 와 정비 로드맵 E7 묶음의 머지 알림. 첫 PR 머지 뒤 이 묶음에 남은 항목 대조 결과. E1 이 재현한 지휘 도구 문제. E3 이 끝낸 #594 항목 | 정비 로드맵에 #510 의 1 · 2번이 끝났다는 알림. 닫는 책임: #558 · #594 · #542. #265 · #266 · #510 은 정비 로드맵과 나누므로 나중에 끝나는 쪽이 닫는다 | 큼 | E4 · E6 · E7 과 함께 갈 수 있다 | 두 머지가 같은 스크립트와 글을 고친다 | RC32 · #542 와 #558 본문 | 없음 | 없음 |
| E6 | 사용자 원문 싣기와 앞단의 남은 결함 | 묶음 | 사용자가 한 말을 글자 그대로 실을 수 있고, 의도 맞추기와 컨텍스트 쌓기가 틀린 사유나 다른 작업 폴더로 이어지지 않는다 | 한다: #442(첫 PR. 위조를 막는 규칙은 지키면서 펜스 안의 제목과 앵커 꼴 줄을 받는다) · 둘째 PR 로 #480 · #487 · #488 의 나머지 · #513 의 나머지 · #265 의 20번 / 안 한다: 막힘 — 둘째 PR 은 feature/front-stage-compaction 과 feature/intent-roadmap-compaction 머지, 덜어내기 작업의 intent-sync · context-build 고치기가 나올 때까지 시작하지 않는다 · #487 의 옛 이름 읽기 걷기 | 없음 | feature/verbatim-in-brief, feature/front-stage-fixes | shared/settings/section6.py, shared/settings/brief_body.py | C1, C2, C3, C4, D4, D8, D10, D11, D12, OQ1, OQ3, OQ6, RC2, RC5, RC26, RC38, RC39, RC42, K1, K3, K6, K7, K8, «repo», S1, S2, S4, S7, S8, S9, S11, D5, D6, OQ2, OQ4, RC31, K9, S3, S5, S12 | skill 크기 로드맵 E3 의 두 PR 과 덜어내기 작업의 머지 알림. E3 · E5 가 끝낸 #488 · #513 항목 | 닫는 책임: #442 · #480 · #487 · #488 · #513(#488 은 E5 가 더 늦으면 E5 가 닫는다). #265 는 나중에 끝나는 쪽이 닫는다 | 큼 | 첫 PR 은 모두와 함께 갈 수 있다 | 첫 PR 은 기다리는 것이 없다 | RC31 · section6.py 의 ambiguities · brief_body.py 의 ANCHOR_LINE_RE | 없음 | 없음 |
| E7 | Lookout 의 원격 레포와 태스크 진행 | 묶음 | Lookout 이 다른 머신의 같은 레포를 한 레포로 보이고 태스크마다 진행을 보인다 | 한다: #451 · #456(태스크 진행을 셀 기록이 있는지부터 확인하고 없으면 근거를 설계에서 정한다) · #541 · 맥북에어를 켜고 실제 원격에서 확인하기(차례가 되면 켜 달라고 말한다) / 안 한다: 구현은 대시보드 로드맵 E1 머지 뒤에 시작한다(설계는 먼저 할 수 있다) · #541 의 1번은 PR #584 머지 뒤에 고친다 · 모델과 추론 강도 표시(대시보드 E5) | 없음 | feature/lookout-remote-and-tasks | plugins/spec-distill/herdr/lookout/, plugins/spec-distill/scripts/lookout_collect.py, plugins/spec-distill/scripts/lookout_epics.py, plugins/spec-distill/scripts/lookout_sessions.py, plugins/spec-distill/scripts/lookout_github.py, plugins/spec-distill/scripts/roadmap_status.py | C1, C2, C3, C4, D4, D8, D10, D11, D12, OQ1, OQ3, OQ6, RC2, RC5, RC26, RC38, RC39, RC42, K1, K3, K6, K7, K8, «repo», S1, S2, S4, S7, S8, S9, S11, D6, D13, D15, OQ4, OQ10, RC36, RC48, RC49, K5, K9, S5, S10, S13 | 대시보드 로드맵 E1 머지 알림. 켜진 맥북에어 | 머지 알림 — 대시보드 로드맵 E5 가 그 뒤에 고친다. 닫는 책임: #451 · #456 · #541 | 보통 | 모두와 함께 갈 수 있다 | 대시보드 E5 앞에 끝내기로 했다 | RC48 · RC49 · lookout_epics.py 의 태스크 목록 | 없음 | 없음 |
| E8 | 품질 리뷰의 범위 모드 | 묶음 | 로드맵 전체 같은 큰 범위도 손으로 옮기지 않고 리뷰할 수 있다 | 한다: #267 의 남은 항목(규모 알리기와 나누기 · 동시에 띄우는 수 · 원문 저장 · 재비판 나누기 · 판정 요약 · 고침으로 잇기). 고치기 직전에 남은 것을 다시 확인한다 / 안 한다: 막힘 — E4 머지가 나올 때까지 시작하지 않는다 · #267 의 12번(그대로 두기로 정했다) | E4 | feature/qg-range-mode | 없음 | C1, C2, C3, C4, D4, D8, D10, D11, D12, OQ1, OQ3, OQ6, RC2, RC5, RC26, RC38, RC39, RC42, K1, K3, K6, K7, K8, «repo», S1, S2, S4, S7, S8, S9, S11, D6, OQ4, K9, S5 | E4 가 바꾼 리뷰 흐름 | 닫는 책임: #267 | 큼 | E5 · E6 · E7 과 함께 갈 수 있다 | E4 와 같은 글을 고친다 | #267 본문 | 없음 | 없음 |

고친 횟수: 0

승인: 「승인 (Recommended)」

경로 예약의 근거:

- E1 — 결과 파일 하나. 새로 만든다
- E2 — shared/docreview/ 는 RC12 · RC40 · RC50 · RC51, 테스트 재료는 RC41, 두 skill 은 #559 의 3 · 5번과 wait 항목이 가리키는 줄. 막힌 에픽이지만 S16 에 따라 예약한다
- E3 · E4 · E5 · E8 — 막힌 에픽이라 비워 둔다
- E6 — section6.py 의 ambiguities 와 brief_body.py 의 ANCHOR_LINE_RE 를 열어 봤다. 둘째 PR 의 파일은 막혀 있어 적지 않았다
- E7 — RC48 의 sessions.js, lookout_epics.py 의 태스크 수집, #541 의 1번이 가리키는 roadmap_status.py

대화에서 온 근거: E1 — PR #605 가 #479 와 같은 문제를 다룬다(2026-12-29 에 열린 PR 의 본문)
대화에서 온 근거: E2 — feature/front-stage-compaction 이 reviewing-brief 의 SKILL.md 를 고치는 중이다(2026-12-29 원격 브랜치의 차이)
대화에서 온 근거: E3 — #604 는 brief 뒤에 올린 이슈다. 사용자가 「대시보드 E4 에 넘기기 (Recommended)」 를 골라 이 로드맵에 넣지 않는다

## 생성 기록

- docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E1.md
- docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E2.md
- docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E3.md
- docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E4.md
- docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E5.md
- docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E6.md
- docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E7.md
- docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E8.md
- docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/roadmap.md
