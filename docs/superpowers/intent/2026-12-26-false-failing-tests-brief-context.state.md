---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-25-false-failing-tests-intent.md
session_id: d66d3ac3-36e3-4121-8002-947c0e5ba9a3
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "S1 원문 — 헛실패 테스트 둘 고치기", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "S3 — 외부 선례 무관", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "S4 — steelman 0건, 확인 결과를 받아 설계로 넘김", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "모델 판단으로 건너뜀 — 테스트 파일만 고치는 작은 일이고 두 원인으로 보이는 조건을 일부러 만들어 확인했다", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "S4 — OQ1 · OQ2 를 설계로 넘김", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "두 실패의 원인과 같은 약점이 있는 테스트를 레포에서 재야 한다", status: closed, evidence: "S4 — 확인 결과를 근거로 함께 넘김", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 0, blind_spot_prober: 0, steelman_builder: 0, repo_researcher: 0, open_researcher: 0}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: orchestrator, round: 1, batch: 1, changed: [OQ1, OQ2], opened: [OQ3], summary: "두 실패를 일부러 재현하고 같은 약점이 있는 테스트를 쟀다"}
  saturation_log: []
  open_decisions:
    - {id: OQ1, text: "테스트에서 상태줄 제한 시간을 늘리는 구체적인 방법", dimension: internal_research, status: open, resolved_by: null}
    - {id: OQ2, text: "git 자동 유지 보수를 끄는 자리(레포마다의 설정 / 테스트 전체의 환경 변수)", dimension: internal_research, status: open, resolved_by: null}
    - {id: OQ3, text: "시간 초과가 나도 통과해 버리는 test_status_split_brief_without_roadmap.sh 도 함께 고칠지", dimension: internal_research, status: resolved, resolved_by: S2}
    - {id: OQ4, text: "맹점 조사를 건너뛰었다 — 두 고침이 놓친 것이 있는지 설계가 본다", dimension: blind_spot, status: open, resolved_by: null}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "함께 고친다 — 제한 시간을 늘리고, 시간 초과가 나지 않았는지도 본다(test_status_split_brief_without_roadmap.sh)"
  - id: S3
    source: chosen
    round: 1
    text: "외부 선례 무관 — 이 레포의 테스트만 고치는 일이라 건너뛴다"
  - id: S4
    source: chosen
    round: 1
    text: "설계로 넘긴다 — 상태줄 제한 시간을 늘리는 방법과 git 자동 유지 보수를 끄는 자리를 설계에서 정하고, 확인 결과를 근거로 함께 넘긴다"
  - id: S5
    source: chosen
    round: 2
    text: "spec 하나로 — 설계 하나와 PR 하나로 간다"
  - id: S6
    source: chosen
    round: 2
    text: "고친다 — 목표를 좁힌다: 목표를 내용을 보는 확인과 git 객체 파일을 치우는 확인으로 좁히고, 시간을 재는 확인은 바쁠 때 여전히 실패할 수 있다고 위험에 적는다"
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
헛실패 테스트 둘 고치기 — 이슈 #533 · #529
~~~

## 문답

### 라운드 1
- Q1 물은 것: 어디까지 고칠까 — (가) 이슈에 적힌 두 파일만 (나) 두 파일과 같은 약점이 있는 테스트까지 (다) (나)에 더해 걸린 시간 자체를 재는 확인까지
  - 추천: (나) · 근거: 읽은 사실 · 단점: 실패한 적 없는 테스트까지 고치므로 바뀌는 곳이 늘고, 시간을 재는 확인은 바쁠 때 여전히 실패할 수 있다
  - 답: [추천 수락]
- Q2 물은 것: #533 은 테스트만 고치고 상태줄의 3초 제한은 그대로 둘까(다른 길: 상태줄 명령에 제한 시간을 바꾸는 설정을 새로 넣기)
  - 추천: 테스트만 고친다 · 근거: 읽은 사실 · 단점: 내용을 보는 테스트가 실제 사용자와 다른 제한 시간으로 돌고, 상태줄이 평소에 조금 느려져도 이 테스트들은 알려 주지 않는다
  - 답: [추천 수락]
- Q3 물은 것: 고쳐졌다는 확인을 실패 상황을 일부러 만들어서 할까 — 상태줄을 3초 넘게 늦추고 git 객체를 일부러 묶어, 고치기 전에는 실패하고 고친 뒤에는 통과하는지 본다(다른 길: 여기에 더해 바쁜 상태에서 여러 번 되풀이하기)
  - 추천: 일부러 만든 상황으로 확인하고 전체 테스트는 머지 전에 평소대로 한 번만 돌린다 · 근거: 읽은 사실(걸린 시간)과 모델 짐작 · 단점: 아는 원인만 확인한다 — 다른 원인이 섞여 있으면 나중에 다시 실패해야 드러난다
  - 답: [추천 수락]

