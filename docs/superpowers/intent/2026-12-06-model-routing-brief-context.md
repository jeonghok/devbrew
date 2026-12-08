---
name: model-routing
type: context-brief
created_at: 2026-12-06
session_id: 17669edf-440b-4ab8-8de9-b1b5f1ca2d3a
source: spec-distill context-build
next_phase: superpowers:brainstorming
contract: v2
audit_file: 2026-12-06-model-routing-brief-context.audit.md
user_sourced_items:
  - id: C1
    source: verbatim
    status: confirmed
    statement: "superpowers 「Model Selection」 을 따르고 고치지 않으며, Fable 은 하위 agent · 담당자 세션으로 부르지 않는다"
    evidence: S1
  - id: C2
    source: chosen
    status: confirmed
    statement: "판정에 들어가는 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)의 모델도 한 곳이 정한다"
    evidence: S2
  - id: C3
    source: chosen
    status: confirmed
    statement: "한 곳은 설정 값이고, 그 값은 스킬이 읽는다"
    evidence: S29
  - id: C4
    source: chosen
    status: confirmed
    statement: "공식 문서의 모델 · 추론 강도 지정 수단을 근거로 받고, 실측은 설계 때 한다"
    evidence: S4
  - id: C5
    source: chosen
    status: confirmed
    statement: "설계는 위험 넷을 다룬다 — 스크립트 설정은 하니스가 모름 · 환경변수는 모든 층을 누름 · 사용자 settings 무시와 기본 medium · 호출 인자가 한 곳을 덮음"
    evidence: S5
  - id: C6
    source: chosen
    status: confirmed
    statement: "한 곳은 devbrew 플러그인이 도는 모든 레포를 다스린다"
    evidence: S6
  - id: C7
    source: chosen
    status: confirmed
    statement: "qg 리뷰어 모델은 superpowers 리뷰 지침대로 diff 크기 · 위험에 맞춰 고른다"
    evidence: S8
  - id: C8
    source: chosen
    status: confirmed
    statement: "레포가 한 곳의 값을 덮어쓸 수 있고, Fable 금지는 그대로다"
    evidence: S10
  - id: C9
    source: verbatim
    status: confirmed
    statement: "가장 센 자리는 Opus 다"
    evidence: S11
  - id: C10
    source: chosen
    status: confirmed
    statement: "ST1 보완 — 한 곳의 표는 지키고, 역할별 별칭 고정 · codex 실행 인자 핀 · Workflow 배선은 버린다"
    evidence: S12
  - id: C11
    source: verbatim
    status: confirmed
    statement: "지휘 세션은 대개 Fable 이고 담당자 세션은 Opus 다 · 모델과 effort 도 대시보드(mod)에서 보이는지 대시보드 세션에 전하자 · 가장 센 것을 정할 수 있고 설정은 사람이 바꾼다 · 전체가 config driven 이다"
    evidence: S13
  - id: C12
    source: chosen
    status: confirmed
    statement: "설정 파일에 superpowers 세 등급 각각의 모델을 적고, 어느 등급을 쓸지는 띄울 때마다 superpowers 판단으로 고른다"
    evidence: S14
  - id: C13
    source: verbatim
    status: confirmed
    statement: "모델과 추론 강도 둘 다 config driven 이다"
    evidence: S17
  - id: C14
    source: chosen
    status: confirmed
    statement: "Fable 금지는 사람이 바꾸는 설정보다 위에 있다 — 설정에 Fable 이 적혀도 일꾼 자리에는 쓰지 않고, 강제 장치 없이 지침과 설정으로 지킨다"
    evidence: S26
  - id: C15
    source: chosen
    status: confirmed
    statement: "codex 도 한 곳을 따르되 실행 인자 핀은 쓰지 않는다 — 무엇으로 싣는지는 OQ16"
    evidence: S19
  - id: C16
    source: verbatim
    status: confirmed
    statement: "구현은 가능하면 스킬(지침)로 가고, 등급 · 모델은 띄울 때마다 모델이 고른다"
    evidence: S27
---

# 모델 고르기 한 곳 — Context Brief

> 이 brief는 단독 완결 산출물이다. superpowers가 있으면 §7 대로 기본 다음 단계(brainstorming 해답공간)로 넘어가고, 없으면 이 brief 자체가 다음 단계의 입력이다. 텔레메트리는 `audit_file`에 있다.

## 0. 한눈에

- 무엇: devbrew 가 모델 · 추론 강도를 정하는 모든 자리(하위 agent · 담당자 세션 · 판정 agent · codex · Workflow · 스크립트)가 사람이 바꾸는 설정 파일 한 곳을 보게 하고, Fable 은 일꾼(하위 agent · 담당자 세션)으로 부르지 않는다.
- 왜: Fable 을 일꾼으로 막는 장치가 없고, 모델 · 추론 강도를 정하는 자리마다 보는 곳이 달라 사람이 한 곳에서 보고 바꿀 수 없다(S15).
- 정한 것: superpowers 「Model Selection」 을 따르고 고치지 않는다 · 구현은 가능하면 스킬(지침)로 가고 등급 · 모델은 띄울 때마다 모델이 고르며, 설정 값은 스킬이 읽는다(S27 · S29) · 설정 파일에 superpowers 세 등급 각각의 모델을 적고(추론 강도는 모든 자리에서 high 이고, 이것도 설정으로 정한다 — 키 모양은 OQ14) 등급은 띄울 때마다 superpowers 판단으로 고른다 · 모든 레포를 다스리고 레포가 덮어쓴다 · Fable 금지는 어느 층의 설정보다 위다 — 설정에 Fable 이 적혀도 일꾼 자리에는 쓰지 않고, 강제 장치 없이 지침과 설정으로 지킨다(S22 · S26) · 가장 센 자리는 Opus 이고 담당자 세션은 설정의 가장 센 등급을 따른다(S31) · 지휘 세션은 한 곳 밖(사용자가 고름, 대개 Fable) · 모델과 추론 강도 둘 다 config driven · 모델 · 추론 강도를 대시보드(mod — herdr mod 인지 Claude Code mod 인지는 대시보드 세션과 확인)에 보이게 하자고 대시보드 세션에 전하고, 사람이 설정으로 바꾼다 · codex 도 한 곳을 따르되 실행 인자 핀은 쓰지 않는다(S19).
- 열림: 추론 강도를 실을 수단(OQ12) · qg 리뷰어 등급을 누가 고르는가(OQ13) · 설정 파일의 자리와 키 모양(OQ14) · 대시보드가 보일 값(OQ15) · codex 에 한 곳의 값을 싣는 수단(OQ16) · 빠름 · 표준 등급의 기본 모델(OQ17). 마지막 포화 판정은 「아직」 이었고 사용자가 brief 로 넘겼다(S18) — 빈 곳 여섯은 OQ12 · OQ13 · OQ14 · OQ15 안에 있다.
- 다음: superpowers:brainstorming 으로 설계. 설계가 설정 파일 자리 · 키 모양을 정하면 대시보드 세션(feature/artifact-dashboard)에 알린다.

