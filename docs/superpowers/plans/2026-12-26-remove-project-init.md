# project-init 제거 — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** project-init 플러그인을 지우고, 첫 문서 · 공용 검사 · 공용 테스트를 남는 두 플러그인(quality-gates · spec-distill)에 맞춘다.

**Architecture:** 플러그인과 함께 사라질 확인 하나(rebase 금지 원문)를 먼저 옮긴다. 그다음 플러그인 지우기와 그 때문에 깨지는 테스트 고치기를 한 커밋으로 한다. 열린 PR 과 겹치는 두 파일은 그 PR 이 머지된 `main` 을 합친 뒤에 고친다.

**Tech Stack:** Markdown, JSON, bash 3.2, Python 3 표준 라이브러리, `shared/tests/assert.sh`, Claude Code CLI(`claude plugin`)

**Spec:** `docs/superpowers/specs/2026-12-24-remove-project-init-design.md`. 처분표는 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/remove-project-init-result.md` 다. 과제마다 설계의 어느 표를 따르는지 적었다. 파일마다 고칠 것은 그 표가 정하고, 이 계획은 표에 없는 결정만 더한다.

## Global Constraints

- 브랜치는 `feature/remove-project-init` 하나다. push · PR · 머지 · 로드맵 · 이슈는 리더와 사용자의 몫이다. 다른 worktree 의 git 은 조작하지 않고, 남의 브랜치는 읽기만 한다.
- 설계문서와 처분표는 고치지 않는다. 틀린 것을 찾으면 결과 파일에 적는다. 예외는 마지막 리뷰에서 미룬 것을 설계의 `## 미룸` 표에 올리는 일이다(Task 8).
- 지우거나 줄이는 테스트는 설계 「지우거나 줄이는 테스트」 의 13행뿐이다. 표 밖의 것을 지워야 하면 멈추고 리더에게 묻는다.
- `plugin.json` 의 판과 `CHANGELOG.md` 를 고치지 않는다. 남는 두 플러그인에서 바뀌는 파일은 `tests/` 아래뿐이고, 고치는 `shared/` 파일을 심볼릭 링크로 싣는 플러그인도 없다(2026-12-26 확인).
- `docs/git-workflow/branch-strategy.md` · `tools/plain-language/` · `shared/python/devbrew-python.sh` · spec-distill 의 README · references · scripts 는 고치지 않는다.
- `marketplace.json` 에 `forceRemoveDeletedPlugins` 를 적지 않는다(사용자 2026-12-25).
- 새 검사 · 훅 · 설정 · 테스트 파일을 만들지 않는다. 화면 글 지시나 고정 문구를 확인하는 테스트도 더하지 않는다.
- 테스트를 고치거나 지우기 전에 `docs/testing.md`, 플러그인 파일을 고치기 전에 `docs/plugin-authoring.md` 를 읽는다.
- 줄 번호는 `ca0f1c943` 의 것이다. 줄이 밀렸으면 글자로 찾는다.
- 전체 스위트는 돌리지 않는다. 테스트는 한 번에 하나씩, `uptime` 의 1분 부하가 25 아래일 때만 시작한다. python 테스트는 `python3 -m unittest <경로>` 로 돌려 「Ran n tests」 를 확인한다. 스위트를 꼭 돌려야 하면 이 줄로만 돌린다: `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/suite-lock --owner e3-plan --wait 1800 -- bash -c '<스위트 명령>'`
- 임시 폴더는 레포 밖에 둔다(`TMPDIR=/private/tmp/claude-501/s/129754361031/scratchpad/e3-plan`). 레포 안의 `TMPDIR` 에서는 테스트 몇 칸이 거짓으로 실패한다. 망가뜨려 보는 사본도 거기에 만들고, 내가 만든 것만 이름으로 지운다.
- 이 컴퓨터의 `git grep -E` 는 `\b` 를 조용히 0건으로 낸다. 낱말 경계는 `-w` 나 `-P` 로 찾는다. 심볼릭 링크는 `git ls-files -s` 로 센다.
- `git stash` 와 공유 임시 폴더의 glob 삭제를 쓰지 않는다. 커밋은 pathspec 으로 한다. 커밋 글은 한국어이고 `Spec: docs/superpowers/specs/2026-12-24-remove-project-init-design.md` 줄을 두고 그 아래에 세션 지침의 끝줄을 붙인다.

## Review Focus

- 남는 플러그인의 훅 경로에서 따옴표가 빠진 경우 — 예외를 걷었으므로 `test_python_floor.sh` 와 `test_invocation_surface.sh` 가 모두 실패한다(Task 3 Step 8).
- 다른 PR 이 project-init 의 파일을 고친 뒤 `main` 을 합친 경우 — 지운 파일이 되살아나지 않는다(Task 6 Step 1 · Task 7 Step 1).
- project-init 을 설치해 둔 사람이 마켓플레이스를 갱신한 경우 — 오류 없이 꺼진다(Task 5 Step 1).
- 진입 skill 에 `disable-model-invocation: true` 를 넣은 경우 — 허락하는 목록이 없으므로 어느 skill 이든 실패한다(Task 3 Step 8).
- 규칙 문서에서 rebase 금지 문장을 지우거나 뒤집거나 문서를 없앤 경우 — 옮긴 확인이 실패한다(Task 2 Step 3).

