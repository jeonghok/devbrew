# 판을 머지 직전에 고르기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 브랜치는 CHANGELOG 의 `## [Unreleased]` 에만 적고, 명령 하나(`tools/release/merge_pr.py`)가 main 의 판에서 한 칸 올려 적은 뒤 바로 머지한다.

**Architecture:** 글자만 다루는 모듈 둘(`changelog.py` · `plugin_version.py`)과 git · gh 를 부르는 명령 하나(`merge_pr.py`)로 가른다. gh 는 이미 있는 `plugins/spec-distill/scripts/gh_repo.py` 로만 부른다. 판 테스트 둘은 맨 위 `Unreleased` 를 받게 고친다.

**Tech Stack:** Python 3.9 표준 라이브러리 · git 2.38 이상(테스트의 `merge-tree --write-tree`) · unittest · bash

**Spec:** `docs/superpowers/specs/2026-12-24-version-at-merge-design.md`

## Global Constraints

- 종료 코드: 0 됨 · 1 멈춤(이유를 적는다) · 2 부른 꼴이 틀림 · 3 읽지 못함(git · gh 실패). 머지됨을 읽었으면 다른 PR 이 끼어들었어도 0 이고 알림을 함께 낸다.
- 지금 폴더의 git 레포에서 일한다. `gh_repo.py` 만 스크립트 파일이 있는 checkout 에서 찾는다.
- 기본 브랜치는 `origin/HEAD` 에서 읽는다. 이 계획의 「main」 은 그 브랜치다.
- 올릴 자리(`major` · `minor` · `patch`)를 짐작하지 않는다. 확인하지 못한 것을 됐다고 알리지 않는다.
- 되돌릴 때 사용자의 커밋이나 고친 파일을 잃지 않는다: 합치기는 `git merge --abort`, 방금 만든 커밋은 HEAD 가 그 커밋일 때만 `git reset --keep <앞 커밋>`. `--hard` · `--force` · `git stash` 를 쓰지 않는다.
- 훅 · CI · 자동 릴리스 도구를 더하지 않는다. 플러그인이 다른 레포에 시키는 방식(`plugins/project-init/templates/`)은 바꾸지 않는다.
- `conducting-manual.md` · `conducting-step-5.md` · `pr-merge.md` · `merge-prep.md` · `conductor_status.py` 는 고치지 않는다.
- 이 브랜치에서 어느 `plugin.json` 의 판도 올리지 않는다. 목표 판 번호는 없다. spec-distill 의 변경은 `plugins/spec-distill/CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
- 테스트 전에 `docs/testing.md`, 플러그인 파일 전에 `docs/plugin-authoring.md` 를 읽는다. 테스트는 하나씩 쓰고, 실패를 보고, 통과시킨다. 가짜는 gh 와 git 원격에만 둔다.
- `python3` 를 인라인(`-c` · `-` · `-m`)으로 부르면 `-I` 를 붙인다. 파일은 늘 `encoding="utf-8"` 로 읽고 쓴다.
- 커밋: Conventional Commits, 한국어 설명, pathspec 으로. 구현 커밋마다 트레일러 `Spec: docs/superpowers/specs/2026-12-24-version-at-merge-design.md`.
- 과제 안의 좁은 테스트는 서로 기대지 않는 것끼리 동시에 돌린다(6개까지). 전체 스위트는 보낸 글의 잠금 줄(`suite_lock.py run --lock …`)로만 돌린다.
- 이 계획은 #515 를 과제 7 에서만 기다린다. 머지(AC12)와 이슈 #470 의 처분은 리더와 사용자의 몫이다.

## Review Focus

1. 판 테스트가 도는 약 25초 사이에 Ctrl-C 를 누름 — 올리기 전이면 판을 적은 커밋이 되돌아가고 원격은 그대로다(과제 5).
2. 새 파일을 `git add` 하지 않은 채 부름 — 테스트에는 있었지만 머지에는 빠지는 파일이라, 이름을 대고 멈춘다(과제 3 · 4).
3. 옛 방식으로 판을 두 번 올려 새 절이 둘인 브랜치 + 나아간 main — 한 절을 조용히 버리지 않고 파일 이름을 대고 멈춘다(과제 2).
4. 항목 안의 코드 블록에 `- ` 나 `### ` 로 시작하는 줄이 있음 — 항목이 쪼개지지 않는다(과제 2).
5. 레포의 하위 폴더에서, 또는 다른 checkout 의 스크립트로 부름 — 지금 폴더의 레포에서 똑같이 된다(과제 3).

## 테스트할 자리

설계문서에 이 절이 없어(`docs/testing.md` 「테스트할 자리」) 여기 둔다. PR 본문에도 같은 표를 싣는다.

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `test_changelog_integrity.sh` · `test_version_bump_merge.sh` 의 종료 코드와 ✗ 줄 | AC11 | 맨 위 `Unreleased` 의 받음과 거절 · 못 잡음: 실제 CHANGELOG 의 모든 옛 꼴 | `tools/release/test_version_locks.py`, 뒤의 것은 자기 준비물 레포 |
| `changelog.sync(base, ours, theirs)` | AC2 – AC4 의 글자 규칙 | 갈라진 자리 · 두 쪽의 조합. 조합이 많아 명령줄로 하면 조합마다 레포가 든다 · 못 잡음: git 충돌 | `tools/release/test_changelog.py` |
| `merge_pr.py --sync` 의 종료 코드 · 남은 커밋과 파일 | AC2 – AC4 | 합치기와 되돌리기 · 못 잡음: 실제 GitHub | `tools/release/test_sync.py` |
| `merge_pr.py <PR> --bump …` 의 종료 코드 · 원격과 로컬의 끝 | AC1 · AC5 – AC10 | 멈춤 · 되돌리기 · 이어 가기 · 못 잡음: 실제 GitHub 의 거절 문구와 지연 | `tools/release/test_merge.py`(AC1 · AC5 – AC7) · `tools/release/test_merge_failures.py`(AC8 – AC10) |
| `CLAUDE.md` 의 「- 판 올림:」 줄 | AC13 | 새 순서의 낱말이 사라짐 · 못 잡음: 모델이 따르는지 | `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` |

## File Structure

| 파일 | 맡는 것 |
|---|---|
| `tools/release/changelog.py` | CHANGELOG 글자: 절 · 항목 가르기, `--sync` 의 합치기, 새 판의 제목. git 을 모른다 |
| `tools/release/plugin_version.py` | `plugin.json` 의 판 줄, 판 한 칸 올리기, 설치본이 바뀐 플러그인 찾기 |
| `tools/release/merge_pr.py` | 명령줄 · git · gh · 되돌리기 · 알림 |
| `tools/release/release_fixture.py` | 테스트 준비물: 임시 원격 · 작업 레포 · 가짜 gh · 가짜 ssh |

---

### Task 0: 가벼운 다시 확인

**받는 AC:** 없음(근거 확인)

**Files:** 고치지 않는다.

- [ ] **Step 1: 설계문서의 근거를 지금 코드에서 본다**

`git fetch origin` 뒤 `origin/main` 의 파일로 본다(`git show origin/main:<경로>`). 계획을 쓴 때(`origin/main` = `311b5c5bb`)는 모두 맞았다.

