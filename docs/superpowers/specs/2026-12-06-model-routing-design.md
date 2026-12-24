---
name: model-routing
type: design
created_at: 2026-12-06
source_intent: docs/superpowers/intent/2026-12-06-model-routing-brief-context.md
next_phase: superpowers:writing-plans
---

# 모델 고르기 한 곳 · Design

> devbrew 가 모델 · 추론 강도를 싣는 모든 자리(담당자 세션 · 하위 agent · 판정 agent · codex)가 사람이 고치는 설정 한 곳의 등급 표를 읽는다. 등급은 넷(최상 Fable · 센 Opus · 표준 Sonnet · 가벼운 Haiku)이고 종형으로 쓴다 — 주력은 Opus · Sonnet, Fable 은 지시(계획)와 마지막 전체 리뷰에 좁게, Haiku 는 명시한 일에만. 어느 등급을 쓸지는 띄울 때마다 모델이 고른다. 설정 파일이 없으면 내장 기본값(§2 의 값)을 싣고, 설정을 읽지 못하면(등급 모듈이 종료 코드 3 을 내면) 지금 동작 그대로 둔다.

## 목차

- Context / Why · Goals · Non-goals · Anti-goals · Constraints · Approaches
- 설계 §1–§11
- brief 와 달라진 것 · 있는 것 검토 · 상류 · 하류 연계
- Acceptance Criteria · Files to Modify · Verification Plan · Rejected Alternatives · 미룸
- 번호 대조 · Metadata · Handoff Context · 결정 기록

## Context / Why

- 지금 devbrew 의 하위 agent 는 대부분 모델을 싣지 않고 띄운다. 플러그인 규칙이 agent 정의에 `model` 키를 두지 않게 하고(`docs/plugin-authoring.md` 26행), 판정에 들어가는 agent 에는 dispatch 때 모델 인자도 넘기지 않게 한다(27행). 그래서 컨텍스트 쌓기의 조사 agent · 문서 리뷰 엔진 · 통합 리뷰 · qg 리뷰어가 모두 세션 모델을 물려받는다 — 지휘 세션은 대개 Fable 이므로 사실상 전부 Fable 로 돈다.
- 모델 · 추론 강도를 정하는 자리마다 보는 곳이 다르다 — 지휘 지침의 「역할에 맞는 모델을 이름으로」(conductor-dispatch 23행), 해결자의 `review_model`, qg 의 `CLAUDE_CODE_SUBAGENT_MODEL`, codex 의 사용자 설정. 사람이 한 곳에서 보고 바꿀 수 없다(S15).
- 추론 강도는 어디에도 실리지 않는다. Claude Code 에서 Fable 5.2 · Opus 5.5 · Sonnet 5.5 · Haiku 5.5 의 기본 추론 강도는 medium 이고, 사용자 settings 맨 위의 `effortLevel` 은 이 모델들에서 무시된다(«cc-model-config»). 세션과 다른 모델로 뜬 하위 agent 는 세션의 `--effort` 도 받지 않는다(«cc-sub-agents»).
- 사용자는 처음 요청에서 「effort는 다 high」 · 「갈라지지 않게 한곳으로 모으자 그리고 agent만이 아니야」 · 「superpowers도 바꾸진 않을거야」 라고 했고(S1), 설계 대화에서 등급을 넷으로 다시 열고 Fable 을 지시하는 역할에 좁게 쓰기로 했다(결정 기록 B1–B8).

## Goals

- **G1** 모델 · 추론 강도를 싣는 모든 devbrew 자리가 같은 설정을 읽는다 — 하위 agent 만이 아니라 담당자 세션 · 판정 agent 는 등급 표를, codex 는 등급 표가 아니라 설정의 `codex_profile` 이 가리키는 codex 자체 프로필을 따른다. 그 프로필의 모델 · 추론 강도는 사람이 codex 쪽 파일에 적는다(S1 · B7 · D1.2).
- **G2** 등급은 넷이고 종형으로 쓴다 — 주력은 센(Opus) · 표준(Sonnet), 최상(Fable)은 지시(계획)와 마지막 전체 리뷰 · 막힘에, 가벼운(Haiku)은 명시한 일에만.
- **G3** 등급마다 모델과 추론 강도를 사람이 함께 정하고, 추론 강도의 기본은 high 다(S1 · S17). codex 는 이 기본에서 빠진다 — codex 쪽 설정을 따른다(D1.2).
- **G4** 설정은 모든 레포를 다스리고 레포가 덮어쓴다(S6 · S10).
- **G5** 대시보드가 설정값과 실제로 돈 값을 함께 보일 수 있게 설정 파일의 자리와 키를 정해 대시보드 세션에 넘긴다(S13).

## Non-goals

- superpowers 를 고치지 않는다(S1) — superpowers 의 등급 낱말을 devbrew 쪽 지침이 읽는 법만 정한다.
- 지휘 세션 · 사용자 세션의 모델을 설정에 넣지 않는다(S1) — 설계 · 컨텍스트 쌓기 · 로드맵 · 지휘가 도는 세션은 사용자가 고른다.
- 진행을 위해 새 강제 장치(훅 · mod 등)를 만들지 않는다(S24 · S26).
- advisor(Claude Code 의 상담 모델 기능)를 쓰지 않는다(사용자 2026-12-06 「advisor는 쓰진 말자」).
- 하니스의 기본 동작을 덮지 않는다 — 기본 Explore agent · 빠른 모드(`/fast`) · 대체 모델 · 모델 제한(`availableModels`) · auto · plan 모드 · 환경변수 · 이어 연 세션은 그대로 둔다. 바뀐 것은 대시보드의 「실제로 돈 값」 으로 보인다.
- codex 에 모델 · 추론 강도를 실행 인자로 박지 않는다 · 역할별 모델 별칭을 설정에 고정하지 않는다 · Workflow 걸음에 모델 이름을 배선하지 않는다(S12).
- 걷어내는 중인 plugin-audit 의 dispatch 와 Workflow 는 다루지 않는다.

## Anti-goals

- 목적을 세게 이루려고 기본을 망치는 것 — 설정을 읽지 못했는데 무언가를 싣거나, 다른 층을 누르는 수단(`CLAUDE_CODE_EFFORT_LEVEL` · `CLAUDE_CODE_SUBAGENT_MODEL_FORCE` · 강제 settings)을 쓰는 것(사용자 2026-12-06 「목적을 너무 강하게 달성하기 위해 기본을 망치지 말란거지」).
- 지휘 세션의 추론 강도를 사용자 몰래 바꾸는 것 — Claude Code 의 모델별 settings(`modelSettings`)에 값을 써 넣으면 지휘 세션에도 걸린다(Approaches B).
- 필요 없는 곳에 장치 · 지침 · 알림을 더하는 것(사용자 2026-12-06 「뭔가 장치나 지침같은거 필요한 곳에만 가해」).

## Constraints

- 하위 agent 의 모델 칸은 계열 이름(`haiku` · `sonnet` · `opus` · `fable`)만 받는다(«cc-sub-agents» 「On an Agent tool call, the parameter takes a model alias」). 설정의 모델 값도 계열 이름만 쓰고 버전은 적지 않는다(사용자 2026-12-06 「모델에 버전을 적진않지?」). 버전 고정은 `ANTHROPIC_DEFAULT_OPUS_MODEL` 같은 환경변수 몫이다(위험 K3).
- 하위 agent 의 추론 강도 순서: `CLAUDE_CODE_EFFORT_LEVEL` > 호출의 `effort` 인자(Claude Code 2.1.292+) > 정의의 `effort` > 띄운 쪽의 강도 > `CLAUDE_CODE_SUBAGENT_EFFORT` > 세션 강도(«cc-sub-agents»). 세션 강도 순서: `CLAUDE_CODE_EFFORT_LEVEL` > 세션 안 선택 > `--effort` > settings 의 모델별 값 · `effortLevel` > 모델 기본(«cc-model-config»).
- 하위 agent 모델 순서: 설치된 mod 의 `agent.spawn` > 호출 인자 > 정의의 `model` > `CLAUDE_CODE_SUBAGENT_MODEL` > 부모 모델(«cc-sub-agents» · «cc-mods»).
- agent 정의(frontmatter)에 `model` 키를 두지 않는 규칙은 그대로다(위험 K7 · RC1).
- codex 러너는 추론 강도를 실행 인자로 박지 않는다 — 레포 전역 락이 지킨다(위험 K11 · K12 · RC10 · RC27).
- 해결자는 레포 설정 파일(`.devbrew.md`)을 기본 브랜치에 머지된 판에서만 읽는다(`repo_defaults.py`). 지금은 git 레포 밖에서 상수만 쓴다 — 이 설계는 레포 밖에서 레포 설정 파일은 그대로 읽지 않고, 사용자 설정 폴더 층과 내장 기본값을 더해 읽는다(§3 · 위험 K18 · K19 · RC40 · RC43).
- 해결자는 모르는 키 · 층이 받지 않는 키를 만나면 사유를 보이고 멈춘다(spec-distill CHANGELOG 922행).
- 레포 전용 값(경로 · 테스트 명령 · 기본 브랜치 · 브랜치 이름 · 모델)은 박지 않고 도출하거나 설정에서 읽는다. 예외는 하나 — 모델 계열 이름은 해결자의 내장 기본값(§3)에 둔다. 지침 · 문서에는 등급 이름만 쓴다(D1.1).
- devbrew 는 지금 사용자 한 사람이 쓴다 — 옛 키를 읽는 이행 기간을 두지 않는다(사용자 2026-12-06 「devbrew는 나혼자 쓰고있러」).

## Approaches

