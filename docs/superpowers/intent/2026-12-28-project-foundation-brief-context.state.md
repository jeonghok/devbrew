---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-27-project-foundation-intent.md
session_id: 48136a6f-e3ca-45b1-95c1-19ddcccd117c
phase: 1
coverage:
  floor:
    root_problem: {status: closed, evidence: "@S1", reopened: 0, reopen_log: []}
    landscape: {status: closed, evidence: "@S12", reopened: 0, reopen_log: []}
    skepticism: {status: closed, evidence: "@S22", reopened: 0, reopen_log: []}
    blind_spot: {status: closed, evidence: "@S25", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "@S25", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "레포 주장이 나왔다 — 앞선 결정(E3 · Lookout)과의 정합을 여기서 본다", status: closed, evidence: "@S15", reopened: 0, reopen_log: []}
    - {name: lookout_boundary, rationale: "Lookout 에 다른 플러그인이 화면을 더하는 자리가 없다. 새 플러그인과 spec-distill 사이의 몫을 정해야 한다", status: closed, evidence: "@S14", reopened: 0, reopen_log: []}
    - {name: map_drift, rationale: "어긋날 수 있는 것이 코드 · 글 · 그림 셋이고, 로드맵이 나란히 돌 때 누가 언제 지도를 고치는지 정해야 한다", status: closed, evidence: "@S22", reopened: 0, reopen_log: []}
    - {name: two_entries, rationale: "빈 프로젝트와 코드가 있는 프로젝트의 길이 다르고 첫 시험 대상은 뒤의 길만 시험한다", status: closed, evidence: "@S8", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 1, repo_researcher: 3, open_researcher: 4}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage_mapper, round: 1, batch: 1, changed: [OQ2, OQ8], opened: [], summary: "E3 가 시작 전이 아니고 OQ2 · OQ8 에 닿는 사용자 결정이 이미 있다. 파생 차원 여섯 제안"}
    - {n: 2, device: repo_researcher, round: 1, batch: 1, changed: [OQ3, OQ8], opened: [], summary: "herdr 에서 HTML 은 안 되고 SVG 싣기 · 직접 그리기 · 새 세션 띄우기는 형 정의에 있다. Lookout 은 화면이 고정이다"}
    - {n: 3, device: open_researcher, round: 1, batch: 1, changed: [OQ4, OQ5, OQ6, OQ7], opened: [], summary: "최근 모델 안내는 코드에 없는 것만 적으라고 한다. 같은 일을 다 하는 도구는 찾지 못했다"}
    - {n: 4, device: open_researcher, round: 1, batch: 1, changed: [OQ2, OQ3, OQ6, OQ10], opened: [], summary: "모델 하나에서 그림을 뽑는 도구와 어긋남을 막는 방법들의 약점. diagram-design 에는 모델 파일로 자동으로 그리는 길이 없다"}
    - {n: 5, device: open_researcher, round: 1, batch: 1, changed: [OQ1, OQ7], opened: [], summary: "초기 결정 항목 열 묶음 표와 되돌리기 어려움으로 가르는 방법, 제약이 늘면 성능이 떨어진다는 측정"}
    - {n: 6, device: orchestrator, round: 1, batch: 2, changed: [OQ2, OQ8], opened: [], summary: "E3 설계문서를 찾아 읽고 조사 주장을 원문으로 확인"}
    - {n: 7, device: blind_spot_prober, round: 2, batch: 3, changed: [OQ7, OQ9, OQ10, OQ11], opened: [], summary: "위험 열 가지. 다시 열 일이 없음 · 첫 시험이 본래 목적을 시험하지 않음 · 고치는 때가 없어 낡음이 앞의 셋"}
    - {n: 8, device: orchestrator, round: 2, batch: 4, changed: [OQ9, OQ10], opened: [], summary: "위험 조사의 레포 근거와 웹 근거를 원문으로 확인. project-init 을 지운 까닭은 기록에 없다"}
    - {n: 9, device: steelman_builder, round: 6, batch: 5, changed: [OQ7], opened: [], summary: "추천 refined, 전제 충돌 0. 전체 지도는 PR 에서 고치고 만든 모듈의 안쪽 그림은 볼 때 코드에서 다시 그린다. 로드맵을 잡을 때 코드와 견준다"}
    - {n: 10, device: orchestrator, round: 8, batch: 6, changed: [OQ3], opened: [], summary: "E3 가 그림을 herdr 에 싣는 길을 이미 설계했다. 화면 등록은 여전히 고정 목록이다"}
    - {n: 11, device: repo-researcher, round: 8, batch: 7, changed: [OQ12], opened: [], summary: "Lookout 안쪽 구조 첫째 읽기 — 상자 9 · 이어짐 12"}
    - {n: 12, device: repo-researcher, round: 8, batch: 7, changed: [OQ12], opened: [], summary: "Lookout 안쪽 구조 둘째 읽기 — 상자 9 · 이어짐 11. 묶음은 거의 같고 상자 이름은 셋만 같다"}
    - {n: 13, device: open-researcher, round: 8, batch: 7, changed: [OQ9], opened: [OQ13], summary: "플러그인 의존 칸은 자동으로 깔아 주지만 상대가 없거나 꺼지면 선언한 쪽도 켜지지 않는다. 레포의 관례는 이름으로 부르고 없으면 알리고 건너뛰기다"}
    - {n: 14, device: orchestrator, round: 10, batch: 8, changed: [OQ3, OQ9], opened: [], summary: "E3 가 그림의 상자마다 이름표를 붙이고 diagram-design 이 없을 때의 길도 정해 두었다. spec-distill 의 skill 은 다른 플러그인이 부를 수 있다"}
  saturation_log:
    - k: 1
      round: 8
      verdict: not_saturated
      basis: "마지막 묶음(조사 9)이 결정을 바꾸고 OQ12 를 열었다. OQ3 의 실제 동작은 돌려 보지 않았고 OQ9 의 플러그인끼리 잇는 법은 보지 않았다"
      gaps:
        - {kind: confirm, device: repo-researcher, may_change: [OQ12, OQ10, OQ7], look_at: "같은 모듈의 안쪽 구조를 서로 모르는 두 조사자가 따로 읽어 비슷하게 내는지", opens: "안쪽 그림의 상자 이름과 경계를 레포에 적어 둘지"}
        - {kind: explore, device: orchestrator, may_change: [OQ3, OQ9], look_at: "E3 설계문서의 안 읽은 뒷부분과 feature/lookout-roadmap-views 의 화면 코드", opens: "없음"}
        - {kind: explore, device: orchestrator, may_change: [OQ3], look_at: "시험용 mod 로 SVG 표시 · 겹친 누름 영역 · 절대경로를 돌려 보기", opens: "지도를 그림으로 보일지 목록에서 직접 그릴지"}
        - {kind: explore, device: open-researcher, may_change: [OQ9, OQ3], look_at: "한 플러그인이 다른 플러그인에 기대는 공식 방법", opens: "새 플러그인을 spec-distill 없이도 쓸 수 있게 할지"}
      user_choice: null
    - k: 2
      round: 9
      verdict: not_saturated
      basis: "최근 두 묶음(조사 10, 조사 11-13)이 모두 결정을 바꿨고 묶음 7 은 새 결정도 열었다"
      gaps:
        - {kind: explore, device: orchestrator, may_change: [OQ3], look_at: "E3 설계에서 그림의 상자를 무엇으로 알아보는지", opens: "E3 의 그림 약속에 모듈 이름 표시를 더해 달라고 할지"}
        - {kind: explore, device: orchestrator, may_change: [OQ3], look_at: "herdr 창에서 겹쳐 누르기와 직접 그려 누르기를 나란히 해 보기", opens: "그림이 둘이 되는 것을 받아들일지"}
        - {kind: confirm, device: repo-researcher, may_change: [OQ9], look_at: "spec-distill skill 의 disable-model-invocation 값", opens: "없음"}
        - {kind: confirm, device: orchestrator, may_change: [OQ9, OQ13], look_at: "의존 선언을 임시 설정 폴더에서 설치해 보기", opens: "diagram-design 이 없을 때 어떻게 할지"}
        - {kind: confirm, device: repo-researcher, may_change: [OQ12], look_at: "글로 된 모듈을 범위와 상자 수 없이 두 번 그려 견주기", opens: "앞 그림의 상자 이름을 이어받게 할지"}
      user_choice: S28
  open_decisions:
    - id: OQ1
      text: "처음에 정할 것 목록에 무엇을 담고 어떤 모양으로 둘지"
      dimension: landscape
      status: resolved
      resolved_by: S4
    - id: OQ2
      text: "지도의 원본을 무엇으로 두고, 사람이 보는 그림과 에이전트가 읽는 내용이 어긋나지 않게 할지"
      dimension: landscape
      status: resolved
      resolved_by: S2
    - id: OQ3
      text: "도표를 Lookout 에 싣고 전체 지도에서 모듈을 눌러 들어가게 하는 방법"
      dimension: landscape
      status: open
      resolved_by: null
    - id: OQ4
      text: "steering 파일의 자리, 계약의 계층, 에이전트가 읽는 때"
      dimension: landscape
      status: resolved
      resolved_by: S3
    - id: OQ5
      text: "여러 세션에 걸친 조사 결과를 모델의 판단을 제약하지 않고 다음 세션에 넘기는 방법"
      dimension: landscape
      status: resolved
      resolved_by: S13
    - id: OQ6
      text: "비슷한 일을 하는 기존 도구와 방법 가운데 가져다 쓸 것"
      dimension: landscape
      status: resolved
      resolved_by: S12
    - id: OQ7
      text: "최근 모델에 맞는 기획 · 개발 방식과, 그에 맞춰 플러그인에 넣고 뺄 요소(후보 그림 비교 · 만들어 보고 정하기 · 지도에서 짚어 이야기하기 · 지도와 코드의 차이 보기 포함)"
      dimension: root_problem
      status: resolved
      resolved_by: S23
    - id: OQ8
      text: "Lookout 에서 고른 모듈을 에이전트와의 대화로 잇는 방법"
      dimension: landscape
      status: resolved
      resolved_by: S5
    - id: OQ9
      text: "플러그인 이름과 시작 명령, 의도 맞추기 · 컨텍스트 쌓기와 이어지는 자리, spec-distill 안의 Lookout 을 쓰는 방식"
      dimension: open_questions
      status: open
      resolved_by: null
    - id: OQ10
      text: "지도에서 만든 것 · 안 만든 것 · 진행 중인 로드맵을 어떻게 구분하고 최신으로 유지할지"
      dimension: blind_spot
      status: resolved
      resolved_by: S7
    - id: OQ11
      text: "처음 써 볼 프로젝트를 devbrew 로 할지, 빈 프로젝트 흐름은 어떻게 시험할지"
      dimension: open_questions
      status: resolved
      resolved_by: S8
    - id: OQ12
      text: "두 세션이 같은 모듈의 안쪽 그림을 따로 그려도 비슷하게 나오는지 — devbrew 첫 시험에서 견준다"
      dimension: map_drift
      status: open
      resolved_by: null
    - id: OQ13
      text: "새 플러그인이 spec-distill 없이도 돌게 할지, 의존으로 선언해 늘 함께 깔리게 할지"
      dimension: two_entries
      status: resolved
      resolved_by: S26
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "E3 방식 그대로 (추천) — 구조를 mermaid 목록으로 적고 diagram-design 이 보고 그린다. 어긋나면 스크립트가 찾는다"
  - id: S3
    source: chosen
    round: 1
    text: "코드에 없는 것만 (추천) — 정한 것과 까닭, 아직 안 만든 구조, 지도가 있는 자리만 늘 읽는다. 모듈의 계약은 그 모듈의 파일을 다룰 때 읽는다"
  - id: S4
    source: chosen
    round: 1
    text: "필요한 것만 골라 보기 (추천) — 모델이 전체를 훑어 필요한 것만 올리고 뺀 것은 이름과 이유를 짧게 보인다"
  - id: S5
    source: chosen
    round: 1
    text: "복사해 붙여 넣기 (추천) — 모듈을 누르면 가리키는 글이 복사되고 이야기 중인 세션에 붙여 넣는다"
  - id: S6
    source: chosen
    round: 2
    text: "로드맵을 잡을 때마다 (추천) — 새 로드맵은 지도를 펴고 어느 모듈을 만들거나 바꿀지 짚는 것으로 시작한다"
  - id: S7
    source: chosen
    round: 2
    text: "구조를 바꾸는 PR에서 (추천) — 모듈이나 연결을 바꾼 PR 이 지도도 함께 고친다. 진행 상태는 지도에 적지 않고 git 에서 계산해 모듈 위에 보인다"
  - id: S8
    source: chosen
    round: 2
    text: "devbrew 다음 새 프로젝트 (추천) — devbrew 로 탐색과 지도를, 빈 프로젝트 하나로 조사와 결정을 시험한 뒤에 첫 판이 끝난 것으로 본다"
  - id: S9
    source: verbatim
    round: 2
    text: "옛날 방식임"
  - id: S10
    source: chosen
    round: 3
    text: "목표와 재료만 주기 (추천) — 이룰 것, 끝난 기준, 정할 것 목록, 지도를 적는 법만 준다. 조사 순서 · 묻는 방식 · 정리 형식은 모델이 정한다. 문서 틀과 알림은 없다"
  - id: S11
    source: verbatim
    round: 3
    text: "그거는 보지마 그냥"
  - id: S12
    source: chosen
    round: 4
    text: "방법만 참고하기 (추천) — 새로 설치하는 것 없이 diagram-design 과 E3 방식으로 만들고, 여러 세션을 잇는 법은 wayfinder 에서 배운다. 지도와 코드를 견주는 일은 우리가 만든다"
  - id: S13
    source: chosen
    round: 4
    text: "모델에 맡기고 목차만 (추천) — 조사 방법과 메모 형식은 모델이 정하고 메모는 폴더 하나에 모은다. 정한 것 · 남은 질문 · 메모 링크만 목차로 둔다"
  - id: S14
    source: chosen
    round: 4
    text: "지도 먼저, 화면은 다음 (추천) — 지도와 결정 과정을 먼저 만들어 devbrew 에 써 보고, 기다리는 일들이 머지되면 화면을 더한다"
  - id: S15
    source: chosen
    round: 4
    text: "같은 이름 쓰기 (추천) — 지도가 있는 레포에서는 로드맵의 에픽마다 닿는 모듈을 지도의 이름으로 적는다. E3 가 머지된 뒤 spec-distill 을 고친다"
  - id: S16
    source: chosen
    round: 5
    text: "어려운 것만 기다리기 (추천) — 되돌리기 어려운 것은 이유와 제안을 말하고 답을 받는다. 나머지는 바꾸고 이유를 알린다"
  - id: S17
    source: chosen
    round: 5
    text: "다른 방향 후보 넣기 (추천) — 되돌리기 어려운 결정에는 모델이 먼저 떠올린 것이 무엇인지 밝히고, 방향이 다른 후보를 하나 이상 나란히 보인다"
  - id: S18
    source: chosen
    round: 5
    text: "이 플러그인부터 (추천) — 무엇을 왜 만드는지도 여기서 이야기하고 지도를 정한다. 그 뒤 기능마다 의도 맞추기나 로드맵으로 넘어간다"
  - id: S19
    source: verbatim
    round: 5
    text: "다른 이름"
  - id: S20
    source: verbatim
    round: 5
    text: "더 범용적으로"
  - id: S21
    source: verbatim
    round: 6
    text: "다른거"
  - id: S22
    source: chosen
    round: 7
    text: "보완 (추천) — 전체 지도만 PR 에서 고치고, 이미 만든 모듈의 안쪽 그림은 그 모듈을 다룰 때 코드에서 다시 그린다. 로드맵을 잡을 때 바꿀 모듈을 코드와 견준다"
  - id: S23
    source: chosen
    round: 8
    text: "후보를 그림으로 나란히 (추천) · 만들어 보고 정하기 (추천) · 아직 안 정한 곳 표시 (추천) — 「바꾸면 닿는 곳 보기」 는 고르지 않았다"
  - id: S24
    source: chosen
    round: 8
    text: "로드맵과 설계에서도 (추천) — 모듈의 계약은 파일을 다룰 때에 더해, 로드맵이나 설계가 닿는 모듈을 짚을 때도 연다"
  - id: S25
    source: chosen
    round: 8
    text: "이대로 가기 (추천) — 찾은 위험은 받은 답으로 모두 다룬다. 설계로 넘길 질문은 이름 · Lookout 에서 누르는 방식 · 두 세션이 같은 모듈을 그려도 비슷한지 셋이다"
  - id: S26
    source: chosen
    round: 9
    text: "없어도 돌게 하기 (추천) — 지도와 처음 결정은 혼자서도 된다. spec-distill이 있으면 이어서 부르고, 없으면 알린다. 두 플러그인을 따로 깐다"
  - id: S27
    source: chosen
    round: 9
    text: "이어 쓰기 (추천) — 모듈 안쪽 그림을 다시 그릴 때 이전 그림을 먼저 보고 같은 부분은 같은 이름으로 부르고, 코드가 달라진 부분만 새로 짓는다"
  - id: S28
    source: chosen
    round: 10
    text: "여기서 조사 마치기 (추천) — 누르는 방식은 화면을 만드는 다음 판에서 시험한다. 이어서 하나로 만들지 나눠 만들지 정한다"
  - id: S29
    source: chosen
    round: 11
    text: "나눠 만들기 (추천) — 새 플러그인을 먼저 설계하고 만든다. spec-distill과 잇기, Lookout 화면은 E3가 머지된 뒤 따로 한다. 정리 문서를 확정한 뒤 로드맵을 만든다"
  - id: S30
    source: chosen
    round: 12
    text: "첫 판에 넣기 (추천) — 새 플러그인만으로도 로드맵을 잡기 전에 지도를 펴고 바꿀 모듈을 코드와 견줄 수 있다. E3 뒤에는 로드맵 잡기가 그것을 부른다. 첫 판에서 만들 것이 하나 늘어난다"
  - id: S31
    source: chosen
    round: 13
    text: "한 줄 두기 (추천) — 지도가 있는 자리를 적은 곳 옆에 이 한 줄을 둔다. 막는 장치나 알림은 더하지 않는다"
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
devbrew에 「프로젝트 첫 시작」 단계를 만들고 싶어. 코드를 짜기 전에 아키텍처와 기술 스택을 조사해서 정하고, 그 결과를 프리즈해 이후 모든 작업의 기준으로 삼는 단계야. devbrew를 쓰는 프로젝트라면 어디서든 쓰는 기능이고, 어디에 어떻게 넣을지부터 같이 설계하자.

## 만들 것

1. 아키텍처 지도
   - 전체 아키텍처와 모듈별 아키텍처를 각각 그리고, 쓰는 기술 스택을 함께 보여준다.
   - 각 모듈이 전체의 어느 부분인지 한눈에 보여야 한다.

2. 도표
   - 지도는 글이 아니라 도표가 중심이고, diagram-design 플러그인으로 그린다.
   - 내가 보는 도표와 에이전트가 읽는 내용이 같아야 한다. 하나를 고치면 다른 하나가 어긋나지 않게 할 방법도 정한다.

3. herdr 화면
   - 지도를 herdr 안의 Lookout에서 늘 볼 수 있어야 한다. 파일을 따로 찾아 열지 않게 한다.
   - 전체 지도에서 모듈을 고르면 그 모듈의 아키텍처로 들어간다.

4. steering
   - 아키텍처와 계약(기술 스택 포함)을 둔다. 아키텍처는 뼈대만 최대한 짧게, 계약은 계층으로 나눠 내용만 적는다.
   - 여기 있는 것은 프리즈다. 에이전트가 임의로 못 바꾸고, 바꿔야 하면 이유를 들고 나에게 묻는다.

5. 처음에 정할 것 목록
   - 아키텍처 스타일(예: 헥사고널)처럼 프로젝트 초기에 정하고 가야 하는 결정을 최대한 빠짐없이 찾아 나열한다.

6. 결정하는 과정
   - 첫 설계도를 그리기 전에 웹 리서치를 여러 세션에 걸쳐 충분히 하고, 비교한 뒤 정한다. 이 단계에서는 자원을 아끼지 않는다.
   - 리서치 결과는 다음 세션이 이어받을 수 있게 정리한다. 단, 정리 형식이 모델의 조사 방식이나 판단을 제약하면 안 된다.
이게 또다른 제약이 되어선 안되고 나랑 에이전트간에 같을걸 보기 위해서 그리고 기획을 위해서 내가 도움 받기 위해서야
이거는 다른 플러그인으로서 만들고 내가 기획을 위해 어떠한 요소가 더필요할지 제안해줘 그게 새로운 플러그인에 들어갈게 될거야
리서치부터 진행해야겠네 내가 예전에 했던 것들을 보고 진행하면 될거 같고 여기는 workspace 폴더 아래여서 기존 download폴더 아래에서 메모리가 없을테니 그거 가져오는거부터 하자 과거 기억으로 부터 기획을 잘 할 수 있게 아키텍처 만들고 같이 이야기해보자
~~~

## 문답

### 라운드 1
- Q1 물은 것: 프리즈의 세기 — 직접 정한 결정만 얼리고 구현 방법처럼 그 아래 일은 에이전트에게 맡길까? 막는 장치 없이 「바꾸려면 이유를 들고 묻는다」 는 지침으로만 한다.
  - 추천: 네 · 근거: 사용자의 말 · 단점: 에이전트가 지침을 어기고 바꾸면 미리 막지 못하고 나중에야 안다.
  - 답: [직접 말함]
- Q2 물은 것: 코드가 이미 있는 프로젝트에서도 쓰게 할까? 코드를 읽어 지금의 지도를 먼저 그리고, 아직 정하지 않은 것만 조사한다.
  - 추천: 네 · 근거: 사용자의 말 · 단점: 시작하는 길이 둘이 되어 만들 것이 늘어난다.
  - 답: [직접 말함]
- Q3 물은 것: 기획에 여섯 요소(목적과 하지 않을 것 / 우선순위 / 대표 흐름 / 결정의 까닭 / 모르는 것 / 첫 조각)를 골라 쓰는 재료로 더할까?
  - 추천: 네, 여섯 모두 · 근거: 모델 짐작 · 단점: 작은 프로젝트에는 많아 보일 수 있다.
  - 답: [직접 말함]
- Q4 물은 것: 「사용자가 보는 도표와 에이전트가 읽는 내용을 같게 하는 방법」 을 여기서 먼저 정하고, Lookout 로드맵의 E3 가 가져다 설계문서와 로드맵의 도표에 쓰게 할까?
  - 추천: 네 · 근거: 읽은 사실(E3 는 시작 전이고 같은 질문이 열려 있음) · 단점: E3 가 기다려야 하고 그 로드맵의 범위도 고쳐야 한다.
  - 답: [직접 말함]
- Q5 물은 것: 되돌리기 어려운 것은 비교를 보며 하나씩 같이 정하고, 나머지는 추천을 모아 한 번에 확인할까?
  - 추천: 네 · 근거: 사용자의 말과 모델 짐작(둘로 나누는 것) · 단점: 모아서 보는 쪽에서 중요한 것을 지나칠 수 있다.
  - 답: [추천 수락]

받은 답:
~~~
q1 내가 직접 결정한거도 잘못결정한거일 수 있으니 세지 않게 다만 바꾸는거 말만해줘 제안이랑
q2 이미 있는건 철저한 탐색 후 다이어그램 그리는거 부터 해야겠네
q3 가장 최근 모델의 개발방식에 맞지 않는거 같네
q4 아니, 그리고 너는 프로젝트 전체 기획이고 저기 도표는 각 로드맵이어서 너가 더 큰 범위일거야 레포에 한개있는거야 너 도표는 각로드맵은 너 도표 내부 집합이겠지
q5 yes
~~~

### 라운드 2
- Q6 물은 것: 지도나 계약을 바꿀 때 이유와 제안을 말한 뒤 답을 받고 바꿀까? 기다리는 동안 그 변경과 상관없는 일은 계속한다.
  - 추천: 네 · 근거: 사용자의 말(「이유를 들고 나에게 묻는다」 와 「말만해줘 제안이랑」 을 합쳐 읽음) · 단점: 사용자가 자리에 없으면 그 변경에 걸린 일은 멈춘다.
  - 답: [추천 수락]
- Q7 물은 것: 라운드 1 의 여섯 요소 대신 네 가지를 넣을까? (1) 후보를 그림으로 나란히 보기 — 아키텍처 후보 두세 개를 같은 모양의 도표로 그려 비교 (2) 만들어 보고 정하기 — 조사만으로 갈리지 않는 것은 후보마다 작게 만들어 돌려 본 결과로 정함 (3) 지도에서 짚어 이야기하기 — Lookout 에서 모듈을 고르고 그 자리에서 에이전트에게 묻거나 고쳐 달라고 함 (4) 지도와 코드의 차이 보기 — 달라진 곳을 보이고 어느 쪽을 고칠지 제안
  - 추천: 네, 네 가지 모두 · 근거: 모델 짐작 · 단점: (2)는 시간과 토큰이 많이 들고, (3)은 herdr 에서 되는지 확인하지 못했다.
  - 답: [추천 수락]
- Q8 물은 것: 지도에 앞으로 만들 구조까지 그리고, 만든 것과 안 만든 것을 구분하고, 진행 중인 로드맵을 해당하는 모듈 위에 표시할까?
  - 추천: 네 · 근거: 사용자의 말(「각로드맵은 너 도표 내부 집합」)과 모델 짐작(만든 것과 안 만든 것의 구분) · 단점: 지금 구조만 그릴 때보다 복잡하고, 만들어질 때마다 표시를 고쳐야 한다.
  - 답: [추천 수락]
- Q9 물은 것: 만든 플러그인을 devbrew 에 먼저 써 볼까?
  - 추천: 네 · 근거: 읽은 사실(lifebrew 는 다른 세션에서 아키텍처 회의가 진행 중)과 모델 짐작 · 단점: devbrew 에는 코드가 이미 있어서, 빈 프로젝트에서 기술 스택을 조사해 정하는 과정은 따로 시험해야 한다.
  - 답: [추천 수락]

받은 답:
~~~
그래
~~~

## 뒤 단계로 넘김
- 처음에 정할 것 목록의 실제 내용
- 지도의 원본을 무엇으로 두고, 그림과 어긋나지 않게 할 방법
- diagram-design 그림을 Lookout 에 싣고 모듈을 눌러 들어가는 방법
- steering 파일의 자리, 계약의 계층, 에이전트가 읽는 때
- 조사 결과를 다음 세션에 넘기는 방법
- 비슷한 일을 하는 기존 도구와 방법 가운데 가져다 쓸 것
- 최근 모델에 맞는 기획 · 개발 방식과, 그에 맞춰 이 플러그인에 넣고 뺄 것(Q7 의 네 가지 포함)
- Lookout 에서 고른 모듈을 에이전트와의 대화로 잇는 방법

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 추론: Q1 의 답으로 보아 「프리즈」 는 잠금이 아니라 바뀔 때 반드시 말한다는 뜻에 가깝다. 막는 장치를 만들지 않는다.
- 추론: Q3 의 여섯 요소는 사람이 칸을 채우는 문서 목차에 가까워 거절된 것으로 읽었다. 어떤 점이 안 맞는지 사용자가 직접 설명하지는 않았다.
- 추론: Q4 의 답으로 보아 이 지도는 레포에 하나이고 로드맵 도표는 그 일부다. E3(「도표와 같은 이해」)를 이 일의 앞이나 뒤로 묶지 않는다.
- 읽은 사실: `docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/` 의 E3 는 시작 전으로 보이고, 「사용자가 보는 것과 에이전트가 읽는 것을 어떻게 같게 할까」(OQ18)가 열려 있다. 같은 로드맵에서 diagram-design HTML 을 도표의 원본으로 인정한 결정(D34)이 있다.
- 읽은 사실: Lookout 은 `plugins/spec-distill/herdr/lookout/` 에 있고, 에픽 개요에 아키텍처 그림이 올 빈 자리가 있다(`docs/superpowers/specs/2026-12-10-lookout-status-board-design.md`).
- 읽은 사실: herdr mod 는 herdr 앱의 자체 부품으로 그리고 `svg(path)` · `image(path)` · `on_click` 이 있다. diagram-design 의 결과는 HTML 과 inline SVG 이고 SVG 내보내기와 인터랙티브 템플릿이 있다.
- 읽은 사실: 지금 레포의 플러그인은 quality-gates 와 spec-distill 둘이다. 기존 것을 먼저 조사하는 규칙이 `plugins/spec-distill/references/existing-first.md` 에 있어 기술 스택 조사와 겹칠 수 있다.
- 읽은 사실: lifebrew 의 아키텍처 회의에 사용자의 말 「틀은 제안이지 강제가 아니어야」 · 「너무 당연한 말을 적는건 요즘 모델에 의미 없어」 · 「코어는 헥사고널처럼 두고 나머지는 유연」 이 있다.
- 확인 못 함: HTML 도표를 Lookout 에 그대로 싣는 길이 있는지, Lookout 에서 에이전트 세션으로 말을 보낼 수 있는지.
- 열린 것: 플러그인 이름, 시작 명령, 의도 맞추기 · 컨텍스트 쌓기와 이어지는 자리, spec-distill 안에 있는 Lookout 을 새 플러그인이 쓰는 방식.
- 이름 조회: 없음(웹을 조회하지 않았다).
~~~~

### 조사 1 — coverage-mapper · R1 · 묶음 1

# coverage-mapper 보고

조사 주장 계약은 받았다. 파일은 고치지 않았다. 범위는 이 워크트리(`.`), 이 기계의 herdr 설치본, 웹이다. git 명령과 GitHub 은 쓸 수 없어 PR 상태와 다른 브랜치의 내용은 보지 못했다.

## 먼저 볼 것: 의도 기록의 「읽은 사실」 이 레포와 다르다

1. **E3 는 「시작 전」 이 아니다.** `E3.said.md` 에 2026-12-25 의 설계 대화, 설계 리뷰 답, 「E3 첫 PR 계획 승인」 이 든 질문에 「그래」 라고 한 답이 있다. `E3.md` 묶음은 그 뒤 고쳐지지 않아 OQ18 이 아직 「열림」 이다. E3 설계문서는 이 워크트리에 없고, 어느 브랜치에 있는지는 확인하지 못했다.
2. **OQ2 와 같은 물음에 사용자가 E3 에서 이미 답했다(「가」).** 문서에 구조 목록을 mermaid 로 적고, diagram-design 이 그것을 보고 그리고, 그림에 무엇을 보고 그렸는지 표시를 남긴다. 뒤이어 그림 내용도 목록과 견주기로 했다.
   - 이 답은 설계문서와 로드맵의 도표에 대한 것이다. 레포 전체 지도에도 같은 방식을 쓸지는 묻지 않았다.
   - 이번 Q4 의 「아니」 는 지도가 더 큰 범위라는 말이다. 이 방식을 물린 말로는 읽히지 않는다(추론).
3. **OQ8 도 답이 하나 있다.** 줄을 누르면 가리키는 글이 복사되고 사용자가 세션에 붙여 넣는다. 화면이 세션에 직접 글을 보내는 기능은 넣지 않는다고 했다(「좋아」). 이번 Q7-(3) 「그 자리에서 에이전트에게 묻거나 고쳐 달라고 함」 과 부딪칠 수 있어 사용자 확인이 필요하다.
4. **에픽 개요의 그림 빈 자리는 E3 까지 빼기로 했다**(2026-12-25). 설계문서에는 자리가 있다고 적혀 있지만, 이 워크트리의 Lookout 에는 에픽 화면 자체가 없다.

```yaml
derived_dimensions:
  - name: "앞선 결정과의 정합 (E3 · Lookout)"
    rationale: "OQ2 · OQ8 과 겹치는 답을 사용자가 2026-12-25 에 이미 했다. 모르고 새로 정하면 한 레포에 도표 약속이 둘 생기거나 사용자에게 같은 것을 다시 묻는다. RC1 · RC2 · RC3 · RC4"
  - name: "화면의 소유와 배포 경계 (새 플러그인 ↔ spec-distill 의 Lookout)"
    rationale: "Lookout 에는 다른 플러그인이 화면을 더하는 자리가 없다. 화면 목록은 고정이고, 수집기는 spec-distill 설치본에서만 찾고, 설치는 폴더를 통째로 바꾼다. OQ3 · OQ9 의 선택지가 여기서 갈린다. RC7 · RC8 · RC9 · RC10"
  - name: "지도 · 그림 · 코드의 어긋남과 고치는 때"
    rationale: "어긋날 수 있는 것이 둘(그림↔글)이 아니라 셋(코드 · 글 · 그림)이다. 로드맵 여럿이 나란히 돌면 누가 언제 레포 하나뿐인 지도를 고치는지도 정해야 한다. E3 는 지문만으로는 그림이 맞다는 보증이 안 된다는 것을 이미 겪었다. RC5"
  - name: "steering 이 에이전트에게 닿는 길"
    rationale: "늘 실리는 자리, 경로에 맞을 때만 실리는 자리, 압축 뒤 다시 실리는 자리가 플랫폼에서 다르다. 이 레포에는 CLAUDE.md 가 들여오는 HANDBOOK 이 이미 있어 역할이 겹칠 수 있다. OQ4 의 핵심. RC12 · RC13 과 웹 근거"
  - name: "도표 도구의 한계와 지도의 크기"
    rationale: "diagram-design 은 도표 하나에 상자 9개를 권하고, 그리기 전에 스타일과 계획을 묻는다. 모듈이 많은 레포에서는 전체 지도와 모듈별 지도의 나눔이 이 한계로 정해진다. 아래 「계약 밖 사실」"
  - name: "들어오는 두 길 (빈 프로젝트 · 코드가 있는 프로젝트)"
    rationale: "사용자가 코드가 있는 레포는 「철저한 탐색 후 다이어그램」 부터라고 했다. 첫 시험 대상 devbrew 는 이 길만 시험한다. 원문의 본래 목적인 「코드를 짜기 전」 의 길은 시험할 곳이 아직 없다(OQ11)"
neglect_flag: false
neglected_dimensions: []
confidence: 0.75
evidence:
  - url: "https://code.claude.com/docs/en/memory"
    supports: both
    claim: "CLAUDE.md 는 파일마다 200줄 아래를 권한다. @ 로 들여온 파일은 함께 실려 맥락을 줄이지 못한다. .claude/rules 의 paths 규칙은 맞는 파일을 다룰 때만 실린다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: both
    claim: "루트 CLAUDE.md 는 /compact 뒤 디스크에서 다시 읽혀 실린다. paths 규칙과 하위 폴더의 CLAUDE.md 는 필요할 때 다시 실린다. 뼈대는 루트, 모듈별 계약은 paths 규칙이라는 나눔이 플랫폼 기능만으로 된다(뒤 문장은 추론)."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://kiro.dev/docs/steering/"
    supports: alternative
    claim: "Kiro 는 .kiro/steering/ 에 product.md · tech.md · structure.md 를 두고, 싣는 때를 always · fileMatch · manual · auto 로 나눈다. 기본은 always 다."
    touches: []
    decides: [OQ4, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/likec4/likec4/main/README.md"
    supports: alternative
    claim: "LikeC4 는 아키텍처를 글 모델 하나로 적고 거기서 여러 도표를 만드는 도구다. 단계를 원하는 만큼 겹칠 수 있고 라이선스는 MIT 다. README 에는 내보내기 형식과 MCP 설명이 없다."
    touches: []
    decides: [OQ2, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md"
    anchor: "여덟 가지 모두 추천대로 할까요? … 8. E3 첫 PR 계획 승인"
    line: 617
    claim: "E3 는 2026-12-25 에 설계 대화와 설계 리뷰를 거쳤고, 첫 PR 계획 승인이 든 질문에 사용자가 「그래」 라고 답했다. 「시작 전」 은 틀리다."
    touches: []
    decides: [OQ2, OQ10]
  - id: RC2
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md"
    anchor: "문서에 구조 목록을 mermaid로 적고 diagram-design이 그것을 보고 그린다"
    line: 526
    claim: "설계문서와 로드맵의 도표는 mermaid 구조 목록을 보고 그리고, 어긋나면 설계 리뷰가 다시 그리게 하고 Lookout 이 알리기로 사용자가 골랐다(「가」)."
    touches: []
    decides: [OQ2]
  - id: RC3
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md"
    anchor: "화면에서 목록의 줄을 누르면 그 줄을 가리키는 글이 복사되고"
    line: 550
    claim: "Lookout 에서 세션으로 잇는 방법은 복사해 붙여 넣기로 정했다. 화면이 세션에 직접 글을 보내는 기능은 넣지 않는다(사용자 「좋아」)."
    touches: []
    decides: [OQ8]
  - id: RC4
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md"
    anchor: "E3까지 상자를 뺀다 (Recommended)"
    line: 516
    claim: "에픽 화면의 「아키텍처」 상자는 E3 까지 빼기로 했다. 그림이 올 빈 자리가 있다는 기록은 설계문서 기준이고 그 뒤 바뀌었다."
    touches: []
    decides: [OQ3]
  - id: RC5
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md"
    anchor: "옛 그림에 지문만 다시 찍어도 「맞음」 이 나온다"
    line: 556
    claim: "지문만으로는 그림이 목록과 맞다는 보증이 안 된다는 지적에 사용자가 그림 내용도 견주도록 골랐다."
    touches: []
    decides: [OQ2, OQ10]
  - id: RC6
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md"
    anchor: "D34 — diagram-design 이 쓰는 HTML 은 도표의 원본 파일로 인정한다"
    line: 51
    claim: "D34 는 확정, OQ18 은 묶음에서 「열림」(56행)이다. 묶음은 RC2 의 결정 뒤 고쳐지지 않았다. D34(HTML 이 도표의 원본)와 RC2(mermaid 목록을 보고 그림)의 관계는 이 두 파일만으로 확정할 수 없다."
    touches: []
    decides: [OQ2]
  - id: RC7
    path: "plugins/spec-distill/herdr/lookout/frame.js"
    anchor: "export const SCREENS"
    line: 13
    claim: "화면은 home · inbox · board · sessions 넷으로 고정이고 main.js 의 VIEWS(36행)가 정적으로 잇는다. 다른 플러그인이 화면을 등록하는 자리가 없어, 화면을 더하려면 spec-distill 의 이 코드를 고쳐야 한다."
    touches: []
    decides: [OQ3, OQ9]
  - id: RC8
    path: "plugins/spec-distill/scripts/lookout_install.py"
    anchor: "SOURCE = PLUGIN_ROOT / \"herdr\" / NAME"
    line: 40
    claim: "설치는 spec-distill 의 herdr/lookout 만 복사하고, 판이 다르면 폴더를 통째로 바꾼다. 다른 플러그인이 그 폴더에 넣은 화면이나 그림 파일은 다음 갱신 때 사라진다."
    touches: []
    decides: [OQ3, OQ9]
  - id: RC9
    path: "plugins/spec-distill/herdr/lookout/boot.py"
    anchor: "PLUGIN_PREFIX = \"spec-distill@\""
    line: 18
    claim: "화면의 자료는 설치된 spec-distill 의 lookout_collect.py 하나에서만 온다. 지도 자료를 실으려면 그 수집기의 출력을 넓히거나 별도 mod 를 만들어야 한다."
    touches: []
    decides: [OQ3, OQ9]
  - id: RC10
    path: "plugins/spec-distill/herdr/lookout/ui.js"
    anchor: "return svg(`mods/lookout/icons/${name}.svg`)"
    line: 12
    claim: "Lookout 이 지금 그리는 그림 파일은 아이콘 svg 뿐이고 경로는 herdr 홈 기준이다. 레포의 도표를 보이려면 herdr 홈 아래로 파일을 옮겨 놓는 길이 필요하다(E3.md 의 K13 도 같은 위험을 적었다)."
    touches: []
    decides: [OQ3]
  - id: RC11
    path: "plugins/spec-distill/herdr/lookout/view_board.js"
    anchor: "카드는 누를 수 없다(에픽 화면은 계획 3)"
    line: 2
    claim: "이 워크트리의 Lookout 에는 로드맵 · 에픽 · 문서로 들어가는 화면이 없다. 「전체에서 모듈로 들어가기」 가 기댈 화면 틀이 기본 브랜치에 아직 없다."
    touches: []
    decides: [OQ3, OQ9]
  - id: RC12
    path: "CLAUDE.md"
    anchor: "@docs/superpowers/roadmaps/HANDBOOK.md"
    claim: "이 레포는 루트 CLAUDE.md 가 HANDBOOK 을 들여와 늘 싣는다. steering 을 둘 때 HANDBOOK(일하는 원칙)과 역할을 갈라야 한다."
    touches: []
    decides: [OQ4]
  - id: RC13
    path: "plugins/spec-distill/references/team-files.md"
    anchor: "HANDBOOK.md — 반례를 확인하고 승격한 규칙 — 리더(PR) — 기본 브랜치"
    line: 28
    claim: "HANDBOOK 은 팀이 함께 쓰는 일하는 규칙이고 리더가 PR 로 고친다. 아키텍처나 기술 스택 계약을 담는 자리로 적혀 있지 않다."
    touches: []
    decides: [OQ4]
  - id: RC14
    path: "plugins/spec-distill/references/existing-first.md"
    anchor: "설계문서의 `## 있는 것 검토` 절을 쓸 때 따른다"
    line: 3
    claim: "겹치는 것은 후보를 찾고 견주는 방법이다(후보마다 보이는 정보 여섯, 쓰는 꼴, 승인). 이 글은 설계문서 하나의 한 절을 위한 것이고, 프로젝트 전체의 스택이나 아키텍처 스타일을 고르는 절차는 없다. 비교 방법은 가리켜 쓸 수 있다(뒤 문장은 추론)."
    touches: []
    decides: [OQ1, OQ6]
  - id: RC15
    path: "plugins/spec-distill/references/docreview-profiles/design-doc.md"
    anchor: "층 1 — 큰 그림 정합"
    line: 25
    claim: "이 워크트리의 spec-distill references · templates · skills 에는 「도표」 · 「mermaid」 가 없다. E3 가 정한 도표 약속은 아직 이 브랜치의 글에 들어오지 않았다."
    touches: []
    decides: [OQ2]
  - id: RC16
    path: "plugins/quality-gates/.claude-plugin/plugin.json"
    anchor: "plugins/*/.claude-plugin/plugin.json"
    claim: "plugin.json 이 있는 플러그인은 quality-gates 와 spec-distill 둘이다. 기록이 맞다."
    touches: []
    decides: [OQ9]
  - id: RC17
    path: "docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
    anchor: "화면은 세션에 입력을 보내지 않는다."
    line: 298
    claim: "E1 설계도 화면이 세션에 입력을 보내지 않는다고 정했고 AC15(382행)로 확인한다. OQ8 에서 직접 보내기를 고르면 이 기준도 바뀐다."
    touches: []
    decides: [OQ8]
  - id: RC18
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md"
    anchor: "### E1 — 경로 예약"
    line: 20
    claim: "진행 중인 로드맵의 E1 이 plugins/spec-distill/herdr/lookout/ 과 lookout_*.py 를 경로로 예약했다. 새 플러그인이 Lookout 을 고치면 그 일과 같은 파일을 건드린다."
    touches: []
    decides: [OQ3, OQ9]
```

## 계약 밖 사실 (레포 밖의 로컬 파일이라 `repo_claims` 로 내지 않는다)

- **HTML 도표를 Lookout 에 그대로 싣는 길은 없다.**
  - `~/.config/herdr-app/AGENTS.md` 39행은 mod 에서 HTML · CSS · 웹뷰를 쓸 수 없다고 적는다.
  - `~/.config/herdr-app/gpui-kit.d.ts` 의 `TextView.html` 은 서식 있는 글용이고 CSS 를 지원하지 않는다(20770행).
  - `image(path)` 는 SVG · PNG 를 원래 색으로 그리고, `svg(path)` 는 테마 색 한 가지로 칠한다(20329–20338행). 도표에는 `image` 가 맞다.
  - 그림 한 장 안의 모듈마다 누르는 기능은 형 정의에서 찾지 못했다. 그림 위에 누를 영역을 겹치거나 상자를 네이티브로 그리는 길이 후보다(추론, 해 보지 않음).
- **그림을 실은 앞선 예가 있다.** `~/.config/herdr-app/mods/devbrew-board/main.js` 1145행이 `image()` 로 `e1-architecture.svg` 를 보인다. 사용자는 2026-12-10 에 아키텍처 도식을 두고 「가시성이 떨어지내」, 「설명이 너무 부족한듯해」 라고 했다(`E3.said.md` 244행). 그 말이 이 그림을 두고 한 것인지는 확인하지 못했다.
- **세션에 글을 보내는 것은 기술로는 된다.** `hc` 는 터미널에 글을 보낼 수 있고(AGENTS.md 24–27행), mod 는 `hc(args)` 를 부를 수 있다(`herdr.d.ts` 17행). OQ8 은 되느냐가 아니라 사용자가 허락하느냐의 문제다.
- **별도 mod 도 가능하다.** mod 는 상태를 서로 나눌 수 있고 `mod.open` 으로 열리지만, 다른 mod 의 코드를 읽거나 바꾸지는 못한다(AGENTS.md 37 · 41행). 따로 만들면 「Lookout 에서」 라는 요구에서 멀어진다.
- **diagram-design 2.6.286** (`~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/skills/diagram-design/SKILL.md`)
  - 도표 하나에 상자 9개 · 화살표 12개를 권한다. `faithful` 은 24개까지이고, 넘으면 전체와 상세로 나누라고 한다.
  - mermaid 를 읽어 다시 그리는 길이 있어 RC2 의 방식과 맞는다.
  - 프로젝트의 첫 도표에서 스타일을 묻고, 그리기 전에 계획을 보인다.
  - 내보내기는 시킬 때만 한다. SVG 를 화면에 실으려면 내보내는 걸음을 따로 둬야 한다.
- **지금 깔린 Lookout 은 이 워크트리의 것과 다르다.** 판 표지는 13.12.0 인데 이 워크트리에 없는 `view_epic.js` · `view_doc.js` · `draw_graph.js` 가 있다. 기본 브랜치의 Lookout 화면으로 착각하지 말 것. RC8 의 규칙대로면 다른 판의 `lookout-open` 을 돌릴 때 통째로 바뀐다.

## 본체에 권하는 것

- `internal_research` 는 레포 주장이 나왔으니 SKILL 규칙대로 그 이름 그대로 admit 할 자리다.
- 사용자에게 먼저 물을 만한 것 둘
  1. E3 에서 고른 mermaid 목록 방식을 레포 전체 지도에도 쓸지
  2. Lookout 에서 모듈을 짚은 뒤 복사해 붙여 넣기로 충분한지, 화면에서 바로 보내기를 원하는지
- 아직 집중한 차원이 없어 `neglect_flag` 는 false 다. 다만 문답 두 라운드는 지도와 화면에 몰렸고 OQ1(처음에 정할 것 목록)과 OQ5(조사 넘기기)는 모두 조사로 넘어갔다. 지도 쪽 조사가 길어지면 이 둘이 밀리기 쉽다.

## 확인하지 못한 것

- E3 설계문서의 자리와 E1 계획 3 · E3 의 PR 상태. `origin/feature/lookout-roadmap-views` 와 `origin/conductor/2026-12-06-artifact-dashboard-brief` 가 로컬 원격 참조에 있으니 본체가 git 으로 보면 된다.
- LikeC4 의 내보내기 형식과 MCP. 검색 요약에는 `@likec4/mcp` 가 있다고 나왔지만 공식 글로 확인하지 못했다.
- OQ1 의 바깥 목록. 검색은 한 번만 했고, 되돌리기 어려움을 기준으로 삼는다는 Open Group 글은 로그인으로 넘어가 원문을 읽지 못해 근거로 내지 않았다.
- OQ5 와 OQ7 은 웹에서 찾지 않았다.

### 조사 2 — repo-researcher · R1 · 묶음 1

조사는 Read · Grep · Glob 만으로 했다. herdr 창에서 돌려 본 것은 없고, 고친 파일도 없다. 레포 밖 파일(`~/.config/herdr-app`, diagram-design 캐시)은 읽을 수 있었다. 단 `gpui-kit.d.ts`(779KB)는 필요한 구간과 grep 결과만 봤다.
레포 루트: .

## 먼저 알아 둘 것
Lookout 이 두 벌 있고 내용이 다르다.
- **레포판**: `plugins/spec-distill/herdr/lookout/` (플러그인 13.29.1). 화면은 넷이고 문서 · 그래프 화면이 없다.
- **이 기계의 설치본**: `~/.config/herdr-app/mods/lookout/` (표지 13.12.0). 로드맵 · 에픽 · 문서 화면과 누를 수 있는 순서 그래프가 있다. 그 파일들은 이 브랜치에 없다. 어느 브랜치에서 왔는지는 확인하지 못했다. 로드맵 E1 에 `feature/lookout-roadmap-views` 라는 이름이 있을 뿐이다.

## 되는 것
- **그림 싣기**: `image("mods/<이름>/x.svg")` 로 SVG · PNG · JPEG 를 원래 색으로 싣는다. `mods/` 아래 파일은 저장하면 다시 읽힌다. 아키텍처 SVG 를 싣고 가로로 민 실례가 있다(devbrew-board 시안).
- **직접 그리기**: `div().absolute()` 상자와 `PathBuilder` + `window.paint_path` 선으로 그리고 상자마다 `on_click` 을 단다. 설치본 `draw_graph.js` 가 실례다.
- **밀기 · 확대 재료**: 스크롤, 휠 · 핀치 이벤트, 창 단위 마우스 이동 이벤트가 있다.
- **다른 도표로 들어가기**: 설치본 `main.js` 에 `go(route)` 와 뒤로 · 앞으로 이력이 있다. 레포판에는 `go` 만 있고 이력은 없다.
- **파일 감시와 읽기**: `watchFolder`(이 머신만)와 `readTextFile`(UTF-8 1 MiB, 다른 머신 가능)이 있다.
- **새 세션 + 첫 메시지**: `run("tab.new", {folder, argv, task})`.
- **도는 세션에 글 보내기**: `hc(["send", …])`. 레포의 앞선 조사 기록(hc 0.1.23 의 `--help`)으로는 붙여 넣고 Enter 까지 친다.

## 안 되는 것
- webview · HTML 화면 · CSS. 그래서 diagram-design 의 인터랙티브 HTML 은 mod 안에서 돌지 않는다.
- SVG 글자열을 바로 그리기. `svg` · `image` 는 경로 하나만 받는다. SVG 안의 요소마다 누름을 다는 API 도 읽은 형 정의에 없다.
- 레포판 Lookout 의 도표 · 문서 화면, 세션에 글 보내기, 새 세션 띄우기. 설치본도 글 보내기와 새 세션은 부르지 않는다.
- 다른 플러그인의 수집기 부르기. `boot.py` 가 spec-distill 만 찾는다.

## 확인하지 못한 것
- `image()` 에 레포의 절대경로를 넣어도 그려지는지. 형 정의는 앱 루트 기준이라고만 한다.
- 그림 위에 투명 `div` 를 겹쳐 부분 클릭을 만드는 방식의 실동작. 부품은 다 있으나 그렇게 쓴 실례는 찾지 못했다.
- 그림을 통째로 확대하는 메서드. `scale` · `rotate` · `with_transformation` · `object_fit` grep 에는 나오지 않았다.
- 입력칸을 Enter 없이 미리 채우는 길. 그 이름의 전용 API 는 없다. `cx.write_to_clipboard` + `terminal.paste` 조합은 형으로는 보이지만, 그렇게 쓴 실례가 없고 다른 칸이 초점일 때의 동작도 모른다. 사용자의 클립보드도 덮어쓴다.
- herdr 의 SVG 그리기가 diagram-design 내보내기의 CSS(`<style>`, CSS 변수, 웹 글꼴)를 제대로 그리는지.

```yaml
repo_claims:
  # (1) 그림을 싣는 길
  - id: RC1
    path: "~/.config/herdr-app/AGENTS.md"
    anchor: "You can't: use HTML, CSS, a web view, Node APIs or `setTimeout`"
    line: 39
    claim: "mod 는 HTML · CSS · web view 를 쓸 수 없다. HTML 도표를 그대로 띄우는 길이 없다."
    touches: []
    decides: [OQ3]
  - id: RC2
    path: "~/.config/herdr-app/gpui-kit.d.ts"
    anchor: "export function image(path: string): NativeElement;"
    line: 20338
    claim: "image(path) 는 SVG · PNG · JPEG 를 원래 색으로 싣는다. svg(path) 는 글자색을 물려받는 단색 아이콘용이다. 둘 다 경로 글자열 하나만 받고 SVG 글자열을 받는 형은 없다. svg 의 주석은 경로를 앱 루트(gpui-shell 에 넘긴 폴더) 기준이라고 한다. 레포의 절대경로를 받는지는 형 정의로 확정되지 않는다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC3
    path: "~/.config/herdr-app/AGENTS.md"
    anchor: "Saving an asset under `mods/` updates every mod showing it, including images that were missing or invalid on first load."
    line: 1157
    claim: "그림은 ~/.config/herdr-app 기준 경로(mods/<name>/…)로 가리키고, mods/ 아래 그림을 저장하면 보이는 화면이 갱신된다. 처음에 없거나 깨져 있던 그림도 갱신된다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC4
    path: "~/.config/herdr-app/mods/devbrew-board/main.js"
    anchor: "image(`mods/${MOD}/e1-architecture.svg`).w(1240).h(685)"
    line: 1145
    claim: "시안 mod 가 아키텍처 SVG 를 image 로 싣고 overflow_x_scrollbar 로 가로로 밀게 한 실례다. 누름 영역은 겹치지 않았다. 도표는 mod 폴더에 미리 넣어 둔 파일이다."
    touches: []
    decides: [OQ3]
  - id: RC5
    path: "~/.config/herdr-app/gpui-kit.d.ts"
    anchor: "Use this when the gesture drives something else — a zoom, a value, a custom viewport"
    line: 829
    claim: "on_scroll_wheel · on_pinch(834) · on_window_mouse_move(745) · on_click(736)과 absolute · left · top 이 있다. 투명 누름 영역 겹치기와 pan · zoom 을 mod 가 직접 짤 재료는 있다. 그림이나 묶음을 통째로 확대하는 메서드는 scale · rotate · with_transformation · object_fit grep 에 나오지 않았다. 겹치기의 실동작은 확인하지 않았다."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "~/.config/herdr-app/gpui-kit.d.ts"
    anchor: "Rich HTML or Markdown text. CSS in HTML is not supported."
    line: 20770
    claim: "TextView 가 마크다운과 HTML 글을 그리되 CSS 는 지원하지 않는다. on_link_click(20773)으로 링크 누름을 가로챌 수 있다. 도표용 HTML 화면을 대신하지는 못하고 글 속 링크를 화면 이동으로 잇는 재료다."
    touches: []
    decides: [OQ3]
  - id: RC7
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md"
    anchor: "K13 — 싣는 길은 herdr 설정 폴더 아래 파일뿐이라 실행 중에 그 폴더에 파일을 써 넣어야 한다"
    line: 137
    claim: "앞선 로드맵이 같은 결론을 적어 두었다. 파일 경로로는 그림이 그려지고, 글자열 SVG 와 Mermaid 를 직접 그리는 길은 없다."
    touches: []
    decides: [OQ2, OQ3]
  # (2) 직접 그리기
  - id: RC8
    path: "~/.config/herdr-app/gpui-kit.d.ts"
    anchor: "PathBuilder / window.paint_path(path, background): NativeElement"
    line: 20425
    claim: "PathBuilder(move_to · line_to · curve_to · cubic_bezier_to · arc_to · add_polygon · dash_array, fill/stroke)로 만든 길을 paint_path(20530)로 요소처럼 놓을 수 있다. 노드와 선을 자체 부품으로 그릴 수 있다."
    touches: []
    decides: [OQ3]
  - id: RC9
    path: "~/.config/herdr-app/mods/lookout/draw_graph.js"
    anchor: "orderPicture()"
    line: 317
    claim: "설치본 Lookout 은 에픽 상자를 absolute div 로 놓고 선을 paint_path 로 깐다. 상자를 누르면 onOpen(id, cx)가 불리고, 올리면 이어진 것이 강조되고 카드가 뜬다. 같은 파일 주석(18-19 · 86)은 herdr 가 50ms 를 넘긴 그리기를 끊고, 확대 배율이 길의 px 에는 걸리지 않는다고 적는다. 그래서 배치를 캐시하고 선을 80개씩 나누며 좌표를 % 로 쓴다. 이 파일은 이 브랜치의 레포에 없다."
    touches: []
    decides: [OQ3]
  # (3) 세션과의 대화
  - id: RC10
    path: "~/.config/herdr-app/herdr.d.ts"
    anchor: "Tabs: tab.new {name?, space?, folder?, argv?, task?, focus?} (argv: an agent, task: its first message)"
    line: 64
    claim: "mod 가 run(\"tab.new\", {folder, argv, task})으로 첫 메시지를 준 새 agent 세션을 띄울 수 있다. space.new(62)도 argv · task 를 받는다. task 가 안에서 어떻게 전달되는지는 확인하지 않았다."
    touches: []
    decides: [OQ8, OQ9]
  - id: RC11
    path: "~/.config/herdr-app/AGENTS.md"
    anchor: "`hc send t3 \"text\"`"
    line: 1505
    claim: "도는 터미널에 글을 보내는 길은 hc send 이고, mod 는 hc(args) 함수(1453)로 hc 를 부를 수 있다. herdr 앱 명령 가운데 터미널에 넣는 것은 키 하나(terminal.send_key)와 클립보드 붙이기(terminal.paste)다. 입력칸 미리 채우기라는 이름의 API 는 herdr.d.ts 에 없다."
    touches: []
    decides: [OQ8]
  - id: RC12
    path: "docs/superpowers/intent/2026-12-16-session-notice-delivery-brief-context.audit.md"
    anchor: "send 는 「Paste text into a terminal and press Enter (waits for a person's unfinished draft)」"
    line: 273
    claim: "hc 0.1.23 의 --help 기록이다. hc send 는 붙여 넣고 Enter 를 치며, 사람이 쓰던 초안은 기다린다. 멈춘(blocked) 세션에는 --force 없이는 넣지 않고, --force 는 그 창에 답이 될 수 있다. --if idle|working 조건이 있다. 이 조사에서는 hc 를 돌리지 않았다."
    touches: []
    decides: [OQ8]
  - id: RC13
    path: "~/.config/herdr-app/gpui-kit.d.ts"
    anchor: "write_to_clipboard(text: string): void;"
    line: 351
    claim: "mod 는 cx.write_to_clipboard 로 클립보드에 글을 쓸 수 있다. terminal.paste(herdr.d.ts 79)와 이으면 Enter 없이 채우는 길이 될 수 있으나, 그렇게 쓴 실례는 찾지 못했고 실동작도 확인하지 않았다. 사용자의 클립보드를 덮어쓴다."
    touches: []
    decides: [OQ8]
  - id: RC14
    path: "~/.config/herdr-app/herdr.d.ts"
    anchor: "Blocks as in layouts/*.json (`{ terminal: \"t7\" }` blocks too), instead of `mod`."
    line: 449
    claim: "openOverlay 의 layout 에 실제 터미널 블록을 넣을 수 있다. 도표 곁에 대화 세션을 보이는 배치의 재료다."
    touches: []
    decides: [OQ8]
  - id: RC15
    path: "plugins/spec-distill/herdr/lookout/main.js"
    anchor: "run(\"agent.focus\", { terminal }) · run(\"terminal.peek\", { terminal })"
    line: 78
    claim: "레포판 Lookout 이 세션에 하는 일은 그 터미널로 이동과 미리보기 둘이다. 글 보내기 · 새 세션 · hc 호출은 없다."
    touches: []
    decides: [OQ8]
  - id: RC16
    path: "plugins/spec-distill/tests/test_lookout_mod_files.py"
    anchor: "ALLOWED_HERDR · test_commands_the_screen_runs"
    line: 32
    claim: "테스트가 화면이 herdr 에서 가져올 이름과 run 명령(agent.focus · terminal.peek · mod.open)을 허용 목록으로 묶는다. hc · watchFolder · openOverlay · tab.new 는 목록에 없고 fs/promises 도 막힌다. mod 원본 폴더의 파일도 mod.json · boot.py · *.js · icons/*.svg 만 허용한다. 대화 잇기나 도표 파일을 더하면 이 테스트에 닿는다."
    touches: []
    decides: [OQ3, OQ8]
  - id: RC17
    path: "docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
    anchor: "화면에서 세션의 질문에 답을 보내지 않는다 — 답은 미리보기나 그 터미널에서 한다"
    line: 44
    claim: "Lookout 설계의 하지 않는 것이다. 명령 범위도 수집기 하나와 herdr 명령(미리보기 · 이동 · 덮개 열기)으로 적었다(66). 로드맵 K7(roadmap.md 131)은 mod 가 터미널에 보낸 글이 사람 답과 갈리지 않는 위험을 적는다."
    touches: []
    decides: [OQ8]
  - id: RC18
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "hc run --bg --json --name <이름> --label role=worker --label epic=<에픽>"
    line: 93
    claim: "레포에는 리더가 hc run 으로 세션을 띄우고 hc send 로 한 줄을 보내는 관례가 있다(136). 긴 글은 파일에 쓰고 경로를 보낸다. <hc from=…> 꼬리표가 붙은 글은 사용자 지시로 읽지 않는다(140). Lookout 이 쓰는 길은 아니다."
    touches: []
    decides: [OQ8, OQ9]
  # (4) Lookout 의 자료와 화면 구조
  - id: RC19
    path: "plugins/spec-distill/herdr/lookout/main.js"
    anchor: "exec(\"python3\", argv(boot, folders, { github }), { on: machine, timeout: EXEC_TIMEOUT })"
    line: 189
    claim: "자료 길은 boot.py → 수집기 lookout_collect.py status → stdout JSON → collector.js · store.js → 화면이다. 밖으로 프로그램을 띄우는 자리는 이 하나다."
    touches: []
    decides: [OQ3, OQ10]
  - id: RC20
    path: "plugins/spec-distill/herdr/lookout/boot.py"
    anchor: "PLUGIN_PREFIX = \"spec-distill@\""
    line: 18
    claim: "boot.py 는 installed_plugins.json 에서 spec-distill 의 가장 새 판만 찾아 그 수집기를 돌린다. 수집기를 고르는 인자는 받지 않는다(결정 B37). 다른 플러그인의 자료를 보이려면 이 파일을 바꾸거나 spec-distill 수집기가 그 자료를 읽어야 한다."
    touches: []
    decides: [OQ9]
  - id: RC21
    path: "plugins/spec-distill/scripts/lookout_collect.py"
    anchor: "blank_repo · SCHEMA = 2"
    line: 138
    claim: "레포마다 내는 칸은 name · top · folders · default_branch · roadmaps · sessions · github 등이고 도표 · 모듈 칸은 없다. 새 자료를 보이려면 이 출력, store.js 의 KNOWN_SCHEMA = 2, 화면이 함께 닿는다. store.js 는 모르는 칸을 지니기만 하고 그리지 않는다."
    touches: []
    decides: [OQ3, OQ9, OQ10]
  - id: RC22
    path: "plugins/spec-distill/herdr/lookout/main.js"
    anchor: "const VIEWS = { home, inbox, board, sessions: sessionsView };"
    line: 36
    claim: "화면을 더하는 자리는 main.js 의 VIEWS, frame.js 의 SCREENS(13)와 옆줄 이름표, words.js 의 W.screens, icons/<이름>.svg 다. 레포판 go 는 {view, pick} 만 두고 뒤로 가기 이력이 없다."
    touches: []
    decides: [OQ3]
  - id: RC23
    path: "~/.config/herdr-app/mods/lookout/main.js"
    anchor: "VIEWS = { home, inbox, board, sessions: sessionsView, roadmap, epic } · go(route, cx)"
    line: 53
    claim: "설치본에는 로드맵 · 에픽 화면과 뒤로 · 앞으로 이력(past/ahead)이 있어, 상자를 눌러 다른 화면으로 들어갔다 돌아오는 구조가 이미 있다. 설치 표지는 13.12.0 이고 이 코드는 이 브랜치의 레포에 없다."
    touches: []
    decides: [OQ3, OQ9]
  - id: RC24
    path: "plugins/spec-distill/scripts/lookout_doc.py"
    anchor: "read_doc · _decoded"
    line: 71
    claim: "수집기의 doc 명령은 레포 상대경로 문서를 worktree 나 커밋에서 읽는다. 절대경로 · .. 은 거절하고 UTF-8 글만 낸다. SVG · HTML 의 글은 읽을 수 있고 PNG 는 못 읽는다. 레포판 화면은 이 명령을 아직 부르지 않고, 설치본은 docs.js 의 docArgv 로 부른다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC25
    path: "~/.config/herdr-app/mods/lookout/ui.js"
    anchor: "문서는 믿지 않는 입력이라 HTML 과 그림을 그리지 않고"
    line: 149
    claim: "설치본의 문서 화면은 마크다운 글만 보인다. 본문의 그림과 HTML 은 그리지 않고 https://github.com/ 링크만 연다. 문서에 넣은 도표는 이 화면에 나오지 않는다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC26
    path: "plugins/spec-distill/scripts/lookout_install.py"
    anchor: "폴더를 통째로 새 것으로 바꾼다(herdr 가 써 넣은 파일 포함)"
    line: 10
    claim: "설치는 원본을 <herdr 홈>/mods/lookout 에 복사하고, 판이 다르면 폴더를 통째로 바꾼다. 실행 중 mods/lookout 아래에 써 둔 도표 파일은 판이 바뀔 때 사라진다. 이 브랜치 판으로 설치하면 지금의 설치본(13.12.0)도 바뀐다."
    touches: []
    decides: [OQ3, OQ9]
  - id: RC27
    path: "~/.config/herdr-app/herdr.d.ts"
    anchor: "export function watchFolder(path: string): FolderWatch;"
    line: 558
    claim: "mod 가 폴더(하위 포함)의 바뀜을 기다릴 수 있다. 이 머신만, 동시에 64 폴더까지다. 레포의 도표 원본이 바뀌면 다시 읽는 재료다. 레포판 Lookout 은 쓰지 않고 1분마다 다시 수집한다."
    touches: []
    decides: [OQ2, OQ10]
  - id: RC28
    path: "docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
    anchor: "대기 · 설계 · 계획 · 구현 · 완료"
    line: 155
    claim: "에픽 단계 다섯은 수집기 쪽이 git 에서 계산한 값이고 화면은 따로 계산하지 않는다. 로드맵 · 에픽 단위 상태이며 모듈 단위 상태는 수집기 출력에 없다."
    touches: []
    decides: [OQ10]
  - id: RC29
    path: "docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
    anchor: "아키텍처 자리 — 문서가 그림을 싣는 약속이 아직 없으므로"
    line: 247
    claim: "Lookout 설계는 아키텍처 자리를 비워 두었고, 그림의 원본을 무엇으로 두고 낡음을 어떻게 아는지는 E3 로 미뤘다(48 · 431)."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC30
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md"
    anchor: "D34 — diagram-design 이 쓰는 HTML 은 도표의 원본 파일로 인정한다"
    claim: "E3 묶음은 diagram-design HTML 을 도표 원본으로 인정한다. 사람이 보는 것과 에이전트가 읽는 것을 어떻게 같게 할지(그 묶음의 OQ18)는 열려 있고, 화면이 무엇을 읽어 그리는지도 미뤄 두었다. E3 는 아직 안 끝난 같은 주제의 에픽이라 범위가 겹친다."
    touches: []
    decides: [OQ2, OQ3]
  # (5) diagram-design 결과물
  - id: RC31
    path: "~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/skills/diagram-design/assets/example-architecture.html"
    anchor: "<rect x=\"220\" y=\"240\" width=\"144\" height=\"64\" rx=\"6\" …/> … <text …>Cloudflare</text>"
    line: 120
    claim: "기본 정적 아키텍처 예제는 노드가 이름 없는 rect 와 text 의 나열이고 노드 · 이어짐을 가리키는 data-* 가 없다. 자리는 좌표로 읽히지만 이름과 이어짐은 짐작해야 한다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC32
    path: "~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/skills/diagram-design/SKILL.md"
    anchor: "Give each service group a unique `data-node` key; wrap each arrow and its label in one group with `data-from`, `data-to`, and `data-kind`"
    line: 196
    claim: "요청할 때만 만드는 인터랙티브 문서(Architecture · Data flow)는 노드 키와 이어짐을 data-node · data-from · data-to · data-kind 로 남긴다. 자리는 그룹 안 rect.node-box 의 x · y · width · height 다. 한 도표는 노드 9 · 화살표 12 까지이고 넘으면 개요와 상세로 나누라고 한다(159-171)."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC33
    path: "~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/skills/diagram-design/references/type-architecture.md"
    anchor: "## Containment — `data-node-id`, `data-scope-id`, `data-parent`, `data-target`, `data-peering`"
    line: 88
    claim: "포함 관계 변형(data-grammar=\"architecture-containment\")은 노드 id · 부모 · 대상을 다른 이름의 속성으로 남기고 검사 스크립트가 확인한다. 인터랙티브 문서의 data-node 와 속성 이름이 다르다. 모든 결과물에 공통인 노드 속성은 없다."
    touches: []
    decides: [OQ2]
  - id: RC34
    path: "~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/skills/diagram-design/scripts/export_svg.py"
    anchor: "export_svg_document"
    line: 1628
    claim: "내보내기는 첫 <svg> 만 떼어 CSS 를 싣고 defs id 에 접두를 붙인다. 코드를 읽은 바로는 SVG 안의 data-* 속성은 그대로 남는다(rewrite_tag 1345 · normalize_tag 1526 이 다른 속성을 그대로 돌려준다). SVG 밖의 data-detail 설명은 빠진다. 기본은 웹 글꼴 @import 를 싣고 --system-fonts 로 뺀다. 돌려 보지는 않았다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC35
    path: "~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/skills/diagram-design/assets/template-explore.html"
    anchor: "g[data-node][data-role][aria-label] · data-diagram-explore 스크립트"
    line: 157
    claim: "인터랙티브 템플릿은 브라우저 DOM 스크립트(querySelectorAll · addEventListener · location.search, 200-298)와 CSS 에 기댄다. 하는 일은 고정 · 이웃 강조 · 종류 거르기이고 다른 도표로 들어가는 동작은 없다. 컨트롤러 본문은 템플릿과 같아야 한다(docs/adr/0021)."
    touches: []
    decides: [OQ3]
  - id: RC36
    path: "~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/skills/diagram-design/references/type-architecture.md"
    anchor: "Edges come only from evidence · Stamp the commit"
    line: 113
    claim: "코드베이스를 그릴 때의 절차가 이미 있다. 근거 없는 화살표를 그리지 않고, 짧은 커밋 해시를 도표에 찍고, 화살표마다 근거 줄을 채팅에 보고한다. 근거 표는 도표 파일이 아니라 채팅에 남는다."
    touches: []
    decides: [OQ2, OQ10]
unanswered: "image() 가 레포 절대경로를 받는지, 투명 영역 겹치기의 실동작, 그림 통째 확대 메서드 유무, Enter 없이 입력칸을 채우는 길의 실동작, herdr 가 diagram-design SVG 의 CSS 를 제대로 그리는지, 설치본 Lookout(13.12.0 표지)이 어느 브랜치의 것인지 — 창이나 명령을 돌려 봐야 안다"
```

### 조사 4 — open-researcher · R1 · 묶음 1

조사 결과입니다(확인한 날은 모두 2026-12-28). 판정과 추천은 하지 않았습니다.

**읽을 때 알아 둘 것**
- WebFetch 는 작은 모델이 페이지를 요약해 돌려줍니다. 웹 수치는 그 요약을 거친 값입니다.
- diagram-design 과 herdr 형 정의는 이 컴퓨터의 설치본 파일을 직접 읽었습니다.
  - `~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/`
  - `~/.config/herdr-app/AGENTS.md`, `gpui-kit.d.ts`, `herdr.d.ts`
- 이 두 가지의 evidence `url` 은 같은 내용의 공개 자리입니다. 그 주소의 파일과 글자까지 대조하지는 않았습니다.
- `version.used` 의 「레포에서 안 씀」은 레포를 도구 이름으로 검색해, 걸린 파일이 문서 · CHANGELOG · 비밀값 검사 테스트뿐이었다는 뜻입니다. 걸린 파일을 하나씩 열어 보지는 않았습니다.

## 도구 여섯 칸 표

별은 GitHub 별, npm · PyPI 는 2026-12-21~27 전후 주간 내려받기 수입니다. 「공개 권고 0건」은 그 저장소의 GitHub 보안 권고 목록이 비어 있었다는 뜻이고, 안전하다는 뜻은 아닙니다.

| 도구 | 만든 쪽 공식 | 널리 쓰임 | 최근 릴리스 | 안정 단계 | 실행 · 닿는 곳 / 알려진 보안 | 라이선스 |
|---|---|---|---|---|---|---|
| diagram-design | 예(Cathryn Lavery / LittleMight) | 별 84.4k | 2.6.286, 마지막 push 12-26. GitHub 릴리스 날짜는 확인 못 함 | 확인 못 함 | 로컬 파이썬 스크립트. 그림을 열 때 Google Fonts 요청. PNG · PDF 는 Playwright. 공개 권고 0건. 자동 스캐너가 온보딩의 URL 읽기를 간접 프롬프트 주입 위험으로 표시(2차, 다른 저장소의 재배포본일 수 있음) | MIT |
| herdr-app | 예(herdrdev) | 별 4.4k | 0.1.21 (12-08) | 0.x. 공식 단계 표기는 확인 못 함 | mod 는 격리 없는 신뢰 코드(프로그램 실행 · 네트워크 · 파일). 권고는 검색에서 못 찾음 | Apache-2.0 |
| LikeC4 | 예 | 별 6.7k, npm 주 31만 | v1.62.0 (12-16) | 1.x | Node CLI. PNG · JPG 는 Playwright. MCP 는 stdio 또는 HTTP. 권고 1건(CVE-2025-55182, React 의존성, critical, 2025-12) | MIT |
| Structurizr | 예 | 별 636(합쳐진 새 저장소). 내려받기 수는 확인 못 함 | v2026.10.26 (10-26) | 확인 못 함 | Java 21 또는 Docker. PNG · SVG 는 브라우저 기반 렌더러. MCP 는 로컬 또는 mcp.structurizr.com. 공개 권고 0건 | Apache-2.0 |
| D2 | 예(Terrastruct) | 별 26.3k | v0.12.1 (12-26) | 0.x | 단일 CLI. 공개 권고 0건 | MPL-2.0 |
| Mermaid | 예 | 별 91.7k, npm 주 3,034만 | 13.0.0 (12-16) | 안정 판 | 브라우저 JS. 2026 년에만 권고 9건(주로 medium. 주입 · DoS · prototype pollution, 11.16.1 에서 고침). 2025-08 architecture 도표 XSS 는 critical(11.10.0 에서 고침) | MIT |
| IcePanel | 예(상용) | 확인 못 함 | 호스팅 서비스라 해당 없음 | 옛 npm MCP 는 beta 이고 폐기 예정, 원격 MCP 로 대체 | 모델이 IcePanel 서버에 있음. OAuth 또는 API 키. 보안은 확인 못 함 | 상용(MCP 는 유료 요금제만) |
| Ilograph | 예(상용) | 확인 못 함 | 확인 못 함(skill 발표 2026-09-09) | 확인 못 함 | 데스크톱 앱 · CLI. 활성화 뒤 인터넷 없이 동작. 보안은 확인 못 함 | 상용(1~10석 월 $11.99/석, 2차 요약). 공식 skill 의 라이선스는 확인 못 함 |
| Archi | 예 | 별 1.3k | 5.12.1 (12-10) | 5.x | 데스크톱 앱. 보안은 확인 못 함. MCP 는 제3자(`mcp-archimate` 0.8.0, GPL-3.0) | MIT |
| CodeBoarding | 예 | 별 2.7k | v0.14.3 (11-09) | 0.x | 정적 분석 + LLM. 코드 발췌를 모델 제공자에게 보낼 수 있음. 보안은 확인 못 함 | MIT |
| dependency-cruiser | 예 | 별 7.6k, npm 주 1,249만 | v18.9.1 (12-08) | 안정 판 | 로컬 정적 분석(JS/TS). 보안은 확인 못 함 | MIT |
| ArchUnit | 예(TNG) | 별 3.9k | v1.5.1 (09-25) | 1.x | Java 테스트 안에서 실행. 보안은 확인 못 함 | Apache-2.0 |
| import-linter | 예 | PyPI 주 1,162만 | 2.18 (12-17) | Production/Stable | 로컬 파이썬 import 분석. 보안은 확인 못 함 | BSD-2-Clause |
| fiberplane/drift | 예(Fiberplane) | 별 162 | v0.10.1 (06-22), 이후 push 없음 | 0.x | 로컬 바이너리. 보안은 확인 못 함 | MIT |

## 「그림과 글이 어긋나지 않게」 하는 방법과 약점

「약점」 가운데 근거 칸에 「추론」이라고 적은 것은 제가 끌어낸 것입니다.

| 방법 | 실제 예 | 약점 | 근거 |
|---|---|---|---|
| 모델 하나에서 그림과 글을 함께 생성 | LikeC4(JSON · Markdown · 그림), Structurizr(JSON · SVG · 정적 사이트) | 그림 모양은 그 도구의 렌더러가 정한다. diagram-design 에는 모델 파일을 받아 자동으로 그리는 길이 없고 에이전트가 HTML 을 쓴다. 그래서 모델과 그림 사이에 대조가 따로 필요하다 | 앞은 문서, 뒤는 추론 |
| 그림 파일 안에 자료 심기 | draw.io SVG(편집용 사본 포함), PlantUML PNG 메타데이터, diagram-design `data-block-*` | draw.io 의 Optimize 는 `data-cell-id` 를 지운다. diagram-design 검사기는 자료와 그려진 위치 · 선이 맞는지 보지 않는다 | 문서 |
| 그림을 원본으로 두고 글을 뽑기 | diagram-design `--registry` → `.registry.json` | 요청할 때만 만든다. 일반 Tree 에서는 블록과 부모만 나오고 연결선은 안 나온다. 설치본에는 뽑는 스크립트가 없어 에이전트가 절차대로 만든다 | 문서 |
| 해시로 낡음 알리기 | fiberplane/drift, CodeBoarding `fingerprint.json` | 묶인 코드가 바뀐 것만 안다. 글이 맞는지는 보지 않고, 묶지 않은 코드는 못 본다 | 문서 |
| 코드와 규칙을 CI 에서 대조 | import-linter, dependency-cruiser, ArchUnit | import 수준만 본다. 아직 안 만든 부분은 대조할 코드가 없다 | 뒤는 추론 |

```yaml
evidence:
  # --- 4. diagram-design ---
  - url: "https://github.com/cathrynlavery/diagram-design/blob/HEAD/docs/adr/0010-block-registry-metadata-contract.md"
    supports: current
    claim: "diagram-design 에는 노드 정보를 남기는 규칙이 있다. 「Traceable block decomposition」 패턴은 블록마다 data-block-id · parent · name · input · output · constraint · assumption · impl(코드 경로)을 HTML 에 적고, --registry 로 .registry.json 을 뽑는다. 이 ADR 은 도표 옆에 손으로 관리하는 YAML/JSON 을 두는 안을 「조용히 어긋날 수 있는 둘째 원본」이라며 기각했다."
    touches: []
    decides: [OQ2, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "레포에 고정된 판 없음(이 컴퓨터 설치본 2.6.286)", latest: "2.6.286"}
    certainty: confirmed
  - url: "https://github.com/cathrynlavery/diagram-design/blob/HEAD/skills/diagram-design/references/export-registry.md"
    supports: current
    claim: "registry 의 한계: Tree 배치의 블록 분해와 Procedure chart 에만 쓴다. 일반 Tree 의 JSON 키는 고정이라 상태(planned 등) 칸과 연결선이 없다(connectors 는 Procedure chart 만). 자동으로 만들지 않고 요청할 때만 만든다. id 중복 · 부모 누락 검사는 verify-block-registry.py 가 따로 하는데, 이 스크립트는 설치본 skill 이 아니라 저장소 checkout 에만 있다. 자료가 그려진 위치 · 선과 맞는지는 아무도 검사하지 않는다."
    touches: []
    decides: [OQ2, OQ10]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "2.6.286(설치본)", latest: "2.6.286"}
    certainty: confirmed
  - url: "https://github.com/cathrynlavery/diagram-design/blob/HEAD/docs/adr/0021-optional-connection-exploration-controller.md"
    supports: current
    claim: "Architecture · Data flow 도표는 요청하면 탐색형 HTML 로 만들 수 있다. 노드에 data-node, 선 묶음에 data-from · data-to · data-kind, 설명에 data-detail 을 적으므로 연결선까지 기계로 읽을 수 있는 표시가 남는다. 다만 이것을 JSON 으로 뽑는 공식 길은 찾지 못했고, 스크립트는 템플릿과 글자 그대로 같아야 해서 다른 도표로 들어가는 동작을 거기에 더할 수 없다. block registry 도표에는 이 기능을 쓰지 않는다고 못 박았다."
    touches: []
    decides: [OQ2, OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "2.6.286(설치본)", latest: "2.6.286"}
    certainty: confirmed
  - url: "https://github.com/cathrynlavery/diagram-design/blob/HEAD/docs/adr/0012-architecture-delta.md"
    supports: alternative
    claim: "Architecture delta 유형은 앞 · 뒤 두 구조를 나란히 그리고 요소마다 data-object-id 와 data-status(added · removed · changed · moved · rewired · unchanged)를 단다. 한 비교에 컴포넌트 8개 · 관계 10개가 한도다. 저자는 검사기가 그림 안의 일관성만 보장하고 실제 시스템과 맞는지는 보장하지 못한다고 적었다."
    touches: []
    decides: [OQ10, OQ2]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "2.6.286(설치본)", latest: "2.6.286"}
    certainty: confirmed
  - url: "https://github.com/cathrynlavery/diagram-design/blob/HEAD/skills/diagram-design/SKILL.md"
    supports: current
    claim: "도표 한 장의 한도는 노드 9 · 화살표 12 이고 넘으면 overview + detail 로 나누라고 한다. 가져오기에서 faithful 을 고르면 24개까지다. 입력은 draw.io · Mermaid · Excalidraw · PlantUML 이고 노드 · 선 · 묶음 digest 를 뽑은 뒤 에이전트가 다시 그린다(자동 변환이 아님). 임의의 JSON 모델을 받는 길은 문서에 없다. 함께 오는 MCP 서버는 check · render · export 만 하고 그림을 만들지 않는다."
    touches: []
    decides: [OQ2, OQ3, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "2.6.286(설치본)", latest: "2.6.286"}
    certainty: confirmed
  - url: "https://github.com/cathrynlavery/diagram-design/blob/HEAD/skills/diagram-design/references/export.md"
    supports: current
    claim: "SVG 내보내기는 Playwright 없이 되고 페이지의 CSS 를 SVG 안으로 옮긴다. 원본에 Google Fonts 링크가 있으면 SVG 에 @import 를 넣으며 --system-fonts 로 끌 수 있다. 원격 글꼴을 읽지 않는 뷰어에서는 글꼴이 바뀐다. PNG · PDF 는 Playwright 가 필요하다. 내보내기는 도표를 만들 때 자동으로 되지 않고 매번 요청해야 한다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "2.6.286(설치본)", latest: "2.6.286"}
    certainty: confirmed
  - url: "https://api.github.com/repos/cathrynlavery/diagram-design"
    supports: current
    claim: "공개 저장소, 만든 이 Cathryn Lavery, MIT, 별 84,426, 2026-04-16 생성, 마지막 push 2026-12-26, 열린 이슈(PR 포함) 39."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed

  # --- 5. herdr ---
  - url: "https://github.com/herdrdev/herdr-app/blob/HEAD/defaults/AGENTS.md"
    supports: current
    claim: "herdr mod 는 HTML · CSS · 웹뷰 · Node API 를 쓸 수 없다고 명시돼 있다(원문: You can't: use HTML, CSS, a web view, Node APIs or setTimeout). 따라서 diagram-design 의 HTML 을 mod 화면에 그대로 띄우는 길은 없다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "0.1.21(레포 스크립트 주석이 잰 판. 지금 설치된 판은 확인 못 함)", latest: "0.1.21"}
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-app/blob/HEAD/defaults/AGENTS.md"
    supports: current
    claim: "mod 는 image(\"mods/<이름>/그림.svg\") 로 SVG · PNG · JPEG 를 원래 색으로 그린다(svg() 는 한 색 아이콘용). 경로는 herdr 홈(~/.config/herdr-app) 기준이라 그림 파일이 그 아래 있어야 한다. mods/ 아래 그림을 저장하면 보이는 화면이 바로 바뀐다."
    touches: []
    decides: [OQ3, OQ10]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "0.1.21(위와 같음)", latest: "0.1.21"}
    certainty: confirmed
  - url: "https://github.com/herdrdev/herdr-app/blob/HEAD/defaults/AGENTS.md"
    supports: both
    claim: "클릭은 요소 단위다. div 등에 .on_click 을 달며, 휠(on_scroll_wheel) · 마우스 이동 · 크기 변화도 받는다. 형 정의에서 image() 로 그린 SVG 안쪽 도형의 클릭을 받는 길은 찾지 못했다. 여기서 끌어낸 두 길(추론): (가) 그림 위에 노드 좌표대로 투명 div 를 겹쳐 on_click 을 단다. (나) window.paint_path(선 · 곡선 · 호 · 점선)와 div 로 노드 · 선을 직접 그린다. (가)는 노드 id 와 좌표를, (나)는 노드 · 선 자료를 mod 가 읽을 수 있는 글로 요구한다."
    touches: []
    decides: [OQ3, OQ2]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "0.1.21(위와 같음)", latest: "0.1.21"}
    certainty: uncertain
  - url: "https://github.com/herdrdev/herdr-app/blob/HEAD/defaults/AGENTS.md"
    supports: alternative
    claim: "그 밖의 길: open_url 과 Link 는 시스템 브라우저로 http(s) 주소를 연다. TextView.html 은 HTML 글을 그리지만 CSS 를 지원하지 않는다. readTextFile 은 UTF-8 글을 1 MiB 까지 읽고 다른 컴퓨터의 파일도 읽는다. exec 로 프로그램을 돌릴 수 있다. open_url 로 로컬 file:// 이 열리는지는 확인하지 못했다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "0.1.21(위와 같음)", latest: "0.1.21"}
    certainty: confirmed
  - url: "https://docs.rs/crate/gpui/0.2.2/source/src/svg_renderer.rs"
    supports: current
    claim: "herdr 가 쓰는 화면 엔진 GPUI 의 공개판은 SVG 를 usvg/resvg 로 래스터화하고 시스템 글꼴만 불러온다. 그래서 Google Fonts @import 가 든 SVG 는 herdr 안에서 다른 글꼴로 보일 가능성이 크다(추론). herdr 는 자기 사본의 GPUI 를 싣고 있어 똑같은지는 실제로 그려 봐야 한다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://github.com/ogulcancelik/herdr-browser"
    supports: alternative
    claim: "herdr 터미널 칸에 Chromium 화면을 그림 프레임으로 흘려 보이는 플러그인이 있었으나 더 이상 유지하지 않고 Terminal Browser(Electron)를 권한다. mod 화면이 아니라 터미널 칸의 기능이다. 마지막 push 2026-08-22, MIT, 별 369. 클릭 전달은 README 에서 확인 못 함."
    touches: []
    decides: [OQ3, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/herdrdev/herdr-app/HEAD/docs/security.md"
    supports: current
    claim: "mod 는 herdr 안에서 도는 신뢰된 JavaScript 이며 격리가 없다. 사용자 환경으로 프로그램 실행 · URL 요청 · 파일 읽기가 되고 요청마다 묻지 않는다. 파일 쓰기 API 는 herdr 홈으로 제한되지만 문서 스스로 보안 경계가 아니라고 적었다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/herdrdev/herdr-app/HEAD/CHANGELOG.md"
    supports: current
    claim: "herdr-app 최신은 0.1.21(2026-12-08)이고 changelog 에 웹뷰 · SVG 관련 항목이 없다. 0.1.12 부터 mod 의 그림은 파일을 저장하면 갱신된다. 저장소는 2026-10-16 에 만들어졌고 Apache-2.0 이다(GitHub API)."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "0.1.21(레포 스크립트 주석)", latest: "0.1.21"}
    certainty: confirmed

  # --- 1. 모델 하나에서 여러 그림 ---
  - url: "https://likec4.dev/dsl/views/predicates/"
    supports: alternative
    claim: "LikeC4 는 자체 DSL 글 파일(모델 + 여러 view)이다. 요소의 `view of X` 가 그 요소를 누를 때 열리는 기본 그림이 되고, include ... with { navigateTo 뷰 } 로 요소나 관계를 다른 그림에 잇는다. 태그와 metadata 로 그림에 넣고 뺄 것을 거른다."
    touches: []
    decides: [OQ2, OQ3, OQ6, OQ10]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "레포에서 안 씀", latest: "1.62.0"}
    certainty: confirmed
  - url: "https://likec4.dev/dsl/model/"
    supports: alternative
    claim: "LikeC4 요소는 태그(예: #next, #deprecated), 키-값 metadata, 소스 상대경로 링크(../src/index.ts#L1-L10)를 가진다. 만든 것 · 계획을 뜻하는 전용 status 칸은 문서에서 찾지 못했고, 태그나 metadata 와 스타일 규칙으로 나타내는 꼴이다."
    touches: []
    decides: [OQ10, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "레포에서 안 씀", latest: "1.62.0"}
    certainty: confirmed
  - url: "https://likec4.dev/tooling/cli/"
    supports: alternative
    claim: "LikeC4 CLI 의 export 형식은 png · jpg(둘 다 Playwright) · json · markdown(Mermaid 포함) · drawio 이고, 단일 HTML 사이트 빌드와 mermaid · dot · d2 · plantuml 생성이 있다. 이 문서에 직접 SVG 내보내기는 없다."
    touches: []
    decides: [OQ2, OQ3, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "레포에서 안 씀", latest: "1.62.0"}
    certainty: confirmed
  - url: "https://likec4.dev/tooling/mcp/"
    supports: alternative
    claim: "LikeC4 공식 MCP 서버는 요소 · 관계 경로 · 태그 · metadata 조회, 뷰 읽기와 렌더, 삭제 영향(removal-impact), 요소 비교(element-diff)를 준다. 공식 skill 은 likec4-dsl 과 code-to-likec4(TS/JS · Python · Java 코드에서 모델 생성) 둘이고 Claude Code 를 지원한다고 적혀 있다."
    touches: []
    decides: [OQ2, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "레포에서 안 씀", latest: "1.62.0"}
    certainty: confirmed
  - url: "https://docs.structurizr.com/export"
    supports: alternative
    claim: "Structurizr 는 DSL 또는 JSON workspace 하나에서 PlantUML · Mermaid · 정적 HTML 사이트 · PNG · SVG · JSON 을 내보낸다. PNG · SVG 는 브라우저 기반 렌더러로 그린다."
    touches: []
    decides: [OQ2, OQ3, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "레포에서 안 씀", latest: "v2026.10.26"}
    certainty: confirmed
  - url: "https://docs.structurizr.com/ai/mcp"
    supports: alternative
    claim: "Structurizr 공식 MCP 서버는 DSL 검증 · JSON 변환 · 검사, Mermaid/PlantUML 내보내기, 서버 workspace 읽기 · 쓰기를 준다. Docker 나 Java 21 로 직접 돌리거나 mcp.structurizr.com 을 쓴다(이 경우 모델이 외부로 나간다)."
    touches: []
    decides: [OQ2, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://docs.structurizr.com/ui/diagrams/filtered-view"
    supports: alternative
    claim: "Structurizr 는 상태를 태그로 나타내고, 밑그림 하나 위에 태그로 거른 filtered view 둘을 얹어 현재 상태와 미래 상태를 보이는 쓰임을 공식 문서가 예로 든다. 정적 뷰에만 되고 배치를 공유한다. (이 페이지는 직접 열지 못했고 검색 결과의 발췌로 확인했다.)"
    touches: []
    decides: [OQ10, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://developer.icepanel.io/core-concepts/model-objects"
    supports: alternative
    claim: "IcePanel 은 모델 객체와 연결에 상태 칸을 두고 값은 live · future(계획됐으나 아직 안 만듦) · deprecated · removed 넷이다. API 로 상태를 걸러 조회한다. 진행 중을 뜻하는 값은 없다."
    touches: []
    decides: [OQ10]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://docs.icepanel.io/integrations/mcp-server"
    supports: alternative
    claim: "IcePanel MCP 서버는 유료 요금제에서만 되고 원격 서버(mcp.icepanel.io)다. 모델 · 연결 · 도표 · flow · ADR 의 읽기와 쓰기를 지원하며, 쓰기는 기존 조직에서 기본으로 꺼져 있다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://pubs.opengroup.org/architecture/archimate32-doc.singlepage"
    supports: alternative
    claim: "ArchiMate 는 시간에 따른 구조를 Plateau(한 기간 동안 비교적 안정된 구조 상태)와 Gap(두 Plateau 의 차이)이라는 표준 요소로 나타낸다. Archi(5.12.1, 2026-12-10, MIT)가 이 언어의 공개 도구다. (검색 결과 발췌로 확인. 표준 원문은 열지 않았다.)"
    touches: []
    decides: [OQ10]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/terrastruct/d2/HEAD/README.md"
    supports: alternative
    claim: "D2 는 글 DSL 이고 SVG 를 낸다. 공식 MCP(d2 mcp) · 공식 agent skill · Claude Code 플러그인이 있다. d2lang.com/tour/linking 에 따르면 도형의 link: layers.x 로 다른 보드에 들어가고 위쪽 이동 막대로 돌아온다. 만든 것 · 계획을 나타내는 전용 칸은 찾지 못했다."
    touches: []
    decides: [OQ2, OQ3, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "레포에서 안 씀", latest: "0.12.1"}
    certainty: confirmed
  - url: "https://www.ilograph.com/blog/posts/announcing-ilograph-agent-skills/"
    supports: alternative
    claim: "Ilograph 는 2026-09-09 에 공식 agent skill 을 냈다. 코드베이스의 sequence 도표를 만들고 관리하며 도표에 GitHub 코드로 가는 인용 링크를 단다. 구조 지도가 아니라 흐름 도표용이다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed

  # --- 2. 어긋남 막기 ---
  - url: "https://www.drawio.com/doc/faq/export-to-svg"
    supports: alternative
    claim: "draw.io 는 편집할 수 있는 도표 자료를 SVG 안에 함께 심어 파일 하나가 그림이자 원본이 되게 한다. Optimize 를 켜면 data-cell-id 가 지워지고, 선택 영역만 내보내면 그 페이지만 담긴다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/fiberplane/drift"
    supports: alternative
    claim: "drift 는 Markdown 문서를 코드 파일 · 심볼에 묶고 drift.lock 에 지문을 적어, 묶인 코드가 바뀌면 CI 에서 실패시킨다. TS · Python · Rust · Go · Zig · Java 는 문법 트리 지문이라 서식 변경은 무시하고, 다른 언어는 원문 비교다. 문서가 맞는지는 검사하지 않고 묶지 않은 코드는 못 본다. 최신 v0.10.1(2026-06-22), 별 162."
    touches: []
    decides: [OQ2, OQ6, OQ10]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2611.29916"
    supports: both
    claim: "공개 프로젝트 3,346곳의 에이전트 맥락 파일 3,602개를 잰 연구다. 경로를 적은 글의 실제 오류는 약 2.2% 로 낮았고, 낡은 것의 약 61% 는 고쳐졌는데 대부분 코드를 옮긴 같은 커밋에서였다. 의존 규칙은 184개 중 33개(18%)가 적은 날부터 코드와 어긋나 있었고 나중에 새로 깨진 것은 드물었다. 논의에서 「목표」인 규칙은 목표라고 표시하고 CI 에서 대조하라는 시사점이 나온다."
    touches: []
    decides: [OQ2, OQ10]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2407.10972"
    supports: both
    claim: "VGBench: LLM 이 벡터 그림을 코드로 읽고 답한 정확도는 SVG 가 의미 수준이 높은 글 형식보다 낮았다. GPT-4 는 SVG 54.9 · TikZ 81.0 · Graphviz 84.5, GPT-4o 는 64.4 · 79.8 · 80.8, Gemini 1.5 Pro 는 53.4 · 77.8 · 77.4(%). 2024 년 모델이고 형식마다 그림 종류가 달라 순수한 형식 비교는 아니다(뒤 문장은 조사자의 주의)."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2607.02853"
    supports: both
    claim: "UML 클래스 도표 그림에서 화살표 하나를 뒤집으면 공개 VLM 8종의 관계 방향 정확도가 평균 33.48%(더 어려운 조건 45.28%), GPT-5.4 계열은 어려운 조건에서 평균 18.62% 떨어졌다. 모델이 그림의 화살표 대신 흔한 관계를 짐작해 답한다는 증거다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2311.09862"
    supports: both
    claim: "위와 반대쪽 결과다. GraphTMI(2023)는 그래프 분류 과제에서 GPT-4V 에 그림으로 준 쪽이 글로 준 쪽보다 낫다고 보고했다. 구조 도표를 읽는 과제는 아니다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2310.04560"
    supports: both
    claim: "같은 그래프라도 글로 적는 방식에 따라 LLM 의 추론 정확도가 과제별로 4.8~61.8% 달라졌다(2023)."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://www.springerprofessional.de/en/uncovering-llm-s-capabilities-in-model-based-question-answering-/52530624"
    supports: both
    claim: "UML 클래스 도표 질의응답에서 PlantUML 이 JSON 보다 이해 정확도가 꾸준히 높고 모델이 복잡할수록 차이가 크며 토큰도 훨씬 적었다고 한다(2026). 원문 페이지가 503 이라 검색 발췌로만 봤고 수치는 확인하지 못했다."
    touches: []
    decides: [OQ2]
    source_kind: secondary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://arxiv.org/abs/2602.11988"
    supports: both
    claim: "저장소 수준 맥락 파일이 코딩 에이전트에 늘 도움이 되지는 않는다. LLM 이 만든 파일은 8개 설정 중 5개에서 성능을 낮췄고 개발자가 쓴 파일은 평균 2.4% 올렸다(v1). 다른 문서가 없을 때는 LLM 이 만든 파일도 평균 2.7% 올렸다. 구조 지도를 따로 잰 것은 아니며 검색 발췌로 확인했다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain

  # --- 3. 코드에서 그림 · 정확도 · 어긋남 ---
  - url: "https://repowise.dev/blog/guides/generate-architecture-diagram-from-github-repo"
    supports: alternative
    claim: "파일 목록 · README · 일부 소스를 LLM 에 주는 GitDiagram 은 Flask 의 모듈 24개 중 15개만 그렸고, 가장 많이 import 되는 globals.py 와 helpers.py 를 빠뜨렸다(정답은 ast 로 뽑은 import 78개). 경쟁 제품을 만드는 회사가 레포 하나로 한 시험이다."
    touches: []
    decides: [OQ6]
    source_kind: secondary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2604.08293"
    supports: alternative
    claim: "LLM 으로 저장소의 구조 문서를 만드는 CIAO 를 개발자 22명이 자기 저장소로 평가했다. 컴포넌트 도표는 18명이 긍정이었으나 자유 의견에서 가장 많은 지적이 도표 오류(32회: 빠짐 · 오해를 부름)였고 배포 관계(14회)가 뒤를 이었다. 저장소당 평균 $1.19, 약 3분. 정확도 실측이 아니라 인식 조사다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2607.23774"
    supports: alternative
    claim: "Semref: 기존 구조 복원 도구 10종의 결과를 LLM + 의존성 분석으로 다듬으면 정답 구조가 공개된 9개 프로젝트에서 정규화 향상 17.72~43.35% 를 얻었다. 정적 분석만의 결과에 고칠 여지가 크다는 뜻이기도 하다(뒤 문장은 추론)."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2601.13007"
    supports: alternative
    claim: "ArchAgent 는 정적 분석 + 코드 나누기 + LLM 합성으로 구조를 복원하며, 의존성 맥락을 주면 실제 규모 저장소에서 정확도가 올랐다고 보고한다. 초록에는 수치가 없다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/CodeBoarding/CodeBoarding/HEAD/README.md"
    supports: alternative
    claim: "CodeBoarding 은 정적 분석으로 심볼과 관계를 뽑고 LLM 이 컴포넌트 설명을 쓴다. .codeboarding/analysis.json 하나(컴포넌트 · 관계 · 소스 위치 · 중첩 도표)에서 Markdown(Mermaid) · HTML 을 렌더하고, fingerprint.json 과 견줘 바뀐 부분만 다시 분석한다. 정확도 수치는 밝히지 않았다. 지원 언어 목록에 셸과 Markdown 은 없다."
    touches: []
    decides: [OQ2, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "레포에서 안 씀", latest: "v0.14.3"}
    certainty: confirmed
  - url: "https://import-linter.readthedocs.io/en/stable/"
    supports: alternative
    claim: "import-linter 는 파이썬 모듈 사이 import 를 계약(Layers · Forbidden · Protected · Independence · Acyclic siblings 등)으로 적고 어기면 알린다. 같은 일을 dependency-cruiser 는 JS/TS, ArchUnit 은 Java 에서 한다. 셋 다 코드와 규칙을 견주며, skill 글(Markdown)이나 셸 호출로 이어진 관계는 대상이 아니다(뒤 문장은 추론)."
    touches: []
    decides: [OQ6, OQ10]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "레포에서 안 씀", latest: "import-linter 2.18"}
    certainty: confirmed
  - url: "https://docs.structurizr.com/java/component"
    supports: alternative
    claim: "Structurizr 의 component finder 는 Java 바이트코드와 소스에서 규칙에 맞는 컴포넌트를 찾아 모델에 넣는다(Java API 와 DSL !components). Java 전용이고 일부 문서는 후원자에게 먼저 공개된다. (검색 결과 발췌로 확인.)"
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://www.archyl.com/features/drift-detection"
    supports: alternative
    claim: "Archyl(상용)은 문서화한 C4 모델과 코드 스캔 결과를 견줘 0~100% 점수를 내고 CI 를 막을 수 있다고 한다. 계산법과 한계는 페이지에서 확인하지 못했다. 회사의 자기 설명이다."
    touches: []
    decides: [OQ6, OQ10]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/herdr/lookout/ui.js"
    anchor: "export function icon(name, size = 16)"
    claim: "Lookout 은 지금 그림을 svg() 한 색 아이콘으로만 그린다. lookout 폴더를 검색해 image() · paint_path · open_url 을 쓰는 자리는 찾지 못했다. 밖으로 여는 링크는 link() 한 곳이고 https://github.com/ 로 시작하는 주소만 연다."
    touches: []
    decides: [OQ3]
  - id: RC2
    path: "plugins/spec-distill/herdr/lookout/frame.js"
    anchor: "export const SCREENS = [\"home\", \"inbox\", \"board\", \"sessions\"];"
    claim: "Lookout 화면은 넷이고 왼쪽 메뉴가 on_click 으로 view.go({ view, pick }) 를 불러 옮겨 간다. 화면과 고른 항목(pick)을 담는 이동 구조가 이미 있다."
    touches: []
    decides: [OQ3]
  - id: RC3
    path: "plugins/spec-distill/scripts/lookout_install.py"
    anchor: "판 표지의 판이 다르다 → 폴더를 통째로 새 것으로 바꾼다(herdr 가 써 넣은 파일 포함)"
    claim: "Lookout 은 <herdr 홈>/mods/lookout 에 복사해 깔고, 플러그인 판이 바뀌면 그 폴더를 통째로 바꾼다. 소비자 레포의 도표 SVG 를 그 폴더 안에 넣어 두면 판이 오를 때 사라진다(추론). 같은 docstring 이 herdr-app 0.1.21 에서 잰 값을 적고 있다."
    touches: []
    decides: [OQ3]
  - id: RC4
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md"
    anchor: "☑ confirmed **D34** — diagram-design 이 쓰는 HTML 은 도표의 원본 파일로 인정한다 ⟨S30⟩"
    claim: "artifact-dashboard 로드맵에서 사용자가 이미 diagram-design 의 HTML 을 도표의 원본으로 인정했다. 화면에 싣는 그림의 꼴은 정하지 않고 설계로 미뤘다."
    touches: []
    decides: [OQ2, OQ3]
  - id: RC5
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md"
    anchor: "K13 — 위험 — 실패 양식: 도표 필수 문서를 패널에서 못 그려 둘째 보기 경로가 생긴다"
    claim: "같은 로드맵이 herdr 의 제약(그림은 herdr 설정 폴더 아래 파일이어야 하고, 글자열 SVG 와 Mermaid 직접 그리기는 없음)을 이미 위험으로 적어 두었다. 이번에 읽은 herdr 설치본 형 정의와 맞는다. E3 의 범위에 「화면에 싣는 그림의 꼴 정하기」가 있어 OQ3 과 겹친다."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
    anchor: "Approaches — herdr 네이티브 mod 를 고름. HTML 화면은 만들지 않는다"
    claim: "Lookout 설계는 HTML 화면(Next.js 웹 앱 안 포함)을 만들지 않기로 했다. 지도를 브라우저 HTML 로만 보이는 길은 이 결정과 부딪친다."
    touches: []
    decides: [OQ3]
  - id: RC7
    path: "plugins/spec-distill/scripts/control_plane.py"
    anchor: "def atlas(cwd: str, deadline: Deadline) -> dict:"
    claim: "레포에는 끝난 것까지 모든 로드맵의 상태를 JSON 으로 내는 atlas(`control_plane.py show --json`)가 이미 있고 Lookout 수집기가 이것을 쓴다. 이름은 지도지만 로드맵 상태이지 아키텍처 구조가 아니다."
    touches: []
    decides: [OQ10]
  - id: RC8
    path: "plugins/spec-distill/herdr/lookout/board.js"
    anchor: "export const COLUMNS = [\"wait\", \"design\", \"plan\", \"build\", \"done\"];"
    claim: "Lookout 은 에픽 단계를 다섯 칸(대기 · 설계 · 계획 · 구현 · 끝)으로 이미 나누고, 모르는 단계는 unknown 으로 따로 둔다. 진행 중 표시에 쓸 상태 값이 있다. 로드맵 · 에픽을 아키텍처 모듈에 잇는 칸이 있는지는 이번에 확인하지 않았다."
    touches: []
    decides: [OQ10]

unanswered: "(1) 같은 구조 도표를 SVG · Mermaid · JSON · 그림 · 글로 모두 바꿔 LLM 정확도를 견준 연구는 찾지 못했다 — 가까운 연구만 있고 결과가 서로 엇갈린다. (2) herdr mod 에서 diagram-design SVG 가 실제로 어떻게 보이는지(글꼴 · CSS · 한글)와 그림 위 투명 클릭 영역은 돌려 보지 않았다. (3) 표에 「확인 못 함」으로 적은 칸. (4) Structurizr 화면의 확대 이동 문서와 Springer 논문 본문은 404 · 503 으로 못 읽었다. (5) IcePanel 문서 페이지에 ask 매개변수를 붙인 GET 요청을 보내라는 안내 글이 있었으나 따르지 않았다."
```

### 조사 3 — open-researcher · R1 · 묶음 1

확인한 날은 모두 2026-12-28 이다.

**읽은 방법과 한계**
- 원문을 직접 읽은 것은 Claude Code 문서 「Best practices」 전문과 프롬프트 문서의 상태 관리 · 조사 절이다. Claude Code 「memory」 문서는 검색으로 뽑은 줄만 읽었다. Opus 5.6 · Fable 5.2 문서는 받은 본문을 읽었다.
- 나머지 웹 글은 작은 모델이 요약한 결과로 읽었다. 그 인용문은 쓰기 전에 원문과 다시 맞춰야 한다.
- 별 수는 오늘 본 페이지 값이다. 릴리스 페이지가 연도를 보이지 않는 곳은 문맥상 2026년으로 읽었다.
- 「여섯 칸」의 순서: ① 만든 쪽이 공식으로 냄 ② 쓰임 ③ 유지 ④ 안정 단계 ⑤ 실행하고 닿는 것 · 보안 ⑥ 라이선스.

**근거가 갈리는 곳(고르지 않았다)**
- **아키텍처 개요를 상시 파일에 둘까**
  - 빼라: Claude Code 「Best practices」, `/doctor`, claude.dev, ETH 논문, BMAD v7.
  - 둔다: Kiro(`tech.md` · `structure.md` 를 항상 읽힘), OpenSpec(`context` 에 기술 스택).
  - 같은 Claude 문서 안에서도 어긋난다. memory 문서의 표는 CLAUDE.md 의 쓰임에 「project architecture」 를 아직 적고 있다.
- **상시 지침 파일의 효과**
  - 성공률은 유의하게 오르지 않고 비용이 약 20% 는다(2602.11988).
  - 실행 시간과 출력 토큰은 줄었다(2601.20404).
- **스펙의 효과**
  - 큰 작업과 새 기능에서는 이득이 있었다(Uvik).
  - 규칙이 이미 자세히 적힌 작은 일에서는 결과가 같고 토큰만 늘었다(Aleinikov).

```yaml
evidence:
  # ── 1. 도구 (인기 순, 여섯 칸) ──
  - url: "https://github.com/mattpocock/skills"
    supports: alternative
    claim: "[mattpocock/skills] ① 개인(Matt Pocock)이 냄, Anthropic 공식 마켓에도 실림 ② 별 359k ③ 릴리스 v1.3.2(10-29) ④ 안정 단계 표시는 확인 못 함 ⑤ 마크다운 skill 묶음. 이슈 트래커에 쓰는 skill 이 있음. 보안 문제는 확인 못 함 ⑥ MIT. 이 일과 닿는 skill: wayfinder(여러 세션에 걸친 결정), prototype(버릴 시제품), research(인용이 달린 조사 파일), domain-modeling(GLOSSARY.md · ADR), improve-codebase-architecture(HTML 보고 뒤 질문). README 는 GSD · BMAD · Spec-Kit 이 과정을 소유해 통제권을 빼앗고 과정의 버그를 고치기 어렵게 한다고 비판한다."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "1.3.1 (plugins/spec-distill/dependencies.md)", latest: "1.3.2"}
    certainty: confirmed
  - url: "https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md"
    supports: alternative
    claim: "wayfinder 가 여러 세션을 잇는 방식. 지도 하나(Destination · Notes · Decisions so far · Not yet specified · Out of scope)는 결정을 한 줄과 링크로만 싣고, 결정 내용은 그 결정 티켓에만 둔다. 새 세션은 지도만 한 번 읽고 나머지는 필요할 때 연다. 아직 또렷이 말할 수 없는 질문은 티켓으로 만들지 않고 「Not yet specified」 에 둔다. 조사 티켓 말고는 세션당 티켓 하나를 푼다. 조사 결과는 합치지 않는 research/<이름> 브랜치에 두고 티켓에서 가리킨다. 트래커가 주어지지 않으면 로컬 마크다운을 쓴다. README 는 이 skill 을 사용자가 직접 부르는 쪽으로 분류한다."
    touches: []
    decides: [OQ5, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "1.3.1 (이 판의 본문은 확인하지 않음)", latest: "main 브랜치 본문을 읽음 · 릴리스 1.3.2 에서 wayfinder 가 바뀜"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/prototype/SKILL.md"
    supports: alternative
    claim: "prototype skill 은 질문 하나에 답하는 버릴 시제품을 만든다. 논리나 상태 모델이면 HTML 파일 하나, 화면이면 실행되는 변형 여럿이다. 테스트와 추상화는 넣지 않는다. 끝나면 결론과 질문을 이슈나 커밋에 남기고 시제품은 버릴 브랜치에 둔다."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/mattpocock/skills/main/skills/engineering/domain-modeling/SKILL.md"
    supports: alternative
    claim: "ADR 은 셋을 다 만족할 때만 권한다: 되돌리기 어렵다, 나중에 읽는 사람이 의아해한다, 실제 대안 사이의 선택이었다. 파일은 필요할 때만 만든다. 영역이 여럿인 레포는 GLOSSARY-MAP.md 가 영역별 GLOSSARY.md 와 docs/adr 를 가리키고, 시스템 전체 ADR 은 루트에 둔다."
    touches: []
    decides: [OQ4, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/obra/superpowers"
    supports: both
    claim: "[superpowers] ① 개인 · 팀(obra)이 냄, Anthropic 공식 마켓에도 실림 ② 별 약 344.8k ③ v7.1.0(12-12) ④ 안정 단계 표시는 확인 못 함 ⑤ skill 과 훅. visual companion 의 로고 요청에 판 번호가 실리고 환경 변수로 끌 수 있음. 보안 권고는 확인 못 함 ⑥ MIT. brainstorming 은 프로젝트 크기의 일에 설계문서를 만들지만, 레포에 하나뿐인 아키텍처 문서를 유지하는 기능은 README 에서 찾지 못했다."
    touches: []
    decides: [OQ6, OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "7.0.2 (spec-distill CHANGELOG 가 잰 값, 지금 깔린 판은 확인 안 함)", latest: "7.1.0"}
    certainty: confirmed
  - url: "https://github.com/obra/superpowers/releases"
    supports: current
    claim: "superpowers 7.x 는 과정을 줄이는 쪽으로 움직였다. 7.0.2 는 답이 만들 것을 바꾸고 다른 데서 답을 못 얻을 때만 묻는다. 파일 자리 같은 과정 질문은 없애고 스스로 정한 뒤 알린다. 7.1.0 은 목표가 분명하면 이해한 바를 말해 사용자가 고치게 하고, 작은 수정은 설계문서와 계획을 건너뛸 수 있다."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "7.0.2", latest: "7.1.0"}
    certainty: confirmed
  - url: "https://github.com/github/spec-kit"
    supports: alternative
    claim: "[GitHub Spec Kit] ① GitHub 조직이 공식으로 냄 ② 별 157.3k ③ v1.5.1(12-15), 거의 매주 릴리스 ④ 1.0.0 은 2026-08-21, 다만 안정 약속은 아님(다음 항목) ⑤ Python 3.11+ · uv 로 까는 CLI, 레포 안 .specify/ 의 스크립트와 템플릿. 공개된 보안 권고 없음. 커뮤니티 카탈로그는 감사가 아니니 소스를 직접 보라고 적음 ⑥ MIT. 프로젝트 전체 것은 constitution 하나이고 기능마다 specify · plan · tasks · implement · converge 를 돈다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.github.com/spec-kit/overview/history.html"
    supports: both
    claim: "Spec Kit 1.0.0 은 설계를 얼렸다는 뜻이 아니다. 「marked a year of work rather than a promise that the project was finished or its shape frozen」. 관리자는 에이전트가 변경 비용을 낮추면서 가치가 안정에서 적응으로 옮겨 간다고 본다."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/constitution.md"
    supports: alternative
    claim: "Spec Kit 의 프로젝트 원칙은 .specify/memory/constitution.md 한 파일이다. 사용자 입력과 레포 맥락으로 자리표시자를 채우고, 바꿀 때 semver 로 판을 올리며 영향 보고를 붙인다. 다른 명령은 실행될 때 이 파일을 읽는다."
    touches: []
    decides: [OQ4, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/plan.md"
    supports: alternative
    claim: "Spec Kit 의 기술 선택은 기능 단위 plan 에서 한다. 모르는 것을 NEEDS CLARIFICATION 으로 표시하고 하나씩 조사해 research.md 에 Decision · Rationale · Alternatives considered 로 남긴다. constitution 을 이유 없이 어기면 오류로 다룬다. 프로젝트 전체의 아키텍처 문서는 이 명령의 산출물에 없다."
    touches: []
    decides: [OQ4, OQ5, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/tt-a1i/archify"
    supports: alternative
    claim: "[archify, 도표 skill] ① 개인 · 팀이 냄 ② 별 약 114.8k ③ v3.5.0, 변경 기록 날짜 2026-12-27 ④ stable 로 표시 ⑤ 형식이 정해진 JSON 을 원본으로 두고 혼자 열리는 HTML 을 만듦. SVG · PNG · Excalidraw 등으로 내보냄. 노드 초점과 상류 · 하류 추적이 있음. 업데이트 확인 요청은 끌 수 있음. 보안 권고는 확인 못 함 ⑥ Apache-2.0(예전 MIT 부분은 유지). 화면에서 고친 것은 patch 파일로 나가고 원본은 바뀌지 않는다. 코드의 순환 의존과 계층 규칙 위반을 찾는 진단이 있고 승인 뒤에만 돈다."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/Fission-AI/OpenSpec"
    supports: alternative
    claim: "[OpenSpec] ① Fission-AI 가 냄 ② 별 78.0k ③ v2.4.2(12-21) ④ 2.x 정식 릴리스, 여러 레포가 나누는 Stores 는 베타 ⑤ Node CLI 가 openspec/ 폴더와 skill 을 깖. 명령 이름과 판을 모으는 텔레메트리가 있고 끌 수 있음. 공개된 보안 권고 없음 ⑥ MIT. 변경마다 폴더(proposal · specs · design · tasks)를 만들고, 끝나면 보관하면서 openspec/specs 의 지금 상태를 고친다."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/Fission-AI/OpenSpec/main/docs/customization.md"
    supports: alternative
    claim: "OpenSpec 은 기술 스택과 관례를 openspec/config.yaml 의 context 에 적고 산출물을 만들 때마다 프롬프트에 넣는다. rules 는 산출물 종류별로 나눠 그 산출물을 만들 때만 넣는다. 구현과 보관 때도 context 를 읽는다."
    touches: []
    decides: [OQ4, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/bmad-code-org/BMAD-METHOD"
    supports: alternative
    claim: "[BMAD-METHOD] ① BMad Code, LLC 가 냄 ② 별 57.5k ③ v7.3.0(12-23) ④ 릴리스가 main 에 자주 올라오니 판을 고정하라고 권함. v6.12 는 버그 수정만. v7 을 알파로 적은 2차 자료도 있어 갈림 ⑤ npx 설치기나 플러그인 마켓, Node 22+ 와 uv 필요. 공개된 보안 권고 없음 ⑥ MIT, 이름은 상표."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://docs.bmad-method.org/start/how-bmad-works/"
    supports: alternative
    claim: "BMAD v7 의 아키텍처 문서는 레포에 하나가 아니라 initiative(큰 일) 폴더 안에 PRD · UX 와 나란히 있다. 코딩 세션은 티켓에 걸린 링크로 닿는다. 요구가 바뀌면 Plan 으로 되돌려 티켓을 고친다. 아키텍처만의 변경 절차는 이 페이지에 없다."
    touches: []
    decides: [OQ4, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://docs.bmad-method.org/existing-codebases/set-and-maintain-project-context/"
    supports: both
    claim: "BMAD 의 지금 프로젝트 맥락 skill 은 AGENTS.md 를 약 60–120줄로 유지하고 레포 개요 · 폴더 트리 · 기술 스택 요약을 일부러 뺀다. 표준은 베끼지 않고 「언제 읽나」 를 붙인 한 줄 링크로 둔다. 바꿀 때 정확한 diff 를 보이고 승인받은 뒤에만 쓴다. 규칙은 지키던 대상이 없어지거나 자동 검사가 대신하면 지운다."
    touches: []
    decides: [OQ4, OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://kiro.dev/docs/steering/"
    supports: alternative
    claim: "Kiro steering 은 .kiro/steering/ 의 product.md · tech.md · structure.md 이고 IDE 버튼으로 만든다. 기본은 모든 대화에 항상 읽힌다. 그 밖에 파일 꼴이 맞을 때(fileMatch), 직접 부를 때(manual), 설명이 요청과 맞을 때(auto) 읽는 방식이 있다. 항상 읽는 파일은 짧게 두라고 한다. 아키텍처를 바꿀 때 검토하고 코드 변경처럼 리뷰하라고 권할 뿐 자동 갱신은 적혀 있지 않다(페이지 갱신 2026-12-21)."
    touches: []
    decides: [OQ4, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://kiro.dev/changelog/"
    supports: alternative
    claim: "[Kiro] ① AWS 가 공식으로 냄 ② 쓰임은 확인 못 함(공개 소스가 아니라 별 수가 뜻이 없음) ③ IDE 1.7.76 · CLI 3.14.0(둘 다 2026-12-22) ④ 정식 출시 상태, 출시 날짜는 2차 자료가 2025-11 과 2026-05 로 갈림 ⑤ 별도 IDE · CLI 라 Claude Code 플러그인으로 쓸 수 없음. 2026년에 CVE 여러 건 ⑥ 독점(2차 자료 기준)."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://aws.amazon.com/security/security-bulletins/2026-037-aws/"
    supports: both
    claim: "Kiro IDE 0.11 이전은 조작된 지시로 .vscode/tasks.json 같은 실행 경로에 파일을 쓰게 해 명령을 실행할 수 있었다(CVE-2026-10591, 2026-06-02 공지, 0.11 에서 고침)."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/EveryInc/compound-engineering-plugin"
    supports: alternative
    claim: "[Compound Engineering] ① Every 가 냄 ② 별 26.6k ③ v3.43.0(2026-12-28) ④ 안정 단계 표시는 확인 못 함 ⑤ skill 묶음, 보안은 확인 못 함 ⑥ MIT. 배운 것을 docs/solutions/ 에 쌓고 다음 계획이 읽는다. 레포에 STRATEGY.md 와 CONCEPTS.md 가 있으나 아키텍처를 적는 방식은 README 에서 확인하지 못했다."
    touches: []
    decides: [OQ5, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/open-gsd/gsd-core"
    supports: alternative
    claim: "[GSD Core] ① 원래 레포가 2026-06 보관된 뒤 이어받은 프로젝트(보관은 2차) ② 별 12.7k(옛 레포는 약 64k, 2차) ③ v1.26.0(12-26) ④ 안정 단계 표시는 확인 못 함 ⑤ npx 설치기, SECURITY.md 있음, 알려진 문제는 확인 못 함 ⑥ MIT. 새 프로젝트와 기존 코드의 시작 명령이 따로 있다. STATE.md · CONTEXT.md 로 세션을 잇고, 조사와 계획은 새 맥락의 하위 agent 가 한다."
    touches: []
    decides: [OQ5, OQ6, OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/buildermethods/agent-os/blob/main/CHANGELOG.md"
    supports: current
    claim: "[Agent OS] ① Builder Methods 가 냄 ② 별 5.7k ③ 마지막 릴리스 3.0(2026-01-20) ④ 그 뒤 미출시 수정만 있음 ⑤ 셸 설치 스크립트, 보안은 확인 못 함 ⑥ MIT. 3.0 은 구현 · 지휘 단계를 「retired—frontier models handle this well on their own now」 라며 없앴고 스펙 쓰기는 Plan Mode 에 맡겼다. 남긴 것은 표준을 뽑아 필요할 때 넣는 일과 제품 기획(mission · roadmap · tech-stack.md, 3.0 에서 줄임)이다."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/haydenschmitty/floorplan"
    supports: alternative
    claim: "[Floorplan, 코드 지도] ① 개인이 냄 ② 별 8.7k ③ 0.11.0, 날짜는 확인 못 함 ④ 1.0 이전 ⑤ 로컬 Node 스크립트가 파일 · import · 경로를 훑고 Claude 나 Codex 가 쉬운 이름을 붙임. 로컬 서버를 띄움, 보안 권고는 확인 못 함 ⑥ MIT. 전체에서 부분 · 파일로 두 번 눌러 들어간다. 지도에 대고 묻는 칸이 사용자의 Claude Code CLI 로 답한다. 바뀐 것만 다시 읽어 갱신하고 최근 바뀐 곳을 보인다. 지도는 git 에 넣지 않으며, 앞으로 만들 구조나 정한 결정을 싣는 기능은 페이지에서 찾지 못했다."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/likec4/likec4/releases"
    supports: alternative
    claim: "[LikeC4, 글로 쓰는 아키텍처 모델] ① 오픈소스 프로젝트 ② 별 6.7k ③ v1.62.0(12-16) ④ 1.x 정식 ⑤ Node CLI · VS Code 확장 · MCP 서버(HTTP 모드에 읽기 전용과 OAuth), 보안 권고는 확인 못 함 ⑥ MIT. 최근 판에 모델끼리의 차이(likec4 diff), 지워도 되는지 보기(safe-delete · removal-impact), 코드에서 모델을 만드는 code-to-likec4 skill(TS/JS · Python · Java)이 들어왔다."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://likec4.dev/tooling/mcp/"
    supports: alternative
    claim: "LikeC4 는 사람이 보는 그림과 에이전트가 읽는 내용이 한 모델에서 나온다. 에이전트는 MCP 로 요소 · 관계 · 화면을 골라 읽고, DSL 글을 저장하지 않고 미리 그려 볼 수 있다. 문법을 가르치는 skill 도 준다."
    touches: []
    decides: [OQ4, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/Hainrixz/the-architect"
    supports: alternative
    claim: "[The Architect, 이 일과 가장 가까운 Claude Code 플러그인 가운데 하나] ① 개인이 냄 ② 별 611 ③ 릴리스 날짜 확인 못 함 ④ 확인 못 함 ⑤ 하위 agent 셋(stack-researcher · blueprint-writer · blueprint-validator), 보안은 비공개 신고만 확인 ⑥ MIT. 질문한 뒤 전체 설계서를 써서 다른 세션이 짓게 한다. 스택 판을 레지스트리에서 확인하고 못 하면 「설치 전에 확인」 으로 적는다. 기존 레포는 먼저 지도를 만들어 사용자가 고치게 한다. 그림은 ASCII 정도다."
    touches: []
    decides: [OQ6, OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://www.claudepluginhub.com/plugins/davidegreenwald-greenfield"
    supports: alternative
    claim: "[claude-greenfield] ① 개인이 냄 ② 별 21 ③ v2.0.0, 마지막 커밋 2026-09-06(다른 검색 결과는 12월 갱신으로 적음) ④ 확인 못 함 ⑤ 커밋 때 검사 명령을 훅으로 강제 ⑥ MIT. 낯선 종류의 프로젝트면 참고 아키텍처와 도구를 먼저 조사하고, 출처를 붙인 추천으로 아키텍처 스타일을 제안해 사용자가 받거나 고친다. 결정은 대안 · 이유와 함께 ADR 로 남긴다."
    touches: []
    decides: [OQ6]
    source_kind: secondary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/feature-dev/README.md"
    supports: alternative
    claim: "Anthropic 공식 feature-dev 는 아키텍처 후보 셋(최소 변경 · 깔끔한 구조 · 절충)을 하위 agent 로 나란히 설계해 장단점과 추천을 보이고 사용자가 고르게 한다. 기능 하나가 범위이고 기존 코드가 있어야 하며, README 에는 설계 산출물을 파일로 남긴다는 말이 없다(마켓 레포는 Apache-2.0 · 별 50.8k)."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-plugins-official/main/plugins/code-modernization/README.md"
    supports: alternative
    claim: "Anthropic 공식 code-modernization 은 기존 코드를 점검 · 평가 · 지도(의존 · 자료 흐름 · 진입점) · 규칙 뽑기 순으로 읽는다. 사람이 규칙을 확인하고 단계 계획을 승인하기 전에는 짓지 않는다. 옛 코드를 새로 옮기는 일이 범위다(Apache-2.0, 숫자만 보내는 텔레메트리는 끌 수 있음)."
    touches: []
    decides: [OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed

  # ── 2. 모델 회사와 팀의 글 ──
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: current
    claim: "Claude Code 공식 문서는 「What you can stop doing」 표에 「Describe your architecture and file layout in CLAUDE.md」 를 올리고 이유를 「Claude reads the repo itself. Only write down what isn't in there.」 로 적는다. 적을 것은 코드에 없는 것이다: 회의에서 정한 결정, 오해하기 쉬운 자리, 확인 명령. (날짜 표시 없음. 본문에 기본 Opus 와 Fable 5.2 가 나옴)"
    touches: []
    decides: [OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: current
    claim: "같은 문서는 대부분 모델이 판단하게 두라고 한다(「Claude is usually better placed to make that call than a rule you wrote in advance」). CLAUDE.md 는 지침이라 모델이 안 맞는다고 판단할 수 있다. 예외가 없어야 하는 규칙만 훅이나 deny 규칙으로 옮기고, 그 수는 적게 두라고 한다."
    touches: []
    decides: [OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: both
    claim: "같은 문서는 스펙을 버리라고 하지 않는다. 무엇을 원하는지 모르면 Claude 가 인터뷰해 SPEC.md 를 쓰게 하고, 새 세션에서 그 파일로 짓기를 시작하고, 나중에 검토 기준으로도 쓰라고 한다. 사람이 칸을 채우는 것이 아니라 모델이 묻고 쓰는 방식이다."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: both
    claim: "CLAUDE.md 는 200줄 아래를 목표로 한다. @import 는 정리에는 도움이 되지만 함께 읽히므로 맥락 비용을 줄이지 않는다. paths 를 단 .claude/rules 와 하위 폴더의 CLAUDE.md 는 맞는 파일을 다룰 때만 읽힌다. 압축 뒤 루트 CLAUDE.md 는 다시 실리고, 필요할 때 읽는 파일은 다시 닿아야 실린다. /doctor 는 아키텍처 개요 · 폴더 구조 · 의존 목록을 자르고 함정 · 까닭 · 남다른 관례를 남긴다. 같은 문서의 표에는 CLAUDE.md 의 쓰임으로 「project architecture」 가 아직 있어 문서끼리 어긋난다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://claude.dev/blog/rethinking-claude-code-best-practices/"
    supports: current
    claim: "Lydia Hallie(2026-12-16, Opus 4.5 와 5.5 를 견줌): CLAUDE.md 에는 코드에서 볼 수 없는 것만 두고 「what stack you're using or where to look, can be removed」. 새 모델을 예전처럼 IMPORTANT · NEVER 로 밀면 오히려 해가 될 수 있다. 사이트는 자신을 「Anthropic's developers」 의 글이라고 소개한다."
    touches: []
    decides: [OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://claude.dev/blog/unhobbling-agent-harnesses/"
    supports: current
    claim: "Lance Martin(2026-12-08, Opus 5.5 중심): Claude Code 는 시스템 프롬프트의 80% 넘게 덜어냈고 코딩 평가에서 잴 만한 손실이 없었다. 「다시 확인하라」 는 비용을 약 23%, 도구 호출마다 붙인 리뷰어는 약 89% 늘렸지만 정확도는 오르지 않았다. 목표 · 이유 · 끝났다는 기준을 주고, 순서가 중요할 때만 단계를 적으라고 권한다. 하니스마다 다를 수 있으니 직접 재라고 한다."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://claude.dev/blog/getting-the-most-out-of-opus-5-6/"
    supports: current
    claim: "Addy Osmani(2026-12-21, Opus 5.6): 문제 전체와 결과를 확인할 방법을 주고 나머지는 열어 두라고 한다. 좋은 결과는 이어서 고쳐 가며 나왔고, 결과를 새 폴더에 써서 판끼리 비교하라고 한다. 도면과 화면은 설명하지 말고 그대로 주라고 한다."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://claude.dev/blog/using-claude-code-the-unreasonable-effectiveness-of-html/"
    supports: current
    claim: "Thariq Shihipar(2026-05-20, 개인 자격, Opus 4.7): 계획을 마크다운 하나로 쓰지 않고 HTML 여러 장으로 만든다. 서로 뚜렷이 다른 안 여섯을 한 HTML 에 나란히 놓고 각각의 맞바꿈을 적게 한 뒤, 고른 안을 키우고 새 세션에서 구현한다. 화면에서 고친 것은 「copy as prompt/JSON」 버튼으로 에이전트에게 돌려준다. 토큰이 더 드는 것은 인정하며 버전 관리는 다루지 않는다."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://claude.com/resources/articles/the-path-to-an-ai-native-sdlc-where-and-how-to-start"
    supports: both
    claim: "Anthropic(2026-12-17, 모델 판 표시 없음): Claude Code 팀은 「plan more in PRs and prototypes and less in design docs」. 같은 글의 앞 단계 팀에게는 intent.md(무엇을) 다음 spec.md(요구와 설계)로 가고 사람이 의도 · 스펙 · 계획을 승인하는 길을 권한다. 큰 레포나 오래된 레포에는 Claude 가 초안을 쓰고 담당자가 고치는 코드 지도를 권한다."
    touches: []
    decides: [OQ7, OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://claude.com/blog/product-management-on-the-ai-exponential"
    supports: current
    claim: "Anthropic 제품 담당자의 글: 「A spec that reads elegantly in a doc can fall apart the first time you try to build against it.」 검색 요약은 「문서 먼저」 를 「시제품 먼저」 로 거의 바꿨다는 문장도 있다고 했으나 페이지 요약에서는 다시 확인하지 못했다. 날짜(2026-04-29)와 글쓴이도 페이지 요약에만 기댄다."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://www.anthropic.com/engineering/harness-design-long-running-apps"
    supports: both
    claim: "Anthropic(2026-03-24, Sonnet 4.5 · Opus 4.5 · 4.6): 계획 담당은 제품 맥락과 높은 수준의 기술 설계에 머물게 했다. 너무 자세한 스펙의 오류가 뒤 구현으로 번지기 때문이다. Opus 4.6 에서는 일 쪼개기와 맥락 초기화를 걷었다. 계획 담당은 남겼는데, 없으면 만드는 쪽이 범위를 작게 잡았기 때문이다."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://www.anthropic.com/research/managed-agents"
    supports: both
    claim: "Anthropic(2026-04-08): 하니스에 담긴 「모델이 못 하는 것」 이라는 가정은 모델이 나아지면 낡는다. Sonnet 4.5 용 맥락 초기화는 Opus 4.5 에서 군더더기가 됐다. 세션 기록 전체를 맥락 창 밖에 두고 필요한 조각만 다시 읽게 해, 요약에서 버려질 내용을 되찾을 수 있게 했다."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices"
    supports: both
    claim: "Anthropic 프롬프트 문서(Claude 4.6 이후 모델): 여러 맥락 창에 걸친 일은 상태 값은 JSON 같은 정해진 형식, 진행 메모는 자유로운 글, 이력은 git 에 두라고 한다. 요약(압축) 대신 새 맥락에서 파일을 읽고 시작하는 길도 권한다. 복잡한 조사는 성공 기준을 주고, 경쟁 가설 여럿과 확신 정도를 메모에 적고, 가설 트리나 조사 노트 파일로 남기라고 한다. 「Prefer general instructions over prescriptive steps」."
    touches: []
    decides: [OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-fable-5-2"
    supports: current
    claim: "Anthropic Fable 5.2 문서: 메모리 · 노트 · 지침 파일에 조심하라는 말이 쌓이면 불필요한 승인 요청이 는다. 「never」 는 절대 규칙으로 받아들이므로 「삭제 전에 승인을 구하라」 처럼 적고, 이유가 없어진 주의는 지우고 남길 규칙에는 범위와 이유를 붙이라고 한다."
    touches: []
    decides: [OQ4, OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5-6"
    supports: both
    claim: "Anthropic Opus 5.6 문서(API 용): 체크인을 줄이는 예시 글은 다른 에이전트의 경고 · 노트 · 자기 옛 계획을 「things to check, not rules」 로 다루게 한다. 부작용으로 시스템 지시를 덜 따르게 됐다고 밝힌다."
    touches: []
    decides: [OQ5]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://openai.com/index/harness-engineering/"
    supports: both
    claim: "OpenAI 팀의 실제 사례(2026-02-11, 처음 뼈대는 GPT-5 로 생성): 커다란 AGENTS.md 하나는 실패했다. 약 100줄짜리 AGENTS.md 를 지도로 쓰고 docs/ 를 기준 기록으로 두며, ARCHITECTURE.md 가 영역과 계층의 최상위 지도다. 계층의 의존 방향은 린터와 구조 테스트로 강제한다. 낡은 문서를 찾는 에이전트를 주기적으로 돌리고, 작은 변경은 가벼운 계획, 복잡한 일은 진행과 결정 기록이 든 계획을 레포에 둔다. 이 방식이 다른 레포에 그대로 통한다고 가정하지 말라고 한다."
    touches: []
    decides: [OQ4, OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://openai.com/index/practical-guide-building-gpt-6/"
    supports: current
    claim: "OpenAI(2026-10-02, GPT-6 계열): 「overly specific guidance can now hinder results where it previously helped」. 결과 · 대상 · 제약 · 끝났다는 기준을 먼저 주고, 모델이 혼자 정할 것과 물을 것을 나눠 적으라고 한다. AGENTS.md 에는 어떤 문서가 언제 필요한지 적고 「항상 물어라」 같은 포괄 규칙은 피하라고 한다."
    touches: []
    decides: [OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://developers.openai.com/api/docs/guides/prompt-guidance-gpt-5p6"
    supports: current
    claim: "OpenAI GPT-5.6 안내: 내부 코딩 평가에서 시스템 프롬프트를 줄이자 점수가 약 10–15% 오르고 총 토큰이 41–66% 줄었다(작업마다 다르니 방향만 보라고 함)."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://learn.chatgpt.com/docs/learn/best-practices.md"
    supports: both
    claim: "OpenAI Codex 권장(날짜 없음, GPT-6.2 Sol · 6.3 Astra 언급): 짧고 정확한 AGENTS.md 가 모호한 규칙으로 가득한 긴 파일보다 낫다. 복잡하거나 모호하면 먼저 계획하게 하거나 Codex 가 사용자를 질문하게 하고, 긴 일에는 PLANS.md 를 쓴다. 같은 실수를 두 번 하면 AGENTS.md 를 고친다."
    touches: []
    decides: [OQ4, OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://cursor.com/blog/agent-best-practices"
    supports: both
    claim: "Cursor(2026-01-09): 코딩 전에 계획하는 것이 가장 효과가 크다고 한다. 계획을 .cursor/plans/ 에 저장해 이어 하기와 다음 에이전트의 맥락으로 쓴다. 규칙은 같은 실수를 되풀이할 때만 더하고 내용을 베끼지 말고 파일을 가리킨다. 같은 문제를 여러 모델에게 시켜 고르면 결과가 크게 나아지고, 큰 변경에는 아키텍처 도표를 그리게 하라고 한다."
    touches: []
    decides: [OQ4, OQ5, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed

  # ── 2-나. 도움과 해를 잰 연구 ──
  - url: "https://arxiv.org/html/2602.11988v3"
    supports: current
    claim: "ETH 등(v3 2026-09-29, Sonnet 4.5 · GPT-5.2 · GPT-5.1 mini · Qwen3-30b): 모델이 만든 상시 파일은 성공률을 0.5–2% 낮췄으나 유의하지 않고 비용은 20–23% 늘렸다. 사람이 쓴 파일은 평균 2.4% 올렸으나 역시 유의하지 않다(p=21%). 레포 개요는 관련 파일을 더 빨리 찾게 하지 못했다. 지시 자체는 잘 따랐다. 파이썬 이슈 해결만 쟀고, 2026년 하반기 모델은 다루지 않았다."
    touches: []
    decides: [OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2601.20404"
    supports: alternative
    claim: "반대 방향의 근거(2026-01): 레포 10개 · PR 124개에서 AGENTS.md 가 있으면 실행 시간 중앙값이 28.64%, 출력 토큰이 16.58% 적었고 완료 정도는 비슷했다. 검색 요약으로만 읽었다."
    touches: []
    decides: [OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://arxiv.org/html/2611.29916"
    supports: both
    claim: "상시 파일의 아키텍처 주장이 코드와 맞는지 잰 연구(2026-11-23 사전 공개, 3,346개 프로젝트): 경로 설명은 실제 오류가 약 2.2% 뿐이고, 구조 · 아키텍처 절은 다른 절의 절반 속도로 낡았다. 반면 의존 규칙은 184개 중 33개(18%)가 적은 날 이미 깨져 있었고, 쓸 때 깨진 것으로 잡힌 51개 중 50개가 그대로 남았다. 규칙이 지금이 아니라 목표 구조를 적은 경우가 많아, 목표 · 지금의 예외 · 바뀌는 방향을 함께 적으라고 제안한다. 나중에 감시하는 것보다 쓸 때 확인하는 것이 더 많이 잡을 수 있다고 본다."
    touches: []
    decides: [OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2608.21747"
    supports: both
    claim: "아키텍처 글의 형식 비교(2026-08-22, 여섯 모델 90회): 강한 모델(Sonnet 4.6 · GPT-5)은 산문 · Mermaid+ADR · C4/Structurizr · 타입 계약 사이에 품질 차이가 작았고, 약한 모델은 코드에 가까운 형식에서 크게 나아졌다."
    touches: []
    decides: [OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://uvik.net/spec-driven-development-benchmark/"
    supports: alternative
    claim: "스펙 도구가 도움이 된 측정(2026-10-15, claude-sonnet-5, 티켓 50개씩): 병합 비율이 스펙 없음 72%, Spec Kit 80%, Kiro 82%, BMAD 82%, OpenSpec 84%. 큰 티켓은 최고 80% 대 50% 로 차이가 났고, 버그 수정과 리팩터링에서는 이득이 없었다. 오차 폭이 ±10점이라 도구끼리 순위를 매기지 말라고 한다. 관련 서비스를 파는 회사의 측정이다."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: secondary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://www.alekseialeinikov.com/en/blog/topics/programming/spec-kit-vs-openspec-vs-bmad"
    supports: current
    claim: "스펙 도구가 비용만 늘린 측정(2026-12-24, claude-sonnet-5-6 · claude-haiku-5-5, Spec Kit 1.5.1 · OpenSpec 2.4.2 · BMAD 7.3.0, 32회): 자세한 티켓에서는 도구가 있든 없든 숨긴 시험을 모두 통과했다. 토큰은 BMAD +40%, OpenSpec +63%, Spec Kit +89%. 네 문장짜리 티켓에서는 도구를 써도 결과가 갈렸다. 아무도 적지 않은 규칙은 도구가 채우지 못하며, 가치는 코드 전에 사람이 읽을 때 가정이 보이는 데 있다고 결론짓는다. 작은 모듈 하나를 잰 값이다."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: secondary
    checked_at: "2026-12-28"
    certainty: confirmed

  # ── 3. 사용자의 불만과 그만둔 까닭 ──
  - url: "https://github.com/github/spec-kit/issues/75"
    supports: current
    claim: "Spec Kit 이슈 #75(2025-09-08 열림, 댓글 26): 글을 잔뜩 만들어 일하는 듯한 착각을 주고, 프로젝트 구조를 무시하고 불필요한 파일과 테스트를 만든다는 불만이다. 작은 변경에는 과하다, 만든 글의 상당 부분을 지운다는 댓글이 있다. constitution 을 고친 뒤 크게 나아졌다는 반대 경험도 있다."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/github/spec-kit/issues/620"
    supports: both
    claim: "Spec Kit 이슈 #620: 기능마다 스펙이 따로라 옛 스펙이 낡고 전체 모습을 보여 주는 문서가 없다는 불만이다. 17개 기능이 있는 레포를 잰 사용자는 「per-feature specs work like a change log, not a spec of the system」 이라 했다. 관리자는 확장으로 풀라고 답했고 핵심 기능으로는 넣지 않았다. 열림 · 닫힘 상태는 두 번 본 결과가 갈렸다."
    touches: []
    decides: [OQ4, OQ6]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://news.ycombinator.com/item?id=45935763"
    supports: current
    claim: "Hacker News(2025-11-15, Sonnet 4.5 로 Spec-Kit 사용): thomascountz 는 스펙을 다듬는 데 여러 시간이 들고 한 기능이나 시제품으로 범위를 좁히기 어려웠으며, 다 만든 뒤에야 잘못 만들었음을 알았다고 한다. 원문 글쓴이는 Plan mode 이상의 가치가 없다고 본다. 간단한 프롬프트 둘로 좋은 결과를 얻었다는 사람도 있다."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://news.ycombinator.com/item?id=49738104"
    supports: both
    claim: "Hacker News 의 OpenSpec 토론(약 3개월 전): 크고 오래된 코드에서 스펙이 코드와 어긋나 이득보다 고통이 크다는 의견이 있다. 반대로 PR 마다 AI 가 스펙과 구현을 견주게 하거나 날마다 차이를 확인하는 팀은 잘 된다고 한다."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://www.quevin.ai/blog/2026-09-23-the-spec-was-never-the-goal"
    supports: current
    claim: "Kevin Davison(2026-09-23): 2025년 12월 Spec Kit 식 계획이 15단계쯤에서 무너졌고, 절차를 가르치는 프롬프트는 최신 모델에 필요 없어졌다고 한다. 남긴 것은 몇 문장의 목표와 제약, 사람이 먼저 본 테스트다. 스펙은 코드 전에 읽을 사람이 정해져 있거나 더 싼 모델이 지을 때만 쓴다. 완전히 그만뒀다고 직접 말하지는 않는다."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html"
    supports: current
    claim: "Birgitta Böckeler(2025-10-15, 모델 표시 없음, 오래된 자료): 「I'd rather review code than all these markdown files.」 Kiro 는 작은 버그를 사용자 이야기 4개와 수용 기준 16개로 부풀렸다. 에이전트가 지시를 무시하거나 거꾸로 constitution 조항을 지나치게 따랐다."
    touches: []
    decides: [OQ6, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/dependencies.md"
    anchor: "본 판 — 1.3.1 · 2026-12-08."
    claim: "이 레포는 이미 mattpocock-skills 에 기댄다(의도 맞추기가 grilling 을 부름). 적힌 판은 1.3.1 이고, wayfinder · prototype · domain-modeling · research 도 같은 플러그인에 들어 있다. 상류 최신 릴리스는 1.3.2 다. 1.3.1 에 든 이 skill 들의 본문은 확인하지 않았다."
    touches: []
    decides: [OQ6, OQ9]
  - id: RC2
    path: "plugins/spec-distill/dependencies.md"
    anchor: "herdr-app"
    claim: "Lookout 은 herdr 앱이 있어야 열린다. 앱이 없으면 /spec-distill:lookout-open 만 멈추고 다른 진입은 그대로 돈다."
    touches: []
    decides: [OQ9]
  - id: RC3
    path: "plugins/spec-distill/CHANGELOG.md"
    anchor: "판 칸을 다시 쟀다(superpowers 7.0.2)"
    line: 1106
    claim: "레포가 마지막으로 잰 superpowers 판은 7.0.2 다. 상류 최신 7.1.0 은 brainstorming 의 질문과 문서를 더 줄였다."
    touches: []
    decides: [OQ7, OQ9]
  - id: RC4
    path: "plugins/spec-distill/references/existing-first.md"
    anchor: "바깥 후보마다 보이는 정보 여섯"
    claim: "바깥 후보를 여섯 칸으로 조사하고, 새로 들이는 것은 하나씩 · 이미 쓰는 것은 모아 승인받는 규칙이 이미 있다. 설계문서의 한 절을 쓰는 규칙이라 프로젝트 전체의 스택 조사와 재료가 겹친다."
    touches: []
    decides: [OQ6, OQ9]
  - id: RC5
    path: "plugins/spec-distill/skills/context-build/references/state-file.md"
    anchor: "### 이어 갈 때"
    claim: "컨텍스트 쌓기에는 여러 세션을 잇는 상태 파일(<날짜>-<주제>-context.state.md)이 이미 있다. 이어 갈 후보가 있으면 이어 감과 새로 시작을 묻고, 고른 파일을 그 작업의 정체로 삼는다. 이 파일은 필요한 줄만 읽었다."
    touches: []
    decides: [OQ5, OQ9]

unanswered: "① Kiro 는 써 보고 그만둔 사람의 직접 글을 찾지 못했고, Reddit 글은 검색에 잡히지 않았다. ② 조사한 도구 가운데 레포에 하나뿐인 아키텍처 도표를 원본으로 두면서 앞으로 만들 구조와 진행 중인 일까지 함께 싣는 것은 찾지 못했다(전수 조사는 아님). ③ 아직 코드가 없는 프로젝트에서 아키텍처 글이 최신 모델(Opus 5.x · GPT-6)에 주는 효과를 잰 연구는 찾지 못했다. ④ wayfinder 를 다른 플러그인의 skill 이 부를 수 있는지, archify · Floorplan · LikeC4 의 결과를 Lookout 에 실을 수 있는지는 확인하지 않았다. ⑤ Tessl · cc-sdd · Structurizr 는 여섯 칸을 채우지 못했다."
```

**설계 때 참고할 추론(근거가 아니라 제 해석)**
- 「아키텍처를 적지 말라」는 공식 권고의 이유는 「코드에서 읽을 수 있어서」다. 아직 코드가 없는 구조, 정한 까닭, 버린 대안은 코드에서 읽을 수 없으므로 이 이유가 그대로 적용되지 않는다.
- 이미 만들어진 구조를 매 세션 읽히는 것에는 그 이유가 그대로 적용된다.

### 조사 5 — open-researcher · R1 · 묶음 1

# 프로젝트 초기에 정할 결정: 목록, 가르는 방법, 에이전트 시대의 변화 (확인일 2026-12-28)

## 1. 결정 항목 표

**읽는 법**
- 「바꾸기 어려움」 등급과 「정할 필요 없는 때」 칸은 여러 자료를 합친 조사자의 정리다. 자료에 그대로 있는 등급이 아니다.
- ★ = 출처가 「나중에 바꾸기 어렵다/못 바꾼다」 는 취지를 직접 말한 항목.
- 근거 칸의 이름 = 그 항목을 다루는 자료. 「종합」 = 항목으로 적은 자료를 직접 확인하지 못해 조사자가 넣은 것.
- 높음 = 이미 밖에 나갔거나 데이터가 쌓여 이전 · 재발행이 필요. 중간 = 여러 모듈을 함께 고침. 낮음 = 한 자리만 고침.

### A. 목적 · 품질 · 제약
| 항목 | 무엇을 정하는가 | 바꾸기 어려운 정도와 까닭 | 정할 필요 없는 때 | 근거 |
|---|---|---|---|---|
| A1 범위와 바깥 경계 | 무엇이 시스템 안이고, 어떤 외부와 닿나 | 중간. 모든 접점이 여기서 갈린다 | 혼자 쓰는 스크립트 | arc42 §1 · §3, C4 context |
| A2 우선하는 품질 몇 가지 | 성능 · 가용성 · 보안 · 변경 쉬움 중 무엇이 이기나 | 높음. 구조와 저장소 선택의 기준이 된다 | 없음(짧게라도 필요) | ISO 25010, ATAM, FoSA |
| A3 규모와 성장 가정 | 사용자 · 데이터 · 요청의 자릿수 | 중간. 자릿수가 바뀌면 재설계 | 라이브러리, 로컬 도구 | Azure WAF, Sacrificial Architecture |
| A4 수명 | 버릴 시제품인가, 오래 갈 제품인가 | 낮음. 단, 다른 결정의 무게를 바꾼다 | 없음 | Sacrificial Architecture |
| A5 법 · 규제 · 판매 지역 | 개인정보, 접근성, 제품 보안법 | 높음. 데이터 구조와 지원 의무에 닿는다 | 내부용, 개인용 | GDPR 25조, EU CRA, EAA |
| A6 비용 상한과 과금 단위 | 운영비 · 모델 호출비 한도 | 중간 | 로컬 실행 도구 | AWS · Azure · Google 비용 기둥 |
| A7 만들기 / 사기 / 가져오기 | 핵심이 아닌 부분을 어디서 가져오나 | 중간. 종속이 생긴다 | 없음 | Azure 설계 명세 |
| A8 소스 라이선스 | 공개 여부와 조건 | 높음★. 기여자 동의가 필요할 수 있다 | 비공개 내부 코드 | opensource.guide |
| A9 안전 등급 | 고장 때 사람 · 재산 피해를 어떻게 막나 | 높음 | 물리적 피해가 없는 소프트웨어 | ISO 25010:2023 Safety |

### B. 구조와 경계
| 항목 | 무엇을 정하는가 | 바꾸기 어려운 정도와 까닭 | 정할 필요 없는 때 | 근거 |
|---|---|---|---|---|
| B1 배포 단위 | 모놀리스 / 모듈형 모놀리스 / 서비스 분할 | 높음. 통신 · 데이터 · 배포가 함께 움직인다 | CLI, 라이브러리, 플러그인 | AWS REL03, MonolithFirst |
| B2 안쪽 구조 양식 | 계층형 / 헥사고널 / 기능별 묶음 / 이벤트 중심 / 파이프라인 | 중간. 코드 전체에 퍼지지만 밖에서는 안 보인다 | 아주 작은 도구 | arc42 §4, Cockburn 2005 |
| B3 모듈 경계 | 업무 영역별인가, 기술 층별인가 | 중간~높음. 도메인을 모를 때 맞히기 어렵다 | 단일 목적 도구 | AWS REL03, arc42 §5 |
| B4 의존 방향 | 누가 누구를 불러도 되나, 무엇으로 확인하나 | 중간. 어긋난 채 쌓이면 되돌리기 비싸다 | 파일 몇 개짜리 | OpenAI, 진화적 아키텍처 |
| B5 통신 방식 | 동기 호출 / 이벤트 / 큐 | 높음. 오류 처리와 일관성 모델이 바뀐다 | 단일 프로세스 | AWS REL04 · 05 |
| B6 상태를 두는 곳 | 무상태 프로세스인가, 상태는 어디에 | 중간~높음 | 라이브러리 | 12-Factor VI, Google 핵심 원칙 |
| B7 동시성 모델 | 스레드 / async / 액터 / 단일 스레드 | 높음. 함수 모양까지 퍼진다 | 짧게 끝나는 CLI | 12-Factor VIII, 종합 |
| B8 확장 지점 | 플러그인 · 훅을 열 것인가 | 높음. 여는 순간 공개 약속 | 확장 계획이 없을 때 | 종합(E1과 같은 까닭) |
| B9 오류 처리 규약 | 예외 / 결과 값, 재시도와 멱등성 | 중간 | 작은 스크립트 | ASVS V13.1 · V16, AWS REL05 |
| B10 외부 시스템 격리 | 외부 API 를 어댑터 뒤에 둘 것인가 | 중간 | 바뀔 일 없는 의존 | 12-Factor IV, ASVS 13.1.1 |

### C. 데이터
| 항목 | 무엇을 정하는가 | 바꾸기 어려운 정도와 까닭 | 정할 필요 없는 때 | 근거 |
|---|---|---|---|---|
| C1 저장소 종류 | 관계형 / 문서 / 키값 / 파일 / 그래프 / 벡터 | 높음. 질의와 거래 방식이 붙는다 | 상태 없는 도구 | Fowler 2003 · designDead |
| C2 핵심 도메인 모델 | 주요 개체와 관계, 용어 | 중간~높음. 이전 도구가 있으면 내려간다 | 데이터가 거의 없는 도구 | arc42 §8 · §12, evodb |
| C3 식별자 | 순번 / UUID / 의미 있는 키, 밖에 보이는가 | 높음. URL · 외부 참조에 박힌다 | 저장 데이터 없음 | AIP-180(이름 불변), 종합 |
| C4 분할 키 | 데이터를 무엇으로 나누나 | 높음★. Cosmos DB 는 제자리에서 못 바꾼다 | 단일 노드 DB | Cosmos DB 문서 |
| C5 저장 형식 | 디스크 · 메시지 · 파일의 모양과 판 | 높음★. 쓸모 있는 동안 읽을 수 있어야 한다 | 캐시처럼 버려도 되는 것 | Abseil #87 |
| C6 스키마 이전 | 이전 도구와 하위 호환 규칙 | 낮음. 단, 일찍 두면 C2 가 싸진다 | 저장 데이터 없음 | Fowler 2003 |
| C7 일관성과 거래 경계 | 강한 일관성 / 결과적 일관성 | 높음 | 단일 사용자 | arc42 §8, 종합 |
| C8 진실의 원본과 동기화 | 서버 원본 / 로컬 우선 / 충돌 해결 | 높음. 데이터 층 설계가 달라진다 | 항상 온라인인 서버 앱 | Android offline-first |
| C9 이력 보존 | 덮어쓰기 / 이력 / 이벤트 소싱 / 감사 | 높음. 지난 이력은 되살릴 수 없다 | 감사 · 되돌리기가 필요 없을 때 | ASVS V16, 종합 |
| C10 보존 · 삭제 · 내보내기 | 얼마나 두고 어떻게 지우나 | 중간~높음 | 개인정보 없음 | ASVS 14.1.2 |
| C11 데이터 위치 | 나라 · 리전 | 높음. 옮기려면 이전 작업 | 로컬 도구 | Azure tenancy |
| C12 시간 · 통화 · 단위 · 문자 | UTC 저장, 소수 표현, 인코딩 | 높음. 틀린 값이 쌓인다 | 이런 값을 안 다룰 때 | 종합 |
| C13 백업과 복구 목표 | 얼마나 잃어도 되고 언제 돌아오나 | 중간 | 저장 데이터 없음 | AWS REL09 · 13, Azure |
| C14 검색 · 분석 분리 | 운영 DB 로 할지, 따로 둘지 | 중간. 뒤에 더할 수 있다 | 초기 대부분 | 종합 |

### D. 신원 · 보안
| 항목 | 무엇을 정하는가 | 바꾸기 어려운 정도와 까닭 | 정할 필요 없는 때 | 근거 |
|---|---|---|---|---|
| D1 테넌트 정의와 격리 | 고객의 단위, 공유 / 분리 / 섞기 | 높음. 모든 데이터와 질의에 닿는다 | 단일 사용자, 라이브러리 | AWS SaaS Lens, Azure tenancy |
| D2 사용자와 조직의 관계 | 한 사람이 여러 조직에 속하나 | 높음. 권한 · 토큰 구조가 바뀐다 | 계정 없음 | Azure identity |
| D3 인증 방식 | 직접 / 관리형, SSO · 패스키 · 연합 | 높음★. 「나중에 더하기 어려울 수 있다」 | 로그인 없음 | Azure identity, ASVS V6 · V10 |
| D4 권한 모델 | 역할 / 자원 / 속성 기반, 확인하는 자리 | 높음 | 권한 차이 없음 | ASVS V8.1 |
| D5 세션과 토큰 | 서버 세션 / 자체 포함 토큰, 철회 | 중간 | 로그인 없음 | ASVS V7 · V9 |
| D6 데이터 민감도 분류 | 무엇이 민감하고 어떻게 보호하나 | 중간. 늦으면 로그 · 백업에 이미 퍼진다 | 민감 데이터 없음 | ASVS 14.1, AWS SEC07 |
| D7 신뢰 경계와 위협 | 어디부터 믿지 않나 | 중간 | 입력이 모두 자기 것 | SAMM 위협 평가, AWS 보안 |
| D8 비밀값 | 어디 두고 어떻게 돌리나 | 낮음~중간 | 비밀값 없음 | ASVS 13.1.4, 12-Factor III |
| D9 암호 교체 가능성 | 알고리즘 · 키를 바꿀 수 있게 하나 | 높음. 저장된 데이터를 다시 암호화 | 직접 암호화하지 않음 | ASVS 11.1.4 · 11.2.2 |
| D10 공급망 규칙 | 의존 출처, 갱신 기한, SBOM | 낮음~중간 | 의존 없음 | ASVS 15.1 · 15.2 |
| D11 위험 기능 격리 | 샌드박스, 사용자 코드 실행 | 높음 | 그런 기능 없음 | ASVS 15.1.5 · 15.2.5 |

### E. 밖으로 나가는 약속
| 항목 | 무엇을 정하는가 | 바꾸기 어려운 정도와 까닭 | 정할 필요 없는 때 | 근거 |
|---|---|---|---|---|
| E1 공개 범위 | 무엇이 공개 API 이고 무엇이 내부인가 | 높음★. 이름 · 타입 · 기본값도 약속 | 호출자가 모두 같은 레포 | AIP-180, SemVer, Abseil |
| E2 API 양식 | REST / gRPC / GraphQL / 이벤트, 계약 파일 | 높음 | 외부 호출 없음 | AWS REL03-BP03, ASVS V4 |
| E3 판 정책 | SemVer / 날짜, 폐기 절차, 1.0 의 뜻 | 중간~높음★. 낸 판은 고치지 못한다 | 배포물 없음 | SemVer, npm |
| E4 패키지 · 앱 식별자 | 패키지 이름, 앱 ID, 번들 ID, 모듈 경로 | 높음★. 바꾸면 다른 앱이 된다 | 게시하지 않음 | Android, Apple, npm |
| E5 명령줄 약속 | 명령 · 플래그 · 종료 코드 · `--json` · 설정 우선순위 | 높음★. 스크립트가 기댄다 | CLI 없음 | clig.dev |
| E6 설정 파일 | 위치, 형식, 판 | 중간~높음 | 설정 없음 | clig.dev, 12-Factor III |
| E7 도메인 · URL 구조 | 주소 체계 | 높음. 링크 · 검색에 남는다 | 웹 아님 | 종합 |
| E8 지원 범위와 기간 | OS · 브라우저 · 런타임 최소 판, 지원 기간 | 중간~높음 | 내부 단일 환경 | ISO 25010 유연성, EU CRA |
| E9 배포 경로 | 스토어 / 레지스트리 / 단일 바이너리 / 자체 업데이트 | 중간~높음 | 서버 전용 | clig.dev |

### F. 실행 환경 · 배포 · 운영
| 항목 | 무엇을 정하는가 | 바꾸기 어려운 정도와 까닭 | 정할 필요 없는 때 | 근거 |
|---|---|---|---|---|
| F1 실행 자리 | 클라우드 / 자체 서버 / 엣지 / 기기 | 중간~높음 | 라이브러리 | arc42 §7, AWS · Azure · Google |
| F2 관리형 서비스 의존 | 특정 업체 기능을 어디까지 쓰나 | 높음. 데이터 · 권한이 함께 묶인다 | 로컬 도구 | Google 핵심 원칙, 종합 |
| F3 계정 · 네트워크 구조 | 환경 분리, 주소 대역 | 높음. AWS 는 「한 번 하는 결정」 으로 묶는다 | 클라우드 안 씀 | AWS Cloud Foundations |
| F4 인프라 정의 | 코드로 둘 것인가 | 중간 | 배포 없음 | AWS 운영 |
| F5 환경 종류와 일치 | 개발 / 스테이징 / 운영 | 낮음~중간 | 라이브러리 | 12-Factor X |
| F6 배포와 되돌리기 | 점진 배포, 기능 플래그 | 낮음~중간. 다른 결정을 되돌리기 쉽게 한다 | 배포 없음 | AWS OPS04, Azure |
| F7 관측 | 로그 · 지표 · 추적 형식, 상관 ID | 중간. 모든 모듈에 퍼진다 | 짧은 CLI | AWS OPS01, ASVS 16.1.1 |
| F8 가용성 · 장애 격리 | 목표 수치, 다중 리전 | 높음. 다중 리전은 데이터 설계까지 | 로컬 도구 | AWS REL10 · 11 |
| F9 배경 작업 | 큐 / 스케줄러 / 워크플로 엔진 | 중간 | 오래 걸리는 일 없음 | 종합 |

### G. 사용자 화면
| 항목 | 무엇을 정하는가 | 바꾸기 어려운 정도와 까닭 | 정할 필요 없는 때 | 근거 |
|---|---|---|---|---|
| G1 플랫폼과 틀 | 네이티브 / 크로스플랫폼 / 웹 / 터미널 | 높음. 사실상 다시 쓴다 | 화면 없음 | 종합 |
| G2 렌더링 방식 | 서버 / 클라이언트 / 정적 | 중간~높음 | 웹 아님 | 종합 |
| G3 다국어 | 문자열 분리, 방향, 형식 | 높음★. W3C 는 뒤에 붙이기가 훨씬 어렵다고 한다 | 한 언어로 확정 | W3C, ISO 25010 |
| G4 접근성 | 기준과 확인 방법 | 중간~높음 | 화면 없음 | FoSA, EAA |
| G5 디자인 토큰 · 컴포넌트 | 자체 / 가져오기 | 중간 | 화면이 몇 개뿐 | 종합 |
| G6 오프라인 · 실시간 | 끊겼을 때 무엇이 되나 | 높음(C8 과 한 결정) | 항상 온라인 | Android |

### H. 개발 방식과 레포
| 항목 | 무엇을 정하는가 | 바꾸기 어려운 정도와 까닭 | 정할 필요 없는 때 | 근거 |
|---|---|---|---|---|
| H1 언어 · 런타임 | 주 언어, 섞을지 | 높음. 전체 재작성 | 이미 정해진 플랫폼 | Johnson(Fowler 2003) |
| H2 주 틀 | 웹 틀, ORM 등 | 중간~높음. 업무 코드와 얽히면 높음 | 틀이 필요 없는 크기 | Constraint Decay, Boring Technology |
| H3 레포 구조 | 한 레포 / 여러 레포, 패키지 나누기 | 중간 | 단일 패키지 | 12-Factor I |
| H4 테스트 자리 | 어떤 경계에서 무엇으로 확인하나 | 중간. 경계 설계에 영향 | 없음(버릴 시제품 제외) | Claude Code 문서, AWS REL12 |
| H5 의존 정책 | 새 의존 기준, 고정, 갱신 주기 | 낮음 | 의존 없음 | ASVS 15.1.1, 12-Factor II |
| H6 빌드 · CI 문턱 | 무엇이 통과해야 합쳐지나 | 낮음 | 개인 실험 | AWS OPS03 |
| H7 결정 기록 | 결정과 까닭을 어디 남기나 | 낮음. 단, 까닭은 뒤에 되살리기 어렵다 | 아주 짧은 수명 | ADR, MADR, ISO 42010 |

### I. 에이전트가 코드를 쓸 때 새로 생기거나 무거워진 것
| 항목 | 무엇을 정하는가 | 바꾸기 어려운 정도와 까닭 | 정할 필요 없는 때 | 근거 |
|---|---|---|---|---|
| I1 첫 본보기 코드 | 뒤 코드가 따라 할 첫 구현 | 중간. 선례가 그대로 복제된다 | 에이전트를 안 쓸 때 | Precedent or Intent |
| I2 규칙을 두는 자리 | 말 / 지시 파일 / 린터 · 테스트 | 낮음 | 〃 | Claude Code 문서, OpenAI |
| I3 에이전트의 확인 수단 | 혼자 돌려 볼 명령, 실행 환경 | 중간 | 〃 | Claude Code 문서 |
| I4 기술 선택의 주인 | 모델 기본값에 맡기지 않을 항목 | 높음. H1 · H2 가 조용히 정해진다 | 어느 것이든 괜찮을 때 | LLM 선호 연구 |
| I5 판과 문서 공급 | 최신 API 를 어떻게 알려 주나 | 낮음 | 오래 안 바뀐 의존만 | When LLMs Lag Behind |
| I6 의존 대신 직접 구현 | 작은 기능을 가져올지 만들지 | 낮음~중간 | 〃 | OpenAI |

### J. 종류별로만 생기는 결정
| 종류 | 추가로 정할 것 | 바꾸기 어려운 정도와 까닭 | 근거 |
|---|---|---|---|
| 모바일 | 앱 ID, 서명 키, 최소 OS, 오프라인 | 높음★(앱 ID · 서명 인증서) | Android, Apple |
| 데스크톱 | 서명 · 업데이트 경로, 로컬 데이터 위치와 형식 | 중간~높음 | 종합 |
| CLI | E5 · E6 · E9 | 높음★ | clig.dev |
| 라이브러리 | 공개 범위, 최소 런타임, 의존 최소화, 동기/비동기 | 높음★ | SemVer, AIP-180 |
| 데이터 · ML | 지표 먼저, 학습 / 서빙 코드 공유, 데이터 · 모델 판, ML 이 필요한가 | 중간~높음 | Google Rules of ML |
| LLM 에이전트 | 에이전트가 필요한가, 단일 / 다중, 도구 권한, 사람 승인 자리, 평가, 모델 교체, 비용 | 중간 | Anthropic 2024, Google 에이전트 패턴 |
| 플러그인 | 이름(구성 요소의 이름공간), 판 고정, 최소 호스트 판, 데이터 자리 | 이름은 중간~높음 | Claude Code 플러그인 문서 |
| 임베디드 | 보안 부팅 키, 파티션, OTA 칸 수, 칩 | 높음★(eFuse 에 새긴 키 다이제스트) | ESP-IDF |
| 멀티테넌트 SaaS | D1 · D2, 호스팅 주체, 테넌트별 비용 측정 | 높음 | Azure, AWS SaaS Lens |

**표에서 드러난 것(조사자 추론).** ★ 는 대부분 「남이 이미 기대는 것」(이름, 공개 API, 저장된 데이터, 새겨진 키)에 몰려 있다. 안쪽 구조(B2 등)에는 ★ 를 붙일 직접 근거를 찾지 못했다.

## 2. 목록 길이에 관해 자료가 말하는 것
- **arc42 §8:** 「가장 필요한 주제만」 고르고, 그림의 주제를 다 채우려 하지 말라고 한다. 동시에 그 모음을 점검표로 쓰라고도 한다.
- **FoSA:** 중심 특성 목록을 가능한 한 짧게 하라고 한다(검색 발췌).
- **Azure ADR:** 구조나 핵심 품질에 영향을 주거나 되돌리기 어려운 선택만 싣는다.
- **C4:** 대부분의 팀은 네 단계 중 context 와 container 그림이면 충분하다고 한다.
- **Claude Code 문서:** 레포를 읽어 알 수 있고 실제로 찾아볼 것이면 적지 말라고 한다. 「아키텍처와 파일 배치를 CLAUDE.md 에 적기」 는 그만둬도 되는 옛 조언 표에 있다. 반대로 「레포에 없는 결정」 은 적으라고 한다.

## 3. 되돌리기 어려운 정도로 가르는 방법

| 방법 | 내용 | 비판 · 한계 |
|---|---|---|
| 한쪽 문 / 양쪽 문 (Amazon 주주 서한) | 되돌릴 수 없는 결정은 천천히, 나머지는 빠르게 | 원문도 큰 조직이 무거운 절차를 남용한다고 경고한다. 둘로만 나눈다는 점과 시간이 지나면 되돌리기 어려워진다는 점은 개인 블로그의 비판이다 |
| Abseil #87 (2024-10, 2025-11 고침) | 대부분은 양쪽 문. 새 API 와 저장 데이터는 한쪽 문이 될 수 있다. 노출 제한 · 플래그로 문을 바꾼다 | 구글 내부 경험 |
| 마지막 책임 순간 (Poppendieck) | 가능한 한 늦게 정한다 | Wirfs-Brock(2011): 결정이 퍼지는 데 시간이 걸리고 늦으면 남이 곤란하다. 「가장 책임 있는 순간」 을 제안 |
| 중요도 시험 (Zimmermann 2020) | 가치 · 위험, 핵심 이해관계자, 실행 품질, 외부 의존, 여러 곳에 걸침, 처음 해 봄, 과거 말썽의 7가지 | 원래 요구사항용 기준 |
| 「큰 결정」 기준 (Zimmermann 2023) | 중요도, 비용, 실행 기간, 나가는 의존, 결정 기간, 추상 수준, 낯섦의 7가지 | 실증 측정은 찾지 못함 |
| 진화적 아키텍처 | 결정을 되돌릴 수 있게 만들고 적합성 함수로 지킨다 | 책 본문을 직접 읽지 못함 |
| 되돌리기 어려움 없애기 (Fowler 2003) | 스키마 이전을 쉽게 만들자 스키마가 더는 아키텍처가 아니게 됐다 | 같은 글에서 Johnson: 모든 것을 바꾸기 쉽게 만들면 매우 복잡해진다 |

**미루는 쪽의 근거**
- Johnson(2003): 초기 결정은 「일찍 맞히고 싶은 결정」 일 뿐, 다른 것보다 더 잘 맞힐 가능성이 있는 것은 아니다.
- MonolithFirst(2015): 도메인을 알기 전에는 서비스 경계를 맞히기 어렵다.
- Yagni(2015): 미리 만든 기능에는 네 가지 비용이 든다. 단, 고치기 쉽게 하는 노력에는 적용하지 않는다.
- Menzies 외(171개 프로젝트, 2006–2014): 늦게 고칠수록 비싸진다는 효과의 증거를 찾지 못했다. 대상은 결함 · 이슈이지 아키텍처 결정이 아니다.

**먼저 정하는 쪽의 근거**
- Fowler designDead(2004 판): 넓은 출발 구조는 필요하고, 고칠 준비를 해 둔다.
- Boehm 계열(2차 요약): 앞 설계의 적정 비율은 1만 줄에서 거의 불필요, 10만 줄에서 약 20%, 1천만 줄에서 약 40%. 요구가 자주 바뀌면 줄어든다. 원문 표는 확인하지 못했다.
- Waterman 외(2차 요약): 앞 설계의 양은 요구 불안정, 기술 위험, 이른 가치, 팀 문화, 고객 민첩성, 경험의 여섯 힘이 정한다. 「드러나는 아키텍처」 전략도 기술 스택과 최상위 양식은 먼저 정한다.
- AWS(2026-11): 조직 차원의 기반을 「한 번 하는 결정」 으로 따로 묶었다.

## 4. 에이전트 시대의 측정 (서로 부딪히는 것을 함께 둔다)

**구조를 일찍 정하는 쪽**
- OpenAI(2026-02): 보통 엔지니어 수백 명일 때까지 미루는 구조가 에이전트와는 이른 전제 조건이 된다고 한다. 린터로 강제한다. 자사 경험담이고 대조군은 없다.
- 구조 명세 실험(2026-08): Sonnet 4.6 의 점수가 요구사항만일 때 5.08, 산문 구조 안내가 있을 때 8.42. 명세 형식의 차이는 강한 모델에서 작았다. 시스템 하나, 칸마다 3회, 유의성 검정 없음.
- 선례 대 의도(2026-10): 에이전트의 기본값과 레포 선례가 부딪히면 360번 중 359번 선례를 따랐다. 하네스가 실은 규칙은 공동 성공을 0/120 에서 117/120 으로 올렸다.

**제약을 늘리는 데 조심하라는 쪽**
- Constraint Decay(2026-05, 9월 개정): 구조 요구를 모두 붙이면 검사 통과율이 평균 27.28점 떨어졌다.
- 헥사고널 비교(2026-09): 기능 9개에서 헥사고널이 약 38%, 독립 과제 6개에서 약 8% 더 걸렸다. 모델 하나, 작은 서비스 하나, 과제당 한 번. 두 쪽의 차이가 구조만은 아니고, 어댑터를 바꿔 끼우는 비용은 재지 않았다.
- AGENTS.md 평가(2026-02, 9월 개정): 컨텍스트 파일은 대체로 성공률을 올리지 않고 비용을 평균 20% 넘게 늘렸다. 레포 개요는 도움이 되지 않았고, 표준이 아닌 관례를 적는 데는 쓸모가 있다고 했다.

**그 밖**
- 코드 깔끔함(2026-05, 660회): 통과율은 그대로, 토큰 7–8% 감소, 파일 다시 열기 34% 감소.
- 언어 · 라이브러리: 고성능 과제에서도 58% 가 파이썬이고 러스트는 0회. 25개 모델 후속 연구도 파이썬 쏠림을 확인했고, 대부분 자동이거나 쉬움 때문이었다.
- 정적 타입(2026-11, 업체 글): 같은 난이도에서 정적 · 동적 모두 약 65% 해결. 타입이 에이전트에 유리하다는 통념을 뒷받침하지 않는다.
- API 최신성: 자세한 문서 없이는 생성 코드의 42.55% 만 실행됐고, 구조화된 문서를 줘도 66.36%.
- 지시 파일과 코드의 차이: 경로 주장의 실제 오류는 약 2.2%. 의존 규칙은 18% 가 적은 날 이미 깨져 있었다.
- 자바 레포 151개: 에이전트 도입 뒤 구조 냄새의 총수는 거의 그대로였다(+1.1%, p=0.82).
- 프롬프트 문구만 바꿔도 구조가 다른 시스템이 나왔다(2026-04, 시연 수준).

## 5. 자료의 최신 판
| 자료 | 최신 | 확인 상태 |
|---|---|---|
| arc42 | 9.1.3 (2026-11) | 내려받기 쪽에서 확인. §8 주제 목록은 그림이라 읽지 못함 |
| MADR | 4.0.0 (2024-09-17) | 확인 |
| ISO/IEC 25010 | 2023 (2판), 특성 9개 | 2차 요약. arc42 쪽은 Testability 를 Flexibility 아래 두는데 분류가 맞는지 확인 못 함 |
| ISO/IEC/IEEE 42010 | 2022 (2판) | 목차에 「결정과 근거 기록」 절이 있음. 본문은 못 읽음 |
| AWS WAF | 2026-11-16 개편 | 확인. 기둥별 백서가 한 문서로 합쳐짐 |
| Azure WAF 아키텍트 글 | 2026-04-13 | 확인 |
| Google WAF | 기둥 6개 + 관점 3개(AI/ML, 에이전트, 금융) | 날짜 확인 못 함 |
| Twelve-Factor | 사이트 본문은 2017 판 | 개정은 `next` 브랜치에서 진행 중. Identity 추가는 2025-02 의 제안 |
| OWASP ASVS | 5.0.0 안정판, 17장 | 확인. 여러 장의 첫 절이 「문서로 남길 보안 결정」 |
| OWASP SAMM | 판 번호 확인 못 함 | Secure Architecture 의 두 흐름만 확인 |
| FoSA | 2판 (2025-03) | 2판 특성 목록은 접근 차단. 표에 쓴 이름은 1판(2020) 독서 노트 |

## 6. 계약 모양의 주장

WebFetch 결과 일부는 작은 모델의 요약을 거쳤다. 따옴표 인용을 문서에 옮기려면 원문 대조가 필요하다.

```yaml
evidence:
  - url: "https://docs.arc42.org/section-8/"
    supports: both
    claim: "횡단 개념은 가장 필요한 주제만 고르고 그림의 주제를 모두 다루려 하지 말라고 하면서, 모음을 점검표로 쓰라는 팁도 둔다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arc42.org/download"
    supports: current
    claim: "arc42 템플릿 최신은 9.1.3 (2026-11)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://learn.microsoft.com/en-us/azure/well-architected/architect-role/architecture-decision-record"
    supports: current
    claim: "ADR 에는 구조 · 핵심 품질에 영향을 주거나 되돌리기 어려운 선택만 싣는다. 확신 정도를 적고, 바뀌면 새 기록으로 대체한다. 기존 코드가 있는 작업에도 시작하라고 한다(2026-04-13 갱신)."
    touches: []
    decides: [OQ1, OQ4]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://c4model.com/diagrams"
    supports: current
    claim: "대부분의 팀에는 system context 와 container 그림이면 충분하다."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://docs.aws.amazon.com/wellarchitected/latest/framework/release-notes.html"
    supports: current
    claim: "2026-11-16 개편으로 기둥별 백서가 한 문서로 합쳐지고 Cloud Foundations 와 Cloud Workloads 로 나뉘었다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://docs.aws.amazon.com/wellarchitected/latest/framework/workloads.md"
    supports: current
    claim: "Cloud Foundations 는 계정 · 조직 차원에서 한 번 하는 결정을 다룬다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://docs.aws.amazon.com/wellarchitected/latest/framework/rel03.md"
    supports: both
    claim: "분할 수준을 의도해서 고르라고 한다. 첫 출시를 서두르는 제품의 마이크로서비스와, 안쪽 모듈성이 없는 모놀리스를 모두 흔한 문제로 든다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://12factor.net/"
    supports: current
    claim: "공식 사이트의 12요소 본문은 2017 갱신본이다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://github.com/twelve-factor/twelve-factor"
    supports: alternative
    claim: "개정은 next 브랜치에서 진행 중이고 아직 공식 본문을 대체하지 않았다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/OWASP/ASVS/v5.0.0/5.0/en/0x03-What-is-the-ASVS.md"
    supports: current
    claim: "ASVS 5.0.0 은 문서화 요구를 장의 첫 절에 두고, 문서 확인과 구현 확인을 별개로 본다. 결정은 문서나 공용 코드 라이브러리로 남길 수 있다."
    touches: []
    decides: [OQ1, OQ4]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://quality.arc42.org/standards/iso-25010"
    supports: current
    claim: "ISO/IEC 25010:2023 은 품질 특성 9개이며 Safety 가 새로 들어갔다. 하위 특성의 배치는 표준 원문으로 확인하지 못했다."
    touches: []
    decides: [OQ1]
    source_kind: secondary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://martinfowler.com/ieeeSoftware/whoNeedsArchitect.pdf"
    supports: both
    claim: "아키텍처는 일찍 맞히고 싶은 결정이지만 더 잘 맞힐 수 있는 것은 아니다. 되돌리기 어려움을 없애는 것이 아키텍트의 중요한 일이다. 모든 것을 바꾸기 쉽게 만들면 매우 복잡해진다(2003, 원문 직접 읽음)."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://www.sec.gov/Archives/edgar/data/1018724/000119312516530910/d168744dex991.htm"
    supports: current
    claim: "되돌릴 수 없는 1형 결정은 신중히, 되돌릴 수 있는 2형은 빠르게 한다. 큰 조직은 2형에도 1형 절차를 쓰는 경향이 있다."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://abseil.io/fast/87"
    supports: both
    claim: "대부분의 소프트웨어 결정은 양쪽 문이다. 새 API 와 저장된 데이터는 한쪽 문이 될 수 있고, 노출 제한과 플래그로 되돌리기 쉽게 만든다(2025-11-17 갱신)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://wirfs-brock.com/rebecca/blog/2011/01/18/agile-architecture-myths-2-architecture-decisions-should-be-made-at-the-last-responsible-moment/"
    supports: alternative
    claim: "마지막 책임 순간 대신 가장 책임 있는 순간을 제안한다. 결정이 퍼지는 데 시간이 걸리고 늦추면 남이 곤란해질 수 있다."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://ozimmer.ch/practices/2023/12/01/ADDefinitionOfReady.html"
    supports: current
    claim: "크거나 일찍 다룰 결정의 기준 7가지와, 결정할 준비가 됐는지 보는 5가지를 든다. 대안은 둘 이상이어야 한다."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://martinfowler.com/bliki/MonolithFirst.html"
    supports: both
    claim: "도메인을 알기 전에는 서비스 경계를 맞히기 어렵다는 주장과, 처음부터 서비스로 시작하자는 반론을 함께 싣는다(2015)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/1609.04886"
    supports: alternative
    claim: "171개 프로젝트에서 이슈를 늦게 고칠수록 비싸진다는 효과의 증거를 찾지 못했다. 대상은 결함이며 아키텍처 결정이 아니다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://scrapbox.io/nishio-en/Architected Agile Solutions for Software-Reliant Systems"
    supports: current
    claim: "Boehm 계열 분석에서 앞 설계의 적정 비율은 규모와 함께 커지고 요구 변동이 크면 줄어든다. 수치는 2차 요약이다."
    touches: []
    decides: [OQ1]
    source_kind: secondary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://developer.android.com/build/configure-app-module"
    supports: current
    claim: "앱을 낸 뒤에는 application ID 를 바꾸면 안 된다. 바꾸면 Play 스토어가 다른 앱으로 본다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://developer.apple.com/documentation/xcode/changing-the-bundle-identifier"
    supports: current
    claim: "App Store Connect 에 빌드를 올린 뒤에는 bundle ID 를 바꿀 수 없다(검색 발췌로 확인)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://learn.microsoft.com/en-us/azure/cosmos-db/partitioning-overview"
    supports: current
    claim: "Cosmos DB 의 분할 키는 고른 뒤 제자리에서 바꿀 수 없고 새 컨테이너로 옮겨야 한다. 작은 컨테이너에서는 분할 키가 별로 중요하지 않을 수 있다고도 적는다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://docs.npmjs.com/policies/unpublish"
    supports: current
    claim: "한 번 쓴 package@version 은 다시 쓸 수 없다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://google.aip.dev/180"
    supports: current
    claim: "API 의 이름, 타입, 기본값, 눈에 보이는 동작을 바꾸는 것은 호환을 깨는 변경이다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://clig.dev/"
    supports: current
    claim: "하위 명령, 플래그, 설정 파일, 환경 변수는 모두 지켜야 할 인터페이스다. 사람이 읽는 출력은 보통 바꿔도 된다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://learn.microsoft.com/en-us/azure/architecture/guide/multitenant/approaches/identity"
    supports: current
    claim: "테넌트의 신원 요구(SSO 연합, 다중 인증 등)는 나중에 더하기 어려울 수 있어 설계 때 고려하라고 한다(2026-07-02 갱신)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://www.w3.org/International/questions/qa-i18n"
    supports: current
    claim: "국제화는 설계의 기본 단계여야 하고 나중에 붙이는 것은 훨씬 어렵다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://docs.espressif.com/projects/esp-idf/en/stable/esp32/security/secure-boot-v2.html"
    supports: current
    claim: "Secure Boot 의 공개키 다이제스트는 eFuse 에 새기고 이후 업데이트는 그 키로 서명해야 한다. 「끌 수 없다」 는 직접 문장은 이 쪽에서 찾지 못했다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://opensource.guide/legal/"
    supports: current
    claim: "라이선스를 바꾸려면 기존 저작권자의 동의가 필요할 수 있어 처음에 알맞은 것을 고르라고 한다."
    touches: []
    decides: [OQ1]
    source_kind: secondary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://commission.europa.eu/news-and-media/news/safer-and-more-secure-digital-products-2026-09-11_en"
    supports: current
    claim: "EU 사이버복원력법의 취약점 · 사고 신고 의무는 2026-09-11 부터, 주요 의무는 2027-12-11 부터다(검색 발췌로 확인)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: both
    claim: "CLAUDE.md 에는 코드에서 알 수 없는 것만 적는다. 아키텍처와 파일 배치 설명은 그만둬도 되는 옛 조언으로 분류하고, 레포에 없는 결정은 적으라고 한다. 예외 없는 규칙은 훅으로, 선호는 모델 판단에 맡기라고 한다."
    touches: []
    decides: [OQ1, OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://openai.com/index/harness-engineering/"
    supports: current
    claim: "에이전트와 일할 때 엄격한 계층 구조는 이른 전제 조건이라고 주장하고 린터로 강제한다. AGENTS.md 는 목차로 짧게 두고, 지루한 기술이 에이전트에게 다루기 쉽다고 한다. 대조군 없는 자사 사례다(2026-02-11)."
    touches: []
    decides: [OQ1, OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://www.anthropic.com/engineering/harness-design-long-running-apps"
    supports: current
    claim: "계획 단계는 제품 맥락과 높은 수준의 기술 설계에 머물게 했다. 세부를 미리 틀리게 정하면 구현까지 번지기 때문이다. 새 모델이 나오면 하네스에서 더는 필요 없는 부분을 걷어 낸다(2026-03-24)."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2610.38244"
    supports: current
    claim: "에이전트 기본값과 레포 선례가 부딪히면 360번 중 359번 선례를 따랐다. 하네스가 실은 규칙은 공동 성공을 0/120 에서 117/120 으로 올렸다. 결정의 까닭과 우선순위도 남기라고 결론짓는다."
    touches: []
    decides: [OQ1, OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2605.06445"
    supports: alternative
    claim: "구조 요구를 모두 붙이면 백엔드 생성의 검사 통과율이 평균 27.28점 떨어졌다."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://dev.to/kstoyanovai/i-expected-hexagonal-architecture-to-help-my-coding-agent-it-didnt-3blg"
    supports: alternative
    claim: "한 모델 · 한 서비스 실험에서 헥사고널 쪽이 기능 9개에 약 38%, 과제 6개에 약 8% 더 걸렸다. 구조만의 효과로 가릴 수 없고 어댑터 교체 비용은 재지 않았다."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://arxiv.org/html/2608.21747v1"
    supports: current
    claim: "Sonnet 4.6 은 요구사항만일 때 5.08, 산문 구조 안내가 있을 때 8.42 점이었다. 명세 형식의 영향은 강한 모델에서 작고 약한 모델에서 컸다. 칸마다 3회인 탐색 연구다."
    touches: []
    decides: [OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://arxiv.org/abs/2602.11988"
    supports: alternative
    claim: "레포 컨텍스트 파일은 대체로 성공률을 올리지 않고 비용을 평균 20% 넘게 늘렸다. 레포 개요는 도움이 되지 않았고 표준이 아닌 관례를 적는 데는 쓸모가 있다(2026-09-29 v3)."
    touches: []
    decides: [OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2611.29916"
    supports: current
    claim: "컨텍스트 파일의 경로 주장은 실제 오류가 약 2.2% 인데, 의존 규칙 184개 중 33개는 적은 날 이미 깨져 있었다."
    touches: []
    decides: [OQ4, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2503.17181"
    supports: current
    claim: "파이썬이 최적이 아닌 고성능 프로젝트에서도 LLM 은 58% 에서 파이썬을 골랐고 러스트는 한 번도 고르지 않았다(ACL 2026 Findings)."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2608.06041"
    supports: current
    claim: "모델 25개에서 파이썬 쏠림이 이어졌고, 추천한 언어와 구현한 언어의 일치가 낮았다. 선택은 대부분 자동이거나 쉬움 때문이었다."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2604.09515"
    supports: current
    claim: "자세한 문서 없이는 생성 코드의 42.55% 만 실행됐고, 구조화된 문서와 큰 모델로도 66.36% 였다."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2605.20049"
    supports: both
    claim: "코드 깔끔함은 통과율을 바꾸지 않았지만 토큰을 7–8%, 파일 다시 열기를 34% 줄였다(660회)."
    touches: []
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://evilmartians.com/chronicles/type-errors-cost-our-coding-agents-under-one-percent-of-their-time"
    supports: alternative
    claim: "같은 난이도에서 정적 · 동적 타입 언어의 해결률이 모두 약 65% 였다. 에이전트 평가 서비스를 파는 업체의 글이다(2026-11-24)."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://arxiv.org/abs/2604.04990"
    supports: current
    claim: "코딩 에이전트는 틀 · 인프라 선택을 검토 없이 순식간에 하며, 프롬프트 문구만으로 구조가 다른 시스템이 나온다. 시연 수준의 근거다."
    touches: []
    decides: [OQ1, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/existing-first.md"
    anchor: "10. **승인.** 맞는 후보가 있으면 그 위에서 짓는 안을 권한다."
    line: 26
    claim: "이미 쓰는 것은 모아서 한 번에, 새로 들이는 것은 하나씩 승인받는다. 「어려운 것은 하나씩, 나머지는 한 번에」 와 모양이 비슷하지만 가르는 기준은 되돌리기 어려움이 아니라 새로 들이는가다."
    touches: []
    decides: [OQ1, OQ7]
  - id: RC2
    path: "plugins/spec-distill/references/existing-first.md"
    anchor: "4. **바깥 후보마다 보이는 정보 여섯.**"
    line: 14
    claim: "바깥 후보마다 공식 여부 · 사용 정도 · 유지 · 안정 단계 · 보안 · 라이선스를 보이고 점수는 매기지 않는다. 기술 스택 비교(H1 · H2 · H5 · A7)와 겹친다."
    touches: []
    decides: [OQ1, OQ7]
  - id: RC3
    path: "docs/superpowers/specs/2026-11-24-test-criteria-rules-design.md"
    anchor: "이 레포에 둘 다 없다"
    line: 118
    claim: "2026-11-24 설계는 GLOSSARY.md 와 ADR 이 이 레포에 없다고 적었다. 검색에 걸린 이 줄만 보았고 지금도 없는지 파일로 따로 확인하지는 않았다."
    touches: []
    decides: [OQ4]
  - id: RC4
    path: "docs/superpowers/roadmaps/HANDBOOK.md"
    anchor: "잘못 쌓인 맥락은 없는 것보다 나쁘다."
    claim: "늘 실리는 원칙 파일은 줄을 쓰기 전에 지금 확인하고 틀렸으면 지우게 한다. 새 steering 파일도 같은 자리에서 읽히면 이 규칙과 만난다(뒤 문장은 조사자 추론)."
    touches: []
    decides: [OQ4]
unanswered: "arc42 §8 주제 그림, FoSA 2판 특성 목록, ISO 25010 · 42010 본문, Boehm 원문 표, 진화적 아키텍처 본문, SAMM 판 번호, 『Software Architecture in Practice』 의 설계 결정 7범주는 원문으로 확인하지 못했다. 레포 하나 / 여러 개가 에이전트 성과에 주는 영향의 독립 측정과, 표의 어려움 등급을 뒷받침하는 정량 연구는 찾지 못했다."
```

**판 표기.** 이 조사가 다룬 표준 · 틀을 레포가 특정 판으로 쓰는 자리는 찾지 못해 `version.used` 를 비웠다. 찾은 범위는 마크다운에서 ADR · 헥사고널 · 되돌리기 관련 낱말뿐이다.

### 조사 6 — orchestrator · R1 · 묶음 2

- 확인 RC1 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#여덟 가지 모두 추천대로 할까요? — E3 는 시작 전이 아니다. 2026-12-25 에 첫 PR 계획까지 승인됐다. 상태 브랜치 `origin/conductor/2026-12-06-artifact-dashboard-brief` 의 STATUS.md(2026-12-28 20:41)는 E3 를 「구현 중」 으로 적는다
- 확인 RC2 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#문서에 구조 목록을 mermaid로 적고 diagram-design이 그것을 보고 그린다 — 사용자가 「가」 로 골랐다
- 확인 RC3 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#화면에서 목록의 줄을 누르면 그 줄을 가리키는 글이 복사되고 — 화면이 세션에 직접 글을 보내지 않는 방식에 「좋아」 라고 답했다
- 확인 RC4 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#E3까지 상자를 뺀다 (Recommended) — 에픽 화면의 「아키텍처」 상자는 E3 까지 뺀다
- 확인 RC5 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#§2 그림 파일과 확인 — mermaid 목록이 원본이고, 그림에 지문을 남기고, `diagram_check.py` 가 상자와 연결까지 견준다. 앞의 26,000바이트만 읽었다. 이 브랜치는 원격에 없다
- 확인 RC6 — 확인 — plugins/spec-distill/herdr/lookout/frame.js#export const SCREENS — 화면은 home · inbox · board · sessions 넷으로 고정이다
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/lookout_install.py#SOURCE = PLUGIN_ROOT / "herdr" / NAME — spec-distill 의 폴더만 깐다
- 확인 RC8 — 확인 — plugins/spec-distill/herdr/lookout/boot.py#PLUGIN_PREFIX = "spec-distill@" — 자료는 spec-distill 의 수집기에서만 온다
- 확인 RC9 — 확인 — docs/superpowers/specs/2026-12-10-lookout-status-board-design.md#화면은 세션에 입력을 보내지 않는다. — 그대로 있다
- 확인 RC10 — 확인 — ~/.config/herdr-app/AGENTS.md#You can't: use HTML, CSS, a web view — mod 는 HTML 을 띄우지 못한다
- 확인 RC11 — 확인 — ~/.config/herdr-app/gpui-kit.d.ts#export function image(path: string): NativeElement; — SVG · PNG · JPEG 파일을 원래 색으로 싣는다
- 확인 RC12 — 확인 — ~/.config/herdr-app/herdr.d.ts#Tabs: tab.new — 첫 메시지를 준 새 세션을 띄우는 명령이 형 정의에 있다. 돌려 보지는 않았다
- 확인 RC13 — 확인 — ~/.config/herdr-app/mods/lookout/draw_graph.js#export function orderPicture — 깔린 Lookout 은 상자를 직접 그리고 누르면 onOpen 을 부른다. 이 파일은 기본 브랜치에 없다
- 확인 RC14 — 확인 — ~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/skills/diagram-design/references/type-architecture.md#Diagrams of a codebase — 근거 없는 화살표를 그리지 않는 절차가 있다
- 확인 RC15 — 확인 — ~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/skills/diagram-design/SKILL.md#Above 9 nodes, it's probably two diagrams. — 상자 9개를 넘으면 나누라고 한다
- 확인 RC16 — 확인 — plugins/spec-distill/references/existing-first.md#바깥 후보마다 보이는 정보 여섯 — 후보 조사 규칙이 있고 설계문서의 한 절을 위한 것이다
- 확인 RC17 — 확인 — plugins/spec-distill/dependencies.md#본 판 — 1.3.1 · 2026-12-08. — mattpocock-skills 에 이미 기댄다
- 확인 RC18 — 미확인 — ~/.config/herdr-app/gpui-kit.d.ts#on_click — 그림 위에 누르는 영역을 겹치는 방식은 재료만 있고 돌려 보지 않았다
- 웹 — Claude Code 「Best practices」 의 「What you can stop doing」 표: 「Describe your architecture and file layout in CLAUDE.md」 / 「Claude reads the repo itself. Only write down what isn't in there.」 — https://code.claude.com/docs/en/best-practices (1차 · 확인 2026-12-28)
- 웹 — Claude Code 「memory」: CLAUDE.md 는 200줄 아래, paths 규칙은 맞는 파일을 다룰 때만 실린다. 같은 문서의 표는 쓰임에 「project architecture」 를 아직 적는다 — https://code.claude.com/docs/en/memory (1차 · 확인 2026-12-28)
- 웹 — 공개 프로젝트 3,346곳의 맥락 파일에서 의존 규칙 184개 중 33개(18%)가 적은 날 이미 깨져 있었다. 바라는 구조를 적은 경우가 많았다 — https://arxiv.org/abs/2611.29916 (1차, 초록 · 확인 2026-12-28)
- 웹 — 구조 요구를 모두 붙이면 검사 통과율이 평균 27.28점 떨어졌다 — https://arxiv.org/abs/2605.06445 (1차, 초록 · 확인 2026-12-28)
- 웹 — 레포 개요는 에이전트의 성공률을 올리지 않았고 비용은 평균 20% 넘게 늘었다. 표준이 아닌 관례를 적는 데는 쓸모가 있다 — https://arxiv.org/abs/2602.11988 (1차, 초록 · 확인 2026-12-28)
- 웹 — 모델은 낮은 수준의 형식(SVG)에서 성적이 떨어졌다 — https://arxiv.org/abs/2407.10972 (1차, 초록, 2024년 모델 · 확인 2026-12-28)
- 웹 — 그림의 화살표만 뒤집으면 관계 방향 정확도가 공개 모델에서 평균 33.48% 떨어졌다 — https://arxiv.org/abs/2607.02853 (1차, 초록 · 확인 2026-12-28)
- 웹 — 강한 모델에서는 아키텍처 글의 형식에 따른 품질 차이가 작았다 — https://arxiv.org/abs/2608.21747 (1차, 초록 · 확인 2026-12-28)
- 웹 — wayfinder 는 지도를 목차로만 쓰고(「The map is an index, not a store」) 결정 내용은 티켓 하나에만 둔다. 또렷하지 않은 질문은 「Not yet specified」 에 둔다 — https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md (1차 · 확인 2026-12-28)
- 웹 — LikeC4 는 글 모델에서 그림을 만들고 navigateTo 로 다른 그림에 들어간다 — https://likec4.dev/dsl/views/predicates/ (1차 · 확인 2026-12-28)

## R1

### 지금 이해
조사 다섯을 마쳤다. 코드에서 읽을 수 있는 구조를 늘 읽는 글에 적는 것은 최근 모델에 도움이 되지 않고, 제약을 늘리면 성능이 떨어진다는 근거가 있다. 레포에는 도표를 글과 맞추는 방법이 E3 에서 이미 정해져 구현 중이다.
다섯을 함께 띄운 까닭: 서로 기다릴 필요가 없는 질문이었다.
기록의 [추천 수락] 가운데 근거에 모델 짐작이 든 것은 넷이다(Q5 · Q7 · Q8 · Q9). Q7 의 (3)은 이번 라운드 OQ8 에서 다시 묻고, Q8 · Q9 는 뒤 라운드에서 다시 확인한다. Q5 는 둘로 나누는 뜻이 조사(되돌리기 어려움으로 가르기)와 맞는다.
라운드 1 의 Q4 는 E3 가 시작 전이라는 틀린 사실 위에서 물었다. OQ2 로 다시 묻는다.
coverage-mapper 에 준 기록은 물은 것 · 추천 줄을 줄여 실었고 전문의 레포 경로를 함께 주었다.
- 대체됨: E3 「도표와 같은 이해」 는 시작 전이다 → 설계가 승인됐고 구현 중이다 (조사 1 · 6)
- 대체됨: 「사용자가 보는 것과 에이전트가 읽는 것을 어떻게 같게 할까」 는 열려 있다 → 설계문서와 로드맵의 도표에 대해서는 2026-12-25 에 사용자가 정했다 (조사 1 · 6)
- 대체됨: Lookout 의 에픽 개요에 아키텍처 그림이 올 빈 자리가 있다 → 2026-12-25 에 E3 까지 빼기로 했다 (조사 1 · 6)
조사 호출 5/60 · 이 라운드 본체 직접 1
밀린 질문 5개 — 기존 도구 가운데 가져다 쓸 것(OQ6) · 조사 결과를 다음 세션에 넘기는 방법(OQ5) · Lookout 에 싣는 방식과 몫(OQ3 · OQ9) · 지도를 최신으로 유지하는 방법(OQ10) · 처음 써 볼 프로젝트(OQ11)

### 다음 결정
OQ2: 지도의 그림과 글을 맞추는 방법 · 추천: E3 방식 그대로
OQ4: 늘 읽는 steering 에 둘 것 · 추천: 코드에 없는 것만
OQ1: 정할 것 목록을 보이는 방법 · 추천: 필요한 것만 골라 보기
OQ8: Lookout 에서 고른 모듈로 이야기하는 방법 · 추천: 복사해 붙여 넣기

### 질문
전체 지도의 그림과 글을 맞추는 방법으로 E3 에서 고른 방식을 그대로 쓸까
「E3 방식 그대로 (추천)」 — 방법이 하나만 있게 된다. E3 구현이 끝나야 검사 스크립트를 함께 쓴다
「LikeC4 같은 모델 도구」 — 그림이 낡지 않는다. diagram-design 으로 그릴 수 없고 방법이 둘이 된다
「그림 파일이 원본」 — HTML 만 고친다. 에이전트가 좌표가 든 파일을 고쳐야 한다
에이전트가 매 세션 늘 읽는 steering 에 무엇을 둘까
「코드에 없는 것만 (추천)」 — 정한 것과 까닭, 안 만든 구조, 지도의 자리만. 지금 구조는 지도를 열어야 안다
「전체 뼈대까지」 — 뼈대도 늘 읽힌다. 비용이 들고 코드가 바뀌면 틀린 글이 된다
「아무것도 늘 읽히지 않기」 — 자리만 한 줄로. 정한 것을 모른 채 만들 수 있다
처음에 정할 것 80개쯤을 어떻게 보일까
「필요한 것만 골라 보기 (추천)」 — 뺀 것은 이름과 이유를 짧게 보인다. 뺀 목록도 훑어야 한다
「전체를 다 보기」 — 직접 고른다. 작은 프로젝트에서도 길다
「목록 없이 대화로」 — 빠진 것을 알아채기 어렵다
Lookout 에서 모듈을 고른 뒤 에이전트와 이야기하는 방법
「복사해 붙여 넣기 (추천)」 — 다른 화면과 같은 방식이다. 손이 한 번 더 간다
「복사 + 새 세션 열기」 — 모듈의 맥락을 가진 새 세션을 연다. Lookout 의 기준을 고쳐야 할 수 있다
「도는 세션에 바로 보내기」 — 매끄럽다. 직접 친 글과 가르기 어렵다

### 답
→ S2 · S3 · S4 · S5

### 조사 7 — blind-spot-prober · R2 · 묶음 3

# blind-spot-prober 보고 (2026-12-28)

계약은 받았고, 파일은 고치지 않았다. 가장 위험한 것은 1~3번이다. 셋 다 「지도를 어떻게 그리나」가 아니라 「누가, 언제, 왜 다시 여나」의 문제다.

## 순위와 처분할 것

| 순위 | 무엇이 잘못될 수 있나 | 받아들이면 달라지는 것 |
|---|---|---|
| 1 | 다시 열 일이 없어 석 달 뒤 지워진다. 이 레포에는 앞선 예가 있다 | 「첫 시작」 한 번짜리가 아니라, 되풀이되는 일 하나(예: 로드맵을 잡을 때 지도 보기)에 붙인다. 언제 쓸모없다고 볼지도 미리 정한다 |
| 2 | 첫 시험(devbrew)이 본래 목적을 시험하지 않는다 | 조사하고 정하는 길을 시험할 빈 프로젝트를 첫 판의 완료 기준에 넣거나, 첫 판을 「있는 코드의 지도」로 좁힌다 |
| 3 | 지도를 고칠 때와 고칠 사람이 없어 낡는다 | 고치는 때를 하나로 정한다(예: 구조를 바꾼 PR, 로드맵이 끝날 때). 진행 상태는 지도에 적지 않고 git 에서 계산해 덧입힌다 |
| 4 | 그림과 목록이 맞는 것을 「코드와 맞다」로 읽는다 | 「그림=목록」과 「목록=코드」를 따로 보이고, 목표 구조에는 지금의 예외를 함께 적는다 |
| 5 | 로드맵 도표가 지도의 부분집합이라고 보지만 상자의 종류가 다르다 | 로드맵이 「닿는 모듈」을 지도의 이름으로 적게 한다. E3 와의 새 약속이라 사용자에게 먼저 묻는다 |
| 6 | 비교표가 모델의 익숙한 선택을 근거 있어 보이게 만든다 | 되돌리기 어려운 결정에는 모델 기본값이 무엇인지 밝히고, 그 반대 후보를 하나 꼭 넣는다 |
| 7 | 컨텍스트 쌓기와 조사 · 질문 절차가 겹친다 | 새 플러그인은 조사 장치를 새로 만들지 않고 정할 것 목록 · 지도 · 바꾸는 규칙만 갖는다 |
| 8 | Lookout 화면이 첫 판을 붙잡는다 | 첫 판은 파일로 열리는 지도까지로 끊고, Lookout 은 E1 · E3 가 머지된 뒤에 한다 |
| 9 | 바꿀 때마다 묻는 일이 습관적인 승인이 된다 | 되돌리기 어려운 것만 답을 기다리고, 나머지는 바꾼 뒤 이유를 알린다. Q6 의 답을 좁히는 것이라 다시 물어야 한다 |
| 10 | 설계할 때는 모듈 계약이 실리지 않는다 | 로드맵 · 설계 단계가 닿는 모듈의 계약을 직접 열게 한다 |

## 1번의 근거: 같은 레포에서 이미 있던 일

- **agent-transparency**: 설계문서 날짜는 2026-08-05, 제거 설계는 2026-09-20 이다. 목적이 이번과 가깝다(에이전트가 하는 일을 사용자가 이해하게 함). 제거 이유는 「안 쓴다 · 무게 감축」이고, 사용자 자신의 설정에도 켜져 있지 않았다.
- **project-init**: 이틀 전 PR #575 로 지워졌다. 이름과 자리가 이번 것과 가장 가깝다. 사용자의 말은 「project init을 제거하는건 어때」이고, 왜인지는 찾지 못했다. **이유를 사용자에게 묻는 것이 가장 값싼 확인이다.**
- plugin-audit 도 2026-12-05 에 제거 계획이 있었다. 지금 남은 플러그인은 둘이다.
- 빈 프로젝트를 시작하는 일은 드물다. 지금 있는 실제 사례(lifebrew)는 이 플러그인 없이 이미 아키텍처 회의를 하고 있다.

```yaml
hidden_assumptions:
  - assumption: "[1위] 프로젝트 첫 시작을 돕는 플러그인은 만든 뒤에도 계속 쓰인다"
    why_risky: "시작은 프로젝트마다 한 번이다. 다시 여는 일이 없으면 유지비만 남는다. 같은 레포에서 비슷한 목적의 플러그인이 안 쓰여 지워졌다"
    evidence:
      - url: "https://se.jku.at/?p=13537"
        supports: current
        claim: "결정 기록(ADR)이 있는 공개 레포의 약 50%는 기록이 1~5개뿐이다. 저자들은 시도했으나 정착하지 않은 것으로 읽는다. 결정 기록에 대한 자료이고 지도를 잰 것은 아니다"
        touches: []
        decides: [OQ7, OQ9]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
      - url: "https://www.anthropic.com/engineering/harness-design-long-running-apps"
        supports: current
        claim: "하니스의 부품마다 「모델이 혼자 못 한다」는 가정이 들어 있어, 새 모델이 나오면 하나씩 빼 보며 아직 필요한지 확인하라고 한다"
        touches: []
        decides: [OQ7]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
  - assumption: "[2위] devbrew 에서 잘 되면 플러그인이 검증된다"
    why_risky: "devbrew 는 코드가 있어 탐색과 그리기만 시험한다. 조사 · 비교 · 스택 정하기라는 본래 목적은 시험되지 않은 채 나간다. 또 이 레포의 연결은 상당수가 skill 글의 Read 줄과 스크립트 호출이라, import 를 보는 도구로는 지도와 코드의 차이를 확인하기 어렵다(뒤 문장은 추론)"
    evidence:
      - url: "https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html"
        supports: current
        claim: "명세 중심 도구 셋을 써 본 평가다. 셋 중 둘은 있는 코드베이스에 들이는 일이 더 많아 보였고, 작은 버그에 전체 절차를 쓰는 것은 호두를 큰 망치로 깨는 격이라고 했다. 한 사람의 사용기다"
        touches: []
        decides: [OQ7, OQ11]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
  - assumption: "[5위] 로드맵 도표는 전체 지도의 부분집합이라 모듈 위에 얹으면 된다"
    why_risky: "E3 에서 정한 로드맵 그림의 상자는 「만들 것과 맡은 에픽」이고 전체 지도의 상자는 모듈이다. 공통 이름이 없으면 에이전트가 매번 짐작으로 잇고, 여러 모듈에 걸친 에픽은 자리가 없다"
    evidence: []
  - assumption: "[6위] 웹 조사를 많이 하고 비교하면 치우치지 않은 결정이 나온다"
    why_risky: "후보를 고르고, 견주고, 추천하는 것이 모두 같은 모델이다. 사용자는 자기 결정이 틀릴 수 있어 도움을 받으려는데, 틀림을 잡아 줄 쪽도 같은 방향으로 치우쳐 있다"
    evidence:
      - url: "https://arxiv.org/html/2503.17181v2"
        supports: current
        claim: "파이썬이 맞지 않는 고성능 과제에서도 58%가 파이썬이었고 러스트는 한 번도 쓰이지 않았다. 모델은 자기가 추천한 언어와 83% 어긋나게 구현했다"
        touches: []
        decides: [OQ7]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
      - url: "https://arxiv.org/abs/2601.08045"
        supports: current
        claim: "개발자 행동의 48.8%가 인지 편향을 보였고, 그 편향된 행동의 56.4%가 모델과의 상호작용에서 나왔다. 검색 요약에 따르면 관찰 대상은 14명이다"
        touches: []
        decides: [OQ7]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
  - assumption: "[10위] 모듈 계약은 그 모듈의 파일을 다룰 때 읽으면 제때 읽힌다"
    why_risky: "경계를 바꾸는 결정은 파일을 열기 전, 로드맵과 설계 대화에서 난다. 그때는 계약이 실리지 않는다. S3 를 뒤집을 일은 아니고 읽는 자리를 하나 더하는 문제다"
    evidence:
      - url: "https://code.claude.com/docs/en/memory"
        supports: current
        claim: "경로 규칙은 맞는 파일에 Read · Write · Edit 를 쓰거나 cat · head 처럼 읽기로 치는 명령으로 볼 때 실린다. sed -i 같은 셸 명령으로 고치면 실리지 않는다"
        touches: []
        decides: [OQ7, OQ9]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: current
        claim: "기본 제공 Explore · Plan agent 는 CLAUDE.md 를 읽지 않고 시작한다. 늘 읽는 steering 도 이 둘에는 닿지 않는다"
        touches: []
        decides: [OQ7]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
failure_modes:
  - mode: "[3위] 하나뿐인 지도가 몇 주 안에 낡고, 사용자와 에이전트가 함께 틀린 것을 본다"
    trigger: "로드맵 여럿이 나란히 돌며 구조를 바꾸는데 지도를 고칠 때와 사람이 정해져 있지 않다. 진행 상태까지 손으로 적으면 더 빨리 낡고, 같은 파일에서 충돌도 난다"
    evidence:
      - url: "https://www.oreilly.com/radar/when-ai-writes-the-code-specifications-need-an-exit-strategy/"
        supports: current
        claim: "명세를 소프트웨어의 영구한 글 사본으로 두는 것이 실수라고 한다. 여섯 달 뒤에는 코드 옆에 둘째 시스템이 생긴다며, 남을 사실은 코드 · 스키마 · 테스트로 옮기라고 한다(2026-08-17, 의견 글)"
        touches: []
        decides: [OQ7, OQ10]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
      - url: "https://www.iese.fraunhofer.de/content/dam/iese/dokumente/alte-dateien/study_software_architecture_documentation_for_developers_survey-en-fraunhofer_iese.pdf"
        supports: current
        claim: "현업 개발자 147명 조사에서 아키텍처 문서가 자주 낡아 있다는 통념이 확인됐다. 2013년 자료이고 검색 발췌로만 보았다"
        touches: []
        decides: [OQ10]
        source_kind: secondary
        checked_at: "2026-12-28"
        certainty: uncertain
  - mode: "[4위] 「맞음」 표시가 거짓 안심을 준다. 목표로 그린 구조를 에이전트가 이미 있는 것으로 읽는다"
    trigger: "E3 방식의 검사는 그림과 목록만 견준다. 목록이 코드와 다르면 둘 다 똑같이 틀린 채 통과한다. 지금 구조와 앞으로 만들 구조를 한 그림에 섞으면 더 헷갈린다"
    evidence:
      - url: "https://arxiv.org/html/2611.29916"
        supports: current
        claim: "적은 날 깨져 있던 규칙 33개 가운데 26개는 첫 맥락 파일이 생기기 전부터 코드가 어기고 있었다. 저자들은 바라는 구조를 적은 것으로 보고, 목표 · 지금의 예외 · 바뀌는 방향을 함께 적으라고 한다. 에이전트가 실제로 어떻게 반응하는지는 재지 않았다"
        touches: []
        decides: [OQ10]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
      - url: "https://arxiv.org/abs/2610.38244"
        supports: both
        claim: "모델 기본값과 레포 선례가 부딪히면 360번 중 359번 선례를 따랐다. 글로 적은 우선순위 규칙은 예시 코드만 둔 것보다 나았다(59/60 대 38/60). 정한 것을 적어 두는 쪽을 뒷받침하는 근거이기도 하다"
        touches: []
        decides: [OQ7, OQ10]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
  - mode: "[7위] 한 가지 일을 시작하는 데 의도 맞추기, 컨텍스트 쌓기, 새 조사, 로드맵 잡기를 차례로 거쳐 사용자가 건너뛴다"
    trigger: "새 플러그인이 조사 agent, 상태 파일, 넘김 형식을 따로 만든다. 80개 목록에서 뺀 항목까지 훑어야 한다"
    evidence:
      - url: "https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html"
        supports: current
        claim: "만들어진 글이 장황해 검토가 지루했고, 이 마크다운을 다 보느니 코드를 리뷰하겠다고 했다. 에이전트가 지시를 다 따르지 않는 일도 잦았다"
        touches: []
        decides: [OQ5, OQ7, OQ9]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
  - mode: "[8위] 지도는 되는데 Lookout 에 싣지 못해 첫 판이 끝나지 않거나, spec-distill 갱신 때 화면이 사라진다"
    trigger: "아직 머지되지 않은 화면과 E3 의 검사 스크립트, 돌려 보지 않은 누름 영역 겹치기에 한꺼번에 기댄다"
    evidence: []
  - mode: "[9위] 바꾸겠다는 질문이 잦아져 읽지 않고 승인하고, 자리를 비우면 나란히 도는 일들이 멈춘다"
    trigger: "정한 것이 많고 작은 변경도 모두 답을 기다린다. 「나머지는 모아서 확인」에서도 같은 일이 난다"
    evidence:
      - url: "https://www.anthropic.com/engineering/claude-code-auto-mode"
        supports: current
        claim: "사용자는 권한 질문의 93%를 승인하고, 시간이 지나면 무엇을 승인하는지 잘 보지 않게 된다. 도구 권한 질문을 잰 것이라 설계 질문에 그대로 옮길 수는 없다"
        touches: []
        decides: [OQ7]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
      - url: "https://conf.researchr.org/details/icsa-2026/icsa-2026-papers/34/Architecture-Decision-Records-Adoption-Impact-and-Developer-Engagement-in-Open-Sou"
        supports: current
        claim: "공개 레포의 결정 기록 5,800개 가운데 약 63%는 처음부터 「승인됨」으로 올라왔다. 저자들은 따져 보는 과정이 빠졌다고 본다"
        touches: []
        decides: [OQ7]
        source_kind: primary
        checked_at: "2026-12-28"
        certainty: confirmed
confidence: 0.75
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-09-20-remove-agent-transparency-design.md"
    anchor: "**쓰이지 않는다.** 로컬 `~/.claude/settings.json` 의 `enabledPlugins` 에 없고"
    line: 69
    claim: "agent-transparency 는 사용자 자신의 설정에도 켜져 있지 않았고 34파일의 유지비가 들었다. 결정 기록 D1(347행)의 제거 이유는 「안 쓴다 · 무게 감축」이다"
    touches: []
    decides: [OQ7, OQ9]
  - id: RC2
    path: ".claude-plugin/marketplace.json"
    anchor: "\"project-init\": null"
    line: 9
    claim: "project-init 은 제거 기록만 남았고 지금 플러그인은 quality-gates 와 spec-distill 둘이다. 새 이름을 project-init 이나 비슷한 말로 지으면 제거 기록과 부딪치거나 헷갈릴 수 있다(뒤 문장은 추론)"
    touches: []
    decides: [OQ9]
  - id: RC3
    path: "docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.state.md"
    anchor: "project init을 제거하는건 어때"
    line: 200
    claim: "project-init 제거는 사용자가 먼저 꺼냈다(S23, 이어 S24 「통째로 제거한다」). 이 두 줄에는 이유가 없다"
    touches: []
    decides: [OQ7, OQ9]
  - id: RC4
    path: "docs/superpowers/intent/2026-12-27-project-foundation-intent.md"
    anchor: "근거: 읽은 사실(lifebrew 는 다른 세션에서 아키텍처 회의가 진행 중)과 모델 짐작"
    line: 77
    claim: "지금 있는 빈 프로젝트 쪽 사례는 이 플러그인 없이 진행 중이다. 같은 줄이 빈 프로젝트의 스택 조사는 따로 시험해야 한다고 적었다"
    touches: []
    decides: [OQ11]
  - id: RC5
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md"
    anchor: "만들 것과 맡은 에픽까지만 그린다 · 에픽이 만드는 것이 바뀔 때만 고친다"
    line: 532
    claim: "E3 의 로드맵 그림은 만들 것과 맡은 에픽을 그리는 것으로 사용자가 「좋아」 했다. 이 문답에는 모듈이나 전체 지도와 이름을 맞춘다는 말이 없다"
    touches: []
    decides: [OQ10]
  - id: RC6
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md"
    anchor: "상태 「맞음」 은 지문을 찍은 뒤 목록이 바뀌지 않았다는 것만 뜻하는데"
    line: 556
    claim: "E3 에서도 「맞음」이 실제보다 큰 보증으로 읽히는 문제가 나와 그림 내용까지 견주게 고쳤다. 이 문답이 다루는 것은 그림과 목록이고 코드는 나오지 않는다"
    touches: []
    decides: [OQ10]
  - id: RC7
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md"
    anchor: "단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다"
    line: 8
    claim: "이 레포의 로드맵은 진행 상태를 문서에 적지 않고 git 에서 계산한다. 지도에 진행 상태를 손으로 적으면 이 방식과 어긋나고 원본이 둘이 된다(뒤 문장은 추론)"
    touches: []
    decides: [OQ10]
  - id: RC8
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "조사 agent 다섯(`coverage-mapper` · `blind-spot-prober` · `steelman-builder` · `repo-researcher` · `open-researcher`)"
    line: 426
    claim: "컨텍스트 쌓기에는 조사 agent 다섯, 세션을 넘겨 잇는 상태 파일, 후보 비교 규칙이 이미 있다. 새 플러그인의 조사 단계와 가장 크게 겹친다"
    touches: []
    decides: [OQ5, OQ6, OQ9]
  - id: RC9
    path: "plugins/spec-distill/scripts/lookout_install.py"
    anchor: "판 표지의 판이 다르다 → 폴더를 통째로 새 것으로 바꾼다(herdr 가 써 넣은 파일 포함)"
    line: 10
    claim: "Lookout 폴더에 넣은 도표는 spec-distill 판이 바뀌어 다시 깔릴 때 사라진다"
    touches: []
    decides: [OQ3, OQ9]
  - id: RC10
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "설계의 글자 · 수용 기준 · 사용자에게 보이는 동작에 닿는 물음은 스스로 정하지 않고 멈춰 돌려보낸다."
    line: 211
    claim: "담당자는 설계에 닿는 물음에서 이미 멈춰 리더를 거쳐 사용자에게 묻는다. 지도 변경 질문까지 더하면 같은 길에 멈춤이 늘어난다(뒤 문장은 추론)"
    touches: []
    decides: [OQ7, OQ9]
  - id: RC11
    path: "shared/tests/test_switch_tables.sh"
    anchor: "if len(plugins) == 2"
    line: 71
    claim: "공용 테스트가 진입 검사를 둔 플러그인 수를 둘로 고정한다. 셋째 플러그인이 진입 검사를 두면 이 테스트를 고쳐야 한다. 새 플러그인의 고정 비용 한 예다"
    touches: []
    decides: [OQ9]
```

## framing 에서 바로잡거나 조심할 것

- **27.28점 하락을 steering 의 근거로 넓혀 쓰지 말 것.** 그 연구는 백엔드 생성 과제에 구조 요구를 모두 붙였을 때를 쟀다. 늘 읽는 짧은 결정 기록을 잰 것이 아니다. 오히려 선례 연구(2610.38244)는 까닭과 우선순위를 적은 규칙이 효과가 컸다고 한다.
- **「새 파일을 만들 때 경로 규칙이 안 실린다」는 걱정은 지금 문서로는 풀렸다.** 2.1.197 에서는 문제로 신고됐지만(claude-code 이슈 #72688), 지금 문서는 Write · Edit 에도 실린다고 적는다. 돌려 보지는 않았다.

## 확인하지 못한 것

- E3 설계문서 원문. 이 기계의 작업 트리에서 찾지 못해 E3 에 관한 주장은 `E3.said.md` 의 문답만으로 썼다. 5번은 설계문서에서 모듈 이름 칸이 있는지 보면 바로 확정된다.
- project-init 을 지운 사용자의 이유.
- 이런 기획 플러그인이 석 달 뒤 얼마나 쓰이는지를 직접 잰 자료. 1번의 외부 근거는 결정 기록 쪽에서 빌린 것이고, 더 강한 근거는 이 레포의 기록이다.
- 웹 주장은 WebFetch 의 요약을 거친 값이다. 문서에 인용하려면 원문과 대조해야 한다.

### 조사 8 — orchestrator · R2 · 묶음 4

- 확인 RC19 — 확인 — docs/superpowers/specs/2026-09-20-remove-agent-transparency-design.md#쓰이지 않는다. — 사용자의 설정에 켜져 있지 않았고, 제거 이유는 「안 쓴다 · 무게 감축」 이다
- 확인 RC20 — 확인 — .claude-plugin/marketplace.json#"project-init": null — 제거 기록만 남았고 지금 플러그인은 둘이다
- 확인 RC21 — 확인 — docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.audit.md#project init을 제거하는건 어때 — 사용자가 먼저 꺼냈다. 이 기록과 제거 설계문서에서 까닭은 찾지 못했다
- 확인 RC22 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#만들 것과 맡은 에픽까지만 그린다 — 로드맵 그림의 상자는 만들 것과 에픽이다. E3 설계문서에서 「모듈」 이라는 낱말은 0건이다
- 확인 RC23 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다 — 진행 상태를 문서에 적지 않는다
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/lookout_install.py#폴더를 통째로 새 것으로 바꾼다 — 판이 다르면 폴더 안에 넣어 둔 것은 남지 않는다
- 확인 RC25 — 확인 — shared/tests/test_switch_tables.sh#if len(plugins) == 2 — 진입 검사를 둔 플러그인 수를 둘로 고정한다
- 확인 RC26 — 미확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#SVG 를 한글까지 그대로 그린다 — E3 가 2026-12-09 시안에서 봤다고 적었다. 이 세션에서 돌려 보지는 않았다
- 웹 — 기본 agent Explore 와 Plan 은 CLAUDE.md 없이 시작한다 — https://code.claude.com/docs/en/sub-agents (1차 · 확인 2026-12-28)
- 웹 — 명세 중심 도구 평가에서 작은 버그에 전체 절차를 쓰는 것은 호두를 큰 망치로 깨는 격이고, 마크다운을 다 보느니 코드를 리뷰하겠다고 했다. 한 사람의 사용기다 — https://martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html (1차 · 확인 2026-12-28)

### 조사 10 — orchestrator · R8 · 묶음 6

- 확인 RC34 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#herdr 는 자기 설정 폴더 아래의 그림 파일만 그리므로 — 수집기가 레포의 SVG 본문을 읽어 넘기고, 화면이 herdr 설정 폴더 아래에 내용의 지문을 이름으로 두고 그린다. 그림이 와도 보던 화면이 유지되는지는 구현의 첫 과제로 실제 창에서 본다고 적었다. 전체 지도의 SVG 도 같은 길로 실을 수 있다
- 확인 RC35 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#누르면 덮개 전체로 커지고 끌어서 볼 수 있다 — E3 의 누름은 그림 전체를 키우는 것이다. 그림 안의 상자를 누르는 동작은 적혀 있지 않다
- 확인 RC36 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/lookout-roadmap-views:plugins/spec-distill/herdr/lookout/main.js#const VIEWS = { home, inbox, board, sessions: sessionsView, roadmap, epic }; — 화면이 여섯으로 늘었고 목록은 여전히 코드에 고정이다. 다른 플러그인이 화면을 더하려면 이 파일을 고쳐야 한다
- 확인 RC37 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/lookout-roadmap-views:plugins/spec-distill/herdr/lookout/draw_graph.js#상자를 누르면 onOpen(번호, cx) — 누를 수 있는 상자를 직접 그리는 길이 브랜치에 있다

### 조사 11 — repo-researcher · R8 · 묶음 7

레포 루트는 `.` 이고, 아래 경로는 모두 이 루트 기준입니다.
표에서 `L/` = `plugins/spec-distill/herdr/lookout/`, `S/` = `plugins/spec-distill/scripts/` 입니다.

**읽은 범위**
- L 의 .js · .py · .json 전부와 `lookout_*.py` 6개는 전문을 읽었습니다.
- 바깥 스크립트는 `control_plane.atlas`, `gh_repo.gh_slug` · `gh_graphql`, `session_record.locate` 의 정의 자리만 봤습니다.
- 설계문서 · README · CHANGELOG · SKILL.md 는 열지 않았습니다. 다만 코드 주석에 「설계 §8」 · 「결정 B28」 같은 설계 인용이 많아, 설계의 말이 주석으로 섞여 들어왔습니다.
- 정적으로 읽기만 했고 실행해 보지 않았습니다.

## 1. 상자 (9개)

| # | 이름 | 파일 | 맡은 일 | 근거 자리 | 묶은 까닭 |
|---|---|---|---|---|---|
| A | 설치 · 열기 | `S/lookout_install.py` | 화면 폴더를 herdr 의 `mods/lookout` 에 복사하고, 닫혀 있으면 연다 | `place`, `open_mod`, `main` | 화면이 뜨기 전에 한 번 도는 별도 명령이다. 다른 lookout 파일을 import 하지 않는다 |
| B | 화면 본체 | `L/main.js`, `L/mod.json`, `L/seed.js` | herdr 값을 읽고, 1초마다 수집할 때인지 보고, 머신마다 수집을 띄우고, 고른 화면을 그리게 한다 | `class Lookout`: `tick` · `collect` · `ask` · `view` · `render` | 상태(`states` · `route`)와 herdr 호출이 거의 다 여기 있다. mod.json 은 여는 방식, seed.js 는 점검용 입력이라 붙였다 |
| C | 수집 결과 보관 | `L/schedule.js`, `L/collector.js`, `L/store.js` | 언제 물을지 정하고, 수집기 출력을 읽어 머신별 상태로 간직하며, 못 읽은 것은 앞 값을 잇는다 | `due` · `wantsGithub`, `argv` · `parse` · `settle`, `accept` | 셋 다 「수집 한 번」 의 앞뒤만 다루고 herdr 를 부르지 않는다 |
| D | 화면용 계산 | `L/shape.js`, `L/sessions.js`, `L/waiting.js`, `L/github.js`, `L/board.js` | 터미널과 세션 기록을 잇고, 대기 목록 · PR 묶음 · 보드 칸을 계산한다 | `terms`, `sessions`, `waiting`, `groupOf`, `lanes` | 입력을 고치지 않고 새 값을 내는 함수들이다. herdr 도 그리기 라이브러리도 import 하지 않는다 |
| E | 화면 그리기 | `L/frame.js`, `L/view_home.js`, `L/view_inbox.js`, `L/view_board.js`, `L/view_sessions.js`, `L/ui.js`, `L/words.js`, `L/icons/` | 틀(맨 위 줄 · 옆줄)과 화면 넷, 떠 있는 블록을 그린다 | `frame` · `floating`, 각 view 의 `render`, `W` | main.js 를 빼면 gpui 를 import 하는 파일이 모두 여기다. 글(words)과 조각(ui)은 이들이 함께 쓴다 |
| F | 시작 글 | `L/boot.py` | 그 머신에 깔린 가장 새 spec-distill 을 찾아 수집기를 돌린다 | `find`, `main` | 파일은 화면 폴더에 있지만 대상 머신의 파이썬에서 돈다. 머신 경계라 따로 뒀다 |
| G | 수집기 조립 | `S/lookout_collect.py`, `S/lookout_doc.py` | 폴더를 레포로 묶고 몫마다 시한을 나눠 부른 뒤 JSON 하나로 낸다 | `collect` · `fill_repo` · `attach_sessions`, `read_doc` | 명령줄 입구다. lookout_doc 은 이 입구의 둘째 명령(`doc`)일 뿐이라 붙였다 |
| H | 로드맵 · 에픽 읽기 | `S/lookout_epics.py` | 컨트롤 플레인 지도에 문서 · git 기록 · PR 을 얹어 로드맵 항목을 만든다 | `wanted` · `roadmap_entry` · `epic_prs` | 컨트롤 플레인 쪽 모듈에 기대는 양이 가장 많다 |
| I | GitHub · 세션 읽기 | `S/lookout_github.py`, `S/lookout_sessions.py` | GitHub 질의와 Claude Code 세션 목록 · 기록을 읽는다 | `read`; `list_sessions` · `read_record` | 둘은 서로 무관하다. 둘 다 「바깥 서비스 하나를 읽는 잎」 이고 상자 9개 한도 때문에 합쳤다. 한도가 없으면 나눈다 |

## 2. 이어짐 (12개)

| # | 어디서 → 어디로 | 무엇이 오가나 | 근거 자리 |
|---|---|---|---|
| 1 | A → B | 화면 폴더 전체(boot.py 포함)와 판 표지를 복사, 이어서 `mod.open` | `lookout_install.py` `place` · `open_mod` |
| 2 | B → C | 넘김: 시각 · 폴더 · 명령 결과. 받음: 「지금 물을까」, 인자, 새 머신 상태 | `main.js` `collect` · `ask` |
| 3 | B → D | 넘김: herdr 원자료와 머신 상태. 받음: 터미널 목록, 머신별 폴더, 세션 목록 | `main.js` `view` · `collect` |
| 4 | B → E | 화면 객체 `view`(세션 · 상태 · 길 · 시계 · 폴더)와 색(`theme()`) | `main.js` `view` · `render` |
| 5 | E → B | 누르기: `go` · `refresh` · `jump` · `peek` | `view_inbox.js` `detail`, `frame.js` `topBar` |
| 6 | E → D | 넘김: 세션 · 상태. 받음: 보드 줄, 세션 묶음, 대기 목록, PR 묶음 | `view_board.js` `render`, `view_home.js` `githubSection` |
| 7 | E → C | 간직한 상태에 묻기: 못 읽은 사유, 받은 때, 첫 수집 전인지 | `frame.js` `repoBlock` · `topBar`, `view_home.js` `progressSection` |
| 8 | D → C | 레포에 속하지 않은 사유 줄 (`github.js` 가 `problemsOf` 를 씀) | `github.js` `openCount` |
| 9 | B → F | boot.py 글을 읽어 `python3 -c <글> status [--no-github] <폴더…>` 로 그 머신에서 실행. 표준 출력 · 종료 코드가 돌아옴 | `main.js` `bootText` · `ask`, `collector.js` `argv` |
| 10 | F → G | 받은 인자 그대로 하위 프로세스. 출력과 종료 코드도 그대로. 못 찾으면 3 | `boot.py` `main` |
| 11 | G → H | 넘김: 지도 · GitHub 결과 · 시한. 받음: 물을 브랜치 · 번호, 로드맵 항목과 사유 | `lookout_collect.py` `read_github` · `fill_repo` |
| 12 | G → I | 넘김: 브랜치 · PR 번호 · 이슈, 세션 번호. 받음: PR · 이슈, 세션 줄 · 기록 칸 | `lookout_collect.py` `read_github` · `attach_sessions` |

- 상자 사이의 import 가운데 뺀 것은 하나입니다: C → E(`collector.js` 가 `words.js` 의 실패 글을 씀). 한도 때문이고 흐름에 중요하지 않습니다.
- H 와 I 는 서로 부르지 않습니다. GitHub 결과는 G 를 거쳐 H 로 갑니다.

## 3. 바깥과 닿는 경계

| 바깥 | 닿는 상자 | 근거 자리 |
|---|---|---|
| herdr 앱(터미널 · 에이전트 · pane · 스페이스 목록, `exec`, `agent.focus`, `terminal.peek`, Dock 배지) | B. E 는 `frame.js` 의 `run("mod.open")` 하나 | `main.js` 의 `from "herdr"` import, `frame.js` `floating` |
| `herdr-app` 명령과 herdr 홈 폴더 | A | `lookout_install.py` `herdr` · `main` |
| 그리기 라이브러리 `gpui-kit` · `gpui-base` | B, E | 각 파일의 import |
| 다른 머신 | B → F (herdr `exec` 의 `on: machine`) | `main.js` `ask` |
| Claude Code 설치 기록 `plugins/installed_plugins.json` | F | `boot.py` `registry_path` |
| Claude Code 세션 목록 `claude agents --json`, 세션 기록 `projects/*/<세션>.jsonl` | I | `lookout_sessions.py` `list_sessions` · `read_record`, `session_record.py` `locate` |
| GitHub (`gh api graphql`, `gh_repo.py` 를 거침) | I | `lookout_github.py` `_ask`, `gh_repo.py` `gh_graphql` |
| 사용자의 git 레포(읽기만) | G, H | `lookout_collect.py` `common_dir` · `worktrees`, `lookout_epics.py` `_git` |
| spec-distill 의 다른 스크립트: `control_plane` · `state_path` · `gh_repo`(G), `control_plane` · `roadmap_model` · `roadmap_status` · `conductor_state` · `team_files` · `workflow_superpowers` · `gh_repo`(H), `check_deps` · `repo_defaults`(A) | A, G, H | 각 파일의 import |
| 거꾸로 기대는 쪽: `S/single_roadmap.py` 가 `lookout_epics.doc_title` 을 가져다 씀 | H | `from lookout_epics import doc_title` |
| 웹 브라우저(`https://github.com/` 주소만) | E | `ui.js` `link`, `github.js` `safeUrl` |

## 4. OQ12 재료 — 다시 그려도 같을 것과 갈릴 것
이 절은 한 번 그려 본 제 판단이고, 두 번째 그림과 견준 결과가 아닙니다.
- **같게 나올 가능성이 큰 것**: B, A, F, G 와 이어짐 1 · 9 · 10. 프로세스나 머신이 갈리는 자리라 코드가 경계를 정합니다.
- **갈릴 가능성이 큰 것**
  - D 와 C 를 하나로 합칠지. 둘 다 herdr 를 부르지 않는 순수 함수입니다.
  - `shape.js` 를 B 에 둘지 D 에 둘지.
  - E 를 틀과 화면 넷으로 나눌지.
  - `lookout_doc.py` 를 따로 둘지.
  - I 를 둘로 나눌지.
- **import 만 훑으면 빠지는 이어짐**: 1 · 9 · 10 은 폴더 복사나 프로세스 실행이고, 5 는 `view` 에 실린 함수를 부르는 것입니다. 모두 import 문에 나오지 않습니다.

## 5. repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/herdr/lookout/main.js"
    anchor: "async ask(boot, machine, folders, github)"
    line: 190
    claim: "화면이 바깥 프로그램을 띄우는 자리는 여기 하나다. herdr 의 exec 로 그 머신에서 python3 에 boot.py 글과 인자를 넘긴다. lookout 폴더에서 exec 를 import 하는 파일도 main.js 뿐이다."
    touches: []
    decides: [OQ12]
  - id: RC2
    path: "plugins/spec-distill/herdr/lookout/main.js"
    anchor: "view() { const list = terms(this.raw()); return { sessions, states, route, go, refresh, jump, peek, clock, now, folders } }"
    line: 97
    claim: "본체와 화면들 사이의 접점은 그릴 때마다 새로 만드는 view 객체 하나다. 자료와 누르기 함수(go · refresh · jump · peek)를 함께 싣는다."
    touches: []
    decides: [OQ3, OQ12]
  - id: RC3
    path: "plugins/spec-distill/herdr/lookout/frame.js"
    anchor: "export const SCREENS = [\"home\", \"inbox\", \"board\", \"sessions\"]"
    line: 13
    claim: "화면은 넷으로 고정돼 있다. 옆줄은 이 목록에서 나오고, main.js 의 VIEWS 표가 이름을 그리는 함수에 잇는다. 도표 화면을 더하려면 SCREENS · VIEWS · words.js 의 W.screens 를 고쳐야 하고, 옆줄이 icon(name) 을 그리므로 icons/<이름>.svg 도 있어야 한다."
    touches: []
    decides: [OQ3]
  - id: RC4
    path: "plugins/spec-distill/herdr/lookout/main.js"
    anchor: "go(route, cx) { this.route = { view: route.view, pick: route.pick ?? null }"
    line: 72
    claim: "화면 이동의 상태는 { view, pick } 두 칸뿐이다. pick 은 지금 터미널 주소로만 쓰이고, 뒤로 가기나 여러 단계로 들어가는 길은 없다."
    touches: []
    decides: [OQ3]
  - id: RC5
    path: "plugins/spec-distill/herdr/lookout/main.js"
    anchor: "if (SCREENS.includes(name)) this.go({ view: name, pick: null }, cx)"
    line: 57
    claim: "떠 있는 Lookout 은 밖에서 온 명령(herdr-app do lookout.<화면>)으로 화면 넷 중 하나로만 바뀐다. 특정 레포 · 모듈을 지정해 여는 인자는 없다."
    touches: []
    decides: [OQ3, OQ9]
  - id: RC6
    path: "plugins/spec-distill/herdr/lookout/view_board.js"
    anchor: "// 카드 하나가 에픽 하나 — 누를 수 없다."
    line: 76
    claim: "전체 보드의 카드에는 on_click 이 없다. 다만 목록에서 항목을 골라 자세히 보는 꼴은 입력 대기 화면(view_inbox.js 의 row 와 detail, route.pick)에 이미 있다."
    touches: []
    decides: [OQ3]
  - id: RC7
    path: "plugins/spec-distill/scripts/lookout_collect.py"
    anchor: "dp = sub.add_parser(\"doc\")"
    line: 302
    claim: "수집기에는 브랜치의 문서 하나를 본문으로 내는 doc 명령이 있지만 화면은 부르지 않는다. collector.js 의 argv 는 늘 status 만 만들고, lookout 폴더에 doc 을 부르는 자리가 없다."
    touches: []
    decides: [OQ3]
  - id: RC8
    path: "plugins/spec-distill/scripts/lookout_doc.py"
    anchor: "def read_doc(folder, branch, rel, commit, deadline)"
    line: 128
    claim: "문서 읽기는 레포 상대경로만 받고, 그 브랜치의 worktree 를 먼저 보고 없으면 받은 커밋에서 읽는다. 상위 폴더 조각 · 절대경로 · UTF-8 이 아닌 본문은 거절한다."
    touches: []
    decides: [OQ3]
  - id: RC9
    path: "plugins/spec-distill/scripts/lookout_collect.py"
    anchor: "def blank_repo(common, folders, github)"
    line: 138
    claim: "status 출력의 레포 칸은 이름 · 폴더 · 기본 브랜치 · roadmaps · sessions · github 이다. 모듈 · 도표 · 아키텍처를 싣는 칸은 없다."
    touches: []
    decides: [OQ3]
  - id: RC10
    path: "plugins/spec-distill/herdr/lookout/store.js"
    anchor: "export const KNOWN_SCHEMA = 2"
    line: 4
    claim: "화면이 아는 출력 꼴 번호(2)와 수집기의 SCHEMA(lookout_collect.py, 2)가 따로 적혀 있다. 다르면 schemaOf 가 newer 나 older 로 표시하고, 화면은 그것을 옛 버전 알림으로 보인다."
    touches: []
    decides: [OQ3]
  - id: RC11
    path: "plugins/spec-distill/herdr/lookout/boot.py"
    anchor: "PLUGIN_PREFIX = \"spec-distill@\""
    line: 18
    claim: "수집기는 Claude Code 설치 기록에서 이름이 spec-distill@ 로 시작하고 scripts/lookout_collect.py 가 실제로 있는 설치본 가운데 가장 새 판으로 고른다. 다른 이름의 플러그인에 든 수집기는 찾지 못한다."
    touches: []
    decides: [OQ9]
  - id: RC12
    path: "plugins/spec-distill/scripts/lookout_install.py"
    anchor: "SOURCE = PLUGIN_ROOT / \"herdr\" / NAME"
    line: 40
    claim: "설치 스크립트는 자기 플러그인 안의 herdr/lookout 만 herdr 홈의 mods/lookout 에 넣는다. 인자를 받지 않고, 여는 호출에도 mod 이름만 넘긴다. 판 표지의 installed_by 가 자기 플러그인 이름과 다르면 바꾸지 않고 rc 4 로 끝난다."
    touches: []
    decides: [OQ9]
  - id: RC13
    path: "plugins/spec-distill/herdr/lookout/store.js"
    anchor: "export function accept(prev, doc, { github, at })"
    line: 98
    claim: "수집 결과를 덮어쓰지 않고 앞 값과 합친다. 이번에 못 읽은 GitHub · 로드맵 · 세션은 앞 값을 잇는다. 이 보관이 화면용 계산과 따로 있는 책임이라 상자를 나눴다."
    touches: []
    decides: [OQ12]
  - id: RC14
    path: "plugins/spec-distill/herdr/lookout/sessions.js"
    anchor: "export function sessions(list_, states)"
    line: 46
    claim: "herdr 의 터미널과 수집기의 세션 기록은 여기서 pid 로 만난다. 역할과 맡은 에픽도 여기서 정한다."
    touches: []
    decides: [OQ12]
  - id: RC15
    path: "plugins/spec-distill/scripts/lookout_collect.py"
    anchor: "def fill_repo(repo, trees, github, problems, total)"
    line: 170
    claim: "레포 하나를 worktree 목록과 지도, GitHub, 로드맵 문서 차례로 읽는다. GitHub 결과는 lookout_github 에서 받아 lookout_epics 로 넘기며, 두 모듈은 서로 import 하지 않는다."
    touches: []
    decides: [OQ12]
  - id: RC16
    path: "plugins/spec-distill/scripts/lookout_epics.py"
    anchor: "import control_plane as cp"
    line: 27
    claim: "로드맵 · 에픽 몫은 같은 플러그인의 control_plane · conductor_state · roadmap_model · roadmap_status · team_files · workflow_superpowers · gh_repo 를 import 한다. Lookout 을 spec-distill 밖으로 떼려면 이 묶음이 따라와야 한다."
    touches: []
    decides: [OQ9]
  - id: RC17
    path: "plugins/spec-distill/scripts/single_roadmap.py"
    anchor: "from lookout_epics import doc_title"
    line: 74
    claim: "Lookout 이 아닌 스크립트가 lookout_epics 의 함수를 쓴다. 모듈 경계를 거꾸로 넘는 의존으로, 파일 이름 앞머리로 가른 경계와 실제 의존이 어긋나는 자리다."
    touches: []
    decides: [OQ9, OQ12]
  - id: RC18
    path: "plugins/spec-distill/herdr/lookout/schedule.js"
    anchor: "export const EVERY = 60000"
    line: 4
    claim: "수집은 화면이 보일 때 앞 수집이 끝나고 1분 뒤, GitHub 은 5분마다다. 화면 쪽 실행 제한은 180초이고 수집기의 전체 상한은 150초(TOTAL_BUDGET)다."
    touches: []
    decides: []
unanswered: "두 세션의 그림이 실제로 비슷한지(OQ12)는 이 한 번의 조사로 알 수 없다 — 다른 세션이 그린 표와 견줘야 한다. 설치 스크립트를 부르는 쪽(파일 검색에 skills/lookout-open/SKILL.md 가 걸림)은 .md 라 열지 않았다."
```

### 조사 12 — repo-researcher · R8 · 묶음 7

# Lookout 안쪽 구조: 상자 9개, 이어짐 11개

**읽은 범위**
- `herdr/lookout/` 의 .js · .py · .json 전부와 `scripts/lookout_*.py` 6개를 끝까지 읽었다.
- 바깥 스크립트는 닿는 함수만 봤다: `control_plane.atlas`, `gh_repo.gh_graphql`, `session_record.locate`, `state_path.state_root_for_common`.
- `docs/` · CHANGELOG · README · SKILL.md 와 테스트 본문은 열지 않았다. 아이콘 svg 도 열지 않았다.
- 코드 안의 주석과 docstring 은 읽었다. 거기에 「설계 §n」, 「결정 Bn」 같은 인용이 있어 설계의 말이 조금 섞여 들어온다.

레포 루트는 `.` 이다. 아래 표의 js · `boot.py` · `mod.json` 은 `plugins/spec-distill/herdr/lookout/`, `lookout_*.py` 는 `plugins/spec-distill/scripts/` 아래에 있다.

## 상자

실행 자리는 둘로 갈린다. B–E 는 herdr 안의 화면이고, F–I 는 터미널이 열린 머신마다 도는 파이썬 프로세스다. A 는 설치할 때만 돈다.

| # | 이름 | 파일 | 맡은 일 | 근거 자리 | 이렇게 묶은 까닭 |
|---|---|---|---|---|---|
| A | 설치 · 열기 | `lookout_install.py` | 화면 폴더를 herdr 의 mods 폴더에 넣고, 떠 있지 않으면 연다 | `place` L103, `open_mod` L68, `main` L119 | 화면이 돌 때는 쓰이지 않고 따로 실행된다 |
| B | 화면 본체 | `main.js`, `schedule.js`, `seed.js`, `mod.json` | herdr 정보를 읽고, 수집 때를 정해 부르고, 고른 화면을 그리게 한다 | `class Lookout` L41, `collect` L150, `render` L198, `due` · `wantsGithub` (`schedule.js`) | 시계 · 수집 시작 · 화면 길을 `main.js` 가 쥐고, 나머지 셋은 그 규칙 · 점검 자료 · 창 설정이다 |
| C | 수집 결과 간직 | `collector.js`, `store.js` | 수집기 출력을 읽어 머신별 상태로 만들고, 이번에 못 읽은 칸은 앞 값을 잇는다 | `parse` · `settle` (`collector.js` L22 · L41), `accept` (`store.js` L98) | 둘이 이어서 「출력 → MachineState」 하나를 만든다 |
| D | 현황 계산 | `shape.js`, `sessions.js`, `waiting.js`, `github.js`, `board.js` | 터미널과 수집 결과를 이어 세션 역할 · 입력 대기 · PR 묶음 · 보드 칸을 낸다 | `terms`, `sessions`, `waiting`, `todo`, `lanes` | 모두 herdr 를 부르지 않고 받은 값으로 새 값만 만든다 |
| E | 화면 그리기 | `frame.js`, `view_home.js`, `view_inbox.js`, `view_board.js`, `view_sessions.js`, `ui.js`, `words.js`, `icons/` | 틀 · 화면 넷 · 떠 있는 블록을 그린다 | `frame` · `floating` · `SCREENS` (`frame.js`), 각 `render` | `view` 객체를 받아 그림을 내는 쪽과 그 공용 조각 · 글이다 |
| F | 수집기 찾기 | `boot.py` | 그 머신에 깔린 spec-distill 중 가장 새 판의 수집기를 찾아 돌린다 | `find` L35, `main` L60 | 작지만 화면과 각 머신 사이의 유일한 다리다 |
| G | 수집 조립 | `lookout_collect.py`, `lookout_doc.py` | 폴더를 레포로 묶고 몫마다 시간을 나눠 읽어 JSON 하나로 낸다 | `collect` L253, `fill_repo` L170, `main` L291 | `lookout_doc.py` 는 이 파일의 `doc` 명령으로만 닿는다 |
| H | 로드맵 · GitHub 읽기 | `lookout_epics.py`, `lookout_github.py` | 로드맵 · 에픽 칸을 짓고 PR · 이슈를 물어 에픽에 붙인다 | `wanted` L247, `roadmap_entry` L357 (epics), `read` L168 (github) | 물을 것 → 질의 → 에픽에 붙이기가 한 줄기다. 서로 import 하지 않고 G 가 잇는다 |
| I | 세션 기록 읽기 | `lookout_sessions.py` | Claude 세션 목록과 세션 기록에서 모델 · 컨텍스트 · 열린 질문을 읽는다 | `list_sessions` L32, `read_record` L65 | 레포가 아니라 Claude Code 기록을 읽고, 레포를 다 읽은 뒤 한 번 돈다 |

## 이어짐 (안쪽)

| # | 어디서 → 어디로 | 오가는 것 | 근거 자리 |
|---|---|---|---|
| 1 | A → B (폴더째라 C · D · E · F 의 파일도 함께) | `herdr/lookout` 복사본과 판 표지, 이어서 `mod.open` | `lookout_install.py` `shutil.copytree` L110, `open_mod` L76 |
| 2 | B → F, 결과는 B 로 | `python3 -c <boot.py 글> status [--no-github] <폴더>…` 를 그 머신에서 실행. 돌아오는 것은 종료 코드 · stdout · stderr | `main.js` `ask` L190–192, `collector.js` `argv` L10 |
| 3 | F → G | 받은 인자 그대로. 출력과 종료 코드는 수집기의 것 | `boot.py` L65 |
| 4 | G ↔ H | 폴더 · 지도 · 남은 시간 → 로드맵 항목 · GitHub 칸 · 못 읽은 사유 | `lookout_collect.py` L149–150, L203 |
| 5 | G ↔ I | 세션 번호 → 세션 줄 · 기록 칸 · 사유 | `attach_sessions` L228, `_record` L218 |
| 6 | B ↔ C | 실행 결과와 앞 상태 → 새 `MachineState` | `main.js` L166, L192 |
| 7 | B → D | herdr 목록(`raw()`)과 `states` → 세션 목록 · 머신별 폴더 | `main.js` `view()` L97–110 |
| 8 | B ↔ E | `view` 객체(세션 · 상태 · 길 · 시계)를 주고, 누르면 `go` · `refresh` · `jump` · `peek` 가 돌아온다 | `main.js` L97–110, L206–209 |
| 9 | E → D | 세션 · 상태 → 대기 순서 · 보드 줄 · PR 묶음 · 세션 묶음 | `view_home.js` L5–8, `view_board.js` L5, `view_sessions.js` L5, `frame.js` L6–9 |
| 10 | E → C | 상태 → 「불러오는 중」 같은 빈 화면 글, 레포별 못 읽은 사유 | `frame.js` L8, `view_board.js` L6, `view_home.js` L7 |
| 11 | D → C | 열린 PR 수를 셀 때 못 읽은 사유를 묻는다 (`problemsOf`) | `github.js` L4, L98 |

줄이려면 11번을 먼저 뺀다. import 한 줄짜리다.

## 바깥과 닿는 경계

아래 줄은 위 11개에 세지 않았다. 다 그리면 선이 12개를 넘는다.

| 닿는 상자 | 바깥 | 오가는 것 | 근거 자리 |
|---|---|---|---|
| A | `herdr-app` 명령 · herdr 홈의 `mods/` | `status`, `do mod.open`, 폴더 놓기 | `lookout_install.py` L73–76, L129–130 |
| B | herdr API | 터미널 · 에이전트 · pane · 스페이스 읽기, `exec`, 터미널로 가기 · 미리보기, Dock 배지, 화면 이름 명령 | `main.js` L3, L56, L79, L88, L126 |
| E | gpui-kit · gpui-base, herdr `run`, GitHub 웹 | 그리기, 블록을 누르면 `mod.open`, `https://github.com/` 링크만 | `frame.js` L3–5, L164, `ui.js` `link` L85 |
| F | Claude Code 플러그인 설치 기록 | `installed_plugins.json` 에서 `spec-distill@…` 의 설치 자리 | `boot.py` `registry_path` L22, `find` L35 |
| G | git, spec-distill 의 `control_plane` · `state_path` | 레포 · worktree 확인, 로드맵 지도(`atlas`) | `lookout_collect.py` L31–37, L90, L187 |
| H | GitHub(`gh_repo` 를 거친 `gh`), git, spec-distill 의 로드맵 모듈들 | GraphQL 질의, 문서와 커밋 시각, 지휘 표지 | `lookout_github.py` L160, `lookout_epics.py` L26–32, L377 |
| I | `claude agents --json`, `session_record` 가 찾은 세션 `.jsonl` | 세션 목록과 기록 | `lookout_sessions.py` L34, L69 |
| H (들어오는 쪽) | `single_roadmap.py` | `lookout_epics.doc_title` 을 가져다 쓴다 | `single_roadmap.py` L74 |

## 묶기가 갈릴 만한 자리 (조사자의 판단)

다른 세션이 다르게 그릴 수 있다고 보는 자리다. 이 조사는 한 번 그린 것이라 두 그림이 비슷한지는 말해 주지 않는다.
- C 를 B 나 D 에 합칠지. `store.js` 도 herdr 를 부르지 않는 계산 파일이다.
- H 를 로드맵과 GitHub 둘로 나눌지, H 와 I 를 「읽는 몫」 하나로 합칠지.
- F 를 따로 둘지, G 에 붙일지.
- `lookout_doc.py` 를 따로 그릴지. 지금 화면은 부르지 않는다.
- 덜 갈릴 자리: 화면(js)과 수집(py)의 경계, 수집기의 몫별 파일. 파일 나눔과 import 가 그대로 보여 준다.

## repo_claims

```yaml
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/herdr/lookout/main.js"
    anchor: "return parse(await exec(\"python3\", argv(boot, folders, { github }), { on: machine, timeout: EXEC_TIMEOUT }));"
    line: 192
    claim: "화면은 머신마다 python3 를 띄워 현황을 받는다. herdr 의 exec 를 import 하는 js 파일은 main.js 뿐이다."
    touches: []
    decides: [OQ12]
  - id: RC2
    path: "plugins/spec-distill/herdr/lookout/boot.py"
    anchor: "PLUGIN_PREFIX = \"spec-distill@\""
    line: 18
    claim: "수집기는 Claude Code 설치 기록에서 이름이 spec-distill@ 로 시작하는 플러그인 중 가장 새 판의 scripts/lookout_collect.py 로 찾는다. 다른 이름의 플러그인에 있는 수집기는 찾지 않는다."
    touches: []
    decides: [OQ9]
  - id: RC3
    path: "plugins/spec-distill/scripts/lookout_collect.py"
    anchor: "def collect(folders: list, github: bool = True) -> dict:"
    line: 253
    claim: "status 는 schema · collected_at · skipped · repos · problems 를 담은 JSON 하나를 낸다."
    touches: []
    decides: [OQ3]
  - id: RC4
    path: "plugins/spec-distill/scripts/lookout_collect.py"
    anchor: "def blank_repo(common: str, folders: list, github: bool) -> dict:"
    line: 138
    claim: "레포 하나의 칸은 name · top · common · github_url · folders · default_branch · default_commit · roadmaps · sessions · github · github_state 다. 모듈이나 도표를 담는 칸은 없다."
    touches: []
    decides: [OQ3]
  - id: RC5
    path: "plugins/spec-distill/herdr/lookout/store.js"
    anchor: "export const KNOWN_SCHEMA = 2;"
    line: 4
    claim: "화면이 아는 출력 꼴 번호는 2 이고 수집기의 SCHEMA(lookout_collect.py L39)와 짝이다. 번호가 다르면 newer · older 로 표시해 화면에 옛 버전 알림을 보인다."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "plugins/spec-distill/herdr/lookout/frame.js"
    anchor: "export const SCREENS = [\"home\", \"inbox\", \"board\", \"sessions\"];"
    line: 13
    claim: "화면은 넷으로 정해져 있다. 옆줄과 바깥 명령(main.js L57)이 이 목록을 쓰고, 그리는 함수는 main.js 의 VIEWS(L36)에 따로 적는다."
    touches: []
    decides: [OQ3]
  - id: RC7
    path: "plugins/spec-distill/herdr/lookout/main.js"
    anchor: "this.route = { view: route.view, pick: route.pick ?? null };"
    line: 73
    claim: "화면의 길은 화면 이름(view)과 고른 것(pick) 두 칸뿐이다. 지금 pick 은 입력 대기 화면이 터미널 주소를 고르는 데 쓴다(view_inbox.js L73)."
    touches: []
    decides: [OQ3]
  - id: RC8
    path: "plugins/spec-distill/herdr/lookout/view_board.js"
    anchor: "카드 하나가 에픽 하나 — 누를 수 없다."
    line: 76
    claim: "전체 보드의 에픽 카드와 옆줄의 로드맵 · 에픽 줄에는 누르기 처리가 없다. 보드에서 안쪽 화면으로 들어가는 길은 아직 없다."
    touches: []
    decides: [OQ3]
  - id: RC9
    path: "plugins/spec-distill/scripts/lookout_doc.py"
    anchor: "def read_doc(folder: str, branch: str, rel: str, commit, deadline) -> dict:"
    line: 128
    claim: "수집기에는 브랜치의 문서 하나를 경로 울타리 안에서 읽는 doc 명령이 있다. 화면의 argv 는 늘 status 만 만들어(collector.js L11) 지금 화면은 이 명령을 부르지 않는다."
    touches: []
    decides: [OQ3]
  - id: RC10
    path: "plugins/spec-distill/scripts/lookout_epics.py"
    anchor: "import conductor_state as cs"
    line: 26
    claim: "로드맵 몫은 같은 scripts 폴더의 conductor_state · control_plane · gh_repo · roadmap_model · roadmap_status · team_files · workflow_superpowers 를 직접 import 한다. 수집 쪽은 spec-distill 에서 떼어 혼자 돌지 못한다."
    touches: []
    decides: [OQ9]
  - id: RC11
    path: "plugins/spec-distill/scripts/lookout_install.py"
    anchor: "SOURCE = PLUGIN_ROOT / \"herdr\" / NAME"
    line: 40
    claim: "설치 스크립트는 자기 플러그인의 herdr/lookout 폴더를 herdr 홈의 mods/lookout 에 통째로 넣고 mod.open 으로 연다. 인자를 받지 않으며, installed_by 가 다른 같은 이름의 폴더는 바꾸지 않고 rc 4 로 끝난다."
    touches: []
    decides: [OQ9]
  - id: RC12
    path: "plugins/spec-distill/herdr/lookout/main.js"
    anchor: "const name = await nextCommand();"
    line: 56
    claim: "떠 있는 Lookout 은 바깥에서 화면 이름을 명령으로 받아 그 화면으로 간다. 네 화면 이름 밖의 명령은 무시하고, pick 은 늘 null 로 둔다."
    touches: []
    decides: [OQ3, OQ9]
  - id: RC13
    path: "plugins/spec-distill/herdr/lookout/shape.js"
    anchor: "herdr 를 부르지 않는다(node 가 그대로 읽는다)."
    line: 2
    claim: "shape · sessions · waiting · github · board · store · collector · schedule · words 의 머리 주석이 herdr 를 부르지 않는다고 적고 있고 import 도 그렇다. herdr 를 import 하는 js 는 main.js 와 frame.js 둘이다. 코드가 스스로 드러내는 묶음 경계다."
    touches: []
    decides: [OQ12]
  - id: RC14
    path: "plugins/spec-distill/scripts/lookout_collect.py"
    anchor: "branches, numbers, issues = le.wanted(folder, atlas, deadline)"
    line: 149
    claim: "로드맵 몫과 GitHub 몫은 서로 import 하지 않고 수집 조립이 차례로 잇는다: wanted 가 물을 것을 내고, lg.read 가 묻고, roadmap_entry 가 결과를 에픽에 붙인다. 한 상자로도 두 상자로도 그릴 수 있다."
    touches: []
    decides: [OQ12]
  - id: RC15
    path: "plugins/spec-distill/scripts/lookout_sessions.py"
    anchor: "done = subprocess.run([\"claude\", \"agents\", \"--json\"]"
    line: 34
    claim: "세션 몫은 claude agents --json 과 세션 기록 파일만 읽는다. 수집 조립이 작업 폴더로 레포에 붙인다(attach_sessions)."
    touches: []
    decides: []
  - id: RC16
    path: "plugins/spec-distill/scripts/single_roadmap.py"
    anchor: "from lookout_epics import doc_title"
    line: 74
    claim: "Lookout 밖의 스크립트가 Lookout 의 함수를 가져다 쓰는 자리가 하나 있다. 의존은 한 방향만이 아니다."
    touches: []
    decides: [OQ9]
unanswered: "두 세션의 그림이 비슷한지(OQ12)는 이 한 번으로 알 수 없다. herdr 가 mod.json 을 어떻게 읽는지, gpui-kit 이 도표를 그릴 수 있는지, lookout_install.py 를 누가 부르는지(코드에는 lookout-open 이름만 보인다)는 읽은 코드에 없다."
```

### 조사 13 — open-researcher · R8 · 묶음 7

확인한 날은 모두 2026-12-28 이다. 레포는 Claude Code 판을 고정하지 않는다. `used` 에는 레포 문서에 「확인한 판」 · 「잰 판」으로 적힌 값 가운데 가장 높은 2.1.357(`docs/plugin-authoring.md`)을 적었다. `dependencies.md` 의 플러그인 설치 기록 절은 2.1.353 이다. 최신 upstream 은 2.1.358(공식 CHANGELOG 맨 위)이다.

주문의 전제와 어긋난 점이 둘 있다.
- `check_deps.py` 는 바깥 플러그인을 확인하지 않는다. PATH 에 프로그램이 있는지만 본다(RC4).
- `diagram-design` 은 `plugins/` 아래와 `dependencies.md` 에 한 번도 나오지 않는다. 의도 · 로드맵 · 설계 문서에만 있다(RC7).

문서끼리 어긋난 곳은 아래 「어긋남」 표시가 붙은 항목이다.

```yaml
evidence:
  # ── 1. 의존 선언 ──
  - url: "https://code.claude.com/docs/en/plugins/dependencies.md"
    supports: alternative
    claim: "plugin.json 에 공식 `dependencies` 배열이 있다. 항목은 \"이름\", \"이름@마켓플레이스\", {name, version, marketplace} 셋 중 하나다. version 은 semver 범위(~2.1.0, ^2.0, >=1.4, =2.1.0)다. 이름만 적으면 선언한 플러그인과 같은 마켓플레이스에서 찾고, 어느 판이든 받는다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "2.1.357", latest: "2.1.358"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/marketplace-reference.md"
    supports: alternative
    claim: "`dependencies` 는 marketplace.json 의 플러그인 항목에도 적을 수 있다. 뜻은 「Plugins that must be enabled for this one to work」다. 다른 마켓플레이스의 의존은 루트 marketplace.json 의 `allowCrossMarketplaceDependenciesOn` 에 그 이름이 있어야 설치된다. 사용자가 같은 scope 에 이미 깔아 켠 의존은 이 검사를 받지 않는다(예외는 dependencies.md 쪽 설명)."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/install.md"
    supports: alternative
    claim: "자동 설치된다. 플러그인을 설치하면 선언한 의존도 같은 scope 에 설치하고 켠다. 켤 때는 깔려 있으나 꺼진 의존을 함께 켜고, 깔려 있지 않으면 켜기가 실패한다. 다른 켜진 플러그인이 기대는 플러그인은 끄기를 거부하고, 둘을 차례로 끄는 명령을 보인다. 제거할 때 자동 설치된 의존은 `claude plugin prune` 을 돌릴 때까지 남는다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/troubleshooting.md"
    supports: alternative
    claim: "의존이 없거나(`Dependency \"<dep>\" is not installed`), 꺼져 있거나(`is disabled`), 판이 범위 밖이면(`Requires \"<dep>\" <range>, installed <version>`) 기대는 플러그인이 설치되지 않거나 깔린 채 꺼진 상태로 남는다. 의존이 꼭 필요한 기능만 빼고 켜 두는 「선택 의존」 칸은 읽은 문서(매니페스트 · 의존 · 문제 해결 문서)에 없다. `claude plugin list --json` 의 errors · errorDetails 에 `dependency-unsatisfied` · `dependency-version-unsatisfied` 로 나온다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/dependencies.md"
    supports: alternative
    claim: "판 범위는 의존 플러그인이 사는 레포의 git 태그 `<플러그인>--v<판>` 으로 풀린다. 상대 경로 소스(./plugins/x)면 마켓플레이스 레포의 태그를 본다. 맞는 태그가 없으면 상대 경로 플러그인은 마켓플레이스의 지금 사본을 깔고 범위는 로드할 때 검사한다. 벗어나면 기대는 쪽이 꺼진 채로 남는다. 자기 레포를 가진 플러그인이면 설치가 실패한다. 태그는 `claude plugin tag --push` 로 만든다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/dependencies.md"
    supports: alternative
    claim: "빠진 의존은 `claude plugin install` 말고도 `/reload-plugins`, 마켓플레이스 자동 업데이트, `claude plugin marketplace add`, `claude plugin update`(2.1.319 이상) 때 설치된다. 개발 중에는 `--plugin-dir` 를 둘 주면 로컬 사본이 의존을 채우고, 이때 판 범위는 검사하지 않는다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed

  # ── 2. 다른 플러그인의 skill · agent 부르기 ──
  - url: "https://code.claude.com/docs/en/plugins/dependencies.md"
    supports: both
    claim: "의존 문서는 플러그인 의존을 「another plugin that your plugin relies on, such as one whose MCP server or skill it calls」 로 정의한다. 다른 플러그인의 skill 을 부르는 것을 공식 용례로 전제한다. 「skill 본문에서 다른 플러그인의 skill 을 이렇게 부르라」는 문법 안내는 읽은 문서에서 찾지 못했다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/skills.md"
    supports: both
    claim: "플러그인 skill 의 이름은 `플러그인:skill` 이다. `disable-model-invocation: true` 가 없는 skill 은 Claude 가 Skill 도구로 부를 수 있고, 그 제한은 어느 플러그인의 skill 인지 가리지 않는다. 그러니 이 값을 켠 skill 은 다른 플러그인의 skill 이 모델을 거쳐 부를 수 없다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugin-evals#agent-type-not-found-for-one-of-your-plugins-agents"
    supports: both
    claim: "플러그인 agent 는 `플러그인:agent` 로 띄운다. 그 플러그인이 로드되지 않았으면 Agent 도구 호출이 `Agent type '<plugin>:<agent-name>' not found. Available agents: ...` 로 실패한다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/sub-agents.md"
    supports: both
    claim: "agent frontmatter 의 `skills` 에 적은 skill 이 없거나 꺼져 있으면 건너뛰고 디버그 로그에만 경고를 남긴다. 화면에는 보이지 않는다. 다른 플러그인의 skill 을 여기에 어떤 이름꼴로 적는지는 문서에서 찾지 못했다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"
    supports: both
    claim: "없는 skill 을 부르면 「Unknown skill」 오류가 나는 것으로 보인다. 2.1.352 항목이 동기화된 skill 이 「Unknown skill」 로 실패하던 문제를 고쳤다고 적는다. 설치되지 않은 플러그인의 skill 을 Skill 도구로 부를 때의 동작을 설명한 공식 문서는 찾지 못했다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain

  # ── 3. 다른 플러그인의 파일에 닿기 ──
  - url: "https://code.claude.com/docs/en/plugins/manifest-reference.md"
    supports: both
    claim: "`${CLAUDE_PLUGIN_ROOT}` 는 그 플러그인 자신의 설치 폴더만 가리킨다. 다른 플러그인의 루트를 주는 변수는 변수 표에 없다. 이 변수는 skill · agent 본문에서 글자로 치환될 뿐 Bash 도구의 환경 변수로는 들어가지 않는다."
    touches: []
    decides: [OQ9, OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/loading.md"
    supports: both
    claim: "마켓플레이스 플러그인은 `~/.claude/plugins/cache/<마켓>/<플러그인>/<판>/` 에 복사되고, 판이 바뀔 때마다 경로가 바뀐다. 플러그인 폴더 밖의 파일은 복사되지 않아 `../shared` 같은 상대 경로는 설치본에서 닿지 않는다. 매니페스트나 마켓플레이스 항목의 구성 요소 경로가 플러그인 밖으로 풀리면 `path escapes plugin directory` 로 그 요소만 빠진다."
    touches: []
    decides: [OQ9, OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/cli-reference.md"
    supports: alternative
    claim: "다른 플러그인의 설치 폴더를 찾는 문서화된 길로는 `claude plugin list --json` 의 `installPath` 가 있다(`id` · `version` · `enabled` 와 함께 늘 나온다). 로컬 경로로 등록한 마켓플레이스에서 제자리로 읽는 플러그인은 실제 폴더가 `readFromFolder`(2.1.289 이상)에 나온다. 이 명령을 플러그인끼리 파일을 쓰는 길로 권하는 문장은 없다."
    touches: []
    decides: [OQ9, OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/components.md"
    supports: alternative
    claim: "플러그인이 켜져 있는 동안 그 `bin/` 의 파일은 Bash 도구의 PATH 에 들어간다. 그래서 다른 플러그인의 skill 도 경로를 모른 채 명령 이름으로 부를 수 있다(뒤 문장은 앞 사실에서 끌어낸 추론이고, 문서가 플러그인 사이 용도로 적은 것은 아니다). 제약: 최상위 `bin/` 이 있는 플러그인은 claude.ai 와 Cowork 에 설치되지 않는다."
    touches: []
    decides: [OQ9, OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/plugins/manifest-reference.md"
    supports: both
    claim: "`${CLAUDE_PLUGIN_DATA}` 는 `~/.claude/plugins/data/<플러그인-마켓>/` 이다. 업데이트해도 남고, 마지막 설치를 지우면 기본으로 지워진다. 플러그인마다 따로이고, 플러그인끼리 함께 쓰는 데이터 폴더는 문서에 없다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed

  # ── 4. 같은 마켓플레이스 안에서 파일 함께 쓰기 ──
  - url: "https://code.claude.com/docs/en/plugins/host-marketplace.md"
    supports: current
    claim: "「Share files within a marketplace with symlinks」 절이 공식 방법이다. 캐시에 복사할 때 링크의 대상이 플러그인 안이면 상대 링크로 남고, 같은 마켓플레이스의 다른 자리면 내용이 복사되며(dereferenced), 마켓플레이스 밖이면 건너뛴다. 예로 다른 플러그인의 skill 폴더를 `ln -s ../../shared-plugin/skills/foo ./skills/foo` 로 싣는다."
    touches: []
    decides: [OQ9, OQ3]
    source_kind: primary
    checked_at: "2026-12-28"
    version: {used: "2.1.357", latest: "2.1.358"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/host-marketplace.md"
    supports: both
    claim: "어긋남(1/2): 같은 절은 「For plugins installed from a local path … preserves only symlinks that resolve within the plugin's own directory and skips all others」 라고 적는다. 로컬 경로로 설치하면 `shared/` 링크가 빠진다는 뜻으로 읽힌다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/loading.md"
    supports: both
    claim: "어긋남(2/2): 이 문서는 로컬 경로로 등록한 마켓플레이스의 상대 경로 플러그인을 복사하지 않고 제자리에서 읽는다고 적는다. 그러면 링크가 그대로 살아 있다. host-marketplace 문서도 다른 절(「Edit plugins in place on a shared directory」)에서는 복사하지 않는다고 적는다. 「installed from a local path」 가 어느 경우를 말하는지는 문서에 없다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/plugins/loading.md"
    supports: both
    claim: "표현 차이: 구성 요소 경로로 쓰는 링크의 예외를 loading 문서는 「links between plugins within one marketplace」 로, host-marketplace 문서는 「Elsewhere within the same marketplace」 로 적는다. 플러그인이 아닌 `shared/` 폴더가 앞 문장의 예외에 드는지는 글만으로 정해지지 않는다."
    touches: []
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-code/issues/41392"
    supports: both
    claim: "링크 처리는 판마다 달랐다는 사용자 보고가 있다. 2.1.88 에서는 링크가 링크 그대로 남았고, 2.1.117 의 Linux 에서는 통째로 빠졌으며, 한 사용자는 2.1.168 에서 고쳐진 것 같다고 적었다. Anthropic 의 답은 없고 이슈는 비활성으로 닫혔다."
    touches: []
    decides: [OQ9]
    source_kind: secondary
    checked_at: "2026-12-28"
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-code/issues/53948"
    supports: both
    claim: "2.1.117 부터 링크로 건 skill 폴더가 캐시에 복사되지 않는데 설치는 성공으로 나온다는 사용자 보고다. 비활성으로 닫혔고 고친 판은 적혀 있지 않다."
    touches: []
    decides: [OQ9]
    source_kind: secondary
    checked_at: "2026-12-28"
    certainty: uncertain

repo_claims:
  # ── 의존 칸 ──
  - id: RC1
    path: ".claude-plugin/marketplace.json"
    anchor: "\"source\": \"./plugins/spec-distill\""
    line: 21
    claim: "플러그인은 quality-gates 와 spec-distill 둘이고 모두 상대 경로 소스다. `dependencies` 도 `allowCrossMarketplaceDependenciesOn` 도 없다. `renames` 에 project-init 이 null 로 있다."
    touches: []
    decides: [OQ9]
  - id: RC2
    path: "plugins/spec-distill/.claude-plugin/plugin.json"
    anchor: "\"version\": \"13.29.1\""
    line: 4
    claim: "키는 name · description · version · author 넷뿐이고 `dependencies` 가 없다. plugins/quality-gates/.claude-plugin/plugin.json(판 19.22.3)도 같다."
    touches: []
    decides: [OQ9]
  - id: RC3
    path: "plugins/spec-distill/tests/test_superpowers_presence.sh"
    anchor: "plugin.json 에 dependencies 키가 없다 — 없으면 플러그인 전체가 꺼진다"
    line: 122
    claim: "spec-distill 의 plugin.json 에 `dependencies` 가 생기면 실패하는 테스트가 둘 있다. 다른 하나는 plugins/spec-distill/tests/test_intent_sync_wrap.sh 85줄이다. 둘 다 spec-distill 만 보므로 새 플러그인의 plugin.json 은 걸리지 않는다."
    touches: []
    decides: [OQ9]
  - id: RC10
    path: "docs/superpowers/specs/2026-10-20-dependency-portability-design.md"
    anchor: "Claude Code 의 plugin.json `dependencies` 는 쓰지 않는다"
    line: 169
    claim: "공식 의존 칸을 쓰지 않은 까닭은 의존이 없거나 판이 안 맞으면 플러그인 전체가 꺼져서, superpowers 없이도 인터뷰를 brief 까지 돌린다는 결정(U6)과 부딪히기 때문이다. 뒤의 설계(docs/superpowers/specs/2026-12-08-intent-sync-rethink-design.md 317줄)는 다른 까닭 둘을 적는다: 태그 꼴이 맞지 않고, 다른 마켓플레이스의 플러그인은 허용 목록이 있어야 깔린다. 이 둘은 다른 마켓플레이스의 플러그인을 두고 한 말이다."
    touches: []
    decides: [OQ9]
  - id: RC11
    path: "docs/git-workflow/pr-process.md"
    anchor: "tools/release/merge_pr.py (앵커는 이 문서가 아니라 스크립트에서 확인)"
    claim: "판을 올리는 스크립트 tools/release/merge_pr.py 에 `tag` 라는 낱말이 없고, 로컬 .git 의 태그는 `pre-slim-archive-2026-07-09` 하나다. `<플러그인>--v<판>` 태그가 없으므로 판 범위를 적으면 마켓플레이스의 지금 사본이 깔리고 로드 때만 검사된다. 원격의 태그는 보지 못했다."
    touches: []
    decides: [OQ9]
  # ── 바깥 플러그인 확인 ──
  - id: RC4
    path: "shared/deps/check_deps.py"
    anchor: "return [name for name in names if name != \"python\" and shutil.which(name) is None]"
    line: 36
    claim: "`shutil.which` 로 PATH 에 프로그램이 있는지만 본다. 판도 재지 않고, 플러그인이 깔렸는지도 보지 않는다. 부르는 자리의 `--need` 는 python · git · gh · herdr-app 뿐이다."
    touches: []
    decides: [OQ9]
  - id: RC5
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "skill 목록에 `superpowers:` 로 시작하는 skill 이 하나도 없으면"
    line: 48
    claim: "superpowers 는 모델이 자기 skill 목록을 보고 있는지 가린다. 없으면 리더는 설치를 알리고 멈추고, 컨텍스트 쌓기는 brief 까지 만들고 끝낸다."
    touches: []
    decides: [OQ9]
  - id: RC6
    path: "plugins/spec-distill/skills/intent-sync/SKILL.md"
    anchor: "쓸 수 있는 skill 목록에 `mattpocock-skills:grilling` 이 있는지 본다"
    line: 82
    claim: "mattpocock-skills 도 skill 목록으로 가린다. 없으면 설치 명령을 알리고 멈춘다. 같은 줄에 「확인하는 스크립트는 없다」 고 적혀 있다. 부를 때는 Skill 도구에 완전한 이름을 준다(276줄)."
    touches: []
    decides: [OQ9]
  - id: RC7
    path: "plugins/spec-distill/dependencies.md"
    anchor: "## 부르는 바깥 skill"
    line: 20
    claim: "의존 표에는 superpowers 와 quality-gates 가 「없을 때」 동작과 함께 있고, mattpocock-skills 는 표 밖의 절에 있다. diagram-design 은 이 파일에도 plugins/ 어디에도 없다. 도표를 다루는 로드맵 E3 문서(docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md)에는 기본 도구로 적혀 있다. 이 브랜치 기준이고, 구현 중인 다른 브랜치는 보지 않았다."
    touches: []
    decides: [OQ9, OQ3]
  - id: RC8
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "skill 목록에 `quality-gates:quality-pipeline` 이 없으면"
    line: 21
    claim: "같은 마켓플레이스의 플러그인끼리 기대는 실례다. spec-distill 이 Skill 도구로 `quality-gates:quality-pipeline` 을 이름으로 부르고(207줄), 없으면 「품질 게이트 없이 간다」 를 알리고 건너뛴다. 매니페스트에는 선언하지 않았다."
    touches: []
    decides: [OQ9]
  # ── shared 링크 ──
  - id: RC9
    path: "shared/README.md"
    anchor: "완전 동일 파일은 `shared/`의 정본을 가리키는 **상대 심볼릭 링크**"
    line: 12
    claim: "두 플러그인은 `shared/` 의 정본을 상대 심볼릭 링크로 싣는다. git 으로 받은 마켓플레이스에서는 설치 때 내용으로 바뀌고, 로컬 폴더로 등록하면 제자리에서 읽는다고 적는다. 링크를 못 쓰는 파일만 `copy-of:` 표시가 붙은 사본이다. shared/tests/test_copy_of_contract.sh 가 지킨다. 함께 쓰는 파일이 바뀌면 싣는 플러그인 모두의 판을 올린다(CLAUDE.md)."
    touches: []
    decides: [OQ9, OQ3]
  - id: RC12
    path: "docs/superpowers/specs/2026-08-16-devbrew-weight-reduction-design.md"
    anchor: "**역참조는 문서화된 Claude Code 동작이 아니다.**"
    line: 1184
    claim: "2026-08-17 에 `claude plugin install` 로 재니 플러그인 밖을 가리키는 링크가 실제 파일로 바뀌어 캐시에 들어갔다. 이 설계는 그 동작이 문서에 없다는 것을 남은 위험으로 적었는데, 지금은 공식 문서(host-marketplace.md)에 적혀 있어 이 문장은 낡았다."
    touches: []
    decides: [OQ9]
  # ── Lookout ──
  - id: RC13
    path: "plugins/spec-distill/herdr/lookout/boot.py"
    anchor: "PLUGIN_PREFIX = \"spec-distill@\""
    line: 18
    claim: "Lookout 의 시작 글은 `installed_plugins.json` 의 installPath 를 직접 읽어 가장 새 판 spec-distill 의 scripts/lookout_collect.py 를 찾는다. 찾는 플러그인 이름이 박혀 있어 다른 플러그인의 수집기는 찾지 않는다. dependencies.md 는 이 파일이 Claude Code 문서에 없다고 적지만, 지금 공식 문서 loading.md 는 이 파일과 scope · installPath · version 칸을 설명한다. 파일의 자세한 꼴이 바뀌지 않는다는 약속은 찾지 못했다."
    touches: []
    decides: [OQ9, OQ3]
  - id: RC14
    path: "plugins/spec-distill/scripts/lookout_install.py"
    anchor: "SOURCE = PLUGIN_ROOT / \"herdr\" / NAME"
    line: 40
    claim: "Lookout 화면은 spec-distill 의 herdr/lookout 폴더를 herdr 홈의 mods/lookout 에 통째로 복사해 넣고, 판이 다르면 폴더를 통째로 바꾼다. 다른 플러그인이 그 폴더에 넣은 파일은 판이 바뀔 때 사라진다. 여는 명령은 `/spec-distill:lookout-open` 이고 인자를 받지 않는다."
    touches: []
    decides: [OQ9, OQ3]
  - id: RC15
    path: "plugins/spec-distill/references/conductor-remote.md"
    anchor: "`hc exec --on <서버> claude plugin list --json` 이 내는 spec-distill 항목의 `installPath`"
    line: 28
    claim: "다른 서버에 깔린 플러그인 폴더는 문서화된 `claude plugin list --json` 의 installPath 로 찾는다. 레포에는 설치 폴더를 찾는 길이 둘 있다(이것과 RC13)."
    touches: []
    decides: [OQ9]

unanswered: "① 설치되지 않은 플러그인의 skill 을 Skill 도구로 부를 때의 정확한 오류(문서에 없음, 실행해 보지 않음) ② `dependencies` 칸이 처음 들어간 Claude Code 판(CHANGELOG 의 앞부분만 읽음) ③ 「installed from a local path」 일 때 링크가 빠지는지 제자리에서 읽히는지(문서끼리 어긋남, 최신 판에서 재지 않음) ④ 다른 플러그인의 skill 폴더를 링크로 실었을 때 그 본문의 `${CLAUDE_PLUGIN_ROOT}` 가 어느 플러그인으로 풀리는지(문서에 없음) ⑤ 원격 저장소의 태그와 구현 중인 E3 브랜치의 diagram-design 처리는 보지 않음"
```

덧붙임:
- RC11 의 `path` 는 관련 규칙이 적힌 문서이고, 실제 근거는 `tools/release/merge_pr.py`(낱말 `tag` 0건)와 `.git/packed-refs` 다. 그 문서 자체는 이번에 읽지 않았다. 원장에 옮길 때는 `path` 를 `tools/release/merge_pr.py` 로 바꿔 다시 확인하는 편이 낫다.
- OQ12 에 닿는 근거는 이 주문에서 나오지 않았다.

Sources:
- [Plugin dependencies](https://code.claude.com/docs/en/plugins/dependencies.md)
- [Plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference.md) (받은 주소는 https://code.claude.com/docs/en/plugins-reference.md)
- [Marketplace reference](https://code.claude.com/docs/en/plugins/marketplace-reference.md)
- [Host and maintain a marketplace](https://code.claude.com/docs/en/plugins/host-marketplace.md)
- [Plugin loading reference](https://code.claude.com/docs/en/plugins/loading.md)
- [Install and manage plugins](https://code.claude.com/docs/en/plugins/install.md)
- [Plugin commands reference](https://code.claude.com/docs/en/plugins/cli-reference.md)
- [Troubleshoot plugins](https://code.claude.com/docs/en/plugins/troubleshooting.md)
- [Plugin components](https://code.claude.com/docs/en/plugins/components.md)
- [Skills](https://code.claude.com/docs/en/skills.md)
- [Subagents](https://code.claude.com/docs/en/sub-agents.md)
- [Plugin evals](https://code.claude.com/docs/en/plugin-evals)
- [Claude Code CHANGELOG](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)
- [이슈 41392](https://github.com/anthropics/claude-code/issues/41392)
- [이슈 53948](https://github.com/anthropics/claude-code/issues/53948)

### 조사 14 — orchestrator · R10 · 묶음 8

- 확인 RC47 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#견줄 수 있게 상자마다 `data-object-id` 를 — 그림의 상자마다 mermaid 의 id 를, 연결마다 양 끝을 표시로 단다. 구조 그림에는 그릴 때 따로 달라고 한다
- 확인 RC48 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#diagram-design 이 없거나 그리기가 실패하면 승인을 막지 않는다 — 까닭과 설치하는 법을 알리고 mermaid 로 대신 본다. 권장 도구로 적는다
- 확인 RC49 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#frontmatter — intent-sync · context-build · epic-conductor · lookout-open · roadmap-draft · spec-review 여섯에 disable-model-invocation 이 없다. 다른 플러그인의 skill 이 이름으로 부를 수 있다

## 위험 줄 대기

- 위험 — 실패 양식: 프로젝트마다 한 번뿐이라 다시 열 일이 없고 안 쓰여 지워진다 — RC19
- 위험 — 숨은 가정: devbrew 에서 되면 검증된 것이라고 본다. 조사하고 비교해 정하는 길은 시험되지 않는다 — 조사 7
- 위험 — 실패 양식: 고치는 때와 고칠 사람이 없어 지도가 낡고 함께 틀린 것을 본다 — RC23
- 위험 — 실패 양식: 그림과 목록이 맞는 것을 코드와 맞는 것으로 읽는다 — RC5
- 위험 — 숨은 가정: 로드맵 그림은 전체 지도의 부분집합이다. 상자의 종류가 달라 공통 이름이 없으면 이어지지 않는다 — RC22
- 위험 — 숨은 가정: 많이 조사하면 치우치지 않는다. 후보 · 비교 · 추천이 모두 같은 모델이다 — https://arxiv.org/abs/2503.17181
- 위험 — 실패 양식: 컨텍스트 쌓기와 조사 · 질문 절차가 겹쳐 건너뛴다 — RC16
- 위험 — 실패 양식: 아직 머지되지 않은 Lookout 화면과 E3 의 검사를 기다리느라 첫 판이 끝나지 않는다 — RC6 · RC7
- 위험 — 실패 양식: 바꿀 때마다 묻는 일이 습관적인 승인이 된다 — 조사 7
- 위험 — 실패 양식: 로드맵과 설계 대화에서는 모듈의 파일을 열기 전이라 계약이 실리지 않는다 — 조사 7

## R2

### 지금 이해
위험 열 가지를 찾았다. 앞의 셋은 지도를 어떻게 그리느냐가 아니라 누가 언제 다시 여느냐에 관한 것이다.
조사 7 이 27.28점 하락을 늘 읽는 짧은 글의 근거로 넓혀 쓰지 말라고 했다. 그 연구는 백엔드 생성 과제에 구조 요구를 모두 붙였을 때를 쟀다. S3 의 근거는 공식 문서와 레포 개요 연구로 충분해 S3 은 그대로 둔다.
- 대체됨: 구조 요구를 모두 붙이면 떨어진다는 측정이 steering 을 짧게 둘 근거다 → 그 측정은 늘 읽는 짧은 글을 잰 것이 아니다 (조사 7)
조사 호출 6/60 · 이 라운드 본체 직접 1
밀린 질문 7개 — 로드맵이 지도의 모듈 이름을 쓸지(OQ10) · 모델의 익숙한 선택으로 기우는 것을 막는 방법(OQ7) · 조사 장치를 새로 만들지(OQ5 · OQ9) · Lookout 을 첫 판에 넣을지(OQ3 · OQ9) · 바꿀 때 어디까지 답을 기다릴지(OQ7) · 가져다 쓸 도구(OQ6) · 이름(OQ9)

### 다음 결정
OQ7: 첫 시작 뒤에 지도를 다시 여는 때 · 추천: 로드맵을 잡을 때마다
OQ10: 지도를 고치는 때 · 추천: 구조를 바꾸는 PR에서
OQ11: 첫 시험 프로젝트 · 추천: devbrew 다음 새 프로젝트
OQ7: project-init 을 지운 까닭(피할 것) · 추천: 없음 — 사용자만 아는 사실이다

### 질문
첫 시작이 끝난 뒤에는 지도를 언제 다시 열게 할까
「로드맵을 잡을 때마다 (추천)」 — 어느 모듈을 만들거나 바꿀지 짚는 것으로 시작한다. 로드맵 잡기에 지도를 여는 줄을 더해야 한다
「로드맵과 설계 모두」 — 에픽 설계 때도 연다. 읽을 것이 늘어난다
「보고 싶을 때만」 — 가볍다. 안 쓰게 될 수 있다
지도는 언제 고칠까(진행 상태는 git 에서 계산하는 것을 전제로)
「구조를 바꾸는 PR에서 (추천)」 — 코드와 지도가 같이 움직인다. 충돌하거나 잊을 수 있다
「로드맵이 끝날 때 한 번」 — 도는 동안 지도가 틀려 있다
「지도를 열 때 견주기」 — 열 때마다 비용이 든다
첫 시험은 어떤 프로젝트로 할까
「devbrew 다음 새 프로젝트 (추천)」 — 둘 다 끝나야 첫 판이 끝난다. 늦어진다
「devbrew만」 — 있는 코드의 지도로 좁힌다. 조사하고 정하는 단계가 밀린다
「새 프로젝트 먼저」 — 본래 목적에 가깝다. 코드와 견주는 부분은 나중이다
project-init 을 지운 까닭(여러 개 고르기)
「한 번 쓰면 끝이라서」 · 「문서 틀이 도움이 안 돼서」 · 「알림이 틀리거나 성가셔서」 · 「관리할 것이 늘어서」

### 답
→ S6 · S7 · S8 · S9

## R3

### 지금 이해
S9 「옛날 방식임」 은 의도 맞추기 라운드 1 의 「가장 최근 모델의 개발방식에 맞지 않는거 같네」 와 같은 쪽의 말이다. 무엇이 옛날 방식인지는 사용자가 말하지 않았다. project-init 은 문서 틀을 넣고 브랜치 이름과 커밋을 알리는 훅을 두었다.
짧은 답이라 되묻는다. 그래서 다른 질문을 함께 묶지 않는다.
조사 호출 6/60 · 이 라운드 본체 직접 0
밀린 질문 7개 — R2 와 같다

### 다음 결정
OQ7: 플러그인의 모양(「옛날 방식」 의 뜻 되묻기) · 추천: 목표와 재료만 주기

### 질문
「옛날 방식」 을 문서 틀과 규칙을 미리 깔아 두고 모델이 따르게 하는 것으로 이해했다. 이번 플러그인은 어떤 모양이 맞을까
「목표와 재료만 주기 (추천)」 — 이룰 것 · 끝난 기준 · 목록 · 지도 적는 법만. 프로젝트마다 진행이 조금씩 달라진다
「큰 단계만 정하기」 — 순서만 정한다. 작은 프로젝트도 같은 단계를 거친다
「플러그인 없이 지도만」 — 있는 단계에 더한다. 다른 플러그인으로 만들자는 처음 말과 다르다

### 답
→ S10 · S11

## R4

### 지금 이해
S11 은 질문 창에 답한 직후에 온 말이고, 「그거」 를 project-init 으로 읽었다. project-init 은 근거와 비교 대상에서 뺀다. 이 해석은 사용자에게 알렸다.
S10 에 따라 조사 순서 · 묻는 방식 · 정리 형식을 정하지 않는다. 남은 결정은 자리와 몫에 관한 것이다.
조사 호출 6/60 · 이 라운드 본체 직접 0
밀린 질문 3개 — 모델이 익숙한 기술만 권하는 것을 막는 방법(OQ7) · 바꿀 때 어디까지 답을 기다릴지(OQ7) · 이름과 시작 명령(OQ9)

### 다음 결정
OQ6: 바깥 도구 가운데 새로 가져다 쓸 것 · 추천: 방법만 참고하기
OQ5: 여러 세션에 걸친 조사의 방법과 넘김 · 추천: 모델에 맡기고 목차만
OQ9: Lookout 화면을 첫 판에 넣을지 · 추천: 지도 먼저, 화면은 다음
OQ10: 로드맵이 지도의 모듈 이름을 그대로 쓸지 · 추천: 같은 이름 쓰기

### 질문
바깥 도구 가운데 새로 가져다 쓸 것이 있을까
「방법만 참고하기 (추천)」 — 새 설치가 없다. 지도와 코드를 견주는 일은 만들어야 한다
「가까운 플러그인 먼저 써 보기」 — The Architect 를 예제에 돌려 본다. 시간이 더 든다
여러 세션에 걸친 조사는 무엇으로 할까
「모델에 맡기고 목차만 (추천)」 — 메모의 질이 세션마다 다를 수 있다
「컨텍스트 쌓기 쓰기」 — 근거 확인이 철저하다. 형식과 순서가 정해져 있다
Lookout 화면은 첫 판에 넣을까
「지도 먼저, 화면은 다음 (추천)」 — 그때까지 파일로 연다
「화면까지 한꺼번에」 — 다른 일이 머지될 때까지 끝낼 수 없다
로드맵이 전체 지도의 모듈 이름을 그대로 쓰게 할까(새 플러그인과 spec-distill 사이의 새 약속)
「같은 이름 쓰기 (추천)」 — 적을 것이 하나 늘고 E3 뒤에 spec-distill 을 고쳐야 한다
「에이전트가 읽고 잇기」 — 약속이 없다. 읽을 때마다 다를 수 있다

### 답
→ S12 · S13 · S14 · S15

## R5

### 지금 이해
landscape 를 S12 로 닫았다. OQ3 의 누르는 동작은 화면을 만드는 둘째 판에서 시험하기로 하고 열린 채 둔다. 그림 위를 누르는 방식이 안 되면 Lookout 이 상자를 직접 그리는 방식이 대안이다(RC13).
바꿀 때 어디까지 답을 기다릴지를 다시 묻는다. 의도 맞추기 라운드 1 의 원문은 「세지 않게 다만 바꾸는거 말만해줘 제안이랑」 이고, 답을 받은 뒤에 바꾸는 것은 라운드 2 에서 모델이 추천한 문장을 받은 것이다.
조사 호출 6/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ7: 정한 것을 바꿀 때 어디까지 답을 기다릴지 · 추천: 어려운 것만 기다리기
OQ7: 모델이 익숙한 기술만 권하는 것을 막는 방법 · 추천: 다른 방향 후보 넣기
OQ9: 의도 맞추기와의 순서(명령은 하나인 것을 전제로) · 추천: 이 플러그인부터
OQ9: 플러그인 이름 · 추천: architecture-map

### 질문
정한 것을 바꿔야 할 때 어디까지 답을 기다릴까
「어려운 것만 기다리기 (추천)」 — 나머지는 바꾸고 알린다. 모델이 잘못 가를 수 있다
「모두 답을 받기」 — 자리를 비우면 멈추고 질문이 잦아진다
「말만 하고 바꾸기」 — 어려운 것도 바뀐 뒤에 안다
모델이 익숙한 기술만 권하는 것을 어떻게 막을까
「다른 방향 후보 넣기 (추천)」 — 그 후보도 같은 모델이 고른다
「다른 모델에게도 묻기」 — codex 에 같은 조건으로 묻는다. 없으면 못 한다
「따로 두지 않기」 — 기운 추천을 알아채기 어렵다
새 프로젝트에서 이 플러그인과 의도 맞추기 가운데 무엇을 먼저 할까
「이 플러그인부터 (추천)」 — 의도를 묻는 일이 조금 겹친다
「의도 맞추기부터」 — 겹치지 않는다. 단계가 늘고 spec-distill 이 있어야 한다
플러그인 이름은 무엇으로 할까
「architecture-map (추천)」 · 「blueprint」 · 「project-foundation」

### 답
→ S16 · S17 · S18 · S19 · S20

## R6

### 지금 이해
「다른 이름」 · 「더 범용적으로」 를 architecture-map · blueprint · project-foundation 보다 넓은 말을 바란다는 뜻으로 읽었다.
조사 호출 7/60 · 이 라운드 본체 직접 0
밀린 질문 1개 — 반대편 의견 조사(ST1)의 처분

### 다음 결정
OQ9: 플러그인 이름 · 추천: big-picture

### 질문
더 범용적인 이름으로 어느 것이 맞을까
「big-picture (추천)」 — 전체 그림. 스택을 정하는 일은 바로 떠오르지 않는다
「groundwork」 — 기초 작업. 시작할 때만 쓰는 것처럼 읽힐 수 있다
「common-ground」 — 서로 같이 아는 바탕. 무엇을 하는지 알기 어렵다

### 답
→ S21

## 반대 논거 기록 대기

#### ST1 — 레포에 지도를 두고 계속 고치기 ↔ 필요할 때 코드에서 그려 내기

dispatch 입력
- goal: S1 의 「이게 또다른 제약이 되어선 안되고 나랑 에이전트간에 같을걸 보기 위해서 그리고 기획을 위해서 내가 도움 받기 위해서야」
- 전제: P1 사용자와 에이전트가 같은 것을 보려면 둘이 함께 보는 하나가 레포에 있어야 한다(S1 · S2) · P2 아직 안 만든 구조와 정한 까닭은 코드에서 읽어 낼 수 없다(S3) · P3 구조를 바꾸는 PR 에서 고치면 지도가 쓸 만큼 맞게 유지된다(S7) · P4 로드맵을 잡을 때마다 열면 계속 쓰인다(S6) · P5 지도를 두는 것이 모델을 제약하지 않는다(S1 · S10)
- 제약: S1 – S20
- trigger: landscape 모순(공식 문서의 「코드에서 읽을 수 있는 구조는 적지 말라」, 낡은 문서에 관한 조사)

### 조사 9 — steelman-builder · R6 · 묶음 5

웹 수치는 WebFetch 요약을 거친 값이다. 문서에 인용하려면 원문과 대조해야 한다. `RC` 번호는 상태 파일의 RC1–RC26 과 겹치지 않게 RC27 부터 붙인 임시값이다. 파일은 고치지 않았다.

```yaml
case_for_alternative:
  statement: "레포에는 코드가 말해 주지 못하는 것(정한 것과 까닭, 안 만든 구조, 지키는 경계)만 짧은 글로 둔다. 지금 있는 구조의 그림은 필요할 때 에이전트가 코드와 그 글에서 그리고 기준 커밋을 찍는다."
  strongest: |
    사용자가 원한 것은 「같은 것을 보는 것」이다. 낡은 지도는 둘이 함께 틀린 것을 보게 한다. 그때그때 그린 그림은 기준 커밋이 지금이라, 고치는 것을 잊어서 낡는 일이 없다.
    구조를 바꾸는 PR 이 지도를 고친다는 기대는 약하다. 에이전트가 만든 PR 29,669개 가운데 63.2% 가 코드만 고치고 문서는 고치지 않았고, 구조를 손대는 일에 가장 가까운 리팩터링에서는 77.5% 였다. 낡은 글은 「그 변경에서 고쳐지거나, 아예 안 고쳐진다」.
    이 레포에서도 같은 일이 있었다. 닷새 전 조사에서 틀린 정보로 분류된 주장이 370건(중복 포함)이었고, 첫 문서에는 플러그인 하나가 빠져 있었다.
    그리는 값은 싸다. 코드에서 구조 문서를 만드는 데 레포당 평균 약 3분, 1.19달러였고, 개발자 22명 중 18명이 컴포넌트 그림을 긍정했다. 공식 안내도 「Claude 는 레포를 직접 읽으니 거기 없는 것만 적으라」고 한다. 지킬 파일과 의무가 줄어 「또다른 제약이 되어선 안되고」에도 가장 가깝다.
case_for_current:
  strongest: |
    「나랑 에이전트간에 같을걸 보기 위해서」는 이름과 경계가 세션마다 같아야 이루어진다. 코드에서 매번 뽑으면 그 기준이 흔들린다. 340개 레포로 잰 연구에서 LLM 과 에이전트는 구조가 아니라 코드 수준으로 그리는 어긋남을 되풀이했다. 범용 에이전트(Claude Code)의 그림은 사람 평가에서 정확도 90.9%, 상세 수준 81.8% 가 기준 미달이었다. 구조의 어디를 한 덩어리로 볼지는 코드에 적혀 있지 않은 판단이라, 한 번 합의해 적어 두어야 한다.
    「기획을 위해서 내가 도움 받기 위해서」에는 아직 없는 모듈이 그림에 있어야 한다. 그것은 코드에서 나오지 않는다. 로드맵이 모듈 이름을 그대로 쓰려면(S15) 이름이 사는 자리가 하나 필요하다.
    큰 구조를 적은 글은 생각보다 덜 낡는다. 맥락 파일의 구조 · 아키텍처 절은 다른 절의 절반 속도로 낡았고(100 주장·월당 0.72 대 1.53), 고쳐진 것의 61% 는 코드와 동시에, 곧 같은 커밋에서 고쳐졌다. C4 는 컨테이너 수준 그림을 모든 팀에 권하고, OpenAI 팀도 짧은 AGENTS.md 와 최상위 지도 ARCHITECTURE.md 를 레포에 두고 쓴다.
    공식 문서가 그만두라는 것은 늘 읽히는 CLAUDE.md 에 구조를 적는 일이다. 필요할 때 여는 지도는 그 비용을 매 세션 치르지 않는다.
premise_refutation:
  hits: []
premise_list_challenge: |
  전제 문장과 직접 부딪히는 근거는 없었다. 다만 목록에 결함이 넷 있다.
  1. P3 은 「함께 고치면」이라는 조건문이라 쉽게 참이 된다. 실제로 걸린 전제는 「구조를 바꾸는 PR 이 지도 고치기를 빼먹지 않거나, 빼먹어도 정해진 때에 드러난다」이다. 외부 측정은 앞부분을 약하게 만든다. 그래서 뒷부분을 맡을 자리가 필요하고, 새 장치 없이 이미 정한 「로드맵을 잡을 때 지도를 연다」(S6)에 코드와의 견줌을 붙이면 된다.
  2. P1 은 「함께 보는 하나」와 「그림 파일」을 섞는다. 꼭 하나여야 하는 것은 모듈 이름 · 경계 · 이어짐(mermaid 목록)이다. 그림은 거기서 나온 결과라 다시 그려도 같은 것을 본다.
  3. 빠진 전제: 「전체 지도와 모듈 안쪽 지도는 같은 규칙으로 맞게 유지된다.」 근거는 둘이 다르다고 말한다. 큰 구조는 천천히 바뀌고 안쪽은 자주 바뀐다. C4 도 컨테이너 그림은 모두에게 권하고, 컴포넌트 그림은 값이 있을 때만 그리고 오래 둘 것이면 만들기를 자동화하라고 한다.
  4. 빠진 전제: 「그림과 목록이 맞으면 지도가 맞다.」 E3 방식(S2)의 검사는 그림과 목록만 견준다. 목록이 코드와 다르면 둘이 함께 틀린 채 「맞음」이 된다.
  P5 는 재지 않은 채 남은 전제다. 레포 개요를 늘 읽히면 비용이 평균 20% 넘게 늘었다는 측정은 필요할 때 여는 지도를 잰 것이 아니어서 반증으로 올리지 않았다. 안 만든 구조를 규칙으로 읽으면 제약이 되므로, 지도에서 「지금」과 「앞으로」가 갈려 보여야 P5 가 선다.
  주어진 대안(지도를 두지 않기)은 사용자의 말 「레포에 한개있는거야」, 그리고 S2 · S7 의 선택과 부딪힌다. 호출한 쪽이 견주라고 해서 가장 강하게 세웠고, 추천으로는 올리지 않는다.
recommendation: refined
refined_takes: |
  - 레포에 지도 하나, 원본은 mermaid 구조 목록, 그림은 diagram-design (S2)
  - 구조를 바꾸는 PR 이 고치는 것은 전체 지도다: 모듈 이름, 맡은 일 한 줄, 모듈 사이의 이어짐, 안 만든 모듈, 쓰는 기술 (S7 의 「모듈이나 연결을 바꾼 PR」과 같은 범위)
  - 새 로드맵은 지도를 열어 닿는 모듈을 짚는다(S6). 그때 닿는 모듈만 코드와 한 번 견주고, 다르면 어느 쪽을 고칠지 제안한다. 「지도와 코드의 차이 보기」(의도 맞추기 Q7 의 넷째)가 여기에 자리 잡는다
  - 정한 것과 까닭은 코드와 따로 둔다 (S3)
  - 지도에서 「지금 있는 것」과 「앞으로 만들 것」을 갈라 보인다
refined_drops: |
  - 이미 만든 모듈의 안쪽 그림까지 PR 마다 맞추는 의무. 안쪽 그림도 그리고 남겨 두되(원문 1번 · 3번), 그 모듈을 다룰 로드맵을 잡거나 사용자가 볼 때 코드에서 다시 그리고 기준 커밋을 보인다. 아직 안 만든 모듈의 안쪽은 정한 것이라 전체 지도처럼 손으로 고친다
  - 「PR 에서 고치기로 했으니 지도는 맞다」는 가정
  - 그림과 목록이 맞다는 표시를 코드와 맞다는 뜻으로 쓰는 것
  - 파일 배치처럼 코드를 읽으면 바로 나오는 세부를 지도에 적는 것
  - 안쪽 그림에 관한 첫 줄은 사용자가 답한 적 없는 경계라, 확정하기 전에 한 번 물어야 한다
evidence:
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: both
    claim: "「What you can stop doing」 표에 「Describe your architecture and file layout in CLAUDE.md」가 있고, 이유는 「Claude reads the repo itself. Only write down what isn't in there.」다. 같은 문서는 CLAUDE.md 에 남길 것으로 「Decisions that aren't in the repo」를 든다. 대상은 매 세션 실리는 CLAUDE.md 이고, 필요할 때 여는 파일을 두지 말라는 말은 아니다."
    touches: [P2]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2611.29916"
    supports: current
    claim: "맥락 파일의 경로 주장 44,732개 중 2.6% 가 낡았다. 구조 · 아키텍처 절은 100 주장·월당 0.72 로 다른 절(1.53)의 절반 속도였다. 낡은 1,151개 중 61%(706개)가 고쳐졌고, 고친 것의 61% 는 코드와 동시에, 사실상 같은 커밋에서 고쳐졌다. 관찰 기간은 파일당 중앙값 67일이고, 잰 것은 경로 주장이지 그림이 아니다."
    touches: [P3]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2611.29916"
    supports: alternative
    claim: "낡은 주장의 39%(445개)는 끝까지 남았고, 저자들은 「a stale claim is usually fixed with the change or not at all」이라 했다. 의존 규칙 184개 중 33개(18%)는 적은 날 이미 깨져 있었고, 지금이 아니라 바라는 구조를 적은 경우가 많았다. 목표 · 지금의 예외 · 바뀌는 방향을 함께 적으라고 제안한다."
    touches: [P3, P5]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2610.27381v1"
    supports: alternative
    claim: "AI 가 만든 PR 29,669개 중 63.2% 가 문서를 고치지 않고 코드를 바꿨다. 리팩터링은 77.5%, Claude Code 는 48.1% 였다. 「같은 PR 에서 문서가 안 바뀜」을 잰 대리 지표이고, 고칠 필요가 있었는지는 보지 않았다. 자료는 2025년 8월까지이고 사람 PR 과의 비교는 없다."
    touches: [P3]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2603.21178v1"
    supports: current
    claim: "340개 레포의 코드에서 아키텍처 그림을 뽑게 한 연구(ICSA 2026)다. 모델들은 구조가 아니라 코드 수준으로 그리는 어긋남을 일관되게 보였다. 사람 평가에서 Claude Code 의 그림은 정확도 90.9%, 상세 수준 81.8% 가 기준 미달이었고, 가장 나은 전용 에이전트도 정확도 40.9% 가 미달이었다. 사람 평가는 표본 22개이고 다른 접근에 쓴 모델은 Claude 3.5 Sonnet 세대다. 지금 모델의 값은 아니다."
    touches: [P1]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2604.08293"
    supports: alternative
    claim: "코드에서 구조 문서를 만드는 CIAO(GPT-5)는 레포당 평균 1.19달러, 약 3분이 들었다. 개발자 22명 중 18명이 컴포넌트 그림을 긍정했고, 저자들은 부정확함이 부분적이라고 했다. 다만 가장 많이 나온 한계가 그림 오류(32회)였다. 실측이 아니라 인식 조사다."
    touches: [P1]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html"
    supports: both
    claim: "레포에 짧은 ARCHITECTURE 파일을 두되 자주 바뀌지 않을 것만 적으라고 한다. 「Don't try to keep it synchronized with code」라며 한 해에 두어 번 다시 보라고 한다. 중요한 경계는 「없음」으로 나타나 코드에서 읽어 내기 어려우니 글로 적으라고 한다."
    touches: [P2, P3]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://c4model.com/diagrams/component"
    supports: both
    claim: "컴포넌트 그림은 값이 있다고 느낄 때만 만들라고 하고, 오래 둘 문서라면 만들기를 자동화하는 것을 생각해 보라고 한다."
    touches: [P3]
    decides: [OQ3, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://c4model.com/diagrams/container"
    supports: current
    claim: "컨테이너 그림(큰 덩어리와 그 사이의 이어짐)은 모든 소프트웨어 팀에 권한다."
    touches: [P1]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://openai.com/index/harness-engineering/"
    supports: current
    claim: "OpenAI 팀은 약 100줄짜리 AGENTS.md 가 더 깊은 자료를 가리키게 하고, ARCHITECTURE.md 를 영역과 계층의 최상위 지도로 레포에 둔다. 「What Codex can't see doesn't exist」라고 한다. 낡은 문서는 되풀이해 도는 에이전트가 찾아 고치는 PR 을 연다. 고치는 일을 변경 PR 에만 맡기지 않은 사례다."
    touches: [P1, P3]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://www.oreilly.com/radar/when-ai-writes-the-code-specifications-need-an-exit-strategy/"
    supports: alternative
    claim: "명세를 소프트웨어의 영구한 글 사본으로 두는 것이 실수라고 한다. 아키텍처는 모듈 구조 · 의존 규칙 · 아키텍처 테스트로 옮기라고 한다. 다만 비싼 조사를 되풀이하게 될 결정의 기록과 에이전트가 짐작할 수 없는 맥락은 남기라고 한다. 의견 글이다."
    touches: [P2]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2610.38244"
    supports: both
    claim: "에이전트는 레포의 선례가 자기 기본값과 부딪히면 360번 중 359번 선례를 따랐다. 새 의도가 있는 코드와 부딪힐 때는 우선순위를 글로 적은 쪽이 59/60, 예시 코드만 둔 쪽이 38/60 이었다. 저자들은 선택만이 아니라 까닭과 우선순위도 기록하라고 한다. 어느 쪽을 고르든 정한 것과 까닭은 글로 남겨야 한다는 근거다."
    touches: [P2]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2602.11988v3"
    supports: alternative
    claim: "맥락 파일의 레포 개요는 도움이 되지 않았고, 맥락 파일은 비용을 평균 20% 넘게 늘렸다. 파이썬 과제의 해결률만 쟀다. 필요할 때 여는 지도나, 사람이 기획하며 얻는 도움은 재지 않았다."
    touches: [P5]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2608.20195"
    supports: alternative
    claim: "에이전트 세션 557개에서 문서를 다룬 일 3,033건 중 아키텍처 · 결정 문서는 4.0%(120건)였다. 이런 문서는 시키지 않으면 거의 열리지 않는다고 읽힌다(뒤 문장은 추론). 로드맵 잡기처럼 여는 때를 정해 두는 S6 이 필요한 까닭이다."
    touches: [P4]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2503.08628v1"
    supports: both
    claim: "아키텍처를 설명하는 현장을 조사한 연구다. 참가자들은 그림이 관계를 보이는 데 글보다 낫다고 했고, 문서는 손으로 고쳐야 해서 빨리 낡는다고 했다. 설명하면서 그 자리에서 그림을 그리기도 하고, 가장 흔한 질문은 왜 그렇게 정했느냐였다."
    touches: [P2]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
repo_claims:
  - id: RC27
    path: "docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.md"
    anchor: "첫 문서에 플러그인 하나가 빠져 있고"
    line: 195
    claim: "닷새 전 이 레포의 조사에서 글이 실제와 어긋난 일이 많이 나왔다. 다음 줄(196)은 주장 967건(중복 포함) 가운데 틀린 정보가 370건이라고 적는다. 플러그인 목록이라는 가장 큰 구조도 낡아 있었다. 함께 고치기를 기대하는 것만으로는 부족하다는 이 레포의 사례다(뒤 문장은 추론)."
    touches: [P3]
    decides: [OQ7]
  - id: RC28
    path: "docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.md"
    anchor: "다시 낡지 않게 하는 새 검사나 훅은 만들지 않고 정비만 한다"
    line: 242
    claim: "사용자는 그 정비에서 낡음을 막는 새 검사나 훅을 만들지 않기로 했다. 그 로드맵에 대한 결정이지만, 지도의 낡음도 새 장치보다 이미 여는 때에 견주는 쪽이 이 선택과 맞는다(뒤 문장은 추론)."
    touches: [P3]
    decides: [OQ7]
  - id: RC29
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md"
    anchor: "문서에 구조 목록을 mermaid로 적고 diagram-design이 그것을 보고 그린다"
    line: 526
    claim: "E3 방식은 구조 목록이 원본이고 그림은 그것을 보고 그린 결과다. 이 문답에는 목록을 코드와 견주는 일이 나오지 않는다."
    touches: [P1, P3]
    decides: [OQ7]
  - id: RC30
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md"
    anchor: "옛 그림에 지문만 다시 찍어도 「맞음」 이 나온다"
    line: 556
    claim: "E3 설계에서도 「맞음」이 실제보다 큰 보증으로 읽히는 문제가 나왔고, 사용자는 그림 내용까지 목록과 견주게 골랐다. 전체 지도에서는 같은 문제가 목록과 코드 사이에서 한 번 더 생긴다(뒤 문장은 추론)."
    touches: [P3]
    decides: [OQ3, OQ7]
  - id: RC31
    path: "docs/superpowers/intent/2026-12-27-project-foundation-intent.md"
    anchor: "(4) 지도와 코드의 차이 보기 — 달라진 곳을 보이고 어느 쪽을 고칠지 제안"
    line: 70
    claim: "목록과 코드를 견주는 일은 사용자가 이미 추천을 받아들인 요소다. 다듬은 안은 새 요소를 더하지 않고, 그 일을 하는 때를 로드맵 잡기로 정한다."
    touches: [P3, P4]
    decides: [OQ7, OQ9]
  - id: RC32
    path: "docs/superpowers/intent/2026-12-27-project-foundation-intent.md"
    anchor: "레포에 한개있는거야 너 도표는 각로드맵은 너 도표 내부 집합이겠지"
    line: 62
    claim: "사용자가 직접 한 말로, 전체 지도는 레포에 하나 있는 것이다. 지도를 레포에 두지 않는 대안과 부딪힌다."
    touches: [P1]
    decides: [OQ7]
  - id: RC33
    path: "docs/superpowers/specs/2026-09-20-remove-agent-transparency-design.md"
    anchor: "안 쓴다 · 무게 감축"
    line: 347
    claim: "이 레포에서 플러그인 agent-transparency 가 쓰이지 않아 지워진 앞선 예다. 되풀이되는 일에 묶지 않은 지도도 같은 길을 갈 수 있다(뒤 문장은 추론)."
    touches: [P4]
    decides: [OQ7, OQ9]
```

**확인하지 못한 것**
- 손으로 고치는 지도와 그때그때 그린 그림을 오랜 기간 나란히 잰 연구는 찾지 못했다. 추천은 양쪽을 따로 잰 자료를 이은 판단이다.
- 최신 모델로 코드에서 구조 그림을 뽑았을 때의 정확도는 모른다. devbrew 첫 시험(S8)에서 같은 모듈의 안쪽 그림을 두 세션이 따로 그리게 해 견주면, 안쪽 그림을 다시 그리는 방식이 쓸 만한지 바로 알 수 있다.
- E3 설계문서 원문은 읽지 못했다. E3 에 관한 주장은 `E3.said.md` 의 문답과 상태 파일의 기록에 기댄다.

게이트-전 확인
- 부착 주장 15개를 전제와 대조했다. 전제와 충돌한다는 주장(hits)은 0개다
- 재검토 사유 없음 — 확인된 전제 충돌 0건
- 원문에서 확인한 것: AI PR 의 63.2% · 리팩터링 77.5% · Claude Code 48.1%(arXiv 2610.27381) / 「a stale claim is usually fixed with the change or not at all」 · 낡은 1,151개 가운데 445개가 남음(2611.29916) / Claude Code 그림의 정확도 90.9% · 상세 수준 81.8% 미달, 표본 22(2603.21178) / 평균 1.19달러 · 3분(2604.08293) / 「Don’t try to keep it synchronized with code」(matklad) / 컴포넌트 그림은 값이 있을 때만, 컨테이너 그림은 모든 팀(c4model.com) / 아키텍처 · 결정 문서 120건 4.0%(2608.20195)
- 확인 RC27 — 확인 — docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.md#첫 문서에 플러그인 하나가 빠져 있고 — 틀린 정보 370건(중복 포함)도 다음 줄에 있다
- 확인 RC28 — 확인 — docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.md#다시 낡지 않게 하는 새 검사나 훅은 만들지 않고 정비만 한다 — 그 정비에 대한 결정이다
- 확인 RC29 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#문서에 구조 목록을 mermaid로 적고 diagram-design이 그것을 보고 그린다 — 목록을 코드와 견주는 말은 없다
- 확인 RC30 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#옛 그림에 지문만 다시 찍어도 「맞음」 이 나온다 — 그림과 목록 사이의 문제다
- 확인 RC31 — 확인 — docs/superpowers/intent/2026-12-27-project-foundation-intent.md#(4) 지도와 코드의 차이 보기 — 이미 받은 요소다
- 확인 RC32 — 확인 — docs/superpowers/intent/2026-12-27-project-foundation-intent.md#레포에 한개있는거야 — 사용자가 직접 한 말이다
- 확인 RC33 — 확인 — docs/superpowers/specs/2026-09-20-remove-agent-transparency-design.md#안 쓴다 · 무게 감축 — RC19 와 같은 자리다

builder 출력: `### 조사 9`

## R7

### 지금 이해
ST1 의 추천은 보완이다. 두 추천이 갈리지 않는다. 전체 지도와 모듈 안쪽 그림은 낡는 속도가 다르다는 것이 새로 나왔다.
조사 호출 7/60 · 이 라운드 본체 직접 0
밀린 질문 2개 — 남은 위험의 처분 · 플러그인 이름(답을 기다린다)

### 다음 결정
OQ7: 지도를 레포에 두고 계속 고치는 방향(ST1) · 추천: 보완

### 질문
지도를 레포에 두고 계속 고치는 방향을 어떻게 할까
「보완 (추천)」 — 전체 지도만 PR 에서 고치고 만든 모듈의 안쪽 그림은 다룰 때 코드에서 다시 그린다. 안쪽 그림이 평소에 조금 낡아 있을 수 있다
「유지」 — 안쪽 그림까지 PR 에서 고친다. 잊기 쉽다
「전환」 — 지도를 두지 않고 그때마다 그린다. 이름과 경계가 달라질 수 있다
「보류」 — devbrew 에 써 본 뒤 정한다

### 답
→ S22 (ST1 사용자 선택: 보완)

## R8

### 지금 이해
ST1 을 보완으로 닫았다. 버리는 것은 이미 만든 모듈의 안쪽 그림까지 PR 마다 맞추는 의무다.
위험 열 가지 가운데 아홉은 받은 답으로 처분이 섰다: 1→S6 · 2→S8 · 3→S7 · S22 · 4→S22 · 5→S15 · 6→S17 · 7→S13 · S18 · 8→S14 · 9→S16. 열째(설계 대화에서 모듈의 계약이 실리지 않음)를 이번에 묻는다.
의도 맞추기 Q7 의 네 요소 가운데 지도에서 짚어 이야기하기는 S5, 지도와 코드의 차이 보기는 S22 로 다시 확인됐다. 남은 둘은 근거가 모델 짐작이라 다시 묻고, 조사에서 나온 둘을 더해 묻는다.
조사 호출 7/60 · 이 라운드 본체 직접 0
밀린 질문 1개 — 플러그인 이름(답을 기다린다)

### 다음 결정
OQ7: 기획을 돕는 요소 · 추천: 후보를 그림으로 나란히 · 만들어 보고 정하기 · 아직 안 정한 곳 표시
OQ4: 모듈의 계약을 읽는 때 · 추천: 로드맵과 설계에서도
OQ9 · OQ3 · OQ12: 설계로 넘길 질문의 확인 · 추천: 이대로 가기

### 질문
기획을 돕는 요소 가운데 넣고 싶은 것(여러 개 고르기)
「후보를 그림으로 나란히 (추천)」 — 버려질 그림도 그린다
「만들어 보고 정하기 (추천)」 — 시간이 더 든다
「아직 안 정한 곳 표시 (추천)」 — 지도의 표시가 하나 는다
「바꾸면 닿는 곳 보기」 — 지도의 연결이 틀리면 이것도 틀린다
모듈의 계약은 언제 읽히게 할까
「로드맵과 설계에서도 (추천)」 — spec-distill 의 두 단계에 여는 줄을 더한다
「파일을 다룰 때만」 — 구현에서야 부딪힌 것을 안다
이대로 정리 문서를 쓰는 단계로 가도 될까
「이대로 가기 (추천)」 — 마지막 점검 뒤 하나로 만들지 나눌지 묻고 문서를 쓴다
「더 다룰 것이 있음」 — 그것부터 다룬다

### 답
→ S23 · S24 · S25

## R9

### 지금 이해
- 확인 RC38 — 확인 — plugins/spec-distill/herdr/lookout/main.js#class Lookout — 조사 11 과 12 의 상자 표를 파일 묶음으로 바꿔 견줬다(파일 26개, 짝 325개). 같은 상자인지 다른 상자인지가 318개 짝에서 같다. 한쪽이라도 같은 상자로 본 짝 50개 가운데 43개는 둘 다 같은 상자로 봤다. 파일 묶음이 똑같은 상자는 9개 중 5개, 이름까지 같은 상자는 3개다. 갈린 것은 schedule.js 의 자리와 lookout_github.py 를 로드맵과 묶을지 세션과 묶을지 둘이다. 한계: 같은 모델 · 같은 주문 · 상자 9개 상한 · 모듈 하나이고 그림이 아니라 표를 견줬다
- 확인 RC39 — 확인 — plugins/spec-distill/herdr/lookout/main.js#this.route = { view: route.view, pick: route.pick ?? null } — 화면의 길은 화면 이름과 고른 것 두 칸이다. 바깥 명령은 화면 이름만 받는다
- 확인 RC40 — 확인 — plugins/spec-distill/scripts/lookout_collect.py#def blank_repo — 레포 칸에 모듈이나 도표를 담는 자리가 없다. 출력 꼴 번호(SCHEMA = 2)는 store.js 의 KNOWN_SCHEMA 와 짝이다
- 확인 RC41 — 확인 — plugins/spec-distill/scripts/lookout_epics.py#import control_plane as cp — 로드맵을 읽는 몫이 spec-distill 의 모듈 일곱을 직접 import 한다. Lookout 을 spec-distill 밖으로 옮기려면 이것들이 따라와야 한다
- 확인 RC42 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#quality-gates:quality-pipeline — 같은 마켓플레이스의 다른 플러그인을 이름으로 부르고, 없으면 알리고 건너뛴다. 매니페스트에는 선언하지 않았다
- 확인 RC43 — 확인 — docs/superpowers/specs/2026-10-20-dependency-portability-design.md#Claude Code 의 plugin.json `dependencies` 는 쓰지 않는다 — 의존이 없으면 플러그인 전체가 꺼지기 때문이라고 까닭을 적었다. 이 줄은 superpowers 를 두고 한 결정이다
- 확인 RC44 — 확인 — plugins/spec-distill/tests/test_superpowers_presence.sh#no-dependencies — spec-distill 의 매니페스트에 의존 칸이 생기면 실패한다. 새 플러그인은 걸리지 않는다
- 확인 RC45 — 확인 — shared/README.md#상대 심볼릭 링크 — 플러그인끼리 같은 파일을 쓰는 길은 shared/ 의 정본을 링크로 싣는 것이다
- 확인 RC46 — 확인 — plugins/spec-distill/dependencies.md#부르는 바깥 skill — diagram-design 은 이 브랜치의 plugins/ 어디에도 없다(낱말 검색 0건)
- 웹 확인(2026-12-28, 1차) — code.claude.com/docs/en/plugins/install.md — 설치할 때 선언한 의존도 함께 깔고 켠다. 켤 때 의존이 깔려 있지 않으면 켜기가 실패한다
- 웹 확인(2026-12-28, 1차) — code.claude.com/docs/en/plugins/troubleshooting.md — 의존이 없거나 꺼져 있거나 판이 안 맞으면 플러그인에 오류가 붙는다
- 웹 확인(2026-12-28, 1차) — code.claude.com/docs/en/plugins/host-marketplace.md — 같은 마켓플레이스 안의 링크는 설치 때 내용으로 복사된다. 로컬 경로로 설치하면 플러그인 밖을 가리키는 링크를 건너뛴다고 같은 절이 적는다

조사 호출 10/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ13: 새 플러그인이 spec-distill 없이도 돌게 할지 · 추천: 없어도 돌게 하기
OQ12: 안쪽 그림을 다시 그릴 때 앞 그림의 이름을 이어 쓸지 · 추천: 이어 쓰기

### 질문
Q1 새 플러그인을 spec-distill 없이도 쓸 수 있게 할까요?
「없어도 돌게 하기 (추천)」 — 지도와 처음 결정은 혼자서도 된다. spec-distill 이 있으면 이어 부르고 없으면 알린다. 둘을 따로 깔아야 한다
「늘 함께 깔리게 하기」 — 새 플러그인을 깔면 spec-distill 도 자동으로 깔리고 켜진다. spec-distill 이 없거나 꺼지면 새 플러그인도 켜지지 않는다
Q2 모듈 안쪽 그림을 다시 그릴 때 앞 그림의 이름을 이어 쓸까요?
「이어 쓰기 (추천)」 — 앞 그림을 먼저 보고 같은 부분은 같은 이름으로 부른다. 코드가 달라진 부분만 새로 짓는다. 앞 그림이 잘못 나눈 것도 따라갈 수 있다
「매번 새로 그리기」 — 코드만 보고 그린다. 앞 그림에 끌려가지 않지만 이름이 그릴 때마다 바뀔 수 있다

### 답
→ S26 · S27

## R10

### 지금 이해
[spec-distill] 포화 판정 2/5: 아직 — 빈 곳 5개, 다음: E3 설계에서 그림의 상자를 무엇으로 알아보는지 · 조사 호출 10/60
- 빈 곳 다섯 가운데 둘(E3 의 상자 표시 · skill 부르기 설정)은 조사 14 로 확인했다
- 의존 설치 시험은 S26 으로 선언하지 않기로 해 필요가 없어졌다. 이름 이어받기는 S27 로 정했다
- 남은 것은 herdr 창에서 눌러 보기(앞 판정의 빈 곳과 같다)와 글로 된 모듈을 한 번 더 견주기다
- 판정자의 표시와 조사 기록이 다른 곳: 조사 1 · 3 · 8 · 11 에서 판정자가 바뀐 결정을 더 많이 셌다. 조사 13 이 연 것을 판정자는 diagram-design 의존으로, 기록은 OQ13 으로 적었다
조사 호출 10/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ3: 눌러 보는 시험을 지금 할지 화면을 만들 때 할지 · 추천: 여기서 마치기

### 질문
마지막 점검에서 herdr 창에서 모듈을 눌러 보는 시험이 두 번째로 남았다. 어떻게 할까요?
「여기서 마치기 (추천)」 — 누르는 방식은 화면을 만드는 다음 판에서 시험한다. 첫 판의 지도와 결정 과정은 영향을 받지 않는다
「지금 herdr에서 시험하기」 — 시험용 mod 를 herdr 에 잠깐 넣고 두 방식을 눌러 본 뒤 지운다. herdr 창에 시험 화면이 뜬다
(「컨텍스트 쌓기 종료」 는 floor 가 모두 닫혀 「여기서 마치기」 와 할 일이 같아 선택지에서 뺐다)

### 답
→ S28

## R11

### 지금 이해
분해 판단의 신호 셋이다.
- 따로 승인할 수 있는 덩어리 3 — 새 플러그인(S2 · S3 · S4 · S10 · S13 · S16 · S17 · S22 · S23 · S26 · S27), spec-distill 과 잇기(S6 · S15 · S24), Lookout 화면(S5 · S7 의 진행 표시 · S14 · OQ3)
- 파일 영역 3 — 새 플러그인 폴더(새로 만듦), plugins/spec-distill 의 skill 과 references(RC42 · RC49), plugins/spec-distill 의 herdr/lookout 과 scripts/lookout_*(RC34-RC41)
- 원문 갈래 6 — S1 의 번호 항목 여섯(지도 · 도표 · herdr 화면 · steering · 정할 것 목록 · 결정하는 과정)
조사 호출 10/60 · 이 라운드 본체 직접 0

### 다음 결정
이 일을 spec 하나로 할지 나눌지 · 추천: 나누기

### 질문
이 일을 설계 하나로 만들까요, 나눠 만들까요?
「나눠 만들기 (추천)」 — 새 플러그인을 먼저 설계하고 만든다. 잇기와 화면은 E3 가 머지된 뒤 따로 한다. 로드맵을 하나 만들어 관리한다
「설계 하나로 만들기」 — 셋을 한 설계문서에 담는다. 로드맵이 간단하지만 E3 를 기다리는 부분 때문에 설계 전체가 늦어질 수 있다

### 답
→ S29

## R12

### 지금 이해
독립 리뷰 1라운드가 짚었다. S29 로 나눠 만들면서 지도를 다시 여는 일(S6 · S22 · S24)이 E3 뒤로 가서, 첫 판에는 지도를 다시 열 계기가 없다.
조사 호출 10/60 · 이 라운드 본체 직접 0

### 다음 결정
첫 판의 새 플러그인이 지도를 펴고 바꿀 모듈을 짚고 코드와 견주고 계약을 여는 일을 직접 하게 할지 · 추천: 첫 판에 넣기

### 질문
첫 판의 새 플러그인이 「지도를 펴고, 바꿀 모듈을 짚고, 코드와 견주고, 그 모듈의 계약을 여는 일」을 직접 할 수 있게 넣을까요?
「첫 판에 넣기 (추천)」 — 새 플러그인만으로도 로드맵을 잡기 전에 지도를 펴고 바꿀 모듈을 코드와 견줄 수 있다. E3 뒤에는 로드맵 잡기가 그것을 부른다. 첫 판에서 만들 것이 하나 늘어난다
「사용자가 직접 열기」 — 첫 판에서는 사용자가 지도를 직접 연다. 지도가 낡거나 안 쓰이게 되는 네 위험이 첫 판에 남는다고 적는다
「나중에 정한다」 — 지금 정하지 않는다

### 답
→ S30

## R13

### 지금 이해
독립 리뷰 3라운드가 짚었다. 구조를 바꾼 PR 이 지도도 고친다고 정했지만(S7), PR 을 만드는 에이전트가 그 규칙을 알 자리가 정한 것 어디에도 없다.
조사 호출 10/60 · 이 라운드 본체 직접 0

### 다음 결정
늘 읽는 글에 그 규칙 한 줄을 둘지 · 추천: 한 줄 두기

### 질문
늘 읽는 글에 「모듈이나 연결을 바꾸면 같은 PR에서 지도를 고친다」 한 줄을 둘까요?
「한 줄 두기 (추천)」 — 지도가 있는 자리를 적은 곳 옆에 이 한 줄을 둔다. 막는 장치나 알림은 더하지 않는다
「두지 않기」 — PR에서 빠지는 것을 받아들이고 로드맵 때의 견줌에만 기댄다. 로드맵을 거치지 않는 PR이 구조를 바꾸면 그때까지 지도가 틀린 채로 남는다
「나중에 정한다」 — 지금 정하지 않는다

### 답
→ S31

## audit §2 대기 줄

- 포화 판정 1: 아직 — 빈 곳 4개
- 포화 판정 2: 아직 — 빈 곳 5개
- 포화 판정 2: 사용자 판단 포화(@S28) — 반복 빈 곳

## 분해안

| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 새 플러그인 | 묶음 | 아키텍처와 기술 스택을 조사하고 비교해 정하고, 그 결과를 지도 하나로 남겨 사용자와 에이전트가 같이 보게 한다 | 한다 코드가 있으면 탐색해 전체 지도와 모듈 안쪽 그림을 그린다 · 새 프로젝트면 조사하고 후보를 비교해 정한다 · 늘 읽는 글과 모듈의 계약을 둔다 · 불러서 지도를 펴고 코드와 견주고 계약을 연다 · 의도 맞추기나 로드맵으로 넘어간다(spec-distill 이 있으면 부르고 없으면 알린다) · devbrew 와 빈 프로젝트에서 시험한다 / 안 한다 spec-distill 과 Lookout 을 고치기 | 없음 | feature/project-start-plugin | .claude-plugin/marketplace.json, README.md, shared/tests/test_switch_tables.sh, shared/tests/test_check_deps.sh, shared/entry/check_invocation_surface.py | C1, C2, C3, C4, C5, C6, D2, D3, D4, D7, D8, D9, D10, D11, D12, D14, D15, D16, D17, D18, D19, D20, D21, D22, D23, D24, D25, D26, OQ1, OQ2, OQ4, OQ5, OQ6, OQ7, OQ9, OQ10, OQ11, OQ12, OQ13, OQ14, OQ15, RC5, RC14, RC15, RC16, RC19, RC22, RC23, RC25, RC38, RC42, RC43, RC47, RC48, RC49, ST1, «repo», «diagram-design», «likec4», «wayfinder», «the-architect», «cc-best», «cc-memory», «cc-plugin-deps», «drift-study», «pr-docs-study», «diagram-study», «c4», K1, K3, K4, K5, K6, K7, K8, K9, K10, K11, K12, S1, S2, S3, S4, S7, S8, S9, S10, S11, S12, S13, S14, S16, S17, S18, S19, S20, S21, S22, S23, S24, S25, S26, S27, S28, S29, S30, S31 | artifact-dashboard 로드맵의 E3 설계가 정한 mermaid 목록과 그림을 견주는 방식(그 구현을 기다리지 않는다) | 지도의 자리와 mermaid 목록의 형식 · 모듈 이름 · 모듈 이름표가 붙은 그림 파일 · 지도를 펴고 견주고 계약을 여는 부르는 이름 |
| E2 | spec-distill 과 잇기 | 묶음 | 로드맵과 설계가 전체 지도에서 시작하고 같은 모듈 이름을 쓰게 한다 | 한다 로드맵 잡기가 새 플러그인을 불러 지도를 펴고 바꿀 모듈을 짚고 코드와 견준다 · 에픽마다 닿는 모듈을 지도의 이름으로 적는다 · 로드맵과 설계가 짚은 모듈의 계약을 연다 / 안 한다 막힘 — artifact-dashboard 로드맵의 E3 머지가 나올 때까지 시작하지 않는다 · 지도의 형식 바꾸기 · Lookout 화면 | E1 | feature/project-map-in-roadmap | 없음 | C1, C2, C3, D6, D13, D17, D19, D20, D22, D23, OQ9, OQ10, RC19, RC22, RC23, RC42, RC49, «repo», K2, K4, K5, K10, S1, S6, S15, S22, S24, S26, S29, S30 | E1 의 지도 형식 · 모듈 이름 · 부르는 이름 · artifact-dashboard 로드맵의 E3 가 머지한 로드맵 도표 | 에픽과 모듈을 잇는 이름 칸 |
| E4 | Lookout 화면 | 묶음 | 지도를 herdr 의 Lookout 에서 늘 보고 모듈을 눌러 들어가게 한다 | 한다 전체 지도 화면과 모듈 안쪽 그림 화면을 더한다 · 모듈을 눌러 들어가고 가리키는 글을 복사한다 · git 에서 계산한 진행 상태를 모듈 위에 보인다 / 안 한다 막힘 — artifact-dashboard 로드맵의 E3 머지가 나올 때까지 시작하지 않는다 · 화면에서 세션에 글을 직접 보내기 · 그림을 새로 그리기 | E1, E2 | feature/lookout-project-map | 없음 | C1, C3, D5, D7, D12, D22, OQ3, OQ8, OQ9, RC3, RC34, RC35, RC36, RC37, RC39, RC40, RC41, RC47, «repo», «likec4», K8, S1, S5, S7, S14, S28, S29 | E1 의 지도 목록과 이름표가 붙은 그림 파일 · E2 의 에픽과 모듈을 잇는 이름 칸 · artifact-dashboard 로드맵의 E3 가 머지한 그림을 화면에 싣는 길 | 없음 |

고친 횟수: 0
승인: 「승인 (추천)」

번호 E3 은 비웠다. 결과물에서 「E3」 은 artifact-dashboard 로드맵의 도표 작업을 가리킨다.

경로 예약의 근거:
- E1 · .claude-plugin/marketplace.json · `plugins` 목록에 새 플러그인을 더한다
- E1 · README.md · 플러그인 표(33행 부근)에 한 줄을 더한다
- E1 · shared/tests/test_switch_tables.sh · 「A. tables_readable」 절의 `len(plugins) == 2` — 진입 검사를 둔 플러그인 수(RC25)
- E1 · shared/tests/test_check_deps.sh · 10행 `PLUGINS` 와 36행 부근의 의존 목록
- E1 · shared/entry/check_invocation_surface.py · 28행 부근의 진입 skill 목록
- E1 · 새 플러그인 폴더는 이름이 정해지지 않아(OQ9) 예약에 적지 못했다. 이름이 정해지면 더한다
- E2 · E4 · 막힌 에픽이라 고칠 자리를 열지 않았다

## 생성 기록

- docs/superpowers/roadmaps/2026-12-28-project-foundation-brief/E1.md
- docs/superpowers/roadmaps/2026-12-28-project-foundation-brief/E2.md
- docs/superpowers/roadmaps/2026-12-28-project-foundation-brief/E4.md
- docs/superpowers/roadmaps/2026-12-28-project-foundation-brief/roadmap.md
