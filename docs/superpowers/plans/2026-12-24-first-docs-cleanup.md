# 첫 문서와 레포 규칙 정비 — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** README 와 규칙 문서의 틀린 말을 제자리에서 고치고, 이 문서들과 그 테스트가 뜻이 사라진 원칙 번호에 기대지 않게 한다.

**Architecture:** 있는 문장을 글자 그대로 바꾼다. 바꿀 글은 이 계획의 「지금 · 고친뒤」 블록에 모두 있다. #539 은 문서와 `.gitignore` 만 고친다. 테스트 고침과 단언 지우기는 둘째 PR 의 몫이다.

**Tech Stack:** Markdown, bash 3.2, Python 3.9 표준 라이브러리, `shared/tests/assert.sh`

**Spec:** `docs/superpowers/specs/2026-12-24-first-docs-cleanup-design.md` · 처분표 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/first-docs-result.md`

## 이 계획의 범위

이 계획은 PR #539 에서 끝났다. #539 에서 한 것은 Task 1–3, Task 4 의 `docs/testing.md` · `shared/README.md` 몫, Task 5, Task 9 다.

남은 일은 둘째 PR `feature/stale-first-docs-tests` 의 몫이다: Task 4 의 `docs/plugin-authoring.md` 몫과 Task 6 · 7 · 8. #527 과 #536 이 머지된 뒤 그때의 `origin/main` 으로 계획을 따로 새로 쓴다. 아래 그 과제의 글은 그때의 재료이고, 그대로 실행하지 않는다.

새 계획이 챙길 것:

- #536 은 `test_governance_no_capability_caps.sh` 가 `docs/superpowers/roadmaps/HANDBOOK.md` 도 읽게 한다. 이 경로를 `# guards:` 선언과 `--emit-scanned` 출력에 함께 넣고, HANDBOOK 만 바뀐 커밋에서도 차등 테스트가 이 테스트를 고르는지 본다.
- Task 8 도 #536 이 고치는 이 테스트를 건드린다. 지울 단언의 글자가 바뀌므로 「지금」 블록과 승인 표를 그때의 파일로 다시 쓴다.
- `edits.py … apply "Task 4"` 를 다시 돌리지 않는다. 과제 단위로만 넣기 때문에 `docs/testing.md` 에 같은 문장을 한 번 더 넣고 멈춘다.
- 처분표에서 일부만 끝난 행(02-RC8)은 「어디서」 칸 전체를 `PR #539 · PR #<번호>` 로 바꾼다.
- README 의 quality-gates 설명이 `marketplace.json` 의 문구와 같은지 본다. #527 이 그 문구를 바꾼다(설계 `## 미룸`).

## Global Constraints

- PR #525 가 `origin/main` 에 들어온 뒤에만 시작한다.
- 규칙의 뜻은 설계 「설계」 절에 적힌 것만 바꾼다. `tools:` 로 쓰기 권한을 막는다는 설명은 남긴다.
- project-init 을 말하는 줄은 고치지 않는다(E3). `shared/tests/assert.sh` 는 E5, `shared/tests/test_writer_trust_notice.sh` 와 그것이 무는 README 두 줄은 E9 몫이다.
- `plugin.json` 의 판과 `CHANGELOG.md` 를 고치지 않는다. 설치본이 바뀌지 않는다.
- 새 테스트 파일과 새 검사를 만들지 않는다(D8).
- 단언 지우기는 사용자가 표를 승인하기 전에 커밋하지 않는다.
- 고칠 자리는 줄 번호가 아니라 「지금」 블록의 글자로 찾는다. 꼭 한 번 나오지 않으면 고치지 말고 멈춰 보고한다.
- 테스트를 고치기 전에 `docs/testing.md`, 플러그인 파일을 고치기 전에 `docs/plugin-authoring.md` 를 읽는다.
- 커밋은 pathspec 으로 하고 설명은 한국어로 쓴다. 끝에 `Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>` 한 줄만 둔다.
- `git stash` · 다른 worktree 의 git · HEAD 를 뒤로 옮기기 · 공유 임시 폴더의 글롭 삭제를 하지 않는다.
- 명령은 레포 맨 위에서 돈다. `$W` 는 레포 밖의 자기 임시 폴더 절대경로이고 `TMPDIR` 도 그 폴더로 둔다. 복합 명령은 `$W` 의 스크립트 파일로 돌린다.
- 과제마다 적힌 테스트만 돌린다. 서로 기대지 않으므로 한 번에 나란히 돌린다. 전체 스위트는 머지 전에 리더가 한 번 돌린다. 꼭 돌려야 하면 이 줄로만 돌린다: `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/suite-lock --owner <이름> --wait 1800 -- bash -c '<스위트 명령>'`

## Review Focus

설계가 함축하지만 AC 가 직접 재지 않는 경우다. 줄마다 확인하는 걸음이 과제에 있다.

- #525 가 머지 전에 글을 더 바꿔 고칠 문장이 없거나 둘이 된 경우 — 엉뚱한 자리를 고치지 않고 멈춘다(Task 1 Step 3).
- #527 이 먼저 머지돼 `marketplace.json` 의 quality-gates 문구가 바뀐 경우 — README 는 그때의 문구를 쓴다(Task 2 Step 2).
- `.gitignore` 를 좁혀 숨어 있던 파일이 드러나는 경우 — 새로 보이는 파일이 없다(Task 5 Step 2).
- 지키는 문서 하나만 바뀐 PR — 차등 테스트가 `test_governance_no_capability_caps.sh` 를 고른다(Task 6 Step 6, 둘째 PR).
- 면제 목록을 지운 뒤 `CLAUDE.md` 가 없는 경로를 인용한 경우 — 전처럼 실패한다(Task 8 Step 3, 둘째 PR).

## 파일

| 파일 | 과제 | 맡는 것 |
|---|---|---|
| `README.md` | 2 | AC1 |
| `docs/git-workflow/commit-conventions.md` · `pr-process.md` · `branch-strategy.md` | 3 | AC2 · AC3 · AC4 |
| `docs/plugin-authoring.md` · `docs/testing.md` · `shared/README.md` | 4 | AC5 · AC6 |
| `.gitignore` | 5 | AC5 · AC7 |
| `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` | 6 · 8 | AC8 · AC9 |
| `docs/removed-tests.md` | 7 · 8 | AC9 |
| `shared/tests/test_charter_citations.sh` | 8 | AC9 |
| `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/first-docs-result.md` | 9 | AC10 |

`docs/plugin-authoring.md` 와 과제 6 · 7 · 8 의 파일은 #539 에서 고치지 않았다(맨 위 「이 계획의 범위」).

## 설계에 없던 결정

- README 의 「재시작하면」 은 `settings.json` 을 고친 때로 좁힌다. 등록 명령을 쓴 때까지 재시작하라고 할 근거가 없다.
- README 의 quality-gates · spec-distill 설명은 이 계획의 글이 아니라 구현할 때의 `marketplace.json` 이 기준이다. #527 이 그 문구를 바꾼다. 이 PR 이 #527 보다 먼저 머지되면 README 한 줄이 옛 문구로 남으므로, Task 9 에서 리더에게 알린다.
- 커밋 규칙의 나쁜 예는 고친 꼴과 같은 내용이 되도록 새로 짠다.
- 지우는 「옛 문구」 단언 다섯 가운데 둘(「지출 전 명시적 …」 · 「이름 붙인 예외」)은 `shared/tests/test_cost_disclosure.sh` 가 `CLAUDE.md` 에서도 지킨다. 승인 표와 기록에 그렇게 나눠 적는다. 설계는 다섯 모두 「다시 넣을 일이 없다」 로만 적었다.
- `test_governance_no_capability_caps.sh` 가 플러그인에서 읽는 경로는 함수 셋으로 뽑아 단언과 `--emit-scanned` 가 함께 쓴다. `test_cost_disclosure.sh` 와 같은 꼴이다.

