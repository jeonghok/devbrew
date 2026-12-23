# 하나짜리 일을 리더로 넘긴다

나누지 않은 일을 에픽 하나(E1)짜리 로드맵으로 만들고, 그 로드맵이 기본 브랜치에 머지되면 리더(`spec-distill:epic-conductor`)를 부른다. 절은 위에서 아래로 차례대로 따른다.

| 어디서 왔나 | 이 글의 이름 | 로드맵 PR 의 머지 |
|---|---|---|
| 컨텍스트 쌓기의 끝(하나짜리 brief) | 컨텍스트 쌓기를 거친 일 | 「올리기와 머지」 의 조건을 본다 |
| 로드맵 잡기에서 「spec 하나로」 로 돌아온 일 | 컨텍스트 쌓기를 거친 일 | 늘 묻는다 |
| spec-review 승인(설계문서에 `roadmap:` 줄이 없다) | 바로 설계한 일 | 「올리기와 머지」 의 조건을 본다 |

읽는 법:

- `<SD>` 는 spec-distill 플러그인 폴더의 절대경로다. 빌려 쓰는 펜스의 플러그인 루트 변수도 이 값으로 바꾼다.
- `<지금 자리>` 는 이 세션이 선 작업 트리의 꼭대기(`git rev-parse --show-toplevel`)다. 끝까지 여기에 머문다. 다른 worktree 의 일은 `--root` · `git -C` · 절대경로로 한다.
- 명령의 자리표는 작은따옴표째 두고 안의 글만 바꾼다. 값에 작은따옴표가 있으면 `'\''` 로 쓴다. 사용자의 글에 든 백틱이나 `$` 를 셸이 풀지 않게 하려는 것이다.
- `single_roadmap.py` 의 판결은 표준 출력의 첫 줄이다. 빌려 쓰는 펜스의 판결은 각 파일이 적은 대로 읽는다.
- `/spec-distill:roadmap-draft` 는 부르지 않고 그 펜스만 쓴다. 그 skill 의 진입은 `분해됨` 줄이 없는 brief 에서 멈춘다. brief 에 `분해됨` 줄을 더하지도 않는다.

## 갈 수 있는 레포인지

게이트를 띄우기 전에 돈다.

```bash
python3 "<SD>/scripts/single_roadmap.py" usable
```

- `leader-usable: YES` — 게이트의 첫 선택지가 리더로 간다. 그 이름은 부르는 자리가 정한다(둘째 질문이 있으면 「확정하고 이어서 다음 단계로」). 그것을 고르면 아래 「만들기」 로 간다.
- `leader-usable: NO <이유>` — 게이트는 지금 이름의 선택지로 뜨고, 게이트 앞 글에 그 이유를 한 줄로 보인다. 그 뒤는 지금 길(brainstorming · writing-plans) 그대로이고, 아래 절은 따르지 않는다. 판결 줄이 없을 때도 이렇게 하고, 받은 출력을 이유로 보인다.
- 로드맵 잡기에서 돌아온 일에는 게이트가 없다. `NO` 면 로드맵을 만들지 않고, 이유 한 줄과 그 자리의 brainstorming 줄을 보이고 끝낸다.

## 만들기

만들 표를 화면에 보여 승인받지 않는다.

| | 컨텍스트 쌓기를 거친 일 | 바로 설계한 일 |
|---|---|---|
| 앞선 걸음 | brief · audit · 상태 파일이 커밋돼 있다 | 설계문서에 `roadmap:` 줄과 승인 줄을 적어 작업 브랜치에 커밋한다 |
| 로드맵이 실리는 자리 | 지금 브랜치 | 기본 브랜치에서 만든 새 브랜치 `<접두>roadmap-<주제>` 의 전용 worktree |
| brief | 그 brief | `short-brief` 가 낸 것 |
| 에픽 브랜치 | 스크립트가 짓는다(`<지금 브랜치>-e1`) | 지금 작업 브랜치 |

### 표에 넣을 값

