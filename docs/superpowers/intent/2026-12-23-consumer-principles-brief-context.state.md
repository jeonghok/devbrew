---
type: context-state
seed: 없음
intent_record: docs/superpowers/intent/2026-12-23-consumer-principles-intent.md
session_id: feb7342c-80e6-4579-80ca-45fc230c8f5a
phase: 1
coverage:
  floor:
    root_problem:   {status: closed, evidence: "S1 원문 · S4 — 요청 범위를 넘으면 멈추고 묻는다", reopened: 0, reopen_log: []}
    landscape:      {status: closed, evidence: "S2 — 있는 것을 가리키고 빈 곳만 쓴다", reopened: 0, reopen_log: []}
    skepticism:     {status: closed, evidence: "S8 · S9 — steelman 0건, brief §5 검토 항목", reopened: 0, reopen_log: []}
    blind_spot:     {status: closed, evidence: "모델 판단으로 건너뜀 — 글 몇 곳을 고치는 일이고 첫 조사가 실패할 자리를 이미 냈다", reopened: 0, reopen_log: []}
    open_questions: {status: closed, evidence: "S9 — 남은 결정은 OQ1 하나, 설계로 넘긴다", reopened: 0, reopen_log: []}
  derived:
    - {name: internal_research, rationale: "레포 주장이 산출됐다 — 처분을 사용자에게 받는다", status: closed, evidence: "S3 · S7 — 레포 주장에 기댄 결정", reopened: 0, reopen_log: []}
    - {name: cause_attribution, rationale: "qg 가 증상만 막은 수정을 누가 찾고 재비판(관문 B · E)에서 어떻게 살려 두나", status: closed, evidence: "S3 · S8", reopened: 0, reopen_log: []}
    - {name: temporary_fix_disclosure, rationale: "임시 처방이라고 밝힌 글이 리뷰어에게 닿는 자리와 꼴", status: closed, evidence: "S5 · S8", reopened: 0, reopen_log: []}
orchestration:
  focused_dimension: null
  research_dispatches: {coverage_mapper: 1, blind_spot_prober: 0, steelman_builder: 0, repo_researcher: 0, open_researcher: 0}
  research_limit: 60
  saturation_limit: 5
  research_log:
    - {n: 1, device: coverage-mapper, round: 1, batch: 1, changed: [OQ1, OQ2, OQ3, OQ4], opened: [OQ5, OQ6], summary: "관문 B 충돌 · 임시 처방 글의 전달 경로 · 오탐 비용 · 겹치는 로드맵을 더했다"}
    - {n: 2, device: orchestrator, round: 1, batch: 2, changed: [OQ3], opened: [], summary: "레포 주장 스물둘 확인 · E4 4/6 · 열린 PR 496"}
    - {n: 3, device: orchestrator, round: 2, batch: 3, changed: [], opened: [], summary: "웹 근거 둘을 원문으로 다시 읽음 — 하나는 맞고, 긴급 변경 글은 임시 처방의 근거가 못 된다"}
    - {n: 4, device: orchestrator, round: 3, batch: 4, changed: [], opened: [], summary: "가리킬 대상인 superpowers 의 라이선스 · 유지 · 쓰임을 GitHub 에서 확인"}
  saturation_log: []
  open_decisions:
    - {id: OQ1, text: "단계마다 두 원칙을 어느 글에 실을까", dimension: open_questions, status: open, resolved_by: null}
    - {id: OQ2, text: "원칙 문장을 새로 쓸까, 있는 것(existing-first.md · superpowers systematic-debugging 등)을 가리킬까", dimension: landscape, status: resolved, resolved_by: S2}
    - {id: OQ3, text: "에픽 E6(이슈 445)과 고칠 파일이 겹치나, 겹치면 순서를 어떻게 할까", dimension: open_questions, status: resolved, resolved_by: S7}
    - {id: OQ4, text: "qg 가 증상만 막은 수정을 막게 할 때, 이 변경이 하지 않은 일을 하라는 지적을 낮추는 재비판 규칙과 어떻게 맞출까", dimension: cause_attribution, status: resolved, resolved_by: S3}
    - {id: OQ5, text: "임시 처방이라는 것을 어디에 어떤 꼴로 밝혀 리뷰어에게 닿게 할까", dimension: temporary_fix_disclosure, status: resolved, resolved_by: S11}
    - {id: OQ6, text: "효과와 오탐을 무엇으로 확인할까", dimension: open_questions, status: resolved, resolved_by: S6}
    - {id: OQ7, text: "근본 해결이 요청 범위를 넘을 때 어떻게 할까(추천 근거가 모델 짐작이던 답의 다시 확인)", dimension: root_problem, status: resolved, resolved_by: S4}
    - {id: OQ8, text: "임시 표시를 두지 않으면 임시라고 밝힌 수정은 막지 않는다는 예외(기록 라운드 2 의 Q5)도 없앨까", dimension: temporary_fix_disclosure, status: resolved, resolved_by: S8}
    - {id: OQ9, text: "맹점 조사를 건너뛰어 아직 드러나지 않은 가정이 있을 수 있다 — 설계에서 다시 볼까", dimension: blind_spot, status: open, resolved_by: null}
    - {id: OQ10, text: "급한 변경을 그대로 내보낼지 언제 물을까", dimension: open_questions, status: resolved, resolved_by: S10}
    - {id: OQ11, text: "사용자가 범위를 줄인 수정이 막히면 자동 수정은 어디까지 할까", dimension: open_questions, status: resolved, resolved_by: S14}
    - {id: OQ12, text: "그대로 내보내기로 한 답을 머지 관문이 어떻게 받을까", dimension: open_questions, status: resolved, resolved_by: S15}