| 안 | 내용 | 얻음 | 내줌 | 결과 |
|---|---|---|---|---|
| **A. 있는 해결자를 넓히고 스킬이 읽는다** | `repo_defaults.py` 에 사용자 홈 층과 등급 키를 더하고, 등급 값을 내주는 작은 모듈을 새로 둔다. 스킬 · 지침은 띄울 때 그 출력을 모델 칸 · 추론 강도 칸에 싣는다 | 있는 설정 형식 · 층 합치기 · 출처 표시 · 검사를 그대로 쓴다. 레포 덮어쓰기가 이미 된다. 대시보드는 같은 꼴의 파일 둘만 읽는다 | 레포 쪽 값은 기본 브랜치에 머지된 뒤 반영된다(사용자 홈 파일은 바로) | **고름** — 사용자 2026-12-06 「a」 |
| B. Claude Code 설정에 맡기기 | 추론 강도를 `modelSettings` 에, 등급 → 모델 표는 devbrew 문서에 | 추론 강도를 하니스 기본 기능으로 싣는다 | 모델별 settings 는 지휘 세션에도 걸려 사용자가 고른 지휘 세션의 추론 강도를 바꾼다(Anti-goals). 모델과 추론 강도가 두 곳에 나뉜다 | 버림 |
| C. 모델 전용 설정 파일과 스크립트 | 새 파일 · 새 해결자 | 다른 설정과 섞이지 않는다 | 레포 덮어쓰기 · 층 합치기 · 검사를 다시 짓는다. `.devbrew.md` 와 설정 체계가 둘이 된다 | 버림 |

## 설계

### §1 원칙

- **설정을 읽지 못하면 지금 그대로.** 해결자가 사유를 내고 멈추면 모델 · 추론 강도 칸을 싣지 않고 지금처럼 띄우며 그 사유 줄을 보인다. 설정 파일이 없는 것은 읽지 못한 것이 아니다 — 그때는 내장 기본값(§3)을 싣는다(D1.1).
- **하니스 · codex 의 기본 동작을 덮지 않는다.** 띄우는 자리가 원래 받는 칸(Agent 호출의 `model` · `effort`, 세션의 `--model` · `--effort`, codex 의 `-p`)에만 싣는다. 모든 층을 누르는 수단은 쓰지 않는다.
- **장치 · 지침은 필요한 곳에만.** 새 훅 · mod · 알림을 두지 않는다. 스킬 · 지침의 dispatch 자리에 설정 읽기 한 줄과 등급 고르기 규칙을 둔다.
- **규칙의 꼴.** 기본은 표의 등급이고, 일의 모양이 다르면 모델이 판단해 등급을 옮기고 이유를 한 줄 적는다.

### §2 등급 — 넷, 종형

| 등급 | 키 접미사 | 기본 모델 | 기본 추론 강도 | 기본으로 맡는 자리 |
|---|---|---|---|---|
| 최상 | `top` | fable | high | 계획 담당자 세션 · 마지막 전체 리뷰 · 막힘이나 고침 4–5회째의 한 칸 위 · 위험이 큰 판정 |
| 센 | `strong` | opus | high | 구현 담당자 세션 · 여러 파일 구현 · 디버깅 · 글 설명으로 구현 · 컨텍스트 쌓기 조사 agent · 모든 리뷰어와 판정 agent 의 바닥 |
| 표준 | `standard` | sonnet | high | 계획에 쓸 코드가 통째로 있는 구현 과제(옮겨 적기) · 한 파일짜리 기계적 고침 · 레포에서 하나만 찾는 조회 |
| 가벼운 | `light` | haiku | high | 계획 · 과제 글 · 사람이 「haiku」(또는 가벼운 등급)라고 명시한 일만. 모델이 스스로 고르지 않는다 |

- 이름에 `fast` 를 쓰지 않는다 — Claude Code 의 빠른 모드(`/fast`)와 헷갈리지 않게(사용자 2026-12-06).
- Haiku 를 명시한 일에만 쓰는 근거: Claude Code 가 Haiku 를 박아 둔 자리는 보조 agent(`claude-code-guide` · `web-fetch`)뿐이고 직접 정의한 하위 agent · Explore 는 부모 모델을 따른다(«cc-sub-agents»). paseo 는 어느 등급에도 Haiku 가 없다(«paseo»). superpowers 는 「the cheapest models routinely take 2-3× the turns on multi-step work」 라고 적는다(«superpowers-sdd»).

### §3 설정 파일과 해결자

- **자리.** 모든 레포의 바닥은 Claude Code 설정 폴더의 `devbrew.md` — `CLAUDE_CONFIG_DIR` 이 있으면 그 폴더, 없으면 사용자 홈의 `.claude` 폴더(Claude Code 가 설정 폴더를 정하는 기본을 따른다 · 격리 설치 시험도 이 길로 된다 — 내 판단). 레포 루트의 `.devbrew.md` 가 같은 키로 덮는다. 머리말 꼴은 지금 `.devbrew.md` 와 같다.
- **키.**

```
model_top: fable          effort_top: high
model_strong: opus        effort_strong: high
model_standard: sonnet    effort_standard: high
model_light: haiku        effort_light: high
codex_profile: <이름>      # 적었을 때만 codex 에 -p 로 넘긴다
```

- **값 검사.** 모델 값은 계열 이름 넷 가운데 하나, 추론 강도 값은 `low` · `medium` · `high` · `xhigh` · `max` 가운데 하나다. 아니면 해결자가 지금의 잘못된 값과 같은 꼴로 사유를 보이고 멈춘다 — 모델 칸이 계열 이름만 받으므로 띄우는 순간 실패하기 전에 잡는다. Fable 을 어느 칸에 적든 막지 않는다(사람이 정한다 — config driven). `codex_profile` 값은 영문 글자 · 숫자 · `-` · `_` 로만 64자까지이고 첫 글자는 영문 글자 · 숫자다 — 경로 구분자(`/`)와 `.` 은 받지 않는다. 그 이름이 codex 설정 폴더 아래 파일 이름(`<이름>.config.toml`)이 되므로, 레포 설정이 경로 조각으로 그 폴더 밖의 파일을 얹지 못하게 막는다(신뢰 경계 — 레포 `.devbrew.md` 는 남의 레포일 수 있다). `-` 로 시작하는 값은 `codex -p` 뒤에서 codex 옵션으로 읽히므로 받지 않는다.
- **층.** 로드맵 머리말 > 레포 `.devbrew.md` > 사용자 설정 폴더 `devbrew.md` > 내장 기본값. 등급 키 · `codex_profile` 은 로드맵 층이 받지 않는다(내 판단 — 모델은 레포 · 사용자 단위로 충분하다). 사용자 설정 폴더 파일은 등급 키 여덟과 `codex_profile` 만 받는다 — 다른 키(`test_command` · `specs_dir` 등 레포마다 다른 값)는 지금 로드맵 층처럼 「층이 받지 않는 키」 로 멈춘다(내 판단 — 레포 상대 값이 모든 레포에 걸리지 않게). 사용자 설정 폴더 파일은 작업 트리의 그 파일을 바로 읽는다. git 레포 밖에서도 사용자 층과 내장 기본값을 읽는다(위험 K19). **사용자 층의 오류는 등급을 물을 때만 멈춘다** — 사용자 설정 폴더 파일 하나가 모든 레포에 걸리므로, 그 파일의 오류(받지 않는 키 · 틀린 값 · 깨진 머리말)는 등급 키 · `codex_profile` 을 물을 때만 「설정을 읽지 못함」(3)이다. 폴더 · 테스트 명령 · 브랜치 접두 같은 다른 키를 물을 때는 사용자 층 없이 값을 내고 그 오류를 경고 줄로 함께 보인다. 해결자는 오류에 어느 층에서 났는지 표지를 붙여 이 둘을 가른다. 레포 · 로드맵 층의 오류는 지금처럼 어느 키를 묻든 멈춘다(사용자 결정 — D3.4).
- **내장 기본값.** §2 의 값(fable · opus · sonnet · haiku · 모두 high)을 코드의 기본값으로 둔다 — 설치만으로 하위 agent 가 Fable 을 물려받는 일이 멈춘다(사용자 확정 D1.1 — 처음엔 내 판단). `codex_profile` 은 기본값이 없다.
- **출처 표시.** 값마다 어느 층에서 왔는지 지금 해결자처럼 함께 낸다 — 대시보드와 사람이 같은 출처를 본다.

### §4 등급 모듈

- 새 책임은 작은 별도 모듈 하나가 맡는다(`shared/settings/model_tier.py` — 두 플러그인의 `scripts/` 에 심볼릭 링크로 싣는다). 기존 파일에는 진입 한 줄만 둔다.
- 하는 일: 등급 이름 하나를 받아 그 등급의 모델과 추론 강도를 출처와 함께 낸다. `codex_profile` 도 낸다. 층 합치기는 `repo_defaults.resolve` 를 부른다.
- 종료 코드는 해결자의 `get` 과 같은 뜻으로 맞춘다 — 0 값 있음 · 1 값 없음 · 3 설정을 읽지 못함(사유 줄).
- 오류는 층으로 가른다(§3 과 같다). 사용자 층 오류는 등급 키 · `codex_profile` 조회만 막는다 — 오류가 어떤 키에 있든(예: `walk_table` 오타도) 그 조회는 종료 코드 3 이다. 다른 키를 물으면 값을 내고 사용자 층 오류를 경고 줄로 보인다. 레포 · 로드맵 층 오류는 어느 키를 물어도 종료 코드 3 이다.
- quality-gates 도 같은 값을 읽는다. 모듈은 `shared/settings/model_tier.py` 에 있고 두 플러그인의 `scripts/` 에 상대 심볼릭 링크로 싣는다.

### §5 자리마다 모델이 정해지는 길

규칙: 기본은 아래 표의 등급이고, 일의 모양이 다르면 모델이 판단해 등급을 옮기고 이유를 한 줄 알린다. 띄울 때 등급 모듈이 낸 모델 · 추론 강도를 함께 싣는다.