받은 답:
~~~
yes
~~~

## 뒤 단계로 넘김
- 테스트에서 상태줄 제한 시간을 늘리는 구체적인 방법
- git 자동 유지 보수를 끄는 자리(레포마다의 설정 / 테스트 전체의 환경 변수)

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 읽은 사실: 원문의 「헛실패 테스트 둘 고치기」 는 사용자가 전에 질문 창에서 고른 선택지 이름이고, 이슈 번호는 로드맵 2026-12-23-single-spec-conductor 의 리더 세션이 덧붙였다(그 리더의 시작 글).
- 읽은 사실(기준 `6edf280f0`): #533 — `test_workspace_invariance.sh` 238행 · 281행이 `control_plane.py statusline` 의 출력 내용을 본다. 명령의 제한은 `STATUSLINE_BUDGET = 3.0` 이고, 넘으면 정해진 대로 「상태줄 — 시간 초과」 를 낸다. 이슈 댓글: 부하 평균 약 70 일 때 한 번 더 실패했다.
- 읽은 사실: 같은 제한 아래에서 상태줄 내용을 보는 곳이 `test_default_branch.sh` 170행과 `test_control_plane.sh` 여러 곳에 더 있다. `test_status_split_brief_without_roadmap.sh` 의 상태줄 확인은 종료 코드와 「없어야 하는 글」 만 봐서, 시간 초과가 나면 실패하지 않고 아무것도 확인하지 않은 채 통과한다.
- 읽은 사실: `test_control_plane_parallel.py` 는 모듈 값을 300초로 바꿔 돈다. 시간 초과 동작은 `test_control_plane.sh` 435–446행과 `test_default_branch.sh` 149–157행이 본다. 걸린 시간을 재는 확인(`within …` · 4.5초)은 (다)라서 이 일의 범위 밖이다.
- 읽은 사실: #529 — `test_team_write.sh` 1943행(커밋 객체) · 2025행(블롭)이 낱개 객체 파일을 옮긴다. 자동 유지 보수를 끄지 않는다. 2026-12-25 이 워크트리에서 세 번 돌려 한 번 실패했고 실패 네 줄이 이슈와 같다(한 번에 239–311초).
- 읽은 사실: 같은 꼴이 `test_team_tasks.sh` 485행 · `test_team_review_entry.sh` 107행에 있고 끄는 설정이 없다(둘 다 `fixtures/team_repo.sh` 로 레포를 세운다). `test_compute_test_scope_candidates.sh` 574행(quality-gates)도 끄지 않지만 커밋이 몇 개뿐인 레포다. `test_job_results.sh` 1221행 · `test_roadmap_status.sh` · `conductor_branch_fixture.py` 는 이미 끈다.
- 읽은 사실: #526 은 2026-12-25 에 머지됐다. 두 테스트 파일을 고치는 열린 PR 은 찾지 못했다(#540 은 `tools/suite/run-all.sh` 를 고친다). #405 는 전체 테스트를 넷씩 동시에 돌리려 한다.
- 추론: #405 가 들어오면 부하가 늘어 #533 같은 실패가 잦아질 수 있다.
- 확인 못 함: #529 의 실패 때 git 이 정말 객체를 묶었는지는 직접 보지 못했다. 커밋 70개짜리 작은 레포 넷에서는 기본 설정에서도 한 번도 묶이지 않았다. #533 은 재현하지 않았다. 같은 약점이 있는 다른 테스트가 실패한 기록은 찾지 못했다. `test_conductor_ledger.py` 6210행의 작업 레포에 끄는 설정이 닿는지는 확인하지 않았다(bare 원격에는 닿는다, #413).
~~~~

## R1

