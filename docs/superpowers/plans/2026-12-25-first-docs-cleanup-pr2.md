# 첫 문서와 레포 규칙 정비 둘째 PR — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 규칙 문서 테스트가 원칙 번호에 기대지 않게 하고, 저술 가이드와 지운 테스트 기록의 틀린 말을 고치고, 승인받은 단언을 지운다.

**Architecture:** 있는 문장을 제자리에서 바꾼다. 열린 일과 겹치지 않는 파일(Task 1–4)을 먼저 하고, 겹치는 두 파일(Task 5 · 6)은 그 일이 머지된 `origin/main` 을 합친 뒤에 한다. 단언 지우기(Task 3)는 사용자 승인 뒤에만 커밋한다.

**Tech Stack:** Markdown, bash 3.2, Python 3.9 표준 라이브러리, `shared/tests/assert.sh`

**Spec:** `docs/superpowers/specs/2026-12-24-first-docs-cleanup-design.md` · 처분표 `docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/first-docs-result.md` · 앞 계획 `docs/superpowers/plans/2026-12-24-first-docs-cleanup.md`(재료일 뿐이고 실행하지 않는다)

## Global Constraints

- 브랜치는 `feature/stale-first-docs-tests` 하나다. push · PR · 머지 · 로드맵 · 이슈는 리더와 사용자의 몫이다.
- 규칙의 뜻은 설계 「설계」 절에 적힌 것만 바꾼다. `tools:` 로 쓰기 권한을 막는다는 설명은 남긴다.
- project-init 을 말하는 줄은 고치지 않는다(E3). `shared/tests/assert.sh` 는 E5, `shared/tests/test_writer_trust_notice.sh` 는 E9 몫이다.
- 설계문서에서 고치는 것은 Task 4 의 한 줄뿐이다. 구현하다 미룬 것이 생기면 `## 미룸` 표에 더한다.
- 설치본이 바뀌지 않는다. 고치는 `plugins/` · `shared/` 파일은 테스트 둘뿐이고, `shared/tests/` 를 싣는 링크는 없다(2026-12-25 확인). 그래서 `plugin.json` 의 판과 `CHANGELOG.md` 를 고치지 않는다.
- 새 테스트 파일이나 새 검사를 만들지 않는다(D8). 테스트를 고치기 전에 `docs/testing.md` 를 읽는다.
- 전체 스위트는 돌리지 않는다. 테스트는 한 번에 하나씩, `uptime` 의 1분 부하가 25 아래일 때만 시작한다. python 테스트는 `python3 -m unittest <경로>` 로 돌려 「Ran n tests」 를 확인한다. 스위트를 꼭 돌려야 하면 이 줄로만 돌린다: `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/suite-lock --owner <이름> --wait 1800 -- bash -c '<스위트 명령>'`
- 사본과 클론은 레포 밖의 `$TMPDIR` 에 만들고 끝나면 지운다. `PYTHONDONTWRITEBYTECODE=1` 로 돌린다.
- 커밋은 pathspec 으로 한다. 글에 `Spec: docs/superpowers/specs/2026-12-24-first-docs-cleanup-design.md` 줄을 두고 그 아래에 세션 지침의 끝줄을 붙인다.

## Review Focus

- 겹치는 일이 저술 가이드의 같은 줄 앞부분을 고친 경우 — 그 고침을 지우지 않고 문장 끝만 바꾼다(Task 5 Step 1 · 2).
- HANDBOOK 만 바뀐 PR — 차등 테스트가 `test_governance_no_capability_caps.sh` 를 고른다(Task 2 Step 4).
- 면제 목록을 지운 뒤 `CLAUDE.md` 가 없는 경로를 인용한 경우 — 전처럼 실패한다(Task 3 Step 3).
- `marketplace.json` 이 깨지거나 quality-gates 항목이 빠진 경우 — 남는 테스트가 실패한다(Task 3 Step 3).
- 사용자가 표의 일부만 승인한 경우 — 승인하지 않은 단언과 그 기록 줄이 남거나 빠져 서로 맞는다(Task 3 Step 4 · Task 6 Step 3).

## 파일