**결정 목록**

- OQ1 [해결 ⟨S2⟩] — 판정에 들어가는 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)의 모델도 한 곳이 정하는가 → 근거 RC1
- OQ2 [해결 ⟨S29⟩] — 한 곳을 설정 값(스크립트가 읽는 키)으로 두는가, 지침 한 문단으로 두는가 → 근거 RC4
- OQ3 [해결 ⟨S4⟩] — 추론 강도 high 를 하위 agent · 담당자 세션 · codex · Workflow 에 싣는 수단이 있는가
- OQ4 [해결 ⟨S19⟩] — codex 호출을 한 곳의 모델 · 추론 강도로 따르게 하는가
- OQ5 [해결 ⟨S6⟩] — 한 곳이 다스리는 범위 — devbrew 플러그인이 도는 모든 레포인가, devbrew 레포 안만인가
- OQ6 [해결 ⟨S11⟩] — Fable 을 빼면 가장 센 자리(설계 · 마지막 전체 리뷰)에 어떤 모델이 오는가 → 근거 RC7
- OQ7 [해결 ⟨S8⟩] — qg 리뷰어는 어느 모델로 도는가 → 근거 RC3
- OQ8 [해결 ⟨S10⟩] — 레포나 사용자가 한 곳의 값을 덮어쓸 수 있는가
- OQ9 [해결 ⟨S14⟩] — 한 곳에 모델 이름(별칭)을 적는가 — 11월 15일 「모델 이름은 문서에 박지 않는다」와의 관계 → 근거 RC18
- OQ10 [해결 ⟨S31⟩] — 담당자 세션의 모델 → 근거 RC19
- OQ11 [해결 ⟨S13⟩] — 모델 · 추론 강도를 대시보드(mod)에 보이고, 가장 센 모델을 사람이 설정으로 바꾸게 하는가 — config driven
- OQ12 [열림] — 추론 강도 high 를 실어 나르는 운반체 — dispatch effort 인자 · skill 정의의 effort · CLAUDE_CODE_SUBAGENT_EFFORT · 프로젝트 settings 의 effortLevel · 사용자 settings 의 modelSettings 가운데 무엇을 쓰는가(격리 설치 실측과 함께) → 근거 RC20
- OQ13 [열림] — qg 리뷰어의 등급을 diff 크기 · 위험에 맞춰 누가 고르는가 — 판정 agent 에 모델 인자를 넘기지 않는 규칙(plugin-authoring 27행 · qg SKILL 402행)과의 관계 — S27 방향: 모델이 고른다 → 근거 RC23 · RC34 · RC31
- OQ14 [열림] — 모든 레포를 다스릴 플러그인 기본층과 그 설정 파일의 자리 · 키 모양(대시보드가 읽을 꼴) → 근거 RC47 · RC45 · RC40 · RC43
- OQ15 [열림] — 대시보드가 보일 값 — 설정에 적힌 모델 · 추론 강도인가, 실제로 뜬 모델 · 추론 강도인가(별칭 표류 · availableModels · ANTHROPIC_DEFAULT_OPUS_MODEL 로 둘이 갈림)
- OQ16 [열림] — codex 에 한 곳의 모델 · 추론 강도를 무엇으로 싣는가 — 실행 인자 핀은 쓰지 않는다 · 사용자 codex 설정을 덮지 않는 「핀하지 않는다」 계약과 그 락과의 관계 → 근거 RC10 · RC27
- OQ17 [열림] — 빠름 · 표준 등급에 둘 기본 모델 — 가장 센 등급만 Opus 로 정했고(S11), 아래 두 등급은 framing 라운드 5 에서 답 없이 끝났다

## 1. Goal · Non-goal

- Goal: 모델 · 추론 강도를 정하는 모든 자리가 같은 한 곳을 본다 — agent 만이 아니다 ⟨S1⟩
- Goal: Fable 은 하위 agent · 담당자 세션으로 부르지 않는다 ⟨S1⟩
- Goal: 추론 강도는 모든 자리에서 high 이고, 모델과 함께 설정으로 정한다 ⟨S1⟩ · ⟨S17⟩
- Goal: 대시보드에서 모델 · 추론 강도를 보고, 가장 센 모델을 사람이 설정으로 바꾼다 ⟨S13⟩
- Non-goal: superpowers 를 고치지 않는다 ⟨S1⟩
- Non-goal: 지휘 세션의 모델을 한 곳에 넣지 않는다 ⟨S1⟩
- Non-goal: 결과를 합치거나 받는 쪽을 더 높은 모델로 두는 것 · 사용량 절약이나 품질 같은 목적을 더하는 것 ⟨S1⟩
- Non-goal: codex 에 모델 · 추론 강도를 실행 인자로 핀하는 것 · 역할별 모델 별칭을 설정에 고정하는 것 · Workflow 걸음에 모델 이름을 배선하는 것 ⟨S12⟩
- Non-goal: 진행을 위해 새 강제 장치(훅 · mod 등)를 만들지 않는다 ⟨S24⟩

## 2. 제약

