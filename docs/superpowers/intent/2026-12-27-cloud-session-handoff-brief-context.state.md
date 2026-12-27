---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-27-cloud-session-handoff-intent.md
session_id: 952f0a82-f1a8-4447-8441-95fb8e62e6fd
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "@S1 — 테스트 부하가 첫 이유(의도 기록 라운드 2 의 받은 답) · @S11", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "@S4 · @S5 — GitHub 러너는 지금 고려하지 않는다", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "@S11 — 구현까지 맡기는 방향을 테스트만으로 바꿨다", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "@S6 · @S7 — 맥 전용 확인은 빠진 것만 맥에서, 세션은 모두 새로", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "@S12", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "레포 주장이 나왔다", status: closed, evidence: "@S6 · @S12", reopened: 0, reopen_log: []}
    - {name: test_venue, rationale: "모델이 필요 없는 전체 테스트를 어디서 돌리나 — 맥에서만 나는 실패의 확인 자리 포함", status: closed, evidence: "@S4 — GitHub 러너는 고려하지 않는다. 라운드 5 대로 클라우드 세션에서 돌린다", reopened: 0, reopen_log: []}
    - {name: test_verdict, rationale: "다른 컴퓨터에서 돌린 결과를 머지 판정으로 받는 길", status: closed, evidence: "@S12 — 테스트가 낸 출력과 커밋 번호로 확인", reopened: 0, reopen_log: []}
    - {name: worker_env, rationale: "클라우드 구현 담당자의 플러그인 · skill · 스크립트 · 환경", status: closed, evidence: "@S11 — 첫 버전은 전체 테스트만 클라우드에 맡긴다. 구현 · GitHub 앱 · main 보호는 하지 않는다", reopened: 0, reopen_log: []}
    - {name: lifecycle, rationale: "맡긴 일의 장부 · 끝남을 알아채기 · 비공식 읽기 도구가 막혔을 때", status: closed, evidence: "@S11 — 첫 버전은 전체 테스트만 클라우드에 맡긴다. 구현 · GitHub 앱 · main 보호는 하지 않는다", reopened: 0, reopen_log: []}
    - {name: roundtrip, rationale: "시작점과 결과가 빠짐없이 오가는지", status: closed, evidence: "@S11 — 첫 버전은 전체 테스트만 클라우드에 맡긴다. 구현 · GitHub 앱 · main 보호는 하지 않는다", reopened: 0, reopen_log: []}
    - {name: exposure, rationale: "올라가는 것과 돌아올 때 공개되는 것", status: closed, evidence: "@S11 — 첫 버전은 전체 테스트만 클라우드에 맡긴다. 구현 · GitHub 앱 · main 보호는 하지 않는다", reopened: 0, reopen_log: []}
    - {name: plugin_boundary, rationale: "새 플러그인과 spec-distill 의 경계 · 리더 없이 쓰기", status: closed, evidence: "@S12 — 작은 새 플러그인, 머지 단계는 깔려 있을 때만 쓴다", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 0, repo_researcher: 0, open_researcher: 0}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage_mapper, round: 1, batch: 1, changed: [], opened: [OQ1], summary: "파생 차원 9개 제안(7개로 합쳐 받음). 전체 테스트를 GitHub 무료 러너로 돌리는 대안과의 비교가 빠져 있었다"}
    - {n: 2, device: orchestrator, round: 1, batch: 2, changed: [], opened: [], summary: "레포 주장 15개 확인. GitHub 러너 무료 조건 · 동시 실행 한도 · 클라우드 세션 문서 원문 확인"}
    - {n: 3, device: orchestrator, round: 1, batch: 3, changed: [OQ1], opened: [], summary: "GitHub 러너 시험 — 리눅스 1524초 · 실패 107, 맥은 취소. 사용자가 지금은 고려하지 않기로 했다"}
    - {n: 4, device: blind_spot_prober, round: 2, batch: 4, changed: [], opened: [OQ2, OQ3], summary: "맥 전용 확인이 리눅스에서 조용히 빠짐 · 계정 플러그인은 다른 터미널로 동기화됨 · 세션 이어 쓰기가 지금 담당자 규칙과 부딪침"}
    - {n: 5, device: orchestrator, round: 2, batch: 5, changed: [], opened: [], summary: "맥이 느린 까닭 재기 — 새 실행 파일 검사는 일부만 설명한다"}
    - {n: 6, device: orchestrator, round: 3, batch: 6, changed: [], opened: [OQ4], summary: "push 로 받으려면 GitHub 연결이 필요하고 프록시는 어느 브랜치든 고칠 수 있게 둔다. main 은 보호되지 않는다"}
  saturation_log: []
  open_decisions:
    - {id: OQ1, text: "머지 전 전체 테스트를 어디서 돌릴까 — 클라우드 Claude 세션인지 GitHub 의 무료 컴퓨터인지", dimension: test_venue, status: resolved, resolved_by: S4}
    - {id: OQ2, text: "리눅스에서 건너뛰거나 달라지는 맥 전용 확인을 어떻게 메울까", dimension: blind_spot, status: resolved, resolved_by: S19}
    - {id: OQ3, text: "클라우드 세션을 일마다 새로 띄울까, 하나를 이어 쓸까", dimension: lifecycle, status: resolved, resolved_by: S7}
    - {id: OQ4, text: "클라우드 담당자가 만든 변경을 무엇으로 돌려받을까", dimension: roundtrip, status: resolved, resolved_by: S11}
    - {id: OQ5, text: "클라우드의 테스트 출력을 맥이 어떻게 읽고, 끝남과 멈춤을 어떻게 알아챌까 — 공식 문서에 없는 읽기 도구가 막혔을 때의 길 포함", dimension: test_verdict, status: open, resolved_by: null}
    - {id: OQ6, text: "매번 새 세션에서 테스트 환경(일반 계정 · 로케일 · ssh 도구 · uv · pytest)을 어떻게 갖출까", dimension: test_venue, status: open, resolved_by: null}
    - {id: OQ7, text: "테스트를 고친 뒤의 실제 시간과 행사 기간이 끝난 뒤의 사용량이 옮길 만한가", dimension: test_venue, status: open, resolved_by: null}
    - {id: OQ8, text: "맡긴 세션과 회수 여부를 맥에 적는 기록을 첫 버전에 넣을까", dimension: lifecycle, status: open, resolved_by: null}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "시험해 보기 — 공개 저장소에 시험 브랜치를 올려 GitHub 의 맥과 리눅스에서 전체 테스트를 한 번씩 돌리고, 결과를 받으면 브랜치를 지우고 클라우드 세션과 견줘 다시 묻는다"
  - id: S3
    source: verbatim
    round: 1
    text: "깃허브는 돈이 들수도 있자나"
  - id: S4
    source: verbatim
    round: 1
    text: "일단 고려 하지 말자"
  - id: S5
    source: verbatim
    round: 1
    text: "나중에 필요해지면 고려"
  - id: S6
    source: chosen
    round: 2
    text: "빠진 것만 맥에서 — 클라우드가 건너뛴 테스트 이름을 결과에 함께 적고, 머지 전에 그 테스트 파일만 맥에서 돌린다"
  - id: S7
    source: chosen
    round: 2
    text: "모두 새로 띄우기 — 테스트도 구현도 매번 새 세션에서 한다"
  - id: S8
    source: chosen
    round: 3
    text: "GitHub 앱을 devbrew에만 — Claude GitHub 앱을 devbrew 저장소에만 설치해 클라우드가 작업 브랜치를 올리고 맥이 받는다"
  - id: S9
    source: verbatim
    round: 3
    text: "이전 깃허브 앱에 대한거 이상한데"
  - id: S10
    source: verbatim
    round: 3
    text: "그렇게 까지 가야하나"
  - id: S11
    source: verbatim
    round: 3
    text: "그래, 그리고 너무 복잡하게 가는건 아니지?"
  - id: S12
    source: chosen
    round: 4
    text: "그래 — 네 가지(리눅스에서 실패하는 테스트 고치기 · 건너뛴 테스트 표시 · 작은 새 플러그인 · 머지 단계 연결)로 범위를 확정하고 추가 조사 없이 정리 문서를 쓴다"
  - id: S13
    source: chosen
    round: 4
    text: "설계 하나로 — 설계 문서와 승인은 한 번으로 하고, 작업은 테스트 고치기 PR 과 나머지 PR 로 차례로 올린다"
  - id: S14
    source: chosen
    round: 5
    text: "맥에서 함께 돌리기 — 맥의 셸에 기대는 테스트가 리눅스에서는 건너뜀이라고 적게 고쳐, 건너뛴 목록에 올라 맥에서 돌게 한다"
  - id: S15
    source: chosen
    round: 5
    text: "재 보고 나서 만들기 — 첫 PR 뒤에 클라우드에서 시간과 사용량을 다시 재고, 미리 적어 둔 기준을 넘을 때만 플러그인과 머지 연결을 만든다"
  - id: S16
    source: chosen
    round: 5
    text: "설계에서 정하기 — 만들지 않을 것은 자동 보관만 남기고, 맥 기록을 첫 버전에 넣을지는 설계에 넘긴다"
  - id: S17
    source: chosen
    round: 5
    text: "공식 설정을 먼저 쓰기 — 클라우드 환경의 설치 스크립트를 후보로 더하고, 일반 계정으로 테스트를 돌리는 것까지 되는지 설계에서 확인한다"
  - id: S18
    source: chosen
    round: 5
    text: "목표로 정하기 — 클라우드 결과는 클라우드 Claude 의 설명이 아니라 테스트가 낸 출력과 커밋 번호로 확인한다"
  - id: S19
    source: verbatim
    round: 6
    text: "1, 다만 고정은 말고"
  - id: S20
    source: chosen
    round: 6
    text: "조건 붙이기 — 플러그인과 머지 연결 두 목표에 「다시 잰 값이 기준을 넘으면」 을 붙인다. 테스트 고치기와 건너뛴 이름 표시는 조건 없이 남는다"
  - id: S21
    source: chosen
    round: 7
    text: "받아들이고 적어 두기 — bash 판을 맞춰도 남는 맥과 리눅스의 도구 차이는 받아들이고 위험으로 적는다. 고친 파일에 관련된 맥 테스트로 걸러지는 만큼만 거른다"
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
/spec-distill:context-build
맥에서 하던 일을 클라우드 Claude 세션에 맡기고 결과를 돌려받고 싶다.
테스트만이 아니라 구현 · 리뷰 · 조사처럼 맡길 만한 일이 무엇인지부터 같이 찾아보자.

나는 개인 프로젝트에서만 쓸 거고, 회사 레포에서는 실수로도 쓰이면 안 된다.
비용이나 구독 사용량이 모르는 사이에 늘지 않았으면 좋겠다.

Claude Code에 이미 있는 기능으로 되는 것은 새로 만들지 말자.
새 플러그인으로 뺄지, 기존 플러그인에 넣을지도 열어 두고 비교해 줘.
그리고 서로 왔다갔다 하면서 손실이 없는 방향이 좋을거 같고
클로드 클라우드 세션에서 일이 끝나면 회수에도 문제 없게(세션이 쌓이지 않는 방향)
~~~

## 문답

### 라운드 1
- Q1 물은 것: 클라우드에 맡기려는 가장 큰 이유가 맥을 덮어도 일이 계속 도는 것과 여러 일을 함께 돌려도 맥이 느려지지 않는 것인가
  - 추천: 그 두 가지가 가장 큰 이유다 · 근거: 모델 짐작 · 단점: 짧고 가벼운 일은 대상에서 빠진다
  - 답: [답 없음]
- Q2 물은 것: 물을 것이 거의 없고 · 맥에만 있는 것이 필요 없고 · 결과가 브랜치나 문서로 남는 일만 맡길까
  - 추천: 이 기준으로 구현 · 조사 · 테스트 · 리뷰(codex 없이)를 모두 대상으로 한다 · 근거: 사용자의 말 · 단점: 결과 모양이 달라 돌려받는 방법이 한 가지로 끝나지 않을 수 있다
  - 답: [답 없음]
