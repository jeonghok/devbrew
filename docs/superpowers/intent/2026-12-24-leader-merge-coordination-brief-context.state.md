---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-24-leader-merge-coordination-intent.md
session_id: 3a1f4dba-e6bd-49fa-9a2f-5ac98ee4d45e
phase: 1
coverage:
  floor:
    root_problem: {status: closed, evidence: "@S1 — 원문과 의도 맞추기의 받은 답을 그대로 인용", reopened: 0, reopen_log: []}
    landscape: {status: closed, evidence: "@S2 — 머지 큐 불가 · 바깥 도구 대신 전용 브랜치를 골랐다", reopened: 0, reopen_log: []}
    skepticism: {status: closed, evidence: "@S9 @S10 — steelman 0건, §5 검토 항목", reopened: 0, reopen_log: []}
    blind_spot: {status: closed, evidence: "@S5 @S6 @S7 @S8 — 숨은 가정과 실패 양식의 처분", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "@S10 — 목록 확인. OQ2 는 리뷰에서 사용자가 고른 적이 없음이 드러나 설계가 정할 것으로 되돌렸다", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "레포 주장이 나왔다 — 처분 S 로 닫는다", status: closed, evidence: "@S5 @S8", reopened: 0, reopen_log: []}
    - {name: stale_check_enforcement, rationale: "main 이 움직이면 무조건 다시 대조하게 하는 자리가 문장 · 스크립트 · 테스트 · PR #525 에 흩어져 있다", status: closed, evidence: "@S5", reopened: 0, reopen_log: []}
    - {name: suite_turn_scope, rationale: "컴퓨터 부하는 컴퓨터의 문제이고 머지 순서는 레포의 문제라 한 목록이 둘 다 맡는지 정해야 한다", status: closed, evidence: "@S4", reopened: 0, reopen_log: []}
    - {name: stalled_turn, rationale: "앞 차례가 승인을 기다리거나 멈추면 뒤가 모두 멈춘다", status: closed, evidence: "@S3", reopened: 0, reopen_log: []}
    - {name: non_conductor_participants, rationale: "지휘 지시서를 읽지 않는 세션의 PR 도 대상이다", status: closed, evidence: "@S8", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 0, repo_researcher: 1, open_researcher: 1}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage-mapper, round: 1, batch: 1, changed: [OQ1, OQ2, OQ3, OQ4], opened: [OQ5, OQ6, OQ7, OQ8], summary: "다시 대조는 스크립트와 #525 도 강제한다 · 머지 큐는 조직 전용 · 멈춘 차례와 목록 밖 참여자가 비어 있다"}
    - {n: 2, device: repo-researcher, round: 1, batch: 1, changed: [OQ1, OQ2, OQ4], opened: [], summary: "로드맵을 넘어 함께 쓰는 원격 자리는 없다 · 상태 브랜치 쓰기가 본보기 · 관련 테스트 후보 도구가 있다"}
    - {n: 3, device: open-researcher, round: 1, batch: 1, changed: [OQ1, OQ2, OQ3, OQ4], opened: [], summary: "이슈 본문은 마지막 쓰기가 이기고 git push 는 거절된다 · 가장 가까운 바깥 도구 merge-coordinator 는 CI 전제"}
    - {n: 4, device: orchestrator, round: 1, batch: 2, changed: [OQ3], opened: [], summary: "레포 주장과 결정에 닿는 웹 주장을 직접 확인했다 — 소유자는 개인 계정"}
    - {n: 5, device: blind-spot-prober, round: 2, batch: 3, changed: [OQ4, OQ7, OQ8], opened: [OQ9, OQ10], summary: "후보가 비었다는 것만으로는 영향 없음을 말할 수 없다 · 건너뛴 뒤 받쳐 줄 전체 테스트와 차례가 온 리더를 깨우는 길이 비어 있다"}
    - {n: 6, device: orchestrator, round: 2, batch: 4, changed: [OQ4], opened: [], summary: "합친 뒤 고친 기록 넷은 모두 양쪽이 함께 바꾼 파일이 있었고, 그 가운데 깨진 파일에는 main 이 건드리지 않은 것도 있었다 · 후보 도구를 실제 PR 에 돌려 쟀다"}
    - {n: 7, device: orchestrator, round: 3, batch: 5, changed: [OQ10], opened: [OQ11], summary: "같은 컴퓨터의 세션은 이름으로 글을 보낼 수 있고 다른 컴퓨터는 Remote Control 이 켜져 있을 때만 된다 · 기존 쓰기 코드는 로드맵 표지가 있어야 쓴다 · Contents API 로 새 스크립트 없이 쓰는 길이 있다"}
  saturation_log: []
  open_decisions:
    - {id: OQ1, text: "순서 목록을 어디에 두나 — 다른 컴퓨터의 리더도 볼 수 있어야 한다", dimension: landscape, status: resolved, resolved_by: S2}
    - {id: OQ2, text: "두 리더가 동시에 순서 목록을 고칠 때 어떻게 하나", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ3, text: "GitHub 머지 큐 같은 있는 기능이 순서 목록을 대신하거나 도울 수 있나", dimension: landscape, status: resolved, resolved_by: S2}
    - {id: OQ4, text: "앞 PR 이 머지된 뒤 전체 테스트 대신 관련 테스트만 돌려도 되는지를 무엇을 근거로 판단하고 어디에 남기나", dimension: open_questions, status: resolved, resolved_by: S5}
    - {id: OQ5, text: "앞 차례가 사용자 승인을 기다리거나 멈춰 있을 때 뒤 PR 이 먼저 가도 되나", dimension: stalled_turn, status: resolved, resolved_by: S3}
    - {id: OQ6, text: "전체 테스트의 「한 번에 하나」 는 컴퓨터마다인가 레포 전체인가", dimension: suite_turn_scope, status: resolved, resolved_by: S4}
    - {id: OQ7, text: "로드맵 없이 일하는 세션은 순서 목록을 어떻게 알고 따르나", dimension: non_conductor_participants, status: resolved, resolved_by: S8}
    - {id: OQ8, text: "main 이 움직이면 무조건 거절하는 merge_prep.py 와 #525 의 머지 명령을 어떻게 맞추나", dimension: stale_check_enforcement, status: resolved, resolved_by: S5}
    - {id: OQ9, text: "전체 테스트를 건너뛴 머지 뒤에 main 전체를 누가 언제 확인하나", dimension: blind_spot, status: resolved, resolved_by: S6}
    - {id: OQ10, text: "차례가 온 리더를 어떻게 깨우나", dimension: blind_spot, status: resolved, resolved_by: S7}
    - {id: OQ11, text: "순서 목록 파일을 무엇으로 읽고 쓰나 — gh 명령을 지시서에 적나 새 스크립트를 만드나", dimension: open_questions, status: resolved, resolved_by: S9}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "전용 브랜치의 파일 — 순서 목록을 전용 브랜치의 파일에 둔다(이슈 하나 · 바깥 도구 쓰기는 고르지 않았다)"
  - id: S3
    source: chosen
    round: 1
    text: "영향 없으면 먼저 — 앞 차례 PR 이 멈춰 있어도 그 PR 에 영향이 없는 뒤 PR 은 먼저 머지된다. 영향이 있으면 기다리고 사용자에게 알린다"
  - id: S4
    source: verbatim
    round: 1
    text: "3, 하나만 도는건 너무 느려 "
  - id: S5
    source: chosen
    round: 2
    text: "겹친 파일 없을 때만 — 함께 바꾼 파일이 없고 레포 전체를 훑는 테스트나 공통 규칙도 바뀌지 않았을 때만 전체 테스트를 건너뛰고, 양쪽 변경에 닿는 테스트는 돌리며, 이유를 PR 과 순서 목록에 적는다. 판 번호와 CHANGELOG 만 겹친 것은 겹친 것으로 치지 않는다. 거절하는 코드도 함께 고친다"
  - id: S6
    source: chosen
    round: 2
    text: "다음 전체 테스트가 겸함 — main 확인을 따로 돌리지 않는다. 다음 전체 테스트에서 main 에도 있는 실패가 나오면 그 리더가 사용자에게 알리고 고침을 먼저 넣는다"
  - id: S7
    source: chosen
    round: 2
    text: "머지한 리더가 알림 — 머지한 리더가 다음 차례의 세션에 한 줄을 보낸다. 닫힌 세션이면 사용자에게 알린다"
  - id: S8
    source: chosen
    round: 2
    text: "레포 문서에 한 줄 — CLAUDE.md 와 PR 절차 문서에 머지 전에 순서 목록을 보라고 적어 모든 세션이 목록을 보고 고친다"
  - id: S9
    source: chosen
    round: 3
    text: "gh 명령을 지시서에 — 순서 목록을 읽고 쓰는 gh 명령을 문서에 적고 새 스크립트는 만들지 않는다"
  - id: S10
    source: chosen
    round: 3
    text: "정리한다 — 정할 것은 모두 답했고 조사를 마치고 정리한다"
  - id: S11
    source: chosen
    round: 3
    text: "spec 하나로 — 목록과 건너뛰기 기준을 한 설계로 다룬다"
  - id: S12
    source: chosen
    round: 3
    text: "이때만 main 테스트 — 판단에 없던 변경이 끼어든 것을 머지 뒤에 발견하면 예외로 처리한다. 사용자에게 알리고 main 에서 전체 테스트를 돌린다"
  - id: S13
    source: chosen
    round: 3
    text: "한계를 적는다 — main 은 지금처럼 따로 돌리지 않는다. 합친 사본에서 실패가 나오면 main 에도 있는지 본다. main 만의 실패를 모두 찾지는 못한다고 적는다"
  - id: S14
    source: chosen
    round: 3
    text: "그 뒤 들어온 변경 전부 — 마지막 전체 테스트가 쓴 main 커밋부터 지금 main 까지 들어온 모든 변경과 견준다. 하나라도 기준에 맞지 않으면 전체 테스트를 다시 돌린다"
  - id: S15
    source: chosen
    round: 3
    text: "건너뛰기 기준과 같게 — 먼저 머지돼도 앞 PR 이 전체 테스트를 다시 돌리지 않아도 될 때만 「영향이 없다」로 본다. 앞 PR 이 테스트를 돌리는 중일 때도 같다"
  - id: S16
    source: chosen
    round: 3
    text: "같은 기준을 쓴다 — 머지 전 결과 확인과 머지 뒤 다시 돌리기에 같은 건너뛰기 기준을 쓴다. 다시 돌릴 담당자를 보내기 전에 이 기준을 확인한다"
  - id: S17
    source: chosen
    round: 3
    text: "목록이 있는 레포만 — 목록 브랜치가 이미 있는 레포에서만 목록을 따른다. 없으면 지금처럼 로드맵 안의 순서대로 한다. 이 레포에는 목록 브랜치와 문서 한 줄을 만든다"
  - id: S18
    source: chosen
    round: 3
    text: "바로 머지할 수 있는 PR만 — 기본 브랜치로 바로 머지할 수 있는 PR끼리만 영향이 없으면 앞지른다. 쌓인 PR은 앞 PR을 머지하고 바탕을 기본 브랜치로 바꾼 뒤 차례를 정한다"
  - id: S19
    source: chosen
    round: 3
    text: "모든 PR에서 확인 — 문서나 로드맵만 바꾸는 PR도 머지 전에 판단한 main 커밋과 실제로 머지에 쓰인 main 커밋을 견준다. 다르면 알리고 main에서 전체 테스트를 돌린다"
  - id: S20
    source: chosen
    round: 3
    text: "맞다, 내 계정의 PR만 — gh 에 로그인된 계정이 연 PR만 조율하고 다른 사람의 PR은 순서에 넣지 않는다"
  - id: S21
    source: chosen
    round: 3
    text: "모든 레포에서 허용 — 같은 건너뛰기 기준을 모든 레포에 쓰고, 목록이 없으면 이유를 PR에만 적는다"
  - id: S22
    source: chosen
    round: 3
    text: "내용이 바뀌면 다시 돌린다 — 마지막 전체 테스트 뒤 PR에 더해진 것이 main을 충돌 없이 합친 커밋과 판 번호 · CHANGELOG 맞춤뿐일 때만 건너뛴다. 내용이 바뀐 커밋이 있으면 전체 테스트를 다시 돌린다"
  - id: S23
    source: chosen
    round: 3
    text: "달라진 것이 있으면 다시 확인 — 팀 로드맵에서 사전 승인한 PR도 최종 검수 결과는 항상 보인다. 승인 뒤 새 판정이나 달라진 미룬 항목이 있으면 멈추고 묻고, 없으면 바로 머지한다"
  - id: S24
    source: chosen
    round: 3
    text: "큐가 있으면 큐에 맡긴다 — 머지 큐가 필수인 레포에서는 목록으로 테스트와 큐에 넣을 차례만 맞추고 머지 순서는 큐에 맡긴다. 실제 머지가 끝난 것을 확인한 뒤 다음 세션에 알린다"
  - id: S25
    source: chosen
    round: 3
    text: "레포마다 지금 방식 유지 — 테스트 명령을 설정한 레포는 합친 사본에서 실패가 나면 main을 확인하고, 테스트 도구를 자동으로 찾는 레포는 두 사본을 모두 테스트한다"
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
리더가 머지 조율 할 수 있어야 함
~~~

## 문답

### 라운드 1
- Q1 물은 것: 조율할 범위 — 리더 하나가 이 레포의 열린 PR 전부(다른 로드맵의 PR · 리더 없이 연 PR 포함)를 놓고 순서를 잡는 것이 맞나
  - 추천: 열린 PR 전부 · 근거: 읽은 사실(2026-12-24 에 순서를 잡은 PR 이 다섯 세션에 흩어져 있었다) · 내줌: 리더가 자기 로드맵 밖의 PR 상태까지 읽어야 해서 할 일이 늘어난다
  - 답: [직접 말함]
- Q2 물은 것: 시작하는 때 — 시키지 않아도 리더가 스스로 조율을 시작하나, 말할 때만 하나
  - 추천: 스스로 시작한다. 머지 전 전체 테스트를 돌리려는데 다른 PR 도 머지를 앞두고 있으면 그 리더가 순서부터 잡는다. 이미 조율하는 리더가 있으면 그 순서를 따르고, 사용자가 리더를 지목하면 그 리더가 맡는다 · 근거: 사용자의 말(「재촉하지 않아도 일이 이어지고」 라는 확인 기준에 동의했다) · 내줌: 두 리더가 동시에 나설 수 있어 누가 맡았는지 서로 알아볼 방법이 필요하다
  - 답: [추천 수락]
- Q3 물은 것: 순서를 정하는 권한 — 리더가 순서를 정해 바로 다른 세션에 알리고 사용자에게는 순서와 이유를 보이면 되나
  - 추천: 그렇다. 사용자가 언제든 바꿀 수 있고, 앞서 한 말과 다른 순서가 될 때만 알리기 전에 먼저 묻는다 · 근거: 사용자의 말(「너가 조율해」 · 「507먼저하는거 아니었어?」) · 내줌: 마음에 들지 않는 순서로 잠시 진행될 수 있고 그사이 돌린 테스트는 버릴 수 있다
  - 답: [추천 수락]
- Q4 물은 것: 머지 승인과 실행 — 머지할지는 PR 마다 사용자가 정하고, 승인된 PR 은 리더가 차례가 왔을 때 직접 머지하면 되나
  - 추천: 그렇다. 「조건을 다 만족하면 머지해」 라고 미리 승인할 수도 있고, 조건이 하나라도 어긋나면 멈추고 묻는다. 지시서의 「머지는 사용자가 한다」 문장도 고친다 · 근거: 읽은 사실(최근에는 사용자가 「머지해」 라고 하면 리더가 머지했다) · 내줌: 미리 승인한 PR 은 사용자가 마지막 결과를 보기 전에 main 에 들어간다
  - 답: [추천 수락]
- Q5 물은 것: 전체 테스트 차례 — 머지 순서와 함께 전체 테스트를 돌릴 차례도 조율하나(순서가 뒤인 PR 의 전체 테스트를 미루거나 멈춰 달라고 하는 일)
  - 추천: 함께 조율한다. 앞 PR 이 머지되면 뒤 PR 은 다시 돌려야 한다 · 근거: 읽은 사실(2026-12-24 에 다른 전체 테스트 둘을 멈춘 뒤 부하가 25 안팎에서 6 으로 내려갔다고 그 리더가 적었다) · 내줌: 뒤 PR 의 실패를 늦게 알게 된다
  - 답: [추천 수락]

받은 답:
~~~
Q1 gh로그인 되어 있는거로
나머지 yes
~~~