| 자리 | 넣는 글 |
|---|---|
| `--name` | brief 나 설계문서의 제목에서 딴 짧은 에픽 이름 |
| `--intent` · `--scope` | brief 의 Goal · Non-goal, 또는 설계문서의 제목과 목표에서 각각 한 줄로 쓴다. 범위는 `한다 … / 안 한다 …` 꼴이다 |
| `--paths` | brief 의 조사 근거나 설계문서가 고친다고 적은 경로(쉼표로 잇는다). 모르면 `없음` |
| `--approval` | 사용자가 게이트에서 고른 선택지 글자. 기타 칸이면 적은 글이고, 여러 줄이면 줄바꿈만 빈칸으로 바꾼다 |
| `--date` | 오늘 날짜(`YYYY-MM-DD`) |
| `--flow` · `--output` | 끝 게이트의 둘째 질문에서 다른 다음 단계를 골랐을 때만 함께 더한다. 산출물은 그 단계가 남기는 파일의 레포 상대경로이고(계획부터 시작하면 계획 파일), 제안을 낼 때 함께 정한다. 댈 수 없는 제안을 골랐으면 `make` 를 부르지 않고 「되지 않을 때」 로 간다 |

### 컨텍스트 쌓기를 거친 일

`<brief>` 는 `<지금 자리>` 기준 상대경로다.

```bash
python3 "<SD>/scripts/single_roadmap.py" --root '<지금 자리>' make --brief '<brief>' --name '<이름>' --intent '<의도>' --scope '<범위>' --paths '<경로>' --approval '<고른 글>' --date '<오늘>'
```

첫 줄이 `single-roadmap: CREATED <로드맵 레포 상대경로>` 면 그 경로를 적어 두고 「올리기와 머지」 로 간다.

### 바로 설계한 일

아래 차례를 지킨다. 설계문서에 적을 로드맵 경로는 brief 이름에서 나오고, 승인 줄 펜스는 `roadmap:` 줄이 있는 설계문서에서 돌기 때문이다.

**1. 전용 worktree.** `<주제>` 는 설계문서 파일 이름에서 날짜와 끝의 `-design` 을 뗀 것이다.

```bash
git fetch origin
python3 "<SD>/scripts/repo_defaults.py" default-branch
python3 "<SD>/scripts/repo_defaults.py" get branch_prefix
python3 "<SD>/scripts/conductor_ledger.py" worktree-path --name 'roadmap-<주제>'
git worktree add '<위 명령이 낸 경로>' -b '<접두>roadmap-<주제>' 'origin/<기본 브랜치>'
git -C '<만든 자리>' status --short
```

- 만들기가 거절되거나 만든 자리에서 git 이 막히면 `<지금 자리>` 안쪽에 다시 만든다 — 위 경로에서 메인 체크아웃 꼭대기를 `<지금 자리>` 로 바꾼 경로다. 격리된 worktree 의 세션에서 만들기는 됐는데 그 자리의 git 이 막힌 일이 있었다(2026-12-23 실측).
- 다시 만들기 전에 앞서 만든 빈 worktree 와 브랜치를 치운다(`git worktree remove '<만든 자리>'` · `git branch -d '<접두>roadmap-<주제>'`). `--force` 를 붙이지 않는다. 그 자리에 커밋하지 않은 변경이 있으면 치우지 않고 경로를 보인 뒤 멈춘다(「되지 않을 때」). 다른 이유로 치우지 못해도 같다.
- 안쪽에서도 막히면 「되지 않을 때」 로 간다.

**2. 짧은 brief.** 설계문서가 온전한 brief 를 가리키면 스크립트가 새로 만들지 않고 그것을 쓴다.

```bash
python3 "<SD>/scripts/single_roadmap.py" --root '<로드맵 worktree>' short-brief --spec '<설계문서 절대경로>' --from '<작업 브랜치>' --origin '<첫 요청 글 파일>'
```