trivia_escape_armed: false
user_statements:
  - id: S2
    source: chosen
    round: 1
    text: "있는 것을 가리키고 빈 곳만 쓴다 (Recommended) — 두 글은 그대로 부르고, 빠진 부분만 짧게 새로 쓴다"
  - id: S3
    source: chosen
    round: 1
    text: "남은 실패를 구체로 보일 때만 (Recommended) — 같은 원인으로 아직 실패하는 입력이나 경로를 대야 막는다"
  - id: S4
    source: chosen
    round: 1
    text: "멈추고 묻는다 (Recommended) — 원인과 근본 해결안을 보이고 어디까지 할지 묻는다"
  - id: S5
    source: verbatim
    round: 2
    text: "남기지 말까 변명만 할거 같은데"
  - id: S6
    source: chosen
    round: 2
    text: "작은 예제 세 가지 (Recommended) — 증상만 막은 수정 · 원인을 고친 수정 · 임시라고 밝힌 수정을 만들어 qg 가 다르게 판정하는지 본다"
  - id: S7
    source: chosen
    round: 2
    text: "qg 먼저, 나머지는 뒤에 (Recommended) — 설계는 하나로 쓰고 PR 을 둘로 나눈다. qg 는 바로 고치고 겹치는 파일은 앞선 작업이 머지된 뒤 고친다"
  - id: S8
    source: chosen
    round: 3
    text: "예외 없이 막는다 (Recommended) — Claude 가 스스로 빠져나갈 문구가 없다. 급해서 그대로 내보낼지는 qg 결과를 본 사용자가 정한다"
  - id: S9
    source: chosen
    round: 3
    text: "조사를 마친다 (Recommended) — 어느 글에 실을지는 설계로 넘기고, 맹점 조사와 조사 충분성 판정은 건너뛴다"
  - id: S10
    source: chosen
    round: 4
    text: "고친다 — 급하다고 했을 때만 묻기 (Recommended) — qg 의 차단 판정은 유지하고, 긴급 배포를 요청한 경우에만 자동 수정 전에 그대로 내보낼지 묻는다"
  - id: S11
    source: chosen
    round: 4
    text: "고친다 — 시키지만 않기 (Recommended) — 표시를 의무로 요구하지 않는다. 자발적으로 표시해도 qg 의 차단 판정에는 영향을 주지 않는다"
  - id: S12
    source: chosen
    round: 4
    text: "고친다 — 고칠 자리 넷으로 (Recommended) — 기준 글 · 재비판 관문 · codex 지시 · 외부 리뷰어 지시를 설계에 넘긴다"
  - id: S13
    source: chosen
    round: 4
    text: "고친다 — 고칠 후보에서 빼기 (Recommended) — 컨텍스트 쌓기의 근본 원인 줄은 먼저 찾으라는 줄이 같은 절에 있어 고칠 후보에서 뺀다"
  - id: S14
    source: chosen
    round: 5
    text: "고친다 — 정한 범위 안에서만 자동 수정 (Recommended) — 담당자는 사용자가 정한 범위 안에서만 고친다. 근본 해결이 그 범위를 넘으면 차단 판정을 유지하고, 못 고친 이유와 함께 기존 사용자 결정 절차로 돌려보낸다"
  - id: S15
    source: chosen
    round: 5
    text: "고친다 — 스크립트가 답을 받게 (Recommended) — 그대로 내보내기로 하면 기존 스크립트가 답과 남긴 지적을 기록하고, 그 지적 때문에 머지 준비가 막히지 않게 한다. qg 의 차단 판정과 다른 머지 조건은 유지한다"
confirm_repost_count: 0
brief_review_degradations: []
---

## 풀린 입력

~~~~
---
type: intent-record
---

## 원문
~~~
근본적인 해결방안을 우선한다. 그리고 검증된 것들을 조합해 쓰는 방향

devbrew 소비하는 곳에서 그원칙으로 가면 좋겠어서
~~~

## 문답

### 라운드 1
- Q1 물은 것: 소비 레포에서 devbrew skill 을 돌릴 때만 이 원칙을 따르면 되나, skill 없이 시키는 일에도 따라야 하나?
  - 추천: skill 없이 하는 일까지, 그 레포에서 Claude 가 하는 일 전부 · 근거: 사용자의 말 · 내줌: 세션마다 실리는 글이 늘고 남의 레포의 평소 작업 방식까지 건드린다
  - 답: [직접 말함]
- Q2 물은 것: 원칙이 안 지켜져 아쉬웠던 일은 어느 쪽인가 — (가) 버그를 증상만 막고 넘어감 (나) 있는 도구를 두고 직접 만듦 (다) 둘 다. 사례가 있으면 한 줄
  - 추천: (다) 둘 다 · 근거: 모델 짐작 · 내줌: 고칠 자리가 많고 효과를 확인할 장면도 둘이 된다
  - 답: [추천 수락]
- Q3 물은 것: 근본 해결이 요청보다 훨씬 클 때, 원인과 근본 해결안을 먼저 보이고 어디까지 할지 물으면 되나?
  - 추천: 네 — 요청 범위 안이면 묻지 않고 근본 해결로 가고, 범위를 넘을 때만 묻는다. 임시 처방을 하면 임시라고 밝힌다 · 근거: 모델 짐작 · 내줌: 묻느라 멈추는 일이 늘고, 말없이 끝까지 고쳐 주기를 바라는 때에는 번거롭다
  - 답: [추천 수락]
- Q4 물은 것: 「검증된 것」 의 뜻으로 지금 existing-first.md 의 뜻(대상: 레포 안의 것 · 플랫폼 기본 기능 · 유지되는 플러그인과 skill · 널리 쓰이는 패키지. 사용량 · 유지 상태는 합격선 없이 보이기만 하고, 새로 들이는 것은 승인을 받는다)을 그대로 쓸까?
  - 추천: 네, 그대로 쓴다 · 근거: 읽은 사실 · 내줌: 합격선이 없어 덜 검증된 것도 후보에 오르고, 거르는 일은 승인하는 사람 몫으로 남는다
  - 답: [추천 수락]

받은 답:
~~~
스킬 쓰는경우
나머진 yes
~~~

### 라운드 2
- Q5 물은 것: 문제를 고친다는 변경이 원인은 두고 증상만 막았다면, qg 가 머지 전에 고쳐야 할 지적으로 올릴까?
  - 추천: 네, 막는다 — 단, 임시 처방이라고 밝힌 변경은 막지 않고 참고 의견으로만 남긴다 · 근거: 사용자의 말 · 내줌: qg 가 막는 경우가 늘고, 원인을 잘못 짚은 오탐이 머지를 늦출 수 있다
  - 답: [추천 수락]
- Q6 물은 것: 이미 있는 도구나 코드를 두고 새로 만든 변경은 qg 가 알리기만 하고 막지는 않게 할까?
  - 추천: 네, 참고 의견으로만 둔다 — 단, 설계에서 쓰기로 승인한 것을 안 쓰고 다시 만들었으면 지금처럼 요구를 어긴 것으로 보고 막는다 · 근거: 읽은 사실 · 내줌: 설계 없이 바로 만든 중복은 알림만 받고 그대로 머지될 수 있다
  - 답: [추천 수락]

