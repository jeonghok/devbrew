# 있는 테스트 정리 PR 4b-2 — spec-distill 정리(넷째 줄 줄이기) Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** 사용자가 승인한 PR 4b-2 판정 표(25–50행)대로 `plugins/spec-distill/tests/` 에서 문장 전체를 글자로 무는 확인을 그 뜻을 싣는 가장 짧은 낱말로 줄이고(넷째 줄), 표가 나눈 세 행(29 · 43 · 44)의 README · CHANGELOG 부분은 지우고(첫째 줄), 50행은 기대값의 출처를 손으로 적은 값으로 바꾼다(셋째 줄). 사라지는 확인은 첫째 줄 부분뿐이고 `docs/removed-tests.md` 에 한 줄씩 적는다(설계 §7).

**Architecture:** PR 4b-1(`feature/test-prune-spec-distill-b`)이 머지된 main 위에서 한다 — 두 PR 이 같은 테스트 파일 여섯을 고친다(과제 1 이 관문). 줄 번호는 이 계획을 쓴 HEAD `4516378c7`(main `580c1a1d` 를 합친 것) 기준이고, 과제 1 이 4b-1 을 합친 HEAD 에서 글로 다시 찾는다. 줄이기는 확인의 수 · 라벨 · 자리를 그대로 두고 리터럴만 짧게 바꾼다. 줄인 확인이 여전히 무는지는 줄인 단언마다 「옛 문장을 지운 사본에서 그 라벨이 ✗」 로 본다(물기 대조). 보안 범위 · #337 표 밖 · 남길 글자는 바이트 대조로 그대로임을 본다. 덧붙임 표의 새 세 파일(N1–N25)은 #367 · #368 머지를 한 번 보고 갈리는 갈래 과제이고, 48행은 고치지 않고 미룸 행으로 올린다.

**Tech Stack:** bash(`shared/tests/assert.sh` — `/usr/bin/env bash` 가 3.2 일 수 있다) · python3 3.9 · unittest · git.

**Spec:** `docs/superpowers/specs/2026-11-26-test-prune-design.md` — §2 · §4 대상 1 · 2 · 3 · §5 · §6 · §7 · `## 테스트할 자리`. 범위는 승인된 판정 표가 정한다: `/Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/relay/E4/table-pr4b2-final.md` 의 「먼저 볼 것」 · 「PR 4b-2」 절(25–50) · 「쓰는 조건 넷」 · 끝의 「사용자 답 (2026-11-29) — PR 4b-2」. 근거 원문은 같은 폴더 `table-pr4-a.md`(4b 절 25–50 · 부록 A). #337 목록은 `pr4-337-list.md` 와 `docs/superpowers/roadmaps/2026-11-29-issue-337-followup-brief/reason-sentences-disposition.md`(PR #364 가 잰 지금 나무의 자리). 새 세 파일의 행은 같은 폴더 `table-pr4b2x-final.md`(다시 읽은 담당자 B · 행 N1–N25 · 「B 가 모든 행에 거는 두 잣대」 · 「먼저 볼 것」). 승인 줄은 설계문서 `## 지휘 기록` 의 「표 승인 · 2026-11-29 · PR 4b-2」 와 「표 승인 · 2026-12-02 · PR 4b-2 덧붙임」. 앞 PR 계획은 `docs/superpowers/plans/2026-11-29-test-prune-spec-distill.md`(4a — 계측기 꼴)와 `docs/superpowers/plans/2026-11-29-test-prune-spec-distill-b.md`(4b-1). 표의 행은 아래에서 `4b-<번호>` 로 부른다.

**사용자 답이 정한 것(바꾸지 않는다).** 4b-29 distortion_devices 셋으로 나눔(첫째 README · major≥7 · 옛 7.0.0 절 / 넷째 문장 핀 / 둠 프로필 규칙) · 4b-43 team_docs · 4b-44 walk_docs 나눔(README · CHANGELOG 는 첫째, 나머지 넷째) · 쓰는 조건 넷 목록 「없음」 · 20초 미만 셋(conducting_loop · conducting_reference · interview_raw_source_entry)의 글자 핀은 넷째 줄 행으로 이 PR 에 붙인다(표가 커지면 따로 승인) · 36 · 43 · 48 은 #357 뒤 · 4b-2 는 4b-1 머지 뒤. 덧붙임(2026-12-02): 새 세 파일의 넷째 줄 표 승인 · loop :86 은 「지운다」(같은 파일 :88 이 지킨다) · 48행 「건너뛰고 미룸에」 · `SHARED` · `USED` 글자 묶음(27 · 30 · 37행) 「바이트 그대로」. 지휘자: 36행은 그대로 구현하고 「대상 없음 — #372」 공시 · loop · reference 행은 #367 뒤, interview 행은 #368 뒤(구현 때 머지되지 않았으면 그 파일 행은 미룸 행으로 올리고 나머지를 먼저 간다).

## 재판정 답 (2026-12-02 — 설계문서 「표 승인 · 2026-12-02 · PR 4b-2 덧붙임」)

계획을 처음 쓸 때 합친 HEAD 에서 승인 칸이 서지 않거나 승인 뒤 사용자 답과 부딪던 자리와 정해진 답이다.

| # | 자리 | 무엇이 어긋났나 | 정한 것 |
|---|---|---|---|
| G1 | 4b-48 `test_qg_review_readable.sh` | 승인 칸 「지키던 것: `--answered` · 판 3 만」 과 「기대는 곳: reference :189 · :213」 의 대상이 PR #372(593060d7a)로 사라졌다. 남은 긴 문장(결과 글 · reenter · carry-original · pre-merge-file)은 표가 본 것과 다른 확인이다 | 사용자: 「건너뛰고 미룸에」 — 과제 19 가 미룸 행 하나를 올린다(테스트는 고치지 않는다) |
| G2 | 새 세 파일 | 줄 범위가 있는 행이 없었다 | 사용자: 덧붙임 표(N1–N25) 승인 · loop :86 「지운다」 — 과제 18 |
| G3 | `SHARED` · `USED` 같은 글자 묶음 — 4b-27 · 4b-30 · 4b-37 | 4b-1 계획 K5 의 사용자 답(end_gates `$BSS` ⊇ `$SHARED` · `$USED` 는 한 리터럴로 묶는 확인이라 남김)과 27행 「USED 셋을 같은 PR 에서 맞춤」 이 부딪쳤다 | 사용자: 「바이트 그대로」(K1) |
| G4 | 4b-36 의 「보안 :190–195 둠」 · 「둠 :160–171」 | 대상이 PR #372 로 사라졌다 | 지휘자: 과제 17 대로 구현 · 「대상 없음 — #372」 공시 |

## AC 가르기

| AC | 과제 |
|---|---|
| AC1 · AC2 | 과제 21 Step 9(PR 본문 재료 — 승인 표 그대로 · 승인 줄 · 읽은 담당자 A · 다시 읽은 담당자 B · 갈린 행 29 · 43 · 44) |
| AC6 | 과제 1 Step 4(고칠 자리가 표의 행뿐) · 과제 21 Step 4(바뀐 파일 대조) |
| AC7 | 과제마다 「남길 글자 대조」 걸음(보안 범위 · K2 후보가 바이트 그대로) — 이 PR 은 보안 확인을 옮기거나 고치지 않는다. 고치게 되면 멈추고 보고한다 |
| AC8 | 「지운 것 기록 줄」 E1–E6 — 과제 9 · 14 · 18 의 기록 걸음 · 과제 21 Step 10(PR 번호) |
| AC9 | 「해당 없음」 — 이 PR 은 테스트 파일을 지우지 않는다. 과제 21 Step 4 가 `--diff-filter=D` 0 을 보인다 |
| AC10 | 과제 21 Step 3(§5 점검 · 테스트 다섯) |
| AC11 | 과제 20 |
| AC12 · AC14 | 과제 21 Step 4(금지 파일 · 판 올림 없음) |
| AC13 | 미룸 — 지휘자 대조(전체 스위트는 이 계획에 없다) |
| AC15 | 「없음」 — 사용자 답(줄인 뒤에는 쓰는 조건 2 를 벗어난다). 과제 21 Step 9 에 그대로 적는다 |
| AC16 | 「해당 없음」 — 이 PR 이 고치는 파일 가운데 §4 의 5 에 든 것이 없다. 리뷰가 확인한다 |
| AC3 · AC4 · AC5 · AC17 | 이 PR 몫이 아니다 — 리뷰가 「미룸 — 다른 PR(PR 1 · 2 · 3 · 로드맵 끝)」 으로 적는다 |

대조 스크립트에 주는 목록: `AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`.

## 설계에 없던 결정 (K 후보)

계획이 정했고 설계 · 표 · 사용자 답에 없던 것이다. 지휘자가 읽고 사용자에게 물을지 정한다. ✎ 는 보이는 결과(파일 · 기록 · 시험 수 · 남는 확인)를 바꾸는 것이다.