| 묶음 | 파일 | 과제 | AC |
|---|---|---|---|
| 앞 | `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` | 2 · 3 | AC8 · AC9 |
| 앞 | `shared/tests/test_charter_citations.sh` | 3 | AC9 |
| 앞 | `README.md` · 설계문서 | 4 | AC1 |
| 뒤 | `docs/plugin-authoring.md` | 5 | AC5 · AC6 |
| 뒤 | `docs/removed-tests.md` | 6 | AC9 |
| 끝 | 처분표 | 7 | AC10 |

뒤 묶음이 기다리는 것: #557(`feature/codex-doc-reviews`, 두 파일 모두)이 `origin/main` 에 들어오는 것. #548(`docs/removed-tests.md`)은 기다리지 않는다(사용자 2026-12-25). 나중에 머지하는 쪽이 두 묶음의 줄을 다 남겨 푼다.

## 설계에 없던 결정

1. **HANDBOOK 쪽 단언 다섯.** 설계는 `CLAUDE.md` 의 옛 문구 단언 다섯을 지우기로 했다. 그 뒤 #536 이 같은 다섯을 `HANDBOOK.md` 에도 더했다. 같은 까닭으로 함께 지우기를 권하고, 승인 표에서 따로 고르게 한다(셋째 행).
2. **테스트 머리의 설명.** 옛 문구 단언을 지우면 머리의 「지출 승인 게이트가 없고」 가 이 테스트가 하지 않는 일이 된다. 그 구절을 함께 뺀다.
3. **README 의 quality-gates 설명 한 구절.** #527 이 `marketplace.json` 의 문구만 바꿔 지금 다르다. 맞춘다. project-init 의 설명도 다르지만 E3 가 그 줄을 지우므로 두었다.

---

### Task 1: 가벼운 다시 확인과 main 합치기

**Files:** 없음(합치기만)

- [ ] **Step 1: main 을 합친다** — `git fetch origin` 뒤 `git merge --no-edit origin/main`. Expected: 충돌 없음

- [ ] **Step 2: 근거 자리가 그대로인지 본다**

```bash
G=plugins/quality-gates/tests/test_governance_no_capability_caps.sh; C=shared/tests/test_charter_citations.sh
grep -cF "grep -F '**Law 1 (Clarity Before Code)**' plugins/spec-distill/README.md" $G
grep -c '^# guards:' $G
grep -cE "assert_not_contains .*(CLAUDE_MD|HANDBOOK)\"\)\" ('skill을 먼저 로드'|'모든 훅에 kill switch'|\"\\\$gone\")" $G
grep -c '^UNTRACKED_CITED = ()$' $C
grep -c 'mk_desc' $C
grep -c '승인을 막는 지적으로 낸다 — 기계 게이트는 아니다' plugins/spec-distill/README.md
git grep -lE 'UNTRACKED_CITED|mk_desc' -- plugins shared tools
```

Expected: `1` · `0` · `6` · `1` · `3` · `1` · `shared/tests/test_charter_citations.sh` 하나. 다르면 멈추고 무엇이 달라졌는지 보고한다.

---

### Task 2: 규칙 문서 테스트가 번호에 기대지 않게 하기 (AC8)

**Files:**
- Modify: `plugins/quality-gates/tests/test_governance_no_capability_caps.sh`
- Test: 같은 파일 · `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh`

**Interfaces:**
- Produces: 셸 함수 `cite_files` · `entry_links` · `py_copies`(경로를 한 줄에 하나씩 낸다) · `--emit-scanned` 갈래

- [ ] **Step 1: 지금 실패하는 것을 본다** — 아래를 `$TMPDIR/ac8.sh` 로 저장해 레포 맨 위에서 돌린다.

```bash
#!/bin/bash
set -u; export PYTHONDONTWRITEBYTECODE=1
C="$(mktemp -d "$TMPDIR/ac8.XXXXXX")"; cp -R CLAUDE.md docs plugins shared "$C/"
T=plugins/quality-gates/tests/test_governance_no_capability_caps.sh; R="$C/plugins/spec-distill/README.md"
try() { bash "$C/$T" > "$C/out" 2>&1; echo "$1: rc $? — $(grep '✗' "$C/out" | head -3)"; }
try "그대로"
sed -i '' 's/\*\*Law 1 (Clarity Before Code)\*\*/**명세가 먼저다**/' "$R"; try "번호를 말로"
sed -i '' 's/승인을 막는 지적으로 낸다 — 기계 게이트는 아니다/승인을 막는 지적으로 낸다/' "$R"; try "사실 문장 지움"
rm -rf "$C"
```