| 자리 | 지금 | 기본 등급 | 모델이 옮기나 | 싣는 칸 |
|---|---|---|---|---|
| 사용자 · 지휘 세션 | 사용자가 고름 | 한 곳 밖 | — | — |
| 계획 담당자 세션(hc) | `--model` 만 · 지침상 Opus | 최상 | — | `claude --model <모델> --effort <강도>` |
| 구현 담당자 세션(hc) | `--model` 만 | 센 | — | 〃 |
| hc 가 없을 때 계획 · 구현 담당자(하위 agent) | 모델만 | 위와 같음 | — | Agent `model` · `effort` |
| 지휘가 보내는 qg 담당자(`general-purpose`) | 「역할을 보고 고른 모델」 | 센 | 위험이 크면 최상 | 〃 |
| qg 리뷰어 — security-reviewer · code-recritic | 환경변수, 없으면 세션 모델 | 센(바닥) | diff 크기 · 위험에 따라 최상 | 〃 |
| 산출물 비평 — artifact-critic · artifact-adversarial | 세션 모델 | 센(바닥) | 〃 | 〃 |
| 문서 리뷰 엔진 — doc-critic · doc-critic-web · doc-recritic (의도 정리 · brief 리뷰 · 설계문서 리뷰) | 세션 모델 | 센(바닥) | 〃 | 〃 |
| 지휘 — integration-reviewer · relay-checker | `review_model`, 없으면 세션 모델 | 센(바닥) | 〃 | 〃 |
| 컨텍스트 쌓기 — coverage-mapper · blind-spot-prober · steelman-builder · open-researcher · saturation-judge | 세션 모델 | 센 | — (포화 판정은 판정이라 바닥 센) | 〃 |
| 컨텍스트 쌓기 — repo-researcher | 세션 모델 | 센 | 레포에서 하나만 찾는 조회면 표준 | 〃 |
| qg 외부 리뷰어 — pr-review-toolkit 의 리뷰어(설치됐을 때) | 모델 인자 없음 — 정의의 `model: opus` 둘 · `model: inherit` 넷 | 센(바닥) | diff 크기 · 위험에 따라 최상 | Agent `model` · `effort` — 정의의 모델을 호출 인자가 덮는다(사용자 결정 B12) |
| codex(qg · 산출물 · 문서 리뷰 러너) | 사용자 codex 설정 | codex 자기 설정 | `codex_profile` 을 적었을 때만 `-p` | 러너 |

- 컨텍스트 쌓기 조사 agent 를 센으로 두는 근거: Claude Code 의 기본 Explore 는 부모가 Fable 이면 Opus 로 돈다(«cc-sub-agents») — 조사 일을 Fable 아래로 두되 Sonnet 까지 내리지 않는다. devbrew 조사 agent 다수가 반론 · 판단을 내고 그 출력이 brief 의 결정에 들어간다.
- 알림은 기본 등급에서 옮겼을 때만 한 줄 낸다 — 판정 agent 도 같다(사용자 2026-12-06 「기본에서 옮겼을 때만 (권장)」). 기본 등급으로 돈 자리는 창에 따로 보이지 않고, 실제 값은 대시보드가 늘 보인다(§9).
- **dispatch 자리 스물한 곳** — Agent 호출 펜스 스물과 지휘의 담당자 대체 틀 하나다(2026-12-06 `subagent_type` 전수). 같은 agent 를 여러 skill 이 띄우면 자리마다 센다.
  - quality-gates `artifact-critique/SKILL.md` — artifact-critic · artifact-adversarial (2)
  - quality-gates `quality-pipeline/SKILL.md` — security-reviewer · code-recritic (2)
  - spec-distill `context-build/SKILL.md` — repo-researcher · open-researcher · coverage-mapper · blind-spot-prober (4)
  - spec-distill `context-build/references/saturation.md` — saturation-judge (1) · `references/steelman.md` — steelman-builder (1)
  - spec-distill `epic-conductor/SKILL.md` — integration-reviewer · relay-checker (2) · `references/qg-review.md` — qg 담당자 `general-purpose` (1)
  - spec-distill `intent-sync/SKILL.md` — doc-critic · doc-recritic (2)
  - spec-distill `reviewing-brief/SKILL.md` — doc-critic-web · doc-critic · doc-recritic (3)
  - spec-distill `spec-review/SKILL.md` — doc-critic · doc-recritic (2)
  - spec-distill `references/conductor-dispatch.md` — hc 가 없을 때 계획 · 구현 담당자를 하위 agent 로 띄우는 틀 (1)
  - qg 외부 리뷰어(pr-review-toolkit)는 이 스물한 곳 밖에서 따로 센다(AC7).

### §6 superpowers 등급 낱말을 읽는 법

superpowers 「Model Selection」 은 모델 이름을 적지 않는다 — 어느 모델이 cheap 인지는 띄우는 쪽이 정한다. devbrew 지침은 아래처럼 읽는다(사용자 2026-12-06 「좋아 권장으로」 — M1).

| superpowers 의 말 | devbrew 등급 |
|---|---|
| cheapest tier · fast, cheap model (계획에 코드가 통째로 있는 옮겨 적기 · 한 파일 기계적 고침) | 표준 |
| standard model · mid-tier (여러 파일 통합 · 디버깅 · 글 설명으로 구현 · **리뷰어의 바닥**) | 센 |
| most capable model (설계 · 마지막 전체 리뷰) | 최상 |
| 고침 4–5회째 「at least one tier above」 · 막힘(BLOCKED) 「more capable model」 | 네 등급 위에서 한 칸 위(표준 → 센 → 최상) |

- 이 읽기는 superpowers 를 고치지 않는다 — superpowers 를 부르는 devbrew 의 넘김 글이 싣는다.
- 싣는 자리: 설계문서 리뷰가 writing-plans 로 넘기는 줄(spec-review 의 넘김 줄 · `brief-handoff.md`)과 지휘가 담당자에게 보내는 글(`conductor-dispatch.md` 의 틀). 단일 세션 흐름은 넘김 줄을 받은 세션이 writing-plans 를 돌고 그 끝에서 고른 실행 방식까지 같은 세션에서 돈다 — `brief-handoff.md` 가 이미 「고른 실행 방식의 마지막 전체 리뷰」 까지 지시하는 것과 같은 길이다. 그래서 계획 문서에는 devbrew 글을 넣지 않는다(내 판단). 계획을 다른 새 세션에서 실행하면 이 읽기가 닿지 않는다 — 그 세션은 superpowers 기본(세션 모델 물려받기를 피하라는 지시)대로 돈다.
- 가벼운 등급은 이 표에 없다 — 명시한 일에만 쓴다(§2).

### §7 판정 agent 규칙

- `docs/plugin-authoring.md` 27행의 「게이트 판정에 들어가면 인자를 넘기지 않는다」 를 바꾼다: 판정에 들어가는 agent 도 모델이 diff 크기 · 위험에 맞춰 등급을 고르되 **센 등급 아래로는 고르지 않는다**. 기본(센)에서 옮겼으면 고른 등급과 이유를 판정 줄 또는 리뷰어 모델 알림 줄에 보인다.
- 이유: 그 규칙은 결과를 만든 쪽(writer)이 자기 리뷰어의 세기를 고르는 구조를 막으려고 생겼다(S30). 바닥이 그 목적 — 쓴 쪽이 리뷰어를 약하게 고르지 못하게 — 을 지키면서 「모델이 고른다」(S27) · 「diff 크기 · 위험에 맞춘다」(S8)를 함께 지킨다(위험 K13 · K14 · K15 · RC23 · RC34 · RC31).
- 26행의 「agent frontmatter 에 `model` 키를 두지 않는다」 는 그대로다.
- qg SKILL 의 「Do not thread a `model:` override into any external dispatch」(402행)는 외부 리뷰어(pr-review-toolkit)에 대한 문장이다. 외부 리뷰어에도 등급 모듈의 모델 · 추론 강도를 싣기로 했으므로(B12) 이 문장을 새 규칙으로 바꾼다 — 그 플러그인 정의의 `model: opus` 와 `model: inherit` 를 호출 인자가 덮는다. 리뷰어 모델 알림 줄(346행 — 위험 K22 · RC3)도 이 규칙에 맞춰 고친다. qg README 의 `CLAUDE_CODE_SUBAGENT_MODEL` 권고(136–149행)는 설정 파일 안내로 바꾼다 — 그 환경변수는 모든 하위 agent 의 기본을 바꾸는 두 번째 「한 곳」 이 된다.

### §8 codex

- 기본은 지금 그대로다 — codex 는 사용자 codex 설정의 모델 · 추론 강도를 쓴다(«codex-config»).
- 사람이 설정에 `codex_profile: <이름>` 을 적으면 그때만 러너가 `-p <이름>` 을 넘긴다. codex 0.172 의 `-p` 는 `$CODEX_HOME/<이름>.config.toml` 을 사용자 기본 설정 위에 얹는 codex 자체 프로필 기능이다. 모델 · 추론 강도는 그 프로필 파일에 사람이 적는다.
- 실행 인자로 모델 · 추론 강도를 박지 않으므로 「핀하지 않는다」 계약과 레포 락이 그대로다(위험 K11 · K12).
- 대상 러너: quality-gates 의 `run_codex_reviewer.sh` · `run_artifact_codex_reviewer.sh` · `run_docreview_codex_reviewer.sh`, spec-distill 의 `run_docreview_codex_reviewer.sh` — 플러그인 경로로는 넷이지만 고칠 파일은 셋이다. 두 `run_docreview_codex_reviewer.sh` 는 `shared/docreview/scripts/` 의 정본 하나를 가리키는 링크다. 그래서 그 정본은 두 플러그인 어느 쪽에 실려도 등급 모듈(§4)과 `codex_profile` 을 찾아야 한다.

### §9 대시보드에 넘길 것

