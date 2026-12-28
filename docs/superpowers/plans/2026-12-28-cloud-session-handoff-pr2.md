# cloud-suite 플러그인과 머지 단계 연결 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 전체 테스트를 클라우드 세션에 맡기는 skill 하나짜리 플러그인을 만들고, 머지 준비가 그것을 쓰게 한다. 깔지 않은 곳은 지금과 같다.

**Architecture:** 띄우고 읽고 맞춰 보는 절차는 `cloud-suite` 의 SKILL.md 하나에 둔다. 언제 맡기고 결과를 스위트 대조에 어떻게 넘기는지는 `merge-prep.md` 의 새 절에 두고, 두 갈래(「처음」 · 「다시 대조」)와 `merge-order.md` 는 그 절을 한 줄로 가리킨다. 대조 도구는 고치지 않는다.

**Tech Stack:** Markdown · bash 3.2 · Python 3 표준 라이브러리

**Spec:** `docs/superpowers/specs/2026-12-27-cloud-session-handoff-design.md` — §4 · §5 · AC6 · AC7

## Global Constraints

- 플러그인에 스크립트 · 훅 · 설정 파일을 두지 않는다. 회사 레포를 막는 장치도 두지 않는다.
- 전체 테스트를 건너뛰는 기준과 머지 순서 규칙은 바꾸지 않는다. `merge_check.py` 도 고치지 않는다.
- `plugin.json` 의 판은 새 플러그인의 `0.1.0` 만 적는다. spec-distill 은 `CHANGELOG.md` 의 `## [Unreleased]` 에 적는다.
- `tools/cloud-env/README.md` 의 시킬 말을 플러그인에 옮겨 적지 않는다.
- 화면에 할 말의 문구를 정하지 않는다. 클라우드 세션을 띄우지 않고 전체 테스트를 맥에서 돌리지 않는다.

## Review Focus

- 시킬 말의 백틱 · `$PATH` · `$?` 가 맥의 셸에서 먼저 풀린다 — 글자 그대로 클라우드에 닿아야 한다(Task 1 Step 3).
- 대조가 기준 사본에 건네는 목록을 우리 목록이 덮는다 — 도구가 준 목록이 이겨야 한다(Task 2 Step 1).
- 옮겨 적은 대상 경로가 틀렸다 — 실행기는 없는 대상을 말없이 빼므로, 받지 못한 것으로 다뤄야 한다(Task 2 Step 3).
- 압축 뒤 띄운 세션을 잊는다 — 세션을 하나 더 띄우지 않아야 한다(Task 1 Step 3).

## 테스트할 자리

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| `check_invocation_surface.py` | 사전 검사가 없어도 되는 skill 은 이름 붙인 하나뿐이다 | 예외가 다른 skill 로 새는 것을 잡는다. SKILL 글의 옳고 그름은 못 잡는다 | `shared/tests/test_invocation_surface.sh` |
| `merge-cloud.md` 의 명령 | 결과 줄에서 목록이 나오고, 대조 도구가 준 목록이 있으면 그것이 쓰인다 | 명령의 글자 오류를 잡는다. 담당자가 절차를 따르는지는 못 잡는다 | `plugins/spec-distill/tests/test_merge_prep.py` |
| `merge_prep.py fill` 이 낸 글 | 두 갈래 모두 그 절을 가리키고 그 절이 있다 | 가리키는 이름이 어긋난 것을 잡는다 | `plugins/spec-distill/tests/test_merge_prep.py` |

---

### Task 1: 플러그인 `cloud-suite`

**Files:**
- Create: `plugins/cloud-suite/.claude-plugin/plugin.json` · `plugins/cloud-suite/README.md` · `plugins/cloud-suite/skills/cloud-suite/SKILL.md`
- Modify: `.claude-plugin/marketplace.json` · `README.md`(플러그인 목록) · `shared/entry/check_invocation_surface.py` · `docs/plugin-authoring.md`(예외 한 줄)
- Test: `shared/tests/test_invocation_surface.sh`

