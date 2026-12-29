# 작업 자리 약속

레포가 어디 있고, worktree 를 누가 왜 만들었는지 잊지 않게 하는 약속이다. 모듈은 `workspace.py`
(`plugins/<이름>/scripts/workspace.py`)다. 아래 표기에서 `workspace.py` 는 그 경로를 줄여 쓴 것이다.

## 약속

| 약속 | 어떻게 |
|---|---|
| 뿌리 | 기계마다 git 전역 키 `devbrew.workspaceRoot` 에 적는다. `workspace.py root` 가 읽고 `set-root <경로>` 가 쓴다. 기록에 없으면 그것이 필요한 skill 이 묻고 `set-root` 로 적는다. |
| 배치 | 레포는 `<뿌리>/<레포 이름>` 에 둔다. `repo-path <레포 이름>` 이 그 자리를 낸다. 레포 안의 자리는 도구 기본에 둔다. |
| 만들면 `own` | worktree 를 만든 직후 `own` 으로 주인을 적는다. 스스로 지우면 지우기 전에 관리 이름을 잡아 두고, 지운 직후 `disown --name` 으로 그 기록을 지운다(이름을 못 잡았으면 `disown --worktree`). 실패해도 부른 쪽은 하던 일을 막지 않는다. |
| 어디 있나 | `list` 가 답한다. 자리를 따로 적은 파일은 없다. |
| 판정 | 목록은 판정하지 않는다. 「지워도 된다」 칸은 없다. |

## 명령

| 명령 | 하는 일 |
|---|---|
| `root [--on <서버>]` | 뿌리를 절대경로로 낸다. |
| `set-root <경로> [--on <서버>]` | 뿌리 키 하나만 쓴다. 폴더가 없으면 만든다. 쓴 명령을 한 줄로 낸다. |
| `repo-path <이름> [--origin <주소>] [--on <서버>]` | `<뿌리>/<이름>` 을 낸다. 폴더가 없어도 경로만 낸다. 그 자리에 폴더가 아닌 것이 있으면 거부한다. 폴더가 있고 `--origin` 을 주었는데 그 폴더가 레포의 맨 위가 아니거나 · origin 이 없거나 · `--origin` 과 다르면 건드리지 않고 거부한다. |
| `own --worktree <경로> [--session <id>] [--epic <로드맵/에픽>] [--purpose <글>] [--pid <번호>] [--tmp <절대경로>]` | 레포 공용 git config 에 `devbrew.worktree.<관리 이름>.*` 로 주인 기록을 쓴다(칸은 「주인 기록」 절). worktree 의 경로는 적지 않는다. `--session` 이 없으면 `CLAUDE_CODE_SESSION_ID`, `--pid` 가 없으면 `CLAUDE_PID` 를 쓴다. 값이 없거나 빈 칸은 쓰지 않는다. |
| `disown --worktree <경로> [--repo <레포>]` | 그 worktree 의 주인 키를 지운다. 지울 키가 없으면 rc 0. |
| `disown --name <관리 이름> --repo <레포>` | 지우기 전에 잡아 둔 관리 이름의 주인 키만 짐작 없이 지운다. 지울 키가 없으면 rc 0. |
| `list [--json] [--brief] [--repo <경로>]…` | 뿌리 바로 아래 레포(한 층)와 `--repo` 로 준 레포의 worktree 목록. 읽기만 한다. |

- `--on <서버>`: `root` · `set-root` · `repo-path` 에서 `hc exec --on <서버>` 로 그 서버에서 같은 일을 한다. `hc` 가 없으면 rc 4. `set-root --on` 의 경로는 그 서버의 절대경로여야 한다.
- `own` · `disown` 은 성공하면 stdout 에 `devbrew.worktree.<관리 이름>` 을 낸다. stdout 에 다른 것을 실어야 하는 부른 쪽은 이 줄을 버린다.
  - `disown` 은 관리 이름을 찾았을 때 그 기록이 있었는지와 상관없이 이 줄을 낸다. 줄이 있다고 지운 기록이 있었다는 뜻은 아니다.
  - `disown` 이 줄을 내지 않는 것은 지울 이름을 찾지 못한 경우(후보 없음 · 안쪽 폴더 · 메인 체크아웃)뿐이다. 단, git 에 아직 등록된 worktree 자리면 안쪽 폴더로 읽혀도 그 관리 이름을 찾는다(아래).