- 대시보드는 설정값과 실제로 돈 모델 · 추론 강도를 함께 보이고, 다르면 표시한다(사용자 2026-12-06 「추천으로」 — OQ15). 빠른 모드 · 대체 모델 · 모델 제한 · 환경변수로 바뀐 것은 여기서 드러난다 — devbrew 는 따로 막거나 알리지 않는다.
- 넘길 것: 설정 파일 두 자리(§3) · 키 열 개의 꼴 · 값마다 출처를 내는 명령(§4). 실제로 돈 값의 출처 후보는 Claude Code mod 의 응답 결과에 실리는 실제 답한 모델(«cc-mods»)이다 — 어디서 읽을지는 대시보드 세션이 정한다(«herdr-app» — herdr mod 의 파일 읽기는 확인 못 함).
- 대시보드에서 값을 고치면 이 두 파일을 고친다 — 레포 `.devbrew.md` 는 머지 뒤 반영된다는 것을 함께 넘긴다.

### §10 `review_model` 삭제

- 해결자의 키 목록(`KEYS` · `TEXT_KEYS` · `ROADMAP_LAYER_KEYS`)과 기본값에서 뺀다(위험 K23 · RC4).
- 지휘 skill 의 「받는 이름일 때만 싣는다」 갈래(epic-conductor SKILL 124 · 131 · 143 · 150행), 지휘 문서(`conducting.md` · `conducting-manual.md` · `conducting-step-5.md` · `conductor-dispatch.md` 25행 · `roadmap-ontology.md`), README 설정 표에서 뺀다.
- 옛 로드맵 `docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/roadmap.md` 머리말의 `review_model:` 줄을 지운다 — 남기면 해결자가 모르는 키로 멈춘다.
- 옛 이름을 읽는 이행 기간은 두지 않는다(Constraints).

### §11 지휘 지침 다시 쓰기

- `conductor-dispatch.md` 「모델 고르기」 네 문장(23–26행)을 바꾼다 — 「등급은 넷이다 … 모델 이름은 문서에 박지 않는다」(위험 K5 · K16 · RC47 · RC18) · 「생각 깊이는 다루지 않고」(위험 K17 · RC20) · 판정 agent 의 `review_model` 문장 · 「역할에 맞는 모델을 이름으로」(위험 K25 · RC19).
- 새 문장: 담당자 · 하위 agent 를 띄울 때 등급 모듈을 읽어 모델과 추론 강도를 싣고, 기본 등급에서 옮겼을 때만 고른 등급과 이유를 한 줄 알린다 · 계획 담당자는 최상, 구현 담당자는 센 · 문서에는 등급 이름만 쓰고 모델 이름은 설정에 둔다 · 한도에 걸렸을 때 등급을 내리는 규칙은 두지 않는다.
- 세션을 띄우는 줄(90–91행)에 `--effort <강도>` 를 더한다 — 빼면 담당자 세션이 기본 medium 으로 돈다.

## brief 와 달라진 것

- brief 의 확정 항목 넷 무리를 설계 대화에서 사용자가 다시 정했다(결정 기록 B1–B8): Fable 금지(C1 · C8 · C14) → 최상 등급으로 좁게 씀 · 가장 센 자리 Opus(C9) → 마지막 전체 리뷰는 Fable · 담당자 Opus(C11 · S13 · S31) → 계획은 Fable, 구현은 Opus · superpowers 세 등급(C12) → 네 등급.
- brief 의 열린 질문 여섯(OQ12–OQ17)을 모두 닫았다 — 번호 대조.
- 브리프가 위험 K21(herdr 로 띄운 세션에 추론 강도 환경변수가 전해지는가)을 남겼다 — 환경변수를 쓰지 않고 `--effort` 로 싣기로 해 묻지 않아도 된다.

## 있는 것 검토

찾은 곳: Claude Code 공식 문서(model-config · sub-agents · settings-reference · env-vars · advisor · fast-mode · workflows · costs — 2026-12-06 조사 담당자 둘) · codex 0.172 도움말 · superpowers 7.0.2 설치본 · 레포의 `plugins/` · `shared/` · `docs/` · 외부 도구(paseo · Aider · Anthropic 엔지니어링 글 · `opusplan`) — 2026-12-06.

| 있는 것 | 쓰는가 | 맞는 곳 | 이유 |
|---|---|---|---|
| `repo_defaults.py` 해결자(레포 안 · 층 합치기 · 출처 · 검사) | 쓴다 — 안을 고친다 | G4 · §3 · AC1–AC3 | 레포 덮어쓰기와 검사가 이미 있다. 사용자 층과 등급 키만 더한다 |
| Agent 호출의 `model` · `effort` 인자(플랫폼 기본 기능 · 공식 · effort 는 2.1.292+) | 쓴다 — 그대로 | G1 · §5 · AC7 | 띄우는 자리가 원래 받는 칸이다 |
| 세션의 `--model` · `--effort`(플랫폼 기본 기능 · 공식 · 이미 `--model` 을 쓴다) | 쓴다 — 그대로 | §5 · §11 · AC6 | 담당자 세션 하나에만 닿는다 |
| codex `-p` 프로필(codex 기본 기능 · 0.172 도움말) | 쓴다 — 그대로 | §8 · AC10 | 박는 값 없이 사람이 적은 codex 설정을 얹는다 |
| superpowers 「Model Selection」(레포가 의존하는 바깥 skill · 공식 저장소 · 7.0.2) | 쓴다 — 방식만 빌린다(낱말 읽기) | §6 · AC12 | 고치지 않는다(S1) |
| `modelSettings`(플랫폼 · 모델별 추론 강도) | 쓰지 않는다 | — | 지휘 세션에도 걸려 사용자가 고른 강도를 바꾼다(Approaches B) |
| `CLAUDE_CODE_SUBAGENT_MODEL` · `CLAUDE_CODE_SUBAGENT_EFFORT` · `CLAUDE_CODE_EFFORT_LEVEL`(플랫폼 · 환경변수) | 쓰지 않는다 | — | 모든 하위 agent · 층을 누른다 — 등급 분기를 죽인다(위험 K9 · Anti-goals) |
| 플러그인 `userConfig`(플랫폼) | 쓰지 않는다 | — | 레포가 덮을 수 없고 Bash 스크립트에 닿지 않는다(위험 K6 · RC45) |
| Claude Code mod `agent.spawn`(플랫폼 · 실험) | 쓰지 않는다 | — | 새 강제 장치를 만들지 않는다(S24 · S26) |
| advisor(플랫폼 · 실험) | 쓰지 않는다 | — | 사용자 2026-12-06 「advisor는 쓰진 말자」 |
| `opusplan`(플랫폼 · 세션 모드) | 쓰지 않는다 — 방식만 참고 | §5 | 한 세션 안에서 바꾸는 방식이다. devbrew 는 단계마다 새 세션이라 띄울 때 고른다 |
| pr-review-toolkit 리뷰어 정의의 `model:`(바깥 플러그인 · qg 가 외부 리뷰어로 부른다) | 덮는다 — 호출 인자 | §5 · §7 · AC7 | 사용자 2026-12-06 「모델·추론 강도 다 싣기」 — 외부 핀을 존중하던 예전 지침보다 등급 표를 앞세운다 |
| paseo 등급표(바깥 레포) | 쓰지 않는다 — 비교만 | §2 | Phase 0 에서 superpowers 를 따르기로 줄였다(S1) |

- 직접 만드는 것: 등급 모듈(§4) 하나 — 등급 이름을 모델 · 추론 강도로 바꿔 주는 기능은 플랫폼에 없고(플랫폼은 모델별 설정만 있다), 레포 덮어쓰기와 대시보드가 읽을 출처 표시가 필요하다. 층 합치기는 있는 해결자를 부른다.
- 새로 들이는 바깥 것은 없다.
- 승인: 방식 A — 2026-12-06 「a」. 위 표의 쓰는 것 · 쓰지 않는 것과 등급 모듈 — 2026-12-06 전체 되비춤에 「좋아」.
- 수용 기준: 고른 것마다 실제로 쓴다(AC1–AC3 · AC6 · AC7 · AC10 · AC12).

## 상류 · 하류 연계

- **받는 곳.** 컨텍스트 brief(`docs/superpowers/intent/2026-12-06-model-routing-brief-context.md`) — 확정 C1–C16, 열린 질문 OQ1–OQ17, 위험 K1–K25 를 받는다.
- **넘기는 곳.**
  - writing-plans — 이 설계문서. 계획이 정할 것은 Handoff Context.
  - 대시보드 세션(`feature/artifact-dashboard`) — 설계가 승인되면 §9 의 내용을 알린다(사용자 S13).
- **되돌아오는 길.** 격리 설치 실측(AC13)에서 `--effort` 나 Agent 의 `effort` 인자가 문서대로 닿지 않으면 §5 · §11 의 싣는 칸으로 돌아와 사용자와 다시 정한다. 구현 중 판정 agent 바닥(§7)이 어느 리뷰 엔진 계약과 부딪치면 구현 담당자가 멈추고 알린다.
- **같은 상태를 읽는 표면.**
  - 설정 파일 두 자리 — 해결자 · 등급 모듈 · 대시보드.
  - 등급 모듈의 출력 — dispatch 자리 스물한 곳(§5) · codex 러너 넷 · 지휘 지침 · 넘김 글.
  - `repo_defaults.py` 의 키 목록 — `check_bundle_coverage.py` 등 해결자를 부르는 스크립트 · 로드맵 머리말 검사 · `roadmap-ontology.md` 의 레포 설정 행.
  - `docs/plugin-authoring.md` 27행 — 리뷰 엔진 dispatch 펜스의 copy-of 사본 검사(`spec-distill:doc-recritic` 이 예로 인용된다).

## Acceptance Criteria

