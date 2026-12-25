---
type: intent-seed-audit
payload: 2026-12-15-principles-flow-intent.md
created_at: 2026-12-15
session_id: c73f734b-e502-43af-9449-9469d4c6afa0
source: spec-distill intent-sync
---

# principles-flow — Intent Seed Audit

> 순수 텔레메트리 — 다음 단계 줄 `/spec-distill:context-build @<seed 경로>` 가 가리키는 것은 payload(seed)
> 파일이고, 여기에는 확산·압축이 어떻게 진행됐는지의 과정 기록만 남는다. payload 의 `audit_file`
> 이 이 파일을 가리킨다.

## 1. 원문

### 받은 글 — 직접 친 글 · 사용자 · 2026-12-15

445 이슈 진행하자

### 받은 글 — 다른 세션이 넘긴 글 · 이슈 #445 본문 · 2026-12-10

## 무엇이 문제인가

원칙 · 규칙이 사는 자리와 그 사이 계약(시작 묶음 · 승격)이 있지만, 지금 devbrew 에서는 원칙이 일꾼에게 제때 내려가지도, 팀에서 나온 규칙이 전체 원칙으로 올라가지도 않는다. 원칙의 자리도 둘(CLAUDE.md · HANDBOOK.md)로 갈라져 서로 모른다.

## 자리와 계약 (지금 있는 것)

