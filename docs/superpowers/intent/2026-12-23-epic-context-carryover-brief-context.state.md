---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-23-epic-context-carryover-intent.md
session_id: 5bf7d130-b925-4211-8dfb-7de6163ad4db
phase: 1
coverage:
  floor:
    root_problem: {status: closed, evidence: "@S1 원문 인용", reopened: 0, reopen_log: []}
    landscape: {status: closed, evidence: "@S9", reopened: 0, reopen_log: []}
    skepticism: {status: closed, evidence: "@S13", reopened: 0, reopen_log: []}
    blind_spot: {status: closed, evidence: "@S8", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "@S14", reopened: 0, reopen_log: []}
  derived:
    - {name: later_words_lifecycle, rationale: "로드맵 뒤에 한 말을 적는 자리 · 재분해를 견디기 · 받는 에픽이 읽었다는 확인", status: closed, evidence: "@S6", reopened: 0, reopen_log: []}
    - {name: read_to_use, rationale: "읽은 것이 첫 메시지에 쓰였는지 무엇으로 언제 확인하나 — 있는 확인 장치는 모두 설계문서 뒤에 돈다", status: closed, evidence: "@S7", reopened: 0, reopen_log: []}
    - {name: superseded_words, rationale: "같은 주제에 앞뒤로 다른 말이 있을 때 무엇이 유효한지 — 원문을 더 옮기면 바뀐 말이 되살아날 수 있다", status: closed, evidence: "@S5", reopened: 1, reopen_log: [{round: 2, reason: "승인으로 좁아진 범위에서 나중 말 규칙이 원래 말 규칙과 반대 답을 낸다", conflicts_with: S4}]}
    - {name: overlap_and_order, rationale: "같은 파일을 고치는 다른 일(single-spec-conductor · conductor-epic-briefing · 지휘 맥락 경제 E5)과의 경계와 순서", status: closed, evidence: "@S12", reopened: 0, reopen_log: []}
    - {name: backfill, rationale: "되채우기 대상 로드맵 · 에픽, 훑을 원천, 채운 것의 확인", status: closed, evidence: "@S11", reopened: 0, reopen_log: []}
    - {name: recurrence_check, rationale: "무엇이 관측되면 고쳐진 것인가", status: closed, evidence: "@S3", reopened: 0, reopen_log: []}
    - {name: internal_research, rationale: "레포 주장을 확인하고 처분한다", status: closed, evidence: "@S15", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 1, repo_researcher: 2, open_researcher: 1}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage_mapper, round: 1, batch: 1, changed: [], opened: [OQ1, OQ2, OQ3], summary: "파생 차원 여섯 제안 · 메모의 E3 줄 정정 · single-spec-conductor 와의 겹침"}
    - {n: 2, device: orchestrator, round: 1, batch: 2, changed: [OQ1], opened: [], summary: "주장 17개 확인 · 다른 브랜치의 설계와 의도 기록 확인"}
    - {n: 3, device: blind_spot_prober, round: 2, batch: 3, changed: [], opened: [OQ4], summary: "숨은 가정 7 · 실패 양식 6 — 결정 기록은 보통 에픽의 말을 받지 않는다 · 나중 말 규칙과 원래 말 규칙의 충돌"}
    - {n: 5, device: orchestrator, round: 2, batch: 4, changed: [], opened: [], summary: "묶음 §3 이 해결된 답을 싣지 않는다 · 시작 안 한 에픽 16개를 쟀다"}
    - {n: 4, device: open_researcher, round: 3, batch: 3, changed: [], opened: [OQ6, OQ8], summary: "BMAD 가 가장 가깝다 · 읽은 것을 쓰게 하는 방법을 직접 견준 연구는 없다 · 새 세션 검토의 이득은 약하다"}
    - {n: 6, device: orchestrator, round: 3, batch: 5, changed: [], opened: [OQ5], summary: "에픽별로 말을 쌓는 목록(쌓인 기록)이 이미 있고 설계 시작 때 읽지 않는다 · 냉독 제거 이유"}
    - {n: 7, device: steelman_builder, round: 5, batch: 6, changed: [], opened: [OQ12], summary: "전제 충돌 0 · 추천 보완 — 목록은 스크립트가 줄 단위로 늘어놓고 지휘자는 처분만 적는다"}
    - {n: 8, device: repo_researcher, round: 7, batch: 7, changed: [OQ13], opened: [], summary: "답은 생성기 한 곳을 고치면 실리지만 번호 없는 줄은 네 곳과 새 배정 규칙이 든다 · 생성기를 고쳐도 있는 묶음은 안 채워진다 · 재분해가 손글을 알리지 않고 지운다"}
    - {n: 9, device: repo_researcher, round: 7, batch: 7, changed: [OQ17], opened: [], summary: "남은 에픽 넷 가운데 이 일을 맡은 것이 없다 · 새 형식도 진행 중에 한 말과 원문 전체 대조는 비어 있다 · R5 가 묶음을 나중에 옮긴다"}
    - {n: 10, device: orchestrator, round: 7, batch: 8, changed: [OQ14, OQ15, OQ16], opened: [], summary: "에픽마다 96–192줄이고 로드맵 안에서 같다 · 지휘 세션 기록이 넷 모두 남아 있다 · 앞 에픽 설계문서의 결정 기록에도 원문이 있다 · 메모리를 끄고 돌릴 수 있다"}
    - {n: 11, device: orchestrator, round: 10, batch: 9, changed: [OQ14, OQ16, OQ17], opened: [], summary: "쌓인 말이 PR 본문에만 남는다 · 새 형식은 원격에 쌓는다 · 겹치는 작업이 둘 더 있다"}
    - {n: 12, device: orchestrator, round: 12, batch: 10, changed: [OQ15], opened: [], summary: "11개 가운데 qg E5 만 설계 대화를 이미 시작했다가 멈췄다"}
  saturation_log:
    - k: 1
      round: 6
      verdict: not_saturated
      basis: "최근 두 묶음(5 · 6)이 모두 결정을 바꾸고 새 결정을 열었다. 그 결과로 열린 OQ13–OQ17 을 직접 본 조사가 없다"
      gaps:
        - {look_at: "사용자 원문을 실제로 늘어놓아 줄 수와 비율 재기", may_change: [OQ12, OQ14], device: orchestrator}
        - {look_at: "묶음 생성기를 고치는 길의 범위", may_change: [OQ13, OQ10], device: repo-researcher}
        - {look_at: "세션 기록 · design-dialog · 쌓인 기록의 실물과 양", may_change: [OQ15, OQ10], device: orchestrator}
        - {look_at: "다시 해 볼 수 있는 조건", may_change: [OQ16, OQ9], device: orchestrator}
        - {look_at: "새 형식과 나눌 몫", may_change: [OQ17, OQ14], device: repo-researcher}
        - {look_at: "쌓인 기록의 수명과 칸", may_change: [OQ5, OQ14], device: repo-researcher}
      user_choice: null
    - k: 2
      round: 7
      verdict: not_saturated
      basis: "묶음 7 · 8 이 결정의 재료를 바꾸거나 새 물음을 열었다. 남은 것은 양을 재거나 상태를 맞추는 일이고 근거가 가장 얇은 것은 OQ15 · OQ16 이다"
      gaps:
        - {look_at: "대시보드 지휘 대화에서 다른 에픽에 관한 말이 어디에 남았는지 세기", may_change: [OQ15, OQ10], device: orchestrator}
        - {look_at: "고치기 전 지침으로 E1 첫 메시지를 다시 내 실패가 재현되는지 · qg E5 를 둘째 사례로 쓸 수 있는지", may_change: [OQ16, OQ9], device: orchestrator}
        - {look_at: "생성기를 복사본에서 고쳐 21번이 몇으로 주는지 · 테스트 넷 · 번호 없는 줄 수", may_change: [OQ13], device: orchestrator}
        - {look_at: "한 에픽의 사용자 말을 실제로 늘어놓아 처분 행 수 재기", may_change: [OQ14], device: orchestrator}
        - {look_at: "고칠 후보 파일마다 예약한 에픽과 머지 상태", may_change: [OQ17, OQ1, OQ11], device: repo-researcher}
      user_choice: S16
  open_decisions:
    - {id: OQ1, text: "conductor-epic-briefing 의 에픽 설명과 이 일을 어떻게 이을까", dimension: overlap_and_order, status: resolved, resolved_by: S2}
    - {id: OQ2, text: "사례가 다시 안 생기는지 무엇으로 확인할까", dimension: recurrence_check, status: resolved, resolved_by: S3}
    - {id: OQ3, text: "같은 주제에 앞뒤로 다른 말을 했을 때 어떻게 다룰까", dimension: superseded_words, status: resolved, resolved_by: S4}
    - {id: OQ4, text: "사용자가 승인한 로드맵이 원래 한 말보다 좁을 때 무엇을 기준으로 할까", dimension: superseded_words, status: resolved, resolved_by: S5}
    - {id: OQ5, text: "진행 중에 한 말을 어디에 남길까", dimension: later_words_lifecycle, status: resolved, resolved_by: S6}
    - {id: OQ6, text: "읽은 말을 실제로 쓰게 하는 방법", dimension: read_to_use, status: resolved, resolved_by: S7}
    - {id: OQ7, text: "맹점 조사가 낸 위험 열을 설계 조건으로 받을까", dimension: blind_spot, status: resolved, resolved_by: S8}
    - {id: OQ8, text: "바깥 사례에서 무엇을 가져올까", dimension: landscape, status: resolved, resolved_by: S9}
    - {id: OQ9, text: "다시 해 볼 때 무엇이 나오면 실패로 볼까", dimension: recurrence_check, status: resolved, resolved_by: S10}
    - {id: OQ10, text: "빠진 말을 어디까지 채울까", dimension: backfill, status: resolved, resolved_by: S11}
    - {id: OQ11, text: "구현을 언제 시작할까", dimension: overlap_and_order, status: resolved, resolved_by: S12}
    - {id: OQ12, text: "하신 말의 목록을 누가 만들까 — 지휘자가 스스로 뽑기 · 스크립트가 늘어놓기", dimension: skepticism, status: resolved, resolved_by: S13}
    - {id: OQ13, text: "빠진 글(번호 없는 줄 · 해결된 답)을 어떻게 메울까 — 묶음을 만드는 스크립트를 고치기 · 설계 때 원본을 직접 읽기, 재분해 뒤에도 지워지지 않게", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ14, text: "스크립트가 하신 말을 어디까지 늘어놓을까 — 묶음의 원문 · 쌓인 기록 · 열린 넘김, 처분을 적는 단위와 양, 표를 둘 파일", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ15, text: "11개 에픽을 채울 때 지난 대화를 어디까지 훑을까", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ16, text: "다시 해 보는 조건 — 횟수 · E1 말고 쓸 사례 · 사용자 메모리가 결과를 흐리지 않게 하는 길 · E1 설계 시작 때의 자료", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ17, text: "새 형식 로드맵과 지휘 맥락 경제 E5 · E6 과 나눌 몫", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ18, text: "빠진 말을 채울 때 뒤집힌 옛 글까지 고칠까 — 더하기만 하기 · 옛 글도 고치기", dimension: open_questions, status: open, resolved_by: null}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "확인한 목록을 설명이 쓴다 (추천) — 이 일이 이미 한 말을 먼저 모아 확인하고 설명이 그 결과를 쓴다. 두 작업은 따로 간다"
  - id: S3
    source: chosen
    round: 1
    text: "지난 사례로 다시 해 본다 (추천) — E1 의 첫 메시지처럼 지적한 자리를 고친 절차로 다시 내어 전후를 견준다"
  - id: S4
    source: chosen
    round: 1
    text: "나중 말로 가고 알린다 (추천) — 나중 말로 설계하고 앞말에서 바뀌었다는 것을 첫 메시지에 짧게 적는다"
  - id: S5
    source: chosen
    round: 2
    text: "직접 하신 말만 나중 말로 본다 (추천) — 표 전체를 승인하면서 좁아진 것은 원래 말대로 설계하고 첫 메시지에 알린다. 직접 줄이거나 바꾼 것은 나중 말을 따른다"
  - id: S6
    source: chosen
    round: 3
    text: "있는 목록에 쌓고 다음 PR에 올린다 (추천) — 다른 에픽에 관해 한 말은 이 컴퓨터의 에픽별 목록에 바로 쌓고 다음 PR 에 올린다"
  - id: S7
    source: chosen
    round: 3
    text: "말마다 쓴 자리를 적는다 (추천) — 첫 메시지 전에 그 에픽에 관해 한 말을 원문으로 뽑고 하나하나 어디에 반영했는지 적는다"
  - id: S8
    source: chosen
    round: 3
    text: "모두 받는다 (추천) — 위험 열 가지마다 설계가 막는 방법이나 막지 않는 이유를 적는다"
  - id: S9
    source: chosen
    round: 3
    text: "방식만 가져온다 (추천) — BMAD 의 세 방식(원본 먼저 다 읽기 · 덧붙이기만 하는 기록 · 부딪히면 양쪽 보이기)을 지금 지휘 절차에 맞춰 쓴다"
  - id: S10
    source: chosen
    round: 4
    text: "한 번이라도 놓치면 실패 (추천) — 여러 번 돌려 이미 답한 것을 다시 묻거나, 바꿔 읽거나, 빠뜨리는 일이 한 번이라도 나오면 다시 고친다"
  - id: S11
    source: chosen
    round: 4
    text: "막힌 다섯을 뺀 11개 (추천) — 곧 설계할 에픽부터 빠진 말을 채우고, 막힌 다섯은 시작할 때 새 절차가 읽는다"
  - id: S12
    source: chosen
    round: 4
    text: "설계는 지금, 구현은 세 PR 뒤 (추천) — 열린 PR #506 · #507 · #508 이 머지된 뒤 바뀐 문서 위에서 구현한다"
  - id: S13
    source: chosen
    round: 5
    text: "보완 (builder·orchestrator 추천) — 스크립트가 하신 말을 줄 그대로 모두 늘어놓고, 지휘자는 줄마다 쓴 자리를 적는다. 빈 줄은 스크립트가 센다"
  - id: S14
    source: chosen
    round: 6
    text: "다섯 모두 설계로 넘긴다 (추천) — OQ13–OQ17 을 브레인스토밍에서 안을 견주어 정한다"
  - id: S15
    source: chosen
    round: 6
    text: "그대로 쓴다 (추천) — 확인한 레포 사실을 설계 근거로 쓰고, PR #506 · #507 · #508 이 머지되면 구현 전에 바뀐 것을 다시 확인한다"
  - id: S16
    source: chosen
    round: 8
    text: "마치고 설계로 넘긴다 (추천) — 남은 빈 곳 다섯을 설계의 첫 확인 목록에 넣고, E1 실패가 다시 나오는지를 가장 먼저 본다"
  - id: S17
    source: chosen
    round: 9
    text: "설계 하나로 (추천) — 로드맵을 만들지 않고 바로 브레인스토밍으로 간다. PR 은 그 안에서 나눈다"
  - id: S18
    source: chosen
    round: 10
    text: "고친다 — 에픽이 읽는 파일에 (추천) — 받을 에픽이 설계 때 읽는 파일에 올리고, 그 파일이 머지되거나 에픽이 읽은 뒤에 목록에서 뺀다. 로드맵 파일을 고치는 PR이 늘 수 있다"
  - id: S19
    source: chosen
    round: 10
    text: "고친다 — 원격도 받아들인다 (추천) — 옛 형식은 이 컴퓨터, 새 형식은 지금처럼 원격 브랜치에 쌓는다고 적는다. 새로 만들 것이 없고 다른 컴퓨터에서도 보이지만, 원문이 바로 공개된다"
  - id: S20
    source: chosen
    round: 10
    text: "고친다 — 모든 단계에서 (추천) — 하신 말을 확인하고 대조하는 일은 설계 동안만, 남기는 일은 설계·계획·구현·머지 내내 한다. 고칠 지휘 문서가 늘어난다"
  - id: S21
    source: chosen
    round: 10
    text: "고친다 — 도중에도 대조 (추천) — 설계 도중의 지적도 같은 목록에 더하고, 시안을 옮기거나 설계문서를 쓸 때 언제 다시 대조할지 설계에서 정한다. 확인하는 횟수가 늘어난다"
  - id: S22
    source: chosen
    round: 10
    text: "고친다 — 시작 직전에 그것만 (추천) — 순서는 그대로 두고, 그 사이 설계를 시작하는 에픽만 시작 직전에 먼저 채운다. 그때마다 손으로 해야 한다"
  - id: S23
    source: chosen
    round: 10
    text: "고친다 — 세 가지를 더한다 (추천) — 기준은 그대로 두고 한 판에 몇 번 돌릴지, 몇 판 실패하면 멈춰 여쭐지, 누가 무엇에 견줘 판정할지를 더한다. 설계에서 정할 것이 늘어난다"
  - id: S24
    source: chosen
    round: 10
    text: "고친다 — 순서도 정한 뒤 (추천) — 세 PR이 머지되고, 남은 두 작업과 누가 먼저 갈지 정한 뒤 시작한다. 구현 전에 정할 것이 하나 늘어난다"
  - id: S25
    source: chosen
    round: 11
    text: "고친다 — 마지막 대조 뒤에 (추천) — 올린 파일이 머지됐거나, 그 에픽의 설계가 끝나 마지막 대조까지 마친 뒤에 뺀다. 그때까지 목록이 길게 남는다"
  - id: S26
    source: chosen
    round: 11
    text: "고친다 — 정한 조건을 넣는다 (추천) — PR #506, #507, #508이 머지되고, 남은 두 작업(#507의 다음 PR, 지휘 맥락 경제 E5)과 순서를 정한 뒤 시작한다고 적는다"
  - id: S27
    source: chosen
    round: 12
    text: "고친다 — 다시 열 때 채운다 (추천) — 멈춘 에픽으로 따로 적고, 다시 여실 때 12월 21일에 하신 말과 뒤집으신 것까지 함께 채운다. 그때까지 자료는 옛 내용 그대로다"
  - id: S28
    source: chosen
    round: 12
    text: "고친다 — 마지막 대조 뒤에만 (추천) — 설계 중이면 머지됐어도 마지막 대조 뒤에 빼고, 시작 전이면 머지된 뒤에 뺀다. 올릴 파일이 에픽을 다시 나눠도 남는 자리인지도 본다. 빼는 규칙이 둘로 늘어난다"
confirm_repost_count: 0
brief_review_degradations:
  - component: critic
    reason: 묶음 내용(약 2만 8천 토큰)을 dispatch 글에 싣지 않고 같은 바이트의 사본 파일을 읽게 했다 — 본체 맥락 여유 부족
    affected_axis: all
    verification_status: degraded
---

## 풀린 입력

~~~~
---
type: intent-record
---

## 원문
~~~
지휘 로드맵에서 앞에서 쌓은 컨텍스트나 내 지시 의도가 각 E에 잘 링크가 안되는게 있는지 활용 안되거나 망각되는경우가 있음 아래가 내가 지적해서 고친 사례임, 특히 brainstorming 진입 시 더 못보는거 같음 아래 로드맵과 그 지휘 히스토리를 봐봐
/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/artifact-dashboard/docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md
~~~

## 문답

### 라운드 1
- Q1 물은 것: 「브레인스토밍 첫 메시지부터 지휘자가 이미 한 말을 다시 묻지 않고, 바꿔 읽지 않고, 빠뜨리지 않는다」 를 목표로 하고, 찾은 사례들(에픽 자료에서 빠진 줄 · 「내가 말한거에서 확인해봐」 · 「바닥부터 만들기보다 레퍼런스들을 봐야지」 · 「앞에서 디자인 하면서 한 지적이 옮기면서 다시 생긴게 많네」)이 다시 안 생기는지로 확인할까. 빠진 사례가 있는가
  - 추천: 네 · 근거: 사용자의 말 · 내줌: 첫 메시지가 나오기까지 더 오래 걸린다
  - 답: [추천 수락]
- Q2 물은 것: 범위를 지휘자가 에픽 설계를 시작해 끝낼 때까지로 하고, 계획 · 구현 담당자에게 의도가 내려가는 길은 뺄까
  - 추천: 네. 설계에서 놓치면 뒤가 다 어긋나고 찾은 사례도 모두 설계 단계다 · 근거: 읽은 사실 · 내줌: 담당자가 의도를 놓치는 문제는 남는다
  - 답: [추천 수락]
- Q3 물은 것: 한 에픽을 하다가 다른 에픽에 관한 말을 하면, 지휘자가 묻지 않고 원문 그대로 그 에픽 자료에 바로 남기고 에픽의 범위가 바뀔 때만 물을까
  - 추천: 네 · 근거: 사용자의 말(「이거도 다음 에픽으로 잘 넘기고」) · 내줌: 어느 에픽의 말인지 지휘자가 잘못 고를 수 있어 어디에 남겼는지 한 줄로 알려야 한다
  - 답: [추천 수락]
- Q4 물은 것: 지금 도는 로드맵(이 로드맵의 E2–E5 포함)과 앞으로 기본이 될 새 형식 로드맵에 모두 적용할까
  - 추천: 네. 새 형식에는 원문과 대조하는 표가 이미 있지만 지금 도는 로드맵은 모두 옛 형식이다 · 근거: 읽은 사실 · 내줌: 옛 형식용 수리는 나중에 쓸모가 없어진다
  - 답: [추천 수락]
- Q5 물은 것: conductor-epic-briefing(브레인스토밍 전에 에픽을 설명해 주기)과 따로 진행하되, 여기서는 지휘자가 사용자의 말을 빠짐없이 알고 쓰는 것을, 그쪽에서는 사용자에게 설명해 보이는 것을 맡을까
  - 추천: 네 · 근거: 모델 짐작 · 내줌: 두 작업이 같은 지휘 문서를 고치므로 나중에 머지하는 쪽이 맞춰야 한다
  - 답: [추천 수락]

받은 답:
~~~
yes
~~~

### 라운드 2
- Q6 물은 것: 로드맵이 적은 에픽 범위와 원래 한 말이 다르면, 지휘자가 한 말을 기준으로 설계하고 다른 점을 첫 메시지에 짧게 알리고, 다른 에픽의 몫까지 바뀔 때만 먼저 물을까
  - 추천: 네 · 근거: 읽은 사실 · 내줌: 승인한 로드맵보다 에픽이 커질 수 있다
  - 답: [추천 수락]
- Q7 물은 것: 절차만 고치지 않고, 지금 도는 로드맵의 아직 설계를 시작하지 않은 에픽에서 빠진 말도 찾아 채울까
  - 추천: 네. 절차만 고치면 이미 빠진 것은 다음 설계에서 또 빠질 수 있다 · 근거: 읽은 사실 · 내줌: 로드맵마다 지난 대화를 훑어야 해서 일이 커지고, 로드맵 문서를 고치는 PR 이 더 생긴다
  - 답: [추천 수락]

받은 답:
~~~
yes
~~~

