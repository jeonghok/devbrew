---
type: context-audit
payload: 2026-11-29-issue-337-followup-brief-context.md
created_at: 2026-11-29
session_id: 14bdb96b-8722-44ff-8939-66a68b56d5e7
source: spec-distill context-build
---

# 이슈 #337 후속 수리 — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

- floor:root_problem — closed — S1 · S2 · S3 · S11 · S16 — 처음 요청의 원문과 범위를 정한 답 (@S1)
- floor:landscape — closed — S13 — 외부 근거 셋을 받아들이고 그 밖의 수리는 외부 선례 무관 (@S13)
- floor:skepticism — closed — S6 — ST1 을 보완으로 판정 (@S6)
- floor:blind_spot — closed — S7 — 위험 12줄을 모두 싣는다 (@S7)
- floor:open_questions — closed — S15 — 열린 질문 목록을 이대로 넘긴다 (@S15)
- derived:internal_research — closed — 내부(레포) 조사 축 — 조사 1–8 이 레포 주장을 냈다; S14 — 레포 주장을 사실로 받고 미확인은 표시해 싣는다 (@S14)
- derived:prior_decision_reopen — closed — 로드맵 뒤 멈춤과 미룬 이유가 「사용자 결정」 인 행은 앞선 결정을 다시 여는 일이다(조사 1 제안); S6 · S4 · S5 · S10 — 멈춤은 보완으로 다시 정했고 옛 이름 · Law 1 은 그대로 하며 「사용자 결정」 행은 설계 대화의 표에서 정한다 (@S6)
- derived:cross_roadmap_coordination — closed — 닿는 파일 대부분을 진행 중인 다른 로드맵이 예약했고 열린 PR 넷이 판 올림과 같은 파일에 닿는다(조사 1 · 8); S8 · S12 — 알리고 고치되 열린 PR 파일만 머지 뒤로 · 지휘 도중의 멈춤은 넣지 않는다 (@S8)
- derived:issue_closing_accounting — closed — 정본이 설계문서 두 편의 미룸 표라, 하지 않기로 한 행이 남은 채 닫으려면 행마다 처분을 표에 되써야 한다(조사 1 제안); S9 — 처분을 미룸 표에 적고 닫는다 (@S9)

## 2. Budget

- 질문 라운드: 11 · agent dispatch: 26 · coverage-mapper 1 · codex 실호출: 4 (성공 1)
- 조사 호출 12/60 (장치별: 커버리지 1 · 맹점 1 · 반론 1 · 레포 조사 9 · 만든 조사 0 · 본체 직접 4)
- 포화 판정 1: 아직 — 빈 곳 3개
- 포화 판정 2: 아직 — 빈 곳 5개
- 사용자 종료(@S16) — 마지막 판정 아직

## 3. Steelman 원문

#### ST1 — 로드맵 PR 머지 뒤 같은 세션이 지휘로 이어 간다

**dispatch 입력**

- goal: S1(질문 전체 절 라운드 2 — 물은 것 「로드맵을 만든 직후 지휘자 부르는 줄을 보이고 멈추는 불편에서 바라는 쪽은 어느 것인가요?」 → 당신이 답한 것 (라벨): 「멈추지 않고 이어 간다」)
- 의심 방향: 로드맵 PR 의 머지가 확인된 턴에 멈추지 않고 로드맵을 만든 같은 세션이 지휘로 이어 간다 — 정해진 명령 줄이나 순서를 박지 않고 모델이 판단한다. 대안: 2026-11-20 의 결정대로 언제나 지휘자 명령 줄을 보이고 턴을 끝낸다
- trigger: 기존 사용자 제약과의 충돌 — 2026-11-20 사용자 결정 「언제나 명령 줄을 보이고 끝낸다 (권장)」(RC7 · RC8)
- 전제 목록:
  - P1: 로드맵을 만든 직후에 명령 한 줄을 입력하라며 멈추는 것은 사용자에게 불편이고 이번 일에서 고친다 — S1
  - P2: 그 불편은 정해진 명령 줄이나 순서를 박지 않고 모델이 판단해 잇게 고친다 — S1
  - P3: 로드맵 PR 이 머지된 턴에 같은 세션이 지휘자를 이어 불러도 지휘가 제대로 선다 — orchestrator 도출
  - P4: 로드맵을 만든 세션의 맥락을 안고 지휘를 이어 가도 지휘의 질이 떨어지지 않거나, 떨어질 만하면 모델이 끊기 좋은 자리에서 압축을 따로 권하는 것으로 충분하다 — orchestrator 도출
  - P5: 2026-11-20 의 「언제나 명령 줄을 보이고 끝낸다」 는 다시 정해도 되는 결정이다 — orchestrator 도출
- 제약 S-id 범위: S1–S5

**builder 출력 (verbatim)**

~~~~
요약: 반증된 전제는 없고(hits: []), 추천은 refined 입니다. 결정적인 사실이 하나 있습니다. 지금 머지 뒤에 보이는 것은 `/compact` 없는 지휘자 줄 한 줄뿐이고, 그 줄을 입력하면 같은 세션에서 지휘가 돕니다. 그러니 지금의 멈춤은 맥락 위생을 얻지 못하고 입력 한 번만 늘립니다. trigger 가 근거로 든 proceed-gate 34행 · 가드 2 는 이 경계에 적용되지 않습니다.

```yaml
case_for_alternative:
  statement: "2026-11-20 결정대로 머지가 확인되면 언제나 지휘자 명령 줄을 보이고 턴을 끝낸다 — 같은 턴에 지휘자를 부르지 않는다."
  strongest: "머지 판결은 백그라운드 CI 대기(최대 30분) 뒤 알림으로 온 턴에 옵니다. 그때 사용자가 자리에 없을 수 있습니다. 지휘자는 cost_class high 라서, 사람이 시작을 누르는 한 번은 비싼 장기 실행이 사용자 모르게 열리지 않게 하는 마지막 자리입니다. 또 로드맵을 만든 대화는 컨텍스트 쌓기 · 분해 승인 · PR 같은 지휘와 무관한 과정을 품고 있습니다. 긴 맥락에서 회상 · 의미 매칭이 떨어진다는 근거(Anthropic context engineering, Chroma context rot)와 '관련 없는 일 사이에는 /clear' 지침(Claude Code best practices)은 작업 경계에서 끊을 이유가 됩니다. 규칙이 하나뿐이라 락(test_finish_pr_merge.sh AC10)으로 결정론적으로 고정할 수 있고, 모델 판단의 흔들림도 없습니다."
case_for_current:
  strongest: "사용자의 goal 은 「멈추지 않고 이어 간다」 이고, 사용자는 「같은 세션이 지휘로 이어 가기를 바란다」 는 풀이를 직접 골랐습니다(intent audit 288행). 대안의 맥락 위생 논거는 지금 동작에 적용되지 않습니다. 지금 머지 뒤에 보이는 것은 /compact 없는 한 줄이고(proceed-gate 100행 「첫 줄 없이 지휘자 호출 한 줄만」), 그 줄은 「지휘자가 이 세션에서 … 이끈다」 입니다(roadmap-draft SKILL.md 246행). 맥락은 두 안에서 똑같이 이어지고, 다른 것은 사용자 입력 한 번뿐입니다. 사용자가 보고한 그 멈춤이 바로 이것입니다(「그때는 compact 이야기 하지 않았고」). 사람이 정할 자리는 이미 지났습니다. 사용자가 「머지」 를 고른 순간이 승인이고, 머지 뒤 멈춤은 새 결정을 묻지 않습니다. 지휘자 진입은 git 과 기계 상태에서 상태를 다시 세므로 대화 기억에 기대지 않습니다(epic-conductor SKILL.md 4 · 84행). 같은 세션에서 다음 slash skill 을 부르는 길도 이미 있습니다(proceed-gate 58행 「여기서 계속」). 11-20 결정은 '멈춤 두 꼴' 가운데 고른 것입니다. '이어 간다' 는 선택지에 없었고, 그 전의 같은 턴 갈래가 사라진 것도 단계를 가르면서 앞 답이 파일로 넘어오지 않았기 때문입니다(설계 154행)."
premise_refutation:
  hits: []
premise_list_challenge: |
  같은 입력의 반복은 아니다(처음 받는 방향).
  목록의 결함 · 빠진 전제는 다섯이다.

  (1) 빠진 전제 — 지금의 멈춤은 맥락 위생을 얻지 않는다.
  - 머지 뒤 줄에는 /compact · /new 가 없다(proceed-gate 100행 · roadmap-draft SKILL.md 246행).
  - 그래서 P4 는 '새 세션 대비 손해' 를 물을 일이 아니다. 지금도 같은 세션이 이어 가므로 두 안의 맥락 부담은 같다.
  - trigger 가 든 proceed-gate 34행 · 114–122행(가드 2)은 ①/② 처럼 /compact · /new 를 노출하는 자리에만 걸린다. 이 경계에는 해당하지 않는다.

  (2) 빠진 전제 — 머지된 턴은 백그라운드 알림 턴일 수 있다(pr-merge.md 3 걸음).
  - 사용자가 없는 턴에서 high cost skill 을 여는 것이 괜찮은지가 전제로 적혀 있지 않다.
  - CLAUDE.md 는 high 클래스에 규모 공시 뒤 진행을 요구하고, 지출 승인은 묻지 않는다. 지휘자 진입도 규모를 공시한다. 그러니 같은 턴 진입은 규칙과 충돌하지 않는다. 다만 전제로 밝혀야 한다.

  (3) 빠진 전제 — 이어 갈 수 없는 판결이 있다.
  - MERGED 지만 「머지 뒤 origin 을 받지 못했다」 줄이 있으면 지휘자가 기본 브랜치에서 로드맵을 찾지 못한다.
  - NONE · 직접 머지 · PR 건너뜀 갈래에서는 머지가 아직 안 됐다.
  - 이 갈래들은 이어 가기 대상이 아니다. P3 은 '머지가 확인되고 origin 을 받았을 때' 로 좁혀야 한다.

  (4) P4 의 둘째 절 「끊기 좋은 자리에서 압축을 권한다」 는 지금 구현에 그 자리가 없다.
  - 끊기 좋은 자리 목록(conducting.md 36행 · conducting-resume.md)은 '승인 뒤 계획 agent 를 보낸 직후' 같은 지휘 중간뿐이다.
  - 로드맵 잡기에서 지휘로 넘어가는 이음매 자체는 목록에 없다.
  - 지휘 세션이 41만 토큰까지 찬 기록이 있다(leader-step-guides 설계 667행). 이음매에서 모델이 맥락이 무겁다고 판단할 때만 압축을 권하는 길이 필요하다. 그것이 없으면 P4 의 '충분하다' 는 근거가 없다.

  (5) P2 「박지 않고 판단」 은 CLAUDE.md 「기본은 X, 일의 모양이 다르면 모델이 판단하고 이유를 적는다」 와 같이 읽어야 한다.
  - 기본값 없이 순수 판단만 두면 지금 락(test_finish_pr_merge.sh 68–69행 · proceed-gate 100행 문장)을 무엇으로 바꿀지 정할 수 없다.
  - 그래서 '기본 = 같은 턴에 이어 간다, 예외는 판단과 이유' 꼴이 전제에 빠져 있다.

  P5 는 오히려 더 강하게 지지된다.
  - 11-20 물음의 선택지는 「언제나 명령 줄을 보이고 끝낸다」 · 「머지된 턴에 물어본다」 둘이었다. 이어 가는 선택지는 없었다(설계 595행).
  - 권장한 이유도 적혀 있지 않다.
recommendation: refined
refined_takes: |
  원안에서 취하는 것:
  - 로드맵 PR 머지가 확인된 턴(MERGED 이고 origin 을 받음)에는 기본으로 같은 세션 · 같은 턴에 지휘자(/spec-distill:epic-conductor <로드맵>)를 이어 부른다.
  - 그 여부와 방식은 박힌 글자가 아니라 모델이 상황을 보고 정하고, 예외를 고르면 이유를 한 줄 적는다.
  - 지휘자는 git · 기계 상태에서 다시 세므로 대화 기억에 기대지 않는다.
  - 같은 세션 진입 선례는 proceed-gate 의 「여기서 계속」 처럼 slash skill 을 이 세션에서 부르는 꼴이다.
refined_drops: |
  버리는 것:
  - 「언제나 명령 줄을 보이고 턴을 끝낸다 — 같은 턴에 지휘자를 부르지 않는다」(pr-merge.md 3행 · 설계 154행)와 이를 무는 락(test_finish_pr_merge.sh 68–69행)은 버린다.
  - proceed-gate 100행의 「로드맵 잡기의 정상 끝은 첫 줄 없이 지휘자 호출 한 줄만 보인다」 도 버린다.
  - 원안에서 경계 없이 열려 있던 것도 버린다. 대신 다음 셋을 판단의 경계로 둔다.
    - origin 을 받지 못했거나 머지되지 않은 판결(NONE · 직접 머지 · 건너뜀)에서는 이어 가지 않고 지금처럼 줄과 사유를 보인다.
    - 이음매에서 맥락이 무겁다고 모델이 판단하면, 그때만 /compact 와 지휘자 줄을 권하고 끝낸다. 지휘 쪽 끊기 좋은 자리에 이 이음매를 더한다.
    - 알림 턴에 이어 갈 때도 지휘자의 규모 공시가 첫 출력으로 나간다.
evidence:
  - url: "https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents"
    supports: both
    claim: "토큰이 늘수록 모델이 맥락에서 정보를 회상하는 능력이 떨어진다(context rot). 맥락은 「finite resource with diminishing marginal returns」 다. compaction 은 「the first lever in context engineering to drive better long-term coherence」 다. 긴 맥락은 위험이지만 압축으로 다루는 것이 1차 수단이다."
    touches: [P4]
    decides: [OQ6]
  - url: "https://trychroma.com/research/context-rot"
    supports: alternative
    claim: "18개 LLM 에서 입력 길이가 늘면 단순 과제도 성능이 고르지 않게 떨어지고, 방해 정보가 많을수록 악화된다. 지휘와 무관한 앞 대화를 안고 가는 비용의 근거다."
    touches: [P4]
    decides: [OQ6]
  - url: "https://code.claude.com/docs/en/best-practices"
    supports: both
    claim: "대화는 맥락 창이 차기 전에 자동으로 압축되고 1M 창이라 맥락이 바닥나는 일은 드물다. 그래도 「/clear between unrelated tasks」 와 집중된 맥락이 더 좋은 답 · 더 낮은 비용을 준다. 이어 가도 깨지지는 않지만, 무거우면 이음매에서 끊는 판단이 값을 한다."
    touches: [P4]
    decides: [OQ6]
  - url: "https://docs.langchain.com/oss/python/langgraph/human-in-the-loop"
    supports: both
    claim: "interrupt 는 외부 입력이 필요한 특정 지점에서 실행을 멈추고 입력을 기다리는 장치다. 멈춤은 사람의 결정이 필요한 자리에 두는 것이 prior-art 다. 이 경계에서는 그 결정(머지)이 이미 끝났다."
    touches: []
    decides: [OQ6]
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md"
    anchor: "**머지 뒤.** 머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을 끝낸다"
    line: 3
    claim: "지금 동작은 MERGED 면 언제나 지휘자 줄을 보이고 턴을 끝내며 같은 턴에 부르지 않는다. 같은 문단은 MERGED 여도 「머지 뒤 origin 을 받지 못했다」 면 그 줄을 함께 보인다(지휘자가 로드맵을 못 찾는 갈래)."
    touches: [P3, P5]
    decides: [OQ6]
  - id: RC2
    path: "docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md"
    anchor: "물음 「로드맵 PR 이 머지된 뒤를 어떻게 할까요?」 … 「언제나 명령 줄을 보이고 끝낸다 (권장)」"
    line: 595
    claim: "11-20 물음의 선택지는 「언제나 명령 줄을 보이고 끝낸다」(권장) · 「머지된 턴에 물어본다」 둘이었고, '묻지 않고 이어 간다' 는 없었다. 권장 이유도 적혀 있지 않다."
    touches: [P5]
    decides: [OQ6]
  - id: RC3
    path: "docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md"
    anchor: "앞 단계의 끝 질문에서 무엇을 골랐는지는 읽지 않는다"
    line: 154
    claim: "단계를 가른 뒤 로드맵 잡기는 앞 단계의 「여기서 계속」 답을 읽지 않는다. 그 전의 '여기서 계속이면 머지된 턴에 지휘자를 바로 부른다' 갈래가 사라진 것은 이 구조 변화 때문이고, 이어 가기 자체에 대한 반대 근거는 아니다."
    touches: [P5]
    decides: [OQ6]
  - id: RC4
    path: "plugins/spec-distill/skills/roadmap-draft/SKILL.md"
    anchor: "이 줄이 지휘자를 부르는 명령이다 — 지휘자가 이 세션에서 로드맵의 에픽들을 끝까지 이끈다"
    line: 246
    claim: "지금도 지휘자는 로드맵을 만든 바로 그 세션에서 돈다. 멈춤은 맥락을 비우지 않고 입력 한 번만 더한다."
    touches: [P3, P4]
    decides: [OQ6]
  - id: RC5
    path: "plugins/spec-distill/references/proceed-gate.md"
    anchor: "로드맵 잡기의 정상 끝은 첫 줄 없이 지휘자 호출 한 줄만 보인다"
    line: 100
    claim: "이 경계는 정본에서도 /compact · /new 첫 줄이 없는 예외로 적혀 있다. 그러니 34행(① 「맥락을 비우고 다음 단계를 넓게 시작한다」)과 114–122행(가드 2 — /compact · /new 노출 뒤 같은 턴 진행 금지)의 까닭은 이 경계에 걸리지 않는다. 이 문장도 바꿀 대상이다."
    touches: [P4, P5]
    decides: [OQ6]
  - id: RC6
    path: "plugins/spec-distill/references/proceed-gate.md"
    anchor: "**기타 칸 — 「여기서 계속」.** … 다음 세션 줄이 슬래시 줄 … 이면 그 skill 을 같은 인자로 이 세션에서 부른다"
    line: 58
    claim: "명령 줄을 노출하지 않고 다음 slash skill 을 같은 세션에서 부르는 선례가 정본에 이미 있다. 정본은 이것을 '게이트를 건너뛴 것이 아니다' 로 규정한다."
    touches: [P3]
    decides: [OQ6]
  - id: RC7
    path: "plugins/spec-distill/skills/epic-conductor/SKILL.md"
    anchor: "다시 불러도 git 과 기계 상태에서 상태를 다시 계산해 같은 자리에서 잇고"
    line: 4
    claim: "지휘자 진입은 대화 기억이 아니라 git · 기계 상태에서 상태를 다시 센다. 84행은 「worktree 안에서 시작했다」 가 나와도 새 세션을 열라고 하지 않는다고 적는다. 같은 세션 진입에 구조적 장애가 없다."
    touches: [P3]
    decides: [OQ6]
  - id: RC8
    path: "plugins/spec-distill/references/conducting-resume.md"
    anchor: "승인 뒤 계획 agent 를 보낸 직후처럼 끊기 좋은 자리에서 맥락이 무거우면"
    line: 2
    claim: "지휘 쪽 압축 권유 자리는 지휘 중간(계획 agent 를 보낸 직후 등. conducting.md 36행도 같다)뿐이고, 로드맵 잡기에서 지휘로 넘어가는 이음매는 없다. P4 의 '모델이 끊기 좋은 자리에서 압축을 권한다' 는 이 이음매에서는 아직 장치가 없다."
    touches: [P4]
    decides: [OQ6]
  - id: RC9
    path: "plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md"
    anchor: "3. **머지.** … Bash 도구의 백그라운드 실행으로 돌린다 … 알림이 온 턴에 출력의 `[spec-distill]` 줄을 그대로 보이고 판결대로 잇는다"
    line: 104
    claim: "머지 판결은 CI 대기(최대 30분) 뒤 백그라운드 알림 턴에 온다. 같은 턴 이어 가기는 사용자가 자리에 없을 수 있는 턴에서 high cost skill 을 연다는 뜻이다."
    touches: [P3]
    decides: [OQ6]
  - id: RC10
    path: "plugins/spec-distill/tests/test_finish_pr_merge.sh"
    anchor: "lacks '여기서 계속'                          # 같은 턴에 지휘자를 부르는 갈래가 없다"
    line: 68
    claim: "AC10 락이 같은 턴 갈래의 부재(68행)와 「머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을 끝낸다」(69행)를 고정한다. 방향을 바꾸면 이 락을 고쳐야 하고, 순수 판단만 두면 대신 물 문장이 없다."
    touches: []
    decides: [OQ6]
  - id: RC11
    path: "docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md"
    anchor: "설계 대화가 끝난 자리에서 맥락이 41만 토큰이어서 사용자가 압축하고 지휘자를 다시 불렀다"
    line: 667
    claim: "지휘 세션은 실제로 수십만 토큰까지 찬다. 앞단 대화를 안고 들어가면 무거워지는 시점이 앞당겨질 수 있다. 같은 문서 660행은 사용자 보고(「로드맵을 만든 직후 … 그때는 compact 이야기 하지 않았고」 · 「하드코딩으로 고치려 하지 마」)를 싣는다."
    touches: [P1, P4]
    decides: [OQ6]
  - id: RC12
    path: "docs/superpowers/intent/2026-11-29-issue-337-followup-intent.audit.md"
    anchor: "내가 읽은 것: 「로드맵을 만든 직후에는 멈추지 않고 같은 세션이 지휘로 이어 가기를 바란다.」 — 고름"
    line: 288
    claim: "「같은 세션이」 이어 간다는 것은 orchestrator 의 추론이 아니라 사용자가 고른 풀이다. 42–47행의 답(「멈추지 않고 이어 간다」 · 「글자를 박지 말고 판단하게」)과 함께 P1 · P2 의 원문 근거다."
    touches: [P1, P2]
    decides: [OQ6]
```

