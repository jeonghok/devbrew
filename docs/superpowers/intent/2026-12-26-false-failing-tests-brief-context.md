---
name: false-failing-tests-brief
type: context-brief
created_at: 2026-12-26
session_id: d66d3ac3-36e3-4121-8002-947c0e5ba9a3
source: spec-distill context-build
next_phase: superpowers:brainstorming
contract: v2
audit_file: 2026-12-26-false-failing-tests-brief-context.audit.md
user_sourced_items:
  - id: C1
    source: chosen
    status: confirmed
    statement: "이슈의 두 테스트와 같은 약점이 있는 테스트까지 고친다. 걸린 시간 자체를 재는 확인은 고치지 않는다"
    evidence: S1
  - id: C2
    source: chosen
    status: confirmed
    statement: "#533 은 테스트만 고치고 상태줄 명령의 3초 제한은 그대로 둔다"
    evidence: S1
  - id: C3
    source: chosen
    status: confirmed
    statement: "고쳐졌는지는 실패 상황을 일부러 만들어 고치기 전과 뒤를 견줘 확인하고, 전체 테스트는 머지 전에 한 번만 돌린다"
    evidence: S1
  - id: C4
    source: chosen
    status: confirmed
    statement: "test_status_split_brief_without_roadmap.sh 도 함께 고친다 — 제한 시간을 늘리고 시간 초과가 나지 않았는지도 본다"
    evidence: S2
  - id: C5
    source: chosen
    status: confirmed
    statement: "설계 하나와 PR 하나로 간다"
    evidence: S5
---

# 헛실패 테스트 고치기 — Context Brief

## 0. 한눈에