Expected: rc `0` · `1` · `1`. 둘째가 고칠 것이다.

- [ ] **Step 2: 고친다**
  - 둘째 줄에 선언을 더한다: `# guards: CLAUDE.md docs/superpowers/roadmaps/HANDBOOK.md docs/plugin-authoring.md docs/git-workflow/commit-conventions.md shared/README.md plugins/**`
  - 뒤쪽의 `CC="docs/git-workflow/commit-conventions.md"` 를 `AUTHORING=` 줄 바로 아래로 옮기고, 그 아래에 이것을 둔다.

```bash
# plugins/ 에서 읽는 경로 — 아래 단언과 --emit-scanned 가 같은 함수를 쓴다.
cite_files()  { find plugins -name '*.md' -not -path '*/tests/*' -not -name 'CHANGELOG.md' 2>/dev/null; }
entry_links() { find plugins/*/scripts -name entry_preflight.py -type l; }
py_copies()   { grep -rl --exclude-dir=tests 'copy-of: shared/python/devbrew-python.sh' plugins; }

if [ "${1:-}" = "--emit-scanned" ]; then
  printf '%s\n' "$CLAUDE_MD" "$HANDBOOK" "$AUTHORING" "$CC" shared/README.md
  cite_files; entry_links; py_copies
  exit 0
fi
```

  - `CITE_FILES` 를 채우는 `find` · `n_entry` 의 `find` · 「python 사본은 셋이다(실측)」 의 `grep -rl` 을 위 함수 호출로 바꾼다. 단언과 라벨은 그대로다.
  - 「spec-distill README Law 1 이 같은 사실」 단언을 이것으로 바꾼다: `assert_contains "$(cat plugins/spec-distill/README.md)" "$FACT" "spec-distill README 가 같은 사실을 말한다"`

  같은 고침이 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-12-23-stale-drift-cleanup-brief/files/report/E2/deferred-536/536-first--test_governance_no_capability_caps.patch` 에 있다. `git apply --check` 가 통과하면 그것을 넣어도 된다(2026-12-25 main `0a0b6810e` 에서 통과).

- [ ] **Step 3: 다시 본다** — `bash $TMPDIR/ac8.sh`. Expected: rc `0` · `0` · `1`(실패 줄은 「spec-distill README 가 같은 사실을 말한다」 하나). Files 의 두 테스트도 돌린다. Expected: 둘 다 `Fail: 0`, 선언 검사 출력에 이 파일의 글롭 여섯이 저마다 「실제 n건을 덮는다」

- [ ] **Step 4: 커밋하고, HANDBOOK 만 바뀐 커밋에서 고르는지 본다**

```bash
git commit -m "test(qg): 규칙 문서 테스트가 원칙 번호에 기대지 않고 지키는 문서를 선언한다" -- plugins/quality-gates/tests/test_governance_no_capability_caps.sh
git clone -q --no-local . "$TMPDIR/scope"; cd "$TMPDIR/scope"
echo >> docs/superpowers/roadmaps/HANDBOOK.md
git -c user.name=x -c user.email=x@example.invalid commit -qam probe
bash plugins/quality-gates/scripts/compute-test-scope-candidates.sh --topic HEAD^ HEAD
```

Expected: 목록에 `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` 가 있다. 본 뒤 `$TMPDIR/scope` 를 지운다. 커밋 글에는 Global Constraints 의 `Spec:` 줄과 끝줄도 넣는다(아래 커밋도 같다).

---

### Task 3: 단언 지우기 — 사용자 승인 전에는 커밋하지 않는다 (AC9)

**Files:**
- Modify: `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` · `shared/tests/test_charter_citations.sh`
- Test: 두 파일 · `shared/tests/test_cost_disclosure.sh` · `shared/tests/test_plugin_description_parity.sh`

**승인 표** — PR 본문에도 그대로 싣는다. 「지금 지키는 것」 의 테스트는 모두 열어 봤고 망가뜨린 사본에서 실패하는 것도 봤다. 보안 갈래의 확인은 섞이지 않았다.

| 행 | 지울 단언 | 판정 | 지키던 것 | 왜 필요 없나 | 지금 지키는 것 | 못 지키게 되는 것 |
|---|---|---|---|---|---|---|
| 1 | `test_governance_no_capability_caps.sh` — `CLAUDE.md` 에 「지출 전 명시적 `AskUserQuestion` 승인 게이트를 invoke해야 함」 · 「이름 붙인 예외」 없음(둘) | 둘째 줄 | 지출 승인을 묻게 하던 옛 문구가 `CLAUDE.md` 에 돌아오지 않는다 | 다른 테스트가 같은 문구를 같은 파일에서 찾는다 | `shared/tests/test_cost_disclosure.sh` 「(가) SKILL.md · CLAUDE.md 에 지출 승인 문구가 없다」 | 없음 |
| 2 | 같은 파일 — `CLAUDE.md` 에 「worst-case 가 high 인 `variable`」 · 「skill을 먼저 로드」 · 「모든 훅에 kill switch」 없음(셋) | 첫째 줄 | 2026-10 · 11 에 바꾼 규칙의 옛 문구가 `CLAUDE.md` 에 돌아오지 않는다 | 규칙을 바꾸던 때의 확인이고 다시 넣을 일이 없다 | 없음 | 누가 이 세 문구를 `CLAUDE.md` 에 다시 적어도 테스트는 모른다. 리뷰가 본다 |
| 3 | 같은 파일 — `HANDBOOK.md` 에 위 다섯 문구 없음(다섯, #536 이 더함) | 첫째 줄 | 같은 문구가 `HANDBOOK.md` 에 들어오지 않는다 | 2026-12-25 에 원칙 두 줄을 옮겨 만든 자리라 이 문구가 든 적이 없다 | 없음 | 누가 이 다섯 문구를 `HANDBOOK.md` 에 적어도 테스트는 모른다. 리뷰가 본다 |
| 4 | `test_charter_citations.sh` — 빈 면제 목록 `UNTRACKED_CITED` 에 딸린 「낡았다」 · 「두 번 있다」 · 「정확히 같다」(셋) | 첫째 줄 | 못 댐 — 목록이 비어 늘 통과한다 | 확인할 이름이 없다 | 없는 경로의 인용은 같은 파일의 「그 경로가 리포에 없다」 | 없음. 나중에 면제가 필요하면 목록을 새로 만들어야 한다 |
| 5 | 같은 파일 — `marketplace.json` 의 quality-gates 항목 수(하나)와 쓰지 않는 문구 읽기(하나) | 둘째 줄 | 마켓플레이스에 quality-gates 항목이 하나 있다 | 읽은 문구를 비교에 쓰지 않고, 항목 수는 다른 테스트가 본다 | `shared/tests/test_plugin_description_parity.sh` 「마켓플레이스에 항목이 없다」 · 「같은 이름의 항목이 둘 이상이다」 | 없음 |

- [ ] **Step 1: 승인을 확인한다** — 리더가 전한 답에서 승인받은 행을 적는다. 답이 없으면 Task 4 를 먼저 하고 이 과제는 커밋하지 않는다.

- [ ] **Step 2: 승인받은 행만 지운다**
  - 1–3 행: `test_governance_no_capability_caps.sh` 에서 「지출 승인 게이트를 요구하던 옛 구절이 …」 주석과 그 `for gone` 묶음, `'skill을 먼저 로드'` 두 줄, `'모든 훅에 kill switch'` 두 줄을 지운다. 3 행이 승인되지 않으면 `$HANDBOOK` 줄 다섯은 남기고 묶음의 주석을 HANDBOOK 만 말하게 고친다.
  - 머리의 `docs/handoff/** · ` 를 뺀다. 1–3 행이 모두 승인됐으면 `wall-clock budget)과 지출 승인 게이트가` 를 `wall-clock budget)이` 로 바꾼다.
  - 4 행: `test_charter_citations.sh` 에서 `UNTRACKED_CITED` · `untracked_seen` · `stale` · `names` 를 쓰는 줄을 모두 지운다. 인용을 견주는 자리는 `checked.append((doc, tok))` 뒤에 `if path not in tracked_set and path not in tracked_dirs:` → `out("NO", … 「그 경로가 리포에 없다」)` 만 남는다. 「건너뛴 모양」 NOTE 는 `skipped` 의 수만 낸다. 머리의 이름 목록 설명은 `추적 파일이 아닌 경로를 인용하면 실패한다.` 로 바꾸고, 목록 위 주석에서는 git 의 무시 판정을 쓰지 않는 까닭만 남긴다.
  - 5 행: 같은 파일에서 `mk_desc` · `mk` · `ents` 를 쓰는 줄을 지운다. 오류 글은 `qg plugin.json 을 해석할 수 없다: {e}` 와 `qg 설명을 plugin.json 에서 찾지 못했다` 로 바꾼다. `FORBID` 가 `marketplace.json` 에서 옛 낱말을 찾는 것은 그대로 둔다.

- [ ] **Step 3: 남는 테스트가 잡는지 본다** — Files 의 네 테스트가 `Fail: 0` 이다. 다섯 행을 모두 지웠으면 합계는 `test_governance_no_capability_caps.sh` 80 → 70, `test_charter_citations.sh` 13 → 12 다. 그다음 `git clone -q --no-local` 로 만든 클론에 고친 두 테스트를 덮고 하나씩 망가뜨려 돌린다.

| 망가뜨리는 것 | 돌릴 테스트 | Expected |
|---|---|---|
| `CLAUDE.md` 끝에 `` `docs/no-such-file.md` `` | `test_charter_citations.sh` | 「그 경로가 리포에 없다」 로 실패 |
| `marketplace.json` 에서 quality-gates 항목을 지움 | `test_plugin_description_parity.sh` | 「마켓플레이스에 항목이 없다」 로 실패 |
| `marketplace.json` 을 `{` 로 깨뜨림 | `test_plugin_description_parity.sh` | 「검사기(python)가 실패했다」 로 실패 |
| `CLAUDE.md` 끝에 「이름 붙인 예외」 | `test_cost_disclosure.sh` | 「지출 승인 문구가 없다」 가 실패 |

- [ ] **Step 4: 승인받은 행만 들었는지 diff 로 보고 커밋한다** — `git commit -m "test: 늘 통과하거나 다른 테스트와 겹치는 단언을 지운다" -- plugins/quality-gates/tests/test_governance_no_capability_caps.sh shared/tests/test_charter_citations.sh`. 사라진 확인의 기록은 같은 PR 의 Task 6 이 적는다.

---

### Task 4: README 한 구절과 설계의 넘김 한 줄 (AC1)

**Files:**
- Modify: `README.md` · `docs/superpowers/specs/2026-12-24-first-docs-cleanup-design.md`

- [ ] **Step 1: README 를 고친다** — quality-gates 행의 `with a plain-language summary as one new comment.` 를 `with a summary of the change as one new comment.` 로 바꾼다.

- [ ] **Step 2: 마켓플레이스 문구와 같은지 본다**

```bash
python3 -c "
import json
r=open('README.md',encoding='utf-8').read()
print({p['name']: p['description'].strip() in r for p in json.load(open('.claude-plugin/marketplace.json',encoding='utf-8'))['plugins']})"
```

Expected: `quality-gates` 와 `spec-distill` 이 `True`. `project-init` 은 `False` 다(E3 몫).

- [ ] **Step 3: 설계의 「넘기는 것」 에서 E6 항목 바로 아래에 한 줄을 더한다**

```
  - E6 — 55-RC11. `docs/removed-tests.md` 의 다섯 줄이 옛 seed 테스트를 「지금 지키는 것」 으로 든다. 그 테스트를 지우는 E6 의 첫 PR 이 다섯 줄도 고친다.
```

- [ ] **Step 4: 커밋** — `git commit -m "docs: README 의 quality-gates 설명을 맞추고 E6 에 넘길 한 줄을 적는다" -- README.md docs/superpowers/specs/2026-12-24-first-docs-cleanup-design.md`

---

### Task 5: 저술 가이드 (AC5 · AC6) — 겹치는 일이 머지된 뒤

**Files:**
- Modify: `docs/plugin-authoring.md`
- Test: 설계 「테스트할 자리」 의 열두 테스트

- [ ] **Step 1: 겹치는 일이 들어왔는지 보고 main 을 합친다** — #557(`feature/codex-doc-reviews`)이 `MERGED` 인지 본다. #548 은 기다리지 않는다(사용자 2026-12-25). 아니면 멈추고 기다린다고 보고한다. 들어왔으면 `git fetch origin && git merge --no-edit origin/main` 뒤, 아래 「지금」 여섯과 Task 6 의 셋이 그 파일에 꼭 한 번씩 있는지 센다. 아니면 멈추고 보고한다.

- [ ] **Step 2: 문장 조각만 바꾼다** — 줄 전체를 덮어쓰지 않는다. `feature/codex-doc-reviews` 가 quality-gates 본보기 줄의 앞부분을 고친다.

| 지금 | 고친 뒤 |
|---|---|
| `"Principles Instantiated" 섹션 포함`(줄 끝) | `"Principles Instantiated" 섹션 포함. 지키는 규칙과 지키는 장치를 말로 적는다` |
| `version ≥ v1.0.0이면 필수`(줄 끝) | `version ≥ v1.0.0이면 필수. 그보다 낮은 판도 판을 올려 머지할 때는 새 절이 있어야 한다(새 절이 없으면 머지 명령이 멈춘다)` |
| `어느 값이든 하니스가 티어를 정하는 것이라 P8(Determinism Economy) 위반이다.` | `어느 값이든 하니스가 사용자 대신 등급을 정하는 것이다.` |
| `dispatch 자리(spec-review · reviewing-brief · intent-sync)가` | `dispatch 자리(spec-review · reviewing-brief)가` |
| `별도 프로세스로 Laws 1–2를 embody.` | `별도 프로세스로 나눈다. 그래서 결과를 쓴 쪽이 자기 결과를 판정하지 못한다.` |
| `보안 경계와 사람이 승인하는 자리는 이 원칙의 대상이 아니다.`(줄 끝) | `보안 경계와 사람이 승인하는 자리는 이 원칙의 대상이 아니다. 이 원칙은 확인하지 않은 조건에 새 장치를 더하지 말라는 것이다. 있는 검사에서 재현된 구멍과 잘못된 거절은 고친다.` |

- [ ] **Step 3: 확인한다**

Run: `grep -nE 'Laws? [0-9]|P[0-9]+\(|C16' docs/plugin-authoring.md docs/testing.md shared/README.md .gitignore`
Expected: `docs/plugin-authoring.md` 의 project-init 본보기 한 줄만 나온다.

Run: `grep -c '^- 모든 실패에 대비하지 않는다.*재현된 구멍과 잘못된 거절은 고친다' docs/plugin-authoring.md; grep -c 'v1.0.0이면 필수. 그보다 낮은 판도' docs/plugin-authoring.md; grep -c 'tools:. allowlist 격리' docs/plugin-authoring.md`
Expected: 셋 다 `1`

Files 의 열두 테스트를 돌린다. Expected: 모두 rc 0(긴 것은 `test_copy_of_contract.sh` 로 1분 남짓)

- [ ] **Step 4: 커밋** — `git commit -m "docs: 저술 가이드에서 원칙 번호를 걷고 고칠 것과 막지 않을 것을 가른다" -- docs/plugin-authoring.md`

---

### Task 6: 지운 테스트 기록 (AC9) — Task 3 · 5 뒤

**Files:**
- Modify: `docs/removed-tests.md`

- [ ] **Step 1: 머리와 인용 둘을 고친다**
  - 첫 문단(「…여기서 먼저 찾는다.」) 아래에 문단 하나를 더한다: `「지금 지키는 것」 은 그 줄을 적은 때의 사실이다. 거기 적힌 테스트가 뒤에 지워졌으면 그 이름으로 이 파일을 다시 찾는다. 줄은 날짜가 아니라 합쳐진 차례로 쌓인다.`
  - `` 같은 파일의 `언제나 지휘자를 부르는 명령 줄` 부재 확인 `` 의 「지휘자」 → 「리더」
  - `「없을 때 칸이 지휘자 흐름의 멈춤을 말한다」` 의 「지휘자」 → 「리더」

- [ ] **Step 2: 빠진 기록을 파일 끝에 더한다**

```
- 2026-12-10 · plugins/spec-distill/tests/test_framing_raw_source.sh `pre_write_stop_action` · `pre_write_stop_resume` · 지키던 것: 쓰기 전 겹침 물음에서 「멈춘다」 를 고르면 받은 글을 기록 파일에 쓰지 않고 멈추고, 고친 글을 다시 주면 한 글자도 바꾸지 않고 이어 간다 · 판정: 지우기(다른 방법으로 같은 위험을 막는다 — 그 물음이 사라졌다) · 지금 지키는 것: `plugins/spec-distill/tests/test_intent_sync_wrap.sh` 의 「기록: 물결표 펜스는 받은 글의 가장 긴 물결표 줄보다 길게(걸음 2)」 단언 · PR #475
```

- [ ] **Step 3: Task 3 에서 지운 행만 파일 끝에 적는다** — `<날>` 은 Task 3 을 커밋한 날이고, `<번호>` 는 PR 을 연 뒤 채운다(Task 7).

```
- <날> · plugins/quality-gates/tests/test_governance_no_capability_caps.sh 「CLAUDE.md 에 「지출 전 명시적 …」 없음」 · 「CLAUDE.md 에 「이름 붙인 예외」 없음」 · 지키던 것: CLAUDE.md 에 지출 승인을 묻게 하던 옛 문구가 돌아오지 않는다 · 판정: 둘째 줄(같은 것을 다른 테스트가 지킨다) · 지금 지키는 것: `shared/tests/test_cost_disclosure.sh` 「(가) SKILL.md · CLAUDE.md 에 지출 승인 문구가 없다」 · PR #<번호>
- <날> · plugins/quality-gates/tests/test_governance_no_capability_caps.sh 「CLAUDE.md 에 「worst-case 가 high 인 …」 없음」 · 「CLAUDE.md 강제 구 없음」 · 「옛 kill switch 글머리가 없다」 · 지키던 것: CLAUDE.md 에 규칙을 바꾸기 전의 문구가 돌아오지 않는다 · 판정: 첫째 줄(규칙을 바꾸던 때의 확인이고 다시 넣을 일이 없다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <날> · plugins/quality-gates/tests/test_governance_no_capability_caps.sh 「HANDBOOK 에 「…」 없음」 셋 · 「HANDBOOK 강제 구 없음」 · 「HANDBOOK 에도 옛 kill switch 글머리가 없다」 · 지키던 것: HANDBOOK 에 규칙을 바꾸기 전의 문구가 들어오지 않는다 · 판정: 첫째 줄(그 문구가 든 적이 없다) · 지금 지키는 것: 없음 — 받아들임 · PR #<번호>
- <날> · shared/tests/test_charter_citations.sh 빈 면제 목록(`UNTRACKED_CITED`)의 세 단언 · 지키던 것: 못 댐(목록이 비어 늘 통과했다) · 판정: 첫째 줄 · 지금 지키는 것: 없는 경로의 인용은 같은 파일의 「그 경로가 리포에 없다」 · PR #<번호>
- <날> · shared/tests/test_charter_citations.sh marketplace.json 의 quality-gates 항목 수 · 문구 읽기 · 지키던 것: 마켓플레이스에 quality-gates 항목이 하나다 · 판정: 둘째 줄(같은 것을 다른 테스트가 지킨다) · 지금 지키는 것: `shared/tests/test_plugin_description_parity.sh` · PR #<번호>
```

- [ ] **Step 4: 인용한 이름이 지금 테스트에 있는지 본다**

Run: `grep -c '언제나 리더를 부르는 명령 줄' plugins/spec-distill/tests/test_finish_pr_merge.sh; grep -c '없을 때 칸이 리더 흐름의 멈춤을 말한다' plugins/spec-distill/tests/test_superpowers_presence.sh; grep -c '물결표 펜스는 받은 글의 가장 긴 물결표 줄보다 길게(걸음 2)' plugins/spec-distill/tests/test_intent_sync_wrap.sh; grep -c 'SKILL.md · CLAUDE.md 에 지출 승인 문구가 없다' shared/tests/test_cost_disclosure.sh`
Expected: 넷 다 1 이상

- [ ] **Step 5: 커밋** — `git commit -m "docs(removed-tests): 읽는 법과 지운 단언의 기록을 적는다" -- docs/removed-tests.md`

---

### Task 7: 마지막 확인과 처분표 (AC10)

**Files:**
- Modify: 처분표 `first-docs-result.md` · `docs/removed-tests.md`(PR 번호)

- [ ] **Step 1: 설치본이 바뀌지 않는지 본다** — `git diff --name-only origin/main...HEAD -- plugins shared`. Expected: Task 2 · 3 의 테스트 둘뿐

- [ ] **Step 2: 관련 테스트를 한 번 더 돌린다** — 설계의 열두 테스트, `test_guards_coverage_bidirectional.sh`, `test_plugin_description_parity.sh`. Expected: 모두 rc 0

- [ ] **Step 3: 마지막 전체 리뷰** — 리뷰에 아래를 싣는다.
  - 설계의 `## Acceptance Criteria` 전문. AC 마다 `AC1: 구현됨 — 근거` 꼴로 한 줄씩 보고하고(판정은 구현됨 · 미룸 · 빠짐), 그 보고를 git 이 추적하지 않는 `report/E2/ac-report-2.md`(리더의 기계 상태 폴더)에 적는다. AC2 · AC3 · AC4 · AC7 은 #539 에서 끝났으니 지금도 맞는지만 본다. AC10 은 PR 번호를 채우기 전이라 「미룸 — Task 7 Step 5」 로 나올 수 있다.
  - 설계 `## 있는 것 검토` 가 고른 것을 썼는지: README 가 `marketplace.json` 의 문구를 그대로 쓰는가, `test_charter_citations.sh` 의 경로 확인이 그대로인가, 새 검사를 만들지 않았는가.
  - 지운 단언이 승인받은 행과 같은가.

- [ ] **Step 4: 미룬 것을 대조한다** — 미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계 `## 미룸` 표에 올리고 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-24-first-docs-cleanup-design.md <보고 파일>` 의 경고를 사용자에게 보인다. PR 본문(한국어)에는 승인 표와 설계 「테스트할 자리」 의 AC8 행을 싣는다.

- [ ] **Step 5: PR 번호가 나오면 처분표와 기록을 채운다** — PR 은 리더가 연다.

```bash
R=docs/superpowers/roadmaps/2026-12-23-stale-drift-cleanup-brief/first-docs-result.md; N=<번호>
sed -i '' -E "s/\| PR #539 · \`docs\/plugin-authoring\.md\` 몫은 #536 뒤 \|\$/| PR #539 · PR #$N |/; s/\| (#524 · #527 · #536|#524 · #527|#536) 뒤 \|\$/| PR #$N |/" $R
sed -i '' "/^- 20/s/PR #<번호>\$/PR #$N/" docs/removed-tests.md   # 머리의 줄 꼴 예시는 그대로 둔다
grep -nE '^\| (새|[0-9]+)-' $R | grep -vE '\| (PR #[0-9]+( · PR #[0-9]+)*|닫음|넘김) \|$'
grep -c 'PR #<번호>' docs/removed-tests.md
```

Expected: 셋째 명령은 아무것도 내지 않고 넷째는 `1`(머리의 줄 꼴 예시)이다. 승인받지 못한 행이 있으면 그 처분 행의 「처리」 칸을 남긴 까닭으로 고친다. 셋째 승인 행을 지웠으면 17-RC12 행에 「`HANDBOOK.md` 의 같은 단언도」 를 더한다.

`git commit -m "docs(roadmap): 첫 문서 처분표에 둘째 PR 을 적는다" -- $R docs/removed-tests.md`

## 하위 agent 를 띄울 때

보내는 글에 `리더 모델: Opus 5.6` 줄과 Global Constraints 의 스위트 잠금 줄을 그대로 싣는다. superpowers 의 cheapest · fast, cheap model 은 표준, standard · mid-tier 는 센, most capable 은 최상으로 읽고 한 칸 위는 표준 → 센 → 최상이다. 띄울 때마다 `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/13.5.1/scripts/model_tier.py tier <top|strong|standard> --leader "Opus 5.6"` 이 낸 모델과 추론 강도를 Agent 호출의 `model` · `effort` 에 싣는다. 읽지 못하면 두 칸을 빼고 그 사유 줄을 보인다. 등급을 옮겼으면 고른 등급과 이유를 한 줄 알린다. 낮췄다는 줄이 나오면 낮춘 값을 쓰고 그 줄을 보인다. 가벼운 등급과 리더보다 높은 모델은 사용자가 말한 일에만 쓴다.
