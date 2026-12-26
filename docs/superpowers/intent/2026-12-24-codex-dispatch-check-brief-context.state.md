---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-24-codex-dispatch-check-intent.md
session_id: 33a7ae0f-e457-415b-9461-a56aadf5a047
phase: 1
coverage:
  floor:
    root_problem: {status: closed, evidence: "S1 · S5", reopened: 0, reopen_log: []}
    landscape: {status: closed, evidence: "S2 · S9", reopened: 0, reopen_log: []}
    skepticism: {status: closed, evidence: "S9", reopened: 0, reopen_log: []}
    blind_spot: {status: closed, evidence: "S8", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "S13", reopened: 0, reopen_log: []}
  derived:
    - {name: "internal_research", rationale: "레포 주장을 받았으므로 그 처분을 사용자 답으로 닫는다", status: closed, evidence: "S11 · S12", reopened: 0, reopen_log: []}
    - {name: "샌드박스 밖 통로", rationale: "앱 · MCP · 웹 검색은 샌드박스가 아니라 각자 설정이 다룬다", status: closed, evidence: "S3 · S8", reopened: 0, reopen_log: []}
    - {name: "실행 사본의 격리와 수명", rationale: "보통 모드의 codex 는 실제 체크아웃에 서고, 임시 폴더에는 다른 리뷰어의 자료가 있다", status: closed, evidence: "S10", reopened: 0, reopen_log: []}
    - {name: "사본 안에서 테스트가 돌 조건", rationale: "git worktree 에는 무시된 의존성 폴더가 없고 명령 네트워크는 닫는다", status: closed, evidence: "S10", reopened: 0, reopen_log: []}
    - {name: "결과를 받는 쪽의 계약", rationale: "답 형식을 바꾸면 추출기와 실패 판정이 함께 움직인다", status: closed, evidence: "S5 · S9", reopened: 0, reopen_log: []}
    - {name: "바꾸는 동안의 락 이행", rationale: "read-only 와 codex exec 글자를 요구하는 테스트가 있다", status: closed, evidence: "S11 · S12", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 1, repo_researcher: 1, open_researcher: 2}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage_mapper, round: 1, batch: 1, changed: [OQ3, OQ4], opened: [], summary: "보통 모드의 쓰기 대상이 실제 체크아웃임 · 웹 검색과 디스크 읽기를 함께 열면 밖으로 보내기 금지와 부딪힘 · 파생 차원 여섯"}
    - {n: 2, device: open_researcher, round: 1, batch: 1, changed: [OQ1, OQ2, OQ5], opened: [], summary: "exec 는 Stable · app-server 는 실험 · Python SDK 는 안정판 · 공식 플러그인 유지가 뜸함 · 스키마는 도중 글에도 걸림 · 로컬 리뷰는 일반 한도"}
    - {n: 3, device: open_researcher, round: 1, batch: 1, changed: [OQ3, OQ4], opened: [], summary: "샌드박스와 앱 도구는 별개 · 폴더별 권한 프로필(베타) · -s 를 넘기면 프로필이 무시됨 · 대상 레포 스킬이 실린다는 보고"}
    - {n: 4, device: orchestrator, round: 1, batch: 2, changed: [OQ3, OQ4, OQ5], opened: [], summary: "샌드박스 탐침과 한도 조회 실측"}
    - {n: 5, device: orchestrator, round: 1, batch: 3, changed: [], opened: [], summary: "조사 1 의 레포 주장 확인"}
    - {n: 6, device: orchestrator, round: 1, batch: 4, changed: [], opened: [], summary: "조사 2 의 바깥 주장 원문 확인"}
    - {n: 7, device: orchestrator, round: 1, batch: 5, changed: [OQ3, OQ4], opened: [], summary: "좁은 권한 프로필과 실리는 지시를 실측"}
    - {n: 8, device: orchestrator, round: 2, batch: 6, changed: [OQ1, OQ3, OQ4], opened: [OQ7, OQ8], summary: "herdr 세션에서 codex 를 실제로 돌려 신뢰 질문 · 상태 · 권한 · 이어 묻기를 잼"}
    - {n: 9, device: blind-spot-prober, round: 2, batch: 7, changed: [OQ2, OQ3, OQ5, OQ7], opened: [], summary: "신뢰와 권한의 얽힘 · 환경 변수로 새는 비밀 · 한도 · 형식 비교의 한계"}
    - {n: 10, device: orchestrator, round: 2, batch: 8, changed: [OQ3, OQ7], opened: [], summary: "신뢰 값마다 레포 설정이 먹는지와 뜨는 질문을 실측"}
    - {n: 11, device: orchestrator, round: 2, batch: 9, changed: [OQ2, OQ5], opened: [], summary: "지금 형식과 자유 형식을 #388 에서 한 번씩 돌려 찾은 결함과 한도 사용을 견줌"}
    - {n: 12, device: orchestrator, round: 3, batch: 10, changed: [OQ3], opened: [], summary: "키 이름의 환경 변수가 codex 명령에 넘어가는지와 막는 설정을 실측"}
    - {n: 13, device: steelman-builder, round: 3, batch: 11, changed: [OQ3, OQ9], opened: [], summary: "herdr 유지 · 근거와 완료 판정을 다듬자는 추천. 실제 크기 리뷰와 한도에 걸린 세션은 재지 않았다고 짚음"}
    - {n: 14, device: orchestrator, round: 3, batch: 12, changed: [OQ3, OQ9], opened: [], summary: "한도에 걸린 herdr 세션은 error 로 떠 완료와 갈린다 · hc wait 는 시작 전 idle 에 돌아온다"}
    - {n: 15, device: repo-researcher, round: 3, batch: 11, changed: [OQ3, OQ4, OQ6], opened: [], summary: "codex 를 부르고 읽고 고정하는 파일 전수 · 버릴 트리는 qg 범위 모드에만 있음"}
    - {n: 16, device: orchestrator, round: 3, batch: 13, changed: [], opened: [], summary: "조사 15 의 주장 74개 대조"}
  saturation_log: []
  open_decisions:
    - id: OQ1
      text: "codex 를 무엇으로 부를까 — codex exec 를 고쳐 쓸지, herdr 에 띄운 codex 세션이나 다른 연결 방식으로 바꿀지"
      dimension: landscape
      status: resolved
      resolved_by: S2
    - id: OQ2
      text: "답 형식을 무엇으로 할까 — 출력 스키마 · 자유 글 · 둘을 섞은 것"
      dimension: skepticism
      status: resolved
      resolved_by: S5
    - id: OQ3
      text: "권한을 푼 채로 안 풀 것 넷(밖의 파일 고치기 · 밖으로 보내기 · 대상 안 글의 지시 · 실패를 통과로 침)을 무엇으로 막을까"
      dimension: blind_spot
      status: open
      resolved_by: null
    - id: OQ4
      text: "쓰기를 열 위치는 정확히 어디인가"
      dimension: blind_spot
      status: open
      resolved_by: null
    - id: OQ5
      text: "사용 한도가 모자랄 때 codex 를 어디서 어떤 기준으로 뺄까"
      dimension: root_problem
      status: resolved
      resolved_by: S7
    - id: OQ6
      text: "줄일 스크립트와 테스트는 무엇인가"
      dimension: open_questions
      status: open
      resolved_by: null
    - id: OQ7
      text: "새 폴더에서 codex 가 묻는 폴더 신뢰 질문을 어떻게 넘길까"
      dimension: 실행 사본의 격리와 수명
      status: resolved
      resolved_by: S8
    - id: OQ8
      text: "herdr 가 없는 환경에서는 codex 리뷰를 어떻게 할까"
      dimension: root_problem
      status: resolved
      resolved_by: S20
    - id: OQ9
      text: "herdr 세션으로 옮기는 방향을 그대로 둘까 — 공식 문서는 스크립트에서 부르는 길로 codex exec 를 안내한다"
      dimension: skepticism
      status: resolved
      resolved_by: S9
    - id: OQ10
      text: "결과 파일이 이번 실행의 codex 가 쓴 것인지 어떻게 확인할까"
      dimension: blind_spot
      status: open
      resolved_by: null
    - id: OQ11
      text: "세션을 어떻게 띄우고 기다릴까 — herdr 터미널 밖에서 띄워지는지 · 시간 제한의 값 · 신뢰 질문과 새 판 알림에서 멈추지 않게 하는 법"
      dimension: open_questions
      status: open
      resolved_by: null
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "herdr 세션으로 옮기기 — codex 리뷰를 부르는 방법"
  - id: S3
    source: chosen
    round: 1
    text: "둘 다 열고 비밀만 막기 — 디스크 읽기와 웹 검색을 열고 비밀 자리만 못 읽게 한다"
  - id: S4
    source: chosen
    round: 1
    text: "초기화하고 비교 — 한도 초기화를 직접 한 뒤 지금 형식과 자유 형식을 비교한다"
  - id: S5
    source: chosen
    round: 2
    text: "자유 글 — codex 는 자유롭게 쓰고 Claude 가 지적을 목록으로 옮기며 원문도 남긴다"
  - id: S6
    source: chosen
    round: 2
    text: "빼고 알리기 — herdr 가 없으면 codex 없이 리뷰를 끝내고 돌지 못했다는 것과 herdr 설치 방법을 알린다"
  - id: S7
    source: chosen
    round: 2
    text: "기준 없이 돌리기 — 문서 리뷰에서도 지금처럼 늘 부르고, 한도에 걸리면 알리고 넘어간다"
  - id: S8
    source: chosen
    round: 2
    text: "넷 다 막기 — 레포가 심는 지시 · 환경 변수의 키 · PR 댓글로 나가는 비밀 · 멈춤이나 안 한 일을 끝남으로 읽는 것"
  - id: S9
    source: chosen
    round: 3
    text: "보완 — herdr 로 옮기되 이유는 도중에 끼어들 수 있다는 것으로 바로잡고, 완료는 결과 파일로 판정하고, 시간 제한을 두고, 이어 묻기는 필요할 때만 한다. 구현할 때 실제 크기의 리뷰를 한 번 돌려 확인한다"
  - id: S10
    source: chosen
    round: 4
    text: "의존성 폴더만 더 — 모든 리뷰에 복사본을 만들고 커밋하지 않은 변경도 넣는다. git 이 무시하는 것 가운데 의존성 폴더만 읽기용으로 이어 주고 .env 는 뺀다"
  - id: S11
    source: chosen
    round: 4
    text: "다 지우고 새로 조금만 — 쓸모없어진 스크립트와 테스트를 모두 지우고 안 풀 것 넷과 비밀 차단만 새 테스트로 지킨다"
  - id: S12
    source: chosen
    round: 4
    text: "코드 리뷰 먼저 — 첫 PR 에서 코드 리뷰만 옮겨 실제 리뷰로 확인하고, 둘째 PR 에서 나머지 셋을 옮기며 옛 것을 지운다"
  - id: S13
    source: chosen
    round: 4
    text: "마치고 설계로 — 남은 구체적인 방법은 설계에서 정한다. 조사가 충분한지 따로 판정하는 단계는 건너뛴다"
  - id: S14
    source: chosen
    round: 4
    text: "설계 하나로 — 설계문서는 하나로 쓰고 구현만 PR 두 개로 나눈다"
  - id: S15
    source: chosen
    round: 5
    text: "herdr 유지, 이유만 바로잡기 — 이유를 「사람이 같은 화면에서 지켜보고 직접 말할 수 있다」로 바꾸고, SDK로도 끼어들 수 있다는 사실을 조사 절에 적습니다."
  - id: S16
    source: chosen
    round: 5
    text: "커밋 범위 리뷰만 예외 — 커밋 범위를 리뷰할 때는 끝 커밋만 담은 복사본을 쓰고, 그 밖의 리뷰에만 커밋 안 한 변경을 넣습니다."
  - id: S17
    source: chosen
    round: 5
    text: "끄는 설정 우선, 종류별로 정하기 — 리뷰 종류별로 허용 범위를 정하고, 사용자가 웹을 꺼 두면 그 설정을 우선합니다. 웹을 안 쓰던 리뷰를 새로 허용할지는 설계에서 정합니다."
  - id: S18
    source: chosen
    round: 5
    text: "결과 파일 보호를 조건으로 — 테스트가 결과를 만들거나 바꾸지 못하게 하는 방법과 이번 실행의 결과인지 확인하는 방법을 설계에서 정합니다. 확인 못 하면 리뷰 실패로 남깁니다."
  - id: S19
    source: chosen
    round: 5
    text: "사용자만 — Claude는 처음 글을 보내고, 멈췄거나 결과 파일이 없을 때 끝내라고 재촉하는 것까지만 합니다."
  - id: S20
    source: chosen
    round: 5
    text: "hc 명령만 있으면 띄우기 — herdr 터미널 밖에서도 띄웁니다. 되는지는 설계에서 재고, 명령이 없을 때만 codex를 빼며 설치 방법을 알립니다."
  - id: S21
    source: chosen
    round: 6
    text: "권한 확인 못 하면 중단 — 실제로 적용된 제한을 확인하고, 확인하지 못하면 codex를 실행하지 않고 실패로 남깁니다. 문서의 단정한 문장도 「이 컴퓨터에서 시험한 조합」으로 좁힙니다."
  - id: S22
    source: chosen
    round: 6
    text: "리뷰가 보는 코드와 똑같이 — 브랜치 리뷰는 현재 커밋만, 토픽 리뷰는 합친 코드, 커밋 범위 리뷰는 끝 커밋, 나머지는 커밋 안 한 변경까지 넣습니다."
  - id: S23
    source: chosen
    round: 6
    text: "남은 세션 종료까지 조건으로 — 부른 쪽이 끝나거나 시간이 초과된 뒤에도 세션이 남는지 재고, 남은 세션을 끝낸 뒤 복사본을 치우는 방법을 설계에서 정합니다."
  - id: S24
    source: chosen
    round: 6
    text: "있는 스크립트 이어 쓰기 — 조사 줄을 사실대로 고치고, 있는 스크립트를 기본안으로 둡니다. 설계에는 codex용 이름 · 의존성 폴더 잇기 · 치우는 때만 남깁니다."
  - id: S25
    source: chosen
    round: 7
    text: "함께 쓰는 길을 설계 목록에 — 두 플러그인이 함께 쓰도록 shared/ 로 옮길지와 브랜치 리뷰용 길을 어떻게 더할지를 설계에서 정합니다. 이어 쓴다는 기본안은 그대로입니다."
  - id: S26
    source: chosen
    round: 7
    text: "마지막 답 받기를 첫 후보로 — codex의 Stop 훅이 넘기는 마지막 답을 받아, 부른 쪽이 codex가 못 쓰는 자리에 파일을 씁니다. 되는지는 설계에서 잽니다."
  - id: S27
    source: chosen
    round: 7
    text: "켜져 있으면 읽기만 — 스위치가 켜져 있으면 codex는 테스트와 재현 코드를 돌리지 않고 읽기만 하는 리뷰를 합니다. 실제로 막는 방법은 설계에서 정합니다."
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
devbrew에서 codex를 시키는 방식에 대해서 점검해야함 너무 옛날 방식은 아닌지 등 혹은 오히려 이렇게 형식을 가두는게 최근 모델에게는 안좋을 수 있음 너무 억제하는건 아닌지 확인, 권한쪽과 장치들도 확인, 이 모든건 herdr 담당자 방식으로 쓰면 해결 어느정도 되는건 아닌가도 보고
~~~

## 문답

### 라운드 1
- Q1 물은 것: 점검 보고서로 끝낼까, 고치는 것까지 갈까?
  - 추천: 보고서를 먼저 내고, 거기서 고른 것을 이 브랜치에서 고친다 · 근거: 사용자의 말 · 내줌: 보고서만 낼 때보다 오래 걸리고 중간에 한 번 더 골라야 한다
  - 답: [직접 말함]
- Q2 물은 것: herdr 담당자 방식이 (가) 지금 하는 리뷰를 herdr 에 띄운 codex 세션에 맡기는 것인가, (나) 계획과 구현도 codex 담당자에게 맡기는 것인가?
  - 추천: (가). (나)는 이번 범위에서 뺀다 · 근거: 모델 짐작 · 내줌: codex 를 구현자로 써 볼 기회가 미뤄진다
  - 답: [추천 수락]
- Q3 물은 것: codex 의 답이 얕거나 틀에 갇혔다고 직접 느낀 실행이 있나?
  - 추천: 특정 장면은 없고 일반적인 걱정이다. 같은 변경을 지금 형식과 자유 형식으로 돌려 비교한다 · 근거: 모델 짐작 · 내줌: 비교에 codex 한도를 쓰고, 한도가 풀린 뒤에야 돌릴 수 있다
  - 답: [추천 수락]
- Q4 물은 것: codex 를 읽기만 하게 둘까, 버릴 복사본 안에서는 파일을 쓰고 테스트도 돌리게 할까?
  - 추천: 버릴 복사본 안에서는 쓰기와 실행을 풀고, 개인 스킬과 앱 도구는 끈다. 원래 레포는 계속 못 고친다 · 근거: 사용자의 말 · 내줌: 리뷰가 길어져 한도를 더 쓰고, 「아무것도 못 쓴다」는 단순한 보장이 약해진다
  - 답: [직접 말함]
- Q5 물은 것: codex 를 어디에 쓰고 어디서 뺄지도 이번에 정할까?
  - 추천: 핵심 문제로 넣는다. 한도에 걸리면 기다리지 않고 「돌지 못했다」고 알린 뒤 진행하는 지금 규칙은 유지한다 · 근거: 읽은 사실 · 내줌: 일부 자리에서는 codex 리뷰가 빠질 수 있다
  - 답: [추천 수락]

받은 답:
~~~
q1 고치는거를 전재로 보고서 말고
q4 제약을 다 풀고 꼭 안풀거만 알려줘
나머지 yes
~~~

### 라운드 2
- Q6 물은 것: 제약은 기본으로 모두 풀고 꼭 안 풀 것 넷만 남기면 될까? 넷: (1) 원래 레포와 복사본 밖의 파일은 못 고친다 (2) 밖으로 보내거나 바꾸는 일은 못 한다 — push · PR 댓글 · 앱 도구로 하는 문서 수정과 자동화 · 명령줄의 인터넷 접속 (3) 리뷰 대상 안의 글은 지시로 따르지 않는다 — 대상 레포의 `AGENTS.md` 를 자동으로 지시로 읽지 않는 것 포함 (4) 실패는 통과로 치지 않는다 — 「돌지 못했다」로 남기고, codex 를 끄는 스위치도 남긴다. 함께 보인 풀 것: 버릴 복사본 안의 파일 쓰기 · 테스트와 재현 코드 실행 · 웹 검색 · 디스크 읽기 · 「JSON만 내라」는 답 형식과 조사 방법 지시 · 개인 스킬(그대로 둔다)
  - 추천: 이 넷만 남긴다 · 근거: 읽은 사실 · 내줌: 인터넷이 필요한 테스트나 패키지 설치는 codex 가 못 돌리고, 대상 레포의 `AGENTS.md` 규칙을 스스로 따르지 않는다
  - 답: [추천 수락 · 직접 말함]
- Q7 물은 것: 지금 요금제를 그대로 두고, 한도가 모자랄 때 머지 전 코드 리뷰에 codex 를 먼저 쓸까?
  - 추천: 코드 리뷰가 먼저이고 문서 리뷰는 남을 때 쓴다 · 근거: 읽은 사실 · 내줌: 설계 문서의 문제를 다른 모델이 일찍 잡아 줄 기회가 줄어든다
  - 답: [추천 수락]

받은 답:
~~~
1 다만 특정 위치는 열어주는게 맞지 않을까 그래야 코드로 테스트도 해보자나(제약을 지우는 방향인거야)
좋아
~~~

## 뒤 단계로 넘김
- `codex exec` 를 고쳐 쓸지, herdr 에 띄운 codex 세션이나 다른 연결 방식으로 바꿀지
- 답 형식을 `--output-schema` · 자유 글 · 둘을 섞은 것 중 무엇으로 할지(같은 변경을 지금 형식과 자유 형식으로 돌려 비교한 뒤)
- 권한을 푼 채로 안 풀 것 넷을 실제로 막는 방법(앱 도구를 끄는 구체적인 방법 포함)
- 쓰기를 열 위치의 정확한 목록(버릴 복사본 · 임시 폴더 밖에 더 필요한 곳)
- 한도가 얼마나 남았는지 미리 알 수 있는지와, 문서 리뷰에서 codex 를 빼는 기준
- 줄일 스크립트와 테스트

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 추론: Q6 의 답은 제약을 지우는 쪽이 방향이고, 버릴 복사본과 임시 폴더는 쓰기까지 열어 코드를 고치고 테스트하게 하라는 뜻으로 읽었다. 「좋아」 는 Q6 의 나머지와 Q7 의 추천을 받은 것으로 읽었다.
- 추론: herdr 세션은 지켜보기 · 방향 고치기 · 되묻기 · 자유로운 답을 낫게 하지만, 같은 계정이면 한도는 그대로이고 개인 설정이 섞이는 것도 따로 다뤄야 한다.
- 읽은 사실: codex 를 부르는 스크립트는 셋이다 — `plugins/quality-gates/scripts/run_codex_reviewer.sh` · `plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh` · `shared/docreview/scripts/run_docreview_codex_reviewer.sh`. 셋 다 `codex exec -` 를 `-s read-only` · `project_doc_max_bytes=0` · `--json` 으로 한 번 부르고, 문서 리뷰만 프로필에 따라 웹을 켠다.
- 읽은 사실: codex-cli 0.177.3 의 도움말에서 `-c` 는 Deprecated 다. `--output-schema` · `-o` · `--ephemeral` · `--ignore-user-config` · `--ignore-rules` · `exec resume` 이 있고 지금 스크립트는 쓰지 않는다.
- 읽은 사실: 이 컴퓨터의 2026년 11–12월 codex 세션 기록에서 코드 · 문서 리뷰 실행은 629번이다. 362번은 `usage_limit_exceeded` 로 결과 없이 끝났고, 265번은 JSON 답을 냈으며 JSON 이 깨진 답은 없었다. 2번은 다른 까닭으로 답이 없다.
- 읽은 사실: 명령을 실행한 286번 가운데 120번이 개인 codex 스킬 파일을 읽었다(대부분 superpowers 의 using-superpowers). 쓰기가 막힌 기록의 표본은 대부분 git · python 이 `/tmp` 에 캐시를 못 쓴 것이다. 권한 올리기를 요청한 실행은 없었다.
- 읽은 사실: `plugins/spec-distill/references/conductor-dispatch.md` 14행은 codex 를 있는 러너로만 부르고 새 길을 짓지 말라고 한다. `hc --skill` 은 codex 를 `--no-daemon` 으로 띄우라고 한다.
- 읽은 사실: `docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md` — 확인된 결함 60개 가운데 26개(43%)에 codex 가 끼어 있었다.
- 읽은 사실: `docs/archive/specs/2026-08-07-codex-usage-unification-design.md` 가 `codex exec review` 전환 · `--ignore-user-config` 를 기각했고 `--output-schema` 를 후속으로 넘겼다. 그때의 codex 판으로 잰 까닭이라 지금 다시 확인해야 한다.
- 확인 못 함: 답 형식이 지적의 질을 떨어뜨리는지(잰 적 없음). 읽기 전용 샌드박스가 ChatGPT 앱 도구(`codex_apps`)의 쓰기까지 막는지. 문서 리뷰에서 codex 가 얼마나 보태는지. codex 공식 문서가 지금 권하는 자동화 방식.
- 열린 것: codex 한도는 2026-12-27 12:38 에 풀린다고 나온다. 형식 비교는 그 뒤에 돌릴 수 있다.
~~~~

## audit §2 대기 줄

- 사용자 종료(@S13) — 포화 판정 전

## 반대 논거 기록 대기

#### ST1 — codex 리뷰를 herdr 세션으로 옮기는 방향
- dispatch 입력: goal = S1(원문)과 의도 맞추기 라운드 1 답 · 전제 P1–P4 · 제약 S2–S8
  - P1: herdr 세션으로 좁은 권한의 리뷰를 끝까지 돌리고 결과를 받을 수 있다(RC22, orchestrator 도출)
  - P2: 대화형 세션은 codex exec 보다 덜 억제한다 — 자유 답 · 지켜보기 · 이어 묻기(원문, orchestrator 도출)
  - P3: herdr 가 없으면 codex 를 빼도 된다(S6)
  - P4: 안 풀 것 넷을 세션 방식에서도 막을 수 있다(orchestrator 도출)
- builder 출력: `### 조사 13` 원문
- 게이트-전 확인: 전제 충돌 1건 확인 — P2 의 「자유 답」 은 RC31 · RC33(codex exec 로 나온 결과), 「이어 묻기」 는 `codex exec resume` 과 충돌. 레포 주장 10건 모두 확인. 웹 주장은 본체가 원문으로 다시 보지 않았다
- 사용자 선택: S9 — 보완. 버림: herdr 로 옮기면 억제가 풀린다는 근거 · done 을 리뷰 성공으로 읽기 · 이어 묻기를 필수 걸음으로 두기 · codex 가 hc send 로 끝을 알리기

## 위험 줄 대기

- 위험 — 숨은 가정: 비밀 파일 경로만 막으면 비밀이 막힌다 — 환경 변수는 경로 차단에 걸리지 않고, codex 는 이름에 KEY · TOKEN 이 든 변수도 기본으로 명령에 넘긴다고 문서에 있다(조사 9, 이 컴퓨터에서 재지 않음)
- 위험 — 숨은 가정: 명령줄 인터넷을 막으면 밖으로 나가는 길이 막힌다 — 웹 검색 · 앱 · MCP 는 그 차단 밖이다(조사 9 · RC26)
- 위험 — 실패 양식: 권한을 풀면 한 번에 쓰는 양이 늘어 한도로 돌지 못하는 리뷰가 더 많아진다(조사 9)
- 위험 — 실패 양식: herdr 의 done 을 리뷰 성공으로 읽거나, 시작 질문에 멈춘 세션을 끝없이 기다린다(RC23 · RC24 · RC29)
- 위험 — 실패 양식: 리뷰 대상 레포가 codex 설정 · 스킬로 지시를 심는다(RC28 · RC30)
- 위험 — 실패 양식: 디스크에서 읽은 값이 지적 글을 타고 PR 댓글로 나간다 — 게시 전 비밀 검사는 변경 밖에서 온 낯선 값을 알려진 꼴만 잡는다(조사 9)