| # | 자리 | 정한 것 | 이유 | 다른 길 |
|---|---|---|---|---|
| K1 ✎ **사용자 답** | G3 — `SHARED` · `USED` | 바이트 그대로 둔다(사용자 2026-12-02 「바이트 그대로」) — end_gates 의 `SHARED` · `USED` 와 단언, dispatch_reference `USED` :93–94, review_handoff_order `USED` :254–255, review_handoff `want_bs` 의 그 두 문장 | 4b-1 K5 사용자 답이 이 묶음을 지키려고 단언을 남겼다 | 세 파일 함께 줄임 |
| K2 ✎ | 줄일 범위 안의 보안 후보 | 표가 보안 칸에 적지 않았지만 `docs/testing.md` 「보안 갈래」 여섯에 드는 것으로 읽히는 단언은 글자 그대로 둔다: 27 dispatch_reference :30 · :110(쓰기 권한 없는 agent — 리뷰어 규칙) · :128(`<hc from=…>` 글을 사용자 지시로 읽지 않음 — 믿지 않는 입력) · :56 · :59 · :62–64 · :67–68 · :84–85 · :119 · :121–123(worktree · 상태 브랜치 쓰기 울타리) / 34 parallel_recommend_docs :166(integration-reviewer 정의의 규칙) · :111 / 38 reviewing_brief_skill :436(탐지는 건너뛰지 않는다 — Law 2 문턱) · :444–445 / 29 distortion_devices :58(`force` 첫 토큰) · :103–105(reviewing-brief 수정 권한 표 — 리뷰어 규칙) / 41 seed_input_provenance :34–35 | 「보안 갈래」: 「애매하면 둔다」 · 판정자가 그때 적용한다(표 「A 가 사용자 몫으로 적었지만 그렇지 않은 것」 셋째). 이미 짧은 것이 많아 줄여 얻는 것도 적다 | 표대로 줄임 |
| K3 ✎ | #337 표 밖 넓힘 | PR #364 의 처분 표가 지금 나무에서 짚는 줄을 표 밖으로 더한다: 35 plain_gate_templates :46 · :142 / 39 saturation_reference :121 / 45 framing_raw_source :90 · :176 · :258 | 설계 §4 「이유 문장 열넷 … 그 문장을 무는 단언은 판정 표에 행으로 싣지 않는다」. 표는 #364 전 목록으로 범위를 잡았다 | 표의 범위 그대로 |
| K4 ✎ | 승인 뒤 생긴 단언 | BASE(`3d0d6c4d6`)에 있던 단언만 줄인다(리터럴 글이 그 뒤 바뀌었어도 같은 자리의 같은 확인이면 줄인다). BASE 뒤 새로 생긴 단언은 두고 보고에 「다음 정리 후보」 로 적는다: 28 decompose :106–111 · 30 end_gates :43–46 · 40 seed_at_path :108–111 · :113 · :123 · :167–170 · 49 roadmap_draft :48–51 · 36 reference 의 R9 · #372 새 상수(L_copy · L_ordermf · L_wab · L_bwa · L_resume · L_retwab · L_sentauto · L_nofile · L_noverdict) | 표는 BASE 의 글을 보고 판정했다 — 「표에 없는 테스트는 고치지 않는다」(설계 §2 걸음 3). 덧붙임 표(N1–N25)는 580c1a1d 를 읽었으므로 이 규칙 밖이다 — 그 행이 든 단언은 #357 이 더한 것도 줄인다. #367 이 더하는 새 긴 리터럴은 덧붙임 표 밖이라 둔다 | 범위 안이면 다 줄임 |
| K5 ✎ | 4b-47 `test_handover_repairs.sh` :152 라벨 | 4b-1 이 :150(번들 머리말 쪽)을 지운 뒤 :152 라벨의 「번들 머리말과 같은 차례」 가 거짓이 된다 — 줄이며 라벨을 「결과물 리뷰 skill 의 종료 2 사유가 이 차례」 꼴로 고친다 | 거짓 인용을 남기지 않는다 | 라벨 그대로 |
| K6 ✎ | 4b-37 :110–120 | :119(`GOT_BS == want_bs` 등호)만 문장마다 뜻 낱말 · 차례 대조로 줄인다. `want_bs` 원문(:81–97)은 둔다 — :125 루프(옛 지시 문장이 다음 세션 줄에 하나도 없다)가 원문으로 부재를 잰다. :111(F4 AC1 등호) · :118(개수 15) · :120(라벨 부재)과 F4 AC3(:139–151 — 4b-1 의 D17 받는 쪽)은 둔다 | 부재 단언을 짧은 낱말로 바꾸면 다음 세션 줄의 다른 낱말과 겹쳐 거짓 실패가 난다. :111 은 줄 하나의 꼴이라 동작이다 | 원문까지 줄임 |
| K7 ✎ | 4b-43 섞인 메서드 | README · CHANGELOG 와 다른 문서가 한 메서드에 섞인 것(`test_notice_not_enforcement_lives_here_and_in_readme_only` :53–57 · `HumanLines.test_readme_changelog_and_dependencies` :408–424 · `SessionWorkerDocs` 의 dependencies.md :498–510)은 README · CHANGELOG 단언만 지우고 메서드 이름을 남는 것에 맞춘다. dependencies.md 단언은 넷째 줄(뜻 낱말)로 | 표 「README · CHANGELOG 부분」 만 첫째다 | 메서드째 지움 |
| K8 ✎ | 지운 것 기록의 단위 | 행의 첫째 부분마다 한 줄 — E1(29) · E2 · E3(43 README / CHANGELOG) · E4(44) — 와 덧붙임 표의 지움 둘 — E5(loop :86 · 사용자 답) · E6(interview :169 N8 · 둘째) | 4b-1 K18 꼴 | 메서드마다 |
| K9 ✎ | 4b-33 도출 꼴 | `SURFACES` 의 SKILL 둘을 빼고 도출 `ls` 에 `"$PLUGIN_ROOT"/skills/*/SKILL.md` 를 더한다. README 는 열거로 둔다. 머리 주석을 남는 꼴로 고친다 | 표 「경로 셋 나열 → skills/*/SKILL.md 도출」. 지금 SKILL 일곱 · 참조 합 34개에서 세 토큰 0건(읽기 담당 실측) | 셋 모두 도출 |
| K10 | 물기 대조 | 줄인 단언마다 `$W/reduce-<과제>.tsv` 에 (라벨 · 대상 파일 · 옛 리터럴 · 새 낱말)을 적고, 새 커밋 사본에서 대상 파일의 그 문장(옛 리터럴을 품은 줄의 그 문장)을 지워 그 라벨이 ✗ 인지 본다(과제 2 `bite.sh`). 대상 문장이 다른 확인과 함께 사라져 「다른 라벨만 ✗」 이면 그 줄을 「함께 짐」 으로 적는다 | 줄인 낱말이 머리말 · 라벨 · 다른 문장으로 만족되면(헤더로 채워지는 함정) 줄인 단언이 공허해진다 — 표본 하나로는 못 본다 | 파일마다 표본 하나 |
| K11 | 낱말 고르기 | 새 낱말은 (1) 옛 문장 안에 있고 (2) 그 단언이 보는 범위(창 · 절 · 파일)에서 옛 단언이 요구한 수(`once` · `=1` 은 정확히 하나 · `count=2` 는 둘 · 있음은 하나 이상)를 지킨다. 라벨 문자열은 그대로 둔다 — 라벨이 리터럴로 만들어지는 루프(`"로드맵 정하기: $lit"` 꼴)만 함께 바뀐다 | 「글을 무는 확인」: 뜻을 싣는 가장 짧은 낱말 | — |
| K12 | 같은 문장을 두 테스트가 물 때 | 이 PR 이 둘 다 줄이면 같은 과제에서 같은 낱말로 줄인다: 25 :50 · :55 ↔ 35 :115–116 · 28 :53 ↔ 49 :69 · 31 SHARED ↔ 28 :170 · 26 :616 ↔ 46 :156 | 한쪽만 바뀌면 다음 정리에서 같은 문장을 두 길이로 읽는다 | 따로 |
| K13 ✎ | 4b-42 라벨 | 선택지 라벨은 `{label: "<라벨>"` 꼴로 줄인다(라벨 낱말만 쓰지 않는다) | 「확정하고 끝낸다」 3번 · 「확정 목록 수정」 3번 · 「brief만 종료」 2번이 B-1 창에 있어 라벨 낱말만으로는 공허하다(읽기 담당 실측) | 라벨 낱말만 |
| K14 ✎ | 4b-46 :156 | 「여섯 칸 문장 바로 뒤 같은 줄에 자리 문장」 이 이빨이라 이음매 `싣는다. 칸은 그 후보 항목` 을 남긴다 | 낱말 둘로 나누면 이웃 관계를 잃는다 | 낱말 둘 |
| K15 | 관문 | 4b-1 이 머지 전이면 과제 1 에서 멈춘다. 과제 18 은 #367 · #368 이 머지됐는지 한 번 보고 파일 묶음마다 두 갈래(머지됨 → 그 행을 줄인다 / 아님 → 그 파일 행을 미룸 행으로 올리고 다음으로)로 간다 | 지휘자 지시 — 같은 파일을 두 PR 이 동시에 고치지 않게(설계 §8) | — |
| K16 | 잠금 · 대조 스크립트 판 | 잠금은 `spec-distill/11.1.0/scripts/suite_lock.py`(지휘자가 다른 명령을 주면 그것), 묶음 대조는 같은 판의 `check_bundle_coverage.py` | 설치된 가장 새 판. 입력 줄의 9.3.0 도 있으니 계획 대조는 둘 다 돌렸다 | 9.3.0 |
| K17 | 기본 TMPDIR 한 바퀴 | 마무리에서 고친 파일을 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"`(링크 꼴)로 한 번 더 돈다 | 4a K15 · 4b-1 K19 선례 | — |
| K18 **지휘자 결정** | 겹친 승인 줄 | 브랜치 쪽 「판정 표 승인 · 2026-11-29 · PR 4b-2」 줄을 빼고, main 의 「표 승인 · 2026-11-29 · PR 4b-2」 줄에 없던 글(표 자리 · 담당자 · 넷째 줄 26행 · distortion 세 갈래 · README · CHANGELOG 는 첫째 · 쓰는 조건 목록 없음)만 그 줄에 접었다 — 계획 손질 커밋에서 했다 | 4a · 4b-1 선례 | 두 줄 다 둠 |
| K19 ✎ | 덧붙임 표의 잣대(과제 18) | B 표의 두 잣대를 그대로 쓴다 — 조건절 · 항목 몸통 낱말을 함께 문다(N1 · N4 · N12 · N14 · N21 · N22) · interview 의 변이 바늘 여섯(:225 · :234 · :240 · :246 · :252 · :255)을 단언과 함께 줄인다. 낱말은 B 가 걸음 글에서 센 「각 1회」 낱말이다 | 47689260b 가 핀을 넓힌 까닭(조건절 · 부정절을 지워도 통과) · 바늘이 제품 글을 그대로 물면 다듬기에 「변이 준비 실패」 | A 안 |
| K20 ✎ | `chain` 정의 자리(과제 18) | reference 의 `chain`(:270)과 `before`(:245)를 첫 쓰임(:240)보다 앞으로 옮기고, loop 에는 같은 꼴을 옮겨 둔다. 조각은 그 문장에만 있는 낱말로 고른다 | 쓰임보다 뒤에 정의된 함수는 셸에서 못 부른다 · 흔한 낱말(「qg 리뷰」 5회 · 「스위트 대조」 10회) 조각은 순서가 뒤집혀도 통과한다(B 표 N15 · N18 · N23) | — |
| K21 ✎ | N8 의 전제(과제 13 · 4) | 41행 seed_input_provenance :31 은 바이트 그대로 둔다(`S1` · `seed 가 아니라` · `원자료` 를 한 단언에서 함께 문다) — interview :169 를 지우는 N8 이 이 단언을 남는 쪽으로 댄다. 26행 interview_stage :1335 는 줄여도 되지만 지우지 않는다(N8 을 근거로 들지 않는다) | 셋이 서로를 근거로 모두 지워지는 고리를 막는다(B 표 N8 「남길 것」) | :31 도 줄임 |
| K22 ✎ **사용자 답** | 4b-48 | 테스트를 고치지 않고 설계문서 `## 미룸` 에 한 줄(과제 19) | G1 | — |

## Global Constraints

- **표에 없는 테스트는 고치지 않는다**(설계 §2 걸음 3). 고치는 파일은 아래 「파일 표」 뿐이다. 구현 중 새 후보를 찾으면 고치지 않고 보고에 적는다. K4 의 새 단언도 고치지 않는다.
- **줄이는 꼴(넷째 줄).** 확인 하나는 확인 하나로 남는다 — 단언의 수 · 꼴(`once` · `assert_contains` · `grep -cF =1` · `has` 등) · 보는 범위 · 라벨은 그대로 두고 무는 리터럴만 K11 의 낱말로 바꾼다. 「없어야 한다」 단언과 그 양성 짝은 짝째 남긴다 — 짝인 양성 단언을 줄이면 짝이 여전히 같은 문장을 무는지 본다. 스크립트가 글자로 읽는 자리(판결 줄 · 키 이름 · 명령 줄 · 펜스 표지 · 처분 줄 · 면제 문장)는 줄이지 않는다. 줄이기는 기록 줄을 남기지 않는다(`docs/testing.md` — 「확인을 옮긴 합치기와 줄이기는 남기지 않는다」).
- **남길 글자는 바이트 그대로.** 과제마다 「남길 글자」 목록(보안 범위 · K2 후보 · #337 표 밖 · K1 · `# guards:` · `--emit-scanned` · 다른 테스트가 읽는 줄)을 `$W/keep-<과제>.txt` 에 글 조각으로 적고, 과제 2 의 `keep.py` 로 옛 · 새 파일에서 그 조각이 든 줄이 바이트로 같은지 본다.
- **#337 표 밖은 손대지 않는다** — 조각: 「관례가 아니라 요구」 · 「상한 도달 · 판정 상한 도달」 · 「옛 audit 으로 구조 게이트를 돌려」 · 「남은 줄 때문에 진입 게이트가 다시 막는다」 · 「질문 재료 펜스를 돌리지 않고」 · 「문서 리뷰 엔진 몫의 결론」 · 「긴 초안도 가린 글로 쓰므로」 · 「매 라운드 같은 자리에서 막힙니다」 · 「채널을 실제로 읽었다는 주장」 · 「컨텍스트 쌓기가 seed 로 시작한 줄 몰라」 · 「판결을 찾지 못한 사건은」 과 `reason-sentences-disposition.md` 가 짚는 줄(K3).
- **지운 것 기록(설계 §7).** 지우는 자리(E1–E6)만 `docs/removed-tests.md` `## 항목` 끝에 한 줄씩 적는다. 꼴: `- <지운 날> · <테스트 파일 · 케이스> · 지키던 것: <한 문장> · 판정: <첫째 줄(지키는 것을 댈 수 없다) | 둘째 줄(같은 것을 다른 테스트가 지킨다)> · 지금 지키는 것: <경로 | 없음 — 받아들임> · PR #<번호>`. 날은 지운 커밋의 날, PR 번호는 PR 을 연 뒤 같은 PR 의 다음 커밋에서 채운다(과제 21 Step 10).
- **물기 대조의 꼴(K10).** `bash "$W/bite.sh" <reduce tsv> <커밋> <명령…>`. 기대: 줄마다 「물림」(그 라벨이 ✗) 또는 「함께 짐」(사유 한 줄). 「안 물림」 이 하나라도 나오면 그 낱말을 고쳐 다시 돈다. 변이 없는 사본은 실패 0(양성 대조). 변이 전에는 커밋해 둔다. 돌릴 때 `PYTHONDONTWRITEBYTECODE=1`.
- **같은 결과의 기준.** 셸 테스트는 ✓/✗ 라벨 목록(`^  [✓✗] ` 줄)과 `Total` 줄, python 은 `-v` 케이스 id 와 결과다. 줄인 과제는 수와 ✓ 가 같고 라벨은 K11 의 리터럴 라벨만 다르다. 첫째 줄 과제는 그 과제가 정한 뺌뿐이다.
- 새 파일을 만들지 않는다. 실행 비트를 바꾸지 않는다 — 고친 셸 테스트는 `git ls-files -s` 로 100755, python 테스트는 지금 모드 그대로다.
- 판을 올리지 않는다 — 바뀌는 파일이 `plugins/spec-distill/tests/` · `docs/` 뿐이어야 한다. `plugin.json` · `CHANGELOG.md` · `README.md` · `plugins/spec-distill/tests/test_stage_prose_trim.sh` · `docs/testing.md` · 제품 파일(`plugins/*/scripts/` · `agents/` · `skills/` · `references/` · `shared/`)을 바꾸지 않는다 — 변이는 사본에서만 건다.
- bash 3.2: 연관 배열 · `${v,,}` · `mapfile` 이 없다. `$v` 바로 뒤에 한글 · 「」 가 오면 `${v}` 로 쓴다. `$( )` 안에 here-doc 을 두지 않는다. Bash 도구의 셸은 zsh 다 — 파이프 종료 코드는 `bash -c` 안에서 잡는다. python 파일 읽기 · 쓰기에 `encoding="utf-8"` 를 쓰고, 긴 한글 줄은 인접 문자열로 나눈다. git 경로 꼴은 `'plugins/*/tests/*'` 다.
- **전체 스위트(`tools/suite/run-all.sh`)는 돌지 않는다.** 과제는 고친 파일과 그 파일을 읽는 레포 락만 돈다 — 기본 TMPDIR(`TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` — `/var` 링크 꼴)과 링크 없는 TMPDIR(지휘자 폴더를 푼 `TMPDIR="$(cd "$TMPDIR" && pwd -P)"`) 두 꼴로(과제마다 「돈다」 걸음은 둘 다). AC13 은 「미룸 — 지휘자 대조」.
- **시간은 대상 파일만, 공유 잠금 아래에서만**: `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/11.1.0/scripts/suite_lock.py run --lock /Users/jeonghokim/Downloads/devbrew/.claude/spec-distill/conductor/2026-11-20-test-method-rework-brief/files/suite-lock --owner e4-impl-sd-c --wait 7200 -- bash "$W/time.sh" <목록 파일> <결과 tsv>`. 지휘자가 dispatch 에 다른 잠금 명령을 주면 그것을 따른다. 잠금을 못 잡으면 잠금 없이 돌리지 않고 주인 · 잡은 시각을 보고한다.
- git: 커밋은 pathspec 으로만(`git add -- <경로>` · `git commit -m … -- <경로>`). Conventional Commits(`test(spec-distill): …` · `docs: …` · `docs(spec): …` — 설명은 한국어). 본문 끝에 `Spec: docs/superpowers/specs/2026-11-26-test-prune-design.md` 와 `Co-Authored-By: Claude <그 agent 의 모델 이름> <noreply@anthropic.com>`. 금지: `git stash` · `git checkout --` · HEAD 뒤로 옮기기 · 공유 임시 폴더 glob 삭제 · 다른 worktree 의 git. 격리 자리의 셸이 복합 명령을 막으면 스크립트 파일로 써서 `bash <파일>` 로 돈다.
- `TMPDIR` 은 지휘자가 준 폴더(예: `…/files/tmp/e4-impl-sd-c`)다. 기준값 · 보고 · 사본은 그 아래 `W=$TMPDIR/e4-pr4b2/` 에 둔다.
- **모델.** 구현 · 고침 · 과제 리뷰 · 마지막 리뷰는 Opus 다. 재기만 하는 걸음(과제 2)과 주석만 덜기(과제 20)는 Sonnet 을 허락한다. 띄울 때마다 superpowers subagent-driven-development 「Model Selection」 으로 고른 모델을 이름으로 지정하고 이유를 한 줄 적는다. 과제 리뷰어에게 「계획이 정한 낱말 규칙 · 계획이 쓴 테스트 코드」 를 그렇다고 밝힌다.
- 설계 · 승인 표의 판정 · 수용 기준을 바꿔야 할 것 같으면 스스로 정하지 말고 멈춰 지휘자에게 보고한다(BLOCKED — 행 · 다시 읽은 것 · 근거).

## Review Focus

1. **헤더로 채워지는 줄인 단언.** 줄인 낱말이 절 머리 · 라벨 · 같은 범위의 다른 문장에 이미 있으면 옛 문장을 지워도 통과한다 — 파일 전체를 보는 단언(`$RDALL` · `$RTXT` · `${CI_ALL[@]}` · roadmap_draft 의 `has` · saturation 의 `$SAT_FLAT`)에서 가장 잘 난다. 물기 대조(K10)가 줄인 단언마다 잰다.
2. **수를 세는 단언이 줄인 낱말로 깨진다.** `once` · `grep -cF =1` · `count=2` 는 짧은 낱말이 여러 번 맞으면 붉어진다(예: dispatch_reference :79 · :82 · :89 는 정확히 둘). 녹색 실행과 K11 의 수 확인으로 본다.
3. **양성 짝을 잃은 부재 단언.** 짝인 양성 단언의 리터럴이 짧아지면 부재 단언이 그 짝과 다른 문장을 보게 될 수 있다 — 과제마다 범위 안 부재 단언과 짝을 구현 보고에 한 줄씩 적는다(읽기 담당이 센 자리: 25 :54↔:53 · 26 :173–174↔:172 등 · 27 :38 · :40↔:36 · 28 :41–43↔:28 · 37 :120↔:119 · 41 :30↔:27–28 · 45 :123–124↔:121–122 · :186↔:184–185).
4. **변이 바늘이 옛 리터럴을 문다.** 같은 파일 안의 변이(`break_at` · `mutate` · `sed` 바늘)가 줄인 단언과 같은 전문을 바늘로 쓰면, 대상 글이 바뀔 때 「변이 준비 실패」 로 붉다. interview 의 바늘 여섯은 덧붙임 표대로 단언과 함께 줄인다(K19 — 줄인 바늘도 대상 글 안에서 정확히 한 번이어야 한다). 45 framing 의 바늘(:232–233 · :237 · :264–266)은 표가 말하지 않아 그대로 두고, 바늘과 줄인 단언이 같은 문장을 가리키는지만 맞춘다.
5. **링크 꼴 TMPDIR.** 고친 파일 가운데 임시 사본을 짓는 것(team_docs `test_logic_has_teeth` · framing · seed_at_path 이름 가드)은 마무리에서 기본 TMPDIR 로 한 바퀴 돈다(K17).

---

## 파일 표

`plugins/spec-distill/tests/` 기준(다른 폴더는 레포 기준). 「4b-1」 칸은 4b-1 이 같은 파일을 고치는지다 — 그 파일의 줄은 과제 1 이 다시 맞춘다.

| 파일 | 맡는 일 | 과제 | 4b-1 |
|---|---|---|---|
| `test_ask_material_wiring.sh` · `test_plain_gate_templates.sh` | 4b-25 · 4b-35 | 3 | — |
| `test_conducting_interview_stage.sh` | 4b-26 | 4 | — |
| `test_conductor_dispatch_reference.sh` · `test_review_handoff_order.sh` | 4b-27 · 4b-37 | 5 | 받는 쪽 · 돌리기만 |
| `test_end_gates.sh` | 4b-30 | 6 | 고침(4b-5 · 15 · R6) |
| `test_entry_guidance.sh` · `test_decompose_surface.sh` · `test_roadmap_draft_skill.sh` | 4b-31 · 4b-28 · 4b-49 | 7 | entry_guidance 고침(4b-6) |
| `test_superpowers_presence.sh` | 4b-42 | 8 | — |
| `test_distortion_devices.sh` | 4b-29(+E1) | 9 | — |
| `test_epic_conductor_skill.sh` · `test_no_wall_clock.sh` | 4b-32 · 4b-33 | 10 | 돌리기만 |
| `test_parallel_recommend_docs.sh` | 4b-34 | 11 | 고침(4b-9) |
| `test_reviewing_brief_skill.sh` · `test_saturation_reference.sh` | 4b-38 · 4b-39 | 12 | reviewing_brief 돌리기만(4b-14 상대) |
| `test_seed_at_path_handoff.sh` · `test_seed_input_provenance.sh` · `test_framing_raw_source.sh` | 4b-40 · 4b-41 · 4b-45 | 13 | seed_input_provenance 고침(4b-18) |
| `test_team_docs.py` · `test_walk_docs.py` | 4b-43 · 4b-44(+E2–E4) | 14 | — |
| `test_handover_repairs.sh` | 4b-46 · 4b-47 | 15 | 고침(4b-11) |
| `test_brief_line_readers.py` | 4b-50 | 16 | — |
| `test_qg_review_reference.sh` | 4b-36 | 17 | — |
| `test_conducting_loop.sh` · `test_conducting_reference.sh` · `test_interview_raw_source_entry.sh` | 덧붙임 N1–N25(갈래 — #367 · #368) | 18 | — |
| 위 파일 전부 | 이력 주석 · 꼬리표 | 20 | |
| `docs/removed-tests.md` | E1–E6 · PR 번호 | 9 · 14 · 18 · 21 | |
| `docs/superpowers/specs/2026-11-26-test-prune-design.md` | 합침 충돌 · `## 미룸`(4b-48 · 머지 안 된 덧붙임 파일 · 리뷰 후속) | 1 · 18 · 19 · 21 | |

