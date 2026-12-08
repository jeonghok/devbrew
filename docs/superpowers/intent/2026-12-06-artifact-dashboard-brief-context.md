---
name: artifact-dashboard-brief
type: context-brief
created_at: 2026-12-07
session_id: fbcaa0df-4438-48f9-bf44-f991f61fb42a
source: spec-distill context-build
next_phase: superpowers:brainstorming
contract: v2
audit_file: 2026-12-06-artifact-dashboard-brief-context.audit.md
user_sourced_items:
  - id: C1
    source: verbatim
    status: confirmed
    statement: "이 기능은 지금 이 서버나 레포의 현황판이 아니라 devbrew 가 하네스로서 소비자에게 내주는 기능이다"
    evidence: S1
  - id: C2
    source: chosen
    status: confirmed
    statement: "기반은 herdr 이고 HTML 은 꼭 만들지 않아도 된다 — 화면 자리는 열려 있다(herdr 패널 · Claude Code mod)"
    evidence: S35
  - id: C3
    source: verbatim
    status: confirmed
    statement: "현황과 산출물과 리뷰 배경을 한 자리로 모으고 길이 갈라지거나 빠지는 곳이 없게 통합한다"
    evidence: S1
  - id: C4
    source: chosen
    status: confirmed
    statement: "devbrew 전체가 herdr 를 필수로 하고 herdr 없이 도는 대체 경로는 걷어 낸다"
    evidence: S1
  - id: C5
    source: chosen
    status: confirmed
    statement: "도표는 설계문서와 로드맵에 필수로 요구하고 도표를 그릴 때는 diagram-design 플러그인을 기본으로 쓴다"
    evidence: S1
  - id: C6
    source: chosen
    status: confirmed
    statement: "배경을 더 보여 줄 리뷰는 문서 리뷰의 지적 처분 · 지휘자가 옮기는 질문 · 코드 리뷰 결과 · 승인과 머지 게이트 넷 전부다"
    evidence: S1
  - id: C7
    source: verbatim
    status: confirmed
    statement: "갈래를 전부 하되 하나씩 순차로 하고 지휘를 꼭 나눠야 하면 사용자에게 알린다"
    evidence: S1
  - id: C8
    source: chosen
    status: confirmed
    statement: "디자인과 UX 는 제대로 만든다는 품질 요구만 남기고 무엇을 가져다 쓸지는 설계가 근거를 보고 정한다"
    evidence: S1
  - id: C9
    source: chosen
    status: confirmed
    statement: "리뷰의 답은 지금은 Claude Code 가 이미 가진 질문 창으로 받고 패널에서 받을지는 조사한 뒤 정한다"
    evidence: S1
  - id: D10
    source: chosen
    status: confirmed
    statement: "자리별 모델과 추론 강도 표시를 이 일의 범위에 넣는다"
    evidence: S5
  - id: D11
    source: verbatim
    status: confirmed
    statement: "방향은 보완으로 두되 화면 자리를 herdr 패널로 못박지 않고 Claude Code mod 의 화면도 열어 두며 레퍼런스를 반드시 찾는다"
    evidence: S6
  - id: D12
    source: chosen
    status: confirmed
    statement: "Paseo 와 Orca 는 레퍼런스로만 본다"
    evidence: S7
  - id: D13
    source: verbatim
    status: confirmed
    statement: "찾은 레퍼런스는 결과물에 싣고 무엇 위에 지을지는 설계에서 고르며 그때 더 찾는다"
    evidence: S8
  - id: D14
    source: chosen
    status: confirmed
    statement: "숨은 위험 열넷을 전부 싣는다"
    evidence: S9
  - id: D15
    source: chosen
    status: confirmed
    statement: "리뷰어가 도는 것이 herdr 에서 보여야 하고 세션으로 옮길지는 하위 agent 가 herdr 에 보이는지 설계에서 확인한 뒤 사용자와 정한다"
    evidence: S33
  - id: D16
    source: chosen
    status: confirmed
    statement: "herdr-core(hc)는 필수이고 herdr 앱은 화면 자리와 함께 정한다"
    evidence: S11
  - id: D17
    source: chosen
    status: confirmed
    statement: "herdr 없이 쓰던 소비자는 진입에서 멈추고 설치를 안내받는다"
    evidence: S12
  - id: D18
    source: verbatim
    status: confirmed
    statement: "가능하면 표준에 맞추고 무엇을 만들지와 UX 는 사용자와 깊게 잡되 모델이 먼저 생각을 낸다"
    evidence: S13
  - id: D19
    source: chosen
    status: confirmed
    statement: "도표 요구는 설계문서 리뷰 프로필과 로드맵 템플릿에 둔다"
    evidence: S14
  - id: D20
    source: verbatim
    status: confirmed
    statement: "설계와 로드맵은 사용자가 보는 것과 에이전트가 이해하는 것이 같아야 한다"
    evidence: S15
  - id: D21
    source: verbatim
    status: confirmed
    statement: "그 같은 이해를 가장 잘 설명해 주는 것은 도표다"
    evidence: S16
  - id: D22
    source: chosen
    status: confirmed
    statement: "있는 표준은 다 따른다"
    evidence: S17
  - id: D23
    source: verbatim
    status: confirmed
    statement: "무엇을 만들지와 UX 는 설계 단계에서 깊게 잡고 레퍼런스에서 칸반 밖으로 더 가져올 부분을 목록으로 뽑는다"
    evidence: S18
  - id: D24
    source: verbatim
    status: confirmed
    statement: "리뷰 배경은 전문이 아니라 상황을 이해할 핵심을 보이고 그 꼴의 예는 정할 것 · 추천 · 근거 · 위험이다"
    evidence: S19
  - id: D25
    source: verbatim
    status: confirmed
    statement: "글을 아예 안 보겠다는 것이 아니다"
    evidence: S20
  - id: D26
    source: chosen
    status: confirmed
    statement: "가져올 부분 서른둘과 본체 표시를 전부 싣고 설계에서 함께 고른다"
    evidence: S21
  - id: D27
    source: chosen
    status: confirmed
    statement: "표준은 두 층으로 싣는다 — 일의 단계는 작업 도구의 공통 분류이고 에이전트 상태는 OSC 7501 이다"
    evidence: S22
  - id: D28
    source: chosen
    status: confirmed
    statement: "빈 곳 조사의 사실은 열린 질문마다 근거로 싣고 결론은 설계에서 낸다"
    evidence: S24
  - id: D29
    source: chosen
    status: confirmed
    statement: "seed 의 전제 하나를 바로잡아 싣고 리뷰 넷 전부를 범위로 둔다"
    evidence: S25
  - id: D30
    source: chosen
    status: confirmed
    statement: "이 일을 나누고 확정 뒤 로드맵 잡기로 간다"
    evidence: S27
  - id: D31
    source: chosen
    status: confirmed
    statement: "산출물을 아티팩트로 올리는 길을 막지 않는다"
    evidence: S1
  - id: D32
    source: verbatim
    status: confirmed
    statement: "지금 devbrew 하네스 안에서 herdr 쪽으로 옮기거나 마이그레이션할 것은 다 한다"
    evidence: S1
  - id: D33
    source: verbatim
    status: confirmed
    statement: "일단 이미 있는 네이티브 기능을 쓴다"
    evidence: S1
  - id: D34
    source: chosen
    status: confirmed
    statement: "diagram-design 이 쓰는 HTML 은 도표의 원본 파일로 인정한다"
    evidence: S30
  - id: D35
    source: chosen
    status: confirmed
    statement: "모델과 추론 강도는 설정값과 실제로 돈 값을 함께 보이고 다르면 표시한다"
    evidence: S32
  - id: D36
    source: chosen
    status: confirmed
    statement: "herdr 필수는 hc 가 깔려 있고 세션이 herdr 터미널 안에서 열렸다는 뜻이고 터미널 밖에서 연 세션도 진입에서 멈춘다"
    evidence: S34
  - id: D37
    source: verbatim
    status: confirmed
    statement: "외부 것을 그대로 가져다 쓸지는 좀 더 생각해 본다"
    evidence: S1
  - id: D38
    source: chosen
    status: confirmed
    statement: "herdr 는 대시보드에 싣는 상태 데이터의 재료로도 쓴다"
    evidence: S1
  - id: D39
    source: verbatim
    status: confirmed
    statement: "지금 현황을 먼저 파악하고 무엇을 어떻게 이을지 큰 그림부터 잡는다"
    evidence: S1
---

# 병렬로 흩어진 작업을 한 자리에서 따라가기 — Context Brief

> 이 brief는 단독 완결 산출물이다. superpowers가 있으면
> §7 대로 기본 다음 단계(brainstorming 해답공간)로 넘어가고, 없으면 이 brief 자체가 다음 단계의 입력이다. 텔레메트리는 `audit_file`에 있다.

## 0. 한눈에

### 무엇

- devbrew 가 하네스로서 자기를 쓰는 소비자에게 내주는 기능이다. 이 서버나 이 레포의 현황판이 아니다.
- 한 자리에서 셋을 본다 — 진행 현황(칸반) · 산출물(로드맵 · 설계 · 계획) · 리뷰의 배경.
- 기반은 herdr 다. HTML 은 꼭 만들지 않아도 된다. 화면 자리는 열려 있다(herdr 패널 · Claude Code mod). 산출물을 아티팩트로 올리는 길은 막지 않는다.

### 왜

- 작업이 병렬로 돌고 여러 곳에 흩어져 사용자가 현황을 따라가기 어렵다.
- md 는 글이 많아 이해를 돕지 못하고, 사용자가 비판하기도 어렵다. 그래서 부채가 쌓인다.
- design diagram 을 안 쓰니 잘 못 만든다 — 그래서 도표를 기본으로 요구한다.
- 리뷰는 질문 창의 짧은 설명으로 끝나 배경이 보이지 않는다.
- 에픽 설계가 멋대로 되는 경우가 있다.

### 사용자가 정한 것

- 범위: devbrew 전체가 herdr 필수다. 코어(hc)는 필수이고 앱은 화면 자리와 함께 정한다. 「herdr 필수」 는 hc 가 깔려 있고 세션이 herdr 터미널 안에서 열렸다는 뜻이다. herdr 없이 쓰던 소비자는 진입에서 멈추고 설치를 안내받는다 — 터미널 밖에서 연 세션도 멈추고 「herdr 터미널에서 다시 열라」 는 안내를 받는다. herdr 는 대시보드에 싣는 상태 데이터의 재료로도 쓴다.
- 길 하나: herdr 없이 도는 대체 경로를 걷어 낸다. 리뷰어가 도는 것이 herdr 에서 보여야 한다 — 세션으로 옮길지는 하위 agent 가 herdr 에 보이는지 설계에서 확인한 뒤 정한다(품질 게이트 담당자도 그때 함께 확인한다). 지금 하네스 안에서 herdr 쪽으로 옮기거나 마이그레이션할 것은 다 한다. 일단 이미 있는 네이티브 기능을 쓴다.
- 리뷰 배경: 넷 전부(문서 리뷰 · 옮긴 질문 · 코드 리뷰 · 승인과 머지)가 범위다. 전문이 아니라 핵심을 보인다 — 꼴의 예는 「정할 것 · 추천 · 근거 · 위험」 이고, 이 꼴이면 잘못 고를 문제가 없겠느냐는 사용자의 물음은 설계에서 따진다. 배경에도 도표를 쓴다. 답은 지금은 Claude Code 질문 창으로 받는다 — 패널에서 받을지는 조사한 뒤 정한다.
- 도표: 설계문서와 로드맵에 필수로 요구하고 diagram-design 을 기본으로 쓴다. 요구를 둘 자리는 설계문서 리뷰 프로필과 로드맵 템플릿이다. 도표는 글의 대체가 아니다. diagram-design 이 쓰는 HTML 은 도표의 원본 파일로 인정한다. 화면에 싣는 그림의 꼴은 화면 자리와 함께 설계에서 정한다.
- 같은 이해: 설계와 로드맵은 사용자가 보는 것과 에이전트가 이해하는 것이 같아야 한다.
- 표준: 있는 표준은 다 따른다. 두 층이다 — 일의 단계는 작업 도구의 공통 분류(시작 전 · 하는 중 · 끝, 막힘은 따로 붙는 표시), 에이전트 상태는 OSC 7501(쉼 · 일함 · 끝 · 막힘 · 오류).
- 모델 · 추론 강도: 자리별 표시를 범위에 넣는다. 설정값과 실제로 돈 값을 함께 보이고 다르면 표시한다.
- 레퍼런스: Paseo · Orca 는 레퍼런스로만 본다. 찾은 레퍼런스와 가져올 부분 서른둘을 전부 싣고 설계에서 함께 고른다. 외부 것을 그대로 가져다 쓸지는 좀 더 생각해 본다.
- 진행: 지금 현황을 먼저 파악하고 무엇을 어떻게 이을지 큰 그림부터 잡는다. 갈래를 전부 하되 하나씩 순차로 한다. 이 일은 나눈다 — 다음은 로드맵 잡기다.

### 열려 있는 것 (여섯 — 설계에서 사용자와 함께 정한다)

- 어느 후보 위에서 지을지(OQ5) · 화면 자리(OQ7) · 칸반의 카드와 칸(OQ13) · 리뷰 배경을 보이는 자리(OQ17) · 같은 이해를 만드는 길(OQ18) · 실제로 돈 모델과 추론 강도를 읽는 자리(OQ22).
- 무엇을 만들지와 UX 는 설계에서 깊게 잡는다. 본체가 먼저 생각을 내고 묻는다.
- 조사가 확인하지 못하고 넘긴 것은 일곱이다. §3 의 열린 질문마다 「설계에서 확인할 것」 으로 실었다.

### 다음 stage

- 로드맵 잡기(§7). 지휘를 나눠야 할 조건이 보이면 사용자에게 알린다.

**결정 목록**

- OQ1 [해결 ⟨S2⟩] — herdr 공개 갤러리의 칸반 · 보드 mod 후보를 어떻게 다룰까
- OQ2 [해결 ⟨S33⟩] — herdr 필수로 바꿀 때 하위 agent 로 도는 일을 어디까지 세션으로 옮길까 → 근거 RC2 · RC19 · RC23 · RC24 · RC25 · RC29 · RC33
- OQ3 [해결 ⟨S4⟩] — 레포에서 확인한 사실을 결과물의 근거로 실을까
- OQ4 [해결 ⟨S5⟩] — 옆 세션이 전한 모델 · 추론 강도 표시 요구를 이 일의 범위에 넣을까 → 근거 RC26 · RC27
- OQ5 [열림] — 살펴본 후보 가운데 어느 것 위에서 지을까, 새로 만들까
- OQ6 [해결 ⟨S6⟩] — 화면을 herdr 패널 한 자리에 모으고 devbrew 전체를 herdr 필수로 하는 방향을 유지할까 · 보완할까 · 전환할까 · 보류할까 → 근거 RC28 · RC35
- OQ7 [열림] — 화면 자리를 herdr 패널 · Claude Code 자체 mod 의 화면 · 둘 다 가운데 어디에 둘까 → 근거 RC15 · RC36 · RC37
- OQ8 [해결 ⟨S7⟩] — 「파세오나 오르카의 경우는 안하는 쪽인데 이쪽에도 커뮤니티가 있으니까」 를 어떻게 읽을까
- OQ9 [해결 ⟨S8⟩] — 찾은 레퍼런스를 결과물에 어떻게 실을까
- OQ10 [해결 ⟨S9⟩] — 숨은 위험 열넷을 결과물에 어떻게 실을까
- OQ11 [해결 ⟨S11⟩] — 「herdr 필수」 는 코어(hc)까지인가 앱까지인가 → 근거 RC1 · RC22 · RC31 · RC38
- OQ12 [해결 ⟨S12⟩] — herdr 없이 쓰던 소비자는 어떻게 넘어가게 할까 → 근거 RC1 · RC2 · RC3 · RC5 · RC20 · RC21 · RC30 · RC32
- OQ13 [열림] — 칸반의 카드와 칸을 무엇으로 할까 → 근거 RC4 · RC6 · RC7 · RC8 · RC9 · RC10 · RC11 · RC34 · RC63 · RC64 · RC65 · RC66 · RC67 · RC69 · RC70
- OQ14 [해결 ⟨S14⟩] — 도표 요구를 어디에 둘까 → 근거 RC12 · RC16
- OQ15 [해결 ⟨S17⟩] — S13 의 「표준에 맞게」 는 무엇의 표준을 가리키나
- OQ16 [해결 ⟨S18⟩] — 무엇을 만들지와 UX 를 깊게 잡는 일을 어느 단계에서 할까
- OQ17 [열림] — 리뷰 넷의 배경을 어디에 보이는 쪽으로 잡을까 → 근거 RC13 · RC14 · RC23 · RC50 · RC51 · RC52 · RC53 · RC54 · RC55 · RC56 · RC57 · RC58 · RC59 · RC60 · RC61 · RC62
- OQ18 [열림] — 사용자가 보는 것과 에이전트가 읽는 것(설계 · 로드맵)을 어떻게 같게 할까 → 근거 RC8 · RC68 · RC71
- OQ19 [해결 ⟨S21⟩] — 레퍼런스에서 가져올 부분 목록을 결과물에 어떻게 실을까
- OQ20 [해결 ⟨S22⟩] — 표준 · 관례 조사 결과를 결과물에 어떻게 읽어 실을까
- OQ21 [해결 ⟨S23⟩] — 열린 질문 목록에 빠진 것이 없는가
- OQ22 [열림] — 실제로 돈 모델 · 추론 강도를 어디서 읽어 설정값과 견줄까 → 근거 RC37 · RC39 · RC40 · RC41 · RC42 · RC43 · RC44 · RC45 · RC46 · RC47 · RC48 · RC49
- OQ23 [해결 ⟨S24⟩] — 빈 곳 조사에서 확인한 사실을 결과물에 어떻게 실을까
- OQ24 [해결 ⟨S25⟩] — seed 의 전제 「질문 밖 배경은 전문 md 경로 한 줄」 을 어떻게 할까
- OQ25 [해결 ⟨S26⟩] — 되풀이된 빈 곳을 어떻게 할까

