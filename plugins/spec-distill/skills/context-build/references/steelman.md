### Steelman 의심 게이트

의심된 방향에 대해 steelman-builder 가 **원안과 대안 양쪽**의 최강 케이스를 사용자 goal 기준으로 쓰고,
근거가 핵심 전제에 닿는지 판정한 뒤 추천을 낸다. 재검토를 여는 열쇠는 하나 — 새 근거가 핵심 전제와
직접 충돌할 때. 그 외의 근거는 원안을 강화하거나 경계를 다듬는 데 쓴다. 판정은 유지 / 보완 / 전환 /
보류 넷이고 선택은 사용자가 한다.

**trigger** — 기본은 셋이다: landscape 모순 / 알려진 anti-pattern / 기존 사용자 제약과의 충돌. 다른 이유로 방향이 의심되면 모델이 판단해 띄우고 그 이유를 trigger 로 적는다. 커버리지 공백은 이 게이트의
대상이 아니다 — probe 질문으로 간다(`research.md` 의 coverage-mapper 절).

#### Step 1 — dispatch 재료 도출 (orchestrator)

- **핵심 전제 P1..Pn** — 사용자 원문·goal 과 그때까지의 `user_statements` 에서 도출한다. 각 전제 뒤에
  근거 S<N> 을 적고, 적을 수 없으면 「orchestrator 도출」로 표기한다. 개수 상한은 없다.
- **goal** — goal 내용을 담은 사용자 발화 중 **가장 최근 것**의 원문(S<N> 인용). 원자료(framing 기록의 사용자 줄 — 없으면 첫 입력)의 goal 문장은
  후보 중 하나이고 더 늦은 발화가 goal 을 고쳤으면 그쪽이 이긴다. 후보가 없거나(확인 발화가 「맞아」류
  동의문뿐) 후보 둘이 충돌하면 dispatch **전에** 한 probe 로 goal 한 문장을 사용자에게 받아 그 답 원문을
  쓴다. orchestrator 가 쓴 재구성 문장은 어떤 경우에도 goal 에 넣지 않는다.
- **constraints** — state `user_statements` 전량 원문.
- 어느 S<N> 을 goal 로 골랐는지, 전제 목록, 제약 S-id 범위를 audit §3 `#### ST<N>` 블록의 「dispatch 입력」
  소절에 적는다.

Web kill switch 와 조사 주장 계약은 dispatch 직전마다(다시 부를 때도) 아래 펜스로 확인한다.
`steelman-builder` 는 WebSearch/WebFetch 를 갖고 자기 스위치를 읽지 않으므로 차단은 이 자리에서만 일어난다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
bash "$SD/scripts/research_prep.sh" steelman-builder
```

stdout 첫 줄이 `research-prep: GO` 일 때만 아래 등급 펜스와 `Agent` 로 간다. `research-prep: SKIP` 이면 **dispatch 하지 않는다** —
dispatch 없이 아래 「Web 부재 시 graceful degradation」 절로 간다. 판결 줄이 없어도 dispatch 하지 않고 stderr 가 말하는 대로 한다.

```bash
SD="${CLAUDE_PLUGIN_ROOT}"; [ -n "$SD" ] || { echo "[spec-distill] 플러그인 루트 미해석 — SKILL.md 가 플러그인 절대 경로를 보여 줬다면 이 펜스의 루트 변수를 그 값으로 바꿔 다시 실행하고, 보여 준 적이 없으면 경로를 추측하지 말고(cwd 포함) 멈춰 보고하라" >&2; exit 1; }
tier_line="$(python3 "$SD/scripts/model_tier.py" tier strong --leader "<리더 모델>")" || tier_line=""  # <리더 모델>: 보낸 글의 리더 모델 줄 값, 없으면 이 세션의 모델 이름
[ -n "$tier_line" ] && echo "등급 strong: $tier_line" || echo "[모델 등급] 설정을 읽지 못해 모델 · 추론 강도 칸을 빼고 띄운다(위 사유)."
```

```
Agent({ description: "Steelman both cases", subagent_type: "spec-distill:steelman-builder",
        // 등급: 센(strong). 일의 모양이 다르면 모델이 판단해 옮기고(위 bash 줄을 그 등급으로 다시 돈다) `steelman-builder` 를 어느 등급에서 어느 등급으로 왜 옮겼는지 알린다.
        // 등급 모듈이 값을 내지 못했으면 두 칸을 뺀다.
        model: "<tier_line 의 첫 낱말>",
        effort: "<tier_line 의 둘째 낱말>",
        prompt: "의심 방향: <direction>${SUSPECT_DIRECTION}</direction>. trigger: <trigger>${TRIGGER}</trigger>. 사용자 goal(원문): <goal>${GOAL}</goal>. 핵심 전제: <premises>${PREMISES}</premises>. 사용자가 지금까지 말한 제약(원문 전량): <constraints>${CONSTRAINTS}</constraints>. 조사 주장 계약(내용 전문): <claims_contract>${CLAIMS_CONTRACT}</claims_contract>. 지금 열린 결정: <open_decisions>${OPEN_DECISIONS}</open_decisions>. 양쪽 최강 케이스를 같은 기준으로, 전제 반증 판정과 추천을." })
