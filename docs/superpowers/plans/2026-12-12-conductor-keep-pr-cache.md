# 지휘 끝 걸음이 PR 캐시를 남긴다 — 구현 계획

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 지휘 걸음 7 의 정리 지시가 PR 캐시(`## PR`)를 남기게 해서, 정리한 뒤에도 머지된 에픽이 머지됨으로 보이게 한다.

**Architecture:** 판정 코드는 그대로 둔다. 지시 문서 한 곳(`conducting-step-7.md`)의 두 줄을 고치고, 그 지시를 잠그는 셸 테스트(AC19)를 새 문장에 맞춘다. `## PR` 을 남긴다는 양의 검사와 비운다는 문장이 없는지 보는 음의 검사를 짝으로 더한다.

**Tech Stack:** Markdown 지시 문서, bash 테스트(`plugins/spec-distill/tests/test_conducting_reference.sh`, 도우미 `cyc` · `hit` · `assert_contains` · `assert_eq` · `ok` · `no`).

**Spec:** `docs/superpowers/specs/2026-12-12-conductor-keep-pr-cache-design.md`

## Global Constraints

- 판정 코드(`plugins/spec-distill/scripts/roadmap_status.py`)는 바꾸지 않는다.
- 새 명령 · 스크립트를 더하지 않는다.
- 판: spec-distill `12.17.1` → `12.17.2`(`plugins/spec-distill/.claude-plugin/plugin.json`). `CHANGELOG.md` 에 `## [12.17.2] — 2026-12-12` 절.
- 레포 문서는 한국어로 쓴다.
- 테스트는 shebang 셸로 돌린다: `bash plugins/spec-distill/tests/test_conducting_reference.sh`. `LC_ALL` 을 붙이지 않는다. 지금 기준선은 `Total: 309 | Pass: 309 | Fail: 0`.

## Review Focus

1. 새 지시의 설명문에 「캐시를 비우면 …」 같은 결과 설명이 들어간다 — 음의 검사가 이 설명문을 「비우라는 지시」 로 잘못 잡지 않아야 한다(Task 1 Step 1 의 양성 짝).
2. 「PR 캐시」 라는 다른 이름으로 비우라는 문장이 다시 들어온다 — 음의 검사가 `` `## PR` `` 표기만이 아니라 「PR 캐시」 도 잡아야 한다(Task 1 Step 1 의 양성 대조).
3. `` `## 에픽 PR` `` 은 `` `## PR` `` 을 부분 문자열로 품지 않는다 — 두 절의 검사가 서로를 만족시키지 않는지 변이로 확인한다(Task 1 Step 5).
4. 「남기는 것」 줄만 고치고 「기계 상태」 줄을 빼먹는다 — 양의 검사는 「기계 상태」 줄의 남김 문장 전체를 본다(Task 1 Step 1).
5. 테스트가 통째로 GREEN 이어도 새 검사가 이빨이 없을 수 있다 — 커밋한 뒤 변이 둘로 RED 를 확인한다(Task 1 Step 5).

---

### Task 1: 걸음 7 지시와 AC19 검사

**Files:**
- Modify: `plugins/spec-distill/references/conducting-step-7.md:3` (「남기는 것」 줄), `:8` (「기계 상태」 줄)
- Modify: `plugins/spec-distill/tests/test_conducting_reference.sh:351-362` (AC19 검사)
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json:4`
- Modify: `plugins/spec-distill/CHANGELOG.md` (맨 위 절 앞)

**Interfaces:**
- Consumes: 테스트 도우미 `cyc <n>` (걸음 n 의 글) · `hit <정규식>` (표준입력에서 맞은 글).
- Produces: 셸 변수 `KEEP_SECTIONS` (남김 문장 리터럴, 기존 `KEEP_EPIC` 을 대신한다) · 함수 `wipes_pr <글>`.

- [ ] **Step 1: AC19 검사를 새 문장에 맞추고 `## PR` 검사를 더한다**

