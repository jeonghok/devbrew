조율: t162

| PR | 세션 | 승인 | 테스트 | 이유 |
|---|---|---|---|---|
| #574 | t1f0 | 기다림 | 안 돌림 | feature/false-failing-tests-e1, 헛실패 테스트 고치기(#533 · #529). 테스트와 문서만 고친다(설치본 안 바뀜, 판 없음). 끝 cfbf31e5e, main 161d5ebd5 까지 합침. 머지 앞 리뷰(qg)가 도는 중이다. 고친 테스트 파일이 겹치는 열린 PR 은 없다 |
| #575 | t11q | 조건이 맞으면 머지(사용자) | 도는 중 0a7fac952 + #573 | feature/remove-project-init, 정비 E3 — project-init 플러그인을 지운다. 문서와 테스트만 바뀐다(두 플러그인의 설치본이 안 바뀜, 판 없음). 끝 d6b8ccd41(main e1d6b9a6e 까지 합침). 통합 리뷰에 막는 지적이 없고 머지 앞 리뷰(qg)가 도는 중이다. 공용 테스트(shared/tests/)와 docs/removed-tests.md 를 고친다 |
| #573 | t12w | 받음: 새 실패 없음 · 판 둘 다 patch | 끝남 65268f961 | 437개 가운데 새 실패 없음(test_lookout_mod_check.py 가 동시에 돌 때만 끊겼고 혼자 다시 돌아 통과했다). fix/codex-root-checks, 끝 770264e95(더 바꾸지 않는다). 시험 커밋은 65268f961. quality-gates 와 spec-distill 의 설치본이 바뀐다. 머지 앞 리뷰(qg)는 돌리지 않는다(사용자가 정함) — 고친 부분을 따로 두 번 리뷰했다. main 과 겹치는 파일은 CHANGELOG 둘뿐이다 |
| #576 | t11q | 조건이 맞으면 머지(사용자) | 아직 | feature/stale-shared-engine-text, 정비 E5 둘째 — 0개 돈 테스트를 실패로 세고 공용 엔진의 낡은 글을 걷는다. 두 플러그인의 설치본이 바뀐다(판 둘 다 patch). 끝 33b15ac0c. 머지 앞 리뷰(qg)가 도는 중이다. #575 가 먼저 머지된 뒤 main 을 합쳐 테스트 셋을 맞춘다 — 그 전에는 전체 테스트를 돌리지 않는다 |
| #577 | t113 | 기다림 | 아직 | fix/plan-relative-paths, 새 계획과 기록에 전체 경로가 들어가지 않게 한다. spec-distill 의 설치본이 바뀐다(판 patch). 끝 041e2f14c(main e1d6b9a6e 까지 합침). 머지 앞 리뷰(qg)가 도는 중이다. #576 과 shared/docreview/references/reviewing-document.md · finishing.md 를, #573 과 spec-distill CHANGELOG 를 함께 고친다 — 뒤에 머지되는 쪽이 main 을 합친다 |
