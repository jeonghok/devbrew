# 이슈 #337 닫기 회계 Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 옛 설계문서 두 편의 `## 미룸` 표 마흔네 행의 이유 칸 끝에 결과를 덧붙이고, 두 문서의 `## 지휘 기록` 에 줄을 하나씩 더한 뒤, 그 고침을 한 번 돌리는 확인으로 검증한다.

**Architecture:** 고칠 글은 설계문서 §2 · §3 에 이미 있다. 일회용 스크립트(TMPDIR, 커밋하지 않음)가 설계문서의 표에서 글을 읽어 옛 두 문서의 행에 붙인다 — 글을 새로 짓거나 손으로 옮겨 적지 않는다. 확인도 일회용이다: `deferred_rows` 로 의미를 견주고 원문 줄 대조로 글자를 견준다.

**Tech Stack:** Markdown 문서 · Python 3(표준 라이브러리, `python3 -I`) · `plugins/spec-distill/scripts/check_bundle_coverage.py` 의 `deferred_rows` · `git` · `gh`(읽기만)

**Spec:** `docs/superpowers/specs/2026-12-19-issue-337-closing-accounts-design.md`

## Global Constraints

- 이 PR 이 바꾸는 파일은 옛 두 문서(`docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md` · `docs/superpowers/specs/2026-11-18-official-switches-state-design.md`)와 이 로드맵의 문서(설계문서 · 이 계획)뿐이다. `plugins/` · `shared/` · `tools/` 는 바뀌지 않는다(AC8). 판을 올리지 않는다. 새 테스트 파일 · 새 확인 · 새 락을 만들지 않는다.
- 덧붙이는 글은 설계문서 §2 · §3 의 글자 그대로다. 고쳐 쓰거나 줄이지 않는다. 덧붙이는 글에 `|` 가 없다.
- 이유 칸 끝에 ` → <결과>` 를 덧붙이기만 한다. 항목 칸 · 받는 곳 칸(백틱 포함) · 행 수 · 행 차례 · 머리 행 · 구분 행은 한 글자도 바뀌지 않는다(AC4 · AC5).
- 행은 줄 번호가 아니라 항목 칸의 첫 구절로 찾는다.
- 한글을 `\uXXXX` 로 손으로 적지 않는다. 파일은 UTF-8 로 읽고 쓴다.
- 일회용 스크립트와 중간 파일은 `TMPDIR=/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/tmp/i337-e8-plan1` 에 둔다. 커밋하지 않는다. 커밋은 pathspec 으로 한다.
- 이 브랜치는 기본 브랜치 `e3f3d726f` 에서 갈라졌다. 기본 브랜치를 합치지 않는다. `git stash` · HEAD 뒤로 옮기기 · 다른 worktree 의 git 을 쓰지 않는다.
- 전체 스위트는 구현 과제에 넣지 않는다 — 이 PR 의 글자를 읽는 테스트가 없다(설계 상류 · 하류 연계). 지휘자가 머지 전 확인에서 돌린다. 돌릴 때의 명령은 `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/suite-lock --owner i337-e8-plan1 --wait 1800 -- bash -c 'bash tools/suite/run-all.sh'` 뿐이다(`LC_ALL` 을 붙이지 않는다). 하위 agent 에게 보내는 글에도 이 줄을 그대로 싣는다.
- 사람에게 쓰는 글은 쉬운 말로, 제목과 목록으로. 번호 · 해시는 내용을 문장으로 먼저 쓰고 괄호 안에. 첫 줄에 상태, 끝에 할 일(기본 하나).
- 보고 폴더(`/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E8`)의 파일은 git 이 추적하지 않는다. PR 본문 초안과 닫는 댓글 초안에 로컬 경로(`/Users/…`)와 개인 정보를 싣지 않는다.
- 이슈 #337 에 댓글을 달거나 닫는 일 · PR 을 여는 일은 이 계획이 하지 않는다 — 지휘자가 머지 뒤 사용자 확인을 받아 한다.

## Review Focus

- 덧붙이는 글에 `|` 가 섞여 칸이 넷이 되는 경우 — 읽는 코드가 표를 오류로 읽는다. Task 2 · 3 의 스크립트가 붙이기 전에 막고, Task 5 가 `deferred_rows` 로 다시 본다.
- 스위치 표의 받는 곳이 백틱째(`` `#337` ``) 그대로여야 하는데 읽는 함수의 출력만 견주면 백틱 · 앞뒤 공백 변화를 못 잡는 경우(`2e6610eb#r1.1`) — Task 5 의 원문 줄 대조가 잡는다.
- 줄 번호로 찾다 다른 행에 붙는 경우, 항목 첫 구절이 두 행에 맞는 경우 — Task 2 · 3 의 스크립트가 첫 구절 일치 행이 정확히 하나인지 단언한다.
- 지휘 기록 줄이 절 맨 끝이 아니라 `## 판정` 뒤나 다른 절에 붙는 경우 — Task 4 가 자리를 단언한다.
- 확인이 늘 통과하는 경우 — Task 5 가 일부러 틀린 글을 넣어 확인이 실패하는지 본다.

