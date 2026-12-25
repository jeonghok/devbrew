# 하나짜리 일의 리더 길 (계획 2 / 2) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 나누지 않는 일이 세 자리(컨텍스트 쌓기의 끝 · spec-review 승인 · 로드맵 잡기에서 돌아온 일)에서 에픽 하나짜리 로드맵을 거쳐 리더로 넘어가게 하고, 이미 묻힌 미룸 15줄을 정리한다.

**Architecture:** 새 스크립트 `scripts/single_roadmap.py` 가 한 줄짜리 표를 채워 있는 생성기(`roadmap_write.py create`)를 부른다. 커밋 · PR · 머지는 로드맵 잡기의 펜스를 그대로 쓰고, `분해됨` 줄이 없을 때 폴더를 brief 이름에서 얻는 갈래만 더한다. 세 자리가 따르는 절차는 새 reference `references/single-roadmap.md` 한 파일에 두고, 세 자리에는 선택지 이름과 그 파일을 가리키는 문장만 둔다.

**Tech Stack:** Python 3.9(표준 라이브러리만) · bash 펜스와 bash 테스트(`shared/tests/assert.sh`, 가짜 `gh`) · unittest.

**Spec:** `docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md` — 이 계획은 §1 · §2 · §4 를 맡는다. 맡는 수용 기준: AC1 · AC2 · AC3 · AC4 · AC5 · AC6 · AC7 · AC14 · AC16 · AC17 · AC19. AC8~AC13 · AC18 은 계획 1(`docs/superpowers/plans/2026-12-23-single-spec-conductor-plan1.md`)이다.

**브랜치:** `feature/single-spec-conductor-entry` — 계획 1 의 브랜치 `feature/single-spec-conductor` 위에서 만들었다(사용자 2026-12-23 「전부 yes」 — 계획 1 의 머지를 기다리지 않고 시작한다). PR 하나이고, 계획 1 의 PR 이 머지된 뒤 기본 브랜치로 연다. 도는 동안 계획 1 이 리뷰로 바뀌면 리더가 알리고, 과제 경계에서 그 브랜치를 merge 한다.

**리더 몫:** 지휘 로드맵(`docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/`)의 E5 범위 수정(설계 §5 · 수용 기준 AC15)은 이 계획의 과제가 아니다. 그 로드맵 수정 PR 은 리더가 연다.

## Global Constraints

- 옛 형식 로드맵에만 만든다. 생성기를 `--layout team` 으로 부르지 않는다.
- 「나눈 일」 의 동작은 그대로 둔다 — `분해됨` 줄이 있는 brief 가 지나는 길의 출력과 판결 줄이 바뀌지 않는다.
- 하나짜리 brief 에 `분해됨` 줄을 쓰지 않는다(그 줄은 「나눈 일은 조사와 리뷰를 건너뛸 수 없다」 규칙을 켠다).
- 두 선택지의 이름은 설계 §2 의 글자 그대로다 — 「확정하고 이어서 리더 — 로드맵 PR 머지까지」 · 「승인 — 이어서 리더, 로드맵 PR 머지까지」. 리더를 쓸 수 없는 레포에서는 지금 이름 그대로다 — 「확정하고 이어서 brainstorming」 · 「승인 — 이어서 계획 작성」.
- 낱말: 새로 쓰거나 고치는 지시서 · 스크립트 출력은 「리더」 · 「리더 세션」 이다. 「지휘자」 를 새로 쓰지 않는다. 파일 이름과 `## 지휘 기록` 같은 절 이름은 그대로다.
- 지시서에 더하는 글은 무엇을 언제 묻는지와 조건만 적는다. 질문 문장 · 선택지 설명을 미리 짓지 않는다. 위 두 이름과 스크립트의 판결 줄은 글자로 읽는 값이라 여기에 들지 않는다.
- 화면 글 지시 · 고정 문구와 그 글자를 확인하는 테스트를 새로 더하지 않는다(`CLAUDE.md` 「글」).
- 되지 않으면 사유와 다음에 칠 줄을 보이고 멈춘다. brainstorming 이나 writing-plans 로 말없이 이어 가지 않는다.
- 테스트는 `docs/testing.md` 를 따른다. 하나씩 쓴다. 가짜는 `gh` 와 git 원격뿐이다. 구현 · 리뷰 담당자는 고친 파일을 덮는 테스트만 돌린다. 전체 스위트는 머지 준비 담당자가 공유 잠금 아래 한 번만 돌린다.
- 플러그인을 고치기 전에 `docs/plugin-authoring.md` 를 읽는다.
- 새 Python 은 3.9 문법만 쓴다. `open(` · `.read_text(` 에는 `encoding` 을 적는다. `"python3"` 리터럴 대신 `sys.executable` 을 쓴다. 제목 줄을 정규식으로 맞추지 않는다. 새 셸 테스트는 실행 비트(`100755`)로 커밋한다. 펜스는 bash 와 zsh 양쪽에서 돈다.
- 커밋은 Conventional Commits 이고 설명은 한국어다. 과제의 파일만 `git add -- <경로>` · `git commit --only -- <경로>` 로 넣는다.
- 판 올림: 판 숫자를 미리 정하지 않는다. 마지막 과제에서 `origin/main` 의 판을 읽고 그 위로 올린다. 이 계획은 `shared/settings/` 를 바꾸지 않으므로 spec-distill 만 올린다 — 바꾸게 되면 quality-gates 도 함께 올린다.
- 겹치는 파일은 막지 않고 진행하되 머지 직전에 기본 브랜치를 합치고 겨냥 테스트를 다시 돌린다(Task 10). 겹치는 곳:

  | 파일 | 함께 고치는 쪽 |
  |---|---|
  | `skills/spec-review/SKILL.md` | 지휘 로드맵 E4 · 브랜치 `feature/consumer-principles` |
  | `skills/context-build/references/finishing.md` · `skills/roadmap-draft/` · `README.md` | 지휘 로드맵 E5 |
  | `skills/roadmap-draft/SKILL.md` | 지휘 로드맵 E6 |
  | `references/proceed-gate.md` · `conducting-step-3.md` 의 질문 글 | 로드맵 `2026-11-29-obvious-tradeoff-text-brief` E8(`feature/conductor-text-strip`) |

아래에서 폴더를 적지 않은 경로는 `plugins/spec-distill/` 아래다.

## Review Focus

1. brief 파일 이름이 옛 꼬리(`-interview.md`)인 하나짜리 일 — 로드맵 폴더 이름이 지금 규칙(`legacy_names`)대로 떼어진다(Task 2 · Task 4).
2. 상태 파일에 옛 표와 생성 기록이 남은 채 온 일(로드맵 잡기에서 돌아온 일) — 옛 파일이 남아 있으면 만들지 않고, 없으면 표를 새것으로 바꾼다(Task 2).
3. 로드맵 PR 이 머지됐는데 원격의 작업 브랜치가 앞서 있거나 작업 폴더에 커밋하지 않은 파일이 있다 — 브랜치를 놓지 않고 멈춰 보인다(Task 3).
4. 설계문서에 다른 로드맵을 가리키는 `roadmap:` 줄이 이미 있다 — 덮어쓰지 않고 거절한다(Task 3).
5. `분해됨` 줄이 없는 brief 인데 brief 이름에서 얻은 로드맵 폴더가 없다 — 커밋 · PR 펜스가 폴더 밖 파일로 세지 않고 「폴더가 없다」 로 거절한다(Task 4).

---

### Task 1: 가벼운 다시 확인

설계가 근거로 든 자리가 지금 코드에서도 그런지 본다. 하나라도 다르면 고치지 않고 멈춰 리더에게 보고한다.

**Files:** 읽기만 한다.

- [ ] **Step 1: 계획 1 이 이 브랜치에 있는지 본다**

Run: `git cat-file -e HEAD:plugins/spec-distill/references/deferrals.md && git cat-file -e HEAD:plugins/spec-distill/scripts/deferral.py && echo ok`
Expected: `ok`. 없으면 멈춘다 — Task 8 이 그 절차를 쓴다.

- [ ] **Step 2: 근거 자리를 확인한다**

