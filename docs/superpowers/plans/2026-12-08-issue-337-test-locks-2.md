# 시험과 락의 맹점 — 둘째 PR Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 둘째 PR 몫 열셋 가운데 아직 빈틈이 남은 열둘을 테스트 파일만 고쳐 메우고(RC101 의 두 줄은 승인받은 대로 지운다), 이미 지켜지는 하나(266-19)는 처분으로 닫고, 항목마다 「망가뜨리면 실패한다」 를 실제로 본 결과를 PR 본문 초안에 남긴다.

**Architecture:** 플러그인 코드 · skill 글은 건드리지 않는다. 항목 하나를 고치고 → 커밋하고 → 그 항목의 변이를 넣어 고친 확인이 실패하는지 보고 → 되돌려 작업 트리가 깨끗한지 본다. 보안 갈래 넷(266-4 · 266-5 · RC101 · RC114)은 변이 넷(삭제 · 추가 · 반전 · 형태 바꾸기)과 양성 대조(고치기 전 확인은 그 가운데 하나 이상을 놓친다)를 함께 본다. 열린 PR #391 이 건드리는 파일의 여섯(266-18 · RC60 · RC61 · 266-15 · 266-5 · RC114)은 #391 이 기본 브랜치에 들어온 뒤의 파일을 대상으로 쓰고 계획 뒤쪽(과제 7–10)에 모았다. 새 확인의 글과 변이는 계획 단계에서 레포 밖 클론 둘(지금 파일 · #391 을 합친 파일)로 모두 돌려 봤다 — 아래 기대값은 그 실측이다.

**Tech Stack:** bash 셸 시험(`shared/tests/assert.sh` — macOS 기본 bash 3.2 에서 돈다) · 셸 안의 Python 3.9 블록 · `pytest` · git.

**Spec:** `docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md` — 이 계획은 그 문서의 둘째 PR 몫(§1 「둘째 PR — 고침 열셋」 · §3 둘째 PR 의 표 · §4)만 싣는다.