## 뒤 단계로 넘김
- 빠진 줄을 메우는 길: 묶음을 만드는 스크립트가 번호 없는 줄도 옮기게 할지, 설계 때 원본(결과물 · 원문)을 직접 읽게 할지
- 읽고도 쓰지 않는 것을 막는 방법: 지침 · 원문 대조표 · 따로 확인하는 담당 가운데 무엇으로 할지, 드는 토큰과 함께 견준다
- 진행 중에 한 말을 다른 에픽 자료에 남길 자리와 꼴, 재분해가 묶음을 다시 만들 때 그 줄이 지워지지 않게 하는 길
- 새 형식 로드맵에서 이미 막히는 것과 아직 새는 것을 가르고, 지휘 맥락 경제 로드맵의 E5(새 형식 켜기) · E6(원칙이 내려가고 올라가는 길)과 나눌 몫
- 빠진 말을 채울 로드맵과 에픽의 목록, 지난 대화를 어디까지 훑을지
- 사례가 다시 안 생기는지 확인하는 방법

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 읽은 사실: 사례의 때와 자리(지휘 세션 fbcaa0df 의 대화 기록과 레포 밖 `design-dialog.md`) — 「E의 이름이 조금 단순하긴 한데 각각 UI UX 나 나의 지시나 완성도 조사결과 프레임워크 레퍼런스 가져와 쓰는거에서 깍이진 않겠지」(2026-12-07, 로드맵 PR #421 승인 직후) · 「내가 말한거에서 확인해봐」 · 「너가 직접 바닥부터 만들기보다 레퍼런스들을 봐야지」(같은 날, E1 브레인스토밍 첫 메시지와 둘째 메시지의 답) · 「앞에서 디자인 하면서 한 지적이 옮기면서 다시 생긴게 많네」(2026-12-09).
- 읽은 사실: 첫 사례 때 그 지휘자가 잰 값(줄 앞 40자 대조) — 결과물의 열린 질문 79줄 중 79, 제약 50줄 중 11, 레퍼런스 132줄 중 41, 기각 · 위험 · 레포 근거 99줄 중 20줄이 묶음에 없었다. PR #422 가 묶음 다섯에 손으로 채웠다.
- 읽은 사실: `plugins/spec-distill/scripts/roadmap_render.py` 의 `bundle_parts` 는 지금도 배정된 번호의 줄만 고른다. 재분해가 묶음을 다시 만들면 손으로 채운 절이 지워진다(2026-12-10 에 한 번 겪고 옛 판에서 되살렸다고 `design-dialog.md` 에 있다).
- 읽은 사실: E1 때 지휘자는 브레인스토밍 skill 을 부른 직후 채워진 E1 묶음 전체를 두 번에 나눠 읽었고 약 1분 반 뒤 첫 메시지를 보냈다. 묶음에는 「레퍼런스들도 반드시 찾도록 하고」(S6)가 있었다. 지적 뒤 지휘자는 바꿔 읽은 곳 둘과, 분해안의 E1 범위 줄이 사용자의 말보다 좁다는 것을 스스로 적었다.
- 읽은 사실: superpowers 7.0.2 의 brainstorming 에 이미 「Never ask what the project or their context already answers」 가 있고, `epic-handoff.md` 에도 묶음의 모든 번호를 읽고 확정 항목을 다시 묻지 말라는 글이 있다. 그 지시가 있는데도 사례가 생겼다.
- 읽은 사실: `control_plane.py show <로드맵> E3` 은 E1 에서 받은 열린 넘김 8개를 낸다. 지휘 걸음 문서에서 「열린 넘김」 을 보라는 글은 걸음 7(끝)에만 있고, 설계를 시작하는 걸음 3 과 `epic-handoff.md` 에는 없다. 기본 브랜치의 E3 묶음에는 그 8개가 없고, 12-12 에 손으로 더한 지침 보기 요구(9절)는 있다.
- 읽은 사실: `design-dialog.md` 는 git 에 없는 지휘 폴더에 있고, 절차 글에는 그 에픽 설계문서의 결정 기록에 쓰는 입력으로만 나온다. 다른 에픽 설계 때 읽으라는 글은 찾지 못했다. 같은 로드맵의 E2 · E4 · E5 에 관한 다른 리더의 알림도 기계 상태의 「쌓인 기록」 에만 있다.
- 읽은 사실: 「아키텍처 도식 봤는데 가시성이 떨어지내 나중에 만들때 좀더 크게 하거나 해주고 이거 설명이 너무 부족한듯해 이거도 다음 에픽으로 잘 넘기고」 는 E1 설계문서 미룸 표에 「아키텍처 그림의 크기와 설명」 으로 줄어 실렸고 E3 묶음에는 없다.
- 읽은 사실: 새 형식(`layout: team`)의 넘김 줄은 원자료 전체 읽기와 「원문 대조」 표를 시킨다. 기본 브랜치의 로드맵 가운데 머리말에 `layout` 이 있는 것은 없었다.
- 읽은 사실: 같은 문제의 앞 사례가 자동 메모리에 있다 — 지휘 맥락 경제 R1 「내 의도가 희석되네」(2026-11-14) · R2 「그거 잊지말고」(2026-11-18) · qg 다시 짜기 E1 「내가 말한거에 답이 있어」(2026-12-08). 메모리의 글이고 그 세션의 대화 기록은 열어 보지 않았다.
- 읽은 사실: 닿는 일 — 이슈 #445(원칙이 일꾼에게 내려가지 않음) · #499(새 형식) · 브랜치 feature/conductor-epic-briefing · feature/conductor-resource-use(토큰 낭비 고민) · feature/skill-size-compaction(압축 뒤 절차를 잃지 않기). 앞의 둘은 아직 기록만 있다.
- 추론: 원인은 셋으로 보인다 — 옮기다 빠짐 · 읽고도 쓰지 않음 · 진행 중에 한 말이 다음 에픽에 이어지지 않음. 둘째는 묶음이 길고(E1 약 80KB) 사용자 원문이 뒤쪽에 있는 것이 한몫했을 수 있으나 확인하지 않았다.
- 추론: 사용자의 「아래가 내가 지적해서 고친 사례임」 뒤에는 로드맵 경로만 있어, 사례는 모델이 기록에서 찾았다. 라운드 1 에서 보였고 빠진 사례를 적은 답은 없었다.
- 확인 못 함: 다른 도는 로드맵의 묶음에서 얼마나 빠졌는지는 재지 않았다. 새 형식이 실제로 이 문제를 막는지도 돌려 본 기록이 없다.
~~~~

## R1

### 지금 이해
이미 한 말을 적을 자리와 넘김 목록을 보는 명령은 있으나, 설계를 시작할 때 보라는 지시가 없다(경로 a). 앞 기록의 「E3 묶음에 그 8개가 없다」 는 틀렸다 — 7개는 뜻을 알 수 없게 줄어 들어 있고, 아키텍처 그림 요구는 빠져 있다.
의도 기록에서 근거가 「모델 짐작」 인 추천 수락은 1개(Q5)다 — 이 라운드에서 다시 확인한다.
조사 호출 1/60 · 이 라운드 본체 직접 1
줄인 사실 19개

- 확인 RC1 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#bundle_parts — 배정된 번호의 줄만 고르고 번호 없는 줄이 빠졌다고 알리지 않는다
- 확인 RC2 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#_merge_s6 — render_bundle 이 idx.s6 을 그대로 실어 brief 까지의 사용자 원문은 에픽마다 전부 실린다
- 확인 RC3 — 확인 — plugins/spec-distill/scripts/roadmap_write.py#cmd_update — 바뀐 · 새 에픽의 묶음만 다시 만들어 덮고 손으로 더한 절을 알리지 않는다. 바뀌지 않은 에픽은 그대로다
- 확인 RC4 — 확인 — plugins/spec-distill/references/conducting-step-3.md#### 3. 다음 일 고르기와 보내기 — 「열린 넘김」 은 걸음 7 과 roadmap-ontology 에만 있고, show 는 E3 의 받는 넘김 8개를 이미 낸다(직접 돌림)
- 확인 RC5 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md#- 받는 것: — 받는 넘김 8개 중 7개가 「문서 약속 넷 · 빈 칸 여섯」 한 줄에 줄어 있고 풀이는 E1 묶음 §7 에만 있다. 아키텍처 그림의 크기 · 설명 요구는 없다
- 확인 RC6 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md### 결정 기록 — 컨텍스트 쌓기 뒤의 말을 원문 그대로 적는 줄 꼴이 있다. 이 로드맵과 지휘 맥락 경제 로드맵은 0줄, 로드맵 11개 중 5개에만 줄이 있다
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#replace_epics — 에픽 절만 바꿔 결정 기록은 재분해를 견딘다
- 확인 RC8 — 확인 — plugins/spec-distill/references/conducting.md#지킬 순서 — 설계 대화에서 묶음과 원문을 다시 읽으라는 지시가 이미 있다
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#want = bundle_ids(bundle_text) — 묶음 번호만 세고 설계문서가 있어야 돈다
- 확인 RC10 — 확인 — plugins/spec-distill/references/docreview-profiles/design-doc.md#정답의 출처는 설계문서 frontmatter — 묶음을 정답으로 삼아 설계문서 뒤에 돈다
- 확인 RC11 — 확인 — docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md#### E1 — 걸음 3–7 지시서 · epic-handoff · redecompose · check_bundle_coverage · control_plane 을 예약했다
- 확인 RC12 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md#사용자는 먼저 「리뷰어도 세션으로 옮긴다」 를 골랐고(S10) — 뒤집힌 말의 풀이가 손으로 채운 줄에만 있다
- 확인 RC13 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md#역할 문서 넷 — 지휘 맥락 경제 로드맵이 2026-12-12 에 「leader 와 worker 만 남긴다」 로 줄여 채운 글이 낡았다
- 확인 RC14 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md### 보이기 — 첫 메시지 모양은 superpowers 의 것을 따른다
- 확인 RC15 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E5 — 새 형식을 켜는 일은 E5, 도는 로드맵 옮기기는 R5. 로드맵 11개에 layout 0개. E6 은 옛 형식의 지휘 걸음을 하지 않는다
- 확인 RC16 — 확인 — plugins/spec-distill/references/conducting-resume.md##### 설계 대화 기록 — design-dialog.md 는 그 에픽 설계문서의 입력으로만 적혀 있다(플러그인 전체에서 세 줄)
- 확인 RC17 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#막힘 — — E2–E6 이 다른 로드맵의 머지를 기다린다
- 확인 RC18 — 확인 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md#### 3. 미룬 것 모으고 정하기 — 브랜치 feature/single-spec-conductor 에만 있는 파일이다. 설계문서의 미룸 표만 모으고 머지 준비 전과 로드맵 끝에 확인한다. 설계를 시작할 때 읽기 · 대화에서 한 말의 원문 남기기는 없다
- 확인 RC19 — 확인 — docs/superpowers/intent/2026-12-23-conductor-epic-briefing-intent.md#Q1 — 브랜치 feature/conductor-epic-briefing 에만 있는 파일이다. 설계 질문 전에 설명만 보내고 기다리며, 설명에 「이미 정해진 것」 과 「사용자가 정할 것」 이 들어간다

### 다음 결정
OQ1: conductor-epic-briefing 의 에픽 설명과 이 일을 어떻게 이을까 · 추천: 확인한 목록을 설명이 쓴다
OQ2: 사례가 다시 안 생기는지 무엇으로 확인할까 · 추천: 지난 사례로 다시 해 본다
OQ3: 같은 주제에 앞뒤로 다른 말을 했을 때 어떻게 다룰까 · 추천: 나중 말로 가고 알린다

### 질문
OQ1 (경로 b) — 다른 작업 conductor-epic-briefing 은 설계를 시작하기 전에 지휘자가 에픽을 설명하고 답을 기다리게 한다. 그 설명에 「이미 정해진 것」 과 「사용자가 정할 것」 이 들어가므로, 지휘자가 한 말을 놓치면 그 설명부터 틀린다. 두 일을 어떻게 이을까?
「확인한 목록을 설명이 쓴다」 — 이 일이 이미 한 말을 먼저 모아 확인하고, 설명이 그 결과를 쓴다. 두 작업은 따로 간다
「한 작업으로 합친다」 — 설명과 확인을 한 설계로 만든다. 맞출 일은 없어지지만 하나가 커진다
「서로 기대지 않는다」 — 각자 따로 원문을 읽는다. 같은 것을 두 번 읽고 결과가 어긋날 수 있다
OQ2 (경로 b) — 고친 뒤 정말 나아졌는지 무엇으로 확인할까? 지난 사례의 자료를 다시 넣어 첫 메시지를 새로 내게 하면 고치기 전후를 견줄 수 있지만 토큰이 든다.
「지난 사례로 다시 해 본다」 — E1 의 첫 메시지처럼 지적한 자리를 고친 절차로 다시 내어 전후를 견준다
「다음 에픽에서 본다」 — 따로 돌리지 않고 다음 에픽 설계에서 같은 지적이 나오는지 본다
「둘 다」 — 끝내기 전에 다시 해 보고 다음 에픽 하나도 지켜본다
OQ3 (경로 b) — 같은 주제에 앞에서 한 말과 나중에 한 말이 다르면 어떻게 할까? 대시보드 로드맵에서 리뷰어를 세션으로 옮길지가 그랬다. 처음에는 「옮긴다」, 나중에는 「보이는지 확인 뒤 정함」 이었다.
「나중 말로 가고 알린다」 — 나중 말로 설계하고, 앞말에서 바뀌었다는 것을 첫 메시지에 짧게 적는다
「나중 말로 가고 알리지 않는다」 — 첫 메시지는 짧아지지만 지휘자가 잘못 골랐을 때 알아채기 어렵다
「먼저 묻는다」 — 틀릴 일은 적지만 이미 정한 것을 다시 묻게 된다

### 답
→ S2 · S3 · S4

### 조사 1 — coverage_mapper · R1 · 묶음 1
~~~~~~
# coverage-mapper 보고: epic-context-carryover (R1 첫 질문 전)

**계약과 조사 범위**
- `<claims_contract>` 를 받았다. 열린 결정이 없어 `decides` 는 모두 빈 배열이다.
- 구현(`roadmap_render.py` · `roadmap_write.py` · `check_bundle_coverage.py` · `control_plane.py`)과 지휘 걸음 3 · 6 · 7, `conducting-resume.md` · `conducting-team.md` · `epic-handoff.md` · `redecompose.md` 를 직접 읽었다.

**먼저 볼 것 넷**
1. **메모 한 줄을 바로잡아야 한다.** 「E3 묶음에는 그 8개가 없다」 는 절반만 맞다. 묶음 §7 「받는 것」 에 「문서 약속 넷과 방향 목록의 빈 칸 여섯」 으로 줄어 들어 있고, 미룸 표의 E3 행 8개 중 7개가 여기 해당한다(RC5). 사라진 것은 항목이 아니라 내용이다. 아키텍처 그림에 대한 불만(가시성 · 크게 · 설명 부족)은 묶음에 없다.
2. **진행 중에 한 말을 둘 자리가 이미 있다.** 로드맵 `## 결정 기록` 이 「컨텍스트 쌓기 뒤의 사용자 말은 … 원문 그대로 인용」 이라고 정해 두었고, 재분해가 이 절을 건드리지 않는다(RC6 · RC7). 다만 이 로드맵에서는 비어 있고, 설계를 시작할 때 읽으라는 글도 없다.
3. **메모의 「닿는 일」 에 빠진 로드맵이 있다.** `2026-12-23-single-spec-conductor` 가 「미룬 것이 사라지지 않게」 를 맡고 같은 파일을 예약했다(RC11).
4. **「원문을 다시 읽어라」 는 지시는 메모가 적은 두 곳 말고도 있다**(RC8). 같은 지시를 한 줄 더 쓰는 안은 근거가 약하다.

```yaml
derived_dimensions:
  - name: "로드맵 뒤에 한 말의 수명 — 적는 자리 · 살아남기 · 받는 에픽이 읽었다는 확인"
    rationale: >
      brief 안의 사용자 원문(§6)은 에픽마다 통째로 실린다. 새는 것은 brief 뒤에 한 말과 번호 없는 줄이다(RC1 · RC2).
      손으로 더한 절은 그 에픽이 재분해로 바뀌면 경고 없이 덮인다(RC3). 살아남는 자리(결정 기록 · 미룸 표)는 있으나
      설계를 시작할 때 읽는 길이 없다(RC4 · RC6 · RC7). 새 자리를 만들지, 있는 자리를 읽게 할지를 갈라야 한다.
  - name: "읽음에서 씀으로 — 첫 메시지 전에 무엇으로 확인하나"
    rationale: >
      목표는 첫 메시지부터인데 있는 확인 장치는 모두 설계문서가 나온 뒤에 돈다(RC9 · RC10). 읽으라는 지시는 이미 여러 곳에
      있다(RC8). superpowers 의 첫 메시지는 약 200단어가 목표라 대조 결과를 거기 다 실을 수 없다(RC16).
      토큰 비용도 여기서 함께 견준다.
  - name: "뒤집힌 말과 낡은 사실 — 원문을 옮길 때 지금도 유효한지"
    rationale: >
      이 일은 말을 더 많이 옮기는 쪽이라, 뒤에 바뀐 말이 되살아날 위험을 함께 키운다. 이미 실례가 둘 있다(RC12 · RC13).
      Q6 「한 말을 기준으로 설계」 는 같은 주제에 말이 둘일 때 어느 것이 기준인지 정하지 않았다.
  - name: "같은 파일을 고치는 다른 일과의 경계 · 순서"
    rationale: >
      걸음 3 · epic-handoff · redecompose 를 single-spec-conductor E1 이 예약했고(RC11), conductor-epic-briefing 도 같은
      「설계 시작」 자리를 고친다(RC14). 새 형식은 지휘 맥락 경제 E5 가 켜고 옛 로드맵은 R5 가 옮긴다(RC15).
      옛 형식용 수리의 수명과 착수 시점이 여기에 달렸다.
  - name: "되채우기 — 대상 로드맵 · 에픽, 훑을 원천, 채운 것의 확인"
    rationale: >
      Q7 로 범위에 들어왔지만 대상도 원천도 정해지지 않았다. 원천 일부(design-dialog.md · 세션 기록 · 쌓인 기록)는 레포
      밖이라 없어질 수 있다. 막힘 줄로 시작하지 않은 에픽도 대상인지 갈라야 한다(RC17).
      절차 수리와 산출물 · 완료 기준이 달라 따로 다룰 만하다.
  - name: "재발 확인 — 무엇이 관측되면 고쳐진 것인가"
    rationale: >
      Q1 의 성공 기준은 「사례가 다시 안 생기는지」 인데 기다려서만 볼 수 있다. 지난 사례의 묶음과 대화를 입력으로 첫
      메시지를 다시 내게 해 견주는 길이 후보다. 새 형식이 실제로 막는지도 같은 방법으로 볼 수 있다.
neglect_flag: true
neglected_dimensions:
  - "뒤집힌 말과 낡은 사실 — 기록의 문답 · 넘김 · 메모 어디에도 없다"
  - "확인하는 때 — 넘김 목록은 수단(지침 · 대조표 · 담당)만 견주고, 있는 장치가 모두 첫 메시지 뒤에 돈다는 점은 없다"
  - "single-spec-conductor 와의 겹침 — 메모의 「닿는 일」 에 없다"
confidence: 0.7
evidence:
  - url: "https://arxiv.org/html/2505.06120v1"
    supports: both
    claim: "요구를 여러 턴에 나눠 주면 성능이 떨어지고(논문 평균 39%), 모델이 일찍 세운 가정에 기댄다. 앞의 말을 되풀이해 주면 일부만 회복된다(GPT-4o: 한 번에 93.0 · 나눠서 59.1 · 마지막에 정리 76.6 · 매 턴 되풀이 65.3). 말을 다시 보여 주는 것만으로 다 풀리지 않는다는 근거다. 모의 과제라 묶음 파일을 읽는 우리 조건과 다르다"
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/long-context-tips"
    supports: alternative
    claim: "긴 문서 과제에서는 관련 부분을 먼저 인용하게 한 뒤 일을 시키라고 권한다. 긴 자료는 위에, 물음은 끝에 두라고 한다(끝에 둔 물음이 시험에서 품질을 최대 30% 올렸다). 첫 메시지 전에 이 에픽에 닿는 사용자 말을 인용으로 뽑는 안의 근거다"
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2508.07479v1"
    supports: both
    claim: "긴 입력의 가운데가 덜 쓰이는 현상은 입력이 컨텍스트 창의 50% 이하일 때 가장 강하고, 다른 모델에서는 나타나지 않았다는 연구도 있다. 메모의 추론 「원문이 묶음 뒤쪽에 있어서」 는 이것만으로 확정되지 않는다. 검색 요약으로만 보았고 본문은 열지 않았다"
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "def bundle_parts(r: Row, idx: BriefIndex)"
    line: 397
    claim: "묶음의 §2–§5 는 그 에픽에 배정된 번호의 줄만 고른다. 번호 없는 줄은 옮기지 않고, 빠졌다고 알리지도 않는다 — 메모의 주장이 지금도 맞다"
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "def _merge_s6(b6: str, a6: str)"
    line: 282
    claim: "묶음 §6 은 배정된 번호와 상관없이 brief §6 과 audit §6 의 사용자 원문 전부를 싣는다(render_bundle 이 idx.s6 을 그대로 넣는다). brief 까지의 사용자 말은 옮기다 빠지지 않는다"
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "def cmd_update(a) -> int"
    line: 493
    claim: "옛 형식의 재분해는 바뀐 에픽과 새 에픽의 묶음을 brief 에서 다시 만들어 덮어쓴다. 손으로 더한 절이 있는지 보거나 알리는 코드는 없다. 바뀌지 않은 에픽의 묶음은 쓰지 않으므로 손으로 채운 절이 남는다 — 메모의 「지워진다」 는 바뀐 에픽에만 맞다"
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/references/conducting-step-3.md"
    anchor: "### 3. 다음 일 고르기와 보내기"
    line: 6
    claim: "설계를 시작하는 걸음 3 과 epic-handoff.md 의 넘김 줄 둘에는 열린 넘김을 보라는 글이 없다. 걸음 6 에도 없고 걸음 7 의 「판단」 에 있다. `control_plane.py show <로드맵> <에픽>` 은 받는 넘김을 항목마다 이미 낸다(epic_view, 1471행) — 장치는 있고 읽는 때가 끝에만 있다"
    touches: []
    decides: []
  - id: RC5
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md"
    anchor: "- 받는 것: E1 의 화면 자리와 화면이 자료를 읽는 길 · 함께 보는 목록 때문에 바꿀 문서 약속 넷과 방향 목록의 빈 칸 여섯"
    line: 305
    claim: "메모의 「E3 묶음에는 그 8개가 없다」 는 부정확하다. E1 설계문서 미룸 표에서 E3 가 받는 8행 가운데 7행이 이 한 줄에 줄어 들어 있다(문서 약속 넷 = 4행, 빈 칸 여섯 = 3행). 넷과 여섯이 무엇인지는 E3 묶음에 풀려 있지 않고 E1 묶음 §7 의 「넘기는 것」 에 있다. 없는 것은 작성자 제안 1행과 아키텍처 그림의 크기 · 설명이다"
    touches: []
    decides: []
  - id: RC6
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md"
    anchor: "컨텍스트 쌓기 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용한다."
    line: 72
    claim: "로드맵 `## 결정 기록` 에 진행 중 사용자 말을 에픽(블록) · 날짜와 함께 원문으로 적는 줄 꼴이 이미 있다. 이 로드맵과 지휘 맥락 경제 로드맵에서는 이 절에 적힌 줄이 하나도 없다"
    touches: []
    decides: []
  - id: RC7
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "def replace_epics(roadmap_text: str, blocks: list)"
    line: 469
    claim: "재분해는 로드맵에서 `## 에픽` 절을 바꾸고 `## 재분해 이력` 에 항목을 더할 뿐 `## 결정 기록` 은 그대로 둔다. 이 절에 적은 말은 재분해를 견딘다"
    touches: []
    decides: []
  - id: RC8
    path: "plugins/spec-distill/references/conducting.md"
    anchor: "설계 대화에서는 묶음과 원문을 다시 읽고, 다른 에픽으로 넘기는 판단은 원문을 읽고 한다."
    line: 9
    claim: "메모가 든 두 곳(superpowers brainstorming · epic-handoff.md) 말고도 지휘 차례의 「지킬 순서」 가 같은 지시를 하고, 걸음 3 도 확정 항목을 다시 묻지 말라고 한다"
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/scripts/check_bundle_coverage.py"
    anchor: "want = bundle_ids(bundle_text)"
    line: 528
    claim: "번호 대조 검사는 묶음 frontmatter 의 ids 만 센다. 손으로 채운 §8 · §9 처럼 번호 없는 줄과 진행 중에 더한 말은 설계에서 빠져도 경고가 없다. 설계문서가 있어야 돌므로 첫 메시지에는 닿지 않는다"
    touches: []
    decides: []
  - id: RC10
    path: "plugins/spec-distill/references/docreview-profiles/design-doc.md"
    anchor: "정답의 출처는 설계문서 frontmatter `source_intent`"
    line: 27
    claim: "설계문서 리뷰는 묶음을 정답으로 삼아 범위가 조용히 좁아진 곳을 찾는다. 묶음에 없는 말은 정답에도 없어 이 리뷰의 기준이 되지 않는다. 도는 때도 설계문서를 쓴 뒤다"
    touches: []
    decides: []
  - id: RC11
    path: "docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md"
    anchor: "### E1 — 하나짜리 일의 지휘자 길과 미룬 것 정하기"
    line: 12
    claim: "이 에픽은 「미룬 것을 모아 정하고 넘긴 일을 확인하는 끝내기 관문」 을 맡고, 경로 예약에 conducting-step-3 – 7 · epic-handoff.md · redecompose.md · control_plane.py · roadmap_status.py · check_bundle_coverage.py 를 올렸다. 메모의 「닿는 일」 에 없다. 그 설계문서는 이 브랜치와 로컬 worktree 에서 찾지 못해 읽지 못했다"
    touches: []
    decides: []
  - id: RC12
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md"
    anchor: "사용자는 먼저 「리뷰어도 세션으로 옮긴다」 를 골랐고(S10) brief 리뷰에서 「보이는지 확인 뒤 정함」 으로 다시 골랐다(S33)."
    line: 340
    claim: "같은 주제의 앞말(S10)과 뒤집은 말(S33)이 §6 원문에 나란히 실린다. 어느 것이 유효한지는 손으로 채운 §8 의 풀이 노트에 있다. 그 노트는 번호 없는 줄이라 생성기가 옮기지 않는다"
    touches: []
    decides: []
  - id: RC13
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md"
    anchor: "역할 문서 넷(`leader` · `designer` · `writer` · `worker` 의 `CLAUDE.md`)"
    line: 410
    claim: "손으로 채운 §9 는 역할 문서를 넷으로 적었는데, 지휘 맥락 경제 로드맵의 2026-12-12 재분해가 사용자 말 「leader 와 worker 만 남긴다」 로 둘로 줄였다. 채운 글도 낡는다"
    touches: []
    decides: []
  - id: RC14
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "brainstorming 대화는 brainstorming 이 정한 메시지 모양(첫 메시지 · 열린 문장 질문 하나 · 되비춤)을 따른다"
    line: 151
    claim: "첫 메시지의 모양은 superpowers 에 맡겨져 있다. conductor-epic-briefing 의 의도 기록(다른 브랜치)은 그 앞에 「설명만 보내고 기다린다」 를 두기로 했고, 담을 것에 「이미 정해진 것」 이 들어 있다. 그쪽이 먼저 들어가면 사용자가 처음 보는 글은 그 설명이다 — 「첫 메시지부터」 가 어느 글을 말하는지 맞춰야 한다"
    touches: []
    decides: []
  - id: RC15
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E5 — 새 형식 켜기와 받는 길"
    line: 98
    claim: "새 형식을 기본으로 켜는 것은 E5(의존 E1 · E4)이고 도는 로드맵을 옮기는 것은 R5 다. 지금 레포의 로드맵 11개 머리말에는 `layout` 이 하나도 없다. 새 형식은 원자료 전체 읽기와 `## 원문 대조` 표를 시키지만(epic-handoff.md 24행) 표가 없거나 얕아도 종료 코드는 바뀌지 않는다(check_bundle_coverage.py 25행). E6 은 「옛 형식 로드맵의 보내는 글과 지휘 걸음」 을 하지 않는다고 적어, 옛 형식 쪽 수리와 직접 겹치지 않는다"
    touches: []
    decides: []
  - id: RC16
    path: "plugins/spec-distill/references/conducting-resume.md"
    anchor: "#### 설계 대화 기록"
    line: 80
    claim: "design-dialog.md 는 그 에픽 설계문서 `## 결정 기록` 의 입력으로만 적혀 있고, 걸음 3 · 6 · 7 과 epic-handoff.md 에 다른 에픽 설계 때 읽으라는 글이 없다. 첫 메시지가 약 200단어라는 제한은 레포 밖 superpowers 7.0.2 의 brainstorming SKILL.md 56–57행에서 읽었다"
    touches: []
    decides: []
  - id: RC17
    path: "docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md"
    anchor: "막힘 — 화면 글을 걷는 로드맵(2026-11-29-obvious-tradeoff-text-brief)의 E9 · E10"
    line: 36
    claim: "되채우기 후보에는 막힘 줄로 시작하지 않은 에픽도 있다(이 로드맵의 E2 – E6). 그 사이 앞 로드맵의 결과가 바뀌므로, 지금 채우면 시작할 때 다시 낡을 수 있다"
    touches: []
    decides: []
```

**R1 에서 물을 만한 것 (제안)**
- 같은 주제에 앞뒤로 다른 말을 했을 때, 가장 나중 말을 기준으로 삼고 앞말은 바뀐 것으로 표시할까.
- 옛 형식용 수리를 최소로 할까(있는 자리를 설계 시작 때 읽게만), 묶음 생성기까지 고칠까. RC4 · RC6 · RC7 로 보면 앞의 길에 필요한 장치는 대부분 있다.

**확인하지 못한 것**
- 레포 밖 자료: `design-dialog.md`, 세션 기록, 기계 상태의 「쌓인 기록」, 자동 메모리에 적힌 앞 사례 셋.
- 직접 돌리지 않은 것: `control_plane.py show … E3` 의 출력(8개라는 수는 미룸 표의 행으로 셌다), 79 · 50 · 132 · 99줄 대조 값, PR #422 · #506 · #507 의 내용.
- `conducting-step-1` · `2` · `4` · `5` 와 `conducting-manual.md` 는 긴 줄이 잘려 다 읽지 못했다. 「읽으라는 글이 없다」 는 RC4 · RC16 에 이름을 적은 파일까지만 말한다.
- 요구가 에픽으로 나뉘며 사라지는 문제를 다룬 바깥 사례는 검색 한 번으로는 나오지 않았다. GitHub Spec Kit 의 `/analyze`(문서 사이 일관성 검사)가 가장 가까웠으나 원문을 열지 않아 `evidence` 에 넣지 않았다. landscape 조사에서 더 볼 자리다.
~~~~~~

### 조사 2 — orchestrator · R1 · 묶음 2
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#bundle_parts — 배정된 번호의 줄만 고르고 번호 없는 줄이 빠졌다고 알리지 않는다
- 확인 RC2 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#_merge_s6 — render_bundle 이 idx.s6 을 그대로 실어 brief 까지의 사용자 원문은 에픽마다 전부 실린다
- 확인 RC3 — 확인 — plugins/spec-distill/scripts/roadmap_write.py#cmd_update — 바뀐 · 새 에픽의 묶음만 다시 만들어 덮고 손으로 더한 절을 알리지 않는다. 바뀌지 않은 에픽은 그대로다
- 확인 RC4 — 확인 — plugins/spec-distill/references/conducting-step-3.md#### 3. 다음 일 고르기와 보내기 — 「열린 넘김」 은 걸음 7 과 roadmap-ontology 에만 있고, show 는 E3 의 받는 넘김 8개를 이미 낸다(직접 돌림)
- 확인 RC5 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md#- 받는 것: — 받는 넘김 8개 중 7개가 「문서 약속 넷 · 빈 칸 여섯」 한 줄에 줄어 있고 풀이는 E1 묶음 §7 에만 있다. 아키텍처 그림의 크기 · 설명 요구는 없다
- 확인 RC6 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md### 결정 기록 — 컨텍스트 쌓기 뒤의 말을 원문 그대로 적는 줄 꼴이 있다. 이 로드맵과 지휘 맥락 경제 로드맵은 0줄, 로드맵 11개 중 5개에만 줄이 있다
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#replace_epics — 에픽 절만 바꿔 결정 기록은 재분해를 견딘다
- 확인 RC8 — 확인 — plugins/spec-distill/references/conducting.md#지킬 순서 — 설계 대화에서 묶음과 원문을 다시 읽으라는 지시가 이미 있다
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#want = bundle_ids(bundle_text) — 묶음 번호만 세고 설계문서가 있어야 돈다
- 확인 RC10 — 확인 — plugins/spec-distill/references/docreview-profiles/design-doc.md#정답의 출처는 설계문서 frontmatter — 묶음을 정답으로 삼아 설계문서 뒤에 돈다
- 확인 RC11 — 확인 — docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md#### E1 — 걸음 3–7 지시서 · epic-handoff · redecompose · check_bundle_coverage · control_plane 을 예약했다
- 확인 RC12 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md#사용자는 먼저 「리뷰어도 세션으로 옮긴다」 를 골랐고(S10) — 뒤집힌 말의 풀이가 손으로 채운 줄에만 있다
- 확인 RC13 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md#역할 문서 넷 — 지휘 맥락 경제 로드맵이 2026-12-12 에 「leader 와 worker 만 남긴다」 로 줄여 채운 글이 낡았다
- 확인 RC14 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md### 보이기 — 첫 메시지 모양은 superpowers 의 것을 따른다
- 확인 RC15 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E5 — 새 형식을 켜는 일은 E5, 도는 로드맵 옮기기는 R5. 로드맵 11개에 layout 0개. E6 은 옛 형식의 지휘 걸음을 하지 않는다
- 확인 RC16 — 확인 — plugins/spec-distill/references/conducting-resume.md##### 설계 대화 기록 — design-dialog.md 는 그 에픽 설계문서의 입력으로만 적혀 있다(플러그인 전체에서 세 줄)
- 확인 RC17 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#막힘 — — E2–E6 이 다른 로드맵의 머지를 기다린다
- 확인 RC18 — 확인 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md#### 3. 미룬 것 모으고 정하기 — 브랜치 feature/single-spec-conductor 에만 있는 파일이다. 설계문서의 미룸 표만 모으고 머지 준비 전과 로드맵 끝에 확인한다. 설계를 시작할 때 읽기 · 대화에서 한 말의 원문 남기기는 없다
- 확인 RC19 — 확인 — docs/superpowers/intent/2026-12-23-conductor-epic-briefing-intent.md#Q1 — 브랜치 feature/conductor-epic-briefing 에만 있는 파일이다. 설계 질문 전에 설명만 보내고 기다리며, 설명에 「이미 정해진 것」 과 「사용자가 정할 것」 이 들어간다
- «lost-in-conversation» https://arxiv.org/html/2505.06120v1 — 요구를 여러 턴에 나눠 주면 평균 39% 떨어지고 일찍 세운 가정에 기댄다. 본문 초록과 절을 직접 확인했다. 되풀이해 준 조건의 수치(GPT-4o 76.6 · 65.3)는 표에서 확인하지 않았다 (1차 · 확인 2026-12-23) [→ 없음]
- «claude-long-context» https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/long-context-tips — 긴 문서 과제에서 관련 부분을 먼저 인용하게 하라고 권한다. 직접 확인했다. 물음을 끝에 두면 최대 30% 라는 줄은 내 추출에서 찾지 못했다 (1차 · 확인 2026-12-23) [→ 없음]
- «positional-bias» https://arxiv.org/abs/2508.07479 — 가운데가 덜 쓰이는 현상은 입력이 창의 50% 이하일 때 가장 강하다. 초록만 확인했다 (1차 · 확인 2026-12-23) [→ 없음]

## R2

### 지금 이해
로드맵의 「결정 기록」 절은 보통 에픽에 관한 말을 받지 않는다 — 넣으면 형식 오류로 재분해가 멈춘다. 옛 형식에는 진행 중에 한 말을 남길 자리가 없다. 또 「나중 말로 간다」(S4)와 「로드맵 범위가 좁으면 원래 말로 설계한다」(기록 Q6)는 승인으로 범위가 좁아진 경우에 반대 답을 낸다(경로 b).
- 대체됨: 하신 말을 원문으로 적는 절이 로드맵에 이미 있다(RC6) → 그 절은 결정 블록의 완료 신호 전용이라 보통 에픽의 말은 받지 않는다(RC23 · RC24) (조사 3)
→ superseded_words 재개방: 승인으로 좁아진 범위에서 두 규칙이 반대 답을 낸다
- 대체됨: 맹점 조사의 「디자인 지적이 다시 생긴 일은 구현 쪽으로 보인다」 → 2026-12-09 밤 시안을 옮길 때이고 설계문서 첫 커밋은 12-10 22:40 이라 설계 단계다(design-dialog.md 492행 · 899c998cc)
조사 호출 3/60 · 이 라운드 본체 직접 2
밀린 질문 3개 — 진행 중에 한 말을 남길 자리 · 맹점 조사 결과의 처분 · 바깥 사례의 처분
줄인 사실 12개

- 확인 RC23 — 확인 — plugins/spec-distill/scripts/roadmap_model.py#결정 기록: %s 는 %s 블록이라 — 로드맵 사본에 줄을 넣어 parse_roadmap 을 돌렸다. 보통 에픽(E3)의 `결정` 줄은 「bundle 블록이라 기록을 받지 않는다」 오류, 새 종류 `말` 도 형식 오류다. `머지` 줄만 통과하는데 그 줄은 PR 없이 머지했다는 뜻이다. 오류가 있으면 extract_rows 가 멈춰 재분해를 못 한다
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#결정 기록 %s %s — `결정` 줄은 결정 블록을 「끝남」 으로 만드는 완료 신호다. 지금 있는 11줄도 모두 결정 블록의 것이다
- 확인 RC25 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#BUNDLE_FORMAT — 묶음 틀은 §0–§7 이고 결정 기록 · 재분해 이력을 싣는 칸이 없다. 옛 형식 넘김 줄은 묶음만 첨부한다
- 확인 RC26 — 확인 — plugins/spec-distill/references/roadmap-ontology.md#로드맵 — 갱신은 로드맵 수정 PR 로 — 결정 기록은 로드맵 수정 PR 로 고치고 머지는 사용자가 한다. 에픽 worktree 는 origin/HEAD 에서 만들어 머지 전에는 그 말이 안 보인다
- 확인 RC27 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md### 8. 결과물에서 번호 없이 실려 묶음에 빠졌던 줄 — E1 은 자료를 채운 뒤에 되묻기와 바꿔 읽기가 났다. 다시 만들면 이 절이 사라진다고 적혀 있다
- 확인 RC28 — 확인 — plugins/spec-distill/references/epic-handoff.md#압축 요약에 기대지 말고 첨부한 묶음을 다시 읽는다 — 다시 읽기 지시가 모델 등급 · 리뷰 · PR 전 검사 지시와 한 문단에 섞여 있다
- 확인 RC29 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E4.md#**S10** — S10 줄에는 뒤에 S33 으로 바뀌었다는 표시가 없다. 바뀐 사실은 손으로 더한 줄에만 있다
- 확인 RC30 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md### 재분해 이력 — 재분해 원문 칸은 「승인 (권장)」 · 「적는다」 같은 라벨이고 무엇이 바뀌었는지는 모델이 쓴 사유 줄에만 있다
- 확인 RC31 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md#- **S4** ☑ 선택 — 선택으로 받은 말은 짧은 주제와 고른 라벨만 실린다(「싣는다」)
- 확인 RC32 — 확인 — plugins/spec-distill/references/conducting-step-3.md#지휘 소식(상태 · 목록 · 다른 에픽 소식)은 그 메시지에 얹지 않는다 — 첫 메시지에 지휘 소식을 얹지 말라는 문장과, 추천 수락만 이어지면 사용자만 답할 것을 물었는지 다시 보라는 문장이 있다
- 확인 RC33 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#### 2026-12-10 · E1 범위에 — E1 은 12-10 · 12-12 에 바뀌어 지금 묶음은 설계 시작 때의 입력과 다르다. 재현에는 그때 커밋의 판이 필요하다
- 확인 RC34 — 확인 — plugins/spec-distill/references/conducting-resume.md#team 형식에서는 과제 파일의 결정 기록이 그 자리다 — 말을 남기는 자리가 옛 형식과 team 형식에서 다르다

### 다음 결정
OQ4: 사용자가 승인한 로드맵이 원래 한 말보다 좁을 때 무엇을 기준으로 할까 · 추천: 직접 말한 것만 나중 말로 본다

### 질문
로드맵 표를 통째로 승인하면, 그 안에서 모델이 좁게 적은 부분까지 승인한 셈이 된다. E1 이 그랬다. 원래 말은 「서버 · 레포 · 로드맵 · 에픽 · 태스크」 를 잇는 것이었는데 표에는 「에픽 단계를 보이는 화면」 으로 적혀 있었다. 이런 승인도 나중에 한 말로 보고 따를까?
「직접 말한 것만 나중 말로 본다」 — 표 전체 승인으로 좁아진 것은 원래 말로 설계하고 첫 메시지에 알린다. 직접 줄이거나 바꾼 것은 나중 말을 따른다
「승인한 표를 따른다」 — 승인도 나중 말로 본다. 범위는 안 커지지만 E1 같은 일이 다시 생길 수 있다
「갈리면 먼저 묻는다」 — 원래 말과 표가 다를 때마다 첫 메시지 전에 묻는다. 틀리지 않지만 질문이 는다

### 답
→ S5

### 조사 3 — blind_spot_prober · R2 · 묶음 3
~~~~~~
가장 급한 것 하나: 옛 형식 로드맵에서 다른 에픽에 관한 말을 「결정 기록」 줄로 남기면 형식 오류가 된다(RC1). framing 이 「이미 있다」 고 확인한 줄 꼴은 결정 블록 전용이다.

확인 범위
- 레포 주장은 코드와 문서를 읽은 것이고, 실행해 보지는 않았다(셸 도구 없음).
- 웹은 페이지 요약 도구로 읽었다. 2505.06120 은 앞 10만 자까지, 2605.06527 은 초록만 보았다.
- 전제 `P<n>` 목록을 받지 못해 `touches` 는 모두 빈 배열이다. 열린 결정이 없어 `decides` 도 비웠다.
- `supports: current` 는 계약대로 「지금 방향의 위험을 보인다」 는 뜻이다.
- 근거에서 내가 끌어낸 판단은 「추론」 으로 표시했다.

```yaml
hidden_assumptions:
  - assumption: "옛 형식 로드맵에도 진행 중 사용자 말을 에픽별로 적을 자리(결정 기록 줄 꼴)가 이미 있다"
    why_risky: >
      `결정` 줄은 결정 블록만 받는다. 보통 에픽(묶음 · 브랜치)에 적으면 형식 오류이고, 오류가 있으면
      재분해의 표 뽑기가 거부된다. 결정 블록에서는 그 줄이 「끝남」 판정이다. 줄이 있는 로드맵이 11개 중 5개뿐인 것은
      망각이 아니라 이 제약 때문일 수 있다(추론). 옛 형식에서는 자리를 새로 정해야 하고, 그러면
      「새 자료 꼴 · 문서 칸은 먼저 알린다」 는 제약에 걸린다. RC1 · RC2
    evidence: []
  - assumption: "그 에픽 자료에 남기면 다음 설계가 읽는다"
    why_risky: >
      남기기와 읽기 사이가 두 군데 끊겨 있다.
      (1) 묶음 틀에는 로드맵 결정 기록이나 재분해 이력을 싣는 칸이 없고, 옛 형식 넘김 줄은 묶음만 첨부한다. RC3
      (2) 로드맵 결정 기록은 로드맵 수정 PR 로 고치고 머지는 사용자가 한다. 에픽 worktree 는 origin/HEAD 에서 만든다.
      머지 전에 다음 에픽을 열면 그 worktree 에는 그 말이 없다. 「묻지 않고 바로」 가 실제로는 PR 하나와 머지 하나가 된다. RC4
    evidence: []
  - assumption: "실패의 원인은 링크가 빠진 것이다"
    why_risky: >
      E1 은 반례다. 묶음은 설계 전에 손으로 보강됐고 §6 에 사용자 원문이 다 있었으며 지휘자가 전부 읽었다.
      그런데도 되묻고 바꿔 읽었다. 이 사례의 실패는 없음이 아니라 읽은 것을 쓰지 않은 것이다.
      자료를 더 싣거나 「다시 읽어라」 를 더하면 이 갈래는 그대로 남고 읽을 양만 는다.
      두 갈래(자료에 없음 / 있는데 안 씀)를 따로 세지 않으면 엉뚱한 쪽을 고친다. RC5 · RC6
    evidence:
      - url: "https://arxiv.org/html/2507.11538v1"
        supports: current
        claim: "지시 수가 늘면 모델의 오류가 누락 쪽으로 크게 기운다. 가장 좋은 모델도 지시 500개에서 정확도 약 68% 다. 키워드 넣기 과제라 설계 대화에 그대로 옮길 수는 없다"
        touches: []
        decides: []
      - url: "https://arxiv.org/html/2505.06120v1"
        supports: both
        claim: "앞 턴의 말을 되풀이해 주면(recap · snowball) 나아지지만 처음부터 한 번에 다 준 경우에는 못 미친다. 모델은 이른 가정에 기대고 첫 턴과 마지막 턴에 치우쳐 가운데 턴을 놓친다"
        touches: []
        decides: []
  - assumption: "지휘자가 한 말을 먼저 모으고 스스로 확인하면 빠진 것이 드러난다"
    why_risky: >
      모으는 쪽과 빠짐을 보는 쪽이 같은 모델 · 같은 읽기다. 목록에 없는 것은 확인할 때도 안 보인다.
      conductor-epic-briefing 이 그 목록을 「이미 정해진 것」 으로 쓰면 누락이 확정된 사실처럼 보이고,
      사용자가 빠진 것을 기억해 내야 한다 — 없애려던 부담이 되돌아온다(추론).
    evidence:
      - url: "https://arxiv.org/html/2506.11440v1"
        supports: current
        claim: "원본과 고친 본을 나란히 줘도 빠진 것을 찾는 점수는 최고 모델이 F1 71.2% 이고 GitHub PR 영역은 40.0% 다. 빠진 자리에 표시를 두면 크게 나아지고, 추론을 늘린 이득은 약 7.9% 로 작다"
        touches: []
        decides: []
  - assumption: "「나중 말로 간다」 와 「로드맵 범위가 좁으면 원래 한 말을 기준으로 한다」 는 함께 설 수 있다"
    why_risky: >
      좁아진 범위를 사용자가 승인했으면 그 승인이 나중 말이다. 분해안 승인 · 재분해 승인 · brief 리뷰의 선택이 모두 그렇다.
      두 규칙이 반대 답을 내고, 원래 말을 기준으로 하면 사용자가 접은 것을 되살린다.
      모델이 줄인 것과 사용자가 줄인 것을 가르는 기준이 framing 에 없다. RC7 · RC8
    evidence:
      - url: "https://arxiv.org/abs/2605.06527"
        supports: current
        claim: "모델은 바뀐 근거를 찾아내고도 그에 맞게 행동하지 못하는 일이 잦다(최고 모델 정확도 55.2%). 뒤 말이 앞 말을 대놓고 부정하지 않는 충돌이 특히 어렵다"
        touches: []
        decides: []
  - assumption: "사용자 원문 줄은 그것만으로 뜻이 통한다"
    why_risky: >
      S 줄 상당수는 선택지 라벨이고 물은 문장이 없다(「싣는다」 · 「이대로 닫는다」). 재분해 이력의 원문도 「적는다」 같은 라벨이다.
      무엇에 대한 답인지는 모델이 쓴 주제나 사유 줄에만 있다. 원문 그대로 옮겨도 바꿔 읽기가 남는다.
      앞으로 남길 말에도 직전 질문이나 맥락이 붙지 않으면 같은 일이 생긴다. RC8 · RC9
    evidence: []
  - assumption: "범위를 설계 시작 ~ 끝으로 잡으면 지적한 사례를 덮는다"
    why_risky: >
      「며칠 뒤 화면을 옮기면서 디자인 지적이 다시 생겼다」 는 설계 뒤, 구현 쪽에서 난 일로 보인다.
      범위에서 뺀 길이라 이 일이 끝나도 재발할 수 있다. 사용자가 이 제외를 알고 고른 것인지 확인할 값이 있다.
    evidence: []

failure_modes:
  - mode: "과교정 — 다시 묻지 않으려다 물어야 할 것까지 답이 있는 것으로 친다"
    trigger: >
      라벨 하나를 넓게 읽어 「이미 답함」 으로 분류할 때. 원문에는 반대 요구도 있다 —
      S13 「뭐를 만들지와 UX … 깊게 나랑 잡아가자」, OQ5 「유추 금지」. 지금 지시서에도 사용자만 답할 물음을 물었는지
      다시 보라는 문장이 있다. 되묻기는 눈에 띄지만 잘못된 확신은 설계문서까지 조용히 간다. RC10
    evidence:
      - url: "https://arxiv.org/html/2505.06120v1"
        supports: current
        claim: "모델은 이른 턴에 가정을 세워 서둘러 답을 내고 그 틀린 시도에 계속 기댄다"
        touches: []
        decides: []
  - mode: "첫 메시지가 상태 보고가 된다"
    trigger: >
      범위 차이 · 바뀐 말 · 남긴 곳 알림이 첫 메시지에 겹치고 에픽 설명까지 붙을 때.
      지금 지시서는 지휘 소식(상태 · 목록 · 다른 에픽 소식)을 그 메시지에 얹지 말라고 한다.
      그 문장을 함께 고치지 않으면 지시 둘이 부딪힌다. RC10
    evidence: []
  - mode: "전후 비교가 나아졌다고 잘못 말한다"
    trigger: >
      (1) 앞뒤를 한 번씩만 돌릴 때. (2) 지금 판의 E1.md 를 재료로 쓸 때 — 12-10 · 12-12 재분해로 범위와 넘기는 것이 바뀌어
      E1 설계 때 없던 답이 들어 있다. (3) 재현 세션이 사용자 메모리를 읽을 때 — 메모리 색인에 이 로드맵 무렵의 교훈
      (「무엇을 만들지 · UX 는 사용자와 깊게」 2026-12-06 · 「레퍼런스 조사를 우리 조건으로 좁히지 말 것」)이 이미 있다.
      (4) 고친 지침을 E1 사례로 다듬고 같은 E1 로 잴 때. RC11
    evidence:
      - url: "https://arxiv.org/html/2602.07150v1"
        supports: current
        claim: "한 번 돌린 점수는 어느 실행을 고르느냐에 따라 2.2~6.0%p 달라지고 온도 0 에서도 흔들린다. 작은 차이를 견주려면 여러 번 돌려야 한다. 코딩 벤치마크 수치라 필요한 횟수를 그대로 옮길 수는 없다"
        touches: []
        decides: []
  - mode: "옛 형식을 고친 것이 재분해 한 번에 사라진다"
    trigger: >
      아직 시작하지 않은 에픽의 묶음에 빠진 말을 손으로 채운 뒤 그 에픽 행이 바뀌는 재분해가 돌 때.
      생성기가 묶음을 통째로 다시 쓰고 알리지 않는다. E1 묶음 스스로 「다시 만들면 이 절은 사라진다」 고 적어 두었다. RC5 · RC12
    evidence: []
  - mode: "두 형식에 한 문장을 쓰면 한쪽에서 틀린다"
    trigger: >
      남기는 자리가 다르다. team 은 과제 INTENT.md 의 결정 기록이고 과제 브랜치 유무에 따라 어느 브랜치에 쓸지도 갈린다.
      옛 형식은 그런 자리가 없다(RC1). 지휘 맥락 경제 E5 가 새 형식을 기본으로 켜면 옛 형식 전용 수리는 수명이 짧다. RC13
    evidence: []
  - mode: "지시가 하나 더 붙어 있는 지시와 함께 묻힌다"
    trigger: >
      같은 뜻의 문장이 이미 여러 문서에 있는데 또 더할 때. 넘김 줄은 설계 · 리뷰 · 모델 등급 · PR 전 검사까지 한 문단에 담고 있다.
      새 문장보다 있는 문장을 바꾸거나 첫 메시지 바로 앞에서 할 행동 하나로 만드는 쪽이 이 위험이 작다(추론). RC6
    evidence:
      - url: "https://arxiv.org/html/2507.11538v1"
        supports: current
        claim: "지시 밀도가 오르면 지시 준수가 떨어지고, 150~200개 구간에서는 뒤에 놓인 지시를 더 자주 어긴다"
        touches: []
        decides: []

confidence: 0.8

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/roadmap_model.py"
    anchor: "if (r[\"kind\"] == \"결정\") != (kinds.get(r[\"block\"]) == \"decision\"):"
    line: 499
    claim: "`결정` 줄은 decision 블록만, `머지` 줄은 그 밖의 블록만 받는다. 보통 에픽에 `결정` 줄을 적으면 errors 에 들어가고, roadmap_render.py 의 extract_rows 는 errors 가 있으면 TableError 로 멈춘다"
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "b[\"stage\"], b[\"reason\"] = \"끝남\", \"결정 기록 %s %s\""
    line: 971
    claim: "decision 블록의 `결정` 줄은 그 블록을 「끝남」 으로 만든다. 말을 남기는 자리가 아니라 완료 신호다"
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "BUNDLE_FORMAT"
    line: 380
    claim: "묶음 틀은 §0~§7 이고 로드맵의 결정 기록 · 재분해 이력을 싣는 칸이 없다. epic-handoff.md 의 옛 형식 넘김 줄은 묶음을 첨부하고 로드맵에서는 이 에픽 블록의 흐름 · 산출물 칸만 가리킨다"
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/references/roadmap-ontology.md"
    anchor: "로드맵 — 갱신은 로드맵 수정 PR 로"
    line: 30
    claim: "결정 기록 줄은 로드맵 수정 PR 로 고친다. redecompose.md §6 은 로드맵 수정 PR 도 스위트 대조를 거치고 사용자가 머지한다고 하고, conducting-step-3.md 는 에픽 worktree 를 origin/HEAD 에서 만든다"
    touches: []
    decides: []
  - id: RC5
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md"
    anchor: "## 8. 결과물에서 번호 없이 실려 묶음에 빠졌던 줄"
    line: 436
    claim: "2026-12-07 에 사용자 결정 「묶음을 보강하고 시작」 으로 빠진 줄을 손으로 더했고, 생성기가 다시 만들면 이 절이 사라진다고 적혀 있다. 「레퍼런스들도 반드시 찾도록 하고」 는 §6 S6(369줄)에 있다"
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/references/epic-handoff.md"
    anchor: "압축 요약에 기대지 말고 첨부한 묶음을 다시 읽는다"
    line: 7
    claim: "다시 읽기 · 확정 항목 다시 묻지 않기 지시가 이미 있고, 모델 등급 · 리뷰 · PR 전 검사 지시와 한 문단에 섞여 있다. conducting.md 9줄에도 설계 대화에서 묶음과 원문을 다시 읽으라는 문장이 있다"
    touches: []
    decides: []
  - id: RC7
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E4.md"
    anchor: "OQ2 [해결 ⟨S33⟩]"
    line: 371
    claim: "리뷰어를 세션으로 옮기는 일은 S10 에서 S33 으로 사용자가 직접 좁혔다. §6 의 S10 줄 자체에는 바뀌었다는 표시가 없고, 바뀐 사실은 OQ2 줄과 손으로 더한 풀이 노트에 있다"
    touches: []
    decides: []
  - id: RC8
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md"
    anchor: "## 재분해 이력"
    line: 74
    claim: "분해안과 재분해가 사용자 승인으로 남아 있지만 원문 칸은 「승인 (권장)」 · 「이대로 고친다 (추천)」 · 「적는다」 같은 라벨이고, 바뀐 내용은 모델이 쓴 사유 줄에만 있다. redecompose.md §5 가 라벨을 그대로 넘기라고 정한다"
    touches: []
    decides: []
  - id: RC9
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md"
    anchor: "- **S4** ☑ 선택 (R1 — 레포 사실을 근거로 실을까):"
    line: 364
    claim: "☑ 선택 S 줄은 괄호 안 짧은 주제와 고른 라벨만 싣고 질문 전문과 다른 선택지는 싣지 않는다. S1 안의 framing 질문 기록은 질문과 선택지를 함께 싣는다"
    touches: []
    decides: []
  - id: RC10
    path: "plugins/spec-distill/references/conducting-step-3.md"
    anchor: "지휘 소식(상태 · 목록 · 다른 에픽 소식)은 그 메시지에 얹지 않는다"
    line: 6
    claim: "첫 메시지에 지휘 소식을 얹지 말라는 문장과, 답이 추천 수락으로만 이어지면 사용자만 답할 수 있는 물음을 물었는지 다시 보라는 문장이 같은 문단에 있다"
    touches: []
    decides: []
  - id: RC11
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md"
    anchor: "### 2026-12-10 · E1 범위에 그림 자리 · 함께 보는 목록 · 세션의 실제 모델과 추론 강도 표시를 더하고"
    line: 80
    claim: "E1 은 12-07 첫 로드맵 뒤 12-10 과 12-12 에 범위 · 넘기는 것이 바뀌었다. 지금 E1.md 는 E1 설계를 시작할 때의 입력과 다르므로 재현에는 그때 커밋의 판이 필요하다"
    touches: []
    decides: []
  - id: RC12
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "text = R.render_bundle(new[i], idx, roadmap_rel, brief_rel, audit_rel)"
    line: 493
    claim: "옛 형식 재분해는 바뀐 에픽의 묶음을 brief 에서 다시 지어 통째로 덮어쓴다. 손으로 더한 절을 보존하거나 알리는 코드가 이 갈래에 없다"
    touches: []
    decides: []
  - id: RC13
    path: "plugins/spec-distill/references/conducting-resume.md"
    anchor: "team 형식에서는 과제 파일의 결정 기록이 그 자리다"
    line: 80
    claim: "설계 대화 기록의 자리는 옛 형식이 옮김 폴더의 design-dialog.md, team 형식이 과제 INTENT.md 의 결정 기록이다. team-files.md 34줄은 INTENT.md 를 과제 브랜치가 생기기 전에는 기본 브랜치, 뒤에는 과제 브랜치 끝에서 읽는다고 정한다"
    touches: []
    decides: []
```

framing 을 무너뜨릴 수 있는 순서
1. 남기는 자리: 옛 형식에는 보통 에픽의 말을 받는 줄이 없고, 적어도 설계 입력으로 이어지지 않는다(RC1~RC4).
2. 원인: E1 은 자료가 있었는데 쓰지 않은 사례라, 링크를 고치는 것만으로는 첫 메시지가 나아진다는 근거가 없다(RC5 · RC6).
3. 규칙 충돌: 사용자가 승인해 좁힌 범위에서 「나중 말」 과 「원래 한 말」 이 반대 답을 낸다(RC7 · RC8).
4. 검증: 그때 판의 자료 · 메모리 차단 · 여러 번 돌리기가 없으면 전후 비교는 증거가 되지 못한다(RC11).

확인하지 못한 것
- E1 당시 대화 기록은 보지 않았다. 되묻기와 바꿔 읽기의 구체 내용은 framing 의 서술을 그대로 받았다.
- 다른 로드맵의 묶음은 열어 보지 않았다. 원인 진단은 artifact-dashboard 한 사례에 기댄다.
~~~~~~

### 조사 3 의 확인 — orchestrator · R2
- «absence-bench» https://arxiv.org/html/2506.11440v1 — 원본과 고친 본을 함께 줘도 빠진 것을 찾는 F1 은 가장 좋은 모델 평균 71.2 · GitHub PR 40.0 이고, 빠진 자리에 표시를 두면 평균 35.7% 오른다. 본문에서 확인했다. 2025년 모델의 값이다 (1차 · 확인 2026-12-23) [→ 없음]
- «stale-memory» https://arxiv.org/abs/2605.06527 — 바뀐 근거를 찾아도 그에 맞게 행동하지 못하는 틈이 크다(최고 55.2%). 초록만 확인했다 (1차 · 확인 2026-12-23) [→ OQ4]
- «agentic-eval-noise» https://arxiv.org/html/2602.07150v1 — 한 번 돌린 점수는 2.2–6.0%p 흔들린다. 본문에서 확인했다. 코딩 벤치마크의 값이다 (1차 · 확인 2026-12-23) [→ 없음]
- «many-instructions» https://arxiv.org/html/2507.11538v1 — 지시 500개에서 가장 좋은 모델의 정확도 68%, 앞쪽 지시에 치우친다. 본문에서 확인했다. 낱말 넣기 과제다 (1차 · 확인 2026-12-23) [→ 없음]

### 조사 5 — orchestrator · R2 · 묶음 4
- 확인 RC20 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#index_brief — 묶음 §3 의 열린 질문 줄은 결과물 §3 이 아니라 §0 결정 목록에서 온다. 그래서 §3 에 적힌 「해결: <답>」 이 묶음 §3 에 실리지 않고 `[해결 ⟨S9⟩]` 표시와 질문만 남는다. 답의 원문은 묶음 §6 의 그 S 를 찾아가야 보인다
- 확인 RC21 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E5.md### 3. 열린 질문 — 설계를 시작하지 않은 에픽 16개(로드맵 5개)를 스크립트로 쟀다. 결과물 §3 에 답이 적힌 해결 질문이 묶음에 68번 실렸고, 답이 묶음 §3 에 함께 있는 것은 36, 묶음 어디든 있는 것은 47 이다. 답이 어디에도 없는 21번은 지휘 맥락 경제 R5(5) · obvious-tradeoff-text E6(2) · E7(2) · E10(3) · E11(3) · qg-rethink E5(6)다. 가장 새 로드맵 skill-size-compaction 은 §0 에 답까지 적혀 있어 36번 모두 실렸다(답 앞 20자 대조)
- 확인 RC22 — 확인 — plugins/spec-distill/scripts/control_plane.py#epic_view — `show` 를 에픽 16개에 돌렸다. 받은 넘김 합계 105개, 가장 많은 곳은 R5 의 53개다. 로드맵 머리말이 막힘으로 세운 에픽은 skill-size-compaction E2–E6 다섯이다
- 대체됨: 앞 지휘자가 잰 「열린 질문 79줄 중 79줄이 묶음에 없다」 → 같은 잣대(줄 앞 40자)로는 구분 기호가 달라 모든 로드맵에서 전부 없음으로 나온다. 줄 수로 읽지 않고 「해결된 답이 빠졌는가」 로 다시 쟀다 (조사 5)

## R3

### 지금 이해
진행 중에 한 말을 에픽별로 쌓아 두는 목록은 이미 있다. 빠진 것은 그 목록에 사용자 말을 쌓으라는 지시와 설계를 시작할 때 읽는 걸음이다. 바깥 도구 가운데 BMAD 가 가장 가깝고, 읽은 것을 쓰게 하는 방법을 직접 견준 연구는 없다(경로 a).
- 대체됨: 「옛 형식에는 진행 중에 한 말을 남길 자리가 없다」(R2) → 로드맵 파일에는 없지만 이 기계의 지휘 상태에 `쌓인 기록` 이 있다(RC35 · RC36) (조사 6)
조사 호출 3/60 · 이 라운드 본체 직접 1
밀린 질문 2개 — 다시 해 볼 때 무엇이 나오면 실패로 볼지 · 다른 작업들과의 순서와 채울 대상
줄인 사실 14개

- 확인 RC35 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_flush — 이 기계의 지휘 상태에 `쌓인 기록`(에픽 · 절 · 글) 목록이 있고 `ledger add` 로 쌓고 `ledger flush` 가 그 에픽 설계문서의 `## 지휘 기록`(team 형식은 과제 파일의 결정 기록)으로 옮긴다
- 확인 RC36 — 확인 — plugins/spec-distill/references/conducting-step-3.md#ledger flush — 이 목록을 쓰라는 지시는 하위 agent 가 그 브랜치에서 일하는 동안의 기록과 넘김 확인뿐이다. 다른 에픽에 관한 사용자 말을 쌓으라거나 설계를 시작할 때 읽으라는 지시는 없다
- 확인 RC37 — 확인 — plugins/spec-distill/scripts/control_plane.py#def epic_view — 에픽 하나를 보이는 `show` 는 쌓인 기록을 보이지 않는다. dashboard E4 에 쌓인 줄이 하나 있는데 출력에 없다(2026-12-23 돌려 봄). 지금 이 목록에 있는 설계 전 에픽의 줄은 다른 리더가 보낸 알림이다
- 확인 RC38 — 확인 — plugins/spec-distill/references/conducting-resume.md#설계 대화 기록 — 한 에픽의 설계 대화는 옮김 폴더의 design-dialog.md 에 사용자 말 원문으로 남긴다. 이 이름은 plugins 에 세 줄뿐이고 읽거나 확인하는 스크립트는 없다
- 확인 RC39 — 확인 — docs/superpowers/specs/2026-11-29-remove-cold-read-design.md#모델의 발전으로 냉독이 필요 없어졌음 — 새 agent 에게 문서를 읽혀 이해를 대조하던 단계를 사용자가 2026-11-29 에 뺐다. 이유는 「모델의 발전으로 냉독이 필요 없어졌음」 이다
- 확인 RC40 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#def check — 번호 대조는 설계문서의 표만 보고, 나중에 대화로 한 말은 번호가 없어 잡지 못한다. 원문 대조 표는 team 형식에서만 읽고 빠져도 알림뿐이다

### 다음 결정
OQ5: 진행 중에 한 말을 어디에 남길까 · 추천: 있는 목록에 쌓고 다음 PR 에 올린다
OQ6: 읽은 말을 실제로 쓰게 하는 방법 · 추천: 말마다 쓴 자리를 적는다
OQ7: 맹점 조사가 낸 위험 열을 설계 조건으로 받을까 · 추천: 모두 받는다
OQ8: 바깥 사례에서 무엇을 가져올까 · 추천: 방식만 가져온다

### 질문
OQ5 본문 — 한 에픽을 하다가 다른 에픽에 관해 한 말을 어디에 남길까. 이 컴퓨터에 에픽별로 줄을 쌓는 목록이 이미 있지만, 설계를 시작할 때 읽지 않는다.
「있는 목록에 쌓고 다음 PR 에 올린다」 — 바로 남고 새 파일이 없다. 올리기 전까지 다른 컴퓨터에서는 안 보인다
「말할 때마다 PR 로 올린다」 — 어디서나 보인다. 말 한마디마다 머지할 PR 이 생긴다
「이 컴퓨터에만 둔다」 — 가장 간단하다. 컴퓨터를 바꾸거나 폴더를 지우면 사라진다
OQ6 본문 — E1 은 자료를 다 읽고도 답한 것을 다시 물었다. 읽은 말을 실제로 쓰게 하려면 어떻게 할까.
「말마다 쓴 자리를 적는다」 — 첫 메시지 전에 그 에픽에 관한 말을 원문으로 뽑고, 하나하나 어디에 반영했는지 적는다. 스스로 놓친 것은 못 잡을 수 있다
「따로 확인하는 담당도 둔다」 — 위에 더해 다른 agent 가 원문과 견준다. 에픽마다 토큰이 더 들고, 2026-11-29 에 뺀 냉독과 비슷하다
「지시 문장만 고친다」 — 가장 가볍다. 비슷한 지시가 이미 있는데도 E1 에서 놓쳤다
OQ7 본문 — 숨은 위험 열 가지를 설계가 꼭 다룰 조건으로 받을까. 대표 넷: 자료에 없음과 있는데 안 씀을 나눠 고친다 · 고른 답은 질문과 함께 남긴다 · 꼭 물을 것까지 답한 것으로 치지 않는다 · 첫 메시지가 상태 보고가 되지 않게 한다.
「모두 받는다」 — 설계가 위험마다 막는 방법이나 안 막는 이유를 적는다
「대표 넷만 받는다」 — 설계가 가벼워진다. 나머지 여섯은 참고로만 남는다
「참고로만 둔다」 — 설계가 자유롭다. 같은 문제가 다시 생겨도 걸러지지 않을 수 있다
OQ8 본문 — 비슷한 일을 하는 공개 도구를 찾았다. 가장 가까운 BMAD(MIT, 별 5만 7천)는 에픽을 다듬기 전에 원천을 다 읽고, 덧붙이기만 하는 기록을 두고, 충돌은 양쪽을 보인다. 무엇을 가져올까.
「방식만 가져온다」 — 세 방식을 지금 지휘 절차에 맞춰 쓴다. 고치는 일은 우리 몫이다
「BMAD 를 들여온다」 — 도구를 그대로 쓴다. 로드맵 · 에픽 형식이 달라 지휘 절차를 많이 바꿔야 한다
「가져오지 않는다」 — 레포 안의 것만으로 만든다. 이미 쓰이는 방식을 놓칠 수 있다

### 답
→ S6 · S7 · S8 · S9

### 조사 4 — open_researcher · R3 · 묶음 3
~~~~~~~~
확인한 날은 모두 2026-12-23. `<open_decisions>` 가 비어 있어 `decides` 는 전부 빈 배열이다.

**읽을 때 주의**
- 웹 페이지 대부분은 WebFetch 의 작은 모델이 요약한 답으로 읽었다. 「전문」 이라 적은 것만 원문을 직접 읽었다. 결정에 쓸 인용은 V1 때 원문으로 다시 보는 것이 맞다.
- GitHub 릴리스 페이지에 연도가 나오지 않는다. 아래 「2026」 은 추정이다.

## 먼저 볼 것 (근거는 아래 yaml)
1. **도구의 확인은 대개 문서가 나온 뒤, 문서끼리의 대조다.** 사용자 대화 원문과 견주는 단계는 어느 공식 문서에서도 찾지 못했다. 찾은 것 중 예외에 가까운 것은 BMAD v7 이다.
   - 설계 전에 원천을 한 번에 다 읽는다.
   - 덧붙이기만 하는 기록(`.memlog.md`)을 결정의 정본으로 둔다.
   - 충돌은 조용히 고르지 않고 양쪽을 보인다.
   - 승인 전에 새 맥락의 하위 agent 가 원천과 대조한다.
2. **이 문제를 직접 잰 연구가 있다.** SWE-Interact 는 실패한 실행의 약 1/3 에 「앞에서 받은 요구를 잊음」 을 붙였다. SpecPath 는 같은 최종 요구라도 바뀐 이력이 다르면 약 36% 가 한 번은 실패했다고 한다. SpecPath 가 제안한 「요구 장부」 는 **시험하지 않은 가설**이다.
3. **따로 띄운 검토자의 이득은 약하게만 확인됐다.** v1 의 「새 세션 검토가 낫다」 는 v2(2026-10-01)에서 줄었다. 같은 세션 1회 검토와의 차이는 유의하지 않다.
4. **빠진 것 찾기는 LLM 이 특히 약하다**(AbsenceBench). 빠진 자리를 표시해 주면 크게 나아진다.
5. **레포에 이미 겹치는 장치가 있다.** 번호 대조 · 원문 대조 표, `design-dialog.md`, 그리고 사용자 결정으로 걷어낸 「냉독」 이다(RC1–RC7).

## 도구 비교 — (가) 언제 · (나) 무엇과 무엇 · (다) 대화 중 말 · (라) 누가
| 도구 | 가 | 나 | 다 | 라 |
|---|---|---|---|---|
| Spec Kit clarify | spec 뒤, plan 앞 | spec 과 모호함 분류 | spec 의 `## Clarifications` / `### Session 날짜` 에 Q→A. 본문에도 반영하고 어긋나는 옛 글은 바꿔 씀 | 명령을 돌리는 같은 agent |
| Spec Kit analyze | tasks 뒤 | spec · plan · tasks · constitution | 대화는 대조하지 않음 | 같은 agent, 읽기 전용 |
| Spec Kit checklist | spec 뒤 | 요구 글의 품질. 항목 80% 이상에 출처 표시 | 해당 없음 | 체크는 사람 리뷰어 몫 |
| Spec Kit converge | implement 뒤 | spec · plan · tasks 와 코드 | 해당 없음 | 같은 agent |
| Kiro Analyze Requirements | requirements 뒤, design 앞 | 요구끼리의 모순 · 빈틈 | 답하면 `requirements.md` 갱신. steering 은 파일을 만들어야 남음 | LLM 이 논리식으로 옮기고 SMT 풀이기가 판정 |
| OpenSpec explore / verify | 변경 전 / 구현 뒤 | verify 는 구현과 변경 문서 | explore 의 말은 청하거나 수락하지 않으면 대화에만 남음 | 같은 agent 로 보임(확인 못 함). 보관을 막지 않음 |
| BMAD v7 PO(Sofia) | 에픽 다듬기 전에 원천 읽기, 승인 · 실행 · 마감 전에 검증 | 에픽 · 티켓과 `sources:` · PRD 번호 · 결정 | `.memlog.md`(덧붙이기만, 나중 항목이 앞을 대체) | 새 맥락 하위 agent + `tickets.py trace` |
| Taskmaster | 문서에서 확인 단계를 못 찾음 | PRD 를 tasks.json 으로 옮김. 되짚는 연결 서술 없음 | `update` 가 뒤 task 를 다시 씀 | 해당 없음 |
| RTM(NASA SWE-052) | 페이지에 시점 없음 | 상위 요구 ↔ 소프트웨어 요구 ↔ 설계 ↔ 검증, 양방향 | 해당 없음 | 프로젝트 관리자 |

## 후보 정보 여섯
| | 공식 | 쓰임(단위) | 유지 | 안정 단계 | 실행 · 닿는 것 / 보안 공지 | 라이선스 |
|---|---|---|---|---|---|---|
| Spec Kit | GitHub 조직 | 별 156.6k | 1.5.1 (12-15) | 1.x, 시험판 표시 없음 | 레포에 명령 파일을 깔고 확장 훅 실행 / 게시된 공지 없음 | MIT |
| OpenSpec | Fission-AI 본 레포 | 별 77.7k · npm 주 1,979,045 | 2.4.2 (12-21) | 2.x | Node 22.20 이상, 익명 사용 통계 기본 켬(끌 수 있음) / 공지 없음 | MIT |
| BMAD | 본 레포 | 별 57.2k · npm 주 28,334 | 7.3.0 (12-23) | 7.x, v6 에서 옮기기 필요 | Node 22 이상 · uv · 파이썬 스크립트 / 공지 없음 | MIT |
| Taskmaster | 본 레포 | 별 28.6k · npm 주 14,352 | 마지막 판 0.43.1 (03-31), 마지막 push 2026-12-15 | 0.x | MCP 서버 · CLI, 모델 API 키 / 공지 없음 | MIT + Commons Clause(그 자체의 판매 · 호스팅 · 경쟁 제품 금지) |
| Kiro | 제품 공식 문서 | 확인 못 함 | 문서 갱신 2026-12-15 · 12-21 | 확인 못 함 | 별도 IDE · CLI / 확인 못 함 | 확인 못 함 |

「공지 없음」 은 각 레포의 GitHub 보안 공지 페이지가 비었다는 뜻이다. 취약점이 없다는 뜻이 아니다. npm 수는 12-16~12-22 이고 자동 설치가 섞인다.

```yaml
evidence:
  # --- 1. 도구와 관례 ---
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md"
    supports: both
    claim: "clarify 는 plan 앞에서 돈다. 질문은 세션 통틀어 최대 5개이고 하나씩 묻는다. 답은 spec 의 `## Clarifications` 아래 `### Session YYYY-MM-DD` 에 Q→A 로 적고 본문에도 반영하며, 어긋나는 옛 글은 남기지 않고 바꾼다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "레포가 쓰지 않음", latest: "1.5.1 (12-15)"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/analyze.md"
    supports: both
    claim: "analyze 는 tasks.md 가 나온 뒤에만 돈다. spec · plan · tasks · constitution 을 읽기 전용으로 대조해 요구마다 task 가 있는지 표로 낸다. 사용자 대화 원문은 대조 대상이 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/checklist.md"
    supports: alternative
    claim: "checklist 는 요구 글의 품질을 보는 「unit tests for requirements writing」 이다. 항목 80% 이상에 출처 표시를 요구하고, 체크 표시는 agent 가 아니라 리뷰어의 몫이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/converge.md"
    supports: alternative
    claim: "converge 는 구현 뒤 spec · plan · tasks 와 코드를 대조해 missing · partial · contradicts · unrequested 로 가르고, 남은 일을 tasks.md 끝에 덧붙인다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://kiro.dev/docs/specs/analyze-requirements/"
    supports: alternative
    claim: "Kiro 는 요구 문서가 나온 뒤 설계 전에 요구 전체를 놓고 충돌 · 모호함 · 빈틈을 찾는다. 찾은 것마다 질문으로 보이고 답하면 requirements.md 를 고친다. 상위 문서나 대화와의 대조가 아니라 요구끼리의 점검이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "레포가 쓰지 않음", latest: "문서 갱신 2026-11-17"}
    certainty: confirmed
  - url: "https://kiro.dev/blog/deep-spec-analysis/"
    supports: alternative
    claim: "그 분석은 LLM 이 명세를 논리식으로 옮기고 SMT 풀이기가 결과를 낸다. 검색 요약으로만 확인했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://kiro.dev/docs/steering/"
    supports: alternative
    claim: "steering 은 늘 싣기 · 파일 맞을 때 · 손으로 · 설명 맞을 때의 네 방식으로 실리는 마크다운이다. 채팅에서 한 말은 그 자리의 방향 지시이고, 남기려면 steering 파일을 만들라고 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/commands.md"
    supports: both
    claim: "explore 는 청하거나 제안을 수락하지 않으면 아무것도 쓰지 않아 나눈 말이 대화에만 남는다. verify 는 구현과 변경 문서를 완전성 · 정확성 · 일관성으로 대조하지만 보관을 막지 않고, 기본 프로필에 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "레포가 쓰지 않음", latest: "2.4.2 (12-21)"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/method/bmad-agent-po/references/spec.md"
    supports: alternative
    claim: "BMAD 의 에픽 다듬기는 대화 전에 입력과 연결된 sources · companions 를 한 번에 읽는다. 번호는 글자 그대로 옮긴다. memlog 가 결정과 번호의 정본이고 나중 항목이 앞을 대체한다. 충돌은 양쪽을 보이고 「never pick a winner silently」 라고 적는다. 무게 있는 원천 주장은 모두 티켓이나 곁 문서에 닿아야 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "레포가 쓰지 않음", latest: "7.3.0 (12-23)"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/method/bmad-agent-po/references/validate.md"
    supports: alternative
    claim: "에픽 · 티켓 묶음의 승인 전, 다듬은 티켓의 실행 전, 묶음의 마감 전에 새 맥락 하위 agent 가 검증한다. 하위 agent 는 범위에 맞는 파일만 받고 sources 도 받는다. 사용자가 거절해 Decision 으로 적힌 제안은 새 근거 없이는 다시 올리지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/method/bmad-agent-po/scripts/memlog.py"
    supports: alternative
    claim: ".memlog.md 는 티켓 옆에 두는, 덧붙이기만 하는 시간순 기록이다. 항목에 종류(decision · direction · assumption 등)와 말한 사람을 달 수 있고, 고치거나 지우는 명령이 없다. 문서는 여기서 끌어낸다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/docs/reference/ticket-tree.md"
    supports: alternative
    claim: "`tickets.py trace` 가 선언된 요구 · 불변식 · OKR 과 스토리의 covers 칸 등을 스크립트로 맞춘다. 번호를 끝까지 유지하는 것은 7.2.0 (12-04) 릴리스의 주제다. 번호 연결의 확인이지 뜻이 맞는지의 확인은 아니다(뒤 문장은 조사자의 해석)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/eyaltoledano/claude-task-master/main/docs/tutorial.md"
    supports: alternative
    claim: "PRD 를 tasks.json 으로 옮기고, 바뀌면 update 가 뒤 task 를 다시 쓴다. task 가 PRD 의 어느 자리에서 왔는지나 PRD 를 다 덮었는지 확인하는 단계는 이 문서에 없다. 다른 문서에 있는지는 보지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "레포가 쓰지 않음", latest: "0.43.1 (03-31)"}
    certainty: uncertain
  - url: "https://swehb.nasa.gov/x/moHeB"
    supports: both
    claim: "NASA SWE-052 는 상위 요구 · 소프트웨어 요구 · 설계 · 코드 · 검증 사이의 양방향 추적을 수행 · 기록 · 유지하라고 하고 책임을 프로젝트 관리자에게 둔다. 이 페이지에 확인 시점과 부모 없는 요구의 처리는 없다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ESEM.2026.84"
    supports: current
    claim: "공개 레포 PR 의 명세 산출물(주로 이슈 · 티켓 참조)의 품질은 결함(p=0.164)도 재작업(p=0.860)도 예측하지 못했다. 스펙 주도 도구 자체의 효과는 시험되지 않았다고 저자가 적는다. 검색 요약으로만 확인했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://arxiv.org/abs/2608.25202"
    supports: both
    claim: "스펙 주도 개발의 실제(실무자 21명 면담 · 레포 266개): agent 행동이 더 믿을 만해졌다고 하면서 계획 · 검토 비용이 늘었다고 한다. 명세와 코드의 확인은 이어서가 아니라 주로 변경을 마칠 때 했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # --- 2. 읽은 지시를 쓰게 하는 방법과 잰 근거 ---
  - url: "https://arxiv.org/html/2606.30573v1"
    supports: both
    claim: "SWE-Interact: 요구를 여러 턴에 나눠 주면 해결률이 떨어진다(예: Opus 4.8 50.7% → 26.7%). 실패 287건을 살핀 결과 붙인 표지의 약 1/3 이 「앞 턴의 요구를 잊음」, 약 14% 가 잘못 읽음 · 나쁜 가정이다. 막는 방법은 시험하지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2608.09799v1"
    supports: both
    claim: "SpecPath: 최종 요구가 같아도 이력(중복 · 쪼갬 · 덮어씀 · 취소)이 다르면, 곧바로 준 때 성공한 묶음의 36.4%(95% CI 25.6–45.1)가 적어도 한 이력에서 실패했다. 평균 성공률만 보면 차이가 안 보인다(78.8% 대 78.7%). 요구마다 번호 · 범위 · 상태(유효 · 대체됨 · 취소)를 적고 유효한 것만으로 계획하는 장부는 시험하지 않은 가설이다. 과제가 다섯뿐이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2505.06120"
    supports: both
    claim: "여러 턴에 나눠 주면 평균 39% 떨어진다. 마지막에 앞의 말을 모두 다시 싣는 방식(Recap)은 GPT-4o 59.1 → 76.6 으로 일부만 되찾고, 한 번에 준 93.0 에는 못 미친다. 턴마다 앞 말을 되풀이하는 방식(Snowball)은 하락의 15–20% 만 줄인다. 저자는 요구를 한 지시로 모아 새 대화에서 다시 하기를 권한다. 2025년 모델 기준이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2602.07338v1"
    supports: alternative
    claim: "의도를 풀어 쓰는 담당을 실행 담당과 따로 두면 하락을 상당히 되찾는다(GPT-5.2 48.5 → 72.6, 한 번에 주면 92.7). 단순 요약은 53.6 → 54.7, 기억 도구 Mem0 는 56.5 로 거의 돕지 못했다(GPT-4o-mini). 작은 벤치마크다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2610.35333v1"
    supports: both
    claim: "RepoTrace: 앞 요구의 기록과 관련 파일을 뽑아 새 요구 앞에 붙이면 5개 설정 중 4개에서 올랐다(Claude Code + DeepSeek 44.65 → 54.87). Qwen3.7-Max 는 나아지지 않았다(−0.51). 저자는 실은 안내를 덜 쓰는 탓으로 본다. 어느 부분이 효과를 냈는지 나눠 재지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices"
    supports: both
    claim: "Anthropic 현행 문서(해당 줄 직접 읽음): 긴 자료는 위에 두고, 일을 하기 전에 관련 부분을 먼저 인용하게 하라고 한다. 끝내기 전 자기 점검은 권하되 Opus 5 에서는 과잉 검증을 부르니 빼라고 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://www.anthropic.com/research/prompting-long-context"
    supports: alternative
    claim: "인용을 먼저 뽑게 한 조건이 견준 모든 짝에서 나았고 조금 느려졌다. Claude 2 는 예시와 함께 0.939 → 0.961. 다만 2023-09 의 Claude Instant 1.2 · Claude 2 이고, 사실을 묻는 객관식이라 「지시를 따르나」 를 잰 것이 아니다. 문서 끝부분은 오히려 떨어질 수 있었다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://developers.openai.com/api/docs/guides/latest-model?model=gpt-5.2"
    supports: alternative
    claim: "OpenAI 는 약 1만 토큰이 넘는 입력에서 관련 절의 짧은 개요를 먼저 만들고, 답하기 전에 사용자의 제약을 다시 적고, 주장을 절에 매어 두라고 한다. 효과 수치는 없다. 최신 모델의 지침인지는 확인하지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://developers.openai.com/cookbook/examples/gpt4-1_prompting_guide"
    supports: alternative
    claim: "GPT-4.1 안내: 긴 자료에서는 지시를 앞과 끝 양쪽에 두는 것이 가장 낫고, 한 번만이면 자료 앞이 뒤보다 낫다. 긴 자료를 위에 두라는 Anthropic 안내와 자리가 다르다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2506.11440"
    supports: both
    claim: "AbsenceBench: 원본과 고친 본을 다 주어도 빠진 것을 잘 못 찾는다(최고 F1 69.6%, 평균 약 5천 토큰. GitHub PR 은 최고 40.0). 빠진 자리에 표시를 두면 Claude-3.7-Sonnet 66.9 → 83.3. 추론을 늘리는 이득은 7.9% 다. 2025년 모델 기준이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2507.11538v1"
    supports: current
    claim: "IFScale: 지시가 늘수록 틀림보다 빠뜨림이 압도적으로 는다. 상위 모델은 100개까지 98% 이상, 250개에서 84.8–97.8%, 500개에서 61.9–68.9%. 낱말을 넣으라는 단순 지시였고 2025년 모델이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2603.12123"
    supports: both
    claim: "새 세션 검토(v2, 2026-10-01): F1 28.6%. 같은 세션의 두 번째 검토(21.7%)보다는 유의하게 낫다. 같은 세션 1회 검토(27.1%, p=0.26)와 맥락을 받은 하위 agent 검토(23.8%, p=0.057)보다 낫다는 v1 의 결론은 유지되지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2610.01471v1"
    supports: both
    claim: "다른 모델 검토자와 새 세션 같은 모델 검토자는 유의한 차이가 없다(32.3% 대 28.6%). 둘을 하나씩 합치면 심은 오류의 56.7%, 같은 모델 두 번이면 42.7% 를 찾는다(p=0.006). 위와 같은 단독 저자이고 산출물 30개, 심은 오류다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2310.01798"
    supports: current
    claim: "바깥 근거 없이 모델 혼자 자기 답을 고치게 하면 추론 과제에서 잘 고치지 못하고 때로 나빠진다(ICLR 2024). 옛 모델 기준이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2602.03485"
    supports: current
    claim: "추론 모델의 자기 재확인은 대부분 이미 낸 결과를 확인할 뿐 오류를 찾거나 결과를 바꾸는 일이 드물다. 추론 중의 재확인을 본 것이지 요구 대조표를 시험한 것은 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2309.11495"
    supports: alternative
    claim: "Chain-of-Verification: 초안을 확인할 질문을 만들고 초안에 끌리지 않게 따로 답하게 하면 지어냄이 준다. 사실 답변을 잰 것이고 지시 누락은 재지 않았다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2604.16198"
    supports: alternative
    claim: "REA-Coder: 코드를 쓰기 전에 요구에 대한 질문 목록을 만들어 스스로 답하고 어긋나면 고친다. 쓴 뒤에는 요구를 가리고 되찾게 해 본다. 빼면 평균 각각 5.82% · 9.99% 떨어진다. 되비춤과 가장 가까운 측정이지만 상대는 사람이 아니라 모델이고, 짧은 코딩 문제다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2512.14982"
    supports: current
    claim: "프롬프트를 그대로 한 번 더 싣는 것은 추론을 끈 모델에 도움이 된다. 추론을 켜면 중립에서 약간 이득이라는 점은 검색 요약으로만 확인했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain

  # --- 3. Claude Code 기본 기능 (레포가 확인했다고 적은 판: 2.1.296–2.1.327 · 2.1.346. 이 세션의 판과 최신판은 확인 못 함) ---
  - url: "https://code.claude.com/docs/en/common-workflows"
    supports: both
    claim: "(전문) `@파일` 은 Read 의 토큰 한도(기본 25,000)에 들 때 내용을 싣는다. 256KB 가 넘는 글 파일은 싣지 않는다. `@폴더` 는 목록만 준다. `@` 로 실은 파일에는 PreToolUse 훅이 돌지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/tools-reference"
    supports: current
    claim: "(해당 절 직접 읽음) 큰 파일을 통째로 Read 하면 첫 쪽과 `PARTIAL view` 알림만 온다. 2.1.296 부터 `allow_large: true` 로 한 번에 읽을 수 있다. 할 일 목록 도구(TaskCreate · TodoWrite 등)는 Opus 4.7 · Sonnet 4.6 · Haiku 4.5 이하에서만 기본이고 새 모델에서는 켜야 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/context-window"
    supports: both
    claim: "(전문) 압축 뒤 루트 CLAUDE.md 와 자동 메모리는 디스크에서 다시 읽힌다. 대화 내용은 요약된다. 읽은 파일은 가장 최근에 고친 것 다섯까지 경로만 온다. 훅이 전에 넣은 글도 요약된다. `compact` 에 맞춘 SessionStart 훅의 출력은 압축 뒤 다시 들어간다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: both
    claim: "(해당 줄 직접 읽음) CLAUDE.md 는 사용자 메시지로 들어가며 지킨다는 보장이 없다. 길면(200줄 초과) 덜 지킨다. 자동 메모리는 무엇을 남길지 Claude 가 정하고 매번 남기지 않으며, 시작 때 MEMORY.md 의 첫 200줄 또는 25KB 만 싣는다. 대화로만 준 지시는 압축 뒤 사라질 수 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks"
    supports: both
    claim: "UserPromptSubmit 훅은 사용자가 낸 글(`prompt`)을 받아 `additionalContext` 를 붙일 수 있어 말한 원문을 기계로 남길 자리가 된다(뒤 구절은 조사자의 해석). 하위 agent 의 보고와 다른 세션의 글에도 돌아 사용자 말만 걸러지지 않는다. 훅 출력은 칸마다 10,000자까지이고 넘으면 파일 경로와 앞 2,000자만 간다. AskUserQuestion 의 답은 별도 도구 호출이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks"
    supports: alternative
    claim: "Stop 훅은 끝내기를 막고 이유를 돌려줄 수 있다. 연속 8번이 상한이고 도구를 부르면 다시 센다. `prompt` 훅은 모델이 한 번 판정하고, `agent` 훅은 파일을 읽는 하위 agent 가 판정하지만 실험 단계다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/goal"
    supports: alternative
    claim: "(전문) `/goal` 은 턴마다 작고 빠른 모델이 조건을 판정한다. 판정자는 도구를 부르지 않고 대화에 드러난 것만 본다 — 파일의 지시를 빠뜨렸는지 스스로 찾아 읽지 못한다. 조건은 4,000자까지이고 세션에 하나다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: both
    claim: "하위 agent 는 대화 · 부른 skill · 읽은 파일을 보지 못하고 넘긴 글로 시작한다. 예외는 fork 로, 부모 대화를 물려받는다. 사용자가 대화에서 한 말은 넘기는 글이나 파일에 싣지 않으면 검토자에게 닿지 않는다(뒤 문장은 조사자의 해석)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: both
    claim: "(해당 줄 직접 읽음) 인터뷰로 SPEC.md 를 만든 뒤 새 세션에서 짓고, 하위 agent 에게 스펙의 요구마다 대조시키라고 한다. 새 검토자가 돕는 까닭은 앞의 추론을 보지 않아서다. 찾으라고 시킨 검토자는 늘 무언가를 찾는다고 경고한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: current
    claim: "부른 skill 의 글은 대화에 한 번 들어가고 다시 읽히지 않는다. 압축 뒤 skill 마다 앞 5,000 토큰, 합쳐 25,000 토큰까지만 다시 붙는다. `!`명령`` 으로 부를 때 파일 내용이나 스크립트 출력을 실을 수 있고, 명령이 실패하면 skill 이 불리지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conducting.md"
    anchor: "지킬 순서 — 덜 읽는 것과 제대로 아는 것이 부딪히면"
    line: 9
    claim: "「설계 대화에서는 묶음과 원문을 다시 읽고」 가 이미 지휘 절차의 순서 규칙이다. 읽었는지나 썼는지를 확인하는 단계는 이 줄에 없다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/references/epic-handoff.md"
    anchor: "압축 요약에 기대지 말고 첨부한 묶음을 다시 읽는다"
    line: 8
    claim: "에픽 넘김 줄이 모든 번호를 입력으로 읽기, 묶음 다시 읽기, 확정 항목은 다시 묻지 않고 되비춤, 설계문서의 `## 번호 대조` 표를 한 줄에 함께 지시한다. 대조표는 설계문서에 두는 것이라 첫 메시지와 질문 단계에는 대조가 없다. 지시가 매우 많은 한 문단이다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/scripts/check_bundle_coverage.py"
    anchor: "check"
    line: 514
    claim: "번호 대조는 묶음 · brief · 번호 파일의 번호가 설계문서 표에 있는지와 「반영」 칸이 가리키는 자리가 있는지를 본다. 뜻이 맞게 옮겨졌는지는 보지 않는다. 대조할 번호를 정답 출처 파일에서만 얻으므로, 그 뒤 대화에서 한 말은 번호가 없어 잡히지 않는다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/scripts/check_bundle_coverage.py"
    anchor: "origin_notes"
    line: 491
    claim: "`## 원문 대조`(원문 요소 · 설계 요소 · 그대로/바꿈/넘김 · 근거)는 team 형식에서만 읽는다. 표가 없거나 근거가 비어도 알림 · 얕은 답일 뿐 종료 코드를 바꾸지 않는다. 원자료의 요소를 빠짐없이 실었는지는 세지 않는다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/references/conducting-resume.md"
    anchor: "#### 설계 대화 기록"
    line: 80
    claim: "진행 중에 한 말을 남기는 자리가 이미 있다. 에픽 옮김 폴더의 `design-dialog.md` 에 한 덩이가 정해질 때마다 사용자 말 원문 · 리더 제안 · 잰 값을 덧붙이고 설계문서 `## 결정 기록` 의 입력으로 쓴다. team 형식은 과제 파일의 결정 기록이 그 자리다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/references/conducting-step-3.md"
    anchor: "남기는 것: … 그 에픽 옮김 폴더의 `design-dialog.md`(설계 대화 기록)"
    line: 3
    claim: "`plugins/` 에서 `design-dialog` 라는 글자는 conducting-resume.md 두 곳과 이 줄뿐이다(Grep 기준, 심볼릭 링크는 건너뜀). 이 파일을 쓰게 하거나 읽거나 확인하는 스크립트 · 테스트는 찾지 못했다. 이 지시서의 설계 대화 설명(6행)도 언제 적는지 말하지 않는다. 에픽 하나의 설계 대화용이라 에픽 밖에서 한 말의 자리는 아니다."
    touches: []
    decides: []
  - id: RC7
    path: "plugins/spec-distill/CHANGELOG.md"
    anchor: "## [10.3.0] — 2026-11-29 / ### Removed / 냉독 두 단계"
    line: 636
    claim: "새 맥락 agent 가 문서를 읽고 이해한 것을 말하게 해 대조하던 냉독(`seed-readback` · `brief-readback`)이 있었고 「사용자가 정한 제거」 로 없앴다. 「따로 확인하는 담당」 이나 「되비춤 대조」 를 새로 두면 이 결정과 닿는다. 제거한 이유는 이 항목에 없다."
    touches: []
    decides: []
  - id: RC8
    path: "docs/superpowers/interview/2026-09-15-framing-intent-drift-interview.audit.md"
    anchor: "laban-2025 — 다중턴 −39% · Concat 95.1% · 요약 후 새 대화 권고"
    line: 265
    claim: "여러 턴 하락 논문, Spec Kit clarify, Kiro 요구 단계는 이 레포가 2026-09-15 에 이미 조사했다. BMAD 는 그때 원문을 열지 못했다고 적혀 있다(286행)."
    touches: []
    decides: []
unanswered: "「다 읽고도 쓰지 않음」 을 인용 먼저 · 대조표 · 따로 띄운 확인자로 나눠 같은 조건에서 견준 연구는 찾지 못했다(지금 세대 Claude 로 잰 것도 없음). 사람에게 되비추는 방식의 효과를 잰 연구, 질문 창의 답과 턴 도중 끼운 글에 UserPromptSubmit 훅이 도는지, Kiro 의 라이선스 · 쓰임 · 보안, 이 세션의 Claude Code 판은 확인 못 함."
```

**서로 어긋나는 근거 (고르지 않음)**
- **따로 띄운 검토자.** Claude Code 공식 문서는 새 검토자가 돕는다고 한다. 2603.12123 v2 와 2610.01471 은 같은 세션 1회 검토보다 낫다는 것을 확인하지 못했다. 두 논문은 한 저자의 심은 오류 실험이고, 「상위 문서의 지시를 빠뜨렸나」 를 잰 것은 아니다.
- **앞 말을 모아 다시 싣기.** Laban 과 RepoTrace 는 부분 이득을 보였다. 2602.07338 은 단순 요약과 기억 도구가 거의 돕지 못했고, 의도를 풀어 쓴 글이 도왔다고 한다.
- **자기 점검 지시.** Anthropic 일반 문서는 권한다. 같은 문서가 Opus 5 에서는 빼라고 한다. Opus 5.6 전용 안내(전문)에는 이 주제가 없다.
- **옛 말과 새 말.** Spec Kit 은 옛 글을 지우고 바꾼다. BMAD 는 기록을 남긴 채 나중 항목이 대체하게 하고 충돌을 사용자에게 보인다. 배경에 적힌 답 「나중 말로 가고 알린다」 는 BMAD 쪽 모양에 가깝다.
~~~~~~~~

### 조사 4 의 확인 — orchestrator · R3
- «bmad-po» https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/method/bmad-agent-po/references/spec.md — 에픽을 다듬기 전에 원천을 한 번에 다 읽고, 덧붙이기만 하는 기록을 두고, 충돌은 「Never pick a winner silently」. 원문 확인 (1차 · 확인 2026-12-23) [→ OQ8]
- «bmad-validate» https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/method/bmad-agent-po/references/validate.md — 새 맥락 하위 agent 가 에픽 묶음을 검증하고, 거절된 제안은 새 근거 없이 다시 올리지 않는다. 원문 확인 (1차 · 확인 2026-12-23) [→ OQ6]
- «spec-kit-clarify» https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md — 답을 질문과 함께 `Q → A` 로 남기고, 어긋나는 옛 글은 바꿔 쓴다. 원문 확인 (1차 · 확인 2026-12-23) [→ OQ8]
- «swe-interact» https://arxiv.org/html/2606.30573v1 — 요구를 여러 턴에 나눠 주면 해결률이 떨어진다(Opus 4.8 50.7 → 26.7%). 26.7 과 하락폭 24.0 은 확인, 「실패의 약 1/3 이 잊음」 은 확인하지 않았다 (1차 · 확인 2026-12-23) [→ 없음]
- «spec-path» https://arxiv.org/html/2608.09799v1 — 최종 요구가 같아도 바뀐 이력이 다르면 36.4% 가 한 번은 실패했다. 요구마다 상태(유효 · 대체 · 취소)를 적는 장부를 제안하지만 시험하지 않았다. 원문 확인 (1차 · 확인 2026-12-23) [→ OQ6]
- «cross-context-review» https://arxiv.org/abs/2603.12123 — v2: 새 세션 검토 28.6% 는 같은 세션 1회 검토 27.1% 와 유의한 차이가 없다(p=0.26). 초록 확인 (1차 · 확인 2026-12-23) [→ OQ6]
- «intent-mismatch» https://arxiv.org/html/2602.07338v1 — 단순 요약(53.6 → 54.7)과 기억 도구(56.5)는 거의 돕지 못했고 의도를 풀어 쓴 쪽이 도왔다(73.9). 원문 확인 (1차 · 확인 2026-12-23) [→ OQ6]
- «claude-quote-first» https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices — 긴 자료는 관련 부분을 먼저 인용하게 하라. 스스로 확인하라는 지시는 Opus 5 에서 빼라. 원문 확인 (1차 · 확인 2026-12-23) [→ OQ6]
- 확인 못 함: 「다 읽고도 쓰지 않음」 을 인용 먼저 · 대조표 · 따로 확인하는 담당으로 나눠 견준 연구는 찾지 못했다. «absence-bench» 의 최고 평균은 두 조사가 다르게 읽었다(71.2 와 69.6) — v1 표에는 71.2 다

### 조사 6 — orchestrator · R3 · 묶음 5
- 확인 RC35 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_flush — 이 기계의 지휘 상태에 `쌓인 기록`(에픽 · 절 · 글) 목록이 있고 `ledger add` 로 쌓고 `ledger flush` 가 그 에픽 설계문서의 `## 지휘 기록`(team 형식은 과제 파일의 결정 기록)으로 옮긴다
- 확인 RC36 — 확인 — plugins/spec-distill/references/conducting-step-3.md#ledger flush — 이 목록을 쓰라는 지시는 하위 agent 가 그 브랜치에서 일하는 동안의 기록과 넘김 확인뿐이다. 다른 에픽에 관한 사용자 말을 쌓으라거나 설계를 시작할 때 읽으라는 지시는 없다
- 확인 RC37 — 확인 — plugins/spec-distill/scripts/control_plane.py#def epic_view — 에픽 하나를 보이는 `show` 는 쌓인 기록을 보이지 않는다. dashboard E4 에 쌓인 줄이 하나 있는데 출력에 없다(2026-12-23 돌려 봄). 지금 이 목록에 있는 설계 전 에픽의 줄은 다른 리더가 보낸 알림이다
- 확인 RC38 — 확인 — plugins/spec-distill/references/conducting-resume.md#설계 대화 기록 — 한 에픽의 설계 대화는 옮김 폴더의 design-dialog.md 에 사용자 말 원문으로 남긴다. 이 이름은 plugins 에 세 줄뿐이고 읽거나 확인하는 스크립트는 없다
- 확인 RC39 — 확인 — docs/superpowers/specs/2026-11-29-remove-cold-read-design.md#모델의 발전으로 냉독이 필요 없어졌음 — 새 agent 에게 문서를 읽혀 이해를 대조하던 단계를 사용자가 2026-11-29 에 뺐다. 이유는 「모델의 발전으로 냉독이 필요 없어졌음」 이다
- 확인 RC40 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#def check — 번호 대조는 설계문서의 표만 보고, 나중에 대화로 한 말은 번호가 없어 잡지 못한다. 원문 대조 표는 team 형식에서만 읽고 빠져도 알림뿐이다

## R4

### 지금 이해
열린 PR #506 · #507 · #508 이 이 일에서 고칠 지휘 문서를 함께 고친다. 설계를 시작하지 않은 에픽 16개 가운데 다섯은 막혀 있다(경로 a). 반대 의견 조사가 도는 동안 그 결과에 기대지 않는 셋을 묶어 물었다.
조사 호출 4/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ9: 다시 해 볼 때 무엇이 나오면 실패로 볼까 · 추천: 한 번이라도 놓치면 실패
OQ10: 빠진 말을 어디까지 채울까 · 추천: 막힌 다섯을 뺀 11개
OQ11: 구현을 언제 시작할까 · 추천: 설계는 지금, 구현은 세 PR 뒤

### 질문
OQ9 본문 — 고친 절차로 대시보드 E1 의 첫 메시지를 다시 내 볼 때 무엇이 나오면 실패로 볼까. 여러 번 돌려 본다.
「한 번이라도 놓치면 실패」 — 이미 답한 것을 다시 묻거나, 바꿔 읽거나, 빠뜨리는 일이 한 번이라도 나오면 다시 고친다
「전보다 줄면 성공」 — 고치기 전보다 놓친 수가 줄면 받아들인다
「결과를 직접 보고 정한다」 — 전후 첫 메시지를 나란히 보인다
OQ10 본문 — 설계를 시작하지 않은 에픽 16개 가운데 빠진 말을 어디까지 채울까.
「막힌 다섯을 뺀 11개」 — 곧 설계할 것부터 채우고, 막힌 다섯은 시작할 때 새 절차가 읽는다
「16개 모두」 — 한 번에 끝낸다. 막힌 에픽은 다시 채워야 할 수 있다
「대시보드 넷만」 — 지적한 로드맵의 E2–E5 만 채운다
OQ11 본문 — 열린 PR 셋이 같은 지휘 문서를 고친다. 구현을 언제 시작할까.
「설계는 지금, 구현은 세 PR 뒤」 — 충돌이 적다. 세 PR 이 늦으면 이 일도 늦는다
「기다리지 않고 끝까지」 — 나중에 머지하는 쪽이 충돌을 푼다
「설계도 세 PR 뒤」 — 최종 문서를 보고 설계한다. 그동안 새 에픽은 지금 문제를 겪는다

### 답
→ S10 · S11 · S12

## R5

### 지금 이해
고른 방법(S7)은 「모델은 스스로 빠뜨린 것을 잘 못 찾는다」 는 측정과 부딪혀 반대 논거를 세웠다. 전제를 뒤집는 근거는 0건이고, 추천은 보완이다 — 목록은 스크립트가 줄 그대로 늘어놓고 지휘자는 줄마다 처분만 적는다.
조사 호출 4/60 · 이 라운드 본체 직접 0
줄인 사실 10개

- 확인 RC41 — 확인 — docs/superpowers/specs/2026-12-10-lookout-status-board-design.md#| S1 | 반영 | — E1 설계문서의 번호 대조 표가 S1 전체를 「Context / Why · G1 · G9」 한 행으로 닫았다
- 확인 RC42 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md#- **S1** 🗣 최초 요청 — S1 항목은 209–359행이다. 첫 요청과 여섯 라운드의 질문 · 답 약 150줄이 번호 하나다
- 확인 RC43 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#def location_problem — 「반영」 행은 가리킨 자리가 설계문서에 있는지만 본다
- 확인 RC44 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#def origin_notes — 새 형식의 원문 대조도 적힌 행만 본다. 행으로 만들지 않은 원문은 알리지 않는다
- 확인 RC45 — 확인 — plugins/spec-distill/scripts/brief_body.py#def anchor_items — 사용자 말 절을 번호 항목과 그 줄들로 가르는 함수가 이미 있다. E1 · E3 묶음에 돌려 거부 줄 0 을 봤다
- 확인 RC46 — 확인 — plugins/spec-distill/scripts/team_files.py#def parse_ranges — `12–30 · 41–44` 꼴의 줄 범위를 읽는 함수가 이미 있다. 원문 전체를 덮는지 재는 함수는 찾지 못했다
- 확인 RC47 — 확인 — plugins/spec-distill/references/epic-handoff.md#묶음의 모든 번호 — 모든 번호를 읽고 확정 항목을 다시 묻지 말라는 글이 이미 넘김 줄에 있다
- 확인 RC48 — 확인 — plugins/spec-distill/references/conducting-resume.md#설계 대화 기록 — design-dialog.md 는 줄 꼴이 정해지지 않은 자유 글이라 스크립트가 사용자 말만 골라낼 수 없다
- 확인 RC49 — 확인 — docs/superpowers/intent/2026-12-23-epic-context-carryover-intent.md#E1 때 지휘자는 — E1 지휘자는 묶음을 다 읽고 첫 메시지를 냈고, 지적 뒤 바꿔 읽은 곳을 스스로 적었다
- 확인 RC50 — 확인 — plugins/spec-distill/references/epic-handoff.md#압축 요약에 기대지 말고 — 열린 PR #506 · #507 · #508 이 모두 이 파일을 고친다. #506 은 conducting-step-3 · conducting-resume · conducting 도, #507 은 conducting · conductor_ledger · control_plane 도 고친다(각 브랜치와 origin/main 의 diff, 2026-12-23)

### 다음 결정
OQ12: 하신 말의 목록을 누가 만들까(ST1) · 추천: 보완

### 질문
ST1 — 지휘자가 하신 말을 스스로 뽑으면, 목록에서 빠진 말은 빠졌다는 것도 안 보인다. 처음 고른 방법을 어떻게 할까.
「유지」 — 지휘자가 스스로 뽑는다. 새 스크립트가 없다. 못 뽑은 말은 드러나지 않는다
「보완 (builder·orchestrator 추천)」 — 하신 말은 스크립트가 줄 그대로 모두 늘어놓고, 지휘자는 줄마다 어디에 썼는지 적는다. 처분이 빈 줄은 스크립트가 센다. 버리는 것은 지휘자가 목록을 고르는 것과 번호 하나로 150줄을 한꺼번에 닫는 것
「전환」 — 고른 방법을 버리고 다른 것으로 바꾼다. 무엇으로 바꿀지는 고른 뒤에 묻는다
「보류」 — 열린 질문으로 설계에 넘긴다

### 답
→ S13

### 조사 7 — steelman_builder · R5 · 묶음 6
~~~~~~~~
```yaml
case_for_alternative:
  statement: "대안 (b) — 그 에픽에 관해 사용자가 한 말의 목록은 스크립트가 원문 줄 그대로 번호를 붙여 전부 늘어놓는다. 지휘자는 줄마다 처분(쓴 자리 · 물을 것 · 다른 에픽 · 해당 없음과 이유)만 적는다. 첫 메시지 전에 스크립트가 처분 없는 줄을 센다. 다른 agent 는 두지 않는다."
  strongest: |
    goal 은 한 말이 「활용 안되거나 망각되는경우」 를 없애는 것이다. 지휘자가 목록까지 스스로 만들면, 목록에서 빠진 말은 처분 칸이 없어서 빠졌다는 사실조차 남지 않는다. 사용자가 S8 에서 받은 위험 「목록에 없는 것은 확인할 때도 안 보인다」 가 이것이고, 원안에는 이를 막는 장치가 없다.
    한 번에 뽑기는 실제로 샌다. 단일 추출 프롬프트의 재현율은 네 모델 평균 65.6% 였다(2602.06103). 2026년 모델인 GPT-5.4 도 물건 목록 만들기에서 정밀도 94.8% · 재현율 86.9% 였고, 저자들은 빠짐없이 모으기가 헛것을 피하기보다 어렵다고 적는다(2611.40039). 빠진 것을 나중에 찾는 일은 더 약하지만, 빈 자리를 표시해 주면 점수가 크게 오른다(Claude 3.7 Sonnet 66.9 → 83.3, 2506.11440). 줄마다 빈 처분 칸을 두는 것이 그 표시와 같은 꼴이다.
    레포에도 증거가 있다. E1 설계문서의 번호 대조 표는 S1 을 「반영 — Context / Why · G1 · G9」 한 행으로 닫았다. 그 S1 하나에 E1 묶음 §6 의 약 150줄(첫 요청 전문과 여섯 라운드의 답)이 들어 있다. 단위를 모델이나 지금 번호에 맡기면 표는 다 찼는데 어느 문장이 쓰였는지는 알 수 없다.
    비용도 작다. 묶음 §6 은 이미 기계가 읽는 문법이고(`brief_body.anchor_items`), 줄 범위 파서도 있다(`team_files.parse_ranges`). 사용자가 고르지 않은 「따로 확인하는 담당」 의 토큰은 들지 않는다.
case_for_current:
  strongest: |
    사용자가 지적한 E1 의 실패는 목록에서 빠진 것이 아니라 읽고도 안 쓴 것이다. 의도 기록에 따르면 지휘자는 보강된 E1 묶음 전체를 읽고 약 1분 반 뒤 첫 메시지를 냈고, 거기에는 「레퍼런스들도 반드시 찾도록 하고」(S6)가 있었다. 지적을 받은 뒤에는 바꿔 읽은 곳 둘과 좁아진 범위를 스스로 짚었다. 모자란 것은 능력이나 둘째 눈이 아니라, 답하기 전에 원문을 꺼내 견주는 행동이다. S7 은 바로 그 행동을 넣는다.
    Anthropic 지침은 긴 자료를 다룰 때 관련 부분을 먼저 인용하게 하라고 한다. 앞 턴의 말을 되풀이해 주면 여러 턴 대화의 점수도 오른다(GPT-4o: SHARDED 59.1 → SNOWBALL 65.3 · RECAP 76.6, 2505.06120).
    따로 띄운 agent 는 빠진 것을 더 잘 찾지 못한다. 2603.12123 v2 의 「중요한 누락」 검출률은 새 세션 19% · 같은 세션 20% · 맥락을 준 하위 agent 13% 다. Opus 5 지침은 「use a subagent to verify」 같은 지시를 빼라고 하고, 자기 일을 하위 agent 로 확인하지 말라는 예문을 준다. 이 근거는 원안보다 대안 (a) 를 친다. 인용과 자리 적기는 다시 확인하라는 지시가 아니라 산출물이다.
    새 스크립트 없이 바로 쓸 수 있고, 기계가 읽지 못하는 자리(자유 글인 `design-dialog.md` · 대화 중의 말)까지 같은 방법으로 덮는다. 줄을 모두 늘어놓는 일은 바꿔 읽기를 고치지 못하지만, 원문을 옮겨 적고 쓴 자리를 대는 일은 그 둘을 나란히 놓는다.
premise_refutation:
  hits: []
premise_list_challenge: |
  1. P4 는 반증되지 않았지만 입증되지도 않았다. 찾은 재현율 수치(65.6% · 86.9%)는 과학 · 공학 문서에서 항목을 뽑는 과제의 것이라, 표시가 붙은 사용자 원문을 옮기는 일에 그대로 옮길 수 없다. 그래서 hit 으로 내지 않았다. 다만 사용자가 S8 로 받은 위험과 정면으로 맞닿은 전제이므로, 기댈 것이 아니라 없앨 전제다. 목록을 스크립트가 만들면 기계가 읽는 자리에서는 P4 가 필요 없다.
  2. P3 도 시험된 적이 없다. 요구마다 상태를 적는 장부를 제안한 논문이 스스로 「The ledger remains a hypothesis」 라고 적는다(2608.09799). 효과를 아는 길은 P5 의 재현뿐이다.
  3. P5 는 조건이 빠졌다. 에이전트 점수는 한 번 돌린 값만으로 2.2–6.0%p 흔들린다(2602.07150, 코딩 벤치마크). 앞뒤를 한 번씩 견주면 우연과 갈리지 않는다. 「여러 번 돌리고, E1 설계를 시작한 때의 묶음으로, E1 말고 다른 사례도」 가 붙어야 한다.
  4. 빠진 전제 — 목록의 단위가 충분히 잘다. 지금 번호 S1 은 약 150줄을 한 번호로 묶는다. 「말마다」 를 번호마다로 읽으면 S7 을 지켜도 E1 같은 일이 통과한다.
  5. 빠진 전제 — 한 말이 있는 자리를 모두 안다. 묶음 §6 밖에도 `design-dialog.md` · 기계 상태의 「쌓인 기록」 · 열린 넘김이 있다. 어느 방법이든 읽은 자리와 못 읽은 자리를 함께 밝혀야 한다.
  6. P2 의 두 갈래에 셋째가 있다 — 썼지만 바꿔 읽은 것. 목록이나 빈칸 세기는 이것을 잡지 못한다. 처분 옆에 원문이 그대로 있어야 사람과 모델이 견줄 수 있다.
  7. 대안 (a) 를 내지 않은 이유: S7 에서 사용자가 고르지 않은 선택지 「따로 확인하는 담당도 둔다」 와 같다. 근거로 보아도 최선이 아니다.
recommendation: refined
refined_takes: |
  - 지휘자가 첫 메시지 전에 원문을 놓고 말마다 쓴 자리를 적는다(S7 그대로). 다른 agent 의 확인은 두지 않는다.
  - 원문을 바꿔 쓰지 않고 그대로 옆에 둔다.
  - 기계가 읽지 못하는 자리(`design-dialog.md` 같은 자유 글)는 지휘자가 직접 뽑고, 그렇게 뽑았다고 표시한다.
refined_drops: |
  - 「무엇이 목록에 드는가」 를 지휘자가 정하는 것. 묶음 §6(새 형식은 원자료 사본)처럼 기계가 읽는 자리는 스크립트가 줄 단위로 전부 늘어놓는다. 고른 답은 물은 것과 함께 싣는다(S8 ②).
  - 번호 단위의 처분(S1 한 행으로 약 150줄 닫기). 여러 줄을 줄 범위로 묶어 적는 것은 되지만, 범위를 합치면 원문 전체를 덮어야 한다.
  - 「빠진 것이 없는지 스스로 다시 확인하라」 는 문장. 처분 없는 줄은 스크립트가 센다.
  경계:
  - 스크립트는 처분이 없는 줄과 읽지 못한 자리만 알리고, 잘 반영했는지는 판정하지 않는다.
  - 처분 값에 「물을 것」 을 두어 과교정을 막는다(S8 ③).
  - 표는 파일에 두고 첫 메시지에는 싣지 않는다(S8 ④).
evidence:
  - url: "https://arxiv.org/html/2602.06103"
    supports: alternative
    claim: "문서 하나에서 항목을 모두 뽑는 과제에서 단일 추출 프롬프트의 재현율은 네 모델 평균 65.6% 다(Claude 3.7 Sonnet 0.703). 추출 4번 + 검증 4번이면 81.4% 다. 나열 단계는 모델이 아니라 정해진 중첩 반복문이 한다. 2025년 무렵 모델과 공학 문서의 수치다."
    touches: [P4]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2611.40039"
    supports: alternative
    claim: "GPT-5.4 가 물건 목록 만들기에서 정밀도 94.8% · 재현율 86.9% 였다. 「complete coverage appears harder than avoiding false positives.」 논문별로 나눠 처리하면 재현율이 대체로 오르지만 헛것도 는다. 과학 문헌 과제이고, 페이지 앞 10만 자만 읽었다."
    touches: [P4]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2506.11440v1"
    supports: alternative
    claim: "원본과 고친 본을 함께 줘도 빠진 것을 찾는 F1 은 최고 평균 71.2%, GitHub PR 영역은 최고 40.0% 다. 빠진 자리에 표시를 두면 Claude 3.7 Sonnet 평균이 66.9 → 83.3 으로 오른다. 2025년 모델이고, 더 새 모델의 점수는 찾지 못했다."
    touches: [P4]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2603.12123v2"
    supports: current
    claim: "심은 「중요한 누락」 오류의 검출률은 새 세션 19% · 같은 세션 20% · 맥락을 준 하위 agent 13% · 같은 세션 2회째 14% 다. 전체 F1 에서도 새 세션이 같은 세션 1회보다 유의하게 낫지 않다. 모델은 Claude Opus 4.6 하나이고, 새 세션 조건은 원문 없이 산출물만 받았으므로 원문과 대조하는 담당을 직접 잰 것은 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "v2", latest: "v2"}
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5"
    supports: current
    claim: "Opus 5 에서는 「use a subagent to verify」 같은 확인 지시와 확인 단계를 더하는 옛 하니스 장치를 빼라고 한다. 예문은 「do not use subagents to verify or double-check your own work」 다. 따로 확인하는 담당과 「스스로 다시 확인하라」 는 문장을 겨냥한 말이고, 원문 인용이나 기계 목록을 빼라는 말은 아니다. Opus 5 전용 지침이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices"
    supports: both
    claim: "긴 문서 과제에서는 과제를 하기 전에 관련 부분을 먼저 인용하게 하라고 한다(「Ground responses in quotes」). 같은 문서가 Opus 5 에서는 self-check 지시를 빼라고 한다."
    touches: [P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2505.06120v1"
    supports: current
    claim: "앞 턴의 말을 되풀이해 주면 여러 턴 대화의 성능이 오른다(GPT-4o: SHARDED 59.1 · SNOWBALL 65.3 · RECAP 76.6 · FULL 93.0). 한 번에 다 준 경우에는 못 미친다. 모델은 이른 턴의 가정에 기대고 가운데 턴을 놓친다."
    touches: [P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2608.09799v1"
    supports: both
    claim: "요구마다 정체 · 범위 · 상태를 적는 장부를 편집 전에 두라고 제안하지만 시험하지 않았다(「The ledger remains a hypothesis」). 직접 준 요구로 통과한 100묶음 가운데 35묶음이, 뜻이 같은 수정 이력으로 주면 하나 이상에서 실패한다."
    touches: [P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2602.07150v1"
    supports: both
    claim: "에이전트 벤치마크의 한 번 돌린 점수는 어느 실행을 고르느냐에 따라 2.2–6.0%p 달라지고 온도 0 에서도 흔들린다. 저자들은 과제마다 여러 번 돌리라고 한다. 코딩 벤치마크 수치다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
    anchor: "| S1 | 반영 | Context / Why · G1 · G9 |"
    line: 526
    claim: "E1 설계문서의 번호 대조 표는 S1 전체를 한 행으로 닫는다. 어느 문장이 어디에 쓰였는지는 이 행에서 알 수 없다. 이 표는 사용자가 지적한 뒤에 쓰인 문서의 것이라, 첫 메시지 실패의 직접 증거가 아니라 단위가 굵다는 증거다."
    touches: [P3]
    decides: []
  - id: RC2
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md"
    anchor: "- **S1** 🗣 최초 요청(원자료 — framing 기록의 원문 절과 질문 전체 절):"
    line: 209
    claim: "S1 항목은 209행부터 359행까지다. 첫 요청 전문과 여섯 라운드의 질문 · 답이 번호 하나에 들어 있다. 같은 §6 의 S6 에 「레퍼런스들도 반드시 찾도록 하고」 가 있다."
    touches: [P2]
    decides: []
  - id: RC3
    path: "plugins/spec-distill/scripts/check_bundle_coverage.py"
    anchor: "def location_problem"
    line: 307
    claim: "「반영」 행은 가리킨 절 · AC · 제목이 설계문서에 있는지만 본다. 그 자리가 말에 실제로 답하는지는 보지 않는다. 이 함수를 부르는 대조는 설계문서를 입력으로 받으므로 첫 메시지 전에는 돌 수 없다."
    touches: [P3]
    decides: []
  - id: RC4
    path: "plugins/spec-distill/scripts/check_bundle_coverage.py"
    anchor: "def origin_notes"
    line: 491
    claim: "새 형식의 `## 원문 대조` 표도 적힌 행의 꼴과 근거 칸만 본다. 원자료와 견주지 않으므로 모델이 행으로 만들지 않은 원문 요소는 알림에 나오지 않는다. 뽑기를 모델에 맡기면 빠짐이 보이지 않는다는 문제가 새 형식에도 있다."
    touches: [P4]
    decides: []
  - id: RC5
    path: "plugins/spec-distill/scripts/brief_body.py"
    anchor: "def anchor_items"
    line: 584
    claim: "§6 본문을 S 번호 항목과 뒤따르는 줄로 가르는 함수가 이미 있다. 그 줄들을 늘어놓는 데 새 문법이 필요하지 않다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/scripts/team_files.py"
    anchor: "def parse_ranges"
    line: 40
    claim: "`12–30 · 41–44` 꼴의 줄 범위를 읽는 함수가 이미 있다. 처분을 줄 범위로 묶어 적고 합이 원문 전체를 덮는지 재는 데 쓸 수 있다. 덮는지 재는 함수는 이 파일의 읽은 범위(1–110행)에서 보지 못했다."
    touches: []
    decides: []
  - id: RC7
    path: "plugins/spec-distill/references/epic-handoff.md"
    anchor: "묶음의 모든 번호(확정 · 열린 질문 · 조사 · 위험 · 발화)를 번호째 설계의 입력으로 읽는다"
    line: 7
    claim: "모든 번호를 읽고 확정 항목을 다시 묻지 말라는 글이 이미 넘김 줄에 있다. 이 줄은 설계 · 리뷰 · 모델 등급 · PR 전 검사까지 한 문단에 담는다. 읽으라는 문장을 하나 더 두는 것만으로는 달라진다는 근거가 없다."
    touches: [P2]
    decides: []
  - id: RC8
    path: "plugins/spec-distill/references/conducting-resume.md"
    anchor: "#### 설계 대화 기록"
    line: 79
    claim: "`design-dialog.md` 는 사용자 말 원문 · 리더 제안 · 잰 값을 덧붙이는 글이고, 이 절은 줄 꼴을 정하지 않는다. 스크립트가 사용자 말만 골라 늘어놓을 수 없으므로 이 자리는 지휘자가 직접 뽑아야 한다."
    touches: [P4]
    decides: []
  - id: RC9
    path: "docs/superpowers/intent/2026-12-23-epic-context-carryover-intent.md"
    anchor: "E1 때 지휘자는 브레인스토밍 skill 을 부른 직후 채워진 E1 묶음 전체를 두 번에 나눠 읽었고"
    line: 61
    claim: "지휘자가 자료를 다 읽고 첫 메시지를 냈으며, 지적 뒤에는 바꿔 읽은 곳 둘과 좁아진 범위를 스스로 적었다는 기록이다. 모델이 쓴 메모이고 나는 그 세션의 대화 기록을 열어 보지 않았다."
    touches: [P2, P3]
    decides: []
```
~~~~~~~~

### 조사 7 의 확인 — orchestrator · R5
- «single-extraction-recall» https://arxiv.org/html/2602.06103 — 문서 하나에서 항목을 모두 뽑을 때 한 번 뽑기의 재현율은 평균 65.6% 다. 본문 확인. 보고의 81.4% 는 재현율로는 확인하지 못했다 (1차 · 확인 2026-12-23) [→ OQ12]
- «inventory-recall» https://arxiv.org/html/2611.40039 — GPT-5.4 의 목록 만들기는 정밀도 94.8 · 재현율 86.9 다. 본문 확인 (1차 · 확인 2026-12-23) [→ OQ12]
- «opus5-no-verify» https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5 — 확인하라는 지시와 확인용 하위 agent 를 빼라고 한다. 본문 확인. Opus 5 의 지침이다 (1차 · 확인 2026-12-23) [→ OQ12]
- «cross-context-review» 의 누락 검출률은 새 세션 19 · 같은 세션 20 · 맥락을 준 하위 agent 13% 다. 표 6 확인
- «lost-in-conversation» 의 Recap 76.6 · Snowball 65.3 을 표 2 에서 확인했다. 앞 라운드에서 「확인하지 않았다」 로 둔 값이다

## R6

### 지금 이해
바닥 차원 가운데 열린 질문만 남았고, 확인한 레포 사실의 처분을 함께 묻는다(경로 b). 기록의 「뒤 단계로 넘김」 여섯 가운데 읽고 쓰기 방법(S7 · S13) · 남길 자리(S6) · 채울 목록(S11) · 확인 방법(S3 · S10)은 정해졌고, 나머지는 아래 다섯으로 남긴다.
조사 호출 4/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ13: 빠진 글(번호 없는 줄 · 해결된 답)을 어떻게 메울까 — 묶음을 만드는 스크립트를 고치기 · 설계 때 원본을 직접 읽기, 재분해 뒤에도 지워지지 않게 · 추천: 없음 — 설계가 안을 견주어 사용자와 정한다
OQ14: 스크립트가 하신 말을 어디까지 늘어놓을까 — 묶음의 원문 · 쌓인 기록 · 열린 넘김, 처분을 적는 단위와 양, 표를 둘 파일 · 추천: 없음 — 설계가 안을 견주어 사용자와 정한다
OQ15: 11개 에픽을 채울 때 지난 대화를 어디까지 훑을까 · 추천: 없음 — 설계가 안을 견주어 사용자와 정한다
OQ16: 다시 해 보는 조건 — 횟수 · E1 말고 쓸 사례 · 사용자 메모리가 결과를 흐리지 않게 하는 길 · E1 설계 시작 때의 자료 · 추천: 없음 — 설계가 안을 견주어 사용자와 정한다
OQ17: 새 형식 로드맵과 지휘 맥락 경제 E5 · E6 과 나눌 몫 · 추천: 없음 — 설계가 안을 견주어 사용자와 정한다

### 질문
열린 질문 본문 — 위 다섯을 설계(브레인스토밍)로 넘길까.
「다섯 모두 설계로 넘긴다」 — 설계가 안을 견주어 보이고 정한다. 지금은 답이 비어 있어 설계 대화가 길어질 수 있다
「지금 더 정한다」 — 넘기기 전에 여기서 묻는다. 설계 안을 보기 전에 정하게 된다
레포 사실 본문 — 확인한 레포 사실(RC1–RC50)을 설계 근거로 실을까.
「싣는다」 — 설계가 다시 조사하지 않아도 된다. 열린 PR 이 머지되면 몇 가지는 다시 확인해야 한다
「설계가 새로 확인한다」 — 낡은 사실을 쓰지 않는다. 같은 조사를 되풀이한다

### 답
→ S14 · S15

## R7

### 지금 이해
포화 판정 1 이 짚은 빈 곳 여섯을 조사했다. 정해진 답(S2–S15)과 부딪히는 것은 없고, 설계로 넘긴 OQ13–OQ17 의 재료가 채워졌다.
- OQ13: 해결된 답은 index_brief 한 곳으로 실린다. 있는 묶음은 따로 채워야 하고, 재분해가 손글을 지우는 것을 막거나 알려야 한다.
- OQ14: 읽을 자리는 묶음 §6 · 쌓인 기록 · 받는 넘김에 더해 앞 에픽 설계문서의 결정 기록이 있다(비용 결정 B27 이 E5 에 닿지 않은 예).
- OQ15: 지휘 세션 기록이 네 로드맵 모두 남아 있다. 앞 에픽 설계문서의 결정 기록부터 보면 훑을 양이 준다.
- OQ16: E1 은 커밋 68f5849df 의 묶음과 `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` 로 다시 해 볼 수 있다. 둘째 재료 후보는 qg E5 다.
- OQ17: E4 · E5 · E6 · R5 가운데 이 일을 맡은 에픽은 없다. 새 형식에도 진행 중에 한 말과 원문 전체 대조가 비어 있다.
정정: 「아키텍처 도식 … 설명이 너무 부족한듯해」 는 E3 의 받는 넘김에 풀어 쓴 글로 있다. 원문만 없다.
조사 호출 6/60 · 이 라운드 본체 직접 1

### 조사 8 — repo_researcher · R7 · 묶음 7

~~~~~~~~
아래는 코드를 읽기만 하고 낸 결과다. 스크립트와 테스트는 돌리지 않았다. 「붉어진다 · 안 붉어진다」 는 모두 테스트 글과 픽스처를 읽고 판단한 것이다. path 는 모두 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/epic-context-carryover/` 기준이다.

**요약**
1. **바뀌는 자리**
   - 「해결: <답>」 만 실으려면 `index_brief` 의 OQ 줄 고르기 한 곳이다.
   - 번호 없는 줄까지 실으려면 `roadmap_render.py` 안 네 곳이다: `BriefIndex` · `index_brief` · `BUNDLE_FORMAT` · `render_bundle`.
   - 새 형식(team)의 번호 파일에도 실으려면 `bundle_parts` · `SOURCE_PARTS` · `render_sources` 세 곳이 더 든다.
   - 번호 없는 줄이 어느 에픽 몫인지 정하는 규칙은 지금 코드에 없다.
2. **막는 것**
   - `## 8.` 절이 있다고 막는 실행 스크립트는 찾지 못했다.
   - 붉어질 테스트는 넷이고, 조건은 RC8–RC11 에 있다.
3. **손으로 더한 절**
   - 그 에픽의 표 행이 바뀐 `update` 에서 경고 없이 사라진다. 알리거나 보존하는 코드는 없다.
   - 행이 그대로면 묶음을 다시 쓰지 않는다. 그래서 생성기를 고쳐도 이미 있는 묶음은 저절로 채워지지 않는다.
4. **원본을 직접 읽으라는 지시**
   - 옛 형식의 설계 지시에는 없다.

```yaml
repo_claims:
  # (1) 바뀌는 자리
  - id: RC1
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "index_brief — `for oq, line in brief_body.decision_entries(_body(brief, \"## 0.\"))[0]`"
    line: 328
    claim: "묶음 §3 의 OQ 줄은 원본 brief §3 이 아니라 §0 결정 목록에서 온다. index_brief 는 §3 을 읽지 않으므로 §3 에만 있는 「— 해결: <답>」 과 하위 줄이 빠진다. 답만 싣는다면 이 한 곳에서 해결된 OQ 의 줄을 §3 것으로 고르면 된다."
    touches: []
    decides: [OQ13]
  - id: RC2
    path: "plugins/spec-distill/scripts/check_brief.py"
    anchor: "§3 의 해결 결정 {oq} 줄에 해결 내용(`— 해결: <한 줄>`)이 없다"
    line: 1392
    claim: "brief 게이트는 해결된 OQ 의 §3 줄에 「— 해결: <한 줄>」 을 요구한다. 그래서 이 게이트를 거친 brief 에서는 답을 §3 에서 기계로 찾을 수 있다."
    touches: []
    decides: [OQ13]
  - id: RC3
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md"
    anchor: "- OQ1 [해결 ⟨S2⟩] — herdr 공개 갤러리의 칸반 · 보드 mod 후보를 어떻게 다룰까"
    line: 67
    claim: "실례: 묶음 §3 에는 질문만 있고, 답(「후보부터 살펴봤다 …」)은 손으로 더한 §8 의 487행에만 있다. 빠지는 정도는 brief 마다 다르다 — 2026-12-23-skill-size-compaction-brief/E1.md 56–64행은 §0 줄 자체에 답이 적혀 있어 묶음에도 실렸다."
    touches: []
    decides: [OQ13]
  - id: RC4
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "C_LINE_RE · _section4_index · bundle_parts 의 pick/cited"
    line: 397
    claim: "묶음의 §2–§5 는 표 행의 번호로 고른 줄만 싣는다: §2 는 C/D 꼴 줄, §4 는 «key»·RC 가 있는 항목(들여 쓴 본문 포함), §5 는 RC·ST 줄과 K 위험 줄. 번호 없는 줄은 색인에 들어가지 않는다. 실으려면 BriefIndex(264행) · index_brief(321행) · BUNDLE_FORMAT(380행) · render_bundle(424행) 네 곳이 바뀐다. 번호 없는 줄을 에픽에 나누는 규칙(부모 OQ 를 따라가기 · 모든 묶음에 싣기 등)은 새로 정해야 한다."
    touches: []
    decides: [OQ13]
  - id: RC5
    path: "plugins/spec-distill/scripts/team_files.py"
    anchor: "SOURCE_PARTS · render_sources"
    line: 31
    claim: "새 형식의 번호 파일(sources.md)도 같은 index_brief · bundle_parts 로 만든다(team_write.py 368 · 455행). 그래서 같은 줄이 빠진다. index_brief 만 고친 「해결」 줄은 두 형식에 함께 실린다. 번호 없는 줄을 새 칸으로 실으려면 SOURCE_PARTS 와 bundle_parts 의 묶음 수를 함께 늘려야 한다 — 수가 다르면 ValueError 다(roadmap_render.py 419행)."
    touches: []
    decides: [OQ13, OQ17]
  - id: RC6
    path: "plugins/spec-distill/scripts/team_write.py"
    anchor: "wanted_sections — 「framing 원문 · framing 질문 전체 · brief §6 · audit §6 순서」"
    line: 211
    claim: "새 형식의 원자료 사본(original.md)도 brief §2–§5 를 담지 않는다. 사용자 원문 쪽만 옮긴다."
    touches: []
    decides: [OQ13, OQ17]

  # (2) 묶음을 읽는 스크립트와 고정한 테스트
  - id: RC7
    path: "shared/settings/roadmap_model.py"
    anchor: "section_body · bundle_ids · collect_assigned"
    line: 246
    claim: "묶음을 읽는 스크립트는 머리말(type · epic · roadmap · source_brief · ids)과 §7 만 본다. ids: collect_assigned(668행) · roadmap_render.extract_rows(237행) · check_bundle_coverage.check(528행). 머리말 type/epic/roadmap: spec_review_bundle.py 78–137행. §7: extract_rows(238행) · lookout_epics.interface_items(163행). 절 목록 전체를 검사하는 실행 코드는 찾지 못했다. 막히는 경우는 셋이다 — `## 7.` 머리가 둘이면 FormatError, §7 의 「받는 것 · 넘기는 것」 줄이 없으면 TableError, ids 에 brief 에 없는 번호를 넣으면 쓴 뒤 검증의 unknown_ids 로 되돌려진다. lookout 은 제목에 「인터페이스」 가 든 다른 절도 읽는다."
    touches: []
    decides: [OQ13]
  - id: RC8
    path: "plugins/spec-distill/tests/test_roadmap_render.py"
    anchor: "GoldenSample.test_bundles_byte_equal"
    line: 434
    claim: "2026-10-11-persistent-explore-pm-decompose 의 모든 묶음이 생성기 출력과 바이트까지 같아야 한다. 그 원본 brief §2 에 번호 없는 줄이 넷 있어(314 · 365 · 367 · 369행) 번호 없는 줄을 실으면 붉어진다. 그 brief §3 에는 해결된 OQ 가 없어 「해결」 줄만 바꾸는 변경에는 안 걸린다. 열린 OQ 까지 §3 줄로 바꾸면 글자가 다른 OQ37 · OQ38 에서 붉어진다."
    touches: []
    decides: [OQ13]
  - id: RC9
    path: "plugins/spec-distill/tests/test_roadmap_write.sh"
    anchor: "R1 AC3: 옛 형식 create 의 나무가 변경 전과 바이트가 같다"
    line: 136
    claim: "만든 로드맵 폴더 전체의 sha256 이 박혀 있다. 픽스처 brief 의 §2–§5 줄에는 모두 번호가 있고 §3 에 해결 줄이 없다. 그래서 새 절을 내용이 있을 때만 내면 그대로이고, 빈 절(「- 없음」)이라도 늘 내면 붉어진다. 기준 값을 까닭과 함께 갱신한 전례가 네 번 적혀 있다(132–135행)."
    touches: []
    decides: [OQ13]
  - id: RC10
    path: "plugins/spec-distill/tests/test_roadmap_render.py"
    anchor: "Render.test_bundle — `got.endswith(\"- 넘기는 것: 없음\\n\")`"
    line: 176
    claim: "묶음이 §7 로 끝난다고 고정한다. §7 뒤에 늘 나오는 절을 더하면 붉어진다. 같은 파일의 TeamParts(524–541행)는 칸 이름 넷과, 묶음 §2–§5 본문이 bundle_parts 결과와 같다는 것을 고정한다."
    touches: []
    decides: [OQ13]
  - id: RC11
    path: "plugins/spec-distill/tests/test_roadmap_status.sh"
    anchor: "real_check — `## 0. 역참조` … `## 7. 인터페이스` 목록 비교"
    line: 1176
    claim: "2026-10-11 로드맵의 커밋된 묶음이 `## ` 제목 여덟 개와 정확히 같아야 한다. 생성기만 고치면 안 걸리지만, RC8 을 풀려고 그 묶음들을 새 절과 함께 다시 만들면 여기서 붉어진다. 다른 로드맵의 묶음은 보지 않는다."
    touches: []
    decides: [OQ13]

  # (3) 다시 만들 때 손으로 더한 절
  - id: RC12
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "cmd_update — `text = R.render_bundle(new[i], …)` · `writes[path] = text`"
    line: 490
    claim: "옛 형식 update 는 표 행이 바뀐 에픽의 묶음을 통째로 새로 만들어 덮어쓴다. 있던 글은 「다른가」 만 보고 버리므로 손으로 더한 §8 · §9 가 사라진다. 이를 알리는 줄은 없다 — 화면에는 「묶음 N개 씀」 만 나온다(521행). 사라지거나 묶음이 아니게 된 에픽의 파일은 지운다. 머지되거나 끝난 에픽은 거절한다(453행)."
    touches: []
    decides: [OQ13]
  - id: RC13
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "cmd_update — 「바뀐 에픽이 없다 — 쓰지 않았다」"
    line: 448
    claim: "행이 같은 에픽의 묶음은 다시 쓰지 않는다. 비교에 쓰는 옛 행은 묶음의 ids 와 §7 만 읽으므로 손으로 더한 절도, brief 나 생성기가 바뀐 것도 바뀜으로 잡히지 않는다. 그래서 생성기를 고쳐도 이미 있는 묶음을 채우려면 행을 바꾸거나 따로 채우는 길이 필요하다. migrate 도 묶음 파일을 건드리지 않는다(535행)."
    touches: []
    decides: [OQ13]
  - id: RC14
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "cmd_create — 「이 생성기가 만들지 않은 파일은 덮어쓰지 않는다」"
    line: 317
    claim: "create 를 다시 돌리면 `## 생성 기록` 에 있는 파일은 손으로 고쳤는지 보지 않고 덮어쓴다. 거절은 기록에 없는 파일에만 걸린다."
    touches: []
    decides: [OQ13]
  - id: RC15
    path: "plugins/spec-distill/scripts/team_write.py"
    anchor: "check_rerun · hand_fixes · update_files"
    line: 384
    claim: "새 형식에는 손글을 지키는 전례가 있다. INTENT.md 에 결정 기록 줄이 있으면 create 가 거절하고, update 는 INTENT.md 를 쓰지 않고 손으로 고칠 글만 낸다. 다만 번호 파일 sources.md 는 옛 묶음처럼 글이 다르면 덮어쓴다(469행)."
    touches: []
    decides: [OQ13, OQ17]
  - id: RC16
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md"
    anchor: "생성기가 이 파일을 다시 만들면 이 절은 사라진다 — 그때는 원본 brief 의 같은 절을 읽는다."
    line: 438
    claim: "사라진다는 경고는 손으로 더한 절 안에만 있다. 재분해 절차(references/redecompose.md 115행)는 「바뀐 블록과 그 묶음만 다시 쓰고」 라고만 한다. 손으로 더한 §8 은 이 로드맵의 E1–E5 모두에, §9 는 E3 · E4 · E5 에 있다. 다른 로드맵의 묶음에서는 §8 이상을 찾지 못했다. E3 의 §9 에는 2026-12-12 에 더한 사용자 원문이 있다 — 원본 brief(2026-12-06) 뒤의 말이라 원본을 읽는 길로는 되찾지 못한다."
    touches: []
    decides: [OQ13, OQ14]

  # (4) 원본을 직접 읽으라는 지시
  - id: RC17
    path: "plugins/spec-distill/references/epic-handoff.md"
    anchor: "압축 요약에 기대지 말고 첨부한 묶음을 다시 읽는다"
    line: 7
    claim: "옛 형식의 에픽 넘김 줄은 첨부한 묶음의 모든 번호를 읽으라고만 한다. 원본 brief · audit 를 열라는 지시는 없다. 리더 세션도 같은 내용을 입력으로 쓴다(conducting-step-3.md 6행 · conducting-manual.md 13행)."
    touches: []
    decides: [OQ13]
  - id: RC18
    path: "plugins/spec-distill/references/conducting.md"
    anchor: "설계 대화에서는 묶음과 원문을 다시 읽고"
    line: 9
    claim: "가장 가까운 지시다. 하지만 「원문」 이 원본 brief 인지 묶음 §6 의 사용자 원문인지 적지 않았고 경로도 없다. conducting*.md 에서 원본 brief · audit 를 설계 입력으로 짚는 다른 문장은 찾지 못했다."
    touches: []
    decides: [OQ13]
  - id: RC19
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "BUNDLE_FORMAT — 「- 원본 brief: `%s` (audit `%s`)」"
    line: 384
    claim: "묶음 §0 에 원본 brief 와 audit 의 경로가 이미 실린다. 읽으라는 말은 없다. 로드맵 템플릿 8행의 「에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다」 도 읽기 지시가 아니다."
    touches: []
    decides: [OQ13]
  - id: RC20
    path: "plugins/spec-distill/references/brief-handoff.md"
    anchor: "## brainstorming 지시 — 「§3 열린 질문 · §4 조사 · §5 위험을 번호째 설계의 입력으로 읽는다」"
    line: 8
    claim: "brief 를 직접 읽으라는 지시는 여기 있지만 나누지 않은 일(brief 하나로 설계)의 길이다. 에픽 설계는 이 파일을 쓰지 않는다. 새 형식 넘김 줄(epic-handoff.md 24행)은 원자료 사본 전체와 번호 파일을 읽으라고 하지만, 그 둘에도 번호 없는 §2–§5 줄은 없다(RC5 · RC6)."
    touches: []
    decides: [OQ13, OQ17]
  - id: RC21
    path: "plugins/spec-distill/tests/test_epic_handoff.sh"
    anchor: "AC2: 자리표는 넷(bundle-abs · bundle-rel · roadmap-rel · epic-id)뿐"
    line: 55
    claim: "넘김 줄에 읽기 지시를 더할 때 걸리는 테스트다. `<brief-rel>` 같은 새 자리표를 넣으면 붉어진다. 묶음 §0 의 경로를 가리키는 문장이면 이 검사에는 안 걸린다. 136행이 새 형식 줄을 옛 줄에서 기계로 치환한 글과 같다고 고정하므로 옛 줄에 더한 문장은 새 형식 줄에도 넣거나 테스트의 치환 표를 고쳐야 한다."
    touches: []
    decides: [OQ13, OQ17]
  - id: RC22
    path: "plugins/spec-distill/references/docreview-profiles/design-doc.md"
    anchor: "ground_truth — `epic-bundle` 이면 묶음 모드"
    line: 3
    claim: "에픽 설계문서 리뷰의 정답 출처는 묶음 파일이다. 설계 때만 원본을 읽게 하면 묶음에 없는 줄이 설계에서 빠져도 리뷰의 정답 출처에는 그 줄이 없다."
    touches: []
    decides: [OQ13]
unanswered: "손으로 더한 §8 이 이미 한 번 지워졌다가 되살려졌는지는 확인하지 못했다(git 이력을 볼 도구가 없었다). 로드맵 이력에는 §8 을 더한 2026-12-07 뒤에도 E1 · E3 · E5 가 「바뀐 에픽」 으로 적혔는데 절은 지금 남아 있다. OQ15 · OQ16 에 닿는 근거는 이 질문의 범위에서 나오지 않았다."
```
~~~~~~~~

### 조사 8 의 확인 — orchestrator · R7

- 확인 RC58 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#index_brief — 묶음 §3 의 줄은 brief §0 에서 오고 §3 은 읽지 않는다. 해결된 답(「— 해결: <한 줄>」)은 check_brief 가 §3 에 요구하므로, 답만 싣는 고침은 index_brief 한 곳이다
- 확인 RC59 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#bundle_parts — §2–§5 는 번호로 고른 줄만 싣는다. 번호 없는 줄까지 실으려면 BriefIndex · index_brief · BUNDLE_FORMAT · render_bundle 이 바뀌고, 그 줄을 어느 에픽에 줄지 정하는 규칙이 지금 없다
- 확인 RC60 — 확인 — plugins/spec-distill/scripts/team_write.py#bundle_parts — 새 형식의 번호 파일도 같은 index_brief · bundle_parts 로 만들어 같은 줄이 빠진다. index_brief 를 고치면 두 형식에 함께 실린다
- 확인 RC61 — 확인 — plugins/spec-distill/tests/test_roadmap_render.py#test_bundles_byte_equal — 묶음 꼴을 고정한 테스트 넷(바이트 일치 · 나무 sha256 · 「넘기는 것: 없음」 으로 끝남 · 2026-10-11 로드맵의 절 제목 목록)이 있다. 어느 것이 붉어지는지는 돌려 보지 않고 글로 판단했다
- 확인 RC62 — 확인 — plugins/spec-distill/scripts/roadmap_write.py#cmd_update — 재분해는 행이 바뀐 에픽의 묶음을 새로 만든 글로 덮어쓰고, 손으로 더한 절이 사라지는 것을 알리지 않는다
- 확인 RC63 — 확인 — plugins/spec-distill/scripts/roadmap_write.py#바뀐 에픽이 없다 — 쓰지 않았다 — 행이 그대로인 에픽의 묶음은 다시 쓰지 않는다 — 생성기를 고쳐도 이미 있는 묶음은 채워지지 않는다
- 확인 RC64 — 확인 — plugins/spec-distill/scripts/team_write.py#check_rerun — 새 형식의 create 는 INTENT.md 결정 기록에 줄이 있으면 거절하고, update 는 있던 INTENT.md 를 쓰지 않고 손으로 고칠 글을 낸다 — 손글을 지키는 전례다
- 확인 RC65 — 확인 — plugins/spec-distill/references/epic-handoff.md#에픽 넘김 줄 — 옛 형식의 설계 시작 줄은 묶음의 모든 번호를 읽고 「묶음의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다」 고 이미 지시한다. 원본 brief · audit 를 읽으라는 지시와 쌓인 기록 · 받는 넘김을 읽으라는 지시는 없다
- 확인 RC66 — 확인 — plugins/spec-distill/tests/test_epic_handoff.sh#AC2: 자리표는 넷 — 넘김 줄에 새 자리표를 넣으면 붉어지고, 새 형식 줄은 옛 줄을 치환한 글과 같아야 한다 — 한쪽만 고칠 수 없다
- 확인 RC67 — 확인 — plugins/spec-distill/references/docreview-profiles/design-doc.md#ground_truth — 에픽 설계문서 리뷰는 묶음을 정답 출처로 삼는다 — 묶음에 없는 말은 설계에서 빠져도 리뷰가 잡을 근거가 없다
- 확인 RC68 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md### 8. — 손으로 더한 §8 이상의 절은 대시보드 로드맵의 E1–E5 에만 있다

### 조사 9 — repo_researcher · R7 · 묶음 7

~~~~~~~~
레포 근거 조사 결과다. 읽기만 했고(Read · Grep · Glob) 스크립트와 테스트는 돌리지 않았다.

파일 루트는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/epic-context-carryover` 이고, 아래 `path` 는 그 상대경로다. RC5 만 다른 워크트리의 파일이다.

**질문별 요지**
- **(1) 남은 에픽의 몫**
  - E4 는 새 형식을 켜기 전 수리, E5 는 켜기와 받는 길, E6 은 레포 원칙(HANDBOOK) 전파, R5 는 옛 로드맵과 묶음 이전이다.
  - 네 블록의 범위에 「설계 대화가 사용자 말을 실제로 썼는지 확인」 하는 일은 없다.
- **(2) 줄 번호 장치와 확인**
  - 사용자 원문을 줄 번호로 가리키는 장치는 새 형식에만 있다.
  - 설계의 첫 메시지 전에는 글 지시만 있고, 도는 스크립트 확인은 찾지 못했다.
- **(3) 공통 입력 함수**
  - 두 형식의 출처는 같은 brief §6 이고, 그것을 자르는 함수(`section6`)도 이미 함께 쓴다.
  - 다만 싣는 파일의 꼴이 달라, 지금 있는 함수 하나가 두 파일을 그대로 받지는 못한다(RC24).

```yaml
repo_claims:
  # ── (1) 남은 에픽의 몫과 예약
  - id: RC1
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E4 — 새 형식 켜기 전 수리"
    line: 87
    claim: "E4(의존 E1)는 새 형식의 원자료 출처 검사, team 넘김 줄과 spec-review 를 team 형식에 맞추기, 결과 대조의 출처 내용 검사 다시 짓기 등을 맡는다. 새 형식 켜기(E5)와 옛 로드맵 이전(R5)은 하지 않는다. 예약에 epic-handoff.md, team-files.md, team_files.py, team_write.py, team_layout.py, team_check.py, start_bundle.py, walk_table.py, conducting-team.md, spec-review/SKILL.md, spec_review_bundle.py, epic-conductor/SKILL.md 가 있다."
    touches: []
    decides: [OQ17]
  - id: RC2
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E5 — 새 형식 켜기와 받는 길"
    line: 98
    claim: "E5(의존 E1 · E4)는 새 형식을 생성기 기본값으로 켠다. 「로드맵 잡기」 글에 나누기 전 원자료 파일 만들기, 승인 화면에 지시 원문 범위 보이기를 넣고, 재분해 절차가 새 형식 표를 다루게 한다. 예약은 roadmap_write.py, skills/roadmap-draft/, roadmap_render.py, team_write.py, team_layout.py, team-files.md, brief-handoff.md, context-build/references/finishing.md, epic-conductor/SKILL.md, README.md 다. 설계 대화가 원문을 읽고 썼는지 확인하는 일은 범위 글에 없다."
    touches: []
    decides: [OQ13, OQ17]
  - id: RC3
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/E5.md"
    anchor: "ids: [C2, D11, K1]"
    claim: "E5 에 배정된 제약은 C2(모든 단계가 팀을 쓰고 작은 일도 지휘자를 거친다)와 D11(일꾼 파일은 대조해 믿고 작은 일은 가볍게) 둘이고 열린 질문은 없다. 사용자가 이미 한 말을 설계로 나르는 일에 관한 번호는 배정돼 있지 않다."
    touches: []
    decides: [OQ17]
  - id: RC4
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E6 — 원칙이 내려가고 올라가는 길"
    line: 110
    claim: "E6(의존 E4, 묶음 없음)은 레포 전체 원칙(HANDBOOK)이 일꾼에게 내려가고 회고에서 올라가는 길을 맡는다. 옛 형식의 보내는 글과 지휘 걸음, 새 스크립트와 새 감지 장치는 하지 않는다. 예약에 conducting-team.md, team-files.md, conductor-dispatch.md, conducting-step-6.md, conducting-step-7.md, merge-prep.md, roadmap-draft/SKILL.md, CLAUDE.md 가 있다."
    touches: []
    decides: [OQ17]
  - id: RC5
    path: "docs/superpowers/specs/2026-12-19-principles-flow-design.md"
    anchor: "## Non-goals"
    line: 32
    claim: "E6 설계문서는 이 브랜치에 없고 /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/ 아래 같은 경로에 있다. 옛 형식 로드맵의 보내는 글과 지휘 걸음을 고치지 않는다고 적고, PR 은 E4 머지 뒤와 E5 머지 뒤 둘로 나눈다. 읽은 범위(1–359행)에 에픽별 사용자 말을 설계 대화로 나르는 항목은 없었다."
    touches: []
    decides: [OQ17]
  - id: RC6
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### R5 — 이전 · 재측정"
    line: 136
    claim: "R5 는 도는 로드맵, 에픽 묶음, 설계문서의 지휘 기록을 새 구조로 옮기고 옛 장치를 정리하고 재측정한다. R1 · R2 · R3 · E1–E6 전부에 의존하고 새 기능은 하지 않는다. 예약에 docs/superpowers/specs/ 와 docs/superpowers/roadmaps/ 폴더 전체, conductor_ledger.py, conductor_state.py, CLAUDE.md 가 있어, 지금 있는 로드맵의 묶음을 고치는 일은 이 예약과 겹친다."
    touches: []
    decides: [OQ15, OQ17]
  - id: RC7
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/R5.md"
    anchor: "D21"
    line: 47
    claim: "R5 의 D21(provisional)은 에픽 묶음을 과제 폴더의 INTENT.md 로 바꾸고 설계문서의 지휘 기록도 거기로 모은다는 결정이다. 기존 지휘 기록과 도는 로드맵을 옮기는 길은 OQ29 로 아직 열려 있다. 옛 묶음에 더한 것은 R5 때 옮길 대상이 된다."
    touches: []
    decides: [OQ13, OQ17]
  - id: RC8
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "경로 예약:"
    line: 93
    claim: "E4 · E5 · E6 · R5 네 블록의 예약 어디에도 check_bundle_coverage.py, conducting-step-3.md, redecompose.md 는 없다. 넷 가운데 epic-handoff.md 와 team_files.py 는 E4 에만, roadmap_render.py(옛 묶음과 번호 파일의 생성기)는 E5 에만 있다. R1 · R2 · E1–E3 의 예약 줄은 확인하지 못했다."
    touches: []
    decides: [OQ13, OQ17]

  # ── (2) 새 형식에서 만들어지고 읽히는 길
  - id: RC9
    path: "plugins/spec-distill/scripts/team_write.py"
    anchor: "wanted_sections"
    line: 211
    claim: "intent/original.md 는 framing 원문, 질문 전체, brief §6, audit §6(발화가 모두 brief 에 있으면 뺀다)의 바이트 사본을 출처 줄과 함께 이어 만든다. 번호 배정과 무관하게 통째로 옮기므로 번호 없는 사용자 줄도 이 파일에는 남는다."
    touches: []
    decides: [OQ13, OQ14]
  - id: RC10
    path: "plugins/spec-distill/scripts/team_files.py"
    anchor: "intent_ranges"
    line: 175
    claim: "사용자 원문을 줄 번호로 가리키는 장치가 새 형식에는 이미 있다. INTENT.md 「지시 원문」 의 `- 범위: intent/original.md 23–57행 · 75–87행` 꼴 줄을 parse_ranges · original_pointer · intent_ranges 가 읽는다. original.md 는 덧붙이기만 받으므로 앞 줄 번호가 밀리지 않는다(references/team-files.md 84–92 · 189 · 862행)."
    touches: []
    decides: [OQ14, OQ17]
  - id: RC11
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "설계하는 쪽은 이 파일 전체를 읽는다"
    line: 189
    claim: "줄 범위는 일꾼용이고 설계하는 쪽은 original.md 전체를 읽는 것이 계약이다. start_bundle.py 의 _original_line(281행)도 design 단계면 범위 없이 전체를 가리키고, epic-handoff.md 24행의 team 넘김 줄도 설계 전에 원자료 전체와 번호 파일을 읽으라고 한다."
    touches: []
    decides: [OQ13, OQ14, OQ17]
  - id: RC12
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "bundle_parts"
    line: 397
    claim: "그 에픽에 배정된 번호의 줄만 골라 낸다. 옛 묶음의 번호 절과 새 형식의 sources.md 가 모두 이 함수로 만들어진다(team_write.py create_files 350 · update_files 442). 번호 없는 줄이 번호 목록에서 빠지는 것은 두 형식에 공통이다."
    touches: []
    decides: [OQ13, OQ17]
  - id: RC13
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "사람이 고치지 않는다"
    line: 286
    claim: "sources.md 는 create 가 매번, update(재분해)가 글이 다르면 다시 쓰므로 손으로 더한 줄은 없어진다. 이미 있는 INTENT.md 는 update 가 다시 쓰지 않는다(97행). 옛 형식은 재분해가 바뀐 블록의 묶음을 다시 쓴다(references/redecompose.md 115행)."
    touches: []
    decides: [OQ13]
  - id: RC14
    path: "plugins/spec-distill/scripts/team_files.py"
    anchor: "DECISION_KINDS"
    line: 457
    claim: "INTENT.md 결정 기록은 append_decision(503)으로 덧붙이기만 하고 종류는 고정된 아홉이다. `결정` 은 있지만 사용자 말 원문 전용 종류는 없다. references/conducting-resume.md 80행은 옛 형식이 design-dialog.md 에 남기는 설계 대화의 사용자 말을 team 형식에서는 이 결정 기록에 둔다고 적는다."
    touches: []
    decides: [OQ13, OQ14]
  - id: RC15
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "재분해 때 새 사용자 말은 끝에 붙고"
    line: 189
    claim: "로드맵 뒤에 나온 새 사용자 말은 재분해 때 original.md 끝에 붙는다고 적는다."
    touches: []
    decides: [OQ13, OQ15]
  - id: RC16
    path: "plugins/spec-distill/scripts/team_write.py"
    anchor: "update_files"
    line: 442
    claim: "RC15 와 다르게 읽히는 구현이다. update_files 는 sources.md 와 새 과제의 파일만 쓰고 original.md 는 쓰지 않는다. original.md 는 따로 부르는 original 명령(cmd_original, 505)이 쓰고, 사본의 출처는 source_brief 와 그 audit · framing audit 뿐이다(team-files.md 223 · 236행). 설계 대화나 다른 세션에서 한 말은 그 원본들에 먼저 들어가야 original.md 에 닿는다."
    touches: []
    decides: [OQ13, OQ14, OQ15]
  - id: RC17
    path: "plugins/spec-distill/scripts/check_bundle_coverage.py"
    anchor: "origin_notes"
    line: 491
    claim: "`## 원문 대조` 표 검사는 설계문서 글만 받는다. 표가 없음, 셋째 칸이 그대로/바꿈/넘김 밖의 값, 바꿈 · 넘김의 빈 넷째 칸만 알린다. original.md 를 읽지 않으므로 원문의 어느 줄이 표에 없는지는 세지 못한다. 알림과 얕은 답은 종료 코드를 바꾸지 않고, 정답 출처가 번호 파일일 때만 돈다(team-files.md 753행)."
    touches: []
    decides: [OQ14, OQ17]
  - id: RC18
    path: "plugins/spec-distill/references/epic-handoff.md"
    anchor: "원문 요소 · 설계 요소 · 그대로/바꿈 · 근거"
    line: 24
    claim: "team 넘김 줄은 원자료의 요소마다 한 행인 `## 원문 대조` 표를 요구하지만 칸에 줄 번호가 없다. 요소의 단위는 쓰는 쪽이 정한다."
    touches: []
    decides: [OQ14]
  - id: RC19
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "설계문서 원문 대조"
    line: 128
    claim: "RC18 과 어긋나는 글이다. 설계문서의 원문 대조가 원자료를 줄 범위로 가리킨다고 적는다. 넘김 줄(epic-handoff.md 24)과 검사(origin_notes)는 줄 범위를 요구하지 않는다."
    touches: []
    decides: [OQ14]
  - id: RC20
    path: "plugins/spec-distill/references/epic-handoff.md"
    anchor: "번호 대조"
    line: 7
    claim: "옛 형식의 넘김 줄은 묶음의 모든 번호를 읽고 번호 대조 표를 두라고만 한다. 원문 대조 표 지시는 없으므로, 원문을 요소별로 처분하는 표는 새 형식에만 있다."
    touches: []
    decides: [OQ14, OQ17]
  - id: RC21
    path: "plugins/spec-distill/references/conducting-team.md"
    anchor: "방향 확인"
    line: 13
    claim: "새 형식에는 과제를 받으면 바로 시작하지 않고 사용자 원문의 구조에서 뽑은 대응표와 찾은 것을 먼저 보이라는 글 지시가 있다. 이것은 지시일 뿐 대응표가 원문을 다 덮는지 보는 스크립트가 붙어 있지는 않다."
    touches: []
    decides: [OQ14, OQ17]
  - id: RC22
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "| `design` | 없음 |"
    line: 621
    claim: "design 시작 묶음에는 관문이 없다. 번호 대조와 원문 대조는 이미 쓴 설계문서를 입력으로 받고(check_bundle_coverage.py coverage, 899행), spec-review 진입 대조도 같다(spec_review_bundle.py entry, 63행). 설계의 첫 메시지 전에 원문을 읽고 썼는지 확인하는 스크립트는 찾지 못했다."
    touches: []
    decides: [OQ14, OQ17]
  - id: RC23
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "c_flush"
    line: 1830
    claim: "쌓인 기록은 기계 상태에 있다가 flush 때 옛 형식이면 설계문서의 지휘 기록으로, team 형식이면 INTENT.md 결정 기록으로 옮겨지고 원래 자리에서 빠진다. team 형식에서 상태 브랜치를 쓰면 상태 브랜치의 pending.md 에도 있다. 읽는 명령 `pending --epic`(c_pending, 1913)은 두 자리를 함께 내므로 두 형식에 공통으로 쓸 수 있지만, 이미 옮긴 줄은 내지 않는다. 열린 넘김은 control_plane.py epic_view(1432)가 에픽별로 낸다."
    touches: []
    decides: [OQ14, OQ17]

  # ── (3) 두 형식이 같은 입력 함수를 쓸 수 있는가
  - id: RC24
    path: "plugins/spec-distill/scripts/team_write.py"
    anchor: "_user_words"
    line: 172
    claim: "새 형식도 옛 형식처럼 source_brief 의 §6 을 section6 으로 자르므로 「brief §6 의 줄」 까지는 한 함수로 낼 수 있다. 완성된 파일을 입력으로 하면 다르다. (가) 자리: 묶음의 `## 6. 사용자 원문` 절 / intent/original.md 전체. (나) original.md 에는 본문이 아닌 출처 줄이 섞인다. (다) framing 원문은 original.md 에서 따로 된 구간이고, 옛 묶음에서는 S1 안에 빈칸 넷을 들인 펜스다(raw_source.py _block, 291). (라) original.md 는 앞머리가 바뀌면 절을 끝에 통째로 다시 붙여 같은 말이 두 번 있을 수 있다(team_files.py extend_original, 649). (마) 에픽 몫의 줄 범위는 새 형식에만 있다."
    touches: []
    decides: [OQ14, OQ17]
  - id: RC25
    path: "plugins/spec-distill/scripts/team_files.py"
    anchor: "parse_original"
    line: 622
    claim: "새 형식 쪽 입력 함수는 이미 있다. parse_original 이 구간(Section, 569)마다 출처와 본문 첫 줄의 original.md 줄 번호(start), 본문 바이트를 내고 byte_lines(580)가 줄을 나눈다. 출처 줄과 본문이 갈려 있어 줄 단위로 늘어놓는 재료가 된다."
    touches: []
    decides: [OQ14]
  - id: RC26
    path: "plugins/spec-distill/scripts/brief_body.py"
    anchor: "anchor_items"
    line: 584
    claim: "옛 형식 쪽에는 §6 본문을 `S<n>` 항목과 뒤따르는 줄로 가르는 함수가 이미 있다. 줄 번호는 anchor_lines(518)가 앵커 줄에 대해서만 절 안 번호로 낸다. 묶음 파일의 줄 번호로 사용자 원문을 가리키는 장치는 찾지 못했다."
    touches: []
    decides: [OQ14]
  - id: RC27
    path: "plugins/spec-distill/scripts/roadmap_render.py"
    anchor: "render_bundle"
    line: 424
    claim: "옛 형식은 brief §6 에 audit 추가분을 합친 글(_merge_s6, 282)을 모든 에픽 묶음에 통째로 싣는다. 사용자 원문 자체는 묶음에 있고, 어느 줄이 그 에픽의 몫인지는 배정된 번호로만 드러난다. 묶음을 다시 쓰면 앞 절의 길이에 따라 파일 줄 번호가 달라질 수 있다."
    touches: []
    decides: [OQ13, OQ14]
  - id: RC28
    path: "plugins/spec-distill/scripts/record_source.py"
    anchor: "READ_NOTE"
    line: 56
    claim: "의도 맞추기 기록으로 시작한 brief 는 §6 첫 칸에 기록 전문이 들어가고, 그 안의 「원문」 절과 「받은 답」 블록만 사용자의 말이며 질문 · 추천 · 넘김 · 메모는 모델의 글이다. 이 스크립트는 줄이 사용자 글인지 모델 글인지 판정하지 않는다고 적는다(머리 주석). §6 을 줄 단위로 늘어놓으면 두 형식 모두 모델 글이 섞인다."
    touches: []
    decides: [OQ14]
  - id: RC29
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "c.add_argument(\"--layout\", choices=team_layout.LAYOUTS"
    line: 671
    claim: "지금은 `--layout` 을 주지 않으면 옛 형식으로 만든다. docs/superpowers/roadmaps/ 를 `^layout:` 으로 찾았을 때 머리말에 layout 을 둔 로드맵은 없었다. 새 형식은 E5 전까지 기본이 아니다."
    touches: []
    decides: [OQ17]
unanswered: "새 형식이 이 문제를 실제로 막는지 돌려 본 기록은 찾지 못했다. OQ16(다시 해 보는 조건)에 닿는 근거는 이 질문에서 나오지 않았다. 못 읽은 것: E6 설계문서 360행 뒤(낱말 검색만), R1 · R2 · E1–E3 의 경로 예약, team_check.py 본문(검색 줄만). OQ15 는 원문이 들어갈 수 있는 출처와 R5 예약 겹침까지만 답했고, 지난 대화를 어디까지 훑을지에 대한 근거는 없다."
```

**본체가 다시 볼 것**
- RC15 와 RC16, RC18 과 RC19 는 서로 어긋나는 짝이라 둘 다 실었다.
- RC5 의 `path` 는 이 브랜치에서 열리지 않는다. principles-flow 워크트리에서 확인해야 한다.
- 「찾지 못했다」 는 주장(RC22 · RC26)은 `plugins/spec-distill` 의 scripts 와 references 를 읽고 검색한 범위의 결과다.

~~~~~~~~

### 조사 9 의 확인 — orchestrator · R7

- 확인 RC69 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md### E4 — 새 형식 켜기 전 수리 — E4(일부 머지 4/6)는 켜기 전 수리, E5 는 새 형식을 기본으로 켜기, E6 은 레포 원칙(HANDBOOK) 전파, R5 는 옛 로드맵 · 묶음 · 지휘 기록 이전이다. 네 블록의 범위에 「설계 대화가 사용자의 말을 실제로 썼는지」 를 확인하는 일은 없다
- 확인 RC70 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md### R5 — 이전 · 재측정 — R5 는 docs/superpowers/roadmaps/ 와 specs/ 를 통째로 예약하고 모든 앞 에픽 뒤에 돈다. 지금 묶음에 채운 글은 R5 때 옮길 대상이 되고, 옮기는 길은 OQ29 로 열려 있다
- 확인 RC71 — 확인 — plugins/spec-distill/scripts/team_write.py#wanted_sections — 새 형식의 original.md 는 framing 원문 · 질문 전체 · brief §6 · audit §6 을 통째로 옮긴다. 출처가 이 넷뿐이라 설계 대화나 다른 에픽 도중에 한 말은 들어가지 않는다
- 확인 RC72 — 확인 — plugins/spec-distill/references/team-files.md#재분해 때 새 사용자 말은 끝에 붙고 — 글은 재분해 때 새 말이 끝에 붙는다고 하지만, update 코드는 original.md 가 없을 때만 새로 만들고(372행) 있는 것에 덧붙이는 일은 따로 부르는 original 명령이 한다
- 확인 RC73 — 확인 — plugins/spec-distill/scripts/team_files.py#parse_original — 새 형식은 원문을 줄 번호로 가리키고 구간별 본문을 내는 함수가 이미 있다. 옛 형식은 brief_body.anchor_items 가 §6 을 항목과 줄로 가른다. 줄 단위 목록은 두 형식 모두 만들 수 있으나 읽는 자리의 꼴이 다르다
- 확인 RC74 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#origin_notes — 새 형식의 원문 대조 검사는 설계문서 글만 받아 표에 적힌 행만 본다 — 원문의 어느 줄이 표에 없는지는 세지 않는다. 새 형식에도 빈 곳이 있다
- 확인 RC75 — 확인 — plugins/spec-distill/references/team-files.md#| `design` | 없음 | — 새 형식에서 설계 시작 앞에는 관문이 없다. 원문의 대응표를 첫 메시지에 먼저 보이라는 글 지시만 있다(conducting-team.md 「방향 확인」)
- 확인 RC76 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#c_pending — 쌓인 기록은 `pending --epic` 으로 두 형식 모두 읽을 수 있다. flush 로 옮긴 줄은 내지 않는다
- 확인 RC77 — 확인 — plugins/spec-distill/scripts/record_source.py#READ_NOTE — 의도 맞추기 기록으로 시작한 brief 는 §6 첫 칸에 기록 전문이 실려 모델의 글(질문 · 추천 · 메모)이 섞인다. 스크립트는 사용자의 글인지 판정하지 않는다

### 조사 10 — orchestrator · R7 · 묶음 8

- 확인 RC51 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md### 6. — brief_body.anchor_items 로 대상 11개 묶음의 §6 을 늘어놓은 값: 로드맵 안에서는 모든 에픽의 §6 이 같다. 지휘 맥락 경제 122줄 · 항목 50(선택 33 · 말 17), 화면 글 192줄 · 30(17 · 13), 대시보드 185줄 · 36(27 · 9), qg 96줄 · 22(21 · 1). 거부된 줄 0. 최초 요청(S1) 항목 하나에 23 · 132 · 113 · 52줄이 들었다
- 확인 RC52 — 확인 — /Users/jeonghokim/.claude/projects(레포 밖) — 대상 로드맵 넷 모두 지휘 장부를 쓴 세션의 기록이 남아 있다(2026-11-20 부터). 대시보드는 지휘 세션 둘(fbcaa0df 12-05~12-21 · a1fe46f8 12-21~12-23)이고 직접 친 글과 질문 창 답이 108 + 30건, 다른 세션의 알림(<hc …>)이 섞여 있다
- 확인 RC53 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E5.md#mod 의 `$.session.usage()` — 12-17 답 「E1 에서 빼고 E5 에서 네이티브로」(비용 칸)가 E1 설계문서 결정 기록 B27(docs/superpowers/specs/2026-12-10-lookout-status-board-design.md 684행)에는 원문으로 있으나 E5 묶음 · E5 가 받는 넘김에 없고, E5 묶음에는 「E1 은 플러그인의 값 표로 계산한다」 는 옛 글이 남아 있다
- 확인 RC54 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md### 9. — 12-12 의 「지침 보기」 말은 원문으로 묶음에 손으로 더해졌고, 그 절이 「생성기가 이 파일을 다시 만들면 이 절은 사라진다」 고 스스로 적는다. 12-09 의 「아키텍처 도식 … 설명이 너무 부족한듯해」 는 넘김 줄 「아키텍처 그림의 크기와 설명」 으로만 있고 원문은 없다
- 확인 RC55 — 확인 — claude --help 2.1.357 #--bare · --safe-mode · --setting-sources · --plugin-dir — --bare 는 auto-memory 와 CLAUDE.md 자동 읽기를 건너뛰지만 API 키 인증만 받는다. --safe-mode 는 설치한 플러그인까지 끈다. 메모리만 끄는 길은 RC78 에서 돌려 봤다
- 확인 RC56 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md — E1 설계 시작 때의 묶음은 커밋 68f5849df(12-07 22:56)에서 꺼낼 수 있고 그 커밋은 origin/main 에 있다. 실제 첫 메시지는 기계의 relay/E1/design-dialog.md 에 남아 있다. qg E5 는 첫 글(12-21)과 그 뒤 바뀌지 않은 묶음(4d056d5d6)이 함께 남아 두 번째 재료가 된다 — 다만 그 첫 글에서 사용자가 지적한 것이 있는지는 보지 않았다
- 확인 RC57 — 확인 — plugins/spec-distill/scripts/conductor_state.py#SECTIONS — 「쌓인 기록」 의 칸은 에픽 · 절 · 글 셋뿐이라 말한 때 · 출처 · 사용자의 말인지를 적는 칸이 없다

- 확인 RC78 — 확인 — claude -p 2.1.357 #CLAUDE_CODE_DISABLE_AUTO_MEMORY — 이 워크트리에서 haiku 로 돌린 결과: 그냥 돌리면 MEMORY.md 색인이 실리고(약 100항목), `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` 이면 0항목이다. 두 경우 모두 구독 로그인으로 돌았고 CLAUDE.md 와 spec-distill skill 이 실렸다. 모델이 스스로 답한 값이고 E1 전체를 다시 돌려 보지는 않았다

## R8

### 지금 이해
포화 판정 2 는 아직이다. 빈 곳 다섯 가운데 둘(OQ15 · OQ10, OQ16 · OQ9)이 판정 1 의 빈 곳과 결정 집합 · 장치가 같다 — 반복이라 사용자에게 묻는다.
판정자와 본체의 표시 차이: 조사 8 · 9 · 10 에서 본체는 연 것이 없다고 적었고 판정자는 새 물음을 적었다(번호 없는 줄의 배정 규칙 · 모델 글이 섞인 줄의 표시 · 옛 글까지 고칠지 · 쌓인 기록의 칸). 옛 글까지 고칠지는 OQ18 로 올렸고, 나머지는 OQ13 · OQ14 안에서 다룬다.
조사 호출 6/60 · 이 라운드 본체 직접 0

### 다음 결정
조사를 더 할지 · 추천: 여기서 마친다

### 질문
남은 빈 곳을 조사할지, 여기서 마치고 설계로 넘길지
- 「여기서 마치고 설계로 넘긴다 (추천)」(포화로 보고 종료) · 「한 번 더 조사한다」 · 「컨텍스트 쌓기를 끝낸다」(컨텍스트 쌓기 종료)

### 답
→ S16

## R9

### 지금 이해
신호: 덩어리 4(S4 · S5 · S7 · S13 · OQ14 / S6 / OQ13 / S11 · OQ15 · OQ18) · 파일 영역 2(plugins/spec-distill ← RC58–RC68 · RC74 / docs/superpowers/roadmaps ← RC53 · RC54) · 원문 갈래 1(S1). 권고: 하나로 충분하다.
조사 호출 6/60 · 이 라운드 본체 직접 0

### 다음 결정
설계 하나로 할지 나눌지 · 추천: 설계 하나로

### 질문
설계 하나로 할지, 에픽 여러 개로 나눌지
- 「설계 하나로 (추천)」 · 「나눈다」

### 답
→ S17

### 조사 11 — orchestrator · R10 · 묶음 9

- 확인 RC79 — 확인 — plugins/spec-distill/references/conducting-step-6.md#### 6. 머지 뒤 — 「다음 로드맵 수정 PR 본문 `## 지휘 기록` 절에 싣는다」 · 「PR 본문에 실은 줄은 `ledger drop` 로 뺀다」. 파일로 옮기는 conductor_ledger.py 의 c_flush 는 절이 「지휘 기록」 인 줄만 옮긴다
- 확인 RC80 — 확인 — plugins/spec-distill/references/conductor-state-branch.md### 대기 줄 — 대기 줄 명령이 상태 브랜치의 pending.md 를 다룬다. repo_defaults.py 의 기본값은 켬이고, gh repo view 로 본 공개 범위는 PUBLIC 이다
- 확인 RC81 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#경로 예약 — E5 의 예약에 roadmap_render.py · team_write.py 가 있고 상태는 「대기 · 의존 미완료: E4」 다. PR 507 본문은 「두 계획 가운데 첫째다」 라고 적는다

## R10

### 지금 이해
문서 리뷰가 방향에 관한 지적 일곱을 냈다. 근거는 본체가 레포에서 확인했다.
조사 호출 6/60 · 이 라운드 본체 직접 1

### 다음 결정
지적 일곱(올릴 자리 · 원격 공개 · 남기는 때 · 설계 도중 · 먼저 시작할 때 · 멈출 조건 · 시작 조건) · 추천: 모두 고친다

### 질문
지적마다 질문 하나. 선택지는 리뷰어가 낸 길 · 「그대로 둔다」 · 「나중에 정한다」

### 답
→ S18 · S19 · S20 · S21 · S22 · S23 · S24

## R11

### 지금 이해
둘째 리뷰가 앞의 두 결정(읽은 뒤에 뺀다 · 도중에도 대조한다)이 부딪힌다고 짚었다. 목록에서 빼는 명령은 지운 줄을 남기지 않는다.
조사 호출 6/60 · 이 라운드 본체 직접 0

### 다음 결정
목록에서 빼는 때 · 마지막 절의 시작 조건 · 추천: 둘 다 고친다

### 질문
지적마다 질문 하나. 선택지는 리뷰어가 낸 길 · 「그대로 둔다」 · 「나중에 정한다」

### 답
→ S25 · S26

### 조사 12 — orchestrator · R12 · 묶음 10

- 확인 RC82 — 확인 — .claude/spec-distill/conductor/2026-12-07-qg-rethink-brief/position.md#걸음 3 · 설계 대화 중 — 28행 「E5 는 사용자가 다시 말할 때까지 설계문서 · worktree · 재분해를 하지 않는다」. 지휘 폴더에서 design-dialog.md 를 찾으면 11개 중 qg E5 하나뿐이고, 로드맵 폴더에서 pstack 은 0건이다

## R12

### 지금 이해
셋째 리뷰가 qg 다시 짜기 E5 는 이미 설계 대화를 시작했다가 멈췄다고 짚었고, 본체가 지휘 기록에서 확인했다. 앞의 11개는 설계문서 유무만 보고 셌다.
조사 호출 6/60 · 이 라운드 본체 직접 1

### 다음 결정
qg E5 채우기 · 설계 중인 에픽의 말을 빼는 때 · 추가 리뷰 · 추천: 다시 열 때 채운다 · 마지막 대조 뒤에만 · 열지 않음

### 질문
지적마다 질문 하나와 추가 라운드 질문 하나

### 답
→ S27 · S28 · 추가 라운드는 「열지 않음 (추천)」

## audit §2 대기 줄
- 포화 판정 1: 아직 — 빈 곳 6개
- 포화 판정 2: 아직 — 빈 곳 5개
- 포화 판정 2: 사용자 판단 포화(@S16) — 반복 빈 곳

## 위험 줄 대기
- 위험 — 숨은 가정: 링크가 빠진 것이 원인이라고 보았다. E1 은 자료를 채운 뒤에도 되물었다 — 「자료에 없음」 과 「있는데 안 씀」 을 따로 세지 않으면 엉뚱한 쪽을 고친다 — RC27 · RC28 · «many-instructions»
- 위험 — 숨은 가정: 지휘자가 모으고 스스로 확인하면 빠진 것이 드러난다고 보았다. 목록에 없는 것은 확인할 때도 안 보이고, 에픽 설명이 그 목록을 쓰면 빠짐이 사실처럼 보인다 — «absence-bench»
- 위험 — 숨은 가정: 사용자 원문만 옮기면 뜻이 통한다고 보았다. 선택으로 받은 말은 라벨뿐이라 질문이 붙지 않으면 바꿔 읽는다 — RC30 · RC31
- 위험 — 숨은 가정: 남기기만 하면 다음 설계가 읽는다고 보았다. 로드맵 수정은 PR 과 머지를 거치고 옛 형식 넘김 줄은 묶음만 첨부한다 — RC25 · RC26
- 위험 — 실패 양식: 다시 묻지 않으려다 물어야 할 것까지 이미 답한 것으로 친다. 되묻기는 눈에 띄지만 잘못된 확신은 설계문서까지 조용히 간다 — RC32
- 위험 — 실패 양식: 첫 메시지가 상태 보고가 된다. 범위 차이 · 바뀐 말 · 남긴 곳 알림이 겹치고 지금 지시와도 부딪힌다 — RC32
- 위험 — 실패 양식: 전후 비교가 나아졌다고 잘못 말한다. 지금 판의 묶음 · 사용자 메모리 · 한 번씩만 돌리기 · 같은 사례로 다듬고 재기가 결과를 흐린다 — RC33 · «agentic-eval-noise»
- 위험 — 실패 양식: 손으로 채운 말이 재분해 한 번에 사라진다 — RC3 · RC27
- 위험 — 실패 양식: 두 형식에 한 문장을 쓰면 한쪽에서 틀린다. 남기는 자리가 다르고 옛 형식 수리는 수명이 짧다 — RC15 · RC34
- 위험 — 실패 양식: 같은 뜻의 지시를 하나 더 붙이면 있는 지시와 함께 묻힌다 — RC8 · RC28

## 반대 논거 기록 대기
#### ST1 — 하신 말의 목록을 지휘자가 스스로 뽑는 방향(S7)

- dispatch 입력: goal S1(원문) · 제약 S2–S9 와 의도 맞추기 답 · trigger 는 landscape 모순(«absence-bench» · «spec-path» · «claude-quote-first»)
- 전제 목록
P1 (goal 원문): 실패는 에픽 설계(brainstorming)에 들어갈 때 두드러진다.
P2 (orchestrator 도출): 실패는 두 갈래다 — 자료에 없어서 못 쓴 것과, 자료에 있고 읽었는데 안 쓴 것.
P3 (S7): 말마다 원문을 뽑고 쓴 자리를 적게 하면, 읽고도 안 쓰는 일이 준다.
P4 (orchestrator 도출): 지휘자가 스스로 뽑아도 빠지는 말이 받아들일 만큼 적다.
P5 (S3): 지난 사례로 다시 해 보면 이 방법이 충분한지 드러난다.
- builder 출력 verbatim: 「조사 7 — steelman_builder」 블록 그대로 옮긴다
- 게이트-전 확인
  - 웹 근거 9: 부착 7 모두 확인. «single-extraction-recall» 의 81.4% 만 재현율로 확인하지 못했다(65.6% 는 확인)
  - 리포 주장 9: RC41–RC49 모두 확인, 부착 7
  - 전제 충돌 0건 — 재검토 사유 없음. 근거 18 중 부착 14 · 리포 주장 9 중 확인 9
- 사용자 선택: S13 — 보완(refined). 버림: 무엇이 목록에 드는지를 지휘자가 정하는 것 · 번호 하나로 원문 약 150줄을 한꺼번에 닫는 것 · 스스로 다시 확인하라는 문장

