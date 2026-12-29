---
type: context-audit
payload: 2026-12-28-project-foundation-brief-context.md
created_at: 2026-12-28
session_id: 48136a6f-e3ca-45b1-95c1-19ddcccd117c
source: spec-distill context-build
---

# 프로젝트 첫 시작 플러그인 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

- floor:root_problem — closed — 사용자의 원문으로 문제를 닫았다 (@S1)
- floor:landscape — closed — 바깥 도구는 방법만 참고하기로 했다 (@S12)
- floor:skepticism — closed — ST1 을 보완으로 정했다 (@S22)
- floor:blind_spot — closed — 찾은 위험을 받은 답으로 모두 다룬다 (@S25)
- floor:open_questions — closed — 설계로 넘길 질문을 확인했다 (@S25)
- derived:internal_research — closed — 레포 주장이 나왔다 — 앞선 결정(E3 · Lookout)과의 정합을 여기서 본다 (@S15)
- derived:lookout_boundary — closed — Lookout 에 다른 플러그인이 화면을 더하는 자리가 없다. 새 플러그인과 spec-distill 사이의 몫을 정해야 한다 (@S14)
- derived:map_drift — closed — 어긋날 수 있는 것이 코드 · 글 · 그림 셋이고, 로드맵이 나란히 돌 때 누가 언제 지도를 고치는지 정해야 한다 (@S22)
- derived:two_entries — closed — 빈 프로젝트와 코드가 있는 프로젝트의 길이 다르고 첫 시험 대상은 뒤의 길만 시험한다 (@S8)

## 2. Budget

- 질문 라운드: 13 · agent dispatch: 12 · coverage-mapper 1 · codex 실호출: 3 (성공 0)
- 조사 호출 10/60 (장치별: 커버리지 1 · 맹점 1 · 반론 1 · 레포 조사 3 · 만든 조사 4 · 본체 직접 4)
- 포화 판정 1: 아직 — 빈 곳 4개
- 포화 판정 2: 아직 — 빈 곳 5개
- 포화 판정 2: 사용자 판단 포화(@S28) — 반복 빈 곳

## 3. Steelman 원문

#### ST1 — 레포에 지도를 두고 계속 고치기 ↔ 필요할 때 코드에서 그려 내기

dispatch 입력
- goal: S1 의 「이게 또다른 제약이 되어선 안되고 나랑 에이전트간에 같을걸 보기 위해서 그리고 기획을 위해서 내가 도움 받기 위해서야」
- 전제: P1 사용자와 에이전트가 같은 것을 보려면 둘이 함께 보는 하나가 레포에 있어야 한다(S1 · S2) · P2 아직 안 만든 구조와 정한 까닭은 코드에서 읽어 낼 수 없다(S3) · P3 구조를 바꾸는 PR 에서 고치면 지도가 쓸 만큼 맞게 유지된다(S7) · P4 로드맵을 잡을 때마다 열면 계속 쓰인다(S6) · P5 지도를 두는 것이 모델을 제약하지 않는다(S1 · S10)
- 제약: S1 – S20
- trigger: landscape 모순(공식 문서의 「코드에서 읽을 수 있는 구조는 적지 말라」, 낡은 문서에 관한 조사)

builder 출력 전문:

~~~~
### 조사 9 — steelman-builder · R6 · 묶음 5

웹 수치는 WebFetch 요약을 거친 값이다. 문서에 인용하려면 원문과 대조해야 한다. `RC` 번호는 상태 파일의 RC1–RC26 과 겹치지 않게 RC27 부터 붙인 임시값이다. 파일은 고치지 않았다.

