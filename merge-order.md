| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #584 | t4c | 기다림 | 안 돌림 | feature/team-layout-default, 팀 형식 로드맵을 만들기부터 끝내기까지 쓸 수 있게 한다(E5 의 첫 PR — 기본은 그대로 옛 형식이고, 기본으로 켜는 것은 다음 PR). spec-distill · quality-gates 의 설치본이 바뀐다. 끝 73a613a33. 마지막 재리뷰가 도는 중이고, 결과를 사용자와 정한 뒤 main 을 한 번에 합치고 전체 테스트를 클라우드에 맡긴다. 다른 PR 은 이 PR 을 기다리지 않는다 |
| #608 | t1qq | 받음: 새 실패 없음 | 도는 중 3bdb98044 | feature/lighten-intent-sync, 의도 맞추기가 덜 멈추고 덜 묻게 한다(devbrew 덜어내기 묶음 1). spec-distill 의 설치본이 바뀐다. 리뷰와 지적 고침이 끝났고 main 을 합쳐 맥에서 전체 테스트가 돈다. #584 와는 spec-distill CHANGELOG · README · team-files.md · test_user_words.py 를 함께 고치지만 이 PR 때문에 새로 충돌하는 파일은 없다. 다른 PR 은 이 PR 을 기다리지 않는다 |
| #610 | t1gw | 기다림 | 필요 없음 | fix/codex-leftover-test-clock, 클라우드에서만 가끔 실패하던 test_codex_review.py 의 테스트를 고친다. 테스트 파일 하나만 바꾸고 설치본은 바뀌지 않는다. 다른 PR 과 겹치지 않아 기다릴 필요는 없다 |
| #611 | t112 | 기다림 | 안 돌림 | feature/front-stage-compaction, 컨텍스트 쌓기가 압축되거나 끊겨도 끝까지 가게 한다(skill 크기 E3 의 첫 PR). spec-distill 의 설치본이 바뀐다. 구현이 끝났고 머지 앞 리뷰가 남았다. #608 다음에 간다 — context-build 의 글과 테스트가 겹쳐 이 PR 이 뒤에서 맞춘다. 다른 PR 은 이 PR 을 기다리지 않는다 |
| #612 | 열린 이슈 정리 리더(t1qd) | 기다림 | 안 돌림 | fix/open-issue-fixes-1, 열린 이슈 열두 개에서 확인된 결함을 고친다(초안). spec-distill · quality-gates 의 설치본이 바뀐다. 리뷰 뒤 고침까지 끝났고 재리뷰와 차등 테스트가 도는 중이다. 전체 테스트는 그 뒤 main 을 합쳐 클라우드에 맡긴다. #610 과는 shared/tests/test_codex_review.py 를 함께 고친다(다른 테스트다). 다른 PR 은 이 PR 을 기다리지 않는다 |
