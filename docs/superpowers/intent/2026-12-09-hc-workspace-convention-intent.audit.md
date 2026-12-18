---
type: intent-seed-audit
payload: 2026-12-09-hc-workspace-convention-intent.md
created_at: 2026-12-09
session_id: f80ca2f0-08a1-4f9d-aba6-ad5452529b5e
source: spec-distill intent-sync
---

# hc workspace convention — Intent Seed Audit

> 순수 텔레메트리 — 다음 세션의 첫 턴 `/spec-distill:context-build @<seed 경로>` 가 가리키는 것은 payload(seed)
> 파일이고, 여기에는 확산·압축이 어떻게 진행됐는지의 과정 기록만 남는다. payload 의 `audit_file`
> 이 이 파일을 가리킨다.

## 1. 원문

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09

hc 어느 폴더에서 작업해야하는지 사용자에게 묻지 않음 hc 다른 머신이나 서버 잘 사용안하는거 같음
그리고 worktree나 작업관련해 만드는 자리를 한 곳으로 정함 workspace같은거, 서버 곳곳에 흩어져 있으면 정리도 어렵고 관리도 어려움, 위치의 경우 특정 위치로 한정하라는게 아니라 경로를 알 수 있게 하라는거야 각각 네이티브하게 지정된 위치(예를 들어 .claude) 같은곳에 잘 위치했음 좋겠는거지 작업은 workspace 폴더 아래서 했음 좋겠는거고 이렇게 위치를 제약하는게 아니라 약속을 하는거야

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09 · 라운드 1 의 답

위 말들이 제약이 될까 해서 이야기하는데 쓰면 좋으면 썼음 좋겠어 단순히

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09 · 라운드 2 의 답

2, 다만 거두는 방식의 경우 지금 이슈를 잡아 돌고 있는 세션도 있고 기존에 만든거도 있으니 잘 사용해서 갈라지지 않게 해줘 하나를 잘 만들라는거야 

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09 · 라운드 2 의 답

1, 다만 거기서 더 개선할 부분 개선 이어서 하라하고 

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09 · 라운드 3 의 답

2, 지휘자 밖에서 다른 기계를 쓰는거 등 그 세션에서 하라고 해 devbrew 전체 몸에 대해서, 너는 너의 일에 집중하자 그리고 같이 계속 소통해서 맞추고 

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-09 · 라운드 3 의 답

1, 놓치지 않기 위함이야 누수 수리에서 이슈 하나 올렸자나 거기서는 지우는쪽을 고쳤을 거고 우리는 그 위치를 잊는쪽을 고치는거야 그리고 E2의 대시보드의 경우는 그거를 보여주는쪽까지 포함해서 그리고 더 성능 높은 모델이 기안을 하는거고 

## 2. 질문 전체

### 라운드 1

- 물은 것: 작업 자리 약속(workspace)을 누가 지켜야 하나요?
  - 선택지: devbrew 전체 / 지휘자만 / devbrew 밖까지
  - 당신이 답한 것 (라벨): devbrew 전체
- 물은 것: hc 로 세션을 띄울 때 어느 폴더에서 일할지 언제 물어야 하나요? (지금 지휘 문서는 「다시 묻지 않고 같은 경로로 간다」)
  - 선택지: 모를 때 한 번 / 띄울 때마다 / 새 기계 · 새 레포일 때
  - 당신이 답한 것 (라벨): 모를 때 한 번
- 물은 것: 「hc 가 다른 머신이나 서버를 잘 안 쓴다」는 어떤 장면인가요? 바라는 동작에 가까운 것을 모두 고르세요.
  - 선택지: 기계를 묻지 않는다 / 먼저 권하지 않는다 / 말해도 이 기계에서 돈다
  - 당신이 답한 것 (라벨 · 적음): 기계를 묻지 않는다, 먼저 권하지 않는다, 말해도 이 기계에서 돈다, 위 말들이 제약이 될까 해서 이야기하는데 쓰면 좋으면 썼음 좋겠어 단순히
- 물은 것: workspace 폴더에는 무엇을 두나요? (워크트리 · 상태처럼 도구가 정한 자리는 그대로 둔다는 전제)
  - 선택지: 레포들을 둔다 / 레포 밖 작업물도
  - 당신이 답한 것 (라벨): 레포들을 둔다

### 라운드 2

