---
type: roadmap-review
roadmap: docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/roadmap.md
epic: "-"
site: end
reviewed_base: 6fa65b2a23b763f2bb08e7c101c60fcdbdf7e381
reviewed_head: 43487532884143f7e51a6ff7db63702f077cde37
contract: 3
---

# roadmap · end 리뷰 기록

- qg 판정: qg: not-certified (scope-empty) · 막는 지적 0 · 선택 4 · 차등 새 실패 0 · e2e 안 함 · 43487532
- intent-critic: intent-critic — 질문 2개 묻지 않음(범위 모드)
- 보관 사본: qg-roadmap-end-2026-11-29
- 만든 것: P1 · docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/official-device-probe.md · PR #287 · c231dcfb8f4f2759eb9f2f77dfc1e52744e52fad
- 만든 것: F2 · docs/superpowers/specs/2026-11-15-chunk-approval-screen-design.md · PR #288 · 6691b73d86c3c72b3ab39751eea41bc406124fc0
- 만든 것: F3 · docs/superpowers/specs/2026-11-16-raw-source-canon-design.md · PR #299 · edc981c6a200e6bd34112785e33508a7cf03c421
- 만든 것: F3 · docs/superpowers/specs/2026-11-16-raw-source-canon-design.md · PR #303 · a679975026f8e517a8a4034f90b04dd83893243e
- 만든 것: F4 · docs/superpowers/specs/2026-11-15-front-stage-exit-design.md · PR #291 · 20c083ffdbc0b9f6fec86163ea39a8448a38cc5f
- 만든 것: F5 · docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md · PR #323 · 607ac54e2bbcac94301566299d829ac9454ba20b
- 만든 것: F5 · docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md · PR #332 · 2d164b9db9f6deea6a6c69b2dc8a0036c4818f83
- 만든 것: F5 · docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md · PR #335 · c077b0b2a46407e6664b842d4777a12f4438893e
- 만든 것: F5 · docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md · PR #339 · 35a232e125c56b639728ec5cd114c16ec7e5c23f
- 만든 것: F6 · docs/superpowers/specs/2026-11-15-rules-toward-official-design.md · PR #296 · 789bd9186195094c6a84cca226daa6c5beba3520
- 만든 것: F7 · docs/superpowers/specs/2026-11-18-official-switches-state-design.md · PR #301 · 51560ea5f561a27d8d268193234d03b098b19244
- 만든 것: F7 · docs/superpowers/specs/2026-11-18-official-switches-state-design.md · PR #347 · 6fa65b2a23b763f2bb08e7c101c60fcdbdf7e381

## 질문 1

