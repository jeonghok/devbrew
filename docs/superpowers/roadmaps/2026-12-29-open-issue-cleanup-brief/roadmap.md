---
type: roadmap
source_brief: docs/superpowers/intent/2026-12-29-open-issue-cleanup-brief-context.md
---

# 열린 이슈 정리 — 로드맵

승인된 분해안의 에픽 지도다. 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. 상태 칸은 없다 — 단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다.

## 에픽

### E1 — 직접 돌려서 확인할 것
- 의도: 돌려 봐야 끝낼 수 있는 이슈를 재고, 재현되지 않으면 잰 조건과 결과를 적어 닫는다
- 범위: 한다: #479 의 재 볼 것 둘(PR #605 가 머지되면 바뀐 절차를 기준으로 잰다) · #492 의 재 보는 일 둘 · #591 · #265 의 10 · 11번 · #511(이 로드맵의 첫 설계 대화에서 본다) · 무엇을 몇 번 돌릴지 먼저 정하고 재기 / 안 한다: #492 의 글 세 칸(정비 로드맵 E7 이 고친다) · 재현된 문제를 여기서 고치기
- 의존: 없음
- 브랜치: feature/issue-measurements
- 묶음: E1.md
- 경로 예약: docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E1-measurements.md
- 크기: 작음
- 병렬: 모두와 함께 갈 수 있다
- 순서 이유: 기다리는 것이 없다
- 근거: RC30 · RC33 · #479 · #492 · #511 · #591 의 본문
- 흐름: 조사 — 돌릴 것과 횟수를 정하고 재서 결과를 적는다
- 산출물: docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/E1-measurements.md

### E2 — 문서 리뷰의 허가 절차 걷기
- 의도: 문서 리뷰가 이미 정한 것을 되묻지 않게 하고 사용자 원문은 계속 지킨다
- 범위: 한다: #582 · #559 의 문서 리뷰 절차 다섯과 「없는 결정 id」 와 다른 세션의 답을 내는 wait · #542 가운데 같은 절의 지적이 하나만 보이는 것 · 채택한 결정이 승인을 막은 채 남지 않게 하기 · 고치기로 한 보호 절을 다시 묻지 않게 승격과 범위 검사 두 자리를 함께 고치기 / 안 한다: 막힘 — PR #601 머지가 나올 때까지 시작하지 않는다(설계는 먼저 할 수 있다. reviewing-brief 의 글은 feature/front-stage-compaction 머지도 기다린다) · 사용자 원문 보호와 보호 절을 처음 한 번 묻는 것 걷기 · 반영을 확인해 알리는 일을 다시 만들기
- 의존: 없음
- 브랜치: feature/docreview-permit-removal
- 묶음: E2.md
- 경로 예약: shared/docreview/, shared/tests/fixtures/docreview/, plugins/spec-distill/skills/spec-review/, plugins/spec-distill/skills/reviewing-brief/, plugins/spec-distill/references/docreview-profiles/
- 크기: 큼
- 병렬: E3 과 함께 갈 수 있다
- 순서 이유: 다른 두 로드맵이 이 머지를 기다린다
- 근거: RC12 · RC40 · RC50 · RC51 · docreview_state.py 의 GATE_ROWS

### E3 — 리뷰 스크립트의 결함
- 의도: 문서 비평과 codex 리뷰, 테스트 도구가 일부를 읽지 못해도 나머지를 잃거나 틀리게 알리지 않는다
- 범위: 한다: #590 · #559 의 codex 실행과 복사본 항목과 호출 수집기 가운데 첫 PR 뒤에 남은 것 · #594 의 작은 것 11 · 16번과 둘째 댓글 5 · 7번 · #488 의 7 · 11 · 25 · 30번 · #513 의 test_workspace 항목 · resolve-baseline 의 repo-unreadable / 안 한다: 막힘 — PR #601 머지가 나올 때까지 시작하지 않는다 · 문서 리뷰 엔진(E2) · quality-pipeline 의 글(E4) · #604
- 의존: 없음
- 브랜치: feature/review-script-fixes
- 묶음: E3.md
- 경로 예약: 없음
- 크기: 보통
- 병렬: E2 와 함께 갈 수 있다
- 순서 이유: PR #601 이 같은 테스트 파일을 고친다
- 근거: RC44 · RC45 · #590 본문

