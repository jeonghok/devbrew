조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #566 | t11q | 조건이 맞으면 머지(사용자) | 끝남 2c1d1116f | 437개 가운데 새 실패 없음(test_lookout_mod_check.py 가 바쁠 때 끊겼고, 다시 돌려 main 과 시험 커밋 모두 통과했다. 이 테스트가 읽는 파일은 두 커밋에서 같다). feature/stale-conducting, 정비 E7 첫 PR. spec-distill 의 설치본이 바뀐다(minor 권함). 끝 bbc1187ac(올림, main 4a23937b6 까지 합침). 머지 앞 리뷰(qg)는 끝났다 — 막는 지적 0 · 새 실패 0. 통합 리뷰도 끝났다(막는 지적 0). 남은 것: 전체 테스트. t4c 의 feature/team-layout-default 가 이 PR 의 머지를 기다린다 |
| #567 | t11q | 조건이 맞으면 머지(사용자) | 끝남 2c1d1116f + #566 | 437개 가운데 새 실패 없음(test_lookout_mod_check.py 가 바쁠 때 끊겼고, 다시 돌려 main 과 시험 커밋 모두 통과했다. 이 테스트가 읽는 파일은 두 커밋에서 같다). feature/stale-quality-gates, 정비 E4 첫 PR. quality-gates(minor)와 spec-distill(patch)의 설치본이 바뀐다. 끝 deee67ef0(올림, main 4a23937b6 까지 합침). 머지 앞 리뷰(qg)는 끝났다 — 새 실패 0, 막는 지적 셋은 사용자가 한계로 적고 끝내기로 정했다. 통합 리뷰도 끝났다(막는 지적 0). 남은 것: 전체 테스트. 겹치는 파일: #566(CHANGELOG) |
| #572 | t113 | 2026-12-26 「조건이 맞으면 머지 (Recommended)」 — 조건: 다른 PR 들과 합친 모습의 전체 테스트가 통과하고 충돌이 없으면, 조율 세션이 정한 차례에 | 끝남 2c1d1116f + #566 #567 | 437개 가운데 새 실패 없음(test_lookout_mod_check.py 가 바쁠 때 끊겼고, 다시 돌려 main 과 시험 커밋 모두 통과했다. 이 테스트가 읽는 파일은 두 커밋에서 같다). docs/roadmap-e3-paths, 로드맵 문서만 고친다(설치본 안 바뀜, 판 없음). 끝 8373ecffb. 겹치는 열린 PR 은 없다 |
