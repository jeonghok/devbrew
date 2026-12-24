---
name: consumer-principles-brief
type: context-brief
created_at: 2026-12-23
session_id: feb7342c-80e6-4579-80ca-45fc230c8f5a
source: spec-distill context-build
next_phase: superpowers:brainstorming
contract: v2
audit_file: 2026-12-23-consumer-principles-brief-context.audit.md
user_sourced_items:
  - id: C1
    source: verbatim
    status: confirmed
    statement: "근본적인 해결방안을 우선하고, 검증된 것들을 조합해 쓴다"
    evidence: S1
  - id: C2
    source: verbatim
    status: confirmed
    statement: "적용 범위는 소비 레포에서 devbrew skill 을 쓰는 경우다"
    evidence: S1
  - id: D3
    source: chosen
    status: confirmed
    statement: "「검증된 것」의 뜻은 지금 existing-first.md 의 뜻을 그대로 쓴다"
    evidence: S1
  - id: D4
    source: chosen
    status: confirmed
    statement: "근본 해결이 요청 범위 안이면 묻지 않고 근본 해결로 간다"
    evidence: S1
  - id: D5
    source: chosen
    status: confirmed
    statement: "근본 해결이 요청 범위를 넘으면 멈추고, 원인과 근본 해결안을 보이고 어디까지 할지 묻는다"
    evidence: S4
  - id: D6
    source: chosen
    status: confirmed
    statement: "이미 있는 글(systematic-debugging · existing-first.md)은 가리키고, 빠진 부분만 짧게 새로 쓴다"
    evidence: S2
  - id: D7
    source: chosen
    status: confirmed
    statement: "qg 는 같은 원인으로 아직 실패하는 입력이나 경로를 구체로 댈 때만 증상만 막은 수정을 막는다"
    evidence: S3
  - id: D8
    source: chosen
    status: confirmed
    statement: "D7 의 조건에 맞으면 임시 처방이거나 사용자가 범위를 줄인 수정이라도 예외 없이 막고, 급해서 그대로 내보낼지는 qg 결과를 본 사용자가 정한다"
    evidence: S8
  - id: D9
    source: chosen
    status: confirmed
    statement: "임시 처방이라는 표시를 시키지 않는다. 스스로 적은 표시는 막지 않지만 qg 판정에 영향이 없다"
    evidence: S11
  - id: D10
    source: chosen
    status: confirmed
    statement: "있는 것을 두고 다시 만든 변경은 qg 가 참고 의견으로만 알리고, 설계에서 쓰기로 승인한 것을 안 쓰고 다시 만들었으면 막는다"
    evidence: S1
  - id: D11
    source: chosen
    status: confirmed
    statement: "효과는 작은 예제 세 가지로 qg 의 판정이 갈리는지 보고 확인한다"
    evidence: S6
  - id: D12
    source: chosen
    status: confirmed
    statement: "설계는 하나로 쓰고 PR 은 둘로 나눈다 — qg 를 먼저 고치고, 다른 작업과 겹치는 파일은 앞선 작업이 머지된 뒤 고친다"
    evidence: S7
  - id: D13
    source: chosen
    status: confirmed
    statement: "사용자가 긴급 배포를 요청한 경우에만, qg 의 차단 판정을 유지한 채 자동 수정에 들어가기 전에 그대로 내보낼지 묻는다. 그 밖에는 지금처럼 바로 수정한다"
    evidence: S10
  - id: D14
    source: chosen
    status: confirmed
    statement: "사용자가 범위를 줄인 수정이 막히면 자동 수정은 그 범위 안에서만 한다. 근본 해결이 그 범위를 넘으면 차단 판정을 유지하고, 고치지 못한 이유와 함께 이미 있는 사용자 결정 절차로 돌려보낸다"
    evidence: S14
  - id: D15
    source: chosen
    status: confirmed
    statement: "긴급 배포로 그대로 내보내기로 하면 이미 있는 지휘 스크립트가 그 답과 남긴 지적을 적고, 그 지적 때문에 머지 준비가 막히지 않게 한다"
    evidence: S15
---

# 소비 레포에서 따르는 두 원칙 — Context Brief

> 이 brief 는 단독 완결 산출물이다. superpowers 가 있으면 §7 대로 brainstorming 으로 넘어가고, 없으면 이 brief 가 다음 단계의 입력이다. 과정 기록은 `audit_file` 에 있다.