받은 답:
~~~
전부 yes
~~~

## 뒤 단계로 넘김
- 단계(의도 맞추기 · 컨텍스트 쌓기 · 설계 · 계획 · 구현 · 지휘 · qg)마다 두 원칙을 어느 글에 실을지
- 원칙 문장을 새로 쓸지, 이미 있는 것(`existing-first.md` · superpowers 의 `systematic-debugging` 등)을 가리킬지
- conductor-context-economy 로드맵의 에픽 E6(이슈 #445)과 고칠 파일이 겹치는지, 겹치면 순서를 어떻게 할지

## 모델의 메모
이 절은 모델이 쓴 것이고 사용자의 말이 아니다.
- 추론: 라운드 1 의 「스킬 쓰는경우」 를 「devbrew 의 skill 을 쓰는 동안만」 으로 읽었다. 그래서 소비 레포의 지시 파일(CLAUDE.md · AGENTS.md)에 원칙을 심는 일은 범위 밖이라고 라운드 2 앞에서 알렸고, 고쳐 달라는 답은 없었다.
- 추론: 라운드 2 앞에서 「의도 맞추기부터 설계 · 계획 · 구현 · 지휘까지는 이 원칙을 따르는 것으로 보겠다」 고 알렸고, 고쳐 달라는 답은 없었다. 따로 물은 것은 qg 뿐이다.
- 읽은 사실: 「있는 것 먼저」 는 spec-distill 에 이미 있다 — `plugins/spec-distill/references/existing-first.md`, context-build SKILL 의 「있는 것 먼저」 문단, 설계 리뷰 프로필 `design-doc.md` 의 `approaches_comparison`, 계획 · 구현 넘김 글(`brief-handoff.md` · `conductor-dispatch.md` · spec-review SKILL)의 마지막 전체 리뷰 문장.
- 읽은 사실: 「근본 해결 우선」 을 원칙으로 적은 문장은 플러그인 글에서 찾지 못했다(낱말 검색). 가까운 것은 `design-doc.md` 의 `problem_definition` 한 줄이다.
- 읽은 사실: qg 의 `plugins/quality-gates/references/review-criteria.md` 는 막는 지적을 셋(변경이 만든 동작이 틀림 · 의도 출처의 요구를 어김 · 변경이 더한 통제가 뚫림)으로 한정한다. 증상만 막은 수정은 이 셋에 이름으로 들어 있지 않다. `code-recritic` 은 이 변경이 하지 않은 일을 하라는 처방을 SUGGESTION 으로 낮춘다 — Q5 의 답과 부딪칠 수 있다.
- 읽은 사실: `design-doc.md` 의 `overdesign` 은 더 단순한 대안을 권한다. 근본 해결안을 증상만 막는 안으로 줄이라는 판정이 나올 수 있는 자리다.
- 읽은 사실: 이슈 #445 의 설계(브랜치 `feature/principles-flow`)는 플러그인이 까는 HANDBOOK 틀에 devbrew 의 원칙을 넣지 않는다고 정했다. 근거는 그 brief 의 S14 — 사용자가 「달라져도 된다 (Recommended) — devbrew 의 HANDBOOK 에 devbrew 만의 원칙을 담아 플러그인 틀과 달라지게 한다」 선택지를 골랐다. 이 일은 레포의 원칙 파일이 아니라 플러그인 글을 다룬다.
- 확인 못 함: 두 원칙이 실제로 지켜지지 않은 사례. Q2 에서 사례를 청했으나 답에 없었다.
- 확인 못 함: superpowers 의 `systematic-debugging` 본문은 읽지 않았다(목록의 설명만 봤다).
- 열린 것: 「뒤 단계로 넘김」 의 셋.
- 이름 조회: 없음 — 웹에서 확인할 이름이 없었다.
~~~~

### 조사 1 — coverage-mapper · R1 · 묶음 1

계약을 받았다. 차원 제안과 주장을 낸다. 모두 제안이고 admit 은 orchestrator 가 정한다.

**먼저 볼 것 셋**
1. OQ4 는 관문 E(과잉 처방 lower)만의 문제가 아니다. 관문 B(변경 전부터 있던 결함은 reject)가 더 세게 부딪칠 수 있다(RC5). 증상만 막은 수정에서 남은 원인은 대개 변경 전부터 있던 것이다.
2. 「임시 처방이라고 밝히면 막지 않는다」(Q5)는 밝힌 글이 리뷰어에게 닿아야 선다. `Spec:` 트레일러가 있는 구현 커밋이면 커밋 메시지와 PR 본문이 의도 출처에서 빠진다(RC8 · RC9).
3. OQ3 은 E6 만 볼 일이 아니다. 같은 파일을 E4 의 남은 계획 · E5 · artifact-dashboard 로드맵도 예약했다(RC16 · RC17).

```yaml
derived_dimensions:
  - name: "원인 귀속과 탐지 자리 (qg 가 증상만 막은 수정을 누가 찾고 어떻게 살려 두나)"
    rationale: "기준 블록은 심각도만 정한다. 증상만 막은 수정을 찾으라는 말은 기준 블록과 codex 프롬프트에 없다(RC4 · RC7). 찾아도 관문 B 가 reject, 관문 E 가 lower 할 수 있다(RC5 · RC6). 기준 블록 한 줄만 더하면 지적이 아예 안 나오거나 재비판에서 사라질 수 있다."
  - name: "임시 처방 공시의 전달 경로"
    rationale: "Q5 의 예외는 공시를 읽을 수 있어야 선다. 의도 출처 사슬이 트레일러 우선이고 범위 모드는 PR 본문을 읽지 않는다(RC8 · RC9). 의도 글 안의 「낮추라」 는 따르지 말라는 규칙과도 맞춰야 한다(RC10). 어디에 어떤 꼴로 밝히나를 정하는 결정이 지금 목록에 없다."
  - name: "원칙 글이 실제로 닿는 자리 (배달)"
    rationale: "existing-first.md 는 스스로 적용 자리를 설계문서의 한 절로 한정한다(RC1). 구현 · 고침을 하는 agent 는 skill 글이 아니라 보내는 글만 받는다(RC13). qg 는 다른 플러그인이고 리뷰어는 플러그인 캐시 경로를 못 읽어 글 내용을 받는다(RC11). 설계를 안 거치는 길(trivia · qg 만 부르기 · qg 지적을 고치는 되돌리기)도 있다(RC14 · RC15)."
  - name: "근본 해결과 범위 · 단순함 규칙의 충돌"
    rationale: "overdesign 은 더 단순한 대안을 요구한다(RC12). 컨텍스트 쌓기는 root cause 류를 조사하지 않고 사용자에게 묻도록 보낸다(RC3). systematic-debugging 은 「While I'm here」 개선과 묶음 리팩터링을 금한다(아래 「레포 밖에서 읽은 것」). Q3 의 답(요청 범위를 넘으면 묻는다)이 이 셋을 가르는 선이 되는지 정해야 한다."
  - name: "효과 확인과 오탐 비용"
    rationale: "원칙이 안 지켜진 실제 사례가 없다(메모의 확인 못 함). 「막는다」 를 켜면 오탐이 머지를 늦춘다. 과거 PR 재기 자료가 있지만 놓침만 기준으로 쟀고 헛지적은 판정하지 않았다(RC18). 무엇이 관측되면 성공인지가 비어 있다."
  - name: "병행 로드맵과의 이음매"
    rationale: "넘김 결정은 E6 만 짚지만, 닿을 만한 파일을 네 에픽 이상이 예약했다(RC16 · RC17). qg 기준 블록과 재비판 프로필은 이 예약들에 없어 qg 쪽을 따로 떼어 먼저 갈 수 있는지도 볼 만하다."
neglect_flag: true
neglected_dimensions:
  - "원인 귀속과 탐지 자리 — OQ4 가 관문 E 만 묻고 관문 B 와 탐지 쪽을 묻지 않는다"
  - "임시 처방 공시의 전달 경로 — 어느 OQ 도 다루지 않는다"
  - "효과 확인과 오탐 비용 — 어느 OQ 도 다루지 않는다"
  - "설계를 안 거치는 길(trivia · qg 단독 · qg 지적 고침)"
confidence: 0.85
repo_claims:
  - id: RC1
    path: "plugins/spec-distill/references/existing-first.md"
    anchor: "설계문서의 `## 있는 것 검토` 절을 쓸 때 따른다"
    line: 3
    claim: "「있는 것 먼저」 의 정본은 적용 자리를 설계문서의 한 절로 적는다. 대상(6행) · 문턱 아닌 정보 여섯 칸(14행) · 승인(26–31행)은 Q4 의 답과 같다. 「조합」 에 가까운 말은 영어 절 판정표의 Compose(약한 후보 여럿이면 작은 패키지 2–3개를 묶는다, 87행)뿐이다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC2
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "**있는 것 먼저.** 무엇을 만들자는 결정이 열리면"
    line: 324
    claim: "메모의 읽은 사실이 맞다. 컨텍스트 쌓기에 「있는 것 먼저」 문단이 있고 existing-first.md 를 Read 로 가리킨다(334행). 기본은 맞는 것 위에서 만드는 쪽이고 바깥 것은 사용자 검토 뒤에만 쓴다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC3
    path: "plugins/spec-distill/skills/context-build/SKILL.md"
    anchor: "(d) **ontological**"
    line: 276
    claim: "3-path routing 이 essence/root cause 류 질문을 「사용자에게 묻기」 로 보낸다. 버그의 근본 원인처럼 코드로 찾을 수 있는 것도 이 글자대로면 조사 대신 질문으로 갈 수 있다. 메모가 짚지 않은 자리다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC4
    path: "plugins/quality-gates/references/review-criteria.md"
    anchor: "막는 지적(CRITICAL · IMPORTANT)은 아래 셋 중 하나일 때만이다"
    line: 3
    claim: "메모가 맞다. 막는 지적은 셋(변경이 만들거나 고친 동작이 틀림 · 의도 출처의 요구를 어김 · 변경이 더하거나 고친 통제가 뚫림)뿐이고 증상만 막은 수정은 이름으로 없다. 「추상화·일반화·방어 코드 추가」 는 선택 사항이다(10행). 같은 원인이 다른 입력에서 여전히 실패함을 보이면 첫째 조건에 들 여지는 있다(추론)."
    touches: []
    decides: [OQ4]
  - id: RC5
    path: "plugins/quality-gates/references/recritic-code-profile.md"
    anchor: "**B — 이 변경이 도입했는가.**"
    line: 16
    claim: "변경 전부터 있던 결함이고 변경이 그것과 상호작용하지 않으면 선재 결함으로 reject 의 근거가 된다. 증상만 막은 수정의 남은 원인은 대개 선재 결함이라, reject 될지는 「상호작용」 을 어떻게 읽느냐에 달렸다. 글이 이 경우를 말하지 않는다. OQ4 가 놓친 충돌이다."
    touches: []
    decides: [OQ4]
  - id: RC6
    path: "plugins/quality-gates/references/recritic-code-profile.md"
    anchor: "**E — 처방이 이 변경의 범위를 넘는가.**"
    line: 25
    claim: "메모가 맞다. 변경이 하지 않은 일을 처방하고 이 변경에서 생기는 구체적 실패를 못 보이면 lower 한다. 같은 문단에 「구체적 실패 경로를 보이면 lower 하지 않는다」 가 있어, 남은 실패를 보이라고 요구하면 관문 E 를 고치지 않고도 맞출 수 있다. 관문 D 의 경계 줄처럼 예외 한 줄을 더하는 선례도 같은 자리에 있다. code-recritic.md 74행이 같은 규칙을 되풀이하고 test_recritic_code_profile.sh 204–209행이 이 문장들을 글자로 문다."
    touches: []
    decides: [OQ4]
  - id: RC7
    path: "plugins/quality-gates/scripts/build_codex_prompt.py"
    anchor: "PROMPT_TEMPLATE"
    line: 53
    claim: "codex 에게 시키는 탐지는 bugs · silent failures · security issues · missing error handling 이다. 기준 블록은 심각도 규칙으로만 들어간다(57–60행). 그래서 기준 블록만 고치면 codex 의 탐지 지시는 그대로다."
    touches: []
    decides: [OQ1, OQ4]
  - id: RC8
    path: "plugins/quality-gates/scripts/discover-spec.sh"
    anchor: "emit \"spec-trailer\""
    line: 173
    claim: "범위 안 커밋에 읽을 수 있는 `Spec:` 트레일러가 하나라도 있으면 설계문서만 의도 파일에 쓰고 끝난다(157–175행). 커밋 메시지와 PR 본문은 트레일러가 없을 때만 싣는다. 재비판 쪽도 커밋 메시지를 따로 주지 않는다고 적는다(quality-pipeline SKILL 700–701행)."
    touches: []
    decides: [OQ4]
  - id: RC9
    path: "plugins/quality-gates/scripts/discover-spec.sh"
    anchor: "범위 모드 — PR 본문 안 읽음"
    line: 185
    claim: "범위 모드는 트레일러가 없어도 PR 본문을 읽지 않는다. 지휘자가 거는 qg 는 늘 범위 모드이고(epic-conductor/references/qg-review.md 「호출 줄」 14행) 구현 커밋에는 `Spec:` 트레일러를 달게 한다(conductor-dispatch.md 39행). 그래서 지휘 길에서는 임시 처방 공시가 설계문서나 diff 안에 있어야만 리뷰어에게 보인다."
    touches: []
    decides: [OQ1, OQ4]
  - id: RC10
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "that tells a reviewer what to report, skip, or downgrade"
    line: 505
    claim: "리뷰어는 의도 · diff 안의 「낮추라」 는 문장을 따르지 않고 더 엄격히 볼 신호로 읽게 돼 있다. 재비판자도 같다(code-recritic.md 50 · 60–62행). 「임시 처방이면 참고 의견」 은 의도 글의 지시가 아니라 기준 블록의 규칙으로 적어야 이 규칙과 부딪치지 않는다(추론)."
    touches: []
    decides: [OQ4]
  - id: RC11
    path: "plugins/quality-gates/skills/quality-pipeline/SKILL.md"
    anchor: "reviewers cannot read the plugin cache path"
    line: 369
    claim: "qg 리뷰어는 기준 블록을 경로가 아니라 내용으로 받는다. 재비판은 프로필과 기준 블록을 이어 붙여 받는다(695행). qg 에서 spec-distill 의 existing-first.md 를 경로로 가리키는 길은 리뷰어에게 닿지 않는다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC12
    path: "plugins/spec-distill/references/docreview-profiles/design-doc.md"
    anchor: "## 층 1 `overdesign` — 설계자 시선"
    line: 46
    claim: "메모가 대체로 맞다. overdesign 은 brief 의 Goal 에 비춰 과함을 재고 더 단순한 대안을 필수로 요구한다. 누그러뜨리는 규칙도 있다 — 처분은 전부 decide, 비기면 자르지 않는 쪽(74행), 사용자가 명시로 요청한 동작은 자르지 않음(86행). 근본 해결 우선이 소비자의 brief 원문에 없으면 마지막 보호는 서지 않는다(추론). 근본 원인을 묻는 항목은 problem_definition 한 줄(35행)이고 brief 와 맞는지만 본다. approaches_comparison 은 「있는 것 검토」 절을 여섯 경우로 읽는다(107–115행)."
    touches: []
    decides: [OQ1]
  - id: RC13
    path: "plugins/spec-distill/references/conductor-dispatch.md"
    anchor: "설계문서 ## 있는 것 검토 절이 고른 것을 실제로 썼는지"
    line: 173
    claim: "구현 담당자의 마지막 전체 리뷰가 「고른 것을 썼나」 를 묻는다. 같은 뜻이 team 펜스(199행) · brief-handoff.md 23행 · epic-handoff.md 두 줄 · spec-review SKILL 에 있다. 구현 펜스에 근본 원인이나 임시 처방을 말하는 줄은 없다. 일부 문장은 테스트가 같은 글자로 문다(test_end_gates.sh · test_review_handoff_order.sh · test_conductor_dispatch_reference.sh)."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC14
    path: "plugins/spec-distill/skills/epic-conductor/references/merge-prep.md"
    anchor: "`superpowers:systematic-debugging` 으로 원인을 찾아 고치거나 이유를 적는다"
    line: 37
    claim: "systematic-debugging 을 가리키는 선례가 있다 — 머지 준비의 새 실패 처리(37 · 54행)와 conducting-step-5.md 16행. qg 막는 지적을 되돌려 고치는 길(qg-review.md 310행)은 receiving-code-review 만 부른다. 가리키는 방식은 이미 쓰이지만 버그를 고치는 자리 전부에 있지는 않다."
    touches: []
    decides: [OQ1, OQ2]
  - id: RC15
    path: "plugins/spec-distill/references/trivia-escape.md"
    anchor: "**그대로** — 다음 안내를 내고 진행하지 않는다"
    line: 29
    claim: "trivia 로 빠지면 skill 이 안내만 내고 끝난다. Q1 의 답(skill 을 쓰는 동안만)대로면 그 뒤의 수정에는 원칙이 닿지 않는다."
    touches: []
    decides: [OQ1]
  - id: RC16
    path: "docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md"
    anchor: "### E6 — 원칙이 내려가고 올라가는 길"
    line: 110
    claim: "E6 의 경로 예약 가운데 이 일이 닿을 만한 것은 conductor-dispatch.md · merge-prep.md · spec-distill README 다. existing-first.md · context-build · intent-sync · spec-review · design-doc.md · quality-gates 파일은 E6 예약에 없다. 더 앞서 부딪치는 것은 E4(93행: design-doc.md · spec-review SKILL · epic-handoff.md · conductor-dispatch.md · merge-prep.md)와 E5(104행: brief-handoff.md)다. E6 의 첫 PR 은 E4 가 다 머지된 뒤, 둘째는 E5 뒤에 시작한다(121행). E4 설계의 계획 표에는 계획 4(글 · 리뷰어 프로필)와 계획 6 이 남은 것으로 읽힌다 — 실제 머지 상태는 git 으로 확인하지 않았다."
    touches: []
    decides: [OQ3]
  - id: RC17
    path: "docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md"
    anchor: "### E3 — 도표와 같은 이해"
    line: 32
    claim: "다른 로드맵도 같은 파일을 예약했다. artifact-dashboard 의 E2 · E5 가 conductor-dispatch.md(30 · 60행), E2 가 qg-review.md, E3 가 design-doc.md(40행)다. qg-rethink 로드맵 E5 는 quality-pipeline SKILL 과 security-reviewer 를 예약하지만 review-criteria.md · recritic-code-profile.md 는 예약하지 않는다. 각 에픽이 지금 도는지는 확인하지 않았다."
    touches: []
    decides: [OQ3]
  - id: RC18
    path: "docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md"
    anchor: "「더 낫다」 의 기준"
    line: 41
    claim: "과거 PR 에 qg 를 다시 돌려 잰 자료와 입력(replay-inputs)이 있다. 기준은 놓침이고 헛지적은 개수만 셌다. 기본 리뷰가 낸 139건은 진짜 결함인지 판정하지 않았다(123행). 새 막는 기준의 오탐을 재려면 판정을 더해야 한다. 앞 130행만 읽었다."
    touches: []
    decides: [OQ4]
  - id: RC19
    path: "docs/superpowers/specs/2026-12-19-principles-flow-design.md"
    anchor: "플러그인이 까는 HANDBOOK 틀에 devbrew 원칙을 넣지 않는다(C12)"
    line: 34
    claim: "메모가 맞다. 이 파일은 작업 트리에 없고 브랜치 feature/principles-flow(.claude/worktrees/principles-flow)에 있다. E6 이 아래 agent 에게 싣게 하는 것은 HANDBOOK · 팀 규칙 줄이고 team 형식만 다룬다(32 · 84–89행). 플러그인이 소비자에게 주는 원칙은 E6 의 길로는 내려가지 않는다."
    touches: []
    decides: [OQ1, OQ3]
  - id: RC20
    path: "docs/testing.md"
    anchor: "글자를 그대로 대조하는 확인은 행동을 정하는 문장에 둔다"
    line: 59
    claim: "새 원칙 문장이 행동을 정하면 글자 확인은 뜻을 싣는 가장 짧은 낱말만 문다(63행). 모델이 실제로 따르는지는 조건이 맞을 때 평가 케이스로 본다(84–89행). 효과 확인의 틀이 이미 있다."
    touches: []
    decides: [OQ2]
evidence:
  - url: "https://team-atlanta.github.io/blog/post-patch-2026-ensemble/"
    supports: current
    claim: "코딩 agent 가 낸 패치 630개를 손으로 본 글(2026-03-11). 자동 검사는 통과했지만 틀린 패치 145개 가운데 「원인 대신 증상을 고침」 이 38건으로 둘째로 많았다(한 패치가 여러 종류에 들 수 있다). 보안 취약점 패치에 한한다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://arxiv.org/html/2605.04251v1"
    supports: current
    claim: "코드를 잘 아는 개발자도 증상을 겨눈 수정을 자주 낸다고 적고, 같은 검사를 통과한 두 패치가 원인을 고쳤는지에서 크게 다를 수 있다고 한다. 테스트 통과만으로 증상 수정을 가를 수 없다는 근거다. 글의 앞부분(전체의 약 3분의 2)만 읽었다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://google.github.io/eng-practices/review/reviewer/standard.html"
    supports: alternative
    claim: "변경이 완벽하지 않아도 전체 코드 상태를 분명히 낫게 하면 승인 쪽으로 기운다. 증상만 막은 수정을 막는 쪽의 반대 근거로 쓸 수 있다. 이 글은 임시 처방을 다루지 않는다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
  - url: "https://google.github.io/eng-practices/review/emergencies.html"
    supports: both
    claim: "긴급 변경은 작은 변경으로 한정하고, 급한 일이 풀린 뒤 다시 더 꼼꼼히 리뷰하라고 한다. 임시 처방을 통과시키되 뒤에 다시 볼 자리를 남기는 선례다."
    touches: []
    decides: [OQ4]
    source_kind: primary
    checked_at: "2026-12-23"
    certainty: confirmed
```

**메모 대조**
- 맞음: 있는 것 먼저의 자리, 막는 지적 셋, overdesign, E6 의 HANDBOOK 결정.
- 덧붙일 것: 「근본 해결 우선」 을 원칙으로 적은 문장은 나도 못 찾았다(plugins 를 테스트 빼고 낱말 검색). 다만 메모가 짚은 `problem_definition` 말고도 가까운 자리가 둘 더 있다. RC3 은 반대 방향이고 RC14 는 가리키는 선례다.
- 여전히 확인 못 함: 두 원칙이 지켜지지 않은 실제 사례. 이번에 따로 찾지 않았다.

**레포 밖에서 읽은 것** (경로가 레포 밖이라 `repo_claims` 로 내지 않았다)
- `/Users/jeonghokim/.claude/plugins/cache/claude-plugins-official/superpowers/7.0.2/skills/systematic-debugging/SKILL.md`
  - 쓰는 때는 버그 · 테스트 실패 · 예상 밖 동작이다. 새 기능이나 설계의 「근본적인 해결방안」 은 덮지 않는다. 이 skill 을 가리키기만 하면 원칙 하나의 절반만 덮는다(추론, OQ2).
  - 고칠 때 "No 'while I'm here' improvements" · "No bundled refactoring" 을 요구한다. 세 번 넘게 실패하면 구조를 의심하고 사람과 의논하라고 한다. Q3 의 「범위를 넘으면 묻는다」 와 맞물릴 자리다. 임시 처방을 밝히는 법은 없다.
- `/Users/jeonghokim/.claude/plugins/cache/claude-plugins-official/pr-review-toolkit/1.0.1/agents/code-reviewer.md`
  - 늘 도는 정확성 리뷰어다. "pre-existing issue" 를 확신도 0–25 로 두고 80 이상만 보고한다. 남은 원인을 탐지 단계에서 스스로 거를 수 있다(추론, OQ4).

**한계**
- 테스트나 스크립트를 돌리지 않았다. 읽기만 했다.
- 증상 수정을 리뷰로 잡을 때의 오탐률을 다룬 연구는 검색 한 번에서 못 찾았다.

### 조사 2 — orchestrator · R1 · 묶음 2

- 확인 RC1 — 확인 — plugins/spec-distill/references/existing-first.md#설계문서의 `## 있는 것 검토` 절을 쓸 때 따른다 — 주장과 일치
- 확인 RC2 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#**있는 것 먼저.** — 주장과 일치
- 확인 RC3 — 확인 — plugins/spec-distill/skills/context-build/SKILL.md#(d) **ontological** — 주장과 일치
- 확인 RC4 — 확인 — plugins/quality-gates/references/review-criteria.md#막는 지적(CRITICAL · IMPORTANT)은 아래 셋 중 하나일 때만이다 — 주장과 일치
- 확인 RC5 — 확인 — plugins/quality-gates/references/recritic-code-profile.md#**B — 이 변경이 도입했는가.** — 주장과 일치
- 확인 RC6 — 확인 — plugins/quality-gates/references/recritic-code-profile.md#**E — 처방이 이 변경의 범위를 넘는가.** — 프로필 글은 주장과 일치. 테스트 줄 번호는 보지 않았다
- 확인 RC7 — 확인 — plugins/quality-gates/scripts/build_codex_prompt.py#PROMPT_TEMPLATE — 주장과 일치
- 확인 RC8 — 확인 — plugins/quality-gates/scripts/discover-spec.sh#emit "spec-trailer" — 주장과 일치
- 확인 RC9 — 확인 — plugins/quality-gates/scripts/discover-spec.sh#범위 모드 — PR 본문 안 읽음 — 주장과 일치
- 확인 RC10 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#that tells a reviewer what to report, skip, or downgrade — 주장과 일치
- 확인 RC11 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#reviewers cannot read the plugin cache path — 주장과 일치
- 확인 RC12 — 확인 — plugins/spec-distill/references/docreview-profiles/design-doc.md### 층 1 `overdesign` — 설계자 시선 — 주장과 일치
- 확인 RC13 — 확인 — plugins/spec-distill/references/conductor-dispatch.md#설계문서 ## 있는 것 검토 절이 고른 것을 실제로 썼는지 — 주장과 일치. 테스트가 글자를 무는지는 보지 않았다
- 확인 RC14 — 확인 — plugins/spec-distill/skills/epic-conductor/references/merge-prep.md#`superpowers:systematic-debugging` 으로 원인을 찾아 고치거나 이유를 적는다 — 주장과 일치
- 확인 RC15 — 확인 — plugins/spec-distill/references/trivia-escape.md#**그대로** — 다음 안내를 내고 진행하지 않는다 — 주장과 일치
- 확인 RC16 — 확인 — docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md#### E6 — 원칙이 내려가고 올라가는 길 — 주장과 일치. 지금 상태는 RC21
- 확인 RC17 — 확인 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md#### E3 — 도표와 같은 이해 — 예약 줄이 주장과 일치
- 확인 RC18 — 확인 — docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md#「더 낫다」 의 기준 — 주장과 일치
- 확인 RC19 — 확인 — docs/superpowers/specs/2026-12-19-principles-flow-design.md#플러그인이 까는 HANDBOOK 틀에 devbrew 원칙을 넣지 않는다(C12) — 브랜치 origin/feature/principles-flow 에서 읽었고 주장과 일치. 84–89행은 보지 않았다
- 확인 RC20 — 확인 — docs/testing.md#글자를 그대로 대조하는 확인은 행동을 정하는 문장에 둔다 — 주장과 일치
- 확인 RC21 — 확인 — plugins/spec-distill/scripts/control_plane.py#show --tasks — `control_plane.py show --tasks <conductor-context-economy 로드맵>` 을 돌린 값: E2 일부 머지 3/4 · E4 일부 머지 4/6 · E5 대기 · E6 계획(2026-12-23)
- 확인 RC22 — 확인 — plugins/spec-distill/references/epic-handoff.md#있는 것 검토 — 열린 PR 496(feature/leader-wording)이 conductor-dispatch.md · epic-handoff.md · spec-review SKILL.md 를 고친다(`gh pr list` 로 확인, 2026-12-23)

## R1

### 지금 이해
(경로 a) 「있는 것 먼저」 는 설계 단계에 있고(RC1 · RC2 · RC13), 「근본 해결 우선」 은 원칙으로 없다. 버그 쪽은 superpowers systematic-debugging 이 이미 같은 원칙이고 devbrew 가 두 자리에서 부른다(RC14). qg 는 기준 블록만 고치면 재비판 관문 B · E 에서 지적이 사라질 수 있다(RC4 · RC5 · RC6).
기록의 답 가운데 추천 근거가 모델 짐작인 추천 수락은 둘이다(Q2 · Q3). Q3 은 OQ7 로 다시 확인한다.
웹 주장 넷은 조사 agent 가 읽은 것이고 본체가 1차 자료로 다시 읽지 않았다 — 확인 못 함.
조사 호출 1/60 · 이 라운드 본체 직접 1
줄인 사실 18개

### 다음 결정
OQ2: 원칙 문장을 새로 쓸까, 있는 것을 가리킬까 · 추천: 있는 것을 가리키고 빈 곳만 쓴다
OQ4: qg 가 증상만 막은 수정을 막는 조건 · 추천: 남은 실패를 보일 때만 막는다
OQ7: 근본 해결이 요청 범위를 넘을 때 · 추천: 멈추고 묻는다

### 질문
1. 「근본 해결 우선」과 「검증된 것 조합」을 devbrew skill 에 어떻게 실을까요?
   - 「있는 것을 가리키고 빈 곳만 쓴다 (Recommended)」 — 두 글은 그대로 부르고, 빠진 부분만 짧게 새로 쓴다
   - 「devbrew 에 원칙 글을 따로 둔다」 — 두 원칙을 한 파일에 모두 적고 단계마다 그것을 읽게 한다
2. qg 가 「증상만 막은 수정」이라며 머지를 막으려면 무엇을 보여야 할까요?
   - 「남은 실패를 구체로 보일 때만 (Recommended)」 — 같은 원인으로 아직 실패하는 입력이나 경로를 대야 막는다
   - 「원인이 남았다고 판단하면 막는다」 — 실패 경로를 대지 못해도 막는다
3. 근본 해결이 요청 범위를 넘는다면 어떻게 할까요?
   - 「멈추고 묻는다 (Recommended)」 — 원인과 근본 해결안을 보이고 어디까지 할지 묻는다
   - 「묻지 않고 근본 해결까지 한다」 — 요청보다 훨씬 큰 변경이 나올 수 있다
   - 「임시로 고치고 남은 일을 적어 둔다」 — 임시라고 밝히고 근본 해결은 나중에 따로 한다

### 답
→ S2 · S3 · S4

### 조사 3 — orchestrator · R2 · 묶음 3

- 웹 — https://team-atlanta.github.io/blog/post-patch-2026-ensemble/ — 자동 검사를 통과했지만 틀린 패치 145개 가운데 "Patch the symptom instead of root cause" 가 38건으로 여섯 유형 중 둘째다(유형은 겹칠 수 있다). 합성 보안 취약점 63건에 한한다. 구성마다 한 번 돌렸다 (1차 · 확인 2026-12-23) [→ OQ4]
- 웹 — https://google.github.io/eng-practices/review/emergencies.html — 긴급 변경은 작게 하고 급한 일이 풀린 뒤 더 꼼꼼히 다시 리뷰하라고 한다. 임시 처방이나 뒤에 남은 일은 다루지 않는다 — 조사 1 이 이 글을 임시 처방의 선례로 든 것은 맞지 않다 (1차 · 확인 2026-12-23) [→ 없음]

## R2

### 지금 이해
(경로 a) 구현 커밋에 Spec: 트레일러가 있으면 qg 리뷰어는 설계문서와 diff 만 본다(RC8 · RC9). qg 기준 파일은 다른 로드맵의 예약에 없고, 설계 · 지휘 쪽 파일은 PR 496 · E4 · E5 · E6 과 겹친다(RC16 · RC17 · RC21 · RC22).
조사 호출 1/60 · 이 라운드 본체 직접 1

### 다음 결정
OQ5: 임시 처방이라는 것을 어디에 밝힐까 · 추천: 바뀐 코드 옆 주석
OQ6: 효과와 오탐을 무엇으로 확인할까 · 추천: 작은 예제 세 가지
OQ3: 겹치는 파일의 순서 · 추천: qg 먼저, 나머지는 뒤에

### 질문
1. 임시 처방이라는 것을 어디에 밝히게 할까요?
   - 「바뀐 코드 옆 주석 (Recommended)」 · 「설계문서」 · 「커밋 메시지」
2. 새 기준이 제대로 막고 헛지적은 내지 않는지 무엇으로 확인할까요?
   - 「작은 예제 세 가지 (Recommended)」 · 「예제에 과거 PR 다시 돌리기까지」
3. 어떤 순서로 할까요?
   - 「qg 먼저, 나머지는 뒤에 (Recommended)」 · 「기다렸다가 한 번에」 · 「지금 한 번에」

### 답
→ S5 · S6 · S7

## R3

### 지금 이해
임시 표시는 어디에도 남기지 않는다(S5). 그러면 임시라고 밝힌 수정은 막지 않는다는 예외(기록 라운드 2 의 Q5)가 설 자리가 없어진다.
조사 호출 1/60 · 이 라운드 본체 직접 0

### 다음 결정
OQ8: 임시 예외도 없앨까 · 추천: 예외 없이 막는다
OQ1: 어느 글에 실을지는 설계로 넘길까 · 추천: 조사를 마친다

### 질문
1. qg 가 증상만 막은 수정을 예외 없이 막게 할까요?
   - 「예외 없이 막는다 (Recommended)」 · 「사용자가 고른 경우만 통과」
2. 남은 결정은 설계로 넘기고 조사를 마칠까요? 마치면 맹점 조사와 조사 충분성 판정은 건너뛴다.
   - 「조사를 마친다 (Recommended)」 · 「맹점 조사까지 돌린다」

### 답
→ S8 · S9
- 대체됨 — 원래: 임시 처방이라고 밝힌 변경은 막지 않고 참고 의견으로 남긴다(기록 라운드 2 의 Q5) / 재결정: 예외 없이 막는다(S8) / 근거: S5

### 조사 4 — orchestrator · R3 · 묶음 4

- 웹 — https://github.com/obra/superpowers — MIT · 별 342,355 · 마지막 push 2026-12-18 · 최신 배포 v7.1.0(2026-12-12) · 공개된 보안 권고 0건 · 보관되지 않음. 이 기계의 설치본은 7.0.2 이고 systematic-debugging 의 핵심 원칙 줄을 설치본에서 읽었다 (1차 · 확인 2026-12-23) [→ OQ2]

## R4

brief 리뷰의 라운드 게이트에서 묻고 답한 것이다. 질문 전문은 리뷰 원장의 게이트 전문 파일에 있다.

### 답
→ S10 · S11 · S12 · S13
- 확인 RC3 — 반증 — plugins/spec-distill/skills/context-build/SKILL.md#(d) **ontological** — 같은 절에 먼저 찾으라는 줄이 있다
- 확인 RC23 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#묻지 않고 구현 길로 돌려보낸다 — 주장과 일치
- 확인 RC24 — 확인 — plugins/quality-gates/skills/quality-pipeline/SKILL.md#Report findings this change caused — 주장과 일치
- 확인 RC22 — 확인 — PR 496 은 qg-review.md 와 quality-pipeline SKILL 의 낱말 하나 · 판 번호도 고친다(`gh pr diff 496`)

## R5

brief 리뷰 마지막 라운드의 게이트에서 묻고 답한 것이다. 추가 리뷰 라운드는 「열지 않음」 을 골랐다.

### 답
→ S14 · S15
- 확인 RC25 — 확인 — plugins/spec-distill/skills/epic-conductor/references/qg-review.md#**고치지 않은 막는 지적.** — 주장과 일치
- 확인 RC26 — 확인 — plugins/spec-distill/scripts/qg_review_state.py#NEXT_ROWS — R7d 가 「돌려보낸다」 이고 USER_LEFT 값이 있다. 주장과 일치

## audit §2 대기 줄

- 모델 판단으로 건너뜀 — 맹점 조사: 글 몇 곳을 고치는 일이고 첫 조사가 실패할 자리를 이미 냈다(사용자 동의 S9)
- 모델 판단으로 건너뜀 — 포화 판정: 남은 결정은 어느 글에 실을지 하나이고 설계에서 파일을 읽으며 정한다(사용자 동의 S9)
- 모델 판단으로 건너뜀 — 재비판: 마지막 라운드의 지적 여덟을 레포 글과 직접 대조해 모두 맞았고 물리는 지적이 없다. 앞 라운드에는 재비판이 돌았다

## 위험 줄 대기

- 위험 — 실패 양식: qg 기준만 더하면 재비판이 「변경 전부터 있던 결함」 으로 기각하거나 과잉 처방으로 낮춰, 막기로 한 지적이 사라진다 — RC5 · RC6
- 위험 — 실패 양식: 탐지 쪽 글에는 증상만 막은 수정을 찾으라는 말이 없어 기준만 고치면 지적이 나오지 않을 수 있다 — RC7
- 위험 — 실패 양식: Claude 쪽 외부 리뷰어는 이 변경이 일으킨 문제를 보고하라는 지시를 받아, 남은 원인을 내지 않을 수 있다 — RC24
- 위험 — 실패 양식: 원인을 잘못 짚은 지적이 머지를 늦춘다. 작은 예제로는 실제 PR 에서의 헛지적 비율을 알 수 없다 — RC18
- 위험 — 실패 양식: 설계 리뷰의 overdesign 이 근본 해결안을 더 단순한 안으로 줄이라고 권할 수 있다 — RC12
- 위험 — 숨은 가정: systematic-debugging 은 버그만 다룬다. 가리키기만 하면 설계에서 근본 해결을 고르는 일이 빈다 — RC14
