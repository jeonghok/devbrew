조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #581 | t11q | 조건이 맞으면 머지(사용자) | 끝남 0f3e3bb63 + #579 | feature/stale-quality-gates-cleanup, 정비 E4 둘째이자 마지막 PR. quality-gates 의 낡은 글과 겹치는 테스트를 걷고 찾은 버그를 고친다. quality-gates 와 spec-distill 의 설치본이 바뀐다. 끝 03100208d(main 0f3e3bb63 까지 합침). 판은 둘 다 patch. 승인 조건은 코드 리뷰와 통합 리뷰에 막는 지적이 없고 전체 테스트에 새 실패가 없는 것이다. 코드 리뷰의 막는 지적 셋을 고쳤고 재리뷰에서 나온 글도 고쳤다. 둘째 재리뷰의 리뷰어에게서는 막는 지적이 없고 비교 테스트만 남았다. #579 와 묶어 돌린 전체 테스트에 새 실패가 없다(동시에 돌 때 한 번 난 실패는 #579 줄과 같다). #574 와 test_compute_test_scope_candidates.sh 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
| #577 | t113 | 기다림: 통합 리뷰에서 나온 빈틈 | 도는 중 df8f5811a + #581 | fix/plan-relative-paths, 새 계획과 기록에 전체 경로가 들어가지 않게 한다. spec-distill 의 설치본이 바뀐다(판 patch). 끝 6aa4d3100(main 0f3e3bb63 까지 합침, 시험한 모습과 같음). 마지막 재리뷰(qg) 통과, 막는 지적 없음. #579 와 묶은 전체 테스트에 실패가 없었다. 통합 리뷰에서 빈틈 하나가 나와, 다음 PR 에서 고치고 이대로 머지할지 사용자의 답을 기다린다. #581 까지 합친 모습 위에 얹어 다시 시험한다. #576 과 shared/docreview/references/reviewing-document.md · finishing.md 를, #573 과 spec-distill CHANGELOG 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
| #574 | t1f0 | 기다림 | 안 돌림 | feature/false-failing-tests-e1, 헛실패 테스트 고치기(#533 · #529). 테스트와 문서만 고친다(설치본 안 바뀜, 판 없음). 끝 909cb4a8e. 고친 뒤의 재리뷰(qg)가 도는 중이다. 담당자가 전체 테스트를 직접 돌리므로 묶지 않는다. 고친 테스트 파일이 겹치는 열린 PR 은 없다 |
| #580 | t12t | 기다림 | 안 돌림 | feature/merge-bundle-support, 묶음 시험의 결과를 머지 준비에서도 쓴다. spec-distill 의 설치본이 바뀐다. 끝 9fb4f573c. 머지 앞 리뷰(qg)에서 나온 것을 고치는 중이다. #579 가 머지된 뒤 main 을 합쳐 전체 테스트를 돌릴 예정이다 |