- `--from` 은 늘 준다. 가리키는 파일이 로드맵 worktree 에 없으면 작업 브랜치의 커밋에서 읽는다.
- `--origin` 은 이 대화에서 사용자가 이 일을 처음 청한 글을 그대로 옮긴 임시 파일이다. 스크립트는 받은 글자 그대로 싣는다. 그러니 파일에 쓰기 전에 token · key · credential 로 보이는 값을 `<REDACTED>` 나 `<REDACTED:라벨>` 로 가린다. 그런 글이 이 대화에 없으면 지어내지 않고 `--origin` 을 뺀다.
- 첫 줄 `short-brief: CREATED <brief>` 나 `short-brief: EXISTING <brief>` 의 경로가 아래의 `<brief>` 다.
- 새로 만든 짧은 brief 는 `check_brief.py gate` 를 지나지 못한다. 그 관문이나 `reviewing-brief` 로 보내지 않는다.

**3. 로드맵 경로.** 만들어질 자리를 먼저 얻는다. `roadmap-path: NAMED <로드맵 레포 상대경로>` 가 아니면 「되지 않을 때」 로 간다.

```bash
python3 "<SD>/scripts/single_roadmap.py" --root '<로드맵 worktree>' path --brief '<brief>'
```

**4. 설계문서.** 작업 브랜치에서 한다.

```bash
python3 "<SD>/scripts/single_roadmap.py" --root '<지금 자리>' link-spec --spec '<설계문서 절대경로>' --roadmap '<로드맵 레포 상대경로>'
```

- `spec-link: ADDED` 나 `spec-link: PRESENT` 면 `<SD>/skills/spec-review/SKILL.md` 의 `roadmap-approval` 펜스로 승인 줄을 적고, 이어서 `spec-commit` 펜스로 커밋한다. 두 펜스 앞에 `spec_path`(설계문서 절대경로)를, 첫 펜스 앞에는 `approval_choice`(고른 글)도 대입한다.
- 승인 줄을 적지 못했으면 나온 줄을 보이고 커밋으로 간다 — 리더가 승인을 다시 물을 뿐이다. `spec-commit: REFUSED` 면 「되지 않을 때」 로 간다.

**5. 로드맵.** `--spec` 은 설계문서의 레포 상대경로다.

```bash
python3 "<SD>/scripts/single_roadmap.py" --root '<로드맵 worktree>' make --brief '<brief>' --spec '<설계문서 레포 상대경로>' --branch '<작업 브랜치>' --name '<이름>' --intent '<의도>' --scope '<범위>' --paths '<경로>' --approval '<고른 글>' --date '<오늘>'
```

첫 줄이 `single-roadmap: CREATED` 로 시작하면 「올리기와 머지」 로 간다.

## 올리기와 머지

로드맵 잡기의 펜스를 그대로 쓴다. 펜스마다 `BRIEF` 자리표를 brief 의 절대경로로 바꾼다 — 바로 설계한 일이면 로드맵 worktree 안의 brief 다. 펜스는 그 brief 가 있는 작업 트리에서 돌므로 자리를 옮기지 않는다. 나온 `[spec-distill]` 줄과 `roadmap-path: REFUSED` 줄은 그대로 보인다.

1. **커밋** — `<SD>/skills/roadmap-draft/SKILL.md` 의 `roadmap-commit` 펜스. 「커밋했다」 나 「이미 커밋돼 있다」 줄이 나왔을 때만 2 로 간다. 그 밖에는 PR 펜스로 가지 않고 「되지 않을 때」 로 간다.
2. **PR** — `<SD>/skills/roadmap-draft/references/pr-merge.md` 를 읽고 그 1 의 `roadmap-pr` 펜스를 돈다. `roadmap-pr: OPEN <PR 주소>` 면 3 으로, `roadmap-pr: NONE` 이면 「되지 않을 때」 로 간다.
3. **머지를 물을지** — 묻지 않는 것은 둘 다 맞을 때뿐이다: (가) 사용자가 머지까지 밝힌 선택지를 골랐거나 기타 칸에서 머지에 동의했다. (나) PR 펜스가 `roadmap-pr-files: ONLY` 를 냈다.
   - `MIXED` · `UNKNOWN` 이면 그 파일의 「2. 머지 묻기」 대로 파일 목록을 보이고 묻는다.
   - 로드맵 잡기에서 「spec 하나로」 로 돌아온 일은 (나) 와 상관없이 늘 묻는다.
   - 사용자가 머지에 동의했는지 이 대화에서 확인할 수 없으면(새 세션에서 이은 일 등) 묻는다.