- **AC1** 해결자가 Claude Code 설정 폴더(`CLAUDE_CONFIG_DIR` 이 있으면 그 폴더, 없으면 사용자 홈의 `.claude`)의 `devbrew.md` 를 레포 `.devbrew.md` 아래 · 내장 기본값 위의 층으로 읽는다. 그 파일이 없으면 지금 결과와 같다. git 레포 밖에서도 그 층을 읽는다.
- **AC2** 등급 키 여덟(`model_top` · `effort_top` · `model_strong` · `effort_strong` · `model_standard` · `effort_standard` · `model_light` · `effort_light`)과 `codex_profile` 을 사용자 층 · 레포 층이 받고 로드맵 층은 받지 않는다(받지 않는 키 오류). 모델 값은 계열 이름 넷, 추론 강도 값은 다섯 가지 밖이면 사유를 보이고 멈춘다. Fable 은 어느 칸에서도 받는다.
- **AC3** 아무 설정이 없을 때 등급 값은 최상 fable · 센 opus · 표준 sonnet · 가벼운 haiku · 추론 강도 모두 high 이고 출처가 기본값으로 나온다.
- **AC4** 등급 모듈이 등급 이름 하나에 모델 · 추론 강도 · 출처를 내고, 종료 코드가 0 값 있음 · 1 값 없음 · 3 설정을 읽지 못함(사유 줄)이다. quality-gates 와 spec-distill 이 같은 값을 읽는다.
- **AC5** `review_model` 이 해결자 · 지휘 skill · 지휘 문서 · README · 테스트 · 옛 로드맵 머리말에 없다(CHANGELOG · `docs/superpowers/` 의 지난 기록은 뺀다).
- **AC6** `conductor-dispatch.md` 에 「등급은 넷이다」 의 옛 문장 · 「모델 이름은 문서에 박지 않는다」 · 「생각 깊이는 다루지 않고」 가 없고, 등급 모듈을 읽어 모델과 추론 강도를 싣는 문장 · 계획 담당자 최상 · 구현 담당자 센이 있다. 세션을 띄우는 줄에 `--model` 과 `--effort` 가 함께 있다.
- **AC7** §5 표의 dispatch 자리 스물한 곳과 qg 외부 리뷰어 dispatch 가 등급 모듈의 모델 · 추론 강도를 Agent 호출의 `model` · `effort` 칸에 싣는다. 판정 agent 자리는 센 바닥을 적는다. 알림은 기본 등급에서 옮겼을 때만이다. 설정을 읽지 못하면 두 칸을 빼고 사유 줄을 보인다.
- **AC8** `docs/plugin-authoring.md` 27행이 판정 agent 의 센 바닥 규칙으로 바뀌고 26행은 그대로다. 그 문장을 인용하는 검사가 통과한다.
- **AC9** qg 의 리뷰어 모델 알림 줄이 고른 등급 · 모델 · 추론 강도를 보이고, 「Do not thread a `model:` override」 문장이 새 규칙으로 바뀌고, README 에 `CLAUDE_CODE_SUBAGENT_MODEL` 권고 대신 설정 파일 안내가 있다.
- **AC10** codex 러너 넷이 `codex_profile` 이 있을 때만 `-p <이름>` 을 넘기고, 없을 때 codex 실행 인자가 지금과 같다. 추론 강도 실행 인자 핀이 없다는 레포 락이 통과한다.
- **AC11** 등급 고르기 규칙이 「기본은 표의 등급, 일의 모양이 다르면 모델이 판단해 옮기고 이유를 한 줄 알린다」 꼴로 지휘 지침과 넘김 글에 있고, 가벼운 등급은 명시한 일에만 쓴다는 문장이 있다.
- **AC12** spec-review 의 writing-plans 넘김 줄과 `brief-handoff.md` 와 지휘 담당자 틀이 §6 의 superpowers 낱말 읽기(cheapest → 표준 · mid-tier → 센 · most capable → 최상 · 한 칸 위)를 싣는다. superpowers 설치본 파일은 바뀌지 않는다.
- **AC13** 계획의 첫 과제가 격리 설치(빈 `CLAUDE_CONFIG_DIR`) 실측이다 — (1) 세션 `--effort` 가 settings 의 모델별 값보다 앞서는 것 (2) Agent 호출의 `effort` 인자가 다른 모델로 뜬 하위 agent 에 닿는 것을 재서 결과를 PR 본문에 적는다. 이 과제는 dispatch 자리 · 러너 · 지침을 고치는 어느 과제보다 먼저 돈다. 문서와 다르면 다음 과제로 가지 않고 사용자에게 돌아와 §5 · §11 의 싣는 칸을 다시 정한다(실측을 설계 때에서 계획 첫 과제로 옮긴 것은 사용자가 다시 정했다 — D2.3).
- **AC14** spec-distill · quality-gates 의 판이 올랐고 CHANGELOG 에 항목이 있다. README 설정 절에 설정 파일 두 자리 · 키 · 기본값이 있다.
- **AC15** 머지 전 스위트 대조에 새 실패가 없다.

## Files to Modify

| 파일 | 하는 일 |
|---|---|
| `shared/settings/repo_defaults.py`(정본 — 두 플러그인 `scripts/` 에 상대 링크로 싣는다) | 사용자 설정 폴더 층 · 등급 키 · `codex_profile` · 값 검사 · 레포 밖 분기 · `review_model` 삭제 |
| `shared/settings/model_tier.py`(두 플러그인 `scripts/` 에 상대 심볼릭 링크) | 등급 → 모델 · 추론 강도 · 출처 |
| `plugins/spec-distill/references/conductor-dispatch.md` | 모델 고르기 문장 · 세션 띄우는 줄 · 담당자 틀의 등급 읽기와 superpowers 낱말 읽기 |
| `plugins/spec-distill/skills/epic-conductor/SKILL.md` · `references/qg-review.md` | 통합 리뷰 · 옮김 대조 · qg 담당자의 모델 칸 |
| `plugins/spec-distill/skills/context-build/SKILL.md` · `references/steelman.md` · `references/saturation.md` | 조사 agent 여섯의 모델 · 추론 강도 칸 |
| `plugins/spec-distill/skills/intent-sync/SKILL.md` · `reviewing-brief/SKILL.md` · `spec-review/SKILL.md` | 문서 리뷰 엔진 dispatch 의 칸 · spec-review 넘김 줄 |
| `plugins/spec-distill/references/brief-handoff.md` | superpowers 낱말 읽기 |
| `plugins/spec-distill/references/conducting.md` · `conducting-manual.md` · `conducting-step-5.md` · `roadmap-ontology.md` · `README.md` | `review_model` 삭제 · 설정 안내 |
| `plugins/quality-gates/skills/quality-pipeline/SKILL.md` · `artifact-critique/SKILL.md` · `README.md` | 리뷰어 dispatch 칸 · 알림 줄 · 402행 · 환경변수 권고 |
| `shared/codex/runner_common.sh`(조회 `codex_profile_name`) · `plugins/quality-gates/scripts/run_codex_reviewer.sh` · `plugins/quality-gates/scripts/run_artifact_codex_reviewer.sh` · `shared/docreview/scripts/run_docreview_codex_reviewer.sh` | `codex_profile` 이 있을 때만 `-p` |
| `docs/plugin-authoring.md` | 27행 판정 agent 규칙 |
| `docs/superpowers/roadmaps/2026-10-11-persistent-explore-pm-decompose/roadmap.md` | 머리말 `review_model:` 줄 삭제 |
| 해당 테스트 · `plugin.json` 둘 · CHANGELOG 둘 | 락 갱신 · 판 올림 |

## Verification Plan

1. 해결자 · 등급 모듈 단위 테스트 — 층 넷의 조합 · 값 검사 · 로드맵 층 거부 · 레포 밖 · 설정 폴더 변수.
2. 문서 락 — 옛 문장 부재와 새 문장 존재를 짝으로(부재 락만 두지 않는다).
3. dispatch 자리 스물한 곳 — 모델 · 추론 강도 칸이 있는지 전수로 세는 검사(자리 목록은 파일 밖 기대값과 등호로).
4. codex 러너 — `codex_profile` 유무 두 경우의 실행 인자 비교 · 추론 강도 핀 락.
5. 격리 설치 실측(AC13).
6. 머지 전 스위트 대조.

## Rejected Alternatives

- 세 등급(superpowers 그대로) — 사용자가 등급 넷을 다시 열었다(B4).
- Fable 을 일꾼에서 아예 빼기 — 사용자가 지시하는 역할에 좁게 쓰기로 했다(B1).
- 넷째 등급을 막힘에만(후보 A) · 정한 역할에만(후보 C) — 사용자가 「b」 를 골랐다(B2).
- superpowers 낱말을 글자 그대로 읽기(M2 — cheap → Haiku) — 구현 대부분이 Haiku 가 되어 「Haiku 는 좁게」 와 어긋난다.
- 리뷰어 바닥만 Sonnet — 같은 낱말 「mid-tier」 를 두 가지로 읽게 된다(B6).
- 해결자의 Fable 거절 · 환경변수 알림 · 설계 skill 의 세션 모델 알림 — 필요 없는 장치다(B7).
- `review_model` 옛 이름 이행 기간 — 사용자 한 사람이 쓴다(B8).

## 미룸

구현과 리뷰 중에 찾은 후속 일이다.