`test_qg_review_readable.sh`(4b-48)는 고치지 않는다(G1).

받는 쪽 · 읽는 락으로 돌리기만 하는 것(`$W/receivers.txt`): `plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` · `shared/tests/test_charter_citations.sh` · `plugins/spec-distill/tests/test_begin_round_snapshot.sh` · `shared/tests/test_presence_corpus_behavior.sh`(:29 가 interview_stage 를 돈다) · `plugins/spec-distill/tests/test_interview_raw_source_entry.sh`(:19 · :88 이 interview_stage 의 `SKILL_LINE_CAP=` 줄을 읽는다) · `shared/tests/test_conducting_lock_targets.sh`(:54–58 이 plain_gate_templates 의 `# guards:` 를 변이) · `shared/tests/test_dispatch_disposition.sh`(처분 줄) · `plugins/spec-distill/tests/test_conducting_loop.sh` · `plugins/spec-distill/tests/test_conducting_reference.sh`(같은 문장을 함께 문다) · `plugins/spec-distill/tests/test_brief_review_meta.sh` · `plugins/spec-distill/tests/test_brief_codex_axes.sh`(4b-1 의 4b-14 짝 — reviewing_brief_skill 의 배선 줄) · `plugins/spec-distill/tests/test_proceed_gate_adopters.sh` · `plugins/spec-distill/tests/test_reviewing_brief_residue.sh`(`DEVBREW_MODEL_SKIP_EOF`) · `shared/tests/test_no_new_duplication.sh`.

## 지운 것 기록 줄 (E1–E4)

| # | 과제 | 테스트 · 케이스 | 지키던 것 | 지금 지키는 것 |
|---|---|---|---|---|
| E1 | 9 | `plugins/spec-distill/tests/test_distortion_devices.sh` · README 낱말 루프의 README 몫(:136–141) · Task 10 판 · 옛 7.0.0 절 · README 덜어 낸 것(:187–192) | README 가 왜곡 방지 장치 이름을 적고, plugin.json 판이 7 이상이며 CHANGELOG 7.0.0 절이 남아 있다 | 없음 — 받아들임 |
| E2 | 14 | `plugins/spec-distill/tests/test_team_docs.py` · README 단언(:56 · `Readme` :64–73 · `test_readme_names_the_read_side` :110–117 · `test_readme_names_the_new_commands` :168–172 · `test_readme_changelog_and_dependencies` 의 README 몫 · `SessionWorkerDocs` README 둘 :489–497) | README 가 팀 레포 배치 · 읽기 쪽 · 새 명령 · herdr-core 권장을 적는다 | 없음 — 받아들임 |
| E3 | 14 | `plugins/spec-distill/tests/test_team_docs.py` · CHANGELOG 단언(`test_readme_changelog_and_dependencies` 의 8.25.0 몫 · `test_changelog_has_session_workers_entry` :511–519 · `ReadSideVersion` :521–578 · `RulesVersion` :606–621) | CHANGELOG 의 그 일 절이 낱말로 고른 판에 있고 이미 깐 레포가 알 것을 적는다 | 없음 — 받아들임 |
| E4 | 14 | `plugins/spec-distill/tests/test_walk_docs.py` · `test_readme_and_changelog`(:208–216) | README 가 `walk_table` 을 적고 CHANGELOG 8.27.0 절이 하나이며 낱말 다섯을 싣는다 | 없음 — 받아들임 |
| E5 | 18 | `plugins/spec-distill/tests/test_conducting_loop.sh` · 걸음 4 기록 칸의 「허가 없이 바뀜」 이유 문장(:86 — N21) | 열린 리뷰의 결정 기록에 손으로 쓴 줄은 다음 리뷰에서 「허가 없이 바뀜」 으로 돌아온다는 이유 문장 | 같은 파일 :88 ①(열린 리뷰면 결정 줄 펜스) — 판정 「둘째 줄」 |
| E6 | 18 | `plugins/spec-distill/tests/test_interview_raw_source_entry.sh` · seed_input_s1 첫 연언(:169 — N8) | seed-input.md 가 §6 `S1` 은 seed 가 아니라 원자료라고 적는다 | `plugins/spec-distill/tests/test_seed_input_provenance.sh`(:31 — K21) — 판정 「둘째 줄」 |

E1–E4 의 판정은 「첫째 줄」, E5 · E6 은 「둘째 줄」 이다.

---

### Task 1: 관문 · main 합침 · 자리 다시 맞추기

**Model:** Opus(합침 충돌 풀이 · 4b-1 과 겹친 파일의 자리).

**Files:** `docs/superpowers/specs/2026-11-26-test-prune-design.md`(충돌만)