4. **검사 기다리기와 머지** — 그 파일의 「3. 머지」 대로 `roadmap-merge` 펜스를 백그라운드로 돌리고 판결을 기다린다. 판결 줄이 없고 `roadmap-merge-requested:` 줄이 있으면 `roadmap-merge-recheck` 펜스를 돈다.
   - 3 에서 묻지 않았으면 기다림 줄의 `머지 뒤 할 일:` 은 게이트에서 고른 답이 정한다. 그 답을 머지 질문의 답처럼 읽는다.
   - 물었더라도 게이트의 기타 칸에 「`/new` 후」 나 바로 지휘를 시작하지 말라는 말을 적었으면, 머지 질문에서 「머지」 를 골라도 그 말이 남는다.

판결을 받은 턴에는 아래 「리더로 넘기기」 를 따른다.

## 리더로 넘기기

머지 뒤에 무엇을 할지는 그 파일의 「머지 뒤」 갈래가 정한다 — 리더를 부르지 않는 갈래(「`/new` 후」 · 지금 시작하지 말라는 말 · 기다리는 중의 「그만둬」 와 다른 일)도 거기 있다. 여기서 더하는 것은 넷이다.

- `roadmap-merge: MERGED` 면 갈래가 리더를 부르든 리더 줄을 보이든 그 앞에 아래 1 · 2 를 한다. `NONE` 이거나 사용자가 직접 머지하겠다고 했으면 1 · 2 를 하지 않는다 — 리더가 걸음 3 에서 정리한다.
- 그 턴에 사용자가 다른 일을 시켰으면, 1 · 2 가 되지 않았어도 줄에서 턴을 끝내지 않고 그 일을 한다.
- 갈래가 말하는 로드맵 절대경로는 `<지금 자리>` 에 로드맵의 레포 상대경로를 이은 것이고, 위치도 `<지금 자리>` 다. 로드맵 worktree 의 경로는 정리 뒤에 없어지므로 어느 갈래에서도 쓰지 않는다. 지금 자리에 그 파일이 아직 없어도 된다 — 리더는 기본 브랜치에서 읽는다.
- 기다리는 중의 「그만둬」 는 기다림을 그만두는 것으로 읽는다. 로드맵까지 그만두겠다는 말이면 「그만둘 때」 로 간다.

1. **받기.** 머지 펜스가 머지 뒤 origin 을 받는다. 출력에 「머지 뒤 origin 을 받지 못했다」 줄이 있을 때만 `git fetch origin` 을 돈다. 되면 「원격을 받음」 인 갈래로 잇고, 그것도 실패하면 「되지 않을 때」 로 간다. 받지 않으면 아래 정리가 낡은 기본 브랜치와 견주고, 리더가 로드맵을 찾지 못한다.
2. **정리 — 바로 설계한 일만.** 지금 자리가 쥔 작업 브랜치를 놓고 로드맵 worktree 를 지운다. `<상태 파일>` 은 `<brief>` 의 끝 `.md` 를 `.state.md` 로 바꾼 것이다.

   ```bash
   python3 "<SD>/scripts/single_roadmap.py" --root '<지금 자리>' release --branch '<작업 브랜치>' --state '<상태 파일>' --roadmap-worktree '<로드맵 worktree>'
   ```

   - `release: DONE` 으로 시작하면 이어 간다. 뒤에 남은 worktree 의 경로와 이유가 붙어 있으면 그 줄을 그대로 보이고 이어 간다.
   - `release: KEPT <사유>` 면 리더를 부르지 않는다. 그 줄을 보이고 「되지 않을 때」 로 간다.
3. **「머지 뒤」 의 갈래.** 리더를 부르는 갈래면 같은 턴에 Skill 도구로 `spec-distill:epic-conductor` 를 `<로드맵 절대경로>` 인자로 부른다. 그 밖의 갈래면 부르지 않고 그 갈래가 적은 줄을 보인다.