### E4 — 품질 리뷰의 질문 · 게시 · 판정
- 의도: 품질 리뷰가 뜻을 알기 어려운 질문을 하지 않고, 다른 지적을 합치거나 리뷰받지 않은 커밋을 지나치지 않는다
- 범위: 한다: #361(되올림 질문과 처리 절차 없애고 제안 목록에 보이기 · 게시를 skill 로) · #377 의 남은 항목 · #544 · #277 · #559 의 quality-pipeline 과 artifact-critique 항목 · 옛 기록을 읽는 기능과 제안 고르기를 어디까지 남길지 설계에서 정하기 / 안 한다: 막힘 — feature/quality-pipeline-compaction 과 feature/qg-review-split 머지가 나올 때까지 시작하지 않는다 · 범위 모드(E8) · 판정 기준과 게시 통제를 느슨하게 하기
- 의존: 없음
- 브랜치: feature/qg-questions-and-publish
- 묶음: E4.md
- 경로 예약: 없음
- 크기: 큼
- 병렬: E5 · E6 · E7 과 함께 갈 수 있다. qg_review_state.py 와 qg-review.md 는 E5 와 시작 전에 맞춘다
- 순서 이유: 같은 글을 skill 크기 로드맵이 줄이고 나누는 중이다
- 근거: RC28 · RC46 · RC47 · qg_review_state.py 의 PICK_KINDS

### E5 — 지휘 도구의 결함과 하신 말 잇기 줄이기
- 의도: 지휘 스크립트와 글이 확인하지 않은 것을 단정하지 않고, 하신 말 잇기는 필요한 부분만 남는다
- 범위: 한다: #558 · #594 의 나머지 · #510 의 1 · 2번 · #488 의 5 · 6 · 37 · 38번 · #266 의 12번 · #265 의 16번 · #542(두 부분 걷기와 남는 항목. 재현되지 않으면 잰 것을 적고 끝낸다) · E1 이 재현한 지휘 도구 문제 / 안 한다: 막힘 — PR #584 와 정비 로드맵 E7 묶음 머지가 나올 때까지 시작하지 않는다 · #510 의 3 · 4번(정비 로드맵 E9 가 고친다) · 새로 찾은 지휘 도구 결함 · 말을 잇는 기능 걷기
- 의존: 없음
- 브랜치: feature/conducting-tool-fixes, feature/user-words-trim
- 묶음: E5.md
- 경로 예약: 없음
- 크기: 큼
- 병렬: E4 · E6 · E7 과 함께 갈 수 있다
- 순서 이유: 두 머지가 같은 스크립트와 글을 고친다
- 근거: RC32 · #542 와 #558 본문

### E6 — 사용자 원문 싣기와 앞단의 남은 결함
- 의도: 사용자가 한 말을 글자 그대로 실을 수 있고, 의도 맞추기와 컨텍스트 쌓기가 틀린 사유나 다른 작업 폴더로 이어지지 않는다
- 범위: 한다: #442(첫 PR. 위조를 막는 규칙은 지키면서 펜스 안의 제목과 앵커 꼴 줄을 받는다) · 둘째 PR 로 #480 · #487 · #488 의 나머지 · #513 의 나머지 · #265 의 20번 / 안 한다: 막힘 — 둘째 PR 은 feature/front-stage-compaction 과 feature/intent-roadmap-compaction 머지, 덜어내기 작업의 intent-sync · context-build 고치기가 나올 때까지 시작하지 않는다 · #487 의 옛 이름 읽기 걷기
- 의존: 없음
- 브랜치: feature/verbatim-in-brief, feature/front-stage-fixes
- 묶음: E6.md
- 경로 예약: shared/settings/section6.py, shared/settings/brief_body.py
- 크기: 큼
- 병렬: 첫 PR 은 모두와 함께 갈 수 있다
- 순서 이유: 첫 PR 은 기다리는 것이 없다
- 근거: RC31 · section6.py 의 ambiguities · brief_body.py 의 ANCHOR_LINE_RE

### E7 — Lookout 의 원격 레포와 태스크 진행
- 의도: Lookout 이 다른 머신의 같은 레포를 한 레포로 보이고 태스크마다 진행을 보인다
- 범위: 한다: #451 · #456(태스크 진행을 셀 기록이 있는지부터 확인하고 없으면 근거를 설계에서 정한다) · #541 · 맥북에어를 켜고 실제 원격에서 확인하기(차례가 되면 켜 달라고 말한다) / 안 한다: 구현은 대시보드 로드맵 E1 머지 뒤에 시작한다(설계는 먼저 할 수 있다) · #541 의 1번은 PR #584 머지 뒤에 고친다 · 모델과 추론 강도 표시(대시보드 E5)
- 의존: 없음
- 브랜치: feature/lookout-remote-and-tasks
- 묶음: E7.md
- 경로 예약: plugins/spec-distill/herdr/lookout/, plugins/spec-distill/scripts/lookout_collect.py, plugins/spec-distill/scripts/lookout_epics.py, plugins/spec-distill/scripts/lookout_sessions.py, plugins/spec-distill/scripts/lookout_github.py, plugins/spec-distill/scripts/roadmap_status.py
- 크기: 보통
- 병렬: 모두와 함께 갈 수 있다
- 순서 이유: 대시보드 E5 앞에 끝내기로 했다
- 근거: RC48 · RC49 · lookout_epics.py 의 태스크 목록