## 1. Goal · Non-goal

- Goal: 병렬로 돌고 여러 곳에 흩어진 작업의 현황을 대시보드 하나에서 따라갈 수 있게 한다 — 스펙 · 계획 · 태스크 · 진행 상황을 본다 ⟨S1⟩
- Goal: devbrew 가 하네스로서 자기를 쓰는 소비자에게 내주는 기능으로 만든다 ⟨S1⟩
- Goal: 현황(칸반) · 산출물 · 리뷰 배경을 한 자리로 모으고 길이 갈라지거나 빠지는 곳이 없게 통합한다 ⟨S1⟩
- Goal: devbrew 전체가 herdr 를 필수로 하고 herdr 없이 도는 대체 경로를 걷어 낸다 — 코어(hc)는 필수이고 앱은 화면 자리와 함께 정한다 ⟨S11⟩
- Goal: 리뷰 넷의 배경을 전문이 아니라 상황을 이해할 핵심으로 보인다 — 「정할 것 · 추천 · 근거 · 위험」 은 사용자가 든 예이고, 이 꼴로 충분한지는 설계에서 따진다 ⟨S19⟩
- Goal: 설계문서와 로드맵에 도표를 필수로 요구한다 — 사용자가 보는 것과 에이전트가 이해하는 것이 같아야 한다 ⟨S15⟩
- Goal: 자리별 모델과 추론 강도를 보인다 ⟨S5⟩
- Goal: 모델 · 추론 강도는 설정값과 실제로 돈 값을 함께 보이고 다르면 표시한다 — 옆 세션이 전한 요구이고 brief 리뷰에서 사용자가 맞는 목표라고 확인했다 ⟨S32⟩
- Non-goal: Paseo 나 Orca 위에서 짓지 않는다 — 레퍼런스로만 본다 ⟨S7⟩
- Non-goal: 무엇을 만들지 · 화면의 꼴 · 칸반의 단위를 이 단계에서 정하지 않는다 — 설계에서 사용자와 함께 잡는다 ⟨S13⟩

## 2. 제약

- 🗣 confirmed **C1** — 이 기능은 지금 이 서버나 레포의 현황판이 아니라 devbrew 가 하네스로서 소비자에게 내주는 기능이다 ⟨S1⟩
- ☑ confirmed **C2** — 기반은 herdr 이고 HTML 은 꼭 만들지 않아도 된다 — 화면 자리는 열려 있다(herdr 패널 · Claude Code mod) ⟨S35⟩
- 🗣 confirmed **C3** — 현황과 산출물과 리뷰 배경을 한 자리로 모으고 길이 갈라지거나 빠지는 곳이 없게 통합한다 ⟨S1⟩
- ☑ confirmed **C4** — devbrew 전체가 herdr 를 필수로 하고 herdr 없이 도는 대체 경로는 걷어 낸다 ⟨S1⟩
- ☑ confirmed **C5** — 도표는 설계문서와 로드맵에 필수로 요구하고 도표를 그릴 때는 diagram-design 플러그인을 기본으로 쓴다 ⟨S1⟩
- ☑ confirmed **C6** — 배경을 더 보여 줄 리뷰는 문서 리뷰의 지적 처분 · 지휘자가 옮기는 질문 · 코드 리뷰 결과 · 승인과 머지 게이트 넷 전부다 ⟨S1⟩
- 🗣 confirmed **C7** — 갈래를 전부 하되 하나씩 순차로 하고 지휘를 꼭 나눠야 하면 사용자에게 알린다 ⟨S1⟩
- ☑ confirmed **C8** — 디자인과 UX 는 제대로 만든다는 품질 요구만 남기고 무엇을 가져다 쓸지는 설계가 근거를 보고 정한다 ⟨S1⟩
- ☑ confirmed **C9** — 리뷰의 답은 지금은 Claude Code 가 이미 가진 질문 창으로 받고 패널에서 받을지는 조사한 뒤 정한다 ⟨S1⟩
- ☑ confirmed **D10** — 자리별 모델과 추론 강도 표시를 이 일의 범위에 넣는다 ⟨S5⟩
- 🗣 confirmed **D11** — 방향은 보완으로 두되 화면 자리를 herdr 패널로 못박지 않고 Claude Code mod 의 화면도 열어 두며 레퍼런스를 반드시 찾는다 ⟨S6⟩
- ☑ confirmed **D12** — Paseo 와 Orca 는 레퍼런스로만 본다 ⟨S7⟩
- 🗣 confirmed **D13** — 찾은 레퍼런스는 결과물에 싣고 무엇 위에 지을지는 설계에서 고르며 그때 더 찾는다 ⟨S8⟩
- ☑ confirmed **D14** — 숨은 위험 열넷을 전부 싣는다 ⟨S9⟩
- ☑ confirmed **D15** — 리뷰어가 도는 것이 herdr 에서 보여야 하고 세션으로 옮길지는 하위 agent 가 herdr 에 보이는지 설계에서 확인한 뒤 사용자와 정한다 ⟨S33⟩
- ☑ confirmed **D16** — herdr-core(hc)는 필수이고 herdr 앱은 화면 자리와 함께 정한다 ⟨S11⟩
- ☑ confirmed **D17** — herdr 없이 쓰던 소비자는 진입에서 멈추고 설치를 안내받는다 ⟨S12⟩
- 🗣 confirmed **D18** — 가능하면 표준에 맞추고 무엇을 만들지와 UX 는 사용자와 깊게 잡되 모델이 먼저 생각을 낸다 ⟨S13⟩
- ☑ confirmed **D19** — 도표 요구는 설계문서 리뷰 프로필과 로드맵 템플릿에 둔다 ⟨S14⟩
- 🗣 confirmed **D20** — 설계와 로드맵은 사용자가 보는 것과 에이전트가 이해하는 것이 같아야 한다 ⟨S15⟩
- 🗣 confirmed **D21** — 그 같은 이해를 가장 잘 설명해 주는 것은 도표다 ⟨S16⟩
- ☑ confirmed **D22** — 있는 표준은 다 따른다 ⟨S17⟩
- 🗣 confirmed **D23** — 무엇을 만들지와 UX 는 설계 단계에서 깊게 잡고 레퍼런스에서 칸반 밖으로 더 가져올 부분을 목록으로 뽑는다 ⟨S18⟩
- 🗣 confirmed **D24** — 리뷰 배경은 전문이 아니라 상황을 이해할 핵심을 보이고 그 꼴의 예는 정할 것 · 추천 · 근거 · 위험이다 ⟨S19⟩
- 🗣 confirmed **D25** — 글을 아예 안 보겠다는 것이 아니다 ⟨S20⟩
- ☑ confirmed **D26** — 가져올 부분 서른둘과 본체 표시를 전부 싣고 설계에서 함께 고른다 ⟨S21⟩
- ☑ confirmed **D27** — 표준은 두 층으로 싣는다 — 일의 단계는 작업 도구의 공통 분류이고 에이전트 상태는 OSC 7501 이다 ⟨S22⟩
- ☑ confirmed **D28** — 빈 곳 조사의 사실은 열린 질문마다 근거로 싣고 결론은 설계에서 낸다 ⟨S24⟩
- ☑ confirmed **D29** — seed 의 전제 하나를 바로잡아 싣고 리뷰 넷 전부를 범위로 둔다 ⟨S25⟩
- ☑ confirmed **D30** — 이 일을 나누고 확정 뒤 로드맵 잡기로 간다 ⟨S27⟩
- ☑ confirmed **D31** — 산출물을 아티팩트로 올리는 길을 막지 않는다 ⟨S1⟩
- 🗣 confirmed **D32** — 지금 devbrew 하네스 안에서 herdr 쪽으로 옮기거나 마이그레이션할 것은 다 한다 ⟨S1⟩
- 🗣 confirmed **D33** — 일단 이미 있는 네이티브 기능을 쓴다 ⟨S1⟩
- ☑ confirmed **D34** — diagram-design 이 쓰는 HTML 은 도표의 원본 파일로 인정한다 ⟨S30⟩
- ☑ confirmed **D35** — 모델과 추론 강도는 설정값과 실제로 돈 값을 함께 보이고 다르면 표시한다 ⟨S32⟩
- ☑ confirmed **D36** — herdr 필수는 hc 가 깔려 있고 세션이 herdr 터미널 안에서 열렸다는 뜻이고 터미널 밖에서 연 세션도 진입에서 멈춘다 ⟨S34⟩
- 🗣 confirmed **D37** — 외부 것을 그대로 가져다 쓸지는 좀 더 생각해 본다 ⟨S1⟩
- ☑ confirmed **D38** — herdr 는 대시보드에 싣는 상태 데이터의 재료로도 쓴다 ⟨S1⟩
- 🗣 confirmed **D39** — 지금 현황을 먼저 파악하고 무엇을 어떻게 이을지 큰 그림부터 잡는다 ⟨S1⟩

✎ S1 의 「HTML 산출물이 생긴 뒤 md 를 정본으로 둘지」 는 방향을 herdr 쪽으로 틀면서 물음의 꼴이 바뀌었다 — 지금은 「화면이 무엇을 읽어 그리는가」 이고 OQ18 에 들어 있다.

✎ S6 의 「2」 는 방향 검토 질문의 둘째 선택지 「보완」 이다. S13 의 「3」 은 칸반 단위 질문의 셋째 「설계에서 정한다」, S18 의 「1」 은 「설계 단계에서」, S19 · S20 의 「3」 은 각각 「설계에서 함께 정한다」 이다. S8 의 「1」 은 레퍼런스를 싣는 길 질문의 첫째 선택지 「레퍼런스로 싣고 설계에서 고른다」 이다.

✎ 리뷰어를 세션으로 옮기기로 정해지면 설계가 풀 과제가 셋 생긴다 — 쓰기 금지(지금 띄우는 명령에는 도구 제한 인자가 없다. agent 정의로 시작한 세션은 그 정의의 도구만 받는 것을 본체가 비대화형에서 확인했다) · 판정의 독립(세션 담당자는 꼬리표 없는 말을 사용자의 지시로 따른다) · 결과 받기(세션의 결과는 파일이나 표준 출력으로 받아야 한다).

✎ 사용자는 먼저 「리뷰어도 세션으로 옮긴다」 를 골랐고(S10) brief 리뷰에서 「보이는지 확인 뒤 정함」 으로 다시 골랐다(S33). S10 의 라벨은 리뷰어만 말한다 — 품질 게이트 담당자가 여기 드는지는 그 확인 때 사용자에게 함께 묻는다. D15 앞부분의 「herdr 에서 보여야 한다」 는 S33 질문의 선택지 설명에 있던 글이고 라벨의 글자는 아니다.

✎ D36 의 뜻풀이(hc 가 깔려 있고 세션이 herdr 터미널 안에서 열렸다)와 「herdr 터미널에서 다시 열라」 는 안내는 S34 질문의 선택지 설명에 있던 글이다 — 라벨의 글자는 「터미널 밖 세션도 멈춤」 이다. 지금 레포 코드의 조건도 둘이다(RC2).

✎ D34 를 고른 질문의 선택지 설명에는 「화면에는 거기서 내보낸 SVG · PNG 를 싣는다」 가 함께 있었다 — 라벨에 없는 글이라 제약으로 올리지 않았다. 화면에 싣는 그림의 꼴은 화면 자리(OQ7)와 함께 설계에서 정한다.

✎ D38 은 「herdr 는 현황 패널을 띄우는 자리이자 대시보드에 싣는 상태 데이터의 재료, 둘 다로 쓴다」 는 고름(S1)의 뒤쪽이다. 앞쪽(패널을 띄우는 자리)은 S6 으로 열어 두었다(D11).

✎ D37 은 사용자가 C8 의 풀이를 고르면서 덧붙인 말 「1, 다만 그대로 가져다 쓸지는 좀더 생각해보자」(S1)다.

✎ C2 의 뒷부분 「화면 자리는 열려 있다(herdr 패널 · Claude Code mod)」 는 brief 리뷰 3라운드의 질문에서 사용자가 다시 고른 것이다(S35 — 라벨은 「herdr 패널도 열어 둔다」 이고 이 글은 그 선택지 설명에 있었다). 앞부분은 S1 의 「2, html 안만들어도 돼 herdr쪽으로 방향을 틀자」 와 S28 이다. 기반이 herdr 라는 것(상태 재료 · 세션 · 필수)은 그대로다.

✎ D33 의 「네이티브 기능」 에는 Claude Code mod 기능도 든다 — 사용자가 S6 에서 「Claude Code mod기능도 네이티브 기능에 포함이고 화면도 쓸 수 있어」 라고 했다.

✎ C2 · C9 · D31 · D34 의 글은 brief 리뷰 1라운드의 질문에서 사용자가 다시 고른 것이다(S28 · S29 · S30) — 「안 만들어도 돼」 는 금지가 아니고, 패널에서 답 받기는 범위 밖이 아니라 열려 있으며, 도표 도구가 쓰는 HTML 은 도표의 원본이다.

## 3. Open Questions

### 열린 질문 여섯 — 유추하지 말고 설계에서 사용자와 정한다

- OQ5: 살펴본 후보 가운데 어느 것 위에서 지을까, 새로 만들까 — 설계에서 사용자와 정한다. 유추 금지
  - 확인한 사실: 공개 갤러리와 Claude Code mod · Paseo · Orca 어디에도 로드맵 · 에픽 같은 devbrew 단위를 보이는 화면은 없다. 카드는 에이전트 상태이거나 다른 도구의 작업이다.
  - 확인한 사실: 가장 가까운 꼴은 CLI 가 낸 JSON 을 읽어 카드로 그리는 것이다(OpenSpec 패널 · xo Board). devbrew 는 에픽 단계를 JSON 으로 내는 명령이 이미 있다(RC6 · RC34).
  - 확인한 사실: 남이 만든 mod 는 권한 제한 없이 도는 코드다. 들이기 전에 모든 파일을 읽어야 하고 사용자 검토 뒤에만 쓴다. 지금까지 설치한 것은 없다 — 읽기만 했다.
  - 사용자 결정: 설계에서 고르고, 그때 더 찾는다(S8).
  - 사용자 원문: 「일단 네이티브 기능을 쓰고 길이 갈라지거나 한곳 없게 잘 통합 시키자」(S1) · 「Claude Code mod기능도 네이티브 기능에 포함이고 화면도 쓸 수 있어」(S6) — 이미 있는 네이티브 기능을 먼저 쓴다는 기준이다.
  - 사용자 원문(S1): 「1, 다만 그대로 가져다 쓸지는 좀더 생각해보자」 — 외부 것을 그대로 들일지는 사용자가 망설였다.
  - 설계에서 확인할 것: 여러 머신을 다룬다는 갤러리 mod(Dynamic Board 등)의 실제 코드가 다른 머신의 파일 읽기 · 명령 실행을 쓰는지와 다시 읽는 주기.
- OQ7: 화면 자리를 herdr 패널 · Claude Code 자체 mod 의 화면 · 둘 다 가운데 어디에 둘까 — 설계에서 사용자와 정한다. 유추 금지 → 근거 RC15 · RC36 · RC37
  - 사용자 결정(S35): herdr 패널 자체도 열려 있다 — 기반은 herdr 이고, 화면 자리는 herdr 패널 · Claude Code mod · 둘 다 가운데서 정한다. herdr 앱을 필수로 할지는 이 결정과 함께 정한다(D16).
  - 확인한 사실 — herdr 패널: HTML 과 CSS 로 화면을 짜지 못한다(CSS 없는 HTML 글과 마크다운은 그린다). 그림은 herdr 설정 폴더 아래 SVG · PNG 파일 경로로만 싣는다 — 글자열 SVG 와 Mermaid 를 바로 그리지는 않는다.
  - 확인한 사실 — herdr 패널: 앱이 있어야 한다. 앱은 Linux 에서 데스크톱 세션과 Vulkan 이 필요하고 Intel Mac 은 소스로 빌드해야 한다.
  - 확인한 사실 — herdr 패널: mod 는 머신을 골라 파일을 읽고(1 MiB 까지) 명령을 돌린다(기본 30초 · 상한 10분). 쓰기와 폴더 감시는 이 기계에서만 된다.
  - 확인한 사실 — Claude Code mod: 패널은 세션마다 그려지고 세션 사이 자료는 한 기계의 로컬 세션끼리만 나눈다. 스스로 연 패널은 터미널 폭 144열 이상에서만 보인다. 질문 창 위 요소는 터미널 12줄까지다(넘으면 요소 없이 질문 창만 뜬다).
  - 확인한 사실 — Claude Code mod: 터미널은 SVG 요소를 그리지 않고 PNG 이미지와 글자 격자를 그린다. 안정 단계 선언은 문서에서 찾지 못했다. mod 에 필요한 최소 판 요구는 레포에 없다(RC36).
  - 확인한 사실: 다른 서버에서 담당자를 띄우는 자리는 지금 지휘 지침이 다루지 않는다(RC15).
  - 본체가 사용자에게 한 약속: 설계에서 「화면 자리」 와 「자료를 읽는 자리」 를 나눠 여쭌다.
  - 설계에서 확인할 것: 회사 계정(Team · Enterprise)으로 로그인한 세션에서 관리자가 설치하지 않은 mod 의 훅이 돌지 않는지(조사 보고는 2.1.328 부터라 했고 본체는 원문을 읽지 못했다).
