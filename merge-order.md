| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #584 | t4c | 기다림 | 안 돌림 | feature/team-layout-default, 팀 형식 로드맵을 만들기부터 끝내기까지 쓸 수 있게 한다(E5 의 첫 PR — 기본은 그대로 옛 형식이고, 기본으로 켜는 것은 다음 PR). spec-distill · quality-gates 의 설치본이 바뀐다. 끝 73a613a33. 마지막 재리뷰가 도는 중이고, 결과를 사용자와 정한 뒤 main 을 한 번에 합치고 전체 테스트를 클라우드에 맡긴다. 다른 PR 은 이 PR 을 기다리지 않는다 |
| #609 | 열린 이슈 정리 리더(t1qd) | 기다림 | 필요 없음 | feature/issue-measurements, 열린 이슈 정리 로드맵 E1 의 결과 문서 하나만 더한다. 설치본은 바뀌지 않는다. 다른 PR 과 함께 바꾼 파일이 없어 이 PR 을 기다릴 필요는 없다 |
| #608 | t1qq | 받음: 새 실패 없음 | 도는 중 6da739305 | feature/lighten-intent-sync, 의도 맞추기가 덜 멈추고 덜 묻게 한다(devbrew 덜어내기 묶음 1). spec-distill 의 설치본이 바뀐다. 리뷰와 지적 고침이 끝났고 main 을 합쳐 클라우드에서 전체 테스트가 돈다. #584 와는 spec-distill CHANGELOG · README · team-files.md · test_user_words.py 를 함께 고치지만 이 PR 때문에 새로 충돌하는 파일은 없다. 다른 PR 은 이 PR 을 기다리지 않는다 |
