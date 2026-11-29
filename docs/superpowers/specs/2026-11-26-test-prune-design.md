---
name: test-prune
type: design
created_at: 2026-11-26
source_interview: docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/E4.md
roadmap: docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md
next_phase: superpowers:writing-plans
---

# 있는 테스트 정리 · Design

> 있는 테스트를 E2 의 기준으로 가르고 지우거나 합치거나 줄이거나 구조를 고친다. 값이 큰 데부터 가다 멈춘다 — 먼저 같은 준비물을 테스트마다 새로 세우는 덩어리 셋을 고쳐 시간을 줄이고, 다음에 지울 · 합칠 · 줄일 후보와 자주 깨지는 글자 대조를 다시 확인해 정리한다. PR 여섯이고 PR 마다 판정 표를 승인받는다.

## 목차

- [Context / Why](#context--why) · [Goals](#goals) · [Non-goals](#non-goals) · [Anti-goals](#anti-goals) · [Constraints](#constraints) · [Approaches](#approaches)
- [설계](#설계) — §1 PR 여섯과 순서 · §2 PR 하나의 걸음 · §3 준비물 PR 셋 · §4 정리 PR 셋의 대상 · §5 교차 참조 점검 · §6 보안 확인 · §7 지운 것 기록과 이력 주석 · §8 다른 일과의 겹침 · §9 끝난 뒤 다시 재기
- [테스트할 자리](#테스트할-자리) · [인터뷰와 달라진 것](#인터뷰와-달라진-것) · [있는 것 검토](#있는-것-검토) · [상류 · 하류 연계](#상류--하류-연계)
- [Acceptance Criteria](#acceptance-criteria) · [Files to Modify](#files-to-modify) · [Verification Plan](#verification-plan) · [Rejected Alternatives](#rejected-alternatives) · [미룸](#미룸) · [번호 대조](#번호-대조)
- [Metadata](#metadata) · [Handoff Context](#handoff-context) · [결정 기록](#결정-기록) · [지휘 기록](#지휘-기록)

## Context / Why

사용자는 이 레포의 테스트가 꼭 필요한 만큼인지, 덧대어 붙은 것인지 가려 최적으로 만들고 싶어 한다 — 가장 거슬리는 것은 값에 견줘 드는 비용이다(S1 · 지휘 대화 2026-11-25). 앞 에픽들이 재료를 마련했다 — E1 은 스위트 시간을 재고 느린 소수를 고쳤고, E5 는 테스트마다 비용 · 지키는 것 · 판정 후보를 표로 냈고, E2 는 가르는 차례와 승인 · 기록 규칙을 `docs/testing.md` 에 적었고, E3 은 글자 대조 말고 쓸 확인을 정했다. 이 에픽은 그 규칙을 있는 테스트에 실제로 대어 고친다.

조사(2026-11-26)로 본 판:

- **시간과 군더더기는 다른 테스트에 있다.** 시간의 78% 가 「구조를 고침」 후보 123개에 있다. 그 가운데 같은 준비물을 테스트마다 새로 세우는 덩어리 셋(팀 레포 15개 · 지휘 상태 레포 7개 · 문서 리뷰 원장 도우미 15개)이 약 2,250초다. 지우기 · 합치기 · 줄이기 후보 105개 가운데 82개는 1초도 안 걸린다 — 지워서 얻는 것은 시간이 아니라 양과 깨짐이다. 글자 대조로 자주 깨지는 테스트가 84개이고 고친 횟수 합은 많아야 1,218번이다.
- **E5 의 판정은 출발점일 뿐이다.** 재독에서 지움 · 합침 후보 48개 가운데 17개가 틀렸고, 비싼 16개 가운데 10개는 적힌 대로 고치면 잃는 확인이 있었다. 재독하지 않은 단위가 330개다. E5 뒤에 테스트 파일이 18개쯤 늘었다.
- **테스트끼리 기댄다.** 다른 테스트를 실행하거나 목록으로 요구하는 테스트, 다른 테스트 모듈을 import 하는 python 테스트, 규칙 문서 · README 가 이름으로 부르는 테스트가 있다(§5).

## Goals

- **G1.** 같은 준비물을 테스트마다 새로 세우는 덩어리 셋과 E1 이 넘긴 느린 테스트 · python 묶음 · 문서 리뷰 엔진 케이스를 준비물 단위로 묶어 고쳐, 그 테스트들의 시간을 줄인다(PR 1–3). 고침은 준비물 복사에 그치지 않고 실측으로 시간이 드는 곳(되풀이 확인 · 새로 띄우는 python · 값 읽기)까지 간다(§3 · B2).
- **G2.** 지우기 · 합치기 · 줄이기 후보와 자주 깨지는 글자 대조를 다시 확인해 정리한다 — 동작이 같은 문구 수정에 테스트를 고칠 일을 줄이고 테스트 파일과 줄 수를 줄인다(PR 4–6).
- **G3.** 지우는 것마다 무엇을 지켰는지와 누가 대신 지키는지를 남겨, 나중에 회귀를 좇는 세션이 찾게 한다(`docs/removed-tests.md`).
- **G4.** 끝난 뒤 겹치지 않은 한 바퀴를 다시 재 E1 의 기준선과 견준다.

## Non-goals

- §4 의 대상 1–6 에 들지 않는 「둠」 단위를 다시 읽는 것 — 값 순서로 가다 멈춘다(사용자 2026-11-26).
- 준비물 셋 밖의 「구조를 고침」 가운데 진단의 초가 20 미만인 83개(사용자 2026-11-26 — 미룸).
- 머지 전 대조의 구조(E1 의 일) · 스위트를 함께 돌리기와 닿는 테스트만 돌리기(S11 · S27 — 다시 잰 뒤 정한다).
- 플러그인이 다른 레포에 시키는 테스트 방식 · 플러그인의 계획과 구현 안내 · 교훈을 테스트로 남기는 규칙과 신중함 규칙.
- 테스트 파일 수와 줄 수에 숫자 목표를 두는 것(S17).
- 평가 케이스를 새로 더하는 것 — 조건에 드는 글자 확인을 고르기만 한다(§4).
- `tools/` 아래 테스트와 스크립트 — 경로 예약 밖이다(미룸).

## Anti-goals

- **잃은 줄 모르는 확인.** 구조를 고치거나 합치다가 어떤 확인이 사라졌는데 표에도 기록에도 없으면, 이 일은 테스트를 줄인 것이 아니라 구멍을 낸 것이다.
- **도장 찍기 승인.** 표가 너무 커서 사용자가 읽지 않고 승인하면 묶음 승인이 뜻을 잃는다(K11).
- **보안 확인이 느슨해짐.** 파일 단위로 「글자 확인」 이라 분류돼 보안 확인이 지워지거나 줄면 실패다(K6).

## Constraints

- 가르는 차례는 `docs/testing.md` 「값 대비 비용」 다섯 줄이다 — 위에서부터 묻고 처음 맞는 데서 멈춘다. 「애매하면 지운다」 는 두되 교차 참조까지 본 뒤 가른다(C4).
- 보안 갈래(`docs/testing.md` 「보안 갈래」)는 확인(줄 범위) 단위로 가르고, 첫째 줄(못 대면 지운다)과 넷째 줄(글자에 묶였으면 줄인다)을 쓰지 않는다(C6).
- PR 하나 = 묶음 하나 = 승인 한 번. 표를 먼저 만들어 보이고 승인받은 뒤에 지우는 커밋을 만든다(C12 · `docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」).
- 지운 테스트는 기록으로 남긴다(C7) — 꼴은 `docs/removed-tests.md` 머리의 줄 꼴이다.
- 행동을 정하는 문장만 글자로 지킨다(C8) — 가르는 규칙은 `docs/testing.md` 「글을 무는 확인」 이다.
- 이력 주석은 판정이 끝난 뒤 덜어 낸다(C13).
- 네 갈래(스크립트 동작 · 보안 장치 · 복사본 일치 · 문서 문구) 밖의 테스트(테스트를 시험하는 테스트 · 규칙 문서가 이름으로 부르는 테스트)도 같은 기준으로 가른다(C15). 네 갈래 가운데 통째로 없애는 갈래는 없다(C21).
- 앞단 로드맵의 `plugins/spec-distill/tests/test_stage_prose_trim.sh` 는 값 대비 비용 차례에 올리지 않는다(사용자 2026-11-24 · 알림 글).
- 판을 올리지 않는다 — `plugins/<X>/tests/` 와 `shared/tests/` 만 바꾸면 판 올림에 걸리지 않는다(CLAUDE.md 「plugin.json — 필수 키와 판 올림」).
- 경로 예약: `plugins/spec-distill/tests/` · `plugins/quality-gates/tests/` · `plugins/plugin-audit/tests/` · `plugins/project-init/tests/` · `shared/tests/` — 이 에픽이 쓰는 `docs/removed-tests.md` 는 로드맵 문서 PR #342(E3 머지 뒤 재분해 · 사용자 승인 2026-11-26)가 예약에 더했다(로드맵 E4 블록의 경로 예약). `docs/testing.md` 는 같은 PR 이 예약에 더했지만 이 설계는 바꾸지 않는다(Files to Modify) — 지움을 막는 문서로만 읽는다(§5).

## Approaches

PR 을 나누는 길 셋을 견줬고 사용자가 A 를 골랐다(2026-11-26 「A로 가자」).

- **A. 준비물 단위 PR 셋을 먼저, 그다음 플러그인 단위 정리 PR 셋 (고름).** 얻음: PR 마다 줄어든 시간이 바로 보이고 표가 작다. 준비물 PR 1 과 3 은 파일이 겹치지 않아 구현을 나란히 돌릴 수 있다. 내줌: 한 테스트 파일을 구조 PR 과 정리 PR 에서 두 번 고칠 수 있다 — 차례로 머지해 부딪히지 않는다.
- **B. 플러그인 단위로 구조와 정리를 한 번에(PR 넷).** 파일마다 한 번만 고치지만, spec-distill PR 하나에 193단위 · 약 2,560초가 몰려 표가 커지고 승인이 도장 찍기가 되기 쉽다(K11).
- **C. 판정 종류 단위(지움 · 합침 · 줄임 · 구조 PR 을 레포 전체로).** PR 마다 모든 플러그인을 건드려 다른 일(§8)과 크게 겹치고, 구조 고침은 준비물 단위가 싸다는 진단의 결론과 어긋난다.

끝 선은 「값 순서로 가다 멈춘다」 다(사용자 2026-11-26 「그래」) — 전수(422단위를 모두 다시 대어 보기)와 「시간 먼저, 정리는 나중」 을 견줬다.

## 설계

### §1 PR 여섯과 순서

| PR | 이름 | 대상 | 진단의 초(겹친 바퀴) |
|---|---|---|---|
| 1 | 팀 레포 준비물 | 팀 레포를 테스트마다 · 케이스마다 새로 세우는 15개(`test_human_gate.sh` · `test_human_gate_e2e.sh` · `test_team_status.sh` · `test_leader_seat_e2e.sh` · `test_team_tasks.sh` · `test_start_bundle.sh` · `test_human_record.sh` · `test_walk_next.sh` · `test_job_results.sh` · `test_team_stale.sh` · `test_conductor_state_branch_e2e.sh` · `test_team_coverage.sh` · `test_team_sync.sh` · `test_team_review_entry.sh` · `test_team_rules.sh` — 가짜 질문 창 세션 기록(`session_fixture`)을 쓰는 `test_human_gate.sh` · `test_leader_seat_e2e.sh` · `test_start_bundle.sh` · `test_human_record.sh` 도 이 안에 든다)와 E1 이 넘긴 느린 넷 가운데 팀 레포 밖의 `test_roadmap_status.sh` — 모두 `plugins/spec-distill/tests/` 의 셸 테스트 16개 | 약 935 |
| 2 | 지휘 상태 레포 준비물 · python 묶음 | 지휘 상태 레포를 케이스마다 세우는 7개(`test_conductor_branch.py` · `test_conductor_cross.py` · `test_conductor_status.py` · `test_conductor_mail.py` · `test_leader_seat.py` · `test_conductor_ledger.py` · `test_parallel_recommend.py`)와 `plugins/spec-distill/tests/` 폴더를 한 번 돌린 뒤 임시 폴더(`tmp*`)를 남기는 python 시험 — 어느 시험인지는 그 PR 의 판정 표를 만들 때 폴더를 한 번 돌려 시험별로 가려 표에 이름으로 싣는다(E1 이 「확인 못 함」 으로 넘겼다) | 약 740 |
| 3 | 문서 리뷰 원장 도우미 · 엔진 케이스 | 원장 도우미를 케이스마다 띄우는 15개 — `shared/tests/` 의 여덟(`test_docreview_mutations.sh` · `test_docreview_state.sh` · `test_docreview_route.sh` · `test_docreview_advice.sh` · `test_docreview_ask.sh` · `test_docreview_gate_plain.sh` · `test_docreview_intent.sh` · `test_docreview_gate_visibility.sh`)과 `plugins/spec-distill/tests/` 의 일곱(`test_reviewing_brief_residue.sh` · `test_seed_edit_screen.sh` · `test_framing_review_contract.sh` · `test_reviewing_spec_residue.sh` · `test_interview_state_flow.sh` · `test_begin_round_snapshot.sh` · `test_seed_review_log.sh`) — 와 엔진 케이스 모음(`shared/tests/fixtures/docreview/cases.sh` · `cases_advice.sh`). 같은 패턴의 나머지 `shared/tests/test_docreview_*` 는 이 PR 의 대상이 아니다 | 약 670 |
| 4 | spec-distill 정리 | §4 의 대상 가운데 `plugins/spec-distill/tests/` | — |
| 5 | quality-gates 정리 | §4 의 대상 가운데 `plugins/quality-gates/tests/` | — |
| 6 | 나머지 정리 | §4 의 대상 가운데 `shared/tests/` · `plugins/plugin-audit/tests/` · `plugins/project-init/tests/` | — |

- 순서: 1 · 3 → 2 → 4 → 5 · 6. 1 과 3 은 파일이 겹치지 않아 나란히 간다. 2 는 1 과 같은 폴더의 python 파일이라 1 뒤에 간다(`test_leader_seat.py` 를 `test_conductor_ledger.py` 가 import 하고, 팀 레포 쪽 셸 테스트와 준비물 도우미를 함께 쓸 수 있다). 정리 PR 은 그 폴더의 준비물 PR 이 머지된 뒤에 연다 — 같은 파일을 두 PR 이 동시에 고치지 않게.
- 준비물 PR 에서 그 파일의 지우기 · 합치기 · 줄이기 후보가 함께 보이면 같은 표에 실어도 된다(같은 파일을 두 번 여는 비용을 던다) — 판정 차례는 같다.
- 브랜치: PR 마다 하나다 — `feature/test-prune-<이름>`(예: `feature/test-prune-team-repo`). 로드맵 E4 블록의 `브랜치:` 칸은 지금 하나라 재분해로 여섯을 적는다(지휘자가 사용자 승인을 받아 로드맵 문서 PR 로 — 「인터뷰와 달라진 것」).

### §2 PR 하나의 걸음

1. **판정 표 만들기(읽기만).** 대상 테스트마다 읽는 담당자가 테스트 본문과 겹친다는 상대 테스트를 실제로 열어 `docs/testing.md` 「값 대비 비용」 의 차례로 판정한다. E5 의 재독 판정(`verdicts.tsv` 의 바로잡은 판정 · `rereads.md`)이 `rows.md` 보다 앞선다. 테스트가 머리말이나 주석에 스스로 적은 「지키는 것」 · 한계 · 사고 기록도 판정의 근거로 읽는다 — 그 글이 지키는 것을 대면 첫째 줄로 지우지 않는다. 다른 담당자가 그 표를 한 번 더 읽는다 — 판정이 갈린 행은 표에 둘 다 싣는다. 표를 읽은 담당자와 다시 읽은 담당자를 PR 본문에 적는다.
2. **승인.** 지휘자가 표를 사용자에게 보이고 승인받는다. 표의 칸은 E2 의 다섯(테스트 · 판정 · 지키던 것 · 겹침 상대를 열어 봤는가 · 보안 확인이 섞였는가)에 셋을 더한다 — 「고치면 잃는 확인」(구조를 고칠 때 · 없으면 「없음」) · 「줄어드는 초」(진단의 초 · 어림이면 그렇다고) · 「기대는 곳」(§5 의 점검 결과). 한 표가 사용자가 한 번에 읽을 크기를 넘으면(지휘자가 판단 — 넘었다고 본 까닭을 적는다) 그 PR 을 둘로 나눈다.
3. **계획 · 구현.** 승인된 표로 계획 담당자가 계획을 쓰고 구현 담당자가 고친다 — 계획은 그 PR 의 승인된 표를 입력으로 받는다(표 만들기와 승인 대기는 계획의 과제가 아니다. 지휘자가 걸음 1 · 2 를 끝낸 뒤 계획 담당자를 보낸다). 표에 없는 테스트는 고치지 않는다 — 구현 중 새 후보를 찾으면, §4 의 대상 1–6 에 드는 것만 그 폴더의 다음 정리 PR 표로 넘기고(그 폴더의 정리 PR 이 이미 머지됐으면 미룸), 대상에 들지 않는 것은 설계문서 `## 미룸` 에 올린다.
4. **기록.** 확인이 사라진 행은 `docs/removed-tests.md` 에 한 줄씩(§7). PR 본문에 승인받은 표를 그대로 싣는다.
5. **머지 전.** 교차 참조 점검(§5) · 전체 스위트 대조 · 품질 게이트(단위마다 — 사용자 2026-11-22) · 사용자 머지.

### §3 준비물 PR 셋

- **시간이 드는 곳을 먼저 잰다(B2).** 진단의 초는 파일 전체 시간이지 준비물을 다시 짓는 비용이 아니다 — 판정 표 담당자의 실측(2026-11-26)으로 준비물 짓기는 PR 1 대상 시간의 약 3–12%, PR 3 공유 파일 시간의 약 11% 였고, 나머지는 케이스마다 새로 띄우는 python · push/fetch · 확인마다 원장 값을 따로 읽는 python 이었다. 그래서 준비물 PR 의 고침은 넷 가운데 실측으로 시간이 드는 것을 고른다 — ① 준비물을 한 번 지어 복사 ② 같은 동작을 여러 표면에서 되풀이하는 확인을 대표만 남기고 줄이기(둘째 줄 · 보안이면 변이 넷 + 양성 대조) ③ 보고 글 · 상태를 python 한 번으로 읽게 묶기 ④ 값 읽기를 파일마다 한 프로세스로 묶기. 판정 표의 「줄어드는 초」 칸은 고침마다 따로 적는다.
- **고치는 길 ① 의 조건.** 준비물을 파일마다(또는 테스트 클래스마다) 한 번 지어 두고 케이스마다 복사해 쓴다 — 케이스마다 bare 원격 · 클론 · 커밋 · push 를 다시 하지 않는다. 복사가 깨지는 조건을 먼저 본다 — 상태에 절대 경로나 수정 시각이 박히는가, 도우미가 캐시를 쥐는가(진단의 되풀이된 잘못 3). 깨지면 그 자리만 케이스마다 다시 짓는다.
- **잃는 확인.** 진단 재독의 「고치면 잃는 것」 줄(`rereads.md`)을 표의 「고치면 잃는 확인」 칸으로 옮겨 시작한다. 예: `test_human_gate.sh` 의 케이스 26 · 27 은 단위로 내리면 잃는다 · `test_docreview_mutations.sh` 는 「행동 락 결과로 갈음」 하면 양성 대조를 잃는다. 잃는 확인을 그대로 두는 고치는 길이 있으면 그 길을 쓰고, 없으면 표에 적어 승인받는다.
- **PR 3 의 엔진 케이스.** E1 은 케이스 모음의 값 읽기를 한 프로세스로 묶는 일을 「고쳐 쓰는 줄이 많고 얻는 것이 30% 안팎이며 잘못 고칠 위험이 더 크다」 며 기각했다. 원장 복사로는 11% 안팎이라는 실측을 새 근거로 사용자가 그 길을 다시 열었다(B2). 첫 라운드 원장 복사(①)와 값 읽기 묶기(④)를 함께 한다 — PR 3 표의 답으로 ④ 는 하지 않았다(지휘 기록 2026-11-27). 잘못 고칠 위험은 있는 장치 둘로 막는다 — 골든 출력을 바이트로 견주는 `shared/tests/test_docreview_golden.sh` 를 고친 뒤에도 그대로 통과시키고, 변이 행렬 `shared/tests/test_docreview_mutations.sh` 의 변이 셀이 고친 뒤에도 전과 같이 실패하는 것(양성 대조 포함)을 본다. 고친 확인 하나라도 그 둘에서 달라지면 그 파일은 묶기 전으로 되돌린다.
- **PR 2 의 python 묶음.** 폴더마다 프로세스 하나로 도는 묶음이라 준비물을 `setUpClass` 수준으로 올리는 것이 기본이다. 케이스끼리 상태를 나누게 되면 케이스 순서에 기대지 않는지 본다(순서를 섞어 한 번 돌린다).
- **같이 쓰는 도우미.** 도우미를 바꾸지 않고 옆에 「한 번 지어 복사」 진입점을 더하는 길이 있으면 그 길을 먼저 쓴다. 도우미를 고치면 대상 밖에서 그 도우미를 쓰는 테스트(예: `session_fixture` 를 쓰는 `test_human_judge.py` · `test_session_fixture.py` · `test_session_record.py`)를 판정 표의 「기대는 곳」 칸에 적고, 그 PR 에서 함께 돌려 통과를 본다 — 그 테스트들의 확인은 바꾸지 않는다.
- **시간 재기.** PR 마다 그 PR 의 대상 파일만 다른 스위트와 겹치지 않게 한 번씩 돌린 초를 고치기 전과 뒤로 PR 본문에 싣는다(겹쳤으면 그렇다고).

### §4 정리 PR 셋의 대상

정리 PR 의 대상은 아래뿐이다 — 「둠」 은 다시 읽지 않는다.

1. E5 의 바로잡은 판정이 지움 · 합침 · 줄임인 단위(105개). 재독하지 않은 것은 겹침 상대를 열어 판정이 서는지부터 본다.
2. 거짓 실패 위험 「높음」 이거나 문구 대조인 단위(84개 — 1 과 겹친다). 판정은 다른 대상과 같이 다섯 줄을 위에서부터 묻는다 — 이 단위들은 넷째 줄(글자에 묶였으면 줄인다)에 걸리기 쉽고, 넷째 줄의 근거는 동작이 같은데 고친 커밋이나 문장 전체를 무는 확인 그 자체다(`docs/testing.md` 「값 대비 비용」). 유지 비용(고친 횟수)은 그 테스트에 대해 커밋 표본으로 다시 잰다(E2 설계).
3. E5 뒤에 새로 생긴 테스트 파일(`verdicts.tsv` 에 없는 것) — 같은 차례로 한 번 판정한다.
4. 받은 것: 앞단 로드맵 계획 4 의 `test_handover_repairs.sh` 에서 문장 거의 전체를 무는 단언 셋과 종료 2 목록 단언(그 PR 본문 「테스트할 자리」) · 가짜 응답 도우미(`plugins/quality-gates/tests/harness/agent_stub.py`)를 쓰는 테스트(E3 미룸) · `test_hook_output_schema.py` NG9 의 겹침까지 본 재판정 · `test_merge_check.sh` 장면 19 · 19b 의 시험 품질 셋 · `test_codex_backward_compat.sh` 의 fd 3 · 안쪽 실행 표지 · 「임시 폴더는 git 밖」 가정 둘(`test_run_own_tests.py` · `test_audit_sandbox_mutation_guard.sh`) · E1 미룸의 품질 게이트 선택 지적 가운데 `plugins/*/tests/` · `shared/tests/` 의 것(E1 설계 「미룸」).
5. 작업 트리 · `~/.claude` · 고정 `/tmp` 를 건드리는 테스트 여덟(진단 「작업 트리를 건드리는 테스트」)과 E1 대조가 찾은 하나 — 그 폴더의 정리 PR 에서 그 테스트가 임시 폴더 안에서만 쓰게 고친다.
6. 준비물 셋 밖에서 바로잡은 판정이 「구조를 고침」 이고 진단의 초가 20 이상인 15개(사용자 2026-11-26): `test_finish_pr_merge.sh` 71.3 · `test_control_plane.sh` 67.3 · `test_team_write.sh` 58.5 · `test_check_brief.sh` 50.7 · `test_ledger_wiring.sh` 36.2 · `test_framing_raw_source.sh` 25.6 · `test_dispatch_profile_inline.sh` 22.0(이상 `plugins/spec-distill/tests/` — PR 4) / `test_review_diff.sh` 53.5 · `test_other_teams.py` 41.0 · `test_intent_critic.py` 31.7 · `test_topic_head.sh` 24.0 · `test_topic_boundary.sh` 20.4 · `test_intent_wide.py` 20.0(이상 `plugins/quality-gates/tests/` — PR 5) / `shared/tests/test_copy_of_contract.sh` 40.8 · `shared/tests/test_invocation_surface.sh` 20.8(PR 6). 구조를 고치는 걸음은 §3 과 같다. 20초 미만 83개(약 380초)는 미룸이다.

**기대값을 검사 대상과 같은 식으로 내는 테스트.** 기대값을 검사 대상의 코드와 같은 식(같은 함수 · 같은 정규식 · 같은 계산)으로 만들어 견주는 확인은 깨질 수 없어 지키는 것을 한 문장으로 댈 수 없다 — 첫째 줄(못 대면 지운다)로 가른다. 기대값을 다른 출처(손으로 적은 값 · 문서의 예시 · 따로 만든 계산)로 바꿔 지킬 것이 생기면 셋째 줄(구조를 고친다)로 바꿔 판정하고 「고치면 잃는 확인」 칸에 「없음」 을 적는다(`docs/testing.md` 「좋은 테스트」 의 기대값 출처 규칙).

**「둠」 과 대상 2 의 관계.** 대상 2(글자에 묶인 84개)는 E5 판정이 「둠」 이어도 싣는다. 다시 읽지 않는 「둠」 은 대상 1–6 어디에도 들지 않는 「둠」 이다.

- **평가 케이스 조건 고르기.** 줄이는 글자 확인 가운데 `docs/testing.md` 「글자 대조 말고 쓰는 확인」 의 쓰는 조건 넷에 드는 것을 그 PR 본문에 목록으로 싣는다. 평가 케이스를 더하는 일은 하지 않는다 — 실제 모델을 부르는 돈이 들고 이 로드맵의 평가 상한(5달러)이 거의 찼다.
- **이유 문장 열넷.** 앞단 계획 3 이 남긴 「테스트가 글자로 무는 이유 문장 열넷」 은 이슈 #337 과 나눠 다룬다(사용자 2026-11-25). 이슈 본문은 열넷을 하나씩 들지 않는다 — PR 4 의 판정 표를 만들기 전에 지휘자가 앞단 지휘 세션에 그 목록(문서 · 문장 · 무는 테스트)을 묻는다. 그 문장을 무는 단언은 판정 표에 행으로 싣지 않는다 — 같은 파일의 다른 단언이 표에 행으로 오르면 그 행의 「기대는 곳」 칸에 「#337 — 이 파일의 단언 N개는 표 밖」 으로 적는다. 목록을 얻지 못하면 끝맺음 · 의도 싱크 · 컨텍스트 쌓기 본문의 이유 · 설명 문장을 무는 단언을 표에 싣기 전에 그 단언마다 앞단 지휘 세션에 알린다.

### §5 교차 참조 점검

지우거나 합치거나 옮기는 테스트마다 아래를 본다. 표의 「겹침 상대를 열어 봤는가」 와 함께 「기대는 곳」 을 그 행에 적는다.

| 기대는 꼴 | 보는 법 | 지킴 |
|---|---|---|
| 지움을 막는 문서가 이름으로 부른다 — `CLAUDE.md` · `docs/philosophy/` · `docs/plugin-authoring.md` · `docs/testing.md` · `docs/git-workflow/` · 플러그인과 `shared/` 의 `README.md` · `plugins/*/skills/**` · `plugins/*/references/**` · `plugins/*/agents/**` · `plugins/*/templates/**` | 그 자리들에서 파일 이름을 찾는다(`git grep` — 심볼릭 링크 · 숨김 폴더를 본다) | 이름이 불리는 테스트는 지우지 않는다. 합칠 때는 그 파일을 남는 쪽으로 한다. 꼭 없애야 하면 지휘자가 재분해로 가져간다(그 문서들은 경로 예약 밖이다). 기록인 자리(`docs/superpowers/**` · `docs/archive/**` · `CHANGELOG.md` · `docs/removed-tests.md` · 진단 자료)가 부르는 것은 막지 않는다 — 지난 기록이라 고치지 않는다 |
| 다른 테스트가 실행하거나 목록으로 요구한다(`test_epic_conductor_skill.sh` 의 락 여덟 · `test_begin_round_snapshot.sh` 의 코퍼스 목록 · `test_presence_corpus_behavior.sh` 의 소비자 셋 · `test_variant_of_contract.sh` · `test_intent_critic_wiring.sh` · `test_entry_safety_e1_e6.sh`) | 파일 이름을 찾는다 | 그 테스트를 같은 PR 에서 맞춘다 |
| 다른 python 테스트가 import 한다(`test_intent_critic.py` · `test_raw_source_text.py` · `test_leader_seat.py` · `test_team_docs.py` · `test_seed_grammar_crosscheck.py`) | `import` 를 찾는다 | 지우지 않거나, 쓰이는 도우미를 남는 파일로 옮긴다 |
| 테스트를 시험하는 테스트가 겨눈다(`test_agent_tools_lock_mutation.sh` · `_differential.sh` → `test_agent_frontmatter_keys.sh` / `test_agent_model_mutation.sh` → 짝 락 여덟) | 파일 이름을 찾는다 | 겨눈 쪽을 합치면 시험하는 쪽도 맞춘다 |
| `# guards:` 선언 | `test_guards_coverage_bidirectional.sh` 를 돌린다. 지운 락이 어떤 파일의 유일한 지킴이였는지 본다(넓은 락 여덟 밖의 아홉 파일) | 유일한 지킴이를 지우지 않는다 |
| 다른 테스트의 통과에 이빨이 기댄다(`test_no_new_duplication.sh` ← `test_copy_of_contract.sh`) | 머리 주석을 읽는다 | 기대는 쪽을 함께 본다 |
| 실패 원장(`codex-blessed-red.txt`) | 등재를 본다 | 같은 커밋에서 등재를 뺀다 |
| 부재 락의 코퍼스 | 그 테스트가 다른 락의 코퍼스였는지 본다 | 코퍼스가 줄어 공허해지는 락이 없는지 그 락을 돌려 본다 |

### §6 보안 확인

- 표의 「보안 확인이 섞였는가」 칸에 줄 범위를 적는다(`docs/testing.md` 「보안 갈래」 의 대상 여섯). 진단의 「보안 갈래: 예」 는 파일 단위라 넓다 — 그 표시를 그대로 쓰지 않고 확인마다 다시 본다.
- 보안 확인은 첫째 줄 · 넷째 줄로 지우거나 줄이지 않는다. 둘째 줄(겹침)과 셋째 줄(구조를 고침)은 쓴다.
- 보안 확인을 옮기거나 합치거나 고치면 변이(삭제 · 추가 · 반전 · 형태 바꾸기)로 실패를 보이고 양성 대조로 계측기가 살아 있음을 본다(`docs/testing.md` 「망가뜨려 보기」). 보안이 아닌 확인을 옮기거나 합치기만 했으면 전에 잡던 것 하나를 옮긴 뒤에도 잡는지 한 번 본다.

### §7 지운 것 기록과 이력 주석

- 확인이 다른 테스트로 옮겨지지 않고 사라지면 `docs/removed-tests.md` 에 한 줄을 남긴다 — 판정이 어느 줄이든. 상대가 이미 다 지켜 옮길 것이 없던 것은 「지금 지키는 것」 에 그 경로를 적는다. 확인을 옮긴 합치기와 줄이기는 남기지 않는다(`docs/testing.md`).
- PR 번호 칸은 PR 을 연 뒤에 채운다(같은 PR 의 다음 커밋).
- 이력 주석(언제 · 어느 PR · 누가 고쳤는지)은 그 PR 이 고친 파일에서 판정이 끝난 뒤 덜어 낸다. 확인이 무엇을 지키는지 · 왜 그 꼴인지 말하는 문장은 남긴다 — 실제 우회 기록처럼 판정 근거인 주석(RC37)은 지키는 것 한 문장으로 줄여 남긴다. 고치지 않은 파일의 이력 주석은 건드리지 않는다.

### §8 다른 일과의 겹침

- **끄기 변수 은퇴(앞단 로드맵 F7 둘째 계획 · `feature/switch-retirement`).** 은퇴한 변수를 재던 확인 40줄쯤을 `shared/tests/` · `plugins/*/tests/` 에서 지우거나 줄이고 `docs/removed-tests.md` 에 싣는다. 그 브랜치는 PR 2 · 3 의 대상 일부(`test_conductor_ledger.py` · `test_parallel_recommend.py` · `test_framing_review_contract.sh` · `test_seed_edit_screen.sh`)와 §4 의 받은 것 몇(`test_handover_repairs.sh` · `test_merge_check.sh` · `test_epic_conductor_skill.sh`)도 고친다.
  - 정리 PR(4–6): 그 브랜치가 고치는 파일은 그것이 머지된 뒤에 가른다 — 판정이 그 브랜치가 지운 확인을 다시 세지 않게.
  - 준비물 PR(1–3): 기다리지 않는다. 준비물 고침은 케이스의 준비를 바꾸고 그 브랜치는 확인 줄을 지우므로 같은 줄에 닿는 일이 드물다. 겹치는 파일을 고치기 전에 그 브랜치의 그 파일 diff 를 읽고, 그 브랜치가 지우는 확인은 준비물로 옮기지 않는다. 뒤에 머지되는 쪽이 기본 브랜치를 합쳐 맞춘다.
  - 두 경우 모두 판정 표를 만들기 전에 그 브랜치의 바뀐 파일 목록과 대상을 견주고, 겹치는 파일은 표의 「기대는 곳」 칸에 적는다. `docs/removed-tests.md` 는 두 일이 줄을 더하므로 머지 때 둘 다 남긴다.
- **이슈 #337.** §4 의 이유 문장 열넷.
- **이 로드맵 안.** 다른 에픽은 모두 머지됐다.

### §9 끝난 뒤 다시 재기

마지막 PR 이 머지되면 지휘자가 겹치지 않은 한 바퀴를 재 E1 의 기준선(겹치지 않은 바퀴 · 같은 대상 323개 · 4,293초)과 견주고, 테스트 파일 수와 줄 수를 시작 때와 견줘 이 문서 `## 지휘 기록` 에 싣는다(로드맵 끝의 로드맵 문서 PR 로). 줄 수 · 파일 수에는 목표를 두지 않는다(S17). 목표와 견주는 법은 E1 설계 §2 의 판단 규칙 그대로다 — 잰 한 바퀴 N 을 그때의 머지 전 대조 구조에서 PR 하나가 도는 바퀴 수만큼 곱해(E1 설계 §2 의 표 — 대조가 두 바퀴면 3 × N, 한 바퀴면 2 × N) E1 의 목표(PR 하나의 스위트 시간 1시간 30분 안)와 견준다. 그 값이 목표를 넘으면 함께 돌리기 · 닿는 테스트만 돌리기를 다시 정할지 사용자에게 묻는다(S27).

## 테스트할 자리

이 일은 테스트를 고치는 일이라 새로 지키는 동작은 준비물 도우미뿐이다.

| 자리 | 확인할 동작 | 잡는 것 · 못 잡는 것 | 테스트 파일 |
|---|---|---|---|
| 한 번 지어 복사하는 준비물 도우미(팀 레포 · 지휘 상태 레포 · 첫 라운드 원장) | 복사본끼리 상태를 나누지 않는다 — 한 케이스가 복사본에 쓴 것이 다음 케이스의 복사본에 보이지 않고, 복사본의 상태에 원본의 절대 경로가 남지 않는다 | 잡는 것: 케이스끼리 새는 상태 · 원본 경로가 박혀 다른 자리에서 깨지는 복사 / 못 잡는 것: 도우미 밖에서 케이스가 스스로 지은 상태 | 그 준비물을 쓰는 테스트 파일 안(도우미마다 한 케이스) — 새 파일을 만들지 않는다 |
| 옮기거나 합친 확인 | 전에 잡던 것 하나를 옮긴 뒤에도 잡는다(보안 확인은 변이 넷과 양성 대조) | 잡는 것: 옮기다 이빨이 빠진 확인 / 못 잡는 것: 표에 없던 확인의 소실(그것은 표와 리뷰가 본다) | 옮겨 간 테스트 파일 — 구현 보고에 싣는다 |

## 인터뷰와 달라진 것

- 묶음의 범위는 「있는 테스트를 가른다」 이고 끝 선이 없었다. 사용자가 「값 순서로 가다 멈춘다」 를 골랐다 — 「둠」 194단위는 다시 읽지 않는다.
- 묶음의 OQ22(앞단 글 줄이기와의 앞뒤)는 열린 채였다. 앞단 로드맵 F5 의 계획 3(글 줄이기 · PR #335)과 계획 4(PR #339)가 머지돼 기다릴 것이 없다.
- 로드맵 E4 블록의 `브랜치:` 는 하나(`feature/test-prune`)다. 이 설계는 PR 여섯에 브랜치 여섯을 쓴다 — 지휘자가 재분해로 블록을 고친다(사용자 승인이 든다). 승인 전까지는 첫 PR 을 `feature/test-prune` 에서 연다.
- 묶음은 「지우는 테스트를 이름으로 부르는 규칙 문서 고치기」 를 범위에 넣었지만 그 문서들(`CLAUDE.md` · `docs/plugin-authoring.md` · 철학 문서 · README)은 경로 예약에 없다. 이름이 불리는 테스트는 지우지 않는 쪽으로 범위를 좁혔다(§5) — 꼭 없애야 할 때만 재분해로 가져간다. 묶음 범위에서 뺀 이 일은 사용자가 승인했다(2026-11-26 설계 리뷰 「고친다 — 좁힌 범위 승인」).

## 있는 것 검토

| 있는 것 | 쓰는가 | 맞는 것 | 이유 |
|---|---|---|---|
| E5 진단 — `docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/test-value-audit.md` 와 같은 폴더의 `test-value-audit/` 안 `verdicts.tsv`(바로잡은 판정 · 재독 근거) · `rereads.md`(고치면 잃는 것) · `rows.md`(처음 읽은 행 — 재독이 앞선다) · `synthesis.md`(겹침 묶음 · 준비물 묶음 · 작업 트리를 건드리는 테스트) | 쓴다 — 출발점 | G1 · G2 · §1 · §4 | 단위마다 비용 · 판정 후보 · 고치면 잃는 것 · 준비물 묶음이 이미 있다. 재독 판정이 앞선다 |
| `docs/testing.md` 의 가르는 차례 · 보안 갈래 · 승인과 기록 · 망가뜨려 보기 | 쓴다 — 기준 | Constraints · §2 · §6 · §7 | E2 가 정했다. 이 설계는 규칙을 고치지 않는다 |
| `docs/removed-tests.md` | 쓴다 | G3 · §7 | 줄 꼴이 정해져 있고 항목이 비어 있다 |
| `test_guards_coverage_bidirectional.sh` · `shared/tests/test_charter_citations.sh` | 쓴다 — 점검 | §5 | 지운 락의 지킴 구멍과 헌장 인용을 이미 잰다 |
| 기존 준비물 도우미 — 팀 레포 `plugins/spec-distill/tests/fixtures/team_repo.sh`(PR 1 의 셸 테스트 15개가 불러 쓰고 그 안에서 `session_fixture` 를 부른다) · 지휘 상태 레포 `plugins/spec-distill/tests/conductor_branch_fixture.py`(PR 2) · 원장 도우미 `shared/tests/fixtures/docreview/cases.sh`(PR 3) | 쓴다 — 그 위에 한 번 짓기를 더한다 | G1 · §3 · AC3–AC5 | 새 도우미를 따로 만들지 않고 있는 도우미에 「한 번 지어 복사」 를 얹는다 |
| `tools/suite/` 의 파일별 시간 기록 | 쓴다 | §3 · §9 | E1 이 만든 시간 기록으로 고치기 전 · 뒤를 잰다 |
| E3 의 평가 케이스 장치(`tools/plugin-evals/run_evals.py`) | 쓰지 않는다 | — | 조건에 드는 확인을 고르기만 하고 케이스를 더하지 않는다(§4) |

직접 만드는 것은 없다 — 준비물 도우미에 「한 번 지어 복사」 를 얹는 것은 있는 도우미를 고치는 일이다.

## 상류 · 하류 연계

- **받는 곳.** E2 의 규칙 · 기록 꼴 · 승인 절차(`docs/testing.md` · `docs/removed-tests.md`) · E3 의 고른 장치와 미룸 셋 · E5 의 진단 표와 「E4 에 넘기는 것」 · E1 의 미룸(느린 넷 · python 묶음 · 문서 리뷰 엔진 케이스 · 그 밖의 행) · 알림 글(`test-criteria-notice.md`)의 E4 행 · 앞단 로드맵 계획 4 의 넘김(PR #339 본문 「테스트할 자리」).
- **넘기는 곳.** 지운 것 기록 → 회귀를 좇는 모든 세션(`docs/testing.md` 「지우기 · 합치기 · 줄이기의 승인과 기록」 끝 줄이 먼저 보라고 한다). 남긴 테스트의 묶음별 판정 → 각 PR 본문의 승인 표. 다시 잰 시간 → 이 문서 `## 지휘 기록` 과 사용자(§9).
- **되돌아오는 길.** 지운 테스트가 막던 실수가 다시 나오면 그 세션이 `docs/removed-tests.md` 에서 찾아 테스트를 다시 쓴다. 판정이 틀렸다고 머지 뒤에 드러나면 다음 정리 PR 의 표에 그 행을 다시 싣는다.
- **같은 상태를 읽는 표면.** `docs/removed-tests.md` 를 앞단 로드맵 F7 둘째 계획도 쓴다(§8). 같은 테스트 폴더를 그 계획과 이슈 #337 이 고친다. 이음매 담당은 지휘자다 — PR 마다 판정 표를 만들기 전에 그 브랜치들의 바뀐 파일과 견주고, 겹치면 앞단 지휘 세션에 알린다.

## Acceptance Criteria

- **AC1** PR 여섯(표가 커서 나눈 PR 포함) 각각의 본문에 승인받은 판정 표가 있다 — 칸은 테스트 · 판정 · 지키던 것 · 겹침 상대를 열어 봤는가 · 보안 확인이 섞였는가(줄 범위) · 고치면 잃는 확인 · 줄어드는 초 · 기대는 곳이고, 사용자의 승인 줄(날짜 · 고른 선택지)이 함께 있다. 표의 테스트를 지우거나 고치는 커밋은 승인 뒤에 있다.
- **AC2** PR 본문에 판정 표를 읽은 담당자와 다시 읽은 담당자가 적혀 있고 둘이 다르다. 둘의 판정이 갈린 행은 둘 다 실려 있다.
- **AC3** PR 1 의 판정 표가 구조를 고친다고 한 대상 파일마다, 표가 고른 고침(§3 의 ①–④)이 들어가 있다 — ① 을 고른 파일은 팀 레포를 케이스마다 새로 세우지 않는다(한 번 지어 복사). PR 본문에 대상 파일의 고치기 전 · 뒤 초가 있고, 고친 파일마다 뒤 초가 앞 초보다 작다 — 작지 않으면 까닭이 PR 본문에 있고 사용자가 승인했다.
- **AC4** PR 2 의 판정 표가 구조를 고친다고 한 대상 파일마다 표가 고른 고침이 들어가 있다 — ① 을 고른 파일은 지휘 상태 레포를 케이스마다 새로 세우지 않는다. spec-distill python 폴더를 한 번 돌린 뒤 이 PR 의 대상이 남긴 임시 폴더가 없다. PR 본문에 고치기 전 · 뒤 초가 있고, 고친 파일마다 뒤 초가 앞 초보다 작다 — 작지 않으면 까닭이 PR 본문에 있고 사용자가 승인했다.
- **AC5** PR 3 의 판정 표가 구조를 고친다고 한 대상 파일마다 표가 고른 고침이 들어가 있다 — ① 을 고른 파일은 첫 라운드 원장을 케이스마다 새로 짓지 않는다. `test_docreview_golden.sh` 가 고친 뒤에도 통과하고, 변이 행렬 테스트의 변이 셀이 고친 뒤에도 전과 같이 실패하며 양성 대조가 남아 있다(④ 를 한 파일이 있으면 구현 보고에 그 결과를 싣는다). PR 본문에 고치기 전 · 뒤 초가 있고, 고친 파일마다 뒤 초가 앞 초보다 작다 — 작지 않으면 까닭이 PR 본문에 있고 사용자가 승인했다.
- **AC6** 정리 PR 의 판정 표가 §4 의 대상 1–6 만 싣는다 — 대상 1–6 에 들지 않는 「둠」 단위는 싣지 않는다(겹침 상대로 연 것은 「기대는 곳」 칸에만 나온다). 대상 6 의 15개가 그 플러그인의 정리 PR 표에 있다.
- **AC7** 보안 확인(줄 범위)이 첫째 줄이나 넷째 줄 판정으로 지워지거나 줄지 않았다. 옮기거나 합치거나 고친 보안 확인마다 변이 넷과 양성 대조 결과가 구현 보고에 있다.
- **AC8** 확인이 옮겨지지 않고 사라진 행마다 `docs/removed-tests.md` 에 머리의 줄 꼴대로 한 줄이 있고, PR 번호 칸이 채워져 있다.
- **AC9** §5 첫 줄의 「지움을 막는 문서」 가 이름으로 부르는 테스트 파일이 지워지지 않았다 — 머지 전에 이 브랜치가 지운 파일 이름마다 그 자리들을 찾아 0건이다(기록인 자리는 세지 않는다).
- **AC10** §5 의 점검을 PR 마다 했다 — 그 PR 의 구현 보고에 기대는 꼴마다 본 결과가 있고, `test_guards_coverage_bidirectional.sh` · `test_charter_citations.sh` · `test_epic_conductor_skill.sh` · `test_begin_round_snapshot.sh` · `test_presence_corpus_behavior.sh` 가 통과한다.
- **AC11** 그 PR 이 고친 파일에서 이력 주석이 덜어졌고, 무엇을 지키는지 말하는 문장은 남아 있다.
- **AC12** 어느 플러그인의 `plugin.json` 판도 바뀌지 않는다.
- **AC13** PR 마다 전체 스위트에 그 브랜치만의 새 실패가 없다.
- **AC14** `plugins/spec-distill/tests/test_stage_prose_trim.sh` 가 이 에픽의 어느 PR 에서도 바뀌지 않는다.
- **AC15** 정리 PR 본문에 줄인 글자 확인 가운데 평가 케이스 조건 넷에 드는 것의 목록이 있다(없으면 「없음」).
- **AC16** §4 의 5 에 든 테스트 가운데 그 PR 이 고친 것은 작업 트리 · `~/.claude` · 고정 `/tmp` 에 쓰지 않는다.
- **AC17** 마지막 PR 머지 뒤 겹치지 않은 한 바퀴의 합계 · 파일 수 · 줄 수가 시작 때 숫자와 나란히 이 문서 `## 지휘 기록` 에 있다. 잰 값을 그때의 대조 구조의 바퀴 수만큼 곱해 E1 의 목표(PR 하나 1시간 30분)와 견준 값이 함께 있고, 목표를 넘었으면 함께 돌리기 · 닿는 테스트만 돌리기를 다시 정할지 사용자에게 물은 줄이 있다(§9).

## Files to Modify

| 파일 | 하는 일 |
|---|---|
| `plugins/spec-distill/tests/` 아래 테스트와 준비물 도우미 | PR 1 · 2 · 4 |
| `shared/tests/` 아래 테스트 · `shared/tests/fixtures/docreview/` | PR 3 · 6 |
| `plugins/quality-gates/tests/` 아래 테스트 | PR 5 |
| `plugins/plugin-audit/tests/` · `plugins/project-init/tests/` 아래 테스트 | PR 6 |
| `docs/removed-tests.md` | 사라진 확인마다 한 줄 |
| `docs/testing.md` | 바꾸지 않는다 — 그 문서가 이름으로 부르는 본(`test_ledger_wiring.sh` 등)은 §5 첫 줄대로 합칠 때 남는 쪽이라 이름이 바뀌지 않는다 |

어느 파일을 지우고 합칠지는 PR 마다 승인받은 표가 정한다.

## Verification Plan

1. PR 마다 판정 표를 두 담당자가 만들고 사용자가 승인한다(AC1 · AC2).
2. 고친 테스트를 돌린다 — 새로 쓴 도우미 확인은 실패를 먼저 본다. 옮긴 확인은 전에 잡던 것 하나를 옮긴 뒤에도 잡는지 본다. 보안 확인은 변이 넷과 양성 대조를 구현 보고에 싣는다(AC7).
3. §5 의 점검과 거기 적은 테스트 다섯을 돌린다(AC10). 지운 파일 이름마다 레포 전체를 찾는다(AC9).
4. 대상 파일만 겹치지 않게 돌려 고치기 전 · 뒤 초를 잰다(AC3–AC5).
5. 전체 스위트는 머지 전 대조가 돈다(AC13). 품질 게이트를 PR 마다 돌린다.
6. 마지막에 겹치지 않은 한 바퀴를 잰다(AC17).

## Rejected Alternatives

- **E5 의 판정을 그대로 집행하기.** 지움 · 합침 후보 48개 가운데 17개가 틀렸다 — 다시 읽지 않으면 지킬 것이 있는 테스트를 지운다.
- **이름이 불리는 테스트를 지우고 그 문서를 함께 고치기.** 그 문서들은 경로 예약 밖이고 다른 로드맵(앞단 F6 · F7 · 지휘 R5)이 쥐고 있다. 지울 필요가 생기면 그때 재분해로 가져간다.
- **보안 표시를 파일 단위로 쓰기.** 진단의 표시가 넓어 지킬 것이 없는 확인까지 보호받는다. 기준 문서대로 확인 단위로 본다.
- **평가 케이스를 더해 줄인 글자 확인을 메우기.** 돈이 들고 평가 상한이 거의 찼다. 기준 문서는 평가를 글자 확인에 「더하는」 것으로 정했다 — 줄이는 근거가 아니다.
- **준비물 복사만 하기(설계 처음의 기본).** 실측으로 PR 1 · 3 을 합쳐 약 90초만 줄었다 — 시간 목표에 거의 닿지 않아 사용자가 넓혔다(B2).

## 미룸

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| `tools/suite/` 시험의 시간 문턱 · 건너뛴 모듈의 키 · python 러너 알림 개수 · `test_suite_only_failed.py` 기록 이름 · `run-all.sh` · `run_unittest_dir.py` 의 품질 게이트 지적(E1 미룸) | 경로 예약 밖(`tools/`)이다 | 없음 — 다음에 `tools/suite` 를 고치는 일 |
| `tools/plugin-evals/run_evals.py` · `test_run_evals.py` 의 품질 게이트 제안(E3 머지 앞 리뷰) | 경로 예약 밖이다 | 없음 — 다음에 그 스크립트를 고치는 일 |
| 러너의 버림 알림이 목록 줄을 그대로 싣는 것 · `merge_check.py` 기준 사본 알림(E1 미룸) | 테스트가 아니라 스크립트다 | 없음 |
| 덜 또렷한 문장 · 긴 흐름에서 평가의 흔들림과 값 재기(E3 미룸) | 평가 케이스를 더하지 않는다(§4) | 없음 — 평가 케이스를 더하는 일 |
| §4 의 대상에 들지 않는 「둠」 단위의 재판정 | 값 순서로 가다 멈춘다(사용자 2026-11-26) | 없음 — §9 의 숫자를 보고 사용자가 다시 정할 수 있다 |
| 준비물 셋 밖의 「구조를 고침」 가운데 진단의 초가 20 미만인 83개(약 380초) | 하나에 평균 5초 미만이다(사용자 2026-11-26) | 없음 — §9 의 숫자를 보고 사용자가 다시 정할 수 있다 |
| PR 3 · `cases.sh` r1 템플릿 폴더를 병행으로 나누면 `_r1_save` 의 `$$` 임시 이름이 부딪는다(한 셸의 `$(…)` 들은 `$$` 가 같다) | 지금은 그 쓰임이 없다 — 켜는 여섯 파일은 실행마다 새 폴더 · 행렬은 실행마다 `$BASE_MUT` 이고 r1 을 차례로 부른다 | 없음 — 다음에 r1 템플릿 폴더를 병행으로 나누는 일 |
| PR 3 · 복사본이 새로 지은 원장과 같은지(다시 적기의 `log_line` · 다시 찍은 시작 표식 · begin-round 종료 0 만 저장)를 늘 지키는 확인이 없다 — 골든을 템플릿을 켠 채 돌릴 때만 보인다. 둘째 r1 이 복사 길을 탔는지는 `case_r1_template_isolated` 가 잰다 | 지금 판정에 닿지 않는다 — 켜는 여섯 파일은 원장 로그 · 실패 원장의 표준 오류를 읽지 않고, 행렬은 traceback 있음/없음으로 가른다 | 없음 — 다음에 `cases.sh` 의 r1 템플릿 길을 고치는 일(그때 케이스 하나) |
| PR 3 · `case_AC38_audit_row10_11_entry_flags`(`cases.sh`) 가 `dmc` 를 지우지 않아 `test_docreview_state.sh` 실행마다 `docreview-XXXXXX` 폴더 하나가 남는다 | 승인 표에 없는 기존 동작 — 이 PR 은 표에 없는 확인을 고치지 않는다 | E4 PR 6(shared/tests 정리) 판정 표 후보 — §4 대상에 들지 않으면 없음 |
| PR 3 · 공유 잠금은 잠금 밖 세션의 스위트를 막지 못해 PR 마다 앞 · 뒤 초 재기가 겹친다(PR 3 의 −1.5초 언저리 셋은 흔들림 범위) | 지휘 도구 · 잠금이라 경로 예약 밖이다 | E4 §9 의 마지막 재기(지휘자가 겹치지 않은 바퀴를 잰다) |
| `test_roadmap_status.sh` 에서 실패를 삼키는 쓰기가 읽기 전용 행동 검사 · snap 비교를 지나고 정적 검사 하나에만 막힌다(이번 PR 전부터 있던 빈 곳 — 보안처럼 다룬다) | PR 1 의 범위(③ · ④)가 아니다 | 없음 — 다음에 `test_roadmap_status.sh` 의 읽기 전용 확인을 고치는 일(§4 대상 밖) — 다음에 그 확인을 고치는 세션이 받는다 |
| `conductor_ledger.py` `_has_kind` 의 「줄 없음」 갈래에서, 꼴을 못 읽은 계획 검토 줄을 재는 테스트 | 원래부터 없다 — 옛 테스트도 재지 않았다(잃은 것이 아니다) | 없음 — 다음에 `_has_kind` 의 「줄 없음」 확인을 고치는 일(§4 대상 밖) — 다음에 `_has_kind` 나 그 테스트를 고치는 세션이 받는다 |
| `test_team_status.sh` 의 `trap 'rm -rf "$T"'` 이 끝날 때의 `$T` 만 지워, 묶음 안에서 멈추면 바깥 임시 폴더가 남는다(이번 PR 전부터) | PR 1 의 범위 밖이다 | 없음 — 다음에 `test_team_status.sh` 의 임시 폴더 정리를 고치는 일(§4 대상 밖) — 다음에 그 파일의 trap 을 고치는 세션이 받는다 |
| `docs/removed-tests.md` 의 케이스 칸에 칸 구분자 ` · ` 가 섞인 줄(`15 · 16` 등) | 계획이 정한 글이고, 지금 그 파일을 읽는 스크립트가 없다 | 없음 — 그 파일을 기계로 읽는 일이 생길 때 |

## 번호 대조

| 번호 | 반영/기각 | 자리 또는 이유 |
|---|---|---|
| C4 | 반영 | Constraints · §5 — 교차 참조까지 본 뒤 가른다 · 시간은 준비물 PR 로 따로 |
| C6 | 반영 | §6 — 보안 확인은 첫째 · 넷째 줄을 쓰지 않는다 |
| C7 | 반영 | §7 · AC8 |
| C8 | 반영 | Constraints · §4 의 2 — 글을 무는 확인 규칙으로 줄인다 |
| C12 | 반영 | §2 · AC1 — PR 마다 표를 승인 |
| C13 | 반영 | §7 · AC11 |
| C15 | 반영 | Constraints · §5 — 테스트를 시험하는 테스트 · 이름이 불리는 테스트도 같은 차례 |
| C20 | 반영 | Goals G2 — 있는 테스트를 지우고 합친다 |
| C21 | 반영 | Constraints — 통째로 없애는 갈래는 없다 |
| C25 | 반영 | §3 · §4 — 글자에 묶인 테스트는 넷째 줄 · 기대값을 같은 식으로 내는 테스트는 판정 표에서 첫째 줄로 가른다 |
| C26 | 반영 | §4 의 2 — 금지 문장 · 걸음 문장은 글자 확인을 남기고 질문 표의 한 줄 전체 · 보고 글의 첫 줄과 끝 문단은 테스트마다 가른다 |
| OQ3 | 반영 | §4 의 2 — 기준은 E2 가 닫았다. 테스트마다 대어 본다 |
| OQ10 | 반영 | §2 — 읽는 담당자 둘이 판정하고 사용자가 PR 마다 승인 |
| OQ12 | 반영 | §5 — 네 갈래 밖도 같은 차례 |
| OQ13 | 반영 | §7 — 고친 파일에서 판정 뒤 |
| OQ14 | 반영 | §6 |
| OQ15 | 반영 | §7 — 지운 것 기록 |
| OQ18 | 반영 | §4 의 2 — 규칙은 E2 가 닫았고 테스트마다 대어 보는 일을 여기서 한다 |
| OQ20 | 반영 | §7 — 자리와 꼴은 E2 가 닫았다(`docs/removed-tests.md`) |
| OQ22 | 반영 | 인터뷰와 달라진 것 — 앞단 계획 3 · 4 가 머지돼 기다릴 것이 없다 |
| RC20 | 반영 | §5 — 다른 테스트의 통과에 이빨이 기대는 꼴 |
| RC21 | 반영 | §5 — 테스트를 시험하는 테스트 |
| RC22 | 반영 | §5 — 이름으로 부르는 문서. 지우지 않는 쪽으로 정했다 |
| RC24 | 반영 | §4 의 2 — 절차의 걸음 문장은 글자로 지킨다 |
| RC25 | 반영 | §4 의 2 — 질문 표의 한 줄 전체는 테스트마다 가른다 |
| RC26 | 반영 | §2 — 테스트가 스스로 댄 「지키는 것」 은 판정 표의 근거로 읽는다 |
| RC30 | 반영 | §4 의 2 — 글자로 지키기로 한 금지 문장 |
| RC31 | 반영 | §5 · Rejected Alternatives — 최상위 규칙 문서는 다른 로드맵이 쥐어 고치지 않는다 |
| RC32 | 반영 | 인터뷰와 달라진 것 — 앞단 글 줄이기는 머지됐다 |
| RC33 | 반영 | Context — 시간은 E1 이 맡았고 이 일은 준비물 단위로 잇는다 |
| RC34 | 기각 | 10월 로드맵의 에픽은 모두 머지됐다 — 이 설계에 닿는 것이 없다 |
| RC35 | 반영 | §7 — 이력 주석은 판정 근거이자 덜어 낼 몫 |
| RC36 | 반영 | §6 — 보안 리뷰어 정의의 줄 전체 확인은 보안 갈래 |
| RC37 | 반영 | §7 — 실제 우회 기록은 지키는 것 한 문장으로 남긴다 |
| RC42 | 반영 | §5 · AC10 — 지키는 문서 선언 점검을 PR 마다 돌린다 |
| RC43 | 반영 | §4 의 2 — 보고 글의 첫 줄 · 끝 문단은 테스트마다 가른다 |
| RC52 | 반영 | §5 — 실패 원장은 같은 커밋에서 뺀다 |
| RC54 | 반영 | §7 — 지운 것 · 대신 맡는 것 · 이유를 한 줄에 |
| RC55 | 반영 | §7 — 기록을 기계가 읽게 하는 선례(줄 꼴이 정해져 있다) |
| K2 | 반영 | §7 — 지운 것 기록 |
| K3 | 반영 | §7 — 판정 뒤에 던다 |
| K6 | 반영 | §6 — 확인 단위로 가른다 |
| K7 | 반영 | §5 |
| K11 | 반영 | §1 · §2 — 표가 크면 PR 을 나눈다 |
| ST1 | 반영 | §5 · §1 — 판정 입력에 교차 참조를 넣고 시간은 준비물 단위로 따로 잡는다 |
| S1 | 반영 | Context · Goals |
| S6 | 반영 | Constraints — 「애매하면 지운다」 를 교차 참조 뒤에 |
| S8 | 반영 | §6 |
| S9 | 반영 | §7 |
| S10 | 반영 | §4 의 2 |
| S12 | 반영 | §4 의 2 — 금지 문장 · 걸음 문장 |
| S15 | 반영 | §2 |
| S16 | 반영 | §7 |
| S18 | 반영 | §5 |
| «swe-google-ch12» | 반영 | Anti-goals · §7 — 지우면 구멍이 생길 수 있어 기록을 남긴다 |

## Metadata

- 묶음: `docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/E4.md` · 로드맵 블록 E4.
- 조사: 2026-11-26 — 지휘 세션이 묶음 · 로드맵 블록을 읽었고, 읽는 담당자 셋이 E5 진단과 E1 미룸 · E2 와 E3 의 규칙과 미룸 · 테스트끼리 기대는 자리를 읽었다(요약은 지휘 상태 폴더의 E4 기록 폴더). 앞단 지휘 세션의 알림(2026-11-26)을 반영했다.
- 계획 나누기: PR 마다 계획 하나 — 여섯(표가 커서 나누면 더).
- 판 올림: 없다(설치본에 실리는 파일을 바꾸지 않는다).

## Handoff Context

**사용자가 정한 것.** 끝 선은 「값 순서로 가다 멈춘다」 — 준비물 셋을 고치고 지우기 · 합치기 · 줄이기 후보와 자주 깨지는 글자 대조를 다시 확인해 정리하며 「둠」 194단위는 다시 읽지 않는다(2026-11-26 「그래」). PR 나누기는 A — 준비물 단위 PR 셋 먼저, 그다음 플러그인 단위 정리 PR 셋(2026-11-26 「A로 가자」). 준비물 셋 밖의 「구조를 고침」 은 진단의 초가 20 이상인 15개만 정리 PR 에 넣고 나머지 83개는 미룸이다(2026-11-26 「그래 진행해」 — 빌더 점검이 물은 것). 이름이 불리는 테스트는 지우지 않는다. 그 테스트를 부르는 규칙 문서를 고치는 일은 묶음 범위에서 뺀다(2026-11-26 설계 리뷰 「고친다 — 좁힌 범위 승인」 · 결정 기록 D1.1 — 처음엔 작성자가 정했고 리뷰가 짚어 사용자가 승인했다. D1.1 줄 끝의 「작성자가 정한 것이다」 는 승인 전 지적의 요약이다). 앞서 정한 것: 시간을 가장 먼저 · 무겁게(S3) · 묶음 단위 승인(S15) · 보안 갈래 예외(S8) · 지운 것 기록(S9) · `test_stage_prose_trim.sh` 는 차례에 올리지 않음(2026-11-24) · 이유 문장 열넷은 이슈 #337 과 나눔(2026-11-25 · 앞단 로드맵).

**작성자가 정하고 사용자가 되비춤에서 고치지 않은 것(2026-11-26 「없어 다음으로」).** 순서는 시간 쪽 먼저 · E5 판정은 출발점으로만 쓰고 묶음마다 다시 읽고 다른 담당자가 한 번 더 읽는다 · 구조를 고치다 잃는 확인은 표에 적어 승인받는다 · E5 뒤에 생긴 테스트도 같은 기준으로 그 플러그인의 정리 묶음에서 읽는다 · 끄기 변수 은퇴와 겹치는 파일은 그 머지 뒤에 가른다 · 앞단 새 락의 문장 전체 단언은 E4 가 좁힌다 · 끝난 뒤 겹치지 않은 한 바퀴를 다시 잰다.

**작성자가 정한 것(사용자가 고른 것이 아니다).** PR 여섯의 대상 묶음(특히 `test_roadmap_status.sh` 와 `session_fixture` 를 쓰는 넷을 PR 1 에 넣은 것) · 순서 1 · 3 → 2 → 4 → 5 · 6 · 표에 더한 칸 셋(고치면 잃는 확인 · 줄어드는 초 · 기대는 곳) · 표가 크면 PR 을 나누는 규칙 · 평가 케이스를 더하지 않는 것 · 이력 주석은 고친 파일에서만 · 작업 트리를 건드리는 테스트를 정리 PR 에서 고치는 것 · 브랜치 여섯과 이름 꼴 · 준비물 도우미의 확인을 새 파일 없이 그 테스트 안에 두는 것.

**빌더 점검(2026-11-26 · 읽는 담당자 하나)이 물은 여섯과 처리.** ① 준비물 셋 밖의 「구조를 고침」 98개 → 사용자가 정했다(위). ② 끄기 변수 은퇴와 준비물 PR 의 겹침 → 작성자가 정했다: 준비물 PR 은 기다리지 않는다(§8). ③ 지움을 막는 문서의 범위 → 작성자가 정했다: §5 첫 줄의 목록 · 기록인 자리는 막지 않는다(AC9). ④ 글자에 묶인 84개 가운데 「둠」 → 대화에서 이미 답했다: 싣는다(§4). ⑤ 이유 문장 열넷의 목록 → 작성자가 정했다: PR 4 표 전에 앞단 지휘 세션에 묻고 표에서 뺀다(§4). ⑥ 계획이 표를 받는가 → 대화에서 이미 답했다: 승인된 표를 입력으로 받는다(§2).

**계획이 정할 것.** 준비물 도우미의 짜임(파일마다 · 클래스마다 · 실행마다 한 번) · 복사가 깨지는 자리의 처리 · 대상 파일의 시간을 재는 명령 · 판정 표의 줄 순서.

## 결정 기록
- D1.1 · r1 · adopt · ca4b11f2#r1.1 · "고친다 — 좁힌 범위 승인" — 에픽 묶음은 지우는 테스트를 이름으로 부르는 규칙 문서를 고치는 일을 범위에 넣었다. 이 설계는 그 일을 빼고, 이름이 불리는 테스트는 지우지 않는 쪽으로 좁혔다. 사용자가 고른 결정이 아니라 작성자가 정한 것이다.
- B1 · 결정 · 2026-11-26 · 리뷰 3라운드가 남긴 고칠 곳 둘(기대값을 같은 식으로 내는 테스트 · 테스트가 스스로 적은 지키는 것)과 참고로 분류한 지적 여섯(경로 예약 · 담당자 적기 · 시간 판정 · 새 후보 · 넷째 줄 표현 · 준비물 도우미)을 계획 담당자에게 넘기지 않고 지금 설계문서에서 고친다. 재리뷰 상한에 닿았고 추가 라운드는 열지 않는다 — 지휘자가 사용자에게 여쭸다 — 「지금 고친다 · 진행 옵션으로 / 추가 라운드 열지 않음」
- docreview 계수 — spec-distill-59ec298a/2026-11-26-test-prune-design-0e2b93b2a62fc1d9 r1: advice_new=2 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-11-26-test-prune-design-0e2b93b2a62fc1d9 r2: advice_new=1 · advice_repeat=2 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-11-26-test-prune-design-0e2b93b2a62fc1d9 r3: advice_new=5 · advice_repeat=1 · mc_preexisting_new=2
- B2 · 결정 · 2026-11-26 · 재결정(spec 승인 뒤) — 원래: 준비물 PR 셋은 준비물을 한 번 지어 복사한다 · 값 읽기 묶기는 E1 이 기각한 길이라 기본이 아니다(§3 · G1 · AC3–AC5) / 재결정: 실측으로 시간이 드는 곳까지 넓힌다 — 준비물 복사 · 되풀이 확인 줄이기 · python 한 번으로 묶기 · 값 읽기 묶기 가운데 표가 고른다. 값 읽기 묶기의 위험은 골든 대조와 변이 행렬로 막는다 / 근거: PR 1 · PR 3 판정 표 담당자의 실측 — 준비물 복사로 PR 1 935초 가운데 약 30초 · PR 3 공유 파일 556초 가운데 약 60초(지휘 상태 폴더 files/relay/E4/table-pr1-a.md · table-pr3-a.md) — 「시간이 드는 곳까지 넓힌다 (권장)」

## 지휘 기록

- 2026-11-26 · 흐름 — 설계 흐름(brainstorming → spec 리뷰 → 계획 → 구현)으로 간다. 로드맵 블록에 `흐름:` 칸이 없다.
- 2026-11-26 · 설계 전 조사 — 읽는 담당자 셋(Sonnet — 정해진 파일을 읽고 요약하는 일)을 나란히 띄웠다: E5 진단과 E1 미룸 · E2 와 E3 의 규칙과 E4 넘김 · 테스트끼리 기대는 자리. 요약은 지휘 상태 폴더 `files/relay/E4/e4-research-1.md` 에 두었다.
- 2026-11-26 · 흐름의 차이 — spec 승인 뒤 같은 턴에 계획 담당자를 보내는 기본과 달리, PR 마다 판정 표 담당자 둘을 먼저 보내고 표를 사용자에게 승인받은 뒤 계획 담당자를 보낸다(§2 — 묶음 승인이 계획 앞에 있어야 계획이 표를 받는다).
- 2026-11-26 · 설계 리뷰 — 세 라운드를 돌고 재리뷰 상한에서 닫았다(추가 라운드는 열지 않았다 — B1). 사용자가 정할 지적은 라운드마다 1 · 0 · 0개였다(라운드 1 은 D1.1). codex 리뷰는 세 라운드 모두 사용 한도로 돌지 못해 다른 모델의 시각이 빠졌다. 탐지 · 재비판에는 문서 · 프로필 · 지적 목록을 경로로 넘겼다(글이 길어서). 3라운드 뒤에 고친 글(B1 의 반영)은 리뷰가 다시 보지 않았다. 아래 「Deferred to plan」 표의 참고 행 여덟은 리뷰가 끝맺으며 박아 둔 것이고 모두 이 문서에서 이미 고쳤다(D1.1 · 2라운드 고침 · B1) — 계획이 따로 다룰 것은 없다.
- 2026-11-26 · 다른 세션 알림 — 앞단 로드맵 지휘 세션이 F5 계획 4(PR #339) 머지 · 새 락의 문장 전체 단언 셋 · 이유 문장 열넷 · F7 둘째 계획의 겹침을 알렸다(답 필요 없음). 설계 대화에 섞지 않고 기록 폴더에 적은 뒤 §4 · §8 에 반영했다.

### Deferred to plan

| # | 항목 |
|---|---|
| 45aa453b#r1.1 | 참고(feasibility) #constraints — 제약 절은 docs/removed-tests.md 와 docs/testing.md 를 이 에픽의 경로 예약이라고 적었지만, 로드맵의 이 에픽 블록에는 두 문서가 없다. — 고치면: 브랜치 여섯을 적는 로드맵 재분해에 두 문서의 경로 예약 추가를 함께 올리고, 「인터뷰와 달라진 것」에 그 사실을 적는다. 승인 전까지 제약 절에는 「예약 요청 중」이라고 쓴다. |
| fccf272b#r1.1 | 참고(ambiguity) #acceptance-criteria — AC2 는 행마다 읽은 담당자와 다시 읽은 담당자가 다르다고 요구한다. 그런데 AC1 이 정한 표의 칸에는 담당자 칸이 없어서, 무엇을 보고 통과로 판정할지가 없다. |
| e365974e#r2.1 | 참고(ambiguity) #handoff-context — 인계 절에 실린 사용자 결정 문장이 두 가지로 읽힌다. 하나는 「이름이 불리는 테스트는 지우지 않고, 규칙 문서 고치기는 범위에서 뺀다」이다. 다른 하나는 「지우지 않은 채 규칙 문서를 고치는 일을 뺀다」이다. |
| 11401de2#r3.1 | 참고(ambiguity) #2-pr-하나의-걸음 — 구현 중 찾은 새 후보를 다음 표로 넘긴다는 걸음이, 정리 PR 의 대상을 여섯 갈래로만 한정한 절과 수용 기준과 부딪친다. 대상 밖의 둠 단위가 새 후보로 다음 표에 오를 수 있다. |
| 421307d7#r3.1 | 참고(ambiguity) #4-정리-pr-셋의-대상 — 글자에 묶인 84개의 판정을 「넷째 줄이 기본」이라고 적어, 위에서부터 묻고 처음 맞는 데서 멈춘다는 가르는 차례와 두 갈래로 읽힌다. |
| 0b618227#r3.1 | 참고(testing) #acceptance-criteria — 시간 쪽 수용 기준은 숫자를 적으라고만 하고 결과는 판정하지 않는다. 준비물 PR 이 시간을 줄였는지, 다시 잰 한 바퀴가 목표를 넘었을 때 사용자에게 물었는지가 통과 조건에 없다. — 고치면: AC3–AC5 에 「뒤 초가 앞 초보다 작다 — 작지 않으면 까닭을 PR 본문에 적고 승인받는다」를 더한다. AC17 에 「잰 값을 대조 구조의 바퀴 수만큼 곱해 E1 의 목표(PR 하나 1시간 30분)와 견준 값이 있고, 넘었으면 사용자에게 물은 줄이 있다」를 더한다. |
| a86f8ade#r3.1 | 참고(approaches_comparison) #있는-것-검토 — 있는 준비물 도우미 줄이 팀 레포 PR 의 실제 도우미를 빠뜨렸다. 대신 어느 준비물 PR 대상도 쓰지 않는 도우미를 싣고 있다. |
| 169bbe6f#r3.1 | 참고(ambiguity) #3-준비물-pr-셋 — 준비물 PR 은 같이 쓰는 준비물 도우미에 한 번 짓기를 얹는다. 그런데 대상 목록 밖에서 그 도우미를 쓰는 테스트를 어떻게 다룰지 정하지 않았다. 바뀐 도우미는 판정 표에 없는 테스트의 동작까지 바꾸는데, 표에 없는 테스트는 고치지 않는다는 규칙과 부딪친다. — 고치면: §3 에 한 줄을 더한다 — 같이 쓰는 도우미를 고치면 대상 밖에서 그 도우미를 쓰는 테스트를 판정 표의 「기대는 곳」 칸에 적고, 그 테스트들도 그 PR 에서 돌려 통과를 본다. 그 테스트들의 확인은 바꾸지 않는다. 도우미를 바꾸지 않고 옆에 「한 번 지어 복사」 진입점을 더하는 길이 있으면 그 길을 먼저 쓴다. |
- spec 승인 · 2026-11-26 · 「승인 — 계획 담당자에게 (권장)」
- 판정 표 승인 · 2026-11-27 · PR 1(팀 레포 준비물) 「승인 (권장)」 · PR 3(문서 리뷰 원장 도우미) 「승인 (권장)」 — 표는 지휘 상태 폴더 files/relay/E4/table-pr1-final.md · table-pr3-final.md(읽은 담당자 A · 다시 읽은 담당자 B — 서로 다른 하위 agent). 앞선 답: 중복 확인 묶음은 대표 넷으로 줄이고 사유 확인은 test_human_judge.py 로 옮긴다 · test_human_gate.sh 는 15 · 16 만 지운다 · 값 읽기 묶기(④)는 하지 않는다(PR 3 표의 답)
- 계획 검토 · 2026-11-27 · PR 1 계획(docs/superpowers/plans/2026-11-27-test-prune-team-repo.md · 3e1e4878) · PR 3 계획(docs/superpowers/plans/2026-11-27-test-prune-docreview.md · 9594b43d) 을 지휘자가 읽었다 — 설계에 없던 결정(PR 1 열둘: repo_copy 진입점 · 견본 T1–T3 · 도우미 확인 케이스 0 · 보고 캐시 체크섬 · static_check --batch · 변이를 git archive 사본에 · 시간 재기 · 지운 것 열세 줄 · 사유 조각 · 한 번 대조 · 둠 아홉 돌리기 · 과제 순서 / PR 3 넷: 키에 내용 체크섬 · 시작 표식 옮기기 · 켜는 길 · 위험 케이스 셋)은 모두 승인 표 안의 구현 선택이라 사용자에게 묻지 않았다. 실행 방식은 두 계획이 권한 subagent-driven
- 계획 확인(E2 가 넘긴 둘) · 2026-11-27 · ① 두 계획이 실은 테스트는 승인 표의 행과 설계 「테스트할 자리」(준비물 도우미 · 옮긴 확인)에 든다 ② 망가뜨려 보기 걸음이 갈래를 따랐다 — 보안 확인을 옮기거나 줄이는 과제마다 변이 넷과 양성 대조 · 새 도우미 확인은 실패를 먼저 본다
- 구현 중 판정 · 2026-11-27 · PR 1 Task 7: 지우기 전 견주기에서 human_lines.py:486 변이를 옛 e2e P1 만 잡았다(사유 글이 「지나지 못했다 · 근거 없음」 → 「줄이 없다」, 막는 것은 그대로) — 사용자 앞선 답 「사유 확인은 test_human_judge.py 로 옮긴다」 를 따라 judge Gates 로 옮긴 뒤 P1 을 지우는 2안을 지휘자가 정했다(사용자 답 아님) · PR 3: 구현 agent 가 과제 2–4 를 fable 로 돌려 과제 4 리뷰부터 opus 로 정정(커밋 꼬리 Fable 은 사실이라 그대로)
- 순서 재결정 · 2026-11-28 · 사용자 「PR 5 판정 표를 지금 시작 (권장)」 — 설계 §1 순서 1 · 3 → 2 → 4 → 5 · 6 에서 PR 5(quality-gates 정리)를 앞당겨 PR 1 · 3 의 머지 전 확인과 나란히 판정 표를 만든다. 근거: qg 폴더에는 준비물 PR 이 없어 §1 의 「그 폴더의 준비물 PR 이 머지된 뒤」 조건이 없다 · PR 2 는 PR 1 과 #347 머지를 기다린다 · #347 이 고치는 qg 테스트 행은 머지 뒤 다시 읽는다
- 스위트 한 번 · 2026-11-28 · 사용자 「그래」 — PR 마다 전체 스위트가 두 번(구현 담당자의 마지막 과제 · 지휘자의 머지 전 대조) 돌아 PR 당 약 70분과 잠금 대기를 더 썼다. PR 2 · 4 · 5 · 6 부터 구현 · 리뷰 담당자는 고친 파일과 그 파일을 읽는 락만 돌리고 시간은 대상 파일만 잠금 아래에서 잰다 — 전체 스위트는 머지 전 대조 한 번. 대조 뒤 main 이 다른 파일만 고쳐 움직이면 겹칠 만한 테스트만 다시 돌린다(#342 · #349 선례). 계획 입력 줄(relay/E4/plan-input.md)에 덧붙였다
- 판정 표 승인 · 2026-11-29 · PR 4a(spec-distill 정리 — 시간 · 구조 · 받은 것 23행) 「승인 (권장)」 — 표는 지휘 상태 폴더 files/relay/E4/table-pr4a-final.md(다시 읽은 담당자 B 의 「PR 4a」 절 · 원문 table-pr4-a.md · table-pr4-b.md, 서로 다른 하위 agent). PR 4 는 셋으로 나눔(4a · 4b-1 지우기 · 합치기 · 4b-2 넷째 줄 — 4b 가 56행이라 한 번에 읽기에 커서, 지휘자 결정). 함께 정함: 4a-4 team_write 「둠 (권장)」 · 4a-8 dispatch_profile_inline 「B안: bash both + zsh only·none (권장)」 · 20초 미만 셋(conducting_loop · conducting_reference · interview_raw_source_entry) 「글자만 넷째 줄로 (권장)」 — 구조는 미룸 그대로, 글자 핀은 4b-2. #337 이유 문장 열넷 목록은 앞단 지휘 세션이 닫혀 PR #335 본문에서 옮김(files/relay/E4/pr4-337-list.md)

## 판정

### docs/superpowers/plans/2026-11-27-test-prune-docreview.md

- Ruling: suite/timing lock uses dispatcher's command with --wait 7200 — dispatcher instruction overrides plan GC --wait 3600 — cost if wrong: longer wait only.
- Ruling: Task 1 has no diff; no task review — verification-only task; its output is baseline files checked later by T2–T4 comparisons — cost if wrong: a bad baseline surfaces as mismatches in T3/T4.
- Ruling: models — fable(most capable) for T2,T3,T4,T5 impl+review and final review (template contract / matrix / security range per dispatcher); opus T8 impl, fable T8 review (matrix file comments); sonnet T1,T7 impl, opus T7 review; opus T6 impl+review, T9 impl; sonnet T10.
- Ruling: c9b81f16 trailer says Co-Authored-By Claude Fable 5.2 not the dispatcher's Opus 5.5 — left as is (no history rewrite allowed by dispatcher; truthful attribution) — later implementers told to use Opus 5.5 verbatim; reported to conductor — cost if wrong: one commit trailer differs.
- Ruling: accept I1 — add "notice 0 lines" assertion on second r1 stderr in case_r1_template_isolated and case_r1_template_round_start_after_call — spec AC5 requires ① files not rebuilding per case; plan's cases can't see silent fallback; adds assertions only, no table/AC/visible-behavior change (K6 extension, report to conductor) — cost if wrong: +2 assertions in state Total.
- Ruling: Fable-model implementers keep their own truthful Co-Authored-By (Fable 5.2) — they refuse agent override of their session attribution; Opus 5.5 line applies to commits by Opus-run agents — report to conductor which commits carry which trailer — cost if wrong: trailer mismatch on some commits, fixable only by history rewrite (forbidden).
- Ruling: models from Task 4 review onward — opus for implement/fix/task review/final review; sonnet allowed for light tasks (record/measure: 1,7,10); no fable — user standing rule relayed by coordinator — T2/T3 not re-reviewed; final opus review covers them. Future commits carry the actual model's trailer.
- Ruling: accept +2 (shape assertion + exact compare) — brief Step 2 explicitly keeps the Step 1 shape assertion; spec authority unaffected — cost if wrong: one extra assertion.
- Ruling: Task 8 dispatched in parallel with Task 7 review — disjoint files (T7 cases.sh only; T8 nine test files), pathspec commits, norm compare per file at own B8 — cost if wrong: interleaved commit range for reviews (package T8 by its own commits).
- Ruling: fix plan text pathspec 'plugins/*/tests' → 'plugins/*/tests/*' in the final fix wave — git pathspec dir-glob matches nothing (known trap); plan file is in the allowed changed-file list; docs only, no version bump — cost if wrong: one extra docs line diff.
- Ruling: single fix wave = (1) mutations.sh:341-343 ㉒ comment correction (2) plan :298 ×2 · :342 pathspec → 'plugins/*/tests/*' (3) mutations.sh:50-51 one-sentence comment on the second-r1 blind spot, worded as an accurate limitation/guidance (not claiming behavior run_case lacks) (4) cases.sh:1432 · :1952 wording — comments/docs only, no table/AC/behavior change — cost if wrong: comment churn.
- Ruling: 미룸 rows R1–R4 (key lacks engine content/env + $$ temp name; no standing "copy == fresh" lock (log_line/K2/K3); case_AC38 leaves dmc; shared lock does not prevent timing overlap) go to the conductor to add to the design doc ## 미룸 — design doc edits belong to the conductor per plan — cost if wrong: rows land one step later.
- Ruling: keep this plan's SDD workspace (not rm -rf) — conductor and final report reference task reports/reviews there and backed it up; git-ignored — cost if wrong: stale git-ignored folder until conductor deletes it.

### docs/superpowers/plans/2026-11-27-test-prune-team-repo.md

- Ruling: 잠금 명령은 계획의 `--wait 3600 --owner <이름>` 대신 지휘자가 준 `--owner e4-impl-team-repo --wait 7200` — 지휘자 지시가 뒤이고 구체적 — 틀리면 대기 시간만 다르다.
- Ruling: Task 9 Step 11(PR 번호 채움)은 이 실행에서 하지 않는다 — PR 은 지휘자가 연다 — `PR #<번호>` 자리표시가 남고 AC8 번호 부분은 「미룸 — PR 연 뒤」.
- Ruling: Task 9 Step 5(시간) · Step 6(전체 스위트)는 지휘(이 세션)가 잠금 아래 직접 돈다; Step 1–4 는 하위 agent — 계획이 "이 흐름의 주인이 돈다" — 비용 차이뿐.
- Ruling: 통과 수 기대치(+8 등)는 구현의 실제 셈을 따르고 실패 0 · 단언 집합으로 판정 — 계획의 셈은 어림 — 틀리면 리뷰가 잡는다.
- Ruling: 모델 — T1 sonnet · T2 opus · T3 fable · T4 sonnet · T5 opus · T6 · T7 · T8 fable(보안 옮김 · 줄임 — 지휘자: 가장 뛰어난 모델) · T9 Step1–4 sonnet · 마지막 리뷰 fable. 리뷰어: T2 · T5 opus, T4 sonnet, T3 · T6 · T7 · T8 fable — 틀리면 비용 · 품질 차.
- Ruling: Task 1 은 diff 가 없어 과제 리뷰를 건너뛴다 — 리뷰할 코드 없음 — 틀려도 Task 9 시간 대조에서 드러난다.
- Ruling: Task 2 걱정 1(Step 5 기대 — set-url 지움에서 「한 사본의 push 가…」 는 ✓ 이고 다른 세 단언이 ✗) 은 계획 기대 문장이 낡은 것으로 받는다 — 단언은 다른 변이에서 이빨을 보였다 — 틀리면 리뷰가 잡는다.
- Ruling: Task 2 걱정 2(첫 repo_copy team|new 를 $( ) 하위 셸에서 부르면 RD · TM · RM 이 부모에 없음) → Task 4 · 5 dispatch 에 「첫 부름은 하위 셸 밖에서」 를 싣는다.
- Ruling: 모델 정정 — 지휘자 정정(이 로드맵 사용자 상시 규칙: 구현 · 고침 · 리뷰 하위 agent 는 Opus)에 따라 fable 로 적은 자리(T3 · T6 · T7 · T8 구현 · 리뷰 · 마지막 리뷰)를 모두 opus 로 바꾼다. T1 · T4 · T9 Step1–4 sonnet 그대로 — 틀리면 비용 · 품질 차.
- Ruling: Important 1(plan-mandated) 은 고친다 — 계획 Review Focus 2 와 설계 「테스트할 자리」 가 그 가드가 무는 것을 요구한다; 계획이 쓴 단언 글은 두고 까닭 문구 · 덮어쓰지 않음 · c0c 안 생김 단언을 더한다 — 틀리면 단언 몇 개가 늘 뿐.
- Ruling: Minor 1(ls-remote origin) · Minor 4(set-url 실패 까닭 한 줄) · Minor 5(TEAM_TPL 빈 값 가드 — rm -rf "/team" 위험)도 같은 라운드에 넣는다 — 값싸고 5 는 안전 — 틀리면 diff 가 조금 커진다.
- Ruling: Task 4 를 Task 3 리뷰와 겹쳐 띄운다 — 리뷰어는 읽기만 하고 Task 4 파일(leader_seat_e2e · human_record · walk_next)은 Task 3 과 겹치지 않는다 — 틀리면 Task 3 고침 커밋이 Task 4 커밋 사이에 끼어 review-package 범위를 커밋별로 잡아야 한다.
- Ruling: fc6da945 의 꼬리가 `Co-Authored-By: Claude Sonnet 5.5` 다(지휘자 지시는 Opus 5.5, 계획은 「그 agent 의 모델 이름으로」). 고치지 않는다 — 계획 글과 맞고 실제 쓴 모델이라 정확하며, 고치려면 커밋을 다시 써야 한다(HEAD 재작성 금지) — 틀리면 꼬리 한 줄의 표기 차.
- Ruling: Important 1 은 고친다 — 계획의 조각 글은 그대로 두고, 갈래를 가르는 조각(리뷰가 실측한 "수락의 출처('fixture_other')" · "entrypoint: 'fixture_other'" 또는 같은 뜻)을 더한다. 승인 표의 「고치면 잃는 확인: 없음」 을 지키는 강화이고 AC · 보이는 동작 · 판정을 바꾸지 않으므로 사람에게 묻지 않는다 — 틀리면 조각 둘이 더 있을 뿐.
- Ruling: Task 7 2안 — 사용자의 앞선 답(사유 확인은 judge 로 옮긴다)을 따른 지휘자 판정, 사용자 답 아님. judge Gates.test_missing 에 손 계획 검토 줄 「지나지 못했다」 · 「근거 없음」 단언(:486 변이에서 실패를 먼저 봄) → 패치대로 P1 포함 지움 → 기록 열두 줄(P1 「지금 지키는 것」 = test_human_judge.py(Gates)) → 변이 여섯 새 쪽 재확인 → opus 리뷰.
- Ruling: diff 의 docs 둘(계획 · 설계문서)은 이 실행 전 브랜치에 있던 커밋(3e83f142 · 3e1e4878)이라 Global Constraints 위반이 아니다 — 틀리면 PR 범위 설명 한 줄.
- Ruling: plugin-audit 실패는 이 브랜치의 새 실패가 아니다 — PR 이 plugin-audit · tools 를 건드리지 않고, 같은 HEAD 에서 그 테스트 · 모듈(11)을 따로 돌리면 OK(부하 아래 흔들림) — 틀리면 AC13 근거가 약하고 지휘자의 스위트 대조가 드러낸다.
- Ruling: 마지막 리뷰의 고침 한 번에 Minor 1(확인 0 의 claude/ 공허 피연산자) · Minor 2(「블록이 없으면 빈 출력」 rc 함께) · Minor 3(.ok 에 RD · TM · RM 실어 하위 셸 첫 부름에도 서게)을 넣고, Step 8 미룸 줄도 같은 agent 가 쓴다 — 값싸고 리뷰가 권함, Minor 3 은 다음 PR 이 이 도우미를 쓸 때의 함정(Law 3) — 틀리면 diff 가 조금 커진다.
- Ruling: Minor 3 의 「finish 뒤 exit 1 덧붙이기」(leader_seat_e2e · team_status 의 옛 꼴)는 하지 않는다 — 고치기 전과 같은 꼴이고 실패는 드러난다 — 틀리면 실패 뒤 단언 몇 개가 더 돈다.
- Ruling: Minor 4(P1 옮김 변이 하나)는 더 하지 않는다 — 앞 Ruling 대로. Minor 5(plugin-audit 실패의 origin/main 대조)는 지휘자의 머지 전 스위트 대조에 맡긴다 — 이 PR 이 닿지 않는 경로. Minor 6①(기록 줄 ` · `)은 미룸 표로, ②(e2e 기록 열한 줄의 「지금 지키는 것」 에 e2e 대표 넷이 빠짐)는 승인 표의 글이라 바꾸지 않고 미룸 표 + 지휘자 판단으로 넘긴다.
- Ruling: 마지막 고침(13b7ffb6..51d0dc03) 뒤에 시간 · 전체 스위트를 다시 돌리지 않는다 — 고침이 작고(단언 몇 · 도우미 몇 줄) 닿는 파일 일곱을 하나씩 돌려 실패 0, 지휘자의 머지 전 스위트 대조가 남아 있다 — 틀리면 대조가 드러낸다.
- Ruling: check_bundle_coverage 경고는 고치지 않는다 — 계획 Step 9 가 「출력을 그대로 지휘자에게 보인다」 이고, 받는 곳을 에픽 번호로 바꿀지는 로드맵 주인(지휘자)의 판단 — 틀리면 미룸 줄 받는 곳 표기 고침 한 커밋.
- Ruling: 계획의 「워크스페이스 삭제」 는 하지 않는다 — 지휘자가 남긴 파일 목록을 받고 백업한다 — 틀리면 git-ignored 폴더가 남을 뿐.
- Ruling: Task 7 ⚠️(옮긴 P1 확인은 :486 변이 하나로만 실패를 보임)는 받아들인다 — 변이 일곱 전부를 새 judge(그 단언 포함)와 새 e2e 위에 돌려 옛만 잡는 것 0 을 보였고, AC7 은 보안 확인 묶음 단위로 변이 넷 + 양성 대조를 요구한다 — 틀리면 마지막 리뷰가 AC7 을 「빠짐」 으로 낼 것.
- 판정 줄 전부는 원장 사본(progress.md)의 `Ruling:` 줄에 있다.

## 구현 대조 — docs/superpowers/plans/2026-11-27-test-prune-docreview.md

- 구현 대조: 경고 10개 — 보고에 없는 AC 0개 · 미룸 표에 없는 미룸/빠짐 0개 · 받는 곳 없는 미룸 10개 · 받는 곳 검사 불가 0개 · 빠짐 0개 (--acs 로 고른 것 · 뺀 AC 7개) (이 PR 몫 AC 열로 쟀다(--acs) · 경고는 설계문서 미룸 표의 받는 곳이 「없음 — …」 · 「E4 PR 6」 · 「E4 §9」 꼴이라 규칙(에픽 · PR #숫자)에 안 맞는 줄들 · 지휘자가 사용자에게 보였다)
- 보고: AC 10개(이 PR 몫 AC1 · AC2 · AC5 · AC7 · AC9–AC14) 중 구현됨 10 · 미룸 0 · 빠짐 0 — AC8 은 사라진 확인이 없어 줄이 없다 · AC3 · AC4 · AC6 · AC15–AC17 은 다른 PR 몫

## 구현 대조 — docs/superpowers/plans/2026-11-27-test-prune-team-repo.md

- 구현 대조: 경고 12개 — 보고에 없는 AC 0개 · 미룸 표에 없는 미룸/빠짐 1개 · 받는 곳 없는 미룸 11개 · 받는 곳 검사 불가 0개 · 빠짐 0개 (--acs 로 고른 것 · 뺀 AC 6개) (미룸 표에 없는 하나는 AC8 — AC 보고가 PR 번호를 채우기 전의 「미룸」 이고, 4c41decb 가 번호를 채웠고 e4c4a577 이 미룸 행을 지웠다 · 받는 곳 없는 미룸 열하나는 미룸 표의 받는 곳이 「없음 — …」 · 「지휘자」 꼴이라 규칙(에픽 · PR #숫자)에 안 맞는다)
- 보고: AC 17개 중 구현됨 11(AC1 · AC2 · AC3 · AC7 · AC8 · AC9–AC14) · 미룸 6(AC4 · AC5 · AC6 · AC15 · AC16 · AC17 — 다른 PR) · 빠짐 0