모든 경로는 레포 루트 `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/issue-337-followup/` 기준입니다. 핵심 파일:
- `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/issue-337-followup/plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md`
- `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/issue-337-followup/plugins/spec-distill/skills/roadmap-draft/SKILL.md`
- `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/issue-337-followup/plugins/spec-distill/references/proceed-gate.md`
- `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/issue-337-followup/plugins/spec-distill/references/conducting-resume.md`
- `/Users/jeonghokim/Downloads/devbrew/.claude/worktrees/issue-337-followup/plugins/spec-distill/tests/test_finish_pr_merge.sh`

Sources:
- [Anthropic — Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)
- [Chroma — Context Rot](https://trychroma.com/research/context-rot)
- [Claude Code — Best practices](https://code.claude.com/docs/en/best-practices)
- [LangGraph — Human-in-the-loop](https://docs.langchain.com/oss/python/langgraph/human-in-the-loop)
~~~~

**게이트-전 확인**

- 리포 주장 12 중 확인 12 — RC239–RC250(조사 11 의 RC1–RC12). RC250 은 조사가 댄 줄(288행)이 리뷰 인용이고 그 답 줄은 60행이다 — 내용은 일치한다.
- 부착 주장: evidence 1(Anthropic context engineering) → P4 — 확인(원문에 그 글자가 있다 · 충돌 아님 — 긴 맥락은 위험이지만 압축이 1차 수단이라고 적는다)
- 부착 주장: evidence 2(Chroma context rot) → P4 — 확인(원문에 그 글자가 있다 · 충돌 아님 — P4 의 둘째 절(무거우면 압축을 권한다)이 받는다)
- 부착 주장: evidence 3(Claude Code best-practices) → P4 — 확인(원문에 그 글자가 있다 · 충돌 아님)
- 비부착: evidence 4(LangGraph human-in-the-loop) — 확인하지 않았다(부착이 없다)
- 리포 주장의 부착(RC1 → P3 · P5, RC2 → P5, RC3 → P5, RC4 → P3 · P4, RC5 → P4 · P5, RC6 → P3, RC7 → P3, RC8 → P4, RC9 → P3, RC11 → P1 · P4, RC12 → P1 · P2) — 모두 확인, 충돌을 주장하는 것은 없다(hits 빈 목록)
- 근거 4 중 부착 3 · 리포 주장 12 중 확인 12
- 재검토 자격: 재검토 사유 없음 — 확인된 전제 충돌 0건

**사용자 선택**

- S6 — 「보완 (builder·orchestrator 추천)」. 버림은 builder 의 refined_drops 그대로다.

## 4. 게이트 실행 기록

- check_brief.py gate — pass (2026-11-30 — brief 리뷰 4라운드의 수정 뒤 다시) — web: enabled
- check_verbatim_coverage.py — exit 0 (2026-11-30) — 빠진 발화 0 · 출처 어긋남 0
- roadmap_write.py check(위험 번호) — brief-risk: OK (2026-11-30)

## 5. 프로세스 로그

- round 1: path (a) · (b) — 첫 질문 앞에 조사 여덟(범위 조사 하나 · 레포 조사 일곱)과 맹점 조사를 돌리고 주장마다 본체가 그 자리를 읽었다. 넣을 범위 넷을 물었다(#277 · #321 · 작은 수리 후보 · 옛 이름 · Law 1 낱말)
- round 2: path (b) — 반대 논거 절차(ST1) — 로드맵 PR 머지 뒤 같은 세션이 지휘로 이어 가는 방향을 「보완」 으로 판정받았다
- round 3: path (b) — 위험 12줄의 처분 · 겹치는 파일의 처리 · 이슈를 닫는 방식 · 보이는 글자와 동작 항목을 여쭙는 방식
- round 4: path (a) · (b) — 걸으며 겪은 둘을 본체가 읽고, 넣을지 · 지휘 도중의 멈춤 · 외부 근거의 처분 · 레포 주장의 처분을 물었다
- round 5: path (b) — 열린 질문 목록 확인. 포화 판정 1 은 「아직」 이었고 빈 곳 셋을 조사했다(조사 14–16)
- round 6: path (b) — 포화 판정 2 도 「아직」 — 빈 곳이 모두 넣지 않기로 한 항목에 관한 것이라 사용자에게 돌아갔고, 사용자가 넣지 않고 조사를 마치기로 골랐다
- round 7: path (b) — 분해 판단 — 여럿으로 나눈다
- round 8: path (b) — brief 리뷰 1라운드의 결정 둘(작은 수리 268-11 을 예외로 밝히고 유지 · 기다리는 항목의 받는 곳을 고쳐 적는다)을 받았고 요약의 빠짐 둘을 고쳤다
- round 9: path (b) — brief 리뷰 2라운드의 결정 둘(받는 곳에는 그 수리를 실제로 할 곳만 적는다 · 이어 가기의 둘째 경계를 옆 로드맵의 설계에 맞춘다)을 받았고, 사용자 선택 줄에 붙어 있던 판 올림 구절을 모델 추론 줄로 내렸다
- round 10: path (b) — brief 리뷰 3라운드(codex 가 돌았다)의 결정 둘(알림 턴에도 진입 검사를 거친 뒤 규모를 보인다 · 옛 표의 받는 곳에는 기존 열린 이슈 번호를 쓴다)을 받았고, 요약의 단정 둘 · 사용자 선택 줄에 섞인 설계 설명 · 받는 곳 첫 결정의 설명 · 열린 PR #356 의 빠짐을 고쳤다. 재리뷰 상한에 닿아 사용자가 추가 라운드 1회를 열었다
- round 11: path (b) — brief 리뷰 4라운드(추가 라운드 — codex 는 사용 한도로 돌지 못했다)의 결정 셋(머지 선택지 글이 지휘 시작을 밝힌다 · 이슈는 이 일이 맡은 항목이 모두 끝난 뒤에 닫는다 · 이유 문장 열넷의 처분을 테스트 정리 로드맵에 알린다)을 받았고, 근거 줄 둘의 단정을 고쳤다. 사용자가 추가 라운드를 더 열지 않기로 해 이 라운드에 고친 글은 리뷰가 다시 보지 않았다
- 끝 게이트: 사용자가 「확정하고 /compact 후 로드맵 잡기로」 를 골랐다 — 사용자 출처 항목 스물넷을 확정으로 바꿨다(2026-11-30). 읽어 보기(냉독)는 돌지 못한 채 넘겼다
- 조사 주장의 본체 확인: 레포 주장 280개 — 확인 272 · 미확인 8 · 반증 0. 웹 주장 셋은 1차 자료에서 그 글자를 확인했다(Chroma 보고서는 앞 3분의 2 만 원문으로 읽었다). 반대 논거가 든 넷째 웹 근거(LangGraph 의 사람 개입 문서)와 맹점 조사가 든 웹 근거(승인 피로 · 큰 변경의 리뷰 · 압축에서 사라지는 대화 속 경계)는 본체가 확인하지 않았고 결과물에 근거로 싣지 않았다
- 바깥에 올린 것: 이슈 #267 에 댓글 둘(걸으며 겪은 둘의 기록과 넓어진 펜스 사실) — 사용자가 고른 선택지(S11 · S16)에 든 일이다
- 이 브랜치에 기본 브랜치를 합친 로컬 머지 커밋이 하나 있다(PR #346 을 들이려고 — 푸시하지 않았다)

- 확인 RC228 — 확인 — plugins/spec-distill/.claude-plugin/plugin.json#"version": "10.2.0" (줄 4) — 지금 판은 10.2.0 이다
- 확인 RC229 — 확인 — shared/suite-lock/suite_lock.py#def lock_path(machine_dir) -> Path: (줄 47) — PR #346 의 변경(스위트 잠금 정본을 shared 로)이 이 작업 트리에 들어 있다
- 확인 RC230 — 확인 — docs/superpowers/specs/2026-11-18-official-switches-state-design.md#`#337` — 이 설계문서 미룸 표에서 받는 곳이 이 이슈인 행은 10개다
- 확인 RC231 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#| #337 | — 이 설계문서 미룸 표에서 받는 곳이 이 이슈인 행은 29개다
- 확인 RC1 — 확인 — plugins/spec-distill/CHANGELOG.md### [9.3.4] — 2026-11-26 / ### Deprecated — 「둘 다 다음 minor 판에서 지운다(이슈 #3… (줄 79) — 주장과 일치 (조사 1 의 RC1)
- 확인 RC2 — 확인 — plugins/spec-distill/CHANGELOG.md### [10.0.0] — 2026-11-26 · ## [10.1.0] — 2026-11-29 · ## [10.2.0] — 20… (줄 3) — 주장과 일치 (조사 1 의 RC2)
- 확인 RC3 — 확인 — plugins/spec-distill/scripts/state_path.py#def main — `old_name = sub == OLD_STATE_COMMAND` / 「옛 이름 — 한 판 동안 PR #… (줄 436) — 주장과 일치 (조사 1 의 RC3)
- 확인 RC4 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#「`get` · `check-path` 의 키 자리에 온 옛 키 이름을 알리고, argparse 가 받게 새 키 글자로 바꾼다… (줄 645) — 주장과 일치 (조사 1 의 RC4)
- 확인 RC5 — 확인 — plugins/spec-distill/CHANGELOG.md### [9.3.0] ### Removed — 「설정 파일의 옛 키 `interview_dir` 는 그대로 읽는다」 (줄 159) — 주장과 일치 (조사 1 의 RC5)
- 확인 RC6 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md### 남는 한계 — 「옛 판의 skill 을 실은 세션이 새 판과 함께 돌 수 있다(K6 — 세션은 시작 때의 판을 쓴다)」 (줄 455) — 주장과 일치 (조사 1 의 RC6)
- 확인 RC7 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md### 결정 기록 — 「로드맵 PR 이 머지된 뒤를 어떻게 할까요?」 … 「언제나 명령 줄을 보이고 끝낸다 (권장)」 (줄 595) — 주장과 일치 (조사 1 의 RC7)
- 확인 RC8 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#8. **PR 과 머지 · 지휘자 줄.** — 「같은 턴에 지휘자를 부르는 갈래는 두지 않는다(사용자 결정 — 리뷰 3라운드 … (줄 154) — 주장과 일치 (조사 1 의 RC8)
- 확인 RC9 — 확인 — plugins/spec-distill/tests/test_finish_pr_merge.sh## AC10 — … `lacks '여기서 계속'` · `has '머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을… (줄 63) — 주장과 일치 (조사 1 의 RC9)
- 확인 RC10 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#**머지 뒤.** 머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을 끝낸다 … 같은 턴에 지휘자를 부르지 않는다. (줄 3) — 주장과 일치 (조사 1 의 RC10)
- 확인 RC11 — 확인 — plugins/spec-distill/references/proceed-gate.md### Step B 표 ① — 「얻음: 맥락을 비우고 다음 단계를 넓게 시작한다 · 내줌: 이 대화의 세부는 요약과 문서에 적힌… (줄 34) — 주장과 일치 (조사 1 의 RC11)
- 확인 RC12 — 확인 — plugins/spec-distill/references/proceed-gate.md#**지휘자 아래 — 승인 질문 하나.** — 「같은 턴에 지휘 세션이 계획 agent 를 보낸다 … 압축(`/compact`)… (줄 60) — 주장과 일치 (조사 1 의 RC12)
- 확인 RC13 — 확인 — plugins/spec-distill/references/proceed-gate.md### 재결정 규약 (P23) — 「뒤집은 항목은 *원래 / 재결정 / 근거* 세 칸으로 산출물에 남긴다」 (줄 127) — 주장과 일치 (조사 1 의 RC13)
- 확인 RC14 — 확인 — docs/testing.md### 지우기 · 합치기 · 줄이기의 승인과 기록 — 「PR 하나가 묶음 하나이고 승인도 한 번이다」 (줄 179) — 주장과 일치 (조사 1 의 RC14)
- 확인 RC15 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md### 미룸 — 「시험이 글자로 무는 이유 문장 열넷 … 확인을 지우거나 줄이는 일은 `docs/testing.md` 의 표와 … (줄 490) — 주장과 일치 (조사 1 의 RC15)
- 확인 RC16 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md### 미룸 — 「`agents/coverage-mapper.md` 의 데이터 문장 … 보안 리뷰 묶음을 다시 열지 않는다」 (줄 504) — 주장과 일치 (조사 1 의 RC16)
- 확인 RC17 — 확인 — CLAUDE.md#**Persona 파일은 보안-민감 코드.** Reviewer persona를 약화(규칙 제거, 임계치 완화)하는 PR은 보안… — 주장과 일치 (조사 1 의 RC17)
- 확인 RC18 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md### 미룸 — LOST 사유의 `inside_root` 절대경로(홈 경로) 행 · `\\uXXXX` 리뷰 기준 ③ 행 — 미룬… (줄 497) — 주장과 일치 (조사 1 의 RC18)
- 확인 RC19 — 확인 — .claude/context-inputs/pr-357-files.txt#plugins/plugin-audit/.claude-plugin/plugin.json … plugins/spec-distill… (줄 4) — 주장과 일치 (조사 1 의 RC19)
- 확인 RC20 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md### 미룸 (표 — 받는 곳 칸 `#337`) (줄 466) — 주장과 일치 (조사 1 의 RC20)
- 확인 RC21 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md### 미룸 — 「`test_governance_no_capability_caps.sh` 가 두 글자를 따로 박고 있어, `CL… (줄 489) — 주장과 일치 (조사 1 의 RC22)
- 확인 RC22 — 확인 — CLAUDE.md#지금 막는 자리: 인터뷰 brief 는 `check_brief.py` 가 구조로 막는다. (줄 24) — 주장과 일치 [337-본문-Law1낱말] (조사 2 의 RC1)
- 확인 RC23 — 확인 — plugins/spec-distill/scripts/state_path.py# if old_name: # 옛 이름 — 한 판 동안 PR #332 앞과 같게 돈다(옛 의도 폴더 · 옛 꼴 이름), 알림 한… (줄 437) — 주장과 일치 [337-본문-옛이름-interview-state] (조사 2 의 RC2)
- 확인 RC24 — 확인 — plugins/spec-distill/scripts/repo_defaults.py# if a == legacy_names.OLD_SETTING_KEY: (줄 658) — 주장과 일치 [337-본문-옛이름-interview_dir인자] (조사 2 의 RC3)
- 확인 RC25 — 확인 — plugins/spec-distill/tests/test_stage_words.sh# return not rel.endswith(".py") and bool(LAYER.search(line)) and "옛 " … (줄 88) — 주장과 일치 [337-본문-M2-옛한줄] (조사 2 의 RC4)
- 확인 RC26 — 확인 — plugins/spec-distill/scripts/repo_defaults.py# for line in result["notices"] + result["warnings"]: (줄 712) — 주장과 일치 [337-본문-M3-알림반복] (조사 2 의 RC5)
- 확인 RC27 — 확인 — plugins/spec-distill/scripts/state_path.py# new_rel, old_rel = rd.intent_dirs(result) (줄 253) — 주장과 일치 [337-본문-M3-Python길버림] (조사 2 의 RC6)
- 확인 RC28 — 확인 — plugins/spec-distill/tests/test_legacy_literals.sh#STEM = re.compile(r"(?<!-)-interview(?=[\\"'])") # 줄기를 짓는 문자열 조각 — 문자열… (줄 33) — 주장과 일치 [337-본문-M4-fstring맹점] (조사 2 의 RC7)
- 확인 RC29 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#if [ -n "$RAW_A" ] && [ "$(dirname -- "$RAW_A")" != "$idir" ]; then no… (줄 74) — 주장과 일치 [337-본문-M5-literal제외링크] (조사 2 의 RC8)
- 확인 RC30 — 확인 — plugins/spec-distill/scripts/control_plane.py# if old_rel is not None and old_rel.strip("/") != new_rel.strip("/"): (줄 773) — 주장과 일치 [337-본문-M6-대소문자겹침] (조사 2 의 RC9)
- 확인 RC31 — 확인 — plugins/spec-distill/scripts/legacy_names.py#def roadmap_folder_name(brief_name: str) -> str | None: (줄 78) — 주장과 일치 [337-본문-M7-roadmap_folder_name] (조사 2 의 RC10)
- 확인 RC32 — 확인 — plugins/spec-distill/templates/interview-audit-template.md#payload: <YYYY-MM-DD>-<kebab-topic>-context.md (줄 3) — 주장과 일치 [337-본문-M9-audit템플릿예시] (조사 2 의 RC11)
- 확인 RC33 — 확인 — plugins/spec-distill/templates/interview-brief-template.md#audit_file: <YYYY-MM-DD>-<kebab-topic>-context.audit.md # basename만 (같… (줄 10) — 주장과 일치 [337-본문-M9-brief템플릿예시] (조사 2 의 RC12)
- 확인 RC34 — 확인 — plugins/quality-gates/scripts/intent_origin.py# link = frontmatter_value(text, "source_intent") (줄 812) — 주장과 일치 [337-본문-머리키값없음-qg] (조사 2 의 RC13)
- 확인 RC35 — 확인 — plugins/spec-distill/scripts/roadmap_model.py# out.setdefault(key.strip(), value.strip()) (줄 74) — 주장과 일치 [337-본문-머리키값없음-sd] (조사 2 의 RC14)
- 확인 RC36 — 확인 — plugins/spec-distill/tests/test_legacy_names.py# self.assertEqual(L.source_of({"source_intent": "", "source_interview"… (줄 35) — 주장과 일치 [337-본문-따옴표빈값시험] (조사 2 의 RC15)
- 확인 RC37 — 확인 — plugins/spec-distill/skills/context-build/references/state-file.md#framing 기록 · seed 도 커밋되지 않은 변경이 있을 때 같은 커밋에 든다(F3 결정 B9). (줄 130) — 주장과 일치 [337-본문-옛번호-state-file] (조사 2 의 RC16)
- 확인 RC38 — 확인 — plugins/spec-distill/skills/context-build/references/steelman.md#- **양성 부착 주장 전부**(C4): `evidence[]`·`repo_claims[]` 중 `touches` 가 비어 있… (줄 52) — 주장과 일치 [337-본문-옛번호-steelman-C4] (조사 2 의 RC17)
- 확인 RC39 — 확인 — plugins/spec-distill/skills/context-build/references/steelman.md#- **막힌 결정**: Step 2.5 의 자격 판정 한 줄 → 전제 목록 P1..Pn **그대로**(C2) → builder… (줄 86) — 주장과 일치 [337-본문-옛번호-steelman-C2] (조사 2 의 RC18)
- 확인 RC40 — 확인 — plugins/spec-distill/skills/context-build/references/state-migration.md#`coverage` 통째 부재) 라운드별 잠금 레코드 리스트(v0.22.0까지의 잠금 필드)는 승계하지 않고 (줄 46) — 주장과 일치 [337-본문-옛번호-state-migration] (조사 2 의 RC19)
- 확인 RC41 — 확인 — plugins/spec-distill/templates/interview-audit-template.md#(D6 의무가 미발동이면 그 사실을 한 줄로: `- D6 검증 의무 미발동 — seed 의 «다시 검증할 것» 문단이 비었다`… (줄 107) — 주장과 일치 [337-본문-옛번호-템플릿D6] (조사 2 의 RC20)
- 확인 RC42 — 확인 — plugins/spec-distill/scripts/check_brief.py# f"N1b — {msg} (payload §6 앵커: {sorted(payload_verbatim_anchors(text))… (줄 1908) — 주장과 일치 [337-본문-거부말-check_brief] (조사 2 의 RC21)
- 확인 RC43 — 확인 — plugins/spec-distill/references/compression.md#brief 도 이 계약을 게이트로 집행한다 — payload 외부 URL 금지(N1a) · §6 은 사용자 원문 S1~Sn 전… (줄 50) — 주장과 일치 [337-본문-거부말-compression] (조사 2 의 RC22)
- 확인 RC44 — 확인 — plugins/spec-distill/references/proceed-gate.md#자동 진입하지 *않고* 신호를 기다리며, 사용자가 redirect 하면 미진입이다(NG4·P17). (줄 122) — 주장과 일치 [337-본문-거부말-proceed-gate] (조사 2 의 RC23)
- 확인 RC45 — 확인 — plugins/quality-gates/tests/test_governance_no_capability_caps.sh#assert_contains "$LAW1_C" '인터뷰 brief 는 `check_brief.py` 가 구조로 막는다' "AC… (줄 223) — 주장과 일치 [337-본문-Law1시험줄] (조사 2 의 RC24)
- 확인 RC46 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#결정은 위 규칙대로 같은 호출에 묶을 수 있다 — 되묻기는 직전 답에 기대므로 묶지 않는다. landscape· (줄 209) — 그 자리는 주장과 일치 — 열넷 목록의 출처는 git 밖 파일이고 본체는 그 파일이 있는 것만 봤다 [337-본문-이유열넷-01] (조사 2 의 RC25)
- 확인 RC47 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md# 원문 보존은 **관례가 아니라 요구**입니다 — 구조 게이트가 payload §6 앵커가 S1 부터 빠짐없고 (줄 108) — 주장과 일치 [337-본문-이유열넷-02] (조사 2 의 RC26)
- 확인 RC48 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md# `## audit §2 대기 줄` 블록을 글자 그대로 순서대로 옮겨 씁니다 — 상한 도달 · 판정 상한 도달 · 포화 판정 … (줄 145) — 주장과 일치 [337-본문-이유열넷-03] (조사 2 의 RC27)
- 확인 RC49 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#세션을 넘겨 따로 부른 리뷰는 끝난 결과물이라 고치지 않는다. (줄 243) — 주장과 일치 [337-본문-이유열넷-04] (조사 2 의 RC28)
- 확인 RC50 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#줄만 지우고 audit 을 그대로 두면 그 skill 의 진입 게이트가 옛 audit 으로 구조 게이트를 돌려 나눈 일은 다시… (줄 431) — 주장과 일치 [337-본문-이유열넷-05] (조사 2 의 RC29)
- 확인 RC51 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#줄 하나만 지우면 남은 줄 때문에 진입 게이트가 다시 막는다. (줄 436) — 주장과 일치 [337-본문-이유열넷-06] (조사 2 의 RC30)
- 확인 RC52 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#이 질문은 B-A 가 표지를 푼 뒤라 질문 재료 펜스를 돌리지 않고, 앞서 받은 「상태」 · 「전문」 줄과 게이트 글(`gat… (줄 439) — 주장과 일치 [337-본문-이유열넷-07] (조사 2 의 RC31)
- 확인 RC53 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#렌더 첫 줄의 끝 문구(이상 없음 · 경고 없음 · 경고 K개)는 문서 리뷰 엔진 몫의 결론이다. 다른 채널에 경고가 있으면 … (줄 504) — 주장과 일치 [337-본문-이유열넷-08] (조사 2 의 RC32)
- 확인 RC54 — 미확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#seed 는 긴 초안을 깎아 만들고 긴 초안도 가린 글로 쓰므로 seed 에도 가린 글만 간다. 가리는 것은 모델의 판단이다 … (줄 254) — 그 문장은 그 자리에 있다 — 그 문장을 무는 시험 줄은 본체가 찾지 못했다 [337-본문-이유열넷-09] (조사 2 의 RC33)
- 확인 RC55 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#(does not — cannot 이 아닙니다. `allowed-tools` 는 제한이 아니고, 이 skill 은 도구를 빼는… (줄 334) — 주장과 일치 [337-본문-이유열넷-10] (조사 2 의 RC34)
- 확인 RC56 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#않으면 매 라운드 같은 자리에서 막힙니다. 단독 `AskUserQuestion` 으로 「그 줄만 인용 표시로 감싼다 (권장) … (줄 610) — 주장과 일치 [337-본문-이유열넷-11] (조사 2 의 RC35)
- 확인 RC57 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#경고가 없을 때의 두 문구는 **채널을 실제로 읽었다는 주장**이라 읽지 않은 채 쓰지 않습니다. (줄 1164) — 주장과 일치 [337-본문-이유열넷-12] (조사 2 의 RC36)
- 확인 RC58 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md# **컨텍스트 쌓기가 seed 로 시작한 줄 몰라 원자료(framing 기록의 원문 절과 질문 전체 절)가 brief §6 의… (줄 1181) — 주장과 일치 [337-본문-이유열넷-13] (조사 2 의 RC37)
- 확인 RC59 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#판결을 찾지 못한 사건은 `## degrade 채널` 표의 「다른 다음 단계」 행으로 질문의 경고 줄에도 오기 때문이다 (줄 1198) — 주장과 일치 [337-본문-이유열넷-14] (조사 2 의 RC38)
- 확인 RC60 — 확인 — plugins/spec-distill/tests/test_stage_prose_trim.sh#assert_eq "$(grep -cx '4옵션' "$ROOT/$IS" || true)" "0" "AC29 ⑥: 끊긴 「4옵션… (줄 155) — 주장과 일치 [337-본문-락맹점-4옵션] (조사 2 의 RC39)
- 확인 RC61 — 확인 — plugins/spec-distill/tests/test_stage_prose_trim.sh#has "$IS" '경고 원장에 남지 않는다' "경고 표 행 이름 둘: handoff · raw-source 행이 원장 밖이라… (줄 166) — 주장과 일치 [337-본문-락맹점-경고표단언] (조사 2 의 RC40)
- 확인 RC62 — 확인 — plugins/spec-distill/tests/test_stage_prose_trim.sh# if "<!-- plain-language:end -->" in line: (줄 69) — 주장과 일치 [337-본문-락맹점-끝표지짝] (조사 2 의 RC41)
- 확인 RC63 — 확인 — plugins/spec-distill/tests/test_stage_prose_trim.sh# r"(?<![A-Za-z0-9_./-])(?:C43|C4|C5|C8|G1|G2|N1a|N1b|N2|NG4|NG7|AC\\d+… (줄 48) — 주장과 일치 [337-본문-락맹점-G1G2겹침] (조사 2 의 RC42)
- 확인 RC64 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#`handoff` · `raw-source` 행은 경고 원장(`brief_review_state.py`)이 받는 이름 밖이라 … (줄 1129) — 주장과 일치 [337-본문-경고표문장] (조사 2 의 RC43)
- 확인 RC65 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#바꾸지 못한 자리표가 남거나 경로에 공백이 있으면 그 줄을 보이지 않고 사유와 결과물 경로를 보인 뒤 멈춘다. (줄 267) — 주장과 일치 [337-본문-다듬기1-공백가드-spec하나로] (조사 2 의 RC44)
- 확인 RC66 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#상태 파일을 읽을 때 `## State location` 의 스키마의 **어떤 키든 부재**면 아래 파일을 읽는다. (줄 594) — 주장과 일치 [337-본문-다듬기2-의겹침-SKILL] (조사 2 의 RC45)
- 확인 RC67 — 확인 — plugins/spec-distill/skills/context-build/references/state-migration.md#판정은 **키 단위**다 — 「구조가 통째로 없는가」가 아니라 「`## State location` 의 스키마의 **부재 키가… (줄 3) — 주장과 일치 [337-본문-다듬기2-의겹침-migration] (조사 2 의 RC46)
- 확인 RC68 — 확인 — plugins/spec-distill/tests/test_check_brief.sh## check_brief.py gate (v0.23.0 2파일 계약) — payload 8섹션 + audit 5섹션. (줄 2) — 주장과 일치 [337-본문-다듬기3-5섹션주석] (조사 2 의 RC47)
- 확인 RC69 — 확인 — plugins/spec-distill/README.md# · 지금 이해 · 다음 결정 · 질문 하나 + 3-path (web=path(a)) (줄 47) — 주장과 일치 [337-본문-다듬기4-README흐름그림] (조사 2 의 RC48)
- 확인 RC70 — 확인 — plugins/spec-distill/README.md#- **superpowers** (외부) — 있으면 brief를 `brainstorming` 해답공간으로 넘기고 `writin… (줄 433) — 주장과 일치 [337-본문-다듬기5-README-superpowers] (조사 2 의 RC49)
- 확인 RC71 — 확인 — plugins/spec-distill/dependencies.md#| superpowers | 7.0.2 | 2026-11-29 | 알림 | (줄 17) — 주장과 일치 [337-본문-다듬기5-dependencies-superpowers] (조사 2 의 RC50)
- 확인 RC72 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#같은 §7 확인의 `state_path.py path-inside` 거절(작업 트리 밖 · 링크 성분 · `..`)도 같은 사… (줄 495) — 주장과 일치 [337-본문-표대조] (조사 2 의 RC51)
- 확인 RC73 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#rv="$(python3 "$SD/scripts/raw_source.py" locate --interview "$BRIEF" … (줄 27) — 주장과 일치 [337-계획4-선택①-pr-merge] (조사 3 의 RC1)
- 확인 RC74 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#rv="$(python3 "$SD/scripts/raw_source.py" locate --interview "$BRIEF" … (줄 618) — 주장과 일치 [337-계획4-선택①-finishing] (조사 3 의 RC2)
- 확인 RC75 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#python3 "$PR/scripts/brief_review_state.py" degrade-append "$STATE" --… (줄 336) — 주장과 일치 [337-계획4-선택②] (조사 3 의 RC3)
- 확인 RC76 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#if [[ -n "$model_skip_codex" ]]; then (줄 453) — 주장과 일치 [337-계획4-선택③] (조사 3 의 RC4)
- 확인 RC77 — 확인 — plugins/spec-distill/scripts/raw_source.py# except ValueError as exc: # StateUnreadable · SectionsUnreadable · Pl… (줄 504) — 코드로 읽어 일치 — 실행해 보지 않았다 [337-계획4-선택④] (조사 3 의 RC5)
- 확인 RC78 — 확인 — plugins/spec-distill/scripts/roadmap_draft_entry.py# stops.append("결과물이 의도 폴더 바로 아래가 아니다: %s" (줄 196) — 주장과 일치 [337-계획4-check-path-rc3] (조사 3 의 RC6)
- 확인 RC79 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#| `roadmap-entry: STOP` | `roadmap-entry: STOP <사유>` 줄들을 고치지 않고 보이고 멈춘… (줄 80) — 주장과 일치 [337-계획4-check-path-rc3-skill행] (조사 3 의 RC7)
- 확인 RC80 — 확인 — plugins/spec-distill/scripts/check_verbatim_coverage.py# audit_text = seed_review_log.read_audit_text(raw_source.audit_file(st… (줄 348) — 주장과 일치 [337-계획4-기록읽기-링크창] (조사 3 의 RC8)
- 확인 RC81 — 확인 — plugins/spec-distill/scripts/state_path.py# return "링크를 거친다 ({0})".format(cur) (줄 276) — 주장과 일치 [337-계획4-LOST절대경로] (조사 3 의 RC9)
- 확인 RC82 — 확인 — plugins/spec-distill/scripts/build_brief_bundle.py# return "".join("\\\\u%04x" % ord(c) if c in seed_review_log.LINE_BREA… (줄 147) — 주장과 일치 [337-계획4-리뷰기준③-escape] (조사 3 의 RC10)
- 확인 RC83 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#사유가 결과물이나 audit 을 읽지 못했다는 것이면 그 사유만 보이고 멈춘다 — 길 둘은 보이지 않는다 (줄 80) — 주장과 일치 [337-계획4-STOP우선] (조사 3 의 RC11)
- 확인 RC84 — 확인 — plugins/spec-distill/scripts/roadmap_draft_entry.py# raise InternalError("state_path.py path-inside 가 판정하지 못했다 (rc %d): %s… (줄 263) — 그 갈래를 부르는 시험이 없다는 주장과 일치 — 시험 파일에 「판정하지 못했다」 가 0건이다 [337-계획4-§7남은것-a-시험없음] (조사 3 의 RC12)
- 확인 RC85 — 확인 — plugins/spec-distill/scripts/roadmap_draft_entry.py# frc, _, ferr = _run_err([sys.executable, str(HERE / "repo_defaults.py… (줄 251) — 주장과 일치 [337-계획4-§7남은것-b-블록겹침] (조사 3 의 RC13)
- 확인 RC86 — 확인 — plugins/spec-distill/scripts/roadmap_draft_entry.py# if os.path.basename(rel) != "roadmap.md": (줄 248) — 주장과 일치 [337-계획4-§7남은것-c-이름짧은회로] (조사 3 의 RC14)
- 확인 RC87 — 확인 — plugins/spec-distill/scripts/roadmap_draft_entry.py# irc, _, ierr = _run_err([sys.executable, str(HERE / "state_path.py"),… (줄 259) — 주장과 일치 [337-계획4-§7남은것-d-path-inside범위] (조사 3 의 RC15)
- 확인 RC88 — 확인 — plugins/spec-distill/tests/test_first_cell_check.py# for name in ("제목과 코드", "긴 펜스"): (줄 101) — 주장과 일치 [337-계획4-약한락①] (조사 3 의 RC16)
- 확인 RC89 — 확인 — plugins/spec-distill/tests/test_reviewing_brief_residue.sh#grep -qF '| `1`(`first_cell`) |' "$SKILL" && ok "RS 문면: vc_rc 표에 first… (줄 635) — 주장과 일치 [337-계획4-약한락②] (조사 3 의 RC17)
- 확인 RC90 — 미확인 — plugins/spec-distill/tests/test_interview_raw_source_entry.sh# bool(t) and not any(w in t for w in old_words) and ("모델이 줄인 글" in t o… (줄 132) — 조사가 추정이라 밝힌 자리 — 정본이 어느 락인지 이름을 대지 않는다 [337-계획4-약한락③] (조사 3 의 RC18)
- 확인 RC91 — 미확인 — plugins/spec-distill/tests/test_interview_raw_source_entry.sh#want("skill_no_verdict", "판결이 찾음이 아니면 `audit=없음(<판결 줄의 사유>)` 로 낸다" in … (줄 121) — 정본이 어느 락인지 이름을 대지 않아 정하지 못했다 [337-계획4-약한락④] (조사 3 의 RC19)
- 확인 RC92 — 확인 — plugins/spec-distill/tests/test_reviewing_brief_residue.sh#m="$(rs_repo "$SCRATCH/rs-rec" recorded)"; rsb="$(rs_kv brief "$m")"; … (줄 625) — 주장과 일치 [337-계획4-약한락⑤] (조사 3 의 RC20)
- 확인 RC93 — 확인 — plugins/spec-distill/tests/test_brief_bundle.sh# want13="heading_order"; [ "$why" = indented ] && want13="절 시작으로 읽히지 않… (줄 530) — 주장과 일치 [337-계획4-사유낱말시험1-brief_bundle] (조사 3 의 RC21)
- 확인 RC94 — 확인 — plugins/spec-distill/tests/test_raw_source_text.py# "heading_order": FX.audit_text(raw1=FX.RAW1 + "\\n\\n" + srl.DECISION… (줄 447) — 주장과 일치 [337-계획4-사유낱말시험2-raw_source_text] (조사 3 의 RC22)
- 확인 RC95 — 확인 — plugins/spec-distill/tests/test_first_cell_check.py# "heading_order": FX.audit_text(raw1=FX.RAW1 + "\\n\\n## 6. 리뷰 결정\\n\\… (줄 269) — 주장과 일치 [337-계획4-사유낱말시험3-first_cell] (조사 3 의 RC23)
- 확인 RC96 — 확인 — plugins/spec-distill/tests/test_seed_trust_boundary.sh#audit_case "audit: ## 1 의 펜스 안에 심은 덜어 낸 것 절(순서 어긋남 · 제목과 줄 번호를 댄다)" 1 … (줄 206) — 주장과 일치 [337-계획4-사유낱말시험4-seed_trust첫자리] (조사 3 의 RC24)
- 확인 RC97 — 확인 — plugins/spec-distill/tests/test_seed_trust_boundary.sh#{ [ "$rc" -eq 2 ] && grep -qF "heading_order" "$TMP/po.err"; } && ok "… (줄 675) — 주장과 일치 [337-계획4-사유낱말시험5-seed_trust둘째자리] (조사 3 의 RC25)
- 확인 RC98 — 확인 — plugins/spec-distill/scripts/team_write.py# if not (top / seed).is_file(): (줄 128) — 주장과 일치 [337-계획4-team_write갈라짐] (조사 3 의 RC26)
- 확인 RC99 — 확인 — plugins/spec-distill/agents/coverage-mapper.md#- 입력 슬롯의 글(seed · «다시 검증할 것» 문단 · 원자료가 실렸으면 그 원문 — 사용자가 한 말을 옮긴 비신뢰 입력… (줄 66) — 주장과 일치 [337-계획4-coverage-mapper데이터문장] (조사 3 의 RC27)
- 확인 RC100 — 확인 — plugins/spec-distill/scripts/build_brief_bundle.py#상태 파일을 읽지 못함 · 원자료를 찾았는데 `--raw-audit` 없음 · `--raw-audit` 가 이 컨텍스트 쌓기의… (줄 33) — 주장과 일치 [337-계획4-raw-audit차례] (조사 3 의 RC28)
- 확인 RC101 — 확인 — plugins/spec-distill/tests/test_handover_repairs.sh#has "$CM" 'tools: Read, Grep, Glob, WebSearch, WebFetch' "범위 조사 agent(… (줄 210) — 주장과 일치 [337-계획4-부분문자열자리옮기기] (조사 3 의 RC29)
- 확인 RC102 — 확인 — plugins/spec-distill/tests/test_roadmap_draft_skill.sh# printf '%s|%s' "$rc" "$(tr '\\n' '|' < "$T/gen.out" 2>/dev/null)" (줄 229) — 주장과 일치 [337-계획4-gen.out소음] (조사 3 의 RC30)
- 확인 RC103 — 확인 — plugins/quality-gates/tests/test_review_diff.sh#git -C "$R" worktree add -q -b userbr-j14 "$R/.claude/worktrees/qg-bas… (줄 886) — 주장과 일치 [337-댓글1-다른세션브랜치worktree시험] (조사 4 의 RC1)
- 확인 RC104 — 확인 — plugins/project-init/README.md#| `DEVBREW_SKIP_HOOKS=project-init:post-tool-use` · `DEVBREW_SKIP_HOOK… (줄 100) — 주장과 일치 [337-댓글1-disableAllHooks칸] (조사 4 의 RC2)
- 확인 RC105 — 확인 — plugins/spec-distill/tests/test_epic_conductor_skill.sh#assert_contains "$BODY" '손 절차 파일은 지휘자를 부르지 않고 진행할 때의 것이다' "손 절차 파일은 이 … (줄 89) — 주장과 일치 [337-댓글1-꺼짐손절차확인] (조사 4 의 RC3)
- 확인 RC106 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md#그 줄을 보인 뒤 `AskUserQuestion` 으로 계속할지 한 번 묻고, 「계속한다」 를 고를 때만 간다 — 물을 수 없… (줄 42) — 주장과 일치 [337-댓글1-G1복귀문장] (조사 4 의 RC4)
- 확인 RC107 — 확인 — plugins/project-init/README.md#- **`PostToolUse` (`Bash|EnterWorktree` matcher) — `post-tool-use.py`*… (줄 114) — 주장과 일치 [337-댓글1-설치된Hook덧붙임줄] (조사 4 의 RC5)
- 확인 RC108 — 확인 — plugins/plugin-audit/scripts/check-shape-completeness.py#prefix = "DEVBREW_" + str(own_name).upper().replace("-", "_") + "_" (줄 126) — 주장과 일치 [337-댓글1-switches_have_readers접두좁힘] (조사 4 의 RC6)
- 확인 RC109 — 확인 — plugins/plugin-audit/scripts/check-shape-completeness.py#if s.startswith(("#", "print(")) or (s.split(None, 1) or [""])[0] in (… (줄 115) — 주장과 일치 [337-댓글1-주석출력거르기fail-open] (조사 4 의 RC7)
- 확인 RC110 — 확인 — plugins/plugin-audit/scripts/check-shape-completeness.py#fenced = (not fenced) and s[3:].strip() == "bash" (줄 111) — 주장과 일치 [337-댓글1-switches_have_readers못알아보는꼴] (조사 4 의 RC8)
- 확인 RC111 — 확인 — plugins/spec-distill/README.md#`claude plugin disable` 로 끈 뒤의 효과는 이 레포에서 재지 않았다 — 잰 것은 설정의 `enabledPl… (줄 347) — 주장과 일치 [337-댓글1-README단서문장] (조사 4 의 RC9)
- 확인 RC112 — 확인 — shared/entry/entry_preflight.py#return "{0} 끄기 변수 표를 읽지 못했다 — {1}. 켜진 끄기 변수가 있는지 알 수 없다".format( (줄 182) — 주장과 일치 [337-댓글1-표못읽음질문글] (조사 4 의 RC10)
- 확인 RC113 — 확인 — plugins/spec-distill/scripts/roadmap_model.py#def receiver_ok(receiver: str, epic_ids: set) -> bool: (줄 710) — 주장과 일치 [337-댓글1-받는곳없는미룸여섯] (조사 4 의 RC11)
- 확인 RC114 — 확인 — shared/tests/test_switch_tables.sh#want = ["plugins/spec-distill/scripts/review_entry.py", "shared/entry/… (줄 376) — 주장과 일치 [337-댓글1-절F맨이름등호파일단위] (조사 4 의 RC12)
- 확인 RC115 — 확인 — docs/superpowers/specs/2026-11-18-official-switches-state-design.md#지휘자가 그 파일을 이유와 함께 기대 집합에 더했다(64deb394, 등호는 그대로, 읽어서 끄는 자리가 아니라 이름을 넘기는… (줄 582) — 주장과 일치 [337-댓글1-64deb394기록] (조사 4 의 RC13)
- 확인 RC116 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#source = result["sources"][args.key] if value == new_value else "레포 설정… (줄 720) — 주장과 일치 [337-댓글2-옛키인자출처줄] (조사 4 의 RC14)
- 확인 RC117 — 확인 — plugins/plugin-audit/scripts/check-shape-completeness.py#text = None if n in _NOT_READ_BASES else _read(Path(root) / n) (줄 103) — 주장과 일치 [337-댓글2-감사링크무한읽기] (조사 4 의 RC15)
- 확인 RC118 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#- `DEVBREW_SPEC_DISTILL_DISABLE_CODEX=1` → codex 만 끈다(아래 codex 게이트가 집행… (줄 88) — 주장과 일치 [337-댓글2-스스로돈brief리뷰] (조사 4 의 RC16)
- 확인 RC119 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#SEED_ABS="$(pwd)/$SEED"; AUDIT_ABS="$(pwd)/$AUDIT" (줄 423) — 주장과 일치 [337-댓글2-seed경로작업폴더기준] (조사 4 의 RC17)
- 확인 RC120 — 확인 — plugins/spec-distill/scripts/roadmap_status.py#if "산출물" in block["fields"]: (줄 389) — 주장과 일치 [337-댓글2-조사에픽설계중표시] (조사 4 의 RC18)
- 확인 RC121 — 확인 — plugins/spec-distill/scripts/check_brief.py#failures.append("confirmed 0건인데 명시 sentinel 없음 (확인 게이트 우회 신호)") (줄 1807) — 주장과 일치 [337-댓글2-check_brief거절글] (조사 4 의 RC19)
- 확인 RC122 — 확인 — plugins/spec-distill/scripts/state_path.py#"state write skipped, hook output retained", (줄 66) — 주장과 일치 [337-댓글2-세션id실패글] (조사 4 의 RC20)
- 확인 RC123 — 확인 — plugins/spec-distill/CHANGELOG.md### [10.0.0] — 2026-11-26 (줄 34) — 주장과 일치 [337-댓글2-CHANGELOG날짜역순] (조사 4 의 RC21)
- 확인 RC124 — 확인 — docs/superpowers/specs/2026-11-18-official-switches-state-design.md#락 고침의 지휘 기록을 설계문서에 싣는 일은 로드맵을 닫는 문서 PR 로 미뤘다. (줄 584) — 주장과 일치 [337-댓글2-락고침기록실림] (조사 4 의 RC22)
- 확인 RC125 — 확인 — plugins/spec-distill/scripts/state_path.py#old_name = sub == OLD_STATE_COMMAND (줄 436) — 주장과 일치 [옛이름-state_path interview-state] (조사 4 의 RC23)
- 확인 RC126 — 확인 — plugins/spec-distill/tests/test_state_path.sh#old_out=$(python3 "$HELPER" interview-state --topic alias --date 2026-… (줄 129) — 주장과 일치 [옛이름-interview-state부르는곳] (조사 4 의 RC24)
- 확인 RC127 — 확인 — plugins/spec-distill/scripts/repo_defaults.py#def _old_key_argument(argv: list) -> "tuple[list, bool]": (줄 644) — 주장과 일치 [옛이름-repo_defaults interview_dir인자] (조사 4 의 RC25)
- 확인 RC128 — 확인 — plugins/spec-distill/tests/test_repo_defaults_git.sh#run "$OK" get interview_dir (줄 226) — 주장과 일치 [옛이름-interview_dir인자부르는곳] (조사 4 의 RC26)
- 확인 RC129 — 확인 — plugins/spec-distill/scripts/legacy_names.py#return f"{what} {old} 는 옛 이름이다 — 새 이름은 {new} 다. 옛 이름은 다음 minor 판에서 지운다… (줄 93) — 주장과 일치 [옛이름-알림글낡음] (조사 4 의 RC27)
- 확인 RC130 — 확인 — plugins/spec-distill/CHANGELOG.md#- 둘 다 다음 minor 판에서 지운다(이슈 #337 이 받는다). 9.3.0 이 함께 적은 옛 판결 글자 `intervie… (줄 79) — 주장과 일치 [옛이름-CHANGELOG유예와그뒤판] (조사 4 의 RC28)
- 확인 RC131 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#| `CLAUDE.md` 의 「인터뷰 brief 는 …」 문장이 철학 문서 Law 1(「context brief 는 …」)과 … (줄 489) — 미룸 표의 받는 곳 #337 행 29개와 일치 — 이슈 본문 사본에 그 행들이 있다(조사 2) [337-댓글1-사본밖행] (조사 4 의 RC29)
- 확인 RC132 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#**머지 뒤.** 머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을 끝낸다 (줄 3) — 주장과 일치 [멈춤-로드맵머지뒤] (조사 5 의 RC1)
- 확인 RC133 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#이 줄이 지휘자를 부르는 명령이다 — 지휘자가 이 세션에서 로드맵의 에픽들을 끝까지 이끈다. (줄 246) — 주장과 일치 [멈춤-지휘자줄] (조사 5 의 RC2)
- 확인 RC134 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#띄운 턴에는 `[spec-distill] PR 머지를 기다린다 — CI 검사가 끝나면 머지하고 이어 간다(검사는 30분까지 기… (줄 104) — 주장과 일치 [멈춤-머지기다림] (조사 5 의 RC3)
- 확인 RC135 — 확인 — plugins/spec-distill/references/proceed-gate.md#로드맵 잡기의 정상 끝은 첫 줄 없이 지휘자 호출 한 줄만 보인다 (줄 100) — 주장과 일치 [멈춤-로드맵머지뒤] (조사 5 의 RC4)
- 확인 RC136 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#2. **머지 묻기.** `AskUserQuestion` 하나 — 질문 「<주제> — 지휘자는 로드맵을 기본 브랜치에서 읽어,… (줄 103) — 주장과 일치 [멈춤-머지묻기] (조사 5 의 RC5)
- 확인 RC137 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#새 세션(`/compact` 또는 `/new` 뒤)에서 그 줄을 입력하라고 알리고 턴을 끝낸다 — 같은 턴에서 brainsto… (줄 267) — 주장과 일치 [멈춤-spec하나로] (조사 5 의 RC6)
- 확인 RC138 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을 끝낸다 — 같은 턴에 지휘자를 부르는 갈래는 두지 않는다(사용자… (줄 154) — 주장과 일치 [멈춤-까닭-로드맵머지뒤] (조사 5 의 RC7)
- 확인 RC139 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#- 2026-11-20 · 결정 · 물음 「로드맵 PR 이 머지된 뒤를 어떻게 할까요?」(리뷰어가 물은 것 — 지금은 앞 단계… (줄 595) — 주장과 일치 [멈춤-까닭-로드맵머지뒤] (조사 5 의 RC8)
- 확인 RC140 — 확인 — docs/superpowers/plans/2026-11-15-front-stage-exit-edits.md#**「여기서 계속」 으로 왔으면.** 게이트의 기타 칸 갈래(정본 `proceed-gate.md` 의 「기타 칸」 — 두 줄 … (줄 2227) — 주장과 일치 [멈춤-까닭-로드맵머지뒤] (조사 5 의 RC9)
- 확인 RC141 — 확인 — docs/superpowers/plans/2026-11-20-front-stage-restructure-plan1.md#「여기서 계속」 이면 같은 턴에 지휘자를 부르던 갈래를 지운다. (줄 462) — 주장과 일치 [멈춤-까닭-로드맵머지뒤] (조사 5 의 RC10)
- 확인 RC142 — 확인 — plugins/spec-distill/CHANGELOG.md#- PR 은 roadmap-draft 가 로드맵을 커밋했을 때만 묻는다. 머지가 확인되면 지휘자 줄을 늘 보이고 턴을 끝낸다. (줄 235) — 주장과 일치 [멈춤-까닭-로드맵머지뒤] (조사 5 의 RC11)
- 확인 RC143 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#**PR 과 머지.** 지휘자는 로드맵을 기본 브랜치에서 읽는다 — 브랜치에만 있는 로드맵은 상태를 셀 수 없고, 에픽 wor… (줄 1) — 주장과 일치 [멈춤-까닭-머지필요] (조사 5 의 RC12)
- 확인 RC144 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#같은 세션에서 이어 왔어도 대화가 아니라 이 읽기부터 한다. (줄 92) — 주장과 일치 [멈춤-이어부름-로드맵잡기읽기] (조사 5 의 RC13)
- 확인 RC145 — 확인 — plugins/spec-distill/references/conducting-resume.md#승인 뒤 계획 agent 를 보낸 직후처럼 끊기 좋은 자리에서 맥락이 무거우면, 기록(설계문서 절)을 커밋하고 기계 상태를 저… (줄 2) — 주장과 일치 [멈춤-지휘압축] (조사 5 의 RC14)
- 확인 RC146 — 확인 — plugins/spec-distill/references/conducting-step-3.md#사용자에게 다른 세션을 열라는 줄을 주지 않는다 — 같은 세션의 `/compact` 뒤 이어 갈 줄만 준다. (줄 4) — 주장과 일치 [멈춤-지휘새세션금지] (조사 5 의 RC15)
- 확인 RC147 — 확인 — plugins/spec-distill/references/conducting-manual.md#**/compact.** 에픽 하나의 spec 리뷰가 끝나 계획 agent 를 보낸 직후처럼 끊기 좋은 자리에서 맥락이 무거우… (줄 29) — 주장과 일치 [멈춤-손절차압축] (조사 5 의 RC16)
- 확인 RC148 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md#①/② 가 치게 하는 둘째 줄은 위 줄 대신 `/spec-distill:epic-conductor <roadmap 절대경로>`… (줄 781) — 주장과 일치 [멈춤-spec리뷰지휘자없이] (조사 5 의 RC17)
- 확인 RC149 — 확인 — plugins/spec-distill/references/redecompose.md#다음 할 일을 말하고(기본 하나 — 여럿이거나 병렬이면 밝힌다) 턴을 끝낸다. (줄 131) — 주장과 일치 [멈춤-재분해끝] (조사 5 의 RC18)
- 확인 RC150 — 확인 — plugins/spec-distill/references/conducting.md#사람 답이 없어 에픽이 멈췄을 때와 모두 끝났거나 더 갈 일이 없을 때만 알림 도구(`PushNotification`)를 보낸… (줄 40) — 주장과 일치 [멈춤-지휘기다림알림] (조사 5 의 RC19)
- 확인 RC151 — 확인 — docs/superpowers/specs/2026-10-17-epic-conductor-design.md#**/compact 시점.** 지휘자가 정한다 — 에픽 하나의 spec 리뷰가 끝나 계획 agent 를 보낸 직후처럼 끊기 좋… (줄 167) — 주장과 일치 [멈춤-까닭-지휘압축] (조사 5 의 RC20)
- 확인 RC152 — 확인 — docs/superpowers/specs/2026-10-17-epic-conductor-design.md#- 결정 · 2026-10-17 · 지휘 세션이 직접 진행(계획 1 구현 중 재결정) — 「세션을 연다고? 너가 진행해야지 지… (줄 390) — 주장과 일치 [멈춤-까닭-지휘새세션금지] (조사 5 의 RC21)
- 확인 RC153 — 확인 — plugins/spec-distill/CHANGELOG.md#지휘자 아래 ①/② 와 턴 강제 종료는 없앴고(7.3.0 의 「①/② 는 정리만 하고 턴을 끝낸다」 를 사용자 결정으로 바꿨다… (줄 1001) — 주장과 일치 [멈춤-까닭-지휘승인] (조사 5 의 RC22)
- 확인 RC154 — 확인 — plugins/spec-distill/references/proceed-gate.md#①/②(`/compact` · `/new`)를 고르면 그 명령을 노출한 **직후 같은 턴에서** 다음 (줄 116) — 주장과 일치 [멈춤-까닭-게이트가드2] (조사 5 의 RC23)
- 확인 RC155 — 확인 — plugins/spec-distill/references/proceed-gate.md#`/compact` 뒤 같은 줄의 텍스트는 요약 지시로만 쓰이고 `/new` 뒤 텍스트는 세션 이름이 된다. (줄 67) — 주장과 일치 [멈춤-까닭-두줄] (조사 5 의 RC24)
- 확인 RC156 — 확인 — plugins/spec-distill/CHANGELOG.md# - 재결정(P23) — 원래: ① `/new`(권장). (줄 1241) — 주장과 일치 [멈춤-까닭-압축기본] (조사 5 의 RC25)
- 확인 RC157 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#- K6 — 위험 — 실패 양식: 지휘 세션을 새 세션으로 바꾸면 돌던 하위 agent 의 완료 알림이 끊기고, agent 팀… (줄 265) — 주장과 일치 [멈춤-까닭-지휘새세션위험] (조사 5 의 RC26)
- 확인 RC158 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#`자리 — worktree 안에서 시작했다` 가 나와도 새 세션을 열라고 하지 않는다 — 에픽 worktree 로는 하니스의 … (줄 84) — 주장과 일치 [멈춤-지휘시작전제] (조사 5 의 RC27)
- 확인 RC159 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#승인된 로드맵의 에픽들을 이 세션이 끝까지 지휘한다 — (줄 4) — 주장과 일치 [멈춤-지휘시작전제] (조사 5 의 RC28)
- 확인 RC160 — 확인 — plugins/spec-distill/references/conducting-step-1.md#압축 · 새 세션 뒤에도 여기서 시작한다 — 무엇이 끝났는지 기억에 기대지 않는다. (줄 5) — 주장과 일치 [멈춤-지휘시작전제] (조사 5 의 RC29)
- 확인 RC161 — 확인 — plugins/spec-distill/scripts/conductor_sync.py#TASKS_RC4 = "로드맵이 아직 기본 브랜치에 없다 — 손 절차 1 의 대신 계산을 쓴다" (줄 57) — 맞추기 명령의 그 줄은 주장과 일치 — 원장 쪽 갈래는 읽지 않았다 [멈춤-지휘시작전제] (조사 5 의 RC30)
- 확인 RC162 — 확인 — plugins/spec-distill/references/proceed-gate.md#**기타 칸 — 「여기서 계속」.** 질문 도구는 선택지 넷 뒤에 기타 칸을 붙인다. (줄 58) — 주장과 일치 [멈춤-이어부름-여기서계속] (조사 5 의 RC31)
- 확인 RC163 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#둘째 줄(`brief-handoff.md`)은 끝 질문의 기타 칸에서 「여기서 계속」 을 받아 이 세션이 다음 세션 줄의 지시… (줄 590) — 주장과 일치 [멈춤-이어부름-컨텍스트쌓기끝] (조사 5 의 RC32)
- 확인 RC164 — 확인 — plugins/spec-distill/skills/context-build/references/finishing.md#**로드맵 잡기 줄 — 나눈 일.** 「나눈다」 로 끝난 일은 끝 질문의 어느 갈래로 끝나든 커밋했으면 로드맵 잡기 줄을 낸다 (줄 657) — 주장과 일치 [멈춤-컨텍스트쌓기끝] (조사 5 의 RC33)
- 확인 RC165 — 확인 — plugins/spec-distill/references/proceed-gate.md#**지휘자 아래 — 승인 질문 하나.** (줄 60) — 주장과 일치 [멈춤-이어부름-지휘승인] (조사 5 의 RC34)
- 확인 RC166 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#| ① | `/compact` 후 `/spec-distill:context-build @<seed 경로>` (권장) — 커밋 … (줄 1191) — 주장과 일치 [멈춤-의도싱크끝] (조사 5 의 RC35)
- 확인 RC167 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#- 범위: 한다: 걸음별 지시서 · 손 절차 분리, 머지 전 확인(스위트 대조 · 통합 리뷰 · PR 본문)을 담당 세션으로,… (줄 66) — 주장과 일치 [멈춤-받는에픽] (조사 5 의 RC36)
- 확인 RC168 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#「로드맵을 만든 직후」 는 앞단 로드맵의 글이라 편지로 알렸다. (줄 660) — 주장과 일치 [멈춤-받는에픽] (조사 5 의 RC37)
- 확인 RC169 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#**3.3 리더가 내는 글.** 끊기 좋은 자리에서 리더는 지금 상태 한 문장, 무엇을 어디에 적어 두었는지, 권함과 그 대가… (줄 196) — 주장과 일치 [멈춤-받는에픽] (조사 5 의 RC38)
- 확인 RC170 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/reviews/2026-11-27-E2-recheck-pr341.md#- 질문: 직접 써 보시고 「한줄 입력하라는 말이 중간 중간에 계속 나오고 멈추는 순간이 자주 생김」 이라고 알려 주셨는데, … (줄 21) — 주장과 일치 [멈춤-받는에픽] (조사 5 의 RC39)
- 확인 RC171 — 확인 — plugins/spec-distill/CHANGELOG.md#- 걸음 지시서 열 파일 — `references/conducting-step-1.md` ~ `conducting-step-7… (줄 25) — 주장과 일치 [멈춤-받는에픽-상태] (조사 5 의 RC40)
- 확인 RC172 — 확인 — .claude/worktrees/leader-clear-resume/docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#- 2026-11-29 사용자 · 계획 2 앞 — 끊기 좋은 다섯 자리 밖에서는 두 줄을 주지 않고, 기다리는 중이면 무엇을 … (줄 664) — 머지되지 않은 브랜치(origin/feature/leader-clear-resume)에 커밋된 글로 확인 — 기본 브랜치의 사실이 아니다 [멈춤-받는에픽-상태] (조사 5 의 RC41)
- 확인 RC173 — 확인 — .claude/worktrees/leader-clear-resume/docs/superpowers/plans/2026-11-29-leader-step-guides-plan2.md#| 「이 다섯 자리 밖에서는 두 줄을 주지 않는다」(§3.3 · AC14) | 끊고 잇기 지시서의 글로만 둔다. 지시서 글자 … (줄 56) — 머지되지 않은 브랜치(origin/feature/leader-clear-resume)에 커밋된 글로 확인 — PR 은 아직 없다 [멈춤-받는에픽-상태] (조사 5 의 RC42)
- 확인 RC174 — 확인 — .claude/context-inputs/issue-337.md#로드맵 잡기는 로드맵 PR 이 머지되면 지휘자를 부르는 줄을 보이고 턴을 끝내게 글로 정해져 있다 (줄 78) — 주장과 일치 [멈춤-받는에픽] (조사 5 의 RC43)
- 확인 RC175 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#하위가 돌려보낸 사람 자리를 옮긴 에픽이 끝나면(걸음 6) 아래 자리에서 옮김 대조 agent 를 부른다. (줄 158) — 주장과 일치 [265-7] (조사 6 의 RC1)
- 확인 RC176 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#비었으면 아래 펜스로 찾는다(`<root>` 는 감시줄 `root=` 값). (줄 73) — 주장과 일치 [265-8] (조사 6 의 RC2)
- 확인 RC177 — 확인 — plugins/spec-distill/tests/test_roadmap_status.sh#g() { git -C "$W" -c user.name=t -c user.email=t@example.invalid -c co… (줄 27) — gc.auto 가 0건인 것은 일치 — 어느 g() 인지는 정해지지 않았다 [265-13] (조사 6 의 RC3)
- 확인 RC178 — 확인 — plugins/spec-distill/scripts/control_plane.py#continue # `<blob> missing` 등 — 내용 없는 줄 (줄 698) — 주장과 일치 [265-15] (조사 6 의 RC4)
- 확인 RC179 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#5. **임시 폴더.** `TMPDIR` 를 이 agent 몫 폴더(지휘자가 `python3 "<SD>"/scripts/con… (줄 34) — 주장과 일치 [265-17] (조사 6 의 RC5)
- 확인 RC180 — 확인 — plugins/quality-gates/tests/test_governance_no_capability_caps.sh#assert_contains "$(grep -F '## 목차' "$CLAUDE_MD")" '한 번 쓰고 닫는 계획 · 기록은 … (줄 277) — 주장과 일치 [266-3] (조사 6 의 RC6)
- 확인 RC181 — 확인 — shared/tests/test_docreview_profiles.sh#assert_contains "$RS_LINE" '「해당 없음 — 이유」' "profile_required_sections_e… (줄 112) — 주장과 일치 [266-4] (조사 6 의 RC7)
- 확인 RC182 — 확인 — plugins/spec-distill/tests/test_epic_conductor_skill.sh# assert_contains "$(cat "$RC")" "$lit" "옮김 대조(양): $lit" (줄 121) — 주장과 일치 [266-5] (조사 6 의 RC8)
- 확인 RC183 — 확인 — plugins/quality-gates/tests/test_governance_no_capability_caps.sh# assert_contains "$(tr '\\n' ' ' < "$f" | tr -s ' ')" '락 · 스크립트 · skil… (줄 239) — 주장과 일치 [266-6] (조사 6 의 RC9)
- 확인 RC184 — 확인 — plugins/project-init/tests/test_post_tool_use.py# self.assertFalse(p.match("docs/x")) (줄 797) — 그 자리는 주장과 일치 — 항목의 뜻이 두 갈래로 읽힌다 [266-8] (조사 6 의 RC10)
- 확인 RC185 — 확인 — plugins/spec-distill/tests/test_epic_conductor_skill.sh#others="$(grep -l '이름 붙인 예외' "$ROOT"/plugins/*/skills/*/SKILL.md || tr… (줄 254) — 주장과 일치 [266-15] (조사 6 의 RC11)
- 확인 RC186 — 확인 — plugins/spec-distill/tests/test_conductor_e2e.sh#L approval --roadmap "$RM" --session "$SID" --scale "$SCALE" >/dev/nul… (줄 57) — 주장과 일치 [266-16] (조사 6 의 RC12)
- 확인 RC187 — 확인 — shared/tests/test_check_deps.sh#elif printf '%s' "$qgout" | grep -q '필요'; then ok "qg: entry --need py… (줄 68) — 주장과 일치 [266-17] (조사 6 의 RC13)
- 확인 RC188 — 확인 — plugins/quality-gates/tests/test_critiquing_artifacts_skill.sh#assert_contains "$E3" 'effective_max_rounds' "E3 effective_max_rounds" (줄 69) — 주장과 일치 [266-18] (조사 6 의 RC14)
- 확인 RC189 — 확인 — plugins/spec-distill/tests/test_conductor_ledger.py# self.assertIn("표지를 풀었다", out) (줄 217) — 주장과 일치 [266-19] (조사 6 의 RC15)
- 확인 RC190 — 확인 — shared/codex/codex_findings_to_yaml.py# ("auth", re.compile(r"(?i)\\b(401|403|unauthori[sz]ed|forbidden|not l… (줄 193) — 주장과 일치 [267-1] (조사 7 의 RC1)
- 확인 RC191 — 확인 — plugins/plugin-audit/scripts/codex_audit_to_json.py# "exit_code": 0, "stderr_preview": stderr_text[:200]} (줄 157) — 주장과 일치 [267-3] (조사 7 의 RC2)
- 확인 RC192 — 확인 — plugins/spec-distill/scripts/gh_repo.py# host = hostport.rpartition("@")[2] (줄 79) — 주장과 일치 [268-3] (조사 7 의 RC3)
- 확인 RC193 — 확인 — plugins/spec-distill/tests/test_resume_candidate_names.sh#BAD="$D/x';touch PWNED;'-interview.state.md" (줄 36) — 주장과 일치 [268-5b] (조사 7 의 RC4)
- 확인 RC194 — 확인 — shared/docreview/scripts/docreview_state.py# if not isinstance(rec, list): (줄 2886) — 주장과 일치 [268-6b] (조사 7 의 RC5)
- 확인 RC195 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#산출 원문을 state 본문 `### 조사 <n> — <장치> · R<round> · 묶음 <b>` 아래 verbatim 으로… (줄 403) — 주장과 일치 [268-7] (조사 7 의 RC6)
- 확인 RC196 — 확인 — plugins/spec-distill/scripts/roadmap_status.py# err = "얕은 클론이라 공통 조상을 찾지 못한 것인지 알 수 없다" if src == 0 else "얕은 클론인지 읽지 … (줄 216) — 주장과 일치 [268-9] (조사 7 의 RC7)
- 확인 RC197 — 확인 — plugins/spec-distill/tests/test_bundle_coverage.sh#cp -R "$R" "$T/repo4"; chmod 000 "$T/repo4/docs/superpowers/specs/r8-d… (줄 212) — 주장과 일치 [268-10] (조사 7 의 RC8)
- 확인 RC198 — 확인 — shared/codex/codex_jsonl.py# git ls-files -- 'plugins/*/scripts/*' | grep -v '/codex_jsonl\\.py$' … (줄 27) — 주장과 일치 [268-11] (조사 7 의 RC9)
- 확인 RC199 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#I="$RD/review-i1-slot-${R}-b${B}-t${T}-intent.txt"; D="$RD/review-i1-s… (줄 434) — 주장과 일치 [277] (조사 7 의 RC10)
- 확인 RC200 — 확인 — shared/suite-lock/suite_lock.py# return Path(machine_dir) / FILES_DIR / LOCK_NAME (줄 49) — 주장과 일치 [321] (조사 7 의 RC11)
- 확인 RC201 — 미확인 — shared/test-selection/diff-test-results.py#NOT_RUNNERS = ("unclaimed", "support") (줄 54) — 그 자리는 있다 — 달라진 범위 전체는 본체가 읽지 않았다 [267-2] (조사 7 의 RC12)
- 확인 RC202 — 미확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#cat > "$RV/resp-${R}-b${B}-t${T}.txt" <<'QG_RESP_<8 hex>' (줄 520) — 그 자리는 있다 — 달라진 범위 전체는 본체가 읽지 않았다 [267-7] (조사 7 의 RC13)
- 확인 RC203 — 미확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#**칸 사본 — 나눠 돌림.** 나눠 돌리면 위 펜스 대신 묶음 호출마다 이 펜스를 돌린다. `<묶음 번호>` 는 `1` 부터… (줄 440) — 그 자리는 있다 — 달라진 범위 전체는 본체가 읽지 않았다 [267-4] (조사 7 의 RC14)
- 확인 RC204 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### R5 — 이전 · 재측정 / - 경로 예약: docs/superpowers/specs/, docs/superpowers… — 주장과 일치 [예약-conductor-R5] (조사 8 의 RC1)
- 확인 RC205 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E2 — 리더 덜기와 다시 띄우기 / - 브랜치: feature/conductor-step-guides, feature… — 예약 줄은 주장과 일치 — 에픽의 진행 상태는 조사가 추정이라 밝힌 것이다 [예약-conductor-E2] (조사 8 의 RC2)
- 확인 RC206 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E3 — 편지 걷기와 다른 서버에서 띄우기 / - 브랜치: feature/roadmap-mail-retire, feat… — 예약 줄은 주장과 일치 — 에픽의 진행 상태는 조사가 추정이라 밝힌 것이다 [예약-conductor-E3] (조사 8 의 RC3)
- 확인 RC207 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E4 — 새 형식 켜기 전 수리 / - 브랜치: feature/team-layout-repairs, feature/hu… — 예약 줄은 주장과 일치 — 에픽의 진행 상태는 조사가 추정이라 밝힌 것이다 [예약-conductor-E4] (조사 8 의 RC4)
- 확인 RC208 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E5 — 새 형식 켜기와 받는 길 / - 브랜치: feature/team-layout-default — 예약 줄은 주장과 일치 — 에픽의 진행 상태는 조사가 추정이라 밝힌 것이다 [예약-conductor-E5] (조사 8 의 RC5)
- 확인 RC209 — 확인 — docs/superpowers/roadmaps/2026-11-14-qg-epic-roadmap-intent-review-brief/roadmap.md#### R8 — qg 답 기록 · 다른 팀 읽기 뒤처리와 리뷰가 낸 막는 지적 / - 브랜치: feature/qg-answer… — 예약 줄은 주장과 일치 — 에픽의 진행 상태는 조사가 추정이라 밝힌 것이다 [예약-qg-R8] (조사 8 의 RC6)
- 확인 RC210 — 확인 — docs/superpowers/roadmaps/2026-11-14-qg-epic-roadmap-intent-review-brief/roadmap.md#### R9 — 지휘 절차의 qg 리뷰 뒤처리 — 믿는 자리 · 다시 들어오기 · 답 넘기기 / - 브랜치: feature/c… — 주장과 일치 [예약-qg-R9] (조사 8 의 RC7)
- 확인 RC211 — 확인 — docs/superpowers/roadmaps/2026-11-14-qg-epic-roadmap-intent-review-brief/roadmap.md#### R10 — qg 와 지휘 절차의 남은 가장자리 — R7 이 미룬 여덟 / - 브랜치: feature/qg-conduct… — 예약 줄은 주장과 일치 — 에픽의 진행 상태는 조사가 추정이라 밝힌 것이다 [예약-qg-R10] (조사 8 의 RC8)
- 확인 RC212 — 확인 — docs/superpowers/roadmaps/2026-11-20-test-method-rework-brief/roadmap.md#### E4 — 있는 테스트 정리 / - 경로 예약: plugins/spec-distill/tests/, plugins/qua… — 주장과 일치 [예약-test-method-E4] (조사 8 의 RC9)
- 확인 RC213 — 확인 — docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/roadmap.md### 결정 기록 / - F5 · 결정 · 2026-11-25 · 「PR 332 가 한 판 더 두지 않고 지운 옛 스크립트 하위… — 예약 줄은 주장과 일치 — 에픽의 진행 상태는 조사가 추정이라 밝힌 것이다 [예약-framing-전체] (조사 8 의 RC10)
- 확인 RC214 — 확인 — CLAUDE.md#`check_brief.py` 가 구조로 막는다 (줄 24) — 주장과 일치 [겹침-R5] (조사 8 의 RC11)
- 확인 RC215 — 확인 — plugins/quality-gates/tests/test_governance_no_capability_caps.sh#assert_contains "$LAW1_C" '인터뷰 brief 는 `check_brief.py` 가 구조로 막는다' "AC… (줄 223) — 주장과 일치 [겹침-E4] (조사 8 의 RC12)
- 확인 RC216 — 확인 — plugins/spec-distill/README.md#· 지금 이해 · 다음 결정 · 질문 하나 + 3-path (web=path(a)) (줄 47) — 주장과 일치 [겹침-357] (조사 8 의 RC13)
- 확인 RC217 — 확인 — plugins/spec-distill/dependencies.md#| superpowers | 7.0.2 | 2026-11-29 | 알림 | 없으면 컨텍스트 쌓기는 brief 까지 만들고 끝 … (줄 17) — 주장과 일치 [겹침-357] (조사 8 의 RC14)
- 확인 RC218 — 확인 — plugins/spec-distill/tests/test_conductor_ledger.py#class RetiredApproval(Repo): (줄 201) — 주장과 일치 [겹침-355] (조사 8 의 RC15)
- 확인 RC219 — 확인 — shared/tests/test_check_deps.sh#qgout="$(cd "$ROOT" && "$PY" plugins/quality-gates/scripts/check_deps.… (줄 66) — 주장과 일치 [겹침-357] (조사 8 의 RC16)
- 확인 RC220 — 확인 — shared/deps/check_deps.py#print("할 일: 못 잰 이유를 해결한 뒤 measure 를 다시 돌린다 — 판 칸은 손으로 적지 않는다.") (줄 397) — 주장과 일치 [겹침-357] (조사 8 의 RC17)
- 확인 RC221 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#(2026-10-19 실측: 도구는 거절, 셸은 됨). 셸로도 막히면 자기 worktr (줄 34) — 주장과 일치 [겹침-357] (조사 8 의 RC18)
- 확인 RC222 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E3 — … - 경로 예약: … docs/git-workflow/branch-strategy.md — 주장과 일치 [겹침-E3] (조사 8 의 RC19)
- 확인 RC223 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E4 — … - 경로 예약: … plugins/spec-distill/agents/relay-checker.md, … … — 주장과 일치 [겹침-E4] (조사 8 의 RC20)
- 확인 RC224 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E5 — … - 경로 예약: … plugins/spec-distill/skills/roadmap-draft/, … pl… — 주장과 일치 [겹침-E5] (조사 8 의 RC21)
- 확인 RC225 — 확인 — plugins/spec-distill/tests/test_suite_lock.py#(파일 이름; 이슈가 이름으로 든 항목 아님) — 주장과 일치 [겹침-355·357] (조사 8 의 RC22)
- 확인 RC226 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#(견준 것 — 겹침 없음 판정의 근거) — 주장과 일치 [겹침-없음] (조사 8 의 RC23)
- 확인 RC227 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### R3 — 지휘자 상태 브랜치 · 편지함 / - 경로 예약: … plugins/spec-distill/scripts/st… — 주장과 일치 [겹침-R3] (조사 8 의 RC24)
- 확인 RC232 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#**머지 뒤.** 머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을 끝낸다 (줄 3) — 같은 문단이 「머지 뒤 origin 을 받지 못했다」 줄을 함께 보이게 한다는 주장과 일치 (조사 10 의 RC1)
- 확인 RC233 — 확인 — plugins/spec-distill/tests/test_finish_pr_merge.sh#lacks '여기서 계속' (줄 68) — 주장과 일치 (조사 10 의 RC2)
- 확인 RC234 — 확인 — docs/testing.md### 지우기 · 합치기 · 줄이기의 승인과 기록 (줄 179) — 주장과 일치 (조사 10 의 RC3)
- 확인 RC235 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#2026-11-20 · 결정 · 물음 「로드맵 PR 이 머지된 뒤를 어떻게 할까요?」 (줄 595) — 결정 기록에 권장한 까닭이 없다는 주장과 일치 — 「파일 읽기부터 한다」 는 문장은 조사가 댄 134행이 아니라 plugins/spec-distill/skills/roadmap-draft/SKILL.md 92행에 있다 (조사 10 의 RC4)
- 확인 RC236 — 확인 — plugins/spec-distill/scripts/legacy_names.py#OLD_STATE_COMMAND = OLD_KIND[CONTEXT_STATE] (줄 31) — 옛 하위 명령 이름이 옛 종류 글자와 같은 상수에서 나온다는 주장과 일치 (조사 10 의 RC5)
- 확인 RC237 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/E5.md#- 범위: 한다: 새 형식을 기본으로 켜기 (줄 22) — 그 에픽의 범위에 로드맵 잡기 글과 「보내는 쪽의 끝」 이 있다는 주장과 일치 (조사 10 의 RC6)
- 확인 RC238 — 확인 — plugins/spec-distill/tests/test_state_path.sh#old_out=$(python3 "$HELPER" interview-state (줄 129) — 링크로 실린 파일까지 세는 검색(git grep)으로도 옛 하위 명령을 부르는 곳은 이 시험뿐이다 (본체 직접)
- 확인 RC239 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#**머지 뒤.** 머지가 확인되면 언제나 지휘자를 부르는 명령 줄을 보이고 턴을 끝낸다 (줄 3) — 주장과 일치 (조사 11 의 RC1)
- 확인 RC240 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#물음 「로드맵 PR 이 머지된 뒤를 어떻게 할까요?」 (줄 595) — 선택지가 둘이었고 「묻지 않고 이어 간다」 는 없었다는 주장과 일치 (조사 11 의 RC2)
- 확인 RC241 — 확인 — docs/superpowers/specs/2026-11-20-front-stage-restructure-design.md#앞 단계의 끝 질문에서 무엇을 골랐는지는 읽지 않는다 (줄 154) — 주장과 일치 (조사 11 의 RC3)
- 확인 RC242 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#이 줄이 지휘자를 부르는 명령이다 — 지휘자가 이 세션에서 로드맵의 에픽들을 끝까지 이끈다 (줄 246) — 주장과 일치 (조사 11 의 RC4)
- 확인 RC243 — 확인 — plugins/spec-distill/references/proceed-gate.md#로드맵 잡기의 정상 끝은 첫 줄 없이 지휘자 호출 한 줄만 보인다 (줄 100) — 주장과 일치 (조사 11 의 RC5)
- 확인 RC244 — 확인 — plugins/spec-distill/references/proceed-gate.md#**기타 칸 — 「여기서 계속」.** (줄 58) — 주장과 일치 (조사 11 의 RC6)
- 확인 RC245 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#승인된 로드맵의 에픽들을 이 세션이 끝까지 지휘한다 (줄 4) — 주장과 일치 (조사 11 의 RC7)
- 확인 RC246 — 확인 — plugins/spec-distill/references/conducting-resume.md#승인 뒤 계획 agent 를 보낸 직후처럼 끊기 좋은 자리에서 맥락이 무거우면 (줄 2) — 끊기 좋은 자리에 로드맵 잡기에서 지휘로 넘어가는 이음매가 없다는 주장과 일치(차례 36행도 지휘 중간만 든다) (조사 11 의 RC8)
- 확인 RC247 — 확인 — plugins/spec-distill/skills/roadmap-draft/references/pr-merge.md#3. **머지.** (줄 104) — 머지 판결이 백그라운드 알림 턴에 온다는 주장과 일치 (조사 11 의 RC9)
- 확인 RC248 — 확인 — plugins/spec-distill/tests/test_finish_pr_merge.sh#lacks '여기서 계속' (줄 68) — 주장과 일치 (조사 11 의 RC10)
- 확인 RC249 — 확인 — docs/superpowers/specs/2026-11-24-leader-step-guides-restart-design.md#설계 대화가 끝난 자리에서 맥락이 41만 토큰이어서 사용자가 압축하고 지휘자를 다시 불렀다 (줄 667) — 주장과 일치 (조사 11 의 RC11)
- 확인 RC250 — 확인 — docs/superpowers/intent/2026-11-29-issue-337-followup-intent.audit.md#내가 읽은 것: 「로드맵을 만든 직후에는 멈추지 않고 같은 세션이 지휘로 이어 가기를 바란다.」 — 고름 (줄 60) — 사용자가 고른 풀이라는 주장과 일치 — 조사가 댄 288행은 리뷰 인용이고 그 답 줄은 60행이다 (조사 11 의 RC12)
- 확인 RC251 — 확인 — plugins/project-init/hooks/post-tool-use.py#f"Rename the branch: git branch -m {shlex.quote(branch_name)} " (줄 544) — 훅은 규칙 밖 브랜치 이름에 일반 이름 바꾸기 안내를 낸다 (본체 직접)
- 확인 RC252 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#2. `git branch -m <접두><kebab-topic>` (줄 186) — 의도 싱크는 `worktree-` 접두가 붙는 것을 알고 걸음 2 에서 이름을 바꾸게 한다 (본체 직접)
- 확인 RC253 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#승낙 시 절차 — 순서 고정, **각 단계는 단순 명령 하나**(격리 세션의 git 가드가 복합 명령을 막는다): (줄 183) — 복합 명령이 막힌다는 것을 워크트리 걸음에만 적었고 상태 블록 펜스는 복합 명령이다 (본체 직접)
- 확인 RC254 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#base=\"$(git symbolic-ref --quiet refs/remotes/origin/HEAD 2>/dev/null… (줄 134) — 주장과 일치 [펜스-intent-sync] (조사 14 의 RC1)
- 확인 RC255 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#승낙 시 절차 — 순서 고정, **각 단계는 단순 명령 하나**(격리 세션의 git 가드가 복합 명령을 막는다): (줄 183) — 주장과 일치 [펜스-주의-intent-sync] (조사 14 의 RC2)
- 확인 RC256 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#claims_rc=0; CLAIMS_CONTRACT=\"$(cat \"$CLAIMS\")\" || claims_rc=$? (줄 256) — 주장과 일치 — 끝맺음 절차 글의 펜스는 줄 머리로 세면 6, 들여 쓴 것까지 세면 10 이다 [펜스-context-build] (조사 14 의 RC3)
- 확인 RC257 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#펜스 앞에 `ARG_PATH='<2 에서 Read 한 절대경로 — @ 가 발동하지 않았으면 빈 값>'` 한 줄을 붙여 같은 B… (줄 95) — 주장과 일치 [펜스-주의-context-build] (조사 14 의 RC4)
- 확인 RC258 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#cd \"<root>\" && python3 \"$SD/scripts/control_plane.py\" show (줄 100) — 주장과 일치 — 로드맵 잡기 본문의 펜스는 줄 머리로 세면 6, 들여 쓴 것까지 세면 7 이다 [펜스-roadmap-draft] (조사 14 의 RC5)
- 확인 RC259 — 확인 — plugins/spec-distill/skills/roadmap-draft/SKILL.md#아래 펜스의 자리표를 바꿔 Bash 로 한 번 돌린다. (줄 65) — 주장과 일치 [펜스-주의-roadmap-draft] (조사 14 의 RC6)
- 확인 RC260 — 미확인 — plugins/spec-distill/skills/spec-review/SKILL.md#[ -n \"$harness_sid\" ] && [ -n \"$STATE_DIR\" ] && python3 \"$SD/scri… (줄 301) — 펜스 수 21 과 대표 줄은 일치 — 펜스마다의 꼴은 조사도 본체도 전부 읽지 않았다 [펜스-spec-review] (조사 14 의 RC7)
- 확인 RC261 — 확인 — plugins/spec-distill/skills/spec-review/SKILL.md#같은 Bash 호출로 돌린다 — 호출마다 새 셸이라 앞 대입이 오지 않는다. (줄 804) — 주장과 일치 [펜스-주의-spec-review] (조사 14 의 RC8)
- 확인 RC262 — 미확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#[ -z \"${PAYLOAD:-}\" ] || { rb_top=\"$(python3 \"$PR/scripts/state_pa… (줄 62) — 펜스 수 15 와 대표 줄은 일치 — 펜스마다의 꼴은 조사도 본체도 전부 읽지 않았다 [펜스-reviewing-brief] (조사 14 의 RC9)
- 확인 RC263 — 확인 — plugins/spec-distill/skills/reviewing-brief/SKILL.md#Bash 도구는 호출마다 새 셸이라 누산기는 파일이어야 Step B 까지 산다 (줄 94) — 주장과 일치 [펜스-주의-reviewing-brief] (조사 14 의 RC10)
- 확인 RC264 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#cd \"<root>\" && python3 \"$SD/scripts/conductor_sync.py\" --roadmap \… (줄 88) — 주장과 일치 [펜스-epic-conductor] (조사 14 의 RC11)
- 확인 RC265 — 확인 — plugins/spec-distill/skills/epic-conductor/SKILL.md#아래 펜스를 Bash 로 한 번 돌린다(`<root>` 는 감시줄 `root=` 값, `<로드맵>` 은 2 에서 정한 경로). (줄 84) — 주장과 일치 [펜스-주의-epic-conductor] (조사 14 의 RC12)
- 확인 RC266 — 확인 — plugins/spec-distill/tests/test_request_framing_entry.sh#cm_block=\"$(awk '/^\\*\\*handoff 직전 커밋/{f=1} f&&/^```bash$/{c=1;next}… (줄 198) — 주장과 일치 [펜스-시험-test_request_framing_entry.sh] (조사 14 의 RC13)
- 확인 RC267 — 확인 — plugins/spec-distill/tests/test_finish_commit_roadmap.sh#( cd \"$1\" && CLAUDE_PLUGIN_ROOT=\"$SD\" bash -c \"${cf//\"$PH\"/$1/$… (줄 48) — 주장과 일치 [펜스-시험-test_finish_commit_roadmap.sh] (조사 14 의 RC14)
- 확인 RC268 — 확인 — plugins/spec-distill/tests/test_ledger_wiring.sh#awk -v b=\"<!-- $2:begin -->\" -v e=\"<!-- $2:end -->\" ' (줄 19) — 주장과 일치 [펜스-시험-test_ledger_wiring.sh] (조사 14 의 RC15)
- 확인 RC269 — 확인 — plugins/spec-distill/tests/test_epic_conductor_skill.sh#assert_eq \"$(python3 -I -c \"$ENTRY_FENCES\" < \"$SK\")\" \"6 1 1 0 0… (줄 84) — 주장과 일치 [펜스-시험-test_epic_conductor_skill.sh] (조사 14 의 RC16)
- 확인 RC270 — 확인 — plugins/project-init/hooks/post-tool-use.py#def check_branch_name(branch_name, pattern): ... if branch_name in PRO… (줄 532) — 주장과 일치 [브랜치-훅-규칙판정] (조사 15 의 RC1)
- 확인 RC271 — 확인 — plugins/project-init/hooks/post-tool-use.py#f\"Rename the branch: git branch -m {shlex.quote(branch_name)} \" f\"{… (줄 544) — 주장과 일치 [브랜치-훅-권하는이름] (조사 15 의 RC2)
- 확인 RC272 — 확인 — plugins/project-init/hooks/post-tool-use.py#if current in names and (_cwd_is_entered_worktree(cwd, worktree_name, … (줄 482) — 주장과 일치 [브랜치-훅-EnterWorktree갈래] (조사 15 의 RC3)
- 확인 RC273 — 확인 — plugins/project-init/hooks/post-tool-use.py#out[\"systemMessage\"] = \"\\n\\n\".join(human) (줄 668) — 주장과 일치 [브랜치-훅-채널] (조사 15 의 RC4)
- 확인 RC274 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#2. `git branch -m <접두><kebab-topic>` — `<접두>` 는 질문 앞 펜스가 낸 값. (줄 186) — 주장과 일치 [브랜치-의도싱크-걸음2] (조사 15 의 RC5)
- 확인 RC275 — 확인 — plugins/project-init/tests/test_post_tool_use_branch.sh#hook_ew \"$W/.claude/worktrees/x\" x; alerted worktree-x \"EnterWorktr… (줄 152) — 주장과 일치 [브랜치-시험-test_post_tool_use_branch.sh] (조사 15 의 RC6)
- 확인 RC276 — 확인 — plugins/project-init/tests/test_post_tool_use.py#self.assertIn(\"git branch -m hotfix-login feature/hotfix-login\", mod… (줄 383) — 주장과 일치 [브랜치-시험-test_post_tool_use.py] (조사 15 의 RC7)
- 확인 RC277 — 확인 — plugins/spec-distill/tests/test_request_framing_entry.sh#grep -qF '<접두><kebab-topic>' <<<\"$wt_block\" && ok \"AC12: <접두><kebab… (줄 130) — 주장과 일치 [브랜치-시험-test_request_framing_entry.sh] (조사 15 의 RC8)
- 확인 RC278 — 확인 — plugins/project-init/.claude-plugin/plugin.json#\"version\": \"6.0.0\" (줄 4) — 주장과 일치 [브랜치-훅-판올림] (조사 15 의 RC9)
- 확인 RC279 — 확인 — plugins/spec-distill/skills/intent-sync/SKILL.md#승낙 시 절차 — 순서 고정, **각 단계는 단순 명령 하나** (줄 183) — 이 파일은 열린 PR 넷의 파일 목록에 없고 진행 중인 로드맵 셋의 경로 예약 줄에도 없다 (본체 직접)
- 확인 RC280 — 확인 — plugins/project-init/hooks/post-tool-use.py#def check_branch_name(branch_name, pattern): (줄 532) — 이 파일은 열린 PR 넷의 파일 목록에 없다. 경로 예약은 지휘 맥락 경제 로드맵의 끝난 에픽 하나(상태 브랜치 · 편지함)의 줄에만 있다 (본체 직접)

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

- 라운드: 4 · 재리뷰 카운트 2 · 추가 라운드 1 — 승인 게이트 도달 사유: 상한 · 리뷰 완료: 예
- 결정: `## 8. 리뷰 결정` 9건 · 열린 채 남은 항목 0건(ask · decide 없음) — 4라운드에 채택한 결정 셋(abf668a4#r4.1 · abf668a4#r4.2 · f4aceed8#r4.1)과 저자가 고친 곳 둘(997c959a#r4.1 · 997c959a#r4.2)은 결과물에 반영했으나, 사용자가 추가 라운드를 더 열지 않아 엔진은 그 반영을 관측하지 못했다(엔진 요약에는 열린 지적 5개로 남는다)
- codex: 없음 — exit_nonzero(사용 한도) · 웹: Claude doc-critic-web · codex 부재 — 네 라운드 가운데 3라운드에만 codex 가 돌았다(실호출 4 · 성공 1)
- 냉독: 돌지 못함 — gap 을 세지 못했다(0건이 아니다). 읽어 보기 담당은 파일을 여는 도구가 없고, 본문 전문(약 4만 4천 자)을 프롬프트에 옮겨 싣는 중계가 두 번 잘렸다
- degrade: readback:unavailable(본문 전문을 싣지 못했다) · codex:exit_nonzero(사용 한도 — 1 · 2 · 4라운드)

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S2** ☑ 선택 (R1 — 이슈 #277 · #321):
  > 둘 다 넣지 않는다 (권장) — 이슈 #277 · #321 을 이번 일에 넣지 않는다
- **S3** ☑ 선택 (R1 — 다른 이슈의 작은 수리 후보):
  > 기준에 맞는 17개만 (권장) — 다른 이슈 넷의 작은 수리 후보 가운데 기준 밖 7개는 넣지 않는다
- **S4** ☑ 선택 (R1 — 옛 스크립트 이름 둘):
  > 지운다 (권장) — 옛 스크립트 이름 둘을 이번 일에서 지운다
- **S5** ☑ 선택 (R1 — CLAUDE.md Law 1 낱말):
  > 맞춘다 (권장) — CLAUDE.md Law 1 문장의 낱말을 철학 문서와 맞춘다
- **S6** ☑ 선택 (R2 — 반대 논거 ST1 의 판정):
  > 보완 (builder·orchestrator 추천) — 로드맵 PR 머지가 확인된 턴에 같은 세션이 지휘로 이어 가는 방향을 보완으로 정한다(ST1)
- **S7** ☑ 선택 (R3 — 위험 12줄의 처분):
  > 모두 위험으로 싣는다 (권장) — 맹점 조사가 낸 위험 12줄을 모두 결과물에 싣는다
- **S8** ☑ 선택 (R3 — 예약된 파일 · 열린 PR 과의 겹침):
  > 알리고 고친다 · 열린 PR 파일만 머지 뒤로 (권장) — 다른 로드맵이 예약했거나 열린 PR 이 바꾸는 파일에 닿는 항목
- **S9** ☑ 선택 (R3 — 이슈를 닫는 방식):
  > 처분을 미룸 표에 적고 닫는다 (권장) — 하지 않기로 했거나 기다리는 항목이 남을 때 이슈 #337 을 닫는 방식
- **S10** ☑ 선택 (R3 — 보이는 글자 · 동작 항목을 여쭙는 방식):
  > 설계 대화에서 묶음마다 표로 (권장) — 보이는 글자 · 동작을 바꾸는 항목을 여쭙는 방식
- **S11** ☑ 선택 (R4 — 걸으며 겪은 둘):
  > 기록만 남기고 넣지 않는다 (권장) — 의도 싱크를 걸으며 겪은 둘(펜스 거부 · 브랜치 이름 안내 갈림)
- **S12** ☑ 선택 (R4 — 지휘 도중의 멈춤 둘):
  > 넣지 않는다 (권장) — 지휘 도중의 멈춤 둘(기다리는 동안 · 처음 시작할 때)
- **S13** ☑ 선택 (R4 — 외부 근거의 처분):
  > 받아들인다 — 그 밖의 수리는 외부 선례 무관 (권장) — 맥락 길이에 관한 외부 근거 셋
- **S14** ☑ 선택 (R4 — 레포 조사 주장의 처분):
  > 사실로 받는다 — 미확인은 표시해 싣는다 (권장) — 조사가 낸 레포 주장
- **S15** ☑ 선택 (R5 — 열린 질문 목록 확인):
  > 이대로 넘긴다 (권장) — 설계로 넘기는 열린 질문은 둘(하나로 갈지 나눌지 · 보이는 글자와 동작을 바꾸는 항목 각각)
- **S16** ☑ 선택 (R6 — 넓어진 사실 뒤의 재확인과 조사 종료):
  > 넣지 않고 조사를 마친다 (권장) — 펜스 거부가 진입 skill 여섯 전부에 걸친 것으로 드러난 뒤에도 걸으며 겪은 둘은 넣지 않고 조사를 여기서 마친다
- **S17** ☑ 선택 (R7 — 분해 판단):
  > 나눈다 — 확정 뒤 로드맵 잡기로 (권장) — 이 일을 여럿으로 나눈다
- **S18** ☑ 선택 (brief 리뷰 1라운드 — 작은 수리 268-11):
  > 고친다 — 예외로 밝히고 유지 (권장) — brief 리뷰: 작은 수리 268-11 을 같은 한 글자 수정이 사본 넷에 반복되는 예외로 밝히고 17개를 유지한다
- **S19** ☑ 선택 (brief 리뷰 1라운드 — 기다리는 항목의 받는 곳):
  > 고친다 — 받는 곳을 고쳐 적는다 (권장) — brief 리뷰: 기다리는 항목은 미룸 표의 받는 곳을 실제로 받는 PR · 에픽 번호로 고쳐 적은 뒤 이슈 #337 을 닫는다(새 이슈는 만들지 않는다)
- **S20** ☑ 선택 (brief 리뷰 2라운드 — 받는 곳에 적을 것):
  > 고친다 — 실제로 할 곳만 적는다 (권장) — brief 리뷰: 기다리는 항목의 받는 곳 칸에는 그 수리를 실제로 할 곳(이 일의 에픽 · 이미 열린 이슈)만 적고 기다리는 PR 번호는 이유 칸에 둔다
- **S21** ☑ 선택 (brief 리뷰 2라운드 — 이어 가기의 둘째 경계):
  > 고친다 — 옆 설계에 맞춘다 (권장) — brief 리뷰: 이어 가기의 둘째 경계를 로드맵 잡기의 끝 글에만 두고 비우기(/clear)를 권하며, 지휘 쪽 지시서는 고치지 않고 그 로드맵에 알린다
- **S22** ☑ 선택 (brief 리뷰 3라운드 — 알림 턴의 규모 공시 자리):
  > 고친다 — 진입 검사 뒤 규모 공시 (권장) — brief 리뷰: 알림 턴에도 지휘자의 진입 검사를 그대로 거치고, 진입에 성공하면 첫 작업을 보내기 전에 규모를 보인다
- **S23** ☑ 선택 (brief 리뷰 3라운드 — 옛 표의 받는 곳):
  > 고친다 — 열린 이슈 번호로 적는다 (권장) — brief 리뷰: 받는 곳에는 수리를 맡은 기존 열린 이슈 번호를 쓰고, 이 일의 에픽이 직접 맡으면 수리를 끝낸 뒤 옛 표에 완료를 적고 이슈를 닫는다
- **S24** ☑ 선택 (brief 리뷰 4라운드 — 지휘 시작의 동의):
  > 고친다 — 머지 선택지 글에 밝힌다 (권장) — brief 리뷰: 머지 선택지 설명이 머지가 확인되면 이 세션이 바로 지휘를 시작한다고 밝혀, 이어 가기가 사용자가 고른 진행이 된다
- **S25** ☑ 선택 (brief 리뷰 4라운드 — 이슈를 닫는 때):
  > 고친다 — 맡은 항목이 끝난 뒤 닫는다 (권장) — brief 리뷰: 이 일이 맡은 항목(열린 PR 을 기다리는 것 포함)이 모두 끝난 뒤에 이슈를 닫는다 — 닫을 때 표에 남는 것은 하지 않기로 한 항목의 처분뿐이고, 받는 곳 규칙 셋은 이 일이 끝낼 때까지 이슈 번호를 그대로 두고 끝나면 완료를 적는다는 한 줄로 준다. 열린 PR 이 머지될 때까지 이슈가 열려 있다
- **S26** ☑ 선택 (brief 리뷰 4라운드 — 테스트 정리 설계와의 이음매):
  > 고친다 — 테스트 정리 쪽에 알린다 (권장) — brief 리뷰: 이유 문장 열넷의 처분을 테스트 정리 로드맵에 알리고, 그 로드맵이 묻고 알리기로 한 상대를 이 일이 이어받는다고 적는다

## 7. 확산 원자료

- «cc-best-practices» — https://code.claude.com/docs/en/best-practices — 「With a 1M-token window on most current models and compaction near the top of it, you'll rarely run out of context.」 · 「`/clear` between unrelated tasks.」 · 「Once `SPEC.md` exists, start a fresh session to build from it」 (1차 · 확인 2026-11-29)
- «anthropic-context-engineering» — https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents — 「Context, therefore, must be treated as a finite resource with diminishing marginal returns.」 · 「Compaction typically serves as the first lever in context engineering to drive better long-term coherence.」 (1차 · 확인 2026-11-29)
- «chroma-context-rot» — https://trychroma.com/research/context-rot — 「We observe that model performance varies significantly as input length changes, even on simple tasks.」 · 「Even a single distractor reduces performance relative to the baseline (needle only)」 (1차 · 확인 2026-11-29 — 앞 3분의 2 만 원문으로 읽음)

## 8. 리뷰 결정

- D1.1 · r1 · adopt · abf668a4#r1.1 · "고친다 — 예외로 밝히고 유지 (권장)" — 함께 넣기로 한 작은 수리 17개 가운데 하나(문서 문자열의 이스케이프 경고 고치기)는 파일 넷을 함께 고쳐야 해서 사용자가 정한 「한두 파일」 기준과 맞지 않는다 — 예외로 넣을지 기준대로 뺄지 정해야 한다(268-11 · C3 · C9).
- D1.2 · r1 · adopt · abf668a4#r1.2 · "고친다 — 받는 곳을 고쳐 적는다 (권장)" — 기다리는 항목을 남긴 채 이슈 #337 을 닫으면, 그 항목을 다시 찾을 길로 사용자가 만들어 둔 것이 바로 이 이슈라서 찾을 길이 함께 사라진다 — 기다리는 항목만은 살아 있는 받는 곳을 적고 닫을지 정해야 한다(C14).
- D2.3 · r2 · adopt · abf668a4#r2.1 · "고친다 — 실제로 할 곳만 적는다 (권장)" · supersedes D1.2 — 기다리는 항목의 받는 곳을 「기다리는 그 PR」 번호로 고쳐 적으면, 그 PR 은 파일이 겹쳐 기다릴 뿐 그 수리를 맡지 않아서 머지되는 순간 받는 곳이 다시 죽는다 — 리포의 미룸 읽기는 `#숫자` 를 「GitHub 이 처리 여부를 아는 이슈」 로 읽어 머지된 PR 이면 처리된 것처럼 보이고, 다른 로드맵의 에픽 번호는 「받는 곳 없음」 으로 읽는다. 받는 곳에는 그 일을 실제로 할 곳만 적을지 지금 글대로 둘지 정해야 한다(C20).
- D2.4 · r2 · adopt · abf668a4#r2.2 · "고친다 — 옆 설계에 맞춘다 (권장)" — 이어 가기의 둘째 경계(맥락이 무거우면 압축 줄과 지휘자 줄을 권하고, 지휘 쪽 끊기 좋은 자리에 이 이음매를 더한다)는 이미 승인된 옆 로드맵 설계와 부딪힌다 — 그 설계는 끊기 좋은 자리를 다섯으로 정하고 압축이 아니라 비우기를 권하며, 그 지시서를 통째로 고쳐 쓰는 계획이 PR 없이 브랜치에서 진행 중이라 「열린 PR 만 기다린다」 규칙에도 걸리지 않는다. 이 경계를 그 설계에 맞출지 지금 글대로 둘지 정해야 한다(C12 의 경계 ② · C13).
- D3.5 · r3 · adopt · abf668a4#r3.1 · "고친다 — 진입 검사 뒤 규모 공시 (권장)" — 알림 턴의 첫 출력으로 규모를 요구하면 지휘자가 먼저 보여야 하는 경고나 인계 질문과 충돌한다. 규모 공시의 자리를 작업 시작 전으로 정할까?
- D3.6 · r3 · adopt · abf668a4#r3.2 · "고친다 — 열린 이슈 번호로 적는다 (권장)" — 옛 설계문서의 미룸 표에 새 로드맵의 에픽 번호를 쓰면 같은 번호의 옛 에픽이 수리를 받은 것으로 표시될 수 있다. 두 로드맵에 걸친 인계는 실제로 맡을 열린 이슈를 통해 기록할까?
- D4.7 · r4 · adopt · abf668a4#r4.1 · "고친다 — 머지 선택지 글에 밝힌다 (권장)" — 묻지 않고 지휘로 이어 가는 것의 선례로 든 둘은 모두 사용자가 질문에서 고른 진행인데, 이어 가기 기본값에는 사용자가 고르는 자리가 없다 — 머지 질문의 답이 지휘 시작의 동의를 겸하게 할지 정해야 한다(C12 · C22).
- D4.8 · r4 · adopt · abf668a4#r4.2 · "고친다 — 맡은 항목이 끝난 뒤 닫는다 (권장)" — 기다리는 항목을 남긴 채 이슈를 닫는다는 결정과, 이 일이 맡은 항목은 수리를 끝낸 뒤에 닫는다는 결정이 같은 항목에서 부딪힌다 — 열린 PR 을 기다리는 항목이 남았을 때 이슈를 닫는지 열어 두는지가 정해져 있지 않다(C14 · C20 · C24).
- D4.9 · r4 · adopt · f4aceed8#r4.1 · "고친다 — 테스트 정리 쪽에 알린다 (권장)" — 이슈 #337 을 상대로 적어 둔 설계문서가 둘이 아니라 셋이다 — 진행 중인 테스트 정리 설계가 「이유 문장 열넷」 을 이 이슈와 나눠 맡는다고 적었는데 정본 문단과 닫기 회계에 빠져 있어, 그 설계를 닫기 회계와 알릴 곳에 넣을지 정해야 한다.
- docreview 계수 — spec-distill-59ec298a/2026-11-29-issue-337-followup-brief-cont-ee8cbf0bae0869bf r1: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-11-29-issue-337-followup-brief-cont-ee8cbf0bae0869bf r2: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-11-29-issue-337-followup-brief-cont-ee8cbf0bae0869bf r3: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-11-29-issue-337-followup-brief-cont-ee8cbf0bae0869bf r4: advice_new=0 · advice_repeat=0 · mc_preexisting_new=0
