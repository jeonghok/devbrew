# 테스트를 어디서 돌릴지(PR 1) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** `cloud-build` 의 글이 개발 중의 테스트도 클라우드로 보내게 하고, 고른 테스트만 보내는 방법을 준다.

**Architecture:** 글만 고친다. 로컬 초안 커밋 `d848364fb` 를 바탕으로 쓰고, 초안에 없는 것을 더한다. 고친 글대로 실제 클라우드 실행을 한 번 해서 확인한다.

**Tech Stack:** Markdown · JSON(플러그인 설명)

**Spec:** `docs/superpowers/specs/2026-12-29-cloud-build-where-to-run-design.md` 의 「PR 둘」 1

## Global Constraints

- 새 스크립트 · 훅 · 설정을 만들지 않는다. 새 글자 확인 테스트를 더하지 않는다.
- 머지 전 확인(`merge-cloud.md` · `merge-order.md`)과 담당자 지시문(`conductor-dispatch.md`)은 고치지 않는다.
- `plugin.json` 의 판은 고치지 않는다. `CHANGELOG.md` 의 `## [Unreleased]` 에만 적는다.
- `plugin.json` 과 `marketplace.json` 의 설명은 글자가 같아야 한다.

## Review Focus

- 목록에 없는 파일이 섞임 — 실행기는 없는 대상을 말없이 뺀다. 받은 파일 수가 보낸 수와 다르면 결과로 쓰지 않아야 한다.
- `tools/cloud-env/` 가 없는 레포 — 준비 스크립트 확인에 걸려 막히지 않고, 고른 테스트만 도는 명령을 그대로 받아야 한다.
- 지금 고치는 것을 확인하는 테스트가 건너뛰어짐 — 통과로 읽지 않고 맥에서 돌려야 한다.
- 결과를 읽을 도구가 없는 세션 — 30분 뒤가 아니라 띄우기 전에 알아야 한다.
- 머지 절차가 부른 경우 — 개발 중의 느슨한 읽기가 아니라 `merge-cloud.md` 를 따라야 한다.

글이라 자동 테스트로 확인하지 않는다. Task 1 의 5 에서 이 다섯을 고친 글에 하나씩 대 본다.

---

### Task 1: 글 고치기

**Files:**
- Modify: `plugins/cloud-build/skills/cloud-build/SKILL.md` · `plugins/cloud-build/README.md` · `plugins/cloud-build/CHANGELOG.md`
- Modify: `plugins/cloud-build/.claude-plugin/plugin.json` · `.claude-plugin/marketplace.json` (설명)
- Modify: `tools/cloud-env/README.md`

- [ ] **Step 1: 초안을 가져온다**

Run: `git cherry-pick -n d848364fb`
Expected: 충돌 없음. `SKILL.md` · `CHANGELOG.md` · `tools/cloud-env/README.md` 셋이 바뀐다.

- [ ] **Step 2: `SKILL.md` 에 초안에 없는 것을 더한다**

- 첫머리의 「그때는 맥에서 전부 돌린다.」 → 「그때는 맡긴 테스트를 맥에서 모두 돌린다.」
- `## 1. 확인` 의 테스트 명령 줄 끝에 더한다: 「일부만 돌릴 때는 그 파일들만 도는 명령이다.」
- `## 5. 맞춰 보기` 에 더한다: 「파일을 골라 맡겼으면 `SUITE` 줄의 파일 수가 보낸 수와 같아야 한다. 다르면 받지 못한 것이다.」
- `## 6. 돌려주기` 의 「사용자가 직접 불렀으면 실패하거나 건너뛴 파일을 맥에서 돌려 본다.」 를 아래로 바꾼다.

```text
머지 전 확인이면 실패하거나 건너뛴 파일을 맥에서 돌려 본다. 개발 중이면 실패한 파일만 돌려 본다. 건너뛴 테스트는 통과로 치지 않고 이름을 알린다. 머지 전 전체 테스트가 맥에서 확인한다. 다만 지금 고치는 것을 확인하는 테스트가 건너뛰어졌으면 바로 맥에서 돌린다.
```

- [ ] **Step 3: 설명과 README 를 맞춘다**

- `plugin.json` 과 `marketplace.json` 의 `Runs a repository's full test suite in a Claude cloud session` → `Runs a repository's tests, all of them or a chosen part, in a Claude cloud session`
- `plugins/cloud-build/README.md` 의 「레포의 전체 테스트를 클라우드 Claude 세션에 맡기고」 → 「레포의 테스트를 전체든 일부든 클라우드 Claude 세션에 맡기고」. 「맥에서는 그것만 돌리면 된다.」 → 「머지 전에는 맥에서 그것만 돌리면 된다.」

- [ ] **Step 4: `CHANGELOG.md` 의 `## [Unreleased]` 에 한 줄을 더한다**

```text
- **개발 중에는 건너뛴 테스트를 맥에서 바로 다시 돌리지 않는다** — 이름을 알리고 머지 전 전체 테스트에 맡긴다. 지금 고치는 것을 확인하는 테스트면 바로 돌린다.
```

- [ ] **Step 5: 고친 글을 처음부터 읽는다**

설계의 「설계」 절 네 가지(담당자 줄은 PR 2)와 위 Review Focus 다섯에 답하는 문장이 있는지 하나씩 본다. 서로 어긋나는 문장이 있으면 고친다.

Run: `git diff --cached --stat; git diff --stat; claude plugin validate .`
Expected: 위 여섯 파일만 바뀌고 검사가 통과한다.

- [ ] **Step 6: 커밋**

```bash
git add plugins/cloud-build tools/cloud-env/README.md .claude-plugin/marketplace.json
git commit -m "fix(cloud-build): 개발 중의 관련 테스트도 클라우드에 맡긴다"
```

### Task 2: 고친 글대로 돌려 보기

- [ ] **Step 1: 관련 테스트를 고른다**

Run: `bash plugins/spec-distill/scripts/compute-test-scope-candidates.sh --topic origin/main HEAD`
여기에 `shared/tests/test_plugin_description_parity.sh` 와 `plugins/spec-distill/tests/test_merge_prep.py` 를 더한다.

- [ ] **Step 2: `SKILL.md` 를 1부터 6까지 그대로 따라 클라우드에 맡긴다**

띄울 때 사용자에게 알린다.
Expected: `SUITE` 줄의 커밋이 Task 1 의 커밋이고, 파일 수가 보낸 수와 같고, 체크섬이 맞는다. 실패가 없다. 글대로 해서 막히는 곳이 있으면 글을 고치고 다시 돌린다.

### 그 뒤

1. `quality-gates:quality-pipeline` 을 돌리고 결과를 사용자에게 보인다.
2. PR 을 열고, 순서 목록에 더하고, 머지를 묻는다.
