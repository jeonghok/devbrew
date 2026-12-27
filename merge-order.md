조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #584 | t4c | 기다림 | 안 돌림 | feature/team-layout-default, 팀 형식 로드맵을 만들기부터 끝내기까지 쓸 수 있게 한다(E5 의 첫 PR — 기본은 그대로 옛 형식이고, 기본으로 켜는 것은 다음 PR). spec-distill · quality-gates 의 설치본이 바뀐다. 끝 268aa46fc(main 59cac81f7 까지 합침). 머지 앞 리뷰(qg)에서 막는 지적 20개가 나와 고치는 중이다(12-27 22:15 부터) — 고침과 좁은 재리뷰가 끝난 뒤에 main 을 합친다. 기다리지 말고 다른 PR 이 먼저 가도 된다. #583 과 roadmap_write.py · single_roadmap.py · roadmap-draft SKILL 을 비롯해 12개 파일을, #587 과 README · conducting-step-5.md 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
| #592 | t1gw | 기다림 | 안 돌림 | feature/cloud-session-handoff-e1, 전체 테스트를 리눅스 클라우드 세션에서도 돌리게 한다(클라우드 세션 로드맵 E1). run-all.sh 와 공용 테스트 자료(shared/tests/assert.sh)를 바꿔 다른 PR 과 묶지 않고 따로 전체를 돌린다. quality-gates · spec-distill 의 설치본이 바뀐다. 끝 63944fde1. 묶음(#583 · #585 · #587) 다음에 넣는다 — 그 셋과 CHANGELOG 말고도 conductor_ledger.py · test_finish_pr_merge.sh 에서 충돌하고, test_seed_provenance.sh 는 #583 이 지웠다 |
| #593 | t11q | 기다림 | 안 돌림 | feature/stale-front-stage-text, 앞단 skill 의 글을 지금 동작에 맞추고 테스트를 정리한다(정비 E6 의 둘째이자 마지막 PR). spec-distill · quality-gates 의 설치본이 바뀐다. 끝 032c10346(main b7459fdcb 포함). 문장 하나에 사용자의 답을 기다린다. #584 와 같은 파일 열 개쯤에서, #592 와 conductor_ledger.py · test_finish_pr_merge.sh 에서 충돌한다 — 먼저 준비된 쪽부터 |