- 🗣 confirmed **C1** — superpowers 「Model Selection」 을 따르고 고치지 않으며, Fable 은 하위 agent · 담당자 세션으로 부르지 않는다 ⟨S1⟩
- ☑ confirmed **C2** — 판정에 들어가는 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)의 모델도 한 곳이 정한다 ⟨S2⟩
- ☑ confirmed **C3** — 한 곳은 설정 값이고, 그 값은 스킬이 읽는다 ⟨S29⟩
- ☑ confirmed **C4** — 공식 문서의 모델 · 추론 강도 지정 수단을 근거로 받고, 실측은 설계 때 한다 ⟨S4⟩
- ☑ confirmed **C5** — 설계는 위험 넷을 다룬다 — 스크립트 설정은 하니스가 모름 · 환경변수는 모든 층을 누름 · 사용자 settings 무시와 기본 medium · 호출 인자가 한 곳을 덮음 ⟨S5⟩
- ☑ confirmed **C6** — 한 곳은 devbrew 플러그인이 도는 모든 레포를 다스린다 ⟨S6⟩
- ☑ confirmed **C7** — qg 리뷰어 모델은 superpowers 리뷰 지침대로 diff 크기 · 위험에 맞춰 고른다 ⟨S8⟩
- ☑ confirmed **C8** — 레포가 한 곳의 값을 덮어쓸 수 있고, Fable 금지는 그대로다 ⟨S10⟩
- 🗣 confirmed **C9** — 가장 센 자리는 Opus 다 ⟨S11⟩
- ☑ confirmed **C10** — ST1 보완 — 한 곳의 표는 지키고, 역할별 별칭 고정 · codex 실행 인자 핀 · Workflow 배선은 버린다 ⟨S12⟩
- 🗣 confirmed **C11** — 지휘 세션은 대개 Fable 이고 담당자 세션은 Opus 다 · 모델과 effort 도 대시보드(mod)에서 보이는지 대시보드 세션에 전하자 · 가장 센 것을 정할 수 있고 설정은 사람이 바꾼다 · 전체가 config driven 이다 ⟨S13⟩
- ☑ confirmed **C12** — 설정 파일에 superpowers 세 등급 각각의 모델을 적고, 어느 등급을 쓸지는 띄울 때마다 superpowers 판단으로 고른다 ⟨S14⟩
- 🗣 confirmed **C13** — 모델과 추론 강도 둘 다 config driven 이다 ⟨S17⟩
- ☑ confirmed **C14** — Fable 금지는 사람이 바꾸는 설정보다 위에 있다 — 설정에 Fable 이 적혀도 일꾼 자리에는 쓰지 않고, 강제 장치 없이 지침과 설정으로 지킨다 ⟨S26⟩
- ☑ confirmed **C15** — codex 도 한 곳을 따르되 실행 인자 핀은 쓰지 않는다 — 무엇으로 싣는지는 OQ16 ⟨S19⟩
- 🗣 confirmed **C16** — 구현은 가능하면 스킬(지침)로 가고, 등급 · 모델은 띄울 때마다 모델이 고른다 ⟨S27⟩

✎ S9(codex 칸에 모델 · high)의 실행 인자 핀은 S12 의 ST1 보완에서 버렸다 — codex 가 한 곳을 따른다는 것 자체는 brief 리뷰에서 S19 로 다시 정했다(C15). 무엇으로 싣는지는 OQ16.
✎ framing 라운드 3 에서는 표의 값을 「표 하나로 고정」 으로 골랐다가 S10 에서 「레포가 덮어쓸 수 있다」 로 바꿨다(C8).
✎ C11 의 「담당자 세션은 Opus」 는 S31 에서 「설정의 가장 센 등급을 따른다(지금 Opus)」 로 읽기로 했다 — 역할을 모델 이름에 박지 않는다.
✎ C3 의 설정 값은 S29 에서 「스킬이 읽는다」 로 맞췄다 — config driven(C11 · C13)은 그대로이고, 스킬이 설정을 읽는 길은 설계가 정한다.
✎ C14 의 「거부하고 알린다」(S22)는 S24 · S26 에서 「강제 장치 없이 지침과 설정으로 지킨다」 로 낮췄다 — 훅 · mod 를 Fable 강제 수단 후보로 둔 S21 · S23 도 함께 거뒀다.
✎ S7(가장 센 자리에 「fable」)은 R4 되묻기에서 S11 「opus로 하자」 로 바뀌었다 — 그래서 C 항목은 C9(Opus)다.
✎ S8(qg 리뷰어 diff 크기 · 위험)과 S2(판정 agent 도 한 곳)는 판정 agent 에 모델 인자를 넘기지 않는 규칙과 맞물린다 — 어떻게 맞출지는 OQ13.

## 3. Open Questions

- OQ1 [해결 ⟨S2⟩]: 판정에 들어가는 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)의 모델도 한 곳이 정하는가 — 해결: 판정 agent 도 한 곳이 정한다 → 근거 RC1
- OQ2 [해결 ⟨S29⟩]: 한 곳을 설정 값(스크립트가 읽는 키)으로 두는가, 지침 한 문단으로 두는가 — 해결: 한 곳은 설정 값이고, 그 값은 스킬이 읽어 모델이 고른다(S3 · S29) → 근거 RC4
- OQ3 [해결 ⟨S4⟩]: 추론 강도 high 를 하위 agent · 담당자 세션 · codex · Workflow 에 싣는 수단이 있는가 — 해결: 공식 문서의 수단을 근거로 받고 실측은 설계 때 — 운반체 선택은 OQ12
- OQ4 [해결 ⟨S19⟩]: codex 호출을 한 곳의 모델 · 추론 강도로 따르게 하는가 — 해결: codex 도 한 곳을 따른다 — S9 의 실행 인자 핀은 ST1 보완(S12)에서 버렸고, 싣는 수단은 OQ16
- OQ5 [해결 ⟨S6⟩]: 한 곳이 다스리는 범위 — devbrew 플러그인이 도는 모든 레포인가, devbrew 레포 안만인가 — 해결: devbrew 플러그인이 도는 모든 레포
- OQ6 [해결 ⟨S11⟩]: Fable 을 빼면 가장 센 자리(설계 · 마지막 전체 리뷰)에 어떤 모델이 오는가 — 해결: Opus → 근거 RC7
- OQ7 [해결 ⟨S8⟩]: qg 리뷰어는 어느 모델로 도는가 — 해결: superpowers 리뷰 지침대로 diff 크기 · 위험에 맞춰 — 누가 고르는가는 OQ13 → 근거 RC3
- OQ8 [해결 ⟨S10⟩]: 레포나 사용자가 한 곳의 값을 덮어쓸 수 있는가 — 해결: 레포가 덮어쓸 수 있다 — Fable 금지는 그대로
- OQ9 [해결 ⟨S14⟩]: 한 곳에 모델 이름(별칭)을 적는가 — 11월 15일 「모델 이름은 문서에 박지 않는다」와의 관계 — 해결: 설정 파일에 superpowers 세 등급 각각의 모델을 적고, 등급은 띄울 때마다 superpowers 판단으로 고른다 → 근거 RC18
- OQ10 [해결 ⟨S31⟩]: 담당자 세션의 모델 — 해결: 설정의 가장 센 등급을 따른다(지금 Opus — S13) — 역할을 모델 이름이 아니라 등급에 묶어, 사람이 가장 센 등급을 바꾸면 따라간다 → 근거 RC19
- OQ11 [해결 ⟨S13⟩]: 모델 · 추론 강도를 대시보드(mod)에 보이고, 가장 센 모델을 사람이 설정으로 바꾸게 하는가 — config driven — 해결: 모델 · 추론 강도를 대시보드에 보이게 하자고 대시보드 세션에 전한다(설계가 설정 자리를 정한 뒤) · 사람이 설정으로 바꾼다(config driven). 무엇을 보일지는 OQ15
- OQ12: 추론 강도 high 를 실어 나르는 운반체 — dispatch effort 인자 · skill 정의의 effort(그 턴에 띄우는 하위 agent 까지 닿고 CLAUDE_CODE_SUBAGENT_EFFORT 보다 앞선다) · CLAUDE_CODE_SUBAGENT_EFFORT · 프로젝트 settings 의 effortLevel · 사용자 settings 의 modelSettings(모델별 값) 가운데 무엇을 쓰는가(격리 설치 실측과 함께). 세션 --effort 는 담당자 세션 자신에게만 닿고, 세션과 다른 모델로 뜬 하위 agent 에는 닿지 않는다 — 공식 문서 문장은 brief 리뷰가 인용했고 설계 때 확인한다 → 근거 RC20
- OQ13: qg 리뷰어의 등급을 diff 크기 · 위험에 맞춰 누가 고르는가 — 판정 agent 에 모델 인자를 넘기지 않는 규칙(plugin-authoring 27행 · qg SKILL 402행)과의 관계 — S27 방향: 모델이 고른다. 그 규칙은 결과를 만든 쪽이 자기 리뷰어의 세기를 고르는 구조를 막으려고 생겼다 — 설계가 이 위험을 다룬다(S30) → 근거 RC23 · RC34 · RC31
- OQ14: 모든 레포를 다스릴 플러그인 기본층과 그 설정 파일의 자리 · 키 모양(대시보드가 읽을 꼴) → 근거 RC47 · RC45 · RC40 · RC43
- OQ15: 대시보드가 보일 값 — 설정에 적힌 모델 · 추론 강도인가, 실제로 뜬 모델 · 추론 강도인가(별칭 표류 · availableModels · ANTHROPIC_DEFAULT_OPUS_MODEL 로 둘이 갈림)
- OQ16: codex 에 한 곳의 모델 · 추론 강도를 무엇으로 싣는가 — 실행 인자 핀은 쓰지 않는다 · 사용자 codex 설정을 덮지 않는 「핀하지 않는다」 계약과 그 락과의 관계 → 근거 RC10 · RC27
- OQ17: 빠름 · 표준 등급에 둘 기본 모델 — 가장 센 등급만 Opus 로 정했고(S11), 아래 두 등급은 framing 라운드 5 에서 답 없이 끝났다. 사용자는 참고한 paseo 표를 두고 「저 표의 경우 모델을 조금 높게 잡는 느낌이야」 라고 했다(S1)