`test_conducting_reference.sh` 351–362행을 고친다:
- `KEEP_EPIC` 을 `KEEP_SECTIONS='`## 에픽 PR` 과 `## PR`(PR 캐시)은 남기고 나머지를 비운다'` 로 바꾸고, 쓰는 자리(`wipes_epic` · 양성 짝 줄)를 모두 새 이름으로 바꾼다.
- 351행 `assert_contains "$(cyc 7)" '`## 에픽 PR` 은 남기고' …` 를 `assert_contains "$(cyc 7)" "$KEEP_SECTIONS" "지휘 걸음 7(기계 상태): 정리에서 \`## 에픽 PR\` 과 \`## PR\` 을 남긴다(AC19 · #412)"` 로 바꾼다.
- `wipes_epic` 다음에 `wipes_pr` 를 더한다. `KEEP_SECTIONS` 를 뺀 글에서 정규식 ``(`## PR`|PR 캐시)[^.]*(지운|비운|지워|비워)|(지운|비운|지워|비워)[^.]*(`## PR`|PR 캐시)`` 로 잡는다.
- 단언과 대조:
  - `assert_eq "$(wipes_pr "$(cyc 7)")" "" "지휘 걸음 7: \`## PR\` 을 지우거나 비우는 문장이 없다(#412 — 양의 짝: 남기고)"`
  - 양성 대조 — 셋 모두 잡아야 한다: `'- 기계 상태: \`## PR\` 도 비운다.'` · `'- 기계 상태: PR 캐시까지 지운다.'` · `'- 기계 상태: 모든 절을 비운다(\`## PR\` 포함).'`
  - 양성 짝 — 잡지 않아야 한다: `"- 기계 상태: ${KEEP_SECTIONS}(남은 자원이 없을 때)."` 와 `'- 캐시를 비우면 상태 보기에서 머지된 에픽이 머지되지 않은 것으로 보인다.'`

- [ ] **Step 2: 테스트가 실패하는지 본다**

Run: `bash plugins/spec-distill/tests/test_conducting_reference.sh 2>&1 | grep -E '✗|Total'`
Expected: AC19 의 `assert_contains`(새 리터럴이 아직 없다)가 실패한다. 양성 대조 · 양성 짝 줄은 통과한다.

- [ ] **Step 3: 걸음 7 의 두 줄을 고친다**

- 3행: `- 남기는 것: 마지막 로드맵 수정 PR 본문 `## 지휘 기록` · 기계 상태(정리하되 `## 에픽 PR` 과 `## PR`(PR 캐시)은 남긴다).`
- 8행: `- 기계 상태: `## 에픽 PR` 과 `## PR`(PR 캐시)은 남기고 나머지를 비운다(남은 자원 · agent · 쌓인 기록이 없을 때) — 에픽 PR 번호 기록은 다시 만들 수 없고, 상태 계산은 그 번호의 PR 캐시 줄로 머지를 판정한다. 캐시를 비우면 읽기만 하는 상태 보기에서 머지된 에픽이 머지되지 않은 것으로 보인다.`

- [ ] **Step 4: 테스트가 통과하는지 본다**

Run: `bash plugins/spec-distill/tests/test_conducting_reference.sh 2>&1 | tail -1`
Expected: `Fail: 0`. Total 은 309 보다 늘어 있다(새 단언 · 대조 수만큼).

- [ ] **Step 5: 판을 올리고 커밋한 뒤 변이로 이빨을 확인한다**

- `plugin.json` 의 `"version": "12.17.1"` → `"12.17.2"`.
- `CHANGELOG.md` 맨 위 절 앞에 넣는다:

```markdown
## [12.17.2] — 2026-12-12

호출 이름(slash 명령 · skill 이름)은 그대로다.

### Fixed
- 지휘 끝 걸음(걸음 7)이 기계 상태를 정리할 때 `## 에픽 PR` 과 함께 PR 캐시(`## PR`)도 남긴다. 캐시를 비우면 에픽 PR 번호를 적은 브랜치가 머지 근거를 잃어, 다 머지된 에픽이 상태 보기에서 「설계 중」 으로 보였다(#412). 이미 정리한 로드맵은 `ledger pr-refresh --reset` 으로 캐시를 다시 채운다.
```

- 커밋:

```bash
git add plugins/spec-distill/references/conducting-step-7.md plugins/spec-distill/tests/test_conducting_reference.sh plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md
git commit -m "fix(spec-distill): 지휘 끝 걸음이 PR 캐시를 남긴다 (#412)"
```

- 변이(커밋한 뒤에만 — 각 변이 뒤 `git checkout HEAD -- plugins/spec-distill/references/conducting-step-7.md` 로 되돌리고 `git diff HEAD --stat` 이 비었는지 본다):
  - 변이 A: 8행의 `` `## 에픽 PR` 과 `## PR`(PR 캐시)은 `` 을 `` `## 에픽 PR` 은 `` 로 바꾸고 문장 끝에 ` PR 캐시는 비운다.` 를 붙인다. Expected: AC19 `assert_contains` 와 `wipes_pr` 단언이 둘 다 ✗.
  - 변이 B: 8행 끝에 ` 그 밖에 `## PR` 은 지운다.` 만 붙인다(남김 문장은 그대로). Expected: `wipes_pr` 단언만 ✗ — 양의 검사가 통과해도 음의 검사가 잡는다.
- 되돌린 뒤 Step 4 를 다시 돌려 `Fail: 0` 을 본다.
