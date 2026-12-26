---
type: context-audit
payload: <YYYY-MM-DD>-<kebab-topic>-context.md
created_at: YYYY-MM-DD
session_id: <uuid>
source: spec-distill context-build
---

# <Topic> — Context Audit

> 순수 텔레메트리 — 다음 stage가 읽는 핸드오프 산출물은 payload이고, 여기에는 이 컨텍스트 쌓기가 어떻게 진행됐는지의 프로세스 기록만 남는다(D1).
> payload frontmatter의 `audit_file`이 이 파일을 가리키며, 게이트는 두 파일을 함께 검사한다.

## 1. Coverage Ledger

(커버리지 원장 직렬화 — floor 5행(전부 closed + evidence) + derived(≥1행 OR N/A sentinel).
 orchestrator가 상태 파일(`<YYYY-MM-DD>-<kebab-topic>-context.state.md`)에서 직렬화한다. evidence는 실재 `S<N>` 앵커를 인용해야 한다(AC3).
 아래의 `S1`은 **예시**이며, 실제로는 그 차원의 닫힘을 근거한 실제 `S<N>`으로 — 행마다
 서로 다른 발화로 — 바뀐다.
 payload 가 레포 주장(`RC<n>`)을 하나라도 실으면 **정확히 `derived:internal_research`** 라는
 이름의 행이 있고 상태가 `closed` 여야 한다 — 이름이 다른 derived 행이나 `open` 행으로는
 만족되지 않는다. 레포 주장이 0건이면 이 요구가 발동하지 않으므로 `- derived: N/A` 로 통과한다.)

- floor:root_problem — closed — <evidence> (@S1)
- floor:landscape — closed — <evidence> (@S1)
- floor:skepticism — closed — <evidence> (@S1)
- floor:blind_spot — closed — <evidence> (@S1)
- floor:open_questions — closed — <evidence> (@S1)
- derived:<name> — closed — <rationale>; <evidence> (@S1)
- derived:internal_research — closed — 내부(레포) 조사 축; <evidence> (@S1)

(재개방된 차원은 행 끝에 «(재개방 <n>회 — <사유>)», 박제는 «사용자-승인 박제(@S<N>) —
 §Open Questions 참조». 모든 closed 행의 evidence 는 실재 S<N> 을 인용한다.)

## 2. Budget

(한 줄. 이 줄의 두 계수는 **다른 것을 센다**: `agent dispatch: <n>` 은 이 컨텍스트 쌓기의 subagent
 dispatch **총계**이고, `coverage-mapper <k>` 는 그중 coverage-mapper **하나만**의 횟수라
 언제나 `<k> ≤ <n>` 이다. 게이트가 보는 것은 후자뿐이며 k≥1이면 통과한다 — dispatch 를 못
 했으면 `coverage-mapper 0 (unavailable: <사유>)`처럼 사유를 붙인다(advisory) — 괄호 안 사유가
 비면 게이트 red 다. 사유 없는 0은 `범위 조사` 건너뜀 줄(아래)이 있을 때만 통과하고, 없으면
 게이트 red(AC4). 게이트가 읽는 것은 아래 **불릿 줄**뿐이고 이 설명 산문은 판정에 참여하지
 않는다. `<k>` 는 **반드시 실제 횟수로 치환한다** — 템플릿이 통과값을 미리 채워 두면
 dispatch 를 한 번도 안 한 턴이 그대로 옮겨 적어 게이트가 조용히 통과한다. 채우지 않은
 `<k>` 는 게이트 red 다(«coverage-mapper <k> line missing»): 침묵보다 red 가 낫다.)

