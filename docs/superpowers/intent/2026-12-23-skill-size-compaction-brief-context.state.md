---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-23-skill-size-compaction-intent.md
session_id: 33788a47-be7e-45da-996d-727422d3e3f1
phase: 1
coverage:
  floor:
    root_problem: {status: closed, evidence: "@S1 · S20", reopened: 0, reopen_log: []}
    landscape: {status: closed, evidence: "@S22", reopened: 0, reopen_log: []}
    skepticism: {status: closed, evidence: "@S13", reopened: 0, reopen_log: []}
    blind_spot: {status: closed, evidence: "@S16", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "@S23", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "레포 주장이 처음 나왔다", status: closed, evidence: "@S12 · S14", reopened: 0, reopen_log: []}
    - {name: 압축을 넘는 실행 상태, rationale: "글이 남아도 대화에만 있는 값이 사라지면 못 잇는다 (RC5 · RC6)", status: closed, evidence: "@S24 · S18", reopened: 2, reopen_log: [{round: 6, reason: "재개한 세션의 압축에서 본문이 모두 빠진다", conflicts_with: S9}, {round: 8, reason: "리뷰어 agent 가 리뷰 단계에서 검사받는 레포의 코드를 돌린다", conflicts_with: S10}]}
    - {name: 옮긴 뒤 동작이 같다는 증명과 완료 확인, rationale: "동작 유지를 약속했고 테스트가 SKILL.md 의 펜스를 뽑아 돌린다 (RC12)", status: closed, evidence: "@S11 · S16", reopened: 0, reopen_log: []}
    - {name: skill 사이 넘어감, rationale: "사용자가 S8 로 물었다", status: closed, evidence: "@S12", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 2, steelman_builder: 1, repo_researcher: 3, open_researcher: 2}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage-mapper, round: 1, batch: 1, changed: [OQ1, OQ2, OQ3, OQ4], opened: [OQ5], summary: "크기 강제를 원치 않는다는 앞선 사용자 지시 · qg 는 대화에만 있는 값 때문에 글만으로 못 잇는다 · 다른 로드맵의 경로 예약"}
    - {n: 2, device: open-researcher, round: 1, batch: 1, changed: [OQ1, OQ3], opened: [], summary: "공식 문서 — 읽은 파일은 경로만 최대 다섯 · 다시 부르면 전체 본문이 돌아온다 · SessionStart compact 훅이 글을 넣을 수 있다"}
    - {n: 3, device: open-researcher, round: 1, batch: 1, changed: [OQ1, OQ2], opened: [], summary: "superpowers 가 같은 문제를 단계별 파일과 20,000바이트 테스트로 고쳤다 · 한도 20,000/60,000자는 같은 판에서도 바뀐다"}
    - {n: 4, device: orchestrator, round: 1, batch: 2, changed: [OQ1, OQ2, OQ3], opened: [], summary: "압축 뒤 skill 본문은 글자 수로 잘린다(지금 60,000자) · 읽은 파일은 이름만 남는다"}
    - {n: 5, device: orchestrator, round: 2, batch: 3, changed: [OQ1], opened: [], summary: "pstack 은 작은 본문과 플레이북 파일 · matt pocock 은 갈래와 따로 불림을 기준으로 나눈다. 둘 다 잘린 본문을 되찾는 장치는 없다"}
    - {n: 6, device: blind-spot-prober, round: 3, batch: 4, changed: [OQ3, OQ4], opened: [OQ8], summary: "20,000자 안이어도 본문이 통째로 안 붙을 수 있다 · qg 기록은 검사받는 코드가 고칠 수 있다 · 고치기 전 대조가 없으면 완료 확인이 아무것도 말하지 않는다"}
    - {n: 7, device: repo-researcher, round: 3, batch: 4, changed: [OQ3], opened: [], summary: "skill 여덟의 진행 기록 표 — context-build 마무리는 다시 부르면 거부 · 리뷰 엔진은 늘 새 라운드를 연다 · intent-sync 넘김 목록은 끝까지 대화에만"}
    - {n: 8, device: orchestrator, round: 3, batch: 5, changed: [OQ7], opened: [], summary: "나눈 일 다섯은 모두 지휘자까지, 하나짜리 여섯은 모두 지휘자 없이 갔다 · 압축 뒤 지휘 구간 126 중 116 이 지시서를 다시 읽었다"}
    - {n: 9, device: steelman-builder, round: 4, batch: 6, changed: [OQ4], opened: [OQ9], summary: "여덟을 똑같이 단계 파일로 나누지 말고, 작은 넷은 한 번 쓰거나 드물게 타는 글만 옮긴다 · 크기는 실린 글로 잰다 · 큰 넷은 하나씩 확인하며 간다"}
    - {n: 10, device: orchestrator, round: 5, batch: 7, changed: [OQ4], opened: [OQ10], summary: "겹치는 브랜치가 하나 늘었다(feature/leader-model-cap — 다섯 skill 의 모델 지정 줄) · #497 이 열렸다 · qg 다시 짜기 E5 는 여전히 브랜치가 없다"}
    - {n: 11, device: orchestrator, round: 6, batch: 8, changed: [OQ3], opened: [OQ11, OQ12], summary: "재개한 세션에서 압축하면 크기와 무관하게 skill 이 하나도 안 붙는다(2.1.356 · 3/3) · compact 훅의 글은 그때도 보인다 · Read 는 한 번에 25,000토큰까지"}
    - {n: 12, device: orchestrator, round: 6, batch: 9, changed: [OQ12], opened: [OQ13], summary: "skill-creator 의 나누기 안내를 읽고 큰 skill 셋의 절 크기를 쟀다 · 업무 단위 셋은 하나만으로 20,000자를 넘는다"}
    - {n: 13, device: orchestrator, round: 8, batch: 10, changed: [OQ15, OQ17], opened: [], summary: "재개 뒤 압축에서 본문이 모두 빠지는 것이 세 모델과 대화형에서도 같다 · 훅이 가리킨 파일을 여섯 번 모두 읽었다 · 재개해도 session_id 가 같다 · 되풀이 확인 줄을 빼면 세 단위 중 둘은 20,000자 안이다"}
    - {n: 14, device: repo-researcher, round: 8, batch: 11, changed: [OQ16, OQ15], opened: [], summary: "리뷰까지의 결과는 이미 파일에 있다 · 코드가 처음 도는 자리는 테스트 배정이다 · 지금 단계와 코드가 돌았다는 표시는 없다 · 시작 절차가 이어 쓸 결과를 먼저 지운다"}
    - {n: 15, device: repo-researcher, round: 8, batch: 11, changed: [OQ14, OQ15], opened: [], summary: "여덟 skill 과 큰 참고 파일 넷의 업무 단위 지도 · 옛 5,000토큰 전제와 줄 수 합을 묶는 테스트가 있다 · 세션 id 를 남기는 진행 파일이 있는 skill 과 없는 skill 이 갈린다"}
    - {n: 16, device: orchestrator, round: 8, batch: 12, changed: [OQ14, OQ15, OQ16, OQ5], opened: [OQ18], summary: "리뷰어가 리뷰 도중 레포 코드를 돌린다 — 리뷰 결과가 코드 실행 전 값이라는 전제가 틀렸다 · 저절로 일어난 압축에서도 재개 뒤엔 본문이 없고 훅은 닿는다 · 하위 agent 압축에도 훅이 돈다(agent_id 로 가른다) · 작은 창에서는 20,000자로 잘린다 · 업무 단위는 모두 20,000자 안이다"}
    - {n: 17, device: blind-spot-prober, round: 8, batch: 13, changed: [OQ16, OQ18], opened: [], summary: "표시가 없을 때 믿으면 거짓 통과가 생긴다 · 커밋과 작업 트리를 함께 적고 견줘야 한다 · 이어 갈지는 시작 절차가 지우기 전에 정한다 · 다시 돌면 앞 실행의 지적이 말없이 사라진다"}
  saturation_log:
    - k: 1
      round: 7
      verdict: not_saturated
      basis: "최근 두 묶음(8 · 9)이 모두 결정을 바꾸거나 열었다. OQ14 · OQ15 · OQ16 에 바로 답하는 조사가 아직 없다"
      gaps:
        - {kind: explore, device: orchestrator, may_change: [OQ15, OQ11, OQ3], look_at: "압축 훅 입력에 실제로 오는 칸과 재개 때 session_id"}
        - {kind: explore, device: repo-researcher, may_change: [OQ16, OQ5], look_at: "quality-pipeline 결과 줄이 만들어지는 때와 자리"}
        - {kind: explore, device: repo-researcher, may_change: [OQ14, OQ13, OQ17], look_at: "여덟 SKILL.md 와 큰 reference 의 업무 단위 지도"}
        - {kind: confirm, device: orchestrator, may_change: [OQ11, OQ15, OQ8], look_at: "RC49 를 실제 모델 · 대화형 · 저절로 일어난 압축에서 다시"}
        - {kind: confirm, device: orchestrator, may_change: [OQ17, OQ14], look_at: "RC52 의 세 단위를 드문 갈래와 되풀이를 빼고 다시 잰 크기"}
      user_choice: null
    - k: 2
      round: 8
      verdict: not_saturated
      basis: "최근 두 묶음(10 · 11)이 모두 결정을 바꿨다. OQ14 · OQ15 · OQ16 이 열려 있고 확인하지 못한 자리가 남았다"
      gaps:
        - {kind: explore, device: orchestrator, may_change: [OQ15], look_at: "세션 기록으로 진행 중인 skill 을 가려낼 수 있는지"}
        - {kind: explore, device: repo-researcher, may_change: [OQ16], look_at: "리뷰 단계에서 검사받는 코드가 이미 돌 수 있는지"}
        - {kind: explore, device: blind-spot-prober, may_change: [OQ16], look_at: "qg 기록 파일의 꼴 후보와 실패"}
        - {kind: confirm, device: orchestrator, may_change: [OQ14], look_at: "업무 단위 크기를 치환한 글로 다시 재기"}
        - {kind: confirm, device: orchestrator, may_change: [OQ15], look_at: "하위 agent · 저절로 일어난 압축 · 훅 둘일 때 압축 훅의 동작"}
      user_choice: S25
  open_decisions:
    - {id: OQ1, text: "무엇으로 나누나 — reference · 내부 skill · 스크립트 · 하위 agent (압축 뒤 각각 무엇이 남는지에 달림)", dimension: landscape, status: resolved, resolved_by: S5}
    - {id: OQ2, text: "크기 기준의 숫자와 재는 방법, 검사로 막을지 안내만 할지", dimension: root_problem, status: resolved, resolved_by: S2}
    - {id: OQ3, text: "압축 뒤 하던 자리와 읽을 글을 다시 찾는 방법", dimension: blind_spot, status: resolved, resolved_by: S9}
    - {id: OQ4, text: "작업을 몇 덩어리로 나누고 같은 파일을 고치는 다른 브랜치와 어떤 순서로 가나", dimension: open_questions, status: resolved, resolved_by: S34}
    - {id: OQ5, text: "quality-pipeline 이 압축을 넘어 이어 가도록 대화에만 있는 결과 줄을 파일로 남길지", dimension: 압축을 넘는 실행 상태, status: resolved, resolved_by: S10}
    - {id: OQ6, text: "다 됐다는 확인에 실제 압축을 일으켜 보는 것을 넣을지", dimension: 옮긴 뒤 동작이 같다는 증명과 완료 확인, status: resolved, resolved_by: S7}
    - {id: OQ7, text: "skill 사이 넘어감과 나누기 → 로드맵 → 지휘 단계가 실제로 이어지는지, 끊기거나 건너뛰면 이번 일에서 무엇을 할지", dimension: skill 사이 넘어감, status: resolved, resolved_by: S12}
    - {id: OQ8, text: "완료 확인의 조건 — 고치기 전 대조 · 단계 한가운데 압축 · 본문이 안 붙은 경우를 넣을지", dimension: 옮긴 뒤 동작이 같다는 증명과 완료 확인, status: resolved, resolved_by: S11}
    - {id: OQ9, text: "여덟을 같은 방식으로 단계 파일로 나눌지, 작은 넷은 드물게 쓰는 글만 옮길지", dimension: skepticism, status: resolved, resolved_by: S13}
    - {id: OQ10, text: "quality-pipeline 나누기와 qg 다시 짜기 E5 가운데 무엇이 먼저인가", dimension: open_questions, status: resolved, resolved_by: S15}
    - {id: OQ11, text: "재개한 세션의 압축에서는 본문이 모두 빠지는데, 글로만 되찾기(S9)를 그대로 둘지", dimension: 압축을 넘는 실행 상태, status: resolved, resolved_by: S18}
    - {id: OQ12, text: "단계 파일과 참고 파일의 크기 기준", dimension: root_problem, status: resolved, resolved_by: S19}
    - {id: OQ13, text: "글을 나누는 경계를 무엇으로 잡나", dimension: root_problem, status: resolved, resolved_by: S20}
    - {id: OQ14, text: "skill 마다 업무 단위를 어디서 가르고 어떤 파일로 두나", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ15, text: "압축 훅이 이 세션의 끝나지 않은 진행 파일을 무엇으로 찾나", dimension: 압축을 넘는 실행 상태, status: open, resolved_by: null}
    - {id: OQ16, text: "quality-pipeline 의 단계 결과를 어느 파일에 어떤 꼴로 남기나", dimension: 압축을 넘는 실행 상태, status: open, resolved_by: null}
    - {id: OQ17, text: "업무 단위 하나가 20,000자를 넘을 때 어떻게 하나", dimension: root_problem, status: resolved, resolved_by: S21}
    - {id: OQ18, text: "리뷰어도 검사받는 코드를 돌린다 — quality-pipeline 이 압축 뒤 기록을 어디까지 믿나(S10 재결정)", dimension: 압축을 넘는 실행 상태, status: resolved, resolved_by: S36}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "크기 기준 — 본문 20,000자 안 — 어느 한도가 걸려도 본문이 통째로 남는다. 여덟 skill을 고쳐야 한다"
  - id: S3
    source: chosen
    round: 1
    text: "지키는 방법 — 안내만 — CLAUDE.md 원칙 한 줄과 플러그인 저술 가이드에 적는다. 넘어도 자동으로 드러나지는 않는다"
  - id: S4
    source: verbatim
    round: 1
    text: "맷폭콕과 pstack쪽도 봐봐"
  - id: S5
    source: chosen
    round: 2
    text: "나누는 방식 — 단계 파일 + 필요할 때만 skill — 모든 실행이 쓰는 글은 본문에, 단계나 갈래의 글은 파일에 둔다. 따로 불릴 일만 별도 skill로 뗀다"
  - id: S6
    source: chosen
    round: 2
    text: "qg 도중 압축 — 이어 간다 — 끝난 단계의 결과를 잃지 않고 다음 단계부터 간다. 결과를 남기는 동작이 새로 생기고, 검사받는 코드가 그 기록을 고치지 못하게 설계해야 한다"
  - id: S7
    source: chosen
    round: 2
    text: "완료 확인 — 여덟 모두 실제 압축 — 고친 skill을 모두 같은 방법으로 확인한다. 시간과 모델 비용이 더 든다"
  - id: S8
    source: verbatim
    round: 2
    text: "그리고 지휘로 잘 넘어가는지도 궁금해 스킬이 잘 서로 넘어가고 단계적으로 로드맵 만들어야하는거 잘되는지 아님 건너띄어지는지"
  - id: S9
    source: chosen
    round: 3
    text: "자리 되찾기 — 글로만 — 본문 맨 앞에 압축 뒤 할 일을 적고, 진행 파일에 지금 단계와 다시 부를 명령을 남긴다. 장치가 늘지 않지만, 본문이 통째로 빠지면 모델이 진행 파일을 스스로 찾아야 한다"
  - id: S10
    source: chosen
    round: 3
    text: "qg 기록 — 코드가 돌기 전까지만 — 리뷰까지의 결과는 파일에서 잇는다. 검사받는 코드가 돈 뒤에 압축되면 처음부터 다시 돈다. 판정은 안전하지만 뒤쪽에서 압축되면 시간이 더 든다"
  - id: S11
    source: chosen
    round: 3
    text: "확인 조건 — 대조와 어려운 경우 둘 — 고치기 전 판도 같은 방법으로 돌려 견주고, 단계 한가운데의 압축과 본문이 빠진 경우도 본다. 확인 횟수가 몇 배로 는다"
  - id: S12
    source: chosen
    round: 3
    text: "끊기는 곳 — 이번에 고친다 — 압축 뒤에도 끝까지 간다는 목적에 바로 닿는다. 글만 옮기는 것이 아니라 스크립트 동작도 바뀌므로 일이 커진다"
  - id: S13
    source: chosen
    round: 4
    text: "나누는 범위 — 보완 — 큰 넷만 단계 파일로 나누고, 작은 넷은 드물게 쓰는 글만 옮긴다. 여덟을 한꺼번에 고치지 않고 하나씩 압축 확인을 거친다. skill마다 옮길 글을 따로 판단해야 한다"
  - id: S14
    source: chosen
    round: 5
    text: "시작 순서 — 작은 셋 먼저 — 원칙 문구와 작은 셋을 지금 시작하고, 큰 것은 겹치는 브랜치가 머지된 뒤 하나씩 고친다. 실제로 잘리는 skill이 늦게 고쳐진다"
  - id: S15
    source: chosen
    round: 5
    text: "qg 순서 — 나누기 먼저 — 지금 압축되면 절반 가까이 잃는 문제를 먼저 막는다. E5는 단계 파일 하나를 지우는 일이 되어 쉬워지지만, 곧 지울 글을 옮기게 될 수 있다"
  - id: S16
    source: chosen
    round: 5
    text: "다룰 위험 — 테스트 겨냥 넓히기 · 설치본에서 읽기 · 큰 참고 파일도 나누기 · 합칠 때 규칙 지키기"
  - id: S17
    source: chosen
    round: 5
    text: "두 결정 — 둘 다 그대로 — 원칙 한 줄은 CLAUDE.md에 두고, 걷어낼 절차는 따로 정한다. 이번에는 전체 글이 크게 줄지 않는다"
  - id: S18
    source: chosen
    round: 6
    text: "되찾기 다시 — 훅 더하기 — 글은 그대로 두고, 압축 직후 진행 중인 skill과 진행 파일 위치를 알리는 짧은 훅을 더한다. 관리할 장치가 하나 늘고, 진행 중인 일이 없을 때는 조용해야 한다"
  - id: S19
    source: chosen
    round: 6
    text: "참고 파일 크기 — 본문과 같은 20,000자 — 기준이 하나다. 세 파일을 나눠야 하고 모두 다른 로드맵이 예약해 둔 파일이다"
  - id: S20
    source: verbatim
    round: 6
    text: "1, 스킬 크리에이터 스킬도 보고 업무 단위로 맥락이 잘되게 하는게 맞지 않나"
  - id: S21
    source: chosen
    round: 7
    text: "큰 업무 단위 — 더 작은 일로 가르기 — 업무 단위를 먼저 보고, 20,000자를 넘으면 그 안의 더 작은 일로 다시 나눈다. 읽을 파일이 늘고 파일 사이를 잇는 글이 필요하다"
  - id: S22
    source: chosen
    round: 7
    text: "바깥 방식 — 본문과 단계 파일 · 갈래 기준 · 큰 파일에 차례 · 전후 견주기"
  - id: S23
    source: chosen
    round: 7
    text: "설계로 넘길 것 — 이대로 넘기기 — 업무를 가르는 자리 · 훅이 진행 중인 skill을 알아내는 법 · quality-pipeline 단계 결과의 자리와 꼴을 열린 채로 설계에 넘긴다"
  - id: S24
    source: chosen
    round: 8
    text: "qg 이어 가기 — 차등 테스트 전까지 — 커밋과 작업 트리가 그대로일 때만 끝난 리뷰 결과를 이어 쓰고, 테스트가 시작된 뒤 압축되면 처음부터 돈다. 리뷰어가 돌린 코드가 기록을 고쳤을 가능성은 남는다"
  - id: S25
    source: chosen
    round: 8
    text: "조사 마무리 — 여기서 마치기 — 지금까지의 결과로 문서를 쓴다. 「충분하다」는 판정 없이 사용자가 끝냈다고 문서에 남긴다"
  - id: S26
    source: chosen
    round: 8
    text: "분해 판단 — 나눈다 — 확정 뒤 로드맵 잡기로 — 결과 문서를 확정한 뒤 에픽으로 나눈 로드맵을 만든다. 작은 것부터 따로 머지하고 겹치는 브랜치를 덩어리마다 기다릴 수 있지만, 에픽마다 설계와 승인을 거쳐 손이 더 간다"
  - id: S27
    source: chosen
    round: 9
    text: "시작 순서 — 고친다 — 걷어 내기 뒤에 나누기 — 작은 셋도 겹치는 브랜치가 머지된 뒤 하나씩 고치고, 지금은 원칙 문구만 시작한다. 같은 글을 두 번 고치지 않지만 나누기가 그만큼 늦어진다"
  - id: S28
    source: chosen
    round: 9
    text: "원칙 자리 — 고친다 — 지금 CLAUDE.md에 — 지금 넣고, E6이 이 줄도 함께 옮긴다고 문서에 적고 그쪽에 알린다. 원칙이 바로 쓰이지만 곧 자리가 한 번 바뀐다"
  - id: S29
    source: chosen
    round: 9
    text: "훅의 말 — 고친다 — 진행 파일만 알리기 — 이 세션의 끝나지 않은 진행 파일의 경로와 종류만 알리고, 무엇을 이을지는 모델이 읽고 정한다. 여럿이면 모두 보이고 가리지 못했다고 적는다"
  - id: S30
    source: chosen
    round: 9
    text: "qg 비교 기준 — 고친다 — 비교 기준도 확인 — 커밋, 작업 트리, 리뷰 범위, 비교 기준이 모두 그대로일 때만 이어 쓴다. 하나라도 다르거나 확인할 수 없으면 처음부터 돌아 시간이 더 들 수 있다"
  - id: S31
    source: chosen
    round: 9
    text: "훅 순서 — 고친다 — skill 나누기보다 먼저 — 원칙 문구와 함께 먼저 만든다. 이미 진행 파일이 있는 skill은 나누기 전부터 도움을 받는다. 나눈 뒤에 훅을 조금 더 고쳐야 할 수 있다"
  - id: S32
    source: chosen
    round: 9
    text: "project-init — 고친다 — 이 경우만 빼기 — project-init은 본문이 빠진 경우의 되찾기와 확인에서 뺀다. 그때는 사용자가 다시 부르면 처음부터 돌고, 앞서 한 답을 다시 해야 할 수 있다"
  - id: S33
    source: chosen
    round: 10
    text: "훅을 둘 곳 — 고친다 — 두 플러그인에 — 「훅을 두지 않는다」는 앞 결정을 이 훅 하나에만 바꾸고 테스트 셋을 함께 고친다. 진행 파일만 알리고 없으면 조용해 기각 이유를 피한다. 없앴던 훅을 다시 관리하게 된다"
  - id: S34
    source: chosen
    round: 10
    text: "기다릴 범위 — 고친다 — 그 skill의 에픽까지만 — E9~E11 가운데 그 skill을 고치는 에픽이 머지되면 바로 나눈다. E6은 나뉜 파일 위에서 하도록 그쪽에 알린다. E6은 고칠 파일이 늘고 두 로드맵이 순서를 맞춰야 한다"
  - id: S35
    source: chosen
    round: 10
    text: "작아진 skill — 고친다 — 다시 재서 정하기 — 머지 뒤 다시 재고, 기준 안이면 크기 때문에 나누지는 않는다. 되찾기 수리와 실제 압축 확인은 여덟 모두 그대로 한다. 기준에 겨우 맞는 skill은 조금만 늘어도 다시 넘을 수 있다"
  - id: S36
    source: chosen
    round: 10
    text: "qg 요구사항 — 고친다 — 요구사항도 확인 — 앞서 정한 네 조건에 리뷰어가 받은 요구사항을 더해, 모두 그대로일 때만 이어 쓴다. PR 본문의 오타만 고쳐도 처음부터 다시 돌 수 있다"
  - id: S37
    source: chosen
    round: 11
    text: "qg 담당자 — 고친다 — 다시 부르기 허용 — 압축 뒤 이어 가기 위한 호출만 예외로 두고, 이어 쓸지는 일반 실행과 같은 조건으로 정한다. 담당자에게 보내는 글과 압축 확인에도 이 경우를 넣는다. 다른 로드맵이 예약한 qg-review.md를 고쳐야 한다"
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
각 스킬의 크기가 너무 큼 적절하게 나눠줘야할거같음, auto compact 도 고려해야함 이거 원칙임
~~~

## 문답

### 라운드 1
- Q1 물은 것: 크기를 줄이는 첫째 목적이 「긴 작업 도중 자동 압축이 일어나도 skill 이 남은 절차를 잃지 않고 끝까지 간다」 가 맞는가(다른 후보: 토큰 비용 줄이기 · 사람이 읽고 고치기 쉽게 하기). 압축 뒤 절차를 빠뜨린 것을 실제로 봤다면 어느 skill 이었는가
  - 추천: 맞다. 비용과 읽기 쉬움은 따라오는 이득으로 본다 · 근거: 사용자의 말 · 내줌: 전체 글의 양은 크게 줄지 않을 수 있고, 나눈 글을 다시 읽는 비용이 생긴다
  - 답: [추천 수락]
- Q2 물은 것: 이번 수리의 기준으로만 쓰지 않고, 앞으로 만들거나 고치는 모든 devbrew skill 이 따를 원칙으로 CLAUDE.md 「원칙」 에 올릴까
  - 추천: 올린다. CLAUDE.md 에는 한 줄만 두고 지키는 법은 docs/plugin-authoring.md 에 적는다 · 근거: 사용자의 말(올릴 자리는 모델 짐작) · 내줌: 앞으로 skill 을 고칠 때마다 지킬 것이 하나 늘어난다
  - 답: [추천 수락]
- Q3 물은 것: SKILL.md 만이 아니라 실행 중에 모델이 읽는 reference 까지, 큰 넷만이 아니라 세 플러그인의 skill 전부를 대상으로 할까
  - 추천: 둘 다 대상으로 한다. 이미 기준에 맞는 것은 건드리지 않고 큰 넷부터 한다 · 근거: 읽은 사실 · 내줌: PR 하나로 끝나지 않는 큰 일이 되고 테스트도 많이 고친다
  - 답: [추천 수락]
- Q4 물은 것: 명령 이름 · 묻는 질문 · 단계 순서 · 판정 기준은 그대로 두고 글의 자리와 구조만 바꿀까, 이참에 필요 없는 절차도 걷어낼까
  - 추천: 동작은 그대로 둔다. 겹치는 설명은 합치고, 걷어낼 만한 절차는 목록으로만 남겨 따로 정한다 · 근거: 사용자의 말(걷어내기를 따로 두는 것은 모델 짐작) · 내줌: 절차 자체가 많아서 생긴 덩치는 이번에 줄지 않는다
  - 답: [추천 수락]

받은 답:
~~~
전부 yes
~~~

## 뒤 단계로 넘김
- 나누는 방법: reference · 내부 skill · 스크립트 · 하위 agent 중 무엇으로 나눌지(압축 뒤 각각 무엇이 남는지 조사한 뒤)
- 크기 기준의 숫자와 재는 방법, 검사로 막을지 안내만 할지
- 압축 뒤 하던 자리와 읽을 글을 다시 찾는 방법
- 작업을 몇 덩어리로 나눌지, 같은 파일을 고치는 다른 브랜치와의 순서

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 읽은 사실: SKILL.md 크기 어림값(tools/plain-language/token_boundary.py 의 중앙 근사, 실제 tokenizer 아님) — quality-pipeline 44,706 · spec-review 29,977 · reviewing-brief 22,409 · context-build 17,719 · artifact-critique 10,645 · intent-sync 9,944 · roadmap-draft 9,746 · project-init 8,831 · epic-conductor 4,597 · roadmap-status 1,569 토큰.
- 읽은 사실: 앞 5,000토큰이 끝나는 줄 — quality-pipeline 168/1,676 · spec-review 212/940 · reviewing-brief 193/767 · context-build 187/661. 코드 펜스 안의 몫은 차례로 33% · 50% · 51% · 22%.
- 읽은 사실: 같은 근사로 reference 48개 중 10개가 5,000토큰을 넘는다. 큰 것은 spec-distill 의 team-files.md 41,752 · finishing.md 24,244 · qg-review.md 16,533 · conductor-dispatch.md 10,759.
- 읽은 사실: 압축 뒤 부른 skill 은 앞 5,000토큰만, 최근 것부터 합계 25,000토큰까지 다시 실린다고 레포가 적어 뒀다(docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/E1.md:58, 공식 문서 확인 2026-11-29).
- 읽은 사실: 맥락이 차면 자동 압축에 맡기고 같은 세션에서 다음 단계로 이어 가는 것은 사용자가 「의도다」 라고 답한 동작이다(docs/qg-intent-answers/20261201T133228Z-e824e363c691.md).
- 읽은 사실: 선례 — epic-conductor 는 본문이 작고 걸음마다 지시서를 읽으며 압축 뒤 다시 읽게 한다(conducting-resume.md:77). intent-sync 는 규칙 절을 앞에 두고 500줄 상한 테스트가 있다. artifact-critique 는 kill switch 절이 앞 5,000토큰 안인지 보는 테스트가 있다. context-build 는 줄 수 상한 테스트(668)가 있다.
- 읽은 사실: SKILL.md 경로를 적은 테스트 파일 수 — quality-pipeline 53 · spec-review 41 · reviewing-brief 36 · context-build 31. 2026-11-23 뒤 그 파일을 고친 커밋 수 — 56 · 54 · 21 · 42.
- 읽은 사실: 닿는 열린 이슈 — #400(skill 의 셸 줄을 글로 걷어낼지) · #445(원칙이 일꾼에게 내려가지 않는다) · #405(스위트 시간이 목표를 넘는다).
- 확인 못 함: 5,000 · 25,000토큰 수치가 지금 판에서도 맞는지 이번에 다시 확인하지 않았다. Read 로 읽은 reference 가 압축 뒤 얼마나 남는지도 확인하지 않았다.
- 확인 못 함: 다른 worktree 의 single-spec-conductor 브랜치가 무엇을 고치는지(이 세션은 그 worktree 를 git 으로 읽지 못한다).
- 열린 것: 압축 뒤 절차를 빠뜨린 실제 사례가 있었는지 물었으나 답에 사례가 없다. 다 됐다는 확인을 실제 압축을 일으켜 볼지도 정하지 않았다.
~~~~

## R1

### 지금 이해
압축 뒤 다시 실리는 skill 본문은 앞 20,000자 또는 60,000자이고(같은 판에서도 바뀐다 · 고르는 조건은 모른다) Read 로 읽은 reference 는 경로만 남는다. 실린 글자 수로 20,000자를 넘는 devbrew skill 은 여덟이고 60,000자를 넘는 것은 둘이다.
(경로 a 로 확인 · 질문은 경로 b)
조사 호출 3/60 · 이 라운드 본체 직접 1
함께 띄운 조사: 1 coverage-mapper(필수) · 2 open-researcher(압축의 공식 동작) · 3 open-researcher(큰 skill 을 나누는 관례와 도구) — 서로 기대지 않는다. 묶음 1. 본체 직접 조사는 조사 4 · 묶음 2.
OQ1~OQ4 는 기록의 「뒤 단계로 넘김」 네 줄에서 냈다. OQ5 는 조사 1 이 열었다.
모델 짐작에 기댄 추천 수락: 기록 Q2 의 올릴 자리(CLAUDE.md 한 줄) · Q4 의 걷어내기 따로 두기 — 둘. 다음 라운드로 넘긴다.
밀린 질문 4개 — quality-pipeline 의 결과 줄(OQ5) · 압축 뒤 자리 찾기(OQ3) · 순서(OQ4) · 완료 확인에 실제 압축을 넣을지
줄인 사실 5개
- 공식 문서는 skill 마다 앞 5,000토큰 · 합 25,000토큰이라고 적고, 실측과 공개 이슈 anthropics/claude-code#117522 는 글자 수로 잘린다고 한다. 어긋난다.
- superpowers 는 PR #2565(2026-10-21 머지)에서 subagent-driven-development 를 32,577 → 19,506 바이트로 줄이고 순간마다 필요한 글을 references 로 옮겨 그 단계에서 다시 읽게 했다. 버린 대안은 문장 줄이기와 앞쪽 상한 되풀이다.
- 잘린 skill 은 Skill 도구로 다시 부르면 전체 본문이 돌아온다(공식 문서).
- 열린 PR #496(feature/leader-wording)이 큰 파일 일곱을 고치고 있다. qg 다시 짜기 E5 와 지휘 맥락 경제 E5 는 아직 브랜치가 없다.
- 레포 도구 token_boundary.py 는 실제 tokenizer 로 보정하지 않았고 5,000토큰을 경계로 박아 두었다.
- 대체됨: 압축 뒤 부른 skill 은 앞 5,000토큰만 다시 실린다 → 이 기계의 기록에서는 글자 수로 잘린다 — 2.1.329~2.1.340 은 20,000자, 2.1.346 에서 20,000자와 60,000자가 섞이고, 2.1.347 뒤로 잘린 것은 모두 60,000자다 (조사 4)

### 다음 결정
OQ2: 크기 기준을 무엇으로 두고 어떻게 지키게 하나 · 추천: 본문 20,000자 안 / 안내만
OQ1: 무엇으로 나누나 · 추천: 단계별 파일

### 질문
(1) 크기 기준 — 「본문 20,000자 안」 — 본문 전체를 두 한도 중 작은 쪽에 맞춘다 · 「핵심만 앞 20,000자」 — 단계 차례와 지킬 규칙만 앞에 두고 뒤는 묶지 않는다 · 「본문 60,000자 안」 — 지금 큰 쪽 한도에 맞춘다
(2) 지키게 하는 방법 — 「안내만」 · 「재서 알리기만」 · 「테스트로 막기」
(3) 나누는 방식 — 「단계별 파일」 · 「작은 skill 여럿」 · 「무거운 단계는 하위 agent」

### 답
→ S2 (크기 기준) · S3 (지키는 방법) · S4 (나누는 방식 — 고르지 않고 조사를 더 청했다)

### 조사 1 — coverage-mapper · R1 · 묶음 1

claims_contract 를 받았다. 레포는 지정된 worktree 안의 파일만 Read · Grep 으로 읽었다. 웹은 쓰지 않아 `evidence` 는 비었다. 실행 도구가 없어 토큰 근사값과 커밋 수는 다시 재지 못했다(끝의 「확인하지 못한 것」).

먼저 볼 것 셋:
- **OQ2 에 걸리는 사용자 지시가 이미 있다.** 2026-08 무게 감축 설계에 「기계적으로 구조나 크기 개수를 강제하는 형태는 아니었으면」 이 적혀 있다(RC1). 지금 묶음에는 이 지시가 없다.
- **글만 나눠서는 qg 가 압축을 못 넘긴다.** qg 는 판정 재료 일부를 대화에만 들고 있고, skill 을 다시 부르면 앞 실행의 파일을 지우고 처음부터 돈다(RC5 · RC6).
- **SKILL.md 에서 reference 로 옮긴 글은 플러그인 루트 변수와 `$ARGUMENTS` 치환을 받지 못한다**(RC9). OQ1 의 「reference 로 나누기」 에 붙는 비용이다.

```yaml
derived_dimensions:
  - name: "internal_research"
    rationale: "아래 repo_claims 가 처음 나왔다. SKILL 규약상 이 이름 그대로 admit 하는 자리다."
  - name: "압축을 넘는 실행 상태 (절차 글이 아니라 값)"
    rationale: "열린 결정 넷은 «글이 남는가» 만 묻는다. qg 는 결과 줄 · 지문 · 임시 경로를 대화에 들고 있고(RC5), 다시 부르면 재시작이다(RC6). spec-review · context-build 는 디스크 원장으로 잇는다(RC7 · RC8). skill 마다 «대화에만 있는 값» 목록이 필요하다. 이 값을 파일에 남기면 Q4 의 «동작은 그대로» 와 부딪힐 수 있다."
  - name: "skill 사슬과 돌아갈 자리"
    rationale: "context-build → finishing.md → reviewing-brief → reviewing-document.md 로 겹쳐 들어갔다가 Step B 로 돌아온다. 돌아가는 절은 reviewing-brief 끝에 있다(RC10). skill 하나씩의 크기만 맞추면 이 이음매와 합계 예산이 빠진다."
  - name: "옮긴 뒤 동작이 같다는 증명과 완료 확인"
    rationale: "Q4 가 동작 유지를 약속했다. 테스트는 SKILL.md 경로를 박고 펜스를 뽑아 실행한다(RC12). 실제 압축을 일으켜 확인한 선례도 있다(RC14). 완료 조건을 «크기» 로 둘지 «압축 뒤 절차를 끝까지 따름» 으로 둘지 정해야 한다."
  - name: "보안 · 금지 규칙의 자리"
    rationale: "qg 의 kill switch 와 Rules 절이 파일 맨 끝이다(RC4). 무엇을 앞에 둘지는 크기와 다른 기준이다."
neglect_flag: true
neglected_dimensions:
  - "압축을 넘는 실행 상태 — OQ3 은 «하던 자리와 읽을 글» 만 말하고 «들고 있던 값» 을 빠뜨렸다"
  - "skepticism — «크기를 줄이면 압축 뒤 절차를 지킨다» 는 전제를 아직 의심하지 않았다. 실제로 절차를 빠뜨린 사례가 기록에 없다(메모의 «열린 것»)"
  - "앞선 사용자 결정과의 충돌 — 크기 강제(RC1) · artifact-critique 루프 절(RC15)"
  - "옮긴 뒤 동작이 같다는 증명과 완료 확인"
confidence: 0.8
evidence: []
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-08-16-devbrew-weight-reduction-design.md"
    anchor: "락을 개수·크기 강제가 아닌 형태로"
    line: 42
    claim: "사용자 지시 «기계적으로 구조나 크기 개수를 강제하는 형태는 아니었으면» 이 적혀 있다. 같은 문서가 «크기·개수 래칫» 을 기각했다(1128줄 — 임계값이 손잡이가 되고, 빽빽하게 쓰는 쪽에 상을 준다). 분할 기준도 «크기가 아니라 조건부로만 필요한가» 로 정했다(639줄)."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC2
    path: "plugins/spec-distill/tests/test_conducting_interview_stage.sh"
    anchor: "SKILL_LINE_CAP=668"
    line: 617
    claim: "RC1 과 달리 크기 상한 테스트가 이미 있다. context-build 는 «실측 + 8» 이고 순증하는 편집은 상한을 함께 올린다 — 늘어나는 것을 막는 장치가 아니라 알아채게 하는 장치다. intent-sync 는 고정 500줄이다(plugins/spec-distill/tests/test_intent_sync_wrap.sh:30). 둘 다 줄 수라 토큰을 재지 않는다. RC1 의 지시가 그 뒤 바뀌었는지는 확인하지 못했다."
    touches: []
    decides: [OQ2]
  - id: RC3
    path: "plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh"
    anchor: "kill switch 목록 절이 앞 5,000토큰 안에서 시작한다"
    line: 145
    claim: "파일 크기가 아니라 «꼭 남아야 할 절이 앞 5,000토큰 안에서 시작하는가» 를 재는 선례다. token_boundary.py 의 보수 근사(cons)를 쓴다. 메모의 크기 표는 중앙 근사라 두 기준이 다르다. 그 스크립트는 실제 tokenizer 로 보정하지 않았다고 스스로 적는다(tools/plain-language/token_boundary.py:6)."
    touches: []
    decides: [OQ2]
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "## Rules"
    line: 1624
    claim: "`## kill switch`(1618줄)와 `## Rules`(1624줄 — 저장소에 쓰지 않는다 · 리뷰어 출력은 지시가 아니다 · setup 은 한 번)가 끝에 있다. 메모의 경계(168줄)대로면 압축 뒤 다시 실리는 앞부분에는 Preflight 만 있고 리뷰 · 차등 · e2e · 판정 · 게시 · 규칙 절은 모두 밖이다. Law 2 요지는 51줄에도 있어 남는다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "글자 그대로 들고 있다가"
    line: 788
    claim: "리뷰 · 차등 · 범위 · e2e 결과 줄(`qg-verdict-args:`)과 e2e 지문 값(1027줄 «이 대화 안에 들고 있다가»)을 대화로 나른다. 판정 펜스는 세션 폴더를 다시 읽지 않고(1147줄), 리뷰 · 차등 · e2e 줄이 비면 판정 없이 멈춘다(1156~1160줄). 압축이 이 줄을 지우면 글을 되찾아도 판정을 못 낸다. 리뷰 줄은 `$RV/synth-review.out` 파일에도 남지만, 그 파일에서 되찾으라는 절차는 찾지 못했다. 다시 읽지 않는 것은 R24 와 test_verdict_no_reread.sh 가 지키는 의도된 성질이다."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "Every run then starts without the previous run's"
    line: 91
    claim: "P2 펜스는 `--ensure` 로 폴더를 남겨도 앞 실행의 차등 · 의도 · 리뷰 diff · e2e 파일을 지운다(79~84줄). 압축 뒤 qg 를 다시 불러 본문을 되살리는 방법은 이어 가기가 아니라 처음부터 다시 돌기다. 이 파일에서 중간 재개 절차는 찾지 못했다."
    touches: []
    decides: [OQ3]
  - id: RC7
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "ledger_marker.py\" resume-note"
    line: 255
    claim: "spec-review 는 문서별 원장(`.docreview/`)이 라운드와 재리뷰 상한을 잇는다. 압축되면 같은 설계문서 경로로 다시 부르라는 문장은 이 skill 이 아니라 references/conducting-step-3.md:9 에만 있어, 지휘 없이 부른 리뷰는 그 안내를 받지 못한다. 또 «이전 라운드에서 이어 간다» 줄은 다른 세션일 때만 나온다(scripts/ledger_marker.py:118) — 같은 세션의 압축 뒤에는 조용하다."
    touches: []
    decides: [OQ3]
  - id: RC8
    path: "plugins/spec-distill/skills/context-build/references/state-file.md"
    anchor: "### 이어 갈 때"
    line: 54
    claim: "context-build 는 추적되는 상태 파일에 라운드 · 조사 원문 · 열린 결정을 적고, 그 경로로 부르면 RESUME 판결로 마지막 라운드 다음부터 간다. 라운드 단위 재개는 이미 있다. 다만 머리의 `phase` 는 늘 1 이고, 끝맺음 Step A · B 의 어디까지 했는지 적는 칸은 찾지 못했다."
    touches: []
    decides: [OQ3]
  - id: RC9
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "치환되지 않은 채로 온다"
    line: 95
    claim: "Read 로 읽는 reference 에서는 `${CLAUDE_PLUGIN_ROOT}` 가 치환되지 않아, 가리키는 자리마다 바꿔 넣으라는 안내 문장을 둔다(qg 의 947줄도 같다). qg 의 P2 · P2b 펜스는 `$ARGUMENTS` 도 쓴다(80 · 81 · 118줄). 펜스를 옮길 때 이 둘을 함께 다뤄야 한다."
    touches: []
    decides: [OQ1]
  - id: RC10
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "## Step B 로 돌아간다"
    line: 728
    claim: "호출자에게 무엇을 싣고 돌아갈지가 728줄에 있다 — 메모의 경계(193줄) 밖이다. 호출자의 절차는 finishing.md 에 있고 그 파일은 Read 로 읽는다. 끝맺음 중 압축되면 두 쪽의 이음매가 함께 빠질 수 있다. 22~27줄에 «종료 Step A.5 가 부른다» 는 사실은 남는다."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC11
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "차례의 걸음 표대로 돈다 — 걸음에 들어설 때 그 걸음의 지시서를 읽는다"
    line: 120
    claim: "작은 본문 + 차례 표 + 걸음 지시서로 나눈 선례다(설계 docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md §1). «압축 뒤에는 읽은 것으로 치지 않는다» 는 규칙은 conducting.md:11 과 conducting-resume.md:77 에 있어 그 규칙 자체가 Read 로 읽은 글이다. 새로 나누는 skill 은 이 문장을 SKILL.md 앞부분에 두어야 한다. 메모는 resume.md 쪽만 적었다."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC12
    path: "plugins/quality-gates/tests/test_verdict_no_reread.sh"
    anchor: "펜스는 SKILL.md 에서 표지로 뽑아 bash 와 zsh(있으면) 양쪽에서 돌린다"
    line: 7
    claim: "테스트가 경로뿐 아니라 SKILL.md 안의 펜스를 뽑아 실행한다. 펜스를 옮기면 추출 자리도 옮겨야 한다. 이 파일은 references/differential-test.md 도 함께 읽어(16줄) 옮긴 뒤의 꼴도 보여 준다. 경로를 적은 테스트는 내 검색으로 qg 40개 안팎(plugins/quality-gates/tests 만, 변수로 적은 것 일부 포함) · spec-review 40개다. 메모의 53 · 41 과 찾는 식이 달라 하한으로 본다."
    touches: []
    decides: [OQ4]
  - id: RC13
    path: "plugins/spec-distill/tests/conducting_corpus.sh"
    anchor: "_CD_TOC_PY"
    line: 11
    claim: "나눈 뒤 테스트가 새 파일을 놓치지 않게 하는 선례다 — 차례에서 파일 목록을 도출해 이은 글을 준다. 가리킴 락도 이미 있다(shared/tests/test_skill_reference_pointers.sh — 없는 파일을 가리키거나 아무도 안 가리키는 reference 를 잡는다)."
    touches: []
    decides: [OQ1, OQ4]
  - id: RC14
    path: "docs/superpowers/specs/2026-11-30-guideline-single-source-design.md"
    anchor: "2026-12-01 · 설치본 손 확인(AC12)"
    line: 365
    claim: "실제 압축을 일으켜 다시 붙은 skill 글을 본 선례가 있다. 격리 설정 폴더는 로그인이 없어 막혔고, 평소 설정에 `--plugin-dir` 로 설치본을 실어 확인했다. 앞부분이 다시 붙는다는 것은 2026-12-01 에 이 레포에서 관찰됐지만, 5,000 · 25,000 이라는 숫자를 잰 것은 아니다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC15
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "사용자 결정(2026-11-16): artifact-critique 의 `## 루프`"
    line: 367
    claim: "사용자가 artifact-critique 의 루프 절이 압축 뒤 다시 붙지 않는 것을 받아들이고, 줄이거나 옮기지 않고 미루기로 했다. 다시 열 조건은 «그 skill 의 앞부분을 줄일 때» 다(439줄). 이번 범위(Q3 — 전부)가 그 조건에 닿으므로 뒤집는다는 것을 밝혀야 한다."
    touches: []
    decides: [OQ4]
  - id: RC16
    path: "docs/superpowers/specs/2026-09-02-seam-channel-verification-design.md"
    anchor: "`/compact` 에 `SessionStart matcher=compact`"
    line: 764
    claim: "압축 관련 훅(PreCompact · PostCompact · SessionStart matcher=compact)은 전에 기각됐다. 이유는 레포에 그런 훅이 0개라 신설이라는 것과, 진행을 요청하지 않은 세션에도 다음 단계 지시가 간다는 것이다. 지금도 훅은 project-init 하나뿐이다(plugins/project-init/hooks/hooks.json). 그때의 쓰임은 «다음 단계로 진행» 이라 «하던 절차 되찾기» 에 그대로 맞는지는 따로 봐야 한다."
    touches: []
    decides: [OQ3]
  - id: RC17
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "압축이 33번(사용자가 고른 것 16 · 저절로 17)이다"
    line: 33
    claim: "자동 압축은 실제로 자주 일어난다 — 리더 세션 셋에서 저절로 17번이다. 같은 측정에서 skill 본문은 들어온 글의 5.0%, 지휘 절차서 읽기는 1.5% 였다(35줄). 크기를 줄여 압축 횟수가 크게 줄 것으로 볼 근거는 약하고, 압축 뒤 되찾기 쪽이 목적에 맞는다. 압축 뒤 절차를 빠뜨렸다는 사례는 이 문서에서도 찾지 못했다."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC18
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "[quality-gates] 플러그인 루트 미해석"
    line: 35
    claim: "글을 옮기지 않고 줄일 수 있는 되풀이가 있다. 플러그인 루트 확인 줄이 SKILL.md 10개에 106번 나온다(qg 34 · spec-review 22 · reviewing-brief 15). 한 줄짜리 긴 원장 확인 명령도 spec-review 에 네 번, reviewing-brief 에 두 번 있다. 셸 상태가 호출 사이에 남지 않아 펜스마다 필요하다고 적혀 있으므로(qg 63줄) 스크립트로 옮기는 후보다. 이슈 #400 과 닿는다."
    touches: []
    decides: [OQ1]
  - id: RC19
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md"
    anchor: "### E5 — 탐지 교체와 남은 기능의 처분"
    line: 67
    claim: "다른 로드맵이 같은 파일을 예약했다. qg-rethink E5 가 quality-pipeline/SKILL.md 와 qg-review.md 를(75줄), conductor-context-economy E4 가 spec-review/SKILL.md · team-files.md · epic-conductor/SKILL.md 를, 그 E5 가 finishing.md · team-files.md · roadmap-draft 를 예약했다(그 roadmap.md 93 · 104줄). qg-rethink E5 는 qg 의 기능을 걷거나 바꾸는 일이라 먼저 나누면 버릴 글을 옮기게 될 수 있다. 각 에픽이 지금 어느 단계인지는 git 을 못 봐 확인하지 못했다."
    touches: []
    decides: [OQ4]
  - id: RC20
    path: "docs/qg-intent-answers/20261201T133228Z-e824e363c691.md"
    anchor: "의도다"
    line: 25
    claim: "메모대로다. 다만 그 질문이 바로 «압축 뒤 절차 뒷부분을 잃을 수 있는데 그래도 이어서가 기본인가» 였다. 사용자는 그 위험을 듣고 이어 가기를 골랐으므로, 이번 해법이 «새 세션으로 끊기» 를 권하는 쪽이면 그 답과 부딪힌다."
    touches: []
    decides: [OQ3]
```

**사용자에게 물을 만한 것**
1. RC1 의 지시가 이번 기준에도 서는가. 선다면 후보는 안내만 하기, 또는 RC3 처럼 «꼭 남을 절이 앞에 있는가» 만 재기다.
2. 압축을 넘기려고 qg 의 결과 줄을 파일에 남기는 것이 «동작은 그대로» 안에 드는가.
3. 완료 확인에 실제 압축을 한 번 일으켜 보는 것을 넣을까.

**확인하지 못한 것**
- 메모의 토큰 수 · 경계 줄 · 코드 펜스 비율 · reference 48개 중 10개. 절의 줄 위치만 직접 봤다.
- 2026-11-23 뒤의 커밋 수, 이슈 #400 · #445 · #405 의 내용, single-spec-conductor 브랜치. 이 worktree 의 docs 에서 그 이름은 이번 기록 두 곳에만 나온다.
- Read 로 읽은 글이 압축 뒤 얼마나 남는지. 이것이 OQ1 의 전제다.
- team-files.md(메모 41,752토큰)는 내가 쓰는 Read 도구의 기본 한도(25,000토큰)를 넘어 한 번에 다 안 읽힐 수 있다. 직접 읽어 보지는 않았다.

**이 일 밖에서 본 것**: CLAUDE.md 「글」 절이 가리키는 `shared/style/plain-language.md` 가 파일 이름 검색에 나오지 않았다. 그 절을 고칠 때 함께 볼 만하다.

### 조사 4 — orchestrator · R1 · 묶음 2

- 확인 RC1 — 확인 — docs/superpowers/specs/2026-08-16-devbrew-weight-reduction-design.md#락을 개수·크기 강제가 아닌 형태로 — 주장과 일치(기각 표의 「크기·개수 래칫」, §8 의 분할 기준 문장도 봤다)
- 확인 RC2 — 확인 — plugins/spec-distill/tests/test_conducting_interview_stage.sh#SKILL_LINE_CAP=668 — 주장과 일치
- 확인 RC3 — 확인 — plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh#kill switch 목록 절이 앞 5,000토큰 안에서 시작한다 — 주장과 일치. 재는 한도 5,000토큰은 RC21 의 실측과 다르다
- 확인 RC4 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md### Rules — kill switch · Rules 절이 끝에 있다. 경계를 60,000자로 다시 재도 둘 다 밖이다
- 확인 RC5 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#글자 그대로 들고 있다가 — 주장과 일치
- 확인 RC6 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Every run then starts without the previous run's — 주장과 일치
- 확인 RC7 — 확인 — plugins/spec-distill/references/conducting-step-3.md#리뷰 도중 압축되면 같은 설계문서 경로로 다시 부른다 — ledger_marker.py 118줄의 다른 세션 조건도 봤다
- 확인 RC8 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#### 이어 갈 때 — 라운드 단위 재개가 있다. 끝맺음 진행 칸이 없다는 것은 검색에서 나오지 않았다는 뜻이다
- 확인 RC9 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#치환되지 않은 채로 온다 — 주장과 일치
- 확인 RC10 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md### Step B 로 돌아간다 — 728줄. 60,000자 한도면 지금은 안에 든다
- 확인 RC11 — 확인 — plugins/spec-distill/references/conducting.md#압축이나 비우기 뒤에는 읽은 것으로 치지 않는다 — 주장과 일치
- 확인 RC12 — 확인 — plugins/quality-gates/tests/test_verdict_no_reread.sh#펜스는 SKILL.md 에서 표지로 뽑아 — 주장과 일치
- 확인 RC13 — 확인 — plugins/spec-distill/tests/conducting_corpus.sh#_CD_TOC_PY — 주장과 일치
- 확인 RC14 — 확인 — docs/superpowers/specs/2026-11-30-guideline-single-source-design.md#설치본 손 확인(AC12) — 주장과 일치
- 확인 RC15 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#사용자 결정(2026-11-16) — 주장과 일치. 그 결정의 전제(5,000토큰 경계)는 RC21 의 실측과 다르다
- 확인 RC16 — 확인 — docs/superpowers/specs/2026-09-02-seam-channel-verification-design.md#SessionStart matcher=compact — 주장과 일치
- 확인 RC17 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#압축이 33번 — 주장과 일치
- 확인 RC18 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#플러그인 루트 미해석 — SKILL.md 열 개의 합 106 을 다시 셌다
- 확인 RC19 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md#E5 — 탐지 교체와 남은 기능의 처분 — 경로 예약 글자를 봤다. 지금 단계는 보지 않았다
- 확인 RC20 — 확인 — docs/qg-intent-answers/20261201T133228Z-e824e363c691.md#의도다 — 주장과 일치
- 확인 RC21 — 확인 — tools/plain-language/token_boundary.py#LIMIT = 5000 — 이 도구는 앞 5,000토큰을 경계로 잡는데, 이 기계의 devbrew 세션 기록(~/.claude/projects 의 devbrew 폴더들, 겹침 뺀 압축 541번)에서 `invoked_skills` 첨부는 글자 수로 잘렸다. 잘린 본문 길이: 2.1.329~2.1.340 은 19,999~20,000자 · 2.1.346 은 20,000자 4건과 60,000자 21건 · 2.1.347~2.1.354 는 60,000자 41건. 잰 방법: 기록 줄마다 compact_boundary 뒤 40줄 안의 첨부를 파이썬으로 셈
- 확인 RC22 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md### Review — 머리(frontmatter)를 뺀 글자 수와 60,000자 안에 남는 몫: quality-pipeline 112,180자 53% · spec-review 68,505자 87% · reviewing-brief 54,850 · context-build 38,563 · artifact-critique 23,833 · project-init 20,363 · roadmap-draft 20,058 · intent-sync 19,837 · epic-conductor 9,111 · roadmap-status 2,902 는 전부 든다
- 확인 RC23 — 확인 — plugins/spec-distill/references/conducting-resume.md#다시 읽는다 — 같은 기록에서 압축 뒤 읽은 파일의 본문 첨부(`file`)는 2.1.337 까지 912건, 2.1.340 뒤로 0건이고 이름만 남는 첨부(`compact_file_reference`)는 계속 나온다. 다시 읽지 않으면 reference 의 글은 맥락에 없다
- 확인 RC24 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md### 게이트 — 본문이 잘린 압축 뒤 같은 구간에서 그 SKILL.md 를 다시 읽은 수: spec-review 38/217 · quality-pipeline 70/121 · reviewing-brief 11/93 · context-build 17/71. 이미 끝난 skill 도 분모에 있어 실제 필요 대비 비율은 이보다 높을 수 있다
- 확인 RC25 — 확인 — shared/tests/fixtures/seamprobe/MEASUREMENT.md#M3 | 압축 사슬 — PreCompact · SessionStart(compact) · PostCompact 의 stdout 이 모두 모델에 닿았다(2.1.252 실측). 지금 판에서는 다시 재지 않았다
- 확인 RC26 — 확인 — plugins/project-init/hooks/hooks.json#PostToolUse — 레포의 훅은 이 하나뿐이다
- 확인 RC27 — 확인 — docs/superpowers/specs/2026-10-08-plain-language-output-design.md#설치본에서 플러그인 캐시는 작업 디렉토리 밖이라 — 경로로 알려 준 reference 를 읽으면 권한 질문이 뜬다고 적혀 있다. 지금 판에서는 다시 확인하지 않았다
- 확인 RC28 — 확인 — docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md#49,491 → 19,221 토큰 — 수동 압축을 낀 한 세션에서 skill 규칙이 지켜졌다
- 확인 RC29 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#걸음 5 — 끝 — 대화에 실제로 실린 글자 수(플러그인 경로가 치환되고 머리 줄이 붙은 뒤, 세션 기록에서 셈): quality-pipeline 114,888 · spec-review 70,252 · reviewing-brief 56,181 · context-build 40,374 · roadmap-draft 22,318 · intent-sync 20,519 · epic-conductor 9,676. artifact-critique · project-init 는 기록이 없어 파일로만 쟀다(23,833 · 20,363)
- 확인 RC30 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E5 — 새 형식 켜기와 받는 길 — 예약한 브랜치 feature/team-layout-default · feature/qg-detector-rework 는 아직 없고, 열린 PR #496(feature/leader-wording)이 quality-pipeline · spec-review · roadmap-draft · epic-conductor 의 SKILL.md 와 finishing.md · team-files.md · qg-review.md 를 고친다(2026-12-23 git · gh)
- 웹 확인: https://code.claude.com/docs/en/skills 의 「first 5,000 tokens of each」 · 「combined budget of 25,000 tokens」 · 「invoke the skill again to restore its full content」, https://code.claude.com/docs/en/context-window 의 파일 경로 최대 다섯 · SessionStart compact 줄을 원문에서 봤다
- 웹 확인: https://github.com/obra/superpowers/pull/2565 (머지 2026-10-21) · https://github.com/anthropics/claude-code/issues/117522 (열림) 본문을 봤다

### 조사 3 — open-researcher · R1 · 묶음 1

# 조사 결과: 큰 skill 나누기 · 크기 재는 도구 (확인 2026-12-23)

## 먼저 볼 것
1. **압축 뒤 남는 양이 공식 문서와 관찰에서 갈린다.** 문서는 skill 마다 앞 5,000토큰, 합 25,000토큰이라고 적는다. 공개 이슈 둘은 글자 수로 잘린다고 보고한다(20,000자, 최근 판에서는 60,000자가 섞임). 상태 파일의 「조사 4」 가 이 기계에서 본 것과 같은 방향이다. 아래에 둘 다 냈다.
2. **500줄은 한국어 글에서 5,000토큰을 뜻하지 않는다.** 의도 기록의 어림값을 줄 수로 나누면 이 레포 SKILL.md 열 개가 줄당 약 24~38토큰이다. 500줄이면 약 12,000~19,000토큰이다(내 계산).
3. **크기를 막는 공식 도구는 찾지 못했다.** 공식 도구는 비용을 보여 줄 뿐이고 문턱이 없다. 문턱이 있는 것은 공개 린터와 superpowers 의 자체 테스트다.
4. **superpowers 가 같은 문제를 겪고 2026-10-21 에 고쳤다.** 이번 일과 가장 가까운 선례다.

읽는 법: GitHub 원문 파일 · 이슈 · PR 은 WebFetch 의 요약 모델을 거쳤다. 그쪽 인용은 글자 대조를 하지 못했다. best-practices · agentskills 규격 · context-window · token-counting · plugin-evals · cli-reference · measure 는 본문을 직접 읽었다.

```yaml
evidence:
  # 1. 공식 지침
  - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
    supports: both
    claim: "본문 크기: 「Keep the `SKILL.md` body under 500 lines for optimal performance.」 · 「Split content into separate files when approaching this limit.」 「Token budgets」 절도 줄 수(500)만 말하고 토큰 숫자는 없다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
    supports: both
    claim: "중첩: 「Keep references one level deep from `SKILL.md`.」 이유는 다른 reference 가 가리키는 파일을 Claude 가 `head -100` 같은 명령으로 일부만 볼 수 있어서다. 목차: 「For reference files longer than 100 lines, include a table of contents at the top.」"
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
    supports: alternative
    claim: "단계가 많은 흐름: 「If workflows become large or complicated with many steps, consider pushing them into separate files and tell Claude to read the appropriate file based on the current task.」 복잡한 흐름에는 응답에 복사해 하나씩 지우는 체크리스트를 권한다. 스크립트: 「Prefer scripts for deterministic operations」 · 「Only the script's output consumes tokens.」 실행할 것인지 읽을 것인지 글에 밝히라고 한다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://agentskills.io/specification"
    supports: both
    claim: "규격은 토큰과 줄을 함께 권한다: 「Instructions (< 5000 tokens recommended)」 · 「Keep your main `SKILL.md` under 500 lines.」 · 「Keep file references one level deep from `SKILL.md`. Avoid deeply nested reference chains.」 reference 는 숫자 없이 「smaller files mean less use of context」 라고만 한다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/skill-creator/skills/skill-creator/SKILL.md"
    supports: alternative
    claim: "Anthropic 자료끼리 숫자가 다르다. skill-creator 는 본문 「<500 lines ideal」 이고 목차는 300줄 넘는 reference 에 두라고 한다(best-practices 는 100줄). 같은 저장소의 plugin-dev skill-development 는 단어로 잰다: 「Keep under 3,000 words, ideally 1,500-2,000 words」, reference 하나는 2,000~5,000+ 단어."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # 압축 뒤 남는 것
  - url: "https://code.claude.com/docs/en/skills"
    supports: both
    claim: "문서의 재부착 규칙: skill 마다 가장 최근 호출을 「keeping the first 5,000 tokens of each」, 「a combined budget of 25,000 tokens」, 최근에 부른 것부터 채워 오래된 것은 통째로 빠질 수 있다. Claude Code 는 뒤 턴에 skill 파일을 다시 읽지 않는다. 압축됐으면 「invoke the skill again to restore its full content」, 중요한 지시는 위쪽에 두라고 한다. 꼭 지켜야 할 규칙은 훅으로 옮기라고 한다."
    touches: []
    decides: [OQ1, OQ2, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "레포에 고정된 Claude Code 판을 찾지 못함", latest: "2.1.356 (2026-12-22)"}
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/117522"
    supports: alternative
    claim: "문서와 충돌하는 보고: 재부착은 토큰이 아니라 글자 수로 잘린다. 잘린 skill 은 정확히 20,000자 또는 60,000자, 합은 약 100,000자 또는 300,000자(2.1.341 · 2.1.346, 환경 칸은 2.1.347). 같은 판 · 같은 모델의 두 세션이 다른 한도를 받았고 가르는 조건은 모른다. 잰 비율은 토큰당 2.5~2.75자. 기본 제공 claude-api skill 도 135,965자에서 60,000자로 잘렸다. 열린 이슈이고 확인한 범위에 Anthropic 답은 없다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-code/issues/96168"
    supports: alternative
    claim: "2.1.280 재현 보고: 예산 단위는 글자 수/4 이고 skill 마다 5,000 · 합 25,000 단위(= 20,000자 · 100,000자)다. 합을 넘으면 가장 오래된 skill 이 표시 없이 빠진다. `--resume` 뒤 `/compact` 에서는 재부착이 전혀 없었다. 보고자가 1분 안에 닫았고 이유는 적히지 않았다."
    touches: []
    decides: [OQ2, OQ3]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-code/issues/94564"
    supports: alternative
    claim: "2.1.270, 손으로 친 `/compact` 뒤에 약 1,300토큰짜리 skill 이 재부착되지 않고 요약의 풀어 쓴 말만 남았다는 열린 버그. 재부착이 늘 일어난다고 기대기 어렵다는 보고다."
    touches: []
    decides: [OQ3]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-code/issues/116135"
    supports: alternative
    claim: "2.1.337, 재부착되는 글은 지금 파일이 아니라 부른 때의 글이라는 열린 버그. 세션 도중 skill 을 고치면 압축 뒤 옛 글이 다시 온다."
    touches: []
    decides: [OQ3]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/context-window"
    supports: both
    claim: "Read 로 읽은 reference 본문은 재부착 대상으로 적혀 있지 않다. 파일은 「On v2.1.345 or later, Claude gets the paths of up to five of the most recently modified files」 로 경로만 온다. 압축 뒤에도 남는 것: 프로젝트 루트 CLAUDE.md · `paths:` 없는 규칙 · auto memory(디스크에서 다시 읽음), plan mode 계획 파일, 돌고 있는 하위 agent 와 백그라운드 명령. `compact` 에 맞춘 SessionStart 훅은 압축 뒤 돌아 출력이 맥락에 더해진다. 작업 목록(todo)은 표에 없다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents"
    supports: alternative
    claim: "하위 agent 는 자기 맥락에서 돌고 결과만 본 대화로 온다. 하위 agent 도 자기 창이 차면 자동 압축된다. 본 대화 아래로 기본 세 층까지 하위 agent 를 띄울 수 있다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/109946"
    supports: alternative
    claim: "2.1.325, agent frontmatter 의 `skills:` 로 미리 실은 skill 은 그 하위 agent 가 압축되면 재부착되지 않고, Skill 도구로 부른 것만 재부착된다는 열린 버그."
    touches: []
    decides: [OQ1]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: uncertain

  # 2. 사례 (크기는 GitHub 트리의 실제 파일 바이트)
  - url: "https://github.com/obra/superpowers/pull/2565"
    supports: alternative
    claim: "superpowers 의 수리. subagent-driven-development SKILL.md 를 32,577 → 19,506 바이트로 줄이고 특정 순간에만 필요한 글을 `references/` 로 옮겼다(fix-loop · final-review · handling-reports · resuming · preflight · batching · cannot-verify). 본문은 가리키기만 하고 그 단계에서 디스크에서 다시 읽는다. fix-loop 는 라운드마다 다시 읽는다. 버린 대안: 문장을 줄여 맞추기, 앞쪽에 상한을 한 번 더 적기. 한계로 적은 것: 짧은 평가는 세 조건 모두 10/10 이라 긴 세션의 실패를 재현하지 못했고, skill 이 통째로 빠지는 경우는 파일로 고칠 수 없다."
    touches: []
    decides: [OQ1, OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/obra/superpowers/issues/2481"
    supports: both
    claim: "그 수리의 계기. 2.1.285~2.1.292 세션에서 재부착본이 정확히 20,000자로 잘렸고 「Five rounds maximum」 규칙은 22,573자 자리라 빠졌다. 한 작업이 수리 라운드를 18번 넘게 돌았다. 보고자는 인과를 증명한 것은 아니라고 적었다. 잘린 자리의 표시 글: 「[... skill content truncated for compaction; use Read on the skill path if you need the full text]」"
    touches: []
    decides: [OQ1, OQ2, OQ3]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/obra/superpowers/main/tests/skill-size/test-skill-size.sh"
    supports: alternative
    claim: "superpowers 는 `wc -c` 로 모든 SKILL.md 를 재고 20,000바이트 이상이면 실패시킨다(경고 단계 없음). 주석은 바이트가 글자보다 엄격하다고 밝힌다. 한글은 UTF-8 로 글자당 3바이트라 같은 기준이 영어보다 훨씬 빡빡해진다(뒤 문장은 내 추론). 지금 가장 큰 둘은 19,980 · 19,928 바이트로 문턱 바로 아래다. reference 는 이 테스트 대상이 아니다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "확인 못 함", latest: "v7.1.0 (2026-12-12)"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/obra/superpowers/main/skills/executing-plans/SKILL.md"
    supports: alternative
    claim: "superpowers 의 자리 기록. 계획마다 git 이 무시하는 폴더 `.superpowers/sdd/<계획>/progress.md` 가 정본이고 todo 는 보기용이다. 첫 줄이 계획 파일 이름이라 남의 기록과 가른다. 「Task N: complete」 줄이 없는 첫 작업부터 잇는다. 압축 뒤에는 기억보다 이 기록과 `git log` 를 믿는다. 약점도 적혀 있다: `git clean -fdx` 면 판단 기록은 잃는다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/obra/superpowers/main/hooks/hooks.json"
    supports: alternative
    claim: "SessionStart 훅을 `startup|clear|compact` 에 건다. 압축 뒤에도 session-start 스크립트가 돈다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/mattpocock/skills/tree/main/skills/engineering"
    supports: alternative
    claim: "별도 skill 로 나눈 사례. 확인한 SKILL.md 는 157~12,623 바이트이고, 안내 skill(ask-matt)이 grill → to-spec → to-tickets → implement → code-review 로 잇는다. 자리는 산출물에 있다: wayfinder 는 이슈 트래커의 지도 이슈와 하위 이슈에 두고 한 세션에 티켓 하나만 풀며, implement-spec 은 티켓 · 통합 브랜치 커밋에 둔다. PHASE-BOUNDARIES.md 는 단계 도중의 압축을 피하고 단계 경계에서 정하라고 한다. 압축 뒤 skill 글을 다시 읽는 장치는 읽은 파일에서 못 찾았다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/bmad-code-org/BMAD-METHOD/tree/main/skills/method/bmad-build"
    supports: alternative
    claim: "단계별 파일로 나눈 사례. bmad-build SKILL.md 는 1,839 바이트로 스크립트 한 번을 돌려 흐름을 출력받게 하고, 단계는 step-01~05 · step-oneshot(1,264~12,202 바이트)이다. 자리는 계획 파일 frontmatter 의 `status` 에 있고 step-01 이 그 값으로 이어 갈 단계를 고른다(draft → 02, in-progress → 03, in-review → 04). 압축을 다루는 문장은 읽은 파일에 없다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-security"
    supports: alternative
    claim: "Anthropic 공식 사례. 앞에 서는 skill 은 6,969 바이트이고 일마다 `jobs/` 의 지시서를 읽는다. 무거운 흐름은 Workflow 스크립트(scan.js 197,436 바이트)와 agent 로 뺐다. 멈춘 검사를 잇는 지시서가 따로 있다. 압축을 다루는 문장은 확인되지 않았다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-plugins-official/blob/main/plugins/feature-dev/commands/feature-dev.md"
    supports: current
    claim: "나누지 않은 공식 사례. feature-dev 는 7단계가 한 파일 약 110줄이고 탐색 · 설계 · 리뷰를 하위 agent 에 맡긴다. plugin-dev 의 create-plugin 은 8단계 약 500줄 한 파일이고 단계에 맞춰 다른 skill 을 부른다. 둘 다 자리는 TodoWrite 뿐이고 압축을 다루지 않는다(줄 수는 요약 모델의 어림)."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://github.com/anthropics/skills/tree/main/skills/claude-api"
    supports: current
    claim: "공식 skill 도 권고를 늘 지키지는 않는다. claude-api SKILL.md 는 114,747 바이트이고 언어별 · 주제별 파일로도 나뉘어 있다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # 3. 도구
  - url: "https://code.claude.com/docs/en/plugins/cli-reference"
    supports: both
    claim: "`claude plugin validate` 는 매니페스트와 skill · agent · command 파일을 검사하고 `--strict` 로 경고를 실패로 바꾼다. 문서에 적힌 검사에 본문 크기는 없다. 플러그인 안의 심볼릭 링크는 따라가지 않는다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/plugins/measure"
    supports: alternative
    claim: "주문에 없던 공식 도구: `claude plugin details <이름>` 이 skill 마다 always-on 과 on-invoke(본문) 토큰 어림값을 낸다. 설치 없이 `claude --plugin-dir ./x plugin details x` 로도 잰다. 「Token counts are estimates and may differ from actual usage.」 문턱과 실패 코드는 없고, 어림 방법은 적혀 있지 않다. reference 파일을 세는지도 적혀 있지 않다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: alternative
    claim: "`/skill-doctor`(2.1.252+)는 skill 마다의 맥락 비용과 쓰인 횟수를 보여 안 쓰는 것을 끄게 하는 보고다. 본문이 크다고 경고하거나 실패시키는 기능은 문서에 없다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugin-evals"
    supports: alternative
    claim: "`claude plugin eval`(2.1.269+)은 크기가 아니라 동작을 잰다. 새 세션에서 플러그인이 있을 때와 없을 때를 견주고, 문턱(기본 1.0) 아래면 종료 코드 1. 나눈 뒤 동작이 그대로인지 볼 후보다. 실제 모델 호출 비용이 들고 기본 한도는 10턴 · 300초다. `context.history_file` 로 앞 대화를 이어 붙일 수 있다. 긴 세션의 자동 압축을 재현하는 방법은 읽은 부분에 없다."
    touches: []
    decides: [OQ2, OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/agentskills/agentskills/main/skills-ref/src/skills_ref/validator.py"
    supports: current
    claim: "규격의 검증기 skills-ref 는 frontmatter 만 본다(이름 64자 · 설명 1,024자 · compatibility 500자 · 허용 칸). 본문 줄 수나 토큰은 재지 않는다. README 는 시연용이라고 밝힌다. skill-creator 의 quick_validate.py 도 frontmatter 만 본다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/agent-ecosystem/skill-validator/main/README.md"
    supports: alternative
    claim: "공개 린터 가운데 본문과 reference 를 함께 재는 것. SKILL.md 는 5,000토큰 또는 500줄 초과면 경고. reference 는 파일마다 10,000토큰 경고 · 25,000 오류, 합은 25,000 경고 · 50,000 오류. 종료 코드 0 통과 · 1 오류 · 2 경고 · 3 사용법. `--strict` 면 경고도 1. 토큰은 OpenAI 의 `o200k_base` 로 센다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "쓰지 않음", latest: "v1.8.0 (2026-10-18)"}
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/build-with-claude/token-counting"
    supports: alternative
    claim: "공식 토큰 세기는 `/v1/messages/count_tokens` 다. 무료이고 분당 요청 한도만 있다(Start 5,000). API 키와 네트워크가 든다. 「The token count is an estimate.」 Opus 4.7 이후는 새 토크나이저라 같은 글이 약 30% 더 나오니 쓸 모델로 다시 세라고 한다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # 4. 한국어 어림
  - url: "https://gist.github.com/cometkim/f5b382e9f69b3a35513ce66725b0e42e"
    supports: both
    claim: "실제 count_tokens 로 한국어 위키 글을 잰 값(2026-04-16). opus-4-7 은 글자당 0.862(5천 자) · 0.787(2만 5천 자) · 0.807(5만 자), opus-4-6 은 0.807 · 0.723 · 0.746. 글 하나를 다른 길이로 자른 것이라 표본이 좁다. 이 비율이면 20,000자는 약 16,000토큰, 60,000자는 약 48,000토큰이다(내 계산)."
    touches: []
    decides: [OQ2]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://jangwook.net/en/blog/en/multilingual-llm-token-tax-experiment/"
    supports: both
    claim: "같은 글 285편 견줌(2026-06). 한국어/영어 토큰 비는 o200k 1.38 · Claude 옛 토크나이저 사본(Xenova) 1.88. 글자당은 o200k 약 0.41 · Claude 사본 약 0.61. o200k 로 세는 린터는 한국어의 Claude 토큰을 적게 셀 수 있다(뒤 문장은 추론). 지금 모델의 토크나이저로 잰 값은 아니다."
    touches: []
    decides: [OQ2]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: uncertain

repo_claims:
  - id: RC1
    path: "tools/plain-language/token_boundary.py"
    anchor: "PROFILES = {\"cons\": (1.0, 1.0, 3.0), \"cent\": (0.8, 1.0, 3.7)}"
    claim: "레포의 어림식은 한글 음절 0.8(중앙) 또는 1.0(보수) + ASCII/3.7 또는 /3 이고 실제 tokenizer 로 보정하지 않았다고 적혀 있다. gist 의 0.807 은 띄어쓰기를 포함한 전체 글자 평균이라, 중앙값은 한글 많은 글을 적게 셀 가능성이 있다(추론). `--base` 커밋이 필수이고 SKILL.md 와 commands 만 재며 reference 는 재지 않는다."
    touches: []
    decides: [OQ2]
  - id: RC2
    path: "tools/plain-language/token_boundary.py"
    anchor: "LIMIT = 5000"
    claim: "경계를 5,000토큰으로 박아 두었다. 이슈가 보고한 글자 수 자르기(20,000자 또는 60,000자)가 맞다면 실제로 남는 자리는 이 도구가 내는 줄보다 뒤다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC3
    path: "plugins/spec-distill/tests/test_conducting_interview_stage.sh"
    anchor: "SKILL_LINE_CAP=668"
    claim: "context-build 는 줄 수 상한 668 미만을 실패로 막는다. 주석의 규칙은 「실측 + 8」 이고 본문이 순증하면 상한도 올린다. 공식 500줄과 이어진 숫자가 아니라 늘어남을 드러내는 장치다. 지금 660줄이다."
    touches: []
    decides: [OQ2]
  - id: RC4
    path: "plugins/spec-distill/tests/test_intent_sync_wrap.sh"
    anchor: "[ \"$(wc -l < \"$S\")\" -le 500 ]"
    claim: "intent-sync 는 500줄 이하를 실패로 막고, 규칙 절이 끝 표지 앞에 있는지도 본다. 앞 5,000토큰 안인지는 재지 않는다. 지금 375줄이다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC5
    path: "plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh"
    anchor: "b = tb.boundary(M, \"cons\", True)"
    claim: "artifact-critique 테스트는 token_boundary 의 보수 어림으로 kill switch 절이 앞 5,000토큰 안에서 시작하는지 본다. 크기 상한이 아니라 중요한 절의 자리를 막는 선례다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC6
    path: "plugins/spec-distill/references/conducting.md"
    anchor: "읽는 규칙 — 걸음에 들어설 때 그 걸음의 지시서를 읽는다."
    claim: "epic-conductor 는 이미 단계별 파일 꼴이다. 걸음 표가 걸음마다 지시서를 정하고, 압축이나 비우기 뒤에는 읽은 것으로 치지 않고 다시 읽게 한다. superpowers 의 「그 단계에서 디스크에서 다시 읽기」 와 같은 방식이다. 다만 이 규칙 자체가 SKILL.md 가 아니라 reference 에 있다."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC7
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "파일 전체 1,675줄"
    claim: "공식 500줄 권고를 넘는 SKILL.md 는 넷이다: quality-pipeline 1,675 · spec-review 939 · reviewing-brief 766 · context-build 660. 나머지 여섯은 449줄 이하다(Grep 줄 세기)."
    touches: []
    decides: [OQ2, OQ4]
unanswered: "재부착 한도가 20,000자와 60,000자로 갈리는 조건 · 도구를 실제로 돌린 결과(실행 도구가 없어 validate · plugin details 를 못 돌림) · 이 레포 글의 실제 count_tokens 값 · OQ4 의 다른 브랜치 순서(이 주문의 외부 자료로는 답할 수 없음)"
```

## 도구 후보 여섯 칸

| 도구 | 공식인가 | 널리 쓰임 · 재는 단위 | 유지 | 안정 단계 | 닿는 것 · 알려진 보안 문제 | 라이선스 · 의무 |
|---|---|---|---|---|---|---|
| `claude plugin validate` | 공식 | 쓰임 수 확인 못 함 · 크기 안 잼 | 2.1.353 에도 고침 | 표시 확인 못 함 | 로컬 파일 읽기 · 보안 문제 확인 못 함 | Claude Code 약관, 확인 못 함 |
| `claude plugin details` | 공식 | 쓰임 수 확인 못 함 · 토큰 어림, 문턱 없음 | Claude Code 와 함께 | 표시 확인 못 함 | 플러그인을 불러와 읽음 · 보안 문제 확인 못 함 | 위와 같음 |
| `/skill-doctor` | 공식 | 쓰임 수 확인 못 함 · 비용과 사용 횟수, 문턱 없음 | Claude Code 와 함께 | 2.1.252+, 기능 플래그 필요 | 이 기계의 사용 기록 · 보안 문제 확인 못 함 | 위와 같음 |
| `claude plugin eval` | 공식 | 쓰임 수 확인 못 함 · 동작 점수 | Claude Code 와 함께 | manifest 의 `evals` 칸이 `experimental` 아래 | 플러그인 코드를 내 권한으로 실행, 모델 호출 비용. 플러그인 자체 코드는 격리하지 않는다고 문서가 밝힘 | 위와 같음 |
| count_tokens API | 공식 | 쓰임 수 확인 못 함 · 토큰(추정이라고 밝힘) | 지금 모델 모두 지원 | stable | 글을 Anthropic 에 보냄, API 키 필요 · 보안 문제 확인 못 함 | API 약관, 확인 못 함 |
| skills-ref | 규격 저장소 | 별 28,360(저장소 전체) · frontmatter 만 | 마지막 push 2026-11-04 | 시연용이라고 밝힘 | 로컬 · 보안 문제 확인 못 함 | Apache-2.0(고지 유지) |
| skill-validator | 비공식 | 별 283 · 토큰(o200k)과 줄 | push 2026-11-29 | v1.8.0 | 로컬. 링크 검사는 외부 HEAD 요청, 점수 매기기는 LLM 호출 · 공개된 보안 권고 0건 | MIT(고지 유지) |
| skillcheck | 비공식 | 별 25 · 줄과 토큰 어림, 기본값은 검색 요약으로 500줄 · 8,000토큰(원문 확인 못 함) | push 2026-12-21 | PyPI 「Production/Stable」 1.5.0. README 는 이름을 TraceMantle 로 적음 | 네트워크 없음이라고 밝힘 · 보안 문제 확인 못 함 | MIT(고지 유지) |
| skilllint | 비공식 | 별 7 · 토큰, 문턱 확인 못 함 | push 2026-12-22 | PyPI 「Alpha」 1.27.1 | 확인 못 함 | MIT(고지 유지) |
| waza (microsoft) | Microsoft, Anthropic 공식 아님 | 별 1,559 · 토큰, 기본 SKILL.md 500 · reference 1,000, 파일별 설정 가능 | push 2026-12-22 | 확인 못 함 | 사용 통계 전송이 기본으로 켜짐(끌 수 있음), 갱신 확인 요청 · 보안 문제 확인 못 함 | MIT(고지 유지) |

## 충돌과 빈 곳
- **5,000토큰 대 글자 수**: 이 기계의 기록이 있으면 표시 글 「skill content truncated for compaction」 앞의 글자 수를 세는 것이 가장 확실하다. 나는 작업 폴더 밖 기록을 읽지 않았다.
- **목차 문턱**: 100줄(best-practices)과 300줄(skill-creator)이 다르다.
- **린터를 고를 때**: 확인된 것 중 Claude 의 지금 토크나이저로 세는 린터는 없었다.
- **GSD**: 원 저장소를 믿을 수 없다는 글이 검색에 나와 사례에서 뺐다. 그 말의 진위는 확인하지 않았다.

### 조사 2 — open-researcher · R1 · 묶음 1

조사 결과입니다. 판정이나 추천은 없습니다.

- 확인한 날은 모두 2026-12-23 입니다.
- 공식 변경 기록의 맨 위 판은 2.1.356 으로, 주문이 준 기계 판과 같습니다. 레포가 이 기계 판을 적은 자리는 찾지 못했습니다. 레포에 적힌 것은 「확인한 판」 2.1.346 등입니다(RC4).
- 「」 안 인용은 받은 원문에서 글자를 대조한 것입니다. 작은 모델이 뽑아 준 인용은 그 줄에 「추출본」 이라 적었습니다.

```yaml
evidence:
  # 1. 부른 skill 의 본문
  - url: "https://code.claude.com/docs/en/skills#skill-content-lifecycle"
    supports: current
    claim: "압축 뒤 부른 skill 은 한도 안에서 다시 실린다. 「Claude Code re-attaches the most recent invocation of each skill after the summary, keeping the first 5,000 tokens of each. Re-attached skills share a combined budget of 25,000 tokens. Claude Code fills this budget starting from the most recently invoked skill, so older skills can be dropped entirely after compaction if you have invoked many in one session.」 이 문단의 주어는 Auto-compaction 이다. 아래 context-window 표는 자동 · 수동을 가르지 않는다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "2.1.356 (주문이 준 기계 판)", latest: "2.1.356"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/context-window#what-survives-compaction"
    supports: current
    claim: "표: 「Invoked skill bodies | Added back up to a per-skill and a total token limit; oldest dropped first」. 자르는 방향: 「Truncation keeps the start of the file, so put the most important instructions near the top of `SKILL.md`.」 지금 이 페이지에는 숫자가 없고 skills 페이지로 잇는다. 숫자의 정본은 skills 페이지다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills#skill-content-lifecycle"
    supports: current
    claim: "압축과 무관하게 같은 skill 을 다시 부르면: 「When Claude re-invokes a skill whose rendered content is identical to the copy already in context, Claude Code adds a short note that the skill is already loaded rather than a second copy of the content. When the rendered content differs, because the arguments changed or a dynamic context command produced new output, Claude Code appends the full content again.」 또 「Claude Code does not re-read the skill file on later turns」."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills#claude-stops-following-a-skill"
    supports: current
    claim: "압축으로 잘린 skill 을 되찾는 공식 방법: 「The conversation was compacted: invoke the skill again to restore its full content. After compaction, Claude Code can keep only the start of an invoked skill」. 다시 부르면 전체 본문이 실린다는 뜻이다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/releases/tag/v2.1.347"
    supports: current
    claim: "2.1.347 변경 기록(추출본): 「Improved compaction on Bedrock, Vertex and Foundry, and with telemetry off: Claude is told which skills were cut short, so that it can load them again」. 잘린 skill 을 모델에게 알리는 동작을 이 환경들로 넓힌 줄로 읽힌다. 다른 환경에서 언제부터 그랬는지 적은 줄은 찾지 못했고, 문서에도 이 알림의 설명이 없다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"
    supports: current
    claim: "압축 뒤 skill 관련 지난 변경(추출본). 2.1.119 「Fixed skills invoked before auto-compaction being re-executed against the next user message」 · 2.1.202 「Fixed re-invoking an already-loaded skill appending a duplicate copy of its instructions to context」 · 2.1.239 「Improved the reminder shown after compaction so a skill's original arguments are not re-run as a new request」 · 2.1.304 압축 뒤 skill 목록(설명)을 다시 보낸다(요약으로 받음)."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills"
    supports: current
    claim: "SKILL.md 크기 권고: 「Keep `SKILL.md` under 500 lines. Move detailed reference material to separate files.」 줄 수 권고이고, 압축 뒤 남는 양은 토큰(5,000)으로 정해진다. 둘을 잇는 환산은 문서에서 보지 못했다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # 2. Read 로 읽은 파일
  - url: "https://code.claude.com/docs/en/context-window#what-survives-compaction"
    supports: current
    claim: "표: 「Files Claude read or edited | On v2.1.345 or later, Claude gets the paths of up to five of the most recently modified files, so it can read them again」. 이어서 「If you see the `Referenced file` label and a file's name after compaction, Claude has only that file's path.」 지금 문서대로면 내용은 다시 실리지 않고 경로만 최대 다섯 온다. 토큰 · 크기 한도는 이 줄에 없다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "2.1.356 (주문이 준 기계 판)", latest: "2.1.356"}
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/releases/tag/v2.1.345"
    supports: alternative
    claim: "문서와 변경 기록이 맞물리지 않는 자리. 문서는 「경로만」 동작을 v2.1.345 부터라고 적는데, 2.1.345 릴리스 노트에서 그 변경을 적은 줄을 찾지 못했다(추출본 — 압축 관련 줄은 클라우드의 `/autocompact` 하나). 가까운 줄은 2.1.333 의 「Changed compaction so that uploaded files, downloads and saved tool results are no longer re-attached afterwards; Claude can read them again when it needs them」 이고, 대상이 Read 로 읽은 파일 전체는 아니다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/context-window"
    supports: alternative
    claim: "웹 검색 결과의 요약은 같은 공식 페이지의 다른 글을 보였다 — 「Right after compaction, Claude Code re-reads up to five of the files Claude has read or edited in the session, choosing the ones modified most recently.」 지금 받은 페이지에는 이 문장이 없다. 옛 판의 글로 보이나 시점은 확인하지 못했다. 같은 검색 결과의 비공식 소스 사본 글들은 파일 다섯 · 파일마다 5,000 · 합 50,000 토큰을 말하는데, 지금 받은 공식 페이지에는 이 파일 한도가 없다. 그 글들은 열어 보지 않았다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/context-window#what-survives-compaction"
    supports: both
    claim: "추론: 다섯 파일을 고르는 기준은 「most recently modified」 라, 고치지 않고 읽기만 한 reference 는 작업 중 고친 파일에 밀릴 수 있다. 문서는 reference 파일이나 플러그인 캐시 안의 파일을 따로 말하지 않는다. 재지 않았다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain

  # 3. CLAUDE.md · 규칙 · 메모리 · 작업 목록 · 계획
  - url: "https://code.claude.com/docs/en/context-window#what-survives-compaction"
    supports: current
    claim: "표의 나머지. 루트 CLAUDE.md 와 범위 없는 규칙 「Reloaded from disk」 · 자동 메모리 「Reloaded from disk」 · 시스템 프롬프트와 output style 「Both still apply」 · skill 설명 「Rebuilt from your current skills and reloaded. Requires Claude Code v2.1.304 or later」 · plan mode 로 쓴 계획 「Reloaded from disk」 · `paths:` 규칙과 하위 폴더 CLAUDE.md · `.claude/rules/` 는 「on demand」 로만 다시 실린다 · git 상태는 새로 읽는다 · 배경 명령과 배경 하위 agent 는 「Keep running」 이고 아직 도는 것을 모델에게 알린다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: current
    claim: "「Project-root CLAUDE.md survives compaction: after `/compact`, Claude re-reads it from disk and re-injects it into the session.」 대화로만 준 지시와 아직 다시 실리지 않은 on demand 파일은 사라질 수 있다. 메모리 색인은 세션 시작 때 「the first 200 lines or 25KB of `MEMORY.md`, whichever comes first」 가 실린다. 압축 뒤 다시 읽을 때도 같은 한도인지 적은 문장은 보지 못했다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/interactive-mode#task-list"
    supports: current
    claim: "작업 목록: 「Tasks persist across context compactions」. 다만 작업 도구가 있는 세션만이다 — 기본 제공은 「Opus 4.7, Sonnet 4.6, Haiku 4.5, and earlier models」 이고, 그 밖의 모델은 「the list stays empty unless you opt in with `CLAUDE_CODE_ENABLE_TODO_TOOLS=1`」 등이다. tools-reference 는 배경 세션과 클라우드 세션에서는 모든 모델에 제공된다고 적고, 이 기본값은 v2.1.268 부터라고 적는다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # 4. hook
  - url: "https://code.claude.com/docs/en/hooks-guide#re-inject-context-after-compaction"
    supports: current
    claim: "SessionStart 의 `compact` 매처가 있고 모델 맥락에 글을 넣는다. 「Use a `SessionStart` hook with a `compact` matcher to re-inject critical context after every compaction. Claude Code adds plain text your command writes to stdout to Claude's context.」 context-window 표도 같다: 「Claude Code runs them and adds their output to the compacted context」. 반면 「Context that hooks added earlier」 는 대화와 함께 요약된다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks#precompact"
    supports: current
    claim: "PreCompact 가 있다(매처 `manual` · `auto`, auto 는 idle compaction 포함). 출력은 모델 맥락에 바로 가지 않고 요약 지시가 된다: 「When a PreCompact hook exits 0 and doesn't block, Claude Code uses its stdout as instructions for the compaction summary. Keep that stdout under 10,000 characters per hook.」 종료 2 또는 `\"decision\": \"block\"` 으로 압축을 막을 수 있다. 입력은 `trigger` 와 `custom_instructions`."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks#postcompact"
    supports: current
    claim: "PostCompact 가 있다(2.1.76 추가 — 변경 기록 추출본). 용도는 「for example to log the generated summary or update external state」 이고 입력에 `compact_summary` 가 온다. 「PostCompact hooks have no decision control.」 모델 맥락에 글을 넣는다는 문장이 이 절에 없고, 맥락을 더할 수 있는 이벤트 목록(추출본)에도 PostCompact 는 없다. 레포 실측(RC1)과 어긋난다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks"
    supports: current
    claim: "hook 글의 크기 한도(추출본): `additionalContext` 등의 문자열과 일반 stdout 은 「capped at 10,000 characters」. 넘으면 파일로 저장되고 경로와 앞 2,000자까지의 미리보기만 간다(PreCompact stdout 은 예외로 잘린다). 한도는 문자열마다 따로 잰다."
    touches: []
    decides: [OQ2, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # 5. 압축 지시와 문턱
  - url: "https://code.claude.com/docs/en/how-claude-code-works#when-context-fills-up"
    supports: current
    claim: "「The summary keeps your requests and key code snippets, but detailed instructions from early in the conversation may be lost.」 바꾸는 법: 「add a \"Compact Instructions\" section to CLAUDE.md or run `/compact` with a focus」. costs 페이지의 예는 프로젝트 루트 CLAUDE.md 의 `# Compact instructions` 절이다. 이 밖에 PreCompact stdout 이 있다. 플러그인이나 skill 이 압축 지시를 싣는 다른 칸은 읽은 페이지에서 보지 못했다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/model-config#default-auto-compact-thresholds"
    supports: current
    claim: "기본 문턱: 1M 창이 기본인 지금 모델(Fable · Sonnet 5 이상 · Haiku 5.5 · Opus 4.7 이상)은 `auto` 가 400K 이고 「On `auto` at 400K, compaction runs at about 367K tokens.」 1M 으로 두면 「about 967K tokens」. 예외도 있다 — 시스템 프롬프트 · 도구 · 지시 파일이 요청마다 약 180K 를 넘거나 400K 를 넘긴 대화를 재개한 때 등. 확장 맥락 없는 Sonnet 4.6 · Opus 4.6 은 200K 경계. 400K 기본값은 v2.1.334 부터다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "2.1.356 (주문이 준 기계 판)", latest: "2.1.356"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/model-config#set-the-auto-compact-window"
    supports: current
    claim: "문턱을 정하는 자리(모두 100K 이상, 모델 창이 상한): `/autocompact 500k`(모델마다 `modelSettings` 에 저장) · 설정 `autoCompactWindow` · 실행 플래그 `--autocompact` · 환경 변수 `CLAUDE_CODE_AUTO_COMPACT_WINDOW`(가장 앞선다) · 하위 agent frontmatter 의 `autoCompactWindow`. 비율은 `CLAUDE_AUTOCOMPACT_PCT_OVERRIDE`. 끄기는 `autoCompactEnabled: false` · `DISABLE_AUTO_COMPACT` · `DISABLE_COMPACT`(전부)."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/settings-reference#idlecompaction"
    supports: current
    claim: "문턱에 닿지 않아도 압축될 수 있다. idle compaction 은 기본으로 켜져 있고, 1시간 캐시를 쓰는 대화가 200,000 토큰 이상이고 약 한 시간 비면 돈다(추출본). hook 에는 `auto` 로 온다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # 6. 하위 agent · context: fork
  - url: "https://code.claude.com/docs/en/sub-agents#resume-subagents"
    supports: current
    claim: "부모 압축의 영향: 「when the main conversation compacts, subagent transcripts are unaffected. They're stored in separate files.」 다만 부모가 붙인 이름은 마지막 압축 뒤의 것만 재시작을 넘긴다 — 「A name from before that compaction doesn't.」 그때는 agent ID 로 부른다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents#auto-compaction"
    supports: current
    claim: "하위 agent 도 자기 맥락에서 따로 압축된다: 「Compaction triggers as the subagent's own context approaches the auto-compact window」. 시작할 때 부모의 대화 · 부른 skill · 읽은 파일은 보지 못한다(대화를 복사하는 fork 는 예외). `skills` 칸의 skill 은 시작 때 전체 본문이 실린다(이름 32개까지, 추출본). 하위 agent 가 압축될 때 그 미리 실은 skill 이 어떻게 되는지는 문서에 없다. 2.1.323 부터 하위 agent 압축의 PreCompact · PostCompact · SessionStart hook 이 `agent_id` · `agent_type` 을 받는다(추출본)."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills#run-skills-in-a-subagent"
    supports: current
    claim: "`context: fork` skill 은 대화의 fork 가 아니라 새 하위 agent 다: 「The subagent doesn't see your conversation history, so the skill's instructions have to stand on their own.」 기본은 배경에서 돌고 결과만 대화에 온다. 기다리려면 `background: false`. 배경일 때는 도구가 준다. fork skill 의 본문이 부모의 5,000/25,000 한도에 드는지는 문서에 없다. 본문이 하위 agent 의 프롬프트로 가므로 들지 않는다고 짐작할 뿐이다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain

repo_claims:
  - id: RC1
    path: "shared/tests/fixtures/seamprobe/MEASUREMENT.md"
    anchor: "M3 | 압축 사슬"
    claim: "레포 실측(표 머리의 판은 2.1.252, 헤드리스 `claude -p`, 수동 `/compact`): PreCompact · SessionStart(compact) · PostCompact 세 stdout 이 「전부 압축을 넘어 모델 도달 3/3」. 지금 문서는 PostCompact 가 모델 맥락에 글을 넣는다고 말하지 않는다. 같은 파일의 이벤트 표도 PostCompact stdout 을 「stdout → user」 로 적어 실측과 다르다. 2.1.356 에서는 다시 재지 않았다."
    touches: []
    decides: [OQ3]
  - id: RC2
    path: "plugins/project-init/hooks/hooks.json"
    anchor: "\"PostToolUse\""
    claim: "`plugins/` 아래 hooks.json 은 이 하나뿐이고 PostToolUse 만 건다. SessionStart · PreCompact · PostCompact 를 거는 플러그인은 지금 없다. SKILL.md 와 agents/*.md 에서 `hooks:` 를 찾은 결과도 0건이다."
    touches: []
    decides: [OQ3]
  - id: RC3
    path: "docs/superpowers/specs/2026-09-02-seam-channel-verification-design.md"
    anchor: "`/compact` 에 `SessionStart matcher=compact`"
    claim: "레포는 압축 뒤 채널을 한 번 기각했다. SessionStart compact 는 수동과 자동 압축을 가르지 못해, 진행을 요청하지 않은 세션에도 「다음 단계 지시」 가 간다는 이유다. PreCompact 는 되지 않아서가 아니라 「새로 만들 값어치가 없다」 로 기각했다. 두 기각 모두 다음 단계로 넘기는 이음매를 두고 한 것이고, 하던 자리를 되찾는 용도를 따진 것은 아니다."
    touches: []
    decides: [OQ3]
  - id: RC4
    path: "plugins/spec-distill/dependencies.md"
    anchor: "확인한 판 — Claude Code 2.1.346"
    claim: "레포가 적은 Claude Code 의 「확인한 판」 은 세션 기록 칸 기준 2.1.296 – 2.1.327, Lookout 수집기 기준 2.1.346 이다."
    touches: []
    decides: []
  - id: RC5
    path: "tools/plain-language/token_boundary.py"
    anchor: "def boundary(lines, prof, body)"
    claim: "SKILL.md 의 앞 5,000토큰 경계가 몇째 줄인지 근사로 재는 도구가 이미 있다. 한글 음절 · 그 밖 비ASCII · ASCII 글자 수에 계수를 곱하고, 보수(cons)와 중앙(cent) 두 벌을 쓴다. 머리글은 실제 tokenizer 로 보정하지 않은 근사라고 밝힌다."
    touches: []
    decides: [OQ2]
  - id: RC6
    path: "plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh"
    anchor: "kill switch 목록 절이 압축 뒤 다시 붙는 앞 5,000토큰 안에서 시작한다"
    claim: "「이 절은 앞 5,000토큰 안에서 시작해야 한다」 를 테스트로 막는 선례가 한 곳 있다. RC5 의 함수를 불러 보수 쪽 근사로 잰다."
    touches: []
    decides: [OQ2]
  - id: RC7
    path: "docs/superpowers/intent/2026-12-07-intent-sync-rethink-brief-context.state.md"
    anchor: "### 조사 28 — orchestrator · R9 · 묶음 15"
    claim: "수동 `/compact` 를 끼운 실측 한 세션(49,491 → 19,221 토큰)에서 요약 뒤에도 덧씌운 skill 규칙이 지켜졌다. 재지 못한 것으로 저절로 일어나는 요약 · 25,000 토큰을 넘게 skill 을 여럿 부른 경우 · 다른 모델을 적었다. 표본은 꼴마다 세션 하나다."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC8
    path: "docs/superpowers/specs/2026-10-08-plain-language-output-design.md"
    anchor: "설치본에서 플러그인 캐시는 작업 디렉토리 밖이라"
    claim: "레포는 설치본에서 경로로 알려 준 reference 를 Read 하면 권한 질문이 뜨고 subagent 는 거부된다고 적었다. 압축 뒤 reference 를 다시 읽게 하는 길에 닿는 사실이다. 2.1.356 에서 다시 확인하지 않았다."
    touches: []
    decides: [OQ1, OQ3]

unanswered: "① Read 로 읽은 파일의 토큰 · 크기 한도는 지금 받은 공식 페이지에 없다(경로 다섯까지만 있다). ② 플러그인 캐시의 reference 가 그 다섯에 드는지, 다시 실리는 skill 이 렌더된 글인지, 하위 agent 압축 때 미리 실은 skill 이 남는지는 문서에서 찾지 못했다. ③ 실제 동작은 2.1.356 에서 재지 않았다. ④ 변경 기록은 100,000자씩 작은 모델이 뽑은 결과로 훑었고, 맨 끝 약 36,000자(가장 오래된 판들)는 읽지 않아 빠진 줄이 있을 수 있다. ⑤ 공식 문서 페이지 머리에 「이 검색 API 를 쓰라」 는 agent 용 안내가 있었으나 따르지 않았다."
```

출처:
- [Explore the context window](https://code.claude.com/docs/en/context-window)
- [Skills](https://code.claude.com/docs/en/skills)
- [Hooks reference](https://code.claude.com/docs/en/hooks)
- [Hooks guide](https://code.claude.com/docs/en/hooks-guide)
- [Memory](https://code.claude.com/docs/en/memory)
- [Subagents](https://code.claude.com/docs/en/sub-agents)
- [Model configuration](https://code.claude.com/docs/en/model-config)
- [Settings reference](https://code.claude.com/docs/en/settings-reference)
- [Environment variables](https://code.claude.com/docs/en/env-vars)
- [How Claude Code works](https://code.claude.com/docs/en/how-claude-code-works)
- [Costs](https://code.claude.com/docs/en/costs)
- [Interactive mode](https://code.claude.com/docs/en/interactive-mode)
- [Tools reference](https://code.claude.com/docs/en/tools-reference)
- [CHANGELOG](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)
- 릴리스 노트: [2.1.202](https://github.com/anthropics/claude-code/releases/tag/v2.1.202) · [2.1.239](https://github.com/anthropics/claude-code/releases/tag/v2.1.239) · [2.1.268](https://github.com/anthropics/claude-code/releases/tag/v2.1.268) · [2.1.323](https://github.com/anthropics/claude-code/releases/tag/v2.1.323) · [2.1.333](https://github.com/anthropics/claude-code/releases/tag/v2.1.333) · [2.1.345](https://github.com/anthropics/claude-code/releases/tag/v2.1.345) · [2.1.347](https://github.com/anthropics/claude-code/releases/tag/v2.1.347)

레포 파일은 모두 /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/skill-size-compaction/ 아래의 상대경로입니다.

## R2

### 지금 이해
S2 로 본문 20,000자 안, S3 으로 안내만이 정해졌다. pstack 과 matt pocock 의 설치본을 읽었다 — 둘 다 SKILL.md 가 작고(가장 큰 것 16,148 · 12,594바이트), 나누는 자리가 다르다. 압축 뒤 잘린 본문을 되찾는 장치는 두 곳 다 찾지 못했다.
(경로 a 로 확인 · 질문은 경로 b)
조사 호출 3/60 · 이 라운드 본체 직접 1
밀린 질문 3개 — 압축 뒤 자리 찾기(OQ3, 나누는 방식에 기댄다) · 순서(OQ4) · 모델 짐작에 기댄 추천 수락 둘의 되묻기

### 다음 결정
OQ1: 무엇으로 나누나 · 추천: 갈래로 나누고 기본은 단계 파일
OQ5: quality-pipeline 이 도중에 압축되면 이어 가나 · 추천: 이어 간다
OQ6: 다 됐다는 확인에 실제 압축을 넣나 · 추천: 큰 넷만

### 질문
(1) 나누는 방식 — 「단계 파일 + 필요할 때만 skill」 — 모든 실행이 쓰는 글은 본문, 단계 글은 파일, 따로 불릴 일만 skill · 「단계 파일만」 · 「작은 skill 여럿」
(2) qg 도중 압축 — 「이어 간다」 · 「처음부터 다시 돈다」
(3) 완료 확인 — 「큰 넷만 실제 압축」 · 「여덟 모두 실제 압축」 · 「글자 수만」

### 답
→ S5 (나누는 방식) · S6 (qg 도중 압축) · S7 (완료 확인)

### 조사 5 — orchestrator · R2 · 묶음 3

- 웹 항목 — pstack 0.15.51(설치본의 skills/poteto-mode) — 본문 11,426바이트는 규칙과 플레이북 이름만 갖고, 일에 맞는 `playbooks/<이름>.md` 하나를 열어 「Copy its steps into the todolist tool first」. autopilot-full 은 한 시간마다 「re-reads this playbook from trunk and fixes drift」. 멈출 때는 이어 갈 메모를 파일로 쓴다(pause-safely 4) — 확인 2026-12-23
- 웹 항목 — mattpocock-skills 1.3.1(설치본의 skills/productivity/writing-for-agents) — 「Branching is the cleanest disclosure test: inline what every branch needs, and push behind a pointer what only some branches reach.」 · 별도 skill 은 「split off a model-invoked skill when you have a distinct leading word … or another skill must reach it」 이고 늘 실리는 설명 값을 낸다 · 가리키는 문장이 약하면 읽지 않으므로 문장을 먼저 날카롭게 한다 · 뒤 단계를 숨기는 나누기는 진짜 맥락 경계(넘김 · 하위 agent)에서만 듣는다 — 확인 2026-12-23
- 웹 항목 — mattpocock-skills 1.3.1(설치본의 skills/engineering/ask-matt/PHASE-BOUNDARIES.md) — 「Compacting mid-phase makes the agent lose the thread.」 압축은 단계 경계에서 고른다 — 확인 2026-12-23

## R3

### 지금 이해
나누기로 한 일 다섯은 모두 로드맵 승인을 거쳐 지휘자까지 갔고, 하나짜리로 고른 여섯은 모두 지휘자 없이 설계로 갔다(다른 세션이 feature/single-spec-conductor 에서 고치는 중). 본문이 20,000자 안이어도 통째로 안 붙는 압축이 이 기계에서 있었다 — 2.1.344 까지 192번 중 69번, 2.1.345 부터는 106번 중 0번.
(경로 a 로 확인 · 질문은 경로 b)
조사 호출 5/60 · 이 라운드 본체 직접 1
함께 띄운 조사: 6 blind-spot-prober(필수) · 7 repo-researcher(skill 마다 압축에 잃는 것) — 서로 기대지 않는다. 묶음 4. 본체 직접 조사는 조사 8 · 묶음 5.
밀린 질문 2개 — 작업 덩어리와 순서(OQ4) · 모델 짐작에 기댄 추천 수락 둘의 되묻기
줄인 사실 4개
- 정정: 라운드 2 에 S2 의 설명으로 적은 「어느 한도가 걸려도 본문이 통째로 남는다」 는 항상 참이 아니다. 크기와 무관하게 안 붙는 경우가 있다.
- 본문이 안 붙은 지휘 구간 열(세션 하나)에서도 모델은 지시서를 다시 읽고 일했다. 세션 하나라 일반화하지 않는다.
- 설계문서 69개(2026-11-14 부터) 모두 리뷰 엔진과 함께 나온 기록이 있다. 리뷰를 끝까지 마쳤는지는 하나씩 보지 않았다.
- 재개한 세션에서만 안 붙는다는 바깥 보고(#94564)의 조건은 이 기계 기록에서 가리지 못했다.

### 다음 결정
OQ3: 압축 뒤 하던 자리를 되찾는 방법 · 추천: 글로만
OQ5: qg 가 이어 갈 때 기록을 어디까지 믿나(S6 의 두 조건이 한 경우에 부딪친다) · 추천: 코드가 돌기 전까지만
OQ8: 완료 확인의 조건 · 추천: 대조와 어려운 경우 둘
OQ7: 넘어감의 빈틈 셋을 이번에 고치나 · 추천: 이번에 고친다

### 질문
(1) 되찾는 방법 — 「글로만」 · 「훅으로 알리기」
(2) qg 기록 — 「코드가 돌기 전까지만」 · 「끝까지 잇고 밝히기」 · 「늘 처음부터」
(3) 확인 조건 — 「대조와 어려운 경우 둘」 · 「대조만」 · 「더하지 않음」
(4) 빈틈 셋 — 「이번에 고친다」 · 「이슈로 남긴다」

### 답
→ S9 (되찾는 방법) · S10 (qg 기록) · S11 (확인 조건) · S12 (끊기는 곳)

### 조사 6 — blind-spot-prober · R3 · 묶음 4

# blind-spot premortem: skill 크기와 압축 (확인 2026-12-23)

claims_contract 를 받았다. 레포는 이 worktree 의 파일만 읽었고, 실행 도구가 없어 압축 · 테스트 · 글자 수는 직접 재지 않았다. 「상태 파일」은 `docs/superpowers/intent/2026-12-23-skill-size-compaction-brief-context.state.md` 다. GitHub · arXiv · SLSA 는 WebFetch 요약 모델을 거쳐 글자 대조를 못 했다. 아래에서 「추론」이라 적은 것은 출처에 없는 내 말이다.

## 이미 고른 것에 닿는 것 (영향 큰 순)

| # | 닿는 선택 | 무엇이 걸리나 | 세기 |
|---|---|---|---|
| 1 | S6 qg 이어 간다 + 검사받는 코드가 기록을 못 고친다 | 지금 설계는 「검사받는 코드가 세션 폴더와 임시 폴더를 고칠 수 있다」를 전제로 대화를 믿을 자리로 쓴다. 같은 권한으로 도는 코드 옆의 보통 파일로는 두 조건이 함께 서지 않는다. | 강함 |
| 2 | S2 20,000자 안이면 「어느 한도가 걸려도 본문이 통째로 남는다」 | 이 문장은 그대로는 참이 아니다. 세션을 재개한 뒤의 압축에서는 크기와 무관하게 하나도 안 붙는다는 재현 보고가 있고, 합계 한도에서도 오래된 skill 이 통째로 빠진다. | 강함 |
| 3 | S7 여덟 모두 실제 압축 | 지금 이 기계의 최근 한도(60,000자)에서는 여덟 중 여섯이 고치기 전에도 통째로 남는다. 고치기 전 대조가 없으면 통과가 나눈 덕인지 알 수 없다. | 강함 |
| 4 | S2 + S5 여덟을 단계 파일로 | 같은 이유로, 60,000자 한도에서는 그 여섯의 단계 글이 지금은 남고 나눈 뒤에는 사라진다. 20,000자 한도에 대한 보험을 사면서 최근 관찰된 한도에서는 손해를 보는 셈이다. | 중간~강함 |
| 5 | S3 안내만 | 막지 않기로 한 것은 그대로 두더라도, 「무엇을 재나」가 비어 있다. 파일로 재면 통과하고 실린 글로는 넘는 skill 이 이미 있다. | 중간 |

선택을 통째로 뒤집을 근거는 찾지 못했다. 1 은 S6 의 두 조건 중 하나를 좁혀 다시 물을 만하고, 2 는 S2 에 붙은 설명 문장을 고칠 만하다.

```yaml
hidden_assumptions:
  - assumption: "qg 의 끝난 단계 결과를 어딘가에 적으면, 이어 가면서도 검사받는 코드가 못 고치게 할 수 있다"
    why_risky: "차등 테스트와 e2e 는 검사받는 코드를 호스트 권한으로 돌린다(repo RC1 · RC2). 같은 사용자로 도는 코드는 세션 폴더도 임시 폴더도 고칠 수 있어, 해시나 서명을 옆 파일에 두어도 함께 고쳐진다(추론). 지금은 값을 대화에 들고 있어 막는데, 압축이 지우는 것이 바로 그 자리다. 파일에서 다시 읽게 하면 「판정 펜스는 세션 폴더를 다시 읽지 않는다」는 판정 규칙과 AC18 테스트를 뒤집게 되어 「동작 그대로」와도 부딪힌다. 단계마다 위험도 다르다. 리뷰 줄은 레포 코드가 돌기 전에 나오지만, 적어 둔 파일은 그 뒤 코드가 도는 동안 노출된다."
    evidence:
      - url: "https://slsa.dev/spec/v1.0/requirements"
        supports: current
        claim: "빌드 쪽 표준은 같은 문제를 권한 분리로 푼다. 기록을 보증하는 비밀은 사용자가 정한 단계가 도는 환경에서 닿을 수 없어야 하고, 기록의 칸은 신뢰된 제어면이 만들거나 검증해야 한다. qg 에는 그 분리가 없다(뒤 문장은 레포를 읽은 추론)."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed
  - assumption: "본문이 20,000자 안이면 압축 뒤 통째로 남는다"
    why_risky: "크기는 여러 조건 중 하나일 뿐이다. (가) skill 을 부른 프로세스와 압축이 도는 프로세스가 다르면(재개) 아무 skill 도 다시 붙지 않는다고 한다. (나) 합계 한도가 약 100,000자인 구간에서는 20,000자짜리가 다섯이면 찬다. 이 레포는 의도 맞추기부터 계획까지 같은 턴에 잇도록 만들어져(repo RC5) 한 세션에 여섯 이상 부르기 쉽고, 먼저 빠지는 것은 가장 먼저 부른 부모 skill(지휘자 등)이다(추론). 여덟을 다 고쳐도 이 두 경우는 그대로 실패한다."
    evidence:
      - url: "https://github.com/anthropics/claude-code/issues/94564"
        supports: current
        claim: "열린 이슈. 2.1.301 재현: 같은 프로세스에서 압축하면 다시 붙고, --resume 한 프로세스에서 압축하면 붙지 않는다. 수동 · 자동은 가르는 조건이 아니다. 다른 보고자의 압축 15번에서는 0.2~5.6시간 전에 부른 것이 21/21, 8.7~26.5시간 전에 부른 것이 0/12 였다. 2.1.319 · 2.1.325 에서도 확인 보고가 있다. 원인 분석은 한 사람이 압축된 코드를 읽은 것이다. 2.1.356 에서의 동작은 확인하지 못했다."
        touches: []
        decides: [OQ3]
        source_kind: secondary
        checked_at: "2026-12-23"
        version: {used: "2.1.301 재현, 2.1.325 확인 보고", latest: "2.1.356"}
        certainty: uncertain
      - url: "https://code.claude.com/docs/en/skills"
        supports: current
        claim: "합계 예산은 최근에 부른 skill 부터 채우고, 한 세션에 많이 부르면 오래된 skill 은 압축 뒤 통째로 빠질 수 있다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed
      - url: "https://github.com/anthropics/claude-code/issues/117522"
        supports: current
        claim: "남는 합은 약 100,000자 또는 300,000자다. 한 번 빠진 skill 은 Skill 도구로 다시 부를 때까지 뒤 압축에서도 빠져 있다."
        touches: []
        decides: [OQ3]
        source_kind: secondary
        checked_at: "2026-12-23"
        certainty: uncertain
  - assumption: "압축 뒤 단계 파일을 다시 읽으라는 말을 본문에 두면 모델이 다시 읽는다"
    why_risky: "본문이 붙지 않은 경우에는 그 말도 함께 없다. 붙은 경우에도 읽기는 모델의 선택이고, 요약이 「이미 읽고 진행 중」이라고 적으면 안 읽을 수 있다(추론). 안 읽은 것은 오류로 드러나지 않는다. 단계 한가운데서 압축되면 지금 쓰던 파일이 사라지므로 「단계에 들어설 때 읽는다」는 규칙만으로는 그 경우가 빈다. 이 기계 기록의 잘린 뒤 다시 읽은 비율은 38/217 · 70/121 · 11/93 · 17/71 이었다(상태 파일 RC24, 이미 끝난 skill 도 분모에 있어 하한이다)."
    evidence:
      - url: "https://wenbo97.github.io/prompt-context-patterns/guides/reference-reading/"
        supports: current
        claim: "읽기 의무를 적는 것은 빠뜨린 읽기를 점검하기 쉽게 할 뿐 따름을 보장하지 않는다. 잰 값은 없는 개인 글이다."
        touches: []
        decides: [OQ3]
        source_kind: secondary
        checked_at: "2026-12-23"
        certainty: uncertain
      - url: "https://github.com/obra/superpowers/pull/2565"
        supports: alternative
        claim: "반대 근거. 짧은 평가에서는 단계 파일(fix-loop.md)을 10/10 읽었다. 다만 PR 은 짧고 깨끗한 맥락이 긴 세션의 실패를 재현하지 못한다고 밝히고, skill 이 통째로 빠지는 경우는 고치지 못한다고 적는다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed
  - assumption: "글의 자리만 옮기면 동작은 그대로다"
    why_risky: "한 글에 함께 있던 제약이 여러 파일로 흩어지면 빠뜨릴 자리가 생긴다. qg 처럼 정해진 모양의 줄을 단계 사이로 나르는 절차가 그 부류에 가깝다(추론). 겹친 설명을 합치는 일도, 그 겹침이 준수를 떠받치고 있었다면 동작 변경이다."
    evidence:
      - url: "https://arxiv.org/html/2606.11543"
        supports: both
        claim: "과제 82개에서 나눈 배치는 46.1%, 한 파일은 42.0% 통과로 평균은 조금 낫다(차이 +4.1%, 95% 구간 ±6.0%). 과제별로는 23승 44무 15패다. 정확한 산출물이 필요한 과제 하나는 5/5 에서 2/5 로 떨어졌다. 저자들은 제약이 많은 과제에서 제약을 파일로 흩으면 누락 위험이 있다며 한 파일 배치를 권한다. 모델 구성 하나의 결과다."
        touches: []
        decides: [OQ4]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed
      - url: "https://raw.githubusercontent.com/obra/superpowers/HEAD/RELEASE-NOTES.md"
        supports: current
        claim: "v6.2.0 에서 한 절을 통째로 지웠더니 시간 압박 아래 테스트 먼저 쓰기가 측정될 만큼 나빠져, 그 내용을 다른 표로 옮겼다. 옮기기가 아니라 삭제의 사례이고, 「겹친 설명은 합친다」에 닿는다."
        touches: []
        decides: [OQ4]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed
  - assumption: "20,000자는 SKILL.md 를 재면 알 수 있다"
    why_risky: "한도는 치환이 끝난 글에 걸린다. 플러그인 루트가 절대 경로로 바뀌므로 설치 경로와 판 문자열의 길이에 따라 사용자마다 다르다. intent-sync 는 파일 본문 19,837자인데 실린 글은 20,519자였다(상태 파일 RC22 · RC29). 자리표시가 없는 skill 은 인자가 글 맨 끝에 붙으므로, 조금만 넘어도 문서 경로 같은 인자부터 잘린다(뒤 절은 추론)."
    evidence:
      - url: "https://code.claude.com/docs/en/skills"
        supports: current
        claim: "본문에 자리표시가 없으면 인자는 「ARGUMENTS: <입력>」으로 skill 글 끝에 붙는다. 플러그인 루트 변수는 본문에서 치환된다. 압축 뒤에는 글의 앞부분만 남을 수 있다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed
failure_modes:
  - mode: "완료 확인이 모두 초록인데 실제 작업에서는 그대로 끊긴다"
    trigger: "새 세션에서 skill 을 바로 부르고 압축을 한 번 일으켜 확인할 때. 최근 한도가 60,000자라 여섯은 고치기 전에도 통과하고, 재개 · skill 여섯 이상 · 단계 한가운데 압축 · 두 번째 압축은 시험되지 않는다."
    evidence:
      - url: "https://github.com/obra/superpowers/pull/2565"
        supports: current
        claim: "20,000자로 잘린 옛 본문 · 온전한 옛 본문 · 고친 본문이 모두 10/10 으로 통과했다. 저자는 이 평가가 버그의 재현이 아니라 장치가 도는지 보는 회귀 확인이라고 밝힌다."
        touches: []
        decides: [OQ4]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed
  - mode: "qg 를 되찾으려고 다시 부른 것이 끝난 단계의 기록을 지운다"
    trigger: "본문이 안 붙어 모델이 공식 안내대로 skill 을 다시 부를 때. 본문 첫머리가 진입 단계이고 P2 가 앞 실행 파일을 지운다(repo RC3). 이어 가기와 새 실행을 가르는 신호가 없다. 세션이 재개돼 id 가 바뀌면 세션 id 로 이름 지은 폴더에서 기록을 찾지도 못한다(repo RC4)."
    evidence:
      - url: "https://code.claude.com/docs/en/skills"
        supports: current
        claim: "압축된 뒤 skill 을 안 따르면 다시 불러 전체 본문을 되찾으라고 안내한다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed
  - mode: "이어 갔지만 낡은 결과나 판단이 빠진 결과로 판정한다"
    trigger: "압축과 재개 사이에 커밋이 바뀌었거나, 기록이 「끝났다」만 담고 왜 그렇게 정했는지(받은 답 · 건너뛴 이유 · 뒤 단계가 쓸 값)를 담지 않을 때."
    evidence:
      - url: "https://upd.dev/skills/obra-superpowers/issues/2267"
        supports: current
        claim: "superpowers 의 진행 기록은 완료만 적어, 앞 작업이 알아낸 것을 뒤 작업이 쓰는 경우 압축 뒤 이어 갈 수 없다는 이슈 보고. 미러 사이트로 봤다."
        touches: []
        decides: [OQ3]
        source_kind: secondary
        checked_at: "2026-12-23"
        certainty: uncertain
  - mode: "다른 브랜치의 수정이 나누기 도중 사라진다"
    trigger: "한 브랜치가 절을 새 파일로 옮기고 다른 브랜치가 원래 자리의 그 절을 고칠 때. 옛 파일에서 충돌이 나고, 「지웠다」 쪽을 고르면 수정이 새 파일에 안 옮겨진다(추론). 열린 PR #496 이 큰 파일 일곱을 고치는 중이고(상태 파일 RC30), qg-rethink E5 는 qg 기능 자체를 걷거나 바꾸므로 먼저 나누면 버릴 글을 옮기게 될 수 있다."
    evidence:
      - url: "https://git-scm.com/docs/merge-strategies"
        supports: current
        claim: "기본 병합 전략은 파일 이름 바꾸기는 다루지만 감지한 복사는 쓰지 않는다. 파일 사이로 옮긴 글에 대한 처리는 이 문서에 적혀 있지 않다."
        touches: []
        decides: [OQ4]
        source_kind: primary
        checked_at: "2026-12-23"
        certainty: confirmed
  - mode: "나눈 뒤 테스트가 초록이지만 더는 아무것도 지키지 않는다"
    trigger: "「이 글이 SKILL.md 에 없다」를 보는 테스트는 그 절이 파일로 옮겨 가면 늘 통과한다(repo RC6). 금지 문장이 새 파일에 다시 들어와도 못 잡는다. 옮기는 PR 마다 겨냥 파일을 함께 넓혀야 한다."
    evidence: []
  - mode: "단계 파일을 읽는 순간 권한 질문이 뜨거나 거부된다"
    trigger: "설치본의 플러그인 폴더가 작업 폴더 밖일 때(repo RC7). 나눌수록 Read 횟수와 압축 뒤 다시 읽기가 늘어 이 질문도 는다. 개발 worktree 에서만 확인하면 보이지 않는다. 지금 판에서도 그런지는 확인하지 못했다."
    evidence: []
confidence: 0.8
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "before 지문 파일은 리포 안에 있어 띄운 앱이 고쳐 쓸 수 있고, 리포 밖에 남는 것은 이 값뿐이다"
    line: 1028
    claim: "대화가 믿을 자리라는 것이 의도된 설계다. 차등 테스트가 리뷰 대상 코드를 호스트 권한으로 돌린다고도 적혀 있다(961~962줄)."
    touches: []
    decides: [OQ3]
  - id: RC2
    path: "plugins/quality-gates/tests/test_verdict_no_reread.sh"
    anchor: "tamper_session"
    line: 92
    claim: "검사받는 코드의 대역이 임시 폴더의 합성 결과를 지우고 세션 폴더의 차등 · 범위 파일을 고쳐도 판정이 받은 줄로만 정해지는지 본다(AC18). README 한계(524줄)도 수치를 레포 코드가 돌기 전 또는 만든 직후에 읽어 지킨다고 적는다. 결과를 파일에서 되살리는 설계는 이 성질을 다시 정해야 한다."
    touches: []
    decides: [OQ3]
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "Every run then starts without the previous run's"
    line: 91
    claim: "P2 펜스(79~84줄)는 다시 부를 때마다 앞 실행의 임시 폴더와 차등 · 의도 · 범위 · e2e · 리뷰 diff 파일을 지운다. result.md 에 판정이 있으면 폴더를 새로 만든다."
    touches: []
    decides: [OQ3]
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "a resumed session gets a new id"
    line: 100
    claim: "재개한 세션은 id 가 바뀐다고 이 파일이 적고, 그때 새 id 로 P2 를 다시 돌게 한다. 상태 폴더 이름이 세션 id 라 앞 기록은 옛 이름의 폴더에 남고, setup-qg.sh 는 이 세션의 id 와 다른 id 를 거부한다(198줄)."
    touches: []
    decides: [OQ3]
  - id: RC5
    path: "plugins/spec-distill/references/proceed-gate.md"
    anchor: "이어 가는 게이트"
    line: 21
    claim: "의도 맞추기 → 컨텍스트 쌓기 → brainstorming 또는 로드맵 잡기, spec 리뷰 → 계획 또는 지휘자가 같은 턴에 다음 skill 을 부르게 되어 있다(21~30줄). 한 세션에 skill 이 쌓이는 것이 기본 흐름이라 합계 한도가 실제로 닿을 수 있다. 실제 세션의 skill 수는 세지 않았다."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "plugins/quality-gates/tests/test_differential_procedure.sh"
    anchor: "R24 · K-3: SKILL 어디에도 메모 경로 자리표시가 없다"
    line: 45
    claim: "SKILL.md 한 파일만 세어 0 이면 통과하는 확인의 실례다. test_critiquing_artifacts_skill.sh 51 · 185 · 189줄, test_lowered_gate_wiring.sh 42 · 55 · 60줄도 SKILL.md 나 그 절만 보는 부재 확인이다. 글이 새 파일로 가면 그 파일은 보지 않는다. 전체 수는 세지 않았다."
    touches: []
    decides: [OQ4]
  - id: RC7
    path: "docs/superpowers/specs/2026-10-08-plain-language-output-design.md"
    anchor: "설치본에서 플러그인 캐시는 작업 디렉토리 밖이라"
    line: 79
    claim: "경로로 알려 준 reference 를 읽으면 권한 질문이 뜨고 subagent 는 거부된다고 적혀 있다. 2.1.356 에서는 확인하지 않았다."
    touches: []
    decides: [OQ3]
  - id: RC8
    path: "plugins/spec-distill/references/conducting.md"
    anchor: "압축이나 비우기 뒤에는 읽은 것으로 치지 않는다"
    line: 11
    claim: "압축 뒤 다시 읽으라는 규칙이 Read 로 읽는 파일 안에 있다(conducting-resume.md 77줄도 같다). 압축 뒤에는 그 규칙의 글도 사라진다. 새로 나눌 때 이 꼴을 본뜨면 같은 구멍을 물려받는다."
    touches: []
    decides: [OQ3]
  - id: RC9
    path: "docs/superpowers/intent/2026-12-23-skill-size-compaction-brief-context.state.md"
    anchor: "2.1.347~2.1.354 는 60,000자 41건"
    line: 339
    claim: "이 기계에서 최근 판의 잘린 본문은 모두 60,000자다. 347줄의 크기와 견주면 여덟 중 quality-pipeline(114,888)과 spec-review(70,252)만 넘고 나머지 여섯은 지금도 통째로 든다. 선택 S2 · S5 · S7 의 이득과 확인 방법에 함께 닿는다."
    touches: []
    decides: [OQ4]
```

## 열린 결정에 남기는 질문

**OQ3 (자리 되찾기)**
- 본문이 하나도 안 붙은 경우에 무엇이 모델을 깨우나. 본문 안의 규칙으로는 안 된다. 압축을 넘는다고 공식 문서가 적는 것은 루트 CLAUDE.md 와 SessionStart(compact) 훅 출력 등이다(상태 파일 조사 2). 레포는 그 훅을 다른 용도로 한 번 기각했다(상태 파일 조사 1 의 RC16).
- qg 에서 이어 가기와 새 실행을 무엇으로 가르나. 기록은 어느 커밋 · 어느 범위의 것인지도 담아야 한다.
- S6 의 「못 고친다」가 막는 것인가, 고친 것을 알아채는 것인가, 아니면 검사받는 코드가 돈 뒤의 단계는 다시 도는 것인가. 셋은 비용이 다르고 사용자가 고른 문장만으로는 정해지지 않는다.

**OQ4 (덩어리와 순서)**
- 이득의 크기가 skill 마다 다르다. 지금 한도에서도 잃는 것은 quality-pipeline 과 spec-review 둘이고, 나머지 여섯은 20,000자 한도로 돌아갈 때의 보험이다. 「큰 넷부터」 순서가 이 차이와 맞는지 볼 만하다.
- qg 는 글 나누기와 이어 가기(새 동작)를 한 PR 에 섞으면 어느 쪽이 동작을 바꿨는지 가리기 어렵다(추론).

**완료 확인(S7)에 빠진 조건**: 고치기 전 본문으로 같은 시험을 한 대조 · 재개 뒤 압축 · skill 여섯 이상 부른 뒤 압축 · 단계 한가운데 압축 · 설치본에서의 Read.

## 확인하지 못한 것
- 재개 뒤 아무 skill 도 안 붙는 문제가 2.1.356 에서도 그런지. 가장 먼저 재 볼 값이다. 맞으면 S2 만으로는 첫째 목적을 이루지 못한다.
- 20,000자와 60,000자를 가르는 조건.
- 압축 뒤 절차를 실제로 빠뜨린 devbrew 사례. 기록에 없다.
- PR #496 과 두 로드맵 에픽의 지금 상태. git 을 볼 수 없었다.

### 조사 7 — repo-researcher · R3 · 묶음 4

레포 루트: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/skill-size-compaction (아래 `path` 는 이 루트 기준 상대경로). 읽기만 했고 아무것도 돌리거나 고치지 않았다. 아래는 전부 글과 코드를 읽어 얻은 것이고, 실제 압축을 일으켜 재지는 않았다.

```yaml
repo_claims:
  # ── quality-pipeline ──
  - id: RC1
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "rm -f \"$RD/differential.yaml\" \"$RD/differential-not-counted.md\" \"$RD/verdict.out\" \"$RD/intent.md\""
    line: 83
    claim: "(c) 다시 부르면 처음부터 돈다. P2 펜스가 진행 중 파일을 지운다 — run-tmp.txt 가 가리키는 실행 임시 폴더(RV) 전체, 의도 · 범위 · 리뷰 트리 · 차등 · e2e · 게시 파일, `review-i*` 전부. result.md 에 `## 판정` 이 있으면 --ensure 없는 setup 이 세션 폴더째 다시 만든다. 이어 가는 갈래는 이 펜스에 없다."
    touches: []
    decides: [OQ3]
  - id: RC2
    path: "plugins/quality-gates/scripts/setup-qg.sh"
    anchor: "rm -rf -- \"./.claude/quality-gates/${SESSION_ID:?}\""
    line: 302
    claim: "세션 폴더를 지우는 구현이다. --ensure 이고 result.md 가 있으면 잠금 자리 파일만 다시 쓰고 exit 0(L267-271)이라 폴더가 남고, 그 밖에는 폴더를 지우고 result.md 뼈대부터 다시 만든다. `--session-id` 가 환경의 세션 id 와 다르면 아무것도 쓰지 않고 `이 세션의 id: <id>` 를 알려 준다(L196-199)."
    touches: []
    decides: [OQ3]
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "뒤의 펜스(Step 3 의 칸 사본 · 응답 사본 · 대조, Step 3.5 · Step 3.9 · Step 4 · Step 4.5)는 그 경로를 글자 그대로 들고 간다"
    line: 375
    claim: "(a)(b) 리뷰어 응답 · 지적 목록 · 합성 결과는 디스크(RV 폴더)에 있고 RV 경로도 세션 폴더의 run-tmp.txt 에 적힌다. 그러나 뒤 펜스는 경로를 대화에서 옮겨 적는다. 이 SKILL 에서 run-tmp.txt 를 읽는 펜스는 폴더를 지우는 둘(P2 L79 · 실행 임시 폴더 지우기 L1450)뿐이다."
    touches: []
    decides: [OQ3]
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "판정 펜스는 세션 폴더를 다시 읽지 않는다"
    line: 1147
    claim: "(b) 최종 판정은 앞 펜스들이 낸 `qg-verdict-args:` 줄(리뷰 · 되올린 뒤 리뷰 · 차등 · 범위 · e2e)을 모델이 대화에서 그대로 옮겨 넣어야 만들어진다. L1151 은 줄을 「그 줄을 낸 펜스의 출력에서만」 가져오고 요약의 글에서 다시 만들지 말라고 한다. 되올리기 자리가 비면 exit 4 로 판정 없이 멈춘다(L1190). 이 금지는 R24 규칙이고 `tests/test_verdict_no_reread.sh` 가 지킨다(L1664 표)."
    touches: []
    decides: [OQ3]
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "지문이 낸 `sha256: <값>` 줄의 값은 이 대화 안에 들고 있다가 E3 의 `compare` 에"
    line: 1027
    claim: "(b) e2e 앞 지문의 해시는 일부러 대화에만 둔다. 지문 파일이 레포 안에 있어 띄운 앱이 고쳐 쓸 수 있기 때문이다. 디스크로 옮기면 이 보호와 부딪힌다."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**P0 — project_dir.** Once, frozen for the turn: `project_dir=$(pwd)`"
    line: 58
    claim: "(b) project_dir(범위 모드면 `review_tree:` 경로)은 한 번 정하고 다시 도출하지 말라고 한다. 바뀐 파일 수 · 기준선 격하 값도 「for the turn」 으로 들고 간다(L325-326). 범위 모드의 경로는 review-tree.txt 에도 남는다."
    touches: []
    decides: [OQ3]
  - id: RC7
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "경로를 기억해 두고 실행이 끝날 때까지 같은 메모를 쓴다(R6)"
    line: 42
    claim: "(b) 차등 테스트의 메모 폴더 경로, `scope0` 와 기준선 커밋(L75), 차등 결과 줄(L281)을 대화에 들고 간다. D1 은 기억한 스코프 · 기준선이 스코프 파일과 다르면 `axis=mismatch` 로 비교를 판정에서 뺀다(L102-105)."
    touches: []
    decides: [OQ3]
  - id: RC8
    path: "plugins/quality-gates/scripts/qg-worktree.sh"
    anchor: "memo=$(mktemp -d \"${TMPDIR:-/tmp}/qg-memo.XXXXXX\")"
    line: 315
    claim: "(a) 메모 폴더 이름은 무작위이고 스크립트는 경로를 stdout 으로만 낸다. 행 파일은 디스크에 남지만 memo-init 은 그 경로를 세션 폴더에 적지 않는다. 대화에서 경로를 잃으면 다시 도출할 값이 없다."
    touches: []
    decides: [OQ3]

  # ── artifact-critique ──
  - id: RC9
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "병합 원본 `merged-t<T>-r<R>.yaml` 에 쓰고(`T` 는 대상 번호"
    line: 269
    claim: "(a) 라운드마다 병합 지적 · 칸 사본 · 반박자 응답이 `<세션 폴더>/artifact-critique/` 에 대상 · 라운드 번호가 든 이름으로 남고, 고친 라운드는 git 커밋이 남는다. critic-<i>.yaml · codex.yaml · verdicts.yaml 은 자리 폴더 없이 벗은 이름으로 적혀 있다(L214 · L282 · L335)."
    touches: []
    decides: [OQ3]
  - id: RC10
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "고른 수를 `<k>` 로 기록해 루프의 모든 라운드에 쓴다"
    line: 172
    claim: "(b) 비평자 수 · 모드 · effective_max_rounds · frozen project_dir(L88) · 대상별 canonical(L136, 6단계가 다시 대조 L387) · 지금 T/R · 직전 stagnation_keys(L416) · `추가 라운드 승인:` 줄(L429)을 대화에서 가져다 쓴다. 이 값들을 적는 진행 파일을 지시한 곳은 찾지 못했다."
    touches: []
    decides: [OQ3]
  - id: RC11
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "## 루프 (대상마다 · 라운드 N = 1..effective_max_rounds"
    line: 176
    claim: "(c) 이어 가는 길이 없다. 다시 부르면 진입 게이트와 질문부터 돌고 라운드 1 로 시작한다. `--ensure` 라 앞 파일을 지우지 않고, 같은 T·R 이름은 덮어쓴다. 고치고 커밋하기 전에 끊겼으면 E2b 가 `changed: true` 로 멈춘다(L108)."
    touches: []
    decides: [OQ3]

  # ── 문서 리뷰 엔진(spec-review · reviewing-brief 공용) ──
  - id: RC12
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "def state_dir_for(root, doc)"
    line: 928
    claim: "(a) 엔진 원장 자리는 문서 경로의 순수 함수(`<root>/.docreview/<이름표>-<해시>`)라 문서 경로 하나만 알면 다시 찾는다. 라운드 · 재리뷰 횟수 · 지적 · 결정 · 허가 · 스냅숏 · 추가 승인이 원장에 남는다. `init` 은 같은 문서면 `created: false` 와 지금 라운드를 내고 아무것도 지우지 않는다(L968-980)."
    touches: []
    decides: [OQ3]
  - id: RC13
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "n = int(st[\"round\"]) + 1"
    line: 1070
    claim: "(c) `begin-round` 는 앞 라운드가 끝났는지 보지 않고 늘 다음 번호를 연다. 라운드 중간에 끊긴 뒤 절차 1단계부터 다시 돌면 같은 라운드를 잇지 않고 라운드 하나를 더 쓰고, 상한(재리뷰 2)에 그만큼 먼저 닿는다. 상한이면 rc 3 이다."
    touches: []
    decides: [OQ3]
  - id: RC14
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "**라운드 게이트에서 턴이 끝나면**(사용자 미응답) 엔진 원장이 라운드마다 저장돼 있어 재진입(이 skill 의"
    line: 715
    claim: "SKILL 은 다시 부르면 「그 라운드부터 잇는다」고 말한다. RC13 과 부딪히는 면이 있다 — 원장은 이어지지만, 다시 들어왔을 때 begin-round 를 건너뛰고 열린 게이트로 바로 가라는 갈래는 이 SKILL 과 절차서에서 찾지 못했다."
    touches: []
    decides: [OQ3]
  - id: RC15
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "def round_unverified(st)"
    line: 1942
    claim: "(a) 라운드 안의 단계는 일부만 원장에서 읽힌다. 라운드 시작 시각, 익명화까지 끝난 준비(`pending_recritic`), finalize 보고 · 실패 표지가 남는다. 준비가 남아 있으면 게이트가 `critic_dead` 나 `finalize_incomplete` 로 말한다. 「탐지를 띄웠다」 · 「codex 를 돌렸다」 · 「질문을 몇 개 물었다」 는 단계 칸이 없고 산출 파일과 열린 항목으로 짐작해야 한다."
    touches: []
    decides: [OQ3]
  - id: RC16
    path: "shared/docreview/scripts/docreview_route.py"
    anchor: "이 라운드의 finalize 는 이미 성공했다 — 원장을 쓰지 않고 앞 보고를 그대로 다시 낸다"
    line: 1145
    claim: "finalize 는 같은 라운드에 다시 돌려도 안전하다 — 저장한 보고를 다시 낸다. critic · codex 파일은 라운드 시작 표식보다 오래됐으면 부재로 읽는다(`_round_staleness`, L263). 디스크에서 같은 라운드를 이을 재료는 엔진에 있다."
    touches: []
    decides: [OQ3]
  - id: RC17
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "진입 skill 은 이 순서를 한 턴 안에서 돈다. 상태는 `<state-dir>/docreview-state.md` 하나"
    line: 9
    claim: "라운드 절차의 정본은 이 절차서 하나이고 spec-review 와 reviewing-brief 가 함께 쓴다. 라운드 재개 방법을 여기나 엔진에서 바꾸면 두 skill 에 함께 닿는다."
    touches: []
    decides: [OQ3, OQ4]

  # ── spec-review ──
  - id: RC18
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "돌아와 라운드와 재리뷰 상한이 이어지고, 다른 문서는 다른 디렉토리로 간다"
    line: 199
    claim: "(c) 같은 설계문서로 다시 부르면 같은 원장으로 돌아온다. 같은 세션이 쥔 표지는 `held` 로 통과한다(ledger_marker.py L53). 진행 중 파일 가운데 지우는 것은 codex 산출물이다(codex 게이트 진입의 중화). critic 파일은 프로필을 못 읽었을 때만 비운다."
    touches: []
    decides: [OQ3]
  - id: RC19
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "참고 목록 펜스 뒤에는 질문 재료 펜스를 돌리지 않는다"
    line: 603
    claim: "(b) 승인 게이트 2단계 질문의 「상태」 · 「전문」 줄은 표지를 풀기 전 마지막 출력에서 받아 대화로 들고 간다. 표지를 푼 뒤에는 그 펜스를 다시 돌리지 말라고 하므로, 이 사이에 압축을 맞으면 지시된 재생성 길이 없다. 그 밖에 spec_path · bundle_path · repo_root 대입 줄, `channel_lines`(다른 채널 경고 글자 그대로, L568 · L681), 추가 승인 말과 출처(L557), 지휘 세션이 띄운 리뷰인지도 대화에서 온다."
    touches: []
    decides: [OQ3]
  - id: RC20
    path: "plugins/spec-distill/scripts/ledger_marker.py"
    anchor: "[spec-distill] 이전 리뷰 라운드 {0} 에서 이어 간다"
    line: 119
    claim: "이어 간다는 알림은 라운드가 1 이상이고 표지 주인과 마지막 세션이 둘 다 지금 세션이 아닐 때만 나온다. 세션 id 가 그대로인 재호출에서는 몇 라운드에 있었는지 이 줄로 알려 주지 않는다."
    touches: []
    decides: [OQ3]

  # ── reviewing-brief ──
  - id: RC21
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "**두 인자를 어느 블록보다 먼저 대입한다**"
    line: 29
    claim: "(b) 대화에서 꼭 가져와야 하는 것은 PAYLOAD · AUDIT 두 경로이고, 나머지 경로(STATE · STATE_DIR · BUNDLE · CODEX_YAML · 경고 대체 파일)는 머리 펜스가 매번 다시 도출한다. 여기에 추가 승인 말, `channel_lines`, 선택 펜스의 `CRITIC_AGENT=`(L761 웹 공시 줄)가 더해진다."
    touches: []
    decides: [OQ3]
  - id: RC22
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "## Step B 로 돌아간다"
    line: 728
    claim: "(a)(b) 끝나면 마지막 게이트 결과 · 도달 사유 · 1단계 선택 · 미반영 지적 · 경고 채널 · 「상태」/「전문」 줄을 호출자(context-build Step B)로 대화로 넘긴다. 돌아가기 전에 앞의 둘(게이트 결과 · degrade)을 audit §5 에 한 줄씩 적게 하므로 요지는 디스크에도 남는다(L740)."
    touches: []
    decides: [OQ3]

  # ── context-build ──
  - id: RC23
    path: "plugins/spec-distill/skills/context-build/references/state-file.md"
    anchor: "### 상태 파일 본문의 절"
    line: 123
    claim: "(a) 여덟 가운데 진행을 가장 많이 디스크에 남긴다. 추적 파일 `<날짜>-<주제>-context.state.md` 하나에 풀린 입력 · 라운드 기록 · 조사 원문 · 대기 줄들이 있고, 머리에 coverage · 열린 결정 · 사용자 발화 · 조사 횟수가 있다. 예외: 판결이 `NEW` 면 주제를 정하기 전까지 라운드 1 기록은 대화 안에만 있다(L39-40)."
    touches: []
    decides: [OQ3]
  - id: RC24
    path: "plugins/spec-distill/scripts/interview_state.py"
    anchor: "print(\"context-state: RESUME {0}\".format(abs_arg))"
    line: 193
    claim: "(c) 상태 파일 경로를 인자로 부르면 RESUME 이고 마지막 라운드 다음부터 간다. seed · 기록 경로로 부르면 끝나지 않은 상태 파일을 후보로 내고 묻는다(`ASK`). 그 밖의 인자나 인자 없음은 `NEW` 라 후보를 찾지 않는다. 기존 상태 파일은 지우지 않는다."
    touches: []
    decides: [OQ3]
  - id: RC25
    path: "plugins/spec-distill/scripts/interview_state.py"
    anchor: "(이미 끝난 컨텍스트 쌓기다 — brief 가 있다)"
    line: 191
    claim: "(c) 옆에 brief(.md)가 생기면 상태 파일로 다시 부르는 길이 REJECT 다. brief 는 끝맺음 Step A 에서 쓰이므로, 그 뒤의 구조 게이트 · brief 리뷰 · 다음 단계 질문 · 커밋(Step A 7 ~ B-3) 도중에 끊기면 skill 재호출로는 이을 수 없다. 후보 찾기도 같은 조건으로 뺀다(L161)."
    touches: []
    decides: [OQ3]
  - id: RC26
    path: "plugins/spec-distill/skills/context-build/references/finishing.md"
    anchor: "STATE_F=\"<상태 파일 절대경로>\""
    line: 232
    claim: "(b) 끝맺음은 상태 파일 절대경로를 자리표로 받고 payload · audit 경로를 그 줄기에서 짓는다. 대화에서 오는 것은 이 경로, 분해 판단의 답(「나눈다」 면 brief §7 첫 줄로 디스크에 남는다, L52), reviewing-brief 가 돌려준 결과, Step B 의 사용자 답이다. 끝맺음의 어느 걸음에 있는지를 적는 칸은 상태 파일 절 목록에 없다."
    touches: []
    decides: [OQ3]

  # ── intent-sync ──
  - id: RC27
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "긴 대화에서 답이 요약으로 바뀌기 전에 글자를 남기려는 것이다"
    line: 74
    claim: "(a) 압축을 의식해 답마다 기록 파일의 `## 문답` 에 덧붙인다. 그러나 `## 뒤 단계로 넘김` · `## 모델의 메모` 는 걸음 5 에서만 쓴다(L253). 라운드마다 말한 넘긴 결정과 메모 재료는 그때까지 대화에만 있다. 지금 걸음을 적는 칸은 없다."
    touches: []
    decides: [OQ3]
  - id: RC28
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "이 회의에서 이미 쓴 기록이면 그 경로를 그대로 쓴다. 아니면 덮어쓰지 않는다"
    line: 210
    claim: "(b)(c) 이어 가기 판결이 따로 없다. 다시 부르면 진입부터 돌고, 같은 날 같은 주제면 `record-path: EXISTS` 가 나온다. 그 기록이 이 회의의 것인지는 모델이 기억으로 가른다. 주제 이름과 기록 경로(`RECORD=`)는 대화에서 온다. 지우는 파일은 없다."
    touches: []
    decides: [OQ3]

  # ── roadmap-draft ──
  - id: RC29
    path: "plugins/spec-distill/scripts/roadmap_draft_entry.py"
    anchor: "def resume_what(state_text: str)"
    line: 99
    claim: "(a)(c) 재개 판정을 디스크에서 한다. 상태 파일의 `## 분해안` 에 표가 있거나 `## 생성 기록` 이 비어 있지 않으면 `RESUME` 이다. 표를 처음 적기 전(읽기 · 조사)에 끊기면 남는 것이 없어 `OK` 로 처음부터다."
    touches: []
    decides: [OQ3]
  - id: RC30
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "「그 표에서 이어 간다」 — `## 1. 읽기` 를 마친 뒤 그 표를"
    line: 70
    claim: "(c) RESUME 이면 사용자에게 묻고, 이어 가도 읽기를 다시 하고 승인을 다시 받는다(`승인:` 줄이 이미 있어도). 「표를 버리고 처음부터」 만 `## 분해안` 을 비우고 `## 생성 기록` 은 둔다."
    touches: []
    decides: [OQ3]
  - id: RC31
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "이 생성기가 만들지 않은 파일은 덮어쓰지 않는다"
    line: 322
    claim: "(a)(c) 생성은 만든 파일 목록을 `## 생성 기록` 에 같은 거래로 적고, 다시 돌면 그 목록의 파일만 덮어쓴다. 새 표에 없는 옛 묶음 파일은 지운다(team 배치 제외, L325-336)."
    touches: []
    decides: [OQ3]
  - id: RC32
    path: "plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md"
    anchor: "그 줄이 남아 있지 않아 사용자가 「`/new` 후」 를 골랐는지 알 수 없으면 부르지 않는다"
    line: 11
    claim: "(b) PR 단계는 PR 주소 · 끝 커밋(`roadmap-pr-head:`) · 「머지 뒤 할 일」 을 대화에서 가져온다. 이 단계에는 기억을 잃었을 때의 행동이 이미 적혀 있다 — 할 일 줄을 화면에 남기고, 없으면 지휘자를 부르지 않는다. 이미 머지된 PR 은 펜스가 상태를 읽어 `MERGED` 로 낸다."
    touches: []
    decides: [OQ3]

  # ── project-init ──
  - id: RC33
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "### Step 4: 파일 생성"
    line: 196
    claim: "(a)(b) 진행 파일이 없다. Step 1 의 상태 판정, Step 2 · 3 의 전략 · 맞춤 답, Phase 0 사실, 헌장 답이 모두 대화에만 있다가 Step 4b · 4e 에서 자리표를 채운다. 디스크에 처음 남는 것은 Step 4 의 산출 파일이다."
    touches: []
    decides: [OQ3]
  - id: RC34
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "### Step 1: 프로젝트 상태 감지"
    line: 47
    claim: "(c) 다시 부르면 Step 1 부터이고 질문도 다시 한다. 파일을 일부만 쓴 뒤 끊겼으면 그 파일이 「기존 git workflow 룰」 이나 헌장 C-S3(일부) 로 읽힌다. 앞 실행의 중단인지 원래 있던 설정인지 가르는 표시는 없다. 진행 중이라고 지우는 것도 없다."
    touches: []
    decides: [OQ3]

  # ── 레포에 이미 있는 압축 관련 사실 ──
  - id: RC35
    path: "docs/superpowers/specs/2026-10-08-plain-language-output-design.md"
    anchor: "압축 뒤 스킬은 앞 5,000토큰만 다시 붙는다(스킬 여럿이면 합계 25,000)"
    line: 78
    claim: "레포는 압축 뒤 skill 글의 앞부분만 남는다고 공식 문서를 근거로 적어 뒀다(이번에 공식 문서를 다시 확인하지 않았다). `tools/plain-language/token_boundary.py` 가 그 경계를 근사로 재고, `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` L116 이 artifact-critique 의 kill switch 절이 경계 안인지 확인한다."
    touches: []
    decides: [OQ3]
  - id: RC36
    path: "plugins/spec-distill/references/conducting.md"
    anchor: "압축이나 비우기 뒤에는 읽은 것으로 치지 않는다"
    line: 11
    claim: "여덟 밖의 지휘자(epic-conductor)에는 회복 규칙이 이미 있다. 걸음마다 지시서를 읽고 압축 뒤에는 다시 읽는다. qg 단계는 「`next` 를 부르고 그 할 일대로 한다. 압축이나 새 세션 뒤 …」 (skills/epic-conductor/references/qg-review.md L95)로 디스크에서 다음 할 일을 다시 얻는다."
    touches: []
    decides: [OQ3]
unanswered: "세션 id 가 압축 뒤에도 그대로인지, 압축 뒤 모델이 실제로 skill 을 다시 부르는지는 레포로 확인하지 못했다. 같은 파일을 고치는 다른 브랜치(OQ4)는 git 도구가 없어 조사하지 못했다. differential-test.md 의 D2~D7, finishing.md 의 B-0~B-4 본문, saturation.md, brief_review_state.py 는 grep 결과나 일부 구간만 봤다."
```

## 표 — skill 마다 (a)(b)(c)

| skill | (a) 단계 · 결과가 남는 곳 | (b) 대화에서 가져다 쓰는 값 | (c) 다시 부르면 |
|---|---|---|---|
| quality-pipeline | 결과는 `.claude/quality-gates/<세션>/` · RV 임시 폴더 · 메모 폴더에 남는다. 단계 칸은 없다. | 세션 id, RV 경로, project_dir, 메모 경로, `scope0` · 기준선 커밋, `qg-verdict-args:` 줄들, e2e 앞 지문 해시, 사용자 답 | 처음부터. 진행 중 파일과 RV 를 지운다. |
| artifact-critique | 라운드별 병합 지적 · 반박 응답 파일과 라운드 커밋이 남는다. 모드 · 상한 · 정체 키는 대화에만 있다. | project_dir, canonical, `<k>`, T/R 번호, 직전 stagnation_keys, 추가 라운드 승인, 커밋 SHA | 처음부터(라운드 1). 지우지 않고 같은 이름을 덮어쓴다. 커밋 전 수정이 있으면 멈춘다. |
| spec-review | 라운드 · 지적 · 결정은 문서별 원장 `.docreview/<문서>-<해시>/` 에 남는다. 라운드 안 단계는 일부만 남는다. | spec_path 등 경로 대입 줄, channel_lines, 추가 승인 말, 표지를 풀기 전 「상태」 · 「전문」 줄, 지휘 세션 여부 | 원장은 이어진다. 단 begin-round 가 늘 다음 라운드를 연다. codex 산출물만 지운다. |
| reviewing-brief | 같은 엔진 원장과 컨텍스트 쌓기 상태 파일의 경고 원장. 끝에 audit §5 에도 적는다. | PAYLOAD · AUDIT, 추가 승인 말, channel_lines, `CRITIC_AGENT=`, Step B 로 넘길 결과 | spec-review 와 같다. SKILL 은 「그 라운드부터 잇는다」 고 적었다(RC13 · RC14 충돌). |
| context-build | 추적 상태 파일 하나에 라운드 · 조사 · 결정 · 발화가 남는다. 끝맺음의 걸음은 남지 않는다. | 상태 파일 경로, 지금 질문과 아직 적지 않은 라운드, 리뷰 결과, 끝 질문의 답 | 상태 파일 경로로 부르면 이어 간다. brief 를 쓴 뒤에는 REJECT. 지우지 않는다. |
| intent-sync | 기록 파일에 원문과 라운드별 문답이 남는다. 넘긴 결정 · 메모는 걸음 5 까지 대화에만 있다. | 주제 이름, `RECORD=` 경로, 브랜치 접두, 이번 라운드 질문, 넘긴 결정 목록 | 재개 판결이 없다. 같은 이름이면 `EXISTS` 이고 같은 회의인지는 모델이 가른다. 지우지 않는다. |
| roadmap-draft | 상태 파일의 `## 분해안`(표 · 고친 횟수 · 승인)과 `## 생성 기록`, 로드맵 폴더 · 커밋. 표를 적기 전 조사는 대화에만 있다. | 결과물 경로, 제목 · 날짜 · 폴더 이름, 승인 말, PR 주소 · 끝 커밋 · 머지 뒤 할 일 | 표나 생성 기록이 있으면 `RESUME` 으로 묻는다. 이어 가도 승인은 다시 받는다. 「처음부터」 를 고르면 표만 비운다. |
| project-init | 진행 파일이 없다. Step 4 산출 파일이 유일한 흔적이다. | Step 1 판정, 전략 · 맞춤 · 헌장 답, Phase 0 사실, `root=` | 처음부터. 쓰다 만 파일은 기존 설정으로 읽힌다. 지우지 않는다. |

충돌로 함께 낸 것: RC13(엔진은 늘 다음 라운드를 연다)과 RC14(SKILL 은 그 라운드부터 잇는다고 말한다).

### 조사 8 — orchestrator · R3 · 묶음 5

- 확인 RC31 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#분해 판단 — Step A 직전 — 세션 기록에서 brief 리뷰까지 간 세션 열하나 모두 「분해 판단」 질문이 떴다. 「나눈다」 다섯은 모두 지휘자가 불렸고, 「spec 하나로」 여섯은 모두 brainstorming · spec-review · writing-plans 로 가고 지휘자는 불리지 않았다
- 확인 RC32 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E5 — 새 형식 켜기와 받는 길 — 「스펙 하나여도 지휘자로 통일」 의 받는 쪽이 E5 에 있고 E5 는 E4 를 기다린다. feature/single-spec-conductor 가 그 조각을 꺼내 설계 초안까지 커밋했다(2026-12-23)
- 확인 RC33 — 확인 — plugins/spec-distill/scripts/interview_state.py#이미 끝난 컨텍스트 쌓기다 — brief 파일이 생긴 뒤 상태 파일로 다시 부르면 REJECT 다. 마무리 도중 끊기면 skill 을 다시 불러 이을 수 없다
- 확인 RC34 — 확인 — shared/docreview/scripts/docreview_state.py#n = int(st["round"]) + 1 — begin-round 는 늘 다음 번호를 연다. reviewing-brief 의 「재진입이 그 라운드부터 잇는다」 와 어긋난다
- 확인 RC35 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#긴 대화에서 답이 요약으로 바뀌기 전에 글자를 남기려는 것이다 — 문답은 라운드마다 적지만 넘김 목록과 메모는 걸음 5 에서만 쓴다
- 확인 RC36 — 확인 — plugins/spec-distill/references/conducting.md#압축이나 비우기 뒤에는 읽은 것으로 치지 않는다 — 최근 12일 지휘 구간(압축에서 다음 압축까지) 126 중 116 에서 지시서나 지휘자 본문을 다시 읽었다. 읽지 않은 열 가운데 아홉은 도구를 20번 넘게 썼다. 그 구간이 단계를 빠뜨렸는지는 보지 않았다
- 확인 RC37 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#진입 단계 — 최근 12일 압축에서 부른 skill 이 하나라도 안 붙은 것은 2.1.344 까지 69/192, 2.1.345 부터 0/106. 그중 한 세션은 붙은 글의 합이 3,465자뿐이라 합계 한도로 설명되지 않는다
- 웹 확인: https://github.com/anthropics/claude-code/issues/94564 — 열림. 작은 skill 하나가 수동 압축 뒤 안 붙었다는 2.1.270 보고를 본문에서 봤다. 재개가 조건이라는 분석은 댓글이라 확인하지 못했다

## R4

### 지금 이해
60,000자 한도에서는 여덟 중 여섯의 단계 글이 지금 통째로 남고, 파일로 옮기면 압축 뒤 모델이 다시 읽어야 돌아온다. 20,000자를 조금 넘는 넷은 진입 때 한 번 쓰는 글이나 드물게 타는 갈래만 옮겨도 기준에 든다(잰 값은 RC39~RC43).
(경로 a 로 확인 · 질문은 steelman 게이트)
조사 호출 6/60 · 이 라운드 본체 직접 0
밀린 질문 3개 — 작업 순서(OQ4) · 남은 위험의 처분 · 모델 짐작에 기댄 추천 수락 둘의 되묻기
- 확인 RC38 — 확인 — docs/superpowers/intent/2026-12-23-skill-size-compaction-intent.md#Q3 — 받아들인 범위에 실행 중 읽는 reference 도 든다. 단계 파일의 크기 기준은 아직 없다
- 확인 RC39 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#워크트리 — 진입 직후 — 이 절은 4,483자이고 실린 글이 넘는 몫은 519자다
- 확인 RC40 — 확인 — plugins/quality-gates/skills/artifact-critique/SKILL.md#루프 (대상마다 — 루프는 14,981자, 앞의 E1~E3 은 합 5,345자다. 넘는 몫은 약 4,429자(75자 경로로 어림)
- 확인 RC41 — 확인 — docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md#설명을 줄이거나 다른 파일로 옮기지 않고, 공시하고 미룬다 — 사용자 결정 2026-11-16. 다시 볼 때는 「그 skill 의 앞부분을 줄일 때」
- 확인 RC42 — 반증 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#되돌아가는 길 — 이 절은 2,178자이고 넘는 몫은 2,318자라 이 절만으로는 기준에 들지 않는다. 약 140자를 더 옮겨야 한다
- 확인 RC43 — 확인 — plugins/project-init/skills/project-init/SKILL.md#disable-model-invocation: true — 모델이 이 skill 을 다시 부를 수 없다. 넘는 몫은 약 1,121자이고 헌장 절은 3,806자다
- 확인 RC44 — 확인 — plugins/spec-distill/references/conducting.md#압축이나 비우기 뒤에는 읽은 것으로 치지 않는다 — 규칙이 읽는 파일 안에 있다(RC11 과 같은 자리)
- 확인 RC45 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md#E5 — 탐지 교체와 남은 기능의 처분 — quality-pipeline 을 예약했고 앱 걷기와 보안 리뷰어의 처분을 정한다. 지금 준비 상태이고 브랜치가 없다
- 확인 RC46 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E4 — 새 형식 켜기 전 수리 — E4 는 spec-review, E5 는 roadmap-draft/ 와 finishing.md, E6 은 roadmap-draft 를 예약했다

### 다음 결정
OQ9: 여덟을 같은 방식으로 나누나 · steelman 게이트

### 질문
「여덟 skill을 모두 단계 파일로 나누는 지금 방향을 어떻게 할까요?」 — 「유지」 · 「보완 (builder·orchestrator 추천)」 · 「전환」 · 「보류」

### 답
→ S13 (보완)

### 조사 9 — steelman-builder · R4 · 묶음 6

```yaml
case_for_alternative:
  statement: "지금 60,000자 한도를 넘는 quality-pipeline 과 spec-review 만 나누고, 나머지 여섯은 본문 앞머리에 압축 뒤 할 일만 적고 단계 글을 본문에 둔다."
  strongest: >
    목표는 압축 뒤에도 끝까지 가는 것이다. 압축을 넘어 하니스가 다시 실어 주는 것은 skill 본문뿐이고, Read 로 읽은 파일은 경로만 남는다.
    이 기계의 2.1.347~2.1.354 에서 잘린 41건은 모두 60,000자였다. 그래서 여섯의 단계 글은 지금 통째로 돌아온다. 이 글을 파일로 옮기면
    «반드시 있는 글» 이 «모델이 다시 읽어야 있는 글» 로 바뀐다. 다시 읽기는 보장되지 않는다. 가장 잘된 선례인 지휘자도 126구간 중 10구간은
    읽지 않았고, superpowers #2481 의 두 보고에서는 본문이 잘린 뒤 모델이 스스로 다시 읽지 않아 한 작업이 수리 라운드를 18번 넘게 돌았다.
    넷(artifact-critique · roadmap-draft · intent-sync · project-init)은 20,000자를 약 360~3,800자만 넘는다. 이 정도에 단계 파일 구조를 들이면
    얻는 것보다 새로 생기는 실패가 크다. SkillJuror 에서도 나눈 배치의 평균 이득은 +4.1%p(±6.0)로 0 을 포함했고, 저자들은 제약이 많은 일에는
    한 파일이 나을 수 있다고 적는다. 고칠 파일 · 테스트 · 겹치는 브랜치도 여덟에서 둘로 준다.
case_for_current:
  strongest: >
    60,000자는 약속된 값이 아니다. 공식 문서는 지금도 skill 마다 앞 5,000토큰이라고 적는다. 공개 이슈 #117522 는 같은 판 · 같은 모델의 한 프로세스
    안에서 20,000자와 60,000자가 오갔고 무엇이 바꾸는지 모르며 Anthropic 답이 없다고 보고한다. 20,000자가 다시 걸리면 reviewing-brief 는 약 36,000자,
    context-build 는 약 20,000자를 잃는다. 대안은 이때 뒤 단계를 말없이 빠뜨리고, 원안은 본문이 통째로 남아 어느 파일을 읽을지 안다.
    잘린 본문의 실패는 추측이 아니다. superpowers #2481 에서 다섯 번 상한이 22,573자째에 있어 매번 잘려 나갔고, 모델은 그 사실을 몰랐다.
    그 저장소가 고른 수리도 원안과 같다(32,358자 → 19,391자, 상황별 글은 references/ 로). 레포 안 선례인 지휘자도 작은 본문 + 지시서로
    126구간 중 116구간에서 다시 읽었다. 공식 저술 안내는 500줄이 가까우면 나누고, 단계가 많으면 파일로 빼 그 일에 맞는 파일을 읽게 하라고 한다.
    다시 싣는 양도 준다. context-build · reviewing-brief · spec-review 를 부른 세션은 60,000자 한도에서 압축마다 약 156,000자를 다시 싣는데,
    셋을 20,000자 안으로 줄이면 60,000자 아래다. 사용자가 고른 S2 · S5 · S7 과도 맞는다.
premise_refutation:
  hits: []
premise_list_challenge: |
  어느 전제도 반증되지 않았다. 다만 고쳐 쓸 전제 하나, 좁게 옮겨진 전제 하나, 빠진 전제 넷이 있다.

  1. P3 은 조건 없는 사실처럼 적혀 있다. 근거가 받치는 것은 「대개 다시 읽는다」 까지다.
     - 지휘 구간 126 중 10 은 지시서도 본문도 다시 읽지 않았다(상태 파일 RC36). 그 열이 읽을 필요가 있던 구간인지, 단계를 빠뜨렸는지는 재지 않아 반증으로 세지 않았다.
     - 116 은 「지시서나 본문」 을 읽은 수다. «하던 단계의 그 파일» 을 읽은 수가 아니다.
     - superpowers 의 10/10 은 짧고 깨끗한 맥락의 값이고, 저자가 긴 세션의 실패를 재현한 것이 아니라고 밝힌다.
     - 바꿔 쓸 문장: 「본문에 언제 어느 파일을 읽을지가 남아 있으면 대개 다시 읽는다. 단계 한가운데의 압축에서는 아직 재지 않았다.」
     - S11 의 「단계 한가운데 압축」 확인이 이 전제를 가르는 시험이다.

  2. P4 는 사용자가 수락한 범위보다 좁다. 의도 맞추기 Q3 은 「SKILL.md 만이 아니라 실행 중에 모델이 읽는 reference 까지」 였다. 기록의 어림값으로 team-files.md 는 41,752토큰, finishing.md 는 24,244토큰이다. 단계 파일의 크기 기준은 S2 에도 전제에도 없다.

  3. 빠진 전제 — 「20,000자」 는 파일이 아니라 실제로 실리는 글에 걸린다. 치환과 인자로 늘어난 몫이 roadmap-draft 2,260자(20,058 → 22,318), context-build 1,811자, intent-sync 682자였다(RC22 · RC29). 파일로 20,000자를 맞추면 실린 글은 넘는다. 늘어나는 몫은 설치 경로 길이에 따라 사용자마다 다르다.

  4. 빠진 전제 — 본문을 줄이는 것과 단계 글을 옮기는 것은 다른 일이다. 20,000자를 조금 넘는 넷은 갈래 글과 이미 지난 진입 글만 옮겨도 기준에 든다. trigger 가 말한 손해(지금 남는 단계 글이 사라짐)는 나누기 자체가 아니라 «무엇을 옮기나» 에 달렸다.

  5. 빠진 전제 — 본문이 다시 붙는다. 크기와 상관없이 안 붙는 경우가 있다. #94564 는 재개한 프로세스의 첫 압축에서 붙지 않는다고 여러 판에서 보고한다(원인 분석은 사용자들의 것이다). 이 기계는 2.1.345 부터 0/106 이다. 작은 한도의 합계는 약 100,000자라 20,000자짜리 다섯이면 찬다. 본문을 20,000자 바로 아래로 줄이는 것은 이 합계를 덜어 주지 않는다(추론).

  6. 빠진 전제 — 모델이 skill 을 다시 부를 수 있다. S9 는 「다시 부를 명령」 을 남긴다. project-init 은 `disable-model-invocation: true` 라 모델이 Skill 도구로 부를 수 없고 진행 파일도 없다. 이 skill 만은 사용자가 칠 명령이나 SKILL.md 를 Read 할 경로로 적어야 한다.

  대안은 S2(여덟을 고친다) · S5 · S7 을 다시 여는 길이다. S2 를 고를 때 사용자는 「어느 쪽일지는 미리 알 수 없습니다」 를 듣고 작은 쪽을 골랐다. 반면 60,000자 한도에서는 여섯의 단계 글이 지금 통째로 남는다는 점은 그 질문에 없었다. 아래 추천은 S2 · S7 을 그대로 두지만, 작은 넷에서 「단계의 글은 파일에」(S5)를 「들어가면 본문에 둔다」 로 읽는다. 이 읽기는 사용자에게 보여야 한다.
recommendation: refined
refined_takes: |
  - 여덟 모두 20,000자 안(S2), 여덟 모두 실제 압축 확인(S7), 글로만 되찾기(S9).
  - 옮길 글은 «압축될 때 아직 필요한가» 로 고른다. 먼저 옮길 것은 드물게 타는 갈래와 한 번 지나면 끝나는 진입 글이다. 여러 번 도는 순환과 지금 단계의 글은 본문에 남긴다.
  - 작은 넷은 이것만으로 기준에 든다(아래는 본문을 읽은 어림이고 글자 수를 재지 않았다).
    - intent-sync — 워크트리 절
    - roadmap-draft — 「되돌아가는 길」
    - artifact-critique — 진입 게이트 E1~E3 의 자세한 글과 codex 사유 풀이. 「## 루프」 는 본문에 남긴다.
    - project-init — 4c 의 S2 · S4 갈래와 헌장 갈래
  - 큰 넷(quality-pipeline · spec-review · reviewing-brief · context-build)은 단계 파일로 나눈다. 다시 읽기를 받치는 글은 이렇게 둔다.
    - 본문 맨 앞의 짧은 표에 «지금 단계 → 읽을 파일» 을 둔다.
    - 「압축 뒤에 읽는다」 만이 아니라 「이 단계나 라운드를 시작할 때마다 읽는다」 로 적는다. superpowers 가 고른 꼴이다.
    - 어겨서는 안 되는 규칙 · 상한 · 끄기 스위치는 본문에 남긴다.
    - 단계 파일은 SKILL.md 에서 한 번에 닿게 하고, 한 번의 Read 로 다 읽히는 크기로 둔다.
  - 크기는 치환이 끝난 글로 재고 여유를 둔다.
  - 순서(OQ4):
    1. spec-review 를 첫 덩어리로 한다. 지금 실제로 잘리고 라운드 원장이 이미 디스크에 있다. PR #496 이 머지된 뒤, 지휘 맥락 경제 E4 의 남은 계획과 시점을 맞춰 시작한다. 고치기 전 판과 견주고 단계 한가운데 압축을 여기서 먼저 잰다.
    2. quality-pipeline 은 #496 뒤에 한다. 글 나누기와 이어 가기(S6 · S10)를 다른 PR 로 가른다. qg-rethink E5 가 같은 파일을 예약했으니 어느 쪽이 먼저인지 그 로드맵과 정한다.
    3. reviewing-brief 와 context-build 는 1 의 결과를 본 뒤에 한다. 하던 단계의 파일을 다시 읽지 않는 일이 나오면 멈추고 S2 를 이 둘에 그대로 둘지 사용자에게 묻는다. 지금 한도에서 단계 글을 잃을 위험이 새로 생기는 것은 주로 이 둘이다.
    4. intent-sync · artifact-critique · project-init 은 두 로드맵의 경로 예약에도 #496 의 파일 목록에도 없어 1 과 나란히 갈 수 있다. roadmap-draft 는 #496 과 지휘 맥락 경제 E5 · E6 이 예약해 그 뒤로 맞춘다.
refined_drops: |
  - 「단계의 글은 모두 파일로」 를 여덟에 똑같이 적용하는 것. 작은 넷에서는 지금 남는 단계 글을 일부러 잃게 한다.
  - 파일 글자 수로 20,000자를 재는 것.
  - 여덟을 같은 방식으로 한꺼번에 고치고 압축 확인을 맨 끝에 몰아 하는 것.
  - 대안의 「여섯은 앞머리만 고친다」. 20,000자 한도가 다시 걸리면 reviewing-brief 와 context-build 가 뒤 단계를 잃는다.
evidence:
  - url: "https://github.com/anthropics/claude-code/issues/117522"
    supports: current
    claim: "열린 이슈(2026-12-15). skill 마다 20,000자 또는 60,000자, 합계 약 100,000자 또는 300,000자로 잘린다. 큰 쪽 한도는 같은 판 · 같은 모델의 한 프로세스 안에서 켜졌다 꺼졌다 했고, 2.1.346 의 두 세션이 다른 한도를 받았다. 조건은 찾지 못했고 Anthropic 답은 없다."
    touches: [P2]
    decides: []
    source_kind: secondary
    checked_at: "2026-12-23"
    version: "2.1.337~2.1.348"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/skills"
    supports: current
    claim: "압축 뒤에는 skill 마다 앞 5,000토큰, 합계 25,000토큰까지 최근에 부른 것부터 다시 붙는다고 적는다. SKILL.md 는 500줄 아래로 두고 자세한 글은 파일로 옮기라고 한다. 압축 뒤 skill 을 안 따르면 다시 불러 전체 본문을 되찾고, 중요한 지시는 맨 앞에 두라고 한다."
    touches: [P2]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/context-window"
    supports: alternative
    claim: "읽거나 고친 파일은 압축 뒤 최근에 고친 것부터 최대 다섯의 경로만 남는다(2.1.345 이상). 부른 skill 의 본문은 한도 안에서 다시 붙는다. 파일로 옮긴 글은 다시 읽어야 돌아온다."
    touches: [P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: "2.1.345 이상"
    certainty: confirmed
  - url: "https://github.com/obra/superpowers/issues/2481"
    supports: both
    claim: "32,358자 skill 이 압축마다 20,000자에서 잘려, 22,573자째의 「다섯 번 상한」 이 다시 붙은 글에 한 번도 없었다. 한 작업이 수리 라운드를 18번 넘게 돌았다. 두 보고 모두 모델이 잘린 뒤 skill 을 다시 읽지 않았다고 적는다. 잘린 본문의 해(원안)와 다시 읽기를 믿을 수 없다는 점(대안)을 함께 보인다. 둘째 보고에서는 벗어남이 압축 전에 시작됐다."
    touches: [P1, P2, P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: "Claude Code 2.1.285~2.1.299"
    certainty: confirmed
  - url: "https://github.com/obra/superpowers/pull/2565"
    supports: current
    claim: "같은 문제를 상황별 글을 references/ 로 옮기고 본문을 20,000바이트 아래로 줄여 고쳤다(머지 2026-10-21). 평가에서 단계 파일을 10/10 읽었다. 그러나 20,000자로 잘린 옛 본문과 온전한 옛 본문도 10/10 통과했다. 저자는 짧고 깨끗한 맥락이라 긴 세션의 실패를 재현한 것이 아니라고 적는다. 고치기 전과 견주지 않으면 확인이 아무것도 가르지 못한다."
    touches: [P3]
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2606.11543"
    supports: both
    claim: "과제 82개에서 한 파일 42.0%, 나눈 배치 46.1% 통과(차이 +4.1%p, 95% 구간 ±6.0). 23과제가 나아지고 15과제가 나빠졌다. 나눈 배치에서는 410번 중 364번 보조 파일을 읽었다. 저자들은 제약이 많은 일에는 한 파일이 나을 수 있고, 본문이 각 파일을 언제 · 왜 여는지 적어야 한다고 한다. GPT-5.4 · Codex 구성 하나의 결과이고 압축은 다루지 않는다."
    touches: [P3, P5]
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices"
    supports: both
    claim: "단계가 많아 커진 작업 절차는 파일로 빼고 지금 일에 맞는 파일을 읽게 하라고 한다(원안). 같은 문서는 모델이 같은 파일을 거듭 읽으면 그 글을 SKILL.md 본문에 둘지 살피라고 한다(대안). 참조는 SKILL.md 에서 한 단계 깊이로 두라고 한다. 더 깊으면 일부만 읽을 수 있다."
    touches: [P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/94564"
    supports: both
    claim: "열린 이슈. 재개한 프로세스의 첫 압축에서는 크기와 상관없이 부른 skill 이 다시 붙지 않는다고 여러 판에서 보고한다. 두 방향 모두 이 경우를 고치지 못한다. 원인 분석은 사용자들의 것이고 Anthropic 확인은 없다."
    touches: [P1]
    decides: []
    source_kind: secondary
    checked_at: "2026-12-23"
    version: "2.1.219~2.1.346 보고"
    certainty: uncertain
repo_claims:
  - id: RC38
    path: "docs/superpowers/intent/2026-12-23-skill-size-compaction-brief-context.state.md"
    anchor: "SKILL.md 만이 아니라 실행 중에 모델이 읽는 reference 까지"
    line: 80
    claim: "사용자가 수락한 범위에는 실행 중에 읽는 reference 도 들어 있다. 전제 P4 는 이 부분을 옮기지 않았다."
    touches: [P4]
    decides: [OQ4]
  - id: RC39
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "## 워크트리 — 진입 직후"
    line: 94
    claim: "94~185줄은 진입 직후 한 번만 도는 절이다. 실린 글이 20,000자를 넘는 몫은 519자(상태 파일 RC29)라, 이 절만 파일로 옮겨도 질문 라운드 규칙과 끝 절을 본문에 둘 수 있다. 절의 글자 수는 재지 않았다."
    touches: [P2]
    decides: [OQ4]
  - id: RC40
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "## 루프 (대상마다 · 라운드 N = 1..effective_max_rounds"
    line: 176
    claim: "라운드마다 다시 도는 루프가 176~429줄이고, 앞의 진입 게이트 E1~E3(57~174줄)은 실행에 한 번 돈다. 진입 쪽을 옮기면 압축 때 필요한 루프가 본문 앞쪽으로 온다."
    touches: []
    decides: [OQ4]
  - id: RC41
    path: "docs/superpowers/specs/2026-11-15-present-tradeoffs-design.md"
    anchor: "설명을 줄이거나 다른 파일로 옮기지 않고, 공시하고 미룬다"
    line: 367
    claim: "사용자는 2026-11-16 에 이 루프 절을 줄이거나 옮기지 않기로 했고, 다시 볼 때를 「그 skill 의 앞부분을 줄일 때」 로 적었다(439줄). 루프를 본문에 두고 앞부분을 옮기는 쪽이 그 결정과 맞는다. 원안대로 루프를 파일로 옮기면 그 결정을 뒤집는 것이다."
    touches: []
    decides: [OQ4]
  - id: RC42
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "## 되돌아가는 길"
    line: 238
    claim: "238~258줄은 「spec 하나로」 를 고르거나 결과물 쪽 결함이 났을 때만 타는 갈래다. 정상 실행은 지나지 않으므로 먼저 옮길 글이다. 실린 글이 넘는 몫은 2,318자(상태 파일 RC29)다. 이 절의 글자 수는 재지 않았다."
    touches: []
    decides: [OQ4]
  - id: RC43
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "disable-model-invocation: true"
    line: 8
    claim: "모델이 Skill 도구로 다시 부를 수 없는 skill 이다. 진행 파일도 없어(상태 파일 조사 7 의 RC33), 진행 파일에 다시 부를 명령을 남기는 S9 의 방식이 이 skill 에는 그대로 맞지 않는다."
    touches: [P1]
    decides: []
  - id: RC44
    path: "plugins/spec-distill/references/conducting.md"
    anchor: "압축이나 비우기 뒤에는 읽은 것으로 치지 않는다"
    line: 11
    claim: "지휘자의 다시 읽기 규칙은 Read 로 읽는 이 파일에 있어 압축 뒤에는 규칙의 글도 사라진다. 본문에 남는 것은 「걸음에 들어설 때 그 걸음의 지시서를 읽는다」(epic-conductor/SKILL.md 120줄)이다. 116/126 은 이 두 문장이 함께 있던 구성의 값이라, 본문 맨 앞에 압축 규칙을 두는 새 구성의 값으로 그대로 옮길 수 없다."
    touches: [P3]
    decides: []
  - id: RC45
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md"
    anchor: "### E5 — 탐지 교체와 남은 기능의 처분"
    line: 67
    claim: "quality-pipeline/SKILL.md 와 qg-review.md 를 예약했고(75줄) 자체 보안 리뷰어와 앱 걷기를 덜어 낼지 정한다. 재기 에픽 E4 에 기댄다. 그 전에 그 절들을 나누면 버릴 글을 옮길 수 있다. 에픽이 지금 어느 단계인지는 확인하지 못했다."
    touches: []
    decides: [OQ4]
  - id: RC46
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E4 — 새 형식 켜기 전 수리"
    line: 87
    claim: "이 로드맵에서 E4 가 spec-review/SKILL.md(93줄)를, E5 가 roadmap-draft/ 와 finishing.md(104줄)를, E6 이 roadmap-draft/SKILL.md(116줄)를 예약했다. intent-sync · reviewing-brief · artifact-critique · project-init 의 SKILL.md 와 context-build 의 SKILL.md 본문은 이 로드맵과 qg-rethink 의 경로 예약에서 찾지 못했다. 다른 로드맵과 feature/single-spec-conductor 브랜치는 확인하지 못했다."
    touches: []
    decides: [OQ4]
```

## R5

### 지금 이해
겹치는 브랜치는 셋이다 — #496(큰 파일 여럿) · feature/leader-model-cap(다섯 skill 의 모델 지정 줄) · 아직 시작 안 한 qg 다시 짜기 E5. 작은 셋(intent-sync · artifact-critique · project-init)은 거의 겹치지 않는다.
(경로 a 로 확인 · 질문은 경로 b)
조사 호출 6/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ4: 순서 · 추천: 작은 셋 먼저(앞서 받아들인 「큰 넷부터」 를 바꾸는 제안)
OQ10: qg 나누기와 E5 · 추천: 나누기 먼저
blind_spot 의 남은 위험 처분 · 추천: 넷 모두
모델 짐작에 기댄 추천 수락 둘의 되묻기(의도 맞추기 Q2 · Q4) · 추천: 둘 다 그대로

### 질문
(1) 순서 — 「작은 셋 먼저」 · 「큰 넷부터」
(2) qg 와 E5 — 「나누기 먼저」 · 「E5 먼저」 · 「E5 에 합치기」
(3) 위험(여럿 고름) — 「테스트 겨냥 넓히기」 · 「설치본에서 읽기」 · 「큰 참고 파일도 나누기」 · 「합칠 때 규칙 지키기」
(4) 두 결정 확인 — 「둘 다 그대로」 · 「원칙은 가이드에만」 · 「걷어내기도 이번에」

### 답
→ S14 (순서) · S15 (qg 와 E5) · S16 (다룰 위험) · S17 (두 결정 확인)

### 조사 10 — orchestrator · R5 · 묶음 7

- 확인 RC47 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#e2e — feature/leader-model-cap 이 여덟 중 다섯 SKILL.md 의 모델 지정 줄을 바꾼다(2~8줄씩, 2026-12-23 11:40 git diff). PR 은 아직 없다
- 확인 RC48 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E4 — 새 형식 켜기 전 수리 — E4 의 마지막 계획은 구현이 끝나 PR #497 로 열렸고 여덟 skill 의 SKILL.md 를 고치지 않는다

## R6

### 지금 이해
지금 판(2.1.356)에서 재개한 세션을 압축하면 부른 skill 이 크기와 상관없이 하나도 다시 안 붙었다(3번 중 3번 · 5,000자짜리도). 같은 프로세스에서는 붙었고(2번 중 2번) 압축 훅이 넣은 글은 두 경우 모두 모델에게 보였다.
→ 압축을 넘는 실행 상태 재개방: S9 를 고를 때 「드물게 빠진다」 고 알렸으나, 재개한 세션에서는 늘 빠졌다
(경로 a 로 확인 · 질문은 경로 b)
조사 호출 6/60 · 이 라운드 본체 직접 1
줄인 사실 2개
- 재개한 뒤 skill 을 다시 부르고 압축하면 다시 부른 그 skill 만 붙는다(1번 중 1번).
- 최근 9일 플러그인 폴더 Read 804번(본체 774 · 하위 30)에서 권한 거부는 0번이다. 질문이 떴다가 승인된 것은 기록으로 알 수 없다.

### 다음 결정
OQ11: 재개한 세션에서의 되찾기 · 추천: 훅 더하기
OQ12: 참고 파일의 크기 기준 · 추천: 본문과 같은 20,000자

### 질문
(1) 되찾기 다시 — 「훅 더하기」 · 「글로만 유지」
(2) 참고 파일 크기 — 「본문과 같은 20,000자」 · 「한 번에 읽히는 크기」

### 답
→ S18 (훅 더하기 — S9 를 바꾼다) · S19 (20,000자) · S20 (직접 적은 말)

### 조사 11 — orchestrator · R6 · 묶음 8

- 확인 RC49 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#상태 파일 본문의 절 — 시험용 skill 둘(70,000자 · 5,000자)로 실제 압축을 돌렸다(claude -p · stream-json 입력 · 2.1.356 · haiku). 같은 프로세스 2/2 에서 60,000자와 5,146자로 붙었고, --resume 한 프로세스 3/3 에서 하나도 안 붙었다. 재개 뒤 다시 부른 skill 은 붙었다 1/1. SessionStart(compact) 훅의 stdout 은 네 번 모두 모델이 보았다. 돌린 파일은 세션 임시 폴더의 ctest/drive.py · drive2.py
- 확인 RC50 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#분해 판단 — Step A 직전 — Read 는 한 번에 25,000토큰을 넘는 파일을 오류로 돌려준다(offset · limit 을 쓰라는 문장과 함께). 12.7.0 의 finishing.md 가 28,205토큰, 9.3.0 의 qg-review.md 가 28,542토큰으로 걸린 기록이 있다
- 확인 RC51 — 확인 — docs/superpowers/specs/2026-10-08-plain-language-output-design.md#설치본에서 플러그인 캐시는 작업 디렉토리 밖이라 — 최근 9일 플러그인 폴더 Read 804번 가운데 권한 거부 0번. 하위 agent 도 30번 모두 읽었다. 「subagent 는 거부된다」 는 지금 이 기계에서는 보이지 않았다

### 조사 12 — orchestrator · R6 · 묶음 9

- 확인 RC52 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md#게이트 — 하위 절을 뺀 게이트 절이 26,604자다. quality-pipeline 의 Step 3 — reviewers 는 21,176자, Final verdict 는 20,381자다. 업무 단위 하나가 20,000자를 넘는 자리가 셋이다
- 웹 아님(설치된 플러그인 글) — skill-creator SKILL.md: 본문은 500줄 아래로 두고, 가까워지면 층을 하나 더 두고 다음에 어디로 갈지 분명히 가리킨다 · 300줄을 넘는 참고 파일에는 차례를 둔다 · 갈래가 여럿이면 갈래별 파일로 나눈다. 그 SKILL.md 자신은 32,987자다

## R7

### 지금 이해
skill-creator 도 크기만으로 자르지 않는다 — 갈래별 파일로 나누고 언제 읽을지 본문에 적으라고 한다. 업무 단위로 나누면 셋은 하나만으로 20,000자를 넘는다(RC52).
(경로 a 로 확인 · 질문은 경로 b)
조사 호출 6/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ17: 20,000자를 넘는 업무 단위 · 추천: 더 작은 일로 가르기
landscape 처분 — 바깥 방식 넷 · 추천: 넷 모두
열린 질문 목록 확인(OQ14 · OQ15 · OQ16) · 추천: 이대로 넘기기

### 질문
(1) 큰 단위 — 「더 작은 일로 가르기」 · 「통째로 두기」
(2) 바깥 방식(여럿 고름) — 「본문과 단계 파일」 · 「갈래 기준」 · 「큰 파일에 차례」 · 「전후 견주기」
(3) 설계로 넘길 것 — 「이대로 넘기기」 · 「지금 더 정하기」

### 답
→ S21 (큰 업무 단위) · S22 (바깥 방식) · S23 (설계로 넘길 것)

## R8

### 지금 이해
리뷰어가 리뷰 도중 레포의 코드를 돌리므로 「코드가 돌기 전까지만」(S10)을 글자대로 지키면 이어 갈 구간이 거의 없다(RC75). 이어 가는 사이 커밋이 바뀌면 옛 리뷰가 새 커밋의 판정이 될 수 있다(RC80).
→ 압축을 넘는 실행 상태 재개방: 리뷰 단계에서 이미 검사받는 코드가 돈다
(경로 a 로 확인 · 질문은 경로 b)
조사 호출 9/60 · 이 라운드 본체 직접 2
포화 판정 2/5: 아직 — 빈 곳 다섯을 조사했다

### 다음 결정
OQ18: qg 가 이어 갈 수 있는 구간 · 추천: 차등 테스트 전까지
조사를 더 할지 · 추천: 여기서 마치기(남은 셋은 S23 으로 설계에 넘긴 질문)

### 질문
(1) qg 이어 가기 — 「차등 테스트 전까지」 · 「리뷰 전까지」 · 「끝까지 잇고 밝히기」
(2) 조사 마무리 — 「여기서 마치기」 · 「한 번 더 조사」

### 답
→ S24 (qg 이어 가기 — S10 을 바꾼다) · S25 (조사 마무리) · S26 (분해 판단 — 마무리 단계의 질문)

### 조사 13 — orchestrator · R8 · 묶음 10

- 확인 RC53 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#상태 파일 본문의 절 — 2.1.356 에서 --resume 뒤 /compact 는 haiku · sonnet · opus(-p) 와 haiku(대화형 화면) 4/4 에서 skill 이 하나도 안 붙었고, 같은 프로세스는 -p 1/1 · 대화형 1/1 에서 5,142~5,146자와 60,000자로 붙었다. 돌린 파일은 세션 임시 폴더의 ctest/drive3.py · interactive_probe.py
- 확인 RC54 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#상태 파일 본문의 절 — SessionStart(compact) 훅이 단계 파일 경로를 알리자 여섯 번 모두 그 파일을 Read 하고 그 안의 낱말로 답했다. 훅 입력의 칸은 session_id · transcript_path · cwd · source · model · prompt_id · hook_event_name 이고 agent_id 는 없었다. 재개 전후와 압축 뒤의 session_id 는 같았다
- 확인 RC55 — 미확인 — plugins/spec-distill/skills/context-build/references/state-file.md#상태 파일 본문의 절 — 재개한 세션에서 저절로 일어난 압축은 일으키지 못해 재지 못했다. 하위 agent 의 압축에서 이 훅이 도는지도 재지 못했다. 이 기계의 실제 세션에서 2.1.345 이상의 저절로 일어난 압축은 115번, 손으로 한 압축은 6번이다
- 확인 RC56 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md#게이트 — 치환한 글에서 되풀이되는 확인 줄을 빼면 quality-pipeline Step 3 은 약 18,976자, Final verdict 는 약 19,569자다. spec-review 게이트는 하위 절까지 36,230자(빼면 약 32,459자)로 남고, 그 안에 결정 줄 기록 4,390자 · 승인 줄 4,809자 · 커밋 3,163자 · 참고 목록 5,518자처럼 따로 하는 일이 들어 있다

- 확인 RC57 — 확인 — shared/test-selection/run-test-selection.sh#UT_PROBE — 검사받는 코드가 처음 도는 자리는 테스트 실행이 아니라 그 앞의 테스트 배정이다. unittest 후보가 있으면 준비 명령을 돌리고 테스트 모듈을 불러온다. 후보가 없으면 테스트 실행이 처음이다
- 확인 RC58 — 확인 — plugins/quality-gates/scripts/qg-worktree.sh#git worktree add --detach — 일회용 트리를 만들 때 저장소의 post-checkout 훅이 돌 수 있다(README 가 부채로 적었다). 범위 모드에서는 리뷰보다 앞이다
- 확인 RC59 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#tail -n 1 "$RV/synth-review.out" — 리뷰 결과 줄은 코드가 돌기 전에 만들어지고 이미 실행 임시 폴더의 파일에 있다. 그 폴더 경로는 세션 폴더의 run-tmp.txt 에 있다
- 확인 RC60 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#"$QG/scripts/setup-qg.sh" --ensure — 시작 절차가 실행 임시 폴더와 단계 산출물을 지운다. 압축 뒤 처음부터 부르면 이어 쓸 결과가 먼저 사라진다
- 확인 RC61 — 확인 — plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md#생명주기 — 지금 단계와 「검사받는 코드가 이미 돌았다」 를 적는 칸이나 파일이 없다. 이 문서의 「매 실행 새로 만든다」 는 --ensure 가 있으면 그대로 두는 구현과 다르다
- 확인 RC62 — 확인 — plugins/quality-gates/tests/test_verdict_no_reread.sh#tamper_session() — 판정이 파일을 다시 읽지 않는지 재는 테스트는 파일 넷만 변조한다. 새 기록 파일을 쓰면 이 목록에 더해야 한다. 결과 줄을 내는 펜스 셋은 글자나 마지막 줄이 고정돼 있다
- 확인 RC63 — 확인 — plugins/quality-gates/scripts/review-diff.sh#QG_NAMES= — 세션 폴더에 새 파일을 두려면 이 허용 목록 · 시작 때 지우는 목록 · 상태 파일 문서에 함께 올려야 한다
- 확인 RC64 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#리포 밖에 남는 것은 이 값뿐이다 — e2e 앞 지문 해시는 변조를 드러내려고 일부러 대화에만 둔다
- 확인 RC65 — 미확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#a resumed session gets a new id — 이 문장은 재개하면 세션 id 가 바뀐다고 적는다. RC54 의 시험(claude --resume)에서는 바뀌지 않았다. 다른 재개 방식은 재지 못했다
- 확인 RC66 — 확인 — plugins/spec-distill/tests/test_stage_read_budget.sh#BASE_INTERVIEW=1587 — 컨텍스트 쌓기 본문과 finishing.md 의 줄 합 · 의도 맞추기 본문 · roadmap-draft 폴더 전체에 줄 수 상한이 이미 있다. 컨텍스트 쌓기의 다른 참고 파일은 세지 않는다
- 확인 RC67 — 확인 — plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh#앞 5,000토큰 안에서 시작한다 — artifact-critique 와 intent-sync 의 테스트가 「압축 뒤 앞 5,000토큰만 다시 붙는다」 는 옛 전제로 글의 자리를 묶고 있다. intent-sync 는 본문 500줄 이하도 본다
- 확인 RC68 — 확인 — plugins/spec-distill/tests/test_team_docs.py#self.assertEqual(heads — team-files.md 의 절 제목 11개를 글자와 차례까지 견준다. 이 파일을 나누면 고쳐야 한다. 이 파일은 절차가 아니라 형식 정본이고 일마다 다른 절을 찾아 읽는다
- 확인 RC69 — 확인 — plugins/quality-gates/tests/lib/reconstruct-skill.sh#되접히지 않은 조건부-로드 포인터 — quality-pipeline 에 단계 파일 포인터를 더하면 이 헬퍼가 실패한다. 지금은 두 절만 안다
- 확인 RC70 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md#<!-- ledger-open:begin --> — spec-review 와 reviewing-brief 의 표지 · 원장 열기 블록은 문서 변수 · 루트 변수 · 실패 문장만 다르다
- 확인 RC71 — 확인 — plugins/project-init/hooks/hooks.json#PostToolUse — 배포되는 훅은 project-init 의 이것 하나다. spec-distill 과 quality-gates 에는 훅이 없다
- 확인 RC72 — 확인 — plugins/spec-distill/scripts/ledger_marker.py#reviewing-by — 도는 문서 리뷰는 원장 폴더에 세션 id 를 남긴다. 컨텍스트 쌓기 상태 파일과 qg 결과 폴더에도 세션 id 가 있다. 의도 맞추기 기록에는 없고 project-init 에는 진행 파일이 없다
- 확인 RC73 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#**`next` 를 부르고 그 할 일대로 한다.** — 머지 앞 리뷰는 진행을 상태 파일에 두고 압축 뒤 next 한 번으로 할 일을 다시 받는다. 레포에 이미 있는 이어 가기 방식이다
- 확인 RC74 — 확인 — plugins/quality-gates/skills/artifact-critique/SKILL.md#artifact_stagnation.py --this — 직전 라운드의 stagnation_keys 는 대화에서 채워 넣는 값이다

### 조사 14 — repo-researcher · R8 · 묶음 11

모든 경로는 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/skill-size-compaction/` 기준 상대 경로다. 파일을 읽기만 했고 테스트는 돌리지 않았다. 「깨진다」는 테스트 코드를 읽고 낸 추론이다.

줄임말
- SK = `plugins/quality-gates/skills/quality-pipeline/SKILL.md`
- DT = 같은 폴더의 `references/differential-test.md`, SF = `references/state-file-format.md`
- NR = `plugins/quality-gates/tests/test_verdict_no_reread.sh`
- RTS = `shared/test-selection/run-test-selection.sh`
- `$RD` = `<repo>/.claude/quality-gates/<sid>/` (레포 안), `$RV` = `$TMPDIR/qg-run.*`, `<memo>` = `$TMPDIR/qg-memo.*`

## 검사받는 코드가 처음 실행되는 자리

1. **D2 의 `assign` (DT:171)**. unittest 로 볼 파이썬 테스트 후보가 있고 head_tree 가 일회용 트리일 때만이다. `unittest_probe` 가 준비 명령(RTS:389, 예: pip install)을 돌리고 테스트 모듈을 import 한다(RTS:482).
2. **D3 의 `run` (DT:206)**. 1 이 해당하지 않으면 여기가 처음이다. 준비 명령 RTS:389 → 러너 확인 → 테스트 RTS:736~.
3. **예외, git 훅**. `git worktree add` (`qg-worktree.sh:183`)는 훅을 끄지 않는다. 레포의 `post-checkout` 이 돌 수 있다고 README:484-486 이 부채로 적었다. 범위 모드면 P2b(SK:135), 그 밖은 D1(DT:108-113)이 가장 이른 자리가 된다.
4. **그 밖의 경로**. D2 의 「조사용 실행」(DT:165)은 자리가 고정돼 있지 않다. 차등 kill switch 가 켜지면 D2~D3 도 e2e 부팅도 돌지 않는다.

아래 표의 앞/뒤는 1·2 기준이다.

## 표 A: 판정이 받는 결과 줄

(6)의 「예」는 P2 가 지운다는 뜻이다. 범위 · 리뷰 · 차등 · e2e 줄은 `qg-verdict-args:` 꼴이다.

| 값 | (1) 만드는 곳 | (2) 때 | (3) 파일 | (4) 없어지면 | (5) 파일에서 되살리면 깨지는 NR 확인 | (6) P2 가 지우나 |
|---|---|---|---|---|---|---|
| 범위 `--sha` | P2b 리뷰 트리 펜스의 마지막 줄 (SK:140) | 앞. 단 같은 펜스의 worktree add 뒤에 찍힌다(예외 3) | 줄은 대화에만. 원천 `$RD/range-scope.txt` 는 있다 | `end:` 에서 다시 낸다 | 판정 펜스가 range-scope 를 읽으면 `case_trivia_and_scope_empty_fences` · `case_final_verdict_ignores_tampered_session`(끝이 1111111 로 변조됨). 저장 줄을 펜스 끝에 두면 `case_scope_e2e_producers` | 원천: 예 |
| 리뷰 | Step 3.9 `synthesize_findings.py --verdict-args` (SK:776-784) | 앞 | **이미 있다**: `$RV/synth-review.out` 의 마지막 줄 | 파일에서 읽거나 `$RV` · `$RD` 재료로 3.9 만 다시 돈다. 판정 입력 인자는 표 B 의 값이 필요하다 | 판정 펜스가 이 파일을 읽으면 `case_final_verdict_ignores_tampered_session`(대역이 이 파일을 지움). 저장 줄을 펜스 끝에 두면 `case_review_axis_synthesis_…`(마지막 명령이 `tail` 이어야 함) | `$RV` 째로 예 |
| 되올린 뒤 리뷰 | 되올리기 뒤 3.9 재실행 (SK:848-849) | **뒤** | 같은 파일을 덮는다(`>`). 처음 리뷰 줄은 그때부터 대화에만 | 사용자가 고른 번호가 있어야 다시 낸다 | 빈 자리를 파일로 채우면 `case_bad_lines_fail_closed` 의 「RR 빈 줄」. 느슨하면 `case_restore_line_cannot_loosen` | `$RV` 째로 예 |
| 차등 | D5 의 `verdict.py --emit-args` (DT:274-278). D5 전에 끝나면 D7 (DT:320), kill switch 면 SK:968 | D5 는 **뒤**. kill switch 와 메모 실패는 코드 실행 없음 | 줄은 대화에만. 원천 `$RD/differential.yaml` 은 있다 | 사본에서 다시 낼 수 있으나 코드 실행 뒤의 파일이다 | 판정 펜스가 사본을 읽으면 `case_final_verdict_ignores_tampered_session`(99) · 「차등 줄 없음」 · trivia/빈 diff. D7 · kill switch 펜스가 stdout 을 더 내면 `case_differential_line_producers`(출력 전체가 같아야 함) | 원천: 예 |
| e2e | E6 의 `printf` (SK:1140) | 보통 **뒤** | 대화에만. 걸었으면 `e2e-record.md` · `e2e-flip.md` 가 남지만 칸 값 자체는 없고, 안 걸은 사유는 어느 파일에도 없다 | 칸을 알면 E6 만 다시 돈다. 모르면 질문이나 걷기를 다시 한다 | 빈 자리를 채우면 「e2e 줄 없음」(채울 파일이 픽스처에 있을 때). E6 펜스에 한 줄이라도 더하면 `case_scope_e2e_producers`(펜스 전체가 그 printf 한 줄이어야 함) | 원천: 예 |

**NR 이 잡지 못하는 것**: 별도 펜스가 파일에서 줄을 읽어 자리에 붙이면 NR 의 실행 확인은 깨지지 않는다. 변조 대역은 `synth.out` · `synth-review.out` · `differential.yaml` · `range-scope.txt` 만 건드린다(NR:92-96). 새 파일을 쓰면 대역에 더해야 이빨이 생긴다. SK:1151 의 「줄은 그 줄을 낸 펜스의 출력에서만 가져온다」와도 부딪힌다. 이 문장을 직접 확인하는 단언은 NR 에 없다.

## 표 B: 단계 사이 값

NR 은 아래 값을 직접 확인하지 않는다. 예외만 적었다.

| 값 | (1) 만드는 곳 | (2) 때 | (3) 파일 | (4) 없어지면 | (6) P2 가 지우나 |
|---|---|---|---|---|---|
| e2e 지문 해시 | E1 `e2e-state.sh fingerprint` (SK:1024 · 1051) | 차등 실행보다 **뒤**, 앱 부팅보다는 앞 | 해시는 대화에만(의도된 것, SK:1027). 지문 본문은 `$RD/e2e-before.txt` | 파일을 다시 해시하면 변조 검출이 사라진다. 없으면 판정안이 `미확인(걷기 뒤 지문 실패)` (SK:1085). 걷기는 E1 부터 다시 할 수 있다 | 본문: 예 |
| 메모 폴더 경로 | D0 `qg-worktree.sh memo-init` (DT:46) | 앞 | **경로는 대화에만**. 표지 `.qg-memo` 는 빈 파일이라 어느 실행 것인지 모른다 | 확실히 되찾을 길이 없다. 코드 실행 전이면 D0 를 다시 돈다. 옛 폴더는 남는다 | **아니오** |
| `$RV` 경로 | Step 3 펜스 (SK:382-388) | 앞 | `$RD/run-tmp.txt` | 파일에서 읽는다 | 예, 폴더와 기록 둘 다 (SK:79) |
| scope0 | D0 판별 펜스 (DT:66-67) | 앞 | 대화에만 | 범위 파일에서 다시 낸다. 그러면 D1 의 대조가 같은 파일끼리의 비교가 된다 | 원천: 예 |
| 기준선 커밋 | range/topic 은 위 펜스의 `boundary=`, session 은 `resolve-baseline.sh` (DT:59) | 앞 | 대화에만 | 다시 낸다. session 은 그 사이 `origin/HEAD` 가 움직이면 달라질 수 있다 | 원천: 예 (session 은 원천 파일 없음) |
| head_tree · head_commit | D1 (DT:116) | 앞 | 대화에만. 트리 자리는 `.claude/worktrees/qg-head-<sid8>` 로 고정 | D1 을 다시 돈다. 남은 트리는 `clear_stale_copy` 가 지운다 | 아니오 |
| base_tree | D4 (DT:233) | **뒤** | 대화에만. 자리는 `qg-base-<sid8>` 로 고정 | D4 를 다시 돈다 | 아니오 |
| project_dir | P0 `pwd`, 범위 모드는 P2b | 앞 | P0 값은 대화에만. 범위 모드는 `$RD/review-tree.txt` | cwd 가 같으면 `pwd` 로 다시 낸다 | review-tree.txt: 예 |
| 세션 id | 환경 변수 | 앞 | `result.md` 머리글 · 폴더 이름 | `CLAUDE_CODE_SESSION_ID`. 틀리면 setup 이 알려 준다 | 해당 없음 |
| 인자(branch · --paths glob · range) | 사용자 | 앞 | range 값은 `range-scope.txt` 의 `spec:`, 잠금은 `suite-lock-path.txt`. **branch · --paths glob 은 대화에만** | 다시 낼 수 없다 | range: 예, 잠금: setup 이 지움 |
| Step 1c 의 `degraded` · `files` · 모드 | `review-diff.sh` stdout | 앞 | **`degraded:` · `mode:` 는 파일에 없다**. 경로 수는 `review-i1.names` 로 짐작 | 1c 만 다시 돈다 | `review-i*`: 예 |
| `$changes_exist` · `$degraded` | Step 1b `check-review-scope.sh` | 앞 | 대화에만 | 1b 만 다시 돈다 | 해당 없음 |
| `intent:` 줄 | P3 | 앞 | `$RV/intent-src.txt` 첫 줄(Step 3 뒤부터) | 파일, 또는 P3 재실행 | `$RV` 째로 예 |
| 리뷰어 응답 · 지적 · 각도 | Step 3 · 3.5 | 앞 | `$RV/resp-*` · `findings.yaml` · `recritic.*` · `angles.txt` | 대조는 `check-reviewer` 로 다시 낸다. codex 산출물 경로는 SK 가 정하지 않아 대화에만 | `$RV` 째로 예 |
| 되올릴 번호 | 사용자 답 (Step 4.5) | **뒤** | 되올린 뒤에는 `synth.out` 의 `restored:` 줄 | 되올리기 전이면 다시 묻는다 | `$RV` 째로 예 |
| e2e 승인 시나리오 · 게이트 답 | 사용자 답 | **뒤** | 부팅 명령만 `e2e-cmd.txt`, 걷기마다 `e2e-record.md` | 다시 묻는다 | 예 |
| 고칠 목록 | Step 4.5, 모델이 씀 | **뒤** | 기록 펜스 전까지 대화에만 | `synth.out` 과 `differential.yaml` 에서 다시 쓴다 | 해당 없음 |

- **메모 경로의 NR 예외**: D5 펜스가 메모 경로를 `$RD` 파일에서 읽게 바꾸면 `case_differential_line_producers` 가 깨진다. 이 테스트는 `<memo>` 글자를 치환해 돌린다(NR:349).
- **누가 쓸 수 있나**: `$RD` 는 레포 안의 보통 파일이다. 차등 테스트는 레포 코드를 「호스트 권한으로」 돌리므로(SK:961-962) 그 코드도 쓸 수 있다. `$RV` · `<memo>` 도 같은 사용자의 임시 폴더라 막는 장치가 없다. qg 자기 agent 둘(security-reviewer · code-recritic)은 `Read, Grep, Glob` 뿐이고, codex 는 `-s read-only` 다.

## repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "shared/test-selection/run-test-selection.sh"
    anchor: "unittest_probe — \"${PY_ARGV[@]}\" -c \"$UT_PROBE\" \"$res\" \"${files[@]}\""
    line: 482
    claim: "D2 의 assign 이 unittest 후보를 import 하고 그 전에 준비 명령(389)을 돌린다. 이 경우 검사받는 코드의 첫 실행은 D3 가 아니라 D2 다"
    touches: []
    decides: [OQ16]
  - id: RC2
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "## D3 HEAD 축 실행"
    line: 206
    claim: "unittest 후보가 없으면 검사받는 코드의 첫 실행은 D3 의 run-test-selection.sh run 이다"
    touches: []
    decides: [OQ16]
  - id: RC3
    path: "plugins/quality-gates/scripts/qg-worktree.sh"
    anchor: "git worktree add --detach \"$wt\" \"$sha\""
    line: 183
    claim: "일회용 트리 만들기는 git 훅을 끄지 않는다. README 484-486 이 post-checkout 훅이 돌 수 있다고 적었다. 범위 모드면 P2b 가 가장 이른 실행 가능 자리다"
    touches: []
    decides: [OQ16]
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "tail -n 1 \"$RV/synth-review.out\""
    line: 784
    claim: "리뷰 결과 줄은 차등 테스트 전에 만들어지고 $RV/synth-review.out 의 마지막 줄로 이미 파일에 있다"
    touches: []
    decides: [OQ16]
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "Step 3.9 의 펜스를 같은 판정 입력에 같은 `--restore-lowered <번호들>` 을 더해 다시 돌린다"
    line: 848
    claim: "되올리면 같은 펜스가 synth-review.out 을 > 로 덮는다. 처음 리뷰 줄은 그 뒤 대화에만 남는데 판정 펜스는 두 줄을 모두 요구한다"
    touches: []
    decides: [OQ16]
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "printf 'qg-verdict-args: --sha %s\\n'"
    line: 140
    claim: "범위 결과 줄은 stdout 에만 나온다. 원천인 range-scope.txt 의 end: 에서 다시 낼 수 있다"
    touches: []
    decides: [OQ16]
  - id: RC7
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "python3 \"$QG/scripts/verdict.py\" --emit-args --differential \"$RD/differential.yaml\""
    line: 275
    claim: "차등 결과 줄은 테스트가 돈 뒤 세션 폴더 사본에서 만들어져 stdout 에만 나온다"
    touches: []
    decides: [OQ16]
  - id: RC8
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "printf 'qg-verdict-args: --e2e %s%s\\n' '<e2e 칸>' '<뒤집음>'"
    line: 1140
    claim: "e2e 결과 줄은 모델이 채운 칸으로 stdout 에만 나온다. 걷지 않은 실행의 칸 값은 어느 파일에도 없다"
    touches: []
    decides: [OQ16]
  - id: RC9
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "before 지문 파일은 리포 안에 있어 띄운 앱이 고쳐 쓸 수 있고, 리포 밖에 남는 것은 이 값뿐이다"
    line: 1028
    claim: "e2e 지문 해시는 변조를 드러내려고 일부러 대화에만 둔다. $RD 에 적으면 그 목적이 사라진다"
    touches: []
    decides: [OQ16]
  - id: RC10
    path: "plugins/quality-gates/scripts/qg-worktree.sh"
    anchor: "memo-init) — : > \"$memo_p/.qg-memo\""
    line: 320
    claim: "메모 폴더 경로는 stdout 에만 나오고 표지는 빈 파일이다. 세션 폴더에 기록이 없고 P2 도 치우지 않는다"
    touches: []
    decides: [OQ16]
  - id: RC11
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "printf '%s\\n' \"$RV\" > \"$RD/run-tmp.txt\""
    line: 383
    claim: "실행 임시 폴더 경로는 세션 폴더에 적히므로 대화가 없어져도 되찾을 수 있다"
    touches: []
    decides: [OQ16]
  - id: RC12
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "`scope0` 와 기준선 커밋을 기억해 둔다 — D1 이 대조한다"
    line: 75
    claim: "scope0 와 기준선 커밋은 대화에만 있고 D1 이 스코프 파일과 대조한다. 같은 파일에서 다시 내면 대조가 독립이 아니게 된다"
    touches: []
    decides: [OQ16]
  - id: RC13
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**P2 — setup.** 의 rm -f \"$RD/differential.yaml\" … 펜스"
    line: 79
    claim: "P2 는 $RV 폴더와 run-tmp.txt, 단계 산출물 22개 이름, review-i* 를 지운다. 압축 뒤 P2 부터 다시 돌면 이어 쓸 기록이 사라진다"
    touches: []
    decides: [OQ16]
  - id: RC14
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "if grep -q '^## 판정$' \"$RD/result.md\""
    line: 81
    claim: "result.md 가 있고 ## 판정 이 없으면 끝나지 않은 실행으로 다룬다. 끝남은 이 줄로 가르지만, 진행 중과 중단은 구별하지 못한다"
    touches: []
    decides: [OQ15, OQ16]
  - id: RC15
    path: "plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md"
    anchor: "## 생명주기 — 매 실행 세션 폴더를 새로 만들고"
    line: 83
    claim: "이 문서는 매 실행 폴더를 새로 만든다고 적는다. RC16 과 충돌한다"
    touches: []
    decides: [OQ16]
  - id: RC16
    path: "plugins/quality-gates/scripts/setup-qg.sh"
    anchor: "if [[ \"$ENSURE_MODE\" == \"true\" ]] && [[ -f \"$STATE_FILE\" ]]"
    line: 267
    claim: "--ensure 이고 result.md 가 있으면 폴더를 그대로 두고 끝난다. P2 의 첫 호출이 --ensure 다"
    touches: []
    decides: [OQ15, OQ16]
  - id: RC17
    path: "plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md"
    anchor: "## 형식 · 같은 폴더의 다른 파일"
    line: 92
    claim: "결과 줄, 현재 단계, 검사받는 코드가 이미 돌았다는 표시를 담는 칸이나 파일이 없다"
    touches: []
    decides: [OQ15, OQ16]
  - id: RC18
    path: "plugins/quality-gates/tests/test_verdict_no_reread.sh"
    anchor: "tamper_session()"
    line: 92
    claim: "변조 대역은 synth.out · synth-review.out · differential.yaml · range-scope.txt 만 건드린다. 판정 펜스가 이들을 읽으면 깨지지만, 새 파일이나 별도 펜스로 되살리는 길은 잡지 못한다"
    touches: []
    decides: [OQ16]
  - id: RC19
    path: "plugins/quality-gates/tests/test_verdict_no_reread.sh"
    anchor: "case_bad_lines_fail_closed"
    line: 148
    claim: "리뷰 · 차등 · e2e · 되올림 자리가 비면 판정 없이 멈춰야 한다. 빈 자리를 파일 값으로 채우는 대비책은 이 확인과 부딪힌다"
    touches: []
    decides: [OQ16]
  - id: RC20
    path: "plugins/quality-gates/tests/test_verdict_no_reread.sh"
    anchor: "case_scope_e2e_producers — assert_eq \"$e6\""
    line: 379
    claim: "E6 펜스는 printf 한 줄과 글자가 같아야 하고, 리뷰 트리 펜스와 Step 3.9 펜스는 마지막 줄이 고정이다(375, 314). 저장 줄은 E6 에는 못 넣고 나머지 둘은 마지막 줄 앞에만 넣을 수 있다"
    touches: []
    decides: [OQ16]
  - id: RC21
    path: "plugins/quality-gates/tests/test_verdict_no_reread.sh"
    anchor: "SKILL=\"$PLUGIN_ROOT/skills/quality-pipeline/SKILL.md\""
    line: 15
    claim: "판정 · e2e · kill switch · Step 3.9 펜스를 SKILL.md 의 제목과 표지로 뽑는다. 이 절들을 다른 파일로 옮기면 테스트도 고쳐야 한다"
    touches: []
    decides: [OQ14]
  - id: RC22
    path: "plugins/quality-gates/scripts/review-diff.sh"
    anchor: "QG_NAMES="
    line: 255
    claim: "세션 폴더의 새 파일 이름은 이 허용 목록에 있어야 한다. 없으면 .claude 를 무시하지 않는 레포에서 리뷰할 변경으로 잡힌다. test_review_diff.sh 594-617 이 P2 목록 · 상태 문서 · 이 문법을 함께 확인한다"
    touches: []
    decides: [OQ16]
  - id: RC23
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "이 판정 입력은 이 Step 1c 출력에서 바로 나온다 — 레포 안 파일을 나중에 다시 읽지 않는다"
    line: 288
    claim: "Step 1c 의 degraded 는 error-axis 판정 입력인데 stdout 에만 있다. 잃으면 1c 를 다시 돌려야 한다"
    touches: []
    decides: [OQ16]
  - id: RC24
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "호스트 권한으로 돌린다"
    line: 962
    claim: "차등 테스트는 검사받는 코드를 호스트 권한으로 돌린다. 그 뒤 세션 폴더와 임시 폴더의 파일은 그 코드가 고쳤을 수 있다"
    touches: []
    decides: [OQ16]
unanswered: "압축 뒤 SKILL.md 본문과 인자가 대화에 어떻게 남는지는 이 레포로 답할 수 없다"
```

## SF(상태 파일 문서)와 겹치는 자리

- **`result.md`**: 최종 판정 전에는 머리글과 제목뿐이다. 절은 판정 뒤 기록 펜스가 한꺼번에 덧붙인다. `## 판정` · `## 범위` · `## 차등 테스트` · `## e2e` 가 결과 줄의 원천과 겹치지만, 끝난 뒤의 기록이라 이어 가기에는 쓸 수 없다.
- **`## 판정` 제목은 이미 쓰임이 있다**: P2 가 「끝난 실행」 표지로 읽고(SK:81), 게시 펜스가 실행 수를 센다(SK:1576). 진행 기록을 `result.md` 에 두려면 이 제목을 피해야 한다.
- **SF 가 이미 이름을 정한 파일**: `range-scope.txt` · `topic-scope.txt` · `review-tree.txt` · `run-tmp.txt` · `differential.yaml` · `verdict.out` · `e2e-*` · `review-i1.*` · `suite-lock-path.txt`. 표의 원천 파일 대부분이 여기 든다.
- **SF 에 없는 것**: 결과 줄, 메모 경로, scope0, 기준선, 지문 해시, 단계 표시. `$RV` 안의 파일 이름도 나열하지 않는다(리뷰어 응답 사본이 `$RV` 에 있다고만 적는다).
- **밖에서 읽는 쪽**: spec-distill 지휘자가 `result.md` 의 세 절과 `findings-pre-merge.yaml` 을 이름으로 읽는다(SF:9-11). 이름을 바꾸면 함께 바꿔야 한다.

## 확인하지 못함

- `pr-review-toolkit` 리뷰어의 도구 목록은 이 레포에 없다. 그들이 Step 3 에서 검사받는 코드를 실행할 수 있는지 모른다.
- codex 가 읽기 전용 샌드박스 안에서 레포 명령을 실행하는지는 이 레포로 확정할 수 없다. 쓰기는 막힌다고 러너 주석이 적는다.
- 압축 전후로 세션 id 가 그대로인지 확인하지 못했다. SK:100 은 재개(resume) 때 바뀐다고만 적는다.
- NR 밖의 테스트(`test_e2e_docs.sh` · `test_differential_procedure.sh` 등)가 저장 줄 추가로 깨지는지는 전수로 보지 않았다.

### 조사 15 — repo-researcher · R8 · 묶음 11

# 업무 단위 지도: SKILL.md 여덟 + 참고 파일 넷

작업 폴더: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/skill-size-compaction` (아래 경로는 이 폴더 기준)

## 읽는 법과 한계
- 12개 파일을 모두 끝까지 읽었다. 테스트는 돌리지 않았다(Bash 없음).
- **글자 수**: 파일 전체는 ripgrep 으로 센 값이다. quality-pipeline · team-files · qg-review · reviewing-document 의 단위는 경계마다 센 값을 0.1k 로 반올림했다. 나머지 파일의 단위는 읽으며 어림했다(±15% 안팎).
- **테스트 칸**: 표지 이름(`<!-- X:begin -->`)이나 절 제목을 grep 해서 이름이 나온 파일이다. 전부가 펜스를 뽑아 돌리는지, 글자만 보는지는 파일마다 가르지 못했다. 「파일 목록만」은 그 SKILL 을 보는 테스트는 있으나 이 단위에 묶이는지는 확인하지 못했다는 뜻이다.
- 약칭: `sd/` = `plugins/spec-distill/tests/`, `qg/` = `plugins/quality-gates/tests/`, `sh/` = `shared/tests/`.
- 넘기는 값: 「대」 = 대화에만, 「파」 = 파일(디스크 · git)에.

| 파일 | 전체 글자 | 파일 이름을 부르는 테스트 수 |
|---|---|---|
| quality-pipeline/SKILL.md | 113,128 | 59 |
| spec-review/SKILL.md | 69,526 | 44 |
| reviewing-brief/SKILL.md | 55,434 | 37 |
| context-build/SKILL.md | 39,293 | 52 |
| artifact-critique/SKILL.md | 24,771 | 11 |
| project-init/SKILL.md | 20,728 | 4 |
| roadmap-draft/SKILL.md | 20,413 | 14 |
| intent-sync/SKILL.md | 20,332 | 22 |
| team-files.md | 77,562 | 7 |
| finishing.md | 51,737 | 51 |
| qg-review.md | 31,332 | 12 |
| reviewing-document.md | 15,350 | 14 |

(수는 `plugins/*/tests` + `shared/tests` 의 파일 수이고, .tsv · .md · .txt 자료 파일도 몇 개 든다.)

## A. quality-pipeline/SKILL.md
`RD` = `<top>/.claude/quality-gates/<session-id>/`. `RV` = 실행 임시 폴더이고 경로는 `RD/run-tmp.txt` 에 있다.

| 단위 | 줄 | 글자 | 도는 때 | 넘기는 값 | 테스트 |
|---|---|---|---|---|---|
| 머리 · 진입 단계 · 역할 | 1–54 | 3.2k | 진입 한 번 | 대: root | `sh/test_entry_preflight.sh`(파일 목록만) |
| P0–P2 setup | 56–110 | 5.7k | 진입 한 번 | 대: project_dir · session-id / 파: result.md 뼈대 · suite-lock-path.txt | `qg/test_skill_run_contract.sh`, `qg/test_entry_safety_e1_e6.sh` |
| P2b 범위 · 리뷰 트리 | 112–146 | 3.4k | 드묾(range) | 파: range-scope.txt · review-tree.txt / 대: `qg-verdict-args: --sha` 줄 | `qg/test_range_wiring.sh` |
| P3 의도 출처 | 148–185 | 2.8k | 한 번 | 파: intent.md / 대: `intent:` 줄 | `qg/test_skill_run_contract.sh` |
| Flow · trivia 판단 | 187–222 | 2.2k | 한 번 | 대: 판단 | `qg/test_one_pipeline_surface.sh` 등 3 |
| Step 1 · 1a · 1c 범위와 리뷰 diff | 224–316 | 11.1k | 한 번 | 파: topic-scope.txt · review-i1.* / 대: files · degraded · batches 등 stdout 값 | `qg/test_review_diff.sh`, `qg/test_review_scope_composition.sh`, `qg/test_topic_scope_wiring.sh` |
| Step 1b changes-exist | 318–350 | 2.2k | 한 번 | 대: changes_exist · degraded · base | `qg/test_git_derived_scope.sh`, `qg/test_range_wiring.sh` |
| Step 3 리뷰어(임시 폴더 · 구성 · 칸 사본 · dispatch · 응답 대조) | 352–582 | 17.1k | 리뷰어 · 묶음 · 시도마다 | 파: run-tmp.txt · review-i1-slot-* · RV/resp-* / 대: RV 경로 · 리뷰어별 ok/fail | `qg/test_slot_files.sh`, `qg/test_run_tmp_cleanup.sh`, `qg/test_heredoc_nonce.sh` |
| codex 러너 · skip 안내 · 결과 판정 | 584–663 | 4.0k | 한 번 | 파: codex YAML / 대: 배너 · 각도 값 | `qg/test_codex_result_banner.sh`, `qg/test_skill_codex_skip_prose.sh`, `qg/test_codex_gate_observation.sh` |
| Step 3.5 재비판 | 665–762 | 6.8k | 한 번(재시도 1) | 파: RV/findings.yaml · recritic.* · 칸 사본 | `qg/test_slot_files.sh`, `qg/test_synthesize_recritic_slots.py` |
| Step 3.9 리뷰 축 합성 | 764–789 | 1.5k | 한 번(되올리면 다시) | 대: 리뷰 결과 줄 / 파: 같은 줄이 RV/synth-review.out 끝에 | `qg/test_verdict_no_reread.sh`, `qg/test_review_diff.sh` |
| Step 4 합성 · 되올려 다시 합성 | 791–853 | 4.1k | 차등 뒤 한 번 · 되올리기는 드묾 | 파: RV/synth.out · RD/findings-pre-merge.yaml | `qg/test_pipeline_verdict_wiring.sh`, `qg/test_synthesize_pre_merge.py` |
| Step 4.5 판정 보이기 · 낮춘 지적 게이트 · 고칠 목록 | 855–934 | 5.0k | 한 번(게이트는 lowered≥1) | 대: 고른 L 번호 · 고칠 목록 글(기록 펜스가 옮길 때까지) | `qg/test_lowered_gate_wiring.sh`, `qg/test_fix_list_split.sh`, `qg/test_one_pipeline_surface.sh` |
| 차등 테스트 포인터 + kill switch 펜스 | 938–969 | 2.1k(절차는 `references/differential-test.md` 19.1k) | 한 번 | 파: differential.yaml · differential-not-counted.md · suite-overlap.txt / 대: 차등 결과 줄 | `qg/test_differential_procedure.sh`, `qg/lib/reconstruct-skill.sh` 를 쓰는 셋 |
| e2e 걷기 E0–E6 | 971–1143 | 9.8k(+`references/e2e.md` 7.1k) | 한 번, E1–E5 는 시나리오마다 | 파: e2e-*.txt/tsv/md / 대: E1 의 sha256(일부러 파일에 안 둠) · e2e 결과 줄 | `qg/test_e2e_docs.sh`, `qg/test_e2e_state.sh` |
| 최종 판정 펜스 | 1145–1254 | 6.8k | 끝 한 번 | 파: verdict.out | `qg/test_verdict_no_reread.sh`, `qg/test_e2e_docs.sh`, `qg/test_skill_run_contract.sh` 등 5 |
| trivia 판정 펜스 | 1256–1318 | 3.6k | 드묾 | 파: verdict.out | `qg/test_verdict_no_reread.sh`, `qg/test_e2e_docs.sh` |
| 걸러진 diff 빈 실행 판정 펜스 | 1320–1391 | 4.2k | 드묾 | 파: verdict.out | 위 둘 + `qg/test_review_scope_composition.sh` |
| result.md 기록 | 1393–1441 | 3.5k | 끝 한 번 | 파: result.md 의 절들 | `qg/test_lowered_gate_wiring.sh`, `qg/test_range_wiring.sh` |
| 임시 폴더 · 리뷰 트리 지우기 · 끝 보고 | 1443–1471 | 2.3k | 어느 길로 끝나든 한 번 | – | `qg/test_run_tmp_cleanup.sh` |
| Publish(이해글 · 게시 펜스) | 1473–1616 | 7.6k | 끝 한 번 | 파: comment-head.md · comment.md · publish.* · result.md `## 게시` | `qg/test_publish_pipeline_wiring.sh` |
| kill switch · Rules · 요구 색인 | 1618–1674 | 4.2k | 내내 참조 | – | `qg/test_v_requirements.sh` |

## B. spec-review/SKILL.md

| 단위 | 줄 | 어림 | 도는 때 | 넘기는 값 | 테스트 |
|---|---|---|---|---|---|
| 머리 · 진입 단계 | 1–47 | 3.5k | 진입 한 번 | 대: root | `sh/test_entry_preflight.sh` |
| 진입 검사 `review-entry` | 49–109 | 3.3k | 진입 한 번 | 대: PROCEED/DISABLED | 표지 6: `sd/test_reviewing_spec_entry_fence.sh`, `sd/test_review_entry.py`, `sd/test_review_handoff_order.sh` |
| 입력(`path-assign` · `bundle-entry` · `review-candidates` · 상태 폴더) | 111–216 | 7.0k | 진입 한 번(경로 대입 줄은 펜스마다) | 대: spec_path · repo_root · bundle_path · 번호 대조 경고. STATE_DIR 은 경로에서 다시 낸다 | `sd/test_spec_review_bundle.sh`, `sd/test_team_review_entry.sh`, `sd/test_ledger_wiring.sh` |
| 표지와 원장 열기(`ledger-open`; 드묾 `-takeover` · `-release`) | 218–305 | 6.8k | 라운드마다 | 파: `reviewing-by` / 대: 판결 줄 | 표지 6: `sd/test_ledger_wiring.sh`, `sd/test_ledger_root.sh`, `sd/test_state_storage_e2e.sh` |
| 프로필 · 절차 읽기 · `ledger-guard` | 307–336 | 1.9k | 라운드마다 | 파: 엔진 원장 | `sd/test_ledger_wiring.sh`, `sd/test_state_storage_e2e.sh` |
| codex 게이트 | 338–447 | 6.0k | 라운드마다 | 파: docreview-codex.yaml / 대: skip 줄 | `sd/test_reviewing_spec_residue.sh`, `sd/test_reviewing_spec_disclosure.sh`, `sd/test_reviewing_spec_entry_fence.sh` |
| 탐지 · 재비판 dispatch(`profile-content`) | 449–536 | 5.3k | 라운드마다 | 파: critic-i.txt · recritic.txt / 대: 프로필 글 | `sd/test_dispatch_profile_inline.sh`, `sh/test_model_tier_sites.sh` |
| 라운드 게이트(`extra-approval` · `ask-material`) | 538–601 | 5.7k | 라운드마다 | 파: 원장의 결정 / 대: 상태 · 전문 줄 | `sd/test_ask_material_wiring.sh`, `sd/test_ledger_wiring.sh`, `sh/test_docreview_round_gate_split.sh` |
| 승인 앞 준비(`advice-display` · `advice-all`) | 603–679 | 5.7k | 끝 한 번(수정 뒤 다시) | 파: 설계문서 Deferred to plan · 결정 기록 | `sd/test_distortion_devices.sh`, `sh/test_docreview_advice_procedure.sh`, `sd/test_ledger_wiring.sh` |
| 번호 대조 경고 · `rejected-numbers` · `roadmap-position` | 681–706 | 2.1k | 끝 한 번 | 대: 게이트 앞 글 | `sd/test_spec_review_bundle.sh` |
| 승인 게이트 갈래(→ redecompose.md) | 708–723 | 3.7k | 끝 한 번 / 재분해 드묾 | 대: 고른 답 | `sd/test_proceed_gate_adopters.sh`, `sd/test_plain_gate_templates.sh` |
| 기각 되돌리기 · `decision-line` | 725–768 | 4.9k | 드묾 | 파: 설계문서 결정 기록 | `sd/test_ledger_root.sh`, `sd/test_ledger_wiring.sh` |
| 다음 단계 줄 · 지휘 갈래 · 가드 | 770–796 | 4.4k | 끝 한 번 | 대: 다음 단계 줄 | 파일 목록만 |
| `uncommitted-check` | 798–821 | 1.1k | 끝 한 번 | 대 | `sd/test_reviewing_spec_entry_fence.sh`, `sd/test_review_hook_removed.py` |
| 승인 줄 `roadmap-approval` | 823–881 | 4.1k | 드묾(로드맵 에픽) | 파: 지휘 기록 | `sd/test_spec_review_commit_fence.sh`, `sd/test_review_handoff_order.sh` |
| 커밋 `spec-commit` | 883–917 | 3.2k | 끝 한 번 | 파: 커밋 | 위 둘 |
| degrade 채널 읽기 | 919–939 | 1.7k | 게이트마다 | 파: fin.json | 파일 목록만 |

## C. reviewing-brief/SKILL.md (context-build Step A.5 가 부른다. 진입 단계 없음)

| 단위 | 줄 | 어림 | 도는 때 | 넘기는 값 | 테스트 |
|---|---|---|---|---|---|
| 머리 · 입력 · 「머리」 펜스 | 1–67 | 4.9k | Bash 호출마다 앞에 | 대: PAYLOAD · AUDIT(Skill 인자) / 파: brief 상태 파일 | `sd/test_brief_review_entry.sh` |
| kill switch · degrade 기록 | 69–96 | 2.9k | 사건마다 | 파: 상태 파일 brief_review_degradations | `sd/test_web_kill_switch.sh`(파일 목록만) |
| 표지와 원장 열기(`-takeover` 드묾) | 98–174 | 5.6k | 라운드마다 | 파: `reviewing-by` | spec-review 와 같은 표지 테스트 |
| 모델 판단 건너뜀 | 176–188 | 1.2k | 드묾 | 파: audit §2 대기 줄 | 파일 목록만 |
| 진입 게이트(의존 · 구조 · 원문 완전성) | 190–268 | 8.5k | 라운드마다 | 대: rc · 사유 / 파: audit §4 | `sd/test_check_verbatim_coverage.sh`, `sd/test_brief_review_entry.sh` |
| 프로필 · 번들 조립 | 270–339 | 6.0k | 라운드마다 | 파: STATE_DIR/brief-bundle.md | 파일 목록만 |
| 절차 읽기 · `ledger-guard` | 341–367 | 1.8k | 라운드마다 | 파: 원장 | `sd/test_ledger_wiring.sh` |
| codex 게이트 | 369–467 | 6.0k | 라운드마다 | 파: docreview-codex.yaml | `sd/test_brief_review_meta.sh`, `sd/test_reviewing_brief_residue.sh`, `sd/test_reviewing_brief_skill.sh` |
| dispatch(`critic-select` · 웹/비웹 탐지 · 재비판) | 469–638 | 9.3k | 라운드마다 | 파: critic-i.txt · recritic.txt / 대: CRITIC_AGENT | `sd/test_reviewing_brief_critic_select.sh`, `sd/test_dispatch_profile_inline.sh` |
| 수정 권한 | 640–654 | 1.2k | 수정 때 | 파: payload · audit · state | 파일 목록만 |
| 게이트(`extra-approval` · `ask-material`) | 656–726 | 4.6k | 라운드마다 | 파: 원장 / 대: 두 줄 | `sd/test_ask_material_wiring.sh`, `sd/test_reviewing_brief_skill.sh` |
| Step B 로 돌아감 · degrade 채널 | 728–766 | 3.3k | 끝 한 번 | 대: 게이트 결과 · 두 줄 / 파: audit §5 | `sd/test_reviewing_brief_skill.sh` |

## D. context-build/SKILL.md
상태 파일 `<줄기>.state.md` 가 추적되는 진행 파일이고 라운드 값은 거의 다 여기 쓴다.

| 단위 | 줄 | 어림 | 도는 때 | 넘기는 값 | 테스트 |
|---|---|---|---|---|---|
| 머리 · 진입 단계 | 1–48 | 2.7k | 진입 한 번 | 대: root | `sh/test_entry_preflight.sh` |
| @경로 풀기 · trivia | 50–78 | 2.2k | 진입 한 번 | 대 → 상태 파일 `## 풀린 입력` | `sd/test_seed_at_path_handoff.sh` |
| 상태 파일 열기 `context-state-entry` | 80–102 | 1.6k | 진입 한 번 | 파: 상태 파일 | `sd/test_interview_state_flow.sh`, `sd/test_resume_candidate_names.sh`, `sd/test_state_storage_e2e.sh` |
| 기록 입력(→ record-input.md) | 104–126 | 1.3k | 기록으로 시작할 때 | 파 | `sd/test_record_input_wiring.sh` |
| 상태 스키마 · 비밀값 | 128–177 | 2.8k | 내내 참조 | 파 | 파일 목록만 |
| 라운드 규약 · V1 · 결정 연결 | 179–238 | 4.3k | 라운드마다 | 파: `## R<n>` · open_decisions | 파일 목록만 |
| 조사 계약 배달 `claims-contract` · 3갈래 · repo-researcher | 240–304 | 4.4k | dispatch 마다 | 대: 돌아온 주장 → 파 | `sd/test_research_claims_contract.sh`, `sd/test_research_agents_frontmatter.sh` |
| 웹 조사(`open-research-web` · `fresh-evidence`) | 306–387 | 4.6k | 필요할 때 | 파: 조사 원문 | `sd/test_open_research.sh`, `sd/test_fresh_evidence.sh` |
| 발화 기록 · 상한 · 포화(→ saturation.md) | 389–438 | 3.3k | 라운드 끝마다 | 파: user_statements · research_log | `sd/test_saturation_reference.sh` |
| coverage-mapper | 440–504 | 4.1k | R1 전 필수 한 번 + 필요할 때 | 파 | `sh/test_model_tier_sites.sh` |
| 닫힘 · 재개방 | 506–521 | 0.9k | 라운드마다 | 파: coverage | 파일 목록만 |
| blind-spot-prober | 523–559 | 2.2k | 필수 한 번 + | 파: 위험 줄 대기 | `sh/test_model_tier_sites.sh` |
| 통과 의례 · steelman(→ steelman.md) | 561–606 | 2.5k | 여러 라운드 / steelman 드묾 | 파 | `sd/test_steelman_builder_scope.sh` |
| seed 입력 · 옛 상태 이전 · kill switch | 608–617, 647–660 | 1.1k | 드묾 | – | `sd/test_seed_input_provenance.sh` |
| 종료 진입(→ finishing.md) | 619–645 | 1.3k | 끝 한 번 | 파: 대기 줄 | `sd/test_stage_split.sh` |

## E. finishing.md (context-build 끝)

| 단위 | 줄 | 어림 | 도는 때 | 넘기는 값 | 테스트 |
|---|---|---|---|---|---|
| 종료 조건 · 나눌지 판단 | 1–52 | 2.6k | 끝 한 번 | 대: 「나눈다」 → payload §7 | `sd/test_stage_split.sh`, `sd/test_decompose_surface.sh` |
| Step A 1–3 결과물 쓰기 · S1 싣기 | 54–128 | 8.6k | 한 번(되묻기면 다시) | 파: payload · audit | `sd/test_first_cell_finishing.sh`, `sd/test_brief_no_statement_cap.sh` |
| Step A 4–8 직렬화 · 인계 · 구조 게이트 | 129–222 | 6.9k | 한 번, 게이트는 통과까지 | 파: audit §1–5 · payload §5 / 대: rc | `sd/test_brief_body.py`(파일 목록만) |
| Step A.5 리뷰 호출 · 되묻기(드묾) | 224–253 | 2.7k | 한 번 | 대: PAYLOAD · AUDIT | `sd/test_brief_review_entry.sh` |
| B-0 확정 후보 | 255–326 | 2.7k | 수정마다 | 파: confirm_repost_count | `sd/test_plain_gate_templates.sh` |
| B-A 참고 목록 `advice-ba` · 박제 | 328–426 | 5.6k | 한 번 | 파: §3 · §5, 표지 풀기 | `sd/test_ledger_wiring.sh`, `sd/test_state_storage_e2e.sh` |
| B-S 건너뛴 것 돌리기 · B-1 부재 질문 | 428–477 | 3.4k | 드묾 | 파: 대기 줄 | `sd/test_superpowers_presence.sh` |
| B-2 게이트 · B-3 응답 · 다음 단계 줄 | 479–614 | 10.5k | 끝 한 번 | 대: 선택 / 파: confirmed | `sd/test_end_gates.sh`, `sd/test_proceed_gate_adopters.sh` |
| 커밋 `context-commit` | 616–686 | 6.8k | 끝 한 번 | 파: 커밋 | 표지 9: `sd/test_end_gates.sh`, `sd/test_finish_commit_roadmap.sh`, `sd/test_interview_state_flow.sh` |
| 상한 답 · 로드맵 줄 · B-4 가드 | 688–708 | 1.9k | 끝 | 대: 다음 줄 | 파일 목록만 |

## F. intent-sync/SKILL.md

| 단위 | 줄 | 어림 | 도는 때 | 넘기는 값 | 테스트 |
|---|---|---|---|---|---|
| 머리 · 진입 단계 | 1–60 | 3.5k | 진입 한 번 | 대: 풀린 입력 | `sd/test_request_framing_entry.sh` |
| 질문 라운드 규칙(끝 표지 `rounds-rules:end`) | 62–78 | 0.9k | 라운드마다 참조 | – | `sd/test_intent_sync_wrap.sh` |
| 걸음 1 grilling 확인 · 워크트리 | 80–185 | 4.8k | 진입 한 번 | 파: 브랜치 · 워크트리 / 대: LOCAL_ONLY_NOTE | `sd/test_context_worktree_entry.sh` |
| 걸음 2 기록 `record-path` | 187–259 | 3.6k | 한 번 + 라운드마다 덧붙임 | 파: `…-intent.md` | `sd/test_intent_sync_blocks.sh`, `sd/test_seed_at_path_handoff.sh` |
| 걸음 3 먼저 읽기 `framing-web` · 걸음 4 라운드 | 261–287 | 1.3k | 한 번 / 라운드마다 | 대: 읽은 사실 / 파: 문답 | `sd/test_request_framing_open.sh` |
| 걸음 5 끝 질문 게이트 | 289–319 | 3.1k | 끝 한 번 | 대: 다음 단계 줄 | `sd/test_end_gates.sh` |
| 커밋 `record-commit` · 가드 | 321–375 | 3.1k | 끝 한 번 | 파: 커밋 | `sd/test_intent_sync_blocks.sh`, `sd/test_request_framing_entry.sh` |

## G. roadmap-draft/SKILL.md

| 단위 | 줄 | 어림 | 도는 때 | 넘기는 값 | 테스트 |
|---|---|---|---|---|---|
| 머리 · 진입 단계 · 진입 검사 | 1–71 | 4.5k | 진입 한 번(RESUME 드묾) | 대: 결과물 경로 | `sd/test_roadmap_draft_skill.sh` |
| 읽기 · 나누기 전 확인 | 73–86 | 1.5k | 한 번 | 대 | 〃 |
| 분해안 표 · 고치기 · 승인 | 88–125 | 4.1k | 고칠 때마다 | 파: 상태 파일 `## 분해안` · `승인:` | `sd/test_decompose_surface.sh`, `sd/test_stage_split.sh` |
| 생성 | 127–167 | 3.4k | 한 번 | 파: 로드맵 폴더 · `## 생성 기록` | `sd/test_roadmap_draft_skill.sh` |
| 커밋 `roadmap-commit` | 169–220 | 4.1k | 한 번 | 파: 커밋 | `sd/test_roadmap_draft_skill.sh`, `sd/test_finish_pr_merge.sh`, `sd/test_decompose_surface.sh` |
| PR · 머지(→ pr-merge.md) · 지휘자 줄 | 222–236 | 0.7k | 끝 한 번 | 대: 지휘자 줄 | `sd/test_finish_pr_merge.sh` |
| 되돌아가는 길 | 238–258 | 2.1k | 드묾 | 파: §7 줄 삭제 · 커밋 | `sd/test_decompose_surface.sh` |

## H. artifact-critique/SKILL.md
표지 테스트: `qg/test_artifact_slots.sh`(펜스를 뽑아 돌림) · `qg/test_critiquing_artifacts_skill.sh`(글자 · 차례) · `qg/test_slot_files.sh`.

| 단위 | 줄 | 어림 | 도는 때 | 넘기는 값 |
|---|---|---|---|---|
| 머리 · 진입 단계 · 개요 · kill switch | 1–55 | 3.4k | 진입 한 번 | 대: root |
| E1–E3 대상 · 브랜치 · 경로 인가 · 규모 | 57–174 | 6.0k | 진입 한 번 | 대: 대상 · 모드 · canonical · effective_max_rounds |
| 0 세션 폴더 · 시작 줄 | 176–210 | 1.9k | 대상마다 한 번 | 파: `<RD>/artifact-critique/` |
| 1–2.5 비평자 · codex · 병합 | 212–288 | 4.6k | 라운드마다 | 파: merged-t<T>-r<R>.yaml |
| 3 반박자 | 290–338 | 3.1k | 라운드마다 | 파: adversarial-t<T>-r<R>.txt |
| 4–4b 합성 · 지적만 받기 끝 | 340–373 | 2.4k | 라운드마다 | 대: converged · kept · stagnation_keys |
| 5–9 수정 · 커밋 · 정체 · 다음 라운드 | 375–429 | 2.1k | 라운드마다 | 파: 커밋 / 대: 라운드 히스토리 · 직전 stagnation_keys |
| 종료 요약 · Law 2 | 431–449 | 1.2k | 끝 한 번 | – |

## I. project-init/SKILL.md
테스트: `plugins/project-init/tests/test_command_contract.py` 가 절 제목 사이를 잘라 글자를 본다(Step 1 · 3 · 3.5 · 4 · 4c · 4e · Law 1 게이트 · Charter 감지).

| 단위 | 줄 | 어림 | 도는 때 | 넘기는 값 |
|---|---|---|---|---|
| 머리 · 진입 단계 | 1–37 | 1.9k | 진입 한 번 | 대: root |
| Step 1 상태 감지 | 39–90 | 3.5k | 한 번 | 대: 판정 · 선택 |
| Step 2–3 전략 질문 | 92–130 | 1.3k | 한 번 | 대: 답 |
| Step 3.5 헌장 스캔 · 질문 · Law 1 게이트 | 132–194 | 3.8k | 한 번(다시 묻기 되풀이) | 대: 답 |
| Step 4 쓰기(4a–4e) | 196–285 | 8.4k | 한 번 | 파: AGENTS.md · CLAUDE.md · docs/git-workflow · docs/project |
| Step 5 보고 | 287–311 | 1.9k | 끝 한 번 | – |

쓰기(Step 4) 전까지의 답은 모두 대화에만 있다.

## J. team-files.md
절차가 아니라 형식 정본이다. 「업무」는 어느 일을 할 때 그 절을 찾아 읽느냐로 갈랐다. 되풀이되는 진입 순서는 없다. 부르는 자리: `conducting-team.md`(5곳) · `conductor-dispatch.md` · `proceed-gate.md` · `roadmap-ontology.md` · `spec-review/SKILL.md:781`.

| 단위 | 줄 | 글자 | 읽는 때 | 테스트 |
|---|---|---|---|---|
| §1 팀 폴더 | 5–44 | 3.2k | 팀 형식 처음 볼 때 | `sd/test_team_docs.py`(제목 11개의 글자와 차례를 등호로 견줌) |
| §2 과제 폴더 · INTENT.md · 사람 줄 · 재분해 · job new | 46–185 | 11.5k | 승인 줄 · 재분해 · 단순 작업 때 | 〃 |
| §3 원자료 · original · check | 187–246 | 9.4k | 로드맵 생성 · 재분해 때 | 〃 + `sd/test_record_input_wiring.sh` |
| §4 sources.md | 248–293 | 1.4k | 생성 · 번호 대조 때 | 〃 |
| §5 결과 파일 · job sync · 결과 대조 · 받음 줄 · record | 295–473 | 14.3k | 일꾼이 돌아올 때마다 | 〃 |
| §6 역할 문서 | 475–490 | 1.3k | 드묾 | 〃 |
| §7–8 규칙 파일 · REVIEW.md | 492–555 | 4.1k | 규칙 고칠 때 | 〃 |
| §9 시작 묶음 | 557–634 | 8.3k | 일꾼 보낼 때마다 | 〃 |
| §10 단계 계산 | 636–759 | 14.1k | 상태 볼 때 | 〃 |
| 사람 줄의 판정(§10 아래) | 761–787 | 2.2k | 관문에서 막혔을 때 | 절 단위 확인 못 함 |
| 걸음표(§10 아래) | 789–852 | 4.7k | 다음 걸음 고를 때 | `sd/test_walk_docs.py` |
| §15 브랜치 사이 흐름 | 854–875 | 3.1k | 참조 | `sd/test_team_docs.py`, `sd/test_conductor_state_branch_docs.py` |

## K. qg-review.md
주 테스트: `sd/test_qg_review_reference.sh`(절 제목으로 잘라 봄), `sd/test_qg_review_state_locks.sh`, `sd/test_qg_review_readable.sh`.

| 단위 | 줄 | 글자 | 도는 때 | 넘기는 값 |
|---|---|---|---|---|
| 호출 줄 · 자리 · 한 박자 · 이미 보낸 것 · 이름으로 청함 · 스위트 잠금 | 1–84 | 7.4k | 보내기 전마다(이름으로 청함은 드묾) | 파: 기계 상태의 살아 있는 agent · 작업 · 쌓인 기록 줄 |
| 머지 앞 리뷰 상태(`qg_review_state.py` 의 next · open · send · back · record · gate · render) | 86–184 | 8.1k | 단계마다, 압축 · 새 세션 뒤에도 | 파: 보관 폴더의 상태 파일 |
| 담당자에게 보내는 글 · 보내기 | 186–229 | 3.7k | 리뷰마다 한 번 | 대: agent 이름 → 파 |
| 결과 글 | 231–281 | 3.3k | 돌아올 때마다 | 대(보여 주는 글) |
| 돌아왔을 때 | 283–303 | 2.8k | 돌아올 때마다 | 파: 상태 파일 |
| 되돌리기 · 좁은 재리뷰 · 두 번까지 | 305–340 | 5.3k 안팎 | 막는 지적이 있을 때 | 파: 처리 파일 · 상태 파일 |
| 보관 | 342–348 | 0.8k 안팎 | 보낼 때 | 파: 보관 폴더 |

## L. reviewing-document.md
한 라운드 전체의 엔진 절차다. 주 테스트: `sh/test_docreview_round_gate_split.sh`, `sh/test_docreview_procedure_paths.sh`, `sh/test_docreview_advice_procedure.sh`.

| 단위 | 줄 | 글자 | 도는 때 | 넘기는 값 |
|---|---|---|---|---|
| 상한 · 선결 · 1–7단계 | 1–27 | 7.7k | 라운드마다 | 파: 원장 · critic-i.txt · codex.yaml · prep.json · fin.json |
| 8단계 게이트 · 질문 쓰는 법 · 참고 목록 | 28–86 | 5.6k | 라운드마다 / 참고 목록은 끝 한 번 | 파: 원장 |
| 배달 · degrade | 88–101 | 2.0k | 결정 적용 때 | 파: 원장 |

## 둘 이상의 skill 에 거의 같은 글로 있는 절차

| 절차 | 자리 | 다른 것 | 이미 함께 쓰는 실체 |
|---|---|---|---|
| 진입 단계(감시줄 · 의존 확인) | context-build 22–48 · intent-sync 22–48 · roadmap-draft 18–44 · spec-review 25–47 · quality-pipeline 21–43 · artifact-critique 20–42 · project-init 15–37 | 플러그인 이름 · 루트 변수(SD/QG/PI) · `--need` 값 · 멈춤 꼬리 문장. project-init 은 계속/멈춤 질문이 없는 짧은 판 | `shared/entry/entry_preflight.py`, `shared/deps/check_deps.py` |
| @경로 풀기 | context-build 50–66 · intent-sync 50–52 · roadmap-draft 46–48 | 길이. roadmap-draft 는 경로가 필수이고 셸 위험 글자를 본다 | trivia 는 `references/trivia-escape.md` 를 함께 읽음 |
| 표지와 원장 열기 | spec-review 226–305 ↔ reviewing-brief 105–170 | 문서 변수(spec_path ↔ PAYLOAD+AUDIT) · 실패 꼬리 · 표 뒤 동작. `ledger-release` 는 spec-review 에만 | `ledger_marker.py` · `ledger_sweep.py` · `state_path.py` |
| `ledger-guard` | spec-review 326–336 ↔ reviewing-brief 354–364 | 루트 변수만. 같은 확인 줄이 spec-review 577 · 640 · 763, reviewing-brief 689, finishing 359 에 다시 있음 | 〃 |
| codex 게이트 | spec-review 342–443 ↔ reviewing-brief 372–455 | 프로필 · 러너 문서 인자(spec_path ↔ 번들). brief 쪽만 모델 판단 건너뜀 · 번들 검사, spec 쪽만 긴 까닭 주석 | `shared/docreview/scripts/run_docreview_codex_reviewer.sh` |
| 프로필 내용 · 탐지/재비판 dispatch | spec-review 451–536 ↔ reviewing-brief 471–507 · 566–638 | brief 쪽만 `critic-select` · 웹 탐지 블록 · 프로필 실패 기록 | `shared/docreview/agents/*` |
| 라운드 게이트 · `extra-approval` · `ask-material` | spec-review 546–591 ↔ reviewing-brief 658–703 | 경로 대입 방식, 다음 라운드가 다시 시작하는 자리 | `reviewing-document.md` 8단계 |
| 참고 목록 | spec-review 620–679 ↔ finishing 334–406 | 적는 곳(설계문서 ↔ audit + 모델이 §3 · §5) | `docreview_state.py advice` |
| 커밋 펜스 | spec-review 887–917 · intent-sync 331–353 · roadmap-draft 173–220 · finishing 616–686 | 파일 목록 · 판결 줄. 경로 확인 → 기본 브랜치 거부 → `commit --only` 뼈대가 같음 | 펜스를 통째로 함께 쓰는 파일은 찾지 못함 |
| 모델 등급 펜스 `tier_line=` + Agent 주석 | spec-review 2 · reviewing-brief 3 · context-build 4 · quality-pipeline 4 · artifact-critique 2 · qg-review 208 | 등급 · 역할 이름 | `shared/settings/model_tier.py`, 자리 목록 `shared/tests/model-tier-sites.tsv` |
| 플러그인 루트 가드 한 줄 | 거의 모든 bash 펜스의 첫 줄 | 변수 이름 · 꼬리 | 없음(호출마다 새 셸이라 되풀이) |
| 「루트 변수는 치환되지 않은 채로 온다」 문단 | context-build 9곳 · intent-sync 299 · roadmap-draft 167 · 230 · spec-review 723 · quality-pipeline 947 | 거의 같음 | 없음 |
| 웹 스위치 펜스 | intent-sync 274–283 · context-build 344–353 · 465–472 | 셋째는 변형 | – |
| 승인 게이트 · 두 가드 · 재결정 | spec-review 543 · intent-sync 296 · finishing 268 | 각자 낱말만 | `plugins/spec-distill/references/proceed-gate.md` |
| 판정 펜스 셋(같은 파일 안) | quality-pipeline 1170–1253 · 1261–1317 · 1334–1390 | trivia · scope-empty 는 `--reason` 값만 다름. 최종만 되올림(RR) 검사와 빈 줄 거절이 있음 | `scripts/verdict.py` |

`plugins/spec-distill/references/reviewing-document.md` 는 열리고 첫 줄들이 shared 정본과 같다. 링크인지는 확인하지 못했다.

## repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "판정 펜스는 세션 폴더를 다시 읽지 않는다."
    line: 1147
    claim: "최종 판정의 네 축 인자(리뷰 · 차등 · 범위 · e2e)는 앞 펜스가 낸 `qg-verdict-args:` 줄을 대화로 들고 와 here-doc 에 붙인다. 펜스는 이 값을 세션 폴더에서 읽지 않고, 최종 펜스는 범위 줄만 비어도 되고 나머지가 비면 exit 4 다."
    touches: []
    decides: [OQ16]
  - id: RC2
    path: "plugins/quality-gates/tests/test_verdict_no_reread.sh"
    anchor: "판정 펜스(최종 · trivia · 걸러진 diff 빈 실행)는 세션 폴더를 다시 읽지 않는다."
    line: 4
    claim: "RC1 의 규칙을 테스트가 집행한다. 판정 전에 세션 폴더의 differential.yaml · range-scope.txt 를 고쳐도 판정이 받은 줄의 값이어야 통과한다."
    touches: []
    decides: [OQ16]
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "tail -n 1 \"$RV/synth-review.out\""
    line: 784
    claim: "리뷰 결과 줄은 파일에도 남지만 세션 폴더가 아니라 실행 임시 폴더 RV 이고, RV 는 실행 끝에 지워진다. 범위 줄(140)과 e2e 줄(1140)은 printf 로 화면에만 나온다."
    touches: []
    decides: [OQ16]
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "## D5 짝짓기"
    line: 253
    claim: "차등 결과 줄은 세션 폴더의 differential.yaml 에서 `verdict.py --emit-args` 가 낸다. 그래서 D5 에 닿은 실행이면 재료가 파일에 남고, D5 에 닿지 못한 실행(D7 펜스)과 kill switch 실행은 사유로만 줄을 낸다."
    touches: []
    decides: [OQ16]
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**P2 — setup.**"
    line: 73
    claim: "result.md 는 시작 때 뼈대로 생기고 `## 판정` 유무로 끝난 실행인지 가른다. 다음 실행의 rm 줄(83–84)이 이름을 적어 지우므로 세션 폴더의 실행별 파일은 이 목록과 묶여 있다."
    touches: []
    decides: [OQ15, OQ16]
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md"
    anchor: "qg 밖에서 이 폴더의 파일을 이름으로 읽는 쪽이 있다"
    line: 9
    claim: "spec-distill 지휘자가 result.md 의 `## 판정` · `## 범위` · `## 고칠 목록` 과 findings-pre-merge.yaml 의 키를 이름으로 읽는다. 이 이름들은 플러그인 밖 계약이다."
    touches: []
    decides: [OQ16]
  - id: RC7
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "그대로 넘긴다 — before 지문 파일은 리포 안에 있어 띄운 앱이 고쳐 쓸 수 있고, 리포 밖에 남는 것은 이 값뿐이다."
    line: 1028
    claim: "e2e 의 before 지문 sha256 은 앱이 고칠 수 없게 하려고 일부러 대화에만 둔다."
    touches: []
    decides: [OQ16]
  - id: RC8
    path: "plugins/quality-gates/tests/lib/reconstruct-skill.sh"
    anchor: "재구성 후에도 되접히지 않은 조건부-로드 포인터가 남아 있다"
    line: 112
    claim: "이 헬퍼는 quality-pipeline 의 differential-test · e2e 두 포인터만 되접고, 자기 줄에 선 다른 `Read …references/x.md` 가 남으면 실패한다. 쓰는 테스트는 셋이다(test_skill_orchestration_behavior.sh · test_codex_dispatch_invariant.sh · test_e2e_docs.sh)."
    touches: []
    decides: [OQ14]
  - id: RC9
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "<!-- scope-empty-verdict:begin -->"
    line: 1333
    claim: "판정 펜스 셋(최종 · trivia · 빈 diff)이 같은 줄 해석 코드를 각자 싣는다. trivia 와 빈 diff 는 `--reason` 값만 다르고 드문 갈래에서만 돈다(합쳐 약 7.8k)."
    touches: []
    decides: [OQ14]
  - id: RC10
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "<!-- ledger-open:begin -->"
    line: 226
    claim: "표지와 원장 열기는 reviewing-brief 105 의 같은 이름 블록과 본문이 거의 같다. 문서 변수 · 루트 변수 · 실패 꼬리만 다르고 release 블록은 spec-review 에만 있다."
    touches: []
    decides: [OQ14]
  - id: RC11
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "Read ${CLAUDE_PLUGIN_ROOT}/references/reviewing-document.md"
    line: 319
    claim: "라운드 절차(1–8단계)는 이미 한 파일로 함께 쓴다. spec-review 와 reviewing-brief(344)가 같은 경로를 읽고, 본문에는 펜스와 자리별 차이가 남아 있다."
    touches: []
    decides: [OQ14]
  - id: RC12
    path: "plugins/spec-distill/tests/test_stage_read_budget.sh"
    anchor: "BASE_INTERVIEW=1587"
    line: 17
    claim: "context-build SKILL + finishing.md 의 줄 합이 1587 이하, intent-sync 는 1523 이하, roadmap-draft 폴더 추적 파일 전부는 1587 이하여야 한다. 컨텍스트 쌓기의 다른 reference 는 세지 않는다."
    touches: []
    decides: [OQ14]
  - id: RC13
    path: "plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh"
    anchor: "kill switch 목록 절이 압축 뒤 다시 붙는 앞 5,000토큰 안에서 시작한다"
    line: 116
    claim: "artifact-critique 는 kill switch 절이 앞 5,000토큰 안에서 시작해야 통과한다. 압축 뒤 앞부분만 다시 붙는다는 전제가 이미 테스트에 있다."
    touches: []
    decides: [OQ14, OQ15]
  - id: RC14
    path: "plugins/spec-distill/tests/test_intent_sync_wrap.sh"
    anchor: "글 머리부터 표지까지 — 요약 뒤 다시 붙는 앞 5,000 토큰 구간(설계 §2)"
    line: 27
    claim: "intent-sync 는 라운드마다의 규칙을 `rounds-rules:end` 표지(78) 앞에 두게 테스트가 묶는다. 본문은 500줄 이하라는 단언도 있다."
    touches: []
    decides: [OQ14]
  - id: RC15
    path: "plugins/spec-distill/tests/test_team_docs.py"
    anchor: "self.assertEqual(heads, [\"## §1 팀 폴더\""
    line: 34
    claim: "team-files.md 의 `## §` 제목 11개를 글자와 차례까지 등호로 견주고, 여러 단언이 절 제목으로 잘라 읽는다."
    touches: []
    decides: [OQ14]
  - id: RC16
    path: "plugins/project-init/hooks/hooks.json"
    anchor: "PostToolUse"
    line: 4
    claim: "`plugins/*/hooks/` 로 찾은 배포 훅은 project-init 의 PostToolUse(matcher `Bash|EnterWorktree`) 하나다. 플러그인의 json · py · sh 에서 PreCompact · SessionStart 등록은 찾지 못했고, 등록 예는 `shared/tests/fixtures/seamprobe/hooks/hooks.json` 에만 있다."
    touches: []
    decides: [OQ15]
  - id: RC17
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "session_id: <uuid>"
    line: 135
    claim: "컨텍스트 쌓기 상태 파일은 머리에 세션 id 칸이 있는 추적 파일이다. 라운드 진행 값이 여기 남는다."
    touches: []
    decides: [OQ15]
  - id: RC18
    path: "plugins/spec-distill/scripts/ledger_marker.py"
    anchor: "문서 리뷰 원장의 동시 리뷰 표지(`reviewing-by`, 세션 id 한 줄)"
    line: 2
    claim: "도는 문서 리뷰(spec-review · reviewing-brief)는 원장 폴더의 `reviewing-by` 에 세션 id 를 남긴다. 표지 이름이 두 skill 에서 같아 파일만으로는 어느 skill 인지 갈리지 않는다 — 원장의 문서 · 프로필이 그것을 가른다."
    touches: []
    decides: [OQ15]
  - id: RC19
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "type: intent-record"
    line: 217
    claim: "의도 맞추기 기록 파일은 머리의 type 으로 알아볼 수 있으나, SKILL 글에 세션 id 칸은 없다. 기록이 생기기 전(진입 · 워크트리 단계)에는 진행 파일이 없다."
    touches: []
    decides: [OQ15]
  - id: RC20
    path: "plugins/project-init/skills/project-init/SKILL.md"
    anchor: "### Step 3.5:"
    line: 132
    claim: "project-init 은 Step 4 에서 파일을 쓰기 전까지 감지 판정과 사용자 답을 대화에만 둔다. 진행 파일이 없다."
    touches: []
    decides: [OQ15]
  - id: RC21
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "stagnation_keys"
    claim: "문서 비평은 병합된 지적과 반박자 응답을 `<세션 폴더>/artifact-critique/` 에 남기지만, 직전 라운드의 stagnation_keys · 추가 승인 · 라운드 히스토리는 대화에만 있다."
    touches: []
    decides: [OQ15]
  - id: RC22
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "**`next` 를 부르고 그 할 일대로 한다.**"
    line: 95
    claim: "머지 앞 리뷰는 진행을 스크립트가 쓰는 상태 파일에 두고, 압축이나 새 세션 뒤에 `next` 한 번으로 할 일을 다시 받는다. 레포에 이미 있는 「파일로 이어 가기」의 예다."
    touches: []
    decides: [OQ15]
unanswered: "압축 뒤 Claude Code 가 skill 글을 실제로 얼마나 다시 붙이는지는 레포가 테스트 주석(앞 5,000토큰)으로만 말하고, 이번에 측정값으로 확인하지 않았다."
```

## 확인하지 못함
- 테스트 칸의 각 파일이 펜스를 실행하는지, 글자만 보는지 전부 가르지 못했다.
- 「파일 목록만」 단위에 묶인 테스트가 정말 없는지.
- `plugins/spec-distill/references/reviewing-document.md` 가 심볼릭 링크인지. Grep · Glob 이 링크를 건너뛸 수 있어 위 테스트 수와 훅 찾기는 하한으로 읽어야 한다.
- RC21 의 줄 번호(340–373 · 413–429 구간에서 읽었고 정확한 줄은 다시 재지 않았다).
- 확인 RC80 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#S_ARGS=(--sha — 범위 모드가 아니면 판정 줄의 커밋은 판정할 때의 HEAD 다. 리뷰한 커밋과 견주지 않으므로 이어 가는 사이 커밋이 바뀌면 옛 리뷰가 새 커밋의 판정이 될 수 있다
- 확인 RC81 — 확인 — plugins/quality-gates/skills/artifact-critique/SKILL.md#"$QG/scripts/setup-qg.sh" --ensure --session-id "$SID" — 문서 비평도 같은 세션 폴더를 만든다. 폴더와 result.md 의 꼴만으로는 어느 skill 이 도는지 갈리지 않는다
- 확인 RC82 — 확인 — plugins/quality-gates/README.md#레포 코드가 남긴 프로세스의 영향은 막지 않는다 — 지금 qg 의 약속은 만든 직후에 읽은 값까지다. 이어 가기는 파일에서 나중에 읽으므로 이 문장도 함께 고쳐야 한다
- 확인 RC83 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#if [ "${runs:-0}" -gt 1 ]; then — 판정이 두 번 적히면 게시하지 않는다
- 확인 RC84 — 확인 — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md#E9 — 화면 글 지시를 걷는 세 에픽이 여덟 skill 의 글을 모두 예약했다: E9(intent-sync · context-build · reviewing-brief), E10(spec-review · roadmap-draft), E11(quality-gates 의 skill 전부 · project-init). E9 는 2026-12-23 13:05 에 설계 리뷰 중이고 브랜치는 feature/front-stage-text-strip 이다. 앞 조사가 이 겹침을 놓쳤다 — 작은 셋부터 시작한다는 순서(S14)의 전제 「작은 셋은 겹치지 않는다」 가 맞지 않는다
- 확인 RC85 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#E6 — 원칙이 내려가고 올라가는 길 — CLAUDE.md 의 원칙을 HANDBOOK 으로 옮기는 일이 범위에 있고 CLAUDE.md · docs/plugin-authoring.md · team-files.md 를 예약했다. 2026-12-23 13:06 의 origin/main 에서 원칙은 아직 CLAUDE.md 에 있다
- 확인 RC86 — 확인 — plugins/quality-gates/scripts/resolve-baseline.sh#merge_base=$(git merge-base "$full" HEAD — 리뷰와 차등 테스트가 각자 기준선을 새로 구한다(review-diff.sh 도 이 스크립트를 부른다). 임시 레포에서 재니 기본 브랜치에 새 커밋이 쌓여도 기준은 그대로였고, 브랜치의 앞 커밋이 기본 브랜치에 들어가자 HEAD 가 그대로인데 기준이 바뀌었다
- 확인 RC87 — 확인 — plugins/spec-distill/tests/test_brief_review_meta.sh#T18 — hooks/ 가 생기면 실패한다. quality-gates 에서는 test_no_write_matcher_hooks.sh(hooks/ 부재 · plugin.json 의 "hooks" 키 부재)와 test_runtime_contract_invariance.sh(hooks/ 부재)가 같은 것을 본다. 훅 폴더가 있는 플러그인은 project-init 하나다
- 확인 RC88 — 확인 — docs/superpowers/roadmaps/2026-11-29-obvious-tradeoff-text-brief/roadmap.md#E6 — 문서에 남은 레포 말투 걷기 — plugins/ · shared/ · tools/ · CLAUDE.md · docs/plugin-authoring.md 를 예약했고 E8 · E9 · E10 · E11 을 아직 기다린다. E8 은 epic-conductor 폴더와 plugins/spec-distill/references/ 를 예약했고 구현 중이다(2026-12-23 15:20 상태)
- 확인 RC89 — 확인 — plugins/quality-gates/scripts/discover-spec.sh#커밋 메시지 + 열린 PR 본문 — 설계문서를 찾지 못하면 커밋 메시지와 열린 PR 본문을 의도 파일에 싣고, 그 파일이 리뷰어에게 간다. PR 본문은 커밋이 그대로여도 바뀔 수 있다
- 확인 RC90 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#### 보내는 글 — 지휘자가 qg 담당자에게 보내는 글은 호출을 한 번으로 묶는다. 둘째 호출이 첫 결과를 지우기 때문이고, 예외는 모르는 인자(--suite-lock)를 빼고 다시 부르는 경우 하나다
- 확인 RC91 — 확인 — shared/tests/test_python_floor.sh#호출 자리 1건을 셌다 — 레포 전체 hooks.json 의 훅 명령 수를 1 로 고정한다(두 자리). 훅을 더하면 이 테스트도 실패한다. 코드를 읽어 확인했고 돌려 보지는 않았다

### 조사 16 — orchestrator · R8 · 묶음 12

- 확인 RC75 — 반증 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Step 3 — reviewers — RC57 은 검사받는 코드가 처음 도는 자리를 테스트 배정으로 적었으나 리뷰 단계가 더 앞이다. pr-review-toolkit 의 리뷰어 정의 여섯에는 도구 제한이 없다. 최근 20일 기록에서 레포의 테스트나 스크립트를 돌린 것이 code-reviewer 207번 중 87번, pr-test-analyzer 183번 중 90번, silent-failure-hunter 140번 중 27번이다(명령 글자로 센 어림). quality-gates 의 두 agent 는 0번이다
- 확인 RC76 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#상태 파일 본문의 절 — 2.1.356 에서 압축 창을 100,000토큰으로 낮춰 저절로 압축을 일으켰다(CLAUDE_CODE_AUTO_COMPACT_WINDOW · CLAUDE_AUTOCOMPACT_PCT_OVERRIDE). 재개한 세션은 skill 이 하나도 안 붙었고 훅이 가리킨 파일을 읽어 이어 갔다(1/1). 같은 프로세스에서는 70,000자 skill 이 20,000자로 붙었다(1/1). 창이 작을 때 20,000자로 잘리는 것으로 보이나 한 번 본 값이다
- 확인 RC77 — 확인 — plugins/project-init/hooks/hooks.json#PostToolUse — SessionStart(compact) 훅은 하위 agent 가 압축될 때도 돈다(3/3). 그때는 훅 입력에 agent_id 가 있고 본체 압축에는 없다. 훅을 두 자리에 걸면 둘 다 돌고 두 글이 모두 모델에 닿았다
- 확인 RC78 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#Step B 로 돌아간다 — 최근 20일 압축 756번 중 devbrew skill 을 둘 이상 부른 뒤가 456번이다. 마지막으로 부른 것이 reviewing-brief 인 30번은 도는 일이 그것인지 그것을 부른 context-build 인지 부른 차례만으로는 갈리지 않는다. 87번은 devbrew skill 을 부르지 않은 세션이다
- 확인 RC79 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Step 3 — reviewers — 조사 15 의 단위를 치환한 글로 다시 재면 모두 20,000자 안이다. 가장 큰 것은 quality-pipeline 리뷰어 단계 17,589자, team-files §5 14,282자, reviewing-brief 의 dispatch 12,017자, finishing 의 끝 게이트 11,958자다. spec-review 게이트는 열 단위 안팎으로 갈라져 가장 큰 것이 6,270자다

### 조사 17 — blind-spot-prober · R8 · 묶음 13

# quality-pipeline 기록 파일 premortem (OQ16 중심, 2026-12-23)

claims_contract 를 받았다. 레포 파일과 스크립트를 읽기만 했고 아무것도 실행하지 않았다. 「추론」 표시는 코드를 읽고 낸 내 결론이다. 방식은 권하지 않는다.

아래에서 쓰는 이름:
- `RD`: 세션 폴더(`.claude/quality-gates/<sid>/`). `RV`: 실행 임시 폴더(`$TMPDIR/qg-run.*`).
- **「돌았다」 표시**: 코드가 돌면 남긴다. 표시가 없으면 안 돈 것으로 읽는다.
- **「이어도 됨」 표시**: 코드를 돌리기 직전에 지운다. 표시가 없으면 처음부터 다시 돈다.

## 먼저 볼 것 넷

1. **표시가 없을 때 어느 쪽으로 읽느냐가 가장 크게 갈린다.** 「돌았다」 표시는 지워지면 믿는 쪽으로 틀린다. 「이어도 됨」 표시는 지워져도 다시 돌 뿐이다. 다만 둘 다 위조는 못 막는다.
2. **조사가 덜 짚은 거짓 clean 길이 둘 있다.** 압축 사이에 커밋이나 작업 트리가 바뀐 경우와, 리뷰 도중 압축으로 판정 입력이나 부른 리뷰어 명단이 빠진 경우다.
3. **「코드가 돈 뒤면 처음부터」 도 공짜가 아니다.** 첫 실행이 찾은 결함이 말없이 지워지고, 끝없이 다시 돌아도 알아챌 기록이 없다.
4. **「② 단계를 지났다」 와 「코드가 돌았다」 는 다른 사실이다.** 되올리기 뒤에도 코드가 안 돈 실행이 있고, ② 앞에서 코드가 도는 실행도 있다.

## 실패 표 (영향 큰 순)

| # | 실패 | 생기는 방식 | 안 생기는(줄어드는) 방식 |
|---|---|---|---|
| F1 | **코드가 「돌았다」 표시를 지우거나 고친다.** 이어 가기가 고쳐진 리뷰 줄을 믿는다. | 「돌았다」 표시. 자리(`RD` · `RV` · 다른 임시 폴더)와 무관하다. 표시를 돌린 뒤나 별도 펜스에서 쓰면 그 사이 압축으로도 생긴다. | 「이어도 됨」 표시를 코드를 돌리는 바로 그 펜스에서 먼저 지우면 삭제 · 누락에는 안전하다. 새로 지어내는 위조는 남는다. 옆에 둔 해시도 같은 권한으로 다시 만들 수 있다. 앞 실행이 남긴 프로세스가 고치는 경우는 어느 방식도 못 막는다. |
| F2 | **압축과 이어 가기 사이에 커밋 · 작업 트리가 바뀐다.** 리뷰는 옛 코드, 차등은 새 코드, 판정 줄의 커밋은 지금 HEAD 다. 새 커밋을 푸시했으면 게시 검사도 통과한다. | 신원 없는 기록. HEAD 만 적은 기록은 커밋 안 한 변경을 놓친다(session 스코프가 그것도 리뷰한다). | HEAD + 작업 트리 내용 + 범위 인자를 적고 이어 가기 직전에 견주는 기록. range 는 두 커밋이 얼어 있어 덜하고, topic 은 D1 이 트리를 다시 견준다. `e2e-state.sh fingerprint` 를 빌리면 차등 kill switch 실행에서는 exit 3 이라 신원을 못 만든다. |
| F3 | **리뷰어가 도는 도중의 압축.** (가) 응답을 `resp-*` 에 쓰기 전이면 원문이 사라진다. (나) 조건부로 부른 외부 리뷰어를 잊으면 fail-open 이라 조용히 빠진다. (다) Step 1c 의 `degraded: yes` 를 잊으면 `error-axis` 없이 리뷰 줄이 나온다. | 끝난 단계만 적는 기록. 「① 진행 중」 만 적는 기록. | 부르기 전에 명단 · 묶음 · 시도 번호를 적고, 1c 의 판정 입력도 적는 기록. 또는 리뷰 줄이 나오기 전의 압축은 이어 가지 않는 방식(이미 끝난 리뷰 비용을 잃는다). |
| F4 | **처음부터 다시 돌면 앞 실행의 사실이 사라진다.** 리뷰는 매번 같지 않아 첫 실행의 막는 지적이 둘째에 안 나올 수 있다. 사용자가 고른 되올리기 · 시나리오도 다시 묻는다. 매번 코드가 돈 뒤에 압축되면 끝나지 않는다. | 기록을 모두 P2 가 지우는 방식. | 앞 실행의 리뷰 줄과 다시 돈 횟수가 P2 를 넘어 남는 기록. 이때 남은 값은 코드가 돈 뒤의 값이라 알림에만 쓸 수 있다. |
| F5 | **시작 절차가 먼저 지운다.** 공식 안내대로 skill 을 다시 부르면 P2 가 `RV` 와 단계 산출물을 지운다. | `RV` 안의 기록, P2 지우기 목록에 든 기록. 이어 가기 판별이 P2 뒤에 있으면 어느 자리든. | 판별이 P2 보다 앞이면 안 생긴다. 목록에서 빼기만 하면 반대로 앞 실행의 낡은 기록이 새 실행에 섞인다. |
| F6 | **같은 세션에서 이어 가기와 새 실행을 못 가른다.** 고친 뒤 다시 부른 것을 이어 가거나, 되찾으려 부른 것을 새로 시작한다. | 세션 id 만으로 찾는 기록. `## 판정` 없음을 「진행 중」 으로 읽는 방식(중간에 멈춘 실행과 artifact-critique 가 만든 폴더도 그렇게 보인다). | 신원 비교는 코드가 바뀐 새 실행을 가른다. 같은 코드에서 일부러 다시 부른 경우는 못 가른다. 훅이 주는 표지나 인자로 가르면 그 표지가 없을 때(훅이 안 돌거나 사람이 직접 부름) 다시 모호해진다. 멈추는 모든 길이 기록을 닫아야 한다. |
| F7 | **되올리기가 `synth-review.out` 을 덮은 뒤의 압축.** 파일의 줄이 처음 줄인지 되올린 줄인지 모른다. 그 줄을 두 자리에 넣으면 「느슨해졌나」 검사가 자기끼리의 비교가 된다. Step 4 를 다시 합성하고 3.9 는 아직이면 사용자의 되올림이 빠진다. | 한 파일을 덮어쓰고 그 끝줄을 읽는 방식. 3.9 가 실패해도 `>` 가 먼저 비워 처음 줄이 없어진다. | 처음 줄과 되올린 줄 · 고른 번호를 따로 두는 기록. 코드가 이미 돈 보통 실행은 처음부터 다시 돌므로 해당이 없고, 차등을 끄거나 코드 실행 전에 ② 가 끝난 실행에서만 문제다. 그런 실행은 어차피 clean 이 아니라, 피해는 `defect` 가 `not-certified` 로 약해지는 것이다(추론). |
| F8 | **판정을 적은 뒤, 게시 전의 압축.** 기록 펜스를 다시 돌면 `## 판정` 이 둘이 되어 게시가 막힌다. 처음부터 돌면 끝난 판정이 지워진다. | 단계 표시를 덧붙이기 앞이나 뒤에 따로 쓰는 방식. S10 을 글자대로 적용하는 방식. | 「판정 기록됨」 을 `result.md` 자체에서 확인하고 게시만 이어 가는 방식. 게시는 같은 본문이면 `already-posted` 로 끝나지만, 이해글을 새로 쓰면 본문이 달라 두 번 달릴 수 있다(추론). 이때 이어 가기는 코드가 돈 뒤의 파일을 믿는 것이라 S10 과 부딪힌다. |
| F9 | **표시를 D2 한 곳에만 쓴다.** | D2 배정에만 거는 표시. | 코드가 돌 수 있는 자리마다 거는 표시: 일회용 트리 만들기(P2b · D1 의 post-checkout 훅), 조사용 실행, D2, D3, e2e E1 부팅과 CLI 걷기. D0 메모 실패처럼 ② 를 건너뛰고 e2e 로 가면 E1 · E2 가 첫 실행이다. |
| F10 | **메모 폴더 경로를 잃는다.** 판정은 안 틀리지만, 옛 메모가 임시 폴더에 남고 D8 도 P2 도 치우지 않는다. | 경로를 안 적는 방식. `qg-memo.*` 를 찾아 고르는 방식은 다른 세션 것을 집을 수 있다(표지가 빈 파일이다). | 경로를 `RD` 에 적는 방식. 코드가 그 줄을 다른 세션의 메모로 바꾸면 `memo-drop` 검사를 통과해 남의 것을 지운다. 표지에 세션을 적으면 우연한 혼동은 줄어든다. |
| F11 | **e2e 앞 지문 해시를 잃는다.** | `RD` 에 적으면 앱이 지문과 해시를 함께 고칠 수 있다. 지문 파일을 다시 해시하면 변조가 늘 「같음」 이 된다. | 적지 않는 방식. 해시가 필요한 E1~E3 은 앱이 도는 구간이라, E1 에도 표시가 걸려 있으면 S10 에 따라 처음부터 다시 돈다. 표시가 D2 에만 있으면 이 구멍이 열린다. |
| F12 | **훅이 기록의 글을 그대로 맥락에 싣는다.** 코드가 고친 파일의 문장이 훅의 말로 들어온다. | 훅이 파일의 칸을 읽어 옮기는 방식. | 훅이 고정 문장과 경로만 내는 방식. 모델이 뒤이어 그 파일을 Read 하면 데이터로 다뤄야 하는 것은 같다. |

```yaml
hidden_assumptions:
  - assumption: "표시가 없으면 코드가 아직 안 돈 것이다"
    why_risky: "F1 · F9. 표시를 지운 경우, 쓰기 전에 압축된 경우, 표시를 걸지 않은 자리에서 코드가 돈 경우가 모두 「안 돌았다」 로 읽힌다."
    evidence:
      - url: "https://arxiv.org/abs/2608.29381"
        supports: current
        claim: "에이전트 checkpoint · rollback 연구(preprint). 「Correct rollback does not imply secure recovery.」 충실히 되살린 checkpoint 도 이어 가면 안전하지 않을 수 있고, 되살린 상태와 안전하게 이어 가는 데 필요한 의존 사이의 틈이 공통 원인이라고 한다. 초록만 읽었다."
        touches: []
        decides: [OQ16]
  - assumption: "이어 갈 때의 저장소가 압축 때와 같다"
    why_risky: "F2. 지금은 한 턴이라 틈이 짧다. 이어 가기는 그 틈을 사용자가 커밋할 수 있는 길이로 늘린다."
    evidence:
      - url: "https://arxiv.org/abs/2608.29381"
        supports: current
        claim: "초록이 낡은 외부 의존과 매번 달라지는 재실행을 실패 유형으로 든다."
        touches: []
        decides: [OQ16]
  - assumption: "코드가 돈 뒤에는 처음부터 다시 돌면 판정이 안전하다"
    why_risky: "F4 · F1. 앞 실행의 결함이 말없이 사라지고, 앞 실행이 남긴 프로세스가 살아 있으면 새 실행의 「코드가 돌기 전」 기록도 고칠 수 있다. 결과 줄을 파일에서 읽으면 노출 시간이 「만든 직후」 에서 「이어 갈 때까지」 로 늘어난다."
    evidence: []
  - assumption: "단계 이름 하나면 어디서 이을지 정해진다"
    why_risky: "F3 · F7. 같은 단계 안에서도 명단 · 시도 번호 · 1c 의 degraded · 되올린 번호에 따라 다음 할 일이 다르다."
    evidence: []
failure_modes:
  - mode: "리뷰어가 도는 도중 압축되어 응답을 잃거나 같은 리뷰어를 또 부른다 (F3)"
    trigger: "완료만 적는 기록이고, 응답 사본을 쓰기 전이나 배경 agent 가 도는 중에 압축될 때"
    evidence:
      - url: "https://github.com/anthropics/claude-code/issues/90036"
        supports: current
        claim: "2.1.247 보고. 압축 뒤 도는 agent 의 구조화된 기록이 없어 시작 안 한 일로 보고 둘째를 띄운다. 요약 31개 중 30개가 「진행 중」 을 말했지만 agent id 를 적은 것은 없었다. not planned 로 닫혔다. 지금 판의 동작은 확인하지 못함."
        touches: []
        decides: [OQ16, OQ15]
      - url: "https://github.com/anthropics/claude-code/issues/32099"
        supports: current
        claim: "끝난 하위 agent 의 리뷰 결과가 압축에서 빠져 다시 돌렸다는 보고. CLI 판은 적혀 있지 않다."
        touches: []
        decides: [OQ16]
  - mode: "대화 요약을 기록 대신 써서 끝나지 않은 일을 끝난 것으로 적는다"
    trigger: "기록이 비었거나 모호해 모델이 요약의 문장으로 단계 · 결과 줄을 채울 때"
    evidence:
      - url: "https://huggingface.co/papers/2607.13071.md"
        supports: current
        claim: "Claude Code 에서 시간 초과로 죽은 명령의 부분 출력이 압축 요약에 확인된 결과로 적혔다고 한다. 주된 사례는 하나뿐이라고 저자가 밝힌다."
        touches: []
        decides: [OQ16]
  - mode: "F1 · F2 · F4~F12"
    trigger: "위 표의 「생기는 방식」 칸"
    evidence: []
confidence: 0.8
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "S_ARGS=(--sha \"$(git rev-parse --short HEAD)\")"
    line: 1193
    claim: "범위 모드가 아니면 판정 줄의 커밋은 판정할 때의 HEAD 다. 리뷰한 커밋과 견주는 줄이 이 펜스에 없다."
    touches: []
    decides: [OQ16]
  - id: RC2
    path: "plugins/quality-gates/scripts/publish-comment.sh"
    anchor: "if [ -z \"$head_sha\" ] || [ \"${pr_head:-}\" != \"$head_sha\" ]; then"
    line: 97
    claim: "게시는 PR 의 head 가 지금 HEAD 인지만 본다. 압축 사이의 새 커밋을 푸시했으면 옛 리뷰의 판정이 새 커밋 이름으로 게시될 수 있다(추론)."
    touches: []
    decides: [OQ16]
  - id: RC3
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "cand=$(\"$QG/scripts/seal-worktree.sh\" seal \"<session-id>\") || cand=\"\""
    line: 112
    claim: "session 스코프의 D1 은 지금 작업 트리를 봉인한다. 리뷰가 본 트리와 견주지 않는다. topic 은 qg-worktree.sh 가 합친 트리를 다시 도출해 견주고, range 는 얼린 끝 커밋을 쓴다."
    touches: []
    decides: [OQ16]
  - id: RC4
    path: "plugins/quality-gates/scripts/e2e-state.sh"
    anchor: "compare · boot 가 측정·실행 전에 exit 3 으로 끝난다(X5)"
    line: 22
    claim: "지문은 HEAD · 추적 변경 · 추적 안 되는 파일을 담고 `.claude/quality-gates` 를 뺀다. 차등 kill switch 가 켜지면 재지 않고 exit 3 이다."
    touches: []
    decides: [OQ16]
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "이 판정 입력은 이 Step 1c 출력에서 바로 나온다"
    line: 288
    claim: "리뷰하지 못한 항목이 있다는 사실은 Step 1c 의 stdout 에만 있고 `--reason error-axis` 로 이어진다. 3.9 전에 잃으면 리뷰 줄에 그 사유가 빠진다(추론)."
    touches: []
    decides: [OQ16]
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "it does not block."
    line: 542
    claim: "외부 리뷰어의 실패는 판정을 막지 않는다. 부른 명단을 잃어 리뷰어가 빠져도 판정에 드러나지 않는다(추론)."
    touches: []
    decides: [OQ16]
  - id: RC7
    path: "plugins/quality-gates/scripts/qg_nonce.py"
    anchor: "bundles[b] = NO_RESPONSE if text is None else check(text, tries[(b, t)])"
    line: 294
    claim: "칸 사본은 있고 응답 사본이 없으면 「응답 없음」 이다. 응답을 받고 쓰기 전에 압축되면 돈 리뷰어도 실패로 세고, 보안이면 fail-closed 다. 요약에서 되살린 응답은 끝 값이 없으면 실패한다."
    touches: []
    decides: [OQ16]
  - id: RC8
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "> \"$RV/synth-review.out\""
    line: 782
    claim: "되올린 뒤에도 같은 펜스가 같은 파일을 덮는다. 셸 `>` 라 합성기가 실패해도 앞 내용은 이미 비워진다. 판정 펜스의 느슨함 검사(1223~1239줄)는 처음 줄과 되올린 줄이 서로 다른 출처일 때만 뜻이 있다(추론)."
    touches: []
    decides: [OQ16]
  - id: RC9
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "if [ -f \"$RD/run-tmp.txt\" ]; then RVP="
    line: 79
    claim: "P2 는 setup 보다 먼저 RV 를 통째로 지운다. 폴더 이름이 `qg-run.` 으로 시작하고 링크가 아닌지만 보고 임시 폴더 아래인지는 보지 않는다. 고쳐진 기록이 다른 세션의 RV 를 가리키면 그것이 지워질 수 있다(추론)."
    touches: []
    decides: [OQ16]
  - id: RC10
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "\"$QG/scripts/setup-qg.sh\" --ensure --session-id \"$SID\""
    line: 195
    claim: "문서 비평도 같은 세션 폴더와 `## 판정` 없는 result.md 를 만든다. 그 꼴만으로 「quality-pipeline 진행 중」 이라 읽으면 틀린다."
    touches: []
    decides: [OQ15, OQ16]
  - id: RC11
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "if [ \"${runs:-0}\" -gt 1 ]; then"
    line: 1577
    claim: "기록 펜스는 result.md 에 덧붙이므로 두 번 돌면 판정이 둘이 되고, 게시 펜스는 게시하지 않는다."
    touches: []
    decides: [OQ16]
  - id: RC12
    path: "plugins/quality-gates/README.md"
    anchor: "중간 단계와 레포 코드가 남긴 프로세스의 영향은 막지 않는다"
    line: 524
    claim: "지금 약속은 수치를 「레포 코드가 돌기 전 또는 만든 직후에」 읽는 것까지다. 파일에서 나중에 읽는 이어 가기는 이 문장의 범위를 바꾼다(추론)."
    touches: []
    decides: [OQ16]
  - id: RC13
    path: "plugins/quality-gates/scripts/qg-worktree.sh"
    anchor: "[[ \"$md_parent\" == \"$md_tmp\" ]]"
    line: 336
    claim: "memo-drop 은 이름 · 표지 · 임시 폴더 자리만 보고 주인 세션은 보지 않는다. 표지는 빈 파일이다(320줄)."
    touches: []
    decides: [OQ16]
  - id: RC14
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "exit 2 면 stderr 를 그대로 보이고 이 실행에서는 차등 테스트를 하지 않는다"
    line: 49
    claim: "D0 메모 실패면 D1~D6 을 돌지 않는다. 판정 뒤에는 무엇이든 e2e 로 가므로(SKILL.md 912줄) 이 실행에서는 e2e 가 코드의 첫 실행일 수 있다. D2 에만 건 표시는 이 길을 놓친다."
    touches: []
    decides: [OQ16]
```

## 확인하지 못함
- 앞에 띄운(배경이 아닌) 하위 agent 여럿이 도는 바로 그 사이에 압축이 일어날 수 있는지. 일어나지 않으면 F3 의 틈은 「돌아온 뒤, 응답 사본을 쓰기 전」 으로 좁아진다.
- 외부 리뷰어(`pr-review-toolkit`)가 검사받는 코드를 실행할 수 있는지. 실행할 수 있으면 ① 도 「코드가 돌기 전」 이 아니다.
- 실제 압축에서 위 실패가 얼마나 자주 나는지. F1 의 일부러 하는 위조는 압축 시점과 겹쳐야 해서 드물 것으로 보지만 재지 않았다.
- arXiv 2608.29381 의 본문(다섯 실패 유형의 정의)은 PDF 를 읽지 못해 초록만 봤다. GitHub 이슈와 초록은 WebFetch 요약을 거쳤다.

## 설계가 답해야 할 질문
- 표시가 없거나 읽을 수 없을 때 믿나, 다시 도나.
- 신원에 작업 트리와 범위 인자까지 넣나. 차등 kill switch 실행에서는 무엇으로 재나.
- 리뷰 줄이 나오기 전의 압축도 이어 가나, 나온 뒤만 이어 가나.
- 다시 돌 때 앞 실행이 찾은 막는 지적과 다시 돈 횟수를 사용자에게 알리나.
- 판정을 적은 뒤의 압축에도 S10(처음부터)을 그대로 적용하나.

## 위험 줄 대기

- 위험 — 숨은 가정: 압축 뒤 모델이 단계 파일을 다시 읽는다고 본다. 가장 잘된 선례인 지휘자도 압축 구간 126 가운데 10 에서는 지시서도 본문도 다시 읽지 않았다(그 구간이 단계를 빠뜨렸는지는 재지 않았다). 본문과 훅이 「지금 단계의 파일을 읽으라」 고 말해야 한다 — RC36 [RC36 → OQ14]
- 위험 — 숨은 가정: 본문이 기준 안이면 압축 뒤 남는다고 본다. 재개한 세션의 압축에서는 5,000자짜리도 돌아오지 않았다. 훅이 이 경우를 맡는다 — RC53 [RC53 → OQ11]
- 위험 — 숨은 가정: 마지막으로 부른 skill 이 도는 skill 이라고 본다. reviewing-brief 를 부른 뒤의 압축은 도는 일이 그것인지 그것을 부른 context-build 인지 부른 차례만으로 갈리지 않는다 — RC78 [RC78 → OQ15]
- 위험 — 숨은 가정: qg 결과 폴더가 있으면 quality-pipeline 이 돈다고 본다. artifact-critique 도 같은 세션 폴더를 만든다 — RC81 [RC81 → OQ15]
- 위험 — 숨은 가정: 리뷰 결과는 검사받는 코드가 돌기 전의 값이라고 본다. 리뷰어들이 리뷰 도중 레포의 테스트와 스크립트를 돌린다. 그 코드가 기록을 고쳤을 가능성은 남긴 채로 간다 ⟨S24⟩ — RC75 [RC75 → OQ16 · OQ18]
- 위험 — 숨은 가정: 파일의 글자 수를 재면 된다고 본다. 한도는 플러그인 경로가 치환되고 인자가 붙은 글에 걸리고, 늘어나는 몫은 설치 경로 길이에 따라 다르다. 세 skill 에서 682~2,260자가 늘었다 — RC29 [RC29 → OQ2]
- 위험 — 숨은 가정: 모델이 skill 을 다시 부를 수 있다고 본다. project-init 은 모델이 부를 수 없게 돼 있고 진행 파일도 없다 — RC43 [RC43 → OQ15]
- 위험 — 실패 양식: 이어 가는 사이 커밋이나 작업 트리가 바뀌면 옛 리뷰가 새 코드의 판정이 된다. 판정 줄의 커밋은 판정할 때의 HEAD 이고 리뷰한 커밋과 견주지 않는다 — RC80 [RC80 → OQ16]
- 위험 — 실패 양식: 되찾으려고 다시 부르면 시작 절차가 앞 결과를 먼저 지운다. 이어 갈지를 그 앞에서 정해야 한다 — RC60 [RC60 → OQ16]
- 위험 — 실패 양식: 「코드가 돌았다」 는 표시가 없는 것을 안 돈 것으로 읽으면, 표시가 지워졌거나 쓰기 전에 압축됐을 때 믿으면 안 되는 결과를 믿는다. 표시가 없으면 다시 도는 쪽이 안전하지만 그때는 앞 실행이 찾은 지적이 말없이 사라진다(맹점 조사의 추론)
- 위험 — 실패 양식: 압축 훅이 하위 agent 의 압축에서도 돌아 하위 agent 에게 본체의 할 일을 알린다. 훅 입력에 agent_id 가 있으면 가릴 수 있다 — RC77 [RC77 → OQ15]
- 위험 — 실패 양식: 글을 옮긴 뒤 테스트가 초록이지만 지키는 것이 없다. SKILL.md 만 보고 「이 글이 없다」 를 확인하는 테스트는 글이 파일로 가면 늘 통과한다. 펜스를 SKILL.md 에서 뽑아 돌리는 테스트도 겨냥을 함께 옮겨야 한다 ⟨S16⟩ — RC12 [RC12 → OQ14]
- 위험 — 실패 양식: 옛 전제를 묶은 테스트가 새 배치를 막는다. artifact-critique 와 intent-sync 의 테스트는 「압축 뒤 앞 5,000토큰만 남는다」 로 글의 자리를 확인한다 — RC67 [RC67 → OQ14]
- 위험 — 실패 양식: quality-pipeline 에 단계 파일을 가리키는 줄을 더하면 테스트 헬퍼가 실패한다. 지금은 두 절만 안다 — RC69 [RC69 → OQ14]
- 위험 — 실패 양식: 겹친 설명을 합치다 규칙이 약해진다. superpowers v6.2.0 은 절 하나를 지웠더니 지켜지던 규칙이 측정될 만큼 나빠졌다고 적었다(맹점 조사가 가져온 근거 — 직접 확인하지 않음). 합친 자리를 표로 남기고 앞뒤를 견준다 ⟨S16⟩
- 위험 — 실패 양식: 여섯은 지금 한도에서 고치기 전에도 본문이 통째로 남아, 고친 판만 확인하면 나눈 효과를 알 수 없다. 고치기 전 판과 견준다 ⟨S11⟩ — RC22 [RC22 → OQ8]
- 위험 — 실패 양식: 한 브랜치가 절을 옮기는 동안 다른 브랜치가 그 절을 고치면 수정이 새 파일에 옮겨지지 않는다. 2026-12-23 에 PR #496 이 큰 파일 여럿을, feature/leader-model-cap 이 다섯 SKILL.md 의 모델 줄을 고치고 있었다 — RC47 [RC47 → OQ4]
- 위험 — 실패 양식: quality-pipeline 을 먼저 나누면 qg 다시 짜기 E5 가 곧 지울 글을 옮기게 될 수 있다. 사용자가 알고 고른 대가다 ⟨S15⟩ — RC45 [RC45 → OQ10]
- 위험 — 실패 양식: artifact-critique 의 루프 절을 옮기면 2026-11-16 의 사용자 결정(줄이거나 옮기지 않는다)을 뒤집는다. 앞쪽의 진입 글을 옮기는 쪽이 그 결정과 맞는다 — RC41 [RC41 → OQ9]
- 위험 — 실패 양식: 설치본의 단계 파일을 읽을 때 권한 질문이 뜰 수 있다. 최근 9일 플러그인 폴더 읽기 804번에서는 거부가 없었다. 이 컴퓨터 한 대의 값이라 설치본에서 한 번 더 본다 ⟨S16⟩ — RC51 [RC51 → 없음]

## 반대 논거 기록 대기

#### ST1 — 여덟을 모두 단계 파일로 나눌지, 한도를 넘는 둘만 나눌지
- dispatch 입력: goal S1 · 전제 P1 첫째 목적은 압축 뒤에도 끝까지 가는 것(S1) · P2 20,000자 한도는 다시 걸릴 수 있다(orchestrator 도출) · P3 단계 파일을 압축 뒤 다시 읽는다(orchestrator 도출) · P4 세 플러그인의 skill 전부가 대상(S2) · P5 동작은 그대로(의도 맞추기 Q4) · 제약 S1~S12
- builder 출력: `### 조사 9` 블록 전문
- 게이트-전 확인: 전제 충돌 주장 0건. 웹 부착 8건 가운데 #117522 · 공식 문서 둘 · PR #2565 · #94564 는 본문을 직접 봤고, #2481 은 제목과 앞부분만 봤다. arXiv 2606.11543 과 저술 안내의 주장은 직접 확인하지 못했다. 리포 주장 9 중 확인 8 · 반증 1(RC42)
- 자격: 재검토 사유 없음 — 확인된 전제 충돌 0건
- 추천: builder refined · orchestrator 보완 — 목적(끝까지 간다)과 20,000자 기준을 그대로 지키면서, 지금 남아 있는 단계 글을 일부러 잃는 일을 줄인다
- 사용자 선택: S13 — 보완(refined). 버림: 「단계의 글은 모두 파일로」 를 여덟에 똑같이 적용 · 파일 글자 수로 재기 · 여덟을 한꺼번에 고치고 확인을 끝에 몰기

## audit §2 대기 줄

- 포화 판정 1: 아직 — 빈 곳 5개
- 포화 판정 2: 아직 — 빈 곳 5개
- 사용자 종료(@S25) — 마지막 판정 아직

## 분해안

| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 원칙과 압축 알림 훅 | 묶음 | skill 의 크기와 자동 압축을 devbrew 의 원칙으로 세우고, 압축으로 본문이 빠져도 하던 일의 진행 파일을 모델이 알게 한다 | 한다 CLAUDE.md 원칙 한 줄 · docs/plugin-authoring.md 에 지키는 법(20,000자 · 업무 단위 · 갈래 기준 · 압축 뒤 할 일의 자리) · spec-distill 과 quality-gates 의 압축 직후 훅 · 훅이 없음을 확인하는 테스트 넷 고치기 · 실제로 압축을 일으켜 확인하는 방법과 그 방법으로 훅 확인하기 · 원칙을 옮길 로드맵과 plugins/ 전체를 고칠 로드맵에 알리기 / 안 한다 skill 의 글 나누기 · 크기를 테스트로 막기 · 이 훅 말고 다른 훅 | 없음 | feature/compaction-notice-hook | CLAUDE.md, docs/plugin-authoring.md, plugins/spec-distill/hooks/, plugins/quality-gates/hooks/, plugins/spec-distill/scripts/devbrew-python.sh, plugins/quality-gates/scripts/devbrew-python.sh, plugins/spec-distill/dependencies.md, plugins/quality-gates/dependencies.md, plugins/spec-distill/tests/test_brief_review_meta.sh, plugins/quality-gates/tests/test_no_write_matcher_hooks.sh, plugins/quality-gates/tests/test_runtime_contract_invariance.sh, shared/tests/test_python_floor.sh, plugins/spec-distill/README.md, plugins/quality-gates/README.md, plugins/spec-distill/CHANGELOG.md, plugins/spec-distill/.claude-plugin/plugin.json, plugins/quality-gates/CHANGELOG.md, plugins/quality-gates/.claude-plugin/plugin.json | C1 · C9 · D2 · D3 · D6 · D8 · D10 · D11 · D13 · D14 · D16 · D17 · D19 · D23 · D25 · D27 · OQ1 · OQ2 · OQ3 · OQ4 · OQ6 · OQ8 · OQ11 · OQ12 · OQ13 · OQ15 · RC1 · RC16 · RC22 · RC29 · RC43 · RC49 · RC53 · RC77 · RC78 · RC81 · RC87 · RC88 · RC91 · K2 · K3 · K4 · K6 · K11 · K16 · K25 · K26 · K27 · K30 · S1 · S2 · S3 · S4 · S5 · S7 · S9 · S11 · S17 · S18 · S19 · S20 · S21 · S22 · S23 · S25 · S26 · S28 · S29 · S31 · S33 · S34 · «cc-117522» · «cc-94564» · «cc-context» · «cc-hooks» · «cc-skills» · «mattpocock» · «pstack» · «skill-creator» · «superpowers-2481» · «superpowers-2565» · «superpowers-size-test» | 없음 | 훅이 읽는 진행 파일의 조건(세션 · 끝났는지를 어디에 적는가) · 실제로 압축을 일으켜 전후를 견주는 방법 · 저술 가이드의 나누는 법 |
| E2 | artifact-critique | 묶음 | quality-gates 의 artifact-critique 가 도중에 압축돼도 끝까지 간다 | 한다 artifact-critique 다시 재기 · 먼저 줄이기(셸 코드는 스크립트로 옮기고 되풀이와 실행에 쓰이지 않는 글은 뺀다) · 파일은 하나로 두고 압축된 뒤에 할 일과 뒤쪽 안전 규칙을 맨 앞에 적기 · 비평이 끝났다는 표시를 남겨 압축 알림 훅이 읽게 하기 · E1 이 넘긴 압축 확인 도구 · 저술 가이드 · 훅의 빈틈 메우기 · 전후를 실제 압축으로 견주기 · 글의 자리를 옛 전제로 확인하는 테스트 고치기 · 비평자 쪽이 원인인 재시도는 비평자부터 다시 돌게 고치기 · 압축된 뒤에 필요한 글은 앞 20,000자 안에 두기(크기는 권장이고 통과 조건이 아니다) · skill 사이의 부름이 이어지는지 확인하기 / 안 한다 막힘 — 정비 로드맵(2026-12-23-stale-drift-cleanup-brief)의 E4, feature/codex-dispatch-check, feature/codex-doc-reviews 머지가 나올 때까지 시작하지 않는다 · E5 의 첫째 PR 과 동시에 고치기(quality-gates 는 하나씩 한다) · artifact-critique 의 루프 절 옮기기 · project-init(정비 로드맵이 통째로 제거한다) · 같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생겼는데 그 머지를 기다리지 않고 시작하기(시작하기 전에 다시 본다) | E1 | feature/small-skill-compaction | 없음 | C1 · C9 · D2 · D4 · D5 · D6 · D10 · D11 · D12 · D13 · D14 · D16 · D17 · D19 · D21 · D22 · D24 · D26 · OQ1 · OQ4 · OQ8 · OQ9 · OQ13 · OQ14 · OQ17 · RC12 · RC22 · RC29 · RC36 · RC41 · RC43 · RC47 · RC51 · RC67 · RC84 · K1 · K6 · K7 · K12 · K13 · K15 · K16 · K17 · K19 · K20 · ST1 · S1 · S2 · S5 · S7 · S11 · S13 · S14 · S16 · S17 · S20 · S21 · S22 · S27 · S32 · S34 · S35 · «mattpocock» · «pstack» · «skill-creator» · «skilljuror» · «superpowers-2565» | E1 의 확인 방법과 저술 가이드의 나누는 법 · E1 설계문서 미룸 표의 E2 몫 · PR 515 리뷰의 제안 셋(가이드에 빠진 옵션 값 · git 이 둘째 물음에만 답하지 못할 때 리뷰와 지휘를 말없이 빠뜨리는 것 둘) · E1 의 결정 B4(D14 가운데 진행 파일에 지금 단계와 다시 부를 명령을 남기는 부분은 따르지 않는다) · 압축 확인 도구를 먼저 쓰는 에픽이 --tools 에 Skill 을 넣을지 정하고, 뒤 에픽은 같은 조건으로 잰다 | 없음 |
| E3 | 앞단 skill 셋 | 묶음 | 의도 맞추기 · 컨텍스트 쌓기 · 로드맵 잡기가 도중에 압축되거나 끊겨도 다음 단계로 넘어간다 | 한다 PR 둘로 나누기(첫째 context-build 와 압축 알림, 둘째 intent-sync 와 roadmap-draft. 둘째는 첫째가 머지된 뒤) · 셋을 먼저 줄이기(셸 코드는 스크립트로 옮기고 되풀이와 실행에 쓰이지 않는 글은 뺀다) · 본문에는 흐름만 두고 남는 글을 업무 단위의 파일로 옮기기(context-build · finishing.md) · intent-sync 와 roadmap-draft 는 줄이기만 하기 · 본문 맨 앞에 압축됐으면 지금 단계의 파일을 다시 읽으라고 적기 · 끊기는 곳 둘 고치기(컨텍스트 쌓기의 마무리 도중 · 의도 맞추기의 넘김 목록) · 끝난 일을 상태 파일에 적어 가르기 · 의도 맞추기와 로드맵 잡기, 지휘자로 넘기는 하나짜리 일도 압축 알림에 넣기 · 다음 단계로 넘기는 경로를 레포 상대경로로 바꾸기 · 셋을 실제 압축으로 전후 견주기 · 압축된 뒤에 필요한 글은 앞 20,000자 안에 두기(크기는 권장이고 통과 조건이 아니다) · skill 사이의 부름이 이어지는지 확인하기 / 안 한다 막힘 — 화면 글을 걷는 로드맵(2026-11-29-obvious-tradeoff-text-brief)의 E10, 하나짜리 일의 지휘자 로드맵(2026-12-23-single-spec-conductor) E1, 정비 로드맵(2026-12-23-stale-drift-cleanup-brief)의 E6, feature/conductor-epic-briefing, feature/epic-context-carryover 머지가 나올 때까지 시작하지 않는다. 첫째 PR 은 feature/codex-doc-reviews 를, 둘째 PR 은 feature/leader-merge-coordination 을 더 기다린다 · E4 · E6 · E5 의 둘째 PR 과 동시에 고치기(spec-distill 은 하나씩 한다) · 문서 리뷰 엔진 · 같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생겼는데 그 머지를 기다리지 않고 시작하기(시작하기 전에 다시 본다) | E1 | feature/front-stage-compaction, feature/intent-roadmap-compaction | 없음 | C1 · C9 · D2 · D4 · D5 · D6 · D7 · D10 · D11 · D12 · D13 · D14 · D16 · D17 · D18 · D19 · D21 · D22 · D26 · OQ1 · OQ4 · OQ7 · OQ8 · OQ9 · OQ12 · OQ13 · OQ14 · OQ17 · RC12 · RC33 · RC35 · RC36 · RC47 · RC51 · RC67 · RC78 · RC84 · K1 · K3 · K12 · K13 · K15 · K16 · K17 · K20 · K22 · K24 · ST1 · S1 · S2 · S5 · S7 · S8 · S11 · S12 · S13 · S16 · S17 · S19 · S20 · S21 · S22 · S27 · S34 · S35 · «mattpocock» · «pstack» · «skill-creator» · «skilljuror» | E1 의 확인 방법과 진행 파일의 조건 · 저술 가이드의 나누는 법 · E1 설계문서 미룸 표의 E3 몫 · E1 의 결정 B4(D14 가운데 진행 파일에 지금 단계와 다시 부를 명령을 남기는 부분은 따르지 않는다) · 압축 확인 도구를 먼저 쓰는 에픽이 --tools 에 Skill 을 넣을지 정하고, 뒤 에픽은 같은 조건으로 잰다 | 문서 리뷰 skill 에서 고칠 넷(E3 설계문서 미룸 표) |
| E4 | 문서 리뷰 skill 둘 | 묶음 | 설계문서와 결과물의 리뷰가 라운드 도중에 압축되거나 끊겨도 하던 라운드를 잇는다 | 한다 spec-review 와 reviewing-brief 를 먼저 줄이기(셸 코드는 스크립트로 옮기고 되풀이와 실행에 쓰이지 않는 글은 뺀다) · 둘에 겹치는 설명 합치기 · 본문에는 흐름만 두고 남는 글을 업무 단위의 파일로 옮기기 · 본문 맨 앞에 압축됐으면 지금 단계의 파일을 다시 읽으라고 적기 · 다시 들어올 때 하던 라운드를 잇게 고치기 · 둘을 실제 압축으로 전후 견주기 · spec-review 의 「컨텍스트 쌓기 다시 열기」 가 넘길 것과 끝난 일의 처리 정하기 · spec-review 가 지휘자에게 넘기는 경로를 레포 상대경로로 바꾸기 · 설계 승인에서 바로 지휘자로 넘긴 하나짜리 일을 압축 알림에 넣기 · 압축된 뒤에 필요한 글은 앞 20,000자 안에 두기(크기는 권장이고 통과 조건이 아니다) · skill 사이의 부름이 이어지는지 확인하기 / 안 한다 막힘 — 화면 글을 걷는 로드맵(2026-11-29-obvious-tradeoff-text-brief)의 E10, 하나짜리 일의 지휘자 로드맵(2026-12-23-single-spec-conductor) E1, 정비 로드맵(2026-12-23-stale-drift-cleanup-brief)의 E6, feature/codex-doc-reviews 머지가 나올 때까지 시작하지 않는다 · E3 · E6 · E5 의 둘째 PR 과 동시에 고치기(spec-distill 은 하나씩 한다) · 리뷰어 · 상한 · 판정 기준 바꾸기 · 같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생겼는데 그 머지를 기다리지 않고 시작하기(시작하기 전에 다시 본다) | E1 | feature/doc-review-compaction | 없음 | C1 · C9 · D2 · D4 · D5 · D6 · D7 · D10 · D11 · D12 · D13 · D14 · D16 · D17 · D18 · D19 · D21 · D22 · D26 · OQ1 · OQ4 · OQ7 · OQ8 · OQ9 · OQ12 · OQ13 · OQ14 · OQ17 · RC12 · RC34 · RC36 · RC47 · RC51 · RC78 · RC84 · K1 · K3 · K12 · K15 · K16 · K17 · K20 · K23 · ST1 · S1 · S2 · S5 · S7 · S11 · S12 · S13 · S16 · S17 · S19 · S20 · S21 · S22 · S27 · S34 · S35 · «mattpocock» · «pstack» · «skill-creator» · «skilljuror» · «superpowers-2565» | E1 의 확인 방법과 진행 파일의 조건 · 저술 가이드의 나누는 법 · E1 설계문서 미룸 표의 E4 몫 · E3 설계문서(docs/superpowers/specs/2026-12-25-front-stage-compaction-design.md) 미룸 표의 넷 · E1 의 결정 B4(D14 가운데 진행 파일에 지금 단계와 다시 부를 명령을 남기는 부분은 따르지 않는다) · 압축 확인 도구를 먼저 쓰는 에픽이 --tools 에 Skill 을 넣을지 정하고, 뒤 에픽은 같은 조건으로 잰다 | 없음 |
| E5 | quality-pipeline 줄이고 나누기 | 묶음 | 품질 리뷰가 도중에 압축돼도 남은 단계를 잃지 않는다 | 한다 PR 둘로 나누기(첫째 quality-pipeline, 둘째 qg-review.md. 서로 기다리지 않는다) · quality-pipeline 을 먼저 줄이기(셸 코드는 스크립트로 옮기고 되풀이와 실행에 쓰이지 않는 글은 뺀다) · 본문에는 흐름만 두고 남는 글을 업무 단위의 단계 파일로 옮기기 · 본문 맨 앞에 압축됐으면 지금 단계의 파일을 다시 읽으라고 적기 · 판정 뒤 게시 전에 압축되면 게시가 남았다고 알리기 · qg-review.md 줄이고 나누기 · 실제 압축으로 전후 견주고 거기서 드러난 것만 고치기 · 압축된 뒤에 필요한 글은 앞 20,000자 안에 두기(크기는 권장이고 통과 조건이 아니다) · skill 사이의 부름이 이어지는지 확인하기 / 안 한다 막힘 — 첫째 PR 은 정비 로드맵(2026-12-23-stale-drift-cleanup-brief)의 E4, feature/codex-dispatch-check, feature/codex-doc-reviews, feature/conductor-resource-use 머지가, 둘째 PR 은 정비 로드맵의 E7, 화면 글을 걷는 로드맵(2026-11-29-obvious-tradeoff-text-brief)의 E10, feature/conductor-resource-use 머지가 나올 때까지 시작하지 않는다 · 첫째 PR 을 E2 와, 둘째 PR 을 E3 · E4 · E6 과 동시에 고치기(같은 플러그인은 하나씩 한다) · 끝난 리뷰를 이어 쓰는 장치 만들기(모델과 자동 압축에 맡긴다) · 탐지 리뷰어 교체와 남은 기능의 처분(qg 다시 짜기 로드맵의 E5 가 이 에픽 뒤에 한다) · 판정 기준 바꾸기 · 같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생겼는데 그 머지를 기다리지 않고 시작하기(시작하기 전에 다시 본다) | E1 | feature/quality-pipeline-compaction, feature/qg-review-split | 없음 | C1 · C9 · D2 · D4 · D5 · D6 · D7 · D10 · D11 · D12 · D13 · D14 · D15 · D16 · D17 · D19 · D20 · D21 · D22 · D26 · D28 · OQ1 · OQ4 · OQ5 · OQ8 · OQ9 · OQ10 · OQ12 · OQ13 · OQ14 · OQ16 · OQ17 · OQ18 · RC12 · RC36 · RC45 · RC47 · RC51 · RC60 · RC69 · RC75 · RC77 · RC80 · RC81 · RC84 · RC86 · RC89 · RC90 · K1 · K4 · K5 · K8 · K9 · K10 · K11 · K12 · K14 · K15 · K16 · K17 · K18 · K20 · K21 · K28 · K29 · ST1 · S1 · S2 · S5 · S6 · S7 · S10 · S11 · S13 · S15 · S16 · S17 · S19 · S20 · S21 · S22 · S24 · S27 · S30 · S34 · S35 · S36 · S37 · «mattpocock» · «pstack» · «skill-creator» · «skilljuror» · «superpowers-2565» | E1 의 확인 방법과 진행 파일의 조건 · 저술 가이드의 나누는 법 · E1 설계문서 미룸 표의 E5 몫(하위 agent 로 도는 담당자가 압축 뒤 이어 가는 일은 장치를 더하지 않고 모델과 자동 압축에 맡긴다) · E1 의 결정 B4(D14 가운데 진행 파일에 지금 단계와 다시 부를 명령을 남기는 부분은 따르지 않는다) · 압축 확인 도구를 먼저 쓰는 에픽이 --tools 에 Skill 을 넣을지 정하고, 뒤 에픽은 같은 조건으로 잰다 | 나뉜 단계 파일의 자리(qg 다시 짜기 로드맵의 E5 가 그 위에서 고친다) |
| E6 | 지휘 참고 파일 | 묶음 | 지휘 도중 압축돼도 하던 일에 필요한 글만 다시 읽어 이어 간다 | 한다 team-files.md 와 conductor-dispatch.md 를 다시 재고 먼저 줄이기(셸 코드는 스크립트로 옮기고 되풀이와 실행에 쓰이지 않는 글은 뺀다) · 그래도 넘으면 업무 단위로 나누기 · 그 파일을 가리키는 자리와 글을 확인하는 테스트 옮기기 · 압축된 뒤에 필요한 글은 앞 20,000자 안에 두기(크기는 권장이고 통과 조건이 아니다) · skill 사이의 부름이 이어지는지 확인하기 / 안 한다 막힘 — 정비 로드맵(2026-12-23-stale-drift-cleanup-brief)의 E7, 지휘 맥락 경제 로드맵(2026-11-14-conductor-context-economy-brief) E6 의 첫 PR(feature/principles-flow), 화면 로드맵(2026-12-06-artifact-dashboard-brief) E2 의 PR 둘(feature/herdr-required-entry · feature/herdr-worker-cleanup), 화면 글을 걷는 로드맵(2026-11-29-obvious-tradeoff-text-brief)의 E10, feature/leader-merge-coordination, feature/conductor-epic-briefing, feature/epic-context-carryover, feature/conductor-resource-use, feature/codex-dispatch-check, feature/codex-doc-reviews 머지가 나올 때까지 시작하지 않는다 · E3 · E4 · E5 의 둘째 PR 과 동시에 고치기(spec-distill 은 하나씩 한다) · 기준 안에 있는 epic-conductor 본문 · 형식 정본의 규칙 바꾸기 · 같은 파일을 예약한 다른 로드맵의 에픽에 브랜치가 생겼는데 그 머지를 기다리지 않고 시작하기(시작하기 전에 다시 본다) | E1 | feature/conducting-reference-split | 없음 | C1 · C9 · D4 · D5 · D7 · D10 · D13 · D19 · D21 · D22 · D26 · OQ4 · OQ12 · OQ13 · OQ14 · OQ17 · RC12 · RC36 · RC47 · RC51 · RC84 · RC88 · K1 · K12 · K15 · K17 · K20 · K27 · S1 · S16 · S17 · S19 · S20 · S21 · S22 · S27 · S34 · S35 · «cc-context» · «skill-creator» | 저술 가이드의 나누는 법 | 없음 |

고친 횟수: 0
승인: 「승인」
재분해 승인(2026-12-24): 「이대로 다시 나눈다」
재분해 승인(2026-12-25): 「이대로 다시 나눈다」

경로 근거(2026-12-23 19시 origin/main 0982520e3 에서 확인):
- E1 — CLAUDE.md 「원칙」 절(항목 하나) · docs/plugin-authoring.md(크기 · 압축 절 없음) · 훅 테스트 넷은 임시 사본에 시험용 훅을 넣어 실패를 확인했다(RC87 · RC91). 훅 파일 이름을 `compact-` 로 시작하면 test_stale_terms.sh 의 V15 에도 걸린다. 관련 테스트 열다섯만 돌렸고 test_review_hook_removed.py 는 사본에 git 기록이 없어 가리지 못했다
- E2 – E6 — 막힌 에픽이라 고칠 자리를 열지 않았다. 경로 예약이 없으므로 다른 로드맵(화면 글 E6 · qg 다시 짜기 E5)에는 따로 알린다
대화에서 온 근거: E6 — conductor-dispatch.md 가 21,337자로 20,000자를 넘는 넷째 참고 파일이 됐다(결정할 때는 셋이었다)
대화에서 온 근거: E3 · E4 · E5 — feature/single-spec-conductor 가 구현 중이고 그 로드맵이 앞단 skill 셋 · spec-review · finishing.md · qg-review.md 를 예약했다
대화에서 온 근거: E2 – E6 — 로드맵에 예약만 있고 브랜치가 없는 일은 기다리지 않는다. 시작할 때 다시 보고 브랜치가 생겼으면 기다린다(모델이 정해 분해안 승인 때 보였다)

## 생성 기록

- docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/E1.md
- docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/E2.md
- docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/E3.md
- docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/E4.md
- docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/E5.md
- docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/E6.md
- docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md