- OQ13: 칸반의 카드와 칸을 무엇으로 할까 — 설계에서 사용자와 정한다. 유추 금지 → 근거 RC4 · RC6 · RC7 · RC8 · RC9 · RC10 · RC11 · RC34 · RC63 · RC64 · RC65 · RC66 · RC67 · RC69 · RC70
  - 사용자 원문(S1): 「단위별로 잘 구분되어야 한다.」 · 「이을 단위 후보는 서버 · 레포 · 로드맵 · 에픽 · 태스크다.」 — 칸반은 단위별로 갈려 보여야 하고 사용자가 든 후보는 이 다섯이다. 서버와 레포는 아래 레포의 단위 줄에 없다.
  - 사용자 원문(S1): 「지금 현황을 먼저 파악하고, 무엇을 어떻게 이을지 큰 그림부터 잡자.」 — 단위를 어떻게 이을지 전체 그림을 먼저 잡는다.
  - 사용자 고름(S1): herdr 는 대시보드에 싣는 상태 데이터의 재료로도 쓴다.
  - 확인한 사실 — 표준 두 층(S22): 일의 단계는 작업 도구들이 「시작 전 · 하는 중 · 끝」 셋으로 같고 막힘은 상태가 아니라 따로 붙는 표시다. 에이전트의 상태는 OSC 7501 에서 막힘이 상태 값이고 까닭이 셋(권한 · 질문 · 인증)이다. 칸을 어느 축으로 세울지는 정하지 않았다.
  - 확인한 사실 — 레포의 단위: 로드맵 > 에픽(spec 하나) > 계획(PR 하나) > 태스크. 에픽 단계는 아홉(대기 · 준비 · 설계 중 · 계획 · 구현 중 · 구현 끝 · PR · 머지됨 · 끝남)이고 스크립트가 git 에서 계산해 JSON 으로 낸다. 그 JSON 은 에픽 단위다(RC66).
  - 확인한 사실 — 태스크: 태스크 단위 진행을 기계가 읽는 자리는 지금 없다. 계획의 체크박스는 아무도 읽지 않고, 구현 실행 기록은 git 밖이다(RC63 · RC64 · RC65 · RC67 · RC69 · RC70).
  - 확인한 사실 — herdr 쪽 단위: 머신 · space · tab. 상태는 터미널마다 하나이고 프로그램이 스스로 알린 값이다. Claude Code 는 2.1.295 부터 OSC 7501 을 제품 기능으로 내고 hc 는 그 기록을 번역 없이 넘긴다.
  - 본체의 추천이었던 「카드는 에픽, 칸은 에픽 단계」 는 정해지지 않았다 — 사용자가 설계에서 깊게 잡기로 했다(S13).
  - 설계에서 확인할 것: hc 가 터미널 하나 아래 여러 상태 기록(하위 agent · 배경 작업)을 실제로 싣는지. 싣는다면 「하위 agent 는 hc 목록에 보이지 않는다」 는 위험 K3 의 전제가 달라진다. 리뷰어를 세션으로 옮길지도 이 확인 뒤에 정한다(S33).
  - 설계에서 확인할 것: 태스크 단위 진행을 읽을 레포 밖 자료 — 구현 실행 기록의 꼴, Claude Code 의 할 일 목록 변화가 훅 · mod 사건 · OSC 7501 로 나오는지, 담당자 결과 파일이 git 에 실리는지.
- OQ17: 리뷰 넷의 배경을 어디에 보이는 쪽으로 잡을까 — 설계에서 사용자와 정한다. 유추 금지 → 근거 RC13 · RC14 · RC23 · RC50 · RC51 · RC52 · RC53 · RC54 · RC55 · RC56 · RC57 · RC58 · RC59 · RC60 · RC61 · RC62
  - 사용자 원문(S19): 「일단 전문을 보고싶지 않아 나는 핵심을 보고싶다했어 상황을 이해할 수 있게 내가 예시를 줄게 이렇게 하면 구조적으로 내가 선택하는데 잘못된 선택할 문제 없을까? -> 정할 것, 추천, 근거, 위험」 — 네 칸은 사용자가 예로 준 꼴이고, 이 꼴이면 잘못 고를 문제가 없겠느냐는 물음이다. 그 물음에는 아직 답하지 않았다 — 네 칸으로 충분한지는 설계에서 따진다.
  - 사용자 원문(S1): 「지금은 리뷰를 AskUserQuestion 으로 짧게 설명하고 끝난다. 별도 모드를 두어 배경을 더 보여 줄 수 없을까. 여기도 도표로.」 — 리뷰 배경에도 도표를 바란다. 뒤의 답에 이 요구를 거둔 말은 없다.
  - 사용자 결정(S1 · S29): 답은 지금은 질문 창으로 받는다. 패널에서 받을지는 열려 있다 — 조사한 뒤 정한다.
  - 확인한 사실 — 문서 리뷰: 넷 가운데 이것만 칸이 갈린 전문 파일이 있다. 지적마다 요약 · 그대로 두면 · 고치면 · 근거 · 자리로 갈린다. 「정할 것 · 추천 · 위험」 이라는 이름의 칸은 없다(RC50 · RC51 · RC52 · RC53 · RC54 · RC55).
  - 확인한 사실 — 옮긴 질문: 옮김 기록 파일이 남지만 고정 칸이 없고 모델이 읽는 글이다(RC57 · RC58).
  - 확인한 사실 — 코드 리뷰: 결과 파일은 고정 제목 구역(판정 · 범위 · 지적 · 고칠 목록)이다(RC59).
  - 확인한 사실 — 승인과 머지: 지휘자가 기록에서 모아 보이는 글이고 그 글을 파일로 쓰는 규칙은 없다(RC61).
  - 확인한 사실: 질문의 추천 표시는 시험이 고정하지만 배경의 구조는 고정하지 않는다(RC13 · RC56).
  - 본체의 추천이었던 「답하는 자리에 요약, 전문은 패널」 은 사용자가 바란 것이 아니다 — 사용자는 전문을 보고 싶지 않다고 했다(S19).
  - 설계에서 확인할 것: 코드 리뷰의 머지 앞 상태 문장 하나(RC60 — 본체가 그 파일에서 찾지 못했다)와 지적 목록 파일의 키 · 옮김 기록의 구역 제목.
- OQ18: 사용자가 보는 것과 에이전트가 읽는 것(설계 · 로드맵)을 어떻게 같게 할까 — 설계에서 사용자와 정한다. 유추 금지 → 근거 RC8 · RC68 · RC71
  - 사용자 원문: 「내가 보는 것과 에이전트가 이해하는게 같아야해 설계나 로드맵이」(S15) · 「그거를 가장 잘 설명해주는게 도표라고 생각하고」(S16) · 「내가 글을 아에 안보겠다는게 아니야」(S20).
  - 사용자 원문(S1): 「에픽 설계: 지금은 멋대로 설계되는 경우가 있다.」 · 로드맵은 「한눈에 보여야 하고 도표로도 설명되어야 한다. 그 밖에 무엇을 더 보여 줘야 할지도 정해야 한다.」 — 로드맵에 도표 말고 무엇을 더 보일지는 정해지지 않았다. 설계에서 사용자와 정한다.
  - 사용자 원문(S1): 「들어갈 자리 (예시이고, 이 밖에도 많다)」 — 로드맵과 에픽 설계는 사용자가 든 예이고 들어갈 자리는 더 있다. 어느 자리가 더 있는지는 설계에서 찾아 사용자에게 묻는다.
  - 사용자 고름(S1): 「HTML 산출물이 생긴 뒤 md 를 정본으로 둘지 사람용 글을 줄일지는 아직 정하지 않았고, 조사 뒤 근거를 보고 정한다.」 — 화면이 무엇을 읽어 그리는지(정본을 무엇으로 둘지)는 사용자가 미뤄 둔 결정이다. 본체의 추천대로 정하지 않는다.
  - 확인한 사실: 도표를 요구하는 자리는 지금 레포에 없다(RC12). 둘 자리는 정해졌다(S14 — 설계문서 리뷰 프로필과 로드맵 템플릿).
  - 사용자 결정(S30): diagram-design 이 쓰는 HTML 은 도표의 원본 파일로 인정한다. 화면에 싣는 그림의 꼴은 화면 자리(OQ7)와 함께 정한다.
  - 확인한 사실: diagram-design 은 SVG 내보내기가 Playwright 없이 되고 PNG 는 Playwright 가 필요하다. herdr 패널은 파일 경로의 SVG · PNG 를, Claude Code 터미널은 PNG 를 그린다.
  - 확인한 사실: 갤러리의 herdr-md 는 에이전트가 문서의 블록을 강조하고 메모를 달고 사용자가 고른 블록을 읽는 CLI 를 가진다 — 「같은 것을 본다」 에 닿는 사례다.
  - 확인한 사실: 에픽 단계는 git 트리에서 계산돼 푸시된 것은 다른 기계에서도 같지만, 번호 기록 같은 기계 상태는 그 기계에만 있다(RC8 · RC71). 구현 실행 기록의 거울 폴더는 레포 밖이다(RC68).
  - 본체의 추천이었던 「정본 하나에서 화면을 그린다」 를 도표가 글을 대신한다는 뜻으로 읽으면 안 된다(S20).
- OQ22: 실제로 돈 모델 · 추론 강도를 어디서 읽어 설정값과 견줄까 — 설계에서 사용자와 정한다. 유추 금지 → 근거 RC37 · RC39 · RC40 · RC41 · RC42 · RC43 · RC44 · RC45 · RC46 · RC47 · RC48 · RC49
  - 사용자 결정(S32): 설정값과 실제로 돈 값을 함께 보이고 다르면 표시한다 — 옆 세션이 전한 요구이고 brief 리뷰에서 맞는 목표라고 확인했다.
  - 확인한 사실 — 문서에 있는 길: Claude Code mod 의 요청 사건이 「답한 모델」 을 싣는다(하위 agent 의 요청 포함). mod 의 형 정의는 요청이 실은 추론 강도 칸을 둔다.
  - 확인한 사실 — 훅: 공통 입력에 추론 강도가 있고(모델이 그 수준을 받지 않으면 실제로 돈 수준이 온다) 모델은 세션 시작 훅과 모델 전환 훅으로만 따라간다.
  - 확인한 사실 — 세션 기록 파일: 문서가 내부 형식이라 직접 읽지 말라고 적는다. 옆 세션이 후보로 든 길이다. 상태줄의 추론 강도는 세션에 정한 수준이지 skill · 하위 agent 가 정한 수준이 아니다.
  - 확인한 사실 — 레포: 넘긴 모델 · 추론 강도를 적는 곳도, 실제 값을 읽는 코드도 없다(RC41 · RC42 · RC43 · RC44 · RC46).
  - 확인한 사실 — 설정값 쪽: 옆 일(모델 설정)이 main 에 머지됐다. 설정 파일은 두 자리(Claude Code 설정 폴더의 `devbrew.md` · 레포의 `.devbrew.md` — 레포 쪽은 머지 뒤 반영)이고 등급마다 `<모델> <강도>` 와 값의 출처를 내는 명령이 있다(RC39 · RC40 · RC45). 그 설계문서는 키 수를 한 곳에서 열, 다른 곳에서 아홉이라 적는다.
  - 설계에서 확인할 것: mod 없이 플러그인 훅만으로 실제 모델을 따라갈 수 있는지(모델 전환 훅의 입력 · 대체 모델로 바뀔 때 그 훅이 도는지).
  - 설계에서 확인할 것: 헤드리스 결과의 모델별 사용량이 하위 agent 까지 싣는지 · main 판 지휘 지침이 추론 강도를 넘기고 넘긴 값을 기록하는지.

### 해결한 결정

- OQ1 [해결 ⟨S2⟩]: herdr 공개 갤러리의 칸반 · 보드 mod 후보를 어떻게 다룰까 — 해결: 후보부터 살펴봤다 — devbrew 단위를 보이는 보드는 없었다
- OQ2 [해결 ⟨S33⟩]: herdr 필수로 바꿀 때 하위 agent 로 도는 일을 어디까지 세션으로 옮길까 — 해결: 먼저 고른 「리뷰어도 세션으로 옮긴다」(S10)를 brief 리뷰에서 바꿨다(S33). 정해진 것은 「리뷰어가 도는 것이 herdr 에서 보여야 한다」 는 요구까지다. 세션으로 옮길지는 아직 정하지 않았다 — 하위 agent 가 herdr 에 따로 보이는지 설계에서 확인한 뒤 사용자와 정한다(위 열린 질문의 「설계에서 확인할 것」 에 실었다) — 옮기기로 하면 쓰기 금지 · 판정의 독립 · 결과 받기 셋을 설계가 푼다 → 근거 RC2 · RC19 · RC23 · RC24 · RC25 · RC29 · RC33
- OQ3 [해결 ⟨S4⟩]: 레포에서 확인한 사실을 결과물의 근거로 실을까 — 해결: 싣는다
- OQ4 [해결 ⟨S5⟩]: 옆 세션이 전한 모델 · 추론 강도 표시 요구를 이 일의 범위에 넣을까 — 해결: 범위에 넣는다 → 근거 RC26 · RC27
- OQ6 [해결 ⟨S6⟩]: 화면을 herdr 패널 한 자리에 모으고 devbrew 전체를 herdr 필수로 하는 방향을 유지할까 · 보완할까 · 전환할까 · 보류할까 — 해결: 보완 — 화면 자리를 herdr 패널로 못박지 않고 Claude Code mod 의 화면도 열어 둔다. 본체가 보완 걸음으로 낸 셋(herdr mod 정본을 플러그인 안에 두고 깔고 갱신하기 · 하위 agent 기록 · hc 판 확인)은 herdr mod 위에 짓기로 정해질 때의 후보이고 정해진 것이 아니다 — 어디 위에 지을지는 OQ5 · OQ7 에서 정한다 → 근거 RC28 · RC35
- OQ8 [해결 ⟨S7⟩]: 「파세오나 오르카의 경우는 안하는 쪽인데 이쪽에도 커뮤니티가 있으니까」 를 어떻게 읽을까 — 해결: Paseo 와 Orca 는 레퍼런스로만 본다
- OQ9 [해결 ⟨S8⟩]: 찾은 레퍼런스를 결과물에 어떻게 실을까 — 해결: 레퍼런스로 싣고 설계에서 고르며 그때 더 찾는다
- OQ10 [해결 ⟨S9⟩]: 숨은 위험 열넷을 결과물에 어떻게 실을까 — 해결: 전부 싣는다
- OQ11 [해결 ⟨S11⟩]: 「herdr 필수」 는 코어(hc)까지인가 앱까지인가 — 해결: 코어는 필수이고 앱은 화면 자리와 함께 정한다. 「필수」 는 hc 가 깔려 있고 세션이 herdr 터미널 안에서 열렸다는 뜻이다(S34) → 근거 RC1 · RC22 · RC31 · RC38
- OQ12 [해결 ⟨S12⟩]: herdr 없이 쓰던 소비자는 어떻게 넘어가게 할까 — 해결: 진입에서 멈추고 설치를 안내한다. 터미널 밖에서 연 세션도 멈추고 「herdr 터미널에서 다시 열라」 고 안내한다(S34) → 근거 RC1 · RC2 · RC3 · RC5 · RC20 · RC21 · RC30 · RC32
- OQ14 [해결 ⟨S14⟩]: 도표 요구를 어디에 둘까 — 해결: 설계문서 리뷰 프로필과 로드맵 템플릿에 둔다 → 근거 RC12 · RC16
- OQ15 [해결 ⟨S17⟩]: S13 의 「표준에 맞게」 는 무엇의 표준을 가리키나 — 해결: 있는 표준은 다 따른다
- OQ16 [해결 ⟨S18⟩]: 무엇을 만들지와 UX 를 깊게 잡는 일을 어느 단계에서 할까 — 해결: 설계 단계에서 — 본체가 먼저 생각을 내고 사용자와 함께 잡는다
- OQ19 [해결 ⟨S21⟩]: 레퍼런스에서 가져올 부분 목록을 결과물에 어떻게 실을까 — 해결: 서른둘과 본체 표시를 전부 싣고 설계에서 함께 고른다
- OQ20 [해결 ⟨S22⟩]: 표준 · 관례 조사 결과를 결과물에 어떻게 읽어 실을까 — 해결: 두 층으로 싣는다 — 일의 단계는 작업 도구의 공통 분류, 에이전트 상태는 OSC 7501. 칸을 어느 축으로 세울지는 설계에서
- OQ21 [해결 ⟨S23⟩]: 열린 질문 목록에 빠진 것이 없는가 — 해결: 이대로 닫는다 — 설계로 넘길 열린 질문은 여섯이다
- OQ23 [해결 ⟨S24⟩]: 빈 곳 조사에서 확인한 사실을 결과물에 어떻게 실을까 — 해결: 열린 질문마다 근거로 싣고 결론은 설계에서 낸다
- OQ24 [해결 ⟨S25⟩]: seed 의 전제 「질문 밖 배경은 전문 md 경로 한 줄」 을 어떻게 할까 — 해결: 바로잡아 싣는다 — 리뷰 넷 전부가 범위로 남는다
- OQ25 [해결 ⟨S26⟩]: 되풀이된 빈 곳을 어떻게 할까 — 해결: 여기까지를 충분하다고 보고 끝낸다 — 빈 곳 일곱은 설계에서 확인할 것으로 싣는다

