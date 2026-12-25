---
type: context-audit
payload: 2026-12-23-epic-context-carryover-brief-context.md
created_at: 2026-12-23
session_id: 5bf7d130-b925-4211-8dfb-7de6163ad4db
source: spec-distill context-build
---

# 에픽 설계에 앞선 맥락과 사용자 의도 이어 가기 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

- floor:root_problem — closed — 원문의 「활용 안되거나 망각되는경우가 있음」 · 「brainstorming 진입 시 더 못보는거 같음」 (@S1)
- floor:landscape — closed — 바깥 방식 셋만 가져오기로 처분 (@S9)
- floor:skepticism — closed — ST1 판정 보완 (@S13)
- floor:blind_spot — closed — 위험 열을 모두 설계 조건으로 받음 (@S8)
- floor:open_questions — closed — 열린 질문을 설계로 넘기기로 확인 (@S14)
- derived:later_words_lifecycle — closed — 로드맵 뒤에 한 말을 적는 자리 · 재분해를 견디기 · 받는 에픽이 읽었다는 확인; (@S6)
- derived:read_to_use — closed — 읽은 것이 첫 메시지에 쓰였는지 무엇으로 언제 확인하나 — 있는 확인 장치는 모두 설계문서 뒤에 돈다; (@S7)
- derived:superseded_words — closed — 같은 주제에 앞뒤로 다른 말이 있을 때 무엇이 유효한지 — 원문을 더 옮기면 바뀐 말이 되살아날 수 있다; (@S5) (재개방 1회 — 승인으로 좁아진 범위에서 나중 말 규칙이 원래 말 규칙과 반대 답을 낸다)
- derived:overlap_and_order — closed — 같은 파일을 고치는 다른 일(single-spec-conductor · conductor-epic-briefing · 지휘 맥락 경제 E5)과의 경계와 순서; (@S12)
- derived:backfill — closed — 되채우기 대상 로드맵 · 에픽, 훑을 원천, 채운 것의 확인; (@S11)
- derived:recurrence_check — closed — 무엇이 관측되면 고쳐진 것인가; (@S3)
- derived:internal_research — closed — 레포 주장을 확인하고 처분한다; (@S15)

## 2. Budget

- 질문 라운드: 12 · agent dispatch: 8 · coverage-mapper 1 · codex 실호출: 3 (성공 0)
- 조사 호출 6/60 (장치별: 커버리지 1 · 맹점 1 · 반론 1 · 레포 조사 2 · 만든 조사 1 · 본체 직접 6)
- 포화 판정 1: 아직 — 빈 곳 6개
- 포화 판정 2: 아직 — 빈 곳 5개
- 포화 판정 2: 사용자 판단 포화(@S16) — 반복 빈 곳

## 3. Steelman 원문

#### ST1 — 하신 말의 목록을 지휘자가 스스로 뽑는 방향(S7)

- dispatch 입력: goal S1(원문) · 제약 S2–S9 와 의도 맞추기 답 · trigger 는 landscape 모순(«absence-bench» · «spec-path» · «claude-quote-first»)
- 전제 목록
P1 (goal 원문): 실패는 에픽 설계(brainstorming)에 들어갈 때 두드러진다.
P2 (orchestrator 도출): 실패는 두 갈래다 — 자료에 없어서 못 쓴 것과, 자료에 있고 읽었는데 안 쓴 것.
P3 (S7): 말마다 원문을 뽑고 쓴 자리를 적게 하면, 읽고도 안 쓰는 일이 준다.
P4 (orchestrator 도출): 지휘자가 스스로 뽑아도 빠지는 말이 받아들일 만큼 적다.
P5 (S3): 지난 사례로 다시 해 보면 이 방법이 충분한지 드러난다.
- builder 출력(verbatim):