## 0. 한눈에

- **무엇** — 소비 레포에서 devbrew skill 을 쓰는 동안 Claude 가 두 원칙을 따르게 한다. 근본적인 해결을 우선하고, 검증된 것을 조합해 쓴다.
- **왜** — 증상만 막고 넘어가는 수정과, 있는 도구를 두고 직접 만드는 일을 줄인다.
- **지금** — 「있는 것 먼저」 는 설계 단계에 있다. 「근본 해결 우선」 은 플러그인 글에 원칙으로 없고, qg 에도 증상만 막은 수정을 막는 기준이 없다.
- **정한 것** — 있는 글을 가리키고 빈 곳만 쓴다. 근본 해결이 요청 범위를 넘으면 묻는다. 증상만 막은 수정은 같은 원인으로 남은 실패를 구체로 댈 때만 qg 가 막고, 그때는 임시 처방도 예외가 아니다. 사용자가 긴급 배포를 요청했으면 자동 수정 전에 그대로 내보낼지 묻는다. 설계에서 쓰기로 승인한 것을 두고 다시 만든 변경도 막는다. qg 를 먼저 고친다.
- **열린 것** — 단계마다 어느 글에 실을지. 맹점 조사와 조사 충분성 판정은 건너뛰었다.
- **다음** — superpowers:brainstorming 으로 설계한다.

**결정 목록**

- OQ1 [열림] — 단계마다 두 원칙을 어느 글에 실을까 → 근거 RC1 · RC2 · RC12 · RC13 · RC14 · RC19
- OQ2 [해결 ⟨S2⟩] — 원칙 문장을 새로 쓸까, 있는 것을 가리킬까 → 근거 RC1 · RC14
- OQ3 [해결 ⟨S7⟩] — 다른 작업과 겹치는 파일의 순서를 어떻게 할까 → 근거 RC16 · RC17 · RC21 · RC22
- OQ4 [해결 ⟨S3⟩] — qg 가 증상만 막은 수정을 막게 할 때 재비판 규칙과 어떻게 맞출까 → 근거 RC4 · RC5 · RC6 · RC7 · RC11 · RC24
- OQ5 [해결 ⟨S11⟩] — 임시 처방이라는 것을 어디에 밝힐까 → 근거 RC8 · RC9 · RC10
- OQ6 [해결 ⟨S6⟩] — 효과와 헛지적을 무엇으로 확인할까 → 근거 RC18 · RC20
- OQ7 [해결 ⟨S4⟩] — 근본 해결이 요청 범위를 넘을 때 어떻게 할까
- OQ8 [해결 ⟨S8⟩] — 임시라고 밝힌 수정은 막지 않는다는 예외도 없앨까 → 근거 RC10
- OQ9 [열림] — 맹점 조사와 조사 충분성 판정을 건너뛰어 드러나지 않은 가정이 남았을 수 있다 — 설계에서 다시 볼까
- OQ10 [해결 ⟨S10⟩] — 급한 변경을 그대로 내보낼지 언제 물을까 → 근거 RC23
- OQ11 [해결 ⟨S14⟩] — 사용자가 범위를 줄인 수정이 막히면 자동 수정은 어디까지 할까 → 근거 RC25
- OQ12 [해결 ⟨S15⟩] — 그대로 내보내기로 한 답을 머지 관문이 어떻게 받을까 → 근거 RC26

## 1. Goal · Non-goal

- Goal: 소비 레포에서 devbrew skill 을 쓰는 동안 근본적인 해결을 우선하고 검증된 것을 조합해 쓴다 ⟨S1⟩
- Goal: 증상만 막은 수정이 남은 실패와 함께 드러나면 qg 가 머지 전에 막는다 ⟨S3⟩
- Goal: 근본 해결이 요청보다 커지면 사용자가 범위를 정한다 ⟨S4⟩
- Non-goal: 소비 레포의 지시 파일(CLAUDE.md · AGENTS.md · HANDBOOK)에 두 원칙을 심는 것 ⟨모델 추론⟩
- Non-goal: skill 없이 시키는 일까지 원칙을 넓히는 것 ⟨S1⟩
- Non-goal: 두 원칙을 지키는지 재는 새 스크립트나 훅을 세우는 것 ⟨모델 추론⟩

## 2. 제약