(포화 판정 줄 — 게이트는 아래 불릿 중 `포화 판정 <k>:` 또는 `사용자 종료(@S<n>)` 로 시작하는 **마지막** 줄을 본다.
판정자 `포화` · 사용자 종료 · 사용자 판단 포화(advisory)면 통과, 마지막이 `아직` · `판정 불가 — 조사 계속` 이면 red 다.
판정 줄이 하나도 없으면 `포화 판정` 건너뜀 줄(아래)이 있을 때만 통과하고, 없으면 red 다 — 판정 줄이 있으면 건너뜀 줄은
판정을 바꾸지 않는다. 판정마다 한 줄, 사용자 선택마다 한 줄을 시간 순으로 덧붙인다 — 형식의 정본은 context-build 의 포화 판정 reference 다.
`<k>` 는 실제 차례로 치환한다 — 채우지 않은 자리표는 게이트 red 다.)

(건너뜀 줄 — 모델이 작은 일이라 판단해 건너뛴 자리마다 불릿 한 줄을 덧붙인다. 꼴은 「모델 판단으로 건너뜀 — 자리: 이유」 이고,
자리는 `범위 조사` · `맹점 조사` · `포화 판정` · `재비판` · `codex` 가운데 하나, 이유는 빈칸이 아닌 글이다.
모르는 자리 · 빈 이유 · 같은 자리 두 줄은 red 다. 건너뛰지 않았으면 이 줄을 쓰지 않는다 — 건너뛴 조사를 나중에 돌렸으면 그 줄을
지운다. 범위 조사 · 포화 판정 · 맹점 조사는 돌린 흔적(mapper 계수 1 이상 · 판정 줄 · 건너뜀으로 시작하지 않는 맹점 근거)과
건너뜀 줄이 함께 있으면 red 다.
brief §7 이 나눈 일(`분해됨 — <로드맵 경로>`)이면 건너뜀 줄이 하나라도 있을 때 red 다. 게이트는 줄마다 사람이 확인하라는 참고 줄을 낸다.)

- 질문 라운드: <n> · agent dispatch: <n> · coverage-mapper <k> · codex 실호출: <n> (성공 <n>)
- 조사 호출 <n>/<limit> (장치별: 커버리지 <a> · 맹점 <b> · 반론 <c> · 레포 조사 <d> · 만든 조사 <o> · 본체 직접 <e>)
- 포화 판정 <k>: <포화 — <basis 요지> | 아직 — 빈 곳 <g>개 | …>

## 3. Steelman 원문

(steelman-builder 출력 verbatim. payload §5의 `verdict:` 항목이 여기의 `ST<N>`을 참조한다 —
 양방향 일치가 게이트 대상이다. steelman 0건이면 이 절은 비어 있어도 되고 sentinel도 필요 없다 —
 그때 skepticism 폐쇄 기록은 payload §5 의 `검토 —` 항목이다.)

#### ST1 — <한 줄 요지>

**dispatch 입력** — goal: S<N> · 전제: P1 <…>(S<N>) · P2 <…> · 제약: S1–S<N> 원문 전량 · trigger: <…>

> <builder 출력 verbatim — 다단락 가능>

**게이트-전 확인** — repo_claims: <path+anchor> 확인|반증|미확인 … · 부착 주장: <evidence #> → P<n> 확인|반증 … · 재검토 자격: 열림 <k>건 | 사유 없음

**사용자 선택** — <유지|보완|전환|보류> (S<N>) <— 사용자 override(전제 충돌 0), 해당 시>

#### ST2 — <한 줄 요지>

**dispatch 입력** — goal: S<N> · 전제: P1 <…>(S<N>) · P2 <…> · 제약: S1–S<N> 원문 전량 · trigger: <…>

> <builder 출력 verbatim — 다단락 가능>

**게이트-전 확인** — repo_claims: <path+anchor> 확인|반증|미확인 … · 부착 주장: <evidence #> → P<n> 확인|반증 … · 재검토 자격: 열림 <k>건 | 사유 없음

**사용자 선택** — <유지|보완|전환|보류> (S<N>) <— 사용자 override(전제 충돌 0), 해당 시>

## 4. 게이트 실행 기록

- check_brief.py gate — <pass|fail> (<YYYY-MM-DD>) — web: <enabled|disabled>
- check_verbatim_coverage.py — <exit 0|1|3|4> (<YYYY-MM-DD>)