```yaml
case_for_alternative:
  statement: "레포에는 코드가 말해 주지 못하는 것(정한 것과 까닭, 안 만든 구조, 지키는 경계)만 짧은 글로 둔다. 지금 있는 구조의 그림은 필요할 때 에이전트가 코드와 그 글에서 그리고 기준 커밋을 찍는다."
  strongest: |
    사용자가 원한 것은 「같은 것을 보는 것」이다. 낡은 지도는 둘이 함께 틀린 것을 보게 한다. 그때그때 그린 그림은 기준 커밋이 지금이라, 고치는 것을 잊어서 낡는 일이 없다.
    구조를 바꾸는 PR 이 지도를 고친다는 기대는 약하다. 에이전트가 만든 PR 29,669개 가운데 63.2% 가 코드만 고치고 문서는 고치지 않았고, 구조를 손대는 일에 가장 가까운 리팩터링에서는 77.5% 였다. 낡은 글은 「그 변경에서 고쳐지거나, 아예 안 고쳐진다」.
    이 레포에서도 같은 일이 있었다. 닷새 전 조사에서 틀린 정보로 분류된 주장이 370건(중복 포함)이었고, 첫 문서에는 플러그인 하나가 빠져 있었다.
    그리는 값은 싸다. 코드에서 구조 문서를 만드는 데 레포당 평균 약 3분, 1.19달러였고, 개발자 22명 중 18명이 컴포넌트 그림을 긍정했다. 공식 안내도 「Claude 는 레포를 직접 읽으니 거기 없는 것만 적으라」고 한다. 지킬 파일과 의무가 줄어 「또다른 제약이 되어선 안되고」에도 가장 가깝다.
case_for_current:
  strongest: |
    「나랑 에이전트간에 같을걸 보기 위해서」는 이름과 경계가 세션마다 같아야 이루어진다. 코드에서 매번 뽑으면 그 기준이 흔들린다. 340개 레포로 잰 연구에서 LLM 과 에이전트는 구조가 아니라 코드 수준으로 그리는 어긋남을 되풀이했다. 범용 에이전트(Claude Code)의 그림은 사람 평가에서 정확도 90.9%, 상세 수준 81.8% 가 기준 미달이었다. 구조의 어디를 한 덩어리로 볼지는 코드에 적혀 있지 않은 판단이라, 한 번 합의해 적어 두어야 한다.
    「기획을 위해서 내가 도움 받기 위해서」에는 아직 없는 모듈이 그림에 있어야 한다. 그것은 코드에서 나오지 않는다. 로드맵이 모듈 이름을 그대로 쓰려면(S15) 이름이 사는 자리가 하나 필요하다.
    큰 구조를 적은 글은 생각보다 덜 낡는다. 맥락 파일의 구조 · 아키텍처 절은 다른 절의 절반 속도로 낡았고(100 주장·월당 0.72 대 1.53), 고쳐진 것의 61% 는 코드와 동시에, 곧 같은 커밋에서 고쳐졌다. C4 는 컨테이너 수준 그림을 모든 팀에 권하고, OpenAI 팀도 짧은 AGENTS.md 와 최상위 지도 ARCHITECTURE.md 를 레포에 두고 쓴다.
    공식 문서가 그만두라는 것은 늘 읽히는 CLAUDE.md 에 구조를 적는 일이다. 필요할 때 여는 지도는 그 비용을 매 세션 치르지 않는다.
premise_refutation:
  hits: []
premise_list_challenge: |
  전제 문장과 직접 부딪히는 근거는 없었다. 다만 목록에 결함이 넷 있다.
  1. P3 은 「함께 고치면」이라는 조건문이라 쉽게 참이 된다. 실제로 걸린 전제는 「구조를 바꾸는 PR 이 지도 고치기를 빼먹지 않거나, 빼먹어도 정해진 때에 드러난다」이다. 외부 측정은 앞부분을 약하게 만든다. 그래서 뒷부분을 맡을 자리가 필요하고, 새 장치 없이 이미 정한 「로드맵을 잡을 때 지도를 연다」(S6)에 코드와의 견줌을 붙이면 된다.
  2. P1 은 「함께 보는 하나」와 「그림 파일」을 섞는다. 꼭 하나여야 하는 것은 모듈 이름 · 경계 · 이어짐(mermaid 목록)이다. 그림은 거기서 나온 결과라 다시 그려도 같은 것을 본다.
  3. 빠진 전제: 「전체 지도와 모듈 안쪽 지도는 같은 규칙으로 맞게 유지된다.」 근거는 둘이 다르다고 말한다. 큰 구조는 천천히 바뀌고 안쪽은 자주 바뀐다. C4 도 컨테이너 그림은 모두에게 권하고, 컴포넌트 그림은 값이 있을 때만 그리고 오래 둘 것이면 만들기를 자동화하라고 한다.
  4. 빠진 전제: 「그림과 목록이 맞으면 지도가 맞다.」 E3 방식(S2)의 검사는 그림과 목록만 견준다. 목록이 코드와 다르면 둘이 함께 틀린 채 「맞음」이 된다.
  P5 는 재지 않은 채 남은 전제다. 레포 개요를 늘 읽히면 비용이 평균 20% 넘게 늘었다는 측정은 필요할 때 여는 지도를 잰 것이 아니어서 반증으로 올리지 않았다. 안 만든 구조를 규칙으로 읽으면 제약이 되므로, 지도에서 「지금」과 「앞으로」가 갈려 보여야 P5 가 선다.
  주어진 대안(지도를 두지 않기)은 사용자의 말 「레포에 한개있는거야」, 그리고 S2 · S7 의 선택과 부딪힌다. 호출한 쪽이 견주라고 해서 가장 강하게 세웠고, 추천으로는 올리지 않는다.
recommendation: refined
refined_takes: |
  - 레포에 지도 하나, 원본은 mermaid 구조 목록, 그림은 diagram-design (S2)
  - 구조를 바꾸는 PR 이 고치는 것은 전체 지도다: 모듈 이름, 맡은 일 한 줄, 모듈 사이의 이어짐, 안 만든 모듈, 쓰는 기술 (S7 의 「모듈이나 연결을 바꾼 PR」과 같은 범위)
  - 새 로드맵은 지도를 열어 닿는 모듈을 짚는다(S6). 그때 닿는 모듈만 코드와 한 번 견주고, 다르면 어느 쪽을 고칠지 제안한다. 「지도와 코드의 차이 보기」(의도 맞추기 Q7 의 넷째)가 여기에 자리 잡는다
  - 정한 것과 까닭은 코드와 따로 둔다 (S3)
  - 지도에서 「지금 있는 것」과 「앞으로 만들 것」을 갈라 보인다
refined_drops: |
  - 이미 만든 모듈의 안쪽 그림까지 PR 마다 맞추는 의무. 안쪽 그림도 그리고 남겨 두되(원문 1번 · 3번), 그 모듈을 다룰 로드맵을 잡거나 사용자가 볼 때 코드에서 다시 그리고 기준 커밋을 보인다. 아직 안 만든 모듈의 안쪽은 정한 것이라 전체 지도처럼 손으로 고친다
  - 「PR 에서 고치기로 했으니 지도는 맞다」는 가정
  - 그림과 목록이 맞다는 표시를 코드와 맞다는 뜻으로 쓰는 것
  - 파일 배치처럼 코드를 읽으면 바로 나오는 세부를 지도에 적는 것
  - 안쪽 그림에 관한 첫 줄은 사용자가 답한 적 없는 경계라, 확정하기 전에 한 번 물어야 한다
evidence:
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: both
    claim: "「What you can stop doing」 표에 「Describe your architecture and file layout in CLAUDE.md」가 있고, 이유는 「Claude reads the repo itself. Only write down what isn't in there.」다. 같은 문서는 CLAUDE.md 에 남길 것으로 「Decisions that aren't in the repo」를 든다. 대상은 매 세션 실리는 CLAUDE.md 이고, 필요할 때 여는 파일을 두지 말라는 말은 아니다."
    touches: [P2]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2611.29916"
    supports: current
    claim: "맥락 파일의 경로 주장 44,732개 중 2.6% 가 낡았다. 구조 · 아키텍처 절은 100 주장·월당 0.72 로 다른 절(1.53)의 절반 속도였다. 낡은 1,151개 중 61%(706개)가 고쳐졌고, 고친 것의 61% 는 코드와 동시에, 사실상 같은 커밋에서 고쳐졌다. 관찰 기간은 파일당 중앙값 67일이고, 잰 것은 경로 주장이지 그림이 아니다."
    touches: [P3]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2611.29916"
    supports: alternative
    claim: "낡은 주장의 39%(445개)는 끝까지 남았고, 저자들은 「a stale claim is usually fixed with the change or not at all」이라 했다. 의존 규칙 184개 중 33개(18%)는 적은 날 이미 깨져 있었고, 지금이 아니라 바라는 구조를 적은 경우가 많았다. 목표 · 지금의 예외 · 바뀌는 방향을 함께 적으라고 제안한다."
    touches: [P3, P5]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2610.27381v1"
    supports: alternative
    claim: "AI 가 만든 PR 29,669개 중 63.2% 가 문서를 고치지 않고 코드를 바꿨다. 리팩터링은 77.5%, Claude Code 는 48.1% 였다. 「같은 PR 에서 문서가 안 바뀜」을 잰 대리 지표이고, 고칠 필요가 있었는지는 보지 않았다. 자료는 2025년 8월까지이고 사람 PR 과의 비교는 없다."
    touches: [P3]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2603.21178v1"
    supports: current
    claim: "340개 레포의 코드에서 아키텍처 그림을 뽑게 한 연구(ICSA 2026)다. 모델들은 구조가 아니라 코드 수준으로 그리는 어긋남을 일관되게 보였다. 사람 평가에서 Claude Code 의 그림은 정확도 90.9%, 상세 수준 81.8% 가 기준 미달이었고, 가장 나은 전용 에이전트도 정확도 40.9% 가 미달이었다. 사람 평가는 표본 22개이고 다른 접근에 쓴 모델은 Claude 3.5 Sonnet 세대다. 지금 모델의 값은 아니다."
    touches: [P1]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2604.08293"
    supports: alternative
    claim: "코드에서 구조 문서를 만드는 CIAO(GPT-5)는 레포당 평균 1.19달러, 약 3분이 들었다. 개발자 22명 중 18명이 컴포넌트 그림을 긍정했고, 저자들은 부정확함이 부분적이라고 했다. 다만 가장 많이 나온 한계가 그림 오류(32회)였다. 실측이 아니라 인식 조사다."
    touches: [P1]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://matklad.github.io/2021/02/06/ARCHITECTURE.md.html"
    supports: both
    claim: "레포에 짧은 ARCHITECTURE 파일을 두되 자주 바뀌지 않을 것만 적으라고 한다. 「Don't try to keep it synchronized with code」라며 한 해에 두어 번 다시 보라고 한다. 중요한 경계는 「없음」으로 나타나 코드에서 읽어 내기 어려우니 글로 적으라고 한다."
    touches: [P2, P3]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://c4model.com/diagrams/component"
    supports: both
    claim: "컴포넌트 그림은 값이 있다고 느낄 때만 만들라고 하고, 오래 둘 문서라면 만들기를 자동화하는 것을 생각해 보라고 한다."
    touches: [P3]
    decides: [OQ3, OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://c4model.com/diagrams/container"
    supports: current
    claim: "컨테이너 그림(큰 덩어리와 그 사이의 이어짐)은 모든 소프트웨어 팀에 권한다."
    touches: [P1]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://openai.com/index/harness-engineering/"
    supports: current
    claim: "OpenAI 팀은 약 100줄짜리 AGENTS.md 가 더 깊은 자료를 가리키게 하고, ARCHITECTURE.md 를 영역과 계층의 최상위 지도로 레포에 둔다. 「What Codex can't see doesn't exist」라고 한다. 낡은 문서는 되풀이해 도는 에이전트가 찾아 고치는 PR 을 연다. 고치는 일을 변경 PR 에만 맡기지 않은 사례다."
    touches: [P1, P3]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://www.oreilly.com/radar/when-ai-writes-the-code-specifications-need-an-exit-strategy/"
    supports: alternative
    claim: "명세를 소프트웨어의 영구한 글 사본으로 두는 것이 실수라고 한다. 아키텍처는 모듈 구조 · 의존 규칙 · 아키텍처 테스트로 옮기라고 한다. 다만 비싼 조사를 되풀이하게 될 결정의 기록과 에이전트가 짐작할 수 없는 맥락은 남기라고 한다. 의견 글이다."
    touches: [P2]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/abs/2610.38244"
    supports: both
    claim: "에이전트는 레포의 선례가 자기 기본값과 부딪히면 360번 중 359번 선례를 따랐다. 새 의도가 있는 코드와 부딪힐 때는 우선순위를 글로 적은 쪽이 59/60, 예시 코드만 둔 쪽이 38/60 이었다. 저자들은 선택만이 아니라 까닭과 우선순위도 기록하라고 한다. 어느 쪽을 고르든 정한 것과 까닭은 글로 남겨야 한다는 근거다."
    touches: [P2]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2602.11988v3"
    supports: alternative
    claim: "맥락 파일의 레포 개요는 도움이 되지 않았고, 맥락 파일은 비용을 평균 20% 넘게 늘렸다. 파이썬 과제의 해결률만 쟀다. 필요할 때 여는 지도나, 사람이 기획하며 얻는 도움은 재지 않았다."
    touches: [P5]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2608.20195"
    supports: alternative
    claim: "에이전트 세션 557개에서 문서를 다룬 일 3,033건 중 아키텍처 · 결정 문서는 4.0%(120건)였다. 이런 문서는 시키지 않으면 거의 열리지 않는다고 읽힌다(뒤 문장은 추론). 로드맵 잡기처럼 여는 때를 정해 두는 S6 이 필요한 까닭이다."
    touches: [P4]
    decides: [OQ9]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
  - url: "https://arxiv.org/html/2503.08628v1"
    supports: both
    claim: "아키텍처를 설명하는 현장을 조사한 연구다. 참가자들은 그림이 관계를 보이는 데 글보다 낫다고 했고, 문서는 손으로 고쳐야 해서 빨리 낡는다고 했다. 설명하면서 그 자리에서 그림을 그리기도 하고, 가장 흔한 질문은 왜 그렇게 정했느냐였다."
    touches: [P2]
    decides: [OQ7]
    source_kind: primary
    checked_at: "2026-12-28"
    certainty: confirmed
repo_claims:
  - id: RC27
    path: "docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.md"
    anchor: "첫 문서에 플러그인 하나가 빠져 있고"
    line: 195
    claim: "닷새 전 이 레포의 조사에서 글이 실제와 어긋난 일이 많이 나왔다. 다음 줄(196)은 주장 967건(중복 포함) 가운데 틀린 정보가 370건이라고 적는다. 플러그인 목록이라는 가장 큰 구조도 낡아 있었다. 함께 고치기를 기대하는 것만으로는 부족하다는 이 레포의 사례다(뒤 문장은 추론)."
    touches: [P3]
    decides: [OQ7]
  - id: RC28
    path: "docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.md"
    anchor: "다시 낡지 않게 하는 새 검사나 훅은 만들지 않고 정비만 한다"
    line: 242
    claim: "사용자는 그 정비에서 낡음을 막는 새 검사나 훅을 만들지 않기로 했다. 그 로드맵에 대한 결정이지만, 지도의 낡음도 새 장치보다 이미 여는 때에 견주는 쪽이 이 선택과 맞는다(뒤 문장은 추론)."
    touches: [P3]
    decides: [OQ7]
  - id: RC29
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md"
    anchor: "문서에 구조 목록을 mermaid로 적고 diagram-design이 그것을 보고 그린다"
    line: 526
    claim: "E3 방식은 구조 목록이 원본이고 그림은 그것을 보고 그린 결과다. 이 문답에는 목록을 코드와 견주는 일이 나오지 않는다."
    touches: [P1, P3]
    decides: [OQ7]
  - id: RC30
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md"
    anchor: "옛 그림에 지문만 다시 찍어도 「맞음」 이 나온다"
    line: 556
    claim: "E3 설계에서도 「맞음」이 실제보다 큰 보증으로 읽히는 문제가 나왔고, 사용자는 그림 내용까지 목록과 견주게 골랐다. 전체 지도에서는 같은 문제가 목록과 코드 사이에서 한 번 더 생긴다(뒤 문장은 추론)."
    touches: [P3]
    decides: [OQ3, OQ7]
  - id: RC31
    path: "docs/superpowers/intent/2026-12-27-project-foundation-intent.md"
    anchor: "(4) 지도와 코드의 차이 보기 — 달라진 곳을 보이고 어느 쪽을 고칠지 제안"
    line: 70
    claim: "목록과 코드를 견주는 일은 사용자가 이미 추천을 받아들인 요소다. 다듬은 안은 새 요소를 더하지 않고, 그 일을 하는 때를 로드맵 잡기로 정한다."
    touches: [P3, P4]
    decides: [OQ7, OQ9]
  - id: RC32
    path: "docs/superpowers/intent/2026-12-27-project-foundation-intent.md"
    anchor: "레포에 한개있는거야 너 도표는 각로드맵은 너 도표 내부 집합이겠지"
    line: 62
    claim: "사용자가 직접 한 말로, 전체 지도는 레포에 하나 있는 것이다. 지도를 레포에 두지 않는 대안과 부딪힌다."
    touches: [P1]
    decides: [OQ7]
  - id: RC33
    path: "docs/superpowers/specs/2026-09-20-remove-agent-transparency-design.md"
    anchor: "안 쓴다 · 무게 감축"
    line: 347
    claim: "이 레포에서 플러그인 agent-transparency 가 쓰이지 않아 지워진 앞선 예다. 되풀이되는 일에 묶지 않은 지도도 같은 길을 갈 수 있다(뒤 문장은 추론)."
    touches: [P4]
    decides: [OQ7, OQ9]
```