~~~~~~~~
```yaml
case_for_alternative:
  statement: "대안 (b) — 그 에픽에 관해 사용자가 한 말의 목록은 스크립트가 원문 줄 그대로 번호를 붙여 전부 늘어놓는다. 지휘자는 줄마다 처분(쓴 자리 · 물을 것 · 다른 에픽 · 해당 없음과 이유)만 적는다. 첫 메시지 전에 스크립트가 처분 없는 줄을 센다. 다른 agent 는 두지 않는다."
  strongest: |
    goal 은 한 말이 「활용 안되거나 망각되는경우」 를 없애는 것이다. 지휘자가 목록까지 스스로 만들면, 목록에서 빠진 말은 처분 칸이 없어서 빠졌다는 사실조차 남지 않는다. 사용자가 S8 에서 받은 위험 「목록에 없는 것은 확인할 때도 안 보인다」 가 이것이고, 원안에는 이를 막는 장치가 없다.
    한 번에 뽑기는 실제로 샌다. 단일 추출 프롬프트의 재현율은 네 모델 평균 65.6% 였다(2602.06103). 2026년 모델인 GPT-5.4 도 물건 목록 만들기에서 정밀도 94.8% · 재현율 86.9% 였고, 저자들은 빠짐없이 모으기가 헛것을 피하기보다 어렵다고 적는다(2611.40039). 빠진 것을 나중에 찾는 일은 더 약하지만, 빈 자리를 표시해 주면 점수가 크게 오른다(Claude 3.7 Sonnet 66.9 → 83.3, 2506.11440). 줄마다 빈 처분 칸을 두는 것이 그 표시와 같은 꼴이다.
    레포에도 증거가 있다. E1 설계문서의 번호 대조 표는 S1 을 「반영 — Context / Why · G1 · G9」 한 행으로 닫았다. 그 S1 하나에 E1 묶음 §6 의 약 150줄(첫 요청 전문과 여섯 라운드의 답)이 들어 있다. 단위를 모델이나 지금 번호에 맡기면 표는 다 찼는데 어느 문장이 쓰였는지는 알 수 없다.
    비용도 작다. 묶음 §6 은 이미 기계가 읽는 문법이고(`brief_body.anchor_items`), 줄 범위 파서도 있다(`team_files.parse_ranges`). 사용자가 고르지 않은 「따로 확인하는 담당」 의 토큰은 들지 않는다.
case_for_current:
  strongest: |
    사용자가 지적한 E1 의 실패는 목록에서 빠진 것이 아니라 읽고도 안 쓴 것이다. 의도 기록에 따르면 지휘자는 보강된 E1 묶음 전체를 읽고 약 1분 반 뒤 첫 메시지를 냈고, 거기에는 「레퍼런스들도 반드시 찾도록 하고」(S6)가 있었다. 지적을 받은 뒤에는 바꿔 읽은 곳 둘과 좁아진 범위를 스스로 짚었다. 모자란 것은 능력이나 둘째 눈이 아니라, 답하기 전에 원문을 꺼내 견주는 행동이다. S7 은 바로 그 행동을 넣는다.
    Anthropic 지침은 긴 자료를 다룰 때 관련 부분을 먼저 인용하게 하라고 한다. 앞 턴의 말을 되풀이해 주면 여러 턴 대화의 점수도 오른다(GPT-4o: SHARDED 59.1 → SNOWBALL 65.3 · RECAP 76.6, 2505.06120).
    따로 띄운 agent 는 빠진 것을 더 잘 찾지 못한다. 2603.12123 v2 의 「중요한 누락」 검출률은 새 세션 19% · 같은 세션 20% · 맥락을 준 하위 agent 13% 다. Opus 5 지침은 「use a subagent to verify」 같은 지시를 빼라고 하고, 자기 일을 하위 agent 로 확인하지 말라는 예문을 준다. 이 근거는 원안보다 대안 (a) 를 친다. 인용과 자리 적기는 다시 확인하라는 지시가 아니라 산출물이다.
    새 스크립트 없이 바로 쓸 수 있고, 기계가 읽지 못하는 자리(자유 글인 `design-dialog.md` · 대화 중의 말)까지 같은 방법으로 덮는다. 줄을 모두 늘어놓는 일은 바꿔 읽기를 고치지 못하지만, 원문을 옮겨 적고 쓴 자리를 대는 일은 그 둘을 나란히 놓는다.
premise_refutation:
  hits: []
premise_list_challenge: |
  1. P4 는 반증되지 않았지만 입증되지도 않았다. 찾은 재현율 수치(65.6% · 86.9%)는 과학 · 공학 문서에서 항목을 뽑는 과제의 것이라, 표시가 붙은 사용자 원문을 옮기는 일에 그대로 옮길 수 없다. 그래서 hit 으로 내지 않았다. 다만 사용자가 S8 로 받은 위험과 정면으로 맞닿은 전제이므로, 기댈 것이 아니라 없앨 전제다. 목록을 스크립트가 만들면 기계가 읽는 자리에서는 P4 가 필요 없다.
  2. P3 도 시험된 적이 없다. 요구마다 상태를 적는 장부를 제안한 논문이 스스로 「The ledger remains a hypothesis」 라고 적는다(2608.09799). 효과를 아는 길은 P5 의 재현뿐이다.
  3. P5 는 조건이 빠졌다. 에이전트 점수는 한 번 돌린 값만으로 2.2–6.0%p 흔들린다(2602.07150, 코딩 벤치마크). 앞뒤를 한 번씩 견주면 우연과 갈리지 않는다. 「여러 번 돌리고, E1 설계를 시작한 때의 묶음으로, E1 말고 다른 사례도」 가 붙어야 한다.
  4. 빠진 전제 — 목록의 단위가 충분히 잘다. 지금 번호 S1 은 약 150줄을 한 번호로 묶는다. 「말마다」 를 번호마다로 읽으면 S7 을 지켜도 E1 같은 일이 통과한다.
  5. 빠진 전제 — 한 말이 있는 자리를 모두 안다. 묶음 §6 밖에도 `design-dialog.md` · 기계 상태의 「쌓인 기록」 · 열린 넘김이 있다. 어느 방법이든 읽은 자리와 못 읽은 자리를 함께 밝혀야 한다.
  6. P2 의 두 갈래에 셋째가 있다 — 썼지만 바꿔 읽은 것. 목록이나 빈칸 세기는 이것을 잡지 못한다. 처분 옆에 원문이 그대로 있어야 사람과 모델이 견줄 수 있다.
  7. 대안 (a) 를 내지 않은 이유: S7 에서 사용자가 고르지 않은 선택지 「따로 확인하는 담당도 둔다」 와 같다. 근거로 보아도 최선이 아니다.
recommendation: refined
refined_takes: |
  - 지휘자가 첫 메시지 전에 원문을 놓고 말마다 쓴 자리를 적는다(S7 그대로). 다른 agent 의 확인은 두지 않는다.
  - 원문을 바꿔 쓰지 않고 그대로 옆에 둔다.
  - 기계가 읽지 못하는 자리(`design-dialog.md` 같은 자유 글)는 지휘자가 직접 뽑고, 그렇게 뽑았다고 표시한다.
refined_drops: |
  - 「무엇이 목록에 드는가」 를 지휘자가 정하는 것. 묶음 §6(새 형식은 원자료 사본)처럼 기계가 읽는 자리는 스크립트가 줄 단위로 전부 늘어놓는다. 고른 답은 물은 것과 함께 싣는다(S8 ②).
  - 번호 단위의 처분(S1 한 행으로 약 150줄 닫기). 여러 줄을 줄 범위로 묶어 적는 것은 되지만, 범위를 합치면 원문 전체를 덮어야 한다.
  - 「빠진 것이 없는지 스스로 다시 확인하라」 는 문장. 처분 없는 줄은 스크립트가 센다.
  경계:
  - 스크립트는 처분이 없는 줄과 읽지 못한 자리만 알리고, 잘 반영했는지는 판정하지 않는다.
  - 처분 값에 「물을 것」 을 두어 과교정을 막는다(S8 ③).
  - 표는 파일에 두고 첫 메시지에는 싣지 않는다(S8 ④).
evidence:
  - url: "https://arxiv.org/html/2602.06103"
    supports: alternative
    claim: "문서 하나에서 항목을 모두 뽑는 과제에서 단일 추출 프롬프트의 재현율은 네 모델 평균 65.6% 다(Claude 3.7 Sonnet 0.703). 추출 4번 + 검증 4번이면 81.4% 다. 나열 단계는 모델이 아니라 정해진 중첩 반복문이 한다. 2025년 무렵 모델과 공학 문서의 수치다."
    touches: [P4]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2611.40039"
    supports: alternative
    claim: "GPT-5.4 가 물건 목록 만들기에서 정밀도 94.8% · 재현율 86.9% 였다. 「complete coverage appears harder than avoiding false positives.」 논문별로 나눠 처리하면 재현율이 대체로 오르지만 헛것도 는다. 과학 문헌 과제이고, 페이지 앞 10만 자만 읽었다."
    touches: [P4]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2506.11440v1"
    supports: alternative
    claim: "원본과 고친 본을 함께 줘도 빠진 것을 찾는 F1 은 최고 평균 71.2%, GitHub PR 영역은 최고 40.0% 다. 빠진 자리에 표시를 두면 Claude 3.7 Sonnet 평균이 66.9 → 83.3 으로 오른다. 2025년 모델이고, 더 새 모델의 점수는 찾지 못했다."
    touches: [P4]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2603.12123v2"
    supports: current
    claim: "심은 「중요한 누락」 오류의 검출률은 새 세션 19% · 같은 세션 20% · 맥락을 준 하위 agent 13% · 같은 세션 2회째 14% 다. 전체 F1 에서도 새 세션이 같은 세션 1회보다 유의하게 낫지 않다. 모델은 Claude Opus 4.6 하나이고, 새 세션 조건은 원문 없이 산출물만 받았으므로 원문과 대조하는 담당을 직접 잰 것은 아니다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    version: {used: "v2", latest: "v2"}
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5"
    supports: current
    claim: "Opus 5 에서는 「use a subagent to verify」 같은 확인 지시와 확인 단계를 더하는 옛 하니스 장치를 빼라고 한다. 예문은 「do not use subagents to verify or double-check your own work」 다. 따로 확인하는 담당과 「스스로 다시 확인하라」 는 문장을 겨냥한 말이고, 원문 인용이나 기계 목록을 빼라는 말은 아니다. Opus 5 전용 지침이다."
    touches: []
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices"
    supports: both
    claim: "긴 문서 과제에서는 과제를 하기 전에 관련 부분을 먼저 인용하게 하라고 한다(「Ground responses in quotes」). 같은 문서가 Opus 5 에서는 self-check 지시를 빼라고 한다."
    touches: [P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2505.06120v1"
    supports: current
    claim: "앞 턴의 말을 되풀이해 주면 여러 턴 대화의 성능이 오른다(GPT-4o: SHARDED 59.1 · SNOWBALL 65.3 · RECAP 76.6 · FULL 93.0). 한 번에 다 준 경우에는 못 미친다. 모델은 이른 턴의 가정에 기대고 가운데 턴을 놓친다."
    touches: [P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2608.09799v1"
    supports: both
    claim: "요구마다 정체 · 범위 · 상태를 적는 장부를 편집 전에 두라고 제안하지만 시험하지 않았다(「The ledger remains a hypothesis」). 직접 준 요구로 통과한 100묶음 가운데 35묶음이, 뜻이 같은 수정 이력으로 주면 하나 이상에서 실패한다."
    touches: [P3]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2602.07150v1"
    supports: both
    claim: "에이전트 벤치마크의 한 번 돌린 점수는 어느 실행을 고르느냐에 따라 2.2–6.0%p 달라지고 온도 0 에서도 흔들린다. 저자들은 과제마다 여러 번 돌리라고 한다. 코딩 벤치마크 수치다."
    touches: [P5]
    decides: []
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
repo_claims:
  - id: RC1
    path: "docs/superpowers/specs/2026-12-10-lookout-status-board-design.md"
    anchor: "| S1 | 반영 | Context / Why · G1 · G9 |"
    line: 526
    claim: "E1 설계문서의 번호 대조 표는 S1 전체를 한 행으로 닫는다. 어느 문장이 어디에 쓰였는지는 이 행에서 알 수 없다. 이 표는 사용자가 지적한 뒤에 쓰인 문서의 것이라, 첫 메시지 실패의 직접 증거가 아니라 단위가 굵다는 증거다."
    touches: [P3]
    decides: []
  - id: RC2
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md"
    anchor: "- **S1** 🗣 최초 요청(원자료 — framing 기록의 원문 절과 질문 전체 절):"
    line: 209
    claim: "S1 항목은 209행부터 359행까지다. 첫 요청 전문과 여섯 라운드의 질문 · 답이 번호 하나에 들어 있다. 같은 §6 의 S6 에 「레퍼런스들도 반드시 찾도록 하고」 가 있다."
    touches: [P2]
    decides: []
  - id: RC3
    path: "plugins/spec-distill/scripts/check_bundle_coverage.py"
    anchor: "def location_problem"
    line: 307
    claim: "「반영」 행은 가리킨 절 · AC · 제목이 설계문서에 있는지만 본다. 그 자리가 말에 실제로 답하는지는 보지 않는다. 이 함수를 부르는 대조는 설계문서를 입력으로 받으므로 첫 메시지 전에는 돌 수 없다."
    touches: [P3]
    decides: []
  - id: RC4
    path: "plugins/spec-distill/scripts/check_bundle_coverage.py"
    anchor: "def origin_notes"
    line: 491
    claim: "새 형식의 `## 원문 대조` 표도 적힌 행의 꼴과 근거 칸만 본다. 원자료와 견주지 않으므로 모델이 행으로 만들지 않은 원문 요소는 알림에 나오지 않는다. 뽑기를 모델에 맡기면 빠짐이 보이지 않는다는 문제가 새 형식에도 있다."
    touches: [P4]
    decides: []
  - id: RC5
    path: "plugins/spec-distill/scripts/brief_body.py"
    anchor: "def anchor_items"
    line: 584
    claim: "§6 본문을 S 번호 항목과 뒤따르는 줄로 가르는 함수가 이미 있다. 그 줄들을 늘어놓는 데 새 문법이 필요하지 않다."
    touches: []
    decides: []
  - id: RC6
    path: "plugins/spec-distill/scripts/team_files.py"
    anchor: "def parse_ranges"
    line: 40
    claim: "`12–30 · 41–44` 꼴의 줄 범위를 읽는 함수가 이미 있다. 처분을 줄 범위로 묶어 적고 합이 원문 전체를 덮는지 재는 데 쓸 수 있다. 덮는지 재는 함수는 이 파일의 읽은 범위(1–110행)에서 보지 못했다."
    touches: []
    decides: []
  - id: RC7
    path: "plugins/spec-distill/references/epic-handoff.md"
    anchor: "묶음의 모든 번호(확정 · 열린 질문 · 조사 · 위험 · 발화)를 번호째 설계의 입력으로 읽는다"
    line: 7
    claim: "모든 번호를 읽고 확정 항목을 다시 묻지 말라는 글이 이미 넘김 줄에 있다. 이 줄은 설계 · 리뷰 · 모델 등급 · PR 전 검사까지 한 문단에 담는다. 읽으라는 문장을 하나 더 두는 것만으로는 달라진다는 근거가 없다."
    touches: [P2]
    decides: []
  - id: RC8
    path: "plugins/spec-distill/references/conducting-resume.md"
    anchor: "#### 설계 대화 기록"
    line: 79
    claim: "`design-dialog.md` 는 사용자 말 원문 · 리더 제안 · 잰 값을 덧붙이는 글이고, 이 절은 줄 꼴을 정하지 않는다. 스크립트가 사용자 말만 골라 늘어놓을 수 없으므로 이 자리는 지휘자가 직접 뽑아야 한다."
    touches: [P4]
    decides: []
  - id: RC9
    path: "docs/superpowers/intent/2026-12-23-epic-context-carryover-intent.md"
    anchor: "E1 때 지휘자는 브레인스토밍 skill 을 부른 직후 채워진 E1 묶음 전체를 두 번에 나눠 읽었고"
    line: 61
    claim: "지휘자가 자료를 다 읽고 첫 메시지를 냈으며, 지적 뒤에는 바꿔 읽은 곳 둘과 좁아진 범위를 스스로 적었다는 기록이다. 모델이 쓴 메모이고 나는 그 세션의 대화 기록을 열어 보지 않았다."
    touches: [P2, P3]
    decides: []
