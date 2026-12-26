조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #574 | t1f0 | 기다림 | 안 돌림 | feature/false-failing-tests-e1, 헛실패 테스트 고치기(#533 · #529). 테스트와 문서만 고친다(설치본 안 바뀜, 판 없음). 끝 909cb4a8e. 고친 뒤의 재리뷰(qg)가 도는 중이다. 담당자가 전체 테스트를 직접 돌리므로 묶지 않는다. 고친 테스트 파일이 겹치는 열린 PR 은 없다 |
| #577 | t113 | 조건이 맞으면 머지(사용자) | 도는 중 6aa4d3100 | fix/plan-relative-paths, 새 계획과 기록에 전체 경로가 들어가지 않게 한다. spec-distill 의 설치본이 바뀐다(판 patch). 끝 6aa4d3100(main 0f3e3bb63 까지 합침, 시험 중인 모습과 같음). 마지막 재리뷰(qg) 통과, 막는 지적 없음. #579 와 묶어 돌리는 중이고, 통합 리뷰가 도는 중이다. #576 과 shared/docreview/references/reviewing-document.md · finishing.md 를, #573 과 spec-distill CHANGELOG 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
| #579 | t66 | 받음: 전체 테스트에 새 실패 없음 | 도는 중 ac890013a | fix/lookout-check-retry, 기기가 바빠 herdr 가 끊은 Lookout 화면 점검을 두 번까지 다시 한다. 테스트 파일 하나만 고친다(설치본 안 바뀜, 판 없음). 끝 ac890013a. 리뷰 끝남, 고칠 것 없음. #577 과 묶어 돌린 결과는 #577 의 실패로 버렸고, #581 과 묶어 돌린 것은 실패 없이 끝났지만 #581 이 바뀌어 버렸다. #577 과 묶어 다시 돌린다 |
| #580 | t12t | 기다림 | 안 돌림 | feature/merge-bundle-support, 묶음 시험의 결과를 머지 준비에서도 쓴다. spec-distill 의 설치본이 바뀐다. 끝 9fb4f573c. 머지 앞 리뷰(qg)에서 나온 것을 고치는 중이다. #579 가 머지된 뒤 main 을 합쳐 전체 테스트를 돌릴 예정이다 |
| #581 | t11q | 조건이 맞으면 머지(사용자) | 안 돌림 | feature/stale-quality-gates-cleanup, 정비 E4 둘째이자 마지막 PR. quality-gates 의 낡은 글과 겹치는 테스트를 걷고 찾은 버그를 고친다. quality-gates 와 spec-distill 의 설치본이 바뀐다. 끝 0f46d2c81(main 0f3e3bb63 까지 합침). 판은 둘 다 patch. 승인 조건은 코드 리뷰와 통합 리뷰에 막는 지적이 없고 전체 테스트에 새 실패가 없는 것이다. 코드 리뷰에서 막는 지적 셋이 나와 고치는 중이라 끝이 바뀐다. 고치기 앞의 끝으로 #579 와 묶어 돌린 전체 테스트에는 실패가 없었다. 머지에는 쓰지 않는다. #574 와 test_compute_test_scope_candidates.sh 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