| 근거 | 맞는 상태 |
|---|---|
| `gh_repo.py` | `pr-identity <번호>` 가 `<state> <base> <head> <true\|false> <head 커밋>` 을 내고, `pr-merge <번호> --merge --match-head-commit <40자>` 가 있다. 함수 `gh_json` · `pr_view` · `gh_slug` · 예외 `GhStop` 이 있다 |
| `test_version_bump_merge.sh` 의 (3) | `plugins/<X>/` 의 `tests/` · `CHANGELOG.md` · `README.md` 를 빼고, `tests/` 밖 링크의 `shared/` 파일을 센다 |
| `test_changelog_integrity.sh` | `## [Unreleased]` 를 C4 · C2 로 거절한다 |
| `test_governance_no_capability_caps.sh` | `CLAUDE.md` 의 「- 판 올림:」 줄에서 셋, `commit-conventions.md` 에서 하나를 글자로 본다 |
| `conductor-dispatch.md` | 「10. **판 번호.**」 항목이 있다 |
| `conductor-state-branch.md` | `` `판 번호` 줄 `` 을 말하는 자리가 둘이다(「맞출 때」 4번 · 「기본 브랜치에 올리기」 문단) |
| `gh pr view 515 --json state` | 열림이면 과제 7 앞에서 멈춘다. 머지됐으면 멈추지 않고 간다 |

- [ ] **Step 2: 다르면 멈춘다** — 다른 자리와 지금 글을 결과 파일에 적고 리더에게 알린다. 다 맞으면 확인한 `origin/main` 커밋을 적고 다음으로 간다. 커밋은 없다.

---

### Task 1: 판 테스트 둘이 맨 위 `Unreleased` 를 받는다

**받는 AC:** AC11

**Files:**
- Modify: `shared/tests/test_changelog_integrity.sh`(헤딩 열거 바로 뒤 · 머리 주석의 C2 · C4 설명)
- Modify: `shared/tests/test_version_bump_merge.sh`(`# guards:` · 머리 주석 · `--emit-scanned` · `check_repo` · 준비물)
- Create: `tools/release/test_version_locks.py`

**Interfaces:**
- Produces: 두 테스트가 정확히 `## [Unreleased]` 인 줄을 「아직 판을 고르지 않은 절」 로 읽는다. 과제 2 의 `UNRELEASED` 와 같은 글자다.

- [ ] **Step 1: `test_version_locks.py` 를 쓴다** — `setUpClass` 에서 임시 레포 하나를 세우고(플러그인 `p`, 판 `1.0.1`, 실제 `test_changelog_integrity.sh` 와 `assert.sh` 의 사본, `git add`), 케이스마다 CHANGELOG 만 바꿔 쓴다.

```python
V = "## [1.0.1] — 2026-01-02\n\n### Fixed\n- 둘\n\n## [1.0.0] — 2026-01-01\n\n### Added\n- 하나\n"
U = "## [Unreleased]\n\n### Fixed\n- 셋\n\n"

class ChangelogIntegrity(unittest.TestCase):
    def test_unreleased_on_top_is_accepted(self):
        self.assertEqual(self.run_with("# Changelog\n\n" + U + V).returncode, 0)

    def test_two_unreleased_fail(self):
        got = self.run_with("# Changelog\n\n" + U + U + V)
        self.assertEqual(got.returncode, 1)
        self.assertIn("Unreleased", got.stdout)

    def test_unreleased_below_a_version_fails(self):
        first, second = V.split("## [1.0.0]")
        self.assertEqual(self.run_with("# Changelog\n\n" + first + U + "## [1.0.0]" + second).returncode, 1)

    def test_section_under_unreleased_must_match_plugin_json(self):
        # 맨 위가 Unreleased 여도 그 아래 첫 판은 plugin.json 과 같아야 한다
        self.assertEqual(self.run_with("# Changelog\n\n" + U + "## [1.0.2] — 2026-01-03\n\n- 넷\n\n" + V).returncode, 1)
```

- [ ] **Step 2: 실패를 본다** — `python3 tools/suite/run_unittest_dir.py tools/release`. 첫 케이스가 rc 1 로 FAIL.

- [ ] **Step 3: `test_changelog_integrity.sh` 를 고친다** — `headings` 를 뽑은 뒤 `## [Unreleased]` 와 정확히 같은 줄을 센다. 둘 이상이거나 하나인데 첫 헤딩이 아니면 `no "C6: …"` 를 내고, 어느 쪽이든 그 줄들을 `headings` 에서 뺀 뒤 `hn` 을 센다. 나머지 검사(C2 – C5)는 그대로다. 빼고 남은 헤딩이 0개면 지금의 「0개 뽑았다」 실패 그대로다. 머리 주석의 「실제로 재는 것」 에 C6 한 줄을 더한다.

- [ ] **Step 4: 통과를 본다** — Step 2 의 명령과 `bash shared/tests/test_changelog_integrity.sh` 를 동시에 돌린다. 둘 다 rc 0.

- [ ] **Step 5: `test_version_bump_merge.sh` 에 준비물 둘을 더하고 실패를 본다** — 「내지 않아야 하는 것」 에 `ua`, 「내야 하는 것」 에 `ub` 를 둔다. 둘 다 `newrepo` 뒤 판을 1.1.0 으로 올렸다 1.0.0 으로 되돌리고 `a.md` 를 고친 브랜치다.

```bash
# ua: CHANGELOG 맨 위가 `## [Unreleased]`
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" "" "자: 맨 위가 Unreleased 면 아직 판을 고르지 않은 것이라 내지 않는다"
# ub: CHANGELOG 맨 위가 `## [1.0.0] — 2026-01-01` 이고 Unreleased 는 그 아래
assert_eq "$(check_repo "$R" "$(g merge-base HEAD trunk)")" \
  "같은 판으로 합쳐졌다: p (판 1.0.0 · 바뀐 파일 plugins/p/a.md)" "차: 맨 위가 판 번호면 그대로 낸다"
```

Run: `bash shared/tests/test_version_bump_merge.sh` — 「자」 만 ✗.

- [ ] **Step 6: `check_repo` 를 고친다** — `HEAD:plugins/<p>/CHANGELOG.md` 의 첫 `^## \[` 줄이 `## [Unreleased]` 면 `continue`. `# guards:` 에 `plugins/*/CHANGELOG.md` 를, `--emit-scanned` 의 `ls-files` 에 `'plugins/*/CHANGELOG.md'` 를 더한다. 머리 주석의 조건 목록에 이 예외와 이유(판을 올렸다가 `--sync` 로 되돌린 브랜치)를 적는다.

- [ ] **Step 7: 통과를 본다** — 셋을 동시에: `bash shared/tests/test_version_bump_merge.sh` · `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `python3 tools/suite/run_unittest_dir.py tools/release`. 모두 rc 0.

- [ ] **Step 8: 커밋** — `test(release): 판 테스트가 맨 위 Unreleased 를 받는다`

---

### Task 2: CHANGELOG 합치기 규칙 `changelog.py`

**받는 AC:** AC2 · AC3 · AC4(글자 규칙)

**Files:**
- Create: `tools/release/changelog.py`
- Test: `tools/release/test_changelog.py`

**Interfaces:**
- Produces:
  - `UNRELEASED = "## [Unreleased]"`
  - `class PastEdited(Exception)` — 이 브랜치가 지난 줄을 고쳤고 main 도 그 파일을 바꿨다
  - `split(text: str) -> tuple[str, list[tuple[str, str]]]` — (머리, [(제목 줄, 본문)]). 이어 붙이면 원문과 같다
  - `label(heading: str) -> str` — `[` 와 `]` 사이
  - `items(body: str) -> list[tuple[str | None, str]]` — [(소제목 줄 또는 None, 항목)]
  - `render(its: list[tuple[str | None, str]]) -> str` — 절 본문. 빈 줄로 시작하고 빈 줄로 끝난다
  - `sync(base: str, ours: str, theirs: str) -> str` — `PastEdited` 를 낼 수 있다
  - `own_section(main: str, head: str) -> str | None` — main 의 판 절들 위에 정확히 하나 더 있는 맨 위 절의 본문. 없거나 둘 이상이면 None
  - `residue(main: str) -> str | None` — main 맨 위에 남은 `Unreleased` 의 본문
  - `release(text: str, version: str, date: str) -> str` — 맨 위 절의 제목을 `## [<판>] — <날짜>` 로