| 확인할 것 | 명령 | 기대 |
|---|---|---|
| 끝 게이트의 첫 선택지 | `grep -n '확정하고 이어서 brainstorming' plugins/spec-distill/skills/context-build/references/finishing.md` | 선택지 · 이름 표 · B-3 갈래에 있다 |
| spec-review 의 첫 선택지 | `grep -c '승인 — 이어서 계획 작성' plugins/spec-distill/skills/spec-review/SKILL.md` | 1 이상 |
| 로드맵 잡기의 되돌아가는 길 | `grep -n 'brainstorming' plugins/spec-distill/skills/roadmap-draft/SKILL.md` | 「되돌아가는 길」 의 마지막 걸음이 brainstorming 줄을 낸다 |
| 커밋 · PR 펜스의 폴더 찾기 | `grep -n '분해됨 — ' plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md` | 두 펜스 모두 그 줄에서만 폴더를 얻는다 |
| 생성기의 인자 | `python3 plugins/spec-distill/scripts/roadmap_write.py create --help` | `--brief --audit --plan-table --out --title --date --approval` |
| 정리의 거절 | `grep -n '지금 작업 중인 자리다' plugins/spec-distill/scripts/conductor_ledger.py` | 한 줄 |
| 걸음 3 의 worktree 만들기 | `grep -c -- '-b <브랜치> origin/HEAD' plugins/spec-distill/references/conducting-step-3.md` | 1 |
| 워크트리 질문 글 | `grep -n '구현까지 갑니다' plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/skills/context-build/references/worktree-entry.md` | 파일마다 한 줄 |
| 15줄 | 옛 설계문서 셋의 `## 미룸` 표에서 받는 곳이 「후속 이슈」 · 「후속 PR」 · 「후속 테스트 정리…」 인 행 | 6 · 7 · 2 |

- [ ] **Step 3: 고칠 글을 코퍼스로 삼는 락과 평가 케이스를 찾아 적어 둔다**

Run: `git grep -ln "finishing.md\|roadmap-draft/SKILL.md\|pr-merge.md\|proceed-gate.md\|이어서 계획 작성\|이어서 brainstorming" -- plugins/spec-distill/tests shared/tests tools`
Expected: 나온 파일 이름을 과제 4 · 5 · 6 의 「돌릴 테스트」 에 더한다. 커밋은 없다.

---

### Task 2: `single_roadmap.py make` — 한 줄짜리 표로 로드맵 만들기

AC1 · AC6 · AC7 을 맡는다.

**Files:**
- Create: `plugins/spec-distill/scripts/single_roadmap.py`
- Test: `plugins/spec-distill/tests/test_single_roadmap.py`

**Interfaces:**
- Consumes: `roadmap_write.py create`(하위 프로세스) · `roadmap_model.brief_universe(brief, audit)` · `legacy_names.siblings(brief)` · `check_brief.payload_is_split` · `repo_defaults.py get roadmaps_dir`.
- Produces:

  ```
  single_roadmap.py [--root <레포>] make --brief <brief> [--spec <설계문서 레포 상대경로>]
                    --name <에픽 이름> --intent <한 줄> --scope <한 줄> [--paths <경로 예약>]
                    [--branch <에픽 브랜치>] [--flow <흐름> --output <산출물>]
                    --approval <고른 글> --date <YYYY-MM-DD>
      0 만들었다 · 1 만들지 않았다 · 2 사용법 · 3 읽지 못함
      첫 줄: single-roadmap: CREATED <로드맵 레포 상대경로> | single-roadmap: REFUSED <사유>
  ```

**규칙.**

| 칸 | `--spec` 없음(컨텍스트 쌓기를 거친 일) | `--spec` 있음(바로 설계한 일) |
|---|---|---|
| 종류 | `묶음` | `브랜치 <설계문서 경로>` |
| 배정 번호 | `brief_universe` 가 낸 번호 전부 | 같다(짧은 brief 면 `C1` · `S1` 이 된다) |
| 브랜치 | `--branch` 가 없으면 `<지금 브랜치>-e1` | `--branch` 가 있어야 한다(없으면 2) |
| 의존 · 받는 것 · 넘기는 것 | `없음` | `없음` |
| 경로 예약 | `--paths`, 없으면 `없음` | 같다 |

- 번호는 `E1` 이다. 표는 brief 옆 상태 파일(`legacy_names.siblings`)의 `## 분해안` 절에 쓰고 그 아래 `승인: 「<고른 글>」` 한 줄을 둔다. `--flow` · `--output` 이 있으면 선택 칸에 적는다.
- 로드맵 폴더는 `<roadmaps_dir>/<brief 파일 이름에서 꼬리를 뗀 이름>/` 이다. 꼬리를 떼는 규칙은 `legacy_names` 의 것을 쓴다. 제목은 brief 의 첫 `# ` 줄이다.
- 만들지 않는 때(1): brief 에 `분해됨` 줄이 있다(나눈 일이다) · 종류가 `묶음` 인데 에픽 브랜치가 지금 브랜치와 같다 · 상태 파일 `## 생성 기록` 에 적힌 파일이 하나라도 남아 있다 · 생성기가 0 이 아닌 코드로 끝났다(그 stderr 의 끝을 사유에 싣는다).
- 상태 파일에 `## 분해안` 절이 이미 있고 생성 기록의 파일이 모두 없으면 그 절을 새 표로 바꾼다.
- brief 파일은 고치지 않는다.

- [ ] **Step 1: 묶음 갈래 테스트를 쓰고 실패를 본다**

준비물은 `test_roadmap_write.py` 가 쓰는 임시 레포와 brief · audit 견본을 쓴다(한 번 세워 나눠 쓴다). 지금 브랜치는 `feature/topic` 이다.

```python
class Make(unittest.TestCase):
    def test_bundle_kind_from_a_single_brief(self):
        rc, out = self.make("--name", "한 에픽", "--intent", "뜻", "--scope", "한다 x / 안 한다 y")
        self.assertEqual((rc, out.splitlines()[0]), (0, "single-roadmap: CREATED " + RM))
        rep = self.status(RM)          # roadmap_status.py --roadmap-file <RM> --json
        self.assertEqual([b["id"] for b in rep["blocks"]], ["E1"])
        self.assertEqual((rep["unassigned"], rep["orphans"], rep["format_errors"]), ([], [], []))
        self.assertEqual(rep["blocks"][0]["branch"], "feature/topic-e1")
        self.assertTrue((self.root / RM).parent.joinpath("E1.md").is_file())
        self.assertEqual(self.brief.read_bytes(), BRIEF_BYTES)      # brief 를 고치지 않는다
```

Run: `python3 -m unittest plugins/spec-distill/tests/test_single_roadmap.py -v`
Expected: FAIL — `single_roadmap.py` 가 없다

- [ ] **Step 2: `make` 의 묶음 갈래를 써서 통과시킨다**

- [ ] **Step 3: 나머지 케이스를 하나씩 쓰고 통과시킨다**

| 케이스 | 입력 | 기대 |
|---|---|---|
| 브랜치 종류 | `--spec docs/superpowers/specs/s-design.md --branch feature/work` | rc 0, 로드맵 글의 E1 블록에 그 경로를 가리키는 `spec:` 줄이 있고 상태 계산의 `branch` 가 `feature/work`, 로드맵 폴더에 `E1.md` 가 없다 |
| `--spec` 인데 브랜치 없음 | `--spec …` 만 | rc 2 |
| 나눈 일의 brief | §7 에 `분해됨 — …` 줄 | rc 1, 로드맵 폴더가 생기지 않고 상태 파일 그대로 |
| 같은 브랜치 | `--branch feature/topic`(지금 브랜치) | rc 1 |
| 옛 꼬리 | brief 이름이 `2026-01-02-topic-interview.md` | 로드맵 폴더 이름이 `2026-01-02-topic` |
| 옛 표만 남음 | 상태 파일에 `## 분해안`(에픽 둘) · 생성 기록의 파일은 모두 없음 | rc 0, 상태 파일의 표가 한 줄이다 |
| 옛 파일이 남음 | 생성 기록에 적힌 파일 하나가 있다 | rc 1, 그 파일 그대로 |
| 흐름 | `--flow 조사 --output docs/research/x.md` | 로드맵 글의 E1 블록에 그 `흐름:` · `산출물:` 줄이 있다 |