- 전체 원칙: 레포 맨 위 `CLAUDE.md` 「원칙」 (#444 로 생김) · `docs/superpowers/roadmaps/HANDBOOK.md`(승격한 규칙, 반례 확인 칸 필수)
- 팀 규칙: `<roadmaps_dir><팀>/RULES.md` · 상태 브랜치의 규칙 사본(`rules-add` · `rules-drop`)
- 역할 문서: `<roadmaps_dir><역할>/CLAUDE.md`
- 내려가는 계약: 시작 묶음(`start_bundle.py`)이 역할 문서 · RULES.md · HANDBOOK.md 를 기준 커밋(기본 브랜치)에서 읽어 싣는다 — 일꾼 worktree 의 낡은 사본을 피하려는 설계(`team-files.md` §9 · §15)
- 올라가는 계약: `team_rules.py candidates`(출처 둘 이상) → 리더가 반례를 보고 HANDBOOK 으로 옮기는 PR(`team-files.md` §7)

## 정말 문제인가 — 확인한 것 (2026-12-10, origin/main 기준)

내려가는 쪽:
1. 시작 묶음은 레포 `CLAUDE.md` 를 싣지 않는다(`start_bundle.py` 에 역할 문서 · 규칙 · REVIEW.md 만). 일꾼은 자기 worktree 의 `CLAUDE.md` 를 읽는데, 그것은 가지를 딴 날의 사본이다. 기본 브랜치에 새 원칙이 머지돼도(예: #444) 열린 에픽 브랜치에는 지휘 걸음 6 이 기본 브랜치를 merge 할 때까지 닿지 않고, 걸음 6 은 에픽 머지가 있을 때만 돈다 — 로드맵 밖 PR 로 들어온 원칙은 다음 에픽 머지까지 기다린다.
2. 시작 묶음은 team 형식(`layout: team`)에서만 돈다. origin/main 의 로드맵 가운데 `layout: team` 인 것은 없다 — devbrew 에서는 이 계약이 한 번도 돌지 않는다.
3. `HANDBOOK.md` 는 머리 두 줄뿐이다(승격된 규칙 0).

올라가는 쪽:
4. 팀 규칙을 쓰는 자리 · 승격을 돌리는 자리가 지휘 걸음에 없다. 리더 역할 문서의 「규칙을 쓰고, 반증됐거나 낡은 규칙은 지운다」 한 줄과 형식 정본 §7 뿐이고, `conducting*.md` · `epic-conductor` skill 어디에도 `team_rules.py candidates` 나 HANDBOOK 승격을 부르는 걸음이 없다(스크립트 쪽 호출도 없다).
5. HANDBOOK → 레포 `CLAUDE.md` 로 가는 길이 없고, `CLAUDE.md` 는 HANDBOOK 을 가리키지 않는다(`HANDBOOK` · `roadmaps/` 언급 0). 그래서 #444 의 원칙도 HANDBOOK 계약(반례 확인 칸)을 거치지 않고 눈에 잘 띄는 `CLAUDE.md` 로 들어갔다 — 자리가 둘인 것 자체가 증상이다.

확인하지 못한 것:
- 하위 agent(Agent 도구) 길의 일꾼이 레포 `CLAUDE.md` 를 받는지는 실측하지 않았다.

## 해결 방안 후보 (정하지 않음)

- 원칙의 정본 자리를 하나로: HANDBOOK 을 `CLAUDE.md` 「원칙」 으로 합치거나, `CLAUDE.md` 가 HANDBOOK 을 가리키게.
- 시작 묶음(또는 옛 형식의 보내는 글)에 기준 커밋의 `CLAUDE.md` 「원칙」 을 싣기.
- 기본 브랜치에 원칙 · 규칙 파일이 바뀌면 열린 에픽 브랜치에 알리기(걸음 6 의 merge 계기 넓히기).
- 지휘 걸음(예: 에픽 머지 뒤 걸음 6/7)에 규칙 쓰기 · 승격 후보 보기를 한 줄로 두기.

관련: #444(원칙 추가), #393(이 확인이 나온 작업)

🤖 Generated with [Claude Code](https://claude.com/claude-code)

https://claude.ai/code/session_013DBLoPwA6mHpuZym4ufzrF


## 2. 질문 전체

### 라운드 1

- 물은 것: 이슈 #445 의 세 문제 가운데 이번에 풀 것을 고르세요.
  - 선택지: 내려가기 / 올라가기 / 자리 하나로
  - 당신이 답한 것 (라벨): 내려가기, 올라가기, 자리 하나로
- 물은 것: 레포 전체 원칙의 정본을 어디에 둘까요?
  - 선택지: CLAUDE.md 「원칙」 / HANDBOOK.md / 조사 뒤 정함
  - 당신이 답한 것 (라벨): 조사 뒤 정함
- 물은 것: 어느 로드맵 형식까지 다룰까요? (devbrew 의 로드맵은 모두 옛 형식이고, 시작 묶음은 team 형식에서만 돕니다)
  - 선택지: 둘 다 / 옛 형식만 / team 형식만
  - 당신이 답한 것 (라벨): team 형식만
- 물은 것: 이 일은 어디까지 걸칠까요?
  - 선택지: 플러그인 동작 / devbrew 레포만
  - 당신이 답한 것 (라벨): 플러그인 동작

### 라운드 2

- 물은 것: devbrew 에는 team 형식 로드맵이 없어서, 이 일이 머지돼도 devbrew 에서는 바로 효과가 나지 않습니다. 어떻게 할까요?
  - 선택지: 다음부터 team / 시험 로드맵으로 / 얽매이지 않음
  - 당신이 답한 것 (라벨): 다음부터 team
- 물은 것: 이미 일하는 일꼾에게 새 원칙이 머지되면 어떻게 할까요?
  - 선택지: 다음 보낼 때부터 / 도는 일꼾에게도
  - 당신이 답한 것 (라벨): 도는 일꼾에게도
- 확인 질문: 라운드 1 의 풀이
  - 내가 읽은 것: 「이번 일은 원칙이 일꼾에게 내려가는 길, 팀 규칙이 전체 원칙으로 올라가는 길, 원칙의 자리를 하나로 모으는 것 셋을 모두 푼다.」 — 고름
  - 내가 읽은 것: 「원칙의 정본 자리는 지금 정하지 않고 컨텍스트 쌓기의 조사 뒤에 정한다.」 — 고름
  - 내가 읽은 것: 「이번 일은 team 형식 로드맵의 길만 고치고 옛 형식의 보내는 글과 지휘 걸음은 고치지 않는다.」 — 고름
  - 내가 읽은 것: 「이 일은 devbrew 레포의 설정이 아니라 다른 레포에서도 도는 spec-distill 플러그인의 동작을 바꾸는 일이다.」 — 고름

### 라운드 3

- 확인 질문: 라운드 2 의 풀이
  - 내가 읽은 것: 「devbrew 는 다음 로드맵부터 team 형식을 쓰고, 이 일을 실제로 돌려 보는 확인은 그때 한다.」 — 고름
  - 내가 읽은 것: 「기본 브랜치에 새 원칙이 머지되면 이미 일하는 일꾼에게도 리더가 그 원칙을 전하는 길을 둔다.」 — 고름

### 라운드 4

- 물은 것: team 형식은 아직 수리 중입니다(E4 계획 2/4 머지, 역할을 둘로 줄이는 PR #455 열림, 켜기 E5 대기). 이슈 #445 는 그 에픽들과 같은 파일(시작 묶음 · 역할 문서 틀 · HANDBOOK · team-files.md)을 고칩니다. 어디서 진행할까요?
  - 선택지: E4 다음에 간다 (권장) / E4 · E5 에 넣는다 / 따로 간다
  - 당신이 답한 것 (라벨): E4 다음에 간다 (권장)

## 3. 긴 초안

사용자는 이슈 #445 를 진행하자고 했다. 이슈는 다른 세션이 2026-12-10 의 origin/main 을 보고 쓴 것이다.

문제. spec-distill 의 team 형식 로드맵에는 원칙 · 규칙이 사는 자리가 넷 있다 — 레포 맨 위 CLAUDE.md 의 「원칙」 절, 로드맵 폴더의 HANDBOOK.md(반례를 확인하고 승격한 규칙), 팀마다의 RULES.md 와 상태 브랜치의 그 사본, 역할 문서. 그 사이 계약도 둘 있다 — 시작 묶음(start_bundle.py)이 기준 커밋에서 역할 문서 · 규칙 · REVIEW.md 를 읽어 싣는 내려가는 계약, team_rules.py candidates 의 승격 후보를 리더가 반례를 보고 HANDBOOK 으로 옮기는 올라가는 계약. 그런데 원칙이 일꾼에게 제때 내려가지 않고, 팀 규칙이 전체 원칙으로 올라가지도 않으며, 원칙의 자리는 CLAUDE.md 와 HANDBOOK.md 둘로 갈라져 서로를 가리키지 않는다.

이슈가 확인한 사실. 시작 묶음은 레포 CLAUDE.md 를 싣지 않는다 — 일꾼은 자기 worktree 의 CLAUDE.md, 곧 가지를 딴 날의 사본을 읽는다. 시작 묶음은 team 형식에서만 돌고 devbrew 에는 team 형식 로드맵이 없다. HANDBOOK.md 는 머리 두 줄뿐이다. 팀 규칙을 쓰는 자리와 승격을 부르는 자리가 지휘 걸음에 없다 — 리더 역할 문서의 한 줄과 형식 정본 §7 뿐이다. CLAUDE.md 는 HANDBOOK 을 가리키지 않고, #444 의 원칙도 HANDBOOK 의 반례 확인을 거치지 않고 CLAUDE.md 로 들어갔다 — 자리가 둘인 것 자체가 증상이다. 하위 agent 길의 일꾼이 레포 CLAUDE.md 를 받는지는 실측하지 않았다.

지금 계약의 선. 형식 정본 §15 는 퍼지는 길을 시작 묶음 하나로 두고, 이미 일하는 일꾼에게는 닿지 않으므로 현황이 「묶음 낡음」 을 알리며 급하면 리더가 멈추고 다시 보낸다고 정한다.

사용자가 정한 것.
이번 일은 원칙이 일꼾에게 내려가는 길, 팀 규칙이 전체 원칙으로 올라가는 길, 원칙의 자리를 하나로 모으는 것 셋을 모두 푼다.
원칙의 정본 자리는 지금 정하지 않고 컨텍스트 쌓기의 조사 뒤에 정한다.
이번 일은 team 형식 로드맵의 길만 고치고 옛 형식의 보내는 글과 지휘 걸음은 고치지 않는다.
이 일은 devbrew 레포의 설정이 아니라 다른 레포에서도 도는 spec-distill 플러그인의 동작을 바꾸는 일이다.
devbrew 는 다음 로드맵부터 team 형식을 쓰고, 이 일을 실제로 돌려 보는 확인은 그때 한다.
기본 브랜치에 새 원칙이 머지되면 이미 일하는 일꾼에게도 리더가 그 원칙을 전하는 길을 둔다.
마지막 둘은 지금 계약(§15 — 도는 일꾼에게는 닿지 않는다)을 넘는 결정이다.

저자의 의견(사용자가 고르지 않음). 정본은 CLAUDE.md 「원칙」 이 낫다고 봤다 — Claude Code 가 모든 세션 · worktree 에서 저절로 읽어 실어 나를 장치가 거의 필요 없다. HANDBOOK 은 없애거나 승격 목적지를 CLAUDE.md 로 바꾸고, 남는 낡은 사본 문제는 지휘 걸음 한 줄(기본 브랜치의 원칙이 바뀌면 열린 브랜치에 합치기)로 풀 수 있다고 봤다. 사용자는 이것을 고르지 않고 조사 뒤 정하기로 했다.

이슈의 해결 방안 후보(정하지 않음). 정본을 하나로(HANDBOOK 을 CLAUDE.md 「원칙」 으로 합치거나 CLAUDE.md 가 HANDBOOK 을 가리키게) · 시작 묶음에 기준 커밋의 CLAUDE.md 「원칙」 싣기 · 원칙 · 규칙 파일이 바뀌면 열린 에픽 브랜치에 알리기 · 지휘 걸음에 규칙 쓰기와 승격 후보 보기를 한 줄로 두기.

옛 형식의 사정(범위 밖). 옛 형식에서는 기본 브랜치의 새 원칙이 열린 에픽 브랜치에 지휘 걸음 6 의 merge 때까지 닿지 않고, 걸음 6 은 에픽 머지가 있을 때만 돈다.

저자의 추론. 이 일이 플러그인 동작이므로, 플러그인은 대상 레포의 CLAUDE.md 꼴을 모른다 — 정본을 CLAUDE.md 로 두면 기계가 그 파일의 어느 절을 읽고 쓸지가, HANDBOOK 으로 두면 Claude Code 가 저절로 읽지 않는 파일을 일꾼에게 어떻게 닿게 할지가 갈림길이다. 정본이 정해진 뒤 devbrew 자신의 CLAUDE.md 원칙 · HANDBOOK 을 이번 일에서 옮길지는 묻지 않았다. 도는 일꾼에게 전하는 수단(세션 길 · 하위 agent 길)은 정하지 않았다.

관련 자료. 이슈 #444(원칙 추가) · #393(이 확인이 나온 작업) · 이슈에 붙은 세션 링크.

리뷰 뒤 더한 것. 리뷰 1라운드의 지적 둘을 적용했다 — CLAUDE.md 원칙 절은 team 형식의 자리가 아니라 devbrew 의 사정이다 · 팀 규칙을 쓰는 걸음도 지휘 걸음에 없다. 사용자는 team 형식이 아직 수리 중(E4 계획 2/4 · 역할 둘 PR #455 열림 · E5 대기)이고 같은 파일을 고친다는 사실을 듣고 「E4 다음에 간다」 를 골랐다.
리뷰 2라운드 뒤: 사용자는 저자 편집 덩어리 3(E4 다음에 간다는 문장)을 고르지 않아 seed 에서 되돌렸다 — 그 결정은 ## 2 라운드 4 에만 남는다. 지적 하나를 적용했다 — 걸음 6 의 합치기 때(에픽 머지 때만)는 team 형식에서도 그대로라서 옛 형식의 사정이 아니다(conducting-team.md 는 걸음 2–5 만 바꾼다).
리뷰 3라운드 뒤: 진행 시점(E4 다음에 간다)이 seed 에도 덜어 낸 것 표에도 없다는 지적을 사용자가 적용했다 — seed 에 한 문장으로 다시 넣었다. 사용자는 추가 리뷰 라운드 1회를 열었다. 회의 결과를 E4 담당자 세션(「E4 impl5-task.md」)에 전하라고 했다 — 모델 등급이 낮은 이 회의의 판단이 E4 설계와 안 맞을 수 있으니 그 세션이 사용자와 다시 보라는 뜻이다.
리뷰 4라운드 뒤: 「묶음 낡음 알림만 · 그 선을 넘는다」 문장이 형식 정본(team-files.md 858행 — 급하면 리더가 멈추고 다시 보낸다)과 다르고 「선을 넘는다」 는 원문에 없는 저자 평가라는 지적을 사용자가 적용했다 — 있는 길과 그 한계(다시 보내기는 묶음에 실리는 것만 닿는다)로 고치고 평가는 뺐다. 사용자는 추가 리뷰 라운드 1회를 더 열었다.
리뷰 5라운드 뒤: 사용자가 덜어 낸 것 6개를 모두 되살렸다 — seed 문법(목록 · 링크 · 꺾쇠 금지)에 맞게 말로 옮겨 네 문단으로 넣었다. 저자의 의견은 「결정이 아니다」 로, 해결 방안 후보는 「이슈가 낸 후보일 뿐」 으로 밝혔다. 사용자는 추가 리뷰 라운드 1회를 더 열었다.

### 이름 조회

없음

## seed 에서 덜어 낸 것

| 항목 | 기준 | 원문 위치 | 되살림 |
|---|---|---|---|
| 저자의 의견 — 정본은 CLAUDE.md 「원칙」 이 낫고 낡은 사본은 지휘 걸음 한 줄로 푼다 | 하류가 정할 것(사용자가 「조사 뒤 정함」 을 고름) | ## 3 「저자의 의견」 | 되살림 |
| 이슈의 해결 방안 후보 넷 | 하류가 정할 것 · 쓰지 말 것(선택지를 조기에 닫는 문장) | ## 1 이슈 본문 「해결 방안 후보」 · ## 3 | 되살림 — 말로 옮김 |
| 자리와 계약의 상세 경로(팀 RULES.md · 상태 브랜치 사본 rules-add · rules-drop · 역할 문서 경로 · 형식 정본 §7 · §9 · §15) | 읽으면 아는 것 | ## 1 이슈 본문 「자리와 계약」 · ## 3 | 되살림 — 말로 옮김 |
| 지휘 걸음 6 의 merge 계기를 넓히는 해결 방안(사실 자체는 seed 에 남겼다 — team 형식에서도 걸음 6 은 그대로 돈다) | 하류가 정할 것 | ## 1 이슈 본문 1번 · 「해결 방안 후보」 셋째 · ## 3 「옛 형식의 사정」 | 되살림 — 말로 옮김 |
| devbrew 에 team 형식 로드맵이 없다는 사실 | 자명 — 확인된 풀이(다음 로드맵부터 team 형식)가 담는다 | ## 1 이슈 본문 2번 · ## 2 라운드 2 | 되살림 |
| 관련 이슈 #444 · #393 과 세션 링크 | 출처 링크 | ## 1 이슈 본문 끝 · ## 3 「관련 자료」 | 되살림 — 말로 옮김 · 링크는 이 표에 |

## 4. 비평과 냉독

### 라운드 1 — 탐지 1 (doc-critic)

> 초안의 층 1(원문에서 덜거나 더한 것) 검토 결과 지적은 두 건이고, 둘 다 `fix` 입니다. 「(사용자 확인)」 이 붙은 여섯 문장은 모두 질문 기록의 「고름」 풀이와 맞았습니다. 확인한 파일은 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/team-files.md` 입니다.
>
> - **첫째 (원문에 없는 것을 더함)**: 초안 첫 문장은 레포 CLAUDE.md 의 원칙 절을 team 형식이 정한 자리처럼 씁니다. 하지만 이슈가 든 그 절은 devbrew 에만 있고 #444 로 생긴 것입니다. team-files.md 에는 레포 CLAUDE.md 원칙 절이라는 자리가 없습니다. 「원칙」 이 나오는 곳은 525행의 공통 규칙 파일 머리말 한 곳뿐입니다.
> - **둘째 (원문의 사실이 말없이 빠짐)**: 이슈 4번은 「팀 규칙을 쓰는 자리」 와 「승격을 돌리는 자리」 둘 다 지휘 걸음에 없다고 했습니다. 초안에는 승격 쪽만 남았고, 쓰는 쪽은 초안에도 덜어 낸 것 표에도 없습니다.
>
> 통과로 본 것과 그 근거입니다.
> - 도는 일꾼에 대해 초안이 덧붙인 문장(형식 정본이 퍼지는 길을 시작 묶음 하나로 두고 「묶음 낡음」 알림만 띄운다)은 사실입니다. team-files.md 858행에 「퍼지는 길은 시작 묶음 하나다 … 현황이 「묶음 낡음」 을 알린다」 가 있어 지적하지 않았습니다.
> - 정본 자리가 갈리는 길에 대한 문장은 「저자의 추론이다」 라고 밝혀 두었고, 정하지 않은 두 가지(devbrew 자신의 파일을 옮길지, 도는 일꾼에게 무엇으로 전할지)도 열린 채로 남아 있습니다.
>
> ```docreview-layer1
> - ref: c1
>   layer: 1
>   category: unfounded_addition
>   anchor: "#__doc__"
>   disposition: fix
>   summary: "초안 첫 문장이 레포 CLAUDE.md 의 원칙 절을 team 형식 로드맵이 원래 갖춘 자리처럼 적었습니다. 원문은 그 절을 devbrew 레포에 있는 것으로만 말합니다."
>   edit_scope: "#__doc__"
>   evidence: "초안: 「spec-distill 의 team 형식 로드맵에는 원칙과 규칙이 사는 자리(레포 맨 위 CLAUDE.md 의 원칙 절, 로드맵 폴더의 HANDBOOK.md, 팀마다의 RULES.md, 역할 문서)와 그 사이 계약(시작 묶음, 승격)이 있다.」 / 이슈 원문: 「지금 devbrew 에서는 …」 「전체 원칙: 레포 맨 위 `CLAUDE.md` 「원칙」 (#444 로 생김)」. team-files.md 에는 레포 CLAUDE.md 원칙 절이라는 자리가 없다(「원칙」 은 525행 공통 규칙 파일 머리말에만 나온다)."
>   replacement: "첫 문장에서 CLAUDE.md 원칙 절을 team 형식의 자리 목록에서 빼고, 「devbrew 에서는 레포 맨 위 CLAUDE.md 에 원칙 절이 따로 생겼다」 처럼 이 레포의 사정으로 적는다."
>   if_unfixed: "이 일은 다른 레포에서도 도는 플러그인 동작을 바꾸는 일입니다. 다음 단계가 어느 레포의 CLAUDE.md 에나 원칙 절이 있다고 여기고 정본 자리와 싣는 길을 짤 수 있습니다. 그러면 초안 뒤쪽의 「플러그인은 대상 레포의 CLAUDE.md 꼴을 모른다」 는 열린 물음이 앞 문장에서 이미 닫힌 채 읽힙니다."
> - ref: c2
>   layer: 1
>   category: omission
>   anchor: "#__doc__"
>   disposition: fix
>   summary: "이슈는 팀 규칙을 쓰는 자리와 승격을 돌리는 자리가 둘 다 지휘 걸음에 없다고 했는데, 초안에는 승격 쪽만 남았습니다. 규칙을 쓰는 자리가 없다는 사실은 덜어 낸 것 표에도 없습니다."
>   edit_scope: "#__doc__"
>   evidence: "이슈 원문 4번: 「팀 규칙을 쓰는 자리 · 승격을 돌리는 자리가 지휘 걸음에 없다. 리더 역할 문서의 「규칙을 쓰고, 반증됐거나 낡은 규칙은 지운다」 한 줄과 형식 정본 §7 뿐이고 …」 / 초안: 「승격 후보를 내는 명령은 있지만 그것을 부르는 리더 걸음이 없고」"
>   replacement: "다른 세션이 남긴 확인 문단에 「팀 규칙을 쓰는 걸음도 지휘 걸음에 없다(리더 역할 문서의 한 줄뿐이다)」 를 더한다."
>   if_unfixed: "올라가는 길을 고칠 때 승격 후보를 보는 걸음만 더해질 수 있습니다. 그러면 후보의 재료가 될 팀 규칙이 쌓이지 않아, 승격 걸음이 있어도 올릴 것이 없는 상태가 남습니다."
> ```
>
> ```docreview-layer2
> []
> ```

### 라운드 1 — codex

> findings:
>   - agent: codex-reviewer
>     ref: x1
>     layer: 1
>     category: unfounded_addition
>     anchor: "#__doc__"
>     disposition: fix
>     summary: 원문에 없는 원칙 전달 경로의 제한과 실행 중인 일꾼의 알림 방식을 현행 규정으로 단정했다.
>     edit_scope: "#__doc__"
>     blocks: []
>     evidence: 지금 형식 정본은 퍼지는 길을 시작 묶음 하나로 두고 도는 일꾼에게는 「묶음 낡음」 알림만 띄우므로, 이 결정은 그 선을 넘는다.
>     replacement: 현재 형식 정본이 원칙 전달 경로를 시작 묶음으로만 제한하는지, 이미 일하는 일꾼에게 어떤 알림을 보내는지는 다시 확인한다.
>     if_unfixed: 후속 작업에서 기존 규정을 반드시 바꿔야 한다고 전제해, 현행 규정 안에서 가능한 전달 방법을 검토하지 않을 수 있다.
> meta:
>   codex_failed: false
>   exit_code: 0

### 라운드 1 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts:
>   - f: f1
>     verdict: confirm
>   - f: f2
>     verdict: confirm
>   - f: f3
>     verdict: reject
>     evidence: "이 문장은 요구나 제약을 더하지 않는다. 지금 있는 규정을 설명할 뿐이고, 그 규정은 실제로 있다. plugins/spec-distill/references/team-files.md:858 「**퍼지는 길은 시작 묶음 하나다.** 규칙 · 역할 문서 · 과제의 결정은 일꾼을 보낼 때의 시작 묶음으로만 닿는다. 이미 일하는 일꾼에게는 닿지 않으므로 현황이 「묶음 낡음」 을 알린다(§10).」(같은 파일 703행에도 알림 꼴 `묶음 낡음: <이름> — …` 가 있다). 이 문장이 덧붙는 결정도 사용자가 고른 것이다. 라운드 2 「이미 일하는 일꼾에게 새 원칙이 머지되면 어떻게 할까요?」 에서 사용자는 「도는 일꼾에게도」 를 골랐고, 라운드 3 풀이 「기본 브랜치에 새 원칙이 머지되면 이미 일하는 일꾼에게도 리더가 그 원칙을 전하는 길을 둔다」 에도 「고름」 이 붙어 있다. 그 결정이 지금 규정을 넘는다는 말은 읽으면 아는 사실이다. 원문에 근거가 없는 더하기가 아니다 — 오탐"
> added: []
> ```
>
> f3 의 기각 근거는 문서 밖 파일에 있다. 앞의 경로를 그 근거로 남긴다. f1 과 f2 는 받은 문서 안의 원문만으로 확인된다. 이슈 4번에는 규칙을 쓰는 걸음이 없다는 사실이 있는데, 초안에도 덜어 낸 것 표에도 없다(f1). 이슈의 「지금 devbrew 에서는 …」 「(#444 로 생김)」 은 CLAUDE.md 원칙 절을 이 레포만의 사정으로 말한다. 그런데 초안은 그 절을 team 형식의 자리로 적었다(f2). team-files.md 에서 「원칙」 은 525행의 공통 규칙 파일 머리말에만 나와, f2 의 근거와도 맞는다.

### 라운드 2 — 탐지 1 (doc-critic)

> 층 1 검토에서 지적 하나를 찾았습니다(`fix`). 층 2 는 이 프로필에 검토 항목이 없어 빈 목록입니다.
>
> **지적: 덜어 낸 사실의 사유가 틀렸습니다**
> - 덜어 낸 것 표는 이슈 1번의 사실 하나를 「옛 형식의 사정 — 범위 밖」으로 분류해 뺐습니다. 그 사실은 이것입니다. 기본 브랜치의 새 원칙은 열린 에픽 브랜치에 지휘 걸음 6 의 merge 때에야 닿습니다. 걸음 6 은 에픽 머지가 있을 때만 돕니다.
> - 이 사실은 team 형식에도 해당합니다. 그래서 「범위 밖」은 이 사실을 덜어 낼 이유가 못 됩니다.
> - 이슈 원문은 이 사실을 옛 형식에 한정하지 않습니다. 옛 형식 한정은 긴 초안의 「옛 형식의 사정(범위 밖). 옛 형식에서는 …」 줄에서 처음 생깁니다.
> - 리포에서 확인한 근거는 두 곳입니다.
>   - `plugins/spec-distill/references/conducting-team.md` 3행: 「`layout: team` 인 로드맵의 과제를 지휘할 때 지휘 순환 걸음 2 · 3 · 4 · 5 는 이 절을 따른다. 이 절이 말하지 않은 것은 걸음 2 · 3 · 4 · 5 의 문장 그대로다.」 team 형식이 바꾸는 것은 걸음 2–5 뿐이라는 뜻입니다.
>   - `plugins/spec-distill/references/conducting-step-6.md` 1·4행: 걸음 6 은 형식 구분 없이 「머지를 확인하면 … 열린 에픽 브랜치마다 다시 대조한다」로 돕니다.
>
> **통과로 본 것**
> - 「(사용자 확인)」이 붙은 여섯 문장은 모두 질문 기록의 「고름」 풀이와 맞습니다.
> - E4 문장은 라운드 4 에서 고른 「E4 다음에 간다」와 맞습니다. 괄호 안 「역할을 leader 와 worker 둘로 줄이는 고침 포함」은 사실입니다. `docs/superpowers/specs/2026-11-25-team-layout-repairs-design.md` 597행의 2026-12-12 재분해 줄에, 「역할을 leader · worker 둘로 줄이기」가 E4 범위에 더해졌다고 적혀 있습니다(로드맵 수정 PR 455).
> - 「묶음 낡음」 문장은 지난 라운드 재비판이 `team-files.md` 858행을 근거로 오탐으로 판정한 것입니다. 다시 내지 않았습니다.
> - 지난 라운드의 두 지적은 반영됐습니다. CLAUDE.md 원칙 절은 이제 devbrew 의 사정으로 적혀 있고, 규칙을 쓰는 걸음이 없다는 사실도 들어갔습니다.
> - 초안의 「일꼾」은 오타지만 이 프로필의 검토 항목이 아니라서 지적하지 않았습니다.
> - 이전 라운드 지적 id 두 개와 같은 결함은 없어서 `supersedes` 는 달지 않았습니다.
>
> ```docreview-layer1
> - ref: c1
>   layer: 1
>   category: omission
>   anchor: "#__doc__"
>   disposition: fix
>   summary: "기본 브랜치의 새 원칙이 열린 에픽 브랜치에는 그 에픽이 머지될 때 도는 합치기 때에야 닿는다는 이슈의 사실이 초안에 없습니다. 덜어 낸 것 표는 이 사실을 옛 형식의 일이라 범위 밖이라고 했지만, 그 합치기는 team 형식에서도 똑같이 돕니다."
>   edit_scope: "#__doc__"
>   evidence: "이슈 원문 1번: 「기본 브랜치에 새 원칙이 머지돼도(예: #444) 열린 에픽 브랜치에는 지휘 걸음 6 이 기본 브랜치를 merge 할 때까지 닿지 않고, 걸음 6 은 에픽 머지가 있을 때만 돈다 — 로드맵 밖 PR 로 들어온 원칙은 다음 에픽 머지까지 기다린다.」 / 덜어 낸 것 표: 「옛 형식의 사정 — 지휘 걸음 6 의 merge 계기 | 범위 밖(사용자가 team 형식만 고름) · 하류가 정할 것」 / 리포: plugins/spec-distill/references/conducting-team.md 3행 「`layout: team` 인 로드맵의 과제를 지휘할 때 지휘 순환 걸음 2 · 3 · 4 · 5 는 이 절을 따른다. 이 절이 말하지 않은 것은 걸음 2 · 3 · 4 · 5 의 문장 그대로다.」 — 걸음 6(conducting-step-6.md 「머지를 확인하면 … 열린 에픽 브랜치마다 다시 대조한다」)은 team 형식에서도 그대로 돈다."
>   replacement: "다른 세션이 남긴 확인 문단에 한 줄을 더한다. 「기본 브랜치의 새 원칙은 열린 에픽 브랜치에 그 브랜치가 기본 브랜치를 합칠 때에야 닿는데, 그 합치기는 에픽이 머지될 때만 돌아서 로드맵 밖 PR 로 들어온 원칙은 다음 에픽 머지까지 기다린다.」 덜어 낸 것 표의 해당 줄은 지우거나, 사유를 「해결 방안(합치는 때를 넓히기)은 하류가 정할 것」만 남기도록 고친다."
>   if_unfixed: "다음 단계가 이 사실을 옛 형식만의 일로 읽고 team 형식 조사에서 빼고 지나갈 수 있습니다. 그러면 시작 묶음만 고쳐도 열린 에픽 브랜치에서 새로 보낸 일꾼마저 낡은 원칙을 읽는 틈이 남습니다. 사용자가 고른 「도는 일꾼에게도 전한다」를 어떻게 이룰지 따지는 데 필요한 사실도 함께 빠집니다."
> ```
>
> ```docreview-layer2
> []
> ```

### 라운드 2 — codex

> findings: []
> meta:
>   codex_failed: false
>   exit_code: 0

### 라운드 2 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts:
>   - f: f1
>     verdict: confirm
> added: []
> ```
>
> f1 판정 근거: 이 지적은 사실이고, 처분 fix 도 맞다.
>
> - **덜어 낸 근거가 틀렸다.** 덜어 낸 것 표는 「옛 형식의 사정 — 지휘 걸음 6 의 merge 계기」 를 「범위 밖(사용자가 team 형식만 고름)」 이라는 이유로 뺐다. 그런데 이 합치기는 옛 형식만의 일이 아니다.
> - **team 형식은 걸음 6 을 바꾸지 않는다.** `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/conducting-team.md` 3행은 team 형식이 「걸음 2 · 3 · 4 · 5」 만 바꾸고 「이 절이 말하지 않은 것은 걸음 2 · 3 · 4 · 5 의 문장 그대로다」 라고 적는다.
> - **걸음 6 은 형식과 무관하게 돈다.** `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/conducting-step-6.md` 4행 「머지를 확인하면 … 열린 에픽 브랜치마다 다시 대조한다」 는 형식을 가리지 않는다. 그래서 「에픽이 머지될 때만 기본 브랜치가 열린 에픽 브랜치에 들어간다」 는 사실은 team 형식에서도 그대로다.
> - **이 사실만 빠졌다.** 초안은 이슈가 확인한 다른 사실들(시작 묶음이 레포 CLAUDE.md 를 싣지 않는다 · 승격을 부르는 걸음이 없다 · HANDBOOK 이 비었다)은 실었다. 이 사실 하나만 틀린 이유로 빠졌다. 프로필 기준으로 보면 표의 「기준」 이 덜어 낼 이유가 못 되는 경우라 omission 범주에 든다.
> - **「하류가 정할 것」 은 해결 방안에만 맞다.** 걸음 6 의 merge 계기를 넓히는 것 같은 방안은 하류가 정할 일이 맞다. 하지만 사실 자체는 하류에 넘길 대상이 아니다.
> - **바뀐 것을 담은 diff 는 받지 않았다.** 그래서 이 결함이 이번 변경에서 생겼는지는 판단하지 않았다.

### 라운드 3 — 탐지 1 (doc-critic)

> 층 1 검토에서 고칠 것을 찾지 못했습니다. 층 2 는 이 프로필에 검토 항목이 없어 빈 목록입니다.
>
> 통과로 본 것과 그 근거입니다.
> - **「(사용자 확인)」 문장 여섯 개**: 모두 질문 기록의 풀이 가운데 「고름」 이 붙은 문장과 글자가 맞습니다. 라운드 2 풀이 넷, 라운드 3 풀이 둘입니다. 그 가운데 「리더가 그 원칙을 전하는 길」 의 「리더가」 도 사용자가 고른 풀이에 그대로 들어 있습니다.
> - **「묶음 낡음」 문장**: 지난 라운드 재비판이 `team-files.md` 858행을 근거로 오탐이라고 판정했습니다. 그 뒤 이 문장은 바뀌지 않아 다시 내지 않았습니다.
> - **지난 라운드 지적 셋의 반영**: 셋 다 들어갔습니다.
>   - CLAUDE.md 원칙 절은 이제 devbrew 만의 사정으로 적혀 있습니다.
>   - 팀 규칙을 쓰는 걸음이 없다는 사실이 들어갔습니다.
>   - 걸음 6 의 합치기는 에픽이 머지될 때만 돈다는 사실이 확인 문단에 들어갔습니다. 덜어 낸 것 표의 사유도 「하류가 정할 것(해결 방안만)」 으로 고쳐졌습니다.
>   - 그래서 같은 결함을 다시 내지 않았고 `supersedes` 도 달지 않았습니다.
> - **열린 것들**: 「다시 검증할 것」 목록이 열린 것을 열린 채로 둡니다.
>   - 정본이 어디로 가느냐에 따른 갈림길은 「저자의 추론이다」 라고 밝혀 두었습니다.
>   - devbrew 자신의 파일을 옮길지는 묻지 않았다고 적혀 있습니다.
>   - 도는 일꾼에게 무엇으로 전할지는 정하지 않았다고 적혀 있습니다.
>   - 정본 자리를 「조사 뒤 정함」 으로 둔 사용자의 열림도 닫히지 않았습니다.
>
> 일부러 내지 않은 것이 하나 있습니다.
> - 라운드 4 의 답(「E4 다음에 간다」)은 seed 에 없고 덜어 낸 것 표에도 없습니다. 형식만 보면 「말없이 빠짐」 에 해당합니다.
> - 그래도 지적하지 않았습니다. 리뷰 결정에 「r2 · 덩어리 3 · 되돌린다」 가 있고, audit 의 「리뷰 2라운드 뒤」 줄이 이렇게 적기 때문입니다. 「사용자는 저자 편집 덩어리 3(E4 다음에 간다는 문장)을 고르지 않아 seed 에서 되돌렸다 — 그 결정은 ## 2 라운드 4 에만 남는다」.
> - 다시 내면 사용자가 정한 결정을 거스르게 됩니다. 결정 기록에 `D<r>.<n>` 꼴 id 가 없어 `contradicts` 로 이을 수도 없습니다.
> - 다만 이 덜어 냄은 표에 줄로 남지 않았습니다. 기록을 맞추려면 audit 쪽 표에 한 줄을 더하면 됩니다. seed 본문을 고칠 일은 아닙니다.
>
> 새로 읽은 파일: /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/docs/superpowers/intent/2026-12-15-principles-flow-intent.audit.md
>
> ```docreview-layer1
> []
> ```
>
> ```docreview-layer2
> []
> ```

### 라운드 3 — codex

> findings:
>   - agent: codex-reviewer
>     ref: x1
>     layer: 1
>     category: omission
>     anchor: "#__doc__"
>     disposition: fix
>     summary: 현재 진행 중인 팀 형식 수리 단계가 끝난 뒤에 이 일을 진행하기로 한 사용자 결정이 초안과 덜어 낸 것 표에 모두 빠졌다.
>     edit_scope: "#__doc__"
>     blocks: []
>     evidence: "당신이 답한 것 (라벨): E4 다음에 간다 (권장)"
>     replacement: 현재 진행 중인 팀 형식 수리 단계가 끝난 뒤에 이 일을 진행한다.
>     if_unfixed: 같은 파일을 고치는 두 작업을 동시에 진행해 변경 사항이 서로 충돌할 수 있다.
> meta:
>   codex_failed: false
>   exit_code: 0

### 라운드 3 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts:
>   - f: f1
>     verdict: confirm
> added: []
> ```
>
> f1 은 실제 결함이라 confirm 했다. 사용자는 이 일을 어디서 진행할지 묻는 라운드 4 질문에 답을 골랐다. 그 답이 초안 본문에도, 덜어 낸 것 표에도 없다. 그 줄은 `당신이 답한 것 (라벨): E4 다음에 간다 (권장)` 이다. 이 답은 고른 사실이므로 정답 줄이다. 그런데 초안의 「(사용자 확인)」 문장 여섯 개 가운데 순서나 진행 자리를 다루는 문장은 하나도 없다. 덜어 낸 것 표의 여섯 행에도 이 답은 없다. 그러니 공시 없이 빠진 omission 이다.
>
> 처분은 그대로 `fix` 가 맞다. 사용자가 이미 답한 것이라 다시 물을 일(`decide`)이 아니고, 초안에 한 문장을 되살리면 된다.
>
> f1 은 처분을 매길 이전 결정 id 를 달지 않았고, 나도 달지 않았다. 문서의 결정 기록 절에는 사용자 문구 한 줄(「1번 그대로 둔다 (권장), 2번 그대로 둔다 (권장)」)만 있고 `D<r>.<n>` id 가 없다. 그래서 f1 이 이전 리뷰 결정과 맞부딪치는지는 문서만으로 확인할 수 없었다.
>
> 놓친 결함은 찾지 못했다.
> - 초안의 「(사용자 확인)」 문장 여섯 개는 모두 라운드 2 · 3 의 「고름」 풀이와 맞는다.
> - 「지금 형식 정본은 … 그 선을 넘는다」 문장에는 사용자 확인 표시가 없는 저자 설명이다. 사용자 결정으로 쓰였다고 보지 않았다.
> - 이슈 본문의 확인 사항 다섯 개와 「확인하지 못한 것」 은 초안에 남았거나, 덜어 낸 것 표에 공시돼 있다.
>
> `<diff>` 를 받지 않아서, 이 변경이 결함을 들여왔는지(선재 결함인지)는 따지지 않았다.

### 라운드 4 — 탐지 1 (doc-critic)

> 초안 줄을 원문 줄과 하나씩 대조했고, 형식 정본에 대한 문장 하나는 파일을 직접 읽어 확인했습니다. 층 1 에서 1건이 나왔습니다. 이 프로필은 층 2 가 없어 층 2 는 빈 목록입니다.
>
> 나머지 문장은 문제가 없습니다.
> - 「(사용자 확인)」 이 붙은 여섯 문장은 모두 질문 기록에서 사용자가 「고름」 으로 확인한 풀이와 맞습니다.
> - 「E4 가 끝난 뒤 진행한다」 는 라운드 4 에서 사용자가 고른 답에서 나왔습니다.
> - 이슈에 있던 요구는 초안에 남아 있거나, 덜어 낸 것 표에 공시돼 있습니다. 말없이 빠진 것은 없습니다.
> - 「일꼾」 오타는 층 2 몫이라 다루지 않았습니다.
>
> ```docreview-layer1
> - ref: c1
>   layer: 1
>   category: unfounded_addition
>   anchor: "#__doc__"
>   disposition: fix
>   summary: "초안은 지금 형식이 이미 일하는 일꾼에게 「묶음 낡음」 알림만 띄운다고 적고 사용자의 결정이 그 선을 넘는다고 단정한다. 그러나 형식 정본에는 리더가 그 일꾼을 멈추고 다시 보내는 길도 적혀 있고, 「선을 넘는다」는 평가는 원문 어디에도 없다."
>   edit_scope: "#__doc__"
>   evidence: "초안: 「지금 형식 정본은 퍼지는 길을 시작 묶음 하나로 두고 도는 일꾼에게는 「묶음 낡음」 알림만 띄우므로, 이 결정은 그 선을 넘는다.」 / plugins/spec-distill/references/team-files.md:858: 「퍼지는 길은 시작 묶음 하나다. … 이미 일하는 일꾼에게는 닿지 않으므로 현황이 「묶음 낡음」 을 알린다(§10). 급하면 리더가 그 일꾼을 멈추고 다시 보낸다.」 / 사용자가 확인한 풀이는 「이미 일하는 일꾼에게도 리더가 그 원칙을 전하는 길을 둔다」 까지다."
>   replacement: "「알림만」을 지금 있는 길대로 고친다. 묶음 낡음 알림이 뜨고, 급하면 리더가 그 일꾼을 멈추고 다시 보낸다. 다만 이 다시 보내기로는 시작 묶음에 실리는 것만 닿고, 지금은 레포 CLAUDE.md 원칙이 묶음에 실리지 않는다. 「이 결정은 그 선을 넘는다」는 저자의 평가이므로 빼거나, 저자의 추론이라고 밝혀 「다시 검증할 것」 쪽으로 옮긴다."
>   if_unfixed: "다음 단계는 이미 일하는 일꾼에게 닿는 길이 지금 하나도 없고, 사용자가 형식의 기본 원칙을 깨기로 정했다고 읽게 된다. 그러면 있는 길(멈추고 다시 보내기)에 원칙을 싣는 쪽은 검토되지 않고, 새 전달 장치를 만들거나 원칙 자체를 고치는 쪽으로 미리 기운다."
> ```
>
> ```docreview-layer2
> []
> ```
>
> 대조에 쓴 파일:
> - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/team-files.md (858줄)
> - /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/README.md (115줄)

### 라운드 4 — codex

> findings:
>   - agent: codex-reviewer
>     ref: x1
>     layer: 1
>     category: unfounded_addition
>     anchor: "#__doc__"
>     disposition: fix
>     summary: 원문은 시작 묶음이 원칙을 전달하는 경로라고 설명하지만, 초안은 이것이 유일한 경로이고 이미 일하는 일꾼에게는 알림만 허용된다고 단정한다.
>     edit_scope: "#__doc__"
>     blocks: []
>     evidence: 지금 형식 정본은 퍼지는 길을 시작 묶음 하나로 두고 도는 일꾼에게는 「묶음 낡음」 알림만 띄우므로, 이 결정은 그 선을 넘는다.
>     replacement: 현재 형식에서 시작 묶음 외에 원칙을 전달하는 길이 있는지, 이미 일하는 일꾼에게 어떤 알림이 가는지는 조사 때 확인한다.
>     if_unfixed: 후속 작업자가 기존 계약을 반드시 바꿔야 한다고 전제하고, 현재 계약 안에서 가능한 전달 방법을 검토하지 않을 수 있다.
> meta:
>   codex_failed: false
>   exit_code: 0

### 라운드 4 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts:
>   - f: f1
>     verdict: confirm
>   - f: f2
>     verdict: confirm
>     same_as: [f1]
> added: []
> ```
>
> f1 과 f2 는 같은 결함이라 하나로 묶었다. 둘 다 같은 문장을 가리킨다: 「지금 형식 정본은 퍼지는 길을 시작 묶음 하나로 두고 도는 일꾼에게는 「묶음 낡음」 알림만 띄우므로, 이 결정은 그 선을 넘는다.」
>
> - **원문에 근거가 없다.** 이슈 본문은 시작 묶음이 「일꾼 worktree 의 낡은 사본을 피하려는 설계(team-files.md §9 · §15)」 라고만 적는다. 「길이 하나뿐」 이라는 말도, 「알림만」 이라는 말도, 사용자 결정이 「선을 넘는다」 는 평가도 원문에 없다.
> - **형식 정본과도 다르다.** /Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/team-files.md 858줄에 이렇게 적혀 있다: 「이미 일하는 일꾼에게는 닿지 않으므로 현황이 「묶음 낡음」 을 알린다(§10). 급하면 리더가 그 일꾼을 멈추고 다시 보낸다.」 그러니 「알림만」 은 사실과 다르다.
> - **사용자가 고른 풀이는 거기까지 가지 않는다.** 고른 풀이는 「이미 일하는 일꾼에게도 리더가 그 원칙을 전하는 길을 둔다」 까지다. 형식을 넘는다는 평가는 저자의 추론인데, 결정에 딸린 사실처럼 쓰였다.
> - **처분은 `fix` 가 맞다.** 고칠 범위가 seed 본문 안이다.
> - **고칠 문안은 f2 쪽이 낫다.** f2 의 replacement 는 있는 길(멈추고 다시 보내기)을 밝힌다. 그 길로는 시작 묶음에 실리는 것만 닿는다는 한계도 함께 적는다.
>
> 추가로 낼 결함은 없다. 이슈의 사실 1–5 와 미실측 항목은 seed 본문이나 「덜어 낸 것」 표에 다 있다. 「(사용자 확인)」 이 붙은 문장은 모두 라운드 1–3 에서 「고름」 으로 확인된 풀이와 맞는다. E4 다음에 진행한다는 문장은 라운드 4 의 답과 맞는다.
>
> 이번에는 `<diff>` 를 받지 않아서, 이 변경이 결함을 도입했는지는 보지 않았다.

### 라운드 5 — 탐지 1 (doc-critic)

> 층 1과 층 2 모두 finding 은 0건입니다.
>
> ```docreview-layer1
> []
> ```
>
> ```docreview-layer2
> []
> ```
>
> 층 1을 이렇게 판단한 근거는 다음과 같습니다.
>
> - **「(사용자 확인)」 이 붙은 여섯 문장**
>   - 세 문제를 모두 푼다 · team 형식만 · 플러그인 동작 · 정본은 조사 뒤에 정한다 — 라운드 2의 확인 질문에서 사용자가 「고름」 했습니다.
>   - 다음 로드맵부터 team 형식 · 도는 일꾼에게도 리더가 전한다 — 라운드 3의 확인 질문에서 「고름」 했습니다.
>   - 그래서 사용자 결정처럼 쓰인 추론(inference_as_decision)은 없습니다.
> - **「E4 가 끝난 뒤에 진행한다」**
>   - 라운드 4에서 사용자가 고른 「E4 다음에 간다」 와 같은 뜻입니다.
>   - 「(사용자 확인)」 표시가 붙지 않아 결정을 지어낸 것으로 볼 수 없습니다.
>   - 덧붙인 이유(같은 파일을 고친다)는 질문 글에 있던 사실입니다.
> - **「묶음 낡음」 알림과 「멈추고 다시 보낸다」 문장**
>   - 원문에 없는 저자의 사실 서술이지만 요구나 제약은 아닙니다.
>   - 리포에서 확인했습니다: `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/team-files.md:858` — "이미 일하는 일꾼에게는 닿지 않으므로 현황이 「묶음 낡음」 을 알린다(§10). 급하면 리더가 그 일꾼을 멈추고 다시 보낸다."
>   - 근거 없는 추가(unfounded_addition)가 아닙니다.
> - **열린 선택이 닫혔는지(premature_closure)**
>   - 정본 자리 · 전하는 수단(세션 길과 하위 agent 길) · devbrew 자신의 원칙을 함께 옮길지는 모두 「정하지 않았다」 나 「묻지 않았다」 로 열려 있습니다.
>   - CLAUDE.md 와 HANDBOOK 사이의 갈림길 문장은 「저자의 추론이다」 라고 밝혀 두었습니다.
> - **원문 요구가 말없이 빠졌는지(omission)**
>   - 이슈의 확인 1·3·4·5는 seed 본문에 있습니다.
>   - 확인하지 못한 것(하위 agent 길)은 「다시 검증할 것」 에 있습니다.
>   - 다음 넷은 덜어 낸 것 표에 공시돼 있습니다: 확인 2(devbrew 에 team 로드맵 없음) · 해결 방안 후보 · 상세 경로 · 관련 이슈.
>   - 표의 기준(하류가 정할 것 · 읽으면 아는 것 · 자명 · 출처 링크)은 각 항목을 덜어 낼 이유로 타당합니다.
>
> 층 2는 프로필의 `layer2` 가 비어 있어 `[]` 로 냈습니다. 참고로 seed 본문과 audit 에 「일꼾」 이라는 오타가 있지만 이번 프로필의 검토 범위 밖이라 finding 으로 내지 않았습니다.
>
> 이전 라운드 finding 과 같은 결함을 다시 낸 것이 없어서 `supersedes` 는 쓰지 않았습니다.

### 라운드 5 — codex

> findings: []
> meta:
>   codex_failed: false
>   exit_code: 0

### 라운드 5 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts: []
> added: []
> ```
>
> 받은 finding 이 없어서 판정할 것도 없습니다. 초안 전체를 원문과 다시 맞대어 봤지만 새로 낼 결함은 찾지 못했습니다. 0건이 제 답입니다.
>
> **«(사용자 확인)» 문장 여섯**
> - 하나씩 질문 기록의 「고름」 풀이와 맞춰 봤습니다. 여섯 모두 근거가 있습니다.
>   - 세 문제를 모두 푼다(라운드 2)
>   - team 형식만 고친다(라운드 2)
>   - 플러그인 동작을 바꾼다(라운드 2)
>   - 정본 자리는 조사 뒤에 정한다(라운드 2)
>   - 도는 일꾼에게도 전하는 길을 둔다(라운드 3)
>   - 다음 로드맵부터 team 형식을 쓴다(라운드 3)
> - 「E4 다음에 진행」 문장에는 꼬리표가 없습니다. 그래도 라운드 4 의 답 「E4 다음에 간다 (권장)」 과 맞습니다.
>
> **꼬리표 없는 사실 문장**
> - 「묶음 낡음」 알림 문장이 꾸며낸 것이 아닌지 확인했습니다. `plugins/spec-distill/README.md:115` 와 `plugins/spec-distill/references/conductor-state-branch.md:43` 에 이 알림이 실제로 있습니다.
> - 「급하면 리더가 그 일꾼을 멈추고 다시 보낸다」 는 레포에서 따로 확인하지 않았습니다.
> - 이 문장은 요구가 아니고 지금 상태를 설명할 뿐입니다. 무엇으로 전할지는 「다시 검증할 것」 에 정하지 않은 채 남아 있어서 선택을 닫지도 않습니다.
>
> **말없이 빠진 것**
> - 이슈 본문의 다섯 항목과 「확인하지 못한 것」 을 따라가 봤습니다. 모두 초안에 있거나 덜어 낸 것 표에 적혀 있습니다.
>   - 표에 있는 것: 2번(devbrew 에 team 로드맵이 없다는 사실), 해결 방안 후보 넷, 상세 경로
> - 리뷰 결정의 사용자 문구는 「그대로 둔다」 뿐이라 초안과 부딪히는 곳이 없습니다.
>
> **결함으로 세지 않은 것**
> - 초안에 「일꼾」 오타가 있습니다. 이 프로필의 층 1 범주에는 해당하지 않아 결함으로 내지 않았습니다.

### 라운드 6 — 탐지 1 (doc-critic)

> ```docreview-layer1
> []
> ```
>
> ```docreview-layer2
> []
> ```
>
> I found nothing to report on either layer. Layer 1 is empty and Layer 2 is empty as the profile requires.
>
> **Checks that support the empty Layer 1:**
>
> - **Sentences marked as user-confirmed.** Six sentences carry the "(사용자 확인)" mark. Each one matches, word for word, a reading the user picked ("고름") in rounds 2–3 of the question history:
>   - solve all three
>   - team format only
>   - plugin behaviour
>   - decide the canonical home after the research
>   - next roadmap uses team format
>   - reach workers who are already running
>
>   So none of them is a guess presented as the user's decision.
> - **Running after E4.** The sentence that the work runs after E4 comes from the option the user chose in round 4 ("E4 다음에 간다"). It has no confirmation mark, so it does not overstate.
> - **Things kept open.** The draft keeps these explicitly undecided:
>   - the canonical home for principles
>   - the issue's four candidate fixes
>   - the author's preference for CLAUDE.md
>   - whether devbrew's own files move in this work
>   - how a running worker is reached
>
>   It does not close any choice the user left open.
> - **Coverage of the issue.** All five confirmed points in issue 445 and its unverified item (whether the sub-agent path gets the repo CLAUDE.md) appear either in the draft or in the "덜어 낸 것" table. Nothing was dropped silently.
> - **The one sentence with no source in the original messages.** That is the sentence that says a stale-bundle warning (「묶음 낡음」) appears for running workers, and that the leader stops and re-sends the worker if it is urgent. I checked the repo, and it is accurate:
>   - `plugins/spec-distill/references/team-files.md:858` says "이미 일하는 일꾼에게는 닿지 않으므로 현황이 「묶음 낡음」 을 알린다(§10). 급하면 리더가 그 일꾼을 멈추고 다시 보낸다."
>   - The follow-on claim that the bundle does not include the repo CLAUDE.md also holds: `plugins/spec-distill/scripts/start_bundle.py` contains no `CLAUDE.md` or `HANDBOOK` string.
>
> **Left out on purpose:**
>
> - The typo 「일꼾」 (for 일꾼) and the odd word 「이 회의의 저자」 are wording problems. They fall outside this profile's Layer 1 categories, and Layer 2 is empty, so I did not raise them.
> - The decision log has no `D<r>.<n>` ids, so I put no `contradicts` on anything.

### 라운드 6 — codex

> findings: []
> meta:
>   codex_failed: false
>   exit_code: 0

### 라운드 6 — 재비판 (doc-recritic)

> ```docreview-recritic
> verdicts: []
> added: []
> ```
>
> 받은 지적은 0건이었고 새로 더할 결함도 찾지 못했습니다. 근거는 아래와 같습니다.
>
> - **«(사용자 확인)» 이 붙은 여섯 문장**: 모두 audit `## 2. 질문 전체` 라운드 2와 3의 확인 질문에서 「고름」 표시가 붙은 풀이와 글자 그대로 맞습니다. 해당 문장은 셋을 모두 푼다 · team 형식만 · 플러그인 동작 · 정본은 조사 뒤 · 도는 일꾼에게도 리더가 전하는 길 · 다음 로드맵부터 team 입니다. 그래서 `inference_as_decision` 이 아닙니다.
> - **열어 둔 선택이 닫혔는지**:
>   - 정본 자리는 열린 채로 남아 있습니다. 저자의 의견은 「저자의 의견이지 결정이 아니다」 로 밝혀져 있습니다.
>   - 해결 방안 후보 넷은 「사용자가 고른 것이 아니다」 로 적혀 있습니다.
>   - 전할 방법(세션 길 · 하위 agent 길)과 devbrew 자체를 옮길지는 「다시 검증할 것」 에 열린 문제로 남아 있습니다.
>   - 그래서 `premature_closure` 도 없습니다.
> - **원문에서 말없이 빠진 것이 있는지**: 이슈 본문의 확인 1–5와 「확인하지 못한 것」(하위 agent 길)이 모두 seed 에 있습니다.
>   - 후보 둘째의 「(또는 옛 형식의 보내는 글)」 이 빠진 것은 사용자가 고른 「team 형식만」 과 맞습니다.
>   - 관련 이슈와 세션 링크는 덜어 낸 것 표에 공시돼 있습니다.
>   - 그래서 `omission` 도 없습니다.
> - **원문 밖에서 더한 사실**:
>   - 「묶음 낡음」 알림과 리더가 다시 보내는 길을 적은 문장은 원문에 없는 배경 사실입니다. 요구가 아니라 사실 진술이고, 플러그인 문서와도 맞습니다. `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/README.md` 115줄에 「일하는 동안 규칙 · 역할 문서가 바뀌면 현황이 「묶음 낡음」 을 알린다」, `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/conductor-state-branch.md` 43줄에 「이미 도는 일꾼에게는 닿지 않고 현황이 「묶음 낡음」 을 알린다」 가 있습니다.
>   - E4 다음에 진행한다는 문장은 라운드 4에서 사용자가 고른 답과 맞습니다.
>   - 그래서 `unfounded_addition` 도 아닙니다.
> - **판정에 넣지 않은 것**:
>   - seed 본문의 오타 「일꼾」 은 층 1의 범주(근거 없는 추가 · 예시의 요구 승격 · 이른 닫힘 · 추론의 결정화 · 누락) 밖이라 지적으로 내지 않았습니다.
>   - 이슈 원문 안에서 시작 묶음이 싣는 파일이 서로 다르게 적혀 있습니다. 「자리와 계약」 은 HANDBOOK.md 를, 확인 1은 REVIEW.md 를 적었습니다. seed 는 앞쪽을 따랐고 「다시 검증할 것」 에 재확인을 걸어 두었으므로 결함으로 보지 않았습니다.

### 라운드 7 — 탐지 1 (doc-critic)

> ```docreview-layer1
> []
> ```
>
> ```docreview-layer2
> []
> ```
>
> I found nothing in either layer.
>
> **How I checked layer 1**
>
> - **Sentences marked as user-confirmed (six of them).** Each one appears word for word as a reading the user accepted: the three problems to solve, team format only, change the plugin's behaviour, decide the canonical location after research, reach workers who are already running, and devbrew switching to team format from its next roadmap. None of them is an inference presented as a decision.
> - **Running E4 first.** The seed says this work waits until E4 is done. That matches what the user picked in round 4 ("E4 다음에 간다"). Running it after E5 was a separate option, and the seed does not pick it.
> - **The four candidate fixes and the author's view.** The seed lists the issue's four candidates and the author's opinion (put the canonical location in CLAUDE.md). It says plainly that none of them was chosen, and that the opinion is not a decision. No open choice is closed early.
> - **Facts the seed adds beyond the issue.** I checked each one against the repo:
>   - Workers already running get a 「묶음 낡음」 warning, and when it is urgent the leader stops the worker and sends it again. Both appear in `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/plugins/spec-distill/references/team-files.md` line 858: "이미 일하는 일꾼에게는 닿지 않으므로 현황이 「묶음 낡음」 을 알린다(§10). 급하면 리더가 그 일꾼을 멈추고 다시 보낸다." The same file's table at lines 703–704 and 845–846 also covers it.
>   - The roadmap name conductor-context-economy appears in `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/principles-flow/docs/superpowers/plans/2026-12-05-leader-step-guides-plan3.md`.
>
>   These are statements about how things work now, not new requirements or constraints.
> - **Gaps.** Everything the issue says is a problem, every fact it confirmed, and what it could not measure appear either in the seed or in the removed-items table. Of the details the seed leaves out, only REVIEW.md is missing from both, and it is a detail, not a requirement.
>
> None of the earlier finding ids is raised again, so nothing is marked as superseding one.

### 라운드 7 — codex

> findings:
>   - agent: codex-reviewer
>     ref: x1
>     layer: 1
>     category: unfounded_addition
>     anchor: "#__doc__"
>     disposition: fix
>     summary: 원문은 이슈의 확인 기준일을 밝혔는데, 초안은 당시 확인한 사실을 지금 다시 검증해야 한다는 요구를 더했다.
>     edit_scope: "#__doc__"
>     blocks: []
>     evidence: 다시 검증할 것 — 이슈의 사실(시작 묶음이 CLAUDE.md 를 싣지 않는다, 승격을 부르는 걸음이 없다, HANDBOOK 이 비었다)은 2026-12-10 의 기본 브랜치를 본 것이라 지금 다시 봐야 한다.
>     replacement: 이슈의 사실(시작 묶음이 CLAUDE.md 를 싣지 않는다, 승격을 부르는 걸음이 없다, HANDBOOK 이 비었다)은 2026-12-10 의 기본 브랜치에서 확인한 것이다.
>     if_unfixed: 정본 자리를 정하기 위한 조사에서 무엇을 다시 확인할지 판단하기 전에 세 가지 사실의 재검증이 필수 작업으로 잡힌다.
> meta:
>   codex_failed: false
>   exit_code: 0

### 라운드 7 — 재비판 (doc-recritic)

> 재비판을 마쳤습니다. f1 은 기각했고, 새로 더한 결함은 없습니다.
>
> ```docreview-recritic
> verdicts:
>   - f: f1
>     verdict: reject
>     evidence: "원문 이슈가 스스로 사실에 날짜를 붙였다 — 「## 정말 문제인가 — 확인한 것 (2026-12-10, origin/main 기준)」. 사용자는 라운드 4 질문 「이슈 #445 는 그 에픽들과 같은 파일(시작 묶음 · 역할 문서 틀 · HANDBOOK · team-files.md)을 고칩니다. 어디서 진행할까요?」 에 「E4 다음에 간다 (권장)」 를 골랐고, seed 도 「이 일은 현재 진행 중인 팀 형식 수리 단계(conductor-context-economy 로드맵의 E4)가 끝난 뒤에 진행한다 — 그 수리가 같은 파일을 고치기 때문이다.」 라고 적었다. 그러니 문서 자체가 보여 준다. 12-10 에 본 사실(시작 묶음이 무엇을 싣는가, HANDBOOK 이 비었는가)이 담긴 파일은 사용자가 고른 순서대로라면 이 일을 시작하기 전에 바뀐다. 「다시 봐야 한다」 는 그 사실이 날짜가 지났다는 것을 확인해 적은 말이지, 원문에 근거 없는 요구나 제약이 아니다. 놓인 자리도 seed 끝의 미확인·미결 목록(「아무도 실측하지 않았다」 「묻지 않았다」 「정하지 않았다」 와 같은 덩어리)이다. 이 목록은 원문 「확인하지 못한 것」 과 같은 성격이라, 작업 범위에 새 요구를 넣는 것이 아니다."
> added: []
> ```
>
> 판단 근거:
> - 검토 문서는 /private/tmp/claude-501/s/580905976894/scratchpad/bundle7rc.md 입니다.
> - 이번 라운드에 `<diff>` 를 받지 않아서, 이 변경이 결함을 들여왔는지(선재 결함인지)는 따지지 않았습니다.
> - 나머지 seed 문장도 대조했습니다.
>   - 「(사용자 확인)」 이 붙은 줄 여섯은 모두 audit 질문 전체의 「고름」 풀이와 맞습니다.
>   - 이슈의 해결 방안 후보 넷은 「사용자가 고른 것이 아니다」 로 열어 둔 채 옮겨졌습니다. 저자의 의견도 「결정이 아니다」 로 표시됐습니다.
>   - 원문의 사실 1–5 와 「확인하지 못한 것」 은 seed 에 남아 있거나 덜어 낸 것 표에 있습니다.
> - 그래서 빠뜨림, 조기 닫힘, 추론을 결정처럼 쓴 문장은 찾지 못했습니다.
> - 사용자 결정 문구(「그대로 둔다」 등)는 결정 id 가 묶음에 실려 오지 않습니다. 그래서 f1 과 어떤 결정이 맞물리는지는 대조할 수 없었습니다.

## 5. degrade

## 6. 리뷰 결정

- 편집 · r2 · 덩어리 1 · 그대로 둔다 · "1번 그대로 둔다 (권장), 2번 그대로 둔다 (권장)" —

- 편집 · r2 · 덩어리 2 · 그대로 둔다 · "1번 그대로 둔다 (권장), 2번 그대로 둔다 (권장)" —

- 편집 · r2 · 덩어리 3 · 되돌린다 · "1번 그대로 둔다 (권장), 2번 그대로 둔다 (권장)" —

- 편집 · r3 · 덩어리 1 · 그대로 둔다 · "그대로 둔다 (권장)" —

- 편집 · r4 · 덩어리 1 · 그대로 둔다 · "그대로 둔다 (권장)" —

- 편집 · r5 · 덩어리 1 · 그대로 둔다 · "그대로 둔다 (권장)" —

- 편집 · r6 · 덩어리 1 · 그대로 둔다 · "그대로 둔다" —
- docreview 계수 — spec-distill-59ec298a/2026-12-15-principles-flow-intent-ebe4ad5741a54be9 r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-15-principles-flow-intent-ebe4ad5741a54be9 r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-15-principles-flow-intent-ebe4ad5741a54be9 r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-15-principles-flow-intent-ebe4ad5741a54be9 r4: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-15-principles-flow-intent-ebe4ad5741a54be9 r5: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-15-principles-flow-intent-ebe4ad5741a54be9 r6: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-15-principles-flow-intent-ebe4ad5741a54be9 r7: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