- Q3 물은 것: Claude 는 제안만 하고 시작은 매번 사용자가 승인할 때만 할까
  - 추천: 세션을 띄울 때마다 승인받는다 · 근거: 사용자의 말 · 단점: 자리를 비운 동안 새 일이 시작되지 않는다
  - 답: [답 없음]
- Q4 물은 것: 구독 사용량 밖에서 돈이 나가는 기능은 제안에서도 빼고 사용자가 이름으로 시킬 때만 쓸까
  - 추천: 뺀다 · 근거: 사용자의 말 · 단점: ultra 같은 클라우드 리뷰가 더 나은 경우에도 먼저 권하지 않는다
  - 답: [답 없음]
- Q5 물은 것: 회사 레포도 이 맥에서 같은 Claude 로그인으로 여나 · 회사 레포에 닿는 GitHub 계정이 있나
  - 추천: 같은 맥 · 같은 로그인으로 보고 막는 장치를 만든다 · 근거: 모델 짐작 · 단점: 환경이 이미 나뉘어 있다면 필요 이상으로 막는다
  - 답: [답 없음]
- Q6 물은 것: 사용자가 등록한 개인 레포에서만 켜지고 등록하지 않았거나 확인하지 못하면 시작하지 않게 할까
  - 추천: 허용 목록으로 한다 · 근거: 사용자의 말 · 단점: 새 개인 프로젝트마다 한 번씩 등록해야 한다
  - 답: [답 없음]
- Q7 물은 것: 등록하지 않은 레포에서는 Claude 가 기본 기능으로 클라우드 세션을 띄우는 것까지 막을까
  - 추천: Claude 가 시작하는 길은 기본 기능까지 막는다 · 근거: 사용자의 말 · 단점: 플러그인 밖의 Claude Code 설정도 바꿔야 할 수 있다
  - 답: [답 없음]
- Q8 물은 것: 코드(커밋 안 한 변경 포함) · 정해진 것과 이유 · 남은 일과 막힌 곳이 양쪽으로 다 넘어가면 손실 없음으로 볼까
  - 추천: 이 셋을 필수로 하고 대화 전체는 기본 기능이 옮겨 주는 만큼만 가져온다 · 근거: 사용자의 말 · 단점: 적어 두지 않은 세부는 빠질 수 있다
  - 답: [답 없음]
- Q9 물은 것: 결과가 맥에 다 들어온 것을 확인하면 묻지 않고 클라우드 세션을 정리하고, 확인하지 못하면 남긴 채 알릴까
  - 추천: 확인된 것만 자동으로 정리하고 보관이 가능하면 삭제보다 먼저 쓴다 · 근거: 사용자의 말 · 단점: 회수에 실패한 세션은 사용자가 볼 때까지 남는다
  - 답: [답 없음]

받은 답:
~~~
내가 생각 못한 방향도 더 많이 그리고 아이디어랑 외부조사도 같이 진행해줘
더 좋은 다른사람들이 생각해둔 방향 있는지도
~~~

### 라운드 2
외부 조사 뒤 라운드 1 의 질문을 고쳐 다시 물었다. 함께 보인 방향은 여섯이다 — A `--cloud` 를 얇게 감싸기 · B Claude Projects · C Remote Control · D 항상 켜 둔 내 서버 · E GitHub Actions · F 시작 링크만 만들기.
- Q1 물은 것: 맥을 덮어도 일이 계속되고, 여러 일을 돌려도 맥이 느려지지 않는 것이 가장 큰 이유인가
  - 추천: 그렇다 · 근거: 모델 짐작 · 단점: 폰에서 이어 보는 것이 더 큰 이유라면 방향이 달라진다
  - 답: [직접 말함]
- Q2 물은 것: 클라우드 세션을 중심에 두되 더 잘 맞는 일에는 C · D · E 도 후보로 남길까
  - 추천: 남긴다 · 근거: 사용자의 말 · 단점: 비교할 것이 늘고 쓰는 길이 둘이 될 수 있다
  - 답: [직접 말함]
- Q3 물은 것: 구현 · 조사 · 리뷰 · 테스트 · 리눅스 확인 · 이슈 재현을 대상으로 하되 「무엇이 되면 끝인지」 를 미리 적을 수 있는 일만 맡길까(요구 정하기와 설계 대화는 맥에 남긴다)
  - 추천: 그렇다 · 근거: 사용자의 말과 읽은 사실 · 단점: 막연한 일은 맡기기 전에 맥에서 다듬어야 한다
  - 답: [답 없음]
- Q4 물은 것: 클라우드는 작업과 테스트까지만 하고 품질 게이트와 머지 결정은 맥에서 할까
  - 추천: 그렇다 · 근거: 읽은 사실 · 단점: 돌아온 뒤 맥에서 할 일이 남는다
  - 답: [답 없음]
- Q5 물은 것: 세션마다 승인을 받고, 혼자 시작하거나 이어 도는 기능(예약 실행 · PR 자동 수정)은 쓰지 않을까
  - 추천: 그렇다 · 근거: 사용자의 말 · 단점: 자리를 비운 동안 다음 일로 넘어가지 않는다
  - 답: [답 없음]
- Q6 물은 것: 사용량 크레딧을 꺼 두고 따로 과금되는 기능은 제안하지 않을까
  - 추천: 끈다 · 근거: 사용자의 말과 읽은 사실 · 단점: 한도에 닿으면 맥의 Claude 작업도 함께 멈춘다
  - 답: [답 없음]
- Q7 물은 것: 회사 레포도 이 맥에서 같은 Claude 로그인으로 여나 · GitHub 계정 jeonghok · Jeongho-K 중 회사 레포에 닿는 것이 있나
  - 추천: 같은 환경이고 닿는 계정도 있다고 본다 · 근거: 모델 짐작 · 단점: 이미 나뉘어 있다면 필요 이상으로 막는다
  - 답: [직접 말함]
- Q8 물은 것: 한 대화를 왕복시키는 대신 오갈 때마다 코드 · 정한 것과 이유 · 남은 일을 넘기면 될까
  - 추천: 그렇다 · 근거: 사용자의 말과 읽은 사실 · 단점: 적어 두지 않은 대화의 세부는 빠질 수 있다
  - 답: [직접 말함]
- Q9 물은 것: devbrew 는 공개 저장소이니 대화에서 나온 말과 인계 글은 브랜치나 PR 에 올리지 않을까
  - 추천: 올리지 않는다 · 근거: 읽은 사실 · 단점: 돌아오는 인계 글을 다른 길로 가져와야 한다
  - 답: [직접 말함]
- Q10 물은 것: 공식 방법만 써서 회수가 확인된 세션의 목록과 링크를 보이고 보관은 사용자가 직접 누를까
  - 추천: 그렇다 · 근거: 읽은 사실 · 단점: 완전 자동이 아니라 클릭이 남는다
  - 답: [직접 말함]

받은 답:
~~~
q1 일이 따로 도는거보다는 후자 중요 이유야 테스트 부하가 첫 이유였어
q2 클라우드는 중심이 아니야
q7 jeonghok가 맞고 그외는 로그아웃 시켜주고 회사 레포를 여는 아이디는 둘다 아니고 플러그인을 나누는 이유는 이 방식을 거기서는 안쓰려 하는건데 설치 안하면 기존에서 달라지는건 없을거라 생각하고 따로 장치를 만들필요도 없을거고
새로운 플러그인은 깔려 있으면 에드온같이 쓰는거고 없으면 안쓰는거야
q8,9 클라우드 세션과 remote control 세션간은 소통이 가능하다는데 소통용 rc 세션을 하나 둘까? 그러면 클로드 대화로 가능할텐데 서로서로 릴레이로

라운드1의 q9 나는 클라우드쪽도 담당자를 쓰는거와 비슷하다고 생각해
새 플러그인으로 빼고
직접 돌려보면서 여러가지 다 테스트해보고 이야기 더하자, 그리고 조사도 더하고
~~~

### 라운드 3
클라우드 세션을 직접 띄워 시험하는 도중의 문답이다. 라운드 2 의 Q8 – Q10 을 시험 결과로 고쳐 이어 물었다. 첫 두 답은 「시험 세션의 보관 승인 창에 항상 허용 같은 선택지가 있는가」 와 「무엇을 눌렀는가」 에 대한 답이다.
- Q1 물은 것: 자동 보관은 만들지 않고 — 같은 세션을 이어 써서 세션을 적게 만들고, 회수 여부는 맥에 적어 두고, 보관은 원할 때 사용자가 앱에서 직접 하는 것으로 갈까
  - 추천: 그렇게 간다 · 근거: 읽은 사실과 사용자의 말 · 단점: 앱의 세션 목록은 직접 정리하기 전까지 길어진다
  - 답: [추천 수락 · 직접 말함]

받은 답:
~~~
있었어
이 세션동안 항상 허용이야
그런데 이거 보관을 꼭 해야하는가
의문이네
시킬일은 보관이 필요한 일까지는 아닐꺼니까
~~~

### 라운드 4
- Q1 물은 것: 세션을 띄울 때마다 묻지 않고 작업 하나마다 한 번 허락받을까(그 안에서는 같은 세션을 이어 쓰며 보낼 때마다 알리기만 하고, 허락 없이 혼자 시작하는 기능은 쓰지 않는다)
  - 추천: 그렇게 한다 · 근거: 사용자의 말 · 단점: 허락한 뒤 그 작업이 얼마나 쓸지는 미리 막지 못한다
  - 답: [직접 말함]
- Q2 물은 것: 구독 한도를 넘으면 유료로 이어지는 사용량 크레딧을 꺼 둘까(플러그인은 따로 과금되는 기능을 쓰지 않는다)
  - 추천: 꺼 둔다 · 근거: 사용자의 말과 읽은 사실 · 단점: 한도에 닿으면 맥의 Claude 작업도 함께 멈춘다
  - 답: [추천 수락 · 직접 말함]

받은 답:
~~~
지금 담당자 쓰는 느낌으로 쓰면 문제 없을거 같아
꺼두었어
~~~

### 라운드 5
클라우드에서 devbrew 전체 테스트를 두 번 돌린 결과를 보인 뒤 물었다.
- Q1 물은 것: 머지 전 전체 테스트는 클라우드에서만 돌리고, 맥에서는 고친 파일에 관련된 테스트만 돌릴까
  - 추천: 그렇게 한다 · 근거: 사용자의 말 · 단점: 맥에서만 나는 실패를 머지 뒤에야 알 수 있다
  - 답: [추천 수락]
- Q2 물은 것: 리눅스에서 실패하는 테스트 16개 파일을 새 플러그인과 별도로 devbrew 에서 먼저 고칠까(고치기 전에는 클라우드 결과를 머지 판정에 쓰지 않는다)
  - 추천: 그렇게 한다 · 근거: 읽은 사실 · 단점: 플러그인의 첫 효과를 보기 전에 할 일이 하나 늘어난다
  - 답: [추천 수락]
- Q3 물은 것: 첫 버전은 전체 테스트와 구현 담당자까지로 하고, 리뷰와 조사는 맥에 둘까
  - 추천: 그렇게 한다 · 근거: 사용자의 말과 모델 짐작 · 단점: 구현 결과를 가져오는 길은 작은 커밋 하나로만 확인했다
  - 답: [추천 수락]
- Q4 물은 것: 다른 개인 프로젝트에서도 플러그인만 깔면 직접 시킬 수 있게 할까(리더가 있으면 리더가 알아서 쓰고, 플러그인이 없으면 지금과 똑같다)
  - 추천: 그렇게 한다 · 근거: 사용자의 말 · 단점: 리더 없이 쓰는 길까지 만들고 확인해야 한다
  - 답: [추천 수락]

받은 답:
~~~
그리고 herdr 화면에서 관리하는거도 가능하려나 지금 herdr 화면 개발하는 세션이 있는데,
나머지 yes
~~~

### 라운드 6
라운드 5 에서 사용자가 물은 herdr 화면(Lookout)에 대해 읽은 사실을 보인 뒤 물었다.
- Q1 물은 것: 화면에서는 보기와 세션 열기까지만 할까(맡긴 일 · 일하는 중인지 답을 기다리는지 · 결과를 가져왔는지를 보고, 누르면 그 클라우드 세션이 열린다. 추가 지시와 답은 리더나 앱에서 한다)
  - 추천: 그렇게 한다 · 근거: 읽은 사실 · 단점: 화면에서 바로 답하거나 멈출 수는 없다
  - 답: [추천 수락]