---

### Task 1: 다시 확인 (읽기만 · 어긋나면 멈춘다)

AC 없음 — 구현 시작 조건이다. 설계 Verification Plan 3.

**Files:**
- 읽기만: 옛 두 문서 · 설계문서 §2 · §3 · `gh pr view`
- 쓰기(git 밖): `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E8/impl-recheck.md`

**Interfaces:**
- Produces: `impl-recheck.md` — 「어긋남 없음」 또는 어긋난 행 목록. 어긋남이 있으면 Task 2 이후를 하지 않는다.

- [ ] **Step 1: 두 문서가 기준 뒤로 바뀌었는지 본다.** Run: `git diff --stat e3f3d726f HEAD -- docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md docs/superpowers/specs/2026-11-18-official-switches-state-design.md` — Expected: 출력 없음(바뀌지 않음). 출력이 있으면 어긋남이다.
- [ ] **Step 2: 줄 번호 · 첫 구절 · `|` 를 본다.** 일회용 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/tmp/i337-e8-plan1/recheck.py` 를 쓴다 — 설계문서 §2 · §3 의 표에서 행(앞단 29 + 스위치 10 + §3 의 다섯)을 읽어 옛 표의 같은 줄 번호 행이 칸 셋이고, 항목 칸이 그 첫 구절을 담으며, 덧붙이는 글에 `|` 가 없고, 앞단 29행의 받는 곳이 `#337` 인지 단언한다. Expected: 마흔네 행 모두 통과.
- [ ] **Step 3: 「고침」 행의 PR 이 머지됐는지 읽기 명령으로 본다.** Run: `gh pr view <번호> --json state,mergedAt` — 번호는 366 · 380 · 386 · 395 · 433 · 448 · 472 와 근거로 든 341 · 359 · 368 · 372 · 390 · 403 · 440. Expected: 모두 `MERGED`. 379 는 머지 없이 닫혔다(489행의 글과 같다). #454 는 PR 이 아니라 이슈다 — `gh issue view 454 --json state` 가 `CLOSED`.
- [ ] **Step 4: 결과를 `impl-recheck.md` 에 적는다.** 어긋난 행이 있으면 표의 글을 스스로 고치지 않고 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E8/impl-question-1.md` 로 돌려보내고 멈춘다.

---

### Task 2: 앞단 다시 짜기 설계 — 29행의 이유 칸에 결과 덧붙이기 (AC1 · AC4 · AC5)

**Files:**
- Modify: `docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md` — `## 미룸` 표의 29행(받는 곳이 `#337` 인 행)
- 일회용: `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/tmp/i337-e8-plan1/apply_rows.py`(커밋하지 않음)

**Interfaces:**
- Produces: `apply_rows.py` — `main(design_path, front_path, switch_path) -> None`. 설계문서 §2 의 두 표와 §3 의 글을 읽어 행을 찾고 이유 칸 끝에 붙인다. Task 3 이 같은 스크립트로 스위치 문서를 고친다.
- 덧붙이는 꼴: 행의 칸 둘째(`c[2]`)가 ` 이유 ` 일 때 `이유` 뒤 한 칸 · 덧붙이는 글 · 한 칸(` 이유 → 결과 `)으로 바꾼다. 나머지 칸과 `|` 는 그대로다.

행마다의 「고치기 전 이유 칸 끝 구절 → 덧붙인 뒤」 는 아래 표다(줄 번호는 `e3f3d726f` 의 것 · 행은 첫 구절로 찾는다). 「덧붙인 뒤」 칸의 글이 이유 칸 끝에 ` ` 한 칸 뒤로 그대로 붙는다.

