## 조사

이 파일은 조사 하나를 하고 그 결과를 받는다.

- **시작에 필요한 것** — 상태 파일(열린 결정 · 원장 · 지금까지 부른 수)과 찾을 것 한 줄.
  - 조사 agent 를 부르기 전에 남은 수(`research_limit` − `research_dispatches` 의 합)를 센다. 합이 상한에 닿았거나 한 메시지에서 띄우려는 묶음이 남은 수보다 크면 띄우기 전에 `saturation.md` 를 읽어 그대로 따른다.
  - 컨텍스트 쌓기의 첫 조사 agent 를 띄우기 직전이면 조사 agent 를 최대 `research_limit` 번까지 부른다는 것 · agent 안의 검색 · 출처 수는 세지 않는다는 것 · 멈춤은 포화 판정이 정하고 이 수는 비상 끝이라는 것 · 승인 없이 진행하고 닿으면 연장을 묻는다는 것을 알리고, 승인은 묻지 않는다.
  - 첫 호출이 필수인 자리는 둘이다 — 첫 질문 전 `coverage-mapper`, `blind_spot` 차원의 첫 `blind-spot-prober`. 나누지 않을 작은 일이라 건너뛰면 `saturation.md` 의 `### 건너뜀` 을 따른다.
- **끝나는 조건** — 산출 원문과 `research_log` 항목이 상태 파일에 있고(`## 조사를 세고 남기기`), 확인한 것을 «지금 이해» 에 실었다(SKILL 라운드 규약의 V1). 레포 주장이 처음 나왔으면 원장에 `internal_research` 행이 있다.
- **다음으로 갈 곳** — SKILL 의 `## 라운드 규약` 으로 돌아가 그 라운드를 묻는다. 상한에 닿았거나 floor 다섯이 모두 닫혔으면 `saturation.md` 로 간다.

## 조사 주장 계약

조사 주장(외부 `evidence[]` · 내부 `repo_claims[]`)의 계약 정본은
`${CLAUDE_PLUGIN_ROOT}/references/research-claims.md` 다. 이 절은 그 파일을 dispatch 로
**배달**하는 책임만 진다 — 계약 본문을 여기 복사하지 않는다.
`${OPEN_DECISIONS}` 에는 `open_decisions[]` 중 `status: open` 인 것만 한 줄에 하나씩 `OQ<n>: <한 줄>` 로 싣는다(없으면 빈 값).

subagent 에 넘기는 플러그인 파일은 경로가 아니라 내용으로 싣는다 — 플러그인 캐시는 사용자
프로젝트 밖이라 subagent 의 Read 가 거부된다. `${CLAIMS_CONTRACT}` 에는 경로가 아니라 **계약 파일의 내용**을 싣는다.

dispatch 직전(재dispatch 포함)마다 그 자리의 조사 준비 펜스(`research_prep.sh <조사>`)를 돌린다. 웹 끄기 · 계약 · 최신 근거 요약 가운데 그 조사가 쓰는 것을 확인하고, stdout 첫 줄에 판결을 낸다.

- `research-prep: GO` — 띄운다. `<claims_contract>` 줄과 `</claims_contract>` 줄 사이의 전문을 그 dispatch 의 `<claims_contract>` 슬롯(`${CLAIMS_CONTRACT}`)에 싣는다.
- `research-prep: SKIP` — **그 장치를 dispatch 하지 않는다**. stderr 가 말하는 까닭을 알리고 그 길로 간다. rc 0 은 웹이 꺼진 것이고, rc 1 은 계약이나 요약을 읽지 못한 것이다. rc 1 이면
  컨텍스트 쌓기는 계속하되 그 차원을 자동으로 닫지 않고, 공시와 물러나는 길은 그 조사의 자리에 적힌 대로다.
- 판결 줄이 없으면(펜스가 돌지 못했거나 조사 이름이 틀렸다) 띄우지 않고 stderr 가 말하는 대로 한다.