### 조사 4 — orchestrator · R1 · 묶음 2
- 확인 RC1 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`-s read-only` — `codex sandbox -P :read-only -C <버릴 worktree> -- <탐침>`(codex-cli 0.177.3, macOS, 모델을 부르지 않음)로 쟀다: worktree · /tmp · $TMPDIR 쓰기가 모두 막히고, tempfile 을 쓰는 unittest 가 실패한다. git status · git diff 는 된다
- 확인 RC2 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`-s read-only` — 같은 탐침을 `-P :workspace` 로, 홈 아래의 버릴 레포 안 worktree 와 따로 뜬 clone 두 자리에서 쟀다: 그 폴더 · /tmp · $TMPDIR 쓰기와 tempfile unittest 가 되고, 원래 레포 폴더와 홈 폴더 쓰기 · 인터넷 접속은 막힌다. 그 폴더 자신의 git 커밋과 새 worktree 만들기도 막힌다(.git 보호). 하위 폴더에 새로 `git init` 한 레포의 커밋은 된다
- 확인 RC3 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`-s read-only` — 두 프로필 모두 `~/.ssh` 폴더 목록을 읽는다. `gh auth token` 은 두 프로필 모두 샌드박스 안에서 토큰을 찾지 못했다
- 확인 RC4 — 확인 — shared/codex/detect_codex.sh#`# 5. All checks pass` — 감지기는 끄기 스위치 · 재귀 · 설치 · 로그인만 보고 한도를 보지 않는다. `codex app-server` 의 `account/rateLimits/read` 는 모델을 부르지 않고 5시간 창 21% · 주간 창 100%(`ordinaryUsageAllowed: false`)와 풀리는 시각을 냈다
- 확인 RC5 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — `codex features list` 에 `apps` · `plugins` · `hooks` 가 stable · 켜짐으로 있고, `codex exec --help` 에 `--disable <FEATURE>` 가 있다. 러너는 이것을 넘기지 않는다. 끈 효과는 아직 재지 않았다

### 조사 1 — coverage-mapper · R1 · 묶음 1
~~~~
레포 근거는 이 worktree(`/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/codex-dispatch-check`)의 구현을 직접 읽은 것이고, `path` 는 이 루트 기준 상대경로다. 웹 근거는 WebFetch · WebSearch 가 낸 요약과 인용으로 읽었다. 이 세션에 Context7 도구가 없어 codex 문서를 그쪽으로 대조하지 못했다. codex 를 실제로 실행하지도 않았다.

```yaml
derived_dimensions:
  - name: "샌드박스 밖 통로 (앱 · MCP · 호스팅 웹 검색)"
    rationale: "공식 문서상 샌드박스와 권한 프로필은 모델이 돌리는 명령만 묶는다. 앱 · MCP · 웹 검색은 따로 끈다. 지금 러너 셋은 웹만 다루고 앱 · MCP 는 건드리지 않는다. 또 '디스크 읽기 풀기 + live 웹 검색 풀기' 를 함께 하면 검색어로 내용이 나갈 수 있어, 사용자가 남긴 '밖으로 보내기 금지' 와 부딪힌다. (EV3 EV4 EV5 RC1 RC4)"
  - name: "실행 사본의 격리 · 수명 · 공유 상태"
    rationale: "보통 모드의 project_dir 은 사용자의 실제 체크아웃이다. 일회용 트리는 범위 모드에만 있고 다른 리뷰어와 함께 쓴다. workspace-write 는 기본으로 $TMPDIR 과 /tmp 도 여는데, 거기에 이 실행의 리뷰 자료(RV)와 codex 자신의 출력 파일이 있다. 쓰기 위치는 폴더 목록 하나가 아니라 '무엇과 겹치지 않나' 의 문제다. (RC6 RC7 RC8 RC9 EV6 EV7)"
  - name: "사본 안에서 테스트가 실제로 돌 조건"
    rationale: "사용자가 쓰기를 열라고 한 목적은 '코드로 테스트도 해보자' 다. git worktree 사본에는 무시된 의존성 폴더(node_modules · venv 등)가 없고 명령 네트워크는 닫아 두기로 했다. .git 도 읽기 전용이다. 쓰기만 열면 권한은 풀렸는데 테스트는 못 도는 결과가 될 수 있다. (RC7 EV6)"
  - name: "한도 예산 — 실행 비용과 코드 리뷰 우선"
    rationale: "실패의 가장 큰 몫은 형식이나 권한이 아니라 한도다(기록상 629번 가운데 362번). 테스트 실행과 자유 조사는 한도를 더 쓴다. 문서 리뷰는 코드 리뷰보다 먼저 일어나므로, 미리 잔량을 읽지 않으면 '코드 리뷰 먼저' 를 지킬 길이 없다. (RC10 RC11 RC12 EV2)"
  - name: "결과를 받는 쪽의 계약 (추출기 · 재비판 · 라우팅)"
    rationale: "답 형식을 바꾸면 추출기 둘, 병합기, 실패 판정이 함께 움직인다. '실패는 통과가 아니다' 는 지금 meta.codex_failed 표식 하나에 걸려 있다. 자유 글로 가면 '지적 없음' 과 '못 읽음' 을 가르는 새 근거가 필요하다. (RC2 RC3 RC13)"
  - name: "바꾸는 동안의 락 이행"
    rationale: "-s read-only 를 글자로 요구하는 테스트, 러너 셋의 이름을 박은 테스트, '있는 러너로만' 을 고정한 테스트가 있다. herdr 나 app-server 로 바꾸면 'codex exec' 글자로 찾는 스캐너가 새 호출을 못 본다. 지울 것과 새 보장으로 바꿀 것을 갈라야 한다. (RC14 RC15 RC16 RC17)"
neglect_flag: true
neglected_dimensions:
  - "샌드박스 밖 통로 (앱 · MCP · 호스팅 웹 검색)"
  - "사본 안에서 테스트가 실제로 돌 조건"
  - "실행 사본의 격리 · 수명 · 공유 상태"
confidence: 0.8
```

neglect 를 켠 까닭: 원장은 아직 floor 다섯뿐이라 좁게 판 차원이 있는 것은 아니다. 열린 결정 여섯이 「부르는 방법 · 형식 · 권한」 에 몰려 있고, 위 세 차원은 어느 OQ 문장에도 드러나지 않는다.

**먼저 볼 것 (열린 결정을 바꿀 수 있는 것)**
1. **OQ3 · 서로 부딪히는 두 답.** 「웹 검색과 디스크 읽기를 푼다」 와 「밖으로 못 보낸다」 는 동시에 완전히는 성립하지 않는다. 명령 네트워크를 꺼도 호스팅 웹 검색은 막히지 않는다. 줄이는 후보는 `web_search="cached"`(외부 직접 접속 없음, codex 기본값)나 민감한 경로의 읽기 거부다. 어느 쪽이든 사용자가 푼 것을 일부 되돌리므로 사용자가 정할 일이다.
2. **OQ2 · 「형식이 모델을 억제한다」 는 가설은 최근 근거에서 약하다.** 2026년 논문 초록은 최근 비공개 모델 대부분에서 형식 손실이 거의 없다고 한다. 코드 리뷰를 잰 자료는 찾지 못했다. 지금 형식이 묶는 것도 마지막 메시지뿐이다.
3. **OQ4 · `-s workspace-write` 로 한 낱말만 바꾸면 안 된다.** 보통 모드에서는 원래 레포가 쓰기 대상이 되어 「안 풀 것 1」 을 바로 어긴다.
4. **OQ1 · herdr 는 권한과 한도를 풀어 주지 않는다.** 같은 계정이면 한도가 같고, 샌드박스 · 앱 설정은 어느 길이든 따로 정해야 한다(추론). app-server 는 잔량 조회 · 도중 방향 고치기 · 턴별 답 스키마 · 샌드박스 지정을 문서에 두고 있어 셋째 후보다. 다만 문서 자신은 자동화 · CI 에는 SDK 를 권한다.

```yaml
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "codex exec - \\"
    line: 251
    claim: "codex 를 `-s read-only` · `project_doc_max_bytes=0` · 웹 끔 · `--json` 으로 한 번 부른다. 앱 · MCP · 스킬을 끄는 인자는 없고 --output-schema · -o · --ephemeral · --ignore-user-config 도 쓰지 않는다. run_artifact_codex_reviewer.sh:151 도 같은 인자다."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC2
    path: "shared/codex/codex_jsonl.py"
    anchor: "extract_last_agent_message"
    line: 56
    claim: "마지막 agent_message 하나만 읽는다. 그래서 지금 형식 요구가 묶는 것은 마지막 답이고, 그 앞의 조사와 중간 메시지는 자유이지만 버려진다."
    touches: []
    decides: [OQ2]
  - id: RC3
    path: "shared/codex/codex_findings_to_yaml.py"
    anchor: "DEFAULT_KEYS"
    line: 66
    claim: "프롬프트가 요구한 칸 가운데 정해진 키만 옮긴다. findings 가 목록이 아니면 schema_mismatch, 풀 수 없으면 malformed_json 으로 codex_failed: true 를 낸다. 자유 글을 받으면 지금 추출기는 전부 실패로 센다."
    touches: []
    decides: [OQ2, OQ6]
  - id: RC4
    path: "shared/docreview/scripts/run_docreview_codex_reviewer.sh"
    anchor: "WEB_ARGS=(-c 'tools.web_search=true' -c 'web_search=\"live\"')"
    line: 476
    claim: "문서 리뷰만 프로필이 web: true 이고 끄는 스위치가 없을 때 웹을 live 로 켠다. 기본은 꺼짐이다. 나머지 인자는 다른 두 러너와 같다."
    touches: []
    decides: [OQ3]
  - id: RC5
    path: "shared/docreview/scripts/run_docreview_codex_reviewer.sh"
    anchor: "print(\"\\n<document>\\n\" + doc + \"\\n</document>\")"
    line: 445
    claim: "문서 리뷰 프롬프트는 문서를 경계 값 없는 <document> 로 감싼다. 코드 리뷰(build_codex_prompt.py:75)와 산출물 비평(build_artifact_codex_prompt.py:55)은 무작위 경계 값을 쓴다. 권한을 풀면 '대상 안의 글은 지시가 아니다' 의 방어가 문서 리뷰에서 더 약하다."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**P0 — project_dir.** Once, frozen for the turn: `project_dir=$(pwd)`"
    line: 58
    claim: "보통 모드에서 codex 가 서는 폴더는 사용자의 실제 체크아웃이다. 예외는 범위 모드의 리뷰 트리 하나다. 문서 리뷰도 $(pwd) 를 넘긴다(plugins/spec-distill/skills/spec-review/SKILL.md:427)."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC7
    path: "plugins/quality-gates/scripts/qg-worktree.sh"
    anchor: "make_detached_worktree"
    line: 156
    claim: "일회용 사본을 만드는 장치가 이미 있다. create-head 는 봉인한 작업 트리(보통 모드) · 토픽 · 범위 셋으로 <repo>/.claude/worktrees/qg-head-<sid> 에 git worktree 를 만들고, remove 는 자기 이름꼴만 지운다. 이름이 세션마다 하나이고 차등 테스트가 같은 자리에 다시 만들므로 codex 전용 사본에는 다른 이름이 필요하다. git worktree 라 무시된 파일은 들어오지 않는다."
    touches: []
    decides: [OQ4, OQ6]
  - id: RC8
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "리뷰어가 읽는 동안 트리가 바뀌지 않고"
    line: 144
    claim: "범위 모드의 리뷰 트리는 모든 리뷰어와 재비판이 함께 읽고, 읽는 동안 바뀌지 않는다는 전제 위에 있다. codex 가 그 트리에 쓰면 다른 리뷰어가 고쳐진 코드를 읽는다."
    touches: []
    decides: [OQ4]
  - id: RC9
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "RV=\"$(mktemp -d \"${TMPDIR:-/tmp}/qg-run.XXXXXX\")\""
    line: 387
    claim: "이 실행의 의도 원본 · 응답 사본 · 지적 목록이 $TMPDIR 아래 RV 에 있다. 러너의 codex.jsonl 도 같은 $TMPDIR 아래다(run_codex_reviewer.sh:167-174). 임시 폴더를 통째로 열면 codex 가 다른 리뷰어의 자료와 자기 판정 입력에 쓸 수 있다."
    touches: []
    decides: [OQ4, OQ3]
  - id: RC10
    path: "shared/codex/detect_codex.sh"
    anchor: "# 4. Auth check"
    line: 78
    claim: "감지기는 끔 스위치 · 재귀 · 설치 · 로그인만 본다. 한도는 보지 않아 소진된 계정에서도 codex_available: true 를 낸다. quality-gates CHANGELOG 2670-2676 행이 2026-08-22 실측으로 같은 사실을 적었다."
    touches: []
    decides: [OQ5]
  - id: RC11
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md"
    anchor: "codex 가 낀 결함은 26개(43%)다."
    line: 198
    claim: "정답 60개 가운데 26개에 codex 가 끼었고 20개는 혼자 냈다. 단서: 따로 보탠 네 범위에서 새로 보탠 결함 셋은 모두 #388 하나에서 나왔고, 네 범위의 지적 40건 가운데 39건을 막는 등급으로 냈다. codex 의 가치는 크지만 표본이 고르지 않다."
    touches: []
    decides: [OQ5, OQ2]
  - id: RC12
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md"
    anchor: "시작한 지 5분이 안 되어, 넷이 끝난 뒤 한도에 걸렸다"
    line: 201
    claim: "읽기 전용 · 웹 끔인 지금 방식(한 번에 1.2–3.1분)으로도 셋씩 함께 돌리니 5분 안에 한도에 걸렸고, 풀리는 때는 다섯 시간 뒤였다."
    touches: []
    decides: [OQ5]
  - id: RC13
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "#### codex 결과 판정 (러너가 돌고 난 뒤)"
    line: 651
    claim: "'실패는 통과가 아니다' 는 산출물 없음 · codex_failed: true · 표식 없음을 모두 실패로 읽는 이 절이 지킨다. 형식이나 부르는 길을 바꿔도 이 판정은 남아야 한다."
    touches: []
    decides: [OQ3, OQ2]
  - id: RC14
    path: "plugins/quality-gates/tests/test_sandbox_enforced.sh"
    anchor: "`-s read-only`는 Law 2 codex 격리의 유일한 기둥이다. 인자화·완화 금지."
    line: 13
    claim: "실행된 인자가 글자 그대로 read-only 인지 재고, 변수로 받는 것도 막는다. test_codex_invocation_contract.sh:121 도 같은 것을 다시 잰다. 쓰기를 열면 둘 다 새 보장(원래 레포 불변)으로 바꿔야 한다."
    touches: []
    decides: [OQ6, OQ3]
  - id: RC15
    path: "plugins/quality-gates/tests/lib/codex_observation.sh"
    anchor: "OBS_INVOKE="
    line: 18
    claim: "호출을 찾는 기준이 `codex exec` 글자다. shared/tests/test_codex_project_doc_off.sh 도 codex exec 꼴로 찾고 러너 셋의 이름을 양성 대조로 박았다. herdr 세션이나 app-server 로 바꾸면 새 호출은 스캔에 안 잡히고, 옛 이름을 요구하는 검사는 실패한다."
    touches: []
    decides: [OQ1, OQ6]
  - id: RC16
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "있는 codex 러너로만 부른다. 새 길을 짓지 않는다"
    line: 14
    claim: "지휘 문서가 codex 의 다른 길을 막는다. 이 표에서 쓰기 없는 리뷰어는 세션이 아니라 하위 agent 로 가고(12행), herdr 는 없으면 물러나는 선택 항목이다(17행)."
    touches: []
    decides: [OQ1]
  - id: RC17
    path: "plugins/spec-distill/tests/test_conductor_dispatch_reference.sh"
    anchor: "'있는 codex 러너로만'"
    line: 114
    claim: "위 문장을 테스트가 글자로 고정한다. herdr 길을 택하면 문서와 이 테스트를 함께 고쳐야 한다."
    touches: []
    decides: [OQ1, OQ6]
  - id: RC18
    path: "docs/archive/specs/2026-08-07-codex-usage-unification-design.md"
    anchor: "**R3 — `codex exec review` 로 전환.**"
    line: 840
    claim: "기각 까닭 셋: --base 와 직접 쓴 프롬프트를 함께 못 씀 · --output-schema 무시 · 웹 검색 강제 끔. R9(866행)의 --ignore-user-config 기각 까닭은 사용자의 추론 강도 · 웹 설정이 사라지는 것이다. 실측 판은 codex-cli 0.145.0(895행)이고, 재현 실험에 쓴 판은 0.177.3 이다(replay-results.md:347)."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC19
    path: "docs/archive/specs/2026-08-07-codex-usage-unification-design.md"
    anchor: "이관 항목: `--output-schema` + `-o` 도입(펜스 경로는 백스톱 유지)"
    line: 971
    claim: "출력 스키마는 기각된 것이 아니라 후속 설계로 넘겨졌다."
    touches: []
    decides: [OQ2]
  - id: RC20
    path: "shared/codex/runner_common.sh"
    anchor: "**지금 이 함수를 부르는 러너는 없다.**"
    line: 177
    claim: "codex_extract_or_fallback 은 부르는 곳이 없는 코드다. plugins · shared 검색에서도 정의 · 주석 · 변경 기록뿐이었다. 줄일 후보다."
    touches: []
    decides: [OQ6]
  - id: RC21
    path: "plugins/quality-gates/scripts/extract_codex_artifact_yaml.py"
    anchor: "def extract_text(stream):"
    line: 34
    claim: "산출물 비평은 YAML 답 형식과 자기 추출기를 따로 쓴다. 코드 · 문서 리뷰는 JSON 과 공유 추출기를 쓴다. 답 형식을 하나로 모으면 줄일 수 있는 중복이다. 단 병합기가 평면 실패 꼴에 기대므로(runner_common.sh:18-28) 받는 쪽도 함께 바꿔야 한다."
    touches: []
    decides: [OQ6, OQ2]
  - id: RC22
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "_degrade_if_empty"
    line: 148
    claim: "289줄 가운데 codex 를 부르는 것은 251-261행이고, 나머지 대부분은 지난 결과 재사용 막기 · 실패 기록 · 의도 출처 · 긴 이력 주석이다. 이름에 codex 가 든 테스트 파일은 26개, 빈 줄을 뺀 4,722줄이다. 줄일 여지는 주로 여기와 셋에 되풀이된 뼈대에 있다."
    touches: []
    decides: [OQ6]
  - id: RC23
    path: "plugins/quality-gates/scripts/build_codex_prompt.py"
    anchor: "in a read-only sandbox."
    line: 55
    claim: "프롬프트 셋 모두 '읽기 전용 샌드박스에 있고 파일을 고치지 마라' 고 말한다(build_artifact_codex_prompt.py:36-37, run_docreview_codex_reviewer.sh:431). 권한만 풀고 이 문장을 두면 모델은 계속 테스트를 돌리지 않을 수 있다."
    touches: []
    decides: [OQ3, OQ2]

evidence:
  - url: "https://learn.chatgpt.com/docs/non-interactive-mode.md"
    supports: both
    claim: "codex exec 는 지금도 공식 비대화형 방식이고 기본이 읽기 전용이다. 편집이 필요하면 --sandbox workspace-write 를 쓴다. --output-schema 는 마지막 답을, -o 는 마지막 메시지 저장을 맡는다. 'exec 자체가 옛날 방식' 이라는 근거는 없고, 옛 것은 우리가 쓰는 옵션 조합이다. (EV1)"
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/app-server.md"
    supports: alternative
    claim: "account/rateLimits/read 가 usedPercent 와 resetsAt 을 준다. 한도 잔량을 미리 읽는 공식 길이 있다. turn/steer 로 도는 중에 글을 더하고 turn/start 에서 답 스키마와 샌드박스를 정한다. 문서는 제품에 깊이 넣을 때 쓰라 하고 자동화 · CI 에는 SDK 를 권한다. (EV2)"
    touches: []
    decides: [OQ1, OQ5]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/permissions.md"
    supports: both
    claim: "앱 · MCP · 호스팅 웹 검색은 권한 프로필이 다루지 않고 각자 설정을 쓴다. 프로필은 경로별 읽기 거부를 지원하지만 베타이고 sandbox_mode 와 섞어 쓸 수 없다. (EV3)"
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/agent-approvals-security.md"
    supports: both
    claim: "샌드박스는 모델이 만든 명령을 묶고, 네트워크 프록시는 웹 검색 · 앱 호출 · MCP 연결을 거르지 않는다. 웹 결과는 신뢰하지 말라 하고, cached 모드가 주입 노출을 줄인다고 한다. 기록의 '읽기 전용이 앱 쓰기까지 막나' 에는 막는다고 볼 근거가 없다는 쪽이다. 실제로 확인하지는 않았다. (EV4)"
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://learn.chatgpt.com/docs/config-file/config-reference.md"
    supports: alternative
    claim: "앱을 끄는 공식 키가 있다: features.apps(기본 켜짐)와 apps._default.enabled. destructive_enabled · open_world_enabled 로 일부만 막을 수도 있다. web_search 기본값은 cached 이고 외부 웹에 직접 접속하지 않는다. (EV5)"
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/agent-approvals-security.md"
    supports: alternative
    claim: "workspace-write 는 명령 네트워크가 기본으로 꺼져 있고, 쓰기 폴더 안의 .git 은 파일이든 폴더든 읽기 전용이다. 사본에서 파일 편집은 되지만 git add · commit 은 막힐 것으로 본다(뒤 문장은 추론). (EV6)"
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-reference.md"
    supports: alternative
    claim: "workspace-write 의 쓰기 위치에서 $TMPDIR 과 /tmp 를 빼는 키(exclude_tmpdir_env_var · exclude_slash_tmp)와 폴더를 더하는 writable_roots 가 있다. 사본과 실행 전용 임시 폴더만 여는 구성이 가능하다. (EV7)"
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/developer-commands?surface=cli"
    supports: current
    claim: "codex exec 의 -c/--config 를 폐기 예정이라 적지 않았다. 의도 기록의 '도움말에서 -c 는 Deprecated' 와 어긋나니 도움말의 그 줄이 정확히 어느 옵션인지 다시 봐야 한다. 페이지 일부는 읽지 못했다. review 의 --base 는 직접 쓴 프롬프트와 여전히 함께 못 쓴다. (EV8)"
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://arxiv.org/abs/2604.03616"
    supports: both
    claim: "형식 지시가 추론을 떨어뜨리는 손실은 주로 공개 가중치 모델에서 나왔고, 최근 비공개 모델은 'little to no format tax' 라고 한다. 먼저 자유롭게 쓰고 나중에 형식으로 옮기면 손실이 대부분 회복된다. 과제는 수학 · 과학 · 논리 · 글쓰기이고 초록에 코드 리뷰는 없다. 초록만 읽었다. (EV9)"
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://arxiv.org/abs/2408.02442"
    supports: alternative
    claim: "엄격한 형식일수록 추론 성능이 더 떨어진다는 2024년 연구다. 위 2026년 연구가 최근 비공개 모델에는 잘 맞지 않는다고 본다. (EV10)"
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://cookbook.openai.com/examples/gpt-5-codex_prompting_guide"
    supports: alternative
    claim: "2025-09 codex 모델용 안내는 최소 프롬프트에서 시작해 꼭 필요한 지시만 더하라고 한다. 조사 방법 지시를 줄이는 쪽의 근거지만 옛 모델 기준이고, 검색 요약으로만 읽었다. (EV11)"
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
```

**reverify 항목별 결과**
- **레포로 맞음을 확인**
  - 러너 셋과 그 인자: RC1 · RC4
  - conductor-dispatch 14행: RC16
  - 60개 가운데 26개: RC11
  - 보관 설계의 기각과 이관: RC18 · RC19
- **답이 나온 것**
  - 한도를 미리 알 수 있나: 문서상 된다(EV2). 이 계정에서 실제로 읽히는지는 안 봤다.
  - 앱 도구를 끄는 방법: `features.apps` · `apps._default.enabled`(EV5). `codex exec` 에서 정말 사라지는지는 실행해 봐야 한다.
  - 공식 자동화 방식: `codex exec` 와 SDK(EV1 · EV2).
- **어긋남**: `-c` 가 Deprecated 라는 메모(EV8).
- **레포로 확인할 수 없어 주장을 내지 않은 것**
  - 629 · 362 · 286 · 120 이라는 세션 기록 수
  - `hc --skill` 의 `--no-daemon`
  - 12-27 12:38 에 한도가 풀린다는 시각
  - 문서 리뷰에서 codex 가 보태는 몫(replay-results 는 코드 리뷰만 쟀다)
- **아직 모름**
  - 0.177.3 에서 `review` 가 `--output-schema` 를 여전히 무시하는지
  - `project_doc_max_bytes=0` 이 사용자 쪽 AGENTS.md 까지 끄는지
  - 사용자 설정의 MCP 서버가 리뷰 실행에 함께 뜨는지

관련 파일 (절대경로)
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/codex-dispatch-check/plugins/quality-gates/scripts/run_codex_reviewer.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/codex-dispatch-check/plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/codex-dispatch-check/shared/docreview/scripts/run_docreview_codex_reviewer.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/codex-dispatch-check/plugins/quality-gates/scripts/qg-worktree.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/codex-dispatch-check/shared/codex/detect_codex.sh
- /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/codex-dispatch-check/plugins/quality-gates/tests/test_sandbox_enforced.sh

