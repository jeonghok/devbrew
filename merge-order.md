조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #592 | t1gw | 받음: 새 실패 없음, #595 와 함께 돌린 결과로 갈음 가능 | 도는 중 b7459fdcb + #595 | feature/cloud-session-handoff-e1, 전체 테스트를 리눅스 클라우드 세션에서도 돌리게 한다(클라우드 세션 로드맵 E1). quality-gates · spec-distill 의 설치본이 바뀐다. 끝 c5e55ce19(main b7459fdcb 포함). 머지 앞 리뷰가 끝났고(남긴 지적은 #594), 이 커밋의 리눅스 클라우드 전체 테스트는 실패 0 이다. #593 과 conductor_ledger.py · test_finish_pr_merge.sh 에서 충돌한다 |
| #595 | t112 | 받음: 새 실패 없음 | 도는 중 b7459fdcb + #592 | feature/roadmap-compaction-waits, skill 크기 로드맵의 대기와 E4 의 PR 둘을 지금에 맞춘다(roadmap.md 와 E3–E6 묶음 글만, 설치본은 그대로). 끝 35075660a(main b7459fdcb 포함). 열린 PR 셋과 겹치는 파일이 없다. #592 와 함께 묶어 돌린다 — #592 다음에 머지한다 |
| #584 | t4c | 기다림 | 안 돌림 | feature/team-layout-default, 팀 형식 로드맵을 만들기부터 끝내기까지 쓸 수 있게 한다(E5 의 첫 PR — 기본은 그대로 옛 형식이고, 기본으로 켜는 것은 다음 PR). spec-distill · quality-gates 의 설치본이 바뀐다. 끝 268aa46fc(main 59cac81f7 까지 합침). 머지 앞 리뷰(qg)에서 막는 지적 20개가 나와 고치는 중이다(12-27 22:15 부터) — 고침과 좁은 재리뷰가 끝난 뒤에 main 을 합친다. 기다리지 말고 다른 PR 이 먼저 가도 된다. #583 과 roadmap_write.py · single_roadmap.py · roadmap-draft SKILL 을 비롯해 12개 파일을, #587 과 README · conducting-step-5.md 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
| #593 | t11q | 기다림 | 안 돌림 | feature/stale-front-stage-text, 앞단 skill 의 글을 지금 동작에 맞추고 테스트를 정리한다(정비 E6 의 둘째이자 마지막 PR). spec-distill · quality-gates 의 설치본이 바뀐다. 끝 b3209eb57(main b7459fdcb 포함). 셋째 재리뷰에 막는 지적이 없고 비교 테스트가 남았다. #592 · #595 가 머지되면 그 main 을 합치고, #596 과 묶어 돌린다. #584 와 같은 파일 열 개쯤에서, #592 와 conductor_ledger.py · test_finish_pr_merge.sh 에서 충돌한다 — 먼저 준비된 쪽부터 |
| #596 | t66 | 기다림 | 준비됨 | docs/roadmap-e5-records, artifact-dashboard 로드맵의 E5 범위와 경로 예약을 승인된 설계 · 계획에 맞춘다(roadmap.md · E5 묶음 글 · 상태 파일의 표 한 줄만, 설치본은 그대로). 끝 7896fa45a(main b7459fdcb 포함). 열린 PR 넷과 겹치는 파일이 없다. 다른 PR 과 함께 묶어 돌려도 된다. 급하지 않다 |
| #597 | t1m9 | 기다림 | 준비됨 | feature/project-foundation, 새 플러그인 「프로젝트 첫 시작」의 정리 문서와 로드맵을 더한다(의도 폴더와 새 로드맵 폴더의 새 파일 8개만, 설치본은 그대로). 끝 56a6650d1(main 249f38b1f 까지 — b7459fdcb 와 충돌 없음). 열린 PR 들과 겹치는 파일이 없다. #593 · #596 과 묶어 돌린다 |