## 파일

| 묶음 | 파일 | 과제 | AC |
|---|---|---|---|
| 앞 | `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`(rebase 확인) | 2 | AC5 |
| 앞 | `plugins/project-init/`(32파일 지움) · `.claude-plugin/marketplace.json` · `CLAUDE.md` · `shared/README.md` · `shared/entry/check_invocation_surface.py` · `shared/tests/` 의 여덟(`test_changelog_integrity` · `test_check_deps` · `test_entry_dep_needs` · `test_entry_preflight` · `test_inline_python_isolated` · `test_invocation_surface` · `test_python_floor` · `test_skill_cost_class_place`) · `test_governance_no_capability_caps.sh`(수) · `plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh` | 3 | AC1 · AC3 · AC9 |
| 앞 | `README.md` · `docs/plugin-authoring.md` · `docs/git-workflow/pr-process.md` · `plugins/quality-gates/tests/test_utf8_explicit.py` · `shared/tests/fixtures/{hookprobe,seamprobe}/MEASUREMENT.md` | 4 | AC4 |
| 앞 | 없음(확인만) | 5 | AC2 · AC4 · AC6 |
| 뒤 | `shared/tests/test_switch_tables.sh` — #567 이 머지된 뒤 | 6 | AC3 |
| 뒤 | `docs/removed-tests.md` — #548 과 #568 이 머지된 뒤 | 7 | AC7 |
| 끝 | 없음(확인과 리뷰) | 8 | 전부 |

**뒤 묶음을 기다리는 동안** `test_switch_tables.sh` 는 이 브랜치에서 실패한다(설계 「차례와 기다림」). 앞 묶음의 커밋에서 통과하지 않는 테스트는 이것 하나다. 앞 묶음이 끝났는데 기다리는 PR 이 열려 있으면 리더에게 알리고 멈춘다.

## 설계에 없던 결정

1. **rebase 확인을 먼저 옮긴다.** 지우기와 다른 커밋으로 앞에 둔다. 이 확인이 없는 커밋이 생기지 않는다.
2. **지우기와 상관없는 문서 고침을 따로 커밋한다**(Task 4). 플러그인이 있든 없든 테스트에 걸리지 않는 글이다.
3. **설계의 표에 빠진 글 넷을 함께 고친다.** 모두 수나 대상이 바뀌어 틀리게 되는 글이고, 확인은 줄지 않는다.
   - `test_switch_tables.sh:226 · 258` 실패 글의 「기대 10」 → 「기대 9」.
   - `test_python_floor.sh` 축 C 첫 반복의 `plugin_dir=` 줄 — 건너뛰던 갈래가 없어지면 쓰는 곳이 없어 지운다. 둘째 반복의 같은 줄은 쓰이므로 둔다.
   - `test_python_floor.sh` 의 `CANARY` 위 주석 「위 둘은」 → 「위 확인은」. 빈 출력 확인이 빠져 하나만 남는다.
   - `test_changelog_integrity.sh` 의 「둘 다 실제로 배포된 버전인데」 · 「이쪽은 아무 주석도 없다」 를 하나를 말하는 문장으로 고친다.
4. **PR 번호와 처분표의 끝난 자리(AC7 · AC8)는 PR 을 연 뒤 리더가 채운다.** 기록 줄에는 `PR #<번호>` 로 둔다.

## 지우면 깨지는 테스트 — 2026-12-26 에 다시 센 것

`7a633906a` 의 사본에서 플러그인과 마켓플레이스 항목만 고치고 관련 테스트 열다섯을 돌렸다. 열하나가 깨졌고 설계의 옛 수와 같다. 나머지 테스트는 다시 돌리지 않았다.

- 깨짐: `test_check_deps` · `test_entry_dep_needs` · `test_entry_preflight` · `test_switch_tables` · `test_skill_cost_class_place` · `test_inline_python_isolated` · `test_python_floor` · `test_charter_citations` · `test_invocation_surface` · `test_governance_no_capability_caps` · `test_no_write_matcher_hooks_repo`
- 통과: `test_changelog_integrity` · `test_plugin_description_parity` · `test_utf8_explicit` · `test_guards_coverage_bidirectional`

---

### Task 1: 가벼운 다시 확인 (AC9)

**Files:** 없음(확인만)

- [ ] **Step 1: 기준이 그대로인지 본다**

Run: `git fetch origin && git log --oneline ca0f1c943..origin/main`
Expected: 나온 커밋이 없다. 있으면 `git merge --no-edit origin/main` 을 하고, `git diff --name-only ca0f1c943 origin/main` 과 위 「파일」 표가 겹치는 파일만 설계의 자리를 다시 본다. 설계의 근거가 달라졌으면 멈추고 보고한다.

