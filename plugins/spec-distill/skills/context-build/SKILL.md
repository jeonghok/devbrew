---
name: context-build
description: >
  사용자가 `/spec-distill:context-build @<기록 경로>` 로 부른다(옛 `@<seed 경로>` 도 받는다).
  Runs the spec-distill problem-space context-build stage and produces a terminal
  context-brief in the intent folder (`intent_dir`). 종료는 커버리지 원장의 floor
  5차원(root-problem/landscape/skepticism/blind-spot/open-questions)이 모두
  closed이고 포화 판정자가 «포화»를 내거나 사용자가 종료를 고를 때, 또는 모델 판단으로 건너뛸 때(건너뜀 줄을 남긴다)이며,
  check_brief.py의 구조적 게이트로 기계적 검증합니다(Law 1).
  Optionally hands the brief to superpowers:brainstorming.
metadata:
  cost_class: variable
argument-hint: "[@<기록 경로> | @<옛 seed 경로> | rough request]"
allowed-tools:
  - Bash(python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" spec-distill context-build)
---

# context-build — 문제공간 Stage (Phase 1)

!`python3 "${CLAUDE_SKILL_DIR}/../../scripts/entry_preflight.py" spec-distill context-build`

## 진입 단계

이 절이 다른 모든 절보다 먼저 돈다. 이 제목 바로 위, 사전 검사 줄이 남긴 자리를 읽고 아래 순서대로 간다. 감시줄 아래에 `[devbrew-switch]` 로 시작하는 줄이 있으면 감시줄이 무엇이든 그 줄들을 고치지 않고 사용자에게 보인다. 감시줄 아래에 `[devbrew-switch] 더 듣지 않는다 — spec-distill 전체(` 로 시작하는 줄이나 `[devbrew-switch] 끄기 변수 표를 읽지 못했다` 로 시작하는 줄이 있으면 그 줄을 보인 뒤 `AskUserQuestion` 으로 계속할지 한 번 묻고, 「계속한다」 를 고를 때만 간다 — 물을 수 없거나 답이 없으면 멈춘다. 질문 `끄던 변수가 켜져 있지만 더 듣지 않는다 — 계속하면 이 skill 이 그대로 돈다(codex · 웹 조사로 내용을 보내거나, 남의 코드를 돌리거나, PR 에 글을 올릴 수 있다). 계속할까?` · 선택지 `계속한다` · `멈춘다`. (추천을 달지 않는다 — 꺼 두었다고 믿던 일을 다시 돌릴지는 사용자가 고른다)

### 1. 감시줄 판독

| 그 자리의 내용 | 동작 |
|---|---|
| `[devbrew-entry] ok …` | 1.5 로 간다. 그 줄의 `root=` 값을 2 에서 쓴다 |
| `[devbrew-entry] error …` | 사전 검사가 실패했다는 것과 `reason=` 값을 알리고 멈춘다. 컨텍스트 쌓기를 시작하지 않는다 |
| `[shell command execution disabled by policy]` | `disableSkillShellExecution` 정책이 사전 검사를 막았다는 것을 알리고 멈춘다. 컨텍스트 쌓기를 시작하지 않는다 |
| 감시줄 없음 · 그 밖 | 그 자리에 감시줄이 없어(치환 실패 · 출력 소실) 사전 검사 결과가 없다는 것과 정책 설정과는 무관하다는 것을 알리고 멈춘다. 컨텍스트 쌓기를 시작하지 않는다 |

### 1.5 의존 확인

아래 펜스를 Bash 로 한 번 돌린다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
python3 "$SD/scripts/check_deps.py" entry --plugin-root "$SD" --need python,git
```

| 결과 | 동작 |
|---|---|
| rc 0 (`[devbrew-deps] ok …`) | 2 로 간다 |
| rc 3 (`[devbrew-deps] 멈춤 …`) | 펜스 출력을 그대로 보이고 멈춘다. 컨텍스트 쌓기를 시작하지 않는다 |
| 그 밖 | 필요한 프로그램을 확인하지 못했다는 것과 종료 코드를 알리고 펜스 출력을 보인 뒤 멈춘다. 컨텍스트 쌓기를 시작하지 않는다 |

### 2. `@경로` 풀기

받은 인자의 앞뒤 공백을 걷은 값이 `@` 로 시작하는 **공백 없는 한 토큰**일 때만 이 단계가 발동한다. 문장 중간에 `@` 가 섞인 입력은 건드리지 않는다. `@` 로 시작하는데 공백이 섞였으면 풀지 않고, 받은 `@…` 에 공백이 있다는 것과 공백 없는 경로 한 토큰으로 다시 부르라는 것을 알리고 멈춘다. 컨텍스트 쌓기를 시작하지 않는다.

발동하면 `@` 를 뗀 경로를 감시줄 `root=` 기준으로 풀어 **절대경로로** Read 도구에 넘긴다. 절대경로가 왔는데 Read 가 실패하면, 같은 문자열을 `root=` 기준 상대경로로 보고 한 번 더 시도한다. Read 출력에서 줄번호·탭 접두를 뗀 **파일 원문 전체(frontmatter 포함)** 가 「풀린 입력」이다. 대화형에서 같은 파일이 따로 첨부되더라도 「풀린 입력」의 출처는 이 Read 결과다.

Read 가 끝내 실패하면(파일 부재 · 경로가 디렉토리 · 권한 등), `@` 경로를 읽지 못했다는 것 · 시도한 절대경로 모두 · 관측한 사유 · 그 파일을 만든 워크트리 디렉토리에서 세션을 열었는지 확인하라는 것을 알리고 멈춘다. 컨텍스트 쌓기를 시작하지 않는다.

**seed 면 원문 기록의 경로를 한 줄로 낸다.** 「풀린 입력」의 frontmatter 에 `type: intent-seed`(옛 기록은 `interview-seed`)가 있으면, audit 경로는 글자를 직접 짓지 않고 `scripts/raw_source.py` 가 낸 판결 줄에서 받는다 — 3.6 의 판결을 처리한 뒤 `state-file.md` 의 「원자료 — 판결 뒤」 펜스가 낸다(모듈이 같은 디렉토리에서 파일명 끝의 `.md` 를 `.audit.md` 로 바꾼 자리를 찾고, seed frontmatter 의 `audit_file:` 은 따라가지 않는다). 그 판결로 컨텍스트 쌓기에 들어가기 전에 아래 한 줄을 그대로 낸다:

> `[spec-distill] seed 원문 대조: seed=<seed 절대경로> · audit=<audit 절대경로>`

판결이 찾음이 아니면 `audit=없음(<판결 줄의 사유>)` 로 낸다. 이 줄은 「풀린 입력」에 넣지 않는다 — 「풀린 입력」은 seed 전문 그대로이고 상태 파일의 `## 풀린 입력` 블록이 된다(이어 가기에 쓰인다 — seed 는 모델이 줄인 글이라 brief §6 의 `S1` 에는 원자료가 실린다). `references/seed-input.md` 의 seed 입력 규약이 이 줄의 두 경로로 문장마다 출처와 확인을 가른다.

발동하지 않았으면 「풀린 입력」은 이 skill 이 받은 인자 그대로다(비어 있을 수 있다).

### 3. trivia 판정

「풀린 입력」의 frontmatter 에 `type: intent-seed`(옛 기록은 `interview-seed`)가 있으면 이 단계를 건너뛴다(`type: context-state`, 옛 `interview-state` 도 같다). 아니면 `${CLAUDE_PLUGIN_ROOT}/references/trivia-escape.md` 를 읽고, 「풀린 입력」을 그 파일의 기준과 예시로 판정한다. 해당하면 그 파일의 질문을 `<command>` = `spec-distill:context-build` 로 채워 띄웁니다 — 「그대로」면 그 파일의 안내를 알리고 컨텍스트 쌓기를 시작하지 않습니다. 「전체 과정으로」면 3.5 로 갑니다.
「풀린 입력」의 머리에 `type: intent-record`(의도 맞추기 기록)가 있어도 이 단계를 건너뛴다.

### 3.5 seed 아닌 입력에 대한 조언

「풀린 입력」의 frontmatter 에 `type: intent-seed` · `type: context-state`(옛 기록은 `interview-seed` · `interview-state`) 둘 다 없으면 `/spec-distill:intent-sync` 을 먼저 거치면 첫 턴이 정리된 상태로 시작한다는 것과 지금 그대로 진행해도 된다는 것을 알린다. **막지 않는다.**
「풀린 입력」의 머리에 `type: intent-record` 가 있으면 의도 맞추기를 거친 입력이다 — 이 안내를 하지 않는다.

### 3.6 상태 파일

펜스 앞에 `ARG_PATH='<2 에서 Read 한 절대경로 — @ 가 발동하지 않았으면 빈 값>'` 한 줄을 붙여 같은 Bash 호출로 돌린다. 그 경로에 작은따옴표 · 줄바꿈 · 제어 글자가 있으면 셸에 붙이지 말고 그 사유를 보이고 멈춘다 — 작은따옴표 리터럴을 깨는 글자는 이것뿐이다(값은 펜스 안에서 큰따옴표로만 쓰인다). 그 글자를 뺀 이름으로 바꾸라고 알린다. 「이어 감」 의 후보 경로도 같은 확인을 거친다. 마지막 줄이 판결이다 — `context-state: REJECT …` 면 그 줄을 보이고 멈춘다. 마지막 줄이 `context-state:` 판결이 아니면 그 출력을 보이고 멈춘다. 마지막 줄의 판결마다 동작은 아래 `Read` 줄의 state-file.md 에 있다.

<!-- context-state-entry:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
python3 "$SD/scripts/interview_state.py" entry --arg "${ARG_PATH:-}" --session "$(python3 "$SD/scripts/state_path.py" session-id || true)"
```
<!-- context-state-entry:end -->

```
Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/state-file.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

판결이 `NEW-SEED` · `ASK` 의 「새로 시작」 · `NEW` 면 상태 파일을 만들기 직전에 아래 파일을 읽고 따른다 — 기본 브랜치나 detached HEAD 위면 워크트리를 한 번 묻는다. 루트 변수 · 절대 경로 확인은 위 `Read` 줄과 같다.
의도 맞추기 기록으로 시작한 진입(`NEW-RECORD` · 기록으로 부른 `ASK` 의 「새로 시작」 · 기록을 경로로 받은 `NEW`)은 `worktree-entry.md` 를 따르지 않는다 — 의도 맞추기가 이미 워크트리를 물었다. 기록으로 시작했는지는 판결 줄(또는 그 stderr 줄)의 `record=` 나 풀린 입력 머리의 `type: intent-record` 로 안다.

```
Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/worktree-entry.md
```

### 3.7 의도 맞추기 기록을 받았을 때

「풀린 입력」(이어 가면 상태 파일의 `## 풀린 입력` 블록)의 머리에 `type: intent-record` 가 있거나 상태 파일 머리에 `intent_record:` 칸이 있으면, 본 절차에 들어가기 전에 아래 파일을 읽고, 첫 라운드 질문 전에 그 파일의 「싣지 못할 줄 거르기」 절대로 기록을 검사한다 — 기록의 어느 줄이 사용자의 말이고 어느 줄이 모델의 글인지, 첫 라운드와 첫 조사에 무엇을 싣는지가 거기 있다.

```
Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/record-input.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

### 4. 본 절차로

아래 절들을 진행한다. 이 skill 과 그 references(`seed-input.md` · `finishing.md`)가 말하는 「풀린 입력」은 2 의 결과다(3 에서 `force` 를 뗐으면 그 나머지 · 3.6 판결이 RESUME 이면 그 상태 파일의 `## 풀린 입력` 블록 — `state-file.md`). 「풀린 입력」이 비어 있으면 «라운드 규약»의 인자 없는 경로로 시작한다.

당신은 spec-distill의 컨텍스트 쌓기 stage를 진행 중입니다. 이 stage는 *받아적는* 문답이
아니라 **강한 문제공간 stage**입니다. 매 라운드 묻되, 종료는
**커버리지 원장의 floor 5차원**(root-problem/landscape/skepticism/blind-spot/open-questions)이 **모두 `closed`**이고
포화 판정자가 «포화»를 내거나 사용자가 종료를 고를 때, 또는 모델 판단으로 건너뛸 때(건너뜀 줄을 남긴다)만 허용됩니다(`## 조사 상한 · 포화 판정`) — landscape·skepticism 등
통과 의례 메커니즘이 각 차원을 채우는 수단이며, `check_brief.py`가 이를 기계적으로 검증합니다(Law 1 구조 게이트).

산출물은 `spec.md`가 아니라 **context brief**(다음 단계에 넘기는 meta-prompt)이며, 이
brief는 **단독 완결 terminal 산출물**입니다 — superpowers가 있으면 하나짜리 일을 리더로 넘길 수 있는 레포에서는 리더로, 아니면 기본으로 brainstorming으로
넘기고(optional — 일의 모양이 다르면 끝 게이트의 둘째 질문으로 다른 다음 단계를 고른다), 없으면 brief 자체로 완료합니다.

## State location

의도 폴더(`intent_dir`)의 `<날짜>-<주제>-context.state.md` — 옛 꼴 상태 파일로 이어 온 일은 그 파일의 폴더 · 줄기 그대로. 작업 트리의 추적 파일(`### 3.6`). 끝날 때 brief · audit 와 함께 커밋한다.
State frontmatter schema: (첫 두 키 `type` · `seed` 는 `state-file.md` 가 정한다)

```yaml
---
session_id: <uuid>
phase: 1
coverage:                            # 커버리지 원장 (floor 5 + derived[]). 종료 driver.
  floor:
    root_problem:   {status: open, evidence: "", reopened: 0, reopen_log: []}
    landscape:      {status: open, evidence: "", reopened: 0, reopen_log: []}
    skepticism:     {status: open, evidence: "", reopened: 0, reopen_log: []}
    blind_spot:     {status: open, evidence: "", reopened: 0, reopen_log: []}
    open_questions: {status: open, evidence: "", reopened: 0, reopen_log: []}
  derived: []                        # 주제-도출 차원 ({name, rationale, status, evidence, reopened, reopen_log})
orchestration:                       # orchestrator 소유, agent read-only
  focused_dimension: null            # 현재 probe 대상 차원 이름 또는 null
  research_dispatches: {coverage_mapper: 0, blind_spot_prober: 0, steelman_builder: 0, repo_researcher: 0, open_researcher: 0}  # 조사 agent 호출 수
  research_limit: <int>              # 조사 호출 상한 — 시작값 DEVBREW_SPEC_DISTILL_RESEARCH_LIMIT(기본 60), 연장마다 더한다
  saturation_limit: <int>            # 포화 판정 상한 — 시작값 DEVBREW_SPEC_DISTILL_SATURATION_LIMIT(기본 5), 연장마다 더한다
  research_log: []                   # 조사마다 {n, device, round, batch, changed: [OQ…], opened: [OQ…], summary}
  saturation_log: []                 # 판정마다 {k, round, verdict, basis, gaps: […], user_choice: S<n> | null} · 판정 불가 {k, round, verdict: unavailable, reason, user_choice}
  open_decisions: []                 # 결정의 유일한 거처 — OQ<n> 의 산출자. 시작은 빈 목록이고 항목 형식은:
  #   - id: OQ<n>                    # 발급 시 순증 (라운드 규약 «다음 결정»)
  #     text: "<한 줄>"
  #     dimension: <차원 이름>        # 어느 커버리지 차원에 속하는가
  #     status: open                 # open | resolved
  #     resolved_by: null            # resolved 면 그 사용자 발화 S<N>
trivia_escape_armed: false
user_statements: []                  # 매 round 끝 append. 판정 없음 — 확정은 종료 게이트가 결정.
confirm_repost_count: 0              # 종료 확정 확인 재제시 횟수 (상한 2, Unbounded-autonomy 가드)
---
```

State body: 각 라운드의 `## R<n>` 기록(«라운드 규약» 형식) + 조사 산출 원문(`### 조사 <n> — <장치> · R<round> · 묶음 <b>` 아래 verbatim, 경로만 아래 「경로 적기」 대로 — 포화 판정자의 입력이라 요약으로 바꾸지 않는다) + `## audit §2 대기 줄`(게이트가 읽는 사건 줄 — `references/saturation.md` 가 정한다).

**`open_decisions[]` 의 생명주기.** 발급은 orchestrator 가 «다음 결정» 블록을 쓸 때 그 문장에
`OQ<n>` 을 붙이는 것이다(새 결정이면 새 번호 — 순증, 컨텍스트 쌓기 안에서만 유일 — 이어가는 결정이면 기존 번호).
`status: open → resolved` 는 사용자 발화로만 바뀌고 **해결돼도 목록에서 지우지 않는다.** 종료 시
`status: open` 인 것이 payload §3 Open Questions 로, **전량**이 §0 결정 목록으로 직렬화된다 — §0 이
상위집합이고 §3 이 그 중 열린 것이다. `RC<n>` 은 별 state 키를 두지 않는다: V1 이 붙이고 audit §5 의
확인 줄이 곧 레지스터이며, 확인 줄 없는 `RC<n>` 은 게이트가 red 로 잡는다.

**Secret 기록 금지** (P21): 사용자 답변에 token/key/credential 패턴 감지 시 placeholder로 치환 후
기록합니다. **치환 토큰은 `<REDACTED>` 또는 `<REDACTED:라벨>` 형태**로 씁니다(다른 허용 형태:
`<SECRET:...>` · `<TOKEN:...>` · `<KEY:...>` · `<CREDENTIAL:...>` · `<PLACEHOLDER:...>`).
`check_verbatim_coverage.py`가 payload §6 ∪ audit §6 원문 대조에서 **이 토큰 집합**을 보고 L2를 advisory로 강등하므로,
다른 형태로 치환하면 정당한 치환이 red로 잡혀 brief 리뷰에 들어갈 때 막힙니다(fail-closed 방향).

**경로 적기**: 상태 파일과 audit 은 커밋된다. 파일 경로는 지금 작업 트리 안이면 레포 루트 기준 상대경로로, 그 밖의 홈 폴더 아래면 `~/` 로 시작하게 적는다. 조사 agent 가 돌려준 글도 경로만 이렇게 바꾸고 나머지는 글자 그대로 옮긴다.
사용자의 말(`user_statements` · `## 풀린 입력`)은 바꾸지 않는다.

## 라운드 규약 — 지금 이해 · 다음 결정 · 질문

이 절의 틀은 상태 파일에 적는 라운드 기록의 꼴이다. 권하는 선택지가 없으면 그 이유를 상태 파일의 «추천: 없음 — <이유>» 에 적는다. 라운드마다 사용자에게 아래를 알린다.

- 이번 라운드에 확인한 사실과 바뀐 것 — 레포에서 본 것인지 웹에서 본 것인지.
- 조사 agent 를 몇 번 불렀고 상한이 얼마인지, 이 라운드에 본체가 직접 조사한 수.
- 사용자에게 묻지 않고 직접 확인해 답한 질문(3-path routing 의 경로 (a))과 찾은 답 — 사용자가 그 답을 뒤집을 수 있고, 뒤집으면 새 발화가 이긴다.
- 다음으로 밀린 질문 하나하나.
- 글에 싣지 않고 줄인 그 라운드의 확인 사실이 몇 개인지와 달라고 하면 그 원문을 보인다는 것 — 전문은 state 본문 그 `## R<n>` 의 «지금 이해» 아래에 그대로 적고, 사용자가 달라고 하면 그 원문을 보인다.
- 닫았던 차원을 다시 열었으면 그 차원과 사유.
- 조사 agent 를 여럿 함께 띄웠으면 무엇을 왜 함께 띄웠는지.
- 무엇을 정하는 질문인지, 고르는 데 필요한 용어와 기술 사실, 선택지마다의 설명. 권하는 선택지가 있으면 무엇을 권하는지 알린다. 그 질문이 사용자의 선호 · 우선순위 · 제약을 묻는 것인지, 문제의 본질이나 근본 원인을 묻는 것인지도 알린다.
- 확인하지 못한 주장은 확인하지 못했다는 것, 바로잡은 믿음은 무엇이 무엇으로 바뀌었는지.

```markdown
## R<n>

### 지금 이해
<확인한 사실과 그 라운드에 바뀐 것 — 한두 문장(사용자 문제 서술은 다시 쓰지 않는다). 코드·문서에서 확인한 사실(경로 a)과
 외부 근거(landscape·premortem)가 있으면 여기 싣는다. 재개방이면 «→ <차원> 재개방: <사유>». 끝줄 «조사 호출 <n>/<limit> · 이 라운드 본체 직접 <e>», 있으면 그 아래 «사실로 보고 직접 답한 질문 <N>개 — …» · «밀린 질문 <N>개 — …» · «줄인 사실 <N>개»>

### 다음 결정
OQ<n>: <무엇을 정하는지 한 줄> · 추천: <권한 선택지 이름 | 없음 — <이유>>

### 질문
<본문>
<선택지마다 한 줄 — 「<라벨>」 — <설명>>

### 답
→ S<m>
```

- `## R<n>` 은 1부터 순증한다.
- 이슈나 문서로 시작했으면 첫 라운드의 질문 본문에 배경을 붙인다. 의도 맞추기 기록으로 시작했으면 붙이지 않는다(`${CLAUDE_PLUGIN_ROOT}/references/epic-briefing.md` 「다른 다섯 자리」).
- 라운드마다 AskUserQuestion 1회다. 기본은 질문 1개이고, 서로 기대지 않는 결정이 둘 이상이면 같은 호출에
  질문을 여럿 묶을 수 있다(질문 도구가 받는 수까지) — 묶으면 «다음 결정»에 그 OQ 를 모두 적고 답마다
  `S<m>` 을 하나씩 기록한다.
- 상태 파일의 `### 질문` 아래에는 본문과 함께 선택지와 그 설명을 적는다. 기계 검사는 없다.
- **되묻기** — 직전 답이 보류(«모르겠다/둘 다/아무거나»)·한 단어·이유 없는 추천 수락·근거 없는 단정이면,
  그 라운드의 질문은 이유·사례·실패 조건 중 하나를 되묻고 모델의 추측을 선택지 하나로 둔다.
  같은 주제를 연속 두 번 되물은 뒤에도 약한 답이면 답을 그대로 기록하고(보류는 «사용자 발화
  기록» 표대로 §3 Open Questions 로도 이월) 다음 질문의 선택지에 「이 주제를 더 파기」를 둔다 — 더 팔지는 사용자가 연다. 그 차원을 자동으로 닫지 않는다.
- **한 라운드에 겹치면** 되묻기 → 외부 근거 처분(landscape·premortem 출력을 받아들일지) → 새 결정 순서로
  앞선 하나가 그 라운드의 질문이 되고, 나머지는 다음 라운드의 «다음 결정»으로 넘어간다 — 서로 기대지 않는
  결정은 위 규칙대로 같은 호출에 묶을 수 있다 — 되묻기는 직전 답에 기대므로 묶지 않는다. landscape·
  blind_spot 은 그 처분 S 로만 닫힌다. 넘어간 질문은 그 라운드 «지금 이해»에 적고 하나하나 알린다 — 숨은 후순위를 두지 않는다.
- **steelman 절차의 질문** — `references/steelman.md` 가 사용자에게 묻는 질문은 전부 그 파일의 규약(라벨·시점)을
  따르고 각각 `## R<n>` 한 라운드로 기록한다. 이 절의 질문 수·
  «추천: <권한 선택지 이름 | 없음 — <이유>>»·겹침 순서는 그 질문들에 적용하지 않으며, steelman 절차가 진행 중이면 그 질문이 겹침
  순서보다 앞선다.
- **인자 없이 `/spec-distill:context-build` 를 부른 경로의 R1** 은 seed 도 직전 답도 없으므로 «지금 이해»를 «아직 없음»으로 상태 파일에 적고,
  무엇을 다룰지 묻는다. coverage-mapper 첫 dispatch 시점은 아래 coverage-mapper 절이 정한다.
- 답은 `user_statements` 에 `S<m>` 하나로 append 한다(선택지 = `chosen`, «기타» 자유 입력 = `verbatim`). 한 답에 고른 것과 적은 말이 섞였으면 S 둘로 적는다 — 고른 라벨들은 `chosen` 인 S 하나, 직접 적은 말은 `verbatim` 인 S 하나이고 둘은 같은 라운드다(적은 말은 그 S 에 글자 그대로만 남는다).
  번호 공식은 «사용자 발화 기록» 절 그대로.
- **V1 검문소 — 조사 주장을 «지금 이해»에 싣기 전에.** 계약(`## 조사 주장 계약`)이 산출한
  `repo_claims[]` 항목마다 orchestrator 가 자기 `Read`/`Grep` 으로 ① 경로 실재 → ② 앵커 실재 →
  ③ **주장이 그 자리와 맞는가**(구현을 읽는다 — 인덱스·목차·description 필드만 읽고 판정하지
  않는다) 를 확인하고 ④ 결과를 {확인, 반증, 미확인} 중 하나로 정한 뒤 ⑤ `id: RC<n>` 을 붙여 그 라운드의
  state `## R<n>` «지금 이해» 아래에 한 줄로 적는다(종료 때 audit §5 로 옮겨진다): `- 확인 RC3 — 확인 — <경로>#<앵커> — 주장과 일치` /
  `- 확인 RC4 — 반증 — <경로>#<앵커> — 그 자리는 <실제>이고 주장은 <주장>이었다` /
  `- 확인 RC5 — 미확인 — <경로>#<앵커> — <왜 확정하지 못했는가>`. `미확인` 은 라벨로 **보인다** —
  조용히 흡수하지 않는다. 이 검문소는 **steelman trigger 와 DEVBREW_SPEC_DISTILL_DISABLE_WEB 어느
  것에도 종속되지 않는다.** steelman 경로는 `references/steelman.md` Step 2 가 V1 의 특수 경우이므로
  두 번 확인하지 않고, 판정만 audit §3 `ST<N>` 과 확인 줄 자리 양쪽에 적는다. 판정이 `반증` 이면 그 항목이
  닿는 확정을 payload §5 에 *원래 / 재결정 / 근거* 세 칸으로 남기고(재결정 자체는 사용자 동의로만
  한다 — P23), 그 차원을 재개방할 수 있다. 결정에 닿는 웹 주장(`evidence[]`)은 `${CLAUDE_PLUGIN_ROOT}/references/fresh-evidence.md`
  원칙 2 대로 본체가 1차 자료로 한 번 더 확인하거나 «지금 이해»에 「확인 못 함」으로 둔다.
- **결정 연결은 §4·§5 에 달고 §3·§0 이 그것을 되가리킨다.** 조사 항목 줄 끝에 레포 `[RC3 → OQ1]` ·
  `[RC3 → 없음]`, 웹 `[→ OQ1]` · `[→ 없음]` 중 하나를 쓴다 — 레포 주장은 연결 안에 항상 `RC<n>` 을
  싣는다(`없음` = 닿는 결정 없음). §4 항목은 여러 줄로 쓸 수 있되 연결과 `RC<n>` 은 첫 줄 끝에 —
  본문 줄에 두면 게이트가 red 다. **§3 은 연결의 대상이고 출처가 아니다** — §3 항목은 결정이라 연결을 걸지 않는다(자기지시가 된다).

## 조사 주장 계약

조사 주장(외부 `evidence[]` · 내부 `repo_claims[]`)의 계약 정본은
`${CLAUDE_PLUGIN_ROOT}/references/research-claims.md` 다. 이 절은 그 파일을 dispatch 로
**배달**하는 책임만 진다 — 계약 본문을 여기 복사하지 않는다.
`${OPEN_DECISIONS}` 에는 `open_decisions[]` 중 `status: open` 인 것만 한 줄에 하나씩 `OQ<n>: <한 줄>` 로 싣는다(없으면 빈 값).

subagent 에 넘기는 플러그인 파일은 경로가 아니라 내용으로 싣는다 — 플러그인 캐시는 사용자
프로젝트 밖이라 subagent 의 Read 가 거부된다. `${CLAIMS_CONTRACT}` 에는 경로가 아니라 **계약 파일의 내용**을 싣는다. dispatch 직전(재dispatch 포함)에 아래 펜스를 돌려
그 stdout 전문을 각 dispatch 의 `<claims_contract>` 슬롯에 싣는다. rc 가 0 이 아니면 **그 장치를
dispatch 하지 않는다** — 컨텍스트 쌓기는 계속하되 그 차원을 자동으로 닫지 않고, 공시는 loud advisory +
audit §2 unavailable 사유 다.

<!-- claims-contract:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
# 경로는 `${CLAUDE_PLUGIN_ROOT}` 형태로 쓴다 — 포인터 락이 해석하는 형태는 셋뿐이고
# `$SD/references/…` 는 그 셋에 없어 거부된다(조용히 재해석하지 않는다).
CLAIMS="${CLAUDE_PLUGIN_ROOT}/references/research-claims.md"
claims_rc=0; CLAIMS_CONTRACT="$(cat "$CLAIMS")" || claims_rc=$?
if [ "$claims_rc" -ne 0 ] || [ -z "$CLAIMS_CONTRACT" ]; then
  echo "[spec-distill] 조사 주장 계약을 읽지 못했다(cat rc $claims_rc): $CLAIMS — 이 장치를 dispatch 하지 않는다. 컨텍스트 쌓기는 계속하고, 그 차원을 자동으로 닫지 않는다. coverage-mapper 자리면 state 본문 ## audit §2 대기 줄 에 - coverage-mapper 0 (unavailable: 계약 배달 실패) 를 적고(상태 파일이 아직 없으면 파일을 만들 때), blind-spot-prober 자리면 inline premortem 으로 강등하고, repo-researcher · open-researcher 자리면 본체가 직접 조사한다." >&2
  exit 1
fi
printf '%s\n' "$CLAIMS_CONTRACT"
```
<!-- claims-contract:end -->

## 3-path routing

질문을 만들 때 다음 3 경로 중 하나로 분류해서 routing 하십시오:

| Path | When | Action |
|---|---|---|
| (a) **factual / landscape** | 답이 codebase/git history *또는 외부 prior-art*에 있는 경우 | codebase 는 **orchestrator 가 자기 `Read`/`Grep` 으로 직접 확인하거나 `repo-researcher` 를 dispatch 한다**(아래) — 산출은 둘 다 계약(`## 조사 주장 계약`)의 `repo_claims[]` 이고 라운드 규약의 V1 을 탄다. 웹 스위치와 무관해서 **내부 축의 주 생산자**다. 외부는 web sweep(아래 R2), 표기 `[from-web]`. |
| (b) **judgment** | 사용자 선호/우선순위/제약 | 사용자에게 묻기 (default path). |
| (d) **ontological** | "이게 무엇인가" 종류 (essence/root cause 등) | essence/root cause 류 — 라벨 강제 없음. 사용자에게 묻기. |

경로 (a) 로 찾을 수 있는 것은 묻기 전에 먼저 찾아 «지금 이해»에 싣습니다.

**돌려 봐야 아는 사실.** 결정에 닿는 사실 가운데 코드를 읽어서는 알 수 없고 돌려 봐야만 아는 것(실행 시간 · 출력 크기 · 실제 동작 · 판 차이)은 추측하거나 사용자에게 묻지 않는다 — brief 를 쓰기 전에 실제로 돌려 재고, 잰 결과를 레포 주장(`RC<n>`)으로 싣는다. 그 주장의 경로는 돌린 파일, 앵커는 돌린 자리(함수 · 명령 이름)이고, 주장에는 돌린 명령과 잰 값을 함께 적는다 — V1 의 ③ 은 구현을 읽는 대신 같은 명령을 다시 돌려 같은 값이 나오는지로 확인한다. 누가 재는지는 정하지 않는다 — 본체가 재도 되고 도구가 있는 조사 agent 가 재도 된다. 비용 · 권한 때문에 잴 수 없으면 그 사실을 열린 질문으로 남기고 이유를 적는다.

**`repo-researcher` dispatch** — 레포 질문이 여러 파일을 훑어야 하거나 본체의 맥락을 아껴야 할 때 부른다. 질문 칸에는 찾을 것만 쓰고 기대 결론은 싣지 않는다. 출력은 «지금 이해»에 싣기 전에 V1 을 타고, 첫 산출이면 3-path routing 절의 internal_research admit 이 여기서도 돈다. 계약 배달 실패면 dispatch 하지 않고 본체가 직접 조사한다 — 공시는 loud advisory + 본체 직접 조사로 강등 이다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
tier_line="$(python3 "$SD/scripts/model_tier.py" tier strong --leader "<리더 모델>")" || tier_line=""  # <리더 모델>: 보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름
[ -n "$tier_line" ] && echo "등급 strong: $tier_line" || echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."
```

```
Agent({ description: "Research the repo", subagent_type: "spec-distill:repo-researcher",
        // 등급: 센(strong). 레포에서 하나만 찾는 조회면 표준(standard)으로 옮긴다. 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `repo-researcher` 를 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다.
        // 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다.
        model: "<tier_line 의 첫 낱말>",
        effort: "<tier_line 의 둘째 낱말>",
        prompt: "조사 질문(찾을 것 한 줄 — 기대 결론 없이): <question>${RESEARCH_QUESTION}</question>. 조사 주장 계약(내용 전문): <claims_contract>${CLAIMS_CONTRACT}</claims_contract>. 지금 열린 결정: <open_decisions>${OPEN_DECISIONS}</open_decisions>. 구현을 읽고 계약 모양의 repo_claims 로." })
// **처분** — consumer=orchestrator · fail-closed · disclosure=loud advisory + 본체 직접 조사로 강등
```

**어느 자리든(경로 (a) · repo-researcher · coverage-mapper · blind-spot-prober · steelman) `repo_claims[]` 가 처음 산출되면
그 자리에서 derived 차원 internal_research 를 원장에 admit 한다**(coverage-mapper 제안과 무관 — 조사 행위가 그 차원을 함의한다). 이름은 그 글자대로 쓴다:
게이트가 **정확 일치**로 재고 `internal_research_apparatus` 같은 유사 이름으로는 만족되지 않는다.
그 차원은 **레포 주장의 처분 S** 로 닫고 evidence 에 그 S 를 인용한다 — 끝맺음 전에 라운드 안에서 닫는다(끝맺음의 구조 게이트가 `closed` 를 요구한다).

## 조사 열기 — 여럿 동시에 · 만들어 보내기

**여럿 동시에.** 서로 기대지 않는 조사 질문이 둘 이상이면 한 메시지에서 조사 agent 를 여럿 띄울 수 있다.
몇 개를 언제 띄울지는 모델 판단이다. 기본은 필요할 때 하나씩이고, 여럿을 함께 띄우면 무엇을 왜 함께 띄웠는지
«지금 이해»에 적고 알린다. 필수 자리 둘(첫 질문 전 `coverage-mapper`, blind_spot 차원의 첫
`blind-spot-prober`)과 조건 자리(`steelman-builder`)는 그대로다(작은 일의 건너뜀은 `## 조사 상한 · 포화 판정` 의 「건너뜀」). 함께 띄운 조사는 같은 묶음 번호를 갖는다(`## 조사 상한 · 포화 판정`).

**만들어 보내기.** 정해진 넷(`coverage-mapper` · `blind-spot-prober` · `steelman-builder` · `repo-researcher`)의
역할에 맞지 않는 조사는 본체가 그 자리에서 주문을 써 `open-researcher` 에 보낸다. 주문에는 찾을 것 · 닿는 열린
결정 · 확인할 것을 쓴다(예: 「이 패키지의 지금 최신 버전과 이 레포가 쓰는 버전, 그 사이 바뀐 API 를 공식
문서에서」). 기대 결론은 싣지 않는다. 주문을 쓸 때와 웹 근거를 받을 때 아래 파일을 Read 로 읽어 그대로 따른다.

```
Read ${CLAUDE_PLUGIN_ROOT}/references/fresh-evidence.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

**있는 것 먼저.** 무엇을 만들자는 결정이 열리면, 레포 안의 있는 것(같은 일을 하는 스크립트 · skill · 모듈)을
먼저 찾고, 바깥의 있는 것(플랫폼 기본 기능 · 남이 만들어 유지하는 플러그인과 skill · 널리 쓰이는 패키지와 도구)을 웹으로 찾는다.
기본은 맞는 것이 있으면 그 위에서 만드는 쪽이다. 레포 안 후보는 레포 주장(RC)으로, 바깥 후보는 §4 웹 항목으로 brief 에 싣되
후보마다 정보 여섯 칸(공식인가 · 널리 쓰임과 재는 단위 · 유지 · 안정 단계 · 실행하고 닿는 것과 알려진 보안 문제 · 라이선스와 의무)을 함께 싣는다. 칸은 그 후보 항목(레포 후보는 그 `RC<n>` 항목, 바깥 후보는 웹 항목)의 들여쓴 본문 줄에 한 칸 한 줄로 싣는다 — 결정 연결과 `RC<n>` 은 첫 줄에만 두고, 본문 줄의 출처는 «키» 로 적어 audit §7 에 선언한다.
바깥 것은 사용자 검토 뒤에만 쓴다 — 후보와 차이를 보이고 묻는다.
기본은 이렇게 하고, 만들 것이 없는 일(조사 · 결정만)이면 건너뛰고 이유를 적는다.
조사를 띄우는 일은 이 skill 의 조사 규약(조사 agent · 띄우기 전 펜스 · 주장 계약 · 본체 확인 · 호출 상한)을 그대로 따른다.
찾을 곳 · 정보 칸 · 견줄 축은 아래 파일을 Read 로 읽어 따른다.

```
Read ${CLAUDE_PLUGIN_ROOT}/references/existing-first.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

`open-researcher` 를 띄우는 메시지마다 그 직전에 아래 두 펜스를 차례로 돌린다. 웹 펜스의 stdout 마지막 줄이
`open_researcher=skip` 이면 띄우지 않고 stderr 안내대로 한다. 요약 펜스의 stdout 전문을 `<fresh_evidence>` 에,
계약 펜스(`## 조사 주장 계약`)의 stdout 전문을 `<claims_contract>` 에 싣는다. `${RESEARCH_ORDER}` 에는 본체가 쓴
주문을, `${OPEN_DECISIONS}` 에는 `## 조사 주장 계약` 절의 렌더 형식대로 싣는다.

<!-- open-research-web:begin -->
```bash
if [[ "${DEVBREW_SPEC_DISTILL_DISABLE_WEB:-0}" == "1" ]]; then
  echo "[spec-distill] web 비활성 — open-researcher 를 띄우지 않는다. 레포 질문은 repo-researcher 로 보내고, 웹 질문은 「웹이 꺼져 확인하지 못함」으로 «지금 이해»에 불확실로 적는다." >&2
  echo "open_researcher=skip"
else
  echo "open_researcher=go"
fi
```
<!-- open-research-web:end -->

<!-- fresh-evidence:begin -->
```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
FE="${CLAUDE_PLUGIN_ROOT}/references/fresh-evidence.md"
fe_rc=0; FRESH_EVIDENCE="$(awk '/<!-- order-summary:end -->/{f=0} f; /<!-- order-summary:begin -->/{f=1}' "$FE")" || fe_rc=$?
if [ "$fe_rc" -ne 0 ] || [ -z "$FRESH_EVIDENCE" ]; then
  echo "[spec-distill] 신선한 근거 요약을 읽지 못했다(rc $fe_rc): $FE — open-researcher 를 띄우지 않고 본체가 직접 조사한다." >&2
  exit 1
fi
printf '%s\n' "$FRESH_EVIDENCE"
```
<!-- fresh-evidence:end -->

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
tier_line="$(python3 "$SD/scripts/model_tier.py" tier strong --leader "<리더 모델>")" || tier_line=""  # <리더 모델>: 보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름
[ -n "$tier_line" ] && echo "등급 strong: $tier_line" || echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."
```

```
Agent({ description: "Run an open research order", subagent_type: "spec-distill:open-researcher",
        // 등급: 센(strong). 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `open-researcher` 를 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다.
        // 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다.
        model: "<tier_line 의 첫 낱말>",
        effort: "<tier_line 의 둘째 낱말>",
        prompt: "조사 주문(본체가 이 자리에서 쓴 것 — 찾을 것 · 닿는 열린 결정 · 확인할 것, 기대 결론 없이): <order>${RESEARCH_ORDER}</order>. 신선한 근거 요약(내용): <fresh_evidence>${FRESH_EVIDENCE}</fresh_evidence>. 조사 주장 계약(내용 전문): <claims_contract>${CLAIMS_CONTRACT}</claims_contract>. 지금 열린 결정: <open_decisions>${OPEN_DECISIONS}</open_decisions>. 주문만 조사하고 계약 모양의 evidence · repo_claims 로." })
// **처분** — consumer=orchestrator · fail-closed · disclosure=loud advisory + 본체 직접 조사로 강등
```

출력은 다른 조사 출력과 같은 길을 탄다 — 산출 원문을 state 본문 조사 블록(`## 조사 상한 · 포화 판정`)에
verbatim 으로 남기고(경로만 「경로 적기」 대로) → V1(웹 주장 포함) → «지금 이해» → `research_log`. `repo_claims[]` 의 첫 산출이면
3-path routing 절의 internal_research admit 이 여기서도 돈다. 계약 펜스 · 요약 펜스 중 하나라도 rc 가 0 이 아니면
dispatch 하지 않고 본체가 직접 조사한다 — 공시는 loud advisory + 본체 직접 조사로 강등 이다.

## 사용자 발화 기록

매 round 끝에 사용자가 실제로 답한 것을 `user_statements`에 append합니다. **여기서 무엇도
판정하지 않습니다** — 이 stage는 문제공간이고, 무엇이 확정인지는 종료 직전 사용자 일괄
확인(Step B-0)이 결정합니다.

| 사용자 응답 유형 | path | 기록? | `source` |
|---|---|---|---|
| 자유 텍스트 응답 (수락·거절·요구 무관) | b, d | ✅ | `verbatim` |
| 선택지 선택 | b, d | ✅ | `chosen` |
| 보류 ("잘 모르겠음", "둘 다 괜찮음") | b, d | ✅ — §3 Open Questions로도 이월 | `verbatim` |
| factual auto-confirm | a | ❌ (사용자 발화 아님) | — |

```yaml
- id: S<N>                 # N = user_statements.length + 1 + (최초 요청 원문 있으면 1, 없으면 0 — finishing.md S1 예약과 합의)
  source: verbatim         # verbatim(발화 그대로) | chosen(고른 선택지 라벨 + 요지)
  round: <int>
  text: "<사용자가 실제로 한 말>"    # P21 secret placeholder 치환 적용
```

`status` 필드는 없습니다. `section:` 해답공간 앵커도 없습니다 — 문제공간의 답변을 답이
들어갈 슬롯에 미리 바인딩하면 다음 stage의 탐색이 그 슬롯 모양대로 갇힙니다.

거절도 수락과 똑같이 **발화 그대로** 기록합니다. 반대 명제로 뒤집어 "잠긴 방향"으로
승격시키지 않습니다.

## 조사 상한 · 포화 판정

조사 agent 다섯(`coverage-mapper` · `blind-spot-prober` · `steelman-builder` · `repo-researcher` · `open-researcher`)은 자격 · 예산 없이,
그 호출이 열린 결정을 바꾸거나 새 결정을 열 수 있다고 볼 때마다 부른다. 첫 호출 필수 자리 둘은 하한으로 남는다.
**건너뜀.** 나누지 않을 작은 일로 보이면 필수 자리 둘과 포화 판정을 이유를 적고 건너뛸 수 있다 — 건너뛴 그 순간 state 본문 `## audit §2 대기 줄` 에
`- 모델 판단으로 건너뜀 — <자리>: <이유>` 한 줄을 덧붙인다(줄 모양은 아래 `Read` 줄의 파일 `### 건너뜀`). 나누기로 하면 건너뛴 조사를 그때 돌린다 —
나눈 일은 구조 게이트가 건너뜀 줄을 받지 않는다. 건너뛴 것은 끝 질문 앞에서 사용자에게 보이고, 사용자가 하라고 하면 그때 돌린다.
state 를 처음 만들 때(첫 조사 알림보다 앞) 아래 `Read` 줄의 파일에서 `### 상한 값` 만 한 번 읽어 그 fence 로 `research_limit` · `saturation_limit` 를 정한다(양의 정수가 아니면 60 · 5 로 두고 그것을 알린다).
컨텍스트 쌓기의 첫 조사 agent dispatch 직전에 조사 agent 를 최대 `research_limit` 번까지 부른다는 것 · agent 안의 검색 · 출처 수는 세지 않는다는 것 · 멈춤은 포화 판정이 정하고 이 수는 비상 끝이라는 것 · 승인 없이 진행하고 닿으면 연장을 묻는다는 것을 알리고, 승인은 묻지 않는다.

dispatch 마다 `research_dispatches` 의 그 장치 칸을 +1 한다 — 한 메시지에서 여럿을 띄우면 띄운 수만큼, 끝난 agent 를 `SendMessage` 로 이어 부르면 새 조사라 1 이다. agent 안의 검색 횟수 · 출처 수는 세지 않는다.
산출 원문을 state 본문 `### 조사 <n> — <장치> · R<round> · 묶음 <b>` 아래 verbatim 으로 남기고(경로만 「경로 적기」 대로 바꾼다. dispatch 가 실패 · 거부돼도 그 오류 원문을 같은 블록 꼴로 남긴다), «지금 이해»에 실은 뒤(V1 확인 뒤) `research_log` 에 한 항목을 더한다. 실패 · 거부된 조사도 `research_log` 에 같은 번호로 한 항목을 더한다 — `changed` · `opened` 는 `[]`, `summary` 는 실패 사유 한 줄이다(V1 확인 · «지금 이해» 싣기는 없다).
`<b>` 는 컨텍스트 쌓기 안 1부터 순증하는 묶음 번호다 — 한 메시지에서 함께 띄운 조사는 같은 `<b>` 이고, 하나만 띄운 조사와 본체 직접 조사 블록은 각자 한 묶음이다. `research_log` 항목의 `batch` 도 같은 값이다. 본체의 직접 조사(경로 (a)
확인 · web sweep)도 «지금 이해»에 실을 때 같은 두 자리에 `device: orchestrator` 로 남기되(`device: orchestrator` 의 원문 블록은 V1 확인 줄(`- 확인 RC<n> — …`)과
웹 항목 줄 그대로다 — 산문 요약을 넣지 않는다) 상한에는 세지 않는다 — 판정자 호출도 세지 않는다. 본체 직접 조사는 라운드 규약(라운드마다 질문 호출 하나 · 질문마다 답 하나)이 묶는다. 합이 `research_limit` 에 닿을 때,
한 메시지에서 띄우려는 묶음이 남은 호출 수(`research_limit` − 합)보다 클 때(띄우기 전에), floor 다섯이 모두 `closed` 가 될 때 아래 파일을 Read 로 읽어 그대로 따른다.

```
Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/saturation.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

## coverage-mapper dispatch

`coverage-mapper` 는 고정 floor 위 **주제-도출 차원**을 *제안*하는 advisory 에이전트다(admit 은
orchestrator). 첫 dispatch 는 필수이고(하한 — 작은 일의 건너뜀은 `## 조사 상한 · 포화 판정` 의 「건너뜀」) 그 뒤는 조사 호출 상한 하나가 총량을 묶는다:

1. **R1 첫 질문 전 필수 1회.** 입력: seed 전문(모델이 줄인 글)과 그 «다시 검증할 것» 문단, 원자료의 경로(진입 단계의 원자료 판결이 찾음일 때 — 글을 통째로 싣지 않고 레포 안 경로로 주어 읽게 한다), 원장 초기 상태.
   출력의 derived 차원을 admit 한 뒤에야 R1 질문이 나간다. 인자 없이 부른 경로에서는 R1 답을
   받은 뒤 R2 전에.
2. **그 뒤는 결정에 닿을 수 있을 때마다.** 재개방 · 새 결정 · 포화 판정자의 빈 곳이 새 파생 차원을
   함의하면 다시 부른다.

**기록으로 시작한 일의 두 칸** — 「풀린 입력」이 의도 맞추기 기록(`type: intent-record`)이면 아래 dispatch 의 칸 이름(`seed` · `reverify`)은 그대로 두고 싣는 것과 그 설명을 바꾼다. `seed` 칸에는 기록 전문을 싣고, 설명은 「원문 절과 `받은 답` 블록이 사용자의 말이고 그 밖의 줄은 모델의 글이다」 로 한다 — framing 기록 파일을 찾아 읽으라는 문장은 싣지 않는다(원자료가 이미 그 칸에 있다). `reverify` 칸에는 기록의 `## 뒤 단계로 넘김` 과 `## 모델의 메모` 두 절의 글을 싣고, 설명은 「모델이 조사로 넘긴 결정과 추론 · 미확인으로 적은 항목」 으로 한다.

카운터 `orchestration.research_dispatches.coverage_mapper`. 종료 시 audit §2 에 `coverage-mapper <k>`
를 쓰고 게이트가 k≥1 을 검사한다. dispatch 가 불가능한 환경(Agent 도구 부재)은 그 순간 state 본문
`## audit §2 대기 줄` 에 `- coverage-mapper 0 (unavailable: <이유>)` 를 적는다(종료 때 audit §2 로 옮긴다).
상태 파일이 아직 없으면(`NEW`) 첫 라운드 기록과 함께 대화에 두었다가 파일을 만들 때 그 절에 옮긴다.
게이트는 advisory 로 통과시키고 Step B 가 사람에게 보인다.

**웹 kill switch 는 dispatch 자리마다 따로 확인한다(dispatch 직전에) — R2 의 landscape 확인으로 갈음하지 않는다.** `coverage-mapper`는
`WebSearch`/`WebFetch`를 보유한다. kill switch `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1`이면
dispatch 프롬프트에 `web_disabled: true`를 실어 **codebase 근거만으로 차원을 제안**하게 하고,
loud advisory를 남긴다: `[spec-distill] web 비활성 — coverage-mapper가 codebase 근거만 사용`.
`coverage-mapper`는 `tools:`에 `Bash`가 없어 스스로 확인할 수 없다(Law 2) — orchestrator가
유일한 집행 지점이다.

```bash
if [[ "${DEVBREW_SPEC_DISTILL_DISABLE_WEB:-0}" == "1" ]]; then
  web_disabled=true
  echo "[spec-distill] web 비활성 — coverage-mapper가 codebase 근거만 사용" >&2
else
  web_disabled=false
fi
```

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
tier_line="$(python3 "$SD/scripts/model_tier.py" tier strong --leader "<리더 모델>")" || tier_line=""  # <리더 모델>: 보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름
[ -n "$tier_line" ] && echo "등급 strong: $tier_line" || echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."
```

```
Agent({ description: "Map coverage dimensions", subagent_type: "spec-distill:coverage-mapper",
        // 등급: 센(strong). 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `coverage-mapper` 를 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다.
        // 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다.
        model: "<tier_line 의 첫 낱말>",
        effort: "<tier_line 의 둘째 낱말>",
        prompt: "seed 전문(모델이 줄인 글이다 — 사용자의 말이 아니다. 사용자의 말은 framing 기록 파일의 원자료이고 그 경로는 «진입 단계의 원자료 판결이 찾음이면 그 경로, 아니면 '찾지 못함'»다. 경로가 있으면 그 파일의 `## 1. 원문` 절과 `## 2. 질문 전체` 절을 Read 로 읽는다): <seed>${SEED_TEXT}</seed>. seed 의 «다시 검증할 것 —» 문단(Phase 0 이 추론·외부·열린 것으로 아는 항목. 규약 위반 seed 면 빈 값): <reverify>${SEED_REVERIFY}</reverify>. coverage 원장 상태(열린/닫힌 차원 요약 · focused_dimension · 재개방이면 reopen_log 마지막 항목): <ledger_state>${LEDGER_STATE}</ledger_state>. web_disabled(true면 WebSearch/WebFetch 사용 금지, codebase 근거만): <web_disabled>${WEB_DISABLED}</web_disabled>. 조사 주장 계약(내용 전문): <claims_contract>${CLAIMS_CONTRACT}</claims_contract>. 지금 열린 결정: <open_decisions>${OPEN_DECISIONS}</open_decisions>. 이 주제가 요구하는 derived 차원과 neglect를 제안." })
// **처분** — consumer=orchestrator · fail-closed · disclosure=loud advisory + audit §2 unavailable 사유
```

출력(`derived_dimensions[] + neglect_flag` + `evidence[]`/`repo_claims[]`)은 **advisory** —
orchestrator가 원장에 admit할지 판정한다. `neglect_flag: true`면 다음 probe에서 neglected 차원
하나를 추천 답안으로 제시. 복수 dispatch 시 name 기준 union·dedup. 주장은 «지금 이해»에 싣기 전에
라운드 규약의 V1 을 탄다.

**계약 배달 실패 시** — `## 조사 주장 계약` 펜스의 rc 가 0 이 아니면 이 dispatch 를 하지 않는다.
컨텍스트 쌓기는 계속하고, 그 차원을 자동으로 닫지 않으며, 공시는 loud advisory + audit §2 unavailable 사유
다: `- coverage-mapper 0 (unavailable: 계약 배달 실패)` 를 위 Agent 도구 부재 때와 같은 자리
(`## audit §2 대기 줄`, 아직 상태 파일이 없으면 만들 때)에 적는다 — 게이트가 advisory 로 통과시키고 Step B 가
사람에게 보인다.

**첫 dispatch 의 검증 의무** — seed 의 «다시 검증할 것» 문단 중 **레포로 확인 가능한 항목마다**
`repo_claims` 를 산출해 V1 을 태운다(첫 산출이면 3-path routing 절의 internal_research admit 도). 「사용자만 답할 수 있는 것」과 「인과 추정」은 대상이 아니다.
그 문단이 비어 있으면 이 의무는 미발동이고, 그 사실을
audit §5 에 한 줄로 공시한다. Phase 0 은 건드리지 않는다 — 의무는 받는 쪽에 있다.
기록으로 시작한 일에서는 이 의무가 `reverify` 칸의 항목 — 모델의 메모의 「확인 못 함」 과 넘김 목록 — 에 걸린다.

## 닫힘 · 재개방

**차원은 그 차원에 관한 질문에 사용자가 답한 S 를 근거로만 닫는다**(floor · derived 모두 — 맹점 조사를 건너뛴 floor 는 예외이고 `references/saturation.md` 의 `### 건너뜀` 을 따른다).
sweep·steelman·prober 의 **횟수**는 닫힘 근거가 아니다 — landscape·premortem 출력은 «지금 이해»에 실려,
steelman 출력은 `references/steelman.md` Step 3 대로 사용자 처분 S 를 받은 뒤 닫힌다.
원장 행의 evidence 는 그 S 를 인용하고, `check_brief.py`가 앵커 실재를 검사한다(«어느 S 가 닫힘을
정당화하는가»는 보지 않는다).
다섯 floor 의 닫힘 발화: root_problem = 사용자 원문 인용 S(S1 과 문제를 서술한 발화 — S1 은 원자료가 실렸을 때만 든다. 찾지 못함 · 그대로 싣지 못함 갈래의 S1 은 모델이 줄인 글이다) · landscape = 외부 근거 처분 S ·
skepticism = steelman 판정 S · blind_spot = 숨은 가정·실패 양식 처분 S · open_questions = OQ 목록
확인 S.

**재개방 — `closed → open` 을 허용한다.** 조건: 새 답·외부 근거·코드 사실이 그 차원의 닫힘 근거 S 와
충돌할 때(판단은 orchestrator). 기록: 그 차원의 `reopened` +1, `reopen_log` 에
`{round, reason, conflicts_with: S<N>}` append, 그 라운드의 «지금 이해»에 «→ <차원> 재개방: <사유>».
상한 없음 — 재개방은 새 답 · 근거 · 사실이 닫힘 근거 S 와 충돌해야 일어나고, 조사 총량은 조사 호출 상한이 묶는다. 재개방된 차원이 다시 닫힐 때는 **새 S** 를
인용한다.

## blind-spot-prober dispatch (blind_spot floor 차원)

`blind_spot` floor 차원의 **첫 open→in-progress 전이** 시 `blind-spot-prober`를 1회 필수로 dispatch 한다(하한). 작은 일의 건너뜀은 `## 조사 상한 · 포화 판정` 의 「건너뜀」 을 따른다.
그 뒤는 새 framing · 재개방 · 포화 판정자의 빈 곳이 그 차원에 닿으면 다시 부른다 — 총량은 조사 호출 상한 하나가
묶는다. dispatch 마다 `research_dispatches.blind_spot_prober` 를 +1 한다.
kill switch `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1` 또는 web 도구 부재면 dispatch 대신 loud advisory 후 **inline premortem**으로 전환한다(§5 위험 항목을
codebase 근거·사용자 판단으로 기록).

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
tier_line="$(python3 "$SD/scripts/model_tier.py" tier strong --leader "<리더 모델>")" || tier_line=""  # <리더 모델>: 보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름
[ -n "$tier_line" ] && echo "등급 strong: $tier_line" || echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."
```

```
Agent({ description: "Adversarial premortem", subagent_type: "spec-distill:blind-spot-prober",
        // 등급: 센(strong). 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `blind-spot-prober` 를 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다.
        // 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다.
        model: "<tier_line 의 첫 낱말>",
        effort: "<tier_line 의 둘째 낱말>",
        prompt: "지금까지의 framing(사용자의 말 — 원자료와 문제를 서술한 발화. seed 는 모델이 줄인 글이라 사용자의 말로 싣지 않는다 — 과 확인한 사실 · 사용자 제약 요지): <framing>${FRAMING}</framing>. 조사 주장 계약(내용 전문): <claims_contract>${CLAIMS_CONTRACT}</claims_contract>. 지금 열린 결정: <open_decisions>${OPEN_DECISIONS}</open_decisions>. 이 framing의 hidden assumption과 failure mode를 웹근거와 함께." })
// **처분** — consumer=orchestrator · fail-closed · disclosure=loud advisory + inline premortem 강등
```

출력(`hidden_assumptions[] + failure_modes[]`)을 orchestrator가 **`위험` 항목**(`- 위험 — <숨은 가정 | 실패 양식>: <내용> — <근거>`)으로 기록한다 — 컨텍스트 쌓기 중에는 그 재료(위험 줄)를 상태 파일의 `## 위험 줄 대기` 절에 적고, Step A 가 그 절에서
결과물 §5 `## 5. 기각 · Blind Spots` 로 옮긴다(`references/state-file.md` 「상태 파일 본문의 절」). 그리고 다음 라운드의
«지금 이해»에 실어 사용자 처분 S 를 받은 뒤 `blind_spot` floor 차원을 closed 로 전이한다.
라운드 중에는 번호 없이 적고, brief 를 쓸 때 Step A 가 줄마다 `위험` 바로 뒤에 번호를 박는다(`- 위험 K<n> — …`, `references/finishing.md` 「위험 번호」). web 비활성 시 advisory:
`[spec-distill] web 비활성 — blind-spot-prober 자동 생략, inline premortem으로 전환`.

**계약 배달 실패 시** — `## 조사 주장 계약` 펜스의 rc 가 0 이 아니면 이 dispatch 를 하지 않는다.
공시는 loud advisory + inline premortem 강등 이고, web 비활성 경로와 같은 곳으로 간다. 컨텍스트 쌓기는
계속하고 그 차원을 자동으로 닫지 않는다.

**강등된 inline premortem 도 같은 계약을 쓴다** — orchestrator 가 자기 `Read`/`Grep` 으로 레포
근거를 확인하고 `repo_claims` 를 산출해 V1 을 태운다. 웹 근거만 사라지고 내부 축은 돈다. prober 경로든 강등
경로든 `repo_claims` 의 첫 산출이면 3-path routing 절의 internal_research admit 이 여기서도 돈다.

## 5 통과 의례 (Law 1 구조 게이트, R1–R5)

brief 작성(+ optional brainstorming invoke)은 다음 5 의례를 **모두 통과**해야 허용됩니다.
하나라도 미충족이면 종료 차단. 종료 직전 `check_brief.py gate`로 **기계적 검증**:

| # | 의례 | 통과 기준 | 메커니즘 |
|---|---|---|---|
| R1 | **사용자 말 그대로** | root_problem 은 S1 과 문제를 서술한 이후 사용자 발화를 **원문 그대로 인용**해 닫는다(S1 은 원자료가 실렸을 때만 든다 — 모델이 줄인 S1 은 원문이 아니다). 다시 쓴 문장 · 확인 질문 없음. | (d) ontological → payload §0 · §1 |
| R2 | **Landscape 수집** | web sweep ≥1회, prior-art/대안이 **인용과 함께** 표면화(사용자가 고른 「외부 선례 무관」이면 그 한 줄). | path(a) 확장 → payload §4 External Landscape |
| R3 | **Skepticism 통과** | 의심 triggered 방향이 모두 steelman 후 *유지 / 보완 / 전환 / 보류* 중 하나로 판정. un-challenged 의심 방향은 확정 후보가 될 수 없다. trigger 0건이면 `- 검토 — steelman 0건: …` 한 줄 명시(빈 섹션 금지). | steelman-builder dispatch → payload §5의 **`verdict:` 항목** |
| R4 | **시행착오 기록** | steelman switch된 방향 **또는** 사용자가 명시적으로 폐기한 방향이 *이유와 함께* 기록. 0건이면 `- 기각 — N/A — 전부 first-time defend+lock` 한 줄 명시(빈 섹션 금지). | payload §5의 **`기각` 항목** |
| R5 | **Open Questions 박제** | 미해결 명시("유추 금지"). | payload §3 Open Questions |

### R2 — 웹 Landscape

**탐색 경계** — `intent-sync` 은 **레포는 읽되 웹은 기본으로 보지 않는다** — 레포로 설명이 안 되는 이름만 짧게 조회해
기록의 `## 모델의 메모` 에 한 줄로 남긴다(URL 은 싣지 않는다). framing 의 공백은 사용자에게 물어서 메운다. 바깥에서 찾는 것은 이 단계(context-build)의
R&R 이다 — landscape · steelman · blind-spot premortem · coverage-mapper · `open-researcher` 다섯이 전부 그 장치다.

**질문 라우팅** — 답을 사용자만 알 수 있으면 framing, 사용자 밖에서 찾아야 하면 context-build.
같은 주제도 이 기준으로 갈린다.

토픽이 잡히면, 그리고 결정에 닿을 때마다 landscape sweep을 수행합니다(의례 R2 의 «≥1회» 는 하한이고, 사용자가 고른 「외부 선례 무관」 닫힘이 그 하한을 대신한다). 각 web 검색 *직전에* kill switch를
재평가합니다(세션 시작 시 캐시 금지).

외부 선례가 상관없는 일이면, 라운드 질문에서 「외부 선례 무관 — <이유>」를 선택지로 보인다. 사용자가 고르면 그 답
`S<m>` 으로 landscape 를 닫고 brief §4 에 불릿 없는 한 줄 `외부 선례 무관(@S<m>) — <이유>` 를 쓴다. 게이트는 그 `S<m>` 이
audit §6 에 사용자 선택(☑)으로 있을 때만 받는다. 조사 시점은 모델 판단이다(필수 자리 둘 — 첫 질문 전 `coverage-mapper` · blind_spot 차원의 첫 `blind-spot-prober` — 은 그대로이고, 작은 일의 건너뜀은 `## 조사 상한 · 포화 판정` 의 「건너뜀」 을 따른다).

- 모든 외부 주장은 **출처 URL 필수** — payload §4 External Landscape에 `[취함|피함|중립]` + 이유와 함께.
- kill switch `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1` 또는 web 도구 부재 → **loud** 생략(crash 금지):
  `[spec-distill] web 비활성 — landscape 생략, codebase 근거만 사용`.

### R3 — Steelman 의심 게이트 (P17)

의심 trigger = landscape 모순 / 알려진 anti-pattern / 기존 사용자 제약과의 충돌. 절차 전문(전제 도출 ·
`steelman-builder` dispatch · 게이트-전 확인 · 게이트 제시 블록 · 유지/보완/전환/보류 게이트 · 기록 · steelman 0건의
`검토 —` 항목 · web 비활성 시 steelman 자동 생략)은 `references/steelman.md` 다 — R3 에 들어갈 때 그 파일을 Read 한다.

```
Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/steelman.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

보류는 §3 OQ 에도 박제한다. builder 의 `repo_claims` 가 첫 산출이면 3-path routing 절의 internal_research admit 이 여기서도 돈다.

## seed 를 입력으로 받았을 때

**이 절 전문은 `references/seed-input.md` 에 있다** — 「풀린 입력」이 `type: intent-seed`(옛 기록은 `interview-seed`) frontmatter
를 가진 문서일 때만 읽는다.

```
Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/seed-input.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

## 종료 — brief 작성 + optional handoff

**종료 절차 전문은 `references/finishing.md` 에 있다.** floor 5차원이 전부 `closed` 가 되고 포화 판정이
끝나(`## 조사 상한 · 포화 판정`) — 또는 모델 판단으로 건너뛸 때(건너뜀 줄을 남긴다) — brief 작성으로 넘어갈 때 그 파일을 Read 로 읽어 그대로 따른다. 컨텍스트 쌓기가 아직 진행 중일 때는
읽지 않는다.

종료가 정해지면 brief 를 쓰기 전에 그 파일의 「분해 판단」 단계부터 돈다 — 이 일을 spec 하나로 할지 나눌지 사용자가 정하고, 나누면 결과물을 확정 · 커밋한 뒤 같은 턴에 로드맵 잡기를 부른다.

### 나가는 문은 floor 뒤에만 있지 않다

floor 다섯이 전부 `closed` 여야 종료가 열리지만, **사용자는 언제든 종료를 요청할 수 있다.**
그때 미충족 floor 는 **사용자-승인 박제**로 닫는다 — 그 차원의 `evidence` 에
`사용자-승인 박제(@S<n>) — §Open Questions 참조` 를 적고(`S<n>` 은 끝내자고 한 사용자 발화의 번호다),
그 내용을 payload §3 Open Questions 로 이월한다.

포화 판정 전에 끝내면 `- 사용자 종료(@S<n>) — 포화 판정 전` 을, 마지막 판정이 «아직» 일 때 끝내면 `- 사용자 종료(@S<n>) — 마지막 판정 아직` 을
state 본문 `## audit §2 대기 줄` 에 덧붙인다(종료 때 audit §2 로 옮긴다).

읽어야 하는 조건: `coverage.floor` 의 다섯 차원이 모두 `status: closed` 이고, 마지막 포화 판정이 «포화» 이거나, 사용자가 종료를 골랐거나, 나누지 않을 작은 일이라 `- 모델 판단으로 건너뜀 — 포화 판정: <이유>` 줄을 `## audit §2 대기 줄` 에 덧붙였다.

```
Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/finishing.md
Read ${CLAUDE_PLUGIN_ROOT}/references/brief-handoff.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.
둘째 줄(`brief-handoff.md`)은 이 세션이 다음 단계 줄의 지시를 따를 때 읽는다 — 끝 질문에서 「확정하고 이어서 …」 를 골랐거나, 기타 칸에서 같은 뜻의 말(「여기서 계속」 등)을 받았을 때다. 기타 칸 「/new 후」 면 다음 세션이 읽는다. 「brief만 종료」 는 다음 단계로 넘기지 않으므로 아무도 읽지 않는다.

## In-flight state migration

상태 파일을 읽을 때 `## State location` 스키마의 **어떤 키든 부재**면 아래 파일을 읽는다.

```
Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/state-migration.md
```

그 파일의 플러그인 루트 변수(`CLAUDE_PLUGIN_ROOT`)는 치환되지 않은 채로 온다 — 읽거나 실행할 때 `${CLAUDE_PLUGIN_ROOT}` 로 바꿔 넣는다. 위 `Read` 줄의 경로가 절대 경로로 보이지 않으면 reference 를 cwd 에서 찾지 말고 멈춰 보고한다.

## kill switch

- `DEVBREW_SPEC_DISTILL_RESEARCH_LIMIT=<n>` · `DEVBREW_SPEC_DISTILL_SATURATION_LIMIT=<n>`: 조사 호출 · 포화 판정 상한의 시작값(기본 60 · 5). 상한은 끄는 스위치가 아니라 닿으면 사용자에게 묻는 자리다.
- `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1`: web landscape(R2) 비활성 — loud advisory 후 codebase 근거만 사용.
