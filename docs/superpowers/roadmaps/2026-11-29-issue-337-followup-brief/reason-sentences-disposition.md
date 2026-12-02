# 이유 문장 열넷 — 처분 표

- 로드맵: 같은 폴더 `roadmap.md` 의 에픽 E4(결정)
- 처분: **열넷 모두 둔다.** 이 로드맵은 그 문장도, 그 문장을 무는 시험 확인도 고치지 않는다(사용자 결정 2026-12-01 — `roadmap.md` 의 `## 결정 기록`).
- 줄 번호의 기준: 기본 브랜치 `616f31e65`(2026-12-01). 열린 PR 이 같은 파일을 고치고 있어 머지 뒤에는 줄 번호가 움직인다 — 찾을 때는 문장 글자로 찾는다.

## 무엇인가

- 앞단 로드맵의 글 줄이기 계획(`docs/superpowers/plans/2026-11-20-front-stage-restructure-plan3.md`)은 skill 글에서 지시를 받치지 않는 이유 설명을 걷었다.
- 시험이 글자 그대로 무는 문장 열넷은 손대지 않고 남겼다. 고치면 그 시험의 확인을 지워야 하고, 확인을 지우는 일은 `docs/testing.md` 의 표와 사용자 승인이 먼저이기 때문이다.
- 그 계획은 설계문서(`docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md`)의 미룸 표에 이 열넷을 이슈 #337 로 넘겼다.
- 테스트 정리 설계(`docs/superpowers/specs/2026-11-26-test-prune-design.md` 4절)는 열넷을 무는 확인을 자기 판정 표에서 빼고 이슈 #337 쪽의 처분을 기다린다.

## 왜 두는가

- 그 계획이 시험과 상관없이 내린 판정에서 열넷 가운데 열셋은 「남김」 이다 — 아홉은 이유 구절이 지시가 닿는 범위를 정하고, 넷은 지시가 이유 문장 안에 들어 있다.
- 「걷음」 판정은 하나(아래 9번)뿐이다. 그 문장은 비밀값을 가리는 문단 안에 있고, 무는 확인 가운데 하나는 「seed 에도 가린 글만 간다」 는 보장을 문다. `docs/testing.md` 의 보안 갈래는 애매하면 둔다.
- 이 일의 목적은 글을 더 줄이는 것이 아니라 이슈 #337 의 이 줄을 닫고 테스트 정리 로드맵에 답을 주는 것이다(사용자 확인 2026-12-01).

## 표

경로는 `plugins/spec-distill/` 아래다(10번의 시험만 `plugins/quality-gates/` 아래). 「앞 판정」 은 글 줄이기 계획이 PR #335 본문 초안에 적은 처분이다.