**항목 규칙** (`items`):
- `### ` 줄은 소제목이다. `- ` · `* ` 로 줄 첫 칸에서 시작하는 줄이 새 항목이다.
- 빈 줄 뒤에 들여쓰지 않은 줄이 오면 새 항목(문단)이다. 들여쓴 줄과 빈 줄 없이 이어진 줄은 앞 항목의 것이다.
- ` ``` ` 울타리 안은 가르지 않는다.
- `render` 는 소제목이 처음 나온 순서로 모으고, 소제목 없는 항목을 맨 앞에 두며, 같은 소제목 아래 같은 글자의 항목은 한 번만 싣는다. 목록 항목끼리는 줄바꿈 하나, 그 밖은 빈 줄로 잇는다.

**`sync` 의 규칙** — base 는 갈라진 자리, ours 는 이 브랜치, theirs 는 main 이다.

| base 맨 위 | 이 브랜치의 절(own) | 지난 줄을 고쳤는가(past) |
|---|---|---|
| `Unreleased` | ours 맨 위 절(제목이 판 번호여도)의 항목에서 base 맨 위 절의 항목을 뺀 것 | base 맨 위 절의 항목 가운데 ours 에 없는 것이 있거나, 머리 또는 둘째 절부터가 base 와 다르다 |
| 그 밖 | ours 맨 위 절의 `label` 이 base 의 어느 절에도 없으면 그 절 전체, 있으면 없음 | 머리 또는 own 을 뺀 절들이 base 와 다르다 |

1. `theirs == base` 면 ours 를 그대로 두고, own 절(또는 base 가 `Unreleased` 였던 맨 위 절)의 제목만 `## [Unreleased]` 로 바꾼다. own 이 없으면 ours 그대로다.
2. past 면 `PastEdited`.
3. own 이 비었으면 theirs 그대로.
4. theirs 맨 위가 `Unreleased` 면 `render(items(theirs 의 절) + own)` 한 절로 합친다. 아니면 theirs 의 첫 절 앞에 own 을 `## [Unreleased]` 로 끼운다. own 이 절 전체일 때는 본문을 다시 짜지 않고 글자 그대로 옮긴다.

- [ ] **Step 1: 테스트를 하나씩 쓰고 실패 → 통과로 간다**

```python
P = "# Changelog\n\n"
V1 = "## [1.0.0] — 2026-01-01\n\n### Added\n- 첫\n"
V11 = "## [1.1.0] — 2026-01-02\n\n### Fixed\n- 남의 수리\n\n"
def U(body): return "## [Unreleased]\n\n" + body + "\n"
MINE = "### Fixed\n- 내 수리\n  둘째 줄\n"
STACK_BASE = P + U("### Fixed\n- 남의 수리\n") + V1          # 앞 PR 이 아직 머지되지 않은 자리에서 갈라졌다
STACK_OURS = P + U("앞 글\n\n### Added\n- 새\n\n### Fixed\n- 남의 수리\n- 내 수리\n") + V1
STACK_WANT = P + U("앞 글\n\n### Added\n- 새\n\n### Fixed\n- 내 수리\n") + V11 + V1

class Sync(unittest.TestCase):
    def test_own_section_goes_on_top_of_main(self):
        self.assertEqual(c.sync(P + V1, P + U(MINE) + V1, P + V11 + V1), P + U(MINE) + V11 + V1)

    def test_second_sync_changes_nothing(self):
        once = P + U(MINE) + V11 + V1
        self.assertEqual(c.sync(P + V11 + V1, once, P + V11 + V1), once)

    def test_old_way_section_becomes_unreleased_even_when_main_took_the_number(self):
        ours = P + "## [1.1.0] — 2026-01-02\n\n" + MINE + "\n" + V1
        self.assertEqual(c.sync(P + V1, ours, P + V1), P + U(MINE) + V1)               # main 그대로
        self.assertEqual(c.sync(P + V1, ours, P + V11 + V1), P + U(MINE) + V11 + V1)   # main 이 같은 번호를 씀

    def test_stacked_branch_keeps_only_what_it_added(self):
        self.assertEqual(c.sync(STACK_BASE, STACK_OURS, P + V11 + V1), STACK_WANT)

    def test_rejected_merge_heading_is_read_the_same(self):
        ours = STACK_OURS.replace("## [Unreleased]", "## [1.1.0] — 2026-01-03")
        self.assertEqual(c.sync(STACK_BASE, ours, P + V11 + V1), STACK_WANT)

    def test_unreleased_left_on_main_becomes_one_section(self):
        got = c.sync(P + V1, P + U("### Fixed\n- 같은 것\n- 내 수리\n") + V1, P + U("### Fixed\n- 같은 것\n- 버튼\n") + V1)
        self.assertEqual(got, P + U("### Fixed\n- 같은 것\n- 버튼\n- 내 수리\n") + V1)

    def test_nothing_added_follows_main(self):
        self.assertEqual(c.sync(P + V1, P + V1, P + V11 + V1), P + V11 + V1)

    def test_edited_past_section_stays_when_main_did_not_move(self):
        ours = P + U(MINE) + V1.replace("- 첫", "- 첫 글을 고침")
        self.assertEqual(c.sync(P + V1, ours, P + V1), ours)

    def test_edited_past_stops_when_main_moved(self):
        for base, ours in ((P + V1, P + U(MINE) + V1.replace("- 첫", "- 고침")),          # 지난 절
                           (STACK_BASE, STACK_OURS.replace("- 남의 수리", "- 고친 수리")),  # 갈라진 자리의 Unreleased
                           (P + V1, P + "## [1.2.0] — 2026-01-04\n\n- 둘\n\n## [1.1.0] — 2026-01-03\n\n- 하나\n\n" + V1)):  # 새 절 둘
            with self.assertRaises(c.PastEdited):
                c.sync(base, ours, P + V11 + V1)

class Items(unittest.TestCase):
    def test_fence_and_wrapped_lines_stay_in_their_item(self):
        body = "\n### Fixed\n- 하나\n  ```\n- 목록이 아니다\n### 소제목이 아니다\n  ```\n- 둘\n"
        self.assertEqual([i for _s, i in c.items(body)],
                         ["- 하나\n  ```\n- 목록이 아니다\n### 소제목이 아니다\n  ```", "- 둘"])

    def test_real_changelogs_lose_nothing(self):
        seen = 0
        for path in glob.glob(os.path.join(ROOT, "plugins", "*", "CHANGELOG.md")):
            with open(path, encoding="utf-8") as fh:
                text = fh.read()
            head, parts = c.split(text)
            self.assertEqual(head + "".join(h + b for h, b in parts), text)
            for heading, body in parts:
                seen += 1
                self.assertEqual(set(c.items(c.render(c.items(body)))), set(c.items(body)), (path, heading))
        self.assertGreater(seen, 100)