**Interfaces:**
- Produces: skill `cloud-suite:cloud-suite`. 받는 것은 맡길 커밋과 테스트 명령, 돌려주는 것은 「받았다 | 받지 못했다」 · 세션 링크 · 받은 줄(`FAILED` · `SKIPPED` · `알림:` · `SUITE` · `rc`)을 적은 파일의 절대경로다.

- [ ] **Step 1:** `test_invocation_surface.sh` 에 짝을 더한다 — 사전 검사 없는 `cloud-suite/cloud-suite` 는 GREEN, 같은 글을 `cloud-suite/other-suite` 로 두면 축 C RED. 돌려서 앞의 것이 실패하는 것을 본다.
- [ ] **Step 2:** `check_invocation_surface.py` 에 `NO_PREFLIGHT = frozenset({("cloud-suite", "cloud-suite")})` 를 두고 그 skill 만 `check_head` 를 건너뛴다. 다시 돌려 통과를 본다.
- [ ] **Step 3:** SKILL.md 를 쓴다. 걸음은 설계 §4 의 다섯이다. 시킬 말은 파일에 써서 `"$(cat <파일>)"` 로 넘긴다. 압축 뒤 띄운 세션의 링크를 찾지 못하면 새로 띄우지 않고 받지 못한 것으로 본다.
- [ ] **Step 4:** `plugin.json` · 마켓플레이스 · README 둘에 올린다. 소개 문구는 세 곳이 글자까지 같다.
- [ ] **Step 5:** `plugins/**` 를 훑는 테스트를 돌리고 커밋한다.

### Task 2: 머지 단계 연결

**Files:**
- Modify: `plugins/spec-distill/skills/epic-conductor/references/merge-prep.md` · `plugins/spec-distill/references/merge-order.md` · `plugins/spec-distill/CHANGELOG.md`
- Test: `plugins/spec-distill/tests/test_merge_prep.py`

**Interfaces:**
- Consumes: Task 1 의 skill 이름과 결과 파일
- Produces: `plugins/spec-distill/references/merge-cloud.md`(처음에는 `merge-prep.md` 의 절로 썼다가 자기 자신을 가리키는 포인터가 되어 옮겼다)

- [ ] **Step 1:** 위 「테스트할 자리」 의 둘째 · 셋째 줄을 테스트로 쓰고 실패를 본다.
- [ ] **Step 2:** 「처음」 1 과 「다시 대조」 2 에 그 절을 가리키는 줄을 더한다. skill 이 목록에 없으면 읽지 않는다.
- [ ] **Step 3:** 절을 쓴다. 설계 §5 와 미룬 지적 b3f47deb · 3c8de47c · c6fea743 을 담는다.
- [ ] **Step 4:** `merge-order.md` 에 머지 준비 담당자 없이 머지하는 세션이 갈 길을 한 줄 더하고 `CHANGELOG.md` 에 적는다.
- [ ] **Step 5:** 두 글과 `merge_prep.py` 를 읽는 테스트를 돌리고 커밋한다.

### Task 3: 설계문서와 확인

**Files:**
- Modify: `docs/superpowers/specs/2026-12-27-cloud-session-handoff-design.md`

- [ ] **Step 1:** 「다시 잰 값」 절을 두고, §4 · §5 에 b3f47deb · f65fb561 · 3c8de47c · c6fea743 을, AC5 와 확인 계획에 7b7d0951 · dfd7c747 을 반영한다.
- [ ] **Step 2 (AC6 의 고친 출력):** 성한 결과 · 한 줄 뺀 결과 · 커밋을 바꾼 결과를 skill 글만 받은 새 agent 에게 주고, 성한 것만 받는지 본다. 실제 클라우드 실행은 리더가 한다.
- [ ] **Step 3 (AC7):** 올린 브랜치에 `merge_check.py run` 을 짧은 목록으로 돌려 목록의 파일만 돌고 판정 줄이 나오는지 본다. skill 이 없을 때의 명령은 `merge_prep.py fill` 이 낸 글을 고치기 전과 견준다.
- [ ] **Step 4:** 커밋하고 올린 뒤 AC6 · AC7 을 대조해 보고한다.