## `repo-researcher` dispatch

**`repo-researcher` dispatch** — 레포 질문이 여러 파일을 훑어야 하거나 본체의 맥락을 아껴야 할 때 부른다. 질문 칸에는 찾을 것만 쓰고 기대 결론은 싣지 않는다. 출력은 «지금 이해»에 싣기 전에 V1 을 탄다. 아래 첫 펜스가 `research-prep: SKIP` 이면(계약 배달 실패) dispatch 하지 않고 본체가 직접 조사한다 — 공시는 loud advisory + 본체 직접 조사로 강등 이다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
bash "$SD/scripts/research_prep.sh" repo-researcher
```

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

## 조사 열기 — 여럿 동시에 · 만들어 보내기

**여럿 동시에.** 서로 기대지 않는 조사 질문이 둘 이상이면 한 메시지에서 조사 agent 를 여럿 띄울 수 있다.
몇 개를 언제 띄울지는 모델 판단이다. 기본은 필요할 때 하나씩이고, 여럿을 함께 띄우면 무엇을 왜 함께 띄웠는지
«지금 이해»에 적고 알린다. 필수 자리 둘과 조건 자리(`steelman-builder`)는 그대로다(작은 일의 건너뜀은 SKILL `## 조사 상한 · 포화 판정` 의 「건너뜀」). 함께 띄운 조사는 같은 묶음 번호를 갖는다(`## 조사를 세고 남기기`).

**만들어 보내기.** 정해진 넷(`coverage-mapper` · `blind-spot-prober` · `steelman-builder` · `repo-researcher`)의
역할에 맞지 않는 조사는 본체가 그 자리에서 주문을 써 `open-researcher` 에 보낸다. 주문에는 찾을 것 · 닿는 열린
결정 · 확인할 것을 쓴다(예: 「이 패키지의 지금 최신 버전과 이 레포가 쓰는 버전, 그 사이 바뀐 API 를 공식
문서에서」). 기대 결론은 싣지 않는다. 주문을 쓸 때와 웹 근거를 받을 때 아래 파일을 Read 로 읽어 그대로 따른다.

```
Read ${CLAUDE_PLUGIN_ROOT}/references/fresh-evidence.md
```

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

`open-researcher` 를 띄우는 메시지마다 그 직전에 아래 첫 펜스를 돌린다(판결을 읽는 법은 `## 조사 주장 계약`). stdout 첫 줄이
`research-prep: SKIP` 이면 띄우지 않고 stderr 안내대로 한다. `GO` 면 `<fresh_evidence>` 줄과 `</fresh_evidence>` 줄 사이의 전문을 `${FRESH_EVIDENCE}` 에,
`<claims_contract>` 줄과 `</claims_contract>` 줄 사이의 전문을 `${CLAIMS_CONTRACT}` 에 싣는다. `${RESEARCH_ORDER}` 에는 본체가 쓴
주문을, `${OPEN_DECISIONS}` 에는 `## 조사 주장 계약` 절의 렌더 형식대로 싣는다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
bash "$SD/scripts/research_prep.sh" open-researcher
```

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

출력은 다른 조사 출력과 같은 길을 탄다 — 산출 원문을 state 본문 조사 블록(`## 조사를 세고 남기기`)에
verbatim 으로 남기고(경로만 SKILL 「경로 적기」 대로) → V1(웹 주장 포함) → «지금 이해» → `research_log`. 조사 준비 펜스가 계약이나 요약을 읽지 못했으면(rc 1)
dispatch 하지 않고 본체가 직접 조사한다 — 공시는 loud advisory + 본체 직접 조사로 강등 이다.

## coverage-mapper dispatch

`coverage-mapper` 는 고정 floor 위 **주제-도출 차원**을 *제안*하는 advisory 에이전트다(admit 은
orchestrator). 첫 dispatch 는 필수이고(하한 — 작은 일의 건너뜀은 SKILL `## 조사 상한 · 포화 판정` 의 「건너뜀」) 그 뒤는 조사 호출 상한 하나가 총량을 묶는다:

1. **R1 첫 질문 전 필수 1회.** 입력: seed 전문(모델이 줄인 글)과 그 «다시 검증할 것» 문단, 원자료의 경로(진입 단계의 원자료 판결이 찾음일 때 — 글을 통째로 싣지 않고 레포 안 경로로 주어 읽게 한다), 원장 초기 상태.
   출력의 derived 차원을 admit 한 뒤에야 R1 질문이 나간다. 인자 없이 부른 경로에서는 R1 답을
   받은 뒤 R2 전에.
2. **그 뒤는 결정에 닿을 수 있을 때마다.** 재개방 · 새 결정 · 포화 판정자의 빈 곳이 새 파생 차원을
   함의하면 다시 부른다.

**기록으로 시작한 일의 두 칸** — 「풀린 입력」이 의도 맞추기 기록(`type: intent-record`)이면 아래 dispatch 의 칸 이름(`seed` · `reverify`)은 그대로 두고 싣는 것과 그 설명을 바꾼다. `seed` 칸에는 기록 전문을 싣고, 설명은 「원문 절과 `받은 답` 블록이 사용자의 말이고 그 밖의 줄은 모델의 글이다」 로 한다 — framing 기록 파일을 찾아 읽으라는 문장은 싣지 않는다(원자료가 이미 그 칸에 있다). `reverify` 칸에는 기록의 `## 뒤 단계로 넘김` 과 `## 모델의 메모` 두 절의 글을 싣고, 설명은 「모델이 조사로 넘긴 결정과 추론 · 미확인으로 적은 항목」 으로 한다.

카운터 `orchestration.research_dispatches.coverage_mapper`. 종료 시 audit §2 에 `coverage-mapper <k>`
를 쓰고 게이트가 k≥1 을 검사한다. dispatch 가 불가능한 환경(Agent 도구 부재)은 그 순간 state 본문
`## audit §2 대기 줄` 에 `- coverage-mapper 0 (unavailable: <이유>)` 를 적는다(종료 때 부른 수가 0 이면 audit §2 로 옮긴다).
상태 파일이 아직 없으면(`NEW`) 첫 라운드 기록과 함께 대화에 두었다가 파일을 만들 때 그 절에 옮긴다.
게이트는 advisory 로 통과시키고 Step B 가 사람에게 보인다.

**웹 kill switch 는 dispatch 자리마다 따로 확인한다(dispatch 직전에) — landscape 확인으로 갈음하지 않는다.** `coverage-mapper`는
`WebSearch`/`WebFetch`를 보유한다. kill switch `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1`이면 아래 펜스가
`web_disabled=true` 줄을 낸다 — 그 줄의 값을 dispatch 의 `${WEB_DISABLED}` 에 실어 **codebase 근거만으로 차원을 제안**하게 하고,
loud advisory를 남긴다: `[spec-distill] web 비활성 — coverage-mapper가 codebase 근거만 사용`.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
bash "$SD/scripts/research_prep.sh" coverage-mapper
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

**계약 배달 실패 시** — 위 조사 준비 펜스가 `research-prep: SKIP`(rc 1)이면 공시는 loud advisory + audit §2 unavailable 사유 다:
`- coverage-mapper 0 (unavailable: 계약 배달 실패)` 를 위 Agent 도구 부재 때와 같은 자리에 적는다.

**첫 dispatch 의 검증 의무** — seed 의 «다시 검증할 것» 문단 중 **레포로 확인 가능한 항목마다**
`repo_claims` 를 산출해 V1 을 태운다. 「사용자만 답할 수 있는 것」과 「인과 추정」은 대상이 아니다.
그 문단이 비어 있으면 이 의무는 미발동이고, 그 사실을
audit §5 에 한 줄로 공시한다. Phase 0 은 건드리지 않는다 — 의무는 받는 쪽에 있다.
기록으로 시작한 일에서는 이 의무가 `reverify` 칸의 항목 — 모델의 메모의 「확인 못 함」 과 넘김 목록 — 에 걸린다.