class Release(unittest.TestCase):
    def test_own_section_and_heading(self):
        head = P + U(MINE) + V1
        self.assertIn("- 내 수리", c.own_section(P + V1, head))
        self.assertIsNone(c.own_section(P + V1, P + V1))                    # 없다
        self.assertIsNone(c.own_section(P + V1, P + U(MINE) + V11 + V1))    # 둘이다
        self.assertEqual(c.release(head, "1.0.1", "2026-01-05"), head.replace("## [Unreleased]", "## [1.0.1] — 2026-01-05"))
```

- [ ] **Step 2: 통과를 본다** — `python3 tools/suite/run_unittest_dir.py tools/release`, rc 0.

- [ ] **Step 3: 커밋** — `feat(release): CHANGELOG 의 Unreleased 절을 합치는 규칙`

---

### Task 3: `--sync`

**받는 AC:** AC2 · AC3 · AC4

**Files:**
- Create: `tools/release/plugin_version.py` · `tools/release/merge_pr.py` · `tools/release/release_fixture.py`
- Test: `tools/release/test_sync.py`

**Interfaces:**
- Consumes: 과제 2 의 `changelog.sync` · `PastEdited`
- Produces:
  - `plugin_version.py`: `class JsonConflict(Exception)` · `version_of(text: str) -> str | None`(판이 없으면 None, JSON 이 아니면 `JsonConflict`) · `with_version(text: str, version: str) -> str`(판 값의 글자만 바꾼다) · `merge_json(base: str, ours: str, theirs: str) -> str`
  - `merge_pr.py`: `class Stop(Exception)`(종료 코드 1) · `class Unread(Exception)`(종료 코드 3) · `git(*args: str) -> str`(실패하면 `Unread`) · `main(argv: list[str] | None = None) -> int`
  - `release_fixture.py`: 아래 `Repo`

**준비물 `Repo`** — 틀을 `setUpClass` 에서 한 번 세우고 케이스마다 `shutil.copytree(symlinks=True)` 로 복사한다.
- `hub.git`(원격)과 `work`(작업 레포). 플러그인 `p`(판 1.0.1, CHANGELOG 절 둘, 링크 `plugins/p/s.py → ../../shared/s.py`, `plugins/p/tests/t.py → ../../../shared/t.py`)와 `q`(판 2.3.4, 절 둘). 실제 판 테스트 둘과 `assert.sh` 의 사본도 커밋한다.
- origin 은 `git@github.com:me/r.git` 다. `gh_repo.py` 가 origin 주소에서 레포 이름을 읽으므로 로컬 경로나 `insteadOf` 는 쓸 수 없다. `GIT_SSH` 의 가짜 ssh 가 마지막 인자의 `'me/r.git'` 을 `hub.git` 경로로 바꿔 돌린다(`GIT_SSH_VARIANT=simple`).
- `GIT_CONFIG_GLOBAL=/dev/null` · `GIT_CONFIG_NOSYSTEM=1` · 빈 `GH_CONFIG_DIR` · `GH_REPO` 와 `GH_HOST` 없음 · `PYTHONDONTWRITEBYTECODE=1`.
- 메서드: `write(path, text)` · `read(path)` · `commit(message, *paths)`(경로가 없으면 모두) · `git(*args) -> str` · `branch(name, start="origin/main")` · `rev(ref="HEAD") -> str` · `hub_rev(branch) -> str` · `on_main(files: dict[str, str])`(다른 clone 에서 main 에 커밋해 올린다) · `run(*args, cwd=None) -> CompletedProcess`(이 레포의 `merge_pr.py` 를 `work` 에서).

**`--sync` 의 차례:**
1. `git status --porcelain` 이 비지 않았거나(추적하지 않는 파일도 센다 — 무시되는 파일은 빼고), 브랜치가 없거나(떨어진 HEAD), 기본 브랜치 위면 `Stop`. 파일 이름을 댄다.
2. `git fetch origin`. `origin/HEAD` 가 없으면 `Unread` 이고 `git remote set-head origin -a` 를 알린다.
3. 갈라진 자리(`git merge-base HEAD origin/<main>`) · HEAD · main 의 글로, HEAD 와 main 양쪽에 있는 `plugins/*/CHANGELOG.md` 와 양쪽에 판이 있는 `plugin.json` 의 새 글을 모두 먼저 셈한다. `PastEdited` · `JsonConflict` 는 파일 이름으로 모은다.
4. `git merge --no-ff --no-commit origin/<main>`. 이미 합쳐져 있으면 git 이 아무것도 하지 않는다 — 그때도 5 로 간다. 충돌한 파일이 없는데 실패하면 되돌리고 git 의 말을 실어 `Unread` 다.
5. 셈한 글을 쓰고 `git add` 한다. 아직 충돌인 파일(`git diff --name-only --diff-filter=U`)과 3 에서 모은 이름이 하나라도 있으면 `git merge --abort`(합치는 중이 아니었으면 쓰기 전에 멈춘다) 뒤 이름을 모두 대고 `Stop`.
6. 합치는 중이거나 바뀐 것이 있으면 커밋한다. 없으면 바뀐 것이 없다고 알리고 0. 올리지 않는다.

**`merge_json`:** base 와 ours 의 판을 theirs 의 판으로 바꾼 뒤 견준다. ours 가 base 와 같으면 theirs, theirs 가 base 와 같으면 ours 의 글자 그대로다. 둘 다 다르면 맨 위 키마다 셋을 견줘 한쪽만 바꾼 값을 따르고, 같은 키를 다르게 바꿨으면 `JsonConflict` 다. 결과는 `json.dumps(…, ensure_ascii=False, indent=2) + "\n"` 이다(세 플러그인의 파일이 지금 이 꼴이다). 줄 단위 합치기(`git merge-file`)는 쓰지 않는다 — 붙어 있는 두 줄을 각각 고친 것도 충돌로 낸다.

- [ ] **Step 1: 준비물과 첫 테스트를 쓰고 실패를 본다**

```python
class SyncCommand(ReleaseCase):
    def test_puts_this_branch_on_top_of_a_released_main(self):       # AC2
        r = self.repo; r.branch("feature/a")
        r.write(CL_P, with_unreleased(r.read(CL_P), "### Fixed\n- 내 수리")); r.write("plugins/p/a.md", "x\n"); r.commit("고침")
        r.on_main(released("p", "1.0.2", "### Fixed\n- 남의 수리"))
        got = r.run("--sync")
        self.assertEqual(got.returncode, 0, got.stderr)
        self.assertEqual(headings(r.read(CL_P)), ["Unreleased", "1.0.2", "1.0.1", "1.0.0"])
        self.assertEqual(version(r, "p"), "1.0.2")
        self.assertEqual(r.git("rev-parse", "HEAD^2").strip(), r.rev("origin/main"))   # 합침 커밋
        self.assertNotEqual(r.hub_rev("main"), r.rev())                                # 올리지 않는다
```

`CL_P = "plugins/p/CHANGELOG.md"`. 아래는 `release_fixture.py` 의 것이다: 테스트 클래스 `ReleaseCase`(케이스마다 새 `self.repo`) · `with_unreleased(text, body) -> str`(첫 `## [` 앞에 `## [Unreleased]` 절을 끼운다) · `released(plugin, version, body) -> dict[str, str]`(그 판을 낸 `plugin.json` 과 CHANGELOG — `on_main` 에 준다) · `headings(text) -> list[str]`(`[` 와 `]` 사이) · `version(repo, plugin) -> str`.

- [ ] **Step 2: `merge_pr.py --sync` 를 만들어 통과시킨다** — `argparse` 로 `--sync` 와 `<PR> --bump …` 를 가른다. 둘을 함께 주거나 둘 다 없으면 2. `--bump` 의 꼴이 `<이름>=<major|minor|patch>` 가 아니거나 같은 플러그인을 두 번 주면 2.

- [ ] **Step 3: 나머지를 하나씩 더한다**

| 테스트 | 준비 | 단언 |
|---|---|---|
| `test_old_way_branch_becomes_new_way` (AC3) | 브랜치가 `p` 를 1.0.2 로 올리고 `description` 을 고침. main 은 그대로인 때와 main 도 1.0.2 를 쓴 때 | rc 0 · 판이 main 과 같다 · 맨 위 절이 `Unreleased` · 고친 `description` 이 남는다 |
| `test_plugin_json_keeps_both_sides` (AC3) | 브랜치가 `description`, main 이 판과 `author` 를 고침 | rc 0 · 셋 다 남는다 |
| `test_same_json_value_changed_twice_stops` (AC4) | 양쪽이 `description` 을 다르게 고침 | rc 1 · stderr 에 `plugins/p/.claude-plugin/plugin.json` · 끝 커밋과 `git status --porcelain` 이 부르기 전과 같다 |
| `test_other_conflict_is_undone` (AC4) | `plugins/p/a.md` 와 `CHANGELOG.md` 의 지난 절을 양쪽이 고침 | rc 1 · 두 이름이 모두 나온다 · `MERGE_HEAD` 가 없다 · 끝 커밋이 그대로다 |
| `test_edited_past_section_survives` (AC4) | main 은 그 파일을 바꾸지 않음 | rc 0 · 고친 지난 절이 남는다 |
| `test_twice_is_the_same` (AC2) | 두 번 돌림 | 둘째는 rc 0 이고 끝 커밋이 그대로다 |
| `test_untouched_plugin_follows_main` (AC2) | main 만 `q` 를 냄 | `q` 의 CHANGELOG 가 `origin/main` 의 것과 글자가 같다 |
| `test_stops_before_touching_anything` | 추적 파일을 고침 · `new.py` 를 추가하지 않음 · main 위 · 떨어진 HEAD | 모두 rc 1 · 앞의 둘은 파일 이름이 나온다 · 끝 커밋이 그대로다 |
| `test_runs_from_a_subfolder` | `cwd=work/plugins/p` | rc 0 |
| `test_wrong_calls` | 인자 없음 · `--sync 5` · `5 --bump p=big` · `5 --bump p=minor --bump p=patch` | 모두 rc 2 |

- [ ] **Step 4: 통과를 본다** — 셋을 동시에: `python3 tools/suite/run_unittest_dir.py tools/release` · `bash shared/tests/test_inline_python_isolated.sh` · `python3 tools/suite/run_unittest_dir.py tools/suite test_mktemp_template.py`. 모두 rc 0.

- [ ] **Step 5: 커밋** — `feat(release): 전체 테스트 앞에서 판 파일을 맞추는 --sync`

---

### Task 4: 확인하고 판을 적어 머지한다

**받는 AC:** AC1 · AC5 · AC6 · AC7

**Files:**
- Modify: `tools/release/plugin_version.py` · `tools/release/merge_pr.py` · `tools/release/release_fixture.py`
- Test: `tools/release/test_merge.py`

**Interfaces:**
- Consumes: 과제 2 의 `own_section` · `residue` · `release`, 과제 3 의 전부, `gh_repo.pr_view` · `gh_repo.gh_json` · `gh_repo.GhStop`, `gh_repo.py pr-merge` 명령
- Produces:
  - `plugin_version.py`: `bump(version: str, part: str) -> str` · `changed_plugins(git, main: str, head: str) -> dict[str, list[str]]`(설치본이 바뀐 플러그인 → 바뀐 파일. `git` 은 `merge_pr.git` 꼴의 함수)
  - `merge_pr.py`: `check(pr: int, bumps: dict[str, str]) -> Plan`. `Plan` 은 `main: str`(확인한 main 커밋) · `head: str` · `branch: str` · `versions: dict[str, str]`(플러그인 → 새 판)을 갖는 dataclass 다
  - `Repo`: `pr(number, head, **over)` · `gh(**settings)` · `hub_read(path) -> str`(원격 main 의 글) · `hub_version(plugin) -> str` · `ready(number, branch, plugin, body)`(`origin/main` 에서 브랜치를 만들어 그 플러그인의 `a.md` 와 `Unreleased` 를 적고, `--sync` · 올리기 · PR 열기까지)
  - `release_fixture.py` 의 `sections(text) -> dict[str, str]`(판 → 본문) · `CL_Q` · `Q_LOG`(준비물의 `q` CHANGELOG 원문)

**가짜 gh** — `PATH` 앞의 python 스크립트가 옆의 JSON 상태를 읽는다. `pr view` 는 요청한 `--json` 칸만 내고 `headRefOid` 는 `hub.git` 의 그 브랜치 끝이다. `pr merge` 는 `--match-head-commit` 이 그 끝과 다르면 rc 1, 같으면 `hub.git` 안에서 `git merge-tree --write-tree` 와 `commit-tree -p main -p head` 로 합치고 상태를 `MERGED` 로 바꾼다. 충돌하면 rc 1 이다.

**확인의 세부** (설계 「머지」 1):
- 고친 파일은 과제 3 의 1 과 같이 본다. PR 은 `state == OPEN` · `isCrossRepository == false` · `headRefName` 이 지금 브랜치 · `baseRefName` 이 main · `headRefOid` 가 HEAD.
- `git fetch origin` 뒤 `git merge-base --is-ancestor origin/<main> HEAD`. 아니면 `--sync` 와 전체 테스트를 다시 하라고 알린다.
- `changed_plugins` 는 main 과 HEAD 를 견준다. `plugin.json` 은 판 값을 같게 맞춘 글끼리 견준다. 양쪽에 있고 양쪽에 판이 있는 플러그인만 센다.
- 바뀐 플러그인 − `--bump` 는 모자람, `--bump` − 바뀐 플러그인 − main 에 `Unreleased` 가 남은 플러그인은 남음이다. 이름과 바뀐 파일을 함께 댄다.
- 올릴 플러그인마다 `own_section` 이 None 이거나 항목이 없으면 멈춘다. 바뀐 플러그인인데 그 항목들이 `residue(main)` 의 항목과 같으면 멈춘다. 바뀌지 않은 플러그인은 `Unreleased` 가 남은 main 의 절을 그대로 낸다.
- main 의 판이 `<숫자>.<숫자>.<숫자>` 가 아니면 멈춘다.

**적고 머지하기:** 새 판은 늘 main 의 판에서 셈한다. 적은 뒤 바뀐 것이 없으면(머지가 거절된 뒤 같은 날 다시 부름) 커밋을 새로 만들지 않고 지금 끝으로 간다. 날짜는 `datetime.date.today().isoformat()`. 판 테스트 둘은 동시에 돌리고 둘 다 끝나기를 기다린다. 올리기는 `git push origin HEAD:refs/heads/<브랜치>`. 머지는 `gh_repo.py pr-merge <PR> --merge --match-head-commit <커밋>` 을 하위 프로세스로 부르고, `pr_view` 의 `state` 가 `MERGED` 인 것을 읽은 뒤에만 0 이다.

- [ ] **Step 1: AC1 을 쓰고 실패를 본 뒤 통과시킨다**

```python
class Merge(ReleaseCase):
    def test_two_branches_merge_one_after_another(self):              # AC1
        r = self.repo
        for name, body in (("feature/a", "### Fixed\n- 첫째"), ("feature/b", "### Fixed\n- 둘째")):
            r.branch(name)                                             # 둘 다 같은 main 에서 갈라진다
            r.write(CL_P, with_unreleased(r.read(CL_P), body)); r.write("plugins/p/%s.md" % name[-1], "x\n"); r.commit("고침")
        for number, name in ((1, "feature/a"), (2, "feature/b")):
            r.git("switch", "-q", name)
            self.assertEqual(r.run("--sync").returncode, 0)
            r.git("push", "-q", "origin", "HEAD:refs/heads/" + name); r.pr(number, name)
            got = r.run(str(number), "--bump", "p=patch")
            self.assertEqual(got.returncode, 0, got.stderr)
        self.assertEqual(r.hub_version("p"), "1.0.3")
        self.assertEqual(headings(r.hub_read(CL_P)), ["1.0.3", "1.0.2", "1.0.1", "1.0.0"])
        self.assertIn("- 둘째", sections(r.hub_read(CL_P))["1.0.3"])
        self.assertIn("- 첫째", sections(r.hub_read(CL_P))["1.0.2"])
```

- [ ] **Step 2: 멈추는 길을 하나씩 더한다** — 멈춤 케이스는 모두 rc 1 이고 로컬 끝 · 원격 브랜치 끝 · 원격 main 이 부르기 전과 같다.

| 테스트 | 준비 | 더 보는 것 |
|---|---|---|
| `test_main_moved_after_sync` (AC5) | `--sync` 와 올리기 뒤 `on_main` | stderr 에 `--sync` |
| `test_pr_must_be_this_branch` | PR 이 닫힘 · 다른 레포 · 다른 브랜치 · 끝 커밋이 다름 | 넷 다 멈춘다 |
| `test_dirty_or_unadded_file_stops` | 고친 파일 · 추가하지 않은 `new.py` | 파일 이름 |
| `test_missing_bump_names_plugin_and_files` (AC6) | `p` 를 고치고 `--bump` 없이 | `p` 와 `plugins/p/a.md` |
| `test_extra_bump_stops` (AC6) | `q` 를 고치지 않고 `--bump q=patch` | `q` |
| `test_linked_shared_file_counts` (AC6) | `shared/s.py` 만 고침, `--bump` 없이 | `p` 와 `shared/s.py` |
| `test_files_that_do_not_ship_do_not_count` (AC6) | `plugins/p/tests/` · `README.md` · `shared/t.py` 만 고치고 `--bump p=patch` | `p` 가 남음으로 나온다 |
| `test_section_missing_empty_or_not_mine` (AC7) | CHANGELOG 를 안 고침 · `Unreleased` 가 비었음 · main 에 남은 `Unreleased` 그대로 | 셋 다 `p` |

- [ ] **Step 3: main 에 남은 `Unreleased` 를 내보내는 두 길을 더한다** (AC6)

```python
    def test_leftover_unreleased_is_released_by_another_pr(self):
        r = self.repo; r.on_main({CL_Q: with_unreleased(Q_LOG, "### Fixed\n- 버튼")})
        r.ready(1, "feature/a", "p", "### Fixed\n- 내 수리")           # 브랜치 · --sync · 올리기 · PR
        got = r.run("1", "--bump", "p=patch", "--bump", "q=minor")
        self.assertEqual(got.returncode, 0, got.stderr)
        self.assertEqual((r.hub_version("p"), r.hub_version("q")), ("1.0.2", "2.4.0"))
        self.assertEqual(headings(r.hub_read(CL_Q))[0], "2.4.0")

    def test_leftover_not_given_is_named_and_does_not_stop(self):
        r = self.repo; r.on_main({CL_Q: with_unreleased(Q_LOG, "### Fixed\n- 버튼")})
        r.ready(1, "feature/a", "p", "### Fixed\n- 내 수리")
        got = r.run("1", "--bump", "p=patch")
        self.assertEqual(got.returncode, 0, got.stderr)
        self.assertRegex(got.stdout + got.stderr, r"\bq\b")
        self.assertEqual((r.hub_version("q"), headings(r.hub_read(CL_Q))[0]), ("2.3.4", "Unreleased"))
```

- [ ] **Step 4: 통과를 본다** — `test_merge.py` · `test_sync.py` · `test_changelog.py` 를 `python3 tools/suite/run_unittest_dir.py tools/release <파일>` 셋으로 동시에 돌린다. 모두 rc 0.

- [ ] **Step 5: 커밋** — `feat(release): 판을 적고 바로 머지하는 명령`

---

### Task 5: 실패했을 때와 끼어들었을 때

**받는 AC:** AC8 · AC9 · AC10

**Files:**
- Modify: `tools/release/merge_pr.py` · `tools/release/release_fixture.py`
- Test: `tools/release/test_merge_failures.py`

**Interfaces:**
- Consumes: 과제 4 의 `Plan` 과 흐름
- Produces: `Repo.ssh(mode)` — `reject`(받지 않음) · `landed`(받고 나서 실패로 끝남) · `blind`(받지 않고 그 뒤 읽기도 실패) · `other`(다른 커밋을 그 브랜치에 둔 뒤 실패). `Repo.gh(...)` 의 `mergeable`(차례로 내는 값 목록) · `merge="ok|refuse|says_ok_but_open"` · `before_merge`(합치기 직전에 main 에 넣을 파일)

**올리기가 실패한 뒤** — `git ls-remote origin refs/heads/<브랜치>` 로 원격 끝을 읽는다(PR 의 `headRefOid` 는 늦게 바뀔 수 있다).

| 원격 끝 | 하는 일 | 종료 코드 |
|---|---|---|
| 앞 커밋 | 방금 만든 커밋만 되돌린다 | 1 |
| 새 커밋 | 이어서 머지한다 | 머지의 것 |
| 다른 커밋 · 그 브랜치가 없음 | 되돌리지 않고 두 커밋을 알린다 | 1 |
| 읽지 못함 | 되돌리지 않고 두 커밋(앞 · 새)을 알린다 | 3 |

**머지 기다리기:** `gh_json(["pr", "view", <PR>, "--json", "headRefOid,mergeable,state"])` 를 2초마다 20번까지 읽어, `headRefOid` 가 새 커밋이고 `mergeable` 이 `UNKNOWN` 이 아니게 되면 머지한다. 끝까지 `UNKNOWN` 이어도 머지를 부르고 GitHub 의 답을 따른다. `pr-merge` 가 0 이 아니어도 PR 을 한 번 더 읽어 `MERGED` 면 이어 간다. 0 인데 `MERGED` 가 아니면 같은 간격으로 다시 읽고, 끝내 아니면 읽은 상태를 알리며 1 이다. PR 을 읽지 못하면 3 이다.

**뒤 확인:** `git fetch origin` 뒤 머지 커밋의 첫 부모를 `Plan.main` 과 견준다. 다르면 끼어든 사실, 올린 플러그인마다 첫 부모의 판과 이 PR 의 판, 「main 에서 전체 테스트를 돌린다」 를 알린다. 머지 커밋을 읽지 못하면 머지는 됐고 끼어든 PR 이 있는지는 확인하지 못했다고 이유와 함께 알린다. 둘 다 0 이다.

- [ ] **Step 1: 하나씩 쓰고 실패를 본 뒤 통과시킨다**

| 테스트 | 준비 | 단언 |
|---|---|---|
| `test_failing_version_test_takes_the_commit_back` (AC8) | main 의 `p` CHANGELOG 에 건너뛴 판이 이미 있음(1.0.1 아래가 0.8.0) | rc 1 · 로컬 끝 == 부르기 전 · 원격 끝 그대로 · 실패한 테스트의 ✗ 줄이 나온다 |
| `test_rejected_push_takes_the_commit_back` (AC8) | `ssh("reject")` | rc 1 · 로컬 · 원격 끝 그대로 |
| `test_push_that_landed_goes_on` (AC8) | `ssh("landed")` | rc 0 · 원격 main 의 판 1.0.2 |
| `test_unreadable_remote_keeps_everything` (AC8) | `ssh("blind")` | rc 3 · 로컬 끝은 새 커밋 · 출력에 앞 · 새 커밋이 모두 있다 |
| `test_someone_else_pushed` (AC8) | `ssh("other")` | rc 1 · 로컬 끝은 새 커밋 · 출력에 새 커밋과 원격의 커밋 |
| `test_refused_merge_then_again` (AC9) | `gh(merge="refuse")` 로 한 번, `merge="ok"` 로 다시 | 첫째 rc 1 · gh 의 이유와 PR 에 남은 커밋이 나온다. 둘째 rc 0 · 판이 1.0.2 · 절이 `1.0.2` 하나 더 |
| `test_refused_then_main_moved` (AC9) | 거절된 뒤 main 이 1.0.2 를 냄 → `--sync` → 올리기 → 다시 | rc 0 · 판 1.0.3 · 두 절의 항목이 모두 있다 |
| `test_waits_while_github_is_counting` | `mergeable=["UNKNOWN", "MERGEABLE"]` | rc 0 |
| `test_not_merged_is_not_success` (AC10) | `merge="says_ok_but_open"` | rc 1 · 출력에 `OPEN` |
| `test_someone_slipped_in` (AC10) | `before_merge` 가 `q` 를 2.3.5 로 냄, 이 PR 은 `p` | rc 0 · 출력에 끼어들었다는 알림 · `p` 의 두 판 `1.0.1` 과 `1.0.2` |
| `test_ctrl_c_before_push` | `Popen` 으로 띄우고 로컬 끝이 바뀌면 `SIGINT` | rc 가 0 이 아니다 · 로컬 · 원격 끝이 부르기 전과 같다 |

`test_ctrl_c_before_push` 를 위해, 커밋을 만든 뒤 올리기를 부르기 전까지는 `KeyboardInterrupt` 를 포함한 어느 예외에서도 그 커밋을 되돌리고 다시 던진다. 도는 판 테스트 프로세스도 끝낸다. 올리기를 부른 뒤에는 위 표를 따른다.

`says_ok_but_open` 케이스가 40초를 기다리지 않게, 머지 뒤 다시 읽기는 5번까지로 한다.

- [ ] **Step 2: 통과를 본다** — `tools/release` 의 테스트 파일 다섯을 `python3 tools/suite/run_unittest_dir.py tools/release <파일>` 다섯으로 동시에 돌린다. 모두 rc 0 이고, `TMPDIR` 로 준 빈 폴더에 남은 것이 없다.

- [ ] **Step 3: 커밋** — `feat(release): 머지 실패를 되돌리거나 이어 간다`

---

### Task 6: 글(`CLAUDE.md` 밖)

**받는 AC:** AC13(`CLAUDE.md` 를 뺀 넷)

**Files:**
- Modify: `docs/git-workflow/commit-conventions.md`(「SemVer Mapping」 의 끝 문장)
- Modify: `docs/git-workflow/pr-process.md`(「Merge Strategy」 절 끝)
- Modify: `plugins/spec-distill/references/conductor-dispatch.md`(10번 항목 끝)
- Modify: `plugins/spec-distill/references/conductor-state-branch.md`(「맞출 때」 4번 · 「기본 브랜치에 올리기」 문단)
- Modify: `plugins/spec-distill/CHANGELOG.md`(맨 위에 `## [Unreleased]`)

**Interfaces:**
- Consumes: 과제 3 – 5 의 명령 꼴과 종료 코드

지휘 문서 둘은 다른 레포에도 실린다 — 기본 브랜치 이름이나 `tools/release` 를 적지 않는다(`test_repo_literals.sh` 가 잡는다).

- [ ] **Step 1: 글을 고친다**

`commit-conventions.md` — 앞부분은 `test_governance_no_capability_caps.sh` 가 글자로 보므로 그대로 둔다.

> 이 레포는 자동 릴리스 도구를 쓰지 않는다 — 판은 [CLAUDE.md](../../CLAUDE.md) 의 판 올림 규칙대로 머지 명령(`tools/release/merge_pr.py`)이 main 의 판에서 한 칸 올려 적는다. 브랜치에서는 판을 고치지 않는다. 위 표는 올릴 자리(`--bump`)를 정할 때 본다.

`pr-process.md` — 「Merge Strategy」 의 표 뒤에 `### 설치본이 바뀌는 PR` 을 둔다.

> 플러그인의 설치본이 바뀌는 PR 은 로드맵 PR 도 아래 순서로 머지한다. 설치본이 바뀌지 않는 PR(문서 · 로드맵)은 이 명령이 필요 없다.
>
> 1. 브랜치에서는 `plugins/<X>/CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
> 2. PR 브랜치에서 `python3 tools/release/merge_pr.py --sync` 를 돌린다. main 을 합치고 CHANGELOG 와 판 줄을 맞춘다. 커밋이 생겼으면 올린다(push). 거절되면 덮어쓰지 않고 멈춘다.
> 3. 올린 그 커밋으로 전체 테스트를 돌린다.
> 4. `python3 tools/release/merge_pr.py <PR> --bump <X>=<major|minor|patch>` 로 머지한다. 바뀐 플러그인마다 `--bump` 를 하나씩 준다.
>
> | 멈춘 이유 | 할 일 |
> |---|---|
> | main 이 앞서 있다 | 2 부터 다시 한다. 전체 테스트도 다시 돌린다 |
> | `--sync` 가 충돌한 파일을 댄다 | `git merge origin/main` 으로 손으로 풀어 커밋한 뒤 2 부터 |
> | `--bump` 가 모자라거나 남는다 | 알린 플러그인과 파일을 보고 `--bump` 를 고친다 |
> | 머지가 거절됐다 | 판을 적은 커밋은 PR 에 남아 있다. 이유를 풀고 4 를 다시 부른다. main 이 바뀌었으면 2 부터 |
> | 원격 끝을 읽지 못했거나 다른 커밋이다 | 알린 두 커밋을 견줘 어느 쪽이 맞는지 정한 뒤 다시 부른다 |
> | 머지됐지만 다른 PR 이 끼어들었다 | main 에서 전체 테스트를 돌린다 |
>
> GitHub 버튼으로 머지하면 `Unreleased` 가 main 에 남고, 새 판이 나갈 때까지 설치한 사람에게 닿지 않는다. 다음에 이 명령으로 머지하는 PR 이 그 플러그인을 알린다. 그때 `--bump` 로 함께 준다.

`conductor-dispatch.md` 10번 끝에 한 문장:

> 레포가 판을 머지 때 고르면 목표 판 번호를 적어 주지 않고, `conductor_status.py show` 의 `판 번호` 줄도 목표 판으로 쓰지 않는다.

`conductor-state-branch.md` 의 두 자리에 각각 바로 뒤에:

> 레포가 판을 머지 때 고르면 이 줄로 판을 정하지 않는다.

`plugins/spec-distill/CHANGELOG.md` 의 `## [13.8.0]` 앞에:

```
## [Unreleased]

### Changed
- **판 번호 안내** — 레포가 판을 머지 때 고르면 리더가 계획에 목표 판 번호를 적어 주지 않고, 상태 도구의 `판 번호` 줄로 판을 정하지 않는다. 그 밖의 레포는 전과 같다.
```

- [ ] **Step 2: 이 글을 읽는 테스트를 동시에 돌린다** — 묶음 하나에 6개까지. 모두 rc 0.
  - `bash` : `plugins/spec-distill/tests/` 의 `test_conductor_dispatch_reference.sh` · `test_conducting_loop.sh` · `test_parallel_recommend_docs.sh` · `test_epic_conductor_skill.sh` · `test_repo_literals.sh` · `test_stage_words.sh`
  - `bash` : `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` · `shared/tests/` 의 `test_changelog_integrity.sh` · `test_invocation_surface.sh` · `test_window_phrases.sh` · `test_model_tier_sites.sh` · `test_conducting_lock_targets.sh`
  - `python3 tools/suite/run_unittest_dir.py plugins/spec-distill/tests <파일>` : `test_conductor_state_branch_docs.py` · `test_walk_docs.py` · `test_model_routing_docs.py` · `test_team_docs.py`

  고친 두 reference 를 지키는 평가 케이스는 없다(`plugins/spec-distill/tests/evals` 에 그 경로가 없다). 이 사실을 PR 본문에 적는다.

- [ ] **Step 3: 브랜치에서 판을 올리라는 산 글을 찾는다**

```bash
git grep -nE '판을 (한 번 )?(손으로 )?올|판 올림|목표 판|판 번호.? 줄' -- '*.md' ':!docs/superpowers' ':!docs/archive' ':!docs/removed-tests.md' ':!plugins/*/CHANGELOG.md'
```

남아도 되는 것: `CLAUDE.md`(과제 7) · `CLAUDE.md` 의 규칙을 가리키기만 하는 줄 · 이 과제가 고친 자리 · E7 에 넘긴 `conducting-step-5.md` 의 한 문장. 그 밖에 나오면 고치지 말고 결과 파일에 적어 리더에게 알린다 — 설계의 글 표에 없는 파일이다.

- [ ] **Step 4: 커밋** — `docs(release): 판을 머지 때 고르는 순서를 적는다`

---

### Task 7: `CLAUDE.md` 한 줄 — PR #515 가 머지된 뒤에만

**받는 AC:** AC13(`CLAUDE.md`) · AC12 의 준비(머지는 리더와 사용자가 한다)

**Files:**
- Modify: `CLAUDE.md`(「- 판 올림:」 줄)
- Modify: `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`(`BUMP_C` 단언 셋 뒤)

- [ ] **Step 1: #515 를 본다** — `gh pr view 515 --json state,mergedAt`. `MERGED` 가 아니면 **여기서 멈춘다**. 과제 0 – 6 이 끝났고 #515 만 남았다고 결과 파일에 적고 리더에게 알린다. PR 을 둘로 나눌지는 리더가 사용자에게 묻는다.

- [ ] **Step 2: 단언 둘을 더하고 실패를 본다** — 이 낱말이 사라지면 모델이 다시 브랜치에서 판을 올려 두 PR 의 판이 겹친다.

```bash
assert_contains "$BUMP_C" '`## [Unreleased]` 에만 적는다' "CLAUDE.md 판 올림 규칙: 브랜치는 Unreleased 에만"
assert_contains "$BUMP_C" 'tools/release/merge_pr.py' "CLAUDE.md 판 올림 규칙: 머지 명령을 가리킨다"
```

- [ ] **Step 3: 줄을 바꾼다**

> - 판 올림: `version` 을 적은 플러그인 X 는 설치본이 바뀌는 PR 마다 한 번 판을 올린다 — `plugins/<X>/` 아래 파일(`plugins/<X>/tests/` · `CHANGELOG.md` · `README.md` 제외)이나 X 가 심볼릭 링크로 싣는 `shared/` 파일을 바꾸는 PR 이다. 설치본은 판 문자열로 갱신을 알아챈다. 브랜치에서는 `plugin.json` 의 판을 고치지 않고 `CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다. 전체 테스트 앞에서 `python3 tools/release/merge_pr.py --sync` 를 돌리고, 머지는 로드맵 PR 도 `python3 tools/release/merge_pr.py <PR> --bump <X>=<major|minor|patch>` 로 한다. 순서와 멈췄을 때 할 일은 [`docs/git-workflow/pr-process.md`](docs/git-workflow/pr-process.md) 에 있다.

