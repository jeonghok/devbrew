---
name: hc-workspace-convention
type: design
created_at: 2026-12-09
source_intent: docs/superpowers/intent/2026-12-09-hc-workspace-convention-brief-context.md
next_phase: superpowers:writing-plans
---

# 작업 자리 약속 — 레포 · worktree · 세션이 어디 있는지 놓치지 않게

크기: 프로젝트 — 전체 설계문서. 여러 플러그인의 진입 한 줄 · 원격 지시서 · 테스트에 닿는다.

## 목차

- 왜 · 목표 · 하지 않는 것 · 실패로 보는 것 · 제약
- 고른 길
- 설계 §1–§9
- brief 와 달라진 것 · 있는 것 검토 · 상류 · 하류 연계
- Acceptance Criteria · 테스트할 자리 · 구현자 몫 · 미룸
- 번호 대조 · 결정 기록

## 왜

사용자의 처음 말(brief §6 S1):

> 「위치의 경우 특정 위치로 한정하라는게 아니라 경로를 알 수 있게 하라는거야」
> 「놓치지 않기 위함이야 누수 수리에서 … 지우는쪽을 고쳤을 거고 우리는 그 위치를 잊는쪽을 고치는거야」

- hc 로 세션을 띄울 때 어느 폴더에서 일할지 묻지 않는다.
- worktree 와 작업 자리가 흩어져(이 레포만 156개) 무엇이 어디 있는지, 누가 왜 만들었는지, 지워도 되는지 모른다.
- 누수 수리(#392 머지 · #393 착수 전)가 지우는 쪽을 고친다. 이 일은 잊는 쪽을 고친다.

## 목표

1. **레포가 어디 있는지** — 기계마다 workspace 뿌리를 기록하고, 레포는 `<root>/<repo>` 에 둔다. 뿌리는 기록에 없을 때만 묻는다.
2. **각 worktree 를 누가 왜 만들었는지** — 만든 주체를 레포 git config 에 적는다.
3. **한눈에 보는 목록** — 뿌리 아래 레포 → worktree → 상태 · 주인을 한 번에 낸다. 사람 · 에이전트 · 대시보드 · #393 이 같은 출력을 읽는다.
4. **이 Mac 이행** — 새 뿌리 `~/workspace` 로 devbrew 를 받고, 자동 메모리를 옮긴다.

## 하지 않는 것

- 위치를 한 곳으로 막는 규칙. 레포 안 자리(worktree · 상태)는 도구 기본(`.claude/`)에 둔다.
- 자리 목록을 다시 적는 devbrew 전용 원장 · 파일. 자리는 늘 네이티브에서 읽는다.
- 거두는 동작. #393 몫이다. 목록은 상태만 보이고 「지워도 된다」고 판정하지 않는다.
- 화면. artifact-dashboard E1 몫이다. 이 일은 E1 이 읽을 JSON 을 낸다.
- 다른 기계를 언제 쓸지 판단하는 일(C22).
- 사람에게 보일 질문 문장 · 선택지 설명을 미리 적어 두는 것. 「언제 묻는지」만 정한다(2026-12-09 devbrew 방향 — 사람에게 쓰는 글 지침을 걷어냄).
- 뿌리 밖 clone 알림 · 에픽 worktree 보호 · 메모리를 설정이나 링크로 잇기 · 상태 폴더 옮기기 절차(설계 대화에서 뺐다 — 결정 기록).

## 실패로 보는 것 (anti-goals)

- 목록이 「없음」과 「확인 못 함」을 섞는다 — 하나라도 읽지 못한 원천을 비었다고 보이면 또 놓친다.
- 목록이나 기록이 자리를 따로 적어 실제와 갈라진다.
- 기록 쓰기 실패가 worktree 만들기나 qg 실행을 막는다 — 기록은 보탬이다.
- 테스트가 사용자의 실제 `~/.gitconfig` 나 실제 메모리 폴더를 건드린다.

## 제약

- 확정 항목은 brief §2 그대로 따른다(C1–C9 · D10–D11 · C13 · D14–D21 · C22 · D23). 고친 것은 `## brief 와 달라진 것` 에만 있다.
- 표준과 이미 있는 방식을 쓴다(C17): git config · `git worktree list --porcelain` · `hc ls --json --all` · `gh`/`git clone`.
- 약속과 도구는 shared 한 곳, 쓰는 쪽은 부르는 한 줄(D18). 다 짜지 않는다(D19).
- 경로 · 기본 브랜치 · 브랜치 이름 같은 레포 전용 값은 박지 않고 그때 읽는다.
- `version` 을 적은 플러그인의 설치본이 바뀌면 판을 올리고 CHANGELOG 에 적는다(레포 CLAUDE.md).

## 고른 길

| 길 | 얻는 것 | 내주는 것 | |
|---|---|---|---|
| A. 짧은 약속 문서 + shared 모듈 하나 | 목록 출력 꼴이 하나로 고정돼 대시보드 · #393 이 믿고 읽는다 · `shared/` 심볼릭 링크로 여러 플러그인이 같은 코드를 쓴다 | 새 파일 · 테스트 · 판 올림 | **고름**(사용자 「그래」) |
| B. 약속 문서만 | 가장 가볍다 | 레포 × worktree × 주인을 손으로 엮어 매번 결과가 다르고, 고정 출력이 없다 | |
| C. spec-distill 스크립트 넓히기 | 새 파일 최소 | quality-gates 가 기댈 수 없어 C1 을 못 덮고, 지휘 장부에 책임이 섞인다 | |

만든 주체의 자리도 견줬다(OQ10): 로드맵마다 있는 `## 자원` 넓히기 · 레포 git config · 기계 단위 새 파일. 레포 git config 를 골랐다(사용자 「b」) — 로드맵 없는 quality-gates 도 쓸 수 있고, 새 파일이 없고, git 이 쓰기마다 잠금을 건다.

## 설계

### §1 약속 문서

- 자리: `shared/workspace/` 아래 짧은 문서 하나(구현자가 이름을 정한다).
- 담는 것(몇 줄):
  - 뿌리는 git 전역 키 `devbrew.workspaceRoot` 에 있다. 기록에 없으면 그것이 필요한 skill 이 묻고 모듈로 적는다.
  - 레포는 `<root>/<repo>` 에 둔다. 레포 안 자리는 도구 기본에 둔다.
  - worktree 를 만들면 모듈로 주인을 적는다.
  - 「어디 있나」는 모듈의 목록으로 답한다.
  - 목록 JSON 의 칸 설명.
- 사람에게 보일 문장은 담지 않는다.

### §2 모듈

- `shared/workspace/workspace.py` 하나. 쓰는 플러그인(spec-distill · quality-gates)의 `scripts/` 에 심볼릭 링크로 싣는다(기존 `shared/` 싣기 방식).
- 하위 명령 여섯: `root` · `set-root` · `repo-path` · `own` · `disown` · `list` (§3–§6).
- 종료 코드로 「값 있음 / 기록 없음 / 거부 / 실패」를 가른다. 빈 출력 + rc 0 으로 「없음」을 내지 않는다.

### §3 뿌리

- `root`: `git config --global --get devbrew.workspaceRoot` 를 읽어 절대경로를 낸다. 없으면 「기록 없음」 rc.
- `set-root <경로>`: 절대경로로 바꿔 `git config --global devbrew.workspaceRoot <경로>` 만 쓴다. 다른 키는 건드리지 않는다. 폴더가 없으면 만든다.
- 묻는 때: 뿌리 없이는 할 수 없는 일 — 지휘자의 원격 띄우기(그 서버의 뿌리 · §4)와 이 Mac 이행(§9) — 이 「기록 없음」을 받았을 때만 사용자에게 묻는다(C3). 답을 받으면 devbrew 가 `set-root` 로 쓰고, 돌린 명령을 알린다(설계 대화 결정).
- 목록(§6)은 뿌리가 없어도 묻지 않는다 — 지금 레포와 `--repo` 로 준 것만 보이고 「뿌리 기록 없음」을 함께 낸다. 목록을 읽는 쪽(skill · E1 · #393)이 묻는 자리가 되지 않게 하려는 것이다. (모델 판단 — 리뷰 1라운드)
- 에이전트만 도는 담당자 세션은 뿌리를 묻지 않는다 — 뿌리는 띄우는 쪽(리더)이 먼저 정한다.
- 이 Mac 의 값은 `~/workspace`(D14).

### §4 배치 · hc 로 띄우기

- `repo-path <레포 이름> [--origin <url>]`: `<root>/<repo>` 를 낸다. owner 칸은 없다(D23).
  - 그 폴더가 이미 있고 origin 이 다르면 「거부」 rc — 그 폴더를 건드리지 않는다. 어디에 둘지는 사용자가 정한다(OQ12 처분 — 드문 경우라 규칙을 더 짜지 않는다).
- 이 기계: 지휘자는 이미 에픽 worktree 절대경로로 담당자를 띄운다(RC5). 바꾸지 않는다. devbrew 에서 hc 로 세션을 띄우는 skill 은 지휘자 하나뿐이다(RC7) — 이 기계에서 다른 레포로 띄우는 갈래는 없다.
- 다른 서버(`conductor-remote.md` `## 자리` · `## 띄우기 전 확인과 멈춤`):
  - 그 서버의 레포 자리 = 그 서버의 `devbrew.workspaceRoot` + `/<repo>`. `hc exec --on <서버>` 로 읽는다.
  - 그 서버에 키가 없으면 사용자에게 묻고, 답을 그 서버에 `set-root` 와 같은 명령으로 쓴다(C3).
  - 그 자리에 레포가 없으면 받아 올지 한 번 묻고, 승낙하면 받아 온 뒤 띄운다(C4). 지금의 「레포를 받아 오지 않고」 걸음을 이것으로 바꾼다.
  - 「다시 묻지 않고 같은 경로로 간다」 · 「그 서버의 홈 기준으로 같은 경로」 유도를 지운다(K8 — 이 Mac 의 `~/Downloads` 자리가 서버로 번지지 않게).
  - 이미 있는 그 서버의 자원 줄(`<서버>:<경로>`)이 가리키는 worktree 를 다시 쓰는 규칙은 그대로다.

### §5 만든 주체 기록

- `own --worktree <경로> [--session <id>] [--epic <로드맵/에픽>] [--purpose <짧은 글>]`
  - 그 레포의 공용 git config(모든 worktree 가 함께 보는 `.git/config` — `extensions.worktreeConfig` 는 켜지 않는다)에 `devbrew.worktree.<키>.session` · `.epic` · `.purpose` · `.created` 를 쓴다.
  - `<키>` 는 worktree 하나를 가리키는 값이다. 기본은 git 이 그 worktree 에 붙인 관리 이름(`.git/worktrees/<이름>`)이다. 구현자가 재 보고 맞지 않으면 바꾸고 이유를 적는다.
  - 자리(경로)는 적지 않는다. 목록이 `git worktree list` 와 키로 잇는다.
  - git 은 쓰기마다 설정 파일을 잠그므로 줄이 덮여 사라지지는 않는다(K7). 다만 잠금이 잡혀 있으면 기다리지 않고 바로 실패한다(2026-12-10 실측: 잠금 파일이 있으면 rc 255 · 20개를 함께 쓰면 18개만 남음). 그래서 `own` · `disown` 은 잠금 실패에만 짧게 몇 번 다시 시도하고, 그래도 실패하면 아래처럼 경고한다.
  - 실패하면 경고 한 줄을 내고 rc 로 알리되, 부른 쪽은 하던 일을 막지 않는다.
- `session` 칸은 부르는 쪽이 누구든 Claude 세션 id(`CLAUDE_CODE_SESSION_ID` — 레포의 `state_path.py session-id` 가 읽는 값)다. 지휘자가 하위 agent 의 worktree 를 적을 때는 리더의 세션 id 를 쓰고 agent 쪽은 purpose 에 적는다. 하류(E1 · #393)가 같은 id 로 짝짓게 하려는 것이다. (모델 판단 — 빌더 점검 7)
- `disown --worktree <경로>`: 그 worktree 의 주인 키를 지운다. worktree 를 스스로 지우는 devbrew 자리는 지운 직후 부른다 — `qg-worktree.sh remove`, 지휘자의 에픽 worktree 거두기(`conductor_ledger.py cleanup` · 원격 `## 적기와 거두기`). 실행마다 일회용 트리를 만드는 qg 가 키를 남기면 `.git/config` 에 쌓이기 때문이다. 새 정리 장치가 아니라 지우는 자리에 붙는 한 줄이다(C7). 그 밖의 거두기는 #393(§8). (모델 판단 — 빌더 점검 2)
- 다른 서버에 만든 worktree 에는 `own` 을 부르지 않는다 — 그 기록은 이미 그 서버의 자원 줄(`<서버>:<경로>`)이다. 목록은 그 기계의 것만 보인다고 약속 문서에 적는다. (모델 판단 — 빌더 점검 4)
- 잠금 사유에는 적지 않는다(잠그면 Claude Code 청소에서 영영 빠진다 — §4 External Landscape «cc-worktrees»).

### §6 목록 · 상태

- `list [--json] [--repo <경로>…]`
  - 레포: `<root>` 바로 아래의 git 레포들(배치가 `<root>/<repo>` 라 한 층만 본다) + `--repo` 로 준 것. 뿌리 기록이 없으면 `--repo` 와 지금 레포만 보이고 「뿌리 기록 없음」을 함께 낸다.
  - 레포마다 `git worktree list --porcelain` 이 진실이다.
- worktree 마다 내는 상태(모두 그때 읽는다):

| 칸 | 원천 | 읽지 못하면 |
|---|---|---|
| 경로 · 브랜치 · HEAD | porcelain | — |
| 중첩 | 다른 worktree 경로 아래인지(C5) | — |
| 잠김(사유) · 사라짐 | porcelain 의 locked · prunable | — |
| 세션이 쓰는 중 | `hc ls --json --all` 한 번(작업 폴더가 그 worktree 인 live 세션) + claude 프로세스들의 작업 폴더를 한 번에 읽은 것(§9 와 같은 원천) | 원천마다 「알 수 없음 — <사유>」(hc 없음 · 프로세스 조회 실패) |
| 안 커밋한 변경 | 그 worktree 의 `git status` | 「알 수 없음 — <사유>」 |
| 브랜치 머지됨 | 기본 브랜치(그때 도출)의 조상인지 | 「알 수 없음 — <사유>」 |
| 주인 | §5 키 | 「주인 모름」 |

- 레포마다 따로 내는 것: worktree 가 없는데 남은 주인 키(「사라진 것의 기록」).
- 세션 칸은 두 원천이 볼 수 있는 것만 본다. 한 프로세스 안에서 도는 하위 agent 가 쓰는 `agent-*` 처럼 둘 다 못 보는 경우가 있다. 그래서 JSON 에 어느 원천으로 봤는지 함께 싣고, 「안 씀」이 아니라 「보이는 세션 없음」으로 낸다. 이 한계는 약속 문서에 적는다. (모델 판단 — 빌더 점검 3)
- 판정은 하지 않는다 — 「지워도 된다」 칸이 없다.
- 사람용 글과 `--json` 은 같은 자료에서 나온다. JSON 칸은 약속 문서에 적는다.
- worktree 가 많아 느리면(이 레포 156개) 구현 때 이 Mac 에서 재고, 그때 가벼운 목록과 자세한 목록으로 나눈다.
- 약속 문서와 목록 명령을 아는 자리는 skill 안뿐이다 — 지휘자 · quality-gates · intent-sync 가 references 링크로 싣는다. 사용자 전역 CLAUDE.md 줄 · 세션 시작 훅은 두지 않는다. 사람이 보는 입구는 E1 화면이 JSON 을 읽는 것이고, 다른 세션에서 자꾸 묻게 되면 그때 한 줄을 더한다(설계 대화 결정 — 빌더 점검 1).

### §7 쓰는 쪽의 한 줄

worktree · 작업 자리를 만드는 devbrew 의 자리마다(C1) 만든 직후 `own` 을 부르는 한 줄을 둔다.

- 지휘자: 에픽 worktree 를 만들 때(`conducting-step-3.md`) · 하위 agent 결과가 알려 준 worktree 경로를 받을 때(하니스가 만든 `agent-*` 를 덮을 수 있는 유일한 자리 — K3).
- quality-gates: `qg-worktree.sh` 가 일회용 트리를 만든 뒤(purpose 는 그 접두).
- intent-sync: 진입 worktree(`EnterWorktree`)를 만들고 브랜치 이름을 바꾼 뒤.
- 그 밖에 worktree 를 만드는 자리를 구현 때 `git worktree add` · `EnterWorktree` 로 다시 훑어 빠뜨리지 않는다.
- 지우는 자리도 함께 훑는다(`git worktree remove`). `own` 을 둔 코드가 그 worktree 를 스스로 지우면 지운 직후 `disown` 을 둔다 — 예: 스위트 대조(`merge_check.py`)는 사본 worktree 를 만들고 지운다. 훑은 결과(만드는 자리 · 지우는 자리 짝)를 계획에 적는다.
- 덮지 못하는 것: devbrew 밖에서 만든 worktree, 하니스가 만들었으나 결과를 받지 못한 `agent-*`. 목록에 「주인 모름」으로 보인다(K3 의 몫을 밝힘).

### §8 #393 과의 이음매

- 사용자 말: #393 이 먼저 머지된다. 그러니 기록(목표 2)은 이 일이 한다.
- 이 일이 구현될 때 #393 이 머지돼 있으면 마지막 과제로 그 정리에 두 가지를 더한다.
  - worktree 를 지울 때 그 주인 키도 지운다.
  - 무엇을 거둘지 가를 때 주인 기록을 읽는다(가르는 규칙 자체는 #393 의 것을 따른다).
- 머지돼 있지 않으면 이 과제는 `## 미룸` 에 올리고 #393 에 넘긴다.
- 어느 쪽이든 목록의 「사라진 것의 기록」이 남은 키를 보이므로 조용히 쌓이지 않는다.

### §9 이 Mac 이행 (한 번 하는 손일)

머지 뒤, 옛 clone(`~/Downloads/devbrew`)에서 도는 세션이 끝난 뒤 사용자 확인을 받고 한다.

- 돌리는 자리: 옛 clone 도 새 clone 도 작업 폴더로 쓰지 않는 자리 — 사용자의 터미널, 또는 홈 같은 다른 폴더에서 연 세션. 옛 clone 의 세션은 3번을 통과하지 못하고, 새 clone 의 세션은 4번을 막는다.
- 순서: 4번을 마칠 때까지 새 clone(`~/workspace/devbrew`)에서 세션을 열지 않는다 — 먼저 열면 새 경로 키에 메모리 폴더가 생겨 4번이 멈춘다.

1. `set-root ~/workspace`.
2. devbrew 를 `~/workspace/devbrew` 로 받는다(`repo-path` 가 낸 자리).
3. 옛 clone 에서 도는 세션이 끝났는지 본다 — `hc ls --json --all` 의 live 세션과, 옛 경로를 작업 폴더로 쓰는 claude 프로세스가 둘 다 없어야 한다.
4. 자동 메모리 폴더를 옛 경로 키에서 새 경로 키로 옮긴다(`~/.claude/projects/<경로를 바꾼 이름>/memory/`). 옮기기 전에 옛 폴더를 백업한다. 새 경로 키에 메모리 폴더가 이미 있으면(새 clone 에서 세션이 먼저 돌았으면) 덮지 않고 멈춰 사용자에게 묻는다. (모델 판단 — 빌더 점검 8)
5. 옛 clone 을 지울지는 사용자가 정한다.

대화 기록 · 상태 폴더는 옮기지 않는다.

## brief 와 달라진 것

| 항목 | brief | 이 설계 | 근거 |
|---|---|---|---|
| D15 | 옮길 목록과 절차(메모리 · 무시된 상태 폴더)를 산출물에 넣는다 | 이 Mac 에서 메모리만 옮긴다. 범용 절차 · 상태 폴더는 뺀다 | 사용자 「3번 이 맥에서만 메모리 옮기면 돼」 |
| §1 Goal 4 | 메모리 · 상태 폴더 포함 이행 절차 | 메모리 옮기기만 | 같음 |
| OQ15 | 에픽 worktree 보호를 정한다 | 다루지 않는다(잠그지 않음) | 사용자가 범위를 줄임 「너무 많은걸 여기서 하려고 하는데」 |
| RC45 | 묻는 문구의 정본은 plain-language | 기대지 않는다. 문구를 미리 적지 않는다 | 2026-12-09 devbrew 방향(지침 걷어냄) |

## 있는 것 검토

**찾은 곳**: 레포(`git grep` — `worktree add` · `hc run` · `git config` · `shared/`), brief §4 의 1차 자료(Claude Code worktree · 메모리 · 설정 문서, git-worktree 문서, ghq, worktrunk), 이 Mac 의 `gh` 2.88.1 · git 설정 키.

| 후보 | 맞는 곳 | 안 맞는 곳 | 목표 · AC 에 비춘 판정 | 쓰는 꼴 |
|---|---|---|---|---|
| `git worktree list --porcelain` (플랫폼) | 자리 · 중첩 · 잠김 · 사라짐의 진실 | 주인이 없다 | 목표 3 · AC6 · AC7 의 자리 칸에 맞음, 주인 칸(목표 2)은 못 채움 | 그대로 들이기 |
| git config (플랫폼) | 뿌리 · 주인을 새 파일 없이 · 쓰기 잠금 | 뿌리 폴더 표준 키는 없다 · 잠금 실패는 바로 실패(§5) | 목표 1 · 2 · AC1 · AC2 · AC4 에 맞음 | 그대로 들이기 |
| `hc ls --json --all` (이미 씀 — RC36) | 세션의 작업 폴더 · live | hc 없는 기계 | AC7a 의 한 원천으로 맞음, 혼자서는 모자람 | 그대로 들이기, 없으면 「알 수 없음」 |
| `gh repo clone` / `git clone` | 받아 오기 | 뿌리 키가 없다 | AC15 · AC19 의 받기에 맞음 | 그대로 들이기 |
| `conductor_ledger.py` `## 자원` (레포) | 지휘자의 일회용 귀속 | 로드맵 단위라 qg 가 못 씀 | 목표 2 를 qg · intent-sync 까지(AC12 · AC13) 덮지 못함 | 그대로 둔다(겹쳐 쓰지 않음) |
| `roadmap_status.py --json` (레포 — RC40) | JSON 출력 꼴의 선례 | 일이 다르다 | AC9 의 출력 꼴 선례로만 맞음 | 방식만 빌리기 |
| worktrunk «worktrunk» | 도구 상태를 git config 에 두는 선례 | 레포 하나 단위 · 주인 칸 확인 못 함 · 사용자 기계에 새 의존 | 목표 3(여러 레포 목록) · 목표 2(주인)를 못 채움 | 방식만 빌리기 |
| ghq «ghq» | 뿌리 키 · 훑어서 내는 목록 | 사용자가 쓰지도 고려하지도 않기로 함(S27) | 목표 1 에 꼴은 맞으나 사용자가 뺌 | 쓰지 않음 |

**바깥 후보의 정보 여섯 칸**(공식인가 · 쓰임 · 유지 · 안정 단계 · 실행하고 닿는 것과 보안 · 라이선스)
- worktrunk · ghq: 해당 없음 — 둘 다 설치하지 않고 코드도 들이지 않는다(worktrunk 는 git config 에 상태를 두는 방식만 빌리고, ghq 는 쓰지 않는다). 사용자 기계에서 실행되는 것이 없어 보안 · 라이선스 의무가 생기지 않는다. 확인한 사실은 brief §4 의 두 항목(1차 자료 · 확인 2026-12-09)뿐이고, 나머지 칸은 확인하지 않았다.
- git · `gh` · `hc`: 이미 이 Mac 에서 쓰는 도구라 새로 들이는 것이 없다(`gh` 2.88.1 · brief §4).

**직접 만드는 것**: `shared/workspace/workspace.py` — 위 원천을 「뿌리 아래 레포 × worktree × 상태 × 주인」 하나로 엮는 일은 어느 후보도 하지 않는다(빈 곳).

**승인**
- 직접 만들기(길 A): 2026-12-09 사용자 「그래 그리고 상태도 넣는게 좋지 않나?」
- 이미 쓰는 것(git worktree · git config · hc · gh/git clone): 2026-12-09 사용자 「2번은 그렇게 가고」

## 상류 · 하류 연계

- **받는 곳**: 지휘자(에픽 worktree · 원격 띄우기 · agent 결과) · quality-gates(`qg-worktree.sh`) · intent-sync(진입 worktree)가 `own` 을 부른다. 원격 띄우기가 `root` · `repo-path` 를 부른다.
- **넘기는 곳**: `list --json` → artifact-dashboard E1(화면) · #393(거두기). 주인 키 꼴 → #393.
- **되돌아오는 길**: #393 이 worktree 를 지우면 주인 키를 지운다(§8). 지우지 못한 키는 목록의 「사라진 것의 기록」으로 돌아온다.
- **같은 상태를 읽는 다른 표면**: `## 자원`(지휘자의 일회용 · 원격 자원 줄)과 `c_orphans` 는 그대로 `git worktree list` 를 진실로 쓴다 — 주인 키와 겹치지만 서로 고쳐 쓰지 않는다. E2 · E5 가 같은 지휘 문서를 경로 예약에 둔다(RC14) — 머지 때 겹침을 본다. E2 에는 이 일이 끝난 자리에서 더 고칠 것을 넘긴다(C9).

## Acceptance Criteria

- AC1 — `root` 는 git 전역 키 `devbrew.workspaceRoot` 를 읽어 절대경로를 낸다. 키가 없으면 rc 0 이 아닌 「기록 없음」을 낸다.
- AC2 — `set-root` 는 그 키 하나만 쓰고 다른 전역 설정을 건드리지 않는다. 테스트는 격리한 전역 설정 파일로만 돈다.
- AC3 — `repo-path` 는 `<root>/<repo>` 를 낸다. 그 폴더가 있고 origin 이 다르면 거부 rc 를 내고 폴더를 건드리지 않는다.
- AC4 — `own` 은 레포 공용 git config 에 주인 키를 쓰고 경로는 쓰지 않는다. 여러 프로세스가 함께 써도 키가 사라지지 않는다.
- AC4a — `qg-worktree.sh remove` 와 지휘자의 에픽 worktree 거두기는 worktree 를 지운 직후 `disown` 을 부른다.
- AC5 — `own` · `disown` 이 실패해도 부른 쪽(지휘자 · qg · intent-sync)은 하던 일을 계속한다.
- AC6 — `list` 는 뿌리 바로 아래 레포 × `git worktree list --porcelain` × 주인 키를 엮어 내고, 자리를 따로 적은 파일을 읽거나 쓰지 않는다.
- AC7 — `list` 는 worktree 마다 중첩 · 잠김 · 사라짐 · 세션이 쓰는 중 · 안 커밋한 변경 · 머지됨 · 주인(또는 주인 모름)을 내고, 레포마다 worktree 없는 주인 키를 낸다.
- AC7a — 세션 칸은 hc 와 claude 프로세스 작업 폴더 두 원천으로 보고, JSON 에 원천을 싣고, 못 본 경우를 「보이는 세션 없음」으로 낸다.
- AC8 — 읽지 못한 원천(hc 없음 · git 명령 실패)은 「알 수 없음 — 사유」로 내고 거짓이나 빈 값으로 내지 않는다. 뿌리 기록이 없으면 그 사실을 함께 낸다.
- AC9 — `list --json` 과 사람용 글은 같은 자료에서 나오고, JSON 칸은 약속 문서에 적혀 있다. 목록은 「지워도 된다」 같은 판정을 내지 않는다.
- AC10 — 약속 문서는 shared 한 곳에 있고, 미리 적은 질문 문장 · 선택지 설명을 담지 않는다.
- AC11 — 지휘자는 에픽 worktree 를 만들 때와 agent 결과의 worktree 경로를 받을 때 `own` 을 부른다.
- AC12 — `qg-worktree.sh` 는 일회용 트리를 만든 뒤 `own` 을 부른다.
- AC13 — intent-sync 는 진입 worktree 를 만든 뒤 `own` 을 부른다.
- AC14 — 구현 때 `git worktree add` · `EnterWorktree` 를 다시 훑어, devbrew 가 worktree 를 만드는 다른 자리가 있으면 같은 한 줄을 둔다. 훑은 결과를 계획에 적는다.
- AC15 — 원격 띄우기는 그 서버의 레포 자리를 그 서버의 뿌리 키 + `/<repo>` 로 정한다. 키가 없으면 묻고 그 서버에 쓰며, 레포가 없으면 한 번 묻고 받아 온 뒤 띄운다.
- AC16 — 원격 지시서에서 「같은 경로」 유도(「다시 묻지 않고 같은 경로로 간다」 · 「그 서버의 홈 기준으로 같은 경로」)가 사라지고, 그 글자를 고정하던 테스트의 핀도 지운다. 새 글자 핀은 더하지 않는다.
- AC17 — 원격 갈래는 `hc exec` 를 흉내 낸 시험으로, 이 기계 갈래는 이 Mac 에서 실제로 확인한다.
- AC18 — #393 이 머지돼 있으면 그 정리가 worktree 를 지울 때 주인 키도 지우고 주인 기록을 읽는다. 아니면 `## 미룸` 에 #393 으로 올린다.
- AC19 — 이 Mac 이행: 뿌리 키 `~/workspace` · `~/workspace/devbrew` 받기 · 도는 세션 끝남 확인 · 메모리 백업 뒤 옮기기를 사용자 확인을 받고 한다.
- AC20 — 설치본이 바뀐 플러그인(spec-distill · quality-gates)은 판을 한 번 올리고 CHANGELOG 에 적는다.

## 테스트할 자리

- 모듈 단위 시험: 임시 git 레포 · 임시 worktree · 격리한 전역 설정(`GIT_CONFIG_GLOBAL` 등)으로 AC1–AC9. 실제 `~/.gitconfig` · 메모리 폴더를 건드리지 않음을 시험이 스스로 확인한다.
- 동시 쓰기: 여러 프로세스가 `own` 을 함께 불러 키가 모두 남는지(AC4).
- 「알 수 없음」 갈래: hc 를 PATH 에서 뺀 실행 · git 실패를 흉내 낸 실행(AC8). 음의 시험마다 같은 원천이 읽힐 때의 양의 짝을 둔다.
- 원격: `hc exec` 흉내로 키 있음 · 없음 · 레포 없음 세 갈래(AC15 · AC17).
- 이 Mac 실측: 실제 뿌리와 이 레포로 `list` 를 돌려 시간과 출력을 본다(§6 의 나눌지 판단).
- 판 올림 · CHANGELOG 락은 레포의 기존 시험이 잰다.

## 구현자 몫

- 약속 문서와 모듈의 파일 이름, 주인 키의 `<키>` 꼴(§5 — 바꾸면 이유를 적는다), JSON 칸 이름.
- 심볼릭 링크로 싣는 플러그인 목록(쓰는 쪽이 늘면 함께).
- 목록이 느릴 때 나누는 꼴.
- 다른 서버에 뿌리 키를 쓰는 명령의 꼴(`hc exec` 위).

## 바꿀 파일

- 새로 만든다
  - `shared/workspace/workspace.py` — 모듈(§2–§6)
  - `shared/workspace/` 아래 약속 문서 하나(§1 — 이름은 구현자)
  - 모듈 시험(자리는 `docs/testing.md` 를 따른다)
- 심볼릭 링크로 싣는다
  - `plugins/spec-distill/scripts/workspace.py` · `plugins/quality-gates/scripts/workspace.py`
- 고친다
  - `plugins/spec-distill/references/conducting-step-3.md` — 에픽 worktree · agent 결과에 `own`(§7) · 약속 문서 링크
  - `plugins/spec-distill/references/conductor-remote.md` — 원격 자리 · 받아 오기 · 같은 경로 유도 지움(§4) · 거두기 뒤 `disown`(§5)
  - `plugins/spec-distill/scripts/conductor_ledger.py` — `cleanup` 이 지운 뒤 `disown`(§5)
  - `plugins/quality-gates/scripts/qg-worktree.sh` — 만든 뒤 `own` · `remove` 뒤 `disown`(§5 · §7)
  - `plugins/spec-distill/skills/intent-sync/SKILL.md` — 진입 worktree 뒤 `own`(§7)
  - `plugins/spec-distill/scripts/merge_check.py` 등 §7 의 다시 훑기로 찾은 자리
  - `plugins/spec-distill/tests/test_conductor_dispatch_reference.sh` — 바뀐 원격 문구의 핀(AC16)
  - `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/quality-gates/.claude-plugin/plugin.json` · 두 플러그인의 `CHANGELOG.md` — 판 올림(AC20)
- 조건부: #393 이 머지돼 있으면 그 정리 코드(§8)

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| #393 정리가 worktree 를 지울 때 주인 키도 지우고 주인 기록을 읽기(§8 · AC18) | 지우기는 #446 이 `_remove_worktree` 한 자리로 옮겨 마쳤다(중첩 worktree 의 기록까지). 읽기는 넣지 않는다 — 주인 기록은 실패해도 경고만 내는 덤이라 지울지 가르는 근거로 쓰지 않고, 가르기는 git 이 보이는 상태(잠금 · 변경 · 안 올린 커밋 · 살아 있는 agent)로 한다(사용자 결정 2026-12-10) | #393 (PR #446) — 닫힘 |
| 이 Mac 을 workspace 뿌리로 옮기기(AC19) | 머지 뒤 사용자가 확인한 다음에 하는 손일이다(2026-12-10) | 계획 Task 11 |

## 번호 대조

| 번호 | 반영/기각 | 자리 또는 이유 |
|---|---|---|
| «cc-worktrees» | 반영 | §5 — 잠금 사유에 적지 않음 · 하지 않는 것(WorktreeCreate 훅 없음) |
| «cc-memory» | 반영 | §9 — 메모리 자리는 경로 키 |
| «cc-settings» | 기각 | brief 와 달라진 것 — 메모리를 설정으로 잇지 않음 |
| «ghq» | 기각 | 있는 것 검토 — 쓰지 않음(S27) |
| «git-worktree» | 반영 | §5 · §6 — 자리의 진실 · worktreeConfig 안 켬 |
| «worktrunk» | 반영 | 있는 것 검토 — 방식만 빌리기 |
| «tcc» | 반영 | §3 — 뿌리 `~/workspace` |
| «issue-69752» | 반영 | §9 — 메모리를 따로 옮김 |
| «issue-73791» | 반영 | 하지 않는 것 — 도구 기본 자리를 따름 |
| «레포» | 반영 | 있는 것 검토 · 상류 · 하류 연계 |
| C1 | 반영 | §7 · AC11–AC14 |
| C2 | 반영 | 하지 않는 것 · §1 |
| C3 | 반영 | §3 · §4 · AC1 · AC15 |
| C4 | 반영 | §4 · AC15 |
| C5 | 반영 | §6 중첩 칸 · AC7 — 거둘 때의 순서는 #393(§8) |
| C6 | 반영 | 왜 · 목표 3 · §6 |
| C7 | 반영 | 하지 않는 것 · §8 — 목록은 판정하지 않음 |
| C8 | 반영 | 하지 않는 것 · 상류 · 하류 연계(E1 이 JSON 을 읽음) |
| C9 | 반영 | 상류 · 하류 연계 |
| D10 | 반영 | §5 · §6 |
| D11 | 반영 | §8 · AC18 |
| D12 | 반영 | §5(잠금 사유에 적지 않음) — 「ghq 처럼」은 S27 로 기각 |
| C13 | 반영 | §9 |
| D14 | 반영 | §3 · §9 |
| D15 | 반영 | 다시 정함 — brief 와 달라진 것 — 메모리만 |
| D16 | 반영 | 테스트할 자리 · §3–§9 — 위험 K1–K9 를 각 절에서 다룸 |
| C17 | 반영 | 제약 · 있는 것 검토 |
| D18 | 반영 | §1 · §2 · §7 |
| D19 | 반영 | 제약 · §6(판정 없음 · 나누기는 실측 뒤) |
| D20 | 반영 | 테스트할 자리 · AC17 |
| D21 | 반영 | §3 · AC1 · AC2 |
| C22 | 반영 | 하지 않는 것 |
| D23 | 반영 | §4 · AC3 |
| OQ1 | 반영 | §5(만든 주체만 기록) |
| OQ2 | 반영 | §9 |
| OQ3 | 반영 | §8 |
| OQ4 | 반영 | 있는 것 검토(Claude Code 청소는 잠그지 않음 · ghq 는 쓰지 않음) |
| OQ5 | 반영 | 다시 정함 — §9 — 메모리만 |
| OQ6 | 반영 | §3–§9 — 위험 K1–K9 를 각 절에서 다룸 |
| OQ7 | 반영 | §5 · §6 · AC6 |
| OQ8 | 반영 | §1 · §2 |
| OQ9 | 반영 | AC17 |
| OQ10 | 반영 | 고른 길 · §5 — 레포 git config |
| OQ11 | 반영 | §6 · AC9 — 사람용 글 + `--json` |
| OQ12 | 반영 | §3(키 이름 · devbrew 가 씀) · §4(겹침은 거부 후 사용자) |
| OQ13 | 반영 | 다시 정함 — §9 — 메모리 옮기기만, 끝남은 hc ls + 프로세스 |
| OQ14 | 반영 | §8 · AC18 |
| OQ15 | 기각 | brief 와 달라진 것 — 범위를 줄임, 잠그지 않음 |
| ST1 | 반영 | 하지 않는 것(원장 · 잠금 사유 · worktreeConfig · WorktreeCreate 훅 없음) · §5 |
| K1 | 반영 | §9 메모리 옮기기 |
| K2 | 반영 | §3 뿌리 `~/workspace` |
| K3 | 반영 | §7 덮지 못하는 것 · §6 주인 모름 |
| K4 | 반영 | §3 · AC2 — 키 하나만, 격리 시험 |
| K5 | 반영 | §6 — 늘 네이티브에서 읽고 사라진 것의 기록을 보임 |
| K6 | 반영 | AC16 — 옛 글자 핀을 지우고 새 핀은 더하지 않음 |
| K7 | 반영 | §5 · AC4 — git config 쓰기 잠금 |
| K8 | 반영 | §4 · AC16 |
| K9 | 기각 | OQ15 와 함께 범위 밖 |
| RC1 | 반영 | §4 — 바뀔 문구 |
| RC5 | 반영 | §4 — 이 기계 띄우기는 그대로 |
| RC7 | 반영 | §7 — 모든 skill 로 넓힌 C1 |
| RC9 | 반영 | §8 |
| RC10 | 반영 | §8 — 중첩 거두기는 #393 |
| RC11 | 반영 | 왜 · §5 |
| RC13 | 반영 | 상류 · 하류 연계(E1) |
| RC14 | 반영 | 상류 · 하류 연계 |
| RC17 | 반영 | §4 — 원격 자원 줄 재사용 그대로 |
| RC18 | 반영 | 하지 않는 것 — worktree 홈은 도구 기본 |
| RC20 | 반영 | §4 · K8 |
| RC22 | 반영 | AC16 |
| RC24 | 반영 | §5 — 잠금 사유는 프로세스 수준뿐, 쓰지 않음 |
| RC26 | 반영 | 상류 · 하류 연계 · §6 |
| RC28 | 반영 | 고른 길 — `## 자원` 은 로드맵 단위라 고르지 않음 |
| RC32 | 반영 | §4 — 원격 자원 줄 그대로 |
| RC36 | 반영 | §6 · §9 |
| RC38 | 반영 | §7 · §8 — agent 결과 경로 |
| RC39 | 반영 | 상류 · 하류 연계 |
| RC40 | 반영 | 있는 것 검토 |
| RC43 | 반영 | §3 — 쓰기는 모듈만, 지휘자 가드는 그대로 |
| RC44 | 반영 | §3 — 고르지 않은 쪽(사용자 설정 파일) |
| RC45 | 기각 | brief 와 달라진 것 — 지침 걷어냄 |
| RC46 | 반영 | §9 |
| RC47 | 반영 | §9 — 본 checkout 키의 메모리를 옮김 |
| RC48 | 기각 | OQ15 와 함께 범위 밖 |
| S1 | 반영 | 왜 · 목표 |
| S2 | 반영 | §5 · §6 |
| S3 | 기각 | `~/Downloads/workspace` → S7 |
| S4 | 반영 | §8 |
| S5 | 반영 | §5 · 있는 것 검토 |
| S6 | 반영 | §9 |
| S7 | 반영 | §3 · §9 |
| S8 | 반영 | 다시 정함 — brief 와 달라진 것 · §9 |
| S9 | 반영 | §3–§9 · 테스트할 자리 |
| S10 | 반영 | 제약 · 있는 것 검토 · §5 |
| S11 | 반영 | §1 · §2 · §7 |
| S12 | 반영 | 제약 · §6 |
| S13 | 반영 | 테스트할 자리 · AC17 |
| S14 | 반영 | 목표 · 왜 |
| S15 | 반영 | 제약 · §6 |
| S16 | 반영 | 고른 길 · §3–§9 — 열린 질문 처분 |
| S17 | 반영 | §3 · AC1 |
| S18 | 반영 | brief 종료 선택 — 설계 결정 없음 |
| S19 | 반영 | 하지 않는 것 |
| S20 | 반영 | 하지 않는 것 |
| S21 | 반영 | 고른 길(git config 후보) |
| S22 | 반영 | 있는 것 검토 — 질문, ghq 를 쓰지 않음으로 이어짐 |
| S23 | 기각 | ghq 방식 — S27 |
| S24 | 반영 | 하지 않는 것(다른 기계 판단) |
| S25 | 기각 | ghq 방식 — S27 |
| S26 | 반영 | C1 · §7 |
| S27 | 반영 | 있는 것 검토(ghq 쓰지 않음 · gh 표준) |
| S28 | 반영 | §4 — 질문, owner 칸 없음으로 이어짐 |
| S29 | 반영 | §3 키 이름 |
| S30 | 반영 | §4 — 질문, owner 칸 없음으로 이어짐 |
| S31 | 기각 | owner 칸 — S32 로 다시 정함 |
| S32 | 반영 | D23 · §4 |
| S33 | 반영 | brief 리뷰 승인(바뀐 절 유지) — 설계 결정 없음 |
| S34 | 반영 | brief 와 달라진 것 — brief 리뷰 승인, 설계 결정 없음 |
| S35 | 반영 | brief 와 달라진 것 — brief 리뷰 승인, 설계 결정 없음 |
| S36 | 반영 | brief 와 달라진 것 — brief 리뷰 승인, 설계 결정 없음 |
| S37 | 반영 | brief 리뷰 추가 라운드 안 엶 — 설계 결정 없음 |

## 결정 기록 (설계 대화 · 2026-12-09)

- 만든 주체의 자리 = 레포 git config — 「b」
- 뿌리 키가 없을 때 devbrew 가 전역 설정에 쓴다 — 「그래」
- 메모리 — 「애매한데 그 레포에서 새로운 지휘가 시작되면 어쩔건데」 · 「메모리는 신경 안쓰면 안돼?」 · 「너무 많은걸 여기서 하려고 하는데」 → 범위를 줄임
- 범위 — 「3번 이 맥에서만 메모리 옮기면 돼 / 2번은 이미 저기 머지 될거니까 우리가 해야할거고 / 1번 이거로 누락되는거들 다 해결되는거 맞아? 원래 우리 목표를 잊은거 아냐?」 → 목표 넷(뿌리 · 배치, 주인 기록, 목록, 메모리 옮기기) — 「그래」
- 길 A + 목록에 상태 — 「그래 그리고 상태도 넣는게 좋지 않나?」 · 상태 칸 — 「맞아」
- 빌더 점검 뒤: 이미 쓰는 도구 그대로 — 「2번은 그렇게 가고」 · 목록을 아는 자리는 skill 안에서만(전역 CLAUDE.md 줄 두지 않음) — 「사용자 전역 CLAUDE.md 에 한 줄 은 어떻게 쓰고 뭐라고 쓸건데, 그리고 전역에 할 필요 있을까도 싶고」 → 「그래」

### Deferred to plan

| # | 항목 |
|---|---|
| 720d5a56#r1.1 | 참고(data_flow) #5-만든-주체-기록 — 주인 기록을 worktree 의 git 관리 이름에 묶었는데 쓸 때 실제와 대조하지 않는다. 다른 도구가 지운 worktree 의 이름을 나중 worktree 가 다시 받으면 옛 주인이 새 worktree 에 붙는다. — 고치면: `own` 은 쓰기 전에 그 키의 하위 칸을 통째로 지우고 새로 쓴다. `list` 는 `.created` 가 그 worktree 의 관리 폴더가 생긴 때보다 이르면 주인 칸을 「주인 기록이 이 worktree 보다 오래됨」(주인 모름의 한 갈래)으로 낸다. AC4 · AC7 에 한 줄씩 더한다. |
| 0b618227#r1.1 | 참고(testing) #acceptance-criteria — 원격 문구를 바꾸면 깨지는 시험 핀의 범위가 수용 기준보다 넓다. 수용 기준은 「같은 경로」 두 문구의 핀만 지우라고 하는데, 같은 시험이 §4 가 바꾸는 「레포를 받아 오지 않고」 걸음과 이웃 문구도 글자로 고정하고 있다. |
| da13f7f5#r2.1 | 참고(ambiguity) #6-목록--상태 — 목록 표가 「기록이 없다」와 「읽지 못했다」를 섞는다. 주인 칸은 git config 읽기 실패도 「주인 모름」으로 내고, 레포 목록을 못 읽거나 뿌리 폴더를 못 열 때의 처리는 「—」로 비어 있다. |
| 13d43aa5#r2.1 | 참고(ambiguity) #9-이-mac-이행-한-번-하는-손일 — 이행 전 「옛 clone 에서 도는 세션이 끝났는지」를 볼 때, 옛 clone 의 worktree 안에서 도는 세션도 세는지가 정해지지 않았다. 이 설계를 쓰는 세션처럼 worktree 에서 도는 세션도 같은 메모리를 쓴다. |
| fccf272b#r2.1 | 참고(ambiguity) #acceptance-criteria — 수용 기준은 여러 프로세스가 함께 써도 키가 사라지지 않는다고 단정하지만, 설계는 「짧게 몇 번」 다시 시도한 뒤 실패하면 경고만 낸다고 해 두 문장이 다른 것을 약속한다. |
| 9e1f84a8#r2.1 | 참고(ambiguity) #4-배치--hc-로-띄우기 — 다른 서버의 레포 자리를 무엇으로 정하는지 절마다 다르게 적혀 있다. §4 는 그 서버의 뿌리 키를 hc exec 로 바로 읽는다고 하고, 상류 · 하류 연계는 원격 띄우기가 이 모듈의 root · repo-path 를 부른다고 한다. 겹친 레포를 거부하는 처리에도 다른 판단처럼 「모델 판단」 표시가 없다. — 고치면: 상류 · 하류 연계의 「원격 띄우기가 `root` · `repo-path` 를 부른다」를 「원격 띄우기는 그 서버의 `devbrew.workspaceRoot` 를 `hc exec --on <서버>` 로 읽고 `/<repo>` 를 붙인다(이 기계의 모듈을 부르지 않는다). 이름이 같은 다른 레포는 원격 지시서의 「같은 레포인지」 확인(브랜치 끝 커밋 대조)이 막는다」로 고친다. §3 의 「지휘자의 원격 띄우기(그 서버의 뿌리 · §4)」도 같은 뜻으로 맞춘다. §4 의 「OQ12 처분 — 드문 경우라 규칙을 더 짜지 않는다」 뒤에 「(모델 판단)」을 단다. |

## 결정 기록

- docreview 계수 — spec-distill-59ec298a/2026-12-09-hc-workspace-convention-desig-a44a7c36266d4539 r1: advice_new=2 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-09-hc-workspace-convention-desig-a44a7c36266d4539 r2: advice_new=4 · advice_repeat=2 · mc_preexisting_new=0

### 정리한 미룸

- 뿌리 키가 절대경로인지 확인 — 손으로 적은 `~` · 상대경로를 거르거나 풀기(`workspace.py` `get_root`) → 옮김 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
- 관리 이름을 못 읽은 것(git 읽기 실패)을 「맨 위 아님」 과 갈라 경고하기(`workspace.py` `admin_name` · `owner_record.admin_name`) · 그 경고가 「지우지 못했다」 로 읽히지 않게 문구 고치기 → 옮김 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
- 합치기 검사 사본 지우기에서 폴더까지 못 지웠을 때 남았다고 알리고 prune 안내는 지웠을 때만 · docstring 의 「rmtree 뒤 prune」 고치기(`merge_check.py` `drop_copy`) → 옮김 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
- 원격 지시서가 서버 접속 실패를 「레포 없음」 으로 읽지 않게 하기(`conductor-remote.md` 2단계) · qg 경고에 사유가 비면 rc 싣기(`qg-worktree.sh` `ws_record`) · 지금 폴더를 못 읽으면 목록 사유에 적기(`workspace.py` `collect`) → 옮김 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
- 시험 빈 곳 — 서버 `_path_kind` 실패 갈래 · `hc_sessions` 알아볼 수 없는 출력 · known + 사유 owner 칸 · 사본 git 지우기 실패 갈래의 disown → 옮김 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
- 시험 품질 — AC5 실패를 레포 함수 가짜 대신 `config.lock` 으로 만들기 · `test_sessions_from_process` 원천 좁히기 · `test_workspace.py` 머리에 레포를 새로 세우는 이유 한 줄 → 옮김 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
- 주석 · 약속 문서 사실 맞추기 — 다른 레포 안에 둔 worktree 의 `disown --repo` 조건 · 「빈 출력과 rc 0 으로 없음을 내지 않는다」 의 범위 · 지금 레포를 함께 보는 조건 · `_repos_under` 의 뿌리 폴더 없음 갈래 · 오류 난 레포의 `path` · `_dirty_cell` 의 「(리뷰 재현)」 · `disown` docstring 나누기 · 전체 목록 시간(7–9초) → 옮김 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