- 정체: docs/superpowers/interview/2026-11-14-framing-interview-constraint-audit-brief-interview.md#D12#방향
- 의심하는 것: docs/superpowers/interview/2026-11-14-framing-interview-constraint-audit-brief-interview.md 의 D12(고른 라벨) 「이 일의 중심은 새 코어에 맞추기이고 원문 보존은 그 안의 한 갈래다 — 넘기는 곳 · 글 줄이기 · 가벼운 길 · 이름이 같은 무게로 간다」
- 질문: 이 로드맵의 중심으로 고르신 「새 코어에 맞추기」(D12) 가운데 넘기는 곳(작은 일도 리더로, D4)은 옆 로드맵 E5 로 넘어갔고, 사본 없애기 · 옛 인터뷰 기록 옮기기 · 원자료 찾는 모듈 합치기는 받는 곳이 「에픽 미정」이거나 받는 에픽의 범위 칸에 없습니다. 그런데 로드맵 끝 기록에는 만든 것만 적혀 있고 넘긴 것은 없습니다. 이대로 로드맵을 닫을까요, 아니면 닫기 전에 넘긴 것과 받는 곳을 끝 기록에 모으고 받는 쪽에 확인을 받을까요?
- 왜 묻나: 이대로 닫으면 넘긴 일을 챙기는 곳은 설계문서 여기저기의 미룸 표뿐입니다. 그러면 받는 쪽 범위에 없는 일(R5 칸에는 사본 없애기도 옛 기록 옮기기도 없습니다)은 아무도 맡지 않은 채 사라지고, 처음 고른 방향의 절반이 끝나지 않은 채로 남습니다.
- 근거의 종류: 다른 팀에서 봄 · 읽어서 봄
- 관찰:
  198 [다른 팀] - 범위: 한다: 새 형식을 기본으로 켜기(생성기 기본값 · 표 검사가 새 표를 읽기 · 옛 형식으로 만들 길), 「로드맵 잡기」 글의 켤 자리 넷(나누기 전에 원자료 파일 만들기 · 승인 화면에 지시 원문 범위 보이기 · 생성 호출의 형식 값 · 커밋 범위와 PR 파일 세기에 역할 문서 넷과 HANDBOOK.md 넣기), 나누지 않는 일을 리더로 넘기기(로드맵 없이 과제 폴더 하나로 받는 길과 보내는 쪽의 끝), 넘김 지시 파일을 읽으라는 문장 대신 첨부로 넘길지, 임시 레포에서 새 형식 로드맵 하나를 끝까지 걸어 보기 / 안 한다: 켜기 전 수리(E4), 옛 형식 로드맵을 새 형식으로 옮기기(R5)
  199 [다른 팀] - 의존: E1, E4
  208 [다른 팀] - 범위: 한다: 설계문서 지휘 기록 · 에픽 묶음 이전, 도는 로드맵 이전, 옛 장치 정리, 재측정 비교, 앞단 로드맵이 넘긴 저술 가이드(docs/plugin-authoring.md)를 팀 구조에 맞추기 / 안 한다: 새 기능 · 현황 · 감시 mod(만들지 않는다 — 사용자 2026-11-20 「R4는 일단 빼자」. 그 에픽의 번호는 이 에픽이 「하지 않기로 한 것」 으로 적는다)
  [읽음] docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/reviews/2026-11-29-roadmap-end.md:13 - 만든 것: P1 · docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/official-device-probe.md · PR #287 · c231dcfb8f4f2759eb9f2f77dfc1e52744e52fad
  [읽음] docs/superpowers/specs/2026-11-16-raw-source-canon-design.md:317 - 「사본이 없다」 는 이뤄지지 않는다 — `intent/original.md` 는 옮겨 적은 한 벌이고, 결과물의 첫 칸에 실린 원문도 한 벌이다. 앞의 것은 옆 로드맵의 검사가, 뒤의 것은 원문 대조 검사가 글자를 잰다.
  [읽음] docs/superpowers/specs/2026-11-16-raw-source-canon-design.md:340 | 앞단이 원자료를 의도 폴더의 원자료 파일에 직접 쓰기(사본 없애기) | 옆 로드맵의 형식이 앞단이 직접 쓴 줄을 받지 않는다. 사용자가 길 1 을 골랐다 | 옆 로드맵 R5(그쪽 설계 미룸 표에 같은 행이 있다) |
  [읽음] docs/superpowers/specs/2026-11-16-raw-source-canon-design.md:342 | 옆 로드맵의 생성기가 원자료 찾는 모듈을 가져다 쓰기 | 그 파일은 옆 로드맵의 예약이다. 어느 에픽이 할지는 사용자와 정한다 | 옆 로드맵(에픽 미정) |
  [읽음] docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md:445 - **옛 기록을 새 이름으로 옮기기** — 하지 않기로 했다. 옮기는 일은 옆 로드맵 R5 의 몫이다.
  [읽음] docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md:518 | D4 | 기각(옆 로드맵 E5) | 리더가 일을 받는 길이 없다 — 미룸 표. 넘김 글을 짧게 쓰는 것은 F4 가 했다 |
