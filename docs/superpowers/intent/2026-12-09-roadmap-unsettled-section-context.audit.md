---
type: context-audit
payload: 2026-12-09-roadmap-unsettled-section-context.md
created_at: 2026-12-09
session_id: ef8f224e-fb84-4dc8-8a69-0195142244b5
source: spec-distill context-build
---

# 로드맵이 아직 모르는 일을 미리 쪼개지 않게 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

- floor:root_problem — closed — S1 「#424 이슈 해소하고 닫자」 · S5 「좋아 진행하도록 하고」(설명을 들은 뒤 확인) (@S1)
- floor:landscape — closed — wayfinder · rolling-wave · spike 근거를 처분: wayfinder 의 「질문을 적을 수 있는가」 잣대를 취하고 절은 두지 않는다 (@S9)
- floor:skepticism — closed — ST1 verdict: refined (@S9)
- floor:blind_spot — closed — 모델 판단으로 건너뜀 — 지침 문단 몇 개를 더하는 작은 일이고 나누지 않는다. 반대 논거 점검(ST1)이 미정의 출처 셋과 막힌 일 · 흐린 일의 차이를 이미 드러냈다
- floor:open_questions — closed — OQ1–OQ4 모두 해결, 남은 열린 질문 없음 (@S11)
- derived:internal_research — closed — 내부(레포) 조사 축; 레포 주장 RC1–RC24 를 「지금 이해」와 ST1 에 싣고 그 위에서 고름 (@S2 · @S9)
- derived:assignment_invariant — closed — brief 번호(OQ 포함)는 분해안 표의 어느 에픽에 꼭 배정돼야 한다; 배정 검사는 그대로, OQ 는 조사 에픽에 배정 (@S2)
- derived:section_touchpoints — closed — 로드맵 절을 더하면 생성기 · 렌더러 · 파서 · 온톨로지 · 테스트를 함께 고친다; 템플릿을 바꾸지 않아 고칠 자리가 없다 (@S2)
- derived:graduation_path — closed — 못 정한 것이 에픽으로 올라가는 계기; 재분해 그대로, 걸음 6 에 지침 한 줄 (@S10)
- derived:context_build_measure — closed — 돌려 봐야 아는 사실을 누가 · 어디서 재나; 후보 4 지침을 같은 PR 에, 누가 재는지 묶지 않게 (@S3 · @S8)
- derived:scope_close — closed — 무엇을 하면 #424 가 닫히나 · 판 올림; 지침만으로 닫는다, 판 올림은 spec-distill 하나 (@S2 · @S12)
- derived:agent_constraints — closed — agent 15개의 도구 목록은 옛 격리 지침의 잔재; 따로 일로(이슈 #430) (@S8)

## 2. Budget

- 질문 라운드: 6 · agent dispatch: 2 · coverage-mapper 1 · codex 실호출: 0 (성공 0)
- 조사 호출 2/60 (장치별: 커버리지 1 · 맹점 0 · 반론 1 · 레포 조사 0 · 만든 조사 0 · 본체 직접 3)
- 모델 판단으로 건너뜀 — 포화 판정: 지침 문단 몇 개를 더하는 작은 일이고 나누지 않는다. 결정 다섯이 모두 사용자 답으로 닫혔고 남은 열린 질문이 없다
- 모델 판단으로 건너뜀 — 맹점 조사: 지침 문단 몇 개를 더하는 작은 일이고 나누지 않는다. 반대 논거 점검(ST1)이 미정의 출처 셋과 막힌 일 · 흐린 일의 차이를 이미 드러냈다
- 모델 판단으로 건너뜀 — 재비판: 라운드 2 · 3 의 방향 지적은 본체가 인용된 코드를 직접 열어 확인하고 사용자 결정으로 보냈고, 나머지는 원문 대조가 바로 되는 글 고침이다(라운드 1 재비판은 돌았다)
- 모델 판단으로 건너뜀 — codex: codex 사용 한도가 라운드 1 에서 소진됐다(2026-12-10 17:17 해제) — 다시 불러도 같은 실패로 끝난다

## 3. Steelman 원문

#### ST1 — 「지침만」 vs wayfinder 의 절

**dispatch 입력** — goal: S1 · 전제: P1 조사 에픽이 열린 질문을 쥘 수 있어 절 없이도 미정의 자리가 있다(orchestrator 도출) · P2 문제 빈도가 낮다(orchestrator 도출) · P3 원인은 뒤 에픽까지 칸을 다 채우는 관례다(orchestrator 도출) · P4 사용자는 장치보다 가벼운 지침을 원한다(S2 · S5 · S7) · 제약: S1–S8 원문 전량 · trigger: landscape 모순 — wayfinder 는 지도에 `Not yet specified` 절을 따로 둔다 · 열린 결정: OQ4

~~~~
case_for_alternative:
  statement: "「지침만」은 유지하되, 갈라 쓰는 잣대를 wayfinder 의 fog/ticket 시험으로 바꾼다 — 질문을 지금 정확히 적을 수 있으면, 막혀 있어도 에픽으로 둔다. 다만 경로 예약은 「없음」으로 둔다(이미 모델이 허용). 질문을 아직 적을 수 없는 뒤 일은 에픽으로 쪼개지 않고, 그 일을 막고 있는 앞 에픽(조사 에픽이든 다른 로드맵의 일이든) 블록의 범위에 흐린 한 줄로 적는다. 절은 새로 만들지 않는다."
  strongest: "#424 의 제목은 「둘 자리가 없다」이다. 원안은 그 자리를 「OQ 를 쥔 조사 에픽」 하나로만 마련한다. 그런데 wayfinder 가 따로 이름 붙인 것은 바로 OQ 로 적을 수 없는 흐린 일(fog)이다. 레포 이력에도 같은 모양이 보인다. 이 로드맵 안의 조사가 아니라 옆 로드맵이 아직 짓지 않은 글이나 구조에 기대서 갈라지거나 빠진 에픽이 있다(conductor-economy 의 E4 가르기, qg-epic 의 R8 줄이기). 원안대로면 이런 일은 둘 조사 에픽이 없어 다시 「다 잡거나 빼거나」로 돌아간다. 원안의 「결과에 기대는 뒤 일은 미리 쪼개지 않는다」는 거꾸로 너무 넓기도 하다. wayfinder 는 질문이 날카로우면 막혀 있어도 ticket 으로 둔다. qg-rethink E5 의 범위(「정하기」 다섯)는 그 꼴로 맞는 에픽이고, 미리 채워져 문제였던 것은 경로 예약뿐이다. 그래서 잣대를 「기대는가」에서 「질문을 적을 수 있는가」로, 금지 대상을 「에픽」에서 「경로 예약과 흐린 일 쪼개기」로 옮겨야 같은 지침 분량으로 #424 를 실제로 닫는다."
case_for_current:
  strongest: "사용자가 S2 에서 템플릿과 검사를 그대로 두는 「지침만」을 골랐다. 그 안에서 원안은 wayfinder 의 핵심 동작 둘을 이미 가진다. 흐린 일을 미리 쪼개지 않고, 앞이 풀리면 다음 일을 올린다(조사 에픽 범위의 「끝나면 다음 에픽을 올린다」). 그러면서 새 절, 생성기 칸, 검사 분기를 하나도 늘리지 않는다. 조사 에픽은 이미 종류 「묶음」과 흐름 「조사 — …」으로 1급 시민이다. check_counts 는 OQ 가 어느 에픽에든 배정되면 통과하므로, 모든 열린 질문에 담을 자리가 기계적으로 보장된다. 머지 뒤 재평가(걸음 6)와 재분해 절차가 이미 「새 에픽 올리기」의 길이어서, 졸업 단계도 새 장치 없이 돈다. 선례 쪽은 절을 두면서도 갱신과 졸업을 사람이 손으로 하는 지침에 맡기고 있다. aihero 는 wayfinder 가 기본으로 「comprehensively」 계획해 waterfall 문제를 낳을 수 있다고 적는다. 즉 절이 문제를 푼다는 증거는 없고, 푸는 것은 「쪼개지 말고 졸업시켜라」는 지침이다. 원안이 정확히 그것을 넣는다. 컨텍스트 쌓기에서 「brief 전에 재 본다」를 더하는 것도 실측이 경계를 바꾼 실제 사례(test-method E4 의 71.5분)를 상류에서 막는다."
premise_refutation:
  hits: [P1]
  why: "P1 은 「조사 에픽이 OQ 를 쥘 수 있어서, 따로 절이 없어도 미정 부분을 둘 자리가 있다」고 한다. wayfinder 원문(aihero.dev/skills-wayfinder.md)의 시험은 「whether you can state the question precisely now」이고, fog 는 그 정의상 아직 정확한 질문으로 적을 수 없는 것이다. OQ 는 적힌 질문이므로 fog 를 담을 수 없다. 레포 이력에도 이 로드맵 안의 조사 질문이 아니라 다른 로드맵의 아직 없는 산출물에 매달린 미정이 있다. docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md 「2026-11-22 · E1 에서 새 형식을 기본으로 켜기와 … 새 에픽 E4 로 가른다 — 그 일은 앞단 로드맵이 아직 짓지 않은 「로드맵 잡기」 글 위에 서고」가 그렇고, docs/superpowers/roadmaps/2026-11-14-qg-epic-roadmap-intent-review-brief/roadmap.md 「2026-11-24 · R8 에서 옆 로드맵의 과제 폴더 구조에 맞추는 둘 … 을 뺀다 — 그 구조를 쓰는 로드맵이 레포에 아직 없어 틀의 글자만 보고 짓게 된다」도 그렇다. 이런 미정에는 그 로드맵 안에 쥘 조사 에픽이 없다. 그래서 P1 의 「미정 부분을 둘 자리가 있다」는 질문으로 적을 수 있고 같은 로드맵 안에서 풀리는 미정에만 맞고, 그 밖으로는 넓힐 수 없다."
premise_list_challenge: "(1) P2 는 어림이 작게 잡혔다. 재분해 이력 제목만 세도 에픽을 새로 만들거나 가르거나 빼거나 범위를 다시 잡은 항목이 5개 로드맵에 걸쳐 28건 이상이다(qg-epic 8 · conductor-economy 7 · persistent 6 이상 · test-method 2 · obvious-tradeoff 2 · framing 2 · 337 1). 다만 다수는 리뷰가 미룬 일을 받는 곳 만들기와 사용자의 재결정이다. #424 의 종류, 곧 뒤에서 조사 · 측정 · 환경 확인으로 드러난 사실 때문에 바뀐 것만 고르면 10건 남짓이라는 어림과 정면으로 부딪히지는 않는다. 그래서 hit 으로 두지 않았다. 「빈도가 낮다」를 가볍게 가도 된다는 근거로 쓰기에는 분류가 제목 수준이라 약하다. (2) 빠진 전제가 있다. 원안은 「뒤 일 = 조사 결과에 기대는 일」을 깔고 있다. 그러나 미정의 출처에는 이 로드맵 안의 조사, 다른 로드맵의 산출물(위 E4 · R8), 구현 중의 실측(test-method E4 의 71.5분) 셋이 있다. 지침은 셋 모두에 「적는 자리」를 줘야 한다. (3) 빠진 전제가 하나 더 있다. 「막힌 일」과 「흐린 일」은 다르다. wayfinder 는 질문이 날카로우면 막혀 있어도 ticket 으로 둔다(「Ticket when the question is already sharp」). 원안의 「결과에 기대는 뒤 일은 미리 에픽으로 쪼개지 않는다」는 이 둘을 섞는다. P3 의 근거인 qg-rethink E5 도 범위는 날카로운 결정 목록이고, 미리 채워진 것은 경로 예약이다. 그 경로 예약은 roadmap-draft 가 모든 에픽에 「고칠 자리를 코드에서 열어 확인하고 경로 예약에 적는다」고 요구해서 생긴다. (4) P4 의 S5 · S7 은 agent 도구 제약에 대한 말이다(S8 로 #430 에 분리). 로드맵 구조의 가벼움을 직접 뒷받침하는 것은 S2 하나다. 그래도 S2 만으로 P4 는 선다. (5) trigger 가 비교 대상으로 든 「절을 두는 길」은 S2 「템플릿 · 검사는 그대로」가 이미 닫은 길이다. 그래서 대안으로 내지 않고, 절 없이 같은 효과를 내는 지침 대안으로 바꿔 세웠다. 근거로 보면 절이 지침보다 낫다는 증거는 찾지 못했다(wayfinder 도 졸업은 손 지침이다). 그러므로 S2 를 다시 열 이유는 없다고 본다. (6) 같은 입력으로 다시 불렸다는 느낌은 없다."
recommendation: refined
refined_takes: "지침만(템플릿 다섯 절 · OQ 배정 검사 · 생성기 그대로). 방향을 가르는 사실은 조사 에픽을 앞에 둔다. 조사 에픽 범위에 「끝나면 다음 에픽을 올린다」. 걸음 6 · redecompose.md 의 재평가에서 그 줄을 읽어 다음 에픽을 올린다. 컨텍스트 쌓기에서 돌려 봐야 아는 사실은 brief 를 쓰기 전에 잰다. 같은 PR 에 넣고 #424 를 닫는다."
refined_drops: "원안의 갈라 쓰는 잣대 「조사 결과에 기대는 뒤 일은 미리 에픽으로 쪼개지 않는다」를 버리고 wayfinder 의 시험으로 바꾼다. (a) 질문을 지금 정확히 적을 수 있으면, 막혀 있어도 에픽으로 둔다. 다만 경로 예약은 「없음」으로 두고 설계 승인 뒤 맞춘다. roadmap-draft 의 「에픽마다 고칠 자리를 코드에서 열어 확인하고 경로 예약에 적는다」에 이 예외 한 줄이 필요하다. (b) 적을 수 없으면 에픽으로 쪼개지 않고, 그 일을 막는 앞 에픽 블록의 범위에 흐린 한 줄로 적는다. 막는 것이 다른 로드맵의 산출물이면, 그 의존을 적은 이쪽 에픽이나 결정 기록에 적는다. 「OQ 를 쥔 조사 에픽만이 미정의 자리」라는 P1 의 가정도 버린다. OQ4(졸업 길)는 지침만 범위에서는 재분해 절차를 그대로 쓰는 쪽이 S2 와 맞는다. 다만 그 절차가 worktree · PR · 스위트 대조를 매번 요구하는 무게라는 점은 사용자에게 보이고 정하게 한다."
evidence:
  - url: "https://www.aihero.dev/skills-wayfinder.md"
    supports: alternative
    claim: "fog 와 ticket 을 가르는 시험은 「whether you can state the question precisely now, not whether you can answer it」이다. fog 는 「decisions you can tell are coming but cannot yet phrase sharply」이고, ticket 을 풀면 「anything you can now specify graduates into a new ticket」이 된다. 정의상 fog 는 적힌 질문(OQ)으로 담을 수 없다."
    touches: [P1]
    decides: [OQ4]
  - url: "https://www.aihero.dev/skills-wayfinder.md"
    supports: current
    claim: "wayfinder 는 기본으로 「plans comprehensively」하고, 뒤 ticket 이 앞의 가정에 기대면 waterfall 문제가 생길 수 있다고 적는다. 절이 있어도 다 잡는 문제가 남는다. 푸는 것은 졸업 지침이다."
    touches: [P3]
    decides: []
  - url: "https://raw.githubusercontent.com/octopus117/mattpocock-skills-adapt/main/skills/wayfinder/SKILL.md"
    supports: both
    claim: "(포크 사본) 지도에 Not yet specified 절을 두고 「Don't pre-slice the fog into ticket-sized pieces … one patch may graduate into several tickets, or none」라고 한다. 「Ticket when the question is already sharp」, 곧 날카로운 질문은 막혀 있어도 ticket 이다. 졸업은 ticket 을 풀 때 손으로 하고(「graduate any fog the answer has made specifiable」, 「Add newly-surfaced tickets (create-then-wire)」), 가벼운 이슈 생성으로 끝난다. 쪼개지 않기와 졸업은 원안과 같다. 막힌 것과 흐린 것을 가르는 점, 졸업이 가볍다는 점은 원안과 다르다."
    touches: [P1, P3]
    decides: [OQ4]
  - url: "https://en.wikipedia.org/wiki/Rolling-wave_planning"
    supports: current
    claim: "rolling-wave planning 은 「planning in waves as the project proceeds and later details become clearer」다. 먼 일은 넓은 가정과 큰 이정표로만 두고 나아가며 다듬는다. 새 구조 없이 계획 관행으로 뒤 일을 늦게 쪼개는 오래된 선례다."
    touches: [P3]
    decides: []
  - url: "https://resources.rework.com/libraries/project-management/rolling-wave-planning"
    supports: alternative
    claim: "PMI 관행에서 먼 일은 planning package 로 두고, 비용을 쓰기 전에 work package 로 바꾼다(「You can budget against a placeholder. You can't spend against one.」). 자리표시를 명시적으로 두는 꼴이다. 이차 출처라 판 · 절 번호는 확인하지 못했다."
    touches: [P1]
    decides: [OQ4]
  - url: "https://en.wikipedia.org/wiki/Spike_(software_development)"
    supports: current
    claim: "spike 는 불확실성을 줄이려 먼저 도는 조사 단위이고, 그 결과로 뒤 일을 만든다. 원안의 「조사 에픽을 앞에 두고 끝나면 다음 에픽을 올린다」와 같은 꼴의 표준 관행이다."
    touches: [P1, P3]
    decides: [OQ4]
  - url: "https://framework.scaledagile.com/spikes/"
    supports: current
    claim: "SAFe 는 spike 로 「reduce the risk of a technical approach」하고 「facts over speculation」을 앞세운다. 구현 전에 작은 실험을 먼저 돈다. 컨텍스트 쌓기에서 brief 전에 재 보라는 원안의 지침과 맞는다. 후속 일 처리 부분은 로그인 벽 뒤라 확인하지 못했다."
    touches: []
    decides: []
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/scripts/roadmap_write.py"
    anchor: "def check_counts"
    line: 602
    claim: "검사는 brief 번호가 어느 에픽 행에든 하나라도 실리면 통과한다(union 셈). 조사 에픽에 OQ 를 몰아 둬도 검사는 바뀌지 않는다."
    touches: [P1]
    decides: []
  - id: RC2
    path: "plugins/spec-distill/scripts/roadmap_model.py"
    anchor: "def field_list — 「없음」은 빈 목록"
    line: 313
    claim: "묶음 종류는 경로 예약 칸이 필수지만 값 「없음」을 빈 목록으로 받는다(REQUIRED 284줄 · b[\"reserved\"] 546줄). 막힌 에픽을 경로 예약 없이 두는 일은 템플릿 · 검사를 바꾸지 않고 지금도 된다."
    touches: [P3, P4]
    decides: []
  - id: RC3
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "에픽마다 고칠 자리를 코드에서 열어 확인하고, 경로 예약에 그 근거를 함께 적는다"
    line: 81
    claim: "로드맵 잡기가 모든 에픽에 경로 예약을 채우라고 지시한다. 조사 결과에 기대는 뒤 에픽까지 칸이 다 차는 관례(P3)의 직접 출처다."
    touches: [P3]
    decides: []
  - id: RC4
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md"
    anchor: "### E5 — 탐지 교체와 남은 기능의 처분"
    line: 65
    claim: "E5 는 의존 E4(흐름 「조사 —」)에, 순서 이유 「교체는 재기의 결과가 있어야 설계할 수 있다」인데도 경로 예약 다섯이 적혀 있다. 반면 범위 「한다」는 날카로운 결정 목록(「정하기」)이라 wayfinder 기준으로는 ticket 으로 둘 만하다. 미리 채워진 것은 경로 예약이다."
    touches: [P3]
    decides: []
  - id: RC5
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### 2026-11-22 · E1 에서 새 형식을 기본으로 켜기와 앞단 로드맵이 넘긴 셋을 새 에픽 E4 로 가른다 — 그 일은 앞단 로드맵이 아직 짓지 않은 「로드맵 잡기」 글 위에 서고"
    line: 222
    claim: "미정이 이 로드맵 안의 조사가 아니라 다른 로드맵의 아직 없는 산출물에 매달려 있었다. 이 로드맵 안에 OQ 를 쥘 조사 에픽이 없는 경우다."
    touches: [P1, P2]
    decides: []
  - id: RC6
    path: "docs/superpowers/roadmaps/2026-11-14-qg-epic-roadmap-intent-review-brief/roadmap.md"
    anchor: "### 2026-11-24 · R8 에서 옆 로드맵의 과제 폴더 구조에 맞추는 둘(답 자리 · INTENT.md 읽기)을 뺀다 — 그 구조를 쓰는 로드맵이 레포에 아직 없어 틀의 글자만 보고 짓게 된다"
    line: 184
    claim: "아직 없는 바깥 구조에 기댄 일을 미리 에픽 범위에 넣었다가 뺐다. 흐린 일을 미리 쪼갠 사례이고, 그 미정을 쥘 조사 에픽은 없었다."
    touches: [P1, P2, P3]
    decides: []
  - id: RC7
    path: "docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md"
    anchor: "### 2026-11-22 · E4 가 E1 이 넘긴 … 받는다 — 겹치지 않은 한 바퀴가 71.5분으로 나와 목표 1시간 30분을 넘었고"
    line: 98
    claim: "돌려 봐야 아는 사실(실측 시간)이 뒤늦게 에픽 범위를 바꿨다. 컨텍스트 쌓기에서 brief 전에 재 보라는 원안 지침이 겨누는 실제 사례다."
    touches: [P2]
    decides: []
  - id: RC8
    path: "plugins/spec-distill/references/redecompose.md"
    anchor: "## 2. 지금 표 — 먼저 작업 브랜치를 만든다 … 전용 worktree 로 만들고"
    line: 21
    claim: "새 에픽 올리기는 재분해 절차 전체를 탄다. 전용 worktree 브랜치, extract, AskUserQuestion, 생성기 update 와 검증 넷, 로드맵 수정 PR(6 · 스위트 대조), 사용자 머지까지다. 조사 에픽이 끝날 때마다 이 무게를 치르는 것이 OQ4 의 비용 쪽 사실이다. 4 의 「머지되거나 끝난 에픽은 건드리지 않는다」 때문에, 끝난 조사 에픽 블록의 「끝나면 다음 에픽을 올린다」 줄은 고쳐지지 않고 기록으로 남는다."
    touches: [P4]
    decides: [OQ4]
  - id: RC9
    path: "plugins/spec-distill/references/conducting-manual.md"
    anchor: "6. **머지 뒤.** 에픽이 머지될 때마다 남은 에픽을 재평가하고, 바뀔 때만 같은 폴더 `redecompose.md` 의 재분해 절차로"
    line: 16
    claim: "머지 뒤 재평가는 이미 있다. 원안의 지침 문단은 새 장치 없이 이 자리에 얹힌다. 졸업 길은 지금 재분해 절차 하나뿐이다."
    touches: [P4]
    decides: [OQ4]
  - id: RC10
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "(부재) 「실측|돌려 보|재 보|측정」 grep 0건"
    claim: "컨텍스트 쌓기 skill 본문에는 지금 brief 전에 돌려 봐야 아는 사실을 재라는 지침이 없다. 원안의 후보 4 지침이 들어갈 빈자리다(grep 기준의 부재 확인이라 다른 낱말로 적힌 지침이 있을 가능성은 남는다)."
    touches: []
    decides: []
~~~~

(builder 의 repo_claims id RC1–RC10 은 임시값이다 — 컨텍스트 쌓기 전역 번호로 RC15–RC24 에 차례로 다시 붙였다.)

**게이트-전 확인** — repo_claims: RC15–RC24 열 개 모두 확인(§5 의 확인 줄) · 부착 주장: 웹 evidence 1–6 → P1 · P3 는 본체가 원문을 다시 열지 않아 확인 못 함(부착 확인 0/7) · 재검토 자격: 열림 1건 — 전제 P1 충돌을 RC19 · RC20 으로 확인

**사용자 선택** — 보완 (S9)

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-12-09) — web: enabled
- check_verbatim_coverage.py — exit 0 (2026-12-09)