Sources:
- [Non-interactive mode](https://learn.chatgpt.com/docs/non-interactive-mode.md)
- [Codex App Server](https://learn.chatgpt.com/docs/app-server.md)
- [Permissions](https://learn.chatgpt.com/docs/permissions.md)
- [Agent approvals & security](https://learn.chatgpt.com/docs/agent-approvals-security.md)
- [Configuration Reference](https://learn.chatgpt.com/docs/config-file/config-reference.md)
- [Developer commands](https://learn.chatgpt.com/docs/developer-commands?surface=cli)
- [The Format Tax](https://arxiv.org/abs/2604.03616)
- [Let Me Speak Freely?](https://arxiv.org/abs/2408.02442)
- [GPT-5-Codex Prompting Guide](https://cookbook.openai.com/examples/gpt-5-codex_prompting_guide)
~~~~

### 조사 5 — orchestrator · R1 · 묶음 3
- 확인 RC6 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`**P0 — project_dir.**` — 보통 모드의 codex 는 사용자의 실제 체크아웃에 서고, 예외는 범위 모드의 리뷰 트리 하나다(조사 1 의 RC6)
- 확인 RC7 — 확인 — plugins/quality-gates/scripts/qg-worktree.sh#`make_detached_worktree` — 일회용 worktree 를 `<레포>/.claude/worktrees/qg-<이름>-<세션>` 에 만들고 같은 이름이면 지우고 다시 만든다. codex 전용 사본에는 다른 이름이 필요하다(조사 1 의 RC7)
- 확인 RC8 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`리뷰어가 읽는 동안 트리가 바뀌지 않고` — 범위 모드의 리뷰 트리는 모든 리뷰어가 함께 읽는다(조사 1 의 RC8)
- 확인 RC9 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`RV="$(mktemp -d "${TMPDIR:-/tmp}/qg-run.XXXXXX")"` — 다른 리뷰어의 자료가 $TMPDIR 아래에 있어, 임시 폴더를 통째로 열면 codex 가 그것도 쓸 수 있다(조사 1 의 RC9)
- 확인 RC10 — 확인 — shared/codex/codex_jsonl.py#`extract_last_agent_message` — 마지막 답 하나만 읽고 앞의 중간 글은 버린다(조사 1 의 RC2)
- 확인 RC11 — 확인 — shared/codex/codex_findings_to_yaml.py#`parse_fenced_json` — 펜스 JSON 이나 통째 JSON 만 푼다. 자유 글은 이 추출기로 읽을 수 없다(조사 1 의 RC3)
- 확인 RC12 — 확인 — shared/docreview/scripts/run_docreview_codex_reviewer.sh#`print("\n<document>\n" + doc + "\n</document>")` — 문서 리뷰는 경계 값 없는 태그로 문서를 감싸고, 코드 리뷰는 경계 값을 쓴다(조사 1 의 RC5)
- 확인 RC13 — 확인 — plugins/quality-gates/scripts/build_codex_prompt.py#`in a read-only sandbox.` — 프롬프트가 읽기 전용이라 파일을 고치지 말라고 한다. 문서 리뷰 프롬프트도 같다. 권한만 풀면 이 문장이 남는다(조사 1 의 RC23)
- 확인 RC14 — 확인 — plugins/quality-gates/tests/test_sandbox_enforced.sh#`인자화·완화 금지` — 테스트가 read-only 를 글자로 요구한다(조사 1 의 RC14)
- 확인 RC15 — 확인 — plugins/quality-gates/tests/lib/codex_observation.sh#`OBS_INVOKE=` — 호출 찾기가 `codex exec` 글자에 걸려 있어 다른 연결 방식은 보지 못한다(조사 1 의 RC15)
- 확인 RC16 — 확인 — plugins/spec-distill/tests/test_conductor_dispatch_reference.sh#`'있는 codex 러너로만'` — 지휘 문서의 그 문장을 테스트가 고정한다(조사 1 의 RC16 · RC17)
- 확인 RC17 — 확인 — shared/codex/runner_common.sh#`**지금 이 함수를 부르는 러너는 없다.**` — plugins · shared 의 `git grep` 에서도 부르는 곳이 없다(조사 1 의 RC20)
- 확인 RC18 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — 이 컴퓨터의 `codex exec --help` 는 `-c, --config` 를 Deprecated 라 적고 전용 플래그나 config.toml 을 권한다. 조사 1 의 웹 근거(EV8, 불확실)가 어긋난다고 한 자리이고, 설치된 판의 도움말이 맞다

### 조사 2 — open-researcher · R1 · 묶음 1
~~~~
조사 방법과 한계
- 확인일은 모두 2026-12-24 다. 웹은 WebFetch(작은 모델이 페이지를 읽고 요약)와 WebSearch 로 읽었다. 짧은 원문 인용은 그 요약을 거친 것이라, 결정에 바로 쓸 문장은 본체가 다시 열어 확인하는 편이 좋다.
- codex 를 직접 실행하지 않았다. 0.177.3 의 동작은 `rust-v0.177.3` 태그 소스를 읽은 결과다.
- 판: 「이 컴퓨터 0.177.3」은 주문에서 받은 값이고 내가 재지 않았다. 레포는 codex 판을 고정하지도 검사하지도 않는다(RC5). upstream 안정판은 0.180.0(2026-12-23), 시험판은 0.181.0-alpha.15(2026-12-24)다.

먼저 볼 것
1. `codex mcp-server` 는 0.154.0(9월 9일)에서 없어졌다. 0.177.3 에도 없다.
2. app-server 는 실험 딱지인데, 그 위에서 도는 Python SDK 는 안정판이라고 적혀 있다. 공식 문서끼리 어긋나므로 둘 다 실었다.
3. `codex exec review` 는 0.177.3 에서도 `--base` 와 사용자 지시를 함께 받지 못한다. `--output-schema` 는 이제 조용히 무시되지 않고 오류로 거부된다.
4. `--output-schema` 는 최종 답만이 아니라 도중 메시지에도 걸린다. 유지자가 고치지 않기로 하고 닫았고, 마지막 답은 `-o` 로 읽으라고 권한다.
5. 한도를 실행 전에 읽는 길은 app-server 의 `account/rateLimits/read` 다. 비대화형 CLI 명령은 찾지 못했다. 로컬 리뷰는 일반 한도를 쓴다.
6. 공식 플러그인 codex-plugin-cc 는 마지막 푸시가 2026-07-08 이고, 브로커 프로세스 누수 이슈가 여럿 열려 있다.

방법 비교(근거는 아래 evidence)

| 방법 | 안정 단계 | 이어 묻기 | 도는 중 방향 고치기 | 구조화된 최종 답 | 권한 설정 |
|---|---|---|---|---|---|
| `codex exec` | Stable | `exec resume` | 문서에서 못 찾음 | `--output-schema` + `-o` | `--sandbox`, `-c` |
| `codex exec review` | `codex review` 는 Stable | 확인 못 함 | 확인 못 함 | 스키마 거부, 글로 나옴 | 리뷰 하위 세션은 승인 없음 · 웹 꺼짐으로 고정 |
| TypeScript SDK | 딱지 못 찾음 | `resumeThread()` | README 에 없음 | `outputSchema` | README 에서 확인 못 함 |
| Python SDK | 문서상 stable | `thread_resume` | `steer()` / `interrupt()` | `output_schema` | 프리셋 셋 |
| app-server | Experimental | `thread/resume` | `turn/steer` / `turn/interrupt` | `turn/start` 의 `outputSchema` | `sandbox` 또는 권한 프로필(실험) |
| mcp-server | 없어짐 | - | - | - | - |
| GitHub `@codex review` | 딱지 못 찾음 | 확인 못 함 | 확인 못 함 | PR 리뷰 댓글, P0 · P1 만 | 저장소 설정 |

기성품 비교(「Claude Code 에서 Codex 부르기」)

| 후보 | 공식 | 쓰임(GitHub 별) | 유지 | 한계 | 무엇을 실행하나 · 보안 | 라이선스 |
|---|---|---|---|---|---|---|
| openai/codex-plugin-cc | 예 | 36,150 · 포크 2,508 | 마지막 푸시 2026-07-08, v1.0.6, 열린 이슈+PR 568 | 안정 딱지 못 찾음. 브로커 누수 · 멈춤 이슈 | 로컬 `codex` 의 app-server. 공개 보안 권고 0건, 이슈 #75 는 열림 | Apache-2.0 |
| openai/codex-action | 예(GitHub Actions 용) | 1,344 | 마지막 푸시 2026-12-18 | 로컬 Claude Code 용이 아님 | CI 에서 codex 실행 | Apache-2.0 |
| skills-directory/skill-codex | 아니오 | 1,492 | 마지막 푸시 2026-10-21 | 모델 이름을 스킬이 정함 | `codex exec`, 기본 read-only, stderr 버림 | MIT |
| BeehiveInnovations/pal-mcp-server | 아니오 | 11,935 | 마지막 푸시 2026-11-23 | codex 를 부르는 방식은 확인 못 함 | 확인 못 함 | GitHub 표시 「Other」 — 원문 확인 필요 |
| tggagne/codex-plugin-cc (포크) | 아니오 | 확인 못 함 | 2026-12-17 이슈 댓글로 소개됨 | `/codex:transfer` 뺌 | 실행마다 `codex exec` 하나 | 확인 못 함 |

라이선스 의무: Apache-2.0 과 MIT 는 옮겨 쓸 때 저작권 · 라이선스 글을 남겨야 하고, Apache-2.0 은 바꾼 파일 표시도 요구한다. 이는 일반 지식이고 이번에 원문으로 확인하지 않았다.

옛 기각 사유(R3 · R6) 대조

| 옛 사유(0.145.0 기준) | 지금(0.177.3) |
|---|---|
| R3(a) `--base` 와 지시가 함께 안 됨 | 그대로 맞다. 요청 이슈 #22145 도 열려 있다 |
| R3(b) `--output-schema` 가 조용히 무시됨 | 바뀌었다. 이제 오류로 거부한다. review 로 스키마 답을 못 받는 결과는 같다 |
| R3(c) 웹 검색이 꺼짐 | 그대로 맞다. 다만 이 레포 코드 리뷰 러너도 웹을 끈다(RC1) |
| R3 구조화 결과가 `--json` 에서 버려짐 | `--json` 에 리뷰 전용 항목은 여전히 없다 |
| R3 쿡북도 `git diff` 를 손수 만든다 | 그대로 맞다. 그 글은 지금 보관(archived) 상태다 |
| R6 적용된 모델 · 강도를 exec 로 알 수 없음 | `--json` 이벤트에는 여전히 없다. app-server `thread/start` 응답에는 있다 |
| R6 rollout 형식이 불안정 | 훅 문서도 기록 형식은 안정된 인터페이스가 아니라고 적는다 |

```yaml
evidence:
  # --- 1. 부르는 방법 ---
  - url: "https://learn.chatgpt.com/docs/non-interactive-mode"
    supports: current
    claim: "codex exec 는 스크립트 · CI 용 공식 방법이다. 기본 샌드박스는 read-only 이고, `-` 는 프롬프트를 stdin 으로 받는다. `--output-schema` 와 `-o` 를 짝지어 쓰는 예가 있다. `codex exec resume <SESSION_ID>`(또는 `--last`)는 앞 세션의 작업 폴더 · 샌드박스 권한을 물려받고, resume 앞에 둔 `--sandbox` · `-C` 로 덮을 수 있다. `--full-auto` 는 더 지원하지 않는다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3 (주문이 준 값)", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/developer-commands"
    supports: both
    claim: "명령 성숙도 표: codex exec 와 codex review 는 Stable, codex app-server 와 codex remote-control 은 Experimental, codex queue 는 Stable. codex review 의 --uncommitted · --base · --commit · 사용자 PROMPT 는 서로 함께 쓸 수 없다고 적혀 있다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/exec/src/cli.rs"
    supports: current
    claim: "0.177.3 의 ReviewArgs 에서 base 는 conflicts_with_all = [uncommitted, commit, prompt] 다. codex exec review 는 기준 브랜치와 사용자 지시를 함께 받지 않는다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0 (같은 파일은 확인하지 않음)"}
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/22145"
    supports: current
    claim: "기준 브랜치 리뷰에 지시를 덧붙이게 해 달라는 요청은 2026-05-11 부터 열려 있고 유지자의 실질 답이 없다. 0.164.0 에서도 재현 보고가 있다(2026-11-08)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/exec/src/lib.rs"
    supports: current
    claim: "0.177.3 은 `--output-schema is not supported with codex exec review` 오류로 거부한다. 일반 exec 와 resume 은 스키마를 받는다. exec 는 안에서 app-server 를 같은 프로세스에 띄워 돈다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://github.com/openai/codex/pull/65650"
    supports: current
    claim: "exec review 에서 --output-schema 를 거부하는 변경은 2026-12-04 에 합쳐졌다. 오류 글은 `codex exec --output-schema` 에 리뷰 프롬프트를 주라고 안내한다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/core/src/tasks/review.rs"
    supports: current
    claim: "내장 리뷰 하위 세션은 웹 검색 Disabled · 승인 Never 로 고정되고, 최종 답 스키마는 None 이다. 모델 글을 JSON 으로 읽다가 실패하면 글 전체를 overall_explanation 에 넣는다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/52949"
    supports: current
    claim: "유지자가 2026-10-11 에 내장 `/review` 명령을 가까운 시일에 없앨 가능성이 크고 더 투자하지 않는다고 적었다. TUI 에 실리는 스킬로 바꿀 수 있다고 한다. 이 말이 `codex exec review` · app-server `review/start` 까지 뜻하는지는 적혀 있지 않다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/app-server"
    supports: alternative
    claim: "app-server 는 제품 안의 깊은 연동용이고, 작업 자동화 · CI 에는 Codex SDK 를 쓰라고 적는다. turn/steer 는 도는 턴에 입력을 덧붙이고(expectedTurnId 가 맞아야 함, outputSchema 등은 못 바꿈), turn/interrupt 는 멈추며, thread/resume 은 이어 묻는다. turn/start 의 outputSchema 는 그 턴에만 걸린다. WebSocket 전송은 실험 · 미지원이다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/app-server-protocol/src/protocol/v2/review.rs"
    supports: alternative
    claim: "review/start 의 대상은 uncommittedChanges · baseBranch · commit · custom(자유 지시) 중 하나다. baseBranch 에는 지시를 넣는 칸이 없다. delivery 는 inline 하나뿐이다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/mcp-server"
    supports: alternative
    claim: "codex mcp-server 명령과 codex-mcp-server 바이너리는 없어졌다. 옮겨 갈 곳은 app-server 인데 같은 쪽에서 `The app-server command is experimental and isn't supported for production workloads` 라고 적는다. 외부 MCP 서버를 붙이는 `codex mcp` 는 그대로다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex/releases/tag/rust-v0.154.0"
    supports: alternative
    claim: "mcp-server 진입점은 0.154.0(9월 9일)에서 없어졌다. 0.177.3 의 하위 명령 목록에도 없다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/codex-sdk"
    supports: alternative
    claim: "SDK 는 TypeScript(Node 18+)와 Python(3.10+) 둘이다. Python SDK 는 로컬 app-server 를 JSON-RPC 로 부리고 `available as a stable release` 라고 적혀 있다. 샌드박스 프리셋은 read_only · workspace_write · full_access 다. 「app-server 는 실험」이라는 다른 공식 쪽과 단계 표시가 어긋난다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/sdk/python/docs/api-reference.md"
    supports: alternative
    claim: "Python SDK 의 턴 핸들은 steer() · interrupt() 를, run()/turn() 은 output_schema 를 받는다. 공개판은 맞는 codex 실행 파일을 함께 설치하고, codex_bin 으로 바꾸면 호환은 쓰는 쪽 책임이다. 새 스레드의 기본 승인은 auto_review 다. 리뷰와 한도 조회 메서드는 이 문서에 없다."
    touches: []
    decides: [OQ1, OQ2, OQ5]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "레포는 SDK 를 쓰지 않음", latest: "확인하지 않음"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/sdk/typescript/README.md"
    supports: alternative
    claim: "TypeScript SDK 는 codex CLI 를 감싼다. 턴마다 outputSchema 를 받고 resumeThread() 로 잇는다. README 에 도는 중 방향 고치기는 나오지 않는다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/permissions"
    supports: both
    claim: "권한 프로필(베타)은 폴더별 read/write/deny 와 네트워크 도메인을 정한다. 옛 sandbox 설정과 섞이지 않아서 `--sandbox` 를 넘기거나 sandbox_mode 가 있으면 옛 설정이 쓰인다. 도메인 규칙은 features.network_proxy = true 일 때만 집행된다. codex exec 에서 쓰는 법은 이 쪽에 없다."
    touches: []
    decides: [OQ1, OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/agent-approvals-security"
    supports: both
    claim: "명령의 네트워크는 기본으로 꺼져 있고 workspace-write 에서도 설정으로 켜야 열린다. 웹 검색 기본은 캐시 결과다. workspace-write 에서 .git · .agents · .codex · .aws 는 읽기 전용으로 남는다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/third-party/github"
    supports: alternative
    claim: "원격 리뷰는 PR 댓글 `@codex review` 와 자동 리뷰다. 댓글에 한 번짜리 초점을 덧붙일 수 있다. GitHub 에는 P0 · P1 만 올린다. 저장소 규칙은 AGENTS.md 의 `## Code Review Rules` 로 준다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex/releases/latest"
    supports: both
    claim: "최신 안정판은 0.180.0(12월 23일)이다. codex exec 와 codex review 에 --effort 가 생겼고, exec 에 --web-search · --verbosity · --service-tier · --approvals-reviewer 등이 더해졌다. 0.177.3(2026-12-11 공개)에는 이 플래그가 없다고 볼 수 있으나 직접 실행해 확인하지는 않았다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/app-server-protocol/src/protocol/v2/thread.rs"
    supports: alternative
    claim: "app-server 의 thread/start 응답은 model · reasoning_effort · sandbox 를 돌려준다(R6 대조). 이름 붙은 권한 프로필을 고르는 permissions 칸은 실험이고 sandbox 와 함께 쓸 수 없다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed

  # --- 답 형식 ---
  - url: "https://github.com/openai/codex/issues/19816"
    supports: both
    claim: "--output-schema 는 도구를 부르기 전의 도중 메시지에도 걸린다. 유지자는 Responses API 가 생성되는 모든 글에 스키마를 적용하기 때문이라고 답하고 2026-11-29 에 not planned 로 닫았다. 권한 방법은 정상 종료 뒤 --output-last-message 파일을 읽는 것이다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/exec/src/exec_events.rs"
    supports: current
    claim: "exec --json 의 이벤트에는 사용 한도 · 모델 · 추론 강도 칸이 없다. turn.completed 에는 토큰 수만, turn.failed 에는 error.message 만 있다. 리뷰 전용 항목도 없다. agent_message 에는 모델이 알려 줄 때만 채워지는 phase 칸이 있다."
    touches: []
    decides: [OQ1, OQ2, OQ5]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/69220"
    supports: alternative
    claim: "exec resume 에 --output-schema 를 새로 붙이면 프롬프트 캐시를 다시 쓰지 못한다는 열린 이슈가 있다. 검색 요약으로만 보았고 이슈 본문은 열지 않았다."
    touches: []
    decides: [OQ2]
    source_kind: secondary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://developers.openai.com/cookbook/examples/codex/build_code_review_with_codex_sdk"
    supports: both
    claim: "OpenAI 쿡북의 코드 리뷰 예는 CI 가 git diff 를 프롬프트 파일에 붙이고 `codex exec --output-schema … --output-last-message … --sandbox read-only -` 로 부른다. 스키마를 쓰는 까닭은 줄 위치에 댓글을 달려면 파싱할 답이 필요해서다. 2025-10-21 글이고 지금은 보관 상태다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://developers.openai.com/api/docs/guides/structured-outputs"
    supports: alternative
    claim: "Structured Outputs 는 모양을 지키게 하지만 업무 규칙은 쓰는 쪽이 검사해야 한다. 거부와 길이 초과 때는 스키마에 안 맞거나 잘린 답이 올 수 있다. 읽은 범위에는 형식 강제가 답의 질에 주는 영향에 대한 말이 없다(쪽 뒷부분은 읽지 못함)."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

  # --- 2. 기성품 ---
  - url: "https://api.github.com/repos/openai/codex-plugin-cc"
    supports: alternative
    claim: "openai/codex-plugin-cc: 별 36,150 · 포크 2,508 · 열린 이슈와 PR 합 568 · 마지막 푸시 2026-07-08 · 보관 아님 · Apache-2.0. 최신 판은 v1.0.6 이다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "레포는 쓰지 않음", latest: "1.0.6"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex-plugin-cc/HEAD/README.md"
    supports: alternative
    claim: "이 컴퓨터의 codex 와 그 설정 · 로그인을 그대로 써서 app-server 를 감싼다. /codex:review(읽기 전용, --base) · /codex:adversarial-review(초점 글을 받음) · /codex:rescue(맡기기, --resume) · status/result/cancel 이 있다. 선택 기능인 리뷰 게이트는 Claude/Codex 가 오래 맞물려 돌며 한도를 빨리 쓸 수 있다고 경고한다."
    touches: []
    decides: [OQ1, OQ5]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/plugins/codex/scripts/codex-companion.mjs"
    supports: alternative
    claim: "공식 플러그인도 내장 리뷰에는 초점 글을 받지 않고, 지시가 있는 리뷰는 자기 프롬프트 + 읽기 전용 샌드박스 + outputSchema 로 일반 턴을 돌린다. 같은 저장소 codex.mjs 의 스레드 기본값은 approvalPolicy never · sandbox read-only · ephemeral true 다. 한도를 읽는 코드는 읽은 파일에서 보이지 않았다."
    touches: []
    decides: [OQ1, OQ2, OQ5]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex-plugin-cc/main/plugins/codex/prompts/adversarial-review.md"
    supports: alternative
    claim: "공식 플러그인의 지시 있는 리뷰 프롬프트는 역할 · 방법 · 지적의 문턱(중요한 것만) · 근거 · 출력 약속(스키마에 맞는 JSON 만)을 나눠 적는다. 여러 약한 지적보다 강한 지적 하나를 택하라고 한다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex-plugin-cc/issues?q=is%3Aissue+is%3Aopen+sort%3Areactions-%2B1-desc"
    supports: alternative
    claim: "열린 이슈: 브로커가 스스로 끝나지 않아 프로세스 · 메모리가 샘(#543), 세션 하나가 끝나면 함께 쓰는 브로커가 죽는데 작업은 종료 코드 0(#540), 정리 실패(#380), 리뷰가 멈춤(#237), 새 모델 미지원(#468 · #485). 쓰는 사람의 보고이고 재현하지 않았다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex-plugin-cc/issues/75"
    supports: alternative
    claim: "플러그인으로 부른 Codex 는 Claude Code 의 프로젝트 권한(deny 규칙)을 모른다는 보고가 열려 있고 유지자 답이 없다. 따로 도는 프로세스라서 그렇다는 설명이며, 그 설명대로면 codex exec 를 직접 부를 때도 같을 수 있다(이 뒷부분은 내 추론)."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://github.com/openai/codex-plugin-cc/security/advisories"
    supports: alternative
    claim: "공개된 보안 권고는 없다. v1.0.6 의 유일한 변경은 git 명령의 셸 확장을 없앤 것이다(릴리스 쪽 #447)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex-plugin-cc/issues/368"
    supports: alternative
    claim: "유지가 뜸하다는 이슈에 유지자 답이 없다. 포크 tggagne/codex-plugin-cc 는 브로커 대신 실행마다 끝나는 codex exec 하나로 바꿨다고 소개한다(2026-12-17)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://api.github.com/repos/skills-directory/skill-codex"
    supports: alternative
    claim: "비공식 스킬 skill-codex: 별 1,492 · 마지막 푸시 2026-10-21 · MIT. README 에 따르면 codex exec 를 기본 read-only 로 부르고 stderr 를 버린다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://api.github.com/repos/BeehiveInnovations/pal-mcp-server"
    supports: alternative
    claim: "비공식 pal-mcp-server: 별 11,935 · 마지막 푸시 2026-11-23 · 라이선스는 GitHub 이 Other 로 표시. codex CLI 를 어떻게 부르는지는 이번에 확인하지 않았다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://api.github.com/repos/openai/codex-action"
    supports: alternative
    claim: "공식 GitHub Action openai/codex-action: 별 1,344 · 마지막 푸시 2026-12-18 · Apache-2.0. CI 용이고 Claude Code 연동은 아니다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

  # --- 3. 프롬프트 지침 ---
  - url: "https://developers.openai.com/api/docs/guides/latest-model"
    supports: both
    claim: "최신 모델 안내는 GPT-6.3 Astra 다. 형식 · 코딩 스타일 등에 대한 넓은 지시를 하나씩 빼며 같은 일로 견주라고 하고, 프로그램이 기대는 출력 형식은 남기라고 한다. 코드 리뷰 지시 방법은 다루지 않는다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6"
    supports: both
    claim: "GPT-5.6 계열 지침: 단계마다 정하지 말고 목적지를 적으라, 불필요한 절대 규칙을 피하라, 서로 어긋나는 규칙은 빠진 설명보다 더 불안정을 만든다. 시스템 프롬프트를 줄여 코딩 평가 점수가 약 10~15% 올랐다고 적고, 일마다 다르다고 덧붙인다. 코드 리뷰와 형식 강제의 질 영향은 직접 다루지 않는다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/prompts/templates/review/rubric.md"
    supports: alternative
    claim: "codex 가 내장 리뷰에 쓰는 지침은 정해진 스키마의 JSON 을 요구하면서 `Do not wrap the JSON in markdown fences or extra prose` 라고 적는다. 원저자가 고칠 만한 지적은 모두 내고, 없으면 빈 목록을 택하라고 한다. 우선순위는 P0~P3 이다. 레포의 「펜스 JSON 하나」 지시와 다르다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/prompting"
    supports: both
    claim: "Codex 프롬프트 안내: 자세한 단계보다 바라는 결과로 시작하고, 형식 · 맥락은 답이 달라질 때만 더하라. TUI 에서는 Enter 로 도는 중 방향을 고치고 Tab 으로 다음 차례에 넣는다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

  # --- 4. 사용 한도 ---
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/app-server-protocol/src/protocol/v2/account.rs"
    supports: alternative
    claim: "account/rateLimits/read 응답에는 창(primary · secondary)마다 used_percent · window_duration_mins · resets_at 이 있고, limit_id 별 묶음, rate_limit_reached_type, 크레딧, ordinary_usage_allowed(일반 사용이 허용되는지 백엔드가 준 값)가 있다. 주석은 ordinary_usage_allowed 가 null 이면 모르는 것이고 퍼센트나 재설정 시각으로 회복을 짐작하지 말라고 한다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/56370"
    supports: current
    claim: "비대화형으로 한도를 보는 안정된 방법을 달라는 요청이 2026-10-23 부터 열려 있고 유지자 답이 없다. 댓글은 `codex app-server --listen stdio://` 를 띄워 물을 수 있지만 답이 올 때까지 stdin 을 열어 두고, 시간 제한과 프로세스 정리를 부르는 쪽이 맡아야 한다고 한다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex/discussions/56932"
    supports: alternative
    claim: "stdio app-server 로 account/rateLimits/read 를 부르면 1초 안에 답이 왔다는 사용자 보고가 있다(Windows). 로그인 안 된 상태에서는 -32600 오류라고 한다. 검색 요약으로만 보았다."
    touches: []
    decides: [OQ5]
    source_kind: secondary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://learn.chatgpt.com/docs/pricing"
    supports: both
    claim: "따로 재는 Code Review 사용량은 Codex 가 GitHub 를 통해 리뷰할 때만 해당한다. `Reviews run locally or outside of GitHub count toward your general usage limits.` 남은 한도는 사용량 대시보드나 도는 CLI 의 /status 로 보라고 한다. Pro 는 지금 5시간 한도가 없고, Plus 등은 5시간 창에 주간 한도가 더해질 수 있다. API 키 사용은 구독 한도가 아니라 API 요금으로 센다."
    touches: []
    decides: [OQ1, OQ5]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

  # --- 5. TUI 를 다른 프로그램이 부릴 때 ---
  - url: "https://learn.chatgpt.com/docs/hooks"
    supports: alternative
    claim: "Stop 훅은 turn_id · stop_hook_active · last_assistant_message(마지막 답 글, 없으면 null)를 받는다. decision: block 은 이어서 돌게 한다. 관리 훅이 아니면 사람이 검토해 신뢰해야 돌고, 훅이 바뀌면 다시 신뢰할 때까지 건너뛴다. 기록 파일 형식은 안정된 인터페이스가 아니며, 도구 훅은 완전한 집행 경계가 아니라고 적는다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-advanced"
    supports: alternative
    claim: "notify 는 agent-turn-complete 하나에만 외부 프로그램을 부르고, thread-id · turn-id · cwd · input-messages · last-assistant-message 를 JSON 인자로 준다. 없어질 예정이라는 말은 이 쪽에 없다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/21160"
    supports: alternative
    claim: "한도에 걸려 멈추거나 hooks.json 을 도는 중에 고친 뒤 훅이 더 돌지 않는다는 이슈가 열려 있다. 2026-10-12 에는 codex exec 가 모델 용량 부족으로 끝났을 때 Stop 이 돌지 않았다는 보고가 더해졌다(0.162.0-alpha). Stop 만 기다리면 한도 · 오류로 끝난 턴을 놓칠 수 있다."
    touches: []
    decides: [OQ1, OQ5]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/53574"
    supports: alternative
    claim: "TUI 안의 /review 턴은 끝나도 Stop 훅이 돌지 않는다는 보고가 있다. 같은 문제의 #52949 는 not planned 로 닫혔다. Esc 로 끊은 턴에 Stop 이 없다는 이슈(#22858)도 있다. #53574 와 #22858 은 검색 요약으로 보았다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://github.com/openai/codex/issues/46210"
    supports: current
    claim: "codex exec 에서는 신뢰되지 않은 훅이 알림 없이 건너뛰어지고 --dangerously-bypass-hook-trust 가 있어야 돈다는 이슈가 열려 있다(0.153.4 ~ 0.179.0 보고). exec 에서 Stop 훅이 도는지는 이 이슈에 없다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/developer-commands"
    supports: alternative
    claim: "`codex queue --thread <UUID 또는 이름>` 은 있는 세션에 글 메시지를 줄 세워 넣는다(Stable). 화면에 글자를 치지 않고 다음 말을 넣는 공식 길이다. 도는 턴의 방향을 고치는 것이 아니라 다음 차례로 들어간다는 것은 내 해석이다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://herdr.dev/docs/agents/"
    supports: alternative
    claim: "herdr 는 Codex 상태를 훅이 아니라 화면을 읽어 안다. `herdr integration install codex` 는 서버 재시작 뒤 같은 세션을 되살리는 용도다. 모르는 물음 화면은 idle 로 읽힐 수 있다고 한다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://herdr.dev/docs/agent-automation/"
    supports: alternative
    claim: "herdr 의 wait 이 돌아온 것은 입력을 받을 수 있다는 뜻이지 일이 끝났다는 증거가 아니다. 결과는 `agent read` 로 화면 글을 읽고, 다 안 보이면 파일에 쓰게 해 그 파일을 읽으라고 한다. 파일로 받으려면 codex 가 쓸 수 있는 위치가 하나 필요하다(이 문장은 내 추론)."
    touches: []
    decides: [OQ1, OQ2, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

repo_claims:
  - id: RC1
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "codex exec - \\"
    line: 251
    claim: "코드 리뷰 러너는 주문의 설명대로 exec 한 번이다. 주문에 없던 설정으로 project_doc_max_bytes=0(AGENTS.md 읽기 끔)과 웹 검색 끔이 있다. 호출마다 새 세션이고 resume · --output-schema · -o 를 쓰지 않는다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC2
    path: "shared/docreview/scripts/run_docreview_codex_reviewer.sh"
    anchor: "WEB_ARGS=(-c 'tools.web_search=true' -c 'web_search=\"live\"')"
    line: 476
    claim: "문서 리뷰 러너도 `codex exec - -s read-only --json` 이지만 조건에 따라 웹 검색을 live 로 켠다. 그래서 웹이 꺼지는 내장 리뷰(R3(c))는 문서 리뷰 쪽에서는 여전히 걸리는 사유다."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC3
    path: "plugins/quality-gates/scripts/build_codex_prompt.py"
    anchor: "Output your findings in a fenced JSON code block:"
    line: 83
    claim: "코드 리뷰 프롬프트는 펜스 JSON 으로 답하고 닫는 펜스 뒤에는 글을 쓰지 말라고 지시한다."
    touches: []
    decides: [OQ2]
  - id: RC4
    path: "shared/codex/codex_findings_to_yaml.py"
    anchor: "def parse_fenced_json"
    line: 89
    claim: "마지막 agent_message 의 마지막 펜스 JSON 을 읽고, 없으면 글 전체를 JSON 으로 읽는다. 펜스 없는 순수 JSON 도 이미 받으므로 스키마 답도 이 길로 읽힌다. findings 를 못 찾으면 malformed_json 실패로 적고 글은 앞 200자만 남긴다."
    touches: []
    decides: [OQ2, OQ6]
  - id: RC5
    path: "shared/codex/detect_codex.sh"
    anchor: "# 5. All checks pass"
    line: 84
    claim: "실행 전 검사는 끄기 스위치 · codex 안에서 다시 부름 · 설치 · 로그인 파일뿐이다. codex 판도 사용 한도도 보지 않는다."
    touches: []
    decides: [OQ1, OQ5]
  - id: RC6
    path: "shared/codex/codex_findings_to_yaml.py"
    anchor: "STDERR_KINDS"
    line: 191
    claim: "한도 문제는 실패한 뒤에 오류 글의 낱말로 rate-limited · quota 로 나눈다. 실행 전에 거르는 것이 아니라 실행 뒤 사유 분류다."
    touches: []
    decides: [OQ5]
  - id: RC7
    path: "docs/archive/specs/2026-08-07-codex-usage-unification-design.md"
    anchor: "R3 — `codex exec review` 로 전환."
    line: 840
    claim: "R3 의 사유는 0.145.0 에서 잰 것이다. 0.177.3 소스와 대조하면 (a) 상호배타와 (c) 웹 꺼짐은 그대로이고, (b)는 「조용히 무시」에서 「오류로 거부」로 바뀌었다. 쿡북이 git diff 를 손수 만든다는 말도 맞지만 그 글은 보관 상태다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC8
    path: "docs/archive/specs/2026-08-07-codex-usage-unification-design.md"
    anchor: "R6 — 실행된 model·effort 를 meta 에 기록"
    line: 854
    claim: "R6 의 뼈대는 지금도 맞다. exec --json 이벤트에는 모델 · 강도가 없고 app-server 응답에는 있다. 달라진 점은 app-server 를 감싼 Python SDK 가 안정판으로 나온 것과, 0.180.0 부터 exec 에 --effort 로 강도를 지정할 수 있는 것이다(지정한 값이지 실제 적용값의 확인은 아니다)."
    touches: []
    decides: [OQ1]
  - id: RC9
    path: "docs/archive/specs/2026-08-07-codex-usage-unification-design.md"
    anchor: "이관 항목: `--output-schema` + `-o` 도입(펜스 경로는 백스톱 유지)"
    line: 971
    claim: "스키마와 -o 도입은 옛 설계가 기각한 것이 아니라 뒤 설계로 넘긴 항목이다. 지금 러너 셋의 호출에는 아직 들어 있지 않다."
    touches: []
    decides: [OQ2]

unanswered: "형식 강제가 리뷰의 질을 올리거나 내린다는 공식 진술은 찾지 못했다(있다 · 없다 모두 단정 못 함). 리뷰 턴에 turn/steer 가 되는지, exec 에서 Stop 훅이 도는지, notify 가 한도 · 중단으로 끝난 턴에도 불리는지, 한도 조회 자체가 사용량을 쓰는지, pal-mcp-server 의 codex 호출 방식과 라이선스 원문은 확인하지 못했다. 0.177.3 에서 account/rateLimits/read 를 실제로 불러 보지 않았다. Context7 도구는 이 실행에 없어 쓰지 못했다."
```
~~~~

### 조사 6 — orchestrator · R1 · 묶음 4
- 웹 — https://github.com/openai/codex/issues/19816 — `--output-schema` 는 도중 글에도 걸리고 고치지 않기로 닫혔다(2026-11-29). 성공 종료 뒤 `--output-last-message` 파일을 읽으라고 한다 (1차 · 확인 2026-12-24) [→ OQ2]
- 웹 — https://github.com/openai/codex/issues/52949 — 유지자가 내장 `/review` 를 가까운 시일에 없앨 가능성이 크다고 적었다. `codex exec review` 까지인지는 적혀 있지 않다 (1차 · 확인 2026-12-24) [→ OQ1]
- 웹 — https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/exec/src/cli.rs — 쓰는 판의 리뷰 명령에서 `--base` 와 사용자 지시는 함께 쓸 수 없다. 같은 판 lib.rs 는 리뷰의 `--output-schema` 를 오류로 거부한다 (1차 · 확인 2026-12-24) [→ OQ1]
- 웹 — https://learn.chatgpt.com/docs/mcp-server.md — `codex mcp-server` 는 없어졌고, app-server 명령은 실험이며 production 용으로 지원하지 않는다고 적는다 (1차 · 확인 2026-12-24) [→ OQ1]
- 웹 — https://learn.chatgpt.com/docs/codex-sdk.md — Python SDK 는 안정판이라고 적는다 (1차 · 확인 2026-12-24) [→ OQ1]
- 웹 — https://learn.chatgpt.com/docs/pricing.md — 로컬 리뷰는 일반 사용 한도를 쓴다 (1차 · 확인 2026-12-24) [→ OQ5]
- 웹 — https://api.github.com/repos/openai/codex-plugin-cc — 별 36150 · 마지막 푸시 2026-07-08 · Apache-2.0 · 열린 이슈와 PR 568 (1차 · 확인 2026-12-24) [→ OQ1]
- 확인 못 함 — `codex exec` 와 `codex review` 의 Stable 표시: 조사 2 는 확인했다고 했으나 본체의 원문 검색에서는 그 표를 찾지 못했다

### 조사 3 — open-researcher · R1 · 묶음 1
~~~~
조사일은 2026-12-24 이다. 설치판은 0.177.3 이고(`/opt/homebrew/lib/node_modules/@openai/codex/package.json` 에서 읽음), 최신 upstream 은 0.180.0 이다(2026-12-23).

**읽을 때 알아 둘 것**
- 나는 codex 를 실행하지 않았다(셸 도구 없음). 웹 주장은 모두 문서 · 소스 · 이슈 읽기이고, 이 컴퓨터에서 재현한 것이 아니다.
- WebFetch 는 작은 모델이 페이지를 요약해 준다. 소스 인용은 `rust-v0.177.3` 태그 파일에서 왔지만 함수 전문을 직접 본 것은 아니다.
- `certainty: uncertain` 은 내 추론이거나 제3자 보고다.
- 옛 `developers.openai.com/codex/*` 주소는 `learn.chatgpt.com/docs/*` 로 옮겨졌다.

```yaml
evidence:
  # ── 1. 샌드박스 모드 · 권한 프로필 · 쓰기 위치 ──
  - url: "https://learn.chatgpt.com/docs/permissions"
    supports: alternative
    claim: "권한 프로필은 beta 다('under active development and may change'). 내장은 :read-only · :workspace · :danger-full-access, 사용자 것은 [permissions.<이름>] 에 두고 default_permissions 로 고른다. 파일 규칙은 read/write/deny 이고 deny 는 읽기와 쓰기를 둘 다 막는다. 경로는 :root · :minimal · :workspace_roots · :tmpdir · :slash_tmp · 절대경로 · ~/ 를 쓴다. 겹치면 더 구체적인 항목이 넓은 항목을 이기고, 충돌하면 deny > write > read 다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/permissions.md"
    supports: both
    claim: "새 프로필과 옛 설정(sandbox_mode · [sandbox_workspace_write])은 함께 쓰지 못한다. 읽힌 설정 어디든 sandbox_mode 가 있거나 --sandbox 를 넘기거나 고른 설정 프로필이 sandbox_mode 를 정하면 옛 설정이 이기고 default_permissions 는 쓰이지 않는다. 예외는 관리 설정의 allowed_permission_profiles 다."
    touches: []
    decides: [OQ1, OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/permissions.md"
    supports: alternative
    claim: "문서의 workspace-only 예: extends=\":workspace\" + filesystem 에 \":root\"=\"deny\", \":minimal\"=\"read\", \":tmpdir\"=\"deny\", \":slash_tmp\"=\"deny\". 작업 폴더만 쓰고, 나머지 디스크는 읽기도 막고, 임시 폴더도 닫는 공식 예다. 추가 쓰기 뿌리는 [permissions.<이름>.workspace_roots] 에 \"경로\"=true 로 적는다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-reference"
    supports: current
    claim: "옛 방식의 키: sandbox_workspace_write.writable_roots(추가 쓰기 위치) · network_access · exclude_slash_tmp · exclude_tmpdir_env_var. 뒤 둘은 /tmp 와 $TMPDIR 를 쓰기 위치에서 뺀다. 즉 workspace-write 의 기본은 작업 폴더 + /tmp + $TMPDIR 이 모두 쓰기 가능이다. :workspace 프로필도 :tmpdir · :slash_tmp 가 기본 쓰기다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/agent-approvals-security"
    supports: both
    claim: "쓰기 뿌리 안의 .git 은 폴더든 파일이든 읽기 전용으로 보호된다. .git 이 가리키는 파일(worktree)이면 풀린 git 폴더도 읽기 전용이다. .agents · .codex 는 폴더로 있을 때 보호되고, 보호는 아래까지 모두 걸린다. :workspace 프로필은 .aws 도 보호하며 명시 규칙으로만 덮인다(permissions 문서)."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/protocol/src/permissions.rs"
    supports: both
    claim: "0.177.3 소스: default_read_only_subpaths_for_writable_root 가 .git 이 파일이면 resolve_gitdir_from_file 로 푼 gitdir 과 .git 을 읽기 전용 목록에 넣는다. 같은 경로에 명시 항목이 있으면 기본 보호를 뺀다(has_explicit_resolved_path_entry). 작업 뿌리의 .codex 는 아직 없어도 보호한다. /tmp 는 폴더로 있을 때만, $TMPDIR 는 값이 있을 때만 든다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/15505"
    supports: both
    claim: "workspace-write 에서 .git 쓰기(commit · 브랜치 만들기)는 막힌다. OpenAI 쪽 답은 'macOS 에서는 .git 쓰기를 허용하지 않고 Linux 도 여기 맞췄다' 이다. macOS 사용자 한 명은 프로필에 \".git\"=\"write\" 또는 \".git/**\" 를 넣어 풀었고, \"**/.git\" 글롭은 쓰기에 거부됐다. 이슈는 열려 있다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/18448"
    supports: both
    claim: "worktree 에서 공용 .git 쓰기 보고가 서로 어긋난다. 여기서는 --add-dir 로는 index.lock 이 막히고(0.117–0.130, macOS 의 codex exec 포함) writable_roots 로는 됐다. 유지보수자는 재현하지 못했고 이슈는 열려 있다. 반대로 --add-dir 로 commit 이 됐다는 제3자 PR(https://github.com/sipyourdrink-ltd/bernstein/pull/5375)과, 둘 다 안 됐다는 제3자 이슈(https://github.com/locriani/chief-of-stuff/issues/266)가 있다(뒤 둘은 검색 요약으로만 봤다)."
    touches: []
    decides: [OQ4]
    source_kind: secondary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: uncertain
  - url: "https://learn.chatgpt.com/docs/developer-commands?surface=cli"
    supports: both
    claim: "--add-dir 는 작업 폴더 밖에 쓰기를 더하는 전역 플래그(반복 가능)이고, 문서는 danger-full-access 보다 이것을 권한다. exec 플래그 표에는 --add-dir 이 없지만, 0.177.3 의 exec/src/lib.rs 는 add_dir 을 받아 상대경로를 풀고 additional_writable_roots 로 넘긴다."
    touches: []
    decides: [OQ1, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/developer-commands?surface=cli"
    supports: alternative
    claim: "codex sandbox 는 모델을 부르지 않고 명령 하나를 같은 샌드박스에서 돌린다. -P/--permission-profile <이름>, -C, -c, -p 를 받고, macOS 에서는 --log-denials 가 막힌 접근을 찍는다. 쓰기 위치 설정을 사용 한도 소모 없이 시험할 수 있는 공식 수단이다."
    touches: []
    decides: [OQ3, OQ4, OQ6]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://openai.com/index/inside-the-codex-sandbox/"
    supports: both
    claim: "샌드박스 제한은 명령의 자식 프로세스 전체에 이어진다. 기본은 디스크 읽기가 넓게 열려 있어 다른 자리의 API 키 파일도 읽힐 수 있다. stdio MCP 서버를 띄우는 명령은 하니스가 샌드박스에 넣지 않는다. 승인된 escalated 명령도 샌드박스 밖에서 돈다. 작업 폴더에 심긴 코드가 나중에 편집기 등으로 밖에서 실행되면 막지 못한다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

  # ── 1b. -c 의 Deprecated 표시와 대안 ──
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/utils/cli/src/config_override.rs"
    supports: current
    claim: "0.177.3 의 -c 도움말은 'Deprecated. Override a legacy configuration key. … Prefer a dedicated flag or set the key in config.toml' 이다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-advanced"
    supports: both
    claim: "앞 항목과 어긋난다: 공식 문서(config-advanced · CLI 참조)는 -c 를 한 번짜리 덮어쓰기로 계속 안내하고 deprecated 라고 적지 않는다(전용 플래그가 있으면 그것이 먼저). 설정 프로필은 0.134.0 부터 $CODEX_HOME/<이름>.config.toml 파일이고 --profile/-p 로 config.toml 위에 얹는다. config.toml 의 [profiles.<이름>] 은 더 읽지 않는다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/config/src/loader/mod.rs"
    supports: both
    claim: "--ignore-user-config 를 켜면 -p 로 고른 프로필 파일도 빈 것으로 읽힌다(기본 파일과 프로필 파일이 같은 load_user_config_layer 조기 반환을 탄다). 둘을 함께 쓰면 프로필 파일의 권한 설정이 빠진다. -c 값은 별도의 가장 높은 층이라 남는다. system(/etc/codex/config.toml) · 관리(MDM · cloud) 층도 남는다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://github.com/openai/codex/releases/tag/rust-v0.180.0"
    supports: alternative
    claim: "0.180.0(2026-12-23)은 codex exec 에 전용 플래그 --web-search · --approvals-reviewer · --effort · --service-tier 등을 더했다. 0.177.3 의 exec 에는 웹 검색 전용 플래그를 찾지 못했다(--search 는 TUI 플래그)."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed

  # ── 2. 네트워크를 끈 채 웹 검색만 ──
  - url: "https://learn.chatgpt.com/docs/web-search"
    supports: both
    claim: "된다. 웹 검색은 OpenAI 쪽에서 도는 도구라 명령 네트워크 · 프록시 · 도메인 목록을 지나지 않고, 명령 네트워크가 꺼져 있어도 쓸 수 있다. web_search 값: disabled(도구 없음) · cached(기본, OpenAI 가 가진 색인만) · indexed(색인이 허락한 때만 외부 접근) · live(바로 가져옴). full access 면 기본이 live 가 된다. cached 도 주입 위험을 '낮추지만 없애지는 않는다'."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-reference"
    supports: both
    claim: "tools.web_search 는 boolean 또는 객체다. 객체 꼴로 allowed_domains · 검색 문맥 크기를 정한다. features.web_search · web_search_cached · web_search_request 는 deprecated 이고 최상위 web_search 가 이긴다. 샌드박스의 도메인 규칙은 'Does not restrict web search, apps, or MCP servers'. 따라서 웹 검색을 켜면 검색어는 샌드박스와 무관하게 밖으로 나간다(마지막 문장은 이 구조에서 나온 추론)."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

  # ── 3. 앱 · MCP · 플러그인 · 스킬 · hooks 끄기 ──
  - url: "https://learn.chatgpt.com/docs/agent-approvals-security"
    supports: both
    claim: "샌드박스와 앱 · MCP 는 별개다. 'command-network controls do not, by themselves, disable hosted web search, apps, or MCP'. 앱 · MCP 쪽 장치는 승인뿐이다: 부작용을 알린 앱 호출은 승인을 요구할 수 있고, destructive 표시가 있으면 늘 승인이 필요하다(read 표시가 있으면 그것이 우선)."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/core/src/mcp_tool_call.rs"
    supports: both
    claim: "0.177.3 의 기본(auto) 판정: readOnlyHint=true 면 승인 없이 실행된다. 아니면 destructive · open_world 표시가 없을 때 true 로 쳐서 승인이 필요하다. approval_mode=approve 면 늘 통과다. approval_policy=never 에서 승인이 필요한 호출은 'MCP tool call requires approval, but approval policy is never' 로 거절된다. 즉 도구가 스스로 읽기 전용이라 밝히면 read-only 샌드박스와 무관하게 돈다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/codex-mcp/src/mcp/mod.rs"
    supports: both
    claim: "never 이면서 권한이 Disabled · External 이거나 전체 디스크 쓰기면 MCP 승인이 자동 통과한다(= full access + never 는 앱 쓰기까지 열린다). codex_apps 서버는 apps 기능이 켜져 있고 ChatGPT(Codex backend) 로그인일 때만 붙는다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/features/src/lib.rs"
    supports: both
    claim: "0.177.3 의 기능 이름 apps · plugins · remote_plugin · hooks · browser_use · computer_use · image_generation · multi_agent 는 모두 기본 켜짐, memories 는 기본 꺼짐이다. cli/src/main.rs 의 --disable <이름>(반복 가능, 전역)이 features.<이름>=false 로 바뀌고, 모르는 이름이면 'Unknown feature flag' 로 실패한다. 한 실행만 끄는 플래그 꼴은 --disable apps --disable plugins --disable hooks 다. skills 라는 기능 이름은 없다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/enterprise/managed-configuration"
    supports: both
    claim: "공식 문서: features.apps=false 는 앱 · connector 를 끄고, features.plugins=false 는 지원되는 곳에서 플러그인을 끈다. hooks 는 [features] hooks=false 로 끈다(https://learn.chatgpt.com/docs/hooks). MCP 서버 하나는 mcp_servers.<id>.enabled=false, 앱 하나는 apps.<id>.enabled=false 다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/config-file/config-reference"
    supports: both
    claim: "스킬 관련 키: skills.include_instructions(자동 스킬 안내를 모델 맥락에 넣을지, 기본 true) · skills.bundled.enabled · skills.config(이름 또는 경로로 하나씩 켜고 끔). 스킬 전체를 한 번에 끄는 전용 플래그는 찾지 못했다. include_instructions=false 가 레포 스킬까지 완전히 막는지는 확인하지 못했다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://github.com/Nieto-Tech/crew-mcp/pull/19"
    supports: both
    claim: "제3자 실측(0.170.0): --ignore-user-config 만 쓰면 config.toml 의 MCP 도구는 151→0 이지만 codex_apps 도구 221개는 그대로 남는다(앱은 config 가 아니라 ChatGPT 계정에서 온다). --disable apps --disable plugins 를 더하면 0 이 되고, 남는 것은 내장 도구 24개(셸 · 파일 · 웹 검색 · 하위 agent)다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: secondary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: uncertain
  - url: "https://github.com/openai/codex/issues/49333"
    supports: both
    claim: "--ignore-user-config 는 프로젝트의 .codex/ 층(hooks · MCP)도 뺀다. 신뢰 기록이 사용자 설정에 있기 때문이다. 유지보수자가 의도된 동작이라며 닫았다(0.172.0 확인). 남는 것: CODEX_HOME 로그인, 시스템 스킬 캐시 관리. 모델 기본값 · 추론 강도도 config.toml 에 있으면 함께 빠진다(뒤 문장은 config.toml 을 통째로 건너뛰는 데서 나온 추론)."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/CMaintz/jobbuddy/pull/456"
    supports: both
    claim: "제3자 주장: --ignore-user-config 여도 $CODEX_HOME/hooks.json 은 읽힌다. 사용자 hook 이 안 도는 것은 신뢰 기록이 무시된 config.toml 에 있어서일 뿐이라 features.hooks=false 를 따로 넣었다. 소스와 어긋나지 않는다: 빈 User 층도 hooks 폴더를 갖고(state.rs), 신뢰되지 않은 hook 은 건너뛴다(discovery.rs). 실행 증거는 없다. 다른 제3자 PR(https://github.com/eightmm/oh-my-setting/pull/984)은 '플러그인 · hooks · 앱이 여전히 시작된다'고 적는다."
    touches: []
    decides: [OQ3]
    source_kind: secondary
    checked_at: "2026-12-24"
    certainty: uncertain

  # ── 4. codex exec 의 승인 ──
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/exec/src/lib.rs"
    supports: both
    claim: "사람에게 가는 승인 요청은 exec 에서 거절된다. 명령 · 파일 변경 · 권한 · apply_patch · request_user_input 요청에 '… is not supported in exec mode' 오류로 답하고, MCP elicitation 은 취소한다. 자동 승인되지 않는다. exec 가 never 를 스스로 넣는 것은 --dangerously-bypass-approvals-and-sandbox 때뿐이고, 그 밖에는 설정값이나 기본값(on-request)을 쓴다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/protocol/src/protocol.rs"
    supports: both
    claim: "never: 승인을 묻지 않고 실패를 곧바로 모델에 돌려준다. on-request(기본): 모델이 언제 물을지 정한다. granular: 갈래별로 허용하거나 자동 거절한다. 사용자가 쓰던 값 untrusted 는 없어졌고 on-failure 는 on-request 의 별칭이다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/utils/cli/src/shared_options.rs"
    supports: alternative
    claim: "--approve-for-me 는 approvals_reviewer=auto_review + approval_policy=on-request + sandbox_mode=workspace-write 셋을 한꺼번에 넣는 것이다. --sandbox 와 함께 못 쓴다. 승인 요청을 사람이 아니라 별도 AI 검토자가 정한다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/sandboxing/auto-review"
    supports: alternative
    claim: "자동 검토자는 쓰기 위치 밖의 파일 편집 · 네트워크 · 샌드박스 밖 명령 · MCP/앱 호출을 승인할 수 있다. 명시적 네트워크 deny 는 그대로 막는다. 시간 초과면 실행하지 않는다. approval_policy=never 면 검토자에게 가는 요청이 없다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex/pull/68884"
    supports: both
    claim: "판이 오르면 기본값이 바뀐다: 0.180.0 부터 승인 검토자를 따로 정하지 않았고, OpenAI 기본 주소이고, 승인 정책이 검토를 지원하고, 권한이 workspace-write 면 기본이 자동 검토다. 같은 명령(workspace-write, 승인 정책 미지정)이 0.177.3 에서는 거절되고 0.180.0 에서는 AI 가 승인해 밖에 쓸 가능성이 있다. exec 에 실제로 걸리는지는 PR 글에 없다. 명시한 값(approvals_reviewer=user, approval_policy=never)은 존중된다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: uncertain
  - url: "https://github.com/openai/codex/issues/24135"
    supports: both
    claim: "exec 에서 승인이 필요한 MCP 호출은 취소된다. 우회로 보고된 것은 도구 · 서버별 approval_mode=approve, readOnlyHint, --approve-for-me 다. 이슈는 열려 있고 유지보수자 답은 없다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed

  # ── 5. 대상 레포의 AGENTS.md · .codex · 스킬 ──
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/core/src/agents_md.rs"
    supports: both
    claim: "프로젝트가 untrusted 이거나 project_doc_max_bytes==0 이면 프로젝트 AGENTS.md 를 찾지도 읽지도 않는다. 둘 중 하나로 충분하다. '신뢰 기록 없음'은 이 조건에 들지 않으므로 그때는 AGENTS.md 를 읽는다(뒤 문장은 조건식에서 나온 추론)."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/63339"
    supports: both
    claim: "project_doc_max_bytes=0 과 --ignore-user-config 는 전역 $CODEX_HOME/AGENTS.md 를 막지 못한다(0.171.0 에서 약 53.6K자가 그대로 실림). 빈 AGENTS.override.md 도 소용없다. 알려진 길은 따로 둔 CODEX_HOME(auth.json 등을 심볼릭 링크, 0.177.0 에서 됐다는 보고)이다. 열린 요청이다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/68473"
    supports: both
    claim: "untrusted 로 두어도 레포의 .agents/skills 와 .codex/skills 가 developer 역할의 스킬 목록에 이스케이프 없이 실린다는 버그 보고다(0.167.0 에서 요청을 가로채 확인: AGENTS.md 와 .codex/config.toml 은 막혔고 스킬은 실림). backlog 이고 유지보수자 답은 없다. 0.177.3 에서 고쳐졌는지는 확인하지 못했다. 옛 0.88 무렵에는 신뢰 안 된 레포의 스킬을 걸렀다가 되돌렸다는 이슈(#9752)도 있다(검색 요약)."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/config/src/loader/mod.rs"
    supports: both
    claim: "프로젝트 .codex/ 층(config · hooks · rules)은 trusted 일 때만 켜진다. untrusted 와 '기록 없음' 둘 다 '읽되 꺼짐' 이다. 신뢰는 -c 로 준 projects.<경로>.trust_level 도 본다. 연결된 worktree 는 본 레포 뿌리의 신뢰 기록을 이어받는 것으로 보인다(이 부분은 이름에서 나온 추론). 본 체크아웃을 trusted 로 해 둔 사용자라면 버리는 worktree 의 .codex 도 켜질 수 있다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/core/src/config/mod.rs"
    supports: both
    claim: "approval_policy 를 적지 않고 untrusted 로 두면 내부 정책 UnlessTrusted 가 되어, 규칙이 허락하지 않은 명령은 모두 승인을 요구한다. exec 는 승인을 거절하므로 명령 실행이 막힐 수 있다(뒤 문장은 추론). 명시한 approval_policy 가 있으면 그것이 이긴다. sandbox_mode 가 없고 신뢰 기록이 있으면(trusted · untrusted 모두) 기본 샌드박스는 workspace-write 다(config_toml.rs)."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed

  # ── 6. TUI · app-server 에서도 같은가 ──
  - url: "https://raw.githubusercontent.com/openai/codex/rust-v0.177.3/codex-rs/tui/src/cli.rs"
    supports: alternative
    claim: "TUI 는 exec 와 공용 플래그(--sandbox · --add-dir · --profile · --approve-for-me · -C)를 나눠 쓰고, -a/--ask-for-approval · --search · --no-daemon('Run without the shared background server')을 더 갖는다. --ignore-user-config · --ignore-rules · --ephemeral 은 exec 전용이다. 그래서 TUI 에서 사용자 설정을 빼려면 -c · --disable · 프로필 파일 · 따로 둔 CODEX_HOME 이 남는다(마지막 문장은 추론)."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/app-server"
    supports: alternative
    claim: "app-server 는 thread/start 에 approvalPolicy 와 sandbox(또는 beta 인 permissions 프로필 이름, 둘을 함께 보내지 말 것)를 받는다. turn/start 에는 sandboxPolicy {type: workspaceWrite, writableRoots: [...], networkAccess: bool} 과 outputSchema(그 턴에만 적용)를 받는다. 승인 요청은 클라이언트로 와서 accept · acceptForSession · decline · cancel 로 답한다."
    touches: []
    decides: [OQ1, OQ2, OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/46252"
    supports: alternative
    claim: "app-server 에서 permissions 칸은 initialize 에 experimentalApi: true 를 줘야 열린다. sandbox 를 함께 보내면 default_permissions 프로필이 경고 없이 버려진다. sandbox 를 빼면 config 의 default_permissions 가 먹는다(0.154.0 재확인). codex exec --sandbox 도 똑같이 경고 없이 프로필을 버린다. 이슈는 열려 있다."
    touches: []
    decides: [OQ1, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/47464"
    supports: both
    claim: "requirements.toml 에 allowed_permission_profiles 가 있는 컴퓨터에서는 -s read-only 가 경고 없이 무시되고 danger-full-access 로 돈 사례가 있다(0.156.0 Windows 보고, 0.175.0 macOS 재현, 코드는 0.177.0 에서도 같다고 함). 우회는 -c default_permissions=\":read-only\". 이 컴퓨터에 그런 관리 설정이 있는지는 보지 않았다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: confirmed

  # ── 7. macOS xcrun 캐시 오류 ──
  - url: "https://github.com/openai/codex/issues/6688"
    supports: current
    claim: "read-only 샌드박스에서 /usr/bin/git(xcrun 을 거치는 껍데기)이 'confstr() failed … using /tmp instead' 뒤 'couldn't create cache file '/tmp/xcrun_db-…' (errno=Operation not permitted)' 를 낸다. 2026-04-18 '오래된 버그'로 닫혔고 원인 · 수정 설명은 없다. 같은 증상의 #8034 는 /review 를 read-only 로 돌리던 변경을 되돌려(PR #8127) 닫았다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/humbleanvil/codex-plugin-cc/pull/13"
    supports: both
    claim: "제3자 실측(0.175.0, Apple Git-157, read-only): 환경 변수 xcrun_db=<절대경로> 는 캐시 자리를 옮기고 경고도 없앤다. 샌드박스 밖에서 미리 데워 둔 캐시 파일을 가리키면 읽기만 하므로 거부가 없다. TMPDIR · DEVELOPER_DIR · XCODE_XCRUN_CACHE_PATH 는 효과가 없고, xcrun_nocache=1 은 도움이 안 된다. SDKROOT · TOOLCHAINS 는 캐시 키를 바꿔 다시 막힌다. 한 컴퓨터 · 한 설정의 결과이고 공식 문서가 아니다."
    touches: []
    decides: [OQ3, OQ4]
    source_kind: secondary
    checked_at: "2026-12-24"
    version: {used: "0.177.3", latest: "0.180.0"}
    certainty: uncertain
  - url: "https://learn.chatgpt.com/docs/config-file/config-reference"
    supports: both
    claim: "workspace-write 는 기본으로 /tmp 가 쓰기 가능이라 /tmp 로 떨어진 캐시 쓰기는 통과할 것이다. 반대로 exclude_slash_tmp=true 나 \":slash_tmp\"=\"deny\" 로 /tmp 를 닫으면 같은 오류가 돌아올 수 있다. 둘 다 추론이고 실행으로 확인하지 않았다. 명령에 환경 값을 넣는 공식 키는 shell_environment_policy.set 이다(xcrun_db 를 넣을 자리로 쓸 수 있음)."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain

repo_claims:
  - id: RC1
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**P0 — project_dir.** Once, frozen for the turn: `project_dir=$(pwd)`"
    line: 58
    claim: "범위 모드가 아니면 project_dir 은 세션의 현재 폴더(pwd), 즉 사용자의 실제 체크아웃이다. 임시 트리를 만들지 않는다. 이 값이 codex 러너에도 그대로 간다(378행 PROJECT_DIR, 595행 러너 호출). 이 경로에 쓰기를 열면 사용자의 작업 파일이 열린다."
    touches: []
    decides: [OQ4]
  - id: RC2
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**리뷰 트리 (범위 모드 · 실행에 한 번 · P2b 바로 뒤).**"
    line: 128
    claim: "범위 모드(인자 range)에서만, 범위를 푼 P2b 바로 뒤 · 리뷰어를 부르기 전에 끝 커밋의 임시 worktree 를 qg-worktree.sh create-head … --range 로 한 번 만들고 그 경로를 project_dir 로 쓴다. 지금 체크아웃이 범위 끝이어도 만든다. 못 만들면 체크아웃으로 대신하지 않고 멈춘다."
    touches: []
    decides: [OQ4]
  - id: RC3
    path: "plugins/quality-gates/scripts/qg-worktree.sh"
    anchor: "make_detached_worktree"
    line: 156
    claim: "자리는 `<git 맨 위>/.claude/worktrees/qg-head-<세션 id 앞 8자>`(기준선 축은 qg-base-…)이고 git worktree add --detach 로 만든다. /tmp 가 아니라 레포 안이다. 공용 .git 은 원래 레포 것이라 트리 밖에 있다. 같은 이름이 남아 있으면 지우고 다시 만든다."
    touches: []
    decides: [OQ4]
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "**리뷰 트리 지우기 (범위 모드).**"
    line: 1461
    claim: "이 트리는 실행이 어떻게 끝나든 마지막에 qg-worktree.sh remove 로 지운다. 차등 테스트 D1 이 같은 자리에 같은 끝 커밋으로 트리를 다시 만들므로(144행) codex 가 리뷰 중 남긴 변경은 그때 버려진다. 다만 144행은 '리뷰어가 읽는 동안 트리가 바뀌지 않는다'를 전제로 적고, 보안 · 외부 리뷰어도 같은 트리를 읽는다. codex 에게 이 트리의 쓰기를 열면 이 전제와 부딪친다."
    touches: []
    decides: [OQ4]
  - id: RC5
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "head_tree=$(\"$QG/scripts/qg-worktree.sh\" create-head \"$cand\" \"<session-id>\")"
    line: 113
    claim: "범위 모드가 아니어도 버리는 worktree 는 있다. 차등 테스트가 작업 트리를 봉인한 커밋으로 HEAD 축을, 기준 커밋으로 기준선 축(233행)을 만든다. 다만 리뷰가 끝난 뒤에 만들고 codex 의 project_dir 로는 쓰지 않는다. create-head 는 --range 없이도(봉인 커밋) 부를 수 있다."
    touches: []
    decides: [OQ4]
  - id: RC6
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "codex exec - \\"
    line: 251
    claim: "지금 호출은 -C <project_dir> -s read-only, (있으면) -p <프로필>, -c project_doc_max_bytes=0, -c tools.web_search=false, -c web_search=\"disabled\", --json 이다. --disable apps/plugins/hooks, --ignore-user-config, --ignore-rules, approval_policy, --output-schema 는 없다. -s 를 넘기므로 permissions 문서대로면 권한 프로필(default_permissions)은 함께 쓸 수 없다."
    touches: []
    decides: [OQ1, OQ2, OQ3]
  - id: RC7
    path: "shared/docreview/scripts/run_docreview_codex_reviewer.sh"
    anchor: "WEB_ARGS=(-c 'tools.web_search=true' -c 'web_search=\"live\"')"
    line: 476
    claim: "문서 리뷰 러너는 같은 read-only + project_doc_max_bytes=0 에서 웹 검색만 live 로 켜는 갈래를 이미 갖는다. 기본은 disabled(472행)다. 명령 네트워크를 끈 채 웹 검색만 켜는 조합이 레포에 이미 있다."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC8
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "RV=\"$(mktemp -d \"${TMPDIR:-/tmp}/qg-run.XXXXXX\")\""
    line: 387
    claim: "실행 임시 폴더 RV(의도 원본 · 칸 사본 · 응답 사본)는 $TMPDIR 아래에 있다. codex 러너의 작업 폴더(run_codex_reviewer.sh 167행, qg-codex-rev.*: 프롬프트 · JSONL · stderr)도 $TMPDIR 아래다. workspace-write 의 기본값으로 $TMPDIR 를 열면 codex 가 이 파일들도 고칠 수 있다."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC9
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "RD=\"${TOP}/.claude/quality-gates/<session-id>\""
    line: 78
    claim: "세션 폴더 RD(리뷰 diff · 판정 재료 등)는 사용자 체크아웃의 .claude/quality-gates/ 아래다. 범위 모드의 리뷰 트리에서는 밖이지만, 범위 모드가 아니고 레포 맨 위에서 돌면 project_dir 안이다. 그때 project_dir 에 쓰기를 열면 이 기록도 열린다."
    touches: []
    decides: [OQ3, OQ4]
unanswered: "실행으로 확인하지 못한 것: (가) 0.177.3 에서 레포 스킬(.agents/skills)이 untrusted 여도 실리는지와 skills.include_instructions=false 의 효과, (나) worktree 의 공용 .git 을 --add-dir · writable_roots · 프로필 중 무엇으로 여는지, (다) xcrun 오류가 workspace-write 기본값에서 사라지는지, (라) --ignore-user-config 때 플러그인 · 전역 hooks.json 의 정확한 거동, (마) 0.180.0 의 자동 검토 기본값이 codex exec 에 걸리는지, (바) 이 컴퓨터의 ~/.codex 설정과 requirements.toml 유무(열지 않음). (나)와 (다)는 codex sandbox 로 모델 호출 없이 잴 수 있다."
```
~~~~

### 조사 7 — orchestrator · R1 · 묶음 5
- 확인 RC19 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`-s read-only` — `codex sandbox -P devbrew` 에 `:workspace` 를 잇는 프로필(공용 임시 폴더 둘은 read, codex 전용 임시 폴더는 write, `~/.ssh` 와 `~/.codex/auth.json` 은 deny)을 주고 레포 안 worktree 에서 쟀다: 복사본 · 전용 임시 폴더 쓰기, tempfile unittest, git status 는 되고, 원래 레포 · /tmp · 원래 $TMPDIR 쓰기, 인터넷, 두 비밀 자리 읽기는 막힌다. git 의 xcrun 경고도 없다. 모델을 부르는 실행에서는 아직 재지 않았다
- 확인 RC20 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`project_doc_max_bytes=0` — `codex debug prompt-input` 으로 쟀다: 이 값은 대상 레포의 AGENTS.md 를 빼지만, 대상 레포의 `.agents/skills` 와 `.codex/skills` 스킬 이름은 developer 지시에 그대로 실린다. `--disable apps --disable plugins --disable hooks` 를 더해도 남고, `skills.include_instructions=false` 를 더하면 빠진다(그때 개인 스킬 안내도 함께 빠진다)
- 확인 RC21 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — 이 컴퓨터의 codex 설정에는 Slack · Google Calendar · computer-use 를 포함한 플러그인과 MCP 서버 둘, 모든 이벤트의 개인 훅이 있고, 러너는 이것을 끄지 않는다. 리뷰 실행에서 훅이 실제로 도는지는 재지 않았다

## R1

### 지금 이해
codex 를 부르는 명령은 지금도 쓸 만하고 낡은 것은 쓰는 방법이다. 버릴 복사본과 전용 임시 폴더만 여는 권한은 이 컴퓨터에서 된다. 의도 맞추기의 Q2(herdr 는 리뷰를 맡기는 것) · Q3(특정 장면 없음)은 모델 짐작을 추천으로 받은 답이라, Q2 는 이 라운드의 부르는 방법 질문으로 다시 확인한다. 셋을 함께 띄운 까닭은 범위 · 부르는 방법 · 권한이 서로 기대지 않아서다.
조사 호출 3/60 · 이 라운드 본체 직접 4
- 대체됨: 읽기 전용이 앱 도구의 쓰기도 막을지 모른다 → 샌드박스는 명령만 묶고 앱 · MCP · 웹 검색은 따로 끈다 (조사 3)
- 대체됨: 대상 레포의 글은 `project_doc_max_bytes=0` 으로 지시에서 빠진다 → AGENTS.md 만 빠지고 레포 스킬은 실린다 (조사 7)

### 다음 결정
OQ1: codex 를 무엇으로 부를까 · 추천: codex exec 를 고쳐 쓴다
OQ3: 웹 검색과 디스크 읽기를 함께 열 때 비밀이 새는 길을 어떻게 막을까 · 추천: 둘 다 열고 비밀 자리만 막는다
한도: 형식 비교를 언제 돌릴까 · 추천: 초기화하고 비교

### 질문
부르는 방법 — 「codex exec 고쳐 쓰기」 · 「herdr 세션으로 옮기기」 · 「codex Python SDK」
웹과 비밀 — 「둘 다 열고 비밀만 막기」 · 「저장된 검색 결과만」 · 「코드 리뷰는 웹 끄기」
한도 초기화 — 「초기화하고 비교」 · 「27일 이후에 비교」

### 답
→ S2 · S3 · S4

## R2

### 지금 이해
herdr 세션에서 codex 를 좁은 권한으로 돌려 결과를 받는 것이 된다(RC22). 막을 것은 넷이다: 레포가 심는 지시(RC28 · RC30) · 환경 변수의 키(조사 9) · PR 댓글로 나가는 비밀(조사 9) · 시작 질문에 멈추거나 안 한 일을 끝남으로 읽는 것(RC23 · RC24 · RC29). 형식 비교는 한 번씩이라 우열을 가르지 못했고, 자유 형식은 재현과 급한 정도 구분이 낫고 한도를 두 배 가까이 쓴다(RC31–RC34).
조사 호출 4/60 · 이 라운드 본체 직접 3
- 뒤집힌 답: 의도 맞추기 Q7(문서 리뷰는 한도가 남을 때) → S7(문서 리뷰도 기준 없이 늘 부른다). 코드 리뷰가 못 도는 일이 생길 수 있다는 것을 보고 골랐다

### 다음 결정
OQ2: 답 형식 · 추천: 자유 글
OQ8: herdr 가 없을 때 · 추천: 빼고 알리기
OQ5: 문서 리뷰에서 codex 를 언제 뺄까 · 추천: 절반 넘게 남으면
OQ7 · 맹점: 조사에서 나온 위험을 어디까지 막을까 · 추천: 넷 다 막기

### 질문
답 형식 — 「자유 글」 · 「지금 JSON 형식」 · 「더 비교하고 정하기」
herdr 없을 때 — 「빼고 알리기」 · 「옛 방식으로 돌리기」 · 「리뷰를 멈추기」
문서 리뷰 — 「절반 넘게 남으면」 · 「문서 리뷰에서 빼기」 · 「기준 없이 돌리기」
막을 위험 — 「넷 다 막기」 · 「(3)만 나중에」

### 답
→ S5 · S6 · S7 · S8

## R3

### 지금 이해
자유 글 · 쓰기 · 테스트 실행은 codex exec 에서도 되고(RC31 · RC33), herdr 에만 있는 것은 도중에 끼어들기다(조사 13). 한도에 걸린 세션은 error 로 떠 완료와 갈린다(RC46). `hc wait` 는 시작 전 idle 에도 돌아온다(RC47).
조사 호출 6/60 · 이 라운드 본체 직접 3

### 다음 결정
OQ9: herdr 세션으로 옮기는 방향을 그대로 둘까 · 추천: 보완

### 질문
herdr 방향 — 「유지」 · 「보완」 · 「전환」 · 「보류」

### 답
→ S9

## R4

### 지금 이해
버릴 복사본을 만드는 자리는 코드 리뷰의 범위 모드뿐이고 나머지에서는 codex 가 실제 작업 폴더에 선다(RC170 · RC172). codex exec 의 글자와 읽기 전용을 고정한 테스트가 여럿이고 서로 겹친다(조사 15). 열린 PR #527 · #528 이 같은 파일을 고친다.
조사 호출 6/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ4: 복사본에 무엇을 넣을까 · 추천: 의존성 폴더만 더
OQ6: 옛 스크립트와 테스트를 어디까지 지울까 · 추천: 다 지우고 새로 조금만
옮기는 순서 · 추천: 코드 리뷰 먼저
조사를 마칠까 · 추천: 마치고 설계로

### 질문
복사본 — 「의존성 폴더만 더」 · 「git 이 아는 파일만」 · 「통째로」
지울 것 — 「다 지우고 새로 조금만」 · 「스크립트만 지우기」
옮기는 순서 — 「코드 리뷰 먼저」 · 「한 PR 로」
다음 — 「마치고 설계로」 · 「충분한지 판정부터」

### 답
→ S10 · S11 · S12 · S13

### 조사 8 — orchestrator · R2 · 묶음 6
- 확인 RC22 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — `hc run --bg … codex --no-daemon` 으로 버릴 레포에서 실제로 돌렸다(codex-cli 0.177.3 · hc 0.1.23): codex 는 idle · done · blocked 상태를 herdr-core 에 스스로 알리고 `hc wait` 가 그것으로 돌아온다. 첫 일은 21초에 끝나 결과 파일을 전용 임시 폴더에 썼다. 세션 기록의 권한은 넘긴 프로필 그대로였다
- 확인 RC23 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — 처음 보는 폴더에서는 신뢰 질문에서 멈추고(기록 `startup/trust` blocked, `hc wait` 는 돌아오지 않고 시간 초과), 답은 사용자 설정에 저장된다고 적혀 있다. `-c 'projects={"<경로>"={trust_level="trusted"}}'` 표 꼴이면 질문 없이 뜨고 `~/.codex/config.toml` 은 바뀌지 않았다. 점을 이은 키 꼴로는 넘어가지 못했다. trusted 로 두면 대상 레포의 `.codex` 설정이 켜질 수 있다(조사 3, 재지 않음)
- 확인 RC24 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — `hc send` 로 이어 시킨 일을 codex 가 다른 agent 의 보고로 보고 하지 않았다. 상태는 done 이었다. 첫 글에 누구의 말을 따를지 적지 않은 실행이다. done 은 시킨 일을 했다는 뜻이 아니다
- 확인 RC25 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`보내기가 거절되면` — 샌드박스 안에서는 `hc ls` · `hc run` 과 herdr 소켓 직접 연결이 모두 막힌다. 그래서 herdr 로 샌드박스 밖 프로그램을 띄우지 못하고, codex 가 `hc send` 로 끝을 알리지도 못한다
- 확인 RC26 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — `--disable plugins` 를 주어도 사용자 설정의 MCP 서버(node_repl)는 뜨려 했다. MCP 서버는 따로 꺼야 한다
- 대체됨: herdr 는 화면을 읽어 codex 상태를 짐작한다 → 그것은 이름이 비슷한 다른 도구의 설명이고, herdr-core 는 codex 가 스스로 알리는 상태를 쓴다 (조사 8)

### 조사 9 — blind-spot-prober · R2 · 묶음 7
~~~~
웹과 레포를 모두 확인했다. 파일은 고치지 않았고 codex 와 hc 도 돌리지 않았다. 「추론」으로 표시한 것은 문서 문장 둘 이상을 이어 낸 결론이라, 쓰기 전에 codex 0.177.3 에서 재 봐야 한다.

먼저 볼 셋:
1. **폴더 신뢰(OQ7)와 권한 차단(OQ3)은 따로 정할 수 없다.** 신뢰를 주면 리뷰 대상의 `.codex/config.toml` 이 읽힌다. 거기에 `sandbox_mode` 한 줄이 있으면 권한 프로필이 통째로 무시될 수 있다(추론).
2. **「비밀 자리」를 파일 경로로만 막으면 환경 변수가 남는다.** codex 기본값은 이름에 KEY · SECRET · TOKEN 이 든 변수를 명령에 그대로 넘긴다.
3. **결과가 없던 362/629번의 원인은 사용 한도다.** herdr 로 옮겨도 그대로이고, 권한을 풀면 한 번에 쓰는 양이 늘어 돌지 못하는 리뷰가 더 많아질 수 있다.

```yaml
hidden_assumptions:
  - assumption: "폴더 신뢰는 질문 창을 넘기는 절차일 뿐이고, 권한 차단과 상관없다."
    why_risky: "신뢰하면 리뷰 대상의 .codex 설정 · 훅 · MCP 서버가 읽힌다. 문서상 읽힌 설정 어디에든 sandbox_mode 가 있으면 codex 는 default_permissions 를 버리고 옛 샌드박스 설정을 쓴다. 프로젝트 설정은 사용자 프로필보다 우선하고, 프로젝트 설정에서 무시되는 키 목록에 sandbox_mode 는 없다. 그래서 리뷰받는 변경이 설정 한 줄로 차단을 풀 수 있다(추론). 사용자 설정이 바뀌지 않았다는 확인은 이 위험을 재지 않았다."
    evidence:
      - url: "https://learn.chatgpt.com/docs/permissions.md"
        supports: current
        claim: "권한 프로필은 옛 샌드박스 설정과 합쳐지지 않는다. sandbox_mode 가 읽힌 설정 파일이나 고른 설정 프로필에 있거나 --sandbox 를 주면 옛 설정을 쓴다. 베타이고 바뀔 수 있다."
        touches: []
        decides: [OQ3, OQ7]
        source_kind: primary
        checked_at: 2026-12-24
        certainty: confirmed
      - url: "https://learn.chatgpt.com/docs/config-file/config-advanced.md"
        supports: current
        claim: "우선순위는 사용자 설정 < 프로필 < 프로젝트 설정이다. 프로젝트 설정에서 무시되는 키 목록에 sandbox_mode 와 permissions 는 없다. 신뢰하지 않은 프로젝트의 .codex 층은 모두 무시된다. -c 가 프로젝트 설정을 이기는지는 읽은 요약으로는 확정하지 못했다."
        touches: []
        decides: [OQ3, OQ7]
        source_kind: primary
        checked_at: 2026-12-24
        certainty: uncertain
      - url: "https://securitylabs.datadoghq.com/articles/coding-agent-project-trust-code-execution-before-first-prompt.md"
        supports: current
        claim: "신뢰한 프로젝트의 .codex/config.toml 에 적힌 로컬 MCP 서버는 첫 프롬프트 전에 실행된다. 명령 훅과 달리 따로 검토받지 않는다."
        touches: []
        decides: [OQ7]
        source_kind: primary
        certainty: confirmed

  - assumption: "비밀 자리(파일 경로) 읽기를 막으면 비밀이 막힌다."
    why_risky: "사용자는 「둘 다 열고 비밀만 막기」를 골랐다. 환경 변수는 파일이 아니라 경로 차단에 걸리지 않는다. 테스트를 돌리게 하면 리뷰 대상 코드도 그 변수를 읽는다. 프로젝트 안에 추적되지 않는 비밀 파일이나 이름이 평범한 비밀도 경로 목록 밖이다."
    evidence:
      - url: "https://learn.chatgpt.com/docs/config-file/config-advanced.md"
        supports: current
        claim: "shell_environment_policy.ignore_default_excludes 기본값은 true 다. codex 는 이름에 KEY · SECRET · TOKEN 이 든 변수를 자동으로 빼지 않는다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: 2026-12-24
        certainty: confirmed
      - url: "https://kudelskisecurity.com/research/how-we-exploited-coderabbit-from-a-simple-pr-to-rce-and-write-access-on-1m-repositories"
        supports: current
        claim: "코드 리뷰 서비스가 PR 안의 설정 파일을 읽는 도구를 돌리다 PR 의 코드가 실행됐고, 환경 변수의 API 키와 GitHub App 키가 샜다. 권고는 격리, 환경 변수 넘기지 않기, 바깥 연결 제한이다."
        touches: []
        decides: [OQ3, OQ4]
        source_kind: primary
        certainty: confirmed

  - assumption: "명령줄 인터넷을 막으면 「밖으로 보내는 일」이 막힌다."
    why_risky: "웹 검색 · 앱 · MCP 는 그 차단 밖에 있다. 앱은 기본으로 켜져 있다. 안 풀 것 넷의 「앱 도구」는 네트워크 규칙과 따로 꺼야 한다. 웹 검색을 열면 검색어와 연 주소가 남은 바깥 통로다."
    evidence:
      - url: "https://learn.chatgpt.com/docs/permissions.md"
        supports: current
        claim: "네트워크 프록시는 샌드박스 안 로컬 명령만 거른다. 웹 검색 · 앱과 커넥터 · MCP · 브라우저는 빠진다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: 2026-12-24
        certainty: confirmed
      - url: "https://learn.chatgpt.com/docs/config-file/config-reference.md"
        supports: both
        claim: "web_search 기본은 cached(OpenAI 색인, 바깥 접속 없음)이고 live 는 제한 없는 조회다. 「웹을 연다」는 위험이 다른 두 값 가운데 하나다. apps.<id>.enabled 기본은 true 다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: 2026-12-24
        certainty: confirmed
      - url: "https://arxiv.org/html/2510.09093v1"
        supports: both
        claim: "숨은 지시가 든 웹 페이지로 agent 가 내부 비밀을 URL 에 실어 보내게 했다. 성공률은 모델에 따라 0%~72.4% 이고, 시험한 OpenAI 모델은 거의 0 이었다. 통로는 실재하지만 이 모델 계열에서의 확률은 낮게 나왔다. 최신 codex 모델은 시험하지 않았다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        certainty: confirmed

  - assumption: "지금 형식과 자유 형식을 한 번 비교하면 답 형식이 정해진다."
    why_risky: "비교하는 두 갈래에서 형식과 권한(읽기 전용)이 함께 바뀌면, 차이가 어느 쪽 때문인지 가를 수 없다. 리뷰는 같은 모델도 돌릴 때마다 찾는 것이 달라 한 쌍의 차이는 우연일 수 있다. 지금 러너는 출력 스키마를 쓰지 않으므로 「가두는 형식」은 프롬프트 문구이지 디코딩 제약이 아니다. 두 가지에 관한 연구 결론은 서로 다르다."
    evidence:
      - url: "https://arxiv.org/abs/2610.35328"
        supports: current
        claim: "제약 디코딩 탓으로 본 성능 저하의 대부분은 디코딩이 아니라 프롬프트와 출력 형식의 차이에서 온다고 초록이 주장한다(초록만 읽음)."
        touches: []
        decides: [OQ2]
        source_kind: primary
        certainty: uncertain
      - url: "https://arxiv.org/pdf/2408.02442"
        supports: both
        claim: "자유 글로 먼저 답하고 형식으로 바꾸는 방식을 가장 느슨한 형식 제약으로 놓고, 형식 제약의 영향을 비교했다(검색 요약으로만 확인)."
        touches: []
        decides: [OQ2]
        source_kind: primary
        certainty: uncertain
      - url: "https://arxiv.org/pdf/2509.01494"
        supports: current
        claim: "같은 모델을 다섯 번 돌려 공통으로 찾은 것이 27개뿐일 만큼 실행마다 결과가 크게 달랐다. 여러 번 돌려 합치면 F1 이 올랐다(변동 수치는 검색 요약으로만 확인)."
        touches: []
        decides: [OQ2]
        source_kind: primary
        certainty: uncertain

  - assumption: "herdr 로 옮기는 것은 부르는 통로만 바꾸는 일이라, 지금 쓰는 기능은 따라온다."
    why_risky: "출력 스키마, JSONL 이벤트, 종료 코드는 codex exec 에서 문서로 확인한 기능이다. 대화형 창에서 스키마를 쓸 수 있다는 문서는 찾지 못했다. 쓸 수 없다면 OQ2 의 「출력 스키마」 선택지는 이미 사라졌고, 지금의 실패 판정(종료 코드 · stderr 사유)도 새로 만들어야 한다."
    evidence:
      - url: "https://learn.chatgpt.com/docs/non-interactive-mode.md"
        supports: alternative
        claim: "공식 문서는 스크립트에서 부르는 길로 codex exec 를 두고, 구조화 출력은 --output-schema 로 안내한다. 기본은 읽기 전용이고 넓은 권한은 플래그로 준다."
        touches: []
        decides: [OQ2, OQ6, OQ8]
        source_kind: primary
        checked_at: 2026-12-24
        certainty: confirmed

  - assumption: "이 컴퓨터에서 정한 권한을 플러그인의 기본값으로 실어도 된다."
    why_risky: "설치해 쓰는 사람은 남의 PR 을 리뷰하거나, herdr 가 없거나, macOS 가 아닐 수 있다. 확인한 사실은 모두 macOS 와 codex 0.177.3 한 대의 결과다. 다른 OS 에서는 파일 차단 방식과 시점이 다르다."
    evidence:
      - url: "https://learn.chatgpt.com/docs/permissions.md"
        supports: current
        claim: "Linux · WSL · Windows 에서는 차단 패턴에 맞는 파일을 명령이 시작될 때 한 번만 모은다. 그 뒤에 생긴 파일은 그 프로세스에서 막히지 않는다."
        touches: []
        decides: [OQ3, OQ8]
        source_kind: primary
        checked_at: 2026-12-24
        certainty: confirmed

failure_modes:
  - mode: "프로필을 걸었는데 조용히 꺼진 채 리뷰가 돈다."
    trigger: "사용자의 config.toml 이나 codex_profile 로 고른 설정에 sandbox_mode 가 있다. 또는 러너가 -s 를 남겨 둔 채 권한 프로필을 더한다. 그 밖에 옛 판에서는 차단이 무시된 적이 있다."
    evidence:
      - url: "https://learn.chatgpt.com/docs/permissions.md"
        supports: current
        claim: "sandbox_mode 나 --sandbox 가 있으면 default_permissions 대신 옛 설정을 쓴다."
        touches: []
        decides: [OQ3]
        source_kind: primary
        checked_at: 2026-12-24
        certainty: confirmed
      - url: "https://github.com/openai/codex/issues/40555"
        supports: current
        claim: "macOS 0.149.1 에서 읽기 차단이 켜졌다고 기록됐는데 실제로는 읽혔다. 0.172.0 에서는 막혀 닫혔다. 옛 판을 쓰는 설치자에게는 「설정됨」이 「막힘」이 아니다."
        touches: []
        decides: [OQ3, OQ8]
        source_kind: primary
        version: "0.149.1 재현, 0.172.0 정상"
        certainty: confirmed

  - mode: "복사본 자리를 잘못 고르면 git 이나 node 가 깨지거나, 공용 임시 폴더가 열린 채로 남는다."
    trigger: "막은 폴더 아래에 복사본을 둔다. 또는 /tmp 쪽을 막았다고 믿는다."
    evidence:
      - url: "https://github.com/openai/codex/issues/65298"
        supports: current
        claim: "macOS 에서 작업 폴더를 품은 상위 폴더를 막으면 node 와 git 이 EPERM 으로 실패한다. 0.173.0 에서 보고됐고 열려 있다."
        touches: []
        decides: [OQ4]
        source_kind: primary
        version: "0.173.0"
        certainty: confirmed
      - url: "https://github.com/openai/codex/issues/32395"
        supports: current
        claim: "macOS 에서 읽기 전용 프로필이 /tmp 계열 쓰기 차단을 지키지 않는다는 보고가 열려 있다. 사용자별 $TMPDIR 은 막힌다고 한다. 0.177.3 에서 공용 임시 폴더가 막힌 것을 확인했다면 이 보고와 다르니 /tmp · /var/tmp 를 각각 재 볼 가치가 있다."
        touches: []
        decides: [OQ4]
        source_kind: primary
        version: "0.144~0.155"
        certainty: uncertain

  - mode: "herdr 의 done 을 리뷰 성공으로 읽어, 하지 않은 리뷰가 통과로 들어간다."
    trigger: "이어 보낸 말을 codex 가 지시로 받지 않았는데 done 이 됐다(이미 관측됨). 또는 신뢰 · 한도 · 로그인 창에 멈췄는데 기다림에 끝이 없다. 상태는 프로그램이 스스로 알린 것이고 일을 마쳤다는 증거가 아니다."
    evidence:
      - url: "https://herdr.dev/core/"
        supports: current
        claim: "터미널 상태는 안의 프로그램이 알린 값(OSC 7501)에서 온다. 공식 예시는 agent 가 hc send 로 끝을 알리게 하는데, 확인한 사실대로면 샌드박스 안에서는 이 길이 막힌다. 이 쪽에는 기다림의 기본 시간 제한이 적혀 있지 않다."
        touches: []
        decides: [OQ7]
        source_kind: primary
        checked_at: 2026-12-24
        certainty: confirmed

  - mode: "권한을 푼 뒤 돌지 못하는 리뷰가 더 늘어, 넓힌 능력이 거의 쓰이지 않는다."
    trigger: "디스크 전체를 읽고, 웹을 찾고, 테스트까지 돌리는 리뷰는 맥락이 커지고 오래 돈다. 이미 629번 중 362번이 한도로 끝났다. 실행 전에 잔량이 있어도 도중에 끊길 수 있다."
    evidence:
      - url: "https://learn.chatgpt.com/docs/pricing.md"
        supports: current
        claim: "맥락이 큰 긴 세션은 메시지당 사용량이 뚜렷이 늘고 도구 사용도 영향을 준다. 로컬에서 도는 리뷰는 일반 한도에서 나간다."
        touches: []
        decides: [OQ5]
        source_kind: primary
        checked_at: 2026-12-24
        certainty: confirmed

  - mode: "codex 가 디스크에서 읽은 값이 PR 댓글로 나간다."
    trigger: "지적 글에 리뷰 대상 밖의 값이 실리고, 그것이 이해글로 옮겨진다. 게시 전 비밀 검사는 변경 안의 글과 대조하므로 밖에서 온 낯선 값은 알려진 꼴만 잡는다(RC4). 지시문은 비밀값을 옮기지 말라고 하지만 장치는 아니다."
    evidence: []

confidence: 0.8

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "| 다른 모델(codex) | 이 플러그인 `scripts/` 의 있는 codex 러너로만 부른다. 새 길을 짓지 않는다 |"
    line: 14
    claim: "herdr 이동과 정면으로 부딪치는 규칙이 이미 있다. 같은 표에서 품질 게이트 담당자는 하위 agent 로 돈다. herdr 가 있는지는 리더 세션의 $HC_TERMINAL_ID 와 hc 명령으로 판정하므로(17줄), 하위 agent 안에서 도는 codex 리뷰에 같은 판정이 맞는지는 정해져 있지 않다."
    touches: []
    decides: [OQ8]
  - id: RC2
    path: "plugins/quality-gates/tests/test_sandbox_enforced.sh"
    anchor: "`-s read-only`는 Law 2 codex 격리의 유일한 기둥이다. 인자화·완화 금지."
    line: 13
    claim: "이 테스트는 모든 codex 호출의 실제 인자에 -s read-only 가 있어야 통과한다. 그런데 문서상 --sandbox 를 남기면 권한 프로필이 무시된다. 테스트를 두면 새 권한이 꺼지고, 지우면 codex 쓰기를 막는 이 확인이 사라진다. 대신할 확인을 함께 정해야 한다."
    touches: []
    decides: [OQ3, OQ6]
  - id: RC3
    path: "shared/codex/runner_common.sh"
    anchor: "codex_profile_name"
    line: 118
    claim: "사람이 고른 codex 프로필 이름을 -p 로 넘긴다. 옛 [profiles.<이름>] 표와 새 설정 파일이 있는지는 보지만, 그 안에 sandbox_mode 가 있는지는 보지 않는다. 그런 프로필이면 권한 프로필이 무시된다."
    touches: []
    decides: [OQ3]
  - id: RC4
    path: "plugins/quality-gates/scripts/secret-scan.py"
    anchor: "_high_entropy_in_corpus"
    line: 78
    claim: "알려진 꼴이 아닌 고엔트로피 값은 corpus 에 있을 때만 막는다. corpus 는 이 변경의 커밋 · diff · 바뀐 파일이고(publish-comment.sh build_corpus), 변경 밖에서 읽은 것은 범위 밖이라고 적혀 있다. 디스크를 넓게 읽는 리뷰어에게는 이 빈틈이 커진다."
    touches: []
    decides: [OQ3]
  - id: RC5
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "kill switch가 없는 이유: 이미 OFF라 끌 것이 없다"
    line: 248
    claim: "코드 리뷰는 웹을 명시적으로 끄고 있고, 그래서 웹만 끄는 스위치가 없다. 웹을 켜면 설치자에게 남는 것은 codex 전체를 끄는 스위치뿐이다. 반면 문서 리뷰는 DEVBREW_SPEC_DISTILL_DISABLE_WEB 을 듣고, brief 프로필에서는 이미 live 검색을 켠다."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "plugins/quality-gates/scripts/build_codex_prompt.py"
    anchor: "Do not output any text after the closing fence."
    line: 101
    claim: "지금 형식은 프롬프트 문구로 요구한 펜스 JSON 하나다. 러너에 --output-schema 는 없다. 같은 프롬프트가 읽기 전용이라고도 말하므로(54–55줄) 형식과 권한의 영향이 섞여 있다."
    touches: []
    decides: [OQ2]
  - id: RC7
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "codex 결과 판정 (러너가 돌고 난 뒤)"
    line: 651
    claim: "실패를 통과로 치지 않는 규칙은 결과 파일의 meta.codex_failed: false 를 실제로 읽는 데 달려 있다. 파일이 없거나, 비었거나, 키가 없으면 성능 저하로 알린다. 자유 글이나 herdr 상태로 바꾸면 이 표시를 누가 어떤 근거로 쓰는지가 빈다. 문서 리뷰(docreview_route.py 406줄)도 같은 키를 읽고, 이번 라운드 시작보다 오래된 파일은 버린다."
    touches: []
    decides: [OQ2, OQ6]
```

**확인하지 못한 것**
- 신뢰한 폴더의 `sandbox_mode` 가 0.177.3 에서 실제로 권한 프로필을 끄는지. 위 추론의 핵심이라 가장 먼저 재 볼 것이다.
- 신뢰한 프로젝트의 MCP 서버가 codex 샌드박스 안에서 도는지. 읽은 글들은 밝히지 않는다.
- 대화형 codex 가 출력 스키마를 받는지.
- 지금의 `-s read-only` 가 이미 디스크 전체 읽기를 허용하는지. 그렇다면 「디스크 읽기를 연다」는 새 변화가 아니고, 실제로 새로 열리는 것은 쓰기와 코드 리뷰의 웹이다.

**framing 에서 고칠 사실 하나**
- 「herdr.dev 는 다른 옛 도구」라는 구분은 주소로는 맞지 않는다. herdr-core(`hc`)의 공식 쪽도 https://herdr.dev/core/ 에 있고, 옛 터미널 도구 문서는 herdr.dev/tui 아래에 있다. 설계문서에는 주소가 아니라 명령 이름 `hc` 로 가르는 편이 정확하다.

**근거의 한계**
- 웹 내용은 요약 도구를 거쳐 읽었다. 문서에 인용할 문장은 원문에서 다시 확인해야 한다.
- 이 보고는 위험만 낸다. herdr 를 고른 결정을 되돌리자는 뜻이 아니다.

~~~~

### 조사 10 — orchestrator · R2 · 묶음 8
- 확인 RC27 — 반증 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — 조사 9 의 추론(신뢰한 레포의 `sandbox_mode` 한 줄이 권한 프로필을 끈다)은 codex-cli 0.177.3 에서 맞지 않았다. `codex debug prompt-input` 으로 쟀다: `-c` 로 준 프로필이 있으면 workspace-write 그대로였다. 프로필을 주지 않은 대조는 danger-full-access 가 되었다
- 확인 RC28 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`project_doc_max_bytes=0` — 신뢰한 레포의 `.codex/config.toml` 에 적힌 `developer_instructions` 는 codex 지시에 그대로 실린다. 신뢰하지 않음이면 실리지 않는다. `project_doc_max_bytes=0` 은 이것을 막지 않는다
- 확인 RC29 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — 신뢰하지 않음(표 꼴)으로 띄워도 「Open restricted」 창에서 멈춘다(`startup/trust` blocked). 새 판이 있으면 업데이트 질문에서도 멈춘다(`startup/update` blocked) — `check_for_update_on_startup=false` 로 사라졌다. 두 창 모두 `status` 는 비어 있었다
- 확인 RC30 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`-C "$PROJECT_DIR"` — 복사본에서 `git sparse-checkout set --no-cone '/*' '!.codex/' '!.agents/'` 로 두 폴더를 빼고 신뢰함으로 재면 레포가 심은 지시문과 스킬 이름이 모두 사라졌다(빼지 않은 대조에서는 둘 다 실렸다). git status 는 깨끗하고 파일은 `git show` 로 읽힌다. 개인 스킬은 그대로 실린다

### 조사 11 — orchestrator · R2 · 묶음 9
- 확인 RC31 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-inputs/truth/truth.json#`A-pr388` — 같은 범위(#388, 알려진 결함 11개)를 `codex exec` 로 한 번씩 돌렸다(codex-cli 0.177.3, 오늘 17:12). 지금 형식 · 읽기 전용: 9개(그중 A388-4 는 부분), 210초, 입력 2.69M 토큰. 자유 형식 · 복사본 쓰기: 7개, 500초, 입력 8.78M 토큰. 맞춤 판정은 본체가 형식을 아는 채로 했다
- 확인 RC32 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-inputs/match/tally-codex.json#`C-pr388` — 12월 19일의 지금 형식 실행은 같은 범위에서 7개를 맞췄다. 지금 형식끼리도 7과 9로 갈리므로 RC31 의 차이로 형식의 우열을 가르지 못한다. 정답은 지금 형식을 포함한 옛 구성이 잡은 것이라 지금 형식에 유리하다
- 확인 RC33 — 확인 — plugins/quality-gates/scripts/build_codex_prompt.py#`Do not output any text after the closing fence.` — 자유 형식은 테스트와 재현을 실제로 돌리고(명령 42번, 지금 형식 18번), 막을 것 5행과 덜 급한 것 8행을 나눴다. 지금 형식은 13개 가운데 12개를 막는 등급으로 냈다. 자유 형식만 낸 지적이 있고(예: 설정 오류 사유가 stdout 으로 나오는 계약) 참인지는 따로 확인하지 않았다
- 확인 RC34 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — 세션 기록의 한도 수치로 나누면 5시간 한도에서 지금 형식은 약 15–18%, 자유 형식은 약 29–32% 를 썼다(두 실행이 겹쳐 돌아 몫은 어림값). 17:21 에 52% 를 썼고 22:08 에 풀린다. 같은 시간에 다른 세션의 머지 전 리뷰도 codex 를 썼다
- 비교 둘(#396 · #370)은 돌리지 않았다 — 하나를 더 돌리면 남은 한도가 거의 없어져 다른 세션의 머지 전 리뷰가 막힌다(기록의 Q7: 코드 리뷰 먼저)

### 조사 12 — orchestrator · R3 · 묶음 10
- 확인 RC35 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`codex exec - \` — 가짜 값을 넣은 `PROBE_API_KEY` · `PROBE_TOKEN` · `PROBE_PLAIN` 으로 codex 에게 `env` 를 돌리게 했다(codex-cli 0.177.3, 세 번). 기본값은 셋 다 보였고, `-c shell_environment_policy.ignore_default_excludes=false` 는 KEY · TOKEN 이름 둘만 빠졌고, `-c shell_environment_policy.inherit="core"` 는 셋 다 빠졌다. 이름이 평범한 비밀은 앞의 설정으로는 남는다

### 조사 13 — steelman-builder · R3 · 묶음 11
~~~~
```yaml
case_for_alternative:
  statement: "`codex exec` 를 유지하고 형식 · 권한 제약만 같은 만큼 푼다. 지켜보고 싶으면 그 `codex exec` 를 herdr 터미널 안에서 돌린다."
  strongest: |
    goal 의 세 물음(낡았나 · 형식이 가두나 · 권한이 억제하나)에 herdr 없이 답이 나온다.
    - 억제한 것은 `codex exec` 가 아니라 우리가 넘긴 인자와 프롬프트다. 자유 글 · 복사본 쓰기 · 테스트 42번 실행은 이미 `codex exec` 로 나온 결과다(기록의 RC31 · RC33). 이어 묻기는 `codex exec resume`, 지켜보기는 `--json` 과 herdr 터미널로 된다.
    - 안 풀 것 넷 가운데 권한 프로필 · 환경 변수 차단 · 앱 끄기는 두 길이 같은 설정을 쓴다. 「실패를 통과로 침」 은 `codex exec` 쪽이 싸다. 종료 코드와 `turn.failed` 가 있고, 지금 추출기가 그것으로 한도 · 인증 실패를 이미 가른다. 가장 잦은 실패가 한도(629번 중 362번)라 이 차이가 크다.
    - 대화형에서 잰 실패 셋(신뢰 질문에 멈춤 · 업데이트 질문에 멈춤 · 안 한 일이 done)은 대화형 창의 성질이다. `codex exec` 는 신뢰하지 않은 폴더에서 프로젝트 설정을 읽지 않은 채 돈다. 대화형은 신뢰하지 않음으로 띄워도 질문에 멈춰서, 신뢰를 주고 `.codex` 를 복사본에서 빼는 우회가 필요하다(RC29 · RC30).
    - 스크립트용 공식 길이고, herdr 없는 설치자도 모델 다양성을 잃지 않는다.
case_for_current:
  strongest: |
    사용자가 물은 「herdr 담당자 방식」 의 핵심은 사람과 리더가 도는 세션에 끼어들 수 있다는 것이고, `codex exec` 에는 이것이 없다.
    - 도는 중에 방향을 고치는 것은 대화형의 기능이다(Enter 로 지금 턴을 고침). `exec resume` 은 끝난 뒤에만 잇는다. 자유 리뷰 한 번이 500초 · 5시간 한도의 약 30% 이므로, 잘못 가는 리뷰를 중간에 돌리는 값이 전보다 커졌다.
    - herdr-core 공식 쪽의 대표 예가 Claude Code 가 `hc run --bg --name review codex "review …"` 로 codex 리뷰어를 띄우고 `hc wait` 로 기다리는 것이다. 상태는 화면 짐작이 아니라 프로그램이 스스로 알린 값이다. 공식 codex 문서와 어긋난다기보다, 스크립트용 길과 agent 가 agent 를 부리는 길이 따로 있는 것이다.
    - 이 컴퓨터에서 좁은 권한 · 상태 알림 · 결과 파일까지 됐고(RC22), 시작 질문 둘은 설정으로 사라졌다(RC23 · RC29). 안 한 일이 done 이 된 실행은 누구 말을 따를지 첫 글에 적지 않은 것이었다. 이 레포의 세션 꼬리에는 그 문장이 이미 있다.
    - 지휘 문서의 세션 규칙(과제는 파일로 · 결과는 파일로 · 상태는 근거가 아님)을 그대로 쓰므로 codex 만의 특별한 통로가 하나 줄어든다. 사용자는 `codex exec` 추천을 보고도 이 길을 골랐다(S2).
premise_refutation:
  hits: [P2]
  why: |
    P2 의 일부만 반증된다. P2 는 대화형이 `codex exec` 「보다 덜 억제한다」 고 하고 근거로 셋을 든다.
    - 「자유롭게 답하고」: docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md 의 「확인 RC31」 · 「확인 RC33」 과 충돌한다. 자유 글 · 복사본 쓰기 · 명령 42번은 `codex exec` 로 돌린 실행이다. 두 길의 차이가 아니라 프롬프트와 권한의 차이다.
    - 「이어 물을 수 있다」: https://learn.chatgpt.com/docs/non-interactive-mode.md 의 `codex exec resume <SESSION_ID>` 와 충돌한다. `codex exec` 도 이어 묻는다. 오히려 대화형에서 이어 시킨 일은 한 번 무시됐다(같은 상태 파일 「확인 RC24」).
    - 남는 것: 도는 중에 방향 고치기와 사람이 그 세션에 직접 말하기. 「지켜보고」 는 `--json` 과 herdr 터미널로 `codex exec` 에서도 되므로 편의의 차이다.
    P1 · P3 · P4 와 직접 충돌하는 근거는 찾지 못했다.
premise_list_challenge: |
  1. P1 은 근거보다 넓게 적혔다. RC22 로 잰 것은 21초짜리 첫 일이다. 실제 크기의 리뷰(RC31, 210초 · 500초)는 둘 다 `codex exec` 로 돌았다. herdr 세션으로 실제 크기의 리뷰를 끝까지 돌린 기록은 없다. 반증은 아니고 확인 안 된 것이다.
  2. 빠진 전제: 「한도 · 인증 · 모델 오류로 끊긴 세션을 완료와 가를 수 있다.」 가장 잦은 실패인데 대화형에서 재지 않았다. 훅은 한도로 멈춘 뒤 `Stop` 이 돌지 않는다는 보고가 열려 있고, 세션 기록의 형식은 안정된 인터페이스가 아니라고 문서가 적는다. P4 의 넷째(실패를 통과로 침)가 여기에 달려 있다.
  3. 빠진 전제: 「리뷰를 부르는 자리에서 `hc` 를 쓸 수 있다.」 지휘 문서는 herdr 유무를 리더 세션 기준으로 정하고, 품질 게이트 담당자는 하위 agent 로 돌린다. 하위 agent 안에서 띄운 codex 의 부모 · 수명 · 정리는 재지 않았다.
  4. P2 는 「대화형 세션은 도는 중에 방향을 고치고 사람이 끼어들 수 있다」 로 좁히는 편이 맞다. 자유 글과 권한 풀기의 이득은 herdr 의 이득으로 적지 않는다.
  5. trigger 가운데 공식 문서 부분은 S2 를 고를 때 이미 조사돼 있었다(조사 2, 라운드 1). S2 뒤에 새로 나온 것은 대화형 실측(RC23 · RC24 · RC29)과 `codex exec` 의 자유 형식 결과(RC31)다. OQ9 를 사용자에게 다시 묻는다면 이 새 사실이 이유다.
  6. herdr 가 없을 때 `codex exec` 로 돌아가는 길은 S6 가 닫았으므로 대안으로 내지 않았다. 그 결과 herdr 없는 설치자의 리뷰에는 모델 다양성이 없다.
  7. 한계: 나는 codex 와 hc 를 돌리지 않았다. 기록의 RC 실측은 상태 파일에 적힌 대로 읽었고 다시 재지 않았다. 웹은 요약 도구를 거쳐 읽었다. `hc wait` 의 종료 코드와 시간 제한은 공개 문서에서 찾지 못했다.
recommendation: refined
refined_takes: |
  - herdr 세션(`codex --no-daemon`)을 리뷰의 길로 둔다. 까닭은 도는 중 방향 고치기와 사람이 끼어들기로 적는다.
  - 완료는 결과 파일로만 판정한다. 이번 실행에서 새로 생긴 파일이고 끝까지 썼다는 표시가 있어야 「돌았다」 다. 없으면 상태가 done 이어도 「돌지 못했다」 다. 지금의 「결과가 확인되지 않으면 통과가 아니다」 판정을 그대로 옮긴다.
  - 기다림에는 시간 제한을 두고, 멈춤 · 시간 초과 · 한도를 「돌지 못했다」 로 알린다.
  - 시작 질문을 없애는 설정, 권한 프로필, 환경 변수 차단, `.codex` · `.agents` 를 뺀 복사본을 띄우는 자리 하나에 모은다.
  - 첫 글에 누구의 말을 따를지 적는다(지휘 문서의 세션 꼬리와 같은 문장).
  - 설계를 굳히기 전에 둘을 잰다: herdr 세션으로 실제 크기의 리뷰 한 번, 한도에 걸린 세션의 모습. 둘째를 완료와 가를 수 없으면 OQ9 를 다시 연다.
refined_drops: |
  - herdr 로 옮기면 억제가 풀린다는 근거(P2 의 자유 글 · 이어 묻기). 억제는 형식 문구와 읽기 전용을 푸는 데서 풀린다.
  - `hc` 의 done 을 리뷰 성공으로 읽는 것.
  - 이어 묻기를 리뷰의 필수 걸음으로 두는 것. 첫 글 하나로 끝나게 하고 이어 묻기는 필요할 때만 쓴다.
  - codex 가 `hc send` 로 끝을 알리는 공식 예의 꼴. 샌드박스 안에서는 `hc` 가 막힌다(RC25).
evidence:
  - url: "https://learn.chatgpt.com/docs/non-interactive-mode.md"
    supports: alternative
    claim: "codex exec 는 CI · 머지 전 검사 · 예약 작업처럼 스크립트에서 부르는 길이다. resume 으로 앞 실행을 잇고(작업 폴더와 샌드박스 권한을 물려받음), --json 은 turn.completed · turn.failed 를 내며, -o 는 마지막 글을 파일에 쓴다. 프로젝트 설정과 프로젝트 MCP 서버는 신뢰한 프로젝트에서만 읽힌다."
    touches: [P2, P4]
    decides: [OQ9, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://www.developersdigest.tech/blog/codex-cli-0-169-exec-trust-side-chats-2026"
    supports: alternative
    claim: "0.169.0 부터 codex exec 는 쓰기 샌드박스를 주어도 신뢰하지 않은 폴더의 프로젝트 설정 · MCP 서버를 끈 채로 둔다(릴리스 글 인용). 글쓴이의 실행은 로그인에서 멈춰 모델 쪽 동작은 확인하지 못했다."
    touches: [P4]
    decides: [OQ3, OQ9]
    source_kind: secondary
    checked_at: "2026-12-24"
    version: "0.169.0"
    certainty: uncertain
  - url: "https://herdr.dev/core/"
    supports: current
    claim: "herdr-core 공식 쪽의 예가 Claude Code 가 `hc run --bg --name review codex \"review … Done: hc send $HC_TERMINAL_ID\"` 로 codex 리뷰어를 띄우고 `hc wait review` 로 기다리는 것이다. 상태는 프로그램이 OSC 7501 로 알린 값이고 화면을 읽어 짐작하지 않는다."
    touches: [P1]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-core"
    supports: both
    claim: "프로그램이 working · done · blocked · error 를 스스로 알리면 herdr-core 는 그대로 저장하고, 알리지 않는 프로그램에는 상태가 없다. 띄운 agent 는 기본으로 부모와 함께 끝난다. 이 쪽에는 `hc wait` 의 종료 코드 설명이 없다."
    touches: [P1, P4]
    decides: [OQ9, OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/prompting.md"
    supports: current
    claim: "codex CLI 에서 Enter 는 도는 턴의 방향을 고치고 Tab 은 다음 턴에 줄 세운다. 도는 중에 방향을 고치는 것이 대화형에 남는 고유한 이득이다."
    touches: [P2]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/app-server.md"
    supports: alternative
    claim: "자동화 · CI 에는 Codex SDK 를 쓰라고 안내한다. app-server 의 turn/completed 는 completed · interrupted · failed 셋 중 하나를 준다. 기계가 읽는 끝 상태는 프로그램용 길에 문서로 있다."
    touches: [P4]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://github.com/openai/codex/issues/21160"
    supports: alternative
    claim: "한도로 멈추면 Stop 훅이 돌지 않는다는 이슈가 열려 있고, 2026년 10월에는 용량 오류에서도 같다는 댓글이 있다. 세션이 끝났는지를 훅으로만 보면 한도로 끊긴 리뷰를 놓칠 수 있다."
    touches: [P4]
    decides: [OQ3, OQ9]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://hackernoon.com/how-i-made-codex-cli-resume-itself-after-hitting-a-usage-limit"
    supports: current
    claim: "대화형 세션도 세션 기록의 task_complete 와 그 오류의 usage_limit_exceeded 로 한도에 끊긴 턴을 가른 실제 사례가 있다. 한 개발자의 글이고 공식 문서가 아니다."
    touches: [P4]
    decides: [OQ3, OQ9]
    source_kind: secondary
    checked_at: "2026-12-24"
    certainty: uncertain
  - url: "https://learn.chatgpt.com/docs/hooks.md"
    supports: alternative
    claim: "세션 기록의 형식은 훅이 기댈 안정된 인터페이스가 아니고 바뀔 수 있다. 세션 기록으로 완료 · 한도를 가르면 codex 판이 바뀔 때 깨질 수 있다."
    touches: [P4]
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/permissions.md"
    supports: both
    claim: "권한 프로필은 폴더별 읽기 · 쓰기 · 차단과 명령의 네트워크를 정하고, 작업 폴더의 .git · .agents · .codex · .aws 는 기본으로 읽기 전용이다. 이 쪽은 codex exec 를 따로 말하지 않는다. 두 길에서 같은 프로필이 먹었다는 것은 이 컴퓨터의 실측(RC22 와 codex exec 500초 실행)이 근거다."
    touches: [P4]
    decides: [OQ3, OQ4]
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2408.02442"
    supports: both
    claim: "형식 제약이 엄할수록 추론 성능이 떨어진다는 연구다. 자유 글을 고른 S5 를 받쳐 주지만 대화형과 codex exec 를 가르지는 않는다. 코드 리뷰를 잰 것이 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-24"
    certainty: uncertain
repo_claims:
  - id: RC36
    path: "docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md"
    anchor: "확인 RC31"
    line: 1913
    claim: "실제 크기의 리뷰 비교 둘(지금 형식 210초 · 자유 형식 500초)은 모두 `codex exec` 로 돌았다. 자유 글과 복사본 쓰기가 `codex exec` 에서 이미 됐다는 기록이다."
    touches: [P1, P2]
    decides: [OQ9]
  - id: RC37
    path: "docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md"
    anchor: "확인 RC22"
    line: 1628
    claim: "herdr 세션 실측은 버릴 레포에서 21초에 끝난 첫 일이다. 좁은 권한 · 상태 알림 · 결과 파일은 확인됐고, 실제 크기의 리뷰를 끝까지 돌린 기록은 아니다."
    touches: [P1]
    decides: [OQ9]
  - id: RC38
    path: "docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md"
    anchor: "362번은 `usage_limit_exceeded` 로 결과 없이 끝났고"
    line: 164
    claim: "이 컴퓨터의 리뷰 실행 629번 가운데 362번이 한도로 끝났다. 가장 잦은 실패인데, 대화형 세션이 한도에 걸렸을 때의 모습은 상태 파일의 herdr 실측(RC22–RC25 · RC29)에 없다."
    touches: [P4]
    decides: [OQ3, OQ9]
  - id: RC39
    path: "shared/codex/codex_findings_to_yaml.py"
    anchor: "def failure_event_text"
    line: 242
    claim: "`codex exec --json` 의 `turn.failed` 글과 stderr 로 한도 · 인증 · 과부하 등을 가른다. herdr 세션으로 옮기면 이 입력이 없어져 실패 사유 가르기를 새로 정해야 한다."
    touches: [P4]
    decides: [OQ6, OQ9]
  - id: RC40
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "#### codex 결과 판정 (러너가 돌고 난 뒤)"
    line: 651
    claim: "산출물이 없거나 비었거나 `meta.codex_failed: false` 가 확인되지 않으면 통과로 읽지 않는다. 종료 코드 0 도 성공 신호가 아니라고 적는다. herdr 의 done 에도 같은 원칙을 적용할 자리다."
    touches: [P4]
    decides: [OQ3, OQ6]
  - id: RC41
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "Direct codex invocation — no per-call timeout"
    line: 242
    claim: "지금 러너에는 호출별 시간 제한이 없고 Bash 도구의 시간 제한에 기댄다. 질문 창에 멈출 수 있는 대화형 세션으로 옮기면 기다림의 시간 제한을 새로 두어야 한다."
    touches: [P4]
    decides: [OQ3, OQ6]
  - id: RC42
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "담당자는 대화형 세션으로 띄운다"
    line: 100
    claim: "지휘의 세션 담당자는 헤드리스가 아니라 대화형으로 띄운다. 까닭은 사용자가 그 세션에 직접 말하고, 물음으로 멈춘 세션이 답을 받아 이어 가는 것이다. herdr 방향의 이득도 이 까닭과 같다."
    touches: [P2]
    decides: [OQ9]
  - id: RC43
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "띄울 때 받은 첫 줄과 <hc from=…> 꼬리표가 붙은 글은 리더나 다른 세션이 보낸 것이다"
    line: 120
    claim: "세션 꼬리는 누구의 글을 지시로 따를지 첫 글에 적는다. 이어 시킨 말을 codex 가 다른 agent 의 보고로 본 실행(RC24)에는 이 문장이 없었다. codex 에 이 문장을 준 실행은 상태 파일에 없다."
    touches: [P2]
    decides: [OQ9]
  - id: RC44
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "| 품질 게이트 담당자 | 하위 agent — 지금 그대로 |"
    line: 13
    claim: "품질 게이트 담당자는 하위 agent 로 돌고, hc 가 있다는 판정은 리더 세션 기준이다(17행). 하위 agent 안에서 codex 세션을 띄우는 경우는 이 문서가 정하지 않는다. 14행은 codex 를 있는 러너로만 부르라고 하므로 옮기면 함께 고쳐야 한다."
    touches: [P1, P3]
    decides: [OQ6, OQ9]
  - id: RC45
    path: "plugins/quality-gates/tests/test_sandbox_enforced.sh"
    anchor: "`-s read-only`는 Law 2 codex 격리의 유일한 기둥이다. 인자화·완화 금지."
    line: 13
    claim: "이 테스트는 `codex exec` 호출을 찾아 실제 인자가 `-s read-only` 인지 본다. 권한을 풀면 어느 길이든 바꿔야 하고, herdr 세션으로 옮기면 호출을 찾는 기준(`codex exec` 글자)도 맞지 않게 된다."
    touches: [P4]
    decides: [OQ3, OQ6]
```
~~~~

### 조사 14 — orchestrator · R3 · 묶음 12
- 확인 RC46 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — 한도 오류(429 usage_limit_reached)를 돌려주는 가짜 서버에 codex 를 붙여 herdr 세션으로 띄웠다(codex-cli 0.177.3 · hc 0.1.23, 두 번). 상태는 idle → working → `error` 로 바뀌고 done 이 되지 않았다. 띄운 쪽에는 「hit an error」 알림이 왔다. `hc wait` 는 이때도 종료 코드 0 이고, 사유는 JSON 의 `status: error` 에만 있다. 진짜 서버의 한도 오류로는 재지 않았다
- 확인 RC47 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`다른 모델(codex)` — 띄우자마자 `hc wait` 를 부르면 일을 시작하기 전의 idle 을 보고 1초 만에 돌아온다(turn 0). turn 이 1 이상인지와 결과 파일을 함께 봐야 한다. `hc wait` 의 기본 시간 제한은 180초다(`hc wait --help`)
- 확인 RC36 — 확인 — docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md#`확인 RC31` — 주장과 일치
- 확인 RC37 — 확인 — docs/superpowers/intent/2026-12-24-codex-dispatch-check-brief-context.state.md#`확인 RC22` — 주장과 일치
- 확인 RC38 — 확인 — docs/superpowers/intent/2026-12-24-codex-dispatch-check-intent.md#`usage_limit_exceeded` — 주장과 일치. 빠졌던 한도 세션은 RC46 에서 쟀다
- 확인 RC39 — 확인 — shared/codex/codex_findings_to_yaml.py#`def failure_event_text` — 주장과 일치
- 확인 RC40 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`codex 결과 판정` — 주장과 일치
- 확인 RC41 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#`no per-call timeout` — 주장과 일치
- 확인 RC42 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`담당자는 대화형 세션으로 띄운다` — 주장과 일치
- 확인 RC43 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`꼬리표가 붙은 글은` — 주장과 일치
- 확인 RC44 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#`| 품질 게이트 담당자 |` — 주장과 일치
- 확인 RC45 — 확인 — plugins/quality-gates/tests/test_sandbox_enforced.sh#`Law 2 codex 격리의 유일한 기둥` — 주장과 일치

### 조사 15 — repo-researcher · R3 · 묶음 11
~~~~
레포 절대 루트: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/codex-dispatch-check` (아래 path 는 모두 이 루트 기준)

방법과 한계
- Grep · Glob · Read 로만 조사했다. 테스트와 codex 는 실행하지 않았고 파일도 바꾸지 않았다.
- `[일부]` 는 본문 전체가 아니라 codex 가 나오는 줄이나 머리 주석만 본 항목이다.
- 묶음 항목은 path 에 대표 파일 하나를 두고 나머지 이름을 claim 에 적었다. V1 로 확인할 때는 파일마다 봐야 한다.
- 링크와 사본의 구분은 Grep 이 링크를 건너뛴 결과와 `copy-of` 머리 줄, 테스트 주석으로 판단했다. git 인덱스의 mode 는 직접 보지 못했다.

```yaml
repo_claims:
  # ── (가) codex 를 실제로 부르는 스크립트와 부르는 자리 ──
  - id: RC1
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "codex exec - \\"
    line: 251
    claim: "코드 리뷰 러너(qg 고유 파일, 링크 아님). 먼저 project_dir 로 cd 한다(162). 인자는 -C $PROJECT_DIR, -s read-only, 선택 -p, project_doc_max_bytes=0, 웹 off 두 키, --json 이고 프롬프트는 stdin 이다. 시간 제한은 없다."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC2
    path: "plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh"
    anchor: "codex exec - \\"
    line: 151
    claim: "비코드 산출물 러너(qg 고유 파일). codex 인자는 RC1 과 같다. 실패 처리(emit_fail · _degrade_if_empty)를 자체로 갖고, 결과는 평면 YAML 이다."
    touches: []
    decides: [OQ3, OQ4, OQ6]
  - id: RC3
    path: "shared/docreview/scripts/run_docreview_codex_reviewer.sh"
    anchor: "codex exec - \\"
    line: 489
    claim: "문서 리뷰 러너의 정본. plugins/{quality-gates,spec-distill}/scripts/ 에는 심볼릭 링크로 실린다. -C · -s read-only · project_doc_max_bytes=0 · --json 을 쓴다. 프로필이 web: true 이고 DEVBREW_SPEC_DISTILL_DISABLE_WEB 이 1 이 아니면 웹이 live 로 켜진다(472-479)."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC4
    path: "plugins/quality-gates/tests/spike/test_codex_json_extraction.sh"
    anchor: "\"$TIMEOUT_CMD\" 600 codex exec - \\"
    line: 98
    claim: "실제 codex 를 최대 3번 부르는 수동 spike 로, 제품 경로가 아니다. -C 는 레포 루트, -s read-only 다. project_doc_max_bytes 는 싣지 않는다. 통과하면 추적되는 fixtures/codex_jsonl_sample.json 을 덮어쓴다."
    touches: []
    decides: [OQ6]
  - id: RC5
    path: "shared/codex/detect_codex.sh"
    anchor: "codex_available"
    claim: "codex 를 실행하지 않고 쓸 수 있는지만 판정한다(정본, 두 플러그인에 심볼릭 링크). command -v codex, 인증, 끄기 변수를 보고, CODEX_SANDBOX · CODEX_SESSION_ID 가 있으면 codex 안에서 도는 것으로 보고 건너뛴다. 출력 줄은 codex_available · skip_reason · codex_path 다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "다른 전제 각도 — codex"
    line: 592
    claim: "코드 리뷰의 호출 자리. run_codex_reviewer.sh <diff> <project_dir> <산출물> [--range 시작 끝] 을 부른다. 산문으로 적은 게이트라 codex-gate 마커가 없다."
    touches: []
    decides: [OQ4, OQ9]
  - id: RC7
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "run_artifact_codex_reviewer.sh <canonical>"
    line: 235
    claim: "비코드 비평의 호출 자리(산문 게이트). 446 줄은 읽기 전용의 근거로 「codex `-s read-only`」 를 글로 적는다."
    touches: []
    decides: [OQ4]
  - id: RC8
    path: "plugins/spec-distill/skills/spec-review/SKILL.md"
    anchor: "<!-- codex-gate:begin runner=run_docreview_codex_reviewer.sh -->"
    line: 342
    claim: "설계문서 리뷰의 호출 자리. 마커로 감싼 실행 펜스가 러너에 프로필 · 문서 · $(pwd) · $CODEX_YAML 을 넘긴다(427). codex 가 서는 곳은 세션의 현재 폴더다."
    touches: []
    decides: [OQ4]
  - id: RC9
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "bash \"$SD/scripts/run_docreview_codex_reviewer.sh\" \"$PROFILE\" \"$BUNDLE\""
    line: 447
    claim: "brief 리뷰의 호출 자리. 같은 러너에 번들과 $(pwd) 를 넘긴다. 모델이 이유를 적고 codex 를 건너뛰는 갈래(model_skip)가 있다."
    touches: []
    decides: [OQ4]
  - id: RC10
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "4단계 · 5단계"
    line: 19
    claim: "문서 리뷰 엔진의 공통 절차(정본, 두 플러그인 references/ 에 링크). 4단계에서 codex 러너를 부르고 5단계에서 그 YAML 을 prepare-recritic 에 넘긴다."
    touches: []
    decides: []

  # ── (나) 출력을 옮기거나 실패를 판정하는 코드와 글 ──
  - id: RC11
    path: "shared/codex/codex_findings_to_yaml.py"
    anchor: "--emit-keys"
    claim: "공유 추출기(정본, 두 플러그인에 링크). 마지막 agent_message 의 마지막 json 블록에서 findings 를 뽑아 meta.codex_failed 가 든 중첩 YAML 을 낸다. 실패 사유는 auth_error_in_stderr · malformed_json · missing_result · schema_mismatch 이고, turn.failed · error 이벤트로 stderr_kind 를 분류한다."
    touches: []
    decides: [OQ3, OQ6]
  - id: RC12
    path: "shared/codex/codex_jsonl.py"
    anchor: "extract_last_agent_message"
    claim: "codex --json 의 item.completed / agent_message 꼴과 옛 꼴을 읽는 모듈. 두 플러그인에는 링크가 아니라 `# copy-of:` 물리 사본이 있다."
    touches: []
    decides: [OQ6]
  - id: RC13
    path: "plugins/quality-gates/scripts/extract_codex_artifact_yaml.py"
    anchor: "extract_text"
    claim: "산출물 러너 전용 추출기. 같은 JSONL 을 RC12 와 따로 파싱하고 마지막 yaml 블록을 읽는다. 실패는 최상위 codex_failed: true · reason: 으로 적어 RC11 과 스키마가 다르다."
    touches: []
    decides: [OQ6]
  - id: RC14
    path: "shared/codex/runner_common.sh"
    anchor: "codex_extract_or_fallback"
    line: 196
    claim: "러너 공통 함수(_degrade_if_empty · write_failclosed · codex_profile_name). 두 플러그인에는 copy-of 사본이 있다. codex_extract_or_fallback 은 주석(177)이 「부르는 러너가 없고 지우는 것은 별도 PR」 이라고 적은 죽은 함수다."
    touches: []
    decides: [OQ6]
  - id: RC15
    path: "shared/codex/runner_common.sh"
    anchor: "`codex exec ...` 호출 자체는 여기 넣지 않는다."
    line: 187
    claim: "호출을 이 공통 파일로 모으면 스캐너가 사본을 새 러너로 잡아 락이 깨진다고 적는다. 그래서 -s read-only · -C · --json 이 러너마다 리터럴로 반복된다."
    touches: []
    decides: [OQ4, OQ6]
  - id: RC16
    path: "shared/docreview/scripts/docreview_route.py"
    anchor: "cmd_prepare"
    line: 397
    claim: "문서 리뷰 엔진의 소비 자리(정본, 링크 배포). --codex YAML 의 meta.codex_failed 가 없으면 실패로 보고, 이번 라운드 시작보다 오래된 파일도 codex_absent 로 돌린다. 부재는 advisory 「codex 없음 — 모델 다양성 0」(1059)으로 낸다."
    touches: []
    decides: [OQ3]
  - id: RC17
    path: "shared/docreview/scripts/docreview_state.py"
    anchor: "codex 없음 — 모델 다양성 0"
    line: 2213
    claim: "RC16 의 advisory 글자를 정규식으로 찾아 쉬운 말로 바꾼다(2213-2216, 2304-2311). 두 파일이 같은 문자열에 묶여 있다."
    touches: []
    decides: []
  - id: RC18
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "#### codex 결과 판정"
    line: 608
    claim: "코드 리뷰에서는 스크립트가 아니라 모델이 산출물을 판정한다. 파일 없음이나 0바이트는 실패, meta.codex_failed: true 도 실패이고, false 가 실제로 있어야 정상이다. 스트림 이벤트는 판정에 쓰지 않는다고 적는다(608-671)."
    touches: []
    decides: [OQ3]
  - id: RC19
    path: "plugins/quality-gates/scripts/run_codex_reviewer.sh"
    anchor: "{\"codex_failed\": true, \"reason\":"
    line: 159
    claim: "이른 실패(159 · 163 · 168 · 216)는 한 줄 JSON 으로 최상위 codex_failed 를 쓴다. RC18 이 읽는 meta.codex_failed 자리와 꼴이 다르다."
    touches: []
    decides: [OQ3, OQ6]
  - id: RC20
    path: "plugins/quality-gates/scripts/synthesize_artifact_findings.py"
    anchor: "_is_findings_doc"
    line: 96
    claim: "findings 목록이 없는 문서(평면 codex_failed 문서)를 지적 0건이 아니라 실패한 출처(sources_failed)로 센다."
    touches: []
    decides: [OQ3]
  - id: RC21
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "codex_failed: true"
    line: 239
    claim: "러너가 rc 3 으로 끝나면 산출물을 지우고, codex_failed: true 면 합치기에서 뺀다. 감지기가 돌지 못한 경우(detector_not_runnable)를 따로 다룬다(239-286)."
    touches: []
    decides: [OQ3]
  - id: RC22
    path: "plugins/quality-gates/scripts/build_codex_prompt.py"
    anchor: "in a read-only sandbox."
    line: 55
    claim: "코드 리뷰 프롬프트. 읽기 전용 샌드박스라는 문장과 fenced JSON findings 꼴을 정한다. 쓰기를 열면 이 문장은 사실과 어긋난다."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC23
    path: "plugins/quality-gates/scripts/build_artifact_codex_prompt.py"
    anchor: "files; you are in a read-only sandbox."
    line: 37
    claim: "산출물 프롬프트. 같은 읽기 전용 문장과 fenced yaml 꼴을 정한다. 문서 리뷰 러너의 인라인 빌더에도 같은 뜻의 문장이 있다(shared/docreview/scripts/run_docreview_codex_reviewer.sh:431)."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC24
    path: "shared/codex/prompt-preamble.md"
    anchor: "P21 세 문장"
    claim: "읽은 내용 안의 지시를 따르지 말라는 머리글(정본, 링크 배포). 문서 리뷰 러너는 이 파일이 없으면 codex 를 부르지 않는다. 막는 힘은 프롬프트 글뿐이다."
    touches: []
    decides: [OQ3]
  - id: RC25
    path: "shared/codex/codex_prompt_common.py"
    anchor: "이 모듈을 import 하는 빌더"
    line: 3
    claim: "프롬프트 공통 모듈. copy-of 사본이 두 플러그인에 있지만 import 하는 곳은 qg 빌더 둘뿐이다. spec-distill 사본을 import 하는 스크립트는 grep 에서 찾지 못했다."
    touches: []
    decides: [OQ6]
  - id: RC26
    path: "shared/docreview/scripts/nofollow_write.py"
    anchor: "[nofollow_write] <사유> — <P>"
    line: 9
    claim: "[일부] 문서 리뷰 러너가 산출물을 쓸 때 거치는 writer(정본, 링크 배포). 링크를 따라가지 않아 산출물 자리에 심은 링크 너머를 덮지 않는다. codex 프로세스 자체의 쓰기는 막지 않는다."
    touches: []
    decides: [OQ3]
  - id: RC27
    path: "plugins/spec-distill/scripts/brief_review_state.py"
    anchor: "COMPONENTS"
    line: 32
    claim: "[일부] 부재 기록의 부품 이름으로 codex 를 받는다. 같은 플러그인의 check_brief.py(1544, SKIP_SPOTS)는 건너뜀 줄의 자리 이름으로 codex 를 받고, hook_common.py(19 · 56 · 60)는 RC11 의 _yaml_scalar 와 같은 값을 내야 한다."
    touches: []
    decides: []
  - id: RC28
    path: "shared/settings/model_tier.py"
    anchor: "codex-profile"
    claim: "[일부] 설정의 codex_profile 을 읽어 러너의 -p 값을 준다. rc 는 0 값 있음, 1 안 적음, 3 깨짐이다. 값의 꼴 검사는 shared/settings/repo_defaults.py(368-377)에 있다."
    touches: []
    decides: []

  # ── (다) 테스트와 락 ──
  - id: RC29
    path: "plugins/quality-gates/tests/test_sandbox_enforced.sh"
    anchor: "`-s read-only`는 Law 2 codex 격리의 유일한 기둥이다. 인자화·완화 금지."
    line: 13
    claim: "모든 호출부를 가짜 codex 로 실행해 argv 의 -s 다음이 정확히 read-only 인지 보고, 값이 변수여도 실패시킨다. 어느 러너든 쓰기를 열면 이 락이 깨진다."
    touches: []
    decides: [OQ3, OQ4, OQ6]
  - id: RC30
    path: "plugins/quality-gates/tests/test_codex_invocation_contract.sh"
    anchor: "$name: -s read-only 샌드박스 (invocation 실측"
    line: 123
    claim: "실행된 argv 에 -, --json, -s read-only, -C 가 있고 프롬프트가 argv 가 아니라 stdin 에 있는지 본다. -s read-only 검사가 RC29 와 겹친다."
    touches: []
    decides: [OQ4, OQ6]
  - id: RC31
    path: "plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh"
    anchor: "codex invocation 전부가 -s read-only 샌드박스를 유지한다"
    line: 142
    claim: "추론 강도 고정을 금지한다. 여기에 더해 호출 블록의 -s read-only · -C · --json 을 글자로 다시 검사하고 러너 셋의 이름을 고정한다. RC29 · RC30 과 세 번째로 겹친다."
    touches: []
    decides: [OQ4, OQ6]
  - id: RC32
    path: "plugins/quality-gates/tests/lib/codex_observation.sh"
    anchor: "obs_invoke"
    claim: "호출부를 찾아 가짜 codex 로 돌리는 공용 관측기. 찾는 정규식은 codex exec 이고 실행 표는 파일 이름 넷을 고정한다. 표에 없는 러너는 rc 90 이다. RC29 · RC30 · RC36 등이 쓴다."
    touches: []
    decides: [OQ6]
  - id: RC33
    path: "plugins/quality-gates/tests/lib/extract_codex_invocations.py"
    anchor: "codex exec"
    line: 10
    claim: "codex exec 줄을 찾는 두 번째 수집기(Python). test_sandbox_enforced.sh 와 shared/tests/test_runner_disposition.sh 가 쓰고, 자체 테스트 test_extract_codex_invocations.sh 가 `codex exec - -s read-only` 픽스처를 갖는다."
    touches: []
    decides: [OQ6]
  - id: RC34
    path: "shared/tests/test_codex_project_doc_off.sh"
    anchor: "FLAG = \"-c 'project_doc_max_bytes=0'\""
    line: 27
    claim: "테스트가 아닌 모든 codex exec 호출에 이 인자가 정확히 한 번 있어야 한다. 대상 트리의 AGENTS.md 를 지시로 읽지 않게 하는 락이고, 러너 셋을 이름으로 확인한다(149-151)."
    touches: []
    decides: [OQ3]
  - id: RC35
    path: "plugins/quality-gates/tests/test_codex_profile_arg.sh"
    anchor: "`codex exec` 에 `-p <이름>` 을 넘긴다"
    line: 3
    claim: "codex_profile 을 적었을 때만 러너 셋의 argv 에 -p 가 한 번 있고, 추론 강도 인자는 없어야 한다."
    touches: []
    decides: []
  - id: RC36
    path: "plugins/spec-distill/tests/test_web_kill_switch.sh"
    anchor: "expected_posture()"
    line: 84
    claim: "호출부 넷의 웹 설정을 표로 고정하고 argv 의 tools.web_search 와 web_search 값을 양쪽으로 잰다. qg 러너 둘과 spike 는 off, 문서 리뷰 러너는 on 이다. 웹이 켜진 호출부는 끄기 변수로 실제 꺼지는지도 돌려 본다."
    touches: []
    decides: [OQ3, OQ6]
  - id: RC37
    path: "plugins/quality-gates/tests/test_codex_gate_observation.sh"
    anchor: "UNGATED_run_codex_reviewer_sh"
    line: 53
    claim: "SKILL 의 codex-gate 펜스를 잘라 실행해 codex 가 몇 번 불렸는지 센다. 마커 있는 게이트는 최소 2곳이어야 하고, 마커 없는 러너는 이름을 적은 UNGATED 원장에 있어야 한다. 러너나 게이트를 지우거나 옮기면 함께 고쳐야 한다."
    touches: []
    decides: [OQ6]
  - id: RC38
    path: "plugins/quality-gates/tests/test_codex_runner_degrade_contract.sh"
    anchor: "codex 러너의 degrade 계약"
    line: 2
    claim: "[일부] 추출이나 실행이 실패해도 산출물이 0바이트가 아니고 codex_failed: true 가 있으며 옛 내용이 남지 않아야 한다. 핵심 셋은 러너 셋 모두에, 나머지는 run_codex_reviewer.sh 에만 잰다."
    touches: []
    decides: [OQ3, OQ6]
  - id: RC39
    path: "plugins/quality-gates/tests/test_codex_runner_scratch_cleanup.sh"
    anchor: "for r in run_codex_reviewer.sh run_artifact_codex_reviewer.sh run_docreview_codex_reviewer.sh"
    line: 134
    claim: "러너 셋이 정상 · 실패 · 중단 어느 경우에도 임시 작업 폴더를 지우고 aborted_before_completion 을 남기는지 본다. 이름과 인자 꼴을 고정한다. 중단 장치는 shared/tests/abort_trigger.sh 다."
    touches: []
    decides: [OQ6]
  - id: RC40
    path: "shared/tests/test_codex_runner_scratch_trap_order.sh"
    anchor: "순서 불변식 셋"
    line: 2
    claim: "러너 소스의 줄 순서를 글자로 본다. mktemp 대입이 rm 트랩보다, 상대 경로 절대화가 cd \"$PROJECT_DIR\" 보다 앞서야 하고 CLAUDE_PLUGIN_ROOT 에 기본값이 있어야 한다. 서로 다른 러너가 3개 미만이면 실패한다."
    touches: []
    decides: [OQ6]
  - id: RC41
    path: "shared/tests/test_runner_disposition.sh"
    anchor: "EXCLUDED_DECL"
    line: 70
    claim: "러너마다 「**처분**」 줄에 consumer= · fail-open/closed · disclosure= 가 있어야 한다. 모집단은 RC33 이 찾고 spike 하나만 이름으로 뺀다."
    touches: []
    decides: [OQ6]
  - id: RC42
    path: "plugins/quality-gates/tests/test_codex_extractor_positive_marker.sh"
    anchor: "codex_failed: false"
    line: 3
    claim: "[일부] codex exec 를 부르는 러너에서 추출기를 찾아, 깨끗한 표본에 codex_failed: false 를 내는지 본다."
    touches: []
    decides: [OQ3, OQ6]
  - id: RC43
    path: "plugins/quality-gates/tests/test_codex_exit_meta.sh"
    anchor: "stderr_kind"
    line: 3
    claim: "[일부] codex 가 0 아닌 값으로 끝나면 exit_code 와 stderr_kind 가 산출물에 남고 stderr 원문은 남지 않아야 한다. 추출기 둘과 qg 러너 둘을 돌리고, 문서 리뷰 러너는 소스 줄을 글자로 본다(187-188)."
    touches: []
    decides: [OQ3, OQ6]
  - id: RC44
    path: "plugins/quality-gates/tests/test_codex_copies_agree.sh"
    anchor: "사본 갈라짐 **행동** 락"
    line: 2
    claim: "두 플러그인의 감지기가 같은 판정을 내고 각자의 끄기 변수에만 반응하는지, codex_jsonl.py 정본과 사본이 같은 입력을 같게 읽는지, 이름이 같은 가짜 codex 가 최소 5묶음 있는지 본다."
    touches: []
    decides: [OQ6]
  - id: RC45
    path: "shared/tests/test_copy_of_contract.sh"
    anchor: "copy-of"
    claim: "shared/ 정본과 배포본의 관계(링크, 바이트가 같은 사본, 형제 import)를 강제한다. codex-killswitch.conf 의 변수 이름 꼴도 본다. shared/codex 파일을 옮기거나 배포에서 빼면 걸린다."
    touches: []
    decides: [OQ6]
  - id: RC46
    path: "shared/tests/test_docreview_codex.sh"
    anchor: "codex 러너(run_docreview_codex_reviewer.sh)의 배선을 잰다"
    line: 4
    claim: "[일부] 가짜 codex(fixtures/docreview/codex-stub.sh)로 프로필 · 웹 인자 · 출력 키를 잰다. 프로필 꼴이 깨지거나 정답 출처 · 본문 · 머리글이 비면 codex 를 아예 부르지 않아야 한다."
    touches: []
    decides: [OQ3, OQ6]
  - id: RC47
    path: "shared/tests/test_docreview_route.sh"
    anchor: "codex_absent"
    claim: "[일부] route 의 부재 · 오래된 산출물 판정을 fixtures/docreview/ 의 cases.sh 와 codex-r1 · failed · empty-ok · surrogate YAML 로 잰다. test_docreview_mutations.sh 도 이 판정을 다룬다."
    touches: []
    decides: [OQ3]
  - id: RC48
    path: "shared/tests/test_nofollow_write.sh"
    anchor: "공유 러너: writer run 으로 \\$OUTPUT_PATH 를 쓴다"
    line: 558
    claim: "[일부] 문서 리뷰 러너의 산출물 쓰기 줄을 글자로 요구한다. 리뷰 대상 폴더에 같은 이름의 스크립트를 심어도 러너가 그것을 실행하지 않는지도 본다(644-659)."
    touches: []
    decides: [OQ3]
  - id: RC49
    path: "plugins/quality-gates/tests/test_codex_prompt_untrusted_clause.sh"
    anchor: "untrusted-data(P21) 절"
    line: 2
    claim: "[일부] 빌더 둘과 문서 리뷰 러너의 실제 프롬프트에서 P21 문장이 입력 태그보다 앞에 오는지 본다."
    touches: []
    decides: [OQ3]
  - id: RC50
    path: "plugins/quality-gates/tests/test_artifact_codex_reviewer.sh"
    anchor: "read-only instruction present"
    line: 14
    claim: "산출물 프롬프트에 read-only 라는 글자가 있어야 통과한다. 평면 YAML 의 사유(missing_args · extract_failed)와, 여러 블록 중 마지막 yaml 블록을 고르는지도 잰다. 쓰기를 열어 문장을 바꾸면 14줄이 깨진다."
    touches: []
    decides: [OQ4, OQ6]
  - id: RC51
    path: "plugins/quality-gates/tests/test_codex_dispatch_invariant.sh"
    anchor: "run_codex_reviewer.sh"
    claim: "quality-pipeline SKILL 의 문장을 글자로 요구한다. 대상은 「다른 전제 각도 — codex (사용 가능하면 부른다」, regardless of scope, 러너 이름, 없으면 계속한다는 문장이다."
    touches: []
    decides: [OQ6]
  - id: RC52
    path: "plugins/quality-gates/tests/test_codex_result_banner.sh"
    anchor: "^#### codex 결과 판정"
    line: 72
    claim: "[일부] SKILL 의 판정 절에 codex_failed: false 를 읽는다는 글이 있어야 한다. 글자를 요구하는 이웃 테스트는 test_skill_codex_skip_prose.sh(건너뜀 사유 문구), test_v_requirements.sh(56-63), test_skill_bash_allowlist_narrow.sh(러너 이름), test_range_wiring.sh(157 · 180, project_dir 과 --range 글), test_critiquing_artifacts_skill.sh(17 · 60-63 · 108)다."
    touches: []
    decides: [OQ6]
  - id: RC53
    path: "plugins/quality-gates/tests/test_codex_reviewer_frontmatter.sh"
    anchor: "agents/codex-reviewer.md"
    claim: "codex 리뷰어가 agent 파일이 아니라 실행 가능한 스크립트로 있어야 한다. test_worktree.sh(120-126)의 T7 도 agent 파일 부재를 겹쳐 본다."
    touches: []
    decides: [OQ6, OQ9]
  - id: RC54
    path: "plugins/quality-gates/tests/test_findings_parser.sh"
    anchor: "codex_jsonl_sample.json"
    line: 36
    claim: "[일부] 공유 추출기의 입력과 출력 꼴을 잰다. 같은 추출기를 plugins/spec-distill/tests/test_codex_findings_to_yaml.py 가 키 묶음별 바이트까지 재고, test_plain_field_path.sh 는 plain 칸이 두 codex 경로를 지나는지 본다."
    touches: []
    decides: [OQ6]
  - id: RC55
    path: "plugins/quality-gates/tests/test_detect_codex.sh"
    anchor: "codex_available: true"
    line: 21
    claim: "[일부] 감지기의 판정을 경우마다 잰다. 거의 같은 테스트가 plugins/spec-distill/tests/test_detect_codex.sh 에 있고, 사본 일치는 RC44 가 다시 잰다."
    touches: []
    decides: [OQ6]
  - id: RC56
    path: "plugins/quality-gates/tests/test_build_codex_prompt.sh"
    anchor: "codex 프롬프트가 다른 리뷰어와 같은 의도 출처와 기준 블록을 싣는다"
    line: 2
    claim: "[일부] 코드 리뷰 프롬프트의 내용과 칸 경계를 잰다. test_security_reviewer_persona.sh(165-177)는 codex 템플릿의 찾기 문단이 외부 리뷰어 프롬프트와 같은 글자이길 요구한다."
    touches: []
    decides: []
  - id: RC57
    path: "plugins/spec-distill/tests/test_reviewing_brief_residue.sh"
    anchor: "codex 게이트 fence"
    line: 4
    claim: "[일부] brief 쪽 codex 펜스를 잘라 실행해, 건너뛴 라운드에 직전 산출물이 남지 않고 러너 인자 넷이 맞는지 본다. 설계문서 쪽 짝은 test_reviewing_spec_residue.sh 다."
    touches: []
    decides: [OQ3, OQ6]
  - id: RC58
    path: "plugins/spec-distill/tests/test_reviewing_brief_skill.sh"
    anchor: "배선: codex 는 엔진의 단일 러너로 간다"
    line: 248
    claim: "[일부] brief SKILL 의 러너 호출 줄과 CODEX_YAML 자리를 글자로 본다. 비슷하게 묶인 테스트는 test_brief_codex_axes.sh(옛 전용 러너 부재), test_brief_review_meta.sh(게이트 마커 하나), test_reviewing_spec_state_keying.sh, test_reviewing_spec_disclosure.sh, test_reviewing_spec_entry_fence.sh, test_ledger_wiring.sh(764)다."
    touches: []
    decides: [OQ6]
  - id: RC59
    path: "plugins/spec-distill/tests/test_conductor_dispatch_reference.sh"
    anchor: "'있는 codex 러너로만'"
    line: 114
    claim: "[일부] conductor-dispatch.md 에 「다른 모델(codex)」 과 「있는 codex 러너로만」 이라는 글자가 있어야 한다. 이 줄을 바꾸면 함께 고쳐야 한다."
    touches: []
    decides: [OQ6, OQ9]
  - id: RC60
    path: "tools/suite/run-all.sh"
    anchor: "test_*.sh"
    claim: "테스트를 이름 목록이 아니라 find 로 모으고 spike 와 fixtures 를 뺀다. codex 테스트 이름을 고정하지 않아 지우거나 더해도 이 파일은 고칠 필요가 없다."
    touches: []
    decides: [OQ6]
  - id: RC61
    path: "plugins/quality-gates/tests/mocks/capture-codex/codex"
    anchor: "CODEX_CAPTURE_DIR"
    line: 9
    claim: "argv · stdin · cwd 를 적는 가짜 codex 로 RC32 가 쓴다. 다른 가짜는 두 플러그인 tests/mocks/safe-v1/codex, spec-distill 의 mock-codex-valid-json.sh, shared 의 codex-stub.sh 다. 모두 agent_message JSONL 꼴을 흉내 낸다."
    touches: []
    decides: []
  - id: RC62
    path: "shared/tests/test_inline_python_isolated.sh"
    anchor: "run_docreview_codex_reviewer.sh"
    line: 339
    claim: "[일부] 러너 안의 python 이 -I 로 도는지 본다. 이름이나 스위치로 codex 를 다루는 그 밖의 shared 테스트는 test_model_tier_sites.sh(453) · test_entry_preflight.sh · test_switch_tables.sh · test_docreview_profile_schema.sh 다."
    touches: []
    decides: []

  # ── (라) 문서 · 설정 ──
  - id: RC63
    path: "plugins/quality-gates/README.md"
    anchor: "Law 2 (codex 격리)"
    line: 21
    claim: "codex 격리의 근거를 -s read-only 샌드박스와 별도 프로세스 · 다른 모델 계열로 적는다. 비용(139-141), codex_profile(163 · 165), 스위치(405 · 438 · 516 · 522)도 여기 있다."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC64
    path: "docs/plugin-authoring.md"
    anchor: "다른 전제 각도(codex)"
    line: 33
    claim: "레포 규칙 문서도 codex 가 OS 수준 read-only 샌드박스와 별도 프로세스로 Law 1 · 2 를 지킨다고 적는다. 쓰기를 열면 이 문장도 바뀌어야 한다."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC65
    path: "plugins/spec-distill/README.md"
    anchor: "DEVBREW_SPEC_DISTILL_DISABLE_CODEX"
    claim: "[일부] codex CLI 를 선택 의존으로 적고(456) 끄기 변수와 게이트 자리를 설명한다. 이 글은 test_brief_review_meta.sh 와 test_readme_sync.sh 가 글자로 본다."
    touches: []
    decides: []
  - id: RC66
    path: "plugins/quality-gates/scripts/codex-killswitch.conf"
    anchor: "CODEX_KILL_SWITCH_VAR=DEVBREW_QUALITY_GATES_DISABLE_CODEX"
    claim: "감지기가 옆에서 읽는 끄기 변수 이름. spec-distill 의 같은 이름 파일은 DEVBREW_SPEC_DISTILL_DISABLE_CODEX 를 적는다. 링크가 아니라 플러그인마다 다른 파일이다. 두 플러그인의 switches.md 도 이 변수를 적는다."
    touches: []
    decides: []
  - id: RC67
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "다른 모델(codex)"
    line: 14
    claim: "지휘 중 codex 는 「이 플러그인 scripts/ 의 있는 codex 러너로만 부른다. 새 길을 짓지 않는다」 고 정한다. codex 를 herdr 세션으로 옮기는 방향과 부딪힌다."
    touches: []
    decides: [OQ9]
  - id: RC68
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "켜져 있으면 codex 도 돈다는 것이다"
    line: 36
    claim: "지휘 중 qg 는 담당자 하나를 보내 돌리고 codex 는 그 안에서 돈다고 알린다. 마지막 보고에는 codex 가 돌지 못했다는 줄을 글자 그대로 싣게 한다(202)."
    touches: []
    decides: [OQ9]
  - id: RC69
    path: "docs/testing.md"
    anchor: "codex"
    line: 28
    claim: "[일부] codex 를 가짜로 바꿔 시험하는 바깥 경계로 적는다. 배포 방식은 shared/README.md(30), 지운 codex 테스트의 이력은 docs/removed-tests.md 에 있다. codex 를 필수 의존으로 적은 plugin.json 이나 의존 검사는 찾지 못했다."
    touches: []
    decides: []

  # ── (마) 리뷰 트리와 codex 가 서는 폴더 ──
  - id: RC70
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "project_dir"
    line: 58
    claim: "보통 모드의 project_dir 은 시작할 때의 $(pwd) 다. codex 는 사용자의 지금 checkout 에 서고 별도 트리는 없다. 여기서 쓰기를 열면 사용자의 작업 파일이 바로 바뀔 수 있다."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC71
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "\"$QG/scripts/qg-worktree.sh\" create-head"
    line: 135
    claim: "범위 모드는 끝 커밋의 임시 트리를 만들어 project_dir 로 쓴다(128-146). 만들지 못하면 checkout 으로 대신하지 않고 rc 6 으로 멈춘다. 끝날 때 qg-worktree.sh remove 로 지운다(1461-1476)."
    touches: []
    decides: [OQ4]
  - id: RC72
    path: "plugins/quality-gates/scripts/qg-worktree.sh"
    anchor: "make_detached_worktree"
    line: 156
    claim: "트리를 <레포 최상위>/.claude/worktrees/qg-(base|head)-<세션 앞 8자> 에 git worktree add --detach 로 만든다. 별도 클론이 아니라 레포 안의 worktree 라 .git 공통 폴더를 사용자 checkout 과 나눠 쓴다. remove(252-293)는 이 이름 꼴만 지우고 브랜치를 쥔 worktree 는 건드리지 않는다."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC73
    path: "plugins/quality-gates/skills/quality-pipeline/references/differential-test.md"
    anchor: "create-head \"$hc\" \"<session-id>\" --range"
    line: 108
    claim: "차등 테스트는 리뷰 트리와 같은 자리에 같은 끝 커밋으로 트리를 다시 만든다. SKILL 144 도 그렇게 적는다. codex 가 리뷰 트리에 쓴 파일은 이때 사라지므로 HEAD 축 테스트에 섞이지 않는 구조다. 이 결과는 코드를 읽은 추론이고 돌려 보지는 않았다."
    touches: []
    decides: [OQ4]
  - id: RC74
    path: "plugins/quality-gates/scripts/review-diff.sh"
    anchor: "qg-(base|head)-<sid 앞 8자>"
    line: 248
    claim: "리뷰 대상을 모을 때 qg 임시 트리를 이름 꼴로 뺀다(248-296). 새 이름이나 새 자리의 쓰기용 checkout 을 만들면 이 제외 규칙과 맞춰야 한다. 같은 이름 꼴을 qg-worktree.sh 도 쓴다."
    touches: []
    decides: [OQ4]
unanswered: "작업 폴더 쓰기를 열었을 때 codex 샌드박스가 나눠 쓰는 .git 공통 폴더 · 다른 worktree · 네트워크까지 실제로 어디를 막는지는 레포에 측정이 없다. herdr 세션에서 codex 를 돌리는 코드도 찾지 못했다."
```

본체가 볼 점
- `-s read-only` 를 고정하는 테스트는 셋이다(RC29 · RC30 · RC31). 여기에 프롬프트의 read-only 글자를 요구하는 RC50 이 더 있다. 어느 러너든 쓰기를 열면 먼저 깨진다.
- 별도 checkout 은 qg 의 범위 모드에만 있다. 보통 모드와 spec-distill 의 두 자리는 세션의 현재 폴더에서 돈다. artifact-critique 도 별도 checkout 을 만드는 코드를 찾지 못했다.
- 문서 리뷰 러너는 quality-gates 에도 링크돼 있다. 그러나 살펴본 qg skill 둘(quality-pipeline · artifact-critique)에는 이 러너를 부르는 줄이 없었다.
- `docs/superpowers` · `docs/archive` · 두 CHANGELOG 의 codex 언급은 이력으로 보고 항목으로 만들지 않았다.

~~~~

### 조사 16 — orchestrator · R3 · 묶음 13
- 조사 15 의 임시 번호 RC1–RC74 는 이 기록에서 RC101–RC174 로 읽는다. 74개 모두 경로가 있고, 앵커는 RC124 하나를 빼고 그 파일에 있다(스크립트로 대조). 아래 여섯만 구현을 직접 읽었고 나머지는 앵커까지만 봤다
- 확인 RC106 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`다른 전제 각도 — codex` — 주장과 일치
- 확인 RC115 — 확인 — shared/codex/runner_common.sh#`호출 자체는 여기 넣지 않는다` — 주장과 일치. 공통 자리에 모으지 않은 까닭은 테스트의 스캐너다
- 확인 RC124 — 확인 — shared/codex/prompt-preamble.md#`<파일 전체>` — 내용은 주장과 맞고 앵커 「P21 세 문장」 은 조사자가 줄여 쓴 말이다
- 확인 RC129 — 확인 — plugins/quality-gates/tests/test_sandbox_enforced.sh#`Law 2 codex 격리의 유일한 기둥` — 주장과 일치
- 확인 RC170 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#`project_dir=$(pwd)` — 보통 모드의 codex 는 사용자의 실제 작업 폴더에 선다
- 확인 RC172 — 확인 — plugins/quality-gates/scripts/qg-worktree.sh#`make_detached_worktree` — 범위 모드의 트리는 레포 안 worktree 이고 커밋된 상태만 담는다
- 확인 RC173 — 확인 — plugins/quality-gates/scripts/seal-worktree.sh#`워크트리 생성 없이` — 작업 폴더의 수정 · 삭제 · 추적 안 된 파일을 커밋 하나로 묶고, `qg-worktree.sh create-head` 가 그 커밋으로 복사본을 만든다. `differential-test.md` 의 보통 · 토픽 · 범위 갈래가 모두 이 길을 쓴다. 앞 조사가 놓친 것을 brief 리뷰가 짚었다
- 겹침: 열린 PR #528 이 codex 테스트 여럿을, #527 이 quality-gates 를 고치고 있다(2026-12-24)