| 줄 | 항목 칸 첫 구절 | 고치기 전 이유 칸 끝 | 덧붙인 뒤(이유 칸 끝에 붙는 글) |
|---|---|---|---|
| 477 | `test_stage_words.sh` 의 「옛 」 이 | …않는다 — 락의 맹점이고 지금 잘못 통과하는 글은 없다 | → 「옛 」 을 받는 범위는 고침(E7 · PR #395) — 층 글자 앞 열 글자 안일 때만 받는다 · 받은 줄 수를 출력만 하는 것은 그대로 둠(E7) — 숫자 하나로 고정해도 다른 줄이 들어와 합이 같으면 통과한다 |
| 478 | 옛 키 알림이 해결자 호출마다 나와 한 커밋 펜스에 셋 | …를 막지 않는다 — 알림 반복이고 판정은 바뀌지 않는다 | → 하지 않음(E6 · PR #472) — 알림 내용은 맞고 알림대로 키 이름을 바꾸면 사라진다. Python 안 길까지 고치면 알림이 나오는 자리가 는다 |
| 479 | `test_legacy_literals.sh` 가 3. | …는다 — 락의 맹점이고 헤더에 알려진 한계로 적는 정도 | → 고침(E7 · PR #395) |
| 480 | pr-merge 의 원자료 두 파일 literal 제외 | …머지를 막지 않는다 — 세기 결과만 바뀌는 자리 | → 하지 않음(E5 · PR #448) — 경로를 대는 `raw_source.py` 가 이미 링크와 작업 트리 밖을 거른다 |
| 481 | `control_plane.py` 가 두 폴더 겹침을  | …머지를 막지 않는다 — 드문 설정에서만 생긴다 | → 하지 않음(E6 · PR #472) — 일어난 사례가 없는 드문 설정이다 |
| 482 | `legacy_names.roadmap_folder_n | …머지를 막지 않는다 — 정리 일 | → 고침(E6 · PR #472) — 함수와 그 확인을 지웠다 |
| 483 | `interview-audit-template.md`  | …머지를 막지 않는다 — 구조 게이트가 어긋남을 잡는다 | → 하지 않음(E5 · PR #448) — 앞선 수용 기준과 그 확인을 다시 열어야 하고, 구조 게이트가 어긋남을 잡는다 |
| 484 | 머리 키 고르기가 YAML 로는 값 없음인데 글자는 있 | …름에서 생기지 않고, 이 PR 의 고침 앞에서도 같았다 | → spec-distill 쪽은 하지 않음(E6 · PR #472) — 정상 흐름에서 생기지 않는다 · quality-gates 쪽은 대상이 사라짐 — PR #372 가 그 스크립트를 지웠다 |
| 485 | 「따옴표 친 빈 값은 새 키에 머문다」 를 qualit | …머지를 막지 않는다 — 시험 한 줄 | → 하지 않음(E6 · PR #472) — 맞출 짝(quality-gates 의 시험과 규칙)이 사라졌다 |
| 487 | 컨텍스트 쌓기의 번호 코퍼스 밖 글에 옛 번호가 남았다 | …호 코퍼스) 밖이고, 계획 4 문서에 받는 과제가 없다 | → reference 둘(`state-file.md` · `steelman.md`)과 템플릿의 옛 번호는 고침(E5 · PR #448) · `state-migration.md` 의 `v0.22.0` 은 그대로 둠(E5) — 옮기는 문서는 옛 판을 알아야 쓴다 |
| 488 | 구조 게이트의 거부 말(`scripts/check_br | …밖이다 — 말이 뜻을 함께 적어 동작은 깨지지 않는다 | → 고침 — 거부 말의 꼬리표와 `compression.md` 는 E6 · PR #472, `proceed-gate.md` 는 E5 · PR #448 |
| 489 | `CLAUDE.md` 의 「인터뷰 brief 는 …」  | …이 설계는 `CLAUDE.md` 를 고치지 않는다 | → 대상이 사라짐 — PR #390 이 `CLAUDE.md` 의 그 절과 철학 문서를 지웠다(E1 이 낸 한 낱말 PR #379 는 머지 없이 닫혔다) |
| 490 | 시험이 글자로 무는 이유 문장 열넷(끝맺음 · 의도 싱 | …s/testing.md` 의 표와 사용자 승인이 먼저다 | → 하지 않음(E4 · 2026-12-01 결정) — 열넷 모두 둔다. 처분 표는 `docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/reason-sentences-disposition.md` |
| 491 | 글 줄이기 락의 맹점 — `grep -cx '4옵션'` | …머지를 막지 않는다 — 지금 잘못 통과하는 글은 없다 | → `4옵션` 의 끝 공백과 `handoff` 를 함께 묻는 단언은 고침(E7 · PR #433) · 끝 표지 짝은 이미 풀려 있었음 — PR #368 · 갈래 이름 겹침은 대상이 사라짐 — PR #359 가 그 갈래를 지웠다 |
| 492 | 의도 싱크 경고 표 아래의 「`handoff` · `r | …다 — 설계 5 가 정한 한 구절이고 두 원장이 다르다 | → 고침(E5 · PR #448) |
| 493 | 작은 글 다듬기 다섯 — 로드맵 잡기 공백 가드가 치환 | …머지를 막지 않는다 — 동작이 바뀌지 않는다 | → 고침(E5 · PR #448 — `test_check_brief.sh` 머리 주석만 E7 · PR #395) |
| 494 | 품질 리뷰 대조표의 선택 지적 가운데 계획 밖인 것 넷 | …계획 4 문서에 받는 과제가 없다 — 동작 변경이다 | → ① 고침(E5 · PR #448) · ② 하지 않음(E5) — 줄이 겹칠 뿐이라 거르는 장치를 새로 두지 않는다 · ③ 하지 않음(E5) — 글의 규칙과 구조 게이트가 이미 받친다 · ④ 하지 않음(E6 · PR #472) — 일어난 사례가 없다 |
| 495 | `repo_defaults.py check-path`  | …멈춤 안내 글자를 바꾸는 일이다 — 사용자 결정 | → 설정 오류 · 내부 오류로 멈출 때 결과물 탓으로 안내하던 것은 고침(E5 · PR #448) · 링크를 거쳐 거절된 경로가 같은 두 길로 안내되는 것은 하지 않음(E8 · 이슈 #337 을 닫으며 정함) — 보고된 사례가 없는 레포 배치이고, 멈춤 줄이 링크를 사유로 그대로 보인다 |
| 496 | 원자료 기록 파일을 확인한 뒤 읽는 자리(`check_ | …계획이 새 확인기를 금했다 | → 하지 않음(E3 · PR #380) — 받아들인다. 틈을 노리려면 작업 폴더에 쓸 수 있어야 하고 그런 상대는 파일을 직접 고칠 수 있다 |
| 497 | LOST 사유에 `inside_root` 의 절대경로( | …W4 가 사유를 그대로 쓰게 정했다 — 사용자 결정 | → 고침(E3 · PR #380) |
| 498 | 결과물 리뷰 기준 ③ 이 번들 블록 안의 모든 `\uX | …글자와 번들 동작을 함께 바꾸는 일이다 — 사용자 결정 | → 하지 않음(E6 · PR #472) — 일어난 사례가 없다 |
| 499 | 로드맵 잡기 진입 STOP 행에서 §7 사유(길 둘을  | …보이는 동작을 정하는 일이다 — 사용자 결정 | → 고침(E5 · PR #448) |
| 501 | 로드맵 잡기 진입의 §7 판정 가운데 남은 것 — `c | …줄을 「지금 그대로」 로 정했고 펜스가 뒤에서 막는다 | → 겹치는 `check-path` 호출 블록은 고침(E6 · PR #472) · 나머지 셋은 하지 않음(E6) — 일어난 적 없는 갈래의 시험을 더하지 않는다 · 사유 하나로 이미 멈춘다 · 커밋 단계가 같은 검사를 건다 |
| 502 | 앞 PR(F3 둘째 계획)이 남긴 약한 락 다섯과 사유 | …계획 4 가 고친 테스트 파일 밖이라 닿지 않았다 | → 약한 락 ① ② ⑤ 는 고침(E7 · PR #395) · ③ 은 고침(E7 · PR #433) · ④ 는 하지 않음(E7) — 어느 확인인지 정본에 없다 · 사유 낱말을 무는 시험 다섯은 그대로 둠(E7) — 보안 갈래라 글자 그대로 물어도 된다 |
| 503 | 옆 생성기 `team_write.py` 의 `_fram | …과 `raw_source.py` 머리 글을 함께 고친다 | → 하지 않음(E6 · PR #472) — 링크된 seed 를 두 생성기가 다르게 읽는 차이는 알려져 있고 시험이 그 차이를 문다. 작업 트리 밖의 기록 파일은 거절한다 |
| 504 | `agents/coverage-mapper.md` 의  | …두려는 것이다 — 보안 리뷰 묶음을 다시 열지 않는다 | → 고침(E3 · PR #380) |
| 505 | 종료 2 목록 둘(`build_brief_bundle. | …고 skill 은 「표에 없는 코드도 같다」 로 받는다 | → 고침(E6 · PR #472) |
| 506 | 부분 문자열 락의 「자리 옮기기」 변이가 살아남는다 — | …파일 단위 부분 문자열 락의 한계다 | → 고침(E7 · PR #433) — 약한 확인 두 줄을 지웠다 |
| 507 | `test_roadmap_draft_skill.sh`  | …계획 4 이전부터 있던 일이고 계획 밖이다 | → 고침(E7 · PR #433) |

- [ ] **Step 1: 스크립트를 만든다.** `apply_rows.py` — 설계문서에서 §2 앞단 표(`#### 앞단 다시 짜기 설계` 아래)의 행들을 `(줄, 첫 구절, 덧붙이는 글)` 로 읽는다. 옛 문서의 `## 미룸` 표에서 항목 칸에 첫 구절(백틱 뗀 꼴)이 든 행을 찾아 **정확히 하나**일 때만 붙인다(0개 · 둘 이상이면 중단 · 그 행 번호가 설계문서의 줄 번호와 다르면 경고하고 첫 구절을 따른다). 붙이기 전에 단언: 덧붙이는 글에 `|` 없음 · 행의 `split('|')` 이 칸 셋(앞뒤 빈 조각 포함 다섯 조각) · 받는 곳 칸이 `#337`. 읽고 쓰기는 `encoding='utf-8'`, 줄바꿈은 그대로(`newline=''`).
- [ ] **Step 2: 먼저 시험 삼아 돌린다(쓰지 않음).** `python3 -I /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/tmp/i337-e8-plan1/apply_rows.py --dry-run` — Expected: 앞단 29행 모두 「붙임 예정」 · 중단 없음.
- [ ] **Step 3: 앞단 문서에 쓴다.** `python3 -I /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/tmp/i337-e8-plan1/apply_rows.py --front` — Expected: 29행 붙음.
- [ ] **Step 4: 눈으로 한 번 본다.** Run: `git diff --stat -- docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md` — Expected: `29 insertions(+), 29 deletions(-)`(지휘 기록 줄은 Task 4 가 더한다).
- [ ] **Step 5: 커밋한다.** `git add docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md` 후 `git commit -m "docs(spec): 앞단 설계 미룸 표 29행에 이슈 #337 처리 결과를 적는다"`(끝에 Co-Authored-By 줄).

---

### Task 3: 스위치와 상태 자리 설계 — 15행의 이유 칸에 결과 덧붙이기 (AC2 · AC3 · AC4 · AC5)

**Files:**
- Modify: `docs/superpowers/specs/2026-11-18-official-switches-state-design.md` — `## 미룸` 표의 15행(받는 곳이 `#337` 인 10행 + §3 의 다섯 행)
- 손대지 않는 행: 403(`계획 2 — 처리함(868d561a). …` — 이미 처리했다고 적혀 있다)

**Interfaces:**
- Consumes: Task 2 의 `apply_rows.py`(`--switch` 로 이 문서를 고친다).
- 이 표의 받는 곳 칸은 백틱째 `` `#337` `` 이다. 그대로 둔다.
- 401 · 402 · 405 는 `→ 받는 곳을 정하지 않고 둔다(이슈 #337 을 닫으며 정함)`, 399 · 400 은 설계 §3 의 둘째 글로 끝난다(표 아래 마지막 다섯 줄).

| 줄 | 항목 칸 첫 구절 | 고치기 전 이유 칸 끝 | 덧붙인 뒤(이유 칸 끝에 붙는 글) |
|---|---|---|---|
| 404 | 리뷰 범위가 다른 세션 접미의 자기 이름 꼴(`qg-b | …한 번 돌려 봤다). 이 판에서 테스트를 더하지 않는다 | → 고침(E7 · PR #395) |
| 406 | project-init 끄는 길 표의 `disableA | …사용자가 정한 글자다 | → 고침(E6 · PR #472) — `CHANGELOG.md` `[6.0.0]` 의 옛 글자는 이력이라 그대로 둔다 |
| 407 | `plugins/spec-distill/tests/te | …표 밖 확인이라 이 판에서 고치지 않는다 | → 이미 풀려 있었음 — PR #341 이 그 확인 글자를 지웠다 |
| 408 | spec-review 진입 단계의 G1 멈춤 갈래에 복 | …G1 은 계획이 정한 글자라 이 판에서 바꾸지 않는다 | → 하지 않음(E5 · PR #448) — 화면에 낼 글을 정하는 지시를 새로 더하지 않는다 |
| 409 | project-init README 「설치된 Hook」 | …새 글자가 필요해 이 판에서 쓰지 않는다 | → 고침(E5 · PR #448) |
| 410 | 감사 검사 `switches_have_readers`  | …이 판에서 넓히지 않는다 | → 대상이 사라짐 — PR #403 이 plugin-audit 플러그인을 지웠다 |
| 411 | 그 검사의 주석 · 출력 거르기가 첫 낱말 규칙이라 줄 | …이 판에서 고치지 않는다 | → 대상이 사라짐 — PR #403 이 plugin-audit 플러그인을 지웠다 |
| 412 | 감사 검사 `switches_have_readers`  | …둘 다 거짓 gap 쪽(닫힌 쪽)이다 | → 대상이 사라짐 — PR #403 이 plugin-audit 플러그인을 지웠다 |
| 413 | `claude plugin disable` 로 끈 효과 | …손 확인 전이다 | → 하지 않음(E5 · PR #448) — 손으로 확인한 기록이 생기기 전에는 단서 문장을 둔다 |
| 414 | 끄기 변수 표를 읽지 못해 서는 질문도 「끄던 변수가  | …G2)이고 사용자에게 보이는 질문 글이다, 사용자 결정 | → 하지 않음(E6 · PR #472) — 화면 글을 다듬는 일은 그 에픽에서 하지 않았다 |
| 399 | 지휘 기계 상태에서 다시 만들 수 없는 기록(에픽 PR | …옆 로드맵이 지휘 구조와 그 파일들을 다시 짓는다 | → 받는 곳을 정하지 않고 둔다(이슈 #337 을 닫으며 정함) — 지휘자 맥락 경제 로드맵의 글에서 이 일을 받은 자리는 찾지 못했다 |
| 400 | 지휘자의 스위트 대조 사본을 `.claude/workt | …을 만드는 코드와 기계 상태를 옆 로드맵이 다시 짓는다 | → 받는 곳을 정하지 않고 둔다(이슈 #337 을 닫으며 정함) — 지휘자 맥락 경제 로드맵의 글에서 이 일을 받은 자리는 찾지 못했다 |
| 401 | 값을 정하는 변수 21개를 공식 설정 길로 옮길지 | …스크립트에 닿지 않는다. 닿는 길이 생기면 다시 본다 | → 받는 곳을 정하지 않고 둔다(이슈 #337 을 닫으며 정함) |
| 402 | 스크립트만 쓰는 캐시를 데이터 폴더에 두는 코드 | …지금 그런 캐시가 없다. 규칙만 있다 | → 받는 곳을 정하지 않고 둔다(이슈 #337 을 닫으며 정함) |
| 405 | 규칙 락 전반의 부분 문자열 단언 | …레포 전반의 관행이다 | → 받는 곳을 정하지 않고 둔다(이슈 #337 을 닫으며 정함) |

- [ ] **Step 1: 시험 삼아 돌린다.** `python3 -I /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/tmp/i337-e8-plan1/apply_rows.py --dry-run` — Expected: 스위치 15행 「붙임 예정」(403 은 대상 밖).
- [ ] **Step 2: 쓴다.** `python3 -I /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/tmp/i337-e8-plan1/apply_rows.py --switch` — Expected: 15행 붙음. 399 · 400 · 401 · 402 · 405 는 설계문서 §3 의 글을 코드 블록 안 문장 그대로 쓴다(스크립트가 §3 에서 읽는다 — 손으로 적지 않는다).
- [ ] **Step 3: 403행이 그대로인지 본다.** Run: `git diff -U0 -- docs/superpowers/specs/2026-11-18-official-switches-state-design.md | grep -c '^[-+]| 리뷰 범위의 「자기 사본」'` — Expected: `0`.
- [ ] **Step 4: 줄 수를 본다.** Run: `git diff --stat -- docs/superpowers/specs/2026-11-18-official-switches-state-design.md` — Expected: `15 insertions(+), 15 deletions(-)`.
- [ ] **Step 5: 커밋한다.** `git add docs/superpowers/specs/2026-11-18-official-switches-state-design.md` 후 `git commit -m "docs(spec): 스위치 설계 미룸 표 15행에 이슈 #337 처리 결과를 적는다"`(끝에 Co-Authored-By 줄).

---

### Task 4: 두 문서의 `## 지휘 기록` 끝에 줄 하나씩 (AC7)

**Files:**
- Modify: `docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md` · `docs/superpowers/specs/2026-11-18-official-switches-state-design.md` — `## 지휘 기록` 절 맨 끝(그 절의 마지막 `- ` 줄 뒤 · 빈 줄 뒤 `## 판정` 앞)

**Interfaces:**
- 줄의 꼴은 설계 §1 의 인용 블록 그대로다. 앞머리는 `- <YYYY-MM-DD HH:MM> ` — 날짜와 시각만 구현 때 `date '+%Y-%m-%d %H:%M'` 로 채운다. 글은 고치거나 줄이지 않는다.
- 스위치 문서의 줄 끝에는 설계 §1 의 문장 「받는 곳이 이슈 번호도 에픽도 아닌 여섯 행 가운데 다섯에는 받는 곳을 정하지 않고 둔다고 적었고, 이미 처리했다고 적힌 한 행은 그대로 뒀다.」 를, 앞단 문서의 줄 끝에는 「이 표의 받는 곳 칸에 전부터 있던 「옆 로드맵 E5」 는 그 로드맵의 에픽이 아니다.」 를 한 칸 띄워 잇는다.

- [ ] **Step 1: 줄을 만든다.** 일회용 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/tmp/i337-e8-plan1/add_log_line.py` — 설계문서 §1 의 인용 블록(`> - <적는 날 · 시각> …`)에서 줄 하나를 읽고(`> ` 를 뗌), `<적는 날 · 시각>` 을 `date` 값으로 바꿔 `- <값> 이슈 #337 후속 …` 으로 만든다. 문서마다 해당 문장을 잇는다. 단언: 줄에 개행이 없고 `|` 가 없다.
- [ ] **Step 2: 절 맨 끝에 붙인다.** `## 지휘 기록` 아래에서 다음 `## ` 앞의 마지막 `- ` 줄 바로 뒤에 새 줄을 끼운다. 단언: 새 줄 다음이 빈 줄이고 그다음이 `## 판정`.
- [ ] **Step 3: 확인.** Run: `git diff -U0 -- docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md docs/superpowers/specs/2026-11-18-official-switches-state-design.md | grep -c '^+- 20'` — Expected: `2`. 각 문서의 `git diff --stat` 이 `1 insertion(+)`.
- [ ] **Step 4: 커밋한다.** `git add docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md docs/superpowers/specs/2026-11-18-official-switches-state-design.md` 후 `git commit -m "docs(spec): 옛 설계 둘의 지휘 기록에 이슈 #337 닫기 회계 한 줄을 더한다"`(끝에 Co-Authored-By 줄).

---

### Task 5: 표 대조와 달라진 줄 확인 (AC1–AC8 · `2e6610eb#r1.1`)

한 번 돌리는 확인이다. 테스트 파일로 남기지 않는다(설계 Verification Plan 1 · 2).

**Files:**
- 일회용: `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/tmp/i337-e8-plan1/verify.py`(커밋하지 않음)

**Interfaces:**
- Consumes: `check_bundle_coverage.deferred_rows(spec_text) -> list[(항목, 이유, 받는 곳)]`(`plugins/spec-distill/scripts/check_bundle_coverage.py`). 읽기 코드를 새로 쓰지 않는다. `sys.path` 에 `plugins/spec-distill/scripts` 를 넣어 가져온다.
- Produces: `verify.py <옛 문서 경로> <고친 문서 경로> <기대 행 수>` — 위반을 줄마다 출력하고 하나라도 있으면 종료 1, 없으면 `OK` 와 종료 0.

- [ ] **Step 1: 확인을 쓴다.** `verify.py` 가 고치기 전 글은 `git show e3f3d726f:<경로>` 로 읽는다. 단언 넷:
  1. `deferred_rows` 로 두 판을 읽어 행 수 · 항목 칸 · 받는 곳 칸이 같고, 받는 곳이 `#337` 인 행이 앞단 29 · 스위치 10(AC6).
  2. 이유 칸이 달라진 행은 정확히 앞단 29 · 스위치 15 이고(AC1–AC3), 그 행의 이유 칸이 「고치기 전 글 + ` ` + 덧붙이는 글」 이다. 스위치 403행을 포함한 나머지 행은 한 글자도 같다(AC4 · AC5).
  3. **원문 줄 단위 대조**(`2e6610eb#r1.1`) — 두 판을 줄로 나눠 달라진 줄마다 고치기 전 줄을 `|` 로 쪼갰을 때 칸 앞뒤 공백 · 백틱까지 포함해 이유 칸 끝에 붙은 글 말고는 한 글자도 다르지 않다. 달라진 줄 수가 앞단 29 + 1 · 스위치 15 + 1(지휘 기록 줄은 `^- 20` 한 줄이고 두 판의 나머지 줄은 같다 — AC7).
  4. 달라진 파일 목록(`git diff --name-only e3f3d726f HEAD`)이 옛 두 문서 · 이 설계문서 · 이 계획 · `docs/superpowers/roadmaps/` 아래의 로드맵 문서만이다(AC8). `plugins/` · `shared/` · `tools/` 는 0건.
- [ ] **Step 2: 고친 뒤를 돌린다.** `python3 -I /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/tmp/i337-e8-plan1/verify.py` — Expected: 두 문서 모두 `OK`.
- [ ] **Step 3: 일부러 틀리게 해 실패를 본다(양성 대조).** 앞단 문서의 복사본(TMPDIR 안)에서 한 행의 덧붙인 글 한 글자를 바꾸고, 다른 복사본에서 스위치 한 행의 받는 곳 칸의 백틱을 하나 지우고(`deferred_rows` 는 같게 읽는다), 확인이 둘 다 실패하는지 본다. Expected: 둘 다 종료 1. 실패하지 않으면 확인이 틀린 것이다 — 고치고 다시 한다.
- [ ] **Step 4: 결과를 보고 파일에 적는다.** 돌린 명령 · 종료 코드 · 양성 대조 결과를 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E8/impl-verify.md` 에 적는다. 스위트는 돌리지 않는다.

---

### Task 6: PR 본문 초안과 이슈 닫는 댓글 초안 (git 밖 보고 폴더)

**Files:**
- Create(git 밖): `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E8/pr-body-draft.md` · `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E8/issue-close-comment-draft.md`

**Interfaces:**
- 둘 다 로컬 경로(`/Users/…`)와 개인 정보를 싣지 않는다. 레포 경로(`docs/…`)는 싣는다. PR 은 리더가 연다 — 댓글을 올리거나 이슈를 닫지 않는다.

- [ ] **Step 1: PR 본문 초안을 쓴다.** 싣는 것: 무엇을 고쳤나(표 두 곳 · 행 수 44 = 앞단 29 + 스위치 15 · 지휘 기록 두 줄) · 행별 셈(설계 §2 — 고침 14 · 하지 않음 13 · 대상이 사라짐 4 · 이미 풀려 있었음 1 · 섞임 7) · 설계가 새로 정한 처분(495행 둘째 갈래 · 스위치 표의 받는 곳 없는 다섯 행) · 「머지 뒤 할 일 — 이슈 #337 을 닫는 댓글 초안을 사용자에게 확인받고 닫는다」 한 줄 · 설계 리뷰(설계문서 `## 지휘 기록` 의 「설계 리뷰 세 라운드」 줄)와 구현 리뷰(Task 7 보고 파일의 자리)의 결과 자리. `Closes #337` 을 쓰지 않는다. 끝에 `🤖 Generated with [Claude Code](https://claude.com/claude-code)`.
- [ ] **Step 2: 닫는 댓글 초안을 쓴다.** 설계 §7 의 꼴: 한 줄 요약 · 표의 서른아홉 행(셈 · 섞임 풀이 한 줄 「섞임은 한 행 안에서 갈래마다 결과가 다른 행이다 · 두 갈래가 모두 고치지 않고 끝난 한 행은 하지 않음으로 셌다」 · 결과를 적은 표 두 곳의 레포 경로) · 표에 없는 열여섯(설계 §4 표의 「항목 — 결과」 를 C01–C16 한 줄씩, 글은 그 표에서 읽어 온다) · 전체 장부가 있는 곳(설계문서의 레포 경로).
- [ ] **Step 3: 확인한다.** Run: `grep -c '/Users/' /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E8/pr-body-draft.md /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E8/issue-close-comment-draft.md` — Expected: 둘 다 `0`. 댓글 초안의 항목 줄이 열여섯.

---

### Task 7: 마지막 전체 리뷰와 AC 보고 (AC1–AC8 전부)

실행 방식이 고른 마지막 전체 리뷰다(subagent-driven 이면 마지막 whole-branch 리뷰어 · native 면 마지막 fresh 리뷰어).

**Files:**
- Create(git 밖): `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E8/impl-ac-report.md`
- Modify: `docs/superpowers/specs/2026-12-19-issue-337-closing-accounts-design.md` — `## 미룸` 표(리뷰가 미룸 · 빠짐 · 후속으로 미룬 것을 냈을 때만)

- [ ] **Step 1: 리뷰 입력에 AC 목록을 싣는다.** 설계문서 `## Acceptance Criteria` 의 AC1–AC8 을 그대로 싣고, AC 마다 한 줄씩 `AC1: 구현됨 — 근거` 꼴로 보고하게 한다(판정은 구현됨 · 미룸 · 빠짐 중 하나). 하위 agent 에게 보내는 글에는 모델을 이름으로 지정하고 이유 한 줄을 적으며, 위 전체 스위트 잠금 줄과 경로를 그대로 싣는다.
- [ ] **Step 2: 같은 리뷰가 「있는 것 검토」를 묻는다.** 설계문서 `## 있는 것 검토` 가 고른 것(`deferred_rows` 를 그대로 부름 · 이유 칸 덧붙임 방식 · 옛 문서의 `## 지휘 기록` 절 · E4 처분 표를 경로로 가리킴 · `Closes #337` 을 쓰지 않음 · `gh` 를 그대로 씀)을 실제로 썼는지, 같은 것을 다시 만들지 않았는지 묻는다.
- [ ] **Step 3: 보고를 `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E8/impl-ac-report.md` 에 적는다.** 한 줄씩 `ACn: 판정 — 근거`.
- [ ] **Step 4: 미룸 · 빠짐 · 리뷰 후속으로 미룬 것을 설계문서 `## 미룸` 표(항목 · 이유 · 받는 곳)에 올린다.** 없으면 올리지 않는다. 올리면 `git add docs/superpowers/specs/2026-12-19-issue-337-closing-accounts-design.md` 후 커밋한다.
- [ ] **Step 5: PR 을 만들기 전에 구현 대조를 돌려 경고를 사용자에게 보인다.** Run: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-12-19-issue-337-closing-accounts-design.md /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/report/E8/impl-ac-report.md` — Expected: 종료 0, 또는 1(경고) 이면 그 경고를 그대로 사용자에게 보인다.
