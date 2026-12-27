조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #583 | t11q | 기다림 | 안 돌림 | feature/stale-front-stage, 정비 E6 의 첫 PR. 옛 seed 로 새 일을 시작하는 길을 끊고 spec-distill 앞단계의 버그를 고친다. spec-distill 의 설치본이 바뀐다. 끝 cca5e61b4(main 59cac81f7 까지 합침). 머지 앞 리뷰(qg · 통합)가 끊겨 다시 시작한다. #574 와 test_team_write.sh 를, #580 과 spec-distill README · CHANGELOG 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
| #584 | t4c | 기다림 | 안 돌림 | feature/team-layout-default, 팀 형식 로드맵을 만들기부터 끝내기까지 쓸 수 있게 한다(E5 의 첫 PR — 기본은 그대로 옛 형식이고, 기본으로 켜는 것은 다음 PR). spec-distill · quality-gates 의 설치본이 바뀐다. 끝 268aa46fc(main 59cac81f7 까지 합침). 머지 앞 리뷰(qg)를 시작했다. #583 과 roadmap_write.py · single_roadmap.py · roadmap-draft SKILL 을 비롯해 12개 파일을, #574 와 test_team_write.sh · test_reclaim.py 를, #580 과 conducting-step-5.md 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
| #585 | t112 | 기다림 | 안 돌림 | feature/small-skill-compaction, 문서 비평 skill 이 자동 압축 뒤에도 이어지게 하고 셸을 스크립트로 옮긴다(E2). quality-gates 의 설치본이 바뀐다. 끝 fccdcfd63(main 59cac81f7 까지 합침). 머지 앞 리뷰를 시작하는 중이다. #583 과 docs/removed-tests.md 에서, #583 · #584 와 quality-gates CHANGELOG 에서 충돌한다. #574 · #580 과는 겹치지 않는다 |
| #587 | t11q | 기다림 | 안 돌림 | feature/stale-conducting-cleanup, 정비 E7 의 둘째 PR 앞 묶음. 지휘 스크립트가 확인하지 못한 것을 단정하던 자리를 고치고 쓰지 않는 코드와 테스트를 걷는다. spec-distill · quality-gates 의 설치본이 바뀐다. 끝 a80327623(main aadd054ea 까지 합침), 아직 고침이 올라오고 있다. CHANGELOG 말고 충돌하는 곳: #574 와 test_control_plane.sh, #583 과 removed-tests.md · test_end_gates.sh · test_legacy_names.py · test_roadmap_ontology.py, #584 와 README · conducting-step-5.md, #585 와 removed-tests.md, #586 과 test_review_handoff_order.sh. #583 다음에 넣는다 — #583 의 끝이 굳으면 그것을 합쳐 충돌을 풀어 둔다 |
| #589 | t113 | 기다림 | 필요 없음 | docs/finish-single-spec-roadmap, single-spec-conductor 로드맵을 끝내는 문서만 고친다(세 파일, 설치본 안 바뀜). 다른 열린 PR 과 함께 바꾼 파일이 없다. 승인받으면 순서를 기다리지 않고 머지한다 |