- [ ] **Step 2: 지울 것을 센다**

Run: `git ls-files plugins/project-init | wc -l; git ls-files -s | awk '$1==120000{print $4}' | while read -r f; do case "$f" in plugins/project-init/*) ;; *) case "$(python3 -c 'import os,sys;print(os.path.relpath(os.path.realpath(sys.argv[1])))' "$f")" in plugins/project-init/*) echo "$f";; esac;; esac; done`
Expected: `32`, 그 아래 아무 줄도 없다(밖에서 이 폴더를 가리키는 링크 0개)

- [ ] **Step 3: 쓰는 곳을 다시 찾는다** — `main` · 열린 PR · 도는 로드맵 · PR 없는 브랜치

```bash
git grep -l -i -P 'project-init|project_init' -- ':!plugins/project-init' ':!docs/superpowers' ':!docs/archive' ':!*CHANGELOG.md' ':!docs/removed-tests.md' | wc -l
gh pr list --state open --limit 50 --json number,headRefName,files --jq '.[] | select(any(.files[].path; startswith("plugins/project-init/"))) | [.number,.headRefName] | @tsv'
git for-each-ref --format='%(refname:short) %(committerdate:short)' refs/heads refs/remotes/origin | while read -r b d; do
  [[ "$d" < 2026-12-15 ]] && continue
  git diff --name-only "origin/main...$b" -- plugins/project-init 2>/dev/null | grep -q . && echo "$b"
done
git diff --name-only ca0f1c943 origin/main -- docs/superpowers/roadmaps | xargs grep -l 'project-init' 2>/dev/null
```

Expected: 첫 줄 `29`. 열린 PR 은 없다. 브랜치는 `feature/remove-project-init` 과 `feature/herdr-required-entry` 뿐이다. 로드맵은 설계가 본 `ca0f1c943` 뒤에 바뀐 파일만 나온다(2026-12-26 에는 없다). 나오면 project-init 을 고치거나 부르는 새 일인지 읽어 본다. 새 것이 있으면 멈추고 리더에게 알린다.

---

### Task 2: rebase 금지 원문의 확인을 옮긴다 (AC5)

**Files:**
- Modify: `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`(2행 선언 · 21행 아래 변수 · 28행 목록 · 「저술 가이드가 공식 …」 주석 앞)

- [ ] **Step 1: 확인을 더한다** — `CC=` 줄 아래에 `BS="docs/git-workflow/branch-strategy.md"` 를 둔다. `# guards:` 줄과 `--emit-scanned` 의 `printf` 목록 두 곳에 이 문서를 함께 적는다(목록에는 `"$BS"`). 단언은 이렇다.

```bash
assert_contains "$(cat "$BS" 2>/dev/null)" '`git rebase`는 절대 안 됨' "branch-strategy: rebase 금지 원문이 있다"
```

- [ ] **Step 2: 통과를 본다**

Run: `bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh; bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`
Expected: 둘 다 rc 0

- [ ] **Step 3: 잡는지 본다** — `$TMPDIR` 의 사본에서 `branch-strategy.md` 를 세 가지로 바꿔 테스트를 저마다 돌린다. (가) 93행에서 `` , `git rebase`는 절대 안 됨 `` 을 지움 (나) 「절대 안 됨」 을 「써도 된다」 로 뒤집음 (다) 파일을 지움.
Expected: 셋 다 「branch-strategy: rebase 금지 원문이 있다」 하나만 실패한다

- [ ] **Step 4: 커밋** — `git commit -m "test(qg): rebase 금지 원문의 확인을 규약 테스트로 옮긴다" -- plugins/quality-gates/tests/test_governance_no_capability_caps.sh`

---

### Task 3: 플러그인을 지우고 공용 검사와 테스트를 맞춘다 (AC1 · AC3 · AC9)

한 커밋이다. 나누면 사이 커밋에서 테스트가 깨진다.

**Files:** 위 「파일」 표의 Task 3 행

- [ ] **Step 1: 지우기 직전에 Task 1 Step 3 을 한 번 더 돌린다.** Expected: 그때와 같다. 새 것이 있으면 멈춘다

- [ ] **Step 2: 플러그인과 마켓플레이스** — `git rm -r plugins/project-init`. `marketplace.json` 에서 project-init 항목을 빼고, `"plugins"` 바로 앞에 이것을 더한다.

```json
  "renames": {
    "project-init": null
  },
```

Run: `bash shared/tests/test_check_deps.sh; bash shared/tests/test_charter_citations.sh`
Expected: 둘 다 실패한다(고칠 것이 있다는 증거)

- [ ] **Step 3: 이름과 수를 적은 글** — `CLAUDE.md:18` 을 지운다. `shared/README.md` 의 `entry/` · `deps/` · `python/` 행에서 「세 플러그인」 을 「두 플러그인」 으로 고친다.

