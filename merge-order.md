조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #561 | t116 | 기다림 | 준비됨 c9c2289c6 | 앞선 결과(ed7d57fd3)는 버린다 — #565 가 먼저 들어가며 레포 전체를 훑는 테스트를 바꾼다. 다음 묶음에서 다시 돌린다. 머지 앞 리뷰(qg)가 끝 c9c2289c6 에서 막는 지적 0 · 새 실패 0 으로 끝났다. #548 보다 먼저다 — 설계 리뷰 프로필 쪽 충돌은 뒤에 들어가는 #548 이 푼다. feature/consumer-principles-pr2. 바탕 45494c58e 위에 #561(a050da885) → #563(ed7d57fd3)으로 쌓아 함께 시험한다 |
| #563 | t66 | 받음: 전체 테스트 통과 | 준비됨 f5a05ee3c | 앞선 결과(ed7d57fd3)는 버린다 — #565 가 먼저 들어가며 레포 전체를 훑는 테스트를 바꾼다. 다음 묶음에서 다시 돌린다. docs/roadmap-a2ui-card, 끝 f5a05ee3c. 로드맵 문서 셋만 고치고 열린 PR 넷과 겹치는 파일이 없다. 혼자 돌리지 않아도 된다 — 다음 묶음 시험에 함께 넣어도 된다 |
| #548 | t4d | 받음: 새 실패 없음 · 고칠 리뷰 지적 없음 · 충돌은 양쪽을 살려 해결 | 안 돌림 | 묶음 3. feature/docreview-text-strip, 끝 b2b3f295b(고치는 중이라 바뀐다). 머지 앞 리뷰(qg)가 끝났다: 막는 지적 1(계획 문서의 기록 누락), 제안 45. 이 PR 이 만든 문제를 모두 고치고 고친 부분을 다시 리뷰한다. qg 의 비교 테스트는 도중에 멈췄고 묶음의 전체 테스트로 대신한다(사용자가 정함) — 그 전체 테스트가 통과하기 전에는 머지하지 않는다. 묶음 2 가 머지된 main 위에서 충돌을 다시 풀고 golden 파일도 이 PR 이 다시 뽑는다. 앞서 푼 모습은 6665fefc4 |
| #566 | t11q | 조건이 맞으면 머지(사용자) | 안 돌림 | feature/stale-conducting, 정비 E7 첫 PR. spec-distill 의 설치본이 바뀐다(minor 권함). 끝 f73dcd758(main 45494c58e 포함). 머지 앞 리뷰(qg)와 통합 리뷰를 돌리는 중이다. 겹치는 파일: #548(CHANGELOG · README · conductor-dispatch.md · team-files.md) · #561(CHANGELOG · README · conductor-dispatch.md) · #562(CHANGELOG). t4c 의 feature/team-layout-default 가 이 PR 의 머지를 기다린다 |
| #567 | t11q | 조건이 맞으면 머지(사용자) | 안 돌림 | feature/stale-quality-gates, 정비 E4 첫 PR. quality-gates(minor)와 spec-distill(patch)의 설치본이 바뀐다. 끝 0ce8dc710(main ca0f1c943 포함). 통합 리뷰는 막는 지적 0 으로 끝났고 머지 앞 리뷰(qg)는 #566 의 비교 테스트 뒤에 돌린다. 겹치는 파일: #564(quality-gates README · CHANGELOG · quality-pipeline SKILL) · #562(quality-pipeline SKILL · CHANGELOG) · #548 · #561 · #566(CHANGELOG). #562 · #564 가 먼저 들어가면 합친 뒤 다시 확인한다 |
