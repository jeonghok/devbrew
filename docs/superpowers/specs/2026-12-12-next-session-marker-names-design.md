# 다음 세션 줄 표지를 지금 갈래 이름으로 — 짧은 설계

이슈 #381.

## 무엇 · 왜

spec-distill 의 이어 가는 게이트는 선택지 셋(「이어서 …」 · 「수정 필요」 · 「멈춤」)과 기타 칸 「`/new` 후」 로 바뀌었다. 그런데 다음 세션 줄을 싣는 블록의 표지는 아직 `**다음 세션 줄 — ①/② 공통**` 이다. 지금 ①/② 는 선택지 번호가 아니므로 표지가 가리키는 대상이 없다. 표지를 지금 갈래 이름으로 바꾼다.

## 목표

- 표지를 `**다음 세션 줄 — 이어서 · /new 후 공통**` 으로 바꾼다. 세 채택자가 같은 표지를 쓴다.
  - 세 채택자의 첫 선택지(「이어서 컨텍스트 쌓기」 · 「확정하고 이어서 brainstorming」 · 「승인 — 이어서 계획 작성」)에는 모두 「이어서」 가 들어 있다.
- 표지를 가리키는 정본 문장과 표지를 무는 테스트를 같은 PR 에서 옮긴다.

## 하지 않는 것

- 옛 설계 · 계획 · 인터뷰 기록(`docs/`)과 CHANGELOG 의 지난 항목. 그때의 기록이다.
- finishing.md 의 「나눈 일 ①/②/③」. 선택지 셋의 자리를 가리키는 말이라 지금도 맞다.
- 표지 블록의 내용(다음 세션 줄 자체)과 게이트 동작. 바뀌는 것은 표지 글자뿐이다.

## 접근

- **A(고름)**: 이슈 제안대로 `이어서 · /new 후 공통`.
  - 이 한 줄을 두 갈래가 함께 쓴다는 것을 표지만 봐도 안다.
  - finishing.md 가 이미 쓰는 「확정하고 이어서 …」 · 「/new 후」 공통이라는 표현과도 맞다.
- **B**: `**다음 세션 줄**` 만.
  - 다시 낡을 일은 없다.
  - 두 갈래가 함께 쓴다는 정보가 표지에서 빠진다.
- 사용자는 A 를 골랐다(2026-12-12).

## 바꿀 자리 (origin/main 959cee9ae 기준)

- 표지 블록
  - `plugins/spec-distill/skills/intent-sync/SKILL.md`
  - `plugins/spec-distill/skills/context-build/references/finishing.md`
  - `plugins/spec-distill/skills/spec-review/SKILL.md`
- 정본 `plugins/spec-distill/references/proceed-gate.md`: 표지 리터럴이 든 두 문장
- 표지를 무는 테스트
  - `test_conducting_interview_stage.sh`
  - `test_end_gates.sh`
  - `test_model_routing_docs.py`
  - `test_next_session_command.sh`
  - `test_plain_gate_templates.sh`
  - `test_review_handoff_order.sh`(줄 앞 고정 정규식 하나, 주석 하나)
  - `test_seed_at_path_handoff.sh`(정본 문장을 확인한다)
- 판 올림: spec-distill 12.17.1 → 12.17.2, CHANGELOG 한 줄

## 만드는 사람에게 맡기는 것

- `test_stage_prose_trim.sh` 의 roadmap-draft 부재 락(`분해된 일 ①/② 공통`)은 다른 파일의 옛 제목을 지키는 락이다. 그대로 둘지는 만드는 사람이 확인한다.
- 옛 표지가 플러그인 표면에 다시 들어오지 않게 막는 부재 락을 새로 더하지 않는다. 문구 락을 새로 더하지 않는다는 레포 방침을 따른다.
- 확인: 옛 표지 리터럴이 `plugins/` 에서 CHANGELOG 를 빼고 0건이어야 한다. 바꾼 테스트를 돌려 GREEN 이어야 한다. 표지 하나를 되돌려 RED 가 나는지 양성 대조한다.