- 확인 질문: 라운드 1 의 풀이
  - 내가 읽은 것: 「작업 자리 약속은 지휘자뿐 아니라 hc 로 세션을 띄우는 devbrew 의 모든 skill 이 따른다.」 — 고름
  - 내가 읽은 것: 「그 기계의 workspace 자리가 기록에 없을 때만 사용자에게 묻고, 답을 기록해 다음부터는 묻지 않고 그 자리로 간다.」 — 고름
  - 내가 읽은 것: 「다른 기계는 쓰는 것이 이로울 때 쓰라는 뜻이고, 기계를 묻고 · 권하고 · 말한 기계에서 끝내는 것은 예시이지 매번 거쳐야 할 절차가 아니다.」 — 고름
  - 내가 읽은 것: 「기계마다 workspace 뿌리 아래에 레포를 두고, 워크트리 · 상태 같은 레포 안의 자리는 도구가 정한 곳(.claude)에 그대로 둔다.」 — 고름
- 물은 것: hc 로 다른 기계에 띄우려는데 그 기계의 workspace 에 이 레포가 없으면 어떻게 할까요? (지금 지휘 문서는 멈추고 알린다)
  - 선택지: 받아 온다 / 묻고 받는다 / 멈추고 알린다
  - 당신이 답한 것 (라벨): 묻고 받는다
- 물은 것: 이번 일에 「정리 · 관리」까지 넣을까요?
  - 선택지: 약속까지만 / 거두기까지
  - 당신이 답한 것 (적음): 2, 다만 거두는 방식의 경우 지금 이슈를 잡아 돌고 있는 세션도 있고 기존에 만든거도 있으니 잘 사용해서 갈라지지 않게 해줘 하나를 잘 만들라는거야
- 물은 것: artifact-dashboard 로드맵의 E2(herdr 필수화, 시작 전)가 이 일이 고칠 지휘 문서를 맡고 있습니다. 이 일을 어떻게 둘까요?
  - 선택지: 따로 간다 / E2 에 합친다
  - 당신이 답한 것 (적음): 1, 다만 거기서 더 개선할 부분 개선 이어서 하라하고

### 라운드 3