- [ ] **Step 4: `check_invocation_surface.py`** — 설계 「공용 검사」 표의 다섯 행대로 고친다. 글은 이렇게 쓴다.
  - 머리: `devbrew 호출 표면 정합 락 — 기준은 이 파일의 상수다(유래: docs/superpowers/specs/2026-10-09-skill-only-surface-design.md).`
  - 끝의 실패 글: `[invocation-surface] RED %d건 — 축 A~I (기준은 이 파일의 상수).`
  - 축 F: `진입 skill 에 disable-model-invocation: true 를 두지 않는다`. `sorted(dmi)` 를 돌고, 「없으면 실패」 반복은 없앤다.

- [ ] **Step 5: 공용 테스트 여덟** — 설계 「공용 테스트」 의 두 표(수 · 테스트마다 고치는 것)와 「지우거나 줄이는 테스트」 대로 고친다. 설계가 값을 정하지 않은 자리만 적는다.

| 테스트 | 값 |
|---|---|
| `test_entry_preflight.sh` 절 2 | `"$(L spec-distill)" spec-distill s`, 기대 줄은 `plugin=spec-distill skill=s` |
| `test_invocation_surface.sh` `f1` | 기대 글 `disable-model-invocation: true 를 두지 않는다` |
| 같은 파일 `g3` | `plugins/spec-distill/templates/t.md` 에 `` `/spec-review` step `` |
| 같은 파일 `c9` | `plugins/quality-gates/scripts/entry_preflight.py` 를 지움 |
| 같은 파일 299행(실제 H) | `$CL/plugins/spec-distill/commands/x.md` |
| 같은 파일 「설명 없는 실패」 | 조건은 `if d.get("success") is False and not out:`, 글은 `success: false 인데 그것을 설명하는 error · warning 이 없다`. 436행의 기대 글도 같다 |
| 같은 파일 따옴표 예외 단언 셋 | 442–444행의 주석과 단언 둘을 지우고, 447행을 아래 한 줄로 바꾼다 |
| `test_python_floor.sh` 목록(24–38행) | project-init 네 줄을 빼고 `plugins/quality-gates/hooks/session-progress-notice.py` 를 넣는다 |
| 같은 파일 150행 | `DEVBREW_QUALITY_GATES_DISABLE=1` · `DEVBREW_SKIP_HOOKS=quality-gates:session-progress-notice` · `DEVBREW_SKIP_HOOKS=quality-gates:SessionStart` |
| 같은 파일 152 · 614행 | `--event SessionStart --plugin quality-gates --hook session-progress-notice` |
| 같은 파일 599행 | `SessionStart:quality-gates:session-progress-notice:plugins/quality-gates/hooks/session-progress-notice.py` |
| 같은 파일 559 · 594행 | 기대값 `2`. 라벨의 「3건」 둘도 「2건」 으로 고친다(설계 Deferred `73743bb0#r2.1`) |

```bash
assert_grep "$(mb '{"success":false,"strict":true,"target":"t","manifest":'"$MOK"',"contents":['"$MHK_EX"']}')" '^warning h/hooks.json hooks.SessionEnd ' "manifest_bad: 따옴표 없는 훅 경로 경고는 RED"
```

`test_inline_python_isolated.sh` 의 배열 셋은 순서로 짝이 맞는다. 고친 뒤 셋의 길이가 모두 6인지 센다.

- [ ] **Step 6: 플러그인 쪽 테스트 둘** — `test_governance_no_capability_caps.sh:203–207` 은 `case` 에 `2) w=두 ;;` 를 더하고 python 사본의 기대값 · 라벨 · README 글을 둘로 고친다. `test_no_write_matcher_hooks_repo.sh` 는 설계의 그 행대로 고치고 양성 대조 1 · 2 를 지운다. 양성 대조 3 의 이름은 그대로 둔다.

- [ ] **Step 7: 커밋하고 돌린다** — `test_invocation_surface.sh` 의 3부 · 4부는 커밋된 상태를 읽으므로 먼저 커밋한다. 실패하면 고쳐 새 커밋을 더하지 말고 이 커밋에 합친다(`git commit --amend`, 아직 올리지 않았을 때만).

`git commit -m "feat!: project-init 플러그인을 지운다" -- plugins/project-init .claude-plugin/marketplace.json CLAUDE.md shared/README.md shared/entry/check_invocation_surface.py shared/tests plugins/quality-gates/tests/test_governance_no_capability_caps.sh plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh`

Run(하나씩): 위 여덟 테스트, `shared/tests/test_charter_citations.sh`, `shared/tests/test_plugin_description_parity.sh`, `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`, `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`, `plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh`, `claude plugin validate .`
Expected: 모두 rc 0. `test_invocation_surface.sh` 의 출력에 `manifest: quality-gates` 와 `manifest: spec-distill` 줄이 ✓ 로 있고 `SKIPPED manifest` 가 없다

