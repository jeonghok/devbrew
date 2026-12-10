---
type: context-state
seed: docs/superpowers/intent/2026-12-09-hc-workspace-convention-intent.md
session_id: f80ca2f0-08a1-4f9d-aba6-ad5452529b5e
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "@S14 — 사용자 원문 「우리는 그 위치를 잊는쪽을 고치는거야」 · 「hc 어느 폴더에서 작업해야하는지 사용자에게 묻지 않음」 그대로", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "@S5 — 외부 근거(Claude Code worktree 청소 · ghq 뿌리 기록) 처분: 둘 다 취함", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "@S10 — ST1 보완(refined): 만든 주체만 기록 · 자리는 네이티브에서 읽음 · 뿌리는 git config 키", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "@S9 — 숨은 가정 · 실패 양식 모두 받아 설계에서 다룸 · @S7 — TCC 근거로 뿌리를 ~/workspace 로", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "@S16 — 열린 질문 OQ10–OQ14 목록 확인", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "coverage-mapper 첫 dispatch 가 repo_claims 를 냈다(조사 1)", status: closed, evidence: "@S4 — 레포 주장(RC8–RC10 정리 수리 PR 1/PR 2 경계) 처분", reopened: 0, reopen_log: []}
    - {name: record_scope, rationale: "기록이 메울 빈칸 — 위치(어디)인가 귀속(누가 만들었나)도인가 · 있는 기록(자원 줄 · git worktree 목록)을 넓히는가(조사 1 RC11 RC12 RC17)", status: closed, evidence: "@S2 — 기록은 자리와 만든 주체를 담는다", reopened: 0, reopen_log: []}
    - {name: cleanup_actors, rationale: "정리 길 하나 — 이미 도는 정리 주체 전수(Claude Code 주기 청소 · ledger cleanup · PR 2 중첩 정리 · TTL-GC · 다른 서버 거두기)(조사 1)", status: closed, evidence: "@S5 — Claude Code 주기 청소를 정리 주체로 센다 · @S4 — 거두는 주체는 #393 의 지휘 정리", reopened: 0, reopen_log: []}
    - {name: cleanup_seam, rationale: "정리 수리 이음매는 PR 1(#392)/PR 2(#393, 착수 전) 갈라 본다(조사 1 RC8 RC9 RC10)", status: closed, evidence: "@S4 — 거두기는 #393, 이 일은 기록", reopened: 0, reopen_log: []}
    - {name: file_overlap_locks, rationale: "같은 파일을 E2 · E5 · PR 2 · 이 일이 예약 · 바꿀 문구를 테스트가 리터럴로 고정(조사 1 RC4 RC14)", status: closed, evidence: "@S9 — 원격 지시서 문구와 테스트 락을 함께 고친다", reopened: 0, reopen_log: []}
    - {name: scope_reality, rationale: "「hc 로 띄우는 모든 skill」은 지금 epic-conductor 하나 — 약속을 어디에 둘지(조사 1 RC7)", status: closed, evidence: "@S11 — shared 한 곳 + 진입 한 줄 · @S12 — 모든 걸 다 짜지 않는다", reopened: 0, reopen_log: []}
    - {name: verifiability, rationale: "다른 기계 경로를 재 볼 대상이 없음(조사 1 RC3)", status: closed, evidence: "@S13 — 이 Mac 실제 + 다른 기계는 흉내 시험", reopened: 0, reopen_log: []}
    - {name: current_placement, rationale: "지금 자리(이 Mac 의 레포가 ~/Downloads 아래)를 첫 기록으로 받는가(조사 1)", status: closed, evidence: "@S6 — 새 뿌리에 clone 해 새 일은 거기서, 도는 세션은 끝나면 옮김 · @S7 — 뿌리는 ~/workspace · @S8 — 이행 절차를 이 일에 넣음", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: open_questions
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 1, steelman_builder: 1, repo_researcher: 1, open_researcher: 1}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 7, device: orchestrator, round: 8, batch: 6, changed: [], opened: [], summary: "Claude Code 2.1.340 · prunable 0/156 · hc ls --all 은 이 기계 세션 28(live 16 · finished 12)과 cwd · state 를 냄 · git config 읽기 가드는 fef5b39fb(상태줄 기본 브랜치 대조)에서 들어옴"}
    - {n: 6, device: open_researcher, round: 7, batch: 5, changed: [], opened: [], summary: "메모리 키는 git 레포 · autoMemoryDirectory 공식 설정 · slug 폴더 옮기기 우회책 · 심볼릭 링크는 실측 없음 · 청소 결함 보고 여럿과 CHANGELOG 부분 수정"}
    - {n: 5, device: repo_researcher, round: 7, batch: 5, changed: [], opened: [], summary: "## 자원 은 레포×로드맵 단위 · 표지 쥔 세션만 씀 · PR 2 는 에픽 · 경로 칸과 잠금 사유를 읽음 · JSON 내는 명령 선례 셋 · git config 쓰는 코드 없음 · 기계 전체 값 자리는 사용자 설정 파일"}
    - {n: 4, device: orchestrator, round: 7, batch: 4, changed: [], opened: [], summary: "#392 · #393 OPEN · 정리 수리 브랜치 원격 없음 · ghq.root 없음 · devbrew git config 키 0"}
    - {n: 3, device: steelman_builder, round: 4, batch: 3, changed: [OQ7], opened: [], summary: "재검토 사유 없음 · 추천 보완 — 귀속(세션 · 에픽 · 일)만 기록, 자리는 git worktree list 에서 읽고, 뿌리는 git config 키 하나, lock 사유 · worktreeConfig · WorktreeCreate 훅 쓰지 않음"}
    - {n: 2, device: blind_spot_prober, round: 2, batch: 2, changed: [OQ2], opened: [OQ5, OQ6], summary: "레포 옮김은 경로 키 메모리 고아화 · worktree 연결 끊김 · ~/Downloads 는 TCC 보호 폴더 · 하니스 agent worktree 74% 는 기록 밖 · 주기 청소가 기록과 실제를 어긋나게 함"}
    - {n: 1, device: coverage_mapper, round: 1, batch: 1, changed: [], opened: [OQ1, OQ2, OQ3, OQ4], summary: "derived 7 제안 · RC 19 · 웹 4 — 정리 수리는 PR 1/PR 2 로 갈림 · 화면은 E1 몫 · 지시서 두 문구는 테스트가 고정 · 빈칸은 귀속일 수 있음"}
  saturation_log:
    - {k: 2, round: 7, verdict: not_saturated, basis: "묶음 5 가 OQ10 · OQ12 · OQ13 을 바꿈 — git config 는 읽기만 · 기계 전체 값 자리는 사용자 설정 devbrew.md · ## 자원 은 로드맵 단위 · autoMemoryDirectory 공식 설정 · .claude/worktrees 안을 지우는 주체가 문서보다 많음", gaps: ["confirm autoMemoryDirectory 실측 (orchestrator)", "confirm git config 읽기 가드의 이유 · 사용자 설정 층에 뿌리 키 (repo-researcher)", "confirm 귀속 층 두 안 재대조 (steelman-builder)", "explore 에픽 worktree 가 지워진 적 · 데스크톱 GC (orchestrator)", "explore hc ls 범위 · 끝남 알기 (orchestrator)"], user_choice: S18}
    - {k: 1, round: 6, verdict: not_saturated, basis: "최근 두 묶음(조사 2 · 조사 3)이 모두 결정을 바꾸고 열었다 · OQ10–OQ14 를 겨눈 조사 없음", gaps: ["confirm 귀속 층 · ## 자원 · PR 2 계획 입력 (repo-researcher)", "confirm 이행 실물 — 메모리 링크 · 옮김 도구 · 무시된 상태 폴더 (open-researcher)", "explore #392 · #393 실제 상태 (orchestrator)", "explore git config 키 겹침 · 묻는 문구 정본 (repo-researcher)", "explore E1 입력 꼴 (repo-researcher)", "explore 청소 버그 보고 다른 길 (open-researcher)"], user_choice: null}
  open_decisions:
    - {id: OQ1, text: "기록이 메울 빈칸 — 자리(어디)만인가, 누가 · 무엇 때문에 만들었는지도인가", dimension: record_scope, status: resolved, resolved_by: S2}
    - {id: OQ2, text: "지금 있는 자리(이 Mac 의 ~/Downloads/devbrew)를 첫 기록으로 받는가, 새 뿌리를 권하는가", dimension: current_placement, status: resolved, resolved_by: S6}
    - {id: OQ3, text: "중첩까지 거두는 일을 착수 전인 정리 수리 PR 2(#393)와 어떻게 나누는가", dimension: cleanup_seam, status: resolved, resolved_by: S4}
    - {id: OQ5, text: "새 자리로 받을 때 옮길 것(경로로 묶인 메모리 · 무시된 상태 폴더)을 이 일이 맡는가", dimension: current_placement, status: resolved, resolved_by: S8}
    - {id: OQ6, text: "맹점 조사의 숨은 가정 · 실패 양식 처분(TCC 자리 · 기록이 못 덮는 하니스 worktree · 청소와의 어긋남 · 동시 쓰기 · 문구 락)", dimension: blind_spot, status: resolved, resolved_by: S9}
    - {id: OQ7, text: "devbrew 전용 기록을 새로 만드는가, 네이티브 자리(git worktree 목록 · lock 사유 · git config · Claude Code 관리)로 자리와 만든 주체를 담는가", dimension: skepticism, status: resolved, resolved_by: S10}
    - {id: OQ8, text: "약속을 어디에 두는가(shared 한 곳 대 지휘 문서만)", dimension: scope_reality, status: resolved, resolved_by: S11}
    - {id: OQ9, text: "다른 기계 경로 확인을 어디까지 하는가", dimension: verifiability, status: resolved, resolved_by: S13}
    - {id: OQ10, text: "귀속 기록을 어디에 두는가 — `## 자원` 을 넓히는가, 기계 단위 귀속 층을 새로 두는가, 레포 공용 git config 에 worktree 이름을 키로 적는가(자리는 담지 않음)", dimension: record_scope, status: open, resolved_by: null}
    - {id: OQ11, text: "사람이 보는 꼴 — 명령(ghq list 처럼) 하나를 두고 E1 화면이 같은 것을 읽는가", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ12, text: "뿌리 키의 이름(S29)과 그 키가 기록에 없을 때 묻는 문구, devbrew 가 대신 쓸지 사용자가 칠 명령을 알려 줄지, 그리고 주인만 다르고 이름이 같은 레포가 한 기계에 겹칠 때의 처리 (owner 칸을 둘 때 넘기기로 한 세 경우 — 원격이 여럿인 포크 · 주인이나 이름이 바뀐 레포 · 원격이 없거나 GitHub 이 아닌 레포 — 는 owner 칸을 빼며 owner 를 원격 주소에서 얻을 일이 없어져 남지 않는다 — S31 · S32) (자리는 S17 로 git config 전역)", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ13, text: "이행 절차의 세부 — 메모리를 복사할지 연결할지 · 옮길 상태 폴더 목록 · 도는 세션이 끝났음을 어떻게 아는가", dimension: current_placement, status: open, resolved_by: null}
    - {id: OQ14, text: "#393 과의 이음매 시점 — #393 이 먼저 나오면 기록 없이 돌고 뒤에 맞춘다", dimension: cleanup_seam, status: open, resolved_by: null}
    - {id: OQ15, text: "에픽 worktree 를 데스크톱 앱 GC · 종료 정리로부터 지킬지(잠금 · 자리) — 도구 기본 자리 결정과의 관계", dimension: cleanup_actors, status: open, resolved_by: null}
    - {id: OQ4, text: "바깥 근거(Claude Code 자체 worktree 청소 · ghq 의 뿌리 기록) 처분", dimension: landscape, status: resolved, resolved_by: S5}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "자리와 만든 주체 (권장) — 자리 기록에 어디 있는지와 어느 세션 · 에픽 · 일 때문에 생겼는지를 함께 담는다"
  - id: S3
    source: verbatim
    round: 1
    text: "부모 아래 workspace라는 폴더 만들고 거기를 뿌리로 잡자 "
  - id: S4
    source: chosen
    round: 1
    text: "#393 이 거두고 여기는 기록 (권장) — 거두는 동작은 #393 에 맡기고 이 일은 그것이 읽을 기록(자리 · 만든 주체)을 만든다"
  - id: S5
    source: chosen
    round: 1
    text: "둘 다 취함 — Claude Code 주기 청소를 정리 주체 하나로 세고, 뿌리 기록 꼴은 ghq 처럼 표준 자리(git config 등)를 먼저 검토한다"
  - id: S6
    source: verbatim
    round: 2
    text: "거기에 깃 클론하고 새로 시작하는 devbrew 관련은 거기서 하면 되지 않을까? 메모리나 다른거 옮길거가 있어 그럴까 지금 돌고 있는 세션은 끝나면 옮길거고 "
  - id: S7
    source: chosen
    round: 3
    text: "~/workspace — 새 뿌리를 홈 바로 아래 ~/workspace 에 둔다(S3 의 ~/Downloads/workspace 를 TCC 근거로 바꿈)"
  - id: S8
    source: chosen
    round: 3
    text: "이 일에 이행 절차로 (권장) — 옮길 목록과 절차(메모리 복사나 연결 · 상태 폴더)를 이 일의 산출물에 넣고 도는 세션이 끝난 뒤 확인받고 옮긴다"
  - id: S9
    source: chosen
    round: 3
    text: "모두 받아 설계에서 다룸 (권장) — 기록 밖 워크트리의 몫을 밝히고 · 기록은 쓸 때 실제와 대조 · 덧붙이기로 쓰고 · 문구와 테스트를 함께 고친다"
  - id: S10
    source: verbatim
    round: 4
    text: "2, 그래 가능한 표준과 기존 있는 방식 쓰는게 좋아 "
  - id: S11
    source: chosen
    round: 5
    text: "shared 한 곳 + 진입 한 줄 (권장) — 약속과 읽기 · 쓰기 도구를 shared 에 하나로, 지휘 문서와 워크트리를 만드는 skill 은 부르는 한 줄만"
  - id: S12
    source: verbatim
    round: 5
    text: "1, 그리고 stale되지 않도록 모든걸 다 짜지 말고 이해하지?"
  - id: S13
    source: chosen
    round: 5
    text: "이 Mac + 흉내 시험 — 이 Mac 에서 실제로, 다른 기계 갈래는 로컬 흉내 시험으로 확인하고 서버가 붙으면 처음 쓸 때 명령마다 확인"
  - id: S14
    source: chosen
    round: 5
    text: "그대로 — 뿌리 문제는 「우리는 그 위치를 잊는쪽을 고치는거야」 · 「hc 어느 폴더에서 작업해야하는지 사용자에게 묻지 않음」"
  - id: S15
    source: chosen
    round: 6
    text: "맞다 — 「모든 걸 다 짜지 말고」 = 약속은 짧은 지침 한 곳 · 자리 같은 사실은 문서에 박지 않고 네이티브에서 그때 읽음 · 도구는 최소 · 세부는 설계 · 구현 때 그 시점 사실로"
  - id: S16
    source: chosen
    round: 6
    text: "맞다 — 설계로 넘길 열린 질문 다섯(OQ10–OQ14)"
  - id: S17
    source: chosen
    round: 8
    text: "git config 전역 키 (권장) — 이 기계의 workspace 뿌리를 git 사용자 전역 설정의 키 하나에 적는다(devbrew 사용자 설정 파일이 아니라)"
  - id: S18
    source: chosen
    round: 8
    text: "멈추고 brief 로 (권장) — 남은 빈 곳(autoMemoryDirectory 실측 · 귀속 층 두 안 재대조 · 에픽 worktree 보호)은 열린 질문으로 설계 · 구현 때"
  - id: S19
    source: verbatim
    round: 9
    text: "그냥 없던일로 하자"
  - id: S20
    source: verbatim
    round: 9
    text: "아니 저쪽 세션에서 하던일 다른 기계 사용 시점 판단"
  - id: S21
    source: chosen
    round: 10
    text: "고친다 — git config 후보 추가"
  - id: S22
    source: verbatim
    round: 10
    text: "1, ghq가 gh 이거 말하는거지? "
  - id: S23
    source: chosen
    round: 10
    text: "고친다 — ghq.root 와 배치 따름"
  - id: S24
    source: chosen
    round: 10
    text: "고친다 — 함께 없던 일"
  - id: S25
    source: verbatim
    round: 10
    text: "ghq의 방식을 차용하도록 하자 "
  - id: S26
    source: chosen
    round: 11
    text: "고친다 — C1 을 넓힘"
  - id: S27
    source: verbatim
    round: 12
    text: "ghq는 안쓸거야 그 사용자를 고려하지도 않을거고 그러니 그걸 전재로 다시 생각해, 나는 gh같이 더 큰곳의 표준을 따르려 했던거야"
  - id: S28
    source: verbatim
    round: 13
    text: "1, 그래서 저 오너에다가 이름을 다르게 넣겠다는거지? 그런데 저게 그 용도의 값인가? owner가 혼용될거 같은데 지금 같은 계정 이름이 아니라 "
  - id: S29
    source: chosen
    round: 13
    text: "설계에 통째로 맡김"
  - id: S30
    source: verbatim
    round: 14
    text: "1, 저 형식으로 다른 위치에 두겠다는거인가? 원격과 혼용은 안되는지 생각해봐"
  - id: S31
    source: chosen
    round: 15
    text: "정하고 세 경우는 넘김"
  - id: S32
    source: verbatim
    round: 16
    text: "1, 저게 경로를 정하는거였구나 owner는 두지말자 root repo로 하고 여기서 root가 사용자가 정한 위치인거지? 나는 저게 에이전트가 만든걸 추적하는데 쓰이는줄 알았는데 그건 어떻게 되었어"
  - id: S33
    source: chosen
    round: 17
    text: "현재 변경 유지"
  - id: S34
    source: chosen
    round: 17
    text: "현재 변경 유지"
  - id: S35
    source: chosen
    round: 17
    text: "현재 변경 유지"
  - id: S36
    source: chosen
    round: 17
    text: "현재 변경 유지"
  - id: S37
    source: chosen
    round: 18
    text: "열지 않음"
confirm_repost_count: 0
brief_review_degradations: []
---

## 풀린 입력

~~~~
---
type: intent-seed
next_phase: spec-distill:context-build
audit_file: 2026-12-09-hc-workspace-convention-intent.audit.md
---

hc 로 세션을 띄울 때 어느 폴더에서 일할지 사용자에게 묻지 않는다. 그리고 워크트리와 작업 자리가 서버 곳곳에 흩어져 정리도 관리도 어렵다. 지금 이 레포에만 워크트리가 150개가 넘고 워크트리 안의 워크트리도 여럿이다. 지휘자의 다른 서버 지시서는 사용자가 자리를 말하지 않았으면 다시 묻지 않고 이 기계와 같은 경로로 가고, 거기에 레포가 없으면 멈춘다고 정해 두었다 — 그 지시서는 서버가 붙은 환경에서 돌려 본 적이 없다.

만들 것은 위치를 막는 규칙이 아니라 경로를 알 수 있게 하는 약속이다. 도구가 원래 정한 자리는 그대로 쓰고, 작업은 workspace 폴더 아래에서 한다.

작업 자리 약속은 지휘자뿐 아니라 hc 로 세션을 띄우는 devbrew 의 모든 skill 이 따른다. (사용자 확인)

기계마다 workspace 뿌리 아래에 레포를 두고, 워크트리 · 상태 같은 레포 안의 자리는 도구가 정한 곳(.claude)에 그대로 둔다. (사용자 확인)

그 기계의 workspace 자리가 기록에 없을 때만 사용자에게 묻고, 답을 기록해 다음부터는 묻지 않고 그 자리로 간다. (사용자 확인)

다른 기계의 workspace 에 레포가 없으면 그 기계의 workspace 에 받아 올지 한 번 물어, 승낙하면 받아 온 뒤 띄운다. (사용자 확인)

워크트리 안의 워크트리는 도구 기본대로 그 안에 두고, 어디 있는지 기록으로 알게 해 거둘 때 중첩까지 따라간다. (사용자 확인)