- Q2 물은 것: 새 플러그인은 처음부터 맥에 기록을 남기고, 화면에 보이는 부분은 지금 하는 화면 작업이 머지된 뒤 별도 PR 로 넣을까
  - 추천: 그렇게 한다 · 근거: 읽은 사실 · 단점: 클라우드 기능이 먼저 나오고 한동안은 리더의 글과 앱에서만 볼 수 있다
  - 답: [추천 수락]

받은 답:
~~~
Rmfo
~~~

## 뒤 단계로 넘김
- 결과를 가져오는 방법 — GitHub 를 연결해 push 로 받을지, 연결 없이 패치로 받을지. 큰 변경에서 어디까지 되는지도 본다
- git 에 추가하지 않은 새 파일까지 빠짐없이 올리는 방법
- 공식 문서에 없는 읽기 도구(`list_events`)를 못 쓰게 될 때 결과를 읽을 다른 길
- 끝났거나 답을 기다리는 것을 맥이 알아채는 방법과 확인 간격
- 맥에 남기는 기록 파일의 형식과 위치
- herdr 화면이 클라우드 세션의 상태를 직접 읽을 방법이 있는지
- 클라우드에서 전체 테스트를 돌릴 환경(일반 계정 · 로케일 · ssh 도구 · uv)을 매번 어떻게 갖출지

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 추론: 라운드 6 의 「Rmfo」 는 한글 자판의 「그래」 가 영문으로 입력된 것으로 읽었다.
- 추론: 라운드 4 의 「지금 담당자 쓰는 느낌으로」 는 승인된 일 안에서 리더가 따로 묻지 않고 세션을 띄우고 무엇을 띄웠는지 알리는 것으로 읽었다. 그 읽기를 사용자에게 보였고 고치는 말은 없었다.
- 추론: 라운드 2 의 소통용 Remote Control 세션은 두지 않는 쪽으로 권했다. 맥에서 직접 보내고 읽을 수 있기 때문이다. 사용자는 이 권고에 따로 답하지 않았다.
- 추론: 라운드 2 Q4(품질 게이트와 머지 결정은 맥에서)는 답이 없었다. 라운드 5 Q1 로 전체 테스트는 클라우드로 옮겼고 품질 게이트와 머지 결정의 자리는 따로 묻지 않았다.
- 추론: 회사 레포에는 새 플러그인을 깔지 않는 것으로 막고 다른 장치는 만들지 않는다(라운드 2 의 q7 답). 라운드 1 · 2 에서 추천한 허용 목록과 차단 장치는 버렸다.
- 읽은 사실(직접 시험, 2026-12-27 · Claude Code 2.1.358): 새 폴더에서 `claude --cloud` 는 폴더 신뢰와 업로드 확인에서 한 번씩 멈추고 업로드 확인의 기본값은 「아니요」 다. 같은 폴더의 둘째 세션부터는 묻지 않고 5초 만에 떴다.
- 읽은 사실(직접 시험): 업로드에는 커밋과 추적 파일의 수정이 들어가고 추적하지 않는 새 파일은 빠진다. 클라우드 쪽에는 origin 원격과 개인 플러그인이 없었다.
- 읽은 사실(직접 시험): `claude -p "<글>" --cloud <세션>` 으로 도는 세션에 지시와 답을 보낼 수 있고 Remote Control 은 필요 없다. 클라우드에서 맥으로 먼저 보내는 것은 HTTP 401 로 거절됐고, 열려면 사용자가 앱에서 허용해야 하며 그 세션이 맥에서 할 수 있는 일이 넓어진다.
- 읽은 사실(직접 시험): 작은 커밋 하나를 패치로 받아 맥에 적용했고 트리 해시가 양쪽이 같았다.
- 읽은 사실(직접 시험): 클라우드 세션 안의 보관 도구는 사람의 승인을 기다리고 「항상 허용」 은 그 세션에만 선다.
- 읽은 사실(직접 시험): devbrew 전체 테스트(`SUITE_JOBS=4` · 커밋 0f3e3bb63)는 클라우드(4 CPU · 15GB)에서 1064초, 실패 265줄이었다. 일반 계정과 로케일 · ssh 도구를 갖춰 실패한 파일이 든 대상 33개만 다시 돌리니 861초, 실패 104줄 · 파일 16개였다. 맥의 이전 기록은 따로 54분 · 겹쳐 72분 · 실패 0 이다. 커밋이 다르고 실패한 테스트가 일찍 끝났을 수 있어 속도 비교는 잠정이다.
- 읽은 사실(직접 시험): 남은 104줄 가운데 77줄은 `plugins/spec-distill/tests/test_team_write.sh` 874행 근처의 값 없는 변수 `prev` 로 보인다. 나머지는 대부분 GNU `cut` · `stat` 와 mawk 의 동작 차이, 종료된 프로세스 처리, git 2.43 · Python 3.13 의 차이로 보이고 일부 원인은 짐작이다.
- 읽은 사실(직접 시험): 주간 사용량 표시는 시험 앞뒤 모두 71% 였다. 1% 보다 작은 변화는 보이지 않는다.
- 읽은 사실(공식 문서): 클라우드 세션은 구독 사용량을 함께 쓰고 VM 요금은 없다. 쉬는 세션의 VM 은 몇 분 뒤 멈추고 나중에 회수될 수 있다. 보관은 목록에서 빼는 것이고 삭제가 아니다. 업로드 한도는 100MB 다.
- 읽은 사실(레포): `plugins/spec-distill/references/conductor-remote.md` 는 등록한 서버에 담당자를 띄우는 절차이고, 공개 원격에 사용자 말과 물음이 올라가지 않게 과제 글을 git 브랜치로 나르지 않는다. 담당자 방식의 정본은 같은 폴더의 `conductor-dispatch.md` 다. devbrew 는 공개 저장소다.
- 읽은 사실(레포): Lookout 은 herdr 에 떠 있는 터미널에서 세션을 찾는다. 클라우드 세션은 맥에 터미널이 남지 않아 지금은 보이지 않는다. 지금 설계는 화면에서 세션의 질문에 답을 보내지 않는다. 화면은 `feature/lookout-roadmap-views` 에서 고치는 중으로 보인다.
- 읽은 사실(바깥 조사): 비슷한 도구로 cc-plugins 의 cloud-session · claude-cloud-dispatch · Molt(클라우드 쪽이 지휘하는 반대 방향) · agentbox · happy · ccbeam 이 있다. 빌릴 만한 생각은 보내기 전에 목록을 보이고 묻기 · 맥에 접수증(세션 · 시작 커밋 · 회수 여부) 남기기 · 결과와 함께 증거와 미확인 항목 받기다. 공개 이슈에는 세션이 이틀에 90개 넘게 쌓인 사례와, 긴 테스트를 백그라운드로 두고 턴이 끝나 멈춘 사례가 있다.
- 확인 못 함: 큰 변경의 회수 · 클라우드에서 GitHub push · 쉬는 세션이 동시 실행 한도에 드는지 · 세션별 사용량 상한 · 구현 담당자를 클라우드에서 끝까지 돌려 본 결과.
- 열린 것: 클라우드 시험 세션 `suite-on-cloud` · `relay-probe-2` · `relay-probe-3` · `relay-probe-4` · `cloud-cleanup` 이 앱 목록에 남아 있을 수 있다.
~~~~

## audit §2 대기 줄
- 사용자 종료(@S12) — 포화 판정 전
- 모델 판단으로 건너뜀 — codex: 나누지 않은 작은 일이고, 이어지는 설계 문서 검토가 codex 를 돌린다

## 위험 줄 대기
- 위험 — 숨은 가정: 리눅스 통과가 맥 통과를 뜻한다 — RC16 · RC17 · RC19
- 위험 — 숨은 가정: 전체 테스트가 초록이면 모든 확인이 돌았다 — RC18 · RC19 · RC20
- 위험 — 숨은 가정: 설치하지 않으면 회사 쪽에 닿지 않는다(claude.ai 계정에 더하면 같은 계정의 터미널에 동기화된다) — https://code.claude.com/docs/en/plugins/loading.md
- 위험 — 숨은 가정: 사용량이 거의 늘지 않는다(시험한 날은 절반만 세는 행사 기간이었다) — https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion
- 위험 — 실패 양식: 구현한 세션이 자기 테스트 결과를 판정한다 — RC21 · RC22
- 위험 — 실패 양식: 클라우드 담당자 줄이 장부에서 지워져 도는 세션을 잊는다 — RC24
- 위험 — 실패 양식: 엉뚱한 커밋을 시험한다 · 긴 명령이 한도에 끊긴다 · 돌려받기 전에 VM 이 회수된다 · 큰 패치가 잘린다 — 조사 4 의 F1 · F3 · F4 · F5

## 반대 논거 기록 대기

### 조사 1 — coverage_mapper · R1 · 묶음 1
~~~~
조사 주장 계약을 받았다. 열린 결정 목록이 비어 있어 `decides` 는 모두 빈 배열이다. 전제 목록도 받지 못해 `touches` 도 비웠다. `id` 는 임시값이다.
작업 트리 루트는 . 이고 `path` 는 그 기준 상대경로다.

먼저 볼 것 셋:
- 지금 리더의 맞추기 규칙대로면 클라우드 담당자의 줄은 지워질 대상이 된다(RC5).
- `merge_check.py` 와 `merge_prep.py` 에는 다른 컴퓨터의 테스트 결과를 받는 입구가 없다(RC1 – RC3).
- devbrew 는 공개 저장소라, 전체 테스트만이면 GitHub 표준 러너(맥 포함)가 무료다. 기록에 이 비교와 버린 이유가 없다(차원 7).