- [ ] **Step 8: 잡는지 본다** — `$TMPDIR` 의 사본에서 하나씩 바꾸고, 바꾼 것을 사본에 커밋한 뒤 돌린다.

| 바꾼 것 | 기대 |
|---|---|
| `plugins/spec-distill/skills/spec-review/SKILL.md` 머리에 `disable-model-invocation: true` | `python3 shared/entry/check_invocation_surface.py` 가 rc 1, `RED F` 한 줄 |
| `plugins/spec-distill/hooks/hooks.json` 의 `\"${CLAUDE_PLUGIN_ROOT}/…\"` 에서 따옴표를 뺌 | `test_python_floor.sh` 와 `test_invocation_surface.sh` 가 저마다 실패 |
| `test_no_write_matcher_hooks_repo.sh` 의 `SAFE_TOOLS` 에서 `"Bash"` 를 `"Bosh"` 로 | 그 테스트가 실패(지운 양성 대조 1 을 본 확인이 맡는다는 증거) |

---

### Task 4: 나머지 문서와 설명 (AC4)

**Files:** 위 「파일」 표의 Task 4 행

- [ ] **Step 1: 첫 문서** — 설계 「첫 문서」 표대로 `README.md` 의 두 자리와 `docs/plugin-authoring.md` 의 두 줄을 지운다. `docs/git-workflow/pr-process.md:81` 의 인용 문단은 이 글로 바꾼다.

```markdown
> 이 레포에는 브랜치 이름이나 커밋 꼴을 막는 훅이 없다. 강제하려면 GitHub Settings → Branches → Branch protection rules (또는 organization 단위 Repository rulesets)에서 따로 설정한다.
```

- [ ] **Step 2: 테스트의 설명** — 설계 「공용 테스트」 의 `test_utf8_explicit.py` 행과 `hookprobe` · `seamprobe` 행대로 고친다. `test_utf8_explicit.py` 의 105행은 훅이 아니라 `verdict.py` 를 돌린다고 적고, 115행 문단은 지금 운반체가 stdin 을 읽지 않는다는 사실과 `sys.stdin` 을 UTF-8 로 고정하는 까닭(파일을 여는 기본 인코딩만 흔든다)만 남긴다. 확인은 바꾸지 않는다.

- [ ] **Step 3: 돌린다**

Run: `(cd plugins/quality-gates/tests && python3 -m unittest test_utf8_explicit); bash shared/tests/test_charter_citations.sh; bash shared/tests/test_plugin_description_parity.sh; bash plugins/quality-gates/tests/test_governance_no_capability_caps.sh`
Expected: `Ran 4 tests` · OK, 나머지 rc 0

- [ ] **Step 4: 커밋** — `git commit -m "docs: 첫 문서와 테스트 설명에서 project-init 을 뺀다" -- README.md docs/plugin-authoring.md docs/git-workflow/pr-process.md plugins/quality-gates/tests/test_utf8_explicit.py shared/tests/fixtures/hookprobe/MEASUREMENT.md shared/tests/fixtures/seamprobe/MEASUREMENT.md`

---

### Task 5: 앞 묶음의 확인 (AC2 · AC4 · AC6)

**Files:** 없음(확인만)

- [ ] **Step 1: 설치한 사람에게 보이는 것(AC2)** — 격리한 설정에서만 돌린다. `CLAUDE_CONFIG_DIR` 이 빈 채로 `claude plugin` 을 부르지 않는다.

```bash
set -eu
C="$(mktemp -d "$TMPDIR/ac2.XXXXXX")"; export CLAUDE_CONFIG_DIR="$C/cfg"; mkdir "$CLAUDE_CONFIG_DIR"
NEW="$(git rev-parse HEAD)"; OLD="$(git merge-base HEAD origin/main)"
git clone -q --no-local . "$C/mk"; git -C "$C/mk" checkout -q "$OLD"
claude plugin marketplace add "$C/mk"; claude plugin install project-init@devbrew; claude plugin list
git -C "$C/mk" checkout -q "$NEW"
claude plugin marketplace update devbrew; claude plugin list; cat "$CLAUDE_CONFIG_DIR/settings.json"
```

Expected: 앞의 목록은 `✔ enabled`, 뒤의 목록은 `✘ disabled`. 갱신과 목록에 오류가 없고 `enabledPlugins` 에 project-init 이 없다. 출력을 결과 파일에 옮긴다. `OLD` 에 project-init 이 없으면(이미 머지된 `main`) `ca0f1c943` 을 쓴다.

- [ ] **Step 2: 남은 이름(AC4)**