- `own` · `disown` 은 worktree 의 맨 위 폴더만 받는다.
  - `own` 에 안쪽 폴더나 메인 체크아웃을 주면 rc 3.
  - `disown` 에 안쪽 폴더나 메인 체크아웃을 주면 아무것도 지우지 않고 rc 0.
    단, git 에 아직 등록된 worktree 자리(.git 파일만 사라져 안쪽 폴더로 읽히는 자리 포함)면 그 관리 이름으로 지운다.
- `disown` 이 이미 지워진 worktree 의 레포를 찾는 길은 둘뿐이다. 지금 폴더(cwd)는 보지 않는다.
  - `--repo` 로 준 레포.
  - `--repo` 가 없으면 경로 자신 또는 남아 있는 가장 가까운 조상.
  - 레포를 못 찾으면 「없음」 이 아니라 rc 4. 레포 폴더 밖에 두었던 worktree 는 남은 조상이 레포가 아니라 이렇게 된다. 레포를 아는 쪽은 `--repo` 를 준다.
  - 후보 키가 둘 이상이라 하나를 못 고르면 아무것도 지우지 않고 rc 4.
  - git 관리 폴더 목록(`<공통 git 폴더>/worktrees`)을 읽지 못하면 짐작하지 않고 rc 4.
- `disown --name` 은 짐작하지 않는다. worktree 를 스스로 지우는 쪽이 지우기 전에 잡아 둔 관리 이름을 준다.
  - 레포는 `--repo` 로만 받는다. 없으면 rc 2.
  - `--worktree` 와 함께 주거나 이름이 폴더 한 마디가 아니면(`/` · `.` · `..` · 공백 · 제어 문자) rc 2.
- 다른 서버에 만든 worktree 에는 `own` 을 부르지 않는다. 그 기록은 그 서버의 자원 줄(`<서버>:<경로>`)이다. 목록은 이 기계의 것만 보인다.

## 주인 기록

`devbrew.worktree.<관리 이름>` 의 칸이다.

| 칸 | 값 | 없으면 |
|---|---|---|
| `session` | 만든 Claude 세션의 id | 어느 세션인지 모른다 |
| `epic` | `<로드맵>/<에픽>` | 에픽에 묶이지 않았거나 적지 않았다 |
| `purpose` | 쓰임 | 적지 않았다 |
| `created` | 기록을 쓴 시각(UTC, `YYYY-MM-DDTHH:MM:SSZ`) | 이 worktree 보다 오래된 기록인지 가리지 못한다 |
| `pid` | 만든 세션의 프로세스 번호(숫자) | 지우는 쪽은 agent 잠금에 적힌 번호로 가린다. 거기에도 없으면 끝났는지 몰라 남긴다 |
| `tmp` | 짝이 되는 임시 폴더의 절대경로 | 짝을 모른다. 지우는 쪽은 남긴다 |

- `pid` · `tmp` 가 없는 옛 기록도 그대로 읽는다.
- `own` 은 `pid` 로 쓸 값이 숫자가 아니면 그 칸을 쓰지 않는다.

## 종료 코드

| rc | 뜻 | 예 |
|---|---|---|
| 0 | 끝남 | 값을 냈다 · 썼다 · 지울 것이 없었다 · 목록을 냈다 |
| 1 | 기록 없음 | `root` · `repo-path` 에서 뿌리 키가 없다 |
| 2 | 사용법 오류 | 인자 오류 · 빈 `--on` · 폴더 하나가 아닌 레포 이름 · `set-root --on` 에 상대경로 · `disown --name` 의 틀린 이름 · `--repo` 없음 · `--worktree` 와 함께 |
| 3 | 거부 | `repo-path` 의 자리에 폴더가 아닌 것이 있다 · `repo-path --origin` 의 폴더가 레포의 맨 위가 아니다 · origin 이 없다 · origin 이 다르다 · `own` 이 받지 않는 폴더(안쪽 폴더 · 메인 체크아웃) |
| 4 | 실패 | 읽거나 쓰지 못했다 · 레포를 찾지 못했다 · 기록된 뿌리가 절대경로가 아니다 · `hc` 없음 · 잠금이 풀리지 않았다 · 예상 못 한 오류(사유 한 줄) |

