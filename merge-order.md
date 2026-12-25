조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #561 | t116 | 기다림 | 끝남 ed7d57fd3(316개, 실패 없음) | 머지 앞 리뷰(qg)가 끝 c9c2289c6 에서 막는 지적 0 · 새 실패 0 으로 끝났다. #548 보다 먼저다 — 설계 리뷰 프로필 쪽 충돌은 뒤에 들어가는 #548 이 푼다. feature/consumer-principles-pr2. 바탕 45494c58e 위에 #561(a050da885) → #563(ed7d57fd3)으로 쌓아 함께 시험한다 |
| #563 | t66 | 받음: 전체 테스트 통과 | 끝남 ed7d57fd3(316개, 실패 없음) | docs/roadmap-a2ui-card, 끝 f5a05ee3c. 로드맵 문서 셋만 고치고 열린 PR 넷과 겹치는 파일이 없다. 혼자 돌리지 않아도 된다 — 다음 묶음 시험에 함께 넣어도 된다 |
| #548 | t4d | 받음: 새 실패 없음 · 고칠 리뷰 지적 없음 · 충돌은 양쪽을 살려 해결 | 안 돌림 | 묶음 3. feature/docreview-text-strip, 끝 b2b3f295b(고치는 중이라 바뀐다). 머지 앞 리뷰(qg)가 끝났다: 막는 지적 1(계획 문서의 기록 누락), 제안 45. 이 PR 이 만든 문제를 모두 고치고 고친 부분을 다시 리뷰한다. qg 의 비교 테스트는 도중에 멈췄고 묶음의 전체 테스트로 대신한다(사용자가 정함) — 그 전체 테스트가 통과하기 전에는 머지하지 않는다. 묶음 2 가 머지된 main 위에서 충돌을 다시 풀고 golden 파일도 이 PR 이 다시 뽑는다. 앞서 푼 모습은 6665fefc4 |
| #565 | t11q | 받음: 전체 테스트에 새 실패 없음 · 막는 리뷰 지적 없음 | 도는 중 70abc981d | feature/stale-first-docs-tests, 정비 E2 둘째 PR. 끝 70abc981d(main 45494c58e 포함)은 더 바꾸지 않는다. 머지 앞 리뷰(qg)와 통합 리뷰가 막는 지적 0 으로 끝났다. 문서와 테스트 둘만 고치고 설치본은 그대로라 판을 올리지 않는다. 겹치는 열린 PR 은 #548 하나(docs/removed-tests.md 끝에 서로 줄을 더함)다. E3 과 E6 의 설계가 이 PR 을 기다린다 |
| #566 | t11q | 조건이 맞으면 머지(사용자) | 안 돌림 | feature/stale-conducting, 정비 E7 첫 PR. spec-distill 의 설치본이 바뀐다(minor 권함). 끝 f73dcd758(main 45494c58e 포함). 머지 앞 리뷰(qg)와 통합 리뷰를 돌리는 중이다. 겹치는 파일: #548(CHANGELOG · README · conductor-dispatch.md · team-files.md) · #561(CHANGELOG · README · conductor-dispatch.md) · #562(CHANGELOG). t4c 의 feature/team-layout-default 가 이 PR 의 머지를 기다린다 |