| 항목 | 이유 | 받는 곳 |
|---|---|---|
| 해결자 출력 머리 `[spec-distill]` 이 qg 실행에도 보이고, codex 러너는 `codex_profile` 을 적지 않았을 때(rc 1)에도 「값의 출처」 줄이 새어 나온다 | 공유 정본이 플러그인 이름을 박아 두었다 — 보기만 어색하다 | PR #429 (2026-12-07 후속 설계) |
| 사용자 설정 파일에 머리말(`---`)이 없으면 오류 없이 기본값으로 돈다 | 레포 설정 파일은 같은 경우 오류인데, 사용자 설정은 적은 값이 소리 없이 안 먹는다(출처가 「기본값」 으로만 보인다) | PR #429 (2026-12-07 후속 설계) |
| 레포 밖에서 기본값의 출처 라벨이 「설정 파일 못 읽음」 이라고 보인다 | 사용자 설정 파일은 읽었는데 라벨이 못 읽었다고 말한다 | PR #429 (2026-12-07 후속 설계) |
| 등급 모듈의 레포 밖 갈래와 두 진입점(`main` · `tier_values`)의 계약 중복, 테스트만 쓰는 `tier_values` 의 고정된 예외 꼴 | 중복 7줄 정도 — 동작은 같다 | PR #429 (2026-12-07 후속 설계) |
| 옛 키 `review_model` 이 없다는 확인이 옛 두 자리(`test_repo_defaults.py` · `test_epic_conductor_skill.sh`)와 새 부재 락에 겹쳐 있다 | 합치기는 사용자에게 표를 보이고 승인받은 뒤에만 한다 | 사용자 결정 → 합침(2026-12-07 표 승인 · 새 부재 락 하나로) |
| `HOME` 도 사용자 계정 정보도 없을 때 해결자 · 상태줄이 홈 폴더를 찾다 예외로 멈춘다 | 컨테이너에서만 생기고, 등급 모듈은 rc 3 으로 받아 넘긴다 | PR #429 (2026-12-07 후속 설계) |
| qg 에 링크로 실린 `team_layout.py check` 가 `team_check` 를 찾지 못한다 | 지금 부르는 곳이 없어 드러나지 않는다 | 후속 이슈 #418 |
| 문서 비평 codex 러너(`run_artifact_codex_reviewer.sh`)는 공유 러너 함수 파일을 싣지 못해도 알림 없이 `-p` 를 뺀다 | 다른 두 러너는 같은 실패를 사유와 함께 알린다 — 설치본이 깨졌을 때만 생긴다 | PR #429 (2026-12-07 후속 설계) |
| qg · 문서 리뷰 skill 에 「`codex_profile 을 읽지 못해` 줄을 사용자에게 그대로 보인다」 는 규칙이 없다 | 그 줄은 Bash 출력에만 남는다 — 보이는 동작을 더하는 일이라 논의가 먼저다 | PR #429 (2026-12-07 후속 설계) |
| codex 쪽에 없는 프로필 이름을 적으면 codex 가 알림 없이 기본 설정으로 돈다(`codex -p` 실측 rc 0) | codex 의 동작이다 — 러너에서 프로필 파일을 확인하려면 codex 설정 자리 규칙을 더 알아야 한다 | PR #429 (2026-12-07 후속 설계) |
| `codex_profile` 값이 `-` 로 시작해도 받는다(`-c` 가 `codex exec -p -c …` 로 넘어간다) | 값은 사용자 자신이 적고, 막은 `/` · `.` 경계는 뚫지 않는다 — 검사식을 바꾸는 일이라 설계 값 검사 절과 함께 고친다 | PR #429 (2026-12-07 후속 설계) |

## 번호 대조

| 번호 | 반영/기각 | 자리 또는 이유 |
|---|---|---|
| C1 | 반영 | Non-goals(superpowers 를 고치지 않음) — Fable 을 일꾼으로 부르지 않는 부분은 사용자가 다시 정함(B1) |
| C2 | 반영 | §5 · §7 — 판정 agent 도 등급 표 |
| C3 | 반영 | §3 · §4 — 설정 값을 스킬이 읽는다 |
| C4 | 반영 | Constraints · AC13 — 공식 문서를 근거로 정하고, 실측 시점은 설계 때에서 계획 첫 과제로 다시 정함(D2.3) |
| C5 | 반영 | §1 · §3 · §7 · AC7 — 위험 넷(스크립트 설정은 등급 모듈로 스킬이 실음 · 환경변수 안 씀 · 사용자 settings 대신 `effort` 인자 · 호출 인자가 곧 등급 값) |
| C6 | 반영 | §3 — 사용자 설정 폴더 층 |
| C7 | 반영 | §7 — diff 크기 · 위험, 바닥 센 |
| C8 | 반영 | §3 — 레포가 덮어씀. Fable 금지 부분은 다시 정함(B1) |
| C9 | 기각 | 사용자가 다시 정함(B3) — 마지막 전체 리뷰는 Fable. 센(Opus)은 구현 담당자 · 리뷰어 바닥 |
| C10 | 반영 | Non-goals · §2 — 한 곳의 표는 지키고 역할별 별칭 고정 · codex 핀 · Workflow 배선은 버림 |
| C11 | 반영 | §9 · §5 — 대시보드 · config driven. 담당자 Opus 부분은 다시 정함(B5) |
| C12 | 반영 | §3 · §6 — 등급마다 모델을 적고 띄울 때마다 고름. 세 등급 → 네 등급은 다시 정함(B4) |
| C13 | 반영 | §2 · §3 — 모델과 추론 강도 둘 다 설정 |
| C14 | 기각 | 사용자가 다시 정함(B1 · B7) — 금지 검사 없음, Fable 은 최상 등급 |
| C15 | 반영 | §8 — `codex_profile` |
| C16 | 반영 | §1 · §5 — 스킬로, 등급은 띄울 때마다 모델이 고름 |
| OQ1 | 반영 | §5 · §7 |
| OQ2 | 반영 | §3 · §4 |
| OQ3 | 반영 | §5 — Agent `effort` 인자 · 세션 `--effort` |
| OQ4 | 반영 | §8 |
| OQ5 | 반영 | §3 |
| OQ6 | 반영 | §2 — 다시 정함(B3): 설계 · 마지막 리뷰는 최상 |
| OQ7 | 반영 | §5 · §7 |
| OQ8 | 반영 | §3 |
| OQ9 | 반영 | §3 · §11 — 이름은 설정에, 문서는 등급 이름만 |
| OQ10 | 반영 | §5 — 계획 최상 · 구현 센(B5) |
| OQ11 | 반영 | §9 |
| OQ12 | 반영 | §5 — 하위 agent 는 Agent `effort` 인자, 담당자 세션은 `--effort`. 환경변수 · `modelSettings` · `effortLevel` 은 쓰지 않음 |
| OQ13 | 반영 | §7 — 모델이 고르되 센 바닥 · 이유를 보임 |
| OQ14 | 반영 | §3 — 설정 폴더 `devbrew.md` + 레포 `.devbrew.md` · 키 열 |
| OQ15 | 반영 | §9 — 설정값과 실제 값 함께, 다르면 표시 |
| OQ16 | 반영 | §8 — 기본은 codex 자기 설정, `codex_profile` 이 있을 때만 `-p` |
| OQ17 | 반영 | §2 — 표준 sonnet · 가벼운 haiku(명시한 일만) |
| K1 | 반영 | Constraints · §5 — 사용자 settings `effortLevel` 대신 `effort` 인자 |
| K2 | 반영 | Constraints — 모델 순서 |
| K3 | 반영 | Constraints · §3 — 계열 이름만 |
| K4 | 반영 | §1 · Non-goals — 강제 장치 없이 지침과 설정. 옮긴 등급은 이유를 알리고, 실제 값은 대시보드가 보여 신호로 남김 |
| K5 | 반영 | §11 — 「등급은 넷」 문장을 새 표로 |
| K6 | 반영 | 있는 것 검토 — `userConfig` 안 씀 |
| K7 | 반영 | Constraints · §7 — frontmatter `model` 키 금지는 그대로 |
| K8 | 반영 | §5 · AC7 — 모든 dispatch 자리가 값을 실음 |
| K9 | 반영 | Anti-goals · 있는 것 검토 — `CLAUDE_CODE_EFFORT_LEVEL` 안 씀 |
| K10 | 반영 | Non-goals — 하니스의 기본 동작은 덮지 않는다: 모델이 지원하지 않는 강도를 하니스가 내리는 동작도 그대로 둔다. 실제로 돈 강도는 대시보드의 「실제로 돈 값」 으로 보인다(§9) |
| K11 | 반영 | §8 — 사용자 codex 설정을 덮지 않음 |
| K12 | 반영 | §8 · AC10 — 락 그대로 |
| K13 | 반영 | §7 |
| K14 | 반영 | §7 — qg 402행을 함께 고침 |
| K15 | 반영 | §7 — 결정론 스크립트 없이 모델이 고름 · 바닥 |
| K16 | 반영 | §11 |
| K17 | 반영 | §11 |
| K18 | 반영 | §3 · AC1 |
| K19 | 반영 | §3 · AC1 |
| K20 | 반영 | §9 — 실제 값도 보임 |
| K21 | 반영 | brief 와 달라진 것 — 환경변수 대신 `--effort` |
| K22 | 반영 | §7 · AC9 |
| K23 | 반영 | §10 — `review_model` 삭제 |
| K24 | 반영 | §2 · §6 — 마지막 전체 리뷰는 최상 |
| K25 | 반영 | §11 |
| ST1 | 반영 | Non-goals · §2 — 보완(한 곳의 표 유지, 고정 별칭 · codex 핀 · Workflow 배선 버림) |
| RC1 | 반영 | Constraints |
| RC3 | 반영 | §7 |
| RC4 | 반영 | §10 |
| RC7 | 반영 | §6 |
| RC10 | 반영 | §8 |
| RC18 | 반영 | §11 |
| RC19 | 반영 | §11 |
| RC20 | 반영 | §11 |
| RC23 | 반영 | §7 |
| RC27 | 반영 | §8 |
| RC31 | 반영 | §7 |
| RC34 | 반영 | §7 |
| RC40 | 반영 | §3 |
| RC43 | 반영 | §3 |
| RC45 | 반영 | 있는 것 검토 |
| RC47 | 반영 | §11 |
| S1 | 반영 | Context / Why · G1 · G3 · Non-goals |
| S2 | 반영 | §5 · §7 |
| S3 | 반영 | §3 |
| S4 | 반영 | Constraints · AC13 |
| S5 | 반영 | §1 · AC7 |
| S6 | 반영 | §3 · G4 |
| S7 | 반영 | §2 — 최상 등급 Fable(S11 로 바뀌었다가 B3 로 다시) |
| S8 | 반영 | §7 |
| S9 | 기각 | S12 에서 실행 인자 핀을 버림 — §8 |
| S10 | 반영 | §3 · G4 |
| S11 | 반영 | §2 — 센 등급 Opus. 가장 센 자리는 B3 로 다시 정함 |
| S12 | 반영 | Non-goals |
| S13 | 반영 | §5 · §9 · G5 — 담당자 Opus 는 B5 로 다시 정함 |
| S14 | 반영 | §2 · §3 |
| S15 | 반영 | Context / Why |
| S16 | 반영 | brief 와 달라진 것 — 열린 질문을 설계에서 모두 닫음 |
| S17 | 반영 | G3 · §3 |
| S18 | 반영 | Metadata — 포화를 받아 brief 로 |
| S19 | 반영 | §8 |
| S20 | 반영 | Goals(G3) — 추론 강도 근거 S1 · S17 |
| S21 | 기각 | S24 · S26 으로 거둠 — 훅 후보 없음 |
| S22 | 기각 | B1 · B7 — 거부 검사 없음 |
| S23 | 기각 | S24 · S26 으로 거둠 — mod 후보 없음 |
| S24 | 반영 | Non-goals |
| S25 | 반영 | Non-goals |
| S26 | 반영 | Non-goals · §1 |
| S27 | 반영 | §1 · §5 · §7 |
| S28 | 반영 | §5 · §7 |
| S29 | 반영 | §3 · §4 |
| S30 | 반영 | §7 |
| S31 | 반영 | §5 — 구현 담당자는 센. 계획 담당자는 B5 로 최상 |
| «cc-sub-agents» | 반영 | Constraints · §2 · §5 |
| «cc-mods» | 반영 | Constraints · §9 · 있는 것 검토 |
| «cc-model-config» | 반영 | Context / Why · Constraints |
| «cc-env-vars» | 반영 | 있는 것 검토 — 환경변수 안 씀 |
| «cc-workflows» | 반영 | Non-goals · Metadata — Workflow 걸음에 모델 이름을 배선하지 않는다(S12) · plugin-audit 의 Workflow 는 다루지 않는다 |
| «cc-plugins-reference» | 반영 | 있는 것 검토 — `userConfig` |
| «cc-settings» | 반영 | §3 — 층 견주기 |
| «codex-config» | 반영 | §8 |
| «superpowers-sdd» | 반영 | §2 · §6 |
| «paseo» | 반영 | §2 · 있는 것 검토 — 비교만 |
| «herdr-app» | 반영 | §9 |