---

### Task 1: 가벼운 다시 확인과 main 합치기

**Files:** 고치는 파일 없음(합치기 커밋만)

**Interfaces:**
- Produces: `$W/edits.py` — `python3 $W/edits.py <계획> check` 는 블록마다 `<과제> <파일> <찾은 수>` 를 내고 1 이 아닌 것이 있으면 rc 1. `python3 $W/edits.py <계획> apply "Task 2"` 는 그 과제의 블록을 넣는다. 뒤 과제가 모두 쓴다.

- [ ] **Step 1: #525 가 들어왔는지 본다**

```bash
git fetch origin
gh pr view 525 --json state,mergeCommit -q '.state+" "+(.mergeCommit.oid // "없음")'
git merge-base --is-ancestor <위에서 나온 커밋> origin/main && echo 들어왔다
```

Expected: `MERGED <커밋>` 과 `들어왔다`. 아니면 여기서 멈추고 보고한다.

- [ ] **Step 2: main 을 합친다**

Run: `git merge --no-edit origin/main`
Expected: 충돌 없음. 이 브랜치는 설계 · 계획 · 처분표만 더했다. 충돌이 나면 멈추고 보고한다.

- [ ] **Step 3: 고칠 자리가 그대로인지 본다**

아래를 `$W/edits.py` 로 저장하고 `python3 $W/edits.py docs/superpowers/plans/2026-12-24-first-docs-cleanup.md check` 를 돌린다.