## 5. 프로세스 로그

- round 1: path (a) — 첫 조사(범위)와 본체 확인 · 재분해 이력 83건 제목 가름 · OQ1 · OQ2 질문
- round 2: path (b) — agent 도구 목록 제안을 받아 따로 할지 물음 · 이슈 #430 을 만듦
- round 3: path (b) — 반대 논거 점검 ST1 게이트
- round 4: path (b) — 졸업 길 OQ4
- round 5: path (b) — 열린 질문 목록 확인
- round 6: path (b) — 분해 판단(spec 하나로)

- 확인 RC1 — 확인 — plugins/spec-distill/scripts/roadmap_model.py#def brief_universe — §0 OQ 를 non_s 에 넣는다
- 확인 RC2 — 확인 — plugins/spec-distill/scripts/roadmap_write.py#def check_counts — 미배정이면 roadmap-table: FAIL, rc 1
- 확인 RC3 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#배정 번호 — OQ 까지 하나 이상의 에픽에 배정하라고 지시
- 확인 RC4 — 확인 — plugins/spec-distill/templates/roadmap-template.md### 에픽 — 2단계 절 다섯, 못 정한 것의 절 없음
- 확인 RC5 — 미확인 — plugins/spec-distill/scripts/roadmap_model.py#HISTORY_HEAD_RE — 파서가 절 안의 ### 만 읽는지 정규식 본문을 읽지 않았다
- 확인 RC6 — 확인 — plugins/spec-distill/scripts/roadmap_render.py#_span(lines, "## 에픽") — 생성기 · 렌더러가 절 이름을 직접 써서 범위를 자른다
- 확인 RC7 — 확인 — plugins/spec-distill/references/roadmap-ontology.md#| 로드맵 | — 로드맵 속성 넷과 갱신 길(재분해 · 로드맵 수정 PR)
- 확인 RC8 — 미확인 — plugins/spec-distill/tests/test_roadmap_model.py#roadmap-template — 테스트 목록만 받았고 단언 본문을 읽지 않았다
- 확인 RC9 — 확인 — plugins/spec-distill/references/redecompose.md### 1. 신호 — 재분해는 경계가 틀렸다는 근거로 온다(목록은 닫혀 있지 않다)
- 확인 RC10 — 확인 — plugins/spec-distill/references/conducting-manual.md#6. **머지 뒤.** — 바뀔 때만 재분해 → 승인 → 로드맵 수정 PR
- 확인 RC11 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md#### E5 — E4(흐름: 조사) 결과에 기대는 E5 가 범위 · 경로 예약까지 잘려 있다
- 확인 RC12 — 확인 — docs/superpowers/roadmaps/*/roadmap.md### 재분해 이력 — 로드맵 9 · 흐름 조사 4 · ### 92(처음 로드맵 9)
- 확인 RC13 — 확인 — plugins/spec-distill/agents/repo-researcher.md#tools: Read, Grep, Glob — agent 11개 모두 Bash 없음
- 확인 RC14 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#조사 에픽은 종류 「묶음」 — 조사 에픽 자리 있음
- 확인 RC15 — 확인 — plugins/spec-distill/scripts/roadmap_write.py#def check_counts — 번호가 어느 에픽 행에든 실리면 통과(합집합)
- 확인 RC16 — 확인 — plugins/spec-distill/scripts/roadmap_model.py#def field_list — 「없음」은 빈 목록, 묶음 종류도 경로 예약 「없음」 가능
- 확인 RC17 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#에픽마다 고칠 자리를 코드에서 열어 확인하고 — 모든 에픽에 경로 예약을 채우라는 지시
- 확인 RC18 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/roadmap.md#### E5 — 범위는 결정 목록, 미리 채워진 것은 경로 예약
- 확인 RC19 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### 2026-11-22 · E1 에서 새 형식을 기본으로 켜기와 — 다른 로드맵의 아직 없는 글에 매달린 미정
- 확인 RC20 — 확인 — docs/superpowers/roadmaps/2026-11-14-qg-epic-roadmap-intent-review-brief/roadmap.md#### 2026-11-24 · R8 에서 옆 로드맵의 과제 폴더 구조 — 아직 없는 바깥 구조에 기댄 일을 넣었다 뺌
- 확인 RC21 — 확인 — docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md#### 2026-11-22 · E4 가 E1 이 넘긴 — 실측 71.5분이 범위를 바꿈
- 확인 RC22 — 확인 — plugins/spec-distill/references/redecompose.md#2. 지금 표 — 재분해는 전용 작업 공간 브랜치에서 시작해 로드맵 수정 PR 까지
- 확인 RC23 — 확인 — plugins/spec-distill/references/conducting-manual.md#6. **머지 뒤.** — 졸업 길은 지금 재분해 하나
- 확인 RC24 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#(부재) 실측 지침 — 「실측|돌려 보|재 보|측정」 0건

- D6 검증 의무 미발동 — seed 없이 시작한 컨텍스트 쌓기라 「다시 검증할 것」 문단이 없다

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 3 · 재리뷰 카운트 2 · 추가 라운드 0 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 6건 · 열린 채 남은 항목 2건(abf668a4#r3.1 · abf668a4#r3.2 — 사용자가 「고친다」 를 골라 brief 에 적용했으나 추가 라운드를 열지 않아 리뷰로 다시 확인하지 않았다) · 답함으로 닫은 질문 1건(194dffbb#r1.1 — 확정 표지는 Step B 가 정한다)
- codex: 없음 — r1 exit_nonzero(사용 한도 소진, 호출 1 · 성공 0) · r2 · r3 model_skip · 웹: Claude doc-critic-web · codex codex 부재
- degrade: codex:사용 한도 소진(r1) · codex:모델 판단 건너뜀(r2 · r3) · doc-recritic:모델 판단 건너뜀(r2 · r3)

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ 선택 (R1 답):
  > "지침만 (권장) — OQ1: 로드맵 잡기 · 머지 뒤 재평가 자리에 지침 한두 문단, 템플릿 · 검사는 그대로"
- **S3** ☑ 선택 (R1 답):
  > "함께 넣는다 — OQ2: 후보 4 지침을 컨텍스트 쌓기 skill 에 같은 PR 로"
- **S4** 🗣 R1 중 발화:
  > "나에게 이 이슈에 대해서 설명을 먼저 해줘 내가 이해하고 설계를 할 수 있게"
- **S5** 🗣 R2 발화:
  > "좋아 진행하도록 하고 내 생각에 에이전트들에게 너무 제약을 많이 준거 같은데 그걸 다 풀어버리는건 어때 바닐라 즉 디폴트 상태로 두는거지, 나중에 진행할 거지만 devbrew내에서 꼭 필요하지 않은 에이전트들은 없애고 하나의 스킬 모듈 형태나 지침으로 놔두려 하거든"
- **S6** 🗣 R2 발화:
  > "너무 유연하지 않은게 있어서"
- **S7** 🗣 R2 발화:
  > "그리고 과거 너무 강했던 에이전트 격리 지침들이 있었어서 나온 잔재로 생각해"
- **S8** ☑ 선택 (R2 답):
  > "따로 일로 (권장) — OQ3: agent 도구 목록 풀기는 새 이슈로 남기고 나중의 agent 정리 일과 묶는다"
- **S9** ☑ 선택 (R3 답 — 반대 논거 게이트):
  > "보완 (builder·orchestrator 추천) — ST1: 지침만은 그대로, 잣대를 「질문을 지금 적을 수 있는가」로. 적을 수 있으면 막혀도 에픽(경로 예약 「없음」), 적을 수 없으면 막는 앞 에픽 · 결정 기록에 한 줄"
- **S10** ☑ 선택 (R4 답):
  > "재분해 그대로 (권장) — OQ4: 머지 뒤 재평가가 조사 에픽의 「끝나면 다음 에픽을 올린다」 줄을 읽고 재분해 절차로 간다"
- **S11** ☑ 선택 (R5 답 — 열린 질문 확인):
  > "이대로 맞다 — OQ1–OQ4 · ST1 다섯 결정, 남은 열린 질문 없음"
- **S12** ☑ 선택 (분해 판단):
  > "spec 하나로 — 분해 판단: 로드맵 없이 brief 하나 · 설계 하나 · PR 하나로 #424 를 닫는다"
- **S13** ☑ 선택 (brief 리뷰 r1 답):
  > "고친다 — 막힘 표시, 풀리면 채움 — brief 리뷰 r1: 경로 예약이 「없음」인 막힌 에픽은 범위 칸에 「막힘 — <무엇> 이 나올 때까지 시작하지 않는다」를 적어 병렬 후보에서 빼고, 막힘이 풀리면 머지 뒤 재평가가 재분해로 경로 예약을 채운다"
- **S14** ☑ 선택 (brief 리뷰 r1 답):
  > "고친다 — 에픽 범위 칸에 적기 — brief 리뷰 r1: 결정 기록 길을 빼고, 못 적는 미정은 막는 앞 에픽이나 그 결과에 기대는 가장 가까운 에픽의 범위 「안 한다」 쪽에 한 줄로 적고 열린 질문 번호도 그 에픽에 배정한다. 템플릿 · 검사는 그대로다"
- **S15** ☑ 선택 (brief 리뷰 r2 답):
  > "고친다 — 지휘 걸음 3 지침 — brief 리뷰 r2: 병렬 승인 게이트에 「범위 칸에 「막힘 —」 이 있는 에픽은 짝으로 고르지 않고 겹칠까 질문도 안 붙인다」 한 줄. 설계가 다룰 자리가 다섯이 된다. 상태 화면엔 여전히 「준비」 로 뜬다"
- **S16** ☑ 선택 (brief 리뷰 r3 답):
  > "고친다 — 「안 한다」 갈래 첫머리 — brief 리뷰 r3: 「막힘 — …」 을 범위의 「안 한다」 갈래 첫머리에 적는다고 정하고, 걸음 3 도 그 갈래에서 찾는다. 템플릿 · 검사 · 생성기는 그대로 둔다"
- **S17** ☑ 선택 (brief 리뷰 r3 답):
  > "고친다 — 걸음 3 다음 일 고르기에도 — brief 리뷰 r3: 걸음 3 의 「준비된 에픽마다 설계」 에 「범위에 「막힘 —」 이 있으면 설계를 시작하지 않는다」 한 줄을 더한다. 자리 수는 다섯 그대로이고 걸음 3 안의 줄만 하나 는다. 로드맵 안의 막힘은 의존 칸에 적는 것도 함께 안내한다"

## 7. 확산 원자료

- «wayfinder-fork» — https://raw.githubusercontent.com/octopus117/mattpocock-skills-adapt/main/skills/wayfinder/SKILL.md — wayfinder SKILL.md 포크 사본: Not yet specified 절 · 쪼개지 않기 · 졸업
- «aihero-wayfinder» — https://www.aihero.dev/skills-wayfinder.md — fog/ticket 시험 · waterfall 지적
- «rolling-wave» — https://en.wikipedia.org/wiki/Rolling-wave_planning — rolling-wave planning 정의
- «rework-rolling-wave» — https://resources.rework.com/libraries/project-management/rolling-wave-planning — planning package → work package
- «spike» — https://en.wikipedia.org/wiki/Spike_(software_development) — spike 정의
- «safe-spike» — https://framework.scaledagile.com/spikes/ — SAFe spike
- «레포» — 이 레포의 추적 파일(주소 없음) — 항목마다 RC 번호가 붙고, 자리와 판정은 §5 의 확인 줄에 있다

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.1 · "고친다 — 막힘 표시, 풀리면 채움" — 막힌 에픽의 경로 예약을 「없음」으로 비워 두면 지휘자가 그 에픽을 '겹치는 파일 없이 함께 갈 수 있다'고 읽어 병렬을 권한다. 다른 로드맵에 막힌 에픽은 의존 칸에도 그 막힘을 적을 수 없어 더 그렇다. (D5)
- D1.2 · r1 · adopt · abf668a4#r1.2 · "고친다 — 에픽 범위 칸에 적기" — 질문으로 못 적는 미정을 로드맵의 결정 기록에 한 줄로 적는 길은 지금의 읽기 검사가 받지 않는다. 그런데 검사는 그대로 둔다고 정해 두어서 두 결정이 부딪친다. (D5 · D2)
- D2.3 · r2 · adopt · abf668a4#r2.1 · "고친다 — 지휘 걸음 3 지침" — 막힌 에픽은 범위 칸에 「막힘」이라고 적으면 병렬 후보에서 빠진다고 정했지만(D8), 병렬 후보를 고르는 스크립트는 범위 칸을 읽지 않습니다. 그래서 경로 예약이 「없음」인 막힌 에픽이 오히려 '겹침 없는 짝'으로 늘 추천됩니다. 이 표시를 지휘 걸음 3 지침으로 받을지, 스크립트를 고칠지 정해야 합니다.
- D3.4 · r3 · adopt · abf668a4#r3.1 · "고친다 — 「안 한다」 갈래 첫머리" — 범위 칸은 스크립트가 「한다 … / 안 한다 …」 두 갈래로만 읽는다. 그래서 「막힘 —」 줄이나 질문으로 못 적는 미정 줄을 둘 중 어느 갈래 안에 넣는지 정해 두지 않으면, 나중에 재분해하거나 꼴을 옮길 때 그 로드맵이 거절된다. 막힘 줄을 「안 한다」 갈래 안에 두도록 정할지 정해야 한다.
- D3.5 · r3 · adopt · abf668a4#r3.2 · "고친다 — 걸음 3 다음 일 고르기에도" — 「막힘 —」 표시는 병렬 짝 고르기에서만 빠진다. 지휘자가 다음에 설계할 에픽을 고르는 자리에서는 그대로 남는다. 그래서 다른 로드맵의 산출물을 기다리는 막힌 에픽도 「준비」로 떠서 바로 설계 대상으로 골라진다. 「다음 일 고르기」에도 같은 줄을 넣을지, 아니면 그런 에픽에 의존을 적게 할지를 정해야 한다.
- D3.6 · r3 · drop · 6e5e13e7#r3.1 · "§7 은 리뷰가 고칠 수 있는 자리 밖이다(anchor_not_in_fix_anchors). 다섯째 자리(지휘 걸음 3)는 §0 · D10 · D12 에 실려 있고, 설계 단계에서 다섯 자리로 다룬다" — 다음 단계 절은 설계가 다룰 자리를 「넷」이라 하고, 사용자가 brief 리뷰에서 더한 지휘 걸음 3(병렬 승인 게이트)을 빠뜨렸다. 한눈에 절의 「다섯 자리」와도 어긋난다.
- docreview 계수 — spec-distill-59ec298a/2026-12-09-roadmap-unsettled-section-con-b2364f8ac735520c r1: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-09-roadmap-unsettled-section-con-b2364f8ac735520c r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=1
- docreview 계수 — spec-distill-59ec298a/2026-12-09-roadmap-unsettled-section-con-b2364f8ac735520c r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=1