Run: `git grep -n -i -P 'project-init|project_init' -- ':!docs/superpowers' ':!docs/archive' ':!*CHANGELOG.md' ':!docs/removed-tests.md' ':!shared/tests/test_switch_tables.sh' | cut -d: -f1 | sort | uniq -c`
Expected: 설계 AC4 가 든 파일뿐이다 — `marketplace.json` 1 · `hookprobe` 와 `seamprobe` 의 `MEASUREMENT.md` 1씩 · spec-distill 의 `README.md` 3 · `conductor-state-branch.md` 1 · `research-claims.md` 1 · `conductor_branch.py` 1 · `leader_seat.py` 1 · `test_conductor_branch.py` 3 · `test_leader_seat.py` 1 · `test_research_claims_contract.sh` 1 · `test_stage_words.sh` 1 · `tools/plain-language/` 의 둘 1씩

- [ ] **Step 3: 남은 수와 별칭(AC4)**

Run: `git grep -n -P '세 (플러그인|표의 환경|표에서|배포 지점)|네 번째 플러그인|배포 지점 셋|호출 자리 (셋|3건)|열한 개다|USER_ONLY|user_only|docs/philosophy|test_command_contract|883cc0d|review-diff\.sh:[0-9]' -- CLAUDE.md README.md docs/plugin-authoring.md docs/testing.md docs/git-workflow shared plugins ':!*CHANGELOG.md' ':!shared/tests/test_switch_tables.sh'`
Expected: 0줄

- [ ] **Step 4: 설치본(AC6)과 규칙 문서(AC5)**

Run: `git diff --name-only origin/main...HEAD -- plugins/quality-gates plugins/spec-distill | grep -v '/tests/'; git diff --stat origin/main...HEAD -- docs/git-workflow/branch-strategy.md`
Expected: 둘 다 아무 줄도 없다

Run: `(cd plugins/spec-distill/tests && python3 -m unittest test_conductor_branch); (cd plugins/spec-distill/tests && python3 -m unittest test_leader_seat); (cd tools/plain-language && python3 -m unittest test_measure_output)`
Expected: 셋 다 OK. `test_conductor_branch` 는 1개를 건너뛴다(E7 에 넘긴 테스트). 앞의 둘은 저마다 2분쯤 걸린다

- [ ] **Step 5: 리더에게 알린다** — 앞 묶음이 끝났다는 것과 #567 · #548 · #568 의 상태. 열려 있으면 여기서 멈추고 기다린다.

---

### Task 6: 끄기 변수 표 테스트 (AC3) — #567 이 머지된 뒤

**Files:**
- Modify: `shared/tests/test_switch_tables.sh`

- [ ] **Step 1: `main` 을 합친다** — `git fetch origin && git merge --no-edit origin/main`. `plugins/project-init/` 에서 충돌하면 지운 쪽을 고른다(`git rm`). 다른 파일이 충돌하면 설계의 「같은 파일을 고치지만 기다리지 않는 브랜치」 표대로 푼다.