## 4. External Landscape

- 하위 agent 모델 순서 — 설치된 mod 의 agent.spawn > 호출 인자 > 정의의 model > CLAUDE_CODE_SUBAGENT_MODEL > 부모 모델. 호출 인자는 별칭만 받는다 «cc-sub-agents» — [취함] — 설정 값이 실릴 칸과 덮이는 순서를 정한다 (1차 · 확인 2026-12-06) [→ OQ14]
- Claude Code mod(플러그인 폴더)의 agent.spawn 훅이 정한 모델은 하위 agent · teammate 의 호출 인자를 대신한다 · mod 는 userConfig 값을 받고, turn.step 은 요청마다 모델을 바꾸며 결과에 실제로 답한 모델이 실린다 «cc-sub-agents» «cc-mods» — [중립] — 다른 플러그인의 mod 가 한 곳을 덮을 수 있는 층이자 대시보드가 보일 실제 모델의 출처 후보 — 강제 수단으로는 쓰지 않는다 (1차 · 확인 2026-12-06) [→ OQ14]
- 추론 강도 순서 · 새 모델의 기본 medium · 사용자 settings 의 최상위 effortLevel 무시 «cc-model-config» — [취함] — high 를 어디에 실어야 닿는지 정한다 (1차 · 확인 2026-12-06) [→ OQ12]
- CLAUDE_CODE_SUBAGENT_EFFORT 는 하위 agent 와 Workflow agent 에 닿는다(v2.1.315+, forks · teammates 제외) · MODEL_FORCE 는 모든 일꾼을 한 모델로 누른다 «cc-env-vars» — [취함] — 추론 강도 운반체 후보, FORCE 는 등급 분기를 죽여 피한다 (1차 · 확인 2026-12-06) [→ OQ12]
- Workflow agent 의 모델은 하위 agent 와 같은 순서로 정해지고, agent() 의 effort 옵션은 문서에 없다 «cc-workflows» — [중립] — Workflow 쪽 추론 강도는 환경변수나 실측으로 정해야 한다 (1차 · 확인 2026-12-06) [→ OQ12]
- 플러그인 공식 설정(userConfig)은 사용자 settings 의 pluginConfigs 에만 저장되고, 스크립트에는 skill 본문 치환으로만 닿는다 «cc-plugins-reference» — [피함] — 레포 덮어쓰기를 받치지 못한다 (1차 · 확인 2026-12-06) [→ OQ14]
- settings 우선순위(managed > --settings > 프로젝트 local > 프로젝트 > 사용자) · 환경변수는 층이 아니다 · pluginConfigs 범위는 사용자 또는 managed «cc-settings» — [중립] — 설정 파일 자리를 고를 때 견줄 층 (1차 · 확인 2026-12-06) [→ OQ14]
- codex 는 사용자 config 의 model · model_reasoning_effort 를 쓰고 실행 인자가 그것을 이긴다 «codex-config» — [중립] — codex 가 한 곳을 따르되 실행 인자를 쓰지 않으니, 사용자 · 프로젝트 codex 설정 층과 어떻게 맞출지 견줄 근거 (1차 · 확인 2026-12-06) [→ OQ16]
- superpowers 「Model Selection」 — 역할별 세 등급(기계적 구현 · 통합과 판단 · 설계와 최종 리뷰), 리뷰는 diff 크기 · 위험에 비례, 모델은 늘 명시 «superpowers-sdd» — [취함] — 설정 파일의 키가 이 세 등급을 따른다 (1차 · 확인 2026-12-06) [→ OQ9]
- 다른 레포의 모델 등급표 «paseo» — [피함] — Phase 0 에서 사용자가 superpowers 를 따르자고 줄였다 (2차 · 확인 2026-12-06) [→ 없음]
- herdr-app mod 는 JavaScript View 클래스이고 파일 쓰기 · 명령 실행은 보이나 파일 읽기 API 는 확인 못 함 «herdr-app» — [중립] — 대시보드가 설정 파일을 읽고 고치는 길은 대시보드 세션과 맞춰야 한다 (2차 · 확인 2026-12-06) [→ OQ15]

## 5. 기각 · Blind Spots