- 🗣 confirmed **C1** — 근본적인 해결방안을 우선하고, 검증된 것들을 조합해 쓴다 ⟨S1⟩
- 🗣 confirmed **C2** — 적용 범위는 소비 레포에서 devbrew skill 을 쓰는 경우다 ⟨S1⟩
- ☑ confirmed **D3** — 「검증된 것」의 뜻은 지금 existing-first.md 의 뜻을 그대로 쓴다 ⟨S1⟩
- ☑ confirmed **D4** — 근본 해결이 요청 범위 안이면 묻지 않고 근본 해결로 간다 ⟨S1⟩
- ☑ confirmed **D5** — 근본 해결이 요청 범위를 넘으면 멈추고, 원인과 근본 해결안을 보이고 어디까지 할지 묻는다 ⟨S4⟩
- ☑ confirmed **D6** — 이미 있는 글(systematic-debugging · existing-first.md)은 가리키고, 빠진 부분만 짧게 새로 쓴다 ⟨S2⟩
- ☑ confirmed **D7** — qg 는 같은 원인으로 아직 실패하는 입력이나 경로를 구체로 댈 때만 증상만 막은 수정을 막는다 ⟨S3⟩
- ☑ confirmed **D8** — D7 의 조건에 맞으면 임시 처방이거나 사용자가 범위를 줄인 수정이라도 예외 없이 막고, 급해서 그대로 내보낼지는 qg 결과를 본 사용자가 정한다 ⟨S8⟩
- ☑ confirmed **D9** — 임시 처방이라는 표시를 시키지 않는다. 스스로 적은 표시는 막지 않지만 qg 판정에 영향이 없다 ⟨S11⟩
- ☑ confirmed **D10** — 있는 것을 두고 다시 만든 변경은 qg 가 참고 의견으로만 알리고, 설계에서 쓰기로 승인한 것을 안 쓰고 다시 만들었으면 막는다 ⟨S1⟩
- ☑ confirmed **D11** — 효과는 작은 예제 세 가지로 qg 의 판정이 갈리는지 보고 확인한다 ⟨S6⟩
- ☑ confirmed **D12** — 설계는 하나로 쓰고 PR 은 둘로 나눈다 — qg 를 먼저 고치고, 다른 작업과 겹치는 파일은 앞선 작업이 머지된 뒤 고친다 ⟨S7⟩
- ☑ confirmed **D13** — 사용자가 긴급 배포를 요청한 경우에만, qg 의 차단 판정을 유지한 채 자동 수정에 들어가기 전에 그대로 내보낼지 묻는다. 그 밖에는 지금처럼 바로 수정한다 ⟨S10⟩
- ☑ confirmed **D14** — 사용자가 범위를 줄인 수정이 막히면 자동 수정은 그 범위 안에서만 한다. 근본 해결이 그 범위를 넘으면 차단 판정을 유지하고, 고치지 못한 이유와 함께 이미 있는 사용자 결정 절차로 돌려보낸다 ⟨S14⟩
- ☑ confirmed **D15** — 긴급 배포로 그대로 내보내기로 하면 이미 있는 지휘 스크립트가 그 답과 남긴 지적을 적고, 그 지적 때문에 머지 준비가 막히지 않게 한다 ⟨S15⟩

✎ D11 의 예제 세 가지는 증상만 막은 수정 · 원인을 고친 수정 · 임시라고 밝힌 수정이다. 셋째는 첫째와 같은 실패 경로가 남은 수정에 임시라는 표시만 더한 것으로 만든다. 고른 때에는 셋째가 통과하는 것이 기대였지만, 뒤에 정한 D8 에 따라 첫째와 셋째는 같은 근거로 막히고, 둘째는 이 기준으로 막히지 않는 것이 기대 결과다.

✎ D8 의 「사용자가 범위를 줄인 수정」 은 S8 을 고를 때 선택지 설명에 있던 말이다 — 「작게 고치기로 이미 정한 경우에도 qg 가 한 번 더 막습니다」. S8 의 기록이 그 문장을 빠뜨려 여기에 적는다. 함께 보인 다른 선택지는 「사용자가 고른 경우만 통과」 였다.

## 3. Open Questions