- `list` 는 낼 것이 없어도, `disown` 은 지울 것이 없어도 rc 0 이다. 그 밖에는 빈 출력과 rc 0 으로 「없음」 을 내지 않는다.
- 기록 없음 · 사용법 오류 · 거부 · 실패의 사유는 stderr 에 나온다.
- `list` 는 읽지 못한 원천이 있어도 rc 0 이다. 못 읽은 것은 칸에 적힌다.
- `own` · `disown` 은 설정 파일 잠금 실패에만 짧게 여러 번 다시 해 보고, 그래도 안 되면 rc 4.
- `own` 이 칸을 쓰다 실패하면 그 worktree 의 절을 다시 지운다. 반쪽 기록을 남기지 않는다.

## `list --json`

- 사람용 글과 같은 자료에서 나온다.
- 칸마다 세 상태를 가른다. 서로 바꿔 읽지 않는다.

| 상태 | 모양 |
|---|---|
| 값 | 값이 있다(`value` 가 참 · 거짓, 또는 `state` 가 `known` · `stale` · `seen` · `ok`) |
| 기록 없음 | 읽었고 없다(`state: "none"` · `"none_visible"`) |
| 알 수 없음 | 못 읽었다. 사유는 `알 수 없음 — <사유>`. 값이 빈 모양은 칸마다 다르다(아래 표) |

- 「못 읽었다」 의 신호는 사유가 `알 수 없음 — ` 로 시작하는 것 하나뿐이다. 값이 `null` 이라고 못 읽은 것이 아니다.
  - `merged` 는 detached worktree 에서 `value: null` 이고 사유가 `알 수 없음 — ` 로 시작하지 않는다(브랜치가 없다). 읽지 못한 것이 아니라 「해당 없음」 이다.
  - `owner` 는 `state: "known"` 이어도 `reason` 이 있을 수 있다(주인 기록이 이 worktree 보다 오래됐는지 가리지 못했다). 주인 칸은 읽혔고 사유는 덧붙은 설명이다.

### 최상위

| 칸 | 뜻 |
|---|---|
| `root` | `path` · `state`(`ok` · `none` · `unknown`) · `reason`. `state` 가 `ok` 가 아니면(`none` · `unknown`) 지금 레포와 `--repo` 의 것만 보인다. `ok` 여도 `reason` 이 있을 수 있다(예: 뿌리 폴더가 없다). 뿌리 때문에 묻지 않는다. |
| `sources` | 세션 원천 둘 `hc` · `processes` 마다 `state`(`ok` · `unknown`) · `reason` |
| `repos` | 레포 목록 |

### 레포

| 칸 | 뜻 |
|---|---|
| `path` | 레포의 메인 체크아웃. `error` 가 있으면 찾아본 경로 그대로다(메인 체크아웃이 아닐 수 있다) |
| `error` | 못 읽은 레포면 `알 수 없음 — <사유>`, 아니면 `null` |
| `worktrees` | worktree 목록. `error` 가 있으면 `null` |
| `orphan_owner_keys` | worktree 가 없는데 남은 주인 키 `[{name, session, epic, purpose, created, pid, tmp}]` (사라진 것의 기록). 못 읽으면 `null` |
| `orphan_owner_keys_reason` | 모든 레포에 있다. 못 읽었을 때만 사유가 있고 아니면 `null` |

### worktree

