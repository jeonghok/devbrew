# 보내는 쪽 경로 공백 검사 걷기 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 다음 단계 줄을 만드는 보내는 쪽 자리에서 「경로에 공백이 있으면」 갈래를 지우고, 공백 거부는 받는 쪽 진입 단계에만 남긴다.

**Architecture:** 문서의 공백 갈래 글을 지우고(자리표 검사는 남김), 그 글자를 확인하던 테스트 단언을 남은 문장에 맞추거나 지운다. 새 규칙 · 새 검사는 없다.

**Tech Stack:** Markdown skill 문서, bash · python 문구 테스트

**Spec:** `docs/superpowers/specs/2026-12-13-sender-space-guard-design.md`

## Global Constraints

- 받는 쪽 진입 검사는 그대로 둔다: `context-build/SKILL.md:52` · `intent-sync/SKILL.md:52` · `roadmap-draft/SKILL.md:48` · `epic-conductor/SKILL.md:52` · `roadmap-status/SKILL.md:50` · `README.md:30`
- 자리표가 남았는지 보는 검사는 모든 자리에 남긴다.
- 새 문구 검사를 더하지 않는다. 바꾼 단언은 남은 문장을 확인한다.
- spec-distill 12.18.2 → 12.18.3, CHANGELOG 에 적는다(PR #463 뒤에 머지).
- 셸 테스트에 `LC_ALL` 을 붙이지 않는다. python 은 `PYTHONDONTWRITEBYTECODE=1`.

## Review Focus

- 받는 쪽 진입 검사 다섯 곳이 실수로 같이 지워지지 않았는가 — 마지막 대조(Task 2 Step 3)가 본다.
- 로드맵 잡기의 지휘자 줄: 자리표를 바꾸지 못하면 여전히 그 턴에 부르지 않는가 — Task 1 의 `test_finish_pr_merge.sh:112` 단언이 남는다.
- 규칙 5 의 「깨진 줄을 사용자가 실행하면…」 근거 문장은 자리표 갈래의 근거로 그대로 둔다.

---

### Task 1: 공백 갈래 걷기

**Files:**
- Modify: `plugins/spec-distill/references/proceed-gate.md:96-97`
- Modify: `plugins/spec-distill/references/epic-handoff.md:16`
- Modify: `plugins/spec-distill/skills/context-build/references/finishing.md:562 · :665`
- Modify: `plugins/spec-distill/skills/spec-review/SKILL.md:774`
- Modify: `plugins/spec-distill/skills/roadmap-draft/SKILL.md:236 (두 문장) · :257 · :258`
- Modify: `plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md:15`
- Test: `plugins/spec-distill/tests/test_next_session_command.sh:14 · :117 · :206`, `test_epic_handoff.sh:57`, `test_finish_pr_merge.sh:109 · :112`, `test_stage_prose_trim.sh:137 · :138 · :166`

**Interfaces:**
- Produces: 남은 문장(아래 표의 「바꾼 뒤」) — Task 2 의 대조가 그 문장을 기준으로 남은 「공백」 을 가른다.

- [ ] **Step 1: 테스트 단언을 바꾼다**

| 자리 | 바꾼 뒤 |
|---|---|
| `test_next_session_command.sh:14` 주석 | 「 · 「경로에 공백이 있으면」」 를 지운다 |
| `test_next_session_command.sh:117` | `("규칙 5 치환 거부", "치환하지 않은 자리표가 하나라도 남으면 노출하지 않는다")` |
| `test_next_session_command.sh:206` | `"남으면 노출하지 않는다 — 줄을 만들지 못한 사유"` |
| `test_epic_handoff.sh:57` | `'치환되지 않은 자리표가 남으면 쓰지 않는다'` |
| `test_finish_pr_merge.sh:109` | `'치환하지 못하면 줄을 노출하지 않는다'` |
| `test_finish_pr_merge.sh:112` | 단언 글자 그대로, 설명만 「경로를 치환하지 못하면 그 턴에도 부르지 않는다」 |
| `test_stage_prose_trim.sh:137` | `'치환하지 못하면 줄을 노출하지 않는다 — 줄을 만들지 못한 사유와 결과물 경로'`, 설명 「글 일곱 ⑤: 로드맵 잡기 줄을 못 만들면 사유와 결과물 경로를 알린다」 |
| `test_stage_prose_trim.sh:138` | 줄을 지운다 |
| `test_stage_prose_trim.sh:166` | `'를 바꾸지 못하면 새 `/spec-distill:context-build` 줄을 보이지 않고'`, 설명 「글 일곱 ③: 되돌아가는 길의 새 컨텍스트 쌓기 줄은 자리표를 바꾸지 못하면 보이지 않는다」 |

- [ ] **Step 2: RED 를 본다**

Run: `for t in test_next_session_command test_epic_handoff test_finish_pr_merge test_stage_prose_trim; do bash plugins/spec-distill/tests/$t.sh 2>&1 | tail -1; done`
Expected: 넷 모두 Fail ≥ 1 (바꾼 단언이 아직 옛 문서에 없다).

- [ ] **Step 3: 문서를 고친다**

| 자리 | 지금 | 바꾼 뒤 |
|---|---|---|
| proceed-gate 96–97 | `…하나라도 남거나 경로에 공백이 있으면⏎     노출하지 않는다` | `…하나라도 남으면⏎     노출하지 않는다` |
| epic-handoff 16 | `남거나 경로에 공백이 있으면 쓰지 않는다` | `남으면 쓰지 않는다` |
| finishing 562 | `자리표가 남거나 경로에 공백이 있으면 노출하지 않는다` | `자리표가 남으면 노출하지 않는다` |
| finishing 665 | `치환하지 못하거나 경로에 공백이 있으면 줄을 노출하지 않는다 — … 멈춘다.` (문장 끝까지) | `치환하지 못하면 줄을 노출하지 않는다 — 줄을 만들지 못한 사유와 결과물 경로(`PAYLOAD` 값)를 알린 뒤 멈춘다.` |
| spec-review 774 | `남거나 경로에 공백이 있으면 노출하지 않는다` | `남으면 노출하지 않는다` |
| roadmap-draft 236 ① | `치환하지 못하거나 경로에 공백이 있으면 줄을 노출하지 않는다 —` | `치환하지 못하면 줄을 노출하지 않는다 —` |
| roadmap-draft 236 ② | `치환하지 못하거나 경로에 공백이 있으면 그 턴에도 부르지 않는다.` | `치환하지 못하면 그 턴에도 부르지 않는다.` |
| roadmap-draft 257 | `자리표가 남거나 경로에 공백이 있으면 그 줄을` | `자리표가 남으면 그 줄을` |
| roadmap-draft 258 | `를 바꾸지 못하거나 경로에 공백이 있으면 새` | `를 바꾸지 못하면 새` |
| pr-merge 15 | `로드맵 경로를 치환하지 못함 · 경로에 공백이 있음)` | `로드맵 경로를 치환하지 못함)` |

- [ ] **Step 4: GREEN 을 본다**

Run: Step 2 와 같은 명령
Expected: 넷 모두 `Fail: 0`

- [ ] **Step 5: 양성 대조** — `finishing.md:562` 만 옛 글로 되돌려 `test_next_session_command.sh` 가 RED, 되돌리면 GREEN. 커밋한 뒤 하고 `git checkout HEAD -- <파일>` 로 복원, `git diff HEAD` 가 비었는지 확인한다.

- [ ] **Step 6: 커밋** — `fix(spec-distill): 보내는 쪽 경로 공백 검사를 걷는다`

### Task 2: 판 · CHANGELOG · 대조

**Files:**
- Modify: `plugins/spec-distill/.claude-plugin/plugin.json` (`12.18.2` → `12.18.3`)
- Modify: `plugins/spec-distill/CHANGELOG.md` (맨 위에 `## [12.18.3] — 2026-12-13`, `### Changed` 한 줄: 다음 단계 줄을 만드는 자리들이 경로의 공백을 따로 보지 않는다 — 공백 든 경로는 받는 쪽 진입 단계가 거부하고 사유를 알린다. 로드맵 잡기는 공백 든 경로여도 같은 턴에 지휘자를 부르고, 거부는 지휘자가 한다.)

- [ ] **Step 1: 판과 CHANGELOG 를 고친다**
- [ ] **Step 2: CHANGELOG 검사** — Run: `bash shared/tests/test_changelog_integrity.sh 2>&1 | tail -1` · Expected: `Fail: 0`
- [ ] **Step 3: 남은 「공백」 대조** — Run: `git grep -n "공백이 있으면\|공백 없는 폴더\|공백이 있음" -- plugins/spec-distill ':!*CHANGELOG.md' ':!*/tests/*'` · Expected: 빈 결과. 이어서 `git grep -n "공백" -- plugins/spec-distill/skills/*/SKILL.md plugins/spec-distill/README.md` 의 줄이 Global Constraints 의 받는 쪽 다섯 곳 · README:30 · 이름 검사(intent-sync 의 TOPIC · kebab-case)뿐인지 본다.
- [ ] **Step 4: 커밋** — `chore(spec-distill): 12.18.3`

전체 스위트는 PR 직전에 한 번 돈다(실행 중 맡기지 않는다).