**확인하지 못한 것**
- 손으로 고치는 지도와 그때그때 그린 그림을 오랜 기간 나란히 잰 연구는 찾지 못했다. 추천은 양쪽을 따로 잰 자료를 이은 판단이다.
- 최신 모델로 코드에서 구조 그림을 뽑았을 때의 정확도는 모른다. devbrew 첫 시험(S8)에서 같은 모듈의 안쪽 그림을 두 세션이 따로 그리게 해 견주면, 안쪽 그림을 다시 그리는 방식이 쓸 만한지 바로 알 수 있다.
- E3 설계문서 원문은 읽지 못했다. E3 에 관한 주장은 `E3.said.md` 의 문답과 상태 파일의 기록에 기댄다.
~~~~

게이트-전 확인
- 부착 주장 15개를 전제와 대조했다. 전제와 충돌한다는 주장(hits)은 0개다
- 재검토 사유 없음 — 확인된 전제 충돌 0건
- 원문에서 확인한 것: AI PR 의 63.2% · 리팩터링 77.5% · Claude Code 48.1%(arXiv 2610.27381) / 「a stale claim is usually fixed with the change or not at all」 · 낡은 1,151개 가운데 445개가 남음(2611.29916) / Claude Code 그림의 정확도 90.9% · 상세 수준 81.8% 미달, 표본 22(2603.21178) / 평균 1.19달러 · 3분(2604.08293) / 「Don’t try to keep it synchronized with code」(matklad) / 컴포넌트 그림은 값이 있을 때만, 컨테이너 그림은 모든 팀(c4model.com) / 아키텍처 · 결정 문서 120건 4.0%(2608.20195)