- 기각 — 하위 agent · 담당자 세션의 역할별 모델 별칭을 스크립트가 읽는 설정 값에 고정 · codex 에 모델 · high 를 실행 인자로 핀 · Workflow · 스크립트 걸음의 모델 이름 배선 → superpowers 의 판단을 고정 값으로 바꾸고, 레포 전역 락이 codex 핀을 막으며, 11-15 결정 · S11 과 부딪친다 — verdict: refined — ST1 — 부착 4/5
- 위험 K1 — 숨은 가정: 사용자 settings 의 effortLevel 로 high 를 맞출 수 있다고 보면 틀린다 — 새 모델(Opus 5.5 · Sonnet 5.5 · Haiku 5.5 · Fable 5.2)에서는 무시되고 기본이 medium 이라 조용히 medium 으로 돈다. 무시되는 것은 맨 위의 effortLevel 뿐이고 모델별 값(modelSettings)은 남는다(brief 리뷰가 인용 · 설계 때 확인) — 조사 2 · 3 · 6
- 위험 K2 — 숨은 가정: 하위 agent 모델이 환경변수 하나로 정해진다고 보면 틀린다 — 설치된 mod 의 agent.spawn > 호출 인자 > 정의 model > CLAUDE_CODE_SUBAGENT_MODEL > 부모 순서라 superpowers 나 외부 agent 가 실은 값, 다른 플러그인의 mod 가 정한 값이 한 곳을 덮는다 — 조사 3 · 4
- 위험 K3 — 숨은 가정: 설정 파일에 전체 모델 ID 를 적을 수 있다고 보면 틀린다 — Agent 호출의 모델 칸은 별칭만 받고, 별칭이 가리키는 모델은 제공자 · 시간에 따라 바뀐다. 핀은 ANTHROPIC_DEFAULT_OPUS_MODEL 같은 환경변수 몫이다 — 조사 9 · 10
- 위험 K4 — 숨은 가정: 설정은 값의 출처를 하나로 할 뿐이다 — 효력은 모델이 그 값을 dispatch 에 실을 때 난다. 하니스에는 MODEL_FORCE(등급 분기를 죽인다) 말고도 Agent 도구의 PreToolUse 훅(공식 훅 문서 — brief 리뷰가 인용 · 본체 미확인) · mod 의 agent.spawn 처럼 모델을 바꾸는 장치가 있지만, 강제 장치를 새로 만들지 않는다 — 지침과 설정 한 곳이 기본이다(S24 · S26). 등급 선택이 실제로 움직였는지 남기는 신호가 없으면 고정 별칭과 구별되지 않는다 — 조사 9
- 위험 K5 — 실패 양식: 레포 지침은 「등급은 넷」 이라 적는다 — 사용자는 superpowers 에 맞춘 세 등급을 골랐으니(framing 라운드 4 · S14) 그 문장을 셋으로 고쳐야 한다 — RC47 (plugins/spec-distill/references/conductor-dispatch.md#등급은 넷이다) [RC47 → OQ14]
- 위험 K6 — 숨은 가정: 플러그인 공식 설정(userConfig)을 플러그인 기본층으로 쓰면 레포가 덮어쓸 수 없고 Bash 로 도는 스크립트에도 닿지 않는다 — RC45 (docs/superpowers/roadmaps/2026-11-14-framing-interview-constraint-audit-brief/official-device-probe.md#K11) [RC45 → OQ14]
- 위험 K7 — 숨은 가정: agent 정의 파일의 model 칸으로 한 곳을 대신할 수 있다고 보면 틀린다 — 레포 규칙이 agent frontmatter 에 model 키를 두지 않는다 — RC1 (docs/plugin-authoring.md#agent frontmatter 에 `model` 키를 두지 않는다) [RC1 → OQ1]
- 위험 K8 — 실패 양식: 한 곳을 레포 스크립트만 읽는 설정 값으로 두면 하니스가 직접 띄우는 하위 agent · 세션은 그 값을 모른다 — 모든 dispatch 자리가 값을 실어 주지 않으면 갈래가 다섯에서 여섯으로 는다 — 조사 3 failure_modes 1
- 위험 K9 — 실패 양식: 추론 강도를 환경변수 CLAUDE_CODE_EFFORT_LEVEL 로 고정하면 하위 agent 의 effort 칸 · 호출 인자 · 지휘 세션의 /effort 까지 모두 그 값으로 눌린다 — 조사 3 failure_modes 2 · 조사 4
- 위험 K10 — 실패 양식: 효과 수준을 모델이 지원하지 않으면 그 아래로 내려가 high 가 한결같지 않다 — 조사 3 failure_modes 3
- 위험 K11 — 실패 양식: codex 에 한 곳의 모델 · 추론 강도를 실으면 사용자 codex 설정을 덮어 「핀하지 않는다」 계약을 깬다 — 한 곳의 값이 사용자 값보다 낮으면 그 계약이 막으려던 하향이 생긴다 — RC10 (plugins/quality-gates/scripts/run_codex_reviewer.sh#추론 강도 핀하지 않는다) [RC10 → OQ16]
- 위험 K12 — 실패 양식: 레포 전역 락이 codex 실행 인자의 추론 강도 핀을 막는다 — codex 칸을 실행 인자로 구현하면 락이 RED 다 — RC27 (plugins/quality-gates/tests/test_codex_runner_no_effort_pin.sh#리포 전역: 추론 강도 실행 인자 핀 없음) [RC27 → OQ16]
- 위험 K13 — 실패 양식: 판정 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)를 설정으로 정하는 방향은 「게이트 판정에 들어가는 agent 에는 모델 인자를 넘기지 않는다」 규칙과 부딪친다 — 규칙이 사문화하거나 등급 선택이 사라진다. 규칙의 이유는 결과를 만든 쪽(writer)이 자기 리뷰어의 세기를 고르는 구조를 막는 것이다(S30) — RC23 (docs/plugin-authoring.md#게이트 판정(verdict·findings)에 들어가면 인자를 넘기지 않는다) [RC23 → OQ13]
- 위험 K14 — 실패 양식: qg 는 외부 dispatch 에 모델 덮어쓰기를 싣지 말라고 적는다 — 판정 agent 금지와 범위가 다르니 함께 고칠지 따로 둘지 정해야 한다 — RC34 (plugins/quality-gates/skills/quality-pipeline/SKILL.md#Do not thread a `model:` override into any external dispatch.) [RC34 → OQ13]
- 위험 K15 — 실패 양식: qg 에는 diff 크기 · 위험을 등급으로 바꾸는 스크립트가 없고 리뷰어 선택은 모델 판단이다 — 등급을 결정론으로 고르려면 새 코드가, 모델이 고르면 판정 agent 금지 규칙과의 관계가 든다 — RC31 (plugins/quality-gates/skills/quality-pipeline/SKILL.md#**시작 구성**) [RC31 → OQ13]
- 위험 K16 — 실패 양식: 지휘 지침이 「모델 이름은 문서에 박지 않는다」 고 적는다 — 등급 → 모델 설정은 이 문장과 11월 15일 결정을 다시 연다(S14 가 다시 들이기로 골랐다) — RC18 (plugins/spec-distill/references/conductor-dispatch.md#모델 이름은 문서에 박지 않는다) [RC18 → OQ9]
- 위험 K17 — 실패 양식: 지휘 지침이 「생각 깊이는 다루지 않고」 라 적는다 — 추론 강도 config driven 은 이 문장과 그것을 인용하는 문서 · 락을 함께 고쳐야 한다 — RC20 (plugins/spec-distill/references/conductor-dispatch.md#생각 깊이는 다루지 않고) [RC20 → OQ12]
- 위험 K18 — 실패 양식: 레포 설정 해결자는 로드맵 · 레포 설정 두 층만 기본 브랜치에서 읽는다 — 사용자 홈의 플러그인 기본층은 새 읽기 코드와 층 검사 확장이 든다 — RC40 (plugins/spec-distill/scripts/repo_defaults.py#merge_layers) [RC40 → OQ14]
- 위험 K19 — 실패 양식: git 레포 밖에서는 해결자가 상수만 쓴다 — 플러그인 기본층이 레포 밖에서도 필요하면 그 분기도 고쳐야 한다 — RC43 (plugins/spec-distill/scripts/repo_defaults.py#_outside_repo) [RC43 → OQ14]
- 위험 K20 — 실패 양식: 대시보드가 설정에 적힌 값만 보이면 실제로 뜬 모델과 다를 수 있다(별칭 표류 · availableModels · 환경변수가 가림) — 거짓 안심을 준다 — 조사 9
- 위험 K21 — 실패 양식: 담당자 세션을 herdr 로 띄울 때 추론 강도 환경변수가 새 세션에 전해지는지 확인하지 않았다 — 포화 판정 2 의 빈 곳
- 위험 K22 — 숨은 가정: qg 리뷰어 모델은 지금 환경변수가 있으면 그 값, 없으면 세션 모델이다 — 설정을 들여도 이 알림 줄과 기본이 함께 바뀌어야 한다 — RC3 (plugins/quality-gates/skills/quality-pipeline/SKILL.md#리뷰어 모델: ${CLAUDE_CODE_SUBAGENT_MODEL:-세션 모델}) [RC3 → OQ7]
- 위험 K23 — 숨은 가정: 설정 값 자리는 이미 review_model 하나가 있다 — 등급 → 모델 표가 이 키를 대체하는지 병존하는지 정해야 한다 — RC4 (plugins/spec-distill/scripts/repo_defaults.py#TEXT_KEYS) [RC4 → OQ2]
- 위험 K24 — 숨은 가정: superpowers 는 최종 전체 리뷰를 세션 기본이 아닌 가장 센 모델로 보내라 한다 — 지휘 세션이 Fable 이어도 그 자리는 Opus 다 — RC7 (superpowers 7.0.2 skills/subagent-driven-development/SKILL.md#Model Selection) [RC7 → OQ6]
- 위험 K25 — 숨은 가정: 담당자를 띄울 때 역할에 맞는 모델을 이름으로 싣는 지침에 Fable 을 빼는 문장이 없다 — RC19 (plugins/spec-distill/references/conductor-dispatch.md#담당자를 띄울 때마다 역할에 맞는 모델을 이름으로 싣고) [RC19 → OQ10]

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S1** 🗣 최초 요청(원자료 — framing 기록의 원문 절과 질문 전체 절):
~~~~
    ## 1. 원문
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05
    
    모델 어떻게 쓰는지, qg의 경우도 리뷰긴한데 오퍼스로 되지 않을지 결국 통합이나 받는모델이 높으면 어떨지
    https://github.com/devbrother2024/paseo-coordinator-board
    위에서 모델 표를 어떻게 두는지 먼저 보자
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05
    
    우리는 일단 effort는 다 hight로 하려고 해
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05
    
    high
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05 · 라운드 1 의 답
    
    추가 의도는 넣지 않을게
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05 · 라운드 1 의 답
    
    3 갈라지지 않게 한곳으로 모으자 그리고 agent만이 아니야
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05 · 라운드 1 의 답
    
    이부분 말은 지우자
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05 · 라운드 3 의 답
    
    지휘 세션은 내가 보고 정하는데 저기서는 그걸 표에 둔 이유가 있을까 
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05
    
    저 표의 경우 모델을 조금 높게 잡는 느낌이야 그리고 우리는 effort를 high로 잡을거고 superpowers도 바꾸진 않을거야 그걸 고려해보자
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05 · 라운드 4 의 답
    
    1, 우리 흐름상 지휘하는 fable이 결국 마지막에 결과를 보게되자나 다시 생각해보자 
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05
    
    등급은 4으로 가자
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05
    
    아니다 3으로 다시 질문 보여줘
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05
    
    지금 턴을 넘어가면서 점점 이상해지는거 같아 그냥 superpowers를 따라 간다고 생각하면 안돼? 내 생각에는 fable이 들어가게 된거로 인해 fable을 서브에이전트나 담당자로 부르는 그부분이 별로였거든
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05
    
    그리고 이게 한곳의 표를 안보는 느낌이었어
~~~~
~~~~
    ## 2. 질문 전체
    
    ### 라운드 1
    
    - 물은 것: 하위 agent 모델을 다시 정하려는 가장 큰 이유는 무엇인가요? (지금은 대부분 세션 모델인 Fable 을 그대로 씁니다)
      - 선택지: 사용량 아끼기 / 역할에 맞는 품질 / 둘 다
      - 당신이 답한 것 (적음): 추가 의도는 넣지 않을게
    - 물은 것: 이번에 모델 고르기를 정할 범위는 어디까지인가요?
      - 선택지: qg 만 / qg + 지휘자 / devbrew 전체
      - 당신이 답한 것 (적음): 3 갈라지지 않게 한곳으로 모으자 그리고 agent만이 아니야
    - 물은 것: 「통합이나 받는 모델이 높으면」의 「받는 모델」은 어느 자리를 말하나요?
      - 선택지: qg 결과를 합치는 쪽 / 지휘자의 통합 리뷰 / 둘 다
      - 당신이 답한 것 (적음): 이부분 말은 지우자
    - 물은 것: paseo 처럼 등급마다 모델 이름(Opus · Sonnet 등)을 문서나 코드에 적을까요? 11-15 에는 「등급은 넷 · 기준은 superpowers Model Selection 링크 · 이름은 박지 않는다」로 정했습니다.
      - 선택지: 이름을 적는다 / 설정값으로 둔다 / 11-15 결정 그대로
      - 당신이 답한 것 (라벨): 이름을 적는다
    
    ### 라운드 2
    
    - 물은 것: 「agent만이 아니야」에서 한 표를 따라야 할 다른 자리는 어디인가요? (지금 codex 리뷰는 모델 · 추론 강도를 사용자 codex 설정에 맡기고, 지휘자의 담당자 세션은 띄울 때 `--model` 로 싣습니다)
      - 선택지: 담당자 세션 / codex 호출 / Workflow · 기타 스크립트
      - 당신이 답한 것 (라벨): 담당자 세션, codex 호출, Workflow · 기타 스크립트
    - 물은 것: 한 곳에 모을 표의 행을 무엇으로 나눌까요?
      - 선택지: 등급 (paseo 처럼) / 자리(역할)마다 / 둘 다 (등급 + 자리→등급)
      - 당신이 답한 것 (라벨): 등급 (paseo 처럼)
    - 확인 질문: 라운드 1 의 풀이와 질문 없이 보낸 말(effort)의 풀이
      - 내가 읽은 것: 「사용량 절약이나 품질 같은 목적을 처음 요청에 더해 적지 않는다.」 — 고름
      - 내가 읽은 것: 「모델 고르기는 devbrew 전체에 걸쳐 한 곳에 모으고, 하위 agent 밖에서 모델을 쓰는 자리도 그 한 곳을 따른다.」 — 고름
      - 내가 읽은 것: 「결과를 합치거나 받는 쪽을 더 높은 모델로 둔다는 생각은 이번 일에서 뺀다.」 — 고름
      - 내가 읽은 것: 「표에 모델 이름을 적고, 11-15 에 정한 ‘이름은 박지 않는다’는 이번에 뒤집는다.」 — 고름
      - 내가 읽은 것: 「추론 강도는 표의 모든 자리에서 high 로 둔다.」 — 고름
    
    ### 라운드 3
    
    - 물은 것: 등급표를 몇 칸으로 둘까요? (paseo 는 A–D 넷에 지휘 세션 칸을 따로 둡니다. 11-15 에는 「등급은 넷」으로 정했습니다)
      - 선택지: 넷 + 지휘 칸 / 넷만
      - 당신이 답한 것 (적음): 지휘 세션은 내가 보고 정하는데 저기서는 그걸 표에 둔 이유가 있을까
    - 물은 것: 처음에 말씀하신 「qg 리뷰어는 Opus」를 이번에 정해 둘까요?
      - 선택지: Opus 로 정한다 / 다음 단계에서 정한다
      - 당신이 답한 것 (라벨): 다음 단계에서 정한다
    - 물은 것: 표의 모델을 레포나 사용자가 바꿀 수 있게 할까요? (paseo 는 설정 화면에서 등급마다 바꾸고 「추천으로 되돌리기」가 있습니다)
      - 선택지: 바꿀 수 있게 / 표 하나로 고정
      - 당신이 답한 것 (라벨): 표 하나로 고정
    - 확인 질문: 라운드 2 의 풀이
      - 내가 읽은 것: 「하위 agent 말고도 담당자 세션 · codex 호출 · Workflow 와 그 밖의 스크립트가 모두 그 표의 모델과 추론 강도를 따른다.」 — 고름
      - 내가 읽은 것: 「표의 행은 paseo 처럼 등급으로 나누고, 모델을 쓰는 각 자리는 등급 하나를 고른다.」 — 고름
    
    ### 라운드 4
    
    - 물은 것: paseo 가 지휘 칸을 둔 것은 보드가 지휘 세션을 직접 띄우기 때문입니다. devbrew 표에 지휘 세션 칸을 둘까요?
      - 선택지: 두지 않는다 (권장) / 둔다
      - 당신이 답한 것 (라벨): 두지 않는다
    - 물은 것: superpowers 를 바꾸지 않으니, 등급을 superpowers 의 셋(가벼움 · 표준 · 가장 센)에 맞출까요?
      - 선택지: 셋 — superpowers 에 맞춤 (권장) / 넷 — 11-15 그대로
      - 당신이 답한 것 (라벨): 셋 — superpowers 에 맞춤
    - 물은 것: 맨 위 등급(가장 센)에 어느 모델을 둘까요? (paseo 는 Fable 입니다)
      - 선택지: Opus / Fable
      - 당신이 답한 것 (적음): 1, 우리 흐름상 지휘하는 fable이 결국 마지막에 결과를 보게되자나 다시 생각해보자
    - 확인 질문: 질문 없이 보낸 말(표가 높다 · effort high · superpowers 안 바꿈)의 풀이
      - 내가 읽은 것: 「devbrew 표는 paseo 표보다 등급마다 모델을 낮게 잡는다.」 — 고름
      - 내가 읽은 것: 「superpowers 는 고치지 않고, 표는 superpowers ‘Model Selection’ 이 모델을 고르는 방식과 맞물리게 짠다.」 — 고름
    
    ### 라운드 5
    
    - 물은 것: 맨 위가 Opus 일 때, 표준 · 가벼움 등급에는 어느 모델을 둘까요? (추론 강도는 전부 high)
      - 선택지: Sonnet · Haiku / Sonnet · Sonnet / 다음 단계에서 정한다
      - 당신이 답한 것: (답 없음)
    - 물은 것: codex 호출은 표에서 어떻게 둘까요? (지금 codex 리뷰는 모델 · 추론 강도를 사용자 codex 설정에 맡깁니다)
      - 선택지: 등급마다 codex 모델도 / codex 는 한 줄 / 다음 단계에서 정한다
      - 당신이 답한 것: (답 없음)
    - 확인 질문: 라운드 4 의 맨 위 등급 답 — 사용자가 질문 창을 닫고 「등급은 4으로 가자」를 보냈다
      - 내가 읽은 것: 「맨 위 등급은 Opus 로 두고 Fable 은 표에 넣지 않는다 — 지휘하는 Fable 세션이 마지막에 결과를 보기 때문이다.」 — 고르지 않음
    
    ### 라운드 6
    
    - 확인 질문: 사용자가 「그냥 superpowers를 따라 간다고 생각하면 안돼? … fable을 서브에이전트나 담당자로 부르는 그부분이 별로였거든」을 보낸 뒤 줄인 방향의 풀이
      - 내가 읽은 것: 「모델 고르기는 superpowers ‘Model Selection’ 을 따르되, Fable 은 하위 agent 나 담당자 세션으로 부르지 않는다.」 — 고름
    
    ### 라운드 7
    
    - 확인 질문: 사용자가 「그리고 이게 한곳의 표를 안보는 느낌이었어」를 보낸 뒤의 풀이
      - 내가 읽은 것: 「지금은 모델을 정하는 자리마다 보는 곳이 달라, 모두가 같은 한 곳을 보게 한다.」 — 고름
~~~~
- **S2** ☑ R1 선택:
  > "한 곳이 정한다 — 판정에 들어가는 agent(qg 리뷰어 · 재비판 · 통합 리뷰어)의 모델도 한 곳이 정한다"
- **S3** ☑ R1 선택:
  > "설정 값 한 곳 — 한 곳을 스크립트가 읽는 설정 값으로 둔다"
- **S4** ☑ R2 선택:
  > "받고 실측은 설계 때 — Claude Code · codex 공식 문서의 모델 · 추론 강도 지정 수단을 근거로 받는다"
- **S5** ☑ R2 선택:
  > "스크립트 설정은 하니스가 모름, 환경변수는 모든 층을 누름, 사용자 settings 는 무시·기본 medium, 호출 인자가 한 곳을 덮음 — 설계가 이 위험 넷을 다룬다"
- **S6** ☑ R2 선택:
  > "플러그인이 도는 모든 레포 — 한 곳이 devbrew 플러그인이 도는 모든 레포를 다스린다"
- **S7** 🗣 R3 답:
  > "fable"
- **S8** ☑ R3 선택:
  > "diff 크기·위험에 맞춰 — qg 리뷰어 모델은 superpowers 리뷰 지침대로 diff 크기 · 위험에 맞춰 고른다"
- **S9** ☑ R3 선택:
  > "codex 칸에 모델·high — 한 곳에 codex 칸을 따로 두고 모델과 추론 강도 high 를 싣는다"
- **S10** ☑ R3 선택:
  > "레포가 덮어쓸 수 있다 — devbrew 플러그인을 쓰는 레포가 한 곳의 값을 덮어쓸 수 있다(Fable 금지는 그대로)"
- **S11** 🗣 R4 답:
  > "opus로 하자 그런데 지금 하는 방식이 너무 하드코딩 같은데 superpowers나 기존은 어떻지"
- **S12** ☑ R5 선택:
  > "보완 — ST1 을 보완으로 처분한다"
- **S13** 🗣 R5 답:
  > "2, 결국 지휘자가 fable일때가 많을테니 그거를 고려하면 좋을거 같아 담당자는 Opus일거고 이게 내가 생각하는 확실한 모습이야 나머지는 지금 비어져 있다보니 지금 채우는거고. 이거 모델이나 effort들도 mod에서 보이려나 옆세션이 대시보드를 만들고 있거든 거기에 전달하자 가장쎈이 뭐인지 정할 수 있게 그리고 설정을 바꾼다면 사람이 바꿀 수 있겠지 전체적으로 config driven으로 feature/artifact-dashboard"
- **S14** ☑ R6 선택:
  > "등급 → 모델 전부 — 설정 파일에 superpowers 세 등급(빠름 · 표준 · 가장 센) 각각의 모델을 적고, 어느 등급을 쓸지는 superpowers 판단대로 띄울 때마다 고른다"
- **S15** ☑ R6 선택:
  > "맞다 — 근본 문제는 Fable 을 일꾼으로 막는 장치가 없고, 모델 · 추론 강도를 정하는 자리마다 보는 곳이 달라 사람이 한 곳에서 보고 바꿀 수 없다는 것"
- **S16** ☑ R7 선택:
  > "설계로 넘긴다 — 남은 열린 질문 셋을 설계에서 정한다"
- **S17** 🗣 R7 답:
  > "1, 내생각에 모델 effort 둘다 config 드리븐으로 되게 하자 "
- **S18** ☑ R9 선택:
  > "포화로 보고 brief 로"
- **S19** ☑ R10 선택:
  > "고친다 — codex 도 한 곳 따름 — codex 도 한 곳을 따르되 실행 인자 핀은 쓰지 않고, 무엇으로 싣는지는 열린 질문으로 둔다"
- **S20** ☑ R10 선택:
  > "고친다 — 근거 S1 · S17 — 목표 「추론 강도는 모든 자리에서 high」 의 근거 표기를 ⟨S1 · S17⟩ 로 바꾼다"
- **S21** ☑ R10 선택:
  > "고친다 — 훅을 후보에 넣음 — Agent 도구용 PreToolUse 훅을 Fable 금지 수단 후보에 넣는다"
- **S22** ☑ R10 선택:
  > "고친다 — 금지가 설정 위 — 어느 층에 Fable 을 적어도 일꾼 자리에서는 거부하고 알린다"
- **S23** ☑ R11 선택:
  > "고친다 — mod 를 후보·순서에 — Claude Code mod 의 agent.spawn 을 외부 사례 · 모델 순서 맨 위 · Fable 금지 수단 후보에 넣는다"
- **S24** 🗣 R12 답:
  > "억지로 진행하기 위해서 이상한 아키를 만들지는 말자 이상한 장치나"
- **S25** ☑ R12 선택:
  > "설계 쪽 — 장치 후보"
- **S26** ☑ R12 선택:
  > "이대로 낮춘다 — Fable 강제 장치(PreToolUse 훅 · Claude Code mod agent.spawn)를 수단 후보에서 빼고, C14 를 「강제 장치 없이 지침과 설정으로 지킨다」로, Non-goal 에 「진행을 위해 새 강제 장치를 만들지 않는다」"
- **S27** 🗣 R13 답:
  > "나는 가능하면 스킬로가고 모델이 선택하는 방향으로"
- **S28** ☑ R13 선택:
  > "이대로 넣는다 — 제약 C16(구현은 가능하면 스킬(지침)로 가고, 등급 · 모델은 띄울 때마다 모델이 고른다)과 §0 한 구절, OQ13 에 「모델이 고른다」 방향"
- **S29** ☑ R13 선택:
  > "설정 값 유지 — 스킬이 읽음 — config driven 을 지키고 값은 스킬이 읽어 모델이 고른다"
- **S30** ☑ R14 선택:
  > "고친다 — 이유만 적고 모델이 고름 — qg 리뷰어 등급은 모델이 고르는 방향을 지키고, 판정 agent 규칙이 생긴 이유(결과를 만든 쪽이 자기 리뷰어의 세기를 고르는 구조를 막는다)를 OQ13 · K13 에 적는다"
- **S31** ☑ R14 선택:
  > "고친다 — 담당자는 가장 센 등급 — 담당자 세션은 설정의 가장 센 등급을 따른다(지금 Opus), 사람이 그 등급을 바꾸면 따라간다"

## 7. Next Action

- 다음 단계: 이 brief 를 맥락으로 `superpowers:brainstorming` 을 부른다 → 설계문서(`-design.md`) 작성 · 커밋 → 그 경로로 `spec-distill:spec-review` → 승인 뒤 `superpowers:writing-plans`.
- 설계가 먼저 정할 것: 설정 파일의 자리와 키 모양(OQ14) — 나머지 셋(OQ12 · OQ13 · OQ15)이 여기에 기댄다. 추론 강도 운반체는 격리 설치 실측과 함께 정한다(S4).
- 설계가 설정 파일 자리 · 키 모양을 정하면 대시보드 세션(feature/artifact-dashboard)에 알린다.