- qg 가 돌려준 상태: 묻지 않음
- 전에 한 답: 없음
- 질문 창에 띄운 글(사용자 요청대로 줄였다, 질문 전문과 왜 묻나는 앞 글로 보였다): 앞단 로드맵 끝 — 넘긴 일과 받는 곳을 끝 기록에 모으지 않고, 받는 쪽 확인도 받지 않은 채 이대로 로드맵을 닫을까요?
- 지휘자가 앞 글에 더한 사실: 상태 화면이 받는 곳 없는 미룸(F3 6행 · F5 9행 · F6 6행 · F7 6행)과 받드는 에픽 없는 발화(F3 2개 · F6 1개)를 경고한다는 것 · 앞 로드맵은 닫을 때 받는 곳 없던 14행에 받는 곳을 달았다는 것(PR #269) · 이 질문의 「잘못 골랐다」 는 닫기 전에 그 일을 한다는 뜻으로 받겠다고 한 것
- 답: 의도다
- 답 원문: -
- 답한 때: 2026-11-29 11:29

## 질문 2

- 정체: diff#docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/reviews/2026-11-25-F5-merged-pr332.md#빠진 기능
- 의심하는 것: diff 의 docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/reviews/2026-11-25-F5-merged-pr332.md(없음) 「- 지휘자가 앞 글에 더한 사실: 설계 「재지 못한 것」 절에 그 문장이 있다는 것과 로드맵 끝의 끝에서 끝 걷기가 아직 남아 있다는 것」
- 질문: 인터뷰를 둘로 나눈 까닭은 「각 역할을 나누기 때문에 각각에 대해서 더 잘 할 수 있게」였습니다. 이것을 실제 세션으로 확인하는 걷기는 PR #332 리뷰 때 「로드맵 끝에 남아 있다」고 알려 드렸고, 그 말을 듣고 「의도다」로 답하셨습니다. 그런데 로드맵 끝 리뷰 기록에도 이 리뷰의 근거에도 걷기 기록이 없습니다. 걷기 없이 로드맵을 닫을까요, 닫기 전에 작은 일 하나를 처음부터 끝까지 걸어 볼까요? 여기는 직접 확인해 보세요 — 작은 실제 일 하나를 /spec-distill:context-build 에서 /spec-distill:roadmap-draft 까지 따로 된 세션 둘로 돌려, 둘째 세션이 대화 없이 파일만으로 표를 짜는지 보세요.
- 왜 묻나: 걷지 않고 닫으면 나눈 두 단계가 실제로 나아졌는지 아무도 확인하지 않은 채 끝납니다. 앞 답이 「끝에 걷는다」는 전제에서 나왔다면 그 전제가 비게 됩니다.
- 근거의 종류: 읽어서 봄
- 관찰:
  [읽음] docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/reviews/2026-11-25-F5-merged-pr332.md:70 - 지휘자가 앞 글에 더한 사실: 설계 「재지 못한 것」 절에 그 문장이 있다는 것과 로드맵 끝의 끝에서 끝 걷기가 아직 남아 있다는 것
  [읽음] docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md:51 사용자가 나누는 까닭으로 말한 것은 하나다 — 「각 역할을 나누기 때문에 각각에 대해서 더 잘 할 수 있게」. 읽는 양이 주는 것과 세션을 끊을 수 있는 것은 목적이 아니라 따라오는 결과다.
  [읽음] docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md:453 - 모델이 새 글을 실제로 따르는지 — 두 단계를 세션을 띄워 끝까지 돌려 보지 않는다. 락은 글자와 펜스의 동작만 잰다.
- qg 가 돌려준 상태: 묻지 않음
- 전에 한 답: 의도다 · 2026-11-25 06:42 (질문은 2026-11-25 06:21 에 띄웠다) · 2026-11-25-F5-merged-pr332.md#3 · 근거가 달라짐
- 달라진 관찰:
  [읽음] docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-bri…
  이전 관찰: [읽음] docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md:451 - 모델이 새 글을 실제로 따르는지 — 두 단계를 세션을 띄워 끝까지 돌려 보지 않는다. 락은 글자와 펜스의 동작만 잰다.
  [읽음] docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/reviews/2026-11-29-roadmap-end.md:5 site: end
  [읽음] docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/reviews/2026-11-25-F5-merged-pr332.md:70 - 지휘자가 앞 글에 더한 사실: 설계 「재지 못한 것」 절에 그 문장이 있다는 것과 로드맵 끝의 끝에서 끝 걷기가 아직 남아 있다는 것
- 질문 창에 띄운 글(사용자 요청대로 줄였다, 질문 전문과 왜 묻나는 앞 글로 보였다): 앞단 로드맵 끝 — 나눈 두 단계를 실제 세션으로 걸어 보지 않은 채 로드맵을 닫을까요?
- 지휘자가 앞 글에 더한 사실: 2026-11-29 새벽에 스크립트 단으로 끝에서 끝을 걸었고(끊긴 곳 1 · 조건부) 그 기록은 리뷰를 보낸 뒤에 나와 리뷰가 보지 못했다는 것 · 그 걷기는 실제 세션에서 모델이 새 글을 따르는지와 둘째 세션이 파일만으로 표를 짜는지를 재지 못했다는 것 · 실제 걷기는 새 판을 읽는 새 세션에서만 된다는 것 · 이 질문의 「잘못 골랐다」 는 닫기 전에 그 일을 한다는 뜻으로 받겠다고 한 것
- 답: 의도다
- 답 원문: -
- 답한 때: 2026-11-29 11:29