### 라운드 2
- (질문 앞에 모델이 알린 것) Q1 의 답을 「gh 에 로그인된 계정으로 연 PR」 로 읽었다 — 여러 사람이 쓰는 레포에서는 본인 PR 만 조율하고 다른 사람의 PR 은 순서에 넣거나 연락하지 않는다. 이 뜻이 아니면 말해 달라고 했고, 이 라운드의 답에 다른 말은 없었다
- Q6 물은 것: 머지를 승인하는 창 — 머지 질문을 조율하는 리더의 창 한 곳에서만 받나
  - 추천: 한 곳에서만 묻고 그 리더가 순서대로 머지한다. 다른 창에서 먼저 「머지해」 라고 하면 그 승인도 유효하고 그 창의 리더가 자기 차례에 머지한다 · 근거: 읽은 사실(#495 와 #523 의 머지 질문이 두 창에 함께 열려 있었고, 사용자가 「지금 내 결정을 기다리는거 뭐야」 를 여러 창에서 물었다) · 내줌: 조율하는 리더는 다른 PR 을 직접 만들지 않아 깊이 물으면 답이 얕을 수 있다
  - 답: [직접 말함]
- Q7 물은 것: 순서를 정하는 기준 — 버리는 전체 테스트가 가장 적은 순서를 기본으로 하나(전체 테스트가 돌고 있는 PR 을 먼저 넣고 다른 PR 을 끼워 넣지 않는다)
  - 추천: 그렇다. 급하다고 한 PR 과 다른 일을 많이 막는 PR 은 예외로 앞에 둘 수 있고 이유를 보인다 · 근거: 사용자의 말(「507먼저하는거 아니었어?」) · 내줌: 작은 문서 PR 도 앞의 테스트가 끝날 때까지 몇 시간 기다릴 수 있다
  - 답: [직접 말함]
- Q8 물은 것: 전체 테스트를 다시 돌리는 규칙 — 앞 PR 이 머지되면 뒤 PR 은 무조건 전체 테스트를 다시 돌리는 지금 규칙도 고치나(서로 영향이 없으면 관련 테스트만 · #479)
  - 추천: 함께 고친다 · 근거: 읽은 사실(#459 는 전체 테스트를 일곱 번 시작했고 끝까지 돈 여섯 번 모두 새 실패가 없었다) · 내줌: 영향이 없다고 잘못 판단하면 전체 테스트라면 잡았을 문제가 main 에 들어갈 수 있다
  - 답: [답 없음]

받은 답:
~~~
q6은 다시 생각해보는게 좋을거 같은데 한 리더가 하는건 컨텍스트가 거의 없거나 주고받을때 비용이 크자나 더 나은 방식
q7 이거는 모델에 맏길까

시간과 자원도 아낄 수 있을거로 생각해
~~~

### 라운드 3
- (질문 앞에 모델이 알린 것) Q7 은 모델에 맡기는 것으로 정했다 — 순서를 정하는 규칙은 따로 적지 않는다. 시간과 자원을 아끼는 것을 이 일의 목표로 적는다
- Q9 물은 것: (Q6 을 다시 짠 것) 머지 질문 · 승인 · 머지를 모두 그 PR 을 맡은 리더의 창에서만 하나 — 순서를 잡은 리더는 남의 PR 에 대해 묻지도 머지하지도 않는다
  - 추천: 그렇다. 질문이 한 창에만 뜨고 리뷰 결과를 아는 리더가 답한다. 미리 조건부로 승인해 두면 그 리더가 자기 차례에 바로 머지한다 · 근거: 사용자의 말(「컨텍스트가 거의 없거나 주고받을때 비용이 크자나」) · 내줌: PR 이 여러 로드맵에 있으면 승인하러 창을 옮겨 다녀야 한다
  - 답: [추천 수락]
- Q10 물은 것: 조율을 맡은 리더를 따로 두지 않고 모든 리더가 같은 순서 목록을 보게 하나 — 전체 테스트를 시작하기 전과 머지하기 전에 목록을 보고, 자기 차례면 진행하고 아니면 다른 일을 한다. 순서를 바꿔야 하면 어느 리더든 목록을 고치고 이유를 한 줄 적는다. 메시지는 돌고 있는 테스트를 멈춰야 할 때처럼 급한 때만 해당 리더에게 보낸다. 사용자가 어느 창에서든 순서를 말하면 그 창의 리더가 목록을 고친다
  - 추천: 그렇다. Q2 의 「이미 조율하는 리더가 있으면 그 순서를 따른다」 는 「목록에 있는 순서를 따른다」 로 바뀐다. 조율하던 세션이 끝나도 순서가 남아 이어받는 절차가 필요 없다 · 근거: 읽은 사실(2026-12-24 에 순서를 정하고 한 번 바꾸는 동안 여섯 세션이 글을 주고받았다) · 내줌: 리더끼리 지켜야 할 공유 기록이 하나 새로 생기고, 목록이 실제 PR 상태와 어긋날 수 있어 볼 때마다 gh 로 확인해야 한다. 목록 없이 가면 지금처럼 메시지로 맞춘다
  - 답: [추천 수락]
- Q11 물은 것: (Q8 다시 확인) 앞 PR 이 머지돼도 서로 영향이 없으면 전체 테스트 대신 관련 테스트만 돌리도록 지금 규칙을 이번에 함께 고치나
  - 추천: 함께 고친다. 영향이 있는지는 모델이 판단하고 무엇을 근거로 건너뛰었는지 PR 에 남긴다 · 근거: 사용자의 말(「시간과 자원도 아낄 수 있을거로 생각해」) · 내줌: 잘못 판단하면 전체 테스트라면 잡았을 문제가 main 에 들어갈 수 있다
  - 답: [추천 수락]

받은 답:
~~~
좋아
~~~

## 뒤 단계로 넘김
- 순서 목록을 어디에 둘지 — 다른 컴퓨터의 리더도 볼 수 있어야 한다
- 두 리더가 동시에 목록을 고칠 때의 처리
- GitHub 머지 큐 같은 있는 기능을 쓸 수 있는지(순서 목록을 대신하거나 도울 수 있는지)

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 읽은 사실: 한 로드맵 안의 「머지 하나씩」 규칙은 이미 있다(`plugins/spec-distill/references/conducting-step-5.md`). 로드맵 사이에는 리더끼리 글을 주고받을 수 있다는 것만 있고(`conducting.md`) 머지 순서를 맞추는 규칙은 찾지 못했다.
- 읽은 사실: 「머지는 사용자가 한다」 류의 문장은 `conducting-step-5.md` 와 `conducting-team.md` 에 있고 로드맵 문서에도 있다. 최근에는 사용자가 「머지해」 라고 하면 리더가 머지했고, #507 은 조건부로 미리 승인됐다.
- 읽은 사실: `conducting-step-5.md` 는 스위트 대조의 기본 브랜치 커밋과 지금 origin 기본 브랜치 끝이 다르면 다시 대조하라고 한다. 무엇이 바뀌었는지는 가리지 않는다. Q11 이 고치는 자리다. 걸음 6 도 머지 뒤 열린 에픽 브랜치마다 다시 대조하라고 한다.
- 읽은 사실: 계기로 보이는 대화는 2026-12-24 14:39(KST) #507 리더 창의 「머지 순서 너가 조율해」 다. 이 요청이 그 대화에서 나왔는지는 사용자에게 묻지 않았고, 질문 머리에 그 대화를 기준으로 묻는다고 밝혔다.
- 읽은 사실: 닿는 이슈와 PR — #479(재대조 고리, 해결 후보 1 · 2 가 이 일과 같다. 이슈에 받는 곳 댓글이 없다) · #321(로드맵마다 따로인 스위트 잠금, 정비 로드맵 E5 가 받음) · #470 과 PR #525(판을 머지 직전에) · #405(전체 테스트 시간).
- 읽은 사실: 열린 PR #507 · #524 · #525 · #526 이 spec-distill 을 고친다. 지휘 지시서가 실제로 겹치는지는 파일 단위로 보지 않았다.
- 읽은 사실: `main` 에는 브랜치 보호가 없고, 규칙 집합 하나는 꺼져 있다.
- 추론: Q1 의 「gh로그인 되어 있는거로」 를 「gh 에 로그인된 계정이 연 PR」 로 읽었다. 이 레포의 PR 474개는 모두 그 계정의 것이다. 읽은 뜻을 알렸고 고쳐 말한 것은 없었다.
- 추론: Q10 으로 라운드 1 의 Q2 가 좁아졌다 — 리더가 스스로 순서를 잡는 것은 그대로고, 맡은 리더를 가리는 일은 목록이 대신한다. Q3(정하고 바로 알리되 앞서 한 말과 다르면 먼저 묻기)는 목록을 고칠 때도 그대로 선다.
- 열린 것: gh 에 로그인된 계정이 아닌 사람의 PR 이 머지를 앞두고 있을 때는 정하지 않았다(순서에 넣지 않는다까지만).
~~~~

## R1

### 지금 이해
머지 큐는 이 레포(개인 계정 소유)에서 쓸 수 없고, 로드맵을 넘어 함께 쓰는 원격 자리는 지금 없다. main 이 움직이면 다시 대조하라는 규칙은 문장만이 아니라 merge_prep.py 와 PR #525 의 머지 명령도 강제한다. 기록의 추천 수락 가운데 근거가 모델 짐작인 것은 이 라운드에 확정으로 쓰지 않았다. Q10(목록 하나)이 라운드 1 의 Q2(맡은 리더 가리기)를 대신한다. 경로는 (a) 확인 뒤 (b) 판단 질문이다. 조사 셋은 서로 기대지 않아 함께 띄웠다. 결정에 닿지 않아 다시 확인하지 않은 웹 주장(상용 도구의 요금 · 권한 등)은 「확인 못 함」 으로 둔다. coverage-mapper 의 「머지 권한 문장의 전수 변경」 은 결정이 아니라 고칠 자리 목록이라 차원으로 넣지 않고 RC16 · RC17 로 싣는다.
조사 호출 3/60 · 이 라운드 본체 직접 1
사실로 보고 직접 답한 질문 1개 — 머지 큐를 쓸 수 있나: 없다(개인 계정 소유)
밀린 질문 3개 — OQ7 로드맵 없는 세션이 목록을 아는 길 · OQ8 거절하는 스크립트와 #525 맞추기 · OQ4 영향 없음의 근거와 남길 자리
줄인 사실 36개
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#branch_of — 상태 브랜치는 로드맵마다 하나 — 주장과 일치(원격에 여덟 개)
- 확인 RC2 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_need_marker — 그 로드맵의 표지를 쥔 세션만 쓴다 — 주장과 일치
- 확인 RC3 — 확인 — plugins/spec-distill/references/conductor-state-branch.md#무엇이 어디에 사나 — 머지 순서 칸이 없다 — 주장과 일치
- 확인 RC4 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_publish — 거절되면 새 끝에서 다시 만들어 세 번까지 — 주장과 일치
- 확인 RC5 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_line_edit — 다시 얹을 때 더한 줄은 끝에 붙는다 — 주장과 일치
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/conductor_status.py#cross_view — 다른 리더의 STATUS 는 읽지 않는다 — 주장과 일치
- 확인 RC7 — 확인 — plugins/spec-distill/references/conductor-state-branch.md#싣지 않는 것 — secret · 질문 본문 · 사람 이름 · 기계 이름 · 절대경로를 적지 않는다 — 주장과 일치
- 확인 RC8 — 확인 — shared/suite-lock/suite_lock.py#lock_path — 로드맵별 기계 폴더 안 — 주장과 일치
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/state_path.py#state_root_for_common — 주 체크아웃의 .claude/spec-distill — 주장과 일치
- 확인 RC10 — 확인 — shared/workspace/workspace.py#ROOT_KEY — git 설정 기록 둘 — 주장과 일치
- 확인 RC11 — 확인 — plugins/spec-distill/scripts/merge_prep.py#if base != base_now — 기본 브랜치 커밋이 다르면 받지 않는다 — 주장과 일치
- 확인 RC12 — 확인 — plugins/spec-distill/scripts/merge_prep.py#check_suite — 머리 줄의 두 커밋을 견주고 돌린 명령은 보지 않는다 — 주장과 일치
- 확인 RC13 — 확인 — plugins/spec-distill/scripts/merge_check.py#--test-command — 부를 때마다 fetch 하고 새 사본으로 돈다 — 주장과 일치
- 확인 RC14 — 확인 — plugins/spec-distill/references/conducting-step-5.md#머지 하나씩 — 한 로드맵 안으로 한정된 문장 — 주장과 일치
- 확인 RC15 — 확인 — plugins/spec-distill/tests/test_merge_prep.py#test_moved_default_branch_is_refused — 거절을 테스트가 확인한다 — 주장과 일치
- 확인 RC16 — 확인 — plugins/spec-distill/skills/epic-conductor/references/merge-prep.md#머지는 사용자가 한다 — 같은 뜻의 문장이 아홉 파일에 있다 — 주장과 일치
- 확인 RC17 — 확인 — plugins/spec-distill/tests/test_conducting_loop.sh#머지는 사용자가 한다 — 이 글자를 확인하는 테스트는 이것 하나 — 주장과 일치
- 확인 RC18 — 확인 — shared/test-selection/compute-test-scope-candidates.sh#--topic — 두 커밋 사이 변경의 후보 테스트를 낸다 — 주장과 일치
- 확인 RC19 — 확인 — shared/test-selection/run-test-selection.sh#assign — 고르지 않고 돌리는 도구 — 주장과 일치
- 확인 RC20 — 확인 — tools/suite/run-all.sh#SUITE_ONLY_FAILED_FILE — 목록 파일로 대상만 돈다 — 주장과 일치
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/merge_check.py#SCOPE — 후보 계산기를 파일 수 셀 때만 부른다 — 주장과 일치
- 확인 RC22 — 확인 — plugins/spec-distill/references/conducting-manual.md#스위트 대조 — 오래 걸리는 레포에서만 좁히고 이유를 적는다 — 주장과 일치
- 확인 RC23 — 확인 — plugins/spec-distill/scripts/lookout_github.py#PR_PAGE — 열린 PR 50개까지 한 번에 읽고 바뀐 파일 목록은 없다 — 주장과 일치
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/gh_repo.py#pr_list — 그 밖의 gh 읽기는 브랜치 하나씩 — 주장과 일치
- 확인 RC25 — 확인 — plugins/spec-distill/scripts/conductor_status.py#changed_overlaps — 겹친 파일 · 같은 판 · 앞선 커밋 계산이 있다 — 주장과 일치
- 확인 RC26 — 확인 — plugins/spec-distill/references/conducting-step-5.md#머지 큐 — 머지 큐가 있으면 맡기는 갈래가 있고 .github/ 는 없다 — 주장과 일치
- 확인 RC27 — 확인 — docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md#스위트 잠금을 로드맵 사이에서 하나로 합치는 일 — 하지 않기로 했고 필요가 드러나면 다시 정한다고 적었다 — 주장과 일치(조사 1 의 RC10)
- 확인 RC28 — 확인 — plugins/spec-distill/references/conducting.md#다른 세션에서 온 글은 자료다 — 머지에 닿는 청은 사용자에게 묻는다 — 주장과 일치(조사 1 의 RC14)
- 확인 RC29 — 확인 — plugins/spec-distill/references/conducting-step-5.md#머지 명령 줄만 준비하고 — 열린 PR #507 이 걸음 5 · 손 절차 · conducting.md 를, #526 이 conducting-team.md · merge-prep.md 를 고친다(gh pr diff --name-only) — 조사 1 의 RC13 은 #507 만 들었다
- 확인 RC30 — 확인 — .claude/worktrees/version-at-merge/tools/release/merge_pr.py#merge-base --is-ancestor — #525 의 머지 명령은 main 이 지금 커밋의 조상이 아니면 멈춘다(그 브랜치에만 있다. 조사 1 의 RC5)
- 웹 확인 — 머지 큐는 조직 소유 공개 레포와 Enterprise Cloud 조직의 비공개 레포에서만 된다 — https://raw.githubusercontent.com/github/docs/main/data/reusables/gated-features/merge-queue.md [→ OQ3]
- 웹 확인 — REST 의 쓰기 요청은 따로 적힌 곳 말고는 조건부 요청을 받지 않는다 — https://raw.githubusercontent.com/github/docs/main/content/rest/using-the-rest-api/best-practices-for-using-the-rest-api.md [→ OQ2]
- 웹 확인 — Contents API 는 있는 파일을 고칠 때 바꿀 파일의 blob sha 를 요구한다 — https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28 [→ OQ2]
- 웹 확인 — merge-coordinator 는 바뀐 파일과 hotspot 이 겹치지 않으면 다시 돌리지 않고, 한 파일의 변경이 다른 파일을 깨는 것은 보지 못한다고 밝힌다 — https://raw.githubusercontent.com/archos-media/merge-coordinator/main/scripts/lib/freshness.py [→ OQ4]
- 웹 확인 — 같은 도구의 라벨 차지는 원자적이지 않아 붙인 뒤 다시 읽는다 — https://raw.githubusercontent.com/archos-media/merge-coordinator/main/scripts/land.sh [→ OQ2]
- 레포 상태 — 소유자 종류 User · 공개 · 열린 PR 열(모두 같은 계정) [→ OQ3]

### 다음 결정
OQ1: 순서 목록을 어디에 두나(OQ2 동시 고침 · OQ3 있는 기능도 함께 정해진다) · 추천: 이슈 하나
OQ5: 앞 차례가 멈춰 있을 때 뒤 PR 이 먼저 가도 되나 · 추천: 영향 없으면 먼저
OQ6: 전체 테스트의 「한 번에 하나」 는 어디까지인가 · 추천: 컴퓨터마다 하나

### 질문
(OQ1) 순서 목록을 어디에 둘까요? GitHub 머지 큐는 조직 소유 레포에서만 돼서 이 레포에서는 못 씁니다. 가장 비슷한 바깥 도구(merge-coordinator)는 GitHub 에서 도는 자동 테스트가 있어야 하는데 이 레포에는 없습니다.
「이슈 하나」 — 이 레포에 순서 목록용 이슈를 하나 두고 본문을 고칩니다. 새 프로그램이 필요 없고 브라우저와 휴대폰에서도 보입니다. 두 리더가 같은 순간에 고치면 앞의 고침이 지워질 수 있어, 고친 뒤 다시 읽어 확인합니다.
「전용 브랜치의 파일」 — 동시에 고쳐도 지워지지 않습니다. 대신 읽고 쓰는 스크립트와 테스트를 새로 만들어야 하고, 사용자가 보기에는 이슈보다 불편합니다.
「바깥 도구 쓰기」 — merge-coordinator 를 들입니다. 전체 테스트를 GitHub 에서 돌리도록 먼저 바꿔야 하고, 아직 쓰는 사람이 거의 없는 도구입니다.
(OQ5) 앞 차례 PR 이 승인을 기다리거나 멈춰 있으면, 뒤 PR 이 먼저 머지돼도 될까요?
「영향 없으면 먼저」 — 앞 PR 의 테스트를 다시 돌리게 만들지 않는 PR 은 기다리지 않습니다. 영향이 있으면 기다리고, 무엇을 기다리는지 사용자에게 알립니다. 영향이 없다는 판단이 틀리면 main 에서 문제가 드러날 수 있습니다.
「항상 순서대로」 — 앞 PR 이 끝날 때까지 뒤가 모두 기다립니다. 단순하지만 승인이 늦으면 전부 멈춥니다.
「매번 묻기」 — 건너뛸 때마다 사용자가 정합니다. 질문이 늘어납니다.
(OQ6) 전체 테스트는 어디까지 한 번에 하나만 돌릴까요? 지금은 로드맵마다 따로 막아서, 로드맵이 다르면 한 컴퓨터에서 겹쳐 돕니다.
「컴퓨터마다 하나」 — 한 컴퓨터에서는 로드맵이 달라도 하나씩 돌리고, 다른 컴퓨터에서는 동시에 돌립니다. 뒤 PR 의 실패를 늦게 알 수 있습니다.
「레포 전체에서 하나」 — 컴퓨터가 여럿이어도 하나씩만 돌립니다. 버리는 테스트는 가장 적지만 다른 컴퓨터가 놀게 됩니다.
「지금처럼」 — 로드맵마다 따로 둡니다. 겹치면 서로 느려지고 헛실패가 날 수 있습니다.


### 답
→ S2 (OQ1 · OQ2 · OQ3) · S3 (OQ5) · S4 (OQ6 — 셋째 선택지 「지금처럼」)

### 조사 1 — coverage-mapper · R1 · 묶음 1
~~~~
계약을 받았다(`<claims_contract>` 있음). 확인은 이 워크트리의 파일, 같은 기계의 다른 워크트리 문서, 웹으로 했다. `gh` 와 셸이 없어 열린 PR 의 실제 diff 와 지금 상태는 보지 못했다.

## 먼저 볼 것
1. **OQ4 는 지시서 문장만 고쳐서는 안 된다.** `merge_prep.py check` 가 기본 브랜치 끝이 달라지면 결과를 받지 않는다(RC1). `test_parallel_recommend_docs.sh` 도 그 문장을 글자로 확인한다(RC3).
2. **PR #525 로 보이는 브랜치의 머지 명령도 같은 조건을 건다.** 설계상 `origin/main` 이 지금 커밋의 조상이 아니면 멈추고, 「`--sync` 뒤 전체 테스트를 다시」 하라고 알린다(RC5). Q11 과 부딪힌다.
3. **OQ3: 머지 큐는 조직 소유 레포에서만 된다(E1).** 이 레포의 PR 이 개인 계정 것이라면 쓸 수 없을 가능성이 크다. 소유자가 조직인지 `gh` 로 한 번 확인해야 한다. 레포에 `.github/` 도 없어 필수 검사가 될 CI 가 없다(RC8).
4. **OQ1·OQ2: 다른 컴퓨터에 닿고 동시 쓰기를 다루는 코드가 이미 있다.** 상태 브랜치 쓰기다(RC6). 다만 로드맵마다 하나이고 그 로드맵의 표지를 쥔 세션만 쓴다(RC7). 공유 목록 하나로 그대로는 못 쓴다.

```yaml
derived_dimensions:
  - name: "낡음 판정을 집행하는 자리(스크립트 · 글자 테스트 · #525 머지 명령)"
    rationale: "Q11 은 「영향이 없으면 관련 테스트만」 인데 RC1 · RC3 · RC5 가 기본 브랜치가 움직이면 무조건 다시 하게 한다. 근거를 남겨도 받아 줄 칸이 결과 파일에 없다(RC2)."
  - name: "전체 테스트 차례의 범위 — 기계 하나인가, 레포 전체인가"
    rationale: "스위트 잠금은 로드맵마다 따로이고 기계 안에서만 뜻이 있다(RC9). 부하는 기계의 문제이고 머지 순서는 레포의 문제라 목록 하나가 둘을 다 맡는지 정해야 한다. 잠금을 로드맵 사이에서 합치지 않기로 한 앞 설계도 있다(RC10)."
  - name: "목록과 실제의 어긋남 · 멈춘 차례"
    rationale: "앞 차례의 세션이 끝났거나 사용자 승인을 기다리면 뒤가 모두 멈춘다. 승인은 그 PR 의 창에서만 받는다(Q9). 건너뛰는 조건, 끝난 줄을 치우는 때, gh 와 다를 때 무엇을 믿는지가 없다."
  - name: "목록을 보지 않는 참여자"
    rationale: "Q1 의 대상은 로그인된 계정이 연 PR 전부다. 로드맵 없는 세션의 PR 은 상태 브랜치에 쓸 표지가 없고, 지휘 지시서를 읽지도 않는다(RC7). GitHub 버튼으로 하는 머지도 목록을 거치지 않는다."
  - name: "머지 권한 문장의 전수 변경"
    rationale: "Q4 · Q9 는 리더가 직접 머지하게 한다. 지금 글은 여러 파일에서 「머지는 사용자가 한다」 이고, 담당자 틀은 리더도 돌리지 않는다고 적는다(RC4)."
neglect_flag: true
neglected_dimensions:
  - "skepticism — 목록을 새로 만들 필요가 있는지. `conductor_status.py show` 가 이미 다른 로드맵과 겹치는 파일 · 판 · 도는 스위트를 계산한다(RC11). 순서만 PR 라벨이나 본문에 적는 길과 견주지 않았다"
  - "blind_spot — 열린 결정 넷이 자리 · 충돌 · 머지 큐 · 근거에 몰려 있고, 멈춘 차례와 목록 밖 참여자는 어느 결정에도 없다"
confidence: 0.8

evidence:
  - url: "https://github.com/github/docs/blob/main/data/reusables/gated-features/merge-queue.md"
    supports: alternative
    claim: "E1. 머지 큐는 조직이 소유한 공개 레포, 또는 GitHub Enterprise Cloud 를 쓰는 조직의 비공개 레포에서 쓸 수 있다. 개인 계정 소유 레포는 이 목록에 없다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue"
    supports: alternative
    claim: "E2. 큐는 PR 을 최신 대상 브랜치와 앞선 PR 들에 얹어 검사한다. Actions 는 merge_group 이벤트로 돌려야 한다. 맨 앞으로 옮기면 진행 중인 PR 이 모두 다시 빌드된다. 순서 바꾸기가 버리는 테스트를 만드는 것은 큐에서도 같다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/issues/comments"
    supports: alternative
    claim: "E3. 이슈 댓글 고치기에는 버전 · sha · If-Match 같은 조건 인자가 없다. REST 안내도 PATCH 같은 쓰기의 조건부 요청은 따로 적힌 곳 말고는 지원하지 않는다고 한다. 추론: 댓글 하나를 두 리더가 함께 고치면 나중 글이 앞 글을 덮을 수 있다. PR 마다 자기 자리에 적거나, 덮어쓰기 없는 git push 를 쓰면 피한다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://cli.github.com/manual/gh_pr_merge"
    supports: both
    claim: "E4. `--match-head-commit <SHA>` 는 PR 의 끝 커밋이 그 값일 때만 머지한다. 기본 브랜치 쪽이 그대로인지는 이 인자가 다루지 않는다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/merge_prep.py"
    anchor: "if base != base_now:"
    line: 630
    claim: "결과 파일의 기본 브랜치 커밋이 지금 끝과 다르면 어긋남으로 받지 않고 「다시 대조」 담당자를 보내라고 한다. 브랜치 끝이 달라도 같다(628). 무엇이 바뀌었는지는 보지 않는다."
    touches: []
    decides: [OQ4]
  - id: RC2
    path: "plugins/spec-distill/scripts/merge_prep.py"
    anchor: "def check_suite"
    line: 461
    claim: "`merge_check.py` 가 낸 「스위트 대조 —」 머리 줄의 두 커밋이 결과 파일 머리와 맞고 판정 줄이 있어야 받는다. 관련 테스트만 돌린 결과나 건너뛴 근거를 담을 꼴은 없다."
    touches: []
    decides: [OQ4]
  - id: RC3
    path: "plugins/spec-distill/tests/test_parallel_recommend_docs.sh"
    anchor: "AC12 · AC13 머지 명령 줄은 하나씩 · 대조 기준 커밋 · 머지 큐"
    line: 115
    claim: "다시 대조 · 머지 큐 문장을 `conducting-step-5.md` 와 `conducting-manual.md` 양쪽에서 글자로 확인한다. `test_conducting_loop.sh:65` 는 걸음 5 의 「머지는 사용자가 한다」 를 확인한다. 이 문장들을 고치면 테스트도 고쳐야 한다."
    touches: []
    decides: [OQ4]
  - id: RC4
    path: "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md"
    anchor: "머지는 사용자가 한다 — 너도 리더도 머지 명령 줄을 돌리지 않는다."
    line: 17
    claim: "메모는 두 파일만 들었지만 같은 뜻의 문장이 더 있다: `conducting-step-5.md:14`, `conducting-manual.md:16` · `:26`, `conducting-team.md:9`, `conductor-state-branch.md:48`, `redecompose.md:107`, `team-files.md:528`, `templates/roadmap-template.md:19`."
    touches: []
    decides: []
  - id: RC5
    path: "docs/superpowers/specs/2026-12-24-version-at-merge-design.md"
    anchor: "막 받은 `origin/main` 이 지금 커밋의 조상이다. 아니면 `--sync` 뒤 전체 테스트를 다시 하라고 알린다"
    line: 88
    claim: "이 파일은 이 브랜치에 없고 `.claude/worktrees/version-at-merge/` 에만 있다. 머지 명령 `tools/release/merge_pr.py` 의 설계이고 이슈 #470 을 받으므로 #525 로 보인다(PR 번호는 확인하지 못했다). main 이 움직일 때마다 뒤 PR 에 새 커밋이 생겨 RC1 의 두 조건이 함께 깨진다. 이 설계도 「로드맵에서는 머지는 사용자가 한다」(54행)고 적는다."
    touches: []
    decides: [OQ4]
  - id: RC6
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "def _publish"
    line: 741
    claim: "로컬에 커밋하고 덮어쓰기 없이 올린다. 원격이 앞서 거절되면 받아 와 새 끝에서 같은 고침을 다시 만들어 올리기를 세 번까지 한다. 다른 컴퓨터에도 origin 으로 닿는다. OQ1 · OQ2 에 다시 쓸 수 있는 본보기다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC7
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "def _need_marker"
    line: 514
    claim: "그 로드맵의 지휘 표지를 쥔 세션만 상태 브랜치에 쓴다(아니면 종료 코드 5). 브랜치는 `conductor/<로드맵 폴더 이름>` 으로 로드맵마다 하나다. 여러 리더가 함께 고치는 목록이나 로드맵 없는 세션에는 맞지 않는다. 레포 설정 `state_branch` 로 꺼질 수도 있다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC8
    path: "plugins/spec-distill/references/conducting-step-5.md"
    anchor: "- 머지 큐: 명령 줄을 내기 전에"
    line: 13
    claim: "머지 큐나 「최신 기본 브랜치 반영 필수」 규칙이 있으면 순서를 거기에 맡기라는 갈래는 이미 있다. 이 레포에는 `.github/` 파일이 없어 필수 검사로 쓸 워크플로가 없다(`.devbrew.md` 의 `test_command` 는 로컬 명령 `bash tools/suite/run-all.sh`)."
    touches: []
    decides: [OQ3]
  - id: RC9
    path: "plugins/spec-distill/scripts/suite_lock.py"
    anchor: "def lock_path"
    line: 47
    claim: "잠금은 로드맵별 기계 상태 폴더의 `files/suite-lock` 이고(`conductor_state.py` 의 `machine_dir`) 주인이 살아 있는지는 로컬 pid 로 본다. 로드맵이 다르면 같은 기계에서도 전체 테스트가 겹쳐 돌고, 다른 기계에는 보이지 않는다."
    touches: []
    decides: [OQ1]
  - id: RC10
    path: "docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md"
    anchor: "스위트 잠금을 로드맵 사이에서 하나로 합치는 일은 미루는 것이 아니라 하지 않는 것이다"
    line: 416
    claim: "앞 설계는 로드맵 사이 잠금을 합치지 않는다고 정했고, 필요가 드러나면 다시 정한다고 남겼다. 48행은 「머지 순서를 스크립트가 정하지 않는다 … 머지는 사용자가 정한다」 다. 이번 결정이 이 둘을 바꾸는지 설계에 적어야 한다."
    touches: []
    decides: [OQ1]
  - id: RC11
    path: "plugins/spec-distill/scripts/conductor_status.py"
    anchor: "def cross_view"
    line: 601
    claim: "다른 로드맵과 겹치는 예약 경로 · 바꾼 파일 · 판 번호 · 기본 브랜치의 움직임 · 이 기계에서 도는 다른 로드맵의 스위트를 이미 계산해 보인다. 순서는 내지 않는다. 바꾼 파일 겹침은 OQ4 의 「서로 영향이 있나」 의 첫 재료가 된다. 공유 파일은 겹침에서 빠지고, 로드맵에 없는 PR 은 세지 않는다."
    touches: []
    decides: [OQ1, OQ4]
  - id: RC12
    path: "shared/test-selection/compute-test-scope-candidates.sh"
    anchor: "--topic <boundary> <tree>"
    line: 5
    claim: "두 커밋 사이의 변경에 걸리는 테스트 후보를 내는 스크립트가 있다. 바뀐 테스트, 이름이 맞는 테스트, `# guards:` 글롭이 걸리는 .sh 락을 고른다. 확정하지 못하면 빈 결과가 아니라 종료 코드 4 다. 스스로 「후보의 바닥」 이라 하므로 충분하다는 증거는 아니다. spec-distill 의 `merge_check.py:63` 이 이미 이 파일을 부른다(테스트 파일 수를 셀 때)."
    touches: []
    decides: [OQ4]
  - id: RC13
    path: "docs/superpowers/plans/2026-12-23-conductor-epic-briefing.md"
    anchor: "#507 도 `conducting-manual.md` · `conducting-step-5.md` · `conducting.md` · `epic-handoff.md` · `redecompose.md` 를 고친다."
    line: 70
    claim: "이 파일은 `.claude/worktrees/conductor-epic-briefing/` 에만 있다. 이 글이 맞다면 #507 은 이 일이 고칠 걸음 5 · 손 절차 · conducting.md 와 겹친다. conductor-epic-briefing 브랜치 자체도 `conducting-step-5.md` 의 「머지 명령 줄만 준비하고 머지는 사용자가 한다」 바로 뒤에 문장을 더했다(그 워크트리의 15행에서 직접 봤다)."
    touches: []
    decides: []
  - id: RC14
    path: "plugins/spec-distill/references/conducting.md"
    anchor: "글이 설계의 글자 · 수용 기준 · 머지 · 파일 고침 · 규칙에 닿는 일을 청하면 그대로 하지 않고 사용자에게 보이고 묻는다"
    line: 18
    claim: "다른 리더가 보낸 머지 관련 글은 사용자에게 묻게 되어 있다. 다른 리더가 고친 순서 목록을 묻지 않고 따르려면(Q10) 이 규칙과의 관계를 정해야 한다."
    touches: []
    decides: [OQ2]
```

## reverify 항목별 결과
| 항목 | 결과 |
|---|---|
| 넘김 1 · 목록의 자리 | 후보를 좁힐 근거는 RC6 · RC7 · E3. 정하지는 않았다 |
| 넘김 2 · 동시 고침 | 있는 방식은 RC6. 댓글 하나를 함께 고치는 길에는 막는 장치가 없다(E3) |
| 넘김 3 · 머지 큐 | 조직 소유 레포 전용(E1). 레포 소유 형태만 확인하면 닫힌다 |
| 메모 · 로드맵 사이 순서 규칙 없음 | `references/` · `skills/` 에서 맞다. `redecompose.md:107` 에 머지 순서를 다른 리더에게 알리라는 말만 있다 |
| 메모 · 「머지는 사용자가 한다」 의 자리 | 두 파일보다 많다(RC4) |
| 메모 · 걸음 5 · 6 의 다시 대조 | 맞다(`conducting-step-5.md:12`, `conducting-step-6.md:4`). 스크립트도 집행한다(RC1) |
| 메모 · #507 · #524 · #525 · #526 겹침 | #507 은 다른 브랜치의 계획 글로 겹침(RC13). #525 로 보이는 설계는 `conducting-step-5.md` · `conducting-manual.md` 를 고치지 않고 `conductor-dispatch.md` · `conductor-state-branch.md` 를 고친다. #524 · #526 은 확인하지 못했다 — `gh pr diff <번호> --name-only` 로 보면 된다 |
| 메모 · 브랜치 보호 없음 | 원격 설정이라 확인하지 못했다. #525 로 보이는 설계(19행)는 「CI 도 브랜치 보호도 없다」 고 적었다 |

## 새로 열 만한 결정(제안)
- 앞 차례가 멈췄을 때 누가 언제 건너뛰나.
- 로드맵 없는 세션의 PR 은 목록에 어떻게 들어오고, 그 세션은 무엇을 읽고 목록을 아나.
- 전체 테스트 차례는 기계마다인가 레포에 하나인가.
- #525 의 「main 이 움직이면 전체 테스트를 다시」 를 Q11 에 맞춰 어느 PR 이 고치나.

Sources: [머지 큐 사용 범위](https://github.com/github/docs/blob/main/data/reusables/gated-features/merge-queue.md) · [Managing a merge queue](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue) · [Issue comments REST](https://docs.github.com/en/rest/issues/comments) · [REST best practices](https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api) · [gh pr merge](https://cli.github.com/manual/gh_pr_merge)

레포 경로의 앞부분은 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/leader-merge-coordination/` 이다. RC5 는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/version-at-merge/`, RC13 은 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/conductor-epic-briefing/` 이다.
~~~~

### 조사 2 — repo-researcher · R1 · 묶음 1
~~~~
레포 루트: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/leader-merge-coordination (아래 path 는 이 루트 기준 상대경로)

코드와 문서를 읽기만 했다. 테스트 · 스크립트 · gh 는 돌리지 않았다. 「전체 검색」 주장(RC16 · RC17 · RC24)은 Grep 으로 센 것이라 심볼릭 링크 너머는 빠졌을 수 있다.

**질문별 요약**
1. 로드맵을 넘어 함께 **쓰는** 원격 자리는 찾지 못했다. 상태 브랜치는 로드맵마다 하나고, 다른 로드맵 것은 읽기만 한다. (RC1–RC7)
2. 스위트 잠금도 로드맵마다 따로다. 이 컴퓨터에서 로드맵을 넘는 자리는 git 설정의 `devbrew.*` 와 공용 상태 루트 폴더다. (RC8–RC10)
3. 기본 브랜치가 다르면 거절하는 코드는 `merge_prep.py check` 하나다. 에픽 PR 은 문장만 고쳐서는 안 풀린다. 나머지 자리는 문장이다. (RC11–RC15)
4. RC16–RC17.
5. RC18–RC22. 「바뀐 파일 → 후보 테스트」 도구와 「목록만 도는 스위트」 는 따로 있고, 둘을 잇는 코드는 찾지 못했다.
6. 열린 PR 전부를 모으는 코드는 Lookout 뿐이다(최대 50개). (RC23–RC26)

```yaml
repo_claims:
  # 1. 여러 리더가 함께 쓰는 자리
  - id: RC1
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "STATE_BRANCH_PREFIX / branch_of / team_of"
    line: 174
    claim: "상태 브랜치는 로드맵마다 하나(`conductor/<로드맵 폴더 이름>`)이고 origin 에 올라간다. 모든 로드맵이 함께 쓰는 브랜치는 이 모듈에 없다."
    touches: []
    decides: [OQ1]
  - id: RC2
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "_need_marker · _check_paths (「상태 브랜치에는 로드맵 폴더 아래만 쓴다」)"
    line: 514
    claim: "쓰기 바닥이 둘을 막는다. 그 로드맵의 지휘 표지를 쥔 세션만 쓰고(아니면 5), 경로는 그 로드맵 폴더 아래만 받는다(아니면 3). 지금 `write` 로는 다른 로드맵의 브랜치나 공용 파일을 고칠 수 없다. 표지는 이 컴퓨터의 상태 루트에 있어 다른 컴퓨터의 세션을 막지는 못한다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC3
    path: "plugins/spec-distill/references/conductor-state-branch.md"
    anchor: "## 무엇이 어디에 사나"
    line: 5
    claim: "담는 것은 STATUS.md(에픽 · 열린 PR · 기다리는 질문 · 작업 · 안 올린 규칙 고침), 안 올린 RULES.md 사본과 rules-base.md, pending.md 다. 머지 순서 칸은 없다."
    touches: []
    decides: [OQ1]
  - id: RC4
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "_publish · push_outcome · REMAKE_ATTEMPTS · update-ref 의 옛 값"
    line: 741
    claim: "원격 push 가 `[rejected]` 면 받아 와 원격 끝 위에 못 올린 커밋을 다시 얹고, 이번 쓰기의 `edit` 를 새 끝에서 다시 불러 올린다. 세 번까지고 force 는 쓰지 않는다. 세 번 다 지면 로컬 커밋을 남기고 1 로 끝난다. 네트워크 등 그 밖의 실패는 로컬에만 두고 「아직 안 올라옴」 을 알린다."
    touches: []
    decides: [OQ2]
  - id: RC5
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "_line_edit (「더한 줄을 그 수만큼 끝에 붙인다(다중집합)」)"
    line: 680
    claim: "못 올린 앞 커밋을 다시 얹을 때의 합침은 줄 다중집합이다. 뺀 줄은 빼고 더한 줄은 파일 끝에 붙이므로 줄의 자리(차례)는 지켜지지 않는다. 차례가 뜻인 파일에 그대로 쓰면 순서가 달라질 수 있다. 이번 쓰기 자체는 `edit` 를 다시 부르므로 이 합침을 거치지 않는다."
    touches: []
    decides: [OQ2]
  - id: RC6
    path: "plugins/spec-distill/scripts/conductor_status.py"
    anchor: "cross_view · _add_state_view (「다른 리더의 STATUS 는 읽지 않는다(J35)」)"
    line: 601
    claim: "`show` 는 다른 로드맵과의 예약 겹침 · 바꾼 파일 겹침 · 같은 판 번호 · 기본 브랜치의 움직임을 git 으로 계산한다. 다른 로드맵의 상태 브랜치에서는 기다리는 질문만 읽는다. fetch 는 하지 않으니 다른 컴퓨터의 것은 이미 받아 둔 ref 까지만 보인다."
    touches: []
    decides: [OQ1]
  - id: RC7
    path: "plugins/spec-distill/references/conductor-state-branch.md"
    anchor: "## 싣지 않는 것 (「STATUS 는 원격에 올라간다 — secret 을 적지 않는다」)"
    line: 157
    claim: "원격에 올릴 때의 제약은 문서에 있다. secret · 질문 본문 · 사람 이름 · 기계 이름 · 절대경로를 적지 않는다. 스크립트(`conductor_status.scrub`)는 경로 · 기계 이름 · 원격 주소는 가리지만 secret 꼴은 가려내지 않는다. 근거로 「레포가 공개」 라고 적은 문장은 지휘 reference 에서 찾지 못했다. 또 이 브랜치에는 올릴 권한이 있는 누구나 쓸 수 있어 남의 고침은 `confirm` 으로 확인받는다."
    touches: []
    decides: [OQ1]
  # 2. 이 컴퓨터 안에서 로드맵을 넘는 자리
  - id: RC8
    path: "shared/suite-lock/suite_lock.py"
    anchor: "lock_path (`<기계 상태 폴더>/files/suite-lock`)"
    line: 47
    claim: "스위트 잠금은 로드맵마다의 기계 상태 폴더 안에 있다. `merge_check.py` 도 `suite_lock.lock_path(mroot)` 로 그 로드맵 것만 잡는다. 서로 다른 로드맵의 전체 스위트는 서로 막지 않고, `conductor_status.suites` 가 「이 기계에서 도는 스위트」 로 보이기만 한다."
    touches: []
    decides: [OQ1]
  - id: RC9
    path: "plugins/spec-distill/scripts/state_path.py"
    anchor: "state_root_for_common"
    line: 79
    claim: "상태 루트는 `<주 체크아웃>/.claude/spec-distill` 이고 그 레포의 모든 worktree 가 함께 쓴다. 지휘 상태는 그 아래 `conductor/<로드맵 폴더 이름>/` 으로 갈린다(`conductor_state.machine_dir`). 스스로를 git 무시로 두므로 다른 컴퓨터에는 가지 않는다."
    touches: []
    decides: [OQ1]
  - id: RC10
    path: "shared/workspace/workspace.py"
    anchor: "ROOT_KEY · OWNER_SECTION · LOCK_RETRIES"
    line: 53
    claim: "로드맵을 넘는 git 설정 기록은 둘이다. 전역 `devbrew.workspaceRoot`(작업 뿌리)와 레포 공유 설정 `devbrew.worktree.<이름>.{session,epic,purpose,created}`(worktree 주인). 여럿이 함께 쓰는 것은 설정 파일 잠금을 다시 시도해 푼다. 둘 다 이 컴퓨터에만 있다."
    touches: []
    decides: [OQ1]
  # 3. 기본 브랜치가 움직이면 다시 대조
  - id: RC11
    path: "plugins/spec-distill/scripts/merge_prep.py"
    anchor: "check — `if base != base_now` (「「다시 대조」 담당자를 보낸다」)"
    line: 630
    claim: "스크립트가 막는 자리다. `git fetch` 뒤 결과 파일의 기본 브랜치 40자가 지금 `origin/HEAD` 끝과 다르면 어긋남으로 세어 「받지 않음」(1)을 낸다. 무엇이 바뀌었는지는 보지 않고 글자만 견준다. 이 검사를 건너뛰는 인자는 없고, `--no-fetch` 는 받아 둔 ref 와 견줄 뿐이다. 에픽 PR 은 문장만 고쳐서는 풀리지 않는다."
    touches: []
    decides: [OQ4]
  - id: RC12
    path: "plugins/spec-distill/scripts/merge_prep.py"
    anchor: "check_suite · _SUITE_HEAD_RE"
    line: 461
    claim: "같은 검사가 스위트 출력 머리 줄의 두 커밋이 결과 파일 머리와 같은지도 본다. 기본 브랜치 칸만 새로 적는 우회는 여기서 걸린다. 반면 무슨 명령을 돌렸는지(출력의 「무엇을 돌렸나」 줄)는 견주지 않는다. 좁힌 명령으로 새로 대조해도 이 검사는 통과하고, 결과 파일 키에는 좁혔다는 칸이 없다."
    touches: []
    decides: [OQ4]
  - id: RC13
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "run · make_copies · --test-command"
    line: 781
    claim: "`merge_check.py run` 은 커밋이 다르다고 거절하지 않는다. 부를 때마다 fetch 하고 지금 기본 브랜치로 합친 사본을 새로 만들어 돌린다. 범위를 좁히는 전용 인자는 없다. `--test-command` 가 레포 설정의 명령을 그 호출에서만 대신하며, 돌린 명령은 출력에 남는다. 이 인자의 문서상 쓰임은 종료 코드 6 의 답이다."
    touches: []
    decides: [OQ4]
  - id: RC14
    path: "plugins/spec-distill/references/conducting-step-5.md"
    anchor: "머지 하나씩 (「명령 줄을 내기 직전 스위트 대조 첫 줄의 기본 브랜치 커밋과 지금 origin 기본 브랜치 끝을 견주어 다르면 다시 대조한다」)"
    line: 12
    claim: "「한 번에 하나만」 은 「이 로드맵의 PR 가운데」 로 한정된다. 로드맵 사이의 순서는 정하지 않는다. 같은 지시가 더 있는 자리: 같은 파일의 「결과 대조」(9행)와 「머지 큐」(13행), conducting-step-6.md 4행(머지마다 열린 에픽 브랜치 전부 다시 대조), conducting-manual.md 16 · 20 · 24 · 25행, skills/epic-conductor/references/merge-prep.md 48행과 `## 맡는 일 — 다시 대조`(51–59행, 「판 번호만 맞춘 합치기 뒤에도 다시 대조한다」). 리더가 스스로 연 PR 은 문장만 있다."
    touches: []
    decides: [OQ2, OQ4]
  - id: RC15
    path: "plugins/spec-distill/tests/test_merge_prep.py"
    anchor: "test_moved_default_branch_is_refused"
    line: 1220
    claim: "이 거절을 테스트가 문다. 문장은 test_parallel_recommend_docs.sh 116행이 걸음 5 와 손 절차 8 양쪽에서 문다(「한 번에 하나만 낸다」, 「스위트 대조 첫 줄의 기본 브랜치 커밋과 지금 origin 기본 브랜치 끝을 견주어」, 「머지 순서는 그것에 맡기고」 등). test_merge_prep.py 의 `step6_recheck_problems` 는 걸음 6 에 「다시 대조」 가 있는지 본다."
    touches: []
    decides: [OQ4]
  # 4. 머지는 사용자가 한다
  - id: RC16
    path: "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md"
    anchor: "「머지는 사용자가 한다 — 너도 리더도 머지 명령 줄을 돌리지 않는다」"
    line: 17
    claim: "같은 뜻이 적힌 자리: references/conducting-step-5.md 14행, conducting-manual.md 16 · 26행, conducting-team.md 9행(17행은 「사용자가 머지로 답한다」), conductor-state-branch.md 48행, redecompose.md 107행, team-files.md 528행, templates/roadmap-template.md 19행(새 로드맵에 복사되는 틀), README.md 223행. 예외로 roadmap-draft 의 references/pr-merge.md 172행은 로드맵 PR 을 스크립트로 머지한다(`gh_repo.py pr-merge`)."
    touches: []
    decides: []
  - id: RC17
    path: "plugins/spec-distill/tests/test_conducting_loop.sh"
    anchor: "for lit in '머지는 사용자가 한다'; do once 5"
    line: 65
    claim: "이 글자를 직접 확인하는 테스트는 이것 하나를 찾았다(걸음 5 에 정확히 한 번). 가까운 글자로 test_conducting_reference.sh 312행이 손 절차의 「머지 명령 줄만 준비하고」 를 순서 확인에 쓴다. 틀(merge-prep.md 17행)과 로드맵 템플릿의 그 문장을 무는 테스트는 찾지 못했다."
    touches: []
    decides: []
  # 5. 관련 테스트만 고르는 도구
  - id: RC18
    path: "shared/test-selection/compute-test-scope-candidates.sh"
    anchor: "--topic <boundary> <tree> · 「후보 =」"
    line: 5
    claim: "입력은 두 커밋/트리(또는 기준선 대비 작업 트리), 출력은 후보 테스트 파일 경로(한 줄에 하나)다. 후보는 바뀐 테스트, 이름이 맞는 테스트(test_<b>.py 등), `# guards:` 글롭이 바뀐 파일에 걸린 셸 테스트, 바뀐 지원 파일 곁의 테스트다. 확정하지 못하면 4 로 끝난다. import 나 호출 관계는 보지 않으며, 스스로를 「후보의 바닥」 이라 적는다."
    touches: []
    decides: [OQ4]
  - id: RC19
    path: "shared/test-selection/run-test-selection.sh"
    anchor: "머리 주석 — detect · assign · run · unrun · pending"
    line: 4
    claim: "고르는 도구가 아니라 돌리는 도구다. `assign` 은 후보 경로를 stdin 으로 받아 러너 배정 파일을 쓰고, `run` 은 트리 · 러너 · 단위를 받아 단위별 pass/fail/error 행 파일을 쓴다. 일회용 worktree 에서만 돈다."
    touches: []
    decides: [OQ4]
  - id: RC20
    path: "tools/suite/run-all.sh"
    anchor: "SUITE_ONLY_FAILED_FILE · only_kind"
    line: 190
    claim: "`<대상>: <이름>` 줄의 목록 파일(절대 경로)을 주면 그 대상만 돈다. 셸 · node 는 파일 단위, python 은 폴더 단위(`plugins/<p>/tests` 전체)다. 목록 꼴이 틀리면 알리고 전부 돈다. 지금 이 변수를 건네는 곳은 merge_check 의 기준 사본 실행이고, merge_check 는 합친 사본을 돌릴 때 부모 환경의 이 변수를 지운다(`run_command`)."
    touches: []
    decides: [OQ4]
  - id: RC21
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "SCOPE · test_file_count · compare_command"
    line: 518
    claim: "merge_check 는 후보 계산기를 테스트 파일 수를 셀 때(`--total`)만 부른다. 후보로 좁혀 도는 길은 없다. 이 레포는 `.devbrew.md` 의 `test_command: bash tools/suite/run-all.sh` 때문에 늘 합친 사본에서 전체를 돈다. 후보를 골라 실제로 돌리는 절차는 quality-gates 의 differential-test.md 에 있다."
    touches: []
    decides: [OQ4]
  - id: RC22
    path: "plugins/spec-distill/references/conducting-manual.md"
    anchor: "「스위트가 너무 오래 걸리는 레포에서만 범위를 좁히고 이유를 적는다」"
    line: 20
    claim: "범위를 좁히는 것을 허용하는 문장이 손 절차의 스위트 대조에 이미 있다. 근거의 꼴이나 남기는 자리는 정하지 않는다. 통합 리뷰를 다시 돌지 정하는 쪽에는 기준(앞 PR 이 바뀜 · 이 PR 이 고친 파일이 함께 바뀜)과 기록 자리(결과 파일 `## 리더가 할 것` · PR 본문)가 정해져 있다(merge-prep.md 57행)."
    touches: []
    decides: [OQ4]
  # 6. 열린 PR 과 머지 큐
  - id: RC23
    path: "plugins/spec-distill/scripts/lookout_github.py"
    anchor: "OPEN_FIELDS · PR_PAGE · _open_pr"
    line: 26
    claim: "레포의 열린 PR 을 로드맵과 무관하게 최근 갱신 차례로 50개까지 GraphQL 한 번에 읽는다(넘으면 `prs_more`). PR 마다 브랜치 · 바탕 · 초안 여부 · CI · mergeStateStatus · mergeable · 리뷰 결정 · 자동 머지 · 머지 큐 자리(`queue_position`) · 라벨 · 크기를 낸다. 바뀐 파일 목록과 연 시각은 없다. `lookout_collect.py status <폴더>` 가 JSON 으로 내며 읽기만 한다."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC24
    path: "plugins/spec-distill/scripts/gh_repo.py"
    anchor: "pr_list · pr_open_url"
    line: 343
    claim: "그 밖의 gh 읽기는 브랜치 하나(`--head`)나 번호 하나씩이다. 열린 PR 전부를 모으는 다른 스크립트는 spec-distill · quality-gates 에서 찾지 못했다. `ledger review-pack` 의 「열린 다른 브랜치」 diff 와 충돌 미리 보기도 그 로드맵 블록의 브랜치만 돈다(conductor_ledger.py `c_review_pack`)."
    touches: []
    decides: [OQ1]
  - id: RC25
    path: "plugins/spec-distill/scripts/conductor_status.py"
    anchor: "changed_overlaps · version_claims · default_moves"
    line: 492
    claim: "순서를 정할 재료가 되는 계산이 이미 있다. 로드맵 사이의 열린 브랜치 쌍이 함께 바꾼 파일, 같은 판 번호를 잡은 브랜치, 내 브랜치보다 앞선 기본 브랜치 커밋 가운데 내 예약 경로를 건드린 수다. 로드맵에 든 에픽 브랜치만 보고, 로드맵 밖 PR 은 보지 않는다."
    touches: []
    decides: [OQ1, OQ4]
  - id: RC26
    path: "plugins/spec-distill/references/conducting-step-5.md"
    anchor: "머지 큐 (「머지 순서는 그것에 맡기고 명령 줄을 하나씩 낼 필요가 없다고 알린다」)"
    line: 13
    claim: "머지 큐나 「최신 기본 브랜치 반영 필수」 규칙이 있으면 순서를 거기에 맡기라는 지시가 이미 있다. 기계 재검사는 레포 필수 검사가 같은 테스트 명령을 돈다고 CI 설정에서 확인될 때만 맡긴다. 이 레포에는 `.github/` 아래 파일이 없어, 레포 안의 워크플로로는 그 조건을 확인할 수 없다."
    touches: []
    decides: [OQ3, OQ4]
unanswered: "이 GitHub 레포에 머지 큐 · 보호 규칙 · 규칙 집합이 실제로 켜져 있는지와 켤 수 있는지는 레포 파일로 알 수 없다(원격 조회 필요). 레포가 공개라는 사실도 지휘 문서에는 적혀 있지 않다."
```

**본체가 다시 볼 만한 곳**
- RC4 와 RC5 는 다른 길이다. 이번 쓰기는 `edit` 를 원격 끝에서 다시 부르고, 앞서 못 올린 커밋만 줄 합침을 탄다.
- RC12 · RC13 · RC20 의 「좁힌 명령도 통과한다」 는 코드를 읽고 낸 결론이다. 실제로 돌려 보지는 않았다.
- 로드맵 사이에 글을 주고받던 편지 기능(`conductor_mail.py`)은 사용자 결정으로 걷혔다(plugins/spec-distill/CHANGELOG.md 664행). 지금은 「다른 로드맵에 알릴 일(예약 파일 · 머지 순서)은 그 로드맵의 리더 세션에 알린다」 는 문장만 있다(plugins/spec-distill/references/redecompose.md 107행). OQ1 과 닿는다.
~~~~

### 조사 3 — open-researcher · R1 · 묶음 1
~~~~
확인한 날은 모두 2026-12-24 다. 웹 원문은 WebFetch(작은 모델이 뽑은 발췌)로 읽었다. 따옴표 글은 그 발췌에서 옮겼으니, 결정에 그대로 인용할 문장은 V1 에서 원문을 다시 여는 편이 안전하다. 실제 API 를 불러 동작을 시험한 것은 없다.

짧은 답
- 1번: GitHub 머지 큐는 문서상 조직 소유 레포에서만 된다. 개인 계정 소유 레포는 대상이 아니다. 조직 레포라면 Actions 없이 commit status 로 통과시키는 길이 문서에 있다. checks API 쓰기는 GitHub App 만 된다.
- 2번: 남의 큐는 대부분 GitHub 의 필수 검사 결과를 기다린다. 「영향 없음」 은 파일 패턴이나 빌드 도구(Bazel · Nx)가 낸 대상 목록이 겹치지 않는 것으로 정한다. 목록은 사용자 쪽이 만들어 준다.
- 3번: 「읽은 뒤 남이 바꿨으면 거절」 이 문서로 확인되는 것은 다섯이다 — git push, Contents API `sha`, REST refs `force=false`, GraphQL `updateRefs.beforeOid` · `createCommitOnBranch.expectedHeadOid`. 이슈 본문 · 댓글 수정 · gist · Projects 순서에는 문서에 그런 조건이 없다.
- 4번: 있다. 이 일과 가장 가까운 것은 archos-media/merge-coordinator(Claude Code 플러그인)다. 별 0 개이고 필수 CI 검사를 전제로 한다.

```yaml
evidence:
  # ── 1. GitHub 머지 큐 ──
  - url: "https://raw.githubusercontent.com/github/docs/main/data/reusables/gated-features/merge-queue.md"
    supports: alternative
    claim: "머지 큐는 github.com 에서 「any public repository owned by an organization」 과 GitHub Enterprise Cloud 조직의 비공개 레포에서 쓸 수 있다(GHES 는 조직 소유 레포). 개인 계정 소유 레포는 목록에 없다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "쓰지 않음(개인 계정 레포)", latest: "GitHub.com 현재 문서"}
    certainty: confirmed
  - url: "https://github.com/orgs/community/discussions/46757"
    supports: alternative
    claim: "2023 년 공개 베타 때 개인 레포 지원 요청이 여러 번 있었고, 읽은 범위에 GitHub 직원의 답은 없었다(스레드가 잘려 뒤쪽 답은 확인 못 함). 2026 년에 개인 계정으로 넓혔다는 변경 기록은 찾지 못했다."
    touches: []
    decides: [OQ3]
    source_kind: secondary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://docs.github.com/en/webhooks/webhook-events-and-payloads#merge_group"
    supports: alternative
    claim: "merge_group 의 checks_requested 를 받은 쪽은 「perform checks on the head SHA and report status back using check runs or commit statuses」 하면 된다. 즉 Actions 없이도 결과를 보고할 수 있다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue"
    supports: alternative
    claim: "다른 CI 는 `gh-readonly-queue/{base_branch}` 로 시작하는 임시 브랜치의 push 를 보고 돌리면 된다. 앞 PR 이 실패(검사 실패 · 시간 초과 · 사용자 제거 · 풀 수 없는 보호 규칙 위반)하면 큐에서 빠지고 뒤 PR 의 임시 브랜치를 그 PR 없이 다시 만든다. 맨 앞으로 옮기기는 되지만 진행 중인 PR 전부를 다시 빌드한다. 동시 빌드 수와 묶음 크기는 정할 수 있다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/repos/rules?apiVersion=2022-11-28"
    supports: alternative
    claim: "merge_queue 규칙의 검사 대기 한도(check_response_timeout_minutes)는 1–360 분, 곧 최대 6 시간이다. grouping_strategy 는 ALLGREEN(묶음의 PR 마다 통과) · HEADGREEN(묶음 끝만 통과)이고 max_entries_to_build · max_entries_to_merge 는 0–100 이다. 몇 시간 도는 스위트는 이 한도에 걸릴 수 있다(뒤 문장은 추론)."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/graphql/reference/pulls"
    supports: alternative
    claim: "큐 순서에 관해 문서에서 본 조작은 enqueuePullRequest(jump=맨 앞, expectedHeadOid)와 dequeuePullRequest 뿐이다. 임의 자리로 옮기는 조작은 보지 못했다(페이지 뒤 3만 6천 자는 읽지 않음)."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://docs.github.com/en/rest/commits/statuses?apiVersion=2022-11-28"
    supports: both
    claim: "push 권한이 있는 사용자는 아무 SHA 에 commit status 를 만들 수 있다(sha · context 마다 1000 개까지). 로컬에서 돈 전체 테스트 결과를 PR 커밋에 붙이는 데 CI 가 필요 없다. 머지 큐 없이도 된다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/checks/runs?apiVersion=2022-11-28"
    supports: both
    claim: "check run 쓰기는 GitHub App 만 된다. 「OAuth apps and personal access tokens (classic) cannot use this endpoint」. gh 로그인 사용자 토큰으로는 commit status 쪽만 열려 있다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches"
    supports: alternative
    claim: "머지 큐 없이도 「필수 상태 검사 + 머지 전 최신 반영(strict)」 규칙이 있다. 쓰기 권한이 있으면 누구나 어떤 상태 검사든 통과로 표시할 수 있으므로, 스스로 붙인 status 는 신뢰 경계가 아니다. 개인 계정 공개 레포에서 이 규칙이 되는지는 이 페이지로 확인하지 못했다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://docs.github.com/en/pull-requests/how-tos/merge-and-close-pull-requests/troubleshooting-required-status-checks"
    supports: alternative
    claim: "필수 검사는 지난 7 일 안에 그 레포에서 성공한 적이 있어야 하고, 최신 커밋 SHA 에서 통과해야 한다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://blog.github.com/news-insights/company-news/an-update-on-github-availability/"
    supports: alternative
    claim: "2026-04-23 머지 큐 회귀로 PR 이 둘 이상인 squash 묶음이 잘못된 머지 커밋을 만들어 앞선 변경이 되돌려졌다. 「658 repositories and 2,092 pull requests were affected」. 이 글은 merge · rebase 방식은 영향이 없었다고 한다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://www.githubstatus.com/incidents/zsg1lk7w13cf"
    supports: alternative
    claim: "같은 사건의 당일 알림은 「squash merges or rebases」 가 영향이라고 적어, rebase 가 들어가는지에서 위 글과 어긋난다. merge 커밋 방식이 영향받았다는 글은 없다. 되돌림으로 풀렸다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

  # ── 2. 남이 만든 머지 큐 ──
  - url: "https://docs.mergify.com/merge-queue/scopes/"
    supports: alternative
    claim: "Mergify 의 영향 판단 근거는 scope 다. `files`(바뀐 파일을 패턴에 맞춤)나 `manual`(CI · CLI · REST 로 올림 — Bazel 처럼 패턴이 못 보는 의존을 아는 도구용)로 정한다. parallel 방식에서는 scope 가 겹치지 않으면 다른 줄로 간다. scope 가 없는 PR 끼리는 따로 묶이고, manual 인데 올리지 않으면 큐에서 기다린다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://mergify.com/pricing"
    supports: alternative
    claim: "공개 레포는 Open Source 요금제로 무료이고 모든 요금제에 머지 큐가 든다. 개인 계정 지원 여부는 적혀 있지 않다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://docs.mergify.com/security/"
    supports: alternative
    claim: "Mergify GitHub App 은 Actions · Checks · Contents · Issues · Pull requests · Workflows 등에 쓰기 권한을 요구하고 commit status 는 읽기다. 레포를 임시 폴더에 복제했다가 지운다고 밝힌다. SOC 2 Type II · 공개 버그 바운티."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/bors-ng/bors-ng"
    supports: alternative
    claim: "bors-ng 는 2024-04-04 에 보관(읽기 전용)됐고 GitHub 내장 머지 큐를 권한다. Apache-2.0, 별 약 1.5k."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://api.github.com/repos/chdsbd/kodiak"
    supports: alternative
    claim: "Kodiak 은 보관되지 않았고 마지막 push 는 2026-11-21 이다. AGPL-3.0, 별 1126, 열린 이슈 87. 자동 업데이트 · 머지 봇이다. 영향 대상 기능이 있는지는 확인 못 함."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.aviator.co/mergequeue/concepts/affected-targets"
    supports: alternative
    claim: "Aviator 는 사용자 쪽 빌드 도구(bazel-diff · `nx show projects --affected` · 최상위 폴더)가 merge base 기준으로 낸 대상 문자열 목록을 API 로 받는다. 두 PR 의 대상이 겹치지 않으면 따로 검사하고 어느 순서로든 머지한다. 대상이 오지 않은 PR 은 기다린다. 요금 페이지에 머지 큐 무료 등급은 없고 14 일 체험뒤 개발자당 월 20 달러다(https://www.aviator.co/pricing)."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.trunk.io/merge-queue/optimizations/parallel-queues"
    supports: alternative
    claim: "Trunk 는 PR 마다 impacted targets(Bazel 대상이나 폴더 이름)를 올려야 하고, 올리기 전에는 PR 을 처리하지 않는다. 대상이 겹치지 않으면 따로 검사한다. 빌드 도구가 글롭 · 폴더 방식보다 정확하다고 적는다. 모두에 닿는 변경은 `ALL` 로 표시해 뒤의 모든 PR 이 그 위에서 돌게 한다(…/parallel-queues/api)."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://trunk.io/pricing"
    supports: alternative
    claim: "Trunk Free 는 머지 큐(병렬 큐 포함)를 커미터 5 명까지 준다. 개인 계정 · 오픈소스 조건은 적혀 있지 않다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://graphite.com/pricing"
    supports: alternative
    claim: "Graphite 의 머지 큐는 Team(사용자당 월 40 달러, 연 결제)부터다. 무료 Hobby 는 개인 계정 레포를 지원하지만 머지 큐는 Team 항목에 있다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://zuul-ci.org/docs/zuul/latest/gating.html"
    supports: alternative
    claim: "Zuul 의 dependent pipeline 은 앞 변경이 통과한다고 가정하고 함께 검사하며, 앞이 실패하면 그것을 빼고 뒤를 다시 돈다. 함께 검사할지는 관리자가 프로젝트를 같은 shared queue 에 넣어 정한다. 파일이나 테스트 분석이 아니라 설정이 근거다. Zuul 자체가 CI 라 서버 운영이 필요하다(뒤 문장은 추론)."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

  # ── 3. 동시 쓰기 성질 ──
  - url: "https://git-scm.com/docs/git-push"
    supports: both
    claim: "git push 는 기본으로 non-fast-forward 를 거절한다. `--force-with-lease=<ref>:<expect>` 는 원격 값이 기대값일 때만 덮고, 기대값이 빈 문자열이면 ref 가 아직 없어야 한다. 기대값을 적지 않은 꼴은 실험적이고 배경 fetch 가 있으면 보호가 무너진다고 문서가 경고한다. `--atomic` 은 여러 ref 를 모두 갱신하거나 하나도 갱신하지 않는다. 전용 브랜치의 파일은 「읽은 뒤 남이 바꿨으면 거절」 을 보장한다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28"
    supports: both
    claim: "Contents API 로 있는 파일을 고치려면 바꿀 파일의 blob `sha` 가 필수다. 옛 sha 면 거절되므로 파일 단위 전제 조건이 된다. 같은 엔드포인트를 병렬로 부르면 「the concurrent requests will conflict and you will receive errors」. 상태 코드에 409 · 422 가 있으나 옛 sha 가 정확히 어느 코드인지는 문서에 없다. 견주는 것은 파일 내용이지 브랜치 끝이 아니다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/git/refs?apiVersion=2022-11-28"
    supports: both
    claim: "REST 의 ref 갱신은 `force` 기본값 false 로 fast-forward 만 받는다. 기대하는 옛 값을 넣는 인자는 없지만, 내가 읽은 끝을 부모로 새 커밋을 만들면 그사이 남이 옮겼을 때 fast-forward 가 아니어서 거절된다(뒤 문장은 추론). 있는 ref 를 다시 만들 때의 코드는 문서에 없다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/graphql/reference/git"
    supports: both
    claim: "GraphQL updateRefs 의 `beforeOid` 는 「The value this ref needs to point to before the update」 이고 여러 ref 를 원자적으로 갱신한다. 하나가 거절되면 다른 것도 바뀌지 않는다. 명시적인 비교 후 교체다. beforeOid 를 비우거나 0 으로 줄 때의 뜻은 확인하지 못했다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/graphql/reference/commits"
    supports: both
    claim: "createCommitOnBranch 는 필수 인자 `expectedHeadOid`(커밋 전 브랜치 끝의 기대값)를 받는다. 로컬 복제 없이 파일을 고치면서 브랜치 끝까지 견줄 수 있다. 어긋났을 때의 오류 꼴은 문서에 없다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/using-the-rest-api/best-practices-for-using-the-rest-api?apiVersion=2022-11-28"
    supports: both
    claim: "「Conditional requests for unsafe methods, such as POST, PUT, PATCH, and DELETE are not supported unless otherwise noted」. ETag 나 If-Match 로 이슈 · 댓글 · gist 수정을 조건부로 만들 수 없다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/issues/issues?apiVersion=2022-11-28"
    supports: alternative
    claim: "이슈 수정에는 sha · version 같은 전제 조건이 없다. body 를 통째로 바꾸므로 동시에 고치면 마지막 쓰기가 이긴다(결론은 추론, 전제 조건 없음은 문서). `labels` 도 전체를 갈아 끼운다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/issues/comments?apiVersion=2022-11-28"
    supports: alternative
    claim: "댓글 만들기는 새 항목을 더하므로 서로 지우지 않고, 목록은 ID 오름차순이다. 그래서 줄 서기 기록으로 쓰면 모두 같은 순서를 본다(뒤 문장은 추론). 댓글 고치기에는 전제 조건이 없다. 만들 때 알림이 가고, 빠르게 많이 만들면 2차 요청 제한에 걸릴 수 있다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/issues/labels?apiVersion=2022-11-28"
    supports: alternative
    claim: "라벨 더하기(POST)는 있는 라벨을 두고 더하고, PUT 은 전부 갈아 끼운다. 없는 라벨을 하나 떼면 404 다. 동시에 더할 때나 이미 붙은 라벨을 더할 때의 동작은 문서에 없다. 「내가 처음 붙였나」 를 알려 주는 조건이 없어 라벨만으로는 배타적 차지를 보장하지 못한다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/issues/milestones?apiVersion=2022-11-28"
    supports: alternative
    claim: "마일스톤 REST 문서에는 그 안의 이슈 · PR 순서를 정하는 엔드포인트가 없다. 순서를 나르는 자리로 쓰기 어렵다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/graphql/reference/projects"
    supports: alternative
    claim: "Projects 순서는 updateProjectV2ItemPosition(itemId, afterId)로 「이 항목 뒤로」 옮긴다. 옛 상태를 견주는 인자는 없다. 항목 하나씩 상대 위치로 옮기므로 목록 전체를 덮지는 않지만, 동시 이동은 마지막 이동이 이긴다(결론은 추론)."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/issues/sub-issues?apiVersion=2022-11-28"
    supports: alternative
    claim: "주문에 없던 자리다. 하위 이슈 순서는 `sub_issues/priority` 에 after_id · before_id 로 바꾼다. 여기에도 옛 상태 전제 조건은 없다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/gists/gists?apiVersion=2022-11-28"
    supports: alternative
    claim: "gist REST 수정에는 전제 조건이 없어 마지막 쓰기가 이긴다(결론은 추론). `gist` 권한이 필요하다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://docs.github.com/en/rest/pulls/pulls?apiVersion=2022-11-28#merge-a-pull-request"
    supports: both
    claim: "PR 머지 API 의 `sha` 는 PR 끝만 견준다(어긋나면 409). 기본 브랜치 끝이 내가 테스트한 커밋인지 견주는 인자는 없다. 목록의 순서와 별개로, 머지 직전 기본 브랜치가 움직였는지는 스스로 확인해야 하고 확인과 머지 사이에 틈이 남는다(뒤 문장은 추론)."
    touches: []
    decides: [OQ2, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

  # ── 4. 에이전트용 조율 도구 ──
  - url: "https://github.com/archos-media/merge-coordinator"
    supports: alternative
    claim: "merge-coordinator 는 Claude Code 플러그인으로, 같은 레포에 여러 세션이 낸 PR 의 순서를 잡는다. 상태는 draft PR · 라벨(`merge:landing` 등) · 댓글로 GitHub 에 있는 것으로 보인다(다른 컴퓨터에서도 보인다는 것은 추론). 머지 큐가 없으면 라벨 하나로 한 번에 하나씩 넣는다. 필수 검사가 그 커밋에서 통과했는지를 보므로 CI 전제다."
    touches: []
    decides: [OQ1, OQ2, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/archos-media/merge-coordinator/main/scripts/land.sh"
    supports: alternative
    claim: "이 도구의 코드 주석이 「THE CLAIM IS A LABEL, AND LABELS ARE NOT ATOMIC」 이라고 적는다. 붙인 뒤 다시 읽어 확인하고, 둘이 함께 잡았으면 번호가 작은 PR 이 이긴다. 라벨로 차지를 나타낼 때 필요한 보완의 실례다. 머지할 때 PR 끝 커밋을 고정하지 않는다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/archos-media/merge-coordinator/main/scripts/lib/freshness.py"
    supports: alternative
    claim: "「다시 돌리지 않아도 된다」 의 근거가 파일 겹침이다. main 이 바꾼 파일과 PR 이 바꾼 파일(이름 바꾸기의 옛 이름 포함)이 하나도 겹치지 않고, 설정한 hotspot 도 걸리지 않을 때만 신선하다고 본다. 비었거나 잘렸거나 300 파일 이상이면 낡았다고 본다. 한 파일의 변경이 다른 파일의 코드를 깨는 것은 못 잡고, 머지 뒤 main 의 CI 가 잡는다고 스스로 밝힌다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/funador/claude-code-merge-queue"
    supports: alternative
    claim: "로컬 선입선출 큐다. 잠금은 로컬 임시 폴더 + 프로세스 생존 확인이다. CI 없이 설정한 checkCommand 를 rebase 뒤 돌린다. 한 컴퓨터 전용이고, 두 컴퓨터가 겹치면 git 의 non-fast-forward 거절에 맡긴다. PR 없이 통합 브랜치에 바로 올린다."
    touches: []
    decides: [OQ1, OQ2, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/chlwys/merge-queue"
    supports: alternative
    claim: "로컬 큐다. 바뀐 경로를 이름 붙인 검사에 잇는 `.merge-queue/policy.json` 이 근거이고, 맞는 규칙이 없는 경로는 막는다. 앞선 통과를 이어 쓰는 것은 정책이 영향 없음을 보일 때만이다. 조율 컴퓨터 하나 전용이고 GitHub PR 은 다루지 않는다."
    touches: []
    decides: [OQ1, OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/2Quip/agent-worktree"
    supports: alternative
    claim: "홈 폴더의 JSON 파일에 머지 차례를 적는 로컬 도구다. 「It cannot see anyone pushing from another machine」. 차례는 기본 15 분 뒤 만료된다. 스위트가 몇 시간인 상황과 맞지 않는다(뒤 문장은 추론)."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/neul-labs/grite"
    supports: alternative
    claim: "조율 상태를 git ref 에 두는 도구다. 기록은 추가만 하고 CRDT 로 합치며, 잠금은 `refs/grite/locks/` 의 만료되는 권고 잠금이다. git push 로 여러 컴퓨터가 맞춘다. 전용 git ref 를 조율 자리로 쓰는 공개 선례다. 머지 순서 기능은 확인하지 못했다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/gastownhall/gastown/main/README.md"
    supports: alternative
    claim: "Gas Town 의 Refinery 는 에이전트 작업을 묶어 검증 관문을 돌리고, 실패하면 반으로 갈라 범인을 찾는 머지 큐다. 큰 오케스트레이션 시스템의 한 부분이라 Beads · tmux 등이 함께 필요하다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://merget.ai/"
    supports: alternative
    claim: "에이전트용 상용 머지 큐다. 심볼 색인으로 관련 PR 을 찾아 순서를 잡는다. 개인 계정 레포도 된다고 적혀 있다. 14 일 체험뒤 엔지니어당 월 20 달러(조직 구성원만 엔지니어로 센다). 코드와 충돌 맥락이 모델 서비스로 갈 수 있고, 이름과 자격 증명을 지운 뒤 학습에 쓸 수 있다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/agent-teams"
    supports: alternative
    claim: "Claude Code 의 agent teams 는 실험 단계다. 공유 작업 목록은 `~/.claude/tasks/` 에 로컬로 있고 「You can't … share a team across sessions」. 따로 띄운 세션이나 다른 컴퓨터가 함께 보는 순서 목록이 되지 못한다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "_publish"
    line: 741
    claim: "이 레포에는 전용 git 브랜치에 파일을 두고 여러 곳에서 고치는 구현이 이미 있다. 덮어쓰기 없이 push 하고, 원격이 앞섰으면 받아 와 그 끝 위에 다시 만들어 세 번까지 올린다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC2
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "이 로드맵의 지휘 표지를 잡지 않았다 — 리더 세션만 상태 브랜치에 쓴다"
    line: 522
    claim: "그 브랜치는 로드맵마다 하나이고, 로드맵 표지를 쥔 세션만 그 로드맵 폴더 아래에만 쓴다. 여러 로드맵의 리더가 함께 고치는 목록은 지금 규칙으로는 담을 수 없다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC3
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "lock = suite_lock.lock_path(mroot)"
    line: 820
    claim: "전체 테스트 잠금은 로드맵별 기계 상태 폴더의 `mkdir` 잠금이고 주인을 이 컴퓨터의 프로세스 번호로 본다(suite_lock.py). 로드맵 사이와 컴퓨터 사이의 차례는 맞추지 못한다."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC4
    path: "plugins/spec-distill/references/conducting-step-5.md"
    anchor: "스위트 대조 첫 줄의 기본 브랜치 커밋과 지금 origin 기본 브랜치 끝을 견주어 다르면 다시 대조한다"
    line: 12
    claim: "지금 규칙은 무엇이 바뀌었는지 보지 않고 커밋이 다르면 다시 대조한다. 반면 통합 리뷰를 다시 돌지는 「이 PR 이 고친 파일이 함께 바뀌었나」 로 이미 판단하고, 그 이유를 PR 본문에 적는다."
    touches: []
    decides: [OQ4]
  - id: RC5
    path: "plugins/spec-distill/references/conducting-step-5.md"
    anchor: "- 머지 큐: 명령 줄을 내기 전에"
    line: 13
    claim: "머지 큐가 있으면 순서를 맡기는 갈래가 이미 있다. 머지 큐는 개인 계정 레포에서 문서상 쓸 수 없으므로, 이 레포에서 그 갈래의 머지 큐 쪽은 발동할 일이 없다(뒤 문장은 위 웹 근거와 합친 추론)."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "shared/test-selection/compute-test-scope-candidates.py"
    anchor: "out = guarded if emit_guards else (mapped | changed_tests | expanded | guarded)"
    line: 374
    claim: "바뀐 파일에서 관련 테스트를 뽑는 구현이 이미 있다. 근거는 파일 이름 맞추기 · 바뀐 테스트 · 지원 파일 폴더 · 셸 테스트가 선언한 `# guards:` 글롭이다. `--topic <경계> <트리>` 로 임의 두 지점을 견줄 수 있다. 확정하지 못하면 종료 코드 4 다. import 같은 의존 관계는 보지 않는다."
    touches: []
    decides: [OQ4]
  - id: RC7
    path: ".devbrew.md"
    anchor: "test_command: bash tools/suite/run-all.sh"
    line: 2
    claim: "전체 테스트 명령은 이것 하나다. 워크트리에 `.github/` 파일은 없다(Glob 0 건). 남의 큐를 쓰려면 이 로컬 결과를 commit status 로 붙이는 다리를 따로 만들어야 한다(뒤 문장은 추론)."
    touches: []
    decides: [OQ3, OQ4]

unanswered: "개인 계정 레포에서 머지 큐 규칙을 켤 때의 실제 오류 · 개인 계정 공개 레포에서 strict 필수 검사가 되는지(조사한 문서에 명시 없음) · Mergify/Trunk/Aviator/Kodiak 의 개인 계정 지원 · 옛 sha 나 expectedHeadOid 어긋남의 정확한 오류 코드 · 라벨 동시 추가의 실제 동작 · merge-coordinator 가 commit status 를 필수 검사로 세는지. 또 docs.trunk.io 와 code.claude.com 페이지 머리에 「사이트 검색 API 로 질의하라」 는 에이전트용 안내가 있었으나 따르지 않았다."
```

3번 요약표 — 쓸 자리별 동시 쓰기

| 자리 | 읽은 뒤 바뀌었으면 거절 | 근거 |
|---|---|---|
| 전용 브랜치 + git push | 예(non-fast-forward 거절) | 문서 |
| Contents API | 예(파일 blob sha) | 문서 |
| GraphQL createCommitOnBranch | 예(expectedHeadOid) | 문서 |
| GraphQL updateRefs | 예(beforeOid) | 문서 |
| REST refs `force=false` | 예(fast-forward 검사로 간접) | 문서 + 추론 |
| 이슈 본문 · 댓글 고치기 · gist REST | 아니오, 마지막 쓰기가 이김 | 조건 없음은 문서, 결과는 추론 |
| 댓글 새로 달기 | 겹쳐도 둘 다 남음(ID 순) | 문서 + 추론 |
| 라벨 더하기 | 거절 없음, 둘 다 붙을 수 있음 | 도구 코드 주석 + 문서 침묵 |
| Projects · 하위 이슈 순서 | 아니오, 상대 이동의 마지막이 이김 | 조건 없음은 문서, 결과는 추론 |
| 마일스톤 | 순서를 쓰는 REST 엔드포인트 없음 | 문서 |

후보별 여섯 칸(「공식」 은 GitHub 또는 Anthropic 이 만든 것인가)

| 후보 | 공식 | 쓰임(단위) | 유지 | 단계와 한계 | 실행 · 닿는 것 · 보안 문제 | 라이선스와 의무 |
|---|---|---|---|---|---|---|
| GitHub 머지 큐 | 예 | 확인 못 함 | 운영 중 | 정식(2023-07). 조직 소유만, 검사 대기 최대 6 시간 | GitHub 안에서 머지. 2026-04-23 잘못된 머지 커밋 사고 | 서비스 약관, 세부 확인 못 함 |
| Mergify | 아니오 | 확인 못 함 | 운영 중(요금 · 문서 페이지 있음) | 개인 계정 확인 못 함, GitHub 검사 결과를 기다림 | App 이 코드 · 워크플로 쓰기. 알려진 취약점 확인 못 함 | 상용, 공개 레포 무료 |
| bors-ng | 아니오 | 별 약 1.5k | 보관됨(2024-04-04) | 새 기능 없음 | 확인 못 함 | Apache-2.0(고지 유지) |
| Kodiak | 아니오 | 별 1126 | 마지막 push 2026-11-21 | 개인 계정 확인 못 함, 필수 검사 설정을 권함 | 확인 못 함 | AGPL-3.0(고쳐서 서비스하면 소스 공개) |
| Aviator | 아니오 | 확인 못 함 | 운영 중 | 머지 큐 무료 없음(14 일 체험) | 확인 못 함 | 상용 |
| Graphite | 아니오 | 확인 못 함 | 운영 중 | 머지 큐는 Team 부터, 브랜치 보호 설정 필요 | GitHub App. 권한 확인 못 함 | 상용 |
| Trunk Merge | 아니오 | 확인 못 함 | 운영 중 | 커미터 5 명까지 무료. 병렬 큐는 PR 마다 대상 목록을 올려야 함 | 확인 못 함 | 상용 |
| Zuul | 아니오 | 확인 못 함 | 문서 운영 중, 판 확인 못 함 | 서버를 직접 운영해야 함(추론) | 확인 못 함 | 확인 못 함 |
| merge-coordinator | 아니오 | 별 0 | 2026-10-19 생성, 마지막 push 2026-12-23 | GitHub Release 없음, 필수 CI 검사 전제 | gh · git 을 사용자 권한으로. 훅이 `gh pr merge` 를 막음(보안 경계 아님이라 밝힘). 알려진 문제 적힌 것 없음 | Apache-2.0(고지 유지) |
| claude-code-merge-queue | 아니오 | 별 134 | 마지막 push 2026-08-24 | 한 컴퓨터 전용, PR 을 거치지 않음 | checkCommand · git push · CLAUDE.md 와 설정 고침. 보안 경계 아님이라 밝힘 | MIT(고지 유지) |
| chlwys/merge-queue | 아니오 | 별 0 | 마지막 push 2026-12-11 | 한 컴퓨터 전용, PR 미지원 | 후보 커밋의 검사 명령을 실행(임의 코드라고 밝힘) | MIT(고지 유지) |
| 2Quip/agent-worktree | 아니오 | 별 0 | 2026-09-13 하루만 push | 한 컴퓨터 전용 | 홈 폴더 JSON 파일 | MIT(고지 유지) |
| grite | 아니오 | 별 26 | 최근 활동일 확인 못 함 | 판 단계 표시 없음, 잠금은 권고 | git ref 를 만들고 push. 보안 확인 못 함 | MIT(고지 유지) |
| Gas Town | 아니오 | 별 19194 | 마지막 push 2026-12-18, 열린 이슈 552 | 단계 표시 없음, 여러 컴퓨터 지원 적혀 있지 않음 | tmux 로 에이전트를 띄우고 main 에 머지. 보안 확인 못 함 | MIT(고지 유지) |
| Merget | 아니오 | 확인 못 함 | 운영 중 | 단계 표시 없음 | App 이 코드 · 워크플로 쓰기, 코드가 모델 서비스로 갈 수 있음 | 상용 |

라이선스 의무 칸은 라이선스 종류에서 나온 일반 지식이고 각 LICENSE 파일을 열어 보지는 않았다. 별 수 · 생성일 · push 날짜는 GitHub API 응답이며, bors-ng · grite · agent-worktree 의 별은 레포 페이지에서 읽었다.
~~~~

### 조사 4 — orchestrator · R1 · 묶음 2
~~~~
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#branch_of — 상태 브랜치는 로드맵마다 하나 — 주장과 일치(원격에 여덟 개)
- 확인 RC2 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_need_marker — 그 로드맵의 표지를 쥔 세션만 쓴다 — 주장과 일치
- 확인 RC3 — 확인 — plugins/spec-distill/references/conductor-state-branch.md#무엇이 어디에 사나 — 머지 순서 칸이 없다 — 주장과 일치
- 확인 RC4 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_publish — 거절되면 새 끝에서 다시 만들어 세 번까지 — 주장과 일치
- 확인 RC5 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_line_edit — 다시 얹을 때 더한 줄은 끝에 붙는다 — 주장과 일치
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/conductor_status.py#cross_view — 다른 리더의 STATUS 는 읽지 않는다 — 주장과 일치
- 확인 RC7 — 확인 — plugins/spec-distill/references/conductor-state-branch.md#싣지 않는 것 — secret · 질문 본문 · 사람 이름 · 기계 이름 · 절대경로를 적지 않는다 — 주장과 일치
- 확인 RC8 — 확인 — shared/suite-lock/suite_lock.py#lock_path — 로드맵별 기계 폴더 안 — 주장과 일치
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/state_path.py#state_root_for_common — 주 체크아웃의 .claude/spec-distill — 주장과 일치
- 확인 RC10 — 확인 — shared/workspace/workspace.py#ROOT_KEY — git 설정 기록 둘 — 주장과 일치
- 확인 RC11 — 확인 — plugins/spec-distill/scripts/merge_prep.py#if base != base_now — 기본 브랜치 커밋이 다르면 받지 않는다 — 주장과 일치
- 확인 RC12 — 확인 — plugins/spec-distill/scripts/merge_prep.py#check_suite — 머리 줄의 두 커밋을 견주고 돌린 명령은 보지 않는다 — 주장과 일치
- 확인 RC13 — 확인 — plugins/spec-distill/scripts/merge_check.py#--test-command — 부를 때마다 fetch 하고 새 사본으로 돈다 — 주장과 일치
- 확인 RC14 — 확인 — plugins/spec-distill/references/conducting-step-5.md#머지 하나씩 — 한 로드맵 안으로 한정된 문장 — 주장과 일치
- 확인 RC15 — 확인 — plugins/spec-distill/tests/test_merge_prep.py#test_moved_default_branch_is_refused — 거절을 테스트가 확인한다 — 주장과 일치
- 확인 RC16 — 확인 — plugins/spec-distill/skills/epic-conductor/references/merge-prep.md#머지는 사용자가 한다 — 같은 뜻의 문장이 아홉 파일에 있다 — 주장과 일치
- 확인 RC17 — 확인 — plugins/spec-distill/tests/test_conducting_loop.sh#머지는 사용자가 한다 — 이 글자를 확인하는 테스트는 이것 하나 — 주장과 일치
- 확인 RC18 — 확인 — shared/test-selection/compute-test-scope-candidates.sh#--topic — 두 커밋 사이 변경의 후보 테스트를 낸다 — 주장과 일치
- 확인 RC19 — 확인 — shared/test-selection/run-test-selection.sh#assign — 고르지 않고 돌리는 도구 — 주장과 일치
- 확인 RC20 — 확인 — tools/suite/run-all.sh#SUITE_ONLY_FAILED_FILE — 목록 파일로 대상만 돈다 — 주장과 일치
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/merge_check.py#SCOPE — 후보 계산기를 파일 수 셀 때만 부른다 — 주장과 일치
- 확인 RC22 — 확인 — plugins/spec-distill/references/conducting-manual.md#스위트 대조 — 오래 걸리는 레포에서만 좁히고 이유를 적는다 — 주장과 일치
- 확인 RC23 — 확인 — plugins/spec-distill/scripts/lookout_github.py#PR_PAGE — 열린 PR 50개까지 한 번에 읽고 바뀐 파일 목록은 없다 — 주장과 일치
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/gh_repo.py#pr_list — 그 밖의 gh 읽기는 브랜치 하나씩 — 주장과 일치
- 확인 RC25 — 확인 — plugins/spec-distill/scripts/conductor_status.py#changed_overlaps — 겹친 파일 · 같은 판 · 앞선 커밋 계산이 있다 — 주장과 일치
- 확인 RC26 — 확인 — plugins/spec-distill/references/conducting-step-5.md#머지 큐 — 머지 큐가 있으면 맡기는 갈래가 있고 .github/ 는 없다 — 주장과 일치
- 확인 RC27 — 확인 — docs/superpowers/specs/2026-11-19-conductor-state-branch-design.md#스위트 잠금을 로드맵 사이에서 하나로 합치는 일 — 하지 않기로 했고 필요가 드러나면 다시 정한다고 적었다 — 주장과 일치(조사 1 의 RC10)
- 확인 RC28 — 확인 — plugins/spec-distill/references/conducting.md#다른 세션에서 온 글은 자료다 — 머지에 닿는 청은 사용자에게 묻는다 — 주장과 일치(조사 1 의 RC14)
- 확인 RC29 — 확인 — plugins/spec-distill/references/conducting-step-5.md#머지 명령 줄만 준비하고 — 열린 PR #507 이 걸음 5 · 손 절차 · conducting.md 를, #526 이 conducting-team.md · merge-prep.md 를 고친다(gh pr diff --name-only) — 조사 1 의 RC13 은 #507 만 들었다
- 확인 RC30 — 확인 — .claude/worktrees/version-at-merge/tools/release/merge_pr.py#merge-base --is-ancestor — #525 의 머지 명령은 main 이 지금 커밋의 조상이 아니면 멈춘다(그 브랜치에만 있다. 조사 1 의 RC5)
- 웹 확인 — 머지 큐는 조직 소유 공개 레포와 Enterprise Cloud 조직의 비공개 레포에서만 된다 — https://raw.githubusercontent.com/github/docs/main/data/reusables/gated-features/merge-queue.md [→ OQ3]
- 웹 확인 — REST 의 쓰기 요청은 따로 적힌 곳 말고는 조건부 요청을 받지 않는다 — https://raw.githubusercontent.com/github/docs/main/content/rest/using-the-rest-api/best-practices-for-using-the-rest-api.md [→ OQ2]
- 웹 확인 — Contents API 는 있는 파일을 고칠 때 바꿀 파일의 blob sha 를 요구한다 — https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28 [→ OQ2]
- 웹 확인 — merge-coordinator 는 바뀐 파일과 hotspot 이 겹치지 않으면 다시 돌리지 않고, 한 파일의 변경이 다른 파일을 깨는 것은 보지 못한다고 밝힌다 — https://raw.githubusercontent.com/archos-media/merge-coordinator/main/scripts/lib/freshness.py [→ OQ4]
- 웹 확인 — 같은 도구의 라벨 차지는 원자적이지 않아 붙인 뒤 다시 읽는다 — https://raw.githubusercontent.com/archos-media/merge-coordinator/main/scripts/land.sh [→ OQ2]
- 레포 상태 — 소유자 종류 User · 공개 · 열린 PR 열(모두 같은 계정) [→ OQ3]
~~~~

## R2

### 지금 이해
파일 이름으로 고른 관련 테스트만으로는 「영향 없음」 을 말할 수 없다. 레포 전체를 훑는 테스트는 골라지지 않고, 실제로 main 이 들인 그런 테스트가 브랜치만 바꾼 파일을 깨뜨린 적이 있다. 합친 뒤 고친 기록 넷은 모두 양쪽이 함께 바꾼 파일이 있었다. S4 로 의도 맞추기 Q5(전체 테스트 차례도 목록을 따른다)는 「다시 돌려야 할 테스트만 미룬다」 로 좁게 읽었고 그렇게 알렸다. 큰 PR 이 계속 밀리는 일은 S3 이 막는다 — 영향이 있는 PR 은 앞지르지 않는다. 겹쳐 돌 때의 헛실패는 S4 의 대가로 두고 실패를 읽을 때 겹침을 함께 본다. 확인과 머지 사이의 틈은 남고 머지 뒤에 알 수 있다.
조사 호출 4/60 · 이 라운드 본체 직접 1
줄인 사실 12개
- 확인 RC31 — 확인 — shared/test-selection/compute-test-scope-candidates.py#locks = sorted — 선언은 .sh 에서만 읽는다 — 주장과 일치
- 확인 RC32 — 확인 — plugins/spec-distill/tests/test_yaml_scalar_single_definition.py#_plugin_py_files — 플러그인의 .py 전부를 훑는 테스트라 이름으로는 골라지지 않는다 — 주장과 일치
- 확인 RC33 — 확인 — plugins/spec-distill/scripts/merge_prep.py#기준선에도 있는 실패 — main 에 이미 있는 실패는 반려 사유가 아니다 — 주장과 일치
- 확인 RC34 — 확인 — plugins/spec-distill/skills/epic-conductor/references/merge-prep.md#판 번호만 맞춘 합치기 뒤에도 다시 대조한다 — 건너뛰기와 부딪히는 문장이 여기에도 있다 — 주장과 일치
- 확인 RC35 — 확인 — plugins/spec-distill/scripts/merge_prep.py#if tip != tip_now — 브랜치 끝도 견주므로 기본 브랜치 비교만 풀어서는 받지 않는다 — 주장과 일치
- 확인 RC36 — 확인 — .claude/worktrees/version-at-merge/tools/release/merge_pr.py#slipped_in — #525 의 명령은 main 이 들어 있는지만 막고 끼어든 머지는 머지 뒤에 알린다 — 주장과 일치
- 확인 RC37 — 확인 — plugins/spec-distill/scripts/merge_check.py#lock = suite_lock.lock_path(mroot) — 잠금은 로드맵이 있어야 잡힌다 — 주장과 일치
- 확인 RC38 — 확인 — plugins/spec-distill/references/conducting.md#돌아온 첫 턴 — 다른 PR 의 머지로 리더를 깨우는 길은 이 문장에 없다 — 주장과 일치
- 확인 RC39 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_state_tails — conductor/ 아래 브랜치는 모두 로드맵으로 세어진다 — 브랜치 규칙은 다섯 접두만 받는다 — 주장과 일치
- 확인 RC40 — 확인 — shared/test-selection/compute-test-scope-candidates.sh#--topic — 돌려서 쟀다(--topic <합침 바탕> <브랜치 끝>, 전체 920 파일은 --total --tree origin/main): #507 57 · #527 175 · #525 30 · #526 75, main 쪽 변경 #509 196 · #517 0(문서 셋) · #515 51. 모두 종료 코드 0
- 확인 RC41 — 확인 — tools/suite/test_mktemp_template.py#test_mktemp_template — 커밋 bc837e392: main 이 들인 레포 전체를 훑는 테스트가 브랜치만 바꾼 테스트 파일 둘을 깨뜨렸다(git show · git diff --name-only 로 양쪽을 견줌)
- 확인 RC42 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#다음 단계 줄 — 합친 뒤 고친 기록 넷(c05c30d3c · bc837e392 · 9dabbc354 · 9168e6634)은 모두 양쪽이 함께 바꾼 파일이 있었다(28 · 42 · 6 · 15개). 커밋 제목으로 찾은 것이라 전부는 아니다

### 다음 결정
OQ4: 전체 테스트를 건너뛰는 기준과 남길 자리(OQ8 거절하는 코드 맞추기 포함) · 추천: 겹친 파일 없을 때만
OQ9: 건너뛴 뒤 main 전체 확인 · 추천: 다음 전체 테스트가 겸함
OQ10: 차례가 온 리더 깨우기 · 추천: 머지한 리더가 알림
OQ7: 로드맵 없는 세션 · 추천: 레포 문서에 한 줄

### 질문
(OQ4 · OQ8) 앞 PR 이 머지된 뒤 전체 테스트를 건너뛰어도 되는 기준을 어떻게 할까요? 지금은 main 이 움직이면 무조건 거절하는 코드가 있어, 기준에 맞고 이유가 적혀 있으면 받도록 함께 고칩니다.
「겹친 파일 없을 때만」 — 두 PR 이 함께 바꾼 파일이 하나도 없고, 레포 전체를 훑는 테스트나 공통 규칙도 바뀌지 않았을 때만 건너뜁니다. 그때도 양쪽 변경에 닿는 테스트는 돌립니다. 이유는 PR 과 순서 목록에 적습니다. 판 번호와 CHANGELOG 만 겹친 것은 겹친 것으로 치지 않습니다.
「모델이 자유롭게」 — 파일이 겹쳐도 리더가 영향이 없다고 보면 건너뜁니다. 시간을 가장 아끼지만, 합친 뒤 깨진 기록 넷은 모두 파일이 겹친 경우였습니다.
「문서만 바뀔 때만」 — 앞 PR 이 문서만 바꿨을 때만 건너뜁니다. 가장 안전하지만 아끼는 시간이 적습니다.
(OQ9) 전체 테스트를 건너뛴 머지가 이어지면 main 전체를 아무도 확인하지 않게 됩니다. 언제 확인할까요?
「다음 전체 테스트가 겸함」 — 따로 돌리지 않습니다. 다음에 전체 테스트를 도는 PR 에서 main 에도 있는 실패가 나오면 그 리더가 사용자에게 알리고 고침을 먼저 넣습니다. 그때까지 main 이 깨져 있을 수 있습니다.
「하루 한 번 main 확인」 — 건너뛴 머지가 있던 날 main 에서 전체 테스트를 한 번 돌립니다. 빨리 찾지만 몇 시간이 더 듭니다.
(OQ10) 앞 PR 이 머지돼도 멈춰 있는 다음 리더는 스스로 알지 못합니다. 어떻게 깨울까요?
「머지한 리더가 알림」 — 머지한 리더가 다음 차례의 세션에 한 줄을 보냅니다. 급할 때만 메시지를 보내기로 한 것에 이 한 경우를 더합니다. 닫힌 세션이면 사용자에게 알립니다.
「각자 볼 때만」 — 메시지를 늘리지 않습니다. 멈춘 리더는 사용자가 말을 걸 때까지 머지하지 않습니다.
(OQ7) 로드맵 없이 일하는 세션의 PR 도 순서에 들어갑니다. 그 세션은 지휘 지시서를 읽지 않는데, 어떻게 알게 할까요?
「레포 문서에 한 줄」 — CLAUDE.md 와 PR 절차 문서에 머지 전에 순서 목록을 보라고 적어, 모든 세션이 목록을 보고 고칩니다. 다른 레포에서는 그 레포에도 적어야 합니다.
「리더가 대신 올림」 — 그 세션은 그대로 두고, 리더가 목록을 볼 때 그런 PR 을 찾아 올립니다. 그 세션이 모르고 먼저 머지할 수 있습니다.

### 답
→ S5 (OQ4 · OQ8) · S6 (OQ9) · S7 (OQ10) · S8 (OQ7)

### 조사 5 — blind-spot-prober · R2 · 묶음 3
~~~~
claims_contract 를 받았다. 레포 주장은 구현을 읽고 적었고, `tools/release/*` 만 PR #525 워크트리(`/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/version-at-merge`)에서 읽었다. 테스트는 돌리지 않았다.

**가장 센 케이스 (이 framing 이 틀렸다면 무너지는 것)**
- 고른 것 6(영향 없으면 뒤 PR 먼저)은 계기가 된 사건(#509 · #517 이 #507 을 앞지름)을 그대로 허용한다.
- 그 사건이 다시 비용이 되지 않게 막는 것은 고른 것 4(관련 테스트만)의 「영향 없음」 판단 하나뿐이다.
- 그 판단이 틀렸을 때 잡아 줄 뒤쪽 전체 테스트가 없다. CI 가 없고, 지금 스위트 대조는 main 에 이미 들어간 실패를 반려하지 않는다.

```yaml
hidden_assumptions:
  - assumption: "관련 테스트 후보가 「영향 없음」의 근거로 충분하다"
    why_risky: "후보 계산은 파일 이름 · `# guards:`(.sh 만) · 바뀐 테스트 · 지원 파일 폴더만 본다. 레포 전체를 훑는 .py 테스트는 선언할 길이 없어 빠진다(RC1 · RC2). 빈 후보 목록이 「영향 없음」으로 읽히면 판단이 조용히 틀린다."
    evidence:
      - url: "https://docs.datadoghq.com/tests/test_impact_analysis/"
        supports: current
        claim: "테스트를 골라 돌리는 상용 도구도 라이브러리 의존성 · 컴파일 옵션 · 외부 서비스 · 데이터 파일 변경은 기본으로 감지하지 못한다고 적는다. 추적 파일이 바뀌면 전부 돌리고, 특정 테스트는 「건너뛸 수 없음」으로 표시하게 한다"
        touches: []
        decides: [OQ4]
        source_kind: primary
        checked_at: "2026-12-24"
        certainty: confirmed
  - assumption: "전체 테스트를 건너뛰어도 나중에 누군가 전체를 돌려 잡는다"
    why_risky: "main 에서 전체 테스트를 돌리는 정해진 주체가 없다. 건너뛴 머지가 이어지면 전체가 통과한 적 없는 main 위에 쌓인다. 다음 PR 의 대조에서는 그 실패가 「양쪽 다 있는 실패」라 반려 사유가 아니다(RC3). 사용자에게 보이기는 하지만 어느 PR 이 깼는지는 남지 않는다."
    evidence:
      - url: "https://docs.datadoghq.com/tests/test_impact_analysis/"
        supports: current
        claim: "기본 브랜치는 테스트 선택에서 자동으로 빠진다. 코드가 운영에 닿기 전에 모든 테스트가 돌게 하려는 것이다. 이 framing 에는 그 받침이 없다"
        touches: []
        decides: [OQ4]
        source_kind: primary
        checked_at: "2026-12-24"
        certainty: confirmed
  - assumption: "목록을 보고 머지하면 두 머지가 겹치지 않는다"
    why_risky: "목록은 순서이지 잠금이 아니다. 확인과 머지 사이에 다른 리더가 머지할 수 있고, GitHub 머지 호출은 PR 끝 커밋만 확인한다. #525 도 끼어든 PR 을 머지 뒤에야 알린다(RC6)."
    evidence:
      - url: "https://docs.github.com/en/rest/pulls/pulls"
        supports: current
        claim: "머지 API 의 sha 는 「PR head 가 일치해야 하는 SHA」다. 기본 브랜치 커밋을 조건으로 거는 인자는 없다"
        touches: []
        decides: [OQ8]
        source_kind: primary
        checked_at: "2026-12-24"
        certainty: confirmed
      - url: "https://dev.to/bridgeace/the-1-multi-agent-problem-nobody-talks-about-file-conflicts-1b71"
        supports: current
        claim: "비슷한 다중 agent 도구의 제작자도 권고형 잠금은 agent 가 스스로 확인하는 것이라, 어긋난 agent 는 무시할 수 있다고 적는다"
        touches: []
        decides: [OQ7]
        source_kind: secondary
        checked_at: "2026-12-24"
        certainty: confirmed
  - assumption: "차례가 온 리더는 그 사실을 안다"
    why_risky: "메시지는 급할 때만 보내고, 리더는 턴이 있을 때만 목록을 본다. 앞 PR 이 머지돼도 멈춰 있는 뒤 리더를 깨우는 것이 없다. 조건부 사전 승인을 받아도 다음 사용자 글까지 머지되지 않을 수 있다. 닫힌 세션의 PR 은 차례를 받을 주인이 없다. (framing 과 RC9 에서 나온 추론이다. 웹 근거는 찾지 않았다)"
    evidence: []
  - assumption: "로드맵 리더만 규칙을 알면 된다"
    why_risky: "gh 계정으로 거른 PR 에는 로드맵 없는 세션의 것도 들어 있다. 그 세션은 epic-conductor 지시서를 읽지 않고, 스위트 잠금과 상태 브랜치 쓰기도 로드맵이 있어야 쓴다(RC7 · RC8). 한 세션이라도 모르고 머지하면 나머지의 순서와 테스트가 낡는다. #509 · #517 을 머지한 쪽이 로드맵 세션이었는지는 확인하지 못했다."
    evidence: []
failure_modes:
  - mode: "각자 통과한 두 PR 이 합쳐지면 깨진다. 고친 파일은 겹치지 않는다"
    trigger: "앞 PR 이 공유 계약 · 줄 수 상한 · 코퍼스 락의 대상을 바꾸고, 뒤 PR 이 파일 겹침이 없다는 이유로 관련 테스트만 돌릴 때. 이 레포의 지시서도 「공유 파일 · 코퍼스 락이 둘째 PR 에서만 깨지면」 을 실제 경우로 다룬다(RC4)"
    evidence:
      - url: "https://graphite.com/guides/merge-skew"
        supports: current
        claim: "PR 이 갈라진 뒤 기본 브랜치가 앞서 나간 커밋 수를 merge skew 라 부르고, 이를 낮게 두는 것이 글자 충돌과 의미 충돌을 피하는 데 결정적이라고 한다"
        touches: []
        decides: [OQ4]
        source_kind: secondary
        checked_at: "2026-12-24"
        certainty: confirmed
      - url: "https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/configuring-pull-request-merges/managing-a-merge-queue"
        supports: current
        claim: "GitHub 머지 큐는 최신 기본 브랜치에 앞 차례 PR 의 변경까지 합친 것으로 필수 검사를 돌린다. 맨 앞으로 끼워 넣으면 진행 중인 PR 을 전부 다시 빌드한다. 앞지르기를 공짜로 치지 않는다"
        touches: []
        decides: [OQ4, OQ8]
        source_kind: primary
        checked_at: "2026-12-24"
        certainty: confirmed
  - mode: "큰 PR 이 계속 밀린다(기아)"
    trigger: "전체 테스트가 몇 시간 걸리는 큰 PR 앞으로 작은 PR 이 「영향 없음」으로 계속 먼저 머지될 때. 큰 PR 은 닿는 파일이 많아 「영향 있음」이 되기 쉽고, 그때마다 처음부터 다시 돈다. 줄이려던 비용이 가장 비싼 PR 에 몰린다"
    evidence:
      - url: "https://devblogs.microsoft.com/oldnewthing/?p=98335"
        supports: current
        claim: "줄 세우기 없이 경쟁하면 큰 커밋은 한 줄 고침에 계속 진다. 많은 파일을 건드린 쪽에 불리하게 치우친다"
        touches: []
        decides: [OQ4]
        source_kind: primary
        checked_at: "2026-12-24"
        certainty: confirmed
      - url: "https://arxiv.org/abs/2501.03440"
        supports: both
        claim: "Uber 는 느린 큰 변경에 막힌 작은 변경을 먼저 넣는 최적화를 하지만, 추측 빌드가 성공한 변경만 들어가게 한 채로 한다. 앞지르기 자체는 통하는 길이고, 검증을 뺀 앞지르기의 근거는 아니다(초록만 읽었다)"
        touches: []
        decides: [OQ4]
        source_kind: primary
        checked_at: "2026-12-24"
        certainty: uncertain
  - mode: "「영향 없음」을 상대 PR 의 맥락이 없는 리더가 판단한다"
    trigger: "앞지르는 쪽이 자기 PR 만 알고 판단하고 비용은 밀린 쪽이 질 때. 한 리더 안을 물린 이유(맥락이 거의 없음)가 이 자리에서 되살아난다. 근거를 자기 PR 에만 남기면 밀린 쪽 리더는 보지 못한다"
    evidence:
      - url: "https://arxiv.org/html/2503.13657v3"
        supports: current
        claim: "다중 agent 실패 분류에 정보를 나누지 않음(FM-2.4) · 다른 agent 의 입력 무시(FM-2.5) · 검증 없음이나 불완전(FM-3.2)이 따로 이름 붙어 있다"
        touches: []
        decides: [OQ4]
        source_kind: primary
        checked_at: "2026-12-24"
        certainty: confirmed
  - mode: "겹쳐 도는 전체 테스트가 서로를 느리게 하고, 부하 탓 실패가 「새 실패」로 읽힌다"
    trigger: "로드맵이 다른 리더 여럿이 같은 컴퓨터에서 동시에 돌릴 때(고른 것 7). 사용자 결정이므로 뒤집자는 뜻은 아니다. 실패를 읽을 때 겹침 여부를 함께 봐야 한다"
    evidence:
      - url: "https://ar5iv.labs.arxiv.org/html/2310.12132"
        supports: current
        claim: "조사한 데이터셋의 불안정 테스트 가운데 46.5% 가 쓸 수 있는 계산 자원에 영향을 받았다"
        touches: []
        decides: []
        source_kind: primary
        checked_at: "2026-12-24"
        certainty: confirmed
      - url: "https://arxiv.org/html/2409.10062v1"
        supports: alternative
        claim: "반대 근거: 다른 연구(SAP HANA)는 테스트 기반의 부하와 불안정이 상관없었다고 한다(검색 요약만 봤다)"
        touches: []
        decides: []
        source_kind: primary
        checked_at: "2026-12-24"
        certainty: uncertain
confidence: 0.75
repo_claims:
  - id: RC1
    path: "shared/test-selection/compute-test-scope-candidates.py"
    anchor: "locks = sorted(n for n in universe if n.endswith(\".sh\") and LOCK_DIR.search(n))"
    line: 367
    claim: "`# guards:` 는 tests/ 아래 .sh 에서만 읽는다. .py 테스트는 이름 일치 · 자기 변경 · 같은 폴더 지원 파일 변경으로만 후보가 된다"
    touches: []
    decides: [OQ4]
  - id: RC2
    path: "plugins/spec-distill/tests/test_yaml_scalar_single_definition.py"
    anchor: "_plugin_py_files"
    line: 35
    claim: "RC1 의 실례다. 이 테스트는 플러그인의 .py 전부를 rglob 으로 훑지만, 다른 스크립트를 고친 diff 에서는 후보로 나오지 않는다. `test_model_routing_docs.py` 도 `git ls-files` 코퍼스를 읽는 같은 꼴이다"
    touches: []
    decides: [OQ4]
  - id: RC3
    path: "plugins/spec-distill/scripts/merge_prep.py"
    anchor: "기준선에도 있는 실패 %d개 — 반려 사유가 아니다(사용자에게 따로 보인다)"
    line: 525
    claim: "기본 브랜치에도 있는 실패는 받음을 막지 않는다. merge_check.py 의 `both` 집합(491행)이 그 원천이다. 한 번 main 에 들어간 실패는 뒤 PR 의 대조에서 새 실패가 되지 않는다"
    touches: []
    decides: [OQ4, OQ8]
  - id: RC4
    path: "plugins/spec-distill/references/conducting-step-5.md"
    anchor: "공유 파일 · 코퍼스 락이 둘째 PR 에서만 깨지면 둘째 PR 에서 고치고"
    line: 12
    claim: "같은 줄이 명령 줄을 내기 직전 기본 브랜치 끝이 다르면 다시 대조하라고 한다. 고른 것 4 는 merge_prep.py 뿐 아니라 이 줄, 그리고 merge-prep.md 56행 「판 번호만 맞춘 합치기 뒤에도 다시 대조한다」 와도 부딪힌다"
    touches: []
    decides: [OQ4, OQ8]
  - id: RC5
    path: "plugins/spec-distill/scripts/merge_prep.py"
    anchor: "if tip != tip_now:"
    line: 628
    claim: "`check` 는 기본 브랜치 끝(630행)뿐 아니라 PR 브랜치 끝도 견준다. #525 의 `--sync` 는 main 이 앞섰으면 합침 커밋을 만들고, 그것을 올리면 브랜치 끝도 달라진다. 기본 브랜치 비교만 풀면 `check` 는 여전히 거절한다"
    touches: []
    decides: [OQ8]
  - id: RC6
    path: "tools/release/merge_pr.py"
    anchor: "def slipped_in(plan, seen)"
    line: 618
    claim: "PR #525 브랜치의 파일이다. 머지 명령은 main 이 조상인지(311–314행)만 강제하고, 전체 테스트를 돌렸는지는 확인하지 않는다. 「전체 테스트를 다시」 는 오류 글이다. `--sync` 뒤 관련 테스트만 돌려도 명령은 통과하므로, 두 도구 가운데 정책을 실제로 막는 쪽은 merge_prep.py 이고 #525 는 글이 어긋난다. 확인과 머지 사이에 끼어든 PR 은 머지 뒤에 알리고 main 에서 전체 테스트를 돌리라고 한다"
    touches: []
    decides: [OQ8]
  - id: RC7
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "_need_marker"
    line: 514
    claim: "상태 브랜치 쓰기 바닥(`_write_floor`)은 로드맵 지휘 표지를 쥔 세션만 통과시킨다. 그대로 재사용하면 로드맵 없는 세션은 목록을 고칠 수 없다"
    touches: []
    decides: [OQ7]
  - id: RC8
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "lock = suite_lock.lock_path(mroot)"
    line: 820
    claim: "스위트 잠금 경로는 `--roadmap` 의 기계 상태 폴더에서 나온다. 로드맵 없는 세션이 `run-all.sh` 를 바로 돌리면 이 잠금에 들지 않는다. `conductor_status.py` 의 `suites` 도 로드맵 표만 훑어 그 실행을 보이지 못한다"
    touches: []
    decides: [OQ7]
  - id: RC9
    path: "plugins/spec-distill/references/conducting.md"
    anchor: "돌아온 첫 턴 — 돌고 있는 일을 기다리거나 할 일 없이 멈춰 있다가 사용자 글을 받은 첫 턴에는"
    line: 13
    claim: "지시서가 리더를 「멈춰 있다가 사용자 글로 깨어나는」 세션으로 다룬다. 읽은 지시서에서 다른 PR 의 머지로 리더를 깨우는 길은 찾지 못했다"
    touches: []
    decides: []
  - id: RC10
    path: "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md"
    anchor: "머지는 사용자가 한다 — 너도 리더도 머지 명령 줄을 돌리지 않는다."
    line: 17
    claim: "고른 것 3(승인된 PR 은 리더가 직접 머지)과 정면으로 어긋난다. conducting-step-5.md 14행도 같은 뜻이다. #507 · #526 이 이 문장을 바꾸는지는 확인하지 않았다"
    touches: []
    decides: [OQ8]
  - id: RC11
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "_line_edit"
    line: 680
    claim: "올리지 못한 앞 커밋을 다시 얹을 때 더한 줄을 파일 끝에 붙인다. 줄의 순서가 뜻인 목록에 이 경로를 재사용하면 충돌 뒤 순서가 조용히 바뀔 수 있다. 이번 쓰기는 `edit` 를 새 끝에서 다시 부르므로 해당하지 않는다"
    touches: []
    decides: []
  - id: RC12
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "_state_tails"
    line: 395
    claim: "`conductor/` 아래 브랜치는 모두 로드맵 상태 브랜치 이름으로 모인다. 목록을 `conductor/<이름>` 에 두면 로드맵으로 세어진다. 접두를 바꾸면 이 레포의 브랜치 규칙(docs/git-workflow/branch-strategy.md 12행)이 feature · fix · docs · chore · conductor 만 받는다"
    touches: []
    decides: []
```

**열린 결정에 닿는 요점**
- **OQ4:** 후보 스크립트의 빈 출력이나 파일 겹침 없음만으로는 「영향 없음」을 말할 수 없다(RC1 · RC2). `--topic` 은 넘긴 두 끝의 차이만 본다. 그래서 PR 만의 차이를 넘기면 새로 들어온 main 쪽 변경이 고른 테스트가 빠진다. 건너뛴 뒤 main 전체 테스트를 누가 언제 돌리는지가 비어 있다.
- **OQ7:** 지금 있는 잠금 · 상태 브랜치 쓰기 · 스위트 표시는 모두 로드맵이 있어야 한다(RC7 · RC8).
- **OQ8:** 두 도구의 거절은 성격이 다르다. merge_prep.py 는 커밋이 같은지로 막고, #525 는 main 이 들어 있는지만 막는다(RC5 · RC6). 리더가 머지하지 않는다는 기존 문장도 함께 걸린다(RC10).

**확인하지 못한 것과 반대 근거**
- 골라 돌리기가 놓친 실패는 거의 모두 불안정 테스트였다는 연구가 있다(Shi 외, ISSRE 2019, https://par.nsf.gov/servlets/purl/10175678). 검색 요약만 봤고 원문 PDF 는 읽지 못했다. 맞다면 고른 것 4 에 유리하지만, 그 연구의 도구는 실제 의존성을 추적하는 부류로 보이고 이 레포의 후보 계산은 이름과 선언만 본다.
- 이 레포에서 「파일은 안 겹쳤는데 합치니 깨진」 일이 얼마나 자주 있었는지는 세지 않았다. 이 숫자가 있으면 위험의 크기를 추정이 아니라 사실로 말할 수 있다.
~~~~

### 조사 6 — orchestrator · R2 · 묶음 4
~~~~
- 확인 RC31 — 확인 — shared/test-selection/compute-test-scope-candidates.py#locks = sorted — 선언은 .sh 에서만 읽는다 — 주장과 일치
- 확인 RC32 — 확인 — plugins/spec-distill/tests/test_yaml_scalar_single_definition.py#_plugin_py_files — 플러그인의 .py 전부를 훑는 테스트라 이름으로는 골라지지 않는다 — 주장과 일치
- 확인 RC33 — 확인 — plugins/spec-distill/scripts/merge_prep.py#기준선에도 있는 실패 — main 에 이미 있는 실패는 반려 사유가 아니다 — 주장과 일치
- 확인 RC34 — 확인 — plugins/spec-distill/skills/epic-conductor/references/merge-prep.md#판 번호만 맞춘 합치기 뒤에도 다시 대조한다 — 건너뛰기와 부딪히는 문장이 여기에도 있다 — 주장과 일치
- 확인 RC35 — 확인 — plugins/spec-distill/scripts/merge_prep.py#if tip != tip_now — 브랜치 끝도 견주므로 기본 브랜치 비교만 풀어서는 받지 않는다 — 주장과 일치
- 확인 RC36 — 확인 — .claude/worktrees/version-at-merge/tools/release/merge_pr.py#slipped_in — #525 의 명령은 main 이 들어 있는지만 막고 끼어든 머지는 머지 뒤에 알린다 — 주장과 일치
- 확인 RC37 — 확인 — plugins/spec-distill/scripts/merge_check.py#lock = suite_lock.lock_path(mroot) — 잠금은 로드맵이 있어야 잡힌다 — 주장과 일치
- 확인 RC38 — 확인 — plugins/spec-distill/references/conducting.md#돌아온 첫 턴 — 다른 PR 의 머지로 리더를 깨우는 길은 이 문장에 없다 — 주장과 일치
- 확인 RC39 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_state_tails — conductor/ 아래 브랜치는 모두 로드맵으로 세어진다 — 브랜치 규칙은 다섯 접두만 받는다 — 주장과 일치
- 확인 RC40 — 확인 — shared/test-selection/compute-test-scope-candidates.sh#--topic — 돌려서 쟀다(--topic <합침 바탕> <브랜치 끝>, 전체 920 파일은 --total --tree origin/main): #507 57 · #527 175 · #525 30 · #526 75, main 쪽 변경 #509 196 · #517 0(문서 셋) · #515 51. 모두 종료 코드 0
- 확인 RC41 — 확인 — tools/suite/test_mktemp_template.py#test_mktemp_template — 커밋 bc837e392: main 이 들인 레포 전체를 훑는 테스트가 브랜치만 바꾼 테스트 파일 둘을 깨뜨렸다(git show · git diff --name-only 로 양쪽을 견줌)
- 확인 RC42 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#다음 단계 줄 — 합친 뒤 고친 기록 넷(c05c30d3c · bc837e392 · 9dabbc354 · 9168e6634)은 모두 양쪽이 함께 바꾼 파일이 있었다(28 · 42 · 6 · 15개). 커밋 제목으로 찾은 것이라 전부는 아니다
~~~~

## R3

### 지금 이해
S7 은 같은 컴퓨터에서는 되고, 다른 컴퓨터의 세션에는 Remote Control 이 켜져 있어야 된다. 목록의 줄에 세션 이름이 있어야 누구에게 보낼지 안다. R1 에서 「전용 브랜치의 파일」 은 스크립트를 새로 만들어야 한다고 했는데 틀렸다 — gh api 로 고치면 스크립트가 없어도 동시 고침이 막힌다(실제로 어긋난 값을 보내 보지는 않았다).
의심 점검: 방향을 뒤집을 만한 근거는 없었다. 후보로 본 것은 셋이다 — 관련 테스트만 돌리기의 알려진 한계(S5 의 기준과 S6 이 받는다), 장치보다 지침이라는 원칙과 전용 브랜치(OQ11 이 받는다), 바깥 도구가 있음(CI 전제라 맞지 않는다).
신호 셋 — 덩어리 2(목록과 지시서 S2 · S3 · S7 · S8 / 건너뛰기 기준과 거절 코드 S5 · S6) · 파일 영역 3(plugins/spec-distill ← RC11 · RC14 · RC16 / 레포 문서 ← S8 / tools/release ← RC36) · 원문 갈래 1(S1).
조사 호출 4/60 · 이 라운드 본체 직접 1
- 확인 RC43 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_write_floor — write · ensure · delete 모두 그 로드맵의 표지를 먼저 본다. 로드맵 없는 세션은 그대로 쓸 수 없다
- 확인 RC44 — 확인 — shared/workspace/workspace.py#OWNER_SECTION — worktree 마다 주인 세션 id 가 git 설정에 있다(이 컴퓨터에만). 글을 보낼 때 쓰는 세션 이름은 없다
- 도구 확인 — ListAgents 를 불러 봤다: 같은 컴퓨터의 다른 세션 열여덟이 이름으로 보이고, 「Cloud sessions and other computers are not listed because Remote Control is off in this session」 이라고 냈다 [→ OQ10]
- 웹 확인 — Contents API 로 파일을 고칠 때 바꿀 파일의 blob sha 가 필수라 새 스크립트 없이 gh api 로 고쳐도 옛 내용을 덮어쓰지 않는다(뒤 절은 추론 — 어긋난 sha 를 실제로 보내 보지는 않았다) — https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28 [→ OQ11]

### 다음 결정
OQ11: 목록 파일을 무엇으로 읽고 쓰나 · 추천: gh 명령을 지시서에
열린 결정 목록 확인 · 마칠지 · 추천: 정리한다
분해 판단 · 추천: spec 하나로

### 질문
(OQ11) 순서 목록 파일을 무엇으로 읽고 쓸까요? 앞서 새 스크립트가 필요하다고 말씀드렸는데 틀렸습니다. gh 명령만으로도 남이 먼저 고친 내용을 덮어쓰지 않게 할 수 있습니다.
「gh 명령을 지시서에」 — 읽고 쓰는 명령을 문서에 적어 둡니다. 새 코드가 없고 로드맵 없는 세션과 다른 컴퓨터에서도 바로 씁니다. 목록의 꼴을 검사하지는 않습니다.
「새 스크립트」 — 꼴 검사와 재시도를 코드로 합니다. 만들고 테스트할 것이 늘고, 플러그인이 없는 세션은 쓰기 어렵습니다.
(열린 결정 확인) 정할 것은 모두 답을 받았습니다. 조사를 마치고 정리할까요?
「정리한다」 — 지금까지의 결정과 근거를 문서로 쓰고 리뷰합니다.
「더 조사한다」 — 빠졌다고 보시는 것을 적어 주시면 그것부터 찾습니다.
(분해 판단) 신호 셋 — 덩어리 2 · 파일 영역 3 · 원문 갈래 1. 이 일을 어떻게 진행할까요?
「spec 하나로」 — 목록과 건너뛰기 기준이 서로 기대고 있어 한 설계로 다룹니다.
「나눈다 — 확정 뒤 로드맵 잡기로」 — 두 덩어리를 따로 설계하고 승인합니다.

### 답
→ S9 (OQ11) · S10 (마침) · S11 (분해 판단)
→ 리뷰 1라운드의 답: S12 · S13 (OQ9) · S14 (OQ4) · S15 (OQ5) · S16 (OQ8) · S17 (쓰는 레포)
→ 리뷰 2라운드의 답: S18 (OQ5) · S19 (OQ9) · S20 (조율 대상) · S21 (OQ4)
- 확인 RC48 — 확인 — plugins/spec-distill/references/conducting-step-5.md#쌓인 PR — 앞 계획 브랜치를 바탕으로 연 PR 은 앞 PR 부터 머지하고 바탕을 기본 브랜치로 바꾼다고 적혀 있다
- 확인 RC49 — 확인 — .claude/worktrees/version-at-merge/docs/git-workflow/pr-process.md#설치본이 바뀌는 PR — 설치본이 바뀌지 않는 PR(문서 · 로드맵)은 merge_pr.py 가 필요 없다고 적혀 있고, 끼어든 변경 확인은 그 명령 안에만 있다(열린 PR #525)
→ 리뷰 3라운드의 답: S22 (OQ4) · S23 (사전 승인) · S24 (OQ3) · S25 (OQ9)
- 확인 RC50 — 확인 — plugins/spec-distill/scripts/merge_check.py#compare_detected — 테스트 도구를 자동으로 찾는 길은 기준 사본(main)과 합친 사본을 항상 둘 다 돌린다. 합친 사본이 통과하면 main 을 돌리지 않는 것은 _compare_command(테스트 명령을 설정한 레포)뿐이다
- 확인 RC51 — 확인 — plugins/spec-distill/references/conducting-team.md#PR 전 확인 — 팀 로드맵은 PR 전에 구현 중 판정 · 스위트 대조 결과 · 승인 뒤 달라진 미룬 항목을 사용자에게 보이고, 사용자가 머지로 답한다
- 확인 RC45 — 확인 — plugins/spec-distill/references/conducting-step-6.md#기본값 — 「열린 에픽 브랜치마다 다시 대조한다」 가 있다. 같은 뜻의 문장이 conducting-step-5.md(머지 하나씩) · conducting-manual.md(머지 하나씩) · merge-prep.md(판 번호만 맞춘 합치기 뒤에도)에도 있다
- 확인 RC46 — 확인 — plugins/spec-distill/scripts/merge_check.py#_compare_command — 합친 사본이 종료 코드 0 이고 실패 이름이 없으면 기준 사본(main)을 돌리지 않는다
- 확인 RC47 — 확인 — .claude/worktrees/version-at-merge/tools/release/merge_pr.py#slipped_in — 머지 뒤 첫 부모가 확인한 main 이 아니면 main 에서 전체 테스트를 돌리라고 알린다(열린 PR #525)

### 조사 7 — orchestrator · R3 · 묶음 5
~~~~
- 확인 RC43 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#_write_floor — write · ensure · delete 모두 그 로드맵의 표지를 먼저 본다. 로드맵 없는 세션은 그대로 쓸 수 없다
- 확인 RC44 — 확인 — shared/workspace/workspace.py#OWNER_SECTION — worktree 마다 주인 세션 id 가 git 설정에 있다(이 컴퓨터에만). 글을 보낼 때 쓰는 세션 이름은 없다
- 도구 확인 — ListAgents 를 불러 봤다: 같은 컴퓨터의 다른 세션 열여덟이 이름으로 보이고, 「Cloud sessions and other computers are not listed because Remote Control is off in this session」 이라고 냈다 [→ OQ10]
- 웹 확인 — Contents API 로 파일을 고칠 때 바꿀 파일의 blob sha 가 필수라 새 스크립트 없이 gh api 로 고쳐도 옛 내용을 덮어쓰지 않는다(뒤 절은 추론 — 어긋난 sha 를 실제로 보내 보지는 않았다) — https://docs.github.com/en/rest/repos/contents?apiVersion=2022-11-28 [→ OQ11]
~~~~

## 위험 줄 대기
- 위험 — 숨은 가정: 고른 관련 테스트가 「영향 없음」 의 근거로 충분하다 — 후보 도구는 이름과 .sh 선언만 본다(RC31 · RC32 · RC41)
- 위험 — 숨은 가정: 건너뛴 뒤에도 누군가 전체를 돌려 잡는다 — main 에 이미 있는 실패는 반려 사유가 아니다(RC33)
- 위험 — 숨은 가정: 목록을 보고 머지하면 두 머지가 겹치지 않는다 — 머지 API 는 PR 끝만 견준다 https://docs.github.com/en/rest/pulls/pulls
- 위험 — 숨은 가정: 차례가 온 리더는 그 사실을 안다 — 깨우는 길이 없다(RC38)
- 위험 — 숨은 가정: 로드맵 리더만 규칙을 알면 된다 — 잠금과 상태 브랜치 쓰기는 로드맵이 있어야 쓴다(RC2 · RC37)
- 위험 — 실패 양식: 고친 파일이 겹치지 않는 두 PR 이 합쳐져 깨진다 — RC41 이 가까운 실례다
- 위험 — 실패 양식: 큰 PR 이 계속 밀린다 — https://devblogs.microsoft.com/oldnewthing/?p=98335 · S3 이 영향 있는 PR 의 앞지르기를 막는다
- 위험 — 실패 양식: 상대 PR 의 맥락이 없는 리더가 「영향 없음」 을 판단한다 — 근거를 순서 목록에도 적어 상대가 보게 한다
- 위험 — 실패 양식: 겹쳐 도는 전체 테스트가 헛실패를 낸다 — S4 의 대가. https://ar5iv.labs.arxiv.org/html/2310.12132 (본체가 다시 확인하지 않음)

## audit §2 대기 줄
- 사용자 종료(@S10) — 포화 판정 전
- 모델 판단으로 건너뜀 — 재비판: 나누지 않은 일 하나이고 라운드마다 지적의 근거를 본체가 다시 볼 수 있을 만큼 적다. 레포 사실을 든 지적은 본체가 확인하고 방향 지적은 사용자에게 묻는다
