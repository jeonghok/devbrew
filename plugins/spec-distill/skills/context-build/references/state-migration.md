## In-flight state migration

판정은 **키 단위**다 — 「구조가 통째로 없는가」가 아니라 「`## State location` 스키마의 **부재 키가 있는가**」.
구조 부재로 좁히면 정작 **가장 흔한 업그레이드 경로가 빠진다**: 거기 드는 세션은
`coverage`·`orchestration` 을 이미 갖고 있고 나중에 더해진 키(`orchestration.research_dispatches` · `research_dispatches.open_researcher` ·
`research_limit` · `saturation_limit` · `research_log` · `research_log[].batch` · `saturation_log`)만 없어서, 어느 조건에도 안 걸린 채
그 키를 읽는 코드로 들어간다.

상태 파일 로드 시 아래 중 **하나라도** 부재면 *non-mutating read* 로 승격한다
(부재 키만 기본값으로 채우고, 이미 있는 값은 손대지 않는다):

- `finished` — 없으면 `no`. 스키마의 자리(머리의 맨 앞쪽)에 적는다 — 상태 화면은 큰 파일의 앞부분만 읽는다. 이월은 진입 판결이 `RESUME` 일 때(`LEGACY` 를 옮긴 뒤 포함)만 하므로 끝난 일에는 적히지 않는다.
- `coverage.floor` 의 5개 차원(root_problem/landscape/skepticism/blind_spot/open_questions) —
  차원 자체가 없으면 `{status: open, evidence: "", reopened: 0, reopen_log: []}` 로 seed.
  **차원은 있는데 `reopened`/`reopen_log` 만 없으면 그 둘만 `0`/`[]` 로 추가**하고
  `status`·`evidence` 는 그대로 둔다 — 진행 중인 컨텍스트 쌓기의 닫힘 판정을 되돌리지 않는다.
- `coverage.derived` — 없으면 `[]`. 있으면 각 항목에 `reopened`/`reopen_log` 를 같은 규칙으로 보충.
- `orchestration`: `{focused_dimension: null, research_dispatches: {coverage_mapper: 0, blind_spot_prober: 0, steelman_builder: 0, repo_researcher: 0, open_researcher: 0}, research_limit: <시작값>, saturation_limit: <시작값>, research_log: [], saturation_log: [], open_decisions: []}`
  — 절이 없으면 이 값 그대로 seed. **있으면 부재 키만** 그 기본값으로 추가한다. `<시작값>` 은
  `${CLAUDE_PLUGIN_ROOT}/skills/context-build/references/saturation.md` 의 `### 상한 값` 펜스가 정한다 — 같은 검사로
  `DEVBREW_SPEC_DISTILL_RESEARCH_LIMIT`(기본 60) · `DEVBREW_SPEC_DISTILL_SATURATION_LIMIT`(기본 5)를 읽는다.

**옛 카운터는 「부재 키만 채운다」로 안 된다.** 이미 조사를 부른 세션이 새 키의 기본값 `0` 을 받으면
조사 호출 상한이 그만큼 늘어난다. 값을 이월한다:

- `coverage_mapper_dispatches: <k>` 는 `research_dispatches.coverage_mapper: <k>` 로 이월한다.
- `blind_spot_dispatches: <k>` 는 `research_dispatches.blind_spot_prober: <k>` 로 이월한다.
- 더 옛 세션의 `blind_spot_dispatched: true` 가 있으면 `research_dispatches.blind_spot_prober: 1`, `false` 면 `0`.
- 이월 뒤 옛 키 `coverage_mapper_dispatches` · `blind_spot_dispatches` · `blind_spot_dispatched` 와 걷은 장치의 키 `non_user_streak` · `open_decisions[]` 항목의 `touched` 를 **지운다** — 두 이름이 공존하면 소비자가 어느 쪽을 읽는지
  갈리고, 이 파일은 `rereview_count`·`issue_history` 에서 이미 「승계하지 않고 지운다」 선례를 갖는다.