| 칸 | 뜻 |
|---|---|
| `path` · `main` · `branch` · `head` | `git worktree list --porcelain` 의 값. `main` 은 메인 체크아웃. detached 면 `branch` 가 `null` |
| `nested_in` | 다른 링크된 worktree 아래에 있으면 그 경로, 아니면 `null`. 메인 체크아웃 아래는 중첩이 아니다 |
| `locked` | 잠겼으면 사유 글(사유가 없으면 빈 글), 아니면 `null` |
| `prunable` | 폴더가 사라졌는데 등록이 남았으면 `true` |
| `sessions` | `state`: `seen`(`seen` 에 `{source, id}` 목록) · `none_visible` · `unknown`. `unknown` 이면 `seen` 은 빈 목록이고 `reason` 이 있다. `seen[].source` 는 `"hc"` 또는 `"process"`(단수)이며, 최상위 `sources` 의 키 `hc` · `processes` 와 글자가 다르다 |
| `dirty` | 안 커밋한 변경. `value`(참 · 거짓) · `reason`. 못 읽으면 `value` 가 `null` |
| `merged` | 브랜치가 기본 브랜치의 조상인가. `value` · `reason`. detached 나 기본 브랜치를 못 정하면 `value` 가 `null` + 사유 |
| `owner` | `state`: `known` · `none` · `unknown` · `stale`. `session` · `epic` · `purpose` · `created` · `pid` · `tmp` · `reason`. `unknown` 이면 그 여섯 칸이 `null` 이고 `reason` 이 `알 수 없음 — <사유>` |

- `owner.state`
  - `none`: 기록이 없다(메인 체크아웃은 늘 이쪽이고 `reason` 에 그 말이 있다).
  - `stale`: 기록은 있으나 이 worktree 가 만들어지기 전에 쓴 것이다(관리 이름이 다시 쓰였다). 이 worktree 의 주인으로 읽지 않는다.
- `--brief`
  - 세션 · 안 커밋한 변경 · 머지됨을 읽지 않는다. 그 칸은 모두 `알 수 없음` 으로 시작하는 사유를 낸다. 부르는 쪽은 글자 전체가 아니라 이 앞부분으로 가른다.
  - `dirty` · `merged` 와 `sources.*` 의 `reason` 은 `알 수 없음 — --brief 라 읽지 않았다`.
  - `sessions.reason` 은 원천별로 이어 붙은 `알 수 없음 — hc: --brief 라 읽지 않았다; processes: --brief 라 읽지 않았다`.
  - 시간(2026-12-10, 이 Mac, 레포 하나에 worktree 가 150여 개): 전체 목록 약 7초, `--brief` 약 0.1초.

## 한계

| 한계 | 내용 |
|---|---|
| 이 기계 것만 | 목록은 이 기계의 레포만 본다. 다른 서버의 worktree 는 그 서버의 자원 줄이 기록이다. |
| 세션 칸 | 두 원천이 보는 것만 본다. `hc ls --json --all` 의 live 터미널 작업 폴더와 claude 프로세스의 작업 폴더다. 한 프로세스 안에서 도는 하위 agent(`agent-*` 등)는 둘 다 못 본다. 그래서 「안 씀」이 아니라 「보이는 세션 없음」(`none_visible`)이다. |
| 프로세스 원천 | 실행 파일 경로의 마지막 성분이 `claude` 인 프로세스만 본다. `node …/cli.js` 처럼 다른 모양으로 뜬 claude 는 이 원천에 보이지 않는다. |
| 안 커밋한 변경 | 작업 트리는 보통 파일의 stat 정보로 견주고, racy 항목만 내용을 다시 읽는다. 만지기만 한 파일도 변경으로 나올 수 있다(변경 쪽으로 틀린다). 레포 설정의 fsmonitor · 필터 명령은 돌리지 않는다. |
| 시간 제한 | 바깥 명령 하나에 20초를 준다. 넘기면 그 칸이 「알 수 없음 — 사유」다. |
| 주인 모름 | devbrew 밖에서 만든 worktree 와 결과를 받지 못한 하니스의 `agent-*` 는 `owner.state` 가 `none` 으로 보인다. |
| 주인 키의 단위 | 키는 git 이 붙인 관리 이름이다. 같은 이름이 다시 쓰이면 `stale` 로 가려낸다. |