Run: `git ls-files plugins/project-init | wc -l; grep -c 'DISABLE_SPEC_CONFORMANCE' shared/tests/test_switch_tables.sh`
Expected: `0`, 그리고 1 이상(#567 이 들어왔다)

- [ ] **Step 2: 실패를 본다** — `bash shared/tests/test_switch_tables.sh`. Expected: 플러그인 수 · 진입 skill 수 · 기대값 두 행에서 실패

- [ ] **Step 3: 고친다** — 설계의 수 표(71 · 225 · 257 · 356행)와 `test_switch_tables.sh` 행대로 고친다. 226 · 258행 실패 글의 「기대 10」 은 「기대 9」 로 고친다. 98행 주석의 은퇴 행 수는 `EXPECT` 에서 project-init 두 행을 뺀 뒤 `("은퇴"` 를 세어 적는다(#567 뒤에는 16). 하한은 15 다. `nine == 9` 는 그대로 둔다.

- [ ] **Step 4: 통과를 본다** — `bash shared/tests/test_switch_tables.sh; bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`. Expected: 둘 다 rc 0, 은퇴 이름이 17개로 나온다

- [ ] **Step 5: 합치면서 겹친 것을 다시 본다** — 합친 커밋이 Task 3 · 4 의 파일을 바꿨으면 그 파일의 테스트를 다시 돌리고 Task 5 Step 2 · 3 을 다시 돌린다. Expected: 앞과 같다

- [ ] **Step 6: 커밋** — `git commit -m "test(shared): 끄기 변수 표 테스트를 두 플러그인에 맞춘다" -- shared/tests/test_switch_tables.sh`

---

### Task 7: 지운 테스트 기록 (AC7) — #548 과 #568 이 머지된 뒤

**Files:**
- Modify: `docs/removed-tests.md`(파일 끝)

- [ ] **Step 1: `main` 을 합친다** — Task 6 Step 1 과 같다. 두 PR 이 이미 들어와 있으면 건너뛴다. 합친 뒤 Task 6 Step 5 를 되풀이한다.

- [ ] **Step 2: 아홉 줄을 파일 끝에 더한다** — `<날>` 은 Task 3 을 커밋한 날이다. `i_pl4` 줄은 E5 의 둘째 PR 이 먼저 적었으면 뺀다(`grep -c i_pl4 docs/removed-tests.md` 가 1 이상).

```
- <날> · plugins/project-init/tests/ 전체(파이썬 네 파일 · 셸 셋) · 지키던 것: project-init 의 훅 · skill · 템플릿의 동작. 은퇴한 끄기 변수 · 경로의 제어 문자 · 브랜치 이름의 셸 특수 문자를 다루는 보안 확인을 포함한다 · 판정: 첫째 줄(지키던 플러그인이 사라짐) · 지금 지키는 것: 없음 — 받아들임. 쓰기 도구에 걸린 훅은 `plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh`, 이 레포 규칙 문서의 rebase 금지 원문은 `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` · PR #<번호>
- <날> · plugins/project-init/tests/test_post_tool_use.py `ThisRepoBranchStrategyTest` 여섯 · 지키던 것: 이 레포의 브랜치 이름 정규식이 네 접두와 `conductor/…` 를 받고, 상태 브랜치 절의 구절이 남아 있다 · 판정: 첫째 줄(다섯 — 재던 훅이 사라짐) · 넷째 줄(하나 — 문서의 글자) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <날> · shared/tests/test_invocation_surface.sh `i_pl4` · 지키던 것: `docs/philosophy/` 에 남은 옛 이름을 잡는다 · 판정: 둘째 줄(그 폴더가 없고 같은 갈래를 다른 케이스가 본다) · 지금 지키는 것: 같은 파일의 `i_gw` · PR #<번호>
- <날> · shared/tests/test_invocation_surface.sh `f2` · 「실제 F 반전: project-init 사용자 전용 해제」 · 지키던 것: 사용자 전용 진입 skill 에 `disable-model-invocation: true` 가 있다 · 판정: 첫째 줄(그런 skill 이 남지 않음) · 지금 지키는 것: 없음 — 받아들임(반대쪽은 같은 파일의 `f1`) · PR #<번호>
- <날> · shared/tests/test_python_floor.sh 「마지막 토큰이 훅 .py 다」 · 지키던 것: project-init 의 테스트가 훅 명령의 마지막 토큰을 파일 이름으로 읽을 수 있다 · 판정: 첫째 줄(읽던 테스트가 사라짐) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <날> · shared/tests/test_python_floor.sh `C2` 의 「PostToolUse 는 stdout 이 비어 있다」 · 지키던 것: Python 이 없을 때 `SessionStart` 밖의 훅은 말하지 않는다 · 판정: 둘째 줄(같은 것을 다른 케이스가 지킨다) · 지금 지키는 것: 같은 파일의 `A8` · PR #<번호>
- <날> · shared/tests/test_entry_preflight.sh `10b` · 지키던 것: 사전 검사 스크립트를 모듈로 불러와도 출력이 없다 · 판정: 첫째 줄(배포되는 코드로는 project-init 의 훅만 그렇게 썼다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <날> · 공용 테스트의 목록에서 뺀 project-init 행 — shared/tests/ 의 `test_check_deps.sh` · `test_entry_dep_needs.sh` · `test_entry_preflight.sh` · `test_skill_cost_class_place.sh` · `test_inline_python_isolated.sh` · `test_invocation_surface.sh` · `test_python_floor.sh` · `test_changelog_integrity.sh` · `test_switch_tables.sh` · 지키던 것: 두 플러그인에 하는 확인을 project-init 의 파일에도 한다(은퇴한 통째 끄기 변수의 반복을 포함한다) · 판정: 첫째 줄(볼 파일이 사라짐) · 지금 지키는 것: 없음 — 받아들임(남는 두 플러그인의 행은 그대로다) · PR #<번호>
- <날> · plugins/spec-distill/tests/test_no_write_matcher_hooks_repo.sh 양성 대조 1 · 2 · 지키던 것: 1 은 `Bash` 에 걸린 훅이 위반이 아니다, 2 는 CHANGELOG 에 은퇴한 훅의 이름이 남아 있다 · 판정: 1 은 둘째 줄, 2 는 넷째 줄 · 지금 지키는 것: 1 은 같은 파일의 본 확인(`seamprobe` 의 `Bash` 훅), 2 는 없음 — 받아들임 · PR #<번호>
```

- [ ] **Step 3: 가리킨 이름이 있는지 본다**

Run: `grep -c 'variant i_gw' shared/tests/test_invocation_surface.sh; grep -c 'variant f1' shared/tests/test_invocation_surface.sh; grep -c 'A8' shared/tests/test_python_floor.sh; grep -c 'rebase 금지 원문이 있다' plugins/quality-gates/tests/test_governance_no_capability_caps.sh; grep -c 'PR #<번호>' docs/removed-tests.md`
Expected: 앞의 넷은 1 이상, 끝은 더한 줄 수 + 1(머리의 줄 꼴 예시). `main` 에 이미 다른 `PR #<번호>` 줄이 있으면 그만큼 더 많다

- [ ] **Step 4: 커밋** — `git commit -m "docs(removed-tests): project-init 과 함께 지운 확인을 적는다" -- docs/removed-tests.md`

---

### Task 8: 마지막 확인과 리뷰

**Files:** 설계문서의 `## 미룸` 표(미룬 것이 있을 때만)

- [ ] **Step 1: 지운 파일을 가리키는 글을 훑는다** — Task 5 Step 2 · 3 을 `test_switch_tables.sh` 를 빼지 않고 다시 돌리고, 아래도 돌린다.

```bash
git diff --diff-filter=D --name-only origin/main...HEAD | xargs -n1 basename | sort -u | grep -vxE 'README\.md|CHANGELOG\.md|SKILL\.md|plugin\.json|hooks\.json|dependencies\.md|switches\.md|__init__\.py|devbrew-python\.sh|entry_preflight\.py|check_deps\.py' | while read -r n; do git grep -n -F -w -- "$n" -- ':!docs/superpowers' ':!docs/archive' ':!*CHANGELOG.md' ':!docs/removed-tests.md' | sed "s|^|[$n] |"; done
```

Expected: Task 5 의 기대에서 늘지 않는다. 아래 명령의 줄은 하나씩 읽어, 지운 파일이 아니라 같은 이름의 다른 파일(`branch-strategy.md` · `pr-process.md` · `commit-conventions.md`)을 가리키는지 본다. `test_conductor_branch.py:203` 의 `post-tool-use.py` 는 E7 에 넘긴 것이다.

- [ ] **Step 2: 지운 단언이 승인받은 표에 있는지 본다(AC7)** — `git diff origin/main...HEAD -- shared/tests plugins/quality-gates/tests plugins/spec-distill/tests` 에서 빠진 단언마다 설계의 13행 가운데 하나를 댄다. 대지 못하는 것이 있으면 되돌리고 리더에게 묻는다.

- [ ] **Step 3: 고친 테스트를 끝의 상태에서 한 번 더 돌린다** — Task 3 Step 7 의 목록, `test_switch_tables.sh`, `test_utf8_explicit.py`. Expected: 모두 rc 0

- [ ] **Step 4: 마지막 전체 리뷰** — 리뷰에 아래를 싣는다.
  - 설계의 `## Acceptance Criteria` 전문. AC 마다 `AC1: 구현됨 — 근거` 꼴로 한 줄씩 보고하고(판정은 구현됨 · 미룸 · 빠짐 중 하나), 그 보고를 git 이 추적하지 않는 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/report/E3/ac-report.md` 에 적는다. AC8 과 AC7 의 PR 번호는 PR 을 연 뒤에 채우므로 「미룸」 으로 나올 수 있다.
  - 설계 `## 있는 것 검토` 가 고른 것을 실제로 썼는가. 제거를 공식 `renames` 로 알렸는가, 참조를 가르는 법과 기록 꼴을 plugin-audit 제거(PR #403)대로 했는가, 같은 것을 새로 만들지 않았는가.
  - Review Focus 의 다섯 줄.

- [ ] **Step 5: 미룬 것을 대조한다** — 미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올려 커밋한다. PR 을 만들기 전에 아래를 돌려 경고를 사용자에게 보인다.

Run: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-24-remove-project-init-design.md /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/report/E3/ac-report.md`

- [ ] **Step 6: 리더에게 넘길 것을 결과 파일에 적는다**
  - PR 본문에 실을 것: 승인받은 13행 표, 설계 「테스트할 자리」 표, 판을 올리지 않는 까닭.
  - PR 을 연 뒤 리더가 채울 것: `docs/removed-tests.md` 의 `PR #<번호>`(더한 줄만), 처분표의 「PR 1」 과 E5 가 먼저 지운 행의 PR 번호(AC8).
  - 머지 뒤 알릴 곳: 화면 로드맵의 리더(`feature/herdr-required-entry` 가 project-init 의 세 파일을 고친다), E6 · E7 · E8 · E9(설계 「넘기는 것」 · 「이슈」).

## 하위 agent 를 띄울 때

보내는 글에 `리더 모델: Opus 5.6` 줄과 Global Constraints 의 스위트 잠금 줄을 그대로 싣는다. superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센, most capable 은 최상으로 읽고 한 칸 위는 표준 → 센 → 최상이다. 띄울 때마다 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1/scripts/model_tier.py tier <top|strong|standard> --leader "Opus 5.6"` 이 낸 모델과 추론 강도를 Agent 호출의 `model` · `effort` 에 싣는다. 읽지 못하면 두 칸을 빼고 그 사유 줄을 보인다. 등급을 옮겼으면 고른 등급과 이유를 한 줄 알린다. 낮췄다는 줄이 나오면 낮춘 값을 쓰고 그 줄을 보인다. 가벼운 등급과 리더보다 높은 모델은 사용자가 말한 일에만 쓴다. 막혀서 올릴 한 칸 위가 리더보다 높으면 올리지 않고 막힌 것을 보이며 사용자에게 묻는다.