바로 설계한 일은 설계문서에 승인 줄이 있으므로, 리더가 계획 담당자부터 보낸다.

## 기타 칸

끝 게이트와 spec-review 승인 게이트의 기타 칸에 똑같이 건다.

- **「여기서 계속」** — 첫 선택지처럼 가되 로드맵 PR 의 머지는 묻는다. 기타 칸에 머지해도 된다고 함께 적었으면 「올리기와 머지」 3 의 (가) 가 맞은 것이다.
- **「`/new` 후」** — 문서 커밋 · 만들기 · PR 열기까지 한다. 머지는 기타 칸에 동의가 없으면 묻는다.
  - 머지됐으면 「리더로 넘기기」 의 1 · 2 까지 하고, 리더를 부르는 대신 `/new` 와 `/spec-distill:epic-conductor <로드맵 절대경로>` 두 줄을 보이고 멈춘다.
  - 머지되지 않았으면 PR 을 머지한 뒤에 그 두 줄을 치라고 알리고 멈춘다. 정리는 하지 않는다 — 리더가 걸음 3 에서 잇는다.
  - 둘째 줄은 언제나 리더 줄이다. brainstorming 줄이나 writing-plans 줄을 보이지 않는다.

## 되지 않을 때

만들기 · 커밋 · PR · 머지 · 정리 · 리더 부르기 가운데 하나라도 되지 않으면 사유 한 줄과 다음에 칠 줄을 보이고 턴을 끝낸다. 되지 않은 것은 판결 줄이 `REFUSED` · `KEPT` · `NONE` 이거나, 판결 줄이 없거나, 명령이 사용법 오류(종료 코드 2)로 끝났거나, Skill 도구가 거부한 것이다.

brainstorming 이나 writing-plans 로 이어 가지 않는다.

스크립트는 사유만 낸다. 다음에 칠 줄은 여기서 정한다.

| 멈춘 때 | 다음에 칠 줄 |
|---|---|
| 로드맵 PR 이 열리기 전 | 사유를 고친 뒤 이 일을 이으라는 한 줄. 새 세션에서 쳐도 이을 수 있게 이 파일 · brief(없으면 설계문서) · 로드맵 worktree(있으면)의 절대경로와 다시 시작할 걸음을 담는다 |
| PR 은 열렸고 머지되지 않았다 | PR 주소와 함께 `/spec-distill:epic-conductor <로드맵 절대경로>`. PR 이 머지된 뒤에 치라고 알린다 |
| 머지된 뒤(받기 · 정리 · 리더 부르기) | `/spec-distill:epic-conductor <로드맵 절대경로>`. 사유를 고친 뒤에 치라고 알린다 |

기타 칸에 「`/new` 후」 를 적은 대화면 리더 줄 앞에 `/new` 줄도 보인다.

**다시 이을 때.** 이미 된 걸음은 건너뛴다.

- 로드맵 worktree 가 있으면 새로 만들지 않고 그것을 쓴다.
- 짧은 brief 가 이미 있으면 `short-brief` 를 건너뛴다. 다시 부르면 같은 이름의 파일이 있다고 거절한다.
- 승인 줄을 이미 적었으면 `roadmap-approval` 펜스를 건너뛴다. `link-spec` 은 다시 돌려도 된다.
- `make` 가 됐는데 커밋이나 PR 이 실패했으면 `make` 를 건너뛰고 `roadmap-commit` 펜스부터 잇는다. 생성된 파일이 남아 있어 `make` 는 다시 부르면 거절한다.

## 그만둘 때

- **머지 전** — 로드맵 PR 을 닫는다. 바로 설계한 일이면 둘을 더 한다.
  - 작업 브랜치에서 설계문서의 `roadmap:` 줄과 이번에 적은 승인 줄을 빼고 커밋한다.
  - 로드맵 worktree 는 커밋하지 않은 변경이 없을 때만 지운다(`git worktree remove`, `--force` 없이). 있으면 지우지 않고 경로를 보인다.
- **머지 뒤** — 리더의 「멈춤」 이다.