### 지금 이해
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/control_plane.py#STATUSLINE_BUDGET — 상태줄이 부르는 git 만 0.6초씩 늦추고 test_workspace_invariance.sh 를 돌리니 90개 중 3개가 실패했고 #533 의 세 줄과 같다. 출력은 「상태줄 — 시간 초과」
- 확인 RC2 — 확인 — plugins/spec-distill/tests/test_control_plane.sh#sl — 같은 조건에서 218개 중 68개 실패(시간을 재는 확인도 섞여 있다). test_default_branch.sh 는 43개 중 2개 실패
- 확인 RC3 — 확인 — plugins/spec-distill/tests/test_status_split_brief_without_roadmap.sh#cp_line — 같은 조건에서 17개 모두 통과. 종료 코드와 없어야 하는 글만 봐서 시간 초과를 알아채지 못한다
- 확인 RC4 — 확인 — plugins/spec-distill/tests/test_team_write.sh#miss_obj — git 2.54.0 의 커밋 뒤 자동 유지 보수는 .git/objects/17 폴더의 객체가 둘 이상이면 낱개 객체를 모두 묶는다. 작은 레포에 그 폴더의 객체를 0 · 1 · 2 · 3개 심어 재니 0 · 1개면 그대로, 2 · 3개면 방금 커밋한 블롭까지 낱개 파일이 사라졌다. 이 파일은 그 기능을 끄지 않고, 세 번 돌려 한 번 실패했다
- 확인 RC5 — 확인 — plugins/spec-distill/tests/conductor_branch_fixture.py#GIT_ENV — 같은 조건(3개)에서 maintenance.auto=false 면 묶이지 않고, gc.auto=0 만으로는 묶인다. 이 파일은 둘 다 끈다
- 확인 RC6 — 확인 — plugins/spec-distill/tests/fixtures/team_repo.sh#GIT_CONFIG_GLOBAL — test_team_tasks.sh 와 test_team_review_entry.sh 가 쓰는 레포이고 자동 유지 보수를 끄지 않는다. 낱개 객체를 치우는 quality-gates 의 test_compute_test_scope_candidates.sh 와 shared/tests/test_reclaim.py 도 끄지 않는다. test_conductor_ledger.py 의 그 케이스는 conductor_branch_fixture.py 의 StateRepoCopy 를 써서 이미 끈 환경에서 돈다
- 확인 RC7 — 확인 — plugins/spec-distill/tests/test_control_plane_parallel.py#DRIVER — 제품 코드를 바꾸지 않고 테스트 안에서만 STATUSLINE_BUDGET 을 300초로 바꿔 부르는 앞선 예
조사 호출 0/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ3: 시간 초과가 나도 통과해 버리는 테스트도 함께 고칠지 · 추천: 함께 고친다
바깥 조사를 건너뛸지 · 추천: 외부 선례 무관
OQ1 · OQ2: 설계에서 정하도록 넘길지 · 추천: 설계로 넘긴다

### 질문
1. test_status_split_brief_without_roadmap.sh 도 이번에 함께 고칠까요?
「함께 고친다」 — 제한 시간을 늘리고 시간 초과가 나지 않았는지도 본다. 이슈에 없던 파일이 하나 늘어난다
「이번에는 뺀다」 — 헛실패하는 테스트만 고친다. 바쁠 때 확인하지 못한 채 계속 통과할 수 있다
2. 인터넷에서 다른 프로젝트의 해결 사례를 찾아보는 조사를 건너뛸까요?
「외부 선례 무관」 — 이 레포의 테스트만 고치는 일이라 건너뛴다. 더 나은 방법이 바깥에 있어도 보지 못한다
「짧게 찾아본다」 — git 공식 문서와 비슷한 사례를 찾아본 뒤 다시 묻는다
3. 남은 둘(상태줄 제한 시간을 늘리는 방법 · git 자동 유지 보수를 끄는 자리)은 설계에서 정하도록 넘길까요?
「설계로 넘긴다」 — 방법이 정해지지 않은 채로 넘어간다
「지금 정한다」 — 다음 질문에서 방법마다 장단점을 보고 고른다

### 답
→ S2 · S3 · S4

### 조사 1 — orchestrator · R1 · 묶음 1
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/control_plane.py#STATUSLINE_BUDGET — 상태줄이 부르는 git 만 0.6초씩 늦추고 test_workspace_invariance.sh 를 돌리니 90개 중 3개가 실패했고 #533 의 세 줄과 같다. 출력은 「상태줄 — 시간 초과」
- 확인 RC2 — 확인 — plugins/spec-distill/tests/test_control_plane.sh#sl — 같은 조건에서 218개 중 68개 실패(시간을 재는 확인도 섞여 있다). test_default_branch.sh 는 43개 중 2개 실패
- 확인 RC3 — 확인 — plugins/spec-distill/tests/test_status_split_brief_without_roadmap.sh#cp_line — 같은 조건에서 17개 모두 통과. 종료 코드와 없어야 하는 글만 봐서 시간 초과를 알아채지 못한다
- 확인 RC4 — 확인 — plugins/spec-distill/tests/test_team_write.sh#miss_obj — git 2.54.0 의 커밋 뒤 자동 유지 보수는 .git/objects/17 폴더의 객체가 둘 이상이면 낱개 객체를 모두 묶는다. 작은 레포에 그 폴더의 객체를 0 · 1 · 2 · 3개 심어 재니 0 · 1개면 그대로, 2 · 3개면 방금 커밋한 블롭까지 낱개 파일이 사라졌다. 이 파일은 그 기능을 끄지 않고, 세 번 돌려 한 번 실패했다
- 확인 RC5 — 확인 — plugins/spec-distill/tests/conductor_branch_fixture.py#GIT_ENV — 같은 조건(3개)에서 maintenance.auto=false 면 묶이지 않고, gc.auto=0 만으로는 묶인다. 이 파일은 둘 다 끈다
- 확인 RC6 — 확인 — plugins/spec-distill/tests/fixtures/team_repo.sh#GIT_CONFIG_GLOBAL — test_team_tasks.sh 와 test_team_review_entry.sh 가 쓰는 레포이고 자동 유지 보수를 끄지 않는다. 낱개 객체를 치우는 quality-gates 의 test_compute_test_scope_candidates.sh 와 shared/tests/test_reclaim.py 도 끄지 않는다. test_conductor_ledger.py 의 그 케이스는 conductor_branch_fixture.py 의 StateRepoCopy 를 써서 이미 끈 환경에서 돈다
- 확인 RC7 — 확인 — plugins/spec-distill/tests/test_control_plane_parallel.py#DRIVER — 제품 코드를 바꾸지 않고 테스트 안에서만 STATUSLINE_BUDGET 을 300초로 바꿔 부르는 앞선 예