- `open_decisions` 는 부재 시 `[]` — 부재 키 채우기의 정상 경로다.
- `research_dispatches` 가 있는데 `open_researcher` 칸만 없으면 그 칸만 `0` 으로 더한다(다른 칸의 값은 그대로).
- 이미 있는 `research_limit` 은 옛 기본값(20)이어도 그대로 쓴다 — 새 기본값은 새 state 에만 쓴다.
- 묶음 표지 없는 옛 `### 조사 <n> — <장치> · R<round>` 블록과 `batch` 없는 `research_log` 항목은 각자 한 묶음이다(다시 쓰지 않는다).
- 이월 전에 한 조사는 번호가 없다 — `research_log` 항목도 원문 블록도 없이 시작한다. 이월 뒤 조사는 평소대로 블록을 쌓고,
  판정자는 그 블록만 받는다(두 묶음 미만이면 판정자 규칙대로 «아직»). 원문 블록 누락으로 판정 불가가 되는 것은 번호가 있는
  `research_log` 항목의 블록이 빠졌을 때뿐이다.

구세션(`interview_round` 존재 / `coverage` 통째 부재)은 위 규칙의 한 경우일 뿐이다 — 그때는
모든 키가 부재라 전부 seed 된다.

그 밖의 기존 필드는 유지.
**단 `rereview_count`·`issue_history` 두 키는 승계하지 않고 지운다** — 옛 design doc 리뷰
파이프라인이 쓰던 것이고, 그 자리가 공유 문서 리뷰 엔진으로 넘어가면서 산출자도 소비자도
없어졌다(재리뷰 카운터의 정본은 이제 엔진의 `docreview-state.md` 다). 남겨두면 아무도
갱신하지 않는 `0`·`[]` 가 스키마에 계속 실려 다음 사람이 실재하는 상태로 읽는다. **구세션에 한해**(위 정의 —
`coverage` 통째 부재) 라운드별 잠금 레코드 리스트(v0.22.0까지의 잠금 필드)는 승계하지 않고
`user_statements: []`로 fresh seed합니다 — 잠금 레코드를 발화 레코드로 승격하면 판정이 없던 척하는
잠금이 그대로 넘어옵니다. **`coverage` 가 있는 세션의 `user_statements` 는 절대 비우지 않습니다** —
그것은 이미 발화 레코드이고, 키 몇 개를 보충하려다 §6 원문을 통째로
버리는 것은 마이그레이션이 아니라 손실입니다.

**영속화 시점**: 승격된 스키마는 재개된 세션의 첫 액션으로, 첫 probe보다 먼저 상태 파일에 바로 쓴다
(`Write`/`Edit`) — 조사 호출 카운터(`research_dispatches`)와
재개방 원장(`reopen_log`)이 그 디스크 값을 직접 읽기 때문입니다. 신규 필드만
추가하는 forward promotion이지 backward-rewrite가 아닙니다(`interview_round`는 자연 소멸, 다른
기존 필드는 불변) — "다음 명시적 write"를 기다리는 연기가 아니라 resume 직후 1회입니다.

상태 파일의 스키마를 옮겼다는 것과, 아래 가운데 이번에 실제로 한 것만 사용자에게 알린다 — `coverage_mapper_dispatches` · `blind_spot_dispatches` 의 값을 `research_dispatches` 로 이월했다는 것, `research_limit` · `saturation_limit` · `research_log` · `saturation_log` 를 더했다는 것, `non_user_streak` · `touched` 를 지웠다는 것, `research_dispatches.open_researcher` 를 0 으로 더했다는 것, `finished: no` 를 더했다는 것.

자동 promote 가 실패하면(파일 corruption 등) 구세션의 진행 중 상태를 잇지 못한다는 것과 세션을 새로 시작하기를 권한다는 것을 알리고, 상태 파일은 보존한다.
