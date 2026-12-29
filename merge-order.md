| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #584 | t4c | 기다림 | 안 돌림 | feature/team-layout-default, 팀 형식 로드맵을 만들기부터 끝내기까지 쓸 수 있게 한다(E5 의 첫 PR — 기본은 그대로 옛 형식이고, 기본으로 켜는 것은 다음 PR). spec-distill · quality-gates 의 설치본이 바뀐다. 끝 73a613a33. 고침은 끝났고 관련 테스트를 마저 돌리는 중이다. 마지막 재리뷰가 한 번 남았다. 그 뒤 main(577ec8b92)을 한 번에 합치고 전체 테스트를 클라우드에 맡긴다. 다른 PR 은 기다리지 말고 먼저 가도 되지만, 여기가 「도는 중」 이 되면 끝날 때까지 머지를 미뤄 달라 |
| #606 | intent-sync Phase 0 회의 스킬 [5c65cb] | 받음: #601 이 머지된 뒤 | 필요 없음 | feature/open-issue-cleanup, 열린 이슈 정리 로드맵과 첫 수정 PR 의 설계 · 계획. 문서만 더하고 설치본은 바뀌지 않는다. #601 의 마지막 대조가 다시 돌지 않게 #601 다음에 머지한다 |
| #605 | t1gw | 받음: #601 이 머지된 뒤 | 끝남 8dd5cbbf9 | feature/merge-coordination, cloud-build 가 깔린 곳에서 겹치지 않는 PR 을 먼저 머지하고 합쳐진 main 을 클라우드에서 확인하는 규칙(merge-cloud.md). 클라우드에 zsh 를 깐다. spec-distill · cloud-build 의 설치본이 바뀐다. 끝 dc43e2faa(main 8dd5cbbf9 포함). 전체 테스트는 새 실패 없이 끝났다. #601 의 마지막 대조를 버리지 않게 #601 다음에 머지한다. #601 과는 spec-distill CHANGELOG 만 겹친다 |
| #607 | t66 | 받음: 새 실패 없음 | 안 돌림 | docs/roadmap-cross-order, artifact-dashboard 로드맵의 E4 · E5 를 열린 이슈 정리 로드맵과 순서를 맞춘다. 문서만 바꾸고 설치본은 바뀌지 않는다. 끝 8c97a8851(main 8dd5cbbf9 포함). 급하지 않아 #601 · #605 · #606 이 머지된 뒤에 전체 테스트를 한 번 돌리고 머지한다. 이 PR 을 기다릴 필요는 없다 |