- OQ1: 단계마다 두 원칙을 어느 글에 실을까. 후보는 context-build · 설계 넘김 글(brief-handoff · epic-handoff) · 설계 리뷰 프로필 · 구현 지시(conductor-dispatch) · qg 기준이다. 빠진 내용은 셋이다 — 설계에서 근본 해결을 고르는 기준, 범위를 넘을 때의 행동, 있는 것을 두고 다시 만든 변경을 qg 가 참고 의견으로 알리게 하는 글 → 근거 RC1 · RC2 · RC12 · RC13 · RC14 · RC19
- OQ2 [해결 ⟨S2⟩]: 원칙 문장을 새로 쓸까, 있는 것을 가리킬까 — 해결: 있는 글을 가리키고 빈 곳만 쓴다 → 근거 RC1 · RC14
- OQ3 [해결 ⟨S7⟩]: 다른 작업과 겹치는 파일의 순서를 어떻게 할까 — 해결: qg 먼저, 겹치는 파일은 뒤에 → 근거 RC16 · RC17 · RC21 · RC22
- OQ4 [해결 ⟨S3⟩]: qg 가 증상만 막은 수정을 막게 할 때 재비판 규칙과 어떻게 맞출까 — 해결: 남은 실패를 구체로 댈 때만 막는다. 기준 글 · 재비판 관문(B · E) · codex 지시 · 외부 리뷰어 지시 넷을 어떻게 고칠지는 설계 몫이다 ⟨S12⟩ → 근거 RC4 · RC5 · RC6 · RC7 · RC11 · RC24
- OQ5 [해결 ⟨S11⟩]: 임시 처방이라는 것을 어디에 밝힐까 — 해결: 밝히라고 시키지 않는다. 스스로 적어도 qg 판정에는 영향이 없다 → 근거 RC8 · RC9 · RC10
- OQ6 [해결 ⟨S6⟩]: 효과와 헛지적을 무엇으로 확인할까 — 해결: 작은 예제 세 가지. 임시라고 밝힌 예제는 첫째와 같은 실패 경로를 남기고 표시만 더한 것이라, 첫째와 같은 근거로 막히는 것이 기대 결과다 → 근거 RC18 · RC20
- OQ7 [해결 ⟨S4⟩]: 근본 해결이 요청 범위를 넘을 때 어떻게 할까 — 해결: 멈추고 묻는다
- OQ8 [해결 ⟨S8⟩]: 임시라고 밝힌 수정은 막지 않는다는 예외도 없앨까 — 해결: 없앤다 — 예외 없이 막는다 → 근거 RC10
- OQ9: 맹점 조사와 조사 충분성 판정을 건너뛰어 드러나지 않은 가정이 남았을 수 있다 — 설계에서 다시 볼까. 모델 판단으로 건너뛰었고 사용자가 동의했다 ⟨S9⟩. 이유: 글 몇 곳을 고치는 일이고 첫 조사가 실패할 자리를 이미 냈다
- OQ10 [해결 ⟨S10⟩]: 급한 변경을 그대로 내보낼지 언제 물을까 — 해결: 사용자가 긴급 배포를 요청한 경우에만, qg 가 막은 뒤 자동 수정 전에 묻는다 → 근거 RC23
- OQ11 [해결 ⟨S14⟩]: 사용자가 범위를 줄인 수정이 막히면 자동 수정은 어디까지 할까 — 해결: 정한 범위 안에서만. 넘으면 이유와 함께 이미 있는 사용자 결정 절차로 → 근거 RC25
- OQ12 [해결 ⟨S15⟩]: 그대로 내보내기로 한 답을 머지 관문이 어떻게 받을까 — 해결: 이미 있는 지휘 스크립트를 고쳐 첫 차단 직후에도 받게 한다 → 근거 RC26

## 4. External Landscape

- 버그의 원인을 먼저 찾고 증상만 고치는 것을 실패로 보는 skill 이 이미 있다 — superpowers 의 systematic-debugging. 버그 · 테스트 실패가 대상이고, 설계에서 근본 해결을 고르는 일은 다루지 않는다 «superpowers» — [취함] — 버그 쪽은 새로 쓰지 않고 이것을 가리킨다 (1차 · 확인 2026-12-23) [→ OQ2]
  공식인가: 제3자 플러그인. 이 기계에는 Anthropic 공식 마켓플레이스 경로로 설치돼 있다 «superpowers»
  널리 쓰임: GitHub 별 342,355 «superpowers»
  유지: 마지막 push 2026-12-18, 최신 배포 v7.1.0(2026-12-12) «superpowers»
  안정 단계: 7.x 정식 배포. 읽은 판은 설치본 7.0.2 «superpowers»
  실행하고 닿는 것: 지시문이 중심이고 보조 스크립트가 하나 있다. 공개된 보안 권고 0건 «superpowers»
  라이선스와 의무: MIT. 가리키기만 하므로 옮겨 싣는 글이 없다 «superpowers»