// **처분** — consumer=orchestrator · fail-closed · disclosure=loud advisory + 수동 의심 게이트 전환
```

부를 때마다 상태 파일의 `research_dispatches.steelman_builder` 를 +1 하고, 산출 원문(실패 · 거부면 그 오류 원문)을 본문 `### 조사 <n> — steelman-builder · R<round> · 묶음 <b>` 아래에 글자 그대로 남기고(경로만 SKILL 「경로 적기」 대로), 확인한 뒤 `research_log` 에 같은 번호로 한 항목을 더한다. 조사 호출 상한에 든다. `repo_claims[]` 가 처음 산출되면 그 자리에서 derived 차원 `internal_research` 를 원장에 admit 한다 — 레포 주장의 처분 S 로 끝맺음 전에 라운드 안에서 닫는다.

새 근거 또는 바뀐 전제가 있으면 같은 방향도 다시 부르고, 입력이 같으면 부르지 않는다 — 사용자가 받아들인 `premise_list_challenge` 도 바뀐 전제다. 횟수가 아니라 입력의 반복으로 멈춘다.

`${CLAIMS_CONTRACT}` 는 위 조사 준비 펜스가 낸 `<claims_contract>` 줄과 `</claims_contract>` 줄 사이의 전문이고, `${OPEN_DECISIONS}` 는
`orchestration.open_decisions[]` 에서 온다. 계약을 읽지 못하면(rc 1) **dispatch 하지 않는다** — `fail-closed` 가 막는 것은 «그
dispatch» 이고 컨텍스트 쌓기가 아니다. 그때 공시는 loud advisory + 수동 의심 게이트 전환 이고, 아래
「Web 부재 시 graceful degradation」 과 같은 경로로 간다(§5 항목은 사용자 판단을 근거로 기록하고
계약 배달 실패 사유를 명시한다).

#### Step 2 — 게이트-전 확인 (orchestrator, Read/Grep)

- `repo_claims` 전 항목: 경로 실재 → 앵커 실재 → 주장이 그 자리와 맞는가. 결과 ∈ {확인, 반증, 미확인}.
  `미확인`(확정도 반증도 못 한 것)은 J 에 들지 않되 Step 3 에서 확인하지 못했다는 것을 **보인다** — 다음
  소비자가 사람이므로 `K−J` 안에 조용히 흡수하지 않는다. 왜 확정하지 못했는지
  한 줄을 audit §3 에 남긴다.
- **양성 부착 주장 전부**: `evidence[]`·`repo_claims[]` 중 `touches` 가 비어 있지 않은 항목마다 `claim` 을
  지목된 전제 문장과 대조한다(repo_claims 는 경로·앵커 확인을 먼저 통과한 것만). 결과 ∈ {확인, 반증}.
  `premise_refutation.hits` 는 그 부분집합(부착 중 「충돌」을 주장하는 것)이라 같은 대조 안에서 「충돌인가」까지
  본다. 음성(`touches` 빈 배열)은 확인하지 않는다.
- 근거 N 개 가운데 부착 M 개의 M 은 **확인을 통과한 부착**만 센다. 반증된 부착은 반증됐다는 것을 보이고
  M 에 들지 않는다(N 에는 든다). 리포 주장은 K 개 가운데 확인한 J 개로 따로 센다.