- [ ] **Step 4: 새 스크립트가 걸리는 레포 락을 돌린다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_single_roadmap.py plugins/quality-gates/tests/test_utf8_explicit.py -v && bash shared/tests/test_python_floor.sh && bash shared/tests/test_no_new_duplication.sh`
Expected: PASS

- [ ] **Step 5: Commit**

```bash
git add -- plugins/spec-distill/scripts/single_roadmap.py plugins/spec-distill/tests/test_single_roadmap.py
git commit --only -m "feat(spec-distill): 에픽 하나짜리 로드맵을 표 승인 없이 만든다" -- plugins/spec-distill/scripts/single_roadmap.py plugins/spec-distill/tests/test_single_roadmap.py
```

---

### Task 3: `single_roadmap.py` 의 나머지 명령 — 갈 수 있는 레포 · 짧은 brief · 설계문서 머리 · 자리 놓기

AC2 · AC5 · AC16 을 맡는다.

**Files:**
- Modify: `plugins/spec-distill/scripts/single_roadmap.py`
- Modify: `plugins/spec-distill/tests/test_single_roadmap.py`

**Interfaces:**
- Consumes: Task 2 의 모듈, `gh_repo.origin_slug` · `gh_repo.gh_exe`, `legacy_names.HEAD_KEY`, `repo_defaults.py`(의도 폴더 · 설계문서 폴더 · 기본 브랜치).
- Produces:

  ```
  single_roadmap.py usable
      0 리더로 갈 수 있다 · 1 갈 수 없다
      첫 줄: leader-usable: YES | leader-usable: NO <이유>
  single_roadmap.py short-brief --spec <설계문서 절대경로> [--origin <첫 요청 글 파일>] [--from <작업 브랜치>]
      0 · 1 쓰지 않았다 · 3 읽지 못함
      첫 줄: short-brief: CREATED <brief 레포 상대경로> | short-brief: EXISTING <brief 레포 상대경로> | short-brief: REFUSED <사유>
  single_roadmap.py link-spec --spec <설계문서> --roadmap <로드맵 레포 상대경로>
      0 · 1 쓰지 않았다 · 3 읽지 못함
      첫 줄: spec-link: ADDED | spec-link: PRESENT | spec-link: REFUSED <사유>
  single_roadmap.py release --branch <에픽 브랜치> [--state <상태 파일 레포 상대경로>] [--roadmap-worktree <경로>]
      0 놓았다(이미 놓여 있어도 0) · 1 놓지 않았다 · 3 읽지 못함
      첫 줄: release: DONE | release: KEPT <사유>
  ```

**규칙.**

`usable` — `origin` 이 GitHub 저장소로 읽히지 않거나 `gh` 를 찾지 못하면 `NO` 와 그 이유다. 다른 것은 보지 않는다.

`short-brief` — `--root` 는 파일을 쓸 worktree(로드맵용 worktree)다.

- 설계문서의 `source_intent` 가 온전한 brief(`type: context-brief`)를 가리키면 새로 만들지 않고 `EXISTING` 이다. 그 brief · audit · 상태 파일이 `--root` 에 없으면 `--from` 브랜치에 커밋된 것을 같은 경로로 옮긴다. 어느 쪽에서도 읽지 못하면 3 이다.
- 그 밖에는 의도 폴더에 `<설계문서 줄기에서 -design 을 뗀 이름>-context.md` · `.audit.md` · `.state.md` 셋을 쓴다. 같은 이름의 파일이 이미 있으면 쓰지 않는다(1).
- brief 머리에 설계문서에서 만든 짧은 brief 라고 밝히고 설계문서 경로를 적는다. `C1` 은 「설계문서 <경로> 대로 한다」 다.
- `S1` 의 글: `source_intent` 가 의도 기록(`type: intent-record`)이면 그 `## 원문` 절, 아니면 `--origin` 파일의 글, 둘 다 없으면 「원문을 찾지 못함」. 글을 지어내지 않는다.
- 절의 문구는 구현자가 정한다. 조건은 하나다 — 만든 brief · audit 로 `make --spec` 이 통과한다.

`link-spec` — 설계문서 머리에 `roadmap:` 줄을 더한다. 같은 값이 있으면 `PRESENT`, 다른 값이 있으면 `REFUSED`. `source_intent` 줄은 건드리지 않는다.

`release` — 지금 worktree(`--root`)에서 돈다.

- 지금 worktree 가 그 브랜치를 쥐고 있지 않으면 놓을 것이 없다(`DONE`).
- 커밋하지 않은 변경이 있으면 놓지 않는다(`KEPT`, 파일 목록).
- `--state` 가 있고 그 파일이 기본 브랜치(`origin` 의 것)에 있으며 작업 브랜치의 것과 다르면, 기본 브랜치의 것으로 맞춰 그 파일만 커밋한 뒤 놓는다 — 나중에 기본 브랜치를 합칠 때 같은 파일이 부딪치지 않게.
- 놓는 것은 `git switch --detach` 다.
- `--roadmap-worktree` 는 커밋하지 않은 변경이 없으면 지우고, 있으면 지우지 않고 경로를 줄에 싣는다(종료 코드는 브랜치를 놓았는지로 정한다).

- [ ] **Step 1: `usable` 케이스 셋을 쓰고 통과시킨다**

| 케이스 | 준비 | 기대 |
|---|---|---|
| 원격 없음 | `git init` 만 한 레포 | rc 1, 첫 줄이 `leader-usable: NO` 로 시작 |
| `gh` 없음 | `origin` 이 `git@github.com:o/r.git`, `PATH` 에 `gh` 없음 | rc 1 |
| 둘 다 있음 | 같은 `origin`, `PATH` 앞에 가짜 `gh` | rc 0, `leader-usable: YES` |

- [ ] **Step 2: `short-brief` 케이스를 하나씩 쓰고 통과시킨다**

| 케이스 | 준비 | 기대 |
|---|---|---|
| 의도 기록에서 | 설계문서 `source_intent` 가 `## 원문` 에 「첫 요청 글」 을 둔 의도 기록 | rc 0 `CREATED`, 파일 셋이 생기고 brief 에 「첫 요청 글」 과 설계문서 경로가 있다. 이어서 `make --spec … --branch feature/work` 가 rc 0 이고 블록의 배정 번호가 `C1` · `S1` 이다 |
| `--origin` 에서 | `source_intent` 없음, `--origin` 파일에 「다른 요청」 | brief 에 「다른 요청」 |
| 원문 없음 | `source_intent` 도 `--origin` 도 없음 | rc 0, brief 에 「원문을 찾지 못함」 |
| 온전한 brief | `source_intent` 가 `type: context-brief` 인 파일, `--root` 에 있다 | rc 0 `EXISTING <그 경로>`, 새 파일 없음 |
| 다른 브랜치의 brief | 그 brief 셋이 `--root` 에는 없고 브랜치 `feature/work` 에 커밋돼 있다, `--from feature/work` | rc 0 `EXISTING`, 세 파일이 `--root` 의 같은 경로에 생기고 내용이 그 커밋의 것과 같다 |
| 어디에도 없음 | 위에서 `--from` 브랜치에도 없다 | rc 3, 새 파일 없음 |
| 이름이 이미 있음 | 쓸 자리에 같은 이름의 brief 가 있다(`source_intent` 는 그것을 가리키지 않는다) | rc 1, 그 파일 그대로 |

- [ ] **Step 3: `link-spec` 케이스 셋을 쓰고 통과시킨다**

`roadmap:` 줄이 없던 문서 → `ADDED` 이고 머리에 그 줄이 하나, `source_intent` 줄은 그대로. 같은 값 → `PRESENT`, 파일 그대로. 다른 로드맵 값 → rc 1 `REFUSED`, 파일 그대로.

- [ ] **Step 4: `release` 케이스를 하나씩 쓰고 통과시킨다**

준비물은 임시 레포와 임시 원격(bare)이고, 작업 브랜치 `feature/work` 를 쥔 worktree 와 로드맵용 worktree 를 둔다.

| 케이스 | 준비 | 기대 |
|---|---|---|
| 놓기 | 깨끗한 작업 worktree | rc 0 `release: DONE`, `git symbolic-ref -q HEAD` 가 실패(떨어진 HEAD)하고 브랜치 `feature/work` 는 남아 있다 |
| 놓은 뒤 새 자리 | 위에 이어 `git worktree add <새 경로> feature/work`(`-b` 없이) | 성공한다. 이어서 그 새 worktree 를 지우는 정리 명령(`conductor_ledger.py` 의 정리 — 인자는 `test_conductor_ledger.py` 의 정리 케이스와 같게)을 작업 worktree 에서 부르면 「지금 작업 중인 자리」 로 거절되지 않는다 |
| 커밋하지 않은 파일 | 작업 worktree 에 고친 파일 | rc 1 `release: KEPT`, HEAD 가 여전히 `feature/work` |
| 이미 놓임 | 떨어진 HEAD 에서 다시 부름 | rc 0 |
| 상태 파일 맞추기 | 기본 브랜치의 상태 파일에 표가 더해져 있고 작업 브랜치의 것은 옛 내용, `--state <경로>` | rc 0, `feature/work` 끝 커밋의 그 파일이 기본 브랜치의 것과 같고 그 커밋이 그 파일 하나만 바꾼다 |
| 로드맵 worktree 지우기 | 깨끗한 로드맵 worktree, `--roadmap-worktree <경로>` | `git worktree list` 에 그 경로가 없다 |
| 로드맵 worktree 에 남은 변경 | 그 worktree 에 고친 파일 | 지우지 않고 줄에 그 경로가 있다. 브랜치는 놓였다(rc 0) |