- 자동 검사를 통과했지만 틀린 패치 145개 가운데 원인 대신 증상을 고친 것이 38건으로 둘째로 많았다. 합성 보안 취약점 63건에 한하고 구성마다 한 번 돌렸다 «team-atlanta» — [취함] — 테스트 통과만으로는 증상 수정을 가리지 못하므로 리뷰가 봐야 한다는 근거 (1차 · 확인 2026-12-23) [→ OQ4]
- 긴급 변경은 작게 하고, 급한 일이 풀린 뒤 더 꼼꼼히 다시 리뷰하라는 구글 글 «google-emergencies» — [중립] — 임시 처방을 다루지 않아 예외를 둘 근거로 쓰지 않는다 (1차 · 확인 2026-12-23) [→ 없음]
- 변경이 완벽하지 않아도 코드 상태를 분명히 낫게 하면 승인 쪽으로 기울라는 구글 글 «google-standard» — [중립] — 막는 쪽의 반대 근거다. 조사 agent 가 읽었고 본체는 원문을 다시 확인하지 못했다 (1차 · 확인 못 함) [→ OQ4]
- 「있는 것 먼저」 의 정본은 existing-first.md 이고, 적용 자리는 설계문서의 한 절이다 «레포» — [취함] — 뜻은 그대로 쓰고 닿는 단계만 본다 (RC1 · plugins/spec-distill/references/existing-first.md) [RC1 → OQ1 · OQ2]
- 컨텍스트 쌓기에 「있는 것 먼저」 문단이 있고 정본을 읽게 한다 «레포» — [취함] — 이 단계에는 새로 쓸 것이 없다 (RC2 · plugins/spec-distill/skills/context-build/SKILL.md) [RC2 → OQ1]
- 구현 담당자의 마지막 전체 리뷰가 설계에서 고른 것을 실제로 썼는지 본다. 근본 원인을 말하는 줄은 없다 «레포» — [취함] — 근본 해결 쪽을 더할 후보 자리 (RC13 · plugins/spec-distill/references/conductor-dispatch.md) [RC13 → OQ1]
- 컨텍스트 쌓기에 근본 원인 류를 사용자에게 묻는 줄이 있지만, 코드로 찾을 수 있는 것은 묻기 전에 먼저 찾으라는 줄이 같은 절에 있다 «레포» — [중립] — 고칠 후보가 아니다 (RC3 · plugins/spec-distill/skills/context-build/SKILL.md) [RC3 → 없음]
- systematic-debugging 을 가리키는 선례가 머지 준비 글에 있다. qg 지적을 되돌려 고치는 길에는 없다 «레포» — [취함] — 가리키는 방식을 그대로 쓸 수 있다 (RC14 · plugins/spec-distill/skills/epic-conductor/references/merge-prep.md) [RC14 → OQ1 · OQ2]
- qg 의 막는 지적은 셋으로 한정되고, 증상만 막은 수정은 이름으로 없다 «레포» — [취함] — 기준을 더할 자리 (RC4 · plugins/quality-gates/references/review-criteria.md) [RC4 → OQ4]
- qg 리뷰어는 기준 글을 경로가 아니라 내용으로 받는다. 플러그인 파일 경로를 가리키면 읽지 못한다 «레포» — [취함] — qg 쪽 기준은 가리키기만 해서는 닿지 않는다 (RC11 · plugins/quality-gates/skills/quality-pipeline/SKILL.md) [RC11 → OQ4]
- 외부 리뷰어 공통 지시는 이 변경이 일으킨 문제를 보고하라고 한다 «레포» — [취함] — 예전부터 있던 원인이 남은 것도 보고하게 고칠 자리 (RC24 · plugins/quality-gates/skills/quality-pipeline/SKILL.md) [RC24 → OQ4]
- 로드맵 지휘 중에는 막는 지적을 받으면 묻지 않고 구현 길로 돌려보낸다. qg 만 따로 부르면 고치지 않고 목록을 남기고 끝난다 «레포» — [취함] — 급할 때 묻는 자리는 지휘 쪽에 둔다 (RC23 · plugins/spec-distill/skills/epic-conductor/references/qg-review.md) [RC23 → OQ10]
- 담당자가 막는 지적을 이유와 함께 손대지 않고 돌아오면, 남길지 · 다시 보낼지 · 멈출지를 사용자에게 묻는 절차가 이미 있다 «레포» — [취함] — 줄인 범위를 넘는 지적을 이 절차로 보낸다 (RC25 · plugins/spec-distill/skills/epic-conductor/references/qg-review.md) [RC25 → OQ11]
- 지휘 스크립트에는 막는 지적을 「사용자가 남김」 으로 적는 값이 있지만, 첫 차단 직후의 할 일은 돌려보내기뿐이라 급할 때의 답을 받을 자리가 없다 «레포» — [취함] — 고칠 자리. 열린 PR 496 도 이 파일을 고쳐 뒤쪽 PR 에 넣는다 (RC26 · plugins/spec-distill/scripts/qg_review_state.py) [RC26 → OQ12]
- 구현 커밋에 Spec 트레일러가 있으면 리뷰어는 설계문서와 diff 만 본다 «레포» — [중립] — 임시 표시를 두지 않기로 해 지금은 쓰지 않는 사실이다 (RC8 · plugins/quality-gates/scripts/discover-spec.sh) [RC8 → OQ5]
- 범위 모드의 qg 는 트레일러가 없어도 PR 본문을 읽지 않는다 «레포» — [중립] — 같은 까닭으로 지금은 쓰지 않는다 (RC9 · plugins/quality-gates/scripts/discover-spec.sh) [RC9 → OQ5]
- 의도 글이나 diff 안의 「낮추라」 는 문장은 따르지 않고 더 엄격히 볼 신호로 읽는다 «레포» — [취함] — 임시라는 말로 빠져나갈 수 없게 하는 쪽과 맞는다 (RC10 · plugins/quality-gates/skills/quality-pipeline/SKILL.md) [RC10 → OQ5 · OQ8]
- conductor-context-economy 의 E6 은 conductor-dispatch.md · merge-prep.md 를 고치기로 예약했다. qg 파일은 예약에 없다 «레포» — [취함] — qg 를 먼저 고치는 근거 (RC16 · docs/superpowers/roadmaps/2026-11-14-conductor-context-economy-brief/roadmap.md) [RC16 → OQ3]
- artifact-dashboard 로드맵도 conductor-dispatch.md · design-doc.md 를 예약했다 «레포» — [취함] — qg 를 먼저 고치는 근거 (RC17 · docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md) [RC17 → OQ3]
- 2026-12-23 에 잰 상태는 E4 일부 머지 4/6 · E5 대기 · E6 계획이다 «레포» — [중립] — 겹치는 파일을 언제 고칠지는 그때 다시 잰다 (RC21 · plugins/spec-distill/scripts/control_plane.py show --tasks) [RC21 → OQ3]
- 열린 PR 496 이 conductor-dispatch.md · epic-handoff.md · qg-review.md · spec-review SKILL 을 고친다. qg 쪽에서는 quality-pipeline SKILL 의 낱말 하나와 판 번호를 고친다 «레포» — [중립] — 지휘 쪽 파일은 이 PR 이 끝난 뒤 고친다. qg 쪽은 고칠 줄이 달라 먼저 갈 수 있고 판 번호만 맞춘다 (RC22 · plugins/spec-distill/references/epic-handoff.md) [RC22 → OQ3]
- E6 의 설계는 플러그인이 까는 HANDBOOK 틀에 devbrew 의 원칙을 넣지 않는다고 정했다 «레포» — [취함] — 이 일은 레포의 원칙 파일이 아니라 플러그인 글만 고친다 (RC19 · docs/superpowers/specs/2026-12-19-principles-flow-design.md) [RC19 → OQ1]
- 행동을 정하는 문장은 짧은 낱말로 글자를 확인하고, 모델이 실제로 따르는지는 평가 케이스로 본다는 기준이 있다 «레포» — [취함] — 예제 세 가지를 만들 때 따른다 (RC20 · docs/testing.md) [RC20 → OQ6]