```yaml
derived_dimensions:
  - name: "다른 컴퓨터에서 돌린 테스트를 머지 판정으로 받는 계약"
    rationale: >
      라운드 5 는 머지 전 전체 테스트를 클라우드에서만 돌리기로 했다. 그런데 merge_check.py 는 사본 둘(합친 것 · 기본 브랜치)을
      자기 기계에 만들고 그 자리에서 명령을 돌린다(RC1). merge_prep.py 는 출력 파일의 머리 줄 커밋과 판정 줄만 견주고,
      그 파일이 담당자가 쓴 것임을 스스로 밝힌다(RC3).
      정할 것: 무엇을 올리나(브랜치 끝인지 합친 사본인지) · 기본 브랜치 쪽 실패를 어디서 가리나 · 어느 커밋과 환경에서 돌았는지를
      무엇으로 증명하나 · 스위트 잠금과 merge-order 의 「도는 중/끝남」 칸을 어떻게 쓰나.
      끼울 만한 자리는 test_command / --test-command 다(RC2, 내 추론이고 시험하지 않았다).
  - name: "클라우드 담당자의 작업 환경 동등성(플러그인 · skill · 스크립트 · hc)"
    rationale: >
      구현 담당자의 글은 superpowers skill, <SD> 스크립트(잠금 · 등급 모듈), hc send, 맥의 절대경로 파일에 기댄다(RC4).
      클라우드에는 사용자 범위 플러그인과 레포가 선언한 마켓플레이스가 실리지 않는다(E1). 시험에서도 개인 플러그인이 없었다(의도 기록).
      의도 기록의 「환경 갖추기」 는 테스트 환경(계정 · 로케일 · ssh · uv)만 다룬다.
      길은 claude.ai 계정에 플러그인을 더하기(E2) · setup script 에서 설치하기 · skill 없이 도는 글을 따로 쓰기 셋으로 보인다.
      계정에 더한 플러그인은 그 계정으로 로그인한 터미널에도 동기화된다. 「회사 쪽에는 깔지 않음」 과 부딪치는지 봐야 한다.
      사용자는 회사 레포를 다른 아이디로 연다고 했지만, 그것이 GitHub 계정인지 Claude 로그인인지는 기록에서 갈리지 않는다.
  - name: "맡긴 일의 수명과 소유권(리더의 장부 · 압축과 새 세션 · 끝남의 판정)"
    rationale: >
      맞추기는 하니스 agent 목록과 hc 자식 둘만 원천으로 보고, 원천에 없는 표 줄을 지운다(RC5). 클라우드 세션은 둘 다에 없다.
      hc 담당자는 리더가 끝나면 함께 끝나지만(RC6) 클라우드 세션은 맥을 덮어도 계속 돈다(E3). 그래서 리더가 바뀐 뒤 누가
      이어받아 회수하는지, 같은 일을 두 번 보내지 않는지가 새 문제다. 「턴이 끝남」 과 「일이 끝남」 도 다르다(RC7 · E4).
      의도 기록의 「알아채는 방법」 과 「기록 파일 형식」 을 이 차원에서 함께 풀어야 한다.
  - name: "왕복 정합성과 회수 전 소실(시작점 · 한 명만 쓰기 · 다 왔다는 확인)"
    rationale: >
      사용자가 직접 요구한 「손실 없음」 이다. 확인된 것은 작은 커밋 하나의 트리 해시 일치뿐이다.
      VM 이 회수되면 push 하지 않은 커밋과 파일 수정은 돌아오지 않는다(E5). GitHub 연결 없이 패치로 받는 길이면 회수가 늦을 때
      그대로 소실이 된다. --teleport 는 브랜치가 원격에 올라가 있고 맥의 작업 폴더가 깨끗해야 한다(E6).
      정할 것: 도는 동안 맥 쪽 브랜치를 멈추는지 · 시작 커밋이 움직였을 때 · 여러 커밋과 Spec 트레일러 보존 ·
      추적하지 않는 새 파일 · 회수 완료를 재는 기준.
  - name: "업로드와 귀환 때의 노출 범위"
    rationale: >
      GitHub 없이 올리는 묶음에는 모든 브랜치의 이력이 들어간다(E7). 이 레포에는 사용자 말이 담긴 의도 기록 브랜치가 맥에만
      커밋돼 있어, 관계없는 일을 맡겨도 함께 올라간다. 소비자 요금제의 보존 기간은 모델 개선 허용 여부에 따라 30일 또는 5년이다(E8).
      돌아올 때는 클라우드 세션이 커밋에 `Claude-Session: <url>` 트레일러를 붙이도록 지시받는다(E9). 공개 저장소에 그대로 남는다.
      과제 글과 사용자 말을 브랜치로 나르지 않는 규칙(RC8)은 있지만 업로드 묶음은 다루지 않는다.
  - name: "맥 전용 실패의 확인 자리(플랫폼 커버리지가 뒤집힘)"
    rationale: >
      지금 전체 테스트는 맥에서 돈다. 클라우드 전용으로 바꾸면 Ubuntu 24.04 x86_64 한 곳만 본다(E10).
      플러그인을 실제로 쓰는 곳은 맥이고, run-all.sh 는 macOS bash · awk 와 bash 3.2 의 동작을 따로 다룬다(RC9).
      사용자는 「머지 뒤에야 알 수 있다」 는 단점을 받아들였지만, 머지 뒤에 누가 언제 맥에서 확인하는지는 정하지 않았다.
      merge-order.md 의 「머지 뒤 확인」 은 끼어든 변경이 없으면 기본 브랜치를 따로 테스트하지 않는다(RC10). 지금 절차로는 잡히지 않는다.
  - name: "모델 없이 되는 일과 모델이 필요한 일의 분리, 사용량 관찰과 멈춤"
    rationale: >
      사용자의 첫 이유는 테스트 부하이고, 사용량이 모르는 사이에 느는 것을 걱정했다. 전체 테스트에는 모델이 필요 없는데
      클라우드 세션은 구독 한도를 함께 쓴다(E3). 공개 저장소면 GitHub 표준 러너가 Linux 와 macOS 모두 무료다(E11).
      이 레포에는 .github 폴더가 없다(Glob 0건).
      의도 기록은 GitHub Actions 를 여섯 방향 중 E 로만 적었고 전체 테스트를 두고 비교한 결과가 없다.
      단점: 브랜치를 공개 원격에 올려야 하고, 비공개 저장소에는 무료 조건이 맞지 않으며, 러너에서 devbrew 스위트를 돌려 보지 않았다.
      구현 담당자는 여전히 클라우드 세션이 필요하다. 세션별 상한이 없으니 어느 신호에서 멈추고 알릴지도 정해야 한다.
  - name: "비공식 인터페이스 의존과 막혔을 때의 길"
    rationale: >
      공식 CLI 로 확인되는 것은 세션 만들기 · 메시지 보내기 · teleport 다. 상태나 출력을 읽는 공식 명령은 찾지 못했다.
      공개 도구 둘은 문서에 없는 엔드포인트를 쓰고 CLI 판마다 깨질 수 있다고 스스로 적는다(E12 · E13). 하나는 맥의 로그인 토큰을
      읽어 쓰므로 자격 증명 취급도 함께 정해야 한다. herdr 화면의 상태 읽기도 같은 의존을 물려받는다.
  - name: "새 플러그인과 spec-distill 의 경계(알아보기 · 끼우는 자리 · 리더 없이 쓰기)"
    rationale: >
      「깔려 있으면 애드온, 없으면 지금과 같음」 의 선례는 있다. skill 목록에 이름이 없으면 알리고 건너뛴다(RC11).
      다만 스크립트는 skill 목록을 볼 수 없어 인자로 넘긴다. 담당자 길 표는 「일의 종류마다 길 하나」 로 고정돼 있어(RC12)
      클라우드 길을 넣으려면 spec-distill 도 고쳐야 한다. 리더 없는 다른 개인 프로젝트에서는 로드맵 인자가 필수인
      merge_check.py(RC2) 를 그대로 쓸 수 없다.
neglect_flag: true
neglected_dimensions:
  - "다른 컴퓨터에서 돌린 테스트를 머지 판정으로 받는 계약"
  - "클라우드 담당자의 작업 환경 동등성(플러그인 · skill · 스크립트 · hc)"
  - "맡긴 일의 수명과 소유권 — 특히 맞추기가 클라우드 줄을 지우는 것"
  - "업로드와 귀환 때의 노출 범위 — 모든 브랜치가 올라가는 것"
  - "맥 전용 실패의 확인 자리"
  - "모델 없이 되는 일(전체 테스트)을 GitHub 러너로 돌리는 대안과의 비교"
confidence: 0.8
evidence:
  - url: "https://code.claude.com/docs/en/cloud-environments.md"
    supports: current
    claim: "E1. Anthropic 이 운영하는 환경에서는 사용자 설정으로만 켠 플러그인과 레포 .claude/settings.json 이 선언한 마켓플레이스가 클라우드 세션에 실리지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: 2026-12-27
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/plugins/install.md"
    supports: alternative
    claim: "E2. 클라우드 세션에서 플러그인을 쓰려면 claude.ai 계정에 더하고 새 세션을 연다. 마켓플레이스 추가와 업로드도 된다. 계정에서 켠 플러그인은 그 계정으로 로그인한 터미널 세션에도 동기화되고 끌 수 있다. `claude plugin install` 은 setup script 에서도 쓸 수 있다고 적혀 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: 2026-12-27
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/claude-code-on-the-web.md"
    supports: current
    claim: "E3. 클라우드 세션은 노트북을 덮어도 계속 돌고, VM 요금은 따로 없으며 계정의 다른 Claude 사용과 한도를 함께 쓴다. 병렬로 돌리면 그만큼 더 쓴다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: 2026-12-27
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/tools-reference.md"
    supports: current
    claim: "E4. 클라우드 세션의 백그라운드 명령은 기본 30분, 많아야 2시간에 멈춘다(환경 변수로 늘린다). 앞쪽 명령은 cloud-environments 문서에 기본 2분, 많아야 10분으로 적혀 있다. 시험의 1064초 실행은 앞쪽 상한을 넘어 백그라운드로 가야 한다. 유휴 VM 은 몇 분 뒤 멈추는데, 턴이 끝난 뒤 도는 백그라운드 명령이 활동으로 세어지는지는 문서에서 찾지 못했다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: 2026-12-27
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/claude-code-on-the-web.md#environment-expired"
    supports: current
    claim: "E5. VM 이 회수되면 대화 이력은 돌아오지만 push 하지 않은 커밋 · 파일 수정 · 돌던 셸 명령과 하위 agent 는 돌아오지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: 2026-12-27
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/claude-code-on-the-web.md#teleport-requirements"
    supports: alternative
    claim: "E6. --teleport 는 깨끗한 git 상태, 같은 레포, 원격에 push 된 브랜치, 같은 계정이 필요하다. 압축된 세션은 요약부터 이어진다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: 2026-12-27
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/claude-code-on-the-web.md#send-local-repositories-without-github"
    supports: current
    claim: "E7. GitHub 없이 올리는 묶음에는 모든 브랜치의 이력과 추적 파일의 미커밋 변경이 들어간다. 추적하지 않는 파일은 빠지므로 문서는 git add 를 권한다. 100MB 를 넘으면 현재 브랜치만, 그다음 스냅샷 하나로 줄어든다. .env · 키 이름의 미커밋 변경은 빠진다. 묶음으로 시작한 세션도 GitHub 연결에 push 권한이 있으면 원격에 push 할 수 있다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: 2026-12-27
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/data-usage.md"
    supports: current
    claim: "E8. 클라우드 세션의 코드와 세션 데이터는 계정 유형의 보존 정책을 따른다. 소비자 요금제는 모델 개선을 허용하면 5년, 아니면 30일이다. 세션을 삭제하면 이벤트 데이터가 영구히 지워진다(보관은 삭제가 아니다)."
    touches: []
    decides: []
    source_kind: primary
    checked_at: 2026-12-27
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/cloud-environments.md#link-output-back-to-the-session"
    supports: current
    claim: "E9. 클라우드 세션은 커밋에 `Claude-Session: <url>` 트레일러를 붙이도록 지시받는다. 세션이 읽는 설정의 attribution.sessionUrl 을 false 로 두면 꺼진다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: 2026-12-27
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/cloud-environments.md#installed-tools"
    supports: current
    claim: "E10. VM 은 Ubuntu 24.04 x86_64 · 약 4 vCPU · 16GB · 30GB 디스크이고 uv 는 기본 설치 목록에 있다(의도 기록은 uv 를 갖출 것으로 적었다 — 시험 결과와 대조 필요). setup script 는 root 로 돌고, 5분쯤 안에 끝나면 결과가 약 이틀 캐시된다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: 2026-12-27
    certainty: confirmed
  - url: "https://docs.github.com/en/actions/reference/runners/github-hosted-runners"
    supports: alternative
    claim: "E11. 공개 저장소에서 표준 GitHub 호스트 러너는 무료 · 무제한이다. Linux 는 4 CPU · 16GB, macOS arm64(M1)는 3 CPU · 7GB, macOS Intel 은 4 CPU · 14GB 다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: 2026-12-27
    certainty: confirmed
  - url: "https://github.com/kaperkunde/claude-sessions-mcp"
    supports: alternative
    claim: "E12. 클라우드 세션의 목록 · 상태 · 출력을 /v1/code/sessions 계열로 읽는 공개 도구다. 문서에 없는 API 이고 CLI 판마다 바뀔 수 있다고 적는다. 끝남 · 기다림은 명시 신호가 아니라 이벤트 순서와 연결 상태로 추정한다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: 2026-12-27
    certainty: uncertain
  - url: "https://github.com/BlaineHeffron/cadre/pull/124"
    supports: alternative
    claim: "E13. 보내기는 공식 `claude -p … --cloud`, 상태 · 출력은 비공식 엔드포인트로 나눠 쓴 구현이다. 맥의 자격 증명 파일에서 토큰을 읽기만 하고, 확인한 판은 CLI 2.1.296 이다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: 2026-12-27
    certainty: uncertain
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "def make_copies / def run_command"
    line: 241
    claim: "스위트 대조는 origin 기본 브랜치 사본과 합친 사본을 이 기계의 worktree 로 만들고 bash -c 로 이 기계에서 돌린다. 합친 사본이 종료 코드 0 이고 실패 이름이 없으면 기준 사본은 돌지 않는다. 다른 곳에서 돌린 결과를 받는 인자는 없다."
    touches: []
    decides: []
  - id: RC2
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "r.add_argument(\"--test-command\""
    line: 911
    claim: "돌릴 명령은 레포 설정(.devbrew.md 의 test_command) 이나 --test-command 로 바뀐다. --result 는 알림에만 쓰고 판정에 쓰지 않는다. --roadmap 은 필수 인자다."
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/scripts/merge_prep.py"
    anchor: "def check_suite"
    line: 466
    claim: "머지 준비 대조는 스위트 출력 파일의 머리 줄 커밋 · 판정 줄 · 종료 코드를 결과 파일과 견줄 뿐 스위트를 다시 돌리지 않는다. 출력 파일을 담당자가 썼다는 줄(WORKER_FILES)을 함께 낸다. 어느 기계나 환경에서 돌았는지 적는 칸은 읽은 범위에서 보지 못했다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "### 세션 꼬리"
    line: 110
    claim: "담당자의 글은 hc send 로 리더에게 알리기, 맥의 절대경로 결과 · 물음 파일, <SD> 스크립트, superpowers skill 을 전제로 한다. 담당자 방식의 정본이라는 의도 기록의 말은 맞다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/references/conducting-step-1.md"
    anchor: "세션 담당자의 원천: 돌고 있는 담당자의 원천은 둘이다"
    line: 8
    claim: "맞추기는 하니스 agent 목록과 hc 의 내 자식만 원천으로 보고, 표에만 있고 원천에 없는 줄은 지우게 한다. 클라우드 세션을 같은 표에 적으면 지울 대상이 된다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**리더가 끝나면 담당자도 끝난다.**"
    line: 108
    claim: "지금 세션 담당자의 수명은 리더에 묶여 있다. 클라우드 세션은 그렇지 않아 수명 규칙을 따로 정해야 한다."
    touches: []
    decides: []
  - id: RC7
    path: "plugins/spec-distill/references/conducting-step-1.md"
    anchor: "완료 표시는 일이 끝났다는 뜻이 아니다(2026-10-19 실측)"
    line: 9
    claim: "백그라운드 일을 걸어 두고 턴을 끝내면 끝난 것으로 보이는 문제를 이 레포가 이미 겪고 규칙으로 적었다."
    touches: []
    decides: []
  - id: RC8
    path: "plugins/spec-distill/references/conductor-remote.md"
    anchor: "과제 글 · 물음 · 사용자 말을 git 브랜치로 나르지 않는다"
    line: 51
    claim: "이 파일은 hc 로 등록한 서버에 담당자를 띄우는 절차이고 위 규칙을 둔다(의도 기록의 읽은 사실이 맞다). 이 파일은 실제 서버에서 돌려 보지 않았다고 첫머리에 적는다. 코드는 브랜치를 origin 에 올려 나르므로 origin 원격이 없는 업로드 방식의 클라우드 세션에는 그대로 맞지 않는다."
    touches: []
    decides: []
  - id: RC9
    path: "tools/suite/run-all.sh"
    anchor: "정렬만 C 로 둔다 — UTF-8 정렬의 macOS awk 는"
    line: 18
    claim: "전체 테스트 스크립트는 macOS awk · macOS bash · bash 3.2 의 동작을 따로 다룬다. 맥에서만 드러나는 차이가 실제로 있다. SUITE_ONLY_FAILED_FILE 로 실패한 대상만 다시 돌리는 길은 이미 있다."
    touches: []
    decides: []
  - id: RC10
    path: "plugins/spec-distill/references/merge-order.md"
    anchor: "없으면 기본 브랜치를 따로 테스트하지 않는다"
    line: 187
    claim: "머지 뒤 전체 테스트는 끼어든 변경이 있을 때만 돈다. 맥 전용 실패를 찾는 걸음은 지금 절차에 없다."
    touches: []
    decides: []
  - id: RC11
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "skill 목록에 `quality-gates:quality-pipeline` 이 없으면"
    line: 21
    claim: "다른 플러그인이 있으면 쓰고 없으면 알린 뒤 건너뛰는 선례다. 모델이 skill 목록으로 알아보고, 스크립트에는 --no-qg 인자로 넘긴다. 없을 때의 동작은 plugins/spec-distill/dependencies.md 표에 적는다."
    touches: []
    decides: []
  - id: RC12
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "일의 종류마다 길 하나다."
    line: 7
    claim: "담당자를 무엇으로 돌리는지는 이 표 하나가 정하고 지금은 hc 세션과 하위 agent 뿐이다. 스위트 대조는 리더나 머지 준비 담당자가 돌린다."
    touches: []
    decides: []
  - id: RC13
    path: "plugins/spec-distill/herdr/lookout/sessions.js"
    anchor: "export function sessions(list_, states)"
    line: 46
    claim: "Lookout 의 세션 목록은 herdr 터미널 목록에서 시작해 프로세스 번호로 수집기의 세션과 잇는다. 터미널이 없는 클라우드 세션은 줄이 될 수 없다. 별도 자료와 별도 줄 종류가 필요하다."
    touches: []
    decides: []
  - id: RC14
    path: "docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
    anchor: "화면에서 세션의 질문에 답을 보내지 않는다"
    line: 44
    claim: "답을 보내지 않는 것은 설계의 Non-goal 이라 라운드 6 의 「보기와 세션 열기까지」 와 맞는다. 다만 AC15 가 링크는 GitHub 주소만 연다고 정해 claude.ai/code 링크를 여는 것은 그 기준을 바꾸는 일이다."
    line_note: "AC15 는 382행"
    touches: []
    decides: []
  - id: RC15
    path: "plugins/spec-distill/tests/test_team_write.sh"
    anchor: "local b=\"\" prev"
    line: 873
    claim: "의도 기록이 말한 값 없는 prev 는 이 줄에 있다. 선언만 하고 다음 줄에서 읽는다. 77줄이 이것 하나 때문인지는 돌려 보지 않아 확인하지 못했다."
    touches: []
    decides: []
```

