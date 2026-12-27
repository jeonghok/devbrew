조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #577 | t113 | 기다림: 통합 리뷰에서 나온 빈틈 | 끝남 075ecd980 | fix/plan-relative-paths, 새 계획과 기록에 전체 경로가 들어가지 않게 한다. spec-distill 의 설치본이 바뀐다(판 patch). 끝 caf72252a(main 075ecd980 까지 합침, 시험한 모습과 같음). 마지막 재리뷰(qg) 통과, 막는 지적 없음. #579 와 묶은 전체 테스트에 실패가 없었다. 통합 리뷰에서 빈틈 하나가 나와, 다음 PR 에서 고치고 이대로 머지할지 사용자의 답을 기다린다. 새 main 위에서 다시 돌린 전체 테스트(422개)에 실패가 없다. #576 과 shared/docreview/references/reviewing-document.md · finishing.md 를, #573 과 spec-distill CHANGELOG 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
| #574 | t1f0 | 기다림 | 끝남 075ecd980 | feature/false-failing-tests-e1, 헛실패 테스트 고치기(#533 · #529). 테스트와 문서만 고친다(설치본 안 바뀜, 판 없음). 끝 deac6c453, main 075ecd980 까지 합침. 리뷰(qg)와 재리뷰 두 번이 끝났고 남은 막는 지적이 없다. 통합 리뷰도 지적 없이 끝나 사용자의 머지 승인만 남았다 |
| #580 | t12t | 기다림 | 안 돌림 | feature/merge-bundle-support, 묶음 시험의 결과를 머지 준비에서도 쓴다. spec-distill 의 설치본이 바뀐다. 끝 9fb4f573c. 머지 앞 리뷰(qg)에서 나온 것을 고치는 중이다. #579 가 머지된 뒤 main 을 합쳐 전체 테스트를 돌릴 예정이다 |
