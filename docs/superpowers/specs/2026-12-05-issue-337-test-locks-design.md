---
name: issue-337-test-locks
type: design
created_at: 2026-12-05
next_phase: superpowers:writing-plans
source_intent: docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/E7.md
roadmap: docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/roadmap.md
---

# 시험과 락의 맹점 — 설계

> 지키려던 것이 망가져도 통과하는 확인 서른다섯을 하나씩 가른다 — 스물넷은 테스트 파일만 고쳐 메우고, 열하나는 고치지 않는 이유를 적어 닫는다.

## 목차

- [Context / Why](#context--why) · [Goals](#goals) · [Non-goals](#non-goals) · [Anti-goals](#anti-goals) · [Constraints](#constraints) · [Approaches](#approaches)
- [설계](#설계) — [§1 항목 표](#1-항목-표) · [§2 고치는 법](#2-고치는-법) · [§3 지우는 확인의 승인 표](#3-지우는-확인의-승인-표) · [§4 둘째 PR 의 문](#4-둘째-pr-의-문) · [§5 판 · 기록](#5-판--기록)
- [있는 것 검토](#있는-것-검토) · [상류 · 하류 연계](#상류--하류-연계) · [테스트할 자리](#테스트할-자리) · [Acceptance Criteria](#acceptance-criteria)
- [Files to Modify](#files-to-modify) · [Verification Plan](#verification-plan) · [Rejected Alternatives](#rejected-alternatives) · [번호 대조](#번호-대조) · [미룸](#미룸) · [Metadata](#metadata) · [Handoff Context](#handoff-context) · [지휘 기록](#지휘-기록) · [결정 기록](#결정-기록)

## Context / Why

- 이슈 #337(앞단 로드맵 끝의 후속 수리)과 다른 이슈 셋(#265 · #266 · #268)에 「이 확인은 지키려던 것이 망가져도 통과한다」 는 항목이 쌓여 있다. 뒤집어도 통과하는 부분 문자열 확인 · 실패를 삼키는 확인 · 종료 코드만 보는 확인 · 빠진 입력 · 흔들림과 소음이다.
- 이 에픽은 그 가운데 테스트 파일에 사는 것을 맡는다. 묶음의 항목 서른둘에, 같은 예약 파일에 살지만 묶음의 확인 줄 목록에 없던 #337 항목 셋(RC36 · RC68 · RC114)을 더해 서른다섯을 다룬다.
- 2026-12-05 에 항목마다 지금 코드에서 근거를 다시 확인했다(기준 커밋 `24e1b9b4b`). 스물아홉(묶음 밖 셋을 더하면 서른둘)이 남아 있고, 하나(RC62)는 이미 고쳐졌고, 하나(RC63)는 문제의 상대가 사라졌고, 하나(RC91)는 어느 확인을 말하는지 기록에서 찾지 못했다. 같은 날 14:23 에 PR #390 이 머지되면서 하나(266-3)는 고칠 확인이 사라졌다.
- 사용자가 정한 목적(2026-12-05 — 설계자가 제안하고 사용자가 「그래」 로 받음): **이 목록의 확인은 믿어도 된다고 말할 수 있게 만든다.** 확인의 수를 늘리는 것이 목적이 아니다.

## Goals

1. 테스트 파일만으로 메울 수 있는 스물넷 항목을 고친다 — 고친 확인마다 지키는 것을 망가뜨리면 실패한다는 것을 한 번 보이고 기록한다.
2. 고치지 않는 열하나 항목에 처분(이미 고쳐짐 · 대상이 사라짐 · 그대로 둠 · 대상 미정 · 다른 에픽이 받음)과 이유를 붙여 E8(이슈 닫기 회계)이 읽을 수 있게 한다.
3. 서른다섯 항목 전부가 고침이나 처분 가운데 하나를 갖는다 — 이것이 이 에픽의 끝이다.

## Non-goals

- 플러그인 코드 · skill 글 · agent 정의 · reference 를 고치는 일(로드맵 E7 「안 한다」).
- 목록 밖의 비슷한 약한 확인을 찾아 고치는 일.
- 이유 문장 열넷의 확인(E4) · 기준 밖 일곱(로드맵 Non-goal).
- 구조 거절의 사유 낱말(`heading_order`)을 쉬운 말로 바꾸는 일 — 스크립트 쪽이라 E6 몫이다.

## Anti-goals

- 확인을 조이다가 있던 확인이 승인 없이 줄거나 사라지는 것(묶음의 위험 K12).
- 낡은 근거로 이미 고쳐진 자리를 다시 고치거나 옮겨진 자리를 놓치는 것(묶음의 위험 K10).
- 동작이 같은데도 말만 다듬으면 깨지는 확인을 새로 만드는 것 — 보안 갈래가 아닌 글 확인은 뜻을 싣는 가장 짧은 낱말을 문다(`docs/testing.md` 「글을 무는 확인」).

## Constraints

- **테스트 기준.** 모든 고침은 [`docs/testing.md`](../../testing.md) 를 따른다 — 「망가뜨려 보기」 · 「보안 갈래」 · 「값 대비 비용」 · 「지우기 · 합치기 · 줄이기의 승인과 기록」.
- **열린 PR 이 바꾸는 파일은 그 PR 머지 뒤로**(묶음 C13 · 사용자 S8 「알리고 고친다 · 열린 PR 파일만 머지 뒤로」). 2026-12-05 12:25 기준 막힌 파일은 아홉이다.

  | 막는 PR | 막힌 파일 | 항목 |
  |---|---|---|
  | #370 | `test_roadmap_status.sh` · `test_conductor_ledger.py` | 265-13 · 266-19 |
  | #374 | `test_conductor_ledger.py` · `shared/tests/test_check_deps.sh` | 266-19 · 266-17 |
  | #384 | `test_epic_conductor_skill.sh` · `test_handover_repairs.sh` · `test_interview_raw_source_entry.sh` · `test_roadmap_draft_skill.sh` | 266-5 · 266-15 · RC101 · RC90 · RC102 |
  | #385 | `test_roadmap_draft_skill.sh` | RC102 |
  | #387 | `shared/tests/test_switch_tables.sh` | RC114 |
  | #389 | `shared/tests/test_docreview_profiles.sh` | 266-4 |

- **경로 예약.** 테스트 폴더는 테스트 정리 로드맵이 통째로 예약했다(묶음 RC212). 사용자 결정(S8)대로 알리고 고친다 — PR 을 열 때 그 로드맵의 리더에게 알린다.
- **보안 리뷰.** agent 정의 · 리뷰어 프로필을 고치지 않으므로 persona 편집은 없다. 보안 갈래의 확인을 지우는 행(RC101)은 승인 표에 줄 범위를 적는다.
- **줄 번호.** 이 문서의 줄 번호는 모두 `24e1b9b4b` 기준이다. 그 뒤 기본 브랜치가 움직였다(#367 · #376 · #390 머지 — #390 은 `CLAUDE.md` 를 줄이며 그 문장을 읽던 테스트 열두 파일의 확인을 뺐다) — 계획의 첫 과제가 기본 브랜치를 합치고 자리를 글로 다시 찾는다.

## Approaches

만드는 길 셋을 견줬고 사용자가 첫째를 골랐다(2026-12-05 「가」).

- **가. 두 번에 나눈다(고름).** 첫 PR 은 지금 고칠 수 있는 열다섯과 처분 열, 둘째 PR 은 막힌 열을 막던 PR 들이 머지된 뒤에. 얻음: 절반 넘게 지금 끝나고 기다리는 동안 낡는 항목이 준다. 내줌: 승인 표와 전체 테스트 대조가 두 번씩 든다.
- **나. 다 기다렸다가 한 번에.** 얻음: 승인 표도 대조도 한 번. 내줌: 남의 일정에 묶이고, 그사이 같은 파일이 더 바뀌면 조사한 근거가 낡는다 — 오늘만 막힌 파일이 둘 늘었다.
- **다. 고치기와 지우기를 따로.** 얻음: 지우기 승인이 다른 변경과 섞이지 않는다. 내줌: 지우는 확인이 셋뿐인데 PR 과 대조가 그만큼 더 든다.

## 설계

### §1 항목 표

「보안」 칸은 설계자의 판정이다 — 계획이 `docs/testing.md` 「보안 갈래」 목록으로 확인마다 다시 판정하고, 애매하면 보안 갈래로 다룬다.

**첫 PR — 고침 열둘**

처음에는 열다섯이었다 — 구현 때(2026-12-05) 열린 PR #391 이 `test_critiquing_artifacts_skill.sh` · `test_stage_prose_trim.sh` 를 건드리고 있어, 그 두 파일의 셋(266-18 · RC60 · RC61)을 둘째 PR 로 옮겼다(Handoff Context 의 「첫 계획의 첫 과제가 볼 것」 규칙).

| 항목 | 자리 | 지금의 빈틈(재현) | 고치는 꼴 | 보안 |
|---|---|---|---|---|
| 266-6 | `plugins/quality-gates/tests/test_governance_no_capability_caps.sh:223-225` | 세 파일을 통째로 이어 부분 문자열을 찾는다 — 문장을 다른 문단으로 옮겨도 통과 | `plugin-audit` SKILL 은 그 문장이 든 걸음 줄로 좁힌다. README 둘의 확인은 지운다(§3 승인 표) | — |
| 266-8 | `plugins/project-init/tests/test_post_tool_use.py:792-797` | `docs` 를 뺀 규칙이 아무 접두도 받지 않게 돼도 통과 | 같은 시험에 다른 접두(`chore/x` 등)가 여전히 받아진다는 양성 대조를 더한다 | — |
| 266-16 | `plugins/spec-distill/tests/test_conductor_e2e.sh:57` | 종료 코드 2 만 본다 — 다른 까닭의 2 도 통과 | 지운다(§3 승인 표) — 사유까지 무는 확인이 따로 있다 | — |
| 268-5b | `plugins/spec-distill/tests/test_resume_candidate_names.sh:36` | 루트 글자 검사(`_UNSAFE_ROOT_CHARS`)를 지워도 통과 — 루트에 위험 글자가 든 입력 · 이름에 줄바꿈이 든 후보가 없다 | 그 두 입력의 케이스를 더한다 | 든다 |
| 268-10 | `plugins/spec-distill/tests/test_bundle_coverage.sh:212` · `:218` · `:224` · `:243` | root 로 돌리면 `chmod 000` 이 읽기를 막지 못해 그 칸이 실패한다 | 레포의 선례 꼴로 root 일 때 그 칸을 건너뛰고 알린다 | — |
| RC25 | `plugins/spec-distill/tests/test_stage_words.sh:92` · `:155` | 줄 어디든 「옛 」 이 있으면 그 줄의 옛 층 글자가 모두 통과 | 「옛 」 이 층 글자 앞 가까이에 있을 때만 받는다(§2) | — |
| RC28 | `plugins/spec-distill/tests/test_legacy_literals.sh:33-34` | 3.12 전 파이썬에서 f-string 가운데 조각 · 이어 붙인 문자열 조각을 못 본다(3.9.6 에서 재현함) | 문자열은 표준 `ast` 로 읽는다 — f-string 의 글자 조각과 이어 붙인 문자열이 합친 값으로 나온다. 주석은 지금처럼 `tokenize` 로 읽는다(`## 있는 것 검토`) | — |
| RC88 | `plugins/spec-distill/tests/test_first_cell_check.py:101` | 구조 게이트를 실제로 지나는 픽스처가 풀리는 글 일곱 가운데 둘뿐 | 일곱 전부로 돌린다(레포 밖 클론에서 일곱 모두 통과함을 확인 — 약 2초) | 계획이 판정 |
| RC89 | `plugins/spec-distill/tests/test_reviewing_brief_residue.sh:635` | `vc_rc` 표의 `first_cell` 행을 머리만 문다 — 행에서 「차단」 을 지워도 통과 | 같은 파일의 `sm_row_ok` 꼴로 그 행 한 줄 안의 차단 · 다른 세션 갈래를 문다 | 계획이 판정 |
| RC92 | 같은 파일 `:605-630` | 판결 줄 없이 끝나는 갈래(`*)`)의 실행 칸이 없다 — 그 갈래의 `exit 1` 을 지워도 통과 | 스크립트가 판결 줄 없이 끝나는 실제 입력(예: 읽지 못하는 상태 파일 — 계획이 그 입력을 확인한다)으로 펜스를 돌려 종료 코드 · 알림 줄 · 번들 없음을 본다. 레포의 스크립트를 가짜로 바꾸지 않는다 | 계획이 판정 |
| RC103 | `plugins/quality-gates/tests/test_review_diff.sh:863-889` | 「다른 세션 접미 + 브랜치를 쥔」 자기 이름 꼴 worktree 케이스가 없다 | 그 조합의 케이스 하나를 더한다 | — |
| RC68 | `plugins/spec-distill/tests/test_check_brief.sh:2` | 머리 주석이 audit 를 「5섹션」 이라 부른다 | 주석을 지금 섹션 수로 고친다(확인 변화 없음) | — |

**둘째 PR — 고침 열셋(막던 PR 들이 머지된 뒤 — 아래 끝의 셋은 첫 PR 에서 옮겨 왔다)**

| 항목 | 자리 | 지금의 빈틈(재현) | 고치는 꼴 | 보안 |
|---|---|---|---|---|
| 265-13 | `plugins/spec-distill/tests/test_roadmap_status.sh:27` 의 `g()` | 자동 gc 가 픽스처의 pack 을 바꾸면 가끔 실패한다 | `g()` 에 자동 gc · 자동 유지 보수를 끄는 설정을 더한다(확인 변화 없음) | — |
| 266-4 | `shared/tests/test_docreview_profiles.sh:107-113` | 설계문서 프로필의 「없을 때만 낸다」 를 「때도 낸다」 로 바꿔도 통과 | 그 줄에 「없을 때만 낸다」 단언을 더한다 | 든다 |
| 266-5 | `plugins/spec-distill/tests/test_epic_conductor_skill.sh:109-121` | 옮김 대조 agent 의 규칙 문장 끝 뒤에 부정을 덧붙여도 통과 | 그 문장이 든 줄을 끝까지 문다 | 든다(설계자 판정) |
| 266-15 | 같은 파일 `:247-248` | 검색이 실패하거나 아무 파일도 못 집어도 「없음」 으로 통과 | 글롭이 집은 파일 수의 양성 짝을 두고 검색의 「없음」 과 「오류」 를 가른다 | — |
| 266-17 | `shared/tests/test_check_deps.sh:66-69` | 출력 어디든 「필요」 가 있으면 건너뜀으로 통과 | 건너뜀을 python · git · gh 의 멈춤 줄 꼴로만 받는다 | — |
| 266-19 | `plugins/spec-distill/tests/test_conductor_ledger.py:218-224` | 표지 풀기가 글만 내고 실제로 풀지 않아도 통과 | release 뒤 표지가 없음을 본다 | — |
| RC90 | `plugins/spec-distill/tests/test_interview_raw_source_entry.sh:132` | 「원자료」 한 낱말로 양의 짝이 서서 「모델이 줄인 글」 을 지워도 통과 | 지금 「모델이 줄인 글」 이 있는 파일은 그 낱말을 요구한다. 지금 없는 파일(`steelman.md`)은 지금처럼 「원자료」 로 둔다 — 그 글은 고치지 않는다 | — |
| RC101 | `plugins/spec-distill/tests/test_handover_repairs.sh:205` · `:208` | 파일 단위 부분 문자열이라 `tools:` 를 넓히고 본문에 옛 줄을 두면 통과 | 지운다(§3 승인 표) — frontmatter 줄과 데이터 문장 전체를 무는 확인이 따로 있다 | 든다 |
| RC102 | `plugins/spec-distill/tests/test_roadmap_draft_skill.sh:232` | 리다이렉트 차례 때문에 「No such file」 소음이 난다 | 리다이렉트 차례를 고친다(확인 변화 없음) | — |
| RC114 | `shared/tests/test_switch_tables.sh:373-378` | 맨이름이 나오는 파일 집합만 본다 — 그 파일이 뒤에 그 값을 읽어 무엇을 끄게 바뀌어도 통과 | 파일마다 그 이름이 나오는 자리의 수와 꼴을 함께 문다(§2) | 든다 |
| 266-18 | `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh:47` | E3 절의 `effective_max_rounds` 두 자리 가운데 하나를 지워도 통과 | 두 자리를 각각 문다 | — |
| RC60 | `plugins/spec-distill/tests/test_stage_prose_trim.sh:148` | `4옵션` 줄에 앞뒤 공백이 있으면 놓친다 | 앞뒤 공백을 받는 꼴로 센다 | — |
| RC61 | 같은 파일 `:158` | 경고 표 문장에서 `handoff` 를 빼도 통과 | 그 문장이 든 줄에서 `handoff` · `raw-source` 를 함께 본다 | — |

**처분만 — 열**

| 항목 | 처분 | 이유 |
|---|---|---|
| 266-3 | 대상이 사라짐 | PR #390(2026-12-05 머지)이 `CLAUDE.md` 의 `## 목차` 규칙 문장과 그것을 무는 확인(`test_governance_no_capability_caps.sh`), 본으로 삼으려던 같은 파일의 도우미 `cline` 을 함께 지웠다 — 고칠 확인이 없다 |
| RC62 | 이미 고쳐짐 | 커밋 `0a3135b16`(PR #368)이 번호 스캐너의 건너뛰기를 통째로 지웠다 — 끝 표지 짝 문제가 없다 |
| RC63 | 할 일 없음 | 금지 글자 `G1` · `G2` 와 겹치던 갈래 이름이 PR #359 로 사라졌다. 금지 목록은 그대로 둔다 — 빼면 줄이기다 |
| RC91 | 하지 않는다 — 대상 미정 | 「몇 부분 문자열 락이 뒤집기에 약하다」 가 어느 확인인지 정본(이슈 본문 · 앞선 설계의 미룸 · PR #303 본문 · 계획 4 의 약한 락 지도) 어디에도 없다. 후보를 골라 고치면 목록 밖 사냥이 된다 |
| RC93–RC97(다섯) | 그대로 둔다 | 심은 제목 · 결정 줄을 거절하는 시험이라 보안 갈래(믿지 않는 입력의 검증)다 — 글자 그대로 물어도 되고 지금 실제로 잡는다. 사유 낱말을 바꾸는 일이 생기면(E6) 이 다섯의 기대값이 함께 바뀐다 |
| RC36 | E6 이 받는다 | 따옴표 친 빈 값 사례의 기대값이 E6 의 머리 키 읽기 결정(RC34)에 달려 있다 |

### §2 고치는 법

- **하나씩, 실패를 먼저 본다.** 항목 하나를 고치고, 표의 「재현」 변이를 넣어 고친 확인이 실패하는지 보고, 되돌려 통과를 본다. 변이 전에 커밋하고 되돌린 뒤 작업 트리가 깨끗한지 본다. 변이는 지우기만 하지 않는다 — 표가 적은 재현(뒤집기 · 옮기기 · 덧붙이기)을 쓴다.
- **보안 갈래는 변이 넷과 양성 대조.** 삭제 · 추가 · 반전 · 형태 바꾸기로 실패를 보이고, 그 변이 넷 가운데 고치기 전 확인이 통과시키는 것이 하나 이상 있음을 보여 계측기가 살아 있음을 보인다.
- **새 리터럴은 그 자리에 하나뿐인 글자로.** 머리나 다른 문단이 같은 글자를 대신 만족시키지 않는지 본다.
- **RC25 — 「옛 」 규칙 좁히기.** 2026-12-05 에 재 봤다: 지금 받는 줄은 스물이고, 「옛 」 이 층 글자 앞 열 글자 안에 있을 때만 받게 좁히면 열일곱은 그대로 받고 셋이 새로 걸린다 — `references/research-claims.md:38` · `references/roadmap-ontology.md:21` · `skills/context-build/SKILL.md:74`. 셋 다 옛 기록을 가리키는 글이다. 그 글은 고치지 않는다 — 시험의 면제 목록에 이유와 함께 올리거나 「같은 구절」 로 읽는 다른 좁히기를 계획이 고른다. 받은 줄 수를 숫자 하나로 고정하지는 않는다(자리가 바뀌어도 합이 같으면 통과한다).
- **RC114 — 맨이름 확인.** 그 이름이 나오는 파일 셋 가운데 값을 읽어 끄는 자리가 둘이고 하나는 이름만 싣는다는 것을 지금 확인은 주석으로만 말한다. 파일마다 그 이름이 나오는 줄의 꼴(읽는 자리인지 · 이름만 싣는 자리인지)을 문다 — 정확한 꼴은 #387 머지 뒤의 파일에서 계획이 정한다.
- **268-10 — root 가드.** root 가 아닌 환경에서는 그 칸들이 지금과 똑같이 돈다. root 에서는 지금도 통과하지 못하던 칸이라 지키던 것이 줄지 않는다고 본다(설계자 판정) — 승인 표에 올리지 않는다.
- **266-8 — 읽기.** 항목 글 「branch 양성 대조에 chore/x」 는 「`docs` 를 빼면 거절」 변이 시험에 양성 대조를 더하라는 뜻으로 읽는다(설계자 판정). 네 접두를 받는 시험에는 `chore/x` 가 처음부터 있었다.

### §3 지우는 확인의 승인 표

`docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 의 다섯 칸이다. 지우는 커밋은 이 표가 승인된 뒤에만 만든다. PR 본문에 표를 그대로 싣고 `docs/removed-tests.md` 에 그 문서의 규칙대로 줄을 남긴다.

- **승인하는 사람은 사용자이고, 묻는 것은 지휘자다.** 구현 담당자는 승인을 묻지 않는다 — 계획에 승인을 기다리는 멈춤을 넣지 않는다.
- **첫 PR 의 표**는 이 설계를 승인받을 때 지휘자가 표를 따로 보여 함께 승인받는다. 설계가 승인됐으면 첫 PR 의 표도 승인된 것이다. 설계 리뷰가 설계자 판정을 뒤집어 행이 늘거나 바뀌면 바뀐 표를 다시 보여 승인받는다.
- **둘째 PR 의 표**는 둘째 계획을 쓰기 전에 지휘자가 그때의 파일에서 다시 확인해 사용자에게 다시 보여 승인받는다 — 설계 승인만으로는 지우지 않는다.
- 구현 중에 표와 실제가 다르면(겹침 상대가 바뀌었다 · 지울 줄이 달라졌다) 담당자는 지우지 않고 지휘자에게 돌려보낸다.

**첫 PR**

| 테스트(파일과 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `plugins/spec-distill/tests/test_conductor_e2e.sh:57` 「원장에 approval 하위 명령이 없다」 | 둘째 줄 — 같은 것을 다른 테스트가 지킨다 | 지운 하위 명령 `approval` 이 되살아나지 않는다 | 열어 봤다 — `test_conductor_ledger.py:208-216` `RetiredApproval` 이 종료 코드와 사유(「invalid choice」 · `'approval'`)를 함께 문다 | 아니다 |
| `plugins/quality-gates/tests/test_governance_no_capability_caps.sh:223-225` 의 README 두 파일 몫(`plugins/quality-gates/README.md` · `plugins/plugin-audit/README.md`) | 첫째 줄 — 깨져도 누구에게 무엇이 잘못되는지 댈 수 없다(README 는 사람만 읽는 글이라 「글을 무는 확인」 의 대상이 아니다) | README 가 「락 · 스크립트 · skill 이면 그것을 고친다」 를 말한다 | 겹침이 아니다 — 옮길 상대가 없다. 지운 뒤 그 문장을 무는 확인은 `plugin-audit` skill 의 것 하나만 남는다(정본이던 `CLAUDE.md` 의 문장과 그 확인은 PR #390 이 지웠다 — 사용자가 이 사실을 보고 그대로 지우기로 했다, 결정 기록 B6) | 아니다 |

**둘째 PR** — 아래는 지금 본 꼴이다. 승인은 위 규칙대로 그때 다시 받는다.

| 테스트(파일과 케이스) | 판정 | 지키던 것 | 겹침 상대를 열어 봤는가 | 보안 확인이 섞였는가 |
|---|---|---|---|---|
| `plugins/spec-distill/tests/test_handover_repairs.sh:205` · `:208`(범위 조사 agent 의 데이터 문장 · `tools:` 양의 짝) | 둘째 줄 — 같은 것을 다른 테스트가 지킨다 | 범위 조사 agent 의 `tools:` allowlist 가 그대로다 · 데이터 문장이 남아 있다 · 같은 파일 `:206` · `:207` 의 부재 확인(옛 설계 번호가 없다)의 양의 짝 | 열어 봤다 — `test_coverage_mapper_frontmatter.sh:23`(frontmatter 줄 전체) · `:81`(데이터 문장 불릿 전체 같음 — PR #380 이 더함) | 섞였다 — `205` · `208` 둘 다(Law 2 allowlist · agent 정의의 규칙) |

- 첫 PR 의 둘째 행은 겹침이 아니라 「사람만 읽는 글」 이 이유다 — 설계 대화에서 설계자가 「겹치는 셋」 으로 뭉뚱그려 말했고 이 표가 바로잡는다.
- 둘째 PR 의 행은 PR #380 이 머지된 뒤에만 성립한다(§4).
- 둘째 PR 의 두 줄을 지우면 같은 파일 `:206` · `:207` 의 부재 확인이 그 파일 안에서 짝을 잃는다(그 파일이 범위 조사 agent 정의를 무는 줄은 이 넷뿐이다). 둘째 PR 의 다시 확인에서 그 짝이 어디에 남는지 — 다른 파일의 확인을 짝으로 본다 · 같은 파일에 좁힌 짝을 남긴다 — 를 정해 그때의 승인 표에 적는다.

### §4 둘째 PR 의 문

- 둘째 PR 의 브랜치는 `feature/issue-337-test-locks-2` 다. 로드맵 E7 블록의 `브랜치:` 줄에 두 브랜치를 적는다(첫 PR 이 그 줄을 함께 싣는다). 로드맵 상태 계산은 한 블록의 브랜치가 모두 머지돼야 그 에픽을 끝난 것으로 세고 그 전에는 「일부 머지 1/2」 로 센다 — 첫 PR 이 머지돼도 E8 은 둘째 PR 을 기다린다.
- 둘째 PR 은 기다리는 PR 일곱이 모두 머지되거나 닫힌 뒤에 시작한다 — 파일을 막는 여섯(#370 · #374 · #384 · #385 · #387 · #389)과 RC101 의 겹침 상대를 더하는 #380(E3)이다. 일부만 끝났으면 기다린다 — 둘째 PR 을 또 나누지 않는다. 기다리는 대상은 이 일곱으로 고정한다.
- RC101 의 지우기는 PR #380 이 머지된 뒤에만 한다 — 겹침 상대의 한쪽(`test_coverage_mapper_frontmatter.sh:81`)이 그 PR 에 있다. `:81` 은 그 PR 의 파일에서 센 줄 번호다(이 문서의 다른 줄 번호와 기준이 다르다). #380 이 머지되지 않고 닫히면 겹침 상대가 없으니 지우지 않고, 아래 다시 확인에서 처분으로 넘긴다.
- 첫 PR 에서 옮겨 온 셋(266-18 · RC60 · RC61)의 파일 둘은 열린 PR #391 이 건드린다. #391 은 기다리는 일곱에 더하지 않는다 — 일곱이 끝난 때에도 #391 이 열려 있으면 아래 「일곱이 끝난 때」 줄대로 그 셋만 놓고 사용자에게 한 번 묻는다.
- 시작할 때 항목 열셋을 그때의 파일에서 다시 확인한다. 이미 고쳐졌거나 대상이 사라진 항목은 고치지 않고 `## 미룸` 표에 처분을 적는다. 막던 PR 이 그 확인을 다른 꼴로 바꿨으면(예: #384 가 줄인 조각) 바뀐 꼴에서 빈틈이 남았는지를 본다.
- 일곱이 끝난 때 다른 열린 PR 이 둘째 PR 의 파일을 건드리고 있으면 문을 스스로 다시 닫지 않는다 — 지휘자가 그 항목만 놓고 사용자에게 한 번 묻는다(그 PR 을 더 기다린다 · 지금 고치고 그 PR 에 알린다 · 처분으로 넘긴다). 나머지 항목은 그대로 둘째 PR 로 간다.
- E8(이슈 닫기 회계)은 둘째 PR 이 머지된 뒤에 시작하므로 기다림 항목을 받지 않는다. 이슈를 닫는 때는 묶음의 사용자 결정대로다 — 이 일이 맡은 항목이 모두 끝난 뒤다.

### §5 판 · 기록

- 판을 올리지 않는다 — 두 PR 모두 테스트 폴더와 `docs/` 만 바꾼다(`CLAUDE.md` 의 판 올림 규칙에서 제외된 자리). 이유를 PR 본문에 적는다.
- PR 본문에는 항목마다의 고침 · 변이 결과 · 승인 표 · 처분 열하나를 싣는다.

## 있는 것 검토

찾은 곳은 이 레포 안(같은 테스트 파일의 다른 확인 · 다른 테스트 파일의 선례 · `docs/testing.md`)과 파이썬 표준 라이브러리다. 그 밖의 레포 밖은 찾지 않았다 — 있는 확인을 조이는 일이라 들여올 것이 없다.

- **같은 파일의 더 센 꼴**(레포 안) — `test_reviewing_brief_residue.sh` 의 `sm_row_ok`(표의 행 한 줄 안을 문다). 맞는 곳: RC89. 쓰는 꼴: 그대로 쓴다. (266-3 에 쓰려던 `test_governance_no_capability_caps.sh` 의 `cline` 은 PR #390 으로 사라졌다 — 266-3 은 처분으로 옮겼다.)
- **root 가드 선례**(레포 안) — `plugins/quality-gates/tests/test_publish_comment_sink.sh:496` · `plugins/spec-distill/tests/test_seed_provenance.sh:484`. 맞는 곳: 268-10. 쓰는 꼴: 같은 꼴을 쓴다.
- **이미 같은 것을 지키는 확인**(레포 안) — `test_conductor_ledger.py` 의 `RetiredApproval` · `test_coverage_mapper_frontmatter.sh`. 맞는 곳: 266-16 · RC101. 쓰는 꼴: 그쪽에 맡기고 겹치는 약한 확인을 지운다.
- **픽스처 목록 `LOADABLE`**(레포 안 — `test_raw_source_text.py:26-34`) — 맞는 곳: RC88. 쓰는 꼴: 그대로 가져다 쓴다.
- **시험의 면제 목록**(`test_stage_words.sh` 의 `EXEMPT` — 파일 · 글자 · 이유) — 맞는 곳: RC25 에서 새로 걸리는 세 줄. 쓰는 꼴: 계획이 이 목록과 다른 좁히기 가운데 고른다.
- **표준 라이브러리 `ast`**(플랫폼 기본 기능 — 같은 테스트 폴더의 15개 파일이 이미 `ast.parse` 를 쓴다) — 맞는 곳: RC28. 3.12 전 파이썬에서도 f-string 의 글자 조각과 이어 붙인 문자열을 합친 값으로 준다(3.9.6 에서 확인했다). 쓰는 꼴: 문자열은 `ast` 로 읽고, `ast` 가 버리는 주석은 지금처럼 `tokenize` 로 읽는다. f-string 몸통을 손으로 `{…}` 경계에서 가르는 길은 쓰지 않는다 — 중괄호 겹침 · `{{` · 서식 지정자를 흉내 내는 파서가 새 맹점이 된다.
- 직접 새로 만드는 장치는 없다.

## 상류 · 하류 연계

- **받는 곳.** 묶음(E7.md)의 항목 · E3(PR #380)이 더한 범위 조사 agent 확인(RC101 의 겹침 상대) · 막는 PR 여섯이 머지된 뒤의 테스트 파일.
- **넘기는 곳.** 처분 열하나와 고친 항목의 목록을 E8(이슈 닫기 회계)이 받는다. RC36 은 E6 이 받는다. RC61 이 무는 문장은 E5(글 수리)의 대상이기도 하다 — E5 가 그 문장을 바꾸면 이 확인의 낱말도 함께 고친다. RC89 의 고친 확인은 reviewing-brief SKILL 의 `vc_rc` 표 `first_cell` 행을 행 전체 글자로 문다(행 가운데 끼운 부정을 잡으려고 — 구현 판정) — E5 가 그 행의 글을 바꾸면 `test_reviewing_brief_residue.sh` 의 기대 글자를 함께 고친다.
- **되돌아오는 길.** 계획 · 구현이 「테스트 파일만으로는 못 고친다」(skill 글이나 코드를 고쳐야 한다)를 찾으면 그 항목을 고치지 않고 이 설계로 돌아와 사용자에게 묻는다. 승인 표 밖에서 확인을 지우거나 줄여야 하면 같다.
- **같은 상태를 읽는 표면.** 이 테스트 파일들은 테스트 정리 로드맵도 고친다 — 같은 줄을 서로 반대로 고치지 않게 PR 을 열 때 그 로드맵의 리더에게 알린다(사용자 S8). `docs/removed-tests.md` 는 여러 열린 PR 이 줄을 더하는 파일이라 머지 때 겹칠 수 있다 — 양쪽 줄을 다 남긴다. 이음매 담당은 이 에픽이다.
- **알릴 곳.** 테스트 정리 로드맵의 리더 · E5 · E6 · E8 을 맡을 세션(이 로드맵 안). 알리는 것은 지휘자다 — 다른 로드맵에는 그 로드맵을 지휘하는 세션으로 보내고, 보낸 내용을 PR 본문 `## 알린 곳` 절에 남긴다.

## 테스트할 자리

이 에픽은 새 자리를 만들지 않는다 — 있는 테스트 파일의 확인을 조이거나 더하거나(스물셋) 지운다(셋 — 한 항목은 둘 다). 자리마다의 「확인할 동작」 과 「잡는 것」 은 §1 항목 표의 「지금의 빈틈」 · 「고치는 꼴」 칸이 적는다. 묶어 보면 이렇다.

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| 규칙 문서 · skill · agent 정의 · 프로필의 행동 문장 | 문장이 그 자리에 있고 뒤집히거나 옮겨지지 않았다 | 잡는 것: 삭제 · 반전 · 자리 옮기기 · 끝 뒤 부정 / 못 잡는 것: 모델이 실제로 따르는가 | 266-4 · 266-5 · 266-6 · 266-18 · RC61 · RC89 · RC90 의 파일 |
| 믿지 않는 입력을 거르는 스크립트 경계 | 위험한 루트 · 줄바꿈 든 이름 · 판결 없는 출력 · 풀리는 글 일곱 꼴을 실제로 넣어 본 결과 | 잡는 것: 검사를 지우거나 갈래의 멈춤을 지우는 변경 / 못 잡는 것: 목록에 없는 새 입력 꼴 | 268-5b · RC88 · RC92 의 파일 |
| 옛 낱말 · 은퇴 이름의 부재 스캐너 | 스캐너가 놓치던 꼴(무관한 「옛 」 · f-string 조각 · 앞뒤 공백 · 값의 쓰임)을 본다 | 잡는 것: 그 꼴로 다시 들어온 옛 낱말 / 못 잡는 것: 스캐너 정규식 밖의 새 꼴 | RC25 · RC28 · RC60 · RC114 의 파일 |
| 명령줄 도구의 결과 | 종료 코드만이 아니라 실제 상태 · 사유를 본다 | 잡는 것: 글만 내고 일을 하지 않는 변경 · 다른 까닭의 같은 종료 코드 / 못 잡는 것: 상태 파일 밖의 부수 효과 | 266-15 · 266-17 · 266-19 · 266-8 · RC103 의 파일 |
| 시험 자체의 안정성 | 흔들림 · 소음 · root 환경에서의 거짓 실패가 없다 | 잡는 것: 해당 없음(확인 변화 없음) / 못 잡는 것: 다른 원인의 흔들림 | 265-13 · 268-10 · RC102 · RC68 의 파일 |

- 못 지키는 것: 고친 확인이 「다음에 올 다른 뒤집기」 까지 잡는지는 재지 못한다 — 표가 적은 재현 변이까지만 보인다.

## Acceptance Criteria

- AC1 — 두 PR 이 바꾸는 파일은 §1 항목 표의 테스트 파일 · `docs/removed-tests.md` · 이 설계문서 · 계획 · 로드맵(E7 블록의 `브랜치:` 줄 — 첫 PR)뿐이다. 플러그인 코드 · skill 글 · agent 정의 · reference · 프로필은 바뀌지 않는다.
- AC2 — 두 PR 의 고침 스물넷 가운데 확인을 조이거나 더한 항목마다, 표의 「재현」 변이를 넣으면 고친 확인이 실패하고 되돌리면 통과한다는 결과가 그 항목을 실은 PR 의 본문에 있다.
- AC3 — 보안 갈래로 판정한 확인마다 변이 넷(삭제 · 추가 · 반전 · 형태 바꾸기)의 실패와 양성 대조 결과가 PR 본문에 있다.
- AC4 — 지운 확인은 §3 승인 표의 것뿐이다. 지우기 전에 겹침 상대를 다시 열어 봤고, `docs/removed-tests.md` 에 그 문서의 규칙대로 줄이 있다.
- AC5 — 고친 테스트 파일마다 통과하는 확인의 수가 줄지 않았거나, 준 만큼이 승인 표의 행으로 설명된다.
- AC6 — RC25: 좁힌 규칙에서 새로 걸리는 줄은 글을 고치지 않고 처리했다 — 면제에 올렸으면 줄마다 이유가 있다. 받은 줄 수를 숫자 하나로 고정하는 확인을 두지 않았다.
- AC7 — 268-10: root 가 아닌 환경에서 그 네 칸이 고치기 전과 같은 수로 돈다. root 일 때는 건너뛰고 그 사실을 한 줄로 알린다.
- AC8 — 확인 변화가 없는 항목(RC68 · 265-13 · RC102)은 그 파일의 통과 수가 고치기 전과 같다. RC102 는 소음 줄이 더는 나오지 않는다.
- AC9 — 둘째 PR 은 브랜치 `feature/issue-337-test-locks-2` 에서, 기다리는 PR 일곱(§4)이 모두 머지되거나 닫힌 뒤에 시작했고, 항목 열셋을 그때의 파일에서 다시 확인한 결과(남아 있음 · 이미 고쳐짐 · 대상이 바뀜)가 계획에 있다. 둘째 PR 의 승인 표는 지우는 커밋 앞에 사용자가 다시 승인했다.
- AC10 — RC101 의 두 줄은 PR #380 이 머지된 뒤에, 겹침 상대가 `tools:` 줄과 데이터 문장 각각의 변이 넷(삭제 · 추가 · 반전 · 형태 바꾸기)을 잡는 것과 양성 대조(지울 두 줄만으로는 같은 변이 가운데 통과하는 것이 있다 — 계측기가 살아 있다)를 본 뒤에 지웠다. 그 결과가 PR 본문에 있다.
- AC11 — 처분 열하나가 `## 미룸` 표(항목 · 이유 · 받는 곳)에 있다.
- AC12 — 서른다섯 항목 전부가 두 PR 의 본문과 `## 미룸` 표 가운데 한 곳에 고침이나 처분으로 나온다.
- AC13 — 두 PR 모두 플러그인 판을 올리지 않았고 그 이유가 PR 본문에 있다.
- AC14 — PR 마다 본문 `## 알린 곳` 절에 테스트 정리 로드맵의 리더에게 알린 내용(바꾼 파일과 한 일)이 있다. 알리는 일은 지휘자가 PR 을 열 때 한다(구현 담당자의 과제가 아니다 — 담당자는 PR 본문 초안에 그 표를 채워 둔다). 그 로드맵을 지휘하는 세션에 닿지 못했으면 그 사실을 같은 절에 적는다.

## Files to Modify

- 첫 PR — `plugins/quality-gates/tests/test_governance_no_capability_caps.sh` · `plugins/quality-gates/tests/test_review_diff.sh` · `plugins/project-init/tests/test_post_tool_use.py` · `plugins/spec-distill/tests/` 의 `test_conductor_e2e.sh` · `test_resume_candidate_names.sh` · `test_bundle_coverage.sh` · `test_stage_words.sh` · `test_legacy_literals.sh` · `test_first_cell_check.py` · `test_reviewing_brief_residue.sh` · `test_check_brief.sh` · `docs/removed-tests.md` · `docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/roadmap.md`(E7 블록의 `브랜치:` 줄 — 설계 단계에서 이 브랜치에 커밋했다. 로드맵의 `## 결정 기록` 에는 줄을 더하지 않는다 — 묶음 에픽의 블록은 「결정」 줄을 받지 않아 상태 계산이 형식 오류를 낸다. 이 결정의 기록은 이 문서의 `## 결정 기록` B1 이다).
- 둘째 PR(브랜치 `feature/issue-337-test-locks-2`) — `plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh`(첫 PR 에서 옮김) · `plugins/spec-distill/tests/` 의 `test_roadmap_status.sh` · `test_epic_conductor_skill.sh` · `test_conductor_ledger.py` · `test_interview_raw_source_entry.sh` · `test_handover_repairs.sh` · `test_roadmap_draft_skill.sh` · `test_stage_prose_trim.sh`(첫 PR 에서 옮김) · `shared/tests/` 의 `test_docreview_profiles.sh` · `test_check_deps.sh` · `test_switch_tables.sh` · `docs/removed-tests.md`.
- 건드리지 않는 예약 파일 — `test_brief_bundle.sh` · `test_raw_source_text.py` · `test_seed_trust_boundary.sh`(RC93–97 은 둔다) · `test_legacy_names.py`(RC36 은 E6).

## Verification Plan

1. 항목마다 그 테스트 파일을 돌려 통과 수를 고치기 전과 견준다(AC5 · AC7 · AC8).
2. 항목마다 변이 → 실패 → 되돌림 → 통과를 보고 기록한다(AC2 · AC3 · AC10).
3. 고친 테스트 파일을 코퍼스로 읽는 다른 확인(테스트 안에서 그 파일 이름으로 찾는다)까지 넓게 돈다.
4. PR 의 바뀐 파일 목록을 AC1 의 목록과 견준다.
5. 전체 스위트는 머지 전 대조에서 한 번 돈다 — 새 실패가 없어야 한다.
6. 마지막 리뷰가 AC 마다 한 줄(구현됨 · 미룸 · 빠짐과 근거)로 보고한다.

## Rejected Alternatives

- **다 기다렸다가 한 번에 · 고치기와 지우기를 따로** — `## Approaches` 의 나 · 다.
- **겹치는 약한 확인을 지우지 않고 조인다** — 더 센 확인이 이미 지키는 것을 한 번 더 조여도 믿음이 늘지 않고 고칠 자리만 는다.
- **RC93–97 의 사유 낱말 대신 제목 · 줄 번호를 물게 바꾼다** — 보안 갈래의 확인을 바꾸는 일이라 변이와 승인 표가 다섯 번 들고, 지금도 실제로 잡는다.
- **RC91 을 후보(같은 파일의 `want(... in skill)` 줄들)로 정해 고친다** — 어느 줄인지 가를 근거가 없고, 열린 PR #384 가 바로 그 줄들을 짧게 줄이는 중이다.
- **RC28 을 머리 주석의 「알려진 한계」 로만 적는다**(이슈의 미룸 이유) — 목적이 「믿어도 된다」 라 테스트만으로 메울 수 있는 빈틈은 메운다.
- **RC25 에서 받은 줄 수를 스물로 고정한다** — 합이 같으면 다른 줄이 들어와도 통과한다.
- **RC90 에서 네 파일 모두 「모델이 줄인 글」 을 요구한다** — `steelman.md` 의 글을 고쳐야 한다(범위 밖).

## 번호 대조

| 번호 | 반영/기각 | 자리 또는 이유 |
|---|---|---|
| C1 | 반영 | Context — 이슈 #337 |
| C3 | 반영 | §1 — 다른 이슈의 테스트 파일 항목 열셋 |
| C9 | 반영 | Non-goals — 기준 밖 일곱은 넣지 않는다 |
| C13 | 반영 | Constraints — 막는 PR 표 · §4 |
| OQ10 | 반영 | Constraints · §4 · 상류 · 하류 연계 |
| OQ11 | 반영 | Non-goals |
| RC14 | 반영 | §3 — PR 마다 승인 표 하나 |
| RC60 | 반영 | §1 — #337 의 테스트 파일 항목(RC25 · RC28 · RC60–RC63 · RC88–RC97 · RC101–RC103) |
| RC73 | 반영 | §1 — 약한 락 다섯(RC88–RC92) · 사유 낱말 다섯(RC93–RC97) |
| RC90 | 반영 | §1 RC90(후보를 받는다) · 처분 RC91(대상 미정) |
| RC103 | 반영 | §1 RC103 |
| RC177 | 반영 | §1 265-13 — 대상은 `test_roadmap_status.sh` 의 `g()` 로 확인했다 |
| RC180 | 반영 | §1 처분 266-3 — 대상이 사라짐(PR #390) · `## 미룸` |
| RC181 | 반영 | §1 266-4 |
| RC182 | 반영 | §1 266-5 |
| RC183 | 반영 | §1 266-6 · §3 |
| RC184 | 반영 | §1 266-8 · §2(읽기) |
| RC185 | 반영 | §1 266-15 |
| RC186 | 반영 | §1 266-16 · §3 |
| RC187 | 반영 | §1 266-17 — 묶음이 든 #357 은 머지됐고 지금은 #374 가 막는다 |
| RC188 | 반영 | §1 266-18 |
| RC189 | 반영 | §1 266-19 — 묶음이 든 #355 는 머지됐고 지금은 #370 · #374 가 막는다 |
| RC193 | 반영 | §1 268-5b |
| RC197 | 반영 | §1 268-10 · §2 |
| RC212 | 반영 | Constraints — 경로 예약 · 알림 |
| RC229 | 반영 | Constraints — 열린 PR 은 2026-12-05 에 다시 셌다 |
| K10 | 반영 | Anti-goals · §4 — 그때의 파일에서 다시 확인 |
| K12 | 반영 | Anti-goals · §3 · AC4 · AC5 |
| S1 | 반영 | Context |
| S3 | 반영 | §1 — 열일곱 가운데 이 에픽 몫 열셋 |
| S8 | 반영 | Constraints · 상류 · 하류 연계 |
| S14 | 반영 | §1 — 「미확인」 으로 실린 것(265-13 의 대상 · 266-8 의 읽기 · 약한 락 둘)을 2026-12-05 에 다시 확인했다 |

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| 266-3 `## 목차` 규칙 문장을 무는 확인 | 대상이 사라졌다 — PR #390 이 그 문장과 확인을 함께 지웠다 | 없음 — 처분으로 닫는다 |
| RC62 번호 스캐너의 끝 표지 짝 | 이미 고쳐졌다 — 커밋 `0a3135b16`(PR #368) | 없음 — 처분으로 닫는다(E8 이 옛 표에 적는다) |
| RC63 금지 글자 `G1` · `G2` 의 거짓 실패 | 겹치던 갈래 이름이 PR #359 로 사라졌다 | 없음 — 처분으로 닫는다 |
| RC91 약한 락 ④ 「몇 부분 문자열 락이 뒤집기에 약하다」 | 어느 확인인지 정본에 없다 — 하지 않는다 | 없음 — 처분으로 닫는다 |
| RC93 · RC94 · RC95 · RC96 · RC97 사유 낱말 `heading_order` 를 글자로 무는 시험 다섯 | 보안 갈래라 글자 그대로 물어도 된다 — 그대로 둔다 | 없음 — 처분으로 닫는다 |
| RC36 `test_legacy_names.py` 의 따옴표 친 빈 값 사례 | 기대값이 머리 키 읽기 결정(RC34)에 달려 있다 | E6 |
| 266-19 표지 풀기 시험이 표지가 실제로 풀렸는지 보지 않는다 | 이미 고쳐졌다 — 같은 파일의 ReleaseThenClaim(커밋 99d7bb051 · 2026-11-29)이 release 뒤 다른 세션이 표지를 바로 얻는지로 문다. 둘째 PR 의 다시 확인에서 「표지를 지우지 않는」 변이를 그 시험이 잡았다 | 없음 — 처분으로 닫는다 |

## Metadata

- 에픽: E7(이슈 #337 후속 로드맵)
- 브랜치: `feature/issue-337-test-locks`(첫 PR) · `feature/issue-337-test-locks-2`(둘째 PR)
- 크기: 항목 서른다섯 — 고침 스물넷(첫 PR 열둘 · 둘째 PR 열둘 — 처음에는 열다섯 · 열이었고 구현 때 셋을 옮겼으며, 둘째 PR 의 다시 확인에서 266-19 를 처분으로 닫았다) · 처분 열하나. 계획 둘.

## Handoff Context

- **사용자가 정한 것**(2026-12-05): 목적(「믿어도 된다」 — 확인 수 늘리기가 아니다) · 겹치거나 값이 없는 약한 확인은 조이지 않고 지운다 · 보안 갈래의 사유 낱말 다섯은 둔다 · skill 글에 닿는 항목은 테스트 파일로 되는 데까지만 · 대상 미정 하나는 하지 않는다 · 묶음 밖 셋 가운데 둘은 넣고 하나는 E6 뒤 · 두 번에 나눈다. 앞의 여섯은 설계자가 제안했고 사용자가 「그래」 로 받았다. 설계 리뷰 1라운드 뒤에 넷을 더 정했다 — 둘째 브랜치를 로드맵에 적는다 · 기다리는 대상에 #380 을 더해 일곱으로 한다 · 변이 결과를 요구하는 기준(AC2)을 두 PR 전부로 넓힌다 · RC101 을 지우기 전의 변이는 넷과 양성 대조로 한다(AC10). 리뷰 3라운드 뒤에 둘을 더 정했다(기본 브랜치에 PR #390 이 머지된 뒤) — 266-3 은 대상이 사라져 처분으로 옮긴다 · README 두 확인은 `CLAUDE.md` 쪽 확인이 사라진 것을 알고도 그대로 지운다.
- **설계자가 정한 것**(사용자가 정하지 않았다 — 리뷰에서 고칠 수 있다): 「보안」 칸의 판정(특히 266-5 를 든다로 본 것) · 268-10 의 root 가드를 줄이기로 보지 않은 것 · 266-8 의 읽기 · RC25 의 좁히는 폭과 새로 걸리는 세 줄의 처리 방향 · RC90 에서 `steelman.md` 를 지금처럼 두는 것 · RC114 의 고치는 꼴 · README 두 확인의 판정을 「첫째 줄」 로 적은 것 · 둘째 PR 을 막는 PR 이 다 끝날 때까지 기다리는 것 · 기다리는 대상을 고정하고 그 뒤 겹침은 사용자에게 묻는 것 · RC28 을 표준 `ast` 로 읽는 것 · 승인 표를 묻는 때(첫 PR 은 설계 승인과 함께 · 둘째 PR 은 그때 다시) · 알림을 지휘자가 맡는 것 · RC92 를 실제 입력으로 돌리는 것 · 판을 올리지 않는 것.
- **계획은 둘이다.** 첫 계획(첫 PR)은 지금 쓴다. 둘째 계획은 §4의 문이 열린 뒤에 쓴다. 첫 계획의 과제 4(266-18 · RC60 · RC61)는 하지 않았다(열린 PR #391) — 둘째 계획이 그 셋을 받는다.
- **첫 계획의 첫 과제가 볼 것:** 기본 브랜치를 합친 뒤 첫 PR 의 열다섯 자리가 그대로인가(줄 번호가 아니라 글로 찾는다) · 그사이 새 PR 이 첫 PR 의 파일을 건드리는가(건드리면 그 항목은 둘째 PR 로 옮긴다) · 266-16 의 겹침 상대(`RetiredApproval`)가 그대로인가.
- **첫 PR 에서도 사라진 항목은 고치지 않는다.** 기본 브랜치를 합친 뒤 이미 고쳐졌거나 대상이 사라진 항목은 고치지 않고 `## 미룸` 표에 처분을 적는다(§4 의 둘째 PR 규칙과 같다) — 비슷한 다른 확인을 대신 골라 고치지 않는다. 승인 표의 행이 걸린 항목이면 지우지 않고 지휘자에게 돌려보낸다.
- **조사 기록.** 계획은 §1 항목 표(자리 · 빈틈과 재현 · 고치는 꼴)와 묶음(E7.md)의 확인 줄만으로 짤 수 있다. 설계 전 조사 기록은 git 이 추적하지 않는 지휘 파일이라 지휘자가 계획 담당자의 과제 글에 경로로 넘긴다 — 그 기록이 없어도 계획은 선다.
- **확인하지 못한 것**(조사 기록에서 옮김). 변이를 실제로 돌려 본 것은 RC28 · RC102 · RC88 · RC25 뿐이고 나머지 「재현」 은 읽어서 판단한 것이다 — 계획이 항목마다 실패를 실제로 본다. 265-13 의 흔들림 자체는 재현하지 않았다. 266-19 의 자리가 그사이 머지된 PR 의 변경과 실제로 겹치는지는 합쳐 보지 않았다. RC90 · RC91 의 정본(앞선 계획의 마지막 리뷰 원문)은 찾지 못했다.

## 지휘 기록

- 2026-12-05 · 설계 대화 — 사용자가 목적과 갈림 방향을 받았다(「그래」 — 설계자 제안: 목적은 「이 목록의 확인은 믿어도 된다」 · 겹치거나 값이 없는 약한 확인은 지운다 · 보안 갈래 다섯은 둔다 · skill 글에 닿는 둘은 테스트 파일로 되는 데까지 · 대상 미정 하나는 하지 않는다 · 묶음 밖 둘을 넣고 하나는 E6 뒤). 만드는 길은 「가」(두 번에 나눈다).
- 2026-12-05 · 설계문서 점검 — 계획을 짤 사람의 눈으로 읽은 agent(opus)가 질문 셋을 냈다: 승인 표를 언제 누가 묻는가 · 다른 로드맵에 누가 어떤 길로 알리는가 · 둘째 PR 의 기다림에 끝이 있는가. 셋 다 설계자(지휘자)가 정해 문서에 적고 「설계자가 정한 것」 에 올렸다 — 사용자에게 따로 묻지 않았다. RC92 는 실제 입력으로 돌린다는 지적을 받아 고쳤다.
- 2026-12-05 · 설계 리뷰 1라운드 — 탐지 리뷰어의 지적 일곱을 재비판이 모두 확인했다(codex 는 사용 한도로 돌지 못했다). 고침 셋을 적용했다(09994bb62 — 줄 번호 · 조사 기록 · RC28 을 표준 ast 로 읽기는 설계자가 정했다). 「참고」 로 온 넷은 설계 글자와 수용 기준을 바꾸는 일이라 사용자에게 물었고 넷 다 권한 쪽을 받았다(결정 기록 B1–B4). 로드맵 E7 블록의 브랜치 줄에 둘째 브랜치를 더했다(이 브랜치의 커밋). 압축 뒤 세션 번호가 바뀌어 지휘 표지와 리뷰 표지를 사용자 답(「넘겨받는다 (권장)」)으로 넘겨받았다 — 고침 셋의 편집 등록은 그 전에 표지 확인 줄 없이 돌렸다.
- 2026-12-05 · 설계 리뷰 2 · 3라운드 — 2라운드: 사용자 결정을 옮긴 절 여섯을 사용자가 「현재 변경 유지」 로 받았고(D2.1–D2.6), 리뷰어의 참고 넷은 사용자 답(「고치고 3라운드 뒤 승인 (권장)」)으로 본문에 고쳤다(eac1ed36c). 3라운드(상한 안의 마지막): 고친 절 다섯을 사용자가 받았다(D3.7–D3.11). 그사이 기본 브랜치에 PR #390 이 머지돼 리뷰어가 사라진 확인(266-3)과 README 지우기 행의 틀린 전제를 찾았고 재비판이 확인했다 — 사용자가 처분으로 옮기기 · 그대로 지우기 · 추가 라운드 없이 진행을 골랐다(결정 기록 B5–B7). codex 는 세 라운드 모두 사용 한도로 돌지 못했다. 마지막 고침(B5 · B6 · 사라진 항목 규칙)은 리뷰어가 보지 않았다 — 표의 행 수는 지휘자가 기계로 대조했다(첫 PR 15 · 둘째 PR 10 · 처분 10).
- spec 승인 · 2026-12-05 · 「승인 — 계획 담당자에게 (권장)」
- 2026-12-05 · E3 머지 — PR #380 이 기본 브랜치에 들어갔다(머지 커밋 5846c914e). 둘째 PR 이 기다리는 일곱 가운데 #380 이 끝났고, RC101 의 겹침 상대(test_coverage_mapper_frontmatter.sh 의 데이터 불릿 전체 대조)가 기본 브랜치에 있다.
- 2026-12-05 · 계획 검토(첫 계획 docs/superpowers/plans/2026-12-05-issue-337-test-locks.md · 계획 담당자 세션 i337-e7-plan1) — 지휘자가 계획과 결과 보고를 읽고 「설계에 없던 결정 없음」 으로 갈랐다: 바꾸는 파일이 Files to Modify 의 첫 PR 목록 그대로이고, 계획이 정한 것(보안 갈래 판정 셋 · RC25 의 거리 규칙과 면제 · RC92 의 실제 입력 · RC28 의 정규식)은 설계가 계획에 넘긴 것이며, 더한 것(268-5b 의 위험 글자 셋 · RC89 의 행 하나뿐 확인 · RC28 의 문법 오류 스크립트 실패)은 같은 축의 값이다. 사용자에게 묻지 않았다(옮김 기록 relay-1). 실행 방식은 writing-plans 가 권한 Subagent-driven. 열린 PR #391 이 첫 PR 의 파일 둘(266-18 · RC60 · RC61 의 자리)을 건드리는 것을 계획 담당자가 찾았다 — 설계 규칙대로 구현 때 그 PR 이 열려 있으면 그 셋은 둘째 PR 로 간다. 지휘자가 과제 글에 적은 「열린 PR 은 첫 PR 파일을 건드리지 않는다」 는 틀린 확인이었다(셸이 파일 목록을 낱말로 나누지 않아 견주기가 헛돌았다).
- 2026-12-05 · 첫 계획 구현(구현 담당자 세션 i337-e7-impl1 · Subagent-driven) — 열두 과제 가운데 열하나를 했다. 과제 4(266-18 · RC60 · RC61)는 열린 PR #391 이 그 두 파일을 건드려 하지 않았고, 설계 규칙대로 둘째 PR 로 옮겼다 — 지휘자가 §1 · §4 · AC9 · Files to Modify · Metadata 의 수와 목록을 맞췄다(첫 PR 열둘 · 둘째 PR 열셋). RC89 는 과제 리뷰가 행 가운데 끼운 부정이 통과하는 것을 찾아 행 전체 글자 대조로 고쳤다(구현 판정 — 설계의 「차단 · 다른 세션 갈래를 문다」 보다 세다, E5 에 넘김). 기본 브랜치(5846c914e)를 합쳤다. 구현 대조 경고 다섯은 모두 받는 곳이 「없음 — 처분으로 닫는다」 인 처분 행이다. 전체 스위트는 머지 전 대조에서 돈다.
- 2026-12-08 · 둘째 PR 의 문 — 기다리던 일곱(#370 · #374 · #380 · #384 · #385 · #387 · #389)이 모두 머지됐다(마지막 #374 · 21c49008a). 브랜치 `feature/issue-337-test-locks-2` 를 기본 브랜치 21c49008a 에서 만들었다. 지휘자가 그때의 파일에서 다시 본 것: §3 둘째 PR 의 지울 줄은 `test_handover_repairs.sh` 207 · 210 이다(설계 때는 205 · 208) · 겹침 상대 `test_coverage_mapper_frontmatter.sh` 23 · 81 이 기본 브랜치에 있다 · 같은 파일 208 · 209 의 부재 확인의 짝은 「다른 파일의 확인을 짝으로 본다」 로 정했다(`lacks` 도우미가 파일이 없거나 비면 스스로 실패한다). 읽어서 확인했고 변이는 구현 담당자가 지우기 전에 한다(AC10).
- 2026-12-08 사용자 · 둘째 PR 의 승인 표(§3) 다시 승인 — `test_handover_repairs.sh` 207 · 210 을 지운다 — 「승인 — 둘을 지운다 (권장)」(「(권장)」 은 지휘자가 단 것)
- 2026-12-08 사용자 · 일곱이 끝난 때의 겹침(§4) — 열린 PR #391 이 266-18 · 266-5(같은 줄) · 266-15 · RC60 · RC61 · RC114(같은 파일)의 파일을 건드린다 — 「#391 머지를 기다린다 (권장)」(계획은 지금 쓰고 구현은 #391 이 머지되거나 닫힌 뒤에 시작한다). 열린 PR #427 · #396 이 266-19 · 265-13(과 266-5 · 266-15 의 파일)을 건드린다 — 「지금 고치고 그 PR 에 알린다 (권장)」(「(권장)」 은 지휘자가 단 것 · 알리는 일은 지휘자가 PR 을 열 때 한다)
- 2026-12-08 · 계획 검토(둘째 계획 docs/superpowers/plans/2026-12-08-issue-337-test-locks-2.md · 계획 담당자 세션 i337-e7-plan2) — 지휘자가 계획과 결과 보고를 읽고 「설계에 없던 결정 없음」 으로 갈랐다: 바꾸는 파일이 Files to Modify 의 둘째 PR 목록 안이고(`test_conductor_ledger.py` 는 바뀌지 않는다), 계획이 정한 것(RC114 의 줄 꼴 넷 · 266-15 의 양의 짝과 종료 코드 가르기 · 266-17 의 판정 함수 · 266-4 와 266-5 의 줄 전체 대조)은 설계가 계획에 넘겼거나 「고치는 꼴」 안이다. 다시 확인 결과: 열셋 가운데 열둘은 빈틈이 남아 있고, 266-19 는 같은 파일의 `ReleaseThenClaim`(커밋 99d7bb051 · 2026-11-29 — 설계 때 놓쳤다)이 재현 변이를 잡아 §4 규칙대로 고치지 않고 `## 미룸` 표의 처분으로 닫는다(과제 11). 사용자가 같은 날 266-19 를 「지금 고치고 그 PR 에 알린다」 로 답했으므로 달라진 사실을 사용자에게 알렸다. RC101 은 계획 단계 실측에서 겹침 상대가 변이 여덟을 모두 잡았다. 계획 대조: 계획에 없는 AC 없음(AC 14개). 실행 방식은 계획이 권한 Subagent-driven. 구현은 사용자 답대로 #391 이 머지된 뒤에 시작한다.
- 2026-12-09 · 둘째 계획 구현(구현 담당자 세션 i337-e7-pr2-impl · Subagent-driven) — 열두 과제를 모두 했다: 고침 열둘(RC101 은 승인받은 두 줄 지우기) · 처분 하나(266-19). 물음 하나(열린 PR #425 가 `test_roadmap_status.sh` 의 먼 자리를 건드린다)는 지휘자가 「265-13 을 한다 · 알린 곳에 올린다」 로 정했다(사용자 답 아님) — #425 는 그 뒤 머지됐다. 돌아온 뒤 지휘자가 기본 브랜치(4916abd5b)를 합쳤고(충돌 없음) 고친 테스트 파일 열하나를 다시 돌려 모두 통과했다. 전체 스위트는 돌리지 않았다.
- 2026-12-09 사용자 · 설계의 낡은 글자 고치기 — 266-19 가 처분으로 닫혀 머리 요약 · Goals 1 · §5 · 상류 하류 연계 · AC2 · AC11 · Metadata 의 수를 「고침 스물넷 · 처분 열하나」 로 고치고 미룸 표의 「AC9 · AC10 — 둘째 PR 이 채운다」 행을 지운다 — 「고친다 (권장)」(「(권장)」 은 지휘자가 단 것 · §5 와 상류 하류 연계의 두 자리는 같은 수라 지휘자가 함께 고쳤다). 옛 결정 기록 줄과 §1 표는 그대로 둔다.
- 2026-12-09 사용자 · 둘째 PR 열기와 머지 앞 테스트 대조 — 「연다 (권장)」 · 「고친 파일만 다시 돌린다 (권장)」(「(권장)」 은 지휘자가 단 것).
- 2026-12-09 · 머지 앞 qg 리뷰(PR #433 · 범위 4916abd5..d4bf6f41 · quality-gates 19.0.1) — 판정 「qg: clean · 막는 지적 0 · 선택 6 · 차등 새 실패 0 · e2e 안 함 · d4bf6f41c」. codex 는 사용 한도로 돌지 못했다(모델 다양성 없음). 제안 여덟(합쳐 여섯) 가운데 설계문서의 둘은 지휘자가 고쳤다 — Goals 2 의 「열」 을 「열하나」 로(같은 날 사용자 답 「고친다」 의 빠뜨린 자리) · 미룸 표와 다음 제목 사이 빈 줄. 테스트 파일의 제안 넷은 사용자에게 보였다. 보관: qg-E7-premerge-pr433-2026-12-09.

## 결정 기록

- B1 · 결정 · 2026-12-05 · 리뷰 1라운드 참고(한 에픽의 PR 둘과 이슈 닫기 에픽): 둘째 브랜치 feature/issue-337-test-locks-2 를 로드맵 E7 블록에 적는다(§4 · AC1 · AC9 · Files to Modify · Metadata) — 「둘째 브랜치를 로드맵에 적는다 (권장)」
- B2 · 결정 · 2026-12-05 · 리뷰 1라운드 참고(RC101 의 지우기가 기대는 PR #380): 기다리는 대상에 #380 을 더해 일곱으로 한다(§4 · AC9) — 「기다리는 대상에 #380 을 더한다 (권장)」
- B3 · 결정 · 2026-12-05 · 리뷰 1라운드 참고(변이 결과를 요구하는 기준의 범위): 두 PR 의 고침 스물여섯 전부로 넓힌다(AC2) — 「두 PR 전부로 넓힌다 (권장)」
- B4 · 결정 · 2026-12-05 · 리뷰 1라운드 참고(보안 확인을 지우기 전의 변이 수): RC101 은 변이 넷과 양성 대조를 본 뒤에 지운다(AC10) — 「변이 넷과 양성 대조로 (권장)」
- D2.1 · r2 · adopt · 25194812#r2.1 · "현재 변경 유지 — 둘째 PR 의 문" — finding 없이 바뀜: §4 둘째 PR 의 문 (modified)
- D2.2 · r2 · adopt · 93a5c0ad#r2.1 · "현재 변경 유지 — 수용 기준" — finding 없이 바뀜: Acceptance Criteria (modified)
- D2.3 · r2 · adopt · 6c8b9494#r2.1 · "현재 변경 유지 — 고칠 파일 목록" — finding 없이 바뀜: Files to Modify (modified)
- D2.4 · r2 · adopt · 0b7af0b4#r2.1 · "현재 변경 유지 — 브랜치 줄" — finding 없이 바뀜: Metadata (modified)
- D2.5 · r2 · adopt · 9cb89df0#r2.1 · "현재 변경 유지 — 목차 링크" — finding 없이 바뀜: 목차 (modified)
- D2.6 · r2 · adopt · ce639828#r2.1 · "현재 변경 유지 — 기록 한 줄" — finding 없이 바뀜: 지휘 기록 (modified)
- D3.7 · r3 · adopt · 25194812#r3.1 · "현재 변경 유지 — 기다림 문장" — finding 없이 바뀜: §4 둘째 PR 의 문 (modified)
- D3.8 · r3 · adopt · 6c8b9494#r3.1 · "현재 변경 유지 — 로드맵 줄 바로잡음" — finding 없이 바뀜: Files to Modify (modified)
- D3.9 · r3 · adopt · 7475106c#r3.1 · "현재 변경 유지 — 짝 노릇 적음" — finding 없이 바뀜: §3 지우는 확인의 승인 표 (modified)
- D3.10 · r3 · adopt · 899a4f4e#r3.1 · "현재 변경 유지 — 양성 대조 세기" — finding 없이 바뀜: §2 고치는 법 (modified)
- D3.11 · r3 · adopt · 93a5c0ad#r3.1 · "현재 변경 유지 — 첫 수용 기준" — finding 없이 바뀜: Acceptance Criteria (modified)
- B5 · 결정 · 2026-12-05 · 리뷰 3라운드 참고(기본 브랜치에서 사라진 확인 266-3): 처분 「대상이 사라짐」 으로 옮겨 고침 스물다섯(첫 PR 열다섯) · 처분 열로 한다(§1 · Goals · AC2 · AC11 · 미룸 · Metadata) — 「처분으로 옮긴다 — 대상이 사라짐 (권장)」
- B6 · 결정 · 2026-12-05 · 리뷰 3라운드 참고(README 두 확인의 지우기 근거): CLAUDE.md 쪽 문장과 확인이 PR #390 으로 사라진 것을 알고 README 두 확인을 그대로 지운다(§3 첫 PR 의 표) — 「그대로 지운다 (권장)」
- B7 · 결정 · 2026-12-05 · 재리뷰 상한에 닿은 뒤: B5 · B6 과 사라진 항목 규칙(Handoff Context)을 고친 글은 추가 라운드 없이 승인 질문으로 간다 — 「진행 옵션으로 (권장)」
- docreview 계수 — spec-distill-59ec298a/2026-12-05-issue-337-test-locks-design-13fa1de40a7d52a2 r1: advice_new=3 · advice_repeat=1 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-05-issue-337-test-locks-design-13fa1de40a7d52a2 r2: advice_new=3 · advice_repeat=1 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-05-issue-337-test-locks-design-13fa1de40a7d52a2 r3: advice_new=3 · advice_repeat=0 · mc_preexisting_new=0

### Deferred to plan

| # | 항목 |
|---|---|
| 9e3af541#r1.1 | 참고(component_relations) #4-둘째-pr-의-문 — 한 에픽을 PR 둘로 나누는데, 첫 PR 이 머지된 뒤 로드맵 상태 계산이 이 에픽을 끝난 것으로 세어 이슈 닫기 에픽이 열 항목을 기다리지 않고 풀리는 것을 막는 길이 문서에 없다. — 고치면: 셋 가운데 하나를 고른다 — ① 둘째 PR 몫 열 항목을 로드맵의 새 에픽으로 다시 나누고 이슈 닫기 에픽이 그것에 의존하게 한다 ② 한 에픽으로 두되 둘째 PR 의 브랜치 이름과, 첫 PR 머지 뒤 이슈 닫기 에픽을 누가 어떤 기록으로 붙잡는지를 §4 와 상류 · 하류 연계에 적는다 ③ 나누지 않고 다 기다렸다가 한 번에 낸다(Approaches 의 나). |
| 891a07be#r1.1 | 참고(data_flow) #4-둘째-pr-의-문 — 보안 확인 둘을 지우는 일은 아직 머지되지 않은 다른 PR 이 더할 확인에 기대는데, 그 PR 은 기다리는 대상에 없어 여섯이 끝났을 때 그 PR 이 안 끝났거나 닫혔으면 어떻게 하는지가 없다(RC101 · PR #380). — 고치면: 둘 가운데 하나를 고른다 — ① 기다리는 대상에 그 PR 을 더해 일곱으로 한다 ② 여섯이 끝났을 때 그 PR 이 머지되지 않았으면(닫힘 포함) 이 항목만 사용자에게 묻는 갈래(더 기다린다 · 지우지 않고 조인다 · 처분으로 넘긴다)를 §4 에 적는다. 어느 쪽이든 `:81` 은 기준 커밋이 아니라 그 PR 의 줄 번호라고 밝힌다. |
| 0b618227#r1.1 | 참고(testing) #acceptance-criteria — 고친 확인이 망가뜨리면 실패한다는 결과를 요구하는 기준이 첫 PR 의 열여섯에만 걸려 있어, 둘째 PR 에서 조이는 보안 갈래 밖 항목은 그 결과 없이도 통과한다(AC2). — 고치면: AC2 를 두 PR 의 고침 스물여섯 가운데 확인을 조이거나 더한 항목 전부로 넓힌다. |
| 0f5b74a6#r2.1 | 참고(ambiguity) #2-고치는-법 — 보안 갈래의 양성 대조를 「고치기 전 확인으로는 같은 변이가 통과한다」 로 적어, 변이 넷 모두가 옛 확인을 통과해야 하는 것으로 읽힌다 — 삭제 변이는 옛 확인도 대개 잡으므로 그대로는 채울 수 없다. — 고치면: §2 의 문장을 AC10 과 같은 세기로 맞춘다 — 「변이 넷 가운데 고치기 전 확인이 통과시키는 것이 하나 이상 있음을 보인다」. |
| 74de5cff#r2.1 | 참고(ambiguity) #3-지우는-확인의-승인-표 — 둘째 PR 에서 지우려는 두 줄은 바로 옆 「없어야 한다」 확인 둘의 양의 짝이기도 한데, 승인 표의 「지키던 것」 칸에 그 역할이 빠져 있다. — 고치면: 그 행의 「지키던 것」 에 「206 · 207 줄 부재 확인의 양의 짝」 을 더하고, 지운 뒤 그 두 부재 확인의 짝이 어디에 남는지(다른 파일의 확인을 짝으로 본다 · 같은 파일에 좁힌 짝을 남긴다 가운데 무엇인지)를 둘째 PR 의 다시 확인에서 볼 것으로 적는다. |
| a231cc98#r2.1 | 참고(ambiguity) #files-to-modify — 로드맵의 결정 기록 한 줄을 설계 단계에서 이미 커밋했다고 적었는데 로드맵 파일에는 이 에픽의 결정 기록 줄이 없다 — 어떤 줄을 누가 언제 적는지 계획이 알 수 없다. — 고치면: 괄호를 사실대로 고친다 — 브랜치 줄은 이미 커밋했고, 결정 기록 줄은 어느 사용자 원문을 인용해 누가(지휘자인지 구현 담당자인지) 첫 PR 의 어느 때 적는지 한 줄로 밝힌다. |
| ac267b44#r3.1 | 참고(feasibility) #1-항목-표 — 첫 PR 에서 고치겠다는 확인 하나가 지금의 기본 브랜치에는 이미 없다 — 「목차」 문장을 무는 확인과, 그것을 고칠 본으로 든 도우미가 함께 사라졌다(266-3). — 고치면: 기준을 지금의 기본 브랜치로 다시 잡는다 — 266-3 을 「대상이 사라짐」 처분으로 옮겨 고침 스물다섯(첫 PR 열다섯) · 처분 열로 고치고, 이 수를 적은 자리(머리 요약 · 목표 · 수용 기준 · 미룸 표 · 메타데이터 · 테스트할 자리)와 「있는 것 검토」 의 `cline` 줄, 「기본 브랜치가 움직였다」 줄을 함께 맞춘다. 다른 길: 문서는 그대로 두고 계획의 첫 과제가 발견해 처분으로 넘기게 한다 — 이 경우 승인받는 수(스물여섯 · 아홉)가 처음부터 사실과 다르다. |
| 1d9ab332#r3.1 | 참고(feasibility) #3-지우는-확인의-승인-표 — 설계 승인과 함께 승인받는 지우기 표의 README 행이 「같은 규칙의 정본(CLAUDE.md) 확인은 남는다」 고 적었는데, 지금의 기본 브랜치에는 그 정본 문장도 그것을 무는 확인도 없다. — 고치면: 행의 「겹침 상대」 칸을 지금 사실로 고쳐 표를 다시 보인다 — 「README 두 확인을 지우면 이 규칙 문장을 무는 확인은 plugin-audit SKILL 의 것 하나만 남는다(CLAUDE.md 의 정본 문장과 그 확인은 기본 브랜치에서 사라졌다)」. 그 사실을 보고 사용자가 지우기를 그대로 갈지, README 확인을 둘지 정한다. 「사람만 읽는 글」 이라는 판정 자체는 바뀌지 않는다. |
| e1b5b3be#r3.1 | 참고(handoff_incomplete) #handoff-context — 첫 PR 의 항목이 기본 브랜치를 합친 뒤 이미 고쳐졌거나 대상이 사라진 것으로 드러났을 때 무엇을 하는지가 없다 — 그 규칙(고치지 않고 미룸 표에 처분을 적는다)은 둘째 PR 쪽에만 적혀 있다. |

- 위 아홉 행은 모두 이 문서 본문에 이미 반영됐다(결정 기록 B1–B7 과 D2 · D3 줄) — 계획이 이 표에서 따로 받을 일은 없다.

## 판정

### docs/superpowers/plans/2026-12-05-issue-337-test-locks.md

- Ruling 1: DRAFT=$F/report/E7/pr-body.md, ACREPORT=$F/report/E7/ac-review.md (relay paths) instead of plan's pr1-body-draft.md / impl1-ac-report.md — relay (leader) is later and more specific — cost if wrong: leader looks at wrong file name; trivial rename.
- Ruling 2: implementers never run the full suite; only touched test files + files that read them by name — relay line 5 explicit — cost: none.
- Ruling 3: commits carry `Spec: docs/superpowers/specs/2026-12-05-issue-337-test-locks-design.md` + `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` — relay + session attribution.
- Ruling 4: PR #391 OPEN at 2026-12-05 16:23 → Task 4 (266-18 · RC60 · RC61) skipped, moves to 2nd PR; spec counts/file list NOT edited by me (leader fixes per relay); Task 12 does not add ## 미룸 rows for them (they are moved, not disappeared) — cost: leader adds rows if wanted.
- Task 1: complete (no commits; read-only). Ruling: no reviewer dispatched — Task 1 has no diff (read-only recheck); controller verified PR #391 OPEN itself and checked tree clean + DRAFT skeleton — cost if wrong: a miscounted location surfaces at the per-task mutation step (exit 9). Findings: only #391 overlaps; 15 locations match; 11 baselines match plan (0 fail). Note: LOADABLE count 2 because UNLOADABLE matches — `^LOADABLE` 1.
- Ruling 5: Task 3 implementer dispatched concurrently with Task 2 review — disjoint files; any Task 2 fix round waits until Task 3 is idle (mutate.py needs a clean tree) — cost: fix commit lands after Task 3 commits (harmless ordering).
- Task 8 Ruling (plan-mandated Important): fix it — add bad_root "줄바꿈" root case + record a 0x0a-removal mutation (old vs fixed) — spec §1/Review Focus 2: control chars are the unsafe set; one tab can't stand for the axis; test-file-only, adds checks (no reduction) — cost if wrong: one extra case (+3 checks).
- Task 10 Ruling (plan-mandated Important): fix — fc_row_ok keeps the sm_row_ok shape (extract the one row by key, count==1) but compares that row to the full expected row text (equality) — docs/testing.md 「보안 갈래」: 글자 그대로 물어도 된다 · 말 다듬기 조건 미적용; closes the insertion-position axis (end covered, middle not) — cost if wrong: any rewording of that SKILL row (e.g. by E5) turns RED and must update the expected text in the test; final review asked whether this departs from 있는 것 검토's sm_row_ok choice. Minor 3 (DRAFT truncation) folded in (DRAFT-only).
- Task 11: complete (no commits; checks 55·14·64·128·5·3 pass; AC1 list OK 11 tests + removed-tests.md). Ruling: no task reviewer for Task 11 — no diff; DRAFT goes to the final review — cost if wrong: DRAFT errors caught later by leader.
- Ruling 6: final fix wave = the reviewer's three "권함" minors (RC25 exemption blanks with \0 instead of "" so a trailing bare layer token isn't pulled into the 「옛 」 window — with mutation proof; add rb46rsnv to SIDS; assert pre-seeded bundle exists before RC92 run) + Task 12 Steps 2–4 (ac-review.md, spec ## 미룸 AC9·AC10 row, check_bundle_coverage --impl) — test-only tightenings within the same items; cost if wrong: 3 small commits to revert.
- Ruling 7: Important 1 (moved items in spec) left to the leader — relay line 16 says 「설계의 수와 파일 목록은 리더가 고친다」 — cost if wrong: leader adds rows before merge (flagged in result file).
- Ruling 8: finishing skill Step 1 (full suite) not run — relay: leader's locked pre-merge comparison is the only full run — cost if wrong: a cross-file failure surfaces at the leader's comparison instead of here.
- Ruling 9: finishing menu answered with the conductor's predetermined 「브랜치 그대로 두기」(3) — not a user choice; branch/worktree kept, no push/PR.

### docs/superpowers/plans/2026-12-08-issue-337-test-locks-2.md

- Ruling: 프리플라이트에서 막는 충돌 없음 — 계획 그대로 — 틀리면 리뷰 루프가 잡는다.
- Ruling: 266-19 처분 행은 그대로 — 이 PR 은 test_conductor_ledger.py 를 고치지 않아 겹침이 내용상 없다 — 틀리면 처분 행 한 줄을 빼면 된다.
- Ruling: 커밋 트레일러의 Co-Authored-By 는 실제로 일한 하위 agent 모델 이름을 쓴다(Task 3 은 Haiku 5.5) — 세션 attribution 지시가 각 agent 에 그 모델을 주고, 고쳐 쓰려면 HEAD 를 뒤로 옮겨야 해 금지에 걸린다 — 틀리면 리더가 머지 전 바꿀 수 있다.
- Ruling: 마지막 고침 물결 = DRAFT 승인 표를 다섯 칸으로 + test_handover_repairs.sh:3 머리 주석 + Task 12 Step 4(판정 · 구현 대조) — 리뷰어가 머지 전 고치기를 권한 것 가운데 테스트 · 초안 몫 — 틀리면 작은 커밋 하나를 되돌리면 된다.
- Ruling: 설계 ## 미룸 의 「AC9 · AC10 → E7」 행 · 설계 머리/Metadata/AC2 의 「고침 스물다섯 · 처분 열」 은 고치지 않고 리더에게 넘긴다 — 설계 글자를 바꾸는 일은 스스로 정하지 않는다(지휘 과제 글 31 줄) — 틀리면 리더가 머지 전 한 줄씩 고친다.
- Ruling: 끝내기 skill 의 전체 스위트는 돌리지 않는다 — 리더의 잠긴 머지 전 대조가 유일한 전체 실행이다(지휘 과제 글 5 · 8 줄) — 틀리면 파일 사이 실패가 리더 대조에서 드러난다.
- Ruling: 끝내기 메뉴는 지휘 절차가 미리 정한 「브랜치 그대로 두기」(3) — 사용자 답 아님 · push · PR 없음 — 틀리면 리더가 다른 걸음을 고른다.

## 구현 대조 — docs/superpowers/plans/2026-12-05-issue-337-test-locks.md

- 구현 대조: 구현 대조: 경고 5개 — 보고에 없는 AC 0개 · 미룸 표에 없는 미룸/빠짐 0개 · 받는 곳 없는 미룸 5개 · 받는 곳 검사 불가 0개 · 빠짐 0개
- 보고: AC 14개 중 구현됨 12 · 미룸 2(AC9 · AC10 — 둘째 PR) · 빠짐 0

## 구현 대조 — docs/superpowers/plans/2026-12-08-issue-337-test-locks-2.md

- 구현 대조: 구현 대조: 경고 6개 — 보고에 없는 AC 0개 · 미룸 표에 없는 미룸/빠짐 0개 · 받는 곳 없는 미룸 6개 · 받는 곳 검사 불가 0개 · 빠짐 0개
- 보고: AC 14개 중 구현됨 14 · 미룸 0 · 빠짐 0