## 5. 기각 · Blind Spots

- 기각 — 임시 처방이라고 밝힌 변경은 막지 않고 참고 의견으로 남긴다(기록 라운드 2 의 Q5), 임시 처방을 하면 임시라고 밝힌다(기록 라운드 1 의 Q3) → 재결정: 표시를 시키지 않고, 적혀 있어도 예외 없이 막는다 ⟨S8⟩ ⟨S11⟩. 이유: 표시가 변명 자리가 된다 ⟨S5⟩
- 기각 — 두 원칙을 한 파일에 따로 모아 단계마다 읽게 한다 → 이미 있는 글과 내용이 겹친다 ⟨S2⟩
- 기각 — 원인이 남았다고 판단하면 실패 경로 없이도 막는다 → 원인을 잘못 짚은 지적이 머지를 늦춘다 ⟨S3⟩
- 기각 — 소비 레포에서 skill 없이 하는 일까지 넓힌다 → 사용자가 skill 을 쓰는 경우로 좁혔다 ⟨S1⟩
- 검토 — steelman 0건: 검토한 방향 3개(있는 글 가리키기 · 실패를 댈 때만 막기 · 예외 없이 막기) · 전제 P1 증상만 막은 수정은 테스트만으로 가려지지 않는다, P2 표시는 변명 자리가 된다 · trigger 후보 「전체를 낫게 하면 승인」 이라는 구글 글과 막는 규칙의 어긋남 → 기각 이유 남은 실패를 구체로 댈 때만 막으므로 정면으로 부딪치지 않고, 급할 때의 결정은 사용자에게 남아 있다
- 위험 K1 — 숨은 가정: systematic-debugging 은 버그만 다룬다. 가리키기만 하면 설계에서 근본 해결을 고르는 일이 빈다 — RC14 (plugins/spec-distill/skills/epic-conductor/references/merge-prep.md) [RC14 → OQ1]
- 위험 K2 — 실패 양식: qg 기준만 더하면 재비판이 「변경 전부터 있던 결함」 으로 기각해, 막기로 한 지적이 사라진다 — RC5 (plugins/quality-gates/references/recritic-code-profile.md 의 관문 B) [RC5 → OQ4]
- 위험 K3 — 실패 양식: 재비판이 「이 변경이 하지 않은 일을 하라는 처방」 으로 보고 지적을 참고 의견으로 낮춘다. 구체적인 실패 경로를 보이면 낮추지 않는다는 문장이 이미 있어, 남은 실패를 대게 하면 맞출 수 있다 — RC6 (plugins/quality-gates/references/recritic-code-profile.md 의 관문 E) [RC6 → OQ4]
- 위험 K4 — 실패 양식: codex 의 탐지 지시에는 증상만 막은 수정을 찾으라는 말이 없어, 기준만 고치면 그쪽 지적이 나오지 않을 수 있다 — RC7 (plugins/quality-gates/scripts/build_codex_prompt.py) [RC7 → OQ4]
- 위험 K8 — 실패 양식: Claude 쪽 외부 리뷰어는 이 변경이 일으킨 문제를 보고하라는 지시를 받아, 예전부터 있던 원인이 남은 것을 처음부터 내지 않을 수 있다. 고칠 자리는 기준 글 · 재비판 관문 · codex 지시 · 외부 리뷰어 지시 넷이다 — RC24 (plugins/quality-gates/skills/quality-pipeline/SKILL.md) [RC24 → OQ4]
- 위험 K5 — 실패 양식: 원인을 잘못 짚은 지적이 머지를 늦춘다. 작은 예제로는 실제 PR 에서의 헛지적 비율을 알 수 없다. 과거 PR 자료도 헛지적은 개수만 셌다 — RC18 (docs/superpowers/roadmaps/2026-12-07-qg-rethink-brief/replay-results.md) [RC18 → OQ6]
- 위험 K6 — 실패 양식: 설계 리뷰의 overdesign 이 근본 해결안을 더 단순한 안으로 줄이라고 권할 수 있다 — RC12 (plugins/spec-distill/references/docreview-profiles/design-doc.md) [RC12 → OQ1]
- 위험 K7 — 실패 양식: 사소한 일로 보아 skill 이 안내만 내고 끝나면, 그 뒤의 수정에는 원칙이 닿지 않는다. 범위를 skill 을 쓰는 경우로 좁힌 결과다 — RC15 (plugins/spec-distill/references/trivia-escape.md) [RC15 → 없음]

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