```
~~~~~~~~

- 게이트-전 확인
  - 웹 근거 9: 부착 7 모두 확인. «single-extraction-recall» 의 81.4% 만 재현율로 확인하지 못했다(65.6% 는 확인)
  - 리포 주장 9: RC41–RC49 모두 확인, 부착 7
  - 전제 충돌 0건 — 재검토 사유 없음. 근거 18 중 부착 14 · 리포 주장 9 중 확인 9
- 사용자 선택: S13 — 보완(refined). 버림: 무엇이 목록에 드는지를 지휘자가 정하는 것 · 번호 하나로 원문 약 150줄을 한꺼번에 닫는 것 · 스스로 다시 확인하라는 문장

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-23) — web: enabled
- check_verbatim_coverage.py — 0 (2026-12-23)

## 5. 프로세스 로그

- round 1: b — 에픽 설명과 잇기 · 확인 방법 · 바뀐 말의 처리를 정했다
- round 2: b — 승인하면서 좁아진 범위는 원래 말을 따르기로 했다(앞 결정과의 충돌을 가른다)
- round 3: a · b — 남길 자리 · 읽고 쓰는 방법 · 위험 열 · 바깥 방식을 정했다
- round 4: b — 실패 기준 · 채울 대상 · 시작 순서를 정했다
- round 5: b — 반대 논거를 거쳐 목록을 스크립트가 만들도록 보완했다
- round 6: b — 열린 질문을 설계로 넘기고 레포 사실을 근거로 쓰기로 했다
- round 7: a — 첫 포화 판정의 빈 곳 여섯을 조사했다. 정한 답과 부딪히는 것이 없어 묻지 않았다
- round 8: b — 빈 곳이 되풀이돼 조사를 마치기로 했다
- round 9: b — 설계 하나로 가기로 했다
- round 10: b — 문서 리뷰의 지적 일곱을 고치기로 했다(올릴 자리 · 원격 공개 · 남기는 때 · 설계 도중 · 먼저 시작할 때 · 멈출 조건 · 시작 조건)
- round 11: b — 목록에서 빼는 때를 마지막 대조 뒤로 고치고, 마지막 절의 시작 조건을 맞추기로 했다
- round 12: b — qg 다시 짜기 E5 는 다시 열 때 채우고, 설계 중인 에픽의 말은 마지막 대조 뒤에만 빼기로 했다. 추가 리뷰 라운드는 열지 않는다
- 대체됨: 「설계를 시작하지 않은 에픽 11개」 → 설계문서 유무만 본 값이었다. qg 다시 짜기 E5 는 2026-12-21 에 설계 대화를 시작했다가 멈췄다(RC82)
- 대체됨: 하신 말을 원문으로 적는 절이 로드맵에 이미 있다(RC6) → 그 절은 결정 블록의 완료 신호 전용이라 보통 에픽의 말은 받지 않는다(RC23 · RC24) (조사 3)
- 대체됨: 맹점 조사의 「디자인 지적이 다시 생긴 일은 구현 쪽으로 보인다」 → 2026-12-09 밤 시안을 옮길 때이고 설계문서 첫 커밋은 12-10 22:40 이라 설계 단계다(design-dialog.md 492행 · 899c998cc)
- 대체됨: 앞 지휘자가 잰 「열린 질문 79줄 중 79줄이 묶음에 없다」 → 같은 잣대(줄 앞 40자)로는 구분 기호가 달라 모든 로드맵에서 전부 없음으로 나온다. 줄 수로 읽지 않고 「해결된 답이 빠졌는가」 로 다시 쟀다 (조사 5)
- 대체됨: 「옛 형식에는 진행 중에 한 말을 남길 자리가 없다」(R2) → 로드맵 파일에는 없지만 이 기계의 지휘 상태에 `쌓인 기록` 이 있다(RC35 · RC36) (조사 6)
- 확인 RC1 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#bundle_parts — 배정된 번호의 줄만 고르고 번호 없는 줄이 빠졌다고 알리지 않는다
- 확인 RC2 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#_merge_s6 — render_bundle 이 idx.s6 을 그대로 실어 brief 까지의 사용자 원문은 에픽마다 전부 실린다
- 확인 RC3 — 확인 — plugins/spec-distill/scripts/roadmap_write.py#cmd_update — 바뀐 · 새 에픽의 묶음만 다시 만들어 덮고 손으로 더한 절을 알리지 않는다. 바뀌지 않은 에픽은 그대로다
- 확인 RC4 — 확인 — plugins/spec-distill/references/conducting-step-3.md#### 3. 다음 일 고르기와 보내기 — 「열린 넘김」 은 걸음 7 과 roadmap-ontology 에만 있고, show 는 E3 의 받는 넘김 8개를 이미 낸다(직접 돌림)
- 확인 RC5 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md#- 받는 것: — 받는 넘김 8개 중 7개가 「문서 약속 넷 · 빈 칸 여섯」 한 줄에 줄어 있고 풀이는 E1 묶음 §7 에만 있다. 아키텍처 그림의 크기 · 설명 요구는 없다
- 확인 RC6 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md### 결정 기록 — 컨텍스트 쌓기 뒤의 말을 원문 그대로 적는 줄 꼴이 있다. 이 로드맵과 지휘 맥락 경제 로드맵은 0줄, 로드맵 11개 중 5개에만 줄이 있다
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#replace_epics — 에픽 절만 바꿔 결정 기록은 재분해를 견딘다
- 확인 RC8 — 확인 — plugins/spec-distill/references/conducting.md#지킬 순서 — 설계 대화에서 묶음과 원문을 다시 읽으라는 지시가 이미 있다
- 확인 RC9 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#want = bundle_ids(bundle_text) — 묶음 번호만 세고 설계문서가 있어야 돈다
- 확인 RC10 — 확인 — plugins/spec-distill/references/docreview-profiles/design-doc.md#정답의 출처는 설계문서 frontmatter — 묶음을 정답으로 삼아 설계문서 뒤에 돈다
- 확인 RC11 — 확인 — docs/superpowers/roadmaps/2026-12-23-single-spec-conductor/roadmap.md#### E1 — 걸음 3–7 지시서 · epic-handoff · redecompose · check_bundle_coverage · control_plane 을 예약했다
- 확인 RC12 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md#사용자는 먼저 「리뷰어도 세션으로 옮긴다」 를 골랐고(S10) — 뒤집힌 말의 풀이가 손으로 채운 줄에만 있다
- 확인 RC13 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md#역할 문서 넷 — 지휘 맥락 경제 로드맵이 2026-12-12 에 「leader 와 worker 만 남긴다」 로 줄여 채운 글이 낡았다
- 확인 RC14 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md### 보이기 — 첫 메시지 모양은 superpowers 의 것을 따른다
- 확인 RC15 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E5 — 새 형식을 켜는 일은 E5, 도는 로드맵 옮기기는 R5. 로드맵 11개에 layout 0개. E6 은 옛 형식의 지휘 걸음을 하지 않는다
- 확인 RC16 — 확인 — plugins/spec-distill/references/conducting-resume.md##### 설계 대화 기록 — design-dialog.md 는 그 에픽 설계문서의 입력으로만 적혀 있다(플러그인 전체에서 세 줄)
- 확인 RC17 — 확인 — docs/superpowers/roadmaps/2026-12-23-skill-size-compaction-brief/roadmap.md#막힘 — — E2–E6 이 다른 로드맵의 머지를 기다린다
- 확인 RC18 — 확인 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md#### 3. 미룬 것 모으고 정하기 — 브랜치 feature/single-spec-conductor 에만 있는 파일이다. 설계문서의 미룸 표만 모으고 머지 준비 전과 로드맵 끝에 확인한다. 설계를 시작할 때 읽기 · 대화에서 한 말의 원문 남기기는 없다
- 확인 RC19 — 확인 — docs/superpowers/intent/2026-12-23-conductor-epic-briefing-intent.md#Q1 — 브랜치 feature/conductor-epic-briefing 에만 있는 파일이다. 설계 질문 전에 설명만 보내고 기다리며, 설명에 「이미 정해진 것」 과 「사용자가 정할 것」 이 들어간다
- 확인 RC23 — 확인 — plugins/spec-distill/scripts/roadmap_model.py#결정 기록: %s 는 %s 블록이라 — 로드맵 사본에 줄을 넣어 parse_roadmap 을 돌렸다. 보통 에픽(E3)의 `결정` 줄은 「bundle 블록이라 기록을 받지 않는다」 오류, 새 종류 `말` 도 형식 오류다. `머지` 줄만 통과하는데 그 줄은 PR 없이 머지했다는 뜻이다. 오류가 있으면 extract_rows 가 멈춰 재분해를 못 한다
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#결정 기록 %s %s — `결정` 줄은 결정 블록을 「끝남」 으로 만드는 완료 신호다. 지금 있는 11줄도 모두 결정 블록의 것이다
- 확인 RC25 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#BUNDLE_FORMAT — 묶음 틀은 §0–§7 이고 결정 기록 · 재분해 이력을 싣는 칸이 없다. 옛 형식 넘김 줄은 묶음만 첨부한다
- 확인 RC26 — 확인 — plugins/spec-distill/references/roadmap-ontology.md#로드맵 — 갱신은 로드맵 수정 PR 로 — 결정 기록은 로드맵 수정 PR 로 고치고 머지는 사용자가 한다. 에픽 worktree 는 origin/HEAD 에서 만들어 머지 전에는 그 말이 안 보인다
- 확인 RC27 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md### 8. 결과물에서 번호 없이 실려 묶음에 빠졌던 줄 — E1 은 자료를 채운 뒤에 되묻기와 바꿔 읽기가 났다. 다시 만들면 이 절이 사라진다고 적혀 있다
- 확인 RC28 — 확인 — plugins/spec-distill/references/epic-handoff.md#압축 요약에 기대지 말고 첨부한 묶음을 다시 읽는다 — 다시 읽기 지시가 모델 등급 · 리뷰 · PR 전 검사 지시와 한 문단에 섞여 있다
- 확인 RC29 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E4.md#**S10** — S10 줄에는 뒤에 S33 으로 바뀌었다는 표시가 없다. 바뀐 사실은 손으로 더한 줄에만 있다
- 확인 RC30 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md### 재분해 이력 — 재분해 원문 칸은 「승인 (권장)」 · 「적는다」 같은 라벨이고 무엇이 바뀌었는지는 모델이 쓴 사유 줄에만 있다
- 확인 RC31 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md#- **S4** ☑ 선택 — 선택으로 받은 말은 짧은 주제와 고른 라벨만 실린다(「싣는다」)
- 확인 RC32 — 확인 — plugins/spec-distill/references/conducting-step-3.md#지휘 소식(상태 · 목록 · 다른 에픽 소식)은 그 메시지에 얹지 않는다 — 첫 메시지에 지휘 소식을 얹지 말라는 문장과, 추천 수락만 이어지면 사용자만 답할 것을 물었는지 다시 보라는 문장이 있다
- 확인 RC33 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#### 2026-12-10 · E1 범위에 — E1 은 12-10 · 12-12 에 바뀌어 지금 묶음은 설계 시작 때의 입력과 다르다. 재현에는 그때 커밋의 판이 필요하다
- 확인 RC34 — 확인 — plugins/spec-distill/references/conducting-resume.md#team 형식에서는 과제 파일의 결정 기록이 그 자리다 — 말을 남기는 자리가 옛 형식과 team 형식에서 다르다
- 확인 RC20 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#index_brief — 묶음 §3 의 열린 질문 줄은 결과물 §3 이 아니라 §0 결정 목록에서 온다. 그래서 §3 에 적힌 「해결: <답>」 이 묶음 §3 에 실리지 않고 `[해결 ⟨S9⟩]` 표시와 질문만 남는다. 답의 원문은 묶음 §6 의 그 S 를 찾아가야 보인다
- 확인 RC21 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/E5.md### 3. 열린 질문 — 설계를 시작하지 않은 에픽 16개(로드맵 5개)를 스크립트로 쟀다. 결과물 §3 에 답이 적힌 해결 질문이 묶음에 68번 실렸고, 답이 묶음 §3 에 함께 있는 것은 36, 묶음 어디든 있는 것은 47 이다. 답이 어디에도 없는 21번은 지휘 맥락 경제 R5(5) · obvious-tradeoff-text E6(2) · E7(2) · E10(3) · E11(3) · qg-rethink E5(6)다. 가장 새 로드맵 skill-size-compaction 은 §0 에 답까지 적혀 있어 36번 모두 실렸다(답 앞 20자 대조)
- 확인 RC22 — 확인 — plugins/spec-distill/scripts/control_plane.py#epic_view — `show` 를 에픽 16개에 돌렸다. 받은 넘김 합계 105개, 가장 많은 곳은 R5 의 53개다. 로드맵 머리말이 막힘으로 세운 에픽은 skill-size-compaction E2–E6 다섯이다
- 확인 RC35 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#def c_flush — 이 기계의 지휘 상태에 `쌓인 기록`(에픽 · 절 · 글) 목록이 있고 `ledger add` 로 쌓고 `ledger flush` 가 그 에픽 설계문서의 `## 지휘 기록`(team 형식은 과제 파일의 결정 기록)으로 옮긴다
- 확인 RC36 — 확인 — plugins/spec-distill/references/conducting-step-3.md#ledger flush — 이 목록을 쓰라는 지시는 하위 agent 가 그 브랜치에서 일하는 동안의 기록과 넘김 확인뿐이다. 다른 에픽에 관한 사용자 말을 쌓으라거나 설계를 시작할 때 읽으라는 지시는 없다
- 확인 RC37 — 확인 — plugins/spec-distill/scripts/control_plane.py#def epic_view — 에픽 하나를 보이는 `show` 는 쌓인 기록을 보이지 않는다. dashboard E4 에 쌓인 줄이 하나 있는데 출력에 없다(2026-12-23 돌려 봄). 지금 이 목록에 있는 설계 전 에픽의 줄은 다른 리더가 보낸 알림이다
- 확인 RC38 — 확인 — plugins/spec-distill/references/conducting-resume.md#설계 대화 기록 — 한 에픽의 설계 대화는 옮김 폴더의 design-dialog.md 에 사용자 말 원문으로 남긴다. 이 이름은 plugins 에 세 줄뿐이고 읽거나 확인하는 스크립트는 없다
- 확인 RC39 — 확인 — docs/superpowers/specs/2026-11-29-remove-cold-read-design.md#모델의 발전으로 냉독이 필요 없어졌음 — 새 agent 에게 문서를 읽혀 이해를 대조하던 단계를 사용자가 2026-11-29 에 뺐다. 이유는 「모델의 발전으로 냉독이 필요 없어졌음」 이다
- 확인 RC40 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#def check — 번호 대조는 설계문서의 표만 보고, 나중에 대화로 한 말은 번호가 없어 잡지 못한다. 원문 대조 표는 team 형식에서만 읽고 빠져도 알림뿐이다
- 확인 RC41 — 확인 — docs/superpowers/specs/2026-12-10-lookout-status-board-design.md#| S1 | 반영 | — E1 설계문서의 번호 대조 표가 S1 전체를 「Context / Why · G1 · G9」 한 행으로 닫았다
- 확인 RC42 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md#- **S1** 🗣 최초 요청 — S1 항목은 209–359행이다. 첫 요청과 여섯 라운드의 질문 · 답 약 150줄이 번호 하나다
- 확인 RC43 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#def location_problem — 「반영」 행은 가리킨 자리가 설계문서에 있는지만 본다
- 확인 RC44 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#def origin_notes — 새 형식의 원문 대조도 적힌 행만 본다. 행으로 만들지 않은 원문은 알리지 않는다
- 확인 RC45 — 확인 — plugins/spec-distill/scripts/brief_body.py#def anchor_items — 사용자 말 절을 번호 항목과 그 줄들로 가르는 함수가 이미 있다. E1 · E3 묶음에 돌려 거부 줄 0 을 봤다
- 확인 RC46 — 확인 — plugins/spec-distill/scripts/team_files.py#def parse_ranges — `12–30 · 41–44` 꼴의 줄 범위를 읽는 함수가 이미 있다. 원문 전체를 덮는지 재는 함수는 찾지 못했다
- 확인 RC47 — 확인 — plugins/spec-distill/references/epic-handoff.md#묶음의 모든 번호 — 모든 번호를 읽고 확정 항목을 다시 묻지 말라는 글이 이미 넘김 줄에 있다
- 확인 RC48 — 확인 — plugins/spec-distill/references/conducting-resume.md#설계 대화 기록 — design-dialog.md 는 줄 꼴이 정해지지 않은 자유 글이라 스크립트가 사용자 말만 골라낼 수 없다
- 확인 RC49 — 확인 — docs/superpowers/intent/2026-12-23-epic-context-carryover-intent.md#E1 때 지휘자는 — E1 지휘자는 묶음을 다 읽고 첫 메시지를 냈고, 지적 뒤 바꿔 읽은 곳을 스스로 적었다
- 확인 RC50 — 확인 — plugins/spec-distill/references/epic-handoff.md#압축 요약에 기대지 말고 — 열린 PR #506 · #507 · #508 이 모두 이 파일을 고친다. #506 은 conducting-step-3 · conducting-resume · conducting 도, #507 은 conducting · conductor_ledger · control_plane 도 고친다(각 브랜치와 origin/main 의 diff, 2026-12-23)
- 확인 RC58 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#index_brief — 묶음 §3 의 줄은 brief §0 에서 오고 §3 은 읽지 않는다. 해결된 답(「— 해결: <한 줄>」)은 check_brief 가 §3 에 요구하므로, 답만 싣는 고침은 index_brief 한 곳이다
- 확인 RC59 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#bundle_parts — §2–§5 는 번호로 고른 줄만 싣는다. 번호 없는 줄까지 실으려면 BriefIndex · index_brief · BUNDLE_FORMAT · render_bundle 이 바뀌고, 그 줄을 어느 에픽에 줄지 정하는 규칙이 지금 없다
- 확인 RC60 — 확인 — plugins/spec-distill/scripts/team_write.py#bundle_parts — 새 형식의 번호 파일도 같은 index_brief · bundle_parts 로 만들어 같은 줄이 빠진다. index_brief 를 고치면 두 형식에 함께 실린다
- 확인 RC61 — 확인 — plugins/spec-distill/tests/test_roadmap_render.py#test_bundles_byte_equal — 묶음 꼴을 고정한 테스트 넷(바이트 일치 · 나무 sha256 · 「넘기는 것: 없음」 으로 끝남 · 2026-10-11 로드맵의 절 제목 목록)이 있다. 어느 것이 붉어지는지는 돌려 보지 않고 글로 판단했다
- 확인 RC62 — 확인 — plugins/spec-distill/scripts/roadmap_write.py#cmd_update — 재분해는 행이 바뀐 에픽의 묶음을 새로 만든 글로 덮어쓰고, 손으로 더한 절이 사라지는 것을 알리지 않는다
- 확인 RC63 — 확인 — plugins/spec-distill/scripts/roadmap_write.py#바뀐 에픽이 없다 — 쓰지 않았다 — 행이 그대로인 에픽의 묶음은 다시 쓰지 않는다 — 생성기를 고쳐도 이미 있는 묶음은 채워지지 않는다
- 확인 RC64 — 확인 — plugins/spec-distill/scripts/team_write.py#check_rerun — 새 형식의 create 는 INTENT.md 결정 기록에 줄이 있으면 거절하고, update 는 있던 INTENT.md 를 쓰지 않고 손으로 고칠 글을 낸다 — 손글을 지키는 전례다
- 확인 RC65 — 확인 — plugins/spec-distill/references/epic-handoff.md#에픽 넘김 줄 — 옛 형식의 설계 시작 줄은 묶음의 모든 번호를 읽고 「묶음의 확정 항목은 다시 묻지 않고 되비춤으로 확인한다」 고 이미 지시한다. 원본 brief · audit 를 읽으라는 지시와 쌓인 기록 · 받는 넘김을 읽으라는 지시는 없다
- 확인 RC66 — 확인 — plugins/spec-distill/tests/test_epic_handoff.sh#AC2: 자리표는 넷 — 넘김 줄에 새 자리표를 넣으면 붉어지고, 새 형식 줄은 옛 줄을 치환한 글과 같아야 한다 — 한쪽만 고칠 수 없다
- 확인 RC67 — 확인 — plugins/spec-distill/references/docreview-profiles/design-doc.md#ground_truth — 에픽 설계문서 리뷰는 묶음을 정답 출처로 삼는다 — 묶음에 없는 말은 설계에서 빠져도 리뷰가 잡을 근거가 없다
- 확인 RC68 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md### 8. — 손으로 더한 §8 이상의 절은 대시보드 로드맵의 E1–E5 에만 있다
- 확인 RC69 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md### E4 — 새 형식 켜기 전 수리 — E4(일부 머지 4/6)는 켜기 전 수리, E5 는 새 형식을 기본으로 켜기, E6 은 레포 원칙(HANDBOOK) 전파, R5 는 옛 로드맵 · 묶음 · 지휘 기록 이전이다. 네 블록의 범위에 「설계 대화가 사용자의 말을 실제로 썼는지」 를 확인하는 일은 없다
- 확인 RC70 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md### R5 — 이전 · 재측정 — R5 는 docs/superpowers/roadmaps/ 와 specs/ 를 통째로 예약하고 모든 앞 에픽 뒤에 돈다. 지금 묶음에 채운 글은 R5 때 옮길 대상이 되고, 옮기는 길은 OQ29 로 열려 있다
- 확인 RC71 — 확인 — plugins/spec-distill/scripts/team_write.py#wanted_sections — 새 형식의 original.md 는 framing 원문 · 질문 전체 · brief §6 · audit §6 을 통째로 옮긴다. 출처가 이 넷뿐이라 설계 대화나 다른 에픽 도중에 한 말은 들어가지 않는다
- 확인 RC72 — 확인 — plugins/spec-distill/references/team-files.md#재분해 때 새 사용자 말은 끝에 붙고 — 글은 재분해 때 새 말이 끝에 붙는다고 하지만, update 코드는 original.md 가 없을 때만 새로 만들고(372행) 있는 것에 덧붙이는 일은 따로 부르는 original 명령이 한다
- 확인 RC73 — 확인 — plugins/spec-distill/scripts/team_files.py#parse_original — 새 형식은 원문을 줄 번호로 가리키고 구간별 본문을 내는 함수가 이미 있다. 옛 형식은 brief_body.anchor_items 가 §6 을 항목과 줄로 가른다. 줄 단위 목록은 두 형식 모두 만들 수 있으나 읽는 자리의 꼴이 다르다
- 확인 RC74 — 확인 — plugins/spec-distill/scripts/check_bundle_coverage.py#origin_notes — 새 형식의 원문 대조 검사는 설계문서 글만 받아 표에 적힌 행만 본다 — 원문의 어느 줄이 표에 없는지는 세지 않는다. 새 형식에도 빈 곳이 있다
- 확인 RC75 — 확인 — plugins/spec-distill/references/team-files.md#| `design` | 없음 | — 새 형식에서 설계 시작 앞에는 관문이 없다. 원문의 대응표를 첫 메시지에 먼저 보이라는 글 지시만 있다(conducting-team.md 「방향 확인」)
- 확인 RC76 — 확인 — plugins/spec-distill/scripts/conductor_ledger.py#c_pending — 쌓인 기록은 `pending --epic` 으로 두 형식 모두 읽을 수 있다. flush 로 옮긴 줄은 내지 않는다
- 확인 RC77 — 확인 — plugins/spec-distill/scripts/record_source.py#READ_NOTE — 의도 맞추기 기록으로 시작한 brief 는 §6 첫 칸에 기록 전문이 실려 모델의 글(질문 · 추천 · 메모)이 섞인다. 스크립트는 사용자의 글인지 판정하지 않는다
- 확인 RC51 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md### 6. — brief_body.anchor_items 로 대상 11개 묶음의 §6 을 늘어놓은 값: 로드맵 안에서는 모든 에픽의 §6 이 같다. 지휘 맥락 경제 122줄 · 항목 50(선택 33 · 말 17), 화면 글 192줄 · 30(17 · 13), 대시보드 185줄 · 36(27 · 9), qg 96줄 · 22(21 · 1). 거부된 줄 0. 최초 요청(S1) 항목 하나에 23 · 132 · 113 · 52줄이 들었다
- 확인 RC52 — 확인 — /Users/jeonghokim/.claude/projects(레포 밖) — 대상 로드맵 넷 모두 지휘 장부를 쓴 세션의 기록이 남아 있다(2026-11-20 부터). 대시보드는 지휘 세션 둘(fbcaa0df 12-05~12-21 · a1fe46f8 12-21~12-23)이고 직접 친 글과 질문 창 답이 108 + 30건, 다른 세션의 알림(<hc …>)이 섞여 있다
- 확인 RC53 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E5.md#mod 의 `$.session.usage()` — 12-17 답 「E1 에서 빼고 E5 에서 네이티브로」(비용 칸)가 E1 설계문서 결정 기록 B27(docs/superpowers/specs/2026-12-10-lookout-status-board-design.md 684행)에는 원문으로 있으나 E5 묶음 · E5 가 받는 넘김에 없고, E5 묶음에는 「E1 은 플러그인의 값 표로 계산한다」 는 옛 글이 남아 있다
- 확인 RC54 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.md### 9. — 12-12 의 「지침 보기」 말은 원문으로 묶음에 손으로 더해졌고, 그 절이 「생성기가 이 파일을 다시 만들면 이 절은 사라진다」 고 스스로 적는다. 12-09 의 「아키텍처 도식 … 설명이 너무 부족한듯해」 는 넘김 줄 「아키텍처 그림의 크기와 설명」 으로만 있고 원문은 없다
- 확인 RC55 — 확인 — claude --help 2.1.357 #--bare · --safe-mode · --setting-sources · --plugin-dir — --bare 는 auto-memory 와 CLAUDE.md 자동 읽기를 건너뛰지만 API 키 인증만 받는다. --safe-mode 는 설치한 플러그인까지 끈다. 메모리만 끄는 길은 RC78 에서 돌려 봤다
- 확인 RC56 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E1.md — E1 설계 시작 때의 묶음은 커밋 68f5849df(12-07 22:56)에서 꺼낼 수 있고 그 커밋은 origin/main 에 있다. 실제 첫 메시지는 기계의 relay/E1/design-dialog.md 에 남아 있다. qg E5 는 첫 글(12-21)과 그 뒤 바뀌지 않은 묶음(4d056d5d6)이 함께 남아 두 번째 재료가 된다 — 다만 그 첫 글에서 사용자가 지적한 것이 있는지는 보지 않았다
- 확인 RC57 — 확인 — plugins/spec-distill/scripts/conductor_state.py#SECTIONS — 「쌓인 기록」 의 칸은 에픽 · 절 · 글 셋뿐이라 말한 때 · 출처 · 사용자의 말인지를 적는 칸이 없다
- 확인 RC78 — 확인 — claude -p 2.1.357 #CLAUDE_CODE_DISABLE_AUTO_MEMORY — 이 워크트리에서 haiku 로 돌린 결과: 그냥 돌리면 MEMORY.md 색인이 실리고(약 100항목), `CLAUDE_CODE_DISABLE_AUTO_MEMORY=1` 이면 0항목이다. 두 경우 모두 구독 로그인으로 돌았고 CLAUDE.md 와 spec-distill skill 이 실렸다. 모델이 스스로 답한 값이고 E1 전체를 다시 돌려 보지는 않았다