### E8 — 품질 리뷰의 범위 모드
- 의도: 로드맵 전체 같은 큰 범위도 손으로 옮기지 않고 리뷰할 수 있다
- 범위: 한다: #267 의 남은 항목(규모 알리기와 나누기 · 동시에 띄우는 수 · 원문 저장 · 재비판 나누기 · 판정 요약 · 고침으로 잇기). 고치기 직전에 남은 것을 다시 확인한다 / 안 한다: 막힘 — E4 머지가 나올 때까지 시작하지 않는다 · #267 의 12번(그대로 두기로 정했다)
- 의존: E4
- 브랜치: feature/qg-range-mode
- 묶음: E8.md
- 경로 예약: 없음
- 크기: 큼
- 병렬: E5 · E6 · E7 과 함께 갈 수 있다
- 순서 이유: E4 와 같은 글을 고친다
- 근거: #267 본문

## 지휘 절차

이 로드맵은 리더가 이끈다 — `/spec-distill:epic-conductor docs/superpowers/roadmaps/2026-12-29-open-issue-cleanup-brief/roadmap.md`. 다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇는다. 리더 없이 진행하려면 리더를 부르지 않은 채 spec-distill 의 `references/conducting-manual.md` 「손으로 따르는 절차」 를 따른다.

- 사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 리더 세션이 한 번에 한 에픽씩 배경과 함께 묻는다.
- 머지는 사용자가 승인한다. 실행 방식과 승인을 받는 법은 리더의 지휘 절차를 따른다.

## 결정 기록

줄 형식은 `- <블록> · <결정|머지> · <YYYY-MM-DD> · 「원문」` 이다. 컨텍스트 쌓기 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용하되, token · key · credential 로 보이는 값은 `<REDACTED>` 나 `<REDACTED:라벨>` 로 가리고, 전체 경로는 레포 루트 기준이나 `~/` 로 시작하게 바꾼다. 「머지」 줄은 PR 없이 로컬에서 머지한 에픽에만 적는다 — PR 로 머지한 에픽은 리더가 채운 PR 상태로 머지됨이 된다(squash · rebase 포함).

## 재분해 이력

### 2026-12-29 · 처음 로드맵
- 원문:
  - 「승인 (Recommended)」

## 위험 번호표

번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다. 박은 번호는 그 위험의 정체다 — 지운 위험의 번호는 다시 쓰지 않는다. 번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다.

- K1 — 위험 — 숨은 가정: 이슈의 분류가 에픽을 나눌 만큼 정확하다고 본다. 같은 기록에서 「이미 해결됨 8개」 가 하나로 뒤집혔고, 정비 로드맵의 표본 60건도 9건이 일부만 맞고 1건이 틀렸다. 고치기 직전에 항목을 다시 확인한다 — 근거는 audit §5 의 확인 줄 [RC38 → OQ6]
- K2 — 위험 — 숨은 가정: 허가 절차를 걷는 경계가 분명하다고 본다. 같은 함수에 사용자 원문과 결정 기록 절을 지키는 보호가 함께 있다 — 근거는 audit §5 의 확인 줄 [RC40 → OQ6]
- K3 — 위험 — 숨은 가정: 에픽을 여럿으로 나누면 더 빨리 끝난다고 본다. 설계 대화는 한 번에 한 에픽씩이라 에픽 수만큼 사용자가 답할 일이 는다 — 근거는 audit §5 의 확인 줄 [RC42 → OQ6]
- K4 — 위험 — 실패 양식: 문서 리뷰 엔진을 고칠 로드맵 셋이 서로의 머지를 기다리며 멈추거나, 걷기 전 엔진을 전제로 한 설계가 헛것이 된다 — 근거는 audit §5 의 확인 줄 [RC37 → OQ6]
- K5 — 위험 — 실패 양식: 겹침 화면에 나오지 않는다고 안심하고 시작한다. 상대 로드맵의 예약 칸이 비어 있다 — 근거는 audit §5 의 확인 줄 [RC36 → OQ6]
- K6 — 위험 — 실패 양식: 항목 일부만 고친 PR 이 닫는 낱말로 이슈를 통째로 닫거나, 에픽은 모두 머지됐는데 이슈가 열려 있다 — 근거는 audit §5 의 확인 줄 [RC5 → OQ6]
- K7 — 위험 — 실패 양식: 로드맵이 긴 항목 목록이 되어 고칠 차례에는 낡아 있다 — 근거는 audit §5 의 확인 줄 [RC38 → OQ6]
- K8 — 위험 — 실패 양식: 지휘 방식을 써 보는 일이 섞여, 지휘 도구의 결함을 이 로드맵의 에픽으로 더하게 된다 — 근거는 audit §5 의 확인 줄 [RC39 → OQ6]
- K9 — 위험 — 실패 양식: 설계 대화가 필요한 이슈의 끝을 정하지 않아 로드맵이 닫히지 않는다 — 근거는 audit §5 의 확인 줄 [RC26 → OQ4]