## 4. External Landscape

### 바탕이 될 수 있는 것

- herdr 앱의 mod(패널) — 앱 안에서 도는 JavaScript 로 터미널 옆 칸에 화면을 그린다. 문서가 예로 「a markdown viewer, a board, a git panel」 을 든다 «herdr-app-readme» «herdr-agents-md» — [취함] — 사용자가 정한 기반이고 화면 자리의 첫 후보다 (1차 · 확인 2026-12-06) [→ OQ7 · OQ5]
  - 공식인가: herdr 가 낸 앱의 기본 확장 길이다.
  - 널리 쓰임과 재는 단위: 공개 갤러리가 있다. 재는 단위는 GitHub 별뿐이고 설치 수 표시는 없다. 갤러리 전체 수는 확인 못 함(조사 보고가 576 과 1503 으로 갈린다).
  - 유지: 앱 변경 기록의 맨 위는 0.1.20(2026-12-03)이다. 앱은 배경에서 새 판을 받아 다시 열 때 바뀐다.
  - 안정 단계: 0.x 다. mod API 의 안정 선언은 찾지 못했다.
  - 실행하고 닿는 것과 알려진 보안 문제: mod 는 권한 제한 없이 돈다 — 프로그램 실행 · 주소 받기 · 파일 읽기를 묻지 않고 하고, 연결된 머신에서도 프로그램을 돌린다. 앱은 쓰임 자료 보내기가 기본으로 켜져 있다.
  - 라이선스와 의무: 앱 · herdr-core 는 Apache-2.0. 개별 mod 는 각자다.
- herdr-core(`hc`) — 터미널 · 에이전트 상태를 기계가 읽는 꼴로 낸다(목록 JSON · 바뀔 때마다 JSON 한 줄 · 스키마). 세션 담당자 길은 코어만 있으면 돈다 «herdr-core» «hc-local» — [취함] — 필수로 정한 층이고 상태 자료의 재료다 (1차 · 확인 2026-12-07) [→ OQ13]
  - 공식인가: herdr 가 낸 코어다.
  - 널리 쓰임과 재는 단위: 확인 못 함.
  - 유지: 이 기계에 깔린 판은 0.1.23 이고 레포에 적힌 판은 0.1.21 이다.
  - 안정 단계: 0.x 다.
  - 실행하고 닿는 것과 알려진 보안 문제: 다른 프로그램이 터미널에 글을 보낼 수 있다 — 리더 터미널에 넣은 답이 사람 답과 갈리지 않는다(위험 K7).
  - 라이선스와 의무: Apache-2.0.
- Claude Code 의 자체 mod — 플러그인으로 배포되고 패널 · 프롬프트 위 띠 · 질문 창 위 요소 · 하위 agent 줄을 그리며 훅으로 사건을 받는다 «cc-mods-overview» «cc-mods-reference» «cc-mods-interface» — [중립] — 사용자가 화면 자리 후보로 열어 두었다(S6). 쓸지는 설계에서 정한다 (1차 · 확인 2026-12-06) [→ OQ7 · OQ5]
  - 공식인가: Anthropic 문서에 있는 플러그인 기능이다.
  - 널리 쓰임과 재는 단위: 공식 집계는 확인 못 함. 커뮤니티 mod 의 GitHub 별은 0–385 다.
  - 유지: 2.1.333–2.1.337 에 기능이 계속 더해졌다(조사 보고 — 변경 기록 일부만 읽음).
  - 안정 단계: 선언을 문서에서 찾지 못했다.
  - 실행하고 닿는 것과 알려진 보안 문제: 샌드박스 밖에서 돈다. 사용자가 친 것처럼 프롬프트를 내고 도구 호출을 미리 승인할 수 있다.
  - 라이선스와 의무: 공식 예제 저장소는 Apache-2.0 이고 「without support」 다.
- Paseo — 데스크톱 · 모바일 · 웹 · CLI 와 상주 daemon. 옆줄이 작업 폴더를 「Ready to review · Working · Done」 으로 묶고 플러그인이 화면 · 옆줄 · 패널을 더한다 «paseo» — [중립] — 레퍼런스로만 본다(S7) (1차 · 확인 2026-12-06) [→ OQ5]
  - 공식인가: 개발자 개인이나 소수 팀으로 보인다(후원 회사는 확인 못 함).
  - 널리 쓰임과 재는 단위: GitHub 별 27,173 · 플러그인 809개(사이트 표기).
  - 유지: 0.19.2(2026-12-05).
  - 안정 단계: 0.x 다. 안정 공지는 없다.
  - 실행하고 닿는 것과 알려진 보안 문제: 플러그인은 daemon 에서 돈다(「install only code you trust」). 쓰임 자료를 보내지 않는다고 밝힌다.
  - 라이선스와 의무: README 와 사이트는 Apache-2.0 이고 GitHub 라이선스 칸은 비어 있다 — 어긋난다.
- Orca — 데스크톱과 모바일. 「Needs you」 구획이 있고 GitHub · Linear 작업 목록에서 작업 폴더를 시작한다. 플러그인 갤러리가 있다 «orca» — [중립] — 레퍼런스로만 본다(S7) (1차 · 확인 2026-12-06) [→ OQ5]
  - 공식인가: stablyai 계정이다(회사인지는 확인 못 함).
  - 널리 쓰임과 재는 단위: GitHub 별 157,867(수치가 커서 조사 보고는 불확실로 표시했고 본체가 GitHub API 로 같은 값을 봤다). 갤러리는 설치 수를 적는다.
  - 유지: 1.4.291 · 마지막 push 2026-12-05.
  - 안정 단계: 1.x 다.
  - 실행하고 닿는 것과 알려진 보안 문제: 확인 못 함.
  - 라이선스와 의무: MIT.
- Vibe Kanban — 카드가 사용자가 정의한 작업이던 칸반(To Do · In Progress · Done) «vibe-kanban» — [피함] — 종료 공지를 냈다. 작업 단위 칸반의 선례로만 본다 (2차 · 확인 2026-12-06) [→ OQ13]

### herdr 공개 갤러리의 보드 · 대시보드

- 공식 Board 예제 — 에이전트 카드 넷 칸(Needs you · Working · Done · Idle), 카드 누름은 그 터미널로 가기뿐이고 끌기 · 만들기 · 거르기는 없다 «herdr-board-example» — [중립] — 칸의 관례를 보이지만 카드가 에이전트이지 devbrew 단위가 아니다 (1차 · 확인 2026-12-06) [→ OQ5 · OQ13]
  - 여섯 칸: 공식 예제 · 별 39 · 지원 판을 적지 않고 「rough edges」 가 있을 수 있다고 한다 · 바깥 프로그램 없이 herdr 자료만 읽는다 · Apache-2.0.
- OpenSpec 패널(AshMcConnell) — 저장소의 변경 폴더를 작업 폴더별로 읽어 변경마다 진행 막대 · 완료/전체 작업 · 상태 칩을 보이고 제안 · 설계 · 작업 목록 · spec 을 연다 «herdr-openspec» — [취함] — devbrew 의 로드맵 > 에픽 > 설계 · 계획과 가장 가까운 꼴이다 (1차 · 확인 2026-12-06) [→ OQ5 · OQ13]
  - 여섯 칸: 개인 저장소 · 별 5 · push 2026-12-01 · 안정 단계 확인 못 함 · 파일 읽기와 git · CLI 실행, 15초마다 다시 읽고 작업 체크박스를 파일에 되쓴다 · MIT.
- Board(jkuepker) — 별도 CLI 의 상태 파일과 JSON 을 읽어 「NEEDS YOU · WORKING · READY TO LAND · DONE」 과 「NEXT MOVE」 를 그린다 «herdr-xo-board» — [취함] — CLI 가 낸 JSON 을 카드로 그리는 짓는 방식의 예다 (1차 · 확인 2026-12-06) [→ OQ5]
  - 여섯 칸: 개인 저장소 · 갤러리 별 10 · 유지 · 안정 단계 · 라이선스는 확인 못 함 · 카드 동작이 바깥에 쓴다(보관 · 머지 · PR 올리기).
- Kanban(dougcunha) — 에이전트 카드를 상태 칸에 놓고(Waiting 칸은 Claude Code 하위 agent · 셸 대기) 카드에 git 브랜치 · 폴더 · 나이를 싣는다 «herdr-kanban-dougcunha» — [중립] — 카드에 실을 정보의 예다. Waiting 칸은 Claude Code 세션 기록 파일을 읽는다 (1차 · 확인 2026-12-06) [→ OQ13]
- Agent Board(JacobAtchley) — 칸 순서가 Needs you 먼저이고 막히면 질문을 카드에 싣고 마지막 말을 터미널에서 읽어 온다 «herdr-agent-board-jacob» — [중립] — 「내 차례」 를 앞에 두는 예다. 별 1 · MIT (1차 · 확인 2026-12-06) [→ OQ13]
- Agent Board(Jameson13B) — 넷 칸과 머신 거르기 «herdr-agent-board-jameson» — [중립] — 머신으로 거르는 예다. 라이선스 표기 없음 (1차 · 확인 2026-12-06) [→ OQ13]
- Herdboard(TJbarros) — 모든 space 의 에이전트 카드에 브랜치 · 상태 시간 · 막힌 질문 · 작업 폴더 변경 수를 싣고 카드에서 Yes/No 로 답한다 «herdr-herdboard» — [중립] — 카드에서 바로 답하기의 예다. 사용자는 답을 일단 질문 창으로 받기로 했다 (1차 · 확인 2026-12-06) [→ OQ13 · OQ17]
- Dynamic Board(Isitea) — 에이전트 칸반과 파일 · 변경 · git 패널. 원격 머신의 space 폴더에서도 git 을 읽는다고 적는다 «herdr-dynamic-board» — [중립] — 여러 머신을 다루는 예다. 실제 코드는 읽지 않았다 (1차 · 확인 2026-12-06) [→ OQ7 · OQ5]
- Mission Control(CiprianSpiridon) — Jira · GitHub · GitLab 의 이슈와 PR 을 To do · In progress · Done 으로 묶고 트래커는 읽기만 한다 «herdr-mission-control» — [중립] — 바깥 작업 목록에서 일을 시작하는 예다 (1차 · 확인 2026-12-06) [→ OQ13]
- Cockpit(quaresc) — 보드가 아니라 에이전트별 티켓 · PR · CI · 배포 추적 패널 «herdr-cockpit» — [중립] — 별 72 · MIT. 바깥 서비스에 닿는 범위가 넓다 (1차 · 확인 2026-12-06) [→ OQ5]
- Triage(sgomez) — 막힌 에이전트가 맨 위, 오래 기다린 순으로 서는 목록과 CI 를 포함한 PR 패널 «herdr-triage» — [중립] — 오래 기다린 순 줄 세우기의 예다. 저장소 README 는 읽지 못했다 (1차 · 확인 2026-12-06) [→ OQ13]
- Control Tower(lcalmsky) · The Crew Board(vib-z) — 에이전트 상태를 활주로 · 테마로 보이는 레이아웃들 «herdr-control-tower» «herdr-crew-board» — [중립] — 꾸밈의 예다. 자료원과 라이선스는 읽지 못했다 (1차 · 확인 2026-12-06) [→ OQ5]
- Tasks(mbaljeetsingh) — GitHub Projects 보드의 카드를 옆 패널에 보이고 상태줄에 요금제 사용량을 보인다 «herdr-tasks» — [피함] — 사용량은 문서화 안 된 자리와 로컬 인증 파일을 읽는다. 위험이 크다 (1차 · 확인 2026-12-06) [→ OQ5]
- SDD-Focused(josedugu) — 프로젝트의 마크다운 spec 파일을 상태별로 나열하고 배정된 에이전트의 상태를 붙인다 «herdr-sdd-focused» — [중립] — spec 파일을 카드로 삼는 예다. 상세는 읽지 못했다 (1차 · 확인 2026-12-06) [→ OQ13]
- 갤러리 개괄 — herdr.dev 는 mod 를 검토하지 않는다고 적는다. 공개 저장소에 주제를 달면 올라온다 «herdr-mods-gallery» — [중립] — 갤러리에서 가져온 것은 설치하는 쪽이 파일을 읽어야 한다 (1차 · 확인 2026-12-06) [→ OQ5]

### 문서와 도표를 보이는 것

- herdr-md(ryanthedev) — 마크다운 보기. 표 · 할 일 · 수식 · Mermaid 울타리 · 이미지 · 목차 · 검색을 그리고, 에이전트가 쓰는 CLI 로 블록 강조 · 메모 · 사용자가 고른 블록 읽기를 한다 «herdr-md» — [취함] — 산출물 보기와 「같은 이해」 에 닿는 사례다 (1차 · 확인 2026-12-06) [→ OQ18 · OQ5]
  - 여섯 칸: 개인 저장소 · 별 19 · 갤러리 갱신 11월 21일 · macOS 에서만 만들고 시험했다고 한다 · node · ffmpeg 등 바깥 프로그램을 돌린다 · MIT.
- File Preview(bborrero14) — 파일 트리와 미리보기. Mermaid 울타리를 mermaid-cli 로 PNG 로 만들어 캐시한다 «herdr-file-preview» — [중립] — herdr 패널에서 도표를 그림으로 싣는 길의 예다. 별 2 · MIT (1차 · 확인 2026-12-06) [→ OQ18]
- Markdown panel(jlopezlira) · Markdown Reader(kissmikijr) · Markdown Browser(ohneda) — 마크다운을 옆 패널에 그리고 에이전트가 쓰는 대로 따라 그린다(Reader 는 5초마다 확인) «herdr-markdown-panel» «herdr-markdown-reader» «herdr-markdown-browser» — [중립] — 산출물을 그 일을 한 에이전트 옆에 보이는 예다 (1차 · 확인 2026-12-06) [→ OQ5]
- herdr 설치본의 형 정의 — 글 보기 요소는 HTML 과 마크다운을 받고 「CSS in HTML is not supported」 라 적는다. 다른 머신의 글 읽기는 1 MiB 까지다 «herdr-dts-local» — [취함] — 패널이 그릴 수 있는 것과 다른 머신에서 읽을 수 있는 것의 근거다 (1차 · 확인 2026-12-07) [→ OQ7]
- diagram-design 의 README — SVG 내보내기는 Playwright 없이 되고 PNG 는 Playwright 가 필요하다 «diagram-design-readme» — [취함] — 도표를 어느 화면이 어떤 꼴로 받을 수 있는지의 근거다 (1차 · 확인 2026-12-06) [→ OQ18]

### Claude Code mod 의 예

- 공식 예제 셋 — 프롬프트 위 띠에 컨텍스트 창 예보(token-weather) · 위험한 명령 앞에서 바뀔 것을 보이기(blast-radius) · 마지막 턴의 파일 편집을 한 건씩 다시 보기(replay-theater) «cc-mods-examples» — [중립] — blast-radius 는 사용자의 「정할 것 · 추천 · 근거 · 위험」 과 꼴이 닿는다. 하위 agent 줄이나 질문 창 위 요소를 그리는 공식 예제는 없다 (1차 · 확인 2026-12-06) [→ OQ17 · OQ7]
- claude-flightdeck — 한 세션의 에이전트 · 비용 · 권한 판정 현황판. 파일을 읽고 쓰지 않으며 세션과 함께 끝난다 «cc-flightdeck» — [중립] — 한 세션 범위의 현황판 예다. 별 385 · MIT (1차 · 확인 2026-12-06) [→ OQ7]
- claude-agent-tree — 하위 agent 를 트리로 그리고 모델 · effort · 토큰 · 도구 · 시간 · 답 첫 줄을 싣는다 «cc-agent-tree» — [중립] — 하위 agent 와 모델 · 추론 강도를 보이는 예다. 로컬 서버를 띄우고 승인하면 스스로 갱신한다. 별 10 · MIT (1차 · 확인 2026-12-06) [→ OQ22 · OQ13]
- mission-control — 세션마다 심박 파일을 쓰고 한 패널이 모아 읽어 한 머신의 여러 세션을 카드로 보인다 «cc-mission-control» — [중립] — Claude Code mod 로 여러 세션을 한 화면에 보인 실제 예다. 다른 머신의 예는 찾지 못했다 (1차 · 확인 2026-12-06) [→ OQ7 · OQ13]
- open-effort 류 — 프롬프트 위 띠에 지금 모델과 effort 를 보인다 «cc-open-effort» — [중립] — 모델 · 추론 강도를 띠로 보이는 예다. README 원문은 읽지 못했다 (2차 · 확인 2026-12-06) [→ OQ22]
- claude-mermaid-preview — 패널에 마크다운과 Mermaid 그림을 보인다. 단추는 Desktop 과 VS Code 에서만 보이고 터미널은 명령만 된다 «cc-mermaid-preview» — [중립] — Claude Code 쪽 도표 보기의 예다. 별 0 · 라이선스 없음 (1차 · 확인 2026-12-06) [→ OQ18]
- better-ask-picker — 자체 질문 도구와 패널로 선택지와 배경을 한 화면에 보인다 «cc-better-ask-picker» — [중립] — 질문 배경을 넓히는 예다. README 는 확인하지 못했다. 네이티브 질문 창 위에 요소를 얹는 길은 공식 문서에만 있다 (2차 · 확인 2026-12-06) [→ OQ17]