(payload 는 한 줄에 대표 근거 하나만 싣는다. 함께 기댄 근거는 아래와 같다.)

- 함께 기댄 근거 — RC20: RC58 · RC60
- 함께 기댄 근거 — RC59: RC1
- 함께 기댄 근거 — RC36: RC35 · RC76
- 함께 기댄 근거 — RC37: RC4
- 함께 기댄 근거 — RC45: RC46 · RC73
- 함께 기댄 근거 — RC51: RC2
- 함께 기댄 근거 — RC65: RC47
- 함께 기댄 근거 — RC67: RC10
- 함께 기댄 근거 — RC40: RC9 · RC43 · RC44 · RC74 · RC75
- 함께 기댄 근거 — RC71: RC72
- 함께 기댄 근거 — RC69: RC15
- 함께 기댄 근거 — RC48: RC16 · RC38
- 함께 기댄 근거 — RC54: RC5
- 함께 기댄 근거 — RC78: RC55
- 확인 RC79 — 확인 — plugins/spec-distill/references/conducting-step-6.md#### 6. 머지 뒤 — 「다음 로드맵 수정 PR 본문 `## 지휘 기록` 절에 싣는다」 · 「PR 본문에 실은 줄은 `ledger drop` 로 뺀다」. 파일로 옮기는 conductor_ledger.py 의 c_flush 는 절이 「지휘 기록」 인 줄만 옮긴다
- 확인 RC80 — 확인 — plugins/spec-distill/references/conductor-state-branch.md### 대기 줄 — 대기 줄 명령이 상태 브랜치의 pending.md 를 다룬다. repo_defaults.py 의 기본값은 켬이고, gh repo view 로 본 공개 범위는 PUBLIC 이다
- 확인 RC81 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#경로 예약 — E5 의 예약에 roadmap_render.py · team_write.py 가 있고 상태는 「대기 · 의존 미완료: E4」 다. PR 507 본문은 「두 계획 가운데 첫째다」 라고 적는다
- 확인 RC82 — 확인 — .claude/spec-distill/conductor/2026-12-07-qg-rethink-brief/position.md#걸음 3 · 설계 대화 중 — 28행 「E5 는 사용자가 다시 말할 때까지 설계문서 · worktree · 재분해를 하지 않는다」. 지휘 폴더에서 design-dialog.md 를 찾으면 11개 중 qg E5 하나뿐이고, 로드맵 폴더에서 pstack 은 0건이다
- 함께 기댄 근거 — RC18: RC11
- 함께 기댄 근거 — RC49: RC27 · RC28
- 함께 기댄 근거 — RC31: RC30
- 함께 기댄 근거 — RC26: RC25
- 함께 기댄 근거 — RC32: RC14
- 함께 기댄 근거 — RC62: RC3 · RC68
- 함께 기댄 근거 — RC34: RC15
- 함께 기댄 근거 — RC28: RC8
- 함께 기댄 근거 — RC41: RC42
- 함께 기댄 근거 — RC29: RC12 · RC13
- 함께 기댄 근거 — RC23: RC24

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 11건 · 열린 채 남은 항목 5건(a6484ced#r3.1 · abf668a4#r3.1 · eb353eb4#r3.1 · 9b7056b0#r3.1 · 1677e331#r3.1) — 다섯 모두 문서에 반영했지만, 추가 라운드를 열지 않아 리뷰어가 반영을 보지 않았다
- codex: 없음 — exit_nonzero(사용 한도, 라운드마다 한 번씩 세 번 호출해 모두 실패) · 웹: Claude doc-critic-web · codex 켜짐
- degrade: critic: 묶음 내용을 dispatch 글에 싣지 않고 같은 바이트의 사본 파일을 읽게 했다(재비판도 같다) · codex: 세 라운드 모두 리뷰 없음 · 결정의 permit 은 다음 라운드용이라 고치기 전 check-intent 가 permit_round_mismatch 로 거부했다. 1 · 2라운드의 반영은 다음 라운드의 얼림 검사를 지났다

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ 선택 (에픽 설명과 잇기):
  > "확인한 목록을 설명이 쓴다 (추천) — 이 일이 이미 한 말을 먼저 모아 확인하고 설명이 그 결과를 쓴다. 두 작업은 따로 간다"
- **S3** ☑ 선택 (확인 방법):
  > "지난 사례로 다시 해 본다 (추천) — E1 의 첫 메시지처럼 지적한 자리를 고친 절차로 다시 내어 전후를 견준다"
- **S4** ☑ 선택 (바뀐 말):
  > "나중 말로 가고 알린다 (추천) — 나중 말로 설계하고 앞말에서 바뀌었다는 것을 첫 메시지에 짧게 적는다"
- **S5** ☑ 선택 (승인과 원래 말):
  > "직접 하신 말만 나중 말로 본다 (추천) — 표 전체를 승인하면서 좁아진 것은 원래 말대로 설계하고 첫 메시지에 알린다. 직접 줄이거나 바꾼 것은 나중 말을 따른다"
- **S6** ☑ 선택 (남길 자리):
  > "있는 목록에 쌓고 다음 PR에 올린다 (추천) — 다른 에픽에 관해 한 말은 이 컴퓨터의 에픽별 목록에 바로 쌓고 다음 PR 에 올린다"
- **S7** ☑ 선택 (읽고 쓰기):
  > "말마다 쓴 자리를 적는다 (추천) — 첫 메시지 전에 그 에픽에 관해 한 말을 원문으로 뽑고 하나하나 어디에 반영했는지 적는다"
- **S8** ☑ 선택 (위험 조건):
  > "모두 받는다 (추천) — 위험 열 가지마다 설계가 막는 방법이나 막지 않는 이유를 적는다"
- **S9** ☑ 선택 (바깥 사례):
  > "방식만 가져온다 (추천) — BMAD 의 세 방식(원본 먼저 다 읽기 · 덧붙이기만 하는 기록 · 부딪히면 양쪽 보이기)을 지금 지휘 절차에 맞춰 쓴다"
- **S10** ☑ 선택 (실패 기준):
  > "한 번이라도 놓치면 실패 (추천) — 여러 번 돌려 이미 답한 것을 다시 묻거나, 바꿔 읽거나, 빠뜨리는 일이 한 번이라도 나오면 다시 고친다"
- **S11** ☑ 선택 (채울 대상):
  > "막힌 다섯을 뺀 11개 (추천) — 곧 설계할 에픽부터 빠진 말을 채우고, 막힌 다섯은 시작할 때 새 절차가 읽는다"
- **S12** ☑ 선택 (시작 순서):
  > "설계는 지금, 구현은 세 PR 뒤 (추천) — 열린 PR #506 · #507 · #508 이 머지된 뒤 바뀐 문서 위에서 구현한다"
- **S13** ☑ 선택 (목록 만들기):
  > "보완 (builder·orchestrator 추천) — 스크립트가 하신 말을 줄 그대로 모두 늘어놓고, 지휘자는 줄마다 쓴 자리를 적는다. 빈 줄은 스크립트가 센다"
- **S14** ☑ 선택 (열린 질문):
  > "다섯 모두 설계로 넘긴다 (추천) — OQ13–OQ17 을 브레인스토밍에서 안을 견주어 정한다"
- **S15** ☑ 선택 (레포 사실):
  > "그대로 쓴다 (추천) — 확인한 레포 사실을 설계 근거로 쓰고, PR #506 · #507 · #508 이 머지되면 구현 전에 바뀐 것을 다시 확인한다"
- **S16** ☑ 선택 (조사 마치기):
  > "마치고 설계로 넘긴다 (추천) — 남은 빈 곳 다섯을 설계의 첫 확인 목록에 넣고, E1 실패가 다시 나오는지를 가장 먼저 본다"
- **S17** ☑ 선택 (나눌지):
  > "설계 하나로 (추천) — 로드맵을 만들지 않고 바로 브레인스토밍으로 간다. PR 은 그 안에서 나눈다"
- **S18** ☑ 선택 (올릴 자리):
  > "고친다 — 에픽이 읽는 파일에 (추천) — 받을 에픽이 설계 때 읽는 파일에 올리고, 그 파일이 머지되거나 에픽이 읽은 뒤에 목록에서 뺀다. 로드맵 파일을 고치는 PR이 늘 수 있다"
- **S19** ☑ 선택 (원격 공개):
  > "고친다 — 원격도 받아들인다 (추천) — 옛 형식은 이 컴퓨터, 새 형식은 지금처럼 원격 브랜치에 쌓는다고 적는다. 새로 만들 것이 없고 다른 컴퓨터에서도 보이지만, 원문이 바로 공개된다"
- **S20** ☑ 선택 (남기는 때):
  > "고친다 — 모든 단계에서 (추천) — 하신 말을 확인하고 대조하는 일은 설계 동안만, 남기는 일은 설계·계획·구현·머지 내내 한다. 고칠 지휘 문서가 늘어난다"
- **S21** ☑ 선택 (설계 도중):
  > "고친다 — 도중에도 대조 (추천) — 설계 도중의 지적도 같은 목록에 더하고, 시안을 옮기거나 설계문서를 쓸 때 언제 다시 대조할지 설계에서 정한다. 확인하는 횟수가 늘어난다"
- **S22** ☑ 선택 (먼저 시작할 때):
  > "고친다 — 시작 직전에 그것만 (추천) — 순서는 그대로 두고, 그 사이 설계를 시작하는 에픽만 시작 직전에 먼저 채운다. 그때마다 손으로 해야 한다"
- **S23** ☑ 선택 (멈출 조건):
  > "고친다 — 세 가지를 더한다 (추천) — 기준은 그대로 두고 한 판에 몇 번 돌릴지, 몇 판 실패하면 멈춰 여쭐지, 누가 무엇에 견줘 판정할지를 더한다. 설계에서 정할 것이 늘어난다"
- **S24** ☑ 선택 (시작 조건):
  > "고친다 — 순서도 정한 뒤 (추천) — 세 PR이 머지되고, 남은 두 작업과 누가 먼저 갈지 정한 뒤 시작한다. 구현 전에 정할 것이 하나 늘어난다"
- **S25** ☑ 선택 (목록에서 빼기):
  > "고친다 — 마지막 대조 뒤에 (추천) — 올린 파일이 머지됐거나, 그 에픽의 설계가 끝나 마지막 대조까지 마친 뒤에 뺀다. 그때까지 목록이 길게 남는다"
- **S26** ☑ 선택 (마지막 절):
  > "고친다 — 정한 조건을 넣는다 (추천) — PR #506, #507, #508이 머지되고, 남은 두 작업(#507의 다음 PR, 지휘 맥락 경제 E5)과 순서를 정한 뒤 시작한다고 적는다"
- **S27** ☑ 선택 (qg E5):
  > "고친다 — 다시 열 때 채운다 (추천) — 멈춘 에픽으로 따로 적고, 다시 여실 때 12월 21일에 하신 말과 뒤집으신 것까지 함께 채운다. 그때까지 자료는 옛 내용 그대로다"
- **S28** ☑ 선택 (설계 중일 때):
  > "고친다 — 마지막 대조 뒤에만 (추천) — 설계 중이면 머지됐어도 마지막 대조 뒤에 빼고, 시작 전이면 머지된 뒤에 뺀다. 올릴 파일이 에픽을 다시 나눠도 남는 자리인지도 본다. 빼는 규칙이 둘로 늘어난다"

## 7. 확산 원자료

- «bmad-po» — https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/method/bmad-agent-po/references/spec.md — 원천 먼저 읽기 · 덧붙이기만 하는 기록 · 충돌 보이기
- «bmad-validate» — https://raw.githubusercontent.com/bmad-code-org/BMAD-METHOD/main/skills/method/bmad-agent-po/references/validate.md — 새 맥락 하위 agent 의 검증
- «spec-kit-clarify» — https://raw.githubusercontent.com/github/spec-kit/main/templates/commands/clarify.md — 질문과 답을 함께 남기기
- «swe-interact» — https://arxiv.org/html/2606.30573v1 — 여러 턴에 나눠 준 요구의 해결률
- «lost-in-conversation» — https://arxiv.org/html/2505.06120v1 — 여러 턴에 나눠 준 요구의 하락
- «spec-path» — https://arxiv.org/html/2608.09799v1 — 바뀐 이력에 따른 실패 · 요구 장부 제안
- «intent-mismatch» — https://arxiv.org/html/2602.07338v1 — 요약 · 기억 도구 · 의도 풀어 쓰기의 비교
- «absence-bench» — https://arxiv.org/html/2506.11440v1 — 빠진 것 찾기와 자리 표시
- «single-extraction-recall» — https://arxiv.org/html/2602.06103 — 한 번 뽑기의 재현율
- «inventory-recall» — https://arxiv.org/html/2611.40039 — 목록 만들기의 재현율
- «cross-context-review» — https://arxiv.org/abs/2603.12123 — 새 세션 검토의 효과
- «opus5-no-verify» — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/prompting-claude-opus-5 — 확인 지시를 빼라는 지침
- «claude-quote-first» — https://platform.claude.com/docs/en/build-with-claude/prompt-engineering/claude-prompting-best-practices — 관련 부분 먼저 인용
- «agentic-eval-noise» — https://arxiv.org/html/2602.07150v1 — 한 번 돌린 점수의 흔들림
- «stale-memory» — https://arxiv.org/abs/2605.06527 — 바뀐 근거에 맞게 행동하는 정도
- «many-instructions» — https://arxiv.org/html/2507.11538v1 — 지시 수가 늘 때의 정확도

OpenSpec · Kiro · Taskmaster 도 봤다. 사용자가 대화에서 한 말과 견주는 단계를 찾지 못해 payload 에 싣지 않았다. 값은 상태 파일의 「조사 4」 에 있다.

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.4 · "고친다 — 에픽이 읽는 파일에 (추천)" — 다른 에픽에 관한 말을 목록에 쌓고 다음 PR 에 올리기로 했는데, 지금 절차대로 올리면 그 말은 PR 본문에만 남고 목록에서는 지워져 받을 에픽의 설계가 읽지 못한다.
- D1.2 · r1 · adopt · abf668a4#r1.2 · "고친다 — 원격도 받아들인다 (추천)" — 새 형식 로드맵에서는 말을 쌓는 목록이 이 컴퓨터가 아니라 원격에 올라가는 상태 브랜치에 있어, 「이 컴퓨터의 목록에 쌓는다」 와 「두 형식에 모두 적용한다」 가 그대로는 함께 서지 않는다.
- D1.3 · r1 · adopt · abf668a4#r1.5 · "고친다 — 모든 단계에서 (추천)" — 범위를 에픽 설계 동안으로 잘라 두면, 구현 도중에 나온 다른 에픽에 관한 말을 남기는 일이 범위 안인지 밖인지 두 가지로 읽힌다.
- D1.4 · r1 · adopt · abf668a4#r1.3 · "고친다 — 도중에도 대조 (추천)" — 고른 장치가 모두 첫 메시지 앞에 한 번만 도는데, 사용자가 지적한 사례 하나는 첫 메시지 이틀 뒤 설계 도중에 생겼다.
- D1.5 · r1 · adopt · abf668a4#r1.1 · "고친다 — 시작 직전에 그것만 (추천)" — 빠진 말 채우기를 마지막 PR 에 두고 구현 전체를 열린 PR 셋 뒤로 미루면, 그 사이 설계를 시작하는 에픽은 채움도 새 절차도 받지 못하는데 이때 어떻게 할지가 없다.
- D1.6 · r1 · adopt · abf668a4#r1.6 · "고친다 — 세 가지를 더한다 (추천)" — 한 번이라도 놓치면 다시 고친다는 기준에 돌리는 횟수의 상한과 멈출 조건, 놓쳤는지 판정하는 사람이 없어 끝나지 않거나 우연히 통과할 수 있다.
- D1.7 · r1 · adopt · abf668a4#r1.7 · "고친다 — 순서도 정한 뒤 (추천)" — 구현을 열린 PR 셋 뒤로만 미뤘는데, 같은 파일을 예약한 다른 로드맵의 에픽들이 따로 있어 셋이 머지돼도 겹침이 풀리지 않는다.
- D2.8 · r2 · adopt · abf668a4#r2.1 · "고친다 — 마지막 대조 뒤에 (추천)" — 다른 에픽에 관한 말은 그 에픽이 한 번 읽으면 목록에서 빠지는데, 설계 도중에 같은 목록으로 다시 대조하기로도 정해서 다시 대조할 때 그 말이 목록에 없을 수 있다.
- D2.9 · r2 · adopt · 6e5e13e7#r2.1 · "고친다 — 정한 조건을 넣는다 (추천)" — 마지막 절의 구현 시작 조건에 사용자가 나중에 더한 「겹치는 두 작업과 순서를 정한 뒤」 가 빠져, 세 PR 만 머지되면 시작해도 되는 것으로 읽힌다.
- D3.10 · r3 · adopt · a6484ced#r3.1 · "고친다 — 다시 열 때 채운다 (추천)" — 「아직 설계를 시작하지 않은 에픽 11개」 에 든 qg 다시 짜기의 다섯째 에픽은 12월 21일에 이미 설계 대화를 시작했고, 그 대화에서 사용자가 방향을 크게 바꾼 뒤 멈춰 둔 상태다.
- D3.11 · r3 · adopt · abf668a4#r3.1 · "고친다 — 마지막 대조 뒤에만 (추천)" — 다른 에픽에 관한 말을 「올린 파일이 머지되면」 목록에서 빼기로 했는데, 받을 에픽이 이미 설계 중이면 그 에픽의 작업 폴더에는 머지된 글이 없고 목록에서도 사라져 도중 대조가 그 말을 놓칠 수 있다.
- docreview 계수 — spec-distill-59ec298a/2026-12-23-epic-context-carryover-brief--7e6c49de46c31240 r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-23-epic-context-carryover-brief--7e6c49de46c31240 r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=1
- docreview 계수 — spec-distill-59ec298a/2026-12-23-epic-context-carryover-brief--7e6c49de46c31240 r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=1