- [ ] **Step 1: 4b-1 머지 확인(K15)** — `git fetch -q origin` · `gh pr list --head feature/test-prune-spec-distill-b --state all --json number,state,mergeCommit`. `MERGED` 가 아니면 **여기서 멈추고** 지휘자에게 「PR 4b-2 과제 1 — PR 4b-1 머지 대기」 를 보고한다. `MERGED` 면 `git merge-base --is-ancestor <mergeCommit> origin/main` → 0.
- [ ] **Step 2: 합친다** — `git merge --no-edit origin/main`. 설계문서 충돌은 `merge-order-notes.md` 의 풀이로 푼다 — 미룸 표는 모든 행을 한 표에(먼저 머지된 쪽 행이 위 · 표 안 빈 줄 없음) · `## 판정` 은 하나 · `## 구현 대조 — ` 는 계획마다 한 절 · 지휘 기록은 main 줄을 먼저, 이 브랜치의 「표 승인 · 2026-12-02 · PR 4b-2 덧붙임」 줄을 그 끝에(4b-2 의 11-29 승인은 main 줄 하나에 접혀 있다 — K18). 확인: `grep -c '^## 판정$'` = 1 · `grep -c '^## 지휘 기록$'` = 1 · `grep -c '^## 구현 대조 — '` 가 `git show origin/main:<설계문서>` 의 같은 수와 같다 · `python3 plugins/spec-distill/scripts/roadmap_status.py docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md --json` 에 E4 FormatError 가 없다. 다른 파일 충돌이 나면 고치기 전에 보고한다.
- [ ] **Step 3: 받는 곳이 이 PR 인 미룸 행** — 합친 설계문서 `## 미룸` 에서 받는 곳 칸이 `E4 PR 4b-2` 로 **시작하는** 행만 `$W/deferred-pr4b2.md` 에 옮긴다(4b-1 이 보류 갈래를 이 PR 로 넘겼을 수 있다 — 4b-1 계획 과제 17 Step 7). 있으면 그 행의 일이 이 계획의 어느 과제인지 적고, 이 계획에 없는 일이면 멈추고 보고한다. 없으면 「없음」.
- [ ] **Step 4: 자리를 다시 연다(AC6)** — 아래 과제들의 줄 번호는 HEAD `4516378c7` 기준이다. 합친 HEAD 에서 과제마다 「줄일 범위 · 남길 글자 · 지울 자리」 를 **글 조각으로** 찾아 `$W/anchors.tsv`(과제 · 행 · 계획의 번호 · 지금 번호 · 같은 글인가)에 적는다. 4b-1 이 고친 여섯 파일은 번호가 옮겨 갔다 — 예측(4b-1 계획대로 갔을 때): entry_guidance 줄일 :51–54 → :37–40 · SHARED :16 → :15 · parallel_recommend_docs :165–174 → :143–152 · handover_repairs :151–152 → :150–151 · end_gates 는 :257–265 와 :75 가 빠지고 :69–70 이 바뀐다 · 덧붙임 세 파일의 줄은 과제 18 이 그 PR(#367 · #368)을 합친 뒤 따로 맞춘다 — #368 은 interview_stage 도 고쳐 과제 4 의 :1335 가 한 줄 위로 간다. 4b-1 이 이 계획의 줄일 범위 안 단언을 지웠거나 고쳤으면 그 줄은 건너뛰고 적는다. 글이 달라져 행의 판정이 서지 않는 자리가 있으면 그 행을 고치기 전에 BLOCKED 로 올린다.
- [ ] **Step 5: 합침 커밋 확인** — `git diff origin/main -- docs/superpowers/specs/2026-11-26-test-prune-design.md` 가 이 브랜치의 승인 줄과 이 계획 파일뿐임을 본다.

### Task 2: 기준값 · 계측기 · 고치기 전 시간

**Model:** Sonnet 허락(돌리고 재기만 — 계측기는 계획이 정한 꼴대로 쓴다).

**Files:** 없음(`$W/` — git 밖)

**Interfaces:**
- Produces:
  - `B0` — 이 과제 시작 HEAD(`$W/B0`).
  - `$W/targets.txt` — 파일 표의 테스트(과제 18 의 세 파일은 그 PR 이 머지돼 줄이는 묶음만 — 과제 18 Step 1 에서 기준값과 함께 더한다). `$W/receivers.txt` — 위 목록.
  - `$W/time.sh` · `$W/mut.py` — PR 4a 계획 과제 2 의 Interfaces 와 같은 꼴(4a · 4b-1 구현 폴더에 남아 있으면 복사).
  - `$W/before/<파일 이름>.labels` — 셸은 `^  [✓✗] ` 줄 전부와 `Total` 줄, python 은 `-v` 의 `^test_\S+ \(.*\) \.\.\. ` 줄.
  - `$W/bite.sh <reduce tsv> <커밋> <명령…>` — tsv 칸: 라벨(✓ 줄의 라벨 글 · 앞부분이면 충분) · 대상 파일(레포 상대) · 옛 리터럴 · 새 낱말. 줄마다 대상 파일에서 옛 리터럴을 품은 줄을 찾아(정확히 하나가 아니면 「무효 — 자리 N개」) 그 줄을 지우는 edit 로 `mut.py` 를 부르고, `.fails` 에 그 라벨이 있으면 「물림」, 없고 다른 ✗ 가 있으면 「함께 짐 — <✗ 라벨>」, ✗ 가 없으면 「안 물림」 을 `<tsv>.bite` 에 낸다. 대상 문장이 여러 줄에 걸치면 tsv 에 첫 줄 조각을 적는다.
  - `$W/keep.py <커밋 A> <커밋 B> <파일> <조각 목록>` — 조각마다 두 커밋의 파일에서 그 조각을 품은 줄을 찾아(각 쪽 정확히 하나) 바이트로 견준다. 다르거나 0 · 여럿이면 rc 1 과 그 조각. `git show <커밋>:<파일>` 로 읽는다.

- [ ] **Step 1: 기준값** — `git rev-parse HEAD > $W/B0`. `targets.txt` 를 하나씩 돌려 `before/<이름>.labels` 를 만든다. `receivers.txt` 도 돌려 rc 와 `Total` 을 `$W/receivers-before.tsv` 에. 실패가 있으면 이름과 케이스를 적는다(이 PR 이 만든 것이 아니다).
- [ ] **Step 2: 계측기 확인** — `test_seed_input_provenance.sh` 로 시험한다. (가) `bite.sh` 한 줄짜리 tsv(라벨 `S1` 쪽 · 대상 `plugins/spec-distill/skills/context-build/references/seed-input.md` · 옛 리터럴 「seed 가 아니라 원자료다」) → 「물림」. (나) 같은 tsv 에서 옛 리터럴을 없는 글자로 → 「무효」. (다) `keep.py "$B0" "$B0" plugins/spec-distill/tests/test_seed_input_provenance.sh <「audit_file:` 은 따라가지 않는다」 한 줄>` → rc 0. 하나라도 다르면 계측기를 고친다.
- [ ] **Step 3: 고치기 전 시간** — 잠금 명령으로 `bash "$W/time.sh" "$W/targets.txt" "$W/before-times.tsv"`.

### Task 3: 4b-25 · 4b-35 — ask_material_wiring · plain_gate_templates

**Model:** Opus.

**Files:** Modify `test_ask_material_wiring.sh:50,55-58,64-74,76` · `test_plain_gate_templates.sh`(#337 표 밖과 남길 글자 밖의 문장 핀)

- [ ] **Step 1: 남길 글자** — `$W/keep-3.txt`: ask_material `# guards:` :2 · `--emit-scanned` :12–23 · :39–48 · :84–145 의 단언 줄 / plain_gate `# guards:` :2 · `--emit-scanned` :8–15 · #337 표 밖 :46 · :134–142 · :156(K3). 
- [ ] **Step 2: ask_material 을 줄인다** — `grep -cF =1` 단언 열아홉(:50 셋 · :55–57 리터럴 여섯 · :64–74 열하나 · :76 하나)의 리터럴을 K11 낱말로(후보: :50 「「본문」 · 「상태」 · 「덧줄」 · 「전문」 줄을 그대로 싣고」 · :64 「표지를 푸는 펜스(참고 목록 · 계수 기록)보다 먼저 돈」 · :66 「참고 목록 펜스 뒤에는 질문 재료 펜스를 돌리지 않는다」 는 #337 조각과 다른 문장이니 줄인다 · :68 「`channel_lines` 로 넣는다」). =1 이 지켜지는지 파일마다 `grep -cF` 로 본다. :53–54(양성 짝 · `--fix-rows` 부재) · :60 링크 단언은 둔다. 표의 「문장 16」 은 실제 열아홉이다 — 범위(:50 · :55–57 · :64–76)가 정하는 것으로 읽는다.
- [ ] **Step 3: plain_gate 를 줄인다** — #337 표 밖 · 남길 글자 밖의 `assert_eq` · `assert_contains` · `assert_file_grep` 리터럴을 K11 낱말로. :115–116(S1 · STEP8)은 ask_material :50 · :55 와 같은 글자다 — Step 2 와 같은 낱말로(K12). 이미 짧은 것(「게이트 앞 글」 · 「Proceed」 · 「다음 단계」)은 둔다. 낱말 규칙 문장 수(:65) 같은 수 단언은 둔다.
- [ ] **Step 4: 돈다** — 두 파일 · `bash shared/tests/test_conducting_lock_targets.sh` · `bash plugins/quality-gates/tests/test_guards_coverage_bidirectional.sh` 실패 0. 라벨 목록이 `before` 와 같은 수 · 같은 ✓(K11 의 리터럴 라벨만 다름). `keep.py "$B0" HEAD` 를 두 파일에 → rc 0. 커밋 `test(spec-distill): ask_material_wiring · plain_gate_templates 가 문장 대신 뜻 낱말을 문다`(넷째 줄임 — 기록 줄 없음)를 `B3` 로.
- [ ] **Step 5: 물기 대조(K10)** — `$W/reduce-3.tsv` 를 `B3` 에 건다(명령 `bash -c 'bash plugins/spec-distill/tests/test_ask_material_wiring.sh; bash plugins/spec-distill/tests/test_plain_gate_templates.sh'`). 기대: 모두 「물림」 또는 「함께 짐」. 결과를 구현 보고에.

### Task 4: 4b-26 — conducting_interview_stage

**Model:** Opus.

**Files:** Modify `test_conducting_interview_stage.sh:121-1653`(둠 · 남길 글자 밖)

- [ ] **Step 1: 남길 글자** — `$W/keep-4.txt`: :86 · :558 · :896–915 · :1622–1641(끄기 스위치 문서 · README 등재) · :160–202 · `SKILL_LINE_CAP=604`(:603 — 꼴 `^SKILL_LINE_CAP=[0-9]+$` 를 interview_raw_source_entry 가 읽는다) · #337 :1119–1121 · 경계 :1320–1328(steelman-builder 정의의 반복 감지 규칙 — K2 와 같은 잣대로 둔다).
- [ ] **Step 2: 줄인다** — 범위 안 `grep -F` 계열 긴 리터럴(20자 이상 · 둠 밖 약 83개)을 K11 낱말로. 정규식 `grep -qE` · `has '…'` · 이미 짧은 라벨 리터럴(`{label: "확정하고 /compact 후` 꼴)은 줄이지 않는다. 파일 전체(`${CI_ALL[@]}`)를 보는 단언(:156 · :266 · :315 · :627 등)은 낱말이 다른 문장에 있으면 공허해지니 창 안 리터럴보다 길게 둔다 — 물기 대조가 정한다. :616 은 handover :156 과 같은 SKILL 줄을 문다 — 과제 15 Step 2 와 같은 낱말로(K12). :121 · :124 라벨 · :188 은 end_gates 와 겹치지만 각자 줄인다. :1335(seed 절의 「seed 가 아니라 원자료」)는 줄여도 되지만 지우지 않는다 — N8 을 근거로 들지 않는다(K21). #368 이 머지됐으면 :1335 는 한 줄 위다.
- [ ] **Step 3: 돈다** — 실패 0 · 라벨 수 같음 · `bash plugins/spec-distill/tests/test_interview_raw_source_entry.sh` · `bash shared/tests/test_presence_corpus_behavior.sh` 실패 0 · `keep.py` rc 0. 커밋 `test(spec-distill): conducting_interview_stage 의 긴 리터럴을 뜻 낱말로 줄인다` 를 `B4` 로.
- [ ] **Step 4: 물기 대조** — `reduce-4.tsv` 를 `B4` 에. 부재 단언과 짝(:173–174↔:172 · :287↔:281 · :315↔:317 · :323 · :517↔:518 · :552 · :555↔:554 · :623↔:621 · :1321–1323↔:1326–1328)이 그대로인지 보고에 적는다.

### Task 5: 4b-27 · 4b-37 — conductor_dispatch_reference · review_handoff_order

**Model:** Opus(K1 · K2 · K6).

**Files:** Modify `test_conductor_dispatch_reference.sh:25-148`(남길 글자 밖) · `test_review_handoff_order.sh:119,209-224`

- [ ] **Step 1: 남길 글자** — `$W/keep-5.txt`: dispatch :19–22(경로 울타리 금지 줄) · :24 · :141–143 · `USED=` :93 과 그 단언 :94(K1) · K2 의 :30 · :56 · :59 · :62–64 · :67–68 · :84–85 · :110 · :119 · :121–123 · :128 / review_handoff `USED` :254–255(K1) · `want_bs` 원문 :81–97 · `want_cm` :99–104 · `POINT_BS` :78 · `POINT_CM` :79 · :111 · :118 · :120 · :121–126 · :139–151(F4 AC3 — 4b-1 의 D17 받는 쪽).
- [ ] **Step 2: dispatch 를 줄인다** — 줄일 범위의 문장 리터럴(30자 이상 46개 가운데 남길 글자 밖)을 K11 낱말로. `once()` 는 절 안 정확히 하나, :79 · :82 · :89 는 정확히 둘이다. 30자 미만은 둔다.
- [ ] **Step 3: review_handoff 를 줄인다(K6)** — :119 의 등호를 「`GOT_BS` 의 열다섯 문장이 차례대로 각자의 뜻 낱말을 싣는다」 로 바꾼다: 낱말 열다섯을 이 파일 안 목록으로 두고, `GOT_BS` 의 k 번째 줄이 k 번째 낱말을 품는지 본다(라벨은 그대로 「F4 AC2: brainstorming 지시 절이 옛 줄의 지시 문장을 순서대로 모두 싣는다」). `want_bs` 의 SHARED · USED 문장 자리(「있는 것 검토 괄호」 · 「마지막 전체 리뷰의 묻는 구절」)의 낱말은 그 문장 전체로 둔다(K1). :209–224 의 리터럴 스물여덟 가운데 20자 넘는 것을 K11 낱말로. :213 「「지적대로 고치기」」 ↔ :224 · :214 「지금 그대로다」 ↔ :219 는 서로를 채운다 — 줄인 낱말이 짝 문장으로 채워지지 않게 고른다.
- [ ] **Step 4: 돈다** — 두 파일 · `test_end_gates.sh` 실패 0 · 라벨 수 같음 · `keep.py` rc 0. 커밋 `test(spec-distill): dispatch_reference · review_handoff_order 가 문장 대신 뜻 낱말을 문다`(넷째) 를 `B5` 로.
- [ ] **Step 5: 물기 대조** — `reduce-5.tsv` 를 `B5` 에. :119 는 `brief-handoff.md` 의 brainstorming 지시 문장 하나씩(열다섯 줄)을 tsv 에 올린다.

### Task 6: 4b-30 — end_gates

**Model:** Opus(4b-1 이 먼저 고친 파일 · #337 줄).

**Files:** Modify `test_end_gates.sh`(나머지 긴 리터럴)

- [ ] **Step 1: 남길 글자** — `$W/keep-6.txt`: `# guards:` :2 · `--emit-scanned` :9–25 · steelman 경계 :115–122 · trivia-escape 기준 :103–113 · 둠 :168–178 · 루프 :219–231 안의 #337 :223 · :225 와 후보 :228 · `BS_NOFENCE` 와 두 단언 :234–236 · 4b-1 이 남긴 `$BSS` ⊇ `$SHARED` · `$USED` 단언(:84 · :88 — 4b-1 K5)과 `SHARED=` · `USED=`(:87 근처 — K1) · K4 의 :43–46.
- [ ] **Step 2: 줄인다** — 남길 글자 밖 `assert_contains` · `assert_not_contains` · `grep -qF … && no` 의 긴 리터럴(약 85)을 K11 낱말로. :37 · :53 · :64 루프의 정본 문구는 창(`$STEPB` · `$B2` · `$NEWP`) 안이라 짧게 줄일 수 있다. :78 「같은 턴 금지는 압축 게이트에만」 처럼 이미 짧은 것은 둔다.
- [ ] **Step 3: 돈다** — `test_end_gates.sh` · `test_review_handoff_order.sh` · `test_conductor_dispatch_reference.sh` · `test_guards_coverage_bidirectional.sh` 실패 0 · `keep.py` rc 0(#337 넷 · `BS_NOFENCE` 가 바이트 그대로). 커밋 `test(spec-distill): end_gates 의 남은 긴 리터럴을 뜻 낱말로 줄인다`(넷째) 를 `B6` 로.
- [ ] **Step 4: 물기 대조** — `reduce-6.tsv` 를 `B6` 에.

### Task 7: 4b-31 · 4b-28 · 4b-49 — entry_guidance · decompose_surface · roadmap_draft_skill

**Model:** Opus.

**Files:** Modify `test_entry_guidance.sh:16,51-53`(4b-1 뒤 :15 · :37–39) · `test_decompose_surface.sh:23-221` · `test_roadmap_draft_skill.sh:47,53-56,69,74-76`

- [ ] **Step 1: 남길 글자** — `$W/keep-7.txt`: entry_guidance gate_order :57–66(4b-1 뒤 :43–52) / decompose 둠 :60–72 · 더함 보안 :80–95(check-path · path-inside) · :195–198(승인 원문 — 믿지 않는 입력. 표의 「:186–188」 은 BASE 에서도 세 줄 어긋났다 — 글 「원문 칸에는 사용자 말만 둔다」 로 찾는다) · 둠 :222–353(주입 e2e) · 명령 리터럴 :58–59 · K4 의 :106–111 / roadmap_draft 명령 줄 :44 · :60 · :64 · 펜스 표지 :71 · 커밋 접두 :72(표의 :43 · :56 · :60 · :67 · :68 은 BASE 에서도 한 줄씩 어긋났다) · K4 의 :48–51.
- [ ] **Step 2: entry_guidance** — :51–53 리터럴 아홉 가운데 긴 것(「계획 agent 의 입력(지휘자가 넘긴다 …)」 · 「이 갈래는 지휘 세션 없이 …」 · 「「수정 필요」 는 ③ 의 후속 갈래 …」 · 「같은 턴에 지휘 세션이 …」 · 「이 갈래는 명령 두 줄을 …」)을 K11 낱말로. `roadmap:` 줄이 있으면 / 없으면 짝은 둘 다 둔다. `SHARED`(:16)는 conducting 코퍼스에 **정확히 하나**(:44)여야 한다 — 그 수를 지키는 낱말로 줄이고, decompose :170 의 같은 문장도 같은 낱말로(K12).
- [ ] **Step 3: decompose** — 남길 글자 밖 `has` · `assert_file_has` 의 긴 리터럴을 K11 낱말로. 파일 전체를 보는 `$RDALL` · `$RTXT` 단언은 물기 대조로 공허를 잡는다. :53 은 roadmap_draft :69 와 같은 글자다 — 같은 낱말로(K12). :105 는 superpowers_presence :78 과 같은 문장이다(과제 8 이 각자 줄인다).
- [ ] **Step 4: roadmap_draft** — :47 · :53–56 · :69 · :74–76 의 `has` 리터럴을 K11 낱말로(SKILL 전체를 grep 하므로 `grep -c` 로 하나인지 먼저 본다).
- [ ] **Step 5: 돈다** — 세 파일 · `test_conducting_loop.sh`(SHARED 를 함께 문다) · `test_guards_coverage_bidirectional.sh` 실패 0 · `keep.py` rc 0. 커밋 `test(spec-distill): entry_guidance · decompose_surface · roadmap_draft_skill 이 문장 대신 뜻 낱말을 문다`(넷째) 를 `B7` 로.
- [ ] **Step 6: 물기 대조** — `reduce-7.tsv` 를 `B7` 에. 부재 단언과 짝(decompose :41–43↔:28 · :97–98 · :102↔:76 · roadmap_draft :51↔:49 · entry_guidance :47–48↔:45–46)을 보고에.

### Task 8: 4b-42 — superpowers_presence

**Model:** Opus.

**Files:** Modify `test_superpowers_presence.sh:69-82`

- [ ] **Step 1: 줄인다(K13)** — :69–71 은 `{label: "확정하고 끝낸다 (권장)"` · `{label: "확정 목록 수정"` · `{label: "brief만 종료"` 로(설명 칸 글을 뺀다). :72–82 의 갈래 문장은 K11 낱말로(「B-S」 · 「여기서 계속」 처럼 창에 한 번뿐인 낱말을 쓴다). 후보 :66 과 §1 · §3–6 은 둔다.
- [ ] **Step 2: 돈다 · 커밋** — 실패 0 · 라벨 수 같음. 커밋 `test(spec-distill): superpowers_presence 가 끝 질문을 라벨과 뜻 낱말로 문다`(넷째) 를 `B8` 로.
- [ ] **Step 3: 물기 대조** — `reduce-8.tsv` 를 `B8` 에(라벨 셋은 대상 SKILL 의 그 선택지 줄을 지운다).

### Task 9: 4b-29 — distortion_devices(셋으로 나눔 · E1)

**Model:** Opus(K2 · 루프 쪼개기).

**Files:** Modify `test_distortion_devices.sh` · `docs/removed-tests.md`(E1)

- [ ] **Step 1: 남길 글자** — `$W/keep-9.txt`: seed 프로필 must_catch :44–50 · 리뷰어 프로필 규칙 :68–100 · :149–178 · K2 의 :58 · :103–105.
- [ ] **Step 2: 첫째 — 지운다** — :136–141 루프는 FN · RB · RM 세 문서를 함께 돈다 — RM(README) 몫만 뺀다(루프 목록에서 README 를 빼고, README 만 쓰던 변수가 있으면 지운다). :187–192(Task 10 머리 · `PJ` · major≥7 · 7.0.0 절 · README 덜어 낸 것)를 지운다. `grep -nE '\$(PJ|RM)\b'` → 남는 쓰임이 없다.
- [ ] **Step 3: 넷째 — 줄인다** — :14–43 · :53–67 · :102–133 · :181–186 의 `has` · `hasnt` 리터럴을 K11 낱말로(:19–21 `n_keep≥3` 수 단언은 둔다 · :103–105 는 K2 로 둔다).
- [ ] **Step 4: 돈다 · 기록 · 커밋** — 실패 0. 라벨은 `before` 에서 Step 2 의 라벨만 빠지고 수 · ✓ 가 그 밖에서 같다. `keep.py` rc 0. E1 을 `docs/removed-tests.md` 에 더한다. 커밋 `test(spec-distill): distortion_devices 가 README · 판 절을 물지 않고 장치 문면은 뜻 낱말로 문다` 를 `B9` 로.
- [ ] **Step 5: 물기 대조** — Step 3 몫의 `reduce-9.tsv` 를 `B9` 에.

### Task 10: 4b-32 · 4b-33 — epic_conductor_skill · no_wall_clock

**Model:** Opus(통합 리뷰가 짚은 자리 다시 맞춤).

**Files:** Modify `test_epic_conductor_skill.sh:23-56,63-73,231-259` · `test_no_wall_clock.sh:13-39`

- [ ] **Step 1: 자리(통합 리뷰 int-pr363 의 짚음)** — 표의 범위(BASE `:23–56 · :63–73 · :238–266`, 뺄 `:186–237`, 둠 `:99–132`)는 HEAD 에서 줄일 :23–56 · :63–73 · :231–259, 둠 :98–131(relay-checker · integration-reviewer `tools:` · 거부 목록 · 역할 문장), 뺄 :133–230(3~4절 펜스 검사기 :133–180 · 옛 PR 캐시 갈래 변이 :181–230)이다. 4a 가 공유 락 루프(BASE :134–139)를 지웠고, PR #372 쪽 30b8a6a86 이 `--name roadmap` 줄과 「9 × 남은 에픽 수 + 1」 → 「8 × 남은 에픽 수」 를 바꿨다. 과제 1 Step 4 에서 이 자리를 글(「옛 시작 승인」 부재 :231 · 「설명: 옛 줄 없음」 :259)로 다시 찾는다.
- [ ] **Step 2: 남길 글자** — `$W/keep-10.txt`: :98–131 · :133–230 · :260(`hc ls`) · CLAUDE.md cost 줄 :243–248(「이름 붙인 예외」 0건 수 단언 — 수 단언은 둔다).
- [ ] **Step 3: epic_conductor 를 줄인다** — 범위의 `assert_contains` · `assert_eq` 리터럴(약 79 — 루프를 풀어서) 가운데 긴 것을 K11 낱말로. :40 · :47 처럼 이미 짧은 것(「남은 에픽」 · 「agent 약」)은 둔다. :44 · :50 은 SKILL 과 `conductor_sync.py` 양쪽에 같은 글을 건다 — 같은 낱말로. 부재 단언(:28–30 · :37 · :54 · :231 · :246 · :248)과 짝은 그대로다.
- [ ] **Step 4: no_wall_clock 을 바꾼다(K9)** — `SURFACES` 에서 `skills/context-build/SKILL.md` · `skills/spec-review/SKILL.md` 를 빼고, 도출 `ls` 에 `"$PLUGIN_ROOT"/skills/*/SKILL.md` 를 더한다. README 는 열거로 둔다. 머리 주석의 「열거한 세 파일은 그대로 두고」 를 남는 꼴(「README 만 열거하고 SKILL · 참조는 도출한다」)로 고친다. `DERIVED` 하한 단언은 그대로다.
- [ ] **Step 5: 돈다 · 커밋** — 두 파일 실패 0. epic_conductor 라벨 수 같음. no_wall_clock 은 스캔 대상 수가 늘어(SKILL 일곱) 「대상 N개」 꼴 라벨이 있으면 그 수만 바뀐다. 커밋 `test(spec-distill): epic_conductor_skill 은 뜻 낱말을 물고 no_wall_clock 은 SKILL 을 도출한다`(넷째) 를 `B10` 으로.
- [ ] **Step 6: 이빨** — (가) `reduce-10.tsv` 물기 대조를 `B10` 에. (나) no_wall_clock 넓힘: 옛(`B10^`) · 새(`B10`) 사본의 `plugins/spec-distill/skills/roadmap-status/SKILL.md` 끝에 `wall_clock_started_at` 한 줄을 더한 변이 → 옛 ✓(열거 밖이라 못 잡음) · 새 ✗. 변이 없는 두 사본 실패 0.

### Task 11: 4b-34 — parallel_recommend_docs

**Model:** Opus(K2 :166).

**Files:** Modify `test_parallel_recommend_docs.sh:56-129,165-174`(4b-1 뒤 :143–152)

- [ ] **Step 1: 남길 글자** — `$W/keep-11.txt`: :29–55 · :159–163(통합 리뷰어 프로필) · K2 의 :166 · :111 · 4b-1 이 남긴 온톨로지 단언(:153–157 꼴).
- [ ] **Step 2: 줄인다** — `once_in` · `assert_contains` · `assert_eq` 의 긴 리터럴(정적 54 · 루프 :111–114 는 9×2)을 K11 낱말로. :79 · :82 · :89 는 정확히 둘이다. :104–107 은 이미 짧고 `man N` 구간이 이빨이다 — 둔다. 부재 :74–75↔:71–73 · :87–88↔:85–86 짝을 지킨다.
- [ ] **Step 3: 돈다 · 커밋** — 실패 0 · 라벨 수 같음 · `keep.py` rc 0. 커밋 `test(spec-distill): parallel_recommend_docs 가 병렬 질문 문장을 뜻 낱말로 문다`(넷째) 를 `B11` 로.
- [ ] **Step 4: 물기 대조** — `reduce-11.tsv` 를 `B11` 에.

### Task 12: 4b-38 · 4b-39 — reviewing_brief_skill §18 · saturation_reference

**Model:** Opus(K2 :436 · :444–445 · K3 :121).

**Files:** Modify `test_reviewing_brief_skill.sh:435-448` · `test_saturation_reference.sh:17-94,106-135,147-190`

- [ ] **Step 1: 자리** — reviewing_brief 는 PR #359(냉독 지움)로 §18 머리와 G 범위 표가 한 줄 주석이 되고 「읽어 보기」 리터럴이 사라져 열다섯 → 열넷이다(:435–448 · 단언 :449 · 비지 않음 :434). 표의 「:498 둠(끄기 스위치로 꺼진 부품)」 은 HEAD :446 이다.
- [ ] **Step 2: 남길 글자** — `$W/keep-12.txt`: reviewing_brief :442–443(따옴표 없는 이유 줄 — 믿지 않는 입력) · 경계 :437–438 · :446 · K2 :436 · :444–445 · §1–17 보안(:104–212 · :288–314 · :423–431) · 4b-14 의 짝 「배선: codex 는 엔진의 단일 러너로 간다 (실행 라인)」 / saturation 줄 형식 :96–104 · 펜스 :137–143 · 알림 후보 :154–156 · 처분 줄 :74–76(`test_dispatch_disposition.sh` 가 읽는다) · #337 :197 · K3 :121.
- [ ] **Step 3: reviewing_brief 를 줄인다** — 남길 글자 밖 리터럴(:435 · :439–441 · :447–448)을 K11 낱말로. 「`--recritic-skipped`」 · 「`#### B-S`」 처럼 절에 한 번뿐인 낱말을 쓴다(「건너뜀」 · 「이유」 · 「그대로」 는 절 안에 여럿).
- [ ] **Step 4: saturation 을 줄인다** — 세 범위의 `grep -qF …<<<"$…FLAT"` 리터럴을 K11 낱말로. :52 · :56 · :59 는 같은 글을 세 절 창에 따로 건다 — 창이 이빨이니 창마다 같은 낱말로 둔다.
- [ ] **Step 5: 돈다 · 커밋** — 두 파일 · `test_brief_codex_axes.sh` · `test_reviewing_brief_residue.sh` · `test_dispatch_disposition.sh` 실패 0 · `keep.py` rc 0. 커밋 `test(spec-distill): reviewing_brief 건너뜀 절 · saturation 문장 핀을 뜻 낱말로 줄인다`(넷째) 를 `B12` 로.
- [ ] **Step 6: 물기 대조** — `reduce-12.tsv` 를 `B12` 에.

### Task 13: 4b-40 · 4b-41 · 4b-45 — seed_at_path_handoff · seed_input_provenance · framing_raw_source

**Model:** Opus(통합 리뷰가 짚은 45 · 변이 바늘).

**Files:** Modify `test_seed_at_path_handoff.sh:63-68,88-100,142-166,171-197` · `test_seed_input_provenance.sh:27-29,31` · `test_framing_raw_source.sh:114-118,120-125,184-186`(+짝 변이 :232–233 · :237 · :264–266)

- [ ] **Step 1: 자리(통합 리뷰 int-pr363 의 짚음)** — framing 은 4a-7(c67271ce5)이 「바뀌지 않은 파일의 절을 한 번만 뽑는」 꼴로 바꿔 표의 BASE 번호가 모두 옮겨 갔다: tpl_answer_mark :69–73 → :114–118 · seed_role :74–79 → :120–125(앞 :119 에 `sij` 줄이 새로 생김 — 본문이 `$sij` 를 읽는다) · pre_write_desc_* :153–155 → :184–186 · 짝 변이 :193–194 → :232–233 · :225–227 → :264–266 · 표가 적지 않은 seed_role 둘째 변이 :237. seed_at_path 는 33d76be17 · 61892e903 · 66e77c4d8 이 넘김 표 · 이어 가는 게이트 단언을 더했다(K4 — :108–111 · :113 · :123 · :167–170 은 둔다). 줄일 범위는 :63–68 · :88–100 · :142–166 · :171–197(표의 :160–200 은 BASE 에서 :198 뒤가 코퍼스 grep 코드다).
- [ ] **Step 2: 남길 글자** — `$W/keep-13.txt`: seed_at_path 이름 가드 :127–139 · 이유 문장 후보 :55 · K4 줄 · 코퍼스 grep :198–216 / seed_input_provenance :31(K21) · :33(`audit_file:` 은 따라가지 않는다) · K2 :34–35 · :32(명령 조각) / framing `# guards:` :2 · `--emit-scanned` :16–23 · #337 표 밖 :36–44 · :90 · :175 · :176 · :178 · :250 · :258 · :262(K3 포함) · 4a-7 보안 :64–92 · :104–105 · :127–129 · :132–158 · :177–179 · 범위 밖 :263.
- [ ] **Step 3: seed_at_path** — 줄일 범위의 `assert_contains` · `assert_file_grep` 리터럴을 K11 낱말로(:88 「「풀린 입력」」 은 이미 짧다).
- [ ] **Step 4: seed_input_provenance** — :31 은 바이트 그대로 둔다(K21 — 덧붙임 N8 의 남는 쪽). 표 행 셋(:27–29)은 첫 칸 머리 낱말과 출처 · 확인 칸 낱말(예: `| 사용자 발화를 그대로 옮긴 것 | 사용자 |`)로 — 줄 경계를 넘지 않게. :30 부재의 짝(:27–28)을 지킨다.
- [ ] **Step 5: framing** — :114–118 · :120–125 · :184–186 의 `has` 리터럴을 K11 낱말로(:121–122 는 두 파일에 따로 건다 · :184–185 의 「얻음 · 내줌」 두 반쪽은 서로를 채우지 않는다). 짝 변이 :232–233 · :237 · :264–266 의 바늘은 대상 문서의 글이라 그대로 두고, 바늘을 지운 사본에서 줄인 단언이 여전히 붉은지를 Step 7 이 본다(Review Focus 4).
- [ ] **Step 6: 돈다 · 커밋** — 세 파일 · `test_seed_provenance.sh` · `test_proceed_gate_adopters.sh` · `test_guards_coverage_bidirectional.sh` 실패 0 · 라벨 수 같음 · `keep.py` rc 0. 커밋 `test(spec-distill): seed 넘김 · 입력 규약 · framing seed 역할 문장을 뜻 낱말로 줄인다`(넷째) 를 `B13` 으로.
- [ ] **Step 7: 물기 대조 · 변이 짝** — `reduce-13.tsv` 를 `B13` 에. framing 의 파일 안 변이(「변이: …」 라벨)가 `B13` 에서도 모두 ✓(변이가 잡힘)인지 라벨 목록으로 본다.

### Task 14: 4b-43 · 4b-44 — team_docs · walk_docs(나눔 · E2–E4)

**Model:** Opus(K7 섞인 메서드).

**Files:** Modify `test_team_docs.py` · `test_walk_docs.py` · `docs/removed-tests.md`(E2 · E3 · E4)

- [ ] **Step 1: 남길 것** — team_docs `FLOOR` · `FORMAT_FLOOR` · `WORDS`(:421–423) · `version_tuple` · `changelog_entries`(:433 — `test_walk_docs.py:16` 이 import) · `version_problems` · `Version`(:462–486) · dependencies.md 단언(:498–510 — #357 의 PyYAML 줄 포함) / walk_docs `ReviewProfile`(:169–174 — 리뷰어 정의).
- [ ] **Step 2: team_docs 첫째 — 지운다(K7)** — E2 · E3 의 자리를 지운다. 섞인 메서드는 README · CHANGELOG 단언만 빼고 이름을 남는 것에 맞춘다(`test_notice_not_enforcement_lives_here_and_in_readme_only` → `…_lives_here` · `test_readme_changelog_and_dependencies` → `test_dependencies`). `READ_WORDS` · `RULE_WORDS` 는 지운 클래스에서만 쓰이면 함께 지운다(`grep -n`). 빈 클래스가 남으면 클래스째 지운다.
- [ ] **Step 3: team_docs 넷째 — 줄인다** — 남은 `TeamFilesDoc` · `ReadSideDoc` · `RulesAndBundleDoc` · `CarriedRulings` · `FinalReviewRulings` · `HumanLines` · `RepoFiles`(handbook) 의 긴 문장 리터럴을 K11 낱말로. 코드 상수에서 글을 읽는 단언(「글은 코드의 상수」 주석 자리)은 동작이라 둔다.
- [ ] **Step 4: walk_docs** — 첫째: `test_readme_and_changelog`(:208–216)를 지운다. 넷째: `Philosophy`(:184–197)의 `NEW_P8` · `NEW_CLAUDE` 상수(:177–181)를 뜻 낱말로 — `NEW_CLAUDE` 는 「사람이 정하는 자리를 지키는 관문이 그 게이트다」 쪽 뜻을 남긴다(줄 앞머리는 다른 낱말로 채워진다). 부재 셋(`OLD_P8` · 「순서를 강제하는 결정론」 · `OLD_CLAUDE`)과 짝은 그대로다.
- [ ] **Step 5: 돈다 · 기록 · 커밋** — `python3 -m unittest -v plugins/spec-distill/tests/test_team_docs.py plugins/spec-distill/tests/test_walk_docs.py` OK · 케이스 id 는 `before` 에서 지운 케이스와 이름을 바꾼 둘만 다르다. E2 · E3 · E4 를 `docs/removed-tests.md` 에. 커밋 `test(spec-distill): team_docs · walk_docs 가 README · CHANGELOG 를 물지 않고 문서 문장은 뜻 낱말로 문다` 를 `B14` 로.
- [ ] **Step 6: 물기 대조** — Step 3 · 4 넷째 몫의 `reduce-14.tsv` 를 `B14` 에(명령 `python3 -m unittest -v …`, 라벨 칸은 케이스 id).

### Task 15: 4b-46 · 4b-47 — handover_repairs

**Model:** Opus(K5 · K14).

**Files:** Modify `test_handover_repairs.sh:65,151-152,156,158`(4b-1 뒤 :151–152 → :150–151)

- [ ] **Step 1: 남길 글자** — `$W/keep-15.txt`: `# guards:` :2 · `--emit-scanned` :24–27 · `six_cells()` :160– · STOP_BULLET 단언.
- [ ] **Step 2: 줄인다** — :65 → 「PR 을 열지 묻는 조건은 … 커밋했는가 하나다」 의 뜻 낱말. :156 → 이음매 `싣는다. 칸은 그 후보 항목` 을 품은 조각(K14) — interview_stage :616 과 같은 SKILL 줄이니 과제 4 의 낱말과 맞춘다. :158 → 「한 칸 한 줄」 · 「첫 줄에만」 · 「«키»」 쪽 낱말. :152 → 사유 셋의 차례를 한 문자열로 잇는 짧은 꼴(「상태 파일을 읽지 못함 · 원자료를 찾았는데」 꼴)로 차례를 지키고, 라벨을 K5 대로 고친다. :151 은 이미 짧다.
- [ ] **Step 3: 돈다 · 커밋** — 실패 0 · 라벨 수 같음(:152 라벨만 바뀜) · `keep.py` rc 0. 커밋 `test(spec-distill): handover_repairs 가 PR 조건 · 여섯 칸 · 종료 2 차례를 뜻 낱말로 문다`(넷째) 를 `B15` 로.
- [ ] **Step 4: 물기 대조** — `reduce-15.tsv` 를 `B15` 에. :152 는 대상 SKILL 의 사유 둘의 차례를 바꾼 변이도 건다 → ✗.

### Task 16: 4b-50 — brief_line_readers(셋째 · 기대값 출처)

**Model:** Opus.

**Files:** Modify `test_brief_line_readers.py:158-163`

- [ ] **Step 1: 손으로 적은 기대값으로 바꾼다(계획이 쓴 테스트 코드)** — `test_section4_counted_equals_indexed` 를:

```python
    def test_section4_counted_equals_indexed(self):   # §4 키 — 세는 쪽(brief_universe)과 찾는 쪽(_section4_index)을 손으로 적은 값에 견준다
        want = {"«ext-a»", "«ext-b»", "«ext-c»", "«ext-d»", "RC9"}   # 픽스처 §4 — 본문 줄의 RC7 은 세지 않는다
        self.assertEqual(set(R._section4_index(BRIEF)), want)
        non_s = M.brief_universe(BRIEF, AUDIT)
        self.assertEqual({n for n in non_s if n.startswith("«") or n in {"RC7", "RC9"}}, want)
```

`brief_universe` 의 반환 꼴(집합인가 · 튜플의 몇째인가)은 `plugins/spec-distill/scripts/roadmap_model.py:599` 를 읽어 맞춘다 — 이름만 맞으면 위 꼴을 따른다.
- [ ] **Step 2: 돈다** — `python3 -m unittest -v plugins/spec-distill/tests/test_brief_line_readers.py` OK · 케이스 id 같음. 커밋 `test(spec-distill): brief §4 키를 세는 쪽과 찾는 쪽을 손으로 적은 집합에 견준다` 를 `B16` 으로.
- [ ] **Step 3: 실패를 본다** — `B16` 사본에서 (가) `roadmap_render.py` `_section4_index` 가 본문 줄 RC 도 세게 바꾼 변이(`RC_RE.findall(head)` 를 본문까지) → FAIL · (나) `roadmap_model.py:616` 의 `RC_RE.findall(head)` 를 빼는 변이 → FAIL. 옛(`B16^`) 사본에서 (나)는 통과한다(두 쪽이 같은 식이라 같이 바뀜 — 옛 테스트가 못 잡던 것). 결과를 보고에.

### Task 17: 4b-36 — qg_review_reference(G4)

**Model:** Opus.

**Files:** Modify `test_qg_review_reference.sh`(L_ 문장 상수)

- [ ] **Step 1: 자리** — PR #357 · #372 로 L_ 상수가 82 → 48 이다. BASE 에 있던 상수(글이 바뀐 L_failed · L_premerge · L_cells · L_cellsnq · L_samerange · L_cd6 · L_cd7 포함)만 줄인다. K4 의 새 상수 아홉은 둔다. G4: 「보안 :190–195」 · 「둠 :160–171」 은 대상 없음.
- [ ] **Step 2: 남길 글자** — `$W/keep-17.txt`: `CALL_LINE` 등호(:40–42)와 부재(:43–45) · `DLINE`(:68 — 처분 줄) · :102–103 의 `qg_review_archive.py` 결합(스크립트가 내는 글자 — L_samerange 도 이 결합이라 둔다) · :148 for-gone 목록 · :718–738 doc-fence-args · :766 · `ask-sites.tsv` 대조(:555 · :665).
- [ ] **Step 3: 줄인다** — 남길 글자 밖 BASE 상수의 리터럴을 K11 낱말로. 짝이 공허해지는 자리(L_raise ↔ :85 · L_failed ↔ :131 · L_shownotice ↔ :763–765)는 줄인 낱말이 그 짝 단언의 글과 겹치지 않게 고른다. 부재 단언 :109–111 · :146–150 · :228–234 · :268–270 이 짝으로 대는 L_sentpre · L_shownotice · L_cells 가 줄어도 짝이 서는지 본다.
- [ ] **Step 4: 돈다 · 커밋** — 실패 0 · 라벨 수 같음 · `keep.py` rc 0 · `test_dispatch_disposition.sh` 실패 0. 커밋 `test(spec-distill): qg_review_reference 의 L_ 문장 상수를 뜻 낱말로 줄인다`(넷째) 를 `B17` 로.
- [ ] **Step 5: 물기 대조** — `reduce-17.tsv` 를 `B17` 에.

### Task 18: 덧붙임 N1–N25 — interview_raw_source_entry · conducting_reference · conducting_loop(갈래 — #368 · #367)

**Model:** Opus(B 표의 잣대 · 변이 바늘 · `chain` 자리).

**Files:** Modify `test_interview_raw_source_entry.sh`(#368 뒤) · `test_conducting_reference.sh` · `test_conducting_loop.sh`(#367 뒤) · `docs/removed-tests.md`(E5 · E6) · 머지 안 된 쪽은 `docs/superpowers/specs/2026-11-26-test-prune-design.md`(`## 미룸` 한 줄)

행은 `table-pr4b2x-final.md` 의 N1–N25 다(줄 번호는 origin/main `580c1a1d` — #367 · #368 을 합친 뒤 글로 다시 찾는다). 「고침」 칸의 낱말을 쓰고, 「둠」 행(N2 의 :141–143 · :154 · N9 · N16 · N24)과 「loop 의 둠」 · #337 :176–178 은 바이트 그대로 둔다.

- [ ] **Step 1: 머지를 본다(K15)** — `git fetch -q origin` · `gh pr view 368 --json state,mergeCommit` · `gh pr view 367 --json state,mergeCommit`. 머지된 쪽이 있으면 `git merge --no-edit origin/main`(충돌은 과제 1 Step 2 의 풀이) 뒤 그 파일들을 돌려 실패 0 을 보고 `before` 라벨을 다시 만든다(#368 이면 `test_conducting_interview_stage.sh` 도 — 과제 4 가 이미 끝났으면 그 파일을 다시 돌려 실패 0 만 본다). 결과에 따라 아래 두 묶음이 각자 갈린다.
- [ ] **Step 2: interview 묶음 — #368 이 머지되지 않았으면** `## 미룸` 에 한 줄을 더한다: `| E4 PR 4b-2 덧붙임 · test_interview_raw_source_entry.sh N1–N9(넷째 줄 줄이기 · :169 지움) | 같은 파일을 고치는 #368 이 4b-2 구현 때 머지되지 않았다(설계 §8 — 같은 파일을 두 PR 이 동시에 고치지 않는다) | 없음 — #368 머지 뒤 이 파일을 고치는 일이 덧붙임 표 table-pr4b2x-final.md 의 N1–N9 로 한다 |` 그리고 Step 5 로 간다.
- [ ] **Step 3: interview 묶음 — #368 이 머지됐으면 줄인다** — N1 :121 `판결이 찾음이 아니면` + `audit=없음(<판결 줄의 사유>)` · :122 `섞였으면 S 둘로` · :123–124 A 의 낱말 / N2 :150 → `원자료: 없음 — `(:141–143 · :154 는 둔다) / N3 :153 의 핀을 `resume_row[0]` 안의 `` `STATE` 를 채워 돌린다 `` 로 옮긴다(:158 부재 `` `STATE` 만 채워 `` 는 다른 글자 — 그대로) / N4 :156 `seed 경로였으면` + `` `SEED_ABS` 도 채운다 ``(:157 그대로) / N5 :159–161 은 A 의 낱말이되 `판결 줄이 없다(종료 코드 <n>: ` 조각을 반드시 남긴다 / N6 :172 `원자료의 경로도 함께 준다` / N7 :77 · :80–81 펜스 stderr 를 뜻 낱말로. 변이 바늘 여섯을 같은 낱말로 줄인다(K19): :225 → `섞였으면 S 둘로` · :234 → `` `SEED_ABS` 도 채운다 `` · :240 → `「풀린 입력」 원문 그대로다` 꼴(:170 부재가 문다) · :246 → `갈래대로 간다`(바꾼 글 `갈래대로 멈춘다`) · :252 → `판결 줄이 없다(종료 코드 <n>: ` 쪽 · :255 → N7 의 낱말. 줄인 바늘이 대상 글 안에 정확히 한 번인지 `grep -cF` 로 본다. N8: :169 첫 연언(`seed 가 아니라 원자료다`)을 지운다 — 남는 쪽은 seed_input_provenance :31(K21 — 과제 13 이 바이트 그대로 둔다).
- [ ] **Step 4: interview 묶음 — 돈다 · 기록 · 커밋 · 이빨** — 실패 0 · 라벨은 `before` 에서 N8 의 라벨만 빠지고 N3 라벨 글만 바뀐다 · 파일 안 변이 라벨이 모두 ✓(줄인 바늘로도 변이가 잡힌다) · `test_seed_input_provenance.sh` · `test_conducting_interview_stage.sh` 실패 0 · `keep.py` rc 0(#337 :176–178 · N9 의 :119–120 · :162–166 · :173 · `SKILL_LINE_CAP` 읽는 :19 · :88–90). E6 을 `docs/removed-tests.md` 에. 커밋 `test(spec-distill): interview_raw_source_entry 가 원자료 진입 글을 조건 낱말로 문다` 를 `B18a` 로. `reduce-18a.tsv` 물기 대조 — N3 은 고친 확인이라 그 지시 문장을 지운 사본에서 ✗ 를 본다. N8 은 옛(`B18a^`) · 새(`B18a`) 사본에서 seed-input.md 의 그 굵은 문장을 지우는 변이로 옛 interview ✗ · 새 seed_input_provenance ✗ 를 본다(명령 `bash -c 'bash …/test_interview_raw_source_entry.sh; bash …/test_seed_input_provenance.sh'`).
- [ ] **Step 5: loop · reference 묶음 — #367 이 머지되지 않았으면** `## 미룸` 에 한 줄: `| E4 PR 4b-2 덧붙임 · test_conducting_reference.sh N10–N16 · test_conducting_loop.sh N17–N25(넷째 줄 줄이기 · loop :86 지움) | 같은 파일을 고치는 #367 이 4b-2 구현 때 머지되지 않았다(설계 §8) | 없음 — #367 머지 뒤 두 파일을 고치는 일이 덧붙임 표 table-pr4b2x-final.md 의 N10–N25 로 한다(:192 는 #367 의 새 문장으로) |` 그리고 과제 19 로 간다.
- [ ] **Step 6: reference — #367 이 머지됐으면 줄인다** — N10 :69–71 → `` 에픽마다 `superpowers:brainstorming` 을 다시 부른다 `` + `갈음하지 않는다` + B 가 센 낱말(머문 채 격리 없이 · 떠나지 않는 · 접근을 고른 뒤에 쓴다 · 되비춤만으로 · 한마디 수락만으로 쓰지 않는다 · 추천 수락으로만 · 무엇을 왜) / N11 :81 `상한이 아니다` / N12 :86 `리뷰가 열려 있으면` + `` `decision-line` `` · ② A 의 낱말 · ③ `리뷰가 닫혔으면` + `절 끝(마지막 계수 줄 아래)에 손으로 쓴다` · :87 · :88 `옛 원장이면` + `한 번 묻는다` + `「고친 대로 둠」으로 닫는다` / N13 :101 · :102 A 의 낱말 / N14 :123 `선택지의 수 · 순서 · 라벨 글자` + `꼬리는 그대로` · 나머지 둘 A 의 낱말 / N15 :133 은 `$COMPACT`(:119) 안에서 `계획 agent 를 보낸 직후` · :237 A 의 낱말 · :240 은 `chain` 으로(K20 — `chain`(:270) · `before`(:245) 정의를 :240 앞으로 옮기고, 조각은 그 문장에만 있는 낱말). :89 · :90–91 · N16(:66 · :239 · :382 · :241–244) · 면제 문장 · ALLOW_B 는 둔다. #367 이 끝에 더한 여섯 줄은 표 밖이다(K4).
- [ ] **Step 7: loop — #367 이 머지됐으면 줄인다** — N17 :34 `지휘 소식` + `얹지 않는다` · :35–36 은 N10 의 합친 조각과 같은 낱말 / N18 :44 · :48 A 의 낱말 · :54 는 reference 의 `chain` 꼴을 옮겨 두고(K20) 그 문장 고유 낱말 조각으로 / N19 :57 `바로 보낸다` + `권장 수는 기본 3` · :58 A 의 낱말 · :59 는 `권장 수는 기본 3` 부재(걸음 4)로 바꿔 :57 과 짝을 맞추고 · :134 는 지금 `$PAR` 문장을 cap_hits 표본 리터럴로 따로 둔다 / N20 :81 A 의 낱말 / N21 :86 을 지운다(사용자 답 · E5) · :88 · :89 는 N12 의 낱말로 / N22 :105 `돌아오면(거두거나 내리면)` + A 의 낱말 · :192 는 #367 이 바꾼 새 문장을 같은 잣대(조건절 낱말 함께)로 · :193 은 지시 낱말로 옮김 · :196 · :197 A 의 낱말 / N23 :230 `원천은 둘이다` + `` `parent` 가 내 주소 `` · :233 `따로 띄운 세션으로 보낸다` · :234 `chain` 은 그 문장 고유 낱말 · :231 · :235 · :239(반복 상한 숫자 남김) · :244 A 의 낱말 / N25 :294 · :296 · :340 · :341 · :386 A 의 낱말. N24 의 줄(:32 · :144–148 · :236 · :242–243 · :245–251 · :329 · :395 · :304–322 · :342 · :360–362)과 「loop 의 둠」(:30–31 · :33 · :37–40 · :45–47 · :49–51)은 바이트 그대로. #367 이 걸음 1 · 3 에 문장을 더했으니 `once` 낱말은 합친 HEAD 의 걸음 글에서 `grep -cF` 로 다시 세어 하나인지 본다(아니면 그 문장에만 있는 낱말로 바꾸고 보고에 적는다). #367 이 더한 새 긴 리터럴은 표 밖이다(K4).
- [ ] **Step 8: loop · reference 묶음 — 돈다 · 기록 · 커밋 · 이빨** — 두 파일 실패 0 · 라벨은 `before` 에서 :86 라벨만 빠지고(리터럴 라벨은 K11) 나머지 수 · ✓ 같음 · `keep.py` rc 0. E5 를 `docs/removed-tests.md` 에. 커밋 `test(spec-distill): 지휘 순환 · 손 절차 걸음 문장을 조건 낱말로 줄인다` 를 `B18b` 로. `reduce-18b.tsv` 물기 대조. `chain` 으로 바꾼 셋(reference :240 · loop :54 · :234)은 대상 걸음 글에서 두 조각의 차례를 뒤집은 사본에서 ✗ 를 본다. loop :59 · :134 는 `$PAR` 문장 하나를 지운 사본에서 :57 ✗ 와 :134 의 cap_hits 판정이 그대로임을 본다.

### Task 19: 4b-48 — qg_review_readable 미룸 행(G1 · 사용자 답)

**Model:** Sonnet 허락(정해진 한 줄을 더하기만).

**Files:** Modify `docs/superpowers/specs/2026-11-26-test-prune-design.md`(`## 미룸` 한 줄). `test_qg_review_readable.sh` 는 고치지 않는다.

- [ ] **Step 1: 한 줄을 더한다** — `## 미룸` 표 끝에: `` | PR 4b-2 · 승인 표 48행 `test_qg_review_readable.sh` 긴 문장 줄이기 | PR #372 가 그 행이 지키던 글(`--answered` · 판 3 · 기대는 곳 reference :189 · :213)을 qg-review.md 에서 지웠고, 남은 긴 문장(결과 글 · reenter · carry-original · pre-merge-file)은 표가 본 것과 다른 확인이다(사용자 2026-12-02 「건너뛰고 미룸에」) | 없음 — 다음에 `test_qg_review_readable.sh` 를 고치는 일이 남은 긴 문장을 새로 판정한다 | ``. 받는 곳 칸은 `E4 PR 4` 로 시작하지 않는다(4a · 4b-1 의 행 고르기 조건에 걸리지 않게). 표 안에 빈 줄이 없다.
- [ ] **Step 2: 커밋** — `docs(spec): E4 PR 4b-2 48행을 미룸으로 올린다`(경로 하나) · `python3 plugins/spec-distill/scripts/roadmap_status.py docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md --json` 에 E4 FormatError 가 없다.

### Task 20: 이력 주석 · 꼬리표 쓸기(AC11)

**Model:** Sonnet 허락(주석 · 메시지만 덜기). 리뷰는 Opus.

**Files:** Modify — 과제 3–18 이 고친 테스트 파일의 주석 · 실패 메시지 · 섹션 머리만

- [ ] **Step 1: 덜기 전 커밋** — `B20=$(git rev-parse HEAD)`.
- [ ] **Step 2: 꼴 목록으로 훑는다** — 4b-1 계획 과제 16 Step 2 의 정규식으로 줄을 `$W/history.tsv` 에 적고 줄마다 가른다. 던다: 주석 · 실패 메시지 · 섹션 머리 안의 이력 조각(예: `# [fix 1]` · `(지휘자 수리 2)` · `Task 10` · `# --- Task 33:` · `# 재조준(…)`). 둔다: 케이스 라벨 머리 · 요구 앵커(AC · § · R · T · F 번호) · 단언 대상 글자 · 제품 쪽 참조 이름 · `# guards:` 줄 · 픽스처 글 · 무엇을 지키는지 · 왜 그 꼴인지 말하는 문장(실측 · 우회 기록은 지키는 것 한 문장으로 줄여 남긴다 — 설계 §7). 남길 글자(과제마다의 `keep-*.txt`)는 건드리지 않는다.
- [ ] **Step 3: 주석 · 메시지만 바뀌었다** — 셸 파일은 `$B20` 과 지금 파일을 `bash -n` 으로 통과시키고 `git diff "$B20" -- <파일>` 의 hunk 가 모두 `#` 주석 줄이거나 `ok` · `no` · `assert_*` 의 마지막(메시지) 인자뿐임을 읽어 보고에 싣는다. python 은 `ast.dump` 를 견주되 독스트링 · `msg=` · `assert*` 의 메시지 인자를 지운 꼴로 견준다(같아야 한다). `keep.py "$B20" HEAD` 를 고친 파일마다 → rc 0.
- [ ] **Step 4: 돈다 · 커밋** — 고친 파일을 다시 돌려 실패 0 · 라벨이 덜기 전과 메시지 글만 다르다. `test(spec-distill): 정리한 테스트에서 이력 주석과 꼬리표를 덜어 낸다`. 후보가 없던 파일은 「없음」.

### Task 21: 마무리 — 뒤 시간 · 기본 TMPDIR · 점검 · 리뷰 · 미룸 · 대조 · PR 재료

**Model:** Step 1 Sonnet 허락 · Step 2–5 · 7–10 Opus · 마지막 리뷰 Opus.

**Files:** Modify `docs/superpowers/specs/2026-11-26-test-prune-design.md`(`## 미룸` — 리뷰 후속이 있을 때만) · `docs/removed-tests.md`(PR 번호)

- [ ] **Step 1: 뒤 시간** — 잠금 명령으로 `bash "$W/time.sh" "$W/targets-after.txt" "$W/after-times.tsv"`(과제 18 에서 고친 파일을 넣는다). 파일마다 앞 · 뒤 · 차이 · 부하를 `$W/times.md` 표로. 표의 「줄어드는 초」 는 모두 ≈0 · 0 이다 — 뒤가 앞보다 1초 넘게 크면 까닭을 적는다.
- [ ] **Step 2: 기본 TMPDIR 한 바퀴(K17 · Review Focus 5)** — 고친 테스트 파일을 `TMPDIR="$(getconf DARWIN_USER_TEMP_DIR)"` 로 하나씩 돈다(값이 링크 꼴인지 먼저 적는다). 기대: 모두 실패 0. 붉으면 그 파일 · 단언을 적고 고친다.
- [ ] **Step 3: §5 점검(AC9 · AC10)** — 구현 보고에 기대는 꼴마다 한 줄씩(표의 「기대는 곳」 칸과 견준다). 지움을 막는 문서: 지운 파일이 없다(`git diff --name-only --diff-filter=D origin/main...HEAD` 0). 실행 · 목록 요구: 고친 파일 이름마다 `git grep -l -F <이름> -- 'plugins/*/tests/*' 'shared/tests/*'` 로 부르는 쪽을 찾아 돈다. import: `test_team_docs` 를 import 하는 `test_walk_docs.py` 가 OK. `# guards:`: `test_guards_coverage_bidirectional.sh`. 실패 원장(`codex-blessed-red.txt`) 등재 0. 부재 락 코퍼스: `test_presence_corpus_behavior.sh` · `test_no_new_duplication.sh`. 같은 글자 묶음: K1 의 `USED` · `SHARED` 가 세 파일에서 바이트 그대로(또는 G3 답대로 함께 바뀜). 그리고 `receivers.txt` 를 하나씩 돌려 실패 0 — AC10 의 다섯(`test_guards_coverage_bidirectional.sh` · `test_charter_citations.sh` · `test_epic_conductor_skill.sh` · `test_begin_round_snapshot.sh` · `test_presence_corpus_behavior.sh`)을 표에 따로 싣는다. 실패가 있으면 `B0` 사본에서도 같은지 가른다.
- [ ] **Step 4: 판 · 금지 파일(AC6 · AC9 · AC12 · AC14 · AC16)** — `git diff --name-only origin/main...HEAD` 에 `plugin.json` · `CHANGELOG.md` · `README.md` · `test_stage_prose_trim.sh` · `docs/testing.md` · `plugins/*/scripts/*` · `plugins/*/agents/*` · `plugins/*/skills/*` · `plugins/*/references/*` · `shared/*` 가 없다. 바뀐 파일이 파일 표의 것 · 설계문서 · 이 계획뿐이다. `git diff origin/main...HEAD -- docs/removed-tests.md` 는 더한 줄(E1–E4)뿐이다. 지운 파일 0. 고친 셸 테스트가 100755. 고친 파일 가운데 §4 의 5 에 든 것이 없다(AC16). tests · docs 만 바뀌었으니 판 올림이 없다 — 그 판단을 보고에 한 줄로.
- [ ] **Step 5: push** — `git push origin feature/test-prune-spec-distill-c`.
- [ ] **Step 6: 마지막 전체 리뷰** — 아래 「마지막 전체 리뷰에 싣는 것」 대로 Opus 리뷰어(쓰기 도구 없는 agent)를 띄우고, AC 보고를 git 이 추적하지 않는 `$W/ac-report.md` 에 쓴다. 이 PR 몫이 아닌 AC3 · AC4 · AC5 · AC17 은 「미룸 — 다른 PR(PR 1 · 2 · 3 · 로드맵 끝)」 으로 적게 한다.
- [ ] **Step 7: 미룸** — 리뷰가 「미룸」 · 「빠짐」 으로 낸 AC(AC13 과 다른 PR 몫은 빼고)와 리뷰 후속으로 미룬 것을 `## 미룸` 표(항목 · 이유 · 받는 곳)에 한 줄씩 더한다(4b-48 은 과제 19, 머지 안 된 덧붙임 파일은 과제 18 이 이미 올렸다). K4 의 새 단언은 미룸에 올리지 않고 보고에만 적는다(표 밖 후보). 과제 1 Step 3 에서 잡은 행이 있고 그 일을 끝냈으면 그 행을 지운다. 커밋 `docs(spec): E4 PR 4b-2 의 미룸 줄을 맞춘다`(바꿀 것이 없으면 건너뛴다) · push.
- [ ] **Step 8: 묶음 대조** — `python3 /Users/jeonghokim/.claude/plugins/cache/devbrew/spec-distill/11.1.0/scripts/check_bundle_coverage.py --impl docs/superpowers/specs/2026-11-26-test-prune-design.md "$W/ac-report.md" --acs "AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16"`. 출력(경고 포함)을 `$W/bundle-coverage.out` 에 두고 그대로 지휘자에게 보인다.
- [ ] **Step 9: PR 본문 재료(AC1 · AC2 · AC15)** — `$W/pr-body.md` 에 모아 지휘자에게 넘긴다.
  - 승인 표 — `table-pr4b2-final.md` 의 「PR 4b-2」 절(25–50)과 근거 커밋 큰 줄, `table-pr4b2x-final.md` 의 N1–N25(머지 안 된 파일의 행은 「미룸」 표시)를 그대로 싣는다.
  - 승인 줄 — 설계문서 `## 지휘 기록` 의 「표 승인 · 2026-11-29 · PR 4b-2」 · 「표 승인 · 2026-12-02 · PR 4b-2 덧붙임」 과 사용자 답(29 B · 43 · 44 B · 쓰는 조건 「없음」 · 덧붙임 표 · loop :86 지움 · 48행 미룸 · SHARED · USED 바이트 그대로).
  - 판정자 — 읽은 담당자 A · 다시 읽은 담당자 B(서로 다른 하위 agent — 본 표와 덧붙임 표 각각). 갈린 행은 29 · 43 · 44 와 덧붙임의 N1 · N2 · N4 · N5 · N10 · N12 · N14 · N17 · N19 · N21 · N22 · N23 이다(A · B 원문 그대로, 고른 쪽 표시).
  - 재판정 — G1–G4 와 정한 답(이 계획 `## 재판정 답`).
  - 시간 앞뒤 — `times.md`. 물기 대조 표 — `reduce-*.tsv.bite` 합계(물림 · 함께 짐 · 줄 수)와 과제 10 · 16 의 이빨 결과 · 기본 TMPDIR 한 바퀴.
  - §5 점검 표 · `docs/removed-tests.md` 에 더한 줄(E1–E6 — 머지 안 된 덧붙임 파일의 E5 · E6 은 빠진다) · AC15 「없음 — 줄인 뒤에는 쓰는 조건 2 를 벗어난다(사용자 답)」.
  - 겹침 — PR 4b-1(먼저 머지 · 같은 파일 여섯 · 4b-1 이 받는 쪽으로 기대는 review_handoff F4 AC3 와 end_gates :84 · :88 을 그대로 둠) · #357 · #372(36 · 48 의 대상 변화 · G4 · G1) · #359 · #364(K3) · 4a(epic_conductor · framing 자리 — 통합 리뷰 int-pr363).
  - 다음 정리 후보 — K4 의 새 단언 목록 · handover STOP_BULLET 단언(표 46행 기대는 곳).
  - 설계에 없던 결정(K 표).
- [ ] **Step 10: PR 번호 채움(AC8 — PR 을 연 뒤)** — 지휘자가 번호를 주면 `docs/removed-tests.md` 의 이 PR 줄 끝 `PR #<번호>` 를 채워 같은 PR 의 다음 커밋으로 올린다(`docs: 지운 테스트 기록에 PR 번호를 채운다` · push). 받지 못하면 자리표시를 두고 AC8 의 번호 부분을 「미룸 — PR 연 뒤」 로 보고한다.

## 마지막 전체 리뷰에 싣는 것

- 범위: `origin/main...HEAD` 전체. 리뷰어는 쓰기 도구가 없는 agent 다(Law 2). 모델은 Opus.
- 설계문서 `## Acceptance Criteria` 원문 · 승인 표 원문(`table-pr4b2-final.md` 의 「PR 4b-2」 · 사용자 답) · `table-pr4b2x-final.md`(N1–N25) · 이 계획의 `## 재판정 답` · `## AC 가르기` · `## 설계에 없던 결정` · `## 지운 것 기록 줄` · `pr4-337-list.md` · `reason-sentences-disposition.md`.
- 요청: 이 PR 몫 AC(`AC1,AC2,AC6,AC7,AC8,AC9,AC10,AC11,AC12,AC13,AC14,AC15,AC16`)마다 한 줄 `AC<n>: <구현됨|미룸|빠짐> — <근거(파일:줄 · 테스트 이름 · 명령 결과)>`. AC13 은 「미룸 — 지휘자 대조」. AC7 은 보안 범위 · K2 후보가 바이트 그대로인지(`keep-*.txt` 와 `git diff`)로 본다 — 줄인 단언 가운데 보안 갈래에 드는 것이 있으면 「빠짐」. AC8 은 지운 자리마다 E1–E6 줄이 머리 꼴대로 있는지(머지 안 된 덧붙임 파일의 줄은 빠질 수 있다), 넷째 줄 줄이기 · 50행에 줄이 없는 것이 맞는지, PR 번호 칸을 본다. AC9 · AC16 은 「해당 없음」 이 맞는지, AC15 는 「없음」 이 맞는지. AC3 · AC4 · AC5 · AC17 은 「미룸 — 다른 PR」.
- 요청: 설계문서 `## 있는 것 검토` 가 고른 것을 실제로 썼는지, 같은 것을 다시 만들지 않았는지 — 새 파일 없음 · 시간은 대상 파일만 공유 잠금 아래 · 기준은 `docs/testing.md` 그대로 · 점검에 `test_guards_coverage_bidirectional.sh` · `test_charter_citations.sh` · 평가 장치를 쓰지 않았는가.
- 끝에서 끝을 따로 물어라: 줄인 단언마다 확인의 수 · 꼴 · 범위가 그대로인가(`git diff "$B0" -- 'plugins/*/tests/*'` 에서 단언 줄이 지워지거나 범위가 넓어진 곳) · 물기 대조에 「안 물림」 이 남지 않았는가 · 수 단언(`once` · `=1` · `count=2`)이 녹색인가 · 부재 단언의 짝이 서는가 · #337 표 밖 · K1 · K2 · K3 · K4 의 줄이 바이트 그대로인가 · 46 :156 의 이음매 · 47 :152 의 차례와 라벨 · 37 :119 의 차례 대조가 열다섯을 다 보는가 · 33 의 도출이 SKILL 일곱을 다 담는가 · 50 의 손 집합이 RC7 을 빼는가 · 덧붙임: 줄인 바늘 여섯으로 interview 변이가 잡히는가 · `chain` 이 첫 쓰임보다 앞에 정의되고 조각이 그 문장 고유인가 · loop :59 · :134 의 `$PAR` 짝 · N8 의 남는 쪽 :31 이 바이트 그대로이고 interview_stage :1335 가 지워지지 않았는가(K21).
- **과제 사이 이음매를 따로 물어라:** 과제 1 의 합침 뒤 4b-1 이 고친 여섯 파일의 줄을 이 PR 이 다시 고치지 않았는가(4b-1 이 지운 자리 · 4b-1 K5 의 :84 · :88 · 4b-14 의 「C4(사실)」 · 배선 줄) · 과제 20 의 쓸기가 과제 3–18 의 단언 · 라벨 · 물기 대조가 기대는 글자를 바꾸지 않았는가 · K12 의 짝이 같은 낱말로 줄었는가.
- **TMPDIR 링크 꼴을 따로 물어라:** 고친 테스트가 기본 값(`getconf DARWIN_USER_TEMP_DIR`)에서도 도는가 — 과제 21 Step 2 의 결과를 근거로.
- 계획이 정한 낱말 규칙(K11)과 계획이 쓴 테스트 코드(과제 16 Step 1) · 계획이 정한 변이(과제 10 Step 6 · 과제 16 Step 3 · 과제 18 Step 4 · 8)는 계획이 정한 것이라고 밝혀 같은 눈으로 보게 한다.

## 테스트할 자리와의 대응

| 설계 「테스트할 자리」 | 이 계획 |
|---|---|
| 한 번 지어 복사하는 준비물 | 해당 없음 — 4b-2 는 준비물을 바꾸지 않는다 |
| 옮기거나 합친 확인 — 전에 잡던 것을 옮긴 뒤에도 잡는다(보안은 변이 넷 · 양성 대조) | 옮기거나 합친 확인은 없다. 줄인 확인은 「그 밖에 고친 확인」 이라 실패를 한 번 본다 — 과제마다 물기 대조(K10)가 줄인 단언 전부에서 본다. 보안 확인은 고치지 않고 바이트 대조로 그대로임을 본다(AC7). 넓힌 부재 락(과제 10 Step 6) · 기대값을 바꾼 확인(과제 16 Step 3)은 변이로 본다 |
