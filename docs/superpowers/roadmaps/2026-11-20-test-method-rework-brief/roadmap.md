---
type: roadmap
source_brief: docs/superpowers/interview/2026-11-20-test-method-rework-brief-interview.md
---

# 테스트 방식 재정비 — 로드맵

승인된 분해안의 에픽 지도다. 에픽마다 원본 brief · 이 로드맵 · 에픽 묶음을 넘긴다. 상태 칸은 없다 — 단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다. 단위는 로드맵 > 에픽(spec 하나) > plan(PR 하나) > task 다.

## 에픽

### E0 — 규칙 문서를 쥔 두 에픽의 머지 확인
- 의도: 규칙 문서를 쥔 다른 로드맵의 진행 중 에픽 둘이 해당 문서를 머지했는지 확인해 규칙 문서를 고치는 에픽을 열 수 있게 한다
- 범위: 한다: 지휘 로드맵과 앞단 로드맵의 경로 예약을 다시 보고, 규칙 문서(CLAUDE.md · docs/plugin-authoring.md · docs/superpowers/roadmaps/worker/)를 쥔 진행 중 에픽(인터뷰 때 확인한 것은 지휘 로드맵의 구현 중 에픽 R2 와 앞단 로드맵의 설계 중 에픽 F5)이 해당 문서를 머지했는지 사용자에게 확인해 결정 기록에 남기기, 같은 문서를 예약한 뒤의 일(리뷰 때 확인한 것은 앞단 로드맵 스위치 에픽 F7 의 둘째 계획과 지휘 로드맵의 대기 중 세션 담당자 에픽 E1)을 다시 세어 E2 에 알릴 상대로 넘기기 / 안 한다: 규칙 문서 고치기, 그 에픽들의 일, 뒤의 일을 기다리기
- 의존: 없음
- 완료: 결정 기록
- 묶음: 없음
- 경로 예약: 없음
- 발화: S29 · S31 · S32 · S33
- 항목: C24 · K12

### E1 — 스위트 시간 줄이기
- 의도: 전체 스위트와 머지 전 대조가 도는 시간을 줄인다
- 범위: 한다: 겹치지 않은 한 바퀴의 기준선 다시 재기(셸 · python · node), 어느 에픽도 쥐지 않은 느린 테스트 여덟 손보기, 스위트 안의 스위트 고치기, 머지 전 대조의 두 바퀴 구조 고치기(「이 레포만」 범위의 예외 — 플러그인 스크립트를 고치고 판을 올리며 새 실패와 원래 실패를 가르는 결과는 지킨다)와 지휘 로드맵에 알리기, 시간 숫자 목표 제안, 지휘 에픽 둘째 계획이 머지된 뒤 나머지 느린 넷 / 안 한다: 함께 돌리기와 닿는 테스트만 돌리기를 먼저 하기(겹치지 않은 한 바퀴를 다시 잰 뒤 시간 목표에 못 미치면 다시 정한다), 문구 테스트 정리
- 의존: 없음
- 브랜치: feature/suite-time-cut, feature/suite-check-one-round
- 묶음: E1.md
- 경로 예약: tools/suite/, plugins/spec-distill/scripts/merge_check.py, plugins/spec-distill/tests/test_merge_check.sh, plugins/spec-distill/.claude-plugin/plugin.json, plugins/spec-distill/CHANGELOG.md, plugins/quality-gates/tests/test_codex_backward_compat.sh, plugins/quality-gates/tests/codex-blessed-red.txt, plugins/quality-gates/tests/test_runtime_contract_invariance.sh, shared/tests/test_docreview_mutations.sh, shared/tests/test_docreview_state.sh, shared/tests/test_docreview_route.sh, shared/tests/test_docreview_advice.sh, shared/tests/test_copy_of_contract.sh, plugins/spec-distill/tests/test_finish_pr_merge.sh, plugins/spec-distill/tests/test_control_plane.sh, plugins/spec-distill/references/conducting.md

