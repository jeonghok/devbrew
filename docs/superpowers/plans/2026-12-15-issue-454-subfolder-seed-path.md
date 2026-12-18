# 이슈 #454 — 기록 파일 표를 읽는 자리를 절대경로로 (구현 계획)

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 하위 폴더에서 연 세션에서도 모델이 「seed 에서 덜어 낸 것」 표를 바른 자리에서 읽게 한다.

**Architecture:**
- `intent-sync/SKILL.md` 의 게이트 앞 공시 줄 한 곳에서 `$AUDIT` 를 `$AUDIT_ABS` 로 바꾼다.
- spec-distill 판을 patch 로 올리고 CHANGELOG 에 적는다.
- 다음 단계 줄 · 경로 풀기 · 셸 펜스는 그대로 둔다.

**Tech Stack:** Markdown(skill 지시문) · JSON(plugin.json) · bash 테스트

**Spec:** `docs/superpowers/specs/2026-12-15-issue-454-subfolder-seed-path-design.md`

## Global Constraints

- 화면 글자와 동작은 바뀌지 않는다. 바뀌는 것은 모델이 읽을 자리를 가리키는 변수 이름 하나다.
- 판: `12.18.2` → `12.18.3`(patch). 기준 판은 구현 시작 때 `git show origin/main:plugins/spec-distill/.claude-plugin/plugin.json` 으로 다시 확인한다. 다르면 그 판의 patch 를 하나 올린다.
- CHANGELOG 항목은 한국어로, 기존 항목 꼴(`## [판] — 날짜` · 「호출 이름(slash 명령 · skill 이름)은 그대로다.」 · `### Fixed`)을 따른다.
- 새 테스트는 더하지 않는다(설계 「하지 않는 것」).
- 스위트 · 셸 테스트 명령에 `LC_ALL=en_US.UTF-8` 을 붙이지 않는다(한글 awk 확인이 깨진다).

## Review Focus

- 바꾼 줄의 앞부분 `seed 에서 덜어 낸 것 <N>개 — <번호 · 한 줄 이유>` 는 `test_distortion_devices.sh:29` 가 문다. 글자가 그대로인지 확인한다.
- 같은 파일의 셸 펜스 속 `$AUDIT` · `$SEED`(커밋 블록 · `check_seed.py gate`)는 건드리지 않는다. 상태 블록이 레포 꼭대기로 `cd` 한 뒤에 돌기 때문이다.
- 193행 「`$AUDIT` 경로와 이 skill 이 …」 와 427행 변수 목록은 경로를 가리키는 설명이지 읽는 자리가 아니다. 바꾸지 않는다.
- 판 · CHANGELOG 확인(`shared/tests/test_changelog_integrity.sh` · `shared/tests/test_version_bump_merge.sh`)이 새 항목을 받는지 본다.

---

### Task 1: 읽는 자리를 절대경로로 · 판 올림

**Files:**
- Modify: `plugins/spec-distill/skills/intent-sync/SKILL.md:1186`
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json:4`
- Modify: `plugins/spec-distill/CHANGELOG.md`(맨 위 항목 앞)
- Test: 아래 Step 1 · Step 4 의 있는 테스트들

**Interfaces:**
- Consumes: 상태 블록이 이미 정의하는 `$AUDIT_ABS`(`SKILL.md` 415행 `AUDIT_ABS="$(pwd)/$AUDIT"`, 레포 꼭대기로 `cd` 한 뒤)
- Produces: 없음

- [ ] **Step 1: 고치기 전 기준선**

Run:
```bash
for t in plugins/spec-distill/tests/test_distortion_devices.sh plugins/spec-distill/tests/test_framing_review_contract.sh plugins/spec-distill/tests/test_stale_terms.sh plugins/spec-distill/tests/test_repo_literals.sh plugins/spec-distill/tests/test_stage_prose_trim.sh shared/tests/test_changelog_integrity.sh shared/tests/test_version_bump_merge.sh; do bash "$t" >/dev/null 2>&1; echo "$? $t"; done
```
Expected: 줄마다 종료 코드가 찍힌다. 그 목록을 기준선으로 적어 둔다. 실패가 있으면 고치기 전부터 있던 것이다.

- [ ] **Step 2: 1186행 수정**

`- \`seed 에서 덜어 낸 것 <N>개 — <번호 · 한 줄 이유>\` — \`$AUDIT\` 의 \`## seed 에서 덜어 낸 것\` 표의 행마다` 에서 `` `$AUDIT` `` 하나만 `` `$AUDIT_ABS` `` 로 바꾼다. 같은 줄의 다른 글자는 그대로 둔다.

Run: `git diff --stat && git diff -U0 plugins/spec-distill/skills/intent-sync/SKILL.md`
Expected: 한 파일 한 줄 변경이고, 차이는 `$AUDIT` → `$AUDIT_ABS` 뿐이다.

- [ ] **Step 3: 판 올림 · CHANGELOG**

- `plugin.json` 의 `"version"` 을 `12.18.3` 으로 바꾼다.
- CHANGELOG 맨 위에 항목을 더한다.

```markdown
## [12.18.3] — 2026-12-15

호출 이름(slash 명령 · skill 이름)은 그대로다. 화면 글도 그대로다.

### Fixed
- 요청 정리가 게이트 앞에서 「seed 에서 덜어 낸 것」 표를 읽는 자리를 레포 꼭대기 기준 절대경로(`$AUDIT_ABS`)로 가리킨다. 하위 폴더에서 연 세션에서 모델이 세션 폴더 기준으로 경로를 지어 다른 자리를 읽을 수 있었다(#454). 다음 단계 줄 `@<seed 경로>` 는 컨텍스트 쌓기가 레포 꼭대기 기준으로 풀어 바꾸지 않았다.
```

- [ ] **Step 4: 기준선과 대조**

Run: Step 1 과 같은 명령.
Expected: 종료 코드 목록이 Step 1 과 같다. 새로 실패한 줄이 없다.

- [ ] **Step 5: 커밋**

```bash
git add plugins/spec-distill/skills/intent-sync/SKILL.md plugins/spec-distill/.claude-plugin/plugin.json plugins/spec-distill/CHANGELOG.md docs/superpowers/plans/2026-12-15-issue-454-subfolder-seed-path.md
git commit -m "fix(spec-distill): 덜어 낸 것 표를 읽는 자리를 절대경로로 (#454)"
```