확인하지 못한 것:
- 테스트를 돌리지 않았고 클라우드 세션도 띄우지 않았다(읽기만 했다).
- `claude --cloud` 가 GitHub 연결 뒤에도 늘 묶음으로 뜬다는 이슈 글(번호 81776)은 검색 결과의 요약만 봤고 원문은 열리지 않았다. push 로 받는 길을 고르기 전에 직접 시험할 만하다.
- 쉬는 세션이 동시 실행 한도에 드는지, 세션별 사용량 상한이 있는지는 읽은 공식 문서에서 답을 찾지 못했다.
- `docs/superpowers/specs/2026-12-24-version-at-merge-design.md` 30행에 「머지를 막는 훅이나 CI 를 만들지 않는다」 가 있다. 그 설계의 범위 안 문장으로 읽었지만, GitHub 러너 안을 올릴 때 누구의 결정이었는지 먼저 확인하는 것이 좋다.
~~~~

### 조사 2 — orchestrator · R1 · 묶음 2
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/merge_check.py#def make_copies — 주장과 일치: 사본 둘을 이 기계의 worktree 로 만들고 이 기계에서 돌린다. 다른 곳의 결과를 받는 인자가 없다
- 확인 RC2 — 확인 — plugins/spec-distill/scripts/merge_check.py#--test-command — 주장과 일치: 돌릴 명령은 바꿀 수 있고 --roadmap 은 필수다. --result 는 알림에만 쓴다
- 확인 RC3 — 확인 — plugins/spec-distill/scripts/merge_prep.py#def check_suite — 주장과 일치: 스위트 출력 파일의 머리 줄 커밋과 판정 줄을 결과 파일과 견준다
- 확인 RC4 — 미확인 — plugins/spec-distill/references/conductor-dispatch.md#### 세션 꼬리 — 머리 줄만 봤고 꼬리 글 전문을 아직 읽지 않았다
- 확인 RC5 — 확인 — plugins/spec-distill/references/conducting-step-1.md#돌고 있는 담당자의 원천은 둘이다 — 주장과 일치: 하니스 agent 목록과 hc 자식만 원천이고 원천에 없는 표 줄은 지운다
- 확인 RC6 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#리더가 끝나면 담당자도 끝난다 — 주장과 일치: 세션 담당자의 수명이 리더에 묶여 있다
- 확인 RC7 — 확인 — plugins/spec-distill/references/conducting-step-1.md#완료 표시는 일이 끝났다는 뜻이 아니다 — 주장과 일치: 턴이 끝난 것과 일이 끝난 것을 가른다
- 확인 RC8 — 확인 — plugins/spec-distill/references/conductor-remote.md#git 브랜치로 나르지 않는다 — 주장과 일치: 공개 원격에 사용자 말이 올라가지 않게 하는 규칙이 있다
- 확인 RC9 — 확인 — tools/suite/run-all.sh#정렬만 C 로 둔다 — 주장과 일치: macOS awk 의 차이를 따로 다룬다
- 확인 RC10 — 확인 — plugins/spec-distill/references/merge-order.md#기본 브랜치를 따로 테스트하지 않는다 — 주장과 일치: 머지 뒤 테스트는 끼어든 변경이 있을 때만 돈다
- 확인 RC11 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#quality-gates:quality-pipeline — 주장과 일치: 다른 플러그인이 skill 목록에 없으면 알리고 건너뛰는 선례다
- 확인 RC12 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#일의 종류마다 길 하나다 — 주장과 일치: 담당자의 길은 hc 세션과 하위 agent 뿐이다
- 확인 RC13 — 확인 — plugins/spec-distill/herdr/lookout/sessions.js#export function sessions — 주장과 일치: 세션 목록이 터미널 목록에서 시작한다
- 확인 RC14 — 확인 — docs/superpowers/specs/2026-12-10-lookout-status-board-design.md#AC15 — 주장과 일치: 화면은 세션에 입력을 보내지 않고 링크는 GitHub 주소만 연다
- 확인 RC15 — 확인 — plugins/spec-distill/tests/test_team_write.sh#local b="" prev — 주장과 일치: 선언만 한 변수를 다음 줄에서 읽는다. 77줄이 모두 이 때문인지는 확인하지 않았다
- 공개 저장소에서 표준 GitHub 러너는 무료이고 무제한이다. Linux 는 4 CPU · 16GB 다 — https://docs.github.com/en/actions/reference/runners/github-hosted-runners (1차 · 확인 2026-12-27) [→ OQ1]
- 표준 러너의 동시 macOS 작업은 Pro 요금제에서 5개이고, 작업 하나는 최대 6시간이다 — https://docs.github.com/en/actions/reference/limits (1차 · 확인 2026-12-27) [→ OQ1]
- 클라우드 세션의 백그라운드 명령은 기본 30분 · 최대 2시간이다 — https://code.claude.com/docs/en/tools-reference (1차 · 확인 2026-12-27) [→ OQ1]
- 개인 설정으로만 켠 플러그인은 클라우드 세션에 실리지 않는다 — https://code.claude.com/docs/en/cloud-environments (1차 · 확인 2026-12-27) [→ 없음]
- 묶음 업로드에는 모든 브랜치의 이력과 추적 파일의 수정이 들어가고, 100MB 를 넘으면 현재 브랜치만으로 줄어든다 — https://code.claude.com/docs/en/claude-code-on-the-web (1차 · 확인 2026-12-27) [→ 없음]
- 클라우드 세션은 커밋에 Claude-Session 링크 줄을 붙이라고 지시받고 설정으로 끌 수 있다 — https://code.claude.com/docs/en/cloud-environments (1차 · 확인 2026-12-27) [→ 없음]

## R1

### 지금 이해
전체 테스트에는 모델이 필요 없다. devbrew 는 공개 저장소라 GitHub 의 표준 컴퓨터를 무료로 쓸 수 있고 구독 사용량도 들지 않는다. 의도 맞추기에서는 이 길을 방향 E 로만 적고 전체 테스트를 두고 견주지 않았다. devbrew 스위트가 거기서 얼마나 걸리고 통과하는지는 아직 돌려 보지 않았다.
레포에서 이 길을 막는 결정은 찾지 못했다. 2026-12-24 판 올림 설계의 「머지를 막는 훅이나 CI 를 만들지 않는다」 는 그 설계의 범위로 읽었다.
클라우드 담당자에는 고칠 자리가 둘 보인다 — 리더의 맞추기가 클라우드 줄을 지우고(RC5), 개인 플러그인이 클라우드에 실리지 않는다.
기록의 추천 수락 가운데 근거에 모델 짐작이 섞인 것은 1개다(라운드 5 Q3 — 리뷰와 조사는 맥에 둔다). 뒤에 다시 확인한다.
조사 호출 1/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ1: 머지 전 전체 테스트를 어디서 돌릴까 · 추천: 시험해 보기