### E2 — 테스트 기준과 규칙 문서
- 의도: 맷 포콕 tdd skill 본문의 기준을 이 레포 문서에 옮겨 적고 안 맞는 항목을 고쳐 적어, 새 테스트가 지금 꼴로 쌓이는 길을 바꾼다
- 범위: 한다: (확인 블록 E0 가 닫힌 뒤에 연다 — 규칙 문서를 쥔 다른 로드맵의 진행 중 에픽 둘이 해당 문서를 머지한 뒤) 기준 옮겨 적기(고지 파일 포함), 「행동을 정하는 문장」을 가르는 구체 규칙, 「테스트할 자리를 미리 정한다」의 자리, 「망가뜨려 보기」 가볍게, 지운 것 기록의 자리와 꼴, 묶음 승인 절차, 보안 갈래 예외 적기, 값 대비 비용 · 꼭 필요한가 · 구조를 고칠 것인가를 가르는 기준 적기(E5 의 진단 표를 근거로), 앞단 에픽에 기준 알리기, 같은 규칙 문서를 예약한 뒤의 일에 알리기 / 안 한다: 플러그인의 계획 · 구현 안내 고치기, 교훈을 테스트로 남기는 규칙과 신중함 규칙 고치기, 있는 테스트 지우기
- 의존: E0, E5
- 브랜치: feature/test-criteria-rules
- 묶음: E2.md
- 경로 예약: docs/plugin-authoring.md, CLAUDE.md, docs/superpowers/roadmaps/worker/

### E3 — 문구 확인을 대신 지킬 장치
- 의도: 문구 확인을 걷은 자리를 무엇이 지킬지 후보 다섯을 따져 정하고 고른 것을 쓸 수 있게 한다
- 범위: 한다: 후보 다섯(구조 확인 · 코드 조각 실행 · 가짜 응답 · 실제 모델 평가 · 리뷰) 견주기, 공식 평가 기능의 비용과 문턱, 고른 장치의 첫 적용 / 안 한다: 있는 테스트의 대량 전환
- 의존: E2
- 브랜치: feature/prose-guard-devices
- 묶음: E3.md
- 경로 예약: plugins/quality-gates/tests/harness/, shared/tests/

### E4 — 있는 테스트 정리
- 의도: 새 기준으로 있는 테스트를 가르고 지우거나 합치거나 바꿔 테스트 양과 문구 수정 때의 깨짐, 값에 견줘 비싼 테스트가 쓰는 시간을 줄인다
- 범위: 한다: 교차 참조까지 본 판정, 묶음(갈래 · 플러그인별) 단위 승인, 지운 것 기록, 네 갈래 밖 테스트를 같은 기준으로, 판정 뒤 이력 주석 덜기, 지우는 테스트를 이름으로 부르는 규칙 문서 고치기, 앞단 에픽과의 앞뒤 정하기, 값 대비 비용과 필요성 판정에 따라 줄이기 · 합치기, 테스트 쪽 구조 고치기(준비 함께 쓰기 · 나누기 · 더 싼 확인으로 내리기), E1 이 넘긴 느린 넷 · python 테스트 묶음 · 문서 리뷰 엔진 케이스를 준비물 단위로 고치기 / 안 한다: 보안 갈래의 글자 확인 지우기, 머지 전 대조의 구조(E1 의 일)
- 의존: E2, E3
- 브랜치: feature/test-prune-team-repo, feature/test-prune-docreview, feature/test-prune-conductor-state, feature/test-prune-spec-distill, feature/test-prune-qg, feature/test-prune-qg-b, feature/test-prune-spec-distill-b, feature/test-prune-spec-distill-c, feature/test-prune-shared, feature/test-prune-shared-docreview, feature/test-prune-audit-init
- 묶음: E4.md
- 경로 예약: plugins/spec-distill/tests/, plugins/quality-gates/tests/, plugins/plugin-audit/tests/, plugins/project-init/tests/, shared/tests/, docs/removed-tests.md, docs/testing.md

