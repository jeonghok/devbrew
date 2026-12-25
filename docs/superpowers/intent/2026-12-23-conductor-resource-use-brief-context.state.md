---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-23-conductor-resource-use-intent.md
session_id: 4e87235c-ec33-4fde-bbec-3960f7128a0c
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "@S1", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "@S4", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "검토 — steelman 0건(§5) · 부딪친 앞 결정은 근거를 보이고 다시 물음 @S2 @S3", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "@S4 @S9 @S10", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "@S7 @S11 @S13", reopened: 0, reopen_log: []}
  derived:
    - {name: prior_decisions, rationale: "12-09 · 12-10 의 사용자 결정 셋을 뒤집는지", status: closed, evidence: "@S2 @S3", reopened: 0, reopen_log: []}
    - {name: owner_and_liveness, rationale: "만든 쪽마다 지울 주인과, 끝났는지의 판정", status: closed, evidence: "@S4", reopened: 0, reopen_log: []}
    - {name: waste_metric, rationale: "낭비를 무엇으로 재고 agent 이어 부르기를 어떻게 볼지", status: closed, evidence: "@S6 @S8", reopened: 0, reopen_log: []}
    - {name: internal_research, rationale: "레포 주장이 나왔다", status: closed, evidence: "@S7 @S9", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 0, repo_researcher: 2, open_researcher: 1}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage-mapper, round: 1, batch: 1, changed: [OQ1, OQ2, OQ3], opened: [], summary: "앞 사용자 결정 셋과의 충돌 · 끝남 판정 원천 없음 · 비용은 캐시 쓰기 몫이 큼"}
    - {n: 2, device: repo-researcher, round: 1, batch: 1, changed: [OQ1, OQ2], opened: [], summary: "만드는 자리마다 지우는 자리와 새는 경우"}
    - {n: 3, device: open-researcher, round: 1, batch: 1, changed: [OQ1, OQ2], opened: [], summary: "하니스가 30일 지난 agent worktree 를 거둠 · 위치 설정은 훅뿐"}
    - {n: 4, device: orchestrator, round: 1, batch: 2, changed: [OQ1], opened: [], summary: "V1 확인 · 나이 · 장부 누락 측정"}
    - {n: 5, device: orchestrator, round: 2, batch: 3, changed: [OQ3], opened: [], summary: "비용의 57% 가 본 세션, 그 절반이 지휘. 73% 가 맥락 20만 넘은 응답"}
    - {n: 6, device: blind-spot-prober, round: 2, batch: 4, changed: [OQ1, OQ2, OQ3], opened: [], summary: "한 층에 모으면 qg 이름이 겹쳐 서로 지움 · 살아 있음 판정 불가 · qg 결과가 무시 파일로 워크트리 안에 있음"}
    - {n: 7, device: orchestrator, round: 2, batch: 5, changed: [OQ2, OQ3], opened: [], summary: "V1 확인 — 이름 겹침 실측, 재시작을 권한 앞 사용자 말 확인"}
    - {n: 8, device: orchestrator, round: 3, batch: 6, changed: [OQ3], opened: [], summary: "비용을 겹침 빼고 다시 셈 — 지휘 22% · 리뷰 agent 28%. 비우고 잇기 안내는 이미 있으나 거의 나오지 않음"}
    - {n: 9, device: orchestrator, round: 4, batch: 7, changed: [OQ3], opened: [], summary: "끊기 좋은 자리 99번 중 87번 아무 말 없음 — 조건보다 지시서를 읽지 않은 것이 큼. 리뷰어는 같은 변경분을 따로 읽음"}
    - {n: 10, device: repo-researcher, round: 4, batch: 8, changed: [OQ3, OQ4], opened: [], summary: "qg 리뷰어 구성은 qg 다시 짜기 E5 의 몫 · 비용은 묶음 수와 함께 오르고 큰 파일은 거의 계획 · 설계 문서"}
    - {n: 11, device: orchestrator, round: 4, batch: 9, changed: [OQ2, OQ3], opened: [], summary: "V1 확인 · 범용 리뷰의 종류별 비용 · qg 사본을 안쪽에 두면 함께 지워짐"}
    - {n: 12, device: orchestrator, round: 6, batch: 10, changed: [OQ1, OQ2, OQ4], opened: [], summary: "agent 워크트리가 남는 원인 둘을 실험으로 확인 · 한 층에 만들기가 지금은 막히지 않음 · 겹치는 에픽의 상태"}
  saturation_log:
    - {k: 1, round: 5, verdict: not_saturated, basis: "최근 두 묶음(8 · 9)이 모두 OQ3 · OQ4 에 새 사실을 냄", gaps: ["superpowers 리뷰의 횟수 · 입력(repo-researcher · OQ3)", "이슈 · 에픽의 지금 상태(orchestrator · OQ4)", "격리 안에서 한 층에 만들 수 있는가(orchestrator · OQ2)", "agent 워크트리가 바로 지워지지 않는 까닭(orchestrator · OQ1)"], user_choice: S13}
  open_decisions:
    - {id: OQ1, text: "언제 무엇이 지우는가 — 정상 끝과 비정상 종료 뒤에 남은 것", dimension: root_problem, status: resolved, resolved_by: S2}
    - {id: OQ2, text: "워크트리 안에서 도는 세션 · agent 가 .claude/worktrees 바로 아래 한 층에 만들게 하는 방법", dimension: root_problem, status: resolved, resolved_by: S3}
    - {id: OQ3, text: "토큰을 줄이는 구체적인 방법과 어디까지가 낭비인가", dimension: root_problem, status: resolved, resolved_by: S6}
    - {id: OQ4, text: "진행 중인 로드맵 · 이슈 · team 형식 쪽과 일을 나누는 선", dimension: open_questions, status: resolved, resolved_by: S11}
    - {id: OQ5, text: "임시 폴더와 워크트리가 만들어질 때 장부에 저절로 적히게 하는 방법", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ6, text: "지휘 없이 도는 qg · 문서 리뷰 · 의도 맞추기 · 테스트가 만든 것은 어디에 적고 언제 거두는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ7, text: "이미 있는 새 세션 안내를 어느 자리에서 보이게 하는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ8, text: "세션을 워크트리 안에서 연 경우에도 한 층에 만들 수 있는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ9, text: "질문을 남기고 멈춘 qg agent 의 워크트리가 답을 받을 때까지 남게 하는 방법", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ10, text: "저절로 적는 장부의 범위를 지휘의 임시 폴더와 워크트리로 좁힐까(리뷰 참고)", dimension: open_questions, status: open, resolved_by: null}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "일하는 자리에서 지우기 — 결과를 거두면 그 작업의 워크트리와 임시 폴더를 바로 지우고, 끊겨 남은 것은 다음 지휘나 qg 를 시작할 때 거둔다. 새 훅은 없다"
  - id: S3
    source: chosen
    round: 1
    text: "기본으로, 막지 않기 — devbrew 의 코드와 지시가 늘 .claude/worktrees 바로 아래에 만들고, 환경이 거절하면 지금처럼 다른 곳에 만들고 알린다"
  - id: S4
    source: chosen
    round: 2
    text: "적어 둔 것만 지우기 — 만들 때 장부에 자동으로 적히게 고치고 적힌 것만 지운다. 주인 모르는 것은 목록으로 보인다. agent 워크트리는 Claude Code 가 30일 뒤 거둔다"
  - id: S5
    source: chosen
    round: 2
    text: "지휘 세션 짧게 끊기 — 에픽 하나가 끝나거나 오래 쉬었다 이을 때 새 세션에서 파일에 적힌 상태로 이어 가게 안내한다. 강제하지 않는다"
  - id: S6
    source: chosen
    round: 3
    text: "안내 고치고 리뷰도 조사 — 이미 있는 비우고 잇기 안내가 왜 안 나오는지 찾아 고치고, 리뷰 쪽은 되풀이해 읽는 곳을 조사한 뒤 줄일 것을 하나씩 묻는다 (바로잡은 사실로 S5 를 다시 물은 답)"
  - id: S7
    source: chosen
    round: 4
    text: "qg 로드맵에 넘기기 — 잰 값과 큰 문서가 묶음을 늘린다는 사실을 qg 다시 짜기 E5 에 넘기고 여기서는 qg 리뷰 비용을 고치지 않는다"
  - id: S8
    source: chosen
    round: 4
    text: "둘 다 그대로 — 구현 끝의 브랜치 전체 리뷰와 머지 앞 qg 를 둘 다 둔다"
  - id: S9
    source: chosen
    round: 4
    text: "이 사본만 안쪽에 — qg 가 잠깐 쓰는 코드 사본은 지금처럼 그 워크트리 안쪽에 두고, 나머지 워크트리는 한 층으로 한다"
  - id: S10
    source: chosen
    round: 5
    text: "결과 옮긴 뒤 바로 — 최종 보고를 받고 결과가 보관 폴더에 있는 것을 확인하면 qg agent 의 워크트리를 지운다. 질문을 남기고 멈춘 agent 는 남긴다. 구현 담당의 워크트리는 머지 뒤까지 둔다"
  - id: S11
    source: chosen
    round: 5
    text: "설계는 지금, 구현은 뒤 — 겹치는 문서를 고치는 것은 #506 · #507 · #508 이 머지된 뒤에 한다"
  - id: S12
    source: chosen
    round: 6
    text: "깨끗이 끝내게 하기 — qg agent 가 결과를 보관 폴더로 옮기고, 배경 작업이 끝나길 기다리고, 처음 브랜치로 돌아간 뒤 보고한다. 그러면 Claude Code 가 지우고 남은 것만 지휘가 지운다"
  - id: S13
    source: chosen
    round: 6
    text: "여기서 끝내기 — 조사를 끝내고 정리 문서를 쓴다"
  - id: S14
    source: chosen
    round: 7
    text: "spec 하나로 — 설계는 하나로 쓰고 PR 은 정리 먼저, 안내 나중으로 둘로 나눈다"
  - id: S15
    source: chosen
    round: 8
    text: "적힌 것만 지우기 — 이번 정리에서만 앞 결정(2026-12-10, 주인 기록은 지울지 가르는 근거로 쓰지 않는다)을 바꿔, 적혀 있어야 지운다. 원래 결정과 다시 정한 결정을 함께 적는다"
  - id: S16
    source: chosen
    round: 8
    text: "두 리뷰만 유지로 좁히기 — 하지 않는 일을 구현 끝 전체 리뷰와 머지 앞 qg 중 하나를 빼는 일로 좁힌다. 다른 줄일 방법은 하나씩 묻고 정한다"
  - id: S17
    source: chosen
    round: 8
    text: "예외로 두기 — 머지 전 전체 테스트를 견주는 코드 사본은 qg 사본처럼 예외로 적고 지금 자리에 둔다"
  - id: S18
    source: chosen
    round: 8
    text: "안내 넷도 바꾸기 — 이 레포의 브랜치 안내와 project-init 안내를 .claude/worktrees/<이름> 으로 고치는 것을 범위에 넣는다"
  - id: S19
    source: chosen
    round: 8
    text: "모르면 목록으로만 — 아직 일하는지 알 수 없으면 쓰는 중으로 본다. 다음 시작 때는 끝난 것이 확인된 워크트리와 임시 폴더만 지운다"
  - id: S20
    source: chosen
    round: 8
    text: "남기는 방법 찾기 — 멈출 때 워크트리가 남게 하는 방법을 열린 질문으로 올려 설계에서 정한다"
  - id: S21
    source: chosen
    round: 9
    text: "확인받으면 지우기 — 장부 조건은 앞으로의 자동 정리에만 건다. 쌓인 것은 장부에 없어도 목록을 보이고 확인받아 지운다. 주인 모르는 agent 워크트리도 넣는다"
  - id: S22
    source: chosen
    round: 9
    text: "워크트리와 같이 — qg agent 것은 결과를 옮긴 뒤 바로, 구현 담당 것은 머지 뒤에 지운다. 큰 사본만 지금처럼 즉시 지운다"
  - id: S23
    source: chosen
    round: 9
    text: "무시 설정도 안내 — 안내 셋도 고치고, 먼저 .gitignore 에 .claude/worktrees/ 를 넣으라는 한 줄을 더한다. project-init 이 .gitignore 를 직접 고치지는 않는다"
  - id: S24
    source: chosen
    round: 9
    text: "설명서도 바꾸기 — 이 설명서의 예시도 같은 자리로 고치는 것을 범위에 넣는다"
  - id: S25
    source: chosen
    round: 9
    text: "끝난 세션 것만 — 이 레포의 끝난 세션 것만 목록에 올려 확인받고 지운다. 도는 세션과 다른 레포의 것은 뺀다"
  - id: S26
    source: chosen
    round: 9
    text: "이 브랜치만 치우기 — worktree-agent- 로 시작하고 origin/main 에 모두 들어간 브랜치만 이번에 한 번 치울 목록에 넣고 확인받아 지운다. 다른 브랜치는 건드리지 않는다"
  - id: S27
    source: chosen
    round: 10
    text: "계획도 머지 뒤 — 에픽 브랜치에서 일한 계획·구현 담당 것은 머지 뒤까지 둔다. 「거두면 바로」는 qg처럼 브랜치를 쥐지 않은 담당만이다. 지휘가 놓은 옛 자리는 지금처럼 확인 뒤 지운다"
  - id: S28
    source: chosen
    round: 10
    text: "안전 조건 유지 — 장부 조건만 뺀다. 안 커밋한 변경이 있거나, 커밋이 다른 브랜치에 없거나, 쓰는 세션이 있으면 목록에서 빼고 「남긴 것」으로 까닭과 함께 따로 보인다"
  - id: S29
    source: chosen
    round: 10
    text: "잠금으로 확인 — 잠금에 적힌 프로세스가 죽었으면 끝난 것으로 본다. 살아 있거나 잠금이 없으면 지금 결정대로 목록으로만 보인다. 「방법이 없다」는 위험 줄도 바로잡는다"
  - id: S30
    source: chosen
    round: 10
    text: "같은 한 줄 더하기 — quality-gates 설명서의 예시에도 같은 한 줄(먼저 .gitignore 에 .claude/worktrees/ 를 넣는다)을 함께 싣는다"
confirm_repost_count: 0
brief_review_degradations:
  - component: critic
    reason: 문서와 프로필을 dispatch 글에 싣지 않고 같은 바이트의 사본 파일을 읽게 했다 — 절차와 다르다(옮겨 적기 오류와 토큰을 피하려고)
    affected_axis: all
    verification_status: degraded
  - component: pipeline
    reason: 재비판 — 문서 · 프로필 · 지적 목록을 dispatch 글에 싣지 않고 같은 바이트의 사본 파일을 읽게 했다 — 절차와 다르다(옮겨 적기 오류와 토큰을 피하려고)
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
지휘중에 디스크 새는 부분이랑 워크트리 새는 부분 해결필요 그리고 워크트리 만드는거 특정 위치로 해야할듯, 임시 파일이나 폴더가 너무 많이 생김 해결 방안
그리고 devbrew의 방식이 토큰이 너무 낭비되는건 아닌지 고민
~~~

## 문답

### 라운드 1
- Q1 물은 것: 토큰 쪽은 진단만 하고 멈출까, 어디서 왜 많이 쓰는지 밝히고 줄일 방법을 골라 실제로 고치는 데까지 갈까
  - 추천: 고치는 데까지 간다. 정리 쪽과 별도 작업으로 나누고 정리를 먼저 한다 · 근거: 모델 짐작 · 내줌: 토큰 쪽 효과는 늦게 나온다
  - 답: [추천 수락]
- Q2 물은 것: 리뷰와 확인의 품질은 그대로 두고, 같은 일을 되풀이하거나 긴 대화를 다시 읽는 낭비만 줄일까
  - 추천: 그렇게 한다. 리뷰를 덜 하는 방법은 후보로 적되 하나씩 사용자에게 묻고 정한다 · 근거: 모델 짐작 · 내줌: 리뷰 횟수 자체가 원인이라면 줄어드는 폭이 작다
  - 답: [추천 수락]
- Q3 물은 것: devbrew 가 만들었고 · 안 커밋한 변경이 없고 · 커밋이 다른 브랜치에도 있고 · 쓰고 있는 세션이나 agent 가 없는 워크트리는 자동으로 지우고, 하나라도 어긋나면 남겨서 보여 줄까
  - 추천: 그렇게 한다. 임시 폴더도 만든 작업이 끝났으면 자동으로 지운다 · 근거: 읽은 사실 · 내줌: git 이 무시하는 파일(작업 기록 등)은 함께 사라지고, 끝난 agent 를 그 자리에서 이어 부를 수 없다
  - 답: [추천 수락]
- Q4 물은 것: 워크트리의 「특정 위치」 는 레포의 `.claude/worktrees/` 바로 아래 한 층이면 될까(워크트리 안에 또 만들지 않고 테스트용 사본도 여기로 모은다), 레포 밖의 한 폴더인가
  - 추천: `.claude/worktrees/` 한 층 · 근거: 읽은 사실 · 내줌: 레포 폴더가 계속 커지고, 워크트리 안에서 도는 세션이 그 바깥에 만들기를 거절당하는 경우를 풀 방법을 찾아야 한다
  - 답: [추천 수락]
- Q5 물은 것: 지휘 중에 생기는 것만이 아니라 qg · 문서 리뷰 · 테스트까지 devbrew 가 만드는 워크트리와 임시 파일 전부를 대상으로 할까
  - 추천: 전부로 한다 · 근거: 읽은 사실 · 내줌: 플러그인 둘(spec-distill · quality-gates)을 함께 고쳐야 해서 일이 커진다
  - 답: [추천 수락]
- Q6 물은 것: 지금 쌓인 약 18GB 를 치우는 것도 이번 일에 넣을까
  - 추천: 넣는다. 지우기 전에 목록을 보이고 확인받는다. 대화 기록(`~/.claude/projects`)은 건드리지 않는다 · 근거: 사용자의 말(정리) · 모델 짐작(대화 기록 제외) · 내줌: 대화 기록이 차지하는 공간은 그대로다
  - 답: [추천 수락]

받은 답:
~~~
yes 그리고 지금 지휘 세션 관련해 담당하는 team형식 만드는쪽과도 이야기하는게 좋을거 같고 이게 새로운 제약이 되어서는 물론 안돼
~~~

## 뒤 단계로 넘김
- 언제 무엇이 지울지(작업 끝 · 세션 시작 · 주기적 정리 등)와 비정상 종료 때 남은 것을 거두는 방법
- 워크트리 안에서 도는 세션이 정해진 위치에 만들게 하는 방법
- 토큰을 줄이는 구체적인 방법
- 진행 중인 로드맵(지휘 맥락 경제 · skill 크기와 자동 압축) · 이슈(#405 · #457 · #479 · #321)와 일을 나누는 선
- team 형식을 맡은 쪽과 맞출 내용 — 설계를 정하기 전에 이야기한다

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 추론: 「이게 새로운 제약이 되어서는 안돼」 를 두 가지로 읽었다 — 정리 · 위치 규칙이 지휘나 일꾼이 하려는 일을 막지 않는다 · team 형식 쪽과의 이야기가 서로를 기다리게 하는 의존이 되지 않는다. 사용자에게 따로 확인받지 않은 읽기다.
- 추론: Q1 의 답으로 일이 둘(정리 · 토큰)로 나뉜다. 정리가 먼저다.
- 읽은 사실: team 형식을 켜는 일은 로드맵 2026-11-14-conductor-context-economy-brief 의 E5 다. 지휘 세션 이름은 「Conductor-context-economy-brief 로드맵 에픽 지휘」 [d882f1] 이고 2026-12-23 에 떠 있었다. 아직 연락하지 않았다.
- 읽은 사실(2026-12-23 측정): git 에 등록된 worktree 160개(본 checkout 포함), `.claude/worktrees` 8.7GB. `agent-*` 98개가 5.8GB 이고 모두 general-purpose 하위 agent 의 것이며 24개 세션이 띄웠다. 설명을 본 40개는 대부분 qg 실행이었다.
- 읽은 사실: `agent-*` 98개 모두 안 커밋한 변경이 없다. 97개는 HEAD 가 origin/main 에, 1개는 다른 브랜치에 들어 있다. git 이 무시하는 파일이 있는지는 보지 않았다.
- 읽은 사실: 다른 worktree 안에 겹친 것 11개, `/private/tmp` 에 3개, 지휘 폴더의 merge-check 사본 5개.
- 읽은 사실: 지휘 폴더(`.claude/spec-distill/conductor`) 3.7GB 중 `files/tmp` 가 대부분이다(로드맵 둘에서 2.3GB · 0.9GB). `/private/tmp/claude-501` 6.0GB. 사용자 TMPDIR 263MB · 항목 약 10,500개 — qg-codex-rev 4,514 · qg-art-codex 2,801.
- 읽은 사실: 정리 장치는 이미 머지돼 있다(PR #443 · #446, `conductor_ledger.py cleanup`, 걸음 6). 그 뒤인 2026-12-11 이후에도 qg-codex-rev 78개 · qg-art-codex 14개 · 이름이 tmp 로 시작하는 항목 약 127개가 생겼다. 고치지 않은 판의 플러그인을 쓰던 세션이 만든 것인지는 가리지 않았다.
- 읽은 사실: 정리는 지휘 장부의 `## 자원` 에 적힌 것과 에픽 단위로 돈다. 주인 기록 약속(workspace-convention.md)은 「지워도 된다」 를 판정하지 않는다고 정해 두었다 — 자동으로 지우려면 이 약속과 맞춰야 한다.
- 읽은 사실: 지우다 사고가 난 적이 있다 — 돌고 있던 스위트 대조의 사본이 깨끗 · detached 로 보여 지워졌고 대조가 죽었다(2026-10-30).
- 읽은 사실(최근 14일, devbrew 세션 기록 1,375개 집계): 캐시 읽기 8,445M · 캐시 쓰기 410M · 출력 49M 토큰. 본 세션 107개는 호출당 평균 맥락 약 28만 토큰, 큰 세션은 43만. 하위 agent 1,252개는 호출당 약 16만. 하위 agent 캐시 읽기의 약 70% 가 general-purpose 488개의 몫이다(구현 · 수정 · 조사 · qg 실행 등이 섞여 있다).
- 읽은 사실: 지휘 맥락 경제 로드맵에 토큰 기준선(P1, token-baseline)과 재측정 에픽(R5)이 있다. 사용자는 2026-12-22 에 그 로드맵의 최종 목표는 토큰 줄이기가 아니라 오케스트레이팅이라고 했다.
- 확인 못 함: 토큰을 돈으로 환산한 비중. 요금은 찾아보지 않았다. 캐시 읽기는 단가가 낮아 개수 비중(약 95%)보다 비용 비중이 작다.
- 열린 것: 토큰이 정말 낭비인지의 판정 — 위 숫자는 어디에 쓰이는지를 보일 뿐, 어디까지가 필요한 몫인지는 가르지 않았다.
~~~~

## audit §2 대기 줄

- 포화 판정 1: 아직 — 빈 곳 4개
- 사용자 종료(@S13) — 마지막 판정 아직

## 위험 줄 대기

- 위험 — 숨은 가정: 끝났는지를 지금 재료로 가릴 수 있다 — 하위 agent 가 살아 있는지를 보이는 원천이 없고, 갓 띄운 agent 의 워크트리도 깨끗하고 커밋이 main 에 있다
- 위험 — 숨은 가정: git 이 깨끗하면 잃을 것이 없다 — qg 결과는 git 이 무시하는 .claude/quality-gates 에 있어 옮기기 전에 지우면 사라진다
- 위험 — 숨은 가정: 지우라는 지시만 더하면 멈춘다 — 앞 수리도 지시로 했는데 임시 폴더 49개 중 32개가 장부에 없다
- 위험 — 실패 양식: 한 층에 모으면 나란히 도는 qg 가 서로의 사본을 지운다 — 이름이 세션 id 앞 8자뿐이고 한 세션의 agent 들이 같은 id 를 쓴다
- 위험 — 실패 양식: 너무 일찍 지운 뒤 같은 담당자를 이어 부르면 리더의 워크트리에서 일한다 — conductor-dispatch.md 가 적어 둔 동작이다
- 위험 — 실패 양식: 토큰이 준 것처럼 보이지만 별도 세션으로 옮겨 간 몫이 빠진다 — token-baseline.md 의 경고


### 조사 1 — coverage-mapper · R1 · 묶음 1

계약을 받았다. 웹 조사도 했다. 레포에서 확인하지 못한 것은 맨 끝에 모았다.

요점은 셋이다.
- 의도 기록의 Q3 · Q4 답은 2026-12-09 · 10 에 사용자가 정한 것 셋과 부딪친다. 의도 기록에는 그 사실이 없다(RC1–RC3).
- 「쓰는 agent 가 없음」 은 지금 장치로 판정할 수 없다(RC4 · RC5).
- 공개 단가로 셈하면 비용의 가장 큰 몫은 캐시 읽기가 아니라 캐시 쓰기다(아래 추론).

```yaml
derived_dimensions:
  - name: "앞 결정과의 충돌 — 무엇을 뒤집는가"
    rationale: "자동으로 지우기 · 한 층으로 모으기 · agent worktree 를 일찍 지우기는 2주 전 사용자가 하지 않기로 했거나 달리 정한 것이다(RC1–RC3). Q3 · Q4 의 물은 것 · 추천 · 내줌에 이 충돌이 없다. 「다시 쌓이면 새 이슈로」 라는 재개 조건은 그때 적혀 있었다. 바뀐 근거를 보이고 뒤집는지 확인해야 한다."
  - name: "살아 있음 · 끝남 판정"
    rationale: "Q3 의 네 조건 중 「쓰고 있는 세션이나 agent 가 없음」 을 답할 원천이 없다. 목록은 하위 agent 를 보지 못하고, 잠금의 pid 는 agent 가 아니라 세션의 것이다(RC4 · RC5). 2026-10-30 사고와 같은 꼴이다. 언제 지울지보다 먼저 풀어야 한다."
  - name: "만든 쪽마다 지울 주인 — 장부 밖에서 생기는 것"
    rationale: "지금 정리는 `## 자원` 줄과 표지를 쥔 리더에 묶여 있다(RC6). qg 담당자의 격리 worktree 는 보낼 때마다 생기는데 그 줄에 적으라는 지시를 찾지 못했다(RC7). 지휘 밖의 qg · 문서 리뷰 · 테스트에는 장부가 없다."
  - name: "정리와 토큰의 맞물림 — agent 를 이어 부르기"
    rationale: "agent worktree 를 남기는 이유는 이어 부르기다(RC3 · RC8). 기준선에서는 끝난 agent 를 다시 깨운 응답이 기다림 뒤 캐시 쓰기의 대부분이다(RC9). 「이어 부를 것인가」 하나가 OQ1 과 OQ3 을 함께 정하므로, 일을 둘로 나누면 이 이음매가 빠진다."
  - name: "낭비의 잣대 — 토큰 개수인가 비용인가, 무엇과 견주나"
    rationale: "의도 기록은 캐시 읽기 개수를 앞세웠고 단가는 확인하지 못했다고 적었다. 단가를 넣으면 순서가 바뀐다(E1). 기준선은 총량이 아니라 응답당 값으로 견주라고 하고, 원시 토큰을 문턱으로 쓰지 않는다고 했다(RC10). 잣대가 없으면 줄였는지 판정할 수 없다."
neglect_flag: true
neglected_dimensions:
  - "앞 결정과의 충돌 — 무엇을 뒤집는가"
  - "살아 있음 · 끝남 판정"
  - "정리와 토큰의 맞물림 — agent 를 이어 부르기"
confidence: 0.8

evidence:
  - url: "https://platform.claude.com/docs/en/about-claude/pricing"
    supports: current
    claim: "E1. Opus 5.5 · 5.6 의 공개 단가(100만 토큰당): 캐시 읽기 $0.20(기본 입력의 0.05배) · 5분 캐시 쓰기 $5 · 1시간 캐시 쓰기 $8 · 출력 $20."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: 2026-12-23
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/prompt-caching.md"
    supports: both
    claim: "E2. 하위 agent 의 캐시는 구독에서도 기본 5분, 본 대화는 구독 한도 안에서 1시간이다. 하위 쪽은 `subagentPromptCacheTtl` 이나 `CLAUDE_CODE_SUBAGENT_PROMPT_CACHE_TTL` 로 1시간으로 바꿀 수 있다(v2.1.242 이상). 다시 깨운 하위 agent 의 첫 요청은 앞 실행이 데운 캐시를 읽을 수 있다. 1시간 쓰기는 단가가 더 높아 짧게 끝나는 일에는 손해다."
    touches: []
    decides: [OQ3]
    source_kind: primary
    checked_at: 2026-12-23
    certainty: confirmed

repo_claims:
  - id: RC1
    path: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md
    anchor: "정리를 자동으로 돌리는 훅 · 주기 작업. 정리는 걸음 4 · 6 의 지시와 스크립트 호출로 한다."
    line: 164
    claim: "이미 머지된 정리 설계는 자동 훅과 주기 작업을 「하지 않는 것」 으로 두었다. 이미 쌓인 것은 머지 뒤 수와 크기를 보이고 확인받아 지우기로 미뤘다(230줄). Q6 이 그 미룬 일이다."
    touches: []
    decides: [OQ1]
  - id: RC2
    path: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md
    anchor: "worktree 자리 통일은 하지 않는다"
    line: 242
    claim: "2026-12-09 사용자 결정이다. 자리 통일과 중첩 금지는 「이번 정리로 다시 쌓이면 새 이슈로」 미뤘다(231줄). 작업 자리 약속 설계도 「위치를 한 곳으로 막는 규칙」 을 하지 않는 것으로 두고 사용자 말 「특정 위치로 한정하라는게 아니라」 를 인용한다(docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md 26 · 42줄)."
    touches: []
    decides: [OQ2]
  - id: RC3
    path: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md
    anchor: "「에픽 worktree 는 걸음 6 까지」"
    line: 247
    claim: "2026-12-10 사용자 결정이다. 재리뷰가 같은 agent 를 이어 부르므로 agent worktree 를 에픽 머지 뒤까지 둔다. 끝난 agent 의 worktree 를 바로 지우면 이 결정이 뒤집힌다."
    touches: []
    decides: [OQ1]
  - id: RC4
    path: shared/workspace/workspace-convention.md
    anchor: "한 프로세스 안에서 도는 하위 agent(`agent-*` 등)는 둘 다 못 본다"
    line: 122
    claim: "worktree 목록의 세션 칸은 하위 agent 를 보지 못한다. 「보이는 세션 없음」 은 「안 씀」 이 아니다. 같은 문서는 「지워도 된다」 칸을 두지 않는다(14줄)."
    touches: []
    decides: [OQ1]
  - id: RC5
    path: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md
    anchor: "이 pid 는 agent 가 아니라 agent 를 띄운 **세션** 프로세스다"
    line: 149
    claim: "agent worktree 의 잠금은 agent 가 끝나도 세션이 사는 동안 남는다(2026-12-10 실측). 코드도 pid 가 살아 있으면 `--unlock` 없이는 풀지 않는다(plugins/spec-distill/scripts/conductor_ledger.py `may_unlock`). 잠금만으로는 끝난 agent 를 가려낼 수 없다."
    touches: []
    decides: [OQ1]
  - id: RC6
    path: plugins/spec-distill/scripts/conductor_ledger.py
    anchor: "def c_cleanup_epic"
    line: 1207
    claim: "`cleanup --epic` 은 그 에픽의 `## 자원` 줄만 훑고 worktree 는 지우지 않는다(1248줄 「--epic 은 worktree 를 지우지 않아」). `cleanup` 은 로드맵 표지를 쥔 세션이 아니면 rc 5 로 거절한다(1251줄). 리더가 죽거나 장부에 없으면 이 길로는 거두어지지 않는다."
    touches: []
    decides: [OQ1]
  - id: RC7
    path: plugins/spec-distill/skills/epic-conductor/references/qg-review.md
    anchor: "isolation: \"worktree\","
    line: 218
    claim: "qg 담당자는 보낼 때마다 general-purpose agent 를 격리 worktree 로 띄운다. 그 worktree 는 `## 살아 있는 agent` 줄에만 적는다(42줄). 걸음 6 이 지우는 것은 `## 자원` 에 적힌 agent worktree 다(conducting-step-6.md 4줄). 이 파일의 worktree 언급과 qg_review_state.py 에서 `## 자원` 에 옮겨 적거나 지우라는 지시를 찾지 못했다. agent-* 가 대부분 qg 실행이라는 메모와 맞는다."
    touches: []
    decides: [OQ1]
  - id: RC8
    path: plugins/spec-distill/references/conductor-dispatch.md
    anchor: "같은 agent 를 이어 부른다(`SendMessage`)"
    line: 69
    claim: "다시 도는 리뷰와 좁은 재리뷰는 같은 agent 를 깨우라고 지시한다. worktree 가 지워진 격리 agent 는 깨우면 리더의 worktree 에 묶이므로 새 agent 를 보내라고도 적혀 있다. 세션 길은 반대로 「닫은 세션은 다시 깨우지 않는다」 다(106줄)."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC9
    path: docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/token-baseline.md
    anchor: "둘을 합치면 503개 · 190,765,681 로 기다림 뒤 캐시 쓰기의 72.2% 다"
    line: 144
    claim: "세션 A 의 하위 agent 에서 5분 넘게 쉰 응답 1.91% 가 캐시 쓰기의 57.4% 를 썼다. 그중 72.2% 는 차례를 끝냈거나 보고를 마친 agent 를 다시 깨운 것으로 읽힌다. 세션 C 는 0.94% 가 25.4% 로 폭이 작다."
    touches: []
    decides: [OQ3]
  - id: RC10
    path: docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/token-baseline.md
    anchor: "합계보다 응답당 입력계"
    line: 291
    claim: "비교는 응답당 입력계 · 하위 몫 · 5분 넘는 기다림 뒤의 캐시 쓰기 비율로 하라고 정해 두었다. 원시 토큰은 문턱이 아니다(293줄). 일꾼이 별도 세션이 되면 귀속 규칙부터 다시 정해야 가짜 절감이 나오지 않는다(289줄)."
    touches: []
    decides: [OQ3]
  - id: RC11
    path: plugins/quality-gates/scripts/qg-worktree.sh
    anchor: "main_root=$(git rev-parse --show-toplevel 2>/dev/null)"
    line: 162
    claim: "이름은 main_root 지만 링크된 worktree 안에서는 그 worktree 의 맨 위가 나온다. qg 를 격리 worktree 에서 돌리면 `<그 worktree>/.claude/worktrees/qg-*` 로 겹친다. 하니스의 거절과 별개로 devbrew 코드가 만드는 중첩이다. 174–177줄은 그 자리가 아니면 멈추므로 함께 고쳐야 한다."
    touches: []
    decides: [OQ2]
  - id: RC12
    path: plugins/spec-distill/scripts/conductor_ledger.py
    anchor: "def dirty_lines"
    line: 232
    claim: "지우기 전 확인은 `git status --porcelain --untracked-files=all` · 실행 방식 작업 폴더 · 닿지 않는 detached HEAD 셋이다. git 이 무시하는 다른 파일은 보고하지 않는다. 메모의 「무시하는 파일은 보지 않았다」 는 이 도구를 써도 남는다."
    touches: []
    decides: [OQ1]
  - id: RC13
    path: plugins/quality-gates/CHANGELOG.md
    anchor: "**codex 러너의 작업 폴더**"
    line: 130
    claim: "codex 작업 폴더를 끝날 때 지우는 고침은 19.3.1(2026-12-09)에 실렸고 지금 코드에도 있다(run_codex_reviewer.sh 172줄 · run_artifact_codex_reviewer.sh 113줄, EXIT trap). 12-11 뒤에 생긴 qg-codex-rev 78개는 이 고침이 없는 판이거나 trap 이 돌지 못한 종료일 수 있다. 어느 쪽인지는 확인하지 못했다."
    touches: []
    decides: [OQ1]
  - id: RC14
    path: plugins/spec-distill/references/conductor-dispatch.md
    anchor: "꼭대기 결과물은 두고, 폴더는 머지 뒤 리더가 지운다"
    line: 38
    claim: "일꾼 임시 폴더(`files/tmp`)는 에픽 머지까지 일부러 남긴다. 일회용 사본만 바로 지우라고 지시한다. 3.7GB 가운데 규칙대로 남은 몫과 새는 몫을 갈라야 한다."
    touches: []
    decides: [OQ1]
  - id: RC15
    path: shared/gc/gc_common.py
    anchor: "def gc_one"
    line: 213
    claim: "나이로 거두는 공통 장치가 이미 있다(기본 24시간 · 두 번 재기 · 루트 밖 거절). quality-gates 는 setup 때 `qg-gc.py` 로 세션 폴더에만 쓴다. worktree 와 TMPDIR 는 대상이 아니다. 비정상 종료 뒤 남은 임시 폴더를 거두는 후보다."
    touches: []
    decides: [OQ1]
  - id: RC16
    path: docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md
    anchor: "### E5 — 새 형식 켜기와 받는 길"
    line: 98
    claim: "team 형식을 켜는 일은 E5 가 맞다. 다만 경로가 겹치는 상대는 E5 보다 E4 와 E6 이다. E4 가 conductor_ledger.py · conductor-dispatch.md · merge_check.py 를, E6 이 conductor-dispatch.md · conducting-step-6.md 를 예약했다(93 · 116줄). 토큰 재측정은 R5 의 몫이다(138줄)."
    touches: []
    decides: [OQ4]
  - id: RC17
    path: docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md
    anchor: "### E6 — 지휘 참고 파일"
    line: 62
    claim: "skill 크기 로드맵 E6 이 conductor-dispatch.md 를, E5 가 quality-pipeline 과 qg-review.md 를 나눈다. 정리 지시를 넣을 파일과 같다. 이 로드맵은 넘김 목록에 없는 일 둘(qg 다시 짜기 E5 · 2026-12-23-single-spec-conductor E1)도 앞뒤로 물려 있다고 적었다(56줄)."
    touches: []
    decides: [OQ4]
```

**추론: 비용 몫**
- 의도 기록의 14일 집계에 E1 단가를 넣었다. 전부 Opus 5.5 · 5.6 이라고 가정했다.
- 캐시 읽기 약 $1,690, 캐시 쓰기 약 $2,050(모두 5분)–$3,280(모두 1시간), 출력 약 $980 이다.
- 몫은 쓰기 43–55%, 읽기 28–36%, 출력 17–21% 다.
- 구독 사용량이 이 비율로 깎이는지는 확인하지 못했고, 다른 모델이 섞이면 달라진다. 「긴 대화를 다시 읽는 낭비」 만 겨냥하면 큰 몫을 놓칠 수 있다.

**레포에서 확인하지 못한 것**
- 이슈 #405 · #457 · #479 · #321 의 지금 상태. 나는 GitHub 를 읽지 않았다. #457 과 #479 는 `docs/superpowers` 에서 이번 의도 기록과 그 상태 파일에만 나왔다. #405 는 「스위트 시간」, #321 은 「스위트 잠금 하나로」 로 적혀 있어, 이름만 보면 정리와 직접 겹치지 않는다.
- 디스크와 worktree 측정값. 셸이 없어 다시 재지 않았다.
- team 형식 쪽 세션의 지금 상태.

파일은 모두 /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/conductor-resource-use 아래다.

### 조사 3 — open-researcher · R1 · 묶음 1

확인한 날은 모두 2026-12-23. 판: 최신 upstream 은 2.1.357(CHANGELOG 맨 위)이다. 쓰는 판 2.1.357 은 주문에 적힌 값이고 따로 재지 않았다. 레포에서 Claude Code 판 고정은 찾아보지 않았다.
CHANGELOG 의 판 번호는 로컬 사본 `/Users/jeonghokim/.claude/cache/changelog.md` 에서 줄 위치로 읽었다. 원격 파일은 앞부분만 읽었다.

짧은 요약
- 하위 agent 의 worktree 는 끝날 때 깨끗하고 새 커밋이 없으면 지울 수 있고, 나머지는 `cleanupPeriodDays`(기본 30일)가 지난 뒤 주기 정리 대상이 된다. 그때도 변경이나 push 안 된 커밋이 있으면 남는다.
- CLI 가 만드는 worktree 의 위치를 바꾸는 설정은 없다. 바꾸는 길은 WorktreeCreate 훅뿐이다. 그런데 이 훅을 쓰면 하위 agent 가 끝날 때 자동 정리가 없고 WorktreeRemove 훅도 돌지 않는다.
- 이 기계에서 겹친 worktree 12개에 `agent-*` 는 없다. 이름과 레포 코드로 보면 qg 사본과 `git worktree add` 로 만든 것이다(아래 RC1 · RC3 · RC5).

```yaml
evidence:
  # 1. 하위 agent worktree 의 자동 정리
  - url: "https://code.claude.com/docs/en/worktrees#isolate-subagents-with-worktrees"
    supports: current
    claim: "하위 agent 가 끝나면 git 으로 확인한다. 바뀐 파일 · 추적 안 되는 파일 · 새 커밋이 있으면 주기 정리 자격이 될 때까지 남는다. git status 가 깨끗하고 새 커밋이 없으면 바로 지울 수 있다(원문 'can remove' — 반드시 지운다는 말은 아니다)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "2.1.357", latest: "2.1.357"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees#clean-up-worktrees"
    supports: current
    claim: "agent 가 안에서 다른 브랜치로 switch 한 경우의 규칙은 하위 agent 절에 없다. 「다른 브랜치가 체크아웃됨」 규칙은 대화형 세션 끝에만 적혀 있다: 그 브랜치에 시작 커밋 뒤의 커밋이 있으면 묻고, 어느 답이든 그 브랜치와 커밋은 남는다. agent 의 커밋은 「새 커밋」 규칙으로 worktree 를 남긴다. 커밋 없이 switch 만 한 경우와 이미 커밋이 있는 브랜치로 switch 한 경우의 판정은 확인하지 못했다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/worktrees#clean-up-subagent-and-background-session-worktrees"
    supports: current
    claim: "주기 정리는 하위 agent · 백그라운드 세션용으로 만든 worktree 가 cleanupPeriodDays 보다 오래되면 지운다. 남기는 경우: 바뀐 파일 · 추적 안 되는 파일 · push 안 된 커밋 · 서브모듈의 변경이나 확인 불가 · 일부 git 설정 오류 · 사용자가 .claude/worktrees 밖에 git worktree add 로 만든 것. gitignore 된 파일은 변경으로 세지 않아 함께 사라진다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees#worktree-locks-and-manual-removal"
    supports: current
    claim: "agent 용 worktree 에는 첫 실행 동안 git worktree lock 을 건다. 프로세스가 끝난 세션의 잠금은 주기 정리가 푼다. 사용자가 직접 건 잠금은 풀지 않는다. 정리가 남긴 것은 git worktree remove(필요하면 unlock · --force)로 직접 지운다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees#clean-up-worktrees"
    supports: current
    claim: "대화형 세션을 끝낼 때: 깨끗하고 이름 없는 세션이면 worktree 와 브랜치를 자동 삭제, 이름 있는 세션이나 작업이 남은 경우는 묻는다. 다른 세션이 쓰고 있으면 남긴다. -p 실행은 묻는 단계가 없어 worktree 도 잠금도 그대로 남는다(잠금은 뒤 세션의 정리가 푼다)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md"
    supports: current
    claim: "관련 수정 이력: 2.1.76 중단된 병렬 실행이 남긴 worktree 자동 정리 · 2.1.105 squash 머지된 PR 의 worktree 도 정리 · 2.1.187 죽은 agent 의 잠긴 등록 정리 · 2.1.305 안 바뀐 agent worktree 가 때로 안 지워지던 문제 · 2.1.311 하위의 백그라운드 agent 가 일하는 중에 지워지던 문제 · 2.1.345 백그라운드 일이 끝난 뒤에도 잠겨 있던 문제 · 2.1.354 여러 agent 가 동시에 끝날 때 worktree 와 브랜치가 남던 문제. 옛 판에서 남은 것이 섞여 있을 수 있다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "2.1.357", latest: "2.1.357"}
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/26725"
    supports: current
    claim: "비정상 종료 뒤 남는 worktree 정리 요청이 열린 채이고 Anthropic 쪽 답이 없다. 댓글에 2.1.205 에서 대화형 세션의 잠금이 충돌 뒤 남는다는 보고와, 여러 개가 쌓여 수 GB 를 차지한다는 보고가 있다(사용자 보고)."
    touches: []
    decides: [OQ1]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-code/issues/88255"
    supports: current
    claim: "사용 중인 worktree(깨끗하고 origin/main 에 포함된 상태)가 자동 정리로 보이는 동작에 지워졌다는 사용자 보고. 답 없이 not planned 로 닫혔다. 비슷한 #79899(2.1.216)는 끝낼 때 push 안 된 커밋 5개가 든 worktree 와 브랜치가 지워졌다는 보고다. 원인은 둘 다 공식 확인되지 않았다. 2.1.339 가 「방금 저장한 작업이 있거나 실행 중인데 지워지던 문제」를 고쳤다고 적지만 두 이슈의 수정인지는 확인하지 못했다."
    touches: []
    decides: [OQ1]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: uncertain

  # 2. 설정과 훅
  - url: "https://code.claude.com/docs/en/settings-reference#worktree"
    supports: current
    claim: "worktree.* 는 다섯이다. baseRef(fresh 기본 | head — worktree 안에서는 그 worktree 의 HEAD) · symlinkDirectories · sparsePaths · bgIsolation(worktree 기본 | none) · location. location 은 데스크톱 앱의 SSH 세션만 읽고 --worktree · EnterWorktree · 하위 agent · 백그라운드 세션은 무시한다. 정리 시점을 정하는 worktree.* 키는 없다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks#worktreecreate"
    supports: alternative
    claim: "WorktreeCreate 는 기본 git 동작을 통째로 대신한다. --worktree · EnterWorktree · isolation: worktree · workflow agent · 백그라운드 세션 · remote-control 에서 돈다. Bash 의 git worktree add 에는 돌지 않는다(그건 PreToolUse 로 본다). 입력은 공통 칸 + name. 출력은 stdout 의 마지막 비지 않은 줄 = 경로(HTTP 훅은 hookSpecificOutput.worktreePath). 0 이 아닌 종료나 빈 경로면 만들기 실패. 레포 안쪽 심볼릭 링크를 지나는 경로는 거절. .worktreeinclude 는 처리되지 않는다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees#replace-worktree-creation-with-a-hook"
    supports: alternative
    claim: "git 레포에서도 쓸 수 있는 것으로 읽힌다: 「기본 git worktree 로직을 대신해 .claude/worktrees 가 아닌 곳에 둘 수 있다」고 적혀 있고, WorktreeRemove 훅이 없을 때 git 이 아는 worktree 는 git 방식으로 지운다고 적혀 있다. 단 git 정보가 없는 폴더를 레포 안에 만들면 거절된다. 훅을 쓸 때 baseRef · symlinkDirectories · sparsePaths 가 적용되는지는 확인하지 못했다. 직접 돌려 보지는 않았다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/hooks#worktreeremove"
    supports: alternative
    claim: "WorktreeRemove 는 WorktreeCreate 훅이 만든 worktree 를 지울 때만 돈다. 입력은 공통 칸 + worktree_path. 하위 agent · workflow agent 가 끝날 때는 훅이 만든 worktree 를 남기고 WorktreeRemove 도 돌리지 않는다('Remove those worktrees yourself'). 훅이 만든 worktree 의 브랜치도 지우지 않는다. 즉 위치를 훅으로 바꾸면 하위 agent 가 끝날 때의 자동 정리를 잃는다. 주기 정리가 훅이 만든 것을 거두는지는 적혀 있지 않다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks#worktreecreate"
    supports: alternative
    claim: "플러그인도 두 훅을 실을 수 있다(hooks/hooks.json). 예외는 --worktree 와 --tmux 를 함께 쓸 때로, 플러그인을 읽기 전에 만들어 플러그인 훅이 돌지 않는다. 2.1.300 전에는 --worktree 만 써도 돌지 않았다. 훅은 플러그인을 켠 모든 레포에 적용된다(플러그인 훅은 세션이 플러그인을 읽을 때 등록된다)."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # 3. worktree 안에서 새로 만들 때
  - url: "https://code.claude.com/docs/en/tools-reference#enterworktree-tool-behavior"
    supports: current
    claim: "worktree 세션 안에서 EnterWorktree 는 path 꼴만 된다(새로 만들기 불가). 대상은 그 레포의 .claude/worktrees/ 아래여야 한다. isolation: worktree 하위 agent 도 같다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/70456"
    supports: current
    claim: "worktree 안의 세션이 띄운 isolation: worktree agent 는 겹치지 않고 메인 체크아웃의 .claude/worktrees/ 아래에 만들어진다: 보고자가 git-common-dir 기준이라고 밝혔고, 관리자(bcherny)가 2.1.233 에서 레포 뿌리의 .claude/worktrees/ 에 만들어짐을 확인했다. 공식 문서는 「repository root」라고만 적고 이 경우를 따로 말하지 않는다. 2.1.357 에서 재지는 않았다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "2.1.357", latest: "2.1.357"}
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-code/issues/27881"
    supports: current
    claim: "위와 충돌하는 옛 보고(2026-02, 판 표시 없음): 압축이나 이어하기 뒤 작업 폴더가 worktree 로 굳으면 .claude/worktrees/agent-X/.claude/worktrees/agent-Y 로 겹쳤다. 답 없이 자동으로 닫혔다."
    touches: []
    decides: [OQ2]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: uncertain
  - url: "https://code.claude.com/docs/en/worktrees#how-claude-code-enforces-isolation"
    supports: current
    claim: "격리된 세션과 그 하위 agent 는 (1) 메인 체크아웃 경로에 Edit · Write · NotebookEdit 이 막히고 (2) 작업 폴더가 메인 체크아웃인 셸 명령이 막히고 (3) git -C · --git-dir · GIT_DIR · cd 로 git 을 메인 체크아웃에 돌리는 Bash 가 막힌다. git 없이 쓰는 명령(cp · 리다이렉트)이나 스크립트 안의 git 은 막히지 않을 수 있다고 문서가 밝힌다."
    touches: []
    decides: [OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md"
    supports: current
    claim: "2.1.323 부터 샌드박스를 켜면(macOS · Linux) git worktree add · move · remove 가 읽기 전용으로 실패한다. 플러그인 스크립트가 만들거나 지우는 길은 샌드박스를 켠 사용자에게서 실패할 수 있다."
    touches: []
    decides: [OQ1, OQ2]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # 4. 임시 폴더와 기록
  - url: "https://code.claude.com/docs/en/claude-directory#cleaned-up-automatically"
    supports: current
    claim: "cleanupPeriodDays 는 기본 30 · 최소 1(0 은 오류) · 어느 설정 파일이든 된다. 세션 시작 뒤 백그라운드로 돈다. ~/.claude/projects 의 세션 기록 · subagents/ · tool-results/, file-history · plans · debug · tasks · shell-snapshots 등을 지운다. 자동 메모리 · history.jsonl · jobs/ 는 이 정리의 대상이 아니다. Claude Desktop 에서 시작한 기록도 기본은 남는다(desktopSessionCleanupPeriodDays). --bare 실행과 설정 파일을 못 읽을 때는 정리가 돌지 않는다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/claude-directory#session-scratchpad-directory"
    supports: current
    claim: "scratchpad 는 그 세션 기록과 수명이 같다: 정리가 기록을 지울 때 함께 지운다. 세션이 끝날 때 지운다는 말은 없다. claude purge 는 임시 폴더를 건드리지 않는다. OS 가 재시작 때 지울 수 있다. 2.1.323 은 폴더를 옮긴 세션의 임시 파일이 만료 뒤에도 남던 문제를 고쳤다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/env-vars"
    supports: alternative
    claim: "CLAUDE_CODE_TMPDIR 는 내부 임시 폴더의 뿌리를 바꾼다(뒤에 /claude-{uid}/ 가 붙는다 · macOS 기본 /tmp). 셸 · 사용자 설정 · 관리 설정에서만 되고 프로젝트 · 로컬 설정에서는 무시된다. 그래서 레포 설정으로는 옮길 수 없다. 훅은 입력의 scratchpad_dir 로 지금 세션의 경로를 받는다(2.1.257 이상)."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

  # 5. 정리에 쓸 훅
  - url: "https://code.claude.com/docs/en/hooks#sessionend"
    supports: alternative
    claim: "SessionEnd 는 정리용으로 안내되지만 기본 제한이 1.5초이고(끝내기 · /clear · /resume 전환), 플러그인 훅에 적은 timeout 은 이 예산을 늘리지 않는다. 늘리는 길은 사용자의 CLAUDE_CODE_SESSIONEND_HOOKS_TIMEOUT_MS 나 설정 파일 훅의 timeout(최대 60초)이다. 막는 힘은 없다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks#stop"
    supports: current
    claim: "Stop 은 응답이 끝날 때마다 돌고, 사용자가 끊으면 돌지 않으며(Interrupt 가 돈다 · 2.1.335 이상), API 오류면 StopFailure 가 대신 돈다. SubagentStop 은 하위 agent 가 답을 마칠 때 돌고 agent_id · agent_type · agent_transcript_path 를 준다. worktree 경로 칸은 문서에 없고 공통 칸 cwd 만 있다. 자동 정리보다 먼저 도는지는 적혀 있지 않다."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/hooks"
    supports: current
    claim: "프로세스가 죽거나 터미널이 닫힐 때 SessionEnd · Stop · SubagentStop 이 도는지는 읽은 범위의 문서에 없다. 사용자 이슈에는 API 500 · Ctrl+C · -p 종료에서 SessionEnd 가 안 돌거나 중간에 끊겼다는 보고가 있다(#20197 · #32712 · #79702 — 검색 요약으로만 봤다). 강제 종료(SIGKILL)로 죽은 프로세스는 어떤 훅도 돌릴 수 없으므로(추론), 비정상 종료 뒤의 정리는 다음 SessionStart(startup · resume · clear · compact · fork)나 위 주기 정리에서 잡는 길이 남는다."
    touches: []
    decides: [OQ1]
    source_kind: secondary
    checked_at: "2026-12-23"
    certainty: uncertain

  # 6. 남이 만든 도구
  - url: "https://github.com/max-sixty/worktrunk"
    supports: alternative
    claim: "worktrunk(wt) — 비공식 · 별 13.1k, crates.io 누적 내려받기 52,871 · 최신 0.85.1(2026-12-13) · 1.0 전 · wt step prune 이 기본 브랜치에 합쳐진 worktree 와 브랜치를 지운다(--dry-run · 기본 1일 미만 건너뜀 · 잠김 · 미커밋 변경 · 안에 다른 worktree 를 품은 것은 건너뜀). 사용자 훅 명령을 실행한다. 게시된 보안 권고 0건 · MIT 또는 Apache-2.0."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/trailofbits/skills/tree/main/plugins/git-cleanup"
    supports: alternative
    claim: "Trail of Bits git-cleanup(Claude Code 플러그인) — Anthropic 공식 아님 · 별 9.1k(플러그인 모음 레포 전체 수) · 이 폴더 마지막 커밋 2026-09-16 · 안정 단계 표시는 못 찾음 · 브랜치와 worktree 를 하위 agent 로 분석한 뒤 두 번 확인받고 git branch -d/-D · git worktree remove 를 돌린다. 미커밋 변경이 있으면 막는다. 알려진 보안 문제는 확인하지 못했다 · CC-BY-SA-4.0."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://github.com/retif/stalewood"
    supports: alternative
    claim: "stalewood(Go CLI) — 비공식 · 별 0 · 마지막 push 2026-08-12 · 릴리스 표시 없음 · .claude/worktrees 를 포함해 훑어 합쳐진 worktree 를 --prune 으로 git worktree remove 한다(--force 는 더럽거나 잠긴 것도 지운다). squash 머지는 안 합쳐진 것으로 본다. 보안 문제는 확인하지 못했다 · MIT."
    touches: []
    decides: [OQ1]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed

repo_claims:
  - id: RC1
    path: "plugins/quality-gates/scripts/qg-worktree.sh"
    anchor: "make_detached_worktree — main_root=$(git rev-parse --show-toplevel)"
    claim: "qg 사본은 지금 작업 트리 꼭대기의 .claude/worktrees/qg-<base|head>-<sid 8자> 에 만든다. worktree 안에서 돌면 그 안쪽에 겹친다(이름은 main_root 지만 메인 체크아웃이 아니다)."
    touches: []
    decides: [OQ2]
  - id: RC2
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "c_worktree_path — main_checkout = Path(worktrees(root)[0][\"path\"])"
    claim: "지휘 쪽의 에픽 worktree 경로는 git worktree list 의 첫 항목(메인 체크아웃)을 기준으로 잡는다. qg 와 기준이 다르다."
    touches: []
    decides: [OQ2]
  - id: RC3
    path: "plugins/spec-distill/references/conducting-step-3.md"
    anchor: "세션이 격리된 worktree 안이어서 그 경로에 만드는 것이 거절되면 자기 worktree 안쪽에 만든다"
    claim: "메인 쪽에 만드는 것이 거절되면 자기 worktree 안쪽에 겹쳐 만들라고 지침이 정해 둔다."
    touches: []
    decides: [OQ2]
  - id: RC4
    path: "plugins/spec-distill/references/conducting-step-3.md"
    anchor: "하위 agent 의 자리 — git switch --ignore-other-worktrees <에픽 브랜치>"
    claim: "담당 agent 는 isolation: worktree 로 떠서 에픽 브랜치로 옮겨 커밋한다. 공식 규칙의 「새 커밋이 있으면 남는다」에 걸리는 쓰임이다. 놓은 옛 worktree 는 ledger cleanup-check 뒤 정리하라고 적혀 있다."
    touches: []
    decides: [OQ1]
  - id: RC5
    path: ".git/worktrees/*/gitdir"
    anchor: "worktrees/<바깥>/.claude/worktrees/<안쪽>"
    claim: "이 기계의 등록(git 추적 파일 아님, 메인 체크아웃 /Users/jeonghokim/Downloads/devbrew/.git/worktrees) 가운데 겹친 것은 12개다: qg-base/head 6 · qg-probe-team-check 1 · 로드맵과 에픽 이름 5. 겹친 agent-* 는 0개다. 누가 만들었는지는 이름으로만 짐작했다."
    touches: []
    decides: [OQ2]
  - id: RC6
    path: ".git/worktrees/agent-*/HEAD"
    anchor: "HEAD · locked 파일"
    claim: "남은 agent-* 등록은 약 98개(손으로 셈)다. HEAD 는 6개만 feature/* 브랜치에 있고 나머지는 detached 다. worktree-agent-* 브랜치에 선 것은 없다. 잠긴 것은 2개다(12-21 시작 pid 47123 · 53956, 살아 있는지는 안 봤다). 각각이 왜 남았는지(미커밋 · push 안 된 커밋 · 나이)는 재지 않았다."
    touches: []
    decides: [OQ1]
  - id: RC7
    path: "plugins/project-init/hooks/hooks.json"
    anchor: "matcher: Bash|EnterWorktree"
    claim: "plugins/ 아래 hooks.json 파일은 이것 하나뿐이다. plugins · shared · scripts 를 WorktreeCreate · WorktreeRemove · cleanupPeriodDays 로 찾은 결과(앞 60줄)에는 쓰는 곳이 없었다. 사용자 설정 ~/.claude/settings.json 에도 cleanupPeriodDays · worktree · TMPDIR 이 없어 기본 30일로 보인다."
    touches: []
    decides: [OQ1]

unanswered: "직접 돌려 재지 못했다(읽기 전용). 남은 물음: (1) agent 가 커밋 없이 다른 브랜치로 switch 만 했을 때의 판정 (2) 2.1.357 에서 worktree 안의 세션이 isolation: worktree 나 claude --worktree 로 만들 때의 자리 (3) 주기 정리가 훅이 만든 worktree · 겹친 worktree · detached worktree 를 거두는지 (4) 비정상 종료 때 SessionEnd 가 도는지의 공식 서술 (5) SubagentStop 과 자동 정리의 순서"
```

### 조사 2 — repo-researcher · R1 · 묶음 1

레포 루트는 /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/conductor-resource-use 이고, `path` 칸은 계약대로 레포 상대경로다. Read · Grep · Glob 으로만 봤고 명령이나 테스트는 돌리지 않았다. 「찾지 못했다」 는 검색한 범위에서 없었다는 뜻이다.

```yaml
repo_claims:
  # agent-* 워크트리
  - {id: RC1, path: plugins/spec-distill/skills/epic-conductor/references/qg-review.md, anchor: "### 보내기 — Agent( … isolation: \"worktree\", run_in_background: true", line: 218, claim: "qg 담당자는 리뷰마다 새 격리 worktree(하니스의 agent-*)로 뜬다. 첫 리뷰 · 좁은 재리뷰 · 이름으로 청한 리뷰가 같은 틀을 쓴다. 자기 worktree 에서 git fetch 뒤 git switch --detach origin/HEAD 로 선다(193행).", touches: [], decides: [OQ1]}
  - {id: RC2, path: plugins/spec-distill/skills/epic-conductor/references/qg-review.md, anchor: "보낸 담당자는 `ledger add … --section \"살아 있는 agent\" --cells \"<하니스가 준 agent 이름> · <에픽 번호> · qg 리뷰 · <worktree> · <때>\"`", line: 42, claim: "qg agent 의 worktree 경로를 적으라는 곳은 `## 살아 있는 agent` 줄뿐이다. 이 파일이 `## 자원` 에 적으라는 것은 보관 폴더(files/report/qg-…)이고, agent worktree 를 자원에 적거나 지우라는 지시는 찾지 못했다.", touches: [], decides: [OQ1]}
  - {id: RC3, path: plugins/spec-distill/scripts/qg_review_state.py, anchor: "c_open — `_ledger(L.add_resource, …)`", line: 424, claim: "머지 앞 리뷰의 open 이 자원에 자동으로 적는 것은 보관 폴더 한 줄이다. 이때 agent 는 아직 뜨기 전이다. spec-distill 의 비테스트 스크립트에서 add_resource 를 부르는 곳은 여기와 ledger add 명령(c_add) 둘뿐이라, 나머지 자원 줄은 리더가 손으로 적는다.", touches: [], decides: [OQ1]}
  - {id: RC4, path: plugins/spec-distill/references/conducting-step-1.md, anchor: "표에만 있고 원천에 없는 줄은 지우고(`ledger drop`)", line: 7, claim: "agent 가 끝나면 `## 살아 있는 agent` 줄이 지워진다. qg agent 는 그 줄이 worktree 경로의 유일한 장부 기록이라, 줄이 빠지면 장부에서 경로도 사라진다.", touches: [], decides: [OQ1]}
  - {id: RC5, path: plugins/spec-distill/references/conducting-step-3.md, anchor: "돌아오면 agent 가 쓴 worktree 를 `## 자원` 의 그 에픽 worktree 로 바꿔 적고", line: 14, claim: "계획 · 구현 agent 의 worktree 는 돌아온 뒤 자원의 에픽 worktree 로 바꿔 적고 workspace.py own 도 부른다. 에픽 브랜치를 쥐는 agent 에 대한 규칙이라, 브랜치를 쥐지 않는 qg agent 에는 해당하지 않는다.", touches: [], decides: [OQ1]}
  - {id: RC6, path: plugins/spec-distill/references/conducting-step-4.md, anchor: "걸음 4 는 걸음 3 이 놓은 옛 에픽 worktree 만 지운다", line: 7, claim: "걸음 4 는 옛 에픽 worktree 하나만 지운다. 지금 에픽 worktree 와 그 에픽의 다른 agent worktree 는 같은 agent 를 이어 부를 수 있게 걸음 6 까지 둔다. 세션 담당자 길에서는 걸음 4 가 아무것도 지우지 않는다(8행).", touches: [], decides: [OQ1]}
  - {id: RC7, path: plugins/spec-distill/references/conducting-step-6.md, anchor: "`## 자원` 에 적힌 그 에픽의 다른 agent worktree 도 같은 방법으로 지운다", line: 4, claim: "머지 뒤 지우는 agent worktree 는 자원에 적힌 것뿐이다. 조건은 에픽이 「머지됨」 이고 그 에픽의 살아 있는 agent 줄이 없는 것이다. 자원에 없는 qg agent worktree 는 대상이 아니고, 머지되지 않는 에픽의 것도 남는다.", touches: [], decides: [OQ1]}
  - {id: RC8, path: plugins/spec-distill/scripts/conductor_sync.py, anchor: "counts · left_rows — `if sec == \"자원\": return row[\"종류\"] == LEFT_KIND`", line: 627, claim: "맞추기의 「머지 뒤 일이 남은 에픽」 은 장부 줄만 센다(끝나지 않은 작업 · 종류가 worktree 인 자원 · 살아 있는 agent). 장부에 없는 worktree 와 종류가 다른 자원(files/tmp · 대조 사본)은 이 수에 들지 않는다.", touches: [], decides: [OQ1]}
  - {id: RC9, path: plugins/spec-distill/scripts/conductor_ledger.py, anchor: "_plan_and_held · _remove_user_worktree · may_unlock", line: 1046, claim: "cleanup --path 는 등록된 worktree 를 중첩된 것까지 안쪽부터 지운다. 바뀐 파일 · 추적 안 된 파일 · SDD 작업 폴더 · 어느 ref 에도 닿지 않는 detached 커밋 · 풀 수 없는 잠금 가운데 하나라도 있으면 아무것도 지우지 않고 rc 1 이다. 표지를 쥔 세션만 부를 수 있고, 자원 줄이 없는 worktree 도 경로만 주면 받는다.", touches: [], decides: [OQ1]}
  - {id: RC10, path: plugins/spec-distill/scripts/conductor_ledger.py, anchor: "may_unlock — 「주인이 죽었으면 푼다 … explicit(…--unlock…)일 때만 푼다」", line: 208, claim: "agent worktree 의 잠금 사유에는 띄운 세션의 pid 가 든다. 그 프로세스가 살아 있으면 agent 가 끝났어도 --unlock 없이는 지워지지 않는다. Claude agent 꼴이 아닌 잠금은 --unlock 으로도 풀지 않는다.", touches: [], decides: [OQ1]}
  - {id: RC11, path: plugins/spec-distill/scripts/conductor_ledger.py, anchor: "c_orphans — `stray = [w for w in items[1:] if w[\"path\"] not in known and not _merge_copy(…)]`", line: 1285, claim: "orphans 는 이 로드맵 자원에 없는 등록 worktree 를 모두 「주인 모름」 으로 보이기만 하고 지우지 않는다. 다른 로드맵 · 다른 세션의 것도 함께 나온다. 대조 사본은 빼고, files/ 폴더는 보지 않는다.", touches: [], decides: [OQ1, OQ4]}
  - {id: RC12, path: plugins/spec-distill/references/conducting-step-1.md, anchor: "`ledger orphans --roadmap <로드맵>` 의 「주인 모름」 worktree(고른 것만 지운다. 추천을 달지 않는다 — 주인 모를 worktree 를 지울지는 사용자만 안다)", line: 5, claim: "주인 모를 worktree 는 세션이 표지를 처음 잡았을 때(conductor_sync.py seg_orphans)와 걸음 7 에서만 보이고, 사용자가 고른 것만 지운다. 고르지 않으면 남는다.", touches: [], decides: [OQ1]}
  - {id: RC13, path: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md, anchor: "§2.3 — 「`git worktree list` 를 훑어 `agent-*` 를 짚어 내는 길은 쓰지 않는다 — 다른 세션의 agent 와 가를 수 없다.」", line: 145, claim: "agent worktree 경로의 출처는 Agent 도구 결과로 한정돼 있다(설계가 모델 판단으로 표시). 결과를 받지 못했거나 옮겨 적지 않은 agent-* 는 이 정리 밖이다.", touches: [], decides: [OQ1, OQ4]}
  - {id: RC14, path: shared/workspace/workspace-convention.md, anchor: "주인 모름 | devbrew 밖에서 만든 worktree 와 결과를 받지 못한 하니스의 `agent-*` 는 `owner.state` 가 `none`", line: 126, claim: "로드맵 지휘 밖에서 띄운 agent 의 worktree 를 치우는 자리는 두 플러그인과 shared 에서 찾지 못했다. ledger cleanup 은 --roadmap 과 표지가 있어야 불린다. devbrew 안에 남는 길은 어떤 로드맵의 orphans 목록에서 사용자가 고르는 것뿐이다.", touches: [], decides: [OQ1]}
  - {id: RC15, path: docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md, anchor: "주기 청소는 Claude 가 하위 agent · 배경 세션용으로 만든 worktree 를 cleanupPeriodDays 보다 오래되면 지운다", line: 1245, claim: "레포에 남은 앞 조사 기록이다(이번에 웹으로 다시 확인하지 않았다). 하니스 청소는 기본 30일이 지난 하위 agent worktree 를 지우되 바뀐 파일 · 추적 안 된 파일 · 올리지 않은 커밋이 있으면 남기고, 깨끗하고 새 커밋이 없는 것은 바로 지울 수 있다고 적혀 있다. 1261–1290행은 문서와 다르게 지웠다는 보고도 싣는다.", touches: [], decides: [OQ1]}

  # files/tmp
  - {id: RC16, path: plugins/spec-distill/references/conductor-dispatch.md, anchor: "5. **임시 폴더.** `TMPDIR` 를 이 agent 몫 폴더(리더가 … resource-dir … --kind tmp --name <agent 이름>` 으로 만들어 `## 자원` 에 적은 것)로 준다", line: 38, claim: "files/tmp/<agent 이름> 은 리더가 만들어 자원에 적고 agent 의 TMPDIR 로 준다. agent 는 변이 사본만 바로 지우고 폴더는 머지 뒤 리더가 지운다. 셸로도 막히면 레포 밖 다른 임시 자리를 쓰고 경로를 보고하게 한다.", touches: [], decides: [OQ1]}
  - {id: RC17, path: plugins/spec-distill/scripts/conductor_ledger.py, anchor: "c_cleanup_epic — `if not (kind in (\"merge\", \"pack\") or (kind == \"file\" and path.parent.resolve().name == \"tmp\")): continue`", line: 1207, claim: "cleanup --epic 은 에픽 칸이 글자로 같은 자원 줄만 돌며 files/tmp · 대조 사본 · 리뷰 묶음을 지운다. worktree · relay · report 는 지우지 않는다. 살아 있는 agent 절에 같은 이름이 있으면 건너뛴다(rc 1). 디스크의 files/tmp 를 훑지 않아 줄이 없는 폴더는 잡지 못한다.", touches: [], decides: [OQ1]}
  - {id: RC18, path: plugins/spec-distill/scripts/conductor_ledger.py, anchor: "c_resource_dir — `print(resource_dir(…))`", line: 2402, claim: "resource-dir 은 폴더를 만들고 경로만 낸다. 자원 줄은 적지 않는다. 리더가 ledger add 를 빠뜨리면 자원 줄을 보는 cleanup --epic · resources 에도, worktree 만 보는 orphans 에도 나오지 않는다.", touches: [], decides: [OQ1]}
  - {id: RC19, path: docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md, anchor: "Non-goals — 「이미 쌓인 것(지금의 `$TMPDIR` 6,000여 개 · 캐시 1.3GB · 열린 로드맵의 `files/tmp`)을 지우기」", line: 48, claim: "열린 로드맵의 files/tmp(그때 2.4GB · 931MB)는 이 수리가 일부러 남겼고, 머지 뒤 수와 크기를 보이고 확인받아 지우기로 미뤘다(230행). PR 이 여럿인 에픽은 마지막 PR 머지까지 남는다고도 적었다(73행).", touches: [], decides: [OQ1, OQ4]}

  # 스위트 대조 사본
  - {id: RC20, path: plugins/spec-distill/scripts/merge_check.py, anchor: "run — `finally: … drop_tmps(tmps) … drop_copy(root, d, work)`", line: 849, claim: "대조 사본은 <지휘 폴더>/<로드맵>/merge-check/run-<시각>-<pid>/{base,merged} 에, 테스트 임시 폴더는 $TMPDIR/merge-check-{base,merged}-* 에 만들고(TMPDIR 이 없으면 실행 폴더 안) finally 가 지운다. 파일에 신호 처리기가 없어 SIGTERM · SIGKILL 로 죽으면 finally 가 돌지 않는다(코드로 읽은 것, 돌려 보지 않았다).", touches: [], decides: [OQ1]}
  - {id: RC21, path: plugins/spec-distill/skills/epic-conductor/references/merge-prep.md, anchor: "`merge_check.py run --roadmap {{로드맵}} --branch {{브랜치}} --keep-merged`", line: 37, claim: "에픽 PR 의 대조는 --keep-merged 로 돌아 합친 사본이 정상 끝에도 남고, 다시 돌 때마다 새 run-* 이 생긴다. 담당자는 기계 상태를 쓰지 못해(17행) 경로를 결과 파일 `## 리더가 할 것` 에만 적고, 리더가 받은 뒤 지운다(conducting-step-5.md 14행).", touches: [], decides: [OQ1]}
  - {id: RC22, path: plugins/spec-distill/references/conducting-step-7.md, anchor: "두 명령에 나오지 않는 스위트 대조 사본(`## 자원` 에 적히지 않은 것)은 … `git worktree list` 에서 이 로드맵의 `merge-check/run-*` 로 찾아 정리", line: 5, claim: "자원에 없는 대조 사본을 거두는 마지막 자리는 로드맵 끝의 걸음 7 이다. 끝나지 않은 로드맵의 사본은 그때까지 남는다.", touches: [], decides: [OQ1]}

  # quality-gates 의 사본 · 임시 폴더
  - {id: RC23, path: plugins/quality-gates/scripts/qg-worktree.sh, anchor: "make_detached_worktree — `main_root=$(git rev-parse --show-toplevel)` · `parent=\"$main_root/.claude/worktrees\"`", line: 156, claim: "qg-base-<sid8> · qg-head-<sid8> 는 지금 서 있는 worktree 꼭대기의 .claude/worktrees 아래에 생긴다. 변수 이름은 main_root 이지만 메인 체크아웃을 찾지 않으므로, worktree 안에서 돌면 그 안에 중첩된다.", touches: [], decides: [OQ2]}
  - {id: RC24, path: plugins/quality-gates/skills/quality-pipeline/references/differential-test.md, anchor: "## D6 트리 정리 — 모든 종료 경로", line: 294, claim: "qg 사본은 스크립트 트랩이 아니라 모델이 돌리는 펜스(D6 · SKILL.md 1453행 「리뷰 트리 지우기」)가 지운다. 세션이나 agent 가 끊기면 돌지 않는다. 그 뒤 거두는 것은 같은 자리에서 같은 세션 id 앞 8자로 다시 도는 qg 의 clear_stale_copy(qg-worktree.sh 125행)이고, 다른 세션의 것은 review-diff.sh 480행이 알리기만 한다.", touches: [], decides: [OQ1]}
  - {id: RC25, path: plugins/quality-gates/scripts/qg-worktree.sh, anchor: "memo-init — `mktemp -d \"${TMPDIR:-/tmp}/qg-memo.XXXXXX\"`", line: 315, claim: "실행 메모는 TMPDIR 에 생기고 D8 펜스의 memo-drop 이 지운다. 경로를 세션 폴더에 적는 자리는 찾지 못해, 끊긴 실행의 메모를 다음 실행이 거두는 길도 찾지 못했다. qg-run.* 은 run-tmp.txt 에 경로를 적어 같은 세션 폴더의 다음 P2 가 지운다(SKILL.md 79행 · 375행).", touches: [], decides: [OQ1]}
  - {id: RC26, path: plugins/quality-gates/scripts/qg-gc.py, anchor: "ROOT = Path(\".claude/quality-gates\") · TTL default 24", line: 25, claim: "qg 세션 폴더는 다음 qg 시작 때(setup-qg.sh 306행) 지금 worktree 꼭대기의 것만 24시간 기준으로 지운다. agent worktree 안의 세션 폴더는 거기서 qg 가 다시 돌지 않으면 그 worktree 가 지워질 때까지 남는다.", touches: [], decides: [OQ1]}
  - {id: RC27, path: shared/test-selection/run-test-selection.sh, anchor: "use_tree_pycache · tree_setup_tmp", line: 352, claim: "차등 테스트의 바이트코드 캐시(qg-pycache)와 준비 명령의 임시 폴더(qg-tmp)는 일회용 worktree 의 git 관리 폴더 안에 둬 git worktree remove 와 함께 사라진다. 사본이 남으면 함께 남는다. 테스트 러너 자신에는 이 TMPDIR 을 주지 않아(359–361행 주석) 러너가 만든 임시 파일은 이 정리에 들지 않는다.", touches: [], decides: [OQ1]}

  # codex 러너
  - {id: RC28, path: plugins/quality-gates/scripts/run_codex_reviewer.sh, anchor: "`trap '_degrade_if_empty …; rm -rf -- \"$SCRATCH\" …' EXIT`", line: 172, claim: "qg-codex-rev.* 는 EXIT 트랩이 지운다. 형제 둘도 같다 — run_artifact_codex_reviewer.sh 113행(qg-art-codex.*), shared/docreview/scripts/run_docreview_codex_reviewer.sh 92행(docreview-codex.*). SIGKILL 에는 트랩이 돌지 않고, 남은 폴더를 나중에 거두는 코드는 찾지 못했다.", touches: [], decides: [OQ1]}
  - {id: RC29, path: shared/tests/abort_trigger.sh, anchor: "SIGTERM 을 쓰는 근거: bash 3.2.57 에서 SIGTERM 은 EXIT 트랩을 실행한다(실측)", line: 13, claim: "SIGTERM 종료에는 EXIT 트랩이 돈다고 레포가 실측으로 적었다. 같은 주석은 Bash 도구 시간 초과를 SIGTERM 과 「같은 계열」 로 묶지만 도구가 실제로 보내는 신호를 쟀다고는 적지 않았다. codex 호출에는 자체 시간 제한이 없어 Bash 도구의 시간 초과가 뒷받침이다(run_codex_reviewer.sh 242행 주석).", touches: [], decides: [OQ1]}
  - {id: RC30, path: shared/codex/runner_common.sh, anchor: "codex_profile_name — `errf=\"$(mktemp \"${TMPDIR:-/tmp}/codex-profile.XXXXXX\" …)\"`", line: 120, claim: "codex-profile.* 는 갈래마다 rm -f 로 지우고 트랩은 없어, 그 짧은 구간에 죽으면 남는다. plugins/quality-gates/scripts/with-suite-lock.sh 44행의 qg-suite-lock.* 도 트랩이 없어, 감싼 명령이 도는 동안 끊기면 남는다.", touches: [], decides: [OQ1]}

  # 에픽 · 진입 워크트리의 자리
  - {id: RC31, path: plugins/spec-distill/scripts/conductor_ledger.py, anchor: "c_worktree_path — `main_checkout = Path(worktrees(root)[0][\"path\"])`", line: 2375, claim: "에픽 worktree 자리는 어디서 부르든 메인 체크아웃의 .claude/worktrees/<이름> 이다. 경로만 내고 만들지는 않는다.", touches: [], decides: [OQ2]}
  - {id: RC32, path: plugins/spec-distill/references/conducting-step-3.md, anchor: "세션이 격리된 worktree 안이어서 그 경로에 만드는 것이 거절되면 자기 worktree 안쪽에 만든다", line: 7, claim: "거절되면 메인 꼭대기를 자기 worktree 꼭대기로 바꾼 경로에 중첩해 만든다(2026-12-01 실측이라 적음). 그 자리는 세션 worktree 가 지워지면 함께 사라진다고 밝힌다. 한 층에 만드는 방법은 이 규칙과, 그 원인인 거절에 닿는다.", touches: [], decides: [OQ2]}
  - {id: RC33, path: plugins/spec-distill/skills/context-build/references/worktree-entry.md, anchor: "`EnterWorktree(name=<kebab-topic>)` … `workspace.py own --worktree . --purpose context-build`", line: 95, claim: "context-build 는 진입 worktree 를 만들고 주인만 적으며, 이 파일에 지우는 지시는 없다. intent-sync 도 같고(SKILL.md 171–173행), 「사람의 정상 종료 후 워크트리 정리」 는 실측 밖이라 단정하지 않는다고 적었다(183–185행). hc-workspace-convention 계획의 짝 표(57행)도 intent-sync 의 지우기 칸을 「—」 로 뒀다.", touches: [], decides: [OQ1]}

  # 「판정하지 않는다」 와 앞선 결정
  - {id: RC34, path: docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md, anchor: "하지 않는 것 — 「거두는 동작. #393 몫이다. 목록은 상태만 보이고 「지워도 된다」고 판정하지 않는다.」", line: 44, claim: "적힌 이유는 역할 나누기다. 이 설계는 자리를 잊는 쪽을 고치고 지우기는 #393 이 맡으며, 정리 길은 하나여야 한다(C7). 별도 한계로, 세션 칸은 한 프로세스 안의 하위 agent 를 볼 수 없어 「안 씀」 이라 말하지 못한다고 적었다(146행).", touches: [], decides: [OQ1, OQ4]}
  - {id: RC35, path: docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md, anchor: "## 미룸 — 「주인 기록은 실패해도 경고만 내는 덤이라 지울지 가르는 근거로 쓰지 않고, 가르기는 git 이 보이는 상태(잠금 · 변경 · 안 올린 커밋 · 살아 있는 agent)로 한다(사용자 결정 2026-12-10)」", line: 292, claim: "지울지 가를 때 주인 기록을 근거로 쓰지 않는 것은 사용자 결정으로 적혀 있다. 「devbrew 가 만들었다」 는 기록을 지우는 조건으로 삼는 방법은 이 결정과 부딪친다.", touches: [], decides: [OQ1]}
  - {id: RC36, path: docs/superpowers/intent/2026-12-09-hc-workspace-convention-intent.md, anchor: "워크트리 자리를 한 곳으로 모으지는 않는다(자리는 도구 기본대로 두고 기록으로 안다). 정리 길은 하나여야 한다.", line: 23, claim: "앞선 의도 기록은 자리를 한 곳으로 모으지 않는다고 정했다. tmp-cleanup 설계의 결정 기록(242행)도 「worktree 자리 통일은 하지 않는다」 이고, 다시 쌓이면 새 이슈로 넘긴다고 적었다(231행). OQ2 의 「한 층」 은 이 기록과 다른 방향이다.", touches: [], decides: [OQ2, OQ4]}

  # 진행 중인 로드맵과 겹치는 파일
  - {id: RC37, path: docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md, anchor: "### E1 — 하나짜리 일의 지휘자 길과 미룬 것 정하기 · 경로 예약", line: 20, claim: "이 로드맵의 E1 은 conductor_ledger.py · conducting-step-3~7 · conducting-manual.md · qg-review.md · worktree-entry.md · intent-sync/SKILL.md 를 경로 예약했다. 위 만들기 · 치우기 지시 대부분이 이 파일들에 있다. 범위의 「안 한다」 에는 하나짜리 일에서 머지 뒤 정리를 줄이는 것이 들어 있다. conductor-dispatch.md · conducting-step-1.md · merge-prep.md · merge_check.py · workspace.py · qg-worktree.sh 는 예약에 없다.", touches: [], decides: [OQ4]}
  - {id: RC38, path: docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md, anchor: "### E5 — quality-pipeline 나누기와 이어 가기", line: 52, claim: "이 로드맵의 E5 는 quality-pipeline 을 단계 파일로 나누고 qg-review.md 도 나눈다. qg agent 를 띄우는 지시(RC1 · RC2)와 qg 사본을 지우는 펜스(RC24)가 든 파일이 옮겨질 수 있다.", touches: [], decides: [OQ4]}
unanswered: "agent-* 98개가 왜 하니스의 바로 지우기에 걸리지 않았는지와 Bash 도구 시간 초과가 실제로 보내는 신호는 레포가 답하지 못한다. files/tmp 2.3GB 가 자원 줄 누락 · 머지 전 · 옛 잔여 가운데 무엇인지는 git 밖 장부를 보지 않아 모른다. conductor-context-economy 로드맵의 경로 예약 줄은 대부분 내용을 읽지 못했고(OQ4), roadmap-draft · spec-review 등 skill 펜스의 mktemp 는 보지 않았다. OQ3 에 닿는 근거는 이 질문에서 나오지 않았다."
```

## 만드는 자리 → 지우는 자리 → 새는 경우

| 만드는 자리 | 지우는 자리 | 새는 경우 |
|---|---|---|
| 계획 · 구현 agent `.claude/worktrees/agent-*` | 걸음 4(놓은 옛 것) · 걸음 6(자원에 적힌 것) | 에픽이 머지되지 않음 · 자원 줄 누락 · 바뀐 파일이나 풀 수 없는 잠금(rc 1) |
| qg agent `.claude/worktrees/agent-*` | 전용 자리를 찾지 못함. orphans 에서 사용자가 고를 때만 | 정상 끝에도 남을 수 있다. 장부에는 살아 있는 agent 줄뿐이고 끝나면 빠진다 |
| 지휘 밖 agent `.claude/worktrees/agent-*` | devbrew 에서는 찾지 못함. 하니스 청소(앞 조사 기록, 재확인 안 함) | 정상 끝에도 남을 수 있다 |
| 에픽 worktree: 메인의 `.claude/worktrees/<이름>`, 거절되면 세션 worktree 안쪽 | 걸음 4 · 6 의 `ledger cleanup --path` | 머지 안 됨 · 바뀐 파일 등으로 거절 |
| 진입 worktree(context-build · intent-sync) | 지시를 찾지 못함 | 정상 끝에도 남는다 |
| 대조 사본 `merge-check/run-*/{base,merged}` · `$TMPDIR/merge-check-*` | finally · 걸음 5 · 걸음 6(`--epic`) · 걸음 7 | `--keep-merged` 뒤 자원 줄 누락 · 신호로 죽음 · 로드맵이 끝나지 않음 |
| `qg-base-*` · `qg-head-*`: 지금 worktree 의 `.claude/worktrees/` | D6 · 「리뷰 트리 지우기」 펜스 · 같은 세션의 다음 실행 | 끊긴 뒤 같은 세션이 같은 자리에서 다시 돌지 않음 |
| `$TMPDIR/qg-memo.*` | D8 펜스 | 실행이 끊김(경로 기록을 찾지 못함) |
| `$TMPDIR/qg-run.*` | 끝 펜스 · 같은 세션 폴더의 다음 P2 | 끊긴 뒤 같은 세션이 다시 돌지 않음 |
| `.claude/quality-gates/<세션>` | 다음 qg 시작 때 24시간 기준 | 그 worktree 에서 qg 가 다시 돌지 않음 |
| `$TMPDIR/qg-suite-lock.*` · `codex-profile.*` | 스크립트 안의 rm(트랩 없음) | 도는 중 끊김 |
| codex 러너 `qg-codex-rev.*` · `qg-art-codex.*` · `docreview-codex.*` | EXIT 트랩(SIGTERM 에도 돈다) | SIGKILL. 나중에 거두는 코드를 찾지 못함 |
| `files/tmp/<agent 이름>` | 걸음 6 의 `cleanup --epic` | 자원 줄 누락 · 에픽 칸이 다름 · 머지 전 · 살아 있는 agent 줄이 남음 |
| `files/relay` · `files/report` | 걸음 7 | 로드맵이 끝나지 않음(설계가 일부러 둠) |

### 조사 4 — orchestrator · R1 · 묶음 2

- 확인 RC1 — 확인 — docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#정리를 자동으로 돌리는 훅 · 주기 작업 — 하지 않는 것으로 적혀 있다
- 확인 RC2 — 확인 — docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#worktree 자리 통일은 하지 않는다 — 2026-12-09 사용자 결정이고, 다시 쌓이면 새 이슈로 넘긴다고 적혀 있다
- 확인 RC3 — 확인 — docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#「에픽 worktree 는 걸음 6 까지」 — 재리뷰가 같은 agent 를 이어 부르므로 머지 뒤까지 둔다(사용자 결정 2026-12-10)
- 확인 RC4 — 확인 — docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md#주인 기록은 실패해도 경고만 내는 덤 — 지울지는 git 이 보이는 상태로 가른다(사용자 결정 2026-12-10)
- 확인 RC5 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#보낸 담당자는 ledger add — qg agent 의 worktree 는 살아 있는 agent 줄에만 적는다. 리뷰마다 새 격리 agent 를 띄우고 브랜치를 쥐지 않는다
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#c_cleanup_epic — 에픽 칸이 같은 자원 줄만 돌고 worktree 는 지우지 않는다
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#c_resource_dir — 폴더를 만들고 경로만 낸다. 자원 줄은 적지 않는다
- 확인 RC8 — 확인 — plugins/quality-gates/scripts/qg-worktree.sh#make_detached_worktree — 지금 선 worktree 꼭대기의 .claude/worktrees 에 만들어 worktree 안에서 돌면 겹친다
- 확인 RC9 — 확인 — plugins/quality-gates/scripts/run_codex_reviewer.sh#trap — 끝날 때 작업 폴더를 지운다. 남은 qg-codex-rev 4,514개는 모두 고치기 전 이름 꼴이고 고친 뒤 꼴은 0개다(ls 로 셈)
- 확인 RC10 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#resource_dir — 로드맵 2026-11-14-conductor-context-economy-brief 의 files/tmp 49개 중 32개 · 1,959MB 가 machine.md 에 없다(이름으로 셈 — 적혔다가 빠졌는지는 가리지 않았다)
- 웹 — 하니스의 주기 정리는 agent · 배경 세션용 worktree 를 cleanupPeriodDays(기본 30일) 뒤 지운다. 변경 · 추적 안 된 파일 · 안 올린 커밋이 있으면 남긴다. 같은 기간이 대화 기록 삭제에도 쓰인다 — https://code.claude.com/docs/en/worktrees (1차 · 확인 2026-12-23). 이 기계의 가장 오래된 agent worktree 는 2026-11-23 이다
- 본체 측정 — agent worktree 가 아닌 worktree 45개 중 27개는 브랜치가 이미 origin/main 에 들어갔다

## R1

### 지금 이해
남은 것은 셋으로 갈린다 — 이미 고친 누수의 잔여(codex 폴더), 30일 뒤에야 거둬지는 것(agent worktree), 아무도 거두지 않는 것(장부에 없는 files/tmp · 끝난 일의 이름 있는 worktree). 앞 답 가운데 자동 삭제와 한 층은 2026-12-09 사용자 결정과 다르다 — 의도 맞추기에서 이 사실을 밝히지 않았다. path (a) 로 확인, 질문은 path (b).
- 대체됨: agent worktree 98개가 새고 있다 → 하니스가 30일 뒤 거두고 있어 한 달 치가 쌓여 있다 (조사 3 · 4)
- 대체됨: 수리 뒤에도 codex 폴더가 샌다 → 남은 것은 모두 고치기 전 코드가 만든 것이다 (조사 4)
조사 호출 3/60 · 이 라운드 본체 직접 1
모델 짐작 추천을 수락한 답 둘(Q1 · Q2, 토큰)은 확정으로 읽지 않는다.
밀린 질문 1개 — 토큰 쪽 범위와 잣대(다음 라운드)

### 다음 결정
OQ1: 언제 무엇이 지우는가 · 추천: 일하는 자리에서 지우기
OQ2: 워크트리 한 층을 얼마나 강하게 지킬까 · 추천: 기본 자리로, 막지 않기

### 질문
끝난 워크트리와 임시 폴더를 언제 지울까요?(12-09 결정을 밝힘)
「일하는 자리에서 지우기」 — 거두면 바로 지우고 끊긴 것은 다음 지휘 · qg 시작 때
「세션 시작 훅도 두기」 — 세션마다 거둔다. 12-09 결정을 뒤집는다
「바로 지우기만」 — 끊긴 것은 목록으로만 보인다
한 층을 얼마나 강하게 지킬까요?(12-09 결정을 밝힘)
「기본으로, 막지 않기」 — 거절되면 다른 곳에 만들고 알린다
「반드시 이 자리」 — 못 만들면 멈춘다
「12-09 결정 유지」 — 자리는 두고 지우는 쪽만 고친다

### 답
→ S2 · S3

team 형식 지휘 세션의 답(2026-12-23, 사용자의 말 아님): 워크트리 · files/tmp 는 team 형식에서도 그대로 쓰인다. qg 담당자는 두 형식 모두 격리 worktree 이고 지우라는 문장은 없다. 네 파일을 고치는 열린 PR 은 #506 · #507 · #508. 토큰을 줄이는 새 일은 R5 에도 다른 남은 에픽에도 없다. 조심할 것 — qg agent 는 배경 작업을 기다리는 동안에도 끝남 알림을 낸다(최종 보고와 보관 사본을 확인한 뒤 지운다) · 질문으로 멈춘 담당자는 worktree 가 있어야 이어 부른다 · 장부에 줄이 없는 files/tmp 도 도는 담당자의 것일 수 있다. 범위가 정해지면 고칠 파일 목록을 알려 달라고 했다.

### 조사 5 — orchestrator · R2 · 묶음 3

- 웹 — 100만 토큰당 단가: Opus 5.6 은 5분 캐시 쓰기 $5 · 1시간 쓰기 $8 · 캐시 읽기 $0.20 · 출력 $20, Fable 5.2 는 $10 · $16 · $0.20 · $40 — https://platform.claude.com/docs/en/about-claude/pricing (1차 · 확인 2026-12-23)
- 본체 측정(devbrew 대화 기록 최근 14일, 공개 단가로 환산. 구독이면 실제 청구액이 아니라 견주는 값이다) — 합 $5,926: 캐시 쓰기 52%(캐시에 들지 않은 입력 제외) · 캐시 읽기 28% · 출력 21%
- 본체 측정 — 본 세션 109개가 57%, 하위 agent 가 43%(리뷰어 agent 17% · 범용 리뷰 9% · 구현 6% · qg 담당 4% · 나머지 약 6%). 종류는 agent 이름과 설명의 낱말로 갈라 어림이다
- 본체 측정 — 본 세션 $3,395 가운데 지휘 세션 16개가 49%($1,652), 구현 담당 17% · qg 14% · 앞단 7% · 그 밖 13%. 큰 세션 10개가 본 세션 비용의 50%
- 본체 측정 — 본 세션 비용의 73% 가 맥락 20만을 넘은 응답에서 났다(20–40만 52% · 40만 넘음 22%). 모델별로는 Fable 5.2 55% · Opus 5.5 29% · Opus 5.6 15%
- 본체 측정 — 한 시간 넘게 쉰 뒤 본 세션 맥락을 캐시에 다시 쓴 값 $699(전체의 12%), 그중 지휘 $441. 쉬지 않았는데 10만 토큰 넘게 다시 쓴 응답 158개 $271 — 이유는 확인하지 못했다(압축 · 모델 바꿈 · 캐시 만료 가운데 무엇인지 가르지 않았다)

### 조사 6 — blind-spot-prober · R2 · 묶음 4

**먼저 볼 것 셋**
1. **워크트리를 레포 바로 아래 한 층으로 모으면, 나란히 도는 qg 둘이 서로의 사본을 강제로 지울 수 있다(FM1).** 지금은 워크트리마다 따로 겹쳐 만들어서 피하고 있다.
2. **지우는 조건 넷 가운데 「쓰는 agent 없음」 은 지금 재료로 판정할 수 없다(HA1).** 막 태어난 agent 의 자리도 나머지 조건은 거의 만족한다.
3. **토큰은 기준선이 이미 있다.** 거기서 두드러지는 비용은 「긴 대화 다시 읽기」 만이 아니다. 5분 넘게 쉰 하위 agent 를 깨울 때의 캐시 다시 쓰기도 크다(HA4).

`decides` 는 받은 목록이 OQ3 · OQ4 둘뿐이라, 정리 쪽 항목은 대부분 빈 배열이다. 전제 번호 P<n> 은 받지 못해 `touches` 는 모두 비웠다.

```yaml
hidden_assumptions:
  - assumption: "HA1. 지우는 조건 넷을 지금 있는 재료로 판정할 수 있다"
    why_risky: >
      주인 목록은 하위 agent 를 볼 수 없고(「안 씀」이 아니라 「보이는 세션 없음」), 결과를 받지 못한 agent-* 는 주인이 「없음」으로 나온다(RC1).
      모름을 「어긋남」으로 읽으면 agent-* 98개가 매번 남아 목록만 길어진다. 「없음」으로 읽으면 살아 있는 것을 지운다.
      잠금이 없다는 것도 증거가 아니다. 공식 문서상 하니스의 잠금은 agent 의 첫 실행 동안만 막고, 이어 부른 뒤는 보장하지 않는다.
    evidence:
      - url: "https://code.claude.com/docs/en/worktrees"
        supports: current
        claim: "agent 워크트리의 잠금은 첫 실행 동안, 이어 부르기(resume) 전까지 동시 정리를 막으려는 것이다"
        source_kind: primary
        checked_at: 2026-12-23
        certainty: confirmed
        touches: []
        decides: []
  - assumption: "HA2. git 이 깨끗하고 커밋이 다른 브랜치에 있으면 잃을 것이 없다"
    why_risky: >
      git status 는 무시된 파일을 보이지 않는다. qg 결과 원본은 워크트리 안 .claude/quality-gates/<세션>/ 에 있고, 이 레포는 .claude/ 아래를 무시한다(RC2 · RC3).
      담당자가 보관 폴더로 옮기지 못하고 끝나면 워크트리는 「깨끗」 한데 유일한 결과가 그 안에 있다.
      「git 이 무시하는 파일은 함께 사라진다」 는 의도 기록에 내줌으로 적혀 있지만, 그것이 qg 결과라는 것까지는 적혀 있지 않다.
    evidence:
      - url: "https://code.claude.com/docs/en/worktrees"
        supports: current
        claim: "하니스의 종료 정리와 주기 정리도 무시된 파일을 세지 않으니, 필요한 것은 먼저 복사해 두라고 적는다"
        source_kind: primary
        checked_at: 2026-12-23
        certainty: confirmed
        touches: []
        decides: []
  - assumption: "HA3. 「일하는 자리에서 지우라」 는 지시와 다음 시작 때의 거두기면 새는 것이 멈춘다"
    why_risky: >
      앞 설계도 훅 없이 걸음의 지시와 스크립트 호출로 정리하기로 했다(RC4). 그 뒤에도 한 로드맵에서 49개 중 32개가 장부에 없었다.
      에픽 정리는 장부에 적힌 줄만 돈다(RC5). 지우는 단계를 더해도, 적기나 만들기에서 빠지는 원인이 그대로면 같은 식으로 샌다.
      거두는 주체도 비어 있다. cleanup 은 그 로드맵 표지를 쥔 세션만 부를 수 있어(RC6), 지휘 없이 도는 qg 는 이 길을 그대로 쓰지 못한다.
    evidence:
      - url: "https://github.com/anthropics/claude-code/issues/63088"
        supports: current
        claim: "리뷰어 agent 의 프롬프트에 정리 블록을 붙인 제보자가, agent 가 지시를 따르느냐에 달려 있어 잘 깨진다(brittle)고 적었다. 원인 분석은 제보자의 추정이고 이슈는 not planned 로 닫혔다"
        source_kind: secondary
        checked_at: 2026-12-23
        certainty: uncertain
        touches: []
        decides: []
  - assumption: "HA4. 낭비의 큰 몫은 「긴 대화 다시 읽기」 이고, 토큰 개수로 낭비를 가를 수 있다"
    why_risky: >
      캐시 읽기는 단가가 낮아 개수 비중이 비용 비중이 아니다. 의도 기록도 비용 비중은 확인하지 못했다고 적었다.
      기준선에서는 5분 넘게 쉰 뒤의 응답이 하위 캐시 쓰기의 57.4%(세션 A) · 25.4%(세션 C)였다.
      그 가운데 끝난 agent 를 다시 깨운 것으로 읽히는 몫은 41.5%(A) · 14.4%(C)다(RC7, 표의 값을 내가 더했다).
      그래서 「같은 담당자를 이어 부른다」 와 「새로 띄운다」 가운데 어느 쪽이 싼지는 쉰 시간과 맥락 크기에 달렸다. 한쪽을 규칙으로 정하면 틀릴 수 있다.
    evidence:
      - url: "https://code.claude.com/docs/en/prompt-caching"
        supports: both
        claim: "구독 한도 안에서 본 대화의 캐시는 1시간, 하위 agent 는 기본 5분이다. 하위 agent 는 부모의 캐시를 읽지 못하고, 이어 부르면 수명 안에서만 자기 캐시를 읽는다. subagentPromptCacheTtl 로 바꿀 수 있다"
        source_kind: primary
        checked_at: 2026-12-23
        certainty: confirmed
        touches: []
        decides: [OQ3]
      - url: "https://arxiv.org/abs/2604.22750"
        supports: both
        claim: "에이전트 작업의 소비는 입력 토큰이 대부분이고, 같은 과제도 가장 비싼 실행이 가장 싼 실행의 약 두 배를 쓴다. 많이 쓴다고 정확도가 보장되지 않는다. 한 번씩 재서 견주면 이 흔들림을 절감으로 읽을 수 있다(뒤 문장은 내 추론). 초록만 확인했다"
        source_kind: primary
        checked_at: 2026-12-23
        certainty: confirmed
        touches: []
        decides: [OQ3]

failure_modes:
  - mode: "FM1. 나란히 도는 qg 담당자 둘 가운데 뒤에 시작한 쪽이 앞쪽의 리뷰 · 테스트 사본을 강제로 지운다"
    trigger: >
      사본을 레포의 .claude/worktrees 바로 아래로 모으면서 이름(qg-base|head-<세션 id 앞 8자>)은 그대로 둘 때.
      만들기 전에 같은 이름의 사본을 --force 로 치운다(RC8). 하위 agent 들이 같은 세션 id 를 받으면 이름이 같아진다.
      지금은 각자 자기 워크트리 안쪽에 만들어 겹치지 않는다. 설계는 이름에 실행마다 다른 값을 넣을지부터 정해야 한다.
      이 레포에서 실제로 돌려 재현하지는 않았다.
    evidence:
      - url: "https://github.com/anthropics/claude-code/issues/108869"
        supports: current
        claim: "2.1.322 에서 나란히 도는 하위 agent 둘의 셸이 부모와 같은 CLAUDE_CODE_SESSION_ID 를 받았다는 제보. #108524 의 중복으로 닫혔고 고쳐졌다는 기록은 그 페이지에 없다"
        source_kind: secondary
        checked_at: 2026-12-23
        version: {used: "2.1.322", latest: "확인 안 함"}
        certainty: uncertain
        touches: []
        decides: []
  - mode: "FM2. 다른 세션의 시작 때 거두기가 막 만들어졌거나 읽기만 하는 살아 있는 agent 의 자리를 지운다"
    trigger: >
      새 agent 의 자리는 변경이 없고 커밋이 main 에 있어 조건 대부분을 태어나면서 만족한다. 남는 방어는 판정할 수 없는 「쓰는 agent 없음」 하나다(HA1).
      여러 지휘와 qg 가 함께 도는 레포라 시작이 겹친다. 2026-10-30 사고와 같은 모양이다.
      남의 세션이 만든 것까지 거둘지, 자기 것만 거둘지가 갈림이다.
    evidence:
      - url: "https://github.com/anthropics/claude-code/issues/35862"
        supports: current
        claim: "하니스의 오래된 워크트리 정리도 다른 세션의 살아 있는 agent 워크트리를 제외하지 않는다는 제보. 제보자가 코드를 읽어 추론한 것이고 재현하지 않았다. not planned 로 닫혔다"
        source_kind: secondary
        checked_at: 2026-12-23
        version: {used: "2.1.78", latest: "확인 안 함"}
        certainty: uncertain
        touches: []
        decides: []
  - mode: "FM3. 결과를 거두자마자 지운 뒤 같은 담당자를 이어 부르면, 그 agent 가 리더의 워크트리에서 일한다"
    trigger: >
      끝남 알림을 「결과를 거뒀다」 로 읽을 때. 배경 작업을 기다리는 qg, 질문으로 멈춘 담당자, 지적을 돌려받을 구현 담당자, 재리뷰할 리뷰어가 해당한다.
      레포가 이미 이 동작을 적어 두었다(RC9). 구현 담당자의 자리는 머지 앞 리뷰가 끝날 때까지 다시 쓰인다(RC10).
      「작업이 끝났다」 의 정의가 역할마다 다르다 — qg 담당자는 판정을 옮긴 뒤, 구현 담당자는 머지 뒤다.
    evidence:
      - url: "https://code.claude.com/docs/en/sub-agents"
        supports: current
        claim: "끝난 하위 agent 도 SendMessage 로 같은 id 의 새 실행으로 이어지고 다시 도는 것으로 보인다. 워크트리가 지워진 agent 를 이어 부르면 어떻게 되는지는 내가 읽은 범위(페이지의 앞 100,000자)에 없었다"
        source_kind: primary
        checked_at: 2026-12-23
        certainty: confirmed
        touches: []
        decides: []
  - mode: "FM4. 토큰이 준 것처럼 보이지만 일꾼 몫이 측정에서 빠졌거나, 고친 글이 곧 갈아엎을 파일에 들어간다"
    trigger: >
      측정: 일꾼이 별도 세션으로 뜨는 형식이 되면 옛 집계 규칙이 일꾼 몫을 놓쳐 가짜 절감이 난다고 기준선이 경고한다(RC11).
      재측정은 R5 의 일인데 R5 는 그 로드맵의 나머지 에픽을 모두 기다린다(RC12). R5 결과를 기다리면 사용자가 원하지 않은 의존이 생기고, 안 기다리면 같은 규칙으로 따로 재야 한다.
      글: 고칠 qg-review.md 와 spec-distill 의 references 는 skill 크기 로드맵과 다른 로드맵들이 이미 예약했다(RC13).
      그 skill 크기 일은 토큰 줄이기를 목표에서 뺐으므로(RC14) 토큰 쪽 주인은 거기 없다.
    evidence:
      - url: "https://code.claude.com/docs/en/costs"
        supports: current
        claim: "agent team 은 팀원마다 자기 맥락을 갖는 별도 인스턴스라 사용량이 팀 크기와 도는 시간에 따라 늘고, 팀원이 plan 모드로 돌 때 보통 세션의 약 7배를 쓴다. 이것은 Claude Code 의 agent teams 이야기이고 devbrew 의 team 형식과 같은 것이 아니다"
        source_kind: primary
        checked_at: 2026-12-23
        certainty: confirmed
        touches: []
        decides: [OQ3, OQ4]

confidence: 0.8

repo_claims:
  - id: RC1
    path: "shared/workspace/workspace-convention.md"
    anchor: "한 프로세스 안에서 도는 하위 agent(`agent-*` 등)는 둘 다 못 본다"
    line: 122
    claim: "세션 칸은 하위 agent 를 못 본다. 126줄은 결과를 받지 못한 agent-* 의 주인이 none 이라 적고, 14줄은 목록이 「지워도 된다」 를 판정하지 않는다고 정한다"
    touches: []
    decides: []
  - id: RC2
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "RD=\"${TOP}/.claude/quality-gates/<session-id>\""
    line: 78
    claim: "qg 결과 폴더는 도는 워크트리 안에 있다. .gitignore 214–220줄이 .claude/ 아래를 agents/ 만 빼고 무시한다"
    touches: []
    decides: []
  - id: RC3
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def dirty_lines"
    line: 232
    claim: "지우기 전 확인은 git status · 실행 방식 작업 폴더(SDD_WORKSPACE) · 닿지 않는 detached HEAD 셋만 본다. qg 결과 폴더는 보지 않는다"
    touches: []
    decides: []
  - id: RC4
    path: "docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md"
    anchor: "정리를 자동으로 돌리는 훅 · 주기 작업. 정리는 걸음 4 · 6 의 지시와 스크립트 호출로 한다."
    line: 164
    claim: "앞 설계도 훅 없이 지시로 정리하기로 했다. 231줄은 다시 쌓이면 자리 통일 · 중첩 금지를 새 이슈로 하자고 적었다"
    touches: []
    decides: []
  - id: RC5
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def c_cleanup_epic"
    line: 1207
    claim: "에픽 단위 정리는 `## 자원` 의 줄만 돈다. 적히지 않은 폴더는 찾지 않는다"
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "읽기 전용 — 표지를 쥔 세션"
    line: 1252
    claim: "cleanup 은 그 로드맵 표지를 쥔 세션이 아니면 종료 코드 5 로 멈춘다"
    touches: []
    decides: []
  - id: RC7
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/token-baseline.md"
    anchor: "### 5분 넘는 기다림 뒤의 캐시 쓰기"
    line: 122
    claim: "2026-10 의 로드맵 하나를 잰 값이다. 하위의 기다림 뒤 캐시 쓰기는 A 57.4% · C 25.4%. 다시 깨운 것으로 읽히는 몫은 A 31.8+9.7%, C 11.8+2.6% 다(144줄)"
    touches: []
    decides: [OQ3]
  - id: RC8
    path: "plugins/quality-gates/scripts/qg-worktree.sh"
    anchor: "wt=\"$parent/qg-${prefix}-${sid_short}\""
    line: 178
    claim: "이름이 세션 id 앞 8자뿐이고, clear_stale_copy(125줄)가 같은 이름의 브랜치 없는 사본을 --force --force 로 지운 뒤 다시 만든다. 쓰는 중인지는 보지 않는다"
    touches: []
    decides: []
  - id: RC9
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "끝나 worktree 가 지워진 격리 agent 는 깨우면 리더의 worktree 에 다시 묶이니 새 격리 agent 를 보낸다"
    line: 69
    claim: "지운 뒤 이어 부르면 리더의 자리에서 일하게 된다고 레포가 적어 두었다"
    touches: []
    decides: []
  - id: RC10
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "그 구현 담당자의 격리 worktree 가 남아 있으면 이어 부르고"
    line: 311
    claim: "막는 지적은 같은 구현 담당자를 이어 불러 고친다. qg 담당자도 질문으로 멈췄으면 워크트리가 있어야 이어 부른다(286줄)"
    touches: []
    decides: []
  - id: RC11
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/token-baseline.md"
    anchor: "같은 규칙으로 재도 일꾼 몫이 빠져 가짜 절감이 나온다"
    line: 289
    claim: "기준선은 지휘 세션 하나와 그 subagents 폴더를 전제한다. 구조가 바뀌면 귀속 규칙을 먼저 다시 정해야 한다"
    touches: []
    decides: [OQ3, OQ4]
  - id: RC12
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### R5 — 이전 · 재측정"
    line: 136
    claim: "재측정 비교는 R5 의 범위이고 의존이 R1 · R2 · R3 · E1–E6 이다(138–139줄). 188줄에는 이어 가기보다 세션을 죽이고 다시 띄우는 쪽이 낫다는 말이 인용돼 있다 — 토큰 방법을 정할 때 함께 볼 것(누구의 말인지는 앞뒤를 다시 확인할 것)"
    touches: []
    decides: [OQ3, OQ4]
  - id: RC13
    path: "docs/superpowers/intent/2026-12-23-skill-size-compaction-brief-context.md"
    anchor: "다른 로드맵의 예약(2026-12-23 15:16 에 확인)"
    line: 258
    claim: "화면 글 로드맵 E8 이 epic-conductor 폴더(qg-review.md 포함)와 spec-distill references 를, qg 다시 짜기 E5 가 quality-pipeline 과 qg-review.md 를 예약했다(260 · 262줄). 지금 상태는 다시 확인하지 않았다"
    touches: []
    decides: [OQ4]
  - id: RC14
    path: "docs/superpowers/intent/2026-12-23-skill-size-compaction-brief-context.md"
    anchor: "Non-goal: 전체 글의 양이나 토큰 비용 줄이기를 목표로 삼기"
    line: 196
    claim: "skill 크기 일은 토큰 줄이기를 목표로 삼지 않는다"
    touches: []
    decides: [OQ3, OQ4]
```

**약해서 뺀 것 하나**
- 하니스의 30일 정리가 변경이 있는 워크트리까지 지웠다는 제보가 있다(https://github.com/anthropics/claude-code/issues/74719).
- 재현되지 않은 채 닫혔고, 공식 문서는 변경이나 올리지 않은 커밋이 있으면 남긴다고 적는다. 「남겨 보인다」 로 둔 것이 30일 뒤에도 있으리라는 보장으로만 쓰지 않으면 된다.

**확인하지 못한 것**
- 셸을 돌리지 못해 디스크 수치와 98개의 상태는 framing 의 값을 그대로 썼다.
- claudeissues.com 은 열리지 않아 GitHub 원 이슈로 대신 확인했다.


### 조사 7 — orchestrator · R2 · 묶음 5

- 확인 RC11 — 확인 — plugins/quality-gates/scripts/qg-worktree.sh#clear_stale_copy — 이름이 같은 브랜치 없는 사본을 --force 로 지우고 다시 만든다. 이름은 세션 id 앞 8자뿐이다. 실측: agent 워크트리들 안의 qg 세션 폴더 가운데 같은 id 앞 8자가 최대 10곳에 있다
- 확인 RC12 — 확인 — .gitignore#/.claude/* — .claude/quality-gates 아래 결과는 git status 에 나오지 않는다. 결과 폴더가 든 agent 워크트리는 97개 중 82개다(97 — 오늘 앞서 셌을 때는 98)
- 확인 RC13 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#끝나 worktree 가 지워진 격리 agent 는 깨우면 — 리더의 worktree 에 다시 묶이니 새 격리 agent 를 보낸다
- 확인 RC14 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/token-baseline.md#5분 넘는 기다림 뒤의 캐시 쓰기 — 지휘 본체의 캐시 쓰기 가운데 한 시간 넘게 쉰 뒤의 몫이 A 56.2% · C 64.4%
- 확인 RC15 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#꼭 이어서 해야하는거 아니면 — 「휴식이런거 보다 세션을 죽이고 다시 띄우는게 좋고 그걸 위해 우리 파일 구조를 만든거자나」 가 인용돼 있다(그 로드맵에 적힌 사용자의 말)

## R2

### 지금 이해
비용은 길어진 본 세션, 특히 지휘에 몰려 있다. 정리 쪽은 세 조건이 더 필요하다 — qg 사본 이름에 실행마다 다른 값, 결과를 옮긴 뒤 지우기, 「끝」을 역할마다 정하기(qg 담당은 최종 보고와 보관 뒤, 구현 담당은 머지 뒤). path (a) 로 확인, 질문은 path (b).
조사 호출 4/60 · 이 라운드 본체 직접 2
밀린 질문 1개 — 열린 PR · 다른 로드맵과 일을 나누는 선(OQ4)

### 다음 결정
OQ1: 끊겨 남은 것을 거둘 때 주인을 모르는 것은 어떻게 할까 · 추천: 적어 둔 것만 지우기
OQ3: 토큰은 어디부터 줄일까 · 추천: 지휘 세션 짧게 끊기

### 질문
끊겨 남은 것을 거둘 때 주인 모르는 것은 어떻게 할까요?
「적어 둔 것만 지우기」 — 만들 때 장부에 자동으로 적고 적힌 것만 지운다. 나머지는 목록과 Claude Code 의 30일 정리
「오래된 것은 지우기」 — 며칠 동안 바뀐 것이 없으면 주인을 몰라도 지운다
「모두 목록만」 — 장부에 있어도 지우지 않고 보인다
토큰은 어디부터 줄일까요?
「지휘 세션 짧게 끊기」 — 새 세션에서 파일의 상태로 이어 가게 안내한다. 강제하지 않는다
「지휘와 리뷰 함께」 — 리뷰 agent 의 되풀이 읽기도 줄인다
「재는 도구부터」 — 비용 보는 방법만 만든다

### 답
→ S4 · S5

### 조사 8 — orchestrator · R3 · 묶음 6

- 확인 RC16 — 확인 — plugins/spec-distill/references/conducting-resume.md#끊기 좋은 자리 — 에픽 머지 뒤 · 오래 쉰 뒤 등 다섯 자리에서 /clear 와 다시 부르는 두 줄을 권하라고 이미 적혀 있다(2026-11-29 부터). 하니스의 하위 agent 나 백그라운드 셸 일이 돌면 권하지 않고, hc 가 없어 담당자가 하위 agent 로 도는 동안도 끊는 자리가 아니라고 적혀 있다
- 본체 측정 — 최근 14일 지휘 대화 기록 16개에서 그 두 줄이 나온 것은 3번, /clear 기록은 0번이다. 자동 압축은 기록마다 1–32번 있었다. 왜 나오지 않았는지는 가리지 못했다(조건에 막혔는지, 지시를 따르지 않았는지)
- 대체됨: 조사 5 의 비용 몫 → 이어 연 세션이 앞 대화를 복사해 같은 응답을 두 번 셌다(겹친 것 $442). 겹침을 뺀 값: 합 $5,621 · 본 세션 53% · 지휘 22%($1,210) · 리뷰어 agent 18% · 범용 리뷰 10% · 구현 담당 본 세션 10% · qg 본 세션 9% · 구현 agent 7% · qg 담당 agent 5%. 본 세션이 한 시간 넘게 쉰 뒤 다시 쓴 값 $576(10%), 그중 지휘 $318. 본 세션 비용의 73% 가 맥락 20만 넘은 응답에서 났다

## R3

### 지금 이해
S5 는 틀린 근거 위에서 받은 답이다 — 물을 때 그 장치가 이미 있다는 것을 밝히지 않았고, 비용 몫도 겹쳐 센 값이었다. 고쳐 세면 리뷰하는 하위 agent(28%)가 지휘(22%)보다 크다. path (a) 로 확인, 질문은 path (b).
조사 호출 4/60 · 이 라운드 본체 직접 1
밀린 질문 1개 — 일을 나누는 선(OQ4)

### 다음 결정
OQ3: 토큰은 어디를 줄일까(다시 물음) · 추천: 안내 고치고 리뷰도 조사

### 질문
토큰은 어디를 줄일까요?(앞 질문의 숫자와 빠진 사실을 바로잡고 다시 물음)
「안내 고치고 리뷰도 조사」 — 안내가 안 나오는 까닭을 찾아 고치고, 리뷰 쪽은 되풀이가 어디인지 조사한 뒤 줄일 것을 하나씩 정한다
「안내만 고치기」 — 있는 안내가 제때 나오게만 한다
「리뷰만 조사」 — 지휘 쪽은 그대로 두고 더 큰 쪽만 다룬다

### 답
→ S6 (S5 를 대신한다)

### 조사 9 — orchestrator · R4 · 묶음 7

- 본체 측정 — 최근 14일 지휘 대화에서 끊기 좋은 자리 둘(gh pr merge 를 부른 뒤 37번 · 한 시간 넘게 쉰 뒤 사용자 글 62번, 복사된 기록은 한 번만 셈) 99번 가운데 87번은 뒤 80줄 안에 이어 갈지 새로 시작할지 말이 없었고, 그 87번 중 78번은 conducting-resume.md 도 읽지 않았다. 낱말로 가른 어림이고, 그 자리에서 권할 조건이 맞았는지는 보지 않았다
- 본체 측정 — 리뷰 agent 비용(14일): 범용 리뷰 243개 $534(번당 $2.20) · code-reviewer 124개 $188 · pr-test-analyzer 107개 $178 · silent-failure-hunter 91개 $131 · integration-reviewer 28개 $98(번당 $3.51) · doc-critic 48개 $93 · security-reviewer 125개 $90 · code-recritic 89개 $88. 캐시 쓰기가 약 절반이다
- 본체 측정 — 리뷰 agent 가 Read 로 읽은 글자의 35% 는 같은 세션의 앞 리뷰 agent 가 이미 읽은 경로의 파일이다(회차 사이에 내용이 바뀌었는지는 가리지 않았다). qg 는 리뷰어마다 diff 사본을 따로 만들어 준다

### 조사 10 — repo-researcher · R4 · 묶음 8

레포 루트: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/conductor-resource-use (아래 path 는 모두 이 루트 기준). 파일 읽기와 검색만 했고 스크립트나 테스트는 돌리지 않았다. id 는 임시값이다.

질문별 자리: (1) 무엇이 전달되나 RC1–RC6 · (2) 몇 번 도나 RC7–RC12 · (3) 잰 값 RC13–RC15, 사용자 결정과 계획 RC16–RC20

```yaml
repo_claims:
  - id: RC1
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "칸의 경로에 있는 파일을 끝까지 읽는다"
    line: 497
    claim: "qg 는 리뷰 diff 와 의도 출처를 프롬프트에 붙이지 않고, 보안 · 외부 리뷰어 호출마다 새로 만든 사본의 경로로 넘긴다(425–437행). 리뷰어는 끝 표지 줄이 나올 때까지 offset 으로 이어 읽어야 한다. 그래서 같은 diff 와 의도 글이 리뷰어 수만큼 각자의 맥락에 통째로 들어간다. 판정 기준(CRITERIA)은 경로가 아니라 내용으로 모든 프롬프트에 실린다. 실패해 다시 부르는 호출도 새 사본을 받는다. security-reviewer.md 33행과 code-recritic.md 48행에도 같은 「끝까지 읽는다」 지시가 있다."
    touches: []
    decides: [OQ3]
  - id: RC2
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "codex 와 재비판은 나누지 않는다 — 지금처럼 리뷰 diff 전체를 받는다"
    line: 419
    claim: "묶음이 둘 이상이면 보안 · 외부 리뷰어를 묶음마다 한 번씩 같은 프롬프트로 부르고 diff 만 그 묶음 것으로 바꾼다. 의도 출처는 묶음마다 새 사본으로 되풀이된다(439행). codex 와 재비판은 묶음과 상관없이 전체 diff 를 받는다. 따라서 호출 수는 대략 (나누는 리뷰어 수 × 묶음 수) + codex + 재비판이다."
    touches: []
    decides: [OQ3]
  - id: RC3
    path: "plugins/quality-gates/scripts/review_batches.py"
    anchor: "LARGE_BYTES = 64 * 1024            # 이 크기 이상인 조각은 혼자 한 묶음"
    line: 38
    claim: "묶음은 조각 합 256 KiB 까지 채운다. 64 KiB 이상인 파일은 혼자 한 묶음이 되고, 1 MiB 이상인 파일은 본문을 뺀다. 묶음 수 상한은 코드에 없다. 설계(docs/superpowers/specs/2026-12-08-qg-generated-files-design.md 195행)도 「묶음 수에 상한을 두지 않는다(설계자 판단)」 로 적고 E4 측정 뒤로 미뤘다."
    touches: []
    decides: [OQ3]
  - id: RC4
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "시작 리뷰어 구성(396–405행)"
    line: 396
    claim: "qg 한 번에 늘 도는 것은 code-reviewer · security-reviewer · codex(시도) · code-recritic(지적 0건이어도 돈다) 넷이다. 여기에 조건부로 pr-test-analyzer · silent-failure-hunter · type-design-analyzer · comment-analyzer 가 최대 넷 더해지고, 이유를 밝히면 더 늘릴 수 있다(393행). 재비판은 전체 diff · 의도 · 프로필을 다시 읽고 여기에 익명 처리한 지적과 범위 경로 목록을 더 받는다."
    touches: []
    decides: [OQ3]
  - id: RC5
    path: "plugins/spec-distill/skills/reviewing-brief/SKILL.md"
    anchor: "${DOCUMENT} = $BUNDLE 의 내용"
    line: 558
    claim: "문서 리뷰는 qg 와 달리 글을 프롬프트에 직접 싣는다. reviewing-brief 는 payload · audit 원문 · 원자료를 묶은 번들 전문을 탐지 리뷰어와 재비판에 각각 싣고, codex 도 같은 번들을 받는다. 번들은 라운드마다 다시 만든다(279–284행). spec-review 도 탐지(503행)와 재비판(531행) 프롬프트에 <document>${DOCUMENT}</document> 와 프로필 내용 전체를 각각 싣는다. doc-critic.md 41행은 <document> 를 「리뷰할 문서 전문(또는 번들)」 로 정의한다. 탐지 수 기본값은 1이다(docreview_config.py 13행). 나누지 않은 작은 brief 는 모델 판단으로 재비판이나 codex 를 건너뛸 수 있다(176–188행). 탐지는 건너뛰지 않는다."
    touches: []
    decides: [OQ3]
  - id: RC6
    path: "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md"
    anchor: "이음매가 여럿이면 여럿을 동시에 부른다"
    line: 44
    claim: "통합 리뷰 묶음에는 이 PR 의 diff, 열린 다른 에픽들의 diff 와 충돌 미리 보기, 앞선 인계, 함께 진행된 에픽들의 설계문서 전문(intents.md)이 들어가고 경로로 넘어간다. 이음매가 여럿이면 통합 리뷰어를 여럿 동시에 부른다. 이때 이음매별로 자료를 줄여 넘기라는 지시는 읽은 범위에서 찾지 못했다."
    touches: []
    decides: [OQ3]
  - id: RC7
    path: "shared/docreview/references/reviewing-document.md"
    anchor: "rereview_cap: 2"
    line: 5
    claim: "문서 리뷰는 최초 1회에 재리뷰 2회가 상한이다(라운드 3까지). 라운드 4는 사용자가 승인 게이트에서 열어야만 돈다. 상한은 프로필이나 DEVBREW_DOCREVIEW_REREVIEW_CAP 으로 바꿀 수 있다. 재리뷰도 바뀐 곳만이 아니라 문서 전체를 다시 본다. spec-review 511행은 「이 자리(문서 경로)는 `diff` 를 싣지 않는다」 이고, 리뷰어가 더 받는 것은 이전 지적 id 와 함께 바뀐 절의 제목 · 앵커뿐이다. 바뀐 곳 대조는 엔진이 라운드 스냅숏으로 한다(27행)."
    touches: []
    decides: [OQ3]
  - id: RC8
    path: "plugins/quality-gates/skills/artifact-critique/SKILL.md"
    anchor: "effective_max_rounds:"
    line: 155
    claim: "artifact-critique 는 기본 최대 5라운드이고 더 여는 것은 사용자다. 라운드마다 비평가 k(기본 1) + codex + adversarial 을 부른다(181–183행). 매 라운드 그 경로의 지금 산출물 전체를 다시 본다(231행). codex 에는 산출물 본문을 프롬프트에 싣는다(236행). 남은 CRITICAL/IMPORTANT 가 0 이거나 진전이 없으면 일찍 끝나고, --findings-only 는 1라운드다."
    touches: []
    decides: [OQ3]
  - id: RC9
    path: "plugins/spec-distill/skills/epic-conductor/references/qg-review.md"
    anchor: "**두 번까지.** 좁은 재리뷰는 PR 하나에 두 번까지다 — 통합 리뷰의 좁은 재리뷰 횟수와 따로 센다."
    line: 333
    claim: "qg 자체에는 반복이 없다(quality-pipeline SKILL.md 8행). 지휘 절차가 에픽 PR 마다 머지 앞 1회와 좁은 재리뷰 최대 2회를 건다. 상한에 닿은 뒤 돌려보낼 것이 또 생기면 사용자에게 묻고, 답에 따라 한 번 더 돈다. 지적 목록을 얻지 못해 다시 보낸 것(184행)과 사용자가 이름으로 청한 리뷰(338행)는 세지 않는다. 재리뷰 범위는 지난 리뷰의 끝부터 지금 끝까지인데, 「범위에 merge 커밋이 끼면 PR 전체」 로 넓어진다(130행). 좁은 재리뷰도 호출 꼴이 첫 리뷰와 같아(331행) 같은 리뷰어 구성이 더 작은 범위에서 다시 돈다."
    touches: []
    decides: [OQ3]
  - id: RC10
    path: "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md"
    anchor: "좁은 재리뷰(45행) · 기본 브랜치가 움직였을 때(48 · 57행)"
    line: 45
    claim: "통합 리뷰도 따로 1회에 좁은 재리뷰 PR 당 최대 2회다. 대상은 동작 · 락 · 보안 경계 · 리뷰어 프로필을 바꾼 고침이다. 기본 브랜치가 움직이면 스위트 대조는 다시 돈다. 통합 리뷰는 앞 PR 이 그 뒤에 바뀌었거나 합치기가 이 PR 도 고친 파일을 바꿨을 때만 다시 돈다."
    touches: []
    decides: [OQ3]
  - id: RC11
    path: "plugins/spec-distill/references/conducting-team.md"
    anchor: "검수 두 번은 작업 방식이 과제마다 하는 리뷰와 걸음표의 검수 걸음이다"
    line: 21
    claim: "같은 변경을 두 번 이상 보는 자리가 절차에 있다. team 형식은 과제마다 하는 리뷰 뒤 검수 걸음에서 다시 본다. 에픽 PR 은 구현 안의 리뷰(superpowers 실행 방식 — conducting-step-4.md 15행), 머지 앞 qg, 통합 리뷰를 차례로 거친다. 다만 보는 것이 다르다. integration-reviewer.md 37행은 자기 몫이 에픽 사이 이음매이고 에픽 안의 정확성을 다시 보는 일은 아니라고 적는다. 통합 리뷰 뒤의 고침은 qg 를 다시 거치지 않는다(qg-review.md 34행). qg 의 자동 단위는 에픽이라 리더가 스스로 연 PR 에는 자동으로 걸리지 않는다."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC12
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "하위가 돌린 리뷰를 다시 돌거나 좁은 재리뷰를 할 때는 같은 agent 를 이어 부른다(`SendMessage`)"
    line: 69
    claim: "재리뷰는 새 agent 가 아니라 같은 agent 를 이어 부르는 것이 지금 규칙이고, 라운드 수와 상한을 이어 세는 것과 묶여 있다. RC14 의 측정과 RC20 의 사용자 말과는 방향이 부딪친다. 어느 쪽이 맞는지는 이 자리들이 정하지 않는다."
    touches: []
    decides: [OQ3]
  - id: RC13
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md"
    anchor: "### 시간과 쓴 양"
    line: 212
    claim: "과거 PR 재실행(2026-12-17)에서 한 번 평균은 Claude Code 기본 리뷰가 3.62(보관 13회) · 3.78(수정 PR 6회), 지금 qg 가 36.36(수정 PR 6회) · 45.88(다시 돌림 3회)이었다. 단위는 헤드리스가 보고한 달러어치이고 실제 청구액이 아니다. 차등 테스트는 끈 값이다. 같은 범위(#395)에서는 3.36 대 13.86 이었다. 문서는 단계별로 나눈 값이 없어서 「탐지를 기본 리뷰로 바꾸면 얼마가 줄어드는가」 의 답이 아니라고 밝힌다. 묶음 표(243–259행)에서는 묶음 2개 10.56 에서 6개 73.34 까지 올랐지만, diff 도 함께 커져 묶음 수만의 효과로는 가를 수 없다. 큰 파일 15개 가운데 13개는 PR 에 함께 든 계획 · 설계 · 조사 문서였다."
    touches: []
    decides: [OQ3]
  - id: RC14
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/token-baseline.md"
    anchor: "### 5분 넘는 기다림 뒤의 캐시 쓰기"
    line: 122
    claim: "2026-11-14 측정(10월 세션들)에서 하위 agent 가 입력계의 74.9%, 캐시 쓰기의 92.3% 를 썼다(40행). 캐시 유지 시간은 하위 5분, 본체 1시간이다(101행). 세션 A 하위는 5분 넘게 기다린 뒤의 응답 1.91% 가 캐시 쓰기의 57.4% 를 냈고, 그 72.2% 는 끝낸 agent 를 다시 깨운 것으로 읽힌다(144행). 하위 캐시 읽기의 79.4% 는 general-purpose 이고(120행), 리뷰어 종류들은 그 나머지 안에 든다(105–116행: feature-dev code-reviewer 351M · pr-review-toolkit code-reviewer 281M · integration-reviewer 216M 등). 리뷰에 쓰인 general-purpose 의 몫은 갈라져 있지 않다."
    touches: []
    decides: [OQ3]
  - id: RC15
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md"
    anchor: "### 누가 잡았나 — 보관 표본의 정답 60개"
    line: 183
    claim: "리뷰어 수를 줄일 때 무엇을 잃는지의 자료다. 결함 60개 가운데 48개는 리뷰어 하나만 냈다(codex 20 · 테스트 9 · 코드 8 · 조용한 실패 6 · 보안 2 · 주석 2 · 타입 1). 둘 이상이 함께 낸 것은 12개다. 재비판의 효과는 따로 재지 못했다(205행)."
    touches: []
    decides: [OQ3]
  - id: RC16
    path: "docs/superpowers/specs/2026-11-22-qg-review-only-design.md"
    anchor: "**고른 것: 2** — 사용자(U7 「2」)"
    line: 119
    claim: "재리뷰 범위와 단위에 대한 사용자 결정이다(2026-11-22). 「매번 처음부터」 · 「고친 부분만」 · 「다시 보지 않는다」 가운데 사용자가 「2」(고친 부분만)를 골랐다. 문서가 1을 버린 이유는 「같은 코드를 통째로 여러 번 보는 비용」 이다. 단위는 같은 날 「에픽마다로 하는건 어때」(U10)로 정했다. 두 번까지 세고 묻는 규칙은 D24 로 두 형식에 같게 다시 정했다. 규모를 한 줄로 알리고 승인 없이 보내는 것은 2026-11-20 「좋아」 로 정했다(2026-11-20-conductor-qg-entry-design.md D2)."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC17
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E5.md"
    anchor: "탐지 리뷰어 구성 정하기(그대로 · 기본 리뷰 · 그 밖)"
    line: 22
    claim: "qg 의 리뷰어 구성은 이 로드맵 E5 가 맡았다. 탐지 구성과 자체 보안 리뷰어 · 앱 걷기의 처분을 정하는 에픽이다. 확정 제약(framing 2026-12-07): 네 불편(유지 부담 · 가장자리 사고 · 시간과 비용 · 리뷰 품질)이 부딪치면 「유지 부담 줄이기가 먼저다」(C5). 차등 테스트 · 재비판 · 판정 줄 · codex 러너는 남긴다(D10). artifact-critique 는 범위 밖이다(D13). codex · 재비판 입력 나누기, 크기 숫자 셋, 묶음 수 상한 등 미룬 다섯을 E5 가 받을지는 「E5 설계의 첫 걸음에서 사용자와 정한다」(replay-results.md 305행). E5 가 끝났다는 기록은 찾지 못했다."
    touches: []
    decides: [OQ3, OQ4]
  - id: RC18
    path: "docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/E5.md"
    anchor: "그대로인 코드의 끝난 리뷰를 다시 돌리지 않는다"
    line: 21
    claim: "이 로드맵(2026-12-23 승인) E5 는 quality-pipeline 과 qg-review.md 를 나누고, 압축으로 끊긴 qg 를 잇는다. 커밋 · 작업 트리 · 리뷰 범위 · 비교 기준 · 요구사항이 모두 그대로일 때만, 차등 테스트 전까지만 잇는다(D15 · S36). 탐지 교체와 판정 기준 바꾸기는 하지 않고, qg 다시 짜기 E5 보다 먼저 한다(D20 · S15). E4 는 spec-review · reviewing-brief 의 끊긴 라운드를 잇되 「리뷰어 · 상한 · 판정 기준 바꾸기」 는 하지 않는다(roadmap.md 42–50행). 「전체 글의 양이나 토큰 비용 줄이기를 목표로 삼기」 는 Non-goal 이다(33행). E4 · E5 는 obvious-tradeoff-text 로드맵의 해당 에픽과 single-spec-conductor E1 이 머지될 때까지 시작하지 않는다."
    touches: []
    decides: [OQ4]
  - id: RC19
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md"
    anchor: "이 PR 의 머지 앞 qg 리뷰를 건너뛸까, 기본대로 걸까"
    line: 356
    claim: "비용을 이유로 qg 를 건너뛴 선례가 한 번 있다. 2026-12-19 사용자 답은 「진행」 이었고, 지휘자가 권한 쪽(건너뛴다)으로 읽었다고 적혀 있다. 이유(364행)는 코드 변경이 없고, 묶음이 19개 이상 예상되며, 6묶음 실행이 73달러어치였다는 것이다. 숫자 대조 · 전체 테스트 대조 · 통합 리뷰로 갈음했다. 그 PR 하나의 답이고 일반 규칙으로 적힌 것은 찾지 못했다."
    touches: []
    decides: [OQ3]
  - id: RC20
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "서브에이전트는 5분 캐시가 유지되고 메인세션은 1시간 캐시가 유지돼"
    line: 188
    claim: "사용자 말(2026-11-18): 「… 재시작이나 일을 시킬때 일을 마무리 시킬때 등 토큰 효율을 생각할 부분이 있는거지 꼭 이어서 해야하는거 아니면 휴식이런거 보다 세션을 죽이고 다시 띄우는게 좋고 그걸 위해 우리 파일 구조를 만든거자나」. 이 로드맵의 R5(136–145행)가 새 구조 뒤 같은 규칙으로 토큰을 다시 재기로 되어 있고 R1–R3 · E1–E6 에 기댄다."
    touches: []
    decides: [OQ3, OQ4]
unanswered: "리뷰 자리별(과제 리뷰 · qg · 통합 리뷰 · 문서 리뷰) 실제 토큰 몫, 겹치는 리뷰가 잡아낸 결함의 차이, 에픽들의 지금 머지 상태는 레포에서 찾지 못했다"
```

확인 범위의 한계:
- quality-pipeline SKILL.md 는 1–856행(전체 1,676행), spec-review SKILL.md 는 1–727행(전체 940행), 2026-11-22-qg-review-only-design.md 는 1–207행(전체 597행)까지만 읽었다. RC2 의 호출 수 식은 읽은 규칙에서 내가 계산한 것이고 레포에 적힌 식이 아니다.
- 구현 안의 과제별 리뷰와 최종 리뷰의 정확한 횟수 · 입력은 superpowers 플러그인에 있어 이 레포에서는 확인하지 못했다.
- spec-review 가 `${DOCUMENT}` 에 전문을 채운다는 것은 doc-critic 의 입력 정의로 읽은 것이고, 채우는 지시문은 직접 보지 못했다.
- single-spec-conductor 는 context 문서를 낱말(리뷰 · qg · 토큰 · 비용)로 검색만 했다. 리뷰 비용에 대한 결정은 나오지 않았고, 그 로드맵 본문은 읽지 않았다.
- OQ4 의 이슈 쪽은 GitHub 를 조회하지 않아 확인하지 못했다.


### 조사 11 — orchestrator · R4 · 묶음 9

- 확인 RC17 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E5.md#탐지 리뷰어 구성 정하기 — qg 의 리뷰어 구성은 그 에픽의 범위다. 끝났다는 기록은 찾지 못했다
- 확인 RC18 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md#시간과 쓴 양 — 한 번 평균 기본 리뷰 3.6–3.8달러어치, 지금 qg 36.4–45.9달러어치(차등 테스트를 뺀 값). 탐지만 바꿀 때 줄어드는 양의 답은 아니라고 적혀 있다
- 확인 RC19 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md#큰 파일과 묶음 — 쓴 양이 묶음 수와 함께 올랐고(diff 크기 효과와 가르지 못함), 큰 파일 15개 중 13개가 PR 에 함께 든 계획 · 설계 · 조사 문서였다
- 확인 RC20 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#묶음마다 나란히 부른다 — 보안 · 외부 리뷰어를 묶음마다 부르고 리뷰어마다 diff 를 끝까지 읽게 한다
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#_plan_and_held — worktree 를 지울 때 그 안에 겹쳐 등록된 worktree 도 함께 다룬다
- 본체 측정 — 범용 리뷰 $534 의 속(설명의 낱말로 가른 어림): 구현 끝의 전체 리뷰 27번 $202(번당 $7.47) · 과제별 리뷰 128번 $179 · 재리뷰 74번 $96 · 그 밖 13번 $56. 대부분 superpowers 의 실행 방식이 띄우는 리뷰다

## R4

### 지금 이해
비우고 잇기 안내는 조건보다 지시서를 읽지 않아 빠진 것이 크다 — 있는 안내를 그 자리에서 보이게 하는 일로 읽는다. 리뷰 비용의 큰 몫(qg)은 이미 qg 다시 짜기 E5 의 범위다. qg 사본을 agent 워크트리 안에 두면 워크트리를 지울 때 함께 없어지고 이름도 겹치지 않는다. path (a) 로 확인, 질문은 path (b).
조사 호출 5/60 · 이 라운드 본체 직접 2

### 다음 결정
OQ2: qg 사본을 어디에 둘까(S3 의 예외) · 추천: 지금처럼 안쪽에
OQ3: 구현 끝의 전체 리뷰와 qg 가 겹치는 것을 어떻게 할까 · 추천: 둘 다 그대로
OQ4: qg 리뷰 비용을 누가 줄일까 · 추천: qg 로드맵에 넘기기

### 질문
qg 리뷰 비용은 어디서 줄일까요?
「qg 로드맵에 넘기기」 — 잰 값과 사실만 E5 에 넘긴다
「문서 나누기만 여기서」 — 리뷰를 거친 문서를 코드 리뷰 묶음에서 뺀다
「여기서 모두」 — 리뷰어 구성까지 가져온다
구현 끝의 전체 리뷰와 머지 앞 qg 가 겹치는 것은?
「둘 다 그대로」 · 「재고 나서 결정」 · 「qg가 있으면 생략」
qg 사본도 한 층으로 옮길까요?
「이 사본만 안쪽에」 — 지금 자리에 두고 워크트리와 함께 지운다
「이름 바꿔 옮기기」 — 실행마다 다른 이름으로 한 층에 모은다

### 답
→ S7 · S8 · S9

## R5

### 지금 이해
남은 결정은 둘이다 — qg agent 의 워크트리를 지우는 때(2026-12-10 의 「에픽 worktree 는 걸음 6 까지」 와 닿는다)와, 같은 파일을 고치는 열린 PR 셋(#506 · #507 · #508)과의 순서. 구현 담당의 워크트리는 같은 담당자를 이어 부르므로 머지 뒤까지 두는 것을 바꾸지 않는다. 질문은 path (b).
조사 호출 5/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ1: qg agent 의 워크트리는 언제 지울까 · 추천: 결과 옮긴 뒤 바로
OQ4: 열린 PR 과 겹치는 파일은 어떻게 할까 · 추천: 설계 먼저, 구현은 머지 뒤

### 질문
qg 리뷰를 마친 agent 의 워크트리는 언제 지울까요?
「결과 옮긴 뒤 바로」 — 최종 보고와 보관을 확인하면 지운다. 질문을 남긴 agent 는 남긴다
「에픽 머지 뒤 한꺼번에」 — 구현 담당 것과 같이 지운다
같은 지휘 문서를 고치는 열린 PR 셋과의 순서는?
「설계는 지금, 구현은 뒤」 · 「기다리지 않기」 · 「지휘 로드맵에 넣기」

### 답
→ S10 · S11

### 조사 12 — orchestrator · R6 · 묶음 10

- 확인 RC22 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#보내기 — 돌려 본 것(2026-12-23 · Claude Code 2.1.357 · isolation: worktree 인 agent 일곱): 아무것도 안 하고 끝냄 → 지워짐 / origin/HEAD 로 옮겨 섬 → 지워지고 worktree-agent-* 브랜치만 남음 / 다른 커밋으로 옮겨 선 채 끝냄 → 남음 / 다른 커밋으로 갔다가 자기 브랜치로 돌아옴(무시되는 파일 하나를 남김) → 브랜치까지 지워짐 / 배경 작업이 도는 중에 보고 → 남고, 작업이 끝난 뒤에도 남음 / 배경 작업이 끝난 뒤 보고 → 지워짐
- 본체 측정 — 남은 agent 워크트리 99개 가운데 87개가 배경 작업을 돌린 agent 의 것이고, 77개는 시작 커밋 그대로다. qg 결과 폴더가 든 것은 83개다
- 확인 RC23 — 확인 — plugins/spec-distill/references/conducting-step-3.md#거절되면 자기 worktree 안쪽에 만든다 — 돌려 본 것(2026-12-23): 격리 agent 가 메인의 .claude/worktrees 바로 아래에 git worktree add · remove 를 부르면 둘 다 rc 0 이다. 지침의 근거인 2026-12-01 의 거절은 이번에 나오지 않았다. 세션을 EnterWorktree 로 연 경우는 재지 않았다
- 본체 측정 — 워크트리가 이미 없는 worktree-agent-* 브랜치가 258개 남아 있고 모두 origin/main 에 들어가 있다
- 확인 RC24 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#마지막 전체 리뷰는 — 과제별 리뷰와 끝 리뷰는 설치된 superpowers 7.0.2 의 subagent-driven-development 가 정한다(과제 리뷰를 건너뛰지 말라고 적혀 있다). devbrew 는 끝 리뷰에 물을 것만 더한다. 모델은 부르는 쪽이 고른다 — 횟수를 줄이는 것은 이 일의 대상 밖으로 둔다(@S8)
- 확인 RC25 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md#E5 — 준비 · 브랜치 없음. 2026-12-23-skill-size-compaction-brief 의 E6(지휘 참고 파일)은 E1 을 기다리는 중이고 같은 지휘 문서를 나눈다. single-spec-conductor E1 은 구현 중(#507). 이슈 #405 · #457 · #479 · #321 은 모두 열려 있다

## R6

### 지금 이해
[spec-distill] 포화 판정 1/5: 아직 — 빈 곳 4개, 다음: 설치된 superpowers 의 리뷰 횟수와 입력 · 조사 호출 5/60
빈 곳 넷을 모두 확인했다. agent 워크트리가 쌓이는 까닭은 둘이다 — 배경 작업이 도는 중에 보고하거나, 다른 커밋에 선 채 끝난다. 끝내는 차례만 지키면 Claude Code 가 스스로 지운다.
- 대체됨: agent 워크트리는 30일 뒤에야 거둬진다 → 깨끗이 끝나면 바로 지워지고, 위 두 경우만 30일을 기다린다 (조사 12)
- 대체됨: 워크트리 안에서 한 층에 만드는 것은 거절된다 → 하위 agent 에서는 되었다 (조사 12)
조사 호출 5/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ1: qg agent 의 워크트리를 지우는 방법(S10 의 때는 그대로) · 추천: 깨끗이 끝내게 하기
조사를 끝낼지 · 추천: 조사 끝내기

### 질문
qg agent 의 워크트리를 어떻게 지울까요?
「깨끗이 끝내게 하기」 — 결과를 옮기고, 배경 작업을 기다리고, 처음 브랜치로 돌아간 뒤 보고한다
「지휘가 매번 지우기」 — 결과를 확인한 뒤 지휘가 직접 지운다
조사를 여기서 끝낼까요?
「여기서 끝내기」 · 「한 번 더 판정」

### 답
→ S12 · S13

## R7

### 지금 이해
조사를 끝냈다(@S13). 분해 판단 신호 — 따로 승인할 수 있는 덩어리 3 (S2 · S4 · S12 · RC5 · RC6 · RC7 · RC10 · RC22 / S3 · S9 · RC8 · RC11 · RC23 / S6 · RC16) · 파일 영역 2 (plugins/spec-distill/ / plugins/quality-gates/) · 사용자 원문 갈래 2 (S1)
조사 호출 5/60 · 이 라운드 본체 직접 0

### 다음 결정
분해 판단 · 추천: spec 하나로

### 질문
이 일을 설계 하나로 할까요, 나눌까요?
「spec 하나로」 — 설계는 하나로 쓰고 PR 은 정리 먼저, 안내 나중으로 둘로 나눈다
「나눈다 — 확정 뒤 로드맵 잡기로」 — 로드맵을 만들고 에픽마다 설계를 따로 쓴다

### 답
→ S14

열린 채 설계로 넘기는 결정 — OQ5 · OQ6 · OQ7 · OQ8. S13 의 선택지 설명이 「남은 것은 설계하며 코드를 보고 정할 것들이다」 였다.

## R8

### 지금 이해
brief 리뷰 1라운드가 지적 10건을 냈다. 결정 여섯을 물었다. S4 를 물을 때 2026-12-10 결정과의 충돌을 알리지 않은 것을 밝히고 다시 물었다.
- 확인 RC26 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#disposable_kind — merge_check.py 가 git worktree add --detach 로 만든 merge-check/run-*/base · merged 를 경로 꼴로 보고 일회용으로 가른다
- 확인 RC27 — 확인 — docs/git-workflow/branch-strategy.md#git worktree add -b — `../<폴더>` 에 만들라고 적혀 있다. plugins/project-init/templates 의 github-flow · git-flow · trunk-based 안 branch-strategy.md 셋도 같다
조사 호출 5/60 · 이 라운드 본체 직접 2

### 다음 결정
OQ1 · OQ2 · OQ3 의 다듬기와 OQ9 발급 · 추천: 적힌 것만 지우기 · 두 리뷰만 유지 · 예외로 두기 · 안내 넷도 바꾸기 · 모르면 목록으로만 · 남기는 방법 찾기

### 질문
장부에 적힌 것만 지울까 · 하지 않는 일을 어떻게 좁힐까 · 테스트 대조 사본의 자리 · 안내 문서도 고칠까 · 보고 없이 끊긴 agent 의 워크트리 · 질문을 남기고 멈춘 qg agent 의 워크트리(전문은 리뷰 원장의 gate-r1)

### 답
→ S15 · S16 · S17 · S18 · S19 · S20

## R9

### 지금 이해
brief 리뷰 2라운드가 지적 6건을 냈다. 정한 규칙이 지금 쌓인 것 · 지휘 규칙 · 다른 레포와 만나는 자리다. 세션 임시 폴더는 117개 6.2GB 이고 큰 것 12개(약 5.8GB)가 모두 devbrew 를 언급하는 파일을 담고 있다(플러그인이 만든 파일인지는 가리지 않았다).
- 확인 RC28 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#폴더는 머지 뒤 리더가 지운다 — 일회용 사본은 결과를 적은 즉시 지우고 꼭대기 결과물은 두라고 적혀 있다
- 확인 RC29 — 확인 — plugins/quality-gates/README.md#git worktree add ../pr-123 pr-123 — 레포 밖 옆 폴더다
- 확인 RC30 — 확인 — plugins/spec-distill/README.md#`.claude/worktrees/` 는 레포 `.gitignore` 에 더한다 — 더하지 않을 때 qg 판정이 degraded 가 된다고 적혀 있다
조사 호출 5/60 · 이 라운드 본체 직접 4

### 다음 결정
OQ1 · OQ2 의 다듬기 · 추천: 확인받으면 지우기 · 워크트리와 같이 · 무시 설정도 안내 · 설명서도 바꾸기 · 끝난 세션 것만 · 이 브랜치만 치우기

### 질문
쌓인 것을 치울 때도 장부 조건을 걸까 · 담당 agent 의 임시 폴더를 지우는 때 · 다른 레포로 나가는 안내 · qg 설명서의 예시 · 세션 임시 폴더 · 이름만 남은 브랜치(전문은 리뷰 원장의 gate-r2)

### 답
→ S21 · S22 · S23 · S24 · S25 · S26

## R10

### 지금 이해
brief 리뷰 3라운드가 지적 7건을 냈다(정할 것 4 · 고칠 것 3). 「하위 agent 가 끝났는지 알 방법이 없다」 는 앞 조사는 틀렸다. 잠금에 적힌 세션 프로세스가 죽었으면 끝난 것이다. 다만 지금 남은 96개 중 95개에는 잠금이 없다.
- 확인 RC31 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def may_unlock — 잠금 사유에서 프로세스 번호를 읽어 주인이 죽었으면 푼다. 번호는 agent 가 아니라 세션의 것이다. 2026-12-23 에 잰 값: agent 워크트리 96개 중 잠금 없음 95 · 프로세스 살아 있음 1 · 죽음 0
- 확인 RC32 — 확인 — plugins/spec-distill/references/conducting-step-3.md#그 브랜치에 쓸 때(기록 · PR)는 거기서 한다 — 계획 agent 가 돌아온 뒤 지휘가 그 워크트리를 에픽 워크트리로 이어 쓴다
조사 호출 5/60 · 이 라운드 본체 직접 2

### 다음 결정
OQ1 · OQ2 의 다듬기 · 추천: 계획도 머지 뒤 · 안전 조건 유지 · 잠금으로 확인 · 같은 한 줄 더하기

### 질문
계획 담당의 자리를 지우는 때 · 쌓인 것을 치울 때의 안전 조건 · 끝난 agent 를 잠금으로 확인할까 · qg 설명서의 무시 설정(전문은 리뷰 원장의 gate-r3)

### 답
→ S27 · S28 · S29 · S30