## Metadata

- brief: `docs/superpowers/intent/2026-12-06-model-routing-brief-context.md` — 리뷰 4라운드(추가 1), codex 는 네 번 모두 사용 한도로 돌지 못함.
- 조사(2026-12-06, 설계 대화): Claude Code 공식 문서 담당자 하나(advisor · 모델별 추론 강도 · 모델이 바뀌는 자리) · 외부 사례 담당자 둘(모델 나누기 · Haiku 쓰임). 레포는 이 세션이 직접.
  - 확인 못 한 것: Workflow agent 의 추론 강도 기본(문서에 없음 — devbrew 흐름에 자리가 없어 재지 않음) · herdr mod 의 파일 읽기 API.
- 계획 나누기: 계획 하나 · PR 하나(내 판단 — 해결자와 dispatch 자리가 같은 키를 주고받아 나누면 중간 상태가 깨진다).
- 판 올림: spec-distill · quality-gates — minor(설정 키가 늘고 동작이 바뀐다).

## Handoff Context

계획이 정할 것:
- 등급 모듈의 이름 · 자리와 quality-gates 가 그것을 싣는 길(`shared/` 링크 규약을 보고).
- dispatch 자리 스물한 곳의 문구 — 한 꼴(설정 읽기 한 줄 + 등급 고르기 규칙 + 두 칸)을 정해 같은 글을 쓰고, 리뷰 엔진처럼 copy-of 사본 계약이 있는 자리는 정본을 고친다.
- 기본 등급에서 옮겼을 때 판정 줄 · 알림 줄에 고른 등급과 이유를 싣는 정확한 꼴.
- 격리 설치 실측(AC13)은 계획의 첫 과제다 — 다른 과제보다 먼저 돌고, 문서와 다르면 멈춘다. 세부 절차에서 지켜야 할 것은 다섯이다.
  1. 임시 폴더를 `CLAUDE_CONFIG_DIR` 로 두고 Claude Code 를 띄운다 — 실제 사용자 설정 폴더를 건드리지 않는다.
  2. 쓰기 전에 격리를 증명한다 — 빈 폴더에서 띄운 세션이 사용자 설정(설치된 플러그인 · settings)을 보지 않는 것을 먼저 확인한다. 증명 없이 쓰면 실제 설정을 고친다.
  3. 그 폴더에서 로그인은 `claude auth login` 으로 따로 한다.
  4. 플러그인은 그 폴더에 마켓플레이스로 설치한다 — 폴더를 소스로 걸면 갱신되지 않아 고친 판이 실리지 않는다.
  5. 잴 것 둘(AC13 의 (1) · (2))은 세션 · 하위 agent 가 실제로 돈 모델 · 추론 강도를 출력으로 확인한다 — 설정값이 아니라 실제 값이다.

## 결정 기록

- B1 · 결정 · 2026-12-06 · Fable 금지(C1 · C8 · C14)를 다시 정함 — Fable 을 아예 안 쓰는 것이 아니라 좁은 범위에서 쓴다. 「fable을 아에 안쓰는게 아니라 이거도 좁은 범위에서는 썼음 좋겠어 … 종형분포로 가야할거 같아」 · 「advisor는 쓰진 말자 … 등급 4개로 가는 방향을 다시 열자」
- B2 · 결정 · 2026-12-06 · 넷째 등급의 범위 — 막힐 때 + 모델이 고른 큰 자리, superpowers 상황에만 한정하지 않음. Fable 은 지휘자처럼 지시하는 역할. 「b, 설계의 경우는 fable이 맞지 않을까 fable은 지휘자에 지정하는거와 같이 지시를 하는 역할이야, 그리고 superpowers의 상황에만 한정하지 말아볼까」
- B3 · 결정 · 2026-12-06 · 가장 센 자리(C9 · OQ6)를 다시 정함 — 마지막 전체 리뷰는 Fable. 「Fable (권장)」
- B4 · 결정 · 2026-12-06 · superpowers 세 등급(C12)을 네 등급으로. B1 의 「등급 4개로 가는 방향을 다시 열자」
- B5 · 결정 · 2026-12-06 · 담당자 Opus(C11 · S13 · S31)를 다시 정함 — 계획 세션은 Fable, 구현 세션은 Opus. 「계획 Fable · 구현 Opus (권장)」
- B6 · 결정 · 2026-12-06 · superpowers 낱말 읽기 M1(cheapest → 표준 · mid-tier → 센 · most capable → 최상), Haiku 는 명시한 일에만, 리뷰어 바닥 센. 「내가보기에 하이쿠는 꼭 써야하는 명시가 아니면 안쓰는거 같기도 하고 그방향으로 가보면 어때 이게 m1인가」 · 「좋아 권장으로」
- B7 · 결정 · 2026-12-06 · 장치는 필요한 곳에만 · 기본을 망치지 않음 — 기본 Explore · 대체 모델 등은 그대로, Fable 거절 · 환경변수 알림 · 설계 알림 뺌, codex 는 기본 그대로에 `codex_profile` 선택. 「2번은 기본으로 그냥 두자 뭘 더하지말고 마찬가지로 뭔가 장치나 지침같은거 필요한 곳에만 가해」 · 「목적을 너무 강하게 달성하기 위해 기본을 망치지 말란거지」
- B8 · 결정 · 2026-12-06 · `review_model` 삭제, 이행 기간 없음. 「review_model 이거는 장치상 갈라진건가 없애자 일단 devbrew는 나혼자 쓰고있러」
- B9 · 결정 · 2026-12-06 · 조사 agent 기본 센(Opus) · 대시보드는 설정값과 실제 값 함께(OQ15) · 등급 이름에 `fast` 를 쓰지 않음 · 추론 강도는 등급마다 사람이 정하고 기본 high · 모델 버전은 적지 않음. 「2번이 오퍼스인데 우리 조사도 그방향으로 가야할지 재볼까?, 그리고 물어본건 추천으로」 · 「에폴트는 같이 지정하고(사람이 정하며 기본 high) 옆의 모드 통해서 눈으로 보고 조정할 수 잇게 가는거지, 그리고 패스트모드랑 햇갈리지 않게해줘」
- B10 · 결정 · 2026-12-06 · 방식 A, 전체 되비춤 승인. 「a」 · 「좋아」
- B11 · 결정 · 2026-12-06 · 등급 알림은 기본 등급에서 옮겼을 때만(판정 agent 도). 검토자 질문을 여쭸다 — 「기본에서 옮겼을 때만 (권장)」
- B12 · 결정 · 2026-12-06 · qg 외부 리뷰어(pr-review-toolkit)에도 모델 · 추론 강도를 싣는다 — 정의의 `model: opus` · `inherit` 를 덮는다. 검토자 질문을 여쭸다(추천은 「손대지 않음」 이었다) — 「모델·추론 강도 다 싣기」
- D1.1 · r1 · adopt · 453ce56b#r1.1 · "고친다(채택) — 기본값 두고 문장 고침 (권장)" — 설정이 하나도 없을 때도 코드에 박은 기본 모델·추론 강도를 모든 자리에 싣기로 했는데, 이것이 「값이 없으면 지금 그대로」와 「값이 없는데 무언가를 싣지 않는다」는 문장과 정면으로 부딪친다.
- D1.2 · r1 · adopt · 53459216#r1.1 · "고친다(채택) — codex 는 프로필 따름 (권장)" — 목표는 codex 도 같은 등급 표를 읽는다고 적었지만, 설계에서 codex 는 등급 표를 전혀 읽지 않고 사람이 적은 codex 프로필 이름만 넘겨받는다.
- D2.3 · r2 · adopt · 89a93115#r2.1 · "고친다(채택) — 계획 첫 과제로 실측 (권장)" — 브리프에서 사용자가 「실측은 설계 때 한다」고 정했는데, 설계는 실측 없이 추론 강도 운반 방법(세션 --effort · Agent effort 인자)을 정했고 실측을 구현 PR 의 머지 직전으로 옮겼다. 이렇게 바꾼다는 사용자 결정은 기록에 없다 (C4 · AC13)
- D3.4 · r3 · adopt · 453ce56b#r3.1 · "고친다(채택) — 등급 물을 때만 멈춤 (권장)" — 사용자 설정 폴더 파일에 등급 키가 아닌 키나 잘못된 값이 하나라도 있으면, 지금 해결자의 값 읽기 명령이 어느 키를 묻든 멈추므로 모든 레포에서 폴더 · 테스트 명령 · 브랜치 접두를 읽는 devbrew 단계가 한꺼번에 멈춘다. 설계는 이 결과를 적지 않았다 (설정 파일과 해결자 절).
- docreview 계수 — spec-distill-59ec298a/2026-12-06-model-routing-design-f9d4d1857c708c68 r1: advice_new=1 · advice_repeat=0 · mc_preexisting_new=0
- docreview 계수 — spec-distill-59ec298a/2026-12-06-model-routing-design-f9d4d1857c708c68 r2: advice_new=4 · advice_repeat=0 · mc_preexisting_new=1
- docreview 계수 — spec-distill-59ec298a/2026-12-06-model-routing-design-f9d4d1857c708c68 r3: advice_new=4 · advice_repeat=1 · mc_preexisting_new=1