- 결과는 audit §3 `#### ST<N>` 블록의 「게이트-전 확인」 소절에 주장별 한 줄로 남는다.
- **리포 주장(`repo_claims[]`)에는 확인 줄도 함께 남긴다** — 그 라운드의 state `## R<n>` «지금 이해» 아래에도 함께 남긴다:
  `- 확인 RC<n> — {확인|반증|미확인} — <경로>#<앵커> — <사유>`.
  확인 «행위» 는 한 번이고(이 Step 2 가 V1 의 특수 경우다) 기록이 두 자리다: audit §3 은 이
  steelman 블록의 문맥을, 확인 줄은 컨텍스트 쌓기 전체의 무조건 원장을 갖는다(종료 때 finishing 이 audit §5 로
  옮긴다). 옮기지 않으면 구조 게이트의 확인-줄 ∀ 술어가 그 `RC<n>` 을 이름으로 대며 막는다 — 그 술어는 주장이 steelman 에서
  왔는지 보지 않는다.
- 반증된 항목은 Step 3 에서 빼지 않고 반증됐다는 것을 보인다.
  무엇이 반증됐는지(부착 주장인지 리포 주장의 경로·앵커·내용인지)는 audit §3 「게이트-전 확인」 줄이
  말한다. orchestrator 는 verdict 를 대신 내지 않는다.

#### Step 2.5 — 재검토 자격 판정

확인을 통과한 `hits`(전제 충돌) 개수로 둘 중 하나를 사용자에게 알린다:

- 충돌 ≥1 → `재검토 열림 — 전제 P<n> 충돌 확인 <k>건`. 제시는 Step 3 그대로.
- 충돌 0(hits 가 비었거나 전부 반증) → `재검토 사유 없음 — 확인된 전제 충돌 0건`. 게이트는 그대로 띄운다 —
  선택은 언제나 사용자다. 단 orchestrator 의 추천은 유지 또는 보완 중 하나이고, builder 추천이
  switched 면 확인된 전제 충돌이 없다는 것을 그 추천과 함께 알린다. 이 상태에서 사용자가 전환을 고르면 그것은 근거-발동
  재검토가 아니라 **사용자 override** 다 — §5 항목 끝에 `— 사용자 override(전제 충돌 0)` 를 붙이고 audit §3 에도
  같은 문구를 남긴다. 봉쇄는 추천·알림 층에 있고 선택지를 제한하지 않는다.
- `premise_list_challenge` 가 빠진 전제나 틀린 전제를 지목하면 사용자에게 보이고, 사용자가 받아들이면
  전제 목록을 고쳐 audit §3 에 적는다. 목록 수정 자체는 재검토를 열지 않는다 — 고친 전제에 닿는 확인된 충돌이
  있어야 연다. 고친 전제로 다시 부르는 것은 새 ST 다.

#### Step 3 — 게이트 제시

사용자에게 아래를 보인다.

- 의심 방향과 trigger.
- Step 2.5 의 자격 판정, 전제 목록 P1..Pn **그대로**, builder 의 `premise_list_challenge` 원문.
- builder 의 추천과 orchestrator 의 추천이 각각 무엇인지, 둘이 갈리면 갈린다는 것, orchestrator 추천의 이유(orchestrator 추천은 유지 / 보완 / 전환 중 하나 — 보류는 사람만 고른다).
- `case_for_alternative` 와 `case_for_current`.
- evidence 와 `repo_claims` 를 항목마다 보인다. evidence 는 어느 전제(P<n>)에 닿는지(닿지 않으면 닿지 않는다는 것)와 반증됐는지, `repo_claims` 는 확인했는지 · 반증됐는지 · 확인하지 못했는지를 함께 알린다.
- 근거 N 개 가운데 부착 M 개, 리포 주장 K 개 가운데 확인한 J 개라는 수.
- **질문**: `AskUserQuestion` 으로 유지 / 보완 / 전환 / 보류 중 하나를 고르게 한다. builder 와 orchestrator 가 각각 무엇을 권했는지 알리고, 둘이 갈리면 갈린다는 것을 알린다. builder 추천이 switched 이고 Step 2.5 가 `재검토 사유 없음` 이면 확인된 전제 충돌이 없다는 것을 그 추천과 함께 알린다. 설명은 그때 나온 대안과 그 선택으로 버려질 전제를 담아 쓴다. 담는 것은 builder 출력에 있는 것이다 — 보완할 내용이나 버릴 전제가 그 출력에 없으면 지어내지 않고, 고른 뒤에 묻는다는 것을 설명에서 알린다. builder 의 kept / refined / switched 는 유지 / 보완 / 전환이다.

