조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #566 | t11q | 조건이 맞으면 머지(사용자) | 안 돌림 | feature/stale-conducting, 정비 E7 첫 PR. spec-distill 의 설치본이 바뀐다(minor 권함). 끝 9cf2e303f. 머지 앞 리뷰(qg)의 셋째 재리뷰가 도는 중이다 — 앞 재리뷰의 막는 지적 하나는 고쳐 올렸다. 머지된 #548 과 겹친 파일(CHANGELOG · README · conductor-dispatch.md · team-files.md)을 합친 뒤 다시 확인한다. main 과 CHANGELOG 충돌을 풀어야 한다. t4c 의 feature/team-layout-default 가 이 PR 의 머지를 기다린다 |
| #567 | t11q | 조건이 맞으면 머지(사용자) | 안 돌림 | feature/stale-quality-gates, 정비 E4 첫 PR. quality-gates(minor)와 spec-distill(patch)의 설치본이 바뀐다. 끝 afcfb7609. 머지 앞 리뷰(qg)의 둘째 재리뷰가 도는 중이다. 머지된 #562 · #564 · #548 과 겹친 파일(quality-pipeline SKILL · quality-gates README · CHANGELOG)을 합친 뒤 다시 확인한다. 겹치는 파일: #566(CHANGELOG) |
| #570 | t4d | 조건이 맞으면 머지(사용자) | 끝남 836934d0d | 437개 가운데 새 실패 없음(test_lookout_mod_check.py 하나가 동시에 돌 때만 끊겼고 혼자 다시 돌아 통과했다). feature/output-improvement-check, 말투 E7. 쓸 곳이 없어진 측정 도구(tools/plain-language)와 shared/tests/test_window_phrases.sh 를 지운다. 설치본은 바뀌지 않는다(판 · CHANGELOG 없음). 끝 5d2e276ad(main 580bc5f6f 포함). 머지 앞 리뷰(qg) · 고친 부분의 재리뷰 · 통합 리뷰가 남은 막는 지적 0 으로 끝났다. 비교 테스트는 묶음의 전체 테스트로 대신한다(사용자가 정함) — 전체 테스트가 통과하기 전에는 머지하지 않는다. 겹치는 파일: #568(docs/removed-tests.md) 하나 |
| #572 | t113 | 아직 없음 | 안 돌림 | docs/roadmap-e3-paths, 로드맵 문서만 고친다(설치본 안 바뀜, 판 없음). 끝 6c2cc2e55. 로드맵을 읽는 테스트 파일 일곱은 통과했다. 겹치는 열린 PR 은 없다. 전체 테스트가 도는 #570 다음에 머지한다 — 먼저 들어가면 #570 에 끼어든 변경이 된다 |