- [ ] **Step 5: 이 과제의 테스트와 락을 돌린다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_single_roadmap.py plugins/quality-gates/tests/test_utf8_explicit.py -v && bash shared/tests/test_python_floor.sh && bash shared/tests/test_no_new_duplication.sh`
Expected: PASS

- [ ] **Step 6: Commit**

```bash
git add -- plugins/spec-distill/scripts/single_roadmap.py plugins/spec-distill/tests/test_single_roadmap.py
git commit --only -m "feat(spec-distill): 짧은 brief · 설계문서 머리 · 작업 브랜치 놓기 명령" -- plugins/spec-distill/scripts/single_roadmap.py plugins/spec-distill/tests/test_single_roadmap.py
```

---

### Task 4: 커밋 · PR 펜스 — `분해됨` 줄이 없을 때 폴더 찾기

AC7 과 AC1 · AC2 · AC6 의 끝에서 끝 확인을 맡는다.

**Files:**
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md`(`<!-- roadmap-commit:begin -->` 펜스)
- Modify: `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md`(`<!-- roadmap-pr:begin -->` 펜스)
- Modify: `plugins/spec-distill/tests/test_finish_commit_roadmap.sh` · `test_finish_pr_merge.sh`

**Interfaces:**
- Consumes: Task 2 의 `make`, Task 3 의 `short-brief` · `link-spec`.
- Produces: 두 펜스의 새 갈래. 판결 줄의 이름과 값(`roadmap-pr-files: ONLY|MIXED|UNKNOWN` · `roadmap-pr-head:` · `roadmap-pr: OPEN|NONE`)은 그대로다.

**규칙.**

- 두 펜스 모두: brief §7 에 `분해됨 — ` 줄이 있으면 지금 그대로다. 없으면 로드맵 폴더를 `<roadmaps_dir>/<brief 파일 이름에서 꼬리를 뗀 이름>` 으로 얻는다 — 이름을 떼는 일은 펜스가 셸로 다시 짓지 않고 `single_roadmap.py` 가 쓰는 것과 같은 함수를 부른다(펜스에 한 줄).
- 그렇게 얻은 폴더가 없으면 지금의 「로드맵 폴더가 없거나 폴더가 아니다」 줄로 거절한다.
- 커밋 펜스, `분해됨` 줄이 없는 갈래에서만: brief · audit 이 git 이 아직 추적하지 않는 새 파일이면 로드맵 폴더 · 상태 파일과 같은 커밋에 넣는다(짧은 brief 셋을 한 커밋에).
- 조사나 리뷰를 건너뛴 하나짜리 brief 도 두 펜스를 지난다 — 펜스가 brief 의 건너뜀 줄을 보지 않는다.

- [ ] **Step 1: 커밋 펜스 테스트를 쓰고 실패를 본다**

`test_finish_commit_roadmap.sh` 에 더한다. 그 파일의 `mk` · `roadmap` · `runc` 를 쓴다.

| 단언 | 기대 |
|---|---|
| `분해됨` 줄 없는 brief + brief 이름에서 얻은 폴더에 로드맵 | 커밋이 하나 생기고 그 커밋의 파일이 로드맵 폴더와 상태 파일이다 |
| 같은 준비에서 brief · audit 이 추적되지 않는 새 파일 | 같은 커밋에 brief · audit 도 들어 있다 |
| `분해됨` 줄 없는 brief + 폴더 없음 | 커밋 수가 그대로이고 출력에 「커밋하지 않았다」 |
| brief §2 에 건너뜀 줄이 있는 하나짜리 brief | 첫 단언과 같이 커밋된다 |
| `분해됨` 줄이 있는 brief(지금 케이스들) | 출력과 커밋이 고치기 전과 같다 — 있던 단언을 고치지 않는다 |

Run: `bash plugins/spec-distill/tests/test_finish_commit_roadmap.sh`
Expected: 새 단언이 FAIL — 「결과물 §7 에 분해됨 줄이 없다」

- [ ] **Step 2: 커밋 펜스에 갈래를 더해 통과시킨다**

- [ ] **Step 3: PR 펜스 테스트를 쓰고 통과시킨다**

`test_finish_pr_merge.sh` 에 더한다. 그 파일의 견본 클론 · 가짜 `gh` · `run` · `head_of` 를 쓴다.

| 단언 | 기대 |
|---|---|
| `분해됨` 줄 없는 brief, PR 이 의도 폴더와 로드맵 폴더의 파일만 바꾼다 | `roadmap-pr-files: ONLY` |
| 같은 준비에 폴더 밖 파일 하나를 더 커밋 | `roadmap-pr-files: MIXED` |
| `분해됨` 줄이 있는 지금 케이스들 | 그대로 |

- [ ] **Step 4: 끝에서 끝 — 컨텍스트 쌓기를 거친 일(AC1 · AC6)**

같은 파일에 더한다. 견본 클론의 기능 브랜치에서 `single_roadmap.py make` 를 실제로 부르고, 커밋 펜스 → PR 펜스 → `remote_merge` 를 돈 뒤 상태 계산을 본다.

```bash
python3 "$SD/scripts/roadmap_status.py" --json "$RM" > "$T/single.json"
assert_eq "$(js "$T/single.json" "[(b['id'], b['stage']) for b in r['blocks']]")" "[('E1', '준비')]" "AC1: 머지 직후 에픽이 준비다(머지됨이 아니다)"
assert_eq "$(js "$T/single.json" "r['blocks'][0]['branch']")" "feature/x-e1" "AC6: 에픽 브랜치가 로드맵을 실은 브랜치와 다르다"
```

`js` 가 그 파일에 없으면 `test_roadmap_status.sh` 의 것과 같은 한 줄 도우미를 쓴다.

- [ ] **Step 5: 끝에서 끝 — 바로 설계한 일(AC2)**

같은 파일에 더한다. 작업 브랜치 `feature/work` 에 설계문서를 두고, 기본 브랜치에서 만든 `feature/roadmap-x` worktree 에서 `short-brief` → `make --spec … --branch feature/work` → 커밋 펜스 → PR 펜스를 돈다. 작업 브랜치에서는 `link-spec` 과 승인 줄(`conductor_ledger.py record --spec … --approval --date 2026-12-23 --choice "승인 — 이어서 리더, 로드맵 PR 머지까지"`)을 적어 커밋하고 원격에 올린다. `remote_merge` 뒤:

| 단언 | 기대 |
|---|---|
| PR 펜스 | `roadmap-pr-files: ONLY` |
| 상태 계산의 에픽 | 단계가 「설계 중」 이고 근거가 `spec 승인됨` 으로 시작한다 — 리더가 승인을 다시 묻지 않고 계획 담당자를 보내는 상태다 |
| 설계문서의 승인 줄 | 승인 줄이 하나다 |

- [ ] **Step 6: 두 테스트를 bash 와 zsh 로 돌린다**

Run: `bash plugins/spec-distill/tests/test_finish_commit_roadmap.sh && bash plugins/spec-distill/tests/test_finish_pr_merge.sh && bash plugins/spec-distill/tests/test_roadmap_draft_skill.sh`
Expected: PASS(두 파일이 이미 두 셸로 펜스를 돌린다). Task 1 Step 3 에서 찾은 테스트도 돌린다.

- [ ] **Step 7: Commit**

```bash
git add -- plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md plugins/spec-distill/tests/test_finish_commit_roadmap.sh plugins/spec-distill/tests/test_finish_pr_merge.sh
git commit --only -m "feat(spec-distill): 분해됨 줄이 없는 brief 도 로드맵 커밋 · PR 펜스를 지난다" -- plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md plugins/spec-distill/tests/test_finish_commit_roadmap.sh plugins/spec-distill/tests/test_finish_pr_merge.sh
```

---

### Task 5: 절차 정본 `single-roadmap.md` 와 공통 규칙

AC3 · AC4 · AC16 · AC19 를 맡는다. 모델이 따르는 글이다.

**Files:**
- Create: `plugins/spec-distill/references/single-roadmap.md`
- Modify: `plugins/spec-distill/references/proceed-gate.md`(`## 넘김 표` 의 두 행 · 「이어 가는 게이트 — 선택지 셋」 문단에 예외 한 문장)
- Modify: `plugins/spec-distill/references/conducting-step-3.md`(「에픽 worktree」 항목)
- Modify: `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md`(「2. 머지 묻기」 에 한 문장)
- Test: `plugins/spec-distill/tests/test_single_roadmap_reference.py`(새 파일)

**Interfaces:**
- Consumes: Task 2 · 3 의 명령과 판결 줄, 로드맵 잡기의 펜스 마커(`roadmap-commit` · `roadmap-pr` · `roadmap-merge` · `roadmap-merge-recheck`).
- Produces: `single-roadmap.md` 의 절 이름 — `## 갈 수 있는 레포인지` · `## 만들기` · `## 올리기와 머지` · `## 리더로 넘기기` · `## 기타 칸` · `## 되지 않을 때` · `## 그만둘 때`. Task 6 의 세 자리가 이 파일을 가리킨다.

**`single-roadmap.md` 에 담을 규칙.** 문장은 구현자가 쓴다. 아래가 하나도 빠지지 않아야 한다.

`## 갈 수 있는 레포인지`