| # | 문장이 있는 자리 | 문장(찾을 글자) | 무는 시험 줄 | 앞 판정 | 처분 |
|---|---|---|---|---|---|
| 1 | `skills/context-build/SKILL.md:209` | 되묻기는 직전 답에 기대므로 묶지 않는다 | `tests/test_open_research.sh:68` | 남김 — 지시가 섞임 | 둔다 |
| 2 | `skills/context-build/references/finishing.md:108` | 원문 보존은 \*\*관례가 아니라 요구\*\*입니다 | `tests/test_conducting_interview_stage.sh:1119` | 남김 — 범위 | 둔다 |
| 3 | `skills/context-build/references/finishing.md:145–146` | 상한 도달 · 판정 상한 도달 · 포화 판정 · 사용자 종료 · 모델 판단으로 건너뜀 줄이 사건 순간 거기 쌓였습니다 | `tests/test_saturation_reference.sh:197`(이유 구절) · `:121`(같은 문장의 지시 앞부분) | 남김 — 범위 | 둔다 |
| 4 | `skills/context-build/references/finishing.md:243` | 세션을 넘겨 따로 부른 리뷰는 끝난 결과물이라 고치지 않는다 | `tests/test_first_cell_finishing.sh:106` · `:154` · `:155` | 남김 — 지시가 섞임 | 둔다 |
| 5 | `skills/context-build/references/finishing.md:431` | 줄만 지우고 audit 을 그대로 두면 그 skill 의 진입 게이트가 옛 audit 으로 구조 게이트를 돌려 나눈 일은 다시 막힌다 | `tests/test_end_gates.sh:222` | 남김 — 범위 | 둔다 |
| 6 | `skills/context-build/references/finishing.md:434` | 줄 하나만 지우면 남은 줄 때문에 진입 게이트가 다시 막는다 | `tests/test_end_gates.sh:224` | 남김 — 범위 | 둔다 |
| 7 | `skills/context-build/references/finishing.md:437` | 이 질문은 B-A 가 표지를 푼 뒤라 질문 재료 펜스를 돌리지 않고 | `tests/test_end_gates.sh:233` | 남김 — 지시가 섞임 | 둔다 |
| 8 | `skills/context-build/references/finishing.md:501` · `skills/intent-sync/SKILL.md:1069` · `skills/reviewing-brief/SKILL.md:740` | 렌더 첫 줄의 끝 문구(이상 없음 · 경고 없음 · 경고 K개)는 문서 리뷰 엔진 몫의 결론이다 | `tests/test_plain_gate_templates.sh:134`(글자를 정하는 줄) · `:136`–`:138` · `:142`(세 파일에 한 번씩 있는지 세는 줄) | 남김 — 범위 | 둔다 |
| 9 | `skills/intent-sync/SKILL.md:251` | seed 는 긴 초안을 깎아 만들고 긴 초안도 가린 글로 쓰므로 seed 에도 가린 글만 간다 | `tests/test_framing_raw_source.sh:147`(이유 구절) · `:145` · `:219`(「seed 에도 가린 글만 간다」 보장과 그 변이) | 걷음 | 둔다 — 비밀값 가리기 문단 |
| 10 | `skills/intent-sync/SKILL.md:331` | (does not — cannot 이 아닙니다. | `plugins/quality-gates/tests/test_governance_no_capability_caps.sh:344` | 남김 — 범위 | 둔다 |
| 11 | `skills/intent-sync/SKILL.md:607` | 않으면 매 라운드 같은 자리에서 막힙니다 | `tests/test_framing_raw_source.sh:36–44`(문단을 통째로 박은 핀) · `:143–144` | 남김 — 범위 | 둔다 |
| 12 | `skills/intent-sync/SKILL.md:1114` | 경고가 없을 때의 두 문구는 \*\*채널을 실제로 읽었다는 주장\*\*이라 읽지 않은 채 쓰지 않습니다 | `tests/test_plain_gate_templates.sh:156` · `:46` | 남김 — 지시가 섞임 | 둔다 |
| 13 | `skills/intent-sync/SKILL.md:1131` | 컨텍스트 쌓기가 seed 로 시작한 줄 몰라 원자료(framing 기록의 원문 절과 질문 전체 절)가 brief §6 의 첫 칸에 실리지 않습니다 | `tests/test_interview_raw_source_entry.sh:177` | 남김 — 범위 | 둔다 |
| 14 | `skills/intent-sync/SKILL.md:1148` | 판결을 찾지 못한 사건은 … 「다른 다음 단계」 행으로 질문의 경고 줄에도 오기 때문이다 | `tests/test_request_framing_open.sh:124` · `:144` | 남김 — 범위 | 둔다 |

- 결과물이 「무는 줄을 찾지 못했다」 고 적은 하나는 9번이다 — 위 줄에서 찾았다.
- 3번은 이유 구절도 물린다(`:197`). 앞 조사는 지시 앞부분(`:121`)만 물린다고 읽었다.

## 테스트 정리 로드맵에 알리는 것

- 이 로드맵은 열넷의 문장도, 위 「무는 시험 줄」 의 확인도 고치지 않는다.
- 그 확인들을 판정 표 밖으로 빼 둘 이유가 없어졌다. 그 로드맵의 판정 표에서 어떻게 할지는 그 로드맵이 정한다.
- 9번의 확인 가운데 `:145` · `:219` 는 비밀값 가리기 보장을 문다 — 보안 갈래인지는 그 로드맵이 판정한다.

## 이 표가 낡는 때

- 같은 파일을 고치는 열린 PR(2026-12-01 기준 #362 · #363 · #368 · #369)이 머지되면 줄 번호가 움직인다.
- 열넷 가운데 어느 문장을 고치거나 걷는 일이 뒤에 생기면 그 일이 무는 확인의 승인 표를 따로 받는다 — 이 표는 그 승인을 대신하지 않는다.
