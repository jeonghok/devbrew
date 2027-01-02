main: 확인 중 84406734e · t4c · 2027-01-02 13:14 UTC

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #611 | t112 | 받음: 막는 지적 없음(재리뷰 · 통합 리뷰 포함) · 새 실패 없음 | 안 돌림 | feature/front-stage-compaction, 컨텍스트 쌓기가 압축되거나 끊겨도 끝까지 가게 한다(skill 크기 E3 의 첫 PR). spec-distill 의 설치본이 바뀐다. 머지 앞 리뷰의 지적을 고치는 중이고 재리뷰가 남았다. #608 다음에 간다 — context-build 의 글과 테스트가 겹쳐 이 PR 이 뒤에서 맞춘다. 다른 PR 은 이 PR 을 기다리지 않는다 |
| #612 | 열린 이슈 정리 리더(t1qd) | 기다림 | 도는 중 c22148f1b | fix/open-issue-fixes-1, 열린 이슈 열두 개에서 확인된 결함을 고친다. spec-distill · quality-gates · cloud-build 의 설치본이 바뀐다. 리뷰와 재리뷰가 끝났다. 끝 c22148f1b(main 84406734e 포함)로 전체 테스트를 클라우드에서 돌리는 중이다. #610 과는 shared/tests/test_codex_review.py 를 함께 고친다(다른 테스트다). 다른 PR 은 이 PR 을 기다리지 않는다 |
| #602 | t1m9 | 받음: 새 실패 없음 | 도는 중 93cc06c20 | feature/project-start-plugin, 새 플러그인 north-star(프로젝트 지도와 처음 결정)를 더한다. 첫 판이라 다른 플러그인의 판은 오르지 않는다. 끝 93cc06c20(main 84406734e 포함)으로 전체 테스트를 클라우드에서 돌리는 중이다. 새 실패가 없으면 바로 머지한다. README.md 와 shared/entry · shared/tests 의 플러그인 목록을 함께 고친 PR 이 있으면 이 PR 이 뒤에서 맞춘다. 다른 PR 은 이 PR 을 기다리지 않는다 |
| #615 | t1qq | 받음: 막는 지적 없음 · 새 실패 없음 | 준비됨 | feature/lighten-agent-tools, agent 14개의 tools: 줄을 지운다(devbrew 덜어내기 묶음 2). spec-distill · quality-gates 의 설치본이 바뀐다. 리뷰 지적을 고친 끝 23a7891a1(main 84406734e 포함)의 전체 테스트를 맥에서 돌리려고 차례를 기다린다(클라우드에서 bash 3.2 를 못 받아 그 결과는 참고로만 쓴다). qg 의 차등 테스트는 아직 맥에서 도는 중이다. #602 가 먼저 머지되면 그쪽 문서 세 줄을 이 PR 이 맞춘다. 다른 PR 은 이 PR 을 기다리지 않는다 |
| #616 | t112 | 받음: 막는 지적 없음(재리뷰 · 통합 리뷰 포함) · 새 실패 없음 | 안 돌림 | feature/quality-pipeline-compaction, 코드 리뷰가 압축돼도 끝까지 가게 quality-pipeline 의 본문을 줄이고 단계마다 나눈다(skill 크기 E5 의 첫 PR). quality-gates 의 설치본이 바뀐다. 머지 앞 리뷰가 도는 중이다. 다른 PR 은 이 PR 을 기다리지 않는다 |
| #617 | t1gw | 받음: 새 실패 없음 | 도는 중 604361f0b | feature/cloud-build-worker-line, 담당자 틀 둘에 테스트를 돌릴 곳을 cloud-build 기준으로 정하라는 줄을 더한다. spec-distill 의 설치본이 바뀐다(references/conductor-dispatch.md). 전체 테스트를 클라우드에서 돌리는 중이다. 다른 PR 은 이 PR 을 기다리지 않는다 |