#### Step 4 — 기록

payload §5 항목은 **사용자가 고른 verdict 별로** 형식이 정해지고 builder 추천과 무관하다:

- 유지(kept): `- 기각 — <대안 statement> → <이유> — verdict: kept — ST<N> — 부착 M/N`
- 전환(switched): `- 기각 — <원안> → <이유> — verdict: switched — ST<N> — 부착 M/N`
- 보완(refined): `- 기각 — <버림> → <이유> — verdict: refined — ST<N> — 부착 M/N`. 「버림」은 builder 추천이 refined
  였으면 `refined_drops` 에서 오고, 아니면(builder 는 kept/switched 를 냈는데 사용자가 보완을 고름) 게이트 **직후**
  `AskUserQuestion` 1회(자유 텍스트)로 취함/버림을 받아 그 원문을 S<N> 으로 기록하고 그 「버림」을 쓴다.
- 보류(deferred): `- 보류 — <대안 statement> → §3 OQ<k> — verdict: deferred — ST<N> — 부착 M/N`. 접두가 `보류` 인 이유:
  아무것도 버리지 않았으므로 「시행착오 기록」 의 기각 계수에 들면 안 된다. `verdict:` 를 가지므로 skepticism verdict 항목으로 계수되고
  bijection A 에 든다. 같은 내용을 §3 OQ 에도 박제한다.

audit §3 `#### ST<N> — <요지>` 블록 순서: dispatch 입력(goal S-id · 전제 목록 · 제약 S-id 범위) → builder 출력 verbatim(경로만 SKILL 「경로 적기」 대로)
→ 게이트-전 확인 → 사용자 선택 S<N>. payload §5 와 audit §3 은 `ST<N>` id 로 맞물린다(bijection A). frontmatter 에는
별도 필드를 두지 않는다.
컨텍스트 쌓기 중에는 그 재료(넘긴 입력 · 확인한 것 · 사용자 선택)를 상태 파일의 `## 반대 논거 기록 대기` 절에 위 순서의 `#### ST<N> — <요지>` 블록으로 적고, Step A 가 그 절에서 audit §3 으로 옮긴다(`state-file.md` 「상태 파일 본문의 절」).

#### Step 5 — steelman 0건으로 skepticism 을 닫을 때

의심 trigger 가 한 번도 발화하지 않은 컨텍스트 쌓기는 payload §5 에 `검토 —` 접두 항목 하나로 skepticism 을 닫는다:

`- 검토 — steelman 0건: 검토한 방향 <N>개 · 전제 <P1..Pn> · trigger 후보 <무엇을 봤는가> → 기각 이유 <왜 trigger 가 아닌가>`

접두가 `기각` 이 아닌 이유: 「시행착오 기록」 의 기각 계수에 섞이면 안 된다. coverage 원장 `floor:skepticism` evidence 는 이 항목을
가리킨다. `check_brief.py` 는 verdict 항목이 0건이면 이 항목을 **요구**하고, 네 토큰(검토한 방향 · 전제 · trigger 후보 ·
기각 이유)이 다 있어야 통과시킨다.

#### Web 부재 시 graceful degradation (landscape 와 대칭)

`steelman-builder` 는 WebSearch/WebFetch 를 요구한다. kill switch `DEVBREW_SPEC_DISTILL_DISABLE_WEB=1` 또는 web 도구
부재로 steelman 을 돌릴 수 없으면 — landscape 와 대칭으로 — opaque 한 게이트 실패로 떨어뜨리지 말고
**loud advisory**(`[spec-distill] web 비활성 — steelman 자동 생략, 사용자에게 의심 방향 수동 확인 요청`)를 내고
**수동 의심 게이트**로 전환한다. 이 경우 §5 항목은 사용자 판단(유지/보완/전환/보류)을 근거로 기록하되 URL 부재 사유를
명시한다. 보류는 §3 OQ 에도 박제한다.

#### 분리 리뷰와의 경계

steelman 게이트는 쓰는 쪽과 리뷰하는 쪽을 나누는 장치가 *아니다* — 그 분리 리뷰는 brief 와 설계문서(brainstorming `-design.md`)에
적용된다. steelman 은 구현 전에 방향을 분명히 하려고 문제공간 품질을 끌어올리는 skepticism 의례다.