- 게이트를 띄우기 전에 `single_roadmap.py usable` 을 돈다. `NO` 면 게이트는 지금 이름의 선택지로 뜨고, 게이트 앞 글에 그 이유 한 줄을 보인다. 그 뒤는 지금 길(brainstorming · writing-plans) 그대로다.

`## 만들기`

| | 컨텍스트 쌓기를 거친 일 | 바로 설계한 일 |
|---|---|---|
| 앞선 걸음 | brief · audit · 상태 파일 커밋(끝 게이트의 커밋 펜스) | 설계문서 승인 줄 · `link-spec` · 커밋(작업 브랜치) |
| 로드맵이 실리는 자리 | 지금 브랜치 | 기본 브랜치에서 만든 새 브랜치 `<접두>roadmap-<주제>` 의 전용 worktree |
| brief | 그 brief | `short-brief`(온전한 brief 가 있으면 그것 — `--from` 은 작업 브랜치) |
| 만들기 | `make` | `make --spec <설계문서> --branch <작업 브랜치>` |
| 승인 원문(`--approval`) | 사용자가 게이트에서 고른 선택지 글자 | 같다 |

- 표를 화면에 보여 승인받지 않는다.
- 의도와 범위 칸은 brief 의 Goal · Non-goal, 또는 설계문서의 제목과 목표에서 한 줄로 쓴다. 경로 예약은 brief 의 조사 근거나 설계문서가 고친다고 적은 경로이고, 모르면 `없음` 이다.
- 끝 게이트의 둘째 질문에서 다른 다음 단계를 골랐으면 그 흐름과 산출물을 `--flow` · `--output` 으로 넘긴다.
- 전용 worktree 의 자리는 걸음 3 의 에픽 worktree 와 같은 규칙으로 정한다 — 먼저 `conductor_ledger.py worktree-path` 가 낸 자리다.
  - 만들기가 거절되거나, 만든 자리에서 git 이 막히면(2026-12-23 실측 — 리더 worktree 바깥에 `git worktree add` 는 됐고 그 뒤 그 자리의 git 명령이 막혔다) 자기 worktree 안쪽에 다시 만든다.
  - 다시 만들기 전에 앞서 만든 빈 worktree 와 브랜치를 치운다. 그 자리에 커밋하지 않은 변경이 있으면 치우지 않고 경로를 보인다.
  - 안쪽에서도 막히면 사유와 다음에 칠 줄을 보이고 멈춘다(「되지 않을 때」).
- `--origin` 에 넘기는 첫 요청 글은 비밀값으로 보이는 값을 지금 규칙(`<REDACTED…>`)으로 가린 뒤 쓴다.
- 설계문서의 승인 줄은 지금 있는 승인 줄 펜스(`roadmap-approval`)로 적는다. `roadmap:` 줄이 있어야 그 펜스가 돌므로 `link-spec` 이 먼저다.

`## 올리기와 머지`

- 로드맵 잡기의 커밋 펜스 → PR 펜스 → 검사 기다리기 → 머지 펜스를 그대로 쓴다(`<SD>/skills/roadmap-draft/` 의 것).
- 머지를 묻지 않는 것은 둘 다 맞을 때뿐이다 — (가) 사용자가 머지까지 밝힌 선택지를 골랐거나 기타 칸에서 머지에 동의했다 (나) PR 펜스가 `roadmap-pr-files: ONLY` 를 냈다.
- `MIXED` · `UNKNOWN` 이면 지금처럼 파일 목록을 보이고 묻는다.
- 로드맵 잡기에서 「spec 하나로」 로 돌아온 일은 늘 묻는다.

`## 리더로 넘기기`

- 머지 펜스가 `roadmap-merge: MERGED` 를 낸 뒤에만 간다.
- 바로 설계한 일: `release --branch <작업 브랜치> --state <상태 파일> --roadmap-worktree <경로>` 를 돈다. `KEPT` 면 그 줄을 보이고 멈춘다.
- 같은 턴에 Skill 도구로 `spec-distill:epic-conductor` 를 로드맵 절대경로 인자로 부른다. 그 경로는 정리 뒤에도 남는 자리로 적는다 — 지금 worktree 의 꼭대기에 로드맵의 레포 상대경로를 이은 것.
- 바로 설계한 일에서 리더는 계획 담당자부터 보낸다(설계문서에 승인 줄이 있다).

`## 기타 칸`

- 「여기서 계속」: 첫 선택지처럼 가되 로드맵 PR 의 머지는 묻는다. 기타 칸에 머지해도 된다고 함께 적었으면 묻지 않는다(위 (나)도 맞을 때).
- 「/new 후」: 문서 커밋 · 만들기 · PR 열기까지 한다. 머지는 기타 칸에 동의가 없으면 묻는다.
  - 머지됐으면 「리더로 넘기기」 의 정리(`release`)를 한 뒤, 리더를 부르는 대신 `/new` 와 `/spec-distill:epic-conductor <로드맵 절대경로>` 두 줄을 보이고 멈춘다.
  - 머지되지 않았으면 머지한 뒤에 그 두 줄을 치라고 알린다. 정리는 리더가 걸음 3 에서 잇는다(아래 `conducting-step-3.md` — 하나짜리 로드맵에만 거는 문장).
  - 둘째 줄은 brainstorming 줄이나 writing-plans 줄이 아니다.

`## 되지 않을 때`

- 만들기 · 커밋 · PR · 머지 · 정리 · 리더 부르기 가운데 하나라도 되지 않으면(판결 줄이 `REFUSED` · `KEPT` · `NONE` 이거나 없다, Skill 도구가 거부한다) 사유 한 줄과 다음에 칠 줄을 보이고 턴을 끝낸다.
- brainstorming 이나 writing-plans 로 이어 가지 않는다.

`## 그만둘 때`

- 머지 전: 로드맵 PR 을 닫는다. 바로 설계한 일이면 작업 브랜치에서 설계문서의 `roadmap:` 줄과 이번에 적은 승인 줄을 빼고 커밋한다. 전용 worktree 는 커밋하지 않은 변경이 없을 때만 지우고, 있으면 경로를 보인다.
- 머지 뒤: 리더의 「멈춤」 이다.

**다른 파일에 더하는 것.**

| 파일 | 자리 | 바꾸는 뜻 |
|---|---|---|
| `proceed-gate.md` | `## 넘김 표` 의 「컨텍스트 쌓기 → brainstorming (하나짜리 brief)」 행 | 넘김을 「컨텍스트 쌓기 → 리더 (하나짜리 brief)」 로, 게이트 꼴에 하나짜리 로드맵을 거친다는 것과 `single-roadmap.md` 를 적는다. 리더를 쓸 수 없는 레포는 brainstorming 이다 |
| `proceed-gate.md` | 「spec 리뷰 → 계획 (로드맵 에픽 아님 · 리더 세션 없음)」 행 | 넘김을 「spec 리뷰 → 리더 (로드맵 에픽 아님 · 리더 세션 없음)」 로. 같은 예외 |
| `proceed-gate.md` | 「이어 가는 게이트 — 선택지 셋」 문단 | 첫 선택지가 머지까지 밝히는 게이트에서는 「여기서 계속」 이 이어 가되 머지는 묻는다는 예외 한 문장 |
| `conducting-step-3.md` | 「에픽 worktree」 항목 | 브랜치만 있고 그 브랜치를 쥔 worktree 가 없으면 `-b` 없이 그 브랜치로 만든다(모든 로드맵). 하나짜리 로드맵에서만 — 로드맵 머리의 `source_brief` 가 가리키는 brief 에 `분해됨` 줄이 없을 때만 — 그 브랜치를 쥔 worktree 가 이 세션이 지금 선 자리면 `single_roadmap.py release` 로 놓은 뒤 새로 만든다(`KEPT` 면 멈춰 보인다). 나눈 일은 지금 글 그대로 이미 있는 worktree 를 쓴다. 놓을 때 이 로드맵을 실었던 브랜치(`<접두>roadmap-<주제>`)를 쥔 worktree 가 남아 있으면 `--roadmap-worktree` 로 함께 넘긴다(사용자가 직접 머지했거나 새 세션에서 이어 온 경우) |
| `pr-merge.md` | 「2. 머지 묻기」 | 하나짜리 일은 `single-roadmap.md` 「올리기와 머지」 의 조건이 맞으면 이 질문을 건너뛴다. 나눈 일은 지금 그대로다 |

- [ ] **Step 1: 글을 지키는 확인을 쓴다**

