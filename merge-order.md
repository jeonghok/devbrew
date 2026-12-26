조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #568 | t116 | 받음: 새 실패 없음 | 끝남 2cb83a2a9 + #562 #564 #548 | 440개 가운데 새 실패 없음(test_codex_review.py 하나가 동시에 돌 때만 실패했고 혼자 다시 돌아 통과했다). feature/suite-parallel, 이슈 #405(전체 테스트를 넷씩 동시에). spec-distill 의 설치본이 바뀐다(minor). 끝 2674d4cdb(main 1c8b0864d 포함). 머지 앞 리뷰 네 번의 막는 지적을 모두 고쳤고 전체 테스트만 남았다. 겹치는 파일: CHANGELOG(#548 · #566 · #567 · #562) · docs/removed-tests.md(#548) — 뒤에 들어가는 쪽이 푼다. 머지되면 전체 테스트가 넷씩 동시에 돈다(138.6분 → 54.3분) |
| #569 | t11q | 받음: 문서만 바뀜(사용자) | 필요 없음 | feature/roadmap-stale-paths, 정비 로드맵의 문서 다섯. 설치본은 바뀌지 않는다. 끝 ba43e1f3a. #548 · #568 과 함께 바꾼 파일은 없지만 그 둘을 합쳐 시험했으므로 앞지르지 않고 #568 다음에 머지한다 |
| #571 | t1f0 | 받음(사용자) | 필요 없음 | feature/false-failing-tests, 헛실패 테스트(#533 · #529)를 고칠 로드맵과 의도 문서만 담는다. 설치본은 바뀌지 않는다. 끝 955ec303d. 다른 PR 과 함께 바꾼 파일은 없지만 #568 이 앞 PR 까지 합친 사본에서 시험 중이라 앞지르지 않고 그 뒤에 머지한다 |
| #566 | t11q | 조건이 맞으면 머지(사용자) | 안 돌림 | feature/stale-conducting, 정비 E7 첫 PR. spec-distill 의 설치본이 바뀐다(minor 권함). 끝 9cf2e303f. 머지 앞 리뷰(qg)의 셋째 재리뷰가 도는 중이다 — 앞 재리뷰의 막는 지적 하나는 고쳐 올렸다. 머지된 #548 과 겹친 파일(CHANGELOG · README · conductor-dispatch.md · team-files.md)을 합친 뒤 다시 확인한다. 겹치는 파일: #568(CHANGELOG). main 과 CHANGELOG 충돌을 풀어야 한다. t4c 의 feature/team-layout-default 가 이 PR 의 머지를 기다린다 |
| #567 | t11q | 조건이 맞으면 머지(사용자) | 안 돌림 | feature/stale-quality-gates, 정비 E4 첫 PR. quality-gates(minor)와 spec-distill(patch)의 설치본이 바뀐다. 끝 afcfb7609. 머지 앞 리뷰(qg)의 둘째 재리뷰가 도는 중이다. 머지된 #562 · #564 · #548 과 겹친 파일(quality-pipeline SKILL · quality-gates README · CHANGELOG)을 합친 뒤 다시 확인한다. 겹치는 파일: #566 · #568(CHANGELOG) |
| #570 | t4d | 조건이 맞으면 머지(사용자) | 도는 중 a3a9a2d93 + #568 | feature/output-improvement-check, 말투 E7. 쓸 곳이 없어진 측정 도구(tools/plain-language)와 shared/tests/test_window_phrases.sh 를 지운다. 설치본은 바뀌지 않는다(판 · CHANGELOG 없음). 끝 5d2e276ad(main 580bc5f6f 포함). 머지 앞 리뷰(qg) · 고친 부분의 재리뷰 · 통합 리뷰가 남은 막는 지적 0 으로 끝났다. 비교 테스트는 묶음의 전체 테스트로 대신한다(사용자가 정함) — 전체 테스트가 통과하기 전에는 머지하지 않는다. 겹치는 파일: #568(docs/removed-tests.md) 하나 |