### E5 — 테스트 값 대비 비용 진단
- 의도: 있는 테스트마다 쓰는 시간과 지키는 것을 나란히 놓아, 값에 견줘 비싼 테스트 · 없어도 되는 테스트 · 구조를 고치면 나아질 테스트를 가려낼 근거를 만든다
- 범위: 한다: 테스트별 비용(E1 이 남긴 시간 기록) · 지키는 것 · 거짓 실패 위험 · 겹침 · 판정 후보(둠 · 줄임 · 합침 · 지움 · 구조를 고침) 표 만들기, 칸마다 가져온 방법과 출처 적기, 글을 지키는 테스트의 「지키는 것」 단위 정하기, 가장 비싼 것부터 훑는 순서 정하기, 판정 후보를 E2 · E4 에 넘기기 / 안 한다: 테스트 지우기 · 고치기, 규칙 문서 고치기, 기준 확정(E2 의 일)
- 의존: 없음
- 브랜치: feature/test-value-audit
- 묶음: E5.md
- 경로 예약: docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/test-value-audit.md, docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/test-value-audit/
- 흐름: 조사 — 표의 칸과 글을 지키는 테스트의 「지키는 것」 단위를 대화로 정하고, 가장 비싼 것부터 테스트 묶음별로 읽어 표를 채운 뒤, 다른 리뷰어의 표본 재독과 문서 비평을 거친다
- 산출물: docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/test-value-audit.md

## 지휘 절차

이 로드맵은 지휘자가 이끈다 — `/spec-distill:epic-conductor docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md`. 다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇는다. `DEVBREW_SPEC_DISTILL_DISABLE=1` 로 꺼 두면 spec-distill 전체(리뷰 · 상태 계산 포함)가 꺼진다 — 지휘자 없이 진행하려면 끄지 말고 지휘자를 부르지 않은 채 spec-distill 의 `references/conducting.md` 끝 절 「손으로 따르는 절차」 를 따른다.

- 사람 몫(brainstorming · spec 승인 · 계획의 설계에 없던 결정)은 지휘 세션이 한 번에 한 에픽씩 배경과 함께 묻는다.
- 실행 방식은 writing-plans 가 권하는 방식이고, 계획 검토는 계획에 설계에 없던 결정이 있을 때만 기다린다.
- 머지는 사용자가 한다.

## 결정 기록

줄 형식은 `- <블록> · <결정|머지> · <YYYY-MM-DD> · 「원문」` 이다. 인터뷰 뒤의 사용자 말은 새 S 번호 없이 원문 그대로 인용한다. 「머지」 줄은 PR 없이 로컬에서 머지한 에픽에만 적는다 — PR 로 머지한 에픽은 지휘자가 채운 PR 상태로 머지됨이 된다(squash · rebase 포함).