사용자 선택 — 보완 (S22)

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-28) — web: enabled

## 5. 프로세스 로그

- round 1: b — 지도의 원본, 늘 읽는 글, 정할 것 목록, 화면에서 대화로 잇는 법을 정했다
- round 2: b — 지도를 다시 여는 때, 고치는 때, 첫 시험 대상을 정했다. 진행 방식은 옛날 방식이라는 답을 받았다
- round 3: b — 진행 방식을 되물어 목표와 재료만 주기로 정했다
- round 4: b — 바깥 도구, 조사 메모, 만드는 순서, 로드맵과 지도의 이름을 정했다
- round 5: b — 바꿀 때의 규칙, 다른 방향 후보, 시작 순서를 정했다. 이름은 거절됐다
- round 6: b — 이름이 다시 거절됐다
- round 7: b — ST1 을 보완으로 정했다
- round 8: b — 넣을 요소와 계약을 여는 때를 정하고 위험과 열린 질문을 확인했다
- round 9: a · b — 포화 판정의 빈 곳을 조사하고 spec-distill 과의 관계, 그림 이름을 정했다
- round 10: a · b — 두 번째 판정의 빈 곳을 확인하고 조사를 마쳤다
- round 11: b — 나눠 만들기로 정했다
- round 12: b — 독립 리뷰의 지적을 받아, 지도를 다시 여는 일을 첫 판에 넣기로 정했다
- round 13: b — 독립 리뷰의 지적을 받아, 늘 읽는 글에 지도를 고치라는 한 줄을 두기로 정했다
- 대체됨: E3 「도표와 같은 이해」 는 시작 전이다 → 설계가 승인됐고 구현 중이다 (조사 1 · 6)
- 대체됨: 「사용자가 보는 것과 에이전트가 읽는 것을 어떻게 같게 할까」 는 열려 있다 → 설계문서와 로드맵의 도표에 대해서는 2026-12-25 에 사용자가 정했다 (조사 1 · 6)
- 대체됨: Lookout 의 에픽 개요에 아키텍처 그림이 올 빈 자리가 있다 → 2026-12-25 에 E3 까지 빼기로 했다 (조사 1 · 6)
- 대체됨: 구조 요구를 모두 붙이면 떨어진다는 측정이 steering 을 짧게 둘 근거다 → 그 측정은 늘 읽는 짧은 글을 잰 것이 아니다 (조사 7)
- 확인 RC1 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#여덟 가지 모두 추천대로 할까요? — E3 는 시작 전이 아니다. 2026-12-25 에 첫 PR 계획까지 승인됐다. 상태 브랜치 `origin/conductor/2026-12-06-artifact-dashboard-brief` 의 STATUS.md(2026-12-28 20:41)는 E3 를 「구현 중」 으로 적는다
- 확인 RC2 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#문서에 구조 목록을 mermaid로 적고 diagram-design이 그것을 보고 그린다 — 사용자가 「가」 로 골랐다
- 확인 RC3 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#화면에서 목록의 줄을 누르면 그 줄을 가리키는 글이 복사되고 — 화면이 세션에 직접 글을 보내지 않는 방식에 「좋아」 라고 답했다
- 확인 RC4 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#E3까지 상자를 뺀다 (Recommended) — 에픽 화면의 「아키텍처」 상자는 E3 까지 뺀다
- 확인 RC5 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#§2 그림 파일과 확인 — mermaid 목록이 원본이고, 그림에 지문을 남기고, `diagram_check.py` 가 상자와 연결까지 견준다. 앞의 26,000바이트만 읽었다. 이 브랜치는 원격에 없다
- 확인 RC6 — 확인 — plugins/spec-distill/herdr/lookout/frame.js#export const SCREENS — 화면은 home · inbox · board · sessions 넷으로 고정이다
- 확인 RC7 — 확인 — plugins/spec-distill/scripts/lookout_install.py#SOURCE = PLUGIN_ROOT / "herdr" / NAME — spec-distill 의 폴더만 깐다
- 확인 RC8 — 확인 — plugins/spec-distill/herdr/lookout/boot.py#PLUGIN_PREFIX = "spec-distill@" — 자료는 spec-distill 의 수집기에서만 온다
- 확인 RC9 — 확인 — docs/superpowers/specs/2026-12-10-lookout-status-board-design.md#화면은 세션에 입력을 보내지 않는다. — 그대로 있다
- 확인 RC10 — 확인 — ~/.config/herdr-app/AGENTS.md#You can't: use HTML, CSS, a web view — mod 는 HTML 을 띄우지 못한다
- 확인 RC11 — 확인 — ~/.config/herdr-app/gpui-kit.d.ts#export function image(path: string): NativeElement; — SVG · PNG · JPEG 파일을 원래 색으로 싣는다
- 확인 RC12 — 확인 — ~/.config/herdr-app/herdr.d.ts#Tabs: tab.new — 첫 메시지를 준 새 세션을 띄우는 명령이 형 정의에 있다. 돌려 보지는 않았다
- 확인 RC13 — 확인 — ~/.config/herdr-app/mods/lookout/draw_graph.js#export function orderPicture — 깔린 Lookout 은 상자를 직접 그리고 누르면 onOpen 을 부른다. 이 파일은 기본 브랜치에 없다
- 확인 RC14 — 확인 — ~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/skills/diagram-design/references/type-architecture.md#Diagrams of a codebase — 근거 없는 화살표를 그리지 않는 절차가 있다
- 확인 RC15 — 확인 — ~/.claude/plugins/cache/diagram-design/diagram-design/2.6.286/skills/diagram-design/SKILL.md#Above 9 nodes, it's probably two diagrams. — 상자 9개를 넘으면 나누라고 한다
- 확인 RC16 — 확인 — plugins/spec-distill/references/existing-first.md#바깥 후보마다 보이는 정보 여섯 — 후보 조사 규칙이 있고 설계문서의 한 절을 위한 것이다
- 확인 RC17 — 확인 — plugins/spec-distill/dependencies.md#본 판 — 1.3.1 · 2026-12-08. — mattpocock-skills 에 이미 기댄다
- 확인 RC18 — 미확인 — ~/.config/herdr-app/gpui-kit.d.ts#on_click — 그림 위에 누르는 영역을 겹치는 방식은 재료만 있고 돌려 보지 않았다
- 확인 RC19 — 확인 — docs/superpowers/specs/2026-09-20-remove-agent-transparency-design.md#쓰이지 않는다. — 사용자의 설정에 켜져 있지 않았고, 제거 이유는 「안 쓴다 · 무게 감축」 이다
- 확인 RC20 — 확인 — .claude-plugin/marketplace.json#"project-init": null — 제거 기록만 남았고 지금 플러그인은 둘이다
- 확인 RC21 — 확인 — docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.audit.md#project init을 제거하는건 어때 — 사용자가 먼저 꺼냈다. 이 기록과 제거 설계문서에서 까닭은 찾지 못했다
- 확인 RC22 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#만들 것과 맡은 에픽까지만 그린다 — 로드맵 그림의 상자는 만들 것과 에픽이다. E3 설계문서에서 「모듈」 이라는 낱말은 0건이다
- 확인 RC23 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#단계는 spec-distill 의 `scripts/roadmap_status.py` 가 git 에서 계산한다 — 진행 상태를 문서에 적지 않는다
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/lookout_install.py#폴더를 통째로 새 것으로 바꾼다 — 판이 다르면 폴더 안에 넣어 둔 것은 남지 않는다
- 확인 RC25 — 확인 — shared/tests/test_switch_tables.sh#if len(plugins) == 2 — 진입 검사를 둔 플러그인 수를 둘로 고정한다
- 확인 RC26 — 미확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#SVG 를 한글까지 그대로 그린다 — E3 가 2026-12-09 시안에서 봤다고 적었다. 이 세션에서 돌려 보지는 않았다
- 확인 RC27 — 확인 — docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.md#첫 문서에 플러그인 하나가 빠져 있고 — 틀린 정보 370건(중복 포함)도 다음 줄에 있다
- 확인 RC28 — 확인 — docs/superpowers/intent/2026-12-23-stale-drift-cleanup-brief-context.md#다시 낡지 않게 하는 새 검사나 훅은 만들지 않고 정비만 한다 — 그 정비에 대한 결정이다
- 확인 RC29 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#문서에 구조 목록을 mermaid로 적고 diagram-design이 그것을 보고 그린다 — 목록을 코드와 견주는 말은 없다
- 확인 RC30 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/E3.said.md#옛 그림에 지문만 다시 찍어도 「맞음」 이 나온다 — 그림과 목록 사이의 문제다
- 확인 RC31 — 확인 — docs/superpowers/intent/2026-12-27-project-foundation-intent.md#(4) 지도와 코드의 차이 보기 — 이미 받은 요소다
- 확인 RC32 — 확인 — docs/superpowers/intent/2026-12-27-project-foundation-intent.md#레포에 한개있는거야 — 사용자가 직접 한 말이다
- 확인 RC33 — 확인 — docs/superpowers/specs/2026-09-20-remove-agent-transparency-design.md#안 쓴다 · 무게 감축 — RC19 와 같은 자리다
- 확인 RC34 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#herdr 는 자기 설정 폴더 아래의 그림 파일만 그리므로 — 수집기가 레포의 SVG 본문을 읽어 넘기고, 화면이 herdr 설정 폴더 아래에 내용의 지문을 이름으로 두고 그린다. 그림이 와도 보던 화면이 유지되는지는 구현의 첫 과제로 실제 창에서 본다고 적었다. 전체 지도의 SVG 도 같은 길로 실을 수 있다
- 확인 RC35 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#누르면 덮개 전체로 커지고 끌어서 볼 수 있다 — E3 의 누름은 그림 전체를 키우는 것이다. 그림 안의 상자를 누르는 동작은 적혀 있지 않다
- 확인 RC36 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/lookout-roadmap-views:plugins/spec-distill/herdr/lookout/main.js#const VIEWS = { home, inbox, board, sessions: sessionsView, roadmap, epic }; — 화면이 여섯으로 늘었고 목록은 여전히 코드에 고정이다. 다른 플러그인이 화면을 더하려면 이 파일을 고쳐야 한다
- 확인 RC37 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/lookout-roadmap-views:plugins/spec-distill/herdr/lookout/draw_graph.js#상자를 누르면 onOpen(번호, cx) — 누를 수 있는 상자를 직접 그리는 길이 브랜치에 있다
- 확인 RC38 — 확인 — plugins/spec-distill/herdr/lookout/main.js#class Lookout — 조사 11 과 12 의 상자 표를 파일 묶음으로 바꿔 견줬다(파일 26개, 짝 325개). 같은 상자인지 다른 상자인지가 318개 짝에서 같다. 한쪽이라도 같은 상자로 본 짝 50개 가운데 43개는 둘 다 같은 상자로 봤다. 파일 묶음이 똑같은 상자는 9개 중 5개, 이름까지 같은 상자는 3개다. 갈린 것은 schedule.js 의 자리와 lookout_github.py 를 로드맵과 묶을지 세션과 묶을지 둘이다. 한계: 같은 모델 · 같은 주문 · 상자 9개 상한 · 모듈 하나이고 그림이 아니라 표를 견줬다
- 확인 RC39 — 확인 — plugins/spec-distill/herdr/lookout/main.js#this.route = { view: route.view, pick: route.pick ?? null } — 화면의 길은 화면 이름과 고른 것 두 칸이다. 바깥 명령은 화면 이름만 받는다
- 확인 RC40 — 확인 — plugins/spec-distill/scripts/lookout_collect.py#def blank_repo — 레포 칸에 모듈이나 도표를 담는 자리가 없다. 출력 꼴 번호(SCHEMA = 2)는 store.js 의 KNOWN_SCHEMA 와 짝이다
- 확인 RC41 — 확인 — plugins/spec-distill/scripts/lookout_epics.py#import control_plane as cp — 로드맵을 읽는 몫이 spec-distill 의 모듈 일곱을 직접 import 한다. Lookout 을 spec-distill 밖으로 옮기려면 이것들이 따라와야 한다
- 확인 RC42 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#quality-gates:quality-pipeline — 같은 마켓플레이스의 다른 플러그인을 이름으로 부르고, 없으면 알리고 건너뛴다. 매니페스트에는 선언하지 않았다
- 확인 RC43 — 확인 — docs/superpowers/specs/2026-10-20-dependency-portability-design.md#Claude Code 의 plugin.json `dependencies` 는 쓰지 않는다 — 의존이 없으면 플러그인 전체가 꺼지기 때문이라고 까닭을 적었다. 이 줄은 superpowers 를 두고 한 결정이다
- 확인 RC44 — 확인 — plugins/spec-distill/tests/test_superpowers_presence.sh#no-dependencies — spec-distill 의 매니페스트에 의존 칸이 생기면 실패한다. 새 플러그인은 걸리지 않는다
- 확인 RC45 — 확인 — shared/README.md#상대 심볼릭 링크 — 플러그인끼리 같은 파일을 쓰는 길은 shared/ 의 정본을 링크로 싣는 것이다
- 확인 RC46 — 확인 — plugins/spec-distill/dependencies.md#부르는 바깥 skill — diagram-design 은 이 브랜치의 plugins/ 어디에도 없다(낱말 검색 0건)
- 확인 RC47 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#견줄 수 있게 상자마다 `data-object-id` 를 — 그림의 상자마다 mermaid 의 id 를, 연결마다 양 끝을 표시로 단다. 구조 그림에는 그릴 때 따로 달라고 한다
- 확인 RC48 — 확인 — ~/Downloads/devbrew 의 로컬 브랜치 feature/diagram-required-docs:docs/superpowers/specs/2026-12-25-diagram-required-docs-design.md#diagram-design 이 없거나 그리기가 실패하면 승인을 막지 않는다 — 까닭과 설치하는 법을 알리고 mermaid 로 대신 본다. 권장 도구로 적는다
- 확인 RC49 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#frontmatter — intent-sync · context-build · epic-conductor · lookout-open · roadmap-draft · spec-review 여섯에 disable-model-invocation 이 없다. 다른 플러그인의 skill 이 이름으로 부를 수 있다

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예 · 1단계에서 사용자는 추가 라운드를 열지 않기를 골랐다
- 결정: `## 8. 리뷰 결정` 3건 · 열린 채 남은 ask · decide 0건. 엔진은 3라운드의 5건을 열린 것으로 센다 — 문서는 고쳤지만 다음 라운드가 없어 반영을 확인받지 않았다(abf668a4#r3.1 · eb353eb4#r3.1 · f0f95e2d#r3.1 · 1677e331#r3.1 · 997c959a#r3.1)
- 라운드별 지적: 1라운드 정할 것 2 · 고칠 곳 13 · 참고 2, 2라운드 고칠 곳 6, 3라운드 정할 것 1 · 고칠 곳 4. 정할 것과 고칠 곳은 모두 반영했다. 3라운드에서 고친 글은 다시 리뷰받지 않았다(사용자가 추가 라운드를 열지 않았다)
- codex: 없음 — usage_limit_exceeded (세 라운드 모두 띄웠고 답을 받지 못했다) · 웹: Claude doc-critic-web · codex 켜짐
- degrade: codex:usage_limit_exceeded — 세 라운드 모두 다른 모델의 시각이 빠졌다
- 참고: 엔진의 끝 목록에는 41df26ba#r1.1 하나만 나왔다. 같은 자리의 다른 참고 41df26ba#r1.2 는 반복으로 세어져 빠졌다. 둘 다 brief §3 에 OQ14 · OQ15 로 적었다
- 절차와 다르게 한 것: 리뷰어에게 번들과 프로필과 지적 목록의 내용을 붙여 넣지 않고, 글자가 같은 사본 파일의 경로를 주어 읽게 했다. 옮겨 적다가 원문이 바뀌는 것을 막으려는 것이었다

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ 선택 (R1):
  > "E3 방식 그대로 (추천) — 구조를 mermaid 목록으로 적고 diagram-design 이 보고 그린다. 어긋나면 스크립트가 찾는다"
- **S3** ☑ 선택 (R1):
  > "코드에 없는 것만 (추천) — 정한 것과 까닭, 아직 안 만든 구조, 지도가 있는 자리만 늘 읽는다. 모듈의 계약은 그 모듈의 파일을 다룰 때 읽는다"
- **S4** ☑ 선택 (R1):
  > "필요한 것만 골라 보기 (추천) — 모델이 전체를 훑어 필요한 것만 올리고 뺀 것은 이름과 이유를 짧게 보인다"
- **S5** ☑ 선택 (R1):
  > "복사해 붙여 넣기 (추천) — 모듈을 누르면 가리키는 글이 복사되고 이야기 중인 세션에 붙여 넣는다"
- **S6** ☑ 선택 (R2):
  > "로드맵을 잡을 때마다 (추천) — 새 로드맵은 지도를 펴고 어느 모듈을 만들거나 바꿀지 짚는 것으로 시작한다"
- **S7** ☑ 선택 (R2):
  > "구조를 바꾸는 PR에서 (추천) — 모듈이나 연결을 바꾼 PR 이 지도도 함께 고친다. 진행 상태는 지도에 적지 않고 git 에서 계산해 모듈 위에 보인다"
- **S8** ☑ 선택 (R2):
  > "devbrew 다음 새 프로젝트 (추천) — devbrew 로 탐색과 지도를, 빈 프로젝트 하나로 조사와 결정을 시험한 뒤에 첫 판이 끝난 것으로 본다"
- **S9** 🗣 답 (R2):
  > "옛날 방식임"
- **S10** ☑ 선택 (R3):
  > "목표와 재료만 주기 (추천) — 이룰 것, 끝난 기준, 정할 것 목록, 지도를 적는 법만 준다. 조사 순서 · 묻는 방식 · 정리 형식은 모델이 정한다. 문서 틀과 알림은 없다"
- **S11** 🗣 답 (R3):
  > "그거는 보지마 그냥"
- **S12** ☑ 선택 (R4):
  > "방법만 참고하기 (추천) — 새로 설치하는 것 없이 diagram-design 과 E3 방식으로 만들고, 여러 세션을 잇는 법은 wayfinder 에서 배운다. 지도와 코드를 견주는 일은 우리가 만든다"
- **S13** ☑ 선택 (R4):
  > "모델에 맡기고 목차만 (추천) — 조사 방법과 메모 형식은 모델이 정하고 메모는 폴더 하나에 모은다. 정한 것 · 남은 질문 · 메모 링크만 목차로 둔다"
- **S14** ☑ 선택 (R4):
  > "지도 먼저, 화면은 다음 (추천) — 지도와 결정 과정을 먼저 만들어 devbrew 에 써 보고, 기다리는 일들이 머지되면 화면을 더한다"
- **S15** ☑ 선택 (R4):
  > "같은 이름 쓰기 (추천) — 지도가 있는 레포에서는 로드맵의 에픽마다 닿는 모듈을 지도의 이름으로 적는다. E3 가 머지된 뒤 spec-distill 을 고친다"
- **S16** ☑ 선택 (R5):
  > "어려운 것만 기다리기 (추천) — 되돌리기 어려운 것은 이유와 제안을 말하고 답을 받는다. 나머지는 바꾸고 이유를 알린다"
- **S17** ☑ 선택 (R5):
  > "다른 방향 후보 넣기 (추천) — 되돌리기 어려운 결정에는 모델이 먼저 떠올린 것이 무엇인지 밝히고, 방향이 다른 후보를 하나 이상 나란히 보인다"
- **S18** ☑ 선택 (R5):
  > "이 플러그인부터 (추천) — 무엇을 왜 만드는지도 여기서 이야기하고 지도를 정한다. 그 뒤 기능마다 의도 맞추기나 로드맵으로 넘어간다"
- **S19** 🗣 답 (R5):
  > "다른 이름"
- **S20** 🗣 답 (R5):
  > "더 범용적으로"
- **S21** 🗣 답 (R6):
  > "다른거"
- **S22** ☑ 선택 (R7):
  > "보완 (추천) — 전체 지도만 PR 에서 고치고, 이미 만든 모듈의 안쪽 그림은 그 모듈을 다룰 때 코드에서 다시 그린다. 로드맵을 잡을 때 바꿀 모듈을 코드와 견준다"
- **S23** ☑ 선택 (R8):
  > "후보를 그림으로 나란히 (추천) · 만들어 보고 정하기 (추천) · 아직 안 정한 곳 표시 (추천) — 「바꾸면 닿는 곳 보기」 는 고르지 않았다"
- **S24** ☑ 선택 (R8):
  > "로드맵과 설계에서도 (추천) — 모듈의 계약은 파일을 다룰 때에 더해, 로드맵이나 설계가 닿는 모듈을 짚을 때도 연다"
- **S25** ☑ 선택 (R8):
  > "이대로 가기 (추천) — 찾은 위험은 받은 답으로 모두 다룬다. 설계로 넘길 질문은 이름 · Lookout 에서 누르는 방식 · 두 세션이 같은 모듈을 그려도 비슷한지 셋이다"
- **S26** ☑ 선택 (R9):
  > "없어도 돌게 하기 (추천) — 지도와 처음 결정은 혼자서도 된다. spec-distill이 있으면 이어서 부르고, 없으면 알린다. 두 플러그인을 따로 깐다"
- **S27** ☑ 선택 (R9):
  > "이어 쓰기 (추천) — 모듈 안쪽 그림을 다시 그릴 때 이전 그림을 먼저 보고 같은 부분은 같은 이름으로 부르고, 코드가 달라진 부분만 새로 짓는다"
- **S28** ☑ 선택 (R10):
  > "여기서 조사 마치기 (추천) — 누르는 방식은 화면을 만드는 다음 판에서 시험한다. 이어서 하나로 만들지 나눠 만들지 정한다"
- **S29** ☑ 선택 (R11):
  > "나눠 만들기 (추천) — 새 플러그인을 먼저 설계하고 만든다. spec-distill과 잇기, Lookout 화면은 E3가 머지된 뒤 따로 한다. 정리 문서를 확정한 뒤 로드맵을 만든다"
- **S30** ☑ 선택 (R12):
  > "첫 판에 넣기 (추천) — 새 플러그인만으로도 로드맵을 잡기 전에 지도를 펴고 바꿀 모듈을 코드와 견줄 수 있다. E3 뒤에는 로드맵 잡기가 그것을 부른다. 첫 판에서 만들 것이 하나 늘어난다"
- **S31** ☑ 선택 (R13):
  > "한 줄 두기 (추천) — 지도가 있는 자리를 적은 곳 옆에 이 한 줄을 둔다. 막는 장치나 알림은 더하지 않는다"

## 7. 확산 원자료

- «repo» — 이 레포와 이 컴퓨터의 설치본 — audit §5 의 확인 줄에 경로와 앵커가 있다
- «diagram-design» — https://api.github.com/repos/cathrynlavery/diagram-design — 별과 유지 상태. 절차는 설치본의 글을 읽었다
- «likec4» — https://likec4.dev/dsl/views/predicates/ — navigateTo. 유지 상태는 https://github.com/likec4/likec4/releases
- «wayfinder» — https://github.com/mattpocock/skills/blob/main/skills/engineering/wayfinder/SKILL.md — 목차와 아직 또렷하지 않은 질문을 두는 법
- «the-architect» — https://github.com/Hainrixz/the-architect — 가까운 플러그인. 조사 3 에 여섯 칸이 있다
- «cc-best» — https://code.claude.com/docs/en/best-practices — 레포를 읽으면 아는 구조는 적지 말라는 안내
- «cc-memory» — https://code.claude.com/docs/en/memory — 경로를 적은 규칙이 실리는 때
- «cc-plugin-deps» — https://code.claude.com/docs/en/plugins/dependencies.md — 의존 선언. 설치와 켜기는 같은 문서 묶음의 install.md, 오류는 troubleshooting.md
- «drift-study» — https://arxiv.org/abs/2611.29916 — 맥락 파일의 의존 규칙이 깨진 비율
- «pr-docs-study» — https://arxiv.org/html/2610.27381v1 — PR 이 문서를 고치지 않은 비율
- «diagram-study» — https://arxiv.org/html/2603.21178v1 — 코드에서 뽑은 그림의 정확도
- «c4» — https://c4model.com/diagrams/component — 안쪽 그림을 권하는 때. 전체 그림은 https://c4model.com/diagrams/container

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.1 · "첫 판에 넣기 (추천)" — 지도를 되풀이해 여는 자리(D6 · D13 · D17 의 로드맵 때 견줌 · D19 의 로드맵과 설계 때 열기)가 모두 spec-distill 을 고쳐야 생기는데 D22 가 그 일을 E3 머지 뒤로 미뤄, 첫 판은 §5 가 K2 · K4 · K5 · K10 에 적은 대책 없이 끝난다. 고를 상태는 둘이다: 첫 판의 새 플러그인이 지도를 펴고 바꿀 모듈을 짚어 코드와 견주는 일을 스스로 한다 / 첫 판은 사용자가 직접 여는 것으로 두고 네 위험이 남는다고 적는다.
- D1.2 · r1 · adopt · a6484ced#r1.1 · "바로잡기 (추천)" — 넷째 Goal 「무엇이 있고 무엇을 앞으로 만들고 무엇이 아직 안 정해졌는지 한눈에 보인다」 의 근거가 S22 로 적혀 있지만 S22 는 고치는 때만 말한다. 고를 상태는 둘이다: 근거 표기를 실제로 뒷받침하는 원문으로 바꾼다 / S22 를 그대로 둔다.
- D3.3 · r3 · adopt · abf668a4#r3.1 · "한 줄 두기 (추천)" — D7 은 구조를 바꾼 PR 이 전체 지도를 고친다고 정했지만, PR 을 만드는 세션이 그 일을 알게 되는 자리가 확정 항목 어디에도 없다. D3 의 늘 읽는 글에는 정한 것과 까닭, 안 만든 구조, 지도 자리만 있고 D9 는 알림을 두지 않는다. 고를 두 상태는 늘 읽는 글에 이 규칙 한 줄을 더하는 것과, PR 에서 빠지는 것을 받아들이고 로드맵 때의 견줌에만 기대는 것이다.
- docreview 계수 — spec-distill-469f7b22/2026-12-28-project-foundation-brief-cont-c5640d3a03550909 r1: advice_new=1 · advice_repeat=1 · mc_preexisting_new=0
- docreview 계수 — spec-distill-469f7b22/2026-12-28-project-foundation-brief-cont-c5640d3a03550909 r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=1
- docreview 계수 — spec-distill-469f7b22/2026-12-28-project-foundation-brief-cont-c5640d3a03550909 r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=1