> **첫 칸 읽는 법** — 첫 칸은 의도 맞추기 기록 전문이다. 그 안의 「원문」 절과 라운드마다의 「받은 답」 블록만 사용자의 말이고, 그 밖의 줄(질문 · 추천 · 넘김 · 메모)은 모델의 글이다. 추천 수락은 사용자가 고른 모델 문장이다.
- **S1** 🗣 최초 요청:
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
- **S2** ☑ R1 선택 (원칙 문장을 싣는 법):
  > "있는 것을 가리키고 빈 곳만 쓴다 (Recommended) — 두 글은 그대로 부르고, 빠진 부분만 짧게 새로 쓴다"
- **S3** ☑ R1 선택 (qg 가 막는 조건):
  > "남은 실패를 구체로 보일 때만 (Recommended) — 같은 원인으로 아직 실패하는 입력이나 경로를 대야 막는다"
- **S4** ☑ R1 선택 (범위를 넘을 때):
  > "멈추고 묻는다 (Recommended) — 원인과 근본 해결안을 보이고 어디까지 할지 묻는다"
- **S5** 🗣 R2 답 (임시 표시 자리):
  > "남기지 말까 변명만 할거 같은데"
- **S6** ☑ R2 선택 (효과 확인):
  > "작은 예제 세 가지 (Recommended) — 증상만 막은 수정 · 원인을 고친 수정 · 임시라고 밝힌 수정을 만들어 qg 가 다르게 판정하는지 본다"