- [ ] **Step 4: 통과를 본다** — 셋을 동시에: `bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh` · `bash shared/tests/test_charter_citations.sh` · `bash shared/tests/test_cost_disclosure.sh`. 모두 rc 0.

- [ ] **Step 5: 커밋** — `docs(claude): 판은 머지 명령이 적는다`

- [ ] **Step 6: 이 브랜치에서 `--sync`** — `python3 tools/release/merge_pr.py --sync`. rc 0 이고, `git diff origin/main -- 'plugins/*/.claude-plugin/plugin.json'` 이 비었고, spec-distill CHANGELOG 의 맨 위 절이 `Unreleased` 다. 전체 스위트를 보낸 글의 잠금 줄로 한 번 돌린다.

---

## 마지막 전체 리뷰와 PR 앞

고른 실행 방식의 마지막 전체 리뷰에 아래를 싣는다. 과제 7 에서 멈췄으면 리더의 답을 받은 뒤에 한다.

1. 설계문서 `## Acceptance Criteria` 의 AC1 – AC13 전부. 리뷰는 AC 마다 한 줄 `AC1: 구현됨 — 근거` 꼴로 보고한다. 판정은 구현됨 · 미룸 · 빠짐 가운데 하나다. 보고는 git 이 추적하지 않는 파일(보낸 글의 결과 폴더)에 적는다. AC12 는 머지 뒤에만 확인되므로 `미룸` 이고 받는 곳은 리더다.
2. 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는가 — `gh_repo.py` 의 `pr_view` · `pr-merge` 를 썼고 gh 를 따로 부르지 않는가, 「설치본이 바뀌었는가」 가 `test_version_bump_merge.sh` 와 같은 뜻인가.
3. `## Review Focus` 의 다섯.

그 뒤 차례로:

- 미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다.
- `python3 <spec-distill 설치본>/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-24-version-at-merge-design.md <보고 파일>` 을 돌려 경고를 리더에게 돌려보낸다.
- PR 본문에 「테스트할 자리」 표, 평가 케이스가 없다는 한 줄, 지운 테스트가 없다는 한 줄, 머지 명령 줄의 안(`--bump spec-distill=patch` — 글만 바뀐다)을 싣는다.