## R2

### 지금 이해
포화 판정은 건너뛰었다. 나누기 신호: 덩어리 2(OQ1 · OQ3 / OQ2) · 파일 영역 2(spec-distill 테스트 · quality-gates 테스트) · 원문 갈래 2(#533 · #529)
조사 호출 0/60 · 이 라운드 본체 직접 0

### 다음 결정
이 일을 spec 하나로 할지 나눌지 · 추천: spec 하나로

### 질문
이 일을 설계(spec) 하나로 할까요, 나눌까요?
「spec 하나로」 — 설계 하나와 PR 하나로 간다. 한쪽이 막히면 다른 쪽도 늦어진다
「나눈다 — 확정 뒤 로드맵 잡기로」 — 이슈마다 따로 설계하고 PR 을 연다

### 답
→ S5

## audit §2 대기 줄
- 모델 판단으로 건너뜀 — 범위 조사: 테스트 파일만 고치는 작은 일이고, 같은 약점이 있는 자리를 본체가 직접 찾아 쟀다
- 모델 판단으로 건너뜀 — 맹점 조사: 테스트 파일만 고치는 작은 일이고 두 원인으로 보이는 조건을 일부러 만들어 확인했다
- 모델 판단으로 건너뜀 — 포화 판정: 두 원인으로 보이는 조건을 만들어 확인했고 남은 결정 둘은 설계에서 정하기로 했다(@S4)
- 모델 판단으로 건너뜀 — codex: 테스트 파일만 고치는 작은 일의 brief 이고, 설계문서 리뷰에서 codex 가 다시 본다
- 모델 판단으로 건너뜀 — 재비판: 나누지 않은 작은 일이고, 지적마다 근거를 본체가 레포에서 직접 확인했다

## 분해안

| 번호 | 이름 | 종류 | 의도 | 범위 | 의존 | 브랜치 | 경로 예약 | 배정 번호 | 받는 것 | 넘기는 것 |
|---|---|---|---|---|---|---|---|---|---|---|
| E1 | 헛실패 테스트 고치기 | 묶음 | 컴퓨터가 바쁘거나 git 이 배경에서 객체를 묶어도 상태줄의 내용을 보는 확인과 git 객체 파일을 치우는 확인이 헛실패하지 않는다 | 한다 이슈 #533 · #529 의 테스트와 같은 약점이 있는 테스트 고치기 / 안 한다 상태줄 명령의 3초 제한 바꾸기 · 걸린 시간을 재는 확인을 느슨하게 하기 · 전체 테스트 시간 줄이기(#405) | 없음 | feature/false-failing-tests-e1 | plugins/spec-distill/tests/test_workspace_invariance.sh,plugins/spec-distill/tests/test_control_plane.sh,plugins/spec-distill/tests/test_default_branch.sh,plugins/spec-distill/tests/test_status_split_brief_without_roadmap.sh,plugins/spec-distill/tests/test_team_write.sh,plugins/spec-distill/tests/fixtures/team_repo.sh,plugins/quality-gates/tests/test_compute_test_scope_candidates.sh,shared/tests/test_reclaim.py | C1 · C2 · C3 · C4 · C5 · OQ1 · OQ2 · OQ3 · OQ4 · RC1 · RC2 · RC3 · RC4 · RC5 · RC6 · RC7 · K1 · K2 · K3 · K4 · K5 · S1 · S2 · S3 · S4 · S5 · S6 | 없음 | 없음 |

승인: 「확정하고 이어서 리더 — 로드맵 PR 머지까지」

## 생성 기록

- docs/superpowers/roadmaps/2026-12-26-false-failing-tests-brief/E1.md
- docs/superpowers/roadmaps/2026-12-26-false-failing-tests-brief/roadmap.md