- 확인 질문: 라운드 2 의 풀이
  - 내가 읽은 것: 「다른 기계의 workspace 에 레포가 없으면 그 기계의 workspace 에 받아 올지 한 번 물어, 승낙하면 받아 온 뒤 띄운다.」 — 고름
  - 내가 읽은 것: 「거두기까지 이번 일에 넣되, 새 정리 장치를 따로 만들지 않고 도는 정리 수리(#392 · #393)와 기존 정리 장치를 이어 써서 거두는 길이 하나가 되게 한다.」 — 고름
  - 내가 읽은 것: 「이 일은 E2 와 따로 가고, E2 에는 이 일이 끝난 자리에서 더 고칠 것을 이어서 고치라고 넘긴다.」 — 고름
- 물은 것: 오늘 다른 세션의 「지휘자 hc 활용」 회의가 「지휘자가 스스로 어느 머신에 보낼지 고른다」를 정했습니다. 이 일은 「다른 기계를 쓰면 좋으면 쓴다」를 어디까지 맡을까요?
  - 선택지: devbrew 전체 몫 / 자리만
  - 당신이 답한 것 (적음): 2, 지휘자 밖에서 다른 기계를 쓰는거 등 그 세션에서 하라고 해 devbrew 전체 몸에 대해서, 너는 너의 일에 집중하자 그리고 같이 계속 소통해서 맞추고
- 물은 것: 워크트리 안에서 또 워크트리를 만들면 지금은 그 안의 .claude/worktrees 에 생깁니다(예: artifact-dashboard 안의 status-board-skeleton). 이것을 어떻게 할까요?
  - 선택지: 본 레포 한 곳으로 / 도구 기본대로
  - 당신이 답한 것 (라벨): 도구 기본대로
- 물은 것: 「경로를 알 수 있게」는 누가 알아야 하나요?
  - 선택지: 나와 에이전트 / 에이전트만
  - 당신이 답한 것 (적음): 1, 놓치지 않기 위함이야 누수 수리에서 이슈 하나 올렸자나 거기서는 지우는쪽을 고쳤을 거고 우리는 그 위치를 잊는쪽을 고치는거야 그리고 E2의 대시보드의 경우는 그거를 보여주는쪽까지 포함해서 그리고 더 성능 높은 모델이 기안을 하는거고

### 라운드 4

- 확인 질문: 라운드 3 의 풀이
  - 내가 읽은 것: 「다른 기계를 쓰는 판단은 지휘자 밖(devbrew 전체 몫)까지 지휘자 hc 활용 세션이 맡고, 이 일은 작업 자리 약속에 집중하며 그 세션과 계속 소통해 맞춘다.」 — 고름
  - 내가 읽은 것: 「워크트리 안의 워크트리는 도구 기본대로 그 안에 두고, 어디 있는지 기록으로 알게 해 거둘 때 중첩까지 따라간다.」 — 고름
  - 내가 읽은 것: 「경로는 사용자와 에이전트가 함께 알 수 있게 하고, 목적은 자리를 놓치지 않는 것이다 — 누수 수리가 지우는 쪽을 고쳤다면 이 일은 자리를 잊는 쪽을 고친다.」 — 고름
  - 내가 읽은 것: 「기록된 자리를 화면에 보여 주는 일은 artifact-dashboard 로드맵의 대시보드 쪽이 맡고, 그쪽 설계는 더 성능 높은 모델이 기안한다.」 — 고름

## 3. 긴 초안

D1. 문제 — hc 로 세션을 띄울 때 어느 폴더에서 일할지 사용자에게 묻지 않는다. 지휘자의 다른 서버 지시서(plugins/spec-distill/references/conductor-remote.md `## 자리`)가 「사용자가 말하지 않았으면 다시 묻지 않고 같은 경로로 간다」 · 레포가 없으면 멈춘다고 정해 둔 것이 그 행동의 근거다. 그 지시서는 「서버가 붙은 환경에서 돌려 보지 않았다」고 스스로 적는다.

D2. 문제 — 워크트리와 작업 자리가 흩어져 정리 · 관리가 어렵다. 2026-12-09 이 레포의 `git worktree list` 는 153줄이고 워크트리 안의 워크트리(중첩)도 여럿이다. 위치 규칙이 레포 안 `.claude/worktrees/`(repo_defaults.WORKTREE_HOME) · 상태 `.claude/spec-distill/` · 백업 `~/.claude/sdd-mirror/` · 다른 서버 「같은 경로」 로 흩어져 있다.

D3. 성격 — 위치를 막는 규칙(제약)이 아니라 「경로를 알 수 있게 하는」 약속이다(원문). 도구가 원래 정한 자리(.claude 등)는 그대로 쓰고, 작업은 workspace 폴더 아래에서 한다(원문).

D4. 범위 — 작업 자리 약속은 지휘자뿐 아니라 hc 로 세션을 띄우는 devbrew 의 모든 skill 이 따른다. (라운드 1 · 풀이 1 확인)

D5. 묻는 때 — 그 기계의 workspace 자리가 기록에 없을 때만 사용자에게 묻고, 답을 기록해 다음부터는 묻지 않고 그 자리로 간다. (풀이 2 확인) 지시서의 「다시 묻지 않고 같은 경로로 간다」 가 이것으로 바뀐다(추론).

D6. 다른 기계 — 다른 기계는 쓰는 것이 이로울 때 쓰라는 뜻이고, 기계를 묻고 · 권하고 · 말한 기계에서 끝내는 것은 예시이지 매번 거쳐야 할 절차가 아니다. (풀이 3 확인) 그리고 다른 기계를 쓰는 판단은 지휘자 밖(devbrew 전체 몫)까지 지휘자 hc 활용 세션이 맡고, 이 일은 작업 자리 약속에 집중하며 그 세션과 계속 소통해 맞춘다. (풀이 8 확인) 그 세션(브랜치 feature/conductor-hc-leverage, 같은 날 intent-sync 중, 이미 「지휘자가 스스로 어느 머신 · 어느 담당자에게 보낼지 고른다」 · 「행동 양식을 제약하거나 모델 성능을 떨어트리지 않는다」 를 정함)에는 2026-12-09 이 세션에서 hc send 로 사용자 지시를 전했다. 같은 날 그 세션(t84)이 답해 왔다 — 사용자가 그 세션에서도 직접 확인했고, 사용량(요금제 한도는 계정 단위 · 담당자별 소모)을 보고 어느 기계 · 어느 담당자에게 보낼지 고르는 판단을 지휘자 밖 devbrew 전체로 넓혀 그쪽이 맡으며, 작업 자리 약속(workspace 뿌리 · 레포 받아 오기 · 자리 기록 · 거두기)은 이쪽 몫으로 둔다. 그쪽 기록은 conductor-hc-leverage 워크트리의 docs/superpowers/intent/2026-12-09-conductor-hc-leverage-intent.audit.md.

D7. 자리 모양 — 기계마다 workspace 뿌리 아래에 레포를 두고, 워크트리 · 상태 같은 레포 안의 자리는 도구가 정한 곳(.claude)에 그대로 둔다. (풀이 4 확인) 레포 밖 작업물(임시 · 백업 · 시안)을 workspace 로 옮기는 안은 고르지 않았다.

D8. 레포가 없을 때 — 다른 기계의 workspace 에 레포가 없으면 그 기계의 workspace 에 받아 올지 한 번 물어, 승낙하면 받아 온 뒤 띄운다. (풀이 5 확인) 지시서의 「레포를 받아 오지 않고 멈춘다」 가 바뀐다(추론).

D9. 중첩 — 워크트리 안의 워크트리는 도구 기본대로 그 안에 두고, 어디 있는지 기록으로 알게 해 거둘 때 중첩까지 따라간다. (풀이 9 확인)

D10. 거두기 — 거두기까지 이번 일에 넣되, 새 정리 장치를 따로 만들지 않고 도는 정리 수리(#392 · #393)와 기존 정리 장치를 이어 써서 거두는 길이 하나가 되게 한다. (풀이 6 확인) 도는 정리 수리 = 브랜치 fix/tmp-cleanup-leaks(설계 2026-12-09-tmp-cleanup-leaks-design.md, PR 1 커밋까지). 그 설계는 G5(에픽 머지 때 일꾼 자원 지우기) · G6(격리 하위 agent 가 돌아오면 그 worktree 치우기)를 하고, Non-goals 에 「worktree 를 만드는 자리를 한 곳으로 모으기 · 중첩 금지」 · 「roadmap-status 에 남은 worktree · 폴더 크기 보이기」 · 「이미 쌓인 것 지우기」 를 둔다. 기존 정리 장치 = shared/gc/gc_common.py(TTL-GC 공통 조각) · conductor_ledger.py cleanup · cleanup-check · ledger_sweep.py · conductor-remote.md `## 적기와 거두기`.

D11. 역할 나눔 — 경로는 사용자와 에이전트가 함께 알 수 있게 하고, 목적은 자리를 놓치지 않는 것이다 — 누수 수리가 지우는 쪽을 고쳤다면 이 일은 자리를 잊는 쪽을 고친다. (풀이 10 확인)

D12. 보이기 — 기록된 자리를 화면에 보여 주는 일은 artifact-dashboard 로드맵의 대시보드 쪽이 맡고, 그쪽 설계는 더 성능 높은 모델이 기안한다. (풀이 11 확인) 사용자는 그것을 「E2의 대시보드」 라 불렀다 — 그 로드맵에서 현황 화면은 E1(feature/status-board-skeleton, 진행 중), herdr 필수화는 E2(시작 전)다.

D13. E2 와의 관계 — 이 일은 E2 와 따로 가고, E2 에는 이 일이 끝난 자리에서 더 고칠 것을 이어서 고치라고 넘긴다. (풀이 7 확인) E2 경로 예약에 conductor-dispatch.md 가 있다 — 같은 파일을 고치므로 먼저 끝난 쪽에 맞춘다.

D14. 열린 것(하류가 정함) — workspace 뿌리의 기본 이름(예: ~/workspace), 기록 파일의 자리 · 꼴, 사람이 보는 한 곳(목록인지 명령인지), 기계마다 기록을 어디 두는지, 받아 오기 명령.

D15. 사실 — 이 Mac 의 `hc machine ls` 는 2026-12-09 비어 있다. hc 0.1.23. 원격 경로는 `--cwd` 없으면 그 기계의 홈에서 시작한다(hc --skill).

### 이름 조회

없음

## seed 에서 덜어 낸 것

| 항목 | 기준 | 원문 위치 | 되살림 |
|---|---|---|---|
| 흩어진 위치 규칙의 열거(.claude/worktrees · .claude/spec-distill · ~/.claude/sdd-mirror · 다른 서버 「같은 경로」) | 읽으면 아는 것 | `## 3` D2 | |
| 레포 밖 작업물(임시 · 백업 · 시안)을 workspace 로 옮기는 안은 고르지 않았다 | 자명(확인된 자리 모양 문장에 담김) | `## 2` 라운드 1 넷째 질문 · `## 3` D7 | |
| 기존 정리 장치 목록(shared/gc/gc_common.py · conductor_ledger.py cleanup · cleanup-check · ledger_sweep.py · 다른 서버 지시서의 적기와 거두기) | 읽으면 아는 것 | `## 3` D10 | |
| E2 와 같은 파일을 고치면 먼저 끝난 쪽에 맞춘다 | 상시 규칙 · 과정 | `## 3` D13 | |
| 사용량으로 기계 · 담당자를 고르는 판단의 세부(요금제 한도는 계정 단위 · 담당자별 소모) | 하류가 정할 것(다른 세션 몫) | `## 3` D6 | |
| 현황 화면 에픽의 브랜치 이름(feature/status-board-skeleton) | 읽으면 아는 것 | `## 3` D12 | |
| hc 판(0.1.23) · 원격 경로는 --cwd 없으면 홈에서 시작 | 읽으면 아는 것 | `## 3` D15 | |
| 다른 세션의 기록 파일 경로 | 쓰지 말 것(출처 링크) | `## 3` D6 | |

## 4. 비평과 냉독

### 라운드 1 — 탐지 1 (doc-critic)

> ```docreview-layer1
> - ref: c1
>   layer: 1
>   category: unfounded_addition
>   anchor: "#__doc__"
>   disposition: fix
>   summary: "초안이 정리 수리가 하지 않는다고 적은 일 셋을 늘어놓고 「그 경계에서 이어 붙인다」고 했다. 그 셋 가운데 「워크트리 자리를 한 곳으로 모으는 것」이 있어서, 사용자가 고르지 않은 일(자리를 한 곳으로 모으기)을 이 일이 맡는다고 읽힌다."
>   edit_scope: "#__doc__"
>   evidence: "초안: 「그 설계는 … 워크트리 자리를 한 곳으로 모으는 것 · 남은 워크트리를 보이는 것 · 이미 쌓인 것을 지우는 것은 하지 않는다고 적었다. 그 경계에서 이어 붙이고, 두 갈래로 갈라지는 정리 길을 만들지 않는다.」 / 원문: 「위치의 경우 특정 위치로 한정하라는게 아니라 경로를 알 수 있게 하라는거야」 · 「이렇게 위치를 제약하는게 아니라 약속을 하는거야」 / 라운드 3 답: 「도구 기본대로」(「본 레포 한 곳으로」는 고르지 않음)"
>   replacement: "경계 문장을 좁힌다. 예: 「그 경계에서 남은 워크트리를 보이는 것 · 이미 쌓인 것을 거두는 것을 이어 붙이되, 워크트리 자리를 한 곳으로 모으지는 않는다(자리는 도구 기본대로 두고 기록으로 안다).」"
>   if_unfixed: "다음 단계가 이 문장을 정리 수리에서 빠진 일을 모두 넘겨받으라는 뜻으로 읽고, 워크트리를 한 곳으로 옮기거나 모으는 장치를 설계할 수 있다. 사용자가 두 번 물리친 「위치를 막는 규칙」이 그렇게 되살아난다."
> ```
>
> ```docreview-layer2
> []
> ```
>
> 참고: 확인했지만 지적으로 올리지 않은 것들이다.
> - 「(사용자 확인)」이 붙은 문장 열한 개를 하나씩 대조했다. 모두 audit `## 2. 질문 전체` 라운드 2–4 의 「고름」 풀이와 글자 그대로 맞는다.
> - 「이 나눔을 그쪽에서도 사용자가 확인했다」는 ground truth 밖의 주장이다. 그래서 상대 세션의 audit 을 직접 열어 보았다. 90–92줄에 「devbrew 전체로 넓힘」을 사용자가 고른 기록이 있어 사실로 확인했다(/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/conductor-hc-leverage/docs/superpowers/intent/2026-12-09-conductor-hc-leverage-intent.audit.md).
> - 아래 셋은 초안의 「다시 검증할 것」 절에 이미 밝혀져 있어 따로 올리지 않았다.
>   - 「#392 · #393」이 사용자가 말한 「이슈 하나」와 같은지 확인하지 않았다는 점
>   - 「E2의 대시보드」를 「artifact-dashboard 로드맵의 대시보드 쪽」으로 바꿔 쓴 점
>   - 지휘자 지시서의 「다시 묻지 않고 같은 경로로」와 「레포가 없으면 멈춤」이 이 약속으로 바뀐다는 것이 추론이라는 점
> - 빠진 것은 없다. 원문의 요구(폴더를 묻지 않음 · 다른 기계를 잘 안 씀 · 작업은 workspace 아래 · 도구가 정한 자리 · 위치를 막지 않음 · 거두는 길은 하나로 · E2 와 따로 가되 이어서 고치게 넘김 · 다른 세션과 나눔과 소통 · 자리를 잊지 않음 · 대시보드와 더 성능 높은 모델의 기안)는 모두 seed 에 들어 있다.

### 라운드 1 — codex

> findings: []
> meta:
>   codex_failed: true
>   reason: exit_nonzero
>   exit_code: 1
>   stderr_kind: quota

### 라운드 1 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts:
>   - f: f1
>     verdict: confirm
> added: []
> ```
>
> f1 은 실제 결함으로 확정했습니다. 처분은 fix 그대로 두었습니다.
> - **문제의 문장:** 초안은 정리 수리가 하지 않는 일 셋을 늘어놓고 곧바로 「그 경계에서 이어 붙이고」라고 씁니다. 셋 가운데 「워크트리 자리를 한 곳으로 모으는 것」이 들어 있어서, 이 일이 그것까지 넘겨받는다고 읽힙니다.
> - **원문과 어긋나는 점:** 사용자는 처음 글에서 「특정 위치로 한정하라는게 아니라 경로를 알 수 있게」, 「위치를 제약하는게 아니라 약속을 하는거야」라고 했습니다. 라운드 3 에서도 「본 레포 한 곳으로」가 아니라 「도구 기본대로」를 골랐습니다.
> - **처분을 그대로 둔 이유:** 초안의 다른 문장(「도구가 원래 정한 자리는 그대로 쓰고」, 「위치를 막는 장치로 만들지 마라」)이 어긋남을 어느 정도 누그러뜨립니다. 그래도 이 문장만 따로 떼어 읽으면 다음 단계가 모으기 장치를 설계할 수 있습니다. 같은 문장 안에서 범위만 좁히면 고쳐지는 일이라, 사용자에게 물을 일(decide/ask)로 올리지 않았습니다.
>
> 놓친 결함을 찾으려고 다음을 살폈고, 새로 낼 것은 없었습니다.
> - **(사용자 확인) 문장 11개:** 모두 질문 기록의 「고름」 풀이와 맞습니다.
> - **사용자 원문의 요구:** 빠진 것이 없습니다(묻지 않음, 다른 기계를 쓰지 않음, workspace, 거두기, 보여 주기).
> - **꼬리표 없는 문장 하나:** 「이 나눔을 그쪽에서도 사용자가 확인했다」는 이 문서의 원문만으로는 확인할 수 없습니다. 다만 같은 나눔을 사용자가 라운드 3 에서 직접 확인했으므로 새로 생기는 위험이 없다고 보고 넘어갔습니다.
>
> diff 는 받지 않아서, 이번 변경이 이 결함을 들여왔는지는 따지지 않았습니다.

### 라운드 2 — 탐지 1 (doc-critic)

> ```docreview-layer1
> - ref: c1
>   layer: 1
>   category: premature_closure
>   anchor: "#__doc__"
>   disposition: fix
>   summary: "초안은 정리 일을 어떻게 나눌지 저자가 정한 대로 이미 확정된 것처럼 쓴다. 이 일이 남은 워크트리 보이기와 이미 쌓인 것 거두기를 맡는다고 적었는데, 누수 수리 설계는 쌓인 것 정리를 머지 뒤 자기 쪽에서 하겠다고 미뤄 두었다. 이 사실이 초안에서 빠져 있어, 정리 길이 두 갈래로 갈라질 수 있다."
>   edit_scope: "#__doc__"
>   evidence: "초안: 「그 설계는 … 남은 워크트리를 보이는 것 · 이미 쌓인 것을 지우는 것은 하지 않는다고 적었다. 그 경계에서 남은 워크트리를 보이는 것 · 이미 쌓인 것을 거두는 것을 이어 붙이되」 — 이 문장에는 (사용자 확인)이 없다. 사용자 원문: 「잘 사용해서 갈라지지 않게 해줘 하나를 잘 만들라는거야」. 리포에서 확인한 것: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/tmp-cleanup/docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md 의 48행 Non-goals 「이미 쌓인 것(…)을 지우기. 머지 뒤 따로 보이고 확인받아 지운다.」, 227행 미룸 「이미 쌓인 것 정리 — 머지 뒤 사용자에게 수 · 크기를 보이고 확인받아 지운다.」, 228행 「worktree 자리 통일 · 중첩 금지 · 읽기 화면에 보이기 — 이번 정리로 다시 쌓이면 새 이슈로.」"
>   replacement: "나눔 문장을 지금 읽은 경계로 바꿔 적는다. 누수 수리 설계는 쌓인 것 정리를 머지 뒤 자기 쪽에서 하겠다고 미뤄 두었고, 보이기는 다시 쌓이면 새 이슈로 넘긴다고 적었다는 사실을 함께 싣는다. 그리고 「이 일이 무엇을 이어받을지는 그 브랜치의 지금 모습과 맞춰 정한다. 정리 길은 하나여야 한다」로 열어 둔다."
>   if_unfixed: "하류는 이 일이 이미 쌓인 것까지 거둔다고 읽고 거두는 장치를 만든다. 누수 수리 쪽도 머지 뒤 따로 보이고 지우는 일을 하므로, 정리 길이 둘로 갈라진다. 사용자가 막아 달라고 한 바로 그 결과다."
> ```
>
> ```docreview-layer2
> []
> ```
>
> 참고(처분 없음, 확인만 함):
> - 다른 세션이 이 나눔을 그쪽에서도 확인했다는 초안의 주장은 리포 근거가 있다. /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/conductor-hc-leverage/docs/superpowers/intent/2026-12-09-conductor-hc-leverage-intent.audit.md 의 98행과 114행에 「고름」과 「이 세션에서 직접 확인받았다」가 있다.
> - (사용자 확인)이 붙은 문장 11개는 모두 라운드 2·3·4 의 「고름」 풀이에서 찾았다.
> - 사용자 원문의 요구는 모두 초안에 담겨 있다. 폴더를 묻지 않는 문제, 다른 기계를 잘 안 쓰는 문제, 위치를 막지 않는 약속, 하나로 거두기, E2 와 따로 가며 이어서 고치게 넘기기, 다른 세션에 맡기고 서로 소통하기, 잊는 쪽 고치기, 대시보드 보이기, 더 성능 높은 모델의 기안이 그것이다.
> - 이전 라운드 지적(3720b2b7#r1.1)은 내용을 받지 못해 supersedes 를 달지 않았다.

### 라운드 2 — codex

> findings: []
> meta:
>   codex_failed: true
>   reason: exit_nonzero
>   exit_code: 1
>   stderr_kind: quota

### 라운드 2 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts:
>   - f: f1
>     verdict: confirm
> added: []
> ```
>
> f1 은 실재하는 결함이라 확인했다. 처분은 `fix` 그대로 두고 올리지 않았다.
>
> **설계 문서에서 확인한 것** (/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/tmp-cleanup/docs/superpowers/specs/2026-12-09-tmp-cleanup-leaks-design.md)
> - 48행 Non-goals: 「이미 쌓인 것(…)을 지우기. 머지 뒤 따로 보이고 확인받아 지운다.」
> - 227행: 「이미 쌓인 것 정리 — 머지 뒤 사용자에게 수 · 크기를 보이고 확인받아 지운다.」
> - 228행: 「worktree 자리 통일 · 중첩 금지 · 읽기 화면에 보이기 — 이번 정리로 다시 쌓이면 새 이슈로.」
>
> **확인한 이유**
> - 초안은 그 설계가 남은 워크트리 보이기와 이미 쌓인 것 지우기를 「하지 않는다고 적었다」고만 옮겼다. 그런데 설계는 쌓인 것 정리를 머지 뒤로 미뤄 두었을 뿐이다. 초안은 이 미룸을 빼고 옮겼다.
> - 그 위에서 초안은 「이어 붙이되」라고 이 일이 맡을 몫을 정해 버린다. 이 나눔 문장에는 (사용자 확인)이 없다.
> - 사용자 원문은 「갈라지지 않게 … 하나를 잘 만들라」였다. 나눔의 세부는 열어 둔 것이다. 그러니 초안이 사용자가 열어 둔 것을 미리 닫았다고 본다.
> - 초안 끝의 「다시 검증할 것」에 「이음매는 그 브랜치의 지금 모습으로 다시 봐야 한다」는 문장이 있다. 하지만 이 문장이 본문의 확정된 나눔과 옮기다 빠진 사실을 바로잡지는 못한다.
> - 받은 `<diff>` 가 없어서 「이 변경이 도입했는가」는 따지지 않았다.
>
> **추가 finding 은 없다**
> - 본문에서 (사용자 확인)이 붙은 문장은 모두 질문 기록에서 「고름」 풀이와 맞는다.
> - 「이 나눔을 그쪽에서도 사용자가 확인했다」는 문장은 원문 줄에 근거가 없다. 다만 요구가 아니라 다른 세션 상황을 전하는 문장이라 따로 내지 않았다.

### 라운드 3 — 탐지 1 (doc-critic)

> ```docreview-layer1
> []
> ```
>
> ```docreview-layer2
> []
> ```
>
> I found nothing to flag in either layer.
>
> **Checks I made (layer 1)**
> - **"(사용자 확인)" sentences:** All 11 match a line the user picked (marked 「고름」) in rounds 2 to 4 of the question record. That includes the clauses in parentheses, such as "(.claude)" and "(#392 · #393)". So none of them is a guess written up as the user's decision.
> - **The sentence with no "(사용자 확인)" mark:** The draft says "이 나눔을 그쪽에서도 사용자가 확인했다". The user's text here does not support it. The other session's audit file does, as I read the earlier reviewers' notes in this session's audit (/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/hc-workspace-convention/docs/superpowers/intent/2026-12-09-hc-workspace-convention-intent.audit.md, lines 172 and 229). The draft uses the sentence to report another session's status, not to add a requirement. So it is not an unfounded addition.
> - **Open choices:**
>   - The draft keeps these explicitly open: the root folder's default name, where and in what form the record lives, and list versus command.
>   - It also keeps open which part of the ongoing cleanup fix this work takes over. The draft says this is decided against that branch's current state. The earlier finding (that the draft had already decided this work's share) is no longer in the current draft.
> - **Examples turned into requirements:**
>   - The user's "workspace같은거" stays an example, because the name is left undecided.
>   - The user's "(예를 들어 .claude)" appears in the picked line exactly as the draft has it.
>   - The three machine behaviours are written as examples, not as steps to follow every time. That matches what the user wrote: "쓰면 좋으면 썼음 좋겠어 단순히".
> - **Omissions:** Every requirement in the user's text appears in the draft. That covers the original two messages and each written-in answer from rounds 2 and 3. I checked each one:
>   - not asking which folder
>   - rarely using other machines
>   - work under workspace
>   - tools' own default locations
>   - no location limits
>   - a single cleanup path
>   - going separately from E2 while handing improvements on
>   - splitting work with the other session and keeping in touch
>   - not losing track of locations
>   - the dashboard, drafted by a stronger model
>
>   The removed-items table hides no requirement.
> - **Considered and not raised:** The phrase "사람이 보는 한 곳" in the closing paragraph is not in the user's text. But that paragraph leaves it undecided, says to research and propose, and says not to build a location-limiting device. So I did not count it as an open choice being closed.
>
> **Layer 2:** The profile has no layer 2 items, so that block is empty.
>
> None of my findings replaces an earlier one (no supersedes), and none conflicts with the decision record (no contradicts).

### 라운드 3 — codex

> findings: []
> meta:
>   codex_failed: true
>   reason: exit_nonzero
>   exit_code: 1
>   stderr_kind: quota

### 라운드 3 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts: []
> added: []
> ```
>
> 받은 finding 목록이 비어 있어서 다시 판단할 항목이 없었습니다. 놓친 결함을 찾으려고 seed 본문을 원문, 질문 전체와 직접 맞춰 보았고, 새로 낼 것은 찾지 못했습니다.
>
> **«(사용자 확인)» 문장 11개.** 모두 라운드 2·3·4 의 «내가 읽은 것 — 고름» 풀이에 같은 글로 있습니다. 뒷받침 없이 확인 표시를 단 문장은 없습니다.
>
> **원문의 요구.** 원문의 요구 다섯은 모두 seed 에 담겨 있습니다.
> - 폴더를 묻지 않음
> - 다른 기계를 잘 안 씀 — 이로울 때 쓰라는 뜻으로 담겼고, 다른 세션에 맡긴다고 적혀 있습니다
> - 위치를 막지 않는 약속
> - 도구가 원래 정한 자리
> - workspace 아래에서 작업
>
> 라운드 답에 사용자가 적은 말도 다 들어 있습니다. 「갈라지지 않게 하나로」, 「E2 에 이어서 개선」, 「너의 일에 집중 · 계속 소통」, 「지우는 쪽 / 잊는 쪽」, 「보여 주는 쪽 · 더 성능 높은 모델이 기안」입니다.
>
> **열어 둔 선택.** 사용자가 열어 둔 선택을 seed 가 닫은 자리는 없습니다. workspace 뿌리의 이름, 기록을 어디에 어떤 꼴로 둘지, 목록인지 명령인지는 열린 채로 남아 있습니다. 확인되지 않은 추론은 「다시 검증할 것」 절에 따로 밝혀 두었습니다. 대상은 이슈 번호, 대시보드가 어느 에픽 몫인지, 지시서가 바뀐다는 점입니다.
>
> **검토하고 내지 않은 것 둘.**
> - 「이 나눔을 그쪽에서도 사용자가 확인했다」는 이 문서의 원문만으로는 확인할 수 없습니다. 다만 출처가 다른 세션의 기록이라고 덜어 낸 것 표의 D6 행이 밝히고 있습니다. 또 같은 나눔은 라운드 4 에서 이미 고름으로 확인되었으므로 결함으로 내지 않았습니다.
> - 「사람이 보는 한 곳」은 정하지 않은 것으로 남겨 둔 표현이라, 무엇을 닫은 것은 아니라고 보았습니다.
>
> 변경 diff 는 받지 않아서, 이 변경이 결함을 들여왔는지는 판단하지 않았습니다.

## 5. degrade

## 6. 리뷰 결정

- 편집 · r2 · 덩어리 1 · 그대로 둔다 · "그대로 둔다 (권장)" —

- 편집 · r3 · 덩어리 1 · 그대로 둔다 · "그대로 둔다 (권장)" —
- docreview 계수 — spec-distill-59ec298a/2026-12-09-hc-workspace-convention-inten-1b8df83f1f798bcd r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-09-hc-workspace-convention-inten-1b8df83f1f798bcd r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-09-hc-workspace-convention-inten-1b8df83f1f798bcd r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