### Deferred to plan

| # | 항목 |
|---|---|
| 610572c4#r1.1 | 참고(data_flow) #6-superpowers-등급-낱말을-읽는-법 — 가장 흔한 단일 세션 흐름에서는 넘김 글이 superpowers 낱말을 등급으로 읽는 법만 싣는다. 등급 모듈을 읽어 모델·추론 강도 두 칸을 실으라는 지시가 수용 기준에 없어, superpowers 가 띄우는 일꾼에게 high 가 닿지 않는다. — 고치면: AC12 에 한 구절을 더한다: 「넘김 줄은 등급 모듈을 읽어 고른 등급의 모델과 추론 강도를 Agent 호출의 `model` · `effort` 칸에 함께 실으라고 적는다.」 §6 의 「싣는 자리」 아래에도 같은 문장을 둔다. |
| 34430b74#r2.1 | 참고(component_relations) #4-등급-모듈 — quality-gates 도 같은 값을 읽어야 하는데, 등급 모듈이 기대는 해결자와 그 의존 모듈 셋은 spec-distill 안에만 있다. 두 플러그인이 같은 코드를 싣는 길이 구조 결정인데도 계획에 맡겨져 있다 (AC4) — 고치면: 둘 중 하나를 설계에 적는다. (가) 해결자와 그 의존 셋(legacy_names · roadmap_model · team_layout)을 `shared/` 정본으로 옮기고 두 플러그인이 링크로 싣는다. Files to Modify 에 그 옮김을 넣는다. (나) quality-gates 는 spec-distill 이 설치돼 있을 때만 그쪽 등급 모듈을 부른다. 없으면 §1 대로 지금처럼 띄우고 사유 줄을 보인다. 이때 quality-gates 가 spec-distill 에 기대는 방향이 새로 생긴다는 것을 적는다. |
| b2f304ff#r2.1 | 참고(ambiguity) #4-등급-모듈 — 내장 기본값이 있어 등급 값은 늘 있는데 종료 코드 「1 값 없음」이 언제 나는지 적혀 있지 않다. 등급 이름 하나를 받는 모듈이 codex_profile 을 어떻게 내는지(같은 호출의 추가 줄인지, 따로 부르는지)도 정해져 있지 않다 |
| a231cc98#r2.1 | 참고(ambiguity) #files-to-modify — 고칠 파일 표는 「codex 러너 넷」이라고만 적었지만, codex 절은 실제로 고칠 파일이 셋이고 그중 하나는 shared/docreview/scripts/ 의 정본이라고 한다. 표에 실제 경로 셋을 적어야 계획이 링크 사본을 따로 고치지 않는다 |
| 3d3c6e90#r2.1 | 참고(ambiguity) #모델-고르기-한-곳--design — 문서 맨 위 요약 줄도 「설정을 읽지 못하면(해결자가 사유를 내고 멈추면) 지금 동작 그대로」라고 적어, 등급과 무관한 키의 오류는 값을 막지 않는다는 등급 모듈 절과 어긋난다. 「등급 모듈이 설정을 읽지 못함(종료 코드 3)을 내면」으로 맞춘다 |
| b2c5c807#r3.1 | 참고(tradeoffs) #3-설정-파일과-해결자 — 사용자 설정 폴더 파일은 작업 트리에서 바로 읽으므로 결과를 만드는 agent 도 고칠 수 있다. 판정 agent 의 바닥은 등급 이름(센)으로만 걸려 있어서, 그 파일에서 센 등급의 모델을 낮추면 바닥이 지키려던 「쓴 쪽이 리뷰어를 약하게 고르지 못한다」가 뚫린다. 레포는 같은 이유로 기계 상태 파일을 설정 층에서 이미 뺐다. — 고치면: 고르는 길 둘. (가) 이 위험을 받아들이고 §3 · §7 에 적는다: 사용자 파일은 사람이 가진 파일이고 agent 는 settings 도 고칠 수 있으니 따로 막지 않는다. 판정 agent 의 실제 모델은 대시보드와 qg 리뷰어 모델 줄(늘 찍힌다)로 보인다. (나) 판정 agent 자리에서는 등급을 옮기지 않았더라도 실제로 실은 모델 · 추론 강도와 그 출처 층을 판정 줄에 늘 한 줄 보인다 — 알림을 새로 만들지 않고 판정 줄에 칸만 더한다. |
| b354e737#r3.1 | 참고(feasibility) #4-등급-모듈 — 등급 모듈은 「등급과 무관한 키의 오류는 등급 값을 막지 않는다」고 정했지만, 층 합치기를 맡길 해결자는 모르는 키 하나만 있어도 그 층 전체를 버린다. 그래서 레포 설정 파일에 오타 키가 있으면 그 레포가 덮어 쓴 등급 값이 소리 없이 빠지고 기본값이 실린다 (등급 모듈 절). — 고치면: 오류를 두 종류로 나눠 적는다. (가) 층 전체를 버리는 오류(머리말이 깨짐 · 모르는 키 · 층이 받지 않는 키 · 같은 키 둘)가 등급 키를 가진 층에서 났으면 종료 코드 3(지금 그대로 실행)으로 한다. (나) 키 하나의 값만 틀린 경우(무관한 키의 잘못된 값)만 등급 값을 내고 오류 줄을 함께 보인다. 등급 모듈 절과 AC4 에 이 나눔을 적는다. |
| 0b618227#r3.1 | 참고(testing) #acceptance-criteria — 등급 모듈이 오류를 키에 묶어 가른다는 규칙(무관한 키 오류는 값을 내고 오류 줄을 보인다)에 통과 조건이 없다. AC4 와 검증 계획에는 종료 코드 세 가지만 있고, 무관한 키가 틀렸을 때 무엇이 관측되면 통과인지는 없다. — 고치면: AC4 에 한 문장을 더한다: 「등급과 무관한 키의 값만 틀렸으면 종료 코드 0 으로 등급 값을 내고 그 오류 줄을 함께 보인다. 등급 키 · `codex_profile` 이 틀렸거나 등급 키를 가진 층이 통째로 버려졌으면 3 이다.」 검증 계획 1 에 이 두 경우를 넣는다. 층 통째로 버려지는 경우는 앞의 c1 결정에 따른다. |
| 00f4602b#r3.1 | 참고(ambiguity) #constraints — 제약 절은 git 레포 밖에서는 해결자가 상수만 쓴다고 적었는데, 설정 파일 절은 레포 밖에서도 사용자 설정 층을 읽는다고 적었다. 제약 절이 지금 동작을 말하는지 지켜야 할 규칙을 말하는지 글에 드러나지 않아, 두 문장이 서로 반대로 읽힌다. — 고치면: 제약 절의 그 문장을 「git 레포 밖에서는 레포 설정 파일을 읽지 않고 사용자 설정 폴더 층과 내장 기본값만 쓴다」로 고친다. 지금 동작을 적으려던 것이라면 「지금은 상수만 쓴다 — 이 설계가 사용자 층을 더한다(§3)」처럼 지금과 바뀐 뒤를 갈라 적는다. |

### 정리한 미룸

- 락의 틈 — 줄 중간 `model:` 키 · 변수로 준 `subagent_type` · 거리 락(25 · 30) · 구성상 늘 참인 양성 대조(`test_model_routing_docs.py` 의 ConductorModelSection 둘 포함) · 옛 키 부재 검사의 범위 · 링크를 건너뛰는 단일 정의 락 · 옛 낱말 이중 계수 → 옮김 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
- 사용자 설정 파일을 열 수 없을 때(자리에 폴더 · 권한 없음)의 갈래와 단독 실행 셸 테스트의 `CLAUDE_CONFIG_DIR` 고정이 테스트에 없다 → 옮김 — docs/superpowers/specs/2026-12-23-single-spec-conductor-design.md