**무엇을.** 코드가 맞는데도 가끔 실패하는 테스트 둘(이슈 #533 · #529)과, 같은 약점이 있는 다른 테스트를 고친다. 바꾸는 것은 테스트 파일뿐이다.

**왜.** 머지 전 확인에서 새 실패로 잡혀 날 때마다 진짜 실패인지 손으로 가려야 한다. 전체 테스트를 넷씩 동시에 돌리는 일(#405)이 들어오면 컴퓨터가 더 바빠져 #533 은 잦아질 수 있다(모델 추론).

**#533 의 원인.** 상태줄 명령은 3초 안에 끝내지 못하면 정해진 대로 「상태줄 — 시간 초과」 를 낸다. 상태줄의 내용을 보는 테스트가 그 줄을 내용 실패로 센다. 상태줄이 부르는 git 만 느리게 하니 이슈와 같은 세 줄이 실패했다.

**#529 의 가장 유력한 원인.** 테스트가 방금 커밋한 객체의 낱개 파일을 옮기는데, git 이 커밋 뒤 배경에서 낱개 객체를 묶으면 그 파일이 없다. git 2.54.0 에서 재니 객체 폴더 `17` 하나만 보고 거기에 둘 이상 있으면 묶었다. 객체 이름은 커밋 시각에 따라 달라지므로 가끔만 나는 것과 맞는다. 이 조건은 작은 레포에서 재현했고, 테스트가 실패한 그 실행에서 묶였는지는 확인하지 못했다.

**고칠 파일.**

| 약점 | 파일 |
|---|---|
| 상태줄 제한 시간 | `test_workspace_invariance.sh` · `test_control_plane.sh` · `test_default_branch.sh` · `test_status_split_brief_without_roadmap.sh`(모두 `plugins/spec-distill/tests/`) |
| git 자동 유지 보수 | `test_team_write.sh` · `fixtures/team_repo.sh`(테스트 15개가 source 한다. 그중 낱개 객체를 직접 치우는데 끄지 않는 것은 `test_team_tasks.sh` 와 `test_team_review_entry.sh` 다) · `plugins/quality-gates/tests/test_compute_test_scope_candidates.sh` · `shared/tests/test_reclaim.py` |

**정해진 것.** 범위 · 상태줄의 3초 제한은 그대로 · 확인하는 방법 · 설계와 PR 하나(§2).

**남은 것.** 고치는 구체적인 방법 둘(OQ1 · OQ2)과 맹점 조사를 건너뛴 것(OQ4)은 설계가 본다.

**결정 목록**

- OQ1 [열림] — 테스트에서 상태줄 제한 시간을 늘리는 구체적인 방법 → 근거 RC1 · RC2 · RC7
- OQ2 [열림] — git 자동 유지 보수를 끄는 자리(레포마다의 설정 / 테스트 전체의 환경 변수) → 근거 RC4 · RC5 · RC6
- OQ3 [해결 ⟨S2⟩] — 시간 초과가 나도 통과해 버리는 `test_status_split_brief_without_roadmap.sh` 도 함께 고칠지 → 근거 RC3
- OQ4 [열림] — 맹점 조사를 건너뛰었다. 두 고침이 놓친 것이 있는지 설계가 본다

## 1. Goal · Non-goal

- Goal: 컴퓨터가 바쁘거나 git 이 배경에서 객체를 묶어도, 상태줄의 내용을 보는 확인과 git 객체 파일을 치우는 확인이 헛실패하지 않는다 ⟨S6⟩
- Goal: 시간 초과가 나서 확인하지 못했는데 통과하는 일이 `test_status_split_brief_without_roadmap.sh` 에서 없어진다 ⟨S2⟩
- Non-goal: 상태줄 명령의 3초 제한을 바꾸거나 그 제한을 바꾸는 설정을 새로 넣기 ⟨S1⟩
- Non-goal: 걸린 시간 자체를 재는 확인을 느슨하게 하기 ⟨S1⟩
- Non-goal: 전체 테스트의 시간을 줄이기(#405) ⟨모델 추론⟩

## 2. 제약

- ☑ confirmed **C1** — 이슈의 두 테스트와 같은 약점이 있는 테스트까지 고친다. 걸린 시간 자체를 재는 확인은 고치지 않는다 ⟨S1⟩
- ☑ confirmed **C2** — #533 은 테스트만 고치고 상태줄 명령의 3초 제한은 그대로 둔다 ⟨S1⟩
- ☑ confirmed **C3** — 고쳐졌는지는 실패 상황을 일부러 만들어 고치기 전과 뒤를 견줘 확인하고, 전체 테스트는 머지 전에 한 번만 돌린다 ⟨S1⟩
- ☑ confirmed **C4** — test_status_split_brief_without_roadmap.sh 도 함께 고친다 — 제한 시간을 늘리고 시간 초과가 나지 않았는지도 본다 ⟨S2⟩
- ☑ confirmed **C5** — 설계 하나와 PR 하나로 간다 ⟨S5⟩

✎ 시간 초과 동작을 보는 확인(`test_control_plane.sh` 의 멈춘 git · 멈춘 상태 계산, `test_default_branch.sh` 의 느린 git)은 3초 제한 그대로 돌아야 한다. 늘린 제한으로 돌리면 그 확인이 뜻을 잃는다. `test_control_plane.sh` 에서 상태줄 코드를 일부러 망가뜨려 보는 확인 가운데 둘(프로세스 묶음 · 시간 예산)도 여기 든다. 앞의 것은 제한이 15초를 넘으면 바깥의 `timed 15` 가 먼저 끊어 아무것도 확인하지 않고 통과하고, 뒤의 것은 사본에 `STATUSLINE_BUDGET = 3.0` 이 정확히 한 번 있어야 한다. 그 사본은 `$S` 폴더를 복사해 만들므로 `$S` 의 제한을 바꾸면 사본에도 옮겨 간다.

## 3. Open Questions

- OQ1: 테스트에서 상태줄 제한 시간을 늘리는 구체적인 방법 → 근거 RC1 · RC2 · RC7
- OQ2: git 자동 유지 보수를 끄는 자리 — 레포마다의 설정인지 테스트 전체의 환경 변수인지 → 근거 RC4 · RC5 · RC6
- OQ3 [해결 ⟨S2⟩]: 시간 초과가 나도 통과해 버리는 `test_status_split_brief_without_roadmap.sh` 도 함께 고칠지 — 해결: 함께 고친다. 제한 시간을 늘리고 시간 초과가 나지 않았는지도 본다 → 근거 RC3
- OQ4: 맹점 조사를 건너뛰었다(모델 판단 — 테스트 파일만 고치는 작은 일이고 두 원인으로 보이는 조건을 일부러 만들어 확인했다. 실제로 실패한 실행에서 그 원인이었는지는 확인하지 못했다). 두 고침이 놓친 것이 있는지 설계가 본다

## 4. External Landscape

외부 선례 무관(@S3) — 이 레포의 테스트만 고치는 일이라 건너뛴다

## 5. 기각 · Blind Spots

- 기각 — `gc.auto=0` 만으로 #529 막기 → `17` 폴더에 객체가 셋 있을 때 재니 그래도 묶였다. `maintenance.auto=false` 면 묶이지 않았다. `conductor_branch_fixture.py` 는 둘 다 끈다 [RC5 → OQ2]
- 기각 — `test_conductor_ledger.py` 도 고치기 → 낱개 객체를 치우는 케이스가 이미 자동 유지 보수를 끈 환경에서 돈다. 낱개 객체를 치우면서 끄지 않는 곳은 `test_team_write.sh` · `team_repo.sh` 를 쓰는 둘 · quality-gates 의 한 파일 · `shared/tests/test_reclaim.py` 다 [RC6 → OQ2]
- 기각 — 상태줄 명령에 제한 시간을 바꾸는 설정 넣기 → 사용자가 테스트만 고치기로 했다(S1). `test_control_plane_parallel.py` 가 테스트 안에서만 제한을 300초로 바꿔 부르는 앞선 예다 [RC7 → OQ1]
- 검토 — steelman 0건: 검토한 방향 2개(테스트에서만 제한 늘리기 · 자동 유지 보수 끄기) · 전제 P1 상태줄은 정해진 대로 동작했다 P2 낱개 파일이 사라지는 것은 배경의 묶기 때문이다 · trigger 후보 두 전제를 뒤집는 재현 결과 → 기각 이유 재현 결과가 두 전제와 맞았고 사용자 제약과 부딪히지 않는다
- 위험 K1 — 숨은 가정 | 실제 실패도 상태줄이 부르는 git 이 느려져서 났다고 본다. 재현은 git 만 0.6초씩 늦춘 것이고, 바쁜 컴퓨터에서 나는 실패를 직접 보지는 않았다 — RC1 (plugins/spec-distill/scripts/control_plane.py#STATUSLINE_BUDGET) [RC1 → OQ1]
- 위험 K2 — 숨은 가정 | `test_team_write.sh` 의 실패도 `17` 폴더 때문에 묶인 것이라고 본다. 묶는 조건은 작은 레포에서 재 확인했고, 실패한 그 실행에서 묶음 파일이 생겼는지는 보지 않았다 — RC4 (plugins/spec-distill/tests/test_team_write.sh#miss_obj) [RC4 → OQ2]
- 위험 K3 — 실패 양식 | `test_control_plane.sh` 에는 내용을 보는 확인과 시간을 재는 확인이 섞여 있다. 한꺼번에 제한을 늘리면 시간 초과를 보는 확인이 아무것도 지키지 못한다 — RC2 (plugins/spec-distill/tests/test_control_plane.sh#sl) [RC2 → OQ1]
- 위험 K4 — 실패 양식 | 없어야 하는 글만 보는 확인은 시간 초과가 나도 통과한다. `test_status_split_brief_without_roadmap.sh` 는 시간 초과 속에서 17개 모두 통과했다. `test_control_plane.sh` 의 일부 변이 확인도 같다 — 글이 없거나 계산 횟수가 그대로면 「변이 잡힘」 으로 센다(392 · 395 · 403 · 628행). 이 확인들도 늘린 제한으로 돌려야 한다 — RC3 (plugins/spec-distill/tests/test_status_split_brief_without_roadmap.sh#cp_line) [RC3 → OQ3]
- 위험 K5 — 실패 양식 | 걸린 시간을 재는 확인은 고치지 않으므로 바쁠 때 여전히 실패할 수 있다(`test_control_plane.sh` 의 `within …` · `test_default_branch.sh` 의 4.5초)

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

> **첫 칸 읽는 법** — 첫 칸은 의도 맞추기 기록 전문이다. 그 안의 「원문」 절과 라운드마다의 「받은 답」 블록만 사용자의 말이고, 그 밖의 줄(질문 · 추천 · 넘김 · 메모)은 모델의 글이다. 추천 수락은 사용자가 고른 모델 문장이다.
- **S1** 🗣 최초 요청:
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
- **S2** ☑ R1 선택:
  > 함께 고친다 — 제한 시간을 늘리고, 시간 초과가 나지 않았는지도 본다(test_status_split_brief_without_roadmap.sh)
- **S3** ☑ R1 선택:
  > 외부 선례 무관 — 이 레포의 테스트만 고치는 일이라 건너뛴다
- **S4** ☑ R1 선택:
  > 설계로 넘긴다 — 상태줄 제한 시간을 늘리는 방법과 git 자동 유지 보수를 끄는 자리를 설계에서 정하고, 확인 결과를 근거로 함께 넘긴다
- **S5** ☑ R2 선택:
  > spec 하나로 — 설계 하나와 PR 하나로 간다
- **S6** ☑ brief 리뷰 라운드 1 선택:
  > 고친다 — 목표를 좁힌다: 목표를 내용을 보는 확인과 git 객체 파일을 치우는 확인으로 좁히고, 시간을 재는 확인은 바쁠 때 여전히 실패할 수 있다고 위험에 적는다

## 7. Next Action

superpowers 와 리더를 쓸 수 있는 레포다. 에픽 하나짜리 로드맵을 만들어 머지한 뒤 리더가 기본 설계 흐름(`superpowers:brainstorming` → `spec-distill:spec-review` → 계획 → 구현)으로 잇는다.