### 표준과 관례

- OSC 7501(Program Status Protocol) 개정 0.4 — 상태 다섯(idle · working · done · blocked · error), 막힘의 까닭 셋(permission · question · auth) «osc7501» — [취함] — 에이전트 상태 층의 표준이다(S22). 그 문서는 스스로를 표준이라 부르지 않고 저자를 적지 않는다 (1차 · 확인 2026-12-07) [→ OQ13]
- herdr 앱은 OSC 7501 로 상태를 받는다 — 「Agents that support OSC 7501, an open status protocol, also show whether they're working, done or need you.」 herdr 안의 tmux 에서는 알릴 수 없다 «herdr-faq» — [취함] — herdr 를 기반으로 하면 이 규격이 상태의 통로다 (1차 · 확인 2026-12-07) [→ OQ13]
- Claude Code 는 2.1.295 부터 OSC 7501 을 낸다. 2.1.326 에 배경 명령 · 감시 · MCP 작업이 목록에 실리게 고쳤다 «cc-changelog» — [취함] — 옛 판에서는 상태가 오지 않는다(위험 K11) (1차 · 확인 2026-12-07) [→ OQ13]
- hc 는 7501 기록을 번역 없이 넘긴다 — 「One 7501 record. Words are the program's own; nothing is translated.」 · 「Other 7501 records by id」 «hc-local» — [취함] — 한 터미널 아래 여러 기록을 실제로 싣는지는 설계에서 확인한다 (1차 · 확인 2026-12-07) [→ OQ13]
- Jira 의 상태는 셋 가운데 하나에 든다(To do · In progress · Done) «jira-status-category» — [취함] — 일의 단계 층의 공통 분류다(S22) (1차 · 확인 2026-12-07) [→ OQ13]
- Jira 의 깃발은 상태가 아니라 따로 붙는 표시다 «jira-flag» — [중립] — 막힘을 칸이 아니라 표시로 두는 근거다. 원문이 아니라 페이지 요약으로만 받았다 (2차 · 확인 2026-12-07) [→ OQ13]
- Azure Boards 의 상태 분류 표는 다섯(Proposed · In Progress · Resolved · Completed · Removed)이다 «azure-state-categories» — [중립] — 같은 페이지의 본문은 넷만 든다 (1차 · 확인 2026-12-07) [→ OQ13]
- Kanban Guide 2025-05 — 워크플로 정의의 요소 여섯과 꼭 재는 지표 넷(WIP · Throughput · Work Item Age · Cycle Time). 「There are no specific guidelines for how a visualization should look.」 «kanban-guide» — [취함] — 화면의 꼴은 표준이 정하지 않는다. 정의와 지표가 따를 것이다 (1차 · 확인 2026-12-07) [→ OQ13]
- Agent Client Protocol — 계획 항목의 상태는 pending · in_progress · completed 이고 도구 호출에는 failed 가 더 있다 «acp» — [중립] — 레포의 에픽 상태 세 값과 낱말이 같다 (1차 · 확인 2026-12-07) [→ OQ13]
- GFM 의 할 일 목록 — 값은 미완 · 완료 둘뿐이다 «gfm-task-list» — [중립] — 계획의 체크박스가 이 꼴이다. 본체가 다시 읽지 않았다 (2차 · 확인 2026-12-06) [→ OQ13]

### 실제로 돈 모델 · 추론 강도를 읽는 길

- mod 의 요청 사건 — 「`result.usage` holds the token counts the Claude API reports for a request, plus the `model` that answered」. 하위 agent 의 요청에도 돈다 «cc-mods-events» — [취함] — 문서가 「답한 모델」 이라고 적은 자리다 (1차 · 확인 2026-12-07) [→ OQ22]
- mod 의 형 정의 — 「The model that answered, as the step's `usage.model` has it.」 · 「The effort it carried; absent where none was sent.」 «cc-mods-types» — [취함] — 요청이 실은 추론 강도를 읽는 자리다 (1차 · 확인 2026-12-07) [→ OQ22]
- 훅 — 공통 입력의 `effort` 는 skill · 하위 agent 가 정한 수준을 포함하고 「If the model doesn't support your level, `level` is the level that ran.」 모델은 「Only `SessionStart` hooks can receive a `model` field」 이고 모델 전환 훅으로 따라간다 «cc-hooks» — [중립] — mod 없이 가는 길의 후보다. 모델 쪽이 다 보이는지는 확인하지 못했다 (1차 · 확인 2026-12-07) [→ OQ22]
- 세션 기록 — 「The entry format is internal to Claude Code and changes between versions, so scripts that parse these files directly can break on any release.」 «cc-sessions» — [피함] — 옆 세션이 후보로 든 길이지만 문서가 읽지 말라고 한다 (1차 · 확인 2026-12-07) [→ OQ22]
- 상태줄 — `effort.level` 은 세션에 정한 수준이고 「not one that a skill, a subagent, or `ultrathink` set」 «cc-statusline» — [피함] — 자리별 값을 주지 않는다 (1차 · 확인 2026-12-07) [→ OQ22]
- 옆 세션(모델 설정 일)이 전한 것 — 대시보드가 설정값과 실제로 돈 값을 함께 보이고 다르면 표시한다. 어디서 읽을지는 이 일이 정한다 «model-routing-session» — [취함] — S5 의 갈래에 붙는 요구다. 사용자의 말이 아니라 다른 세션의 전달이고 레포에서 확인했다 (1차 · 확인 2026-12-07) [→ OQ22 · OQ4]
- 확인 못 함 — 헤드리스 결과의 모델별 사용량 · Agent SDK 메시지의 모델과 추론 강도 칸 · 대체 모델과 빠른 모드의 동작 «research-report-unverified» — [중립] — 본체가 다시 읽지 않았다 (2차 · 확인 2026-12-07) [→ OQ22]

### 세션으로 옮길 때 닿는 것