```python
class Reference(unittest.TestCase):
    def test_commands_and_fences_named_here_exist(self):
        # 깨지면: 세 자리가 없는 명령 · 없는 펜스를 따라가다 멈춘다
        for sub in ("usable", "short-brief", "link-spec", "make", "release"):
            self.assertIn("single_roadmap.py\" " + sub, DOC)
            self.assertEqual(run_help(sub), 0)                      # single_roadmap.py <sub> --help
        for marker in ("roadmap-commit", "roadmap-pr", "roadmap-merge"):
            self.assertIn(marker, DOC)
            self.assertIn("<!-- %s:begin -->" % marker, DRAFT_SKILL + PR_MERGE)

    def test_merge_without_asking_needs_both_conditions(self):
        # 깨지면: 폴더 밖 파일이 섞인 PR 이 묻지 않고 머지된다
        para = paragraph_with(section(DOC, "## 올리기와 머지"), "묻지 않는")
        self.assertIn("roadmap-pr-files: ONLY", para)

    def test_new_session_second_line_is_the_leader(self):
        # 깨지면: 새 세션이 리더를 거치지 않고 옛 길로 간다
        self.assertIn("/spec-distill:epic-conductor", section(DOC, "## 기타 칸"))

    def test_step_three_reuses_an_existing_branch(self):
        # 깨지면: 놓은 작업 브랜치로 에픽 worktree 를 만들지 못한다
        self.assertIn("`-b` 없이", STEP3)
        self.assertIn("single_roadmap.py", STEP3)

    def test_release_at_step_three_is_only_for_single_roadmaps(self):
        # 깨지면: 나눈 일의 리더가 쓰던 에픽 worktree 를 놓아 버린다(나눈 일의 동작이 바뀐다)
        self.assertIn("분해됨", sentence_with(STEP3, "single_roadmap.py"))

    def test_roadmap_worktree_falls_back_inside_when_git_is_blocked(self):
        # 깨지면: 격리된 worktree 안의 세션이 만들기는 됐는데 git 이 막힌 자리에서 그대로 멈춘다
        self.assertIn("안쪽", paragraph_with(section(DOC, "## 만들기"), "git 이 막히면"))
```

- [ ] **Step 2: 실패를 보고, 위 규칙대로 글을 쓴다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_single_roadmap_reference.py -v`
Expected: 쓰기 전 FAIL, 쓴 뒤 PASS

- [ ] **Step 3: 곁의 락과 평가 케이스를 본다**

Run: `bash plugins/spec-distill/tests/test_proceed_gate_adopters.sh && bash plugins/spec-distill/tests/test_finish_pr_merge.sh && bash plugins/spec-distill/tests/test_epic_conductor_skill.sh && python3 -m unittest plugins/spec-distill/tests/test_conductor_toc.py -v`
Expected: PASS. 줄 수 상한이나 reference 목록을 재는 락이 붉어지면 그 락이 정한 방법으로 맞춘다. 이어서 `grep -rl "proceed-gate.md\|conducting-step-3.md\|pr-merge.md" plugins/spec-distill/tests/evals` 로 평가 케이스를 찾아 `python3 tools/plugin-evals/run_evals.py plugins/spec-distill --case <케이스>` 로 돌리고 요약 줄을 보고에 적는다. 돌리지 못하면 이유를, 없으면 「지키는 케이스 없음」 을 적는다.

- [ ] **Step 4: Commit**

```bash
git add -- plugins/spec-distill/references/single-roadmap.md plugins/spec-distill/references/proceed-gate.md plugins/spec-distill/references/conducting-step-3.md plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md plugins/spec-distill/tests/test_single_roadmap_reference.py
git commit --only -m "feat(spec-distill): 하나짜리 일을 리더로 넘기는 절차" -- plugins/spec-distill/references/single-roadmap.md plugins/spec-distill/references/proceed-gate.md plugins/spec-distill/references/conducting-step-3.md plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md plugins/spec-distill/tests/test_single_roadmap_reference.py
```

---

### Task 6: 넘기는 자리 셋

AC1 · AC2 · AC3 · AC5 · AC17 · AC19 를 맡는다. 모델이 따르는 글이다.

**Files:**
- Modify: `plugins/spec-distill/skills/context-build/references/finishing.md`(B-2 의 질문 호출과 이름 표 · B-3 의 「확정하고 이어서 brainstorming」 · 「하나짜리 일 — 기타 칸 /new 후」 갈래)
- Modify: `plugins/spec-distill/skills/spec-review/SKILL.md`(「로드맵 에픽이 아니면 — 이어 가는 게이트」 문단)
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md`(`## 되돌아가는 길` 첫 갈래의 마지막 걸음)
- Modify: `plugins/spec-distill/tests/test_single_roadmap_reference.py`

**Interfaces:**
- Consumes: Task 5 의 `single-roadmap.md` 절 이름, Task 3 의 `usable`.
- Produces: 없음(글).

**자리마다 바꾸는 것.**

| 자리 | 지금 | 바꾼 뒤 |
|---|---|---|
| `finishing.md` B-2 — 하나짜리 brief · 둘째 질문 없음의 첫 선택지 | 확정하고 이어서 brainstorming | `usable` 이 `YES` 면 「확정하고 이어서 리더 — 로드맵 PR 머지까지」, `NO` 면 지금 이름과 이유 한 줄 |
| `finishing.md` B-2 — 둘째 질문 있음 | 확정하고 이어서 다음 단계로 | 이름은 그대로다. 고른 흐름은 `single-roadmap.md` 「만들기」 의 `--flow` · `--output` 으로 간다 |
| `finishing.md` B-3 — 첫 선택지의 절차 | 커밋 펜스 뒤 같은 턴에 brainstorming 을 부른다 | 커밋 펜스 뒤 `single-roadmap.md` 를 따른다(컨텍스트 쌓기를 거친 일). `NO` 인 레포는 지금 절차 그대로다 |
| `finishing.md` B-3 — 기타 칸 「/new 후」 · 「여기서 계속」 | 둘째 줄이 brainstorming 줄 · 「여기서 계속」 은 첫 선택지로 읽는다 | `single-roadmap.md` 「기타 칸」 을 따른다. `NO` 인 레포는 지금 그대로다 |
| `spec-review/SKILL.md` — `roadmap:` 없는 문서의 첫 선택지 | 승인 — 이어서 계획 작성 | `usable` 이 `YES` 면 「승인 — 이어서 리더, 로드맵 PR 머지까지」, `NO` 면 지금 이름과 이유 한 줄 |
| `spec-review/SKILL.md` — 승인 뒤 | 커밋 펜스 뒤 같은 턴에 writing-plans 를 부른다 | 미커밋 확인 뒤 `single-roadmap.md` 를 따른다(바로 설계한 일). 기타 칸도 그 파일의 「기타 칸」 이다. `NO` 인 레포는 지금 그대로다 |
| `roadmap-draft/SKILL.md` — 되돌아가는 길 첫 갈래의 마지막 걸음 | brainstorming 줄을 내고 턴을 끝낸다 | 앞의 정리 걸음과 구조 게이트는 그대로다. 그 뒤 `usable` 이 `YES` 면 같은 brief 로 `single-roadmap.md` 를 따르고(머지는 늘 묻는다), `NO` 면 로드맵을 만들지 않고 이유 한 줄과 지금의 brainstorming 줄을 보이고 끝낸다 |

- `finishing.md` 의 「나눈 일」 갈래와 「확정 목록 수정」 · 「brief만 종료」 는 건드리지 않는다.
- `spec-review/SKILL.md` 의 「로드맵 에픽이면」 문단과 리더 세션이 돌린 리뷰의 문단은 건드리지 않는다.
- 세 파일에는 절차를 풀어 쓰지 않는다 — 이름, 조건, `single-roadmap.md` 를 가리키는 문장만 둔다.

- [ ] **Step 1: 글을 지키는 확인을 더한다**

```python
NAMES = ("확정하고 이어서 리더 — 로드맵 PR 머지까지", "승인 — 이어서 리더, 로드맵 PR 머지까지")
OLD = ("확정하고 이어서 brainstorming", "승인 — 이어서 계획 작성")

class Adopters(unittest.TestCase):
    def test_both_gates_name_the_merge_and_keep_the_fallback_name(self):
        # 깨지면: 사용자가 머지에 동의한 줄 모르고 고르거나, 리더를 쓸 수 없는 레포에서 갈 길이 없다
        for doc, new, old in ((FINISHING, NAMES[0], OLD[0]), (SPEC_REVIEW, NAMES[1], OLD[1])):
            self.assertIn(new, doc)
            self.assertIn(old, doc)
            self.assertIn("single-roadmap.md", doc)
            self.assertIn("single_roadmap.py\" usable", doc)

    def test_coming_back_from_roadmap_draft_goes_to_a_single_roadmap(self):
        # 깨지면: 「spec 하나로」 로 돌아온 일이 brainstorming 줄로 끝나 미룬 것이 다시 묻힌다
        back = section(DRAFT_SKILL, "## 되돌아가는 길")
        self.assertIn("single-roadmap.md", back)
        self.assertIn("single_roadmap.py\" usable", back)
```

- [ ] **Step 2: 실패를 보고, 표대로 세 파일을 고친다**

Run: `python3 -m unittest plugins/spec-distill/tests/test_single_roadmap_reference.py -v`
Expected: 쓰기 전 FAIL, 쓴 뒤 PASS