- **S7** ☑ R2 선택 (진행 순서):
  > "qg 먼저, 나머지는 뒤에 (Recommended) — 설계는 하나로 쓰고 PR 을 둘로 나눈다. qg 는 바로 고치고 겹치는 파일은 앞선 작업이 머지된 뒤 고친다"
- **S8** ☑ R3 선택 (임시 예외):
  > "예외 없이 막는다 (Recommended) — Claude 가 스스로 빠져나갈 문구가 없다. 급해서 그대로 내보낼지는 qg 결과를 본 사용자가 정한다"
- **S9** ☑ R3 선택 (조사 마치기):
  > "조사를 마친다 (Recommended) — 어느 글에 실을지는 설계로 넘기고, 맹점 조사와 조사 충분성 판정은 건너뛴다"
- **S10** ☑ 리뷰 게이트 선택 (급할 때 묻는 시점):
  > "고친다 — 급하다고 했을 때만 묻기 (Recommended) — qg 의 차단 판정은 유지하고, 긴급 배포를 요청한 경우에만 자동 수정 전에 그대로 내보낼지 묻는다"
- **S11** ☑ 리뷰 게이트 선택 (임시 표시의 뜻):
  > "고친다 — 시키지만 않기 (Recommended) — 표시를 의무로 요구하지 않는다. 자발적으로 표시해도 qg 의 차단 판정에는 영향을 주지 않는다"
- **S12** ☑ 리뷰 게이트 선택 (외부 리뷰어 지시):
  > "고친다 — 고칠 자리 넷으로 (Recommended) — 기준 글 · 재비판 관문 · codex 지시 · 외부 리뷰어 지시를 설계에 넘긴다"
- **S13** ☑ 리뷰 게이트 선택 (조사 정정):
  > "고친다 — 고칠 후보에서 빼기 (Recommended) — 컨텍스트 쌓기의 근본 원인 줄은 먼저 찾으라는 줄이 같은 절에 있어 고칠 후보에서 뺀다"
- **S14** ☑ 리뷰 게이트 선택 (줄인 범위의 자동 수정):
  > "고친다 — 정한 범위 안에서만 자동 수정 (Recommended) — 담당자는 사용자가 정한 범위 안에서만 고친다. 근본 해결이 그 범위를 넘으면 차단 판정을 유지하고, 못 고친 이유와 함께 기존 사용자 결정 절차로 돌려보낸다"
- **S15** ☑ 리뷰 게이트 선택 (급할 때 머지 관문):
  > "고친다 — 스크립트가 답을 받게 (Recommended) — 그대로 내보내기로 하면 기존 스크립트가 답과 남긴 지적을 기록하고, 그 지적 때문에 머지 준비가 막히지 않게 한다. qg 의 차단 판정과 다른 머지 조건은 유지한다"

## 7. Next Action

이 brief 를 context 로 `superpowers:brainstorming` 을 불러 설계문서 하나를 쓰고 커밋한다. 그 경로로 `spec-distill:spec-review` 를 돌리고, 승인 게이트에서 진행을 고른 뒤 `superpowers:writing-plans` 로 간다. 계획은 PR 둘로 나눈다 — qg 가 먼저다 ⟨S7⟩. superpowers 가 없으면 이 brief 가 완결 산출물이다.