- agent 정의로 시작한 세션은 그 정의의 도구 제한과 모델을 받는다(「main thread itself takes on that subagent's tool restrictions and model」). 허용 목록은 제한이 아니다 «cc-sub-agents» «cc-cli-reference» — [취함] — 리뷰어를 세션으로 옮겨도 쓰기를 막을 길이 있다. 본체가 비대화형에서 직접 돌려 정의의 도구만 받는 것을 봤다 (1차 · 확인 2026-12-06) [→ OQ2]
- 플러그인은 하위 agent 의 시작 · 끝 훅을 실을 수 있고 그 훅은 agent 의 id 와 종류를 받는다 «cc-hooks» — [중립] — hc 가 못 보는 하위 agent 를 기록할 길이다(보완의 한 갈래) (1차 · 확인 2026-12-06) [→ OQ6 · OQ13]
- herdr mod 는 다른 머신에서 명령을 돌리고(「`on: space.machine` runs there, omitted means local」 · 기본 30,000ms · 상한 600,000ms) 파일을 읽는다. 쓰기와 폴더 감시는 「here only」 다 «herdr-agents-md» — [취함] — 다른 머신에서 일하는 소비자의 칸반이 비는 위험(K10)의 재료다 (1차 · 확인 2026-12-07) [→ OQ7 · OQ5]

### 레퍼런스에서 가져올 부분 서른둘 (S18 · S21 — 전부 싣고 설계에서 함께 고른다)

출처 표기: [P] Paseo · [O] Orca · [H] herdr 갤러리와 설치본 · [C] Claude Code mod. 「권함」 과 「견줌」 은 본체의 표시이고 확정이 아니다 — 권함 열일곱 · 견줌 열다섯.

- A. 「내 차례」 를 맨 앞에 «herdr-board-example» «herdr-agent-board-jacob» «herdr-triage» «herdr-herdboard» «orca» «paseo» — [취함] — 사람을 기다리는 일이 먼저 보여야 현황을 따라간다 (1차 · 확인 2026-12-06) [→ OQ13]
  - 1 (권함) 사람을 기다리는 일을 따로 묶어 맨 위에 — [H] 공식 Board 의 「Needs you」 칸, Agent Board 는 그 칸이 먼저 · [O] 「Needs you」 구획 · [P] 「Ready to review」
  - 2 (권함) 오래 기다린 순으로 줄 세우기 — [H] Triage
  - 3 (권함) 막힌 까닭(질문 글)을 카드에 바로 — [H] Agent Board · Herdboard(「30분 넘으면 stuck?」)
  - 4 (견줌) 카드에서 바로 답하기 — [H] Herdboard 의 Yes/No. 사용자는 답을 일단 질문 창으로 받기로 했다
  - 5 (견줌) 자리를 비웠을 때 알림 · 폰에서 답 — [O] · [P] 모바일 앱
- B. 카드에 싣는 정보 «herdr-kanban-dougcunha» «herdr-herdboard» «cc-agent-tree» «cc-mission-control» «paseo» «orca» — [취함] — 카드 하나로 상황을 읽게 한다 (1차 · 확인 2026-12-06) [→ OQ13 · OQ22]
  - 6 (권함) 경과 시간 · 상태가 바뀐 때 — [H] 여러 보드 · [P]
  - 7 (견줌) check 배지(CI 통과 여부) — [P] · [H] Triage 의 PR 패널
  - 8 (권함) 브랜치 · 폴더 · 작업 폴더 변경 수 — [H] Kanban · Herdboard
  - 9 (권함) 모델 · 추론 강도 · 토큰 · 비용 — [C] agent-tree · mission-control. S5 의 갈래와 닿는다
  - 10 (권함) 마지막 말 한 줄 — [H] Agent Board · [C] agent-tree
  - 11 (견줌) 사용량 한도 — [O] · [H] Tasks(문서화 안 된 자리를 부른다 — 위험)
- C. 카드에서 산출물로 «herdr-openspec» «herdr-sdd-focused» «herdr-md» «herdr-file-preview» «cc-mermaid-preview» «orca» — [취함] — 현황과 산출물을 한 자리로 모으는 길이다 (1차 · 확인 2026-12-06) [→ OQ5 · OQ18]
  - 12 (권함) 카드 → 그 일의 문서 보기(제안 · 설계 · 작업 목록) — [H] OpenSpec 패널
  - 13 (권함) 마크다운 spec 파일을 상태별로 나열하고 배정된 에이전트의 상태를 붙임 — [H] SDD-Focused
  - 14 (권함) 옆 패널에서 마크다운 · 이미지를 그 일을 한 에이전트 옆에 — [O] · [H] Markdown panel · herdr-md
  - 15 (권함) Mermaid 울타리를 그림으로 — [H] herdr-md · File Preview · [C] claude-mermaid-preview. S15 · S16 · S20 과 닿는다
  - 16 (권함) 에이전트가 문서의 블록을 강조하고 메모를 달고, 사용자가 고른 블록을 에이전트가 읽기 — [H] herdr-md 의 CLI
- D. 리뷰 · 승인 자리 «cc-mods-examples» «cc-better-ask-picker» «orca» — [중립] — 리뷰 배경을 어디에 보일지(OQ17)의 재료다 (1차 · 확인 2026-12-06) [→ OQ17]
  - 17 (견줌) 바뀐 줄에 메모를 남겨 에이전트에 되보내기 — [O]
  - 18 (견줌) 실패한 check · PR 리뷰 댓글을 에이전트에 넘기기 — [O]
  - 19 (권함) 위험한 일을 하기 전에 「무엇이 바뀌는가」 를 보이기 — [C] 공식 예제 blast-radius
  - 20 (견줌) 질문의 모든 선택지와 배경을 한 화면에 — [C] better-ask-picker(확인 못 함)
  - 21 (견줌) 마지막 턴의 파일 편집을 한 건씩 다시 보기 — [C] 공식 예제 replay-theater
- E. 여러 세션 · 여러 머신 «cc-mission-control» «cc-agent-tree» «cc-flightdeck» «herdr-agent-board-jameson» «herdr-mission-control» «orca» — [중립] — 단위(서버 · 레포)를 어떻게 잇는지의 재료다 (1차 · 확인 2026-12-06) [→ OQ7 · OQ13]
  - 22 (견줌) 세션마다 심박 파일을 쓰고 한 패널이 모아 읽기 — [C] mission-control(한 머신)
  - 23 (권함) 하위 agent 를 트리로 — [C] agent-tree · flightdeck · [H] 설치본은 띄운 터미널을 부모 탭 아래에 붙인다
  - 24 (견줌) 머신으로 거르기 · 머신별 카드 — [H] Agent Board(Jameson13B)
  - 25 (권함) 한 단축키로 어느 작업 · 탭으로든 뛰기 — [O] · [H] 카드 누름 = 그 터미널로
  - 26 (견줌) 바깥 작업 목록(GitHub · Linear · Jira)에서 일을 시작 — [O] · [H] Mission Control · Tasks
- F. 짓는 방식 «herdr-xo-board» «herdr-openspec» «herdr-board-example» «paseo» «cc-mods-examples» — [취함] — 무엇 위에서 지을지(OQ5)의 재료다 (1차 · 확인 2026-12-06) [→ OQ5]
  - 27 (권함) CLI 가 내는 JSON 을 읽어 카드로 그리기 — [H] Board(jkuepker). devbrew 는 에픽 단계를 JSON 으로 내는 명령이 이미 있다
  - 28 (견줌) 파일에 적힌 작업 목록을 읽고 되쓰기(체크박스) — [H] OpenSpec 패널
  - 29 (견줌) 한 번 지으면 모든 화면에 — [P] 플러그인이 daemon 에서 돌아 데스크톱 · 웹 · 폰에 같은 화면
  - 30 (권함) 판이 바뀌어 깨질 때의 대비 — [H] 공유 mod 는 파일 묶음과 빈 폴더에서 다시 짓는 지시서를 함께 둔다
  - 31 (견줌) 넘겨주기 · 조언자 · 위원회 skill — [P]. devbrew 의 지휘 · 리뷰와 겹치는지 견줄 것
  - 32 (견줌) 프롬프트 위 띠에 한 줄 현황 — [C] 공식 예제 token-weather · 모델/effort 띠 류
- 가져오지 않는 쪽으로 보이는 것(본체 생각 — 사용자가 정한다) «herdr-board-example» «herdr-tasks» — [피함] — 이 일의 문제(현황을 따라가기)와 멀거나 위험이 크다 (1차 · 확인 2026-12-06) [→ OQ13]
  - 카드를 칸 사이로 끄는 조작: 살펴본 herdr 보드 대부분이 하지 않는다. 상태가 git 에서 계산되면 끌 것이 없다
  - 내장 브라우저 · 디자인 모드 · 음성 · 모바일 에뮬레이터 · 봇 일정([O] · [P])
  - 문서화 안 된 사용량 자리 · 키체인 읽기([H] Tasks)

### 확인 못 한 것

- 표준 쪽 — Linear 의 상태 분류 낱말 · GitHub Projects 의 기본 상태 셋 · 색 지침 · Jira Initiative 가 공식 계층인지 · OSC 7501 을 낸 사람과 구현 목록 · ACP 를 받는 에이전트 수 «research-report-unverified» — [중립] — 본체가 다시 읽지 않았다. 사실로 쓰지 않는다 (2차 · 확인 2026-12-07) [→ OQ13]
- herdr 쪽 — 갤러리 전체 수와 목록 뒷부분 · 원격 머신의 실제 동작(이 기계에 등록된 머신 0) · 끊겼을 때 다시 잇는 간격 · 보안 문서 «research-report-unverified» — [중립] — 본체가 읽지 못했다. 사실로 쓰지 않는다 (2차 · 확인 2026-12-07) [→ OQ7]

## 5. 기각 · Blind Spots

### 기각한 것과 바로잡은 것

- 기각 — hc 의 상태 값 넷만으로 칸반을 짓는 안 → 상태는 터미널마다 하나이고 프로그램이 스스로 알린 값이라 로드맵 · 에픽 칸은 git 에서 따로 계산해 이어야 한다. 방향(화면을 한 자리로 · devbrew 전체 herdr 필수)은 두고 다듬는다 — verdict: refined — ST1 — 부착 8/9
- 기각 — 「Claude Code mod 는 화면으로도 관측 층으로도 쓰지 않는다」(반대 논거 검토가 낸 버림) → 사용자가 뒤집었다. 네이티브 기능에 포함이고 화면도 쓸 수 있으니 열어 둔다(S6)
- 기각 — 「질문 밖 배경은 전문이라 부르는 md 파일의 경로 한 줄로 가며」(seed 의 전제) / 그 장치는 문서 리뷰에만 있다. 옮긴 질문 · 코드 리뷰 · 승인과 머지에는 같은 장치가 없고 꼴이 제각각이다 — 리뷰 넷 전부가 범위로 남는다(사용자 동의 S25) / 근거 RC62 — seed 가 직접 확인하지 않았다고 밝힌 문장이고 RC50–RC61 로 보면 문서 리뷰에만 맞다 [RC62 → OQ17]
- 기각 — 「리뷰어 정의가 도표류 낱말을 이미 본다」(조사 보고의 주장) / 리뷰어 정의에는 도표 · diagram · 다이어그램 낱말이 없다 — 도표 요구는 새로 두는 자리다 / 근거 RC16 반증 (shared/docreview/agents/doc-critic.md) [RC16 → OQ14]
- 기각 — 「칸반 기성품이 없다 · herdr mod 는 25개다」(seed) / 25개쯤인 것은 앱에 딸려 오는 mod 이고 공개 갤러리에는 칸반 · 보드 mod 가 여럿 있다 — 다만 devbrew 단위를 보이는 것은 없다(S2 로 후보를 살폈다) / 근거: 공개 갤러리와 설치본을 본체가 직접 봤다
- 기각 — 「herdr 패널은 HTML 을 못 그립니다」(회의 단계의 질문 글) / HTML 과 CSS 로 화면을 짜지 못한다 — CSS 없는 HTML 글은 그린다 / 근거: 설치본의 형 정의(「CSS in HTML is not supported」). 사용자의 결정(기반은 herdr 다 · HTML 은 꼭 만들지 않아도 된다)은 그대로다. 화면 자리는 열려 있다(herdr 패널 · Claude Code mod — S35)
- 바로잡음 — 리뷰어를 하위 agent 로 두기(본체의 추천)는 기각된 안이 아니다 → 사용자가 리뷰어를 세션으로 옮기기로 했다가(S10 — 도는 일이 모두 herdr 터미널로 보이고 길이 하나가 된다) brief 리뷰에서 「herdr 에서 보여야 한다」 는 요구로 바꾸고 옮길지는 확인 뒤 정하기로 했다(S33). 하위 agent 로 두는 안과 세션으로 옮기는 안이 둘 다 남아 있다. 품질 게이트 담당자는 S10 의 라벨에 없다
- 기각 — herdr 앱까지 전부 필수로 두기 · 필수를 새 기능에만 두기 → 코어는 필수이고 앱은 화면 자리와 함께 정한다(S11). 앱은 Linux 와 Intel Mac 에서 조건이 있다
- 기각 — herdr 가 없으면 줄어든 꼴로 돌리기 · 옛 길을 한동안 남기기 → 진입에서 멈추고 설치를 안내한다(S12)
- 기각 — 리뷰 배경의 전문을 패널에 싣기(본체의 추천 「답하는 자리에 요약, 전문은 패널」) → 사용자는 전문이 아니라 핵심을 보고 싶다(S19)
- 기각 — 도표가 글을 대신한다고 읽기 → 사용자는 글을 아예 안 보겠다는 것이 아니다(S20)
- 기각 — 칸반의 카드를 에픽 · 칸을 에픽 단계로 지금 정하기(본체의 추천) → 무엇을 만들지와 UX 는 설계에서 사용자와 깊게 잡는다(S13 · S18)
- 기각 — 빈 곳 조사의 사실로 실제 값 읽는 자리와 태스크 카드 여부를 지금 좁히기 → 화면을 놓고 보기 전에 정하면 뒤에 뒤집힐 수 있다. 열린 질문의 근거로 싣는다(S24)
- 기각 — Paseo 나 Orca 로 옮겨 가기 → 레퍼런스로만 본다(S7)
- 기각 — spec 하나로 가기 → 덩어리 다섯이 서로 다른 파일 영역에 닿고 갈래를 순차로 하기로 했다(S27)

### 위험 열넷 (S9 — 전부 싣는다)

- 위험 K1 — 숨은 가정: 「herdr」 를 제품 하나로 보았다. 실제로는 herdr-core(`hc`) · herdr 앱(패널이 사는 곳) · 옛 Herdr TUI(에이전트를 공유하지 않음) 셋이고, 앱은 Linux 에서 데스크톱 세션과 Vulkan 이 필요하며 Intel Mac 은 소스로 빌드해야 한다 — 「필수」 가 무엇의 필수인지 가르지 않으면 「깔았는데 안 된다」 와 SSH · 화면 없는 Linux 소비자의 배제가 생긴다 — herdr.dev/faq · herdr 앱 README 13행(본체 확인). S11 로 코어 필수 · 앱은 화면과 함께로 갈랐다
- 위험 K2 — 숨은 가정: 그릴 「네이티브」 자리가 herdr 패널뿐이라고 보았다. Claude Code 에 플러그인으로 배포되는 자체 mod 가 있고 패널 · 질문 창 위 요소 · 하위 agent 줄을 그린다 — code.claude.com mods overview · reference(본체 확인). S6 으로 열어 두었다
- 위험 K3 — 숨은 가정: herdr 의 에이전트 상태를 모으면 단위별 칸반이 된다고 보았다. 상태는 터미널마다 하나이고 프로그램이 스스로 알린 값이라, 하위 agent 로 도는 리뷰 · 대조 · 품질 게이트 단계는 hc 목록에 없고 로드맵 · 에픽 칸은 git 에서 따로 계산해 이어야 한다 — herdr.dev/core · 공식 Board 예제 · RC29 · RC34. hc 가 한 터미널 아래 여러 상태 기록을 싣는지는 설계에서 확인할 것이다 [RC34 → OQ13]
- 위험 K4 — 숨은 가정: herdr mod 를 배포 · 갱신하는 일이 플러그인 배포 · 갱신과 같다고 보았다. mod 는 herdr 설정 폴더의 파일이라 플러그인 판 올림을 따라가지 않고, 자료 형식(플러그인)과 mod 가 어긋나도 알릴 장치가 없다 — herdr 앱 README 80행 · RC28 · RC35 [RC28 → OQ6]
- 위험 K5 — 숨은 가정: 걷어 낼 대체 경로가 여럿이라고 보았다. herdr 유무로 갈리는 길은 지휘의 계획 · 구현 담당자 하나이고 quality-gates · project-init 은 herdr 를 쓰지 않는다 — 「전체 필수」 는 쓰지 않는 플러그인에도 문을 달고, 「설치를 요구하거나 멈추지 않는다」 계약과 그 문구를 고정한 시험을 뒤집는 일이다 — RC19 · RC20 · RC21 · RC32 [RC32 → OQ12]
- 위험 K6 — 숨은 가정: 리뷰어를 세션으로 옮겨도 쓰기 금지와 판정의 독립이 따라온다고 보았다. 지금 띄우는 명령에는 도구 제한 인자가 없고, 세션 담당자는 꼬리표 없는 말을 사용자의 지시로 따르게 돼 있어 판정 중에 말이 끼어들 길이 생긴다 — RC24 · RC25(agent 정의로 시작하면 도구 제한이 걸린다는 것은 본체가 비대화형에서 확인) [RC25 → OQ2]
- 위험 K7 — 숨은 가정: 배경을 패널에 모아도 승인 판정이 사람의 답을 가려낸다고 보았다. herdr mod 와 Claude Code mod 는 터미널에 글을 보낼 수 있고, 레포는 다른 프로그램이 리더 터미널에 넣은 답이 사람 답과 갈리지 않는다는 것을 재지 못한 것으로 적어 두었다 — RC23 · mods overview [RC23 → OQ17]
- 위험 K8 — 숨은 가정: 자리별 모델 · 추론 강도 표시는 자료만 모으면 된다고 보았다. hc 목록에는 모델 · 강도 칸이 없고, 레포 규칙(판정 agent 의 모델은 리더가 고르지 않는다 · 생각 깊이는 다루지 않는다 · 모델 이름은 문서에 박지 않는다)과 있는 설정 `review_model` 에 겹친다 — RC26 · RC27. 이 규칙들은 이 작업 트리의 판이고 main 은 모델 설정 일로 바뀌었을 수 있다 [RC26 → OQ4]
- 위험 K9 — 실패 양식: herdr 판이 바뀌어 패널이 조용히 비거나 깨지는데 대체 경로를 걷어 내 볼 길이 없다. 앱은 배경에서 새 판을 받아 다시 열 때 바뀌고 devbrew 는 herdr 판을 재지 않는다 — herdr 앱 README 94행 · RC22 [RC22 → OQ11]
- 위험 K10 — 실패 양식: 다른 머신에서 일하는 소비자의 칸반이 빈다. 터미널 목록은 합쳐 보이지만 패널은 이 기계에서 돌아 그 머신의 git · 상태 파일을 따로 읽어야 한다 — herdr.dev/core(조사 보고 · 불확실) · 본체는 `on` 칸의 존재까지만 확인. 뒤에 설치본에서 다른 머신의 파일 읽기(1 MiB)와 명령 실행을 확인했다
- 위험 K11 — 실패 양식: 상태 칸이 거짓을 보인다. 상태 알림(OSC 7501)을 내지 않는 옛 Claude Code, herdr 안의 tmux 에서는 상태가 오지 않는다 — herdr.dev/faq(본체 확인) · Claude Code 2.1.295 부터 지원한다는 것은 2차 자료(조사 보고). 뒤에 변경 기록 원문으로 2.1.295 를 확인했다
- 위험 K12 — 실패 양식: 공개 갤러리 후보 위에 지으면 검토되지 않은 남의 코드를 소비자 전원에게 싣는다. mod 는 권한 제한 없이 도는 코드이고 작성자가 손을 떼면 devbrew 가 떠안는다 — herdr.dev/mods · herdr 앱 README 99행
- 위험 K13 — 실패 양식: 도표 필수 문서를 패널에서 못 그려 둘째 보기 경로가 생긴다. 싣는 길은 herdr 설정 폴더 아래 파일뿐이라 실행 중에 그 폴더에 파일을 써 넣어야 한다 — 설치본 형 정의(본체 확인: 파일 경로로는 그린다 · 글자열 SVG 와 Mermaid 직접 그리기는 없다)
- 위험 K14 — 실패 양식: herdr 앱이 쓰임 자료 보내기를 기본으로 켜 둔다. 필수로 하면 devbrew 소비자 전원이 그 기본값을 받는다 — herdr 앱 README 98행(본체가 읽다 찾음 · 조사 보고에는 없다)
- 위험 K15 — 리뷰 참고 | [overdesign] #4-external-landscape — 「있는 표준은 다 따른다」 가 Kanban Guide 의 워크플로 정의 여섯과 꼭 재는 지표 넷(WIP · Throughput · Work Item Age · Cycle Time)까지 「따를 것」 으로 끌어들인다 — 사용자가 말한 목표는 현황을 따라가는 것이다. 리뷰가 낸 줄이는 길: 따를 표준을 두 층(일의 단계 분류 · 에이전트 상태 규격)으로 한정하고 정의 여섯 · 지표 넷은 설계에서 고를 재료로 내린다. 사용자가 「다 따른다」 에 지표까지 든다고 답하면 지표 넷을 요구로 올린다 (리뷰 924351d2#r1.1)

### 레포에서 확인한 사실 (S4 · S24 — 근거로 싣는다)

#### herdr 필수로 바꿀 때 하위 agent 로 도는 일을 어디까지 세션으로 옮길까 (OQ2)

- 근거 — 세션 길의 조건은 둘(`$HC_TERMINAL_ID` 와 `hc` 명령)이고 하나라도 없으면 한 줄 알리고 하위 agent 로 간다. 같은 절의 표에서 리뷰어 · 품질 게이트 담당자는 hc 가 있어도 하위 agent 다(「agent 정의의 `tools:` 가 쓰기를 막는다」) — RC2 (plugins/spec-distill/references/conductor-dispatch.md#«hc 가 있다는 것») [RC2 → OQ2 · OQ12]
- 근거 — 표 12행 「쓰기 권한 없는 리뷰어(통합 리뷰어 · 옮김 대조) | 하위 agent — agent 정의의 `tools:` 가 쓰기를 막는다」. hc 로 갈리는 줄은 11행 하나다 — RC19 (plugins/spec-distill/references/conductor-dispatch.md#무엇으로 돌리나) [RC19 → OQ2]
- 근거 — 30행 재지 못한 것 ③ 「다른 세션이나 프로그램이 리더의 터미널에 글쇠를 넣어 고른 답(기록에서 사람 답과 갈리지 않는다)」 — RC23 (plugins/spec-distill/dependencies.md#세션 기록) [RC23 → OQ2 · OQ17]
- 근거 — 116행 「꼬리표 없이 들어온 말은 사용자가 이 세션에 직접 한 말이다 — 그 말을 따르고」 — RC24 (plugins/spec-distill/references/conductor-dispatch.md#세션 꼬리) [RC24 → OQ2]
- 근거 — 90–91행 띄우는 명령에 `claude --model <모델>` 만 있고 도구 제한 인자가 없다 — RC25 (plugins/spec-distill/references/conductor-dispatch.md#세션 담당자) [RC25 → OQ2]
- 근거 — RC19 와 같은 표(builder 가 낸 주장) — RC29 (plugins/spec-distill/references/conductor-dispatch.md#무엇으로 돌리나) [RC29 → OQ2]
- 근거 — 14행 `tools: Read, Grep, Glob`. integration-reviewer 13행 · relay-checker 14행 · doc-recritic 15행도 같다 — RC33 (plugins/spec-distill/agents/doc-critic.md#tools) [RC33 → OQ2]

#### 옆 세션이 전한 모델 · 추론 강도 표시 요구를 이 일의 범위에 넣을까 (OQ4)

- 근거 — 24–26행 「모델 이름은 문서에 박지 않는다」 · 「리더가 모델을 고르지 않는다」 · 「생각 깊이는 다루지 않고」 — RC26 (plugins/spec-distill/references/conductor-dispatch.md#모델 고르기) [RC26 → OQ4]
- 근거 — 33행 `TEXT_KEYS = ("test_command", "review_model")` · 49행 로드맵 층 키에도 `review_model` — RC27 (plugins/spec-distill/scripts/repo_defaults.py#TEXT_KEYS) [RC27 → OQ4]

#### 화면을 herdr 패널 한 자리에 모으고 devbrew 전체를 herdr 필수로 하는 방향을 유지할까 · 보완할까 · 전환할까 · 보류할까 (OQ6)

- 근거 — 「설치본은 판 문자열로 갱신을 알아챈다」. 판 올림이 닿는 것은 `plugins/<X>/` 와 그 플러그인이 싣는 `shared/` 파일이다 — RC28 (CLAUDE.md#플러그인) [RC28 → OQ6]
- 근거 — RC28 과 같은 문장(builder 가 낸 주장) — RC35 (CLAUDE.md#플러그인) [RC35 → OQ6]

#### 화면 자리를 herdr 패널 · Claude Code 자체 mod 의 화면 · 둘 다 가운데 어디에 둘까 (OQ7)

- 근거 — 「다른 서버에서 띄우는 자리는 이 절이 다루지 않는다」(본체 직접) — RC15 (plugins/spec-distill/references/conductor-dispatch.md#«어디서 일할지는 띄울 때 정한다») [RC15 → OQ7]
- 근거 — 20행 「| claude-code | 2.1.332 | 2026-11-30 | 기록 | 잰 판을 기록만 한다 |」. 다른 플러그인 셋도 2.1.332(2026-11-26). mod 를 쓰려면 필요한 최소 판 요구는 레포에 없다 — RC36 (plugins/spec-distill/dependencies.md#의존 표) [RC36 → OQ7]
- 근거 — 29행 「이 칸들은 Claude Code 의 문서에 없고 판에 따라 바뀔 수 있다」. 레포는 문서에 없는 세션 기록 칸에 이미 기대고 있다 — RC37 (plugins/spec-distill/dependencies.md#세션 기록) [RC37 → OQ7 · OQ22]

#### 「herdr 필수」 는 코어(hc)까지인가 앱까지인가 (OQ11)

- 근거 — herdr-core 는 표 밖 산문 절의 권장 의존이고 없으면 하위 agent 길, 판은 재지 않는다(적힌 판 hc 0.1.21) — RC1 (plugins/spec-distill/dependencies.md#«## 권장 도구») [RC1 → OQ11 · OQ12]
- 근거 — 36행 「이 절은 표가 아니고 `check_deps.py` 가 판을 재지 않는다」. 그 절이 이름 붙인 것은 herdr-core 뿐이고 herdr 앱은 없다 — RC22 (plugins/spec-distill/dependencies.md#권장 도구) [RC22 → OQ11]
- 근거 — 「herdr-core(`hc`) — 권장 … 본 판은 hc 0.1.21(2026-11-22)이다」. 강도 낱말 셋(멈춤 · 알림 · 기록)은 shared/deps/check_deps.py 35행 — RC31 (plugins/spec-distill/dependencies.md#권장 도구) [RC31 → OQ11]
- 근거 — 36행 「herdr-core(`hc`) — 권장」. 사용자가 정한 「herdr 필수」 는 아직 이 파일에 없다(이 일의 결과로 바뀔 자리다) — RC38 (plugins/spec-distill/dependencies.md#권장 도구) [RC38 → OQ11]

#### herdr 없이 쓰던 소비자는 어떻게 넘어가게 할까 (OQ12)

- 근거 — 「없으면 계획 · 구현 담당자는 하위 agent 로 돈다」 · 「하위 agent 길」 · 「hc 0.1.21」 을 시험이 고정한다. tests/test_epic_conductor_skill.sh 256행도 skill 설명의 같은 문구를 고정한다 — RC3 (plugins/spec-distill/tests/test_team_docs.py#SessionWorkerDocs) [RC3 → OQ12]
- 근거 — 없으면 하위 agent, 설치를 요구하지 않음, 문법은 매번 `hc --skill` 에서. skills/epic-conductor/SKILL.md 6행의 설명도 같은 갈림을 적는다 — RC5 (plugins/spec-distill/README.md#«**herdr-core** (외부, 권장)») [RC5 → OQ12]
- 근거 — 17행 「둘 중 하나라도 없으면 하위 agent 길로 간다 … 설치를 요구하거나 멈추지 않는다」 — RC20 (plugins/spec-distill/references/conductor-dispatch.md#hc 가 있다는 것) [RC20 → OQ12]
- 근거 — 492행이 「권장」 · 「없으면 계획 · 구현 담당자는 하위 agent 로 돈다」 를 고정한다. test_conductor_dispatch_reference.sh 111행 · test_epic_conductor_skill.sh 256행도 같은 계열 문구를 고정한다 — RC21 (plugins/spec-distill/tests/test_team_docs.py#test_readme_prerequisites_recommend_herdr_core) [RC21 → OQ12]
- 근거 — RC20 과 같은 문장(builder 가 낸 주장) — RC30 (plugins/spec-distill/references/conductor-dispatch.md#hc 가 있다는 것) [RC30 → OQ12]
- 근거 — herdr 낱말이 나오는 추적 파일은 plugins/spec-distill 아래 9개뿐이다(git grep 으로 셈 — builder 는 Grep 으로 8개라 했다). quality-gates · project-init · plugin-audit · shared 는 0 — RC32 (plugins/) [RC32 → OQ12]

#### 칸반의 카드와 칸을 무엇으로 할까 (OQ13)

- 근거 — hc 가 PATH 에 없으면 한 줄 내고 지나가고, 있으면 `hc ls --json --all` 의 state(live · finished)와 parent 로 담당자를 가른다 — RC4 (plugins/spec-distill/scripts/conductor_sync.py#seg_workers) [RC4 → OQ13]
- 근거 — 에픽 단계는 로드맵과 git 에서 계산하고(읽기만 · 네트워크 없음) 텍스트나 `--json` 으로 낸다. 단계 낱말은 열하나다 — RC6 (plugins/spec-distill/scripts/roadmap_status.py#TASK_STATUS) [RC6 → OQ13]
- 근거 — 한 화면 지도(`show`)와 상태줄이 있고 캐시는 git 공용 폴더의 `devbrew/control-plane.json` 이다. JSON 을 내보내는 부명령은 없다 — RC7 (plugins/spec-distill/scripts/control_plane.py#cache_file) [RC7 → OQ13]
- 근거 — 기계 상태 `machine.md` 는 이 기계에서만 뜻이 있는 것을 담고 키는 로드맵의 레포 상대경로다. `show` 는 JSON 을 낸다 — RC8 (plugins/spec-distill/scripts/conductor_state.py#docstring) [RC8 → OQ13 · OQ18]
- 근거 — 상태 브랜치 `conductor/<로드맵 폴더 이름>` 에 커밋으로 쓰고 올린다 — RC9 (plugins/spec-distill/scripts/conductor_branch.py#docstring) [RC9 → OQ13]
- 근거 — 현황(STATUS)은 계산해 상태 브랜치에 쓰는 마크다운이고 절은 다섯(에픽 · 열린 PR · 기다리는 질문 · 작업 · 안 올린 규칙 고침)이다 — RC10 (plugins/spec-distill/scripts/conductor_status.py#STATUS_SECTIONS) [RC10 → OQ13]
- 근거 — 로드맵 문법(frontmatter `type: roadmap` · `source_brief`)을 정하는 파서다 — RC11 (plugins/spec-distill/scripts/roadmap_model.py#parse_roadmap) [RC11 → OQ13]
- 근거 — 3행 「로드맵과 git 을 읽어 에픽별 단계 · 경고 · 정보를 낸다」 · 1481행 `--json` — RC34 (plugins/spec-distill/scripts/roadmap_status.py#머리 주석) [RC34 → OQ13]
- 근거 — 계획의 태스크는 `### Task N` 제목 아래 `- [ ] **Step M: …**` 체크박스다. 계획 파일은 139개가 git 에 있다 — RC63 (docs/superpowers/plans/2026-11-20-conductor-state-branch-plan2.md#Task 1: 다시 확인) [RC63 → OQ13]
- 근거 — `## 구현 대조 — <계획 경로>` 제목이 있는지만 본다. 계획 단위의 완료 표지다 — RC64 (plugins/spec-distill/scripts/roadmap_model.py#impl_done) [RC64 → OQ13]
- 근거 — 구현 단계는 계획 수 대비 구현 대조 절 수로 센다. 태스크 체크박스는 세지 않는다(커밋 꼬리말로 「구현 중」 을 가르는 부분은 본체가 읽은 범위 밖이다) — RC65 (plugins/spec-distill/scripts/roadmap_status.py#progress) [RC65 → OQ13]
- 근거 — `--json` 의 블록은 에픽 단위이고 `task_status` 는 에픽 단계를 pending · in_progress · completed 로 접은 값이다. 태스크 단위 칸은 없다 — RC66 (plugins/spec-distill/scripts/roadmap_status.py#TASK_STATUS) [RC66 → OQ13]
- 근거 — 「`.superpowers/sdd/` 는 `.gitignore` 가 `*` 라 프로젝트 종료 시 사라진다.」 는 문장이 있다(폴더는 이 작업 트리에 없어 직접 보지 못했다) — RC67 (plugins/spec-distill/CHANGELOG.md#.superpowers/sdd) [RC67 → OQ13]
- 근거 — 담당자는 결과 파일을 쓰고 리더에게 `hc send` 로 「끝 · 물음 · 막힘 · 중간 — <경로>」 한 줄만 보낸다. 태스크 단위 진행 알림은 없다 — RC69 (docs/superpowers/specs/2026-11-22-session-workers-design.md#일과 결과는 파일로) [RC69 → OQ13]
- 근거 — 보고는 과제 폴더 `results/` 의 결과 파일 줄이고 수용 기준마다 `AC<번호>: 구현됨 | 미룸 | 빠짐` 줄을 쓴다(그 파일이 git 에 실리는지는 확인하지 못했다) — RC70 (docs/superpowers/specs/2026-11-22-session-workers-design.md#team 형식) [RC70 → OQ13]

#### 도표 요구를 어디에 둘까 (OQ14)

- 근거 — 프로필 셋과 템플릿에 도표를 요구하는 줄이 없다(도표 · diagram · SVG · 다이어그램 0건, 「그림」 4건은 「큰 그림」 이라는 낱말). `diagram-design` 문자열은 이번 의도 폴더 파일 셋에만 있다 — RC12 (plugins/spec-distill/references/docreview-profiles/design-doc.md#«층 1 — 큰 그림 정합») [RC12 → OQ14]

#### 리뷰 넷의 배경을 어디에 보이는 쪽으로 잡을까 (OQ17)

- 근거 — 질문 자리를 모은 표이고 `test_ask_recommendation.sh` 가 읽는다 — RC13 (shared/tests/fixtures/ask-sites.tsv#«# 질문 자리 목록») [RC13 → OQ17]
- 근거 — 전문 파일 `gate-r<라운드>.md` 를 쓴다. 질문 글의 「전문: 」 줄은 docreview_ask.py 의 `FULL_TEXT_HEAD` 다 — RC14 (shared/docreview/scripts/docreview_state.py#cmd_gate_file) [RC14 → OQ17]
- 근거 — 전문 파일은 머리 한 줄 + 고정 제목 구역 둘(`## 지금 게이트 글` · `## 이 라운드의 지적 원문`) — RC50 (shared/docreview/scripts/docreview_ask.py#gate_file_text) [RC50 → OQ17]
- 근거 — 지적마다 그대로 두면 · 고치면 · 근거 · 자리 넷으로 칸이 갈린다. 정할 것 · 추천 · 위험이라는 이름의 칸은 없다 — RC51 (shared/docreview/scripts/docreview_ask.py#_ORIGINAL_FIELDS) [RC51 → OQ17]
- 근거 — 게이트 글의 결정 항목도 같은 라벨 줄(+ 대안)이고, render_gate 는 「기계가 읽는 것은 `gate` JSON 이고 이 글이 아니다」 라고 적는다 — RC52 (shared/docreview/scripts/docreview_state.py#_rg_decide) [RC52 → OQ17]
- 근거 — 라운드마다 리뷰 원장 폴더의 `gate-r<n>.md` 로 쓴다 — RC53 (shared/docreview/scripts/docreview_state.py#cmd_gate_file) [RC53 → OQ17]
- 근거 — 질문 재료는 고정 라벨 줄(본문 · 상태 · 전문 · 선택지 · 고치면 · 그대로 두면 · 덧줄 · 고정 얻음 · 고정 설명)이다 — RC54 (shared/docreview/scripts/docreview_ask.py#render_material) [RC54 → OQ17]
- 근거 — 본문 · 상태 · 덧줄 · 전문 줄을 엔진이 낸 글자 그대로. 기타 칸에 「전문」 을 쓰면 그 파일 글을 보인다. proceed-gate.md 에 「전문: <경로>」 한 줄 — RC55 (shared/docreview/references/reviewing-document.md#질문은 질문 창만 보고 고를 수 있게) [RC55 → OQ17]
- 근거 — 고정하는 것은 질문의 추천 표시뿐이다. 배경의 구조는 고정하지 않는다 — RC56 (shared/tests/test_ask_recommendation.sh#guards) [RC56 → OQ17]
- 근거 — 하위는 쉬운 요약(무엇을 정하나 · 고르면 무엇이 달라지나 · 배경)과 원문 둘을 돌려보내고, 옮김 기록 `relay-<번호>.md` 가 남는다. 정할 것 · 추천 · 근거 · 위험을 가르는 고정 칸은 없다 — RC57 (plugins/spec-distill/references/conductor-dispatch.md#사람 자리) [RC57 → OQ17]
- 근거 — 옮김 기록은 모델(대조 agent)이 읽는 대상이고 프로그램이 파싱하지 않는다 — RC58 (plugins/spec-distill/agents/relay-checker.md#relay_files) [RC58 → OQ17]
- 근거 — `result.md` 는 고정 제목 구역(판정 · 범위 · 지적 · 고칠 목록 등)이고, 지휘자의 머지 앞 리뷰가 그 이름으로 읽는다고 그 문서가 적는다 — RC59 (plugins/quality-gates/skills/quality-pipeline/references/state-file-format.md#형식) [RC59 → OQ17]
- 미확인 — 상태 파일을 `qg_review_state.py` 로만 다루고 원본이 보관 폴더의 `result.md` · `findings-pre-merge.yaml` 이라는 것은 맞다. 「…(전문: <보관 폴더 이름>의 지적 목록)」 문장은 본체가 그 파일에서 찾지 못했다 — RC60 (plugins/spec-distill/skills/epic-conductor/references/qg-review.md#머지 앞 리뷰 상태) [RC60 → OQ17]
- 근거 — 머지 전 확인 글은 지휘자가 지휘 기록 · 옮김 기록에서 모아 보이는 글이고, 그 글 자체를 파일로 쓰는 규칙은 없다 — RC61 (plugins/spec-distill/references/conducting-step-5.md#승인 기록 다시 보이기) [RC61 → OQ17]

#### 사용자가 보는 것과 에이전트가 읽는 것(설계 · 로드맵)을 어떻게 같게 할까 (OQ18)

- 근거 — sdd-mirror 는 사용자 홈의 레포 밖 폴더다 — RC68 (docs/superpowers/specs/2026-11-22-session-workers-design.md#시험 기록) [RC68 → OQ18]
- 근거 — 「번호 기록은 기계 상태라 이 기계에만 있다」. 단계는 git 트리만 읽어 푸시된 것은 다른 기계에서도 같게 계산된다 — RC71 (plugins/spec-distill/scripts/roadmap_status.py#NOTICE) [RC71 → OQ18]

#### 실제로 돈 모델 · 추론 강도를 어디서 읽어 설정값과 견줄까 (OQ22)

- 근거 — 「대시보드는 설정값과 실제로 돈 모델 · 추론 강도를 함께 보이고, 다르면 표시한다」 · 「어디서 읽을지는 대시보드 세션이 정한다」 · 「레포 `.devbrew.md` 는 머지 뒤 반영된다는 것을 함께 넘긴다」 가 그 절에 있다. 다만 그 절은 「키 열 개의 꼴」 이라 쓰고 수용 기준(AC2)과 옆 세션 글은 아홉이다 — 그 문서 안의 어긋남 — RC39 (origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#§9 대시보드에 넘길 것) [RC39 → OQ22]
- 근거 — 명령 `tier <등급> [--root DIR]`(rc 0 · 3 · 등급 이름이 틀리면 argparse 의 2) · `codex-profile [--root DIR]`(rc 0 · 1 · 3) · stderr 「값의 출처: …」. 두 플러그인 scripts/ 에 심볼릭 링크(mode 120000)로 실려 있다 — RC40 (origin/main:shared/settings/model_tier.py#main) [RC40 → OQ22]
- 근거 — 기대는 칸 목록에 모델 · 추론 강도가 없다. 확인한 판 2.1.296–2.1.327 — RC41 (plugins/spec-distill/dependencies.md#세션 기록) [RC41 → OQ22]
- 근거 — model · effort 를 읽는 줄이 0 이고, 그 칸들을 읽는 비테스트 파일은 이것 하나다 — RC42 (plugins/spec-distill/scripts/session_record.py#isSidechain) [RC42 → OQ22]
- 근거 — 지휘 원장 · 상태 스크립트 셋에서 맞는 줄은 모듈 이름뿐이다. 넘긴 모델 · 추론 강도를 적는 칸이 없다 — RC43 (plugins/spec-distill/scripts/conductor_ledger.py#roadmap_model) [RC43 → OQ22]
- 근거 — 세션 명령에 `--model` 만 있고 `--effort` 는 없다(이 작업 트리의 판 — main 은 모델 설정 일로 바뀌었을 수 있다) — RC44 (plugins/spec-distill/references/conductor-dispatch.md#담당자를 띄울 때마다) [RC44 → OQ22]
- 근거 — stdout `<모델> <강도>` · stderr 값의 출처 · rc 0 | 3 | 2 — RC45 (origin/main:shared/settings/model_tier.py#tier) [RC45 → OQ22]
- 근거 — rc 0 | 1 | 3. 설정값만 내고 실제로 돈 값을 읽는 코드는 없다 — RC46 (origin/main:shared/settings/model_tier.py#codex-profile) [RC46 → OQ22]
- 근거 — 실제로 돈 값의 출처 후보로 적힌 것은 Claude Code mod 의 응답 결과 하나다 — RC47 (origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#§9 대시보드에 넘길 것) [RC47 → OQ22]
- 근거 — 「실제로 돈 모델 · 추론 강도를 출력으로 확인한다」 고만 적고 어느 출력인지는 적지 않는다 — RC48 (origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#Handoff Context) [RC48 → OQ22]
- 근거 — 하니스가 바꾼 값은 막지 않고 「대시보드의 「실제로 돈 값」 으로 보인다」 — RC49 (origin/main:docs/superpowers/specs/2026-12-06-model-routing-design.md#Non-goals) [RC49 → OQ22]

#### 닿는 결정 없음

- 미확인 — herdr 와 무관한 셸 변수라는 주장인데 그 줄을 읽지 않았다(지금 열린 결정에 닿지 않는다) — RC17 (plugins/quality-gates/skills/quality-pipeline/references/differential-test.md#«hc=») [RC17 → 없음]
- 미확인 — 절 구성 주장 가운데 752행(`hc keys` 가 질문 창의 우회 길)만 읽었다 — RC18 (plugins/spec-distill/references/team-files.md#«§1 팀 폴더») [RC18 → 없음]

## 6. 사용자 원문

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S1** 🗣 최초 요청(원자료 — framing 기록의 원문 절과 질문 전체 절):
~~~~
    ## 1. 원문
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05
    
    문제
    
    - 작업이 너무 병렬로 돌고 여러 곳에 흩어져 있어 현황을 따라가기 어렵다.
    - md 는 글이 많고 이해를 돕는 형식이 아니다. 그래서 부채가 쌓인다.
    - 내가 비판하기도 어려워진다.
    - design diagram을 안쓰니 잘 못만듬 그걸 기본으로 요구하자
    
    원하는 것
    
    1. 산출물은 아티팩트로, 설명은 도표로
    - 로드맵 · 스펙 같은 것은 아티팩트로 나와야 이해하기 쉽다.
    - 아티팩트 안에서는 글보다 도표로 설명해야 한다.
    - HTML 하나로 완결되어야 한다. 그런데 아티팩트로 올리면 민감한 내용을 넣을 수 없다. HTML 만으로 풀기 어렵다면 어떤 방향이 좋을지 추천해 달라.
    
    2. 칸반으로 진행 상황 보기
    - 작업 진행 상황을 칸반으로 파악하고 싶다.
    - 단위별로 잘 구분되어야 한다.
    
    3. 리뷰는 배경까지 보여 주기
    - 지금은 리뷰를 AskUserQuestion 으로 짧게 설명하고 끝난다. 별도 모드를 두어 배경을 더 보여 줄 수 없을까. 여기도 도표로.
    
    4. 전체가 이어져야 한다
    - 지금 현황을 먼저 파악하고, 무엇을 어떻게 이을지 큰 그림부터 잡자.
    - 이을 단위 후보는 서버 · 레포 · 로드맵 · 에픽 · 태스크다.
    - 목표: 대시보드 하나에서 스펙 · 계획 · 태스크 · 진행 상황을 보고, 내가 현황을 따라갈 수 있어야 한다.
    
    5. 디자인 · UX · 구성
    - 외부 컴포넌트를 써서 제대로 만들자.
    
    들어갈 자리 (예시이고, 이 밖에도 많다)
    
    - 로드맵:
      - 한눈에 보여야 하고 도표로도 설명되어야 한다. 그 밖에 무엇을 더 보여 줘야 할지도 정해야 한다.
      - 로드맵이 나오면 아티팩트로 만들어 보여 준다.
    - 에픽 설계: 지금은 멋대로 설계되는 경우가 있다.
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05
    
    herdr의 플러그인도 봐보고
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05 · 라운드 1 의 답
    
    그걸 devbrew가 해주는거야 하네스로서 지금 이 서버나 레포를 말하는게 아니야 소비자 대상으로 말한거야
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05 · 라운드 1 의 답
    
    아티팩트로 올려도 될거 같긴해 과한 걱정일수 있지 
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05 · 라운드 2 의 답
    
    다할수는 없어? 하나씩 순차적으로. 지휘를 꼭 나눠야 할거 같다면 말해줘 기반은 herdr로 할거야 
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05 · 라운드 3 의 답
    
    2, html 안만들어도 돼 herdr쪽으로 방향을 틀자 그리고 하나로 모으도록 하고 지금 devbrew 하네스 내에서 이쪽으로 옮길거나 마이그레이션 할거 있음 다 하자
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-05 · 라운드 4 의 답
    
    3, 일단 네이티브 기능을 쓰고 길이 갈라지거나 한곳 없게 잘 통합 시키자 
    
    ### 받은 글 — 직접 친 글 · 사용자 · 2026-12-06 · 라운드 6 의 답
    
    1, 다만 그대로 가져다 쓸지는 좀더 생각해보자 
~~~~
~~~~
    ## 2. 질문 전체
    
    ### 라운드 1
    
    - 물은 것: 대시보드가 모아야 할 작업은 어디까지입니까?
      - 선택지: devbrew 로드맵만 / 이 Mac 의 여러 레포 / 여러 서버와 여러 레포
      - 당신이 답한 것 (적음): 그걸 devbrew가 해주는거야 하네스로서 지금 이 서버나 레포를 말하는게 아니야 소비자 대상으로 말한거야
    - 물은 것: 아티팩트에 민감한 내용을 못 넣는 까닭은 어느 쪽입니까?
      - 선택지: 기계 밖으로 나가면 안 됨 / 남이 볼 수 있으면 안 됨 / 일부만 가리면 됨
      - 당신이 답한 것 (적음): 아티팩트로 올려도 될거 같긴해 과한 걱정일수 있지
    - 물은 것: 「design diagram 을 안 쓰니 잘 못 만든다」 는 어느 뜻입니까?
      - 선택지: 설계에 도표가 없다 / diagram-design 을 안 쓴다 / 둘 다
      - 당신이 답한 것 (라벨): 둘 다
    - 물은 것: HTML 산출물이 생기면 md 는 어떻게 됩니까?
      - 선택지: md 는 정본, HTML 은 보기 / 사람용은 HTML, md 는 최소 / 아직 모름
      - 당신이 답한 것 (라벨): 아직 모름
    
    ### 라운드 2
    
    - 물은 것: 「herdr 의 플러그인도 봐 보라」 는 herdr 를 이 기능의 어느 자리에 두려는 뜻입니까?
      - 선택지: 현황 패널을 herdr 안에 / 상태 데이터의 재료로 / 둘 다 / 참고만
      - 당신이 답한 것 (라벨): 둘 다
    - 물은 것: 배경을 더 보고 싶은 리뷰는 어느 것입니까? (여럿 고를 수 있습니다)
      - 선택지: 문서 리뷰의 지적 처분 / 지휘자가 옮기는 질문 / 코드 리뷰 결과 / 승인 · 머지 게이트
      - 당신이 답한 것 (라벨): 문서 리뷰의 지적 처분, 지휘자가 옮기는 질문, 코드 리뷰 결과, 승인 · 머지 게이트
    - 물은 것: 큰 그림을 잡은 뒤 가장 먼저 손에 잡혀야 할 것은 무엇입니까?
      - 선택지: 로드맵 아티팩트 / 칸반 대시보드 / 리뷰 배경 모드 / 설계문서 도표
      - 당신이 답한 것 (적음): 다할수는 없어? 하나씩 순차적으로. 지휘를 꼭 나눠야 할거 같다면 말해줘 기반은 herdr로 할거야
    - 확인 질문: 라운드 1 의 풀이
      - 내가 읽은 것: 「대시보드 · 칸반 · 아티팩트 산출물은 지금 이 서버나 이 레포의 현황판이 아니라, devbrew 가 하네스로서 자기를 쓰는 소비자에게 내주는 기능이다.」 — 고름
      - 내가 읽은 것: 「민감한 내용 걱정은 과했을 수 있으니 산출물을 아티팩트로 올리는 길을 막지 않는다.」 — 고름
      - 내가 읽은 것: 「도표는 설계문서와 로드맵에 필수로 요구하고, 도표를 그릴 때는 diagram-design 플러그인을 기본으로 쓴다.」 — 고름
      - 내가 읽은 것: 「HTML 산출물이 생긴 뒤 md 를 정본으로 둘지 사람용 글을 줄일지는 아직 정하지 않았고, 조사 뒤 근거를 보고 정한다.」 — 고름
    
    ### 라운드 3
    
    - 물은 것: herdr 패널은 HTML 을 못 그립니다. 「기반은 herdr」 일 때 화면은 어떻게 나눕니까?
      - 선택지: herdr 패널이 입구, 깊은 내용은 HTML / 전부 herdr 패널 안에서 / herdr 는 실행과 상태만, 화면은 HTML
      - 당신이 답한 것 (적음): 2, html 안만들어도 돼 herdr쪽으로 방향을 틀자 그리고 하나로 모으도록 하고 지금 devbrew 하네스 내에서 이쪽으로 옮길거나 마이그레이션 할거 있음 다 하자
    - 물은 것: herdr 를 안 쓰는 소비자는 어떻게 합니까?
      - 선택지: herdr 필수 / 없으면 줄어든 꼴로
      - 당신이 답한 것 (라벨): herdr 필수
    - 확인 질문: 라운드 2 의 풀이
      - 내가 읽은 것: 「herdr 는 현황 패널을 띄우는 자리이자 대시보드에 싣는 상태 데이터의 재료, 둘 다로 쓴다.」 — 고름
      - 내가 읽은 것: 「배경을 더 보여 줄 리뷰는 문서 리뷰의 지적 처분, 지휘자가 옮기는 질문, 코드 리뷰 결과, 승인과 머지 게이트 넷 전부다.」 — 고름
      - 내가 읽은 것: 「갈래를 하나만 고르지 않고 전부 하되 하나씩 순차로 한다.」 — 고름
      - 내가 읽은 것: 「이 기능의 기반은 herdr 다.」 — 고름
      - 내가 읽은 것: 「지휘를 꼭 나눠야 한다고 판단되면 그 사실을 사용자에게 알린다.」 — 고름
    
    ### 라운드 4
    
    - 물은 것: 「herdr 필수」 는 어디까지입니까? 지금 지휘자는 herdr 가 없으면 하위 agent 로 대신 돕니다.
      - 선택지: devbrew 전체가 herdr 필수 / 새 기능만 herdr 필수
      - 당신이 답한 것 (라벨): devbrew 전체가 herdr 필수
    - 물은 것: 리뷰 배경을 herdr 패널에서 본 뒤, 답은 어디서 합니까?
      - 선택지: 패널에서 보고 패널에서 답 / 패널에서 보고 답은 지금 질문 창 / 아직 모름
      - 당신이 답한 것 (적음): 3, 일단 네이티브 기능을 쓰고 길이 갈라지거나 한곳 없게 잘 통합 시키자
    - 확인 질문: 라운드 3 의 풀이
      - 내가 읽은 것: 「화면은 전부 herdr 패널 안에서 보이고 HTML 은 만들지 않아도 된다.」 — 고름
      - 내가 읽은 것: 「현황과 산출물과 리뷰 배경을 herdr 쪽 한 자리로 모은다.」 — 고름
      - 내가 읽은 것: 「지금 devbrew 하네스 안에서 herdr 쪽으로 옮기거나 마이그레이션할 수 있는 것은 전부 한다.」 — 고름
      - 내가 읽은 것: 「herdr 는 필수이고, herdr 를 안 쓰는 소비자는 이 기능을 못 쓴다.」 — 고름
    
    ### 라운드 5
    
    - 물은 것: 원문의 「외부 컴포넌트를 써서 제대로 만들자」 는 herdr 로 방향을 튼 뒤 어떻게 됩니까?
      - 선택지: herdr 부품과 공개 mod 를 쓴다 / 품질 요구만 남긴다 / 접는다
      - 당신이 답한 것 (라벨): 품질 요구만 남긴다
    - 확인 질문: 라운드 4 의 풀이
      - 내가 읽은 것: 「devbrew 전체가 herdr 를 필수로 하고, herdr 없이 도는 대체 경로는 걷어 내 길을 하나로 한다.」 — 고름
      - 내가 읽은 것: 「리뷰의 답을 패널에서 받을지 지금 질문 창에서 받을지는 아직 정하지 않았고, 조사한 뒤 정한다.」 — 고름
      - 내가 읽은 것: 「길이 갈라지거나 빠지는 곳이 없게 하나로 잘 통합한다.」 — 고름
      - 내가 읽은 것: 「일단은 herdr 가 이미 가진 네이티브 기능을 써서 만든다.」 — 고름
      - 내가 읽은 것: 「일단은 Claude Code 가 이미 가진 질문 창으로 답을 받는다.」 — 고름
    
    ### 라운드 6
    
    - 확인 질문: 라운드 5 의 풀이
      - 내가 읽은 것: 「디자인과 UX 는 제대로 만든다는 품질 요구만 남기고, 무엇을 가져다 쓸지는 설계가 근거를 보고 정한다.」 — 고름 — 사용자가 적은 말: 「1, 다만 그대로 가져다 쓸지는 좀더 생각해보자」
~~~~
- **S2** ☑ 선택 (R1 — 공개 갤러리의 칸반 · 보드 후보):
  > 후보부터 살펴본다
- **S3** ☑ 선택 (R1 — 어디까지 세션으로 옮길까):
  > 더 알아보고 정한다
- **S4** ☑ 선택 (R1 — 레포 사실을 근거로 실을까):
  > 싣는다
- **S5** ☑ 선택 (R1 — 모델 · 추론 강도 표시):
  > 범위에 넣는다
- **S6** 🗣 R2 답 (방향 검토 — 기타 칸):
  > 2, Claude Code mod기능도 네이티브 기능에 포함이고 화면도 쓸 수 있어 그리고 열어두도록 해. 파세오나 오르카의 경우는 안하는 쪽인데 이쪽에도 커뮤니티가 있으니까 그리고 레퍼런스들도 반드시 찾도록 하고 그 방향으로 열려있어
- **S7** ☑ 선택 (R3 — Paseo · Orca):
  > 레퍼런스로만 본다
- **S8** 🗣 R3 답 (레퍼런스를 싣는 길 — 기타 칸):
  > 1, 가서 더 찾는다
- **S9** ☑ 선택 (R3 — 숨은 위험 열넷):
  > 전부 싣는다
- **S10** ☑ 선택 (R3 — 리뷰어의 자리):
  > 리뷰어도 세션으로 옮긴다
- **S11** ☑ 선택 (R4 — 필수의 범위):
  > 코어 필수, 앱은 화면과 함께
- **S12** ☑ 선택 (R4 — 넘어가는 길):
  > 진입에서 멈추고 설치 안내
- **S13** 🗣 R4 답 (칸반의 카드와 칸 — 기타 칸):
  > 3 나는 가능하면 표준에 맞게 가면 좋겠어 그리고 뭐를 만들지와 UX적인거는 중요하니 깊게 나랑 잡아가자, 먼저 너의 생각을 이야기해야겠지
- **S14** ☑ 선택 (R4 — 도표 요구 자리):
  > 리뷰 프로필과 로드맵 템플릿
- **S15** 🗣 R5 답 (기타 칸에 덧붙인 말):
  > 그리고 내가 보는 것과 에이전트가 이해하는게 같아야해 설계나 로드맵이
- **S16** 🗣 R5 답 (기타 칸에 덧붙인 말):
  > 그거를 가장 잘 설명해주는게 도표라고 생각하고
- **S17** ☑ 선택 (R5 — 표준):
  > 있는 표준은 다 따른다
- **S18** 🗣 R5 답 (깊게 잡는 단계 — 기타 칸):
  > 1, 그리고 칸반을 이야기했지만 레퍼런스 조사 했자나 더 가져올 부분들 보도록 해 리스팅하고
- **S19** 🗣 R5 답 (리뷰 배경 자리 — 기타 칸):
  > 3, 일단 전문을 보고싶지 않아 나는 핵심을 보고싶다했어 상황을 이해할 수 있게 내가 예시를 줄게 이렇게 하면 구조적으로 내가 선택하는데 잘못된 선택할 문제 없을까? -> 정할 것, 추천, 근거, 위험
- **S20** 🗣 R5 답 (같은 이해 — 기타 칸):
  > 3, 내가 글을 아에 안보겠다는게 아니야
- **S21** ☑ 선택 (R6 — 가져올 부분 목록):
  > 전부 싣고 설계에서 고른다
- **S22** ☑ 선택 (R6 — 표준 조사 결과):
  > 두 층으로 싣는다
- **S23** ☑ 선택 (R6 — 열린 질문 목록):
  > 이대로 닫는다
- **S24** ☑ 선택 (R7 — 빈 곳 조사의 사실):
  > 열린 질문마다 근거로 싣는다
- **S25** ☑ 선택 (R7 — seed 의 전제):
  > 바로잡아 싣는다
- **S26** ☑ 선택 (R8 — 되풀이된 빈 곳):
  > 포화로 보고 종료
- **S27** ☑ 선택 (분해 판단):
  > 나눈다 — 확정 뒤 로드맵 잡기로
- **S28** ☑ 선택 (brief 리뷰 1라운드 — HTML 을 금지로 적을지):
  > 고친다 — 꼭 안 만들어도 된다
- **S29** ☑ 선택 (brief 리뷰 1라운드 — 패널에서 답 받기):
  > 고친다 — 패널 답은 열어 둔다
- **S30** ☑ 선택 (brief 리뷰 1라운드 — 도표 도구와 HTML):
  > 고친다 — 도표 HTML 은 원본으로 인정
- **S31** ☑ 선택 (brief 리뷰 2라운드 — 목표의 네 칸):
  > 고친다 — 네 칸은 예시로
- **S32** ☑ 선택 (brief 리뷰 2라운드 — 모델과 추론 강도의 설정값과 실제 값 견주기):
  > 고친다 — 맞는 목표라고 확인
- **S33** ☑ 선택 (brief 리뷰 2라운드 — 리뷰어를 세션으로 옮기기):
  > 고친다 — 보이는지 확인 뒤 정함
- **S34** ☑ 선택 (brief 리뷰 2라운드 — herdr 필수의 뜻):
  > 고친다 — 터미널 밖 세션도 멈춤
- **S35** ☑ 선택 (brief 리뷰 3라운드 — 화면 자리의 두 읽기):
  > 고친다 — herdr 패널도 열어 둔다
- **S36** ☑ 선택 (brief 리뷰 3라운드 — 다음 단계 절의 덩어리 이름):
  > 바꾼다 — herdr 에서 보이게 하기

## 7. Next Action

분해됨 — docs/superpowers/roadmaps/2026-12-06-artifact-dashboard-brief/roadmap.md

다음 단계는 brainstorming 하나가 아니라 로드맵 잡기(`/spec-distill:roadmap-draft`)다. 로드맵 잡기가 이 결과물을 읽어 에픽 표를 짜고 위 경로에 로드맵을 만든다.

- 따로 승인할 수 있는 덩어리는 다섯으로 보인다 — herdr 필수화와 설치 안내 / 현황 화면(칸반)과 산출물 / 리뷰 배경과 리뷰어가 herdr 에서 보이게 하기(세션으로 옮길지는 확인 뒤 정한다) / 도표와 같은 이해 / 모델 · 추론 강도 표시. 표는 로드맵 잡기가 짠다.
- 갈래는 전부 하되 하나씩 순차로 한다. 지휘를 나눠야 할 조건이 보이면 사용자에게 알린다.
- 무엇을 만들지와 UX 는 설계에서 본체가 먼저 생각을 내고 사용자와 함께 잡는다. 가능하면 표준과 관례에 맞춘다.