- [ ] **Step 3: 곁의 락을 본다**

Run: `bash plugins/spec-distill/tests/test_proceed_gate_adopters.sh && bash plugins/spec-distill/tests/test_roadmap_draft_skill.sh && bash plugins/spec-distill/tests/test_spec_review_commit_fence.sh && bash plugins/spec-distill/tests/test_ledger_wiring.sh`
Expected: PASS. 옛 이름을 글자로 기대하던 단언이 붉어지면, 그 단언이 지키는 행동(게이트가 선택지 셋 · 순서 그대로)을 남긴 채 새 이름을 받게 고친다. Task 1 Step 3 에서 찾은 테스트와 평가 케이스(`grep -rl "finishing.md\|spec-review/SKILL.md\|roadmap-draft/SKILL.md" plugins/spec-distill/tests/evals`)도 Task 5 Step 3 과 같이 한다.

- [ ] **Step 4: Commit**

```bash
git add -- plugins/spec-distill/skills/context-build/references/finishing.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/tests/test_single_roadmap_reference.py
git commit --only -m "feat(spec-distill): 하나짜리 일의 세 자리가 리더로 넘긴다" -- plugins/spec-distill/skills/context-build/references/finishing.md plugins/spec-distill/skills/spec-review/SKILL.md plugins/spec-distill/skills/roadmap-draft/SKILL.md plugins/spec-distill/tests/test_single_roadmap_reference.py
```

락을 맞추느라 다른 테스트 파일을 고쳤으면 그 경로도 두 명령에 더한다.

---

### Task 7: 워크트리 질문의 사실

설계 §2 「함께 고칠 글」 을 맡는다.

**Files:**
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md`(워크트리 질문의 「이 브랜치 하나에서 컨텍스트 쌓기·설계·계획·구현까지 갑니다」)
- Modify: `plugins/spec-distill/skills/context-build/references/worktree-entry.md`(같은 뜻의 문장)

- [ ] **Step 1: 두 문장을 사실에 맞게 고친다**

고친 뒤의 사실: 이 브랜치에는 컨텍스트 쌓기의 결과와 로드맵이 실리고, 설계부터 구현까지는 리더가 에픽마다 만드는 브랜치에서 한다. 「구현까지 갑니다」 라는 말이 두 파일에 남지 않는다. 문장의 나머지(거절하면 어떻게 되는지)는 그대로 둔다.

- [ ] **Step 2: 그 글을 읽는 락을 돌린다**

Run: `bash plugins/spec-distill/tests/test_context_worktree_entry.sh && bash plugins/spec-distill/tests/test_intent_sync_blocks.sh && git grep -n "구현까지 갑니다" -- plugins`
Expected: 두 테스트 PASS, 마지막 명령은 출력 없음. 테스트가 옛 문장을 글자로 기대하면 그 단언이 지키는 행동을 남긴 채 고친다.

- [ ] **Step 3: Commit**

```bash
git add -- plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/skills/context-build/references/worktree-entry.md
git commit --only -m "fix(spec-distill): 워크트리 질문이 구현 브랜치를 사실대로 말한다" -- plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/skills/context-build/references/worktree-entry.md
```

---

### Task 8: 이미 묻힌 15줄

AC14 를 맡는다.

**Files:**
- Modify: `docs/superpowers/specs/2026-11-30-handoff-compact-placement-design.md`(「후속 이슈」 6줄)
- Modify: `docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md`(「후속 PR」 7줄)
- Modify: `docs/superpowers/specs/2026-12-06-model-routing-design.md`(「후속 테스트 정리(docs/testing.md 절차)」 2줄)
- Modify: `docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md`(`## 미룸` 표)

- [ ] **Step 1: 15줄을 한 줄씩 지금 코드와 대조한다**

줄마다 「이미 고쳐짐」 이나 「남음」 으로 가르고 근거(파일과 줄, 또는 커밋)를 적는다. 가르지 못하면 「남음」 이다. 결과 표(설계문서 · 항목 · 판정 · 근거)를 git 이 추적하지 않는 파일에 적어 리더에게 돌려준다.

- [ ] **Step 2: 남은 줄을 이 설계문서의 `## 미룸` 표로 옮긴다**

항목 글은 원래 글 그대로, 이유 칸에는 원래 이유와 온 곳(원래 설계문서 경로)을 적는다. hc 쪽 7줄에서 온 행의 이유 칸에는 「사용자가 2026-12-10 에 미루기로 정했다」 를 함께 적는다. 받는 곳 칸은 `없음` 이다 — 받는 곳은 리더가 머지 준비 전 질문(`<SD>/references/deferrals.md` 「묻기」)에서 사용자에게 물어 적는다.

- [ ] **Step 3: 원래 설계문서 셋을 고친다**

정리한 15줄을 `## 미룸` 표에서 빼 같은 문서 끝의 `### 정리한 미룸` 목록으로 옮긴다. 줄마다 원래 항목 글과 「이미 고쳐짐 — <근거>」 나 「옮김 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md」 를 적는다. 15줄 밖의 행은 건드리지 않는다.

- [ ] **Step 4: 읽어서 확인한다**

Run:
```bash
for f in 2026-11-30-handoff-compact-placement 2026-12-09-hc-workspace-convention 2026-12-06-model-routing; do
  python3 plugins/spec-distill/scripts/check_bundle_coverage.py --impl "docs/superpowers/specs/$f-design.md" /dev/null
done
```
Expected: 「받는 곳 없는 미룸」 에 15줄의 항목이 하나도 없다(15줄 밖의 행이 경고되는 것은 그대로 둔다 — 이 과제의 범위가 아니다). 보고를 읽지 못했다는 줄은 이 확인과 상관없다. `### 정리한 미룸` 의 줄 수와 이 설계문서로 옮긴 행 수의 합이 문서마다 6 · 7 · 2 다.

- [ ] **Step 5: Commit**

```bash
git add -- docs/superpowers/specs/2026-11-30-handoff-compact-placement-design.md docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md docs/superpowers/specs/2026-12-06-model-routing-design.md docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
git commit --only -m "docs(spec): 묻혀 있던 미룸 15줄을 가르고 옮긴다" -- docs/superpowers/specs/2026-11-30-handoff-compact-placement-design.md docs/superpowers/specs/2026-12-09-hc-workspace-convention-design.md docs/superpowers/specs/2026-12-06-model-routing-design.md docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
```

AC14 는 리더가 머지 준비 전에 남은 행의 받는 곳을 물어 적은 뒤에 닫힌다. 새 에픽을 고른 행은 이 일의 로드맵에 더해진다.

---

### Task 9: 계획 1 이 미룬 둘

계획 1 의 구현에서 미룬 것 가운데 사용자가 이 계획에서 고치기로 정한 둘이다(2026-12-23 「전부 yes」).

**Files:**
- Modify: `plugins/spec-distill/scripts/check_bundle_coverage.py`(`--impl` 이 답 줄을 찾을 때 쓰는 설계문서 경로)
- Modify: `plugins/spec-distill/tests/test_bundle_coverage.sh`(또는 그 행동을 이미 덮는 테스트 파일)
- Modify: `plugins/spec-distill/skills/spec-review/SKILL.md`(writing-plans 로 넘기는 줄)

**무엇이 틀렸나.** 답 줄의 키에는 설계문서 경로가 든다. `defer-answer` 는 설계문서가 있는 worktree 기준으로 그 경로를 잰다. 구현 대조는 로드맵을 찾은 레포 기준으로 잰다. 설계문서의 worktree 에 로드맵 파일이 없고 바깥 checkout 에만 있으면 두 경로가 달라, 답 줄이 있는 `버림` · `새 에픽` 을 받는 곳 없음으로 경고한다. 바로 설계한 일에서는 작업 브랜치에 로드맵이 없는 때가 흔하다.

- [ ] **Step 1: 실패하는 테스트를 쓴다**

바깥 checkout 에만 로드맵이 있고 그 안쪽 worktree 에 설계문서가 있는 임시 저장소를 만든다. 설계문서에 `버림` 행을 두고 `defer-answer` 로 답 줄을 적은 뒤 `--impl` 을 돌린다. 「받는 곳 없는 미룸」 에 그 행이 없어야 한다. 답 줄을 적지 않은 `버림` 행은 그대로 경고되어야 한다(같은 임시 저장소의 다른 행).

- [ ] **Step 2: 실패를 보고, 경로 기준을 `defer-answer` 와 같게 고친다**

경로를 재는 법을 새로 짓지 말고 `deferral.py` 가 쓰는 기준을 따른다. 로드맵과 설계문서가 같은 worktree 에 있는 지금의 경우는 결과가 바뀌지 않는다.

- [ ] **Step 3: `spec-review` 의 넘김 줄에 받는 곳에 적는 값을 잇는다**