```python
import pathlib, re, sys

plan, mode = sys.argv[1], sys.argv[2]
only = sys.argv[3] if len(sys.argv) > 3 else None
task = path = old = None
buf, kind, bad = [], None, 0
for line in pathlib.Path(plan).read_text(encoding="utf-8").split("\n"):
    if kind:
        if line != "~~~~":
            buf.append(line)
            continue
        text, kind_was, kind = "\n".join(buf), kind, None
        if kind_was == "지금":
            old = text
            continue
        f = pathlib.Path(path)
        body = f.read_text(encoding="utf-8")
        n = body.count(old)
        if mode == "check":
            print(task, path, n)
            bad += n != 1
        elif task == only:
            if n != 1:
                sys.exit("%s: 꼭 한 번 나와야 하는데 %d번 — %s" % (path, n, old[:60]))
            # 고친뒤가 비면 줄째 지운다
            f.write_bytes((body.replace(old, text) if text else body.replace(old + "\n", "")).encode("utf-8"))
            print("고침", path)
    elif line in ("~~~~지금", "~~~~고친뒤"):
        buf, kind = [], line[4:]
    elif re.match(r"### Task \d+", line):
        task = re.match(r"### (Task \d+)", line).group(1)
    elif re.fullmatch(r"\*\*`[^`]+`\*\*", line):
        path = line[3:-3]
sys.exit(bool(bad))
```

Expected: 모든 줄의 수가 1 이고 rc 0. 1 이 아닌 줄이 있으면 그 파일의 지금 글을 읽고, 같은 문장이 말만 바뀌었으면 무엇이 달라졌는지 보고하고 멈춘다.

- [ ] **Step 4: 설계가 근거로 든 사실이 그대로인지 본다**

| 볼 것 | 명령 | 기대 |
|---|---|---|
| 없는 폴더 | `ls -d external_plugins .github .claude/agents docs/handoff` | 넷 다 없음 |
| commands 폴더 | `git ls-files 'plugins/*/commands/*'` | 빈 출력 |
| test-selection 의 소비자 | `git ls-files -s plugins \| grep '^120000' \| grep run-test-selection.sh` | spec-distill · quality-gates 두 줄 |
| 사실 문장 | `grep -c '승인을 막는 지적으로 낸다 — 기계 게이트는 아니다' plugins/spec-distill/README.md` | 1 |
| 머지 명령의 새 절 요구 | `grep -n '새 절이 정확히 하나' tools/release/merge_pr.py` | 한 줄 이상. 판이 1.0.0 보다 낮으면 건너뛰는 갈래가 없다 |
| 같은 파일을 고치는 열린 PR | `gh pr list --state open --json number,files -q '.[]\|select([.files[].path]\|any(.=="README.md" or .==".gitignore" or .=="docs/plugin-authoring.md" or .=="docs/testing.md" or .=="shared/README.md"))\|.number'` | 빈 출력 |

다른 값이 나오면 멈추고 보고한다. 결과를 과제 보고에 한 줄씩 적는다. 커밋은 Step 2 의 합치기뿐이다.

---

### Task 2: README

**Files:**
- Modify: `README.md`
- Test: `shared/tests/test_invocation_surface.sh`

**Interfaces:**
- Consumes: Task 1 의 `$W/edits.py`

- [ ] **Step 1: 고친다** — `python3 $W/edits.py docs/superpowers/plans/2026-12-24-first-docs-cleanup.md apply "Task 2"`

**`README.md`**

~~~~지금
        "repo": "Jeongho-K/devbrew"
~~~~

~~~~고친뒤
        "repo": "jeonghok/devbrew"
~~~~

~~~~지금
/plugin → Discover → Add marketplace → Jeongho-K/devbrew
~~~~

~~~~고친뒤
/plugin marketplace add jeonghok/devbrew
~~~~

~~~~지금
등록 후 Claude Code를 재시작하면 DevBrew의 모든 플러그인을 `/plugin`에서 확인하고 설치할 수 있습니다.
~~~~

~~~~고친뒤
`settings.json` 을 고쳤으면 Claude Code를 재시작합니다. 등록하면 `/plugin` 의 Discover 탭에서 DevBrew 플러그인을 골라 설치할 수 있습니다.
~~~~

~~~~지금
| [quality-gates](plugins/quality-gates/) | Quality verification pipeline — one pipeline, one verdict (review + differential test) | development |
~~~~

~~~~고친뒤
| [quality-gates](plugins/quality-gates/) | Checks a change before you ship it: one /quality-gates:quality-pipeline run reviews the diff from several independent angles, runs the tests whose behavior changed, can walk the running app with your approval, and gives one verdict. When the branch has an open PR, it posts that verdict with a plain-language summary as one new comment. | development |
| [spec-distill](plugins/spec-distill/) | Turns a rough request into a ready-to-plan design: a short context-building round (with web research and a devil's-advocate check) writes a brief for brainstorming, and each design doc gets an independent reviewer that cannot edit it. | development |
~~~~

~~~~지금
스킬·커맨드가 Bash로 부르는
~~~~

~~~~고친뒤
스킬이 Bash로 부르는
~~~~

~~~~지금
개발·검증은 uv로 재현합니다. 개발 환경의 Python 은 `pyproject.toml`의 `requires-python`입니다.
~~~~

~~~~고친뒤
전체 테스트는 레포 맨 위에서 `bash tools/suite/run-all.sh` 로 돌립니다.

파이썬 테스트 모듈 하나만 돌릴 때는 uv로 재현합니다. 개발 환경의 Python 은 `pyproject.toml`의 `requires-python`입니다.
~~~~

~~~~지금
uv가 없으면 기존 `python3 -m unittest`로 degrade합니다 — uv는 출하 요구사항이 아닙니다.
~~~~

~~~~고친뒤
uv가 없으면 `python3 -m unittest`로 돌립니다. 전체 테스트에서 uv가 필요한 확인은 건너뜁니다 — uv는 출하 요구사항이 아닙니다.
~~~~

~~~~지금
- **`/external_plugins`** — 서드파티 플러그인
~~~~

~~~~고친뒤
- **`/shared`** — 플러그인이 함께 쓰는 파일의 정본과 여러 플러그인에 걸친 테스트
- **`/tools`** — 전체 테스트 · 머지 · 평가에 쓰는 개발 도구
- **`/docs`** — 개발 규칙과 설계 · 계획 기록
~~~~

- [ ] **Step 2: 사실과 견준다(AC1)** — 아래를 `$W/ac1.py` 로 저장해 `python3 $W/ac1.py` 로 돌린다.

```python
import json, pathlib, re

read = lambda p: pathlib.Path(p).read_text(encoding="utf-8")
readme = read("README.md")
rows = dict(re.findall(r"^\| \[([\w-]+)\]\(plugins/[\w-]+/\) \| (.+) \| development \|$", readme, re.M))
for p in json.loads(read(".claude-plugin/marketplace.json"))["plugins"]:
    print(p["name"], "없음" if p["name"] not in rows else "같음" if rows[p["name"]] == p["description"] else "다름")
for d in re.findall(r"^- \*\*`/([^`]+)`\*\*", readme, re.M):
    print(d, pathlib.Path(d).is_dir())
cmd = re.search(r"^test_command: (.+)$", read(".devbrew.md"), re.M).group(1)
print("명령", cmd in readme, "옛 주소", "Jeongho-K" in readme)
```

Expected: `quality-gates 같음` · `project-init 다름`(E3 몫) · `spec-distill 같음` · 네 폴더 모두 `True` · `명령 True 옛 주소 False`. quality-gates 나 spec-distill 이 「다름」 이면 README 의 그 칸을 `marketplace.json` 의 문구로 바꾸고 다시 돌린다.

- [ ] **Step 3: 테스트** — `bash shared/tests/test_invocation_surface.sh` · Expected: `Fail: 0`

- [ ] **Step 4: 커밋** — `git commit -m "docs(readme): 설치 주소 · 플러그인 표 · 폴더 설명을 지금 사실로 고친다" -- README.md`

---

### Task 3: 커밋 · PR · 브랜치 규칙

**Files:**
- Modify: `docs/git-workflow/commit-conventions.md` · `docs/git-workflow/pr-process.md` · `docs/git-workflow/branch-strategy.md`
- Test: `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` · `plugins/project-init/tests/test_branch_strategy_rebase_clause.sh` · `plugins/project-init/tests/test_post_tool_use.py` · `shared/tests/test_invocation_surface.sh`

**Interfaces:**
- Consumes: Task 1 의 `$W/edits.py`

- [ ] **Step 1: 고친다** — `python3 $W/edits.py docs/superpowers/plans/2026-12-24-first-docs-cleanup.md apply "Task 3"`

**`docs/git-workflow/commit-conventions.md`**

~~~~지금
- **Subject line**: 명령형 동사 ("add" — "added" 아님), **최대 50자**, 마침표 없음. `git log --oneline`, GitHub PR list, 80-col terminal이 50자에서 truncate (Tim Pope 50/72 rule)
~~~~

~~~~고친뒤
- **Subject line**: 설명은 한국어로 짧게 쓰고 마침표를 찍지 않는다. `type` 과 `scope` 는 영어다
~~~~

~~~~지금
| `feat` | 새 기능 | `feat(auth): add OAuth2 login` |
| `fix` | 버그 수정 | `fix(api): handle null response` |
| `docs` | 문서만 변경 | `docs(readme): add setup guide` |
| `style` | 포매팅, 로직 변경 없음 | `style: fix trailing whitespace` |
| `refactor` | 코드 재구성, 동작 변경 없음 | `refactor(db): extract query builder` |
| `perf` | 성능 개선 | `perf(search): add query caching` |
| `test` | 테스트 추가/수정 | `test(auth): add login edge cases` |
| `build` | 빌드 시스템·의존성 | `build: upgrade webpack to v6` |
| `ci` | CI 설정 | `ci: add deploy stage` |
| `chore` | 유지보수, 프로덕션 코드 변경 없음 | `chore: update .gitignore` |
| `revert` | 이전 commit 되돌림 | `revert: feat(auth): add OAuth2 login` |
~~~~

~~~~고친뒤
| `feat` | 새 기능 | `feat(spec-distill): 끝나지 않은 진행 파일을 찾는다` |
| `fix` | 버그 수정 | `fix(qg): 빈 diff 에서 나는 오류를 고친다` |
| `docs` | 문서만 변경 | `docs(readme): 설치 방법을 적는다` |
| `style` | 포매팅, 로직 변경 없음 | `style: 줄 끝 공백을 지운다` |
| `refactor` | 코드 재구성, 동작 변경 없음 | `refactor(qg): 범위 계산을 한 함수로 모은다` |
| `perf` | 성능 개선 | `perf(shared): 설정 파일을 한 번만 읽는다` |
| `test` | 테스트 추가/수정 | `test(qg): 빈 diff 를 넣은 경우를 더한다` |
| `build` | 빌드 시스템·의존성 | `build: 개발용 파이썬 판을 올린다` |
| `ci` | CI 설정 | `ci: 테스트 단계를 더한다` |
| `chore` | 유지보수, 프로덕션 코드 변경 없음 | `chore: .gitignore 를 정리한다` |
| `revert` | 이전 commit 되돌림 | `revert: feat(spec-distill): 끝나지 않은 진행 파일을 찾는다` |
~~~~

~~~~지금
**Feature 영역 기준 scope** — 사용자가 보는 product surface(feature 영역) 단위로 scope 부여. 예: `feat(login): ...`, `fix(checkout): ...`, `feat(onboarding): ...`, `docs(dashboard): ...`. module/directory 이름과 반드시 1:1로 일치할 필요는 없음 — 같은 feature가 여러 디렉토리에 걸쳐 있어도 하나의 scope로 묶는다. 단일 feature가 명확히 식별되지 않는 cross-cutting 변경은 scope 생략 가능 (`chore: ...`).
~~~~

~~~~고친뒤
바꾸는 것의 이름을 쓴다.

- 플러그인: 플러그인 이름. 예: `feat(spec-distill): ...` · `fix(quality-gates): ...`(줄여서 `qg` 도 쓴다)
- 문서: 문서 종류. 예: `docs(spec): ...` · `docs(plan): ...` · `docs(roadmap): ...`
- 함께 쓰는 코드와 도구: 폴더 이름. 예: `refactor(shared): ...` · `feat(tools): ...`

둘에 걸치면 쉼표로 잇는다(`fix(spec-distill,qg): ...`). 하나로 좁혀지지 않으면 생략할 수 있다(`chore: ...`).
~~~~

~~~~지금
feat(api)!: change response format for /users

BREAKING CHANGE: response now returns array instead of object
~~~~

~~~~고친뒤
feat(qg)!: 결과 파일의 형식을 바꾼다

BREAKING CHANGE: 결과 파일이 객체 하나가 아니라 목록이다
~~~~

~~~~지금
(https://www.conventionalcommits.org/en/v1.0.0/) §1은 commit type을
~~~~

~~~~고친뒤
(https://www.conventionalcommits.org/en/v1.0.0/)은 commit type을
~~~~

~~~~지금
fix(api): handle null response on /users endpoint
~~~~

~~~~고친뒤
fix(qg): 빈 diff 에서 나는 오류를 고친다
~~~~

~~~~지금
| `feat(login): add password reset flow` | type 명확, feature scope, 설명적 |
| `fix(checkout): prevent duplicate items on rapid click` | 시나리오 설명 |
| `refactor(dashboard): extract chart rendering to module` | 무엇이 바뀌었는지 구체적 |
~~~~

~~~~고친뒤
| `feat(spec-distill): 끝나지 않은 진행 파일을 찾는다` | type 명확, 플러그인 scope, 설명적 |
| `fix(qg): 같은 지적이 두 번 나오면 한 번만 센다` | 시나리오 설명 |
| `refactor(shared): 설정 읽기를 별도 모듈로 옮긴다` | 무엇이 바뀌었는지 구체적 |
~~~~

~~~~지금
| `update code` | type 없음, 모호 | `refactor(profile): simplify form validation` |
| `fix stuff` | scope 없음, 모호 | `fix(signup): validate email format` |
| `FEAT: Add login` | type 대문자 | `feat(login): add password reset` |
| `feat(login): Added reset.` | 과거형, 마침표 | `feat(login): add password reset` |
~~~~

~~~~고친뒤
| `범위 계산 정리` | type · scope 없음, 모호 | `refactor(qg): 범위 계산을 한 함수로 모은다` |
| `fix: 오류 수정` | scope 없음, 무슨 오류인지 없음 | `fix(qg): 빈 diff 에서 나는 오류를 고친다` |
| `FEAT(tools): 압축 시험 도구를 더한다` | type 대문자 | `feat(tools): 압축 시험 도구를 더한다` |
| `docs(readme): 설치 방법을 적는다.` | 마침표 | `docs(readme): 설치 방법을 적는다` |
~~~~

**`docs/git-workflow/pr-process.md`**

~~~~지금
- [ ] [엣지 케이스 테스트]
```
~~~~

~~~~고친뒤
- [ ] [엣지 케이스 테스트]
```

테스트를 더하거나 고치거나 지웠으면 [`docs/testing.md`](../testing.md) 가 요구하는 표와 줄을 본문에 싣는다.
~~~~

~~~~지금
gh pr create --title "<type>: <description>" --body
~~~~

~~~~고친뒤
gh pr create --title "<type>(<scope>): <설명>" --body
~~~~

~~~~지금
- Conventional Commits prefix 사용: `feat:`, `fix:`, `refactor:` 등
- 명령형 동사: "add" — "added" 아님
~~~~

~~~~고친뒤
- `<type>(<scope>): <설명>` 꼴이다. `type` 과 `scope` 는 [커밋 규칙](commit-conventions.md)을 따른다
- 제목의 설명과 본문은 한국어로 쓴다
~~~~

~~~~지금
Default: **merge commit**

| Strategy | When to use |
|----------|------------|
| **Squash merge** | 브랜치에 WIP/지저분한 commit 다수, base에 깨끗한 단일 commit 원할 때 |
| **Merge commit** | 모든 commit이 깔끔하고 의미 있을 때, 전체 history 보존 원할 때 |
| **Rebase** | linear history 원할 때, 모든 commit이 잘 형성되어 있을 때 |
~~~~

~~~~고친뒤
**merge commit** 으로 합친다.
~~~~

~~~~지금
- **Require status checks to pass before merging** — CI 통과 강제 (예: `lint`, `test`, `build`)
- **Require linear history** (선택) — merge commit 금지 → squash 또는 rebase merge만 허용
~~~~

~~~~고친뒤
~~~~

**`docs/git-workflow/branch-strategy.md`**

~~~~지금
- rebase 와 force-push 금지는 다른 브랜치와 같다
~~~~

~~~~고친뒤
- rebase 와 force-push 를 하지 않는다
~~~~

~~~~지금
- `main`에 있고 변경하려 할 때 — STOP, 브랜치 먼저 생성
~~~~

~~~~고친뒤
- `main`에 있고 변경하려 할 때 — STOP, 브랜치를 먼저 만들거나 worktree 를 만든다(위 `Working in a worktree`)
~~~~

- [ ] **Step 2: 남은 영어 규칙이 없는지 본다(AC2 · AC3)**

Run: `grep -nE '명령형|50자|Squash|linear history|status checks|§1|login|checkout' docs/git-workflow/commit-conventions.md docs/git-workflow/pr-process.md`
Expected: 빈 출력(rc 1). `### 설치본이 바뀌는 PR` 절은 `git diff` 에 나오지 않는다.

Run(AC4): `git diff --numstat docs/git-workflow/branch-strategy.md; grep -c '`git rebase`는 절대 안 됨' docs/git-workflow/branch-strategy.md`
Expected: `2 2`(바뀐 줄은 둘뿐) · `1`(rebase 금지 문장은 그대로)

- [ ] **Step 3: 테스트** — Files 의 네 테스트를 나란히 돌린다. Expected: 셸 셋은 `Fail: 0`, 파이썬은 `OK`

- [ ] **Step 4: 커밋** — `git commit -m "docs(git-workflow): 커밋 · PR · 브랜치 규칙을 실제 쓰는 꼴에 맞춘다" -- docs/git-workflow`

---

### Task 4: 저술 가이드 · 테스트 기준 · shared 안내

> `docs/plugin-authoring.md` 몫은 #539 에서 하지 않았다 — 맨 위 「이 계획의 범위」.

**Files:**
- Modify: `docs/plugin-authoring.md` · `docs/testing.md` · `shared/README.md`
- Test: `plugins/quality-gates/tests/{test_governance_no_capability_caps,test_law2_prose,test_publish_surface_removed}.sh` · `plugins/spec-distill/tests/test_review_hook_removed.py` · `shared/tests/{test_charter_citations,test_copy_of_contract,test_cost_disclosure,test_invocation_surface,test_model_tier_sites,test_switch_tables}.sh`

**Interfaces:**
- Consumes: Task 1 의 `$W/edits.py`

- [ ] **Step 1: 고친다** — `python3 $W/edits.py docs/superpowers/plans/2026-12-24-first-docs-cleanup.md apply "Task 4"`

**`docs/plugin-authoring.md`**

~~~~지금
# 필수 — "Principles Instantiated" 섹션 포함
~~~~

~~~~고친뒤
# 필수 — "Principles Instantiated" 섹션 포함. 지키는 규칙과 지키는 장치를 말로 적는다
~~~~

~~~~지금
# version ≥ v1.0.0이면 필수
~~~~

~~~~고친뒤
# version ≥ v1.0.0이면 필수. 그보다 낮은 판도 판을 올려 머지할 때는 새 절이 있어야 한다(머지 명령이 없으면 멈춘다)
~~~~

~~~~지금
어느 값이든 하니스가 티어를 정하는 것이라 P8(Determinism Economy) 위반이다.
~~~~

~~~~고친뒤
어느 값이든 하니스가 사용자 대신 등급을 정하는 것이다.
~~~~

~~~~지금
dispatch 자리(spec-review · reviewing-brief · intent-sync)가
~~~~

~~~~고친뒤
dispatch 자리(spec-review · reviewing-brief)가
~~~~

~~~~지금
다른 전제 각도(codex)는 OS-level read-only 샌드박스 + 별도 프로세스로 Laws 1–2를 embody.
~~~~

~~~~고친뒤
다른 전제 각도(codex)는 OS-level read-only 샌드박스 + 별도 프로세스로 나눈다. 그래서 결과를 쓴 쪽이 자기 결과를 판정하지 못한다.
~~~~

~~~~지금
틀린 정보가 된다. 보안 경계와 사람이 승인하는 자리는 이 원칙의 대상이 아니다.
~~~~

~~~~고친뒤
틀린 정보가 된다. 보안 경계와 사람이 승인하는 자리는 이 원칙의 대상이 아니다. 이 원칙은 확인하지 않은 조건에 새 장치를 더하지 말라는 것이다. 있는 검사에서 재현된 구멍과 잘못된 거절은 고친다.
~~~~

**`docs/testing.md`**

~~~~지금
글자 확인 말고 글을 지키는 장치와, 장치마다 맡는 글이다.
~~~~

~~~~고친뒤
글자 확인 말고 글을 지키는 장치와, 장치마다 맡는 글이다. 「스위트」 는 전체 테스트이고, 명령은 `.devbrew.md` 의 `test_command`(`bash tools/suite/run-all.sh`)다.
~~~~

~~~~지금
- agent 의 `tools:` allowlist(Law 2)
~~~~

~~~~고친뒤
- agent 의 `tools:` allowlist
~~~~

**`shared/README.md`**

~~~~지금
도달할 수 없지만, **설치 시점**에 링크가 실제 내용으로 역참조된다.
~~~~

~~~~고친뒤
도달할 수 없지만, git 으로 받은 마켓플레이스에서는 **설치 시점**에 링크가 실제 내용으로 역참조된다(로컬 폴더로 등록한 마켓플레이스는 파일을 그 자리에서 바로 읽는다).
~~~~

~~~~지금
두 락 모두 `/quality-gates:quality-pipeline` 의 차등 테스트가 고를 때만 돈다 (실행 지점을 새로 만들지 않는다 — 설계 C16).
~~~~

~~~~고친뒤
두 락 모두 전체 테스트에서 돈다. `/quality-gates:quality-pipeline` 의 차등 테스트가 고르면 거기서도 돈다.
~~~~

~~~~지금
러너 공통 조각 · P21 프롬프트 프리앰블 |
~~~~

~~~~고친뒤
러너 공통 조각 · 프롬프트 프리앰블 |
~~~~

~~~~지금
qg 차등 테스트 실행 공유본(스크립트 넷 · 소비자 규칙은 그 폴더 README)
~~~~

~~~~고친뒤
qg 차등 테스트 실행 공유본(spec-distill · quality-gates 에 심볼릭 링크 · 소비자 규칙은 그 폴더 README)
~~~~

~~~~지금
탐지·재비판 agent 둘, 앵커·라우팅·상태 스크립트 넷, 절차 reference 하나 (호스트가 프로필로 특화)
~~~~

~~~~고친뒤
탐지·재비판 agent, 앵커·라우팅·상태 스크립트, 절차 reference (호스트가 프로필로 특화)
~~~~

- [ ] **Step 2: 번호가 남지 않았는지 본다(AC5)**

Run: `grep -nE '\bLaws? [0-9]|\bP[0-9]+\b|\bC16\b' docs/plugin-authoring.md docs/testing.md shared/README.md`
Expected: `docs/plugin-authoring.md` 의 project-init 본보기 한 줄(「Law 3를 embody」)만 나온다.

Run(AC6): `grep -c '^- 모든 실패에 대비하지 않는다.*재현된 구멍과 잘못된 거절은 고친다' docs/plugin-authoring.md; grep -c 'v1.0.0이면 필수. 그보다 낮은 판도' docs/plugin-authoring.md; grep -c '`test-selection/`.*spec-distill · quality-gates 에 심볼릭 링크' shared/README.md; grep -c '두 락 모두 전체 테스트에서 돈다' shared/README.md`
Expected: 넷 다 `1`

- [ ] **Step 3: 테스트** — Files 의 열 테스트를 나란히 돌린다(가장 긴 것이 1분 남짓). Expected: 모두 rc 0

- [ ] **Step 4: 커밋** — `git commit -m "docs: 저술 가이드 · 테스트 기준 · shared 안내에서 원칙 번호와 틀린 수를 걷는다" -- docs/plugin-authoring.md docs/testing.md shared/README.md`

---

### Task 5: .gitignore

**Files:**
- Modify: `.gitignore`

**Interfaces:**
- Consumes: Task 1 의 `$W/edits.py`

- [ ] **Step 1: 고치기 전 동작을 적는다** — 아래를 `$W/ignore.sh` 로 저장해 돌린다. `check-ignore` 는 파일이 없어도 답한다.

```bash
#!/bin/bash
for p in plugins/spec-distill/lib/a.py plugins/quality-gates/tests/lib/a.sh plugins/spec-distill/reference/a.md docs/reference/a.md \
         lib/a.py reference/a.md .claude/quality-gates/a.md plugins/spec-distill/.claude/a.md; do
  git check-ignore -q --no-index "$p" && echo "무시 $p" || echo "보임 $p"
done
echo "추적 안 된 파일: $(git ls-files -o --exclude-standard | wc -l | tr -d ' ')"
```

Expected(고치기 전): `plugins/spec-distill/lib/a.py` · 두 `reference/` 가 「무시」 다.

- [ ] **Step 2: 고치고 다시 본다(AC7)** — `python3 $W/edits.py docs/superpowers/plans/2026-12-24-first-docs-cleanup.md apply "Task 5"` 뒤 `bash $W/ignore.sh`

**`.gitignore`**

~~~~지금
.eggs/
lib/
lib64/
# Negate: tests/lib/ holds plugin test helpers (Python boilerplate rule above is for build artifacts).
!plugins/quality-gates/tests/lib/
!plugins/quality-gates/tests/lib/**
~~~~

~~~~고친뒤
.eggs/
/lib/
lib64/
~~~~

~~~~지금
# Negate: /.claude/agents/ holds *source* agent definitions (read-only auditors whose
# tool allowlist is what makes Law 2 physical), not runtime state. The rule above targets
# plugin state dirs (.claude/<plugin>/…) at any depth — including plugins/**/.claude/.
!/.claude/
/.claude/*
!/.claude/agents/
reference/
~~~~

~~~~고친뒤
/reference/
~~~~

Expected: 앞의 넷은 「보임」, 뒤의 넷은 「무시」. 추적 안 된 파일의 수가 Step 1 과 같다. 다르면 새로 보이는 파일을 보고하고 멈춘다.

- [ ] **Step 3: 커밋** — `git commit -m "fix: 플러그인 안의 lib · reference 폴더를 git 이 무시하지 않게 한다" -- .gitignore`

---

### Task 6: 규칙 문서 테스트가 번호에 기대지 않게 하기

> #539 에서 하지 않았다. 이 글대로 실행하지 않는다 — 맨 위 「이 계획의 범위」.

**Files:**
- Modify: `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`
- Test: 같은 파일 · `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`

**Interfaces:**
- Consumes: Task 1 의 `$W/edits.py`
- Produces: `cite_files` · `entry_links` · `py_copies`(셸 함수, 경로를 한 줄에 하나씩) · `--emit-scanned` 갈래. Task 8 이 같은 파일을 고친다.

- [ ] **Step 1: 지금 번호에 기대는 것을 본다** — 아래를 `$W/ac8.sh` 로 저장해 돌린다. 바뀐 폴더만 복사한 사본에서 돈다.

```bash
#!/bin/bash
# AC8: 번호를 말로 바꾼 사본은 통과하고, 사실 문장을 지운 사본은 실패해야 한다.
set -u
export PYTHONDONTWRITEBYTECODE=1
C="$(mktemp -d "$W/ac8.XXXXXX")"
cp -R CLAUDE.md docs plugins shared "$C/"
T=plugins/quality-gates/tests/test_governance_no_capability_caps.sh
R="$C/plugins/spec-distill/README.md"
try() { bash "$C/$T" > "$C/out" 2>&1; echo "$1: rc $? — $(grep '✗' "$C/out" | head -3)"; }
try "그대로"
sed -i '' 's/\*\*Law 1 (Clarity Before Code)\*\*/**명세가 먼저다**/' "$R"; try "번호를 말로"
sed -i '' 's/승인을 막는 지적으로 낸다 — 기계 게이트는 아니다/승인을 막는 지적으로 낸다/' "$R"; try "사실 문장 지움"
rm -rf "$C"
```

Run: `W=$W bash $W/ac8.sh`
Expected: `그대로: rc 0` · `번호를 말로: rc 1` · `사실 문장 지움: rc 1`. 둘째 줄이 고칠 것이다.

- [ ] **Step 2: 고친다** — `python3 $W/edits.py docs/superpowers/plans/2026-12-24-first-docs-cleanup.md apply "Task 6"`

**`plugins/quality-gates/tests/test_governance_no_capability_caps.sh`**

~~~~지금
#!/usr/bin/env bash
# 규약 정렬:
~~~~

~~~~고친뒤
#!/usr/bin/env bash
# guards: CLAUDE.md docs/plugin-authoring.md docs/git-workflow/commit-conventions.md shared/README.md plugins/**
# 규약 정렬:
~~~~

~~~~지금
AUTHORING="docs/plugin-authoring.md"

~~~~

~~~~고친뒤
AUTHORING="docs/plugin-authoring.md"
CC="docs/git-workflow/commit-conventions.md"

# plugins/ 에서 읽는 경로 — 아래 단언과 --emit-scanned 가 같은 함수를 쓴다.
cite_files()  { find plugins -name '*.md' -not -path '*/tests/*' -not -name 'CHANGELOG.md' 2>/dev/null; }
entry_links() { find plugins/*/scripts -name entry_preflight.py -type l; }
py_copies()   { grep -rl --exclude-dir=tests 'copy-of: shared/python/devbrew-python.sh' plugins; }

if [ "${1:-}" = "--emit-scanned" ]; then
  printf '%s\n' "$CLAUDE_MD" "$AUTHORING" "$CC" shared/README.md
  cite_files; entry_links; py_copies
  exit 0
fi

~~~~

~~~~지금
while IFS= read -r f; do [[ -n "$f" ]] && CITE_FILES+=("$f"); done < <(
  find plugins -name '*.md' -not -path '*/tests/*' -not -name 'CHANGELOG.md' 2>/dev/null)
~~~~

~~~~고친뒤
while IFS= read -r f; do [[ -n "$f" ]] && CITE_FILES+=("$f"); done < <(cite_files)
~~~~

~~~~지금
assert_contains "$(grep -F '**Law 1 (Clarity Before Code)**' plugins/spec-distill/README.md)" "$FACT" "spec-distill README Law 1 이 같은 사실"
~~~~

~~~~고친뒤
assert_contains "$(cat plugins/spec-distill/README.md)" "$FACT" "spec-distill README 가 같은 사실을 말한다"
~~~~

~~~~지금
CC="docs/git-workflow/commit-conventions.md"
assert_not_contains
~~~~

~~~~고친뒤
assert_not_contains
~~~~

~~~~지금
n_entry="$(find plugins/*/scripts -name entry_preflight.py -type l | grep -c .)"
~~~~

~~~~고친뒤
n_entry="$(entry_links | grep -c .)"
~~~~

~~~~지금
assert_eq "$(grep -rl --exclude-dir=tests 'copy-of: shared/python/devbrew-python.sh' plugins | grep -c .)" "3"
~~~~

~~~~고친뒤
assert_eq "$(py_copies | grep -c .)" "3"
~~~~

- [ ] **Step 3: 다시 본다(AC8)** — `W=$W bash $W/ac8.sh`
Expected: `그대로: rc 0` · `번호를 말로: rc 0` · `사실 문장 지움: rc 1`(실패 줄이 「spec-distill README 가 같은 사실을 말한다」 하나)

- [ ] **Step 4: 테스트** — Files 의 두 테스트를 나란히 돌린다. Expected: 둘 다 `Fail: 0`. 선언 검사의 출력에 이 파일의 글롭 다섯이 저마다 「실제 n건을 덮는다」 로 나온다.

- [ ] **Step 5: 커밋** — `git commit -m "test(qg): 규칙 문서 테스트가 원칙 번호에 기대지 않고 지키는 문서를 선언한다" -- plugins/quality-gates/tests/test_governance_no_capability_caps.sh`

- [ ] **Step 6: 문서 하나만 바뀌어도 고르는지 본다** — 아래를 `$W/scope.sh` 로 저장해 돌린다. 클론에서만 커밋한다.

```bash
#!/bin/bash
set -eu
git clone -q --no-local . "$W/scope"
cd "$W/scope"
echo >> docs/git-workflow/commit-conventions.md
git -c user.name=x -c user.email=x@example.invalid commit -qam probe
bash plugins/quality-gates/scripts/compute-test-scope-candidates.sh --topic HEAD^ HEAD
cd / && rm -rf "$W/scope"
```

Run: `W=$W bash $W/scope.sh`
Expected: `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` 가 나온다(`shared/tests/test_invocation_surface.sh` 도 함께 나온다).

---

### Task 7: 지운 테스트 기록 고치기

> #539 에서 하지 않았다. 이 글대로 실행하지 않는다 — 맨 위 「이 계획의 범위」.

**Files:**
- Modify: `docs/removed-tests.md`

**Interfaces:**
- Consumes: Task 1 의 `$W/edits.py`

- [ ] **Step 1: 두 PR 이 들어왔는지 본다** — `gh pr view 524 --json state -q .state` · `gh pr view 527 --json state -q .state`
Expected: 둘 다 `MERGED`. 하나라도 아니면 Task 7 · 8 을 건너뛰고 「파일」 절 아래의 나누는 길로 간다. 들어왔으면 `git fetch origin && git merge --no-edit origin/main` 뒤 `edits.py … check` 를 다시 돌린다. Task 7 · 8 의 수가 모두 1 이어야 한다.

- [ ] **Step 2: 고친다** — `python3 $W/edits.py docs/superpowers/plans/2026-12-24-first-docs-cleanup.md apply "Task 7"`

**`docs/removed-tests.md`**

~~~~지금
여기서 먼저 찾는다.

~~~~

~~~~고친뒤
여기서 먼저 찾는다.

「지금 지키는 것」 은 그 줄을 적은 때의 사실이다. 거기 적힌 테스트가 뒤에 지워졌으면 그 이름으로 이 파일을 다시 찾는다. 줄은 날짜가 아니라 합쳐진 차례로 쌓인다.

~~~~

~~~~지금
같은 파일의 `언제나 지휘자를 부르는 명령 줄` 부재 확인
~~~~

~~~~고친뒤
같은 파일의 `언제나 리더를 부르는 명령 줄` 부재 확인
~~~~

~~~~지금
「없을 때 칸이 지휘자 흐름의 멈춤을 말한다」
~~~~

~~~~고친뒤
「없을 때 칸이 리더 흐름의 멈춤을 말한다」
~~~~

- [ ] **Step 3: 빠진 기록 한 줄을 파일 끝에 더한다**

```
- 2026-12-10 · plugins/spec-distill/tests/test_framing_raw_source.sh `pre_write_stop_action` · `pre_write_stop_resume` · 지키던 것: 쓰기 전 겹침 물음에서 「멈춘다」 를 고르면 받은 글을 기록 파일에 쓰지 않고 멈추고, 고친 글을 다시 주면 한 글자도 바꾸지 않고 이어 간다 · 판정: 지우기(다른 방법으로 같은 위험을 막는다 — 그 물음이 사라졌다) · 지금 지키는 것: `plugins/spec-distill/tests/test_intent_sync_wrap.sh` 의 「기록: 물결표 펜스는 받은 글의 가장 긴 물결표 줄보다 길게(걸음 2)」 단언 · PR #475
```

- [ ] **Step 4: 인용이 지금 글자와 같은지 본다(AC9)**

Run: `grep -c '언제나 리더를 부르는 명령 줄' plugins/spec-distill/tests/test_finish_pr_merge.sh; grep -c '없을 때 칸이 리더 흐름의 멈춤을 말한다' plugins/spec-distill/tests/test_superpowers_presence.sh; grep -c '물결표 펜스는 받은 글의 가장 긴 물결표 줄보다 길게(걸음 2)' plugins/spec-distill/tests/test_intent_sync_wrap.sh`
Expected: 셋 다 1 이상

- [ ] **Step 5: 커밋** — `git commit -m "docs(removed-tests): 읽는 법과 빠진 기록 한 줄을 적는다" -- docs/removed-tests.md`

---

### Task 8: 단언 지우기 — 사용자 승인 뒤에 커밋

> #539 에서 하지 않았다. 이 글대로 실행하지 않는다 — 맨 위 「이 계획의 범위」.

**Files:**
- Modify: `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` · `shared/tests/test_charter_citations.sh` · `docs/removed-tests.md`

**Interfaces:**
- Consumes: Task 6 이 고친 `test_governance_no_capability_caps.sh`, Task 1 의 `$W/edits.py`

- [ ] **Step 1: 지울 것을 다른 곳이 쓰지 않는지 본다**

Run: `git grep -n 'UNTRACKED_CITED\|mk_desc\|건너뛸 이름 목록' -- plugins shared tools`
Expected: `shared/tests/test_charter_citations.sh` 만 나온다. 열린 PR 가운데 두 테스트를 고치는 것이 있으면 멈추고 보고한다.

- [ ] **Step 2: 고친다(커밋하지 않는다)** — `python3 $W/edits.py docs/superpowers/plans/2026-12-24-first-docs-cleanup.md apply "Task 8"`

**`plugins/quality-gates/tests/test_governance_no_capability_caps.sh`**

~~~~지금
# 범위 밖 (기록이므로 무변경): CHANGELOG · docs/handoff/** · docs/superpowers/**
~~~~

~~~~고친뒤
# 범위 밖 (기록이므로 무변경): CHANGELOG · docs/superpowers/**
~~~~

~~~~지금
# 지출 승인 게이트를 요구하던 옛 구절이 CLAUDE.md 에 돌아오지 않는다.
for gone in '지출 전 명시적 `AskUserQuestion` 승인 게이트를 invoke해야 함' '이름 붙인 예외' 'worst-case 가 high 인 `variable`'; do
  assert_not_contains "$(cat "$CLAUDE_MD")" "$gone" "CLAUDE.md 에 「${gone}」 없음"
done

~~~~

~~~~고친뒤
~~~~

~~~~지금
assert_not_contains "$(cat "$CLAUDE_MD")" 'skill을 먼저 로드' "CLAUDE.md 강제 구 없음"
~~~~

~~~~고친뒤
~~~~

~~~~지금
assert_not_contains "$(cat "$CLAUDE_MD")" '모든 훅에 kill switch' "옛 kill switch 글머리가 없다"

~~~~

~~~~고친뒤
~~~~

**`shared/tests/test_charter_citations.sh`**

~~~~지금
#     추적 파일이 아닌 경로는 이름 목록(UNTRACKED_CITED)에 있는 것만 건너뛰고, 건너뛴 집합이 그 목록과 같아야 한다.
~~~~

~~~~고친뒤
#     추적 파일이 아닌 경로를 인용하면 실패한다.
~~~~

~~~~지금
# 추적 파일이 아닌 채로 인용해도 되는 자리 — 이름으로 못 박는다(끝의 `/` 를 뗀 꼴). 런타임에 생기는 폴더라
# 추적 파일로는 실재를 댈 수 없는 것만 올린다. 실제로 건너뛴 경로 집합이 이 목록과 정확히 같아야 한다 —
# 목록에 없는 경로는 「그 경로가 리포에 없다」 로, 목록에만 남은 이름은 「낡았다」 로 실패한다.
# git 의 무시 판정은 쓰지 않는다 — 무시 규칙은 환경마다 다르고, 폴더째 무시는 그 아래 오타를 덮는다.
UNTRACKED_CITED = ()
untracked_seen = {}
~~~~

~~~~고친뒤
# 추적 파일이 아닌 경로를 git 의 무시 판정으로 봐주지 않는다 — 무시 규칙은 환경마다 다르고, 폴더째 무시는 그 아래 오타를 덮는다.
~~~~

~~~~지금
        if path not in tracked_set and path not in tracked_dirs:
            if path in UNTRACKED_CITED:
                untracked_seen[path] = untracked_seen.get(path, 0) + 1
                continue
            checked.append((doc, tok))
            out("NO", f"{doc}: `{tok}` — 그 경로가 리포에 없다")
        else:
            checked.append((doc, tok))
~~~~

~~~~고친뒤
        checked.append((doc, tok))
        if path not in tracked_set and path not in tracked_dirs:
            out("NO", f"{doc}: `{tok}` — 그 경로가 리포에 없다")
~~~~

~~~~지금
# 건너뛴 집합 = 이름 목록(집합 등호). 목록 밖의 없는 경로는 위에서 이미 실패했다 — 여기서는 목록에만 남은 이름을 잡는다.
stale = sorted(set(UNTRACKED_CITED) - set(untracked_seen))
for name in stale:
    out("NO", f"건너뛸 이름 목록의 `{name}` 이 낡았다 — 헌장이 더는 인용하지 않거나 이제 추적되는 경로다(목록에서 지운다)")
if len(set(UNTRACKED_CITED)) != len(UNTRACKED_CITED):
    out("NO", "건너뛸 이름 목록에 같은 이름이 두 번 있다")
elif set(untracked_seen) == set(UNTRACKED_CITED):
    out("OK", f"추적 밖 자리로 건너뛴 인용이 이름 목록과 정확히 같다({len(UNTRACKED_CITED)}개)")
names = " · ".join(f"{k} {v}건" for k, v in sorted(untracked_seen.items())) or "-"
out("NOTE", "건너뛴 모양 — " + " · ".join(f"{k} {v}" for k, v in skipped.items())
    + f" · 이름으로 못 박은 추적 밖 자리 {sum(untracked_seen.values())}({names})")
~~~~

~~~~고친뒤
out("NOTE", "건너뛴 모양 — " + " · ".join(f"{k} {v}" for k, v in skipped.items()))
~~~~

~~~~지금
mk_desc = pj_desc = None
try:
    mk = json.loads(read(".claude-plugin/marketplace.json") or "null")
    ents = [e for e in (mk or {}).get("plugins", []) if isinstance(e, dict) and e.get("name") == "quality-gates"]
    if len(ents) == 1:
        mk_desc = ents[0].get("description")
    else:
        out("NO", f"marketplace.json 의 quality-gates 항목이 {len(ents)}개다")
    pj = json.loads
~~~~

~~~~고친뒤
pj_desc = None
try:
    pj = json.loads
~~~~

~~~~지금
    out("NO", f"공개 계약 JSON 을 해석할 수 없다: {e}")
if isinstance(mk_desc, str) and isinstance(pj_desc, str):
~~~~

~~~~고친뒤
    out("NO", f"qg plugin.json 을 해석할 수 없다: {e}")
if isinstance(pj_desc, str):
~~~~

~~~~지금
    out("NO", "qg 설명을 두 JSON 에서 찾지 못했다")
~~~~

~~~~고친뒤
    out("NO", "qg 설명을 plugin.json 에서 찾지 못했다")
~~~~

- [ ] **Step 3: 남는 확인이 여전히 잡는지 본다** — 두 테스트와 `shared/tests/test_cost_disclosure.sh` · `shared/tests/test_plugin_description_parity.sh` · `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` 를 나란히 돌린다. Expected: 모두 `Fail: 0`.

그다음 `git clone -q --no-local . $W/cite` 로 만든 클론에 지금 고친 `test_charter_citations.sh` 를 덮고, 클론의 `CLAUDE.md` 끝에 `` `docs/no-such-file.md` `` 를 적어 돌린다.
Expected: 「그 경로가 리포에 없다」 한 줄로 실패한다. 클론의 `marketplace.json` 에서 quality-gates 항목을 지우고 `test_plugin_description_parity.sh` 를 돌리면 「마켓플레이스에 항목이 없다」 로 실패한다. 끝나면 `$W/cite` 를 지운다.

- [ ] **Step 4: 멈추고 승인을 받는다** — 아래 표와 `git diff` 를 리더가 준 물음 파일 자리에 쓰고(자리가 없으면 과제 보고에 싣고) 답을 기다린다. **답이 오기 전에는 커밋하지 않는다.**

| 테스트(파일과 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `test_governance_no_capability_caps.sh` 「지출 전 명시적 …」 · 「이름 붙인 예외」 없음 | 둘째 줄(다른 테스트가 지킨다) | `CLAUDE.md` 에 지출 승인 게이트의 옛 문구가 돌아오지 않는다 | 봤다 — `shared/tests/test_cost_disclosure.sh` 의 `BANNED` 가 `CLAUDE.md` 도 훑는다 | 아니오 |
| 같은 파일 「worst-case 가 high 인 …」 · 「skill을 먼저 로드」 · 「모든 훅에 kill switch」 없음 | 첫째 줄(지킬 것을 못 댄다) | `CLAUDE.md` 에 규칙을 바꾸기 전의 문구가 돌아오지 않는다. 다시 넣을 일이 없다 | 상대 없음 | 아니오 |
| `test_charter_citations.sh` 빈 면제 목록의 「낡았다」 · 「두 번 있다」 · 「정확히 같다」 | 첫째 줄 | 못 댐 — 목록이 비어 늘 통과한다 | 봤다 — 없는 경로의 인용은 같은 파일의 「그 경로가 리포에 없다」 가 잡는다 | 아니오 |
| 같은 파일 `marketplace.json` 의 quality-gates 항목 수 · 문구 읽기 | 둘째 줄 | 마켓플레이스에 quality-gates 항목이 하나다 | 봤다 — `shared/tests/test_plugin_description_parity.sh` 가 없는 항목 · 겹친 항목 · 다른 문구를 잡는다 | 아니오 |

- [ ] **Step 5: 승인받은 것만 기록하고 커밋한다(AC9)** — `docs/removed-tests.md` 끝에 아래 줄을 더한다. `<날>` 은 커밋하는 날이고 PR 번호는 Task 9 에서 채운다. 승인받지 못한 행이 있으면 그 단언을 되살리고 그 줄을 뺀다.

```
- <날> · plugins/quality-gates/tests/test_governance_no_capability_caps.sh 「CLAUDE.md 에 「지출 전 명시적 …」 없음」 · 「CLAUDE.md 에 「이름 붙인 예외」 없음」 · 지키던 것: CLAUDE.md 에 지출 승인 게이트의 옛 문구가 돌아오지 않는다 · 판정: 둘째 줄(같은 것을 다른 테스트가 지킨다) · 지금 지키는 것: `shared/tests/test_cost_disclosure.sh` · PR #<번호>
- <날> · plugins/quality-gates/tests/test_governance_no_capability_caps.sh 「CLAUDE.md 에 「worst-case 가 high 인 …」 없음」 · 「CLAUDE.md 강제 구 없음」 · 「옛 kill switch 글머리가 없다」 · 지키던 것: CLAUDE.md 에 규칙을 바꾸기 전의 문구가 돌아오지 않는다 · 판정: 첫째 줄(규칙을 바꾸던 때의 확인이고 다시 넣을 일이 없다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <날> · shared/tests/test_charter_citations.sh 빈 면제 목록(`UNTRACKED_CITED`)의 세 단언 · 지키던 것: 못 댐(목록이 비어 늘 통과했다) · 판정: 첫째 줄 · 지금 지키는 것: 없는 경로의 인용은 같은 파일의 「그 경로가 리포에 없다」 · PR #<번호>
- <날> · shared/tests/test_charter_citations.sh marketplace.json 의 quality-gates 항목 수 · 문구 읽기 · 지키던 것: 마켓플레이스에 quality-gates 항목이 하나다 · 판정: 둘째 줄(같은 것을 다른 테스트가 지킨다) · 지금 지키는 것: `shared/tests/test_plugin_description_parity.sh` · PR #<번호>
```

`git commit -m "test: 늘 통과하거나 다른 테스트와 겹치는 단언을 지운다" -- plugins/quality-gates/tests/test_governance_no_capability_caps.sh shared/tests/test_charter_citations.sh docs/removed-tests.md`

---

### Task 9: 마지막 확인 · PR · 처분표

**Files:**
- Modify: `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/first-docs-result.md` · 필요하면 설계문서의 `## 미룸`

- [ ] **Step 1: 설계의 테스트 열둘과 선언 검사를 한 번 더 나란히 돌린다** — 설계 「테스트할 자리」 의 목록 그대로. Expected: 열셋 모두 rc 0

- [ ] **Step 2: 마지막 전체 리뷰** — 고른 실행 방식의 전체 리뷰에 아래를 싣는다.
  - 설계의 `## Acceptance Criteria` AC1–AC10 전문. 리뷰는 AC 마다 `AC1: 구현됨 — 근거` 꼴로 한 줄씩 보고한다(판정은 구현됨 · 미룸 · 빠짐 중 하나). 이 보고를 git 이 추적하지 않는 `$W/ac-report.md` 에 적는다.
  - 설계 `## 있는 것 검토` 가 고른 것을 실제로 썼는지: README 표가 `marketplace.json` 의 문구를 그대로 썼는가, 새 검사를 만들지 않았는가.
  - 문서의 사실을 실제 파일과 견줘 달라는 말. 이 PR 의 대부분은 테스트가 뜻을 재지 않는 글이다.
  - AC10 은 Step 5 전이라 「미룸 — 이 과제의 Step 5」 로 나올 수 있다. Step 5 뒤에 그 줄을 고친다.

- [ ] **Step 3: 미룬 것을 적고 대조한다** — 미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다. 그 뒤 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-24-first-docs-cleanup-design.md $W/ac-report.md` 를 돌리고 경고를 사용자에게 보인다.

- [ ] **Step 4: PR 을 만든다** — 제목 `docs: 첫 문서와 레포 규칙을 지금 사실에 맞춘다`. 본문은 한국어로 쓰고 설계의 「테스트할 자리」 표에서 이 PR 에 든 행을 싣는다. 머지와 이슈 처분은 하지 않는다.

- [ ] **Step 5: 처분표를 채운다(AC10)** — 「어디서」 칸의 `#525 뒤` 를 `PR #539` 로 바꾼다. 구현하다 처리나 자리가 달라진 행은 그 행을 고친다.

Run:

```bash
R=docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/first-docs-result.md
echo "끝난 자리가 없는 행:"
grep -nE '^\| (새|[0-9]+)-' $R | grep -vE '\| (PR #[0-9]+( · PR #[0-9]+)*|닫음|넘김) \|$'
echo "그 가운데 둘째 PR 을 기다리는 꼴이 아닌 행:"
grep -nE '^\| (새|[0-9]+)-' $R | grep -vE '\| (PR #[0-9]+( · PR #[0-9]+)*|닫음|넘김) \|$' | grep -vE ' (#524 · #527|#524 · #527 · #536|#536) 뒤 \|$'
echo "받는 에픽이 없는 넘김 행:"
grep -nE '\| 넘김 \|$' $R | grep -vE '다른 에픽으로 — [^|]*E[0-9]'
```

Expected: 첫 제목 아래에만 둘째 PR 을 기다리는 13 행이 남고, 나머지 두 제목 아래는 비어 있다.

`git commit -m "docs(roadmap): 첫 문서 처분표에 끝난 PR 을 적는다" -- docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/first-docs-result.md` 뒤 push 한다.

- [ ] **Step 6: 리더에게 알린다** — `shared/tests/assert.sh` 머리가 `.gitignore` 의 옛 줄을 말하는 것은 E5 몫이라는 것, #527 이 README 의 quality-gates 설명도 함께 고쳐야 한다는 것.

## 하위 agent 를 띄울 때

보내는 글에 `리더 모델: Opus 5.6` 줄과 Global Constraints 의 스위트 잠금 줄을 그대로 싣는다. superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센, most capable 은 최상으로 읽고 한 칸 위는 표준 → 센 → 최상이다. 띄울 때마다 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1/scripts/model_tier.py tier <top|strong|standard> --leader "Opus 5.6"` 이 낸 모델과 추론 강도를 Agent 호출의 `model` · `effort` 에 싣는다. 읽지 못하면 두 칸을 빼고 그 사유 줄을 보인다. 등급을 옮겼으면 고른 등급과 이유를 한 줄 알린다. 낮췄다는 줄이 나오면 낮춘 값을 쓰고 그 줄을 보인다. 가벼운 등급과 리더보다 높은 모델은 사용자가 말한 일에만 쓴다.