경로는 사용자와 에이전트가 함께 알 수 있게 하고, 목적은 자리를 놓치지 않는 것이다 — 누수 수리가 지우는 쪽을 고쳤다면 이 일은 자리를 잊는 쪽을 고친다. (사용자 확인)

거두기까지 이번 일에 넣되, 새 정리 장치를 따로 만들지 않고 도는 정리 수리(#392 · #393)와 기존 정리 장치를 이어 써서 거두는 길이 하나가 되게 한다. (사용자 확인) 도는 정리 수리는 브랜치 fix/tmp-cleanup-leaks 의 일이다. 그 설계는 에픽 머지 때 일꾼 자원을 지우고 돌아온 하위 agent 의 워크트리를 치우는 것을 한다. 이미 쌓인 것은 머지 뒤 그쪽에서 수와 크기를 보이고 확인받아 지우기로 미뤄 두었고, 워크트리 자리 통일 · 중첩 금지 · 읽기 화면에 보이기는 다시 쌓이면 새 이슈로 넘긴다고 적었다. 이 일이 그 가운데 무엇을 이어받을지는 그 브랜치의 지금 모습과 맞춰 정한다. 워크트리 자리를 한 곳으로 모으지는 않는다(자리는 도구 기본대로 두고 기록으로 안다). 정리 길은 하나여야 한다.

다른 기계는 쓰는 것이 이로울 때 쓰라는 뜻이고, 기계를 묻고 · 권하고 · 말한 기계에서 끝내는 것은 예시이지 매번 거쳐야 할 절차가 아니다. (사용자 확인)

다른 기계를 쓰는 판단은 지휘자 밖(devbrew 전체 몫)까지 지휘자 hc 활용 세션이 맡고, 이 일은 작업 자리 약속에 집중하며 그 세션과 계속 소통해 맞춘다. (사용자 확인) 그 세션은 브랜치 feature/conductor-hc-leverage 에서 같은 날 요청을 정리하고 있고, 이 나눔을 그쪽에서도 사용자가 확인했다. 기계 · 띄울 자리에 닿는 결정이 어느 쪽에서 나오든 서로 알린다.

기록된 자리를 화면에 보여 주는 일은 artifact-dashboard 로드맵의 대시보드 쪽이 맡고, 그쪽 설계는 더 성능 높은 모델이 기안한다. (사용자 확인)

이 일은 E2 와 따로 가고, E2 에는 이 일이 끝난 자리에서 더 고칠 것을 이어서 고치라고 넘긴다. (사용자 확인) E2 는 artifact-dashboard 로드맵의 herdr 필수화 에픽이고 아직 시작 전이며, 이 일이 고칠 지휘 문서를 경로 예약에 두고 있다.

workspace 뿌리의 기본 이름, 기록을 어디에 어떤 꼴로 둘지, 사람이 보는 한 곳이 목록인지 명령인지는 정하지 않았다 — 네가 조사하고 제안하되, 위치를 막는 장치로 만들지 마라.

다시 검증할 것 — 사용자가 말한 「누수 수리에서 올린 이슈」 가 #392 · #393 인지 그 세션이 새로 올린 다른 이슈인지 확인하지 않았다. 정리 수리는 아직 진행 중이라 이음매는 그 브랜치의 지금 모습으로 다시 봐야 한다. 사용자가 「E2의 대시보드」 라 부른 화면이 그 로드맵의 어느 에픽 몫인지(현황 화면은 E1 이다) 확인하지 않았다. 지시서의 「다시 묻지 않고 같은 경로로」 와 「레포가 없으면 멈춤」 이 이 약속으로 바뀐다는 것은 내 추론이다. 이 Mac 의 hc 에는 지금 등록된 다른 기계가 없어서, 다른 서버에서의 동작은 아무도 재 보지 않았다.
~~~~

## R10

### 지금 이해
brief 리뷰 1라운드(reviewing-brief) 라운드 게이트 — 정할 것 셋. ghq 가 gh 인지 물어(S22) ghq 는 GitHub 공식이 아닌 개인 오픈소스 도구이고 고친다는 키 이름과 배치만 빌린다고 답했다.
조사 호출 5/60 · 이 라운드 본체 직접 0

### 다음 결정
리뷰 결정 셋(만든 주체 자리 후보 · ghq 따름 · 지정 기계) · 추천: 없음 — 리뷰 결정은 사용자 몫

### 질문
(리뷰 게이트) 귀속 자리 후보 · ghq 따름 · 지정 기계 — 고친다 / 그대로 둔다 / 나중에 정한다

### 답
→ S21 · S22 · S23 · S24 · S25

## R11

### 지금 이해
brief 리뷰 2라운드 라운드 게이트 — 정할 것 하나(C1 의 범위가 D18 과 다름 · hc 를 쓰는 skill 은 지휘자 하나 · quality-gates 는 hc 없이 worktree 를 만든다).
조사 호출 5/60 · 이 라운드 본체 직접 0

### 다음 결정
약속 범위 · 추천: C1 을 넓힘

### 질문
(리뷰 게이트) 약속 범위 — C1 을 넓힘 / D18 을 좁힘 / 그대로 둔다 / 나중에 정한다

### 답
→ S26

## R12

### 지금 이해
brief 리뷰 3라운드 승인 게이트(재리뷰 상한) — 정할 것 하나(뿌리를 읽는 순서를 ghq 와 맞출지). 사용자 답 S27: ghq 는 쓰지 않고 ghq 사용자도 고려하지 않는다 · 따르려던 것은 gh 같은 더 큰 곳의 표준이었다 → 그 지적은 기각, 추가 라운드는 열지 않음. D23(ghq 방식 차용 · S23 · S25)은 S22 의 오해(ghq 를 gh 로 앎) 위에서 고른 것이라 다시 생각해야 한다.
조사 호출 5/60 · 이 라운드 본체 직접 0

### 다음 결정
D23 다시 정하기 — ghq 를 전제로 하지 않고 gh 같은 큰 곳의 표준을 따르는 뿌리 키 · 레포 배치 · 추천: 없음 — 아직 안을 내지 않음(compact 뒤 사용자와 이어 정한다)

### 질문
(리뷰 승인 게이트) 뿌리 읽는 순서 — 고친다 / 그대로 둔다 / 나중에 정한다 · 추가 라운드 — 열지 않음 / 열기

### 답
→ S27 · 추가 라운드 「열지 않음」

## R13

### 지금 이해
D23 다시 정하기(S27). 경로 (a) 로 확인: gh 2.88.1 설정 키 11개에 뿌리 폴더 키 없음 · `gh repo clone <OWNER/REPO> [<directory>]` 는 폴더를 주지 않으면 지금 폴더에 `<repo>` 로 받음 · git 에도 뿌리 키 표준 없음 · 이 Mac 에 `~/workspace` 는 아직 없음.
조사 호출 5/60 · 이 라운드 본체 직접 1

### 다음 결정
D23 레포 배치 · 추천: <root>/<owner>/<repo>
뿌리 키 이름 · 추천: devbrew 이름 아래

### 질문
레포 배치 — 「<root>/<owner>/<repo>」 / 「<root>/<repo>」 / 「<root>/<host>/<owner>/<repo>」
뿌리 키 — 「devbrew 이름 아래」 / 「설계에 통째로 맡김」

### 답
→ S28 · S29

## R14

### 지금 이해
S28 의 물음에 답함 — owner 는 새로 짓는 이름도 기계 계정 이름(jeonghokim)도 아니고 원격 주소의 GitHub 주인(github.com/jeonghok/devbrew → jeonghok)이다. 개인 계정과 조직이 그 칸에 함께 온다.
조사 호출 5/60 · 이 라운드 본체 직접 1

### 다음 결정
D23 레포 배치 확인 · 추천: owner 칸 둠

### 질문
「owner 칸 둠」 / 「owner 칸 빼기」

### 답
→ S30

## R15

### 지금 이해
S30 에 답함 — 새로 받는 레포는 새 자리에 두고 있던 레포는 이행 절차(OQ5 · OQ13)로 옮긴다. 다른 기계와는 owner 가 원격 주소에서 나와 같은 상대 경로가 된다. git 원격과는 세 경우(포크 · 주인이나 이름이 바뀐 레포 · 원격 없음이나 GitHub 밖)가 남는다.
조사 호출 5/60 · 이 라운드 본체 직접 0

### 다음 결정
D23 확정과 세 경우의 처리 · 추천: 정하고 세 경우는 넘김

### 질문
「정하고 세 경우는 넘김」 / 「세 경우도 지금 정함」 / 「owner 칸 빼기」

### 답
→ S31

## R16

### 지금 이해
D23 을 다시 정한 뒤 리뷰 추가 라운드를 물음(재리뷰 상한 찬 상태 · 리뷰 뒤 고친 다섯 곳). S32: 「1」 = 추가 라운드 열기, 그리고 owner 칸을 빼고 `<root>/<repo>` 로. 물음 둘 — root 는 사용자가 정한 자리인가(그렇다 — 이 Mac 은 `~/workspace`, S7 · 기록에 없을 때 묻는다 C3) · 에이전트가 만든 것 추적은 어떻게 되었나(D10 · Goal ⟨S4⟩ 그대로, 기록 자리는 OQ10 에 열림 — D23 은 레포가 놓일 경로만 정한다).
조사 호출 5/60 · 이 라운드 본체 직접 0

### 다음 결정
리뷰 추가 라운드 · 추천: 열기

### 질문
(리뷰 승인 게이트) 「열기」 / 「열지 않음」

### 답
→ S32

## R17

### 지금 이해
brief 리뷰 4라운드(상한 밖 · S32 로 엶) 승인 게이트 1단계 — 정할 것 넷(지적 없이 바뀐 절 §0 · §2 · §3 · §5 — D23 을 다시 정하며 저자가 고친 곳) · 고칠 곳 여섯(ghq 판 흔적 · 모델 풀이가 사용자 말처럼 적힘).
조사 호출 5/60 · 이 라운드 본체 직접 0

### 다음 결정
바뀐 절 넷 · 추천: 현재 변경 유지

### 질문
(리뷰 승인 게이트) 절마다 「현재 변경 유지」 / 「이전 상태로 원복」 / 「나중에 정한다」

### 답
→ S33 · S34 · S35 · S36

## R18

### 지금 이해
4라운드 고칠 곳 여섯을 고침(게이트 · 원문 대조 통과). 엔진은 다음 라운드에서야 고침을 센다.
조사 호출 5/60 · 이 라운드 본체 직접 0

### 다음 결정
리뷰 추가 라운드 · 추천: 열지 않음

### 질문
(리뷰 승인 게이트) 「열지 않음」 / 「열기」

### 답
→ S37

## audit §2 대기 줄
- 포화 판정 1: 아직 — 빈 곳 6개
- 포화 판정 2: 아직 — 빈 곳 5개
- 사용자 종료(@S18) — 마지막 판정 아직

## 반대 논거 기록 대기
#### ST1 — devbrew 전용 기록 대 네이티브 자리
- dispatch 입력: goal = intent-sync 라운드 4 답 원문(「1, 놓치지 않기 위함이야 … 우리는 그 위치를 잊는쪽을 고치는거야 …」) · 전제 P1–P9(P1 · P2 · P3 · P9 원문 · intent-sync 확인, P4 S2, P5 S4, P6 S5, P7 S6–S8, P8 S9) · 제약 = 원 요청과 intent-sync 직접 친 답 전부 + S2–S9
- trigger: 기존 사용자 제약(「네이티브하게 지정된 위치」 · 「제약이 아니라 약속」)과의 충돌 + landscape 모순(git worktree 목록 · lock 사유 · git config · Claude Code 관리가 이미 자리 · 귀속을 담을 수 있음)
- builder 출력(verbatim):

```yaml
case_for_alternative:
  statement: "새 devbrew 파일 · 원장을 만들지 않는다. 자리는 네이티브 목록에서 그때그때 읽고, 레포 밖 뿌리는 git config 키에 둔다. 만든 주체는 네이티브 기록이 이미 담는 만큼 읽어 쓰고, 빈 부분만 있는 원장(`## 자원`)에 붙인다."
  strongest: "목적은 「놓치지 않기」다. 이 기준에서 가장 놓치기 어려운 기록은 대상 자체에 붙어 있다가 대상과 함께 사라지는 기록이다. `git worktree list --porcelain` 은 중첩 · 하니스 agent-* · 다른 세션이 만든 것까지 모든 worktree 를 빠짐없이 낸다. 잠긴 worktree 는 사유도 함께 나온다. 이 레포의 하니스 잠금 사유는 이미 「claude agent agent-<id> (pid N start <때>)」 꼴로 만든 프로세스를 적고 있다(RC20). 하니스가 만든 worktree 는 74% 인데 skill 이 남기는 기록으로는 못 덮는다. 네이티브 목록은 그것까지 덮는다. 뿌리는 ghq 의 선례대로 `git config` 의 키 하나로 둔다. 레포 목록도 기록하지 않고 뿌리 아래를 훑어서 낸다. 이렇게 하면 장부가 하나뿐이라 어긋남 · 동시 쓰기 · 옮긴 뒤 낡은 경로라는 실패 양식(P8)이 애초에 생기지 않는다. worktrunk 도 자기 상태를 `.git/` 와 `git config worktrunk.*` 에만 둔다. 사용자 원문 「네이티브하게 지정된 위치」 · 「하나를 잘 만들라」와 가장 가깝다."
case_for_current:
  strongest: "네이티브 자리는 P4 의 「만든 주체」를 «어느 세션 · 에픽 · 일» 수준으로 담지 못한다. 담게 만들면 다른 것이 깨진다. (1) 잠금 사유는 Claude Code 가 쓰는 칸이다. 그 프로세스가 끝나면 주기 청소가 잠금을 푼다. 그러면 그나마 있던 pid 귀속도 사라진다. devbrew 가 직접 잠금을 걸어 사유를 적으면 「The sweep never releases a lock you set yourself」 때문에 네이티브 청소가 그 worktree 를 영원히 건너뛴다. P6 에서 정리 주체 하나로 세기로 한 그 청소를 끄는 셈이다. (2) worktree 마다 따로 두는 git config 는 `extensions.worktreeConfig` 를 켜야 쓸 수 있다. 이것은 레포 형식을 바꾸고, 옛 git 이 그 레포를 거부한다. (3) 임시 폴더 · relay 파일 · 다른 서버의 `<서버>:<경로>` 는 git 목록에 아예 들어가지 않는다. (4) `## 자원` 은 로드맵마다 따로 있다. 줄을 지우면 기억도 함께 사라진다(RC17). 정리 수리(#393)가 쌓인 worktree 를 못 거둔 이유는 자리가 아니라 귀속을 몰라서였다(RC11). 따라서 기계 단위로 귀속을 적는 기록이 있어야 #393 이 읽을 것이 생긴다(P5)."
premise_refutation:
  hits: []
premise_list_challenge: "전제 목록에 빠진 것이 둘 있다. (a) 「자리」의 진실 원천이 무엇인지 정하지 않았다. P4 는 기록이 자리와 만든 주체를 «담는다»고만 한다. 그래서 새 기록이 자리 목록을 다시 쓰는 것(git worktree 목록과 이중 장부)인지, 네이티브 목록에 귀속만 덧씌우는 것인지가 열려 있다. 레포에는 이미 뒤쪽 꼴이 있다. `c_orphans` 는 `git worktree list` 를 진실로 삼고 `## 자원` 을 귀속으로 겹친다(RC22). 전제로 「자리는 네이티브 목록에서 읽고, 기록은 네이티브가 못 담는 귀속만 담는다」를 두어야 한다. 사용자 원문 「갈라지지 않게 … 하나를 잘 만들라」는 거두는 길에 대해 한 말이다. 그래도 같은 논리가 기록에도 걸린다. (b) 이미 있는 귀속 기록 둘이 전제에 없다. 로드맵별 `## 자원`(종류 · 경로 · 에픽 · 용도 · 만든 때, RC21)과 하니스의 잠금 사유(RC20)다. P4 · P8 은 이 둘과의 관계(넓혀 쓰는가, 새로 만드는가)를 말하지 않는다. 그 밖에 P7 의 옮김(~/workspace 로 새로 clone)은 경로를 열쇠로 쓰는 모든 기록을 낡게 만든다. 새 devbrew 기록도 `## 자원` 도 같다. 이 비용도 전제에 드러나지 않는다. 이 입력은 처음 받았다(반복 아님)."
recommendation: refined
refined_takes: "만든 주체(세션 · 에픽 · 일) 귀속은 기록한다. 네이티브는 이것을 pid 수준까지만 담고, 그것도 청소 때 풀려 사라지기 때문이다. 기계 단위의 workspace 뿌리는 ghq 처럼 사용자 전역 `git config` 키 하나로 둔다(P6 · P9). 뿌리가 없을 때만 묻고, 그 답을 그 키에 적는다. #393 이 읽을 귀속 정보를 남긴다(P5). 다른 서버 · git 밖 자원(임시 · relay · `<서버>:<경로>`)도 귀속 기록 대상에 넣는다."
refined_drops: "자리 목록을 다시 쓰는 새 파일 · 새 원장은 버린다. worktree 의 «어디»는 늘 `git worktree list --porcelain` 에서 읽는다(중첩 · 하니스 잠금 사유 포함). 레포의 «어디»는 뿌리 아래를 훑어서 낸다. 귀속은 네이티브 목록 위에 경로를 열쇠로 덧씌우는 층으로만 둔다. 가능하면 `## 자원` 을 넓히는 꼴로, 새로 만들더라도 자리의 진실은 담지 않는다. devbrew 귀속을 `git worktree lock --reason` 에 적지 않는다. 사용자 잠금이 되어 Claude Code 주기 청소를 막기 때문이다. `extensions.worktreeConfig` 를 켜지 않는다. 레포 형식이 바뀌기 때문이다. WorktreeCreate 훅으로 생성을 대체하지 않는다."
evidence:
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: current
    claim: "Claude Code 는 agent · 배경 세션 worktree 에 `git worktree lock` 을 건다. 주기 청소는 끝난 프로세스의 Claude Code 잠금을 풀지만 「The sweep never releases a lock you set yourself with `git worktree lock`」. 그래서 devbrew 가 잠금 사유에 귀속을 적으면 네이티브 청소 대상에서 영구히 빠진다. 반대로 Claude Code 가 적은 잠금 사유(귀속)는 청소 때 사라진다."
    touches: [P6, P4]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: both
    claim: "기본 자리는 `.claude/worktrees/<name>/` 이다. 주기 청소는 `.claude/worktrees/` 밖에 `git worktree add` 로 만든 것은 남긴다. 자리를 바꾸려면 「Configure a `WorktreeCreate` hook to replace the default `git worktree` logic entirely」 해야 한다. 그래서 생성 시점에 devbrew 가 하니스 worktree 를 기록하려면 생성을 통째로 대체해야 하고, 그 대가가 크다."
    touches: [P2, P8]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: alternative
    claim: "Claude Code 가 git 으로 만든 worktree 에 들어가고 나오면 transcript 가 따라간다. 세션의 worktree 묶음(binding)과 그 해제도 transcript 에 적힌다. «어느 세션이 어느 worktree 에»의 연결은 네이티브로 이미 남는다. 다만 에픽 · 일 수준은 아니다."
    touches: [P4]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://git-scm.com/docs/git-worktree"
    supports: both
    claim: "`list --porcelain` 은 잠긴 worktree 를 `locked <사유>` 로 내고 사라진 것을 `prunable` 로 낸다. 자리 목록의 네이티브 원천이다. worktree 마다 따로 두는 config 는 `extensions.worktreeConfig` 를 켜야 하는데, 「Older Git versions will refuse to access repositories with this extension」. 귀속 칸으로 쓰기에는 레포 형식을 바꾸는 비용이 있다."
    touches: [P4, P8]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://github.com/x-motemen/ghq"
    supports: alternative
    claim: "ghq 는 뿌리를 git config `ghq.root` 에 둔다. 값은 여럿일 수 있고 마지막 값이 주 뿌리다. 환경 변수 `GHQ_ROOT` 가 가장 우선이다. 기본값은 ~/ghq 다. 레포 목록은 기록하지 않고 뿌리 아래를 훑어서 낸다(`ghq list`). 기계별 뿌리를 새 파일 없이 표준 자리에 두는 선례다."
    touches: [P6, P9]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://docs.rs/crate/worktrunk/0.45.0/source/docs/static/faq.md"
    supports: alternative
    claim: "AI agent 병렬 작업용 worktree 관리 도구 worktrunk 는 자기 상태를 `.git/` 안(`git config worktrunk.*` 키 · `.git/wt/`)에만 둔다. 「No files outside `.git/`, config directories, or worktree directories」 · 「No modifications to `~/.gitconfig`」. 도구 메타데이터를 git 의 네이티브 자리에 두는 선례다."
    touches: [P2]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
repo_claims:
  - id: RC20
    path: ".git/worktrees/agent-a12506e61b9b604b2/locked (본 checkout /Users/jeonghokim/Downloads/devbrew 기준)"
    anchor: "claude agent agent-a12506e61b9b604b2 (pid 26612 start Thu Dec  3 10:35:32 2026)"
    line: 1
    claim: "하니스가 만든 agent-* worktree 의 잠금 사유에는 이미 만든 주체가 프로세스 수준(agent id · pid · 시작 시각)으로 적혀 있다. 확인한 15개 모두 이 꼴이다. pid 7311 · 26612 두 세션, 12-03 시작. 6일이 지났는데도 잠금이 남아 있다. 네이티브 귀속은 있지만 세션 · 에픽 · 일 수준이 아니다. 청소가 언제 돌아 풀지도 기대에 맞지 않을 수 있다."
    touches: [P4, P8]
    decides: [OQ7]
  - id: RC21
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def add_resource — 「`## 자원` 에 한 줄을 더한다 — 칸은 `종류 · 경로 · 에픽 · 용도 · 만든 때`.」"
    line: 870
    claim: "지휘자가 만드는 자원의 «자리와 만든 주체» 기록은 이미 있다. 로드맵마다 있고, 표지를 쥔 세션만 쓴다. 새 devbrew 기록을 만들면 이 원장과 범위가 겹친다."
    touches: [P4]
    decides: [OQ7]
  - id: RC22
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def c_orphans — 「known = {str(Path(r[\"경로\"]).resolve()) for r in load(root, a.roadmap)[\"자원\"]}」 · 「stray = [w for w in items[1:] if w[\"path\"] not in known]」"
    line: 1032
    claim: "레포는 이미 «자리는 `git worktree list`(worktrees()) 가 진실, 귀속은 `## 자원` 이 덧씌움» 꼴을 쓴다. 자리를 원장에 다시 쓰지 않는 선례다."
    touches: [P4, P5]
    decides: [OQ7]
```

참고 경로: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/hc-workspace-convention/plugins/spec-distill/scripts/conductor_ledger.py · /Users/jeonghokim/Downloads/devbrew/.git/worktrees/agent-a12506e61b9b604b2/locked · /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/hc-workspace-convention/docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md(앞선 조사 RC1–RC19 와 겹치지 않게 RC20 부터 번호를 매겼다).

확인하지 못한 것:
- claudeissues.com 의 청소 버그 보고(#89199 · #74719 — 청소가 지저분한 · 사용자 worktree 를 지운다는 보고)는 DNS 실패로 본문을 열지 못했다. 그래서 근거에 넣지 않았다.
- `config.worktree` 가 `remove` · `prune` 때 함께 지워지는지는 git 문서에 명시돼 있지 않다. 추론일 뿐이라 주장하지 않았다.

- 게이트-전 확인:
  - RC24(builder RC20) — 확인 — /Users/jeonghokim/Downloads/devbrew/.git/worktrees/agent-a12506e61b9b604b2/locked#claude agent agent-a12506e61b9b604b2 — 주장과 일치(잠긴 agent worktree 20개 모두 같은 꼴 · builder 는 15개 확인이라 적음)
  - RC25(builder RC21) — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def add_resource — 주장과 일치(870–871행)
  - RC26(builder RC22) — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_orphans — 주장과 일치(1032–1035행)
  - evidence 1–3(code.claude.com worktrees) — 확인 — 본체가 1차 자료로 다시 읽음: 「The sweep never releases a lock you set yourself with `git worktree lock`」 · 「Configure a `WorktreeCreate` hook to replace the default `git worktree` logic entirely」 · 「Claude Code takes a `git worktree lock` on the worktree it creates for an agent」
  - evidence 4–6(git-scm · ghq · worktrunk) — 부착 대조: 전제 문장과 충돌 주장 없음(지지 · 대안) — 본체 재방문 안 함
  - 재검토 자격: 재검토 사유 없음 — 확인된 전제 충돌 0건
- 사용자 선택: S10 — 보완(refined) · builder 추천 refined 와 같음 · premise_list_challenge 받아들임(자리의 진실 원천은 네이티브 목록, 기록은 귀속만 · 기존 귀속 기록 `## 자원` · 하니스 잠금 사유와의 관계 · 옮김이 경로 키 기록을 낡게 함)
- §5 재료: - 기각 — 자리 목록을 다시 쓰는 새 devbrew 파일 · 원장, 잠금 사유에 귀속 적기, extensions.worktreeConfig, WorktreeCreate 훅 → 이중 장부 · 청소 차단 · 레포 형식 변경 · 생성 대체 — verdict: refined — ST1 — 부착 6/6

## 위험 줄 대기
- 위험 — 숨은 가정: 새 자리로 clone 하면 경로 키로 묶인 자동 메모리 · 세션 기록이 따라오지 않는다 — https://claudeissues.com/issue/69752-project-memory-chat-history-are-keyed-by-absolute-path-moving-a-project-dir-sile · 본체 확인(memory 157개 파일)
- 위험 — 숨은 가정: ~/Downloads/workspace 는 여전히 macOS TCC 보호 폴더 안이다 — https://eclecticlight.co/2025/11/08/explainer-permissions-privacy-and-tcc/
- 위험 — 숨은 가정: skill 이 남기는 기록은 하니스가 만드는 agent-* worktree(74%)를 덮지 못한다 — https://code.claude.com/docs/en/worktrees
- 위험 — 실패 양식: Claude Code 주기 청소가 기록과 실제를 어긋나게 한다 — https://code.claude.com/docs/en/worktrees
- 위험 — 실패 양식: 원격 지시서의 옛 두 문구를 락이 고정해 바꾸면 RED, 안 바꾸면 약속이 공허 — plugins/spec-distill/tests/test_conductor_dispatch_reference.sh
- 위험 — 실패 양식: 같은 기계 여러 세션이 한 기록을 동시에 고쳐 줄이 사라진다 — https://code.claude.com/docs/en/worktrees
- 위험 — 실패 양식: 「같은 경로」 유도가 이 Mac 의 ~/Downloads 자리를 서버 기본값으로 번지게 한다 — plugins/spec-distill/references/conductor-remote.md

### 조사 1 — coverage-mapper · R1 · 묶음 1

```yaml
derived_dimensions:
  - name: "기록의 범위와 자리 — 기계별 · 레포를 넘는 기록인가, 지금 있는 기록(로드맵별 `## 자원` 줄 · git worktree 목록)을 넓혀 쓰는가"
    rationale: "seed 는 「기록」을 새것처럼 다루는데, 자리 기록은 이미 둘 있다. 하나는 다른 서버의 자원 줄 `<서버>:<경로>` 로, 로드맵마다 따로 두는 기계 상태다(RC18). 다른 하나는 git 공용 디렉토리가 쥔 worktree 목록으로, 정리 수리 설계가 이 목록에서 중첩 6개를 셌다(RC12). 없는 것은 셋이다. 기계마다 workspace 뿌리를 적은 기록, 레포와 skill 을 넘는 기록, 「누가 만든 worktree 인가」 귀속 정보다(RC11). 이 셋 중 무엇이 빠졌는지를 먼저 갈라야 새 장치를 만들지 기존 기록을 넓힐지가 정해진다."
  - name: "정리 주체의 전수 열거 — 정리 길을 하나로 만들 때 이미 도는 정리 주체들"
    rationale: "사용자가 요구한 것은 「정리 길은 하나」다. 그런데 seed 는 #392·#393 과 기존 장치만 든다. 실제로는 Claude Code 자체에도 정리 주체가 둘 있다. 세션 종료 때의 정리와, cleanupPeriodDays 기준으로 도는 주기 청소다. 주기 청소는 끝난 세션의 잠금을 풀고, `.claude/worktrees/` 밖에 `git worktree add` 로 만든 worktree 는 건드리지 않는다(웹 근거 1). 여기에 ledger cleanup, PR 2 가 더할 중첩 정리(RC10), TTL-GC(`shared/gc/gc_common.py`), 다른 서버 지시서의 `## 적기와 거두기` 가 있다. 이 주체들을 열거하지 않으면 「하나」가 무엇과 겹치고 무엇을 비워 두는지 판정할 수 없다."
  - name: "정리 수리와의 이음매는 지금 브랜치 모습 기준으로 본다(PR 1 / PR 2 분리)"
    rationale: "seed 의 전제와 레포 사실이 다르다. seed 는 fix/tmp-cleanup-leaks 가 「에픽 머지 때 일꾼 자원 지우기 · 돌아온 하위 agent worktree 치우기」를 한다고 썼다. 하지만 그 브랜치는 PR 1(#392, 임시 폴더 · 캐시)만 맡는다. G5 · G6 · 중첩 정리는 PR 2(#393)의 몫이고, PR 1 이 머지된 뒤 새 브랜치 fix/conductor-cleanup-timing 에서 시작하며 아직 착수 전이다(RC8 · RC9). 이 일이 이어받을 경계는 아직 코드가 없는 PR 2 와 맞춰야 한다."
  - name: "문서 소유권 · 텍스트 락 충돌 — 같은 파일을 여러 일이 예약하고, 바꿀 문구가 테스트에 박혀 있음"
    rationale: "이 일이 바꿀 문구 둘은 테스트가 리터럴로 고정한다. conductor-remote 의 「다시 묻지 않고 같은 경로로 간다」 와 「레포를 받아 오지 않고, 이 기계에서 대신 띄우지도 않는다」 다(RC4). 고칠 파일도 여러 일이 함께 예약했다. conductor-dispatch.md 는 E2 · E5 · PR 2 가, conductor_ledger.py 는 E5 · PR 2 가, conducting-step-4.md 는 E2 · PR 2 가 예약했다(RC14 · RC8). 지휘자 hc 활용 세션도 같은 겹침을 짚었다(RC21)."
  - name: "적용 범위의 실재 — 「hc 로 띄우는 devbrew 의 모든 skill」은 지금 epic-conductor 하나"
    rationale: "`hc run` · `hc exec` 를 실제로 부르는 지시는 spec-distill 의 지휘 문서 둘(dispatch · remote)에만 있다. quality-gates · project-init · shared 에는 없다(RC7). 따라서 「모든 skill」은 미래의 띄우는 자리까지 포함하는 약속이다. 약속을 어디에 둘지(지휘 문서인가, shared 모듈 · 지침인가)가 정할 일이 된다."
  - name: "검증 가능성 — 다른 기계 경로를 재 볼 대상이 없음"
    rationale: "다른 서버 지시서는 「서버가 붙은 환경에서 돌려 보지 않았다」고 스스로 적는다(RC3). 이 Mac 의 `hc machine ls` 는 비어 있다(seed). 「묻고 받아 오기」는 clone 이 필요하다. 그런데 `hc exec` 는 상한이 600초이고, 인증 · origin 주소 문제가 끼어들 수 있다(RC2 근처 `--timeout` 문장). 그래서 수용 기준을 실측으로 확인할 수 있는지가 빈칸이다."
  - name: "지금 배치의 이행 — 이미 있는 자리(예: 이 Mac 의 레포가 ~/Downloads 아래)를 기록으로 받아들이는가"
    rationale: "약속은 「위치를 막지 않는다」이고, 「기록에 없을 때만 묻는다」이다. 그러면 지금 레포가 있는 자리를 첫 기록으로 삼을지, workspace 뿌리 아래로 옮길 대상으로 볼지에 따라 사용자의 첫 경험이 달라진다. 이 차원은 레포 근거로 단정하지 않고 열린 질문 후보로만 낸다."
neglect_flag: true
neglected_dimensions:
  - "Claude Code 자체 정리(종료 정리 · cleanupPeriodDays 주기 청소)와의 관계"
  - "텍스트 락과 다른 일들의 경로 예약 충돌"
  - "다른 기계 경로의 검증 가능성"
  - "귀속(누가 만든 worktree 인가)과 위치(어디 있나)의 구분"
confidence: 0.6
evidence:
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: both
    claim: "Claude Code 의 기본 worktree 자리는 `<repo>/.claude/worktrees/<name>/` 이다. 하위 agent · 배경 세션 worktree 는 cleanupPeriodDays 보다 오래되면 주기 청소가 지운다. 이 청소는 끝난 세션이 남긴 잠금을 풀고, 사용자가 건 잠금은 풀지 않는다. `.claude/worktrees/` 밖에 `git worktree add` 로 만든 worktree 는 남겨 둔다. 깨끗한 하위 agent worktree 는 바로 지워질 수 있다. 위치를 바꾸려면 WorktreeCreate 훅으로 생성 자체를 대체해야 한다. 정리 길을 하나로 만들 때 이 네이티브 청소가 이미 한 주체다. 도구 기본 자리를 지키면(사용자 결정) 그 청소의 대상 안에 머문다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: alternative
    claim: "훅 입력의 `cwd` 는 worktree 를 따라가고, `${CLAUDE_PROJECT_DIR}` 는 시작한 자리에 머문다. 만든 자리를 기록할 지점으로 네이티브 훅(WorktreeCreate · WorktreeRemove)이 있다. 단, WorktreeCreate 는 생성을 「대체」하는 훅이라, 위치를 막지 않는 약속과 맞는지는 따로 판단해야 한다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://github.com/x-motemen/ghq"
    supports: alternative
    claim: "레포 뿌리를 기록하고 아는 길의 업계 선례다. ghq 는 뿌리를 git config 키 `ghq.root`(여럿 가능 · 환경 변수 GHQ_ROOT 가 우선)에 두고, 그 아래를 host/user/repo 로 배치한다. 사람이 보는 한 곳은 `ghq list`(-p 로 전체 경로) 명령이다. 「기록 꼴 · 목록인가 명령인가」의 비교 재료가 된다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-09"
    certainty: uncertain
  - url: "https://claudeissues.com/issue/73791-dx-enterworktree-nests-worktrees-inside-the-repo-claude-worktrees-causing-editor"
    supports: alternative
    claim: "EnterWorktree 가 레포 안 `.claude/worktrees/` 에 worktree 를 중첩해 편집기 · 도구 마찰이 생긴다는 사용자 보고가 있다. 기본 자리가 바뀔 수 있음을 보여 주는 신호다. 반영됐는지는 확인하지 못했다."
    touches: []
    decides: []
    source_kind: secondary
    checked_at: "2026-12-09"
    certainty: uncertain
repo_claims:
  - {id: RC1, path: "plugins/spec-distill/references/conductor-remote.md", anchor: "## 자리 — 「…다시 묻지 않고 같은 경로로 간다 — 거기에 레포가 없으면 `## 띄우기 전 확인과 멈춤` 의 확인에서 멈춘다.」", line: 10, claim: "「다시 묻지 않고 같은 경로로」 문구는 지금도 그대로다. 사용자가 말하지 않으면 이 기계의 레포 자리와 같은 경로로 간다. 홈 아래면 그 서버의 홈 기준이다(9행).", touches: [], decides: []}
  - {id: RC2, path: "plugins/spec-distill/references/conductor-remote.md", anchor: "## 띄우기 전 확인과 멈춤 2. — 「레포를 받아 오지 않고, 이 기계에서 대신 띄우지도 않는다 — 어느 쪽으로 갈지는 사용자가 정한다.」", line: 20, claim: "「레포가 없으면 멈춤」도 지금 그대로다. `git rev-parse --show-toplevel` 이 실패하면 띄우지 않고 사용자에게 알린다. clone 은 하지 않는다. 같은 절 17행은 이 멈춤이 「스스로 풀 길을 먼저 찾고」보다 앞선다고 적는다.", touches: [], decides: []}
  - {id: RC3, path: "plugins/spec-distill/references/conductor-remote.md", anchor: "「이 파일은 서버가 붙은 환경에서 돌려 보지 않았다」", line: 3, claim: "다른 서버 지시서는 스스로 실측된 적이 없다고 적는다. 테스트가 이 셋째 줄을 그대로 고정한다(test_conductor_dispatch_reference.sh 170행).", touches: [], decides: []}
  - {id: RC4, path: "plugins/spec-distill/tests/test_conductor_dispatch_reference.sh", anchor: "for lit in … '다시 묻지 않고 같은 경로로 간다' … '레포를 받아 오지 않고, 이 기계에서 대신 띄우지도 않는다'", line: 174, claim: "바뀔 두 문구는 모두 「한 번 나온다」(grep -cF == 1)는 단언이 고정한다. 함께 고정된 문구로는 「없거나 명령이 실패하면 띄우지 않고 사용자에게 알린다」 · 「리더가 경로를 따로 정하지 않는다」 · 「그 서버의 홈 기준으로 같은 경로」(174–177행)가 있다. 242행의 주석은 「자리는 묻지 않는다」를 결정으로 적는다. 약속을 바꾸면 이 락들을 함께 고치고 짝 락도 새로 둬야 한다.", touches: [], decides: []}
  - {id: RC5, path: "plugins/spec-distill/references/conductor-dispatch.md", anchor: "**어디서 일할지는 띄울 때 정한다.** — 「`--cwd` 로 그 에픽 브랜치가 서 있는 worktree 의 절대경로를 준다.」", line: 100, claim: "이 기계에서 hc 세션의 작업 자리(cwd)는 에픽 worktree 의 절대경로로 정해진다. 사용자에게 묻는 단계는 없다. 띄우는 명령의 꼴은 91–92행 `hc run --bg --json … --cwd <에픽 worktree 절대경로>` 이다. 띄운 뒤에는 그 `--cwd` 값을 기계 상태 표의 worktree 칸에 적는다(102행).", touches: [], decides: []}
  - {id: RC6, path: "plugins/spec-distill/scripts/conductor_ledger.py", anchor: "def c_worktree_path", line: 2105, claim: "지휘자가 만드는 worktree 의 경로는 본 checkout(`git worktree list` 첫 줄) / `repo_defaults.WORKTREE_HOME`(`.claude/worktrees/`) / <이름> 으로 고정된다. 지휘자 경로에서는 중첩이 생기지 않는다. 중첩은 worktree 안에서 하니스(EnterWorktree · 격리 agent) · qg 가 만들 때 생긴다.", touches: [], decides: []}
  - {id: RC7, path: "plugins/spec-distill/references/conductor-dispatch.md", anchor: "hc run --bg --json --name <이름>", line: 91, claim: "레포 전체(plugins · shared, tests 제외)에서 `hc run` · `hc exec` 를 부르는 지시는 conductor-dispatch.md 와 conductor-remote.md 에만 있다. hc 를 쓰는 skill 은 epic-conductor 하나다. quality-gates 의 differential-test.md 에 나오는 `hc=` 는 셸 변수로 보이지만 확인하지 않았다.", touches: [], decides: []}
  - {id: RC8, path: "docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md", anchor: "### §4 PR 나누기와 판 올림 — 「PR 2 (#393) — PR 1 머지 **뒤에** 착수하고 `origin/main` 에서 새 브랜치를 딴다.」", line: 170, claim: "(정리 수리 작업 트리 기준 경로) #392 는 PR 1 이고 브랜치 fix/tmp-cleanup-leaks 다. #393 은 PR 2 로, 새 브랜치에서 한다. G5(머지 뒤 에픽 몫 정리) · G6(돌아온 agent worktree 치우기) · 중첩 정리는 PR 2 몫이다. 이 둘이 바꿀 파일에는 conductor_ledger.py · conductor-dispatch.md · conducting-step-4.md · conducting-step-6.md 가 있다(205–209행). seed 의 「그 브랜치가 G5 · G6 을 한다」는 부정확하다.", touches: [], decides: []}
  - {id: RC9, path: "docs/superpowers/plans/2026-12-09-tmp-cleanup-pr2-conductor.md", anchor: "**착수 조건:** PR 1(#392) 이 머지된 뒤 `origin/main` 에서 새 브랜치(`fix/conductor-cleanup-timing`)를 딴다.", line: 5, claim: "(정리 수리 작업 트리 기준) PR 2 는 계획만 있고 착수 전이다. tmp-cleanup 작업 트리의 HEAD 기록에서 마지막 커밋들은 PR 1 의 고침 · 판 올림 · origin/main 합침 · trap 순서 고침뿐이다. PR 2 커밋은 없다. 이 일의 커밋 base 인 main(fb5ee17a4)에는 #392 · #393 고침이 아직 없다.", touches: [], decides: []}
  - {id: RC10, path: "docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md", anchor: "§2.3 — 「**중첩.** 지울 worktree 아래에 등록된 다른 worktree(qg 의 `qg-base-*` 등)가 있으면 그것들도 같은 규칙으로 먼저 지운다. 하나라도 지울 수 없으면 바깥도 지우지 않는다.」", line: 150, claim: "seed 의 「거둘 때 중첩까지 따라간다」는 PR 2 가 ledger cleanup 의 worktree 갈래에 넣을 예정인 중첩 정리와 같은 일이다. PR 2 계획 Task 3 은 중첩을 깊은 것부터 모으고, 먼저 다 본 뒤에야 지운다. 이 일이 따로 만들면 정리 길이 둘이 된다.", touches: [], decides: []}
  - {id: RC11, path: "docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md", anchor: "§2.3 — 「`git worktree list` 를 훑어 `agent-*` 를 짚어 내는 길은 쓰지 않는다 — 다른 세션의 agent 와 가를 수 없다.」", line: 140, claim: "정리 수리 쪽은 자리(어디)가 아니라 귀속(누가 만들었나)을 몰라서 훑기를 포기했다. 경로 출처는 Agent 결과에 실린 worktree 경로뿐이다. hc 세션 · 다른 세션이 만든 worktree 는 이 길로 잡히지 않는다. 이 일의 기록이 메울 빈칸이 위치보다 귀속일 수 있다는 근거다.", touches: [], decides: []}
  - {id: RC12, path: "docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md", anchor: "## 미룸 — 「worktree 자리 통일 · 중첩 금지 · 읽기 화면에 보이기 — 이번 정리로 다시 쌓이면 새 이슈로.」", line: 229, claim: "Non-goals(46–48행)는 자리 한 곳으로 모으기 · 중첩 금지 · roadmap-status 에 보이기 · 이미 쌓인 것 지우기를 뺀다. 미룸(228행)은 이미 쌓인 것을 머지 뒤 수 · 크기를 보이고 확인받아 지우는 것으로 정한다. 결정 기록(240행)은 「worktree 자리 통일은 하지 않는다」가 사용자 결정이라고 적는다. 측정 표(28행)의 worktree 는 145개이고, 그중 agent-* 가 107, 잠긴 것이 24, 중첩이 6 이다.", touches: [], decides: []}
  - {id: RC13, path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md", anchor: "### E1 — 큰 그림과 현황 화면(칸반) · 산출물", line: 12, claim: "artifact-dashboard 로드맵에서 화면(대시보드 · 칸반)은 E1 의 몫이다. E1 의 경로 예약은 roadmap_status.py · control_plane.py 다(20행). E2 는 「herdr 필수화와 설치 안내」다(22행). 사용자가 말한 「E2의 대시보드」 속 화면은 E1 몫으로 읽는 것이 레포와 맞는다.", touches: [], decides: []}
  - {id: RC14, path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md", anchor: "### E2 경로 예약 · ### E5 경로 예약", line: 30, claim: "E2 는 dependencies.md · conductor-dispatch.md · conducting-step-4.md · epic-conductor SKILL.md · README.md 등을 예약한다. E5(모델 · 추론 강도 표시, 60행)도 conductor-dispatch.md · conductor_ledger.py 를 예약한다. 이 일과 PR 2 까지 넷이 같은 파일을 노린다. conductor-remote.md 는 어느 에픽도 예약하지 않았다.", touches: [], decides: []}
  - {id: RC15, path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E2.md", anchor: "## 1. 이 에픽의 Goal · Non-goal — 「범위: 한다 … / 안 한다 리뷰어를 세션으로 옮길지 정하기(E4), 화면 만들기」", line: 22, claim: "E2 는 화면 만들기를 명시적으로 범위 밖에 둔다. E2 가 이 일에 넘기는 것은 「herdr 가 늘 있다는 전제」 · 「걷어 낸 대체 경로 목록」이다(347행 인터페이스). E1 은 「에픽 단계를 보이는 현황 화면과 산출물 보기」를 한다(E1.md 22행).", touches: [], decides: []}
  - {id: RC16, path: "docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md", anchor: "**관련 열린 이슈.** … #392(codex 리뷰어가 임시 폴더를 남김)", line: 108, claim: "이 작업 트리(main 기준)에서 #392 를 언급하는 레포 문서는 qg-rethink 의 기록 둘뿐이다. #393 은 이 일의 intent 파일 밖에서는 언급되지 않는다. 두 이슈의 정의는 정리 수리 작업 트리의 설계문서 10 · 16–17행에만 있다(#392 = 레포 스크립트 · 테스트 누수, #393 = 지휘 누수). 그 설계는 새 이슈를 올렸다고 적지 않는다(「다시 쌓이면 새 이슈로」라는 조건부뿐). 사용자가 말한 「올린 이슈」가 #392 · #393 인지는 레포만으로 확정할 수 없다. GitHub 이슈 목록 확인이 필요하다.", touches: [], decides: []}
  - {id: RC17, path: "plugins/spec-distill/references/conductor-remote.md", anchor: "## 자리 — 「그 서버에 한 번 띄운 뒤에는 그 서버의 자원 줄(경로 칸 `<서버>:<경로>` — `## 적기와 거두기`)이 그 기록이다.」", line: 10, claim: "다른 서버의 자리 기록은 이미 있다. 로드맵 기계 상태의 `## 자원` 줄이고, 그 worktree 경로에서 꼬리를 떼어 레포 자리를 얻는다. 다만 로드맵마다 따로 있다. 그 로드맵의 자원 줄이 지워지면 기억도 사라진다. 기계 단위 · 레포를 넘는 기록은 없다.", touches: [], decides: []}
  - {id: RC18, path: "shared/settings/repo_defaults.py", anchor: "WORKTREE_HOME = \".claude/worktrees/\"", line: 27, claim: "레포는 worktree 홈을 하니스(EnterWorktree)의 외부 도구 기본값으로 상수화했다. 상태 루트는 worktree 와 상관없이 `<main_repo>/.claude/spec-distill` 이다(plugins/spec-distill/scripts/state_path.py 4행). 둘 다 「도구가 정한 자리(.claude)」라는 사용자 결정과 이미 맞는다.", touches: [], decides: []}
  - {id: RC19, path: "docs/superpowers/intent/2026-12-09-conductor-hc-leverage-brief-context.state.md", anchor: "overlap_with_parallel_work rationale — 「hc-workspace-convention 이 conductor-remote.md 의 두 규칙 … 을 바꾸기로 했다」", line: 80, claim: "(지휘자 hc 활용 작업 트리 기준) 그쪽도 이 일이 conductor-remote 의 두 규칙을 바꾼다고 보고, E2 의 conductor-dispatch 예약과 겹친다고 적었다. 나눔(기계 고르기는 그쪽, 작업 자리 약속은 이쪽)은 56행에 (사용자 확인)으로 실려 있다.", touches: [], decides: []}
```

(보고 원문 — 요지 아님)
«다시 검증할 것» 항목별 결과: 1. 정리 수리 브랜치의 지금 모습 — seed 의 전제는 부분적으로 틀렸다. fix/tmp-cleanup-leaks 는 PR 1(#392)만 맡고, 거의 끝난 상태다. G5 · G6 · 중첩 정리는 PR 2(#393)의 몫이다. PR 1 이 머지된 뒤 새 브랜치 fix/conductor-cleanup-timing 에서 시작하며, 아직 착수 전이다. PR 2 의 중첩 정리는 seed 의 「거둘 때 중첩까지 따라간다」와 같은 일이다. 2. 화면(대시보드)은 E1 의 몫이다. E2 는 「화면 만들기」를 범위 밖에 둔다. 다만 같은 파일을 예약한 일이 넷이다. E2 · E5 · PR 2, 그리고 이 일이다(RC14). 3. 두 문구 모두 지금도 그대로다. 둘 다 테스트가 「정확히 한 번 나온다」로 고정한다. 4. hc 를 쓰는 skill 은 epic-conductor 하나다. 이 기계에서는 에픽 worktree 의 절대경로를 cwd 로 쓴다. 다른 서버에서는 「같은 경로」를 쓴다. 어느 쪽에도 사용자에게 묻는 단계는 없다. 5. 이 레포의 main 쪽에는 #392 가 qg-rethink 기록에만 나온다. #393 은 이 일의 intent 파일 밖에서는 나오지 않는다. 사용자가 말한 「올린 이슈」가 무엇인지는 GitHub 이슈 목록을 봐야 확정된다.
짚어 둘 것: 빈칸은 위치보다 귀속일 수 있다(RC11 · RC12 · RC17). Claude Code 자체 주기 청소가 이미 한 정리 주체다(웹 근거 1). neglect_flag 를 켠 이유 — seed 가 「자리 · 기록」 축에 몰려 있다.

## R1

### 지금 이해
seed 의 「다시 검증할 것」 을 레포로 확인했다(경로 a). 정리 수리는 둘로 갈린다 — 브랜치 fix/tmp-cleanup-leaks 는 PR 1(#392, 임시 폴더 · 캐시)만이고, 에픽 머지 때 일꾼 자원 정리 · 돌아온 agent worktree 치우기 · 중첩 정리는 착수 전인 PR 2(#393) 몫이다. 정리 수리가 이미 쌓인 worktree 를 훑지 못한 이유는 자리가 아니라 「누가 만들었는지」를 가를 수 없어서다. 화면은 artifact-dashboard 의 E1 몫이다. Claude Code 자체도 오래된 하위 agent worktree 를 주기적으로 지운다(외부 근거).
조사 호출 1/60 · 이 라운드 본체 직접 0
- 확인 RC1 — 확인 — plugins/spec-distill/references/conductor-remote.md### 자리 — 주장과 일치(10행)
- 확인 RC2 — 확인 — plugins/spec-distill/references/conductor-remote.md### 띄우기 전 확인과 멈춤 — 주장과 일치(20행)
- 확인 RC3 — 확인 — plugins/spec-distill/references/conductor-remote.md#셋째 줄 — 주장과 일치(3행)
- 확인 RC4 — 확인 — plugins/spec-distill/tests/test_conductor_dispatch_reference.sh#for lit in — 두 문구 모두 174 · 177행 리터럴 목록에 있다
- 확인 RC5 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#어디서 일할지는 띄울 때 정한다 — 주장과 일치(100행)
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_worktree_path — 본 checkout / WORKTREE_HOME / 이름 을 낸다
- 확인 RC7 — 반증 — plugins/spec-distill/references/conductor-dispatch.md#hc run — 부르는 문서는 conducting-resume.md 까지 셋이고 주장은 둘이었다(셋 다 epic-conductor 문서라 「hc 를 쓰는 skill 은 하나」는 맞다)
- 확인 RC8 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#§4 PR 나누기 — 주장과 일치(170행)
- 확인 RC9 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/plans/2026-12-09-tmp-cleanup-pr2-conductor.md#착수 조건 — 주장과 일치(5행)
- 확인 RC10 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#중첩 — 주장과 일치(150행)
- 확인 RC11 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md#경로의 출처 — 주장과 일치(140행)
- 확인 RC12 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md### 미룸 — 주장과 일치(229행)
- 확인 RC13 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#### E1 — 주장과 일치(12행)
- 확인 RC14 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#경로 예약 — 30행 E2 · 60행 E5 가 conductor-dispatch.md 를, E5 가 conductor_ledger.py 를 예약
- 확인 RC15 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E2.md### 1. — 주장과 일치(22행)
- 확인 RC16 — 확인 — docs/superpowers/intent/2026-12-07-qg-rethink-intent.audit.md#관련 열린 이슈 — 주장과 일치(108행)
- 확인 RC17 — 확인 — plugins/spec-distill/references/conductor-remote.md### 자리 — 주장과 일치(10행)
- 확인 RC18 — 확인 — shared/settings/repo_defaults.py#WORKTREE_HOME — 주장과 일치(27행)
- 확인 RC19 — 확인 — (conductor-hc-leverage 작업 트리) docs/superpowers/intent/2026-12-09-conductor-hc-leverage-brief-context.state.md#overlap_with_parallel_work — 주장과 일치(20행에도 같은 이름)

### 다음 결정
OQ1: 기록이 메울 빈칸 — 자리만인가, 만든 주체도인가 · 추천: 자리와 만든 주체
OQ2: 지금 자리(~/Downloads/devbrew)를 첫 기록으로 받는가 · 추천: 없음 — 옮김 여부는 사용자의 작업 환경 선호
OQ3: 중첩 거두기를 #393 과 어떻게 나누는가 · 추천: #393 이 거두고 여기는 기록
OQ4: 바깥 근거 둘 처분 · 추천: 없음 — 외부 근거 처분은 사용자 몫

### 질문
(경로 b) 자리 기록에 무엇을 담을까요? 정리 수리가 쌓인 워크트리를 못 거둔 이유는 자리가 아니라 「누가 만들었나」를 몰랐기 때문입니다.
「자리와 만든 주체」 — 어디 있는지에 더해 어느 세션 · 에픽 · 일 때문에 생겼는지도 남긴다
「자리만」 — 기계별 workspace 뿌리와 레포 자리만 적는다
(경로 b) 이 Mac 에서 레포는 지금 ~/Downloads/devbrew 에 있습니다. 약속을 처음 적용할 때 이 자리를 어떻게 볼까요?
「그대로 첫 기록」 — 부모(~/Downloads)를 workspace 뿌리로 적는다
「기록에 없으니 묻기」 — 처음 띄울 때 묻는다
「새 뿌리를 권함」 — ~/workspace 같은 기본 뿌리를 권하고 옮길지 묻는다
(경로 b) 워크트리 안의 워크트리까지 거두는 일을 착수 전인 #393 과 어떻게 나눌까요?
「#393 이 거두고 여기는 기록」 — 거두는 동작은 #393, 이 일은 기록
「#393 뒤에 이어받기」 — #393 머지 뒤 넓혀 쓴다
「#393 과 합치기」 — 한 PR 로 합친다
(경로 a 처분) 바깥 근거 둘을 설계에 어떻게 받을까요?
「둘 다 취함」 · 「Claude Code 청소만」 · 「참고만」

### 답
→ S2 · S3 · S4 · S5

## R2

### 지금 이해
R1 답 「부모 아래 workspace라는 폴더 만들고 거기를 뿌리로 잡자」(S3)를 ~/Downloads/workspace 로 읽고, 지금 레포를 어떻게 할지 되물었다(되묻기 — 답이 레포 옮김 여부를 정하지 않음). 맹점 조사(필수 첫 호출)를 함께 띄웠다.
조사 호출 2/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ2: 지금 자리(~/Downloads/devbrew)를 어떻게 하는가 · 추천: 없음 — 사용자의 작업 환경 선호

### 질문
(경로 b · 되묻기) 「부모 아래 workspace 폴더를 뿌리로」를 ~/Downloads/workspace 를 이 Mac 의 뿌리로 잡는다는 뜻으로 읽었습니다. 지금 ~/Downloads/devbrew 에 있는 레포는 어떻게 할까요?
「뿌리만 잡고 그대로」 — 새로 받는 레포만 뿌리 아래, devbrew 는 지금 자리를 기록
「devbrew 도 옮긴다」 — 옮기고 git worktree repair
「옮김은 나중에 따로」 — 이 일은 기록과 약속만

### 답
→ S6

### 조사 2 — blind-spot-prober · R2 · 묶음 2

```yaml
hidden_assumptions:
  - assumption: "레포를 옮겨 「부모 아래 workspace」 뿌리로 두는 일은 경로를 하나 바꾸는 것일 뿐이고, 그 경로에 묶인 다른 기억은 함께 따라온다"
    why_risky: "Claude Code 는 대화 기록과 자동 메모리를 레포의 절대경로를 인코딩한 폴더(~/.claude/projects/-Users-...-Downloads-devbrew/)에 저장한다. 레포를 옮기면 이 레포에 쌓인 메모리 약 120줄과 세션 기록이 새 경로에서 조용히 보이지 않게 된다. 오류는 나지 않는다. 공식 수리는 없다(이슈가 'not planned' 로 닫혔다). OQ2 의 「레포를 옮기는가」에 숨은 비용이다."
    evidence:
      - url: "https://claudeissues.com/issue/69752-project-memory-chat-history-are-keyed-by-absolute-path-moving-a-project-dir-sile"
        supports: current
        claim: "프로젝트 메모리와 대화 기록은 절대경로를 키로 삼는다. 프로젝트 폴더를 옮기면 둘 다 조용히 고아가 된다."
        touches: []
        decides: [OQ2]
        source_kind: secondary
        checked_at: 2026-12-09
        certainty: confirmed
      - url: "https://github.com/anthropics/claude-code/issues/41344"
        supports: current
        claim: "폴더를 옮기면 그 프로젝트의 세션이 모두 깨진다. 공식 이전 기능은 없고 제3자 도구(claude-repath · mvcp · ccmv)만 있다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: 2026-12-09
        certainty: confirmed
  - assumption: "「부모 아래 workspace」는 뜻이 하나다"
    why_risky: "이 레포의 부모는 ~/Downloads 이므로 글자 그대로 읽으면 ~/Downloads/workspace 가 된다. 그 자리는 여전히 macOS TCC 가 지키는 Downloads 안이다. 이 레포는 이미 Downloads 접근 권한 회수 때문에 worktree 에서 EPERM 이 나고 테스트가 대량으로 실패한 일을 겪었다(메모리 reference_downloads_tcc_revocation). ~/workspace 로 읽으면 이 위험에서 벗어나지만 메모리 고아화 비용을 진다. 두 해석이 얻고 잃는 것이 다르므로 OQ2 를 되물을 때 이 갈림을 드러내야 한다."
    evidence:
      - url: "https://eclecticlight.co/2025/11/08/explainer-permissions-privacy-and-tcc/"
        supports: both
        claim: "TCC 는 ~/Desktop · ~/Documents · ~/Downloads 를 보호 폴더로 지킨다. 앱마다 승인이 따로 필요하고, 막히면 일반 권한과 무관하게 EPERM 이 난다."
        touches: []
        decides: [OQ2]
        source_kind: secondary
        checked_at: 2026-12-09
        certainty: confirmed
  - assumption: "worktree 145개가 레포 안(.claude/worktrees)에 있어도 레포를 옮기면 git 연결이 저절로 유지되거나 쉽게 고쳐진다"
    why_risky: "레포와 linked worktree 를 함께 옮기면 연결이 양쪽에서 끊긴다(git 메일링 리스트의 'severed in both directions'). git worktree repair 는 경로를 하나하나 넘겨야 고칠 수 있다. 잠긴 worktree 24개와 중첩 worktree 6개는 더 다루기 어렵다. Claude Code 도 옮긴 뒤 같은 이름의 worktree 를 'belongs to a different repository' 나 'is a leftover worktree' 로 거부한다고 문서에 적었다. 지금 도는 세션(사용자가 「이슈를 잡아 돌고 있는 세션도 있다」고 했다)은 작업 폴더를 잃는다."
    evidence:
      - url: "https://lore.kernel.org/git/xmqqlfi0qaru.fsf@gitster.c.googlers.com/T/"
        supports: current
        claim: "레포와 worktree 를 둘 다 옮기면 양방향 연결이 끊긴다. repair 는 최소 한쪽 연결이 살아 있거나 경로를 명시할 때만 고친다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: 2026-12-09
        certainty: uncertain
      - url: "https://code.claude.com/docs/en/worktrees"
        supports: current
        claim: "'belongs to a different repository' · 'is a leftover worktree' 오류는 프로젝트를 복사하거나 옮긴 뒤에 날 수 있다. 옮긴 뒤 같은 이름을 다시 쓰면 'is already checked out' 으로 실패할 수 있다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: 2026-12-09
        certainty: confirmed
  - assumption: "devbrew skill 이 worktree 를 만들 때 기록을 남기면 「위치를 잊는 쪽」이 고쳐진다"
    why_risky: "쌓인 worktree 145개 중 agent-* 107개(74%)는 skill 이 아니라 Claude Code 가 하위 agent 격리용으로 만든다. skill 에게는 그것을 만드는 순간에 끼어들 자리가 없다. 끼어들 길은 WorktreeCreate 훅뿐인데, 이 훅은 git 생성 로직을 통째로 대체한다(관찰만 하는 훅이 아니다). 그래서 기록은 hc 에픽 worktree 같은 소수만 덮고, 문제의 다수는 여전히 「누가 만들었는지 모름」으로 남는다."
    evidence:
      - url: "https://code.claude.com/docs/en/worktrees"
        supports: current
        claim: "WorktreeCreate 훅은 기본 git worktree 로직을 '완전히 대체'한다. 하위 agent worktree 는 isolation: worktree 로 Claude Code 가 직접 만든다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-09
        certainty: confirmed
  - assumption: "ghq.root(git config) 를 workspace 뿌리 기록 자리로 빌려 쓰면 표준을 따르는 것이다"
    why_risky: "ghq.root 는 여러 값을 가질 수 있고 마지막 값이 주가 된다. GHQ_ROOT 환경변수는 모든 설정을 덮는다. ghq 의 표준 배치는 <root>/github.com/<owner>/<repo> 인데, 사용자가 말한 「workspace/devbrew」와 다르다. 기계에 이미 ghq 를 쓰는 사람이 있으면 키가 충돌하거나 해석이 어긋난다. 또 ghq 문서는 ghq list 가 worktree 를 보고하는지 말하지 않는다. 그래서 「ghq list 로 안다」는 레포 목록까지만 보장한다."
    evidence:
      - url: "https://github.com/x-motemen/ghq"
        supports: both
        claim: "ghq.root 는 여러 개가 가능하고 마지막이 주다. GHQ_ROOT 가 있으면 그것이 유일한 뿌리다. 기본값은 ~/ghq, 배치는 host/owner/repo 다. list 는 '로컬에 clone 한 레포를 나열'한다고만 적었다."
        touches: []
        decides: [OQ2]
        source_kind: primary
        checked_at: 2026-12-09
        certainty: confirmed
failure_modes:
  - mode: "기록과 실제가 어긋난다. 기록에는 있는데 폴더가 없거나, 폴더는 있는데 기록에 없다"
    trigger: "Claude Code 주기 청소가 .claude/worktrees 아래의 깨끗하고 push 된 worktree 를 지운다. 사용자 이슈에 따르면 git worktree add 로 만든 worktree 도 .claude/worktrees 아래에 있으면 지워졌다. hc 에픽 worktree 가 바로 그 자리에 있다. 반대로 문서가 보호한다고 적은 것은 '.claude/worktrees 밖에서 git worktree add 로 만든 것'과 사용자가 사유를 달아 잠근 것뿐이다. 그래서 #393 이 기록을 진실로 읽으면 없는 경로를 거두거나 남은 것을 놓친다."
    evidence:
      - url: "https://code.claude.com/docs/en/worktrees"
        supports: current
        claim: "청소는 하위 agent · 백그라운드 세션 worktree 를 cleanupPeriodDays 뒤에 지운다. 남기는 경우로 '.claude/worktrees 밖에서 git worktree add 로 만든 것'을 든다. 사용자가 건 lock 은 풀지 않는다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-09
        certainty: confirmed
      - url: "https://claudeissues.com/issue/89199-bug-retention-sweep-deletes-user-created-git-worktree-add-worktrees-under-claude"
        supports: current
        claim: "보존 청소가 .claude/worktrees 아래에 사용자가 git worktree add 로 만든 worktree 까지 지웠다는 보고다. 우회책은 사유를 단 lock 이다. 미확인 사용자 보고이고, 페이지는 이번에 열리지 않아 검색 요약으로만 확인했다."
        touches: []
        decides: []
        source_kind: secondary
        checked_at: 2026-12-09
        certainty: uncertain
      - url: "https://claudeissues.com/issue/74719-native-worktree-gc-worktree-cleanupperioddays-deletes-dirty-and-unpushed-agent-w"
        supports: current
        claim: "문서와 달리 GC 가 더럽거나 push 안 된 agent-* worktree 도 지웠다는 보고(2026-07)다. 청소 주체의 실제 동작이 문서와 다를 수 있다."
        touches: []
        decides: []
        source_kind: secondary
        checked_at: 2026-12-09
        certainty: uncertain
  - mode: "「묻지 않고 같은 경로」를 「없으면 묻고 기록」으로 바꾸는 순간 기존 락이 RED 가 된다. 반대로 문구만 지켜 락을 통과시키면 새 약속이 공허해진다"
    trigger: "conductor-remote.md 를 사용자가 고른 동작(기록이 없을 때만 묻기 · 레포가 없으면 받아 올지 묻기)으로 고친다. test_conductor_dispatch_reference.sh 가 옛 문구 둘을 글자 그대로 고정하고 있다."
    evidence:
      - url: "https://code.claude.com/docs/en/worktrees"
        supports: both
        claim: "(간접) 공식 기본은 '레포 루트의 .claude/worktrees' 하나뿐이다. 다른 기계의 자리를 아는 길은 도구에 없으므로 묻기와 기록은 devbrew 가 직접 져야 한다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-09
        certainty: uncertain
  - mode: "다른 기계의 레포 자리가 「이 기계의 경로와 같은 경로」로 유도되어 없는 자리를 가리킨다"
    trigger: "이 Mac 의 첫 기록을 ~/Downloads/devbrew 로 받는다(OQ2 의 현상 유지 쪽). 그러면 conductor-remote.md 의 홈 기준 유도가 Linux 서버에서도 ~/Downloads/devbrew 를 기대한다. 서버에는 보통 Downloads 폴더가 없다. 「같은 경로」 유도 규칙이 남아 있는 한 이 기계의 자리 선택이 원격 기본값으로 번진다."
    evidence:
      - url: "https://eclecticlight.co/2025/11/08/explainer-permissions-privacy-and-tcc/"
        supports: alternative
        claim: "Downloads 는 macOS 데스크톱 고유의 보호 폴더다. 서버 환경에 같은 의미의 자리가 있다는 전제가 약하다."
        touches: []
        decides: [OQ2]
        source_kind: secondary
        checked_at: 2026-12-09
        certainty: uncertain
  - mode: "여러 세션이 한 기록을 동시에 고쳐 기록이 사라진다"
    trigger: "hc 담당자 세션 여럿과 지휘자가 같은 기계에서 같은 기록 파일(또는 git config 키)에 자리를 덧붙인다. 읽고-고치고-쓰는 방식이면 나중에 쓴 쪽이 앞의 줄을 덮는다. 이 레포는 동시 세션이 파일을 옮긴 일과 멱등 키 소실을 이미 겪었다."
    evidence:
      - url: "https://code.claude.com/docs/en/worktrees"
        supports: current
        claim: "worktree 들은 같은 .git 디렉토리를 공유한다. 레포 안 공유 자리(.git · main checkout 의 .claude/settings.local.json)에 쓰는 일은 모든 worktree 세션이 같은 파일을 만진다는 뜻이다."
        touches: []
        decides: []
        source_kind: primary
        checked_at: 2026-12-09
        certainty: confirmed
confidence: 0.7
repo_claims:
  - {id: RC1, path: "plugins/spec-distill/references/conductor-remote.md", anchor: "그 서버의 자원 줄이 없고 사용자가 이 대화에서 자리를 말하지 않았으면 다시 묻지 않고 같은 경로로 간다", line: 10, claim: "지금 원격 규칙은 기록이 없으면 묻지 않고 같은 경로로 간다. 사용자가 고른 「기록에 없을 때만 묻고 기록한다」와 정면으로 반대다. 같은 파일 9행은 이 기계의 레포가 홈 아래면 서버도 홈 기준 같은 경로로 유도하므로, 이 Mac 의 자리 선택(OQ2)이 원격 기본값으로 번진다.", touches: [], decides: [OQ2]}
  - {id: RC2, path: "plugins/spec-distill/references/conductor-remote.md", anchor: "레포를 받아 오지 않고, 이 기계에서 대신 띄우지도 않는다", line: 20, claim: "지금은 서버에 레포가 없으면 받아 오지 않는다. 사용자가 고른 「한 번 묻고 승낙하면 받아 온다」와 반대다.", touches: [], decides: []}
  - {id: RC3, path: "plugins/spec-distill/tests/test_conductor_dispatch_reference.sh", anchor: "for lit in '레포 자리만 그 서버의 것으로 바꾼 경로' '그 서버의 홈 기준으로 같은 경로' '다시 묻지 않고 같은 경로로 간다'", line: 174, claim: "AC11 락이 「다시 묻지 않고 같은 경로로 간다」와 「레포를 받아 오지 않고, 이 기계에서 대신 띄우지도 않는다」(177행)를 글자 그대로 고정한다. 사용자가 고른 동작으로 바꾸면 이 락을 의도적으로 바꿔야 하고, 바꾸지 않으면 새 약속은 문서 밖에서만 존재하게 된다.", touches: [], decides: []}
  - {id: RC4, path: "plugins/spec-distill/references/conductor-dispatch.md", anchor: "**띄운 뒤 적기.** 지금과 같은 표(기계 상태의 `## 살아 있는 agent` · `## 작업`)에 같은 칸으로 적는다 — 이름은 hc 이름, worktree 는 `--cwd` 의 값이다.", line: 102, claim: "기계 상태 표는 worktree 를 --cwd 의 절대경로로 적는다(100행: --cwd 는 에픽 worktree 절대경로). 레포를 옮기면 지금 도는 로드맵의 기록된 경로가 모두 낡는다. 새 기록도 절대경로로 적으면 다음 이사에서 같은 일이 되풀이된다.", touches: [], decides: [OQ2]}
```

(보고 원문 — 요약 절) 맥락 쌓기에서 놓친 것 중 가장 큰 것은 OQ2 에 붙은 숨은 비용입니다. 1. 레포를 옮기는 비용 — 메모리와 세션 기록이 경로 키 때문에 조용히 고아가 되고, 레포 안 worktree 145개(잠김 24 · 중첩 6)의 git 연결이 양쪽에서 끊깁니다. 2. 「부모 아래」의 두 해석 — ~/Downloads/workspace 는 TCC 위험을 그대로 안고, ~/workspace 는 1번 비용을 집니다. 3. 기록이 덮지 못하는 다수 — 쌓인 worktree 의 74%(agent-*)는 Claude Code 가 만듭니다. 4. 주기 청소가 기록과 실제를 계속 어긋나게 만듭니다. 5. 원격 지시서의 옛 문구 두 개를 락이 글자 그대로 고정합니다. 근거의 한계 — 정리 수리 설계문서는 이 worktree 와 main checkout 어디에도 없어 다시 읽지 못했고, claudeissues.com 페이지는 검색 요약으로만 확인했습니다(89199 · 74719 uncertain).

## R3

### 지금 이해
S6 은 「~/Downloads/workspace 에 새로 clone 해 새 devbrew 일은 거기서, 도는 세션은 끝나면 옮긴다」이고 「메모리나 다른 것 옮길 게 있나」를 물었다(경로 a 로 답함). 맹점 조사는 레포를 새 자리로 받을 때의 숨은 비용과 기록이 덮지 못하는 범위를 짚었다.
조사 호출 2/60 · 이 라운드 본체 직접 1
사실로 보고 직접 답한 질문 1개 — 새 clone 으로 가면 옮길 것이 있나 · 있다: 자동 메모리 157개 파일이 ~/.claude/projects/-Users-jeonghokim-Downloads-devbrew/memory 에 경로 키로 있어 새 자리(-…-Downloads-workspace-devbrew)에서는 안 보인다(worktree 세션들도 본 checkout 키의 메모리를 쓴다 — worktree 키 폴더 45개 중 memory 가진 것 0) · git 이 무시하는 상태 폴더(.claude/spec-distill · .claude/quality-gates · .claude/project-manager · .superpowers · .venv)는 clone 에 안 따라온다 · ~/.claude/sdd-mirror 는 레포 밖이라 그대로 · ~/Downloads/workspace 는 아직 없다
- 확인 RC20 — 확인 — plugins/spec-distill/references/conductor-remote.md#그 서버의 자원 줄이 없고 — 주장과 일치(10행, 9행의 홈 기준 같은 경로 유도도 있음)
- 확인 RC21 — 확인 — plugins/spec-distill/references/conductor-remote.md#레포를 받아 오지 않고 — 주장과 일치(20행)
- 확인 RC22 — 확인 — plugins/spec-distill/tests/test_conductor_dispatch_reference.sh#for lit in — 주장과 일치(174 · 177행)
- 확인 RC23 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#띄운 뒤 적기 — 주장과 일치(102행)

### 다음 결정
OQ6: 맹점 조사 처분 · 추천: 모두 받아 설계에서 다룸
OQ5: 새 자리로 옮길 것을 이 일이 맡는가 · 추천: 이 일에 이행 절차로
OQ2(이어서): 뿌리 자리 ~/Downloads/workspace 인가 ~/workspace 인가 · 추천: 없음 — TCC 위험과 지금 자리 가까움의 저울질은 사용자 몫

### 질문
(경로 a 처분) 새 뿌리를 ~/Downloads/workspace 로 둘까요? ~/Downloads 는 TCC 보호 폴더라 권한 회수 이력이 있다.
「~/Downloads/workspace」 — 말한 대로 · 권한 회수 때 같이 막힘
「~/workspace」 — 보호 폴더 밖 · 서버 홈 기준과도 맞음 · 지금 자리에서 멀어짐
(경로 b) 새 자리에 clone 하면 메모리(157개)와 무시된 상태 폴더가 따라오지 않는다 — 어떻게?
「이 일에 이행 절차로」 — 목록과 절차를 산출물에, 세션 끝난 뒤 확인받고 옮김
「지금 손으로」 — 이 일과 떼어 사용자가 직접
(경로 a 처분) 맹점 조사의 나머지 위험(기록 밖 agent worktree · 청소와 어긋남 · 동시 쓰기 · 문구 락)을 받을까요?
「모두 받아 설계에서 다룸」 · 「①만 버림」

### 답
→ S7 · S8 · S9

### 조사 3 — steelman-builder · R4 · 묶음 3

```yaml
case_for_alternative:
  statement: "새 devbrew 파일 · 원장을 만들지 않는다. 자리는 네이티브 목록에서 그때그때 읽고, 레포 밖 뿌리는 git config 키에 둔다. 만든 주체는 네이티브 기록이 이미 담는 만큼 읽어 쓰고, 빈 부분만 있는 원장(`## 자원`)에 붙인다."
  strongest: "목적은 「놓치지 않기」다. 이 기준에서 가장 놓치기 어려운 기록은 대상 자체에 붙어 있다가 대상과 함께 사라지는 기록이다. `git worktree list --porcelain` 은 중첩 · 하니스 agent-* · 다른 세션이 만든 것까지 모든 worktree 를 빠짐없이 낸다. 잠긴 worktree 는 사유도 함께 나온다. 이 레포의 하니스 잠금 사유는 이미 「claude agent agent-<id> (pid N start <때>)」 꼴로 만든 프로세스를 적고 있다(RC20). 하니스가 만든 worktree 는 74% 인데 skill 이 남기는 기록으로는 못 덮는다. 네이티브 목록은 그것까지 덮는다. 뿌리는 ghq 의 선례대로 `git config` 의 키 하나로 둔다. 레포 목록도 기록하지 않고 뿌리 아래를 훑어서 낸다. 이렇게 하면 장부가 하나뿐이라 어긋남 · 동시 쓰기 · 옮긴 뒤 낡은 경로라는 실패 양식(P8)이 애초에 생기지 않는다. worktrunk 도 자기 상태를 `.git/` 와 `git config worktrunk.*` 에만 둔다. 사용자 원문 「네이티브하게 지정된 위치」 · 「하나를 잘 만들라」와 가장 가깝다."
case_for_current:
  strongest: "네이티브 자리는 P4 의 「만든 주체」를 «어느 세션 · 에픽 · 일» 수준으로 담지 못한다. 담게 만들면 다른 것이 깨진다. (1) 잠금 사유는 Claude Code 가 쓰는 칸이다. 그 프로세스가 끝나면 주기 청소가 잠금을 푼다. 그러면 그나마 있던 pid 귀속도 사라진다. devbrew 가 직접 잠금을 걸어 사유를 적으면 「The sweep never releases a lock you set yourself」 때문에 네이티브 청소가 그 worktree 를 영원히 건너뛴다. P6 에서 정리 주체 하나로 세기로 한 그 청소를 끄는 셈이다. (2) worktree 마다 따로 두는 git config 는 `extensions.worktreeConfig` 를 켜야 쓸 수 있다. 이것은 레포 형식을 바꾸고, 옛 git 이 그 레포를 거부한다. (3) 임시 폴더 · relay 파일 · 다른 서버의 `<서버>:<경로>` 는 git 목록에 아예 들어가지 않는다. (4) `## 자원` 은 로드맵마다 따로 있다. 줄을 지우면 기억도 함께 사라진다(RC17). 정리 수리(#393)가 쌓인 worktree 를 못 거둔 이유는 자리가 아니라 귀속을 몰라서였다(RC11). 따라서 기계 단위로 귀속을 적는 기록이 있어야 #393 이 읽을 것이 생긴다(P5)."
premise_refutation:
  hits: []
premise_list_challenge: "전제 목록에 빠진 것이 둘 있다. (a) 「자리」의 진실 원천이 무엇인지 정하지 않았다. P4 는 기록이 자리와 만든 주체를 «담는다»고만 한다. 그래서 새 기록이 자리 목록을 다시 쓰는 것(git worktree 목록과 이중 장부)인지, 네이티브 목록에 귀속만 덧씌우는 것인지가 열려 있다. 레포에는 이미 뒤쪽 꼴이 있다. `c_orphans` 는 `git worktree list` 를 진실로 삼고 `## 자원` 을 귀속으로 겹친다(RC22). 전제로 「자리는 네이티브 목록에서 읽고, 기록은 네이티브가 못 담는 귀속만 담는다」를 두어야 한다. 사용자 원문 「갈라지지 않게 … 하나를 잘 만들라」는 거두는 길에 대해 한 말이다. 그래도 같은 논리가 기록에도 걸린다. (b) 이미 있는 귀속 기록 둘이 전제에 없다. 로드맵별 `## 자원`(종류 · 경로 · 에픽 · 용도 · 만든 때, RC21)과 하니스의 잠금 사유(RC20)다. P4 · P8 은 이 둘과의 관계(넓혀 쓰는가, 새로 만드는가)를 말하지 않는다. 그 밖에 P7 의 옮김(~/workspace 로 새로 clone)은 경로를 열쇠로 쓰는 모든 기록을 낡게 만든다. 새 devbrew 기록도 `## 자원` 도 같다. 이 비용도 전제에 드러나지 않는다. 이 입력은 처음 받았다(반복 아님)."
recommendation: refined
refined_takes: "만든 주체(세션 · 에픽 · 일) 귀속은 기록한다. 네이티브는 이것을 pid 수준까지만 담고, 그것도 청소 때 풀려 사라지기 때문이다. 기계 단위의 workspace 뿌리는 ghq 처럼 사용자 전역 `git config` 키 하나로 둔다(P6 · P9). 뿌리가 없을 때만 묻고, 그 답을 그 키에 적는다. #393 이 읽을 귀속 정보를 남긴다(P5). 다른 서버 · git 밖 자원(임시 · relay · `<서버>:<경로>`)도 귀속 기록 대상에 넣는다."
refined_drops: "자리 목록을 다시 쓰는 새 파일 · 새 원장은 버린다. worktree 의 «어디»는 늘 `git worktree list --porcelain` 에서 읽는다(중첩 · 하니스 잠금 사유 포함). 레포의 «어디»는 뿌리 아래를 훑어서 낸다. 귀속은 네이티브 목록 위에 경로를 열쇠로 덧씌우는 층으로만 둔다. 가능하면 `## 자원` 을 넓히는 꼴로, 새로 만들더라도 자리의 진실은 담지 않는다. devbrew 귀속을 `git worktree lock --reason` 에 적지 않는다. 사용자 잠금이 되어 Claude Code 주기 청소를 막기 때문이다. `extensions.worktreeConfig` 를 켜지 않는다. 레포 형식이 바뀌기 때문이다. WorktreeCreate 훅으로 생성을 대체하지 않는다."
evidence:
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: current
    claim: "Claude Code 는 agent · 배경 세션 worktree 에 `git worktree lock` 을 건다. 주기 청소는 끝난 프로세스의 Claude Code 잠금을 풀지만 「The sweep never releases a lock you set yourself with `git worktree lock`」. 그래서 devbrew 가 잠금 사유에 귀속을 적으면 네이티브 청소 대상에서 영구히 빠진다. 반대로 Claude Code 가 적은 잠금 사유(귀속)는 청소 때 사라진다."
    touches: [P6, P4]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: both
    claim: "기본 자리는 `.claude/worktrees/<name>/` 이다. 주기 청소는 `.claude/worktrees/` 밖에 `git worktree add` 로 만든 것은 남긴다. 자리를 바꾸려면 「Configure a `WorktreeCreate` hook to replace the default `git worktree` logic entirely」 해야 한다. 그래서 생성 시점에 devbrew 가 하니스 worktree 를 기록하려면 생성을 통째로 대체해야 하고, 그 대가가 크다."
    touches: [P2, P8]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: alternative
    claim: "Claude Code 가 git 으로 만든 worktree 에 들어가고 나오면 transcript 가 따라간다. 세션의 worktree 묶음(binding)과 그 해제도 transcript 에 적힌다. «어느 세션이 어느 worktree 에»의 연결은 네이티브로 이미 남는다. 다만 에픽 · 일 수준은 아니다."
    touches: [P4]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://git-scm.com/docs/git-worktree"
    supports: both
    claim: "`list --porcelain` 은 잠긴 worktree 를 `locked <사유>` 로 내고 사라진 것을 `prunable` 로 낸다. 자리 목록의 네이티브 원천이다. worktree 마다 따로 두는 config 는 `extensions.worktreeConfig` 를 켜야 하는데, 「Older Git versions will refuse to access repositories with this extension」. 귀속 칸으로 쓰기에는 레포 형식을 바꾸는 비용이 있다."
    touches: [P4, P8]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://github.com/x-motemen/ghq"
    supports: alternative
    claim: "ghq 는 뿌리를 git config `ghq.root` 에 둔다. 값은 여럿일 수 있고 마지막 값이 주 뿌리다. 환경 변수 `GHQ_ROOT` 가 가장 우선이다. 기본값은 ~/ghq 다. 레포 목록은 기록하지 않고 뿌리 아래를 훑어서 낸다(`ghq list`). 기계별 뿌리를 새 파일 없이 표준 자리에 두는 선례다."
    touches: [P6, P9]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://docs.rs/crate/worktrunk/0.45.0/source/docs/static/faq.md"
    supports: alternative
    claim: "AI agent 병렬 작업용 worktree 관리 도구 worktrunk 는 자기 상태를 `.git/` 안(`git config worktrunk.*` 키 · `.git/wt/`)에만 둔다. 「No files outside `.git/`, config directories, or worktree directories」 · 「No modifications to `~/.gitconfig`」. 도구 메타데이터를 git 의 네이티브 자리에 두는 선례다."
    touches: [P2]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
repo_claims:
  - id: RC20
    path: ".git/worktrees/agent-a12506e61b9b604b2/locked (본 checkout /Users/jeonghokim/Downloads/devbrew 기준)"
    anchor: "claude agent agent-a12506e61b9b604b2 (pid 26612 start Thu Dec  3 10:35:32 2026)"
    line: 1
    claim: "하니스가 만든 agent-* worktree 의 잠금 사유에는 이미 만든 주체가 프로세스 수준(agent id · pid · 시작 시각)으로 적혀 있다. 확인한 15개 모두 이 꼴이다. pid 7311 · 26612 두 세션, 12-03 시작. 6일이 지났는데도 잠금이 남아 있다. 네이티브 귀속은 있지만 세션 · 에픽 · 일 수준이 아니다. 청소가 언제 돌아 풀지도 기대에 맞지 않을 수 있다."
    touches: [P4, P8]
    decides: [OQ7]
  - id: RC21
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def add_resource — 「`## 자원` 에 한 줄을 더한다 — 칸은 `종류 · 경로 · 에픽 · 용도 · 만든 때`.」"
    line: 870
    claim: "지휘자가 만드는 자원의 «자리와 만든 주체» 기록은 이미 있다. 로드맵마다 있고, 표지를 쥔 세션만 쓴다. 새 devbrew 기록을 만들면 이 원장과 범위가 겹친다."
    touches: [P4]
    decides: [OQ7]
  - id: RC22
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def c_orphans — 「known = {str(Path(r[\"경로\"]).resolve()) for r in load(root, a.roadmap)[\"자원\"]}」 · 「stray = [w for w in items[1:] if w[\"path\"] not in known]」"
    line: 1032
    claim: "레포는 이미 «자리는 `git worktree list`(worktrees()) 가 진실, 귀속은 `## 자원` 이 덧씌움» 꼴을 쓴다. 자리를 원장에 다시 쓰지 않는 선례다."
    touches: [P4, P5]
    decides: [OQ7]
```

참고 경로: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/hc-workspace-convention/plugins/spec-distill/scripts/conductor_ledger.py · /Users/jeonghokim/Downloads/devbrew/.git/worktrees/agent-a12506e61b9b604b2/locked · /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/hc-workspace-convention/docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md(앞선 조사 RC1–RC19 와 겹치지 않게 RC20 부터 번호를 매겼다).

확인하지 못한 것:
- claudeissues.com 의 청소 버그 보고(#89199 · #74719 — 청소가 지저분한 · 사용자 worktree 를 지운다는 보고)는 DNS 실패로 본문을 열지 못했다. 그래서 근거에 넣지 않았다.
- `config.worktree` 가 `remove` · `prune` 때 함께 지워지는지는 git 문서에 명시돼 있지 않다. 추론일 뿐이라 주장하지 않았다.

## R4

### 지금 이해
반대 논거 조사(ST1)가 「devbrew 전용 기록 대 네이티브 자리」를 양쪽에서 세웠다. 확인된 전제 충돌은 없고 builder 는 보완을 추천했다.
조사 호출 3/60 · 이 라운드 본체 직접 1(1차 자료 재확인)
- 확인 RC24 — 확인 — /Users/jeonghokim/Downloads/devbrew/.git/worktrees/agent-a12506e61b9b604b2/locked#claude agent agent-a12506e61b9b604b2 — 주장과 일치(잠긴 agent worktree 20개 모두 같은 꼴)
- 확인 RC25 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def add_resource — 주장과 일치
- 확인 RC26 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_orphans — 주장과 일치

### 다음 결정
OQ7: devbrew 전용 기록 대 네이티브 자리 · 추천: 보완

### 질문
(steelman 게이트) 유지 / 보완 (builder·orchestrator 추천) / 전환 / 보류

### 답
→ S10

## R5

### 지금 이해
ST1 판정은 보완(S10 「가능한 표준과 기존 있는 방식」). 남은 파생 차원 둘(약속을 둘 자리 · 다른 기계 확인 범위)과 뿌리 문제를 물었다.
조사 호출 3/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ8: 약속을 어디에 두는가 · 추천: shared 한 곳 + 진입 한 줄
OQ9: 다른 기계 확인 범위 · 추천: 없음 — 서버 준비는 사용자 몫
(root_problem 확인)

### 질문
(경로 b) 약속을 어디에 둘까요? 「shared 한 곳 + 진입 한 줄」 · 「지휘 문서에만」
(경로 b) 다른 기계 경로 확인을 어디까지? 「이 Mac + 흉내 시험」 · 「서버 하나 붙여 실측」
(경로 d) 뿌리 문제를 사용자 말 그대로 두 문장으로? 「그대로」 · 「고칠 것 있음」

### 답
→ S11 · S12 · S13 · S14

## R6

### 지금 이해
남은 floor 는 열린 질문 하나. S12 「모든걸 다 짜지 말고」의 풀이와 설계로 넘길 열린 질문 목록을 확인했다.
조사 호출 3/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ10–OQ14 목록 확인(open_questions) · 추천: 없음 — 목록 확인은 사용자 몫

### 질문
(경로 b) S12 풀이 확인 「맞다 / 아니다」 · 열린 질문 다섯 「맞다 / 더하거나 뺄 것 있음」

### 답
→ S15 · S16

### 조사 4 — orchestrator · R7 · 묶음 4
- 웹 아님 · gh: 이슈 #392 OPEN 「qg codex 리뷰어 · 레포 복사 실행이 임시 폴더와 pyc 캐시를 남긴다」 · 이슈 #393 OPEN 「epic-conductor: 지휘 중 일꾼 폴더 · 대조 사본 · worktree 가 PR 이 끝나도 남아 디스크를 채운다」 · origin 에 fix/tmp-cleanup-leaks · fix/conductor-cleanup-timing 브랜치 없음 · head fix/tmp-cleanup-leaks 인 PR 없음
- 이 Mac: `git config --global --get-all ghq.root` 값 없음
- 레포: plugins · shared(tests 제외)에서 devbrew 고유 git config 키를 쓰는 자리 0건(git grep)

### 조사 5 — repo-researcher · R7 · 묶음 5

repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/conductor_state.py"
    anchor: "SECTIONS — (\"자원\", (\"종류\", \"경로\", \"에픽\", \"용도\", \"만든 때\"))"
    line: 43
    claim: "`## 자원` 의 칸은 종류 · 경로 · 에픽 · 용도 · 만든 때 다섯이다. 칸은 ` · ` 로 나뉜다. 마지막 칸이 아닌 칸은 ` · ` 를 담을 수 없다(render_machine 291행). 그래서 경로 칸에는 ` · ` 가 들어갈 수 없다. `_check_row` 에는 자원 줄을 따로 검사하는 갈래가 없다. 에픽 칸 · 종류 칸 · 만든 때 칸은 비어 있지만 않으면 아무 글자나 받는다. `로드맵 밖`(ASK_NO_EPIC, 59행)을 확인하는 곳은 `지금 묻는 질문` 절의 에픽 칸 하나뿐이다(188행)."
    touches: []
    decides: [OQ10]
  - id: RC2
    path: "plugins/spec-distill/scripts/conductor_state.py"
    anchor: "def machine_dir — \"<state-root>/conductor/<로드맵 폴더 이름>.\""
    line: 95
    claim: "`## 자원` 이 든 machine.md 는 로드맵마다 하나다. 자리는 `<state-root>/conductor/<로드맵 폴더 이름>/machine.md` 이다. 파일 머리말(frontmatter)의 `roadmap:` 이 다르면 읽지 않는다(parse_machine 223행). state-root 는 레포의 git 공용 디렉토리에서 나온다. `.git` 의 부모 아래 `.claude/spec-distill` 이다(state_path.py state_root_for_common, 79–84행). 그러니 원장은 레포 하나 × 로드맵 하나 단위다. 로드맵 밖이나 기계 전체의 귀속을 담는 절 · 파일은 이 모듈에 없다. 머리 주석(5행)은 「작업(로드맵 밖 일 포함)」을 말하지만, 그것도 어느 한 로드맵의 machine.md 안 `## 작업` 절이다."
    touches: []
    decides: [OQ10]
  - id: RC3
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def add_resource — \"표지를 쥔 세션만 쓴다.\""
    line: 870
    claim: "add_resource 는 split_cells 로 칸 다섯을 나누어 그대로 덧붙인다. 경로를 정규화하지 않는다. 경로가 있는지 · 절대경로인지도 보지 않는다. 쓰기는 update() 를 거친다. update 는 need_holder 를 부른다(135–138행). need_holder 는 `cs.holder(<machine 폴더>)` 가 이 세션 id 와 같은지 본다. 표지는 machine 폴더의 `conducting-by` 파일(conductor_state.py MARKER)이다. acquire 는 O_EXCL 로 만든다. takeover 는 「사용자가 정했을 때만」 표지를 넘겨받는다. release 는 쥔 세션만 표지를 푼다(conductor_state.py 357–393행). 결론적으로 로드맵 하나의 지휘 세션 하나가 쓰기 권한을 쥔다."
    touches: []
    decides: [OQ10]
  - id: RC4
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def c_orphans — known = {str(Path(r[\"경로\"]).resolve()) for r in load(root, a.roadmap)[\"자원\"]}"
    line: 1032
    claim: "orphans 는 `## 자원` 의 경로 칸만 읽는다. 종류 · 에픽 · 용도 칸은 보지 않는다. 경로마다 Path.resolve() 를 한다. 엄격하지 않은 resolve 라서, 상대경로나 `<서버>:<경로>` 는 지금 작업 폴더 기준의 가짜 절대경로가 된다. 이것을 `git worktree list --porcelain` 의 경로(worktrees() 174행, 역시 resolve 함)와 견준다. 메인 체크아웃(items[0])은 뺀다. 견주는 기준은 --roadmap 으로 받은 로드맵 하나의 자원이다. 그래서 다른 로드맵이나 로드맵 밖에서 만든 worktree 는 「주인 모름」으로 나온다. git worktree 목록이 레포 단위라서 다른 레포 · 다른 서버의 worktree 는 보지 못한다. 줄마다 `경로\\t브랜치\\t상태(깨끗 · 남은 것 n개 · 폴더 없음(prunable))` 꼴로 낸다."
    touches: []
    decides: [OQ10]
  - id: RC5
    path: "plugins/spec-distill/scripts/conductor_ledger.py"
    anchor: "def c_cleanup — Path(r[\"경로\"]).resolve() != path.resolve()"
    line: 972
    claim: "cleanup 은 처음에 표지를 확인한다. 쥔 세션이 아니면 rc 5 다. 다음으로 심볼릭 링크를 거절한다. 그 뒤 disposable_kind 로 갈래를 정한다. disposable_kind(200행)는 경로를 resolve 해서 machine 폴더 아래 세 자리인지 본다. `merge-check/run-*/{base,merged}` 는 merge, `review/*` 는 pack, `files/{tmp,relay,report}/*` 는 file 이다. 그 밖의 경로는 require_user_worktree(등록된 worktree 인지, 메인 · 지금 자리가 아닌지)와 dirty_lines 를 거쳐 `git worktree remove` 로 지운다. 지운 뒤에는 경로 칸을 resolve 해서 같은 줄을 `## 자원` 에서 뺀다. 줄을 찾을 때 읽는 칸은 경로 하나다. --roadmap · --path 를 받으며 에픽 단위 꼴은 아직 없다."
    touches: []
    decides: [OQ10, OQ14]
  - id: RC6
    path: "plugins/spec-distill/references/conductor-remote.md"
    anchor: "## 적기와 거두기 — \"자원 줄은 둘이다 — 이 기계의 worktree 줄(지금처럼 이 기계의 경로)과 그 서버의 worktree 줄(경로 칸 `<서버>:<경로>`)\""
    line: 56
    claim: "다른 서버에서 도는 담당자의 worktree 는 같은 `## 자원` 에 두 줄로 들어간다. 하나는 이 기계의 경로, 하나는 경로 칸이 `<서버>:<경로>` 인 줄이다. `## 살아 있는 agent` 의 worktree 칸도 `<서버>:<경로>` 로 적는다. 62행은 `ledger cleanup` · `cleanup-check` 가 그 꼴 경로를 「없는 폴더」로 판정해 줄을 그대로 둔다고 밝힌다. 그래서 그 줄은 `ledger drop --section \"자원\" --where \"경로=<서버>:<경로>\"` 로 손으로 뺀다. 10행은 그 서버의 레포 자리를 따로 적지 않는다. 대신 이 자원 줄의 worktree 경로에서 worktree 꼬리를 떼어 레포 자리를 얻는다."
    touches: []
    decides: [OQ10]
  - id: RC7
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "**띄운 뒤 적기.** — \"이름은 hc 이름, worktree 는 `--cwd` 의 값이다.\""
    line: 102
    claim: "hc 로 띄운 담당자 세션(`hc run --bg --json --name <이름> --label role=worker --label epic=<에픽> --cwd <에픽 worktree 절대경로>`, 91행)은 `## 자원` 이 아니라 `## 살아 있는 agent`(이름 · 에픽 · 일 · worktree · 보낸 때)와 `## 작업` 에 적는다. 세션 길은 격리 worktree 를 만들지 않고, 에픽 worktree 에서 일한다(100행)."
    touches: []
    decides: [OQ10]
  - id: RC8
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "5. **임시 폴더.** — \"`TMPDIR` 를 이 agent 몫 폴더(… resource-dir --roadmap <로드맵> --kind tmp --name <agent 이름> 으로 만들어 `## 자원` 에 적은 것)로 준다\""
    line: 37
    claim: "하위 agent 의 임시 폴더는 `resource-dir --kind tmp` 로 만든다. 자리는 `<machine 폴더>/files/tmp/<agent 이름>` 이다(conductor_ledger.py resource_dir 2113행, FILE_KINDS 199행). 만든 뒤 `## 자원` 에 적는다. 셸로도 거기에 쓸 수 없으면 하위가 자기 worktree 안의 무시되는 자리(예: `.claude/tmp/<agent 이름>`)를 쓴다. 그 경로는 지휘자가 `## 자원` 에 옮겨 적는다. 이 자리는 disposable_kind 밖이라 cleanup 의 일회용 갈래에 들지 않는다."
    touches: []
    decides: [OQ10]
  - id: RC9
    path: "plugins/spec-distill/scripts/conductor_sync.py"
    anchor: "LEFT_KIND = \"worktree\" / def counts — if sec == \"자원\": return row[\"종류\"] == LEFT_KIND"
    line: 71
    claim: "맞추기(conductor_sync)는 머지 뒤 남은 일을 셀 때 종류 칸과 에픽 칸을 읽는다. `## 자원` 에서는 종류가 글자 그대로 `worktree` 이고 에픽이 같은 줄만 센다(627–637행). 보관 · 임시 · 옮김 폴더 줄은 세지 않는다. 주인 모를 worktree 구간은 `conductor_ledger.py orphans` 의 출력 줄에 탭이 있는지로 가른다(seg_orphans 535행)."
    touches: []
    decides: [OQ10]
  - id: RC10
    path: "plugins/spec-distill/scripts/conductor_sync.py"
    anchor: "rc, out, err = run([\"hc\", \"ls\", \"--json\", \"--all\"]) / terms = json.loads(\"\\n\".join(out))[\"terminals\"]"
    line: 484
    claim: "명령이 낸 JSON 을 소비하는 선례다. 세션 담당자 구간은 `hc ls --json --all` 의 `terminals[]` 를 읽는다. 그중 `parent` 가 지금 터미널인 것을 고르고, `state`(live · finished)로 담당자가 살아 있는지 · 끝났는지를 가른다. `## 살아 있는 agent` 의 이름과 견주어 「표에 없는 내 자식」 · 「표에 없는 끝난 내 자식」 · 「다른 터미널의 리더가 띄운 담당자」를 낸다. hc 가 PATH 에 없으면 한 줄만 내고 지나간다(479–481행)."
    touches: []
    decides: [OQ11, OQ13]
  - id: RC11
    path: "../tmp-cleanup/docs/superpowers/plans/2026-12-09-tmp-cleanup-pr2-conductor.md"
    anchor: "### Task 4: `cleanup --epic` — \"대상: `## 자원` 에서 `에픽` 칸 == `<에픽>`(글자 그대로) 이고 `disposable_kind` 가 `merge` · `pack` 이거나, `file` 이면서 부모 폴더 이름이 `tmp` 인 줄\""
    line: 116
    claim: "PR 2 계획(#393, 이 브랜치가 아닌 tmp-cleanup worktree 에 있다)의 Task 4 가 읽는 것은 셋이다. `## 자원` 의 에픽 칸(글자 그대로 비교)과 경로 칸(disposable_kind 판정), 그리고 `## 살아 있는 agent` 의 이름 · 에픽 칸이다. 살아 있는 agent 의 이름과 같은 `files/tmp/<이름>` 은 건너뛴다. 종류 · 용도 · 만든 때 칸은 읽지 않는다. 픽스처는 에픽 칸이 `-` 인 줄을 비대상으로 둔다(121행)."
    touches: []
    decides: [OQ10, OQ14]
  - id: RC12
    path: "../tmp-cleanup/docs/superpowers/plans/2026-12-09-tmp-cleanup-pr2-conductor.md"
    anchor: "Task 6 `conducting-step-4.md` — \"결과가 알려 준 worktree 경로(없으면 `## 살아 있는 agent` 의 worktree 칸)를 `ledger cleanup … --path <경로>` 로 지운다\""
    line: 167
    claim: "Task 6 의 지시서 변경은 격리 하위 agent 가 돌아온 뒤 지울 worktree 를 정한다. 먼저 Agent 결과가 알려 준 worktree 경로를 쓰고, 없으면 `## 살아 있는 agent` 의 worktree 칸을 쓴다. 둘 다 없으면 「하니스가 이미 치운 것」으로 본다. Task 2 · 3 은 원장 칸이 아니라 `git worktree list --porcelain` 의 `locked` 사유(`claude agent <이름> (pid <N> start <시각>)`)와 `ps -o lstart=` · `ps -o ppid=` 를 읽는다. Task 3 은 지울 worktree 아래의 중첩 worktree 를 찾아 그 경로 줄도 `## 자원` 에서 함께 뺀다(92행). Task 1 은 detached HEAD 가 `git for-each-ref` 의 어느 ref 와 다른 worktree 의 HEAD 에서 닿는지 본다."
    touches: []
    decides: [OQ13, OQ14]
  - id: RC13
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md"
    anchor: "## 7. 인터페이스 — \"받는 것: 없음\" / \"넘기는 것: … hc 가 하위 agent 상태를 싣는지 확인한 결과, 화면이 자료를 읽는 길\""
    line: 431
    claim: "E1 은 받는 것이 없다. 넘기는 것은 다음과 같다. 화면 자리 · 지을 바탕 · 단위(카드와 칸), herdr 앱이 필요한지, hc 가 하위 agent 상태를 싣는지 확인한 결과, 화면이 자료를 읽는 길. 「읽는 길」 자체는 아직 정해지지 않았다. 같은 문서의 103행과 446행은 「CLI 가 낸 JSON 을 읽어 카드로 그리기」를 권한다고 적고, devbrew 에 에픽 단계를 JSON 으로 내는 명령이 이미 있다고 적는다. 168행은 control_plane 에 JSON 을 내보내는 부명령이 없다고 적는다."
    touches: []
    decides: [OQ11]
  - id: RC14
    path: "plugins/spec-distill/scripts/roadmap_status.py"
    anchor: "ap.add_argument(\"--json\", action=\"store_true\") / print(json.dumps(report, ensure_ascii=False, indent=2) if args.json else render(report))"
    line: 1506
    claim: "roadmap_status 는 기본 브랜치의 로드맵(또는 --roadmap-file)과 git 을 읽는다. machine.md 에서는 PR 캐시만 읽는다(45행 import, 663행 machine_path). `## 자원` 은 읽지 않는다. 출력은 텍스트이고, --json 이면 JSON 하나다. 같은 보고를 사람 글과 JSON 두 꼴로 내는 선례다."
    touches: []
    decides: [OQ11]
  - id: RC15
    path: "plugins/spec-distill/scripts/control_plane.py"
    anchor: "def run_status — \"roadmap_status.py <경로> --json 을 부른다. 못 읽으면 검사 불가(3) 보고서.\""
    line: 972
    claim: "control_plane 은 roadmap_status.py 를 `--json` 으로 하위 프로세스로 부른다. 그 JSON 을 json.loads 하고 `blocks` 리스트와 `exit`(0 · 1 · 3 · 4)를 검사해서 소비한다. 형식이 맞지 않으면 검사 불가 보고로 바꾼다. 명령 출력 JSON 을 다른 명령이 읽는 레포 안 선례다. 쓰는 것은 `<git 공용 디렉토리>/devbrew/control-plane.json` 캐시 하나다(cache_file 895–899행). `show <로드맵> <에픽>` 은 machine.md 의 `## 자원`(종류 · 경로 · 용도, 에픽 칸으로 거름)과 `## 살아 있는 agent` 를 사람 글로 보인다(1435–1437행). 부명령은 statusline · show(--tasks) 뿐이고 JSON 을 내는 부명령은 없다(1504–1508행)."
    touches: []
    decides: [OQ11]
  - id: RC16
    path: "plugins/spec-distill/scripts/conductor_state.py"
    anchor: "명령줄(읽기만): \"conductor_state.py show --roadmap <…> 읽은 결과 JSON — 깨졌으면 사유와 rc 3\""
    line: 11
    claim: "machine.md(그 안의 `## 자원` 포함)를 JSON 으로 내는 읽기 전용 명령이 이미 있다. `conductor_state.py show --roadmap <로드맵>` 이다. 단위는 로드맵 하나다."
    touches: []
    decides: [OQ11]
  - id: RC17
    path: "plugins/spec-distill/scripts/conductor_branch.py"
    anchor: "\"git config 는 읽는 꼴만 부른다: %r\""
    line: 136
    claim: "spec-distill 은 git config 를 읽기 꼴로만 부른다(CONFIG_READ_FORMS). control_plane.py 594행과 shared/settings/repo_defaults.py 407행도 「git config 는 --get 꼴만 부른다」로 막는다. 레포에서 읽는 키는 git 표준 키다. remote.origin.url(conductor_branch 290 · conductor_status 667 · control_plane 633 · repo_defaults 462), remote.origin.fetch(conductor_status 673), init.defaultBranch(quality-gates artifact_branch_guard.sh 27)가 그것이다. qg 는 커밋할 때 `git -c user.email=qg-seal@devbrew.local` 처럼 일회성 -c 를 준다. plugins · shared 를 grep 한 결과, devbrew 고유 접두(예: `devbrew.*`)의 git config 키는 나오지 않았다. git config 를 쓰는(set) 코드도 없다."
    touches: []
    decides: [OQ12]
  - id: RC18
    path: "shared/settings/repo_defaults.py"
    anchor: "SETTINGS_FILE = \".devbrew.md\" / USER_SETTINGS_FILE = \"devbrew.md\"      # Claude Code 설정 폴더 안의 사용자 설정 파일 — 모든 레포의 바닥 층"
    line: 40
    claim: "devbrew 의 설정은 git config 가 아니라 파일 두 층에 있다. 하나는 레포 설정 `.devbrew.md`(기본 브랜치 판)다. 다른 하나는 사용자 설정 `devbrew.md` 다. 그 자리는 CLAUDE_CONFIG_DIR 이 있으면 그 폴더, 없으면 `~/.claude` 이다(user_settings_path 559–564행). 사용자 층이 받는 키는 USER_LAYER_KEYS(등급별 model · effort 와 codex_profile, 47행)뿐이다. 그 밖의 키는 `layer_key` 오류로 「옮긴다」를 안내한다(223–225행). 레포에 따라 달라지지 않는 기계 전체 값을 두는 자리는 지금 이 사용자 층이 유일하다."
    touches: []
    decides: [OQ12]
  - id: RC19
    path: "shared/style/plain-language.md"
    anchor: "\"질문 하나에 결정 하나. 선택지 이름은 짧은 쉬운 말로, 설명에는 그 선택지의 뜻과 고르면 일어날 일을 지금 상황의 내용으로 쓴다.\""
    line: 5
    claim: "사람에게 묻는 질문의 정본 규칙은 이렇다. 질문 하나에 결정 하나를 묻는다. 선택지 이름은 짧은 쉬운 말로 쓴다. 설명에는 그 선택지의 뜻과 고르면 일어날 일을 지금 상황으로 쓴다. 본문에 없던 주제를 선택지에서 꺼내지 않는다. 추천이 있으면 질문 창만 보고 고를 수 있게 쓴다(질문 위 글은 안 보일 수 있다). 한쪽을 권할 때 그쪽만 좋게 쓰지 않는다. 3행은 내부 용어 · 필드 이름을 문장으로 먼저 쓰고 괄호에만 두라고 한다. 4행은 첫 줄에 상태, 끝에 할 일을 두라고 한다. 이 규칙은 사용자에게 보이는 글에만 적용되고 state 파일 · subagent 프롬프트에는 적용되지 않는다(2행)."
    touches: []
    decides: [OQ12]
unanswered: "레포 근거로 답하지 못한 것은 셋이다. (1) 로드맵 밖이나 기계 단위 귀속을 담는 자리 — `## 자원` 은 레포 하나 × 로드맵 하나 단위라서, 그런 자리는 레포에 없다는 것까지만 확인했다. (2) hc 가 기계 전체 터미널을 어떤 범위로 보여 주는지는 레포 밖의 일이다. (3) git config 키를 새로 쓰는 선례는 없다. PR 2 계획 파일은 이 브랜치가 아니라 tmp-cleanup worktree 에 있어서, path 를 이 레포 루트 기준 상대경로(`../tmp-cleanup/…`)로 적었다."

### 조사 6 — open-researcher · R7 · 묶음 5

## 조사 결과: Claude Code 의 경로 키 · 메모리 이전 · worktree 주기 청소

### 요점
- **(A) 경로 키**
  - 세션 기록 폴더는 **작업 경로**를 키로 삼는다. 영숫자가 아닌 글자는 모두 `-` 로 바뀐다.
  - 자동 메모리는 **git 레포**를 키로 삼는다. 그래서 worktree 세션도 본 checkout 키의 `memory/` 를 쓴다(v2.1.63 부터).
  - 메모리 폴더 자리는 `autoMemoryDirectory` 설정으로 바꿀 수 있다(v2.1.74 에서 추가).
  - 공식 이전 명령은 없다. maintainer 가 공개 답변에서 권한 우회책은 옛 slug 폴더를 새 slug 이름으로 옮기는 것이다.
  - 새 slug 폴더를 옛 폴더로 심볼릭 링크했을 때 읽히는지 실측한 보고는 찾지 못했다.
- **(B) 주기 청소**
  - 문서와 달리 사용자 worktree · 더러운 worktree · push 안 된 worktree 가 지워졌다는 이슈가 여러 건 있다. 대부분 maintainer 답 없이 봇이 «not planned» 로 닫았다.
  - CHANGELOG 에 관련 수정이 여럿 있다. 그중 2.1.246 이 «직접 만든 `.claude/worktrees/` worktree 를 지우던 retention sweep» 을 고쳤다.
- **최신 판:** v2.1.340 (GitHub releases 에서 Latest, 12월 8일 게시. 페이지에 연도는 없지만 오늘이 2026-12-09 이므로 2026-12-08 로 읽었다). 이 Mac 에 깔린 판은 레포에서 알 수 없다.

### 이 세션 환경에서 직접 본 것
아래 두 경로는 레포 밖이라 아래 형식에 넣지 않았다. 문서가 말하는 키 규칙과 맞는 실례다.
- 이 하위 agent 의 세션 기록 경로: `~/.claude/projects/-Users-jeonghokim-Downloads-devbrew--claude-worktrees-hc-workspace-convention/`
  - worktree 경로가 키다. `/.claude` 가 `--claude` 로 바뀌었다.
- 주입된 자동 메모리 경로: `~/.claude/projects/-Users-jeonghokim-Downloads-devbrew/memory/`
  - 본 checkout 키다.

```yaml
evidence:
  - url: "https://code.claude.com/docs/en/sessions"
    supports: current
    claim: "세션 기록은 ~/.claude/projects/<project>/<session-id>.jsonl 에 있다. <project> 는 작업 경로에서 영숫자가 아닌 글자를 '-' 로 바꾼 것이다. 200자를 넘으면 200자로 자르고 전체 경로의 해시를 붙인다. CLAUDE_CODE_PROJECT_DIR_NAME(v2.1.234+)으로 이름을 직접 정할 수 있지만 CLAUDE_CONFIG_DIR 를 함께 걸어야만 듣는다. 셸 환경에서만 읽고 settings 의 env 로는 못 건다. /cd 로 세션을 옮기면 기록이 새 디렉터리의 project 저장소로 옮겨진다. `claude --resume <session-id>` 는 다른 project 까지 찾는다. 다만 그 id 를 가진 다른 project 가 딱 하나일 때만 찾는다(손으로 복사한 중복이 있으면 not-found)."
    touches: []
    decides: [OQ13, OQ10]
    source_kind: primary
    checked_at: "2026-12-09"
    version: {used: "레포에서 알 수 없음", latest: "2.1.340 (2026-12-08)"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/memory"
    supports: current
    claim: "자동 메모리는 ~/.claude/projects/<project>/memory/ 에 있다. <project> 는 git 레포에서 나온다. 그래서 같은 레포의 모든 worktree 와 하위 폴더가 메모리 폴더 하나를 함께 쓴다. git 밖에서는 project root 를 쓴다. 'autoMemoryDirectory' 로 자리를 바꿀 수 있다. 값은 절대경로이거나 ~/ 로 시작해야 하고, 모든 설정 범위(user · project · local · policy · --settings)에서 읽는다. project 나 local 설정에 두면 workspace trust 규칙을 따른다. permissions.blockReadsOutsideWorkingDirectories 가 켜져 있으면 레포 쪽 설정이 고른 메모리 폴더는 읽지도 쓰지도 않는다. retention sweep 은 memory 폴더의 파일을 지우지 않는다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-09"
    version: {used: "레포에서 알 수 없음", latest: "2.1.340"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"
    supports: current
    claim: "판별 이력. 2.1.63 'Project configs & auto memory now shared across git worktrees of the same repository'. 2.1.74 'Added `autoMemoryDirectory` setting to configure a custom directory for auto-memory storage'. 2.1.136 밑줄이 든 경로에서 --resume 이 세션을 못 찾던 것 수정. 2.1.224 '>200 char' 경로가 다른 project 의 세션 폴더로 풀리던 것 수정. 2.1.228 'Fixed session cleanup deleting contents inside a project's memory folder'. 2.1.234 CLAUDE_CODE_PROJECT_DIR_NAME 추가. 2.1.50 'resumed sessions could be invisible when the working directory involved symlinks' 수정."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-09"
    version: {used: "레포에서 알 수 없음", latest: "2.1.340"}
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/claude-directory"
    supports: current
    claim: "cleanupPeriodDays(기본 30, 최소 1, 0 은 검증 오류)가 지나면 projects/<project>/<session>.jsonl, subagents/, tool-results/ 등을 지운다. 같은 나이 기준으로 orphaned worktree 도 자동 제거한다. memory 폴더는 그 retention 기간 내내 비어 있을 때만 지운다. 'Before v2.1.228, the sweep treated folders inside the memory directory as session data'. claude purge 는 project 의 기록과 자동 메모리, ~/.claude.json 의 project 항목, history.jsonl 의 줄을 지운다."
    touches: []
    decides: [OQ13, OQ10]
    source_kind: primary
    checked_at: "2026-12-09"
    version: {used: "레포에서 알 수 없음", latest: "2.1.340"}
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/71568"
    supports: both
    claim: "maintainer(bcherny, 2026-08-17) 의 말: 'Claude Code resolves symlinks when it works out which project a directory belongs to, so a symlinked path and its target map to the same project store — but a project that physically moves to a new location still gets a new store'. 우회책은 '~/.claude/projects/<old-slug> folder to the new slug name' 으로 옮기는 것이다. git remote 같은 것을 키로 삼자는 요청은 열린 채로 두겠다고 했으나, 봇이 2026-09-15 not planned 로 닫았다. 본문의 '심볼릭 링크로 옮긴 ~/dev 가 새 project 로 갈라진다'는 보고와 maintainer 말이 서로 어긋나지만 해소되지 않았다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/72049"
    supports: current
    claim: "2.1.181 · macOS 보고. 폴더를 이름 바꾸고 옛 이름을 새 폴더로 심볼릭 링크(ln -s alusta rug)한 뒤 옛 이름으로 들어가면 물리 경로(pwd -P)로 키를 만든다. 그래서 옛 키의 메모리를 못 찾는다. 우회책은 '수동으로 옛 키 폴더의 메모리 파일을 새 키로 복사'. maintainer 응답은 없고 봇이 2026-08-15 not planned 로 닫았다. ~/.claude/projects 의 slug 폴더 자체를 심볼릭 링크하는 길은 시험되지 않았다."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-09"
    version: {used: "레포에서 알 수 없음", latest: "2.1.340"}
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/112052"
    supports: alternative
    claim: "2.1.331 · macOS, 열린 이슈(2026-11-24, has repro, maintainer 응답 없음). CLAUDE_CONFIG_DIR 의 projects 가 ~/.claude/projects 로 가는 심볼릭 링크이면 자동 메모리 Write/Edit 가 sensitive file(safetyCheck) 로 거부된다. 실경로로 풀면 작업 디렉터리 밖이 되기 때문이고, allow 규칙으로도 못 푼다. 읽기에 영향이 있는지는 적혀 있지 않다. slug · memory 폴더를 심볼릭 링크로 연결하면 같은 꼴의 쓰기 거부가 날 수 있다는 간접 근거다(직접 실측은 아님)."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-09"
    version: {used: "레포에서 알 수 없음", latest: "2.1.340"}
    certainty: uncertain
  - url: "https://github.com/xPeiPeix/claude-repath"
    supports: alternative
    claim: "claude-repath(MIT, Python 3.11+): 하는 일 — 프로세스 사전 검사(해당 폴더나 projects/<encoded> 를 잡은 프로세스가 있으면 exit 1, --force 로 무시), ~/.claude/.repath-backups/<ts>/ 백업, 폴더 os.rename, projects/<encoded> 이름 바꾸기, jsonl 의 cwd 다시 쓰기, ~/.claude.json projects 키 갱신, worktree 파생 project 폴더 · ~/.claude/git-worktrees.json 갱신. 명령은 move · rewire · doctor · rollback. 메모리를 따로 다루는 단계는 적혀 있지 않다(폴더 이름 바꾸기에 딸려 감). history.jsonl 은 언급 없다. 확인한 Claude Code 판도 적혀 있지 않다."
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://pypi.org/project/claude-repath/"
    supports: alternative
    claim: "claude-repath 최신 1.0.0 (2026-04-27). 판 18개가 2026-04-20~04-27 에 몰려 나왔고, 그 뒤 새 판은 없다(유지 상태 신호)."
    touches: []
    decides: [OQ13]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://github.com/seflue/ccmv"
    supports: alternative
    claim: "ccmv(Rust): mv 처럼 동작한다. 다시 쓰는 것 — session jsonl · subagent 세션, sessions index, project settings, .mcp.json, ~/.claude/history.jsonl, ~/.claude/projects/{encoded}/, ~/.claude.json 의 trust · 권한 항목. 백업은 .tar.gz, --relink 가 있다. 메모리 언급은 없다. 세션을 닫아야 하는지, 날짜, 확인한 Claude Code 판은 페이지에 없다."
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://github.com/plosson/mvcp"
    supports: alternative
    claim: "mvcp(npm @plosson/mvcp, MIT): 프로젝트 폴더와 ~/.claude/projects 의 기록 폴더를 함께 옮긴다. cwd · ~/.claude.json · history.jsonl · 메모리를 다루는지는 적혀 있지 않다. 커밋 5개, 릴리스 없음, star 0."
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://github.com/crux/ccctl"
    supports: alternative
    claim: "ccctl: `move <dir> <new-path>` 가 세션 · 메모리 · 설정 · 프롬프트 기록을 함께 옮긴다. ~/.claude.json 의 설정은 복사하고 history.jsonl 의 경로는 바꾼다. Claude Code 가 그 디렉터리 안에서 돌면 거부하고, Claude Code 의 파일 잠금 아래서 편집한다. 세션 이동 뒤 /post-session-move-memory 명령이 옛 폴더의 메모리를 옮길지 · 둘지 · 지울지 묻는다. 확인한 판은 2.1.316(macOS 27, Debian 13)."
    touches: []
    decides: [OQ13]
    source_kind: secondary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://code.claude.com/docs/en/worktrees"
    supports: current
    claim: "주기 청소는 Claude 가 하위 agent · 배경 세션용으로 만든 worktree 를 cleanupPeriodDays 보다 오래되면 지운다. 남기는 경우: 바뀐 파일 · 추적 안 된 파일 · push 안 된 커밋이 있을 때(gitignore 된 파일은 세지 않음), submodule 이 더럽거나 검사 불가일 때(v2.1.274+), worktree 생성을 막는 git 설정 오류가 있을 때, '.claude/worktrees/' 밖에 git worktree add 로 만든 것. 깨끗하고 새 커밋 없는 하위 agent worktree 는 바로 지워질 수 있다. 이름 없는 interactive 세션은 깨끗하면 종료할 때 worktree 와 브랜치를 자동으로 지운다. -p 실행은 정리하지 않는다."
    touches: []
    decides: [OQ10]
    source_kind: primary
    checked_at: "2026-12-09"
    version: {used: "레포에서 알 수 없음", latest: "2.1.340"}
    certainty: confirmed
  - url: "https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md"
    supports: both
    claim: "청소 관련 수정 이력. 2.1.98 'Fixed stale subagent worktree cleanup removing worktrees that contain untracked files'. 2.1.143 git worktree remove 가 실패하면 rm -rf 로 넘어가던 것 제거. 2.1.246 'Fixed the background retention sweep removing git worktrees under `.claude/worktrees/` that you created yourself'. 2.1.248 배경 worktree 세션의 checkout 을 cleanup 과 git worktree remove 가 건드리지 않게 함. 2.1.260 'Improved deleting a background session whose worktree has unpushed commits'. 2.1.311 하위 agent worktree 를 그 agent 가 띄운 배경 agent 가 쓰는 중에 지우던 것 수정. 2.1.330 다른 세션이 쓰는 worktree 를 ExitWorktree 가 지우던 것 수정. 2.1.334 'resuming an unchanged worktree dropping an unpushed commit'. 2.1.339 'Fixed worktrees being removed although work had just been saved in them'."
    touches: []
    decides: [OQ10]
    source_kind: primary
    checked_at: "2026-12-09"
    version: {used: "레포에서 알 수 없음", latest: "2.1.340"}
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/74719"
    supports: alternative
    claim: "'~v2.1.185-era' · macOS 보고. 설정 `\"worktree\": {\"cleanupPeriodDays\": 3}` 아래에서 cleanupPeriodDays sweep 이 더러운 agent-* worktree(되찾을 수 없음)와 push 안 된 커밋이 있는 detached agent-* worktree 를 지웠다. 문서의 '깨끗 · push 된 것만' 과 어긋난다는 보고다. maintainer 응답은 없다(needs-repro 표시만). 봇이 2026-09-02 not planned 로 닫았고, 수정 판은 연결되지 않았다. 'worktree.cleanupPeriodDays' 라는 키는 지금 문서의 worktree.* 키 목록(baseRef · bgIsolation · location · sparsePaths · symlinkDirectories)에 없어서 실제로 있는 키인지 확인하지 못했다."
    touches: []
    decides: [OQ10]
    source_kind: primary
    checked_at: "2026-12-09"
    version: {used: "레포에서 알 수 없음", latest: "2.1.340"}
    certainty: uncertain
  - url: "https://github.com/anthropics/claude-code/issues/96162"
    supports: alternative
    claim: "CLI 2.1.280 · desktop 2.2553.1 · macOS 보고. desktop 앱의 WorktreePool GC(reapUntrackedWorktreeDir) 가 앱 저장소에 없는 '<repo>/.claude/worktrees/' 의 worktree 를 지웠다. CLI 나 git worktree add 로 사용자가 만든 것이고, 일부는 쓰던 중이었다. 커밋 안 된 작업 · 추적 안 된 작업을 잃었고 브랜치는 남았다. 앱이 켜져 있는 동안 약 30분마다 돈다고 한다. cleanupPeriodDays 언급은 없다. 2026-09-24 completed 로 닫혔지만 수정 판은 적혀 있지 않다. 2026-09-27 다른 사용자가 재발을 보고했다."
    touches: []
    decides: [OQ10]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/46444"
    supports: alternative
    claim: "Windows desktop 보고(댓글에 2.1.140, macOS 재현 댓글도 있음). '.claude/worktrees/' 의 Claude 생성 worktree 가 커밋 안 된 10일치 작업과 함께 지워졌다. 기제는 '새 세션 시작 때' 또는 auto 모드 종료 정리로 지목됐고 cleanupPeriodDays 언급은 없다. maintainer 응답 없이 봇이 2026-07-22 not planned 로 닫았다."
    touches: []
    decides: [OQ10]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/issues/88255"
    supports: alternative
    claim: "macOS 보고, 판 미기재. '.claude/worktrees/' 의 깨끗하고 고유 커밋 없는 worktree 셋이 실행 중인 세션이 쓰는 도중 지워졌다(Bash 호출 중 cwd 소실). ~/.claude/.last-cleanup 이 약 15분마다 갱신됐다고 한다. 기제는 밝혀지지 않았고 cleanupPeriodDays 언급도 없다. 봇이 2026-10-12 not planned 로 닫았다."
    touches: []
    decides: [OQ10]
    source_kind: primary
    checked_at: "2026-12-09"
    certainty: confirmed
  - url: "https://github.com/anthropics/claude-code/releases"
    supports: current
    claim: "최신 릴리스는 v2.1.340(Latest, 12월 8일 게시). 그 앞은 v2.1.339(12월 7일), v2.1.337(12월 4일). 2.1.338 은 목록에 없다. 페이지에 연도는 표시되지 않는다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-09"
    version: {used: "레포에서 알 수 없음", latest: "2.1.340 (2026-12-08)"}
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md"
    anchor: "why_risky: \"Claude Code 는 대화 기록과 자동 메모리를 … 공식 수리는 없다(이슈가 'not planned' 로 닫혔다)."
    line: 383
    claim: "기록 · 메모리가 절대경로 키라 레포를 옮기면 조용히 안 보이고 공식 수리는 없다고 적었다. 1차 근거와 견주면 세 가지가 이 문장에 빠져 있다. (1) #71568 에서 maintainer 가 'slug 폴더를 새 이름으로 옮기기' 우회책을 공개로 냈다. (2) 공식 설정 autoMemoryDirectory(v2.1.74+)로 메모리 자리를 옛 폴더에 고정할 수 있다. (3) 자동 메모리 키는 '절대경로' 가 아니라 git 레포에서 나온다(문서). 세션 기록만 작업 경로 키다."
    touches: []
    decides: [OQ13]
  - id: RC2
    path: "docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md"
    anchor: "worktree 세션들도 본 checkout 키의 메모리를 쓴다 — worktree 키 폴더 45개 중 memory 가진 것 0"
    line: 529
    claim: "실측(worktree 키 폴더에는 memory 가 없음)은 공식 문서의 'all worktrees … share one auto memory directory'(v2.1.63+)와 맞는다."
    touches: []
    decides: [OQ13]
  - id: RC3
    path: "docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md"
    anchor: "`.claude/worktrees/` 밖에 `git worktree add` 로 만든 worktree 는 남겨 둔다."
    line: 255
    claim: "문서의 남기는 경우와 같다. 다만 '.claude/worktrees/' 안에 사용자가 만든 worktree 에 대해서는 두 가지가 더 있다. CHANGELOG 2.1.246 이 retention sweep 이 그것을 지우던 결함을 고쳤다. 그리고 desktop 앱 GC 가 그것을 지웠다는 보고(#96162, 닫힌 뒤 재발 보고)가 있다. 이 둘이 이 문장에는 없다."
    touches: []
    decides: [OQ10]
unanswered: "옛 slug 폴더를 새 slug 이름으로 심볼릭 링크했을 때(~/.claude/projects/<new> → <old>) 메모리가 읽히고 써지는지는 문서 · 이슈 · 실측 보고 어디에서도 찾지 못했다(#112052 의 쓰기 거부가 간접 위험 신호일 뿐). 공식 문서는 sweep 이 worktree 를 남기는 판별 표식(marker)을 설명하지 않고, 이를 말한 2차 미러 페이지는 404 라 열리지 않았다. claudeissues.com 은 열지 않았다. 대신 GitHub 이슈 · CHANGELOG 로 확인했다. 'ccmv' 이름의 도구는 seflue/ccmv 로 찾았지만 날짜와 확인한 Claude Code 판이 없어 유지 상태를 판단할 수 없다."
```

### 결정에 닿는 것
- **OQ13 (복사냐 연결이냐)** — 공식 문서에 있는 길과 이슈 · 제3자 도구에서 나온 길이 갈린다.
  - 공식 문서에 있는 연결 수단은 둘이다.
    - `autoMemoryDirectory`: 새 checkout 의 `.claude/settings.local.json` 에 옛 메모리 폴더의 절대경로를 둔다. trust 규칙을 따르고, `blockReadsOutsideWorkingDirectories` 가 켜져 있으면 막힌다.
    - `CLAUDE_CODE_PROJECT_DIR_NAME`: `CLAUDE_CONFIG_DIR` 를 함께 걸어야만 듣는다.
  - 이슈에 나온 수단은 둘이다.
    - slug 폴더 옮기기: maintainer 가 #71568 에서 낸 우회책이다.
    - 메모리 파일 복사: #72049 에 적힌 우회책이다.
  - 심볼릭 링크 연결은 실측 근거가 없다.
- **OQ10 (경로 키가 낡는 빈도)** — 경로를 지우는 주체가 여럿이다.
  - 종료 정리: 이름 없는 세션이고 worktree 가 깨끗하면 즉시 지운다.
  - 깨끗한 하위 agent worktree: 즉시 지울 수 있다.
  - cleanupPeriodDays sweep: 기본 30일이 지나면 지운다.
  - desktop 앱 GC: 약 30분 주기로 돈다는 보고가 있다.
  - 세션 기록 폴더도 30일 뒤 지워진다.
  - 문서와 달리 더러운 worktree · push 안 된 worktree · 사용자 worktree 를 지운 보고가 있다. 대부분 maintainer 답 없이 닫혔다. CHANGELOG 에는 2.1.98 · 2.1.246 · 2.1.260 · 2.1.334 · 2.1.339 같은 부분 수정이 이어진다.

관련 파일: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/hc-workspace-convention/docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md

Sources:
- [Manage sessions](https://code.claude.com/docs/en/sessions)
- [How Claude remembers your project](https://code.claude.com/docs/en/memory)
- [Explore the .claude directory](https://code.claude.com/docs/en/claude-directory)
- [Run parallel sessions with worktrees](https://code.claude.com/docs/en/worktrees)
- [Settings](https://code.claude.com/docs/en/settings)
- [CHANGELOG.md](https://raw.githubusercontent.com/anthropics/claude-code/main/CHANGELOG.md)
- [Releases](https://github.com/anthropics/claude-code/releases)
- [Issue #71568](https://github.com/anthropics/claude-code/issues/71568) · [#72049](https://github.com/anthropics/claude-code/issues/72049) · [#112052](https://github.com/anthropics/claude-code/issues/112052)
- [Issue #74719](https://github.com/anthropics/claude-code/issues/74719) · [#96162](https://github.com/anthropics/claude-code/issues/96162) · [#46444](https://github.com/anthropics/claude-code/issues/46444) · [#88255](https://github.com/anthropics/claude-code/issues/88255)
- [claude-repath](https://github.com/xPeiPeix/claude-repath) · [PyPI](https://pypi.org/project/claude-repath/) · [ccmv](https://github.com/seflue/ccmv) · [mvcp](https://github.com/plosson/mvcp) · [ccctl](https://github.com/crux/ccctl)

## R7

### 지금 이해
포화 판정 1 이 「아직 — 빈 곳 6개」라 빈 곳을 조사했다(묶음 4 본체 직접 · 묶음 5 레포 조사 + 바깥 조사 — 서로 기대지 않아 함께 띄움).
`[spec-distill] 포화 판정 1/5: 아직 — 빈 곳 6개, 다음: 귀속 층 · ## 자원 · PR 2 계획 입력 확인 · 조사 호출 5/60`
조사 호출 5/60 · 이 라운드 본체 직접 2(gh · git config 확인, 1차 자료 재확인)
- 확인 RC27 — 확인 — plugins/spec-distill/scripts/conductor_state.py#SECTIONS 자원 — 주장과 일치(43행)
- 확인 RC28 — 확인 — plugins/spec-distill/scripts/conductor_state.py#def machine_dir — 주장과 일치(95행)
- 확인 RC29 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def add_resource — 주장과 일치(경로 정규화 없이 split_cells 후 update — 871–873행)
- 확인 RC30 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_orphans — 주장과 일치(1032행)
- 확인 RC31 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_cleanup — 주장과 일치(함수는 951행에서 시작, 인용 비교는 972행)
- 확인 RC32 — 확인 — plugins/spec-distill/references/conductor-remote.md#자원 줄은 둘이다 — 주장과 일치(56행)
- 확인 RC33 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#띄운 뒤 적기 — 주장과 일치(102행)
- 확인 RC34 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#임시 폴더 — 주장과 일치(37행)
- 확인 RC35 — 확인 — plugins/spec-distill/scripts/conductor_sync.py#LEFT_KIND — 주장과 일치(71행)
- 확인 RC36 — 확인 — plugins/spec-distill/scripts/conductor_sync.py#hc ls --json --all — 주장과 일치(484행)
- 확인 RC37 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/plans/2026-12-09-tmp-cleanup-pr2-conductor.md#Task 4 cleanup --epic — 주장과 일치(107행 부근)
- 확인 RC38 — 확인 — (tmp-cleanup 작업 트리) docs/superpowers/plans/2026-12-09-tmp-cleanup-pr2-conductor.md#Task 6 결과가 알려 준 worktree 경로 — 주장과 일치(167행)
- 확인 RC39 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md#7. 인터페이스 — 주장과 일치(433행)
- 확인 RC40 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#--json — 주장과 일치(1506행)
- 확인 RC41 — 확인 — plugins/spec-distill/scripts/control_plane.py#def run_status — 주장과 일치(972행)
- 확인 RC42 — 확인 — plugins/spec-distill/scripts/conductor_state.py#show --roadmap — 주장과 일치(11행)
- 확인 RC43 — 확인 — plugins/spec-distill/scripts/conductor_branch.py#git config 는 읽는 꼴만 부른다 — 주장과 일치(137행)
- 확인 RC44 — 확인 — shared/settings/repo_defaults.py#USER_SETTINGS_FILE — 주장과 일치(41행 · USER_LAYER_KEYS 47행)
- 확인 RC45 — 확인 — shared/style/plain-language.md#질문 하나에 결정 하나 — 주장과 일치(5행)
- 확인 RC46 — 확인 — docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md#공식 수리는 없다 — 주장과 일치(그 위험 줄은 메모리 키를 「절대경로」로 적었으나 문서는 「git 레포에서 나온다」 · autoMemoryDirectory 공식 설정이 있다 — 위험 줄은 새 clone 이 다른 키를 갖는다는 점에서 유지)
- 확인 RC47 — 확인 — docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md#worktree 키 폴더 45개 — 주장과 일치
- 확인 RC48 — 확인 — docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.state.md#.claude/worktrees 밖에 git worktree add — 주장과 일치
- 웹 재확인(1차): code.claude.com/docs/en/memory — 「The `<project>` path is derived from the git repository, so all worktrees and subdirectories within the same repo share one auto memory directory」 · `autoMemoryDirectory` 「The value must be an absolute path or start with `~/`」 · 「It is read from any settings scope: user, project, local, policy, or `--settings`」 · blockReadsOutsideWorkingDirectories 이면 레포 설정이 고른 폴더에서 읽지도 쓰지도 않음

### 조사 7 — orchestrator · R8 · 묶음 6
- 이 Mac: `claude --version` → 2.1.340 (Claude Code) — 최신 릴리스와 같은 판
- 이 Mac: ~/.claude/.last-cleanup 마지막 갱신 12월 9일 17:36
- 레포: `git worktree list --porcelain` 의 worktree 156개 중 prunable 0
- 레포: 「git config 는 --get 꼴만 부른다」 가드는 shared/settings/repo_defaults.py 407행 — `git log -S` 로 처음 들어온 커밋 fef5b39fb(2026-10-21 「기본 브랜치 대조로 멈출 때 잡은 표지를 풀고, 상태줄 판정은 시간 예산 안에서 돈다」), a631523ae(12-06)가 shared 로 옮김 — 읽기 경로의 방어이고 「git config 쓰기 금지」 결정 문서는 찾지 않았다
- 이 Mac: `hc ls --json --all` → 터미널 28개(live 16 · finished 12), 항목 칸 address · agent · cwd · state · status · turn · where — 이 기계의 세션마다 작업 자리(cwd)와 끝남(state)이 네이티브로 나온다

## R8

### 지금 이해
`[spec-distill] 포화 판정 2/5: 아직 — 빈 곳 5개, 다음: autoMemoryDirectory 실측 · 조사 호출 6/60`
판정자는 묶음 5 가 OQ10 · OQ12 · OQ13 을 바꿨다고 보고 빈 곳 다섯을 냈다. 그중 본체가 싸게 볼 수 있는 셋을 바로 봤다(조사 7). 나머지 둘(메모리 연결 실측 · 귀속 층 두 안 재대조)은 사용자가 설계 · 구현 때로 미룬 세부(S12 · S15 · S16)에 든다. 레포 근거로 해결된 OQ7 의 「뿌리는 git config 키」 부분이 흔들린다 — devbrew 는 git config 를 읽기만 하고, 기계 전체 값을 두는 자리는 지금 사용자 설정 devbrew.md 하나다(RC43 · RC44).
조사 호출 5/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ12(이어서) · OQ7 일부: 뿌리를 git config 전역 키에 두는가, devbrew 사용자 설정에 두는가 · 추천: git config 전역 키
(포화 판정 2 「아직」 뒤 진행) · 추천: 멈추고 brief 로

### 질문
(경로 b) 이 기계의 workspace 뿌리(~/workspace)를 어디에 적을까요? 「git config 전역 키」 — ghq 처럼 · 사람도 다른 도구도 바로 앎 · devbrew 가 처음으로 사용자 git 설정에 씀 / 「devbrew 사용자 설정」 — ~/.claude/devbrew.md 에 키 하나 · devbrew 밖 도구는 모름
(경로 b) 조사를 멈추고 brief 를 쓸까요? 「멈추고 brief 로」 — 남은 셋은 열린 질문으로 / 「한 번 더 조사」

### 답
→ S17 · S18

## R9

### 지금 이해
conductor-hc-leverage 세션(t84)이 알려 왔다 — 사용자 결정으로 그 일(지휘자가 사용량을 보고 보낼 기계 · 계정을 고르는 방식)을 접었고 브랜치와 기록을 지웠다. intent-sync 에서 「다른 기계를 쓰는 판단은 그 세션이 맡는다」로 확인한 나눔의 상대가 없어졌다. 사용자가 「그냥 없던일로 하자」(S19)라고 해 지울 범위를 물었고, 답은 「저쪽 세션에서 하던일 다른 기계 사용 시점 판단」(S20)이다 — 이 일 전체가 아니라 다른 기계를 언제 쓸지 판단하는 일을 없던 일로 하고, 이 일은 그것을 넘겨받지 않는다. 그 세션과 맞출 일도 없어졌다.
조사 호출 5/60 · 이 라운드 본체 직접 0

### 다음 결정
(분해 판단 뒤 · brief 작성 중 받은 말) 지울 범위 · 추천: 없음 — 무엇을 지울지는 사용자 몫

### 질문
(경로 b) hc 작업 자리 약속 일을 없던 일로 할 때 무엇까지 지울까요? 「전부 지운다」 — 워크트리 · 브랜치 · 커밋 · 상태 파일 · 임시 폴더 / 「멈추기만 한다」 — 지금 상태 그대로 둔다

### 답
→ S19 · S20