`references/brief-handoff.md` 의 미룸 줄에 있는 받는 곳 문장(로드맵이 있을 때의 값 · 정하지 못했을 때 `없음` · 로드맵이 없을 때의 값)을 같은 뜻으로 넣는다. 넘김 줄은 한 줄이어야 하고 `@<spec_path>` 로 시작하는 꼴을 지킨다. Task 6 이 고친 같은 파일의 다른 문단은 건드리지 않는다.

- [ ] **Step 4: 돌린다**

Run: `bash plugins/spec-distill/tests/test_bundle_coverage.sh && python3 -m unittest plugins/spec-distill/tests/test_deferral.py && bash plugins/spec-distill/tests/test_spec_review_commit_fence.sh && bash plugins/spec-distill/tests/test_epic_handoff.sh`
Expected: PASS

- [ ] **Step 5: Commit**

고친 파일만 `git add --` · `git commit --only -m "fix(spec-distill): 구현 대조가 답 줄을 설계문서 자리 기준으로 읽는다" --` 로 커밋한다. 넘김 줄은 따로 커밋해도 된다.

---

### Task 10: 기본 브랜치 합치기 · 판 올림 · 보고

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` · `plugins/spec-distill/CHANGELOG.md` · `plugins/spec-distill/README.md`
- Modify: `docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md`(`## 미룸` 표 — 미룬 것이 있을 때만)

- [ ] **Step 1: 기본 브랜치를 합친다**

계획 1 의 PR 이 아직 머지 전이면 `git merge origin/feature/single-spec-conductor` 도 함께 한다. 판은 계획 1 이 적은 판보다 위로 잡는다.

Run: `git fetch origin && git merge origin/main`
Expected: 충돌이 나면 「Global Constraints」 의 겹치는 파일 표를 보고 두 쪽의 뜻을 모두 살려 푼다. `finishing.md` · `spec-review/SKILL.md` · `roadmap-draft/SKILL.md` 는 이 계획이 바꾼 줄이 적으니 상대 쪽을 바탕으로 이 계획의 줄을 다시 얹는다.

- [ ] **Step 2: 판을 올린다**

Run: `git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json | grep '"version"'`
그 판에서 minor 를 하나 올린다. `CHANGELOG.md` 에는 바로 다음 판의 머리만 쓰고 바뀐 사실을 적는다 — 나누지 않는 일의 두 게이트 첫 선택지가 리더로 넘긴다 · 로드맵 잡기에서 돌아온 일이 하나짜리 로드맵으로 간다 · 리더를 쓸 수 없는 레포는 지금 길 · 새 스크립트 `single_roadmap.py`. 열린 다른 PR 이 같은 판을 적었는지 `gh pr list --state open --json number,headRefName` 으로 보고, 같은 판을 적은 PR 이 먼저 머지됐으면 이 걸음을 다시 한다.

- [ ] **Step 3: README 의 사실을 맞춘다**

Run: `grep -n "brainstorming\|이어서 계획 작성\|하나짜리" plugins/spec-distill/README.md`
Expected: 하나짜리 일이 brainstorming · writing-plans 로 바로 간다고 말하는 줄이 있으면 새 길로 고친다. 없으면 고치지 않는다.

- [ ] **Step 4: 겨냥 테스트를 다시 돌린다**

Run:
```bash
python3 -m unittest plugins/spec-distill/tests/test_single_roadmap.py plugins/spec-distill/tests/test_single_roadmap_reference.py plugins/spec-distill/tests/test_conductor_toc.py -v
bash plugins/spec-distill/tests/test_finish_commit_roadmap.sh && bash plugins/spec-distill/tests/test_finish_pr_merge.sh && bash plugins/spec-distill/tests/test_roadmap_draft_skill.sh && bash plugins/spec-distill/tests/test_proceed_gate_adopters.sh && bash plugins/spec-distill/tests/test_spec_review_commit_fence.sh && bash plugins/spec-distill/tests/test_context_worktree_entry.sh && bash plugins/spec-distill/tests/test_intent_sync_blocks.sh && bash plugins/spec-distill/tests/test_epic_conductor_skill.sh
bash shared/tests/test_changelog_integrity.sh && bash shared/tests/test_python_floor.sh && bash shared/tests/test_no_new_duplication.sh && python3 -m unittest plugins/quality-gates/tests/test_utf8_explicit.py
```
Expected: PASS. 전체 스위트는 여기서 돌리지 않는다 — 머지 준비 담당자가 공유 잠금 아래 한 번 돌린다.

- [ ] **Step 5: Commit**

```bash
git add -- plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/spec-distill/README.md
git commit --only -m "chore(spec-distill): 하나짜리 일의 리더 길 판 올림" -- plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md plugins/spec-distill/README.md
```

- [ ] **Step 6: 마지막 전체 리뷰에 수용 기준 보고를 시킨다**

고른 실행 방식의 마지막 전체 리뷰에 설계문서 `## Acceptance Criteria` 의 AC1 · AC2 · AC3 · AC4 · AC5 · AC6 · AC7 · AC14 · AC16 · AC17 · AC19 원문을 싣고 아래를 시킨다.

- AC 마다 한 줄씩 `AC1: 구현됨 — <근거>` 꼴로 보고한다. 판정은 `구현됨` · `미룸` · `빠짐` 가운데 하나다.
- 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지, 같은 것을 다시 만들지 않았는지 답한다 — 로드맵 잡기의 생성기 · 커밋 · PR · 머지 펜스를 그대로 쓰는가(새 펜스를 짓지 않았는가) · 폴더 이름과 번호 세기를 있는 함수로 하는가.
- AC3 · AC4 · AC5 · AC17 · AC19 는 모델이 따르는 글이다. 글이 있는지까지가 `구현됨` 의 근거이고, 실제로 걸어 보았는지는 따로 한 줄로 적는다(걸어 보지 못했으면 그렇게).
- AC14 는 15줄의 판정 표와 이 설계문서의 `## 미룸` 표를 읽어 답한다. 받는 곳이 아직 `없음` 인 행이 있으면 `미룸` 이 아니라 「리더의 질문을 기다린다」 로 적는다.

그 보고를 git 이 추적하지 않는 파일에 적는다.

- [ ] **Step 7: 미룬 것을 표에 올리고 구현 대조를 돌린다**

`미룸` · `빠짐` 과 리뷰 후속으로 미룬 것을 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. 받는 곳을 모르면 `없음` 이다.

Run: `python3 plugins/spec-distill/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md <보고 파일> --acs "AC1~AC7 · AC14 · AC16 · AC17 · AC19"`
Expected: 첫 줄과 경고를 그대로 리더에게 돌려준다. 설계문서를 고쳤으면 그 파일만 `git add --` · `git commit --only -m "docs(spec): single-spec-conductor 계획 2 미룸" --` 로 커밋한다. push 와 PR 은 리더의 절차를 따른다.

## 수용 기준마다 확인하는 법

| AC | 방법 | 자리 |
|---|---|---|
| AC1 | 임시 저장소 · 임시 원격 · 가짜 `gh` 로 만들기 → 커밋 → PR → 머지 → 상태 계산 | Task 2 · Task 4 Step 4 · Task 6 |
| AC2 | 같은 방법, 바로 설계한 갈래. 온전한 brief 가 있는 경우는 단위 테스트 | Task 3 Step 2 · Task 4 Step 5 · Task 6 |
| AC3 | 글 확인(두 조건) + PR 펜스의 `ONLY` · `MIXED` + 걸어 본다 | Task 4 Step 3 · Task 5 Step 1 · Task 6 Step 1 |
| AC4 | 스크립트의 거절 종료 코드 + 글 확인 + 걸어 본다 | Task 2 · Task 3 · Task 5 |
| AC5 | `usable` 단위 테스트 + 글 확인(옛 이름이 남아 있다) + 걸어 본다 | Task 3 Step 1 · Task 6 Step 1 |
| AC6 | 단위 테스트(같은 브랜치 거절) + 임시 저장소에서 머지 직후 단계 | Task 2 Step 3 · Task 4 Step 4 |
| AC7 | 임시 저장소에서 두 펜스(건너뛴 brief 포함) + 나눈 일의 있던 단언이 그대로 | Task 4 Step 1 · Step 3 |
| AC14 | 고친 문서를 읽는다 + 구현 대조 명령 | Task 8 Step 4 · 리더의 질문 |
| AC16 | 임시 저장소에서 놓기 → `-b` 없이 만들기 → 정리. 걸음 3 의 놓기는 하나짜리 로드맵에만 걸린다(글 확인) | Task 3 Step 4 · Task 5(걸음 3) |
| AC17 | 단위 테스트(옛 표 · 옛 파일) + 글 확인 + 걸어 본다 | Task 2 Step 3 · Task 6 Step 1 |
| AC19 | 글 확인 + 걸어 본다 | Task 5 Step 1 |
