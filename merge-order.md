조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #574 | t1f0 | 기다림 | 끝남 59cac81f7 | feature/false-failing-tests-e1, 헛실패 테스트 고치기(#533 · #529). 테스트와 문서만 고친다(설치본 안 바뀜, 판 없음). 끝 1f0fa13f9, main 59cac81f7 까지 합침(#577 과 합친 모습을 시험한 결과와 판 · CHANGELOG 만 다름). 리뷰(qg)와 재리뷰 두 번이 끝났고 남은 막는 지적이 없다. 통합 리뷰도 지적 없이 끝나 사용자의 머지 승인만 남았다. #577 와 합친 모습의 전체 테스트도 실패 없이 끝나, 어느 쪽이 먼저 들어가도 된다 |
| #583 | t11q | 기다림 | 안 돌림 | feature/stale-front-stage, 정비 E6 의 첫 PR. 옛 seed 로 새 일을 시작하는 길을 끊고 spec-distill 앞단계의 버그를 고친다. spec-distill 의 설치본이 바뀐다. 끝 cca5e61b4(main 59cac81f7 까지 합침). 머지 앞 리뷰(qg · 통합)가 끊겨 다시 시작한다. #574 와 test_team_write.sh 를, #580 과 spec-distill README · CHANGELOG 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
| #584 | t4c | 기다림 | 안 돌림 | feature/team-layout-default, 팀 형식 로드맵을 만들기부터 끝내기까지 쓸 수 있게 한다(E5 의 첫 PR — 기본은 그대로 옛 형식이고, 기본으로 켜는 것은 다음 PR). spec-distill · quality-gates 의 설치본이 바뀐다. 끝 268aa46fc(main 59cac81f7 까지 합침). 머지 앞 리뷰(qg)를 시작했다. #583 과 roadmap_write.py · single_roadmap.py · roadmap-draft SKILL 을 비롯해 12개 파일을, #574 와 test_team_write.sh · test_reclaim.py 를, #580 과 conducting-step-5.md 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
| #585 | t112 | 기다림 | 안 돌림 | feature/small-skill-compaction, 문서 비평 skill 이 자동 압축 뒤에도 이어지게 하고 셸을 스크립트로 옮긴다(E2). quality-gates 의 설치본이 바뀐다. 끝 fccdcfd63(main 59cac81f7 까지 합침). 머지 앞 리뷰를 시작하는 중이다. #583 과 docs/removed-tests.md 에서, #583 · #584 와 quality-gates CHANGELOG 에서 충돌한다. #574 · #580 과는 겹치지 않는다 |
| #586 | t113 | 기다림 | 안 돌림 | docs/repo-relative-paths, 커밋된 옛 기록의 전체 경로를 레포 기준 경로로 바꾸고 #577 리뷰가 찾은 안내 글의 빈틈 둘을 고친다(E3 둘째 PR). spec-distill 의 설치본이 바뀐다(판 patch). 끝 4fbbeef59(main aadd054ea 까지 합침). 머지 앞 리뷰(qg)를 시작했다. #583 과 intent-sync SKILL · test_review_handoff_order.sh 를, #584 와 conducting-manual.md 를 함께 고친다. 충돌은 #583 과 CHANGELOG 에서, #584 와 CHANGELOG · conducting-manual.md 에서 난다 |