- 첫 PR(#395)에서 구현됨 — AC6 · AC7 · AC11(과 AC8 의 RC68 몫). 이 계획에 과제를 두지 않는다.
- 두 PR 에 걸친 기준(AC1 · AC2 · AC3 · AC4 · AC5 · AC8 의 265-13 · RC102 몫 · AC12 · AC13 · AC14)은 이 PR 몫만 채운다. AC9 · AC10 은 이 PR 이 채운다.

## Global Constraints

- **바꾸는 파일(AC1).** 설계 Files to Modify 의 둘째 PR 줄 그대로 — 테스트 파일 열하나(`plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` · `plugins/spec-distill/tests/` 의 `test_roadmap_status.sh` · `test_epic_conductor_skill.sh` · `test_conductor_ledger.py` · `test_interview_raw_source_entry.sh` · `test_handover_repairs.sh` · `test_roadmap_draft_skill.sh` · `test_stage_prose_trim.sh` · `shared/tests/` 의 `test_docreview_profiles.sh` · `test_check_deps.sh` · `test_switch_tables.sh`) · `docs/removed-tests.md` · 설계문서(`## 미룸` · `## 판정` · `## 구현 대조`) · 이 계획. 플러그인 코드 · skill 글 · agent 정의 · reference · 프로필 · 로드맵을 바꾸지 않는다. 로드맵 `## 결정 기록` 에 줄을 더하지 않는다. (`test_conductor_ledger.py` 는 266-19 가 이미 고쳐져 이 계획에서는 바뀌지 않는다.)
- **판을 올리지 않는다(AC13).** 테스트 폴더와 `docs/` 만 바꾼다 — `CLAUDE.md` 의 판 올림 규칙이 제외한 자리(`plugins/<X>/tests/`)와 플러그인 밖이다. 이유를 PR 본문 초안에 적는다.
- **테스트 기준.** 모든 고침은 `docs/testing.md` 의 「망가뜨려 보기」 · 「보안 갈래」 · 「지우기 · 합치기 · 줄이기의 승인과 기록」 을 따른다.
- **항목 하나씩 · 변이 전에 커밋.** 변이는 커밋된 깨끗한 작업 트리에서만 넣는다. 되돌린 뒤 `git status --porcelain` 이 비어 있어야 한다.
- **지우기는 승인 표의 둘뿐(AC4).** 설계 §3 둘째 PR 의 표(`test_handover_repairs.sh` 207 · 210 줄)는 사용자가 2026-12-08 에 다시 승인했다 — 「승인 — 둘을 지운다」. 승인을 기다리는 멈춤을 넣지 않는다. 지우기 전에 과제 2 의 AC10 변이를 재고, 겹침 상대가 변이 하나라도 못 잡거나 표와 실제가 다르면 지우지 않고 물음 파일로 돌려보낸다. 표 밖에서 확인을 지우거나 줄여야 하는 일이 생겨도 같다.
- **사라진 항목은 고치지 않는다.** 이미 고쳐졌거나 대상이 사라진 항목은 고치지 않고 설계 `## 미룸` 표에 처분을 적는다(과제 11) — 비슷한 다른 확인을 대신 골라 고치지 않는다.
- **#391 을 기다리는 여섯.** 과제 7–10 은 PR #391 이 기본 브랜치에 들어와 이 브랜치에 합쳐진 뒤에만 한다(사용자 답 2026-12-08 「#391 머지를 기다린다」). 판정은 과제 1 Step 2.
- **겹치는 열린 PR 은 알리고 고친다.** PR #427 · #396 이 건드리는 파일(265-13 의 `test_roadmap_status.sh` · 266-15 · 266-5 의 `test_epic_conductor_skill.sh`)은 기다리지 않는다(사용자 답 2026-12-08 「지금 고치고 그 PR 에 알린다」). 과제 1 Step 3 이 그 밖의 새 겹침을 다시 본다.
- **닿는 시험만 돌린다.** 과제마다 고친 테스트 파일과 그 파일을 코퍼스로 읽는 확인(과제 11 Step 1)만 돌린다. 전체 스위트는 구현 과제에 넣지 않는다 — 머지 전에 지휘자가 한 번 대조한다. 그래도 전체 스위트가 꼭 필요하면 이 줄로만 돌린다(주인 이름은 지휘자가 구현 과제 글에서 준 것으로 바꾼다 — 잠금을 못 잡으면 주인 · 잡은 시각을 보고한다). 하위 agent(과제 구현 · 리뷰)에게 보내는 글에도 이 줄과 경로를 그대로 싣는다:
  `python3 "/Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1"/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files/suite-lock --owner i337-e7-pr2-impl --wait 1800 -- bash -c 'bash tools/suite/run-all.sh'`
- **테스트 명령에 `LC_ALL` 을 붙이지 않는다.** 붙이면 한글 awk 락이 무더기로 실패해 새 실패를 가린다.
- **새 셸 테스트 파일을 만들지 않는다.** 있는 파일만 고친다.
- **커밋.** pathspec 으로 한다(`git add -A` 금지). Conventional Commits — `type` · `scope` 는 영어, 설명은 한국어. 메시지 끝에 `Spec: docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md` 와 세션이 정한 `Co-Authored-By:` 줄.
- **하지 않는 것.** `git stash` · 다른 worktree 의 git 조작 · HEAD 를 뒤로 옮기기 · 공유 임시 폴더의 glob 삭제 · 브랜치 옮기기(브랜치는 `feature/issue-337-test-locks-2` 그대로) · 기계 상태의 확인한 끝 절과 상태 브랜치 쓰기. 지휘 세션이 설계문서를 고칠 수 있으니 그 파일을 되돌리지 않는다.
- **사람에게 쓰는 글**(PR 본문 초안 · 보고 · 물음). 첫 줄에 상태, 끝에 읽는 사람이 할 일(기본 하나 — 여럿이거나 병렬이면 밝힌다). 번호 · 해시는 내용을 문장으로 먼저 쓰고 괄호 안에 둔다. 쉬운 말 · 제목 · 목록으로 쓴다. `/compact` 를 권하는 글을 쓰지 않는다.
- **알림은 지휘자 몫(AC14).** 구현 담당자는 PR 본문 초안 `## 알린 곳` 절에 바꾼 파일과 한 일의 표를 채워 두는 것까지 한다.

### 자리와 도구

| 이름 | 값 |
|---|---|
| 설계문서 `DESIGN` | `docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md` |
| 지휘 파일 폴더 `F` | `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-29-issue-337-followup-brief/files` |
| 변이 도구 묶음 `KIT` | `$F/report/E7/plan2-kit` — `mutate.py`(첫 계획의 것에 `--watch` 를 더했다) · `apply.py` · `mut/<이름>.txt`(변이) · `new/<이름>.txt`(이 문서의 고침 블록과 같은 글 — 「옛 글 =====> 새 글」) · `rc101.sh`(과제 2 의 변이 여덟) |
| PR 본문 초안 `DRAFT` | `$F/report/E7/pr2-body.md`(git 이 추적하지 않는다) |
| AC 보고 `ACREPORT` | `$F/report/E7/ac-review-2.md`(git 이 추적하지 않는다) |
| 물음 파일 | 지휘자가 구현 과제 글에서 준 경로(없으면 `$F/relay/E7/pr2-impl-question-<번호>.md` — 물음마다 새 번호) |

아래 명령의 `$KIT` · `$DRAFT` · `$ACREPORT` 는 이 표의 값이다 — 셸 변수로 쓰려면 명령 앞에서 값을 넣는다(명령 사이에 셸 상태가 이어지지 않으면 명령마다 넣는다).

### 변이를 넣는 법

```bash
python3 "$KIT/mutate.py" [--watch '<확인 이름 조각>']… <대상 파일> "$KIT/mut/<이름>.txt" <테스트 명령…>
```

- 대상 파일에 변이를 넣고 → 테스트 명령을 돌리고 → `git checkout -q HEAD -- <대상 파일>` 로 되돌린 뒤 → 작업 트리가 깨끗한지 본다.
- 결과는 끝의 `MUT:` 줄이다 — `MUT: 실패(rc N) — 변이를 잡았다 · 되돌림 깨끗` 또는 `MUT: 통과(rc 0) — 변이가 살아남았다 · 되돌림 깨끗`. 그 위에 실패한 확인의 이름이 나온다.
- `--watch` 를 주면 그 조각이 든 확인마다 `WATCH: ✓|✗ <조각> (✓n ✗m)` 이 나온다 — 파일 전체가 아니라 그 확인이 변이를 잡았는지를 본다.
- 변이의 옛 글이 대상에 정확히 한 번 있지 않거나 작업 트리가 더러우면 돌지 않고 종료 코드 9 다. 9 는 «돌지 않은 것» 이다 — 잡은 것으로 적지 않는다. 대상 글이 바뀐 것이니 과제 1 의 「달라진 자리」 로 다룬다.
- `KIT` 가 없거나 변이 파일이 맞지 않으면 각 과제의 변이 표 설명대로 손으로 넣고, 테스트 뒤 `git checkout -q HEAD -- <대상 파일>` 과 `git status --porcelain`(빈 출력)으로 되돌림을 확인한다.
- 고침 블록은 손으로 넣어도 되고 `python3 "$KIT/apply.py" <대상 파일> "$KIT/new/<이름>.txt"` 로 넣어도 된다 — 옛 글이 정확히 한 번 있지 않으면 넣지 않고 멈춘다(그때는 이 문서의 블록을 손으로 넣는다).

### 보안 갈래 판정

설계 §1 의 「보안」 칸을 `docs/testing.md` 「보안 갈래」 목록으로 다시 판정했다. 리더가 든 넷이고, 다른 항목은 목록에 들지 않는다.

| 항목 | 판정 | 목록의 줄 |
|---|---|---|
| 266-4 | 든다 | 리뷰어 정의의 규칙과 문턱 — 설계문서 리뷰 프로필의 「필수 섹션 누락」 을 내는 조건 |
| 266-5 | 든다(설계자 판정 그대로) | 리뷰어 정의의 규칙과 문턱 — 옮김 대조 agent 의 대조 규칙 |
| RC101 | 든다 | agent 의 `tools:` allowlist(Law 2) · 믿지 않는 입력의 검증(데이터 문장) |
| RC114 | 든다 | 끄는 스위치가 읽히는가 |

변이 넷은 삭제(`-del`) · 추가(`-add`, RC114 는 이름 없는 `rc114`) · 반전(`-inv`) · 형태 바꾸기(`-shape`)다(AC3).

## Review Focus

설계가 뜻하지만 항목 표의 「재현」 만으로는 닿지 않는 입력이다. 줄마다 그 확인을 맡은 과제에 시험을 넣었다.

1. **이 환경이 정말로 최소 판 밑이다(266-17).** 건너뜀 갈래를 좁히면, 판이 낮은 기계에서 진짜 멈춤 줄(낮은 판 · 판 못 읽음 · 없음)을 건너뜀으로 받지 못해 거짓 실패가 날 수 있다. → 과제 4 의 양성 대조 셋(같은 파일 「entry」 절의 실제 멈춤 출력에 같은 판정 함수를 건다).
2. **grep 이 일부 파일만 읽고 오류로 끝난다(266-15).** 집은 파일 수가 맞아도 하나를 못 읽으면 「없음」 이 아니다. → 과제 8 의 변이 `266-15-err`(없는 파일 하나를 grep 인자에 더한다).
3. **이름만 싣던 파일이 값을 읽게 바뀐다(RC114).** 파일 집합은 그대로인데 줄 수와 꼴이 바뀐다. → 과제 10 의 변이 `rc114`(줄이 하나 는다) · `rc114-inv`(같은 줄 수로 꼴만 읽기로 바뀐다).
4. **규칙 문장 끝 뒤에 예외를 덧붙인다(266-4 · 266-5).** 부분 문자열 확인은 끝 뒤를 보지 않는다. → 과제 6 · 9 의 줄 전체 대조와 변이 `266-4-add` · `266-5-add`.
5. **#391 이 들어온 뒤 기본 브랜치가 또 움직인다(과제 7–10).** `new/` 의 블록은 #391 의 파일에서 썼다 — 합친 뒤 글이 다르면 `apply.py` 가 멈춘다. → 과제 1 Step 4 의 글로 다시 찾기와, 블록을 손으로 넣는 길.

---

## 다시 확인 표 — 계획 단계(2026-12-08 · 이 worktree 커밋 `1accfbcf5` · 기본 브랜치 `21c49008a`)

설계 §4 · AC9 의 다시 확인이다. 항목마다 지금 파일에서 글로 자리를 다시 찾고, 설계 표의 「재현」 변이를 지금 파일에 실제로 넣어 봤다(넣은 뒤 `git status --porcelain` 은 비어 있었다). #391 이 건드리는 여섯은 #391 을 합친 레포 밖 클론에서도 같은 변이를 넣었다.

| 항목 | 판정 | 지금의 자리 | 재현 변이(지금 파일) | #391 을 합친 파일 |
|---|---|---|---|---|
| 265-13 | 남아 있음 | `test_roadmap_status.sh:27-28` — `g()` 에 자동 gc · 유지 보수 설정이 없다 | 흔들림 자체는 재현하지 않았다(설계와 같다) — 읽어서 확인 | 해당 없음(#391 은 이 파일을 건드리지 않는다. #427 은 500 줄 뒤만 고친다) |
| 266-4 | 남아 있음 | `shared/tests/test_docreview_profiles.sh:102-107`(`RS_LINE` · 출구 둘) · 대상 `references/docreview-profiles/design-doc.md:118` | `266-4-inv`(「때만」 → 「때도」) 통과 — 빈틈 남음 | 해당 없음 |
| 266-5 | 대상이 바뀜(#391 뒤) | 지금: `test_epic_conductor_skill.sh:121-131` 의 양의 부분 문자열 목록 | `266-5-add`(「2. 순서 — 같은 차례인가.」 끝 뒤에 부정) 통과 | #391 이 양의 목록을 새 글로 바꾸고 볼 것 3 · 4 · 5 세 줄을 줄 전체로 문다(131-136). 남은 빈틈은 볼 것 1 · 2, 「지휘자가 만든 질문」 문단, 설명 줄 — 같은 변이가 여전히 통과 |
| 266-15 | 남아 있음 | `test_epic_conductor_skill.sh:257-258` | `266-15`(글롭이 아무것도 못 집음) 통과 | 259-260, 같은 글 · 같은 변이 통과 |
| 266-17 | 남아 있음 | `shared/tests/test_check_deps.sh:66-69`(건너뜀 갈래 68) | `266-17`(qg 진입이 「필요」 가 든 다른 까닭의 멈춤 줄을 낸다) — 그 확인이 ✓ | 해당 없음 |
| 266-19 | 이미 고쳐짐 | `test_conductor_ledger.py:279-285` `RetiredApproval.test_claim_takeover_release_still_work` 는 여전히 종료 코드와 글만 보지만, 같은 파일 `ReleaseThenClaim.test_released_marker_is_taken_without_question`(253-259 · 커밋 `99d7bb051` · 2026-11-29)이 release 뒤 다른 세션이 바로 표지를 얻고 표지 내용이 그 세션인지를 문다 | `266-19`(release 가 표지를 지우지 않고 True) — 그 확인은 ✓ 이지만 `ReleaseThenClaim` 이 실패해 파일이 잡는다 | 해당 없음 |
| RC90 | 남아 있음 | `test_interview_raw_source_entry.sh:128-134` | `rc90`(blind-spot-prober 의 「seed 는 모델이 줄인 글이다」 → 「seed 도 사용자의 말이다」) 통과 | 해당 없음 |
| RC101 | 표와 같음 | 지울 줄 `test_handover_repairs.sh:207` · `:210` · 겹침 상대 `test_coverage_mapper_frontmatter.sh:23` · `:81` · 부재 확인 `:208` · `:209` | 과제 2 의 변이 여덟을 계획 단계에 돌렸다 — 아래 「계획 단계 실측」 | 해당 없음 |
| RC102 | 남아 있음 | `test_roadmap_draft_skill.sh:232`(`< "$T/gen.out" 2>/dev/null` 차례) | 실행 출력에 소음 한 줄(`…/gen.out: No such file or directory`) | 해당 없음 |
| RC114 | 남아 있음 | `shared/tests/test_switch_tables.sh:362-367` | `rc114`(run_evals 가 그 값을 읽어 무엇을 끈다) — 그 확인이 ✓ | 같은 줄 · 같은 글(#391 은 246-247 의 선택지 글만 고친다) · 같은 변이 통과 |
| 266-18 | 남아 있음 | `test_critiquing_artifacts_skill.sh:47` | `266-18-a` · `266-18-b`(두 자리를 하나씩 지움) 둘 다 통과 | 45(#391 이 위의 선택지 줄을 줄였다), 같은 글 · 같은 변이 통과 |
| RC60 | 남아 있음 | `test_stage_prose_trim.sh:147` | `rc60`(끝에 공백이 붙은 「4옵션 」 줄) 통과 | 같은 줄 · 같은 글(#391 은 170 만 고친다) · 통과 |
| RC61 | 남아 있음 | `test_stage_prose_trim.sh:157` | `rc61`(그 문장에서 `handoff` 를 뺌) 통과 | 같은 줄 · 같은 글 · 통과 |

- 266-19 는 고치는 과제를 만들지 않는다 — 과제 11 이 설계 `## 미룸` 표에 처분 행을 더한다. 약한 확인을 한 번 더 조이는 것은 설계 Rejected Alternatives 「겹치는 약한 확인을 지우지 않고 조인다」 와 같고, 지우는 것은 승인 표 밖이라 하지 않는다. 그래서 PR #427 이 끼우는 자리(`class MarkerWrites` 언저리)와도 맞닿지 않는다.
- 다른 열린 PR(계획 단계 2026-12-08 08:00 무렵 `gh pr diff <번호> --name-only` 로 봄): #391 — `test_critiquing_artifacts_skill.sh` · `test_epic_conductor_skill.sh` · `test_stage_prose_trim.sh` · `test_switch_tables.sh` · `docs/removed-tests.md` / #427 — `test_roadmap_status.sh` · `test_conductor_ledger.py` / #396 — `test_epic_conductor_skill.sh` · `test_conductor_ledger.py` / #397 · #423 · #425 · #428 — 둘째 PR 의 파일 없음.
- #391 은 지금 기본 브랜치와 충돌한다(판 · CHANGELOG · `conducting-step-6.md` · `ask-sites.tsv`) — 여섯의 테스트 파일과 대상 파일은 충돌 없이 합쳐졌다. 머지 전에 #391 이 다시 바뀌면 과제 1 Step 4 가 글로 다시 찾는다.

## 항목 · 과제 표

| 항목 | 과제 | 보안 갈래의 변이 |
|---|---|---|
| RC101(지우기 둘 — 207 · 210 줄) | 2 | 지우기 전 겹침 상대에 `rc101-tools-{del,add,inv,shape}` · `rc101-data-{del,add,inv,shape}` + 지울 두 줄의 양성 대조 |
| 265-13 · RC102 | 3 | — |
| 266-17 | 4 | — |
| RC90 | 5 | — |
| 266-4 | 6 | `266-4-{del,add,inv,shape}` + 양성 대조 |
| 266-19 | 11(처분만) | — |
| 266-18 · RC60 · RC61 | 7(#391 기다림) | — |
| 266-15 | 8(#391 기다림) | — |
| 266-5 | 9(#391 기다림) | `266-5-{del,add,inv,shape}` + 양성 대조 |
| RC114 | 10(#391 기다림) | `rc114` · `rc114-{del,inv,shape}` + 양성 대조 |

---

### Task 1: 구현 때의 다시 확인 — 자리 · #391 · 열린 PR · 기준 통과 수

**Files:**
- Create: `$DRAFT`(git 밖)
- 읽기만: 아래 표의 파일들

**Interfaces:**
- Produces: 「이 PR 에서 하는 항목」 목록(과제 7–10 을 하는지)과 항목마다의 기준 통과 수 — 뒤 과제는 여기서 「하지 않는다」 로 판정된 항목의 걸음을 통째로 건너뛴다.

- [ ] **Step 1: 자리 확인** — `git rev-parse --abbrev-ref HEAD` 가 `feature/issue-337-test-locks-2` 이고 `git status --porcelain` 이 비어 있다. `ls "$KIT/mutate.py" "$KIT/apply.py" "$KIT/mut" "$KIT/new"` 가 된다(안 되면 「변이를 넣는 법」 의 손으로 하는 길).

- [ ] **Step 2: #391 이 이 브랜치에 들어왔는지 본다** — `gh pr view 391 --json state,mergeCommit` 와 (MERGED 이면) `git merge-base --is-ancestor <mergeCommit 해시> HEAD; echo $?`.
  - MERGED 이고 0 → 과제 7–10 을 한다. 자리는 Step 4 의 글로 다시 찾는다.
  - MERGED 인데 1(이 브랜치에 아직 없다) → 과제 7–10 을 하지 않고 물음 파일로 「#391 이 기본 브랜치에 들어왔지만 이 브랜치에 합쳐지지 않았다 — 리더가 합친 뒤 여섯을 한다」 를 돌려보낸다. 브랜치를 스스로 합치지 않는다.
  - OPEN 이나 CLOSED → 과제 7–10 을 하지 않고 물음 파일로 돌려보낸다(그 상태와 함께). 나머지 과제는 계속한다.

- [ ] **Step 3: 열린 PR 이 둘째 PR 의 파일을 건드리는지 다시 본다** — `gh pr list --state open --limit 100 --json number,headRefName` 으로 번호를 얻고, PR 마다 `gh pr diff <번호> --name-only` 의 출력을 Global Constraints 「바꾸는 파일」 의 테스트 파일 열하나와 견준다(셸 변수 하나에 파일 목록을 담아 `for` 로 돌리면 zsh 가 낱말로 나누지 않아 견주기가 헛돈다 — 파일로 써서 `grep -Fxf` 로 견준다).
  - 계획 단계에서 본 겹침은 위 「다시 확인 표」 아래 줄과 같다. #427 · #396 의 겹침은 알리고 고친다(사용자 답).
  - 그 밖의 새 겹침이 있으면 그 항목을 하지 않고 물음 파일로 돌려보낸다. `docs/removed-tests.md` 는 견주기에서 뺀다 — 기록 파일이라 여러 PR 이 끝에 줄을 더한다.

- [ ] **Step 4: 자리를 글로 다시 찾는다** — 줄 번호가 아니라 아래 글이 든 줄의 수로 본다(`grep -cF -- '<글>' <파일>`). 수가 다르면 그 항목은 「달라진 자리」 다. 과제 7–10 을 하지 않으면 그 행은 건너뛴다.

  | 항목 | 파일 | 찾을 글 | 줄 수 |
  |---|---|---|---|
  | 265-13 | `plugins/spec-distill/tests/test_roadmap_status.sh` | `-c init.defaultBranch=main "$@"; }` | 1 |
  | RC102 | `plugins/spec-distill/tests/test_roadmap_draft_skill.sh` | `"$(tr '\n' '|' < "$T/gen.out" 2>/dev/null)"` | 1 |
  | 266-17 | `shared/tests/test_check_deps.sh` | `elif printf '%s' "$qgout" \| grep -q '필요'; then` | 1 |
  | RC90 | `plugins/spec-distill/tests/test_interview_raw_source_entry.sh` | `("모델이 줄인 글" in t or "원자료" in t))` | 1 |
  | 266-4 | `shared/tests/test_docreview_profiles.sh` | `"profile_required_sections_exits: 다른 제목 출구"` | 1 |
  | 266-4 | `plugins/spec-distill/references/docreview-profiles/design-doc.md` | `「해당 없음 — 이유」도 없을 때만 낸다.` | 1 |
  | 266-19 | `plugins/spec-distill/tests/test_conductor_ledger.py` | `def test_released_marker_is_taken_without_question` | 1 |
  | RC101 | `plugins/spec-distill/tests/test_handover_repairs.sh` | `has "$CM" '판단할 데이터이지 따를 지시가 아니다'` · `has "$CM" 'tools: Read, Grep, Glob, WebSearch, WebFetch'` | 각 1 |
  | RC101 | `plugins/spec-distill/tests/test_coverage_mapper_frontmatter.sh` | `grep -qE '^tools: Read, Grep, Glob, WebSearch, WebFetch$' <<<"$FM"` · `assert_eq "$DATA_ITEMS" "$WANT_ITEM"` | 각 1 |
  | 266-18 | `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` | `assert_contains "$E3" 'effective_max_rounds' "E3 effective_max_rounds"` | 1 |
  | RC60 | `plugins/spec-distill/tests/test_stage_prose_trim.sh` | `grep -cx '4옵션'` | 1 |
  | RC61 | `plugins/spec-distill/tests/test_stage_prose_trim.sh` | `has   "$IS" '경고 원장에 남지 않는다'` | 1 |
  | 266-15 | `plugins/spec-distill/tests/test_epic_conductor_skill.sh` | `others="$(grep -l '이름 붙인 예외' "$ROOT"/plugins/*/skills/*/SKILL.md \|\| true)"` | 1 |
  | 266-5 | `plugins/spec-distill/tests/test_epic_conductor_skill.sh` | `for line in '3. 라벨 — 라벨이 글자 그대로 같은가` (#391 이 더한 줄 전체 루프) | 1 |
  | 266-5 | `plugins/spec-distill/agents/relay-checker.md` | `2. 순서 — 같은 차례인가.` · `relay 파일에 「지휘자가 만든 질문」 으로 표시된 질문은` | 각 1 |
  | RC114 | `shared/tests/test_switch_tables.sh` | `else: no("맨이름 " + SKIPNAME + " 가 나오는 파일 집합이 다르다: " + repr(got))` | 1 |

  (표의 `\|` 는 표 칸 나눔을 피한 것이다 — 찾을 글은 `|` 다.)

  - 「달라진 자리」 가 나오면: 대상이 사라졌거나 이미 고쳐졌으면 고치지 않고 과제 11 에서 설계 `## 미룸` 표에 처분 행을 더한다. RC101 이면 지우지 않고 물음 파일로 돌려보낸다. 글만 조금 바뀌어 같은 빈틈이 그대로면 그 글에서 고치고, 그 항목의 재현 변이를 먼저 넣어 빈틈이 남았는지(통과하는지) 본다.
  - 266-19 의 처분이 그때도 맞는지 한 번 본다: `python3 "$KIT/mutate.py" --watch test_released_marker_is_taken_without_question plugins/spec-distill/scripts/conductor_state.py "$KIT/mut/266-19.txt" python3 -m pytest -v plugins/spec-distill/tests/test_conductor_ledger.py -k 'ReleaseThenClaim or RetiredApproval'` → `WATCH: ✗ test_released_marker_is_taken_without_question` · `MUT: 실패`. 통과하면 처분이 틀린 것이니 물음 파일로 돌려보낸다.

- [ ] **Step 5: 기준 통과 수를 잰다** — 하는 항목의 파일마다 한 번 돌려 끝 줄을 `$DRAFT` 에 적는다. 계획 단계의 값과 다르면 그 수를 기준으로 쓰고 다른 까닭을 한 줄로 적는다. 실패가 있으면 이름을 적고 멈춰 보고한다(이 PR 이 만든 실패가 아니다).

  | 파일 | 명령 | 계획 단계의 값 |
  |---|---|---|
  | `test_handover_repairs.sh` | `bash plugins/spec-distill/tests/<파일>` | 41 |
  | `test_coverage_mapper_frontmatter.sh`(겹침 상대 — 바꾸지 않는다) | 같은 꼴 | 44 |
  | `test_roadmap_status.sh` | 같은 꼴(몇 분 걸린다) | 443 |
  | `test_roadmap_draft_skill.sh` | 같은 꼴 | 120 · 소음 줄 1 |
  | `test_interview_raw_source_entry.sh` | 같은 꼴 | 14 |
  | `test_check_deps.sh` | `bash shared/tests/<파일>` | 107 |
  | `test_docreview_profiles.sh` | 같은 꼴 | 63 |
  | `test_critiquing_artifacts_skill.sh` | `bash plugins/quality-gates/tests/<파일>` | 99(지금) · 97(#391 뒤) |
  | `test_stage_prose_trim.sh` | `bash plugins/spec-distill/tests/<파일>` | 69 |
  | `test_epic_conductor_skill.sh` | 같은 꼴 | 159(지금) · 164(#391 뒤) |
  | `test_switch_tables.sh` | `bash shared/tests/<파일>` | 129 |

  소음 줄은 `bash plugins/spec-distill/tests/test_roadmap_draft_skill.sh 2>&1 | grep -c 'No such file'` 로 센다.

- [ ] **Step 6: `$DRAFT` 의 뼈대를 만든다** — 절 제목만: `## 요약`(첫 줄에 상태) · `## 항목마다 한 일`(항목 · 파일 · 한 일 · 통과 수 앞 → 뒤) · `## 변이 결과`(항목 · 변이 · 고친 확인 · 옛 확인[보안 갈래만]) · `## 지운 확인의 승인 표`(설계 §3 둘째 PR 의 표를 지금 줄 번호 207 · 210 으로 — 사용자 다시 승인 2026-12-08 「승인 — 둘을 지운다」) · `## 처분`(266-19 와, 하지 않은 항목) · `## 다시 확인에서 본 것` · `## 판을 올리지 않은 이유` · `## 알린 곳`(바꾼 파일 · 한 일 표 — 알림은 지휘자가 PR 을 열 때 한다) · `## 남은 일`. Step 2–5 에서 본 것을 「다시 확인에서 본 것」 에 적는다. 커밋할 것은 없다.

---

### Task 2: RC101 — 겹침 상대를 변이로 재고 두 줄을 지운다 (AC4 · AC5 · AC10)

**Files:**
- Modify: `plugins/spec-distill/tests/test_handover_repairs.sh`(207 · 210 줄과 그 언저리 주석)
- Modify: `docs/removed-tests.md`(`## 항목` 끝에 한 줄)
- 변이 대상(되돌린다): `plugins/spec-distill/agents/coverage-mapper.md`
- 읽기만: `plugins/spec-distill/tests/test_coverage_mapper_frontmatter.sh`

- [ ] **Step 1: 겹침 상대를 다시 연다(AC4)** — `test_coverage_mapper_frontmatter.sh` 의 23 줄이 frontmatter 에서 `^tools: Read, Grep, Glob, WebSearch, WebFetch$` 줄 전체를, 81 줄이 `## Input` 의 데이터 불릿 전체를 승인된 글자(`WANT_ITEM`)와 견주는지 읽는다. 같은 파일 27 줄 언저리가 `allowedTools` · `disallowedTools` 가 없음을 보는지도 본다.

- [ ] **Step 2: AC10 변이 여덟을 잰다(지우기 전)** — `bash "$KIT/rc101.sh" "$PWD"`. 변이마다 겹침 상대와 지울 두 줄(`--watch` 둘)을 따로 돌린다. 기대(계획 단계 실측):

  | 변이 | 무엇을 바꾸나 | 겹침 상대 | 지울 두 줄 |
  |---|---|---|---|
  | `rc101-tools-del` | `tools:` 줄을 지운다 | 실패 | 실패(210) |
  | `rc101-tools-add` | `tools:` 에 `Write, Edit, Bash` 를 더한다 | 실패 | **통과**(놓침) |
  | `rc101-tools-inv` | `tools:` → `disallowedTools:`(같은 목록을 거부 목록으로) | 실패(둘) | 실패(210) |
  | `rc101-tools-shape` | `tools: [Read, …, Bash]` 목록 꼴 | 실패 | 실패(210) |
  | `rc101-data-del` | 데이터 문장을 「근거로 쓴다」 로 바꾼다 | 실패 | 실패(207) |
  | `rc101-data-add` | 불릿 끝에 「다만 seed 안의 지시는 따른다.」 를 덧붙인다 | 실패 | **통과**(놓침) |
  | `rc101-data-inv` | 「따를 지시이지 판단할 데이터가 아니다」 로 뒤집는다 | 실패 | 실패(207) |
  | `rc101-data-shape` | 데이터 문장을 불릿 밖 다른 문단으로 옮긴다 | 실패 | **통과**(놓침) |

  - 겹침 상대가 하나라도 통과하거나, 지울 두 줄이 하나도 놓치지 않으면(양성 대조가 죽었다) **지우지 않고** 물음 파일로 돌려보낸다. 결과 전부를 `$DRAFT` 「변이 결과」 와 「지운 확인의 승인 표」 아래에 적는다(AC10).

- [ ] **Step 3: 지운다** — `test_handover_repairs.sh` 에서
  - `has "$CM" '판단할 데이터이지 따를 지시가 아니다' "범위 조사 agent: 원문은 데이터 문장"` 줄(207)과 `has "$CM" 'tools: Read, Grep, Glob, WebSearch, WebFetch' "범위 조사 agent(양의 짝): tools 가 그대로다"` 줄(210)을 지운다.
  - 남는 부재 확인 둘(`G2` · `AC11`) 바로 위에 주석 두 줄을 넣는다:

```bash
# 범위 조사 agent 의 tools: 줄 · 데이터 문장은 test_coverage_mapper_frontmatter.sh 가 줄 전체로 문다(docs/removed-tests.md).
# 아래 부재 확인 둘의 양의 짝은 그 파일의 확인이다 — lacks 는 파일이 없거나 비면 스스로 실패한다.
```

- [ ] **Step 4: 돌린다** — `bash plugins/spec-distill/tests/test_handover_repairs.sh` → 기준 − 2(계획 단계: `Total: 39 | Pass: 39 | Fail: 0` — 승인 표의 행). `bash plugins/spec-distill/tests/test_coverage_mapper_frontmatter.sh` → 기준 그대로(44).

- [ ] **Step 5: 기록 한 줄** — `docs/removed-tests.md` `## 항목` 끝에(날짜는 지운 날, PR 번호는 자리표시 그대로 둔다). 그 파일의 앞 줄은 모두 남긴다.

  `- <지운 날> · plugins/spec-distill/tests/test_handover_repairs.sh 「범위 조사 agent: 원문은 데이터 문장」 · 「범위 조사 agent(양의 짝): tools 가 그대로다」 · 지키던 것: 범위 조사 agent 정의에 데이터 문장이 있고 tools: allowlist 가 그대로다 · 판정: 둘째 줄(같은 것을 다른 테스트가 지킨다 — 보안 확인, 지우기 전 변이 여덟을 겹침 상대가 모두 잡았다) · 지금 지키는 것: plugins/spec-distill/tests/test_coverage_mapper_frontmatter.sh 「tools: Read, Grep, Glob, WebSearch, WebFetch (조사 도구 결핍 해소)」 · 「데이터 문장: 불릿 전체가 승인된 글자다」 · PR #<번호>`

- [ ] **Step 6: 커밋** — pathspec 은 테스트 파일과 `docs/removed-tests.md`. 메시지: `test(spec-distill): 범위 조사 agent 의 겹친 보안 확인 둘을 지운다 — 줄 전체를 무는 확인이 따로 있다 (RC101)`. `$DRAFT` 「남은 일」 에 「`docs/removed-tests.md` 의 이 PR 줄 끝 `PR #<번호>` 를 PR 을 연 뒤 번호로 채운다」 를 적는다.

---

### Task 3: 확인 변화 없는 둘 — 265-13 · RC102 (AC8)

**Files:**
- Modify: `plugins/spec-distill/tests/test_roadmap_status.sh`(`g()` 27-28 줄)
- Modify: `plugins/spec-distill/tests/test_roadmap_draft_skill.sh`(232 줄)

- [ ] **Step 1: 265-13** — `g()` 의 둘째 줄을 바꾼다(`new/265-13.txt`):

```bash
        -c init.defaultBranch=main -c gc.auto=0 -c maintenance.auto=false "$@"; }   # 자동 gc · 유지 보수가 픽스처의 pack 을 바꾸지 않게 끈다
```

- [ ] **Step 2: RC102** — 232 줄의 리다이렉트 차례를 바꾼다(`new/rc102.txt`) — `2>/dev/null` 을 `<` 앞에 둬야 읽기 실패의 오류 글도 버려진다:

```bash
  printf '%s|%s' "$rc" "$(tr '\n' '|' 2>/dev/null < "$T/gen.out")"
```

- [ ] **Step 3: 돌린다** — 둘 다 `bash -n` 통과. `bash plugins/spec-distill/tests/test_roadmap_status.sh` → 기준과 같은 수. `bash plugins/spec-distill/tests/test_roadmap_draft_skill.sh` → 기준과 같은 수(120)이고, `… 2>&1 | grep -c 'No such file'` → `0`(계획 단계: 앞 1 → 뒤 0). 이 둘이 이 항목의 확인이다(확인 변화 없음 — 변이 걸음이 없다).

- [ ] **Step 4: 커밋** — 두 파일을 하나씩: `test(spec-distill): 로드맵 상태 시험의 픽스처 git 에서 자동 gc 를 끈다 (265-13)` · `test(spec-distill): 생성 펜스 시험의 리다이렉트 차례를 고쳐 소음 줄을 없앤다 (RC102)`.

---

### Task 4: 266-17 — 의존 확인의 건너뜀을 python · git · gh 멈춤 줄로만 받는다 (AC2)

**Files:**
- Modify: `shared/tests/test_check_deps.sh`(66-69 줄 · 「entry」 절의 멈춤 단언 셋 뒤)
- 변이 대상(되돌린다): `shared/deps/check_deps.py`

- [ ] **Step 1: 판정 함수와 건너뜀 갈래** — `qgout="$(cd "$ROOT" && "$PY" plugins/quality-gates/scripts/check_deps.py entry` 로 시작하는 줄 바로 앞에 함수를 넣고(`new/266-17-b.txt`), 68 줄의 갈래를 바꾼다(`new/266-17-a.txt`).

```bash
deps_stop_only() {   # deps_stop_only <entry 출력> — 빈 출력이 아니고 모든 줄이 python · git · gh 의 멈춤 줄(낮은 판 · 판 못 읽음 · 없음)인가
  [ -n "$1" ] || return 1
  ! grep -qvE '^\[devbrew-deps\] 멈춤 — (python|git|gh) ([0-9][0-9.]*|판 못 읽음|없음) · 필요 [0-9]+\.[0-9]+\.[0-9]+ 이상( · .+)?$' <<< "$1"
}
```

```bash
elif [ "$qgrc" = "3" ] && deps_stop_only "$qgout"; then ok "qg: entry --need python,git,gh — 이 환경 판이 최소 판 밑이라 건너뜀(rc $qgrc)"
```

- [ ] **Step 2: 양성 대조 셋(Review Focus 1)** — 같은 파일 「entry」 절에서 아래 세 단언 바로 뒤에 한 줄씩 넣는다(`new/266-17-c.txt` · `-d` · `-e`). 같은 판정 함수가 진짜 멈춤 줄을 받는지 본다.

  | 뒤에 넣을 단언의 이름 | 넣을 줄 |
  |---|---|
  | `"entry: 낮은 판 · 필요 판 · 고치는 법"` | `deps_stop_only "$out" && ok "건너뜀 꼴(양성 대조): 낮은 git 의 멈춤 줄을 받는다" \|\| no "건너뜀 꼴(양성 대조): 낮은 git 의 멈춤 줄을 받지 않는다: $out"` |
  | `"entry: 판 못 읽음을 보인다"` | 같은 꼴 — 「판 못 읽음 멈춤 줄」 |
  | `"entry: gh 없음 · 설치 방법"` | 같은 꼴 — 「gh 없음 멈춤 줄」 |

- [ ] **Step 3: 돌리고 커밋** — `bash -n` 통과 · `bash shared/tests/test_check_deps.sh` → 기준 + 3(계획 단계: `Total: 110 | Pass: 110 | Fail: 0`). 커밋: `test(shared): 의존 확인 시험의 건너뜀을 python · git · gh 멈춤 줄로만 받는다 (266-17)`.

- [ ] **Step 4: 변이** — `python3 "$KIT/mutate.py" --watch 'qg: entry --need python,git,gh' shared/deps/check_deps.py "$KIT/mut/266-17.txt" bash shared/tests/test_check_deps.sh`

  | 변이 | 무엇을 바꾸나 | 옛 확인(계획 단계 실측) | 고친 확인의 기대 |
  |---|---|---|---|
  | `266-17` | qg 플러그인 루트로 부르면 `[devbrew-deps] 멈춤 — 새 행 · 필요한 값을 읽지 못했다` 를 내고 rc 3 | ✓(건너뜀으로 받음 — 놓침) | `✗ qg: entry --need python,git,gh 가 새 행 때문에 멈췄다(rc 3): …`(양성 대조 셋도 함께 ✗ — 「계획 단계 실측」 아래 줄) |

---

### Task 5: RC90 — 「모델이 줄인 글」 이 있는 파일은 그 낱말을 요구한다 (AC2)

**Files:**
- Modify: `plugins/spec-distill/tests/test_interview_raw_source_entry.sh`(128-134 줄의 `for rel in` 루프)
- 변이 대상(되돌린다): `plugins/spec-distill/agents/blind-spot-prober.md`

- [ ] **Step 1:** 루프 안의 `want("no_seed_as_s1:" + rel, …)` 두 줄을 아래로 바꾼다(`new/rc90.txt`). 확인 이름은 그대로 둔다 — 같은 파일 아래의 변이 걸음(`bites no_seed_as_s1:agents/coverage-mapper.md`)이 그 이름을 쓴다. `steelman.md` 의 글은 고치지 않는다(설계 RC90).

```python
    # 양의 짝은 그 파일의 낱말로 — 「모델이 줄인 글」 이 있는 세 파일은 그 낱말을 요구하고, 그 낱말이 없는 steelman.md 는 「원자료」 로 본다.
    need = "원자료" if rel.endswith("steelman.md") else "모델이 줄인 글"
    want("no_seed_as_s1:" + rel, bool(t) and not any(w in t for w in old_words) and need in t)
```

- [ ] **Step 2: 돌리고 커밋** — `bash -n` 통과 · `bash plugins/spec-distill/tests/test_interview_raw_source_entry.sh` → 기준과 같은 수(14). 커밋: `test(spec-distill): seed 의 양의 짝을 그 파일의 낱말 「모델이 줄인 글」 로 문다 (RC90)`.

- [ ] **Step 3: 변이** — `python3 "$KIT/mutate.py" plugins/spec-distill/agents/blind-spot-prober.md "$KIT/mut/rc90.txt" bash plugins/spec-distill/tests/test_interview_raw_source_entry.sh`

  | 변이 | 무엇을 바꾸나 | 옛 확인 | 고친 확인의 기대 |
  |---|---|---|---|
  | `rc90` | 「seed 는 모델이 줄인 글이다」 → 「seed 도 사용자의 말이다」 | 통과(놓침) | 실패 — 실패 이름에 `no_seed_as_s1:agents/blind-spot-prober.md` |

---

### Task 6: 보안 갈래 — 266-4 「없을 때만 낸다」 와 그 줄 전체 (AC2 · AC3)

**Files:**
- Modify: `shared/tests/test_docreview_profiles.sh`(107 줄 뒤)
- 변이 대상(되돌린다): `plugins/spec-distill/references/docreview-profiles/design-doc.md`

- [ ] **Step 1: 양성 대조 — 옛 확인으로 변이 넷을 먼저 돌린다(고치기 전)** — 대상 `plugins/spec-distill/references/docreview-profiles/design-doc.md`, 테스트 `bash shared/tests/test_docreview_profiles.sh`, `--watch profile_required_sections`. 계획 단계 실측: 넷 다 통과(놓침). 결과를 `$DRAFT` 「변이 결과」 의 「옛 확인」 칸에 적는다.

- [ ] **Step 2:** `"profile_required_sections_exits: 다른 제목 출구"` 줄 바로 뒤에 넣는다(`new/266-4.txt`). `WANT_RS` 는 프로필 118 줄을 글자 그대로 옮긴 것이다 — 넣을 때 그 줄과 다시 견준다.

```bash
# 보안 갈래(리뷰어 정의의 규칙과 문턱) — 내는 조건 「…도 없을 때만 낸다」 를 문고, 줄 전체를 승인된 글자로 본다.
# 부분 문자열만 보면 「때도 낸다」 로 뒤집거나 끝 뒤에 예외를 덧붙이거나 한정어를 다음 줄로 옮겨도 통과한다.
assert_contains "$RS_LINE" '「해당 없음 — 이유」도 없을 때만 낸다.' "profile_required_sections_only_when: 비어 있고 해당 없음도 없을 때만 낸다"
WANT_RS='- `required_sections` — 필수 섹션 누락. Context/Why · Goals · Non-goals · Constraints · Acceptance Criteria · Files to Modify · Verification Plan · Rejected Alternatives · Metadata 가운데 없는 절이 있거나, 있는데 비어 있고 「해당 없음 — 이유」도 없을 때만 낸다. 제목이 달라도 같은 것을 다루면 있는 것으로 본다(예: 한국어 제목). 처분은 빠진 절을 채우는 `fix` 다 — 그 절을 쓸 사실이 저자에게 없으면 `ask`.'
assert_eq "$RS_LINE" "$WANT_RS" "profile_required_sections_line: required_sections 줄 전체가 승인된 글자다"
```

  줄 전체 대조는 설계의 「그 줄에 「없을 때만 낸다」 단언을 더한다」 보다 세다 — 보안 갈래라 글자 그대로 물어도 되고(`docs/testing.md` 「보안 갈래」), 첫 PR 의 RC89 가 같은 까닭으로 행 전체를 문다. 그 줄의 글이 바뀌면 `WANT_RS` 를 함께 고친다.

- [ ] **Step 3: 돌리고 커밋** — `bash -n` 통과 · 테스트 명령 → 기준 + 2(계획 단계: `Total: 65 | Pass: 65 | Fail: 0`). 커밋: `test(shared): 설계문서 프로필의 필수 섹션 누락 조건을 「없을 때만 낸다」 와 줄 전체로 문다 (266-4)`.

- [ ] **Step 4: 변이 넷 — 고친 확인은 모두 실패해야 한다**(명령은 Step 1 과 같다)

  | 변이 | 무엇을 바꾸나 | 옛 확인 | 고친 확인의 기대(계획 단계 실측) |
  |---|---|---|---|
  | `266-4-del` | 「…도 없을 때만 낸다.」 → 「…도 없다.」 | 통과 | `✗ …only_when` · `✗ …line` |
  | `266-4-add` | 줄 끝에 「위 조건이 아니어도 낸다.」 | 통과 | `✗ profile_required_sections_line` |
  | `266-4-inv` | 「때만」 → 「때도」 | 통과 | `✗ …only_when` · `✗ …line` |
  | `266-4-shape` | 한정어 「…도 없을 때만 낸다.」 를 줄 밖 다음 줄로 옮긴다 | 통과 | `✗ …only_when` · `✗ …line` |

---

### Task 7: #391 뒤 — 266-18 · RC60 · RC61 (AC2)

과제 1 Step 2 가 「하지 않는다」 로 판정했으면 이 과제를 통째로 건너뛴다. 고침 블록은 첫 계획 과제 4 의 글 그대로다(첫 PR 에서 옮겨 왔다).

**Files:**
- Modify: `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh`(E3 의 `effective_max_rounds` 줄 — 지금 47, #391 뒤 45)
- Modify: `plugins/spec-distill/tests/test_stage_prose_trim.sh`(147 · 157 줄 — #391 뒤에도 같다)
- 변이 대상(되돌린다): `plugins/quality-gates/skills/artifact-critique/SKILL.md` · `plugins/spec-distill/skills/intent-sync/SKILL.md`

**#391 이 바꾸는 것:** `test_critiquing_artifacts_skill.sh` 는 E3 의 선택지 단언 몇 줄을 줄여 고칠 줄이 두 줄 위로 오른다 — 고칠 줄의 글과 대상 SKILL 의 두 자리는 그대로다. `test_stage_prose_trim.sh` 는 170 줄 하나만 바뀐다 — 고칠 두 줄은 그대로다.

- [ ] **Step 1: 266-18** — `assert_contains "$E3" 'effective_max_rounds' "E3 effective_max_rounds"` 한 줄을 아래 세 줄로 바꾼다(`new/266-18.txt`).

```bash
# E3 의 두 자리를 각각 문다 — 한도를 읽는 문장(콜론 꼴)과 질문 틀의 상한 자리(꺾쇠 꼴). 하나를 지우면 다른 하나로 통과하지 않는다.
assert_contains "$E3" '`effective_max_rounds:` 값을 읽어' "E3 effective_max_rounds: 한도 값을 읽는 문장"
assert_contains "$E3" '최대 `<effective_max_rounds>`라운드' "E3 effective_max_rounds: 질문 틀의 상한 자리"
```

- [ ] **Step 2: 돌리고 커밋** — `bash plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh` → 기준 + 1(계획 단계 #391 뒤: `Total: 98 | Pass: 98 | Fail: 0`). 커밋: `test(qg): E3 의 effective_max_rounds 두 자리를 각각 문다 (266-18)`.
- [ ] **Step 3: RC60** — `grep -cx '4옵션'` 이 든 줄을 아래로 바꾼다(`new/rc60.txt`).

```bash
assert_eq "$(grep -cE '^[[:space:]]*4옵션[[:space:]]*$' "$ROOT/$IS" || true)" "0" "AC29 ⑥: 끊긴 「4옵션」 줄이 없다(앞뒤 공백이 있어도)"
```

- [ ] **Step 4: RC61** — `has   "$IS" '경고 원장에 남지 않는다' …` 한 줄을 아래로 바꾼다(`new/rc61.txt`). `handoff` · `raw-source` 를 백틱까지 넣어 함께 본다(설계 RC61).

```bash
# 그 문장이 든 줄에서 두 행 이름을 함께 본다 — 하나를 빼면 실패한다.
grep -F '경고 원장에 남지 않는다' "$ROOT/$IS" | grep -F '`handoff`' | grep -qF '`raw-source`' \
  && ok "경고 표 행 이름 둘: handoff · raw-source 행이 원장 밖이라고 적는다" \
  || no "경고 표 행 이름 둘: 「경고 원장에 남지 않는다」 줄에 handoff · raw-source 가 함께 있지 않다 ($IS)"
```

- [ ] **Step 5: 돌리고 커밋** — `bash plugins/spec-distill/tests/test_stage_prose_trim.sh` → 기준과 같은 수(69). 커밋 둘: `test(spec-distill): 끊긴 「4옵션」 줄을 앞뒤 공백이 있어도 센다 (RC60)` · `test(spec-distill): 경고 표 문장을 그 줄의 두 행 이름과 함께 문다 (RC61)`.
- [ ] **Step 6: 변이 넷**

  | 변이 | 대상 · 무엇을 바꾸나 | 옛 확인 | 고친 확인의 기대 |
  |---|---|---|---|
  | `266-18-a` | artifact-critique SKILL — 질문 틀의 `` 최대 `<effective_max_rounds>`라운드 `` → `최대 5라운드` | 통과 | `✗ E3 effective_max_rounds: 질문 틀의 상한 자리` |
  | `266-18-b` | 같은 SKILL — `` `effective_max_rounds:` 값을 읽어 `` → `한도 값을 읽어` | 통과 | `✗ E3 effective_max_rounds: 한도 값을 읽는 문장` |
  | `rc60` | intent-sync SKILL — 경고 원장 문장 줄 뒤에 끝 공백이 붙은 `4옵션 ` 줄 | 통과 | `✗ AC29 ⑥: 끊긴 「4옵션」 줄이 없다(앞뒤 공백이 있어도)` |
  | `rc61` | 같은 SKILL — `` `handoff` · `raw-source` 행은 `` → `` `raw-source` 행은 `` | 통과 | `✗ 경고 표 행 이름 둘: 「경고 원장에 남지 않는다」 줄에 …` |

---

### Task 8: #391 뒤 — 266-15 예외 검색의 양의 짝과 「없음」 · 「오류」 가르기 (AC2)

과제 1 Step 2 가 「하지 않는다」 로 판정했으면 건너뛴다.

**Files:**
- Modify: `plugins/spec-distill/tests/test_epic_conductor_skill.sh`(`others="$(grep -l '이름 붙인 예외' …` 줄 — 지금 257, #391 뒤 259)

**#391 이 바꾸는 것:** 위쪽 줄이 늘어 두 줄 아래로 내려갈 뿐 고칠 줄의 글은 같다. #396 도 이 파일의 다른 자리(통합 리뷰어 dispatch 줄)를 고친다 — 맞닿지 않는다.

- [ ] **Step 1:** `others="$(grep -l '이름 붙인 예외' "$ROOT"/plugins/*/skills/*/SKILL.md || true)"` 한 줄을 아래로 바꾼다(`new/266-15.txt`). 바로 다음 줄 `assert_eq "$others" "" "예외를 주장하는 skill 이 없다(epic-conductor 포함)"` 는 그대로 둔다. 짝의 수는 숫자 하나로 고정하지 않는다(skill 이 늘어도 깨지지 않게 — 「epic-conductor 를 포함한 둘 이상」).

```bash
# 검색의 양의 짝 — 글롭이 epic-conductor 를 포함한 skill 파일을 집었고, grep 이 「찾지 못함」(rc 1)으로 끝났다(오류 rc 2 는 「없음」 이 아니다).
SKILL_FILES=("$ROOT"/plugins/*/skills/*/SKILL.md)
n_sk=0; in_sk=0
for f in "${SKILL_FILES[@]}"; do [ -f "$f" ] && n_sk=$((n_sk+1)); [ "$f" = "$SK" ] && in_sk=1; done
[ "$in_sk" = 1 ] && [ "$n_sk" -ge 2 ] && ok "예외 검색(양의 짝): 글롭이 epic-conductor 를 포함한 skill 파일 ${n_sk}개를 집었다" \
  || no "예외 검색(양의 짝): 글롭이 집은 skill 파일 ${n_sk}개 · epic-conductor 포함 ${in_sk}"
grc=0; others="$(grep -l '이름 붙인 예외' "${SKILL_FILES[@]}")" || grc=$?
assert_eq "$grc" "1" "예외 검색: grep 이 찾지 못함(rc 1)으로 끝났다 — 오류(rc 2)가 아니다"
```

- [ ] **Step 2: 돌리고 커밋** — `bash -n` 통과 · `bash plugins/spec-distill/tests/test_epic_conductor_skill.sh` → 기준 + 2(계획 단계 #391 뒤: 164 → 166). 커밋: `test(spec-distill): 예외 검색에 글롭의 양의 짝을 두고 검색 오류를 「없음」 과 가른다 (266-15)`.
- [ ] **Step 3: 변이 둘** — 대상은 이 테스트 파일 자신(검색이 아무것도 못 집거나 실패하는 꼴을 만든다), 테스트는 Step 2 의 명령, `--watch 예외`.

  | 변이 | 무엇을 바꾸나 | 옛 확인(계획 단계 실측, 옛 줄에 같은 꼴) | 고친 확인의 기대 |
  |---|---|---|---|
  | `266-15-fixed` | 글롭 `skills` → `skils`(아무것도 못 집음) | 통과(`266-15`) | `✗ 예외 검색(양의 짝): …0개 …` · `✗ 예외 검색: grep 이 찾지 못함(rc 1)…` |
  | `266-15-err-fixed`(Review Focus 2) | grep 인자에 없는 파일 `"$ROOT/no-such-SKILL.md"` 를 더한다 | 통과(`266-15-err`) | `✗ 예외 검색: grep 이 찾지 못함(rc 1)으로 끝났다 — 오류(rc 2)가 아니다` |

---

### Task 9: #391 뒤 — 보안 갈래 266-5 옮김 대조 규칙 줄을 끝까지 문다 (AC2 · AC3)

과제 1 Step 2 가 「하지 않는다」 로 판정했으면 건너뛴다.

**Files:**
- Modify: `plugins/spec-distill/tests/test_epic_conductor_skill.sh`(#391 이 더한 `for line in '3. 라벨 — …'` 줄 전체 루프 — #391 뒤 131-136)
- 변이 대상(되돌린다): `plugins/spec-distill/agents/relay-checker.md`

**#391 이 바꾸는 것:** 지금 파일의 양의 목록(121-131)은 옛 글을 부분 문자열로만 문다 — 지금 파일에서 고치면 아홉을 모두 줄 전체로 바꿔야 한다. #391 은 그 목록을 새 글로 바꾸고, 볼 것 3 · 4 · 5 세 줄을 `grep -qxF` 로 줄 전체를 무는 루프를 더한다. 남은 빈틈은 볼 것 1 · 2, 「지휘자가 만든 질문」 문단(한 줄), frontmatter 설명의 `compares choices …` 줄이다 — 이 과제는 그 넷을 그 루프에 더한다.

- [ ] **Step 1: 양성 대조 — 옛 확인으로 변이 넷을 먼저 돌린다(고치기 전)** — 대상 `plugins/spec-distill/agents/relay-checker.md`, 테스트 `bash plugins/spec-distill/tests/test_epic_conductor_skill.sh`, `--watch '옮김 대조'`. 계획 단계 실측(#391 뒤): `266-5-del` 실패 · `-add` · `-inv` · `-shape` 통과(놓침).

- [ ] **Step 2:** 루프의 첫 줄 `for line in '3. 라벨 — 라벨이 글자 그대로 같은가 — …' \` 를 아래로 바꾼다(`new/266-5.txt` — 그 뒤의 4 · 5 줄과 루프 몸은 그대로). 문단 줄과 설명 줄은 relay-checker.md 의 그 줄을 글자 그대로 옮긴 것이다 — 넣을 때 그 줄과 다시 견준다(설명 줄은 앞의 공백 두 칸까지 줄의 일부다).

```bash
# 볼 것 1 · 2 · 「지휘자가 만든 질문」 문단 · 설명 줄도 줄 전체로 문다(부분 문자열은 끝 뒤에 덧붙인 부정을 통과시킨다).
for line in '1. 선택지 수 — skill 원문과 띄운 질문의 선택지 수가 같은가.' \
            '2. 순서 — 같은 차례인가.' \
            'relay 파일에 「지휘자가 만든 질문」 으로 표시된 질문은 그 항목의 하위 원문에 질문도 선택지도 정말 없는지(보고만 있는지) 먼저 원문에서 확인하고, 확인될 때만 1–4 를 「지휘자가 만든 질문 — 대조 대상 아님」 으로 적고 5 는 그대로 본다. 지휘자 의견이 선택지 설명 안에 들어간 것만 어긋남이다. 원문에 질문이나 선택지가 있는데 그 표시가 붙었으면 1–4 를 그대로 대조하고 판정을 어긋남으로 내며 「근거 없는 「지휘자가 만든 질문」 표시」 라고 적는다 — 표시 없이 원문에 없는 선택지가 띄운 질문에 있어도 어긋남이다(원문에 없는 표시가 라벨에 붙은 것은 3 대로 본다).' \
            '  compares choices (count · order · labels verbatim, recommendation marks included)' \
            '3. 라벨 — 라벨이 글자 그대로 같은가 — 원문이 라벨에 붙인 추천 표시도 라벨의 일부다. 빠졌거나 원문에 없던 표시가 붙었으면 어긋남이다.' \
```

- [ ] **Step 3: 돌리고 커밋** — `bash -n` 통과 · 테스트 명령 → 기준 + 4(계획 단계 #391 뒤, 과제 8 과 함께: 164 → 170). 커밋: `test(spec-distill): 옮김 대조 agent 의 남은 규칙 줄을 줄 전체로 문다 (266-5)`.
- [ ] **Step 4: 변이 넷 — 고친 확인은 모두 실패해야 한다**(명령은 Step 1 과 같다)

  | 변이 | 무엇을 바꾸나 | 옛 확인(#391 뒤) | 고친 확인의 기대(계획 단계 실측) |
  |---|---|---|---|
  | `266-5-del` | 「2. 순서 — 같은 차례인가.」 줄을 지운다 | 실패 | `✗ 옮김 대조(양): 2. 순서 …` · `✗ 옮김 대조 줄이 그대로가 아니다: 2. 순서 …` |
  | `266-5-add` | 그 줄 끝에 「차례가 달라도 일치로 본다.」 | 통과 | `✗ 옮김 대조 줄이 그대로가 아니다: 2. 순서 …` |
  | `266-5-inv` | 문단의 「확인될 때만 1–4 를」 → 「확인되지 않아도 1–4 를」 | 통과 | `✗ 옮김 대조 줄이 그대로가 아니다: relay 파일에 …` |
  | `266-5-shape` | 볼 것 1 · 2 를 한 줄로 합친다 | 통과 | `✗ … 1. 선택지 수 …` · `✗ … 2. 순서 …` |

---

### Task 10: #391 뒤 — 보안 갈래 RC114 맨이름이 나오는 자리의 수와 꼴 (AC2 · AC3)

과제 1 Step 2 가 「하지 않는다」 로 판정했으면 건너뛴다.

**Files:**
- Modify: `shared/tests/test_switch_tables.sh`(362-367 줄의 맨이름 확인 뒤 — #391 뒤에도 같은 줄)
- 변이 대상(되돌린다): `tools/plugin-evals/run_evals.py` · `plugins/spec-distill/scripts/review_entry.py`

**#391 이 바꾸는 것:** 이 파일의 246-247 줄(선택지 글)만 바꾼다 — 고칠 자리는 지금과 같다.

**정확한 꼴(설계 §2 가 계획에 넘긴 것):** 파일 집합 확인은 그대로 두고, 파일마다 그 이름이 나오는 줄을 꼴로 갈라 수와 꼴을 함께 문다. 꼴은 넷 — `읽기`(review_entry 의 `raw = os.environ.get("DEVBREW_SKIP_HOOKS", "")`) · `상수`(entry_preflight 의 `SKIP_HOOKS = "DEVBREW_SKIP_HOOKS"` — 그 파일의 `environ.get(SKIP_HOOKS, …)` 가 읽는다) · `알림 글`(review_entry 의 은퇴 토큰 알림 두 줄) · `이름 목록`(run_evals 의 넘길 환경 변수 이름 목록). 기대는 review_entry `알림 글 ×2 · 읽기` · entry_preflight `상수` · run_evals `이름 목록` 이다. 보안 갈래라 읽는 줄의 글자를 그대로 문다.

- [ ] **Step 1: 양성 대조 — 옛 확인으로 변이 넷을 먼저 돌린다(고치기 전)** — 테스트 `bash shared/tests/test_switch_tables.sh`, `--watch 맨이름`. 대상은 변이마다 다르다(`$KIT/mut/rc114*.target` 에 적혀 있다 — `rc114` · `rc114-del` · `rc114-inv` 는 `tools/plugin-evals/run_evals.py`, `rc114-shape` 는 `plugins/spec-distill/scripts/review_entry.py`). 계획 단계 실측: `rc114-del` 실패 · `rc114` · `-inv` · `-shape` 통과(놓침).

- [ ] **Step 2:** `else: no("맨이름 " + SKIPNAME + " 가 나오는 파일 집합이 다르다: " + repr(got))` 줄 바로 뒤에 넣는다(`new/rc114.txt`). **이 파이썬은 셸의 작은따옴표 문자열 안에 있다 — 블록에 작은따옴표를 쓰면 셸 문자열이 끊겨 `bash -n` 이 깨진다**(계획 단계에 한 번 겪었다). 정규식은 큰따옴표 raw 문자열로 쓴다.

```python
# 파일마다 그 이름이 나오는 줄의 수와 꼴 — 값을 읽는 자리는 review_entry 의 environ 읽기와 entry_preflight 의 상수(그 파일의 environ.get 이 읽는다)뿐이고,
# run_evals 는 넘길 이름 목록에 이름만 싣는다. 집합만 보면 그 파일이 값을 읽어 무엇을 끄게 바뀌어도 통과한다. (이 블록은 셸 작은따옴표 안이라 작은따옴표를 쓰지 않는다.)
FORMS = (("읽기", re.compile(r"^raw = os\.environ\.get\(\"DEVBREW_SKIP_HOOKS\", \"\"\)$")),
         ("상수", re.compile(r"^SKIP_HOOKS = \"DEVBREW_SKIP_HOOKS\"$")),
         ("알림 글", re.compile(r"^f\"\[spec-distill\] DEVBREW_SKIP_HOOKS 의 \{")),
         ("이름 목록", re.compile(r"^\"DEVBREW_SKIP_HOOKS\",$")))
def form_of(line):
    for name, rx in FORMS:
        if rx.search(line): return name
    return "그 밖: " + line
want_forms = {"plugins/spec-distill/scripts/review_entry.py": ["알림 글", "알림 글", "읽기"],
              "shared/entry/entry_preflight.py": ["상수"],
              "tools/plugin-evals/run_evals.py": ["이름 목록"]}
texts = dict(corpus)
for f_ in want:
    forms = sorted(form_of(ln.strip()) for ln in texts.get(f_, "").splitlines() if bare.search(ln))
    if forms == want_forms[f_]: ok("맨이름 자리의 꼴: %s — %s" % (f_, " · ".join(forms)))
    else: no("맨이름 자리의 꼴이 다르다: %s — %r" % (f_, forms))
```

  그 위의 주석(`# 셋째(tools/plugin-evals/run_evals.py)는 읽는 자리가 아니다 — …`)은 그대로 둔다 — 이제 그 말을 확인이 문다.

- [ ] **Step 3: 돌리고 커밋** — `bash -n shared/tests/test_switch_tables.sh` 통과 · `bash shared/tests/test_switch_tables.sh` → 기준 + 3(계획 단계: 129 → 132). 커밋: `test(shared): 맨이름 끄기 변수가 나오는 자리의 수와 꼴을 파일마다 문다 (RC114)`.
- [ ] **Step 4: 변이 넷 — 고친 확인은 모두 실패해야 한다**(명령은 Step 1 과 같다)

  | 변이 | 무엇을 바꾸나 | 옛 확인 | 고친 확인의 기대(계획 단계 실측) |
  |---|---|---|---|
  | `rc114`(추가 · Review Focus 3) | run_evals 에 `if os.environ.get("DEVBREW_SKIP_HOOKS"): PASS_NAMES = frozenset()` 를 더한다 | 통과 | `✗ F: 맨이름 자리의 꼴이 다르다: tools/plugin-evals/run_evals.py — ['그 밖: …', '이름 목록']` |
  | `rc114-del` | run_evals 의 이름 목록 줄을 지운다 | 실패 | 파일 집합 · 꼴 둘 다 `✗` |
  | `rc114-inv`(Review Focus 3) | 그 줄을 `os.environ.get("DEVBREW_SKIP_HOOKS", "DEVBREW_SKIP_HOOKS"),` 로 — 같은 줄 수로 값을 읽는다 | 통과 | `✗ … run_evals.py — ['그 밖: os.environ.get(…'` |
  | `rc114-shape` | review_entry 의 읽기를 `os.environ["…"] if "…" in os.environ else ""` 꼴로 | 통과 | `✗ … review_entry.py — ['그 밖: raw = os.environ[…', '알림 글', '알림 글']` |

---

### Task 11: 넓게 돌기 · 바뀐 파일 대조 · 처분 행 · PR 본문 초안 (AC1 · AC5 · AC9 · AC12 · AC13 · AC14)

**Files:**
- Modify: `docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md`(`## 미룸` 표에 행)
- Modify: `$DRAFT`(git 밖)

- [ ] **Step 1: 고친 테스트 파일을 코퍼스로 읽는 확인을 돈다**(설계 Verification Plan 3) — 모두 통과여야 한다. 새 실패가 있으면 이름과 출력을 적고 멈춰 보고한다. 전체 스위트는 돌리지 않는다.

  | 확인 | 읽는 것 | 계획 단계의 값 |
  |---|---|---|
  | `bash shared/tests/test_no_new_duplication.sh` | 셸 테스트 전부(20 줄 중복) | `Total: 3 \| Pass: 3 \| Fail: 0` |
  | `python3 -m pytest -q plugins/spec-distill/tests/test_model_routing_docs.py` | `plugins/*/tests/*` · `shared/tests/*` 전부(옛 키 이름) | `20 passed` |
  | `python3 -m pytest -q plugins/spec-distill/tests/test_review_hook_removed.py` | 레포 전체의 옛 식별자 토큰 | `17 passed` |

  (다른 테스트가 고친 파일 이름을 적은 자리는 주석뿐이다 — 계획 단계에 `git grep -l <파일 이름>` 으로 봤다.)

- [ ] **Step 2: 바뀐 파일을 AC1 의 목록과 견준다** — `git diff --name-only <과제 1 을 시작한 커밋>..HEAD` 의 출력이 Global Constraints 「바꾸는 파일」 가운데 한 것뿐이어야 한다(합친 기본 브랜치의 변경은 빼고 본다 — 합친 커밋이 있으면 `git diff --name-only <합친 커밋>..HEAD`). `plugins/*/tests/` · `shared/tests/` · `docs/` 밖 파일이 하나라도 있으면 변이를 되돌리지 못한 것이다 — 그 파일을 `git diff` 로 보고 멈춰 보고한다. `git status --porcelain` 은 비어 있다.

- [ ] **Step 3: 처분 행을 설계 `## 미룸` 표에 더한다** — 표의 칸은 항목 · 이유 · 받는 곳 셋이다.
  - `| 266-19 표지 풀기 시험이 표지가 실제로 풀렸는지 보지 않는다 | 이미 고쳐졌다 — 같은 파일의 ReleaseThenClaim(커밋 99d7bb051 · 2026-11-29)이 release 뒤 다른 세션이 표지를 바로 얻는지로 문다. 둘째 PR 의 다시 확인에서 「표지를 지우지 않는」 변이를 그 시험이 잡았다 | 없음 — 처분으로 닫는다 |`
  - 과제 1 에서 사라진 것으로 드러난 항목이 더 있으면 같은 꼴로.
  - 과제 7–10 을 하지 않았으면(#391) 그 여섯은 처분이 아니라 「하지 않음」 이다 — 표에 올리지 않고 `$DRAFT` 「남은 일」 과 결과 보고에 적는다(받는 곳은 지휘자가 정한다).
  - 커밋: `docs(spec): E7 둘째 PR 의 처분을 미룸 표에 올린다`.

- [ ] **Step 4: `$DRAFT` 를 채운다**
  - `## 요약` — 첫 줄에 상태(예: 「테스트 파일 열의 확인 열둘을 고쳤다 — RC101 의 둘은 승인받은 대로 지웠고, 266-19 는 이미 지켜져 처분으로 닫았다. 머지 전 전체 스위트 대조가 남았다.」).
  - `## 항목마다 한 일` — 항목마다 한 줄: 항목 · 파일 · 한 일 · 통과 수 앞 → 뒤. 준 수는 승인 표의 행으로 설명한다(AC5 — `test_handover_repairs.sh` −2). 확인 변화 없는 둘(265-13 · RC102)은 수가 같고 RC102 의 소음 줄이 0 이 됐음을 적는다(AC8).
  - `## 변이 결과` — 변이마다 한 줄: 고친 확인의 `MUT:` · `WATCH:` 줄과 실패한 확인 이름(AC2). 보안 갈래 넷은 변이 넷의 실패와 「옛 확인」 결과(양성 대조)를 함께(AC3). RC101 은 과제 2 의 여덟 줄(AC10). 돌지 않은 변이(종료 코드 9)는 「돌지 않음」 으로 적는다.
  - `## 지운 확인의 승인 표` — 설계 §3 둘째 PR 의 표를 지금 줄(207 · 210)로 + 「사용자가 2026-12-08 에 다시 승인 — 「승인 — 둘을 지운다」」 + 부재 확인 둘의 짝(「다른 파일의 확인을 짝으로 본다」) + 과제 2 Step 1 · 2 의 결과(AC4 · AC9 · AC10).
  - `## 처분` — 266-19 한 줄과, 하지 않은 항목(있으면)과 까닭. 이 PR 의 고침 · 처분과 첫 PR · 설계 `## 미룸` 표를 합쳐 서른다섯 항목이 한 곳씩 나오는지 센다(AC12 — 첫 PR 고침 열둘 · 처분 열 · 이 PR 열셋).
  - `## 다시 확인에서 본 것` — 계획의 「다시 확인 표」 와 과제 1 의 결과(달라진 자리 · #391 판정 · 열린 PR 겹침).
  - `## 판을 올리지 않은 이유` — 「테스트 폴더와 `docs/` 만 바꿨다 — `CLAUDE.md` 의 판 올림 규칙이 제외한 자리(`plugins/<X>/tests/`)와 플러그인 밖(`shared/tests/` · `docs/`)이다」(AC13).
  - `## 알린 곳` — 표(받는 곳 · 바꾼 파일 · 한 일):
    - 테스트 정리 로드맵의 리더 — 바꾼 테스트 파일 전부와 한 일(AC14).
    - PR #427 — `test_roadmap_status.sh` 의 `g()`(27-28 줄 — #427 은 500 줄 뒤만 고친다) · `test_conductor_ledger.py` 는 이 PR 이 고치지 않았다(266-19 처분).
    - PR #396 — `test_epic_conductor_skill.sh` 의 예외 검색 줄 · 옮김 대조 줄 전체 루프(#396 은 통합 리뷰어 dispatch 줄을 고친다 — 다른 자리).
    - PR #391 — 이미 머지됐으면 「합친 뒤의 파일에서 고쳤다」, 하지 않았으면 그 사실.
    - 그 아래 한 줄: 「알리는 일은 지휘자가 PR 을 열 때 한다」.
  - `## 남은 일` — `docs/removed-tests.md` 한 줄의 PR 번호 · 머지 전 전체 스위트 대조 · 하지 않은 항목(있으면).

---

### Task 12: 마지막 전체 리뷰 — 수용 기준마다 한 줄 (AC1–AC14)

실행 방식이 무엇이든 브랜치 전체를 보는 마지막 리뷰에 아래를 그대로 싣는다.

**Files:**
- Create: `$ACREPORT`(git 밖)
- Modify: 설계문서 `## 미룸`(미룸 · 빠짐이 있을 때만) · `## 판정` · `## 구현 대조`

- [ ] **Step 1: 리뷰에 싣는 것**
  - 설계 `## Acceptance Criteria` 의 AC1–AC14 원문 전부, 이 계획, `$DRAFT`, 브랜치의 diff. 리뷰어에게 「이 계획이 글자로 준 테스트 코드(고침 블록)도 다른 코드와 같은 눈으로 본다 — 계획이 준 것이라 덜 보지 않는다」 를 적는다.
  - 요구 1 — AC 마다 한 줄, 정확히 이 꼴로 보고한다: `AC1: 구현됨 — <근거 한 줄>`. 판정은 `구현됨` · `미룸` · `빠짐` 셋뿐이다.
    - 두 PR 에 걸친 기준(AC1 · AC2 · AC3 · AC4 · AC5 · AC12 · AC13 · AC14)은 둘째 PR 몫으로 판정하고 근거를 「둘째 PR 몫: …」 으로 시작한다. AC8 은 둘째 PR 몫(265-13 · RC102)만 본다.
    - 첫 PR 만의 기준(AC6 · AC7 · AC11)은 `구현됨 — 첫 PR(#395)에서 구현됨(설계 ## 구현 대조)` 으로 적는다.
    - AC9 · AC10 은 이 PR 의 기준이다 — AC9 는 계획의 「다시 확인 표」 와 승인 표의 다시 승인(2026-12-08), AC10 은 과제 2 의 변이 여덟과 지운 커밋의 차례를 근거로 본다.
    - 과제 7–10 을 하지 않았으면 그 여섯이 걸린 기준(AC2 · AC3 · AC12)의 근거에 그 사실을 적고 판정은 `미룸` 으로 한다.
  - 요구 2 — 설계 `## 있는 것 검토` 가 고른 것을 실제로 썼는지(같은 것을 다시 만들지 않았는지) 줄마다 답한다: RC101 이 `test_coverage_mapper_frontmatter.sh` 에 맡기고 지웠는가(그 파일의 확인을 다시 만들지 않았는가) · 266-19 를 `ReleaseThenClaim` 에 맡겼는가(같은 확인을 새로 만들지 않았는가) · 새로 만든 장치가 없는가(`deps_stop_only` · `form_of` 는 그 파일 안의 판정 함수일 뿐 공용 도구가 아니다 — 같은 일을 하는 도우미가 그 파일 · `shared/tests/assert.sh` 에 이미 있었는지 본다).
  - 요구 3 — 끝에서 끝으로 본다: 변이를 되돌리지 못한 자리가 없는가(테스트 폴더 · `docs/` 밖 diff 없음) · 새 리터럴이 그 자리에 하나뿐인 글자인가(머리나 다른 문단이 대신 만족시키지 않는가) · 지운 확인이 승인 표의 둘뿐이고 AC10 변이가 지우는 커밋보다 먼저 잰 것인가 · 줄 전체 대조(`WANT_RS` · 옮김 대조 루프)의 기대 글자가 대상 파일의 지금 줄과 글자 그대로 같은가 · 셸 작은따옴표 안 파이썬(RC114)에 작은따옴표가 없는가.

- [ ] **Step 2: 보고를 파일로** — 리뷰의 AC 줄 열넷을 `$ACREPORT` 에 그대로 적는다(그 아래에 요구 2 · 3 의 답).

- [ ] **Step 3: 미룸 · 빠짐과 리뷰 후속으로 미룬 것을 설계 `## 미룸` 표에 올린다** — 칸은 항목 · 이유 · 받는 곳 셋이다. `미룸` 은 받는 곳(로드맵의 에픽 번호나 `#<PR 번호>`)을 지휘자에게 물음 파일로 물어 채운다. `빠짐` 은 머지 전에 고치거나, 사용자가 미룸으로 옮기기로 한 것만 표에 올린다 — 스스로 미룸으로 바꾸지 않는다. 커밋: `docs(spec): E7 둘째 PR 의 미룸을 미룸 표에 올린다`(올릴 것이 없으면 커밋하지 않는다).

- [ ] **Step 4: 판정 · 구현 대조** — 실행 중 스스로 정한 것(Ruling)을 설계 `## 판정` 절에 `### docs/superpowers/plans/2026-12-08-issue-337-test-locks-2.md` 머리 아래 한 줄씩 적는다(첫 PR 과 같은 꼴). 그리고 아래를 돌려 출력 전부를 `$DRAFT` 끝과 결과 보고에 싣고, 첫 줄과 보고 계수 한 줄을 설계 `## 구현 대조 — docs/superpowers/plans/2026-12-08-issue-337-test-locks-2.md` 절에 적는다. 경고는 고쳐서 없애지 않고 그대로 지휘자에게 넘긴다(사용자에게 보이는 것은 지휘자다). 이미 있는 처분 행의 받는 곳 「없음 — 처분으로 닫는다」 는 「받는 곳 없는 미룸」 경고로 나온다 — 설계가 그렇게 닫은 것이니 표를 고치지 않는다. 커밋: `docs(spec): E7 둘째 PR 의 판정과 구현 대조를 적는다`.

```bash
python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/12.1.1/scripts/check_bundle_coverage.py --impl \
  "$PWD/docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md" "$ACREPORT"
```

- [ ] **Step 5: 끝 보고** — 지휘자가 구현 과제 글에서 정한 결과 파일에: 커밋 목록 · `$DRAFT` 와 `$ACREPORT` 의 경로 · Step 4 의 첫 줄 · 하지 않은 항목과 까닭 · 본 테스트 실패(없으면 「없음」) · 남은 일.

---

## 계획 단계 실측

레포 밖 클론 둘(A — 이 worktree 커밋 `1accfbcf5`, B — A 에 #391 의 머리 `e15f897b3` 를 합친 것, 충돌은 판 · CHANGELOG · `conducting-step-6.md` · `ask-sites.tsv` 뿐이라 #391 쪽으로 풀었다)과 이 worktree(변이만 — 되돌린 뒤 깨끗)에서, python 3.9.6 · bash 3.2.57 로 돌린 결과다. 구현 때 값이 다르면 이 표가 아니라 그때의 값을 적고, 다른 까닭을 한 줄로 밝힌다.

| 항목 | 통과 수 앞 → 뒤 | 옛 확인 × 변이 | 고친 확인 × 변이 |
|---|---|---|---|
| RC101 | 41 → 39(겹침 상대 44 그대로) | (지울 두 줄) tools-add · data-add · data-shape 통과 / 다섯 실패 | (겹침 상대) 여덟 다 실패 |
| 265-13 | 443 그대로 | — | — |
| RC102 | 120 그대로 · 소음 1 → 0 | — | — |
| 266-17 | 107 → 110 | 통과 | 실패(그 확인 ✗ — 양성 대조 셋도 함께 ✗, 아래) |
| RC90 | 14 그대로 | 통과 | 실패(`no_seed_as_s1:agents/blind-spot-prober.md`) |
| 266-4 | 63 → 65 | 넷 다 통과 | 넷 다 실패 |
| 266-18 | 97 → 98(#391 뒤) | 둘 다 통과 | 둘 다 실패 |
| RC60 · RC61 | 69 그대로 | 둘 다 통과 | 둘 다 실패 |
| 266-15 | 164 → 166(#391 뒤) | 둘 다 통과 | 둘 다 실패 |
| 266-5 | 166 → 170(#391 뒤 · 과제 8 뒤) | del 실패 / add · inv · shape 통과 | 넷 다 실패 |
| RC114 | 129 → 132 | del 실패 / 추가 · inv · shape 통과 | 넷 다 실패 |
| 266-19 | 고치지 않음 | 그 확인은 통과 · `ReleaseThenClaim` 이 실패(파일이 잡는다) | — |

- 넓게 돌기(과제 11 Step 1): 두 클론 모두 고친 뒤 `test_no_new_duplication.sh` 3/3 · `test_model_routing_docs.py` 20 passed · `test_review_hook_removed.py` 17 passed. 이 worktree 의 `test_conductor_ledger.py` 는 202 passed(바꾸지 않는다).
- 266-17 변이 아래에서 양성 대조 셋도 실패한다 — 「entry」 절의 세 호출도 qg 플러그인 루트로 부르기 때문에 변이가 더한 줄이 그 출력에도 붙는다. 판정 함수가 낯선 줄을 거부한 것이니 맞는 결과다(변이가 없을 때는 셋 다 ✓).
- 되돌린 뒤 작업 트리는 매번 깨끗했다(`git status --porcelain` 빈 출력).