## blind-spot-prober dispatch (blind_spot floor 차원)

`blind_spot` floor 차원의 **첫 open→in-progress 전이** 시 `blind-spot-prober`를 1회 필수로 dispatch 한다(하한). 작은 일의 건너뜀은 SKILL `## 조사 상한 · 포화 판정` 의 「건너뜀」 을 따른다.
그 뒤는 새 framing · 재개방 · 포화 판정자의 빈 곳이 그 차원에 닿으면 다시 부른다 — 총량은 조사 호출 상한 하나가
묶는다. dispatch 마다 `research_dispatches.blind_spot_prober` 를 +1 한다.
kill switch `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1` 또는 web 도구 부재면 dispatch 대신 loud advisory 후 **inline premortem**으로 전환한다(§5 위험 항목을
codebase 근거·사용자 판단으로 기록). 스위치는 dispatch 직전마다 아래 첫 펜스로 확인한다 — `research-prep: SKIP` 이면 dispatch 하지 않는다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
bash "$SD/scripts/research_prep.sh" blind-spot-prober
```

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
결과물 §5 `## 5. 기각 · Blind Spots` 로 옮긴다(`state-file.md` 「상태 파일 본문의 절」). 그리고 다음 라운드의
«지금 이해»에 실어 사용자 처분 S 를 받은 뒤 `blind_spot` floor 차원을 closed 로 전이한다.
라운드 중에는 번호 없이 적고, brief 를 쓸 때 Step A 가 줄마다 `위험` 바로 뒤에 번호를 박는다(`- 위험 K<n> — …`, `finishing.md` 「위험 번호」).

**계약 배달 실패 시** — 위 조사 준비 펜스가 rc 1 이면 공시는 loud advisory + inline premortem 강등 이고, web 비활성 경로와 같은 곳으로 간다.

**강등된 inline premortem 도 같은 계약을 쓴다** — orchestrator 가 자기 `Read`/`Grep` 으로 레포
근거를 확인하고 `repo_claims` 를 산출해 V1 을 태운다. 웹 근거만 사라지고 내부 축은 돈다.

## 웹 Landscape

**탐색 경계** — `intent-sync` 은 **레포는 읽되 웹은 기본으로 보지 않는다** — 레포로 설명이 안 되는 이름만 짧게 조회해
기록의 `## 모델의 메모` 에 한 줄로 남긴다(URL 은 싣지 않는다). 의도 맞추기의 공백은 사용자에게 물어서 메운다. 바깥에서 찾는 것은 이 단계(context-build)의
R&R 이다 — landscape · steelman · blind-spot premortem · coverage-mapper · `open-researcher` 다섯이 전부 그 장치다.

**질문 라우팅** — 답을 사용자만 알 수 있으면 의도 맞추기(intent-sync), 사용자 밖에서 찾아야 하면 context-build.
같은 주제도 이 기준으로 갈린다.

토픽이 잡히면, 그리고 결정에 닿을 때마다 landscape sweep을 수행합니다(「Landscape 수집」 의례의 «≥1회» 는 하한이고, 사용자가 고른 「외부 선례 무관」 닫힘이 그 하한을 대신한다). 각 web 검색 *직전에* kill switch를
재평가합니다(세션 시작 시 캐시 금지) — 아래 펜스를 검색할 때마다 직전에 다시 돌리고, stdout 첫 줄이 `research-prep: GO` 일 때만 검색합니다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
bash "$SD/scripts/research_prep.sh" web-landscape
```

외부 선례가 상관없는 일이면, 라운드 질문에서 「외부 선례 무관 — <이유>」를 선택지로 보인다. 사용자가 고르면 그 답
`S<m>` 으로 landscape 를 닫고 brief §4 에 불릿 없는 한 줄 `외부 선례 무관(@S<m>) — <이유>` 를 쓴다. 게이트는 그 `S<m>` 이
audit §6 에 사용자 선택(☑)으로 있을 때만 받는다. 조사 시점은 모델 판단이다(필수 자리 둘은 그대로이고, 작은 일의 건너뜀은 SKILL `## 조사 상한 · 포화 판정` 의 「건너뜀」 을 따른다).