- E0 · 결정 · 2026-11-23 · 「E0(규칙 문서를 쥔 두 에픽의 머지 확인): 지휘 로드맵 R2(#305 · #312)와 앞단 로드맵 F5(#323)가 모두 머지됐습니다. E0를 닫고 E2(테스트 기준과 규칙 문서) 설계를 열까요?」 → 「닫는다 (권장)」
  - 확인한 것(2026-11-23 · 기본 브랜치 607ac54e · PR 기록으로 판정): 지휘 로드맵(2026-11-14-conductor-context-economy-brief) R2 의 브랜치 둘이 PR #305(2026-11-20) · #312(2026-11-21)로 머지됐다(`CLAUDE.md` · `docs/superpowers/roadmaps/worker/`). 앞단 로드맵(2026-11-14-framing-interview-constraint-audit-brief) F5 가 PR #323(2026-11-23)으로 머지됐다(`docs/plugin-authoring.md`).
  - 정정(2026-11-26): #323 은 F5 의 계획 넷 가운데 첫째였다 — F5 가 통째로 머지된 것이 아니다. E0 가 확인하려던 규칙 문서(`docs/plugin-authoring.md`)는 #323 에 들어 있어 E0 를 닫은 판단은 그대로다. F5 의 남은 계획과의 겹침은 알림 글(`test-criteria-notice.md`)의 받는 쪽으로 다뤘다.
  - E2 가 알릴 상대(경로 예약을 다시 셈): 앞단 로드맵 F7 의 둘째 계획(`feature/switch-retirement` — 브랜치 전 · `CLAUDE.md` · `docs/plugin-authoring.md`) · 지휘 로드맵 R5(`feature/conductor-migration` — 브랜치 전 · `CLAUDE.md` · `docs/plugin-authoring.md`). 지휘 로드맵 E1(세션 담당자)은 PR #322 로 머지돼 알릴 상대에서 빠진다.

## 재분해 이력

### 2026-11-20 · 처음 로드맵
- 원문:
  - 「승인」
  - 「승인 — 확인 블록 E0 를 더한다 (권장)」
  - 「고친다 — 앞의 둘만 기다린다 (권장)」

### 2026-11-22 · 값 대비 비용 진단 에픽 E5 를 더하고 E2 · E4 가 그 진단을 받게 넓힌다
- 바뀜: 바뀐 에픽 E2 · E4 · 새 에픽 E5 「나는 속도 말고도 test가 지금 최적인지 아님 덕지덕지 붙어 있는건지 최적화를 목표로 잡고 싶어」 · 「값 대비 비용이 제일 거슬려 그리고 꼭 필요한 테스트인지 테스트쪽 리팩토링하면 더 좋아질지 등도」 · 「진단 에픽을 지금 열고 E2·E4도 넓힌다 (권장)」 · 「이거도 방법론이 있는지 탐색 시켜보고」 · 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「나는 속도 말고도 test가 지금 최적인지 아님 덕지덕지 붙어 있는건지 최적화를 목표로 잡고 싶어」
  - 「값 대비 비용이 제일 거슬려 그리고 꼭 필요한 테스트인지 테스트쪽 리팩토링하면 더 좋아질지 등도」
  - 「진단 에픽을 지금 열고 E2·E4도 넓힌다 (권장)」
  - 「이거도 방법론이 있는지 탐색 시켜보고」
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-22 · E4 가 E1 이 넘긴 느린 넷 · python 테스트 묶음 · 문서 리뷰 엔진 케이스를 준비물 단위로 받는다 — 겹치지 않은 한 바퀴가 71.5분으로 나와 목표 1시간 30분을 넘었고, E1 은 계획 2(머지 전 대조를 한 바퀴로)의 둘째 브랜치를 연다
- 바뀜: 바뀐 에픽 E4 「1시간 30분 그대로 (권장)」 · 「E4에서 준비물 단위로 (권장)」 · 「테스트 구조 고치기를 E4로 (권장)」 · 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「1시간 30분 그대로 (권장)」
  - 「E4에서 준비물 단위로 (권장)」
  - 「테스트 구조 고치기를 E4로 (권장)」
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-26 · E4 의 경로 예약에 E2 가 만든 지운 것 기록(docs/removed-tests.md)과 기준 문서(docs/testing.md)를 더한다 — E4 가 테스트를 지우며 고칠 자리다
- 바뀜: 바뀐 에픽 E4 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-11-26 · E4 의 브랜치를 PR 여섯의 브랜치 여섯으로 나눈다 — 설계(docs/superpowers/specs/2026-11-26-test-prune-design.md §1)가 준비물 단위 PR 셋과 플러그인 단위 정리 PR 셋으로 나눴다
- 바뀜: 바뀐 에픽 E4 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

### 2026-12-06 · E4 의 브랜치 칸을 실제로 머지된 PR 열하나의 브랜치로 맞춘다 — PR 6 을 셋으로 나누고 qg · spec-distill 정리를 더 나눠 만들지 않은 feature/test-prune-rest 가 남아 있었다
- 바뀜: 바뀐 에픽 E4 「이대로 다시 나눈다 (권장)」
- 원문:
  - 「이대로 다시 나눈다 (권장)」

## 위험 번호표

번호는 brief §5 위험 줄마다 박힌 번호(`- 위험 K<n> — …`)다. 박은 번호는 그 위험의 정체다 — 지운 위험의 번호는 다시 쓰지 않는다. 번호가 박히지 않은 옛 brief 만 숨은 가정 · 실패 양식 · 리뷰 참고 순으로 줄 순서대로 번호를 달고, 그렇게 매겼다고 알린다. 오른쪽은 brief 원문 그대로다.

- K1 — 위험 — 숨은 가정: 글자를 확인하는 테스트는 구현에 묶인 테스트이고 글자만 바꾼 수정은 동작을 바꾸지 않는다 — 이 레포의 제품은 모델이 읽는 글이라 글자가 곧 동작일 수 있다(조사 7 · «sclar-prompt-format») · 대응: 행동을 정하는 문장은 글자로 지킨다(C8)
- K2 — 위험 — 숨은 가정: 지워서 생기는 손실은 드러난다 — 스위트와 머지 전 대조가 지운 테스트를 보지 못한다(조사 7) · 대응: 지운 것 기록(C7) [RC38 → OQ15]
- K3 — 위험 — 숨은 가정: 「무엇을 지키는지」의 근거가 테스트 안에 남아 있다 — 이력 주석이 그 근거인데 덜어 낼 몫이기도 하다(조사 7) · 대응: 판정 뒤에 던다(C13) [RC35 → OQ13]
- K4 — 위험 — 숨은 가정: 「망가뜨려 보기」 규칙은 정리 과정에 중립이다 — 고쳐 쓰기에만 비용을 매겨 정리가 지우기로 쏠린다(조사 7) · 대응: 그 규칙을 가볍게(C10) [RC10 → OQ21]
- K5 — 위험 — 숨은 가정: 레포 문서의 규칙만 고치면 계획이 테스트를 통째로 싣는 꼴이 바뀐다 — 계획 agent 가 서로 반대되는 두 지시를 받고 실제로 읽히는 쪽은 바깥 skill 본문이다(조사 7) · 대응: 닿는 데까지만(C3) [RC13 → OQ7]
- K6 — 위험 — 실패 양식: 보안 락이 문구 확인으로 분류돼 지워지거나 느슨해진다 — 판정 단위가 파일이고 한 파일에 문구 단언과 보안 단언이 섞여 있을 때(조사 7) · 대응: 보안 갈래 예외(C6) [RC36 → OQ14]
- K7 — 위험 — 실패 양식: 테스트 하나를 지우면 그것에 기대는 테스트가 깨지거나 조용히 공허해진다 — 의존 · 규칙 문서의 인용 · 실패 원장 · 지키는 문서 선언(조사 1 · 7 · 8) · 대응: 교차 참조까지 본 판정과 묶음 단위(C4 · C12) [RC20 → OQ10]
- K8 — 위험 — 실패 양식: 테스트 수와 줄 수는 크게 줄었는데 스위트 시간은 그대로다 — 문구 테스트는 대부분 2초 안에 끝난다(조사 9 · 10) · 대응: 시간을 삭제와 따로 잡고 먼저 간다(C2 · C4) [RC17 → OQ17]
- K9 — 위험 — 실패 양식: 대신 지킬 장치가 종이 위에만 있다 — 실제 모델 평가는 비용과 흔들림 때문에 머지마다 돌지 않을 수 있다(조사 7 · «cc-plugin-evals») · 대응: 후보 다섯을 설계가 비용 · 문턱과 함께 따진다(C23)
- K10 — 위험 — 실패 양식: 기준이 떠내려간다 — 바깥 skill 이 바뀌면 판정 기준이 모르는 사이에 바뀐다(조사 7) · 대응: 옮겨 적는다(C5)
- K11 — 위험 — 실패 양식: 판정 피로 — 404개를 가르는 동안 기준이 느슨해지고 승인이 도장 찍기가 된다(조사 7) · 대응: 묶음 단위 승인(C12), 묶음의 크기는 설계가 정한다
- K12 — 위험 — 실패 양식: 진행 중 에픽과 부딪친다 — 느린 넷은 지휘 에픽의 둘째 계획이 고치고 있고 규칙 문서는 진행 중인 두 에픽이 쥐고 있고 같은 문서를 예약한 일이 둘 더 있으며(앞의 둘이 머지될 때 시작한다), 그 사실을 읽은 문서 둘은 다른 작업 사본의 머지 전 초안이다(조사 11) · 대응: 안 겹치는 것부터(C16), 알리기(C17 · C18), 규칙 문서 에픽은 진행 중인 둘이 머지한 뒤에 열고 뒤의 둘에는 알린다(C24) [RC47 → OQ17]
- K13 — 위험 — 숨은 가정: 잰 시간이 스위트 전체를 대표한다 — 셸 310개 가운데 220개만 봤고 python 묶음은 못 봤으며 관찰 내내 스위트가 겹쳐 돌았다(조사 10 · 15) · 대응: 설계의 첫 일로 겹치지 않은 한 바퀴를 다시 잰다(OQ23) [RC1 → OQ23]