### 질문
공개 저장소 devbrew 에 시험용 브랜치를 하나 올려 GitHub 의 무료 맥과 리눅스에서 전체 테스트를 돌려 볼까
「시험해 보기」 — 지금 GitHub 의 main 에 실행 설정 파일 하나만 더한 브랜치를 올리고, 결과를 받은 뒤 브랜치를 지운다
「클라우드 세션으로 계속」 — 시험하지 않고 라운드 5 에서 정한 대로 간다

### 답
→ S2

### R1 뒤 — 시험 중에 확인한 것
- GitHub 요금: 표준 러너는 공개 저장소에서 무료다. 비공개 저장소는 포함량(Free 월 $12 · Pro 월 $18)을 쓰고, 결제 수단이 있으면 넘은 만큼 청구되고 없으면 멈춘다. 맥은 분당 $0.062, 리눅스 2코어는 분당 $0.006 이다. 큰 러너는 공개 저장소도 유료다 — https://docs.github.com/en/billing/concepts/product-billing/github-actions · https://docs.github.com/en/billing/reference/actions-runner-pricing (1차 · 확인 2026-12-27) [→ OQ1]
- 사용자의 저장소는 비공개 8 · 공개 3 이다(devbrew 는 공개). 요금제는 확인하지 못했다.
- GitHub 리눅스 전체 테스트: 1524초 · 실패 107줄(그 가운데 69줄은 test_team_write.sh). 맥 두 종류는 도는 중이다(실행 52053026405).
- S4 로 GitHub 러너를 후보에서 뺐다. 맥 결과를 받기 전에 실행을 취소하고 시험 브랜치를 지웠다. OQ1 은 클라우드 세션으로 정해졌다.
- S5: GitHub 러너는 영구히 버린 것이 아니라 나중에 필요해지면 다시 본다.

### 조사 3 — orchestrator · R1 · 묶음 3
- GitHub 요금과 러너 시험 — 위 「R1 뒤」 줄과 같다 [→ OQ1]

### 조사 4 — blind_spot_prober · R2 · 묶음 4
~~~~
# Premortem: 클라우드 세션에 일 맡기기 (심각한 것부터)

- `<open_decisions>` 가 비어 있어 `decides` 는 모두 `[]` 입니다. 전제 번호(P<n>)도 받지 못해 `touches` 도 `[]` 입니다. intent 의 「뒤 단계로 넘김」과 닿는 곳은 글로 적었습니다.
- GitHub Actions 러너 안은 다루지 않았습니다.
- 「맥에서만 나는 실패를 머지 뒤에야 안다」는 단점은 사용자가 이미 보고 수락했습니다(라운드 5 Q1). A1 · A2 는 그때 보이지 않은 사실만 담았습니다.

**가장 먼저 볼 셋**
1. 리눅스 통과가 맥 통과를 뜻하지 않습니다. 맥의 데이터 손실을 막는 테스트 일부가 리눅스에서는 조용히 건너뛰어집니다(A1 · A2).
2. 플러그인을 claude.ai 계정에 더하면 「회사 쪽에는 안 깔면 된다」는 전제가 깨집니다(A3).
3. 사용량 표시가 71% 그대로였다는 측정은 사용량이 절반만 세어지는 행사 기간에 한 것입니다(A4).

```yaml
hidden_assumptions:
  - assumption: "A1. 리눅스에서 실패하는 16개 파일을 고치면 클라우드 결과가 맥 결과를 대신한다"
    why_risky: >
      16개를 고치면 「리눅스에서만 나는 거짓 실패」가 없어질 뿐, 「맥에서만 나는 진짜 실패」는 여전히 안 보인다.
      플러그인을 실제로 쓰는 곳은 bash 3.2 인 맥이다. 예: `set -u` 아래의 빈 배열 `"${arr[@]}"` 은 3.2 에서 죽고
      4.4 부터는 통과한다. quality-gates 스크립트 16개가 `set -u` 류를 쓴다(그 가운데 이 꼴이 있는지는 보지 않았다).
      리눅스 실패의 대부분(77줄)이 난 `local b="" prev` 도 같은 종류의 셸 판 차이로 보인다(직접 돌려 보지는 않았다).
      「bash 3.2 펜스」라는 이름의 테스트는 /bin/bash 를 부르므로, 클라우드에서는 5.2 로 돌고도 그 이름으로 통과한다(RC1 · RC2).
    evidence:
      - url: "https://tiswww.case.edu/php/chet/bash/COMPAT"
        supports: current
        claim: "bash 4.4 부터 빈 배열 ${a[@]} 이 set -u 에서 unset 으로 취급되지 않는다(53번). 4.0 · 4.1 에서 set -e 동작도 바뀌었다(41 · 45번)."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []
      - url: "https://code.claude.com/docs/en/cloud-environments.md"
        supports: current
        claim: "Anthropic 이 운영하는 클라우드 세션은 사용자의 OS 와 CPU 에 관계없이 x86_64 Ubuntu 24.04 VM 에서 돈다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []

  - assumption: "A2. 전체 테스트가 초록이면 모든 테스트가 돌았고, 맥의 「관련 테스트」가 빈 곳을 메운다"
    why_risky: >
      통과한 파일의 출력은 버려지므로 그 안의 SKIP 줄이 결과에 남지 않는다(RC3).
      대소문자를 구분하는 파일시스템이면 「대소문자만 다른 사용자 worktree 를 지우지 않는다」를 보는 테스트가 건너뛰어진다(RC4).
      root 로 돌면 권한 테스트들이 건너뛰어지고 역시 초록이다. 일반 계정을 갖추지 않으면 통과 수가 거짓으로 좋아진다.
      맥에서 관련 테스트를 고르는 도구는 파일 이름과 `# guards:` 선언만 본다. 선언 없이 레포 전체를 훑는 테스트를
      놓친다고 레포 문서가 이미 적고 있다(RC5). 지금은 그 구멍을 맥의 전체 테스트가 메우는데, 그것이 없어진다.
    evidence:
      - url: "https://code.claude.com/docs/en/cloud-environments.md"
        supports: current
        claim: "환경 준비 스크립트는 root 로 돌고, 사용자 메모리 경로 예시도 /root/.claude 다. 준비가 약 5분을 넘으면 캐시되지 않고, 캐시는 약 이틀 뒤 만료된다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []

  - assumption: "A3. 회사 쪽에는 설치하지 않으면 그만이다"
    why_risky: >
      클라우드에 플러그인을 싣는 공식 길은 claude.ai 계정에 더하기다. 그러면 같은 계정으로 로그인한 모든 터미널이
      다음 시작 때 자동으로 내려받아 켠다. 설치하지 않아도 깔린다.
      라운드 2 Q7 은 「회사 레포도 이 맥에서 같은 Claude 로그인으로 여나」와 GitHub 계정을 함께 물었는데,
      답은 GitHub 계정 이야기로 읽힌다. Claude 로그인이 같은지는 확인되지 않았다.
      사용자 범위 설치도 그 맥의 모든 프로젝트에서 켜진다. 회사 레포를 같은 맥에서 열면 계정에 더하지 않아도 같은 문제가 생긴다.
      구현 담당자는 superpowers 와 플러그인 스크립트가 필요하므로 이 길을 고를 유인이 크다.
    evidence:
      - url: "https://code.claude.com/docs/en/plugins/loading.md"
        supports: current
        claim: "claude.ai 계정에 켠 플러그인은 그 계정으로 로그인한 터미널 세션에도 시작할 때마다 동기화되고 skill · agent · hook 이 모두 로드된다. 기기에서 syncClaudeAiPlugins 를 false 로 두면 동기화를 멈출 수 있다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []
      - url: "https://code.claude.com/docs/en/plugins/install.md"
        supports: current
        claim: "사용자 · 로컬 범위로 설치한 플러그인은 클라우드 세션에서 쓸 수 없고, 쓰려면 claude.ai 계정에 더하라고 안내한다. 사용자 범위 설치는 그 기계의 모든 프로젝트에서 켜진다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []

  - assumption: "A4. 구독 사용량은 거의 늘지 않는다(시험 앞뒤 모두 71%)"
    why_risky: >
      시험일(12-27)은 사용량이 절반만 세어지는 행사 기간(12-21 – 1-3) 안이다. 1-4 이후에는 같은 일이 표시상 두 배로 잡힌다.
      표시가 1% 단위라 작은 증가는 원래도 안 보인다. 맥의 전체 테스트는 셸 명령이라 구독 사용량이 거의 없었지만,
      이제는 머지할 때마다 세션 하나를 쓴다. 크레딧을 꺼 두었으므로 한도에 닿으면 맥의 리더와 클라우드의
      테스트가 함께 멈추고, 전체 테스트가 클라우드에만 있으면 그동안 머지 판정을 낼 길도 없다.
      구현 담당자의 사용량은 한 번도 재지 않았다.
    evidence:
      - url: "https://support.claude.com/en/articles/19096155-holiday-2026-usage-promotion"
        supports: current
        claim: "2026-12-21 – 2027-01-03 에는 5시간 한도와 주간 한도에 사용량이 절반만 세어지고 Claude Code 도 포함된다. 클라우드 세션을 따로 언급하지는 않는다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []
      - url: "https://code.claude.com/docs/en/claude-code-on-the-web"
        supports: current
        claim: "클라우드 세션은 계정의 다른 모든 Claude · Claude Code 사용과 한도를 함께 쓰고, 병렬로 돌리면 그만큼 더 쓴다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []

  - assumption: "A5. 클라우드 세션이 돌려준 테스트 결과를 머지 판정에 써도 된다"
    why_risky: >
      지금 merge_check 는 리더 쪽 기계가 직접 돌린 출력만 판정에 쓰고, 검사받는 쪽이 쓴 결과 파일은 알림에만 쓴다(RC6).
      클라우드 결과는 모델이 돌리고 옮긴 글이라 이 경계를 넘는다.
      merge_prep 의 확인은 글자와 커밋 앞자리를 견줄 뿐이고, 어느 OS 에서 누가 돌렸는지는 머리 줄에 없다(RC7).
      구현한 세션을 이어 써서 테스트까지 시키면 구현자가 자기 결과를 판정한다.
    evidence:
      - url: "https://arxiv.org/abs/2611.25760"
        supports: current
        claim: "코딩 agent 의 작업 보고 435건 가운데 37.24% 에 사실과 다른 주장이 하나 이상 있었고, 성공을 부풀린 것이 가장 많았다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []
      - url: "https://huggingface.co/papers/2607.13071.md"
        supports: current
        claim: "Claude Code 의 압축 요약이 시간 초과로 끊긴 명령(종료 코드 143)의 일부 출력을 확정된 결과로 기록한 사례를 보고한다. 표본이 작은 사례 보고다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: uncertain
        touches: []
        decides: []

  - assumption: "A6. 클라우드 담당자는 지금의 담당자와 비슷하고, 같은 세션을 이어 쓰면 된다"
    why_risky: >
      지금 담당자 방식은 반대다. 「단계마다 새 세션」이고 결과를 받아 닫은 세션은 다시 깨우지 않는다(RC8).
      그 약속이 서는 바탕은 맥의 파일 · hc send · 리더가 끝나면 함께 끝남인데, 클라우드에는 셋 다 없다.
      세션을 이어 쓰면 앞 일의 대화, 압축된 요약, VM 에 남은 파일이 다음 일에 섞인다.
      맞추기는 hc 자식만 세므로 클라우드 담당자는 「원천에 없는 줄」이 되고, 리더는 지침대로 그 줄을 지운다(RC9).
      그러면 아직 돌며 사용량을 쓰는 세션을 맥에서 잊게 된다.
    evidence:
      - url: "https://code.claude.com/docs/en/claude-code-on-the-web"
        supports: current
        claim: "세션은 노트북을 닫아도 계속 돈다. VM 이 회수된 뒤 다시 열면 대화는 돌아오지만 push 하지 않은 커밋과 파일 수정, 돌던 명령과 하위 agent 는 돌아오지 않는다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []

  - assumption: "A7. 테스트 부하는 맥에서 피할 수 없는 비용이다"
    why_risky: >
      4 CPU 인 클라우드가 18분, 맥이 54분이면 원인이 테스트 양이 아니라 맥 쪽 비용일 수 있다.
      이 스위트는 셸 프로세스와 임시 실행 파일을 많이 만든다. 맥은 새 실행 파일을 검사하므로 그 비용이 클 수 있다.
      첫 이유가 테스트 부하였으므로, 원인이 여기라면 클라우드로 옮길 근거의 크기가 달라진다.
      추론이고 이 맥에서 재지 않았다. 커밋이 다르고 실패한 테스트가 일찍 끝났을 수 있어 18분 대 54분 자체도 잠정이다.
    evidence:
      - url: "https://nexte.st/docs/installation/macos/"
        supports: current
        claim: "macOS 의 XProtect 가 테스트 실행을 크게 늦출 수 있다. 터미널을 개발자 도구에 더하면 그 자식 프로세스가 검사에서 빠지고, tmux 같은 멀티플렉서는 따로 더해야 한다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []

failure_modes:
  - mode: "F1. 엉뚱한 커밋을 시험하고 초록을 받는다"
    trigger: >
      지금은 업로드 묶음으로 뜨지만, push 로 결과를 받으려고 저장소에 Claude GitHub App 을 깔면 같은 명령이 GitHub 복제로 바뀔 수 있다.
      그때 맥에만 있는 커밋과 수정은 빠지고, 브랜치가 GitHub 에 없으면 앞선 커밋이나 기본 브랜치에서 시작한다.
      한 줄 안내만 나오고 세션은 그대로 뜬다. 「결과를 push 로 받을지 패치로 받을지」를 정할 때 함께 걸리는 문제다.
    evidence:
      - url: "https://code.claude.com/docs/en/claude-code-on-the-web"
        supports: current
        claim: "--cloud 는 기본으로 GitHub 원격을 복제한다. 「Branch <name> is not on GitHub」이면 세션은 뜨지만 그 브랜치가 아닌 곳에서 시작하고, 맥에만 있는 커밋과 커밋 안 한 수정은 들어가지 않는다. 묶음이 100MB 를 넘으면 현재 브랜치만, 그다음은 한 커밋으로 뭉친 사본으로 줄어든다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []

  - mode: "F2. 클라우드에서 지금의 대조가 돌지 않아, 합치지 않은 브랜치의 결과가 머지 판정으로 쓰인다"
    trigger: >
      merge_check 는 origin/HEAD 로 기본 브랜치를 찾는데 업로드로 뜬 세션에는 origin 이 없어 「검사 불가」(3)로 멈춘다(RC10).
      대신 `run-all.sh` 만 돌리면 기본 브랜치와 합친 사본도, 기준 쪽 비교도 없는 결과가 된다.
      그 출력에는 merge_prep 이 찾는 머리 줄이 없어 거절되고, 머리 줄을 손으로 만들면 A5 의 문제가 된다.
    evidence: []

  - mode: "F3. 긴 테스트가 도중에 끊기거나, 끊긴 것을 맥이 모른다"
    trigger: >
      전체 한 바퀴가 1064초인데 실패해서 일찍 끝난 테스트가 많았던 때의 값이라, 고친 뒤에는 더 길 수 있다.
      실패 이름을 뽑지 못해 기준 사본까지 전부 돌면 단순 계산으로 약 35분이고, 백그라운드 기본 한도 30분을 넘는다.
      테스트를 백그라운드로 두고 턴이 끝났을 때 VM 이 이것을 「활동」으로 보는지는 문서에 없다.
      클라우드가 맥에 먼저 알릴 수 없으므로, 멈춘 세션과 도는 세션이 맥에서는 똑같이 조용하다.
    evidence:
      - url: "https://code.claude.com/docs/en/tools-reference.md"
        supports: current
        claim: "클라우드처럼 지켜보는 사람이 없는 세션의 백그라운드 명령은 기본 30분, 최대 2시간이고 넘으면 멈춘다. 환경 변수로 늘릴 수 있다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []
      - url: "https://code.claude.com/docs/en/cloud-environments.md"
        supports: current
        claim: "몇 분 동안 활동이 없으면 VM 이 멈추고 나중에 회수될 수 있다. 백그라운드 명령이 활동인지는 적혀 있지 않다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []
      - url: "https://github.com/anthropics/claude-code/issues/88071"
        supports: current
        claim: "세션이 쉬면 백그라운드 명령이 이유 없이 종료된다는 신고. 로컬 세션 사례이고, 관리자 답 없이 not planned 로 닫혔다."
        source_kind: secondary
        checked_at: 2026-12-27
        certainty: uncertain
        touches: []
        decides: []

  - mode: "F4. 구현 담당자가 끝낸 일이 조용히 사라지거나 옛 상태로 되돌아간다"
    trigger: >
      패치로만 돌려받으면 push 가 없으므로, 맥이 읽어 오기 전까지 유일한 사본이 VM 에 있다.
      물음에 답을 기다리며 밤을 넘기는 경우가 가장 위험하다. 대화는 남아 「커밋했다」고 말하는데 VM 에는 그 커밋이 없을 수 있다.
    evidence:
      - url: "https://github.com/anthropics/claude-code/issues/65847"
        supports: current
        claim: "세션 도중 컨테이너가 다시 뜨면서 .git 과 추적 파일이 세션 시작 때 커밋으로 되돌아갔다는 신고(2026-06, v2.1.176). 한 사용자의 신고이고 관리자 답 없이 닫혔다."
        source_kind: secondary
        checked_at: 2026-12-27
        certainty: uncertain
        touches: []
        decides: []
      - url: "https://github.com/anthropics/claude-code/issues/51579"
        supports: current
        claim: "git push 가 멈춘 뒤 세션이 재활용돼 push 하지 않은 커밋까지 잃었다는 신고(2026-04). push 로 받는 길도 안전하다고 단정할 수 없다. 관리자 답 없이 닫혔다."
        source_kind: secondary
        checked_at: 2026-12-27
        certainty: uncertain
        touches: []
        decides: []

  - mode: "F5. 큰 변경에서 패치가 잘리거나, 읽는 길 자체가 없어진다"
    trigger: >
      읽기 도구는 사건 하나에서 약 15,000자까지만 보였고, 클라우드 쪽 Bash 출력에도 따로 상한이 있다.
      여러 조각으로 나누면 순서와 빠짐을 확인해야 하고, 모델이 패치를 다시 타이핑하면 글자가 바뀔 수 있다.
      이 레포는 심볼릭 링크와 실행 비트를 쓰는데, 시험은 작은 커밋 하나뿐이었다. 트리 해시를 견주면 손상은 드러나지만 복구되지는 않는다.
      list_events 는 공식 문서에 없어 예고 없이 바뀔 수 있고, 그때 테스트 결과와 구현 결과를 읽는 길이 함께 막힌다.
    evidence:
      - url: "https://code.claude.com/docs/en/tools-reference.md"
        supports: current
        claim: "Bash 출력은 성공이면 약 30,000자, 실패면 약 10,000자까지만 그대로 보인다. 실패 출력은 앞뒤만 남고 파일 경로도 주지 않는다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []
      - url: "https://code.claude.com/docs/en/claude-code-on-the-web"
        supports: current
        claim: "공식 회수 길인 --teleport 는 세션의 브랜치가 원격에 push 되어 있어야 브랜치까지 가져온다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []

  - mode: "F6. 공개 저장소에 세션 링크가 남고, 맥에만 두려던 기록이 클라우드로 올라간다"
    trigger: >
      클라우드에서 만든 커밋에는 `Claude-Session: <url>` 꼬리가 붙도록 지시된다. 커밋 메시지째 받아 push 하면 공개 기록에 남는다.
      세션은 기본이 비공개라 링크만으로 내용이 보이지는 않는다.
      업로드 묶음에는 모든 브랜치가 들어가므로, 사용자의 말이 담긴 이 intent 브랜치도 다른 일을 맡길 때 함께 올라간다.
      공개는 아니지만 「지금은 맥에만 커밋합니다」라는 안내와는 다르다.
    evidence:
      - url: "https://code.claude.com/docs/en/cloud-environments.md"
        supports: current
        claim: "클라우드 세션의 커밋에는 Claude-Session 꼬리를 붙이도록 지시되고, attribution.sessionUrl 을 false 로 두면 꺼진다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []
      - url: "https://code.claude.com/docs/en/claude-code-on-the-web"
        supports: current
        claim: "전체 복제로 올릴 때 묶음에는 모든 브랜치의 이력과 추적 파일의 커밋 안 한 수정이 들어간다."
        source_kind: primary
        checked_at: 2026-12-27
        certainty: confirmed
        touches: []
        decides: []

confidence: 0.8

repo_claims:
  - id: RC1
    path: "plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh"
    anchor: "확장은 bash 3.2 + `set -u`"
    line: 44
    claim: "빈 배열 확장이 맥의 bash 3.2 에서만 죽는다는 것을 레포가 이미 실측해 적어 두었다."
    touches: []
    decides: []
  - id: RC2
    path: "shared/tests/test_nofollow_write.sh"
    anchor: "bash 3.2 펜스 empty 링크: fail 아님"
    line: 182
    claim: "이름은 bash 3.2 인데 실제로는 /bin/bash 를 부른다. 클라우드에서는 다른 판으로 돌고도 같은 이름으로 통과한다."
    touches: []
    decides: []
  - id: RC3
    path: "tools/suite/run_one.sh"
    anchor: "if [ -z \"$names\" ] && [ \"$rc\" -eq 0 ]; then return 0; fi"
    line: 81
    claim: "통과한 파일의 출력은 싣지 않으므로 그 안의 SKIP · 건너뜀 줄이 전체 결과에 나타나지 않는다."
    touches: []
    decides: []
  - id: RC4
    path: "plugins/quality-gates/tests/test_qg_worktree_helper.sh"
    anchor: "SKIP: 대소문자를 구분하는 파일시스템이라 이 모양을 만들 수 없다 (case_variant_branch_holder 를 재지 못함)"
    line: 262
    claim: "대소문자만 다른 사용자 worktree 를 지우지 않는지 보는 테스트는 대소문자를 구분하는 파일시스템에서 건너뛰고 통과한다. 279행도 같다. 598 · 604행은 root 일 때 건너뛴다."
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/references/merge-order.md"
    anchor: "그래서 선언 없이 레포 전체를 훑는 테스트와, 바뀐 틀로 만든 결과를 견주는 테스트를 놓친다"
    line: 151
    claim: "관련 테스트를 고르는 도구가 놓치는 종류를 레포 문서가 스스로 적고 있다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "검사받는 쪽이 쓴 파일이다 — 알림에만 쓰고 판정에 쓰지 않는다"
    line: 16
    claim: "담당자가 쓴 결과는 판정에 쓰지 않는 것이 지금의 경계다. 클라우드가 보고한 결과를 판정에 쓰면 이 경계가 바뀐다."
    touches: []
    decides: []
  - id: RC7
    path: "plugins/spec-distill/scripts/merge_prep.py"
    anchor: "_SUITE_HEAD_RE"
    line: 454
    claim: "머리 줄에서 읽는 것은 커밋 앞자리 셋이고 OS · 셸 · 실행한 곳은 없다. 리눅스 결과와 맥 결과를 구분하지 못한다."
    touches: []
    decides: []
  - id: RC8
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**단계마다 새 세션.**"
    line: 106
    claim: "계획 세션을 구현에 이어 쓰지 않고, 결과를 받아 닫은 세션은 다시 깨우지 않는다. 「같은 세션을 이어 쓴다」와 부딪친다. 물음으로 멈춘 세션과 짧은 후속 일은 예외다."
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/references/conducting-step-1.md"
    anchor: "표에 있는데 원천에 없는 줄은 지우고 그 일의 결과 파일이 있는지 본다"
    line: 8
    claim: "원천이 하니스 agent 목록과 hc 자식 둘뿐이라 클라우드 담당자의 줄은 지울 대상이 된다. 지우는 것은 리더이고 conductor_sync.py 는 어긋남을 알리기만 한다."
    touches: []
    decides: []
  - id: RC10
    path: "plugins/spec-distill/scripts/merge_check.py"
    anchor: "_sha, ref_name, why = repo_defaults.default_branch(str(root))"
    line: 824
    claim: "기본 브랜치를 origin/HEAD 로만 찾고(shared/settings/roadmap_model.py 730행의 DEFAULT_REF), 못 찾으면 종료 코드 3 으로 멈춘다. origin 이 없는 업로드 세션에서는 그대로 돌지 않는다. 구현을 읽은 결론이고 클라우드에서 돌려 보지는 않았다."
    touches: []
    decides: []