- 모든 외부 주장은 **출처 URL 필수** — payload §4 External Landscape에 `[취함|피함|중립]` + 이유와 함께.
- kill switch `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1` 또는 web 도구 부재 → **loud** 생략(crash 금지):
  `[spec-distill] web 비활성 — landscape 생략, codebase 근거만 사용`.

## Steelman 의심 게이트

의심 trigger 의 기본은 landscape 모순 / 알려진 anti-pattern / 기존 사용자 제약과의 충돌이다. 절차 전문(전제 도출 ·
`steelman-builder` dispatch · 게이트-전 확인 · 게이트 제시 블록 · 유지/보완/전환/보류 게이트(선택은 사용자가 한다) · 기록 · steelman 0건의
`검토 —` 항목 · web 비활성 시 steelman 자동 생략)은 `steelman.md` 다 — 이 게이트에 들어갈 때 그 파일을 Read 한다.

```
Read ${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/steelman.md
```

보류는 §3 OQ 에도 박제한다.

## 조사를 세고 남기기

dispatch 마다 `research_dispatches` 의 그 장치 칸을 +1 한다 — 한 메시지에서 여럿을 띄우면 띄운 수만큼, 끝난 agent 를 `SendMessage` 로 이어 부르면 새 조사라 1 이다. agent 안의 검색 횟수 · 출처 수는 세지 않는다.
산출 원문을 state 본문 `### 조사 <n> — <장치> · R<round> · 묶음 <b>` 아래 verbatim 으로 남기고(경로만 SKILL 「경로 적기」 대로 바꾼다. dispatch 가 실패 · 거부돼도 그 오류 원문을 같은 블록 꼴로 남긴다), «지금 이해»에 실은 뒤(V1 확인 뒤) `research_log` 에 한 항목을 더한다. 실패 · 거부된 조사도 `research_log` 에 같은 번호로 한 항목을 더한다 — `changed` · `opened` 는 `[]`, `summary` 는 실패 사유 한 줄이다(V1 확인 · «지금 이해» 싣기는 없다).
`<b>` 는 컨텍스트 쌓기 안 1부터 순증하는 묶음 번호다 — 한 메시지에서 함께 띄운 조사는 같은 `<b>` 이고, 하나만 띄운 조사와 본체 직접 조사 블록은 각자 한 묶음이다. `research_log` 항목의 `batch` 도 같은 값이다. 본체의 직접 조사(경로 (a)
확인 · web sweep)도 «지금 이해»에 실을 때 같은 두 자리에 `device: orchestrator` 로 남기되(`device: orchestrator` 의 원문 블록은 V1 확인 줄(`- 확인 RC<n> — …`)과
웹 항목 줄 그대로다 — 산문 요약을 넣지 않는다) 상한에는 세지 않는다 — 판정자 호출도 세지 않는다. 본체 직접 조사는 라운드 규약(라운드마다 질문 호출 하나 · 질문마다 답 하나)이 묶는다.

어느 자리든(본체 직접 조사도) `repo_claims[]` 가 처음 산출되면 그 자리에서 derived 차원 `internal_research` 를 원장에 admit 한다. 이름은 그 글자대로 쓴다 — 게이트가 정확 일치로 잰다.
그 차원은 레포 주장의 처분 S 로 닫고 evidence 에 그 S 를 인용한다. 끝맺음 전에 라운드 안에서 닫는다(끝맺음의 구조 게이트가 `closed` 를 요구한다).