## 5. 프로세스 로그

- round <n>: <path (a|b|d)> — <한 줄 요약>

(V1 검문소의 확인 줄 — payload 의 `RC<n>` 마다 한 줄. 판정은 {확인, 반증, 미확인} 셋이고
 `미확인` 은 라벨로 **보인다**(조용히 흡수하지 않는다). 게이트가 이 줄을 payload 의 `RC<n>` 전량과
 대조한다. steelman 경로의 주장도 여기 적는다 — 확인 «행위» 는 한 번이고 기록만 §3·§5 둘이다.)

- 확인 RC3 — 확인 — <경로>#<앵커> — 주장과 일치
- 확인 RC4 — 반증 — <경로>#<앵커> — 그 자리는 <실제>이고 주장은 <주장>이었다
- 확인 RC5 — 미확인 — <경로>#<앵커> — <왜 확정하지 못했는가>

(«다시 검증할 것» 의무가 미발동이면 그 사실을 한 줄로: `- 다시 검증할 것 의무 미발동 — seed 의 «다시 검증할 것» 문단이 비었다`)

(조사가 앞 믿음을 바로잡았으면 state 본문 라운드 기록의 줄을 글자 그대로: `- 대체됨: <앞 믿음> → <바로잡은 사실> (조사 <n>)`)

### brief 리뷰 (reviewing-brief — 문서 리뷰 엔진)

(순수 텔레메트리 — **기록이며 게이트 통과 조건이 아니다.** `reviewing-brief` 가 Step B 로 돌아가기 전에
한 줄씩 채운다. 라운드의 결정 자체는 엔진이 이 파일 끝의 `## 8. 리뷰 결정` 에 append-only 로 쓴다 — 그
절은 손으로 만들지 않는다(없으면 엔진이 만든다). 리뷰 생략 방지는 Step B 게이트의 degrade 전파가 담당한다.)

- 라운드: <n> · 재리뷰 카운트 <k> · 추가 라운드 <m> — 승인 게이트 도달 사유: <열린 것 없음|상한|stagnation|미검증> · 리뷰 완료: <예 | 아니오 — <unreviewed_reason>>
- 결정: `## 8. 리뷰 결정` <n>건 · 열린 채 남은 항목 <n>건(<ask·decide 의 id>)
- codex: <있음 — 라운드마다 <상태 폴더 기준 원문 경로> · 옮긴 지적 <n>개 | 없음 — <skip_reason>> · 웹: Claude <doc-critic-web | doc-critic(DISABLE_WEB) | doc-critic(프로필 판독 불가)> · codex <켜짐 | 꺼짐(DISABLE_WEB) | codex 부재>
- degrade: <component:reason 한 줄씩 | 없음>

## 6. 사용자 원문

(`S1`을 제외한 발화 전량. **append-only** — `S<N>` 항목 추가만 허용하고 기존 항목 본문은
 바꾸지 않는다(P21 placeholder 치환만 예외). 요약·재서술·발췌 금지.
 payload §6 이 S1~Sn 전량을 갖고 이 절은 그 S2 이상의 같은 글자 사본이다 — `check_verbatim_coverage.py` 가
 같은 앵커의 글자를 대조하고, 이 절에만 있는 앵커는 payload 쪽 누락으로 잡는다.)

> **출처 표기** — 🗣 사용자 발화 · ☑ 사용자 선택 · ✎ 모델 추론

- **S\<N\>** ☑ 선택 (\<무엇에 대한 선택\>):
  > "..."

## 7. 확산 원자료

(payload §4가 쓴 «출처키» 마다 원자료 URL을 여기 선언한다. 집합 포함 검사(N2)이므로
 개수·순서는 무관 — payload가 쓴 키가 이 목록에 있기만 하면 된다. 두 payload 항목이
 같은 키를 써도 여기는 한 번만 선언하면 된다.)

- «example» — https://example.com — 무엇을 확인했나
- «other» — https://example.com/other — 무엇을 확인했나