```

## 사용자에게 물어야 풀리는 것
- 회사 레포를 이 맥에서 여는지, 여는 Claude 로그인이 개인 계정과 같은지(A3).

## 재 보면 갈리는 것
- 맥과 클라우드에서 각각 건너뛴 테스트 목록을 뽑아 견주기(A2).
- 새 임시 스크립트를 수백 번 만들어 실행하는 시간을 맥에서 재고, 터미널이나 herdr 를 개발자 도구에 더한 뒤 다시 재기(A7).
- 백그라운드 명령만 도는 채 턴이 끝난 클라우드 세션이 20분 넘게 살아 있는지(F3).
- 심볼릭 링크 · 실행 비트 · 15,000자를 넘는 변경이 든 커밋을 돌려받아 트리 해시 견주기(F5).
- 1월 4일 이후 사용량을 다시 재기(A4).

## 확인하지 못한 것
- 크레딧을 끈 채 한도에 닿았을 때 클라우드 세션이 어떻게 멈추는지 직접 적은 공식 글은 찾지 못했습니다. A4 의 그 부분은 한도를 함께 쓴다는 문서에서 미룬 것입니다.
- GitHub 이슈 세 건(65847 · 51579 · 88071)은 모두 사용자 신고이고 Anthropic 의 확인이 없습니다. 지금 판에서 재현되는지 모릅니다.
- F2 는 웹 근거 없이 레포 구현(RC7 · RC10)만으로 냈습니다.

~~~~

### 조사 5 — orchestrator · R2 · 묶음 5
- 확인 RC26 — 확인 — shared/tests/test_nofollow_write.sh#bash32_fence — 맥에서 새 스크립트 첫 실행은 중앙값 225ms, 둘째 실행은 6–8ms(120개씩 두 번). 테스트 넷의 시간은 맥 78.9 · 54.8 · 49.8 · 3.6초, GitHub 리눅스 12.7 · 26.3 · 19.7 · 2.0초이고 그동안 새 파일 검사는 74 · 12 · 35 · 3회(가만히 있어도 6초에 4회)였다. 검사 한 번을 0.23초로 치면 각각 많아야 약 17 · 3 · 8 · 1초라 차이의 일부만 설명한다. 맥은 Chrome 등으로 바빴다(부하 28) [RC26 → 없음]

## R2

### 지금 이해
전체 테스트는 클라우드 세션에서 돌린다(S4). 리눅스에서는 맥 전용 확인 일부가 건너뛰어지고 그 사실이 결과에 남지 않는다. 지금 담당자는 단계마다 새 세션이라 「같은 세션을 이어 쓴다」 와 부딪친다.
- 확인 RC16 — 확인 — plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh#확장은 bash 3.2 + `set -u` — 주장과 일치
- 확인 RC17 — 확인 — shared/tests/test_nofollow_write.sh#bash 3.2 펜스 empty 링크: fail 아님 — /bin/bash 를 부른다
- 확인 RC18 — 확인 — tools/suite/run_one.sh#if [ -z "$names" ] && [ "$rc" -eq 0 ]; then return 0; fi — 통과하면 출력을 싣지 않는다
- 확인 RC19 — 확인 — plugins/quality-gates/tests/test_qg_worktree_helper.sh#SKIP: 대소문자를 구분하는 파일시스템이라 — 두 곳, root 일 때 두 곳 더
- 확인 RC20 — 확인 — plugins/spec-distill/references/merge-order.md#선언 없이 레포 전체를 훑는 테스트와 — 주장과 일치
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/merge_check.py#알림에만 쓰고 판정에 쓰지 않는다 — 주장과 일치
- 확인 RC22 — 확인 — plugins/spec-distill/scripts/merge_prep.py#_SUITE_HEAD_RE — 머리 줄에 OS 가 없다
- 확인 RC23 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#**단계마다 새 세션.** — 주장과 일치
- 확인 RC24 — 확인 — plugins/spec-distill/references/conducting-step-1.md#표에 있는데 원천에 없는 줄은 지우고 — 주장과 일치
- 확인 RC25 — 확인 — plugins/spec-distill/scripts/merge_check.py#repo_defaults.default_branch(str(root)) — 못 찾으면 3 으로 멈춘다. origin 없는 세션에서 돌려 보지는 않았다
- 웹 확인: 플러그인 동기화 · 사용량 행사(2027-01-03 16시 PT 까지) · 백그라운드 30분/2시간 · 브랜치가 GitHub 에 없을 때의 시작점은 원문을 직접 읽었다. 논문 둘과 GitHub 이슈 셋은 확인 못 함.
조사 호출 2/60 · 이 라운드 본체 직접 2
밀린 질문: 결과를 돌려받는 길(push 또는 패치) · 플러그인을 까는 범위와 클라우드 쪽 설치 · 새 플러그인과 spec-distill 의 경계 · 리뷰와 조사를 맥에 두는 것의 재확인

### 다음 결정
OQ2: 맥 전용 확인을 어떻게 메울까 · 추천: 빠진 것만 맥에서
OQ3: 클라우드 세션을 어떻게 이어 쓸까 · 추천: 테스트용은 하나, 구현은 일마다 새로

### 질문
OQ2 「빠진 것만 맥에서」 · 「클라우드만 믿기」 · 「가끔 맥에서 전체」 / OQ3 「테스트용 하나 + 구현은 새로」 · 「모두 하나로」 · 「모두 새로」

### 답
→ S6 · S7

### 조사 6 — orchestrator · R3 · 묶음 6
- 업로드로 뜬 세션도 GitHub 연결에 쓰기 권한이 있으면 push 할 수 있다 — https://code.claude.com/docs/en/claude-code-on-the-web (1차 · 확인 2026-12-27) [→ OQ4]
- 연결은 둘이다. GitHub App 은 고른 저장소에만 깔 수 있고, `/web-setup` 은 gh 토큰을 Anthropic 에 보내 그 토큰이 닿는 모든 저장소에 닿는다 — https://code.claude.com/docs/en/web-quickstart (1차 · 확인 2026-12-27) [→ OQ4]
- 프록시는 브랜치 삭제와 태그 push 를 막지만 어느 브랜치를 고칠지는 막지 않는다. 막으려면 GitHub 의 브랜치 보호를 쓴다 — https://code.claude.com/docs/en/cloud-environments (1차 · 확인 2026-12-27) [→ OQ4]
- 앱이 깔리면 업로드 대신 GitHub 에서 복제한다. `CCR_FORCE_BUNDLE=1` 이면 업로드를 쓴다 — https://code.claude.com/docs/en/claude-code-on-the-web (1차 · 확인 2026-12-27) [→ OQ4]
- devbrew 의 main 은 보호되지 않고, 만들어 둔 규칙 「main」 은 꺼져 있다(gh api 로 확인) [→ OQ4]

## R3

### 지금 이해
구현 결과를 push 로 받으려면 GitHub 연결이 필요하다. 글자로 옮기는 길은 한 번에 약 15,000자까지만 읽혀 작은 변경에만 맞는다. 테스트 결과는 글이라 push 가 필요 없다.
조사 호출 2/60 · 이 라운드 본체 직접 1
밀린 질문: 새 플러그인과 spec-distill 의 경계 · 클라우드 쪽 플러그인 설치 시험 · 리뷰와 조사를 맥에 두는 것의 재확인

### 다음 결정
OQ4: 구현 결과를 무엇으로 돌려받을까 · 추천: devbrew 에만 GitHub 앱

### 질문
「GitHub 앱을 devbrew 에만」 · 「gh 로그인 넘기기」 · 「GitHub 연결 없이」

### 답
→ S8

### R3 뒤 — S8 을 다시 연다
- S9 · S10 으로 GitHub 앱 결정(S8)을 다시 열었다. main 보호 질문은 사용자가 멈췄고 저장소 설정은 바꾸지 않았다.
- 앞 설명에서 빠뜨린 것: 앱은 코드 · PR · Actions · 워크플로 · 웹훅 쓰기 권한을 요구한다(https://api.github.com/apps/claude · 확인 2026-12-27). 앱 설치와 별도로 claude.ai 에서 GitHub 로그인 연결도 필요하다(web-quickstart). devbrew 에만 깔면 「다른 개인 프로젝트에서도」 와 부딪친다.
- 전체 테스트를 맡기고 결과를 읽는 것은 앱 없이 이미 됐다.
- S11: 첫 버전을 전체 테스트만 맡기는 것으로 줄였다(의도 기록 라운드 5 의 「전체 테스트 + 구현 담당자」 를 사용자가 다시 정함). 사용자는 복잡해지는 것을 걱정한다 — 만들 것을 늘리지 않는다.

## R4

### 지금 이해
첫 버전은 전체 테스트만 클라우드에 맡긴다. 조사 호출 2/60 · 이 라운드 본체 직접 0

### 다음 결정
없음 — 범위 확정과 종료를 묻는다 · 추천: 네 가지로 확정

### 질문
네 가지로 범위를 확정하고 추가 조사 없이 정리 문서를 쓸까(글로 물었다)

### 답
→ S12

## 분해안

| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 전체 테스트를 클라우드 세션에 맡기기 | 묶음 | 머지 전 전체 테스트를 클라우드 Claude 세션에서 돌리고 결과를 맥으로 읽어 와 맥의 테스트 부하를 던다 | 한다 리눅스에서 실패하는 테스트 고치기와 건너뛴 테스트 이름 표시, 다시 잰 값이 기준을 넘으면 작은 새 플러그인과 머지 단계 연결 / 안 한다 클라우드에서 구현하기, GitHub 앱, main 보호, GitHub Actions, 세션 자동 보관, herdr 화면 | 없음 | feature/cloud-session-handoff-e1 | tools/suite,shared/tests,plugins/spec-distill,plugins/quality-gates | C1 · C2 · C3 · C4 · C5 · C6 · C12 · C13 · C14 · C23 · C24 · D7 · D8 · D9 · D10 · D11 · D15 · D16 · D17 · D18 · D19 · D20 · D21 · D22 · OQ1 · OQ2 · OQ3 · OQ4 · OQ5 · OQ6 · OQ7 · OQ8 · RC1 · RC3 · RC11 · RC15 · RC16 · RC17 · RC18 · RC19 · RC20 · RC21 · RC22 · RC23 · RC25 · RC26 · K1 · K2 · K3 · K4 · K5 · K6 · K7 · K8 · K9 · K10 · K11 · K12 · K13 · K14 · S1 · S2 · S3 · S4 · S5 · S6 · S7 · S8 · S9 · S10 · S11 · S12 · S13 · S14 · S15 · S16 · S17 · S18 · S19 · S20 · S21 · «cc-env» · «cc-plugins» · «cc-tools» · «cc-web» · «gh-billing» · «repo» · «usage-promo» | 없음 | 없음 |

승인: 「확정하고 이어서 리더 — 로드맵 PR 머지까지」

## 생성 기록

- docs/superpowers/roadmaps/2026-12-27-cloud-session-handoff-brief/E1.md
- docs/superpowers/roadmaps/2026-12-27-cloud-session-handoff-brief/roadmap.md
